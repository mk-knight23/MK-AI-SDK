#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PROJECTS_DIR="$ROOT/projects"
OWNER="${GITHUB_OWNER:-mk-knight23}"
VISIBILITY="${VISIBILITY:-public}"

for dir in "$PROJECTS_DIR"/*; do
  [ -d "$dir" ] || continue
  slug="$(basename "$dir")"
  meta="$dir/repo-meta.json"

  desc="$(jq -r '.description' "$meta")"
  homepage="$(jq -r '.homepage' "$meta")"

  echo "==> Creating or updating $OWNER/$slug"
  gh repo create "$OWNER/$slug" --"$VISIBILITY" --description "$desc" --homepage "$homepage" --disable-issues --disable-wiki 2>/dev/null || true

  topics_csv="$(jq -r '.topics | join(",")' "$meta")"
  IFS=',' read -r -a topics <<< "$topics_csv"

  tmp="$(mktemp -d)"
  cp -R "$dir"/* "$tmp"/
  cd "$tmp"
  git init -q
  git add .
  git commit -qm "Initial standalone project scaffold"
  git branch -M main
  git remote add origin "https://github.com/$OWNER/$slug.git"
  git push -u origin main --force

  topic_args=()
  for t in "${topics[@]}"; do
    topic_args+=(--add-topic "$t")
  done
  gh repo edit "$OWNER/$slug" "${topic_args[@]}"

done

echo "All projects published/updated."
