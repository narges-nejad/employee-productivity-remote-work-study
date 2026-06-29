#!/usr/bin/env bash
# Reproduce full paper C revision pipeline (correction pass).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "=== Step 0: backup pre-correction outputs ==="
python3 code/paper_C/revision/00_backup_pre_correction.py

echo "=== Step 1: audit and reproduce original ==="
python3 code/paper_C/revision/01_data_audit.py
python3 code/paper_C/revision/02_reproduce_original.py

echo "=== Step 2: main benchmark (5x5 default + class_weighted) ==="
python3 code/paper_C/revision/03_main_benchmark.py

echo "=== Step 3: resampling comparison ==="
python3 code/paper_C/revision/03_resampling_comparison.py

echo "=== Step 4: alternative outcomes ==="
python3 code/paper_C/revision/04_ordinal_and_alternative_outcomes.py

echo "=== Step 5: CMV diagnostics and block ablation ==="
python3 code/paper_C/revision/05_common_method_diagnostics.py

echo "=== Step 6: interpretability ==="
python3 code/paper_C/revision/06_interpretability.py

echo "=== Step 7: calibration ==="
python3 code/paper_C/revision/03_calibration.py

echo "=== Step 8: fairness audit ==="
python3 code/paper_C/revision/07_fairness_responsible_use.py

echo "=== Step 9: optional DL ==="
python3 code/paper_C/revision/03b_modern_dl_optional.py || true

echo "=== Step 10: figures and tables ==="
python3 code/paper_C/revision/08_make_tables_figures.py

echo "=== Step 11: final polish ==="
python3 code/paper_C/revision/10_final_polish.py

echo "=== Step 12: QC ==="
python3 code/paper_C/revision/09_qc_checklist.py

echo "=== Revision correction pipeline complete ==="
