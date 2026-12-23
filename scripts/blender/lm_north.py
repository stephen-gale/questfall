# Northrend's sights and the buildings of its peoples, for the places that had only a stand-in (Steve 2026-12-23: "As accurate
# to the original as our others"). Our own designs in the game's look, WoW's shapes; each piece's front toward -Y.
#
#   (each from the wiki's pictures of the place: the census is mobs/landmarks-northrend/reference-brief.md on the models branch)
#
#   python scripts/blender/lm_north.py <out dir> [names...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from propkit import Kit, Paint
from lm_census import (WOOD, WOOD_D, HIDE, HIDE_D, BONE, IRON, FIRE, IVY, MOSS, at, crenels)
from lm_famous import OUT, HOLE, BRASS, SNOW, arch, doorway, torch, build

GOLD = Paint('#b08434', top='#e8bc58', dark=0.5, blotch=0.2)
ICE = Paint('#5aa8d8', top='#c8ecff', dark=0.55, blotch=0.25, glow=('#2a78c0', 0.35))
SARON = Paint('#23272e', top='#4a525e', dark=0.45, blotch=0.3, freq=0.8)       # (saronite: near black, blue on its edges)
SARON_L = Paint('#3a424e', top='#66707e', dark=0.45, blotch=0.3)
COLD = Paint('#7fe0ff', glow=('#40c8ff', 1.4), refine=False)
PLAGUE = Paint('#8aff5a', glow=('#50e020', 1.3), refine=False)
VIOLET = Paint('#c07cff', top='#e8c8ff', glow=('#8a3cf0', 0.9), refine=False)
TITAN = Paint('#8a7e6a', top='#b8aa90', dark=0.42, blotch=0.3, var='#74705e', freq=0.6)
TITAN_D = Paint('#5e574a', top='#80765f', dark=0.5, blotch=0.3)


def ring(n, r, a0=0.0, a1=360.0):
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * (i + 0.5) / n); yield a, math.cos(a) * r, math.sin(a) * r


def drifts(k, n, r0, r1, seed=0):
    for i, (a, x, y) in enumerate(ring(n, 1.0, 15, 345)):
        d = r0 + (r1 - r0) * k.r.random(); s = 0.7 + k.r.random() * 0.9
        k.ball(s, (math.cos(a) * d, math.sin(a) * d, 0), scale=(1.4, 1.1, 0.3), paint=SNOW, sub=1, jitter=0.06)


def spike(k, p, d, L, w, paint, n=5, rings=2):
    """A spine from p along d, tapering to a point."""
    x, y, z = d; l = math.sqrt(x * x + y * y + z * z); d = (x / l, y / l, z / l)
    k.tube([(p[0] + d[0] * L * t, p[1] + d[1] * L * t, p[2] + d[2] * L * t) for t in (0, 0.5, 1)], [w, w * 0.6, 0.02], paint, n=n)


def nexus():
    """The Nexus: broken drums of dark blue stone cut with lit runes, stacked in the air on a white-violet beam over a crag of
    indigo crystal, two great curled shards about its head."""
    k = Kit('lm_nexus', seed=1301)
    ST = Paint('#2c3a6a', top='#5a70b0', dark=0.4, blotch=0.35, var='#243058', freq=0.7); CR = Paint('#2e4aa0', top='#6a94e8', dark=0.4, blotch=0.3, glow=('#1c3cb0', 0.25))
    RUNE = Paint('#8ae8ff', glow=('#48c8ff', 1.3), refine=False); BEAM = Paint('#e8d8ff', glow=('#b888ff', 1.5), refine=False)
    for i in range(15):   # (the crag: blades of crystal leaning out from the beam's foot)
        a = math.radians(i * 24 + 8); f = 0.55 + 0.45 * (i * 7 % 5) / 4
        if math.sin(a) < -0.9: continue
        spike(k, (math.cos(a) * 3.2, math.sin(a) * 3.0, 0), (math.cos(a) * 0.55, math.sin(a) * 0.5, 1), 5.6 * f, 1.05, CR, n=5)
        if i % 2: spike(k, (math.cos(a) * 5.4, math.sin(a) * 5.0, 0), (math.cos(a) * 0.7, math.sin(a) * 0.7, 1), 3.0 * f, 0.7, CR, n=4)
    k.cyl(1.0, 0.75, 6.4, (0, 0, 0), n=10, paint=BEAM); k.cyl(0.5, 0.4, 8.6, (0, 0, 6.4), n=8, paint=BEAM)
    for z, r, h, gap in ((5.4, 3.5, 1.7, 2), (7.9, 3.9, 1.6, 7), (10.3, 3.2, 1.5, 4), (12.4, 2.2, 1.3, 10)):  # (the drums: each a ring with a piece gone, teeth under it)
        n = 12
        for i, (a, x, y) in enumerate(ring(n, r - 0.45)):
            if i in (gap, (gap + 1) % n): continue
            L = math.tau * r / n * 1.02; d = math.degrees(a) + 90
            k.box((L, 0.95, h), (x, y, z), rot=(0, 0, d), paint=ST, taper=0.95, bevel=0.05); k.box((L * 1.05, 1.15, 0.24), (x, y, z + h), rot=(0, 0, d), paint=ST)
            k.box((L * 0.62, 0.1, 0.2), (math.cos(a) * (r + 0.02), math.sin(a) * (r + 0.02), z + h * 0.62), rot=(0, 0, d), paint=RUNE)
            if i % 2: k.box((0.16, 0.1, h * 0.42), (math.cos(a) * (r + 0.02), math.sin(a) * (r + 0.02), z + h * 0.16), rot=(0, 0, d), paint=RUNE)
            k.cyl(0.03, 0.5, 1.0 + (i * 5 % 3) * 0.45, (x, y, z - 0.95 - (i * 5 % 3) * 0.45), n=4, paint=ST)
    for s in (-1, 1):   # (the curled shards about its head)
        k.tube([(s * 3.4, 0.3, 10.6), (s * 5.0, 0.3, 12.2), (s * 5.2, 0.2, 14.4), (s * 3.9, 0, 16.0), (s * 2.6, 0, 16.2)], [0.35, 1.25, 1.35, 0.9, 0.05], ST, n=6, flat=(1, 0.45))
        k.tube([(s * 4.6, -0.42, 12.4), (s * 4.8, -0.42, 14.2), (s * 3.9, -0.4, 15.4)], 0.1, RUNE, n=4)
    k.ball(0.8, (0, 0, 15.2), scale=(1, 1, 1.4), paint=BEAM, sub=1)
    for i, (a, x, y) in enumerate(ring(7, 5.4)): k.rock(0.55, (x, y, 6.6 + (i * 5 % 4) * 1.5), paint=ST, rough=0.25)
    k.export(OUT)


def utgarde():
    """Utgarde Keep: a dark stepped tower crowned by two great horns, fire down its slit; its foot a row of columns with
    carved skulls between them; spiked shoulders, chained bridge."""
    k = Kit('lm_utgarde', seed=1302)
    R = Paint('#5e564c', top='#8a8070', dark=0.4, blotch=0.35, var='#4e5048', freq=0.6); RD = Paint('#3e3a36', top='#5c564e', dark=0.45, blotch=0.35)
    CARV = Paint('#6e665a', top='#9a907e', dark=0.4, blotch=0.3); CLIFF = Paint('#5a5850', top='#7e7c6e', dark=0.42, blotch=0.35, freq=0.6)
    for x, y, r, h in ((-7.4, 4.0, 3.2, 6.0), (7.4, 4.0, 3.4, 7.0)): k.cyl(r, r * 0.4, h, (x, y, 0), n=8, paint=CLIFF, rings=4, jitter=0.45)
    k.box((10.4, 5.4, 5.2), (0, 2.2, 0), paint=R, taper=0.95, bevel=0.08); k.box((10.8, 5.8, 0.5), (0, 2.2, 5.0), paint=RD, bevel=0.04)
    k.box((7.8, 4.6, 3.0), (0, 2.4, 5.4), paint=R, taper=0.88, bevel=0.07); k.box((5.6, 3.8, 5.0), (0, 2.5, 8.2), paint=R, taper=0.88, bevel=0.06)
    for x in (-4.9, -1.75, 1.75, 4.9):   # (columns, flaring at head and foot)
        k.box((1.1, 1.1, 5.3), (x, -0.9, 0), paint=CARV, taper=0.82, bevel=0.07); k.box((1.35, 1.35, 0.5), (x, -0.9, 0), paint=RD); k.box((1.45, 1.4, 0.55), (x, -0.9, 5.0), paint=RD, taper=1.1)
    for s in (-1, 1):
        x = s * 3.35   # (a skull carved between the columns, horned)
        k.ball(1.15, (x, -0.75, 3.2), scale=(0.95, 0.75, 1.15), paint=CARV, sub=2); k.box((1.35, 0.9, 1.0), (x, -1.0, 1.25), paint=CARV, taper=1.25, bevel=0.06)
        for e in (-1, 1): k.ball(0.33, (x + e * 0.44, -1.5, 3.2), scale=(1, 0.5, 1.1), paint=HOLE, sub=1); spike(k, (x + e * 0.8, -0.9, 4.2), (e * 0.5, -0.3, 1), 1.3, 0.24, CARV)
        k.cyl(0.17, 0.02, 0.42, (x, -1.62, 2.4), n=3, paint=HOLE)
        for t in range(4): k.box((0.2, 0.18, 0.42), (x - 0.42 + t * 0.28, -1.46, 1.6), paint=BONE, taper=0.7)
        for z, w in ((5.6, 4.6), (7.2, 3.8), (9.0, 2.9), (10.6, 2.7), (12.0, 2.5)): spike(k, (s * w, 0.6, z), (s * 0.75, -0.2, 1), 1.7, 0.36, RD)
        k.box((1.7, 2.8, 3.2), (s * 1.55, 2.5, 13.0), paint=R, taper=0.72); k.tube([(s * 1.7, 2.3, 15.6), (s * 2.3, 2.2, 17.2), (s * 2.2, 2.0, 18.8), (s * 1.8, 1.9, 19.8)], [0.85, 0.6, 0.32, 0.03], RD, n=5)
        k.tube([(s * 1.2, -0.9, 4.4), (s * 1.35, -3.0, 2.3), (s * 1.45, -5.0, 0.35)], 0.09, IRON, n=5); torch(k, s * 2.1, -3.2, h=1.8)
    k.box((1.3, 0.5, 6.4), (0, 0.5, 6.4), paint=HOLE); k.box((0.42, 0.3, 5.6), (0, 0.18, 6.8), paint=FIRE); k.ball(0.55, (0, 1.6, 13.6), scale=(1, 1, 1.6), paint=FIRE, sub=1)
    for z in (6.6, 8.9, 11.2): k.box((1.9, 0.5, 0.34), (0, 0.22, z), paint=RD)
    doorway(k, 0, -0.75, 1.9, 2.3); arch(k, 0, -0.9, 2.3, 0.95, 0.6, 0.42, RD, n=9)
    for t in range(4): k.box((0.12, 0.1, 3.0), (-0.66 + t * 0.44, -0.86, 0.2), paint=IRON)
    for t in range(6): k.box((2.6, 0.6, 0.18), (0, -1.6 - t * 0.66, 0.12), paint=WOOD if t % 2 else WOOD_D, jitter=0.02)
    k.export(OUT)


def wyrmrest():
    """Wyrmrest Temple: round tiers of pale stone stacked to a needle, each with its ring of arches, balconies for the dragons
    to land on, snow and icicles along every ledge and gold light within."""
    k = Kit('lm_wyrmrest', seed=1303)
    W = Paint('#8c8698', top='#bcb8c8', dark=0.42, blotch=0.3, var='#7a7890', freq=0.6); WD = Paint('#5e5a6c', top='#827e92', dark=0.5, blotch=0.3)
    LIT = Paint('#ffc860', glow=('#ffa030', 1.0), refine=False)
    k.cyl(7.2, 6.8, 0.6, (0, 0, 0), n=20, paint=WD); k.cyl(6.6, 6.3, 0.5, (0, 0, 0.55), n=20, paint=W)
    z = 1.0
    for j, (r, h, n) in enumerate(((5.2, 4.2, 10), (4.0, 3.4, 8), (3.0, 2.8, 8), (2.1, 2.3, 6), (1.35, 1.9, 6))):
        k.cyl(r, r * 0.94, h, (0, 0, z), n=20, paint=W, rings=2)
        for i in range(n):
            a = -90 + i * 360 / n; c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); w = 0.62 * r / n * 5 * 0.62
            st = k.mark(); k.box((w * 2, 0.22, h * 0.45), (0, 0, 0), paint=LIT); k.cyl(w, w, 0.22, (0, 0.11, h * 0.45), rot=(90, 0, 0), n=10, paint=LIT)
            arch(k, 0, -0.06, h * 0.45, w, 0.3, w * 0.35, WD, n=7)
            for e in (-1, 1): k.box((w * 0.35, 0.32, h * 0.46), (e * w * 1.17, -0.06, 0), paint=WD)
            k.group(st, (c * r * 0.97, s * r * 0.97, z + h * 0.1), (0, 0, a + 90))
        zt = z + h; k.cyl(r * 0.98, r * 1.17, 0.35, (0, 0, zt - 0.35), n=20, paint=WD); k.cyl(r * 1.17, r * 1.17, 0.22, (0, 0, zt), n=20, paint=W)
        k.cyl(r * 1.14, r * 0.92, 0.2, (0, 0, zt + 0.2), n=20, paint=SNOW)
        for i, (a, x, y) in enumerate(ring(14, r * 1.15)):
            if i % 3: k.cyl(0.02, 0.1, 0.5 + (i * 7 % 5) * 0.12, (x, y, zt - 0.4 - (i * 7 % 5) * 0.1), n=4, paint=ICE)
        if j in (1, 2):  # (a dragons' ledge out to a side)
            s = 1 if j == 1 else -1; k.box((2.8, 1.9, 0.3), (s * (r + 1.4), 0, zt), paint=W, bevel=0.04); k.box((2.4, 1.5, 0.12), (s * (r + 1.5), 0, zt + 0.3), paint=SNOW)
            spike(k, (s * (r + 0.6), 0, zt), (s * 0.6, 0, -1), 1.7, 0.4, WD)
        z = zt + 0.35
    k.cyl(1.3, 0.05, 2.9, (0, 0, z), n=12, paint=WD, rings=2); k.ball(0.3, (0, 0, z + 2.9), paint=GOLD, sub=1)
    for i in range(4): k.box((3.6 - i * 0.3, 0.8, 1.05 - i * 0.26), (0, -5.6 - i * 0.7, 0), paint=W, bevel=0.03)
    for s in (-1, 1):  # (dragon-headed posts at the stair)
        k.box((0.8, 0.8, 1.5), (s * 2.5, -7.4, 0), paint=WD, taper=0.8); k.tube([(s * 2.5, -7.3, 1.4), (s * 2.5, -7.2, 2.4), (s * 2.5, -7.8, 2.9), (s * 2.5, -8.4, 2.6)], [0.32, 0.26, 0.26, 0.08], GOLD, n=6)
        for e in (-1, 1): spike(k, (s * 2.5 + e * 0.14, -7.5, 2.95), (e * 0.4, 0.8, 0.6), 0.6, 0.09, GOLD)
    drifts(k, 8, 6.8, 8.4); k.export(OUT)


def naxxramas():
    """Naxxramas over Dragonblight: a squat blue-grey ziggurat afloat, sloped sides banded in bronze, a skull on its face with
    green slime pouring from its mouth to the ground, claw-like corners below and a spired crown."""
    k = Kit('lm_naxxramas', seed=1304)
    N = Paint('#4c5a72', top='#7a8ca8', dark=0.42, blotch=0.35, var='#44506a', freq=0.6); ND = Paint('#343c4c', top='#525e74', dark=0.45, blotch=0.35)
    BZ = Paint('#7a6a4a', top='#a8946a', dark=0.45, blotch=0.3); SK = Paint('#a09c88', top='#d0ccb4', dark=0.42, blotch=0.3); B = 5.4
    SLIME = Paint('#74f02a', glow=('#48d010', 1.0), refine=False)
    k.box((12.6, 10.6, 1.3), (0, 0.6, B), paint=ND, taper=0.98, bevel=0.1)
    z, w, d = B + 1.2, 12.0, 10.0
    for i, h in enumerate((1.7, 1.6, 1.5, 1.3)):   # (sloped tiers, bronze between)
        k.box((w, d, h), (0, 0.6, z), paint=N, taper=0.84, bevel=0.06); w *= 0.84; d *= 0.84; z += h; k.box((w + 0.35, d + 0.35, 0.28), (0, 0.6, z - 0.1), paint=BZ, bevel=0.03); w *= 0.95; d *= 0.95
        for sx in (-1, 1):
            for sy in (-1, 1): spike(k, (sx * w * 0.5, 0.6 + sy * d * 0.5, z), (sx * 0.4, sy * 0.35, 1), 1.9 - i * 0.15, 0.36, ND, n=4)
    k.cyl(1.7, 0.1, 3.4, (0, 0.6, z), rot=(0, 0, 45), n=4, paint=N, rings=2)
    for x in range(-4, 5):   # (dark slits along the lower tiers)
        if abs(x) > 1: k.box((0.55, 0.3, 0.8), (x * 1.2, 0.6 - 5.0, B + 1.6), rot=(-16, 0, 0), paint=HOLE)
    for sx in (-1, 1):
        for sy in (-1, 1):   # (its corners: blunt claws hanging)
            k.box((3.0, 2.8, 2.2), (sx * 5.3, 0.6 + sy * 4.4, B - 0.7), paint=ND, taper=1.05, bevel=0.1); spike(k, (sx * 5.6, 0.6 + sy * 4.7, B - 0.5), (sx * 0.2, sy * 0.2, -1), 1.6, 0.7, ND, n=4)
            k.box((3.15, 2.95, 0.3), (sx * 5.3, 0.6 + sy * 4.4, B + 0.5), paint=BZ)
    # The skull, its mouth open over the slime
    y = -4.1; k.ball(1.6, (0, y, B + 2.9), scale=(1.05, 0.75, 1.0), paint=SK, sub=2); k.box((1.9, 1.0, 0.9), (0, y - 0.5, B + 1.3), paint=SK, taper=1.15, bevel=0.06)
    for e in (-1, 1): k.ball(0.45, (e * 0.62, y - 1.05, B + 2.95), scale=(1.1, 0.5, 0.95), paint=HOLE, sub=1); k.ball(0.15, (e * 0.62, y - 1.28, B + 2.95), paint=SLIME, sub=1); k.box((0.35, 0.8, 1.1), (e * 0.95, y - 0.6, B + 0.35), paint=SK)
    k.cyl(0.24, 0.02, 0.55, (0, y - 1.15, B + 2.0), n=3, paint=HOLE)
    for t in range(5): k.box((0.24, 0.2, 0.45), (-0.62 + t * 0.31, y - 1.0, B + 1.1), paint=BONE, taper=0.8)
    k.tube([(0, y - 0.7, B + 1.0), (0, y - 1.3, B - 0.2), (0, y - 1.5, 2.4), (0, y - 1.5, 0.05)], [0.6, 0.75, 0.6, 0.85], SLIME, n=8, flat=(1, 0.6))
    for i in range(4): k.tube([((i - 1.5) * 0.45, y - 1.25, B), ((i - 1.5) * 0.6, y - 1.6, 2.6 + (i % 2))], [0.22, 0.03], SLIME, n=5)
    k.disc(2.3, (0, y - 1.3, 0.07), n=18, paint=SLIME)
    for i, (a, x, yy) in enumerate(ring(10, 5.6, 0, 360)):
        if not (abs(x) < 3 and yy < 0): k.rock(0.55 + (i * 5 % 4) * 0.22, (x, yy, 0), paint=ND, rough=0.22)
    k.export(OUT)


def ulduar():
    """Ulduar: storey on storey of dark titan stone trimmed in dull gold, a great middle tower between two lesser ones, tall
    round-headed windows lit sea-green, colonnaded steps, clinging snow."""
    k = Kit('lm_ulduar', seed=1305)
    S = Paint('#4e4a5c', top='#787288', dark=0.42, blotch=0.3, var='#46485a', freq=0.6); SD = Paint('#363444', top='#524e62', dark=0.45, blotch=0.3); GD = Paint('#8a7044', top='#bc9c62', dark=0.5, blotch=0.25)
    LIT = Paint('#6affd0', glow=('#28e8b0', 1.0), refine=False)
    def tower(x, y, w, tiers, z=0.0):
        for i, h in enumerate(tiers):
            k.box((w, w * 0.9, h), (x, y, z), paint=S, taper=0.97, bevel=0.06); f = y - w * 0.45
            k.box((w + 0.5, w * 0.9 + 0.5, 0.34), (x, y, z + h - 0.1), paint=GD, bevel=0.04); k.box((w + 0.75, w * 0.9 + 0.75, 0.3), (x, y, z + h + 0.2), paint=SD, bevel=0.03); k.box((w + 0.55, w * 0.9 + 0.55, 0.1), (x, y, z + h + 0.49), paint=SNOW)
            for s in (-1, 1): k.box((w * 0.13, 0.3, h * 0.96), (x + s * w * 0.4, f - 0.08, z), paint=SD, bevel=0.03)
            ww = w * 0.17; k.box((ww, 0.24, h * 0.5), (x, f - 0.02, z + h * 0.2), paint=LIT); k.cyl(ww / 2, ww / 2, 0.24, (x, f + 0.1, z + h * 0.7), rot=(90, 0, 0), n=10, paint=LIT); k.box((ww * 1.9, 0.16, 0.2), (x, f - 0.06, z + h * 0.14), paint=GD)
            z += h + 0.5; w *= 0.8
        k.cyl(w * 0.55, w * 0.5, 0.9, (x, y, z), n=10, paint=S); k.cyl(w * 0.66, w * 0.2, 0.8, (x, y, z + 0.9), n=10, paint=GD)
    tower(0, 2.4, 6.0, (6.0, 4.4, 3.4)); tower(-6.4, 1.6, 4.0, (5.0, 3.8)); tower(6.4, 1.6, 4.0, (5.0, 3.8))
    for s in (-1, 1):   # (the wings, low and colonnaded)
        k.box((4.4, 3.2, 2.6), (s * 10.0, 1.8, 0), paint=S, bevel=0.05); k.box((4.8, 3.6, 0.4), (s * 10.0, 1.8, 2.6), paint=GD, bevel=0.04); k.box((4.6, 3.4, 0.1), (s * 10.0, 1.8, 3.0), paint=SNOW)
        for i in range(3): x = s * (8.7 + i * 1.3); k.cyl(0.24, 0.2, 2.4, (x, -0.1, 0), n=8, paint=SD); k.box((0.5, 0.16, 1.2), (x + s * 0.62, 0.16, 0.7), paint=LIT if i == 1 else HOLE)
        k.box((0.9, 0.9, 1.0), (s * 2.6, -3.8, 0), paint=SD, bevel=0.04); k.ball(0.42, (s * 2.6, -3.8, 1.4), paint=Paint('#fff0c0', glow=('#ffd880', 1.2), refine=False), sub=1)
    k.box((4.6, 1.6, 4.2), (0, -0.9, 0), paint=SD, bevel=0.06); k.box((5.0, 1.9, 0.4), (0, -0.9, 4.2), paint=GD, bevel=0.04); doorway(k, 0, -1.74, 1.8, 2.2); arch(k, 0, -1.8, 2.2, 0.9, 0.4, 0.4, GD, n=9)
    for i in range(5): k.box((5.6 - i * 0.3, 0.6, 1.0 - i * 0.2), (0, -2.0 - i * 0.55, 0), paint=S, bevel=0.02)
    drifts(k, 6, 9.0, 10.5); k.export(OUT)


def icecrown():
    """Icecrown Citadel: a black saronite spire of blades on blades, a skull-browed gate at its foot with cold fire in it,
    chains, and the blue light of the Frozen Throne at its peak."""
    k = Kit('lm_icecrown', seed=1306)
    for w, h, z in ((8.6, 3.6, 0), (7.0, 3.6, 3.4), (5.2, 3.8, 6.8), (3.5, 3.8, 10.4)):   # (the spire: tiers of black plate, each crowned with blades)
        k.cyl(w * 0.6, w * 0.5, h, (0, 1.4, z), rot=(0, 0, 22.5), n=8, paint=SARON, rings=2)
        k.cyl(w * 0.66, w * 0.6, 0.4, (0, 1.4, z + h - 0.35), rot=(0, 0, 22.5), n=8, paint=SARON_L)
        for i, (a, x, y) in enumerate(ring(8, w * 0.6)):
            spike(k, (x, 1.4 + y, z + h * 0.55), (math.cos(a) * 0.5, math.sin(a) * 0.5, 1), 2.5 + (i % 2) * 0.9, 0.42, SARON_L if i % 2 else SARON, n=4)
            if i % 2 == 0: k.box((0.34, 0.2, h * 0.4), (math.cos(a) * w * 0.55, 1.4 + math.sin(a) * w * 0.55, z + h * 0.25), rot=(0, 0, math.degrees(a) + 90), paint=COLD)
    for i, (a, x, y) in enumerate(ring(4, 1.3)): spike(k, (x, 1.4 + y, 13.6), (math.cos(a) * 0.12, math.sin(a) * 0.12, 1), 4.6, 0.55, SARON, n=4)
    k.ball(0.7, (0, 1.4, 15.0), scale=(1, 1, 1.6), paint=COLD, sub=1)
    # The gate: a horned skull over the way in
    k.box((6.4, 2.4, 4.6), (0, -3.2, 0), paint=SARON, taper=0.86, bevel=0.08); doorway(k, 0, -4.5, 2.4, 2.2); k.box((2.0, 0.1, 2.2), (0, -4.52, 0), paint=Paint('#3aa8e0', dark=0.8, glow=('#2090d8', 0.8), refine=False))
    k.ball(1.25, (0, -4.3, 4.9), scale=(1.1, 0.8, 1.0), paint=SARON_L, sub=2)
    for s in (-1, 1):
        k.ball(0.3, (s * 0.5, -5.2, 4.9), scale=(1.2, 0.5, 0.8), paint=COLD, sub=1); spike(k, (s * 1.1, -4.3, 5.3), (s * 1, -0.1, 0.9), 2.6, 0.42, SARON, n=5)
        for t in range(2): k.box((0.3, 0.3, 0.8), (s * (0.25 + t * 0.45), -5.05, 3.7 - t * 0.02), paint=SARON_L, taper=0.4)
        for t in range(3): spike(k, (s * (3.5 + t * 1.8), -3.0 + t * 0.6, 0), (s * 0.35, -0.12, 1), 4.6 - t * 0.9, 0.62, SARON, n=4)
        k.tube([(s * 3.0, -2.6, 7.0), (s * 4.6, -4.0, 3.6), (s * 6.2, -5.0, 0.3)], 0.11, IRON, n=5)
        k.cyl(0.42, 0.55, 0.9, (s * 2.6, -6.0, 0), n=6, paint=SARON); k.cyl(0.36, 0.0, 1.0, (s * 2.6, -6.0, 0.9), n=6, paint=COLD)
    for i in range(3): k.box((3.6 - i * 0.3, 0.7, 0.5 - i * 0.15), (0, -5.0 - i * 0.65, 0), paint=SARON_L)
    for i, (a, x, y) in enumerate(ring(7, 7.0, 10, 170)): spike(k, (x, y, 0), (math.cos(a) * 0.3, math.sin(a) * 0.3, 1), 2.6 + (i % 3) * 0.7, 0.7, ICE)
    drifts(k, 8, 6.8, 8.6); k.export(OUT)


def drakaltar():
    """One of Zul'Drak's altars: a broad stepped terrace of weathered brown-grey stone with its stair up the middle, a tall tiered
    shrine tower on top, a snarling idol at the foot of the stair, braziers and snow on every step."""
    k = Kit('lm_drak_altar', seed=1307)
    T = Paint('#75695e', top='#a89a8a', dark=0.42, blotch=0.35, var='#66625e', freq=0.6); TD = Paint('#4c443e', top='#6e645a', dark=0.5, blotch=0.35)
    TEAL = Paint('#8a7c6c', top='#b6a896', dark=0.45, blotch=0.3); RED_ = Paint('#8a2e2a', top='#b04a3c', dark=0.55, blotch=0.2)
    z = 0
    for i, (w, d, h) in enumerate(((13.6, 9.2, 1.4), (10.8, 7.2, 1.3), (8.0, 5.4, 1.2))):
        k.box((w, d, h), (0, 1.2, z), paint=T, taper=0.97, bevel=0.06); k.box((w + 0.3, d + 0.3, 0.26), (0, 1.2, z + h - 0.26), paint=TD, bevel=0.03)
        k.box((w * 0.985, d * 0.98, 0.1), (0, 1.2, z + h), paint=SNOW)
        for x in range(-3, 4):
            if abs(x) > 0: k.box((w * 0.07, 0.16, h * 0.5), (x * w * 0.135, 1.2 - d / 2 - 0.02, z + 0.2), paint=TEAL if (x + i) % 2 else RED_)
        z += h
    for i in range(9): k.box((2.6, 0.6, z * (9 - i) / 9), (0, -1.55 - i * 0.5, 0), paint=TD if i % 2 else T)
    for s in (-1, 1): k.box((0.55, 4.9, z * 0.62), (s * 1.6, -3.5, 0), paint=TD, bevel=0.04)
    t = z
    for i, (w, h) in enumerate(((3.6, 2.7), (2.9, 1.9), (2.2, 1.7), (1.5, 1.4))):   # (the shrine: storey on storey under flared eaves)
        k.box((w, w, h), (0, 2.0, t), paint=T, taper=0.92, bevel=0.05); k.box((w + 0.9, w + 0.9, 0.3), (0, 2.0, t + h - 0.05), paint=TEAL, taper=0.85); k.box((w + 0.7, w + 0.7, 0.1), (0, 2.0, t + h + 0.25), paint=SNOW, taper=0.9)
        for sx in (-1, 1):
            for sy in (-1, 1): spike(k, (sx * (w / 2 + 0.35), 2.0 + sy * (w / 2 + 0.35), t + h + 0.05), (sx, sy, 0.9), 0.75, 0.2, T)
        k.box((w * 0.32, 0.12, h * 0.55), (0, 2.0 - w / 2 - 0.02, t + 0.1), paint=HOLE if i == 0 else FIRE); t += h + 0.2
    spike(k, (0, 2.0, t), (0, 0, 1), 1.6, 0.4, T)
    # The idol: a snarling cat-serpent's head on its plinth
    k.box((1.7, 1.5, 0.9), (0, -7.0, 0), paint=TD, bevel=0.05); k.box((1.35, 1.2, 1.2), (0, -7.0, 0.9), paint=T, bevel=0.12); k.box((1.0, 0.7, 0.5), (0, -7.7, 1.1), paint=T, bevel=0.08)
    for s in (-1, 1):
        k.ball(0.15, (s * 0.36, -7.62, 1.72), paint=FIRE, sub=1); spike(k, (s * 0.5, -6.8, 2.0), (s * 0.6, 0.3, 1), 0.8, 0.22, TEAL); k.cyl(0.02, 0.1, 0.4, (s * 0.3, -8.0, 0.85), n=4, paint=BONE)
        for y, zz in ((-4.6, 0), (1.2 - 7.2 / 2 + 0.6, 1.4 + 1.3)): x = s * (3.4 if y < -4 else 4.6); k.cyl(0.35, 0.6, 1.0, (x, y, zz), n=8, paint=TD); k.cyl(0.42, 0.0, 1.1, (x, y, zz + 0.95), n=6, paint=FIRE)
        k.box((0.8, 0.8, 3.0), (s * 6.0, -2.7, 0), paint=T, taper=0.8, bevel=0.04); k.box((1.1, 1.1, 0.3), (s * 6.0, -2.7, 3.0), paint=TEAL, taper=0.8)
    drifts(k, 6, 7.6, 8.8); k.export(OUT)


def crystaltree():
    """The crystal trees of the Unbound Thicket: a vast pale tree, violet light in its bark and its crown, shards and saplings
    of crystal about its roots."""
    k = Kit('lm_crystal_tree', seed=1308)
    BK = Paint('#8c7cb8', top='#d8ccf4', dark=0.5, blotch=0.3, var='#a890d8', glow=('#6a48c0', 0.2)); LF = Paint('#c89cf4', top='#f4e0ff', dark=0.7, blotch=0.3, var='#a878e8', glow=('#8a48e0', 0.35))
    k.tube([(0, 0, 0), (0.15, 0.1, 2.5), (-0.1, 0, 5.4), (0.1, 0.1, 8.4)], [1.7, 1.15, 0.95, 0.75], BK, n=10)
    for i, (a, x, y) in enumerate(ring(8, 1.0)):
        k.tube([(x * 0.8, y * 0.8, 1.6), (x * 1.9, y * 1.9, 0.55), (x * 3.6, y * 3.4, 0.12), (x * 4.6, y * 4.6, -0.1)], [0.6, 0.45, 0.25, 0.05], BK, n=6)
    for i, (a, x, y) in enumerate(ring(9, 1.0)):   # (branches out and up, a cloud of crystal leaves on each)
        L = 3.6 + (i * 5 % 4) * 0.45; z = 5.6 + (i % 3) * 1.0
        k.tube([(x * 0.4, y * 0.4, z), (x * L * 0.5, y * L * 0.5, z + 1.3), (x * L, y * L, z + 2.2)], [0.5, 0.3, 0.08], BK, n=6)
        k.ball(1.75, (x * L, y * L, z + 2.6), scale=(1.15, 1.15, 0.7), paint=LF, sub=2, jitter=0.24)
    for x, y, z, r in ((0, 0, 11.2, 2.7), (1.5, 0.8, 10.2, 1.9), (-1.6, -0.5, 10.3, 2.0)): k.ball(r, (x, y, z), scale=(1.1, 1.1, 0.72), paint=LF, sub=2, jitter=0.28)
    for i, (a, x, y) in enumerate(ring(11, 1.0, 110, 430)):
        d = 4.6 + (i * 7 % 5) * 0.45; spike(k, (x * d, y * d, 0), (x * 0.3, y * 0.3, 1), 1.1 + (i * 3 % 4) * 0.45, 0.32, VIOLET)
    for i, (a, x, y) in enumerate(ring(6, 1.0)):   # (chimes of crystal hung under the boughs)
        k.tube([(x * 3.0, y * 3.0, 8.0), (x * 3.0, y * 3.0, 6.0)], 0.03, BK, n=4); k.cyl(0.02, 0.2, 0.7, (x * 3.0, y * 3.0, 5.4), n=4, paint=VIOLET)
    k.export(OUT)


def pillar(name, rock, top, crystal, lit, seed):
    """One of Sholazar's pillars: a tall flat-headed column of split rock, jungle on its crown, crystals of its own colour
    breaking out down its sides, and over it a titan device hanging under a ring of light."""
    k = Kit(name, seed=seed); R = Paint(rock, top=top, dark=0.4, blotch=0.35, freq=0.5); CR = Paint(crystal, top=crystal, dark=0.5, glow=(lit, 0.4), refine=False); BZ = Paint('#6a5c48', top='#9a8a6c', dark=0.45)
    for i, (x, y, r, h) in enumerate(((0, 0.6, 2.5, 9.4), (-1.7, 0.2, 1.7, 8.6), (1.7, 0.3, 1.8, 8.8), (0.3, -1.2, 1.7, 8.2), (-1.1, 2.1, 1.7, 8.9), (1.2, 2.2, 1.7, 9.0), (-2.9, -0.7, 1.2, 4.8), (2.9, -0.6, 1.2, 5.6), (-0.9, -2.4, 1.0, 3.2), (1.7, -2.3, 1.0, 2.5))): k.cyl(r, r * 0.72, h, (x, y, 0), rot=(0, 0, i * 25), n=7, paint=R, rings=5, jitter=0.24)
    k.cyl(3.0, 2.7, 0.35, (0, 0.6, 8.7), n=11, paint=MOSS, jitter=0.2)
    for i, (a, x, y) in enumerate(ring(5, 1.9)):
        for j in range(4): b = j / 4 * math.tau + i; k.tube([(x, 0.6 + y, 9.0), (x + math.cos(b) * 0.5, 0.6 + y + math.sin(b) * 0.5, 9.7), (x + math.cos(b) * 1.0, 0.6 + y + math.sin(b) * 1.0, 9.4)], [0.07, 0.2, 0.02], IVY, n=4, flat=(1, 0.25))
    for i, (x, y, z, dx, dy) in enumerate(((-2.6, -1.4, 4.6, -0.7, -0.6), (1.2, -2.6, 5.8, 0.2, -1), (2.9, -1.4, 2.6, 0.7, -0.6), (-1.2, -3.2, 1.2, -0.3, -1), (3.5, -1.8, 0.1, 0.6, -0.3), (-3.8, -1.6, 0.1, -0.5, -0.4), (0.4, -3.6, 0.1, 0.1, -0.5), (-0.6, 0.2, 9.0, -0.2, -0.2))):
        for d, L in (((dx, dy, 0.8), 1.15), ((dx + 0.6, dy, 0.6), 0.8), ((dx - 0.5, dy, 0.9), 0.85)): spike(k, (x, y, z), d, L, 0.24, CR, n=5)
    z = 11.4   # (the device: a cage of bronze round a light, under a halo)
    k.cyl(0.05, 0.6, 0.7, (0, 0.6, z - 0.4), n=8, paint=BZ); k.cyl(0.62, 0.62, 0.3, (0, 0.6, z + 0.3), n=8, paint=GOLD); k.ball(0.42, (0, 0.6, z + 1.1), scale=(1, 1, 1.3), paint=COLD, sub=1); k.cyl(0.6, 0.4, 0.4, (0, 0.6, z + 1.9), n=8, paint=BZ)
    for a, x, y in ring(4, 0.62): k.tube([(x, 0.6 + y, z + 0.4), (x * 1.25, 0.6 + y * 1.25, z + 1.2), (x * 0.9, 0.6 + y * 0.9, z + 2.8)], [0.12, 0.12, 0.03], BZ, n=4)
    for r in (1.5, 2.3): k.tube([(math.cos(t / 20 * math.tau) * r, 0.6 + math.sin(t / 20 * math.tau) * r, z + 2.9 + (r - 1.5) * 0.3) for t in range(21)], 0.07, COLD, n=4, cap=False)
    k.export(OUT)
def pillarglimmer(): pillar('lm_pillar_glimmer', '#5c6068', '#868c94', '#f0f0ff', '#c0c8ff', 1321)
def pillarsun(): pillar('lm_pillar_sun', '#5a5c60', '#84888a', '#ffe040', '#ffb810', 1322)
def pillarmoss(): pillar('lm_pillar_moss', '#6a6258', '#948a78', '#60ff70', '#20d840', 1323)
def pillarsky(): pillar('lm_pillar_sky', '#8a6650', '#b88c6c', '#60c0ff', '#2890ff', 1324)


def lifeblood():
    """The Lifeblood Pillar: a crown of pointed crags broken open, blood-red crystal burning in the cleft, more of it cropping up
    through the red-brown rocks about its foot."""
    k = Kit('lm_lifeblood', seed=1325); R = Paint('#6a5c5a', top='#94827a', dark=0.4, blotch=0.35, var='#7a5a4e', freq=0.6); RB = Paint('#8a5e48', top='#b4866a', dark=0.45, blotch=0.3)
    RED_ = Paint('#ff3a60', top='#ff98b0', glow=('#e81840', 0.9), refine=False)
    for i, (x, y, r, h) in enumerate(((-2.0, 1.2, 1.9, 8.8), (2.0, 1.4, 1.9, 10.0), (0.2, 3.0, 2.1, 7.4), (-3.7, 1.8, 1.5, 6.0), (3.8, 2.0, 1.5, 5.6), (-2.6, -0.8, 1.2, 4.4), (2.4, -0.7, 1.2, 3.8), (-0.4, -1.0, 1.3, 2.4))): k.cyl(r, r * 0.16, h, (x, y, 0), rot=(0, 0, i * 31), n=7, paint=R, rings=5, jitter=0.28)
    for x, y, dx, L in ((0, 0.6, 0, 4.0), (-0.7, 0.5, -0.4, 3.0), (0.8, 0.5, 0.35, 3.2), (-0.3, -0.1, -0.15, 2.3), (0.5, -0.1, 0.3, 2.0)): k.tube([(x, y, 2.6), (x + dx * L * 0.35, y, 2.6 + L * 0.4), (x + dx * L, y, 2.6 + L)], [0.35, 0.55, 0.03], RED_, n=5)
    for i, (a, x, y) in enumerate(ring(9, 5.2, -70, 250)):
        k.rock(1.0 + (i % 3) * 0.3, (x, y, 0), scale=(1.4, 1, 0.55), paint=RB, rough=0.2)
        if i % 2 == 0:
            for d in ((0.1, -0.2, 1), (0.6, 0, 0.8), (-0.5, 0.1, 0.8)): spike(k, (x * 1.05, y * 1.05 - 0.4, 0.4), d, 1.1, 0.22, RED_)
    k.export(OUT)


def grizzlemaw():
    """Grizzlemaw: the stump of a world tree hollowed into the furbolgs' home, a ring of splintered bark walls torn off at the
    top, one great splinter leaning out, a dark way in between hide-hung posts, lanterns and moss."""
    k = Kit('lm_grizzlemaw', seed=1310)
    BA = Paint('#6a4e36', top='#8e6c4a', dark=0.4, blotch=0.35, var='#584430', freq=0.7); IN = Paint('#a07c50', top='#c8a472', dark=0.45, blotch=0.3)
    n = 18
    for i, (a, x, y) in enumerate(ring(n, 1.0)):
        if y < -0.92: continue   # (the way in)
        h = 4.4 + (i * 7 % 6) * 0.75 + (1.8 if y > 0.3 else 0); deg = math.degrees(a) + 90
        k.box((2.5, 1.3, h), (x * 6.4, y * 5.8, 0), rot=(0, 0, deg), paint=BA, taper=0.66, jitter=0.16)
        spike(k, (x * 6.2, y * 5.6, h - 0.5), (x * 0.15, y * 0.15, 1), 1.9 + (i % 4) * 0.5, 0.66, BA, n=4)
        k.box((2.1, 0.3, h * 0.92), (x * 5.6, y * 5.0, 0), rot=(0, 0, deg), paint=IN, taper=0.6)
        k.tube([(x * 6.6, y * 6.0, 1.7), (x * 7.7, y * 7.1, 0.5), (x * 8.8, y * 8.2, -0.05)], [0.75, 0.5, 0.08], BA, n=6)
    k.tube([(-3.6, 3.6, 5.0), (-5.0, 3.0, 8.4), (-7.4, 1.6, 11.6), (-9.0, 0.4, 12.9)], [1.8, 1.4, 0.75, 0.05], BA, n=6)
    k.disc(5.4, (0, 0.2, 0.06), n=20, paint=Paint('#4e5a30', top='#66743c', dark=0.8, blotch=0.4))
    k.tube([(0, 1.6, 0), (0.2, 1.7, 1.5), (0, 1.6, 2.8)], [0.4, 0.28, 0.12], WOOD_D, n=6)   # (the sapling in its heart)
    for x, y, z, r in ((0, 1.6, 3.3, 1.2), (0.7, 1.3, 2.7, 0.8), (-0.7, 1.9, 2.8, 0.85)): k.ball(r, (x, y, z), scale=(1, 1, 0.8), paint=Paint('#b89038', top='#dcc05a', dark=0.6, blotch=0.35), sub=1, jitter=0.16)
    for s in (-1, 1):
        k.cyl(0.4, 0.28, 4.4, (s * 2.0, -6.3, 0), rot=(0, s * 4, 0), n=7, paint=WOOD_D); k.box((0.9, 0.1, 1.7), (s * 1.6, -6.65, 1.9), paint=HIDE, taper=0.7, jitter=0.04)
        k.cyl(0.2, 0.28, 0.5, (s * 2.5, -6.75, 2.7), n=6, paint=FIRE); k.cyl(0.32, 0.05, 0.3, (s * 2.5, -6.75, 3.2), n=6, paint=IRON)
        k.ball(1.25, (s * 4.7, -7.0, 0), scale=(1, 0.95, 1.0), paint=HIDE, sub=1); k.box((0.75, 0.3, 0.95), (s * 4.5, -8.1, 0), paint=HOLE)   # (their dens)
    k.tube([(-2.4, -6.3, 4.2), (0, -6.4, 4.6), (2.4, -6.3, 4.2)], 0.3, WOOD_D, n=6); k.ball(0.45, (0, -6.7, 4.5), scale=(1, 1, 1.1), paint=BONE, sub=1)
    for e in (-1, 1): spike(k, (e * 0.35, -6.7, 4.7), (e, 0, 0.5), 0.8, 0.1, BONE)
    for i, (a, x, y) in enumerate(ring(7, 6.6, 20, 160)): k.ball(0.8, (x, y, 0.5 + i % 3), scale=(1.2, 0.8, 0.5), paint=MOSS, sub=1, jitter=0.1)
    k.export(OUT)


def scourgewall(name='lm_scourge_wall', burning=False):
    """Icecrown's gates: a wall of black saronite across the pass, ribbed like a jaw, blades along its brow, cold blue light
    streaming down between its ribs, and a tall pair of doors under a horned skull."""
    k = Kit(name, seed=1311)
    for s in (-1, 1):
        k.box((8.6, 3.2, 7.4), (s * 7.2, 1.6, 0), paint=SARON, taper=0.94, bevel=0.08); k.box((9.0, 3.6, 0.6), (s * 7.2, 1.6, 7.2), paint=SARON_L, bevel=0.05)
        for t in range(6):  # (its ribs, each up into a blade)
            x = s * (3.6 + t * 1.55); k.tube([(x, -0.6, 0), (x, -0.9, 3.4), (x, -0.4, 7.0), (x + s * 0.3, 0.1, 9.4 - t * 0.25)], [0.52, 0.44, 0.36, 0.03], SARON_L, n=5)
        k.box((2.6, 3.8, 9.6), (s * 11.4, 1.6, 0), paint=SARON, taper=0.7, bevel=0.06); spike(k, (s * 11.4, 1.6, 9.2), (s * 0.1, 0, 1), 4.0, 0.85, SARON_L, n=4)
        k.box((2.6, 0.7, 6.2), (s * 1.34, 0.4, 0), paint=SARON_L, taper=0.97, bevel=0.06)
        for z in (1.0, 3.0, 5.0): k.box((2.3, 0.2, 0.34), (s * 1.34, -0.02, z), paint=IRON)
        k.ball(0.62, (s * 1.3, -0.1, 3.9), scale=(1, 0.5, 1.2), paint=SARON, sub=1)
        for e in (-1, 1): k.ball(0.13, (s * 1.3 + e * 0.22, -0.4, 4.0), paint=COLD, sub=1)
        for t in range(5): k.box((0.34, 0.12, 3.6 - t % 2), (s * (4.4 + t * 1.55), -0.12, 0.3), paint=COLD, taper=0.3)
        if burning:
            for i in range(4): k.cyl(0.55 - i * 0.05, 0.0, 2.0 - i * 0.2, (s * (4.4 + i * 1.9), -3.0 - (i * 5 % 3) * 0.7, 0), n=6, paint=FIRE)
        for i in range(3): k.rock(0.7, (s * (3.4 + i * 2.6), -2.7, 0), paint=SARON, rough=0.25)
    k.box((6.2, 3.0, 2.0), (0, 1.6, 6.2), paint=SARON, bevel=0.08)
    for i in range(5): x = (i - 2) * 1.3; spike(k, (x, 1.0, 8.0), (x * 0.08, -0.05, 1), 4.2 - abs(i - 2) * 0.8, 0.5, SARON_L, n=4)
    k.ball(1.15, (0, -0.3, 7.4), scale=(1.1, 0.7, 1), paint=SARON_L, sub=2)
    for s in (-1, 1): k.ball(0.26, (s * 0.46, -1.0, 7.5), paint=COLD, sub=1); spike(k, (s * 1.0, -0.3, 7.9), (s, -0.1, 0.8), 2.0, 0.34, SARON)
    k.export(OUT)
def wrathgate(): scourgewall('lm_wrathgate', True)


def gorlochut():
    """An Oracles' village: low domes of bent boughs lashed over leaves, a ragged hole for a door, crystals of humming blue,
    a green pool, and the titans' relics that they have dragged home."""
    k = Kit('lm_gorloc_huts', seed=1312); BO = Paint('#7e6e54', top='#a89878', dark=0.45, blotch=0.3); LV = Paint('#3e5a34', top='#5e7e4c', dark=0.45, blotch=0.4, var='#4c5a34'); BL = Paint('#58c8ff', top='#d0f4ff', glow=('#1890f0', 0.9), refine=False)
    for x, y, r, rz in ((-4.2, 0.2, 2.1, 30), (4.2, 0.6, 2.3, -30), (0.2, 4.0, 2.0, 0)):
        st = k.mark(); k.ball(r * 0.96, (0, 0, 0), scale=(1, 1, 0.92), paint=LV, sub=2, jitter=0.16)
        for i in range(9): a = i / 9 * math.tau + 0.17; c, q = math.cos(a), math.sin(a); k.tube([(c * r * 1.25, q * r * 1.25, 0), (c * r * 1.0, q * r * 1.0, r * 0.55), (c * r * 0.35, q * r * 0.35, r * 0.98), (-c * r * 0.22, -q * r * 0.22, r * 1.4)], [0.15, 0.13, 0.11, 0.05], BO, n=5)
        k.tube([(math.cos(t / 12 * math.tau) * r * 0.99, math.sin(t / 12 * math.tau) * r * 0.99, r * 0.5) for t in range(13)], 0.08, BO, n=4, cap=False)
        k.ball(r * 0.42, (0, -r * 0.82, 0.1), scale=(1, 0.5, 1.25), paint=HOLE, sub=1); k.group(st, (x, y, 0), (0, 0, rz))
    k.disc(1.9, (0, -1.0, 0.05), n=14, paint=Paint('#5a7a58', top='#7a9a70', dark=0.9))
    for x, y in ((-2.0, -2.6), (2.3, -2.2), (-1.8, 1.6)):
        for d, L in (((0.1, -0.1, 1), 1.5), ((0.6, 0, 1), 1.0), ((-0.5, -0.2, 1), 1.0)): spike(k, (x, y, 0), d, L, 0.24, BL)
    for x, y, rx in ((5.0, -2.6, 0), (4.0, -3.2, 90)): k.cyl(0.42, 0.42, 1.1, (x, y, 0.42 if rx else 0), rot=(rx, 0, 30), n=10, paint=Paint('#a04a34', top='#c8684a', dark=0.5))
    k.box((0.7, 0.6, 1.0), (-4.4, -3.0, 0), rot=(0, 12, 20), paint=TITAN_D, bevel=0.05); k.ball(0.2, (-4.35, -3.35, 0.7), paint=BL, sub=1)
    k.export(OUT)



# ---- The peoples of the north: shared by all their villages ----
def vrykul(name, roof, top, seed):
    """A vrykul village: a tall timber watchtower on splayed legs under a scaled roof, a long hall, dragon heads on every
    gable, a palisade; roofs red in the Fjord and the Hills, frost-blue in the Peaks."""
    k = Kit(name, seed=seed); RF = Paint(roof, top=top, dark=0.45, blotch=0.35, freq=1.6); TB = Paint('#5c452f', top='#86684a', dark=0.45, blotch=0.35)
    def gable(x, y, z, w, d, h, rz=0):
        st = k.mark()
        for i in range(4):   # (rows of scales, each lapping the next)
            t = i / 4
            for s in (-1, 1): k.box((w * 0.36, d * (1.0 + 0.05 * (i % 2)), 0.2), (s * w * 0.5 * (1.12 - t), 0, h * t - 0.1), rot=(0, s * math.degrees(math.atan2(h, w / 2)), 0), paint=RF)
        k.box((0.75, d * 1.06, 0.3), (0, 0, h - 0.02), paint=RF)
        for e in (-1, 1): k.tube([(0, e * d * 0.42, h), (0, e * d * 0.62, h + 0.35), (0, e * (d * 0.62 + 0.5), h + 1.1), (0, e * (d * 0.62 + 1.2), h + 1.15), (0, e * (d * 0.62 + 1.5), h + 0.9)], [0.2, 0.22, 0.2, 0.24, 0.05], TB, n=6); spike(k, (0, e * (d * 0.62 + 0.7), h + 1.3), (0, -e * 0.7, 0.7), 0.6, 0.09, TB)
        k.group(st, (x, y, z), (0, 0, rz))
    x0, y0 = -4.4, 0.6   # The tower
    for a, x, y in ring(6, 1.35): k.tube([(x0 + x * 1.55, y0 + y * 1.55, 0), (x0 + x * 0.95, y0 + y * 0.95, 2.6), (x0 + x * 1.15, y0 + y * 1.15, 5.0)], [0.34, 0.28, 0.28], TB, n=6)
    k.cyl(1.7, 1.25, 4.8, (x0, y0, 0), n=8, paint=WOOD_D); k.cyl(2.5, 2.6, 0.35, (x0, y0, 4.8), n=8, paint=TB); k.box((2.7, 2.5, 1.9), (x0, y0, 5.1), paint=WOOD, bevel=0.04)
    for a, x, y in ring(8, 2.4): k.cyl(0.1, 0.1, 0.9, (x0 + x, y0 + y, 5.1), n=5, paint=TB)
    k.box((0.8, 0.2, 1.2), (x0, y0 - 1.24, 5.2), paint=FIRE); k.box((0.9, 0.2, 1.8), (x0, y0 - 1.55, 0), paint=HOLE); gable(x0, y0, 6.9, 3.6, 3.4, 1.7)
    k.box((4.6, 6.0, 2.5), (3.2, 1.4, 0), paint=WOOD, bevel=0.05)   # The hall
    for y in (-1.7, -0.1, 1.5, 3.1, 4.5):
        for s in (-1, 1): k.box((0.34, 0.4, 3.0), (3.2 + s * 2.35, y, 0), paint=TB, taper=0.85)
    gable(3.2, 1.4, 2.6, 6.0, 7.0, 2.7); k.box((1.5, 0.24, 2.0), (3.2, -1.66, 0), paint=HOLE); k.box((1.9, 0.3, 0.3), (3.2, -1.74, 2.0), paint=TB)
    for s in (-1, 1): k.cyl(0.55, 0.55, 0.16, (3.2 + s * 1.5, -1.76, 1.5), rot=(90, 0, 0), n=10, paint=RF); torch(k, 3.2 + s * 1.7, -2.7, h=1.5)
    for x in range(-7, 8):
        if abs(x) > 1: k.cyl(0.24, 0.2, 1.5 + (x * 5 % 3) * 0.2, (x * 0.98, -4.4 + abs(x) * 0.12, 0), n=6, paint=TB); 
    k.export(OUT)
def vrykulred(): vrykul('lm_vrykul_red', '#8e2c22', '#c04a34', 1331)
def vrykulblue(): vrykul('lm_vrykul_blue', '#2e6a80', '#58a4b8', 1332)


def titantemple():
    """A titan temple of the Storm Peaks: a round terrace on a buttressed drum, stout fluted columns leaning in to carry a ring
    of bronze-gilt scallops open to the sky, white lamps on its rim, snow on every ledge."""
    k = Kit('lm_titan_temple', seed=1333); S = Paint('#5a5468', top='#8a8498', dark=0.42, blotch=0.3); SD = Paint('#3c3848', top='#5a5668', dark=0.45); GR = Paint('#6c6a50', top='#a09c74', dark=0.45, blotch=0.3); LAMP_ = Paint('#fff4d0', glow=('#ffe0a0', 1.5), refine=False)
    k.cyl(6.4, 5.8, 2.2, (0, 0.4, 0), n=16, paint=S); k.cyl(6.3, 6.3, 0.3, (0, 0.4, 2.2), n=16, paint=GOLD); k.cyl(6.1, 6.0, 0.18, (0, 0.4, 2.5), n=16, paint=SNOW); k.cyl(4.6, 4.5, 0.22, (0, 0.4, 2.6), n=16, paint=S); k.cyl(2.2, 2.1, 0.16, (0, 0.4, 2.8), n=12, paint=SD)
    for a, x, y in ring(8, 6.1, 12, 372): k.box((0.9, 1.0, 2.2), (x, 0.4 + y, 0), rot=(0, 0, math.degrees(a) + 90), paint=SD, taper=0.75, bevel=0.04)
    for i, (a, x, y) in enumerate(ring(8, 5.0, -67.5, 292.5)):
        k.box((1.15, 1.15, 0.5), (x, 0.4 + y, 2.6), rot=(0, 0, math.degrees(a)), paint=GOLD, bevel=0.05); k.tube([(x, 0.4 + y, 3.0), (x * 0.97, 0.4 + y * 0.97, 5.0), (x * 0.94, 0.4 + y * 0.94, 6.9)], [0.48, 0.42, 0.46], GR, n=8); k.box((1.2, 1.2, 0.45), (x * 0.94, 0.4 + y * 0.94, 6.8), rot=(0, 0, math.degrees(a)), paint=GOLD, taper=1.12)
        b = a + math.pi / 8; k.ball(0.32, (math.cos(b) * 5.5, 0.4 + math.sin(b) * 5.5, 2.95), paint=LAMP_, sub=1)
    for i, (a, x, y) in enumerate(ring(24, 4.9)):
        k.box((1.36, 0.8, 0.55), (x, 0.4 + y, 7.2), rot=(0, 0, math.degrees(a) + 90), paint=SD); k.ball(0.62, (math.cos(a) * 5.25, 0.4 + math.sin(a) * 5.25, 8.05), scale=(1, 1, 0.75), paint=GR, sub=1); k.box((1.42, 1.0, 0.24), (x, 0.4 + y, 8.3), rot=(0, 0, math.degrees(a) + 90), paint=GOLD); k.box((1.4, 0.9, 0.1), (x, 0.4 + y, 8.54), rot=(0, 0, math.degrees(a) + 90), paint=SNOW)
    for i in range(6): k.box((2.8, 0.6, 2.5 * (6 - i) / 6), (0, -5.8 - i * 0.55, 0), paint=S if i % 2 else SD)
    drifts(k, 6, 7.2, 8.4); k.export(OUT)


def makerhall():
    """A titan hall set in a cliff: a gilded pediment on paired columns over a deep arched door, on a moulded ledge."""
    k = Kit('lm_maker_hall', seed=1334); S = Paint('#56565e', top='#84848c', dark=0.42, blotch=0.3); BZ = Paint('#7c6a40', top='#b89c60', dark=0.45, blotch=0.3); CL = Paint('#5a5860', top='#d8dce4', dark=0.42, blotch=0.4, freq=0.6)
    for i, (x, h, r) in enumerate(((-6.4, 6.0, 2.8), (-3.0, 9.0, 3.2), (1.4, 10.0, 3.4), (5.4, 7.6, 3.0))): k.cyl(r, r * 0.35, h, (x, 4.0, 0), rot=(0, 0, i * 30), n=8, paint=CL, rings=4, jitter=0.4)
    for i, (w, d, h) in enumerate(((10.4, 5.4, 0.55), (9.6, 4.8, 0.5))): k.box((w, d, h), (0, 0.2, i * 0.55), paint=BZ if i == 0 else S, bevel=0.08)
    k.box((7.2, 3.2, 4.6), (0, 1.2, 1.0), paint=S, bevel=0.06); doorway(k, 0, -0.46, 1.7, 2.0); k.box((1.7, 0.34, 1.0), (0, -0.42, 0), paint=S); arch(k, 0, -0.62, 2.0 + 0.0, 0.85, 0.5, 0.36, BZ, n=9)
    for s in (-1, 1):
        for x in (1.7, 3.2): k.box((0.85, 0.85, 0.4), (s * x, -1.0, 1.0), paint=BZ, bevel=0.05); k.cyl(0.33, 0.28, 3.6, (s * x, -1.0, 1.4), n=10, paint=S); k.box((0.85, 0.85, 0.4), (s * x, -1.0, 4.9), paint=BZ, taper=1.12)
    k.box((8.4, 3.8, 0.6), (0, 0.4, 5.3), paint=BZ, bevel=0.06)
    for s in (-1, 1): k.box((4.9, 4.0, 0.42), (s * 2.2, 0.4, 6.75), rot=(0, s * 24, 0), paint=BZ, bevel=0.05)
    for w, z in ((6.6, 5.9), (4.4, 6.5), (2.2, 7.1)): k.box((w, 2.8, 0.7), (0, 0.6, z), paint=S)
    k.cyl(0.5, 0.5, 0.24, (0, -0.72, 6.7), rot=(90, 0, 0), n=10, paint=COLD); k.export(OUT)


def wgtower():
    """One of Wintergrasp's towers: a drum of dark stone two storeys high between stout columns, gilded ledges, arched openings,
    splayed ramps with gilded rails, a banner over the door."""
    k = Kit('lm_wg_tower', seed=1335); S = Paint('#4e4a50', top='#7a747a', dark=0.42, blotch=0.3); SD = Paint('#363238', top='#565058', dark=0.45)
    k.cyl(5.0, 4.6, 0.9, (0, 0.6, 0), n=8, paint=S); k.cyl(3.5, 3.3, 4.2, (0, 0.6, 0.9), n=16, paint=S); k.cyl(4.7, 4.7, 0.4, (0, 0.6, 5.0), n=16, paint=GOLD); k.cyl(4.5, 4.4, 0.35, (0, 0.6, 5.4), n=16, paint=SD); k.cyl(3.2, 3.1, 3.2, (0, 0.6, 5.7), n=16, paint=S); k.cyl(4.2, 4.2, 0.35, (0, 0.6, 8.8), n=16, paint=GOLD); k.cyl(4.0, 3.8, 0.6, (0, 0.6, 9.15), n=16, paint=S); k.cyl(3.75, 3.6, 0.12, (0, 0.6, 9.75), n=16, paint=SNOW)
    for i, (a, x, y) in enumerate(ring(8, 3.95, -67.5, 292.5)): k.cyl(0.42, 0.36, 4.1, (x, 0.6 + y, 0.9), n=8, paint=SD); k.box((0.95, 0.95, 0.35), (x, 0.6 + y, 4.75), paint=GOLD); k.cyl(0.3, 0.27, 3.0, (x * 0.92, 0.6 + y * 0.92, 5.75), n=8, paint=SD)
    for a in (-90, -45, -135, 0, 180):
        c, q = math.cos(math.radians(a)), math.sin(math.radians(a)); st = k.mark(); doorway(k, 0, 0, 1.2, 1.3); arch(k, 0, -0.1, 1.3, 0.6, 0.36, 0.28, GOLD, n=7); k.group(st, (c * 3.24, 0.6 + q * 3.24, 6.0 if a != -90 else 0.95), (0, 0, a + 90))
    for a in (-90, 0, 180):   # (ramps)
        st = k.mark(); k.box((2.7, 3.4, 0.24), (0, -1.5, 0.35), rot=(18, 0, 0), paint=SD)
        for s in (-1, 1): k.box((0.3, 3.7, 0.3), (s * 1.5, -1.5, 0.62), rot=(18, 0, 0), paint=GOLD); k.box((0.5, 0.5, 1.3), (s * 1.5, 0.3, 0.6), paint=S)
        c, q = math.cos(math.radians(a)), math.sin(math.radians(a)); k.group(st, (c * 4.9, 0.6 + q * 4.9, 0), (0, 0, a + 90))
    k.box((1.3, 0.1, 2.2), (0, -3.85, 2.5), paint=Paint('#2c4c9c', top='#4a6cc0', dark=0.6), taper=1.0); k.cyl(0.36, 0.36, 0.08, (0, -3.92, 3.6), rot=(90, 0, 0), n=8, paint=GOLD); k.export(OUT)


def siegeshop():
    """A Wintergrasp workshop: a squat hall under a steel-tiled roof edged in brass, a wide lit door, a lens of violet light,
    smokestacks and a crane."""
    k = Kit('lm_siege_shop', seed=1336); ST = Paint('#6a7484', top='#a2aec0', dark=0.45, blotch=0.25); BR = Paint('#b47a22', top='#e8ae48', dark=0.5, blotch=0.2); W = Paint('#54504e', top='#7a7674', dark=0.45)
    k.box((8.4, 5.6, 2.8), (0, 1.0, 0), paint=W, taper=0.96, bevel=0.06)
    for i in range(4):
        for s in (-1, 1): k.box((1.9, 6.3 + (i % 2) * 0.1, 0.3), (s * (4.6 - i * 1.15), 1.0, 2.1 + i * 0.78), rot=(0, s * 33, 0), paint=ST)
    k.box((1.6, 6.4, 0.4), (0, 1.0, 5.2), paint=ST)
    for s in (-1, 1): k.box((5.9, 0.6, 0.55), (s * 2.6, -2.2, 3.4), rot=(0, s * 33, 0), paint=BR, bevel=0.08); k.box((0.9, 1.0, 2.3), (s * 4.7, -1.9, 0), paint=BR, taper=0.8, bevel=0.1); k.box((0.55, 0.7, 3.2), (s * 1.75, -2.1, 0), rot=(0, -s * 6, 0), paint=BR, bevel=0.06)
    k.box((3.0, 0.3, 2.8), (0, -1.8, 0), paint=Paint('#3a4a2a', glow=('#a0b840', 0.4), refine=False)); k.box((4.0, 0.8, 0.6), (0, -2.1, 2.9), paint=BR, bevel=0.08); k.cyl(0.42, 0.42, 0.3, (0, -2.3, 4.3), rot=(90, 0, 0), n=10, paint=Paint('#4a70ff', glow=('#3050f0', 0.8), refine=False))
    k.ball(0.55, (3.0, -2.5, 2.6), paint=VIOLET, sub=1); k.cyl(0.68, 0.68, 0.2, (3.0, -2.2, 2.6), rot=(90, 0, 0), n=10, paint=BR)
    for x, y, h, r in ((-1.2, 2.0, 2.6, 0.85), (1.5, 2.4, 2.2, 0.6)): k.cyl(r, r * 0.9, h, (x, y, 4.8), n=10, paint=ST); k.cyl(r * 1.35, r * 1.2, 0.6, (x, y, 4.8 + h), n=10, paint=ST); k.cyl(r * 0.9, r * 0.9, 0.06, (x, y, 5.42 + h), n=10, paint=HOLE)
    k.tube([(5.8, 0.4, 0), (5.8, 0.4, 4.4), (5.4, -2.2, 5.4)], [0.24, 0.2, 0.14], BR, n=6); k.tube([(5.4, -2.2, 5.4), (5.4, -2.2, 2.2)], 0.05, IRON, n=4); k.rock(0.5, (5.4, -2.2, 1.7), paint=IRON)
    for x in (-5.4, -4.8): k.ball(0.34, (x, -3.0, 0.3), paint=Paint('#a02820', top='#d04838', dark=0.5), sub=1)
    k.export(OUT)


def tuskarr():
    """A tuskarr village: huts of hide stretched over whale ribs, tusks curling over the doors, a plank pier between curved
    rails, a drying rack of fish."""
    k = Kit('lm_tuskarr', seed=1337); HI = Paint('#b07a40', top='#dca464', dark=0.45, blotch=0.35, var='#94602e'); PL = Paint('#8a6440', top='#b88c5c', dark=0.5)
    for x, y, r, rz in ((-4.6, 1.8, 2.3, 25), (4.4, 2.0, 2.5, -25), (0, 5.0, 2.1, 0)):
        st = k.mark(); k.ball(r, (0, 0, 0), scale=(1, 1.2, 0.95), paint=HI, sub=2, jitter=0.07)
        for j in range(5): y0 = (j - 2) * r * 0.5; q = r * math.sqrt(max(0.1, 1 - (y0 / (r * 1.2)) ** 2)) * 1.06; k.tube([(math.cos(math.radians(t)) * q, y0, math.sin(math.radians(t)) * q * 0.98) for t in range(0, 181, 22)], 0.13, BONE, n=5)
        k.ball(r * 0.42, (0, -r * 1.05, 0.2), scale=(1, 0.4, 1.3), paint=HOLE, sub=1); k.ball(r * 0.3, (0, -r * 1.12, 0.35), scale=(1, 0.3, 1.2), paint=FIRE, sub=1)
        for s in (-1, 1): k.tube([(s * r * 0.55, -r * 1.05, 0), (s * r * 0.95, -r * 1.35, r * 0.7), (s * r * 0.8, -r * 1.5, r * 1.3), (s * r * 0.35, -r * 1.6, r * 1.65)], [0.24, 0.22, 0.15, 0.02], BONE, n=6)
        k.group(st, (x, y, 0), (0, 0, rz))
    for i in range(10): k.box((2.6, 0.62, 0.16), (0, 0.8 - i * 0.68, 0.45), paint=PL, jitter=0.02)
    for s in (-1, 1):
        k.tube([(s * 1.3, 1.1, 0.5), (s * 1.75, -1.0, 0.75), (s * 1.75, -3.8, 0.75), (s * 1.2, -5.6, 1.1), (s * 0.7, -6.3, 1.9)], [0.16, 0.18, 0.18, 0.16, 0.04], PL, n=6)
        for y in (0.4, -1.8, -4.0): k.cyl(0.14, 0.14, 0.7, (s * 1.35, y, 0), n=6, paint=WOOD_D)
    for s in (-1, 1): k.tube([(3.4 + s * 1.1, -2.4, 0), (3.4 + s * 0.9, -2.4, 2.2)], 0.1, WOOD_D, n=5)
    k.tube([(2.2, -2.4, 2.1), (4.6, -2.4, 2.1)], 0.07, WOOD_D, n=5)
    for i in range(4): k.ball(0.2, (2.7 + i * 0.48, -2.4, 1.65), scale=(0.6, 0.35, 1.9), paint=Paint('#6a8aa0', top='#a8c4d4', dark=0.6), sub=1)
    k.export(OUT)


def taunka():
    """A taunka village: a lodge of whole logs under hide roofs with bone trim, tall log totems with spread wooden wings, a ring
    of stake-topped posts."""
    k = Kit('lm_taunka', seed=1338); LG = Paint('#7a4e30', top='#a8744a', dark=0.45, blotch=0.35); HI = Paint('#9a7a52', top='#c8a678', dark=0.45, blotch=0.3); GN = Paint('#3c6a58', top='#5c947c', dark=0.55)
    def totem(x, y, h, w):
        k.cyl(0.55, 0.46, h, (x, y, 0), n=8, paint=LG, rings=2)
        for z in (h * 0.35, h * 0.62): k.cyl(0.62, 0.62, 0.22, (x, y, z), n=8, paint=GN)
        k.box((0.9, 0.9, 0.9), (x, y - 0.15, h - 0.2), paint=LG, bevel=0.1); k.cyl(0.18, 0.02, 0.6, (x, y - 0.55, h + 0.2), rot=(100, 0, 0), n=5, paint=BONE)
        for s in (-1, 1):
            k.ball(0.1, (x + s * 0.22, y - 0.6, h + 0.4), paint=FIRE, sub=1)
            for j in range(4): k.box((w * (1 - j * 0.16), 0.14, 0.3), (x + s * (0.4 + w * (1 - j * 0.16) / 2), y, h + 0.35 - j * 0.32), rot=(0, -s * (16 - j * 6), 0), paint=HI if j % 2 else LG, taper=1.0)
    k.box((7.0, 4.6, 2.5), (0, 2.6, 0), paint=WOOD_D, bevel=0.04)
    for z in range(5):
        k.tube([(-3.8, 0.2, 0.3 + z * 0.52), (3.8, 0.2, 0.3 + z * 0.52)], 0.28, LG, n=7)
        for s in (-1, 1): k.tube([(s * 3.5, -0.2, 0.3 + z * 0.52), (s * 3.5, 5.2, 0.3 + z * 0.52)], 0.28, LG, n=7)
    for s in (-1, 1): k.box((4.7, 6.0, 0.2), (s * 1.9, 2.6, 3.35), rot=(0, s * 27, 0), paint=HI, jitter=0.05); k.tube([(s * 4.4, -0.4, 2.1), (0, -0.4, 4.4), (-s * 0.7, -0.4, 5.0)], 0.17, LG, n=6)
    k.box((1.6, 0.3, 2.0), (0, -0.1, 0), paint=HOLE); k.ball(0.42, (0, -0.55, 3.5), scale=(1, 0.8, 1.1), paint=BONE, sub=1)
    for s in (-1, 1): k.tube([(s * 0.3, -0.5, 3.7), (s * 0.95, -0.6, 3.8), (s * 1.2, -0.7, 4.4)], [0.13, 0.1, 0.02], BONE, n=5); totem(s * 5.2, 0.6, 4.6, 1.7)
    totem(0, 6.0, 6.0, 2.1)
    for i, (a, x, y) in enumerate(ring(13, 6.4, 188, 352)):
        if abs(x) > 1.5: k.cyl(0.34, 0.3, 1.2, (x, y * 0.8 + 0.6, 0), n=7, paint=LG); k.cyl(0.37, 0.37, 0.16, (x, y * 0.8 + 0.6, 0.85), n=7, paint=HI)
    k.cyl(0.8, 0.8, 0.16, (0, -2.4, 0), n=9, paint=TITAN_D); k.cyl(0.42, 0.0, 1.1, (0, -2.4, 0.1), n=6, paint=FIRE); k.export(OUT)


def warsong():
    """A Warsong hold of the north: a keep of black iron plates studded and spiked, fire behind its tall slit, a red-roofed
    crown of curving tusks, outer walls with horned towers."""
    k = Kit('lm_warsong', seed=1339); IR = Paint('#3e3e4a', top='#6a6a7a', dark=0.42, blotch=0.3); ID = Paint('#28282e', top='#44444e', dark=0.45); RD_ = Paint('#8a2820', top='#c04838', dark=0.5, blotch=0.3)
    k.cyl(4.6, 4.0, 7.6, (0, 2.4, 0), rot=(0, 0, 22.5), n=8, paint=IR, rings=2)
    for z in (0.2, 3.6, 7.0): k.cyl(4.9 - z * 0.08, 4.8 - z * 0.08, 0.6, (0, 2.4, z), rot=(0, 0, 22.5), n=8, paint=ID)
    for i, (a, x, y) in enumerate(ring(8, 1.0)):
        k.box((0.6, 0.6, 7.8), (x * 4.3, 2.4 + y * 4.3, 0), rot=(0, 0, math.degrees(a)), paint=ID, taper=0.9); spike(k, (x * 4.2, 2.4 + y * 4.2, 7.4), (x * 0.4, y * 0.4, 1), 2.2, 0.36, ID)
        if i % 2: spike(k, (x * 4.4, 2.4 + y * 4.4, 4.0), (x, y, 0.4), 1.2, 0.26, ID)
    k.disc(3.95, (0, 2.4, 7.62), n=8, paint=ID); k.cyl(2.6, 2.4, 1.9, (0, 2.4, 7.6), n=8, paint=ID); k.cyl(3.4, 1.0, 1.3, (0, 2.4, 9.3), n=8, paint=RD_)
    for a, x, y in ring(6, 1.0): k.tube([(x * 1.9, 2.4 + y * 1.9, 9.6), (x * 2.7, 2.4 + y * 2.7, 11.2), (x * 2.2, 2.4 + y * 2.2, 12.8), (x * 1.5, 2.4 + y * 1.5, 13.8)], [0.32, 0.3, 0.2, 0.02], ID, n=5)
    k.box((1.6, 0.6, 4.8), (0, -1.75, 0), paint=ID, bevel=0.05); k.box((0.9, 0.2, 4.0), (0, -2.04, 0.2), paint=FIRE, taper=0.4)
    for s in (-1, 1):
        k.box((4.4, 0.9, 2.8), (s * 4.6, -2.6, 0), rot=(0, 0, s * 14), paint=IR, bevel=0.05)
        for t in range(4): spike(k, (s * (3.0 + t * 1.1), -3.0 + t * 0.28, 2.6), (0, -0.3, 1), 1.1, 0.2, ID)
        k.box((2.2, 2.2, 4.2), (s * 7.2, -1.4, 0), paint=IR, taper=0.85, bevel=0.06); k.cyl(1.9, 0.5, 1.0, (s * 7.2, -1.4, 4.2), rot=(0, 0, 45), n=4, paint=RD_)
        for e in (-1, 1): k.tube([(s * 7.2 + e * 0.9, -2.2, 4.0), (s * 7.2 + e * 1.5, -2.6, 5.2), (s * 7.2 + e * 1.2, -2.7, 6.4)], [0.24, 0.18, 0.02], ID, n=5)
        torch(k, s * 1.7, -3.4, h=1.7)
    k.export(OUT)


def niffelem():
    """Dun Niffelem: the frost giants' gate, tremendous leaning blades of sea-green ice lashed with chains, a throne of ice."""
    k = Kit('lm_niffelem', seed=1340); IC = Paint('#3aa8a0', top='#a4f0e4', dark=0.45, blotch=0.3, glow=('#148878', 0.25)); RK = Paint('#4a4c58', top='#d4dce8', dark=0.42, blotch=0.4, freq=0.6)
    for s in (-1, 1):
        k.tube([(s * 6.0, -0.6, -0.2), (s * 3.8, 0, 5.4), (s * 1.0, 0.4, 11.0)], [1.5, 1.15, 0.05], IC, n=5)
        for x, y, dx, L, w in ((7.4, 1.0, 0.25, 6.0, 1.1), (4.6, 2.0, -0.1, 5.0, 0.9), (3.6, -2.2, 0.1, 2.2, 0.55), (8.4, -1.2, 0.4, 3.4, 0.8), (5.2, -2.8, 0.25, 1.6, 0.45)): spike(k, (s * x, y, -0.1), (s * dx, 0.05, 1), L, w, IC)
        k.tube([(s * 4.4, -0.8, 4.2), (s * 6.4, -1.4, 2.7), (s * 8.6, -1.2, 2.9)], 0.16, IRON, n=5); k.rock(2.2, (s * 9.0, 2.2, 0), paint=RK, rough=0.24, scale=(1, 1, 1.2))
    k.tube([(-3.6, -0.5, 5.6), (-1.6, -0.6, 4.5), (1.4, -0.6, 4.6), (3.6, -0.5, 5.6)], 0.17, IRON, n=5)
    k.box((3.0, 1.8, 1.1), (0, 3.0, 0), paint=IC, bevel=0.1); k.box((3.0, 0.7, 3.0), (0, 3.9, 0), paint=IC, taper=0.8, bevel=0.08)
    for x in (-1.1, 0, 1.1): spike(k, (x, 3.9, 2.8), (x * 0.12, 0, 1), 1.9 - abs(x) * 0.5, 0.4, IC)
    drifts(k, 9, 6.6, 9.0); k.export(OUT)


def wolvarden():
    """A wolvar camp: round dens of bark and hide sunk in the ground, ringed and roofed with long bone spikes, cooking fires."""
    k = Kit('lm_wolvar_den', seed=1341); BK = Paint('#6a5a3c', top='#94805a', dark=0.45, blotch=0.4, var='#56602e'); RB = Paint('#4a3a28', top='#6e583e', dark=0.45)
    for x, y, r, rz in ((-3.8, 0.6, 2.5, 28), (3.9, 1.0, 2.7, -28), (0, 4.6, 2.2, 0)):
        st = k.mark(); k.ball(r, (0, 0, -0.1), scale=(1.1, 1, 0.8), paint=BK, sub=2, jitter=0.12)
        for j in range(3): k.tube([(math.cos(math.radians(t)) * r * 1.13, (j - 1) * r * 0.55, math.sin(math.radians(t)) * r * (0.84 if j == 1 else 0.7)) for t in range(0, 181, 22)], 0.14, RB, n=5)
        k.ball(r * 0.4, (0, -r * 0.88, 0.1), scale=(1.1, 0.45, 1.2), paint=HOLE, sub=1)
        for i in range(11):
            a = math.radians(-60 + i * 30); 
            if abs(math.sin(a) + 1) < 0.2: continue
            spike(k, (math.cos(a) * r * 1.05, math.sin(a) * r * 0.95, 0.2), (math.cos(a), math.sin(a), 0.75), 1.3, 0.16, BONE)
        for i in range(5): spike(k, ((i - 2) * r * 0.3, 0, r * 0.7), ((i - 2) * 0.3, -0.35, 1), 1.0, 0.14, BONE)
        k.group(st, (x, y, 0), (0, 0, rz))
    for x, y in ((-1.4, -2.8), (2.2, -3.2)): k.cyl(0.6, 0.6, 0.14, (x, y, 0), n=8, paint=TITAN_D); k.cyl(0.34, 0.0, 0.9, (x, y, 0.1), n=6, paint=FIRE)
    for i, x in enumerate((-6.2, -5.4, 5.6, 6.4)): spike(k, (x, -2.6, 0), (0.2 if x < 0 else -0.2, -0.4, 1), 2.2, 0.18, BONE)
    k.export(OUT)


def beastshrine():
    """A furbolg shrine of the Hills: a great beast of lashed logs down on its forelegs in a ring of split-log palisade."""
    k = Kit('lm_beast_shrine', seed=1342); LG = Paint('#7a5c40', top='#a8866a', dark=0.45, blotch=0.35); CUT = Paint('#b89468', top='#dcbc90', dark=0.6)
    log = lambda a, b, r, p=LG: k.tube([a, b], r, p, n=8)
    for s in (-1, 1):
        log((s * 1.4, -2.6, 0.4), (s * 1.5, 0.6, 3.0), 0.42); log((s * 1.4, -3.4, 0.45), (s * 1.4, -2.2, 0.45), 0.5, CUT); log((s * 1.3, 4.2, 0), (s * 1.0, 3.2, 3.0), 0.5); log((s * 0.8, -0.6, 3.1), (s * 0.7, 3.8, 3.2), 0.5)
        for t in range(3): spike(k, (s * (1.1 + t * 0.3), -3.4, 0.4), (0, -1, 0.05), 0.55, 0.12, BONE)
    for y in (-0.4, 0.8, 2.0, 3.2): log((-1.5, y, 3.3), (1.5, y, 3.3), 0.36)
    for t in range(3): log((-1.6, -2.0 + t * 0.85, 1.2 + t * 0.72), (1.6, -2.0 + t * 0.85, 1.2 + t * 0.72), 0.2)
    k.box((1.7, 1.6, 1.5), (0, -1.1, 3.7), paint=LG, bevel=0.16); k.box((0.95, 1.2, 0.8), (0, -2.1, 3.75), paint=LG, taper=0.85, bevel=0.1); k.box((0.4, 0.2, 0.26), (0, -2.75, 4.3), paint=HOLE)
    for s in (-1, 1): k.box((0.55, 0.34, 0.85), (s * 0.75, -0.8, 5.0), rot=(0, s * 18, 0), paint=LG, taper=0.6); k.ball(0.14, (s * 0.45, -1.95, 4.75), paint=FIRE, sub=1); spike(k, (s * 0.3, -2.65, 3.85), (0, -0.1, -1), 0.5, 0.09, BONE)
    for i, (a, x, y) in enumerate(ring(26, 6.0, -70, 250)): h = 1.7 + (i * 7 % 5) * 0.22; k.cyl(0.52, 0.46, h, (x, y + 0.6, 0), rot=(0, 0, i * 20), n=7, paint=LG); k.cyl(0.42, 0.4, 0.06, (x, y + 0.6, h), n=7, paint=CUT)
    k.export(OUT)


def gundrak():
    """Gundrak: the Drakkari's citadel, tier on tier of red-violet stone thick with stepped turrets, a tall middle spire tipped
    with violet crystal, a grand stair and a pool before it with a stone beast rising out."""
    k = Kit('lm_gundrak', seed=1343); T = Paint('#74545c', top='#a4828a', dark=0.42, blotch=0.35, var='#645060', freq=0.6); TD = Paint('#4a363e', top='#6c545c', dark=0.45)
    def turret(x, y, z, w, n):
        for i in range(n): h = w * 0.9; k.box((w, w, h), (x, y, z), paint=T, taper=0.92, bevel=0.03); k.box((w * 1.4, w * 1.4, w * 0.24), (x, y, z + h - 0.04), paint=TD, taper=0.75); z += h + w * 0.18; w *= 0.8
        spike(k, (x, y, z), (0, 0, 1), w * 1.5, w * 0.3, TD, n=4)
    z = 0
    for i, (w, d, h) in enumerate(((14.0, 7.6, 1.8), (11.0, 6.2, 1.8), (8.0, 5.0, 1.9), (5.2, 3.8, 1.9))):
        k.box((w, d, h), (0, 2.6, z), paint=T, taper=0.95, bevel=0.05); k.box((w + 0.3, d + 0.3, 0.26), (0, 2.6, z + h - 0.2), paint=TD); z += h
        for s in (-1, 1): turret(s * w * 0.46, 2.6 - d * 0.4, z, 1.15 - i * 0.08, 3); turret(s * w * 0.46, 2.6 + d * 0.4, z, 1.15 - i * 0.08, 3); turret(s * w * 0.27, 2.6 - d * 0.44, z - h * 0.2, 0.9, 2)
    turret(0, 2.6, z, 2.7, 3); spike(k, (0, 2.6, z + 7.0), (0, 0, 1), 3.0, 0.55, VIOLET)
    for i in range(12): k.box((2.6, 0.55, z * 0.62 * (12 - i) / 12), (0, -0.5 - i * 0.44, 0), paint=TD if i % 2 else T)
    k.box((1.5, 0.3, 2.2), (0, 0.55, z * 0.62), paint=Paint('#c02c20', glow=('#e03818', 0.6), refine=False))
    k.cyl(2.3, 2.3, 0.4, (0, -8.0, 0), n=16, paint=T); k.cyl(1.9, 1.9, 0.06, (0, -8.0, 0.4), n=16, paint=Paint('#2c6ab0', top='#5aa0e0', dark=0.9)); k.rock(1.1, (0, -8.0, 0.4), scale=(1, 1, 0.9), paint=T, rough=0.2)
    for s in (-1, 1): spike(k, (s * 0.4, -8.7, 0.7), (s * 0.3, -1, 0.5), 1.0, 0.16, BONE); turret(s * 5.4, -3.6, 0, 1.3, 2)
    k.export(OUT)


def azureshrine():
    """The Azure Dragonshrine: a scorched hollow veined with violet, a column of violet light rising out of a ring of dragon ribs
    and rune-cut arches."""
    k = Kit('lm_azure_shrine', seed=1344); GRD = Paint('#2e2640', top='#443a5c', dark=0.8, blotch=0.4); VN = Paint('#a050ff', glow=('#7a28f0', 1.0), refine=False); BM = Paint('#f0d0ff', glow=('#c070ff', 1.6), refine=False); ST = Paint('#34405c', top='#5a6c90', dark=0.42)
    k.cyl(6.6, 6.2, 0.12, (0, 0, 0), n=22, paint=GRD)
    for i, (a, x, y) in enumerate(ring(11, 1.0)): b = a + 0.3; k.tube([(x * 1.2, y * 1.2, 0.15), (math.cos(b) * 3.2, math.sin(b) * 3.2, 0.15), (x * 5.4, y * 5.4, 0.13)], [0.24, 0.16, 0.03], VN, n=4, flat=(1, 0.3))
    k.cyl(0.95, 0.6, 9.5, (0, 0, 0), n=10, paint=BM); k.cyl(1.7, 1.5, 0.5, (0, 0, 0), n=12, paint=VN)
    for i in range(9):
        a = math.radians(-60 + i * 37); c, q = math.cos(a), math.sin(a)
        k.tube([(c * 2.6, q * 2.6, 0), (c * 3.1, q * 3.1, 1.7), (c * 2.6, q * 2.6, 3.1), (c * 1.7, q * 1.7, 3.8)], [0.24, 0.2, 0.14, 0.03], BONE, n=6)
    for a in (-90, 20, 160):
        st = k.mark(); arch(k, 0, 0, 0.5, 1.5, 0.6, 0.5, ST, n=9)
        for i in range(4): k.tube([(-1.2 + i * 0.8, 0, 0.3), (1.0 - i * 0.7, 0, 1.7)], 0.03, VN, n=4)
        for s in (-1, 1): k.box((0.6, 0.7, 0.6), (s * 1.75, 0, 0), paint=ST)
        k.group(st, (math.cos(math.radians(a)) * 4.8, math.sin(math.radians(a)) * 4.8, 0), (0, 0, a + 90))
    for a, x, y in ring(9, 7.0, -50, 230): k.rock(1.1, (x, y, 0), paint=ST, rough=0.25)
    k.export(OUT)


def rubyshrine():
    """The Ruby Dragonshrine: one broad old tree in red-gold leaf in a green hollow of the snow, its grass burning in patches,
    red dragon eggs among the roots."""
    k = Kit('lm_ruby_shrine', seed=1345); BK = Paint('#5a4434', top='#7e6450', dark=0.45, blotch=0.35); LF = Paint('#8a4a22', top='#cc7a34', dark=0.5, blotch=0.45, var='#6e6a28'); EG = Paint('#b02a24', top='#e86a50', dark=0.5)
    k.cyl(6.4, 6.2, 0.1, (0, 0, 0), n=20, paint=Paint('#4e6e38', top='#6a8a48', dark=0.8, blotch=0.45, var='#5a4a30')); k.tube([(0, 0.6, 0), (0.2, 0.5, 2.4), (0, 0.6, 5.0)], [1.35, 0.95, 0.8], BK, n=9)
    for a, x, y in ring(7, 1.0): k.tube([(x * 0.6, 0.6 + y * 0.6, 1.2), (x * 1.8, 0.6 + y * 1.8, 0.4), (x * 3.0, 0.6 + y * 3.0, 0)], [0.5, 0.34, 0.05], BK, n=6); k.tube([(x * 0.3, 0.6 + y * 0.3, 4.0), (x * 2.8, 0.6 + y * 2.8, 6.0)], [0.45, 0.12], BK, n=6); k.ball(2.0, (x * 3.3, 0.6 + y * 3.3, 6.7), scale=(1.1, 1.1, 0.72), paint=LF, sub=2, jitter=0.3)
    k.ball(3.0, (0, 0.6, 8.2), scale=(1.2, 1.2, 0.65), paint=LF, sub=2, jitter=0.35)
    for x, y in ((-3.6, -3.0), (3.2, -3.6), (4.6, 1.2)): k.cyl(1.0, 0.95, 0.12, (x, y, 0.06), n=9, paint=Paint('#2e2420', dark=0.8)); [k.cyl(0.3, 0.0, 0.9 + j * 0.15, (x + (j - 1) * 0.5, y + (j % 2) * 0.4, 0.1), n=5, paint=FIRE) for j in range(3)]
    for x, y in ((-1.6, -2.6), (-1.0, -3.0), (1.7, -2.4), (1.1, -2.9), (0.2, -3.2)): k.ball(0.36, (x, y, 0.4), scale=(1, 1, 1.35), paint=EG, sub=1)
    for a, x, y in ring(12, 7.0, -58, 238): k.rock(1.0, (x, y, 0), paint=SNOW, rough=0.18, scale=(1.4, 1, 0.8))
    k.export(OUT)


def quelspire():
    """A high elves' watchtower of Northrend: a slim pale drum tapering to an open lantern, ribbed and ringed, blue pennants, a
    round terrace about its foot."""
    k = Kit('lm_quel_spire', seed=1346); W = Paint('#a49cb4', top='#dcd4e8', dark=0.45, blotch=0.25, var='#948ca8'); WD = Paint('#746c88', top='#a098b4', dark=0.45); BLU = Paint('#2c50b0', top='#5078d8', dark=0.6)
    k.cyl(4.2, 4.0, 0.6, (0, 0, 0), n=16, paint=WD); k.cyl(3.9, 3.8, 0.1, (0, 0, 0.6), n=16, paint=W); k.cyl(2.2, 1.9, 2.4, (0, 0, 0.6), n=12, paint=W); k.cyl(2.35, 2.35, 0.34, (0, 0, 2.9), n=12, paint=WD); k.cyl(1.75, 1.25, 7.0, (0, 0, 3.2), n=12, paint=W, rings=3)
    for a, x, y in ring(6, 1.0): k.tube([(x * 1.8, y * 1.8, 3.2), (x * 1.3, y * 1.3, 10.2)], [0.2, 0.15], WD, n=5); k.cyl(0.17, 0.15, 1.7, (x * 1.35, y * 1.35, 10.9), n=6, paint=W)
    k.cyl(1.4, 1.85, 0.7, (0, 0, 10.0), n=12, paint=WD); k.cyl(0.55, 0.55, 1.3, (0, 0, 10.9), n=8, paint=COLD); k.cyl(1.8, 1.8, 0.26, (0, 0, 12.5), n=12, paint=WD); k.cyl(1.75, 0.1, 1.5, (0, 0, 12.75), n=12, paint=W); k.ball(0.22, (0, 0, 14.3), paint=GOLD, sub=1)
    doorway(k, 0, -2.2, 1.1, 1.5); arch(k, 0, -2.25, 2.1, 0.55, 0.3, 0.26, WD, n=7)
    for z in (4.8, 7.4): k.box((0.34, 0.3, 1.1), (0, -1.75 + z * 0.045, z), paint=HOLE)
    for s in (-1, 1): k.box((0.7, 0.08, 2.4), (s * 1.0, -1.45, 7.0), rot=(4, 0, s * 30), paint=BLU, taper=1.0); k.box((0.5, 0.5, 1.2), (s * 1.2, -4.2, 0), paint=WD); k.ball(0.24, (s * 1.2, -4.2, 1.4), paint=COLD, sub=1)
    for i in range(3): k.box((2.0, 0.5, 0.6 - i * 0.18), (0, -4.2 - i * 0.45, 0), paint=W)
    k.export(OUT)


def greattree():
    """Crystalsong's Great Tree: vast and quite ordinary, dark brown and dark green, the one tree there not turned to crystal."""
    k = Kit('lm_great_tree', seed=1347); BK = Paint('#4c3c30', top='#70594a', dark=0.45, blotch=0.35); LF = Paint('#2e4a30', top='#4e7a4a', dark=0.5, blotch=0.45, var='#3a4a28')
    k.tube([(0, 0.8, 0), (0.3, 0.7, 4.2), (0, 0.8, 9.0)], [2.2, 1.5, 1.2], BK, n=10)
    for a, x, y in ring(8, 1.0): k.tube([(x * 1.0, 0.8 + y * 1.0, 2.0), (x * 2.9, 0.8 + y * 2.9, 0.7), (x * 5.2, 0.8 + y * 5.2, 0)], [0.8, 0.55, 0.06], BK, n=6); k.tube([(x * 0.5, 0.8 + y * 0.5, 7.4), (x * 4.4, 0.8 + y * 4.4, 10.4)], [0.7, 0.2], BK, n=6); k.ball(2.7, (x * 5.0, 0.8 + y * 5.0, 11.4), scale=(1.1, 1.1, 0.75), paint=LF, sub=2, jitter=0.4)
    k.ball(4.6, (0, 0.8, 13.4), scale=(1.15, 1.15, 0.75), paint=LF, sub=2, jitter=0.5); k.export(OUT)


def loglodge():
    """A trappers' lodge of the Hills: a tall watch-house of whole logs on crossed legs, broad shingled eaves, a balcony round
    it, a low cabin beside, pelts drying and firewood stacked."""
    k = Kit('lm_log_lodge', seed=1348); LG = Paint('#76502f', top='#a47648', dark=0.45, blotch=0.35); RF = Paint('#4a4238', top='#6e6454', dark=0.45, blotch=0.4)
    def house(x, y, z, w, d, h, rh):
        for i in range(int(h / 0.46)):
            for s in (-1, 1): k.tube([(x - w / 2 - 0.3, y + s * d / 2, z + 0.23 + i * 0.46), (x + w / 2 + 0.3, y + s * d / 2, z + 0.23 + i * 0.46)], 0.25, LG, n=6); k.tube([(x + s * w / 2, y - d / 2 - 0.3, z + 0.42 + i * 0.46), (x + s * w / 2, y + d / 2 + 0.3, z + 0.42 + i * 0.46)], 0.25, LG, n=6)
        L = math.hypot(w / 2 + 0.9, rh); an = math.degrees(math.atan2(rh, w / 2 + 0.9))
        for s in (-1, 1): k.box((L * 1.06, d + 1.6, 0.26), (x + s * (w / 2 + 0.9) / 2, y, z + h + rh / 2 - 0.25), rot=(0, s * an, 0), paint=RF, jitter=0.04)
        for i in range(4): t = i / 4; k.box((w * (1 - t) * 0.98, d * 0.92, rh / 4 + 0.02), (x, y, z + h + t * rh - 0.15), paint=WOOD_D)
    for sx in (-1, 1):
        for sy in (-1, 1): k.tube([(-2.6 + sx * 2.2, 1.4 + sy * 2.0, 0), (-2.6 + sx * 1.7, 1.4 + sy * 1.5, 4.2)], 0.32, LG, n=7)
        k.tube([(-2.6 + sx * 2.1, -0.6, 0.4), (-2.6 - sx * 1.7, -0.2, 3.9)], 0.17, LG, n=5)
    k.box((5.6, 5.2, 0.3), (-2.6, 1.4, 4.1), paint=WOOD); house(-2.6, 1.7, 4.4, 3.4, 3.0, 2.3, 1.9)
    for x in range(5): k.cyl(0.1, 0.1, 0.9, (-5.2 + x * 1.3, -1.1, 4.4), n=5, paint=LG)
    k.tube([(-5.3, -1.1, 5.2), (0.1, -1.1, 5.2)], 0.09, LG, n=5); k.box((0.8, 0.14, 1.2), (-2.6, -0.12, 4.7), paint=FIRE)
    for t in range(8): k.box((1.1, 0.42, 0.14), (0.9 + 0.0, -3.0 + t * 0.44, 0.3 + t * 0.53), paint=WOOD)
    house(4.0, 1.6, 0, 3.8, 4.2, 2.3, 1.7); k.box((1.1, 0.3, 1.7), (4.0, -0.72, 0), paint=HOLE); torch(k, 5.4, -1.4, h=1.6)
    for s in (-1, 1): k.cyl(0.09, 0.09, 1.9, (-3.4 + s * 0.9, -3.0, 0), n=5, paint=LG)
    k.tube([(-4.4, -3.0, 1.85), (-2.4, -3.0, 1.85)], 0.07, LG, n=5); k.box((1.4, 0.1, 1.3), (-3.4, -3.0, 0.5), paint=Paint('#8a7258', top='#b49a7a', dark=0.5), taper=1.1)
    for i in range(6): k.cyl(0.22, 0.22, 1.2, (6.6 + (i % 3) * 0.42 - (0.2 if i > 2 else 0), 2.6, 0.24 + (i // 3) * 0.38), rot=(90, 0, 0), n=7, paint=LG)
    k.export(OUT)


def makerengine():
    """The Engine of the Makers: a round sunken floor of titan work, great bronze cogs turning about a caged core of light, piers
    round its rim."""
    k = Kit('lm_maker_engine', seed=1349); S = Paint('#4c4a5a', top='#767488', dark=0.42, blotch=0.3); SD = Paint('#343240', top='#504e5e', dark=0.45); BZ = Paint('#7c6238', top='#b8965a', dark=0.45, blotch=0.3)
    k.cyl(7.0, 6.6, 0.7, (0, 0, 0), n=20, paint=S); k.cyl(6.0, 5.9, 0.12, (0, 0, 0.7), n=20, paint=SD); k.cyl(3.4, 3.4, 0.14, (0, 0, 0.8), n=18, paint=BZ)
    def cog(x, y, z, r, n, rx=0, rz=0):
        st = k.mark(); k.cyl(r, r, 0.34, (0, 0, -0.17), n=n, paint=BZ); k.cyl(r * 0.6, r * 0.6, 0.4, (0, 0, -0.2), n=n, paint=SD); k.cyl(r * 0.24, r * 0.24, 0.55, (0, 0, -0.27), n=8, paint=COLD)
        for a, cx, cy in ring(n, r * 1.05): k.box((0.42, 0.4, 0.32), (cx, cy, -0.16), rot=(0, 0, math.degrees(a)), paint=BZ)
        k.group(st, (x, y, z), (rx, 0, rz))
    cog(-2.9, -2.2, 1.15, 1.5, 12); cog(2.8, -1.8, 1.15, 1.2, 10); cog(3.6, 3.0, 2.7, 1.8, 12, 90, 35); cog(-3.6, 3.0, 2.7, 1.8, 12, 90, -35)
    k.cyl(1.5, 1.2, 1.1, (0, 0.6, 0.8), n=10, paint=SD); k.ball(1.0, (0, 0.6, 3.4), scale=(1, 1, 1.35), paint=COLD, sub=2); k.cyl(1.2, 1.5, 0.7, (0, 0.6, 5.2), n=10, paint=SD); k.cyl(1.5, 0.3, 1.4, (0, 0.6, 5.9), n=10, paint=BZ)
    for a, x, y in ring(5, 1.25): k.tube([(x, 0.6 + y, 1.7), (x * 1.25, 0.6 + y * 1.25, 3.4), (x, 0.6 + y, 5.4)], 0.16, BZ, n=5)
    for i, (a, x, y) in enumerate(ring(9, 6.5, -60, 268)): k.box((1.1, 1.1, 2.4 if i % 2 else 3.4), (x, y, 0), rot=(0, 0, math.degrees(a)), paint=S, taper=0.82, bevel=0.05); k.box((1.15, 1.15, 0.3), (x, y, 2.3 if i % 2 else 3.3), rot=(0, 0, math.degrees(a)), paint=BZ)
    for i in range(3): k.box((3.0, 0.6, 0.6 - i * 0.2), (0, -7.0 - i * 0.5, 0), paint=SD)
    drifts(k, 4, 7.4, 8.4); k.export(OUT)


def icebattle():
    """Thunderfall: where storm giants and dragons fell fighting and froze: a giant on one knee, arm flung up, and a dragon rearing
    over him, both turned to blue ice."""
    k = Kit('lm_ice_battle', seed=1350); IC = Paint('#4a88b8', top='#c8ecff', dark=0.45, blotch=0.35, glow=('#1c5080', 0.2)); ID = Paint('#34648e', top='#7ab4d8', dark=0.45, blotch=0.3)
    k.ball(1.5, (-3.0, 0.4, 3.4), scale=(1.15, 0.9, 1.15), paint=IC, sub=2, jitter=0.1); k.ball(1.05, (-3.0, 0.4, 2.0), scale=(1.1, 0.9, 0.9), paint=ID, sub=1); k.ball(0.72, (-2.9, 0.1, 5.2), scale=(0.95, 0.95, 1.1), paint=IC, sub=2); k.tube([(-2.9, -0.4, 5.0), (-2.9, -0.7, 4.2), (-2.9, -0.5, 3.6)], [0.5, 0.34, 0.04], ID, n=6)
    k.tube([(-3.6, 0.3, 2.0), (-4.3, -1.3, 1.9), (-4.3, -1.4, 0)], [0.75, 0.62, 0.5], IC, n=7); k.tube([(-2.4, 0.4, 1.9), (-1.8, 0.4, 0.5), (-1.7, 2.2, 0.3)], [0.75, 0.62, 0.4], IC, n=7)
    k.tube([(-1.9, 0.3, 4.1), (-0.7, 0.1, 5.0), (-0.3, 0, 6.6)], [0.62, 0.5, 0.4], IC, n=7); k.tube([(-0.9, 0.2, 6.8), (0.5, -0.3, 7.1)], 0.12, ID, n=5); k.box((0.9, 1.1, 0.9), (0.7, -0.35, 6.7), paint=ID, bevel=0.08); k.tube([(-4.2, 0.3, 4.1), (-5.2, -0.4, 2.9), (-5.0, -1.4, 2.0)], [0.6, 0.48, 0.36], IC, n=7)
    k.tube([(3.0, 3.6, 0.3), (3.6, 2.4, 1.0), (3.6, 1.0, 2.6), (3.4, 0.4, 4.4), (2.9, 0, 6.2), (2.0, -0.4, 7.4), (1.4, -0.8, 7.4)], [0.12, 0.7, 1.35, 1.25, 0.6, 0.45, 0.4], IC, n=9); k.tube([(1.6, -0.7, 7.5), (0.9, -1.2, 7.2), (0.3, -1.6, 6.9)], [0.6, 0.42, 0.16], IC, n=7)
    for s in (-1, 1):
        k.tube([(1.8, -0.5 + s * 0.35, 7.8), (2.4, -0.2 + s * 0.6, 8.6)], [0.16, 0.02], ID, n=5); y0 = 0.6 + s * 0.6; tip = (4.6 + s * 0.4, 0.6 + s * 4.6, 7.6); k.tube([(3.7, y0, 4.6), (4.2, y0 + s * 1.8, 7.8), tip], [0.35, 0.26, 0.05], ID, n=5)
        for end in ((5.4, 0.6 + s * 4.2, 3.2), (5.2, 0.6 + s * 2.6, 2.8), (4.8, 0.6 + s * 1.3, 3.0)): k.tube([(4.2, y0 + s * 1.8, 7.6), end], [0.55, 0.12], IC, n=4, flat=(1, 0.3))
        k.tube([(3.4, 0.8 + s * 0.8, 2.2), (2.6, 0.2 + s * 1.2, 1.3), (2.4, 0 + s * 1.2, 0)], [0.6, 0.42, 0.34], IC, n=6)
    for i, (a, x, y) in enumerate(ring(9, 5.8, -50, 240)): spike(k, (x, y, -0.1), (x * 0.05, y * 0.05, 1), 1.0 + (i * 5 % 4) * 0.4, 0.45, IC)
    drifts(k, 8, 5.0, 7.0); k.export(OUT)


PIECES = {f.__name__: f for f in (nexus, utgarde, wyrmrest, naxxramas, ulduar, icecrown, drakaltar, crystaltree, pillarglimmer, pillarsun, pillarmoss, pillarsky, lifeblood,
          grizzlemaw, scourgewall, wrathgate, gorlochut, vrykulred, vrykulblue, titantemple, makerhall, wgtower, siegeshop, tuskarr, taunka, warsong, niffelem, wolvarden, beastshrine,
          gundrak, azureshrine, rubyshrine, quelspire, greattree, loglodge, makerengine, icebattle)}
if __name__ == '__main__': build(PIECES)
