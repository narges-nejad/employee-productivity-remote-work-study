#!/usr/bin/env python3
"""Main repeated-CV model benchmark (default + class_weighted, 5x5)."""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))

from paper_C.revision.balancing_audit import build_balancing_audit  # noqa: E402
from paper_C.revision.cv_config import N_REPEATS, N_SPLITS  # noqa: E402
from paper_C.revision.eval_framework import (  # noqa: E402
    bootstrap_ci,
    load_xy,
    rank_models,
    run_legacy_holdout,
    run_repeated_cv,
    summarize_cv_results,
)
from paper_C.revision.paths import RESULTS, TABLES, ensure_dirs  # noqa: E402


def main() -> None:
    ensure_dirs()
    audit = build_balancing_audit()
    audit.to_csv(RESULTS / "balancing_audit.csv", index=False)

    X, y = load_xy()
    print(f"Running repeated CV: default + class_weighted ({N_SPLITS}x{N_REPEATS}, all models)...")
    fold_df = run_repeated_cv(
        X, y,
        balancing_settings=["default", "class_weighted"],
        n_splits=N_SPLITS,
        n_repeats=N_REPEATS,
    )
    fold_df.to_csv(RESULTS / "model_results_all_folds.csv", index=False)

    summary = summarize_cv_results(fold_df)
    summary.to_csv(RESULTS / "model_results_summary.csv", index=False)

    for metric in ("macro_f1", "balanced_accuracy"):
        ranked = rank_models(fold_df, metric)
        ranked.to_csv(RESULTS / f"model_rankings_{metric}.csv", index=False)

    ci_rows = []
    ok = fold_df[fold_df.get("error", pd.Series(dtype=str)).isna()] if "error" in fold_df.columns else fold_df
    for (bal, model), grp in ok.groupby(["balancing", "model"]):
        for metric in ("macro_f1", "balanced_accuracy", "accuracy"):
            if metric not in grp.columns:
                continue
            lo, hi = bootstrap_ci(grp[metric].values)
            ci_rows.append({
                "balancing": bal, "model": model, "metric": metric,
                "mean": grp[metric].mean(), "std": grp[metric].std(),
                "ci_low": lo, "ci_high": hi,
            })
    pd.DataFrame(ci_rows).to_csv(RESULTS / "model_results_ci.csv", index=False)

    holdout = run_legacy_holdout(X, y)
    holdout.to_csv(TABLES / "holdout_legacy_comparability.csv", index=False)

    print("Benchmark complete.")
    print(fold_df.groupby(["balancing", "model"])["macro_f1"].mean().sort_values(ascending=False).head(10))


if __name__ == "__main__":
    main()
