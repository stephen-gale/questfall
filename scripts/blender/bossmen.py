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
       'arugal': ['Human_Staff', 'Human_Ember', 'Human_MaskTie']}  # (what each sets aside)
assert FORM in MEN
os.makedirs(OUT, exist_ok=True)
PARENT = 'human_caster' if FORM in ('arugal',) else 'human'   # (the robed ones on the Firebrand)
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
if FORM in ('vancleeve', 'herod', 'arugal'): print('BUN', B.cull(HEAD, lambda c, sw: sw in ((0, 1), (1, 1)) and c.y > 0.3 and c.z < 1.42))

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
    hair = Part('Human_Locks')
    for x, y, z, dx, dy, L, w in ((0.3, -0.22, 1.72, 0.18, -0.1, 0.42, 0.24), (0.37, -0.08, 1.7, 0.12, 0.0, 0.5, 0.3), (0.37, 0.1, 1.66, 0.08, 0.1, 0.56, 0.3),
                                  (0.28, 0.27, 1.62, 0.05, 0.12, 0.56, 0.3), (0.12, 0.36, 1.62, 0.0, 0.12, 0.6, 0.32)):
        for s in (1, -1):
            blade_geo(hair, (0, 1), (x * s, y, z), V(dx * s, dy, -1), V(-y, x * s, 0) if abs(x) > 0.2 else V(1, 0, 0), L, w, t=0.09, bones=HB, bend=V(-0.1 * s, -0.04, 0), profile=(0.8, 1.0, 0.95, 0.55, 0.0))
    for x, dx, L in ((-0.02, 0.85, 0.36), (0.02, -0.8, 0.3), (-0.1, -0.9, 0.26)):   # (the fringe)
        blade_geo(hair, (0, 1), (x, -0.33, 1.86), V(dx, -0.28, -0.72), V(0.6, 0, 0.7), L, 0.18, t=0.07, bones=HB, bend=V(0, 0.3, -0.22))
    hair.build(smooth=True)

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

    # Cuffs flaring to the elbow; tall boots with turned-out tops; guards on his knees.
    cf = Part('Human_Cuff_L')
    B.cuff(cf, S_CUFF, (0.74, 0, 1.11), (0.5, 0, 1.11), 0.105, 0.2, {'lowerarm.l': 1.0}); both(cf)
    bt = Part('Human_BootTop_L')
    B.cuff(bt, S_CUFF, (0.17, 0.0, 0.1), (0.17, -0.01, 0.33), 0.115, 0.17, {'lowerleg.l': 1.0}, up=(0, -1, 0)); both(bt)

    # The coat's tails: four gold-rimmed panels from the belt to his shins, the front open on his legs.
    tl = Part('Human_Tail_L')
    for a0, a1, z1 in ((40, 98, 0.2), (92, 172, 0.12)):
        def fn(a, b, a0=a0, a1=a1, z1=z1):
            an = math.radians(a0 + (a1 - a0) * a); r = 0.3 + 0.16 * (1 - b) ** 0.8
            return V(math.sin(an) * r, -math.cos(an) * r * 0.95, z1 + (0.74 - z1) * b)
        B.shell(tl, S_PLAIN, fn, 4, 4, 0.022, lambda a, b: {'hips': 0.45 + 0.55 * b, 'upperleg.l': 0.55 - 0.55 * b})
    both(tl)

    # The cutlasses: a gold basket over the grip, a broad blade that swells and sweeps up to its point.
    for s in 'rl':
        we = Part('Human_Cutlass_' + s.upper()); WB = {f'hand.{s}': 1.0}; S = SLOT[s]; hl = lambda x, y, z: tuple(S @ V(x, y, z))
        tube(we, S_GRIP, [hl(0, y, 0) for y in (-0.16, 0.0, 0.16)], [0.036, 0.04, 0.036], WB, sides=6)
        ball(we, S_TRIM, hl(0, -0.19, 0), 0.055, WB, rings=4, sides=6)
        tube(we, S_TRIM, [hl(0, 0.17, 0.1), hl(0, 0.17, -0.13)], [0.05, 0.045], WB, sides=6)
        tube(we, S_TRIM, [hl(0, 0.17, -0.13), hl(0, 0.03, -0.16), hl(0, -0.12, -0.12), hl(0, -0.18, -0.02)], [0.028] * 4, WB, sides=5)
        B.blade(we, S_BLADE, S, [(0.18, 0.05, -0.07), (0.45, 0.06, -0.1), (0.75, 0.1, -0.1), (0.98, 0.17, -0.06), (1.12, 0.25, 0.04), (1.24, 0.36, 0.35)], WB)
        we.build()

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

K.export('Human', OUT, FORM)
