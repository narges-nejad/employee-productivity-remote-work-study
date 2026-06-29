# Page Length and Format Memo

Date: 2025-06-25  
Manuscript: `paper_revised.pdf` (post final strict-review)

## Current Metrics

| Metric | Value |
|--------|-------|
| Page count | **18 pages** (generic article class, 11pt, A4, 1in margins) |
| Approximate word count | ~5,500–6,000 body words (estimated from ~4,450 LaTeX source tokens excluding commands) |
| Figures in main text | **6** |
| Tables in main text | **3** |
| References | **28** entries in `paper_C_level_refs.bib` |

## Format Suitability

| Format | Suitable? | Notes |
|--------|-----------|-------|
| Regular article | **Yes** | Primary target |
| Applied analytics paper | **Yes** | Benchmark + governance framing |
| Methods/benchmark paper | **Yes** | Reproducible open-data benchmark |
| Short communication | **No** | Typical limit 6–8 pages; current 18 |
| Research note | **No** | Usually shorter than full article |

## Suggested Trimming Plan (If Journal Requires Shorter Length)

**Keep in main text (priority):**
- Table 2 (leading cluster benchmark)
- Table 3 (responsible reporting standard)
- Figure 1 (class distribution)
- Figure 2 (model comparison macro F1)
- Figure 5 (block ablation)
- Responsible-use framing in Discussion and Conclusion

**Move to appendix (if needed):**
- §4.7 Alternative outcome specifications
- §4.10 Calibration figure and detailed calibration prose
- Extended model list in Methods (keep summary in main text)
- Hold-out comparability details (§4.5)

**Compress only if necessary:**
- Literature Review (currently ~4 pages of content)
- Do **not** remove responsible-use boundaries, CMV caution, or nested-CV limitation

## Recommendation

Submit as a **full regular article** to HR/analytics journals (e.g., IJHRM, Employee Relations, JOEUC). Do not target short-communication formats without substantial trimming.
