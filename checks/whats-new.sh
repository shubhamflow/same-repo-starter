#!/bin/bash
# Runs at the start of every AI session (Claude Code's SessionStart hook) or by hand.
# Fetches the shared setup, takes the update when it's safe, and says what changed and why.
cd "$(git rev-parse --show-toplevel 2>/dev/null || echo .)" || exit 0
if ! err=$(git fetch -q origin 2>&1); then
  echo "Shared setup: couldn't update from the shared copy, so you're working from your last update."
  echo "  Reason: $(echo "$err" | head -1)"
  echo "  Tell the person to run this themselves, outside the AI: git pull --ff-only"
  exit 0
fi
version=$(git describe --tags --always origin/main 2>/dev/null)
behind=$(git rev-list --count HEAD..origin/main 2>/dev/null || echo 0)
ahead=$(git rev-list --count origin/main..HEAD 2>/dev/null || echo 0)
branch=$(git rev-parse --abbrev-ref HEAD)
if [ "$behind" = "0" ]; then
  echo "Shared setup: up to date ($version)."
  exit 0
fi
before=$(git rev-parse HEAD)
changes=$(git log --format='  - %s (%an)' HEAD..origin/main)
why=$(git diff "$before" origin/main -- CHANGELOG.md | sed -n 's/^+## /  - entry /p')
if [ "$branch" = "main" ] && [ "$ahead" = "0" ] && [ -z "$(git status --porcelain)" ] && git merge --ff-only -q origin/main 2>/dev/null; then
  echo "Shared setup: updated to $version with $behind change(s):"
elif [ "$branch" = "main" ] && [ "$ahead" != "0" ]; then
  echo "Shared setup: $behind change(s) are waiting, and you have $ahead saved change(s) of your own that aren't shared yet."
  echo "  Run: git pull --rebase, then git push"
elif [ "$branch" != "main" ]; then
  echo "Shared setup: $behind change(s) are waiting and were NOT taken, because you're on '$branch', not main."
  echo "  When you're ready: git checkout main && git pull --ff-only"
else
  echo "Shared setup: $behind change(s) are waiting and were NOT taken, because of unsaved changes in:"
  git status --porcelain | head -5 | sed 's/^.. /    /'
  echo "  Save or put your work aside, then run: git pull --ff-only"
fi
echo "$changes"
[ -n "$why" ] && echo "Why, in CHANGELOG.md:" && echo "$why"
exit 0
