<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">A-Level Paper Concept and Differentiation</div>

# 1. Paper Concept (Prompt 1)

## Title

**Designing Productive Hybrid Work Systems: An Interpretable Decision-Support Framework for Work Structure, Coordination, and Productivity**

## Positioning

This is an **operations / work-system design / decision-support** study. It does **not** ask "Which ML model predicts productivity best?" Instead, it asks:

> How can organizations **design** hybrid work systems---aligning work location, task structure, coordination routines, organizational support, autonomy, and well-being---to improve conditions associated with higher **self-reported productivity**?

## Core Proposition

Hybrid-work productivity is not determined by location alone. It emerges from **alignment** among:

- **Work-structure design** (remote intensity, preference fit, hybrid patterns)
- **Coordination intensity** (collaboration quality, interdependence, face-to-face need)
- **Task suitability for remote work** (occupation-level work-design characteristics)
- **Organizational support** (policy fit, preparedness, encouragement)
- **Autonomy** (schedule and location discretion)
- **Employee well-being** (affective and energy-related experiences across settings)

## Empirical Setting

Public data only: NSW Remote Working Survey (2020 + 2021), enriched with O*NET occupation-level indicators and optionally ATUS for descriptive validation.

## Intended Contribution Type

Theory-driven, interpretable, managerially actionable **decision support** for hybrid work-system design---suitable for A-level operations, technology management, or decision sciences journals.

---

# 2. Differentiation from C-Level Paper (Prompt 2)

| Dimension | C-Level Paper | A-Level Paper |
|---|---|---|
| **Title focus** | Predicting self-reported productivity with ML | Designing productive hybrid work systems |
| **Research question** | Can workplace variables predict productivity classes? Which ML model performs best? | How do work-system factors jointly explain productivity? How should managers design hybrid systems? |
| **Theory** | Minimal; applied HR analytics framing | Socio-Technical Systems + Work Design + JD-R |
| **Data** | NSW 2021 only (~1,512) | NSW 2020 + 2021 (~3,000); O*NET enrichment; optional ATUS |
| **Dependent variable** | Three-class classification target; model comparison focus | Same underlying construct, but used to test work-system hypotheses, profiles, and decision rules |
| **Methods** | Five classifiers, hold-out + CV accuracy | Multinomial/ordinal models + interpretable ML + SHAP + LPA/clustering + moderation + temporal comparison |
| **Analysis emphasis** | Predictive performance metrics | Construct alignment, moderation, profiles, SHAP-driven decision support |
| **Contribution** | Transparent applied ML benchmark on public survey | Work-system design framework + public multi-source enrichment + managerial decision rules |
| **Implications** | Use analytics cautiously for HR segmentation | Redesign coordination, policy, autonomy, and hybrid routines by work-system profile |
| **ML role** | Primary contribution | Supporting tool for interpretability and decision support |
| **Temporal design** | Single wave | 2020 (emergency remote) vs. 2021 (stabilized hybrid) as design feature |
| **Occupation data** | Collapsed 3-category industry/occupation | O*NET-based task/coordination/suitability indicators at occupation level |

---

# 3. Research Gap (Prompt 4)

The remote- and hybrid-work literature has generated substantial debate about **average** productivity effects and return-to-office mandates. Much of this work treats remote work primarily as a **location choice** or policy shock, asking whether working from home is good or bad on average.

Less is known about how organizations should **design** hybrid work as an operational work system. Specifically, three gaps remain:

1. **Design gap.** Managers lack evidence-based frameworks that connect task structure, coordination requirements, technology support, autonomy, and policy design to employee-reported productivity outcomes.

2. **Interpretability gap.** Even when survey analytics are used, studies rarely translate predictive patterns into **actionable work-system interventions** (e.g., when to increase discretion, redesign coordination routines, or adjust hybrid intensity by occupational task profile).

3. **Multi-level alignment gap.** Employee perceptions of productivity likely depend on **fit** between individual work arrangements and occupation-level task characteristics (coordination intensity, face-to-face need, digital task intensity). Public employee surveys have rarely been combined with occupation-level work-design databases to examine this alignment problem.

This paper addresses these gaps by conceptualizing hybrid work as a **socio-technical work-system design problem** and developing an interpretable, public-data-based decision-support framework.

---

# 4. Research Questions (Prompt 5)

**RQ1 (Work-system explanation).** How do work-structure design, organizational support, coordination conditions, occupational task characteristics, and employee well-being jointly explain variation in self-reported productivity in hybrid work systems?

**RQ2 (Occupational contingency).** How do occupation-level task characteristics---including remote-work suitability, coordination intensity, task interdependence, and face-to-face interaction requirements---shape the relationship between remote/hybrid work intensity and self-reported productivity?

**RQ3 (Hybrid work-system profiles).** What empirically distinct hybrid work-system profiles emerge when employee-level work arrangements and occupation-level task characteristics are combined, and how do these profiles differ in self-reported productivity outcomes?

**RQ4 (Decision support).** How can interpretable machine learning translate multi-source public data into managerial decision rules for diagnosing misalignment and selecting hybrid work-system design interventions?

---

# 5. A-Level Abstract (Prompt 27)

Organizations continue to struggle with return-to-office and hybrid-work policy, yet the central managerial problem is not whether remote work is universally productive. It is how to **design** hybrid work systems that align task structure, coordination requirements, technology support, autonomy, and employee well-being. Drawing on Socio-Technical Systems and Work Design perspectives, this study develops an interpretable decision-support framework for productive hybrid work-system design using public data only. Employee-level data come from the NSW Remote Working Survey (2020 and 2021; emergency and stabilized hybrid periods). Occupation-level indicators are constructed from O*NET work-context and task data, including remote-work suitability, coordination intensity, task interdependence, digital-work intensity, autonomy/discretion, and face-to-face interaction requirements. The outcome is **self-reported productivity** when working remotely relative to onsite work, coded as less productive, same productivity, or more productive. The empirical strategy combines harmonized cross-wave descriptive analysis, theory-driven multinomial models, interpretable gradient boosting and random forest models, SHAP-based explanation, and latent profile analysis to identify hybrid work-system profiles. Temporal comparisons test whether predictors of perceived productivity shifted from 2020 to 2021 as organizations moved from emergency remote work toward hybrid policy design. Findings are expected to show that perceived productivity depends on **alignment** among work location, coordination, policy fit, autonomy, and occupational task characteristics rather than remote intensity alone. The paper contributes a work-system design perspective, a public multi-source empirical architecture, and managerial decision rules for diagnosing constraints and matching design interventions. Causal claims are avoided; self-reported productivity is treated as a perceptual outcome useful for work-system diagnosis, not objective performance measurement.

**Keywords:** hybrid work; work-system design; socio-technical systems; decision support; O*NET; interpretable machine learning; SHAP; coordination; autonomy

---

# 6. Target-Journal Positioning (Prompt 28)

## Strongest Overall Framing

**Operations / technology management work-system design** with decision-support and interpretable analytics.

## By Field

| Journal type | Strongest angle | Why |
|---|---|---|
| **Operations Management** (*MSOM*, *POM*, *JOM*) | Hybrid work as operating system design; coordination and task-technology-location fit | Emphasize work-system alignment, operational constraints, and design interventions |
| **Technology & Innovation Management** (*Research Policy*, *Technovation*) | Socio-technical configuration of digital/hybrid work | Emphasize technology-work coordination and organizational preparedness |
| **Information Systems** (*MISQ*, *ISR*, *JMIS*) | Interpretable analytics for managerial decision support | Emphasize SHAP, multi-source public data architecture, and actionable DSS framing |
| **Decision Sciences** (*Decision Sciences*, *EJOR* applied section) | Multi-criteria work-system diagnosis and rule-based recommendations | Emphasize profile analysis and decision rules |
| **HR / OB outlets** (weaker fit unless OM-special issue) | Avoid leading with HR analytics | Reframe as work design and coordination, not talent analytics |

## Cover Letter Positioning Sentence

This manuscript contributes to operations and technology management by treating hybrid work as a **work-system design problem** and providing an interpretable, public-data-based decision-support framework---rather than another predictive accuracy study.

---

# 7. Non-Duplication Statement (Prompt 22)

An earlier companion study (C-level applied paper) compared machine-learning classifiers for predicting self-reported productivity using the **2021 NSW Remote Working Survey only**. That paper's contribution is a modest, transparent applied classification benchmark.

The present A-level paper is **substantively different**:

| Element | C-Level | A-Level |
|---|---|---|
| Framing | ML model comparison | Work-system design and decision support |
| Theory | Minimal | Socio-Technical Systems, Work Design, JD-R |
| Data scope | 2021 only | 2020 + 2021 + O*NET (+ optional ATUS) |
| Analysis | Classifier ranking | Hypotheses, moderation, SHAP, profiles, temporal comparison |
| Output | Performance tables | Decision-support framework and managerial rules |
| Contribution | Applied methods | Theoretical reconceptualization + managerial framework |

No text, tables, or figures should be reused without citation and explicit reframing. The A-level paper must make an independent theoretical and empirical contribution.

See also: [`../docs/A_level_non_duplication_statement.md`](../docs/A_level_non_duplication_statement.md)
