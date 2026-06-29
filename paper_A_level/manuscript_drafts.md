<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">A-Level Manuscript Drafts</div>

# 1. Introduction (Prompt 16)

Return-to-office mandates and hybrid-work experiments have become a defining challenge for operations and technology leaders. Yet the managerial problem is no longer whether employees can work remotely at all. The problem is how to **design productive hybrid work systems** that align task requirements, coordination routines, technology infrastructure, autonomy, and employee experience.

Existing debates often frame remote work as a binary question: is it productive or not? Empirical studies report mixed average effects, fueling policy swings between full remote flexibility and strict onsite requirements. This average-effects framing is insufficient for operations management because it treats work location as the primary lever while ignoring **work-system design**---how tasks, coordination, technology, policy, and human factors are configured together.

We argue that hybrid-work productivity is best understood as a **socio-technical alignment problem**. When remote or hybrid intensity fits occupational task characteristics, coordination needs, organizational support, and employee autonomy, self-reported productivity is more likely to be favorable. When these elements are misaligned---for example, high remote intensity in coordination-intensive roles with weak collaboration support---productivity perceptions suffer.

Despite this logic, prior research provides limited **interpretable decision support** for designing hybrid work systems. Employee surveys document attitudes and barriers, and recent analytics studies compare predictive models, but few studies integrate employee-level work-system perceptions with occupation-level task data to diagnose misalignment and recommend design interventions.

This study addresses that gap using **public data only**. Employee-level data come from the NSW Remote Working Survey (2020 and 2021), spanning emergency remote work and stabilized hybrid arrangements. Occupation-level indicators are constructed from O*NET work-context and task data. The outcome is **self-reported productivity** when working remotely relative to onsite work---a perceptual measure useful for work-system diagnosis but not equivalent to objective organizational performance.

Theoretically, we draw on Socio-Technical Systems theory, Work Design theory, and Job Demands--Resources theory to conceptualize hybrid work as an operational work-system design challenge. Empirically, we combine theory-driven regression, interpretable machine learning, SHAP analysis, and latent profile analysis to identify hybrid work-system profiles and translate findings into a decision-support framework for managers and operations leaders.

---

# 2. Contribution Section (Prompt 17)

This paper makes three contributions to operations management, technology management, and decision sciences.

**Theoretical contribution.** We reconceptualize hybrid work not as a location decision but as a **socio-technical work-system design problem**. By integrating Work Design and JD-R perspectives with STS, we explain why perceived productivity depends on alignment among task structure, coordination intensity, organizational support, autonomy, occupational suitability, and well-being---rather than on remote intensity alone.

**Methodological contribution.** We develop a **public multi-source empirical architecture** that enriches employee survey data with occupation-level O*NET work-design indicators and uses interpretable machine learning (SHAP) and profile analysis to connect prediction with explanation. The 2020--2021 wave comparison further treats temporal evolution of hybrid work-system design as an empirical feature rather than a nuisance.

**Managerial contribution.** We provide an **interpretable decision-support framework** that helps operations and HR leaders diagnose work-system misalignment, identify constraint types, and match hybrid design interventions (policy, coordination routines, autonomy, intensity targets) to occupational and employee profiles. The output is actionable design guidance, not a leaderboard of algorithms.

---

# 3. Methods Section Draft (Prompt 18)

## 3.1 Data Sources

Data were obtained exclusively from public sources. The core employee-level dataset combines the NSW Remote Working Survey 2020 wave (*N* approx. 1,507) and 2021 wave (*N* approx. 1,512), released by the NSW Government via Data.NSW. Occupation-level enrichment uses the public O*NET database (version to be cited at download). Optional descriptive validation uses American Time Use Survey (ATUS) public tables on work location and time use.

## 3.2 Sample Construction

Both waves were harmonized into a pooled analytic dataset with a wave indicator. Respondents with missing or unparseable productivity responses were excluded. Occupation labels were mapped to eight major groups for cross-wave compatibility; 2021 detailed occupation labels were retained for sensitivity analyses. After cleaning, the pooled sample size will be reported with wave-specific attrition documentation.

## 3.3 Outcome Variable

The dependent variable is **self-reported productivity** comparing hourly output and quality when working remotely versus at the employer's workplace. Text responses were parsed into a numeric score and categorized as less productive (class 1), same productivity (class 0), or more productive (class 2). Robustness analyses include a binary indicator (more productive vs. not) and the continuous parsed score where appropriate.

## 3.4 Employee-Level Predictors

Predictors represent work-system constructs: work-structure design (remote intensity, preferred intensity, preference fit, hybrid frequency), organizational support (policy fit, preparedness, encouragement), autonomy (amount and scheduling discretion), coordination (collaboration quality), well-being (remote/in-person affect and breaks), and time use (hours working remotely/onsite). Construct indices were formed from standardized items where theoretically justified.

## 3.5 O*NET Occupation-Level Enrichment

O*NET work context and task ratings were used to construct occupation-level indicators: remote-work suitability, coordination intensity, task interdependence, face-to-face interaction need, digital-task intensity, and occupational autonomy. Items were standardized and aggregated to the occupation crosswalk level. Indicators were merged to employee records by harmonized occupation group (primary) and detailed mapping (sensitivity).

## 3.6 Occupation Crosswalk

Because NSW occupation categories do not directly match O*NET SOC codes, a transparent crosswalk was developed (documented in `crosswalks/nsw_occ_to_onet_soc.csv`). Mappings include confidence ratings (high/medium/low). Sensitivity analyses compare broad vs. narrow mappings and exclude ambiguous cases.

## 3.7 Empirical Models

**Theory-driven models.** Multinomial logistic regression models test hypothesized associations between work-system constructs and productivity class. Interaction terms test occupational moderation (remote suitability and coordination intensity x remote-work intensity). Wave interactions test temporal differences between 2020 and 2021.

**Interpretable ML models.** Gradient Boosting and Random Forest classifiers were estimated using pipeline-based preprocessing with stratified cross-validation. Models were evaluated with balanced accuracy and macro F1 due to class imbalance.

**SHAP analysis.** TreeSHAP values were computed to identify global and local drivers of predicted productivity class probabilities and to support decision-support interpretation.

**Profile analysis.** Latent profile analysis (and GMM sensitivity) identified hybrid work-system profiles using employee and occupation-level indicators. Profile solutions were selected using information criteria and minimum profile size thresholds.

## 3.8 Validation and Robustness

Robustness checks include alternative outcomes, class weighting, wave-specific models, with/without O*NET enrichment, crosswalk sensitivity, and comparison with baseline logistic models.

## 3.9 Ethics and Predictive Analytics Use

All data are anonymized public survey data. Predictive models are used for **interpretable decision support**, not individual performance surveillance. Findings are associational and based on self-reported productivity; causal inference is not claimed.

---

# 4. Results Section Structure (Prompt 19)

| Section | Content | Table/Figure | Narrative focus |
|---|---|---|---|
| **4.1 Descriptive statistics** | Sample profile, construct means, productivity distribution | Table 2 | Establish heterogeneity and imbalance |
| **4.2 2020 vs 2021 comparison** | Shift in remote intensity, support, collaboration, productivity | Figure/table in supp | Emergency vs stabilized hybrid |
| **4.3 Baseline regression** | Multinomial logit for H1--H7 | Table 4 | Theory tests; sign and significance |
| **4.4 ML performance** | CV and hold-out metrics | Table 3 | Moderate prediction; imbalance context |
| **4.5 SHAP global importance** | Top drivers by construct group | Figure 3 | Work-system levers, not accuracy bragging |
| **4.6 Occupational moderation** | Interaction results + SHAP dependence | Table/fig supp | Task-contingent hybrid design |
| **4.7 Hybrid work-system profiles** | LPA/GMM solution | Figure 4, Table 5 | Empirically derived profiles |
| **4.8 Decision-support framework application** | Rule examples from SHAP + profiles | Figure 5, Table 6 | Managerial translation |
| **4.9 Robustness checks** | Summary of sensitivity results | Table 3 panel B / supp | Stability of conclusions |

---

# 5. Discussion Draft (Prompt 20)

## 5.1 Hybrid Work as Operating System Design

The findings support treating hybrid work as an **operating system** with interdependent components---tasks, technology, coordination routines, policy architecture, and human experience---rather than as a single lever (days in office). Self-reported productivity appears most favorable when these components are aligned, particularly when remote intensity matches occupational task requirements and is supported by collaboration quality, policy fit, and autonomy.

## 5.2 Coordination and Autonomy

Coordination intensity emerges as a central contingency. Occupations and employees facing high interdependence and weak collaboration support appear more likely to report lower perceived productivity under high remote intensity. Autonomy functions as a design resource: employees with greater discretion over hybrid scheduling may better adapt work systems to task and household constraints. Operations leaders should therefore design **coordination cadence** and **autonomy boundaries** jointly, not independently.

## 5.3 Organizational Preparedness and Temporal Evolution

Comparison of 2020 and 2021 suggests that organizational preparedness and policy fit become more salient as organizations transition from emergency remote work to deliberate hybrid design. This supports the view that hybrid work-system effectiveness **evolves over time** and requires iterative policy and infrastructure investment.

## 5.4 Decision Support over Prediction

Interpretable analytics are most valuable when they identify **misalignment types**---policy friction, coordination breakdown, occupational misfit---rather than when they maximize classification accuracy. The decision-support framework converts empirical patterns into design choices operations leaders can evaluate in context.

## 5.5 Implications by Audience

| Audience | Implication |
|---|---|
| **Operations managers** | Design hybrid routines by task coordination needs, not uniform RTO rules |
| **Technology leaders** | Invest in collaboration infrastructure where coordination intensity is high |
| **HR / people leaders** | Use survey diagnostics for system design, not surveillance |
| **Policy makers (internal)** | Monitor preference fit and policy fit over time |

## 5.6 Limitations

Self-reported productivity, cross-sectional public data, NSW context, and U.S.-based O*NET enrichment limit causal and geographic generalization. Findings should inform **work-system design hypotheses** to be tested in organizational field settings.

---

# 6. Full Paper Outline (Prompt 26)

1. **Abstract**
2. **Introduction**
3. **Theory and Hypotheses**
   - 3.1 Socio-technical hybrid work systems
   - 3.2 Work Design and JD-R foundations
   - 3.3 Conceptual model
   - 3.4 Hypotheses
4. **Research Questions**
5. **Data and Methods**
   - 5.1 Public data sources
   - 5.2 Sample and harmonization
   - 5.3 Variables and constructs
   - 5.4 O*NET enrichment and crosswalk
   - 5.5 Empirical strategy
   - 5.6 Interpretable ML and SHAP
   - 5.7 Profile analysis
   - 5.8 Robustness and ethics
6. **Results**
   - 6.1 Descriptives
   - 6.2 2020 vs 2021
   - 6.3 Regression results
   - 6.4 ML and SHAP
   - 6.5 Moderation and profiles
   - 6.6 Decision-support application
   - 6.7 Robustness
7. **Decision-Support Framework** (may be subsection of Results or standalone section)
8. **Discussion**
   - 8.1 Work-system design implications
   - 8.2 Coordination and autonomy
   - 8.3 Temporal evolution of hybrid systems
   - 8.4 Theoretical contributions
   - 8.5 Managerial implications
   - 8.6 Limitations
   - 8.7 Future research
9. **Conclusion**
10. **References**
11. **Appendices**
    - A: Crosswalk documentation
    - B: Additional robustness tables
    - C: SHAP vignettes
    - D: ATUS descriptive validation (optional)
