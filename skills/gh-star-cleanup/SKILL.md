---
name: gh-star-cleanup
description: Clean up a GitHub account's stars. Finds stale stars, checks which stars relate to the user's recent projects, groups stars into topics on a Star Atlas page, and unstars repos that are outdated, superseded, or built on an old paradigm. Use when the user wants to tidy, prune, audit, cluster, or review their GitHub stars, or asks which stars are outdated. For forks, use gh-fork-cleanup.
---

# GitHub star cleanup

Every script is in `scripts/`. They use the `gh` CLI, `jq`, and Python 3. Keep
working files (stars.json, lists) in a scratch folder, not the user's repos.

## Ground rules

- **Show the list before you act.** Print what you will unstar or delete, grouped,
  with a one-line reason each, before running `apply.sh ... --yes`.
- **Unstarring can be undone.** Unstarring a list the user asked for needs no
  second confirmation, but always tell them how to undo it
  (`scripts/apply.sh star list.txt --yes`).
- **Do everything in one batch script**, not one tool call per repo.
- Run each script with no `--yes` first (dry run) and read the output.

## Steps

Do only the steps the user asks for. They often come one at a time.

### 1. Forks

Fork cleanup has its own skill, `gh-fork-cleanup`. Use it when the user asks
about forks.

### 2. Fetch stars and find stale ones

```bash
scripts/fetch_stars.sh stars.json
scripts/stale_stars.py stars.json --days 365
```

"Updated" means the last code push (`pushed_at`). Report the count per year of last
push and how many are archived. Archived repos are the safest to drop.

### 3. Check stars against the user's recent projects

Before unstarring a big batch, look at what the user has been building:
their repos pushed in the last ~2 months
(`gh repo list OWNER --limit 300 --json name,description,pushedAt`) and recently
changed folders in their code directory. Read the READMEs of the strongest matches
to learn the tech stack. Flag stars that fit a real project, and say which project.
A star only "fits" if the user could use it in that stack. A React editor does not
fit a native SwiftUI app; at most it is a design reference.

### 4. Group stars into topics (Star Atlas)

Read every star's name, description and topics, then write `groups.json`
(shape in `scripts/build_atlas.py`, example in `examples/groups.example.json`).
Aim for 12–20 topics under 4–6 regions. Name topics in plain words.
Put each repo in one group only. Then:

```bash
scripts/build_atlas.py stars.json groups.json atlas/
```

Publish `atlas/index.html` with `atlas/data.json` as a supporting file (for
example as an Artifact). Republish it after each round of unstarring.

### 5. Unstar outdated repos, one topic at a time

Read [OUTDATED.md](OUTDATED.md) first. It is the core of this skill. For each
topic, sort the repos into **unstar** and **keep**, give the paradigm or the
replacement for each unstarred one, and name the close calls. Then write the
list and apply it:

```bash
scripts/apply.sh unstar unstar.txt --yes
```

Report per kind of reason, list what was kept, name the close calls, and give the
undo command.
