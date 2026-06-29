<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Empirical Analysis, SHAP, Profiles, and Robustness Plan</div>

# 1. Empirical Analysis Plan (Prompt 10)

## Phase 1: Data Preparation

1. Harmonize NSW 2020 and 2021 into pooled panel with wave indicator
2. Reconstruct productivity outcome (same parser as C-level, documented independently)
3. Build construct indices: organizational support, autonomy, coordination, well-being, preference fit
4. Merge O*NET occupation indicators at `occ_major_8` (+ narrow sensitivity)
5. Create analysis-ready data dictionary and frozen `analysis_dataset.parquet`

## Phase 2: Descriptive Analysis

1. Sample characteristics by wave (Table 2)
2. Productivity class distribution by wave and occupation group
3. 2020 vs 2021 comparison of remote intensity, support, autonomy, collaboration, well-being
4. Correlation matrix of work-system constructs

## Phase 3: Theory-Driven Baseline Models

| Model | Purpose |
|---|---|
| **Multinomial logistic regression** | Test H1--H7 on three-class outcome |
| **Ordinal logistic regression (robustness)** | Treat classes as ordered if justified |
| **Binary logit** | More productive vs. not (robustness) |
| **Wave-interacted models** | Test temporal shifts in predictor strength |

**Specifications:**

- Model A: employee-level constructs only
- Model B: employee + O*NET indicators
- Model C: Model B + interaction terms (Remote_Pct x Coordination_Intensity, Remote_Pct x Remote_Suitability)

## Phase 4: Interpretable Machine Learning

| Algorithm | Role |
|---|---|
| **Gradient Boosting** | Primary nonlinear model (CV stability from C-level work) |
| **Random Forest** | Comparison; strong macro-F1 for imbalance |
| **XGBoost (optional)** | If available; compare interpretability and performance |

**Requirements:**

- Pipeline-based preprocessing (no leakage)
- Class weights / balanced metrics
- 5-fold stratified CV + hold-out test
- Save models for SHAP analysis

**ML supports theory by:** confirming nonlinearities, interaction patterns, and relative importance aligned (or not) with hypothesized constructs.

## Phase 5: SHAP Analysis (Prompt 12)

See Section 2 below.

## Phase 6: Latent Profile Analysis / Clustering (Prompt 13)

See Section 3 below.

## Phase 7: Temporal Comparison 2020 vs 2021 (Prompt 14)

See Section 4 below.

## Phase 8: Robustness Checks (Prompt 15)

See Section 5 below.

---

# 2. SHAP Analysis Plan (Prompt 12)

## 2.1 Objectives

SHAP is used for **decision support**, not model novelty:

- Identify which work-system misalignments most strongly shift productivity-class probabilities
- Translate nonlinear patterns into managerial diagnostics
- Compare local explanations across high-risk employee profiles

## 2.2 Analyses

| Analysis | Output | Decision-support use |
|---|---|---|
| **Global SHAP summary (beeswarm)** | Figure 3 | Prioritize system-level design levers |
| **Class-specific SHAP** | Supplementary figures | Separate drivers for less/same/more productive classes |
| **Dependence plots** | Remote_Pct, Policy_Fit, Preference_Fit | Show nonlinear thresholds for intervention |
| **Interaction SHAP** | Remote_Pct x Coordination_Intensity_ONET | Identify when high remote intensity is risky |
| **Individual explanation examples** | 4--6 vignette cases | Illustrate diagnose-intervene workflow |

## 2.3 Implementation Notes

- Use `shap.TreeExplainer` for tree models (RF, GB, XGB)
- Report mean |SHAP| by construct group (aggregate employee + O*NET features)
- Avoid causal language: "associated with higher predicted probability of..."

## 2.4 Decision-Support Translation

For each top-5 global SHAP feature, document:

1. Construct meaning
2. Direction of association
3. Example intervention (link to decision-support framework)

---

# 3. Hybrid Work-System Profile Analysis (Prompt 13)

## 3.1 Purpose

Discover empirically whether distinct hybrid work-system **profiles** exist when combining employee-level and occupation-level variables. Do **not** assume profile count or labels a priori.

## 3.2 Candidate Indicators for Profiling

**Employee-level:** remote intensity, preference fit, policy fit, autonomy index, collaboration quality, well-being index

**Occupation-level:** remote suitability, coordination intensity, face-to-face need

## 3.3 Methods (run in parallel, select best fit)

| Method | Selection criteria |
|---|---|
| **Latent Profile Analysis (LPA)** | BIC, AIC, entropy, minimum profile size >= 5% |
| **Gaussian Mixture Models (GMM)** | Same criteria |
| **K-means (standardized features)** | Silhouette score; sensitivity only |

## 3.4 Post-Profile Analysis

1. Compare productivity class distribution across profiles (chi-square / multinomial test)
2. Name profiles **after estimation** based on centroid interpretation
3. Map profiles to decision-support interventions

## 3.5 Illustrative Profile Hypotheses (to be validated empirically)

| Possible profile | Expected pattern |
|---|---|
| High-autonomy / high-fit productive remote | High preference fit, high autonomy, high remote suitability |
| Coordination-constrained hybrid | High coordination intensity, low collaboration quality |
| Policy-misaligned remote | High remote intensity, low policy fit |
| Office-interaction dependent | High face-to-face need, lower remote productivity |
| Well-being-enhanced remote | High feel-better-remote, moderate remote intensity |

---

# 4. Temporal Design: 2020 vs 2021 (Prompt 14)

## 4.1 Framing

| Wave | Period | Work-system interpretation |
|---|---|---|
| **2020** | Aug--Sep 2020 | Emergency remote work; ad hoc coordination; lower policy formalization |
| **2021** | Mar--Apr 2021 | Stabilized hybrid work; explicit policies; hybrid routines emerging |

## 4.2 Analyses

1. **Descriptive shifts:** remote %, support, collaboration, productivity distribution
2. **Pooled model with wave interactions:** `Predictor x Wave`
3. **Separate models by wave:** compare coefficients / SHAP rankings
4. **Chow-type sensitivity:** split-sample stability discussion (not formal structural break test unless powered)

## 4.3 Expected Narrative

Organizational preparedness and policy fit should gain importance from 2020 to 2021 as hybrid work-system design replaced emergency remote work. Coordination and autonomy may remain important across both waves but change in magnitude.

---

# 5. Robustness-Check Plan (Prompt 15)

| # | Check | Purpose |
|---|---|---|
| 1 | Unweighted vs class-weighted models | Imbalance sensitivity |
| 2 | Balanced accuracy + macro F1 as primary ML metrics | Avoid majority-class optimism |
| 3 | Three-class vs binary vs continuous score outcome | Measurement sensitivity |
| 4 | 2020-only, 2021-only, pooled models | Temporal stability |
| 5 | With vs without O*NET variables | Incremental value of occupation enrichment |
| 6 | Broad vs narrow occupation crosswalk | Mapping sensitivity |
| 7 | Exclude low-confidence occupation mappings | Crosswalk error sensitivity |
| 8 | ML vs multinomial logit coefficient signs | Method triangulation |
| 9 | Exclude well-being items from predictors | Proximity/target-concern sensitivity |
| 10 | Alternative preference-fit definitions | Construct operationalization |

---

# 6. Analysis Pipeline (Script Order)

```
01_harmonize_nsw_waves.py
02_build_constructs.py
03_download_onet.py
04_build_onet_indicators.py
05_merge_nsw_onet.py
06_descriptives_by_wave.py
07_multinomial_models.py
08_interpretable_ml_train.py
09_shap_analysis.py
10_profile_analysis.py
11_temporal_comparison.py
12_robustness_checks.py
13_export_tables_figures.py
```
