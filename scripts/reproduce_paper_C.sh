#!/usr/bin/env bash
# Reproduce all C-level analysis outputs (metrics, robustness checks, clean data).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "=== C-level replication: NSW Remote Working Survey 2021 ==="

if [[ ! -f "data/raw/2021_rws.csv" && -f "Dataset - Ruth Menjivar/2021_rws.csv" ]]; then
  mkdir -p data/raw
  cp "Dataset - Ruth Menjivar/2021_rws.csv" data/raw/2021_rws.csv
  echo "Copied 2021 CSV to data/raw/2021_rws.csv"
fi

python3 code/paper_C/run_analysis.py
python3 code/paper_C/run_robustness.py

echo ""
echo "Replication complete. Key outputs:"
echo "  data_processed/paper_C/nsw_2021_clean.csv"
echo "  tables/paper_C/metrics_summary.json"
echo "  tables/paper_C/table_mae_mse_auxiliary.csv"
echo "  tables/paper_C/permutation_importance.csv"
echo "  tables/paper_C/robustness_without_wellbeing.csv"
