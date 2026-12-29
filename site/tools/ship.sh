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
  # Passes a signal on and waits, so that the copy is not deleted under the run.
  trap 'kill -TERM "${run:-}" 2>/dev/null || true' INT TERM HUP
  bash "$copy/app/site/tools/ship.sh" --in-copy <&0 & run=$!
  wait "$run" && code=0 || code=$?
  while kill -0 "$run" 2>/dev/null; do wait "$run" && code=0 || code=$?; done
  exit "$code"
fi
shift
# Bash runs this when the step at hand is over. ship.mjs, which takes this process over, has its own way.
trap 'echo "Stopped before anything was deployed." >&2; exit 130' INT TERM HUP
npm ci
npm test
exec node tools/ship.mjs
