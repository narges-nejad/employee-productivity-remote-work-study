#!/usr/bin/env python3
"""Interpretable ML baseline on pooled harmonized NSW data (GB + RF)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report,
    f1_score,
)
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.utils.class_weight import compute_sample_weight

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))

from shared.productivity_utils import RANDOM_STATE  # noqa: E402

POOLED = ROOT / "data_processed" / "paper_A" / "nsw_harmonized_pooled.csv"
OUT_JSON = ROOT / "tables" / "paper_A" / "table3_ml_metrics.json"
OUT_CSV = ROOT / "tables" / "paper_A" / "table3_ml_metrics.csv"

NUMERIC = [
    "remote_pct_recent",
    "preference_fit",
    "collaboration_remote",
    "org_preparedness",
    "org_encouraged",
    "hours_working_remote",
    "hours_working_onsite",
    "policy_fit",
    "autonomy_amount",
    "autonomy_days",
    "feel_better_remote",
    "feel_better_inperson",
    "breaks_remote",
]
CATEGORICAL = ["occ_major_8", "survey_wave"]


def build_xy(df: pd.DataFrame):
    work = df.dropna(subset=["productivity_class"]).copy()
    work["survey_wave"] = work["survey_wave"].astype(str)
    x = work[NUMERIC + CATEGORICAL]
    y = work["productivity_class"].astype(int)
    return x, y


def make_pipeline(model):
    pre = ColumnTransformer([
        ("num", Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]), NUMERIC),
        ("cat", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]), CATEGORICAL),
    ])
    return Pipeline([("pre", pre), ("clf", model)])


def eval_model(name: str, pipe, x_train, x_test, y_train, y_test):
    sw = compute_sample_weight(class_weight="balanced", y=y_train)
    pipe.fit(x_train, y_train, clf__sample_weight=sw)
    pred = pipe.predict(x_test)
    return {
        "model": name,
        "accuracy": round(float(accuracy_score(y_test, pred)), 4),
        "balanced_accuracy": round(float(balanced_accuracy_score(y_test, pred)), 4),
        "macro_f1": round(float(f1_score(y_test, pred, average="macro")), 4),
        "classification_report": classification_report(y_test, pred, output_dict=True, zero_division=0),
    }


def main():
    df = pd.read_csv(POOLED)
    x, y = build_xy(df)
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.30, random_state=RANDOM_STATE, stratify=y
    )

    models = {
        "Random Forest": RandomForestClassifier(
            n_estimators=200, random_state=RANDOM_STATE, class_weight="balanced"
        ),
        "Gradient Boosting": GradientBoostingClassifier(random_state=RANDOM_STATE),
    }

    holdout = []
    cv_rows = []
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)

    for name, est in models.items():
        pipe = make_pipeline(est)
        holdout.append(eval_model(name, pipe, x_train, x_test, y_train, y_test))

        cv = cross_validate(
            pipe,
            x,
            y,
            cv=skf,
            scoring={"acc": "accuracy", "bal_acc": "balanced_accuracy", "macro_f1": "f1_macro"},
            n_jobs=-1,
        )
        cv_rows.append({
            "model": name,
            "mean_accuracy": round(float(np.mean(cv["test_acc"])), 4),
            "sd_accuracy": round(float(np.std(cv["test_acc"])), 4),
            "mean_balanced_accuracy": round(float(np.mean(cv["test_bal_acc"])), 4),
            "mean_macro_f1": round(float(np.mean(cv["test_macro_f1"])), 4),
        })

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    payload = {"holdout": holdout, "cv": cv_rows, "n_total": int(len(x))}
    OUT_JSON.write_text(json.dumps(payload, indent=2))
    pd.DataFrame(holdout)[["model", "accuracy", "balanced_accuracy", "macro_f1"]].to_csv(OUT_CSV, index=False)
    print(json.dumps(payload, indent=2))
    print(f"\nWrote {OUT_JSON} and {OUT_CSV}")


if __name__ == "__main__":
    main()
