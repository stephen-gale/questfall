#!/usr/bin/env python3
"""The people among a place's mobs who are of a playable race where our kind isn't, or are dressed another way: campmen.txt into src/ui/campPeople.ts.

A line is as scripts/villains/people.txt's, but it begins with the place and the kind it's drawn for, may give several bodies in the same clothes,
by commas (WoW dresses a mob's men and women alike), and `ghost` among the first of them has it see-through."""
import sys
import tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'villains'))
import people as kit

lines, at = [], {}
for line in (HERE / 'campmen.txt').read_text().splitlines():
    if line and line[0] != '#':
        spots, who, clothes = line.split('#')[0].split(' | ')
        for spot in spots.split(','):
            for w in who.split(','):
                i = at[spot.strip()] = at.get(spot.strip(), -1) + 1
                lines.append(f'{spot.strip()} {i} | {w.strip()} | {clothes}')
with tempfile.NamedTemporaryFile('w', suffix='.txt') as f:
    ghosts = {l.split(' | ')[0] for l in lines if ' ghost' in l.split(' | ')[1]}
    f.write('\n'.join(l.replace(' ghost', '', 1) if l.split(' | ')[0] in ghosts else l for l in lines))
    f.flush()
    said = kit.people(Path(f.name))
rows = {}
for k, p in said.items():
    place, kind, i = k.rsplit(' ', 2)
    rows.setdefault(f'{place} {kind}', []).append((k, p))
kit.write(said, 'MEN', 'campPeople.ts', 'scripts/campcoats/people.py from scripts/campcoats/campmen.txt')
out = kit.ROOT / 'src/ui/campPeople.ts'
s = out.read_text().replace('export const MEN', 'const MEN')
s += '/** `place kind`: who stands there, by turns; `ghost`: see-through. */\nexport const CAMP_PEOPLE: Readonly<Record<string, (Person & { ghost?: boolean })[]>> = {\n'
s += ''.join(f"  '{k}': [{', '.join(f"{{ ...MEN['{n}'], ghost: true }}" if n in ghosts else f"MEN['{n}']" for n, _ in v)}],\n" for k, v in rows.items()) + '};\n'
out.write_text(s)
