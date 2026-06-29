#!/usr/bin/env python3
"""Fairness audit by demographic subgroup (descriptive only)."""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
from sklearn.base import clone
from sklearn.metrics import balanced_accuracy_score, f1_score, recall_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))

from paper_C.revision.eval_framework import build_sklearn_models, load_xy  # noqa: E402
from paper_C.revision.paths import RESULTS, ensure_dirs  # noqa: E402
from shared.productivity_utils import RANDOM_STATE, build_2021_audit_dataset, resolve_2021_csv  # noqa: E402

MIN_CELL = 30
SUBGROUP_VARS = ["gender", "age_band", "metro_regional", "caregiving_proxy"]


def subgroup_metrics(y_true, y_pred, subgroup: str, level: str) -> dict | None:
    n = len(y_true)
    if n < MIN_CELL:
        return None
    return {
        "subgroup_var": subgroup,
        "subgroup_level": level,
        "n": n,
        "macro_f1": round(f1_score(y_true, y_pred, average="macro", zero_division=0), 4),
        "balanced_accuracy": round(balanced_accuracy_score(y_true, y_pred), 4),
        "recall_same": round(recall_score(y_true, y_pred, labels=[0], average="macro", zero_division=0), 4),
        "recall_less": round(recall_score(y_true, y_pred, labels=[1], average="macro", zero_division=0), 4),
        "recall_more": round(recall_score(y_true, y_pred, labels=[2], average="macro", zero_division=0), 4),
    }


def write_fairness_notes(meta: pd.DataFrame, rows: list[dict]) -> None:
    included = {(r["subgroup_var"], r["subgroup_level"]) for r in rows}
    excluded = []
    for var in SUBGROUP_VARS:
        if var not in meta.columns:
            excluded.append(f"{var} (column missing)")
            continue
        for level, grp_idx in meta.groupby(var).groups.items():
            if len(grp_idx) < MIN_CELL:
                excluded.append(f"{var}={level} (n={len(grp_idx)} < {MIN_CELL})")

    lines = [
        "# Fairness Audit Notes",
        "",
        "## Protocol",
        "",
        "- **Model:** Random Forest (class-weighted), hold-out split (70/30, stratified)",
        "- **Purpose:** Descriptive subgroup performance audit only — not a deployment fairness certification",
        "- **Minimum cell size:** MIN_CELL = 30",
        "",
        "## Variables audited",
        "",
        ", ".join(f"`{v}`" for v in SUBGROUP_VARS),
        "",
        "## Metrics reported",
        "",
        "Macro F1, balanced accuracy, per-class recall (Same / Less / More).",
        "",
        "## Included subgroups",
        "",
    ]
    if rows:
        for r in rows:
            lines.append(f"- {r['subgroup_var']}={r['subgroup_level']} (n={r['n']})")
    else:
        lines.append("- None met minimum cell size in hold-out test set.")

    lines += [
        "",
        "## Excluded subgroups",
        "",
    ]
    for item in excluded:
        lines.append(f"- {item}")

    lines += [
        "",
        "## Disclaimer",
        "",
        "These results describe model behaviour on self-reported survey outcomes in a convenience sample. "
        "They must not be interpreted as evidence of equitable treatment or suitability for HR decision-making.",
        "",
    ]
    (RESULTS / "fairness_audit_notes.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    ensure_dirs()
    df = build_2021_audit_dataset(resolve_2021_csv(ROOT))
    from paper_C.revision.paths import FEATURE_RENAME
    df.rename(columns=FEATURE_RENAME, inplace=True)
    X, y = load_xy()
    X_tr, X_te, y_tr, y_te, idx_tr, idx_te = train_test_split(
        X, y, df.index, test_size=0.30, random_state=RANDOM_STATE, stratify=y,
    )
    model = build_sklearn_models("class_weighted")["Random Forest"]
    model.fit(X_tr, y_tr)
    pred = model.predict(X_te)
    meta = df.loc[idx_te]

    rows = []
    for var in SUBGROUP_VARS:
        if var not in meta.columns:
            continue
        for level, grp_idx in meta.groupby(var).groups.items():
            mask = meta.index.isin(grp_idx)
            m = subgroup_metrics(y_te[mask], pred[mask], var, str(level))
            if m:
                rows.append(m)

    out = pd.DataFrame(rows)
    out.to_csv(RESULTS / "fairness_audit.csv", index=False)
    write_fairness_notes(meta, rows)
    print(out.to_string(index=False) if len(out) else "No subgroups met minimum cell size.")


if __name__ == "__main__":
    main()
