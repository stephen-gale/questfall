# Outland's sights and the buildings of its peoples (Steve 2026-12-23: "Do outland and northrend zones and mobs... As accurate to
# the original as our others"). Our own designs in the game's look, WoW's shapes; each from the wiki's pictures of the place
# (the census: mobs/landmarks-outland/reference-brief.md on the models branch).
#
#   python scripts/blender/lm_outland.py <out dir> [piece ...]; then node scripts/landmarks.mjs <out dir>
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lm_north import *
from lm_north import build
from mathutils import Vector

FEL = Paint('#8cf020', glow=('#58d010', 1.1), refine=False); FELC = Paint('#b8f030', top='#e0ff70', dark=0.55, glow=('#80d010', 0.5), refine=False)
LEG = Paint('#2c2a2c', top='#4e4c4a', dark=0.4, blotch=0.35); LEGR = Paint('#4a3a2c', top='#74604a', dark=0.45)
RUST = Paint('#54463c', top='#80705e', dark=0.42, blotch=0.4, var='#463c3a'); FSTONE = Paint('#7a6a5a', top='#a89682', dark=0.42, blotch=0.4, var='#6a5a50', freq=0.7); ROOF = Paint('#4e3428', top='#7c5640', dark=0.42, blotch=0.4); SPIKE = Paint('#8a8c96', top='#c0c2ca', dark=0.45)
DR = Paint('#86643a', top='#b48c58', dark=0.45, blotch=0.3, var='#76603e'); DRD = Paint('#584228', top='#806444', dark=0.45, blotch=0.35); CY = Paint('#50e0f0', top='#c0ffff', glow=('#20b0d8', 0.7), refine=False)
EW = Paint('#d8d0c0', top='#fbf6ea', dark=0.5, blotch=0.2); ER = Paint('#b83a28', top='#e06a48', dark=0.5, blotch=0.25); EG = Paint('#d8a838', top='#ffe080', dark=0.55, refine=False)
CLAY = Paint('#b0704a', top='#dc9c70', dark=0.45, blotch=0.35, var='#9a6040'); REDR = Paint('#9a3024', top='#cc5840', dark=0.45, blotch=0.3); MAG = Paint('#8a2458', top='#c04a84', dark=0.45, blotch=0.35)
APX = Paint('#70d8b0', top='#f0d0ff', dark=0.5, blotch=0.6, var='#d890e0', glow=('#309070', 0.35)); PUR = Paint('#5a2c8c', top='#8a54c0', dark=0.45, blotch=0.3); PLASMA = Paint('#f0a0ff', glow=('#d050ff', 1.4), refine=False)
STEM = Paint('#8a86a8', top='#c0bcd8', dark=0.42, blotch=0.3); CAPB = Paint('#4c4a90', top='#8480c8', dark=0.42, blotch=0.45, var='#5a4a98'); CAPO = Paint('#e07028', top='#ffb060', glow=('#d05810', 0.6), refine=False); CAPR = Paint('#8c3a4a', top='#c86a70', dark=0.45, blotch=0.4)


def shroom(k, x, y, h, r, cap=CAPB, gill=CAPO, stem=STEM, lean=0.0):
    k.tube([(x, y, -0.1), (x + lean * 0.4, y, h * 0.5), (x + lean, y, h)], [r * 0.3, r * 0.2, r * 0.26], stem, n=8)
    k.cyl(r * 0.97, r * 0.3, r * 0.05, (x + lean, y, h - r * 0.04), n=12, paint=gill); k.ball(r, (x + lean, y, h), scale=(1, 1, 0.32), paint=cap, sub=2)


def spiked(k, x, y, w, h, z=0, n=6):
    """A fel orc tower: rough stone braced in black iron, a flared crown of steel blades."""
    k.cyl(w, w * 0.8, h, (x, y, z), n=8, paint=FSTONE, rings=3, jitter=0.1)
    for a, cx, cy in ring(8, w): k.tube([(x + cx * 1.12, y + cy * 1.12, z), (x + cx * 0.92, y + cy * 0.92, z + h * 0.7), (x + cx * 1.2, y + cy * 1.2, z + h)], 0.2, LEG, n=5)
    k.cyl(w * 1.1, w * 1.35, 0.5, (x, y, z + h), n=8, paint=LEG); k.cyl(w * 1.3, w * 0.5, 0.8, (x, y, z + h + 0.5), n=8, paint=ROOF)
    for a, cx, cy in ring(n, w * 1.2): k.tube([(x + cx, y + cy, z + h + 0.3), (x + cx * 1.35, y + cy * 1.35, z + h + 1.5), (x + cx * 1.2, y + cy * 1.2, z + h + 2.8)], [0.24, 0.18, 0.02], SPIKE, n=5)


def hellfirecitadel():
    k = Kit('lm_hellfire_citadel', seed=1401)
    for s in (-1, 1):
        k.box((6.4, 2.2, 5.0), (s * 6.2, 1.6, 0), rot=(0, 0, s * 8), paint=FSTONE, taper=0.94, bevel=0.1); spiked(k, s * 10.0, 1.2, 1.8, 6.4); spiked(k, s * 3.4, 0.8, 1.6, 7.8)
        for t in range(4): k.tube([(s * (4.6 + t * 1.3), 0.4, 0), (s * (4.7 + t * 1.3), 0.3, 4.2), (s * (4.7 + t * 1.3), -0.5, 6.2)], [0.3, 0.26, 0.03], LEG, n=5)
        k.box((0.8, 0.1, 2.6), (s * 6.4, 0.2, 2.0), paint=REDR)
    k.box((5.6, 3.0, 7.0), (0, 2.0, 0), paint=RUST, taper=0.9, bevel=0.1); k.cyl(2.5, 2.0, 5.6, (0, 2.6, 7.0), n=8, paint=FSTONE, rings=2)
    for i, (a, x, y) in enumerate(ring(8, 2.4)): k.tube([(x, 2.6 + y, 6.8), (x * 1.15, 2.6 + y * 1.15, 10.0), (x * 1.5, 2.6 + y * 1.5, 12.2), (x * 1.2, 2.6 + y * 1.2, 14.4)], [0.34, 0.3, 0.26, 0.03], LEG, n=5)
    k.cyl(2.9, 0.3, 2.2, (0, 2.6, 12.4), n=8, paint=ROOF); spike(k, (0, 2.6, 14.0), (0, 0, 1), 2.6, 0.3, SPIKE)
    k.ball(1.7, (0, 0.4, 5.6), scale=(1, 0.5, 1), paint=LEG, sub=2); k.ball(1.0, (0, -0.35, 5.6), scale=(1, 0.3, 1), paint=FIRE, sub=2)
    k.box((2.6, 0.5, 3.4), (0, 0.4, 0), paint=HOLE)
    for t in range(5): k.box((0.16, 0.16, 3.4), (-1.0 + t * 0.5, 0.1, 0), paint=IRON); spike(k, (-1.0 + t * 0.5, 0.0, 3.6), (0, -0.4, -1), 0.8, 0.14, SPIKE)
    for x in (-3.6, 3.6): torch(k, x, -1.8, h=2.0)
    k.export(OUT)


def felorctower():
    k = Kit('lm_felorc_tower', seed=1402); spiked(k, 0, 1.6, 2.2, 5.6)
    for s in (-1, 1):
        k.box((4.6, 1.2, 3.0), (s * 4.2, 1.2, 0), rot=(0, 0, s * 14), paint=FSTONE, taper=0.92, bevel=0.08); k.tube([(s * 6.6, 0.6, 0), (s * 6.6, 0.4, 2.8), (s * 6.8, -0.4, 4.6)], [0.4, 0.36, 0.03], LEG, n=5)
        for t in range(3): spike(k, (s * (2.8 + t * 1.4), 1.0, 2.9), (0, -0.2, 1), 1.2, 0.18, SPIKE)
        for a in range(3): st = k.mark(); [k.tube([(-0.9 * math.cos(b), -0.9 * math.sin(b), -0.6), (0.9 * math.cos(b), 0.9 * math.sin(b), 0.6)], [0.12, 0.1], SPIKE, n=4) for b in (0, 1.05, 2.1)]; k.group(st, (s * (2.6 + a * 1.9), -2.6 - (a % 2) * 0.7, 0.6), (0, 0, a * 40))
    k.box((1.5, 0.4, 2.2), (0, -0.55, 0), paint=HOLE); k.box((1.2, 0.1, 2.2), (0, -0.5, 2.9), paint=REDR); torch(k, -1.5, -1.2); torch(k, 1.5, -1.2); k.export(OUT)


def felorchold():
    """A clan's hold: a stone hall under a spiked iron roof, a scaffold watchtower, a leaning stake wall."""
    k = Kit('lm_felorc_hold', seed=1403); k.cyl(3.8, 3.4, 2.8, (0.6, 2.4, 0), n=8, paint=FSTONE, jitter=0.12); k.cyl(4.6, 2.4, 1.5, (0.6, 2.4, 2.7), n=8, paint=RUST); k.cyl(2.5, 0.5, 1.4, (0.6, 2.4, 4.2), n=8, paint=ROOF)
    for a, x, y in ring(8, 4.3): k.tube([(0.6 + x, 2.4 + y, 2.6), (0.6 + x * 0.8, 2.4 + y * 0.8, 3.9), (0.6 + x * 0.7, 2.4 + y * 0.7, 5.6)], [0.26, 0.24, 0.02], SPIKE, n=5)
    k.box((1.8, 0.4, 2.0), (0.6, -1.2, 0), paint=HOLE)
    for sx in (-1, 1):
        for sy in (-1, 1): k.tube([(-6.0 + sx * 1.3, 0.6 + sy * 1.3, 0), (-6.0 + sx * 0.9, 0.6 + sy * 0.9, 5.0)], 0.22, WOOD_D, n=6)
        k.tube([(-6.0 + sx * 1.2, -0.6, 0.3), (-6.0 - sx * 1.0, -0.5, 3.8)], 0.13, WOOD_D, n=5)
    k.box((2.6, 2.6, 0.26), (-6.0, 0.6, 4.6), paint=WOOD); k.cyl(2.1, 0.1, 1.5, (-6.0, 0.6, 6.4), rot=(0, 0, 45), n=4, paint=REDR)
    for sx in (-1, 1): [k.cyl(0.1, 0.1, 1.7, (-6.0 + sx * 1.1, 0.6 + sy * 1.1, 4.8), n=5, paint=WOOD_D) for sy in (-1, 1)]
    for i, (a, x, y) in enumerate(ring(22, 7.4, 184, 356)):
        if abs(x) > 1.5: spike(k, (x, y * 0.72 + 0.8, 0), (x * 0.03, -0.3, 1), 2.2 + (i % 3) * 0.3, 0.24, WOOD_D if i % 4 else SPIKE)
    k.cyl(0.8, 0.7, 0.5, (3.4, -2.4, 0), n=8, paint=LEG); k.cyl(0.55, 0, 1.2, (3.4, -2.4, 0.4), n=6, paint=FIRE); torch(k, -1.4, -2.2); torch(k, 2.4, -2.2)
    k.box((0.9, 0.1, 1.8), (4.8, -1.2, 1.6), paint=REDR); k.cyl(0.12, 0.12, 3.6, (4.8, -1.1, 0), n=5, paint=WOOD_D); k.export(OUT)


def gate(k, x, y, s=1.0, rz=0):
    """A Legion warp gate's black claw, a green crystal held in it."""
    st = k.mark(); k.cyl(1.1, 0.8, 0.6, (0, 0, 0), n=7, paint=LEG)
    for a, cx, cy in ring(4, 1.0, 45, 405): k.tube([(cx * 0.8, cy * 0.8, 0.3), (cx * 1.3, cy * 1.3, 1.2), (cx * 0.8, cy * 0.8, 2.2), (cx * 0.35, cy * 0.35, 2.6)], [0.34, 0.3, 0.2, 0.03], LEG, n=5)
    for dx, L in ((0, 2.2), (0.35, 1.4), (-0.35, 1.5)): k.tube([(dx, 0, 1.0), (dx * 1.4, 0, 1.0 + L * 0.45), (dx * 1.2, 0, 1.0 + L)], [0.14, 0.36, 0.02], FELC, n=5)
    k.group(st, (x, y, 0), (0, 0, rz), s)


def forgecamp():
    """A Legion forge camp: a black beaked engine with fire in its belly, crystal claws, obelisks, the horned sigil burning over a flame."""
    k = Kit('lm_forge_camp', seed=1404); G = Paint('#2e2a26', top='#443e34', dark=0.8, blotch=0.4)
    k.cyl(7.0, 6.7, 0.1, (0, 0, 0), n=20, paint=G)
    k.ball(2.0, (0.4, 2.6, 1.2), scale=(1.25, 1, 0.9), paint=LEG, sub=2, jitter=0.12); k.tube([(1.4, 2.6, 2.2), (2.6, 2.4, 3.6), (2.4, 1.6, 5.0), (0.8, 0.8, 5.2), (0.0, 0.4, 4.2)], [0.9, 0.7, 0.6, 0.45, 0.05], LEG, n=7)
    for s in (-1, 1): k.tube([(0.4 + s * 1.8, 2.2, 1.6), (0.4 + s * 3.0, 1.4, 2.4), (0.4 + s * 3.2, 0.6, 0)], [0.45, 0.4, 0.12], LEG, n=6); k.ball(0.3, (0.4 + s * 0.6, 0.85, 1.6), scale=(1, 0.5, 1), paint=FEL, sub=1)
    k.box((1.5, 0.4, 0.8), (0.4, 0.75, 0.3), paint=FEL); gate(k, -4.6, 0.6, 1.0, 20); gate(k, 4.8, -0.6, 0.85, -30)
    for x, y, h in ((-3.0, 4.8, 3.6), (4.4, 4.4, 4.2), (-5.8, -2.6, 2.8), (6.0, 2.4, 3.0)): k.cyl(0.62, 0.36, h, (x, y, 0), n=5, paint=LEG, rings=2); k.box((0.2, 0.1, h * 0.5), (x, y - 0.52, h * 0.25), paint=FEL); spike(k, (x, y, h), (0.2, -0.3, 1), 0.9, 0.3, LEG)
    x, y = -1.2, -2.6; k.cyl(1.2, 0.9, 0.4, (x, y, 0), n=8, paint=LEG); k.cyl(0.62, 0.12, 3.4, (x, y, 0.3), n=7, paint=FEL)
    for s in (-1, 1): k.tube([(x, y, 3.7), (x + s * 0.55, y, 4.4), (x + s * 1.3, y, 4.6), (x + s * 1.7, y, 5.5)], [0.1, 0.16, 0.14, 0.02], FEL, n=4)
    for i in range(6): k.rock(0.35, (math.cos(i * 1.3) * 5.2, -1.6 - i % 3, 0.05), paint=LEG, rough=0.3)
    k.export(OUT)


def fallenreaver():
    """Expedition Point's wreck: a fel reaver fallen on its face, sandbags round it."""
    k = Kit('lm_fallen_reaver', seed=1405); M = Paint('#3c4034', top='#666c56', dark=0.42, blotch=0.35)
    k.box((4.6, 5.6, 2.4), (0, 0.8, 0), rot=(4, 0, 12), paint=M, taper=0.8, bevel=0.3); k.ball(1.2, (0.9, -3.0, 0.8), scale=(1, 1.1, 0.9), paint=M, sub=2); k.box((1.2, 0.5, 0.22), (1.1, -4.1, 0.9), paint=FEL)
    for s in (-1, 1):
        k.tube([(s * 2.3, -1.6, 1.9), (s * 4.4, -2.4, 1.2), (s * 5.2, -5.0, 0.6)], [1.2, 0.8, 0.9], M, n=8); k.cyl(1.4, 1.4, 2.2, (s * 5.2, -4.6, 0.9), rot=(80, 0, 0), n=10, paint=M)
        for a, x, y in ring(8, 1.42): k.box((0.22, 2.2, 0.22), (s * 5.2 + x, -5.6, 0.8 + y), paint=LEG)
        for t in range(3): spike(k, (s * (1.7 + t * 0.2), -1.4 + t * 1.5, 2.2), (s * 0.4, 0.3, 1), 1.6, 0.34, SPIKE)
        k.tube([(s * 1.4, 3.6, 1.0), (s * 2.0, 5.6, 0.8), (s * 2.2, 7.2, 0.4)], [0.95, 0.7, 1.0], M, n=8)
    k.box((2.2, 1.6, 0.2), (0.2, 1.4, 2.35), rot=(4, 0, 12), paint=FEL)
    for i in range(7): k.ball(0.42, (-6.8 + i * 0.6, -4.6 - (i % 2) * 0.2, 0.2 + (i % 2) * 0.3), scale=(1.3, 0.8, 0.6), paint=Paint('#a08860', top='#c8b088', dark=0.6), sub=1)
    k.export(OUT)


def rift(name, col, lit, seed):
    k = Kit(name, seed=seed); V = Paint(col, top='#a0c8ff', glow=(lit, 1.0), refine=False); D = Paint('#12103a', dark=0.7, glow=('#1010a0', 0.5)); R = Paint('#4a3050', top='#745078', dark=0.42, blotch=0.35)
    k.ball(1.9, (0, 0.4, 4.0), paint=D, sub=3, jitter=0.1)
    for j, (r, tz, tx) in enumerate(((2.5, 0.3, 0.2), (3.0, -0.5, 0.6), (2.8, 1.1, -0.4), (3.4, 0.1, 1.2))): k.tube([(math.cos(t) * r, 0.4 + math.sin(t) * r * math.cos(tx), 4.0 + math.sin(t) * r * math.sin(tx) + math.cos(t) * r * math.sin(tz) * 0.6) for t in [i * 0.3 + j for i in range(16)]], [0.02] + [0.13] * 14 + [0.02], V, n=4)
    for i, (a, x, y) in enumerate(ring(9, 5.2, -50, 230)): k.rock(0.7 + (i * 5 % 4) * 0.25, (x, y, 0 if i % 2 else 0.8 + i * 0.35), paint=R, rough=0.3)
    k.cyl(4.0, 3.6, 0.1, (0, 0.4, 0), n=16, paint=Paint('#2a1c40', top='#443060', dark=0.8)); k.export(OUT)
def voidrift(): rift('lm_void_rift', '#5070ff', '#2040f0', 1406)


def felpool():
    """Aggonar's pools: bubbling fel-green blood in a rotten hollow, gape-mouthed growths, blighted horns of rock."""
    k = Kit('lm_fel_pool', seed=1407); G = Paint('#6a6a2c', top='#98983e', dark=0.6, blotch=0.45); R = Paint('#7a7a34', top='#b0b050', dark=0.42, blotch=0.4)
    k.cyl(7.0, 6.8, 0.1, (0, 0, 0), n=22, paint=G)
    for x, y, r in ((-2.4, 0.6, 2.4), (2.6, -0.8, 2.0), (0.6, 3.0, 1.7), (-4.0, -2.8, 1.1)): k.cyl(r * 1.12, r, 0.2, (x, y, 0.06), n=14, paint=R); k.cyl(r * 0.92, r * 0.92, 0.05, (x, y, 0.24), n=14, paint=FEL); k.ball(r * 0.16, (x + r * 0.3, y, 0.3), paint=FELC, sub=1); k.ball(r * 0.1, (x - r * 0.4, y - r * 0.2, 0.3), paint=FELC, sub=1)
    for x, y, s in ((-5.0, 2.8, 1.2), (5.2, 2.0, 1.0)):
        k.ball(1.2 * s, (x, y, 0.8 * s), paint=R, sub=2, jitter=0.12); k.ball(0.7 * s, (x, y - 0.8 * s, 0.8 * s), scale=(1.1, 0.5, 0.8), paint=HOLE, sub=1)
        for t in range(5): spike(k, (x - 0.5 * s + t * 0.25 * s, y - 1.1 * s, 1.35 * s), (0, -0.2, -1), 0.5, 0.09, BONE)
    for i, (a, x, y) in enumerate(ring(8, 6.4, 0, 190)): k.tube([(x, y, 0), (x * 0.96, y * 0.96, 2.0 + i % 3), (x * 0.8, y * 0.8, 3.4 + (i % 3) * 1.4)], [1.0, 0.7, 0.05], R, n=6)
    k.export(OUT)


def felthrone():
    """A Legion throne: black steps climbing to a horned seat, green fire down its middle, claws of crystal to either side."""
    k = Kit('lm_fel_throne', seed=1408)
    for i in range(5): k.box((9.0 - i * 1.3, 7.0 - i * 1.1, 0.7), (0, 1.4 + i * 0.3, i * 0.7), paint=LEG, taper=0.95, bevel=0.06)
    for i in range(6): k.box((1.0, 0.5, 0.08), (0, -2.3 + i * 0.65, 0.35 + i * 0.58), paint=FEL)
    k.box((2.8, 1.0, 3.6), (0, 3.6, 3.4), paint=LEG, taper=0.8, bevel=0.1); k.box((1.6, 0.2, 2.4), (0, 3.0, 4.0), paint=REDR); k.box((2.2, 1.4, 1.0), (0, 2.7, 3.4), paint=LEGR, bevel=0.08)
    for s in (-1, 1): k.tube([(s * 1.2, 3.6, 6.6), (s * 2.3, 3.4, 8.0), (s * 1.8, 3.0, 9.6)], [0.45, 0.36, 0.03], LEG, n=6); gate(k, s * 6.2, -0.4, 1.0); k.cyl(0.8, 0.5, 5.0, (s * 4.6, 3.6, 0), n=5, paint=LEG); k.cyl(0.6, 0.0, 1.5, (s * 4.6, 3.6, 5.0), n=6, paint=FEL)
    k.export(OUT)


def dome(k, x, y, r, z=0, rz=0, p=None, door=True):
    """A draenei house: overlapping bronze shells curling to a point, cyan crystal in the seams."""
    p = p or DR; st = k.mark(); k.cyl(r * 1.15, r * 1.08, 0.3, (0, 0, 0), n=14, paint=DRD); k.ball(r, (0, 0, 0.3), scale=(1, 1, 0.95), paint=p, sub=2)
    for i, a in enumerate((0, 72, 144, 216, 288)): c, s = math.cos(math.radians(a + 54)), math.sin(math.radians(a + 54)); k.tube([(c * r * 1.05, s * r * 1.05, 0.2), (c * r * 1.02, s * r * 1.02, r * 0.55), (c * r * 0.55, s * r * 0.55, r * 1.12), (c * r * -0.05, s * r * -0.05, r * 1.55)], [r * 0.3, r * 0.26, r * 0.18, 0.03], DRD if p is DR else p, n=6, flat=(1, 0.5))
    for a in (20, 160): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); spike(k, (c * r * 0.75, s * r * 0.75, r * 0.7), (c * 0.6, s * 0.6, 1), r * 0.8, r * 0.16, CY)
    if door: k.ball(r * 0.4, (0, -r * 0.88, 0.45), scale=(1, 0.5, 1.4), paint=HOLE, sub=1); k.tube([(-r * 0.46, -r * 1.0, 0.2), (-r * 0.36, -r * 1.02, r * 0.75), (0, -r * 1.0, r * 1.02), (r * 0.36, -r * 1.02, r * 0.75), (r * 0.46, -r * 1.0, 0.2)], r * 0.09, EG, n=5)
    k.group(st, (x, y, z), (0, 0, rz))


def draeneitemple():
    k = Kit('lm_draenei_temple', seed=1409); k.cyl(7.0, 6.6, 0.8, (0, 0.6, 0), n=20, paint=DRD); k.cyl(6.4, 6.4, 0.12, (0, 0.6, 0.8), n=20, paint=DR)
    dome(k, -3.9, 1.6, 1.8, 0.9, 40); dome(k, 3.9, 1.6, 1.8, 0.9, -40); dome(k, 0, 3.6, 2.3, 0.9)
    k.tube([(0, 3.6, 3.6), (0.3, 3.6, 6.0), (0, 3.6, 9.0)], [0.9, 0.6, 0.04], DR, n=8); spike(k, (0, 3.2, 6.4), (0, -0.4, 1), 1.6, 0.3, CY)
    for i, (a, x, y) in enumerate(ring(13, 6.7, -64, 244)): k.box((2.4, 0.5, 1.2), (x, 0.6 + y, 0.8), rot=(0, 0, math.degrees(a) + 90), paint=DR, bevel=0.1); k.tube([(x * 1.02, 0.6 + y * 1.02, 0.6), (x * 1.08, 0.6 + y * 1.08, 1.8), (x * 0.95, 0.6 + y * 0.95, 2.5)], [0.4, 0.3, 0.05], DRD, n=5)
    for i in range(5): k.box((3.6, 0.6, 0.85 - i * 0.17), (0, -5.9 - i * 0.55, 0), paint=DR)
    for s in (-1, 1): k.cyl(0.4, 0.3, 1.2, (s * 2.3, -6.0, 0), n=8, paint=DRD); spike(k, (s * 2.3, -6.0, 1.1), (0, 0, 1), 1.4, 0.3, CY)
    k.export(OUT)


def draeneiruin():
    k = Kit('lm_draenei_ruin', seed=1410); k.cyl(6.6, 6.2, 0.4, (0, 0, 0), n=18, paint=DRD, jitter=0.08); k.cyl(5.8, 5.8, 0.08, (0, 0, 0.4), n=18, paint=DR)
    for i, (a, x, y) in enumerate(ring(11, 6.0, -40, 220)):
        if i in (3, 8): continue
        h = 1.0 + (i * 7 % 4) * 0.5; k.box((2.6, 0.6, h), (x, y, 0.3), rot=(4 * (i % 3 - 1), 6 * (i % 2), math.degrees(a) + 90), paint=DR, taper=0.8, bevel=0.1, jitter=0.12)
    for x, y, L, lx, ly in ((-4.6, 3.0, 4.6, 0.5, -0.2), (4.8, 2.4, 3.6, -0.5, -0.1), (-1.6, 4.4, 6.6, 0.2, -0.2)): k.tube([(x, y, 0), (x + lx * 0.2, y, L * 0.5), (x + lx * L * 0.3, y + ly, L)], [0.8, 0.6, 0.08], DR, n=6, flat=(1, 0.6))
    k.ball(1.9, (2.6, 0.8, 0.1), scale=(1, 1, 0.8), paint=DR, sub=2, jitter=0.12); k.ball(1.1, (2.0, -0.6, 0.6), scale=(1, 0.8, 0.9), paint=HOLE, sub=1)
    for x, y, rz in ((-3.0, -2.6, 30), (-0.6, -4.2, -20), (4.0, -3.4, 60)): k.box((2.2, 1.1, 0.8), (x, y, 0), rot=(0, 12, rz), paint=DR, taper=0.8, bevel=0.1); k.rock(0.5, (x + 1.4, y + 0.5, 0), paint=DRD)
    for x, y in ((-4.0, 0.4), (0.4, 2.6)): spike(k, (x, y, 0.3), (0.4, -0.3, 0.8), 1.3, 0.26, CY)
    k.export(OUT)


def draeneitomb():
    """The Bone Wastes' tombs: broad leaning slabs in a ring about a sunken stair, cold blue braziers."""
    k = Kit('lm_draenei_tomb', seed=1411); S = Paint('#5e5a64', top='#8e8a94', dark=0.42, blotch=0.35); BLF = Paint('#80c8ff', glow=('#3890ff', 1.3), refine=False)
    k.cyl(5.6, 5.0, 0.7, (0, 1.0, 0), n=16, paint=S); k.cyl(3.0, 3.0, 0.05, (0, 1.0, 0.7), n=14, paint=HOLE)
    for i, (a, x, y) in enumerate(ring(7, 4.4, -15, 235)): k.tube([(x, 1.0 + y, 0.3), (x * 0.95, 1.0 + y * 0.95, 2.4), (x * 0.62, 1.0 + y * 0.62, 4.8 + (i % 2) * 1.0)], [1.3, 1.0, 0.25], S, n=6, flat=(1, 0.5))
    for i in range(5): k.box((2.6, 0.55, 0.7 - i * 0.13), (0, -4.2 - i * 0.5, 0), paint=S)
    for s in (-1, 1): k.cyl(0.9, 0.5, 0.9, (s * 3.0, -4.2, 0), n=8, paint=LEG); k.cyl(0.5, 0, 1.5, (s * 3.0, -4.2, 0.7), n=6, paint=BLF)
    for i in range(7): k.tube([(-5 + i * 1.6, -6.0 + (i * 5 % 3) * 0.5, 0), (-4.9 + i * 1.6, -6.1 + (i * 5 % 3) * 0.5, 0.7)], [0.1, 0.02], BONE, n=4)
    k.export(OUT)


def spire(k, x, y, h, r):
    k.cyl(r * 1.5, r * 1.3, h * 0.14, (x, y, 0), n=12, paint=ER); k.cyl(r * 1.15, r * 0.72, h * 0.62, (x, y, h * 0.14), n=12, paint=EW, rings=3)
    k.tube([(x + math.cos(t) * (r * 1.2 - t * r * 0.04), y + math.sin(t) * (r * 1.2 - t * r * 0.04), h * 0.16 + t / 12.6 * h * 0.56) for t in [i * 0.42 for i in range(31)]], 0.12 * r, EG, n=4)
    k.cyl(r * 0.8, r * 1.35, h * 0.06, (x, y, h * 0.74), n=12, paint=EG); k.cyl(r * 1.0, r * 0.95, h * 0.1, (x, y, h * 0.8), n=12, paint=EW); k.cyl(r * 1.4, r * 0.1, h * 0.13, (x, y, h * 0.9), n=12, paint=ER); k.tube([(x, y, h * 1.02), (x, y, h * 1.12)], [r * 0.12, 0.01], EG, n=4)


def elftower():
    """A blood elves' outpost: a white spire wound with gold, gilt spheres hanging about its head, a red-domed pavilion, a rune pool."""
    k = Kit('lm_elf_spire', seed=1412); k.cyl(6.2, 6.0, 0.3, (0, 0.4, 0), n=20, paint=Paint('#a89a88', top='#d0c4b0', dark=0.6)); spire(k, 0.4, 2.6, 12.0, 1.35)
    for i, (dx, z, r) in enumerate(((-2.2, 10.8, 0.6), (2.6, 9.6, 0.75), (-2.8, 8.4, 0.45), (2.3, 12.2, 0.42))): k.ball(r, (0.4 + dx, 2.2, z), paint=EG, sub=2)
    for x, y, r in ((-4.0, 0.6, 1.9), (4.6, 0.2, 1.6)):
        k.cyl(r, r, 1.9, (x, y, 0.3), n=12, paint=EW); k.cyl(r * 1.2, r * 1.2, 0.24, (x, y, 2.1), n=12, paint=EG); k.ball(r * 1.12, (x, y, 2.3), scale=(1, 1, 0.55), paint=ER, sub=2); spike(k, (x, y, 2.3 + r * 0.55), (0, 0, 1), 0.7, 0.12, EG); doorway(k, x, y - r * 0.98, 0.9, 1.2)
    k.cyl(1.5, 1.5, 0.16, (0.2, -2.8, 0.3), n=16, paint=EG); k.cyl(1.3, 1.3, 0.05, (0.2, -2.8, 0.44), n=16, paint=PLASMA); doorway(k, 0.4, 0.75, 1.0, 1.5)
    for s in (-1, 1): k.box((0.7, 0.08, 1.9), (0.4 + s * 2.4, -4.6, 0.9), paint=ER); k.cyl(0.08, 0.08, 3.0, (0.4 + s * 2.4, -4.52, 0.2), n=5, paint=EG)
    k.export(OUT)


def maghar():
    """A Mag'har village: round red-clay huts banded with timber, tusks at the doors, a pagoda-roofed longhouse, a stake fence."""
    k = Kit('lm_maghar', seed=1413); TB = Paint('#5a3c28', top='#84603e', dark=0.45)
    def hut(x, y, r, rz):
        st = k.mark(); k.ball(r, (0, 0, r * 0.35), scale=(1.08, 1.08, 0.9), paint=CLAY, sub=2)
        for z, q in ((r * 0.15, 1.07), (r * 0.7, 1.04)): k.tube([(math.cos(t / 14 * math.tau) * r * q, math.sin(t / 14 * math.tau) * r * q, z) for t in range(15)], 0.12, TB, n=5, cap=False)
        k.cyl(r * 0.62, r * 0.2, r * 0.35, (0, 0, r * 1.16), n=8, paint=REDR); k.cyl(0.1, 0.1, 0.9, (0, 0, r * 1.4), n=4, paint=TB); k.box((r * 0.7, 0.3, r * 0.95), (0, -r * 1.0, 0), paint=HOLE)
        for s in (-1, 1): k.tube([(s * r * 0.5, -r * 1.05, 0), (s * r * 0.62, -r * 1.25, r * 0.7), (s * r * 0.2, -r * 1.3, r * 1.25)], [0.18, 0.15, 0.02], BONE, n=5)
        k.group(st, (x, y, 0), (0, 0, rz))
    hut(-4.4, 0.6, 2.0, 25); hut(4.6, 0.2, 1.8, -25); k.box((5.6, 3.6, 2.2), (0.2, 4.2, 0), paint=CLAY, bevel=0.1)
    for z, w, d in ((2.0, 7.4, 5.2), (3.4, 5.0, 3.4)): k.box((w, d, 0.9), (0.2, 4.2, z), paint=REDR, taper=0.62, bevel=0.05); k.box((w * 0.55, d * 0.5, 0.7), (0.2, 4.2, z + 0.85), paint=CLAY)
    k.box((1.5, 0.2, 1.7), (0.2, 2.36, 0), paint=HOLE)
    for i, (a, x, y) in enumerate(ring(24, 7.2, 186, 354)):
        if abs(x) > 1.6: k.cyl(0.2, 0.04, 1.6 + (i % 3) * 0.2, (x, y * 0.7, 0), n=5, paint=TB)
    k.cyl(0.8, 0.8, 0.2, (0, -2.0, 0), n=8, paint=TITAN_D); k.cyl(0.45, 0, 1.2, (0, -2.0, 0.15), n=6, paint=FIRE); k.export(OUT)


def redcrystal():
    k = Kit('lm_red_crystal', seed=1414); RC = Paint('#ff3020', top='#ff9080', dark=0.6, glow=('#e01808', 0.5), refine=False); R = Paint('#8a4030', top='#b86850', dark=0.42, blotch=0.35)
    k.cyl(5.2, 3.6, 0.8, (0, 0, 0), n=16, paint=R, jitter=0.2)
    for x, y, d, L, w in ((0, 0.6, (0.12, 0.05, 1), 7.0, 1.5), (2.2, -0.2, (0.5, -0.1, 1), 3.6, 0.8), (-2.0, 0.0, (-0.5, -0.1, 1), 3.0, 0.7), (-3.8, -2.6, (-0.2, -0.2, 1), 1.6, 0.5), (3.6, -3.0, (0.3, 0, 1), 1.8, 0.5), (0.4, -3.2, (0, -0.4, 1), 1.4, 0.4)): p = Vector(d).normalized(); k.tube([(x, y, 0.3), (x + p.x * L * 0.6, y + p.y * L * 0.6, 0.3 + p.z * L * 0.6), (x + p.x * L, y + p.y * L, 0.3 + p.z * L)], [w * 0.8, w * 0.9, 0.04], RC, n=6)
    for a, x, y in ring(10, 5.6): k.rock(0.7, (x, y, 0), paint=R, rough=0.25)
    k.export(OUT)


def floatkeep():
    """Shatter Point: a keep burst apart, its broken stump on a crag and its crown hanging in the air above."""
    k = Kit('lm_float_keep', seed=1415); S = Paint('#6a6672', top='#9a96a2', dark=0.42, blotch=0.3); R = Paint('#8a4030', top='#b86850', dark=0.42, blotch=0.35)
    k.cyl(5.0, 4.2, 1.2, (0, 0.6, 0), n=12, paint=R, jitter=0.25); k.cyl(2.5, 2.2, 3.4, (0, 1.2, 1.1), n=10, paint=S, jitter=0.14); k.box((1.3, 0.3, 1.9), (0, -1.1, 1.2), paint=HOLE)
    for i, (a, x, y) in enumerate(ring(9, 2.1)): k.box((0.9, 0.7, 0.5 + (i * 5 % 4) * 0.45), (x, 1.2 + y, 4.4), rot=(0, 0, math.degrees(a)), paint=S, jitter=0.1)
    k.cyl(1.4, 2.4, 1.5, (0.4, 1.2, 8.4), n=10, paint=S, jitter=0.14); k.cyl(2.7, 2.7, 0.7, (0.4, 1.2, 9.9), n=10, paint=S)
    for a, x, y in ring(9, 2.4): k.box((0.8, 0.7, 0.9), (0.4 + x, 1.2 + y, 10.5), rot=(0, 0, math.degrees(a)), paint=S)
    for i in range(9): k.rock(0.4 + (i % 3) * 0.2, (math.cos(i * 2.1) * (1.2 + i % 3), 1.2 + math.sin(i * 2.1) * 2, 5.6 + (i * 0.37) % 2.8), paint=S if i % 2 else R, rough=0.25)
    for i in range(5): k.box((2.4, 0.6, 1.2 - i * 0.24), (0, -2.8 - i * 0.55, 0), paint=S)
    k.export(OUT)


def spikepost():
    """A Horde outpost of Outland: bundled bone and iron spikes flung out like tusks, a red pavilion, catapult, fires."""
    k = Kit('lm_spike_post', seed=1416)
    for i, (a, x, y) in enumerate(ring(15, 6.4, 20, 340)):
        if abs(math.degrees(a) - 270) < 28: continue
        for d in (-0.25, 0.1, 0.4): k.tube([(x + d, y + d, 0), (x * 1.08 + d, y * 1.08 + d, 1.1), (x * 1.26 + d * 2, y * 1.26 + d * 2, 1.9 + d)], [0.22, 0.17, 0.02], SPIKE if d > 0 else BONE, n=5)
    k.cyl(3.0, 0.3, 1.8, (0, 2.0, 2.6), n=8, paint=REDR); k.cyl(3.1, 3.1, 0.16, (0, 2.0, 2.5), n=8, paint=LEG)
    for a, x, y in ring(8, 2.7, 22, 382): k.tube([(x, 2.0 + y, 0), (x, 2.0 + y, 2.7)], 0.14, WOOD_D, n=5)
    k.tube([(0, 2, 4.2), (0, 2, 5.6)], [0.14, 0.02], SPIKE, n=5)
    k.box((1.6, 2.4, 0.5), (4.0, -1.4, 0.5), rot=(0, 0, 20), paint=WOOD); [k.cyl(0.6, 0.6, 0.2, (4.0 + s * 0.95, -1.4 + t, 0.6), rot=(0, 90, 20), n=10, paint=WOOD_D) for s in (-1, 1) for t in (-0.8, 0.8)]; k.tube([(4.0, -0.8, 0.9), (3.8, -2.2, 3.0)], 0.13, WOOD_D, n=5); k.ball(0.35, (3.8, -2.3, 3.1), paint=IRON, sub=1)
    k.cyl(0.9, 0.7, 0.5, (-2.4, -2.4, 0), n=8, paint=LEG); k.cyl(0.6, 0, 1.6, (-2.4, -2.4, 0.4), n=6, paint=FIRE)
    for s in (-1, 1): k.cyl(0.24, 0.2, 2.6, (s * 2.0, -5.6, 0), n=6, paint=WOOD_D); k.box((0.9, 0.08, 1.4), (s * 2.0, -5.85, 1.1), paint=REDR); k.ball(0.3, (s * 2.0, -5.6, 2.8), paint=FIRE, sub=1)
    k.export(OUT)


def sporeggar():
    k = Kit('lm_sporeggar', seed=1417); CB = Paint('#4060c0', top='#90b0ff', dark=0.42, blotch=0.5, var='#5a50b0'); LIT = Paint('#60ffe0', glow=('#20e0b0', 1.2), refine=False)
    for x, y, h, r in ((-4.0, 1.4, 1.9, 2.1), (3.9, 1.0, 1.7, 1.9), (0.2, 3.8, 2.3, 2.5)):
        k.cyl(r * 0.62, r * 0.55, h, (x, y, 0), n=9, paint=STEM, rings=2); k.ball(r, (x, y, h), scale=(1, 1, 0.6), paint=CAPR if x > 1 else CB, sub=2); k.box((r * 0.42, 0.24, h * 0.7), (x, y - r * 0.6, 0), paint=HOLE)
        for s in (-1, 1): k.ball(0.17, (x + s * r * 0.36, y - r * 0.55, h * 0.66), paint=LIT, sub=1)
        for t in range(5): a = t * 1.25 + x; k.ball(r * 0.13, (x + math.cos(a) * r * 0.6, y + math.sin(a) * r * 0.6, h + r * 0.46), scale=(1, 1, 0.4), paint=LIT, sub=1)
    shroom(k, -6.4, 4.6, 7.0, 2.6, CB, LIT); shroom(k, 6.0, 4.4, 5.6, 2.2, CB, LIT)
    for i in range(14): a = i * 0.9; k.cyl(0.07, 0.06, 0.4 + (i % 3) * 0.2, (math.cos(a) * (3 + i % 4), math.sin(a) * 3 - 1.6, 0), n=5, paint=STEM); k.ball(0.26, (math.cos(a) * (3 + i % 4), math.sin(a) * 3 - 1.6, 0.42 + (i % 3) * 0.2), scale=(1, 1, 0.6), paint=CAPR if i % 2 else MAG, sub=1)
    k.export(OUT)


def greatshrooms():
    k = Kit('lm_great_shrooms', seed=1418)
    for x, y, h, r, l in ((0, 1.6, 9.0, 4.2, 0.5), (-4.6, 0.2, 5.4, 2.6, -0.5), (4.6, 0.6, 6.4, 2.9, 0.4), (-2.6, 4.6, 7.0, 2.6, -0.3), (2.0, -2.4, 2.2, 1.2, 0.1), (-1.6, -2.8, 1.4, 0.8, 0)): shroom(k, x, y, h, r, lean=l)
    for i in range(10): a = i * 0.63; k.ball(0.3, (math.cos(a) * 4.6, math.sin(a) * 3.6 - 0.6, 0.12), scale=(1, 1, 0.5), paint=CAPO, sub=1)
    k.export(OUT)


def deadshrooms():
    k = Kit('lm_dead_shrooms', seed=1419); C = Paint('#8a7a5a', top='#b8a884', dark=0.42, blotch=0.45, var='#6e5a44'); G = Paint('#6a4a34', top='#8e6a4a', dark=0.5); T = Paint('#8e8470', top='#b8ae98', dark=0.42, blotch=0.35)
    for x, y, h, r, l in ((0.4, 1.8, 7.6, 3.8, 0.8), (-4.4, 0.6, 4.8, 2.4, -0.8), (4.8, 1.2, 3.2, 1.9, 0.9), (-1.6, -2.4, 1.6, 0.9, 0.2)): shroom(k, x, y, h, r, C, G, T, l)
    k.tube([(2.0, -2.6, 0.5), (6.2, -3.2, 0.5)], [0.5, 0.36], T, n=8); k.ball(1.7, (1.6, -2.5, 0.6), scale=(0.42, 1, 0.8), paint=C, sub=2); k.export(OUT)


def spawnglen():
    k = Kit('lm_spawning_glen', seed=1420); O = Paint('#f08020', top='#ffd070', dark=0.5, blotch=0.55, var='#a83818', glow=('#d06010', 0.5)); D = Paint('#5a2a3a', top='#844a58', dark=0.6, blotch=0.4)
    k.cyl(6.8, 6.6, 0.1, (0, 0, 0), n=20, paint=D)
    for i, (x, y, h, r) in enumerate(((0, 1.6, 4.4, 2.0), (-4.0, 0.4, 2.2, 1.6), (4.2, 0.8, 3.0, 1.7), (-2.0, 4.6, 5.4, 1.5), (3.0, 4.4, 4.0, 1.3), (1.8, -2.2, 0.9, 1.0), (-2.6, -2.8, 0.6, 0.8), (5.4, -2.6, 1.0, 0.8))):
        k.tube([(x, y, 0), (x + 0.2, y, h * 0.6), (x, y, h)], [0.34, 0.2, 0.3], D, n=6); k.ball(r, (x, y, h + r * 0.7), scale=(1, 1, 1.05), paint=O, sub=2, jitter=0.05)
        for t in range(5): a = t * 1.26 + i; k.ball(r * 0.2, (x + math.cos(a) * r * 0.86, y + math.sin(a) * r * 0.86, h + r * 0.75 + math.sin(a * 2) * r * 0.4), paint=D, sub=1)
    k.export(OUT)


def coilfang():
    """Coilfang Reservoir's works: naga pumps of green brass, a caged blue lens, great pipes bowing down to the water."""
    k = Kit('lm_coilfang', seed=1421); N = Paint('#3a5a54', top='#6a9488', dark=0.42, blotch=0.35); ND = Paint('#28403e', top='#466460', dark=0.42); LN = Paint('#50c8ff', top='#d0f8ff', glow=('#1890f0', 1.0), refine=False)
    k.cyl(4.4, 4.0, 0.9, (0, 1.0, 0), n=12, paint=ND); k.cyl(2.4, 1.7, 3.0, (0, 1.0, 0.9), n=10, paint=N, rings=2); k.cyl(2.0, 2.9, 0.7, (0, 1.0, 3.9), n=10, paint=ND); k.ball(2.2, (0, 1.0, 6.2), paint=N, sub=2); k.ball(1.3, (0, -0.55, 6.2), scale=(1, 0.6, 1), paint=LN, sub=2); k.tube([(math.cos(t / 14 * math.tau) * 1.4, -0.85, 6.2 + math.sin(t / 14 * math.tau) * 1.4) for t in range(15)], 0.2, ND, n=5, cap=False)
    for s in (-1, 1): k.tube([(s * 1.6, 1.0, 7.4), (s * 2.6, 1.0, 9.0), (s * 1.6, 1.0, 10.4)], [0.5, 0.36, 0.03], ND, n=5)
    k.cyl(1.0, 0.3, 1.8, (0, 1.0, 8.2), n=8, paint=ND); k.ball(0.4, (0, 1.0, 10.2), paint=LN, sub=1)
    for i, a in enumerate((200, 250, 290, 340, 60, 120)):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); k.tube([(c * 1.8, 1 + s * 1.8, 2.4), (c * 4.0, 1 + s * 4.0, 4.0), (c * 5.8, 1 + s * 5.8, 2.8), (c * 6.4, 1 + s * 6.4, 0)], [0.5, 0.5, 0.5, 0.62], N, n=8)
        for t in ((4.0, 4.0), (5.8, 2.8)): k.ball(0.68, (c * t[0], 1 + s * t[0], t[1]), paint=ND, sub=1)
    k.export(OUT)


def coilpump():
    k = Kit('lm_coil_pump', seed=1422); N = Paint('#3a4a50', top='#647a80', dark=0.42, blotch=0.35); ND = Paint('#262e36', top='#444e58', dark=0.42); LN = Paint('#50f0e0', glow=('#10c8b8', 1.1), refine=False)
    k.cyl(2.2, 1.3, 1.6, (0, 1.4, 0), n=9, paint=ND); k.cyl(1.2, 1.9, 4.0, (0, 1.4, 1.6), n=9, paint=N, rings=2); k.cyl(2.1, 1.4, 1.2, (0, 1.4, 5.6), n=9, paint=ND); k.ball(0.95, (0, -0.1, 4.0), scale=(0.7, 0.4, 1.2), paint=LN, sub=2)
    for s in (-1, 1): k.tube([(s * 1.5, 1.4, 6.0), (s * 2.6, 1.2, 7.4), (s * 2.2, 1.0, 8.8)], [0.4, 0.3, 0.03], ND, n=5); k.tube([(s * 1.2, 1.0, 1.4), (s * 3.2, 0.0, 2.2), (s * 4.4, -1.6, 1.4), (s * 4.8, -2.6, 0)], [0.55, 0.52, 0.52, 0.62], N, n=8)
    k.tube([(0, 0.6, 1.2), (0, -1.6, 1.8), (0, -3.4, 0)], [0.55, 0.52, 0.62], N, n=8); k.export(OUT)


def nagatemple():
    """A naga enclave: open shrines on carved legs under coiled, tiered roofs, lamps hung in them."""
    k = Kit('lm_naga_temple', seed=1423); S = Paint('#a08a78', top='#d0baa4', dark=0.42, blotch=0.35, var='#8a7a80'); SD = Paint('#6c5c5c', top='#94807c', dark=0.45); L_ = Paint('#80ffe8', glow=('#20d0c0', 1.2), refine=False)
    def shrine(x, y, s, tall=False):
        st = k.mark(); z0 = 2.2 if tall else 0.3; k.cyl(2.2, 1.9, z0, (0, 0, 0), n=8, paint=SD)
        for a, cx, cy in ring(4, 1.35, 45, 405): k.tube([(cx * 1.1, cy * 1.1, z0), (cx * 0.9, cy * 0.9, z0 + 1.0), (cx * 1.15, cy * 1.15, z0 + 2.0)], [0.34, 0.26, 0.36], S, n=6)
        z = z0 + 2.0; k.cyl(2.3, 1.7, 0.4, (0, 0, z), n=8, paint=SD); z += 0.4
        for i, r in enumerate((1.9, 1.45, 1.0, 0.6)): k.ball(r, (0, 0, z + 0.25), scale=(1, 1, 0.42), paint=S, sub=2); z += 0.55
        k.tube([(0, 0, z - 0.1), (0.2, 0, z + 0.5), (0, 0, z + 0.9)], [0.3, 0.2, 0.02], S, n=5); k.ball(0.4, (0, 0, z0 + 1.0), paint=L_, sub=1); k.group(st, (x, y, 0), (0, 0, 0), s)
    shrine(0, 2.8, 1.2, True); shrine(-4.4, -0.2, 0.95); shrine(4.4, 0.2, 0.95)
    for i in range(6): k.box((2.6, 0.5, 2.6 * (6 - i) / 6), (0, 0.1 - i * 0.45, 0), paint=SD)
    for s in (-1, 1): k.cyl(0.13, 0.13, 3.0, (s * 2.4, -3.2, 0), n=5, paint=SD); k.box((0.9, 0.08, 1.4), (s * 2.4, -3.3, 1.4), paint=PUR, taper=1.0)
    k.export(OUT)


def brokenhuts():
    """The lost ones' village: tall shaggy cones of red bark and hide, tips drooping, legs of twisted root, bridges of planks."""
    k = Kit('lm_broken_huts', seed=1424); H = Paint('#8a4632', top='#c0745a', dark=0.4, blotch=0.5, var='#6e3428', freq=1.6); H2 = Paint('#5e3024', top='#8a5040', dark=0.42, blotch=0.4)
    for j, (x, y, r, h, rz) in enumerate(((-3.9, 0.8, 1.9, 5.0, 25), (3.9, 0.4, 2.0, 4.6, -25), (0.2, 4.2, 2.3, 6.4, 0))):
        st = k.mark(); k.tube([(0, 0, 0.3), (0, 0, h * 0.35), (0.1, 0, h * 0.65), (0.5, -0.3, h * 0.9), (1.2, -0.5, h * 0.94)], [r, r * 0.82, r * 0.42, r * 0.18, 0.04], H, n=9)
        for z, q in ((0.3, 1.1), (h * 0.3, 0.92), (h * 0.52, 0.66)):
            for i, (a, cx, cy) in enumerate(ring(10, r * q)): k.tube([(cx * 0.9, cy * 0.9, z + 0.5), (cx * 1.12, cy * 1.12, z - 0.35 - (i % 3) * 0.12)], [0.3, 0.03], H2 if i % 2 else H, n=4, flat=(1, 0.4))
        k.ball(r * 0.46, (0, -r * 0.86, 0.5), scale=(0.9, 0.5, 1.5), paint=HOLE, sub=1)
        for a, cx, cy in ring(6, r * 1.1): k.tube([(cx * 0.8, cy * 0.8, 0.7), (cx * 1.3, cy * 1.3, 0)], [0.22, 0.06], H2, n=5)
        k.group(st, (x, y, 0), (0, 0, rz))
    for i in range(8): k.box((1.5, 0.42, 0.12), ((i % 2) * 0.1, 1.0 - i * 0.55, 0.12), paint=WOOD, jitter=0.03)
    k.cyl(0.6, 0.6, 0.16, (1.8, -2.8, 0), n=8, paint=TITAN_D); k.cyl(0.35, 0, 1.0, (1.8, -2.8, 0.1), n=6, paint=FIRE)
    for s in (-1, 1): k.tube([(s * 2.6 - 0.6, -2.4, 0), (s * 2.6 - 0.5, -2.4, 2.2)], 0.09, WOOD_D, n=5)
    k.export(OUT)


def shroomcave():
    k = Kit('lm_shroom_cave', seed=1425); R = Paint('#3e4668', top='#646e98', dark=0.42, blotch=0.4, var='#4a4068', freq=0.6); L_ = Paint('#60ff80', glow=('#20c850', 1.0), refine=False)
    for x, y, r, h in ((-4.2, 2.0, 3.0, 5.4), (4.2, 2.0, 3.0, 5.0), (0, 4.0, 3.6, 7.0), (-6.4, 0.4, 1.8, 2.8), (6.4, 0.2, 1.8, 2.6)): k.cyl(r, r * 0.45, h, (x, y, 0), n=8, paint=R, rings=4, jitter=0.4)
    k.ball(2.4, (0, 1.4, 4.2), scale=(1.5, 1, 0.6), paint=R, sub=2, jitter=0.3); k.ball(1.9, (0, 0.6, 1.4), scale=(1, 0.5, 1.15), paint=HOLE, sub=2); k.ball(0.8, (0, 0.0, 0.8), scale=(1, 0.3, 1), paint=L_, sub=1)
    shroom(k, -4.6, -1.8, 4.4, 2.2); shroom(k, 4.4, -2.2, 1.6, 1.0); shroom(k, 2.6, -1.4, 0.9, 0.6); k.export(OUT)


def shattrath():
    """Shattrath's Terrace of Light: a great tiered drum of golden stone, ribs climbing to a dome, a shaft of white light out of
    its crown, ringed by ramparts, with crystals at its foot."""
    k = Kit('lm_shattrath', seed=1426); BM = Paint('#ffffff', glow=('#e8f4ff', 1.6), refine=False); z = 0
    for r, h in ((9.4, 1.4), (7.4, 1.7), (5.2, 2.0)):
        k.cyl(r, r * 0.95, h, (0, 0.8, z), n=20, paint=DRD if r > 8 else DR); z += h; k.cyl(r * 1.0, r * 1.0, 0.24, (0, 0.8, z), n=20, paint=EG)
        for i, (a, x, y) in enumerate(ring(12, r * 0.98)): k.tube([(x, 0.8 + y, z - h), (x * 1.04, 0.8 + y * 1.04, z - 0.2), (x * 0.92, 0.8 + y * 0.92, z + 0.9)], [0.5, 0.4, 0.05], DR if r > 8 else DRD, n=5)
        if r < 9: [k.box((0.7, 0.3, h * 0.6), (math.cos(b) * r * 0.985, 0.8 + math.sin(b) * r * 0.985, z - h * 0.85), rot=(0, 0, math.degrees(b) + 90), paint=HOLE) for b in [math.radians(-90 + 30 * q + 15) for q in range(12)]]
    k.ball(3.6, (0, 0.8, z), scale=(1, 1, 0.8), paint=DR, sub=2)
    for a, x, y in ring(7, 3.7): k.tube([(x, 0.8 + y, z), (x * 0.95, 0.8 + y * 0.95, z + 2.0), (x * 0.35, 0.8 + y * 0.35, z + 3.8), (x * 0.3, 0.8 + y * 0.3, z + 5.0)], [0.45, 0.4, 0.3, 0.03], DRD, n=5, flat=(1, 0.6))
    k.cyl(0.55, 0.4, 7.0, (0, 0.8, z + 2.6), n=8, paint=BM)
    for i in range(7): k.box((3.6, 0.62, 3.2 * (7 - i) / 7), (0, -6.4 - i * 0.55, 0), paint=DR)
    for x, y in ((-4.6, -8.2), (4.6, -8.0), (-9.6, -3.0), (9.6, -3.0)): [spike(k, (x, y, 0), d, L, 0.36, CY) for d, L in (((0, 0, 1), 2.2), ((0.6, 0, 1), 1.5), ((-0.6, 0.1, 1), 1.4))]
    k.export(OUT)


def auchindoun():
    """Auchindoun: the shell of a vast domed tomb, its ribs broken and leaning about a black hollow, the city's stones blown round it."""
    k = Kit('lm_auchindoun', seed=1427); S = Paint('#6a6664', top='#9e9a94', dark=0.4, blotch=0.4, var='#5a5660', freq=0.6); SD = Paint('#464248', top='#6a666a', dark=0.42); GL = Paint('#60d0b0', glow=('#30a888', 0.8), refine=False)
    k.cyl(8.0, 7.0, 0.9, (0, 0.6, 0), n=20, paint=SD, jitter=0.2); k.cyl(5.4, 5.4, 0.06, (0, 0.6, 0.9), n=18, paint=HOLE)
    for i, (a, x, y) in enumerate(ring(13, 6.4, -62, 242)):
        h = (5.0, 7.4, 3.4, 8.2, 6.0)[i % 5]; t = min(1, h / 8); k.tube([(x, 0.6 + y, 0.4), (x * 1.04, 0.6 + y * 1.04, h * 0.45), (x * (1 - 0.35 * t), 0.6 + y * (1 - 0.35 * t), h)], [1.0, 0.75, 0.3], S, n=6, flat=(1, 0.6))
        if i % 3: k.box((2.6, 0.7, 2.4 + (i % 2) * 1.2), (x * 0.99, 0.6 + y * 0.99, 0.6), rot=(0, 0, math.degrees(a) + 90), paint=S, taper=0.94, jitter=0.12)
        if i % 4 == 1: k.box((0.9, 0.3, 1.4), (x * 0.9, 0.6 + y * 0.9, 1.4), rot=(0, 0, math.degrees(a) + 90), paint=GL)
    for s in (-1, 1): k.box((1.4, 1.6, 4.4), (s * 2.5, -5.6, 0), paint=S, taper=0.8, bevel=0.08); k.tube([(s * 2.5, -5.6, 4.2), (s * 2.0, -5.8, 5.8), (s * 0.7, -5.9, 6.6)], [0.7, 0.5, 0.08], S, n=6)
    for i in range(14): a = i * 2.4; k.rock(0.6 + (i % 4) * 0.22, (math.cos(a) * (8.6 + i % 3), 0.6 + math.sin(a) * 8.4, 0), paint=S if i % 2 else SD, rough=0.25)
    k.export(OUT)


def arakkoavillage():
    """An arakkoa veil: round houses under curled magenta roofs lashed high about tall trunks, rope bridges, banners, purple lamps."""
    k = Kit('lm_arakkoa', seed=1428); BK = Paint('#4e443c', top='#7a6c5e', dark=0.42, blotch=0.35); W = Paint('#7a5a44', top='#a8846a', dark=0.45); LP = Paint('#c060ff', glow=('#9030f0', 1.2), refine=False)
    def house(x, y, z, r):
        k.cyl(r * 0.5, r * 1.15, 0.5, (x, y, z - 0.5), n=9, paint=W); k.cyl(r * 0.92, r * 0.92, 1.3, (x, y, z), n=9, paint=W); k.box((r * 0.6, 0.2, 1.0), (x, y - r * 0.9, z), paint=HOLE)
        k.cyl(r * 1.5, r * 0.55, 0.85, (x, y, z + 1.2), n=9, paint=MAG); k.cyl(r * 0.9, r * 0.05, 0.95, (x, y, z + 1.95), n=9, paint=MAG)
        for a, cx, cy in ring(9, r * 1.45): k.tube([(x + cx, y + cy, z + 1.22), (x + cx * 1.18, y + cy * 1.18, z + 1.6)], [0.13, 0.02], EG, n=4)
        k.ball(0.17, (x + r * 0.9, y - r * 0.9, z + 0.9), paint=LP, sub=1)
    T = ((-3.8, 1.0, 9.6, 5.0), (3.8, 1.6, 10.6, 6.2), (0.2, 4.8, 11.6, 7.4))
    for x, y, h, z in T:
        k.tube([(x, y, 0), (x + 0.15, y, h * 0.5), (x, y, h)], [1.0, 0.6, 0.2], BK, n=8); house(x, y, z, 1.7)
        for a, cx, cy in ring(5, 1.0): k.tube([(x + cx * 0.5, y + cy * 0.5, 0.9), (x + cx * 1.8, y + cy * 1.8, 0)], [0.4, 0.05], BK, n=5); k.ball(1.0, (x + cx * 1.5, y + cy * 1.5, h - 0.3), scale=(1.3, 1.3, 0.4), paint=Paint('#2e4a3c', top='#4a7058', dark=0.5, blotch=0.4), sub=1, jitter=0.2)
    k.tube([(-2.2, 1.2, 5.0), (0, 1.2, 4.7), (2.2, 1.6, 6.1)], 0.16, W, n=5, flat=(1, 0.5)); house(-1.0, -2.4, 0.4, 1.2); house(4.6, -2.2, 0.4, 1.1)
    for x in (-3.4, 1.6): k.box((0.7, 0.08, 2.6), (x, -1.0 if x < 0 else -0.4, 2.0), paint=MAG); k.cyl(0.08, 0.08, 4.8, (x, -0.9 if x < 0 else -0.3, 0), n=5, paint=W)
    k.export(OUT)


def greatoaks():
    """Outland's woods: huge flat-crowned trees, trunks flaring to the ground, dark layered boughs."""
    k = Kit('lm_great_oaks', seed=1429); BK = Paint('#5a5446', top='#8a826e', dark=0.42, blotch=0.35); LF = Paint('#3a4e3a', top='#647a58', dark=0.45, blotch=0.45, var='#4a4a34')
    for x, y, h, r in ((-3.4, 0.8, 9.0, 1.3), (3.8, 1.8, 10.4, 1.5), (0.2, 5.2, 8.4, 1.1)):
        k.tube([(x, y, 0), (x, y, h * 0.22), (x + 0.2, y, h * 0.6), (x, y, h)], [r * 1.7, r, r * 0.7, r * 0.3], BK, n=9)
        for a, cx, cy in ring(6, 1): k.tube([(x + cx * r, y + cy * r, 0.9), (x + cx * r * 2.6, y + cy * r * 2.6, 0)], [r * 0.45, 0.05], BK, n=5)
        for j, (z, q) in enumerate(((h * 0.72, 2.3), (h * 0.88, 2.0), (h, 1.6))):
            for a, cx, cy in ring(5, q, j * 30, j * 30 + 360): k.ball(1.5, (x + cx, y + cy, z), scale=(1.35, 1.35, 0.34), paint=LF, sub=1, jitter=0.3)
    k.export(OUT)


def terokkrest():
    k = Kit('lm_terokk_rest', seed=1430); W = Paint('#6a5444', top='#947a66', dark=0.45); k.cyl(4.6, 4.2, 0.3, (0, 0, 0), n=18, paint=Paint('#4a4a4a', top='#6c6c68', dark=0.7)); 
    for r in (3.9, 2.9, 1.5): k.tube([(math.cos(t / 24 * math.tau) * r, math.sin(t / 24 * math.tau) * r, 0.36) for t in range(25)], 0.1, FEL, n=4, cap=False)
    for i in range(6): a = i * math.tau / 6; b = a + math.tau / 3; k.tube([(math.cos(a) * 2.9, math.sin(a) * 2.9, 0.36), (math.cos(b) * 2.9, math.sin(b) * 2.9, 0.36)], 0.07, FEL, n=4)
    k.cyl(0.6, 0.45, 1.0, (0, 0.2, 0.3), n=8, paint=W); k.cyl(0.18, 0.14, 7.0, (0, 0.2, 1.0), n=6, paint=W); k.box((1.7, 0.1, 3.8), (0, 0.0, 3.6), paint=MAG, taper=1.0); k.box((2.2, 0.2, 0.24), (0, 0.1, 7.4), paint=EG); k.ball(0.45, (0, 0.2, 8.2), paint=BONE, sub=1); k.cyl(0.18, 0.02, 0.7, (0, -0.2, 8.2), rot=(90, 0, 0), n=5, paint=BONE)
    for a, x, y in ring(5, 6.0, -30, 210): k.tube([(x, y, 0), (x * 0.98, y * 0.98, 3.6)], 0.14, W, n=5); k.box((0.7, 0.08, 2.0), (x * 0.98, y * 0.98 - 0.12, 1.5), paint=MAG)
    k.export(OUT)


def halaa():
    """Halaa: draenei houses on a tall green-topped butte with rope bridges flung out from it."""
    k = Kit('lm_halaa', seed=1431); R = Paint('#a88040', top='#d8b468', dark=0.42, blotch=0.35, freq=0.6)
    k.cyl(5.8, 6.4, 3.2, (0, 0.6, 0), n=14, paint=R, rings=3, jitter=0.3); k.cyl(6.4, 6.2, 0.4, (0, 0.6, 3.1), n=14, paint=MOSS, jitter=0.15); dome(k, -3.0, 0.8, 1.6, 3.4, 30); dome(k, 3.0, 1.2, 1.6, 3.4, -30); dome(k, 0, 3.8, 2.0, 3.4)
    for s in (-1, 1):
        for i in range(9): t = i / 8; k.box((0.55, 1.5, 0.12), (s * (5.8 + t * 4.4), -0.4, 3.5 - math.sin(t * math.pi) * 0.7 - t * 3.0), rot=(0, s * 34 * (0.4 + t * 0.6), 0), paint=WOOD, jitter=0.02)
        for e in (-0.8, 0.8): k.tube([(s * 5.8, -0.4 + e, 4.4), (s * 8.0, -0.4 + e, 2.6), (s * 10.4, -0.4 + e, 1.2)], 0.07, WOOD_D, n=4)
    for i in range(8): k.box((2.2, 0.62, 3.3 * (8 - i) / 8), (0, -5.5 - i * 0.52, 0), paint=R)
    k.export(OUT)


def oshugun():
    """Oshu'gun: the fallen ship grown over into a mountain of faceted white crystal, a lesser shard at its side."""
    k = Kit('lm_oshugun', seed=1432); W = Paint('#b8a48c', top='#ecdcc8', dark=0.45, blotch=0.35, var='#a09490', freq=0.5)
    for x, y, r, h, t, rz in ((0, 1.6, 5.0, 9.4, 0.3, 10), (-3.4, 1.0, 3.2, 6.2, 0.2, 40), (3.4, 1.2, 3.4, 6.8, 0.25, 70), (1.2, -1.4, 2.9, 4.8, 0.2, 25), (-1.6, -1.6, 2.4, 3.6, 0.15, 55), (0.6, 4.2, 3.6, 7.2, 0.25, 0)): k.cyl(r, r * t, h, (x, y, 0), rot=(0, 0, rz), n=6, paint=W, rings=2, jitter=0.3)
    k.cyl(1.6, 0.1, 2.6, (-5.0, -4.0, 0), n=5, paint=W, jitter=0.15); k.cyl(2.6, 2.4, 0.08, (-5.0, -4.0, 0), n=14, paint=Paint('#a88850', top='#c8a870', dark=0.8)); k.export(OUT)


def elementthrone():
    k = Kit('lm_element_throne', seed=1433); R = Paint('#a88040', top='#d8b468', dark=0.42, blotch=0.35, freq=0.6); ST = Paint('#6c6e72', top='#9ca09c', dark=0.42, blotch=0.35); WT = Paint('#90c8f0', top='#e8f8ff', dark=0.8)
    for i, x in enumerate((-7.0, -3.8, -0.4, 3.0, 6.6)): k.cyl(2.4, 1.6, 7.0 + (i * 5 % 3), (x, 5.6, 0), n=8, paint=R, rings=4, jitter=0.35); k.ball(1.5, (x, 5.4, 7.2 + (i * 5 % 3)), scale=(1.2, 1, 0.35), paint=MOSS, sub=1)
    for x in (-2.2, 1.6): k.box((1.0, 0.3, 7.0), (x, 3.5, 0), paint=WT, taper=0.9); k.ball(0.9, (x, 3.2, 0.1), scale=(1.4, 1, 0.4), paint=WT, sub=1)
    for i, (a, x, y) in enumerate(ring(7, 4.6, -50, 230)): k.box((1.2, 0.8, 3.0 + (i % 3) * 0.7), (x, y - 0.6, 0), rot=(3, 4 * (i % 3 - 1), math.degrees(a) + 90), paint=ST, taper=0.75, bevel=0.1, jitter=0.12)
    for x, y, p in ((-1.8, -1.6, FIRE), (1.8, -1.6, COLD), (0, 0.8, FELC)): k.cyl(0.7, 0.5, 0.5, (x, y, 0), n=7, paint=ST); k.cyl(0.36, 0, 1.2, (x, y, 0.4), n=6, paint=p)
    k.export(OUT)


def ogrehall():
    """An ogre hold: round stone lairs under striped hide roofs ringed in tusks, banners hung between tall posts, bonfires."""
    k = Kit('lm_ogre_hall', seed=1434); S = Paint('#8e8478', top='#beb4a4', dark=0.42, blotch=0.4); OR = Paint('#c8542a', top='#f08a50', dark=0.45, blotch=0.5, var='#6a4438')
    for x, y, r, rz in ((-3.8, 1.2, 2.5, 22), (4.0, 0.8, 2.2, -22), (0.4, 5.2, 2.7, 0)):
        st = k.mark(); k.cyl(r, r * 0.95, r * 0.75, (0, 0, 0), n=10, paint=S, jitter=0.16); k.cyl(r * 1.35, r * 0.7, r * 0.5, (0, 0, r * 0.7), n=10, paint=OR); k.cyl(r * 0.8, r * 0.25, r * 0.5, (0, 0, r * 1.15), n=10, paint=S, jitter=0.1); k.box((r * 0.8, 0.3, r * 0.65), (0, -r * 0.95, 0), paint=HOLE)
        for a, cx, cy in ring(10, r * 1.28): k.tube([(cx, cy, r * 0.75), (cx * 1.14, cy * 1.14, r * 1.05), (cx * 1.05, cy * 1.05, r * 1.6)], [0.17, 0.14, 0.02], BONE, n=5)
        for a, cx, cy in ring(5, r * 0.45): spike(k, (cx, cy, r * 1.55), (cx * 0.3, cy * 0.3, 1), r * 0.6, 0.14, BONE)
        k.group(st, (x, y, 0), (0, 0, rz))
    for x, y in ((-1.6, -2.6), (1.9, -2.8)): k.cyl(0.36, 0.28, 4.0, (x, y, 0), n=7, paint=S, jitter=0.08); k.box((1.0, 0.1, 2.4), (x, y - 0.4, 1.2), paint=OR); spike(k, (x, y, 3.9), (0, 0, 1), 1.0, 0.24, BONE)
    k.cyl(0.9, 0.9, 0.2, (4.8, -3.0, 0), n=8, paint=TITAN_D); k.cyl(0.55, 0, 1.5, (4.8, -3.0, 0.15), n=6, paint=FIRE); k.export(OUT)


def gruullair():
    k = Kit('lm_gruul_lair', seed=1435); R = Paint('#7a5440', top='#aa7e62', dark=0.42, blotch=0.4, var='#6a4a42', freq=0.6)
    for i, (x, r, h) in enumerate(((-6.8, 2.8, 7.0), (-3.4, 2.6, 9.4), (3.6, 2.8, 8.8), (7.0, 2.6, 6.4))): k.tube([(x, 3.6, 0), (x * 0.98, 3.4, h * 0.6), (x * 0.86, 2.8, h)], [r, r * 0.6, 0.05], R, n=7)
    k.ball(3.6, (0, 4.8, 5.4), scale=(1.5, 1, 0.8), paint=R, sub=2, jitter=0.35); k.ball(2.4, (0, 2.6, 1.8), scale=(1, 0.5, 1.2), paint=HOLE, sub=2)
    for s in (-1, 1): k.tube([(s * 2.6, 1.6, 0), (s * 3.4, 0.8, 3.4), (s * 2.2, 0.2, 5.6), (s * 0.6, -0.2, 6.4)], [0.55, 0.5, 0.34, 0.03], BONE, n=7); k.ball(0.8, (s * 4.8, -1.2, 0.5), paint=BONE, sub=2); k.cyl(0.8, 0.6, 0.5, (s * 3.0, -2.4, 0), n=8, paint=LEG); k.cyl(0.5, 0, 1.5, (s * 3.0, -2.4, 0.3), n=6, paint=FIRE)
    for t in range(7): spike(k, (-1.8 + t * 0.6, 1.6, 4.4), (0, -0.3, -1), 1.0, 0.2, BONE)
    for i in range(9): k.tube([(-4 + i, -3.4 + (i * 5 % 3) * 0.5, 0.1), (-3.5 + i, -3.2 + (i * 5 % 3) * 0.5, 0.14)], 0.09, BONE, n=4)
    k.export(OUT)


def bladespires():
    k = Kit('lm_blade_spires', seed=1436); R = Paint('#6e4c3c', top='#a4785c', dark=0.4, blotch=0.4, var='#5e4440')
    for x, y, lx, ly, h, r in ((-4.6, 2.0, 2.4, -0.6, 9.0, 1.5), (4.8, 1.6, -2.2, -0.4, 10.4, 1.7), (0.2, 4.6, 0.6, -0.8, 11.6, 1.7), (-6.6, -0.6, 1.4, -0.8, 5.0, 0.9), (6.8, -0.8, -1.2, -0.8, 5.4, 1.0), (-2.4, 4.0, -0.8, 0, 6.4, 1.1), (2.8, 3.8, 1.2, 0, 7.0, 1.1), (-3.6, -2.4, -0.7, -0.6, 2.6, 0.6), (3.4, -2.8, 0.8, -0.5, 2.4, 0.6)): k.tube([(x, y, -0.1), (x + lx * 0.25, y + ly * 0.3, h * 0.45), (x + lx, y + ly, h)], [r, r * 0.7, 0.03], R, n=6)
    for i in range(8): k.rock(0.6, (math.cos(i) * 5.6, math.sin(i) * 3.6, 0), paint=R, rough=0.3)
    k.export(OUT)


def apexis():
    k = Kit('lm_apexis', seed=1437); R = Paint('#8a6a54', top='#b89678', dark=0.42, blotch=0.35)
    for x, y, s in ((0, 1.6, 1.0), (-4.2, 0, 0.62), (4.2, 0.4, 0.7), (-1.6, -2.8, 0.36), (2.4, -2.8, 0.4), (0.6, 5.0, 0.7)):
        k.rock(1.3 * s, (x, y, 0), paint=R, rough=0.25, scale=(1.4, 1.2, 0.6))
        for d, L, w in (((0.05, -0.1, 1), 6.6, 0.95), ((0.6, 0.05, 1), 4.6, 0.7), ((-0.6, 0, 1), 4.8, 0.72), ((0.3, -0.7, 1), 3.4, 0.55), ((-0.35, -0.6, 0.9), 3.0, 0.5), ((1.2, -0.2, 0.8), 2.6, 0.45), ((-1.3, -0.1, 0.8), 2.4, 0.42)): p = Vector(d).normalized() * L * s; k.tube([(x, y, 0.2 * s), (x + p.x * 0.7, y + p.y * 0.7, 0.2 * s + p.z * 0.7), (x + p.x, y + p.y, 0.2 * s + p.z)], [w * s * 0.7, w * s, 0.03], APX, n=5)
    k.export(OUT)


def bloodring():
    """An ogres' fighting ring: a sunken pit of stained earth, stake-and-tusk walls, spiked crosses, a pyre."""
    k = Kit('lm_blood_ring', seed=1438); D = Paint('#6e3e2c', top='#8c5440', dark=0.75, blotch=0.5, var='#5a2420'); W = Paint('#5a4030', top='#84624a', dark=0.45)
    k.cyl(6.0, 5.8, 0.1, (0, 0, 0), n=22, paint=D)
    for i, (a, x, y) in enumerate(ring(30, 6.4, -74, 254)): k.cyl(0.3, 0.05, 1.7 + (i * 7 % 4) * 0.25, (x, y, 0), n=5, paint=W if i % 3 else BONE)
    for a in (-40, 40, 90, 140, 220):
        st = k.mark(); [k.tube([(math.cos(b) * -1.2, 0, 1.4 + math.sin(b) * -1.2), (math.cos(b) * 1.2, 0, 1.4 + math.sin(b) * 1.2)], [0.18, 0.05], LEG, n=4) for b in (0.5, 1.57, 2.6)]; k.cyl(0.14, 0.12, 1.6, (0, 0, 0), n=5, paint=W); k.group(st, (math.cos(math.radians(a)) * 5.4, math.sin(math.radians(a)) * 5.4, 0), (0, 0, a + 90))
    for i, (a, x, y) in enumerate(ring(9, 0.8)): k.tube([(1.2 + x, 2.6 + y, 0), (1.2 + x * 0.2, 2.6 + y * 0.2, 2.2)], [0.14, 0.08], WOOD_D, n=5)
    k.cyl(0.8, 0, 3.0, (1.2, 2.6, 0.2), n=7, paint=FIRE); k.export(OUT)


def ringoftrials():
    k = Kit('lm_ring_trials', seed=1439); S = Paint('#7a7670', top='#aaa69c', dark=0.42, blotch=0.4)
    for i, (a, x, y) in enumerate(ring(16, 5.8, -60, 240)): k.box((2.4, 1.1, 3.0), (x, 0.8 + y, 0), rot=(0, 0, math.degrees(a) + 90), paint=S, taper=0.94, bevel=0.08); k.box((2.5, 1.4, 0.3), (x, 0.8 + y, 3.0 + i % 2 * 0.04), rot=(0, 0, math.degrees(a) + 90), paint=WOOD_D)
    for s in (-1, 1): k.cyl(1.4, 1.2, 4.4, (s * 3.4, -3.8, 0), n=9, paint=S, jitter=0.12); k.cyl(1.55, 1.55, 0.4, (s * 3.4, -3.8, 4.3), n=9, paint=LEG); k.tube([(s * 3.9, -4.0, 4.6), (s * 4.7, -4.2, 5.8), (s * 4.2, -4.3, 7.0)], [0.36, 0.28, 0.02], BONE, n=6)
    k.box((6.0, 1.2, 0.5), (0, -3.6, 4.0), paint=LEG, bevel=0.06)
    for s in (-1, 1): k.box((3.6, 2.4, 0.16), (s * 1.6, -3.4, 5.1), rot=(0, s * 28, 0), paint=REDR); k.box((0.9, 0.1, 2.0), (s * 1.7, -4.3, 2.0), paint=REDR)
    k.cyl(0.1, 0.1, 2.4, (0, -3.4, 5.7), n=5, paint=WOOD_D); k.box((1.2, 0.06, 0.8), (0.65, -3.4, 7.2), paint=LEG)
    for t in range(6): k.box((0.14, 0.14, 3.6), (-1.6 + t * 0.64, -3.4, 0), paint=IRON)
    k.cyl(4.8, 4.8, 0.08, (0, 0.8, 0), n=18, paint=Paint('#b09468', top='#d0b488', dark=0.8)); k.export(OUT)


def ancestors():
    k = Kit('lm_ancestors', seed=1440); S = Paint('#44423e', top='#74706a', dark=0.42, blotch=0.35)
    for x, y, h, w, rx in ((0, 3.0, 5.6, 2.2, -4), (-3.8, 1.2, 4.2, 1.8, 6), (3.8, 1.6, 4.6, 1.9, -8), (-6.0, -1.6, 2.4, 1.2, 5), (6.0, -1.4, 2.6, 1.2, -5)):
        k.rock(w * 0.9, (x, y, 0), paint=Paint('#a08850', top='#c8b070', dark=0.6), scale=(1.4, 1.2, 0.4)); k.box((w, w * 0.55, h), (x, y, 0), rot=(rx * 0.5, rx, 0), paint=S, taper=0.55, bevel=0.16, jitter=0.16); k.tube([(x + rx * 0.02 - 0.3, y - w * 0.3, h * 0.7), (x - 0.1, y - w * 0.33, h * 0.55), (x + 0.3, y - w * 0.33, h * 0.66)], 0.07, REDR, n=4)
    for i in range(8): a = i * 0.8; x, y = math.cos(a) * 4.6, math.sin(a) * 2.4 - 2.6; k.box((1.0, 0.8, 0.1), (x, y, 0.7), paint=WOOD_D); [k.cyl(0.05, 0.05, 0.75, (x + sx * 0.42, y + sy * 0.32, 0), n=4, paint=WOOD_D) for sx in (-1, 1) for sy in (-1, 1)]; k.ball(0.3, (x, y, 0.95), scale=(1.2, 1, 0.8), paint=BONE, sub=1)
    k.export(OUT)


def manakeep():
    """Kil'sorrow Fortress: a cult's stronghold of mossy green stone, a broad domed hall with ribbed buttresses, a pointed
    watchtower, barbed walls."""
    k = Kit('lm_kilsorrow', seed=1441); S = Paint('#6a8474', top='#a0b8a0', dark=0.42, blotch=0.35, var='#5a7068'); GR = Paint('#5a6e34', top='#8ca04e', dark=0.45, blotch=0.35)
    k.cyl(4.2, 4.0, 3.0, (-1.0, 2.4, 0), n=10, paint=S, jitter=0.08); k.cyl(4.7, 2.6, 1.6, (-1.0, 2.4, 3.0), n=10, paint=GR); k.cyl(2.4, 2.3, 1.0, (-1.0, 2.4, 4.6), n=10, paint=S); k.cyl(2.9, 0.4, 1.4, (-1.0, 2.4, 5.6), n=10, paint=GR)
    for a, x, y in ring(10, 4.3): k.tube([(-1 + x * 1.15, 2.4 + y * 1.15, 0), (-1 + x, 2.4 + y, 2.4), (-1 + x * 1.15, 2.4 + y * 1.15, 3.8)], [0.42, 0.32, 0.03], S, n=5)
    k.cyl(1.5, 1.2, 6.4, (5.0, 2.8, 0), n=8, paint=S); k.cyl(1.4, 1.8, 0.5, (5.0, 2.8, 6.4), n=8, paint=GR); k.cyl(1.4, 1.4, 1.2, (5.0, 2.8, 6.9), n=8, paint=S); k.cyl(2.0, 0.1, 2.0, (5.0, 2.8, 8.1), n=8, paint=GR)
    for i, (a, x, y) in enumerate(ring(20, 7.0, 190, 350)):
        if abs(x) > 1.6: k.tube([(x, y * 0.7 + 0.4, 0), (x * 1.02, y * 0.72 + 0.4, 1.4), (x * 1.08, y * 0.8 + 0.2, 2.2)], [0.34, 0.26, 0.02], LEG, n=5)
    k.box((1.6, 0.3, 2.2), (-1.0, -1.65, 0), paint=HOLE); torch(k, -2.4, -2.4); torch(k, 0.4, -2.4)
    for s in (-1, 1): k.box((0.8, 0.08, 1.8), (-1 + s * 2.2, -1.6, 1.0), paint=PUR)
    k.export(OUT)


def etherealcamp():
    """An ethereal post: a tunnel of iron ribs round a shaft of violet plasma, a spoked wheel at its mouth, folded canvas on
    masts, crystal coffers, floating beacons."""
    k = Kit('lm_ethereal_camp', seed=1442); M = Paint('#4a3e44', top='#7c6c72', dark=0.45, blotch=0.3); CV = Paint('#3a3a6a', top='#6464a4', dark=0.5, blotch=0.3)
    for i in range(6): y = 4.6 - i * 1.2; k.tube([(-3.4 + math.cos(math.radians(t)) * 1.7, y, 0.2 + math.sin(math.radians(t)) * 2.6) for t in range(0, 181, 20)], 0.16, M, n=5); k.box((0.4, 0.5, 0.5), (-5.1, y, 0), paint=M); k.box((0.4, 0.5, 0.5), (-1.7, y, 0), paint=M)
    k.tube([(-3.4, 5.0, 1.2), (-3.4, -1.6, 1.2)], [0.5, 0.42], PLASMA, n=8)
    k.tube([(-3.4 + math.cos(t / 16 * math.tau) * 1.5, -2.2, 1.6 + math.sin(t / 16 * math.tau) * 1.5) for t in range(17)], 0.2, M, n=5, cap=False); [k.tube([(-3.4, -2.2, 1.6), (-3.4 + math.cos(t * math.pi / 4) * 1.4, -2.2, 1.6 + math.sin(t * math.pi / 4) * 1.4)], 0.1, PLASMA, n=4) for t in range(8)]
    for x, y, h in ((3.0, 2.6, 4.2), (5.6, -0.4, 3.6)):
        k.tube([(x, y, 0), (x, y, h)], 0.13, M, n=5)
        for s in (-1, 1): k.tube([(x, y, h), (x + s * 1.4, y - 0.4, h - 0.5), (x + s * 2.3, y - 0.8, h - 1.6)], [0.12, 1.1, 0.3], CV, n=6, flat=(1, 0.12)); k.tube([(x, y, h), (x + s * 2.4, y - 0.8, h - 1.6), (x + s * 2.5, y - 0.8, 0)], 0.07, M, n=4)
        k.ball(0.34, (x, y, h + 0.6), paint=PLASMA, sub=1)
    for x, y in ((2.4, -2.6), (3.6, -2.2), (0.2, 1.6), (4.6, 3.8)): k.box((0.8, 0.8, 0.8), (x, y, 0), rot=(0, 0, x * 30), paint=M, bevel=0.08); k.box((0.5, 0.84, 0.5), (x, y, 0.15), rot=(0, 0, x * 30), paint=PLASMA)
    k.export(OUT)


def manaforge():
    """A manaforge: a tall furled tower like a closed bud, lilac shell on orange ribs, plasma glowing up its slit and out of its
    top, fat copper pipes of light bending down to either side."""
    k = Kit('lm_manaforge', seed=1443); SH = Paint('#8a7ca8', top='#c4b8dc', dark=0.42, blotch=0.25); OR = Paint('#c0622c', top='#f09a58', dark=0.48, blotch=0.25)
    k.cyl(5.0, 4.4, 0.8, (0, 1.4, 0), n=14, paint=SH)
    for s in (-1, 1): k.ball(2.7, (s * 2.4, 1.4, 1.8), scale=(0.9, 1.1, 1), paint=SH, sub=2); k.ball(0.85, (s * 1.7, -1.3, 1.2), scale=(1, 0.5, 0.8), paint=Paint('#ff5040', glow=('#e02818', 1.0), refine=False), sub=1)
    k.tube([(0, 1.6, 2.0), (0, 1.6, 6.0), (0, 1.6, 9.6)], [2.4, 1.7, 0.7], OR, n=10); k.tube([(0, 1.4, 9.0), (0, 1.4, 14.5)], [0.75, 0.5], PLASMA, n=8)
    for i, (a, x, y) in enumerate(ring(6, 1.0, 30, 390)): k.tube([(x * 3.0, 1.6 + y * 2.8, 1.6), (x * 2.9, 1.6 + y * 2.7, 4.6), (x * 2.3, 1.6 + y * 2.2, 7.6), (x * 1.1, 1.6 + y * 1.1, 10.8), (x * 0.9, 1.6 + y * 0.9, 12.0)], [0.9, 1.15, 0.95, 0.5, 0.03], SH, n=6, flat=(1, 0.45))
    for i in range(6): k.box((1.3 - i * 0.12, 0.24, 0.42), (0, -0.55 + i * 0.12, 3.2 + i * 0.85), paint=PLASMA)
    k.ball(1.5, (0, -1.2, 1.2), scale=(0.9, 0.8, 1.1), paint=SH, sub=2); k.box((1.0, 0.3, 1.6), (0, -2.35, 0), paint=HOLE)
    for s in (-1, 1):
        k.tube([(s * 3.6, 1.4, 2.4), (s * 5.4, 1.2, 2.8), (s * 6.8, 0.8, 2.6), (s * 7.4, 0.4, 0)], [0.8, 0.72, 0.8, 0.8], OR, n=9)
        for t in ((4.6, 1.3, 2.65), (6.4, 0.9, 2.7)): k.ball(0.95, (s * t[0], t[1], t[2]), paint=OR, sub=1)
        k.tube([(s * 5.0, 1.25, 2.75), (s * 6.0, 1.05, 2.8)], 0.84, PLASMA, n=9)
    k.export(OUT)


def tempestkeep():
    """Tempest Keep: a naaru fortress afloat: a crystal-keeled dish under a tall forked spire of lilac and copper, lesser crystal
    vessels standing off to either side."""
    k = Kit('lm_tempest_keep', seed=1444); SH = Paint('#7c78b4', top='#bcb8e8', dark=0.42, blotch=0.25); OR = Paint('#b05a38', top='#e89064', dark=0.48); IC = Paint('#8a9cf0', top='#e4ecff', dark=0.5, blotch=0.35, glow=('#4058d0', 0.3)); RC = Paint('#e07070', top='#ffd0c8', dark=0.5, blotch=0.35, glow=('#c03838', 0.3)); B = 4.4
    k.cyl(0.4, 4.6, 2.2, (0, 1, B - 1.6), n=12, paint=IC, jitter=0.2); k.cyl(4.9, 5.2, 0.9, (0, 1, B + 0.6), n=16, paint=SH); k.cyl(5.3, 4.2, 0.6, (0, 1, B + 1.5), n=16, paint=OR); k.cyl(3.4, 2.6, 1.6, (0, 1, B + 2.1), n=12, paint=SH); k.tube([(math.cos(t / 20 * math.tau) * 5.25, 1 + math.sin(t / 20 * math.tau) * 5.25, B + 1.0) for t in range(21)], 0.16, PLASMA, n=4, cap=False)
    for s in (-1, 1): k.tube([(s * 1.6, 1, B + 3.4), (s * 2.2, 1, B + 6.0), (s * 1.8, 1, B + 9.4), (s * 0.9, 1, B + 11.6)], [0.8, 0.85, 0.6, 0.05], SH, n=6); k.tube([(s * 1.2, 0.6, B + 3.4), (s * 1.6, 0.5, B + 6.4), (s * 1.2, 0.6, B + 9.0)], [0.3, 0.3, 0.1], OR, n=5)
    k.tube([(0, 1, B + 3.4), (0, 1, B + 9.0)], [0.6, 0.35], PLASMA, n=8)
    for x, y, z, p in ((-8.2, 1.4, 4.8, IC), (8.2, 1.4, 4.4, RC), (4.8, 6.0, 6.4, RC)):
        k.cyl(0.1, 1.3, 1.6, (x, y, z - 1.6), n=6, paint=p); k.cyl(1.7, 1.7, 0.3, (x, y, z), n=10, paint=OR)
        for d, L in (((0, 0, 1), 4.4), ((0.35, 0, 1), 3.0), ((-0.35, 0.1, 1), 3.2)): spike(k, (x, y, z + 0.2), d, L, 0.62, p)
    for a, x, y in ring(8, 5.6, -50, 230): k.rock(0.8, (x, y, 0), paint=Paint('#5a4470', top='#8468a0', dark=0.42), rough=0.3)
    k.export(OUT)


def ecodome():
    """An eco-dome: a bubble of rosy light held by iron arcs with ring lenses, green woodland living inside."""
    k = Kit('lm_eco_dome', seed=1445); M = Paint('#4a4248', top='#7a7078', dark=0.45); G = Paint('#4e8a3a', top='#80b858', dark=0.7, blotch=0.4); LF = Paint('#4a8a40', top='#8cc868', dark=0.45, blotch=0.4); BK = Paint('#6a5038', top='#90745a', dark=0.45); FL = Paint('#f0a0ff', glow=('#c860e8', 0.8), refine=False)
    k.cyl(6.6, 6.2, 0.3, (0, 0, 0), n=22, paint=G)
    for x, y, h, r in ((-1.8, 1.4, 3.8, 2.1), (2.2, 2.0, 3.2, 1.8), (0.6, -1.4, 2.0, 1.2)): k.tube([(x, y, 0.2), (x + 0.2, y, h)], [0.42, 0.24], BK, n=7); k.ball(r, (x + 0.2, y, h + r * 0.4), scale=(1.1, 1.1, 0.7), paint=LF, sub=2, jitter=0.2)
    for i in range(12): a = i * 1.7; k.ball(0.3, (math.cos(a) * (2 + i % 4), math.sin(a) * (2 + i % 3), 0.35), scale=(1, 1, 0.7), paint=LF if i % 3 else FL, sub=1)
    for j, az in enumerate((20, 80, 140)):
        c, s = math.cos(math.radians(az)), math.sin(math.radians(az)); k.tube([(c * math.cos(math.radians(t)) * 6.5, s * math.cos(math.radians(t)) * 6.5, 0.2 + math.sin(math.radians(t)) * 6.3) for t in range(0, 181, 12)], 0.17, M, n=5)
        for t in (28, 152): p = Vector((c * math.cos(math.radians(t)) * 6.6, s * math.cos(math.radians(t)) * 6.6, 0.2 + math.sin(math.radians(t)) * 6.4)); k.tube([(p.x + math.cos(q / 10 * math.tau) * 0.75 * -s, p.y + math.cos(q / 10 * math.tau) * 0.75 * c, p.z + math.sin(q / 10 * math.tau) * 0.75) for q in range(11)], 0.17, M, n=5, cap=False); k.ball(0.36, p, paint=PLASMA, sub=1)
    k.tube([(math.cos(t / 28 * math.tau) * 6.5, math.sin(t / 28 * math.tau) * 6.5, 0.4) for t in range(29)], 0.2, PLASMA, n=4, cap=False); k.export(OUT)


def stormspire():
    k = Kit('lm_stormspire', seed=1446); R = Paint('#8a5a3c', top='#b88460', dark=0.42, blotch=0.35); M = Paint('#6a5a78', top='#9c8cac', dark=0.45); G = Paint('#4e8a3a', top='#80b858', dark=0.6, blotch=0.4)
    k.cyl(5.6, 4.0, 2.4, (0, 0.8, 0), n=11, paint=R, rings=3, jitter=0.3); k.cyl(4.2, 3.9, 0.3, (0, 0.8, 2.3), n=11, paint=G); k.tube([(0, 0.8, 2.4), (0, 0.8, 6.0), (0, 0.8, 9.6)], [1.1, 0.6, 0.5], M, n=8)
    for a, x, y in ring(4, 1.0, 45, 405): k.tube([(x * 2.2, 0.8 + y * 2.2, 2.4), (x * 1.0, 0.8 + y * 1.0, 5.0), (x * 0.8, 0.8 + y * 0.8, 9.0), (x * 1.8, 0.8 + y * 1.8, 11.0), (x * 1.4, 0.8 + y * 1.4, 12.8)], [0.32, 0.24, 0.24, 0.28, 0.03], M, n=5)
    k.ball(1.5, (0, 0.8, 11.4), paint=PLASMA, sub=2); k.tube([(math.cos(t / 18 * math.tau) * 2.3, 0.8 + math.sin(t / 18 * math.tau) * 2.3, 11.4) for t in range(19)], 0.16, M, n=5, cap=False)
    for x, y in ((-3.0, -0.6), (3.0, 0.0), (0.6, 3.4)): k.tube([(x, y, 2.4), (x, y, 3.8)], 0.2, R, n=5); k.ball(1.0, (x, y, 4.2), scale=(1.2, 1.2, 0.6), paint=G, sub=1, jitter=0.15)
    for i in range(6): k.box((2.0, 0.6, 2.4 * (6 - i) / 6), (0, -4.0 - i * 0.5, 0), paint=R)
    k.export(OUT)


def kirinvar():
    """Kirin'Var: the Violet Tower of drowned Dalaran's mages, pale round stone under a jutting windowed gallery and pointed slate
    roofs, burnt cottages about its mound."""
    k = Kit('lm_kirinvar', seed=1447); S = Paint('#8e8ab0', top='#c4c0e0', dark=0.42, blotch=0.3); SL = Paint('#5a5a94', top='#8a8ac4', dark=0.45, blotch=0.3); LT = Paint('#c0e8ff', glow=('#80b8ff', 1.0), refine=False); D = Paint('#6e6880', top='#9a94ac', dark=0.42, blotch=0.4)
    k.cyl(4.4, 3.4, 1.0, (0, 1.4, 0), n=14, paint=Paint('#5a4470', top='#8468a0', dark=0.5), jitter=0.15); k.cyl(2.5, 2.0, 5.0, (0, 1.4, 0.9), n=12, paint=S); k.cyl(2.7, 2.7, 0.4, (0, 1.4, 1.0), n=12, paint=WOOD); k.cyl(2.0, 3.1, 0.9, (0, 1.4, 5.9), n=8, paint=WOOD_D); k.cyl(3.1, 3.0, 1.9, (0, 1.4, 6.8), n=8, paint=S); k.cyl(3.8, 0.3, 3.0, (0, 1.4, 8.7), n=8, paint=SL)
    for a, x, y in ring(8, 3.0, 22.5, 382.5): k.cyl(0.62, 0.05, 1.5, (x * 1.05, 1.4 + y * 1.05, 8.9), n=6, paint=SL)
    for a, x, y in ring(8, 2.85, 0, 360): k.box((0.7, 0.2, 1.0), (x, 1.4 + y, 7.2), rot=(0, 0, math.degrees(a) + 90), paint=LT)
    k.box((1.1, 0.3, 1.8), (0, -1.05, 0.9), paint=HOLE); [k.box((1.6, 0.5, 1.0 - i * 0.2), (0, -1.6 - i * 0.45, 0), paint=S) for i in range(5)]
    for x, y, rz in ((-5.4, -0.6, 25), (5.6, 0.2, -20)): st = k.mark(); [k.box((w, d, h), p, paint=D, jitter=0.12) for w, d, h, p in ((3.2, 0.4, 1.7, (0, 1.2, 0)), (0.4, 2.6, 1.3, (-1.5, 0, 0)), (0.4, 2.6, 2.2, (1.5, 0, 0)), (1.0, 0.4, 1.0, (-1.0, -1.2, 0)))]; k.tube([(-1.5, 1.0, 1.4), (0.6, -0.4, 0.2)], 0.13, WOOD_D, n=5); k.tube([(1.5, 1.0, 2.2), (0.2, 0.0, 2.9)], 0.13, WOOD_D, n=5); k.group(st, (x, y, 0), (0, 0, rz))
    k.export(OUT)


def minetent():
    k = Kit('lm_mine_tent', seed=1448); R = Paint('#4c3c64', top='#786298', dark=0.42, blotch=0.35, freq=0.6)
    for x, y, r, h in ((-3.4, 3.0, 2.8, 5.4), (3.2, 3.2, 3.0, 6.0), (0, 4.6, 3.2, 7.0), (-5.6, 1.2, 1.7, 2.6), (5.6, 1.0, 1.6, 2.4)): k.cyl(r, r * 0.4, h, (x, y, 0), n=8, paint=R, rings=4, jitter=0.35)
    k.box((3.0, 0.6, 2.8), (0, 1.0, 0), paint=HOLE); [k.box((0.35, 0.5, 3.0), (s * 1.5, 0.7, 0), paint=IRON) for s in (-1, 1)]
    k.ball(2.7, (0, -0.3, 2.9), scale=(1.15, 0.85, 0.42), paint=REDR, sub=2, jitter=0.06); k.cyl(2.6, 2.6, 0.05, (0, -0.3, 0.02), n=10, paint=Paint('#8a7a88', top='#b0a0b0', dark=0.8))
    for x, y in ((-2.4, -1.8), (2.4, -1.8), (-2.9, 0.6), (2.9, 0.6)): k.tube([(x, y, 0), (x * 0.95, y, 3.0)], 0.12, EG, n=5)
    k.box((1.6, 1.0, 0.7), (4.2, -2.0, 0.4), rot=(0, 0, 20), paint=WOOD); [k.cyl(0.4, 0.4, 0.14, (4.2 + sx * 0.6, -2.0 + sy * 0.6, 0.4), rot=(90, 0, 20), n=9, paint=IRON) for sx in (-1, 1) for sy in (-1, 1)]; k.export(OUT)


def goblinfort():
    """Cosmowrench: a lobed, rounded goblin wall of pale plaster with knobbed towers, a riveted steel gate, rocket scrap outside."""
    k = Kit('lm_goblin_fort', seed=1449); W = Paint('#c0b0b8', top='#ece0e4', dark=0.45, blotch=0.25); O = Paint('#c07838', top='#f0b070', dark=0.5); ST = Paint('#6a7894', top='#a4b0cc', dark=0.45)
    for i, (a, x, y) in enumerate(ring(18, 5.6, -58, 238)): k.box((2.2, 0.9, 2.4), (x, 0.8 + y, 0), rot=(0, 0, math.degrees(a) + 90), paint=W, bevel=0.2); k.box((2.3, 1.1, 0.3), (x, 0.8 + y, 2.4 + i % 2 * 0.04), rot=(0, 0, math.degrees(a) + 90), paint=O, bevel=0.1)
    for a in (-52, 0, 60, 120, 180, 232): c, s = math.cos(math.radians(a)) * 5.7, math.sin(math.radians(a)) * 5.7; k.cyl(0.9, 0.75, 3.4, (c, 0.8 + s, 0), n=9, paint=W); k.ball(0.75, (c, 0.8 + s, 3.7), paint=O, sub=2)
    k.box((4.4, 0.4, 3.4), (0, -4.0, 0), paint=ST, bevel=0.1); k.box((0.3, 0.5, 3.4), (0, -4.1, 0), paint=O); [k.ball(0.16, (x, -4.25, z), paint=O, sub=1) for x in (-1.8, -1.0, 1.0, 1.8) for z in (0.5, 1.7, 2.9)]
    k.cyl(2.0, 2.0, 1.6, (-1.4, 2.0, 0), n=12, paint=W); k.ball(2.1, (-1.4, 2.0, 1.6), scale=(1, 1, 0.55), paint=ST, sub=2); k.cyl(0.8, 0.8, 3.0, (2.2, 1.6, 0), n=9, paint=ST); k.cyl(1.0, 0.1, 1.2, (2.2, 1.6, 3.0), n=9, paint=REDR)
    k.cyl(0.6, 0.6, 2.0, (4.4, -6.0, 0.6), rot=(90, 0, 60), n=9, paint=ST); k.cyl(0.6, 0.05, 0.9, (3.0, -6.8, 0.6), rot=(90, 0, -120), n=9, paint=O); k.export(OUT)


def gyrobridge():
    k = Kit('lm_gyro_bridge', seed=1450); O = Paint('#c07838', top='#f0b070', dark=0.5, blotch=0.3); R = Paint('#5a4470', top='#8468a0', dark=0.42, blotch=0.35); LT = Paint('#ffe0a0', glow=('#ffb850', 1.3), refine=False)
    for s in (-1, 1): k.cyl(3.4, 2.4, 1.6, (s * 6.4, 0.4, 0), n=9, paint=R, jitter=0.3); k.rock(1.6, (s * 8.2, 2.2, 0.4), paint=R, rough=0.25)
    for i in range(11): x = -5.0 + i; k.box((0.96, 2.8, 0.24), (x, 0.4, 1.7), paint=O if i % 2 else IRON, jitter=0.02)
    for y in (-1.1, 1.9): k.tube([(-5.4, y, 2.7), (0, y, 2.5), (5.4, y, 2.7)], 0.12, IRON, n=5); [k.cyl(0.1, 0.1, 1.0, (-5 + i * 2.5, y, 1.7), n=5, paint=IRON) for i in range(5)]; [k.ball(0.26, (-5 + i * 5.0, y, 2.95), paint=LT, sub=1) for i in range(3)]
    for x in (-2.6, 2.6): k.cyl(1.0, 1.0, 0.4, (x, 0.4, 1.0), n=10, paint=IRON); k.cyl(1.6, 1.6, 0.1, (x, 0.4, 0.8), n=3, paint=O); k.cyl(0.2, 0.2, 0.8, (x, 0.4, 0.2), n=6, paint=IRON)
    k.export(OUT)


def blacktemple():
    """The Black Temple: a great round-headed gate of dark gold under a horned brow, tiered walls to either side crowned with
    curling blades, bowls of green fire on its steps."""
    k = Kit('lm_black_temple', seed=1451); S = Paint('#4e4844', top='#7c746c', dark=0.4, blotch=0.4, var='#3e3c44', freq=0.6); SD = Paint('#322e30', top='#524c4c', dark=0.42); GO = Paint('#7a6238', top='#ac905c', dark=0.45, blotch=0.35)
    for s in (-1, 1):
        for i, (w, h, x) in enumerate(((5.6, 5.0, 6.6), (4.2, 8.0, 5.8), (2.6, 10.6, 5.2))): k.box((w, 3.6 - i * 0.7, h), (s * x, 2.4 + i * 0.4, 0), paint=S if i % 2 == 0 else SD, taper=0.92, bevel=0.1); k.box((w + 0.4, 4.0 - i * 0.7, 0.4), (s * x, 2.4 + i * 0.4, h - 0.3), paint=GO, bevel=0.05)
        for x, z in ((9.0, 4.8), (7.6, 7.8), (4.2, 7.8), (5.8, 10.4)): k.tube([(s * x, 1.6, z), (s * (x + 0.9), 1.2, z + 1.4), (s * (x + 0.3), 0.9, z + 2.9)], [0.45, 0.32, 0.02], SD, n=5)
        k.tube([(s * 2.3, -0.2, 6.2), (s * 4.0, -0.4, 7.4), (s * 4.6, -0.6, 9.4), (s * 3.6, -0.7, 11.2)], [0.75, 0.6, 0.4, 0.03], GO, n=7)
        for x, y, q in ((3.6, -2.6, 1.2), (6.8, -1.6, 0.9)): k.cyl(q * 0.8, q * 1.15, q * 0.9, (s * x, y, 0), n=8, paint=SD); k.ball(q * 0.8, (s * x, y, q * 1.3), scale=(1, 1, 1.3), paint=FEL, sub=1); k.cyl(q * 0.6, 0, q * 1.6, (s * x, y, q * 1.6), n=6, paint=FEL)
    k.box((5.0, 3.0, 6.4), (0, 1.6, 0), paint=SD, bevel=0.1); k.cyl(2.5, 2.5, 0.5, (0, 0.2, 4.0), rot=(90, 0, 0), n=18, paint=GO); k.box((5.0, 0.5, 4.0), (0, -0.05, 0), paint=GO); k.box((3.6, 0.3, 4.0), (0, -0.32, 0), paint=S); k.cyl(1.8, 1.8, 0.3, (0, -0.2, 4.0), rot=(90, 0, 0), n=16, paint=S)
    k.box((0.14, 0.2, 5.6), (0, -0.5, 0), paint=HOLE); k.cyl(1.0, 1.0, 0.2, (0, -0.42, 3.6), rot=(90, 0, 0), n=12, paint=GO); k.ball(0.45, (0, -0.6, 3.6), scale=(1, 0.5, 1), paint=FEL, sub=1); k.box((5.8, 2.2, 0.8), (0, 0.8, 6.4), paint=GO, bevel=0.08)
    for t in range(5): spike(k, ((t - 2) * 1.0, 0.4, 7.0), ((t - 2) * 0.2, -0.3, 1), 2.6 - abs(t - 2) * 0.5, 0.36, SD)
    for i in range(4): k.box((6.4 - i * 0.2, 0.7, 0.8 - i * 0.2), (0, -1.0 - i * 0.6, 0), paint=S)
    k.export(OUT)


def handofguldan():
    """The Hand of Gul'dan: a volcano bleeding fel, a jagged black cone split by rivers of green fire into pools about it, green
    lightning at its lip."""
    k = Kit('lm_hand_guldan', seed=1452); R = Paint('#3c423a', top='#5e665a', dark=0.4, blotch=0.4, var='#343a3e', freq=0.6)
    k.cyl(7.0, 1.9, 9.0, (0, 1.6, 0), n=13, paint=R, rings=5, jitter=0.5); k.cyl(1.6, 1.6, 0.1, (0, 1.6, 9.0), n=10, paint=FEL)
    for a, L in ((-90, 1.0), (-130, 0.9), (-45, 0.95), (180, 0.8), (20, 0.8)):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); p = [(c * r * q + math.sin(i * 2.0) * 0.25, 1.6 + s * r * q, z) for i, (r, z, q) in enumerate(((1.8, 9.1, 1.03), (2.9, 7.0, 1.04), (4.1, 4.8, 1.05), (5.4, 2.4, 1.06), (6.9, 0.3, 1.05), (8.0, 0.1, 1.0)))]; k.tube(p, [0.4, 0.45, 0.5, 0.6, 0.8, 0.5], FEL, n=6, flat=(1, 0.45))
    for x, y, r in ((-1.0, -6.6, 1.7), (5.8, -4.6, 1.3), (-6.0, -4.0, 1.3)): k.cyl(r * 1.15, r, 0.18, (x, y, 0), n=12, paint=R); k.cyl(r * 0.92, r * 0.92, 0.05, (x, y, 0.2), n=12, paint=FEL)
    for a, x, y in ring(7, 2.0): spike(k, (x, 1.6 + y, 8.6), (x * 0.2, y * 0.2, 1), 1.6 + (int(a * 3) % 3) * 0.6, 0.5, R)
    k.tube([(0, 1.6, 9.2), (0.5, 1.6, 10.6), (-0.3, 1.6, 11.8), (0.4, 1.6, 13.4)], [0.3, 0.2, 0.16, 0.02], FEL, n=5)
    k.export(OUT)


def felforge():
    """The Deathforge: a pit torn in the valley floor with fel running down it, iron scaffolds and a great caged furnace."""
    k = Kit('lm_death_forge', seed=1453); R = Paint('#464a42', top='#6c7064', dark=0.42, blotch=0.4)
    for i, (a, x, y) in enumerate(ring(12, 5.8, -50, 230)): k.rock(1.4 + (i % 3) * 0.4, (x, y + 0.6, 0), paint=R, rough=0.28)
    k.cyl(4.8, 4.8, 0.06, (0, 0.6, 0.03), n=16, paint=HOLE); k.tube([(-4.6, 2.6, 1.6), (-2.6, 1.4, 0.3), (0, 0.2, 0.12), (2.6, -1.0, 0.1), (3.4, -3.0, 0.08)], [0.5, 0.6, 0.8, 0.6, 0.2], FEL, n=6, flat=(1, 0.35))
    for sx in (-1, 1):
        for sy in (-1, 1): k.tube([(2.8 + sx * 1.2, 2.8 + sy * 1.2, 0), (2.8 + sx * 0.8, 2.8 + sy * 0.8, 7.4)], 0.2, LEG, n=5)
        for z in (1.0, 3.2, 5.4): k.tube([(2.8 + sx * 1.1, 1.7, z), (2.8 - sx * 1.0, 1.8, z + 2.0)], 0.11, LEGR, n=4)
    k.box((3.4, 3.4, 0.24), (2.8, 2.8, 4.4), paint=LEGR); k.box((3.0, 3.0, 0.24), (2.8, 2.8, 7.2), paint=LEGR); k.tube([(2.8, 1.6, 7.6), (0.4, -0.2, 7.8)], 0.2, LEG, n=5); k.tube([(0.4, -0.2, 7.8), (0.4, -0.2, 4.4)], 0.07, IRON, n=4); k.cyl(0.5, 0.75, 0.9, (0.4, -0.2, 3.6), n=8, paint=LEG); k.cyl(0.6, 0.6, 0.05, (0.4, -0.2, 4.5), n=8, paint=FEL)
    k.cyl(1.7, 1.4, 2.6, (-3.0, 0.2, 0), n=9, paint=LEG); k.ball(0.95, (-3.0, -1.1, 1.2), scale=(1, 0.4, 0.9), paint=FEL, sub=1); k.cyl(1.6, 0.6, 1.0, (-3.0, 0.2, 2.6), n=9, paint=LEGR); k.cyl(0.5, 0.45, 2.0, (-3.0, 0.2, 3.5), n=8, paint=LEG); [spike(k, (-3.0 + c * 1.5, 0.2 + s * 1.5, 2.4), (c, s, 0.8), 1.2, 0.22, SPIKE) for c, s in [(math.cos(i * 1.05), math.sin(i * 1.05)) for i in range(6)]]
    k.export(OUT)


def altardamnation():
    k = Kit('lm_altar_damnation', seed=1454); S = Paint('#6a6e88', top='#a0a4bc', dark=0.42, blotch=0.35); BS = Paint('#8a8468', top='#b8b290', dark=0.45); VF = Paint('#c090ff', glow=('#8040f0', 1.2), refine=False)
    for s in (-1, 1): k.box((3.2, 3.6, 3.6), (s * 4.6, 2.2, 0), rot=(0, -s * 14, 0), paint=S, taper=0.55, bevel=0.14); [k.cyl(0.3, 0.24, 0.8, (s * x, y, 0), n=7, paint=BS) or k.cyl(0.24, 0, 0.9, (s * x, y, 0.7), n=5, paint=VF) for x, y in ((2.8, 0.2), (5.8, -0.6), (3.4, -2.6))]; k.box((2.6, 0.8, 0.5), (s * 3.6, -1.6, 0.4), paint=BS, bevel=0.06); [k.box((0.4, 0.6, 0.45), (s * (3.6 + e), -1.6, 0), paint=BS) for e in (-0.9, 0.9)]
    k.cyl(2.4, 2.1, 0.5, (0, 1.6, 0), n=10, paint=BS); k.box((2.4, 1.2, 1.0), (0, 1.6, 0.5), paint=PUR, bevel=0.08); k.box((2.7, 1.5, 0.22), (0, 1.6, 1.5), paint=BS, bevel=0.05); k.ball(0.5, (0, 1.6, 2.5), paint=FEL, sub=1); [k.tube([(s * 1.2, 1.6, 1.7), (s * 1.5, 1.6, 2.8), (s * 0.7, 1.6, 3.6)], [0.2, 0.16, 0.02], BONE, n=5) for s in (-1, 1)]
    k.cyl(4.6, 1.0, 7.6, (0, 7.2, 0), n=9, paint=Paint('#3c4a34', top='#64785a', dark=0.4, blotch=0.4), rings=4, jitter=0.4); k.cyl(0.8, 0, 1.6, (0, 7.2, 7.4), n=6, paint=FEL); k.export(OUT)


PIECES = {f.__name__: f for f in (hellfirecitadel, felorctower, felorchold, forgecamp, fallenreaver, voidrift, felpool, felthrone, draeneitemple, draeneiruin, draeneitomb, elftower, maghar, redcrystal, floatkeep, spikepost,
          sporeggar, greatshrooms, deadshrooms, spawnglen, coilfang, coilpump, nagatemple, brokenhuts, shroomcave, shattrath, auchindoun, arakkoavillage, greatoaks, terokkrest, halaa, oshugun, elementthrone, ogrehall, gruullair,
          bladespires, apexis, bloodring, ringoftrials, ancestors, manakeep, etherealcamp, manaforge, tempestkeep, ecodome, stormspire, kirinvar, minetent, goblinfort, gyrobridge, blacktemple, handofguldan, felforge, altardamnation)}
if __name__ == '__main__': build(PIECES)
