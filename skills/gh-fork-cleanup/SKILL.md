---
name: gh-fork-cleanup
description: Delete GitHub forks that add nothing over their upstream repo. Compares every fork of the user's account with its upstream, sorts them into behind-only, identical, has-own-work and error, stars each upstream so nothing is lost, and deletes only the forks the user approves. Use when the user wants to clean up, prune, or delete old forks, or asks which forks are behind upstream.
---

# GitHub fork cleanup

Scripts are in `scripts/`. They use the `gh` CLI. Keep the TSV files in a scratch
folder, not in the user's repos.

## Ground rules

- **Deleting a repo can't be undone.** Show the list and get a clear yes before
  running with `--yes`. A yes covers only the forks you listed.
- **Never delete `has-own-work` or `error` forks** unless the user names each one.
  `has-own-work` forks have commits the upstream doesn't. `error` usually means the
  fork has no history in common with upstream (rewritten or unrelated).
- **Star the upstream before deleting.** `delete_forks.sh` does this and skips the
  delete if the star fails.
- Read what the user said carefully. "Behind upstream" means `behind-only`.
  `identical` forks are not behind, so ask before including them.

## Steps

1. **Compare every fork with its upstream** (one script, all forks):

   ```bash
   scripts/forks_vs_upstream.sh > forks.tsv
   ```

   Columns: fork, upstream, status, ahead, behind. Status is one of:

   | Status | Meaning | Safe to delete? |
   |---|---|---|
   | `behind-only` | Upstream has new commits; the fork has none of its own | Yes |
   | `identical` | Same commits as upstream | Yes |
   | `has-own-work` | The fork has commits upstream doesn't | No, the user's work would be lost |
   | `error` | Could not compare (often no shared history) | No, check by hand |

2. **Report** the count per status, list the `has-own-work` and `error` forks with
   their ahead/behind counts, and list the safe ones by name. Ask which to delete.

3. **Get the delete scope.** The token usually lacks it. Ask the user to run this in
   their own terminal (it opens a browser to approve):

   ```bash
   gh auth refresh -h github.com -s delete_repo
   ```

   If they ran it in an app terminal pane, read the pane to check that it finished.

4. **Delete the approved forks**, dry run first:

   ```bash
   awk -F'\t' '$3=="behind-only"' forks.tsv > to_delete.tsv
   scripts/delete_forks.sh to_delete.tsv          # dry run
   scripts/delete_forks.sh to_delete.tsv --yes
   ```

5. **Check the result** with
   `gh repo list OWNER --fork --limit 1000 --json name --jq '.[].name'`
   and report what is left, grouped by why it was kept.

Keep `to_delete.tsv`. The `gh-star-cleanup` skill's `build_log.py` takes it to
list the deleted forks on the Unstar Log page.

The upstream stars this adds may themselves be stale. The `gh-star-cleanup`
skill can review them later.
