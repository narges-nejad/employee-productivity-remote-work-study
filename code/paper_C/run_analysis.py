#!/usr/bin/env python3
"""Reproduce C-level paper analysis and export metrics/tables."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    precision_score,
    recall_score,
)
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.utils.class_weight import compute_sample_weight

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))

from shared.productivity_utils import RANDOM_STATE, build_2021_dataset, resolve_2021_csv  # noqa: E402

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


def make_preprocess():
    return Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])


def model_metrics(y_true, y_pred) -> dict:
    return {
        "accuracy": round(accuracy_score(y_true, y_pred), 4),
        "balanced_accuracy": round(balanced_accuracy_score(y_true, y_pred), 4),
        "macro_precision": round(precision_score(y_true, y_pred, average="macro", zero_division=0), 4),
        "macro_recall": round(recall_score(y_true, y_pred, average="macro", zero_division=0), 4),
        "macro_f1": round(f1_score(y_true, y_pred, average="macro", zero_division=0), 4),
        "weighted_f1": round(f1_score(y_true, y_pred, average="weighted", zero_division=0), 4),
    }


def build_models():
    prep = make_preprocess()
    return {
        "SVM (RBF)": Pipeline([
            ("prep", prep),
            ("clf", SVC(kernel="rbf", C=1.0, gamma="scale", class_weight="balanced", random_state=RANDOM_STATE)),
        ]),
        "Random Forest": Pipeline([
            ("prep", make_preprocess()),
            ("clf", RandomForestClassifier(
                n_estimators=800, max_depth=12, min_samples_split=10, min_samples_leaf=5,
                max_features="sqrt", class_weight="balanced", random_state=RANDOM_STATE, n_jobs=-1,
            )),
        ]),
        "Gradient Boosting": Pipeline([
            ("prep", make_preprocess()),
            ("clf", GradientBoostingClassifier(
                n_estimators=200, learning_rate=0.05, max_depth=3, random_state=RANDOM_STATE,
            )),
        ]),
        "KNN": Pipeline([
            ("prep", make_preprocess()),
            ("clf", KNeighborsClassifier(n_neighbors=15)),
        ]),
        "MLP": Pipeline([
            ("prep", make_preprocess()),
            ("clf", MLPClassifier(hidden_layer_sizes=(64, 32), activation="relu", max_iter=500, random_state=RANDOM_STATE)),
        ]),
    }


def main():
    csv_path = resolve_2021_csv(ROOT)
    out_data = ROOT / "data_processed" / "paper_C"
    out_tables = ROOT / "tables" / "paper_C"
    out_data.mkdir(parents=True, exist_ok=True)
    out_tables.mkdir(parents=True, exist_ok=True)

    df = build_2021_dataset(csv_path)
    df.rename(columns=FEATURE_RENAME, inplace=True)
    df.to_csv(out_data / "nsw_2021_clean.csv", index=False)

    X = df[[FEATURE_RENAME[f] for f in FEATURES]]
    y = df["productivity_class"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.30, random_state=RANDOM_STATE, stratify=y,
    )

    models = build_models()
    holdout_rows = []
    mae_mse_rows = []
    confusion_matrices = {}
    reports = {}

    for name, model in models.items():
        if name == "Gradient Boosting":
            sw = compute_sample_weight(class_weight="balanced", y=y_train)
            model.fit(X_train, y_train, clf__sample_weight=sw)
        else:
            model.fit(X_train, y_train)
        pred = model.predict(X_test)
        row = {"model": name, **model_metrics(y_test, pred)}
        holdout_rows.append(row)
        mae_mse_rows.append({
            "model": name,
            "mae": round(mean_absolute_error(y_test, pred), 3),
            "mse": round(mean_squared_error(y_test, pred), 3),
        })
        confusion_matrices[name] = confusion_matrix(y_test, pred).tolist()
        reports[name] = classification_report(y_test, pred, output_dict=True, zero_division=0)

    holdout_df = pd.DataFrame(holdout_rows)
    holdout_df.to_csv(out_tables / "table2_holdout_metrics.csv", index=False)

    mae_mse_df = pd.DataFrame(mae_mse_rows).sort_values("mae")
    mae_mse_df.to_csv(out_tables / "table_mae_mse_auxiliary.csv", index=False)

    majority_baseline = round((y_test == 2).mean(), 4)

    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    scoring = {
        "accuracy": "accuracy",
        "balanced_accuracy": "balanced_accuracy",
        "f1_macro": "f1_macro",
    }
    cv_rows = []
    for name, model in models.items():
        cv = cross_validate(model, X, y, cv=skf, scoring=scoring, n_jobs=-1)
        cv_rows.append({
            "model": name,
            "mean_accuracy": round(cv["test_accuracy"].mean(), 4),
            "sd_accuracy": round(cv["test_accuracy"].std(), 4),
            "mean_balanced_accuracy": round(cv["test_balanced_accuracy"].mean(), 4),
            "sd_balanced_accuracy": round(cv["test_balanced_accuracy"].std(), 4),
            "mean_macro_f1": round(cv["test_f1_macro"].mean(), 4),
            "sd_macro_f1": round(cv["test_f1_macro"].std(), 4),
        })
    cv_df = pd.DataFrame(cv_rows).sort_values("mean_accuracy", ascending=False)
    cv_df.to_csv(out_tables / "table5_cv_metrics.csv", index=False)

    summary = {
        "n_total": int(len(df)),
        "class_distribution": df["productivity_class"].value_counts().sort_index().to_dict(),
        "majority_baseline_accuracy": majority_baseline,
        "holdout_metrics": holdout_rows,
        "mae_mse_auxiliary": mae_mse_rows,
        "cv_metrics": cv_rows,
        "confusion_matrices": confusion_matrices,
        "classification_reports": reports,
    }
    (out_tables / "metrics_summary.json").write_text(json.dumps(summary, indent=2))

    print(f"Saved clean data: {out_data / 'nsw_2021_clean.csv'}")
    print(f"Saved metrics: {out_tables / 'metrics_summary.json'}")
    print(f"Majority baseline accuracy: {majority_baseline}")
    print(holdout_df.to_string(index=False))


if __name__ == "__main__":
    main()
