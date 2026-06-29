#!/usr/bin/env python3
"""Data audit for NSW 2021 analytic sample."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))

from paper_C.revision.paths import FEATURE_RENAME, FEATURES, RESULTS, ensure_dirs  # noqa: E402
from shared.productivity_utils import build_2021_audit_dataset, resolve_2021_csv  # noqa: E402

CLASS_LABELS = {0: "Same", 1: "Less", 2: "More"}


def audit_predictors(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for key in FEATURES:
        col = FEATURE_RENAME[key]
        s = df[col]
        rows.append({
            "variable": col,
            "feature_key": key,
            "n_nonmissing": int(s.notna().sum()),
            "n_missing": int(s.isna().sum()),
            "pct_missing": round(100 * s.isna().mean(), 2),
            "dtype": str(s.dtype),
            "min": round(float(s.min()), 4) if s.notna().any() and np.issubdtype(s.dtype, np.number) else "",
            "max": round(float(s.max()), 4) if s.notna().any() and np.issubdtype(s.dtype, np.number) else "",
            "median": round(float(s.median()), 4) if s.notna().any() and np.issubdtype(s.dtype, np.number) else "",
            "mean": round(float(s.mean()), 4) if s.notna().any() and np.issubdtype(s.dtype, np.number) else "",
        })
    return pd.DataFrame(rows)


def main() -> None:
    ensure_dirs()
    csv_path = resolve_2021_csv(ROOT)
    df = build_2021_audit_dataset(csv_path)
    df.rename(columns=FEATURE_RENAME, inplace=True)

    audit_df = audit_predictors(df)
    audit_df.to_csv(RESULTS / "data_audit.csv", index=False)

    class_dist = df["productivity_class"].value_counts().sort_index()
    score_desc = df["productivity_score"].describe()

    lines = [
        "# Data Audit — NSW Remote Working Survey 2021",
        "",
        f"**Source:** `{csv_path}`",
        f"**Analytic N:** {len(df)}",
        "",
        "## Outcome: productivity_class",
        "",
        "| Class | Label | N | % |",
        "|-------|-------|---:|---:|",
    ]
    for cls, n in class_dist.items():
        lines.append(f"| {cls} | {CLASS_LABELS[cls]} | {n} | {100*n/len(df):.1f}% |")

    lines += [
        "",
        "## Signed productivity score",
        "",
        f"- Mean: {score_desc['mean']:.3f}",
        f"- SD: {score_desc['std']:.3f}",
        f"- Median: {score_desc['50%']:.3f}",
        f"- Min: {score_desc['min']:.2f}",
        f"- Max: {score_desc['max']:.2f}",
        "",
        "## Industry 3-cat distribution",
        "",
        df["Industry_3cat"].value_counts().sort_index().to_string(),
        "",
        "## Occupation 3-cat distribution",
        "",
        df[FEATURE_RENAME["occupation_3cat"]].value_counts().sort_index().to_string(),
        "",
        "## Demographics (audit only, not predictors)",
        "",
        f"- Gender categories: {df['gender'].nunique()}",
        f"- Age bands: {df['age_band'].value_counts().to_dict()}",
        f"- Metro/Regional: {df['metro_regional'].value_counts().head(5).to_dict()}",
        f"- Caregiving proxy (household): {df['caregiving_proxy'].value_counts().to_dict()}",
        "",
        "## Predictor missingness",
        "",
        "See `data_audit.csv` for per-variable detail.",
        "",
        f"Variables with any missing: {audit_df.loc[audit_df['n_missing'] > 0, 'variable'].tolist() or 'None'}",
    ]

    (RESULTS / "data_audit.md").write_text("\n".join(lines), encoding="utf-8")
    df.to_csv(ROOT / "data_processed" / "paper_C" / "nsw_2021_audit.csv", index=False)
    print(f"Wrote {RESULTS / 'data_audit.csv'} and {RESULTS / 'data_audit.md'}")


if __name__ == "__main__":
    main()
