# The flight masters' roosts and banners (Steve, 2026-12-24: "Review how the flight masters look. Look at visual
# references. Any other props around them for example"), each people's own as in WoW (the pictures: docs/flight-masters.md):
#
#   lm_roost_gryphon     a great timber trough on splayed stumps, its corners strapped with blue iron, heaped with hay
#   lm_roost_hippogryph  the Night Elves': a low cradle of curved, dark, carved timber with hay in it, on red posts
#   lm_roost_wyvern      split logs stood on end in a tight ring, uneven, bound twice round with rope: the wyvern on top
#   lm_roost_bat         a crooked post and beam with iron skulls on it, spiked hoops hung from it on chains for the bats
#   lm_roost_dragonhawk  the blood elves': a cream and ochre dais with a red cushion on it, gold horns curling up round it
#   lm_roost_scourgegryphon  the Death Knights': a mound of scorched purple earth, ribs and skulls, ringed with iron spikes
#   lm_flag_<beast>      the banner beside the flight master: a gryphon on red, a stag's head on violet, a wyvern's wing
#                        on oxblood, a bat on black, Silvermoon's phoenix on scarlet, the Scourge's horned skull on
#                        midnight blue
#
# What stands round each (barrels, straw, a drum, a shovel) is part of it. Each is at most about 1.5 m from its middle
# where you can walk; its back is away from the way the beast faces.
#
#   python scripts/blender/lm_flight.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import bpy, bmesh
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
from propkit import Kit, Paint

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, ONLY = ARGS[0], ARGS[1:]
BEAM = Paint('#6a4526', top='#8e6238', dark=0.6, blotch=0.35, var='#5a3a20')
BLOCK = Paint('#9a7850', top='#bc9a6c', dark=0.6, blotch=0.35, var='#86663e')
STUMP = Paint('#7a5c3c', top='#a07c52', dark=0.45, blotch=0.4, var='#644a30')
BLUE = Paint('#38527c', top='#587aa8', dark=0.7, blotch=0.25, edge=0.3)
HAY = Paint('#94742e', top='#b8963e', dark=0.62, blotch=0.4, var='#7e6226', freq=1.6)
WHEAT = Paint('#a8822c', top='#d4b050', dark=0.65, blotch=0.35, var='#b48c34', freq=1.8)
BARREL = Paint('#6e4a2a', top='#8a6038', dark=0.55, blotch=0.35)
HOOP = Paint('#4a4c52', top='#6a6c74', dark=0.7, edge=0.3)
ELF = Paint('#3e2a34', top='#5e4250', dark=0.6, blotch=0.35, var='#4a3040')
ELF_RED = Paint('#6a2c24', top='#94463a', dark=0.55, blotch=0.35)
ELF_PALE = Paint('#8a86a8', top='#b8b4d4', dark=0.65, blotch=0.2)
LOG = Paint('#6e6256', top='#948678', dark=0.42, blotch=0.5, var='#54483e', freq=2.2)
LOG_END = Paint('#b09468', top='#c4a878', dark=0.9, blotch=0.3)
ROPE = Paint('#8a6a44', top='#a88658', dark=0.65, blotch=0.35)
GRIM = Paint('#4a3e38', top='#6a5a50', dark=0.45, blotch=0.45, var='#3a302e', freq=1.8)
IRON = Paint('#565e6a', top='#808a98', dark=0.6, blotch=0.25, edge=0.35)
IRON_D = Paint('#383c46', top='#545a66', dark=0.6, edge=0.3)
VOID = Paint('#101014', dark=1.0, blotch=0.0)
DRUM = Paint('#a8622c', top='#c8843c', dark=0.6, blotch=0.3)
HIDE = Paint('#d0b070', top='#e6cc90', dark=0.8, blotch=0.25)
TEAL = Paint('#2e7a78', top='#46a09a', dark=0.7)
FLAME = Paint('#8ac8ff', glow=('#8ac8ff', 0.9))


def straw(k, lo, hi, n, sy=1.0):
    """Loose straw on the round, between `lo` and `hi` out."""
    for _ in range(n):
        a = k.r.random() * math.tau; d = lo + k.r.random() * (hi - lo); t = k.r.random() * math.tau; l = 0.16 + k.r.random() * 0.16
        x, y = math.cos(a) * d, math.sin(a) * d * sy
        k.tube([(x - math.cos(t) * l, y - math.sin(t) * l, 0.02), (x + math.cos(t) * l, y + math.sin(t) * l, 0.03)], 0.02, paint=WHEAT, n=4)


def heap(k, x, y, r, h=0.16):
    """A low heap of straw on the ground, stalks sticking out all round."""
    k.ball(1, (x, y, 0.0), scale=(r, r, h), paint=HAY, sub=2, jitter=0.05)
    for i in range(12):
        a = i / 12 * math.tau + k.r.random() * 0.4
        k.tube([(x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5, h * 0.8), (x + math.cos(a) * r * 1.3, y + math.sin(a) * r * 1.3, h * (0.5 + k.r.random() * 0.8))], [0.05, 0.0], paint=WHEAT, n=4)


def bed(k, w, d, z, h=0.2, n=44):
    """The hay in a roost `w` × `d` with its rim at `z`: heaped, its stalks hanging out over the rim."""
    k.ball(1, (0, 0, z - h), scale=(w / 2, d / 2, h * 1.15), paint=HAY, sub=3, jitter=0.06)
    for i in range(n):
        a = i / n * math.tau + k.r.random() * 0.1; c, s = math.cos(a), math.sin(a)
        m = 1 / max(abs(c) / (w / 2), abs(s) / (d / 2))  # (out to the rim, that way)
        o = 0.12 + k.r.random() * 0.26; up = 0.1 + k.r.random() * 0.16; t = (k.r.random() - 0.5) * 0.3
        k.tube([(c * m * 0.72, s * m * 0.72, z - 0.03), (c * m * 0.95, s * m * 0.95, z + up), (c * (m + o) - s * t, s * (m + o) + c * t, z + up * 0.6 - k.r.random() * 0.12)], [0.06, 0.05, 0.0], paint=WHEAT, n=4)


def barrel(k, x, y, r=0.3, h=0.72, lid=True):
    k.cyl(r * 0.84, r, h / 2, (x, y, 0), n=10, paint=BARREL); k.cyl(r, r * 0.84, h / 2, (x, y, h / 2), n=10, paint=BARREL)
    for z, f in ((0.12, 0.93), (h - 0.17, 0.93)): k.cyl(r * f + 0.02, r * f + 0.02, 0.06, (x, y, z), n=10, paint=HOOP)
    if not lid: k.ball(1, (x, y, h - 0.02), scale=(r * 0.8, r * 0.8, 0.14), paint=HAY, sub=2, jitter=0.03)


def gryphon():
    k = Kit('lm_roost_gryphon', seed=901)
    W, D, Z = 2.3, 2.5, 0.52  # (across, along, the foot of its beams)
    for sx in (-1, 1):
        for y in (-D / 2 + 0.14, 0.0, D / 2 - 0.14):  # (splayed stumps under it)
            k.cyl(0.25, 0.165, Z + 0.02, (sx * (W / 2 - 0.1), y, 0), rot=(0, -4 * sx, 0), n=7, paint=STUMP, jitter=0.03)
    k.box((W - 0.2, D - 0.2, 0.1), (0, 0, Z), paint=BEAM)
    for sx in (-1, 1): k.box((0.22, D - 0.1, 0.32), (sx * (W / 2 - 0.1), 0, Z), paint=BEAM, bevel=0.025, jitter=0.02)
    for sy in (-1, 1): k.box((W - 0.1, 0.22, 0.32), (0, sy * (D / 2 - 0.1), Z), paint=BEAM, bevel=0.025, jitter=0.02)
    for sx in (-1, 1):
        for sy in (-1, 1):  # (its corners: pale blocks standing proud, the blue iron straps beside them)
            k.box((0.36, 0.36, 0.44), (sx * (W / 2 - 0.1), sy * (D / 2 - 0.1), Z - 0.05), paint=BLOCK, bevel=0.035, jitter=0.02)
            k.box((0.13, 0.27, 0.37), (sx * (W / 2 - 0.4), sy * (D / 2 - 0.1), Z - 0.025), paint=BLUE, bevel=0.015)
            k.box((0.27, 0.13, 0.37), (sx * (W / 2 - 0.1), sy * (D / 2 - 0.4), Z - 0.025), paint=BLUE, bevel=0.015)
    bed(k, W - 0.4, D - 0.4, Z + 0.34)
    barrel(k, 0.95, 1.72); barrel(k, 0.28, 1.84, 0.27, 0.62, lid=False)
    heap(k, -0.8, 1.66, 0.5); straw(k, 1.45, 2.1, 22)
    k.export(OUT)


def hippogryph():
    k = Kit('lm_roost_hippogryph', seed=902)
    W, D, Z = 2.2, 2.6, 0.3
    k.ball(1, (0, 0, Z + 0.1), scale=(W / 2 - 0.1, D / 2 - 0.1, 0.2), paint=ELF, sub=3)  # (the bowl under it)
    for sx in (-1, 1):  # (its sides: carved timbers sweeping up and curling out at both ends)
        k.tube([(sx * 0.5, -D / 2 - 0.34, Z + 0.72), (sx * 0.62, -D / 2 - 0.16, Z + 0.52), (sx * (W / 2 - 0.2), -D / 2 + 0.24, Z + 0.32), (sx * (W / 2), 0, Z + 0.24), (sx * (W / 2 - 0.2), D / 2 - 0.24, Z + 0.32), (sx * 0.62, D / 2 + 0.14, Z + 0.52), (sx * 0.5, D / 2 + 0.32, Z + 0.72)],
               [0.03, 0.1, 0.14, 0.15, 0.14, 0.1, 0.03], paint=ELF, n=7)
        k.tube([(sx * (W / 2 - 0.16), -D / 2 + 0.22, Z + 0.42), (sx * (W / 2 + 0.03), 0, Z + 0.35), (sx * (W / 2 - 0.16), D / 2 - 0.22, Z + 0.42)], [0.03, 0.035, 0.03], paint=ELF_PALE, n=5)  # (a pale inlay along each)
        for sy in (-1, 1):  # (red posts, flared and capped, at its corners)
            x, y = sx * (W / 2 - 0.12), sy * (D / 2 - 0.3)
            k.cyl(0.21, 0.14, 0.5, (x, y, 0), n=6, paint=ELF_RED); k.cyl(0.14, 0.2, 0.3, (x, y, 0.5), n=6, paint=ELF_RED); k.cyl(0.21, 0.0, 0.16, (x, y, 0.8), n=6, paint=ELF_PALE)
    for sy in (-1, 1): k.tube([(-0.72, sy * (D / 2 - 0.02), Z + 0.32), (0, sy * (D / 2 + 0.06), Z + 0.22), (0.72, sy * (D / 2 - 0.02), Z + 0.32)], [0.1, 0.12, 0.1], paint=ELF, n=6)
    bed(k, W - 0.35, D - 0.4, Z + 0.36, n=38)
    # A low table at its back with a candle and a bowl of grain, as at Talonbranch.
    x, y = 0.72, 1.92
    k.cyl(0.2, 0.09, 0.34, (x, y, 0), n=7, paint=ELF); k.cyl(0.09, 0.3, 0.2, (x, y, 0.34), n=7, paint=ELF); k.cyl(0.42, 0.42, 0.07, (x, y, 0.54), n=12, paint=ELF)
    k.cyl(0.1, 0.17, 0.09, (x - 0.14, y - 0.08, 0.61), n=9, paint=ELF_PALE); k.ball(1, (x - 0.14, y - 0.08, 0.69), scale=(0.14, 0.14, 0.05), paint=WHEAT, sub=1)
    k.cyl(0.045, 0.04, 0.2, (x + 0.18, y + 0.04, 0.61), n=6, paint=HIDE); k.ball(1, (x + 0.18, y + 0.04, 0.87), scale=(0.035, 0.035, 0.07), paint=FLAME, sub=1)
    heap(k, -0.6, 1.72, 0.42); straw(k, 1.45, 2.0, 14)
    k.export(OUT)


def wyvern():
    k = Kit('lm_roost_wyvern', seed=903)
    n = 11
    def ring(r, i, m, z, rad):
        a = i / m * math.tau + 0.2; x, y = math.cos(a) * r, math.sin(a) * r
        lean = 5; bm = k.cyl(rad * 1.12, rad * 0.95, z, (x, y, 0), rot=(-lean * math.sin(a) * -1, lean * math.cos(a) * -1, k.r.random() * 60), n=8, paint=LOG, jitter=0.05, rings=3)
        k.cyl(rad * 0.84, rad * 0.8, 0.02, (x * (1 - 0.0) - math.cos(a) * math.sin(math.radians(lean)) * z, y - math.sin(a) * math.sin(math.radians(lean)) * z, z * math.cos(math.radians(lean)) + 0.005), n=8, paint=LOG_END)
    for i in range(n): ring(0.88, i, n, 1.62 + 0.3 * k.r.random() * (1 if math.sin(i / n * math.tau + 0.2) > -0.5 else 0.3), 0.27)
    for i in range(4): ring(0.35, i, 4, 1.5 + 0.12 * k.r.random(), 0.32)
    for z, r in ((0.62, 1.12), (0.74, 1.115), (1.24, 1.07), (1.36, 1.065)):  # (roped round twice)
        k.tube([(math.cos(a) * r * (1 + 0.012 * math.sin(a * n)), math.sin(a) * r * (1 + 0.012 * math.sin(a * n)), z + 0.03 * math.sin(a * 3 + z * 9)) for a in (i / 28 * math.tau for i in range(29))], 0.07, paint=ROPE, n=6, cap=False)
    k.ball(0.13, (0.35, -1.06, 1.3), paint=ROPE, sub=1); k.tube([(0.35, -1.12, 1.28), (0.42, -1.2, 1.05), (0.4, -1.18, 0.86)], [0.05, 0.045, 0.02], paint=ROPE, n=5)
    # Painted drums and straw at its foot, as at Thunder Bluff.
    for x, y, r, h in ((1.2, 1.2, 0.34, 0.66), (0.66, 1.58, 0.25, 0.44)):
        k.cyl(r * 0.8, r, h / 2, (x, y, 0), n=10, paint=DRUM); k.cyl(r, r * 0.9, h / 2, (x, y, h / 2), n=10, paint=DRUM)
        k.cyl(r * 1.03, r * 1.03, 0.09, (x, y, h * 0.45), n=10, paint=TEAL); k.cyl(r * 0.94, r * 0.94, 0.05, (x, y, h), n=10, paint=HIDE)
    heap(k, -0.95, 1.35, 0.48); heap(k, -1.42, 0.6, 0.34, 0.12); straw(k, 1.3, 2.0, 24)
    k.export(OUT)


def skull(k, x, y, z, s=1.0, face=-1):
    """An iron plate with a skull on it, facing `face` along Y."""
    k.box((0.52 * s, 0.1, 0.56 * s), (x, y, z), paint=IRON, bevel=0.03)
    f = y + face * 0.07
    k.ball(1, (x, f, z + 0.33 * s), scale=(0.19 * s, 0.08, 0.17 * s), paint=IRON, sub=2); k.box((0.2 * s, 0.09, 0.15 * s), (x, f, z + 0.08 * s), paint=IRON)
    for sx in (-1, 1): k.ball(1, (x + sx * 0.08 * s, f + face * 0.06, z + 0.32 * s), scale=(0.05 * s, 0.035, 0.055 * s), paint=VOID, sub=1)
    k.box((0.16 * s, 0.03, 0.035 * s), (x, f + face * 0.045, z + 0.13 * s), paint=VOID)


def chain(k, x, y, top, bot):
    n = max(2, round((top - bot) / 0.13))
    for i in range(n):
        z = top - (i + 0.5) * (top - bot) / n; w = 0.05
        a = (w, 0) if i % 2 else (0, w)
        k.tube([(x - a[0], y - a[1], z), (x, y, z + 0.09), (x + a[0], y + a[1], z), (x, y, z - 0.09), (x - a[0], y - a[1], z)], 0.02, paint=IRON, n=4, cap=False)


def hoop(k, x, y, z, r):
    """A spiked hoop of thorny iron and rope, level, hung on a chain."""
    k.tube([(x + math.cos(a) * r, y + math.sin(a) * r, z + 0.03 * math.sin(a * 3)) for a in (i / 20 * math.tau for i in range(21))], 0.06, paint=GRIM, n=6, cap=False)
    for i in range(7):
        a = i / 7 * math.tau + 0.3; c, s = math.cos(a), math.sin(a)
        k.tube([(x + c * r, y + s * r, z), (x + c * (r + 0.2) - s * 0.06, y + s * (r + 0.2) + c * 0.06, z + 0.06)], [0.045, 0.0], paint=IRON, n=5)
    for i in range(3):  # (hung by three ropes from the chain's foot)
        a = i / 3 * math.tau; k.tube([(x + math.cos(a) * r, y + math.sin(a) * r, z), (x, y, z + 0.4)], 0.022, paint=GRIM, n=4)


def bat():
    k = Kit('lm_roost_bat', seed=904)
    # (The post stands at the back, its beam reaching out over the middle, where the bat hangs: BEASTS in src/ui/folk.ts.)
    k.cyl(0.52, 0.36, 1.3, (0, 1.1, 0), rot=(0, 0, 10), n=9, paint=GRIM, jitter=0.05, rings=2)
    k.cyl(0.4, 0.4, 0.13, (0, 1.1, 1.22), n=9, paint=IRON_D)
    k.box((0.5, 0.46, 2.9), (0.02, 1.12, 1.2), rot=(3, 0, 0), paint=GRIM, taper=0.82, jitter=0.03, bevel=0.04)
    k.box((0.4, 3.3, 0.42), (0, -0.1, 3.85), rot=(-3, 0, 0), paint=GRIM, bevel=0.04, jitter=0.03)
    for y in (-1.72, 1.5): k.box((0.47, 0.16, 0.5), (0, y, 3.8 + (0.08 if y < 0 else -0.08)), paint=IRON_D, bevel=0.02)
    k.box((0.24, 1.0, 0.24), (0, 0.55, 3.2), rot=(-42, 0, 0), paint=GRIM)  # (a brace)
    skull(k, 0, 0.8, 1.6, 0.9); skull(k, 0, 0.84, 3.2, 0.95)
    hoop(k, 0, -0.5, 3.0, 0.62); chain(k, 0, -0.5, 3.9, 3.36)
    for x, y, bot in ((0.6, -0.65, 2.0), (-0.58, -0.35, 2.3)):  # (rings hung off the hoop)
        chain(k, x, y, 3.0, bot + 0.22); k.tube([(x + math.cos(a) * 0.17, y, bot + math.sin(a) * 0.17 + 0.05) for a in (i / 10 * math.tau for i in range(11))], 0.04, paint=IRON, n=5, cap=False)
    # A shovel leant on the post, a bucket, and dirty straw under the bats.
    k.tube([(0.62, 0.72, 0.42), (0.42, 0.98, 1.62)], 0.035, paint=BEAM, n=6); k.box((0.28, 0.05, 0.42), (0.65, 0.68, 0.02), rot=(-10, 8, 0), paint=IRON, taper=0.9)
    k.cyl(0.18, 0.23, 0.36, (-0.72, 1.05, 0), n=9, paint=GRIM); k.cyl(0.235, 0.235, 0.05, (-0.72, 1.05, 0.26), n=9, paint=HOOP)
    heap(k, 0.0, -0.45, 0.6, 0.1); straw(k, 0.5, 1.5, 24)
    k.export(OUT)


# ── The banners ───────────────────────────────────────────────────────────────────────────────────────────────────
def outline(k, pts, y, paint, s=1.0, at=(0, 0)):
    """A flat shape (x, z outline) stood on a banner, both faces: `at` its middle."""
    flat = [Vector((at[0] + x * s, 0, at[1] + z * s)) for x, z in pts]
    for side in (-1, 1):
        bm = bmesh.new(); vs = [bm.verts.new((v.x, side * abs(y), v.z)) for v in flat]
        for tri in tessellate_polygon([flat]):
            f = bm.faces.new([vs[i] for i in tri]); f.normal_update()
            if f.normal.y * side < 0: f.normal_flip()
        k._add(bm, paint, None)


def dragonhawk():
    k = Kit('lm_roost_dragonhawk', seed=905)
    CREAM, OCHRE, GILT, SILK = Paint('#b8a88c', top='#e0d4b8', dark=0.66, blotch=0.25), Paint('#a0622a', top='#cc8c44', dark=0.62, blotch=0.3), Paint('#c89430', top='#ecc058', dark=0.7, blotch=0.2), Paint('#98201c', top='#cc3c2c', dark=0.66, blotch=0.25)
    k.cyl(1.36, 1.28, 0.14, (0, 0, 0), n=16, paint=CREAM); k.cyl(1.06, 0.92, 0.3, (0, 0, 0.14), n=16, paint=CREAM); k.cyl(1.06, 1.14, 0.1, (0, 0, 0.44), n=16, paint=OCHRE)
    k.ball(1, (0, 0, 0.54), scale=(0.98, 0.98, 0.2), paint=SILK, sub=3)
    for i in range(8):  # (gold studs round the lip, and a tassel under each other one)
        a = i / 8 * math.tau; c, s = math.cos(a), math.sin(a); k.ball(0.07, (c * 1.12, s * 1.12, 0.5), paint=GILT, sub=1)
    for a in (0.62, 2.52, 3.76, 5.66):  # (horns at its corners, swept out, up and curled in again)
        c, s = math.cos(a), math.sin(a)
        k.tube([(c * 0.95, s * 0.95, 0.08), (c * 1.3, s * 1.3, 0.34), (c * 1.42, s * 1.42, 0.8), (c * 1.28, s * 1.28, 1.2), (c * 1.02, s * 1.02, 1.34), (c * 0.92, s * 0.92, 1.18)], [0.15, 0.17, 0.14, 0.1, 0.07, 0.0], paint=GILT, n=6)
        k.ball(0.1, (c * 1.4, s * 1.4, 0.36), paint=OCHRE, sub=1)
    # A dish of fruit and a tall jar behind it.
    x, y = 0.62, 1.78
    k.cyl(0.2, 0.08, 0.3, (x, y, 0), n=8, paint=OCHRE); k.cyl(0.08, 0.36, 0.2, (x, y, 0.3), n=10, paint=OCHRE)
    for i in range(6): a = i * 1.05; k.ball(0.1, (x + math.cos(a) * 0.18, y + math.sin(a) * 0.18, 0.54), paint=Paint(('#c03890', '#e0a828', '#58a040')[i % 3], dark=0.7), sub=1)
    k.cyl(0.16, 0.28, 0.42, (-0.7, 1.7, 0), n=9, paint=SILK); k.cyl(0.28, 0.13, 0.32, (-0.7, 1.7, 0.42), n=9, paint=SILK); k.cyl(0.13, 0.2, 0.14, (-0.7, 1.7, 0.74), n=9, paint=GILT)
    k.export(OUT)


def scourgegryphon():
    k = Kit('lm_roost_scourgegryphon', seed=907)
    SOIL, SKULL, SPIKE, COLD = Paint('#43303c', top='#65495a', dark=0.55, blotch=0.4, var='#362632'), Paint('#a89e78', top='#d6cca4', dark=0.6, blotch=0.25), Paint('#30333e', top='#565c6c', dark=0.6, edge=0.35), Paint('#58c0ff', glow=('#58c0ff', 1.0))
    k.ball(1, (0, 0, 0.0), scale=(1.42, 1.42, 0.52), paint=SOIL, sub=3, jitter=0.07)
    def skull(x, y, z, r, a):
        c, s = math.cos(a), math.sin(a); at = lambda f, l, u: (x + c * f * r - s * l * r, y + s * f * r + c * l * r, z + u * r)
        k.ball(r, (x, y, z), scale=(1, 0.95, 0.95), paint=SKULL, sub=2); k.ball(r * 0.6, at(0.62, 0, -0.62), paint=SKULL, sub=1)
        for l in (-0.38, 0.38): k.ball(r * 0.25, at(0.86, l, 0.02), paint=VOID, sub=1)
    for i in range(9): a = i / 9 * math.tau + 0.2; d = 1.12 + 0.16 * (i % 2); skull(math.cos(a) * d, math.sin(a) * d, 0.24 - 0.1 * (i % 2), 0.17 + 0.03 * (i % 3), a + 0.4 * (i % 3 - 1))
    for sx in (-1, 1):  # (some great beast's ribs, up out of the earth on either side)
        for i, y in enumerate((-0.6, 0.0, 0.6)):
            h = 1.0 - 0.18 * abs(i - 1); k.tube([(sx * 1.2, y, 0.05), (sx * 1.5, y, 0.45), (sx * 1.46, y + 0.04, 0.85 * h), (sx * 1.18, y + 0.08, 1.12 * h)], [0.1, 0.09, 0.065, 0.0], paint=SKULL, n=6)
    for a in (1.15, 2.0, 4.3, 5.1): c, s = math.cos(a), math.sin(a); k.tube([(c * 1.35, s * 1.35, 0), (c * 1.52, s * 1.52, 0.55), (c * 1.62, s * 1.62, 1.05)], [0.09, 0.07, 0.0], paint=SPIKE, n=5)
    # A cold brazier of bones behind it, and a heap of what it's been fed.
    k.cyl(0.13, 0.2, 0.5, (0.75, 1.75, 0), n=6, paint=SPIKE); k.cyl(0.2, 0.36, 0.2, (0.75, 1.75, 0.5), n=8, paint=SPIKE); k.ball(0.27, (0.75, 1.75, 0.72), scale=(1, 1, 0.5), paint=COLD, sub=1); k.tube([(0.75, 1.75, 0.7), (0.78, 1.73, 0.98), (0.73, 1.76, 1.25)], [0.17, 0.1, 0.0], paint=COLD, n=5)
    for x, y, z, r in ((-0.6, 1.72, 0.17, 0.19), (-0.95, 1.8, 0.15, 0.17), (-0.76, 1.78, 0.42, 0.17)): skull(x, y, z, r, 1.4 + x)
    k.export(OUT)


GRYPHON_SIGN = [  # (a gryphon rearing: an eagle's hooked head and claws, a great wing raised, a lion's haunch and tail)
    (-0.5, 0.2), (-0.42, 0.33), (-0.28, 0.38), (-0.16, 0.32), (-0.1, 0.2), (-0.04, 0.12), (0.0, 0.34), (0.08, 0.52), (0.22, 0.64), (0.2, 0.52), (0.36, 0.56), (0.3, 0.43), (0.46, 0.42), (0.36, 0.31), (0.48, 0.24), (0.34, 0.18), (0.4, 0.07), (0.24, 0.05),
    (0.26, -0.08), (0.36, -0.12), (0.42, -0.02), (0.38, 0.0), (0.5, 0.08), (0.52, -0.06), (0.46, -0.18), (0.3, -0.24), (0.32, -0.36), (0.42, -0.5), (0.22, -0.5), (0.18, -0.34), (0.06, -0.26), (0.02, -0.38), (0.08, -0.5), (-0.12, -0.5),
    (-0.1, -0.3), (-0.12, -0.14), (-0.24, -0.2), (-0.42, -0.14), (-0.44, -0.24), (-0.5, -0.1), (-0.4, -0.06), (-0.24, -0.09), (-0.22, 0.0), (-0.4, 0.02), (-0.46, -0.03), (-0.48, 0.08), (-0.36, 0.1), (-0.24, 0.1), (-0.3, 0.2), (-0.38, 0.22), (-0.44, 0.12)]
STAG_SIGN = [  # (a hippogryph's head: a hooked beak, a feathered neck, antlers swept back)
    (-0.4, 0.02), (-0.3, 0.14), (-0.16, 0.2), (-0.14, 0.34), (-0.26, 0.46), (-0.2, 0.48), (-0.08, 0.4), (-0.08, 0.56), (-0.02, 0.6), (0.0, 0.42), (0.1, 0.52), (0.2, 0.52), (0.08, 0.38), (0.0, 0.3), (0.04, 0.18), (0.18, 0.08),
    (0.14, 0.02), (0.26, -0.08), (0.2, -0.12), (0.3, -0.26), (0.22, -0.28), (0.28, -0.46), (-0.08, -0.46), (-0.06, -0.24), (-0.12, -0.08), (-0.26, -0.06), (-0.36, -0.14)]
WYVERN_SIGN = [  # (a wyvern's two wings and its barbed tail)
    (0.0, 0.2), (0.1, 0.3), (0.22, 0.5), (0.26, 0.36), (0.5, 0.42), (0.42, 0.22), (0.52, 0.04), (0.34, 0.1), (0.3, -0.08), (0.18, 0.02), (0.08, -0.08), (0.1, -0.28), (0.04, -0.36), (0.14, -0.38), (0.0, -0.58),
    (-0.14, -0.38), (-0.04, -0.36), (-0.1, -0.28), (-0.08, -0.08), (-0.18, 0.02), (-0.3, -0.08), (-0.34, 0.1), (-0.52, 0.04), (-0.42, 0.22), (-0.5, 0.42), (-0.26, 0.36), (-0.22, 0.5), (-0.1, 0.3)]
BAT_SIGN = [  # (a bat hung by its feet, wings half spread)
    (0.05, 0.46), (0.06, 0.2), (0.2, 0.28), (0.44, 0.24), (0.36, 0.06), (0.4, -0.14), (0.26, -0.06), (0.2, -0.22), (0.1, -0.1), (0.1, -0.24), (0.16, -0.46), (0.05, -0.34),
    (-0.05, -0.34), (-0.16, -0.46), (-0.1, -0.24), (-0.1, -0.1), (-0.2, -0.22), (-0.26, -0.06), (-0.4, -0.14), (-0.36, 0.06), (-0.44, 0.24), (-0.2, 0.28), (-0.06, 0.2), (-0.05, 0.46)]


PHOENIX_SIGN = [  # (Silvermoon's phoenix: wings thrown up either side, a crested head, a long tail of flame)
    (0.0, 0.42), (0.06, 0.3), (0.05, 0.14), (0.16, 0.12), (0.28, 0.24), (0.32, 0.52), (0.4, 0.3), (0.5, 0.38), (0.48, 0.14), (0.38, -0.02), (0.24, -0.1), (0.12, -0.12), (0.12, -0.26), (0.24, -0.42), (0.1, -0.38), (0.0, -0.6),
    (-0.1, -0.38), (-0.24, -0.42), (-0.12, -0.26), (-0.12, -0.12), (-0.24, -0.1), (-0.38, -0.02), (-0.48, 0.14), (-0.5, 0.38), (-0.4, 0.3), (-0.32, 0.52), (-0.28, 0.24), (-0.16, 0.12), (-0.05, 0.14), (-0.12, 0.3)]


SKULL_SIGN = [  # (the Scourge's: a horned skull, long-jawed)
    (0.0, 0.3), (0.14, 0.27), (0.24, 0.18), (0.4, 0.26), (0.46, 0.46), (0.54, 0.24), (0.46, 0.06), (0.27, 0.0), (0.25, -0.12), (0.16, -0.2), (0.15, -0.38), (0.08, -0.3), (0.05, -0.46),
    (-0.05, -0.46), (-0.08, -0.3), (-0.15, -0.38), (-0.16, -0.2), (-0.25, -0.12), (-0.27, 0.0), (-0.46, 0.06), (-0.54, 0.24), (-0.46, 0.46), (-0.4, 0.26), (-0.24, 0.18), (-0.14, 0.27)]


def banner(name, cloth, trim, sign, mark, pole, shape):
    """A banner on a pole, its cloth facing the front and the back alike."""
    k = Kit(f'lm_flag_{name}', seed=910)
    CL, TR, SG = Paint(cloth, dark=0.8, blotch=0.12, smooth=True), Paint(trim, dark=0.8, blotch=0.15), Paint(mark, dark=0.95, blotch=0.08)
    if name == 'hippogryph':  # (a pale living branch, bent over at its top)
        k.tube([(0, 0.14, 0), (-0.05, 0.14, 1.2), (0.03, 0.14, 2.4), (0.0, 0.14, 3.2), (-0.12, 0.1, 3.52), (-0.3, 0.04, 3.55)], [0.13, 0.095, 0.08, 0.075, 0.06, 0.0], paint=pole, n=7)
        k.tube([(0.02, 0.12, 3.15), (0.2, 0.06, 3.4), (0.42, 0.02, 3.42)], [0.06, 0.05, 0.0], paint=pole, n=6)
    else:
        k.cyl(0.2, 0.14, 0.16, (0, 0.14, 0), n=8, paint=pole); k.cyl(0.075, 0.06, 3.4, (0, 0.14, 0.05), n=7, paint=pole)
        k.cyl(0.09, 0.0, 0.26, (0, 0.14, 3.44), n=6, paint=TR)
    w, top, bot = 0.5, 3.2, 1.65
    k.tube([(-w - 0.12, 0, top + 0.03), (w + 0.12, 0, top + 0.03)], 0.045, paint=pole, n=6)
    for sx in (-1, 1): k.ball(0.075, (sx * (w + 0.14), 0, top + 0.03), paint=TR, sub=1)
    k.box((0.1, 0.18, 0.1), (0, 0.08, top - 0.02), paint=pole)
    def cut(i):  # (the foot of the cloth: a point, a swallow's tail, tatters or square)
        u = abs(i / 8 - 1)
        return {'point': bot - 0.3 * (1 - u), 'tail': bot - 0.26 * u, 'torn': bot - (0.0, 0.2, 0.03, 0.27, 0.05)[i % 5], 'square': bot}[shape]
    for d, p, zz in ((0.0, TR, 0.0), (0.07, CL, 0.012)):  # (the trim, and the cloth over it, a hair prouder)
        bm = bmesh.new(); rows = []
        for sy in (-1, 1):
            a = [bm.verts.new(((i / 8 - 1) * (w - d), sy * (0.02 + zz), top - d * 0.6)) for i in range(17)]
            b = [bm.verts.new(((i / 8 - 1) * (w - d), sy * (0.02 + zz), cut(i) + d * 1.1)) for i in range(17)]
            for i in range(16):
                f = (a[i], b[i], b[i + 1], a[i + 1]); bm.faces.new(f if sy < 0 else f[::-1])
            rows.append((a, b))
        (a0, b0), (a1, b1) = rows
        for i in range(16): bm.faces.new((b0[i], b1[i], b1[i + 1], b0[i + 1]))
        for i in (0, 16): bm.faces.new((a0[i], a1[i], b1[i], b0[i]) if i == 0 else (a0[i], b0[i], b1[i], a1[i]))
        k._add(bm, p, None)
    outline(k, sign, 0.045, SG, 0.86, (0, (top + bot) / 2 - 0.02))
    if name == 'scourgegryphon':  # (its eyes)
        for sy in (-1, 1):
            for sx in (-1, 1): k.ball(0.075, (sx * 0.1, sy * 0.05, (top + bot) / 2 + 0.02), scale=(1.1, 0.3, 0.8), paint=VOID, sub=1)
    k.export(OUT)


FLAGS = {
    'gryphon': ('#a02420', '#d8b050', GRYPHON_SIGN, '#e8e4d8', BEAM, 'point'),
    'hippogryph': ('#3a2068', '#c8a040', STAG_SIGN, '#e8c848', Paint('#a89c84', top='#c8bca4', dark=0.6, blotch=0.3), 'square'),
    'wyvern': ('#7a1a14', '#2c2422', WYVERN_SIGN, '#dcd6c6', LOG, 'tail'),
    'dragonhawk': ('#b01c1c', '#dca63c', PHOENIX_SIGN, '#f0c050', Paint('#a8742c', top='#d8a448', dark=0.65, blotch=0.25), 'point'),
    'scourgegryphon': ('#1c2440', '#6a7488', SKULL_SIGN, '#c8d4e4', Paint('#30333e', top='#565c6c', dark=0.6, edge=0.35), 'torn'),
    'bat': ('#33284a', '#5c6470', BAT_SIGN, '#b8c4a8', GRIM, 'torn'),
}
for fn in (gryphon, hippogryph, wyvern, bat, dragonhawk, scourgegryphon):
    if not ONLY or f'roost_{fn.__name__}' in ONLY: fn()
for nm, a in FLAGS.items():
    if not ONLY or f'flag_{nm}' in ONLY: banner(nm, *a)
