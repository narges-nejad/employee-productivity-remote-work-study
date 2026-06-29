<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Paper C Analysis Scripts</div>

# 1. Purpose

Reproduce the C-level applied ML classification study on the 2021 NSW Remote Working Survey.

# 2. Files

| File | Description |
|---|---|
| `run_analysis.py` | Builds clean 2021 dataset, trains five classifiers, exports metrics to `tables/paper_C/` |
| `run_robustness.py` | Permutation importance (Random Forest) and no-well-being robustness comparison |
| `revision/` | **Upgrade pipeline** (01–09): repeated CV benchmark, CMV diagnostics, fairness audit, figures |

Both scripts locate the 2021 CSV via `resolve_2021_csv()` (`data/raw/2021_rws.csv` or legacy local path).

# 3. Run

```bash
bash scripts/reproduce_paper_C.sh
bash scripts/reproduce_paper_C_revision.sh   # expanded benchmark + CMV + fairness
```

Outputs: `data_processed/paper_C/nsw_2021_clean.csv`, `tables/paper_C/metrics_summary.json`, `results/` (revision), `figures/paper_C/revised/`.
