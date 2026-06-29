#!/usr/bin/env bash
# Build a blind-review replication bundle (no author-identifying paths or manuscript).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

REPO_NAME="nsw-remote-productivity-benchmark-2021"
OUT_DIR="paper_C_level/replication/dist/${REPO_NAME}"

echo "=== Packaging anonymized replication bundle ==="
rm -rf "$OUT_DIR"
mkdir -p "$OUT_DIR"/{scripts,code/shared,code/paper_C,data/raw,tables/paper_C,replication}

cp requirements.txt "$OUT_DIR/"
cat > "$OUT_DIR/scripts/reproduce_paper_C.sh" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
echo "=== C-level replication: NSW Remote Working Survey 2021 ==="
if [[ ! -f "data/raw/2021_rws.csv" ]]; then
  echo "ERROR: Place the 2021 CSV at data/raw/2021_rws.csv (see data/raw/README.md)" >&2
  exit 1
fi
python3 code/paper_C/run_analysis.py
python3 code/paper_C/run_robustness.py
echo ""
echo "Replication complete. Key outputs:"
echo "  data_processed/paper_C/nsw_2021_clean.csv"
echo "  tables/paper_C/metrics_summary.json"
EOF
chmod +x "$OUT_DIR/scripts/reproduce_paper_C.sh"
cp code/paper_C/run_analysis.py code/paper_C/run_robustness.py "$OUT_DIR/code/paper_C/"

cat > "$OUT_DIR/data/raw/README.md" <<'EOF'
<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">NSW Remote Working Survey — Raw Data</div>

# 1. Purpose

This folder holds the **2021 NSW Remote Working Survey** CSV used by the replication scripts. The file is not redistributed in this repository; download it from the official open-data portal.

# 2. Download

1. Open the Data.NSW dataset page: [NSW Remote Working Survey](https://data.nsw.gov.au/data/dataset/nsw-remote-working-survey)
2. Download the **2021 wave** CSV export.
3. Save it here as:

```
data/raw/2021_rws.csv
```

# 3. Verification

After placing the file, from the repository root run:

```bash
bash scripts/reproduce_paper_C.sh
```

The script should report `N = 1512` and write metrics to `tables/paper_C/metrics_summary.json`.
EOF

# Blind-review copy: single public path only (no author-local legacy paths).
sed '/Dataset - Ruth Menjivar/d' code/shared/productivity_utils.py > "$OUT_DIR/code/shared/productivity_utils.py"
cp tables/paper_C/*.csv tables/paper_C/metrics_summary.json "$OUT_DIR/tables/paper_C/"

cat > "$OUT_DIR/replication/README.md" <<'EOF'
<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">NSW Remote Work Productivity Benchmark — Replication</div>

# 1. Purpose

Replication materials for a blind-review applied ML benchmark on self-reported remote-work productivity using the 2021 NSW Remote Working Survey (N = 1,512).

# 2. Quick start

```bash
pip install -r requirements.txt
# Download 2021 CSV from Data.NSW → data/raw/2021_rws.csv (see data/raw/README.md)
bash scripts/reproduce_paper_C.sh
```

# 3. Outputs

Key files under `tables/paper_C/`: `metrics_summary.json`, `table2_holdout_metrics.csv`, `table5_cv_metrics.csv`, `permutation_importance.csv`, `robustness_without_wellbeing.csv`, `table_mae_mse_auxiliary.csv`.

Survey microdata: [NSW Remote Working Survey on Data.NSW](https://data.nsw.gov.au/data/dataset/nsw-remote-working-survey).
EOF

cat > "$OUT_DIR/.gitignore" <<'EOF'
data/raw/2021_rws.csv
data_processed/
__pycache__/
*.pyc
.DS_Store
EOF

cat > "$OUT_DIR/README.md" <<'EOF'
# NSW remote-work productivity benchmark (2021 wave)

Blind-review replication package for supervised multiclass classification of self-reported remote-work productivity (NSW Remote Working Survey, N = 1,512).

## Reproduce

```bash
pip install -r requirements.txt
# Place 2021 CSV at data/raw/2021_rws.csv — see data/raw/README.md
bash scripts/reproduce_paper_C.sh
```

See `replication/README.md` for output file descriptions.
EOF

ARCHIVE="paper_C_level/replication/dist/${REPO_NAME}.zip"
rm -f "$ARCHIVE"
if command -v zip >/dev/null 2>&1; then
  (cd paper_C_level/replication/dist && zip -rq "$(basename "$ARCHIVE")" "$REPO_NAME")
  echo "  Archive:   $ARCHIVE"
else
  TAR="paper_C_level/replication/dist/${REPO_NAME}.tar.gz"
  tar -czf "$TAR" -C paper_C_level/replication/dist "$REPO_NAME"
  echo "  Archive:   $TAR (zip not installed)"
fi
echo ""
echo "Bundle ready:"
echo "  Directory: $OUT_DIR"
echo ""
echo "Next steps (see paper_C_level/replication/PUBLISH_ANONYMIZED_REPO.md):"
echo "  1. cd $OUT_DIR && git init && git add . && git commit -m 'Anonymized replication bundle'"
echo "  2. Push to a new private GitHub repository"
echo "  3. Create mirror at https://anonymous.4open.science/"
echo "  4. Set \\\\blindreviewtrue and verify \\\\AnonRepoURL in paper_C_level/manuscript/paper_C_level.tex"
