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

@remake
def icc_dream(k):   # the ring of blue runes Valithria Dreamwalker lies on. She herself is a figure (dragon.py valithria, asleep: `drawDream`, view.ts); `solid` is her body as she lies
    k.dais(9.8, 9.8, 0.14, p=TED, round_=26); [k.tube([(math.sin(i * 0.2417) * r, math.cos(i * 0.2417) * r, 0.18) for i in range(27)], 0.09, BLU, n=4) for r in (4.6, 3.9)]; [k.box((0.16, 0.7, 0.04), (math.sin(a) * 4.25, math.cos(a) * 4.25, 0.17), rot=(0, 0, -math.degrees(a) + 30), paint=BLL) for a in [i * 0.5236 for i in range(12)]]
    k.solid = [[0.61, -0.66, 1.9], [-0.68, 0.73, 1.6], [-1.70, 1.97, 1.1], [-2.59, 2.92, 0.8], [-3.02, 0.74, 0.7], [-0.53, 3.06, 0.7], [-0.25, -2.96, 0.9], [2.97, 0.04, 0.9], [1.01, -3.43, 0.8], [3.35, -1.25, 0.8], [1.91, -2.05, 1.1]]
    k.lamp(0, -1.0, 10, '#4c9cff')
