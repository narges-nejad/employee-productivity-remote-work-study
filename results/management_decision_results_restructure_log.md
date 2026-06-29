# Management Decision Results Restructure Log

Date: 2026-06-25  
Target: `paper_C_level/manuscript/paper_management_decision.tex`  
Backup: `paper_management_decision_pre_results_restructure.tex` / `.pdf`

## Subsection mapping

| Previous | New |
|----------|-----|
| Descriptive Statistics and Class Imbalance | 4.1 Class Imbalance and Main Model Benchmark |
| Main Decision-Oriented Analytics Benchmark | 4.1 Class Imbalance and Main Model Benchmark |
| Effect of Balancing Protocol | 4.2 Balancing, Resampling, and Hold-Out Comparability |
| Resampling Comparison | 4.2 Balancing, Resampling, and Hold-Out Comparability |
| Hold-Out Comparability | 4.2 Balancing, Resampling, and Hold-Out Comparability |
| Accuracy versus Class-Balanced Performance | 4.3 Accuracy versus Class-Balanced Performance (unchanged) |
| Alternative Outcome Specifications | 4.4 Robustness, Feature Importance, and Construct-Validity Diagnostics |
| Feature Importance and Block Ablation | 4.4 Robustness, Feature Importance, and Construct-Validity Diagnostics |
| Common-Method and Construct-Overlap Diagnostics | 4.4 Robustness, Feature Importance, and Construct-Validity Diagnostics |
| Calibration | 4.5 Calibration, Subgroup Audit, and Responsible-Use Boundaries |
| Descriptive Subgroup and Responsible-Use Audit | 4.5 Calibration, Subgroup Audit, and Responsible-Use Boundaries |

## Bridging prose added

- 4.2: "Resampling comparisons yielded similar conclusions." (between balancing and resampling paragraphs)

## Compile and verification

- **Compile status:** Success (`latexmk -pdf paper_management_decision.tex`, exit 0)
- **Page count:** 18 (unchanged)
- **Results subsections:** 5 (Class Imbalance and Main Model Benchmark; Balancing, Resampling, and Hold-Out Comparability; Accuracy versus Class-Balanced Performance; Robustness, Feature Importance, and Construct-Validity Diagnostics; Calibration, Subgroup Audit, and Responsible-Use Boundaries)
- **Float labels preserved:** `fig:classdist`, `tab:cvleading`, `fig:macrof1`, `fig:cm`, `fig:block`, `fig:cal`
- **All key numbers verified present:** 0.444, 0.522, 65.3%, 0.425, 0.526, 0.643, 0.523, 0.520, 0.325, 25.35%, 48.28%, 0.505, 0.093, subgroup F1 values
- **Abstract/title/keywords/blind review:** Unchanged
- **Overclaiming/internal-language audit:** PASS
- **Submission package synced:** `paper_C_level/submission_management_decision/paper_management_decision.tex` and `.pdf`

## Status

Ready for ScholarOne upload preparation, pending repository verification, author confirmations, and final ScholarOne proofreading.
