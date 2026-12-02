# Same Repo, Any Role, Any AI: starter

One shared setup for your whole team. Designers, writers, developers and leads each open their own AI (Claude, ChatGPT,
or another tool) in their own copy of this repo, and every AI reads the same rules first. Each rule says who decided
it and why. Changes are proposed and reviewed before they reach everyone, and personal notes stay personal.

It's the starter from the Medium series [Same Repo, Any Role, Any AI](https://medium.com/p/398a79ae9734). The series
explains every file, and how this setup held up when a real colleague tried to break it.

Everything in it is a sample. Replace the brand and the rules with your own.

## Get your own copy

- **On GitHub:** click **Use this template**, then **Create a new repository**. Keep it private if your rules are.
- **Anywhere else:** click **Code**, then **Download ZIP**, unzip it, and add it to your host as a new repo (GitLab,
  Bitbucket, Azure DevOps and self-hosted hosts all import a folder this way).

## The first thirty minutes (for whoever sets it up)

1. **Change the sample brand.** Replace the lines in `rules/our-brand.md` with your own, one rule per line, each ending
   with `↗ 0001`.
2. **Read `rules/how-we-work.md`.** Keep the rules your team agrees with, delete the rest, add your own. Ten lines per
   file is plenty to start.
3. **Say who you are.** In `CHANGELOG.md`, change `lead` in entry 0001 to your name, and say why you're starting this.
4. **Name the owners.** On GitHub, replace `@YOUR_USERNAME` in `.github/CODEOWNERS` with your own username, so
   changes to the rules and the checks need your review. Other hosts have the same idea under another name (below).
5. **Protect main on your host** (below), then invite one teammate.

## How a teammate joins (about 15 to 20 minutes)

1. Accept the invitation to the repo.
2. Copy it to your laptop (clone it), or ask your AI to.
3. Run the setup script once: `bash setup.sh`. (Ask your AI to explain it first if you like. It turns on the rules check
   for your saves and makes your personal notes file.)
4. Open your own AI in the folder.
5. Ask it one question only the rules can answer: "What corner radius do our cards use, and where is that written?"
   If it answers from `rules/our-brand.md`, you're in.

## What's in here

| File | What it's for |
|---|---|
| `AGENTS.md` | The start-here file. Every AI reads it first. |
| `CLAUDE.md` | One line, `@AGENTS.md`, so Claude reads the same start-here file. |
| `rules/how-we-work.md` | Rules for everyone, whatever their role. |
| `rules/our-brand.md` | A sample brand rulebook. Add one file per role or area (content, code) as you need. |
| `CHANGELOG.md` | Every decision, newest first: what changed, who decided, and why. |
| `CONTRIBUTING.md` | How to propose a change. |
| `checks/rules_gate.py` | The rules check: every rule has a source, no duplicates, no keys or personal files. |
| `checks/whats-new.sh` | The update step: brings in the team's latest changes and says what changed and why. |
| `.claude/` | Claude's start-up step (runs the update step at the start of every session) and a shared skill for proposing a rule. |
| `.githooks/pre-commit` | Runs the rules check every time you save a change. |
| `.github/` | The same rules check on GitHub, for every proposal, and the owners file. |
| `setup.sh` | Run once after copying the repo. |
| `.gitignore` | What never leaves your laptop: personal notes, keys, local settings. |
| `CLAUDE.local.md.example` | Copied to `CLAUDE.local.md` by setup: your personal notes, never shared. |
| `docs/` | Notes and good examples. Anyone can add here. |

## Changing a rule

Anyone can propose a change; the owner of that file approves it. See `CONTRIBUTING.md`, or ask your AI: "Propose this as
a team rule: [the rule]. Why: [the reason]." Claude uses the shared skill in `.claude/skills/propose-a-rule/`; other AIs
follow `CONTRIBUTING.md`.

## Getting the latest rules

- **Claude:** nothing to do. The start-up step takes the update at the start of every session, if you have no unsaved
  work, and tells you what changed and why.
- **Other AIs:** pull before you start (one click in a desktop app, or `git pull`), or ask your AI to run
  `bash checks/whats-new.sh`. Some AIs work in a safety sandbox that can't save an update; the update step then says so
  and tells you what to run yourself.

## Protecting main on your host

Three settings do the work: changes reach main only through a proposal, the owner's approval is required, and the rules
check must pass (an approval is cancelled if the proposal changes afterwards).

| Host | Where |
|---|---|
| GitHub | Settings, Rules, Rulesets (or Branches): require a pull request, review from code owners, and the `rules-check` status check. On the free plan this only applies to public repos. |
| GitLab | Settings, Repository, Protected branches, and merge request approval rules. |
| Bitbucket | Repository settings, Branch permissions, and merge checks. |
| Azure DevOps | Repos, Branches, Branch policies. |
| Self-hosted (Gitea, Forgejo) | Repository settings, Branches, Protected branches. |

The automatic check in `.github/` is for GitHub. On another host, run `python3 -I checks/rules_gate.py .` in that host's
own pipeline (GitLab CI/CD, Bitbucket Pipelines, Azure Pipelines, Gitea Actions).

## What stays personal

Your own notes go in `CLAUDE.local.md`; keys and passwords go in `.env`. Both are ignored by the repo, and the rules check
refuses them if anyone forces them in. Never put a real key in the shared copy: once pushed, it stays readable in the
host's history even after you delete it, so treat it as leaked and replace it.

## Is this training the AI?

No. Nothing inside the AI changes. Every AI simply reads these files at the start of every session. Change a line, and
everyone's AI follows the new line at its next session.
