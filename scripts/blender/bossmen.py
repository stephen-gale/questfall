# Builds the dungeons' human bosses (rift guardians to be: docs/guardians.md) on the Redmask's bodies, so any change to
# the shared body and face carries over. Each is dressed from the pictures of that one character (his reference brief:
# mobs/<form>/reference-brief.md on the models branch), in our own shapes and paint.
#
#   vancleeve   Edwin VanCleeve (the Dead Mines): opens human.blend. The brotherhood's red mask under long black hair, a
#               midnight coat trimmed all over in gold, open on an ivory shirt; a high collar, winged pauldrons, flared
#               cuffs and boots; a broad cutlass in each hand.
#   herod       Herod (the Scarlet armoury): opens human.blend. A closed red helm with a gold cross over the face and
#               white horns, a bare chest, red plate at shoulders, forearms and knees, and a great rune-lit axe.
#   arugal      Archmage Arugal (Shadefang Keep): opens human_caster.blend. A robe near black, edged and girdled in silver,
#               a tall horned silver mitre with a jewel, a black veil over his face, a mantle bristling with green-gold
#               thorns, a staff whose spiked ring holds a green flame.
#   thredd      Bazil Thredd (the Stockades): human.blend. The red mask, long black hair, a breastplate and lames of dull
#               blue steel studded all over, dark red breeches, two pale scimitars.
#   doane       Arcanist Doane (the Scarlet library): human_caster.blend. Bald, a big ginger beard; a rust robe bordered in
#               violet, stiff black and red shoulders winged up at the tips, a staff with a raw green crystal.
#   whitemane   High Inquisitor Whitemayne (the Scarlet cathedral): human_caster.blend. Long white hair under a tall red
#               winged cap edged in gold, a red gown worked in gold, gold-winged shoulders, a staff framing a red gem.
#   gandling    Darkmaster Gandeling (Scholomance's; as in Classic): human_caster.blend. A dark horned cowl, a veil, a black
#               robe with teal stoles, broad pale shoulders, a sceptre of bone closed on a light.
#   caliph      Caliph Scorpidstinger (Tanaris): human.blend. Black hair and beard, saffron leathers under a mail bib, studded
#               brown bracers, a pair of curved knives.
#   nathanos    Nathanus Blightcaller (the East Plaguelands; as in Classic): human.blend. Risen, grey and lamp-eyed in an
#               orange hood, green and orange leathers, cuffs swollen at wrist and shin, a bow on his back and two bone axes.
#
#   python scripts/blender/bossmen.py <dir holding human.blend and human_caster.blend> <out dir> <form>
#
# Writes <out>/<form>.glb (every clip), .blend and _texture.png.
import bpy, math, sys, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import V, Part, rgb, ss, mix, paint, recolour, blade_geo, tube, ball, slab, swatch_uv
import humankit as H
import bosskit as B

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT, FORM = args[0], args[1], args[2]
MEN = {'vancleeve': ['Human_Pauldron_L', 'Human_Pauldron_R', 'Human_Sword'],
       'herod': ['Human_Pauldron_L', 'Human_Pauldron_R', 'Human_Sword', 'Human_MaskTie'],
       'thredd': ['Human_Pauldron_L', 'Human_Pauldron_R', 'Human_Sword'], 'caliph': ['Human_Pauldron_L', 'Human_Pauldron_R', 'Human_Sword', 'Human_Mask', 'Human_MaskTie'],
       'nathanos': ['Human_Pauldron_L', 'Human_Pauldron_R', 'Human_Sword', 'Human_Mask', 'Human_MaskTie'],
       'doane': ['Human_Staff', 'Human_Ember', 'Human_Mantle', 'Human_Mask', 'Human_MaskTie'], 'whitemane': ['Human_Staff', 'Human_Ember', 'Human_Mantle', 'Human_Mask', 'Human_MaskTie'],
       'gandling': ['Human_Staff', 'Human_Ember', 'Human_MaskTie'],
       'arugal': ['Human_Staff', 'Human_Ember', 'Human_MaskTie']}  # (what each sets aside)
assert FORM in MEN
os.makedirs(OUT, exist_ok=True)
PARENT = 'human_caster' if FORM in ('arugal', 'doane', 'whitemane', 'gandling') else 'human'   # (the robed ones on the Firebrand)
mat = K.open_parent(f'{SRC}/{PARENT}.blend', FORM, hide=MEN[FORM], rig_name='Human_Rig', base_mat=PARENT)
rig = K.rig
OB = lambda n: bpy.data.objects[f'Human_{n}']
BODY, HEAD, ARMS, LEGS = OB('Body'), OB('Head'), [OB('ArmLeft'), OB('ArmRight')], [OB('LegLeft'), OB('LegRight')]
SLOT = {s: rig.matrix_world @ rig.data.bones[f'handslot.{s}'].matrix_local for s in 'lr'}
blot = lambda a=0.05: K.blotch(K.SH, K.SW, amt=a)
def both(p, **k): p.build(**k); p.build(mirror=True, **k)
HB, CB, UA = {'head': 1.0}, {'chest': 1.0}, {'upperarm.l': 0.75, 'chest': 0.25}
S_MASK, S_GRIP, S_METAL = (3, 2), (3, 5), (3, 3)   # (the Redmask's own swatches)
S_PLATE, S_CUFF, S_BLADE, S_TRIM, S_CLOTH, S_HORN = (3, 6), (3, 7), (1, 4), (3, 4), (2, 6), (1, 5)
GOLD_D, GOLD, GOLD_L = rgb(122, 80, 24), rgb(236, 190, 88), rgb(255, 236, 170)
STEEL_D, STEEL, STEEL_L = rgb(84, 92, 104), rgb(178, 188, 200), rgb(246, 250, 255)
paint(S_TRIM, lambda u, v: mix(GOLD_D, GOLD, ss(0, 0.8, v)) + (GOLD_L - GOLD)[None, None] * (np.abs(u - 0.5) < 0.08))

# (the Mage's pouch and book come off: nothing of theirs is on any of these belts)
print('POUCHES', B.cull(BODY, lambda c, sw: sw in ((2, 0), (2, 2), (0, 3), (0, 4)) and abs(c.x) > 0.085 and 0.5 < c.z < 0.9))

# (the tied-back hair at the nape goes too: loose locks or a helm hide where it was)
print('BUN', B.cull(HEAD, lambda c, sw: sw in ((0, 1), (1, 1)) and c.y > 0.3 and c.z < 1.42))

def two(d, l, a=0.05): return lambda u, v: mix(d, l, ss(0.0, 0.85, v)) * blot(a)
def metal(d, l, h): return lambda u, v: mix(d, l, ss(0.0, 0.8, v)) + (h - l)[None, None] * (np.abs(u - 0.5) < 0.08)
def edge(l, m, d): return lambda u, v: mix(mix(l, m, ss(0.1, 0.35, v)), d, ss(0.6, 1.0, v) * 0.8) * blot(0.04)
def finish(): K.finish_atlas(f'{FORM}_texture', f'{OUT}/{FORM}_texture.png')

def locks(L=1.0, fringe=True, name='Human_Locks'):
    """Long loose hair: a fringe swept across the brow, broad locks past the cheeks and down the neck."""
    hair = Part(name)
    for x, y, z, dx, dy, l, w in ((0.3, -0.22, 1.72, 0.18, -0.1, 0.42, 0.24), (0.37, -0.08, 1.7, 0.12, 0.0, 0.5, 0.3), (0.37, 0.1, 1.66, 0.08, 0.1, 0.56, 0.3),
                                  (0.28, 0.27, 1.62, 0.05, 0.12, 0.56, 0.3), (0.12, 0.36, 1.62, 0.0, 0.12, 0.6, 0.32)):
        for s in (1, -1):
            blade_geo(hair, (0, 1), (x * s, y, z), V(dx * s, dy, -1), V(-y, x * s, 0) if abs(x) > 0.2 else V(1, 0, 0), l * L, w, t=0.09, bones=HB, bend=V(-0.1 * s, -0.04, 0), profile=(0.8, 1.0, 0.95, 0.55, 0.0))
    if fringe:
        for x, dx, l in ((-0.02, 0.85, 0.36), (0.02, -0.8, 0.3), (-0.1, -0.9, 0.26)):
            blade_geo(hair, (0, 1), (x, -0.33, 1.86), V(dx, -0.28, -0.72), V(0.6, 0, 0.7), l, 0.18, t=0.07, bones=HB, bend=V(0, 0.3, -0.22))
    hair.build(smooth=True)

def beard(sw, L, w=0.13, spread=75, n=9, point=0.35):
    """A beard laid round the jaw from the finished face: broad tufts, longest at the chin, and a moustache."""
    tree = H.tree_of(HEAD); p = Part('Human_Beard')
    def at(a, z):
        d = V(math.sin(a), -math.cos(a), 0); h = tree.ray_cast(V(0, 0.12, z) + d * 2, -d)[0]; return h if h is not None else V(0, 0.12, z) + d * 0.4
    for a in np.linspace(-spread, spread, n):
        r = math.radians(a); k = 1 - abs(a) / spread; q = at(r, 1.4 + 0.1 * (1 - k)); d = V(math.sin(r), -math.cos(r), 0)
        blade_geo(p, sw, q - d * 0.03 + V(0, 0, 0.03), V(-math.sin(r) * 0.35, -0.12, -1), V(math.cos(r), math.sin(r), 0), L * (1 - point + point * k), w, t=0.1, bones=HB, bend=d * 0.1, profile=(0.9, 1.0, 0.85, 0.5, 0.0))
    for s in (1, -1):
        blade_geo(p, sw, at(0.0, 1.46) + V(0.0, -0.02, 0.01), V(s, -0.02, -0.32), V(0, 0.2, 1), 0.2, 0.09, t=0.06, bones=HB, bend=V(0, 0.12, -0.1), profile=(1.0, 0.95, 0.75, 0.4, 0.0))
    p.build(smooth=True)

def sabre(s, sw, prof, grip=S_GRIP, trim=S_TRIM, basket=True, k=1.0):
    """A one-edged blade in hand s, with a guard and (a cutlass) a basket over the knuckles."""
    we = Part('Human_Sabre_' + s.upper()); WB = {f'hand.{s}': 1.0}; S = SLOT[s]; hl = lambda x, y, z: tuple(S @ V(x, y, z))
    tube(we, grip, [hl(0, y, 0) for y in (-0.16, 0.0, 0.16)], [0.036, 0.04, 0.036], WB, sides=6)
    ball(we, trim, hl(0, -0.19, 0), 0.055, WB, rings=4, sides=6)
    tube(we, trim, [hl(0, 0.17, 0.1 * k), hl(0, 0.17, -0.13 * k)], [0.05, 0.045], WB, sides=6)
    if basket: tube(we, trim, [hl(0, 0.17, -0.13), hl(0, 0.03, -0.16), hl(0, -0.12, -0.12), hl(0, -0.18, -0.02)], [0.028] * 4, WB, sides=5)
    B.blade(we, sw, S, prof, WB); we.build()
CUTLASS = [(0.18, 0.05, -0.07), (0.45, 0.06, -0.1), (0.75, 0.1, -0.1), (0.98, 0.17, -0.06), (1.12, 0.25, 0.04), (1.24, 0.36, 0.35)]

def stave(sw, y1=0.95, r=0.036, sides=6):
    """A staff's shaft in his right hand: the part, its weights, and the slot's frame to build its head in."""
    we = Part('Human_BossStaff'); WB = {'hand.r': 1.0}; S = SLOT['r']; hl = lambda x, y, z: tuple(S @ V(x, y, z))
    tube(we, sw, [hl(0, y, 0) for y in np.linspace(-0.8, y1, 4)], [r * 0.95, r * 1.05, r, r * 1.1], WB, sides=sides); return we, WB, hl

def panels(sw, spans, top=0.74, r0=0.3, flare=0.16, name='Human_Tail_L'):
    """Coat tails or a skirt of plates: (from, to, hem height) round the left side in degrees from the front."""
    tl = Part(name)
    for a0, a1, z1 in spans:
        def fn(a, b, a0=a0, a1=a1, z1=z1):
            an = math.radians(a0 + (a1 - a0) * a); r = r0 + flare * (1 - b) ** 0.8
            return V(math.sin(an) * r, -math.cos(an) * r * 0.95, z1 + (top - z1) * b)
        B.shell(tl, sw, fn, 4, 4, 0.022, lambda a, b: {'hips': 0.45 + 0.55 * b, 'upperleg.l': 0.55 - 0.55 * b})
    both(tl)

def cuffs(sw, ra=0.105, rb=0.2, x0=0.74, x1=0.5, boots=0.17, bulge=0.0):
    """Flared cuffs on the forearms and tops to the boots."""
    cf = Part('Human_Cuff_L'); B.cuff(cf, sw, (x0, 0, 1.11), (x1, 0, 1.11), ra, rb, {'lowerarm.l': 1.0}, bulge=bulge); both(cf)
    if boots: bt = Part('Human_BootTop_L'); B.cuff(bt, sw, (0.17, 0.0, 0.1), (0.17, -0.01, 0.33), 0.115, boots, {'lowerleg.l': 1.0}, bulge=bulge, up=(0, -1, 0)); both(bt)

def girdle(sw, z0=0.72, z1=0.88, r0=0.31, r1=0.25, name='Human_Girdle'):
    p = Part(name); B.cuff(p, sw, (0, 0, z0), (0, 0, z1), r0, r1, {'hips': 0.8, 'spine': 0.2}, sides=16, n=2, up=(0, -1, 0)); p.build()

def bib(sw, z0, z1, a0=62, off=0.03, name='Human_Bib'):
    """A breastplate or bib laid on the chest, cast at the body, from z1 down to z0 and a0 degrees either side."""
    tree = H.tree_of(BODY); p = Part(name)
    def fn(a, b):
        t = math.radians(-a0 + 2 * a0 * a); z = z0 + (z1 - z0) * b; d = V(math.sin(t), -math.cos(t), 0); h = tree.ray_cast(V(0, 0, z) + d * 2, -d)[0]
        return (h if h is not None else V(0, 0, z) + d * 0.25) + d * off
    B.shell(p, sw, fn, 8, 5, 0.02, lambda a, b: CB if b > 0.5 else {'chest': 0.5, 'spine': 0.5}); p.build(smooth=True)

if FORM == 'vancleeve':
    NAVY_D, NAVY, NAVY_L = rgb(16, 18, 38), rgb(44, 48, 88), rgb(104, 112, 166)
    BLK_D, BLK = rgb(10, 9, 14), rgb(44, 40, 52)
    IVORY_D, IVORY = rgb(168, 150, 118), rgb(246, 236, 212)
    recolour(0, 1, BLK_D, rgb(66, 60, 80))                       # black hair
    recolour(1, 0, NAVY_D, NAVY_L * 0.9, 0.05)                   # the coat
    recolour(0, 4, GOLD_D, GOLD); recolour(0, 3, GOLD_D, GOLD_L) # its hem, cuffs, buttons and buckle: gold
    recolour(0, 5, BLK_D, BLK)                                   # belt
    recolour(1, 7, NAVY_D * 0.8, NAVY * 0.9, 0.05)               # trousers
    recolour(2, 3, BLK_D, BLK * 1.3, 0.04)                       # boots
    paint((3, 1), lambda u, v: mix(NAVY_D, NAVY, ss(0.0, 0.9, v)) * blot())
    swirl = lambda u, v: (np.abs(np.hypot((u - 0.5) * 1.1, (v - 0.52) * 1.5) - 0.17) < 0.045) * (u < 0.62) * 1.0
    B.rimmed(S_PLATE, NAVY_D, NAVY, GOLD_D, GOLD, w=0.1, light=NAVY_L, mark=swirl)
    B.rimmed(S_CUFF, NAVY_D, NAVY, GOLD_D, GOLD, w=0.17, light=NAVY_L, sides=False)
    S_PLAIN = (2, 5); B.rimmed(S_PLAIN, NAVY_D, NAVY, GOLD_D, GOLD, w=0.1, light=NAVY_L)
    paint(S_CLOTH, lambda u, v: mix(IVORY_D, IVORY, ss(0.0, 0.7, v)) * blot(0.03) * (1 - 0.22 * ss(0.3, 0.5, np.abs(((v * 6) % 1) - 0.5))))
    paint(S_BLADE, lambda u, v: mix(mix(STEEL_L, STEEL, ss(0.1, 0.35, v)), STEEL_D, ss(0.6, 1.0, v) * 0.8) * blot(0.04))
    K.finish_atlas(f'{FORM}_texture', f'{OUT}/{FORM}_texture.png')

    # His hair, loose: a heavy fringe swept across his brow, long locks past his cheeks and down his neck.
    locks()

    # The ivory shirt, where the coat stands open down his chest, between two gold-edged lapels.
    sh = Part('Human_Shirt')
    H.tabard(sh, S_CLOTH, BODY, [(1.25, CB), (1.12, CB), (1.0, {'chest': 0.7, 'spine': 0.3}), (0.9, {'spine': 0.7, 'hips': 0.3})], [0.17, 0.15, 0.11, 0.06], off=0.012)
    sh.build()
    lap = Part('Human_Lapel_L')
    tree = H.tree_of(BODY)
    def front(x, z):
        h = tree.ray_cast(V(x, -2, z), V(0, 1, 0))[0]; return h.y if h else -0.2
    def fn(a, b):
        z = 0.88 + 0.36 * b; x0 = 0.05 + 0.1 * b; x = x0 + a * (0.045 + 0.075 * math.sin(math.pi * min(1, b * 0.75)))
        return V(x, min(front(x, z), front(0.0, z) * (1 - 0.1 * a)) - 0.045 - 0.02 * math.sin(math.pi * a), z)
    B.shell(lap, S_PLAIN, fn, 2, 4, 0.02, lambda a, b: CB if b > 0.4 else {'chest': 0.5, 'spine': 0.5}, ur=(0.0, 0.25))
    both(lap)

    # The high collar, standing open at the front, its points up beside his jaw.
    col = Part('Human_Collar_L')
    def fn(a, b):
        an = math.radians(38 + 142 * a); r = 0.2 + 0.24 * b; pt = 0.3 * math.exp(-((a - 0.28) / 0.22) ** 2)
        return V(math.sin(an) * r * 1.05, 0.02 - math.cos(an) * r * 0.95, 1.2 + (0.13 + pt) * b)
    B.shell(col, S_PLAIN, fn, 6, 2, 0.026, CB, vr=(0.0, 1.0)); both(col, smooth=False)

    # Pauldrons: two lames, the upper one winged, its tip up and out.
    pa = Part('Human_BossPauldron_L')
    B.pauldron(pa, S_PLATE, (0.33, 0, 1.08), 0.27, 24, 74, {'upperarm.l': 1.0}, flare=0.1)
    B.pauldron(pa, S_PLATE, (0.27, 0, 1.13), 0.27, 6, 66, UA, flare=0.2)
    both(pa)

    # Cuffs flaring to the elbow, tall boots with turned-out tops; the coat's tails, open on his legs; the cutlasses.
    cuffs(S_CUFF); panels(S_PLAIN, ((40, 98, 0.2), (92, 172, 0.12)))
    for h in 'rl': sabre(h, S_BLADE, CUTLASS)

if FORM == 'herod':
    RED_D, RED, RED_L = rgb(82, 8, 12), rgb(182, 24, 28), rgb(240, 92, 74)
    SK_D, SK, SK_L = rgb(172, 108, 74), rgb(236, 180, 140), rgb(255, 216, 180)
    LEA_D, LEA = rgb(40, 20, 14), rgb(100, 52, 34)
    S_SKIN = (2, 5)
    recolour(1, 0, RED_D, RED_L, 0.05); recolour(0, 4, GOLD_D, GOLD); recolour(0, 3, GOLD_D, GOLD_L)
    recolour(0, 5, RED_D, RED); recolour(1, 7, RED_D * 0.85, RED * 0.85, 0.05); recolour(2, 3, RED_D * 0.8, RED * 0.8, 0.04)
    paint(S_SKIN, lambda u, v: mix(SK_D, SK, ss(0.0, 0.7, v)) * blot(0.03) + (SK_L - SK)[None, None] * ss(0.8, 1.0, v))
    # the visor: the mask's shell as red steel, a gold cross-bar down it, dark breaths cut either side
    def visor(u, v):
        x = np.abs(u - 0.5); c = mix(RED_D, RED, ss(0.0, 0.8, v)) * blot(0.04)
        c = mix(c, rgb(20, 6, 8) * np.ones_like(c), (x > 0.075) * (x < 0.2) * (np.abs(((v * 5) % 1) - 0.5) < 0.16) * (v > 0.12) * (v < 0.72) * 1.0)
        g = np.clip((x < 0.05) * 1.0 + (np.abs(v - 0.9) < 0.1) + (v < 0.07) + (np.abs(x - 0.235) < 0.012), 0, 1)
        return mix(c, mix(GOLD_D, GOLD, 0.4 + 0.6 * v) + (GOLD_L - GOLD) * (x < 0.015), g)
    paint(S_MASK, visor)
    B.rimmed(S_PLATE, RED_D, RED, GOLD_D, GOLD, w=0.11, light=RED_L)
    B.rimmed(S_CUFF, RED_D, RED, GOLD_D, GOLD, w=0.17, light=RED_L, sides=False)
    # the dome: red, a gold brow band and a gold ridge front to back
    S_DOME = (2, 6)
    paint(S_DOME, lambda u, v: mix(mix(mix(RED_D, RED, ss(0.1, 0.9, v)), RED_L * np.ones((1, 1, 3)), np.exp(-((v - 0.72) / 0.1) ** 2) * 0.3), GOLD * np.ones((1, 1, 3)),
          np.clip((v < 0.2) * 1.0 + (np.minimum(u, 1 - u) < 0.03), 0, 1)))
    BONE_D, BONE, BONE_L = rgb(132, 118, 96), rgb(232, 224, 204), rgb(255, 252, 240)
    paint(S_HORN, lambda u, v: mix(BONE_D, BONE, ss(0.0, 0.5, v)) + (BONE_L - BONE)[None, None] * ss(0.6, 1.0, v))
    # the axe's steel, molten runes burning along its edge
    def axe(u, v):
        c = mix(mix(STEEL_L, STEEL, ss(0.02, 0.2, v)), STEEL_D * 0.6, ss(0.4, 1.0, v)) * blot(0.05)
        rune = (np.abs(v - 0.3 - 0.1 * np.sin(u * 26) * np.sign(np.sin(u * 61))) < 0.05) * (u > 0.1) * (u < 0.9)
        return mix(c, mix(rgb(230, 40, 10), rgb(255, 190, 70), 0.5 + 0.5 * np.sin(u * 33)), rune * 1.0)
    paint(S_BLADE, axe)
    paint(S_GRIP, lambda u, v: mix(LEA_D, LEA, 0.5 + 0.5 * np.sin(v * 60 + u * 6)))
    K.finish_atlas(f'{FORM}_texture', f'{OUT}/{FORM}_texture.png')

    # Bare from the belt up, and to the elbows.
    B.reswatch(BODY, lambda c, n, sw: S_SKIN if sw == (1, 0) and c.z > 0.8 else None)
    B.cull(BODY, lambda c, sw: sw == (0, 3) and c.z > 0.8)
    for a in ARMS: B.reswatch(a, lambda c, n, sw: S_SKIN if sw == (1, 0) else None)
    mu = Part('Human_Chest_L')
    ball(mu, S_SKIN, (0.105, -0.13, 1.1), (0.13, 0.11, 0.1), CB, rings=5, sides=10, v0=0.15)                    # pecs
    ball(mu, S_SKIN, (0.17, 0.09, 1.07), (0.13, 0.13, 0.14), CB, rings=5, sides=8)                              # back
    for z in (0.93, 0.845): ball(mu, S_SKIN, (0.052, -0.175, z), (0.055, 0.055, 0.047), {'spine': 0.7, 'chest': 0.3}, rings=4, sides=8, v0=0.2)
    ball(mu, S_SKIN, (0.36, 0, 1.12), (0.13, 0.115, 0.105), {'upperarm.l': 1.0}, rings=5, sides=8)               # the arm
    both(mu, smooth=True)
    st = Part('Human_Sternum')   # (and over where the coat's buttons were, and the nape)
    for z, r in ((1.09, 0.075), (0.98, 0.07), (0.89, 0.06)): ball(st, S_SKIN, (0, -0.165, z), (r, 0.075, 0.075), CB, rings=4, sides=8, v0=0.2)
    ball(st, S_SKIN, (0, 0.22, 1.32), (0.17, 0.14, 0.17), HB, rings=5, sides=9); st.build(smooth=True)

    # The helm: a dome to the brow over the visor, a crest, and white horns curving out and up from his temples.
    he = Part('Human_Helm')
    H.head_cap(he, S_DOME, HEAD, (0, 0.03, 1.58), 78, 122, HB, off=0.05, na=20, nt=6); he.build(smooth=True)
    cr = Part('Human_Crest')
    B.shell(cr, S_TRIM, lambda a, b: V(0, -0.5 * math.cos(math.radians(150 * a - 18)) + 0.03, 1.56 + 0.47 * math.sin(math.radians(max(0, 150 * a - 18) + 14)) * (0.97 + 0.12 * b)), 8, 1, 0.05, HB)
    cr.build()
    hn = Part('Human_Horn_L')
    ball(hn, S_TRIM, (0.41, -0.05, 1.66), (0.07, 0.1, 0.1), HB, rings=4, sides=8)
    B.horn(hn, S_HORN, [(0.42, -0.05, 1.66), (0.62, -0.02, 1.68), (0.76, 0.0, 1.84), (0.74, 0.02, 2.06)], 0.085, HB, sides=7); both(hn)

    # Plate: shoulders with steel spikes, forearms, a studded belt and war skirt, knees.
    pa = Part('Human_BossPauldron_L')
    B.pauldron(pa, S_PLATE, (0.35, 0, 1.09), 0.27, 24, 72, {'upperarm.l': 1.0}, flare=0.05)
    B.pauldron(pa, S_PLATE, (0.29, 0, 1.14), 0.25, 8, 62, UA, flare=0.05)
    for y, x in ((-0.13, 0.33), (0.0, 0.38), (0.13, 0.33)):
        B.horn(pa, S_HORN, [(x, y, 1.34), (x + 0.08, y * 1.15, 1.45), (x + 0.12, y * 1.25, 1.62)], 0.055, UA)
    both(pa)
    cf = Part('Human_Cuff_L')
    B.cuff(cf, S_CUFF, (0.75, 0, 1.11), (0.48, 0, 1.11), 0.11, 0.185, {'lowerarm.l': 1.0}, bulge=0.02); both(cf)
    bl = Part('Human_WarBelt')
    B.cuff(bl, S_CUFF, (0, 0, 0.68), (0, 0, 0.88), 0.31, 0.275, {'hips': 0.7, 'spine': 0.3}, sides=18, n=2, up=(0, -1, 0))
    ball(bl, S_TRIM, (0, -0.33, 0.76), (0.11, 0.05, 0.1), {'hips': 1.0}, rings=5, sides=10)
    B.shell(bl, S_PLATE, lambda a, b: V((a - 0.5) * 0.3 * (0.55 + 0.45 * b), -0.32 - 0.04 * (1 - b), 0.26 + 0.42 * b), 3, 4, 0.025, lambda a, b: {'hips': 0.7 + 0.3 * b, 'upperleg.l': 0.15 - 0.15 * b, 'upperleg.r': 0.15 - 0.15 * b})
    bl.build()
    ts = Part('Human_Tasset_L')
    for a0, a1 in ((34, 92), (88, 146)):
        def fn(a, b, a0=a0, a1=a1):
            an = math.radians(a0 + (a1 - a0) * a); r = 0.3 + 0.1 * (1 - b)
            return V(math.sin(an) * r, -math.cos(an) * r, 0.36 + 0.34 * b)
        B.shell(ts, S_PLATE, fn, 4, 3, 0.025, lambda a, b: {'hips': 0.5 + 0.5 * b, 'upperleg.l': 0.5 - 0.5 * b})
    both(ts)
    bt = Part('Human_BootTop_L')
    B.cuff(bt, S_CUFF, (0.17, 0.0, 0.1), (0.17, -0.01, 0.31), 0.115, 0.155, {'lowerleg.l': 1.0}, up=(0, -1, 0))
    ball(bt, S_TRIM, (0.17, -0.16, 0.29), (0.07, 0.05, 0.08), {'lowerleg.l': 1.0}, rings=4, sides=7); both(bt)

    # The axe: a long haft, one huge bitten blade, a spike behind it and one at its head.
    we = Part('Human_GreatAxe'); WB = {'hand.r': 1.0}; S = SLOT['r']; hl = lambda x, y, z: tuple(S @ V(x, y, z))
    tube(we, S_GRIP, [hl(0, y, 0) for y in (-0.55, 0.2, 1.12)], [0.036, 0.038, 0.036], WB, sides=6)
    for y, r in ((-0.57, 0.055), (0.72, 0.055), (1.12, 0.055)): tube(we, S_TRIM, [hl(0, y - 0.035, 0), hl(0, y + 0.035, 0)], [r, r], WB, sides=6)
    B.blade(we, S_BLADE, S, [(0.5, -0.36, -0.46), (0.62, -0.12, -0.52), (0.76, -0.02, -0.5), (0.92, -0.02, -0.5), (1.08, -0.1, -0.54), (1.24, -0.38, -0.5)], WB, T=0.045)
    B.horn(we, S_METAL, [hl(0, 0.92, 0.03), hl(0, 0.93, 0.16), hl(0, 0.86, 0.33)], 0.06, WB)
    B.horn(we, S_METAL, [hl(0, 1.12, 0), hl(0, 1.22, 0), hl(0, 1.34, 0)], 0.045, WB)
    we.build()

if FORM == 'arugal':
    AUB_D, AUB, AUB_L = rgb(18, 12, 22), rgb(62, 46, 72), rgb(128, 104, 140)
    SIL_D, SIL, SIL_L = rgb(96, 96, 112), rgb(204, 204, 214), rgb(255, 255, 255)
    LIME_D, LIME, LIME_L = rgb(52, 60, 16), rgb(148, 176, 44), rgb(232, 250, 140)
    S_ROBE, S_MANTLE, S_MITRE, S_THORN, S_WOOD = (3, 6), (3, 7), (2, 6), (1, 5), (1, 4)
    recolour(0, 1, rgb(24, 20, 22), rgb(84, 76, 80)); recolour(1, 0, AUB_D, AUB_L * 0.8, 0.05)
    recolour(0, 4, SIL_D, SIL); recolour(0, 3, SIL_D, SIL_L); recolour(0, 5, SIL_D * 0.8, SIL, 0.03)
    recolour(1, 7, AUB_D, AUB); recolour(2, 3, rgb(40, 18, 12), rgb(110, 54, 36))
    paint((3, 1), lambda u, v: mix(AUB_D, AUB, ss(0.0, 0.9, v)) * blot())
    paint(S_MASK, lambda u, v: mix(rgb(10, 8, 12), rgb(46, 38, 50), ss(0.0, 1.0, v)) * blot(0.06) * (1 - 0.25 * ss(0.3, 0.5, np.abs(((u * 7) % 1) - 0.5))))
    silver = lambda v: mix(SIL_D, SIL_L, 0.35 + 0.65 * v)
    def robe(u, v):   # near black, a silver stole down the front parting toward the hem, a silver swag and hem
        c = mix(AUB_D, AUB, ss(0.0, 0.9, v)) * blot(0.05) * (1 - 0.18 * ss(0.3, 0.5, np.abs(((u * 12) % 1) - 0.5)))
        f = np.minimum(u, 1 - u); at = 0.06
        s_ = (np.abs(f - at) < 0.016) | (np.abs(f - at - 0.04) < 0.008) | (v < 0.09) | (np.abs(v - 0.82 + 0.5 * np.abs(((u * 4) % 1) - 0.5) ** 2) < 0.018)
        return mix(c, silver(v), s_ * 1.0)
    paint(S_ROBE, robe)
    paint(S_MANTLE, lambda u, v: mix(mix(AUB_D, AUB, ss(0.2, 1.0, v)) * blot(0.04), silver(v), 1 - ss(0.14, 0.2, v)))
    def mitre(u, v):  # pale steel, gold-green chasing, a violet jewel over the brow
        c = mix(SIL_D, SIL, ss(0.0, 0.9, v)) * blot(0.05); x = np.abs(u - 0.5)
        c = mix(c, mix(LIME_D, LIME, 0.3 + 0.7 * v), ((np.abs(x - 0.33 * (1 - v)) < 0.035) | (v < 0.1)) * 1.0)
        d = x * 2.6 + np.abs(v - 0.42) * 2.2
        return mix(mix(c, rgb(40, 30, 50) * np.ones_like(c), (d < 0.42) * 1.0), mix(rgb(96, 40, 150), rgb(214, 160, 255), ss(0.3, 0.6, v)), (d < 0.32) * 1.0)
    paint(S_MITRE, mitre)
    paint(S_THORN, lambda u, v: mix(mix(rgb(70, 48, 30), LIME, ss(0.15, 0.7, v)), LIME_L * np.ones((1, 1, 3)), ss(0.7, 1.0, v)) * (1 - 0.3 * (np.abs(u - 0.5) < 0.05)))
    paint(S_WOOD, lambda u, v: mix(rgb(22, 18, 24), rgb(84, 76, 92), 0.5 + 0.5 * np.sin(v * 40)) * (0.8 + 0.2 * ss(0, 0.6, v)))
    S_BAND = (2, 5); B.rimmed(S_BAND, SIL_D, SIL, AUB_D, AUB * 1.4, w=0.13, light=SIL_L, sides=False)
    K.finish_atlas(f'{FORM}_texture', f'{OUT}/{FORM}_texture.png')

    # The mitre: a silver cap, a tall pointed plate at the brow and one behind it, a pair of upright horns.
    mi = Part('Human_Mitre')
    H.head_cap(mi, S_BAND, HEAD, (0, 0.03, 1.58), 76, 112, HB, off=0.045, na=20, nt=6)
    for y0, h, w, k in ((-0.3, 0.62, 0.3, 1.0), (0.0, 0.52, 0.27, 0.0)):
        def fn(a, b, y0=y0, h=h, w=w, k=k):
            x = (a - 0.5) * 2; q = w * (1 - max(0, (b - 0.45) / 0.55) ** 1.5 * 0.97)
            return V(x * q, y0 - 0.1 * k * (1 - x * x) + 0.17 * b * k + 0.12 * x * x * k, 1.68 + (h + 0.04) * b)
        B.shell(mi, S_MITRE, fn, 6, 6, 0.05, HB)
    mi.build()
    hn = Part('Human_Horn_L')
    ball(hn, (3, 4), (0.36, -0.12, 1.76), (0.08, 0.09, 0.08), HB, rings=4, sides=8)
    B.horn(hn, S_BAND, [(0.35, -0.12, 1.76), (0.52, -0.12, 1.9), (0.5, -0.1, 2.18), (0.36, -0.06, 2.5)], 0.09, HB, sides=7); both(hn)
    # the veil, falling from the mask to his breast
    ve = Part('Human_Veil')
    B.shell(ve, S_MASK, lambda a, b: V((a - 0.5) * 0.44 * (0.35 + 0.65 * b), -0.36 - 0.08 * b * (1 - (2 * a - 1) ** 2), 1.02 + 0.32 * b), 4, 4, 0.025, HB); 
    ball(ve, S_MASK, (0, 0.24, 1.32), (0.2, 0.15, 0.17), HB, rings=5, sides=9); ve.build(smooth=True)
    # the stole: a silver collar over the mantle and its two ends down his chest; a broad silver girdle
    st = Part('Human_Stole')
    H.tabard(st, S_BAND, BODY, [(1.16, CB), (1.02, CB), (0.9, {'chest': 0.5, 'hips': 0.5})], [0.09, 0.08, 0.07], off=0.05)
    B.cuff(st, S_BAND, (0, 0, 0.72), (0, 0, 0.88), 0.31, 0.25, {'hips': 0.8, 'spine': 0.2}, sides=16, n=2, up=(0, -1, 0)); st.build()
    # the thorns: a mantle lame on each shoulder, and long green-gold blades fanned up and out of it
    pa = Part('Human_Thorns_L')
    B.pauldron(pa, S_MANTLE, (0.27, 0, 1.12), 0.25, 8, 66, UA, flare=0.08)
    for i, (az, el, L) in enumerate(((-62, 34, 0.42), (-30, 48, 0.56), (4, 58, 0.66), (38, 46, 0.56), (70, 30, 0.42), (-14, 18, 0.4), (24, 14, 0.38))):
        a, b = math.radians(az), math.radians(el); d = V(math.cos(b) * math.cos(a), math.cos(b) * math.sin(a), math.sin(b))
        p = V(0.27, 0, 1.12) + V(d.x * 0.2, d.y * 0.2, d.z * 0.18)
        B.horn(pa, S_THORN, [p, p + d * L * 0.5 + V(0.02, 0, 0.0), p + d * L * 0.85 + V(0, 0, 0.09)], 0.06, UA, sides=5, squash=(1.0, 0.65))
    both(pa)
    # the staff: a dark stave, a broad spiked ring at its head, a green flame inside
    we = Part('Human_RingStaff'); WB = {'hand.r': 1.0}; S = SLOT['r']; hl = lambda x, y, z: tuple(S @ V(x, y, z))
    tube(we, S_WOOD, [hl(0, y, 0) for y in (-0.8, -0.2, 0.4, 0.95)], [0.034, 0.038, 0.036, 0.042], WB, sides=6)
    tube(we, S_BAND, [hl(0, 0.88, 0), hl(0, 0.96, 0)], [0.06, 0.07], WB, sides=7)
    C, R = 1.18, 0.22
    tube(we, S_WOOD, [hl(0, C - math.cos(t) * R, math.sin(t) * R) for t in np.linspace(0, 2 * math.pi, 15)], [0.036] * 15, WB, sides=6, cap_end=False)
    for t in np.radians([60, 105, 150, 180, 210, 255, 300]):
        o = lambda q: hl(0, C - math.cos(t) * q, math.sin(t) * q)
        B.horn(we, S_BAND, [o(R + 0.01), o(R + 0.08), o(R + 0.17)], 0.034, WB, sides=5)
    we.build()
    flame = Part('Human_Flame', K.glow('arugal_glow', (0.45, 1.0, 0.35), 1.0))
    ball(flame, S_THORN, hl(0, C, 0), (0.1, 0.12, 0.1), WB, rings=5, sides=8)
    for x, z, L in ((0.05, 0.02, 0.26), (-0.05, -0.03, 0.22), (0.0, 0.06, 0.34), (0.01, -0.07, 0.3)):
        B.horn(flame, S_THORN, [hl(x, C + 0.03, z), hl(x * 1.6, C + L * 0.6, z * 1.8), hl(x * 0.8, C + L, z)], 0.055, WB, sides=5)
    flame.build(smooth=True)

if FORM == 'thredd':
    BLU_D, BLU, BLU_L = rgb(34, 44, 56), rgb(98, 116, 134), rgb(182, 200, 214)
    WINE_D, WINE = rgb(52, 18, 20), rgb(134, 52, 50)
    recolour(0, 1, rgb(10, 9, 14), rgb(62, 60, 76)); recolour(1, 0, BLU_D, BLU * 1.05, 0.06); recolour(0, 4, rgb(24, 26, 34), rgb(74, 82, 96))
    recolour(0, 3, STEEL_D, STEEL_L); recolour(0, 5, rgb(44, 28, 18), rgb(116, 80, 52)); recolour(1, 7, WINE_D, WINE, 0.06); recolour(2, 3, rgb(34, 36, 40), rgb(104, 108, 112), 0.05)
    paint((3, 1), two(rgb(24, 26, 34), rgb(72, 82, 98)))
    B.rimmed(S_PLATE, BLU_D, BLU, rgb(30, 34, 42), rgb(74, 86, 100), w=0.08, light=BLU_L)
    ys, xs = K.rect(*S_PLATE); u, v = np.meshgrid(np.linspace(0, 1, K.SW), np.linspace(0, 1, K.SH)); m = np.hypot(((u * 11) % 1) - 0.5, (v - 0.25) * 9) < 0.3
    K.px[ys, xs, :3] = np.where(m[..., None], rgb(222, 232, 240), K.px[ys, xs, :3])   # (rivets along each lame's hem)
    B.rimmed(S_CUFF, BLU_D, BLU, rgb(60, 24, 24), WINE, w=0.17, light=BLU_L, sides=False)
    paint(S_BLADE, edge(rgb(250, 254, 255), rgb(176, 208, 226), rgb(78, 104, 130))); paint(S_TRIM, metal(STEEL_D * 0.7, STEEL, STEEL_L))
    finish(); locks(); B.reswatch(BODY, lambda c, n, sw: (1, 7) if sw in ((1, 0), (0, 4)) and c.z < 0.6 else None)   # (breeches, not a coat)
    bib(S_PLATE, 0.86, 1.2, 70); girdle((0, 5), 0.61, 0.75, 0.325, 0.3); bk = Part('Human_Buckle'); ball(bk, S_TRIM, (0, -0.33, 0.68), (0.085, 0.04, 0.07), {'hips': 1.0}, rings=4, sides=8); bk.build()
    pa = Part('Human_BossPauldron_L')
    B.pauldron(pa, S_PLATE, (0.39, 0, 1.05), 0.25, 30, 72, {'upperarm.l': 1.0}, flare=0.06)
    B.pauldron(pa, S_PLATE, (0.34, 0, 1.1), 0.265, 18, 72, {'upperarm.l': 1.0}, flare=0.08)
    B.pauldron(pa, S_PLATE, (0.27, 0, 1.14), 0.26, 4, 66, UA, flare=0.1); both(pa)
    cuffs(S_CUFF, boots=0.175); panels(S_PLATE, ((52, 118, 0.42),), flare=0.1, name='Human_Tasset_L')
    for h in 'rl': sabre(h, S_BLADE, CUTLASS, basket=False, k=1.3)

if FORM == 'caliph':
    SAF_D, SAF, SAF_L = rgb(96, 58, 8), rgb(214, 158, 34), rgb(255, 222, 112)
    BRN_D, BRN = rgb(44, 20, 10), rgb(122, 66, 34)
    recolour(0, 0, rgb(150, 92, 58), rgb(214, 156, 112)); recolour(2, 7, rgb(150, 92, 58), rgb(214, 156, 112)); recolour(0, 1, rgb(14, 12, 14), rgb(62, 56, 62))
    recolour(1, 0, SAF_D, SAF_L * 0.92, 0.07); recolour(0, 4, BRN_D, BRN); recolour(0, 3, GOLD_D, GOLD_L); recolour(0, 5, BRN_D, BRN * 1.2); recolour(1, 7, SAF_D * 0.9, SAF * 0.85, 0.07); recolour(2, 3, BRN_D, BRN, 0.05)
    paint((3, 1), two(rgb(150, 92, 58), rgb(214, 156, 112), 0.03))   # bare forearms
    def mail(u, v):
        r = (np.hypot(((u * 9 + 0.5 * (np.floor(v * 12) % 2)) % 1) - 0.5, ((v * 12) % 1) - 0.5)); c = mix(rgb(84, 74, 60), rgb(238, 226, 196), 1 - ss(0.05, 0.2, np.abs(r - 0.32)))
        return mix(c, mix(GOLD_D, GOLD, v), ((v > 0.9) | (v < 0.07)) * 1.0)
    paint(S_CLOTH, mail)
    B.rimmed(S_PLATE, SAF_D, SAF, BRN_D, BRN, w=0.1, light=SAF_L)
    B.rimmed(S_CUFF, BRN_D, BRN, GOLD_D, GOLD, w=0.15, sides=False)
    ys, xs = K.rect(*S_CUFF); u, v = np.meshgrid(np.linspace(0, 1, K.SW), np.linspace(0, 1, K.SH)); m = np.hypot(((u * 8) % 1) - 0.5, (v - 0.5) * 6) < 0.3
    K.px[ys, xs, :3] = np.where(m[..., None], rgb(250, 236, 200), K.px[ys, xs, :3])
    paint(S_BLADE, edge(rgb(255, 255, 240), rgb(226, 222, 190), rgb(130, 124, 92)))
    finish(); locks(1.1, fringe=False); beard((0, 1), 0.3, w=0.13, spread=62, point=0.55)
    bib(S_CLOTH, 0.94, 1.22, 60)
    nk = Part('Human_Fangs')   # (a necklace of stings over the mail)
    tube(nk, (0, 5), [(math.sin(t) * 0.24, -0.02 - math.cos(t) * 0.27, 1.24 - 0.1 * math.cos(t)) for t in np.linspace(-1.5, 1.5, 9)], [0.02] * 9, CB, sides=5)
    for t in (-0.7, -0.35, 0.0, 0.35, 0.7):
        q = V(math.sin(t) * 0.24, -0.04 - math.cos(t) * 0.27, 1.23 - 0.1 * math.cos(t)); B.horn(nk, S_BLADE, [q, q + V(0, -0.05, -0.06), q + V(0, -0.02, -0.15)], 0.032, CB, sides=5)
    nk.build()
    pa = Part('Human_BossPauldron_L')
    B.pauldron(pa, S_PLATE, (0.35, 0, 1.08), 0.22, 26, 74, {'upperarm.l': 1.0}, flare=0.03); B.pauldron(pa, S_PLATE, (0.29, 0, 1.12), 0.23, 8, 66, UA, flare=0.05); both(pa)
    cuffs(S_CUFF, ra=0.1, rb=0.17, boots=0.17); panels(S_PLATE, ((28, 84, 0.34), (80, 150, 0.24)), flare=0.13)
    sash = Part('Human_Sash')
    B.cuff(sash, (0, 5), (0, 0, 0.7), (0, 0, 0.83), 0.31, 0.285, {'hips': 1.0}, sides=16, n=2, up=(0, -1, 0)); ball(sash, S_TRIM, (0, -0.32, 0.76), (0.08, 0.04, 0.07), {'hips': 1.0}, rings=4, sides=9); sash.build()
    for h in 'rl': sabre(h, S_BLADE, [(0.17, 0.05, -0.06), (0.34, 0.07, -0.06), (0.52, 0.02, -0.12), (0.7, -0.08, -0.21), (0.86, -0.25, -0.26)], basket=False)

if FORM == 'nathanos':
    ORG_D, ORG, ORG_L = rgb(104, 48, 10), rgb(218, 124, 36), rgb(255, 196, 104)
    GRN_D, GRN, GRN_L = rgb(20, 52, 26), rgb(58, 122, 58), rgb(136, 190, 116)
    GR_D, GR = rgb(92, 92, 108), rgb(186, 186, 192)
    BON_D, BON, BON_L = rgb(120, 104, 76), rgb(226, 212, 176), rgb(255, 250, 228)
    recolour(0, 0, GR_D, GR); recolour(2, 7, GR_D, GR); recolour(0, 1, rgb(40, 38, 44), rgb(96, 92, 98)); recolour(0, 2, rgb(230, 190, 40), rgb(255, 250, 150))
    recolour(1, 0, GRN_D, GRN_L, 0.06); recolour(0, 4, ORG_D, ORG); recolour(0, 3, BON_D, BON_L); recolour(0, 5, ORG_D * 0.8, ORG * 0.85); recolour(1, 7, rgb(70, 40, 18), rgb(168, 104, 52), 0.07); recolour(2, 3, GR_D, GR, 0.05)
    paint((3, 1), two(GRN_D, GRN))
    paint(S_CLOTH, lambda u, v: mix(mix(rgb(158, 146, 116), rgb(246, 240, 218), ss(0.1, 0.9, v)) * blot(0.05), ORG * np.ones((1, 1, 3)), ((np.abs(np.abs(u - 0.5) - 0.42 * np.sin(v * 3)) < 0.03) | (v < 0.06)) * 1.0))
    B.rimmed(S_PLATE, GRN_D, GRN, ORG_D, ORG, w=0.17, light=GRN_L); B.rimmed(S_CUFF, ORG_D, ORG, rgb(76, 30, 8), rgb(160, 80, 24), w=0.15, light=ORG_L, sides=False)
    S_HOOD = (2, 5); paint(S_HOOD, lambda u, v: mix(ORG_D, ORG, ss(0.0, 0.9, v)) * 0.92 * blot(0.08))
    paint(S_BLADE, edge(BON_L, BON, BON_D)); paint(S_HORN, two(BON_D, BON)); paint(S_TRIM, metal(BON_D, BON, BON_L)); finish()
    # the hood: close over the skull, peaked a little behind, falling round his neck to the shoulders
    ho = Part('Human_Hood'); H.head_cap(ho, S_HOOD, HEAD, (0, 0.03, 1.55), 74, 128, HB, off=0.06, na=22, nt=7)
    def fn(a, b):
        t = math.radians(52 + 256 * a); r = 0.36 + 0.06 * ss(0.3, 0.9, b) + 0.1 * (1 - ss(0.0, 0.35, b))
        return V(math.sin(t) * r, 0.05 - math.cos(t) * r * 1.02, 1.16 + 0.5 * b)
    B.shell(ho, S_HOOD, fn, 14, 4, 0.03, lambda a, b: HB if b > 0.4 else {'head': 0.4, 'chest': 0.6}); blade_geo(ho, S_HOOD, (0, 0.36, 1.78), V(0, 0.45, -1), V(1, 0, 0), 0.5, 0.42, t=0.2, bones=HB, bend=V(0, 0.1, 0), profile=(0.6, 1.0, 0.85, 0.5, 0.0)); ho.build(smooth=True)
    bib(S_CLOTH, 0.88, 1.22, 58)
    pa = Part('Human_BossPauldron_L')
    B.pauldron(pa, S_PLATE, (0.37, 0, 1.07), 0.23, 28, 74, {'upperarm.l': 1.0}, flare=0.05); B.pauldron(pa, S_PLATE, (0.29, 0, 1.13), 0.25, 8, 66, UA, flare=0.14); both(pa)
    cuffs(S_CUFF, ra=0.125, rb=0.16, bulge=0.06, x1=0.52, boots=0.16); girdle(S_CUFF, 0.61, 0.76, 0.33, 0.3)
    ks = Part('Human_ShinBones_L')
    for z in (0.2, 0.3): B.horn(ks, S_HORN, [(0.17, -0.2, z), (0.17, -0.27, z + 0.04), (0.17, -0.29, z + 0.13)], 0.045, {'lowerleg.l': 1.0}, sides=5)
    both(ks); panels(S_PLATE, ((58, 124, 0.38),), flare=0.09, name='Human_Tasset_L')
    # his bow, slung across his back, and a quiver
    bw = Part('Human_BackBow'); W = lambda x, z, y=0.4: (x * 0.8 - z * 0.45, y, 0.98 + x * 0.45 + z * 0.8)
    tube(bw, (0, 5), [W(0.16 * math.cos(t) + 0.02, 0.66 * math.sin(t)) for t in np.linspace(-1.5, 1.5, 11)], [0.018, 0.026, 0.034, 0.038, 0.04, 0.046, 0.04, 0.038, 0.034, 0.026, 0.018], CB, sides=6)
    tube(bw, S_HORN, [W(0.03, -0.655), W(0.03, 0.655)], [0.008, 0.008], CB, sides=4)
    tube(bw, S_CUFF, [(-0.16, 0.36, 0.78), (0.1, 0.36, 1.3)], [0.075, 0.09], CB, sides=8)
    for dx, dy in ((0, 0), (0.05, 0.02), (-0.04, 0.03), (0.01, -0.04)): blade_geo(bw, S_HORN, (0.11 + dx, 0.36 + dy, 1.28), V(0.45, 0, 0.9), V(1, 0, -0.5), 0.24, 0.07, t=0.02, bones=CB, profile=(0.3, 0.3, 0.9, 1.0, 0.6))
    bw.build()
    for h in 'rl':   # the axes: bone blades lashed to a short haft, a rag on each
        we = Part('Human_Axe_' + h.upper()); WB = {f'hand.{h}': 1.0}; S = SLOT[h]; hl = lambda x, y, z: tuple(S @ V(x, y, z))
        tube(we, S_GRIP, [hl(0, -0.25, 0), hl(0, 0.2, 0), hl(0, 0.72, 0)], [0.034, 0.036, 0.034], WB, sides=6)
        B.blade(we, S_BLADE, S, [(0.32, -0.12, -0.36), (0.42, -0.04, -0.36), (0.55, -0.01, -0.33), (0.68, -0.03, -0.36), (0.8, -0.14, -0.44)], WB, T=0.035)
        B.horn(we, S_HORN, [hl(0, 0.56, 0.02), hl(0, 0.6, 0.12), hl(0, 0.55, 0.24)], 0.05, WB); tube(we, S_CUFF, [hl(0, 0.4, 0), hl(0, 0.66, 0)], [0.05, 0.05], WB, sides=6); we.build()

if FORM == 'doane':
    RST_D, RST, RST_L = rgb(76, 22, 8), rgb(184, 74, 28), rgb(240, 140, 74)
    VIO_D, VIO, VIO_L = rgb(48, 22, 66), rgb(136, 84, 168), rgb(214, 176, 238)
    GIN_D, GIN = rgb(116, 48, 14), rgb(222, 128, 52); BRN_D, BRN = rgb(50, 28, 16), rgb(122, 76, 46)
    recolour(0, 1, GIN_D, GIN); recolour(1, 0, RST_D, RST_L, 0.06); recolour(0, 4, VIO_D, VIO); recolour(0, 3, STEEL_D, STEEL_L); recolour(0, 5, VIO_D, VIO); recolour(2, 3, rgb(30, 26, 26), rgb(84, 74, 70))
    paint((3, 1), two(RST_D, RST))
    def robe(u, v):
        c = mix(RST_D, RST, ss(0.0, 0.9, v)) * blot(0.05); f = np.minimum(u, 1 - u); c = mix(c, mix(BRN_D, BRN, v) * blot(0.05), (f < 0.085) * 1.0)
        g = (np.abs(f - 0.085) < 0.012) | (np.abs(f - 0.17) < 0.007) | (v < 0.05) | (np.abs(v - 0.1) < 0.012) | ((f < 0.05) & (np.abs(v - 0.22) < 0.05) & (np.abs(((u * 30) % 1) - 0.5) < 0.3))
        return mix(c, mix(VIO_D, VIO_L, 0.4 + 0.5 * v), g * 1.0)
    paint((3, 6), robe)
    S_WING, S_SASH, S_STAFF, S_STOLE = (2, 4), (2, 5), (1, 4), (2, 6)
    B.rimmed(S_WING, rgb(16, 12, 18), rgb(56, 46, 58), VIO_D, VIO, w=0.13); ys, xs = K.rect(*S_WING); u, v = np.meshgrid(np.linspace(0, 1, K.SW), np.linspace(0, 1, K.SH)); m = (np.abs(u - 0.5) < 0.2) & (np.abs(v - 0.5) < 0.24) & (np.abs(u - 0.5) + np.abs(v - 0.5) < 0.32)
    K.px[ys, xs, :3] = np.where(m[..., None], rgb(196, 40, 36) * (0.7 + 0.4 * v[..., None]), K.px[ys, xs, :3])
    B.rimmed(S_SASH, VIO_D, VIO, rgb(40, 18, 56), rgb(96, 56, 122), w=0.16, light=VIO_L, sides=False); B.rimmed(S_STOLE, BRN_D, BRN, VIO_D, VIO, w=0.1)
    paint(S_STAFF, metal(rgb(66, 58, 60), rgb(186, 176, 172), rgb(250, 244, 236))); paint((1, 5), lambda u, v: mix(rgb(20, 140, 60), rgb(170, 255, 190), v)); finish()
    # bald: his crown takes the skin, a fringe of ginger from ear to ear behind, and the beard
    B.reswatch(HEAD, lambda c, n, sw: (0, 0) if sw in ((0, 1), (1, 1)) and not (c.y < -0.27 and c.z < 1.7) else None)
    B.swell(HEAD, lambda c, sw: c.z > 1.45 and not (c.y < -0.27 and c.z < 1.7), (0, 0.04, 1.5), (0.95, 0.95, 0.97))
    fr = Part('Human_HairFringe')
    tube(fr, (0, 1), [(math.sin(t) * 0.355, 0.05 - math.cos(t) * 0.36, 1.52 + 0.03 * math.sin(t * 5)) for t in np.radians(np.linspace(82, 278, 13))], [0.04, 0.07, 0.085, 0.09, 0.09, 0.09, 0.09, 0.09, 0.09, 0.09, 0.085, 0.07, 0.04], HB, sides=7); fr.build(smooth=True)
    ball_ = Part('Human_Nape'); ball(ball_, (0, 0), (0, 0.24, 1.36), (0.2, 0.17, 0.2), HB, rings=5, sides=9); ball_.build(smooth=True)
    beard((0, 1), 0.34, w=0.17, spread=84, n=11, point=0.4)
    st = Part('Human_Stole')
    H.tabard(st, S_STOLE, BODY, [(1.2, CB), (1.06, CB), (0.9, {'chest': 0.5, 'hips': 0.5}), (0.72, {'hips': 1.0})], [0.15, 0.15, 0.14, 0.13], off=0.03); st.build()
    girdle(S_SASH, 0.73, 0.85)
    pa = Part('Human_Wings_L'); B.pauldron(pa, S_WING, (0.33, 0, 1.09), 0.24, 22, 70, {'upperarm.l': 1.0}, flare=0.12); B.pauldron(pa, S_WING, (0.27, 0, 1.14), 0.25, 4, 58, UA, flare=0.26); both(pa)
    cl = Part('Human_Collar_L')
    def fn(a, b):
        t = math.radians(50 + 130 * a); r = 0.22 + 0.17 * b; return V(math.sin(t) * r, 0.03 - math.cos(t) * r, 1.2 + 0.2 * b)
    B.shell(cl, S_WING, fn, 5, 2, 0.024, CB); both(cl); cuffs(S_SASH, ra=0.12, rb=0.17, x0=0.76, x1=0.62, boots=0)
    we, WB, hl = stave(S_STAFF, 0.95)
    for y in (0.6, 0.93): tube(we, S_SASH, [hl(0, y - 0.04, 0), hl(0, y + 0.04, 0)], [0.05, 0.065], WB, sides=7)
    for t in np.radians([0, 120, 240]): B.horn(we, S_STAFF, [hl(math.cos(t) * 0.05, 0.94, math.sin(t) * 0.05), hl(math.cos(t) * 0.15, 1.06, math.sin(t) * 0.15), hl(math.cos(t) * 0.12, 1.24, math.sin(t) * 0.12)], 0.035, WB, sides=5)
    we.build(); cr = Part('Human_Crystal', K.glow('doane_glow', (0.25, 1.0, 0.45), 0.9))
    tube(cr, (1, 5), [hl(0, 0.96, 0), hl(0.01, 1.12, 0), hl(0, 1.2, 0.01), hl(0, 1.46, 0)], [0.05, 0.105, 0.095, 0.0], WB, sides=6); cr.build()

if FORM == 'whitemane':
    RED_D, RED, RED_L = rgb(84, 8, 14), rgb(188, 24, 34), rgb(244, 92, 84); BLK_D, BLK = rgb(16, 10, 14), rgb(60, 44, 50)
    recolour(0, 0, rgb(206, 150, 132), rgb(252, 220, 206)); recolour(2, 7, RED_D, RED); recolour(0, 1, rgb(150, 150, 172), rgb(255, 255, 255))
    recolour(1, 0, RED_D, RED_L * 0.9, 0.04); recolour(0, 4, GOLD_D, GOLD); recolour(0, 3, GOLD_D, GOLD_L); recolour(0, 5, BLK_D, BLK); recolour(2, 3, RED_D, RED)
    paint((3, 1), two(RED_D, RED))
    fil = lambda u, v: (np.abs(np.sin(v * 22) * 0.05 * (1 + v) - np.minimum(u, 1 - u) + 0.03) < 0.011) | (np.abs(np.sin(v * 22 + math.pi) * 0.05 * (1 + v) - np.minimum(u, 1 - u) + 0.03) < 0.011)
    def robe(u, v):
        c = mix(RED_D, RED, ss(0.0, 0.9, v)) * blot(0.05) * (1 - 0.2 * ss(0.3, 0.5, np.abs(((u * 10) % 1) - 0.5))); f = np.minimum(u, 1 - u)
        c = mix(c, mix(BLK_D, BLK, v), (f < 0.1) * 1.0); g = fil(u, v) & (f < 0.09) | (np.abs(f - 0.1) < 0.011) | (v < 0.07)
        return mix(c, mix(GOLD_D, GOLD_L, 0.4 + 0.5 * v), g * 1.0)
    paint((3, 6), robe)
    S_WING, S_CAP, S_BAND, S_STAFF, S_FRONT = (2, 4), (2, 5), (3, 7), (1, 4), (2, 6)
    B.rimmed(S_WING, RED_D, RED, GOLD_D, GOLD, w=0.17, light=RED_L)
    curl = lambda u, v: (np.abs(np.hypot((np.abs(((u * 4) % 1) - 0.5) - 0.22) * 1.0, (v - 0.45) * 1.5) - 0.17) < 0.05) * 1.0
    B.rimmed(S_CAP, RED_D, RED, GOLD_D, GOLD, w=0.12, light=RED_L, sides=False, mark=curl); B.rimmed(S_BAND, BLK_D, BLK, GOLD_D, GOLD, w=0.17, sides=False)
    B.rimmed(S_FRONT, RED_D, RED, GOLD_D, GOLD, w=0.08, mark=lambda u, v: (np.abs(np.abs(u - 0.5) - 0.13 - 0.12 * np.sin(v * 13)) < 0.035) * 1.0)
    paint(S_STAFF, two(RED_D * 0.7, RED * 0.8)); paint((1, 5), lambda u, v: mix(rgb(255, 60, 20), rgb(255, 220, 130), v)); finish()
    B.swell(HEAD, lambda c, sw: sw == (0, 0) and abs(c.x) < 0.07 and c.y < -0.36 and 1.46 < c.z < 1.62, (0, -0.33, 1.5), (0.62, 0.5, 0.7))   # (a finer nose)
    # white hair to her shoulder blades, under a tall red cap that stands up in two wings either side of the brow
    locks(1.35, fringe=False); nh = Part('Human_NapeHair'); ball(nh, (0, 1), (0, 0.24, 1.36), (0.26, 0.18, 0.24), HB, rings=5, sides=9); nh.build(smooth=True)
    cap = Part('Human_Cap')
    def fn(a, b):
        t = 2 * math.pi * a; pk = max(0.0, 1 - abs(abs(math.degrees(t if t < math.pi else t - 2 * math.pi)) - 62) / 58); r = 0.4 + 0.11 * b * (0.5 + pk)
        return V(math.sin(t) * r, 0.06 - math.cos(t) * r * 1.08, 1.7 + b * (0.2 + 0.36 * pk ** 1.3) + 0.04 * math.cos(t) * (1 - b))
    B.shell(cap, S_CAP, fn, 24, 4, 0.03, HB); H.head_cap(cap, S_STAFF, HEAD, (0, 0.03, 1.58), 62, 78, HB, off=0.05, na=20, nt=4)
    ball(cap, S_TRIM, (0, -0.4, 1.83), (0.075, 0.05, 0.1), HB, rings=5, sides=8); cap.build()
    st = Part('Human_Stole'); H.tabard(st, S_FRONT, BODY, [(1.22, CB), (1.06, CB), (0.9, {'chest': 0.5, 'hips': 0.5}), (0.78, {'hips': 1.0})], [0.15, 0.17, 0.13, 0.12], off=0.02); st.build(); girdle(S_BAND, 0.74, 0.85)
    pa = Part('Human_Wings_L'); B.pauldron(pa, S_WING, (0.31, 0, 1.1), 0.22, 18, 70, {'upperarm.l': 1.0}, flare=0.1); B.pauldron(pa, S_WING, (0.26, 0, 1.14), 0.22, 2, 58, UA, flare=0.26); both(pa)
    cuffs(S_BAND, ra=0.1, rb=0.13, x0=0.76, x1=0.66, boots=0)
    ab = Part('Human_ArmBand_L'); B.cuff(ab, S_BAND, (0.53, 0, 1.11), (0.46, 0, 1.11), 0.112, 0.118, {'lowerarm.l': 1.0}, n=2); both(ab)
    we, WB, hl = stave(S_STAFF, 0.98)
    for y in (0.2, 0.55, 0.9): tube(we, S_TRIM, [hl(0, y - 0.03, 0), hl(0, y + 0.03, 0)], [0.05, 0.05], WB, sides=6)
    C, R = 1.24, 0.25   # a gold diamond frame, a flare at each corner
    P = [(C - R, 0), (C, R), (C + R, 0), (C, -R)]
    for (y0, z0), (y1, z1) in zip(P, P[1:] + P[:1]): tube(we, S_TRIM, [hl(0, y0, z0), hl(0, y1, z1)], [0.045, 0.045], WB, sides=6)
    for y, z in P[1:]: B.horn(we, S_TRIM, [hl(0, y, z), hl(0, C + (y - C) * 1.35, z * 1.35), hl(0, C + (y - C) * 1.75, z * 1.75)], 0.06, WB, sides=5)
    we.build(); gm = Part('Human_Gem', K.glow('whitemane_glow', (1.0, 0.25, 0.12), 0.9)); ball(gm, (1, 5), hl(0, C, 0), (0.1, 0.13, 0.1), WB, rings=4, sides=6); gm.build()

if FORM == 'gandling':
    BLK_D, BLK, BLK_L = rgb(16, 14, 18), rgb(62, 56, 60), rgb(130, 122, 126); TEA_D, TEA, TEA_L = rgb(8, 52, 62), rgb(38, 134, 146), rgb(130, 214, 214)
    BON_D, BON, BON_L = rgb(118, 100, 66), rgb(224, 208, 164), rgb(255, 250, 226); SIL_D, SIL, SIL_L = rgb(84, 86, 90), rgb(200, 200, 194), rgb(255, 255, 248)
    recolour(0, 0, rgb(150, 132, 140), rgb(216, 200, 200)); recolour(2, 7, rgb(20, 16, 20), rgb(62, 52, 58)); recolour(0, 1, rgb(20, 18, 20), rgb(70, 64, 68)); recolour(1, 0, BLK_D, BLK_L, 0.05); recolour(0, 4, SIL_D, SIL); recolour(0, 3, SIL_D, SIL_L); recolour(0, 5, BLK_D, BLK); recolour(2, 3, BLK_D, BLK)
    paint((3, 1), two(BLK_D, BLK)); paint(S_MASK, lambda u, v: mix(rgb(60, 46, 60), rgb(168, 146, 156), ss(0.0, 0.9, v)) * blot(0.05) * (1 - 0.2 * ss(0.3, 0.5, np.abs(((u * 7) % 1) - 0.5))))
    def robe(u, v):
        c = mix(BLK_D, BLK, ss(0.0, 0.9, v)) * blot(0.05) * (1 - 0.18 * ss(0.3, 0.5, np.abs(((u * 12) % 1) - 0.5))); f = np.minimum(u, 1 - u)
        s_ = (f > 0.045) & (f < 0.15) & (v > 0.1); c = mix(c, mix(TEA_D, TEA, ss(0, 0.8, v)) * blot(0.04), s_ * 1.0)
        return mix(c, mix(SIL_D, SIL, 0.4 + 0.6 * v), ((np.abs(f - 0.045) < 0.008) | (np.abs(f - 0.15) < 0.01) | (v < 0.06) | (np.abs(v - 0.1) < 0.01)) * 1.0)
    paint((3, 6), robe); paint((3, 7), two(BLK_D, BLK))
    S_SHO, S_COWL, S_STOLE, S_BAND = (2, 4), (2, 5), (2, 6), (1, 4)
    B.rimmed(S_SHO, SIL_D, SIL, BLK_D, BLK, w=0.1, light=SIL_L); paint(S_COWL, lambda u, v: mix(rgb(20, 14, 24), rgb(86, 70, 88), ss(0.0, 0.9, v)) * blot(0.05))
    B.rimmed(S_STOLE, TEA_D, TEA, SIL_D, SIL, w=0.12, light=TEA_L); B.rimmed(S_BAND, SIL_D, SIL, BLK_D, BLK, w=0.16, sides=False)
    paint(S_HORN, two(BON_D, BON_L)); finish()
    # the cowl: a peaked black cap, its rim a pale band, and two horns that rise from the temples and lean together
    co = Part('Human_Cowl'); H.head_cap(co, S_COWL, HEAD, (0, 0.03, 1.58), 76, 125, HB, off=0.05, na=22, nt=7)
    ball(co, S_COWL, (0, 0.26, 1.34), (0.24, 0.18, 0.2), HB, rings=5, sides=9); B.horn(co, S_COWL, [(0, -0.18, 1.9), (0, -0.16, 2.12), (0, -0.04, 2.34)], 0.2, HB, sides=8)
    co.build(smooth=True)
    hn = Part('Human_Horn_L'); ball(hn, S_BAND, (0.36, -0.1, 1.76), (0.08, 0.09, 0.08), HB, rings=4, sides=8)
    B.horn(hn, (0, 5), [(0.35, -0.1, 1.76), (0.55, -0.12, 1.92), (0.55, -0.14, 2.2), (0.34, -0.14, 2.42)], 0.095, HB, sides=7); both(hn)
    ve = Part('Human_Veil'); B.shell(ve, S_MASK, lambda a, b: V((a - 0.5) * 0.42 * (0.45 + 0.55 * b), -0.36 - 0.08 * b * (1 - (2 * a - 1) ** 2), 1.06 + 0.28 * b), 4, 4, 0.025, HB); ve.build(smooth=True)
    st = Part('Human_Stole_L'); tree = H.tree_of(BODY)
    def fn(a, b):
        z = 0.74 + 0.5 * b; q = 0.06 + 0.03 * b + 0.11 * a; h = tree.ray_cast(V(q, -2, z), V(0, 1, 0))[0]; return V(q, (h.y if h else -0.22) - 0.05, z)
    B.shell(st, S_STOLE, fn, 2, 5, 0.02, lambda a, b: CB if b > 0.6 else {'hips': 1 - b, 'chest': b}); both(st)
    girdle(S_BAND, 0.73, 0.85)
    bk = Part('Human_SkullClasp'); ball(bk, S_HORN, (0, -0.33, 0.8), (0.085, 0.06, 0.08), {'hips': 1.0}, rings=5, sides=8); bk.build(smooth=True)
    pa = Part('Human_BossPauldron_L'); B.pauldron(pa, S_SHO, (0.38, 0, 1.06), 0.25, 30, 74, {'upperarm.l': 1.0}, flare=0.08); B.pauldron(pa, S_SHO, (0.32, 0, 1.1), 0.27, 16, 72, {'upperarm.l': 1.0}, flare=0.12); B.pauldron(pa, S_SHO, (0.26, 0, 1.15), 0.26, 2, 60, UA, flare=0.2); both(pa)
    cuffs(S_BAND, ra=0.12, rb=0.18, x0=0.76, x1=0.6, boots=0)
    # the sceptre: a spine of bone, a skeletal hand closing on a pale light
    we, WB, hl = stave(S_HORN, 0.9, r=0.04)
    for y in np.linspace(-0.5, 0.8, 8): tube(we, S_HORN, [hl(0, y - 0.025, 0), hl(0, y + 0.025, 0)], [0.058, 0.05], WB, sides=6)
    ball(we, S_HORN, hl(0, 0.98, 0), (0.1, 0.12, 0.1), WB, rings=4, sides=7)
    for t in np.radians([10, 80, 150, 220, 295]): c, q = math.cos(t), math.sin(t); B.horn(we, S_HORN, [hl(c * 0.06, 1.0, q * 0.06), hl(c * 0.2, 1.14, q * 0.2), hl(c * 0.2, 1.32, q * 0.2), hl(c * 0.05, 1.46, q * 0.05)], 0.04, WB, sides=5)
    we.build(); gm = Part('Human_Light', K.glow('gandling_glow', (1.0, 0.8, 0.3), 0.9)); ball(gm, S_HORN, hl(0, 1.2, 0), 0.11, WB, rings=5, sides=8); gm.build(smooth=True)

K.export('Human', OUT, FORM)
