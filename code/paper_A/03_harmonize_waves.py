#!/usr/bin/env python3
"""Harmonize NSW 2020 and 2021 survey waves for A-level analysis."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))

from shared.productivity_utils import (  # noqa: E402
    RANDOM_STATE,
    build_2021_dataset,
    clean_remote_percent,
    load_nsw_csv,
    map_likert,
    occ_major_from_label,
    parse_productivity_sentence,
    productivity_class_from_score,
    xl_col_to_index,
)


def build_2020_dataset(csv_path: Path) -> pd.DataFrame:
    df = load_nsw_csv(csv_path)
    out = pd.DataFrame(index=df.index)

    # Productivity column: last column in 2020 file
    prod_col = [c for c in df.columns if "productivity" in c.lower() and "compare" in c.lower()][0]
    out["productivity_raw"] = df[prod_col]
    out["productivity_score"] = out["productivity_raw"].apply(parse_productivity_sentence)
    out["productivity_class"] = out["productivity_score"].apply(productivity_class_from_score)

    out["remote_pct_last_year"] = df.iloc[:, [i for i, c in enumerate(df.columns) if "remote working last year" in c.lower()][0]].apply(clean_remote_percent)
    out["remote_pct_recent"] = df.iloc[:, [i for i, c in enumerate(df.columns) if "last 3 months" in c.lower() and "remote working" in c.lower() and "how much" in c.lower()][0]].apply(clean_remote_percent)
    out["preferred_remote_pct"] = df.iloc[:, [i for i, c in enumerate(df.columns) if "preferred to work remotely last year" in c.lower()][0]].apply(clean_remote_percent)

    out["org_encouraged"] = map_likert(df.iloc[:, [i for i, c in enumerate(df.columns) if "encouraged people to work remotely" in c.lower()][-1]])
    out["org_preparedness"] = map_likert(df.iloc[:, [i for i, c in enumerate(df.columns) if "well prepared" in c.lower()][-1]])
    out["collaboration_remote"] = map_likert(df.iloc[:, [i for i, c in enumerate(df.columns) if "collaborate with colleagues" in c.lower()][-1]])

    out["hours_working_remote"] = pd.to_numeric(
        df.iloc[:, [i for i, c in enumerate(df.columns) if "remote work" in c.lower() and "hours" in c.lower() and "working" in c.lower()][0]],
        errors="coerce",
    )
    out["hours_working_onsite"] = pd.to_numeric(
        df.iloc[:, [i for i, c in enumerate(df.columns) if "employer's workplace" in c.lower() and "working" in c.lower()][0]],
        errors="coerce",
    )

    occ_col = [c for c in df.columns if c.strip().lower().startswith("which of the following best describes your current occupation") and "detailed" not in c.lower()][0]
    out["occupation_raw"] = df[occ_col]
    out["occ_major_8"] = out["occupation_raw"].apply(occ_major_from_label)
    out["industry_raw"] = df[[c for c in df.columns if "industry" in c.lower() and "detailed" not in c.lower()][0]]

    out["survey_wave"] = 2020
    out["policy_fit"] = np.nan
    out["autonomy_amount"] = np.nan
    out["autonomy_days"] = np.nan
    out["feel_better_remote"] = np.nan
    out["feel_better_inperson"] = np.nan
    out["breaks_remote"] = np.nan

    out = out.dropna(subset=["productivity_class"]).copy()
    out["productivity_class"] = out["productivity_class"].astype(int)
    out["preference_fit"] = (out["remote_pct_recent"] - out["preferred_remote_pct"]).abs()
    return out


def harmonize_2021(df21: pd.DataFrame) -> pd.DataFrame:
    h = df21.copy()
    h["remote_pct_recent"] = h["remote_pct_this_year"]
    h["preferred_remote_pct"] = h["preferred_remote_pct_last_year"]
    h["policy_fit"] = h["policy_fit_5pt"]
    h["autonomy_amount"] = h["autonomy_amount_remote_5pt"]
    h["autonomy_days"] = h["autonomy_days_remote_5pt"]
    h["org_encouraged"] = h["org_encouraged_remote_5pt"]
    h["org_preparedness"] = h["org_preparedness_5pt"]
    h["collaboration_remote"] = h["collaboration_remote_5pt"]
    h["feel_better_remote"] = h["feel_better_remote_5pt"]
    h["feel_better_inperson"] = h["feel_better_inperson_5pt"]
    h["breaks_remote"] = h["breaks_remote_5pt"]
    h["preference_fit"] = (h["remote_pct_this_year"] - h["preferred_remote_pct_last_year"]).abs()
    return h


def main():
    path20 = ROOT / "Dataset - Ruth Menjivar" / "2020_rws.csv"
    path21 = ROOT / "Dataset - Ruth Menjivar" / "2021_rws.csv"
    out_dir = ROOT / "data_processed" / "paper_A"
    out_dir.mkdir(parents=True, exist_ok=True)

    df20 = build_2020_dataset(path20)
    df21_raw = build_2021_dataset(path21)
    df21 = harmonize_2021(df21_raw)

    common_cols = [
        "survey_wave", "productivity_raw", "productivity_score", "productivity_class",
        "remote_pct_last_year", "remote_pct_recent", "preferred_remote_pct", "preference_fit",
        "policy_fit", "autonomy_amount", "autonomy_days",
        "org_encouraged", "org_preparedness", "collaboration_remote",
        "feel_better_remote", "feel_better_inperson", "breaks_remote",
        "hours_working_remote", "hours_working_onsite",
        "industry_raw", "occupation_raw", "occ_major_8",
    ]

    pooled = pd.concat([df20[common_cols], df21[common_cols]], ignore_index=True)
    pooled.to_csv(out_dir / "nsw_harmonized_pooled.csv", index=False)

    desc = pooled.groupby("survey_wave").agg(
        n=("productivity_class", "size"),
        pct_more=("productivity_class", lambda s: round((s == 2).mean(), 3)),
        mean_remote_recent=("remote_pct_recent", "mean"),
        mean_collaboration=("collaboration_remote", "mean"),
        mean_org_preparedness=("org_preparedness", "mean"),
    ).reset_index()
    desc.to_csv(ROOT / "tables" / "paper_A" / "table2_descriptives_by_wave.csv", index=False)

    print(f"Pooled N={len(pooled)} (2020={len(df20)}, 2021={len(df21)})")
    print(desc.to_string(index=False))


if __name__ == "__main__":
    main()
