#!/bin/sh
# Creates a git tag for every Pabili version in docs/versions.txt (skipping ones that exist) and pushes them to GitHub.
# Run from the project folder on your Mac:  sh scripts/tag-versions.sh
set -e
cd "$(dirname "$0")/.."
git fetch -q origin --tags
while read -r v c; do
  case "$v" in ''|\#*) continue ;; esac
  if git rev-parse -q --verify "refs/tags/$v" >/dev/null; then continue; fi
  git tag -a "$v" "$c" -m "Pabili $v (see CHANGELOG.md)"
  echo "tagged $v -> $c"
done < docs/versions.txt
git push -q origin --tags
echo "All version tags are on GitHub."
