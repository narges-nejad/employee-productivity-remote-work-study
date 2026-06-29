# Revision Correction Log

Empirical pipeline correction pass — completed before manuscript rewrite.

## Final polish pass

- Calibration figure: OOF-based reliability diagram, short title
- KNN confusion matrix: not labeled class-weighted
- Figure/table label audits with PASS/REVIEW checks
- Manuscript-safe summary: `results/final_empirical_summary_for_manuscript.md`

## Nested CV

Nested cross-validation was not implemented in this correction pass. The main benchmark uses 5×5 repeated stratified cross-validation with fixed/limited model specifications. Therefore, the results should be interpreted as a robust benchmark of class-balanced separability under transparent model settings, not as optimized leaderboard performance. No manuscript claim should state that nested CV or full hyperparameter tuning was used.

## 1. Phase 1 backup

- Output: `results/pre_correction_backup/`

## 2. Original reproduction

- **Status: PASS** — N = 1,512; classes 330 / 216 / 966

## 3. Default vs class-weighted bug (fixed)

- RF macro F1: default 0.444 vs class-weighted 0.522 (5×5 CV)

## 4. CV protocol (5×5)

- `cv_config.py`: 5x5 repeated stratified CV

## 5. Resampling comparison

- Settings: default, class_weighted, ROS, RUS, SMOTE, SMOTENC
- Conclusion unchanged: modest separability

## 6–10. Diagnostics, SHAP, calibration, fairness, QC

- Harman PC1: 25.35%
- Block ablation: 5×5 with CIs
- Calibration: Brier/ECE from 5×5 OOF

## Key corrected metrics (class-weighted, 5×5 CV)

| Model | Macro F1 (mean) | 95% CI |
|-------|----------------:|--------|
| Random Forest | 0.522 | [0.510, 0.533] |
| CatBoost | 0.517 | [0.505, 0.530] |
| LightGBM | 0.511 | [0.498, 0.522] |

Random Forest, CatBoost, and LightGBM form a leading cluster with very similar class-balanced performance. Random Forest has the highest mean macro F1 under the class-weighted 5×5 repeated-CV protocol, while CatBoost and LightGBM are nearly tied on balanced accuracy. Because confidence intervals overlap, model rankings should not be interpreted as decisive.

Resampling comparison: SMOTE/CatBoost and class-weighted RF are in a similar range; resampling did not fundamentally change the modest-separability conclusion.

## Manuscript status

**No edits to `paper_revised.tex`.** Next step: rewrite using corrected outputs.

## Reproduce

```bash
bash scripts/reproduce_paper_C_revision.sh
```
