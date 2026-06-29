<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Reviewer-Risk Memo — A-Level Paper</div>

| # | Likely criticism | Mitigation strategy |
|---|---|---|
| 1 | **Self-reported productivity is not objective performance** | State in abstract, methods, limitations; frame DV as perceptual work-system indicator for diagnosis, not KPI replacement |
| 2 | **Public-data merge is crude (NSW occ to U.S. O*NET)** | Transparent crosswalk with confidence flags; broad + narrow sensitivity; report merge limitations prominently; justify as occupation-level enrichment, not individual job match |
| 3 | **Occupation crosswalk validity** | Document manual review; exclude low-confidence mappings in robustness; show face-validity checks (ICT vs drivers) |
| 4 | **Causal inference overclaimed** | Use "associated with" language; cross-sectional design in limitations; position as design framework generation, not causal evaluation |
| 5 | **NSW-only sample limits generalizability** | Acknowledge geographic scope; emphasize public replicability; discuss external validation need in other regions |
| 6 | **Overlap with companion C-level ML paper** | Non-duplication statement; cite companion if published; emphasize theory, 2020+2021, O*NET, SHAP, profiles, decision rules |
| 7 | **ML/SHAP is still "just prediction"** | Subordinate accuracy to theory tests and decision support; lead results with regression/hypotheses and profiles; ML as interpretability tool |
| 8 | **Class imbalance inflates accuracy** | Report balanced accuracy, macro F1, majority baseline; class weights; binary/ordinal robustness |
| 9 | **Weak theoretical contribution / HR analytics in OM clothing** | Strong STS/work-design framing; operational interventions (coordination cadence, policy architecture); OM-relevant figures and decision rules |
| 10 | **2020 vs 2021 harmonization too lossy** | Document 2021-only variables; run wave-specific models; use pooled + interaction terms; report what cannot be harmonized |
| 11 | **Well-being items too proximal to productivity perception** | Mediation framed cautiously; robustness model excluding well-being; discuss common-method variance |
| 12 | **Profile analysis is post-hoc storytelling** | Select profile count by fit indices; name profiles after estimation; validate with hold-out or bootstrap where feasible |
| 13 | **Decision rules too generic** | Tie each rule to significant SHAP/regression pattern; include threshold examples from dependence plots |
| 14 | **O*NET constructs arbitrarily aggregated** | Pre-register construct definitions in data dictionary; report sensitivity to alternate item groupings |
| 15 | **No organizational-level outcomes** | Acknowledge level of analysis; argue employee-perception diagnostics inform work-system design prior to firm-level testing |

# Highest-Priority Fixes Before Submission

1. Complete and publish crosswalk documentation with confidence ratings
2. Ensure hypothesis tests (multinomial logit) appear **before** ML accuracy in results
3. Include non-duplication disclosure if C-level paper is published or under review
4. Validate that SHAP insights map to at least 5 concrete decision rules in Table 6
5. Report majority-class baseline and balanced metrics for all ML models
