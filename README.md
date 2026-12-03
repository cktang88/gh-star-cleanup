# gh-star-cleanup

Two Claude skills for tidying a GitHub account:

- **`gh-star-cleanup`**: find stale stars, check which ones fit your recent
  projects, group all your stars into topics on a Star Atlas page, and unstar
  repos that are outdated, replaced by a newer tool, or built on an old paradigm.
  Every removal is logged with its reason, and an Unstar Log page lists them all.
  The guide to judging "outdated" is in
  [`skills/gh-star-cleanup/OUTDATED.md`](skills/gh-star-cleanup/OUTDATED.md).
- **`gh-fork-cleanup`**: compare every fork with its upstream, star the upstream,
  and delete the forks that add nothing. Forks with your own commits are kept.

Both run the `gh` CLI in batch scripts, dry run first. Nothing is deleted or
unstarred until you say so.

## Install

Copy or link the skill folders into your Claude skills folder:

```bash
git clone https://github.com/cktang88/gh-star-cleanup
ln -s "$PWD/gh-star-cleanup/skills/gh-star-cleanup" ~/.claude/skills/gh-star-cleanup
ln -s "$PWD/gh-star-cleanup/skills/gh-fork-cleanup" ~/.claude/skills/gh-fork-cleanup
```

Needs `gh` (signed in), `jq`, and Python 3. Deleting forks also needs the
`delete_repo` scope: `gh auth refresh -h github.com -s delete_repo`.

## Use

Ask Claude things like:

- "delete my forks that are behind upstream"
- "which of my stars haven't been updated in a year?"
- "cluster my stars and give me a page"
- "unstar the outdated ones in the agent memory group"
- "make a page listing everything you removed and why"

## Scripts on their own

```bash
skills/gh-fork-cleanup/scripts/forks_vs_upstream.sh > forks.tsv
skills/gh-fork-cleanup/scripts/delete_forks.sh to_delete.tsv [--yes]

skills/gh-star-cleanup/scripts/fetch_stars.sh stars.json
skills/gh-star-cleanup/scripts/stale_stars.py stars.json --days 365
skills/gh-star-cleanup/scripts/build_atlas.py stars.json groups.json atlas/
skills/gh-star-cleanup/scripts/apply.sh unstar unstar_log.tsv [--yes]
skills/gh-star-cleanup/scripts/build_log.py unstar_log.tsv stars.json log/ [deleted_forks.tsv]
```
