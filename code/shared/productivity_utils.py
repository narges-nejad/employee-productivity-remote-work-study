"""Shared utilities for NSW Remote Working Survey analysis."""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RANDOM_STATE = 42
DEFAULT_2021_CSV_CANDIDATES = (
    "data/raw/2021_rws.csv",
    "Dataset - Ruth Menjivar/2021_rws.csv",
)

LIKERT_MAP_5 = {
    "strongly disagree": 1,
    "somewhat disagree": 2,
    "neither agree nor disagree": 3,
    "somewhat agree": 4,
    "strongly agree": 5,
}

FEASIBILITY_CODE_MAP = {
    "Low remote feasibility": 0,
    "Mixed remote feasibility": 1,
    "High remote feasibility": 2,
}

OCC_MAJOR_8_ORDER = [
    "Managers",
    "Professionals",
    "Technicians and trades",
    "Community and personal service",
    "Clerical and administrative",
    "Sales",
    "Machinery operators and drivers",
    "Labourers",
]


def xl_col_to_index(col_letters: str) -> int:
    col_letters = col_letters.strip().upper()
    n = 0
    for ch in col_letters:
        n = n * 26 + (ord(ch) - ord("A") + 1)
    return n - 1


def parse_productivity_sentence(s) -> float:
    if pd.isna(s):
        return np.nan
    txt = str(s).replace("\u2019", "'").replace("\x92", "'").strip().lower()
    if "about the same" in txt or "about same" in txt:
        return 0.0
    m = re.search(r"(\d+)\s*%", txt)
    if not m:
        return np.nan
    pct = float(m.group(1)) / 100.0
    if "more productive" in txt:
        return pct
    if "less productive" in txt:
        return -pct
    return np.nan


def productivity_class_from_score(score) -> float:
    if pd.isna(score):
        return np.nan
    if score < 0:
        return 1
    if score > 0:
        return 2
    return 0


def clean_remote_percent(x) -> float:
    if pd.isna(x):
        return np.nan
    txt = str(x).strip().lower()
    m = re.search(r"(\d+)", txt)
    return float(m.group(1)) if m else np.nan


def categorize_remote_feasibility_simple(text) -> float:
    """Match notebook final df_clean rebuild (3-class numeric)."""
    if pd.isna(text):
        return np.nan
    t = str(text).lower()
    if any(k in t for k in ["manufacturing", "construction", "retail", "hospitality", "healthcare"]):
        return 0
    if any(k in t for k in ["technology", "software", "developer", "engineer", "data", "finance"]):
        return 2
    return 1


def map_likert(series: pd.Series) -> pd.Series:
    return series.astype(str).str.strip().str.lower().map(LIKERT_MAP_5)


def load_nsw_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path, encoding="latin-1", low_memory=False)


def resolve_2021_csv(root: Path | None = None) -> Path:
    """Return the 2021 NSW CSV path, checking standard replication locations."""
    base = root or PROJECT_ROOT
    for rel in DEFAULT_2021_CSV_CANDIDATES:
        candidate = base / rel
        if candidate.exists():
            return candidate
    searched = ", ".join(str(base / rel) for rel in DEFAULT_2021_CSV_CANDIDATES)
    raise FileNotFoundError(
        "2021 NSW Remote Working Survey CSV not found. "
        f"Searched: {searched}. "
        "Download from Data.NSW and save as data/raw/2021_rws.csv "
        "(see data/raw/README.md)."
    )


def occ_major_from_label(label: str) -> str:
    if pd.isna(label):
        return np.nan
    text = str(label).strip()
    if " - " in text:
        prefix = text.split(" - ", 1)[0]
        prefix = prefix.replace(" workers", "").replace(" worker", "")
        return prefix.strip()
    mapping = {
        "Clerical and administrative ": "Clerical and administrative",
        "Community and personal service ": "Community and personal service",
        "Sales ": "Sales",
        "Technicians and trades ": "Technicians and trades",
    }
    return mapping.get(text, text.strip())


def build_2021_dataset(csv_path: Path) -> pd.DataFrame:
    df = load_nsw_csv(csv_path)
    dd_idx = xl_col_to_index("DD")
    out = pd.DataFrame(index=df.index)
    out["productivity_raw"] = df.iloc[:, dd_idx]
    out["productivity_score"] = out["productivity_raw"].apply(parse_productivity_sentence)
    out["productivity_class"] = out["productivity_score"].apply(productivity_class_from_score)

    out["remote_pct_last_year"] = df.iloc[:, xl_col_to_index("J")].apply(clean_remote_percent)
    out["preferred_remote_pct_last_year"] = df.iloc[:, xl_col_to_index("K")].apply(clean_remote_percent)
    out["remote_pct_this_year"] = df.iloc[:, xl_col_to_index("L")].apply(clean_remote_percent)
    out["hours_working_remote"] = pd.to_numeric(df.iloc[:, xl_col_to_index("AR")], errors="coerce")
    out["hours_working_onsite"] = pd.to_numeric(df.iloc[:, xl_col_to_index("AM")], errors="coerce")

    likert_cols = {
        "U": "policy_fit_5pt",
        "V": "autonomy_amount_remote_5pt",
        "W": "autonomy_days_remote_5pt",
        "AD": "collaboration_remote_5pt",
        "AA": "org_preparedness_5pt",
        "Z": "org_encouraged_remote_5pt",
        "AF": "breaks_remote_5pt",
        "CP": "feel_better_remote_5pt",
        "CR": "feel_better_inperson_5pt",
    }
    for xl, name in likert_cols.items():
        out[name] = map_likert(df.iloc[:, xl_col_to_index(xl)])

    out["industry_raw"] = df.iloc[:, xl_col_to_index("E")]
    out["occupation_raw"] = df.iloc[:, xl_col_to_index("F")]
    out["industry_3cat"] = out["industry_raw"].apply(categorize_remote_feasibility_simple)
    out["occupation_3cat"] = out["occupation_raw"].apply(categorize_remote_feasibility_simple)
    out["occ_major_8"] = out["occupation_raw"].apply(occ_major_from_label)
    out["survey_wave"] = 2021
    out = out.dropna(subset=["productivity_class"]).copy()
    out["productivity_class"] = out["productivity_class"].astype(int)
    return out


def build_2021_audit_dataset(csv_path: Path) -> pd.DataFrame:
    """Analytic sample plus audit/demographic fields (not used as ML predictors)."""
    df = load_nsw_csv(csv_path)
    base = build_2021_dataset(csv_path)
    audit = pd.DataFrame(index=base.index)
    audit["birth_year"] = pd.to_numeric(df.loc[base.index].iloc[:, xl_col_to_index("B")], errors="coerce")
    audit["gender"] = df.loc[base.index].iloc[:, xl_col_to_index("C")].astype(str).str.strip()
    audit["household_type"] = df.loc[base.index].iloc[:, xl_col_to_index("H")].astype(str).str.strip()
    audit["metro_regional"] = df.loc[base.index].iloc[:, xl_col_to_index("I")].astype(str).str.strip()
    audit["organisation_size"] = df.loc[base.index].iloc[:, xl_col_to_index("G")].astype(str).str.strip()
    audit["age"] = 2021 - audit["birth_year"]
    audit["age_band"] = pd.cut(
        audit["age"],
        bins=[0, 34, 44, 54, 200],
        labels=["<=34", "35-44", "45-54", "55+"],
    ).astype(str)
    audit["caregiving_proxy"] = audit["household_type"].str.contains(
        "children|dependent|car", case=False, na=False
    ).astype(int)
    return pd.concat([base.reset_index(drop=True), audit.reset_index(drop=True)], axis=1)
