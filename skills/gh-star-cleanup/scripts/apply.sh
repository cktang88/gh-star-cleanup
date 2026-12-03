#!/usr/bin/env bash
# Unstar or re-star a list of repos. Dry run by default; pass --yes to really do it.
#
# Usage:
#   apply.sh unstar list.txt [--yes]   # list: one owner/repo per line
#   apply.sh star   list.txt [--yes]   # re-star (undo an unstar)
set -uo pipefail
action="${1:?action: unstar | star}"
list="${2:?path to list file}"
really="${3:-}"

case "$action" in
  unstar) method=DELETE ;;
  star) method=PUT ;;
  *) echo "Unknown action: $action"; exit 1 ;;
esac

ok=0; failed=0
while read -r repo _; do
  [[ -z "$repo" || "$repo" == \#* ]] && continue
  if [[ "$really" != "--yes" ]]; then
    echo "DRY RUN: $action $repo"; ok=$((ok+1)); continue
  fi
  if gh api -X "$method" "user/starred/$repo" --silent; then ok=$((ok+1)); else echo "FAILED $repo"; failed=$((failed+1)); fi
done < "$list"

echo "$action: $ok ok, $failed failed$([[ "$really" == "--yes" ]] || echo ' (dry run, pass --yes to apply)')"
