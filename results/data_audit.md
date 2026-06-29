# Data Audit — NSW Remote Working Survey 2021

**Source:** `/home/narges/projects/NimaEmployeesProdutivityPrediction/data/raw/2021_rws.csv`
**Analytic N:** 1512

## Outcome: productivity_class

| Class | Label | N | % |
|-------|-------|---:|---:|
| 0 | Same | 330 | 21.8% |
| 1 | Less | 216 | 14.3% |
| 2 | More | 966 | 63.9% |

## Signed productivity score

- Mean: 0.174
- SD: 0.241
- Median: 0.200
- Min: -0.50
- Max: 0.50

## Industry 3-cat distribution

Industry_3cat
0     224
1    1288

## Occupation 3-cat distribution

Occupation_3cat
0      72
1    1326
2     114

## Demographics (audit only, not predictors)

- Gender categories: 4
- Age bands: {'<=34': 472, '35-44': 444, '45-54': 310, '55+': 286}
- Metro/Regional: {'Metro': 1159, 'Regional': 353}
- Caregiving proxy (household): {1: 1081, 0: 431}

## Predictor missingness

See `data_audit.csv` for per-variable detail.

Variables with any missing: ['Remote_Pct_Last_Year', 'Remote_Pct_This_Year', 'Preferred_Remote_Pct_Last_Year', 'Hours_Working_Remote', 'Hours_Working_Onsite']