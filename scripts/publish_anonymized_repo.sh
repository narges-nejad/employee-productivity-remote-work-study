#!/usr/bin/env bash
# Publish C-level replication bundle to GitHub and connect anonymous.4open.science mirror.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

REPO_NAME="nsw-remote-productivity-benchmark-2021"
BUNDLE_DIR="paper_C_level/replication/dist/${REPO_NAME}"
ANON_URL="https://anonymous.4open.science/r/${REPO_NAME}"
GITHUB_REPO="narges-nejad/${REPO_NAME}"

GH_BIN="${GH_BIN:-gh}"
if ! command -v "$GH_BIN" >/dev/null 2>&1 && [[ -x /tmp/gh_2.69.0_linux_amd64/bin/gh ]]; then
  GH_BIN="/tmp/gh_2.69.0_linux_amd64/bin/gh"
fi

echo "=== Step 1: Build replication bundle ==="
bash scripts/package_anonymized_replication.sh
bash scripts/verify_anonymized_bundle.sh

echo ""
echo "=== Step 2: Initialize git (anonymous commit metadata) ==="
cd "$ROOT/$BUNDLE_DIR"
if [[ ! -d .git ]]; then
  git init -b main
fi
git config user.name "Anonymous Submission"
git config user.email "anonymous@noreply.local"
git add -A
if git diff --cached --quiet; then
  echo "Nothing to commit (bundle unchanged)."
else
  git commit -m "Anonymized replication bundle for blind peer review"
fi

echo ""
echo "=== Step 3: Push to GitHub (requires: gh auth login) ==="
if ! "$GH_BIN" auth status >/dev/null 2>&1; then
  echo "ERROR: GitHub CLI is not authenticated."
  echo "Run once:  $GH_BIN auth login"
  echo "Then re-run:  bash scripts/publish_anonymized_repo.sh"
  exit 1
fi

if ! git remote get-url origin >/dev/null 2>&1; then
  "$GH_BIN" repo create "$GITHUB_REPO" --private --source=. --remote=origin --push
else
  git push -u origin main
fi

echo ""
echo "=== Step 4: Connect anonymous mirror ==="
echo "1. Open https://anonymous.4open.science/"
echo "2. Sign in with GitHub and click Anonymize"
echo "3. Repository URL: https://github.com/${GITHUB_REPO}"
echo "4. Anonymous ID: ${REPO_NAME}"
echo "5. Add anonymization terms if prompted (author names, institutions)."
echo ""
echo "When the mirror loads, verify: ${ANON_URL}"
echo "Run: bash scripts/verify_anonymized_bundle.sh"
echo "Manuscript uses \\\\blindreviewtrue and \\\\AnonRepoURL in paper_C_level/manuscript/paper_C_level.tex"
