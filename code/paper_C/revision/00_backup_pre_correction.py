#!/usr/bin/env python3
"""Backup Phase 1 revision outputs before correction pass."""
from __future__ import annotations

import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BACKUP = ROOT / "results" / "pre_correction_backup"
FIGURES = ROOT / "figures" / "paper_C" / "revised"

RESULT_FILES = [
    "model_results_all_folds.csv",
    "model_results_summary.csv",
    "model_results_ci.csv",
    "block_ablation_results.csv",
    "incremental_block_results.csv",
    "common_method_diagnostics.md",
    "alternative_outcome_results.csv",
    "fairness_audit.csv",
    "permutation_importance_cv.csv",
    "qc_checklist.md",
]

FIGURE_FILES = [
    "model_comparison_macro_f1.png",
    "model_comparison_balanced_accuracy.png",
    "block_ablation_results.png",
    "feature_block_performance.png",
    "shap_summary_best_model.png",
    "calibration_plot.png",
]


def main() -> None:
    BACKUP.mkdir(parents=True, exist_ok=True)
    (BACKUP / "figures").mkdir(exist_ok=True)
    copied = []
    for name in RESULT_FILES:
        src = ROOT / "results" / name
        if src.exists():
            shutil.copy2(src, BACKUP / name)
            copied.append(f"results/{name}")
    for name in FIGURE_FILES:
        src = FIGURES / name
        if src.exists():
            shutil.copy2(src, BACKUP / "figures" / name)
            copied.append(f"figures/paper_C/revised/{name}")

    note = f"""# Pre-Correction Backup

Timestamp (UTC): {datetime.now(timezone.utc).isoformat()}

These files are Phase 1 revision pipeline outputs preserved before the empirical correction pass.

## Files copied

{chr(10).join(f'- `{p}`' for p in copied) if copied else '- (none found)'}

## Known issues in these backups

- Default and class-weighted results were identical (balancing bug)
- Main benchmark used 5x3 CV but some labels said 5x5
- Harman variance calculation was incorrect
- Block ablation used 3-fold CV
- Resampling comparison incomplete (SMOTE only)
- Nested CV not implemented
"""
    (BACKUP / "backup_note.md").write_text(note, encoding="utf-8")
    print(f"Backed up {len(copied)} files to {BACKUP}")


if __name__ == "__main__":
    main()
