#!/bin/bash
# One-time setup for a new teammate, run after cloning: bash setup.sh
cd "$(dirname "$0")"
git config core.hooksPath .githooks
git config core.fileMode false   # the chmod below isn't an edit; without this, updates would wait on it forever
chmod +x .githooks/* checks/*.sh 2>/dev/null
[ -f CLAUDE.local.md ] || cp CLAUDE.local.md.example CLAUDE.local.md
echo "You're set:"
echo "  - the rules check now runs before every save"
echo "  - your personal notes go in CLAUDE.local.md, which never leaves this machine"
echo "  - open your AI in this folder; it reads AGENTS.md (Claude reads it through CLAUDE.md)"
