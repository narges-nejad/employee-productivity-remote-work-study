<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">C-Level Submission Checklist</div>

Use this checklist before submitting the C-level paper. Mark each item when complete.

# Manuscript Framing

- [ ] Remove all “practicum,” “my experience,” and first-person motivation language
- [ ] Use “self-reported productivity” or “perceived productivity” consistently
- [ ] Replace causal verbs (influence, cause, increase) with associative language
- [ ] Position contribution as applied, modest, and transparent
- [ ] Add positioning paragraph to cover letter (see `journal_positioning.md`)

# Abstract and Introduction

- [ ] Abstract ? 250 words; includes problem, data, methods, moderate results, implications
- [ ] Introduction follows 5-part structure (normalization ? assumptions ? predictive need ? study ? modest contribution)
- [ ] Research objective and RQ1–RQ3 aligned with analysis

# Literature Review

- [ ] Three subsections: remote/hybrid productivity; HR analytics/ML; gap and contribution
- [ ] Gap stated narrowly (no overstatement)
- [ ] Transitions between subsections smoothed

# Data and Methods

- [ ] Data.NSW / NSW Government dataset named and cited
- [ ] 2021 wave only; rationale for excluding 2020 stated
- [ ] Sample size = 1,512 (fix “109 responses” error)
- [ ] DV section clarifies three-class self-reported measure and limitations
- [ ] Variable table grouped by construct (16 predictors, not 17)
- [ ] Methodology covers cleaning, split, stratification, preprocessing, CV, imbalance
- [ ] Model-selection rule stated before results

# Results and Metrics

- [ ] **TODO:** Export balanced accuracy, macro recall, macro F1 for hold-out set from code
- [ ] **TODO:** Add confusion matrices for KNN and Gradient Boosting
- [ ] **TODO:** Report majority-class baseline accuracy
- [ ] Model-selection narrative: KNN (hold-out accuracy), RF (macro precision/F1), GB (CV accuracy/stability)
- [ ] MAE/MSE moved to appendix only
- [ ] Figure/table numbering sequential; all referenced before appearance

# Discussion, Limitations, Conclusion

- [ ] Discussion emphasizes moderate performance and cautious HR use
- [ ] Limitations expanded (7 items minimum)
- [ ] Conclusion modest; future directions specified
- [ ] No “effectively predicted” or equivalent overclaims

# LaTeX and Front Matter

- [ ] Manuscript compiles without external paths (`paper_C_level.tex` inlines all `\usepackage{...}`; no `\input{../../latex/preamble.tex}`)
- [ ] Double-blind PDF built with `\blindreviewtrue` (see `paper_C_level/submission/BLIND_REVIEW.md`); author names only in cover letter
- [ ] Add formal Data.NSW dataset citation
- [ ] Reference formatting consistent (APA or journal style)
- [ ] Author affiliations and ORCID if required
- [ ] Keywords updated

# Reproducibility

- [ ] Code moved from Colab notebook to `code/paper_C/` scripts
- [ ] `requirements.txt` or `environment.yml` added
- [ ] Random seed (`42`) documented
- [ ] Data availability statement in manuscript (anonymized repository URL)
- [ ] `bash scripts/verify_anonymized_bundle.sh` passes on the replication bundle
- [ ] Anonymized mirror live at `ANONYMIZED_REPO_URL.txt` (`bash scripts/publish_anonymized_repo.sh` after `gh auth login`); mirror page shows files and no author-identifying metadata
- [ ] Data Availability in `paper_C_level.tex` shows `\AnonRepoURL` (no `REPLACE-WITH` placeholder); PDF rebuilt
- [ ] `bash scripts/reproduce_paper_C.sh` runs end-to-end on a clean environment
- [ ] README in `paper_C_level/replication/` with reproduction steps

# Grammar and Style

- [ ] Line-by-line academic edit completed on revised manuscript
- [ ] Section 4 title changed from “Results of the Practicum” to “Results”
- [ ] Spell-check: New South Wales (not “New Wales”)
- [ ] Tense consistent (past for methods/results; present for general claims)

# Go / No-Go Rule

**GO** if all of the following are true:

1. No practicum/personal/overclaiming language remains
2. Sample size, variable count, and class coding match code
3. Hold-out and CV metrics reported with explicit model-selection rule
4. Balanced metrics and confusion matrices complete (or TODO items resolved)
5. MAE/MSE only in appendix
6. Limitations and data citation complete
7. Reproducibility package runs end-to-end on a clean environment

**NO-GO** if any of the following persist:

- Accuracy reported without imbalance context
- Causal claims about remote work productivity
- Model winner stated without criterion
- “109 responses” or other data errors
- Main text still relies on MAE/MSE as primary metrics
