# Nested Cross-Validation Status

Nested cross-validation was not implemented in this correction pass. The main benchmark uses 5×5 repeated stratified cross-validation with fixed/limited model specifications. Therefore, the results should be interpreted as a robust benchmark of class-balanced separability under transparent model settings, not as optimized leaderboard performance. No manuscript claim should state that nested CV or full hyperparameter tuning was used.

## Rationale

1. **Scope:** Correction pass focused on balancing integrity, resampling comparison, and reporting accuracy.
2. **Runtime:** Nested CV would multiply compute cost across 14+ models and multiple balancing protocols.
3. **Original paper:** Fixed/default hyperparameters with stratified CV; revision extends to repeated 5×5 CV under the same fixed-parameter policy.

## What we report instead

- **Primary evidence:** 5x5 repeated stratified CV with fixed hyperparameters (`cv_config.py`).
- **Balancing protocols:** Separate `default` vs `class_weighted`, plus resampling comparison.
- **Hold-out comparability:** Legacy 70/30 hold-out aligned with original paper.

## Claims we do not make

- Nested-CV-optimized or tuning-selected performance
- Best achievable performance for each model family
- Upper-bound leaderboard scores

## Evaluation objective

The objective is not leaderboard optimization but responsible evaluation of separability, class imbalance, and construct validity in employee-survey data.
