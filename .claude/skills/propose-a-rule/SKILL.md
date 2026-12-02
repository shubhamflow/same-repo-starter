---
name: propose-a-rule
description: Use when someone wants to add, change or remove a team rule in rules/. Proposes the change on its own branch with a changelog entry, never on main.
---

# Propose a rule change

Team rules change by proposal, so a maintainer can review them before they reach everyone.

1. `git checkout main && git pull --ff-only`, then `git checkout -b proposal/<short-topic>`.
2. Change exactly one rule line in `rules/`. Keep it one line and end it with `↗ NNNN`, where NNNN is the next
   free changelog number (one more than the highest `## NNNN` in `CHANGELOG.md`).
3. Add `## NNNN · <person's name>` at the top of the entries in `CHANGELOG.md`, with what changed and
   `Why:` in the person's own words. Ask for the why if they didn't give one.
4. `git commit -am "Proposal: <what changes>"`. If the rules check refuses, fix what it names and commit again.
5. `git push -u origin proposal/<short-topic>`.
6. Open the pull request (a merge request on GitLab) from the link the push printed, or ask the person to, with the
   reason in its description.
7. Report: the pull request, the one line that changed, and that the file's owner now needs to review it.

Never push a rule change to `main` yourself, and never skip the check.
