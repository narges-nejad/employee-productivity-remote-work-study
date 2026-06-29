# Management Decision Adaptation Log

Date: 2026-06-26

## Baseline

- Source: `paper_C_level/manuscript/paper_revised.tex` (18 pages, post–targeted structural polish)
- Backups created before adaptation:
  - `paper_C_level/manuscript/paper_revised_pre_management_decision_adaptation.tex`
  - `paper_C_level/manuscript/paper_revised_pre_management_decision_adaptation.pdf`
- New variant: `paper_C_level/manuscript/paper_management_decision.tex` → `paper_management_decision.pdf`

## Changes Applied

### Front matter

| Item | Change |
|------|--------|
| Title | **Responsible People Analytics for Remote-Work Decisions** |
| PDF title (blind) | Updated in `\hypersetup{pdftitle=...}` |
| Abstract | Emerald structured abstract (Purpose / Design / Findings / Practical implications / Originality/value); **192 words** |
| Keywords | 6 keywords: people analytics; remote work; perceived productivity; class imbalance; construct validity; responsible AI |
| Classification | Research paper (after keywords) |
| References | `\usepackage[authoryear,round,longnamesfirst]{natbib}`; `\bibliographystyle{apalike}` (see note below) |
| Citations | All `\cite{}` converted to `\citep{}` for author–year rendering |

**Bibliography note:** Planned `agsm.bst` is not installed in the local TeX environment. `apalike` was used as the closest available author–year style and compiles cleanly. Final Emerald Harvard formatting must be verified in ScholarOne or the official MD template at submission.

### Prose reframing (no numeric changes)

- **Introduction:** Managerial decision-problem framing; dashboard accuracy risk; decision-oriented open-data benchmark; contribution paragraph reframed for Management Decision readers; closing sentence linking class-balanced evaluation to construct-validity diagnostics
- **§2.5:** Conceptual framework bridge updated for decision-oriented benchmark structure
- **Results §4.2:** Subsection renamed to *Main Decision-Oriented Analytics Benchmark*; leading cluster framed as no decisive winner
- **Results §4.3:** KNN paragraph emphasizes accuracy misleading under imbalance
- **Results §4.4:** Resampling does not solve measurement problem
- **Results §4.8:** Block ablation interpretive implications for survey analytics
- **Results §4.10:** Calibration as diagnostic only
- **Results §4.11:** Descriptive subgroup audit not fairness validation
- **Managerial Implications:** Explicit six-point manager checklist added
- **Conclusion:** HR leaders → managers and analytics teams

### Unchanged (by design)

- All empirical numbers, tables, figures, RQ1–RQ4, Methods detail, Governance boundaries
- `paper_revised.tex` (baseline manuscript untouched except pre-adaptation backup)
- `paper_C_level_refs.bib` entry content

## Compile Verification

```bash
cd paper_C_level/manuscript && latexmk -pdf paper_management_decision.tex
```

| Check | Result |
|-------|--------|
| PDF generated | Yes — **17 pages** |
| Structured abstract | Yes |
| 6 keywords + classification | Yes |
| Conceptual framework before Methodology | Yes (§2.5) |
| Blind review (`\blindreviewtrue`) | Yes |
| Citations resolve | Yes (apalike + natbib authoryear) |
| Internal `results/` paths in PDF body | No |

## QC Script Note

`code/paper_C/revision/09_qc_checklist.py` scans `paper_revised.tex` only. Manual overclaiming audit performed on `paper_management_decision.tex` — see `results/management_decision_overclaiming_audit.md`.

## Status

**READY FOR SCHOLARONE SUBMISSION PREP** — not final submission until Emerald template, inclusive word count, live repository link, and author declarations are confirmed.
