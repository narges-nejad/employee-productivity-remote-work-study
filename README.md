<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Nima Employees Productivity Prediction</div>

# 1. Project Overview

Two-paper research program on **self-reported employee productivity** in remote and hybrid work using the public **NSW Remote Working Survey** (2020 and 2021 waves).

| Paper | Folder | Status |
|---|---|---|
| **C-level** — Responsible people-analytics benchmark (2021) | `paper_C_level/` | `paper_revised.tex` + revision pipeline |
| **A-level** — Hybrid work-system design framework (2020+2021 + O*NET) | `paper_A_level/` | Theory + draft PDF; baseline analysis started |

# 2. Repository Structure

| Path | Purpose |
|---|---|
| `paper_C_level/replication/` | C-level replication guide and anonymized-repo instructions |
| `data/raw/` | Public survey CSV placement (`README.md` + download instructions) |
| `paper_A_level/` | A-level theory, plans, manuscript drafts, coding tasks |
| `code/shared/` | Shared NSW parsing and feature utilities |
| `code/paper_C/` | Reproducible C-level analysis (`run_analysis.py`) |
| `code/paper_A/` | A-level harmonization and baseline models |
| `data_processed/` | Cleaned analytic datasets |
| `tables/` | Exported metrics and result tables |
| `crosswalks/` | NSW occupation → O*NET crosswalk |
| `docs/` | Journal targeting, reviewer memos, checklists |
| `scripts/reproduce_paper_C.sh` | Original C-level replication |
| `scripts/reproduce_paper_C_revision.sh` | Full revision pipeline (benchmark, CMV, fairness) |
| `scripts/build_latex.sh` | Build both PDFs |

# 3. Source Data

| File | Description |
|---|---|
| `Dataset - Ruth Menjivar/2020_rws.csv` | NSW Remote Working Survey 2020 (~1,507 rows) |
| `Dataset - Ruth Menjivar/2021_rws.csv` | NSW Remote Working Survey 2021 (~1,512 rows) |
| `06-08 Employees Produtivity Prediction.docx` | Original C-level practicum manuscript |
| `Predictive Modeling of Employees Productivity.ipynb` | Original Colab analysis notebook |

# 4. Quick Start

```bash
pip install -r requirements.txt

# C-level: reproduce metrics and export tables
bash scripts/reproduce_paper_C.sh

# A-level: harmonize waves + baseline models
python3 code/paper_A/03_harmonize_waves.py
python3 code/paper_A/09_descriptives.py
python3 code/paper_A/10_multinomial_logit.py
python3 code/paper_A/11_train_ml_models.py

# Build PDFs
./scripts/build_latex.sh
```

# 5. Key Outputs

| Output | Path |
|---|---|
| C-level PDF | `paper_C_level/manuscript/paper_C_level.pdf` |
| A-level PDF | `paper_A_level/manuscript/paper_A_level.pdf` |
| C-level metrics | `tables/paper_C/metrics_summary.json` |
| A-level descriptives | `tables/paper_A/table2_descriptives_by_wave.csv` |
| Journal targeting | `docs/journal_targeting_strategy.md` |
| Cover letters | `paper_C_level/submission/`, `paper_A_level/submission/` |

# 6. Authors

- **C-level:** Ruth Menjivar, Nima Molavi, Narges Nejad
- **A-level:** Narges Nejad, Nima Molavi, Ruth Menjivar

# 7. Remaining Work

**C-level:** Journal-specific formatting; optional sync of markdown manuscript with final LaTeX metrics.

**A-level:** O*NET download/merge, complete occupation crosswalk, SHAP, latent profile analysis, populate remaining Results sections.

See `paper_A_level/CODING_TASKS.md` for the full task list.
