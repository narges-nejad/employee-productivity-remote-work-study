<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Paper A Analysis Scripts</div>

# 1. Purpose

A-level analysis pipeline: harmonize 2020+2021 NSW waves and run baseline econometric and ML models.

# 2. Files

| File | Description |
|---|---|
| `03_harmonize_waves.py` | Pool 2020 and 2021 into unified schema |
| `09_descriptives.py` | Table 2 descriptives by wave |
| `10_multinomial_logit.py` | Baseline multinomial logit (Model A) |
| `11_train_ml_models.py` | Random Forest and Gradient Boosting on pooled data |

# 3. Run Order

```bash
python3 code/paper_A/03_harmonize_waves.py
python3 code/paper_A/09_descriptives.py
python3 code/paper_A/10_multinomial_logit.py
python3 code/paper_A/11_train_ml_models.py
```

See [`../../paper_A_level/CODING_TASKS.md`](../../paper_A_level/CODING_TASKS.md) for planned scripts (O*NET, SHAP, LPA).
