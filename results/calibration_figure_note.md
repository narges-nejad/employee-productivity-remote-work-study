# Calibration Figure Note

Reliability diagram uses predicted class confidence, defined as the maximum predicted class probability, and compares it with empirical accuracy within confidence bins. Model: class-weighted Random Forest; validation: 5×5 repeated stratified out-of-fold predictions. Brier score and ECE are reported in `results/calibration_metrics.csv`.
