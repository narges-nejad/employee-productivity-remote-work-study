# Journal Polish Change Log

Date: 2025-06-25 (journal-style manuscript polish pass)

## Backups

- `paper_C_level/manuscript/paper_revised_pre_journal_polish.tex`
- `paper_C_level/manuscript/paper_revised_pre_journal_polish.pdf`

## Internal Language Removed

- All `results/...` and `scripts/...` path references removed from manuscript body
- Removed: manuscript-safe, corrected pipeline, QC, Path B, final polish, code-generated
- Replaced reproduction-log references with "replication audit" / repository wording
- Data Availability rewritten without internal markdown filenames

## Terminology Polish

- `class_weighted` / `\texttt{class\_weighted}` → class-weighted protocol
- `\texttt{default}` → default (unweighted) protocol
- `\texttt{random\_state}` → fixed random seed (42)
- `sklearn` → scikit-learn (Methods only)
- `\texttt{Feel\_Better\_Remote}` → five-point feel-better-working-remotely item
- S1/S2/S3 → Protocol 1/2/3 (default, class-weighted, resampling)

## Sections Expanded

| Section | Change |
|---------|--------|
| Abstract | Minor tone edits; leading-cluster framing retained |
| Introduction | Restructured: managerial problem, risks, gap, purpose, RQ1–RQ4, four contributions |
| Literature Review | Five substantive subsections (~3 pages) |
| Methodology | Reorganized subsections: data, outcome, predictors, preprocessing, models, validation, metrics, CMV |
| Results | Renumbered 4.1–4.11; added balancing-protocol subsection; transition sentences |
| Discussion | Six prose subsections + reporting-standard Table |
| Limitations | Expanded to 10 numbered points + future work |
| Conclusion | Restated responsible-use positioning |
| Data Availability | Professional wording with `\AnonRepoURL` |

## Numeric Verification (no corrections required)

All reported statistics cross-checked against source files at 3-decimal convention:

| Claim | Source | Manuscript |
|-------|--------|------------|
| N=1,512; classes 330/216/966; 63.9% | final_empirical_summary | Match |
| RF macro F1 0.522 [0.510, 0.533] | model_results_ci.csv | Match |
| CatBoost 0.517; LightGBM 0.511 | model_results_ci.csv | Match |
| Default RF 0.444 vs class-weighted 0.522 | model_results_ci.csv | Match |
| KNN acc 0.653 / macro F1 0.425 | model_results_ci.csv | Match |
| Block ablation 0.485/0.522/0.438/0.403/0.235 | block_ablation_results.csv | Match |
| Cramér's V 0.325; PC1 25.35% | common_method_diagnostics.md | Match |
| Brier 0.505; ECE 0.093 | calibration_metrics.csv | Match |
| SMOTE CatBoost 0.526 | resampling_comparison_summary.csv | Match |
| Hold-out KNN acc 0.643; RF macro F1 0.523 | reproduction_log.md | Match |

## Bibliography

No new entries added. All `\cite{}` keys verified against `paper_C_level_refs.bib`.

## Overclaiming Audit

Manuscript uses approved negative framing (not a deployable classifier; does not prove CMV; not fairness validation). QC script re-run after edits: **PASS** (see `results/qc_checklist.md`).

## Compilation

- `paper_revised.pdf`: **17 pages** (expanded from 12 pre-polish)
- All citations resolved from existing `paper_C_level_refs.bib`
