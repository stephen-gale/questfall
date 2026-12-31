#!/usr/bin/env python3
"""What mobs are drawn as where WoW's stands on another body than its kind's: bodies.txt and coats.txt into src/ui/campBodies.ts. People: campmen.txt, people.py."""
from pathlib import Path
HERE = Path(__file__).resolve().parent
rows, coats = {}, []
for line in (HERE / 'bodies.txt').read_text().splitlines():
    if line.strip() and line[0] != '#':
        place, kind, body = line.split('#')[0].split()
        rows.setdefault(place, []).append(f'{kind}={body}')
for line in (HERE / 'coats.txt').read_text().splitlines():
    if line.strip() and line[0] != '#':
        name, source, *more = line.partition('|')[0].split()
        coats.append(f"  {name}: {{ from: '{source}', tex: 'g-{name}'{', ghost: true' if 'ghost' in more else ''}{''.join(f', glow: 0x{m[5:]}' for m in more if m.startswith('glow='))} }},")
(HERE.parent.parent / 'src/ui/campBodies.ts').write_text(
    '// Made by scripts/campcoats/make.py from bodies.txt and coats.txt: never by hand.\n'
    '/** place: `kind=model[@how tall, m][/whose moves]`, several by turns `kind=a,b`; a person is `kind=!` (campPeople.ts). Read by drawnAs.ts. */\n'
    'export const DRAWN: Readonly<Record<string, string>> = {\n' + ''.join(f"  {p}: '{' '.join(b)}',\n" for p, b in rows.items()) + '};\n'
    "/** Bodies the game has, in the colours of WoW's mob of that name. */\nexport const CAMP_COATS = {\n" + '\n'.join(coats) + '\n} as const;\n')
print(len(rows), 'places', sum(map(len, rows.values())), 'bodies', len(coats), 'coats')
