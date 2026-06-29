<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">A-Level Paper Coding Tasks</div>

# Coding Task List (Prompt 24)

## Phase 0: Environment Setup

- [ ] **T0.1** Create `code/paper_A/requirements.txt` (pandas, numpy, scikit-learn, xgboost, shap, factor_analyzer or sklearn.mixture, statsmodels, matplotlib, pyreadstat optional)
- [ ] **T0.2** Set global `RANDOM_STATE = 42` in `code/paper_A/config.py`
- [ ] **T0.3** Create `code/paper_A/paths.py` with data in/out paths

## Phase 1: Data Ingestion

- [ ] **T1.1** Copy NSW CSVs to `data_raw/nsw_2020/` and `data_raw/nsw_2021/` (latin-1 encoding)
- [ ] **T1.2** `01_load_nsw_2020.py` — load, inspect schema, save raw snapshot
- [ ] **T1.3** `02_load_nsw_2021.py` — load, inspect schema, save raw snapshot

## Phase 2: Harmonization

- [ ] **T2.1** `03_harmonize_waves.py` — map column names to unified schema
- [ ] **T2.2** Derive `occ_major_8` from 2020 labels and 2021 prefixes
- [ ] **T2.3** Parse productivity text to `productivity_score` and `productivity_class`
- [ ] **T2.4** Build `preference_fit = |remote_pct - preferred_remote_pct|`
- [ ] **T2.5** Save `data_processed/paper_A/nsw_harmonized.parquet`

## Phase 3: Construct Building

- [ ] **T3.1** `04_build_constructs.py` — organizational support index, autonomy index, well-being index
- [ ] **T3.2** Document construct formulas in data dictionary
- [ ] **T3.3** Handle 2021-only variables (policy fit, autonomy) as NA in 2020 with flags

## Phase 4: O*NET Enrichment

- [ ] **T4.1** `05_download_onet.py` — download Work Context, Work Activities, Tasks (public files)
- [ ] **T4.2** `06_build_onet_indicators.py` — compute six occupation indicators
- [ ] **T4.3** `07_create_crosswalk.py` — build `crosswalks/nsw_occ_to_onet_soc.csv`
- [ ] **T4.4** Manual review of low-confidence mappings (researcher task)

## Phase 5: Merge

- [ ] **T5.1** `08_merge_nsw_onet.py` — left join on crosswalk key
- [ ] **T5.2** Validate merge rates and face-validity checks
- [ ] **T5.3** Save `data_processed/paper_A/analysis_dataset.parquet`

## Phase 6: Descriptive Analysis

- [ ] **T6.1** `09_descriptives.py` — Table 2 by wave
- [ ] **T6.2** Productivity distribution plots by occupation group
- [ ] **T6.3** 2020 vs 2021 comparison tests (t-test / chi-square as appropriate)

## Phase 7: Baseline Models

- [ ] **T7.1** `10_multinomial_logit.py` — Models A, B, C (statsmodels)
- [ ] **T7.2** Export Table 4 coefficients
- [ ] **T7.3** Wave interaction models

## Phase 8: Interpretable ML

- [ ] **T8.1** `11_train_ml_models.py` — GB, RF, optional XGB in pipelines
- [ ] **T8.2** 5-fold stratified CV; hold-out evaluation
- [ ] **T8.3** Export Table 3 metrics (balanced accuracy, macro F1)
- [ ] **T8.4** Save trained models to `data_processed/paper_A/models/`

## Phase 9: SHAP

- [ ] **T9.1** `12_shap_analysis.py` — global summary, class-specific, dependence plots
- [ ] **T9.2** Interaction SHAP: Remote_Pct x Coordination_Intensity
- [ ] **T9.3** Export Figure 3 and vignette cases (Appendix C)
- [ ] **T9.4** Map SHAP features to decision rules (Table 6 input)

## Phase 10: Profile Analysis

- [ ] **T10.1** `13_profile_analysis.py` — LPA/GMM with 2--6 profile solutions
- [ ] **T10.2** Select profile count via BIC/AIC/entropy
- [ ] **T10.3** Compare productivity outcomes across profiles (Table 5, Figure 4)
- [ ] **T10.4** Label profiles post hoc based on centroids

## Phase 11: Temporal Analysis

- [ ] **T11.1** `14_temporal_comparison.py` — wave interactions and split models
- [ ] **T11.2** Compare SHAP rank stability 2020 vs 2021

## Phase 12: Robustness

- [ ] **T12.1** `15_robustness_checks.py` — all checks in empirical plan Section 5
- [ ] **T12.2** Export robustness summary table

## Phase 13: Outputs

- [ ] **T13.1** `16_export_figures.py` — Figures 1--5 to `figures/paper_A/`
- [ ] **T13.2** `17_export_tables.py` — Tables 1--6 to `tables/paper_A/`
- [ ] **T13.3** Update `crosswalks/data_dictionary_template.md` with final entries
- [ ] **T13.4** Write `paper_A_level/REPRODUCTION.md` with one-command pipeline

## Naming Conventions

| Pattern | Example |
|---|---|
| Scripts numbered by pipeline order | `08_merge_nsw_onet.py` |
| Outputs prefixed by paper | `figures/paper_A/fig03_shap_summary.png` |
| Tables as CSV + LaTeX | `tables/paper_A/table04_multinomial.csv` |
| Config constants | `config.RANDOM_STATE`, `config.WAVES` |
