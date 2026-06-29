# Final Reviewer Risk Memo

Date: 2025-06-25  
Manuscript: `paper_revised.tex` (post final strict-review pass)

## 1. Overall Assessment

The manuscript presents a well-bounded, reproducible benchmark of multiclass classification on self-reported remote-work productivity using public NSW survey data. The empirical work is transparent, class-imbalance aware, and appropriately modest in claims. After journal polish and final review, the paper reads as a **governance-oriented people-analytics methods paper** rather than a predictive-modeling contribution. It is suitable for journals in HR management, employee relations, or applied analytics (IJHRM, Employee Relations, JOEUC per targeting notes).

**Reviewer risk level:** Moderate and manageable. Most predictable objections are anticipated in text.

## 2. Contribution Clarity

**Strength:** Four contributions are explicit (benchmark, imbalance-aware reporting, affective-signal/construct validity, responsible-use boundaries). Table 3 now translates findings into an actionable reporting standard.

**Residual risk:** Reviewers may ask why modest performance is publishable.

**Manuscript response:** Conclusion now states practical value for HR leaders and vendors—evaluation shifts from leaderboard accuracy to measurement quality and governance. Introduction frames contribution as benchmark + reporting standard, not algorithmic advance.

**Text revision implemented:** Yes (Introduction contributions + Conclusion practical paragraph).

## 3. Theory/Literature Adequacy

**Strength:** Five literature subsections cover remote work, self-report measurement, HR analytics governance, class imbalance, and construct validity/CMV.

**Residual risk:** Some reviewers may want deeper theory on perceived productivity or CMV.

**Manuscript response:** Literature is adequate for an applied benchmark paper; CMV treated as exploratory throughout.

**Text revision needed:** No further change recommended.

## 4. Methods Credibility

**Strength:** 5×5 repeated stratified CV, leakage prevention, three balancing protocols, block ablation, calibration, nested CV absence disclosed.

**Residual risk:** No nested hyperparameter tuning; fixed specifications.

**Manuscript response:** Explicit in Methods, Limitations, and abstract. Framed as separability benchmark, not optimized leaderboard.

**Text revision needed:** No.

## 5. Results Interpretation

**Strength:** Leading cluster language; overlapping CIs; default vs class-weighted RF contrast; KNN accuracy vs macro F1 distinction; resampling does not change conclusion.

**Residual risk:** “Highest macro F1” for RF could be read as “winner.”

**Manuscript response:** Table 2 note and prose state rankings are not decisive.

**Text revision implemented:** Table 2 footnote added.

## 6. Responsible-Use Framing

**Strength:** Strong throughout abstract, Discussion, Conclusion, Table 3, and fairness subsection (descriptive only).

**Residual risk:** Low if reviewers read Discussion §6.6.

**Text revision needed:** No.

## 7. Limitations Adequacy

**Strength:** Ten numbered limitations plus future-work paragraph cover cross-sectional design, self-report, same instrument, exploratory CMV, no causal claims, no objective productivity, fixed specs, SHAP exploratory, descriptive fairness, coarse demographics, pandemic-era context.

**Residual risk:** Low.

**Text revision needed:** No.

## 8. Formatting/Readability

**Strength:** Clear section structure; Table 3 now actionable for business readers.

**Residual risk:** 18 pages may exceed short-communication limits.

**Manuscript response:** See `page_length_and_format_memo.md` for trimming plan if needed.

**Text revision needed:** No aggressive trimming at this stage.

## 9. Top Reviewer Objections

| # | Objection | Adequately handled? | Revision |
|---|-----------|---------------------|----------|
| 1 | Self-report ≠ objective productivity | Yes | None |
| 2 | Predictive performance is modest | Yes | Conclusion practical value added |
| 3 | CMV not proven | Yes | “Consistent with”; “does not prove CMV” |
| 4 | No nested CV / tuning | Yes | Methods + Limitations |
| 5 | Single survey, NSW, 2021 | Yes | Limitations |
| 6 | Model not deployable | Yes | Discussion + Conclusion |
| 7 | Why contribute if accuracy limited? | Yes (improved) | Conclusion paragraph |
| 8 | Journal fit (HR vs IS vs OM) | Improved | Introduction audience sentence |
| 9 | Fairness claims overstated | Yes | Negative framing only |
| 10 | SHAP overinterpreted | Yes | Exploratory, not CV-validated |

## 10. How the Manuscript Addresses Each Objection

See table in Section 9. Core strategy: **reframe contribution from prediction to responsible evaluation and reporting**.

## 11. Remaining Risks Before Submission

1. **Target journal not selected** — formatting and word limits unknown
2. **Anonymized repository link** — must be verified live before submission
3. **Page length (18 pp)** — may need appendix moves for short formats
4. **Journal fit query** — position as HR/people analytics with IS methods support
5. **Minor LaTeX overfull hboxes** — harmless; may resolve under journal template

**Recommendation:** Proceed to journal-template adaptation, not direct submission.
