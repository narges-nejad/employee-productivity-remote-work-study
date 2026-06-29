#!/usr/bin/env python3
"""Calibration metrics from 5x5 CV out-of-fold predictions."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.model_selection import RepeatedStratifiedKFold

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))

from paper_C.revision.cv_config import CV_LABEL, N_REPEATS, N_SPLITS  # noqa: E402
from paper_C.revision.eval_framework import (  # noqa: E402
    _fit_model,
    build_sklearn_models,
    load_xy,
)
from paper_C.revision.paths import RESULTS, ensure_dirs  # noqa: E402
from shared.productivity_utils import RANDOM_STATE  # noqa: E402


def _multiclass_brier(y_true: np.ndarray, proba: np.ndarray) -> float:
    labels = [0, 1, 2]
    one_hot = np.zeros((len(y_true), len(labels)))
    for i, c in enumerate(labels):
        one_hot[:, i] = (y_true == c).astype(float)
    return float(np.mean(np.sum((one_hot - proba) ** 2, axis=1)))


def _ece(y_true: np.ndarray, proba: np.ndarray, n_bins: int = 10) -> float:
    conf = proba.max(axis=1)
    pred = proba.argmax(axis=1)
    bins = np.linspace(0, 1, n_bins + 1)
    ece = 0.0
    for i in range(n_bins):
        mask = (conf > bins[i]) & (conf <= bins[i + 1])
        if mask.sum() == 0:
            continue
        acc = (pred[mask] == y_true[mask]).mean()
        ece += mask.mean() * abs(acc - conf[mask].mean())
    return float(ece)


def _aggregate_reliability_bins(
    y_true: np.ndarray,
    proba: np.ndarray,
    n_bins: int = 10,
    min_count: int = 5,
) -> pd.DataFrame:
    conf = proba.max(axis=1)
    pred = proba.argmax(axis=1)
    acc = (pred == y_true).astype(float)
    edges = np.linspace(0, 1, n_bins + 1)
    rows = []
    for i in range(n_bins):
        mask = (conf > edges[i]) & (conf <= edges[i + 1])
        n = int(mask.sum())
        if n < min_count:
            continue
        rows.append({
            "bin_low": edges[i],
            "bin_high": edges[i + 1],
            "bin_center": (edges[i] + edges[i + 1]) / 2,
            "empirical_accuracy": float(acc[mask].mean()),
            "mean_confidence": float(conf[mask].mean()),
            "count": n,
        })
    return pd.DataFrame(rows)


def main() -> None:
    ensure_dirs()
    X, y = load_xy()
    models = build_sklearn_models("class_weighted")
    target_models = ["Random Forest", "LightGBM", "Multinomial Logit", "KNN"]
    rskf = RepeatedStratifiedKFold(n_splits=N_SPLITS, n_repeats=N_REPEATS, random_state=RANDOM_STATE)
    rows = []

    rf_proba_rows: list[np.ndarray] = []
    rf_true_rows: list[np.ndarray] = []
    for name in target_models:
        if name not in models:
            continue
        briers, eces = [], []
        for tr, te in rskf.split(X, y):
            balancing = "class_weighted" if name != "KNN" else "default"
            mdl_use = build_sklearn_models(balancing)[name]
            fitted = _fit_model(clone(mdl_use), X.iloc[tr], y.iloc[tr], name, balancing)
            try:
                proba = fitted.predict_proba(X.iloc[te])
                y_te = y.iloc[te].values
                briers.append(_multiclass_brier(y_te, proba))
                eces.append(_ece(y_te, proba))
                if name == "Random Forest":
                    rf_proba_rows.append(proba)
                    rf_true_rows.append(y_te)
            except Exception:
                continue
        if briers:
            rows.append({
                "model": name,
                "balancing": "class_weighted" if name != "KNN" else "default",
                "cv_protocol": CV_LABEL,
                "brier_score_mean": round(float(np.mean(briers)), 4),
                "brier_score_std": round(float(np.std(briers)), 4),
                "ece_mean": round(float(np.mean(eces)), 4),
                "ece_std": round(float(np.std(eces)), 4),
                "n_folds": len(briers),
            })

    pd.DataFrame(rows).to_csv(RESULTS / "calibration_metrics.csv", index=False)

    if rf_proba_rows:
        proba_oof = np.vstack(rf_proba_rows)
        y_oof = np.concatenate(rf_true_rows)
        bins_df = _aggregate_reliability_bins(y_oof, proba_oof)
        bins_df["model"] = "Random Forest"
        bins_df["cv_protocol"] = CV_LABEL
        bins_df.to_csv(RESULTS / "calibration_reliability_bins.csv", index=False)

    print(pd.DataFrame(rows).to_string(index=False) if rows else "No calibration metrics computed.")


if __name__ == "__main__":
    main()
