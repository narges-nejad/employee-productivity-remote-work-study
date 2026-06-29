#!/usr/bin/env python3
"""Resampling comparison: ROS, RUS, SMOTE, SMOTENC for core models (5x5 CV)."""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))

from paper_C.revision.cv_config import (  # noqa: E402
    N_REPEATS,
    N_SPLITS,
    RESAMPLING_SETTINGS,
    RESAMPLE_CORE_MODELS,
)
from paper_C.revision.eval_framework import (  # noqa: E402
    bootstrap_ci,
    load_xy,
    run_repeated_cv,
    summarize_cv_results,
)
from paper_C.revision.paths import RESULTS, ensure_dirs  # noqa: E402


def main() -> None:
    ensure_dirs()
    X, y = load_xy()
    settings = [s for s in RESAMPLING_SETTINGS if s.startswith("resample_") or s in ("default", "class_weighted")]
    print(f"Resampling comparison: {settings}, models={RESAMPLE_CORE_MODELS}, {N_SPLITS}x{N_REPEATS}...")
    fold_df = run_repeated_cv(
        X, y,
        balancing_settings=settings,
        n_splits=N_SPLITS,
        n_repeats=N_REPEATS,
        model_filter=RESAMPLE_CORE_MODELS,
    )
    fold_df.to_csv(RESULTS / "resampling_comparison_all_folds.csv", index=False)

    summary = summarize_cv_results(fold_df)
    summary.to_csv(RESULTS / "resampling_comparison_summary.csv", index=False)

    ci_rows = []
    ok = fold_df[fold_df.get("error", pd.Series(dtype=str)).isna()] if "error" in fold_df.columns else fold_df
    for (bal, model), grp in ok.groupby(["balancing", "model"]):
        for metric in ("macro_f1", "balanced_accuracy"):
            if metric not in grp.columns:
                continue
            lo, hi = bootstrap_ci(grp[metric].values)
            ci_rows.append({
                "balancing": bal, "model": model, "metric": metric,
                "mean": grp[metric].mean(), "std": grp[metric].std(),
                "ci_low": lo, "ci_high": hi,
            })
    if ci_rows:
        pd.DataFrame(ci_rows).to_csv(RESULTS / "resampling_comparison_ci.csv", index=False)

    print("Resampling comparison complete.")
    if "macro_f1" in ok.columns:
        print(ok.groupby(["balancing", "model"])["macro_f1"].mean().sort_values(ascending=False).head(12))


if __name__ == "__main__":
    main()
