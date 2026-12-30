"""Lines of people.txt (scripts/villains/) tried on and set beside WoW's own models of them, before they go in.

    python3 scripts/wow-look/people.py <file of lines> <WoW's sheets> <out dir> [part of a name ...]"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts/villains'))
from people import people  # noqa: E402

file, theirs, out, *names = sys.argv[1:]
jobs = []
for n, p in people(file).items():
    if names and not any(x.lower() in n.lower() for x in names):
        continue
    p['plain'] = p.get('plain') or {}
    if 'face' in p:
        p['face'] = p['face'].replace('_', ' ')
    jobs.append({'name': re.sub('[^a-z0-9]+', '_', n.lower()).strip('_'), 'person': p})
with tempfile.NamedTemporaryFile('w', suffix='.json') as f:
    json.dump(jobs, f)
    f.flush()
    print(subprocess.run(['node', str(ROOT / 'scripts/wow-look/ours.mjs'), theirs, out, f.name], cwd=ROOT, capture_output=True, text=True).stdout)
