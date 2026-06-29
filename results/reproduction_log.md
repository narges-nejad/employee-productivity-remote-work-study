# Reproduction Log

## Sample and class distribution

- **N:** got `1512`, expected `1512` — MATCH
- Class 0: got 330, expected 330 — MATCH
- Class 1: got 216, expected 216 — MATCH
- Class 2: got 966, expected 966 — MATCH

## Hold-out split (original `run_analysis.py` protocol)

- Train N: **1058** (expected 1,058)
- Test N: **454** (expected 454)
- Split status: MATCH

## Hold-out metrics (Table 6)

- **KNN accuracy:** got `0.6432`, expected `0.643` — MATCH
- **KNN balanced_accuracy:** got `0.3954`, expected `0.395` — MATCH
- **KNN macro_f1:** got `0.3889`, expected `0.389` — MATCH
- **Random Forest accuracy:** got `0.63`, expected `0.63` — MATCH
- **Random Forest balanced_accuracy:** got `0.52`, expected `0.52` — MATCH
- **Random Forest macro_f1:** got `0.5225`, expected `0.523` — MATCH
- **Gradient Boosting accuracy:** got `0.5749`, expected `0.575` — MATCH
- **Gradient Boosting balanced_accuracy:** got `0.5015`, expected `0.502` — MATCH
- **Gradient Boosting macro_f1:** got `0.4864`, expected `0.486` — MATCH
- **SVM (RBF) accuracy:** got `0.5529`, expected `0.553` — MATCH
- **SVM (RBF) balanced_accuracy:** got `0.494`, expected `0.494` — MATCH
- **SVM (RBF) macro_f1:** got `0.4773`, expected `0.477` — MATCH
- **MLP accuracy:** got `0.5815`, expected `0.582` — MATCH
- **MLP balanced_accuracy:** got `0.4447`, expected `0.445` — MATCH
- **MLP macro_f1:** got `0.4489`, expected `0.449` — MATCH

## Cross-validation (Table 7, selected)

- **Random Forest mean_macro_f1:** got `0.5272`, expected `0.527` — MATCH
- **Random Forest mean_balanced_accuracy:** got `0.5327`, expected `0.533` — MATCH
- **Random Forest mean_accuracy:** got `0.6283`, expected `0.628` — MATCH
- **Gradient Boosting mean_macro_f1:** got `0.5024`, expected `0.502` — MATCH
- **Gradient Boosting mean_balanced_accuracy:** got `0.4859`, expected `0.486` — MATCH
- **Gradient Boosting mean_accuracy:** got `0.67`, expected `0.67` — MATCH
- **KNN mean_macro_f1:** got `0.4359`, expected `0.436` — MATCH
- **KNN mean_balanced_accuracy:** got `0.4295`, expected `0.43` — MATCH
- **KNN mean_accuracy:** got `0.664`, expected `0.664` — MATCH

## Confusion matrices (hold-out, from `metrics_summary.json`)

### Random Forest

| | Pred Same | Pred Less | Pred More |
|---|---:|---:|---:|
| True Same | 36 | 15 | 48 |
| True Less | 19 | 28 | 18 |
| True More | 51 | 17 | 222 |

### KNN

| | Pred Same | Pred Less | Pred More |
|---|---:|---:|---:|
| True Same | 9 | 3 | 87 |
| True Less | 7 | 10 | 48 |
| True More | 13 | 4 | 273 |

### Gradient Boosting

| | Pred Same | Pred Less | Pred More |
|---|---:|---:|---:|
| True Same | 46 | 22 | 31 |
| True Less | 23 | 25 | 17 |
| True More | 71 | 29 | 190 |


## Permutation importance (top feature)

- **Feel_Better_Remote importance:** got `0.1378`, expected `0.138` — MATCH

## Well-being ablation (Random Forest)

- **RF delta balanced accuracy:** got `-0.0748`, expected `-0.07` — MATCH

## Leakage audit checklist

- [x] Imputation and scaling inside sklearn `Pipeline` (fit on train folds only)
- [x] `cross_validate` refits pipeline per CV fold
- [x] Rule-based recoding applied before split (no test-derived statistics)
- [ ] Nested hyperparameter tuning — **not in original pipeline** (documented in `nested_cv_status.md`)

## Not reproduced in revision benchmark

The revision benchmark extends beyond the original five-model hold-out study:

- Expanded model zoo (Elastic Net, XGBoost, LightGBM, CatBoost, Balanced RF, baselines)
- Repeated 5×5 stratified CV (vs original single 5-fold CV)
- Separate `default` vs `class_weighted` balancing protocols
- Full resampling comparison (ROS, RUS, SMOTE, SMOTENC)
- Alternative outcome specifications (ordinal, regression, binary)
- CMV diagnostics, fairness audit, calibration metrics

## Overall reproduction status: **PASS**
