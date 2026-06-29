<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Theoretical Framework and Hypotheses</div>

# 1. Theoretical Foundation (Prompt 3)

## 1.1 Socio-Technical Systems (STS) Theory

Hybrid work is a **socio-technical work system** composed of interdependent subsystems:

- **Technical subsystem:** digital tools, collaboration platforms, information systems, home/office infrastructure
- **Social subsystem:** coordination routines, managerial practices, policy, culture, autonomy norms
- **Task subsystem:** task variety, interdependence, analyzability, need for face-to-face interaction
- **Environmental subsystem:** work location (remote, hybrid, onsite), household context, organizational preparedness

STS predicts that performance outcomes emerge from **joint optimization** and **fit** among subsystems---not from changing location alone (Trist & Bamforth, 1951; Cherns, 1976; Parker et al., 2017).

**Hybrid-work implication:** Remote or hybrid intensity is productive only when task, technology, coordination, and support subsystems are aligned.

## 1.2 Work Design Theory

Work Design Theory (Hackman & Oldham, 1976; Morgeson & Humphrey, 2006) emphasizes how job characteristics---autonomy, task significance, feedback, social support, and interdependence---shape motivation and performance.

**Hybrid-work implication:** Hybrid arrangements alter job characteristics by changing autonomy over scheduling/location, social interaction opportunities, feedback channels, and coordination demands.

## 1.3 Job Demands–Resources (JD-R) Theory

JD-R (Bakker & Demerouti, 2017) posits that job **resources** (autonomy, support, development opportunities) and **demands** (coordination load, emotional/interpersonal strain) jointly predict outcomes including engagement and performance perceptions.

**Hybrid-work implication:**

- Autonomy and organizational support function as **resources**
- Coordination difficulty and task-location misfit function as **demands**
- Well-being may mediate or amplify the relationship between work-system design and perceived productivity

---

# 2. Core Constructs

| Construct | Definition | Primary source |
|---|---|---|
| **Work-structure design** | Actual and preferred remote/hybrid intensity; policy-required onsite days; preference-location fit | NSW survey |
| **Coordination intensity** | Degree to which work requires interaction, collaboration, synchronization, and face-to-face contact | O*NET + NSW collaboration items |
| **Task suitability for remote work** | Occupation-level feasibility of performing core tasks remotely based on task context and work activities | O*NET |
| **Organizational support** | Policy fit, preparedness, encouragement, digital/organizational infrastructure readiness | NSW survey |
| **Autonomy** | Employee discretion over remote amount and scheduling | NSW survey |
| **Well-being** | Affective and energy-related experiences in remote vs. in-person settings | NSW survey |
| **Self-reported productivity** | Employee perception of hourly output/quality when remote vs. onsite | NSW survey |

---

# 3. Conceptual Model (Figure 1)

```mermaid
flowchart TB
    subgraph OccupationalLevel["Occupation-Level (O*NET)"]
        TS[Task suitability for remote work]
        CI[Coordination intensity]
        TI[Task interdependence]
        FF[Face-to-face interaction need]
        DT[Digital task intensity]
        OA_O[Occupational autonomy/discretion]
    end

    subgraph EmployeeLevel["Employee-Level (NSW Survey)"]
        WS[Work-structure design]
        PF[Preference-fit / location alignment]
        OS[Organizational support]
        AU[Autonomy]
        CO[Collaboration quality]
        WB[Well-being]
    end

    subgraph Outcome["Outcome"]
        SP[Self-reported productivity]
    end

    TS --> WS
    CI --> CO
    CI --> WS
    FF --> WS
    TI --> CO

    WS --> SP
    PF --> SP
    OS --> SP
    AU --> SP
    CO --> SP
    WB --> SP

    TS -. moderates .-> WS
    CI -. moderates .-> WS
    AU -. resource .-> WB
    OS -. resource .-> CO
    WB -. mediates .-> SP
```

**Central proposition:** Self-reported productivity in hybrid systems is highest when **work-structure design** matches **occupational task requirements** and is supported by **coordination quality**, **organizational infrastructure**, **autonomy**, and **well-being**.

---

# 4. Formal Hypotheses (Prompt 9)

All hypotheses are testable with public cross-sectional data. Language uses *associated with* rather than causal claims.

## H1: Preference-Location Fit

**H1.** Greater alignment between actual remote-work intensity and preferred remote-work intensity is **positively associated** with higher self-reported productivity.

- **Operationalization:** `|Remote_Pct - Preferred_Remote_Pct|` (lower = better fit)
- **Test:** Multinomial logit; SHAP on fit variable

## H2: Autonomy as Resource

**H2.** Higher employee autonomy over remote-work amount and scheduling is **positively associated** with higher self-reported productivity.

- **Operationalization:** Autonomy_Amount, Autonomy_Days (2021); proxy items in 2020 if direct measures absent
- **Test:** Main effects in regression and ML models

## H3: Coordination Constraint

**H3.** Lower perceived collaboration quality and higher occupation-level coordination intensity are **negatively associated** with self-reported productivity, especially in high-remote-intensity arrangements.

- **Operationalization:** Collaboration_Remote (NSW); Coordination_Intensity_ONET
- **Test:** Main effect + interaction with Remote_Pct

## H4: Organizational Support as Enabling Infrastructure

**H4.** Higher organizational preparedness, encouragement, and policy fit are **positively associated** with higher self-reported productivity.

- **Operationalization:** Org_Preparedness, Org_Encouraged, Policy_Fit
- **Test:** Construct index + individual item robustness

## H5: Occupational Remote-Work Suitability Moderation

**H5.** Occupation-level remote-work suitability **moderates** the association between remote-work intensity and self-reported productivity, such that high remote intensity is more likely associated with higher productivity when suitability is high.

- **Operationalization:** Remote_Suitability_ONET x Remote_Pct
- **Test:** Interaction term in multinomial logit; SHAP interaction plots

## H6: Coordination Intensity Moderation

**H6.** Occupation-level coordination intensity **weakens** the positive association between remote-work intensity and self-reported productivity.

- **Operationalization:** Coordination_Intensity_ONET x Remote_Pct
- **Test:** Interaction term; compare coefficients across occupation groups

## H7: Well-Being Pathway

**H7.** Employee well-being in remote and in-person settings is **positively associated** with self-reported productivity and partially explains the relationship between work-system design variables and productivity perceptions.

- **Operationalization:** Feel_Better_Remote, Feel_Better_InPerson, Breaks_Remote
- **Test:** Mediation analysis ( cautious interpretation); exclude well-being in robustness model to test proximity bias

---

# 5. Hypothesis-to-Analysis Map

| Hypothesis | Primary test | Secondary test |
|---|---|---|
| H1 | Multinomial logit | SHAP dependence on preference fit |
| H2 | ML + regression | Profile analysis (high-autonomy segment) |
| H3 | Interaction models | SHAP collaboration effects by class |
| H4 | Support index regression | 2020 vs 2021 coefficient comparison |
| H5 | O*NET moderation | Occupation-stratified models |
| H6 | O*NET moderation | SHAP interaction: coordination x remote % |
| H7 | Mediation / sequential models | Model without well-being items |
