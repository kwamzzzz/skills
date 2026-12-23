#!/usr/bin/env python3
"""Merge visualise patch files into a checklist, by card id.

  merge.py <checklist.json> <visuals-*.json ...>

A patch is {"<item, join or opportunity id>": {fields}, "part:<part id>": {"short": "..."}}.
Fields are added to (or replace those on) the matching card; nothing else changes.
Every card is checked before anything is saved. If any id matches nothing, or its fields
aren't a set of fields, it lists them, leaves the checklist exactly as it was and exits 1.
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
changes = [(f, cid, fields) for f in sys.argv[2:] for cid, fields in json.loads(Path(f).read_text()).items()]
unknown = [f"{f}: {cid}" for f, cid, _ in changes if cid not in cards]
wrong = [f"{f}: {cid}" for f, cid, fields in changes if not isinstance(fields, dict)]
if unknown:
    print("No card with these ids:", *unknown, sep="\n  ")
if wrong:
    print('These need fields, like {"short": "..."}:', *wrong, sep="\n  ")
if unknown or wrong:
    sys.exit(f"Nothing was saved. {path} is unchanged.")
for _, cid, fields in changes:
    cards[cid].update(fields)
path.write_text(json.dumps(d, ensure_ascii=False, indent=1))
print(f"Merged {len(changes)} cards into {path}")
