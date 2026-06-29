# Management Decision Final Micro-Polish Log

Date: 2026-06-25  
Target: `paper_C_level/manuscript/paper_management_decision.tex`  
Backup: `paper_management_decision_pre_final_micro_polish.tex` / `.pdf`

## 1. Caution-language deduplication

| Location | Change |
|----------|--------|
| Results §4.2 (~233) | “individual employee evaluation or deployment” → “individual HR use” |
| Results §4.5 (~272) | Removed repeated “does not establish deployment readiness” (retained in Methods) |
| Results §4.5 (~281) | “not fairness validation or deployment certification” → “descriptive subgroup patterns only” |
| Discussion §5.1 (~289) | “modest-separability conclusion” → “pattern of similar class-balanced ceilings” |
| §5.3 (~339) | Prohibited-uses list → pointer to Table III and §5.4 |
| Conclusion (~357–361) | Merged duplicate deployable-classifier / individual-HR paragraphs into one practice paragraph |

§5.4 retained as authoritative governance paragraph. Abstract and Introduction unchanged.

## 2. Hold-out wording (exact replacements)

| Location | New wording |
|----------|-------------|
| §3.1 Data | “A supplementary 70/30 stratified hold-out split was retained for comparability with the initial analysis (1,058 training; 454 hold-out observations).” |
| §3.3 Validation | “Hold-out metrics from this supplementary split are reported for comparability but are not the primary basis for inference.” |
| §4.2 Results | “The supplementary 70/30 hold-out split reproduced the initial-analysis results: … These figures support comparability only; primary inference relies on repeated cross-validation.” |
| Figure 4 caption | “Supplementary 70/30 hold-out confusion matrices: …” |

## 3. Deep tabular transformers (exact replacements)

| Location | New wording |
|----------|-------------|
| §3.2 Modeling | “Deep tabular transformer models were outside the scope of this reproducible benchmark, which prioritized widely used and transparent tabular classifiers.” |
| Limitations #10 | “The benchmark did not include deep tabular transformer models because the study prioritized reproducible, widely used tabular classifiers rather than exhaustive model search.” |

## 4. Table III polish

- Caption: **Managerial reporting checklist for survey-based people analytics using employee-perception data**
- Lead-in: “managerial reporting checklist” framing
- Shortened “What to report” column cells
- Source line and Roman Table III preserved

**Stale:** `tables_management_decision.docx` — manual sync if Word upload required.

## 5. Figure 4 (confusion matrices)

- Updated `code/paper_C/revision/08_make_tables_figures.py`: vertical 2×1 composite, larger fonts, shorter panel titles
- New PNG: `figures/paper_C/revised/confusion_matrices_composite.png` (616×1085 px)
- LaTeX: `width=\linewidth`, `height=0.44\textheight`, `keepaspectratio`
- TIFF: `submission_management_decision/figures/Figure_4_confusion_matrices.tif` (300 DPI)
- Individual PNGs retained for QC

## 6. Figure 5 (block ablation)

- Updated `code/paper_C/revision/05_common_method_diagnostics.py`: reader-facing x-axis labels via `BLOCK_LABELS`
- Regenerated: `figures/paper_C/revised/block_ablation_results.png` (1500×900 px)
- TIFF: `submission_management_decision/figures/Figure_5_feature_block_ablation.tif` (300 DPI)
- Values and error bars unchanged (from `results/block_ablation_results.csv`)

## 7. Compile and verification

- **Compile status:** Success (`latexmk -pdf`, exit 0)
- **Page count:** 18
- **Citations:** No undefined-citation warnings
- **Blind review:** `\blindreviewtrue` preserved
- **Roman tables:** I–III; Source lines on all tables and figures
- **Submission synced:** tex, pdf, Figures 4–5 TIFF

## Status

Ready for ScholarOne upload pending manual docx/table sync and repository link verification.
