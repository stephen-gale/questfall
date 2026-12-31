#!/usr/bin/env python3
"""The bosses who are of a playable people, dressed on the players' own figure in clothes drawn for them after WoW's own model (the sheets
suits_lord_*.py, 900 up): out of lords/*.json, by their id, as src/ui/lordPeople.ts. Written as scripts/zone-people/*.json are (`Person`,
src/ui/costume.ts); what starts with _ is only a note.

    python3 scripts/villains/lords.py     writes it"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def lords():
    out = {}
    for f in sorted((HERE / 'lords').glob('*.json')):
        for name, p in json.loads(f.read_text()).items():
            assert name not in out, name
            out[name] = {k: v for k, v in p.items() if not k.startswith('_') and v is not None}
    return out


def js(v):
    if isinstance(v, dict):
        return '{ ' + ', '.join(f'{k if re.fullmatch(r"[a-zA-Z_][a-zA-Z_0-9]*", k) else json.dumps(k)}: {js(x)}' for k, x in v.items()) + ' }'
    return json.dumps(v, ensure_ascii=False)


if __name__ == '__main__':
    rows = [f'  {k}: {js(p)},\n' for k, p in lords().items()]
    (HERE.parent.parent / 'src/ui/lordPeople.ts').write_text(
        "// Made by scripts/villains/lords.py from scripts/villains/lords/*.json: change those and make it again.\nimport type { Person } from './costume';\n\n"
        + 'export const LORD_PEOPLE: Readonly<Record<string, Person>> = {\n' + ''.join(rows) + '};\n')
    print(len(rows), 'bosses')
