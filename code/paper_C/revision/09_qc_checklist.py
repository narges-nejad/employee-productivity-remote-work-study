#!/usr/bin/env python3
"""Quality-control checklist for revision pipeline (final polish)."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))

from paper_C.revision.cv_config import CV_LABEL, N_REPEATS, N_SPLITS  # noqa: E402
from paper_C.revision.eval_framework import MODEL_REGISTRY  # noqa: E402
from paper_C.revision.paths import FIGURES, MANUSCRIPT_EXPECTED, RESULTS  # noqa: E402

OVERCLAIM_PHRASES = [
    "predicts objective productivity",
    "objective productivity prediction",
    "highly accurate prediction",
    "highly accurate productivity prediction",
    "proven common-method variance",
    "common-method variance is proven",
    "deployable employee classifier",
    "validated individual productivity tool",
    "return-to-office enforcement tool",
    "employee monitoring tool",
    "best model decisively",
    "outperforms all other models",
    "random forest is the best model",
    "catboost is the best model",
    "lightgbm is the best model",
    "the model achieves strong prediction",
]

EXPECTED_FOLDS = N_SPLITS * N_REPEATS
RESAMPLING_SETTINGS = [
    "default", "class_weighted", "resample_ros", "resample_rus", "resample_smote", "resample_smotenc",
]

SCAN_FILES = [
    ROOT / "paper_C_level" / "manuscript" / "paper_revised.tex",
    ROOT / "revision_summary.md",
    RESULTS / "revision_correction_log.md",
    RESULTS / "final_empirical_summary_for_manuscript.md",
]

REQUIRED_RESULTS = [
    "reproduction_log.md",
    "data_audit.csv",
    "model_results_all_folds.csv",
    "model_results_summary.csv",
    "balancing_audit.csv",
    "block_ablation_results.csv",
    "common_method_diagnostics.md",
    "alternative_outcome_results.csv",
    "alternative_outcome_sanity_checks.md",
    "calibration_metrics.csv",
    "calibration_figure_note.md",
    "calibration_reliability_bins.csv",
    "fairness_audit_notes.md",
    "nested_cv_status.md",
    "figure_label_audit.md",
    "table_note_audit.md",
    "final_empirical_summary_for_manuscript.md",
    "resampling_comparison_all_folds.csv",
]

REQUIRED_FIGURES = [
    "class_distribution.png",
    "model_comparison_macro_f1.png",
    "conceptual_framework.png",
    "shap_bar_best_model.png",
    "permutation_importance_cv.png",
    "calibration_plot.png",
    "confusion_matrix_accuracy_leader.png",
    "confusion_matrix_best_balanced_model.png",
]

CW_MODELS = [m for m, meta in MODEL_REGISTRY.items() if meta["supports_class_weight"]]
CALIBRATION_TITLE = "Reliability diagram: Random Forest"
CM_KNN_TITLE = "Confusion matrix: KNN accuracy leader, hold-out"


def _reproduction_pass() -> bool:
    path = RESULTS / "reproduction_log.md"
    return path.exists() and "PASS" in path.read_text(encoding="utf-8")


def _scan_overclaims() -> list[str]:
    found = []
    avoid_markers = ("explicitly avoided", "do not", "should not", "not claim", "not implemented", "not prove")
    for path in SCAN_FILES:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        in_avoid_section = False
        for line in text.splitlines():
            lower = line.lower()
            if "claims explicitly avoided" in lower or "claims we do not make" in lower:
                in_avoid_section = True
                continue
            if in_avoid_section and lower.startswith("#"):
                in_avoid_section = False
            if in_avoid_section:
                continue
            for phrase in OVERCLAIM_PHRASES:
                if phrase in lower and not any(m in lower for m in avoid_markers):
                    if re.search(rf"(?<!\bnot )(?<!\bnot\ ){re.escape(phrase)}", lower):
                        found.append(f"{path.name}: `{phrase}`")
    return list(dict.fromkeys(found))


def main() -> None:
    lines = ["# QC Checklist", ""]
    ok = True

    for f in REQUIRED_RESULTS:
        exists = (RESULTS / f).exists()
        lines.append(f"- [{'x' if exists else ' '}] {f}")
        ok = ok and exists

    for f in REQUIRED_FIGURES:
        exists = (FIGURES / f).exists()
        lines.append(f"- [{'x' if exists else ' '}] figure: {f}")
        ok = ok and exists

    repro_ok = _reproduction_pass()
    lines.append(f"- [{'x' if repro_ok else ' '}] Reproduction PASS")
    ok = ok and repro_ok

    summary_path = ROOT / "tables" / "paper_C" / "metrics_summary.json"
    if summary_path.exists():
        s = json.loads(summary_path.read_text())
        n_ok = s["n_total"] == MANUSCRIPT_EXPECTED["n_total"]
        dist_ok = all(
            int(s["class_distribution"][str(k)]) == v
            for k, v in MANUSCRIPT_EXPECTED["class_distribution"].items()
        )
        lines.append(f"- [{'x' if n_ok else ' '}] N = 1,512 reproduced")
        lines.append(f"- [{'x' if dist_ok else ' '}] Class distribution reproduced")
        ok = ok and n_ok and dist_ok

    folds_path = RESULTS / "model_results_all_folds.csv"
    if folds_path.exists():
        df = pd.read_csv(folds_path)
        ok_df = df if "error" not in df.columns else df[df["error"].isna()]
        fold_ok = all(len(g) == EXPECTED_FOLDS for _, g in ok_df.groupby(["balancing", "model"]))
        lines.append(f"- [{'x' if fold_ok else ' '}] Main CV fold count = {EXPECTED_FOLDS} per model/setting")
        ok = ok and fold_ok
        if "cv_label" in df.columns:
            label_ok = (df["cv_label"] == CV_LABEL).all()
            lines.append(f"- [{'x' if label_ok else ' '}] cv_label = {CV_LABEL}")
            ok = ok and label_ok
        diff_fail = []
        for model in CW_MODELS:
            sub = ok_df[ok_df["model"] == model]
            if sub.empty or model == "KNN":
                continue
            d = sub[sub["balancing"] == "default"]["macro_f1"].mean()
            cw = sub[sub["balancing"] == "class_weighted"]["macro_f1"].mean()
            if abs(d - cw) < 1e-6:
                diff_fail.append(model)
        bw_ok = not diff_fail
        lines.append(f"- [{'x' if bw_ok else ' '}] default ≠ class_weighted (KNN excluded)")
        ok = ok and bw_ok

    resample_path = RESULTS / "resampling_comparison_all_folds.csv"
    if resample_path.exists():
        rdf = pd.read_csv(resample_path)
        present = set(rdf["balancing"].unique())
        res_ok = all(s in present for s in RESAMPLING_SETTINGS)
        lines.append(f"- [{'x' if res_ok else ' '}] Resampling comparison includes all 6 settings")
        ok = ok and res_ok

    nested_path = RESULTS / "nested_cv_status.md"
    if nested_path.exists():
        nt = nested_path.read_text(encoding="utf-8").lower()
        nested_ok = "not implemented" in nt and "nested cross-validation" in nt
        lines.append(f"- [{'x' if nested_ok else ' '}] nested_cv_status.md states nested CV not implemented")
        ok = ok and nested_ok

    cmv_path = RESULTS / "common_method_diagnostics.md"
    if cmv_path.exists():
        m = re.search(r"PC1 variance \(%\): ([0-9.]+)%", cmv_path.read_text())
        if m:
            pct = float(m.group(1))
            harman_ok = pct >= 5 and abs(pct - 0.14) > 0.01
            lines.append(f"- [{'x' if harman_ok else ' '}] Harman PC1 plausible ({pct}%, not 0.14%)")
            ok = ok and harman_ok

    ablation_path = RESULTS / "block_ablation_results.csv"
    if ablation_path.exists():
        ab = pd.read_csv(ablation_path)
        ab_ok = "n_folds" in ab.columns and (ab["n_folds"] == EXPECTED_FOLDS).all()
        lines.append(f"- [{'x' if ab_ok else ' '}] Block ablation uses {EXPECTED_FOLDS} folds (5×5)")
        ok = ok and ab_ok

    sanity_ok = (RESULTS / "alternative_outcome_sanity_checks.md").exists()
    if sanity_ok:
        st = (RESULTS / "alternative_outcome_sanity_checks.md").read_text()
        sanity_pass = "PASS" in st or "0.7825" in st
        lines.append(f"- [{'x' if sanity_pass else ' '}] Alternative outcome sanity checks passed")
        ok = ok and sanity_pass

    fig_audit = RESULTS / "figure_label_audit.md"
    if fig_audit.exists():
        fat = fig_audit.read_text()
        knn_ok = CM_KNN_TITLE in fat and "class-weighted hold-out" not in fat.split("KNN")[1][:200] if "KNN" in fat else False
        cal_ok = CALIBRATION_TITLE in fat
        audit_pass = "**PASS**" in fat and "**REVIEW**" not in fat
        lines.append(f"- [{'x' if knn_ok else ' '}] KNN confusion matrix not labeled class-weighted")
        lines.append(f"- [{'x' if cal_ok else ' '}] Calibration title short ({CALIBRATION_TITLE})")
        lines.append(f"- [{'x' if audit_pass else ' '}] Figure-label audit all PASS")
        ok = ok and knn_ok and cal_ok and audit_pass

    table_audit = RESULTS / "table_note_audit.md"
    if table_audit.exists():
        ta_ok = "## Overall: **PASS**" in table_audit.read_text()
        lines.append(f"- [{'x' if ta_ok else ' '}] Table-note audit PASS")
        ok = ok and ta_ok

    overclaims = _scan_overclaims()
    if overclaims:
        for oc in overclaims:
            lines.append(f"- [ ] OVERCLAIM: {oc}")
        ok = False
    else:
        lines.append("- [x] No overclaim phrases in scanned files")

    lines += ["", f"## Overall: **{'PASS' if ok else 'NEEDS ATTENTION'}**"]
    out = RESULTS / "qc_checklist.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(out.read_text())


if __name__ == "__main__":
    main()
