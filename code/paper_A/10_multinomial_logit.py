#!/usr/bin/env python3
"""Baseline multinomial logit on pooled NSW harmonized data (A-level Model A)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.discrete.discrete_model import MNLogit

ROOT = Path(__file__).resolve().parents[2]
POOLED = ROOT / "data_processed" / "paper_A" / "nsw_harmonized_pooled.csv"
OUT = ROOT / "tables" / "paper_A" / "table4_multinomial_logit.csv"

PREDICTORS = [
    "remote_pct_recent",
    "preference_fit",
    "collaboration_remote",
    "org_preparedness",
    "survey_wave_2021",
]


def prepare_design(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    work = df.dropna(subset=["productivity_class"]).copy()
    work["survey_wave_2021"] = (work["survey_wave"] == 2021).astype(int)

    occ_dummies = pd.get_dummies(work["occ_major_8"], prefix="occ", drop_first=True)
    x = pd.concat([work[PREDICTORS], occ_dummies], axis=1)
    x = x.apply(pd.to_numeric, errors="coerce").astype(float)
    valid = x.notna().all(axis=1)
    x = x.loc[valid]
    y = work.loc[x.index, "productivity_class"].astype(int)
    return x, y


def export_coefficients(result, out_path: Path) -> None:
    rows = []
    contrast_labels = list(result.params.columns)
    for name in result.params.index:
        for contrast in contrast_labels:
            rows.append({
                "contrast": str(contrast),
                "predictor": name,
                "coef": round(float(result.params.loc[name, contrast]), 4),
                "std_err": round(float(result.bse.loc[name, contrast]), 4),
                "p_value": round(float(result.pvalues.loc[name, contrast]), 4),
            })
    pd.DataFrame(rows).to_csv(out_path, index=False)


def main():
    df = pd.read_csv(POOLED)
    x, y = prepare_design(df)
    x = sm.add_constant(x, has_constant="add")

    model = MNLogit(y, x)
    result = model.fit(disp=False, maxiter=200)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    export_coefficients(result, OUT)

    print(result.summary())
    print(f"\nWrote {OUT}")


if __name__ == "__main__":
    main()
