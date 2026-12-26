# Builds src/ui/crests.ts: each faction's emblem (src/engine/reputation.ts), a game-icons.net glyph (CC BY 3.0: credited in the
# game's Credits) on a cloth of its WoW tabard's colours. What each tabard shows: docs/reputations.md.
#   python3 scripts/crests.py <path to a clone of github.com/game-icons/icons>
import json, re, subprocess, sys
REPO = sys.argv[1]
# faction: glyph, cloth, emblem (from the pictures)
# (The draenei's oval seal, which the library has nothing like: a ring in four pieces about a leaf-shaped eye.)
OVAL = 'M244 24C158 30 92 122 90 244h58c4-84 42-146 96-152zM268 24v68c54 6 92 68 96 152h58C420 122 354 30 268 24zM90 268c2 122 68 214 154 220v-68c-54-6-92-68-96-152zM364 268c-4 84-42 146-96 152v68c86-6 152-98 154-220zM256 150c-30 32-44 68-44 106s14 74 44 106c30-32 44-68 44-106s-14-74-44-106zm0 58c12 16 16 32 16 48s-4 32-16 48c-12-16-16-32-16-48s4-32 16-48z'
CRESTS = {
  'kingsreach': ('lorc/lion', '#1d2a86', '#f0c84a'), 'ironforge': ('delapouite/warhammer', '#a8441c', '#e8d8b8'), 'gnomeregan': ('lorc/gears', '#3a2a6e', '#c89a5a'),
  'darnassus': ('lorc/oak', '#43325c', '#dcd6e6'), 'orgrimmar': ('delapouite/orc-head', '#a02a14', '#1c1210'), 'thunderbluff': ('lorc/bull', '#a86a3c', '#f0dcb8'),
  'undercity': ('lorc/cracked-mask', '#2c3a9a', '#e8e6f2'),
  'silvermoon': ('lorc/eagle-emblem', '#a81c1c', '#f0b83c'), 'tranquillien': ('lorc/feather', '#3a2a5e', '#d8b85a'), 'exodar': (OVAL, '#4a2080', '#c08a4c'),
  'arathor': ('delapouite/dolmen', '#d8a81c', '#fff3c0'), 'stormpike': ('lorc/crossed-axes', '#8e1524', '#f0b83c'),
  'wildhammer': ('delapouite/griffin-symbol', '#24391f', '#c8904a'), 'steamwheedle': ('delapouite/goblin-head', '#5a4a1c', '#8fd8c8'), 'timbermaw': ('sparker/bear-face', '#3a4a1e', '#d8c08a'),
  'thorium': ('lorc/anvil', '#3c2420', '#f08a3c'), 'argentdawn': ('lorc/sun', '#101a26', '#f2efe6'), 'cenarion': ('lorc/moon', '#1e4a36', '#cfe8ff'),
  'shendralar': ('lorc/book-cover', '#46246e', '#f0a83c'), 'hydraxian': ('lorc/big-wave', '#12408e', '#8ad0ff'), 'zandalar': ('skoll/troll', '#1a5a4a', '#f0c04a'),
  'nozdormu': ('lorc/hourglass', '#5a3a10', '#f4c860'), 'violeteye': ('delapouite/eye-of-horus', '#8a1c8a', '#ffd8ff'),
  'honorhold': ('delapouite/war-pick', '#4a5a8a', '#ffc040'), 'expedition': ('lorc/stag-head', '#5a3e14', '#b8e08a'), 'sporeggar': ('lorc/mushroom-gills', '#2c3a84', '#5af0a8'),
  'lowercity': ('delapouite/village', '#7a1a3c', '#e0bc84'), 'consortium': ('lorc/gems', '#3a1450', '#f08af0'), 'kurenai': ('lorc/linked-rings', '#6e7a3a', '#5a1c3e'),
  'ogrila': ('delapouite/ogre', '#1f3626', '#c0a868'), 'shatar': ('lorc/sun-radiations', '#5a2470', '#ffd0f4'), 'keepers': ('lorc/dragon-head', '#8a4e10', '#f4e6c0'),
  'scale': ('lorc/scales', '#7a5a20', '#ffe9a8'), 'netherwing': ('lorc/feathered-wing', '#16304a', '#7af0d8'), 'ashtongue': ('lorc/cultist', '#1c2e2a', '#6af0d0'),
  'shatteredsun': ('lorc/winged-shield', '#26262c', '#f4bc3c'), 'valiance': ('delapouite/caravel', '#1c3a72', '#f0d078'), 'explorers': ('lorc/compass', '#4a2c1c', '#e0b070'),
  'wyrmrest': ('lorc/white-tower', '#8a1414', '#f4b83c'), 'kirintor': ('lorc/crystal-eye', '#5a2a8a', '#f0d89a'), 'argentcrusade': ('lorc/sunbeams', '#8a90a8', '#fff0c8'),
  'oracles': ('lorc/frog', '#2a5a5a', '#d0f09a'), 'hodir': ('delapouite/ice-golem', '#2a5070', '#e0f4ff'), 'ebonblade': ('lorc/rune-sword', '#2a2230', '#7a8aff'),
  'ashenverdict': ('lorc/crossed-swords', '#22283a', '#a8d8ff'),
  'darkspear': ('lorc/totem-mask', '#1c5250', '#e8d8c0'), 'defilers': ('lorc/chewed-skull', '#5a6a10', '#f0ffc8'), 'frostwolf': ('lorc/wolf-head', '#1c4a9a', '#e8f4ff'),
  'thrallmar': ('carl-olsen/flame', '#34343a', '#f05a1c'), 'maghar': ('lorc/bull-horns', '#7a1c18', '#e0c8a0'), 'warsong': ('lorc/battered-axe', '#6a1412', '#f4e8cc'),
}
out, authors = {}, set()
for key, (path, cloth, mark) in CRESTS.items():
    if path.startswith('M'): out[key] = (cloth, mark, path); continue
    svg = subprocess.run(['git', '-C', REPO, 'show', f'HEAD:{path}.svg'], capture_output=True, text=True, check=True).stdout
    out[key] = (cloth, mark, ' '.join(d for d in re.findall(r'<path[^>]*\sd="([^"]+)"', svg) if d != 'M0 0h512v512H0z'))
    authors.add(path.split('/')[0])
lines = ['// The factions\' emblems, their glyphs from game-icons.net (CC BY 3.0), by ' + ', '.join(sorted(authors)) + '. Built by scripts/crests.py; credited in the game.',
         'import type { RepId } from \'../engine/reputation\';', f'export const CREST_AUTHORS = {json.dumps(sorted(authors))};', '/** Each its cloth, its emblem\'s colour and the emblem, on a 512 × 512 view box. */',
         'export const CRESTS: Record<RepId, readonly [cloth: string, mark: string, glyph: string]> = {']
lines += [f"  {k}: ['{c}', '{m}', '{d}']," for k, (c, m, d) in out.items()] + ['};', '']
open('src/ui/crests.ts', 'w').write('\n'.join(lines))
