#!/usr/bin/env python3
"""Build the Star Atlas page: your stars as topic constellations plus a searchable list.

Usage: build_atlas.py stars.json groups.json out_dir/

groups.json shape:
{
  "regions": [
    {"name": "AI agents", "groups": [
      {"id": "ag", "name": "Coding agents", "blurb": "One line.", "repos": ["openai/codex", "..."]}
    ]}
  ]
}
Repos in stars.json that no group lists go into an "Odds & ends" group.
Writes out_dir/index.html and out_dir/data.json (the page fetches data.json).
"""
import json
import shutil
import sys
from datetime import date
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "atlas.html"


def build_data(stars, groups_doc, owner):
    by_name = {r["n"]: r for r in stars}
    used = set()
    regions, groups = [], []
    for region in groups_doc["regions"]:
        ids = []
        for g in region["groups"]:
            repos = [by_name[n] for n in g["repos"] if n in by_name and n not in used]
            used.update(r["n"] for r in repos)
            repos.sort(key=lambda r: -r["s"])
            groups.append({"id": g["id"], "name": g["name"], "blurb": g.get("blurb", ""), "repos": repos})
            ids.append(g["id"])
        regions.append({"name": region["name"], "ids": ids})

    leftover = sorted((r for r in stars if r["n"] not in used), key=lambda r: -r["s"])
    if leftover:
        groups.append({"id": "misc", "name": "Odds & ends", "blurb": "Stars that fit no other topic.", "repos": leftover})
        regions[-1]["ids"].append("misc")

    return {"owner": owner, "date": date.today().isoformat(), "regions": regions, "groups": groups}


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    stars = json.load(open(sys.argv[1]))
    groups_doc = json.load(open(sys.argv[2]))
    out = Path(sys.argv[3])
    out.mkdir(parents=True, exist_ok=True)

    owner = groups_doc.get("owner", "")
    data = build_data(stars, groups_doc, owner)
    (out / "data.json").write_text(json.dumps(data, separators=(",", ":")))
    shutil.copy(TEMPLATE, out / "index.html")
    total = sum(len(g["repos"]) for g in data["groups"])
    print(f"Wrote {out}/index.html and data.json: {total} repos in {len(data['groups'])} groups")


if __name__ == "__main__":
    main()
