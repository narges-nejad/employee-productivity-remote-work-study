<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">NSW Remote Working Survey — Raw Data</div>

# 1. Purpose

This folder holds the **2021 NSW Remote Working Survey** CSV used by the C-level replication scripts. The file is not redistributed in anonymized review repositories; reviewers download it from the official open-data portal.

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
python3 code/paper_C/run_analysis.py
```

The script should report `N = 1512` and write metrics to `tables/paper_C/metrics_summary.json`.

# 4. Legacy path

If you are working in the authors' local project copy, the same file may already exist at `Dataset - Ruth Menjivar/2021_rws.csv`. The analysis scripts check both locations automatically.
