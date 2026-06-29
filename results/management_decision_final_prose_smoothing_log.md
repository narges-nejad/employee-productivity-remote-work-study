# Management Decision Final Prose Smoothing Log

Date: 2026-06-25  
Target: `paper_C_level/manuscript/paper_management_decision.tex`  
Backup: `paper_management_decision_pre_final_prose_smoothing.tex` / `.pdf`

## Baseline

- Benchmark instances in `.tex`: 19
- Internal/workflow phrases flagged: 3 (`replication audit`, `prior manuscript`, `earlier manuscript`)

## Edits

| # | Section | Before | After |
|---|---------|--------|-------|
| 1 | Data and Sample (~133) | As part of a replication audit aligned with the prior manuscript, the original 70/30 stratified hold-out split was reproduced with 1,058 training observations and 454 hold-out observations. | For continuity with earlier analyses, the original 70/30 stratified hold-out split was also retained, with 1,058 training observations and 454 hold-out observations. |
| 2 | Validation Design (~179) | A legacy 70/30 stratified hold-out split was retained solely for comparability with the prior manuscript. | A legacy 70/30 stratified hold-out split was retained for continuity with earlier analyses. |
| 3 | Hold-Out Comparability (~252) | The legacy 70/30 hold-out reproduced prior results from the earlier manuscript: | The legacy 70/30 hold-out yielded the same hold-out results as in earlier analyses: |
| 4 | Abstract Practical implications (~53) | The benchmark supports aggregate survey auditing | The framework supports aggregate survey auditing |
| 5 | Literature Review (~118) | the benchmark suggests that perceived productivity | this pattern suggests that perceived productivity |
| 6 | Validation Design (~177) | a robust benchmark of class-balanced separability | a robust evaluation of class-balanced separability |
| 7 | Reporting standard (~320) | survey-based people-analytics benchmarks | survey-based people-analytics evaluations |
| 8 | Governance (~368) | The present benchmark supports measurement evaluation | The present framework supports measurement evaluation |
| 9 | Limitations (~378) | reporting standards for people-analytics benchmarks | reporting standards for people-analytics evaluations |

## Compile and verification

- **Compile status:** Success (`latexmk -pdf paper_management_decision.tex`, exit 0)
- **Page count:** 18
- **Benchmark instances after edit:** 13 (down from 19)
- **Abstract + keywords + classification word count:** 208 (≤ 250; unchanged aside from “framework” swap in Practical implications)
- **Bibliography/citations:** Compiled cleanly (`paper_management_decision.bbl`, 18 pages)
- **Title:** Responsible People Analytics for Remote-Work Decisions (unchanged)
- **Structured abstract headings:** Purpose; Design/methodology/approach; Findings; Practical implications; Originality
- **Keywords:** 6 (unchanged)
- **Article classification:** Research paper
- **Roman tables:** Table I, II, III preserved
- **Source lines:** Present on all tables and figures
- **Blind review:** `\blindreviewtrue`; author line anonymized
- **PDF internal-language scan:** No hits for prior manuscript, replication audit, paper_C, results/, scripts/, Cursor
- **Submission package synced:** `paper_C_level/submission_management_decision/paper_management_decision.tex` and `.pdf`

## Benchmark instances retained (13)

Kept in abstract method verb, introduction contribution, literature gap, roadmap, subsection title (Main Decision-Oriented Analytics Benchmark), figure caption, open-science benchmarking, naive benchmark (Table III), conclusion key phrases, anonymous repo URL, and related uses.

## Status

Ready for ScholarOne upload preparation, pending repository verification, author confirmations, and final ScholarOne proofreading.
