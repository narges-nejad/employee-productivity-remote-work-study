<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Overleaf Project — Management Decision Manuscript</div>

# 1. Purpose

Self-contained LaTeX project for Emerald *Management Decision* manuscript compilation on [Overleaf](https://www.overleaf.com). Upload this entire folder as a new project (or zip and upload).

# 2. Contents

| File / folder | Description |
|---------------|-------------|
| `paper_management_decision.tex` | Main manuscript (blind review enabled) |
| `paper_C_level_refs.bib` | Bibliography (`natbib` + `apalike`) |
| `figures/` | Six PNG figures referenced by the manuscript |

### Figures (`figures/`)

| File | Manuscript use |
|------|----------------|
| `conceptual_framework.png` | Conceptual framework (Literature Review) |
| `class_distribution.png` | Class distribution |
| `model_comparison_macro_f1.png` | Model comparison |
| `confusion_matrices_composite.png` | Supplementary hold-out confusion matrices |
| `block_ablation_results.png` | Feature-block ablation |
| `calibration_plot.png` | Reliability diagram |

# 3. Overleaf setup

1. Create a new blank project or upload this folder / a zip of it.
2. Set **Main document** to `paper_management_decision.tex` (Menu → Main document).
3. Set **Compiler** to **pdfLaTeX**.
4. Recompile twice so citations and cross-references resolve.

# 4. Sync from repo

When the manuscript is edited in `paper_C_level/manuscript/`, refresh this folder:

```bash
cp paper_C_level/manuscript/paper_management_decision.tex overleaf/
cp paper_C_level/manuscript/paper_C_level_refs.bib overleaf/
# Re-apply \graphicspath{{figures/}} if the source tex still uses ../../figures/...
cp figures/paper_C/revised/*.png overleaf/figures/   # only the six files listed above
```

After copying `.tex` from the manuscript folder, ensure line 19 remains `\graphicspath{{figures/}}` (not the repo-relative path).

**Last synced from `paper_C_level/manuscript/`:** 2026-06-27 (`.tex`, `paper_C_level_refs.bib`, six PNG figures; updated Conclusion; Khazrak future-work citation; blind-review-safe Data Availability).

# 5. Not included

ScholarOne submission files (`Manuscript.pdf`, `.tif` exports, `Tables.docx`) live in `paper_C_level/submission_management_decision/` and are not required for Overleaf.
