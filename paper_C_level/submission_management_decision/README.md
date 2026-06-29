<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Management Decision Submission Package</div>

# 1. Purpose

ScholarOne-ready artifacts for Emerald *Management Decision* submission. Working LaTeX source remains in `paper_C_level/manuscript/paper_management_decision.tex`; this folder holds **upload-ready copies** with professional file names.

# 2. ScholarOne upload files

| Upload file | Description |
|-------------|-------------|
| `Manuscript.pdf` | Blind-review PDF (18 pages) — **primary manuscript upload** |
| `Manuscript.tex` | LaTeX source (optional if portal accepts) |
| `References.bib` | Bibliography (optional with LaTeX source) |
| `Manuscript.docx` | Optional Word export — review formatting before upload if required |
| `Tables.docx` | Separate editable Tables I–III |
| `figures/Figure_1.tif` … `Figure_6.tif` | Figure files at 300 DPI (upload separately if required) |

# 3. Internal reference files (do not upload unless required)

| File | Purpose |
|------|---------|
| `Declarations_Draft.md` | ScholarOne declaration field drafts |
| `figure_inventory.md` | Caption, credit, and dimension reference |
| `submission_readiness_checklist.md` | Pre-upload checklist |

# 4. Sync from manuscript folder

After editing `paper_C_level/manuscript/paper_management_decision.tex`, recompile and copy:

```bash
cd paper_C_level/manuscript && latexmk -pdf paper_management_decision.tex
cp paper_management_decision.tex ../submission_management_decision/Manuscript.tex
cp paper_management_decision.pdf ../submission_management_decision/Manuscript.pdf
cp paper_C_level_refs.bib ../submission_management_decision/References.bib
```

# 5. Before upload

1. Confirm declarations with all authors (see `Declarations_Draft.md`)
2. Re-verify word count in ScholarOne
3. Sync `Tables.docx` if Table III changed in LaTeX
4. Upload figures separately if ScholarOne requires

See `../../results/management_decision_submission_checklist.md` for the full guideline checklist.
