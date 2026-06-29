#!/usr/bin/env bash
# Build LaTeX manuscripts to PDF for both papers.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

build_paper() {
  local dir="$1"
  local name="$2"
  echo "=== Building ${name} ==="
  cd "${ROOT}/${dir}/manuscript"
  if [[ "${name}" == "paper_C_level" ]]; then
    latexmk -pdf -interaction=nonstopmode -halt-on-error "${name}.tex" >/dev/null
    latexmk -c "${name}.tex" >/dev/null 2>&1 || true
  else
    pdflatex -interaction=nonstopmode "${name}.tex" >/dev/null
    pdflatex -interaction=nonstopmode "${name}.tex" >/dev/null
    pdflatex -interaction=nonstopmode "${name}.tex" >/dev/null
    rm -f "${name}.aux" "${name}.log" "${name}.out" "${name}.toc" 2>/dev/null || true
  fi
  if [[ -f "${name}.pdf" ]]; then
    echo "OK: ${dir}/manuscript/${name}.pdf"
  else
    echo "FAIL: ${name}.pdf not created" >&2
    exit 1
  fi
}

build_paper "paper_C_level" "paper_C_level"
build_paper "paper_A_level" "paper_A_level"

echo ""
echo "PDFs ready:"
echo "  ${ROOT}/paper_C_level/manuscript/paper_C_level.pdf"
echo "  ${ROOT}/paper_A_level/manuscript/paper_A_level.pdf"
