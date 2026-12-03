#!/usr/bin/env bash
# Save every repo you have starred to a JSON file.
# Usage: fetch_stars.sh [out.json]
set -euo pipefail
out="${1:-stars.json}"

gh api user/starred --paginate -H "Accept: application/vnd.github.star+json" \
  --jq '.[] | {
    n: .repo.full_name,
    d: (.repo.description // ""),
    t: .repo.topics,
    l: .repo.language,
    s: .repo.stargazers_count,
    p: .repo.pushed_at[0:10],
    a: .starred_at[0:10],
    archived: .repo.archived
  }' | jq -s . > "$out"

echo "Saved $(jq length "$out") stars to $out"
