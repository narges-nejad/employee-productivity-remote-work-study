# Final Strict Review Change Log

Date: 2025-06-25

## Backups

- `paper_C_level/manuscript/paper_revised_pre_final_review.tex`
- `paper_C_level/manuscript/paper_revised_pre_final_review.pdf` (17 pages, pre-review)

## Manuscript Edits

| Location | Change |
|----------|--------|
| Preamble | Added `tabularx`; `hypertexnames=false` on hyperref; `breaklinks=true`; `Y` column type |
| Abstract | Moved Keywords inside abstract environment (fixes overfull hbox) |
| Introduction | Governance-oriented people analytics framing; HR primary audience, IS methods secondary |
| Methods | Split long construct-validity paragraph into two sentences |
| Table 2 | Added note: model rankings not decisive; CIs overlap among top three |
| Table 3 | Redesigned as three-column `tabularx` (reporting element / why it matters / what to report) |
| Discussion §6.5 | Replaced ``best'' model with ``highest-accuracy model'' |
| Conclusion | Added practical-value paragraph for HR leaders and analytics vendors |
| Data Availability | Short `\href{}` display text for anonymized repository URL |

## Formatting Changes

- Table 3 uses `\footnotesize` and `tabularx` for page-width fit
- Keywords integrated into abstract block

## Wording Changes

- Contribution framing: “responsible people-analytics benchmark and reporting standard for employee-perception survey data”
- Conclusion practical-value paragraph (governance-oriented evaluation checklist)
- Vendor-dashboard language softened (highest-accuracy vs best model)

## Table/Figure Changes

- Table 3: full redesign (8 rows, 3 columns)
- Table 2: footnote added
- Figures: no image files changed; captions unchanged

## Citation Changes

- None. All existing `\cite{}` keys compile from `paper_C_level_refs.bib`.

## Compilation

- Final PDF: **18 pages** (expanded by Table 3 redesign)
- Status: compiles successfully

## Unresolved (Target-Journal Template Dependent)

- Journal-specific class file and reference style
- Author block de-anonymization after review
- Cover letter and submission portal formatting
- Optional appendix move (alternative outcomes, calibration) if page limits require
- `xurl` package not available in local TeX; used `\href{}` with short display text instead

## Pre-Submission Verification

**Verify anonymized repository link before submission** (`https://anonymous.4open.science/r/nsw-remote-productivity-benchmark-2021`).
