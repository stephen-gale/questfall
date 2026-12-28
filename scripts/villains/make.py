#!/usr/bin/env python3
"""WoW's named quest villains, out of villains.txt (docs/villains.md): their list, their coats and their table.

    python3 scripts/villains/make.py                        writes src/engine/villainList.ts and the table in docs/villains.md
    node scripts/atlas.mjs <dir> <body> ...                 (each body's atlas out of its GLB)
    python3 scripts/villains/make.py coats <dir> [name ...] paints public/models/r-<name>.webp, as the rares' (scripts/rares/coats.py)
    python3 scripts/villains/make.py bodies [zone ...]      whose atlases that needs

A spot is per cent of WoW's own zone map; `fits` works out where that is on ours from the landmarks both have (scripts/wow-maps/marks.txt)."""
import itertools
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
MAPS = ROOT / 'scripts' / 'wow-maps'
sys.path.insert(0, str(HERE.parent / 'rares'))
import coats  # noqa: E402
from people import people  # noqa: E402

KEYS = 'kind name spot quest item coat offer done'.split()


def rows():
    """Every villain, by zone: the columns of villains.txt, with its `model`, `colours`, `size` and `side` out of them; and those left out."""
    zone, out, left = '', [], []
    for n, line in enumerate((HERE / 'villains.txt').read_text().splitlines(), 1):
        if line.startswith('['):
            zone = line.strip('[] ')
        elif line.startswith('- '):
            name, why = line[2:].split(' | ')
            left.append((zone, name, why))
        elif line and not line.startswith('#'):
            cells = [c.strip() for c in line.split('|')]
            assert len(cells) == len(KEYS), f'line {n}: {len(cells)} columns'
            r = dict(zip(KEYS, cells), zone=zone)
            r['kind'], _, r['model'] = r['kind'].partition('=')
            r['colours'] = dict(c.split('=') for c in r['coat'].split() if '=' in c)
            words = [c for c in r['coat'].split() if '=' not in c]
            r['size'] = next((c[1:] for c in words if re.fullmatch(r'x[\d.]+', c)), '')
            r['side'] = next((c for c in words if c in ('alliance', 'horde')), '')
            r['ghost'] = 'ghost' in words
            r['at'] = tuple(map(float, r['spot'].split(',')))
            out.append(r)
    return out, left


def fits():
    """Each zone's way from WoW's per cent to our cells: a scale and an offset each way, agreed on by most of its landmarks."""
    ids = eval(re.search(r'^ID=(dict\(.*\))$', (MAPS / 'pack.py').read_text(), re.M).group(1))
    out = {}
    for folder, data in (('', 'data'), ('outland', 'outland'), ('northrend', 'northrend'), ('newlands', 'newlands')):
        text, zone, theirs = (ROOT / f'src/engine/maps/{data}.ts').read_text(), None, {}
        for line in (MAPS / folder / 'marks.txt').read_text().splitlines():
            if line.startswith('@'):
                zone = line[1:].split('|')[0].strip()
                zone = ids.get(zone, zone)
                theirs[zone] = {}
            else:
                cells = line.split('|')
                if len(cells) > 2 and re.fullmatch(r'[\d.]+,[\d.]+', cells[2]):
                    theirs[zone][cells[0]] = tuple(map(float, cells[2].split(',')))
        for zone, places in theirs.items():
            block = re.search(rf"\n  '?{zone}'?: \{{\n(.*?)\n  \}},", text, re.S)
            if not block:
                continue
            ours = {m[0]: m[2:4] for m in json.loads(re.search(r'^    marks: (.*),$', block[1], re.M)[1])}
            pairs, way = [(places[n], ours[n]) for n in places if n in ours], []
            for axis in (0, 1):
                best = (0, 0, 0)
                for a, b in itertools.combinations(pairs, 2):
                    apart = b[0][axis] - a[0][axis]
                    if abs(apart) < 8:
                        continue
                    k = (b[1][axis] - a[1][axis]) / apart
                    off = a[1][axis] - k * a[0][axis]
                    best = max(best, (sum(abs(o[axis] - k * t[axis] - off) < .8 for t, o in pairs), k, off))
                way.append(best[1:])
            out[zone] = way
    return out


def text(s):
    return json.dumps(s, ensure_ascii=False)


def write():
    all_, left = rows()
    names = [r['name'] for r in all_]
    assert len(set(names)) == len(names), sorted({n for n in names if names.count(n) > 1})
    taken = {coats.slug(r[3]) for r in coats.rows()}
    assert not taken & {coats.slug(n) for n in names}, 'a rare elite already'
    way, zones = fits(), {}
    for r in all_:
        (kx, ox), (ky, oy) = way[r['zone']]
        x, y = r['at'][0] * kx + ox, r['at'][1] * ky + oy
        parts = [f"type: '{r['kind']}'", f"name: {text(r['name'])}", f'at: [{x:.1f}, {y:.1f}]', f"quest: {text(r['quest'])}"]
        parts += [f"item: {text(r['item'])}"] if r['item'] else []
        parts += [f"model: '{r['model']}'"] if r['model'] else []
        parts += [f"size: {r['size']}"] if r['size'] else []
        parts += [f"side: '{r['side']}'"] if r['side'] else []
        parts += ['ghost: true'] if r['ghost'] else []
        parts += [f"mane: 0x{r['colours']['mane']}"] if 'mane' in r['colours'] else []
        zones.setdefault(r['zone'], []).append(f"    {{ {', '.join(parts)},\n      said: [{text(r['offer'])}, {text(r['done'])}] }},\n")
    (ROOT / 'src/engine/villainList.ts').write_text(
        "// Made by scripts/villains/make.py from scripts/villains/villains.txt: change that and make it again.\nimport type { Villain } from './villains';\n\n"
        + 'export const ZONE_VILLAINS: Record<string, Villain[]> = {\n' + ''.join(f"  {z}: [\n{''.join(v)}  ],\n" for z, v in zones.items()) + '};\n')
    doc = ROOT / 'docs' / 'villains.md'
    mark = '<!-- the table: made by scripts/villains/make.py -->'
    out = [mark, '', '| Zone | Villain | Quest | Proof | Stands on | Spot in WoW |', '|---|---|---|---|---|---|']
    out += [f"| {r['zone']} | {r['name']} | {r['quest']} | {r['item'] or 'slain'} | {r['model'] or r['kind']} | {r['spot']} |" for r in all_]
    out += ['', '## Left out', '', '| Zone | Who | Why |', '|---|---|---|'] + [f'| {z} | {n} | {w} |' for z, n, w in left]
    head = doc.read_text()
    doc.write_text(head[:head.index(mark)] + '\n'.join(out) + '\n')
    print(len(all_), 'villains in', len(zones), 'zones,', len(left), 'left out')


def source(r, of):
    """The body whose atlas a villain's coat is painted from."""
    if r['model']:
        return r['model']
    return r['kind'] if r['kind'] in coats.OWN else of.get(r['kind'], r['kind'])


if __name__ == '__main__':
    if len(sys.argv) < 2:
        write()
    elif sys.argv[1] == 'bodies':
        of = coats.sources()
        print(*sorted({source(r, of) for r in rows()[0] if len(sys.argv) < 3 or r['zone'] in sys.argv[2:]}))
    else:
        folder, only, of = Path(sys.argv[2]), {coats.slug(n) for n in sys.argv[3:]}, coats.sources()
        for r in (r for r in rows()[0] if r['name'] not in people()):  # (they've clothes of their own: people.txt)
            slug, body = coats.slug(r['name']), source(r, of)
            if only and slug not in only:
                continue
            painted = body if body in coats.PARTS else body.removeprefix('rare')  # (whose parts)
            wrong = set(r['colours']) - set(coats.PARTS.get(painted, {})) - {'mane', 'spots'}
            assert not wrong, (r['name'], body, wrong)
            coats.coat(folder / f'{body}.webp', painted, r['colours']).save(coats.OUT / f'r-{slug}.webp', quality=72, method=6)
