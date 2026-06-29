# Source Package Readiness Note

Date: 2026-06-26

## Manuscript Body and PDF

The rendered PDF is clean for blind review:

- No internal `results/` or `scripts/` paths in article text
- No project workflow terms in body text
- Professional Data Availability wording (replication materials upon acceptance; NSW open data portal cited)

## Source Paths (Adapt at Journal Submission)

The LaTeX source still uses repository-relative paths that are **not visible in the PDF** but should be normalized when building a journal submission package:

| Element | Current path | Journal-package action |
|---------|--------------|------------------------|
| Figures | `\graphicspath{{../../figures/paper_C/revised/}}` | Copy figures to local `figures/` and set `\graphicspath{{figures/}}` |
| Bibliography | `\bibliography{paper_C_level_refs}` | Rename/copy to `references.bib` and update command |
| Main file | `paper_revised.tex` | Rename to journal template name if required |

Do **not** rename files in the main repository unless explicitly preparing a submission folder.

## Suggested Journal Source Folder Structure

```
submission_package/
├── manuscript.tex
├── references.bib
├── figures/
│   ├── conceptual_framework.png
│   ├── class_distribution.png
│   └── ...
├── tables/          (optional LaTeX fragments)
└── README_reproduction.md
```

## Blind Review Settings

- `\blindreviewtrue` is enabled
- PDF author: anonymous
- Non-blind author line preserved in source for camera-ready version:
  `Ruth Menjivar \and Nima Molavi \and Narges Nejad`

## Before Final Submission or De-Anonymized Version

Verify:

- Author names, order, and affiliations
- Acknowledgments
- Funding statements
- Conflict-of-interest statements
- Target journal LaTeX template applied

## Management Decision Variant (2026-06-26)

For Emerald *Management Decision* submission prep, use the adapted variant:

| Element | Path |
|---------|------|
| MD manuscript | `paper_C_level/manuscript/paper_management_decision.tex` |
| MD PDF | `paper_C_level/manuscript/paper_management_decision.pdf` |
| Pre-adaptation backup | `paper_C_level/manuscript/paper_revised_pre_management_decision_adaptation.tex` / `.pdf` |
| Pre–micro-polish backup | `paper_C_level/manuscript/paper_management_decision_pre_micro_polish.tex` / `.pdf` |
| Pre–guideline-compliance backup | `paper_C_level/manuscript/paper_management_decision_pre_guideline_compliance.tex` / `.pdf` |
| **Submission package** | `paper_C_level/submission_management_decision/` |

### MD-specific upload steps

1. Use the prepared submission package at `paper_C_level/submission_management_decision/` (PDF, tex, tables docx, figure TIFFs, declarations copy).
2. Upload `tables_management_decision.docx` separately if ScholarOne requires editable tables outside the manuscript.
3. Upload six `.tif` figures from `submission_management_decision/figures/` separately if required (see `figure_inventory.md`).
4. Complete declarations from `results/management_decision_declarations.md` in ScholarOne fields (not in blind PDF body).
5. Verify inclusive word count per `results/management_decision_word_count.md` before submit (~7,748 inclusive estimate).
6. LaTeX + PDF complies with guideline language; ScholarOne may still request Word — optional `paper_management_decision.docx` included in submission package (review Pandoc formatting before upload).

**Reference-style note:** Current working PDF uses natbib author-year citations with `apalike`, a recognized Harvard-style format. Emerald typesetters may adjust style after acceptance; before submission, verify references for completeness, DOI/URL accuracy, and consistency in the official Management Decision template or ScholarOne proofing system.

See also: `results/management_decision_submission_checklist.md`, `results/management_decision_guideline_compliance_log.md`, `results/management_decision_adaptation_log.md`, `results/management_decision_micro_polish_log.md`.
