#!/usr/bin/env python3
"""Build the Unstar Log page: every removed repo, grouped under the reason it went.

Usage: build_log.py unstar_log.tsv stars_before.json out_dir/ [deleted_forks.tsv] [--owner NAME]

unstar_log.tsv rows: owner/repo <TAB> kind <TAB> reason [<TAB> round]
  kind is one of: paradigm, replaced, platform, dead, stale, demo, abuse (see OUTDATED.md).
  apply.sh reads only the first column, so the same file is the unstar list.
stars_before.json: a fetch_stars.sh snapshot taken BEFORE unstarring (for descriptions).
deleted_forks.tsv: rows from forks_vs_upstream.sh for the forks you deleted (optional).
Writes out_dir/index.html and out_dir/log.json (the page fetches log.json).
"""
import argparse
import json
import shutil
from datetime import date
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "log.html"


def read_log(path, stars):
    rows = []
    for line in open(path):
        parts = line.rstrip("\n").split("\t")
        if not parts[0] or parts[0].startswith("#"):
            continue
        name, kind, reason = parts[0], parts[1], parts[2]
        star = stars.get(name, {})
        rows.append({"n": name, "kind": kind, "reason": reason,
                     "round": parts[3] if len(parts) > 3 else "",
                     "d": star.get("d", ""), "s": star.get("s")})
    return rows


def read_forks(path):
    forks = []
    for line in open(path):
        parts = line.rstrip("\n").split("\t")
        if len(parts) < 3 or parts[0].startswith("#"):
            continue
        behind = parts[4] if len(parts) > 4 and parts[4] else None
        forks.append({"n": parts[0], "upstream": parts[1], "status": parts[2],
                      "behind": int(behind) if behind else None})
    return forks


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("log_tsv")
    parser.add_argument("stars_before")
    parser.add_argument("out_dir")
    parser.add_argument("forks_tsv", nargs="?")
    parser.add_argument("--owner", default="")
    args = parser.parse_args()

    stars = {r["n"]: r for r in json.load(open(args.stars_before))}
    data = {"owner": args.owner, "date": date.today().isoformat(),
            "unstarred": read_log(args.log_tsv, stars),
            "forks": read_forks(args.forks_tsv) if args.forks_tsv else []}

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "log.json").write_text(json.dumps(data, separators=(",", ":")))
    shutil.copy(TEMPLATE, out / "index.html")
    print(f"Wrote {out}/index.html and log.json: {len(data['unstarred'])} unstarred, {len(data['forks'])} forks")


if __name__ == "__main__":
    main()
