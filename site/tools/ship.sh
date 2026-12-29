#!/usr/bin/env bash
# Ships origin/main from a clean copy, whatever is checked out or unsaved here. `npm run deploy` runs this.
set -euo pipefail
cd "$(dirname "$0")/.."
if [ "${1:-}" != --in-copy ]; then
  git fetch --quiet origin main
  left=$(git status --short; git log --oneline origin/main..HEAD)
  [ -z "$left" ] || printf 'Not in this deploy, because it is not on origin/main:\n%s\n' "$left"
  copy=$(mktemp -d)
  trap 'git worktree remove --force "$copy/app" 2>/dev/null || true; rm -rf "$copy"' EXIT
  git worktree add --quiet --detach "$copy/app" origin/main
  bash "$copy/app/site/tools/ship.sh" --in-copy
  exit
fi
shift
npm ci
npm test
node tools/ship.mjs
