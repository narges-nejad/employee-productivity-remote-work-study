<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Paper C ? Applied ML Manuscript</div>

# 1. Purpose

This folder contains the **C-level applied analytics paper** based on the 2021 NSW Remote Working Survey. The study compares five machine-learning classifiers on a three-class **self-reported productivity** outcome under class imbalance, with emphasis on class-balanced evaluation, common-method variance, and affective construct overlap.

# 2. Contents

| Path | Description |
|---|---|
| `manuscript/paper_C_level.tex` | Original LaTeX baseline (unchanged) |
| `manuscript/paper_revised.tex` | **Revised** journal-polished responsible people-analytics manuscript (5×5 CV pipeline) |
| `manuscript/paper_revised.pdf` | Compiled revised PDF (**18 pages** after final strict-review pass) |
| `manuscript/paper_management_decision.tex` | **Management Decision** journal-adapted variant (structured abstract, MD framing, author–year refs) |
| `manuscript/paper_management_decision.pdf` | Compiled MD variant PDF (**18 pages**, post–style prose polish) |
| `manuscript/paper_management_decision_pre_micro_polish.tex` | Backup of pre–micro-polish `.tex` |
| `manuscript/paper_management_decision_pre_micro_polish.pdf` | Backup of pre–micro-polish PDF |
| `manuscript/paper_management_decision_pre_guideline_compliance.tex` | Backup of pre–guideline-compliance `.tex` |
| `manuscript/paper_management_decision_pre_guideline_compliance.pdf` | Backup of pre–guideline-compliance PDF |
| `manuscript/paper_management_decision_pre_style_polish.tex` | Backup of pre–style-polish `.tex` |
| `manuscript/paper_management_decision_pre_style_polish.pdf` | Backup of pre–style-polish PDF |
| `submission_management_decision/` | ScholarOne upload package (`Manuscript.pdf`, `Tables.docx`, `figures/Figure_1.tif`–`Figure_6.tif`) |
| `manuscript/paper_revised_pre_management_decision_adaptation.tex` | Backup of pre–MD-adaptation `.tex` |
| `manuscript/paper_revised_pre_management_decision_adaptation.pdf` | Backup of pre–MD-adaptation PDF |
| `manuscript/paper_revised_pre_journal_polish.tex` | Backup of pre–journal-polish `.tex` |
| `manuscript/paper_revised_pre_journal_polish.pdf` | Backup of pre–journal-polish PDF (12 pages) |
| `manuscript/paper_revised_pre_final_review.tex` | Backup of pre–final-review `.tex` |
| `manuscript/paper_revised_pre_targeted_polish.tex` | Backup of pre–targeted-structural-polish `.tex` |
| `manuscript/paper_revised_pre_targeted_polish.pdf` | Backup of pre–targeted-structural-polish PDF |
| `../code/paper_C/revision/` | Revision analysis scripts (01?09) |
| `../results/` | Audit logs, CV results, CMV diagnostics |
| `../results/journal_polish_change_log.md` | Journal-style manuscript polish change log |
| `../results/final_strict_review_change_log.md` | Final strict-review change log |
| `../results/final_reviewer_risk_memo.md` | Reviewer-risk memo (final pass) |
| `../results/targeted_structural_polish_log.md` | Targeted structural polish change log |
| `../results/source_package_readiness_note.md` | Journal source-package readiness note |
| `../results/final_targeted_overclaiming_audit.md` | Targeted overclaiming audit |
| `../results/final_submission_readiness_checklist.md` | Submission-readiness checklist |
| `../results/management_decision_adaptation_log.md` | Management Decision adaptation change log |
| `../results/management_decision_submission_checklist.md` | MD submission checklist |
| `../results/management_decision_word_count.md` | MD inclusive word-count memo |
| `../results/management_decision_declarations.md` | MD declarations draft (ScholarOne) |
| `../results/management_decision_overclaiming_audit.md` | MD overclaiming audit |
| `../results/management_decision_micro_polish_log.md` | MD micro-polish change log |
| `../results/management_decision_guideline_compliance_log.md` | MD Emerald guideline compliance log |
| `../results/management_decision_style_polish_log.md` | MD style prose polish log |
| `../figures/paper_C/revised/` | Publication figures |
| `../revision_summary.md` | Summary of upgrade and supported claims |
| `manuscript/manuscript_C_level_revised.md` | Full revised markdown manuscript |
| `submission/cover_letter_C_level.txt` | Cover letter template (author names; not in blind PDF) |
| `submission/BLIND_REVIEW.md` | Double-blind vs camera-ready compile instructions |
| `../docs/journal_targeting_strategy.md` | Journal recommendations |
| `../docs/overclaiming_review.md` | Overclaiming flags and corrections |
| `../docs/reviewer_risk_memo.md` | Anticipated reviewer criticisms |
| `../docs/C_level_submission_checklist.md` | Pre-submission checklist |

# 3. Reproducibility

**Replication package:** `paper_C_level/replication/`

```bash
pip install -r requirements.txt
bash scripts/reproduce_paper_C.sh          # original five-model tables
bash scripts/reproduce_paper_C_revision.sh # full revision pipeline
cd paper_C_level/manuscript && latexmk -pdf paper_revised.tex
```

Place the 2021 CSV at `data/raw/2021_rws.csv` (see `data/raw/README.md`) or use the legacy path `Dataset - Ruth Menjivar/2021_rws.csv`.

Metrics are exported to `tables/paper_C/metrics_summary.json`.

For the Management Decision variant, survey data are publicly available via the NSW open data portal; replication code is available from the authors upon reasonable request, subject to journal policy and blind-review requirements (no pre-submission repository URL). For other journal variants, optionally publish the anonymized mirror (`bash scripts/publish_anonymized_repo.sh`; see `replication/PUBLISH_ANONYMIZED_REPO.md`).

# 4. Source Materials

| File | Role |
|---|---|
| `../06-08 Employees Produtivity Prediction.docx` | Original manuscript |
| `../Predictive Modeling of Employees Productivity.ipynb` | Analysis notebook |
| `../Dataset - Ruth Menjivar/2021_rws.csv` | Raw 2021 survey data |

# 5. Journal Polish (2025-06-25)

A journal-style prose pass expanded `paper_revised.tex` from 12 to **17 pages**: expanded Introduction, Literature Review (five subsections), Methodology, Results (4.1–4.11), Discussion (six subsections + reporting table), Limitations, and Conclusion. Internal paths and code-style labels were removed. Backups and a change log are in `manuscript/paper_revised_pre_journal_polish.*` and `../results/journal_polish_change_log.md`.

# 6. Final Strict Review (2025-06-25)

Final strict-review pass: Table 3 redesigned (three-column reporting standard), Conclusion strengthened with practical-value paragraph, LaTeX warning cleanup, reviewer-risk memo, and submission-readiness checklist. Status: **READY FOR JOURNAL TEMPLATE ADAPTATION** (not final submission). See `../results/final_submission_readiness_checklist.md`.

# 7. Targeted Structural Polish (2025-06-25)

Conceptual framework moved to end of Literature Review (§2.5); caption strengthened; Results §4.6 revised; fairness subsection renamed. See `../results/targeted_structural_polish_log.md` and `../results/source_package_readiness_note.md`.

# 8. Management Decision Adaptation (2026-06-26)

Journal-specific variant for Emerald *Management Decision*: new title, structured abstract (192 words), six keywords, author–year references (`natbib` + `apalike`), managerial reframing, and strengthened Managerial Implications checklist. Baseline `paper_revised.tex` unchanged. Backups: `paper_revised_pre_management_decision_adaptation.*`. See `../results/management_decision_adaptation_log.md`. Status: **READY FOR SCHOLARONE SUBMISSION PREP** (not final submission).

# 9. Management Decision Micro-Polish (2026-06-26)

Final micro-polish: removed journal-name wording from body; §5.3 precision fix (`block-level signal`); PDF word-count recomputation; declarations and supporting-doc cleanup. Backups: `paper_management_decision_pre_micro_polish.*`. See `../results/management_decision_micro_polish_log.md`. Status: **READY FOR FINAL MD SUBMISSION PREP** (not final submission until declarations and Emerald/ScholarOne formatting confirmed).

# 10. Management Decision Guideline Compliance (2026-06-26)

Emerald guideline pass: structured abstract **Originality** heading; Roman table numerals (I–III) with source notes; figure caption credits; `datansw2021` urldate; submission package at `submission_management_decision/` (`Manuscript.pdf`, `Tables.docx`, `figures/Figure_*.tif`, optional `Manuscript.docx`). Backups: `paper_management_decision_pre_guideline_compliance.*`. PDF **18 pages**; inclusive word count ~7,748. See `../results/management_decision_guideline_compliance_log.md`. Status: **COMPLIANT AND READY FOR SCHOLARONE UPLOAD, pending author confirmations and final ScholarOne proofreading.**

# 11. Management Decision Style Prose Polish (2026-06-26)

Light academic prose pass: reduced body bold, em dashes, colon-heavy phrasing, and numbered checklist style; integrated definition-style passages in Literature Review. Backups: `paper_management_decision_pre_style_polish.*`. See `../results/management_decision_style_polish_log.md`. Management Decision compliance preserved (abstract 192 words, Roman tables, Source lines, blind review). Overclaiming audit: **PASS**.

# 12. Before Submission

1. Choose target journal from `../docs/journal_targeting_strategy.md`
2. Run `bash scripts/publish_anonymized_repo.sh` (after `gh auth login`) and verify the mirror at `ANONYMIZED_REPO_URL.txt` loads before submission (**not required for Management Decision**; MD uses upon-acceptance data availability)
3. Adapt LaTeX to journal template (packages are already inlined in `paper_C_level.tex`; upload `.tex` + `paper_C_level_refs.bib` or rely on the embedded `filecontents*` block)
4. Fill in cover letter date, journal name, repository URL, and corresponding author email
5. Optional: sync `manuscript_C_level_revised.md` with final LaTeX tables
