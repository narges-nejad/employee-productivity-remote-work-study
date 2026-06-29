#!/usr/bin/env python3
"""Alternative outcome specifications: ordinal, regression, binary."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import ElasticNet
from sklearn.metrics import (
    average_precision_score,
    balanced_accuracy_score,
    cohen_kappa_score,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import cross_val_score, StratifiedKFold
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))

from paper_C.revision.eval_framework import build_sklearn_models, load_xy, make_preprocess  # noqa: E402
from paper_C.revision.paths import RESULTS, ensure_dirs  # noqa: E402
from shared.productivity_utils import RANDOM_STATE, build_2021_dataset, resolve_2021_csv  # noqa: E402


def ordinal_models(X, y):
    from mord import LogisticAT, LogisticIT
    rows = []
    prep = make_preprocess()
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    for name, cls in [("Ordinal LogisticAT", LogisticAT), ("Ordinal LogisticIT", LogisticIT)]:
        pipe = Pipeline([("prep", prep), ("clf", cls())])
        maes, kappas = [], []
        for tr, te in skf.split(X, y):
            pipe.fit(X.iloc[tr], y.iloc[tr])
            pred = pipe.predict(X.iloc[te])
            maes.append(mean_absolute_error(y.iloc[te], pred))
            kappas.append(cohen_kappa_score(y.iloc[te], pred, weights="quadratic"))
        rows.append({
            "outcome_type": "ordinal_3class",
            "model": name,
            "mae": round(np.mean(maes), 4),
            "quadratic_kappa": round(np.mean(kappas), 4),
        })
    return rows


def regression_models(X, y_score):
    rows = []
    prep = make_preprocess()
    models = {
        "Elastic Net": ElasticNet(alpha=0.01, l1_ratio=0.5, random_state=RANDOM_STATE, max_iter=5000),
        "Random Forest Reg": RandomForestRegressor(n_estimators=300, max_depth=8, random_state=RANDOM_STATE, n_jobs=-1),
        "Gradient Boosting Reg": GradientBoostingRegressor(n_estimators=200, max_depth=3, random_state=RANDOM_STATE),
    }
    try:
        from xgboost import XGBRegressor
        models["XGBoost Reg"] = XGBRegressor(n_estimators=200, max_depth=4, random_state=RANDOM_STATE, verbosity=0)
    except ImportError:
        pass
    from sklearn.model_selection import KFold
    kf = KFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    for name, reg in models.items():
        pipe = Pipeline([("prep", prep), ("reg", reg)])
        maes, rmses, r2s, rhos, pears = [], [], [], [], []
        for tr, te in kf.split(X):
            pipe.fit(X.iloc[tr], y_score.iloc[tr])
            y_true = np.asarray(y_score.iloc[te])
            pred = np.asarray(pipe.predict(X.iloc[te]))
            maes.append(mean_absolute_error(y_true, pred))
            rmses.append(np.sqrt(mean_squared_error(y_true, pred)))
            r2s.append(r2_score(y_true, pred))
            rhos.append(spearmanr(y_true, pred).statistic)
            pears.append(pearsonr(y_true, pred).statistic)
        rows.append({
            "outcome_type": "signed_score_regression",
            "model": name,
            "mae": round(np.mean(maes), 4),
            "rmse": round(np.mean(rmses), 4),
            "r2": round(np.mean(r2s), 4),
            "spearman_rho": round(np.mean(rhos), 4),
            "pearson_r": round(np.mean(pears), 4),
        })
    return rows


def binary_models(X, y, positive_class: int, label: str):
    y_bin = (y == positive_class).astype(int)
    rows = []
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    models = build_sklearn_models("class_weighted")
    for name, mdl in list(models.items())[:8]:
        auprcs, bals = [], []
        for tr, te in skf.split(X, y_bin):
            mdl.fit(X.iloc[tr], y_bin.iloc[tr])
            pred = mdl.predict(X.iloc[te])
            try:
                proba = mdl.predict_proba(X.iloc[te])[:, 1]
                auprcs.append(average_precision_score(y_bin.iloc[te], proba))
            except Exception:
                auprcs.append(np.nan)
            bals.append(balanced_accuracy_score(y_bin.iloc[te], pred))
        rows.append({
            "outcome_type": label,
            "model": name,
            "auprc": round(np.nanmean(auprcs), 4),
            "balanced_accuracy": round(np.mean(bals), 4),
        })
    return rows


def write_sanity_checks(df: pd.DataFrame, y: pd.Series, y_score: pd.Series) -> None:
    class_means = y_score.groupby(y).mean()
    class_order_ok = class_means.get(1, 0) < class_means.get(0, 0) < class_means.get(2, 0)
    score_range = (float(y_score.min()), float(y_score.max()))
    class_corr = spearmanr(y, y_score).statistic

    lines = [
        "# Alternative Outcome Sanity Checks",
        "",
        "## Signed productivity score by class",
        "",
        "| Class | Label | Mean score |",
        "|---:|---|---:|",
    ]
    for cls, label in [(0, "Same"), (1, "Less"), (2, "More")]:
        lines.append(f"| {cls} | {label} | {class_means.get(cls, float('nan')):.4f} |")
    lines += [
        "",
        f"- Monotonic ordering (Less < Same < More): **{'PASS' if class_order_ok else 'CHECK'}**",
        f"- Score range: **{score_range[0]:.3f} to {score_range[1]:.3f}** (expected −0.50 to +0.50)",
        f"- Spearman(class, signed score): **{class_corr:.4f}** (expected > 0)",
        "",
        "## Interpretation",
        "",
        "After fixing index alignment in regression correlations, Spearman ρ should be "
        "positive and consistent with positive R². Weak rank correlation despite modest R² "
        "can occur when predictions compress toward the mean while still capturing variance.",
        "",
    ]
    (RESULTS / "alternative_outcome_sanity_checks.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    ensure_dirs()
    df = build_2021_dataset(resolve_2021_csv(ROOT))
    X, y = load_xy()
    y_score = df["productivity_score"]

    rows = []
    rows.extend(ordinal_models(X, y))
    rows.extend(regression_models(X, y_score))
    rows.extend(binary_models(X, y, 2, "binary_more_vs_not"))
    rows.extend(binary_models(X, y, 1, "binary_less_vs_not"))

    out = pd.DataFrame(rows)
    out.to_csv(RESULTS / "alternative_outcome_results.csv", index=False)
    write_sanity_checks(df, y, y_score)
    print(out.to_string(index=False))


if __name__ == "__main__":
    main()
