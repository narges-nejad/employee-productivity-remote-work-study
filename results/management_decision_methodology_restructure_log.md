# Management Decision Methodology Restructure Log

Date: 2026-06-25  
Target: `paper_C_level/manuscript/paper_management_decision.tex`  
Backup: `paper_management_decision_pre_methodology_restructure.tex` / `.pdf`

## Subsection mapping

| Previous | New |
|----------|-----|
| Data and Sample | 3.1 Data, Outcome, and Predictors |
| Outcome and Predictors (+ Table I) | 3.1 Data, Outcome, and Predictors |
| Preprocessing and Leakage Prevention | 3.2 Modeling Protocol and Leakage Prevention |
| Models and Balancing Protocols | 3.2 Modeling Protocol and Leakage Prevention |
| Validation Design | 3.3 Validation and Performance Metrics |
| Performance Metrics | 3.3 Validation and Performance Metrics |
| Construct-Validity Diagnostics | 3.4 Construct-Validity and Responsible-Use Diagnostics |

## Added bridging prose (3.4 only)

- Calibration method sentence (Brier score, ECE, reliability diagrams from 5×5 out-of-fold predictions; diagnostic only).
- Subgroup audit method sentence (hold-out predictions, n=30 minimum cell size, demographics audit-only; not fairness validation).

## Compile and verification

- **Compile status:** Success (`latexmk -pdf paper_management_decision.tex`, exit 0; second pass cleared cross-reference warnings)
- **Page count:** 18 (unchanged)
- **Methodology subsections:** 4 (Data, Outcome, and Predictors; Modeling Protocol and Leakage Prevention; Validation and Performance Metrics; Construct-Validity and Responsible-Use Diagnostics)
- **Numerical values preserved:** N=1,512; class counts 330/216/966; hold-out 1,058/454; seed 42; 5×5 CV (25 folds)
- **Table I:** `\label{tab:predictors}` unchanged; Roman numbering intact
- **Abstract/title/keywords/classification:** Unchanged
- **Blind review:** `\blindreviewtrue`
- **Bibliography/citations:** Compiled cleanly
- **Overclaiming/internal-language audit:** PASS (`results/management_decision_overclaiming_audit.md`)
- **Submission package synced:** `paper_C_level/submission_management_decision/paper_management_decision.tex` and `.pdf`

## Status

Ready for ScholarOne upload preparation, pending repository verification, author confirmations, and final ScholarOne proofreading.
