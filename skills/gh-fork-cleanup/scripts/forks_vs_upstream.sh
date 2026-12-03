#!/usr/bin/env bash
# Compare each of your forks with its upstream repo.
# Prints a TSV: fork, upstream, status, ahead, behind
#   status: behind-only  = upstream has new commits, you have none of your own (safe to delete)
#           identical    = same commits as upstream (safe to delete)
#           has-own-work = you have commits upstream doesn't (deleting loses them)
#           error        = could not compare (e.g. no shared history)
# Usage: forks_vs_upstream.sh [owner] > forks.tsv
set -uo pipefail
owner="${1:-$(gh api user --jq .login)}"

gh repo list "$owner" --fork --limit 1000 \
  --json nameWithOwner,parent,defaultBranchRef \
  --jq '.[] | [.nameWithOwner, (.parent.owner.login + "/" + .parent.name), .defaultBranchRef.name] | @tsv' |
while IFS=$'\t' read -r fork parent branch; do
  upstream_branch=$(gh api "repos/$parent" --jq .default_branch 2>/dev/null)
  counts=$(gh api "repos/$parent/compare/$upstream_branch...$owner:$branch" \
    --jq '"\(.ahead_by)\t\(.behind_by)"' 2>/dev/null)
  if [[ -z "$counts" || "$counts" != *$'\t'* ]]; then
    printf "%s\t%s\terror\t\t\n" "$fork" "$parent"
    continue
  fi
  ahead=${counts%%$'\t'*}
  behind=${counts##*$'\t'}
  if (( ahead > 0 )); then status="has-own-work"
  elif (( behind > 0 )); then status="behind-only"
  else status="identical"; fi
  printf "%s\t%s\t%s\t%s\t%s\n" "$fork" "$parent" "$status" "$ahead" "$behind"
done
