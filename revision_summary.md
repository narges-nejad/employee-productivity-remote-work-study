# Revision Summary — Responsible People-Analytics Paper Upgrade

## Final polish (latest)

Publication-ready figure labels, interpretation safeguards, and manuscript-safe summary added.

- Calibration plot aligned to 5×5 OOF bins; short title
- KNN confusion matrix no longer labeled class-weighted
- Leading-cluster language (RF, CatBoost, LightGBM) — not decisive winner
- Nested CV exclusion documented clearly
- See `results/final_empirical_summary_for_manuscript.md`

## Correction pass

The empirical pipeline underwent a **correction pass** to fix balancing bugs, align CV labels to true 5×5 repeated stratified CV, complete resampling comparison, and improve diagnostics/reporting.

### Key fixes
- **`default` vs `class_weighted`:** True default (no class weights) now distinct from class-weighted protocol
- **CV protocol:** Centralized in `cv_config.py` (5 folds × 5 repeats)
- **Harman/PCA:** PC1 variance from `explained_variance_ratio_` (25.35%)
- **Block ablation:** Aligned to 5×5 CV with bootstrap CIs
- **Nested CV:** Not implemented — see `results/nested_cv_status.md`

### Interpretation (main benchmark)

Random Forest, CatBoost, and LightGBM form a leading cluster with very similar class-balanced performance. Random Forest has the highest mean macro F1 under the class-weighted 5×5 repeated-CV protocol, while CatBoost and LightGBM are nearly tied on balanced accuracy. Because confidence intervals overlap, model rankings should not be interpreted as decisive.

Nested cross-validation was not implemented in this correction pass. The main benchmark uses 5×5 repeated stratified cross-validation with fixed/limited model specifications. Therefore, the results should be interpreted as a robust benchmark of class-balanced separability under transparent model settings, not as optimized leaderboard performance. No manuscript claim should state that nested CV or full hyperparameter tuning was used.

The objective is not leaderboard optimization but responsible evaluation of separability, class imbalance, and construct validity in employee-survey data.

## Key empirical findings

| Finding | Result |
|---------|--------|
| Original paper reproduced | **PASS** (`results/reproduction_log.md`) |
| Main CV protocol | **5x5 repeated stratified CV** |
| Model comparison | Leading cluster (RF, CatBoost, LightGBM); overlapping CIs |
| Nested hyperparameter CV | **Not implemented** |
| Feel-better-remote × class | Cramér's **V ≈ 0.325** |
| Resampling | Full ROS/RUS/SMOTE/SMOTENC grid — modest separability unchanged |

| Leading cluster (class-weighted, macro F1) | RF 0.522; CatBoost 0.517; LightGBM 0.511 |
| CI overlap | Yes — rankings not decisive |

## Claims now supported
- Modest class-balanced separability under responsible metrics
- Leading cluster of tabular models with overlapping performance
- Affective/well-being items dominate structural workplace signal
- Construct overlap **consistent with** (not proven) common-method variance

## Claims explicitly avoided
- Objective productivity prediction
- Deployable individual-level HR classification
- Proven common-method variance
- Nested-CV-optimized or decisively best model claims

## Manuscript status

**No manuscript rewrite in polish pass.** Use `results/final_empirical_summary_for_manuscript.md` for the next rewrite.

## Reproduce

```bash
bash scripts/reproduce_paper_C_revision.sh
```
