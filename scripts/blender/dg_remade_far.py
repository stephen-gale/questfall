# Outland's and Northrend's dungeons and raids: set pieces made again from large pictures of WoW's own rooms (Steve 2026-12-24:
# "I want all the dungeons and raids to have this level of detail also"). Which picture each is from: docs/dungeon-rooms.md,
# "Set pieces made again". The old world's: dg_remade.py. Each keeps its old name, its front (-Y) and about its old reach.
import bmesh
from mathutils import Matrix
from dungeonkit import *
from dg_remade import remake, around
from dg_outland import (HF, HFD, HFI, HFR, TUSK, BF, BFD, BFI, BFP, SH, SHD, SHI, COP, TEAL, AQUA, VRD, SV, SVD, STEAM, MS, MD, MT, NETH, AS, AD, AT_, SOUL, CRIM, SS_, SD, ST_, FEA, FEO, TWIG,
                        LS, LD, LT, PURP, SHA, TK, TKD, TKM, PINK, BLUE, REDC, MANA, CLAW, LVG, LVO, LVP, horn, ring, star, cube, nest, feathers)
MT = tone(MT, 0.62)
MANY = P('#6a6252', top='#a49a80', blotch=0.35)
def bonehill(k, x, y, w, d, h, n=60, p=MANY, base=P('#2c2834', top='#443e4c', blotch=0.4)):
    """A drift of long bones heaped against each other, skulls among them."""
    k.ball(1, (x, y, -0.1), scale=(w, d, h), paint=base, sub=2, jitter=0.05)
    for i in range(n):
        a = i * 2.39996; t = ((i + 0.5) / n) ** 0.5; r = math.sin(t * math.pi / 2); z = math.cos(t * math.pi / 2) * h * 0.98 - 0.02; X, Y = x + math.cos(a) * r * w, y + math.sin(a) * r * d
        if i % 6 == 3 and Y < y + d * 0.4: k.skull(X, Y, z - 0.05, k.u(0.6, 0.95), p, rot=k.u(-50, 50)); continue
        u = k.u(0, math.pi); L = k.u(0.55, 0.95); s = 0.35 * h / max(w, d); dx, dy = math.cos(u) * L, math.sin(u) * L
        k.tube([(X - dx, Y - dy, z + 0.08 + s * (math.cos(a) * dx + math.sin(a) * dy)), (X, Y, z + 0.16), (X + dx, Y + dy, z + 0.08 - s * (math.cos(a) * dx + math.sin(a) * dy))], [0.11, 0.07, 0.12], p if i % 3 else tone(p, 0.75), n=4)
def monolith(k, x, y, h, p, rot=0, trim=None):  # Auchindoun's hooded stones: a bowed cowl, a dark face, bands curling down the sides
    m = k.mark(); k.box((h * 0.42, h * 0.36, h * 0.08), paint=tone(p, 0.7)); k.tube([(0, 0.02 * h, h * 0.06), (0, 0.03 * h, h * 0.5), (0, 0, h * 0.78), (0, -0.1 * h, h * 0.97), (0, -0.2 * h, h * 0.99)], [h * 0.17, h * 0.145, h * 0.15, h * 0.11, h * 0.02], p, n=8)
    k.ball(h * 0.085, (0, -0.125 * h, h * 0.8), scale=(0.95, 0.6, 1.35), paint=BLACK, sub=1); k.box((h * 0.05, h * 0.05, h * 0.5), (0, -h * 0.15, h * 0.1), paint=trim or tone(p, 0.7))
    for s in (-1, 1): k.tube([(s * h * 0.1, -h * 0.13, h * 0.1), (s * h * 0.12, -h * 0.11, h * 0.4), (s * h * 0.09, -h * 0.14, h * 0.62), (s * h * 0.12, -h * 0.1, h * 0.88)], h * 0.022, trim or tone(p, 0.7), n=4)
    k.group(m, (x, y, 0), (0, 0, rot))
def tripod(k, x, y, glow, p, h=1.6, col=None):  # the ethereals' and the Auchenai's little lamp on three sticks
    [k.tube([(x + math.cos(a) * 0.4, y + math.sin(a) * 0.4, 0), (x + math.cos(a) * 0.06, y + math.sin(a) * 0.06, h * 0.72)], 0.045, p, n=4) for a in (0.5, 2.6, 4.7)]; k.cyl(0.17, 0.1, 0.16, (x, y, h * 0.7), n=6, paint=p); k.crystal(x, y, h * 0.3, 0.13, glow, z=h * 0.78)
    if col: k.lamp(x, y, 4, col)
def carved(k, x, y, w, d, h, p, dark):  # a tomb with rounded ends, bands curling round it, a lid
    n = 14
    for q, z, t, c in ((1.0, 0, 0.22, dark), (0.9, 0.22, h * 0.62, p), (1.02, 0.22 + h * 0.62, 0.2, dark), (0.94, 0.42 + h * 0.62, 0.16, p)): m = k.mark(); k.cyl(1, 1, t, (x, y, z), n=n, paint=c); stretch(k, m, x, y, w / 2 * q, d / 2 * q)
    for i in range(5): X = x + (i - 2) * w * 0.17; Y = y - d / 2 * 0.9 * (1 - ((i - 2) * 0.17 * 2 / 0.9) ** 2) ** 0.5 - 0.03; k.tube([(X + math.cos(b / 8 * 5.6) * 0.17 * (1 - b / 12), Y, 0.22 + h * 0.31 + math.sin(b / 8 * 5.6) * h * 0.2 * (1 - b / 12)) for b in range(9)], 0.045, dark, n=4)
def stretch(k, m, x, y, sx, sy):
    M = Matrix.Translation((x, y, 0)) @ Matrix.Diagonal((sx, sy, 1, 1)) @ Matrix.Translation((-x, -y, 0))
    for bm, _, _ in k.parts[m:]: bmesh.ops.transform(bm, matrix=M, verts=bm.verts[:])

# ==== Hellfire Citadel ====
@remake
def hfr_barricade(k):  # the ramparts' iron: four squat towers helmed like fel orcs, each hung with a pair of tusks, a wall of spikes between
    k.box((10.4, 1.3, 0.35), (0, 0.8, 0), paint=HFD); k.box((9.6, 0.5, 1.5), (0, 0.9, 0.3), paint=HF); k.box((9.9, 0.7, 0.2), (0, 0.9, 1.75), paint=HFI)
    for i in range(13): x = -4.6 + i * 0.767; k.cyl(0.13, 0.01, 0.9, (x, 0.9, 1.9), n=4, paint=HFI); k.tube([(x, 0.6, 0.5), (x, -0.4, 0.9), (x, -0.9, 1.5)], [0.12, 0.09, 0.01], HFI, n=4)
    for i, x in enumerate((-4.4, -1.5, 1.5, 4.4)):
        k.box((1.5, 1.5, 0.5), (x, 0.7, 0), paint=HFD); k.cyl(0.66, 0.5, 2.5, (x, 0.7, 0.4), n=8, paint=HF); k.cyl(0.72, 0.72, 0.22, (x, 0.7, 1.5), n=8, paint=HFI); k.cyl(0.95, 0.75, 0.3, (x, 0.7, 2.9), n=8, paint=HFI)
        k.cyl(0.78, 0.62, 0.7, (x, 0.7, 3.2), n=8, paint=HFR); k.cyl(1.05, 0.12, 0.75, (x, 0.7, 3.85), n=8, paint=HFI); k.cyl(0.1, 0.01, 0.8, (x, 0.7, 4.5), n=5, paint=HFI); k.box((0.75, 0.1, 0.14), (x, 0.02, 3.5), paint=FIRE)
        for a in range(6): b = a / 6 * math.tau + 0.52; k.cyl(0.11, 0.01, 0.55, (x + math.cos(b) * 1.0, 0.7 + math.sin(b) * 1.0, 3.9), rot=(-math.sin(b) * 60, math.cos(b) * 60, 0), n=4, paint=HFI)
        for s in (-1, 1): k.tube([(x + s * 0.45, 0.25, 2.8), (x + s * 0.95, -0.35, 2.4), (x + s * 0.9, -0.8, 1.4), (x + s * 0.55, -0.85, 0.35)], [0.2, 0.2, 0.15, 0.02], TUSK, n=6)
    for s in (-1, 1): k.brazier(s * 2.9, -1.5, HFI, h=0.9); k.skull(s * 5.2, -0.4, 0, 1.0, horns=True)
@remake
def bfu_maker(k):  # where fel orcs are made: a steep stair between carved rails, the chair, green lamps on arms, the clawed hood pouring light down
    DK = P('#2c3026', top='#545a3c', blotch=0.35, up=0.2); BRW = P('#4a3420', top='#7c5a34', up=0.35); FG = G('#90ff30', 0.55)
    k.dais(7.4, 5.0, 0.4, 0, 1.4, BFD, 1); k.box((5.4, 3.6, 1.5), (0, 2.0, 0.4), paint=DK, taper=0.94); k.box((5.6, 3.8, 0.2), (0, 2.0, 1.85), paint=BFI)
    for i in range(6): k.box((2.1, 0.5, 0.31 * (i + 1)), (0, -2.35 + i * 0.44, 0), paint=BFI if i % 2 else BFD); k.box((2.0, 0.06, 0.06), (0, -2.58 + i * 0.44, 0.31 * (i + 1) - 0.03), paint=BRW)
    for s in (-1, 1):
        k.tube([(s * 1.3, -2.7, 0.7), (s * 1.3, 0.2, 2.5)], [0.34, 0.34], BFI, n=4); k.box((0.62, 0.7, 1.3), (s * 1.3, -2.7, 0), paint=DK); k.box((0.4, 0.5, 0.4), (s * 1.3, -2.75, 1.25), rot=(0, 45, 0), paint=FG)
        for i in range(4): k.box((0.09, 0.34, 0.2), (s * 1.62, -2.1 + i * 0.6, 0.98 + i * 0.37), rot=(32, 0, 0), paint=BRW)
        for i in range(4): horn(k, [(s * (1.75 + i * 0.42), 0.5, 1.9), (s * (1.85 + i * 0.42), 0.35, 2.6), (s * (1.7 + i * 0.42), 0.25, 3.1 - i * 0.1)], 0.13, FG if i % 2 == 0 else TUSK, 5)
        k.tube([(s * 3.3, 2.0, 0.3), (s * 3.2, 2.0, 2.6), (s * 2.5, 1.3, 3.7), (s * 1.45, 0.7, 3.4)], [0.34, 0.26, 0.24, 0.16], BFI, n=6); k.ball(0.33, (s * 3.2, 2.0, 2.7), paint=BRW); k.ball(0.3, (s * 2.5, 1.3, 3.7), paint=BRW); k.cyl(0.32, 0.2, 0.5, (s * 1.3, 0.62, 3.1), rot=(20, s * -30, 0), n=8, paint=BRW); k.ball(0.23, (s * 1.12, 0.52, 3.05), paint=FG)
        k.tube([(s * 3.6, 3.4, 0), (s * 3.9, 3.5, 3.0), (s * 2.9, 3.2, 5.4), (s * 1.3, 2.6, 6.2)], [0.6, 0.46, 0.34, 0.2], DK, n=7); k.chain((s * 1.2, 2.2, 6.3), (s * 1.0, 1.8, 5.5), BFI, 0.08); k.tank(s * 4.5, 0.2, 2.6, 0.62, BFI, FG, BRW)
    k.box((1.5, 0.35, 2.2), (0, 2.6, 2.0), paint=DK, taper=0.8); k.box((1.2, 1.0, 0.4), (0, 2.0, 2.0), paint=BRW); [k.box((0.24, 1.0, 0.5), (s * 0.7, 2.0, 2.0), paint=BFI) for s in (-1, 1)]
    k.cyl(1.9, 1.3, 0.55, (0, 1.6, 5.0), n=8, paint=DK); k.cyl(1.35, 0.5, 0.5, (0, 1.6, 5.5), n=8, paint=BFI); k.disc(1.55, (0, 1.6, 4.97), n=8, paint=FG); k.dia(0.55, 0, 0.0, 5.35, BLACK)
    for x, y, _ in around(8, 1.85): k.cyl(0.16, 0.01, 0.75, (x, y + 1.6, 5.05), rot=(180, 0, 0), n=4, paint=DK)
    k.lamp(0, -0.5, 11, '#90ff40'); k.lamp(0, 2.5, 7, '#90ff40')
@remake
def bfu_vats(k):  # the lab: banded vats of fel blood fed by one great pipe, a claw of ribs behind, a working bench
    DK = P('#2c3026', top='#545a3c', blotch=0.35, up=0.2); BRW = P('#4a3420', top='#7c5a34', up=0.35); FG = G('#70e028', 0.5); RG = G('#e03028', 0.45)
    k.box((10.0, 2.6, 0.35), (0, 1.0, 0), paint=BFD)
    for x, c, h in ((-3.5, FG, 3.6), (0, RG, 4.2), (3.5, FG, 3.6)):
        k.cyl(1.35, 1.1, 0.6, (x, 1.0, 0.3), n=10, paint=DK); k.cyl(0.95, 0.95, h - 1.2, (x, 1.0, 0.9), n=10, paint=c); k.cyl(1.08, 1.08, 0.22, (x, 1.0, h * 0.5), n=10, paint=BRW); k.cyl(1.1, 1.25, 0.4, (x, 1.0, h - 0.4), n=10, paint=BFI); k.cyl(1.2, 0.35, 0.7, (x, 1.0, h), n=10, paint=DK)
        for a in range(5): b = a / 5 * math.tau + 0.95; k.tube([(x + math.cos(b) * 1.25, 1.0 + math.sin(b) * 1.25, 0.4), (x + math.cos(b) * 1.12, 1.0 + math.sin(b) * 1.12, h * 0.5), (x + math.cos(b) * 1.2, 1.0 + math.sin(b) * 1.2, h - 0.1)], [0.14, 0.09, 0.14], BFI, n=5); k.cyl(0.12, 0.01, 0.6, (x + math.cos(b) * 1.15, 1.0 + math.sin(b) * 1.15, h), n=4, paint=BRW)
        k.lamp(x, -0.8, 6, '#80ff50' if c is FG else '#ff5040')
    k.pipe([(-3.5, 1.0, 4.3), (-3.5, 1.6, 5.2), (3.5, 1.6, 5.2), (3.5, 1.0, 4.3)], 0.34, BFP, BFI); k.tube([(0, 1.0, 4.9), (0, 1.6, 5.2)], 0.3, BFP, n=6)
    for s in (-1, 1): horn(k, [(s * 5.0, 2.2, 0), (s * 5.5, 2.2, 2.6), (s * 4.6, 2.0, 4.8), (s * 3.2, 1.8, 6.0)], 0.5, DK, 7)
    k.box((2.6, 0.9, 0.14), (-1.9, -1.7, 0.85), paint=BRW); [k.box((0.18, 0.7, 0.85), (-1.9 + s * 1.1, -1.7, 0), paint=DK) for s in (-1, 1)]; k.urn(-2.6, -1.7, 0.5, BFI, z=0.98); k.cyl(0.13, 0.13, 0.35, (-1.5, -1.8, 0.98), n=6, paint=FG); k.cyl(0.13, 0.13, 0.25, (-1.1, -1.6, 0.98), n=6, paint=RG)
    for x, y, r in ((2.0, -1.4, 0.9), (2.9, -2.0, 0.55), (1.0, -2.1, 0.45)): k.cyl(r, r, 0.05, (x, y, 0), n=11, paint=FG)
# ==== Coilfang's engines: a tall domed cylinder, green steel over bronze, an eye of blue glass, pipes and lamps like flowers ====
CS = P('#26423c', top='#5a8272', up=0.35, blotch=0.35, var='#5a4030'); CSD = P('#182a2a', top='#324c48', up=0.3); CBR = P('#6a3a28', top='#a8643e', up=0.35, blotch=0.35, var='#5a4a30')
def engine(k, x, y, h, r, z=0):
    m = k.mark(); k.cyl(r * 1.35, r * 1.2, h * 0.1, n=10, paint=CSD); k.cyl(r, r * 0.86, h * 0.36, (0, 0, h * 0.1), n=10, paint=CBR); k.cyl(r * 1.05, r * 1.05, h * 0.05, (0, 0, h * 0.44), n=10, paint=CS); k.cyl(r * 0.86, r * 1.1, h * 0.24, (0, 0, h * 0.49), n=10, paint=CS); k.cyl(r * 1.18, r * 1.18, h * 0.05, (0, 0, h * 0.72), n=10, paint=CSD); k.cyl(r * 1.1, r * 0.5, h * 0.2, (0, 0, h * 0.77), n=10, paint=CS); k.ball(r * 0.4, (0, 0, h * 0.97), paint=CBR)
    k.tube([(0, -r * 1.02, h * 0.99), (0, -r * 1.25, h * 0.84), (0, -r * 1.2, h * 0.68)], [r * 0.05, r * 0.1, r * 0.04], CS, n=5)
    k.ball(r * 0.42, (0, -r * 0.82, h * 0.6), scale=(0.75, 0.5, 1.5), paint=AQUA, sub=2); k.tube([(math.cos(i / 12 * math.tau) * r * 0.42, -r * 0.99, h * 0.6 + math.sin(i / 12 * math.tau) * r * 0.7) for i in range(13)], r * 0.09, CBR, n=4)
    for a in range(6): b = a / 6 * math.tau + 0.52; k.tube([(math.cos(b) * r * 1.25, math.sin(b) * r * 1.25, 0), (math.cos(b) * r * 1.1, math.sin(b) * r * 1.1, h * 0.25), (math.cos(b) * r * 1.02, math.sin(b) * r * 1.02, h * 0.45)], [r * 0.2, r * 0.12, r * 0.08], CSD, n=5); k.ball(r * 0.09, (math.cos(b) * r * 0.9, math.sin(b) * r * 0.9, h * 0.86), paint=AQUA)
    k.group(m, (x, y, z))
def bell(k, x, y, h=3.0):  # their lamp: a flower of blue glass on a bent stem
    k.cyl(0.4, 0.25, 0.25, (x, y, 0), n=8, paint=CSD); k.tube([(x, y, 0.2), (x + 0.1, y, h * 0.6), (x, y, h)], [0.11, 0.08, 0.08], CS, n=6); k.cyl(0.22, 0.48, 0.55, (x, y, h - 0.2), n=8, paint=AQUA); k.cyl(0.52, 0.2, 0.3, (x, y, h + 0.35), n=8, paint=CS)
    [horn(k, [(x + a * 0.45, y + b * 0.45, h + 0.3), (x + a * 0.65, y + b * 0.65, h + 0.6), (x + a * 0.45, y + b * 0.45, h + 0.95)], 0.08, CS, 4) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]; k.lamp(x, y, 6, '#50e0e0')
@remake
def ssc_pump(k):  # the Pumping Deck: three of the lake's great engines, pipes thick as trees running up out of them
    k.dais(9.6, 7.0, 0.4, p=CSD, n=1, round_=18); ring(k, 4.3, 0.44, 0.14, CBR); ring(k, 2.6, 0.44, 0.08, CS); engine(k, 0, 1.0, 5.6, 1.45, 0.4); engine(k, -3.6, 1.4, 3.8, 0.95, 0.3); engine(k, 3.6, 1.4, 3.8, 0.95, 0.3)
    for s in (-1, 1): k.pipe([(s * 0.8, 1.7, 5.4), (s * 1.8, 2.2, 5.9), (s * 3.6, 2.2, 5.6), (s * 3.6, 1.7, 4.0)], 0.32, CBR, CS); k.pipe([(s * 1.4, 0.8, 1.3), (s * 2.7, 0.8, 1.3)], 0.36, CBR, CS); k.pipe([(s * 4.3, 1.8, 1.0), (s * 5.2, 2.2, 1.0), (s * 5.2, 2.6, 0.1)], 0.3, CBR, CS); bell(k, s * 3.4, -1.8, 2.7)
    k.gear(0, -0.7, 1.4, 0.75, 0.16, CBR, (90, 0, 0), 10, CS); k.lamp(0, -1.6, 10, '#50e0e0')
@remake
def stv_condenser(k):  # the main chamber's engine, tanks about its feet
    k.dais(7.6, 7.0, 0.35, p=SVD, n=1, round_=16); engine(k, 0, 0.6, 5.2, 1.6, 0.35)
    for x, y, _ in around(4, 3.5, 0.785):
        k.cyl(0.8, 0.7, 0.4, (x, y, 0.3), n=8, paint=CSD); k.cyl(0.6, 0.6, 1.4, (x, y, 0.7), n=8, paint=AQUA); [k.cyl(0.68, 0.68, 0.16, (x, y, z), n=8, paint=CBR) for z in (0.75, 1.3, 1.95)]; k.cyl(0.7, 0.2, 0.5, (x, y, 2.1), n=8, paint=CS); k.pipe([(x, y, 2.5), (x * 0.75, y * 0.75 + 0.1, 3.1), (x * 0.36, y * 0.36 + 0.4, 3.0)], 0.2, CBR, CS)
    k.lamp(0, -1.4, 10, '#50e0e0')
@remake
def spn_pump(k):  # Mennu's: an engine at the pool's edge, drawing at it, lamps like flowers beside
    k.dais(5.6, 5.0, 0.35, p=CSD, n=1, round_=14); engine(k, 0, 0.6, 5.0, 1.35, 0.35)
    for s in (-1, 1): k.pipe([(s * 1.3, 0.6, 1.8), (s * 3.2, 0.6, 1.8), (s * 3.2, 0.3, 0.1)], 0.36, CBR, CS); k.pipe([(s * 0.7, 1.2, 4.9), (s * 2.2, 1.8, 5.0), (s * 2.8, 2.8, 0.1)], 0.28, CBR, CS)
    bell(k, -2.6, -1.7, 2.8); k.pool(1.4, VRD, AQUA, 3.6, -1.8); k.lamp(0, -2, 8, '#50e0e0')
# ==== Auchindoun ====
@remake
def mnt_beacon(k):  # the smugglers' beacon: a caged column of light, shards bursting out of its head, their lamps and crates round it
    V, V2 = G('#a030e8', 0.55), G('#e070ff', 0.55); k.dais(4.4, 4.4, 0.4, p=MD, n=2, round_=10); k.cyl(0.8, 0.55, 0.5, (0, 0, 0.4), n=8, paint=MT); k.cyl(0.26, 0.26, 2.6, (0, 0, 0.9), n=8, paint=V2)
    for x, y, _ in around(4, 0.42, 0.785): k.box((0.12, 0.12, 2.7), (x, y, 0.85), paint=MT)
    [k.cyl(0.6, 0.6, 0.16, (0, 0, z), n=8, paint=MT) for z in (1.6, 2.6)]; k.cyl(0.6, 0.95, 0.45, (0, 0, 3.4), n=8, paint=MT); k.cyl(1.0, 1.0, 0.14, (0, 0, 3.85), n=8, paint=MD)
    for i in range(16):
        a = i * 2.39996; t = 12 + 66 * ((i + 0.5) / 16) ** 0.8; L = 2.3 - 0.9 * (i / 16) + 0.3 * (i % 3); k.crystal(math.cos(a) * 0.3, math.sin(a) * 0.3, L, 0.17, V if i % 3 else V2, t, math.degrees(a) + 90, z=3.8)
    for x, y in ((-2.8, -1.4), (2.9, -1.3), (-3.6, 1.0), (3.6, 1.2)): tripod(k, x, y, V2, MT, 1.5)
    k.crate(-2.9, 2.2, 1.0, rot=10); k.crate(-2.0, 2.7, 0.8, rot=-14); k.crate(-2.7, 2.3, 0.7, rot=30, z=1.0); k.chest(2.8, 2.3, rot=-20); k.barrel(1.9, 2.8); k.lamp(0, -1, 11, '#c060ff')
@remake
def mnt_portal(k):  # the ethereals' gate: a great ring of dark ribs bolted end to end, standing open on its cradle
    V = G('#8038d8', 0.5); V2 = G('#d080ff', 0.55); R = 3.1; k.dais(8.2, 3.6, 0.45, 0, 0.6, MD, 2); k.box((4.4, 1.6, 0.6), (0, 0.6, 0.45), paint=MS)
    for i in range(20):
        a = i / 20 * math.tau; m = k.mark(); k.box((0.72, 0.62, 0.5), (0, 0, -0.25), paint=MT if i % 2 else P('#1c1c2c', top='#3c3c54', up=0.35)); k.box((0.2, 0.8, 0.62), (0.18, 0, -0.31), paint=MT)
        if i % 5 == 0: k.crystal(0.3, 0, 0.7, 0.13, V2, 90, 90, z=0.0)
        k.group(m, rot=(0, -math.degrees(a), 0)); k.group(m, (math.cos(a) * R, 0.6, R + 0.75 + math.sin(a) * R))
    for r, y, p in ((2.75, 0.72, V), (1.9, 0.66, G('#a858f0', 0.5)), (1.0, 0.6, V2)): k.disc(r, (0, y, R + 0.75), rot=(90, 0, 0), n=22, paint=p)
    [k.tube([(math.cos(b + j * 2.09) * (0.5 + b * 0.55), 0.52, R + 0.75 + math.sin(b + j * 2.09) * (0.5 + b * 0.55)) for b in (0, 0.8, 1.6, 2.4, 3.2)], [0.04, 0.1, 0.12, 0.08, 0.02], V2, n=4) for j in range(3)]
    for s in (-1, 1): k.tube([(s * 3.4, 0.6, 0.4), (s * 3.9, 0.6, 1.6), (s * 3.3, 0.6, 2.4)], [0.4, 0.3, 0.16], MT, n=6); tripod(k, s * 3.4, -1.6, V2, MT, 1.6); tripod(k, s * 5.0, -0.2, V2, MT, 2.0)
    k.crate(4.4, 1.9, 0.9, rot=14); k.lamp(0, -1, 11, '#b060ff')
@remake
def auc_tombs(k):  # the Hereafter: a carved round-ended tomb raised on steps, hooded stones watching, its dead spilled down one side
    k.dais(6.6, 4.4, 0.6, 0, 0.8, AD, 2); carved(k, 0, 0.8, 4.4, 2.3, 2.5, AS, AD); 
    for s in (-1, 1): monolith(k, s * 4.0, 2.2, 4.4, P('#54506e', top='#8c86a6', blotch=0.35), s * -14, AD); monolith(k, s * 5.4, 0.2, 2.8, P('#54506e', top='#8c86a6', blotch=0.35), s * -30, AD); tripod(k, s * 2.7, -1.9, G('#b060ff', 0.55), AT_, 1.6)
    bonehill(k, 4.2, -1.4, 1.5, 1.1, 0.8, 22); k.skull(0.3, 0.3, 2.75, 0.9); k.candles(-1.3, 0.7, 0.6, AT_, 3, z=2.72); k.lamp(0, -1, 9, '#a080ff')
@remake
def auc_gate(k):  # the way Shirrak keeps: a horned arch over a whorl of violet light, red fires, two tusk-hung standards, stones either side
    V = G('#5a48e0', 0.5); V2 = G('#c878ff', 0.55); PL = P('#3c3460', top='#64588c', blotch=0.35)
    k.dais(6.4, 3.6, 0.5, 0, 1.0, AD, 2); k.box((6.4, 1.0, 0.6), (0, 2.2, 0.4), paint=AD); [k.disc(r, (0, 1.75 - 0.04 * i, 2.5), rot=(90, 0, 0), n=18, paint=p) for i, (r, p) in enumerate(((1.75, V), (1.1, G('#8a58f0', 0.5)), (0.5, V2)))]
    [k.tube([(math.cos(b + j * 2.09) * (0.3 + b * 0.4), 1.58, 2.5 + math.sin(b + j * 2.09) * (0.3 + b * 0.4)) for b in (0, 0.8, 1.6, 2.4, 3.2)], [0.03, 0.08, 0.1, 0.07, 0.02], V2, n=4) for j in range(3)]
    for s in (-1, 1):
        k.box((1.3, 1.3, 2.9), (s * 2.35, 2.0, 0.4), paint=PL, taper=0.86); k.tube([(s * 2.35, 1.9, 3.1), (s * 2.0, 1.8, 4.1), (s * 1.0, 1.7, 4.8), (0, 1.7, 5.1)], [0.62, 0.56, 0.5, 0.46], PL, n=7); k.tube([(s * 1.75, 1.35, 0.9), (s * 1.8, 1.3, 2.6), (s * 1.3, 1.25, 3.9), (0, 1.25, 4.4)], 0.13, AT_, n=5)
        k.tube([(s * 2.7, 1.9, 3.2), (s * 3.6, 1.7, 4.2), (s * 3.5, 1.5, 5.4), (s * 2.7, 1.4, 6.3)], [0.42, 0.34, 0.2, 0.02], AT_, n=6); k.cyl(0.1, 0.1, 3.4, (s * 3.7, 0.2, 0), n=6, paint=AT_)
        k.box((0.7, 0.14, 1.2), (s * 3.7, 0.12, 2.1), paint=P('#6a4c28', top='#a07a44', up=0.3)); horn(k, [(s * 3.4, 0.1, 3.2), (s * 3.2, 0, 3.7), (s * 3.45, 0, 4.1)], 0.1, TUSK, 5); horn(k, [(s * 4.0, 0.1, 3.2), (s * 4.2, 0, 3.7), (s * 3.95, 0, 4.1)], 0.1, TUSK, 5)
        k.brazier(s * 2.4, -1.4, AT_, h=0.9, fire=G('#ff3040', 0.7), fire2=G('#ff8070', 0.7), colour='#ff5060'); monolith(k, s * 5.2, 1.6, 3.4, P('#54506e', top='#8c86a6', blotch=0.35), s * -20, AD)
    k.ball(0.5, (0, 1.3, 5.3), scale=(1, 0.6, 1.3), paint=AT_); k.skull(0, 0.95, 5.0, 1.1, eyes=V2); k.lamp(0, 0, 10, '#9070ff')
@remake
def auc_ossuary(k):  # the Restless' heap: a hill of long bones spilling out over the floor, a hooded stone at its shoulder
    bonehill(k, -0.8, 1.0, 4.2, 2.7, 2.3, 105); bonehill(k, 3.2, -0.6, 1.4, 1.1, 0.7, 20); monolith(k, 3.6, 2.4, 4.8, P('#54506e', top='#8c86a6', blotch=0.35), -16, AD); monolith(k, -4.6, 2.6, 3.4, P('#54506e', top='#8c86a6', blotch=0.35), 20, AD)
    k.ribs(0.8, -1.9, 1.8, 1.0, p=MANY, rot=14); [tripod(k, x, y, G('#b060ff', 0.55), AT_, 1.6, '#a060ff') for x, y in ((-4.6, -1.3), (4.6, 0.6))]; k.lamp(0, -1.4, 9, '#a090ff')
def stickhut(k, x, y, h, r, rot=0):  # an arakkoa hut: branches leaned to a point, bound with twine, a hole to creep in by
    m = k.mark(); k.cyl(r * 0.86, 0.12, h * 0.86, n=9, paint=tone(TWIG, 0.55))
    for i in range(18): a = i / 18 * math.tau + 0.1 * (i % 2); q = 1.0 + 0.14 * (i % 3); k.tube([(math.cos(a) * r * q, math.sin(a) * r * q, 0), (math.cos(a + 0.12) * r * 0.5, math.sin(a + 0.12) * r * 0.5, h * 0.5), (-math.cos(a) * 0.12 * (1 + i % 3), -math.sin(a) * 0.12 * (1 + i % 2), h * (1.0 + 0.08 * (i % 3)))], [0.1, 0.08, 0.03], TWIG if i % 3 else tone(TWIG, 1.3), n=4)
    for z in (0.28, 0.62): k.hoop(r * (1.08 - z), 0.07, ROPEY, z=h * z, n=12)
    k.ball(r * 0.4, (0, -r * 0.72, h * 0.16), scale=(0.9, 0.7, 1.5), paint=BLACK, sub=1); k.group(m, (x, y, 0), (0, 0, rot))
ROPEY = P('#7a5c34', top='#a88850'); AWN = P('#381444', top='#6a2c70', dark=0.6, soft=True, blotch=0.4); GLIM = G('#a0a8ff', 0.6)
def strings(k, a, b, n=4, drop=0.9):  # lamps hung along a sagging line
    P0 = lambda t: tuple(a[i] + (b[i] - a[i]) * t for i in range(2)) + (a[2] + (b[2] - a[2]) * t - drop * 4 * t * (1 - t),)
    k.tube([P0(i / 8) for i in range(9)], 0.045, ROPEY, n=4)
    for i in range(n): x, y, z = P0((i + 0.7) / (n + 0.4)); L = 0.5 + 0.3 * (i % 2); k.tube([(x, y, z), (x, y, z - L)], 0.025, ROPEY, n=3); k.cyl(0.13, 0.17, 0.3, (x, y, z - L - 0.3), n=6, paint=GLIM); k.cyl(0.22, 0.04, 0.18, (x, y, z - L), n=6, paint=ST_)
def campfire(k, x, y, s=1.0): [k.rock(0.22 * s, (x + a * 0.8 * s, y + b * 0.8 * s, 0), paint=SD) for a, b, _ in around(8, 1.0)]; [k.tube([(x + a * 0.6 * s, y + b * 0.6 * s, 0.05), (x, y, 0.75 * s)], 0.08 * s, WOOD_D, n=4) for a, b, _ in around(5, 1.0, 0.4)]; [k.flame(x + q * 0.25 * s, y + 0.1 * (q % 2), 0.12, (0.62 - 0.14 * abs(q)) * s, FIRE, FIRE2) for q in (-1, 0, 1)]; k.lamp(x, y - 0.4, 8, '#ff9040')
@remake
def sth_nests(k):  # Veil Sethekk: huts of leaned branches about a fire, lamps strung over them, a nest or two of eggs
    stickhut(k, -3.6, 1.8, 3.0, 1.35, 24); stickhut(k, 0.3, 2.9, 3.5, 1.5, 0); stickhut(k, 3.8, 1.5, 2.8, 1.25, -28); campfire(k, 0.2, -0.6, 1.2); nest(k, -2.6, -1.6, 0.95, 3); nest(k, 2.7, -1.7, 0.85, 2)
    for x in (-5.2, 5.2): k.tube([(x, 0.4, 0), (x * 0.99, 0.4, 2.4), (x * 0.96, 0.3, 4.6)], [0.17, 0.13, 0.07], TWIG, n=5); feathers(k, x * 0.96, 0.2, 4.2, 4, 0.8, FEO)
    strings(k, (-5.0, 0.3, 4.6), (0, 2.8, 4.9), 3, 0.5); strings(k, (0, 2.8, 4.9), (5.0, 0.3, 4.6), 3, 0.5); k.tube([(0, 3.0, 3.0), (0, 2.8, 5.0)], 0.08, TWIG, n=4); k.lamp(0, 1.5, 8, '#a080ff')
@remake
def sth_stolen(k):  # the hoard: what the birds have carried off, heaped under a violet awning by a fire
    for x, y, h in ((-4.2, 0.0, 2.6), (0.6, 0.0, 2.5), (-4.4, 3.0, 3.4), (0.8, 3.0, 3.4)): k.tube([(x, y, 0), (x + 0.08, y, h * 0.5), (x, y, h)], [0.15, 0.11, 0.08], TWIG, n=5)
    n = 8; V = [(-4.7 + 5.8 * i / n, -0.4 + 3.7 * j / 3, 2.55 + 0.32 * j - 0.26 * math.sin(i / n * math.pi) - 0.12 * math.sin(j / 3 * math.pi)) for j in range(4) for i in range(n + 1)]; k.sheet(V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(3) for i in range(n)], AWN)
    for i in range(n): x = -4.35 + 5.8 * i / n; z = 2.55 - 0.26 * math.sin((i + 0.5) / n * math.pi); k.tube([(x, -0.42, z), (x + 0.05, -0.45, z - 0.3), (x, -0.42, z - 0.5 - 0.3 * (i % 2))], [0.34, 0.26, 0.05], AWN if i % 2 else tone(AWN, 0.7), n=4, flat=(1, 0.2))
    k.ball(1, (-1.9, 1.5, 0), scale=(1.9, 1.2, 0.7), paint=GOLD, sub=2, jitter=0.08); k.chest(-3.2, 0.6, rot=16, open_=True); k.chest(-0.5, 0.8, rot=-20); k.urn(-2.1, 0.5, 0.9, P('#3a5a7a', top='#6a90b0')); k.crate(-3.6, 2.2, 0.9, rot=12); k.crate(-0.2, 2.2, 0.8, rot=-8); k.barrel(-1.2, 2.5); [k.cyl(0.14, 0.14, 0.04, (-1.9 + a * 1.9, 1.5 + b * 1.5, 0.02), n=8, paint=GOLD) for a, b, _ in around(9, 1.0, 0.2)]; k.tube([(-2.4, 1.6, 0.5), (-2.9, 1.5, 1.7)], 0.05, STEEL, n=4); k.ball(0.2, (-1.4, 0.95, 0.55), paint=REDC)
    campfire(k, 2.9, -0.4, 1.15); stickhut(k, 4.0, 2.4, 2.6, 1.15, -24); strings(k, (-4.4, 3.0, 3.9), (0.8, 3.0, 3.9), 4, 0.4); k.lamp(-2, 0, 7, '#a080ff')
def council(k, x, y, h=4.6):  # the Council's standard: a violet cloth bearing their mark, hung from a crossbar bound with cord
    k.box((0.7, 0.7, 0.35), (x, y, 0), paint=LD); k.tube([(x, y, 0.2), (x, y, h)], 0.13, WOOD_D, n=6); k.tube([(x - 1.0, y - 0.1, h - 0.3), (x + 1.0, y - 0.1, h - 0.25)], 0.1, WOOD_D, n=5); MK = P('#16102a', dark=1)
    [k.tube([(x + s * (0.95 - 0.02 * j), y - 0.1, h - 0.4), (x + s * 0.75, y - 0.18, h - 0.15)], 0.13, ROPEY, n=4) for s in (-1, 1) for j in range(1)]
    for i in range(4): w = 0.42; X = x - 0.63 + i * w; L = 2.7 + (0.35, 0, 0.25, 0.1)[i]; k.box((w * 1.02, 0.07, L), (X, y - 0.17 - 0.03 * (i % 2), h - 0.4 - L), paint=PURP if i % 2 else tone(PURP, 1.18))
    k.tube([(x - 0.38, y - 0.27, h - 1.0), (x - 0.1, y - 0.27, h - 1.5), (x - 0.42, y - 0.27, h - 2.1)], [0.05, 0.12, 0.03], MK, n=4, flat=(1, 0.3)); k.tube([(x + 0.38, y - 0.27, h - 1.0), (x + 0.1, y - 0.27, h - 1.5), (x + 0.42, y - 0.27, h - 2.1)], [0.05, 0.12, 0.03], MK, n=4, flat=(1, 0.3)); k.dia(0.3, x, y - 0.26, h - 2.3, MK, 0.06)
def ghostfire(k, x, y): [k.tube([(x + a * 0.8, y + b * 0.8, 0.05), (x + a * 0.5, y + b * 0.5, 0.5), (x + a * 0.95, y + b * 0.95, 1.15)], [0.13, 0.16, 0.02], IRON, n=4) for a, b, _ in around(5, 1.0, 0.3)]; k.cyl(0.4, 0.6, 0.35, (x, y, 0.4), n=8, paint=IRON); [k.flame(x + q * 0.2, y, 0.7, 0.5 - 0.1 * abs(q), G('#50e0d0', 0.6), G('#c0fff0', 0.6)) for q in (-1, 0, 1)]; k.lamp(x, y, 7, '#50f0d0')
@remake
def shl_tables(k):  # the Refectory: the cult's camp in the old hall, a hide lean-to over rugs and a fire, their standards, bowls of ghost light
    HID = P('#4a3830', top='#7a6252', blotch=0.45, soft=True); BONEV = P('#5a3c50', top='#8a627a', soft=True, blotch=0.35)
    for s in (-1, 1): k.tube([(s * 2.5, 0.2, 0), (s * 2.45, 0.2, 2.6)], 0.14, WOOD_D, n=5); k.tube([(s * 2.5, 3.1, 0), (s * 2.45, 3.1, 3.6)], 0.14, WOOD_D, n=5)
    n = 6; V = [(-2.6 + 5.2 * i / n, 0.1 + 3.1 * j / 3, 2.55 + 0.34 * j - 0.16 * math.sin(i / n * math.pi)) for j in range(4) for i in range(n + 1)]; k.sheet(V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(3) for i in range(n)], BONEV); k.tube([(-2.7, 0.12, 2.5), (2.7, 0.12, 2.5)], 0.11, WOOD_D, n=5)
    k.rug(4.4, 2.4, P('#6a1c24', top='#94343a', soft=True), P('#8a6a34', top='#b89450', soft=True), 0, -0.6); campfire(k, 0, -0.7, 0.9)
    for x, y, r in ((-1.5, 1.0, 12), (1.4, 1.1, -14)): k.box((1.5, 0.7, 0.2), (x, y, 0.05), rot=(0, 0, r), paint=HID); k.ball(0.26, (x - 0.55, y, 0.35), scale=(0.8, 1.2, 0.6), paint=PURP)
    for i, (x, y) in enumerate(((-2.3, -1.6), (2.2, -1.7), (-2.6, -0.2), (2.7, 0.0))): k.cyl(0.3, 0.2, 0.14, (x, y, 0.02), n=8, paint=(WOOD, BRASS)[i % 2]); k.ball(0.13, (x + 0.05, y, 0.2), paint=(P('#a83020'), P('#c89a50'))[i % 2])
    k.barrel(-3.3, 1.8); k.crate(3.2, 1.9, 0.9, rot=16); k.cauldron(2.4, -2.4, 0.7, fire=False); council(k, -4.6, 1.8); council(k, 4.6, 1.8); ghostfire(k, -4.4, -1.6); ghostfire(k, 4.4, -1.6)
@remake
def shl_bonepile(k):  # the Rubble Hall: a fallen pillar under a drift of old bones
    bonehill(k, 0.4, 0.7, 3.7, 2.3, 1.9, 80, P('#465a50', top='#78907e', blotch=0.35), P('#22332f', top='#3a5048', blotch=0.4)); m = k.mark(); k.cyl(0.75, 0.75, 1.9, n=10, paint=LS); k.cyl(0.95, 0.95, 0.35, (0, 0, 1.9), n=10, paint=LD); k.group(m, rot=(0, 78, 26)); k.group(m, (-4.0, 0.0, 0.75)); m = k.mark(); k.cyl(0.75, 0.75, 1.5, n=10, paint=LS, jitter=0.05); k.group(m, rot=(12, 84, -12)); k.group(m, (2.4, 2.4, 0.9))
    k.rubble(12, 2.6, 4.8, LD); k.ribs(-1.0, -1.7, 1.8, 1.0, p=P('#465a50', top='#78907e'), rot=-10); ghostfire(k, 4.3, -0.9); k.lamp(-1, -1, 8, '#60e0b0')
# ==== Tempest Keep: slabs of blue-violet, white claws, glass that's lit ====
CLW = P('#6a6290', top='#aaa2cc', smooth=True, blotch=0.2, dark=0.6); TKV = P('#322c66', top='#5a529a', blotch=0.25)
def trough(k, x, y, r, claws=5, gems=5, soil=P('#4a2458', top='#8a3a88', soft=True), rot=0.0, h=0.9):  # a naaru planter: a many-sided bed, claws curling up round it, stubs of lit crystal on its rim
    k.cyl(r * 1.12, r, h * 0.5, (x, y, 0), n=8, paint=TKV); k.cyl(r * 0.96, r * 1.02, h * 0.45, (x, y, h * 0.5), n=8, paint=TK); k.disc(r * 0.88, (x, y, h * 0.96), n=8, paint=soil)
    for i in range(claws): a = i / claws * math.tau + rot; c, s = math.cos(a), math.sin(a); k.tube([(x + c * r * 1.35, y + s * r * 1.35, -0.05), (x + c * r * 1.3, y + s * r * 1.3, h * 0.7), (x + c * r * 1.02, y + s * r * 1.02, h * 1.6), (x + c * r * 0.72, y + s * r * 0.72, h * 2.2)], [r * 0.24, r * 0.2, r * 0.12, 0.02], CLW, n=6)
    for i in range(gems): a = (i + 0.5) / gems * math.tau + rot; k.crystal(x + math.cos(a) * r * 0.9, y + math.sin(a) * r * 0.9, 0.5, 0.12, PINK, 8, math.degrees(a) + 90, z=h * 0.85)
def goldtree(k, x, y, h, s, leaf, z=0.8):  # a tree of Quel'Thalas: a pale trunk that forks, crown in tiers with curls hanging from it
    BK = P('#6a6088', top='#a096b8', blotch=0.25); k.tube([(x, y, z - 0.1), (x + 0.15 * s, y, z + h * 0.35), (x - 0.05 * s, y, z + h * 0.62)], [0.42 * s, 0.26 * s, 0.2 * s], BK, n=7)
    for i, (dx, dy) in enumerate(((-1.5, -0.2), (1.5, 0.1), (0.2, 0.9), (0.1, -0.7))): k.tube([(x, y, z + h * 0.55), (x + dx * 0.5 * s, y + dy * 0.5 * s, z + h * 0.78), (x + dx * s, y + dy * s, z + h * 0.95)], [0.16 * s, 0.11 * s, 0.05 * s], BK, n=5)
    for i, (dx, dy, dz, r) in enumerate(((-1.6, -0.1, 0.95, 1.05), (1.6, 0.1, 0.98, 1.1), (0, 0.9, 1.02, 1.1), (0, -0.8, 1.0, 1.0), (-0.7, 0.1, 1.22, 1.0), (0.8, 0.2, 1.24, 0.95), (0, 0, 1.42, 0.8))): k.ball(1, (x + dx * s, y + dy * s, z + h * dz), scale=(r * s * 1.15, r * s, r * s * 0.55), paint=leaf if i % 2 else tone(leaf, 0.82), sub=2, jitter=0.1)
    for i in range(7): a = i * 0.9; X, Y, Z = x + math.cos(a) * 1.9 * s, y + math.sin(a) * 1.5 * s, z + h * 0.9; k.tube([(X, Y, Z), (X + 0.08, Y, Z - 0.5 * s), (X - 0.1 * s, Y, Z - 0.85 * s), (X + 0.04 * s, Y, Z - 0.95 * s)], [0.07, 0.05, 0.04, 0.02], leaf, n=4)
GLD = P('#5c4a08', top='#94780c', blotch=0.45, soft=True, freq=1.6); CRMS = P('#7a2030', top='#c04a40', blotch=0.4, soft=True, freq=1.6)
@remake
def bot_arbour(k):  # the arboretum: a golden tree in a clawed bed, two lesser ones beside it
    k.dais(9.4, 5.6, 0.3, 0, 0.6, TKD, 1); trough(k, 0, 0.9, 1.9, 5, 6, rot=0.94); goldtree(k, 0, 0.9, 5.2, 1.5, GLD); [(trough(k, s * 4.1, -0.3, 1.05, 4, 4, rot=0.785), goldtree(k, s * 4.1, -0.3, 2.8, 0.75, LVG if s < 0 else CRMS)) for s in (-1, 1)]
    k.lamp(0, -1.4, 9, '#d070ff'); [k.lamp(s * 4, -1.6, 5, '#d070ff') for s in (-1, 1)]
@remake
def bot_fountain(k):  # the peacekeepers' court: water in a clawed basin, crimson trees at its corners
    k.cyl(3.4, 3.2, 0.5, n=12, paint=TKV); k.cyl(3.05, 3.1, 0.3, (0, 0, 0.5), n=12, paint=TK); k.disc(2.8, (0, 0, 0.74), n=12, paint=G('#4060d0', 0.45));
    for x, y, a in around(6, 3.2, 0.52): k.tube([(x * 1.12, y * 1.12, 0), (x * 1.08, y * 1.08, 1.0), (x * 0.86, y * 0.86, 1.9), (x * 0.66, y * 0.66, 2.2)], [0.36, 0.28, 0.16, 0.02], CLW, n=6)
    k.cyl(0.5, 0.3, 1.4, (0, 0, 0.6), n=8, paint=TK); k.cyl(0.5, 1.2, 0.35, (0, 0, 1.9), n=10, paint=TKV); k.disc(1.08, (0, 0, 2.27), n=10, paint=BLUE); k.crystal(0, 0, 1.6, 0.34, PINK, z=2.2)
    for i in range(8): a = i / 8 * math.tau; k.tube([(math.cos(a) * 1.1, math.sin(a) * 1.1, 2.25), (math.cos(a) * 1.45, math.sin(a) * 1.45, 1.7), (math.cos(a) * 1.6, math.sin(a) * 1.6, 0.75)], [0.09, 0.08, 0.13], G('#80a8ff', 0.4), n=4)
    for x, y, _ in around(4, 5.3, 0.785): trough(k, x, y * 0.86, 0.75, 4, 3, rot=0.785, h=0.7); goldtree(k, x, y * 0.86, 2.4, 0.66, CRMS, 0.6)
    k.lamp(0, -1, 10, '#a080ff')
def cap(k, x, y, h, r, under, top=P('#1c2c58', top='#3a5490', smooth=True, soft=True, blotch=0.35), z=0.7):  # Zangarmarsh's giant fungus: a wide blue brim turned up at the edge, lit cells under it
    ST = P('#22284a', top='#4a5280', smooth=True, blotch=0.35); k.tube([(x, y, z - 0.2), (x + 0.12 * r, y, z + h * 0.4), (x, y, z + h * 0.85), (x, y, z + h)], [r * 0.3, r * 0.2, r * 0.24, r * 0.42], ST, n=8)
    k.cyl(r * 0.4, r * 0.96, r * 0.28, (x, y, z + h - r * 0.1), n=14, paint=under); k.cyl(r * 1.05, r * 0.98, r * 0.12, (x, y, z + h + r * 0.17), n=14, paint=top); k.cyl(r * 0.98, r * 0.28, r * 0.24, (x, y, z + h + r * 0.28), n=14, paint=top); k.ball(r * 0.3, (x, y, z + h + r * 0.48), scale=(1, 1, 0.5), paint=top)
    for i in range(7): a = i / 7 * math.tau; k.ball(r * 0.14, (x + math.cos(a) * r * 0.74, y + math.sin(a) * r * 0.74, z + h + r * 0.03), scale=(1, 1, 0.7), paint=G('#ff8030', 0.5))
@remake
def bot_tanks(k):  # the Splicing Room: Zangar caps grown twice a man's height in a clawed bed, the splicers' bench beside
    UN = P('#6a2c14', top='#c06a30', soft=True); trough(k, 0.3, 0.9, 2.1, 5, 6, rot=0.94); cap(k, 0.9, 1.1, 4.4, 2.5, UN); cap(k, -1.1, 0.4, 2.7, 1.5, UN, P('#5a3020', top='#94583a', smooth=True, soft=True)); cap(k, 1.7, -0.2, 1.3, 0.7, UN)
    for s, L in ((-1, 1.0), (1, 1.0)):
        x = s * 4.2; k.box((2.4, 1.0, 0.14), (x, -0.2, 0.9), paint=WOOD); k.tube([(x - 0.9, -0.2, 0), (x, -0.2, 0.5), (x + 0.9, -0.2, 0.9)], 0.07, WOOD_D, n=4); k.tube([(x + 0.9, -0.2, 0), (x, -0.2, 0.5), (x - 0.9, -0.2, 0.9)], 0.07, WOOD_D, n=4)
        k.cyl(0.2, 0.06, 0.4, (x - 0.6, -0.2, 1.04), n=8, paint=BLUE); k.cyl(0.09, 0.09, 0.3, (x, -0.35, 1.04), n=6, paint=REDC); k.urn(x + 0.6, -0.1, 0.45, BRASS, z=1.04); k.crate(x + s * 0.2, 1.6, 0.9, rot=s * 8); k.crate(x + s * 0.1, 1.6, 0.8, rot=s * -12, z=0.9)
    k.lamp(0, -1.4, 9, '#c070ff'); k.lamp(1, 0.5, 7, '#ff9050')
@remake
def bot_vines(k):  # the bower: spears of red crystal crowding a dark cap in a clawed bed, black briars clawing out between them
    RC = G('#d03038', 0.4); RC2 = G('#ff7868', 0.45); BRI = P('#241418', top='#4a2c30', blotch=0.35); trough(k, 0, 0.0, 1.3, 4, 4, rot=0.785); cap(k, 0, 0.0, 1.9, 1.35, P('#4a1c14', top='#7a3424', soft=True), P('#38201a', top='#64402e', smooth=True, soft=True))
    for i in range(20): x = -4.7 + i * 0.495; d = 1 - (abs(x) / 5.6) ** 2; y = 1.4 + 1.3 * d - 0.5 * (i % 3); k.crystal(x, y, 1.5 + 2.5 * k.u(0.5, 1.0) * (0.6 + 0.4 * abs(x) / 4.7), 0.36 + 0.1 * (i % 3), RC2 if i % 4 == 1 else RC, k.u(4, 22), k.u(-60, 60) + (90 if x > 0 else -90) * 0.4)
    for s in (-1, 1): k.thorn([(s * 4.6, 0.6, -0.1), (s * 4.7, 0.2, 2.2), (s * 3.6, -0.1, 3.8), (s * 2.2, -0.2, 3.6)], 0.32, BRI, 10); k.thorn([(s * 3.2, 1.2, -0.1), (s * 2.8, 0.7, 1.8), (s * 3.6, 0.3, 3.0), (s * 4.6, 0.0, 3.0)], 0.22, BRI, 8); k.thorn([(s * 4.0, -0.4, -0.1), (s * 3.2, -1.5, 0.7), (s * 2.1, -1.9, -0.1)], 0.2, BRI, 6)
    k.lamp(0, 1, 10, '#ff5060'); k.lamp(0, -1.2, 6, '#d060ff')
@remake
def bot_pods(k):  # the Seed Hall: long clawed beds of seed-pods, thick-leaved, splitting to show the light in them
    GP_ = P('#2c5a2c', top='#6a9a48', smooth=True, soft=True, blotch=0.35); IN = G('#b0f060', 0.45)
    for bx, by, n in ((-3.2, 0.6, 2), (0, 1.6, 2), (3.2, 0.6, 2)):
        trough(k, bx, by, 1.15, 5, 5, rot=0.94)
        for i, (dx, dy, h) in enumerate(((0, 0.2, 2.3), (-0.6, -0.4, 1.4), (0.6, -0.35, 1.6))):
            x, y = bx + dx, by + dy; k.ball(1, (x, y, 0.8 + h * 0.45), scale=(h * 0.24, h * 0.24, h * 0.46), paint=IN, sub=2)
            for j in range(5): a = j / 5 * math.tau + 0.63 + i; c, s = math.cos(a), math.sin(a); q = h * 0.27; k.tube([(x + c * q * 0.5, y + s * q * 0.5, 0.8), (x + c * q * 1.15, y + s * q * 1.15, 0.8 + h * 0.4), (x + c * q * 0.75, y + s * q * 0.75, 0.8 + h * 0.85), (x + c * q * 1.2, y + s * q * 1.2, 0.8 + h * 1.05)], [q * 0.35, q * 0.62, q * 0.34, 0.02], GP_ if j % 2 else tone(GP_, 0.8), n=5, flat=(1, 0.45))
    k.lamp(0, -0.6, 9, '#c080ff'); k.lamp(0, 1, 7, '#b0f060')
@remake
def mec_console(k):  # the Calculator's bridge: a crescent of consoles under a ribbed arch, the core turning in it
    k.dais(9.0, 5.4, 0.5, 0, 0.7, TKD, 2)
    for s in (-1, 1): k.tube([(s * 3.4, 2.6, 0.4), (s * 3.9, 2.6, 2.6), (s * 2.8, 2.4, 4.8), (s * 0.7, 2.2, 6.0)], [0.6, 0.46, 0.36, 0.12], CLW, n=7); k.tube([(s * 2.9, 2.3, 0.5), (s * 3.2, 2.2, 2.6), (s * 2.3, 2.0, 4.3)], [0.16, 0.12, 0.03], PINK, n=5); k.crystal(s * 4.6, -0.6, 2.2, 0.4, PINK, s * 6); k.cyl(0.7, 0.55, 0.5, (s * 4.6, -0.6, 0), n=8, paint=TKV); [k.tube([(s * 4.6 + c * 0.7, -0.6 + d * 0.7, 0), (s * 4.6 + c * 0.75, -0.6 + d * 0.75, 0.8), (s * 4.6 + c * 0.45, -0.6 + d * 0.45, 1.3)], [0.14, 0.12, 0.02], CLW, n=5) for c, d, _ in around(4, 1.0, 0.785)]
    k.cyl(0.9, 0.6, 0.6, (0, 2.2, 0.5), n=8, paint=TKV); k.crystal(0, 2.2, 2.6, 0.6, BLUE, z=1.3); [k.hoop(0.95 + 0.1 * j, 0.07, CLW, y=2.2, z=2.1 + 0.55 * j, n=14) for j in range(3)]
    for x, y, r in ((-2.5, 0.4, 40), (0, -0.1, 0), (2.5, 0.4, -40)):
        m = k.mark(); k.box((2.0, 0.8, 0.9), paint=TKV, taper=0.8); k.box((2.2, 1.0, 0.16), (0, -0.05, 0.9), rot=(24, 0, 0), paint=TK); k.box((1.7, 0.62, 0.06), (0, -0.12, 1.06), rot=(24, 0, 0), paint=tone(TKD, 0.7)); [k.box((0.22, 0.14, 0.05), (-0.65 + i * 0.43, -0.22 + 0.24 * (i % 2), 1.05 + 0.1 * (i % 2)), rot=(24, 0, 0), paint=(PINK, BLUE, REDC)[i % 3]) for i in range(4)]; [k.tube([(s * 1.0, 0.1, 0), (s * 1.2, 0, 0.8), (s * 0.95, -0.2, 1.5)], [0.16, 0.12, 0.02], CLW, n=5) for s in (-1, 1)]; k.group(m, (x, y, 0.5), (0, 0, r))
    k.lamp(0, 0, 10, '#c060ff')
# ==== Gruul's Lair and Hyjal ====
@remake
def grl_huts(k):  # the brutes' camp: round huts of hide striped red and black, a fringe of bone hanging from the eaves, tusks through the roof
    HID = P('#6a5a50', top='#a09080', blotch=0.45, soft=True); RED_ = P('#7a2010', top='#c04c20', blotch=0.35, soft=True); DRK = P('#2c211e', top='#4c3a32', blotch=0.35); BN = P('#988468', top='#d4c4a0', blotch=0.3)
    def hut(x, y, s, rot):
        m = k.mark(); k.cyl(1.5, 1.35, 0.9, n=10, paint=DRK); k.cyl(1.62, 1.62, 0.16, (0, 0, 0.0), n=10, paint=BN)
        for i in range(12):
            a = i / 12 * math.tau; k.box((0.72, 0.1, 0.62), (math.cos(a) * 1.46, math.sin(a) * 1.46, 0.25), rot=(0, 0, math.degrees(a) + 90), paint=RED_ if i % 2 else DRK)
            k.tube([(math.cos(a) * 1.95, math.sin(a) * 1.95, 1.12), (math.cos(a) * 2.0, math.sin(a) * 2.0, 0.8), (math.cos(a) * 1.9, math.sin(a) * 1.9, 0.5)], [0.12, 0.09, 0.01], BN, n=4)
        k.cyl(2.05, 1.35, 0.55, (0, 0, 1.0), n=12, paint=HID, jitter=0.05); k.cyl(1.45, 1.4, 0.3, (0, 0, 1.5), n=12, paint=RED_); k.cyl(1.55, 0.5, 0.85, (0, 0, 1.78), n=12, paint=HID, jitter=0.05); k.cyl(0.5, 0.36, 0.3, (0, 0, 2.6), n=8, paint=DRK)
        for i in range(5): a = i / 5 * math.tau + 0.94; c, d = math.cos(a), math.sin(a); k.tube([(c * 0.9, d * 0.9, 1.9), (c * 1.35, d * 1.35, 2.7), (c * 1.1, d * 1.1, 3.4), (c * 0.7, d * 0.7, 3.8)], [0.2, 0.17, 0.1, 0.01], BN, n=5)
        k.box((0.95, 0.3, 1.25), (0, -1.42, 0), paint=BLACK); [k.tube([(q * 0.6, -1.6, 0), (q * 0.62, -1.75, 0.9), (q * 0.2, -1.7, 1.6)], [0.15, 0.13, 0.03], BN, n=5) for q in (-1, 1)]; k.skull(0, -1.95, 1.35, 0.9, BN, horns=True); k.group(m, (x, y, 0), (0, 0, rot), s)
    hut(-3.0, 1.4, 1.08, 14); hut(3.0, 1.7, 0.98, -16); ST = P('#5c3a2c', top='#94644a', blotch=0.4)
    for x, y, h, l in ((-5.2, 2.8, 4.0, 14), (-0.2, 3.4, 4.6, -5), (5.0, 3.2, 3.8, -16), (0.9, 3.8, 3.2, 10)): k.tube([(x, y, -0.1), (x + l * 0.03, y - 0.2, h * 0.5), (x + l * 0.08, y - 0.7, h)], [0.55, 0.34, 0.02], ST, n=6)
    k.cauldron(0, -1.1, 1.15, P('#6c3c1c', top='#a86c34')); [k.cyl(0.42, 0.36, 0.9, (x, y, 0), n=8, paint=DRK) for x, y in ((-1.7, -1.6), (1.6, -1.9))]; [k.disc(0.4, (x, y, 0.92), n=8, paint=HID) for x, y in ((-1.7, -1.6), (1.6, -1.9))]; k.bones(8, 1.0, 3.2, -1.7, 0.4, p=BN); k.lamp(0, -0.8, 9, '#ffb070')
@remake
def hyj_lodge(k):  # the Night Elves' lodge: a red timber hall on steps of carved stone, the great round fan of owl and leaf standing over its door
    RW = P('#5a2a20', top='#8a4a38', blotch=0.35); VT = P('#3a2448', top='#5e4270', up=0.25, blotch=0.3); FAN = P('#5a5024', top='#8e8240', blotch=0.4); GLT = P('#7a6a2c', top='#b8a450', up=0.3); STN = P('#54606a', top='#8a969c', blotch=0.35, var='#4c5c4a'); ML = G('#90d8ff', 0.5)
    k.dais(7.4, 5.0, 0.7, 0, 1.6, STN, 3); [k.box((3.0 + 0.36 * (3 - i), 0.5, 0.24 * (i + 1)), (0, -2.0 + i * 0.42, 0), paint=STN) for i in range(3)]; k.box((5.6, 3.0, 2.3), (0, 2.2, 0.7), paint=RW, taper=0.95)
    for s in (-1, 1): k.tube([(s * 3.0, 0.7, 0.6), (s * 3.1, 0.6, 2.4), (s * 2.7, 0.5, 3.1)], [0.3, 0.24, 0.2], VT, n=7); k.tube([(s * 1.1, 0.5, 0.6), (s * 1.15, 0.45, 2.2), (s * 0.6, 0.45, 2.9)], [0.2, 0.17, 0.12], VT, n=6)
    k.box((1.7, 0.14, 2.0), (0, 0.62, 0.7), paint=P('#5a4224', top='#8a6a3c')); k.tube([(-0.8, 0.52, 2.5), (0, 0.5, 3.0), (0.8, 0.52, 2.5)], 0.12, VT, n=5)
    n = 11  # the fan: ribs of a wheel, leaf between, set up on end
    for i in range(n): a = math.pi * (i + 0.5) / n * 1.16 - 0.08 * math.pi; c, d = math.cos(a), math.sin(a); k.tube([(c * 1.2, 0.95, 3.3 + d * 1.2), (c * 2.2, 0.85, 3.3 + d * 2.2), (c * 3.1, 0.95, 3.3 + d * 3.1)], [0.3, 0.56, 0.5], FAN if i % 2 else tone(FAN, 0.8), n=6, flat=(1, 0.3))
    k.tube([(math.cos(t) * 3.25, 0.85, 3.3 + math.sin(t) * 3.25) for t in [-0.3 + j * 0.268 for j in range(15)]], 0.17, VT, n=6); k.tube([(math.cos(t) * 1.95, 0.6, 3.4 + math.sin(t) * 1.95) for t in [-0.2 + j * 0.254 for j in range(15)]], 0.16, VT, n=6)
    k.ball(0.62, (0, 0.55, 4.0), scale=(0.85, 0.5, 1.25), paint=GLT, sub=2); k.ball(0.4, (0, 0.45, 4.85), scale=(1.1, 0.6, 0.85), paint=GLT, sub=2); k.cyl(0.1, 0.01, 0.3, (0, 0.2, 4.8), rot=(110, 0, 0), n=4, paint=VT); [k.ball(0.1, (s * 0.2, 0.22, 4.92), paint=ML) for s in (-1, 1)]
    for s in (-1, 1): k.tube([(s * 0.4, 0.55, 4.2), (s * 1.1, 0.5, 4.9), (s * 1.6, 0.5, 5.2)], [0.24, 0.34, 0.03], GLT, n=5, flat=(1, 0.4)); k.tube([(s * 0.35, 0.55, 3.8), (s * 1.0, 0.5, 4.0), (s * 1.5, 0.5, 3.8)], [0.2, 0.26, 0.03], GLT, n=5, flat=(1, 0.4)); k.tube([(0, 0.3, 3.25), (s * 1.7, 0.35, 3.0), (s * 3.6, 0.5, 2.75), (s * 4.3, 0.5, 3.1)], [0.3, 0.32, 0.26, 0.05], VT, n=6)
    k.box((6.6, 3.4, 0.24), (0, 2.3, 3.0), paint=VT); k.box((6.2, 3.1, 1.1), (0, 2.4, 3.2), paint=RW, taper=0.55)
    for x, h in ((-4.5, 2.6), (4.4, 2.0)):  # their owl stones, whorls cut in them, and a lamp each side
        m = k.mark(); k.tube([(0, 0, -0.1), (0, 0, h * 0.5), (0, -0.05, h)], [0.62, 0.55, 0.2], STN, n=8); [k.tube([(q * 0.24 + math.cos(b) * 0.2 * (1 - b / 9), -0.5, h * 0.62 + math.sin(b) * 0.2 * (1 - b / 9)) for b in (0, 1, 2, 3, 4, 5, 6)], 0.04, ML, n=4) for q in (-1, 1)]; k.group(m, (x, -0.9, 0), (0, 0, -x * 4))
    for s in (-1, 1): k.tube([(s * 2.6, -1.5, 0), (s * 2.6, -1.5, 1.9)], 0.09, VT, n=5); k.ball(0.26, (s * 2.6, -1.5, 2.2), scale=(1, 1, 1.4), paint=ML); k.cyl(0.4, 0.05, 0.35, (s * 2.6, -1.5, 2.5), n=6, paint=VT); k.lamp(s * 2.6, -1.8, 6, '#90d0ff')
    k.lamp(0, -0.8, 8, '#ffd890')

# ==== Northrend ====
import dg_northrend as _N, dg_ulduar as _U
UW = P('#4c2e1a', top='#7e5232', blotch=0.4, up=0.2); UWD = P('#2c1c14', top='#4a3222', blotch=0.35); USTN = P('#3c342e', top='#665a4e', blotch=0.4); UIR = P('#24222a', top='#4c4854', up=0.35); UGL = P('#6a4a18', top='#b08838', up=0.35)
def knot(k, x, y, z, w, p, n=3):  # a run of vrykul knotwork along a face
    for i in range(n): X = x + (i - (n - 1) / 2) * w / n; [k.tube([(X - w / n * 0.5, y, z - 0.12 * q), (X, y - 0.03, z + 0.14 * q), (X + w / n * 0.5, y, z - 0.12 * q)], 0.05, p, n=4) for q in (-1, 1)]
@remake
def utk_furnace(k):  # the forge of Utgarde: a dragon's head as tall as a house, its jaws the furnace, iron flues climbing off its back, fire spilling out
    HD = P('#4a2412', top='#8a4a24', blotch=0.4, up=0.25); HDD = P('#26140e', top='#46281a', blotch=0.35); HOT = G('#ff6a10', 0.85); GLO = G('#ffc040', 0.9)
    k.dais(8.4, 5.4, 0.4, 0, 0.8, USTN, 1); [k.box((9.0, 0.3, 0.7), (0, -1.75, 0), paint=UW)]; knot(k, 0, -1.93, 0.36, 8.4, UGL, 9)
    k.box((3.6, 2.6, 2.2), (0, 2.0, 0.4), paint=HDD, taper=0.9); k.box((3.4, 2.8, 1.5), (0, 1.8, 3.2), paint=HD, taper=0.78); k.box((2.7, 1.4, 1.0), (0, 0.3, 3.1), paint=HD, taper=0.82)  # skull and snout
    k.box((2.4, 0.3, 1.5), (0, 0.66, 1.5), paint=HOT); k.box((1.5, 0.2, 1.0), (0, 0.55, 1.6), paint=GLO); k.box((2.9, 1.9, 0.6), (0, -0.1, 0.5), paint=HD, taper=0.94); k.box((2.3, 1.7, 0.1), (0, -0.15, 1.1), paint=HOT)
    for s in (-1, 1):
        for i in range(4): k.cyl(0.17, 0.01, 0.75, (s * (0.35 + i * 0.32), -0.35 + i * 0.16, 3.1), rot=(180, 0, 0), n=5, paint=TUSK); k.cyl(0.16, 0.01, 0.6, (s * (0.3 + i * 0.33), -0.9 + i * 0.12, 1.05), n=5, paint=TUSK)
        k.box((0.9, 0.18, 0.34), (s * 0.85, 0.36, 4.0), rot=(0, s * 24, 0), paint=GLO); k.box((1.35, 0.6, 0.35), (s * 0.95, 0.5, 4.3), rot=(0, s * 24, 0), paint=HDD); k.ball(0.17, (s * 0.5, -0.42, 3.95), paint=HDD)
        horn(k, [(s * 1.3, 1.6, 4.3), (s * 2.3, 2.0, 5.2), (s * 2.7, 1.8, 6.4), (s * 2.3, 1.4, 7.2)], 0.42, HDD, 6); [k.cyl(0.24, 0.01, 0.9, (s * 1.6, 1.0 + i * 0.7, 3.6), rot=(0, s * 62, 0), n=4, paint=HDD) for i in range(3)]
        for i, (a, b, h) in enumerate(((0.5, 2.6, 7.0), (1.0, 3.6, 6.2), (1.6, 4.6, 5.0))): k.tube([(s * a, 2.8, 4.3), (s * (a + 0.4), 3.0, h), (s * b, 3.0, h - 0.2), (s * (b + 0.4), 3.0, 0)], [0.3, 0.26, 0.24, 0.24], UIR, n=6)
        k.box((1.0, 1.0, 0.6), (s * 3.5, -0.4, 0.4), paint=UIR, taper=0.8); [k.flame(s * 3.5 + q * 0.28, -0.4, 0.95, 0.6 - 0.14 * abs(q), FIRE, FIRE2) for q in (-1, 0, 1)]; k.lamp(s * 3.5, -1, 6, '#ff9040')
        k.barrel(s * 4.3, 1.6); k.rack(s * 4.5, 0.4, UWD, rot=-s * 24)
    [k.flame(x, y, 1.05, q, FIRE, FIRE2) for x, y, q in ((0, -0.3, 0.9), (-0.7, -0.2, 0.6), (0.7, -0.3, 0.65))]; k.tube([(0, -0.9, 0.9), (0, -1.5, 0.5), (0.2, -2.3, 0.12)], [0.5, 0.42, 0.6], HOT, n=6, flat=(1, 0.4)); k.lamp(0, -1.6, 13, '#ff8030')
@remake
def utp_ballista(k):  # the Eagle's Eye: harpoon guns with a dragon's jaws, each on its ribbed drum, chains running back to the wall
    BZ = P('#4c321c', top='#8a623a', up=0.35, blotch=0.3); BD = P('#2c1e14', top='#50382a', up=0.3); STO = P('#6a563c', top='#9c8460', blotch=0.35)
    def gun(x, y, r, s):
        m = k.mark(); k.cyl(1.3, 1.45, 0.9, n=12, paint=STO); [k.cyl(1.52, 1.52, 0.14, (0, 0, z), n=12, paint=BZ) for z in (0.05, 0.8)]; [k.box((0.14, 0.1, 0.7), (math.cos(a) * 1.4, math.sin(a) * 1.4, 0.15), rot=(0, 0, math.degrees(a) + 90), paint=BZ) for a in [i / 10 * math.tau for i in range(10)]]
        k.cyl(0.6, 0.42, 0.9, (0, 0, 0.9), n=10, paint=BD); k.cyl(0.52, 0.52, 0.16, (0, 0, 1.75), n=10, paint=BZ)
        k.box((0.75, 2.0, 0.8), (0, 0.3, 1.9), paint=BZ, taper=0.86); k.gear(0.42, 0.4, 2.3, 0.36, 0.14, UGL, (0, 90, 0), 8, BD); k.gear(-0.42, 0.4, 2.3, 0.36, 0.14, UGL, (0, 90, 0), 8, BD)
        k.box((0.66, 1.3, 0.42), (0, -1.15, 2.42), rot=(-6, 0, 0), paint=BZ, taper=0.75); k.box((0.56, 1.1, 0.24), (0, -1.0, 1.72), rot=(12, 0, 0), paint=BZ); [k.cyl(0.07, 0.01, 0.26, (q * 0.22, -1.6 + i * 0.3, 2.45), rot=(180, 0, 0), n=4, paint=TUSK) for q in (-1, 1) for i in range(3)]; [k.ball(0.09, (q * 0.3, -0.7, 2.86), paint=FIRE2) for q in (-1, 1)]
        for q in (-1, 1): k.tube([(q * 0.3, -0.4, 2.8), (q * 0.6, 0.6, 3.3), (q * 0.5, 1.6, 3.5)], [0.2, 0.26, 0.02], BZ, n=5, flat=(0.4, 1)); k.tube([(q * 0.35, 0.4, 2.4), (q * 0.75, 1.4, 2.6), (q * 0.6, 2.2, 2.4)], [0.2, 0.22, 0.02], BZ, n=5, flat=(0.4, 1))
        k.cyl(0.09, 0.09, 3.0, (0, -0.2, 2.15), rot=(90, 0, 0), n=6, paint=STEEL); k.cyl(0.24, 0.01, 0.7, (0, -3.15, 2.15), rot=(90, 0, 0), n=4, paint=STEEL); [k.tube([(q * 0.05, -3.1, 2.15), (q * 0.35, -2.75, 2.15)], [0.09, 0.02], STEEL, n=4) for q in (-1, 1)]
        k.group(m, (x, y, 0), (0, 0, r), s)
    gun(-3.2, 1.2, -10, 1.0); gun(3.2, 1.2, 10, 1.0); [k.chain((s * 3.2, 2.6, 2.2), (s * 1.2, 3.4, 0.2), UIR, 0.1, 0.5) for s in (-1, 1)]
    m = k.mark(); [(k.cyl(0.07, 0.07, 3.0, (x, 0, 0.2 + z * 0.3), rot=(0, 90, 0), n=5, paint=STEEL), k.cyl(0.18, 0.01, 0.5, (x + 3.0, 0, 0.2 + z * 0.3), rot=(0, 90, 0), n=4, paint=STEEL)) for z in range(3) for x in (-1.7 + z * 0.12,)]; k.box((0.3, 0.6, 1.0), (-0.9, 0, 0), paint=UWD); k.box((0.3, 0.6, 1.0), (0.6, 0, 0), paint=UWD); k.group(m, (0, 2.6, 0)); k.banner(0, 3.6, 4.6, 1.7, P('#1c3050', top='#34507a', soft=True), UWD, UGL); k.lamp(0, 0, 8, '#ffc080')
@remake
def utp_hoard(k):  # the king's hoard: gold drifted deep on two carved timber stages, a stair of flags between, statues and strongboxes half buried
    GO = P('#743800', top='#a85c00', blotch=0.5, var='#8a4a00', freq=3, up=0.2); GOL = G('#d08c10', 0.3); MB = P('#6a6254', top='#a09680', blotch=0.3)
    k.box((1.9, 5.6, 0.14), (0, 0.4, 0), paint=P('#5a2c1c', top='#84462e', blotch=0.4)); [k.box((1.8, 0.05, 0.03), (0, -2.0 + i * 0.7, 0.14), paint=UWD) for i in range(7)]
    for s in (-1, 1):
        k.box((3.5, 5.0, 0.9), (s * 2.85, 0.7, 0), paint=UW); k.box((3.7, 5.2, 0.18), (s * 2.85, 0.7, 0.86), paint=UWD); knot(k, s * 2.85, -1.86, 0.45, 3.2, UGL, 4)
        for y, h, r in ((1.9, 1.15, 1.5), (0.1, 0.9, 1.35), (-1.0, 0.55, 0.9)): k.ball(1, (s * (2.9 + 0.2 * (y > 1)), y, 0.95), scale=(r * 1.05, r * 0.95, h), paint=GO, sub=2, jitter=0.08)
        for i in range(64): a = i * 2.4; r = 1.6 * ((i + 0.5) / 64) ** 0.5; X, Y = s * 2.9 + math.cos(a) * r, 0.5 + math.sin(a) * r * 1.35; k.cyl(0.17, 0.17, 0.05, (X, Y, 1.08 + 0.95 * (1 - (r / 1.75) ** 2)), rot=(k.u(-40, 10), k.u(-30, 30), 0), n=7, paint=GOL)
        k.box((0.12, 5.0, 0.12), (s * 1.1, 0.7, 1.6), paint=UWD); [k.box((0.14, 0.14, 0.75), (s * 1.1, -1.7 + i * 1.2, 0.95), paint=UW) for i in range(5)]
        k.statue(s * 3.6, 2.6, 2.6, MB, GOL, rot=-s * 18, weapon='spear' if s > 0 else 'sword', plinth=0.9, z=1.0)
        m = k.mark(); k.chest(0, 0, UW, GOL, open_=True, s=1.05); k.group(m, (s * 2.4, -0.9, 1.35), (6, 0, s * 20)); k.urn(s * 3.9, -0.4, 0.8, GOL, z=1.4); k.urn(s * 1.9, 0.9, 0.6, P('#2c5a6a', top='#5a96a8'), z=1.6)
        k.ball(0.2, (s * 3.1, -1.1, 1.5), paint=RED); k.ball(0.17, (s * 2.4, 1.2, 1.95), paint=G('#50c0ff', 0.4)); m = k.mark(); k.tube([(0, 0, 0), (0, 0, 1.5)], 0.06, STEEL, n=4); k.box((0.6, 0.1, 0.1), (0, 0, 1.05), paint=GOL); k.group(m, (s * 3.4, 0.6, 1.5), (12, s * 18, 0)); m = k.mark(); k.cyl(0.55, 0.55, 0.12, rot=(90, 0, 0), n=12, paint=UGL); k.cyl(0.18, 0.05, 0.16, (0, -0.1, 0), rot=(90, 0, 0), n=8, paint=GOL); k.group(m, (s * 4.0, 0.9, 1.9), (-24, 0, s * 12))
        k.tube([(s * 1.1, -1.9, 0), (s * 1.1, -1.9, 2.2)], 0.08, UIR, n=5); k.flame(s * 1.1, -1.9, 2.2, 0.28)
    k.lamp(0, -3.2, 5, '#a86a28')
AZB = P('#1e2c54', top='#3e5490', blotch=0.35, up=0.2); AZBD = P('#141c38', top='#2a3862', blotch=0.35); AZO = P('#4c1c08', top='#863a12', up=0.3, blotch=0.35); AZY = P('#40280a', top='#745018', up=0.3); JD = G('#28d890', 0.5); EMB = G('#ff7428', 0.55)
def lattice(k, x, y, z, w, h, p, frame):  # a nerubian window: light behind a net of bronze
    k.box((w, 0.12, h), (x, y, z), paint=p); [k.tube([(x + a * w, y - 0.1, z + b * h), (x + c * w, y - 0.1, z + d * h)], 0.055, frame, n=4) for a, b, c, d in ((-0.5, 0.25, 0, 0.5), (0, 0.5, 0.5, 0.25), (-0.5, 0.75, 0, 0.5), (0, 0.5, 0.5, 0.75), (0, 0.5, 0, 1), (0, 0.5, 0, 0))]
    [k.tube([(x + s * w * 0.5, y - 0.1, z), (x + s * w * 0.62, y - 0.14, z + h * 0.55), (x + s * w * 0.3, y - 0.12, z + h * 1.08), (x, y - 0.12, z + h * 1.22)], 0.12, frame, n=5) for s in (-1, 1)]
def spiderlimb(k, pts, r, p=AZBD): k.tube(pts, [r * q for q in (1.0, 0.8, 0.75, 0.05)[:len(pts)]], p, n=6)
@remake
def azn_gate(k):  # the gate of Azjol-Nerub: a dark blue wall, the bronze door set in it like a spider standing, green windows over, small towers either side
    k.dais(9.0, 3.2, 0.3, 0, 1.2, AZBD, 1); k.box((6.2, 1.2, 3.6), (0, 2.2, 0.3), paint=AZB, taper=0.94); k.box((6.5, 1.5, 0.3), (0, 2.2, 3.9), paint=AZY); k.box((3.2, 1.2, 1.5), (0, 2.3, 4.2), paint=AZB, taper=0.7)
    k.cyl(1.55, 1.55, 0.4, (0, 1.6, 1.9), rot=(90, 0, 0), n=6, paint=AZO); k.cyl(1.05, 1.05, 0.42, (0, 1.55, 1.7), rot=(90, 0, 0), n=6, paint=AZBD); k.cyl(0.8, 0.8, 0.44, (0, 1.5, 1.6), rot=(90, 0, 0), n=6, paint=JD); k.box((1.3, 0.2, 1.0), (0, 1.25, 0.3), paint=BLACK)
    k.ball(0.55, (0, 1.2, 3.5), scale=(1, 0.6, 1.2), paint=AZO, sub=2); k.box((0.3, 0.1, 0.7), (0, 0.85, 3.2), paint=JD); k.dia(0.4, 0, 1.0, 4.3, JD, 0.1)
    for s in (-1, 1):
        for i, (a, b, c) in enumerate(((1.2, 2.3, 4.7), (1.6, 2.7, 3.7), (1.5, 2.6, 2.7))): spiderlimb(k, [(s * 0.4, 1.3, 3.3 - i * 0.6), (s * a, 1.0, c), (s * b, 0.9, c - 0.9), (s * (b - 0.3), 0.8, c - 2.0 + i * 0.3)], 0.22, AZO if i % 2 == 0 else AZY)
        lattice(k, s * 0.75, 1.65, 4.6, 0.55, 0.9, JD, AZY); k.box((1.5, 1.5, 2.9), (s * 4.3, 1.4, 0.2), paint=AZO, taper=0.9); k.box((1.1, 0.1, 1.2), (s * 4.3, 0.66, 0.35), paint=BLACK); k.box((1.8, 1.8, 0.24), (s * 4.3, 1.4, 3.0), paint=AZY); k.cyl(1.0, 0.7, 1.0, (s * 4.3, 1.4, 3.2), rot=(0, 0, 45), n=4, paint=AZB); lattice(k, s * 4.3, 0.75, 3.2, 0.9, 0.7, JD, AZY)
        [k.cyl(0.14, 0.01, 1.1, (s * 4.3 + q * 0.75, 0.8, 3.1), rot=(0, q * 12, 0), n=4, paint=AZBD) for q in (-1, 1)]; k.ball(0.14, (s * 3.75, 0.6, 1.9), paint=EMB); k.ball(0.14, (s * 4.85, 0.6, 1.9), paint=EMB)
        k.box((0.9, 0.9, 0.8), (s * 1.9, -1.0, 0), paint=AZO); k.cyl(0.72, 0.02, 0.95, (s * 1.9, -1.0, 0.8), rot=(0, 0, 45), n=4, paint=AZY); k.dia(0.22, s * 1.9, -1.5, 0.45, JD, 0.08)
    [k.box((2.8, 0.45, 0.14 * (i + 1)), (0, -0.9 + i * 0.42, 0), paint=AZB) for i in range(3)]; k.lamp(0, 0, 5, '#a0d0c0'); [k.lamp(s * 4.3, -0.2, 5, '#ff9050') for s in (-1, 1)]
@remake
def ahk_altar(k):  # the Fallen Temple: storeys of blue stone under upturned bronze eaves, horned at every corner, tall ember windows, a tongue of web down the front
    k.dais(9.2, 6.0, 0.35, 0, 0.8, AZBD, 1); k.box((8.2, 4.6, 0.9), (0, 1.4, 0.3), paint=AZB, taper=0.96); k.box((8.6, 5.0, 0.26), (0, 1.4, 1.15), paint=AZO); [k.dia(0.26, -3.4 + i * 1.13, -0.98, 0.72, AZY, 0.06) for i in range(7) if i != 3]
    for w, d, h, z in ((5.8, 3.0, 1.5, 1.4), (4.4, 2.3, 1.2, 3.15), (2.8, 1.6, 0.9, 4.6)):
        k.box((w, d, h), (0, 1.9, z), paint=AZB, taper=0.94); k.box((w + 0.9, d + 0.8, 0.24), (0, 1.9, z + h), paint=AZO)
        for s in (-1, 1): horn(k, [(s * (w / 2 + 0.2), 1.9 - d / 2, z + h + 0.1), (s * (w / 2 + 0.85), 1.9 - d / 2 - 0.2, z + h + 0.35), (s * (w / 2 + 0.95), 1.9 - d / 2 - 0.2, z + h + 1.3)], 0.2, AZBD, 5); k.box((0.3, 0.3, h), (s * w * 0.46, 1.9 - d / 2, z), paint=AZO)
    k.box((1.2, 0.5, 3.6), (0, 0.35, 1.2), paint=AZO); k.cyl(0.95, 0.02, 1.3, (0, 0.5, 4.8), rot=(0, 0, 45), n=4, paint=AZO); k.box((0.75, 0.1, 1.9), (0, 0.08, 1.4), paint=BLACK); lattice(k, 0, 0.08, 3.5, 0.7, 0.8, JD, AZY)
    for s in (-1, 1): lattice(k, s * 1.75, 0.32, 1.6, 0.85, 0.95, EMB, AZO); lattice(k, s * 1.4, 0.7, 3.3, 0.6, 0.65, EMB, AZO); k.tube([(s * 2.0, 1.8, 5.6), (s * 1.6, 1.8, 6.4), (s * 0.7, 1.8, 6.9)], [0.24, 0.17, 0.02], AZBD, n=5); k.box((0.8, 0.8, 2.0), (s * 3.6, -0.4, 1.3), paint=AZO, taper=0.86); k.cyl(0.7, 0.02, 1.0, (s * 3.6, -0.4, 3.3), rot=(0, 0, 45), n=4, paint=AZBD); lattice(k, s * 3.6, -0.86, 1.7, 0.45, 0.9, EMB, AZY); k.lamp(s * 2.6, -1.2, 6, '#ff9048')
    WB = P('#7a7490', top='#b8b2cc', soft=True, smooth=True)
    for i in range(6): x = -0.9 + i * 0.36; k.tube([(x * 0.6, -0.1, 1.5), (x * 0.8, -1.15, 1.5), (x * 1.3, -2.5, 0.38)], 0.045, WB, n=4)
    for t in range(6): y = -1.2 - t * 0.24; z = 1.47 - t * 0.2; w = 0.62 + t * 0.11; k.tube([(-w, y, z), (0, y - 0.05, z - 0.08), (w, y, z)], 0.035, WB, n=4)
    k.lamp(0, -0.8, 8, '#a070ff')
@remake
def ahk_nursery(k):  # Nadox's nursery: ember windows curved in like ribs about a great cocoon, slung on ropes of silk, eggs heaped beneath
    CO = P('#3c3450', top='#6c6288', smooth=True, soft=True, blotch=0.35); EG = P('#463c58', top='#786a90', smooth=True, blotch=0.35); SK = P('#8c86a4', top='#c4bed6', soft=True); k.dais(8.4, 4.8, 0.3, 0, 0.9, AZBD, 1, 10)
    for x, y, r in ((-3.3, 1.6, 34), (0, 2.8, 0), (3.3, 1.6, -34)): m = k.mark(); k.box((2.5, 0.5, 3.6), paint=AZB); k.box((2.7, 0.7, 0.3), (0, 0, 3.6), paint=AZO); lattice(k, 0, -0.3, 0.7, 1.5, 2.1, EMB, AZO); [k.tube([(s * 1.25, -0.2, 0), (s * 1.4, -0.4, 2.0), (s * 1.1, -0.9, 3.8), (s * 0.7, -1.6, 4.9)], [0.3, 0.26, 0.2, 0.03], AZO, n=6) for s in (-1, 1)]; k.group(m, (x, y, 0.2), (0, 0, r)); k.lamp(x * 0.9, y - 1.4, 5, '#ff8040')
    k.ball(1, (0, 0.5, 3.4), scale=(1.05, 1.0, 1.55), paint=CO, sub=3, jitter=0.04); [k.tube([(math.cos(a) * 1.07 * math.sin(t), 0.5 + math.sin(a) * 1.02 * math.sin(t), 3.4 + 1.58 * math.cos(t)) for a, t in [(j * 0.62 + i * 1.57, 0.35 + j * 0.27) for j in range(10)]], 0.045, SK, n=4) for i in range(4)]
    for x, y, z in ((-2.9, 1.5, 3.95), (2.9, 1.5, 3.95), (0.1, 2.75, 3.95), (-1.2, -0.6, 0.3), (1.3, -0.5, 0.3)): k.tube([(x * 0.12, 0.5, 4.7 if z > 3 else 2.1), (x * 0.55, 0.5 + (y - 0.5) * 0.55, (4.7 if z > 3 else 2.1) * 0.5 + z * 0.5 - 0.15), (x, y, z)], [0.13, 0.05, 0.09], SK, n=4)
    for i in range(15): a = i * 2.4; r = 0.4 + 2.2 * (i / 15) ** 0.6; q = k.u(0.32, 0.55); k.ball(1, (math.cos(a) * r * 1.35, -0.4 + math.sin(a) * r * 0.6, q * 0.9 + 0.2), scale=(q * 0.8, q * 0.8, q * 1.15), paint=EG if i % 4 else CO, sub=2)
    k.lamp(0, -1.0, 8, '#a080ff')
# ---- Ulduar's halls ----
@remake
def hol_globe(k):  # the Terrestrial Watchtower: a globe of gold wire about a turning galaxy, over a round of old bronze steps, moons on their arms
    BR = P('#4c3a22', top='#8a7044', blotch=0.35, up=0.25); GO = P('#a87420', top='#f0c454', up=0.3); GRN = P('#2a4438', top='#4e7462', blotch=0.35); k.dais(9.0, 9.0, 0.8, p=BR, n=3, round_=18); k.cyl(2.2, 1.5, 0.6, (0, 0, 0.8), n=14, paint=GRN); k.hoop(1.6, 0.13, GO, z=1.42)
    c = 4.4; R = 2.75; k.ball(R * 0.93, (0, 0, c), paint=G('#16305c', 0.35), sub=3); k.cyl(0.5, 1.5, 0.35, (0, 0, 1.4), n=12, paint=G('#ffe8a0', 0.6))
    for j in range(3):
        for q, w, p in ((1.0, 0.14, G('#7ab8f0', 0.55)), (0.94, 0.08, G('#e8f4ff', 0.65))): k.tube([(lambda r, a: (math.cos(a) * r, -(R * R * 0.93 - r * r) ** 0.5, c + math.sin(a) * r * 0.82))(0.2 + 0.32 * i, j * 2.094 + i * 0.62 * q) for i in range(6)], [w * 1.7, w * 1.5, w * 1.2, w, w * 0.7, 0.02], p, n=5)
    k.ball(0.42, (0, -R * 0.93, c), scale=(1, 0.4, 0.85), paint=G('#ffffff', 0.7), sub=2)
    for a in (0, 45, 90, 135): m = k.mark(); k.hoop(R, 0.055, GO, n=26); k.group(m, rot=(90, 0, a)); k.group(m, (0, 0, c))
    for z in (-0.6, 0, 0.6): k.hoop(R * (1 - z * z) ** 0.5, 0.055 if z else 0.12, GO, z=c + R * z, n=26)
    for i in range(12): a, t = i * 2.4, -0.7 + 1.4 * i / 11; r = R * (1 - t * t) ** 0.5; k.ball(0.1, (math.cos(a) * r, math.sin(a) * r, c + R * t), paint=GO)
    for x, y, a in around(4, 3.9, 0.785): k.box((0.9, 0.9, 1.0), (x, y, 0.3), rot=(0, 0, a), paint=BR, taper=0.85); k.ball(0.42, (x, y, 1.6), paint=G('#40e0a0', 0.45), sub=2); [k.tube([(x + math.cos(b) * 0.4, y + math.sin(b) * 0.4, 1.2), (x + math.cos(b) * 0.52, y + math.sin(b) * 0.52, 1.7), (x + math.cos(b) * 0.2, y + math.sin(b) * 0.2, 2.1)], [0.1, 0.08, 0.02], GO, n=4) for b in (0.5, 2.6, 4.7)]
    k.tube([(R, 0.2, c), (3.4, 0.3, c + 0.4), (4.0, 0.3, c + 0.8)], 0.06, GO, n=4); k.ball(0.44, (4.1, 0.3, c + 0.9), paint=P('#6a7480', top='#a8b4c0', smooth=True), sub=2); k.lamp(0, -2.4, 12, '#ffe090'); k.lamp(0, 1, 8, '#80b0ff')
# ---- the Culling of Stratholme ----
STW = P('#4a3020', top='#7a5438', blotch=0.4); STD = P('#2e2018', top='#4e3826', blotch=0.35); NVY = P('#1c2844', top='#364a74', soft=True, blotch=0.35); PLM = P('#52182c', top='#84304c', soft=True, blotch=0.35); CRM = P('#7c7058', top='#b4a684', soft=True, blotch=0.3); PNE = P('#1e3c34', top='#386456', soft=True, blotch=0.3); LGHT = G('#ffd070', 0.7)
def awning(k, x0, x1, y0, y1, z0, z1, p, q=None, n=8, posts=True, sag=0.2):  # cloth stretched back and up on poles, in stripes, its front edge cut in points
    for i in range(n):
        a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n; f = lambda x, t: z0 + (z1 - z0) * t - sag * math.sin((x - x0) / (x1 - x0) * math.pi) * (0.5 + 0.5 * math.sin(t * math.pi))
        V = [(x, y0 + (y1 - y0) * j / 3, f(x, j / 3)) for j in range(4) for x in (a, b)]; c = p if (i % 2 == 0 or q is None) else q; k.sheet(V, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(3)], c)
        m = (a + b) / 2; k.tube([(m, y0 - 0.02, f(m, 0) + 0.02), (m, y0 - 0.05, f(m, 0) - 0.22), (m, y0 - 0.02, f(m, 0) - 0.45)], [(x1 - x0) / n * 0.55, (x1 - x0) / n * 0.4, 0.02], c, n=4, flat=(1, 0.15))
    if posts: [k.tube([(x, y, 0), (x, y, z)], 0.1, STD, n=5) for x in (x0 + 0.1, x1 - 0.1) for y, z in ((y0 + 0.05, z0), (y1 - 0.05, z1))]
def streetlamp(k, x, y, h=3.4): k.box((0.5, 0.5, 0.3), (x, y, 0), paint=STD); k.tube([(x, y, 0.2), (x, y, h)], 0.09, IRON, n=6); k.cyl(0.26, 0.2, 0.5, (x, y, h), n=6, paint=LGHT); k.cyl(0.36, 0.05, 0.3, (x, y, h + 0.5), n=6, paint=IRON); [k.box((0.05, 0.05, 0.5), (x + a * 0.24, y + b * 0.24, h), paint=IRON) for a, b, _ in around(3, 1.0)]; k.lamp(x, y - 0.4, 7, '#ffc870')
@remake
def cul_market(k):  # Market Row: a navy awning over the stalls, a striped tent, tables under plum cloths, rugs laid out to sell, washing on a line
    awning(k, -5.0, -1.2, 0.4, 3.2, 2.5, 3.3, NVY); awning(k, 1.6, 5.0, 0.6, 3.2, 2.3, 3.1, PNE, CRM)
    def table(x, y, w, d, c, r):
        m = k.mark(); k.box((w, d, 0.12), (0, 0, 0.92), paint=c); k.box((w * 1.04, d * 1.06, 0.6), (0, 0, 0.36), paint=c, taper=0.95); [k.tube([(-w / 2 + (i + 0.5) * w / 6, -d * 0.52, 0.9), (-w / 2 + (i + 0.5) * w / 6, -d * 0.57, 0.3)], [0.09, 0.15], tone(c, 0.8), n=4) for i in range(6)]; k.group(m, (x, y, 0), (0, 0, r))
    table(-3.2, 0.9, 2.6, 1.2, PLM, 4); table(3.2, 1.2, 2.3, 1.1, P('#5a4020', top='#8c6a3a', soft=True), -5); table(0.3, -0.9, 2.3, 1.2, PLM, -10)
    for i, (x, y) in enumerate(((-4.0, 0.8), (-3.4, 1.0), (-2.8, 0.8), (-2.3, 1.1), (2.5, 1.1), (3.1, 1.3), (3.8, 1.1), (-0.2, -0.8), (0.5, -1.0))): k.ball(0.19, (x, y, 1.16), paint=(P('#a83020'), P('#c89a38'), P('#5a8a34'))[i % 3]) if i % 2 else k.urn(x, y, 0.42, (BRASS, P('#3a5a74', top='#6088a4'))[i % 4 // 2], z=1.04)
    k.rug(2.0, 1.2, P('#7a1c18', top='#a83c2c', soft=True), P('#8a6a30', top='#b8964c', soft=True), 2.6, -1.3, rot=-8); k.rug(1.4, 0.9, PNE, P('#8a6a30', top='#b8964c', soft=True), -2.6, -1.2, rot=10); streetlamp(k, -0.2, 1.4, 3.4)
    m = k.mark(); [k.sheet([(math.cos(a) * 1.1, math.sin(a) * 1.1, 0), (math.cos(b) * 1.1, math.sin(b) * 1.1, 0), (math.cos(b) * 1.0, math.sin(b) * 1.0, 1.6), (math.cos(a) * 1.0, math.sin(a) * 1.0, 1.6), (0, 0, 2.7)], [(0, 1, 2, 3), (3, 2, 4)], PNE if i % 2 else CRM) for i in range(10) for a, b in ((i / 10 * math.tau, (i + 1) / 10 * math.tau),)]; k.ball(0.12, (0, 0, 2.75), paint=GOLD); k.group(m, (0.4, 3.0, 0))
    k.crate(-5.0, -0.3, 0.9, rot=8); k.crate(-4.9, -0.3, 0.7, rot=-12, z=0.9); k.barrel(5.0, -0.1); k.bench(-1.2, -1.9, 1.5, rot=14); k.tube([(-1.2, 3.3, 3.6), (0.4, 3.4, 3.35), (1.7, 3.3, 3.5)], 0.03, ROPEY, n=3); [k.box((0.4, 0.05, 0.7), (-0.8 + i * 0.6, 3.35, 2.72 + 0.05 * (i % 2)), paint=(PLM, NVY, PNE, CRM)[i]) for i in range(4)]; k.lamp(-3, 0, 6, '#ffb870'); k.lamp(3.2, 0, 6, '#ffb870')
@remake
def cul_festival(k):  # Festival Lane: strings of flags from post to post, guild signs on their brackets, a tree in its box, a well and a trestle
    for x, y in ((-4.4, 1.8), (0, 3.0), (4.4, 1.8)): k.box((0.8, 0.8, 0.9), (x, y, 0), paint=GST_); k.tube([(x, y, 0.8), (x, y, 5.0)], 0.17, STW, n=6); k.ball(0.22, (x, y, 5.1), paint=GOLD)
    for a, b in (((-4.4, 1.8, 4.8), (0, 3.0, 4.9)), ((0, 3.0, 4.9), (4.4, 1.8, 4.8)), ((-4.4, 1.8, 3.9), (4.4, 1.8, 3.9))):
        f = lambda t: tuple(a[i] + (b[i] - a[i]) * t for i in range(2)) + (a[2] + (b[2] - a[2]) * t - 0.8 * 4 * t * (1 - t) * 0.8,); k.tube([f(i / 10) for i in range(11)], 0.035, ROPEY, n=4)
        for i in range(9): x, y, z = f((i + 0.5) / 9); k.tube([(x, y - 0.02, z), (x, y - 0.04, z - 0.25), (x, y - 0.02, z - 0.55)], [0.22, 0.13, 0.01], (NVY, CRM, P('#7a5418', top='#b8862c', soft=True), PLM)[i % 4], n=4, flat=(1, 0.15))
    for s, c in ((-1, P('#5a1c16', top='#8c3426')), (1, P('#1c1c20', top='#3c3c44'))): k.tube([(s * 4.4, 1.7, 3.1), (s * 3.0, 1.5, 3.1)], 0.1, STW, n=5); [k.chain((s * (3.2 + i * 0.75), 1.5, 3.1), (s * (3.2 + i * 0.75), 1.5, 2.75)) for i in (0, 1)]; k.box((1.15, 0.14, 1.1), (s * 3.58, 1.5, 1.65), paint=STW); k.box((0.95, 0.06, 0.9), (s * 3.58, 1.4, 1.75), paint=c); [k.box((0.13, 0.05, 0.62), (s * 3.58, 1.36, 1.89), rot=(0, r, 0), paint=GOLD) for r in ((0, 45, 90, 135) if s < 0 else (30, -30))]
    GRE = P('#3c4a18', top='#6c7c2c', blotch=0.45, soft=True); k.box((1.9, 1.9, 0.7), (0, 1.2, 0), paint=GST_); k.box((1.5, 1.5, 0.12), (0, 1.2, 0.64), paint=P('#3a2a1c')); k.tube([(0, 1.2, 0.6), (0.1, 1.2, 1.7), (-0.05, 1.2, 2.6)], [0.22, 0.16, 0.12], STW, n=6); [k.ball(1, (x, 1.2 + y, z), scale=(r, r * 0.9, r * 0.75), paint=GRE if i % 2 else tone(GRE, 0.8), sub=2, jitter=0.12) for i, (x, y, z, r) in enumerate(((-0.6, 0, 2.7, 0.8), (0.6, 0.1, 2.8, 0.85), (0, -0.3, 3.3, 0.85), (0.1, 0.5, 2.6, 0.7)))]
    k.table(-2.6, -0.5, 2.4, 0.9, STW, rot=8); k.bench(-2.7, -1.4, 2.0, STW, rot=8); [k.cyl(0.1, 0.12, 0.26, (-3.2 + i * 0.5, -0.5 + 0.1 * (i % 2), 0.87), n=7, paint=BRASS) for i in range(4)]; k.ball(0.24, (-1.8, -0.4, 1.0), scale=(1.4, 0.9, 0.7), paint=P('#8a4a1c')); k.barrel(-4.4, -0.2); k.barrel(-4.0, 0.5, s=0.8)
    k.cyl(0.95, 0.9, 0.8, (2.8, -0.7, 0), n=10, paint=GST_); k.disc(0.72, (2.8, -0.7, 0.81), n=10, paint=P('#101820', dark=1)); [k.tube([(2.8 + s * 0.8, -0.7, 0.6), (2.8 + s * 0.8, -0.7, 2.3)], 0.09, STW, n=5) for s in (-1, 1)]; k.box((2.3, 1.6, 0.14), (2.8, -0.9, 2.35), rot=(24, 0, 0), paint=STD); k.box((2.3, 1.6, 0.14), (2.8, -0.1 - 0.1, 2.35), rot=(-24, 0, 0), paint=STD); streetlamp(k, 4.9, -0.6, 3.2); k.lamp(0, -0.6, 8, '#ffb870')
GST_ = P('#4a4644', top='#78726c', blotch=0.4, var='#4a3e44')
# ---- Icecrown's halls: black iron, eyes of fire, soul light ----
IKN = P('#15202a', top='#33485a', up=0.35, blotch=0.3); IKD = P('#0e151c', top='#22303c', up=0.3); IKG = P('#3a3620', top='#6a6440', up=0.3); SL = G('#38b8f0', 0.55); SLW = G('#b8f0ff', 0.65); EYEF = G('#ff8020', 0.8)
def soultower(k, x, y, h, s=1.0, fire=True):  # the Forge's furnaces: a horned helm as tall as a tower, eyes alight, a grate at its brow
    m = k.mark(); k.box((2.0, 2.0, 0.5), paint=IKD); k.box((1.6, 1.6, h * 0.55), (0, 0, 0.4), paint=IKN, taper=0.9); k.box((1.75, 1.75, h * 0.34), (0, 0, h * 0.5), paint=IKN, taper=0.72); k.box((1.0, 0.2, h * 0.2), (0, -0.72, h * 0.27 + 0.1), paint=IKD)
    k.tube([(0, -0.95, h * 0.78), (0, -1.05, h * 0.6), (0, -1.0, h * 0.36)], [0.2, 0.17, 0.03], IKD, n=4)
    for q in (-1, 1):
        k.box((0.6, 0.12, 0.22), (q * 0.42, -0.86, h * 0.55), rot=(0, q * 28, 0), paint=EYEF); k.box((0.8, 0.24, 0.16), (q * 0.46, -0.9, h * 0.62), rot=(0, q * 28, 0), paint=IKD)
        for i, (a, z) in enumerate(((0.8, 0.98), (1.15, 0.84), (1.2, 0.62))): k.tube([(q * 0.7, 0.1 * i, h * (z - 0.24)), (q * a, 0.0, h * (z - 0.08)), (q * (a - 0.1), -0.1, h * (z + 0.1)), (q * (a - 0.4), -0.1, h * (z + 0.22))], [0.24, 0.2, 0.12, 0.01], IKN, n=5)
        k.box((0.3, 0.3, h * 0.5), (q * 0.78, -0.7, 0.4), paint=IKG, taper=0.7)
    if fire: k.box((1.0, 1.0, 0.3), (0, 0, h * 0.82), paint=EYEF); [k.flame(a * 0.3, b * 0.3, h * 0.86, 0.55, G('#ff5030', 0.8), FIRE2) for a, b in ((0, 0), (-1, 0.3), (1, 0.2))]
    k.group(m, (x, y, 0), (0, 0, 0), s)
@remake
def fos_forge(k):  # the Lost Ledge: a walk of grated bronze between two burning towers, chains hung across
    soultower(k, -3.1, 1.6, 6.0); soultower(k, 3.1, 1.6, 6.0); k.box((2.4, 4.6, 0.3), (0, 0.2, 0), paint=IKG); [k.box((2.0, 0.08, 0.05), (0, -1.8 + i * 0.44, 0.3), rot=(0, 0, 20 if i % 2 else -20), paint=IKD) for i in range(10)]; [k.tube([(s * 1.2, -2.1, 0.9), (s * 1.25, 0.2, 1.1), (s * 1.2, 2.5, 0.9)], 0.09, IKN, n=4) for s in (-1, 1)]; [k.tube([(s * 1.2, y, 0), (s * 1.3, y, 0.6), (s * 1.2, y, 1.3)], [0.11, 0.09, 0.01], IKN, n=4) for s in (-1, 1) for y in (-2.0, -0.6, 0.9, 2.4)]
    k.chain((-2.4, 1.6, 5.4), (2.4, 1.6, 5.4), IKN, 0.13, 1.6, 12); k.chain((-2.4, 1.2, 4.2), (2.4, 1.2, 4.2), IKN, 0.1, 1.3, 11); [k.chain((s * 1.0, 1.5, 4.3), (s * 1.0, 1.5, 2.5), IKN, 0.07) for s in (-1, 1)]; [(k.cyl(0.32, 0.2, 0.3, (s * 1.0, 1.5, 2.1), n=6, paint=IKN), k.flame(s * 1.0, 1.5, 2.35, 0.28, SL, SLW)) for s in (-1, 1)]; k.lamp(-3, -0.4, 8, '#ff8040'); k.lamp(3, -0.4, 8, '#ff8040'); k.lamp(0, 0, 7, '#50c0ff')
@remake
def fos_grinder(k):  # the engine at the Forge's heart: a crowned face of iron, wings of ribs, souls drawn up into it and poured out as light
    k.dais(9.4, 5.0, 0.5, 0, 1.0, IKD, 2); soultower(k, 0, 1.8, 6.4, 1.15, False)
    for s in (-1, 1):
        for i in range(5): t = i / 4; k.tube([(s * 1.4, 2.2, 5.4 - i * 0.95), (s * (3.6 - 0.2 * i), 2.3, 6.6 - i * 1.15), (s * (5.2 - 0.35 * i), 2.0, 6.0 - i * 1.2), (s * (5.5 - 0.4 * i), 1.6, 5.0 - i * 1.1)], [0.32, 0.26, 0.17, 0.02], IKN, n=5)
        k.tube([(s * 0.85, 0.7, 3.4), (s * 0.95, 0.35, 2.2), (s * 1.1, -0.1, 0.9), (s * 1.3, -0.9, 0.5)], [0.3, 0.34, 0.4, 0.62], SL, n=7); k.tube([(s * 0.85, 0.45, 3.4), (s * 0.95, 0.08, 2.2), (s * 1.1, -0.4, 0.9)], [0.1, 0.13, 0.16], SLW, n=5)
        soultower(k, s * 3.6, 0.9, 3.4, 0.75); k.chain((s * 1.5, 1.2, 4.6), (s * 3.4, 0.6, 3.2), IKN, 0.11, 0.7, 7)
    k.dia(0.75, 0, 0.55, 3.3, EYEF, 0.2); k.cyl(2.3, 2.5, 0.28, (0, -1.1, 0.4), n=14, paint=IKG); k.disc(2.05, (0, -1.1, 0.7), n=14, paint=SL); [k.tube([(math.cos(a) * r, -1.1 + math.sin(a) * r * 0.9, 0.74) for a, r in [(j * 2.09 + t * 0.7, 0.3 + t * 0.36) for t in range(5)]], [0.05, 0.12, 0.13, 0.08, 0.02], SLW, n=4) for j in range(3)]
    for x, y, z in ((-0.6, -1.4, 1.2), (0.7, -0.8, 1.9)): _U.spirit(k, x, y, z, 0.8, SLW)
    k.lamp(0, -1.6, 12, '#50c8ff')
def lancet(k, x, y, w, h, rot=0):  # one of the citadel's windows: a tall blade of cold light in black tracery
    m = k.mark(); k.box((w * 1.5, 0.35, h * 1.02), (0, 0.12, 0), paint=IKN); k.tube([(0, -0.08, 0.3), (0, -0.1, h * 0.3), (0, -0.1, h * 0.75), (0, -0.08, h)], [w * 0.3, w * 0.52, w * 0.46, 0.02], SL, n=6, flat=(1, 0.2)); k.tube([(0, -0.2, 0.3), (0, -0.22, h * 0.95)], 0.05, IKN, n=4)
    for i in range(5): z = h * (0.18 + 0.16 * i); k.tube([(-w * 0.5, -0.17, z), (0, -0.24, z + 0.25), (w * 0.5, -0.17, z)], 0.05, IKN, n=4)
    for s in (-1, 1): k.tube([(s * w * 0.75, -0.1, 0), (s * w * 0.78, -0.14, h * 0.7), (s * w * 0.4, -0.12, h * 1.05), (0, -0.1, h * 1.25)], [0.2, 0.17, 0.14, 0.03], IKN, n=5)
    k.group(m, (x, y, 0), (0, 0, rot))
FROST_ = P('#3e6480', top='#7cacc8', up=0.4, blotch=0.35)
@remake
def hor_altar(k):  # Frostmourne's hall: the blade hanging in a shaft of light over its altar, blades of window behind, ribbons of soul-light turning
    k.dais(9.6, 6.8, 0.6, 0, 0.6, IKD, 2, 16); k.hoop(3.0, 0.08, SL, z=0.64, n=24)
    for i, x in enumerate((-4.0, -2.5, 2.5, 4.0)): lancet(k, x, 3.2 - 0.32 * abs(x) + 0.2, 0.85, 5.2 if abs(x) < 3 else 4.5, -x * 6)
    lancet(k, 0, 3.4, 1.0, 5.8); k.box((2.5, 1.4, 0.3), (0, 0.6, 0.6), paint=IKN); k.box((1.7, 0.9, 0.7), (0, 0.6, 0.9), paint=IKD, taper=0.8); k.box((2.4, 1.2, 0.26), (0, 0.6, 1.6), paint=IKN); [horn(k, [(s * 1.0, 0.6, 1.7), (s * 1.6, 0.5, 1.95), (s * 1.75, 0.45, 2.6)], 0.22, IKN, 5) for s in (-1, 1)]; k.skull(0, -0.1, 0.95, 0.9, FROST_, eyes=SLW)
    BLD = P('#5c80a0', top='#b8d8ec', up=0.4); m = k.mark()  # the blade, point down
    k.box((0.62, 0.16, 2.5), (0, 0, 0.7), paint=BLD); k.cyl(0.02, 0.44, 0.75, (0, 0, -0.05), rot=(0, 0, 45), n=4, paint=BLD); k.box((0.2, 0.22, 2.1), (0, 0, 0.8), paint=SLW)
    for s in (-1, 1): k.tube([(s * 0.1, 0, 3.25), (s * 0.7, 0, 3.4), (s * 1.05, 0, 3.15), (s * 1.15, 0, 2.7)], [0.2, 0.2, 0.13, 0.01], BLD, n=5); [k.tube([(s * 0.28, 0, z), (s * 0.55, 0, z + 0.12)], [0.12, 0.01], BLD, n=4) for z in (2.6, 1.9)]
    k.skull(0, -0.22, 3.05, 0.85, BLD, eyes=SLW, horns=True); k.cyl(0.1, 0.1, 0.9, (0, 0, 3.5), n=6, paint=IKD); k.ball(0.18, (0, 0, 4.45), paint=BLD); k.group(m, (0, 0.2, 2.1), (8, 0, 0))
    for j in range(4): k.tube([(math.cos(a) * r, 0.6 + math.sin(a) * r * 0.7, z) for a, r, z in [(j * 1.57 + t * 0.55, 1.2 + 0.28 * t + 0.2 * j, 2.6 + 0.35 * j + 0.32 * t) for t in range(6)]], [0.02, 0.07, 0.09, 0.08, 0.05, 0.01], SL if j % 2 else SLW, n=4)
    for s in (-1, 1): k.brazier(s * 3.1, -1.4, IKN, fire=SL, fire2=SLW, colour='#60c8ff')
    k.lamp(0, -0.8, 12, '#70c8ff')
@remake
def hor_mirror(k):  # the Frosted Gate: tall blue drapes drawn between pillars of ribbed iron, a block of ice glowing on the scored floor before them
    DR = P('#24407c', top='#4468b8', soft=True, blotch=0.35); k.dais(8.0, 5.0, 0.3, 0, 0.8, IKD, 1, 14); ring(k, 2.1, 0.33, 0.07, SL, y=-0.3); star(k, 2.0, 0.33, 0.05, SL, 8, y=-0.3)
    for x in (-3.4, -1.2, 1.2, 3.4):
        y = 2.4 - 0.07 * x * x + 0.3; k.box((0.9, 0.9, 0.4), (x, y, 0.2), paint=IKN); [k.tube([(x + q * 0.25, y, 0.5), (x + q * 0.18, y, 3.0), (x + q * 0.4, y - 0.1, 5.4)], [0.16, 0.13, 0.2], IKN, n=5) for q in (-1, 0, 1)]; k.box((1.2, 1.0, 0.3), (x, y, 5.3), paint=IKD); [horn(k, [(x + q * 0.4, y - 0.2, 5.4), (x + q * 0.8, y - 0.4, 5.8), (x + q * 0.7, y - 0.4, 6.5)], 0.16, IKN, 5) for q in (-1, 1)]
    for x0, x1, part in ((-3.1, -1.5, 0), (1.5, 3.1, 0), (-0.9, -0.1, 1), (0.1, 0.9, -1)):  # hung in folds, the middle pair drawn apart
        N = 10; V = []
        for z, pull in ((5.2, 0), (3.6, 0.25), (2.2, 0.62), (0.35, 0.4)):
            for i in range(N + 1): t = i / N; x = x0 + (x1 - x0) * t; x = x + pull * part * -0.55 * (t if part > 0 else 1 - t) if part else x; V.append((x, 2.45 - 0.05 * x * x + 0.17 * (i % 2) - 0.2, z))
        for i in range(N): k.sheet([V[j * (N + 1) + i + d] for j in range(4) for d in (0, 1)], [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(3)], DR if i % 2 else tone(DR, 1.3))
    k.tube([(-3.4, 1.7, 5.1), (-1.2, 2.3, 5.2), (1.2, 2.3, 5.2), (3.4, 1.7, 5.1)], 0.1, FROST_, n=5)
    IC = G('#58b8e8', 0.4); [k.crystal(x, y, h, r, IC if i % 2 else G('#90d0f0', 0.45), t, u, z=0.2) for i, (x, y, h, r, t, u) in enumerate(((0, -0.2, 2.1, 0.75, 4, 20), (-0.6, -0.4, 1.4, 0.5, 14, 270), (0.6, -0.3, 1.6, 0.55, 12, 90), (0.1, -0.9, 1.0, 0.45, 18, 0)))]
    for s in (-1, 1): k.brazier(s * 3.4, -0.9, IKN, h=0.8, fire=SL, fire2=SLW, colour='#60c8ff'); k.rock(0.4, (s * 1.5, -1.1, 0.25), paint=FROST_, scale=(1.4, 1, 0.6))
    k.lamp(0, -0.8, 10, '#70c8ff')
@remake
def pos_forge(k):  # Garfrost's: a giant's anvil of black iron rimed with frost, his forge's cold fire behind it, chains and half-made blades
    k.dais(8.0, 5.0, 0.4, 0, 0.6, IKD, 1); k.box((2.0, 1.3, 0.5), (0, -0.3, 0.4), paint=IKN); k.box((1.3, 0.9, 0.7), (0, -0.3, 0.9), paint=IKD); k.box((3.0, 1.35, 0.7), (0, -0.3, 1.5), paint=IKN); k.cyl(0.55, 0.03, 1.7, (1.45, -0.3, 1.88), rot=(0, 90, 0), n=8, paint=IKN); k.box((0.9, 1.1, 0.4), (-1.8, -0.3, 1.75), paint=IKN); k.box((2.6, 0.5, 0.05), (0, -0.4, 2.2), paint=FROST_); [k.cyl(0.09, 0.0, 0.5, (-1.2 + i * 0.45, -0.98, 1.55), rot=(180, 0, 0), n=4, paint=FROST_) for i in range(6)]
    m = k.mark(); k.box((0.34, 0.4, 2.6), paint=SL); k.box((0.2, 0.44, 2.4), (0, 0, 0.1), paint=SLW); k.group(m, rot=(0, 90, 6)); k.group(m, (-1.5, -0.3, 2.42)); soultower(k, 0, 2.4, 4.8, 1.05, False); k.box((1.1, 0.3, 1.0), (0, 1.4, 0.5), paint=SL); [k.flame(x, 1.2, 0.5, q, SL, SLW) for x, q in ((-0.3, 0.6), (0.3, 0.5))]
    for s in (-1, 1): k.tube([(s * 3.4, 1.8, 0), (s * 3.7, 1.7, 2.4), (s * 3.0, 1.4, 4.4), (s * 2.2, 1.2, 5.0)], [0.42, 0.32, 0.2, 0.02], IKN, n=6); k.chain((s * 2.5, 1.2, 4.6), (s * 2.3, 0.9, 2.2), IKN, 0.09); k.rock(0.55, (s * 3.6, -1.0, 0.2), paint=IKN, scale=(1.3, 1, 0.7)); k.cluster(s * 3.7, 0.3, 0.7, P('#1c4a40', top='#48a084', up=0.35), 4)
    m = k.mark(); k.cyl(0.13, 0.13, 2.6, n=6, paint=STD); k.box((1.4, 0.8, 0.8), (0, 0, 2.4), paint=IKN, taper=0.9); k.group(m, rot=(0, 58, 0)); k.group(m, (1.6, -1.6, 0.35)); k.cyl(0.9, 0.7, 0.8, (-2.7, -1.2, 0.2), n=8, paint=IKN); k.disc(0.78, (-2.7, -1.2, 1.02), n=8, paint=SL); k.lamp(0, -0.8, 10, '#60d0ff')
# ---- the dragons' gates ----
@remake
def osa_arrival(k):  # the way into the Obsidian Sanctum: two horned dragons' heads face to face on tall pillars, fire caught between, a stair with a gold round
    RK = P('#2c2024', top='#54424a', blotch=0.4); RKD = P('#1a1216', top='#382a30', blotch=0.35); OCB = P('#6a3c14', top='#b07028', blotch=0.35, up=0.25); GO = P('#8a6020', top='#c89a44', up=0.35); HT = G('#ff4818', 0.8)
    [k.disc(r, (x, y, 0.04), n=11, paint=HT) for x, y, r in ((-3.9, -0.4, 1.3), (3.9, -0.3, 1.4), (-2.7, 3.0, 1.2), (2.9, 3.0, 1.1))]; [k.rock(r, (x, y, 0), paint=RKD, scale=(1.3, 1, 0.6)) for x, y, r in ((-4.7, 0.6, 0.8), (4.8, 0.7, 0.9), (-3.6, -1.5, 0.45), (3.4, -1.7, 0.5), (0, 3.7, 1.2))]
    k.box((3.4, 2.4, 0.7), (0, 1.3, 0), paint=RK); [k.box((2.2, 0.42, 0.11 * (i + 1)), (0, -2.4 + i * 0.4, 0), paint=GO if i % 2 else RK) for i in range(6)]; [k.box((0.24, 2.6, 0.2), (s * 1.2, -1.25, 0.25), rot=(14, 0, 0), paint=GO) for s in (-1, 1)]; k.cyl(0.9, 0.9, 0.06, (0, 1.1, 0.7), n=16, paint=GO); k.hoop(0.6, 0.06, RKD, 0, 1.1, 0.78, 16); k.hoop(0.28, 0.06, RKD, 0, 1.1, 0.78, 10)
    for s in (-1, 1):
        x = s * 2.35; k.box((1.9, 2.1, 0.8), (x, 1.4, 0), paint=RK, taper=0.92); k.box((1.6, 1.8, 0.26), (x, 1.4, 0.8), paint=GO); k.box((1.3, 1.4, 0.4), (x, 1.4, 1.05), paint=RKD); k.box((1.1, 1.2, 3.0), (x, 1.4, 1.4), paint=OCB, taper=0.86); [k.box((0.14, 0.12, 2.7), (x + q * 0.34, 0.8, 1.5), paint=RKD) for q in (-1, 0, 1)]; k.box((1.35, 1.45, 0.34), (x, 1.4, 4.3), paint=RK); k.box((1.55, 1.6, 0.18), (x, 1.4, 4.62), paint=GO)
        k.tube([(x + s * 0.7, 1.4, 1.2), (x + s * 1.35, 1.4, 2.6), (x + s * 1.1, 1.4, 4.2)], [0.08, 0.1, 0.05], HT, n=5); k.tube([(x + s * 0.8, 1.5, 1.0), (x + s * 1.55, 1.5, 2.6), (x + s * 1.2, 1.5, 4.5)], [0.16, 0.18, 0.1], RKD, n=5)
        k.tube([(x + s * 0.3, 1.5, 4.7), (x + s * 0.15, 1.4, 5.4), (x - s * 0.35, 1.25, 5.75)], [0.6, 0.55, 0.46], RK, n=7); k.box((1.3, 0.75, 0.4), (x - s * 0.95, 1.15, 5.5), rot=(0, s * 10, 0), paint=RK, taper=0.8); k.box((1.1, 0.6, 0.2), (x - s * 0.8, 1.15, 5.2), rot=(0, s * -8, 0), paint=RKD); [k.cyl(0.07, 0.0, 0.25, (x - s * (0.65 + i * 0.28), 0.85, 5.5), rot=(180, 0, 0), n=4, paint=TUSK) for i in range(3)]; k.ball(0.13, (x - s * 0.45, 0.82, 5.85), paint=HT)
        for i, (dy, z, L) in enumerate(((0.9, 6.0, 1.6), (1.5, 6.1, 1.8), (1.1, 5.6, 1.3), (1.7, 5.7, 1.4))): horn(k, [(x - s * 0.1, dy, z - 0.2), (x + s * 0.6, dy, z + 0.25), (x + s * L * 0.85, dy + 0.1, z + 0.95)], 0.17, RKD if i % 2 else TUSK, 5)
    k.tube([(-1.7, 1.4, 4.5), (-0.8, 1.4, 4.95), (0, 1.4, 5.05), (0.8, 1.4, 4.95), (1.7, 1.4, 4.5)], [0.12, 0.08, 0.1, 0.08, 0.12], HT, n=5); k.lamp(0, 0, 10, '#ff7030'); [k.lamp(s * 3.9, -0.6, 7, '#ff5020') for s in (-1, 1)]
@remake
def eye_dial(k):  # the way back out of the Eye: a gate of carved blue stone leaning in to a keystone, a green whirl of light in it, the ramp up between two blocks
    BS_ = P('#1c3a58', top='#3c6c8c', blotch=0.35, var='#1c5a5c'); BD_ = P('#12223c', top='#2a4468', blotch=0.3); RN = G('#40d0ff', 0.55); WG = G('#40e8a0', 0.55); WL = G('#d0ffe8', 0.65)
    k.dais(8.6, 4.8, 0.3, 0, 0.8, BD_, 1, 14); [k.hoop(r, 0.07, RN, 0, 0.8, 0.34, 24) for r in (3.4, 2.7)]
    k.box((2.3, 3.0, 0.26), (0, -0.35, 0.72), rot=(15, 0, 0), paint=BS_); k.box((2.4, 1.6, 1.1), (0, 1.7, 0.2), paint=BS_)
    for s in (-1, 1):
        k.box((2.1, 2.0, 1.4), (s * 2.5, 1.2, 0.2), paint=BD_, taper=0.93); k.box((2.2, 2.1, 0.24), (s * 2.5, 1.2, 1.5), paint=BS_); spiral_(k, s * 2.5, 0.16, 0.9, 0.42, RN); k.box((0.3, 2.6, 0.5), (s * 1.3, -0.5, 0.75), rot=(15, 0, 0), paint=BD_)
        k.tube([(s * 2.6, 1.4, 1.6), (s * 2.9, 1.4, 3.0), (s * 2.5, 1.4, 4.6), (s * 1.6, 1.4, 5.5)], [0.75, 0.62, 0.58, 0.5], BS_, n=6); k.box((0.75, 0.9, 3.4), (s * 1.75, 1.4, 1.6), paint=BD_); k.box((0.08, 0.5, 3.0), (s * 1.36, 1.2, 1.7), paint=RN)
        [k.tube([(s * 1.75 - 0.2, 0.92, 2.0 + i * 0.7), (s * 1.75 + 0.1, 0.9, 2.2 + i * 0.7), (s * 1.75 - 0.05, 0.92, 2.45 + i * 0.7)], 0.05, RN, n=4) for i in range(4)]
    k.box((4.4, 1.2, 0.8), (0, 1.4, 5.0), paint=BS_); k.box((1.3, 1.4, 1.1), (0, 1.4, 5.1), paint=BD_, taper=0.8); k.dia(0.42, 0, 0.66, 5.6, RN, 0.1); [spiral_(k, s * 1.3, 0.74, 5.4, 0.28, RN) for s in (-1, 1)]
    k.disc(1.05, (0, 1.5, 3.2), rot=(90, 0, 0), n=18, paint=G('#1c8a74', 0.4))
    for j in range(4): k.tube([(math.cos(a) * r, 1.35, 3.2 + math.sin(a) * r) for a, r in [(j * 1.57 + t * 0.75, 0.2 + t * 0.27) for t in range(6)]], [0.12, 0.17, 0.19, 0.15, 0.09, 0.01], WL if j % 2 else WG, n=5)
    k.lamp(0, -0.4, 10, '#50f0b0')
def spiral_(k, x, y, z, s, p): k.tube([(x + math.cos(t * 0.8) * s * (1 - t / 13), y, z + math.sin(t * 0.8) * s * (1 - t / 13)) for t in range(12)], 0.045, p, n=4)
# ---- the Violet Hold: midnight stone, round-headed cells with starlight held in them ----
VS_ = P('#54402f', top='#8a6e52', blotch=0.35, var='#46342c'); VSD = P('#33261f', top='#5a4638', blotch=0.3); VGO = P('#5a4424', top='#947444', up=0.35)
def cell_(k, x, y, w, h, glow, hot, rot=0, stars=True):
    m = k.mark(); k.box((w * 1.55, 0.9, h * 0.8), (0, 0.5, 0), paint=VS_); k.cyl(w * 0.775, w * 0.775, 0.9, (0, 0.95, h * 0.8), rot=(90, 0, 0), n=16, paint=VS_); k.box((w, 0.12, h * 0.68), (0, 0.02, 0.35), paint=glow); k.cyl(w * 0.5, w * 0.5, 0.12, (0, 0.13, h * 0.8), rot=(90, 0, 0), n=16, paint=glow)
    k.tube([(math.cos(a) * w * 0.6, -0.06, h * 0.8 + math.sin(a) * w * 0.6) for a in [i / 8 * math.pi for i in range(9)]], 0.17, VSD, n=5); [k.box((0.3, 0.3, h * 0.8), (s * w * 0.6, -0.02, 0), paint=VSD) for s in (-1, 1)]; k.box((w * 1.6, 0.6, 0.35), (0, -0.05, 0), paint=VSD); k.dia(0.3, 0, -0.3, h * 0.8 + w * 0.6, VGO, 0.12)
    if stars: [k.ball(0.05 + 0.03 * (i % 3), ((((i * 0.7549) % 1) - 0.5) * w * 0.86, -0.06, 0.5 + ((i * 0.5698) % 1) * h * 0.8), paint=hot, sub=1) for i in range(14)]
    k.tube([(-w * 0.3, -0.07, h * 0.45), (0, -0.09, h * 0.7), (w * 0.2, -0.07, h * 1.0)], [0.02, w * 0.12, 0.02], hot, n=4, flat=(1, 0.2)); k.group(m, (x, y, 0), (0, 0, rot))
def rail(k, x, y, w, rot=0):  # their balustrade: a coping on stubby posts, a violet lamp at each end
    m = k.mark(); k.box((w, 0.5, 0.24), paint=VSD); k.box((w, 0.4, 0.2), (0, 0, 0.9), paint=VS_); [k.cyl(0.13, 0.13, 0.7, (-w / 2 + 0.3 + i * (w - 0.6) / max(1, round(w / 0.7)), 0, 0.22), n=6, paint=VS_) for i in range(round(w / 0.7) + 1)]
    for s in (-1, 1): k.box((0.55, 0.55, 1.4), (s * w / 2, 0, 0), paint=VSD); k.cyl(0.2, 0.34, 0.3, (s * w / 2, 0, 1.4), n=6, paint=VGO); k.flame(s * w / 2, 0, 1.65, 0.24, G('#a060ff', 0.65), G('#e0c0ff', 0.7))
    k.group(m, (x, y, 0), (0, 0, rot))
VPU, VPH = G('#7a28c8', 0.45), G('#f0b0ff', 0.65)
@remake
def vlh_cells(k):  # the arakkoa's block: three round-headed cells of starlight, a rail before them
    cell_(k, 0, 1.8, 1.9, 3.8, VPU, VPH); [cell_(k, s * 3.7, 1.1, 1.7, 3.3, G('#4a30c0', 0.45) if s < 0 else G('#208a60', 0.4), VPH if s < 0 else G('#b0ffc0', 0.6), -s * 24) for s in (-1, 1)]; [rail(k, s * 3.0, -1.3, 2.6, -s * 16) for s in (-1, 1)]; [k.lamp(x, -0.4, 6, c) for x, c in ((-3.6, '#9070ff'), (0, '#c070ff'), (3.6, '#60e0a0'))]
@remake
def vlh_voidcell(k):  # the void's cell: the tallest of them, stairs curling down either side, chains across it
    k.box((4.6, 1.8, 0.5), (0, 1.4, 0), paint=VSD); m = k.mark(); cell_(k, 0, 1.4, 2.6, 4.6, VPU, VPH); k.group(m, (0, 0, 0.45)); [k.chain((s * 1.6, 1.0, 4.4), (-s * 1.5, 1.0, 1.6), IRON, 0.09, 0.2, 9) for s in (-1, 1)]
    for s in (-1, 1): [k.box((1.0, 0.5, 0.5 - i * 0.11), (s * (2.6 + 0.12 * i), 1.0 - i * 0.45, 0), rot=(0, 0, s * 8 * i), paint=VS_) for i in range(4)]; rail(k, s * 2.7, -1.5, 1.6, -s * 24)
    k.disc(1.3, (0, -0.9, 0.04), n=16, paint=VSD); k.hoop(1.15, 0.06, VPU, 0, -0.9, 0.07, 18); star(k, 1.1, 0.07, 0.045, VPU, 7, 0, -0.9); k.lamp(0, -0.8, 9, '#b060ff')
@remake
def vlh_watercell(k):  # the water's cell: blue light in the arch, a basin let into the floor before it
    WA, WH = G('#2068d0', 0.45), G('#b0e8ff', 0.6); cell_(k, 0, 1.7, 2.5, 4.2, WA, WH, stars=False); [k.ball(0.09 + 0.05 * (i % 3), ((((i * 0.7549) % 1) - 0.5) * 2.0, 1.62, 0.6 + ((i * 0.5698) % 1) * 3.2), paint=WH, sub=1) for i in range(10)]
    k.cyl(2.0, 2.15, 0.32, (0, -0.8, 0), n=16, paint=VSD); k.cyl(1.85, 1.85, 0.12, (0, -0.8, 0.28), n=16, paint=VS_); k.disc(1.55, (0, -0.8, 0.42), n=16, paint=WA); [k.hoop(r, 0.04, WH, 0.2, -0.9, 0.44, 14) for r in (0.45, 0.95)]; [rail(k, s * 3.2, -0.6, 1.7, -s * 40) for s in (-1, 1)]; k.lamp(0, -0.8, 9, '#60b0ff')
# ---- Drak'Tharon, Gundrak ----
import dg_raids_wrath as _W
DTS = P('#3c4640', top='#6e7a6c', blotch=0.45, var='#34463c', up=0.25); DTD = P('#242c2a', top='#434e48', blotch=0.35); DTO = P('#5a2a18', top='#8a4a2c', up=0.3); FLG = P('#6a1410', top='#a02c1e', soft=True, blotch=0.3)
def trollface(k, x, y, z, s, p, d, eye):  # a carved troll: heavy brow, broad nose, tusks up out of a wide square mouth
    k.box((1.7 * s, 0.5 * s, 1.9 * s), (x, y + 0.1 * s, z), paint=p, taper=0.92); k.box((1.8 * s, 0.4 * s, 0.34 * s), (x, y - 0.24 * s, z + 1.35 * s), paint=p); k.box((0.5 * s, 0.5 * s, 0.6 * s), (x, y - 0.28 * s, z + 0.75 * s), paint=p, taper=0.6)
    k.box((1.2 * s, 0.12, 0.42 * s), (x, y - 0.18 * s, z + 0.2 * s), paint=BLACK); [k.box((0.18 * s, 0.1, 0.18 * s), (x + i * 0.27 * s, y - 0.22 * s, z + 0.42 * s), paint=p) for i in (-1, 0, 1)]
    for q in (-1, 1): k.box((0.36 * s, 0.1, 0.18 * s), (x + q * 0.46 * s, y - 0.2 * s, z + 1.12 * s), paint=eye); k.tube([(x + q * 0.66 * s, y - 0.2 * s, z + 0.3 * s), (x + q * 0.8 * s, y - 0.5 * s, z + 0.7 * s), (x + q * 0.7 * s, y - 0.55 * s, z + 1.2 * s)], [0.15 * s, 0.12 * s, 0.02], TUSK, n=5); k.box((0.4 * s, 0.4 * s, 0.9 * s), (x + q * 1.0 * s, y + 0.15 * s, z + 0.6 * s), paint=d, taper=0.8)
def pagoda(k, x, y, z, w, tiers, p, d, h=0.7):  # their towers: storey on storey, each under its own stepped eave
    for i in range(tiers): q = w * (1 - i * 0.17); k.box((q, q, h), (x, y, z), paint=p, taper=0.94); z += h; k.box((q * 1.34, q * 1.34, 0.2), (x, y, z), paint=d, taper=0.86); [k.box((0.24, 0.24, 0.24), (x + a * q * 0.62, y + b * q * 0.62, z + 0.12), paint=p) for a in (-1, 1) for b in (-1, 1)]; z += 0.2
    k.cyl(w * 0.24, 0.02, w * 0.75, (x, y, z), n=6, paint=d); return z + w * 0.75
def pennant(k, x, y, z, s=1): k.tube([(x, y, z), (x, y, z + 1.3)], 0.05, DTD, n=4); k.tube([(x, y, z + 1.1), (x + s * 0.55, y - 0.1, z + 1.2), (x + s * 1.1, y, z + 1.0), (x + s * 1.5, y - 0.1, z + 1.15)], [0.24, 0.2, 0.13, 0.01], FLG, n=4, flat=(0.2, 1))
@remake
def dtk_perch(k):  # the Aviary: a stepped tower with a carved face, smaller ones at its shoulders, bats' beams between them
    k.dais(7.6, 4.6, 0.5, 0, 0.8, DTD, 2); k.box((2.6, 2.0, 2.0), (0, 1.3, 0.5), paint=DTS, taper=0.95); k.box((3.0, 2.4, 0.26), (0, 1.3, 2.5), paint=DTO); trollface(k, 0, 0.6, 2.75, 1.05, DTS, DTD, FIRE); k.box((2.0, 1.6, 2.0), (0, 1.5, 2.7), paint=DTS); pagoda(k, 0, 1.5, 4.7, 1.5, 2, DTS, DTD); k.box((1.1, 0.12, 1.4), (0, 0.28, 0.5), paint=BLACK); [k.box((0.26, 0.4, 1.7), (s * 0.7, 0.2, 0.5), paint=DTO) for s in (-1, 1)]
    for s in (-1, 1):
        pagoda(k, s * 2.9, 1.2, 0.5, 1.35, 3, DTS, DTD, 0.75); pennant(k, s * 1.4, 1.0, 2.7, s); k.tube([(s * 1.0, 1.1, 2.3), (s * 2.6, 1.1, 2.3)], 0.11, STD, n=5)
        for i in range(2): x = s * (1.65 + 0.5 * i); k.ball(0.2, (x, 1.0, 1.75), scale=(0.8, 0.7, 1.5), paint=P('#2a2028', top='#4c3e48')); [k.tube([(x, 0.95, 2.0), (x + q * 0.26, 0.92, 1.85), (x + q * 0.16, 0.95, 1.4)], [0.05, 0.12, 0.01], P('#2a2028', top='#4c3e48'), n=4, flat=(1, 0.3)) for q in (-1, 1)]
        k.brazier(s * 1.7, -1.1, DTS, h=0.8, z=0.4)
    k.bones(8, 1.2, 0, -1.0, 0.7)
@remake
def dtk_serpents(k):  # the Prophet's dais: the keep's own front, a great troll's face over a broad stair, winged serpents coiled either side, water running down
    k.dais(11.0, 7.4, 0.8, 0, 1.0, DTD, 2); [k.box((3.6, 0.5, 0.2 * (i + 1)), (0, -3.6 + i * 0.45, 0), paint=DTS) for i in range(5)]; k.box((7.2, 2.2, 1.8), (0, 2.6, 0.8), paint=DTS, taper=0.95); k.box((7.7, 2.6, 0.3), (0, 2.6, 2.6), paint=DTO); [k.box((0.34, 0.1, 0.34), (-3.2 + i * 0.8, 1.28, 2.1), paint=DTO) for i in range(9)]; k.box((3.0, 1.8, 2.8), (0, 2.9, 2.9), paint=DTS); trollface(k, 0, 1.9, 2.9, 1.5, DTS, DTD, FIRE); pagoda(k, 0, 2.9, 5.7, 1.8, 1, DTS, DTD); k.box((1.6, 0.14, 1.5), (0, 1.5, 0.8), paint=BLACK)
    WT = G('#4a9ab8', 0.25)
    for s in (-1, 1):
        pagoda(k, s * 3.0, 2.8, 2.9, 1.3, 2, DTS, DTD); pennant(k, s * 1.5, 2.2, 5.6, s); k.box((0.7, 0.1, 1.75), (s * 2.4, 1.45, 0.85), paint=WT); k.disc(0.75, (s * 2.4, 0.9, 0.84), n=10, paint=WT)
        SC = P('#1e5a50', top='#44907c', blotch=0.35, freq=2); x = s * 4.3; k.tube([(x + s * 0.4, 0.6, 1.0), (x - s * 0.6, 0.2, 1.05), (x - s * 0.3, -0.6, 1.1), (x + s * 0.6, -0.5, 1.4), (x + s * 0.6, 0.2, 2.2), (x, 0.0, 3.2), (x - s * 0.3, -0.6, 3.7)], [0.2, 0.45, 0.5, 0.5, 0.46, 0.4, 0.36], SC, n=7)
        k.box((0.6, 1.0, 0.45), (x - s * 0.35, -1.0, 3.5), rot=(14, 0, -s * 14), paint=SC, taper=0.7); [k.ball(0.1, (x - s * 0.35 + q * 0.28, -1.1, 3.8), paint=FIRE2) for q in (-1, 1)]; [k.tube([(x, -0.2, 3.7), (x + s * (0.5 + 0.2 * i), 0.1, 4.3 + 0.1 * i), (x + s * (0.9 + 0.35 * i), 0.3, 4.9 - 0.45 * i)], [0.16, 0.16, 0.01], (FLG, P('#7a5a14', top='#b88c2c'), P('#1c5a7a', top='#3c8aac'))[i], n=4, flat=(1, 0.3)) for i in range(3)]
        k.brazier(s * 2.6, -2.4, DTS, h=0.9, z=0.4)
GVS = P('#4a3a5c', top='#7c6890', blotch=0.4, var='#5a3e50', up=0.2); GVD = P('#2c2238', top='#4c3e5c', blotch=0.35); GVB = P('#5a2e24', top='#8c5240', up=0.3)
@remake
def gdk_mammoth(k):  # Mam'toth's fountain: a mammoth's shaggy head risen from a carved round pool, before a tower of the temple
    HR_ = P('#4a2e24', top='#80584a', blotch=0.45, soft=True, freq=2.2); WT = G('#2c78b8', 0.3); k.cyl(3.7, 3.8, 0.35, n=20, paint=GVD); k.hoop(3.2, 0.34, GVS, 0, 0, 0.5, 20); [k.box((0.5, 0.2, 0.22), (math.cos(a) * 3.2, math.sin(a) * 3.2, 0.76), rot=(0, 0, math.degrees(a) + 90), paint=GVB) for a in [i / 12 * math.tau for i in range(12)]]; k.disc(3.0, (0, 0, 0.45), n=20, paint=WT); [k.hoop(r, 0.04, G('#a0d8f8', 0.4), 0, -0.2, 0.48, 18) for r in (1.9, 2.5)]
    k.ball(1, (0, 0.4, 1.5), scale=(1.35, 1.4, 1.45), paint=HR_, sub=3, jitter=0.05); k.ball(1, (0, 0.5, 2.7), scale=(0.95, 0.95, 0.75), paint=HR_, sub=2, jitter=0.07); k.box((1.3, 0.4, 0.3), (0, -0.75, 2.0), paint=HR_)
    k.tube([(0, -0.7, 1.6), (0, -1.5, 1.2), (0, -2.0, 0.7), (0, -2.4, 0.9), (0, -2.5, 1.5)], [0.5, 0.38, 0.3, 0.24, 0.16], HR_, n=7)
    for s in (-1, 1): k.tube([(s * 0.55, -0.7, 1.3), (s * 1.2, -1.6, 0.8), (s * 1.5, -2.3, 1.3), (s * 1.1, -2.5, 2.2)], [0.24, 0.22, 0.15, 0.01], TUSK, n=6); k.tube([(s * 1.0, 0.3, 2.2), (s * 1.8, 0.4, 2.0), (s * 1.9, 0.4, 1.2)], [0.2, 0.55, 0.12], HR_, n=6, flat=(1, 0.35)); k.ball(0.12, (s * 0.6, -0.86, 1.8), paint=G('#a0f0ff', 0.6)); [k.tube([(s * (0.5 + i * 0.25), -0.6 + i * 0.35, 1.3), (s * (0.6 + i * 0.28), -0.7 + i * 0.35, 0.45)], [0.24, 0.02], HR_, n=4) for i in range(4)]
    for s in (-1, 1):
        x, y = s * 3.7, 2.6; k.cyl(1.0, 0.9, 1.5, (x, y, 0), n=10, paint=GVS); k.cyl(1.15, 1.15, 0.2, (x, y, 1.5), n=10, paint=GVB); k.cyl(0.75, 0.7, 1.1, (x, y, 1.7), n=10, paint=GVS); k.cyl(0.95, 0.9, 0.18, (x, y, 2.8), n=10, paint=GVB); k.cyl(0.85, 0.05, 1.0, (x, y, 2.95), n=10, paint=GVD); k.flame(x, y - 1.1, 1.0, 0.3, G('#ff70b0', 0.6), G('#ffd0e8', 0.6))
    k.lamp(0, -1.5, 8, '#90a0ff')
# ---- the Nexus, the halls of stone and lightning ----
NXK = P('#16263e', top='#2e4a6e', blotch=0.35, up=0.25); NXL = G('#58b8ff', 0.5); NXW = G('#d0f0ff', 0.7)
@remake
def nex_axis(k):  # the Axis: columns of rune-cut stone leaning in along the way, a ball of light caught in the crook of each, a round window of light behind
    ICD = P('#3a6488', top='#86b4d0', up=0.4, blotch=0.3); k.dais(11, 8.4, 0.5, p=NXK, n=2, round_=18); [k.hoop(r, 0.06, NXL, z=0.55, n=26) for r in (3.4, 2.4)]; star(k, 3.3, 0.55, 0.05, NXL, 8)
    k.box((2.6, 0.6, 1.4), (0, 3.4, 0.4), paint=NXK, taper=0.85); m = k.mark(); k.hoop(1.4, 0.3, NXK, n=18); k.disc(1.25, n=18, paint=NXW); [k.box((0.24, 0.24, 0.3), (math.cos(a) * 1.4, math.sin(a) * 1.4, -0.15), paint=NXL) for a in [i / 8 * math.tau for i in range(8)]]; k.group(m, rot=(90, 0, 0)); k.group(m, (0, 3.4, 3.1))
    for s in (-1, 1):
        for i, y in enumerate((-1.9, 0.3, 2.3)):
            m = k.mark(); k.box((0.95, 0.95, 0.4), paint=ICD); k.box((0.75, 0.75, 3.0), (0, 0, 0.3), paint=NXK, taper=0.85); [k.tube([(-s * 0.4, -0.14, 0.9 + j * 0.55), (-s * 0.42, 0.14, 1.05 + j * 0.55), (-s * 0.4, 0, 1.25 + j * 0.55)], 0.05, NXL, n=4) for j in range(4)]; [k.box((0.3, 0.05, 0.07), (0, -0.4, 0.9 + j * 0.5), rot=(0, 30 * (-1) ** j, 0), paint=NXL) for j in range(4)]
            k.tube([(s * 0.3, 0, 3.1), (s * 0.55, 0, 3.7), (s * 0.15, 0, 4.35), (-s * 0.5, 0, 4.3)], [0.4, 0.38, 0.3, 0.02], NXK, n=6); k.ball(0.42, (-s * 0.12, 0, 3.7), paint=NXW, sub=2); [k.cyl(0.09, 0.0, 0.6, (s * 0.3 - s * j * 0.2, -0.1, 4.2 - 0.35 * (j == 0)), rot=(180, 0, 0), n=4, paint=ICD) for j in range(2)]
            k.group(m, (s * (4.0 - 0.18 * i), y, 0.3), (0, -s * 9, -s * 6)); k.lamp(s * 3.4, y, 4, '#90d0ff')
    k.lamp(0, 1.5, 9, '#a0d8ff')
TIS = P('#4c4432', top='#80765a', blotch=0.4, up=0.2); TID_ = P('#2c281e', top='#4e4836', blotch=0.35); TRED = P('#5a1610', top='#8a2c1e', blotch=0.4, smooth=True); TGL = P('#6a4a14', top='#a87c2c', up=0.35); GEM = G('#30d080', 0.5)
def titanhead(k, x, y, z, s, glow, rot=0):  # the Tribunal's faces: a smooth grave head on a collar, its features cut deep
    m = k.mark(); k.box((2.0 * s, 1.3 * s, 0.6 * s), (0, 0.2 * s, 0), paint=TID_, taper=0.9); k.cyl(0.62 * s, 0.55 * s, 0.6 * s, (0, 0.2 * s, 0.5 * s), n=9, paint=TIS); k.ball(1, (0, 0.2 * s, 1.95 * s), scale=(0.88 * s, 0.95 * s, 1.15 * s), paint=TIS, sub=3); k.box((0.85 * s, 0.5 * s, 0.5 * s), (0, -0.4 * s, 0.95 * s), paint=TIS, taper=1.15)
    k.box((1.45 * s, 0.28 * s, 0.2 * s), (0, -0.72 * s, 2.15 * s), paint=TIS); k.tube([(0, -0.76 * s, 2.2 * s), (0, -0.95 * s, 1.85 * s), (0, -1.02 * s, 1.6 * s)], [0.12 * s, 0.15 * s, 0.22 * s], TIS, n=5); k.box((0.6 * s, 0.12 * s, 0.09 * s), (0, -0.72 * s, 1.27 * s), paint=TID_)
    for q in (-1, 1): k.box((0.36 * s, 0.1 * s, 0.13 * s), (q * 0.36 * s, -0.71 * s, 1.95 * s), paint=glow); k.box((0.2 * s, 0.5 * s, 0.6 * s), (q * 0.88 * s, 0.25 * s, 1.6 * s), paint=TGL); k.tube([(q * 0.5 * s, -0.66 * s, 1.75 * s), (q * 0.42 * s, -0.7 * s, 1.35 * s)], 0.035 * s, glow, n=4)
    k.tube([(0, -0.55 * s, 2.8 * s), (0, 0.2 * s, 3.15 * s), (0, 1.0 * s, 2.7 * s)], 0.14 * s, TGL, n=5); k.dia(0.2 * s, 0, -0.75 * s, 2.55 * s, glow, 0.08); k.group(m, (x, y, z), (0, 0, rot))
@remake
def hos_tribunal(k):  # the Tribunal of Ages: three stone faces round a carved round stage, beams of light meeting over the tablet
    BM = G('#ffe8a0', 0.65); k.dais(12, 5.0, 0.4, 0, 2.0, TID_, 1); titanhead(k, 0, 3.0, 0.4, 1.35, G('#ffd060', 0.7)); titanhead(k, -4.0, 1.7, 0.4, 1.1, G('#70b8ff', 0.7), 30); titanhead(k, 4.0, 1.7, 0.4, 1.1, G('#c080ff', 0.7), -30)
    k.cyl(2.7, 2.5, 0.7, (0, -1.4, 0), n=8, paint=TIS); k.disc(2.3, (0, -1.4, 0.72), n=20, paint=TGL); k.disc(2.05, (0, -1.4, 0.74), n=20, paint=TID_); [k.hoop(r, 0.06, TGL, 0, -1.4, 0.78, 20) for r in (1.5, 0.8)]; star(k, 1.5, 0.78, 0.05, TGL, 6, 0, -1.4); [k.box((0.3, 0.12, 0.34), (math.cos(a) * 2.45, -1.4 + math.sin(a) * 2.45, 0.2), rot=(0, 0, math.degrees(a) + 90), paint=TGL) for a in [i / 8 * math.tau + 0.39 for i in range(8)]]
    T = ((0, 0.6, 3.9), (-1.5, -0.6, 2.0), (1.5, -0.6, 2.0)); [k.tube([T[i], T[(i + 1) % 3]], 0.05, BM, n=4) for i in range(3)]; [k.ball(0.2, t, paint=BM, sub=2) for t in T]; k.box((0.9, 0.24, 1.2), (0, -0.7, 0.8), rot=(-14, 0, 0), paint=TGL); k.box((0.65, 0.06, 0.9), (0, -0.88, 0.98), rot=(-14, 0, 0), paint=BM); k.lamp(0, -1, 9, '#ffe0a0')
@remake
def hol_throne(k):  # Loken's stair: a broad flight with a white-lit runner, the seat under a ring of metal, red marble columns and an arch set with green gems
    k.dais(12, 5.4, 0.4, 0, 1.6, TID_, 1); [k.box((8.6 - i * 0.5, 0.6, 0.24 * (i + 1)), (0, -2.6 + i * 0.52, 0), paint=TIS) for i in range(6)]; k.box((6.6, 3.0, 1.45), (0, 2.0, 0), paint=TIS); LT = G('#f0f4e8', 0.55)
    for i in range(6): k.box((1.5, 0.62, 0.05), (0, -2.62 + i * 0.52, 0.24 * (i + 1)), paint=TGL); k.box((0.42, 0.63, 0.06), (0, -2.63 + i * 0.52, 0.24 * (i + 1) + 0.01), paint=LT)
    k.box((1.5, 1.6, 0.06), (0, 1.1, 1.45), paint=TGL); k.box((0.42, 1.6, 0.08), (0, 1.1, 1.45), paint=LT); k.box((2.2, 1.3, 0.7), (0, 2.2, 1.45), paint=TID_); k.box((1.8, 0.4, 1.9), (0, 2.8, 2.0), paint=TID_, taper=0.85); [k.box((0.4, 1.4, 1.2), (s * 1.1, 2.2, 1.45), paint=TGL) for s in (-1, 1)]
    for r, w, p in ((1.35, 0.13, P('#7a7c78', top='#b8bab0', smooth=True)), (1.02, 0.06, LT)): m = k.mark(); k.hoop(r, w, p, n=24); k.group(m, rot=(90, 0, 0)); k.group(m, (0, 2.6, 3.8))
    k.box((0.12, 0.12, 1.5), (0, 2.55, 3.3), paint=LT)
    for s in (-1, 1):
        x = s * 4.4; k.cyl(1.05, 0.95, 0.8, (x, 1.9, 0.3), n=10, paint=TIS); k.cyl(0.7, 0.78, 3.4, (x, 1.9, 1.1), n=12, paint=TRED); [k.cyl(0.84, 0.84, 0.2, (x, 1.9, z), n=12, paint=TGL) for z in (1.15, 4.3)]; k.box((1.7, 1.7, 0.6), (x, 1.9, 4.5), paint=TIS); k.ball(0.32, (x, 0.85, 0.75), paint=GEM, sub=2); k.box((0.9, 0.9, 0.4), (x, 0.85, 0.35), paint=TID_)
        k.tube([(x, 2.1, 5.2), (s * 3.2, 2.2, 6.2), (s * 1.7, 2.2, 6.9), (0, 2.2, 7.1)], [0.5, 0.45, 0.42, 0.45], TIS, n=6); m = k.mark(); k.ball(0.34, (0, 0, 0), paint=GEM, sub=2); k.hoop(0.42, 0.08, TGL, n=10); k.group(m, rot=(90, 0, 0)); k.group(m, (s * 2.5, 1.7, 6.5))
    k.lamp(0, 0.4, 10, '#ffeec0'); [k.lamp(s * 4.4, 0, 4, '#70f0a8') for s in (-1, 1)]
# ---- Icecrown again ----
def ironspire(k, x, y, h, r=0.4): k.cyl(r * 1.3, r, h * 0.2, (x, y, 0), n=6, paint=IKD); k.cyl(r * 0.8, 0.02, h * 0.85, (x, y, h * 0.18), n=5, paint=IKN); [k.tube([(x, y, h * z), (x + s * r * 1.7, y - 0.1, h * (z + 0.05)), (x + s * r * 1.5, y - 0.1, h * (z + 0.17))], [r * 0.35, r * 0.25, 0.01], IKN, n=4) for s in (-1, 1) for z in (0.22, 0.45)]
@remake
def fos_gate(k):  # the watchmen's gate: two iron helms with burning eyes, the bronze walk between, a horned arch and chains over it
    [soultower(k, s * 3.2, 1.4, 4.8, 1.05) for s in (-1, 1)]; k.box((3.4, 4.2, 0.3), (0, 0.3, 0), paint=IKG); [k.hoop(r, 0.09, IKD, 0, 0.2, 0.33, 14) for r in (1.35, 0.8)]; k.skull(0, 0.0, 0.34, 0.5, TUSK); k.tube([(-2.3, 1.7, 3.9), (-1.2, 1.7, 5.0), (0, 1.7, 5.3), (1.2, 1.7, 5.0), (2.3, 1.7, 3.9)], [0.4, 0.34, 0.42, 0.34, 0.4], IKN, n=6); [horn(k, [(s * 0.4, 1.6, 5.4), (s * 1.0, 1.5, 6.0), (s * 0.9, 1.4, 6.9)], 0.24, IKN, 5) for s in (-1, 1)]; k.dia(0.4, 0, 1.25, 5.3, EYEF, 0.14)
    [k.chain((x, 1.5, 4.9), (x, 1.4, 2.6 + 0.4 * abs(x)), IKN, 0.08) for x in (-1.2, -0.5, 0.5, 1.2)]; [k.ball(0.2, (x, 1.4, 2.5 + 0.4 * abs(x)), paint=SL) for x in (-1.2, 1.2)]; [k.lamp(s * 2.8, -0.6, 7, '#ff8040') for s in (-1, 1)]; k.lamp(0, 0, 6, '#50c0ff')
@remake
def pos_throne(k):  # the Scourgelord's ledge: a claw of iron holding a blue star, spires behind, peaks streaked with snow
    PK = P('#24404a', top='#4a6e78', blotch=0.4, up=0.3); SNW = P('#5a7c8c', top='#a4c0cc', soft=True); k.dais(10, 5.6, 0.7, 0, 0.4, IKD, 2)
    for x, y, h, r in ((-5.0, 3.0, 5.4, 2.0), (4.9, 3.0, 6.2, 2.1), (-2.7, 3.9, 3.8, 1.5), (2.4, 4.0, 4.4, 1.6)): k.cyl(r, 0.05, h, (x, y, 0), n=6, paint=PK, jitter=0.16); [k.tube([(x + math.cos(a) * r * 0.1, y - 0.05 + math.sin(a) * r * 0.1, h * 0.93), (x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5, h * 0.55), (x + math.cos(a + 0.25) * r * 0.78, y + math.sin(a + 0.25) * r * 0.78, h * 0.26)], [0.14, 0.2, 0.02], SNW, n=4) for a in (-2.4, -1.5, -0.7)]
    k.cyl(0.9, 0.7, 0.6, (0, 0.6, 0.7), n=8, paint=IKN); k.cyl(0.35, 0.5, 0.8, (0, 0.6, 1.3), n=8, paint=IKN); [k.tube([(math.cos(a) * 0.4, 0.6 + math.sin(a) * 0.4, 2.0), (math.cos(a) * 1.25, 0.6 + math.sin(a) * 1.25, 2.6), (math.cos(a) * 1.3, 0.6 + math.sin(a) * 1.3, 3.6), (math.cos(a) * 0.7, 0.6 + math.sin(a) * 0.7, 4.7)], [0.26, 0.28, 0.2, 0.01], IKN, n=5) for a in (0.4, 2.74, 3.7, 5.7)]; k.ball(0.75, (0, 0.6, 3.1), paint=SL, sub=2); k.ball(0.42, (0, 0.05, 3.2), paint=SLW, sub=2)
    [ironspire(k, s * x, y, h) for s in (-1, 1) for x, y, h in ((3.4, 1.6, 4.6), (4.4, 0.6, 3.6), (2.3, 2.4, 5.4))]; [k.chain((s * 3.4, 1.4, 2.4), (s * 1.2, 0.7, 2.6), IKN, 0.09, 0.8, 9) for s in (-1, 1)]; k.lamp(0, -0.8, 11, '#60c8ff')
@remake
def pos_gate(k):  # the slavers' gate: ribs of iron bent over the road, cages hung from them, spires either side
    for y in (2.0, 0.6): k.tube([(-3.4, y, 0), (-3.6, y, 2.6), (-2.6, y, 4.8), (-0.6, y, 5.9)], [0.5, 0.42, 0.32, 0.03], IKN, n=6); k.tube([(3.4, y, 0), (3.6, y, 2.6), (2.6, y, 4.8), (0.6, y, 5.9)], [0.5, 0.42, 0.32, 0.03], IKN, n=6)
    k.skull(0, 0.9, 4.9, 1.5, IKN, eyes=SL, horns=True); k.tube([(-2.6, 1.3, 4.7), (0, 1.3, 4.9), (2.6, 1.3, 4.7)], 0.16, IKD, n=5)
    for s in (-1, 1): k.chain((s * 1.7, 1.2, 4.7), (s * 1.7, 1.1, 3.4), IKN); k.cage(s * 1.7, 1.1, 1.1, 1.1, 1.4, IKN, z=1.9); k.cyl(0.7, 0.05, 0.35, (s * 1.7, 1.1, 3.35), n=6, paint=IKD); [ironspire(k, s * x, y, h, 0.32) for x, y, h in ((4.4, 1.6, 4.4), (4.9, 0.4, 3.2), (4.3, -0.8, 2.2))]; k.brazier(s * 2.9, -1.0, IKN, fire=SL, fire2=SLW, colour='#60c8ff'); k.cluster(s * 5.0, -0.6, 0.6, P('#1c4a40', top='#48a084', up=0.35), 4)
    k.bones(7, 0.9, 0.6, -0.8, 0.0); k.lamp(0, -0.4, 8, '#60c8ff')
# ---- the Ruby Sanctum: black bent trees with small red heads ----
RBK = P('#1e1512', top='#3e2c26', blotch=0.4); RLF = P('#48140e', top='#7a2a1c', blotch=0.5, soft=True); RLD = P('#320e0c', top='#5a1c16', blotch=0.45, soft=True)
def dragontree(k, x, y, h, s=1.0, crowns=True, seed=0, glow=False):
    m = k.mark(); k.tube([(0, 0, 0), (0.25, 0, h * 0.2), (-0.15, 0.1, h * 0.42), (0.1, 0, h * 0.58)], [0.95, 0.62, 0.52, 0.46], RBK, n=8); [k.tube([(0, 0, 0.7), (math.cos(a) * 0.9, math.sin(a) * 0.9, 0.24), (math.cos(a + 0.3) * 1.9, math.sin(a + 0.3) * 1.9, 0.0)], [0.42, 0.26, 0.04], RBK, n=5) for a in [i * 1.05 + seed for i in range(6)]]
    for i in range(6):
        a = i * 1.05 + 0.3 + seed; r = 1.5 + 0.5 * (i % 3); z = h * (0.72 + 0.08 * (i % 3)); X, Y = math.cos(a) * r, math.sin(a) * r * 0.8; k.tube([(0.05, 0, h * 0.5), (X * 0.4, Y * 0.4, h * 0.64), (X * 0.85, Y * 0.85, z * 0.95), (X * 1.15, Y * 1.15, z * 1.1)], [0.32, 0.22, 0.13, 0.02], RBK, n=5); k.tube([(X * 0.7, Y * 0.7, z * 0.88), (X * 0.75 + 0.5, Y * 0.7 - 0.3, z * 1.0), (X * 0.6 + 0.8, Y * 0.7 - 0.3, z * 1.18)], [0.12, 0.08, 0.01], RBK, n=4)
        if crowns: [k.ball(1, (X * 1.1 + dx, Y * 1.1 + dy, z * 1.12 + dz), scale=(q, q, q * 0.55), paint=RLF if (i + j) % 3 else RLD, sub=2, jitter=0.14) for j, (dx, dy, dz, q) in enumerate(((0, 0, 0, 0.85), (0.6, -0.3, -0.12, 0.55), (-0.5, 0.35, 0.1, 0.6)))]
        elif glow: k.flame(X * 1.05, Y * 1.05, z * 1.02, 0.3)
    k.group(m, (x, y, 0), (0, 0, 0), s)
@remake
def rub_tree(k):  # the great tree: black and bent, its red heads small and flat, fallen leaves about its roots
    GRN_ = P('#2a2a14', top='#4a4822', blotch=0.45); k.ball(1, (0, 0, -0.2), scale=(4.4, 3.6, 0.75), paint=GRN_, sub=3, jitter=0.03); m = k.mark(); dragontree(k, 0, 0.6, 6.4, 1.15); k.group(m, (0, 0, 0.3)); [k.ball(0.14, (math.cos(i * 2.4) * (1.6 + 0.16 * i), math.sin(i * 2.4) * (1.3 + 0.13 * i), 0.36 - 0.012 * i), scale=(1.3, 1, 0.2), paint=RLF if i % 2 else RLD, sub=1) for i in range(16)]; [k.rock(r, (x, y, 0.1), paint=P('#3a302c', top='#5e504a'), scale=(1.3, 1, 0.7)) for x, y, r in ((-3.4, -0.9, 0.7), (3.3, -1.0, 0.55), (3.0, 1.8, 0.8))]; _W.shrub(k, -2.4, -1.9, 0.8); _W.shrub(k, 2.0, -2.2, 0.6, _W.REDD); k.lamp(0, -2, 7, '#ff9070')
@remake
def rub_burnt(k):  # what the invaders left of the grove: stripped black trunks still alight, ash about them
    ASH = P('#17120f', top='#2e2520', blotch=0.4); k.ball(1, (0, 0, -0.25), scale=(4.7, 3.6, 0.5), paint=ASH, sub=3, jitter=0.03); dragontree(k, -2.3, 1.3, 5.0, 0.95, False, 0.5, True); dragontree(k, 2.5, 1.5, 4.4, 0.9, False, 2.0, True); k.fallen(0.4, -0.9, 4.2, 0.42, RBK, 12); [k.flame(x, y, 0.2, h) for x, y, h in ((-0.6, -0.8, 0.8), (0.9, -0.6, 0.6), (-3.0, -0.6, 0.55), (3.1, -0.4, 0.5))]; [k.ball(0.16, (x, y, 0.2), scale=(1.3, 1, 0.5), paint=FIRE, sub=1) for x, y, _ in around(9, 2.2, 0.3)]; k.lamp(0, -0.8, 10, '#ff8040')
