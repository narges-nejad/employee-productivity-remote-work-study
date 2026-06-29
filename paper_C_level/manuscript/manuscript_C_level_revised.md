<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Predicting Self-Reported Employee Productivity in Remote and Hybrid Work Environments Using Machine Learning</div>

**Ruth Menjivar^1^ · Nima Molavi^1^ · Narges Nejad^2^**

^1^ School of Cyber and Decision Sciences, California State University, San Bernardino, CA, USA  
^2^ Department of Management and Marketing, Angelo State University, San Angelo, TX, USA

---

## ABSTRACT

Return-to-office and hybrid-work policies are often shaped by managerial assumptions about productivity rather than employee-level evidence. This study applies machine-learning classification to examine whether self-reported productivity in remote and hybrid work can be predicted from work-structure, job-context, organizational-support, autonomy, collaboration, and well-being variables. Using the public NSW Remote Working Survey 2021 wave (*N* = 1,512 valid responses), perceived productivity when working remotely (relative to onsite work) was operationalized as a three-class outcome: less productive, same productivity, and more productive. Five classifiers---Support Vector Machine (SVM), Random Forest, Gradient Boosting, *k*-Nearest Neighbors (KNN), and Multi-Layer Perceptron (MLP)---were trained on a 70/30 stratified split and evaluated with hold-out and 5-fold stratified cross-validation. On the hold-out test set, KNN achieved the highest accuracy (0.64), Random Forest showed the strongest macro precision (0.53), and Gradient Boosting achieved the highest and most stable cross-validated mean accuracy (0.67, SD = 0.013). Performance was moderate overall: models captured some association between workplace variables and perceived productivity but did not classify minority classes reliably. Most respondents reported higher self-reported productivity when working remotely, yet a substantial minority reported the same or lower perceived productivity, indicating heterogeneity across employees and work contexts. Findings suggest that survey-based predictive analytics may support---not replace---data-informed HR and managerial judgment when designing remote and hybrid work policies.

**Keywords:** self-reported productivity; machine learning; remote work; hybrid work; predictive analytics; classification; NSW Remote Working Survey

---

## 1. INTRODUCTION

Remote and hybrid work have become a normal feature of contemporary organizations, yet they remain controversial. Before 2020, fewer than 5% of paid workdays in the United States were performed remotely (Barrero, Bloom, & Davis, 2021). The COVID-19 pandemic accelerated adoption across industries, and flexible arrangements have persisted in many sectors (Bloom, 2024). At the same time, empirical evidence on productivity effects is mixed: experimental studies report gains from working from home (Bloom, Liang, Roberts, & Ying, 2015), whereas other studies document declines linked to coordination costs (Gibbs, Mengel, & Siemroth, 2021). These conflicting findings contribute to ongoing management skepticism and, in some organizations, renewed pressure to return to the office (Brower, 2023; Rock & Kellogg, 2025).

A practical problem follows from this debate. Many managers and HR leaders still rely on assumptions---often equating onsite presence with performance---rather than structured analysis of how employees experience productivity under different work arrangements (Gratton, 2024; Teitelbaum, 2025). Existing remote-work research frequently documents average effects or descriptive patterns, but organizations also need tools that help identify which combinations of work structure, organizational support, and employee context are *associated with* higher or lower *self-reported* productivity.

This study addresses that applied need using the NSW Remote Working Survey, a public dataset from New South Wales (NSW), Australia. The analysis classifies employees into three perceived-productivity groups---less productive, same productivity, and more productive when working remotely relative to onsite work---and compares five machine-learning classifiers on predictive performance. The contribution is intentionally modest and applied: to evaluate whether workplace and employee-context variables can moderately predict self-reported productivity outcomes and to compare model performance under class imbalance.

### 1.1 Research Objective and Research Questions

**Objective.** To examine whether self-reported productivity in remote and hybrid work can be predicted from work-structure, job-context, organizational-support, autonomy, collaboration, and well-being variables using machine-learning classification.

**RQ1.** To what extent can workplace and employee-context variables predict self-reported productivity outcomes in remote and hybrid work?

**RQ2.** Which machine-learning models provide the most stable predictive performance?

**RQ3.** What are the practical implications of moderate predictive performance for HR and managerial decision-making?

---

## 2. LITERATURE REVIEW

### 2.1 Remote and Hybrid Work Productivity

Research on remote and hybrid work productivity remains active and contested. Pabilonia and Redmond (2024) report U.S. Bureau of Labor Statistics evidence of productivity changes associated with remote arrangements between 2019 and 2021, with variation by job type. Barrero, Bloom, and Davis (2023) find that fully remote arrangements can be associated with lower reported productivity in some samples, whereas hybrid arrangements often show more stable outcomes. Bartik et al. (2023) emphasize heterogeneity across firms and workers. Across this literature, a consistent theme is that remote work is not uniformly beneficial or harmful; effects depend on job tasks, collaboration needs, and organizational support.

Importantly, much of this work is descriptive, experimental, or focused on aggregate trends. Fewer studies translate employee-reported productivity perceptions into classification-based predictive models that HR practitioners could use for exploratory decision support.

### 2.2 HR Analytics and Machine-Learning Approaches to Employee Outcomes

Predictive analytics in HR increasingly uses machine-learning methods to forecast outcomes such as turnover, engagement, and performance risk (Grensing-Pophal, 2023; Hayes & Downie, 2025). SHRM (2023) describes predictive analytics as a means of identifying workforce patterns to align business planning with employee outcomes. However, applications to remote-work productivity remain limited relative to retention and attrition modeling.

Razali et al. (2023) provide an early example of machine-learning models applied to employee productivity using job-role, performance, and behavioral variables in a small institutional sample. Obiedat and Toubasi (2022) demonstrate ensemble methods for employee productivity prediction. These studies suggest feasibility but also highlight constraints: small samples, institution-specific contexts, and limited use of public survey data.

### 2.3 Predicting Self-Reported Productivity: Research Gap and Contribution

Prior work offers useful descriptive and experimental evidence on remote-work productivity, and a growing HR analytics literature applies machine learning to workforce outcomes. A narrower gap remains: few studies apply multiclass classification to *self-reported* remote-work productivity using *public* remote-work survey data with transparent preprocessing and model comparison.

This study contributes an applied classification analysis of the 2021 NSW Remote Working Survey. It does not claim causal effects of remote work on objective performance. Instead, it evaluates whether survey-based workplace variables are associated with perceived productivity classes strongly enough to support cautious, data-informed HR analytics.

---

## 3. METHODOLOGY

### 3.1 Research Design

This study uses a quantitative predictive design. The outcome is a three-class measure of self-reported productivity. Sixteen predictor variables represent job context, work structure, time use, organizational support, autonomy, collaboration, and well-being. Data were split 70/30 into training and hold-out test sets with stratification by outcome class. Five supervised classifiers were trained and compared: SVM (RBF kernel), Random Forest, Gradient Boosting, KNN, and MLP. Performance was assessed on the hold-out set and with 5-fold stratified cross-validation on the full analytic sample.

Classification is appropriate because the dependent variable comprises three ordered-perception categories rather than a continuous performance metric. Because the outcome distribution is imbalanced, macro-averaged metrics (macro precision, macro recall, macro F1) and balanced accuracy are emphasized alongside overall accuracy.

### 3.2 Data Source

The NSW Remote Working Survey is a public dataset released by the NSW Government and available through Data.NSW [CITATION PLACEHOLDER: NSW Department of Customer Service / Data.NSW dataset record]. The survey targets employees in New South Wales with remote-work experience across multiple industries. Waves were fielded in August--September 2020 and March--April 2021.

Although both waves are publicly available, this paper uses the **2021 wave only**. The 2021 data reflect post-pandemic stabilization in remote and hybrid practices, include richer policy and hybrid-work items, and match the cleaned analytic file used in model development. After excluding records with missing or unparseable productivity responses, the analytic sample contains **1,512** respondents.

> **Correction note:** An earlier draft incorrectly stated "109 responses." The correct analytic *N* is 1,512.

### 3.3 Dependent Variable: Self-Reported Productivity

The outcome is **self-reported productivity when working remotely compared with working at the employer's workplace**. Survey respondents compared hourly output and quality across settings. Text responses were parsed into a numeric score (negative = less productive, zero = about the same, positive = more productive) and then mapped to three classes:

| Class code | Label | Rule |
|---|---|---|
| 0 | Same productivity | Numeric score = 0 |
| 1 | Less productive | Numeric score < 0 |
| 2 | More productive | Numeric score > 0 |

This is a **perceived** productivity measure, not an objective performance indicator from employer systems. It is useful for understanding how employees experience remote work but does not support causal claims about organizational productivity or claims that remote work universally increases output. Associations reported in this paper should be interpreted as predictive relationships among survey variables, not as proof of productivity causation.

**Class distribution (*N* = 1,512):**

| Class | Label | *n* | % |
|---|---|---:|---:|
| 0 | Same productivity | 330 | 21.8 |
| 1 | Less productive | 216 | 14.3 |
| 2 | More productive | 966 | 63.9 |

The majority class ("more productive") dominates the sample, which has direct implications for model evaluation.

### 3.4 Independent Variables

Predictors were selected to represent theoretically relevant workplace constructs and were limited to variables with acceptable completeness after cleaning. Table 1 groups variables by construct. Industry and occupation were collapsed into three-category classifications (*Industry_3cat*, *Occupation_3cat*) to reduce sparsity.

**Table 1. Independent variables by construct group**

| Construct group | Variable | Description | Type |
|---|---|---|---|
| **Job context** | Industry_3cat | Industry grouped into three categories | Categorical |
| | Occupation_3cat | Occupation grouped into three categories | Categorical |
| **Work structure** | Remote_Pct_Last_Year | Remote work % in last quarter of prior year | Numeric |
| | Remote_Pct_This_Year | Remote work % in current survey year | Numeric |
| | Preferred_Remote_Pct_Last_Year | Preferred remote work % | Numeric |
| **Time use** | Hours_Working_Remote | Hours spent working on remote-work days | Numeric |
| | Hours_Working_Onsite | Hours spent working on onsite days | Numeric |
| **Organizational support** | Policy_Fit_5pt | Employer remote-work policy suits me (Likert 1--5) | Ordinal |
| | Org_Preparedness_5pt | Organization prepared for remote work (Likert 1--5) | Ordinal |
| | Org_Encouraged_Remote_5pt | Organization encouraged remote work (Likert 1--5) | Ordinal |
| **Autonomy and collaboration** | Autonomy_Amount_Remote_5pt | Choice over how much work is done remotely | Ordinal |
| | Autonomy_Days_Remote_5pt | Choice over which days are remote | Ordinal |
| | Collaboration_Remote_5pt | Ease of collaborating while remote | Ordinal |
| **Well-being** | Feel_Better_Remote_5pt | Feel better on remote-work days | Ordinal |
| | Feel_Better_InPerson_5pt | Feel better on in-person days | Ordinal |
| | Breaks_Remote_5pt | Take more regular breaks while remote | Ordinal |

### 3.5 Data Cleaning and Preprocessing

Data cleaning proceeded in four stages:

1. **Import and column mapping** from the 2021 CSV to analysis-ready variable names (see replication code).
2. **Target construction** by parsing productivity text responses; records that could not be parsed were dropped.
3. **Predictor coding:** remote percentages extracted from text; Likert items mapped to 1--5; industry and occupation recoded to three categories.
4. **Missing values:** median imputation for numeric/ordinal predictors within the training pipeline.

Preprocessing was embedded in model pipelines to reduce leakage: imputation and scaling statistics were fit on training folds only during cross-validation and on the training split only for the hold-out evaluation. Numeric and ordinal predictors were standardized. Categorical predictors were encoded as part of the modeling pipeline.

### 3.6 Model Training and Evaluation

**Train-test split.** 70% training (*n* = 1,058) and 30% hold-out test (*n* = 454), stratified by productivity class.

**Class imbalance.** The minority classes (less productive, same productivity) are underrepresented. Models used `class_weight='balanced'` where supported. Macro-averaged metrics were prioritized for comparing performance across classes.

**Models compared.**

| Model | Rationale |
|---|---|
| SVM (RBF) | Captures nonlinear boundaries |
| Random Forest | Robust ensemble; strong multiclass baseline |
| Gradient Boosting | Sequential error correction; strong CV performance |
| KNN | Local similarity-based classification |
| MLP | Neural network for nonlinear interactions |

**Primary metrics.** Accuracy, balanced accuracy, macro precision, macro recall, macro F1, weighted F1, and confusion matrices.

**Cross-validation.** 5-fold stratified cross-validation on the full analytic sample (`random_state = 42`).

**Model-selection rule.** Because the goal is generalizable performance under class imbalance, model selection emphasizes (1) highest mean cross-validated accuracy with low variance and (2) macro F1 as a secondary criterion for minority-class performance. Hold-out accuracy is reported but is not the sole selection criterion.

**Ensemble sensitivity check.** Bagging and AdaBoost were tested as robustness checks. No ensemble exceeded the leading single-model cross-validation performance.

### 3.7 Software

Analysis was conducted in Python 3 using pandas, NumPy, and scikit-learn in Google Colab. Replication scripts are documented in the project repository.

### 3.8 Limitation: Imbalance Handling

Although class weights were applied, no resampling (e.g., SMOTE) or cost-sensitive threshold tuning was implemented. This is noted as a limitation; future work should report resampling and threshold-optimization robustness checks.

---

## 4. RESULTS

### 4.1 Descriptive Statistics

Most respondents (*n* = 966; 63.9%) reported higher self-reported productivity when working remotely, while 330 (21.8%) reported about the same productivity and 216 (14.3%) reported lower productivity. The parsed numeric productivity score had mean = 0.17 (SD = 0.24), median = 0.20, range = -0.50 to 0.50.

These patterns describe **perceived** productivity and should not be interpreted as proof that remote work increases organizational output.

### 4.2 Hold-Out Test Performance

**Table 2. Hold-out test performance (five classifiers)**

| Model | Accuracy | Balanced accuracy | Macro precision | Macro recall | Macro F1 | Weighted F1 |
|---|---:|---:|---:|---:|---:|---:|
| KNN | **0.643** | 0.393 | 0.523 | 0.393 | 0.393 | 0.573 |
| Random Forest | 0.630 | **0.520** | **0.526** | **0.519** | **0.523** | **0.633** |
| MLP | 0.628 | 0.400 | 0.459 | 0.400 | 0.393 | 0.563 |
| Gradient Boosting | 0.575 | n/a | 0.485 | n/a | 0.486 | n/a |
| SVM (RBF) | 0.553 | 0.493 | 0.479 | 0.493 | 0.480 | 0.573 |

**Majority-class baseline.** Always predicting "more productive" (class 2) yields 63.9% accuracy on the hold-out set. KNN's hold-out accuracy (64.3%) exceeds this baseline only marginally.

**Interpretation.** KNN achieved the highest hold-out accuracy but the lowest balanced accuracy and macro F1, reflecting strong majority-class prediction. Random Forest achieved the best balance across classes on the hold-out set (highest macro precision, macro recall, macro F1, and balanced accuracy). Gradient Boosting underperformed on the hold-out split despite stronger cross-validation results, indicating sensitivity to split-specific variation. Gradient Boosting hold-out recall metrics should be exported in the final replication run (marked n/a above).

### 4.3 Confusion Matrices and Class-Specific Performance

**Table 3. Confusion matrix -- Random Forest (hold-out test)**

| Actual \ Predicted | Same (0) | Less (1) | More (2) |
|---|---:|---:|---:|
| Same (0) | 36 | 15 | 48 |
| Less (1) | 19 | 28 | 18 |
| More (2) | 51 | 17 | 222 |

**Class-specific recall (Random Forest):** Same = 0.36; Less = 0.43; More = 0.77.

**Table 4. Confusion matrix -- KNN (hold-out test)**

| Actual \ Predicted | Same (0) | Less (1) | More (2) |
|---|---:|---:|---:|
| Same (0) | 9 | 3 | 87 |
| Less (1) | 7 | 10 | 48 |
| More (2) | 13 | 4 | 273 |

**Class-specific recall (KNN):** Same = 0.09; Less = 0.15; More = 0.94.

Models predict the majority class ("more productive") more reliably than minority classes. KNN's high accuracy largely reflects majority-class recall (94%), not balanced performance. This pattern is consistent with class imbalance and moderate overall predictive value.

> **TODO before submission:** Add hold-out confusion matrix for Gradient Boosting and verify all matrices in the replication script export.

### 4.4 Cross-Validation Results

**Table 5. 5-fold stratified cross-validation**

| Rank | Model | Mean accuracy | SD accuracy | Mean macro F1 | SD macro F1 |
|---:|---|---:|---:|---:|---:|
| 1 | Gradient Boosting | **0.670** | **0.013** | 0.502 | 0.021 |
| 2 | KNN | 0.664 | 0.015 | 0.436 | 0.036 |
| 3 | MLP | 0.654 | 0.014 | 0.388 | 0.038 |
| 4 | Random Forest | 0.628 | 0.021 | **0.527** | 0.029 |
| 5 | SVM (RBF) | 0.564 | 0.018 | 0.491 | 0.025 |

**Model-selection outcome.** Under the pre-specified rule, **Gradient Boosting** is the primary model for reporting cross-validated performance because it combines the highest mean accuracy with the lowest variance. **Random Forest** is the strongest model on macro F1 and is reported as a secondary benchmark for minority-class behavior. **KNN** is noted for highest hold-out accuracy but lower macro F1 stability across folds.

### 4.5 Auxiliary MAE/MSE Comparison (Appendix Only)

Mean absolute error (MAE) and mean squared error (MSE) were computed by treating class labels as numeric scores for comparison with prior regression-based studies (e.g., Razali et al., 2023). These metrics are **not primary** for multiclass classification because class codes are categorical, not continuous intervals. See **Appendix A** for the auxiliary comparison. The main text relies on classification metrics only.

---

## 5. DISCUSSION

This study examined whether workplace and employee-context variables are associated with self-reported productivity classes in remote and hybrid work. Predictive performance was **moderate**. Models identified some structure in the data---particularly for the majority "more productive" class---but did not reliably classify employees who reported the same or lower perceived productivity.

### 5.1 Answers to Research Questions

**RQ1.** Workplace and employee-context variables show a moderate association with self-reported productivity classes. Predictive accuracy on the hold-out set reached 64% at best, and cross-validated mean accuracy reached 67% for Gradient Boosting. These results suggest limited but non-trivial predictive signal.

**RQ2.** No single model dominated every metric. KNN had the highest hold-out accuracy; Random Forest had the strongest macro precision and macro F1 in key evaluations; Gradient Boosting had the strongest and most stable cross-validated accuracy. Model selection therefore depends on whether the priority is hold-out accuracy or cross-validated generalization under imbalance.

**RQ3.** For HR and managers, the practical implication is caution. Predictive models may support exploratory segmentation---identifying contexts where employees are more likely to report lower perceived productivity---but should not replace managerial judgment or policy design. Models risk overpredicting the majority class, which could understate the needs of employees who perceive equal or lower remote productivity.

### 5.2 Practical Implications

Organizations evaluating remote and hybrid policies should treat survey-based analytics as **decision support**, not proof of causal productivity effects. Useful actions include monitoring heterogeneity across roles, reviewing policy fit and organizational preparedness, and avoiding one-size-fits-all mandates. The finding that most---but not all---employees reported higher perceived productivity underscores the need for differentiated work-system design rather than uniform assumptions.

### 5.3 Limitations

1. **Self-reported productivity** rather than objective performance measures.
2. **Class imbalance** skewed toward "more productive," depressing minority-class recall.
3. **Single regional context** (NSW, Australia), limiting external validity.
4. **Cross-sectional design**; no causal inference about remote work effects.
5. **Omitted variables** such as home-office setup, internet quality, caregiving responsibilities, job complexity, and managerial style.
6. **Measurement simplification** from text responses to three classes may lose nuance.
7. **Imbalance handling** limited to class weights; resampling and threshold tuning not fully explored.

### 5.4 Future Research

Future work should incorporate interpretable ML (e.g., SHAP), additional public data sources, objective productivity indicators where available, and work-system design frameworks that connect socio-technical factors to hybrid policy decisions.

---

## 6. CONCLUSION

This study applied machine-learning classification to the 2021 NSW Remote Working Survey to examine whether self-reported productivity in remote and hybrid work can be predicted from workplace, organizational, and employee-context variables. Five models achieved moderate predictive performance, with Gradient Boosting showing the most stable cross-validated results and KNN achieving the highest hold-out accuracy. Most respondents reported higher perceived productivity when working remotely, but a meaningful minority did not, reinforcing heterogeneity across employees and contexts.

The findings support **data-informed**---not assumption-driven---approaches to remote and hybrid work policy. They do **not** demonstrate that remote work universally increases productivity or that models can precisely forecast individual performance. Instead, they show that public survey data can support cautious HR analytics when paired with transparent methods and realistic performance expectations.

---

## APPENDIX A. Auxiliary MAE/MSE Comparison (Non-Primary Metrics)

MAE and MSE were calculated by treating class labels {0, 1, 2} as numeric outcomes for comparability with regression-based productivity studies. This approach is methodologically imperfect for categorical labels and is reported only for cross-study context.

| Model | MAE | MSE |
|---|---:|---:|
| KNN | 0.577 | 1.018 |
| Random Forest | 0.588 | 1.024 |
| Gradient Boosting | 0.650 | 1.099 |
| MLP | n/a | n/a |
| SVM (RBF) | 0.703 | 1.214 |

---

## DATA AND CODE AVAILABILITY

The NSW Remote Working Survey is publicly available via Data.NSW [CITATION PLACEHOLDER]. Analysis code, preprocessing steps, and metric-export scripts are maintained in this repository under `code/paper_C/` and `paper_C_level/`.

---

## REFERENCES

[References from original manuscript retained; add formal Data.NSW dataset citation before submission.]
