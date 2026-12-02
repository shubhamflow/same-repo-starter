# Start here

You're working in our team's shared setup. Everyone on the team, whatever their role, and every AI they
use, reads the same files, so we all start from the same rules.

Read, in this order:

1. `rules/how-we-work.md`: how we work, on any project.
2. `rules/our-brand.md`: our brand's values: colours, corners, type.
3. `CHANGELOG.md`: every decision, newest first, with who made it and why.

How this setup works:

- The newest decision wins. If two rules disagree, the one with the newer changelog entry is right.
- Every rule points to the changelog entry that made it (`↗ 0003`). A rule with no source isn't a rule.
- Never change a file in `rules/` on `main`. Propose the change instead (see `CONTRIBUTING.md`, or the
  `propose-a-rule` skill). A maintainer reviews it before it reaches everyone.
- Personal preferences stay personal. They live in `CLAUDE.local.md` (ignored by git) or in your own
  global instructions, never in this repo. Keys and passwords never go in this repo.

If the session didn't open with a line about the shared setup (tools without hooks), run
`bash checks/whats-new.sh` first and tell the person what changed.
