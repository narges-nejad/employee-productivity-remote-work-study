#!/usr/bin/env python3
"""Generate publication figures and LaTeX table fragments."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.path import Path as MplPath
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, PathPatch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code"))

from paper_C.revision.cv_config import CV_LABEL, N_REPEATS, N_SPLITS  # noqa: E402
from paper_C.revision.eval_framework import build_sklearn_models, load_xy  # noqa: E402
from paper_C.revision.paths import FIGURES, RESULTS, TABLES, ensure_dirs  # noqa: E402
from shared.productivity_utils import RANDOM_STATE  # noqa: E402
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix
from sklearn.model_selection import train_test_split

sns.set_style("whitegrid")

CALIBRATION_TITLE = "Reliability diagram: Random Forest"
CM_RF_TITLE = "Random Forest (class-weighted)"
CM_KNN_TITLE = "KNN (accuracy leader)"
CM_COMPOSITE_FNAME = "confusion_matrices_composite.png"
SUBMISSION_FIGURES = ROOT / "paper_C_level" / "submission_management_decision" / "figures"
KNN_FIGURE_NOTE = (
    "KNN does not support class weighting in scikit-learn and is shown only "
    "as the accuracy-leading hold-out comparator."
)

# Source-of-truth metadata for figure-label audit
FIGURE_METADATA: dict[str, dict[str, str]] = {
    "class_distribution.png": {
        "title": "Self-reported productivity class distribution (N=1,512)",
        "protocol": "Descriptive sample counts from metrics_summary.json",
    },
    "model_comparison_macro_f1.png": {
        "title": f"Model comparison (macro F1, class-weighted protocol, {CV_LABEL})",
        "protocol": f"class-weighted; macro F1; {CV_LABEL}",
    },
    "model_comparison_balanced_accuracy.png": {
        "title": f"Model comparison (balanced accuracy, class-weighted, {CV_LABEL})",
        "protocol": f"class-weighted; balanced accuracy; {CV_LABEL}",
    },
    "block_ablation_results.png": {
        "title": f"Feature-block ablation ({CV_LABEL})",
        "protocol": CV_LABEL,
    },
    "feature_block_performance.png": {
        "title": f"Feature-block ablation ({CV_LABEL})",
        "protocol": CV_LABEL,
    },
    "permutation_importance_cv.png": {
        "title": f"Permutation importance ({CV_LABEL}, balanced-accuracy scoring)",
        "protocol": f"{CV_LABEL}; balanced-accuracy scoring",
    },
    "shap_bar_best_model.png": {
        "title": "SHAP mean |SHAP| — Random Forest (exploratory, full-sample fit)",
        "protocol": "exploratory; full-sample fit",
    },
    "shap_summary_best_model.png": {
        "title": "SHAP beeswarm — Random Forest (exploratory, full-sample fit)",
        "protocol": "exploratory; full-sample fit",
    },
    "calibration_plot.png": {
        "title": CALIBRATION_TITLE,
        "protocol": f"OOF max-probability confidence; {CV_LABEL}",
    },
    "confusion_matrix_best_balanced_model.png": {
        "title": CM_RF_TITLE,
        "protocol": "70/30 stratified hold-out; class-weighted RF",
    },
    "confusion_matrix_accuracy_leader.png": {
        "title": CM_KNN_TITLE,
        "protocol": "70/30 stratified hold-out; KNN default (no class weights)",
    },
    CM_COMPOSITE_FNAME: {
        "title": "Supplementary 70/30 hold-out confusion matrices",
        "protocol": "70/30 stratified hold-out; RF class-weighted (top); KNN default (bottom)",
    },
    "conceptual_framework.png": {
        "title": (
            "Conceptual framework linking survey predictor blocks, perceived productivity, "
            "and possible construct-overlap/common-method pathway"
        ),
        "protocol": "Predictive/associational paths only; not causal; caption in manuscript",
    },
}


def plot_class_distribution() -> None:
    summary = json.loads((ROOT / "tables" / "paper_C" / "metrics_summary.json").read_text())
    dist = summary["class_distribution"]
    labels = ["Same (0)", "Less (1)", "More (2)"]
    vals = [dist["0"], dist["1"], dist["2"]]
    plt.figure(figsize=(6, 4))
    plt.bar(labels, vals, color=["#4C72B0", "#DD8452", "#55A868"])
    plt.ylabel("Count")
    plt.title(FIGURE_METADATA["class_distribution.png"]["title"])
    for i, v in enumerate(vals):
        plt.text(i, v + 10, f"{100*v/sum(vals):.1f}%", ha="center")
    plt.tight_layout()
    plt.savefig(FIGURES / "class_distribution.png", dpi=150)
    plt.close()


def plot_model_comparison(metric: str, fname: str) -> None:
    ci_path = RESULTS / "model_results_ci.csv"
    if not ci_path.exists():
        return
    meta = FIGURE_METADATA[fname]
    ci = pd.read_csv(ci_path)
    sub = ci[(ci["balancing"] == "class_weighted") & (ci["metric"] == metric)]
    sub = sub.sort_values("mean", ascending=True).tail(12)
    plt.figure(figsize=(9, 6))
    y = np.arange(len(sub))
    plt.barh(y, sub["mean"], xerr=[sub["mean"] - sub["ci_low"], sub["ci_high"] - sub["mean"]], capsize=3)
    plt.yticks(y, sub["model"])
    plt.xlabel(metric.replace("_", " ").title())
    plt.title(meta["title"])
    plt.tight_layout()
    plt.savefig(FIGURES / fname, dpi=150)
    plt.close()


def plot_confusion_matrices() -> None:
    X, y = load_xy()
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.30, random_state=RANDOM_STATE, stratify=y,
    )
    specs = [
        ("Random Forest", "class_weighted", "confusion_matrix_best_balanced_model.png", CM_RF_TITLE),
        ("KNN", "default", "confusion_matrix_accuracy_leader.png", CM_KNN_TITLE),
    ]
    cms: list[tuple[np.ndarray, str, str]] = []
    for name, balancing, fname, title in specs:
        mdl = build_sklearn_models(balancing)[name]
        mdl.fit(X_tr, y_tr)
        pred = mdl.predict(X_te)
        cm = confusion_matrix(y_te, pred, labels=[0, 1, 2])
        cms.append((cm, title, fname))

    vmax = max(int(cm.max()) for cm, _, _ in cms)
    im_kw = {"vmin": 0, "vmax": vmax}

    for cm, title, fname in cms:
        fig, ax = plt.subplots(figsize=(5.5, 4.5))
        disp = ConfusionMatrixDisplay(cm, display_labels=["Same", "Less", "More"])
        disp.plot(ax=ax, cmap="Blues", values_format="d", colorbar=True, im_kw=im_kw)
        ax.set_title(title, fontsize=14, pad=10)
        ax.set_xlabel(ax.get_xlabel(), fontsize=12)
        ax.set_ylabel(ax.get_ylabel(), fontsize=12)
        ax.tick_params(labelsize=12)
        for text in ax.texts:
            text.set_fontsize(13)
        if ax.images:
            cbar = fig.colorbar(ax.images[0], ax=ax, fraction=0.046, pad=0.04)
            cbar.ax.tick_params(labelsize=11)
        fig.tight_layout()
        fig.savefig(FIGURES / fname, dpi=150)
        plt.close(fig)

    fig, axes = plt.subplots(2, 1, figsize=(6.5, 7))
    for ax, (cm, title, _) in zip(axes, cms):
        disp = ConfusionMatrixDisplay(cm, display_labels=["Same", "Less", "More"])
        disp.plot(ax=ax, cmap="Blues", values_format="d", colorbar=False, im_kw=im_kw)
        ax.set_title(title, fontsize=13, pad=8)
        ax.set_xlabel("Predicted label", fontsize=11)
        ax.set_ylabel("True label", fontsize=11)
        ax.tick_params(labelsize=11)
        for text in ax.texts:
            text.set_fontsize(12)
    fig.subplots_adjust(hspace=0.42, right=0.86, top=0.97, bottom=0.06)
    cbar = fig.colorbar(axes[0].images[0], ax=axes, fraction=0.025, pad=0.02)
    cbar.ax.tick_params(labelsize=10)
    fig.savefig(FIGURES / CM_COMPOSITE_FNAME, dpi=150, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def export_submission_tiff(png_path: Path, tiff_path: Path, dpi: int = 300) -> None:
    """Export PNG figure to 300 DPI TIFF for Emerald submission."""
    from PIL import Image

    tiff_path.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(png_path) as img:
        rgb = img.convert("RGB")
        rgb.save(tiff_path, format="TIFF", compression="tiff_lzw", dpi=(dpi, dpi))


def _draw_box(ax, x: float, y: float, w: float, h: float, text: str) -> tuple[float, float, float, float]:
    """Return box bounds (x, y, w, h) after drawing."""
    ax.add_patch(
        FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.06",
            fc="#E8F0FE",
            ec="#333",
            linewidth=1.0,
            zorder=3,
        )
    )
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=9, zorder=4)
    return x, y, w, h


def _arrow_path(ax, points: list[tuple[float, float]], *, color: str = "#555", linestyle: str = "-") -> None:
    """Draw a polyline with an arrowhead on the final segment."""
    if len(points) < 2:
        return
    if len(points) == 2:
        ax.add_patch(
            FancyArrowPatch(
                points[0], points[1],
                arrowstyle="->",
                color=color,
                linewidth=1.2,
                linestyle=linestyle,
                mutation_scale=12,
                zorder=2,
            )
        )
        return
    *body, (x1, y1), (x2, y2) = points
    if body:
        path = MplPath(body + [(x1, y1)], [MplPath.MOVETO] + [MplPath.LINETO] * len(body))
        ax.add_patch(PathPatch(path, facecolor="none", edgecolor=color, linewidth=1.2, linestyle=linestyle, zorder=1))
    ax.add_patch(
        FancyArrowPatch(
            (x1, y1), (x2, y2),
            arrowstyle="->",
            color=color,
            linewidth=1.2,
            linestyle=linestyle,
            mutation_scale=12,
            zorder=2,
        )
    )


CONCEPTUAL_FRAMEWORK_DRAWIO = FIGURES / "conceptual_framework_drawio.png"


def plot_conceptual_framework() -> None:
    """Publish conceptual framework from Draw.io export when available."""
    import shutil

    out = FIGURES / "conceptual_framework.png"
    if CONCEPTUAL_FRAMEWORK_DRAWIO.exists():
        shutil.copy2(CONCEPTUAL_FRAMEWORK_DRAWIO, out)
        return

    # Fallback: matplotlib diagram (legacy)
    fig, ax = plt.subplots(figsize=(11, 5.5))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 5.5)
    ax.axis("off")

    bw, bh = 2.15, 1.05
    ws = _draw_box(ax, 0.3, 4.0, bw, bh, "Work structure\n& time use")
    jc = _draw_box(ax, 0.3, 2.55, bw, bh, "Job context")
    os_ = _draw_box(ax, 0.3, 0.55, bw, bh, "Org. support")
    ac = _draw_box(ax, 3.8, 2.55, bw, bh, "Autonomy &\ncollaboration")
    wb = _draw_box(ax, 3.8, 0.55, bw, bh, "Well-being /\naffect")
    pp = _draw_box(ax, 7.6, 1.85, 2.35, 1.35, "Perceived\nproductivity\n(Same/Less/More)")

    def right(b):
        return b[0] + b[2], b[1] + b[3] / 2

    def left(b):
        return b[0], b[1] + b[3] / 2

    def top(b):
        return b[0] + b[2] / 2, b[1] + b[3]

    def bottom(b):
        return b[0] + b[2] / 2, b[1]

    _arrow_path(ax, [right(jc), left(ac)])
    _arrow_path(ax, [right(os_), left(wb)])
    _arrow_path(ax, [right(ac), (7.6, 2.85)])
    _arrow_path(ax, [right(wb), (7.6, 2.15)])

    ws_r = right(ws)
    pp_t = top(pp)
    route_y = 5.15
    _arrow_path(ax, [
        ws_r,
        (ws_r[0] + 0.15, ws_r[1]),
        (ws_r[0] + 0.15, route_y),
        (pp_t[0], route_y),
        (pp_t[0], pp_t[1] + 0.05),
    ])

    overlap_x = 3.8 + bw / 2
    gap_lo = top(wb)[1] + 0.06
    gap_hi = bottom(ac)[1] - 0.06
    ax.annotate(
        "",
        xy=(overlap_x, gap_lo),
        xytext=(overlap_x, gap_hi),
        arrowprops=dict(arrowstyle="<->", color="#C44", linestyle="--", lw=1.2, mutation_scale=10),
        zorder=2,
    )
    ax.text(
        overlap_x + 0.35,
        (gap_lo + gap_hi) / 2,
        "Construct overlap /\ncommon-method path",
        fontsize=7.5,
        color="#C44",
        ha="left",
        va="center",
        zorder=4,
    )

    plt.tight_layout()
    plt.savefig(out, dpi=150, bbox_inches="tight")
    plt.close()


def plot_calibration() -> None:
    bins_path = RESULTS / "calibration_reliability_bins.csv"
    cal_path = RESULTS / "calibration_metrics.csv"
    if not bins_path.exists():
        print(f"Warning: {bins_path} missing; run 03_calibration.py first.")
        return
    bins = pd.read_csv(bins_path)
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.plot([0, 1], [0, 1], "k--", label="Perfect calibration")
    ax.plot(bins["bin_center"], bins["empirical_accuracy"], "o-", label="Random Forest")
    ax.set_xlabel("Confidence")
    ax.set_ylabel("Accuracy")
    ax.set_title(CALIBRATION_TITLE)
    ax.legend()
    footer_text = None
    if cal_path.exists():
        rf = pd.read_csv(cal_path)
        rf = rf[rf["model"] == "Random Forest"]
        if len(rf):
            r = rf.iloc[0]
            footer_text = f"Brier = {r['brier_score_mean']:.3f}, ECE = {r['ece_mean']:.3f}"
    fig.tight_layout()
    if footer_text:
        fig.subplots_adjust(bottom=0.14)
        fig.text(0.5, 0.03, footer_text, ha="center", fontsize=8)
    fig.savefig(FIGURES / "calibration_plot.png", dpi=150)
    plt.close(fig)


def write_calibration_figure_note() -> None:
    note = (
        "Reliability diagram uses predicted class confidence, defined as the maximum "
        "predicted class probability, and compares it with empirical accuracy within "
        "confidence bins. Model: class-weighted Random Forest; validation: 5×5 repeated "
        "stratified out-of-fold predictions. Brier score and ECE are reported in "
        "`results/calibration_metrics.csv`."
    )
    (RESULTS / "calibration_figure_note.md").write_text(
        "# Calibration Figure Note\n\n" + note + "\n",
        encoding="utf-8",
    )


def _audit_figure(fname: str, meta: dict[str, str]) -> tuple[str, str]:
    title = meta["title"]
    protocol = meta["protocol"]
    checks: list[tuple[str, bool]] = []

    if fname == "calibration_plot.png":
        checks.append(("Short title", title == CALIBRATION_TITLE))
    if fname == "confusion_matrix_accuracy_leader.png":
        checks.append(("KNN not class-weighted", "class-weighted" not in title.lower()))
    if fname == "confusion_matrix_best_balanced_model.png":
        checks.append(("RF hold-out labeled", "hold-out" in title.lower()))
    if "model_comparison" in fname:
        checks.append(("Class-weighted protocol", "class-weighted" in title.lower()))
        checks.append(("5x5 CV label", CV_LABEL.lower() in title.lower() or "5x5" in title.lower()))
    if "block_ablation" in fname or fname == "feature_block_performance.png":
        checks.append(("Repeated CV not 5-fold only", "5-fold" not in title.lower() or "5x5" in title.lower()))
        checks.append(("CV label present", CV_LABEL.lower() in title.lower() or "5x5" in title.lower()))
    if fname == "permutation_importance_cv.png":
        checks.append(("Balanced-accuracy scoring", "balanced-accuracy" in title.lower()))
        checks.append(("CV label present", "5x5" in title.lower()))
    if fname.startswith("shap_"):
        checks.append(("Exploratory label", "exploratory" in title.lower()))
    if fname == "class_distribution.png":
        checks.append(("N=1512", "1,512" in title))
    if fname == "conceptual_framework.png":
        checks.append(("Associational framing", "associational" in protocol.lower() or "associational" in title.lower()))
        checks.append(("No causal claim in title", "causes" not in title.lower() and "causal effect" not in title.lower()))

    exists = (FIGURES / fname).exists()
    checks.append(("File exists", exists))
    status = "PASS" if all(passed for _, passed in checks) else "REVIEW"
    detail = "; ".join(f"{name}: {'ok' if ok else 'FAIL'}" for name, ok in checks)
    return status, detail


def write_figure_label_audit() -> None:
    lines = [
        "# Figure Label Audit",
        "",
        KNN_FIGURE_NOTE,
        "",
        "| Figure | Title / protocol | Status | Checks |",
        "|---|---|---|---|",
    ]
    for fname, meta in FIGURE_METADATA.items():
        status, detail = _audit_figure(fname, meta)
        lines.append(
            f"| `{fname}` | {meta['title']} | **{status}** | {detail} |"
        )
    (RESULTS / "figure_label_audit.md").write_text("\n".join(lines), encoding="utf-8")


def export_latex_tables() -> None:
    TABLES.mkdir(parents=True, exist_ok=True)
    if not (RESULTS / "model_results_ci.csv").exists():
        return
    ci = pd.read_csv(RESULTS / "model_results_ci.csv")
    sub = ci[(ci["balancing"] == "class_weighted") & (ci["metric"] == "macro_f1")]
    sub = sub.sort_values("mean", ascending=False).head(10)
    lines = [
        "% Auto-generated main CV comparison",
        f"% CV protocol: {CV_LABEL}",
        "% Table notes:",
        "% - Main evidence uses 5x5 repeated stratified CV with fixed hyperparameters.",
        "% - Primary ranking metrics: macro F1 and balanced accuracy (not accuracy).",
        "% - Class-weighting applies only to models that support it (see balancing_audit.csv).",
        "% - KNN and MLP are not class-weighted under the default/class_weighted sklearn protocol.",
        "% - Nested CV / hyperparameter tuning was NOT performed.",
        "% - RF, CatBoost, and LightGBM form a leading cluster; CIs overlap; rankings not decisive.",
        "% - Resampling (ROS/RUS/SMOTE/SMOTENC) results are in resampling_comparison_summary.csv.",
        "% - Alternative outcomes and CMV diagnostics are robustness/exploratory checks only.",
        "\\begin{tabular}{lrrrr}",
        "\\toprule",
        "Model & Mean macro F1 & SD & 95\\% CI low & 95\\% CI high \\\\",
        "\\midrule",
    ]
    for _, r in sub.iterrows():
        lines.append(
            f"{r['model'].replace('_', ' ')} & {r['mean']:.3f} & {r['std']:.3f} & "
            f"{r['ci_low']:.3f} & {r['ci_high']:.3f} \\\\"
        )
    lines += ["\\bottomrule", "\\end{tabular}"]
    (TABLES / "table_main_cv_macro_f1.tex").write_text("\n".join(lines))


def write_table_note_audit() -> None:
    tex_path = TABLES / "table_main_cv_macro_f1.tex"
    tex_ok = tex_path.exists()
    tex_text = tex_path.read_text(encoding="utf-8") if tex_ok else ""
    checks = [
        ("Main CV uses 5x5 repeated stratified CV", "5x5 repeated stratified CV" in tex_text),
        ("Macro F1 primary metric stated", "macro F1" in tex_text),
        ("Class-weighting caveat", "Class-weighting applies only" in tex_text),
        ("KNN/MLP not class-weighted noted", "KNN and MLP" in tex_text),
        ("Resampling referenced", "Resampling" in tex_text or (RESULTS / "resampling_comparison_summary.csv").exists()),
        ("Nested CV not claimed", "Nested CV" in tex_text and "NOT performed" in tex_text),
        ("Leading cluster caveat", "leading cluster" in tex_text.lower()),
        ("Alternative outcomes exploratory", "Alternative outcomes" in tex_text or (RESULTS / "alternative_outcome_results.csv").exists()),
        ("CMV exploratory", (RESULTS / "common_method_diagnostics.md").exists()),
        ("Fairness descriptive only", (RESULTS / "fairness_audit_notes.md").exists()),
    ]
    lines = [
        "# Table Note Audit",
        "",
        "## table_main_cv_macro_f1.tex",
        "",
    ]
    all_pass = True
    for label, ok in checks:
        lines.append(f"- [{'x' if ok else ' '}] {label}")
        all_pass = all_pass and ok
    lines += [
        "",
        "## Supplementary tables",
        "",
        f"- [{'x' if (TABLES / 'holdout_legacy_comparability.csv').exists() else ' '}] "
        "holdout_legacy_comparability.csv — hold-out comparability with original paper",
        f"- [{'x' if (RESULTS / 'resampling_comparison_summary.csv').exists() else ' '}] "
        "resampling_comparison_summary.csv — resampling-based protocols labeled separately",
        "",
        f"## Overall: **{'PASS' if all_pass else 'REVIEW'}**",
    ]
    (RESULTS / "table_note_audit.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    ensure_dirs()
    plot_class_distribution()
    plot_model_comparison("macro_f1", "model_comparison_macro_f1.png")
    plot_model_comparison("balanced_accuracy", "model_comparison_balanced_accuracy.png")
    plot_confusion_matrices()
    export_submission_tiff(
        FIGURES / CM_COMPOSITE_FNAME,
        SUBMISSION_FIGURES / "Figure_4.tif",
    )
    plot_conceptual_framework()
    plot_calibration()
    write_calibration_figure_note()
    export_latex_tables()
    write_table_note_audit()
    write_figure_label_audit()
    print(f"Figures saved to {FIGURES}")


if __name__ == "__main__":
    main()
