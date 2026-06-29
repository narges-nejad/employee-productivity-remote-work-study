# Final Empirical Summary for Manuscript

Auto-generated from corrected pipeline outputs. Use careful wording; do not overclaim.

## 1. Original reproduction

- N = 1,512
- Class distribution: Same = 330, Less = 216, More = 966
- Majority class share ≈ 63.9% (majority baseline accuracy ≈ 63.9% on hold-out)
- Original hold-out results reproduced — see `results/reproduction_log.md` (**PASS**)

## 2. Main benchmark

- Validation: **5x5 repeated stratified CV** (5 folds × 5 repeats)
- Main metrics: **macro F1** and **balanced accuracy** (not accuracy alone)
- Random Forest, CatBoost, and LightGBM form a leading cluster with very similar class-balanced performance. Random Forest has the highest mean macro F1 under the class-weighted 5×5 repeated-CV protocol, while CatBoost and LightGBM are nearly tied on balanced accuracy. Because confidence intervals overlap, model rankings should not be interpreted as decisive.

Leading-cluster metrics (class-weighted, 95% CI):

- Random Forest macro F1: 0.522 [0.510, 0.533]
- CatBoost macro F1: 0.517 [0.505, 0.530]
- LightGBM macro F1: 0.511 [0.498, 0.522]

- Performance remains **modest**, especially for individual-level use

## 3. Class imbalance

- Accuracy alone is misleading (KNN leads on accuracy but not macro F1)
- Majority baseline remains important for interpretation
- Minority classes (Same, Less) remain harder to classify

## 4. Feature-block and interpretability

- Well-being/affective block alone: macro F1 **0.485** (strongest individual block)
- Full model: macro F1 **0.522** vs all-except-well-being **0.438**
- `Feel_Better_Remote_5pt` is the dominant feature in permutation importance
- SHAP (exploratory, full-sample fit) corroborates affective-item dominance
- Workplace-structure and organizational-support blocks add limited separable signal compared with affective items

## 5. Common-method / construct overlap

- Cramér's V (Feel_Better_Remote × productivity class) = **0.3248**
- PCA/Harman-style PC1 variance = **25.35%**
- Marker variables show weaker associations than affective items
- Results are **consistent with** construct overlap and possible common-method variance; **do not prove CMV**

## 6. Resampling

- ROS, RUS, SMOTE, SMOTENC, and class-weighted protocols were compared
- Resampling did not fundamentally change the conclusion of modest separability
- Stronger/balanced models do not eliminate limited class-balanced performance

## 7. Alternative outcomes

- Ordinal, signed-score regression, and binary outcomes checked as robustness only
- Do not turn the survey into an objective productivity measure

## 8. Calibration

- Random Forest Brier = **0.505**, ECE = **0.093** (5x5 repeated stratified CV OOF)
- Calibration is diagnostic, not evidence of deployment readiness

## 9. Fairness / subgroup audit

- Descriptive hold-out audit only (`results/fairness_audit_notes.md`)
- Not sufficient for deployment validation
- Supports responsible-use caution

## 10. Nested CV

Nested cross-validation was not implemented in this correction pass. The main benchmark uses 5×5 repeated stratified cross-validation with fixed/limited model specifications. Therefore, the results should be interpreted as a robust benchmark of class-balanced separability under transparent model settings, not as optimized leaderboard performance. No manuscript claim should state that nested CV or full hyperparameter tuning was used.

## 11. Responsible-use conclusion

- Models should **not** be used for individual employee evaluation
- Models should **not** be used for return-to-office enforcement
- Models should **not** be used for surveillance or punitive HR monitoring
- Appropriate use: aggregate survey auditing, measurement evaluation, and responsible people-analytics reporting

The objective is not leaderboard optimization but responsible evaluation of separability, class imbalance, and construct validity in employee-survey data.
