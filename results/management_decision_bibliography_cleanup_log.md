# Management Decision Bibliography Cleanup Log

Date: 2026-06-25

## Scope

Final bibliography cleanup for Emerald *Management Decision* submission. Manuscript prose, empirical claims, tables, figures, title, abstract, and positioning unchanged except two `\citep{...}` key updates (`bujold2023` → `bujold2024`).

## Citation coverage

| Metric | Result |
|--------|--------|
| Unique keys cited in `paper_management_decision.tex` | **31** |
| Entries in `paper_C_level_refs.bib` after cleanup | **31** |
| Missing cited keys | **0** |
| `\bibitem` entries in compiled `.bbl` | **31** |
| Undefined citations in final compile | **0** |

## Entries removed (4)

| Key | Reason |
|-----|--------|
| `barrero2023` | Not cited in manuscript |
| `bloom2024` | Not cited (manuscript uses `bloom2024hybrid`) |
| `mccullagh1980` | Not cited; incorrect as Cambridge University Press `@book` |
| `pabilonia2024` | Not cited in manuscript |

## Key rename

| Old key | New key | Manuscript updates |
|---------|---------|-------------------|
| `bujold2023` | `bujold2024` | 2 `\citep{...}` calls (lines ~68, ~102) |

Publication year remains **2024** (matches journal volume).

## DOI additions

| Key | DOI |
|-----|-----|
| `chawla2002` | `10.1613/jair.953` |
| `chen2016` | `10.1145/2939672.2939785` |

## Metadata corrections

| Key | Change |
|-----|--------|
| `aksoy2025global` | Journal expanded to *Proceedings of the National Academy of Sciences of the United States of America*; vol. **122**, no. **27**, pages `e2509892122`, DOI retained |
| `datansw2021` | `urldate` removed; `note = {Accessed 26 June 2026 via the New South Wales open data portal}` |

## Capitalization protections

| Key | Protection applied |
|-----|-------------------|
| `ke2017` | `{{LightGBM}}` in title |
| `bujold2024` | `{AI}` in title (Responsible {AI} in Human Resources Management…) |
| `tambe2019` | `{Artificial Intelligence}` in title |
| `capasso2024` | `{Artificial Intelligence}` in title |
| Existing | `SMOTE`, `XGBoost`, `CatBoost`, `{HR}`, `{CFA}`, `{ROC}`, `{NSW}` unchanged |

## Month fields retained

| Key | Month |
|-----|-------|
| `barrero2021` | October (NBER WP 28731) |
| `gibbs2021` | October (BFI WP 2021-56) |

## Compile status

```bash
cd paper_C_level/manuscript && latexmk -pdf paper_management_decision.tex
```

- **Exit code:** 0
- **Pages:** 18
- **Warnings:** Pre-existing overfull `\hbox` only; no undefined citations in final pass
- **Bibliography:** Author–year (`natbib` + `apalike`), alphabetized; 31 references printed (no unused entries)

## Files synced

| File | Action |
|------|--------|
| `paper_C_level/manuscript/paper_C_level_refs.bib` | Updated |
| `paper_C_level/manuscript/paper_management_decision.tex` | Citation keys updated |
| `paper_C_level/manuscript/paper_management_decision.pdf` | Recompiled |
| `paper_C_level/submission_management_decision/References.bib` | Copied |
| `paper_C_level/submission_management_decision/Manuscript.tex` | Copied |
| `paper_C_level/submission_management_decision/Manuscript.pdf` | Copied |
| `overleaf/paper_C_level_refs.bib` | Copied |
| `overleaf/paper_management_decision.tex` | Copied; `\graphicspath{{figures/}}` preserved |

## Remaining reference-style notes (ScholarOne)

- Emerald typesetters may adjust Harvard-style punctuation after acceptance.
- `ajunwa2021` and `razali2023` lack DOIs in source metadata (cited and valid; not required for this cleanup).
- `apalike` does not print DOI fields in the reference list by default; DOIs are stored in `.bib` for completeness.
- Manual ScholarOne proofreading still recommended to confirm Emerald Harvard formatting.

## Status

**Bibliography cleanup complete** — all citations resolve; no unused references in the compiled PDF.
