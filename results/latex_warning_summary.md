# LaTeX Warning Summary

Date: 2025-06-25  
File: `paper_C_level/manuscript/paper_revised.tex`

## Compile Status

**SUCCESS** — `paper_revised.pdf` generated (18 pages, 593 KB).

Command: `latexmk -pdf paper_revised.tex`

## Major Warnings Before Fixes

| Warning | Cause |
|---------|-------|
| Duplicate hyperref IDs (`table.1`, `figure.1`, …) | `[H]` float placement with default hypertexnames |
| Overfull hbox: Keywords line | Keywords outside abstract |
| Overfull hbox: Data Availability URL | Long `\url{}` string |
| Overfull hbox: Methods construct-validity paragraph | Long single paragraph |

## Fixes Applied

1. **`hypertexnames=false`** on hyperref — eliminates duplicate float anchor warnings
2. **Keywords moved inside abstract** — reduces title-page overfull hbox
3. **Data Availability URL** — `\href{url}{short display text}` instead of full `\url{}`
4. **Construct-validity paragraph split** — two sentences instead of one long list
5. **Table 3** — `tabularx` with `\footnotesize` for width control

## Remaining Warnings (Harmless or Template-Dependent)

| Warning | Severity | Notes |
|---------|----------|-------|
| Overfull hbox ~6pt (scikit-learn preprocessing) | Minor | May resolve under journal font/template |
| Overfull hbox ~17pt (Cramér's V paragraph) | Minor | Acceptable at review stage |
| Overfull hbox ~13pt (Conclusion opening) | Minor | Acceptable |
| Overfull hbox ~8pt (Data Availability href) | Minor | Much improved vs full URL |
| Underfull hbox in bibliography (author name break) | Harmless | Natbib/bibliography line breaking |
| `xurl` package unavailable | N/A | Worked around with `\href{}` |

## Not Attempted

- Global `\sloppy` (would harm typography)
- `hypcap=false` (unsupported in local hyperref version)

## Verdict

Remaining warnings are **cosmetic** and do not block journal-template adaptation.
