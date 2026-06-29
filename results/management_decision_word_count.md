# Management Decision Word Count Memo

Date: 2026-06-26  
Manuscript: `paper_C_level/manuscript/paper_management_decision.pdf` (post–guideline compliance)

Emerald *Management Decision* guideline: **5,000–8,000 words inclusive** (abstract, references, tables, figures, appendices).

## Method

1. **`texcount`:** Not available locally.
2. **`pdftotext`:** Not available locally.
3. **Primary method:** Python `pypdf` text extraction from compiled PDF, with section splits at `Purpose` / `1 Introduction` / end of Data Availability / `References`.
4. **Abstract cross-check:** LaTeX source strip count for Emerald structured-abstract limit (≤250 words).

**Important:** Final word count must be re-verified in ScholarOne/Emerald before submission.

## Counts (post–guideline compliance: Roman tables, source/credit lines)

| Component | Words | Notes |
|-----------|------:|-------|
| Structured abstract (LaTeX; incl. keywords + classification) | **192** | Authoritative for ≤250-word limit; heading now **Originality** (not Originality/value) |
| Structured abstract (PDF extraction) | 197 | Cross-check |
| Main text excluding references | **4,364** | Introduction through Data Availability |
| Body including abstract | ~4,561 | PDF extraction |
| References | **654** | PDF extraction |
| **All PDF text** | **5,228** | Full document text |

## Tables and figures

| Type | Count |
|------|------:|
| LaTeX tables | 3 (Roman numerals I–III) |
| External PNG figures cited in text | 6 |
| **Combined visual elements** | **9** |

Emerald-equivalent visual allowance: **280 × 9 = 2,520 words**

## Inclusive estimate

| Estimate | Words |
|----------|------:|
| All PDF text | 5,228 |
| Table/figure allowance | 2,520 |
| **Total inclusive estimate** | **7,748** |

## Assessment

The inclusive estimate (**~7,748 words**, pre–literature additions) falls **within** the Emerald 5,000–8,000 band. Literature citation pass (2026-06-25) added ~120 words to §2; re-verify in ScholarOne after upload.

## Literature additions update (2026-06-25)

Approximate addition: ~120 words in Literature Review (§2.1–§2.5). PDF page count unchanged at **18 pages**. Revised inclusive estimate: **~7,870 words** (still within 8,000 band; confirm in ScholarOne).

## Trimming options (document only — not applied)

If ScholarOne counter exceeds 8,000 words:

1. Move calibration figure to supplementary material
2. Move Table I predictor groups to supplementary table
3. Compress alternative-outcome subsection
4. Shorten Literature Review §2.1–2.2

## PDF page count

Compiled PDF: **18 pages** (post–guideline compliance; source notes add one page vs. 17-page micro-polish baseline).
