# Builds the orc, ogre and centaur bosses (rift guardians to be: docs/guardians.md) on their families' own bodies, so any
# change to those carries over: bossmen.py's way of working, for the brutes. Each is dressed from the pictures of that one
# character (his reference brief: mobs/<form>/reference-brief.md on the models branch), in our own shapes and paint.
#
#   gathilzog   Gath'Ilzog (Redridge): orc.blend. Swarthy, long black braids bound in red, great round steel pauldrons on
#               leather, brass bracers and knees, a short broad sword and a wooden shield.
#   nekrosk     Chieftain Nek'rosk (the Wetlands): orc.blend. Sallow, green war-paint across the brow, huge moss-green
#               pauldrons fringed with fleece, banded blue bracers, tall dark teal boots, a long blue two-handed sword.
#   kromzer     Warlord Krom'zer (the Barrens): centaur.blend. Rust-red plates riveted with steel on chest and shoulders,
#               shaven, a spiked brow band, and a spear with a great blue leaf of a head.
#   mugthul     Mug'thul (the Alterrac Mountains; as in Classic): ogre.blend. Pale, green paint round the eyes, green
#               wristbands and loincloth, a chin tuft, the iron Crown of Will, a hooked and toothed blade.
#   gordokk     King Gordokk (Dire Maul): ogre.blend. Pale, a horned red helm, chains to plates on his chest, a great round
#               belly plate, one spiked red gauntlet, furred leathers, a sword as long as he's wide.
#
#   python scripts/blender/bossbrutes.py <dir holding orc.blend, ogre.blend, centaur.blend> <out dir> <form>
#
# Writes <out>/<form>.glb (every clip), .blend and _texture.png.
import bpy, math, sys, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import V, Part, rgb, ss, mix, paint, recolour, blade_geo, tube, ball
import humankit as H
import bosskit as B

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT, FORM = args[0], args[1], args[2]
OGRE = ['HeadLeft', 'HeadRight', 'Robe', 'Staff', 'Ember', 'Maul']   # (the Twinmage's parts are kept in the same file)
FORMS = {'gathilzog': ('Orc', ['Axe', 'Shield', 'Pauldron_L', 'WarCloth', 'Nails_L', 'Nails_R']),
         'nekrosk': ('Orc', ['Axe', 'Shield', 'Pauldron_L', 'WarCloth', 'Nails_L', 'Nails_R']),
         'kromzer': ('Centaur', ['Axe', 'Topknot', 'Pauldron_L', 'Pauldron_R', 'Thorns']),
         'mugthul': ('Ogre', OGRE), 'gordokk': ('Ogre', OGRE + ['Loincloth'])}   # (body, and what each sets aside)
KIN, HIDE = FORMS[FORM]
os.makedirs(OUT, exist_ok=True)
mat = K.open_parent(f'{SRC}/{KIN.lower()}.blend', FORM, hide=[f'{KIN}_{n}' for n in HIDE], rig_name=f'{KIN}_Rig', base_mat=KIN.lower())
rig = K.rig
OB = lambda n: bpy.data.objects[f'{KIN}_{n}']
AT = {b.name: rig.matrix_world @ b.head_local for b in rig.data.bones}
SLOT = {s: rig.matrix_world @ rig.data.bones[f'handslot.{s}'].matrix_local for s in 'lr'}
blot = lambda a=0.05: K.blotch(K.SH, K.SW, amt=a)
P = lambda n: Part(f'{KIN}_{n}')
def both(p, **k): p.build(**k); p.build(mirror=True, **k)
HB, CB, UA = {'head': 1.0}, {'chest': 1.0}, {'upperarm.l': 0.75, 'chest': 0.25}
GOLD_D, GOLD, GOLD_L = rgb(110, 72, 26), rgb(222, 172, 78), rgb(255, 232, 160)
STEEL_D, STEEL, STEEL_L = rgb(70, 78, 90), rgb(168, 178, 192), rgb(246, 250, 255)
BONE_D, BONE, BONE_L = rgb(132, 118, 90), rgb(232, 222, 196), rgb(255, 252, 236)

def two(d, l, a=0.05): return lambda u, v: mix(d, l, ss(0.0, 0.85, v)) * blot(a)
def metal(d, l, h): return lambda u, v: mix(d, l, ss(0.0, 0.8, v)) + (h - l)[None, None] * (np.abs(u - 0.5) < 0.08)
def leaf(d, m, l): return lambda u, v: mix(mix(l, m, ss(0.02, 0.14, np.minimum(u, 1 - u))), d, (1 - ss(0.0, 0.06, np.abs(u - 0.5))) * 0.7) * blot(0.04)   # (a two-edged blade: bright edges, a dark fuller)
def finish(): K.finish_atlas(f'{FORM}_texture', f'{OUT}/{FORM}_texture.png')

def shift(sws, d, l, war=None):
    """Recolour bare skin by its own light and shade; the ogre's blue war-paint on it goes to `war`, or is washed off."""
    for sw in sws:
        ys, xs = K.rect(*sw); s = K.px[ys, xs, :3]; blue = (s[..., 2] > s[..., 0] * 1.15) & (s[..., 2] > s[..., 1] * 1.15)
        lum = s @ np.array([0.3, 0.59, 0.11], dtype=np.float32); ok = lum[~blue] if (~blue).any() else lum
        t = np.clip((lum - ok.min()) / max(1e-4, ok.max() - ok.min()), 0, 1); t = np.where(blue, 0.55, t)[..., None]
        c = d[None, None] * (1 - t) + l[None, None] * t
        if war is not None: c = np.where(blue[..., None], war[None, None], c)
        K.px[ys, xs, :3] = np.clip(c, 0, 1)

def sword(s, sw, y0, L, w, guard, grip, prof=(0.85, 1.0, 0.95, 0.8, 0.0), t=0.07, g=0.16, butt=-0.2):
    """A two-edged blade in hand s, from y0 up the slot, with a cross-guard, a grip and a pommel."""
    we = P('BossBlade'); WB = {f'hand.{s}': 1.0}; S = SLOT[s]; hl = lambda x, y, z: S @ V(x, y, z); D, W = hl(0, 1, 0) - hl(0, 0, 0), hl(0, 0, 1) - hl(0, 0, 0)
    tube(we, grip, [hl(0, butt, 0), hl(0, y0, 0)], [0.036, 0.036], WB, sides=6); ball(we, guard, hl(0, butt - 0.03, 0), 0.055, WB, rings=4, sides=6)
    if g: tube(we, guard, [hl(0, y0 + 0.02, -g), hl(0, y0, 0), hl(0, y0 + 0.02, g)], [0.03, 0.05, 0.03], WB, sides=6)
    blade_geo(we, sw, hl(0, y0, 0), D, W, L, w, t=t, bones=WB, profile=prof); return we, WB, hl, D, W

def skirt(sw, spans, top, r0, flare, sq=0.95, y=0.0):
    """Plates hung from the belt round his left side (degrees from the front, and where each one's hem is)."""
    tl = P('Skirt_L')
    for a0, a1, z1 in spans:
        def fn(a, b, a0=a0, a1=a1, z1=z1):
            an = math.radians(a0 + (a1 - a0) * a); r = r0 + flare * (1 - b) ** 0.8; return V(math.sin(an) * r, y - math.cos(an) * r * sq, z1 + (top - z1) * b)
        B.shell(tl, sw, fn, 4, 3, 0.025, lambda a, b: {'hips': 0.45 + 0.55 * b, 'upperleg.l': 0.55 - 0.55 * b})
    both(tl)

def cast(obs, a, z, o=(0, 0)):
    """Where his body's skin is, seen from outside at angle a from the front and height z."""
    d = V(math.sin(a), -math.cos(a), 0); best = None
    for ob in obs:
        h = TREE.setdefault(ob.name, H.tree_of(ob)).ray_cast(V(*o, z) + d * 2, -d)[0]
        if h is not None and (best is None or (h - V(*o, z)).length > (best - V(*o, z)).length): best = h
    return best if best is not None else V(*o, z) + d * 0.3
TREE = {}

def boots(sw, z1, ra, rb, x=0.17, y=0.0):
    bt = P('BootTop_L'); B.cuff(bt, sw, (x, y, 0.09), (x, y - 0.01, z1), ra, rb, {'lowerleg.l': 1.0}, up=(0, -1, 0)); both(bt)

def bracers(sw, x0, x1, ra, rb, bulge=0.0):
    a = AT['lowerarm.l']; cf = P('Bracer_L'); B.cuff(cf, sw, (x0, a.y, a.z), (x1, a.y, a.z), ra, rb, {'lowerarm.l': 1.0}, bulge=bulge); both(cf)

if KIN == 'Orc':
    SK, SH_ = ((rgb(48, 40, 20), rgb(158, 142, 84)) if FORM == 'gathilzog' else (rgb(82, 84, 40), rgb(208, 204, 138)))
    shift([(0, 0), (0, 5), (1, 0), (1, 1), (2, 7), (2, 5)], SK, SH_)
    S_STEEL, S_RIM, S_BOOT, S_VEST, S_BLADE, S_BRACE, S_SKIRT, S_RED, S_FUR = (3, 0), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (2, 6), (3, 1)
    S_HAIR, S_WOOD, S_GRIP = (0, 1), (1, 4), (2, 4); SHO = AT['upperarm.l']; BOD = OB('Body')
    for s in ('Left', 'Right'): B.reswatch(OB(f'Leg{s}'), lambda c, n, sw: S_BOOT if sw in ((2, 3), (1, 1)) else None)

if FORM == 'gathilzog':
    LEA_D, LEA = rgb(34, 22, 14), rgb(112, 74, 42)
    recolour(0, 6, LEA_D, LEA * 1.1, 0.05); recolour(1, 7, LEA_D, LEA * 0.85, 0.05); recolour(0, 3, GOLD_D, GOLD_L)
    B.rimmed(S_STEEL, rgb(52, 56, 48), rgb(158, 160, 132), rgb(70, 40, 20), rgb(150, 96, 50), w=0.13, light=rgb(226, 224, 190))
    paint(S_BOOT, two(rgb(16, 12, 10), rgb(70, 50, 38))); paint(S_VEST, two(rgb(74, 40, 22), rgb(184, 136, 86)))
    B.rimmed(S_BRACE, rgb(84, 56, 24), rgb(196, 148, 74), rgb(60, 34, 18), rgb(120, 74, 38), w=0.15, light=GOLD_L, sides=False)
    B.rimmed(S_SKIRT, rgb(40, 18, 12), rgb(128, 52, 30), GOLD_D, GOLD, w=0.1)
    paint(S_RED, two(rgb(110, 14, 8), rgb(224, 54, 30))); paint(S_BLADE, leaf(rgb(110, 92, 60), rgb(210, 196, 160), rgb(255, 250, 230))); paint(S_RIM, metal(GOLD_D, GOLD, GOLD_L))
    # the shield's face: planks of red-brown wood
    paint(S_FUR, lambda u, v: mix(rgb(60, 28, 14), rgb(168, 92, 50), ss(0.0, 0.9, v)) * blot(0.06) * (1 - 0.55 * (np.abs(((v * 5) % 1) - 0.5) > 0.42)))
    finish()
    B.reswatch(BOD, lambda c, n, sw: S_VEST if sw == (1, 0) and c.z < 1.02 else None)
    pa = P('BossPauldron_L')
    B.pauldron(pa, S_STEEL, (0.42, SHO.y, 1.07), 0.27, 34, 74, {'upperarm.l': 1.0}, flare=0.02); B.pauldron(pa, S_STEEL, (0.33, SHO.y, 1.12), 0.29, 14, 78, UA, flare=0.02)
    for y in (-0.16, 0.0, 0.16): ball(pa, S_RIM, B.lame((0.33, SHO.y, 1.12), 0.29, 14, 78)(0.5 + y * 1.4, 0.12), 0.035, UA, rings=3, sides=6)
    both(pa)
    bracers(S_BRACE, 0.77, 0.5, 0.15, 0.225, 0.02); boots(S_BRACE, 0.33, 0.15, 0.185); skirt(S_SKIRT, ((16, 66, 0.27), (68, 122, 0.3), (124, 176, 0.27)), 0.56, 0.34, 0.09)
    # long braids bound in red from his temples down his chest, and one from the chin
    br = P('Braids_L')
    pts = [(0.15, -0.16, 1.43), (0.225, -0.27, 1.27), (0.215, -0.36, 1.1), (0.19, -0.4, 0.93), (0.185, -0.4, 0.78)]; w = [HB, HB, {'head': 0.4, 'chest': 0.6}, CB, CB]
    tube(br, S_HAIR, pts, [0.04, 0.046, 0.044, 0.04, 0.0], w, sides=6)
    for k, r in ((1.6, 0.052), (2.6, 0.05), (3.35, 0.045)):
        i = int(k); q = V(*pts[i]).lerp(V(*pts[i + 1]), k - i); q2 = V(*pts[i]).lerp(V(*pts[i + 1]), k - i + 0.28); tube(br, S_RED, [q, q2], [r, r], w[i + 1], sides=6)
    both(br)
    bd = P('Beard'); tube(bd, S_HAIR, [(0, -0.38, 1.13), (0, -0.44, 1.04), (0, -0.46, 0.92), (0, -0.46, 0.8)], [0.045, 0.045, 0.035, 0.0], [HB, HB, HB, HB], sides=6); tube(bd, S_RED, [(0, -0.455, 0.97), (0, -0.46, 0.92)], [0.047, 0.045], HB, sides=6); bd.build()
    we, *_ = sword('r', S_BLADE, 0.14, 0.86, 0.27, S_RIM, S_GRIP, prof=(0.7, 0.9, 1.0, 1.0, 0.0), t=0.08); we.build()
    sh = P('BossShield'); c = V(0.68, SHO.y - 0.2, 1.09); W = {'lowerarm.l': 1.0}   # (a round of planks, rimmed and bossed)
    N = 14; an = lambda i: 2 * math.pi * i / N
    B.shell(sh, S_FUR, lambda a, b: c + V(math.cos(2 * math.pi * a) * 0.3 * (1.0001 - b), -0.05 * b, math.sin(2 * math.pi * a) * 0.3 * (1.0001 - b)), N, 2, 0.04, W)
    tube(sh, S_STEEL, [c + V(math.cos(an(i)) * 0.3, 0, math.sin(an(i)) * 0.3) for i in range(N + 1)], [0.032] * (N + 1), W, sides=5); ball(sh, S_RIM, c + V(0, -0.06, 0), (0.09, 0.06, 0.09), W, rings=4, sides=8); sh.build()

if FORM == 'nekrosk':
    OL_D, OL = rgb(40, 38, 14), rgb(128, 122, 52)
    recolour(0, 6, rgb(46, 28, 14), rgb(140, 92, 48), 0.05); recolour(1, 7, OL_D, OL, 0.06); recolour(0, 3, STEEL_D, STEEL_L)
    # moss-green hide, stitched, on the pauldrons
    paint(S_STEEL, lambda u, v: mix(rgb(44, 58, 16), rgb(140, 156, 54), ss(0.0, 0.9, v)) * blot(0.1) * (1 - 0.5 * (np.abs(((u * 4 + v * 0.7) % 1) - 0.5) < 0.05)))
    paint(S_BOOT, two(rgb(6, 20, 22), rgb(44, 92, 92))); paint(S_VEST, two(OL_D, OL * 0.95)); paint(S_FUR, two(rgb(136, 132, 104), rgb(240, 236, 214)))
    paint(S_BRACE, lambda u, v: mix(mix(rgb(28, 26, 66), rgb(74, 72, 138), v), rgb(214, 204, 164) * np.ones((1, 1, 3)), ((np.abs(((v * 3) % 1) - 0.5) > 0.36)) * 1.0) * blot(0.05))
    B.rimmed(S_SKIRT, rgb(6, 20, 22), rgb(44, 92, 92), rgb(96, 104, 96), rgb(206, 212, 190), w=0.16, sides=False)
    paint(S_BLADE, leaf(rgb(34, 60, 96), rgb(112, 158, 204), rgb(226, 242, 255))); paint(S_RIM, metal(STEEL_D, STEEL, STEEL_L)); paint(S_RED, two(rgb(120, 40, 14), rgb(222, 108, 44)))
    ys, xs = K.rect(0, 0); u = np.linspace(0, 1, K.SW)[None, :]; v = np.linspace(0, 1, K.SH)[:, None]   # (the war-paint: a pale face, a green stripe over the brow)
    f = (ss(0.55, 0.75, u) * ss(0.12, 0.25, v))[..., None]; K.px[ys, xs, :3] = K.px[ys, xs, :3] * (1 - f * 0.5) + rgb(236, 226, 176) * f * 0.5
    g = ((u > 0.5) * (v > 0.68) * (v < 0.76))[..., None] * 0.9; K.px[ys, xs, :3] = K.px[ys, xs, :3] * (1 - g) + rgb(52, 116, 52) * g
    finish()
    B.reswatch(BOD, lambda c, n, sw: S_VEST if sw == (1, 0) and c.z < 1.05 else None)
    pa = P('BossPauldron_L'); fn = B.lame((0.35, SHO.y, 1.1), 0.33, 20, 78, flare=0.05)
    B.shell(pa, S_STEEL, fn, 9, 4, 0.04, UA)
    def hem(k):
        q = fn(k, 0.03); d = fn(k, 0.0) - fn(k, 0.25); return q, d.normalized() + V(0, 0, -0.5), fn(min(1, k + 0.05), 0.03) - fn(max(0, k - 0.05), 0.03)
    B.tufts(pa, S_FUR, hem, 13, 0.17, 0.12, UA); both(pa)
    bracers(S_BRACE, 0.79, 0.48, 0.15, 0.24, 0.02); boots(S_SKIRT, 0.36, 0.145, 0.2); skirt(S_VEST, ((14, 80, 0.32), (100, 172, 0.32)), 0.56, 0.34, 0.07)
    br = P('Braids_L'); pts = [(0.15, -0.16, 1.43), (0.22, -0.28, 1.25), (0.21, -0.36, 1.08), (0.2, -0.38, 0.94)]
    tube(br, S_HAIR, pts, [0.034, 0.04, 0.036, 0.0], [HB, HB, {'head': 0.4, 'chest': 0.6}, CB], sides=6); tube(br, S_RED, [(0.218, -0.3, 1.21), (0.212, -0.35, 1.11)], [0.047, 0.045], HB, sides=6); both(br)
    bd = P('Beard')
    for x in (-0.06, 0.0, 0.06): blade_geo(bd, S_HAIR, (x, -0.4 + abs(x) * 0.4, 1.17), V(x * 0.6, -0.25, -1), V(1, 0, 0), 0.26 - abs(x), 0.09, t=0.06, bones=HB, profile=(0.9, 1.0, 0.8, 0.45, 0.0))
    bd.build()
    we, WB, hl, D, W = sword('r', S_BLADE, 0.26, 1.45, 0.17, S_RIM, S_RED, prof=(1.0, 0.95, 0.9, 0.85, 0.0), t=0.06, g=0.15, butt=-0.34); we.build()

if FORM == 'kromzer':
    RU_D, RU, RU_L = rgb(70, 16, 12), rgb(188, 66, 44), rgb(244, 140, 104)
    shift([(0, 0), (0, 5), (1, 0), (1, 1), (2, 7), (0, 7)], rgb(70, 44, 34), rgb(192, 142, 112))
    S_PLATE, S_CUFF, S_BLADE, S_SHAFT, S_STUD = (1, 5), (1, 6), (2, 2), (1, 3), (1, 4)
    B.rimmed(S_PLATE, RU_D, RU, rgb(50, 12, 10), rgb(120, 34, 24), w=0.1, light=RU_L); B.rimmed(S_CUFF, RU_D, RU, rgb(50, 12, 10), rgb(120, 34, 24), w=0.14, light=RU_L, sides=False)
    paint(S_BLADE, leaf(rgb(26, 60, 84), rgb(84, 148, 180), rgb(206, 240, 250))); paint(S_SHAFT, two(rgb(20, 44, 40), rgb(72, 118, 104))); paint(S_STUD, metal(STEEL_D, STEEL, STEEL_L))
    finish()
    B.swell(OB('Head'), lambda c, sw: sw == (0, 1) and c.z < 2.33, (0, -0.1, 2.27), (0.86, 0.86, 0.5))
    B.reswatch(OB('Head'), lambda c, n, sw: (0, 0) if sw == (0, 1) and c.z < 2.33 else None)   # (clean-shaven)
    BOD = OB('Body'); sh = AT['upperarm.l']
    bib = P('Breastplate'); B.shell(bib, S_PLATE, lambda a, b: (lambda t: cast([BOD], t, 1.52 + 0.53 * b) + V(math.sin(t), -math.cos(t), 0) * 0.03)(math.radians(-75 + 150 * a)), 10, 5, 0.025, lambda a, b: CB if b > 0.55 else {'chest': 0.4, 'spine': 0.6})
    for x, z in ((-0.13, 1.9), (0.13, 1.9), (-0.1, 1.66), (0.1, 1.66)): ball(bib, S_STUD, cast([BOD], x * 3.4, z) + V(0, -0.04, 0), 0.036, CB, rings=3, sides=6)
    bib.build()
    pa = P('BossPauldron_L')
    B.pauldron(pa, S_PLATE, (0.45, 0, 1.93), 0.19, 40, 70, {'upperarm.l': 1.0}, flare=0.03); B.pauldron(pa, S_PLATE, (0.35, 0, 1.97), 0.25, 20, 76, UA, flare=0.06); B.pauldron(pa, S_PLATE, (0.25, 0, 2.02), 0.23, -4, 66, CB, flare=0.09)
    for y in (-0.1, 0.1): B.horn(pa, S_PLATE, [(0.37, y, 2.17), (0.46, y * 1.4, 2.3), (0.47, y * 1.6, 2.45)], 0.05, UA)
    both(pa); bracers(S_CUFF, 0.74, 0.5, 0.105, 0.17)
    bd = P('BrowSpike'); hd = OB('Head'); B.shell(bd, S_CUFF, lambda a, b: (lambda t: cast([hd], t, 2.62 + 0.09 * b) + V(math.sin(t), -math.cos(t), 0) * 0.03)(2 * math.pi * a), 16, 1, 0.03, HB); B.horn(bd, S_PLATE, [(0, -0.33, 2.68), (0, -0.38, 2.83), (0, -0.33, 2.99)], 0.07, HB)
    for s in (1, -1): B.horn(bd, S_PLATE, [(s * 0.17, -0.28, 2.68), (s * 0.21, -0.31, 2.79), (s * 0.2, -0.28, 2.89)], 0.05, HB)
    bd.build()
    we, WB, hl, D, W = sword('r', S_BLADE, 0.72, 0.95, 0.33, S_STUD, S_SHAFT, prof=(0.5, 1.0, 0.62, 0.78, 0.0), t=0.09, g=0.13, butt=-0.75); we.build()

if KIN == 'Ogre':
    SKIN = [(0, 0), (0, 5), (0, 6), (0, 7), (1, 0), (1, 1), (1, 2), (1, 7), (2, 0), (2, 1), (2, 3), (2, 7), (3, 0)]
    shift(SKIN, rgb(142, 86, 62), rgb(244, 196, 158), war=rgb(66, 112, 58) if FORM == 'mugthul' else None)
    BODY = [OB('Torso'), OB('Body')]; S_A, S_B, S_C, S_D, S_E, S_F, S_G = (3, 1), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (2, 5)

if FORM == 'mugthul':
    GR_D, GR, GR_L = rgb(16, 48, 18), rgb(58, 132, 50), rgb(130, 196, 92)
    paint((1, 3), lambda u, v: mix(GR_D, GR, ss(0.0, 0.9, v)) * blot(0.06) * (1 - 0.35 * (np.abs(((v * 5 + np.abs(u - 0.5) * 1.6) % 1) - 0.5) < 0.12)))
    paint((2, 4), two(GR_D, GR * 0.9)); paint((1, 6), lambda u, v: mix(mix(GR_D, GR, ss(0, 0.8, v)), rgb(120, 74, 36) * np.ones((1, 1, 3)), (np.abs(v - 0.5) > 0.36) * 1.0))
    paint(S_A, lambda u, v: mix(rgb(24, 22, 28), rgb(110, 108, 122), ss(0.0, 0.9, v)) * blot(0.06) + rgb(120, 116, 130)[None, None] * (np.abs(u - 0.5) < 0.06))
    B.rimmed(S_B, rgb(24, 22, 28), rgb(96, 94, 108), rgb(60, 58, 70), rgb(186, 186, 200), w=0.16, sides=False)
    paint(S_C, two(rgb(84, 44, 16), rgb(204, 132, 58))); paint(S_D, lambda u, v: mix(mix(STEEL_L, STEEL, ss(0.02, 0.25, v)), STEEL_D * 0.7, ss(0.5, 1, v)) * blot(0.05))
    paint(S_E, metal(rgb(120, 10, 8), rgb(236, 40, 30), rgb(255, 190, 170)))
    finish()
    cr = P('Crown'); c = V(0, -0.27, 0); hd = OB('Head'); R = 12   # (cast to his skull, clear of his horn)
    ring = [cast([hd], 2 * math.pi * i / 24, 1.5, o=(0, -0.29)) - V(0, -0.29, 1.5) for i in range(24)]
    rr = lambda a: 0.02 + max(q.length for q in ring) * 0.93
    B.shell(cr, S_B, lambda a, b: V(math.sin(2 * math.pi * a) * rr(a), -0.29 - math.cos(2 * math.pi * a) * rr(a), 1.47 + 0.09 * b), 16, 2, 0.03, HB)
    for i in range(8):
        a = 2 * math.pi * i / 8; q = V(math.sin(a) * rr(a), -0.29 - math.cos(a) * rr(a), 1.54); o = V(math.sin(a), -math.cos(a), 0); L = 0.22 if i % 2 == 0 else 0.13
        B.horn(cr, S_A, [q, q + o * 0.05 + V(0, 0, L * 0.5), q + o * 0.03 + V(0, 0, L)], 0.04, HB, sides=5)
    ball(cr, S_E, (0, -0.29 - rr(0) - 0.01, 1.515), (0.045, 0.03, 0.045), HB, rings=4, sides=6); cr.build()
    tf = P('Tuft')
    for x in (-0.05, 0.0, 0.05): blade_geo(tf, S_C, (x, -0.47, 1.19), V(x, -0.35, -1), V(1, 0, 0), 0.2 - abs(x), 0.08, t=0.05, bones=HB, profile=(0.9, 1.0, 0.8, 0.45, 0.0))
    tf.build()
    # his blade: hooked at the point, saw teeth down its back
    we = P('BossBlade'); WB = {'hand.r': 1.0}; S = SLOT['r']; hl = lambda x, y, z: S @ V(x, y, z)
    tube(we, (1, 4), [hl(0, -0.24, 0), hl(0, 0.2, 0)], [0.045, 0.045], WB, sides=6); ball(we, S_A, hl(0, -0.27, 0), 0.065, WB, rings=4, sides=6); tube(we, S_A, [hl(0, 0.2, -0.14), hl(0, 0.2, 0.12)], [0.05, 0.05], WB, sides=6)
    B.blade(we, S_D, S, [(0.2, 0.08, -0.12), (0.5, 0.07, -0.2), (0.8, 0.1, -0.2), (1.02, 0.18, -0.1), (1.16, 0.3, 0.08), (1.2, 0.42, 0.38)], WB, T=0.04)
    for y in (0.36, 0.5, 0.64, 0.78): blade_geo(we, S_D, hl(0, y, 0.06), hl(0, 0.35, 1) - hl(0, 0, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.12, 0.13, t=0.05, bones=WB, profile=(1.0, 0.8, 0.5, 0.25, 0.0))
    we.build()

if FORM == 'gordokk':
    RED_D, RED, RED_L = rgb(74, 10, 8), rgb(178, 40, 30), rgb(238, 120, 96); LEA_D, LEA = rgb(26, 18, 16), rgb(92, 66, 54)
    B.rimmed(S_A, RED_D, RED, rgb(30, 22, 22), rgb(94, 78, 74), w=0.12, light=RED_L); B.rimmed(S_G, RED_D, RED, rgb(30, 22, 22), rgb(94, 78, 74), w=0.15, light=RED_L, sides=False)
    B.rimmed(S_B, rgb(20, 18, 20), rgb(98, 92, 92), RED_D, RED, w=0.15, light=rgb(206, 200, 196)); paint(S_C, two(rgb(66, 46, 34), rgb(176, 140, 108)))
    paint(S_D, leaf(STEEL_D, rgb(206, 208, 206), rgb(255, 255, 250))); paint(S_E, metal(rgb(40, 38, 42), rgb(128, 124, 128), rgb(230, 228, 226))); paint(S_F, two(LEA_D, LEA, 0.08))
    paint((1, 6), two(LEA_D, LEA)); paint((0, 2), two(BONE_D, BONE)); paint((1, 3), two(RED_D, RED)); paint((2, 6), two(BONE_D, BONE))
    finish()
    # leathers from the belly down: trousers barred in red, dark boots
    for s in 'LR':
        B.reswatch(OB(f'Limbs_{s}'), lambda c, n, sw: None if c.z > 0.6 or abs(c.x) > 0.45 else S_F if c.z > 0.28 else (3, 2) if False else S_F)
    for s in ('Left', 'Right'): B.reswatch(OB(f'Leg{s}'), lambda c, n, sw: S_F)
    B.reswatch(OB('Body'), lambda c, n, sw: S_F if c.z < 0.62 else None)
    fu = P('Fur_L')
    for z, r, L in ((0.3, 0.17, 0.13), ):
        B.tufts(fu, S_C, lambda k, z=z, r=r: (V(0.17 + math.sin(k * 2 * math.pi) * r, -0.01 - math.cos(k * 2 * math.pi) * r, z), (math.sin(k * 2 * math.pi) * 0.5, -math.cos(k * 2 * math.pi) * 0.5, -1), (math.cos(k * 2 * math.pi), math.sin(k * 2 * math.pi), 0)), 11, L, 0.13, {'lowerleg.l': 1.0})
    both(fu)
    skirt(S_A, ((26, 78, 0.34), (82, 134, 0.36), (138, 178, 0.34)), 0.56, 0.38, 0.07, y=-0.03)
    # the belly plate, the breast plates and the chains that hold them
    pl = P('Plates')
    def disc(c, n, r, sw, w, d=0.05):
        x = n.cross(V(0, 0, 1)).normalized(); y = x.cross(n); N = 12
        B.shell(pl, sw, lambda a, b: c + (x * math.cos(2 * math.pi * a) + y * math.sin(2 * math.pi * a)) * r * (1.0001 - b) + n * d * (1 - (1 - b) ** 2), N, 3, 0.03, w)
    q = cast(BODY, 0, 0.72); disc(q + V(0, 0.01, 0), V(0, -1, -0.12).normalized(), 0.21, S_B, {'spine': 0.6, 'hips': 0.4}, 0.07)
    for s in (1, -1):
        a = 0.5 * s; q = cast(BODY, a, 1.08); n = V(math.sin(a), -math.cos(a), 0.15).normalized(); disc(q, n, 0.115, S_B, CB)
        ends = [V(s * 0.12, -0.36, 1.3), q + n * 0.05 + V(0, 0, 0.09)]
        low = [q + n * 0.05 - V(0, 0, 0.09), cast(BODY, a * 0.8, 0.9) + V(0, -0.02, 0), cast(BODY, a * 0.45, 0.85) + V(0, -0.03, 0)]
        for path in (ends, low):
            for p0, p1 in zip(path, path[1:]):
                m = max(2, round((p1 - p0).length / 0.05))
                for i in range(m): ball(pl, S_E, p0.lerp(p1, (i + 0.5) / m), (0.03, 0.02, 0.034) if i % 2 else (0.018, 0.03, 0.034), CB, rings=3, sides=5)
    pl.build()
    # the helm: a red dome, horns from its sides, the ogre's own horn (or the helm's spike) between
    hd = OB('Head'); he = P('Helm'); H.head_cap(he, S_A, hd, (0, -0.28, 1.45), 80, 112, HB, off=0.03, na=18, nt=5)
    B.horn(he, (0, 2), [(0, -0.36, 1.6), (0, -0.38, 1.78), (0, -0.33, 1.98)], 0.075, HB, sides=7); he.build(smooth=True)
    hn = P('Horn_L'); ball(hn, S_E, (0.2, -0.28, 1.54), (0.06, 0.07, 0.07), HB, rings=4, sides=7); B.horn(hn, (0, 2), [(0.2, -0.28, 1.55), (0.34, -0.29, 1.58), (0.41, -0.3, 1.7), (0.36, -0.31, 1.84)], 0.06, HB, sides=6); both(hn)
    a = AT['lowerarm.l']; pa = P('BossPauldron_L'); B.pauldron(pa, S_A, (0.42, AT['upperarm.l'].y, 1.08), 0.27, 30, 74, {'upperarm.l': 1.0}, flare=0.02); B.pauldron(pa, S_B, (0.33, AT['upperarm.l'].y, 1.12), 0.28, 10, 62, UA); both(pa)
    ff = P('FurCuff'); ax = lambda x, k, r: V(x, a.y + math.cos(k * 2 * math.pi) * r, a.z + math.sin(k * 2 * math.pi) * r)   # (fur on his left wrist)
    for x, r in ((0.6, 0.18), (0.72, 0.175)): B.tufts(ff, S_C, lambda k, x=x, r=r: (ax(x, k, r), V(1, math.cos(k * 2 * math.pi) * 0.45, math.sin(k * 2 * math.pi) * 0.45), V(0, -math.sin(k * 2 * math.pi), math.cos(k * 2 * math.pi))), 11, 0.15, 0.14, {'lowerarm.l': 1.0})
    ff.build()
    ga = P('Gauntlet'); GB = {'lowerarm.r': 1.0}; B.cuff(ga, S_G, (-0.88, a.y, a.z), (-0.46, a.y, a.z), 0.19, 0.27, GB, sides=12, bulge=0.02)
    for x in (-0.56, -0.72):
        for t in (30, 90, 150, -30, 210):
            d = V(0, math.cos(math.radians(t)), math.sin(math.radians(t))); q = V(x, a.y, a.z) + d * 0.22; B.horn(ga, (0, 2), [q, q + d * 0.12 + V(0.03, 0, 0), q + d * 0.22 + V(0.09, 0, 0)], 0.055, GB, sides=5)
    ga.build()
    we, *_ = sword('r', S_D, 0.2, 1.4, 0.32, S_E, (1, 4), prof=(0.8, 0.86, 0.94, 1.0, 0.0), t=0.09, g=0.22, butt=-0.28); we.build()

K.export(KIN, OUT, FORM)
