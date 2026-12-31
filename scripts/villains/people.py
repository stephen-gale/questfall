#!/usr/bin/env python3
"""The clothes of the named villains who are of a playable people, out of people.txt, as src/ui/villainPeople.ts (docs/villains.md, Their clothes),
and the raids' champions and crews out of foes.txt, as src/ui/foeClothes.ts.

    python3 scripts/villains/people.py          writes it
    python3 scripts/villains/people.py json [file]     prints them (or those in a file of the same kind), for a sheet beside WoW's pictures"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SUIT = ('chest', 'wrists', 'hands', 'waist', 'legs', 'feet')
SETS = {'suit': SUIT, 'all': ('head', 'shoulders', *SUIT)}
HELD = ('main', 'off', 'two', 'ranged', 'shield', 'quiver')
OWN = re.compile(r'(?:plate|leather|cloth)[3-9]\d\d$')
SHARED = re.compile(r'(?:plate|leather|cloth)\d+$')


# (which file makes which)
NODES = {}


def pieces(file):
    """The slots a file has a piece for."""
    if file not in NODES:
        b = file.read_bytes()
        NODES[file] = {n.get('name', '').rpartition('_')[2] for n in json.loads(b[20:20 + int.from_bytes(b[12:16], 'little')])['nodes']}
    return NODES[file]


def exists(slot, shape, race):
    """Whether the game has that piece, on that people's body."""
    if slot in HELD:
        return (ROOT / f'public/models/props/gw_{shape}.glb').exists()
    own = '' if race == 'human' else f'_{race}'
    file = ROOT / 'public/models' / ('wear' if SHARED.match(shape) else 'tiers') / f'{shape}{own}.glb'
    return file.exists() and slot in pieces(file)


def people(file=HERE / 'people.txt'):
    out, wrong = {}, []
    for n, line in enumerate(Path(file).read_text().splitlines(), 1):
        if not line or line.startswith('#'):
            continue
        name, who, clothes = (c.strip() for c in line.split(' | '))
        cls, race, sex, *dyes = who.split()
        p = {'cls': cls, 'race': race, 'sex': sex}
        p.update((k, v if k in ('cut', 'beard', 'face', 'hairdo', 'horns', 'cape') else int(v, 16)) for k, v in (d.split('=') for d in dyes))
        worn, plain = {}, {}
        for part in filter(None, (c.strip() for c in clothes.split(';'))):
            slot, _, what = part.partition(' ')
            if slot.startswith('-'):
                worn.pop(slot[1:], None)
                continue
            if slot == 'under':  # (bare skin beneath what's worn there)
                s, v = what.split()
                plain[s] = 'bare' if v == 'bare' else int(v, 16)
                continue
            shape, *colours = what.split()
            if slot == 'hat':
                p['hat'] = what
                worn.pop('head', None)
                continue
            if slot == 'skirt':
                p['skirt'] = what
                if not exists('chest', shape, race):
                    wrong.append(f'line {n}, {name}: no robe {shape} for {race}')
                continue
            for s in SETS.get(slot, (slot,)):
                worn.pop(s, None)
                plain.pop(s, None)
                if shape == 'crop':
                    plain[s] = {'crop': int(colours[0], 16)}
                elif shape in ('bare', 'plain'):
                    plain[s] = int(colours[0], 16) if colours else 'bare'
                else:
                    worn[s] = what
                    if not exists(s, shape, race) and not (slot in SETS and OWN.match(shape) and exists('chest', shape, race)):  # (a sheet of their own has what they wear)
                        wrong.append(f'line {n}, {name}: no {s} {shape} for {race}')
        assert name not in out, f'line {n}: {name} twice'
        out[name] = {**p, 'worn': worn, 'plain': plain}
    assert not wrong, '\n'.join(wrong)
    return out


def write(said=None, name='VILLAIN_PEOPLE', out='villainPeople.ts', made='scripts/villains/people.py from scripts/villains/people.txt'):
    rows = [f"  {json.dumps(n, ensure_ascii=False)}: {{ cls: '{p['cls']}', race: '{p['race']}', sex: '{p['sex']}'"
            + ''.join(f', {k}: 0x{p[k]:06x}' for k in ('hair', 'skin', 'eyes', 'beardhair', 'paint') if k in p) + ''.join(f", {k}: '{p[k]}'" for k in ('cut', 'beard') if k in p) + (f", hornColour: {p['hornColour']}" if 'hornColour' in p else '') + ''.join(f", {k}: '{p[k].replace('_', ' ')}'" for k in ('face', 'hairdo', 'horns') if k in p) + ''.join(f", {k}: '{p[k]}'" for k in ('skirt', 'hat', 'cape') if k in p)
            + f", worn: {{ {', '.join(f'{s}: {w!r}' for s, w in p['worn'].items())} }}"
            + (f", plain: {{ {', '.join(f'{s}: ' + (repr(c) if c == 'bare' else f"{{ crop: 0x{c['crop']:06x} }}" if isinstance(c, dict) else f'0x{c:06x}') for s, c in p['plain'].items())} }}" if p['plain'] else '') + ' },\n' for n, p in (said or people()).items()]
    (ROOT / 'src/ui' / out).write_text(
        f"// Made by {made}: change that and make it again.\nimport type {{ Person }} from './costume';\n\n"
        + f'export const {name}: Readonly<Record<string, Person>> = {{\n' + ''.join(rows) + '};\n')
    print(len(rows), 'people')


if __name__ == '__main__':
    if sys.argv[1:2] == ['json']:
        print(json.dumps(people(*sys.argv[2:3]), ensure_ascii=False))
    else:
        write()
        write(people(HERE / 'foes.txt'), 'FOE_CLOTHES', 'foeClothes.ts', 'scripts/villains/people.py from scripts/villains/foes.txt')
