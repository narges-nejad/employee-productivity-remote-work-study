<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Reviewer-Risk Memo — C-Level Paper</div>

Top anticipated reviewer criticisms and response strategies.

| # | Likely criticism | Response strategy |
|---|---|---|
| 1 | **Self-reported productivity is not real productivity.** | Acknowledge upfront in abstract, DV section, limitations, and discussion. Frame contribution as perceived-productivity analytics for policy exploration, not objective performance measurement. Cite mixed literature on self-report validity. |
| 2 | **Severe class imbalance distorts accuracy.** | Report balanced accuracy, macro F1, macro recall, and confusion matrices. Explain class weights. Add TODO robustness: SMOTE, threshold tuning. Emphasize that majority-class accuracy inflates headline accuracy. |
| 3 | **Moderate accuracy (~64% hold-out, ~67% CV) is weak.** | State performance honestly as *moderate*. Compare to naive majority-class baseline (~64% if always predicting “more productive”). Argue practical value is exploratory segmentation, not individual prediction. |
| 4 | **Limited theory / “just another ML paper.”** | Position explicitly as C-level applied analytics. Contribution = transparent pipeline + public data + model comparison + decision-support framing, not new theory. |
| 5 | **Single region (NSW) limits generalizability.** | State in limitations. Note public dataset enables replication. Suggest multi-region extensions as future work. |
| 6 | **ML novelty is low (standard sklearn models).** | Emphasize reproducibility, appropriate metrics, and honest reporting over algorithmic novelty. Optional: add calibration plots or probability thresholds if time permits. |
| 7 | **Model-selection logic is confusing (KNN vs GB vs RF).** | Present explicit rule: CV mean accuracy + stability primary; macro F1 secondary; hold-out reported separately. Table comparing all criteria. No arbitrary “winner.” |
| 8 | **MAE/MSE are inappropriate for classification.** | Move to appendix with explicit caveat. Remove from main results narrative. Reference only for cross-study comparison with Razali et al. (2023). |
| 9 | **No SHAP / feature importance / interpretability.** | Acknowledge as limitation. Note planned in future work and in separate A-level theory paper. Optionally add permutation importance for top model before submission. |
| 10 | **Generalizability to other surveys/years is unclear.** | Clarify 2021-only choice. Document preprocessing. Provide code. Discuss schema differences vs 2020 wave. Avoid claiming universal HR policy prescriptions. |

# Additional Risks to Monitor

- **Data error in original draft** (“109 responses”) — must be corrected to *N* = 1,512 everywhere.
- **Variable count inconsistency** (17 vs 16) — align manuscript with code.
- **Possible target leakage** — reviewers may question well-being items (*Feel_Better_Remote*) as proximal to productivity perception; justify as context variables or test model without them in robustness appendix.
- **No ethics/data statement** — add public data citation and confirmation that no identifiable employee data were used.
