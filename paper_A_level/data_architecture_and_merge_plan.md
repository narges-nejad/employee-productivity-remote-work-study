<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Public Data Strategy, Architecture, and Merge Plan</div>

# 1. Public-Data Strategy (Prompt 6)

## 1.1 Data Sources and Roles

| Dataset | Access | Role in theory and empirics |
|---|---|---|
| **NSW Remote Working Survey 2020** | Data.NSW (public CSV) | Emergency remote-work period; baseline work-system conditions; temporal comparison wave 1 |
| **NSW Remote Working Survey 2021** | Data.NSW (public CSV) | Stabilized hybrid-work period; richer policy/autonomy/hybrid items; temporal comparison wave 2 |
| **O*NET Database** | onetcenter.org (public) | Occupation-level task/work-context indicators for work-design and coordination constructs |
| **ATUS (optional)** | BLS public microdata | External descriptive validation of remote-work/time-use patterns (not merged at individual level) |

## 1.2 Why Each Dataset Matters

**NSW 2020 + 2021** provide employee-level perceptions of productivity, work arrangements, organizational support, autonomy, collaboration, and well-being across two policy eras.

**O*NET** supplies occupation-level indicators not fully captured in employee surveys---task interdependence, face-to-face frequency, digital work context, structured vs. unstructured work, and autonomy in occupational norms.

**ATUS (optional)** supports construct validity by showing whether remote-work/time-use patterns in broader populations are directionally consistent with NSW findings (external validation, not causal identification).

---

# 2. Data Architecture (Prompt 7)

## 2.1 NSW 2020 Survey Variables (Key Fields)

| Construct | Original concept | Harmonized variable |
|---|---|---|
| Wave | 2020 emergency remote | `survey_wave = 2020` |
| Occupation (broad) | 8 major groups | `occ_major_8` |
| Occupation (detailed) | Detailed occupation text | `occ_detail_2020` |
| Industry | Industry + detailed industry | `industry`, `industry_detail` |
| Remote intensity (prior year) | Time remote last year | `remote_pct_last_year` |
| Remote intensity (recent) | Time remote last 3 months | `remote_pct_recent` |
| Preferred remote | Preferred remote time | `preferred_remote_pct` |
| Org encouragement | Encouraged remote (last year / 3 months) | `org_encouraged` |
| Org preparedness | Prepared for remote | `org_preparedness` |
| Collaboration | Could collaborate remotely | `collaboration_remote` |
| Productivity | Self-reported remote vs onsite | `productivity_raw` -> `productivity_class` |
| Time use | Hours working remote/onsite | `hours_remote`, `hours_onsite` |
| Well-being proxies | Best/worst aspect of remote | `wellbeing_best`, `wellbeing_worst` (derived) |
| Metro/regional | Location | `metro_regional` |
| Management | Manages people | `is_manager` |

**2020 note:** 8 broad occupation categories only; no direct policy-fit/autonomy Likert battery (2021-only items must be coded as missing or proxied).

## 2.2 NSW 2021 Survey Variables (Key Fields)

| Construct | Harmonized variable |
|---|---|
| Wave | `survey_wave = 2021` |
| Occupation (detailed) | `occ_detail_2021` (42 categories) |
| Occupation (broad) | `occ_major_8` (derived from prefix) |
| Remote intensity | `remote_pct_last_year`, `remote_pct_this_year` |
| Preferred remote | `preferred_remote_pct_last_year`, `preferred_remote_this_year` |
| Hybrid pattern | `hybrid_frequency`, `hybrid_preferred` |
| Policy fit | `policy_fit` |
| Autonomy amount/days | `autonomy_amount`, `autonomy_days` |
| Manager discretion | `manager_discretion` |
| Org support | `org_encouraged`, `org_preparedness` |
| Collaboration | `collaboration_remote` |
| Well-being | `feel_better_remote`, `feel_better_inperson`, `breaks_remote` |
| Productivity | `productivity_class` |
| Time use | `hours_remote`, `hours_onsite` |
| Barriers | `barrier_*` (collaboration, connectivity, etc.) |

## 2.3 Outcome Variable

| Field | Definition |
|---|---|
| `productivity_raw` | Parsed text response comparing remote vs onsite hourly productivity |
| `productivity_score` | Numeric: negative / zero / positive |
| `productivity_class` | 0 = same; 1 = less productive; 2 = more productive |
| `productivity_binary` | 1 = more productive; 0 = not more productive (robustness) |

## 2.4 Employee-Level Predictors (Harmonized Panel)

| Group | Variables |
|---|---|
| Work structure | `remote_pct_*`, `preferred_remote_*`, `preference_fit`, `hybrid_*`, `policy_required_onsite_pct` |
| Organizational support | `policy_fit`, `org_preparedness`, `org_encouraged` |
| Autonomy | `autonomy_amount`, `autonomy_days`, `manager_discretion` |
| Coordination | `collaboration_remote`, barrier/collaboration items |
| Well-being | `feel_better_remote`, `feel_better_inperson`, `breaks_remote`, wellbeing aspect items |
| Time use | `hours_remote`, `hours_onsite` |
| Context | `industry`, `occ_major_8`, `metro_regional`, `org_size`, `tenure`, `is_manager` |

## 2.5 O*NET Occupation-Level Predictors

Construct from O*NET Work Context, Work Activities, and Task ratings aggregated to **\ major group or detailed SOC:

| Indicator | O*NET source examples | Interpretation |
|---|---|---|
| `remote_suitability_onet` | Low physical proximity; high email/telephone; structured digital work | Higher = more remote-feasible occupation |
| `coordination_intensity_onet` | Coordination importance; work group/team importance; contact with others | Higher = stronger coordination demands |
| `task_interdependence_onet` | Interdependent work; conflict resolution; coordinating others | Higher = more interdependent tasks |
| `face_to_face_need_onet` | Face-to-face discussions frequency; in-person interaction importance | Higher = less compatible with full remote |
| `digital_intensity_onet` | Computer use; electronic mail; software importance | Higher = digital task environment |
| `occupational_autonomy_onet` | Freedom to decide; structured vs unstructured work | Higher = occupational discretion norm |

**Construction rule:** Standardize O*NET item ratings within database, average by construct, aggregate to match crosswalk level (major group first).

## 2.6 Optional ATUS Validation (Not Individual Merge)

Use ATUS public tables to report:

- Share of employed persons working at home by occupation major group (where available)
- Time spent working by location category
- Directional comparison with NSW remote-intensity distributions

## 2.7 Merge Strategy

```
NSW 2020 ----\
               +--> Harmonized employee panel --> occ_major_8 --> O*NET indicators
NSW 2021 ----/                                      |
                                                      v
                                            Analysis-ready dataset
                                            (employee + occupation features)
```

**Merge key:** `occ_major_8` (primary) and optionally `occ_detail_family` (secondary sensitivity)

**Merge type:** Many employee records to one occupation-level O*NET profile (left join)

## 2.8 Crosswalk Limitations

| Limitation | Implication |
|---|---|
| NSW uses Australian occupation taxonomy; O*NET uses U.S. SOC | Requires conceptual mapping, not direct code match |
| 2020 has only 8 broad groups | O*NET enrichment coarse but defensible |
| 2021 has 42 detailed labels | Map to broad group first; detailed mapping secondary |
| Occupation self-report may not match O*NET ideal type | Measurement error; report sensitivity checks |
| O*NET is U.S.-based | External validity caution for NSW sample |
| Cross-sectional merge | No employer-level linkage |

---

# 3. Public-Data Merge Plan (Prompt 8)

## Step 1: Inspect Occupation Labels

**Observed in project data:**

- **2020:** 8 broad groups (e.g., Professionals, Managers, Clerical and administrative)
- **2021:** 42 detailed labels prefixed by major group (e.g., "Professionals - ICT Professionals")

## Step 2: Harmonize to `occ_major_8`

| occ_major_8 | 2020 label | 2021 prefix |
|---|---|---|
| Managers | Managers | Managers - * |
| Professionals | Professionals | Professionals - * |
| Technicians and trades | Technicians and trades | Technicians and trades workers - * |
| Community and personal service | Community and personal service | Community and personal service workers - * |
| Clerical and administrative | Clerical and administrative | Clerical and administrative workers - * |
| Sales | Sales | Sales workers - * |
| Machinery operators and drivers | Machinery operators and drivers | Machinery operators and drivers - * |
| Labourers | Labourers | Labourers - * |

Script: `code/paper_A/01_harmonize_nsw_waves.py`

## Step 3: Map `occ_major_8` to O*NET SOC Major Groups

| occ_major_8 | Primary O*NET SOC major group proxy |
|---|---|
| Managers | 11-0000 Management Occupations |
| Professionals | 13/15/17/19/21/23/25/27/29 (split by 2021 detail in sensitivity) |
| Technicians and trades | 17/49/51 (by detail) |
| Community and personal service | 21/31/33/35/37/39 |
| Clerical and administrative | 43-0000 Office and Administrative Support |
| Sales | 41-0000 Sales and Related |
| Machinery operators and drivers | 53-0000 Transportation and Material Moving |
| Labourers | 45/47/53 subsets |

Document every mapping in `crosswalks/nsw_occ_to_onet_soc.csv` with columns:

- `nsw_occ_label`
- `occ_major_8`
- `onet_soc_code`
- `mapping_level` (broad / narrow)
- `confidence` (high / medium / low)
- `notes`

## Step 4: Handle Ambiguous Mappings

Examples requiring manual review:

- "Professionals - ICT Professionals" -> SOC 15-1200 Computer Occupations (high confidence)
- "Professionals - Health Professionals" -> SOC 29-0000 Healthcare Practitioners (high)
- "Managers - Farmers and Farm Managers" -> SOC 11-9013 (medium; unique context)
- Cross-family roles (e.g., engineering technicians) -> document dual candidates

## Step 5: Build O*NET Construct Tables

Script: `code/paper_A/04_build_onet_indicators.py`

Output: `data_processed/paper_A/onet_occ_indicators.parquet`

## Step 6: Merge and Validate

Script: `code/paper_A/05_merge_nsw_onet.py`

Validation checks:

- Merge rate by wave (expect ~100% at broad level)
- Compare mean `remote_suitability_onet` across `occ_major_8`
- Face validity: ICT professionals should score higher on digital intensity and remote suitability than road drivers

## Step 7: Sensitivity Analyses

1. **Broad mapping only** (8 groups -> single SOC major proxy each)
2. **Narrow mapping** (2021 detail -> specific SOC group)
3. **Exclude low-confidence mappings** (confidence = low)
4. **Models without O*NET** (employee-level only)

## Step 8: Report Limitations Transparently

State clearly: enrichment is **occupation-level conceptual alignment**, not precise individual job matching.
