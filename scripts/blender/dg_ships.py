# Icecrown Citadel's Gunship Battle and Valithria Dreamwalker (Steve 2026-12-28; the census and which picture each is from: docs/raid-encounters.md):
# The Skybreaker's stern beside Orgrim's Hammer's (dg_raids_citadel.py `icc_gunship`), and the green dragon again, larger and after her two large pictures.
from dungeonkit import *
from dg_outland import at, horn
from dg_remade import remake
from dg_raids_citadel import IRN, PLK, PLD, STU, BLU, BLL, TED, BLACK

HULL = P('#8c8260', top='#d8d0a4', blotch=0.25); BRZ = P('#5e5630', top='#a49c62', blotch=0.3, up=0.25); BRD = P('#4c4220', top='#8c7c40', blotch=0.3); TILE = P('#5c4428', top='#94724a', blotch=0.4); TUR = P('#5c7078', top='#a8bcc4', blotch=0.25); RNG = P('#1c4a9c', top='#4c8ce0', blotch=0.2)
def turret(k, x, y, s=1.0):   # a round iron turret in its blue ring trimmed with gold
    k.cyl(1.35 * s, 1.55 * s, 0.7 * s, (x, y, 0), n=14, paint=TUR); k.cyl(1.75 * s, 1.75 * s, 0.5 * s, (x, y, 0.7 * s), n=16, paint=RNG); k.cyl(1.8 * s, 1.8 * s, 0.1 * s, (x, y, 0.9 * s), n=16, paint=GOLD); k.cyl(1.2 * s, 1.05 * s, 0.9 * s, (x, y, 1.2 * s), n=14, paint=TUR)
    k.cyl(1.25 * s, 1.25 * s, 0.14 * s, (x, y, 2.1 * s), n=14, paint=TUR); [k.cyl(0.09 * s, 0.09 * s, 0.08 * s, (x + math.cos(a) * 1.0 * s, y + math.sin(a) * 1.0 * s, 2.24 * s), n=6, paint=BRZ) for a in [i * 1.047 for i in range(6)]]; k.tube([(x, y - 0.8 * s, 1.6 * s), (x, y - 2.0 * s, 1.75 * s)], [0.24 * s, 0.17 * s], IRN, n=8)
def lattice(k, x, y, z, w, h):   # a stern window: lit panes behind crossed leads, in a bronze frame
    k.box((w + 0.24, 0.2, h + 0.24), (x, y, z - 0.12), paint=BRZ); k.box((w, 0.12, h), (x, y - 0.08, z), paint=STU); [k.box((0.05, 0.08, h), (x - w / 2 + (i + 1) * w / 4, y - 0.16, z), paint=PLD) for i in range(3)]; [k.box((w, 0.08, 0.05), (x, y - 0.16, z + (i + 1) * h / 4), paint=PLD) for i in range(3)]
@model
def icc_skybreaker(k):   # The Skybreaker: the lit cabin at her stern in cream and bronze, stairs up to its deck, the bronze dragon with its wings spread, a blue-ringed turret either side
    k.box((8.6, 2.6, 2.7), (0, 2.8, 0), paint=PLK, taper=1.04); [k.box((0.42, 0.5, 2.9), (x, 1.5, 0), paint=HULL) for x in (-4.3, -2.2, 2.2, 4.3)]; k.box((9.4, 3.0, 0.34), (0, 2.8, 2.7), paint=HULL); k.box((9.0, 2.7, 0.12), (0, 2.8, 3.02), paint=TILE)
    [lattice(k, x, 1.44, 0.75, 1.3, 1.5) for x in (-3.25, 3.25)]; k.box((1.8, 0.3, 2.3), (0, 1.46, 0), paint=BRZ); k.box((1.3, 0.2, 1.95), (0, 1.36, 0), paint=PLD); [k.box((1.36, 0.08, 0.1), (0, 1.24, z), paint=BRZ) for z in (0.5, 1.4)]; [k.box((0.6, 0.16, 0.7), (x, 1.36, 1.2), paint=STU) for x in (-1.45, 1.45)]
    k.box((4.6, 1.5, 1.7), (0, 3.3, 3.1), paint=PLK); k.box((5.2, 2.0, 0.26), (0, 3.2, 4.8), paint=HULL); [lattice(k, x, 2.5, 3.45, 0.95, 1.0) for x in (-1.35, 0, 1.35)]; [k.tube([(s * 4.5, 1.5, 3.2), (s * 4.5, 1.5, 4.0)], 0.13, HULL, n=6) for s in (-1, 1)]; [k.tube([(s * 2.5, 1.5, 3.75), (s * 4.5, 1.5, 3.95), (s * 4.6, 3.9, 3.95)], 0.12, HULL, n=6) for s in (-1, 1)]
    # (the figurehead: a bronze dragon's neck and head stooped out over the cabin's roof, its wings of long lapped plates either side)
    k.tube([(0, 3.9, 4.9), (0, 3.6, 6.2), (0, 2.5, 7.1), (0, 1.3, 7.0)], [0.75, 0.62, 0.5, 0.42], BRZ, n=8); k.box((0.95, 1.2, 0.8), (0, 0.8, 6.6), paint=BRZ, taper=0.8); k.box((0.62, 1.1, 0.42), (0, -0.2, 6.7), paint=BRZ, taper=0.8); k.box((0.5, 0.9, 0.18), (0, -0.1, 6.42), paint=BRD)
    [(horn(k, [(s * 0.35, 1.1, 7.3), (s * 0.6, 2.0, 7.9), (s * 0.7, 3.0, 8.0)], 0.2, BRZ), k.box((0.1, 0.26, 0.1), (s * 0.42, 0.42, 7.05), paint=STU), [k.tube([(s * 0.5, 3.5, 5.6 + i * 0.12), (s * (1.9 + i * 0.35), 3.4, 6.9 + i * 0.05 - i * i * 0.1), (s * (4.6 - i * 0.35), 3.8, 7.5 - i * 0.62)], [0.3, 0.42, 0.06], BRZ if i % 2 else HULL, n=6, flat=(1.0, 0.35)) for i in range(4)]) for s in (-1, 1)]
    [turret(k, s * 5.1, 0.4, 0.92) for s in (-1, 1)]; [k.banner(s * 2.2, 0.9, 3.0, 0.9, RNG, BRZ, GOLD) for s in (-1, 1)]; k.lamp(0, 0.2, 9, '#ffc060')

GRN = P('#1f6a3a', top='#58b45c', blotch=0.4, var='#6a9a30'); GRB = P('#7c8a3c', top='#c4c878', blotch=0.3); SPN = P('#44240f', top='#8a5426', blotch=0.35); IVO = P('#b09a60', top='#fff0c4', smooth=True); WNG = P('#7c8a1c', top='#d8d44c', blotch=0.3, soft=True); ORG = P('#a84414', top='#f08a34', blotch=0.2); CLW = P('#141414', top='#3c3c40')
@remake
def icc_dream(k):   # Valithria Dreamwalker lying low on her ring of blue runes: head along the floor to the left, a back of lapped brown plates, a wing folded each side, its claw hooked over
    k.dais(9.8, 9.8, 0.14, p=TED, round_=26); [k.tube([(math.sin(i * 0.2417) * r, math.cos(i * 0.2417) * r, 0.18) for i in range(27)], 0.09, BLU, n=4) for r in (4.6, 3.9)]; [k.box((0.16, 0.7, 0.04), (math.sin(a) * 4.25, math.cos(a) * 4.25, 0.17), rot=(0, 0, -math.degrees(a) + 30), paint=BLL) for a in [i * 0.5236 for i in range(12)]]
    S = [(4.0, 0.9, 0.35), (4.3, 1.9, 0.5), (3.4, 2.3, 0.95), (2.2, 1.6, 1.45), (0.9, 0.9, 1.6), (-0.4, 0.4, 1.4), (-1.5, -0.1, 1.05), (-2.4, -0.7, 0.8)]; R = [0.1, 0.35, 0.8, 1.35, 1.45, 1.15, 0.85, 0.68]
    k.tube(S, R, GRN, n=12); k.tube([(2.4, 1.0, 0.75), (0.8, 0.35, 0.8), (-0.7, -0.2, 0.7), (-2.2, -0.95, 0.5)], [0.8, 1.05, 0.75, 0.42], GRB, n=9)
    # (the plates down her back, each lapping the next)
    for i in range(13):
        t = 0.9 + i * 0.47; j = min(int(t), 6); f = t - j; x, y, z = [S[j][c] + (S[j + 1][c] - S[j][c]) * f for c in range(3)]; r = R[j] + (R[j + 1] - R[j]) * f; h = math.degrees(math.atan2(S[j + 1][1] - S[j][1], S[j + 1][0] - S[j][0]))
        k.ball(0.5, (x, y, z + r * 0.8), scale=(0.85, 0.6 + r * 0.95, 0.5 + r * 0.14), rot=(0, 0, h), paint=SPN, sub=2); k.cyl(0.13, 0, 0.42, (x, y, z + r * 0.98), rot=(0, 14, h), n=5, paint=IVO)
    def head():
        k.ball(0.8, (0, 0.3, 0.72), scale=(0.95, 1.15, 0.85), paint=GRN, sub=3); k.box((0.95, 1.5, 0.56), (0, -0.95, 0.4), paint=GRN, taper=0.78, bevel=0.12); k.ball(0.45, (0, -1.6, 0.68), scale=(1.0, 0.8, 0.7), paint=GRN, sub=2); k.box((0.84, 1.5, 0.24), (0, -0.85, 0.08), paint=GRB, bevel=0.06)
        horn(k, [(0, -1.55, 0.95), (0, -1.8, 1.5), (0, -1.6, 2.05)], 0.24, IVO)
        for s in (-1, 1):
            horn(k, [(s * 0.42, 0.5, 1.3), (s * 0.85, 0.95, 2.4), (s * 0.72, 1.0, 3.7)], 0.27, IVO, 8); horn(k, [(s * 0.62, 0.3, 1.0), (s * 1.15, 0.75, 1.6), (s * 1.1, 1.0, 2.4)], 0.17, ORG, 6); horn(k, [(s * 0.7, 0.4, 0.6), (s * 1.2, 0.95, 0.85), (s * 1.35, 1.3, 1.4)], 0.13, IVO, 6)
            k.ball(0.13, (s * 0.52, -0.42, 0.95), paint=P('#d8a020', top='#ffe070'), sub=2); k.box((0.3, 0.6, 0.12), (s * 0.45, -0.4, 1.02), rot=(0, s * 18, 0), paint=GRN); [k.cyl(0.055, 0, 0.2, (s * (0.4 - i * 0.02), -0.5 - i * 0.26, 0.42), rot=(180, 0, 0), n=4, paint=IVO) for i in range(5)]
    at(k, -3.4, -1.5, -46, head)
    # (the wings: up to the elbow, its orange claw hooked over, the long finger laid back along the floor and the skin hung between)
    for s in (-1, 1):
        a = Vector((-0.5, 0.2 + s * 0.7, 2.0)); e = Vector((-1.0, -0.2 + s * 1.9, 3.5 if s > 0 else 2.9)); tips = [Vector((3.9, 1.9 + s * 2.1, 0.35)), Vector((3.0, 1.1 + s * 2.5, 0.25)), Vector((1.6, 0.5 + s * 2.5, 0.25))]; root = Vector((2.4, 1.6 + s * 0.9, 1.7))
        k.tube([a, a.lerp(e, 0.55) + Vector((-0.15, 0, 0.1)), e], [0.42, 0.34, 0.26], GRN, n=8); horn(k, [e, e + Vector((-0.75, -0.2, -0.05)), e + Vector((-0.95, -0.3, -0.85))], 0.27, ORG, 7); horn(k, [e + Vector((-0.92, -0.28, -0.7)), e + Vector((-0.9, -0.3, -1.4))], 0.12, CLW, 5)
        fingers = [[e.lerp(t, q) + Vector((0, 0, 0.45 * math.sin(q * math.pi))) for q in (0, 0.35, 0.7, 1)] for t in tips]; [k.tube(f, [0.2, 0.17, 0.12, 0.05], GRN, n=6) for f in fingers]
        edge = [root] + [None]; rows = [[a, a.lerp(root, 0.5), root, root]] + fingers
        V = [tuple(v) for r in rows for v in r]; V += [tuple(Vector(v) - Vector((0, s * 0.05, 0.08))) for v in V]; F = []; n = 16
        for i in range(3):
            for j in range(3): q = [i * 4 + j, i * 4 + j + 1, i * 4 + j + 5, i * 4 + j + 4]; F += [tuple(q), tuple(n + c for c in q[::-1])]
        k.sheet(V, F, WNG)
    # (her forelegs, the claws spread on the runes)
    for x, y in ((-1.5, -1.6), (0.9, -1.2)): k.tube([(x + 0.6, y + 0.7, 0.8), (x + 0.15, y - 0.1, 0.5), (x - 0.3, y - 0.5, 0.24)], [0.45, 0.32, 0.24], GRN, n=8); [horn(k, [(x - 0.35 + q * 0.22, y - 0.6, 0.3), (x - 0.45 + q * 0.3, y - 0.95, 0.32), (x - 0.5 + q * 0.32, y - 1.15, 0.12)], 0.11, CLW, 5) for q in (-1, 0, 1)]
    k.lamp(0, -1.0, 10, '#4c9cff')
