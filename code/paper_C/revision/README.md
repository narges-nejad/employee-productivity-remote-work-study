# Paper C Revision Pipeline

Scripts for the responsible people-analytics paper upgrade (`paper_revised.tex`).

## Run order

```bash
bash scripts/reproduce_paper_C_revision.sh
```

| Script | Output |
|--------|--------|
| `00_backup_pre_correction.py` | `results/pre_correction_backup/` |
| `01_data_audit.py` | `results/data_audit.csv`, `results/data_audit.md` |
| `02_reproduce_original.py` | `results/reproduction_log.md`, original `tables/paper_C/` |
| `03_main_benchmark.py` | `results/model_results_*.csv`, `results/balancing_audit.csv` |
| `03_resampling_comparison.py` | `results/resampling_comparison_*.csv` |
| `03_calibration.py` | `results/calibration_metrics.csv`, OOF reliability bins |
| `04_ordinal_and_alternative_outcomes.py` | `results/alternative_outcome_results.csv`, sanity checks |
| `05_common_method_diagnostics.py` | `results/common_method_diagnostics.md`, block ablation |
| `06_interpretability.py` | `results/permutation_importance_cv.csv`, SHAP figures |
| `07_fairness_responsible_use.py` | `results/fairness_audit.csv`, `fairness_audit_notes.md` |
| `03b_modern_dl_optional.py` | `results/deep_tabular_robustness.csv` |
| `08_make_tables_figures.py` | Figures, LaTeX tables, label audits |
| `10_final_polish.py` | Manuscript-safe summary, nested CV doc, revision summaries |
| `09_qc_checklist.py` | `results/qc_checklist.md` |

Shared modules: `eval_framework.py`, `paths.py`, `cv_config.py`.

## Cross-validation configuration

All revision CV outputs use **`cv_config.py`**: 5 folds × 5 repeats (`CV_LABEL = "5x5 repeated stratified CV"`).

**Nested CV was not implemented.** Main evidence uses fixed/limited model specifications under 5×5 repeated stratified CV — not hyperparameter-tuned leaderboard performance. See `results/nested_cv_status.md`.

## Model comparison interpretation

Random Forest, CatBoost, and LightGBM form a **leading cluster** with overlapping confidence intervals. Rankings should not be interpreted as decisive. See `results/final_empirical_summary_for_manuscript.md`.

## Balancing protocols

| Setting | Description |
|---------|-------------|
| `default` | No class weights or sample weights |
| `class_weighted` | `class_weight="balanced"` (or equivalent) where supported |
| `resample_*` | ROS, RUS, SMOTE, SMOTENC via flat `ImbPipeline` |

KNN does not support class weighting in scikit-learn; hold-out confusion matrix is labeled as accuracy leader only.

See `results/balancing_audit.csv` for model × protocol flags.

## Wrapper script

```bash
python3 scripts/02_reproduce_original.py
```

Calls `code/paper_C/revision/02_reproduce_original.py`.
