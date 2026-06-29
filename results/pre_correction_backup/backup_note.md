# Pre-Correction Backup

Timestamp (UTC): 2026-06-26T15:45:19.601548+00:00

These files are Phase 1 revision pipeline outputs preserved before the empirical correction pass.

## Files copied

- `results/model_results_all_folds.csv`
- `results/model_results_summary.csv`
- `results/model_results_ci.csv`
- `results/block_ablation_results.csv`
- `results/incremental_block_results.csv`
- `results/common_method_diagnostics.md`
- `results/alternative_outcome_results.csv`
- `results/fairness_audit.csv`
- `results/permutation_importance_cv.csv`
- `results/qc_checklist.md`
- `figures/paper_C/revised/model_comparison_macro_f1.png`
- `figures/paper_C/revised/model_comparison_balanced_accuracy.png`
- `figures/paper_C/revised/block_ablation_results.png`
- `figures/paper_C/revised/feature_block_performance.png`
- `figures/paper_C/revised/shap_summary_best_model.png`
- `figures/paper_C/revised/calibration_plot.png`

## Known issues in these backups

- Default and class-weighted results were identical (balancing bug)
- Main benchmark used 5x3 CV but some labels said 5x5
- Harman variance calculation was incorrect
- Block ablation used 3-fold CV
- Resampling comparison incomplete (SMOTE only)
- Nested CV not implemented
