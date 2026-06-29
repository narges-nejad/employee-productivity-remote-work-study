<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Overclaiming Review — C-Level Manuscript</div>

This document flags overclaiming language in the original manuscript and records the corrected phrasing used in the revised draft.

# 1. Flagged Sentences and Corrections

| # | Original (problematic) | Issue | Revised language |
|---|---|---|---|
| 1 | “The motivation for this research comes from **my experience** working in Human Resources…” | Personal/practicum tone | Removed; reframed as scholarly problem of assumption-based policy |
| 2 | “The goal of this **practicum** is to apply predictive modeling…” | Practicum framing | “This study applies machine-learning classification to examine whether self-reported productivity…” |
| 3 | “productivity in remote and hybrid environments is **not only measurable but also predictable**” | Overstates model performance | “Models captured moderate association… did not classify minority classes reliably” |
| 4 | “models were able to **identify patterns**” (without qualification) | Implies strong prediction | “models identified some structure… moderate predictive performance” |
| 5 | “**effectively predicted** using a combination of workplace… factors” (Conclusion) | Overclaims | “moderate predictive performance” / “limited but non-trivial predictive signal” |
| 6 | “This study used predictive modeling to examine **how** remote, hybrid, and on-site work arrangements **influence** employee productivity” | Causal language | “examined whether variables are **associated with** self-reported productivity classes” |
| 7 | “flexibility and positive work experiences **contribute to improved performance**” | Causal + objective performance | “are **associated with** perceived productivity classes in survey data” |
| 8 | “**most employees reported higher productivity**” (without “self-reported”) | Sounds objective | “most respondents reported **higher self-reported (perceived) productivity**” |
| 9 | “remote work can be a **productive and successful work structure** when supported by the right conditions” | Normative + causal | “remote arrangements may work well for some employees under supportive conditions” |
| 10 | “Bloom (2024)… **delivering productivity gains**” (Introduction) | Cited as universal fact | Keep as attributed finding; do not extend to this study’s claims |
| 11 | “Productivity **can be predicted** using workplace factors” (Discussion) | Unqualified | “showed **moderate** association… may support exploratory segmentation” |
| 12 | “Gradient Boosting model **remains the best model for predicting** employee productivity” | Ignores metric trade-offs | “primary model for cross-validated accuracy; RF stronger on macro F1” |
| 13 | “provides a more **realistic representation** of employee outcomes” (vs. regression) | Unsubstantiated superiority claim | “aligns with categorical survey response structure” |
| 14 | “**actionable** for HR decision-making” (re: classification vs regression) | Overstates actionability | “may support cautious, data-informed HR analytics” |
| 15 | “further research and implementation… **is not over**” (Conclusion) | Informal / vague | Replaced with specific future-direction bullets |

# 2. Terms to Use Consistently

| Avoid | Use instead |
|---|---|
| Productivity (unqualified) | Self-reported productivity / perceived productivity |
| Predict effectively | Moderately predict / show moderate predictive performance |
| Influence / cause / increase productivity | Associated with / linked to (in cross-sectional survey data) |
| Measurable productivity | Perceived productivity operationalization |
| Prove | Suggest / indicate / are consistent with |
| Real-world data (vague) | NSW Remote Working Survey 2021 (public dataset) |

# 3. Residual Risk Areas (watch in final edit)

- Any sentence implying return-to-office debate is “settled” by this study.
- Any figure caption describing MAE/MSE as “prediction error” without noting categorical labels.
- Any implication that 64–67% accuracy is “strong” rather than “moderate.”
- Any claim that organizational policy should change based solely on model output.
