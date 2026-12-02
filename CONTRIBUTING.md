# Changing a rule

Anyone on the team can propose a change. The owner of that rules file reviews it before it reaches everyone.

1. Make sure you're up to date: `git checkout main && git pull --ff-only`.
2. Start a proposal: `git checkout -b proposal/<short-topic>`.
3. Change one rule. Keep it to one line, and point it at a new changelog entry (`↗ 0007`).
4. Add that entry at the top of `CHANGELOG.md`: what changed, your name, and why.
5. Save it: `git commit -am "Proposal: <what changes>"`. The check runs and tells you if anything is off.
6. Share it: `git push -u origin proposal/<short-topic>`, then open a pull request (a merge request on GitLab) from
   the link the push prints, with the reason in its description.

The owner reviews it on your host, talks it through with you if needed, and approves it. The rules check runs on every
proposal, and nothing reaches main until it passes and the owner has approved. Everyone gets it at the start of their
next session, or when they next pull.

Notes, meeting summaries and examples can go straight into `docs/` on `main`.
