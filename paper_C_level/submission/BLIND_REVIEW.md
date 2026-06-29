<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Blind Review Submission</div>

# 1. Journal policy

Primary C-level targets (IJHRM, Employee Relations, JOEUC) typically use **double-blind** peer review. Submit the blind PDF unless the journal explicitly uses single-blind review.

# 2. Manuscript switch

In `manuscript/paper_C_level.tex`, near the top:

```latex
\newif\ifblindreview
\blindreviewtrue   % submission PDF (default)
% \blindreviewfalse % camera-ready / single-blind only
```

| Mode | `\author{...}` | Data Availability |
|---|---|---|
| `\blindreviewtrue` | `Author information removed for blind review` | Blind-review mirror only (`anonymous.4open.science`); no author-identifying GitHub URLs |
| `\blindreviewfalse` | Full names and affiliations | Same mirror URL; notes public archive with attribution upon acceptance |

Rebuild:

```bash
cd paper_C_level/manuscript && latexmk -pdf paper_C_level.tex
```

# 3. What to upload where

| File | Portal | Notes |
|---|---|---|
| `paper_C_level.pdf` (blind) | Manuscript submission | No author names in PDF metadata when blind mode is on |
| `cover_letter_C_level.txt` | Cover letter (separate) | Full author names and affiliations belong here, not in the blind PDF |
| Anonymized replication bundle | Supplementary / reviewer link | Use `anonymous.4open.science` mirror only until acceptance |

# 4. Before submitting blind PDF

- [ ] `\blindreviewtrue` in `paper_C_level.tex`
- [ ] PDF title page shows placeholder author line only
- [ ] No author names in PDF text or metadata
- [ ] No `github.com/<username>` URLs in the manuscript body
- [ ] Run `bash scripts/package_anonymized_replication.sh && bash scripts/verify_anonymized_bundle.sh` (must pass)
- [ ] Publish mirror: `bash scripts/publish_anonymized_repo.sh` (after `gh auth login`)
- [ ] Data Availability uses descriptive hyperlink text in blind PDF (not a raw URL string)
- [ ] Live mirror at `replication/ANONYMIZED_REPO_URL.txt` loads and shows files (not “Empty repository”)
- [ ] On the live mirror, confirm no author names, GitHub username, institution, emails, or identifying README/history
- [ ] Git commit metadata on the published bundle uses `Anonymous Submission <anonymous@noreply.local>`
