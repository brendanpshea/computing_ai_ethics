#!/usr/bin/env bash
# Copy everything the published site serves into one folder (default: _site).
# Run after scripts/build-chapters.sh. Used by .github/workflows/deploy.yml;
# also handy locally:  ./scripts/assemble-site.sh _site && python3 -m http.server -d _site
#
# From chapters/ only the rendered pages and what they load at runtime are
# published (shared libraries, fonts, title backgrounds); the .qmd sources,
# diagram sources and prompts stay in the repository.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
out="${1:-_site}"

for q in chapters/[0-9][0-9]_*.qmd; do
  base="${q%.qmd}"
  for view in "$base.html" "$base-slides.html"; do
    [ -f "$view" ] || { echo "not rendered: $view (run scripts/build-chapters.sh)" >&2; exit 1; }
  done
done

rm -rf "$out"
mkdir -p "$out/chapters/theme"
cp -r index.html html images "$out/"
cp chapters/*.html "$out/chapters/"
cp -r chapters/site_libs "$out/chapters/"
cp -r chapters/theme/fonts chapters/theme/titles "$out/chapters/theme/"
touch "$out/.nojekyll"
echo "site assembled in $out ($(du -sh "$out" | cut -f1))"
