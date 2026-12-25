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
def sth_nests(k):  # Veil Sethek: huts of leaned branches about a fire, lamps strung over them, a nest or two of eggs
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
