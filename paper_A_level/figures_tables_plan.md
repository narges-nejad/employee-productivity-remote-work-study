<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Figures and Tables Plan — A-Level Paper</div>

# Figure 1: Conceptual Model of Hybrid Work-System Design

**Purpose:** Present the paper's theoretical core for A-level reviewers.

**Content:**

- Boxes: Task structure, Technology, Work location/hybrid intensity, Coordination, Organizational support, Autonomy, Well-being
- Occupation-level moderators from O*NET (remote suitability, coordination intensity, face-to-face need)
- Outcome: Self-reported productivity
- Arrows showing alignment/fit relationships and moderation paths

**Source:** `theoretical_framework.md` mermaid diagram (export to PDF/PNG for submission)

---

# Figure 2: Public-Data Architecture and Merge Process

**Purpose:** Show multi-source public-data design transparency.

**Content:**

```
[NSW 2020 CSV] ----\
                     +--> [Harmonized employee panel] --+
[NSW 2021 CSV] ----/                                    |
                                                          v
[O*NET public DB] --> [Occ-level indicators] ----> [Merged analysis dataset]
                                                          |
[ATUS (optional)] --> [External validation note]          v
                                                   [Models / SHAP / Profiles]
```

Include sample sizes, merge key (`occ_major_8`), and confidence flags.

---

# Figure 3: SHAP Global Feature Importance

**Purpose:** Identify work-system drivers for decision support.

**Content:**

- Beeswarm or bar chart of mean |SHAP| values
- Features grouped by construct color (work structure, org support, autonomy, coordination, well-being, O*NET)
- Separate panel or faceting for class-specific SHAP (less / same / more productive)

**Narrative:** Explain top drivers in work-system terms, not ML terms.

---

# Figure 4: Hybrid-Work Productivity Profiles

**Purpose:** Show empirically derived work-system profiles.

**Content:**

- Profile selection plot (BIC/elbow) in appendix
- Main figure: profile centroids (heatmap or radar chart) across key indicators
- Bar chart of productivity class distribution by profile

**Note:** Profile names assigned **after** estimation based on centroid interpretation.

---

# Figure 5: Decision-Support Framework

**Purpose:** Managerial translation for operations/technology management audience.

**Content:**

- 5-stage cycle: Diagnose -> Identify constraints -> Match interventions -> Recommend design -> Monitor
- Example decision paths linked to SHAP/profile outputs
- See `decision_support_framework.md`

---

# Table 1: Construct Definitions and Data Sources

**Purpose:** Define all constructs for reviewers.

| Construct | Definition | Source | Variables |
|---|---|---|---|
| Work-structure design | ... | NSW | remote_pct, preference_fit, ... |
| Coordination intensity | ... | O*NET + NSW | collaboration_remote, coordination_intensity_onet |
| ... | ... | ... | ... |

---

# Table 2: Descriptive Statistics by Wave

**Purpose:** Document sample and 2020 vs 2021 differences.

**Content:**

- *N*, productivity class %, remote %, support/autonomy/collaboration means
- By wave (2020, 2021, pooled)
- Occupation group distribution

---

# Table 3: Model Performance and Robustness

**Purpose:** Report predictive models without making accuracy the headline contribution.

**Content:**

- Panel A: Multinomial logit fit (AIC/BIC, pseudo-R2)
- Panel B: ML performance (accuracy, balanced accuracy, macro F1, CV mean/SD)
- Panel C: Robustness summary (key checks pass/fail or direction stable)

---

# Table 4: Multinomial Logistic Regression Results

**Purpose:** Test hypotheses H1--H7.

**Content:**

- Coefficients/RRR for less productive and more productive vs same (reference)
- Main effects and key interactions (Remote_Pct x Coordination, Remote_Pct x Suitability)
- Wave interactions (selected)

---

# Table 5: Profile Comparison

**Purpose:** Compare hybrid work-system profiles.

**Content:**

- Profile size (%)
- Centroid means on key indicators
- Productivity outcome distribution by profile
- Post-hoc pairwise tests

---

# Table 6: Managerial Decision Rules

**Purpose:** Operationalize decision-support framework.

**Content:**

| IF condition | THEN design recommendation | Theoretical rationale |
|---|---|---|
| High coordination + low collaboration + high remote % | Structured hybrid + coordination redesign | H3, H6 |
| Low autonomy + high remote preference | Increase schedule discretion | H2 |
| Poor policy fit + high remote intensity | Revise remote-work policy | H4 |
| Low remote suitability + high remote intensity | Hybrid/onsite support or task redesign | H5 |
| High preference fit + high support + high suitability | Maintain flexible hybrid | STS alignment |

---

# Figure/Table Numbering Rule

All figures and tables must be referenced in text before they appear. Main text: Figures 1--5, Tables 1--6. Supplementary material for crosswalk details and extended robustness.
