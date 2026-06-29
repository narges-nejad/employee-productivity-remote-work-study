# Management Decision Literature Citation Additions Log

Date: 2026-06-25  
Target: `paper_C_level/manuscript/paper_management_decision.tex`, `paper_C_level_refs.bib`  
Backup: `paper_management_decision_pre_lit_citation_additions.*`, `paper_C_level_refs_pre_lit_citation_additions.bib`

## New citations added

| Key | Full citation | Section | Rationale |
|-----|---------------|---------|-----------|
| allen2015telecommuting | Allen, Golden, & Shockley (2015), *Psychological Science in the Public Interest* | §2.1 | Telecommuting effectiveness review; context-dependent outcomes |
| bloom2024hybrid | Bloom, Han, & Liang (2024), *Nature* | §2.1 | Hybrid-work RCT; retention without performance damage (distinct from existing `bloom2024`) |
| aksoy2025global | Aksoy et al. (2025), *PNAS* | §2.1 | Global WFH persistence/stabilization (complements `aksoy2022`) |
| minbaeva2018 | Minbaeva (2018), *Human Resource Management* | §2.3 | Credible human-capital analytics and managerial decision-making |
| kellogg2020 | Kellogg, Valentine, & Christin (2020), *Academy of Management Annals* | §2.3 | Algorithmic management and organizational control |
| williams2010 | Williams, Hartman, & Cavazotte (2010), *Organizational Research Methods* | §2.5 | Marker-variable CMV diagnostics; interpretive caution |
| saito2015 | Saito & Rehmsmeier (2015), *PLoS ONE* | §2.4 | Precision-recall evaluation under class imbalance |

## Skipped (per plan)

- raghavan2020 — existing governance cites sufficient
- spector2006 — Williams et al. (2010) covers marker-variable caution

## Prose edits

| Section | Addition |
|---------|----------|
| §2.1 | Two sentences on persistent remote/hybrid work + `\citep{allen2015telecommuting,bloom2024hybrid,aksoy2025global}` |
| §2.3 | Two sentences on credible HCA and algorithmic management + `\citep{minbaeva2018,kellogg2020}` |
| §2.4 | One sentence on precision-recall evaluation + `\citep{saito2015}` |
| §2.5 | Two sentences on cautious CMV/marker interpretation + `\citep{williams2010}` |

## Compile and verification

- **Compile status:** Success (`latexmk -pdf`, exit 0; bibtex + 3 pdflatex passes)
- **Page count:** 18 (unchanged)
- **Citations:** All 7 new keys resolve in `.bbl`; no `?` or undefined citations
- **Author-year format:** natbib + apalike preserved
- **Abstract:** Unchanged (192 words structured abstract)
- **Blind review:** `\blindreviewtrue` preserved
- **Submission package synced:** tex, pdf

## Manual verification notes

1. `bloom2024` (Bloom solo, *Finance & Development*) remains in bib but is not cited in new prose; `bloom2024hybrid` is the Nature hybrid-work RCT.
2. `aksoy2025global` (PNAS 2025) complements existing `aksoy2022` (Brookings 2022); both may appear in §2.1.
3. User label “Barrero et al. 2024” corresponds to Aksoy et al. (2025) in PNAS—author-year in PDF shows “Aksoy et al., 2025”.
4. **PNAS issue correction (2026-06-25):** `aksoy2025global` `number` corrected from `{22}` to `{27}` (Vol. 122 No. 27, e2509892122); DOI unchanged.

## Status

Literature review strengthened without changing the scientific story.
