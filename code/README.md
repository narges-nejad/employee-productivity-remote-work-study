<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Analysis Code</div>

# 1. Purpose

Reproducible Python scripts for the C-level and A-level papers, plus shared NSW survey utilities.

# 2. Subdirectories

| Path | Description |
|---|---|
| [`shared/`](shared/) | Common parsing, Likert mapping, and 2021 dataset builder |
| [`paper_C/`](paper_C/) | C-level ML pipeline (`run_analysis.py`) |
| [`paper_A/`](paper_A/) | A-level harmonization, descriptives, logit, and ML baselines |

# 3. Usage

Run from repository root:

```bash
pip install -r requirements.txt
python3 code/paper_C/run_analysis.py
python3 code/paper_A/03_harmonize_waves.py
```

See root [`README.md`](../README.md) for full quick-start commands.
