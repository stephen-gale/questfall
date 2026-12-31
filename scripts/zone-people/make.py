#!/usr/bin/env python3
"""WoW's well-known people in the zones (docs/zone-people.md), out of places.txt and the looks beside it (a.json to n.json):

    python3 scripts/zone-people/make.py     writes src/engine/zonePeopleList.ts and src/ui/zonePeopleLooks.ts

A spot is per cent of WoW's own zone map, never one of ours: `fits` (scripts/villains/make.py) works out where that is on our map."""
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE.parent / 'villains'))
from make import fits  # noqa: E402

# (The Eastern Plaguelands' map was drawn again for Wrath: its landmarks' per cents are the old one's.)
MOVED = {'epl': (7, 7)}
# Drawn already for elsewhere: a city's own figure, a champion of the Argent Tournament.
ALREADY = {'Lady Jaina Proudmoore': {'model': 'folk_jaina_human', 'tall': 1.75}, 'Eitrigg': {'model': 'folk_eitrigg_orc', 'tall': 1.95}, 'Eadric the Pure': {'model': 'eadric', 'tall': 1.95}}


def places():
    zone, out = '', {}
    for line in (HERE / 'places.txt').read_text().splitlines():
        if line.startswith('['):
            zone = line.strip('[]')
            out[zone] = []
        elif line and not line.startswith('#'):
            name, at, turn, where = (c.strip() for c in line.split('|'))
            out[zone].append((name, tuple(map(float, at.strip('=').split(','))), float(turn), at[0] == '='))
    return out


def looks():
    out = {}
    for f in sorted(HERE.glob('[a-z].json')):
        for name, p in json.loads(f.read_text()).items():
            out[name] = {k: v for k, v in p.items() if not k.startswith('_') and v is not None and k != 'clip'}
            if 'coat' in out[name]:
                out[name]['model'] = out[name].pop('coat').replace('-', '_')
    return out | ALREADY


def js(v):
    if isinstance(v, dict):
        return '{ ' + ', '.join(f'{k if re.fullmatch(r"[a-zA-Z_]\w*", k) else json.dumps(k)}: {js(x)}' for k, x in v.items()) + ' }'
    return json.dumps(v, ensure_ascii=False)


def write():
    way, all_, people = fits(), places(), looks()
    out = ["// WoW's well-known people in the zones: who, where on the zone's map (its cells) and which way they face. Made by scripts/zone-people/make.py from places.txt there: never edit by hand.",
           "import type { ZoneKind } from './world';", '',
           'export const ZONE_PEOPLE: Partial<Record<ZoneKind, readonly (readonly [name: string, x: number, y: number, face: number])[]>> = {']
    for zone, rows in all_.items():
        (kx, ox), (ky, oy), (mx, my) = *way[zone], MOVED.get(zone, (0, 0))
        cells = []
        for name, (x, y), turn, ours in rows:
            assert name in people, name
            face = math.remainder(turn + math.pi, 2 * math.pi)
            cx, cy = (x, y) if ours else (kx * x + ox + mx, ky * y + oy + my)
            cells.append(f'[{js(name)}, {cx:.1f}, {cy:.1f}, {face:.2f}]')
        out.append(f'  {zone}: [' + ', '.join(cells) + '],')
    (ROOT / 'src/engine/zonePeopleList.ts').write_text('\n'.join(out) + '\n};\n')
    used = {r[0] for rows in all_.values() for r in rows}
    assert used == set(people), used ^ set(people)
    out = ["// How each of WoW's well-known people in the zones looks: dressed on a player's figure (costume.ts), or a model of their own. Made by scripts/zone-people/make.py: never edit by hand.",
           "import type { Person } from './costume';", "import type { ModelKey } from './models';", '',
           'export const ZONE_LOOKS: Record<string, Person | { model: ModelKey; tall: number }> = {']
    out += [f'  {json.dumps(n, ensure_ascii=False)}: {js(p)},' for n, p in people.items()]
    (ROOT / 'src/ui/zonePeopleLooks.ts').write_text('\n'.join(out) + '\n};\n')
    print(sum(map(len, all_.values())), 'places in', len(all_), 'zones,', len(people), 'people')


if __name__ == '__main__':
    write()
