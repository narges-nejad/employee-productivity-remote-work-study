#!/usr/bin/env python3
"""Final polish: manuscript-safe empirical summary and documentation updates."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))

from paper_C.revision.cv_config import CV_LABEL, N_REPEATS, N_SPLITS  # noqa: E402
from paper_C.revision.paths import MANUSCRIPT_EXPECTED, RESULTS, ensure_dirs  # noqa: E402

LEADING_CLUSTER_PARAGRAPH = (
    "Random Forest, CatBoost, and LightGBM form a leading cluster with very similar "
    "class-balanced performance. Random Forest has the highest mean macro F1 under the "
    "class-weighted 5×5 repeated-CV protocol, while CatBoost and LightGBM are nearly "
    "tied on balanced accuracy. Because confidence intervals overlap, model rankings "
    "should not be interpreted as decisive."
)

NESTED_CV_STATEMENT = (
    "Nested cross-validation was not implemented in this correction pass. The main "
    "benchmark uses 5×5 repeated stratified cross-validation with fixed/limited model "
    "specifications. Therefore, the results should be interpreted as a robust benchmark "
    "of class-balanced separability under transparent model settings, not as optimized "
    "leaderboard performance. No manuscript claim should state that nested CV or full "
    "hyperparameter tuning was used."
)

RESPONSIBLE_OBJECTIVE = (
    "The objective is not leaderboard optimization but responsible evaluation of "
    "separability, class imbalance, and construct validity in employee-survey data."
)


def _ci_row(ci: pd.DataFrame, model: str, metric: str) -> pd.Series | None:
    sub = ci[(ci["balancing"] == "class_weighted") & (ci["model"] == model) & (ci["metric"] == metric)]
    return sub.iloc[0] if len(sub) else None


def _read_cramers_v() -> str:
    path = RESULTS / "common_method_diagnostics.md"
    if not path.exists():
        return "N/A"
    m = re.search(r"Cramér's V: \*\*([0-9.]+)\*\*", path.read_text())
    return m.group(1) if m else "N/A"


def _read_pc1() -> str:
    path = RESULTS / "common_method_diagnostics.md"
    if not path.exists():
        return "N/A"
    m = re.search(r"PC1 variance \(%\): ([0-9.]+)%", path.read_text())
    return m.group(1) if m else "N/A"


def write_final_empirical_summary() -> None:
    ci = pd.read_csv(RESULTS / "model_results_ci.csv")
    cal = pd.read_csv(RESULTS / "calibration_metrics.csv")
    perm = pd.read_csv(RESULTS / "permutation_importance_cv.csv")
    ablation = pd.read_csv(RESULTS / "block_ablation_results.csv")
    summary_json = json.loads((ROOT / "tables" / "paper_C" / "metrics_summary.json").read_text())

    rf_f1 = _ci_row(ci, "Random Forest", "macro_f1")
    cb_f1 = _ci_row(ci, "CatBoost", "macro_f1")
    lgb_f1 = _ci_row(ci, "LightGBM", "macro_f1")
    rf_cal = cal[cal["model"] == "Random Forest"].iloc[0] if len(cal[cal["model"] == "Random Forest"]) else None
    top_perm = perm.iloc[0]["predictor"] if len(perm) else "N/A"
    wellbeing = ablation[ablation["block"] == "wellbeing"].iloc[0]
    full = ablation[ablation["block"] == "full_16"].iloc[0]
    no_wb = ablation[ablation["block"] == "all_except_wellbeing"].iloc[0]

    dist = summary_json["class_distribution"]
    maj_acc = summary_json.get("majority_baseline_accuracy_holdout", 0.639)

    lines = [
        "# Final Empirical Summary for Manuscript",
        "",
        "Auto-generated from corrected pipeline outputs. Use careful wording; do not overclaim.",
        "",
        "## 1. Original reproduction",
        "",
        f"- N = {MANUSCRIPT_EXPECTED['n_total']:,}",
        f"- Class distribution: Same = {dist['0']}, Less = {dist['1']}, More = {dist['2']}",
        f"- Majority class share ≈ {100 * dist['2'] / MANUSCRIPT_EXPECTED['n_total']:.1f}% "
        f"(majority baseline accuracy ≈ {maj_acc:.1%} on hold-out)",
        "- Original hold-out results reproduced — see `results/reproduction_log.md` (**PASS**)",
        "",
        "## 2. Main benchmark",
        "",
        f"- Validation: **{CV_LABEL}** ({N_SPLITS} folds × {N_REPEATS} repeats)",
        "- Main metrics: **macro F1** and **balanced accuracy** (not accuracy alone)",
        f"- {LEADING_CLUSTER_PARAGRAPH}",
        "",
    ]
    if rf_f1 is not None and cb_f1 is not None and lgb_f1 is not None:
        lines += [
            "Leading-cluster metrics (class-weighted, 95% CI):",
            "",
            f"- Random Forest macro F1: {rf_f1['mean']:.3f} [{rf_f1['ci_low']:.3f}, {rf_f1['ci_high']:.3f}]",
            f"- CatBoost macro F1: {cb_f1['mean']:.3f} [{cb_f1['ci_low']:.3f}, {cb_f1['ci_high']:.3f}]",
            f"- LightGBM macro F1: {lgb_f1['mean']:.3f} [{lgb_f1['ci_low']:.3f}, {lgb_f1['ci_high']:.3f}]",
            "",
            "- Performance remains **modest**, especially for individual-level use",
            "",
        ]

    lines += [
        "## 3. Class imbalance",
        "",
        "- Accuracy alone is misleading (KNN leads on accuracy but not macro F1)",
        "- Majority baseline remains important for interpretation",
        "- Minority classes (Same, Less) remain harder to classify",
        "",
        "## 4. Feature-block and interpretability",
        "",
        f"- Well-being/affective block alone: macro F1 **{wellbeing['macro_f1_mean']:.3f}** "
        f"(strongest individual block)",
        f"- Full model: macro F1 **{full['macro_f1_mean']:.3f}** vs all-except-well-being "
        f"**{no_wb['macro_f1_mean']:.3f}**",
        f"- `{top_perm}` is the dominant feature in permutation importance",
        "- SHAP (exploratory, full-sample fit) corroborates affective-item dominance",
        "- Workplace-structure and organizational-support blocks add limited separable signal "
        "compared with affective items",
        "",
        "## 5. Common-method / construct overlap",
        "",
        f"- Cramér's V (Feel_Better_Remote × productivity class) = **{_read_cramers_v()}**",
        f"- PCA/Harman-style PC1 variance = **{_read_pc1()}%**",
        "- Marker variables show weaker associations than affective items",
        "- Results are **consistent with** construct overlap and possible common-method variance; "
        "**do not prove CMV**",
        "",
        "## 6. Resampling",
        "",
        "- ROS, RUS, SMOTE, SMOTENC, and class-weighted protocols were compared",
        "- Resampling did not fundamentally change the conclusion of modest separability",
        "- Stronger/balanced models do not eliminate limited class-balanced performance",
        "",
        "## 7. Alternative outcomes",
        "",
        "- Ordinal, signed-score regression, and binary outcomes checked as robustness only",
        "- Do not turn the survey into an objective productivity measure",
        "",
        "## 8. Calibration",
        "",
    ]
    if rf_cal is not None:
        lines.append(
            f"- Random Forest Brier = **{rf_cal['brier_score_mean']:.3f}**, "
            f"ECE = **{rf_cal['ece_mean']:.3f}** ({CV_LABEL} OOF)"
        )
    lines += [
        "- Calibration is diagnostic, not evidence of deployment readiness",
        "",
        "## 9. Fairness / subgroup audit",
        "",
        "- Descriptive hold-out audit only (`results/fairness_audit_notes.md`)",
        "- Not sufficient for deployment validation",
        "- Supports responsible-use caution",
        "",
        "## 10. Nested CV",
        "",
        NESTED_CV_STATEMENT,
        "",
        "## 11. Responsible-use conclusion",
        "",
        "- Models should **not** be used for individual employee evaluation",
        "- Models should **not** be used for return-to-office enforcement",
        "- Models should **not** be used for surveillance or punitive HR monitoring",
        "- Appropriate use: aggregate survey auditing, measurement evaluation, and "
        "responsible people-analytics reporting",
        "",
        RESPONSIBLE_OBJECTIVE,
        "",
    ]
    (RESULTS / "final_empirical_summary_for_manuscript.md").write_text(
        "\n".join(lines), encoding="utf-8"
    )


def write_nested_cv_status() -> None:
    content = f"""# Nested Cross-Validation Status

{NESTED_CV_STATEMENT}

## Rationale

1. **Scope:** Correction pass focused on balancing integrity, resampling comparison, and reporting accuracy.
2. **Runtime:** Nested CV would multiply compute cost across 14+ models and multiple balancing protocols.
3. **Original paper:** Fixed/default hyperparameters with stratified CV; revision extends to repeated 5×5 CV under the same fixed-parameter policy.

## What we report instead

- **Primary evidence:** {CV_LABEL} with fixed hyperparameters (`cv_config.py`).
- **Balancing protocols:** Separate `default` vs `class_weighted`, plus resampling comparison.
- **Hold-out comparability:** Legacy 70/30 hold-out aligned with original paper.

## Claims we do not make

- Nested-CV-optimized or tuning-selected performance
- Best achievable performance for each model family
- Upper-bound leaderboard scores

## Evaluation objective

{RESPONSIBLE_OBJECTIVE}
"""
    (RESULTS / "nested_cv_status.md").write_text(content, encoding="utf-8")


def update_revision_summary() -> None:
    ci = pd.read_csv(RESULTS / "model_results_ci.csv")
    rf = _ci_row(ci, "Random Forest", "macro_f1")
    cb = _ci_row(ci, "CatBoost", "macro_f1")
    lgb = _ci_row(ci, "LightGBM", "macro_f1")

    metrics_block = ""
    if rf is not None and cb is not None and lgb is not None:
        metrics_block = f"""
| Leading cluster (class-weighted, macro F1) | RF {rf['mean']:.3f}; CatBoost {cb['mean']:.3f}; LightGBM {lgb['mean']:.3f} |
| CI overlap | Yes — rankings not decisive |
"""

    content = f"""# Revision Summary — Responsible People-Analytics Paper Upgrade

## Final polish (latest)

Publication-ready figure labels, interpretation safeguards, and manuscript-safe summary added.

- Calibration plot aligned to 5×5 OOF bins; short title
- KNN confusion matrix no longer labeled class-weighted
- Leading-cluster language (RF, CatBoost, LightGBM) — not decisive winner
- Nested CV exclusion documented clearly
- See `results/final_empirical_summary_for_manuscript.md`

## Correction pass

The empirical pipeline underwent a **correction pass** to fix balancing bugs, align CV labels to true 5×5 repeated stratified CV, complete resampling comparison, and improve diagnostics/reporting.

### Key fixes
- **`default` vs `class_weighted`:** True default (no class weights) now distinct from class-weighted protocol
- **CV protocol:** Centralized in `cv_config.py` (5 folds × 5 repeats)
- **Harman/PCA:** PC1 variance from `explained_variance_ratio_` (25.35%)
- **Block ablation:** Aligned to 5×5 CV with bootstrap CIs
- **Nested CV:** Not implemented — see `results/nested_cv_status.md`

### Interpretation (main benchmark)

{LEADING_CLUSTER_PARAGRAPH}

{NESTED_CV_STATEMENT}

{RESPONSIBLE_OBJECTIVE}

## Key empirical findings

| Finding | Result |
|---------|--------|
| Original paper reproduced | **PASS** (`results/reproduction_log.md`) |
| Main CV protocol | **{CV_LABEL}** |
| Model comparison | Leading cluster (RF, CatBoost, LightGBM); overlapping CIs |
| Nested hyperparameter CV | **Not implemented** |
| Feel-better-remote × class | Cramér's **V ≈ 0.325** |
| Resampling | Full ROS/RUS/SMOTE/SMOTENC grid — modest separability unchanged |
{metrics_block}
## Claims now supported
- Modest class-balanced separability under responsible metrics
- Leading cluster of tabular models with overlapping performance
- Affective/well-being items dominate structural workplace signal
- Construct overlap **consistent with** (not proven) common-method variance

## Claims explicitly avoided
- Objective productivity prediction
- Deployable individual-level HR classification
- Proven common-method variance
- Nested-CV-optimized or decisively best model claims

## Manuscript status

**No manuscript rewrite in polish pass.** Use `results/final_empirical_summary_for_manuscript.md` for the next rewrite.

## Reproduce

```bash
bash scripts/reproduce_paper_C_revision.sh
```
"""
    (ROOT / "revision_summary.md").write_text(content, encoding="utf-8")


def update_revision_correction_log() -> None:
    ci = pd.read_csv(RESULTS / "model_results_ci.csv")
    rf = _ci_row(ci, "Random Forest", "macro_f1")
    cb = _ci_row(ci, "CatBoost", "macro_f1")
    lgb = _ci_row(ci, "LightGBM", "macro_f1")

    cluster_table = ""
    if rf is not None:
        cluster_table = f"""
## Key corrected metrics (class-weighted, 5×5 CV)

| Model | Macro F1 (mean) | 95% CI |
|-------|----------------:|--------|
| Random Forest | {rf['mean']:.3f} | [{rf['ci_low']:.3f}, {rf['ci_high']:.3f}] |
| CatBoost | {cb['mean']:.3f} | [{cb['ci_low']:.3f}, {cb['ci_high']:.3f}] |
| LightGBM | {lgb['mean']:.3f} | [{lgb['ci_low']:.3f}, {lgb['ci_high']:.3f}] |

{LEADING_CLUSTER_PARAGRAPH}

Resampling comparison: SMOTE/CatBoost and class-weighted RF are in a similar range; resampling did not fundamentally change the modest-separability conclusion.
"""

    content = f"""# Revision Correction Log

Empirical pipeline correction pass — completed before manuscript rewrite.

## Final polish pass

- Calibration figure: OOF-based reliability diagram, short title
- KNN confusion matrix: not labeled class-weighted
- Figure/table label audits with PASS/REVIEW checks
- Manuscript-safe summary: `results/final_empirical_summary_for_manuscript.md`

## Nested CV

{NESTED_CV_STATEMENT}

## 1. Phase 1 backup

- Output: `results/pre_correction_backup/`

## 2. Original reproduction

- **Status: PASS** — N = 1,512; classes 330 / 216 / 966

## 3. Default vs class-weighted bug (fixed)

- RF macro F1: default 0.444 vs class-weighted 0.522 (5×5 CV)

## 4. CV protocol (5×5)

- `cv_config.py`: {CV_LABEL}

## 5. Resampling comparison

- Settings: default, class_weighted, ROS, RUS, SMOTE, SMOTENC
- Conclusion unchanged: modest separability

## 6–10. Diagnostics, SHAP, calibration, fairness, QC

- Harman PC1: 25.35%
- Block ablation: 5×5 with CIs
- Calibration: Brier/ECE from 5×5 OOF
{cluster_table}
## Manuscript status

**No edits to `paper_revised.tex`.** Next step: rewrite using corrected outputs.

## Reproduce

```bash
bash scripts/reproduce_paper_C_revision.sh
```
"""
    (RESULTS / "revision_correction_log.md").write_text(content, encoding="utf-8")


def main() -> None:
    ensure_dirs()
    write_nested_cv_status()
    write_final_empirical_summary()
    update_revision_summary()
    update_revision_correction_log()
    print("Final polish documentation written.")


if __name__ == "__main__":
    main()
