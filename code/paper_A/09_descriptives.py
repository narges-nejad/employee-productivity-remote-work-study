#!/usr/bin/env python3
"""Export descriptive statistics by survey wave for A-level Table 2."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
POOLED = ROOT / "data_processed" / "paper_A" / "nsw_harmonized_pooled.csv"
OUT = ROOT / "tables" / "paper_A" / "table2_descriptives_by_wave.csv"
CLASS_OUT = ROOT / "tables" / "paper_A" / "table2_productivity_by_wave.csv"


def main():
    df = pd.read_csv(POOLED)
    desc = df.groupby("survey_wave").agg(
        n=("productivity_class", "size"),
        pct_less=("productivity_class", lambda s: round((s == 1).mean(), 3)),
        pct_same=("productivity_class", lambda s: round((s == 0).mean(), 3)),
        pct_more=("productivity_class", lambda s: round((s == 2).mean(), 3)),
        mean_remote_recent=("remote_pct_recent", "mean"),
        mean_preference_fit=("preference_fit", "mean"),
        mean_collaboration=("collaboration_remote", "mean"),
        mean_org_preparedness=("org_preparedness", "mean"),
    ).reset_index()
    desc["mean_remote_recent"] = desc["mean_remote_recent"].round(1)
    desc["mean_preference_fit"] = desc["mean_preference_fit"].round(1)
    desc["mean_collaboration"] = desc["mean_collaboration"].round(2)
    desc["mean_org_preparedness"] = desc["mean_org_preparedness"].round(2)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    desc.to_csv(OUT, index=False)

    class_counts = (
        df.groupby(["survey_wave", "productivity_class"])
        .size()
        .reset_index(name="n")
    )
    class_counts.to_csv(CLASS_OUT, index=False)
    print(desc.to_string(index=False))
    print(f"\nWrote {OUT} and {CLASS_OUT}")


if __name__ == "__main__":
    main()
