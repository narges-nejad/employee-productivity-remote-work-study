# Figure Label Audit

KNN does not support class weighting in scikit-learn and is shown only as the accuracy-leading hold-out comparator.

| Figure | Title / protocol | Status | Checks |
|---|---|---|---|
| `class_distribution.png` | Self-reported productivity class distribution (N=1,512) | **PASS** | N=1512: ok; File exists: ok |
| `model_comparison_macro_f1.png` | Model comparison (macro F1, class-weighted protocol, 5x5 repeated stratified CV) | **PASS** | Class-weighted protocol: ok; 5x5 CV label: ok; File exists: ok |
| `model_comparison_balanced_accuracy.png` | Model comparison (balanced accuracy, class-weighted, 5x5 repeated stratified CV) | **PASS** | Class-weighted protocol: ok; 5x5 CV label: ok; File exists: ok |
| `block_ablation_results.png` | Feature-block ablation (5x5 repeated stratified CV) | **PASS** | Repeated CV not 5-fold only: ok; CV label present: ok; File exists: ok |
| `feature_block_performance.png` | Feature-block ablation (5x5 repeated stratified CV) | **PASS** | Repeated CV not 5-fold only: ok; CV label present: ok; File exists: ok |
| `permutation_importance_cv.png` | Permutation importance (5x5 repeated stratified CV, balanced-accuracy scoring) | **PASS** | Balanced-accuracy scoring: ok; CV label present: ok; File exists: ok |
| `shap_bar_best_model.png` | SHAP mean |SHAP| — Random Forest (exploratory, full-sample fit) | **PASS** | Exploratory label: ok; File exists: ok |
| `shap_summary_best_model.png` | SHAP beeswarm — Random Forest (exploratory, full-sample fit) | **PASS** | Exploratory label: ok; File exists: ok |
| `calibration_plot.png` | Reliability diagram: Random Forest | **PASS** | Short title: ok; File exists: ok |
| `confusion_matrix_best_balanced_model.png` | Random Forest (class-weighted) | **REVIEW** | RF hold-out labeled: FAIL; File exists: ok |
| `confusion_matrix_accuracy_leader.png` | KNN (accuracy leader) | **PASS** | KNN not class-weighted: ok; File exists: ok |
| `confusion_matrices_composite.png` | Supplementary 70/30 hold-out confusion matrices | **PASS** | File exists: ok |
| `conceptual_framework.png` | Conceptual framework linking survey predictor blocks, perceived productivity, and possible construct-overlap/common-method pathway | **PASS** | Associational framing: ok; No causal claim in title: ok; File exists: ok |