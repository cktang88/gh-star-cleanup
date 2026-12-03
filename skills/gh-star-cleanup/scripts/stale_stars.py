#!/usr/bin/env python3
"""List starred repos with no code pushed in the last N days.

Usage: stale_stars.py stars.json [--days 365] [--archived-only]
Prints one repo per line: full_name, last push, archived flag, star count.
"""
import argparse
import json
from datetime import date, timedelta


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("stars_json")
    parser.add_argument("--days", type=int, default=365)
    parser.add_argument("--archived-only", action="store_true")
    args = parser.parse_args()

    cutoff = (date.today() - timedelta(days=args.days)).isoformat()
    stars = json.load(open(args.stars_json))
    stale = [r for r in stars if r["p"] < cutoff]
    if args.archived_only:
        stale = [r for r in stale if r.get("archived")]

    for r in sorted(stale, key=lambda r: r["p"]):
        archived = "archived" if r.get("archived") else ""
        print(f'{r["n"]}\t{r["p"]}\t{archived}\t{r["s"]}')


if __name__ == "__main__":
    main()
