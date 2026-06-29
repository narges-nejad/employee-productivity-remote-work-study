# Management Decision Section-Flow Polish Log

Date: 2026-06-25  
Target: `paper_C_level/manuscript/paper_management_decision.tex`  
Backup: `paper_management_decision_pre_section_flow_polish.tex` / `.pdf`

## Wording changes

| Location | Before | After |
|----------|--------|-------|
| Introduction (~72) | legacy classifiers | established classifiers |
| §2.1 (~94) | vendor-facing leaderboard rankings | model-ranking claims |
| §2.3 (~108) | …a threshold the present evidence does not meet. | …a threshold that requires stronger evidence than survey classification alone can provide. |
| §4.4 (~256) | These interpretive implications for survey analytics suggest… | For survey analytics, these results suggest… |
| §5.1 (~286) | …should not drive individual return-to-office decisions or employee ranking. | …insufficient for high-stakes individual workforce decisions (§5.4). |

## §3.4 split

**Yes.** Single diagnostics paragraph split into two:
1. Construct-validity analyses, block ablation, permutation importance, SHAP.
2. Calibration metrics and descriptive subgroup audits (caution language unchanged).

## Discussion/Conclusion deduplication

**Yes (incremental on final micro-polish).** §5.1 prohibited-use list replaced with forward reference to §5.4; §5.4 and Conclusion unchanged in boundary substance.

## Figures 4 and 5

**Passed readability check — not regenerated.**

- **Figure 4:** Vertical composite; Same/Less/More labels and cell counts readable; caption retains “Supplementary 70/30 hold-out…”
- **Figure 5:** Reader-facing x-axis labels (Work structure, Job context, Org. support, Autonomy/collaboration, Well-being/affect, All except well-being, Full model); error bars present; caption retains protocol and Source line.

## Compile and verification

- **Compile status:** Success (`latexmk -pdf`, exit 0)
- **Page count:** 18
- **Citations:** No undefined-citation warnings
- **Blind review:** `\blindreviewtrue` preserved
- **Abstract/keywords/classification:** Unchanged
- **Roman tables I–III:** Preserved; Source lines intact
- **Submission synced:** tex, pdf

## Remaining manual submission tasks

1. ScholarOne word-count verification
2. Sync `tables_management_decision.docx` (Table III) if Word tables required
3. Regenerate `paper_management_decision.docx` if Word manuscript required
4. Upload six `.tif` figures separately if ScholarOne requires

## Status

Section-flow polish complete; scientific story unchanged.
