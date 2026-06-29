#!/usr/bin/env python3
"""Balancing protocol metadata and audit table."""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))

from paper_C.revision.cv_config import RESAMPLING_SETTINGS, SAMPLER_NAMES  # noqa: E402
from paper_C.revision.eval_framework import MODEL_REGISTRY  # noqa: E402
from paper_C.revision.paths import RESULTS, ensure_dirs  # noqa: E402


def build_balancing_audit() -> pd.DataFrame:
    rows = []
    for balancing in RESAMPLING_SETTINGS:
        for model_name, meta in MODEL_REGISTRY.items():
            if balancing.startswith("resample_") and model_name in ("Majority Class", "Stratified Random"):
                continue
            cw = balancing == "class_weighted" and meta["supports_class_weight"]
            legacy = balancing == "legacy_paper" and meta.get("legacy_class_weight", False)
            resampling = balancing.startswith("resample_")
            sampler = SAMPLER_NAMES.get(balancing)
            notes = meta.get("notes", "")
            if balancing == "default" and not meta["supports_class_weight"]:
                notes = (notes + "; no class_weight parameter").strip("; ")
            if resampling and model_name == "Multinomial Logit":
                notes = (notes + "; may fail with some samplers").strip("; ")
            rows.append({
                "model": model_name,
                "balancing": balancing,
                "supports_class_weight": meta["supports_class_weight"],
                "class_weight_applied": cw or legacy or (model_name == "Gradient Boosting" and balancing in ("class_weighted", "legacy_paper")) or (model_name == "XGBoost" and balancing == "class_weighted"),
                "resampling_applied": resampling,
                "sampler": sampler if resampling else None,
                "notes": notes,
            })
    return pd.DataFrame(rows)


def main() -> None:
    ensure_dirs()
    audit = build_balancing_audit()
    audit.to_csv(RESULTS / "balancing_audit.csv", index=False)
    print(f"Wrote {RESULTS / 'balancing_audit.csv'} ({len(audit)} rows)")


if __name__ == "__main__":
    main()
