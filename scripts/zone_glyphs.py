# The symbols for the newer zones' painted icons (scripts/blender/zone_icons.py), from game-icons.net (CC BY 3.0: their
# authors are in the game's Credits). Kept out of src/ui/gameIcons.ts, as the game never draws them flat.
#   python3 scripts/zone_glyphs.py <path to a clone of github.com/game-icons/icons>      (needs svgelements)
import json, os, re, sys
from svgelements import Path

ZONES = {
  'westfall': 'delapouite/windmill',
  'redridge': 'delapouite/stone-bridge',
  'dunmorogh': 'lorc/anvil',
  'lochmodan': 'lorc/sea-serpent',
  'wetlands': 'delapouite/fishing-boat',
  'arathi': 'delapouite/castle-ruins',
  'hillsbrad': 'delapouite/barn',
  'alterac': 'delapouite/ogre',
  'silverpine': 'lorc/pine-tree',
  'tirisfal': 'delapouite/bat',
  'epl': 'lorc/crowned-skull',
  'badlands': 'delapouite/golem-head',
  'searinggorge': 'delapouite/mine-wagon',
  'blastedlands': 'lorc/portal',
  'deadwind': 'lorc/stone-tower',
  'teldrassil': 'caro-asercion/willow-tree',
  'darkshore': 'delapouite/lighthouse',
  'durotar': 'lorc/crossed-axes',
  'mulgore': 'delapouite/bison',
  'thousandneedles': 'delapouite/totem',
  'desolace': 'delapouite/centaur',
  'dustwallow': 'delapouite/spiked-dragon-head',
  'silithus': 'lorc/scarab-beetle',
  'moonglade': 'lorc/stag-head',
  'ragefire': 'lorc/fire-bowl',
  'wailingcaverns': 'delapouite/snake-spiral',
  'cave': 'delapouite/pirate-hat',
  'shadowfang': 'lorc/wolf-head',
  'blackfathom': 'lorc/trident',
  'stockade': 'lorc/handcuffs',
  'gnomeregan': 'lorc/cog',
  'razorfenkraul': 'lorc/boar-tusks',
  'scarletgraveyard': 'lorc/tombstone',
  'scarletlibrary': 'delapouite/bookshelf',
  'scarletarmoury': 'lorc/crossed-swords',
  'scarletcathedral': 'delapouite/church',
  'razorfendowns': 'lorc/tribal-mask',
  'uldaman': 'delapouite/obelisk',
  'zulfarak': 'delapouite/egyptian-temple',
  'maraudon': 'lorc/crystal-cluster',
  'sunkentemple': 'delapouite/aztec-calendar-sun',
  'blackrockdepths': 'lorc/anvil-impact',
  'lowerblackrock': 'delapouite/orc-head',
  'upperblackrock': 'lorc/dragon-spiral',
  'diremauleast': 'delapouite/shambling-mound',
  'diremaulwest': 'lorc/crystal-ball',
  'diremaulnorth': 'lorc/crown',
  'crypt': 'delapouite/skull-staff',
  'stratholmeliving': 'lorc/burning-embers',
  'stratholmedead': 'lorc/ribcage',
  # Northrend's
  'borean': 'delapouite/mammoth',
  'howlingfjord': 'delapouite/drakkar-dragon',
  'dragonblight': 'delapouite/spiked-dragon-head',
  'grizzly': 'delapouite/bear-head',
  'zuldrak': 'delapouite/aztec-calendar-sun',
  'sholazar': 'delapouite/jungle',
  'stormpeaks': 'lorc/peaks',
  'icecrown': 'lorc/skull-mask',
  'crystalsong': 'lorc/floating-crystal',
  'wintergrasp': 'delapouite/siege-tower',
  # Outland's
  'hellfire': 'lorc/magic-portal',
  'zangarmarsh': 'delapouite/mushrooms-cluster',
  'terokkar': 'lorc/raven',
  'nagrand': 'delapouite/floating-platforms',
  'bladesedge': 'delapouite/ogre',
  'netherstorm': 'lorc/rolling-energy',
  'shadowmoon': 'lorc/volcano',
  'ramparts': 'lorc/castle',
  'bloodfurnace': 'delapouite/furnace',
  'shatteredhalls': 'lorc/spiked-armor',
  'slavepens': 'lorc/manacles',
  'underbog': 'lorc/spotted-mushroom',
  'steamvault': 'delapouite/valve',
  'manatombs': 'lorc/crystal-growth',
  'auchenai': 'lorc/coffin',
  'sethekk': 'lorc/bird-mask',
  'shadowlab': 'lorc/sonic-shout',
  'oldhillsbrad': 'lorc/hourglass',
  'blackmorass': 'lorc/time-trap',
  'mechanar': 'lorc/gears',
  'botanica': 'lorc/vine-flower',
  'arcatraz': 'delapouite/prisoner',
  'magisters': 'lorc/sunrise',
}

def absolute(d):
    """In absolute cubics only: Blender's importer misreads arcs and shorthand (scripts/icons.py)."""
    p = Path(d); p.approximate_arcs_with_cubics()
    return re.sub(r'\d+\.\d+', lambda m: f'{float(m.group()):.2f}'.rstrip('0').rstrip('.'), p.d(relative=False, smooth=False)).replace(', ', ',')

out = {}
for zone, icon in ZONES.items():
    svg = open(os.path.join(sys.argv[1], icon + '.svg')).read()
    out[zone] = absolute(' '.join(d for d in re.findall(r'<path[^>]*\sd="([^"]+)"', svg) if d != 'M0 0h512v512H0z'))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'blender/zone_glyphs.json'), 'w'), indent=0)
