# Management Decision Style Prose Polish Log

Date: 2026-06-26

## Baseline

- Source: `paper_C_level/manuscript/paper_management_decision.tex` (post–guideline compliance, 18 pages)
- Backups:
  - `paper_C_level/manuscript/paper_management_decision_pre_style_polish.tex`
  - `paper_C_level/manuscript/paper_management_decision_pre_style_polish.pdf`

## Changes applied

### Bold cleanup

Removed `\textbf{}` from body prose:

- RQ1–RQ4 labels (now plain `\noindent RQ1.` etc.; question text unchanged)
- Outcome definition (`\emph{self-reported perceived productivity}`)
- Validation design (“Main evidence”, nested CV sentence)
- Results “leading cluster”
- Protocol 1–3 itemize labels (formal list retained without bold)

**Kept bold:** title, structured abstract labels, Keywords, Article classification.

### Em-dash removal (body only)

Replaced prose em dashes (`---`) with commas, parentheses, or restructured sentences in Introduction, Literature Review, Discussion, and Conclusion. **Preserved:** abstract heading separators (`Purpose---`, etc.) and numeric ranges (`0.51--0.52`).

### Colon smoothing

Rewrote mechanical colon constructions in body paragraphs, including:

- “misleading: a model” → “misleading because a model”
- “three measurement layers:” → integrated three-sentence definition block
- “baseline is necessary: without it” → “baseline is also necessary because…”
- “policy relevance: survey analytics” → “policy relevance because survey analytics”
- “measurement problem: class-balanced” → “measurement problem, and class-balanced”
- “under class imbalance:” (before figure) → period
- “under imbalance: mean cross-validated” → “under imbalance. Mean cross-validated”
- Conclusion “prediction claims: compare” → “claims by comparing”

**Preserved colons** in abstract labels, captions, table notes, protocol itemize, Data Availability URL, and metric notation.

### Managerial checklist rewrite

Converted numbered inline checklist `(1)–(6)` in Managerial Implications into flowing prose preserving all six verification items.

### Definition-style integration

- Three measurement layers (§2.1): glossary-style colon list → connected sentences with `\emph{}` terms
- Measurement evaluation vs. deployment-ready classification (§2.3): merged into one integrated paragraph
- Construct validity opening: “asks whether” → “concerns whether”

**Unchanged distinctions:** objective vs. manager-rated vs. self-reported productivity; measurement evaluation vs. deployment; possible vs. proven CMV.

## Empirical and compliance preservation

- No numbers, model names, metrics, table values, figure content, citations, or RQ wording changed
- Structured abstract headings unchanged; **192 words** (≤250)
- Roman tables (I–III), all figure/table Source lines, blind review, title, six keywords, article classification preserved

## Compile verification

```bash
cd paper_C_level/manuscript && latexmk -pdf paper_management_decision.tex
```

| Check | Result |
|-------|--------|
| PDF generated | Yes — **18 pages** |
| Abstract ≤250 words | Yes — 192 |
| Roman tables | Yes |
| Source lines | Yes |
| Blind review | Yes |
| Overclaiming audit | PASS |

Synced `paper_management_decision.tex` / `.pdf` to `paper_C_level/submission_management_decision/`.

## Status

Style-polished manuscript ready for ScholarOne upload; Management Decision compliance preserved.
