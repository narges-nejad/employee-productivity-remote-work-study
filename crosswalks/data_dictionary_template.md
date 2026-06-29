<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Data Dictionary Template — A-Level Paper</div>

Use this template for all variables in the A-level analysis. Maintain as CSV (`crosswalks/data_dictionary.csv`) once coding begins.

# Column Definitions

| Column | Description |
|---|---|
| `variable_name` | Final analysis variable name (snake_case) |
| `original_source` | NSW 2020, NSW 2021, O*NET, Constructed |
| `original_question_item` | Survey question text or O*NET element name |
| `cleaned_variable_name` | Same as variable_name unless noted |
| `construct` | Theoretical construct group |
| `coding` | Recoding rules |
| `scale` | Numeric range or category labels |
| `missing_handling` | NA rule, imputation, or wave-specific missing |
| `theoretical_role` | Predictor / outcome / moderator / control / profile input |
| `analysis_use` | Descriptive / regression / ML / SHAP / profile / robustness |

---

# Section A: NSW Survey Variables (Harmonized)

| variable_name | original_source | original_question_item | construct | coding | scale | missing_handling | theoretical_role | analysis_use |
|---|---|---|---|---|---|---|---|---|
| survey_wave | Constructed | Wave indicator | Design | 2020 or 2021 | Nominal | None | Control | All |
| productivity_raw | NSW 2020/2021 | Compare remote vs onsite hourly productivity | Outcome | Text as collected | Text | Exclude if unparseable | Outcome | DV construction |
| productivity_score | Constructed | Parsed from productivity_raw | Outcome | Negative/zero/positive | Continuous | From parser | Outcome | Robustness |
| productivity_class | Constructed | Three-class from score | Outcome | 0=same, 1=less, 2=more | Nominal 0-2 | Listwise in modeling | Outcome | All models |
| productivity_binary | Constructed | 1 if class=2 | Outcome | 1/0 | Binary | From class | Outcome | Robustness |
| occ_major_8 | Constructed | Occupation major group | Job context | Map 2020/2021 labels | 8 categories | Flag if unknown | Control / merge key | All |
| occ_detail_2021 | NSW 2021 | Current occupation (detailed) | Job context | As labeled | 42 categories | NA in 2020 | Control | Sensitivity |
| remote_pct_last_year | NSW harmonized | Remote work time prior period | Work structure | Extract % from text | 0-100 | Median impute in pipeline | Predictor | All |
| remote_pct_recent | NSW harmonized | Recent remote work time | Work structure | Extract % from text | 0-100 | Median impute | Predictor | All |
| preferred_remote_pct | NSW harmonized | Preferred remote time | Work structure | Extract % | 0-100 | Median impute | Predictor | All |
| preference_fit | Constructed | abs(remote - preferred) | Work structure | Lower=better fit | Continuous | From components | Predictor | H1 |
| policy_fit | NSW 2021 | Policy suits me | Org support | Likert to 1-5 | 1-5 | NA in 2020 | Predictor | H4 |
| org_preparedness | NSW harmonized | Org prepared for remote | Org support | Likert to 1-5 | 1-5 | Median impute | Predictor | H4 |
| org_encouraged | NSW harmonized | Org encouraged remote | Org support | Likert to 1-5 | 1-5 | Median impute | Predictor | H4 |
| autonomy_amount | NSW 2021 | Choose how much work remotely | Autonomy | Likert to 1-5 | 1-5 | NA in 2020 | Predictor | H2 |
| autonomy_days | NSW 2021 | Choose which days remote | Autonomy | Likert to 1-5 | 1-5 | NA in 2020 | Predictor | H2 |
| collaboration_remote | NSW harmonized | Easy to collaborate remotely | Coordination | Likert to 1-5 | 1-5 | Median impute | Predictor | H3 |
| feel_better_remote | NSW 2021 | Feel better on remote days | Well-being | Likert to 1-5 | 1-5 | NA in 2020 | Predictor / mediator | H7 |
| feel_better_inperson | NSW 2021 | Feel better in person | Well-being | Likert to 1-5 | 1-5 | NA in 2020 | Predictor / mediator | H7 |
| breaks_remote | NSW 2021 | Take more breaks remote | Well-being | Likert to 1-5 | 1-5 | NA in 2020 | Predictor | H7 |
| hours_working_remote | NSW harmonized | Hours working on remote days | Time use | Numeric | Hours | Median impute | Predictor | Descriptive/ML |
| hours_working_onsite | NSW harmonized | Hours working on onsite days | Time use | Numeric | Hours | Median impute | Predictor | Descriptive/ML |
| industry | NSW harmonized | Industry category | Job context | As labeled / grouped | Categorical | Mode impute if needed | Control | Regression/ML |
| metro_regional | NSW harmonized | Metro or regional | Context | Binary/nominal | Nominal | None | Control | Regression |
| is_manager | NSW harmonized | Manages people | Context | Yes/No to 0/1 | Binary | None | Control | Regression |

---

# Section B: O*NET Occupation Variables

| variable_name | original_source | original_question_item | construct | coding | scale | missing_handling | theoretical_role | analysis_use |
|---|---|---|---|---|---|---|---|---|
| remote_suitability_onet | O*NET | Composite of work context items | Task suitability | Standardized mean | Z-score | Occ-level complete case | Moderator | H5 |
| coordination_intensity_onet | O*NET | Coordination/contact items | Coordination intensity | Standardized mean | Z-score | Occ-level | Moderator | H3, H6 |
| task_interdependence_onet | O*NET | Interdependent work items | Coordination intensity | Standardized mean | Z-score | Occ-level | Predictor | Regression/ML |
| face_to_face_need_onet | O*NET | Face-to-face discussion frequency | Task suitability | Standardized mean | Z-score | Occ-level | Moderator | H5 |
| digital_intensity_onet | O*NET | Computer/email/software items | Technology intensity | Standardized mean | Z-score | Occ-level | Predictor | Descriptive/ML |
| occupational_autonomy_onet | O*NET | Freedom to decide items | Autonomy | Standardized mean | Z-score | Occ-level | Predictor | H2 |

---

# Section C: Constructed Indices

| variable_name | components | construct | coding | analysis_use |
|---|---|---|---|---|
| org_support_index | policy_fit, org_preparedness, org_encouraged | Organizational support | Mean of standardized available items | Regression/ML |
| autonomy_index | autonomy_amount, autonomy_days | Autonomy | Mean of standardized items (2021) | Regression/ML |
| wellbeing_index | feel_better_remote, feel_better_inperson, breaks_remote | Well-being | Mean of standardized items | H7 / profiles |
| coordination_burden | collaboration_remote (reverse), coordination_intensity_onet | Coordination | Standardized composite | Profiles / SHAP |

---

# Section D: Outcome Variables (Summary)

| variable_name | definition | primary use |
|---|---|---|
| productivity_class | 3-class self-reported productivity | Primary DV |
| productivity_binary | More vs not more productive | Robustness |
| productivity_score | Continuous parsed score | Robustness |

---

# Maintenance Rules

1. Add a row before using any variable in analysis.
2. Update `coding` when harmonization rules change.
3. Flag wave-specific missing explicitly (especially 2021-only items in 2020).
4. Version the dictionary with analysis dataset freeze date.
