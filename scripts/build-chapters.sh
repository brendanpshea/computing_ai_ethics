#!/usr/bin/env bash
# Build the chapters: each chapters/NN_name.qmd -> NN_name.html (textbook page)
# and NN_name-slides.html (reveal.js deck), rendered in place.
#
#   ./scripts/build-chapters.sh          # all chapters
#   ./scripts/build-chapters.sh 07       # one chapter
#
# Requires Quarto >= 1.6 (https://quarto.org). Diagrams are prebuilt SVGs; run
# scripts/build-diagrams.py only after editing a diagram source.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../chapters"
if [ $# -eq 0 ]; then
  quarto render
else
  for n in "$@"; do quarto render "${n}"_*.qmd; done
fi
