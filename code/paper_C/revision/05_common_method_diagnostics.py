#!/usr/bin/env python3
"""Common-method variance diagnostics and feature-block ablation."""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy.stats import chi2_contingency
from sklearn.base import clone
from sklearn.decomposition import PCA
from sklearn.model_selection import RepeatedStratifiedKFold
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))

from paper_C.revision.cv_config import CV_LABEL, N_REPEATS, N_SPLITS  # noqa: E402
from paper_C.revision.eval_framework import (  # noqa: E402
    bootstrap_ci,
    build_sklearn_models,
    compute_fold_metrics,
    load_xy,
)
from paper_C.revision.paths import (  # noqa: E402
    FEATURE_BLOCKS,
    FEATURE_RENAME,
    FEATURES,
    FIGURES,
    RESULTS,
    ensure_dirs,
)
from shared.productivity_utils import RANDOM_STATE, build_2021_audit_dataset, resolve_2021_csv  # noqa: E402


def cramers_v(table: np.ndarray) -> float:
    chi2, _, _, _ = chi2_contingency(table)
    n = table.sum()
    r, k = table.shape
    return float(np.sqrt(chi2 / (n * min(r - 1, k - 1))))


def bivariate_feel_better(df: pd.DataFrame) -> dict:
    col = FEATURE_RENAME["feel_better_remote_5pt"]
    ct = pd.crosstab(df[col], df["productivity_class"])
    v = cramers_v(ct.values)
    return {"chi2_table_shape": ct.shape, "cramers_v": round(v, 4), "crosstab": ct}


def harman_test(X: pd.DataFrame) -> dict:
    X_imp = X.fillna(X.median())
    X_std = StandardScaler().fit_transform(X_imp)
    pca = PCA().fit(X_std)
    first_pct = 100 * pca.explained_variance_ratio_[0]
    cum3 = 100 * np.cumsum(pca.explained_variance_ratio_)[2]
    return {
        "pc1_eigenvalue": round(float(pca.explained_variance_[0]), 4),
        "pc1_variance_pct": round(float(first_pct), 2),
        "cumulative_pc1_pc3_pct": round(float(cum3), 2),
    }


def marker_correlations(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    outcome = df["productivity_class"]
    for marker in ["metro_regional", "organisation_size"]:
        if marker not in df.columns:
            continue
        ct = pd.crosstab(df[marker], outcome)
        rows.append({
            "marker": marker,
            "cramers_v_with_outcome": round(cramers_v(ct.values), 4),
            "n_categories": ct.shape[0],
        })
    return pd.DataFrame(rows)


def _run_block_cv(Xb: pd.DataFrame, y: pd.Series, model) -> list[dict]:
    rskf = RepeatedStratifiedKFold(n_splits=N_SPLITS, n_repeats=N_REPEATS, random_state=RANDOM_STATE)
    metrics_list = []
    for tr, te in rskf.split(Xb, y):
        mdl = clone(model)
        mdl.fit(Xb.iloc[tr], y.iloc[tr])
        pred = mdl.predict(Xb.iloc[te])
        metrics_list.append(compute_fold_metrics(y.iloc[te], pred))
    return metrics_list


def block_ablation(X_full: pd.DataFrame, y: pd.Series) -> pd.DataFrame:
    blocks = {
        "work_structure": FEATURE_BLOCKS["work_structure"],
        "job_context": FEATURE_BLOCKS["job_context"],
        "org_support": FEATURE_BLOCKS["org_support"],
        "autonomy_collaboration": FEATURE_BLOCKS["autonomy_collaboration"],
        "wellbeing": FEATURE_BLOCKS["wellbeing"],
        "all_except_wellbeing": [f for f in FEATURES if f not in FEATURE_BLOCKS["wellbeing"]],
        "full_16": FEATURES,
    }
    model = build_sklearn_models("class_weighted")["Random Forest"]
    rows = []
    for block_name, keys in blocks.items():
        cols = [FEATURE_RENAME[k] for k in keys]
        Xb = X_full[cols]
        metrics_list = _run_block_cv(Xb, y, model)
        f1_vals = np.array([m["macro_f1"] for m in metrics_list])
        bal_vals = np.array([m["balanced_accuracy"] for m in metrics_list])
        f1_lo, f1_hi = bootstrap_ci(f1_vals)
        bal_lo, bal_hi = bootstrap_ci(bal_vals)
        rows.append({
            "block": block_name,
            "n_features": len(cols),
            "macro_f1_mean": round(float(f1_vals.mean()), 4),
            "macro_f1_std": round(float(f1_vals.std()), 4),
            "macro_f1_ci_low": round(f1_lo, 4),
            "macro_f1_ci_high": round(f1_hi, 4),
            "balanced_accuracy_mean": round(float(bal_vals.mean()), 4),
            "balanced_accuracy_std": round(float(bal_vals.std()), 4),
            "balanced_accuracy_ci_low": round(bal_lo, 4),
            "balanced_accuracy_ci_high": round(bal_hi, 4),
            "n_folds": len(metrics_list),
        })
    return pd.DataFrame(rows)


def incremental_blocks(X_full: pd.DataFrame, y: pd.Series) -> pd.DataFrame:
    order = ["work_structure", "job_context", "org_support", "autonomy_collaboration", "wellbeing"]
    cumulative = []
    rows = []
    model = build_sklearn_models("class_weighted")["Random Forest"]
    for block in order:
        cumulative.extend(FEATURE_BLOCKS[block])
        cols = [FEATURE_RENAME[k] for k in cumulative]
        Xb = X_full[cols]
        metrics_list = _run_block_cv(Xb, y, model)
        f1_vals = np.array([m["macro_f1"] for m in metrics_list])
        bal_vals = np.array([m["balanced_accuracy"] for m in metrics_list])
        f1_lo, f1_hi = bootstrap_ci(f1_vals)
        bal_lo, bal_hi = bootstrap_ci(bal_vals)
        rows.append({
            "step": block,
            "n_features": len(cols),
            "macro_f1_mean": round(float(f1_vals.mean()), 4),
            "macro_f1_std": round(float(f1_vals.std()), 4),
            "macro_f1_ci_low": round(f1_lo, 4),
            "macro_f1_ci_high": round(f1_hi, 4),
            "balanced_accuracy_mean": round(float(bal_vals.mean()), 4),
            "balanced_accuracy_std": round(float(bal_vals.std()), 4),
            "balanced_accuracy_ci_low": round(bal_lo, 4),
            "balanced_accuracy_ci_high": round(bal_hi, 4),
        })
    return pd.DataFrame(rows)


def plot_feel_better(df: pd.DataFrame) -> None:
    col = FEATURE_RENAME["feel_better_remote_5pt"]
    plot_df = df.groupby([col, "productivity_class"]).size().reset_index(name="count")
    plot_df["class_label"] = plot_df["productivity_class"].map({0: "Same", 1: "Less", 2: "More"})
    plt.figure(figsize=(8, 5))
    sns.barplot(data=plot_df, x=col, y="count", hue="class_label")
    plt.xlabel("Feel better working remotely (1-5)")
    plt.ylabel("Count")
    plt.title("Productivity class by affective item")
    plt.tight_layout()
    plt.savefig(FIGURES / "feel_better_remote_by_productivity_class.png", dpi=150)
    plt.close()


BLOCK_LABELS = {
    "work_structure": "Work structure",
    "job_context": "Job context",
    "org_support": "Org. support",
    "autonomy_collaboration": "Autonomy/collaboration",
    "wellbeing": "Well-being/affect",
    "all_except_wellbeing": "All except well-being",
    "full_16": "Full model",
}


def plot_block_ablation(ablation: pd.DataFrame) -> None:
    labels = [BLOCK_LABELS.get(b, b) for b in ablation["block"]]
    x = np.arange(len(ablation))
    fig, ax = plt.subplots(figsize=(11, 6))
    ax.bar(
        x - 0.2,
        ablation["macro_f1_mean"],
        width=0.4,
        label="Macro F1",
        yerr=ablation["macro_f1_std"],
        capsize=3,
    )
    ax.bar(
        x + 0.2,
        ablation["balanced_accuracy_mean"],
        width=0.4,
        label="Balanced accuracy",
        yerr=ablation["balanced_accuracy_std"],
        capsize=3,
    )
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=11, rotation=35, ha="right")
    ax.tick_params(axis="y", labelsize=11)
    ax.legend(fontsize=11)
    ax.set_title("Feature-block ablation", fontsize=13)
    fig.subplots_adjust(bottom=0.22)
    fig.savefig(FIGURES / "block_ablation_results.png", dpi=150, bbox_inches="tight")
    fig.savefig(FIGURES / "feature_block_performance.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    ensure_dirs()
    df = build_2021_audit_dataset(resolve_2021_csv(ROOT))
    df.rename(columns=FEATURE_RENAME, inplace=True)
    X, y = load_xy()

    biv = bivariate_feel_better(df)
    harman = harman_test(X)
    markers = marker_correlations(df)
    ablation = block_ablation(X, y)
    incremental = incremental_blocks(X, y)

    ablation.to_csv(RESULTS / "block_ablation_results.csv", index=False)
    incremental.to_csv(RESULTS / "incremental_block_results.csv", index=False)

    lines = [
        "# Common-Method and Construct-Overlap Diagnostics",
        "",
        "## Bivariate: Feel_Better_Remote × productivity class",
        f"- Cramér's V: **{biv['cramers_v']}**",
        "",
        biv["crosstab"].to_string(),
        "",
        "## Harman / PCA diagnostic (exploratory)",
        f"- PC1 eigenvalue: {harman['pc1_eigenvalue']}",
        f"- PC1 variance (%): {harman['pc1_variance_pct']}%",
        f"- Cumulative PC1–PC3 variance (%): {harman['cumulative_pc1_pc3_pct']}%",
        "",
        "*Caveat: Harman's test and single-factor PCA are limited and not definitive for CMV.*",
        "",
        "## Marker-variable associations",
        "",
        markers.to_string(index=False) if len(markers) else "No markers analyzed.",
        "",
        "## Feature-block ablation (macro F1, class-weighted RF)",
        "",
        ablation.to_string(index=False),
        "",
        "## Incremental block analysis",
        "",
        incremental.to_string(index=False),
    ]
    (RESULTS / "common_method_diagnostics.md").write_text("\n".join(lines), encoding="utf-8")

    plot_feel_better(df)
    plot_block_ablation(ablation)
    print("CMV diagnostics complete.")


if __name__ == "__main__":
    main()
