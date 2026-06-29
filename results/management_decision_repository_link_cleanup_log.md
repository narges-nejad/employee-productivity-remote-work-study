# Management Decision Repository Link Cleanup Log

Date: 2026-06-25

## Reason

Removed pre-submission anonymized repository URL and verification requirements from the Management Decision manuscript and active submission support files. Replication materials are now declared for release upon acceptance only.

## Manuscript changes

- Removed `\newcommand{\AnonRepoURL}{...}` from active LaTeX sources.
- Replaced Data Availability paragraph: no anonymized URL; upon-acceptance public replication repository; NSW open data portal retained; reproduction instructions retained; permanent public archive upon acceptance retained.
- No changes to empirical claims, numbers, tables, figures, title, abstract, or references (except Data Availability prose).

## Files updated

| File | Change |
|------|--------|
| `paper_C_level/manuscript/paper_management_decision.tex` | Data Availability + removed `\AnonRepoURL` |
| `paper_C_level/manuscript/paper_management_decision.pdf` | Recompiled |
| `paper_C_level/submission_management_decision/Manuscript.tex` | Synced from manuscript |
| `paper_C_level/submission_management_decision/Manuscript.pdf` | Synced from manuscript |
| `overleaf/paper_management_decision.tex` | Synced Data Availability wording |
| `results/management_decision_submission_checklist.md` | Removed repo verification row and banner |
| `paper_C_level/submission_management_decision/submission_readiness_checklist.md` | Removed repo verification reminder |
| `paper_C_level/submission_management_decision/Declarations_Draft.md` | Upon-acceptance Data Availability |
| `paper_C_level/submission_management_decision/README.md` | Removed repo check from before-upload list |
| `results/management_decision_declarations.md` | Upon-acceptance Data Availability |
| `results/source_package_readiness_note.md` | Removed repo verification sections |
| `paper_C_level/README.md` | MD-specific status and reproduction notes |
| `results/management_decision_guideline_compliance_log.md` | Status line updated |
| `results/management_decision_section_flow_polish_log.md` | Removed repo check from remaining tasks |

## Not edited (historical backups)

Pre-polish `.tex` backups, `paper_revised.tex`, and older pass logs retain prior anonymized-repo wording as historical snapshots.

## Final Data Availability wording (manuscript)

> Replication code, preprocessing scripts, model outputs, and generated result tables will be made available in a public replication repository upon acceptance. The public 2021 NSW Remote Working Survey can be downloaded from the NSW open data portal (datansw2021). To reproduce the analysis, users should place the 2021 CSV in the documented raw-data path and run the supplied reproduction script. A permanent public archive will be provided upon acceptance.

## Verification

- [x] PDF compiles cleanly (**18 pages**, exit code 0; pre-existing overfull hbox warnings only)
- [x] No `anonymous.4open.science` in active manuscript `.tex` or PDF strings
- [x] Active MD checklists/declarations no longer require repository-link verification
- [x] `\blindreviewtrue` unchanged

## Compile

```bash
cd paper_C_level/manuscript && latexmk -pdf paper_management_decision.tex
```

---

## Update: blind-review-safe Data Availability (2026-06-27)

### Reason

The Data Availability section no longer references an anonymized repository (correct for blind review). The interim wording used **"corresponding author,"** which can imply identifiable contact during double-blind review. Replaced with plural **"authors"** and an explicit journal-policy / blind-review qualifier.

### Manuscript change

- **Removed:** "corresponding author upon reasonable request"
- **Added:** "authors upon reasonable request, subject to journal policy and blind-review requirements"
- **Unchanged:** public NSW open data portal citation (`datansw2021`); no repository URL; `\blindreviewtrue`; empirical content, tables, figures, title, abstract, references

### Files updated

| File | Change |
|------|--------|
| `paper_C_level/manuscript/paper_management_decision.tex` | Blind-review-safe Data Availability |
| `paper_C_level/manuscript/paper_management_decision.pdf` | Recompiled (18 pages) |
| `paper_C_level/submission_management_decision/Manuscript.tex` | Synced |
| `paper_C_level/submission_management_decision/Manuscript.pdf` | Synced |
| `overleaf/paper_management_decision.tex` | Synced |
| `paper_C_level/submission_management_decision/Declarations_Draft.md` | Synced |
| `results/management_decision_declarations.md` | Synced |
| `results/management_decision_submission_checklist.md` | Row 12 evidence updated |
| `paper_C_level/README.md` | Replication policy note updated |

### Final Data Availability wording (manuscript)

> The 2021 NSW Remote Working Survey is publicly available from the NSW open data portal (datansw2021). Replication code, preprocessing scripts, model outputs, and generated result tables are available from the authors upon reasonable request, subject to journal policy and blind-review requirements.

### Verification

- [x] PDF compiles cleanly (**18 pages**, exit code 0; pre-existing overfull hbox warnings only)
- [x] No `anonymous.4open.science` in active manuscript `.tex` or PDF
- [x] No "corresponding author" in Data Availability (active files)
- [x] No repository link in Data Availability
- [x] `\blindreviewtrue` unchanged; title page shows anonymous author line
