#!/usr/bin/env bash
# Compile a Beamer deck to PDF, reproducibly and with no manual steps.
#
# The deck-beamer-* skills promise a .tex that compiles "with no manual edits
# beyond dropping in figure files". This script is that compile step, so the
# exact invocation (latexmk flags, two-pass fallback, notes handling) is not
# re-guessed each time.
#
# Usage:
#   ./compile.sh [file.tex]        # compile (defaults to the only/ﬁrst *.tex here)
#   ./compile.sh -c [file.tex]     # compile, then remove aux files
#   ENGINE=lualatex ./compile.sh   # force latexmk/pdflatex-style engine (skips tectonic)
#
# Compiler order: tectonic if installed (self-contained, fetches packages, runs
# as many passes as needed) -> latexmk -> two plain engine passes. Setting ENGINE
# skips tectonic. The bundled preamble uses only stock Beamer packages.
set -euo pipefail

CLEAN=0
if [[ "${1:-}" == "-c" ]]; then CLEAN=1; shift; fi

TEX="${1:-}"
if [[ -z "$TEX" ]]; then
  found=(); for f in ./*.tex; do [[ -f "$f" ]] && found+=("$f"); done
  if [[ ${#found[@]} -eq 0 ]]; then
    echo "error: no .tex file given and none found in $(pwd)" >&2; exit 1
  elif [[ ${#found[@]} -gt 1 ]]; then
    echo "error: multiple .tex files here — pass one explicitly:" >&2
    printf '  %s\n' "${found[@]}" >&2; exit 1
  fi
  TEX="${found[0]}"
fi
[[ -f "$TEX" ]] || { echo "error: no such file: $TEX" >&2; exit 1; }

base="$(basename "${TEX%.tex}")"

if [[ -z "${ENGINE:-}" ]] && command -v tectonic >/dev/null 2>&1; then
  echo ">> compiling $TEX with tectonic"
  tectonic -X compile --keep-logs=false "$TEX" 2>/dev/null || tectonic "$TEX"
  echo ">> done: ${base}.pdf"
  exit 0
fi

ENGINE="${ENGINE:-pdflatex}"
echo ">> compiling $TEX with $ENGINE"

if command -v latexmk >/dev/null 2>&1; then
  latexmk -pdf -"$ENGINE" -interaction=nonstopmode -halt-on-error "$TEX"
  [[ $CLEAN -eq 1 ]] && latexmk -c "$TEX"
else
  # Two passes resolve \tableofcontents, overlays, and cross-references.
  echo ">> latexmk not found; running $ENGINE twice"
  "$ENGINE" -interaction=nonstopmode -halt-on-error "$TEX"
  "$ENGINE" -interaction=nonstopmode -halt-on-error "$TEX"
  if [[ $CLEAN -eq 1 ]]; then
    rm -f "$base".{aux,log,nav,out,snm,toc,vrb}
  fi
fi

echo ">> done: ${base}.pdf"
