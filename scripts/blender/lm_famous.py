# The Classic world's best-known sights from outside, for the zones that had only a stand-in where they belong (Steve
# 2026-12-23: "build the famous ten"). Our own designs in the game's look; each piece's front toward -Y.
#
#   lordaeron (the Undercity's ruined keep), thunderbluff, orgrimmar (its gate), darkportal, dam (Stonewrought),
#   thandol (the broken span), greymane (its wall), darnassus (its gate), gnomeregan (its door), zulgurub (its gate)
#
#   python scripts/blender/lm_famous.py <out dir> [names...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from propkit import Kit, Paint
from lm_census import (STONE, STONE_D, WOOD, WOOD_D, CHAR, CANVAS, RED, HIDE, HIDE_D, BONE, IRON, FIRE, IVY, MOSS, LAMP,
                       JADE, TIER, TIER_D, TROLL_D, MOON, MOON_D, MOON_TRIM, at, crenels, barrel, sack)

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = ARGS[0]
SNOW = Paint('#e8eef4', top='#ffffff', dark=0.75, blotch=0.15, smooth=True)
HOLE = Paint('#141214', dark=0.4, refine=False)
BRASS = Paint('#b8883a', top='#e0b050', dark=0.45, blotch=0.3)


def arch(k, x, y, z, r, depth, thick, paint, n=9):
    """An arch's ring of wedge stones, standing on z, its opening `r` in radius, facing -Y."""
    w = math.pi * (r + thick * 0.5) / n * 1.04
    for i in range(n):
        a = math.pi * (i + 0.5) / n
        k.box((w, depth, thick), (x + math.cos(a) * r, y, z + math.sin(a) * r), rot=(0, 90 - math.degrees(a), 0), paint=paint)


def doorway(k, x, y, w, h, depth=0.3, paint=HOLE):
    """A dark round-topped opening `w` wide, `h` to the spring of its arch, its face at y."""
    k.box((w, depth, h), (x, y + depth / 2, 0), paint=paint)
    k.cyl(w / 2, w / 2, depth, (x, y + depth, h), rot=(90, 0, 0), n=14, paint=paint)


def mesa(k, x, y, r, h, paint, band, n=11, seed=0, squash=1.0):
    """A flat-topped stack of weathered rock, banded: a wider foot, a waist, a lip."""
    for i, (rr, zz, hh, p) in enumerate(((1.12, 0, 0.3, band), (1.0, 0.28, 0.27, paint), (0.92, 0.53, 0.2, band), (1.0, 0.7, 0.3, paint))):
        bm = k.cyl(r * rr, r * rr * 0.93, h * hh, (x, y, h * zz), rot=(0, 0, seed * 23 + i * 9), n=n, paint=p, jitter=r * 0.2)
        if squash != 1.0:
            for v in bm.verts: v.co.y = y + (v.co.y - y) * squash


def torch(k, x, y, z=0.0, h=2.2):
    k.cyl(0.1, 0.08, h, (x, y, z), n=6, paint=WOOD_D)
    k.cyl(0.18, 0.28, 0.3, (x, y, z + h), n=7, paint=IRON)
    k.cyl(0.22, 0.0, 0.7, (x, y, z + h + 0.25), n=6, paint=FIRE)


def tent(k, x, y, z, r, h, stripe, rz=0):
    """A round hide tent, its poles out of the top and a painted band round it, a door toward -Y."""
    k.cyl(r, 0.22, h, (x, y, z), rot=(0, 0, rz), n=9, paint=HIDE, rings=2, jitter=0.05)
    k.cyl(r * 0.8, r * 0.62, h * 0.2, (x, y, z + h * 0.235), rot=(0, 0, rz), n=9, paint=stripe, cap=False)
    for i in range(4):
        a = i / 4 * math.tau + 0.5
        k.tube([(x, y, z + h * 0.9), (x + math.cos(a) * 0.5, y + math.sin(a) * 0.5, z + h + 0.75)], 0.06, WOOD_D, n=4)
    k.box((r * 0.55, 0.12, h * 0.4), (x, y - r * 0.82, z), rot=(-22, 0, 0), paint=HOLE)


def lordaeron():
    """The ruins of the capital over the Undercity: a pale keep front with its pointed gate, two round towers, one still
    under its blue spire and the other broken off, the curtain walls crumbling away, sick green light in the gate."""
    k = Kit('lm_lordaeron', seed=1201)
    W = Paint('#7e8288', top='#aeb0b2', dark=0.42, blotch=0.35, var='#6a7268', freq=0.6)
    WD = Paint('#585c64', top='#7a7e86', dark=0.5, blotch=0.35)
    ROOF = Paint('#2e4260', top='#4a6488', dark=0.5, blotch=0.35)
    for i in range(3): k.box((7.0 - i * 0.7, 1.0, 0.75 - i * 0.25), (0, -3.6 - i * 0.8, 0), paint=WD, bevel=0.03)
    k.box((3.0, 4.2, 9.2), (-3.1, 0.4, 0), paint=W, bevel=0.06)
    k.box((3.0, 4.2, 9.2), (3.1, 0.4, 0), paint=W, bevel=0.06)
    k.box((3.4, 3.6, 3.6), (0, 0.6, 5.6), paint=W)
    k.box((3.2, 0.3, 6.0), (0, 0.6, 0), paint=Paint('#2c4a30', dark=0.7, blotch=0.4, glow=('#2f8a2a', 0.35)))
    arch(k, 0, -1.4, 4.0, 1.6, 1.0, 0.6, WD, n=9)
    for s in (-1, 1):  # (buttresses and the great gable over the gate)
        k.box((0.8, 1.2, 7.4), (s * 2.2, -2.1, 0), paint=WD, taper=0.75)
        k.box((0.5, 1.4, 4.2), (s * 1.75, -1.4, 8.7), rot=(0, -s * 30, 0), paint=WD)
        k.box((0.5, 0.2, 1.8), (s * 3.2, -1.75, 5.6), paint=HOLE)
    k.box((2.2, 1.0, 2.0), (0, -1.0, 8.8), paint=W, taper=0.25)
    k.cyl(0.62, 0.62, 0.2, (0, -1.4, 9.3), rot=(90, 0, 0), n=10, paint=HOLE)
    crenels(k, -4.4, -2.0, -1.5, 9.2, W, step=0.8); crenels(k, 2.0, 4.4, -1.5, 9.2, W, step=0.8)
    # (Towers: the right whole under its spire, the left broken.)
    k.cyl(2.3, 2.0, 11.5, (6.4, 0.6, 0), n=12, paint=W, rings=3, jitter=0.04)
    k.cyl(2.4, 2.4, 0.5, (6.4, 0.6, 11.2), n=12, paint=WD)
    k.cyl(2.7, 0.08, 5.6, (6.4, 0.6, 11.7), n=12, paint=ROOF, rings=3)
    k.cyl(2.3, 2.1, 6.6, (-6.4, 0.6, 0), n=12, paint=W, rings=2, jitter=0.04)
    for i in range(9):
        a = i / 9 * math.tau
        if i in (5, 6): continue
        k.box((1.3, 0.6, 0.6 + (i * 7 % 5) * 0.55), (-6.4 + math.cos(a) * 1.75, 0.6 + math.sin(a) * 1.75, 6.5), rot=(0, 0, math.degrees(a) + 90), paint=W, jitter=0.12)
    for z in (3.4, 7.2): k.box((0.45, 0.3, 1.4), (6.4, -1.55 + z * 0.02, z), paint=HOLE)
    k.box((0.45, 0.3, 1.4), (-6.4, -1.6, 3.4), paint=HOLE)
    # (Curtain walls, falling away.)
    for s, hs in ((1, (4.8, 4.2, 2.4)), (-1, (4.4, 2.6, 1.2))):
        for i, h in enumerate(hs): k.box((1.9, 1.3, h), (s * (9.0 + i * 1.7), 0.9, 0), paint=W, jitter=0.09)
    # (The spire that fell, rubble, ivy.)
    k.cyl(1.7, 0.1, 3.6, (-8.6, -2.6, 0.9), rot=(98, 0, -58), n=10, paint=ROOF, rings=2)
    for i in range(12): k.rock(0.35 + k.r.random() * 0.5, (-9.5 + k.r.random() * 6.0, -2.0 - k.r.random() * 2.6, 0), scale=(1.2, 1, 0.7), paint=W, rough=0.14)
    for x, z, h in ((-4.2, 0, 4.2), (4.0, 0, 3.0), (7.6, 0, 5.0)): k.box((1.0, 0.25, h), (x, -1.78 if abs(x) < 5 else -1.3, z), paint=IVY, taper=0.35, jitter=0.18)
    k.export(OUT)


def thunderbluff():
    """Thunder Bluff's mesa: a tall banded table of red-brown rock with the tribe's painted tents on top, a hide-sailed
    windmill and a carved totem, a rope bridge to a second, lower rise, and the wooden lift down its face."""
    k = Kit('lm_thunder_bluff', seed=1202)
    R = Paint('#9a6a44', top='#c08a5a', dark=0.42, blotch=0.35, var='#84583a', freq=0.6, refine=False)
    RB = Paint('#7a4e34', top='#96643f', dark=0.5, blotch=0.35, freq=0.6, refine=False)
    GRASS = Paint('#66743a', top='#7c8a46', dark=0.8, blotch=0.3, smooth=True)
    BLUE = Paint('#2f6a8a', top='#4a8aa8', dark=0.6, blotch=0.25); OCHRE = Paint('#c0702a', top='#d88a3a', dark=0.6, blotch=0.25)
    H, L = 9.0, 6.0
    mesa(k, -1.8, 1.6, 5.4, H, R, RB, n=13, seed=1)
    k.cyl(5.0, 4.7, 0.25, (-1.8, 1.6, H - 0.08), n=13, paint=GRASS)
    mesa(k, 7.4, 1.8, 2.9, L, RB, R, n=10, seed=2)
    k.cyl(2.7, 2.5, 0.22, (7.4, 1.8, L - 0.05), n=10, paint=GRASS)
    tent(k, -4.2, 2.2, H, 1.7, 3.4, BLUE); tent(k, -0.6, 3.6, H, 1.9, 3.9, OCHRE); tent(k, 7.6, 2.2, L, 1.5, 3.0, BLUE)
    # (The windmill: a pole frame with four hide sails.)
    for s in (-1, 1): k.tube([(1.4 + s * 0.8, 0.2, H), (1.4, 0.2, H + 4.2)], 0.13, WOOD_D, n=5)
    k.cyl(0.25, 0.22, 0.7, (1.4, 0.3, H + 4.2), rot=(90, 0, 0), n=8, paint=WOOD_D)
    for i in range(4):
        st = k.mark()
        k.box((0.12, 0.1, 2.5), (0, 0, 0), paint=WOOD)
        k.plane((0.8, 1.7), (0.42, 0, 1.5), rot=(90, 0, 0), paint=CANVAS if i % 2 else RED, sub=1, sag=0.08)
        k.group(st, (1.4, -0.45, H + 4.2), (0, i * 90 + 25, 0))
    # (A totem at the edge: a winged beast over two faces.)
    for i, p in enumerate((WOOD_D, OCHRE, WOOD_D, BLUE)): k.cyl(0.42, 0.38, 0.75, (-3.0, -1.8, H + i * 0.75), n=8, paint=p)
    k.box((2.2, 0.16, 0.6), (-3.0, -1.8, H + 2.5), paint=RED, taper=0.6)
    k.cyl(0.16, 0.0, 0.6, (-3.0, -2.1, H + 2.5), rot=(80, 0, 0), n=6, paint=BRASS)
    # (The rope bridge.)
    for i in range(8):
        t = (i + 0.5) / 8; z = H + (L - H) * t - math.sin(math.pi * t) * 0.7 + 0.15
        k.box((0.32, 1.1, 0.08), (3.0 + 2.0 * t, 1.7, z), rot=(0, 50, 0), paint=WOOD)
    for s in (-1, 1):
        k.tube([(3.0 + 2.0 * t, 1.7 + s * 0.55, H + (L - H) * t - math.sin(math.pi * t) * 0.7 + 1.0) for t in (0, 0.33, 0.66, 1)], 0.05, WOOD_D, n=4)
        k.cyl(0.1, 0.1, 1.3, (2.9, 1.7 + s * 0.55, H), n=5, paint=WOOD_D); k.cyl(0.1, 0.1, 1.3, (5.1, 1.7 + s * 0.55, L), n=5, paint=WOOD_D)
    # (The lift: a frame up the face, a platform on ropes, its beam out over the drop.)
    for s in (-1, 1):
        k.cyl(0.2, 0.17, H + 2.4, (-0.4 + s * 1.3, -5.0, 0), n=6, paint=WOOD_D)
        k.box((0.18, 2.6, 0.18), (-0.4 + s * 1.3, -4.0, H + 1.7), paint=WOOD)
        k.box((0.05, 0.05, H + 2.0 - 2.6), (-0.4 + s * 0.8, -5.0, 2.6), paint=HIDE_D)
        k.box((0.3, 0.3, 1.2), (-0.4 + s * 1.3, -5.0, H + 2.4), paint=RED, taper=0.2)
    k.box((3.4, 0.24, 0.24), (-0.4, -5.0, H + 2.0), paint=WOOD)
    k.cyl(0.4, 0.4, 0.3, (-0.4, -4.85, H + 2.1), rot=(90, 0, 0), n=10, paint=WOOD_D)
    k.box((2.2, 1.9, 0.18), (-0.4, -5.0, 2.4), paint=WOOD)
    k.box((2.8, 1.8, 0.16), (-0.4, -4.3, H - 0.1), paint=WOOD)
    k.export(OUT)


def orgrimmar():
    """Orgrimmar's gate: red cliffs closing on a great gate of iron-bound logs, a spiked round tower either side, their
    roofs swept to tusks, war banners down them, bonfires burning before it."""
    k = Kit('lm_orgrimmar_gate', seed=1203)
    R = Paint('#a4583a', top='#c67a50', dark=0.42, blotch=0.35, var='#8a4830', freq=0.55, refine=False)
    ROOF = Paint('#7a2a1c', top='#a03c28', dark=0.45, blotch=0.3)
    LOGP = Paint('#5e4028', top='#7e5a3a', dark=0.45, blotch=0.4)
    for s in (-1, 1):
        for i, (x, h, r) in enumerate(((8.4, 9.5, 2.8), (11.4, 7.6, 2.4), (6.0, 11.5, 2.4))):
            k.rock(r, (s * x, 2.2 + (i == 2) * 1.6, 0), scale=(1.0, 0.9, h / r / 1.1), paint=R, rough=0.3, sink=0.4, sub=2)
        # (Tower: a leaning drum of logs under a horned roof, a lookout's opening.)
        k.cyl(1.75, 1.45, 7.0, (s * 4.4, 0, 0), n=11, paint=LOGP, rings=2)
        for z in (1.2, 4.0, 6.6): k.cyl(1.82 - z * 0.03, 1.82 - z * 0.03, 0.3, (s * 4.4, 0, z), n=11, paint=IRON)
        k.box((1.0, 0.3, 0.9), (s * 4.4, -1.42, 5.2), paint=HOLE)
        k.cyl(2.35, 0.4, 2.4, (s * 4.4, 0, 7.0), n=11, paint=ROOF, rings=2)
        for i in range(6):
            a = i / 6 * math.tau + 0.3; c, q = math.cos(a), math.sin(a)
            k.tube([(s * 4.4 + c * 2.1, q * 2.1, 7.1), (s * 4.4 + c * 3.0, q * 3.0, 7.4), (s * 4.4 + c * 3.2, q * 3.2, 8.3)], [0.22, 0.15, 0.02], BONE, n=5)
        k.cyl(0.24, 0.0, 1.8, (s * 4.4, 0, 9.2), n=6, paint=IRON)
        k.plane((1.3, 3.4), (s * 4.4, -1.95, 3.0), rot=(90, 0, 0), paint=RED, sub=3, jitter=0.06)
        k.box((1.6, 0.14, 0.18), (s * 4.4, -1.95, 4.7), paint=WOOD_D)
        k.cyl(0.8, 1.05, 0.8, (s * 4.4, -4.0, 0), n=9, paint=IRON)
        k.cyl(0.75, 0.0, 1.5, (s * 4.4, -4.0, 0.7), n=7, paint=FIRE)
        # (Palisade beyond the towers.)
        for i in range(4): k.cyl(0.32, 0.05, 4.6 + (i % 2) * 0.6, (s * (6.4 + i * 0.62), -0.4, 0), n=6, paint=LOGP)
    # (The gate: logs, iron bands and studs, the lintel over it with a row of tusks and a horned skull.)
    for i in range(9): k.cyl(0.36, 0.34, 5.6 - abs(i - 4) * 0.08, (-2.72 + i * 0.68, 0.1, 0), n=7, paint=WOOD_D)
    for z in (0.9, 2.8, 4.6):
        k.box((6.0, 0.2, 0.42), (0, -0.32, z), paint=IRON)
        for i in range(6): k.cyl(0.16, 0.0, 0.5, (-2.5 + i, -0.4, z + 0.2), rot=(90, 0, 0), n=5, paint=IRON)
    k.box((0.12, 0.3, 5.4), (0, -0.3, 0), paint=HOLE)
    k.box((7.6, 1.4, 1.0), (0, 0, 5.8), paint=LOGP, bevel=0.08)
    k.box((7.8, 1.5, 0.22), (0, 0, 6.8), paint=IRON)
    for i in range(7): k.cyl(0.2, 0.0, 1.3, (-3 + i, -0.3, 7.0), n=6, paint=BONE if i % 2 else IRON)
    k.ball(0.85, (0, -0.95, 6.2), scale=(1, 0.7, 1.05), paint=BONE, sub=2)
    k.box((0.8, 0.5, 0.7), (0, -1.1, 5.2), paint=BONE, taper=1.3)
    for s in (-1, 1):
        k.ball(0.2, (s * 0.32, -1.5, 6.2), paint=HOLE)
        k.tube([(s * 0.7, -0.9, 6.5), (s * 1.7, -1.1, 6.7), (s * 2.1, -1.2, 7.6)], [0.28, 0.2, 0.03], BONE, n=6)
    k.export(OUT)


def darkportal():
    """The Dark Portal: a broad flight of steps up to a towering black stone frame, a hooded, sword-bearing figure carved
    into either jamb, a coiled serpent over the lintel, and the green rift churning inside."""
    k = Kit('lm_dark_portal', seed=1204)
    S = Paint('#54504c', top='#7a746c', dark=0.42, blotch=0.35, var='#4a4640', freq=0.6)
    D = Paint('#34302e', top='#54504a', dark=0.5, blotch=0.35)
    # (The rift, in rings from its bright heart out: a lens with arms turning into it.)
    for i, (w, h, c, g) in enumerate(((5.4, 7.6, '#0e3a1c', 0.35), (4.2, 6.2, '#1c6a2a', 0.5), (2.9, 4.6, '#3aa83c', 0.6), (1.5, 2.6, '#a0f080', 0.7))):
        k.ball(0.5, (0, 0.55 - i * 0.12, 5.4), scale=(w, 0.12, h), paint=Paint(c, dark=1.0, glow=(c, g), smooth=True), sub=2)
    k.box((5.6, 0.2, 8.0), (0, 0.8, 1.5), paint=Paint('#0a1c10', dark=0.8, glow=('#0c3014', 0.4)))
    for i in range(3):
        pts = [(math.cos(a + i * 2.09) * (0.5 + a * 0.55), 0.05, 5.4 + math.sin(a + i * 2.09) * (0.6 + a * 0.78)) for a in (0, 0.7, 1.4, 2.1, 2.8, 3.5)]
        k.tube(pts, [0.02, 0.1, 0.14, 0.12, 0.08, 0.02], Paint('#c8ffb0', dark=1.0, glow=('#90ff70', 0.6)), n=5)
    for i in range(5): k.box((12.6 - i * 1.0, 6.4 - i * 1.05, 0.32), (0, 0.2 + i * 0.35, i * 0.3), paint=D if i % 2 else S, bevel=0.03)
    for s in (-1, 1):
        k.box((2.6, 2.6, 9.6), (s * 4.0, 0.8, 1.4), paint=S, bevel=0.08, taper=0.94)
        k.box((3.0, 3.0, 0.7), (s * 4.0, 0.8, 1.4), paint=D, bevel=0.05); k.box((2.9, 2.9, 0.5), (s * 4.0, 0.8, 10.6), paint=D, bevel=0.05)
        # (The hooded figure: robe, shoulders, hood, the sword held point down before it.)
        k.cyl(1.0, 0.72, 4.8, (s * 4.0, -0.75, 2.0), n=9, paint=D, rings=2)
        k.ball(0.95, (s * 4.0, -0.75, 6.9), scale=(1.15, 0.7, 0.55), paint=D, sub=2)
        k.cyl(0.62, 0.12, 1.6, (s * 4.0, -0.8, 7.2), n=8, paint=S)
        k.ball(0.34, (s * 4.0, -1.22, 7.55), scale=(1, 0.5, 1.2), paint=HOLE)
        for q in (-1, 1): k.ball(0.07, (s * 4.0 + q * 0.13, -1.42, 7.62), paint=Paint('#ff5a20', dark=1.0, glow=('#ff4010', 0.8)))
        k.box((0.34, 0.14, 3.8), (s * 4.0, -1.85, 2.2), paint=S)
        k.box((1.3, 0.2, 0.22), (s * 4.0, -1.85, 6.0), paint=S); k.cyl(0.1, 0.1, 0.8, (s * 4.0, -1.85, 6.2), n=6, paint=D)
        k.cyl(0.6, 0.85, 0.7, (s * 6.6, -2.4, 0.3), n=8, paint=IRON); k.cyl(0.55, 0.0, 1.2, (s * 6.6, -2.4, 0.9), n=6, paint=FIRE)
        for i in range(3): k.box((0.6, 0.6, 1.8 - i * 0.4), (s * (5.8 + i * 0.7), 1.4, 0), rot=(0, s * 14, 0), paint=D, taper=0.2)
    k.box((11.4, 2.8, 1.5), (0, 0.8, 11.0), paint=S, bevel=0.1)
    k.box((12.2, 3.0, 0.4), (0, 0.8, 12.5), paint=D, bevel=0.05)
    pts = [(-5 + i * 0.8, -0.75 - 0.18 * math.cos(i * 1.2), 11.75 + 0.4 * math.sin(i * 1.2)) for i in range(13)]
    k.tube(pts, [0.06] + [0.28] * 10 + [0.32, 0.36], JADE, n=7)
    k.ball(0.55, (5.0, -1.0, 11.9), scale=(1.3, 0.9, 0.7), paint=JADE, sub=2)
    for i in range(5): k.cyl(0.26, 0.0, 1.3 + (i == 2) * 0.8, (-4 + i * 2, 0.8, 12.9), n=5, paint=D)
    k.export(OUT)


def dam():
    """The Stonewrought Dam: a bowed wall of dwarven masonry shouldered into the cliffs, great buttresses with a bearded
    face on the middle one, three sluices pouring into the pool below, a parapet with lamps and a gatehouse on top."""
    k = Kit('lm_stonewrought_dam', seed=1205)
    S = Paint('#837a6e', top='#aaa092', dark=0.42, blotch=0.32, var='#706a62', freq=0.6)
    SD = Paint('#5c564e', top='#7c746a', dark=0.5, blotch=0.32)
    ROCKR = Paint('#6e6a62', top='#8e8a80', dark=0.45, blotch=0.4, var='#5e6a4a', freq=0.5, refine=False)
    W = Paint('#4a9ab8', dark=1.0, blotch=0.2, glow=('#2a6a8a', 0.25)); FOAM = Paint('#d8ecf4', dark=1.0, blotch=0.25, smooth=True)
    H = 8.6
    Y = lambda x: 2.6 - (1 - (x / 10) ** 2) * 2.0  # (bowed toward the pool)
    for i in range(10):
        x = -9 + i * 2.0; a = math.degrees(math.atan(0.04 * x))
        k.box((2.15, 2.6, H), (x, Y(x) + 0.6, 0), rot=(0, 0, a), paint=S, taper=0.98)
        k.box((2.2, 3.1, 0.45), (x, Y(x) + 0.6, H), rot=(0, 0, a), paint=SD)
        k.box((2.15, 0.35, 0.8), (x, Y(x) - 0.75, H + 0.45), rot=(0, 0, a), paint=S)
        k.box((2.2, 0.3, 0.4), (x, Y(x) - 0.85, 5.4), rot=(0, 0, a), paint=SD)
    for x in (-7.0, -3.5, 0, 3.5, 7.0):  # (buttresses, brass-capped, a lamp on each)
        w = 1.9 if x == 0 else 1.2
        k.box((w, 1.9, H + 1.2), (x, Y(x) - 1.2, 0), paint=SD, taper=0.8, bevel=0.05)
        k.box((w * 0.95, 1.7, 0.3), (x, Y(x) - 1.2, H + 1.2), paint=BRASS)
        if x: k.cyl(0.24, 0.24, 0.55, (x, Y(x) - 1.2, H + 1.5), n=6, paint=LAMP)
    y = Y(0) - 2.0  # (the face: brow, nose, cheeks, a plaited beard)
    k.box((2.6, 0.7, 2.4), (0, y, 5.2), paint=S, bevel=0.12); k.box((2.7, 0.5, 0.5), (0, y - 0.3, 6.9), paint=BRASS)
    k.box((0.5, 0.6, 1.0), (0, y - 0.45, 5.9), paint=S, taper=0.7)
    for s in (-1, 1): k.box((0.55, 0.12, 0.28), (s * 0.7, y - 0.4, 6.45), paint=HOLE)
    for i in range(5): k.box((0.5, 0.6, 2.6 - abs(i - 2) * 0.6), (-1.0 + i * 0.5, y - 0.15, 3.0 + abs(i - 2) * 0.55), paint=SD, bevel=0.06)
    for x in (-5.25, 5.25, 1.75):  # (sluices)
        yy = Y(x) - 0.75
        k.cyl(0.95, 0.95, 0.6, (x, yy + 0.2, 4.0), rot=(90, 0, 0), n=12, paint=BRASS); k.cyl(0.72, 0.72, 0.66, (x, yy + 0.2, 4.0), rot=(90, 0, 0), n=12, paint=HOLE)
        k.tube([(x, yy, 3.8), (x, yy - 0.9, 3.4), (x, yy - 1.4, 1.8), (x, yy - 1.6, 0.1)], [0.5, 0.55, 0.62, 0.75], W, n=7, flat=(1, 0.5))
        for i in range(4): k.ball(0.5, (x + (i - 1.5) * 0.45, yy - 1.7 - (i % 2) * 0.35, 0.05), scale=(1, 1, 0.5), paint=FOAM)
    bm = k.disc(1.0, (0, 0, 0), n=20, paint=W)
    for v in bm.verts: v.co.x *= 8.4; v.co.y = -2.8 + v.co.y * 2.7; v.co.z = 0.08
    for i in range(15):
        a = math.pi * (1.0 + i / 14); k.rock(0.55 + k.r.random() * 0.35, (math.cos(a) * 8.6, -2.8 + math.sin(a) * 2.9, 0), scale=(1.3, 1, 0.7), paint=ROCKR)
    for s in (-1, 1):  # (the cliffs it's built into, the gatehouse at one end)
        for x, yy, r, h in ((11.0, 2.2, 2.6, 9.6), (12.0, -0.2, 1.9, 6.2), (10.0, 4.6, 2.4, 8.0)): k.rock(r, (s * x, yy, 0), scale=(1, 1, h / r / 1.1), paint=ROCKR, sub=2, sink=0.4)
    k.box((2.6, 2.6, 2.8), (-8.2, 2.9, H + 0.4), paint=S, bevel=0.06); k.cyl(2.1, 0.3, 1.5, (-8.2, 2.9, H + 3.2), rot=(0, 0, 45), n=4, paint=Paint('#3a5a6a', top='#5a8090', dark=0.5, blotch=0.3))
    k.box((0.9, 0.2, 1.7), (-8.2, 1.55, H + 0.45), paint=WOOD_D)
    k.export(OUT)


def thandol():
    """The Thandol Span: a great dwarven bridge on tall piers over a gorge, its middle blown away, planks laid across the
    gap, a carved gatehouse arch at each end, broken stone below in the water."""
    k = Kit('lm_thandol_span', seed=1206)
    S = Paint('#7c7468', top='#a89e8e', dark=0.42, blotch=0.35, var='#6a6a58', freq=0.6)
    SD = Paint('#58524a', top='#787064', dark=0.5, blotch=0.35)
    R = Paint('#5e5a52', top='#7e7a6c', dark=0.5, blotch=0.4, var='#56643e', freq=0.5, refine=False)
    W = Paint('#2c6a86', dark=1.0, blotch=0.2, glow=('#1c4a62', 0.25))
    Z = 4.4
    bm = k.disc(1.0, (0, 0, 0), n=20, paint=W)
    for v in bm.verts: v.co.x *= 8.0; v.co.y *= 4.0; v.co.z = 0.07
    for i in range(22):
        a = i / 22 * math.tau; k.rock(0.6 + k.r.random() * 0.5, (math.cos(a) * 8.0, math.sin(a) * 4.2, 0), scale=(1.3, 1, 0.8), paint=R)
    for s in (-1, 1):
        k.box((3.4, 5.0, Z), (s * 10.0, 0, 0), paint=SD, bevel=0.08, taper=0.94)
        k.box((1.7, 4.2, Z), (s * 5.2, 0, 0), paint=S, taper=0.86, bevel=0.06); k.box((2.2, 4.8, 0.8), (s * 5.2, 0, 0), paint=SD, bevel=0.05)
        for i in range(7):  # (the arch between bank and pier, and what's left of the next, springing over the gap)
            a = math.pi * (i + 0.5) / 7; k.box((0.85, 3.8, 0.5), (s * 7.6 + math.cos(a) * 1.55, 0, Z - 2.1 + math.sin(a) * 1.55), rot=(0, 90 - math.degrees(a), 0), paint=SD)
        for i in range(3):
            a = math.pi * (i + 0.5) / 9; k.box((1.0, 3.8, 0.6), (s * (1.9 + math.cos(a) * 2.4), 0, Z - 2.6 + math.sin(a) * 2.4), rot=(0, s * (90 - math.degrees(a)), 0), paint=SD)
        L = 7.4 if s > 0 else 8.0
        k.box((L, 4.2, 0.7), (s * (11.6 - L / 2), 0, Z), paint=S, jitter=0.03)
        for q in (-1, 1):
            k.box((L - 0.4, 0.4, 0.9), (s * (11.6 - L / 2), q * 1.95, Z + 0.7), paint=S)
            for i in range(4): k.box((0.55, 0.6, 1.4), (s * (5.2 + i * 1.9), q * 1.95, Z + 0.7), paint=SD, bevel=0.04)
            k.box((0.9, 0.9, 4.4), (s * 9.6, q * 1.95, Z + 0.7), paint=S, bevel=0.05)
            k.cyl(0.22, 0.22, 0.5, (s * 5.2, q * 1.95, Z + 2.1), n=6, paint=LAMP)
        k.box((1.2, 5.2, 1.2), (s * 9.6, 0, Z + 5.1), paint=SD, bevel=0.08); k.box((1.35, 2.0, 0.9), (s * 9.6, 0, Z + 6.3), paint=S, taper=0.6)
        k.box((1.4, 1.4, 0.3), (s * 9.6, 0, Z + 5.5), paint=BRASS)
        for i in range(4): k.box((0.7 + k.r.random() * 0.5, 0.9, 0.6), (s * (3.6 - k.r.random() * 0.5), -1.5 + i, Z + 0.05), rot=(0, 0, k.r.random() * 40), paint=S, jitter=0.12)
    for q in (-0.35, 0.3): k.box((8.0, 0.42, 0.14), (0, q, Z + 0.72), rot=(0, 0, q * 5), paint=WOOD)
    for x, y in ((-1.6, -1.2), (0.4, 0.8), (1.6, -1.9), (-0.2, -2.4), (-2.2, 1.4)): k.box((1.5, 1.2, 0.9), (x, y, -0.1), rot=(k.r.random() * 24, k.r.random() * 24, k.r.random() * 90), paint=S, jitter=0.1)
    k.export(OUT)


def greymane():
    """The Greymane Wall: a sheer grey curtain higher than anything round it, stepped buttresses, a deep arch shut by a
    spiked iron gate, narrow lancets, a dark battlement with tattered banners and lanterns."""
    k = Kit('lm_greymane_wall', seed=1207)
    S = Paint('#6a6e76', top='#92969c', dark=0.38, blotch=0.32, var='#5a625c', freq=0.55)
    SD = Paint('#44484f', top='#62666e', dark=0.5, blotch=0.32)
    BAN = Paint('#26303e', top='#3a4658', dark=0.5, blotch=0.3)
    H = 10.0
    for s in (-1, 1):
        k.box((8.6, 2.8, H), (s * 8.2, 0.4, 0), paint=S, taper=0.985)
        k.box((9.0, 3.4, 1.2), (s * 8.2, 0.4, 0), paint=SD, bevel=0.08)
        k.box((2.2, 3.8, H + 2.4), (s * 3.5, 0.2, 0), paint=S, bevel=0.08, taper=0.93)
        k.box((2.4, 4.0, 0.5), (s * 3.5, 0.2, H + 2.4), paint=SD); crenels(k, s * 3.5 - 0.8, s * 3.5 + 0.8, -1.4, H + 2.9, S, step=0.8, size=(0.5, 0.6, 0.8))
        k.cyl(1.35, 0.05, 3.0, (s * 3.5, 0.5, H + 2.9), rot=(0, 0, 45), n=4, paint=SD)
        for x in (6.6, 9.4, 12.0):  # (stepped buttresses)
            k.box((1.1, 1.8, 6.6), (s * x, -1.6, 0), paint=SD, taper=0.85); k.box((0.9, 1.1, 2.4), (s * x, -1.35, 6.4), paint=S, taper=0.6)
        for x in (8.0, 10.7): k.box((0.4, 0.2, 2.2), (s * x, -1.05, 5.6), paint=HOLE)
        k.box((8.6, 3.3, 0.5), (s * 8.2, 0.4, H), paint=SD); crenels(k, s * 4.9, s * 12.2, -1.0, H + 0.5, S, step=1.2, size=(0.75, 0.6, 1.0))
        k.plane((1.2, 4.2), (s * 3.5, -1.85, 7.0), rot=(90, 0, 0), paint=BAN, sub=3, jitter=0.08); k.box((1.5, 0.12, 0.16), (s * 3.5, -1.85, 9.1), paint=IRON)
        k.cyl(0.24, 0.3, 0.7, (s * 2.35, -2.0, 3.6), n=6, paint=LAMP); k.box((0.1, 0.9, 0.1), (s * 2.35, -1.7, 4.4), paint=IRON)
    k.box((5.0, 2.8, H - 5.6 + 1.0), (0, 0.4, 5.6), paint=S); k.box((5.0, 3.2, 0.5), (0, 0.4, H + 1.0), paint=SD); crenels(k, -2, 2, -1.0, H + 1.5, S, step=1.0, size=(0.6, 0.6, 0.9))
    doorway(k, 0, 0.0, 4.6, 3.6)
    arch(k, 0, -1.1, 3.6, 2.1, 0.9, 0.7, SD, n=11)
    for i in range(8):
        x = -1.93 + i * 0.55; k.box((0.13, 0.13, 3.4 + math.sqrt(max(0, 2.2 ** 2 - x * x))), (x, -0.6, 0.25), paint=IRON); k.cyl(0.13, 0.0, 0.3, (x, -0.6, 0.27), rot=(180, 0, 0), n=4, paint=IRON)
    for z in (1.0, 2.2, 3.4, 4.6): k.box((4.1 if z < 4 else 3.4, 0.16, 0.13), (0, -0.62, z), paint=IRON)
    for i in range(3): k.box((5.4 + i * 0.6, 0.8, 0.45 - i * 0.15), (0, -1.6 - i * 0.7, 0), paint=SD, bevel=0.03)
    for i in range(8): k.rock(0.35 + k.r.random() * 0.4, (k.r.uniform(5, 12) * (1 if i % 2 else -1), -2.8 - k.r.random(), 0), scale=(1.2, 1, 0.7), paint=S, rough=0.15)
    k.export(OUT)


def darnassus():
    """Darnassus's gate: two old trees grown together over a pale marble arch, violet leaves, a sweeping plum roof with
    upturned tips, a crescent moon at its peak, violet lanterns, steps between two still pools."""
    k = Kit('lm_darnassus_gate', seed=1208)
    BARK = Paint('#5a4a5a', top='#7a6878', dark=0.45, blotch=0.4, var='#4a3e52', freq=0.8)
    LEAF = Paint('#6a3a9a', top='#a068cc', dark=0.5, blotch=0.4, var='#4e2e84', smooth=True)
    ROOF = Paint('#4a2e5e', top='#74508e', dark=0.45, blotch=0.3)
    POOL = Paint('#7ab8e8', dark=1.0, blotch=0.15, glow=('#4a88c8', 0.4)); LANT = Paint('#c8a0ff', dark=1.0, glow=('#a070ff', 0.6))
    for s in (-1, 1):
        k.tube([(s * 6.2, 1.6, -0.2), (s * 6.4, 1.4, 3.0), (s * 5.6, 1.2, 6.4), (s * 3.6, 1.2, 9.2), (s * 0.6, 1.2, 10.8)], [1.7, 1.25, 1.05, 0.8, 0.4], BARK, n=9)
        k.tube([(s * 6.2, 1.3, 5.0), (s * 7.8, 1.0, 7.0), (s * 8.8, 0.8, 9.2)], [0.75, 0.55, 0.3], BARK, n=7)
        for i in range(5):
            a = math.pi * (0.1 + i * 0.42) * s + (math.pi if s < 0 else 0)
            k.tube([(s * 6.2, 1.6, 1.4), (s * 6.2 + math.cos(a) * 1.9, 1.6 + math.sin(a) * 1.7, 0.5), (s * 6.2 + math.cos(a) * 3.2, 1.6 + math.sin(a) * 2.7, -0.1)], [0.6, 0.4, 0.12], BARK, n=6)
        for x, y, z, r in ((8.8, 0.8, 10.2, 2.5), (5.4, 2.2, 11.0, 2.6), (2.4, 1.8, 12.4, 2.4), (7.2, 2.8, 8.6, 1.8)): k.ball(r, (s * x, y, z), scale=(1.15, 1, 0.62), paint=LEAF, sub=2, jitter=0.5)
        # (Marble: a fluted pair of columns, the roof's swept wing.)
        for x in (2.7, 3.9): 
            k.cyl(0.5, 0.5, 0.4, (s * x, -0.6, 0.6), n=10, paint=MOON_D); k.cyl(0.36, 0.3, 4.6, (s * x, -0.6, 1.0), n=10, paint=MOON); k.cyl(0.32, 0.52, 0.4, (s * x, -0.6, 5.6), n=10, paint=MOON_D)
        k.tube([(0, -0.5, 8.4), (s * 2.0, -0.5, 7.6), (s * 4.0, -0.5, 6.7), (s * 5.4, -0.5, 6.9), (s * 6.0, -0.5, 7.6)], [1.5, 1.45, 1.25, 0.7, 0.06], ROOF, n=6, flat=(1, 0.35))
        k.cyl(0.05, 0.05, 1.1, (s * 5.3, -0.9, 5.7), n=4, paint=MOON_TRIM); k.ball(0.32, (s * 5.3, -0.9, 5.4), scale=(1, 1, 1.3), paint=LANT)
        bm = k.disc(1.0, (0, 0, 0), n=14, paint=POOL)
        for v in bm.verts: v.co.x = s * 5.0 + v.co.x * 1.7; v.co.y = -3.6 + v.co.y * 1.3; v.co.z = 0.32
        for i in range(12):
            a = i / 12 * math.tau; k.box((0.95, 0.4, 0.42), (s * 5.0 + math.cos(a) * 1.8, -3.6 + math.sin(a) * 1.4, 0), rot=(0, 0, math.degrees(a) + 90), paint=MOON)
    k.box((9.6, 1.5, 0.7), (0, -0.6, 6.0), paint=MOON, bevel=0.06)
    k.box((9.0, 3.0, 0.6), (0, -0.4, 0), paint=MOON_D, bevel=0.05)
    for i in range(3): k.box((4.8 - i * 0.4, 0.7, 0.45 - i * 0.15), (0, -2.2 - i * 0.65, 0), paint=MOON, bevel=0.03)
    arch(k, 0, -0.6, 3.7, 2.0, 1.1, 0.4, MOON_TRIM, n=11)
    k.tube([(math.cos(a) * 1.0, -1.0, 9.9 + math.sin(a) * 1.0) for a in (math.radians(120 + i * 30) for i in range(11))], [0.02, 0.1, 0.18, 0.24, 0.27, 0.28, 0.27, 0.24, 0.18, 0.1, 0.02], MOON, n=6)
    k.export(OUT)


def gnomeregan():
    """Gnomeregan's way in: a snow-shouldered rock face with a huge toothed vault door rolled half aside, brass pipes and
    a chimney, a dial, warning lamps, and the green sludge seeping out across the threshold."""
    k = Kit('lm_gnomeregan_gate', seed=1209)
    R = Paint('#62666c', top='#84888e', dark=0.45, blotch=0.4, var='#545a64', freq=0.5, refine=False)
    ST = Paint('#6e747c', top='#98a0a8', dark=0.45, blotch=0.35, var='#7a5e48', freq=1.2)
    STD = Paint('#40464e', top='#5c636c', dark=0.5, blotch=0.35)
    OOZE = Paint('#6ad038', dark=1.0, blotch=0.25, glow=('#4ab020', 0.55)); WARN = Paint('#ff5030', dark=1.0, glow=('#ff3010', 0.8))
    YEL = Paint('#d0a030', top='#e8bc48', dark=0.55, blotch=0.35)
    for x, y, r, h in ((-8, 3.4, 3.2, 7), (-4.4, 4.6, 3.4, 9.6), (0, 5.2, 3.6, 11.2), (4.6, 4.6, 3.4, 9.0), (8.2, 3.2, 3.1, 6.4)):
        k.rock(r, (x, y, 0), scale=(1.1, 0.9, h / r / 1.1), paint=R, sub=2, rough=0.24, sink=0.4); k.ball(r * 0.6, (x, y - 0.1, h * 0.93), scale=(1.4, 1.2, 0.42), paint=SNOW, sub=2, jitter=0.25)
    k.box((9.4, 3.0, 7.4), (0, 2.0, 0), paint=STD, bevel=0.15); k.box((9.8, 3.2, 0.5), (0, 2.0, 7.3), paint=ST, bevel=0.05)
    # (The round way in: a riveted ring, black within, the cog of a door rolled to one side on its rail.)
    c = (-0.6, 3.1)
    k.cyl(3.0, 3.0, 0.7, (c[0], 0.75, c[1] + 0.1), rot=(90, 0, 0), n=20, paint=ST); k.cyl(2.45, 2.45, 0.8, (c[0], 0.75, c[1] + 0.1), rot=(90, 0, 0), n=20, paint=HOLE)
    for i in range(12): a = i / 12 * math.tau; k.ball(0.14, (c[0] + math.cos(a) * 2.72, 0.03, c[1] + 0.1 + math.sin(a) * 2.72), paint=BRASS)
    d = (3.1, 2.95)
    k.cyl(2.35, 2.35, 0.6, (d[0], -0.05, d[1]), rot=(90, 0, 0), n=20, paint=ST)
    for i in range(12):
        a = i / 12 * math.tau; k.box((0.62, 0.55, 0.62), (d[0] + math.cos(a) * 2.25, -0.35, d[1] + math.sin(a) * 2.25), rot=(0, 90 - math.degrees(a), 0), paint=ST, taper=0.7)
    k.cyl(1.5, 1.5, 0.2, (d[0], -0.6, d[1]), rot=(90, 0, 0), n=18, paint=YEL); k.cyl(1.2, 1.2, 0.24, (d[0], -0.62, d[1]), rot=(90, 0, 0), n=18, paint=STD); k.cyl(0.45, 0.35, 0.5, (d[0], -0.7, d[1]), rot=(90, 0, 0), n=10, paint=BRASS)
    for i in range(3): k.box((0.2, 0.16, 2.5), (d[0] - math.sin(math.radians(i * 60)) * 1.25, -0.85, d[1] - math.cos(math.radians(i * 60)) * 1.25), rot=(0, i * 60, 0), paint=BRASS)
    k.box((10.6, 0.9, 0.3), (0.4, -0.4, 0), paint=IRON)
    # (Pipes, a chimney, a dial, lamps.)
    for x, z in ((-4.3, 0), (-3.8, 0)): k.tube([(x, 0.1, z), (x, 0.1, 6.0), (x + 0.6, 0.1, 6.7), (x + 3.0, 0.1, 6.7)], 0.2, BRASS, n=7)
    k.cyl(0.6, 0.5, 4.2, (-3.4, 2.2, 7.6), n=10, paint=BRASS); k.cyl(0.75, 0.75, 0.4, (-3.4, 2.2, 11.4), n=10, paint=STD)
    k.cyl(0.8, 0.8, 0.3, (-0.6, 0.55, 6.75), rot=(90, 0, 0), n=14, paint=BRASS); k.cyl(0.62, 0.62, 0.34, (-0.6, 0.55, 6.75), rot=(90, 0, 0), n=14, paint=CANVAS); k.box((0.1, 0.08, 0.55), (-0.6, 0.16, 6.75), rot=(0, 50, 0), paint=RED)
    for x in (-4.6, 4.6): k.cyl(0.3, 0.3, 0.2, (x, 0.9, 7.8), n=8, paint=IRON); k.ball(0.32, (x, 0.9, 8.15), paint=WARN)
    # (The sludge, and what's been left outside.)
    for x, y, a, b in ((-0.8, -0.8, 1.7, 1.2), (-1.6, -2.4, 1.9, 1.1), (0.2, -3.2, 1.2, 0.8)):
        bm = k.disc(1.0, (0, 0, 0), n=14, paint=OOZE)
        for v in bm.verts: v.co.x = x + v.co.x * a; v.co.y = y + v.co.y * b; v.co.z = 0.32 if y > -1 else 0.08 - x * 0.01
    for x, y in ((-5.2, -1.6), (-5.7, -2.4), (5.8, -1.6)): k.cyl(0.42, 0.42, 1.0, (x, y, 0), n=10, paint=YEL); k.cyl(0.44, 0.44, 0.1, (x, y, 0.45), n=10, paint=STD); k.cyl(0.34, 0.34, 0.04, (x, y, 1.0), n=10, paint=OOZE)
    k.export(OUT)


def zulgurub():
    """Zul'Gurub's gate: a stepped wall of mossy stone climbing to a huge tusked mask, its open mouth the way in, a snake
    pillar either side, steps up to it, braziers, skulls on stakes, vines hanging down it all."""
    k = Kit('lm_zulgurub_gate', seed=1210)
    MASK = Paint('#8a8258', top='#b4aa78', dark=0.42, blotch=0.4, var='#5e7244', freq=0.8); TEAL = Paint('#2a7a78', top='#46a09a', dark=0.45, blotch=0.35); EYE = Paint('#ffb030', dark=1.0, glow=('#ff8a10', 0.8))
    for s in (-1, 1):
        for i, (w, h) in enumerate(((9.0, 3.2), (7.4, 6.0), (5.4, 8.6))):
            k.box((w, 4.6 - i * 0.8, 3.2), (s * (2.4 + w / 2), 1.6 + i * 0.3, h - 3.2), paint=TIER if i % 2 == 0 else TIER_D, taper=0.97, bevel=0.08); k.box((w + 0.3, 5.0 - i * 0.8, 0.4), (s * (2.4 + w / 2), 1.6 + i * 0.3, h - 0.2), paint=TROLL_D)
        # (The snake pillar: a column with the serpent wound up it, its head reared over the steps.)
        k.cyl(0.85, 0.7, 6.4, (s * 5.0, -2.2, 0), n=10, paint=MASK, rings=2); k.cyl(1.1, 1.1, 0.5, (s * 5.0, -2.2, 0), n=10, paint=TROLL_D); k.cyl(0.8, 1.1, 0.5, (s * 5.0, -2.2, 6.4), n=10, paint=TROLL_D)
        pts = [(s * 5.0 + math.cos(t * 1.1) * 0.95, -2.2 + math.sin(t * 1.1) * 0.95, 0.5 + t * 0.42) for t in range(15)] + [(s * 5.0, -2.8, 7.4), (s * 4.9, -3.4, 7.5)]
        k.tube(pts, [0.08] + [0.26] * 14 + [0.32, 0.4], TEAL, n=6); k.ball(0.5, (s * 4.85, -3.7, 7.45), scale=(0.9, 1.3, 0.6), paint=TEAL, sub=2)
        for q in (-1, 1): k.ball(0.1, (s * 4.85 + q * 0.3, -4.0, 7.65), paint=EYE)
        k.cyl(0.55, 0.8, 0.8, (s * 3.1, -4.4, 0), n=8, paint=TROLL_D); k.cyl(0.55, 0.0, 1.3, (s * 3.1, -4.4, 0.7), n=6, paint=FIRE)
        for x, y, h in ((7.0, -3.0, 2.6), (8.2, -2.2, 2.1)): k.cyl(0.08, 0.06, h, (s * x, y, 0), n=5, paint=WOOD_D); k.ball(0.32, (s * x, y, h + 0.15), scale=(0.9, 1, 1.05), paint=BONE, sub=2)
        for x, z, l in ((3.4, 8.2, 3.2), (6.6, 8.0, 2.2), (8.6, 5.4, 2.6), (10.4, 2.8, 1.8)): k.box((0.7, 0.2, l), (s * x, -0.72 if z > 7 else -0.75, z - l), paint=IVY, taper=1.5, jitter=0.15)
    # (The mask over the gate: brow, eyes, hooked nose, tusks, feathers in a fan.)
    k.box((5.6, 2.6, 5.4), (0, 1.0, 5.0), paint=MASK, bevel=0.2, taper=0.86); doorway(k, 0, -0.45, 3.6, 3.4); k.box((5.0, 2.2, 1.0), (0, 1.0, 4.9), paint=TROLL_D)
    for s in (-1, 1):
        k.box((2.3, 0.9, 0.65), (s * 1.25, -0.55, 9.0), rot=(0, s * 14, 0), paint=TEAL, bevel=0.08); k.ball(0.42, (s * 1.2, -0.35, 8.45), scale=(1.3, 0.7, 0.75), paint=EYE)
        k.tube([(s * 1.5, -0.4, 6.0), (s * 2.3, -1.5, 5.6), (s * 2.6, -2.2, 6.6), (s * 2.3, -2.4, 7.9)], [0.5, 0.42, 0.26, 0.03], BONE, n=7)
        k.box((1.1, 0.5, 1.4), (s * 1.7, -0.45, 6.6), paint=MASK, bevel=0.1)
    k.box((1.0, 1.4, 2.4), (0, -0.7, 6.6), paint=MASK, taper=0.55, bevel=0.08)
    for i in range(6): k.cyl(0.2, 0.0, 0.8, (-1.4 + i * 0.56, -0.7, 5.3), rot=(180, 0, 0), n=5, paint=BONE)
    for i in range(7):
        a = math.radians((i - 3) * 20); k.box((0.75, 0.18, 2.8 - abs(i - 3) * 0.25), (math.sin(a) * 2.0, 0.6, 9.4 + math.cos(a) * 0.6), rot=(0, math.degrees(a), 0), paint=(RED, TEAL, BRASS)[i % 3], taper=0.35)
    for i in range(5): k.box((5.6 + i * 0.7, 0.9, 0.3 * (5 - i)), (0, -1.0 - i * 0.75, 0), paint=TIER if i % 2 else TROLL_D, bevel=0.04)
    k.export(OUT)


PIECES = {'lordaeron': lordaeron, 'thunderbluff': thunderbluff, 'orgrimmar': orgrimmar, 'darkportal': darkportal, 'dam': dam,
          'thandol': thandol, 'greymane': greymane, 'darnassus': darnassus, 'gnomeregan': gnomeregan, 'zulgurub': zulgurub}
def build(pieces):
    which = ARGS[1:]
    for name, fn in pieces.items():
        if not which or name in which: fn()


if __name__ == '__main__': build(PIECES)
