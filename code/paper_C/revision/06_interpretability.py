#!/usr/bin/env python3
"""Interpretability: permutation importance (CV), SHAP, partial dependence."""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.inspection import permutation_importance
from sklearn.model_selection import RepeatedStratifiedKFold

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))

from paper_C.revision.cv_config import CV_LABEL, N_REPEATS, N_SPLITS  # noqa: E402
from paper_C.revision.eval_framework import build_sklearn_models, load_xy  # noqa: E402
from paper_C.revision.paths import FEATURE_BLOCKS, FEATURE_RENAME, FIGURES, RESULTS, ensure_dirs  # noqa: E402
from shared.productivity_utils import RANDOM_STATE  # noqa: E402


def permutation_cv(X, y, model_name: str = "Random Forest") -> pd.DataFrame:
    model = build_sklearn_models("class_weighted")[model_name]
    rskf = RepeatedStratifiedKFold(n_splits=N_SPLITS, n_repeats=N_REPEATS, random_state=RANDOM_STATE)
    imp_accum = np.zeros(X.shape[1])
    imp_sq = np.zeros(X.shape[1])
    n = 0
    for tr, te in rskf.split(X, y):
        mdl = clone(model)
        mdl.fit(X.iloc[tr], y.iloc[tr])
        result = permutation_importance(
            mdl, X.iloc[te], y.iloc[te],
            n_repeats=5, random_state=RANDOM_STATE,
            scoring="balanced_accuracy", n_jobs=-1,
        )
        imp_accum += result.importances_mean
        imp_sq += result.importances_mean ** 2
        n += 1
    imp_mean = imp_accum / n
    imp_std = np.sqrt(imp_sq / n - imp_mean ** 2)
    df = pd.DataFrame({
        "predictor": X.columns,
        "importance_mean": imp_mean,
        "importance_std": imp_std,
    })
    return df.sort_values("importance_mean", ascending=False)


def shap_analysis(X, y) -> None:
    try:
        import shap
    except ImportError:
        print("SHAP not installed; skipping SHAP figures.")
        return

    model_name = "Random Forest"
    mdl = clone(build_sklearn_models("class_weighted")[model_name])
    mdl.fit(X, y)
    clf = mdl.named_steps["clf"]
    prep = mdl.named_steps["prep"]
    X_t = prep.transform(X)
    feature_names = list(X.columns)

    explainer = shap.TreeExplainer(clf)
    sv = explainer.shap_values(X_t)
    feature_names = list(X.columns)

    if isinstance(sv, list):
        mean_abs_global = np.mean([np.abs(s).mean(axis=0) for s in sv], axis=0)
        sv_plot = np.mean(sv, axis=0)
    elif isinstance(sv, np.ndarray) and sv.ndim == 3:
        mean_abs_global = np.abs(sv).mean(axis=(0, 2))
        sv_plot = sv.mean(axis=2)
    else:
        mean_abs_global = np.abs(sv).mean(axis=0)
        sv_plot = sv

    order = np.argsort(mean_abs_global)[::-1]
    top_idx = order[:12]

    plt.figure(figsize=(8, 6))
    plt.barh(
        [feature_names[i] for i in top_idx[::-1]],
        mean_abs_global[top_idx[::-1]],
        color="#4C72B0",
    )
    plt.xlabel("Mean |SHAP| (averaged across classes)")
    plt.title(f"SHAP feature importance — {model_name} (exploratory, full-sample fit)")
    plt.tight_layout()
    plt.savefig(FIGURES / "shap_bar_best_model.png", dpi=150, bbox_inches="tight")
    plt.close()

    plt.figure(figsize=(10, 6))
    shap.summary_plot(
        sv_plot, X_t, feature_names=feature_names, show=False, max_display=12,
    )
    plt.title(f"SHAP summary — {model_name} (exploratory)")
    plt.tight_layout()
    plt.savefig(FIGURES / "shap_summary_best_model.png", dpi=150, bbox_inches="tight")
    plt.close()


def block_importance(X, y) -> pd.DataFrame:
    from paper_C.revision.eval_framework import compute_fold_metrics
    from sklearn.model_selection import StratifiedKFold
    rows = []
    model = build_sklearn_models("class_weighted")["Random Forest"]
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    for block, keys in FEATURE_BLOCKS.items():
        cols = [FEATURE_RENAME[k] for k in keys]
        Xb = X[cols]
        scores = []
        for tr, te in skf.split(Xb, y):
            mdl = clone(model)
            mdl.fit(Xb.iloc[tr], y.iloc[tr])
            pred = mdl.predict(Xb.iloc[te])
            scores.append(compute_fold_metrics(y.iloc[te], pred)["balanced_accuracy"])
        rows.append({"block": block, "mean_balanced_accuracy": np.mean(scores)})
    return pd.DataFrame(rows)


def main() -> None:
    ensure_dirs()
    X, y = load_xy()
    perm = permutation_cv(X, y)
    perm.to_csv(RESULTS / "permutation_importance_cv.csv", index=False)

    plt.figure(figsize=(8, 5))
    top = perm.head(10)
    plt.barh(top["predictor"], top["importance_mean"], xerr=top["importance_std"], capsize=3)
    plt.xlabel("Mean decrease in balanced accuracy")
    plt.title(f"Permutation importance ({CV_LABEL}, balanced-accuracy scoring)")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(FIGURES / "permutation_importance_cv.png", dpi=150)
    plt.close()

    blocks = block_importance(X, y)
    blocks.to_csv(RESULTS / "block_importance.csv", index=False)
    plt.figure(figsize=(7, 4))
    plt.bar(blocks["block"], blocks["mean_balanced_accuracy"])
    plt.xticks(rotation=30, ha="right")
    plt.ylabel("Balanced accuracy")
    plt.title("Block-level predictive contribution")
    plt.tight_layout()
    plt.savefig(FIGURES / "block_importance.png", dpi=150)
    plt.close()

    shap_analysis(X, y)
    print("Interpretability outputs saved.")


if __name__ == "__main__":
    main()
