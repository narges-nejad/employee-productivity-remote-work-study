# Management Decision Guideline Compliance Log

Date: 2026-06-26

## Baseline

- Source: `paper_C_level/manuscript/paper_management_decision.tex` (post–micro-polish, 17 pages)
- Backups:
  - `paper_C_level/manuscript/paper_management_decision_pre_guideline_compliance.tex`
  - `paper_C_level/manuscript/paper_management_decision_pre_guideline_compliance.pdf`

## Changes applied

### Title

- **COMPLIANT** — “Responsible People Analytics for Remote-Work Decisions” (~6 major words; under 10-word limit). No change.

### Structured abstract

- `\textbf{Originality/value}` → `\textbf{Originality}` (Emerald required heading)
- Abstract + keywords + classification: **192 words** (LaTeX); under 250-word limit

### Article classification

- Manuscript unchanged: “Research paper”
- Checklist: ScholarOne mapping **Original Article → Research paper**

### Tables (Roman numerals + source notes)

- Added `\renewcommand{\thetable}{\Roman{table}}` in preamble
- Table I: Predictor groups — Source: Authors’ grouping of variables from the 2021 NSW Remote Working Survey
- Table II: Leading cluster — existing Note retained; Source: Authors’ analysis of the 2021 NSW Remote Working Survey
- Table III: Reporting standard — Source: Authors’ own work
- Separate file: `paper_C_level/submission_management_decision/tables_management_decision.docx`

### Figures (source/credit lines)

- All six captions updated with Source lines (Authors’ own work / Authors’ analysis of the 2021 NSW Remote Working Survey)
- Submission exports: six `.tif` files at 300 DPI in `submission_management_decision/figures/`
- Figure 4: side-by-side composite TIFF from two confusion-matrix PNGs
- Inventory: `submission_management_decision/figure_inventory.md`

### Bibliography

- Added `urldate = {2026-06-26}` to `datansw2021` in `paper_C_level_refs.bib`
- Kept `\bibliographystyle{apalike}` (no Emerald `.bst` locally)

### Submission package

Created `paper_C_level/submission_management_decision/` with:

- `paper_management_decision.tex`, `.pdf`, optional `.docx` (Pandoc)
- `tables_management_decision.docx`
- `figures/` (six TIFF exports)
- `figure_inventory.md`
- `management_decision_declarations.md` (copy)
- `submission_readiness_checklist.md`

### Supporting documents updated

- `results/management_decision_word_count.md` (inclusive ~7,748)
- `results/management_decision_declarations.md` (originality, ethics, AI, ORCID reminders)
- `results/management_decision_submission_checklist.md` (20-row guideline table)
- `results/source_package_readiness_note.md`
- `results/management_decision_overclaiming_audit.md` (PASS)
- `paper_C_level/README.md` §11

## Compile verification

```bash
cd paper_C_level/manuscript && latexmk -pdf paper_management_decision.tex
```

| Check | Result |
|-------|--------|
| PDF generated | Yes — **18 pages** |
| Structured abstract Originality heading | Yes |
| Abstract ≤250 words | Yes — 192 words |
| Roman table numbering (I, II, III) | Yes |
| Table/figure source lines | Yes |
| Citations compile | Yes |
| Blind review enabled | Yes |
| Conceptual framework before Methodology | Yes |
| No internal project paths in PDF body | Yes |
| Overclaiming audit | PASS |

## Status

**COMPLIANT AND READY FOR SCHOLARONE UPLOAD, pending author confirmations and final ScholarOne proofreading.**

Not final submission until declarations, Emerald/ScholarOne formatting, and proofreading are confirmed.
