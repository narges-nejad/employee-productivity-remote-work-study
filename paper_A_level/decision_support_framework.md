<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Decision-Support Framework for Hybrid Work-System Design</div>

# 1. Framework Overview (Prompt 11)

This framework translates empirical findings into **operational decision support** for managers, operations leaders, and HR/technology decision-makers. It is not a predictive black box; it is a **diagnose--match--design--monitor** cycle grounded in socio-technical work-system theory.

```mermaid
flowchart LR
    A[1. Diagnose work-system profile] --> B[2. Identify productivity constraints]
    B --> C[3. Match interventions to constraints]
    C --> D[4. Recommend hybrid design choices]
    D --> E[5. Monitor outcomes over time]
    E --> A
```

---

# 2. Stage 1: Diagnose Work-System Profile

**Inputs:** Employee survey indicators + occupation-level O*NET enrichment + optional ML/profile assignment

**Diagnostic dimensions:**

| Dimension | Low-alignment signal |
|---|---|
| Preference fit | Large gap between actual and preferred remote % |
| Policy fit | Low policy-fit score + high mandated onsite days |
| Coordination | High coordination intensity + low collaboration quality |
| Autonomy | Low schedule/location discretion |
| Occupational fit | High remote intensity in low remote-suitability occupation |
| Well-being | Negative remote well-being differential |

**Output:** Assigned profile (from LPA/cluster) + constraint flags (from SHAP top drivers)

---

# 3. Stage 2: Identify Productivity Constraints (Interpretable ML)

Use SHAP and regression results to rank constraints for the individual/team/occupation group:

1. **Location-intensity misalignment** (remote % vs suitability/coordination)
2. **Coordination breakdown** (collaboration quality, interdependence mismatch)
3. **Policy friction** (policy fit, preparedness, encouragement gaps)
4. **Autonomy deficit** (low discretion under hybrid demands)
5. **Well-being drag** (negative affect/energy in current arrangement)

**Output:** Ranked constraint list with predicted association to lower self-reported productivity class

---

# 4. Stage 3: Match Interventions to Constraints

| Diagnosed constraint | Example intervention | Work-system component |
|---|---|---|
| Low autonomy + high remote preference | Increase schedule discretion; pilot choice-based hybrid schedules | Social subsystem |
| High coordination intensity + low collaboration quality | Redesign meeting cadence; synchronous core hours; collaboration playbook | Technical + social subsystems |
| Poor policy fit + high remote intensity | Revise remote-work policy; clarify eligibility and expectations | Organizational support |
| Low remote suitability + high remote intensity | Shift to structured hybrid or onsite-supported roles; task redesign | Task subsystem |
| Low organizational preparedness | Upgrade digital infrastructure; manager training; IT/support investment | Technical subsystem |
| Well-being-enhanced remote but coordination strain | Preserve flexibility while adding intentional in-person collaboration points | Human + social subsystems |

---

# 5. Stage 4: Recommend Hybrid-Work Design Choices

**Design levers (operations-facing):**

1. **Remote/hybrid intensity target** (by occupation and task profile)
2. **Core collaboration windows** (when onsite/synchronous work is required)
3. **Autonomy rules** (what employees can choose vs. what is standardized)
4. **Policy architecture** (eligibility, fairness, manager discretion boundaries)
5. **Technology and workspace investments** (based on preparedness gaps)

**Decision rule format (for Table 6):**

```
IF coordination_intensity_onet is HIGH
   AND collaboration_remote is LOW
   AND remote_pct is HIGH
THEN recommend structured hybrid with defined sync periods
     AND coordination routine redesign
     AND do NOT expand full remote intensity
```

Additional rules:

| Condition | Recommendation |
|---|---|
| Low autonomy + high remote preference | Increase schedule discretion within team norms |
| High coordination + low collaboration | Redesign coordination routines; add sync core hours |
| Poor policy fit + high remote intensity | Revise remote-work policy and manager guidance |
| Low remote suitability + high remote intensity | Consider hybrid/onsite support or task redesign |
| High preference fit + high support + high suitability | Maintain or cautiously expand hybrid flexibility |

---

# 6. Stage 5: Monitor Outcomes Over Time

**Monitoring indicators (not causal proof):**

- Self-reported productivity class distribution (team/occupation level)
- Preference-fit and policy-fit trends
- Collaboration quality and coordination friction indicators
- Well-being and engagement proxies
- Re-estimate profiles/SHAP drivers after policy changes

**Cadence:** Quarterly pulse survey aligned with NSW construct groups where feasible.

---

# 7. Figure 5 Content (Decision-Support Framework)

Visual layout:

- Center: hybrid work-system (task, technology, people, location)
- Left: diagnostic inputs (survey + O*NET + profile)
- Right: intervention menu mapped to constraint types
- Bottom: monitor loop with example KPIs

Suitable for operations/technology management audience.
