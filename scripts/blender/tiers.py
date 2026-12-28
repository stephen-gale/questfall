# The Warrior's to the Shaman's Tier 2, 2.5 and 3 (from Nether Rifts XX, XXX and XL): twenty-seven sets, each sculpted after
# WoW's own of that name from pictures of it (the census: mobs/tiers/reference-brief.md on the `models` branch), our own
# models. Each is a file of its own that the game fetches when it's worn (src/ui/tierSets.ts), not part of the heroes.
#
#   python scripts/blender/tiers.py <hero.glb> <out dir> <class><tier> ...      e.g. knight2 paladin25 mage3
#
# <hero.glb>: the body its class is drawn on (mobs/knight, mobs/rogue or mobs/mage, or a race's). Writes <out>/tier_<class><tier>.glb
# (the pieces, Tier_<slot>, skinned to the rig's bones) and .png (its atlas).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armourkit, tierkit
import gnollkit as K
from tierkit import Kit, Swatches
import tier2
SETS = dict(tier2.SETS)
for m in ('tier0', 'tier25', 'tier3', 'tier4', 'tier5', 'tier6', 'tier7', 'tier8', 'tier9', 'tier9horde', 'crews', 'tier10', 'dread', 'iconic', 'iconic2'):
    try: SETS.update(__import__(m).SETS)
    except ModuleNotFoundError as e:
        if e.name != m: raise

BODY = {'knight': 'Knight', 'paladin': 'Knight', 'dreadknight': 'Knight', 'rogue': 'Rogue', 'archer': 'Rogue', 'druid': 'Rogue', 'mage': 'Mage', 'priest': 'Mage', 'warlock': 'Mage', 'shaman': 'Mage',
        'plate': 'Knight', 'leather': 'Rogue', 'cloth': 'Mage', 'mail': 'Mage'}  # (iconic.py's, by material)
body_of = lambda n: BODY[n.split('_')[0].rstrip('0123456789')]
# How far the human Rogue's and Mage's bodies reach round each bone (armourkit.reach), as leather.py's and cloth.py's.
GIRTH = {'Knight': None,
         'Rogue': {'chest': (0.186, 0.226, 0.179), 'spine': (0.257, 0.254, 0.228), 'hips': (0.331, 0.274, 0.216), 'upperarm.l': (0.105,), 'lowerarm.l': (0.111,), 'hand.l': (0.104,), 'upperleg.l': (0.085,), 'lowerleg.l': (0.096,)},
         'Mage': {'chest': (0.231, 0.202, 0.269), 'spine': (0.238, 0.279, 0.238), 'hips': (0.28, 0.251, 0.261), 'upperarm.l': (0.081,), 'lowerarm.l': (0.113,), 'hand.l': (0.107,), 'upperleg.l': (0.088,), 'lowerleg.l': (0.1,)}}

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT = args[0], args[1]
names = args[2:] or list(SETS)
who = body_of(names[0])
assert all(body_of(n) == who for n in names), 'one body at a time'


def paint(pal):
    sw = pal['sw'] = Swatches(pal['paint'])
    for n, fn in pal['paint'].items(): K.paint(getattr(sw, n), fn)


def build(name, rig, mats):
    pal, fn = SETS[name]; k = Kit(who, rig, mats, pal['sw']); fn(k, pal['sw']); k.finish()
    return armourkit.join_slots(k.objs, 'Tier')


drop = {'Knight': ['Badge_Shield', 'Rectangle_Shield', 'Spike_Shield', '1H_Sword_Offhand', '2H_Sword', 'Knight_Helmet', 'Knight_Cape'],
        'Rogue': ['Knife', 'Knife_Offhand', '1H_Crossbow', 'Throwable'], 'Mage': ['Spellbook', 'Spellbook_open', 'Mage_Hat']}[who]
armourkit.make_sets('tier', SRC, OUT, names, {n: SETS[n][0] for n in names}, paint, build, drop, atlas=(1024, 512), shine=(0.25, 0.48),
                    girth=(f'{who}_Body', f'{who}_ArmLeft', f'{who}_LegLeft'), girth_ref=GIRTH[who])
