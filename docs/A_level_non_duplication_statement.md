<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Non-Duplication Statement — A-Level vs C-Level Papers</div>

# Purpose

Internal documentation and optional journal disclosure explaining how the A-level paper differs from the companion C-level applied ML paper.

---

# Statement (Publication-Ready)

An earlier companion study examined whether self-reported productivity in remote and hybrid work could be predicted from workplace survey variables using machine-learning classification. That study used the **2021 wave only** of the public NSW Remote Working Survey, compared five supervised classifiers (SVM, Random Forest, Gradient Boosting, KNN, MLP), and reported moderate hold-out and cross-validated performance under class imbalance. Its contribution was intentionally **applied and methodological**: a transparent predictive analytics benchmark on a public dataset, with cautious interpretation for HR decision support.

The present study is **theoretically and empirically distinct**. Rather than comparing algorithms, it conceptualizes hybrid work as a **socio-technical work-system design problem** in which perceived productivity depends on alignment among work location, task structure, coordination requirements, organizational support, autonomy, occupational task characteristics, and employee well-being. Empirically, it uses **both 2020 and 2021** NSW survey waves to examine temporal evolution from emergency remote work to stabilized hybrid design; enriches employee data with **public O*NET occupation-level work-design indicators**; tests formal hypotheses derived from Socio-Technical Systems, Work Design, and Job Demands--Resources theories; applies **interpretable machine learning (SHAP)** and **latent profile analysis** to identify hybrid work-system profiles; and translates findings into a **decision-support framework** with managerial design rules.

No tables, figures, or prose from the companion paper are reused without explicit citation and reframing. Shared elements---including the productivity parser and general NSW data source---are limited to transparent, reproducible preprocessing steps and are documented separately. The A-level paper's contribution is **not** incremental model accuracy; it is a theory-driven, multi-source, interpretable framework for designing productive hybrid work systems.

---

# Quick Comparison

| Element | C-Level | A-Level |
|---|---|---|
| Question | Which model predicts best? | How should hybrid work systems be designed? |
| Theory | Minimal | STS + Work Design + JD-R |
| Data | NSW 2021 | NSW 2020 + 2021 + O*NET |
| Methods | Classifier comparison | Hypotheses + SHAP + profiles + moderation |
| Output | Accuracy tables | Decision-support framework |

---

# Suggested Journal Disclosure Sentence

"A related applied classification study using the 2021 NSW Remote Working Survey compared machine-learning models for predicting self-reported productivity classes. The present study extends that work with a distinct theory-driven design, multi-wave public-data enrichment, interpretable analytics, and a hybrid work-system decision-support framework."
