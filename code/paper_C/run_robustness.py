#!/usr/bin/env python3
"""C-level robustness checks: permutation importance and no-well-being models."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split
from sklearn.utils.class_weight import compute_sample_weight

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))

from shared.productivity_utils import RANDOM_STATE, build_2021_dataset, resolve_2021_csv  # noqa: E402
from paper_C.run_analysis import (  # noqa: E402
    FEATURES,
    FEATURE_RENAME,
    build_models,
    model_metrics,
)

WELLBEING_FEATURES = [
    "breaks_remote_5pt",
    "feel_better_remote_5pt",
    "feel_better_inperson_5pt",
]

RECOMMENDED_MODEL = "Random Forest"


def load_xy(feature_keys: list[str] | None = None):
    keys = feature_keys or FEATURES
    df = build_2021_dataset(resolve_2021_csv(ROOT))
    df.rename(columns=FEATURE_RENAME, inplace=True)
    cols = [FEATURE_RENAME[k] for k in keys]
    x = df[cols]
    y = df["productivity_class"]
    return x, y


def class_recalls(y_true, y_pred) -> dict[str, float]:
    recalls = {}
    for cls, label in [(0, "same"), (1, "less"), (2, "more")]:
        mask = y_true == cls
        if mask.sum() == 0:
            recalls[label] = np.nan
        else:
            recalls[label] = round(float((y_pred[mask] == cls).mean()), 4)
    return recalls


def evaluate_models(x, y, feature_set: str) -> pd.DataFrame:
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.30, random_state=RANDOM_STATE, stratify=y,
    )
    rows = []
    for name, model in build_models().items():
        if name == "Gradient Boosting":
            sw = compute_sample_weight(class_weight="balanced", y=y_train)
            model.fit(x_train, y_train, clf__sample_weight=sw)
        else:
            model.fit(x_train, y_train)
        pred = model.predict(x_test)
        metrics = model_metrics(y_test, pred)
        recalls = class_recalls(y_test.values, pred)
        rows.append({
            "feature_set": feature_set,
            "model": name,
            "accuracy": metrics["accuracy"],
            "balanced_accuracy": metrics["balanced_accuracy"],
            "macro_f1": metrics["macro_f1"],
            "recall_same": recalls["same"],
            "recall_less": recalls["less"],
            "recall_more": recalls["more"],
        })
    return pd.DataFrame(rows)


def run_permutation_importance(out_path: Path) -> pd.DataFrame:
    x, y = load_xy()
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.30, random_state=RANDOM_STATE, stratify=y,
    )
    model = build_models()[RECOMMENDED_MODEL]
    model.fit(x_train, y_train)

    result = permutation_importance(
        model,
        x_test,
        y_test,
        n_repeats=10,
        random_state=RANDOM_STATE,
        scoring="balanced_accuracy",
        n_jobs=-1,
    )

    rows = []
    for i, col in enumerate(x.columns):
        rows.append({
            "rank": 0,
            "predictor": col,
            "importance_mean": round(float(result.importances_mean[i]), 4),
            "importance_std": round(float(result.importances_std[i]), 4),
        })
    imp_df = pd.DataFrame(rows).sort_values("importance_mean", ascending=False)
    imp_df["rank"] = range(1, len(imp_df) + 1)
    top10 = imp_df.head(10).copy()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    top10.to_csv(out_path, index=False)
    return top10


def run_wellbeing_robustness(out_path: Path) -> pd.DataFrame:
    reduced_keys = [f for f in FEATURES if f not in WELLBEING_FEATURES]
    x_full, y = load_xy()
    x_reduced, _ = load_xy(reduced_keys)

    full_df = evaluate_models(x_full, y, "full_16_features")
    reduced_df = evaluate_models(x_reduced, y, "no_wellbeing_13_features")
    combined = pd.concat([full_df, reduced_df], ignore_index=True)

    pivot_rows = []
    for model in full_df["model"].unique():
        full_row = full_df[full_df["model"] == model].iloc[0]
        red_row = reduced_df[reduced_df["model"] == model].iloc[0]
        pivot_rows.append({
            "model": model,
            "full_accuracy": full_row["accuracy"],
            "no_wellbeing_accuracy": red_row["accuracy"],
            "delta_accuracy": round(red_row["accuracy"] - full_row["accuracy"], 4),
            "full_balanced_accuracy": full_row["balanced_accuracy"],
            "no_wellbeing_balanced_accuracy": red_row["balanced_accuracy"],
            "delta_balanced_accuracy": round(
                red_row["balanced_accuracy"] - full_row["balanced_accuracy"], 4
            ),
            "full_macro_f1": full_row["macro_f1"],
            "no_wellbeing_macro_f1": red_row["macro_f1"],
            "delta_macro_f1": round(red_row["macro_f1"] - full_row["macro_f1"], 4),
            "full_recall_same": full_row["recall_same"],
            "no_wellbeing_recall_same": red_row["recall_same"],
            "full_recall_less": full_row["recall_less"],
            "no_wellbeing_recall_less": red_row["recall_less"],
            "full_recall_more": full_row["recall_more"],
            "no_wellbeing_recall_more": red_row["recall_more"],
        })

    out_df = pd.DataFrame(pivot_rows)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_df.to_csv(out_path, index=False)
    combined.to_csv(out_path.with_name("robustness_without_wellbeing_detail.csv"), index=False)
    return out_df


def main():
    out_tables = ROOT / "tables" / "paper_C"
    imp = run_permutation_importance(out_tables / "permutation_importance.csv")
    rob = run_wellbeing_robustness(out_tables / "robustness_without_wellbeing.csv")

    print("=== Top 10 permutation importance (Random Forest, hold-out) ===")
    print(imp.to_string(index=False))
    print("\n=== Robustness: full vs no well-being ===")
    print(rob.to_string(index=False))


if __name__ == "__main__":
    main()
