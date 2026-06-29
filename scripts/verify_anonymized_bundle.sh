#!/usr/bin/env bash
# Scan the blind-review replication bundle for author-identifying strings.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BUNDLE="${1:-$ROOT/paper_C_level/replication/dist/nsw-remote-productivity-benchmark-2021}"

if [[ ! -d "$BUNDLE" ]]; then
  echo "ERROR: Bundle not found: $BUNDLE" >&2
  echo "Run: bash scripts/package_anonymized_replication.sh" >&2
  exit 1
fi

PATTERNS=(
  'Menjivar'
  'Molavi'
  'Nejad'
  'Ruth Menjivar'
  'narges-nejad'
  'CSUSB'
  'Angelo State'
  'San Bernardino'
  'Dataset - Ruth'
)

echo "=== Verifying anonymized bundle: $BUNDLE ==="
FAIL=0

SEARCH_CMD=(grep -RIn -E)
if command -v rg >/dev/null 2>&1; then
  SEARCH_CMD=(rg -n -i)
fi

for pat in "${PATTERNS[@]}"; do
  if "${SEARCH_CMD[@]}" "$pat" "$BUNDLE" --glob '!.git' 2>/dev/null; then
    echo "FAIL: matched pattern: $pat" >&2
    FAIL=1
  fi
done

if "${SEARCH_CMD[@]}" 'github\.com/' "$BUNDLE" --glob '!.git' 2>/dev/null; then
  echo "FAIL: public GitHub URL found in bundle (use anonymous mirror only for review)" >&2
  FAIL=1
fi

if [[ -d "$BUNDLE/.git" ]]; then
  author_name="$(git -C "$BUNDLE" log -1 --format='%an' 2>/dev/null || true)"
  author_email="$(git -C "$BUNDLE" log -1 --format='%ae' 2>/dev/null || true)"
  if [[ "$author_name" != "Anonymous Submission" ]]; then
    echo "FAIL: git author name is '$author_name' (expected 'Anonymous Submission')" >&2
    FAIL=1
  fi
  if [[ "$author_email" == *@* && "$author_email" != "anonymous@noreply.local" ]]; then
    echo "FAIL: git author email is '$author_email'" >&2
    FAIL=1
  fi
fi

if [[ "$FAIL" -ne 0 ]]; then
  echo "" >&2
  echo "Anonymization check FAILED. Fix issues before publishing the mirror." >&2
  exit 1
fi

echo "OK: no author-identifying strings found in bundle files."
echo "Next: bash scripts/publish_anonymized_repo.sh  (after gh auth login)"
echo "Then open https://anonymous.4open.science/r/nsw-remote-productivity-benchmark-2021 and verify the live mirror."
