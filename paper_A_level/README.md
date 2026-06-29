<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Paper A — Hybrid Work-System Design (A-Level)</div>

# 1. Purpose

Planning, theory, data architecture, methods, and manuscript drafts for the **A-level** paper:

**Designing Productive Hybrid Work Systems: An Interpretable Decision-Support Framework for Work Structure, Coordination, and Productivity**

This paper is **distinct** from the C-level applied ML paper in `../paper_C_level/`.

# 2. Document Map

| File | Description |
|---|---|
| [`concept_and_differentiation.md`](concept_and_differentiation.md) | Concept, differentiation, non-duplication |
| [`theoretical_framework.md`](theoretical_framework.md) | STS, Work Design, JD-R theory |
| [`data_architecture_and_merge_plan.md`](data_architecture_and_merge_plan.md) | Multi-source data design |
| [`empirical_and_analysis_plan.md`](empirical_and_analysis_plan.md) | Hypotheses and analysis plan |
| [`decision_support_framework.md`](decision_support_framework.md) | Managerial design rules |
| [`manuscript_drafts.md`](manuscript_drafts.md) | Section drafts |
| [`figures_tables_plan.md`](figures_tables_plan.md) | Figure/table plan |
| [`CODING_TASKS.md`](CODING_TASKS.md) | Full coding checklist |
| `manuscript/paper_A_level.tex` | LaTeX draft (partial Results) |
| `submission/cover_letter_A_level.txt` | Cover letter template |

# 3. Analysis Pipeline (Implemented)

| Script | Output |
|---|---|
| `../code/paper_A/03_harmonize_waves.py` | `../data_processed/paper_A/nsw_harmonized_pooled.csv` (N=3,019) |
| `../code/paper_A/09_descriptives.py` | `../tables/paper_A/table2_descriptives_by_wave.csv` |
| `../code/paper_A/10_multinomial_logit.py` | `../tables/paper_A/table4_multinomial_logit.csv` |
| `../code/paper_A/11_train_ml_models.py` | `../tables/paper_A/table3_ml_metrics.json` |

# 4. Remaining Coding (See CODING_TASKS.md)

- O*NET download and indicator construction
- Complete occupation crosswalk (42 detailed 2021 labels)
- SHAP analysis (`12_shap_analysis.py`)
- Latent profile analysis (`13_profile_analysis.py`)
- Populate remaining Results in LaTeX

# 5. Authors

**Lead author:** Narges Nejad — Nima Molavi — Ruth Menjivar

# 6. Public Data Sources

| Source | Role |
|---|---|
| NSW Remote Working Survey 2020 | Emergency/stabilizing remote-work wave |
| NSW Remote Working Survey 2021 | Hybrid-work policy wave |
| O*NET (public) | Occupation-level work-design indicators |

See [`../docs/A_level_non_duplication_statement.md`](../docs/A_level_non_duplication_statement.md).
