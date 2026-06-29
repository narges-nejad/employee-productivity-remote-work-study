<div style="font-size:2.5em; font-weight:bold; text-align:center; margin-top:20px;">Publish Anonymized Replication Repository</div>

# 1. Goal

Strengthen the C-level benchmark paper by making replication materials available **before** submission, using an anonymized repository for blind peer review.

# 2. What to include

Include at minimum:

```
requirements.txt
scripts/reproduce_paper_C.sh
scripts/build_latex.sh
code/shared/
code/paper_C/
data/raw/README.md
tables/paper_C/
data_processed/paper_C/          # optional: include nsw_2021_clean.csv
paper_C_level/replication/
```

**Do not include** (until acceptance / de-anonymization):

- Cover letters with author names
- Manuscript PDF with author block (optional: include blind PDF)
- Local folders with personal names (e.g., `Dataset - Ruth Menjivar/`)

Reviewers obtain survey data from Data.NSW using `data/raw/README.md`.

# 3. Recommended workflow (fastest)

From the project root:

```bash
bash scripts/package_anonymized_replication.sh
```

This creates `paper_C_level/replication/dist/nsw-remote-productivity-benchmark-2021/` and a `.zip` archive with code, exported tables, and blind README files (no author-identifying paths).

Then:

1. `cd paper_C_level/replication/dist/nsw-remote-productivity-benchmark-2021`
2. `git init && git add . && git commit -m "Anonymized replication bundle"`
3. Push to a **new private GitHub repository** (e.g. `nsw-remote-productivity-benchmark-2021`)
4. Open [anonymous.4open.science](https://anonymous.4open.science/) and create a mirror from that GitHub URL
5. Copy the anonymous mirror URL into `ANONYMIZED_REPO_URL.txt`
6. In `paper_C_level/manuscript/paper_C_level.tex`: keep `\blindreviewtrue` and confirm `\AnonRepoURL` matches the mirror
7. Rebuild the PDF: `cd paper_C_level/manuscript && latexmk -pdf paper_C_level.tex`

**Do not submit** until the mirror loads and passes the anonymization checks in `scripts/verify_anonymized_bundle.sh` plus a manual review of the live mirror page.

# 4. Alternative platforms

## 4.1 Open Science Framework (OSF)

1. Create a private project at [osf.io](https://osf.io).
2. Upload the replication folder contents.
3. Enable **Anonymous access link** for peer review.
4. Copy the anonymous view URL into `ANONYMIZED_REPO_URL.txt`, set `\anonreplolivetrue` in `paper_C_level.tex`, and rebuild the PDF.

## 4.2 Anonymous GitHub (e.g., anonymous.4open.science)

1. Push the replication subset to a new repository.
2. Use [anonymous.4open.science](https://anonymous.4open.science/) or your institution's blind-review Git mirror if required by the journal.
3. Paste the resulting URL into `ANONYMIZED_REPO_URL.txt`, keep `\blindreviewtrue` in `paper_C_level.tex`, and rebuild the PDF.

# 5. Before you push

```bash
bash scripts/package_anonymized_replication.sh
bash scripts/verify_anonymized_bundle.sh   # must pass: no author names, legacy paths, or github.com URLs in bundle
bash scripts/reproduce_paper_C.sh          # verify outputs regenerate (optional, from main repo)
```

Confirm `tables/paper_C/metrics_summary.json` matches manuscript tables.

After connecting [anonymous.4open.science](https://anonymous.4open.science/), open the mirror URL in a private/incognito window and check that it does **not** expose author names, GitHub username, institution, file history, commit metadata, README acknowledgments, or email addresses.

# 6. After acceptance

1. Replace the anonymized link with a permanent public repository (Zenodo DOI recommended).
2. Update the Data Availability section with the DOI.
3. Optionally archive a release tag matching the accepted manuscript version.
