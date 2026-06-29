"""Shared paths and constants for revision pipeline."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RESULTS = ROOT / "results"
FIGURES = ROOT / "figures" / "paper_C" / "revised"
TABLES = ROOT / "tables" / "paper_C" / "revised"
CODE = ROOT / "code"

FEATURES = [
    "remote_pct_last_year",
    "remote_pct_this_year",
    "preferred_remote_pct_last_year",
    "hours_working_remote",
    "hours_working_onsite",
    "industry_3cat",
    "occupation_3cat",
    "policy_fit_5pt",
    "autonomy_amount_remote_5pt",
    "autonomy_days_remote_5pt",
    "collaboration_remote_5pt",
    "org_preparedness_5pt",
    "org_encouraged_remote_5pt",
    "breaks_remote_5pt",
    "feel_better_remote_5pt",
    "feel_better_inperson_5pt",
]

FEATURE_RENAME = {
    "remote_pct_last_year": "Remote_Pct_Last_Year",
    "remote_pct_this_year": "Remote_Pct_This_Year",
    "preferred_remote_pct_last_year": "Preferred_Remote_Pct_Last_Year",
    "hours_working_remote": "Hours_Working_Remote",
    "hours_working_onsite": "Hours_Working_Onsite",
    "industry_3cat": "Industry_3cat",
    "occupation_3cat": "Occupation_3cat",
    "policy_fit_5pt": "Policy_Fit_5pt",
    "autonomy_amount_remote_5pt": "Autonomy_Amount_Remote_5pt",
    "autonomy_days_remote_5pt": "Autonomy_Days_Remote_5pt",
    "collaboration_remote_5pt": "Collaboration_Remote_5pt",
    "org_preparedness_5pt": "Org_Preparedness_5pt",
    "org_encouraged_remote_5pt": "Org_Encouraged_Remote_5pt",
    "breaks_remote_5pt": "Breaks_Remote_5pt",
    "feel_better_remote_5pt": "Feel_Better_Remote_5pt",
    "feel_better_inperson_5pt": "Feel_Better_InPerson_5pt",
}

FEATURE_BLOCKS = {
    "work_structure": [
        "remote_pct_last_year",
        "remote_pct_this_year",
        "preferred_remote_pct_last_year",
        "hours_working_remote",
        "hours_working_onsite",
    ],
    "job_context": ["industry_3cat", "occupation_3cat"],
    "org_support": ["policy_fit_5pt", "org_preparedness_5pt", "org_encouraged_remote_5pt"],
    "autonomy_collaboration": [
        "autonomy_amount_remote_5pt",
        "autonomy_days_remote_5pt",
        "collaboration_remote_5pt",
    ],
    "wellbeing": ["breaks_remote_5pt", "feel_better_remote_5pt", "feel_better_inperson_5pt"],
}

WELLBEING_FEATURES = FEATURE_BLOCKS["wellbeing"]

MANUSCRIPT_EXPECTED = {
    "n_total": 1512,
    "class_distribution": {0: 330, 1: 216, 2: 966},
    "majority_baseline_accuracy_holdout": 0.639,
    "majority_baseline_balanced_accuracy": 0.333,
    "holdout": {
        "KNN": {"accuracy": 0.643, "balanced_accuracy": 0.395, "macro_f1": 0.389},
        "Random Forest": {"accuracy": 0.630, "balanced_accuracy": 0.520, "macro_f1": 0.523},
        "Gradient Boosting": {"accuracy": 0.575, "balanced_accuracy": 0.502, "macro_f1": 0.486},
        "SVM (RBF)": {"accuracy": 0.553, "balanced_accuracy": 0.494, "macro_f1": 0.477},
        "MLP": {"accuracy": 0.582, "balanced_accuracy": 0.445, "macro_f1": 0.449},
    },
    "cv": {
        "Random Forest": {"mean_macro_f1": 0.527, "mean_balanced_accuracy": 0.533, "mean_accuracy": 0.628},
        "Gradient Boosting": {"mean_macro_f1": 0.502, "mean_balanced_accuracy": 0.486, "mean_accuracy": 0.670},
        "KNN": {"mean_macro_f1": 0.436, "mean_balanced_accuracy": 0.430, "mean_accuracy": 0.664},
    },
    "permutation_top": {"Feel_Better_Remote_5pt": 0.138},
    "ablation_rf_delta_balanced_accuracy": -0.07,
}


def ensure_dirs() -> None:
    for d in (RESULTS, FIGURES, TABLES):
        d.mkdir(parents=True, exist_ok=True)
