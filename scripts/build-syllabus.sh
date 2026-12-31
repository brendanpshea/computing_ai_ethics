#!/usr/bin/env bash
# Build the HTML syllabus from the markdown source.
#   Usage: bash scripts/build-syllabus.sh [term]
# Run from the project root. Output: syllabi/ai_ethics_syllabus_<term>.html
set -euo pipefail
export LC_ALL=C.UTF-8   # pandoc misreads the middle dots below in a plain C locale
TERM_ID="${1:-sp27}"
case "$TERM_ID" in
  fa*) SEASON=Fall ;;
  sp*) SEASON=Spring ;;
  su*) SEASON=Summer ;;
  *) echo "term must look like fa26, sp27 or su27" >&2; exit 1 ;;
esac
TERM_NAME="$SEASON 20${TERM_ID:2}"
SRC="syllabi/ai_ethics_syllabus_${TERM_ID}.md"
OUT="syllabi/ai_ethics_syllabus_${TERM_ID}.html"
[ -f "$SRC" ] || { echo "no such syllabus: $SRC" >&2; exit 1; }

pandoc "$SRC" \
  -f gfm -t html5 --standalone \
  --template=scripts/syllabus-template.html \
  --lua-filter=scripts/syllabus-filter.lua \
  --toc --toc-depth=2 \
  --metadata title="Syllabus | PHIL 1150 Computing & AI Ethics | $TERM_NAME" \
  --metadata maintitle="Computing & AI Ethics" \
  --metadata subtitle="PHIL 1150-71 · $TERM_NAME · Rochester Community and Technical College" \
  --metadata eyebrow="Course Syllabus" \
  --metadata author="Brendan Shea, PhD" \
  --metadata lang="en" \
  --metadata description="Syllabus for PHIL 1150-71 Computing and AI Ethics, $TERM_NAME: grading, proctoring requirements, policies, and the week-by-week course calendar." \
  -o "$OUT"

echo "built $OUT ($(wc -c < "$OUT") bytes)"
