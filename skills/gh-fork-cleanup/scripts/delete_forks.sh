#!/usr/bin/env bash
# Delete forks, starring each upstream first so you keep a pointer to it.
# A fork is deleted only if starring its upstream worked.
# Dry run by default; pass --yes to really do it.
#
# Usage: delete_forks.sh to_delete.tsv [--yes]
#   to_delete.tsv rows: fork<TAB>upstream (extra columns are ignored),
#   e.g. filtered output of forks_vs_upstream.sh.
# Needs the delete_repo scope: gh auth refresh -h github.com -s delete_repo
set -uo pipefail
list="${1:?path to TSV of fork<TAB>upstream}"
really="${2:-}"

if [[ "$really" == "--yes" ]] && ! gh auth status 2>&1 | grep -q delete_repo; then
  echo "Missing delete_repo scope. Run: gh auth refresh -h github.com -s delete_repo"
  exit 1
fi

ok=0; failed=0
while IFS=$'\t' read -r fork upstream _; do
  [[ -z "$fork" || "$fork" == \#* ]] && continue
  if [[ "$really" != "--yes" ]]; then
    echo "DRY RUN: star $upstream, then delete $fork"; ok=$((ok+1)); continue
  fi
  if ! gh api -X PUT "user/starred/$upstream" --silent; then
    echo "FAILED to star $upstream, so $fork was NOT deleted"; failed=$((failed+1)); continue
  fi
  if gh repo delete "$fork" --yes >/dev/null; then ok=$((ok+1)); else echo "FAILED to delete $fork"; failed=$((failed+1)); fi
done < "$list"

echo "deleted: $ok ok, $failed failed$([[ "$really" == "--yes" ]] || echo ' (dry run, pass --yes to apply)')"
