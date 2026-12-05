#!/usr/bin/env python3
"""Merge visualise patch files into a checklist, by card id.

  merge.py <checklist.json> <visuals-*.json ...>

A patch is {"<item, join or opportunity id>": {fields}, "part:<part id>": {"short": "..."}}.
Fields are added to (or replace those on) the matching card; nothing else changes.
Lists every id that matched nothing, and exits 1 if there were any.
"""
import json
import sys
from pathlib import Path

if len(sys.argv) < 3:
    sys.exit(__doc__)
path = Path(sys.argv[1])
d = json.loads(path.read_text())
cards = {}
for p in d.get("parts", []):
    cards[f"part:{p.get('id')}"] = p
    for it in p.get("items", []) + p.get("opportunities", []):
        cards[it.get("id")] = it
for j in d.get("joins", []):
    cards[j.get("id")] = j
unknown, n = [], 0
for f in sys.argv[2:]:
    for cid, fields in json.loads(Path(f).read_text()).items():
        if cid not in cards:
            unknown.append(f"{f}: {cid}")
            continue
        cards[cid].update(fields)
        n += 1
path.write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(f"Merged {n} cards into {path}")
if unknown:
    print("No card with these ids:", *unknown, sep="\n  ")
    sys.exit(1)
