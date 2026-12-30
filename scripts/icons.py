# Builds src/ui/gameIcons.ts from game-icons.net (CC BY 3.0: credited in the game's Credits). Each entry is the icon's
# glyph path (the black background square is dropped), drawn on a 512 × 512 view box.
#   python3 scripts/icons.py <path to a clone of github.com/game-icons/icons>
import json, os, re, subprocess, sys
REPO = sys.argv[1]
ICONS = {
  # Abilities
  'strike': 'lorc/broadsword', 'skull': 'lorc/skull-crack',
  # Talents
  'riding': 'delapouite/cavalry', 
  # Gear slots
  'weapon': 'lorc/broadsword', 'head': 'lorc/visored-helm', 'chest': 'lorc/breastplate', 'wrists': 'delapouite/bracer', 'hands': 'delapouite/gauntlet', 'waist': 'lucasms/belt', 'legs': 'delapouite/leg-armor', 'feet': 'lorc/boots',
  'shoulders': 'skoll/pauldrons', 'shield': 'lorc/checked-shield', 'one_axe': 'lorc/stone-axe', 'two_axe': 'lorc/battle-axe', 'one_mace': 'delapouite/flanged-mace', 'one_dagger': 'lorc/plain-dagger',
  'two_mace': 'lorc/spiked-mace', 'two_sword': 'lorc/relic-blade', 'two_spear': 'lorc/barbed-spear',
  # The Archer's: bows and crossbows, and leather
  'ranged_bow': 'lorc/pocket-bow', 'ranged_crossbow': 'carl-olsen/crossbow',
  'l_head': 'lorc/hood', 'l_chest': 'lorc/leather-vest', 'l_hands': 'delapouite/gloves', 'l_legs': 'lorc/trousers', 'l_feet': 'lorc/leather-boot', 'l_shoulders': 'delapouite/shoulder-armor',
  # The Archer's moves
  'quiver': 'delapouite/quiver', 
  # The Mage's: staves and wands, orbs, and cloth
  'ranged_staff': 'lorc/wizard-staff', 'ranged_wand': 'lorc/fairy-wand', 'orb': 'lorc/crystal-ball',
  'c_head': 'lorc/pointy-hat', 'c_chest': 'lorc/robe', 'c_hands': 'delapouite/gloves', 'c_legs': 'lorc/trousers', 'c_feet': 'delapouite/sandal', 'c_shoulders': 'delapouite/cape',
  # The interrupts (2026-12-18)
  'style_bear': 'delapouite/bear-head', 'style_cat': 'lorc/cat',
  # Mail (the Shaman's)
  'm_head': 'lorc/visored-helm', 'm_chest': 'lorc/scale-mail', 'm_hands': 'delapouite/gauntlet', 'm_legs': 'delapouite/leg-armor', 'm_feet': 'lorc/boots', 'm_shoulders': 'skoll/pauldrons',
  # Abilities (the WoW-style kit)
  'heroic': 'lorc/sword-wound', 'execute': 'lorc/decapitation',
  # Fighting styles (the style button)
  'style_shield': 'lorc/checked-shield', 'style_two': 'lorc/broadsword', 'style_dual': 'lorc/crossed-swords',
  # The factions (above each race's name on New character): a lion for the Alliance, crossed axes for the Horde
  'faction_alliance': 'lorc/lion', 'faction_horde': 'lorc/crossed-axes',
  # The zones (their painted icons on the flight master's list: scripts/blender/zone_icons.py)
  'zone_plains': 'lorc/wheat', 'zone_barrens': 'delapouite/oasis', 'zone_haunted': 'lorc/wolf-howl', 'zone_canyons': 'lorc/harpy', 'zone_moonwood': 'lorc/owl',
  'zone_jungle': 'delapouite/tiger-head', 'zone_swamp': 'lorc/frog', 'zone_hinterlands': 'delapouite/griffin-symbol', 'zone_forest': 'lorc/oak', 'zone_desert': 'lorc/scorpion',
  'zone_cove': 'lorc/anchor', 'zone_crater': 'lorc/dinosaur-rex', 'zone_felwood': 'lorc/burning-tree', 'zone_peaks': 'faithtoken/dragon-head', 'zone_plague': 'sbed/death-skull', 'zone_snow': 'lorc/snowflake-1',
  # Menus
  'settings': 'lorc/cog', 'stats': 'delapouite/histogram', 'sound': 'delapouite/speaker', 'muted': 'delapouite/speaker-off', 'start': 'lorc/crossed-swords', 'cloud': 'delapouite/cloud-upload', 'credits': 'delapouite/scroll-quill', 'camera': 'delapouite/video-camera', 'waypoint': 'delapouite/position-marker', 'map': 'lorc/treasure-map', 'trash': 'delapouite/trash-can',
  # Money and the merchant: coins, bags; grey junk from mobs, by what it is (`JUNK` in src/engine/tuning.ts)
  'coins': 'delapouite/two-coins', 'bag': 'lorc/knapsack',
  # An achievement earned: the banner's emblem
  'trophy': 'delapouite/laurels-trophy',
}
def absolute(d):
    """A zone's path in absolute cubics only (no arcs or shorthand): Blender's SVG importer misreads some of those into
    a spike, a stray line across the painted icon (scripts/blender/zone_icons.py). Needs svgelements."""
    from svgelements import Path
    p = Path(d); p.approximate_arcs_with_cubics()
    return re.sub(r'\d+\.\d+', lambda m: f'{float(m.group()):.3f}'.rstrip('0').rstrip('.'), p.d(relative=False, smooth=False)).replace(', ', ',')

out, authors = {}, set()
for key, path in ICONS.items():
    svg = subprocess.run(['git', '-C', REPO, 'show', f'HEAD:{path}.svg'], capture_output=True, text=True, check=True).stdout
    ds = [d for d in re.findall(r'<path[^>]*\sd="([^"]+)"', svg) if d != 'M0 0h512v512H0z']
    out[key] = ' '.join(ds)
    if key.startswith('zone_'): out[key] = absolute(out[key])
    authors.add(path.split('/')[0])
# (and whoever drew the symbols the newer zones' painted icons are made from)
authors |= set(re.findall(r"'\w+': '([\w-]+)/", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'zone_glyphs.py')).read()))
lines = ['// Icons from game-icons.net (CC BY 3.0), by ' + ', '.join(sorted(authors)) + '. Built by scripts/icons.py; credited in the game.',
         '// Each is a glyph path on a 512 × 512 view box, drawn in whatever colour the button wants.',
         f'export const ICON_AUTHORS = {json.dumps(sorted(authors))};',
         'export const GAME_ICONS: Record<string, string> = {']
for k, d in out.items(): lines.append(f"  {k}: '{d}',")
lines += ['};', '',
          '/** An icon\'s path element. */',
          'export const iconPath = (key: string) => `<path d="${GAME_ICONS[key] ?? \'\'}"/>`;',
          '/** An icon as inline SVG, filled with the current colour. */',
          'export const gameIcon = (key: string, cls = \'\') => `<svg class="gi ${cls}" viewBox="0 0 512 512">${iconPath(key)}</svg>`;', '']
open('src/ui/gameIcons.ts', 'w').write('\n'.join(lines))
print(len(out), 'icons;', 'authors:', sorted(authors), round(sum(map(len, out.values())) / 1024), 'KB of paths')
