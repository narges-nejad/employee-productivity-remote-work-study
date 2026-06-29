<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Revision Results</div>

# 1. Purpose

Outputs from `code/paper_C/revision/` and `scripts/reproduce_paper_C_revision.sh`.

# 2. Key files

| File | Description |
|------|-------------|
| `reproduction_log.md` | Match/mismatch vs original `paper_C_level.tex` tables |
| `model_results_all_folds.csv` | Fold-level metrics (5×5 repeated stratified CV) |
| `model_results_ci.csv` | Bootstrap 95% CIs |
| `balancing_audit.csv` | Model × balancing protocol flags |
| `resampling_comparison_all_folds.csv` | ROS/RUS/SMOTE/SMOTENC comparison |
| `calibration_metrics.csv` | Brier and ECE (5×5 OOF) |
| `calibration_figure_note.md` | Calibration figure caption guidance |
| `final_empirical_summary_for_manuscript.md` | Manuscript-safe empirical claims |
| `nested_cv_status.md` | Nested CV not implemented (Path B) |
| `figure_label_audit.md` | Figure title/protocol PASS/REVIEW audit |
| `table_note_audit.md` | LaTeX table note audit |
| `qc_checklist.md` | Automated quality-control report |
| `source_package_readiness_note.md` | Journal source-package readiness (incl. MD upload steps) |
| `management_decision_adaptation_log.md` | MD journal adaptation change log |
| `management_decision_submission_checklist.md` | Emerald MD submission checklist |
| `management_decision_word_count.md` | Inclusive word-count assessment |
| `management_decision_declarations.md` | Draft ScholarOne declarations |
| `management_decision_overclaiming_audit.md` | MD variant overclaiming audit (PASS) |
| `management_decision_micro_polish_log.md` | MD micro-polish change log |
| `management_decision_guideline_compliance_log.md` | MD Emerald guideline compliance log |
| `management_decision_style_polish_log.md` | MD style prose polish log |

Figures: `../figures/paper_C/revised/`

# 3. Interpretation notes

- Main benchmark: **5×5 repeated stratified CV** with fixed hyperparameters; nested CV **not** run.
- Random Forest, CatBoost, and LightGBM form a leading cluster; CIs overlap — rankings not decisive.
- KNN hold-out figure is **not** class-weighted (accuracy leader comparator only).
