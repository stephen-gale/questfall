#!/usr/bin/env python3
"""WoW's list of named quest villains, for villains.test.ts to hold ours against: `census.py <census.json>` writes census.txt, a zone's
one-of-a-kind enemies that a quest asks you to kill or to take something from (how census.json was made: docs/villains.md)."""
import json
import sys
from pathlib import Path

zones = {}
for c in json.load(open(sys.argv[1])):
    zones.setdefault(c['z'], []).append(f"{c['name']} | {c['xy'][0][0]},{c['xy'][0][1]}")
(Path(__file__).parent / 'census.txt').write_text(''.join(f"@{z}\n" + ''.join(f'{l}\n' for l in sorted(set(v))) for z, v in sorted(zones.items())))
