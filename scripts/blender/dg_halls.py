# The built dungeons, west to east: Shadowfang Keep, Blackfathom Deeps, the Stockades, Gnomeregan, the four wings of the
# Scarlet Abbey and the Sunken Temple, each after its Classic WoW self: its own floor, walls, columns and light, what its
# rooms are furnished with, and its set pieces. Rooms' names are in scripts/wow-maps/dungeons.txt.
from dungeonkit import *

import random
def reg(code, **fs):
    for n, f in fs.items(): MODELS[f'{code}_{n}'] = f
def F(c, blotch=0.08): return P(c, dark=1, blotch=blotch, refine=False)
def buttress(k, p, d, h=3.2, x=1.75, y=-0.4): [k.box((0.55, 0.45, h), (s * x, y, 0), paint=d, taper=0.8) for s in (-1, 1)]
def window(k, p, glass, x=0, y=-0.4, z=1.3, w=1.0, h=1.7):
    """A pointed window, lit from the other side."""
    k.box((w + 0.35, 0.12, h + 0.2), (x, y, z - 0.15), paint=p); k.box((w, 0.16, h), (x, y - 0.02, z), paint=glass); k.dia(w * 0.7, x, y - 0.01, z + h, glass, 0.14)
    k.box((0.09, 0.22, h + 0.3), (x, y - 0.02, z), paint=p); k.box((w, 0.22, 0.09), (x, y - 0.02, z + h * 0.5), paint=p)
def crenels(k, p, h, n=4, t=0.7): [k.box((0.55, t, 0.5), (-1.5 + i, 0, h), paint=p) for i in range(n)]
def torch(p=IRON, d=IRON, col='#ffa04c', h=1.1):
    def f(k): k.cyl(0.28, 0.2, 0.15, n=8, paint=p); k.cyl(0.1, 0.08, h, n=6, paint=p); k.cyl(0.18, 0.44, 0.34, (0, 0, h), n=8, paint=d); k.lamp(0, 0, 6, col)
    return f
def feast(p, cloth=None, mug=BRASS, w=3.2):
    def f(k):
        k.table(0, 0, w, 1.3, p); k.bench(0, -1.15, w * 0.85, p); k.bench(0, 1.15, w * 0.85, p)
        if cloth: k.box((w * 0.98, 0.5, 0.03), (0, 0, 0.85), paint=cloth)
        for i in range(4): x = -w * 0.38 + i * w * 0.25; k.cyl(0.18, 0.2, 0.05, (x, -0.35 if i % 2 else 0.35, 0.87), n=8, paint=mug); k.cyl(0.08, 0.1, 0.2, (x + 0.3, -0.3 if i % 2 else 0.3, 0.87), n=6, paint=mug)
        k.ball(0.22, (0, 0, 0.98), scale=(1.4, 1, 0.8), paint=MEAT); k.candles(w * 0.3, 0, 0.12, z=0.86, n=2, lamp=False)
    return f

# ==== Shadowfang Keep: a damp castle of grey-violet stone, torchlight, rust-orange cloth, wolves and a mad wizard ====
KS = P('#4e4a54', top='#7e7884', blotch=0.3, var='#48443e', freq=0.7); KD = P('#302c36', top='#544e5a', blotch=0.3); RUST = P('#84360f', top='#b8581e', soft=True); SILV = P('#6a7280', top='#aab4c4', up=0.4); ARUG = G('#8a48e0', 0.5); GLASS = G('#6a90d8', 0.4)
def sfk_wall_b(k): k.wall(KS, KD, 3.4); buttress(k, KS, KD); window(k, KD, GLASS); k.lamp(0, -1.2, 5, '#88a8ff')
def sfk_wall_a(k): k.wall(KS, KD, 3.4); buttress(k, KS, KD); k.banner(0, -0.55, 3.2, 1.3, RUST, mark=SILV, torn=True)
reg('sfk', floor=lambda k: k.floor('cobbles', F('#625a58'), F('#3a3436')), floor2=lambda k: k.floor('flags', F('#66584a'), F('#30281f')),
    wall_a=sfk_wall_a, wall_b=sfk_wall_b, wall_c=lambda k: (k.wall(KS, KD, 3.4), buttress(k, KS, KD), k.ivy(P('#2a3a2a', top='#46603c', soft=True), -0.42, 5, 0, 1.6)),
    low=lambda k: (k.low(KS, KD, 0.7), [k.box((0.7, 0.6, 0.4), (x, 0, 0.9), paint=KS) for x in (-1.3, 1.3)]), col=lambda k: k.col(0, 0, 4.0, 0.55, KS, KD, n=8), torch=torch(),
    table=feast(WOOD_D, RUST), bed=lambda k: (k.bed(0, 0, WOOD_D, RUST), k.chest(0, -1.5)), shelf=lambda k: k.shelf(0, 0, 2.8, 2.6), hay=lambda k: (k.box((1.3, 0.9, 0.8), paint=STRAW, rot=(0, 0, 8)), k.box((1.1, 0.8, 0.7), (0.2, 0.1, 0.8), rot=(0, 0, -20), paint=STRAW), k.disc(1.5, (0.3, -0.4, 0.03), paint=STRAW, n=8)),
    barrels=lambda k: (k.barrel(0, 0), k.barrel(1.0, 0.2), k.barrel(0.5, -0.9, side=True, rot=20)), urn=lambda k: (k.urn(0, 0, 1.2, KS), k.candles(0.9, 0.1, 0.9)), bones=lambda k: k.bones(7, 0.9, h=0.35))
@model
def sfk_kennels(k):
    k.dais(9.0, 5.0, 0.2, 0, 1.0, KD, 1)
    for x in (-3, 0, 3): k.cage(x, 1.4, 2.7, 3.0, 2.6, open_=x == 0, z=0.2); k.box((2.2, 2.4, 0.08), (x, 1.4, 0.2), paint=STRAW)
    k.bones(7, 0.9, 0, -2.4, 0.3); k.bone(2, -2, 0.8); k.brazier(-4.8, -1.8); k.brazier(4.8, -1.8); k.chain((-3, 0, 2.6), (-3, -0.6, 0.6))
@model
def sfk_wolf(k):  # the courtyard's fountain, and the wolf over it
    k.fountain(3.6, KS, KD, G('#3a6090', 0.3), 1); k.box((1.8, 2.4, 1.6), (0, 0, 0.3), paint=KD, taper=0.85); W = SILV
    k.tube([(0, 1.0, 2.2), (0, 0.4, 2.9), (0, -0.5, 3.5), (0, -0.9, 4.3)], [0.55, 0.65, 0.6, 0.42], W, n=8); k.ball(0.46, (0, -1.0, 4.7), paint=W, sub=2); k.tube([(0, -1.2, 4.75), (0, -1.6, 5.35)], [0.3, 0.12], W, n=6)
    for s in (-1, 1): k.tube([(s * 0.25, -0.7, 4.9), (s * 0.32, -0.35, 5.4)], [0.16, 0.01], W, n=4); k.tube([(s * 0.35, -0.6, 3.3), (s * 0.4, -0.85, 2.5), (s * 0.4, -0.9, 1.9)], [0.28, 0.18, 0.2], W, n=6); k.ball(0.42, (s * 0.45, 0.8, 2.2), paint=W, sub=2)
    k.tube([(0, 1.3, 2.1), (0.4, 1.6, 2.2), (0.8, 1.5, 2.8)], [0.2, 0.24, 0.02], W, n=6); [k.brazier(math.cos(a) * 4.8, math.sin(a) * 4.8) for a in (0.78, 2.36, 3.92, 5.5)]
@model
def sfk_stables(k):
    k.box((9.4, 0.3, 2.6), (0, 2.8, 0), paint=WOOD_D)
    for x in (-4.6, -1.55, 1.55, 4.6): k.box((0.25, 4.4, 1.4), (x, 0.8, 0), paint=WOOD); k.box((0.35, 0.35, 3.4), (x, -1.3, 0), paint=WOOD_D)
    k.box((9.8, 0.4, 0.4), (0, -1.3, 3.4), paint=WOOD); k.box((10.2, 2.0, 0.18), (0, 1.9, 3.5), rot=(14, 0, 0), paint=THATCHY)
    for x in (-3.1, 0, 3.1): k.box((2.6, 3.4, 0.12), (x, 0.8, 0), paint=STRAW); k.box((1.5, 0.6, 0.6), (x, 2.2, 0), paint=WOOD_L)
    k.box((1.3, 0.9, 0.8), (4.0, -2.6, 0), rot=(0, 0, 20), paint=STRAW); k.barrel(-4.2, -2.4); k.bones(5, 0.7, 0.2, -2.6, 0.25); k.lantern(1.55, -1.6, 2.4)
THATCHY = P('#4a4438', top='#6e6450', blotch=0.4)
@model
def sfk_kitchen(k):
    k.box((4.4, 1.6, 3.2), (0, 2.4, 0), paint=KS); k.box((2.6, 0.5, 1.8), (0, 1.5, 0.2), paint=BLACK); k.flame(0, 1.5, 0.2, 0.55); k.box((1.6, 1.3, 1.6), (0, 2.5, 3.2), paint=KD, taper=0.7); k.cauldron(0, 0.0, 0.9, P('#6a3a20', dark=1), fire=False); k.lamp(0, 1.0, 8)
    k.table(-3.4, 0, 2.2, 1.2, rot=90); k.ball(0.3, (-3.4, 0.4, 1.0), scale=(1.5, 1, 0.8), paint=MEAT); k.box((0.5, 0.1, 0.02), (-3.4, -0.4, 0.87), paint=STEEL); k.barrel(3.4, 1.6); k.barrel(3.6, 0.6); k.crate(3.2, -0.6, rot=12); k.box((0.12, 3.0, 0.12), (-2.6, 1.4, 2.7), paint=WOOD)
    for i in range(3): k.tube([(-2.6, 0.4 + i * 0.8, 2.7), (-2.6, 0.4 + i * 0.8, 2.3), (-2.6, 0.4 + i * 0.8, 1.6)], [0.02, 0.14, 0.2], MEAT, n=6)
@model
def sfk_banquet(k):
    k.dais(9.0, 5.2, 0.4, 0, 0.8, KD, 1); k.table(0, 0.6, 6.6, 1.5, WOOD_D, h=1.0, z=0.4); k.box((6.4, 0.6, 0.03), (0, 0.6, 1.4), paint=RUST)
    for i in range(5): x = -2.6 + i * 1.3; k.chair(x, 1.9, WOOD_D, 0, 1.25) if i != 2 else k.throne(0, 2.2, WOOD_D, SILV, RUST, 0.9, 2.8, z=0.4); k.cyl(0.2, 0.22, 0.05, (x, 0.9, 1.43), n=8, paint=SILV); k.cyl(0.08, 0.12, 0.25, (x + 0.35, 0.9, 1.43), n=6, paint=SILV)
    k.ball(0.45, (0, 0.5, 1.65), scale=(1.5, 1, 0.8), paint=MEAT); k.candles(-1.8, 0.5, 0.2, SILV, z=1.42); k.candles(1.8, 0.5, 0.2, SILV, z=1.42)
    for s in (-1, 1): k.banner(s * 3.6, 3.2, 4.4, 1.5, RUST, mark=SILV); k.brazier(s * 5.0, -1.6)
@model
def sfk_chapel(k):
    k.dais(6.4, 4.4, 0.7, 0, 1.4, KS, 2); k.box((2.4, 1.0, 1.0), (0, 1.6, 0.7), paint=KD); k.box((2.5, 0.6, 0.04), (0, 1.6, 1.7), paint=RUST); k.candles(-0.8, 1.6, 0.2, SILV, z=1.74, lamp=False); k.candles(0.8, 1.6, 0.2, SILV, z=1.74); k.box((3.6, 0.6, 5.0), (0, 3.2, 0), paint=KS); window(k, KD, GLASS, 0, 2.86, 2.0, 1.8, 2.4)
    for s in (-1, 1): k.col(s * 2.8, 2.6, 4.4, 0.4, KS, KD); [k.bench(s * 1.7, -1.8 - i * 1.4, 2.2, WOOD_D) for i in range(2)]; k.tomb(s * 4.4, 0.6, KS, KD, rot=0, s=0.9)
    k.lamp(0, 2, 8, '#88a8ff')
@model
def sfk_den(k):  # Fenrus's
    k.box((3.4, 3.0, 0.12), (0, 0.6, 0), paint=STRAW, jitter=0.12); k.ribs(-2.8, 1.8, 2.4, 1.3, rot=35); k.bones(12, 1.4, 2.6, 1.4, 0.5); k.bones(6, 0.8, -1.4, -2.2, 0.3)
    for i in range(3): m = k.mark(); [k.box((0.08, 0.05, 1.5), (-0.4 + j * 0.27, 0, 0), rot=(0, 14, 0), paint=RED) for j in range(4)]; k.group(m, (-1.2 + i * 1.4, 3.02, 1.0 + (i % 2) * 0.4))
    k.box((7.0, 0.9, 3.0), (0, 3.5, 0), paint=KS, jitter=0.05); k.box((2.4, 0.9, 1.0), (-3.0, 3.5, 3.0), paint=KS, jitter=0.1); k.rubble(8, 3.6, 4.6, KS, (0.3, 0.6)); k.chain((1.6, 3.0, 2.2), (1.4, 1.2, 0.1)); k.lamp(0, 0, 6, '#88a8ff')
@model
def sfk_lab(k):
    k.dais(4.2, 4.2, 0.4, 0, 0, KD, 1, round_=8); k.tube([(math.cos(i / 20 * 6.28) * 1.7, math.sin(i / 20 * 6.28) * 1.7, 0.44) for i in range(21)], 0.07, ARUG, n=3); k.crystal(0, 0, 2.2, 0.4, ARUG, z=1.0)
    for a in range(3): k.tube([(math.cos(a * 2.1) * 1.1, math.sin(a * 2.1) * 1.1, 0.4), (math.cos(a * 2.1) * 0.6, math.sin(a * 2.1) * 0.6, 1.3)], 0.12, IRON, n=5)
    for x, c in ((-3.8, ARUG), (3.8, FEL)): k.tank(x, 1.6, 2.6, 0.8, IRON, c, BRASS)
    k.table(-3.6, -1.6, 2.2, 1.0, WOOD_D, rot=70); k.table(3.6, -1.6, 2.2, 1.0, WOOD_D, rot=-70)
    for s in (-1, 1): [k.cyl(0.13, 0.05, 0.35, (s * 3.6 + k.u(-0.2, 0.2), -1.6 + (i - 1) * 0.55, 0.87), n=7, paint=(ARUG, FEL, G('#40c0ff', 0.5))[i]) for i in range(3)]
    k.shelf(0, 3.0, 3.0, 2.8); k.lamp(0, 0, 9, '#a060ff')
@model
def sfk_arugal(k):  # the tower's top: a floor of rings, and his books round the back of it
    for r, c in ((5.2, '#5a4a3a'), (4.5, '#8a765a'), (3.3, '#6a4a30'), (2.6, '#96805e'), (1.2, '#5a3a24')): k.cyl(r, r, 0.05 + (5.2 - r) * 0.012, n=30, paint=P(c, dark=1, blotch=0.15, refine=False))
    for a in (0.25, 0.85, 1.57, 2.29, 2.89): x, y = math.cos(a) * 5.0, math.sin(a) * 5.0; k.shelf(x, y, 2.5, 3.3, WOOD, rot=math.degrees(a) - 90, rows=5); 
    for s in (-1, 1): k.candles(s * 1.8, 4.2, 1.5); k.candles(s * 4.5, 0.2, 1.5); k.table(s * 3.0, 1.9, 2.0, 1.1, WOOD, rot=-s * 35); k.box((0.7, 0.5, 0.03), (s * 3.0, 1.9, 0.86), rot=(0, 0, -s * 30), paint=PAPER); [k.cyl(0.1, 0.05, 0.3, (s * 3.0 + d, 2.1, 0.86), n=6, paint=(ARUG, FEL)[d > 0]) for d in (-0.4, 0.5)]
    k.lamp(0, 2, 10, '#ffb060')

# ==== Blackfathom Deeps: a drowned elven temple, teal stone, coral, weed and moonwater ====
BS = P('#3c5a5e', top='#6e9490', blotch=0.35, var='#2e5a48', freq=0.8); BD = P('#28423e', top='#46685e', blotch=0.35, var='#2e5a3a'); CORAL = P('#a04a5a', top='#e08888', smooth=True); CORAL2 = P('#a0703a', top='#e0b070', smooth=True); WEED = P('#1e5a3e', top='#3e9468', smooth=True, soft=True); MW = G('#5ac8ff', 0.4); PEARL = P('#a8b8c8', top='#e8f0f8', smooth=True)
def coral(k, x, y, s, p, n=5):
    for i in range(n): a = i / n * 6.28 + k.u(-0.3, 0.3); k.tube([(x, y, 0), (x + math.cos(a) * 0.35 * s, y + math.sin(a) * 0.35 * s, 0.6 * s), (x + math.cos(a) * 0.6 * s, y + math.sin(a) * 0.6 * s, k.u(0.9, 1.5) * s)], [0.16 * s, 0.13 * s, 0.09 * s], p, n=5); k.ball(0.12 * s, (x + math.cos(a) * 0.6 * s, y + math.sin(a) * 0.6 * s, 1.2 * s), paint=p)
def weed(k, x, y, h, n=5): [k.tube([(x + k.u(-0.3, 0.3), y + k.u(-0.3, 0.3), 0), (x + k.u(-0.4, 0.4), y + k.u(-0.4, 0.4), h * 0.5), (x + k.u(-0.6, 0.6), y + k.u(-0.6, 0.6), h)], [0.1, 0.16, 0.01], WEED, n=4, flat=(1, 0.3)) for _ in range(n)]
def crescent(k, x, y, z, s, p, rot=0): k.tube([(x + math.cos(t) * s, y, z + math.sin(t) * s) for t in [0.6 + i * 0.42 for i in range(13)]], [0.02 * s + 0.22 * s * math.sin(i / 12 * 3.14) for i in range(13)], p, n=5)
def bfd_wall_b(k): k.wall(BS, BD, 3.3); buttress(k, BS, BD); k.box((2.0, 0.12, 2.0), (0, -0.4, 0.9), paint=BD); crescent(k, 0, -0.5, 1.9, 0.6, MW); k.lamp(0, -1, 4.5, '#60c8ff')
reg('bfd', floor=lambda k: k.floor('check', F('#4a6a68', 0.15), F('#3e5c5a', 0.15)), floor2=lambda k: k.floor('round', F('#4a6a68', 0.15), F('#6a8c8c')),
    wall_a=lambda k: (k.wall(BS, BD, 3.3), buttress(k, BS, BD), weed(k, 0.7, -0.7, 1.7, 4), coral(k, -0.8, -0.7, 0.7, CORAL)), wall_b=bfd_wall_b, wall_c=lambda k: (k.wall(BS, BD, 2.4, cornice=False), k.box((1.6, 0.7, 0.9), (-1.0, 0, 2.4), paint=BS, jitter=0.1), k.rubble(4, 0.6, 1.2, BS, (0.25, 0.45), 0.6, -0.9)),
    low=lambda k: (k.low(BS, BD, 0.6), weed(k, 1.2, -0.5, 0.9, 3)), col=lambda k: (k.col(0, 0, 4.0, 0.55, BS, BD, n=10), weed(k, 0.7, -0.4, 1.3, 4)), torch=lambda k: (k.cyl(0.12, 0.09, 1.1, n=6, paint=BD), k.cyl(0.16, 0.5, 0.35, (0, 0, 1.1), n=9, paint=PEARL), k.lamp(0, 0, 6, '#70d0ff')),
    coral=lambda k: (coral(k, 0, 0, 1.0, CORAL, 6), coral(k, 0.9, 0.5, 0.6, CORAL2)), weed=lambda k: weed(k, 0, 0, 1.8, 8), clam=lambda k: (k.ball(0.7, (0, 0, 0.1), scale=(1, 0.8, 0.35), paint=PEARL, sub=2), k.ball(0.7, (0, 0.35, 0.55), scale=(1, 0.3, 0.8), paint=CORAL2, sub=2), k.ball(0.18, (0, -0.1, 0.45), paint=PEARL)),
    stump=lambda k: (k.col(0, 0, 1.4, 0.55, BS, BD, broken=True, cap=False), k.fallen(1.6, -0.4, 2.4, 0.5, BS)), pool=lambda k: (k.disc(1.5, (0, 0, 0.05), paint=G('#2a6a80', 0.25), n=11), k.disc(0.9, (0.2, 0.1, 0.07), paint=G('#3a8aa0', 0.25), n=9), weed(k, 1.2, 0.6, 1.0, 3)))
@model
def bfd_stair(k):
    k.stairs(5.4, 9, 0, -2.6, BS, 0.36, 0.55); k.box((6.4, 3.0, 3.24), (0, 3.6, 0), paint=BS)
    for s in (-1, 1): k.box((0.8, 6.8, 1.0), (s * 3.2, 1.0, 0), paint=BD); k.col(s * 2.6, 4.4, 3.6, 0.45, BS, BD, z=3.2, broken=s > 0); coral(k, s * 4.2, -1.4, 1.1, CORAL if s < 0 else CORAL2, 6); weed(k, s * 4.4, 1.6, 2.2, 7); k.brazier(s * 3.2, -2.0, PEARL, 0.4, legs=False, z=1.0, fire=MW, fire2=FROST, colour='#70d0ff')
    k.arch(0, 4.6, 3.2, 3.0, BD, BS, z=3.2)
@model
def bfd_askar(k):
    k.pool(4.6, BS, G('#2a80a0', 0.3), stones=0); [k.box((2.0, 0.9, 0.6), (math.cos(i / 15 * 6.28) * 4.8, math.sin(i / 15 * 6.28) * 4.8, 0), rot=(0, 0, i * 24 + 90), paint=BS if i % 3 else BD) for i in range(15)]
    for i in range(6): a = i / 6 * 6.28 + 0.52; k.col(math.cos(a) * 6.0, math.sin(a) * 6.0, 4.6, 0.45, BS, BD, broken=i in (4, 5))
    k.statue(0, 0.6, 3.6, BS, PEARL, robe=True, weapon=None, plinth=0.6, ears=True); weed(k, -2.4, 1.4, 1.6, 7); weed(k, 2.6, 0.4, 1.4, 6); coral(k, 1.8, 2.4, 0.9, CORAL); k.lamp(0, 0, 10, '#50b8e8')
@model
def bfd_bank(k): k.ball(3.6, (0, 0.6, 0), scale=(1.2, 0.9, 0.22), paint=P('#6a6a50', top='#a09c74', blotch=0.35, soft=True), sub=2); k.eggs(8, 1.2, P('#8aa08a', top='#c8d8c0', smooth=True), 0, 0.6, (0.35, 0.55)); k.ribs(-2.8, 1.6, 2.4, 1.2, rot=30); k.ball(1.0, (2.6, 1.6, 0.3), scale=(1, 1.2, 0.6), paint=BD, sub=2); coral(k, 3.4, -1.2, 1.0, CORAL2); weed(k, -3.4, -1.0, 1.8, 7); k.fallen(0, 3.4, 4.4, 0.55, BS, rot=8)
@model
def bfd_sarevess(k): k.dais(5.0, 4.0, 0.8, 0, 1.0, BS, 2); k.throne(0, 1.4, BS, PEARL, CORAL, 1.2, 2.8, z=0.8); [(coral(k, s * 2.0, 2.0, 1.4, CORAL if s < 0 else CORAL2, 7), k.brazier(s * 2.6, -1.6, PEARL, fire=MW, fire2=FROST, colour='#70d0ff'), k.urn(s * 1.6, 0.0, 0.9, GOLD, z=0.4), k.pike(s * 3.6, 0.4)) for s in (-1, 1)]; k.chest(0, -1.8, open_=True)
@model
def bfd_gelihast(k):  # the murlocs' idol
    MUR = P('#2e6a5a', top='#58a48a', smooth=True); k.rubble(10, 2.2, 2.8, BD, (0.4, 0.7)); k.ball(1.4, (0, 0.4, 1.6), scale=(1, 0.85, 1.25), paint=MUR, sub=2); k.box((1.5, 0.5, 0.5), (0, -0.75, 1.2), paint=BLACK); [k.cyl(0.09, 0.0, 0.4, (-0.55 + i * 0.27, -0.95, 1.25), n=4, paint=BONE) for i in range(5)]
    for s in (-1, 1): k.ball(0.42, (s * 0.85, -0.5, 2.7), paint=PEARL, sub=2); k.ball(0.2, (s * 0.88, -0.85, 2.72), paint=FIRE2); k.tube([(s * 1.0, 0.4, 2.4), (s * 2.0, 0.8, 3.0), (s * 1.1, 0.6, 3.6)], [0.4, 0.3, 0.02], MUR, n=5, flat=(1, 0.3)); k.candles(s * 2.0, -1.8, 0.4); k.pike(s * 3.0, -0.6); k.urn(s * 1.2, -2.0, 0.7, PEARL)
    k.tube([(0, 0.2, 3.2), (0, 0.8, 4.2), (0, 1.3, 3.0)], [0.12, 0.4, 0.05], MUR, n=5, flat=(0.3, 1.2)); k.lamp(0, -1.6, 7, '#ffc870')
@model
def bfd_moonshrine(k):
    k.dais(6.6, 6.6, 0.7, p=BS, n=2, round_=12); k.cyl(1.3, 1.5, 0.9, (0, 0, 0.7), n=12, paint=BD); k.disc(1.2, (0, 0, 1.62), paint=MW, n=12); k.tube([(0, 0, 1.6), (0, 0, 2.8)], 0.12, PEARL, n=6); crescent(k, 0, 0, 3.6, 0.9, MW)
    for i in range(6): a = i / 6 * 6.28 + 0.52; k.col(math.cos(a) * 4.8, math.sin(a) * 4.8, 4.2, 0.42, BS, BD, broken=i in (1, 4)); 
    k.arch(0, 4.4, 4.0, 3.6, BS, BD); weed(k, -3.6, -2.0, 1.4, 6); k.lamp(0, 0, 10, '#70c8ff')
@model
def bfd_sanctum(k):  # Kelris's four fires
    k.dais(8.0, 6.4, 0.8, 0, 0.6, BS, 2); k.statue(0, 2.4, 4.4, BS, PEARL, robe=True, weapon='staff', plinth=0.9, ears=True, z=0.8)
    for x in (-3.0, 3.0):
        for y in (-1.4, 1.8): k.cyl(0.55, 0.45, 1.0, (x, y, 0.4), n=8, paint=BD); k.cyl(0.4, 0.8, 0.4, (x, y, 1.4), n=8, paint=PEARL); k.flame(x, y, 1.7, 0.6, MW, FROST); k.lamp(x, y, 6, '#60c0ff')
    k.box((2.0, 1.0, 0.9), (0, 0, 0.8), paint=BD); k.disc(0.4, (0, 0, 1.75), paint=ARUG)
@model
def bfd_akumai(k):  # what the cult prays to: a hydra carved at the lake's edge
    k.dais(7.0, 4.6, 0.6, 0, 1.6, BD, 1); H = P('#2a4a4a', top='#4e8078', smooth=True)
    k.ball(1.9, (0, 2.0, 1.4), scale=(1.3, 1, 0.9), paint=H, sub=2)
    for x, h, y in ((-2.1, 4.4, -0.2), (0, 5.8, 0.2), (2.1, 4.8, -0.3)): k.tube([(x * 0.4, 1.6, 1.6), (x * 0.95, 1.6, h * 0.6), (x, 0.9, h * 0.95), (x, y, h)], [0.8, 0.55, 0.42, 0.42], H, n=9); k.ball(0.58, (x, y - 0.4, h), scale=(0.85, 1.5, 0.65), paint=H, sub=2); [(k.ball(0.09, (x + q * 0.3, y - 0.7, h + 0.25), paint=FEL), k.tube([(x + q * 0.25, y - 1.0, h - 0.2), (x + q * 0.25, y - 1.05, h - 0.6)], [0.07, 0.01], BONE, n=4)) for q in (-1, 1)]
    k.disc(2.4, (0, -2.0, 0.06), paint=G('#2a80a0', 0.3), n=13); [(k.brazier(s * 3.6, -1.2, PEARL, fire=FEL, fire2=G('#d0ff80', 0.6), colour='#90ff60'), coral(k, s * 4.4, 1.2, 1.2, CORAL)) for s in (-1, 1)]; k.bones(8, 1.0, 2.0, -3.0, 0.35); k.lamp(0, -2, 8, '#60c8b0')

# ==== The Stockade: dank cells under Stormwind: brown brick, bars, chains and straw ====
GS = P('#765e42', top='#a88a62', blotch=0.3, var='#5e5240', freq=0.8); GD = P('#46362a', top='#6c5640', blotch=0.3); SWB = P('#1e3c7a', top='#3460b0', soft=True)
def bars(k, w, h, x=0, y=-0.42, z=0.5): k.box((w + 0.3, 0.14, 0.18), (x, y, z + h), paint=IRON); k.box((w + 0.3, 0.14, 0.12), (x, y, z), paint=IRON); [k.cyl(0.06, 0.06, h, (x - w / 2 + i * w / 6, y, z), n=5, paint=IRON) for i in range(7)]
reg('stk', floor=lambda k: k.floor('flags', F('#6c5a46'), F('#32281e')), floor2=lambda k: (k.floor('flags', F('#6c5a46'), F('#32281e')), k.box((1.3, 1.3, 0.03), paint=IRON), [k.box((0.14, 1.1, 0.035), (-0.45 + i * 0.3, 0, 0.01), paint=BLACK) for i in range(4)]),
    wall_a=lambda k: (k.wall(GS, GD, 3.0), buttress(k, GS, GD, 2.9), k.box((2.4, 0.1, 2.3), (0, -0.34, 0.4), paint=BLACK), bars(k, 2.2, 2.0)), wall_b=lambda k: (k.wall(GS, GD, 3.0), buttress(k, GS, GD, 2.9), k.chain((-0.6, -0.5, 2.3), (-0.6, -0.5, 1.2)), k.chain((0.6, -0.5, 2.3), (0.6, -0.5, 1.2)), [k.tube([(s * 0.6 - 0.12, -0.5, 1.15), (s * 0.6, -0.5, 1.0), (s * 0.6 + 0.12, -0.5, 1.15)], 0.05, STEEL, n=4) for s in (-1, 1)], k.bones(4, 0.5, 0, -1.0, 0.2)),
    wall_c=lambda k: (k.wall(GS, GD, 3.0), buttress(k, GS, GD, 2.9), k.box((1.5, 0.16, 2.3), (0, -0.4, 0.1), paint=WOOD_D), [k.box((1.55, 0.2, 0.16), (0, -0.42, z), paint=IRON) for z in (0.5, 1.8)], bars(k, 0.5, 0.45, 0, -0.5, 1.95 - 0.5)), low=lambda k: k.low(GS, GD, 0.7), col=lambda k: (k.box((1.3, 1.3, 3.8), paint=GS), k.box((1.6, 1.6, 0.5), paint=GD), k.box((1.6, 1.6, 0.4), (0, 0, 3.6), paint=GD)), torch=torch(WOOD_D, IRON),
    bunk=lambda k: (k.bed(0, 0, WOOD, P('#5a5a54', top='#7e7e74', soft=True), two=True), k.cyl(0.25, 0.3, 0.45, (1.0, -0.6, 0), n=8, paint=WOOD_D)), straw=lambda k: (k.box((1.2, 2.0, 0.14), rot=(0, 0, 14), paint=STRAW, jitter=0.1), k.chain((0.9, 0.8, 0.1), (0.2, 0.2, 0.15)), k.ball(0.25, (0.95, 0.85, 0.2), paint=IRON)),
    cage=lambda k: (k.cage(0, 0, 2.2, 2.2, 2.4), k.box((1.8, 1.8, 0.1), paint=STRAW), k.bones(5, 0.5, h=0.25)), barrels=lambda k: (k.barrel(0, 0), k.barrel(0.95, 0.3), k.crate(0.2, 1.0, rot=10)), table=feast(WOOD_D, None, STEEL, 2.6), stocks=lambda k: ([k.box((0.25, 0.25, 1.7), (s * 0.9, 0, 0), paint=WOOD_D) for s in (-1, 1)], k.box((2.0, 0.18, 0.6), (0, 0, 1.0), paint=WOOD), [k.cyl(r, r, 0.22, (x, 0.11, 1.3), rot=(90, 0, 0), n=8, paint=BLACK) for x, r in ((0, 0.16), (-0.5, 0.09), (0.5, 0.09))]))
@model
def stk_guards(k): k.dais(7.4, 4.8, 0.3, 0, 0.6, GD, 1); k.table(0, 0.4, 3.4, 1.5, WOOD, z=0.3); k.box((1.2, 0.8, 0.02), (-0.6, 0.4, 1.17), paint=PAPER); k.candles(0.9, 0.4, 0.15, z=1.16); k.chair(-0.8, 1.6, WOOD, 0, 1.2); k.chair(0.9, 1.6, WOOD, 0, 1.2); k.chair(0, -0.9, WOOD, 180, 1.2); k.rack(-3.0, 2.2, WOOD, STEEL); k.rack(3.0, 2.2, WOOD, STEEL); k.banner(0, 3.0, 4.2, 1.8, SWB, mark=GOLD); k.chest(3.0, -0.6, rot=-20, open_=True); k.barrel(-3.2, -0.6); k.lamp(0, 0, 8)
@model
def stk_cells(k):  # a row of cages, one broken open
    for i, x in enumerate((-3.4, 0, 3.4)): k.cage(x, 1.0, 3.0, 3.2, 2.8, open_=i == 1); k.box((1.1, 2.0, 0.3), (x - 0.7, 1.4, 0), paint=STRAW); k.cyl(0.22, 0.28, 0.4, (x + 0.9, 1.9, 0), n=8, paint=WOOD_D)
    k.bones(6, 0.8, 3.4, 0.4, 0.3); m = k.mark(); k.box((1.4, 0.1, 2.4), paint=IRON); k.group(m, (0.4, -1.6, 0.06), (88, 0, 20)); k.barrel(-1.8, -2.2, side=True, rot=50); k.table(2.6, -2.2, 1.8, 1.0, rot=160); k.rubble(6, 0.8, 1.8, GS, (0.15, 0.35), -0.4, -1.8); k.brazier(-4.6, -1.8)
@model
def stk_warden(k):  # the warden's corner: a desk, his stores, the keys
    k.table(0, 0.8, 2.8, 1.3, WOOD_D); k.chair(0, 2.0, WOOD_D, 0, 1.2); k.box((0.9, 0.6, 0.02), (0.3, 0.8, 0.87), paint=PAPER); k.candles(-0.9, 0.8, 0.15, z=0.86); [k.stack(s * 3.4 - 0.5, 1.6) for s in (-1, 1)]; [k.barrel(s * 3.4 + d, -0.2 + abs(d), WOOD) for s in (-1, 1) for d in (-0.5, 0.45)]; k.rack(-2.0, 3.2, WOOD, STEEL); k.shelf(1.6, 3.2, 2.2, 2.4, WOOD, rows=3, books=False); [k.brazier(s * 2.0, -1.8) for s in (-1, 1)]; [k.tube([(-0.6 + i * 0.25, 0.25, 0.84), (-0.6 + i * 0.25, 0.2, 0.44)], 0.04, STEEL, n=4) for i in range(4)]
@model
def stk_gallows(k):
    for i in range(9): k.box((6.0, 0.5, 0.18), (0, -1.8 + i * 0.52, 1.4), paint=WOOD if i % 2 else WOOD_D)
    for x in (-2.7, 0, 2.7):
        for y in (-1.6, 2.2): k.box((0.28, 0.28, 1.4), (x, y, 0), paint=WOOD_D)
    k.stairs(1.5, 5, 0, -4.0, WOOD, 0.28, 0.42)
    for s in (-1, 1): k.box((0.32, 0.32, 3.6), (s * 2.6, 0.6, 1.5), paint=WOOD_D); k.tube([(s * 2.6, 0.6, 4.2), (s * 1.9, 0.6, 5.0)], 0.12, WOOD, n=4)
    k.box((6.2, 0.36, 0.36), (0, 0.6, 5.0), paint=WOOD_D)
    for x in (-1.2, 1.2): k.tube([(x, 0.6, 5.0), (x, 0.6, 3.9)], 0.05, ROPE, n=4); k.tube([(x + math.cos(t * 1.05) * 0.22, 0.6, 3.65 + math.sin(t * 1.05) * 0.28) for t in range(7)], 0.05, ROPE, n=4)
    k.brazier(-3.8, -2.0); k.brazier(3.8, -2.0); k.crate(3.6, 1.0); k.box((0.9, 0.9, 0.7), (0, 0.6, 1.58), paint=WOOD)
@model
def stk_thredd(k):  # the riot's ring: bunks thrown up for barricades
    k.disc(2.8, (0, 0, 0.04), paint=P('#7a6a48', top='#988658', soft=True), n=14)
    for i in range(8):
        a = i / 8 * 6.28 + 0.2; x, y = math.cos(a) * 4.0, math.sin(a) * 4.0; m = k.mark()
        if i == 5 or i == 6: k.rubble(3, 0.2, 0.6, GS, (0.2, 0.35))
        elif i % 3 == 0: k.table(0, 0, 2.0, 1.1, WOOD); 
        elif i % 3 == 1: k.stack(0, 0)
        else: k.barrel(-0.5, 0); k.barrel(0.5, 0.1); k.box((2.2, 0.2, 0.3), (0, 0, 1.1), rot=(0, 8, 0), paint=WOOD_L)
        k.group(m, (x, y, 0), (58 if i % 3 == 0 else 0, 0, math.degrees(a) + 90))
    k.banner(-2.0, 4.6, 4.0, 1.5, P('#8a1e1a', top='#b8322a', soft=True), mark=BLACK, torn=True); k.banner(2.0, 4.6, 4.0, 1.5, P('#8a1e1a', top='#b8322a', soft=True), mark=BLACK, torn=True); k.brazier(0, 3.0); k.lamp(0, 0, 7)
@model
def stk_deepfury(k):  # the Dark Iron's cell, and the hammer they hung out of his reach
    k.cage(0, 0.8, 5.0, 4.0, 3.4, open_=True); k.box((1.8, 1.2, 0.5), (-1.3, 1.6, 0), paint=GS); k.box((1.7, 1.1, 0.12), (-1.3, 1.6, 0.5), paint=STRAW); k.chain((1.4, 2.4, 2.6), (0.6, 1.0, 0.1)); k.chain((0.2, 2.4, 2.6), (-0.1, 1.2, 0.1)); k.box((1.0, 0.6, 0.35), (1.4, 0.6, 0.6), paint=IRON); k.box((0.4, 0.35, 0.6), (1.4, 0.6, 0), paint=IRON); k.brazier(-3.6, -1.6, colour='#ff7030', fire=LAVA); k.rack(3.8, 0.6, WOOD_D, STEEL, rot=-70); k.crate(-3.8, 1.0); k.barrel(3.6, -1.8); k.bones(5, 0.7, -0.4, -2.4, 0.25)

# ==== Gnomeregan: blue steel and orange bronze, a floor stained brown, dead lamps and green leaking everywhere ====
GP = P('#3c546c', top='#6888a4', blotch=0.25, var='#4e4a42', freq=0.8, up=0.25); GPD = P('#26323e', top='#425464', blotch=0.25); BRZ = P('#8a4a1a', top='#cc7a32', up=0.35, blotch=0.25, var='#6a4a34'); RAD = G('#8aff30', 0.5); TEAL = P('#2a6a6a', top='#4a9a94', blotch=0.25); HAZ = P('#a88a1e', top='#d8b838', dark=0.9)
def rivets(k, y, zs, xs): [k.ball(0.07, (x, y, z), paint=BRZ) for z in zs for x in xs]
def hazard(k, w, x, y, z): [k.box((0.2, 0.06, 0.34), (x - w / 2 + 0.2 + i * 0.4, y, z), rot=(0, 28, 0), paint=HAZ if i % 2 else BLACK) for i in range(int(w / 0.4))]
reg('gno', floor=lambda k: k.floor('plates', F('#64594c'), F('#2a2622')), floor2=lambda k: (k.floor('plates', F('#64594c'), F('#2a2622')), k.box((2.2, 2.2, 0.05), paint=GPD), [k.box((0.16, 2.0, 0.055), (-0.85 + i * 0.34, 0, 0.01), paint=BRZ) for i in range(6)]),
    wall_a=lambda k: (k.wall(GP, GPD, 3.2), [k.box((0.3, 0.2, 2.8), (x, -0.42, 0.4), paint=BRZ) for x in (-1.8, 1.8)], rivets(k, -0.4, (0.8, 2.0, 2.9), (-1.2, -0.4, 0.4, 1.2)), k.pipe([(-2.0, -0.65, 2.5), (2.0, -0.65, 2.5)], 0.16, BRZ, IRON), k.pipe([(-2.0, -0.6, 0.9), (2.0, -0.6, 0.9)], 0.11, TEAL, IRON)),
    wall_b=lambda k: (k.wall(GP, GPD, 3.2), [k.box((0.3, 0.2, 2.8), (x, -0.42, 0.4), paint=BRZ) for x in (-1.8, 1.8)], k.gear(-0.5, -0.6, 1.8, 0.85, 0.2, BRZ, rot=(90, 0, 0), hub=IRON), k.gear(0.8, -0.6, 1.1, 0.5, 0.2, STEEL, rot=(90, 0, 0), teeth=8, hub=BRZ), hazard(k, 3.2, 0, -0.5, 0.55)),
    wall_c=lambda k: (k.wall(GP, GPD, 3.2), [k.box((0.3, 0.2, 2.8), (x, -0.42, 0.4), paint=BRZ) for x in (-1.8, 1.8)], k.box((2.0, 0.4, 1.5), (0, -0.4, 0.9), paint=TEAL), [k.cyl(0.24, 0.24, 0.1, (-0.6 + i * 0.6, -0.6, 1.9), rot=(90, 0, 0), n=10, paint=c) for i, c in enumerate((RAD, LAVA2, G('#60d0ff', 0.4)))], [k.box((0.08, 0.12, 0.4), (-0.6 + i * 0.3, -0.65, 1.1), rot=(20 * (-1) ** i, 0, 0), paint=STEEL) for i in range(5)], k.lamp(0, -1.2, 4, '#a0ff60')),
    low=lambda k: ([k.cyl(0.08, 0.08, 1.0, (x, 0, 0), n=6, paint=BRZ) for x in (-1.9, -0.65, 0.65, 1.9)], k.pipe([(-2, 0, 1.0), (2, 0, 1.0)], 0.09, BRZ), k.pipe([(-2, 0, 0.55), (2, 0, 0.55)], 0.06, STEEL), k.box((4.02, 0.4, 0.2), paint=GPD)),
    col=lambda k: (k.cyl(0.8, 0.8, 0.5, n=10, paint=GPD), k.cyl(0.5, 0.5, 3.4, (0, 0, 0.4), n=10, paint=BRZ), [k.cyl(0.6, 0.6, 0.18, (0, 0, z), n=10, paint=GP) for z in (1.2, 2.6)], k.cyl(0.6, 0.9, 0.5, (0, 0, 3.6), n=10, paint=BRZ), k.pipe([(0.7, 0, 0), (0.7, 0, 3.6)], 0.12, TEAL, BRZ)),
    torch=lambda k: (k.cyl(0.35, 0.3, 0.2, n=8, paint=GPD), k.cyl(0.08, 0.08, 1.2, n=6, paint=BRZ), k.cyl(0.12, 0.34, 0.3, (0, 0, 1.15), n=8, paint=BRZ), k.lamp(0, 0, 6, '#ffe0a0')),
    leak=lambda k: (k.disc(1.4, (0, 0, 0.05), paint=G('#5aa818', 0.35), n=11), k.disc(0.8, (0.3, 0.1, 0.08), paint=RAD, n=9), k.barrel(0.9, 0.7, HAZ, side=True, rot=40, band=BLACK), k.lamp(0, 0, 4.5, '#90ff40')), drums=lambda k: (k.barrel(0, 0, HAZ, band=BLACK), k.barrel(1.0, 0.2, TEAL, band=BRZ), k.barrel(0.5, 0.9, HAZ, band=BLACK)),
    scrap=lambda k: (k.gear(0, 0, 0.1, 0.8, 0.16, BRZ, rot=(8, 5, 0), hub=IRON), k.gear(0.9, 0.5, 0.25, 0.5, 0.14, STEEL, rot=(35, 10, 0), teeth=8), k.box((0.6, 0.5, 0.4), (-0.8, 0.5, 0), rot=(0, 0, 25), paint=GP), k.pipe([(-0.6, -0.7, 0.12), (0.7, -0.9, 0.12)], 0.1, TEAL, BRZ)),
    bench=lambda k: (k.box((2.6, 1.1, 0.12), (0, 0, 0.75), paint=GP), [k.box((0.14, 0.9, 0.75), (x, 0, 0), paint=BRZ) for x in (-1.1, 1.1)], k.gear(-0.7, 0, 0.92, 0.3, 0.1, BRZ), k.box((0.6, 0.5, 0.5), (0.5, 0.1, 0.87), paint=TEAL), k.cyl(0.1, 0.1, 0.4, (0.05, -0.2, 0.87), n=6, paint=RAD), k.cyl(0.3, 0.3, 0.5, (0, -1.0, 0), n=8, paint=BRZ)),
    bunk=lambda k: (k.bed(0, 0, BRZ, TEAL, two=True), k.box((0.6, 0.5, 0.7), (1.0, 0.6, 0), paint=GP)))
@model
def gno_gears(k):  # the Hall of Gears' engine
    k.dais(8.4, 5.0, 0.4, 0, 0.8, GPD, 1); k.box((7.4, 1.0, 5.2), (0, 2.4, 0.4), paint=GP); hazard(k, 7.0, 0, 1.85, 0.6)
    k.gear(-1.6, 1.6, 3.0, 2.0, 0.4, BRZ, rot=(90, 0, 0), teeth=16, hub=IRON); k.gear(1.5, 1.6, 4.0, 1.25, 0.4, STEEL, rot=(90, 0, 0), teeth=12, hub=BRZ); k.gear(2.4, 1.6, 1.9, 1.0, 0.4, BRZ, rot=(90, 0, 0), teeth=10, hub=IRON); k.pipe([(-3.4, 2.4, 5.4), (-3.4, 2.4, 6.8), (0, 2.4, 6.8), (0, 2.4, 5.6)], 0.32, TEAL, BRZ)
    for s in (-1, 1): k.tank(s * 4.6, 0.4, 2.8, 0.8, BRZ, RAD, IRON)
    k.box((1.6, 0.8, 1.0), (0, -0.8, 0.4), paint=TEAL); [k.box((0.08, 0.08, 0.6), (-0.5 + i * 0.33, -0.8, 1.35), rot=(15 * (-1) ** i, 0, 0), paint=STEEL) for i in range(4)]; k.lamp(0, 0, 10, '#c0ff80')
@model
def gno_clean(k): 
    for x in (-2.6, 0, 2.6): k.cyl(1.0, 1.0, 0.3, (x, 0.6, 0), n=12, paint=GPD); k.cyl(0.9, 0.9, 2.4, (x, 0.6, 0.3), n=12, paint=G('#4ab0c8', 0.22)); k.cyl(1.05, 0.7, 0.5, (x, 0.6, 2.7), n=12, paint=BRZ); k.pipe([(x, 0.6, 3.2), (x, 1.8, 3.6)], 0.14, TEAL)
    k.pipe([(-3.8, 1.8, 3.6), (3.8, 1.8, 3.6)], 0.24, BRZ, IRON); k.box((8.0, 0.5, 3.4), (0, 2.2, 0), paint=GP); hazard(k, 7.4, 0, 1.9, 0.2); k.box((1.4, 0.8, 1.1), (-2.8, -1.8, 0), paint=TEAL); k.disc(0.2, (-2.8, -1.8, 1.12), paint=RAD); k.box((2.6, 0.06, 0.8), (0, 1.9, 2.2), paint=HAZ); k.lamp(0, 0, 8, '#80e0ff')
@model
def gno_dorm(k): [(k.bed(x, 1.6, BRZ, TEAL if i % 2 else P('#7a3a6a', top='#a85a94', soft=True), two=True), k.box((0.7, 0.6, 0.8), (x + 1.1, 2.0, 0), paint=GP)) for i, x in enumerate((-3.6, -1.2, 1.2, 3.4))]; k.table(0, -1.6, 2.4, 1.2, BRZ); k.gear(0.4, -1.6, 0.92, 0.3, 0.1, BRZ); k.cyl(0.1, 0.1, 0.35, (-0.5, -1.6, 0.86), n=6, paint=RAD); k.cyl(0.3, 0.3, 0.5, (-1.0, -2.8, 0), n=8, paint=BRZ); k.cyl(0.3, 0.3, 0.5, (0.9, -0.4, 0), n=8, paint=BRZ); m = k.mark(); k.tank(0, 0, 2.0, 0.6, BRZ, RAD, IRON); k.group(m, (4.2, -1.6, 0)); k.disc(1.4, (3.4, -2.4, 0.06), paint=G('#5aa818', 0.35), n=10); k.lamp(3.6, -2, 6, '#90ff40')
@model
def gno_tunnel(k): k.rock(3.0, (0, 2.6, 0), paint=P('#4e3c2c', top='#7a6044', blotch=0.4), scale=(1.5, 0.8, 1.1), sub=2); k.cyl(1.7, 1.7, 1.8, (0, 1.3, 1.6), rot=(90, 0, 0), n=14, paint=BRZ); k.cyl(1.45, 1.45, 1.86, (0, 1.3, 1.6), rot=(90, 0, 0), n=14, paint=BLACK); k.rubble(9, 1.6, 3.4, P('#4e3c2c', top='#7a6044'), (0.25, 0.6), 0, -0.6); k.bones(7, 1.0, -2.6, -1.4, 0.35); k.barrel(2.4, -1.4, P('#6a2a1c', top='#8e3c28')); k.barrel(3.2, -0.8, P('#6a2a1c', top='#8e3c28')); k.box((1.9, 0.9, 0.7), (2.2, 0.6, 0), rot=(12, 8, 24), paint=GP); k.lamp(0, -1, 6, '#ffb060'); k.lantern(-1.8, 0.4, 2.0)
@model
def gno_ooze(k):  # the vat that went over
    k.disc(4.4, (0, -0.2, 0.05), paint=G('#4a9018', 0.3), n=16); k.disc(2.8, (0.4, -0.6, 0.08), paint=RAD, n=13); m = k.mark(); k.tank(0, 0, 4.2, 1.7, BRZ, RAD, IRON); k.group(m, (-1.6, 2.8, 1.4), (0, 72, -20)); k.tank(3.0, 3.0, 4.0, 1.2, BRZ, RAD, IRON); k.pipe([(3.0, 3.0, 4.2), (3.0, 3.0, 5.2), (-1.0, 3.8, 5.2), (-1.0, 3.8, 3.0)], 0.3, TEAL, BRZ)
    [k.ball(k.u(0.15, 0.4), (k.u(-2.6, 2.8), k.u(-2.8, 0.8), 0.15), paint=RAD) for _ in range(9)]; k.barrel(3.6, -1.6, HAZ, side=True, rot=60, band=BLACK); k.barrel(-3.4, -1.4, HAZ, band=BLACK); k.lamp(0, -0.6, 12, '#90ff40')
@model
def gno_labs(k): 
    k.dais(5.0, 5.0, 0.4, p=GPD, n=1, round_=12); k.cyl(1.2, 0.8, 1.0, (0, 0, 0.4), n=10, paint=BRZ); [k.tube([(math.cos(t * 0.5) * 0.9, math.sin(t * 0.5) * 0.9, 1.5 + z) for t in range(14)], 0.1, STEEL, n=4) for z in (0, 0.6, 1.2)]; k.cyl(0.4, 0.4, 2.6, (0, 0, 1.2), n=8, paint=GPD); k.ball(0.8, (0, 0, 4.3), paint=G('#60d0ff', 0.45), sub=2)
    for i in range(4): a = i * 1.57 + 0.78; x, y = math.cos(a) * 4.0, math.sin(a) * 4.0; k.cyl(0.3, 0.2, 2.6, (x, y, 0), n=8, paint=BRZ); k.ball(0.35, (x, y, 2.8), paint=STEEL); k.tube([(x, y, 2.9), (x * 0.7 + 0.2, y * 0.7, 3.6), (x * 0.45, y * 0.45 + 0.2, 3.5), (0, 0, 4.2)], 0.05, G('#a0e8ff', 0.6), n=3)
    k.lamp(0, 0, 11, '#80d8ff')
@model
def gno_rocket(k):  # the Launch Bay
    k.dais(6.0, 6.0, 0.4, p=GPD, n=1, round_=12); hazard(k, 4.0, 0, -2.9, 0.05); RK = P('#a83a24', top='#d8603c'); k.cyl(1.2, 1.2, 3.6, (0, 0, 1.7), n=12, paint=GP); k.cyl(1.24, 1.24, 0.5, (0, 0, 2.2), n=12, paint=RK); k.cyl(1.2, 0.1, 2.0, (0, 0, 5.3), n=12, paint=RK); k.cyl(0.6, 1.0, 0.7, (0, 0, 1.0), n=10, paint=BRZ); k.cyl(0.45, 0.45, 0.2, (0, -1.1, 4.3), rot=(90, 0, 0), n=10, paint=G('#80e0ff', 0.4))
    for i in range(4): a = i * 1.57 + 0.78; m = k.mark(); k.box((1.4, 0.16, 1.9), (1.5, 0, 0.6), rot=(0, -16, 0), paint=RK, taper=0.6); k.group(m, (0, 0, 0), (0, 0, math.degrees(a)))
    for s in (-1, 1): k.box((0.3, 0.3, 5.0), (3.0, 1.0 + s * 0.6, 0), paint=IRON)
    [k.tube([(3.0, 0.4, z), (3.0, 1.6, z + 0.9)], 0.07, IRON, n=4) for z in range(0, 5)]; k.box((1.7, 1.0, 0.16), (2.1, 1.0, 4.4), paint=BRZ); k.box((1.4, 0.8, 1.1), (-3.6, -1.6, 0), rot=(0, 0, 30), paint=TEAL); k.disc(0.2, (-3.6, -1.6, 1.12), paint=LAVA2); k.barrel(-3.8, 1.2, HAZ, band=BLACK); k.lamp(0, -2, 9, '#ffb060')
@model
def gno_pummeller(k):  # the crowd's machine, for parts
    k.gear(0, 0.6, 0.06, 3.0, 0.14, GPD, teeth=20); BOT = P('#7a6a3a', top='#a8944e', up=0.3); k.box((2.2, 1.6, 2.0), (0, 1.0, 1.4), rot=(-12, 0, 0), paint=BOT, taper=1.15); k.box((1.0, 0.9, 0.8), (0, 0.8, 3.4), rot=(14, 0, 8), paint=GP); k.cyl(0.3, 0.3, 0.15, (0, 0.3, 3.7), rot=(90, 0, 0), n=10, paint=BLACK)
    for s in (-1, 1): k.box((0.7, 0.8, 1.6), (s * 0.7, 1.2, 0), paint=GPD); k.cyl(0.45, 0.45, 0.6, (s * 1.7 - 0.3, 1.0, 3.0), rot=(0, 90, 0), n=10, paint=BRZ); k.pipe([(s * 1.7, 0.9, 2.9), (s * 2.1, -0.2, 1.7)], 0.22, STEEL); k.box((1.0, 1.0, 1.0), (s * 2.2, -0.8, 0.8), rot=(20, 0, 0), paint=BOT)
    k.stack(-4.0, 1.6); k.gear(3.8, 1.4, 0.4, 0.9, 0.2, BRZ, rot=(60, 0, 20), hub=IRON); k.pipe([(-3.4, -1.6, 0.2), (-1.4, -2.4, 0.2)], 0.18, TEAL, BRZ); k.lamp(0, -1, 7, '#ffb060')
@model
def gno_thermaplugg(k):  # his bomb room: a core with six chutes round it
    k.dais(8.6, 8.6, 0.8, p=GPD, n=2, round_=16); k.cyl(1.7, 1.4, 1.0, (0, 0, 0.8), n=12, paint=BRZ); k.cyl(1.1, 1.1, 3.4, (0, 0, 1.8), n=12, paint=RAD); [k.box((0.2, 0.2, 3.5), (math.cos(i * 1.05) * 1.2, math.sin(i * 1.05) * 1.2, 1.8), paint=IRON) for i in range(6)]; k.cyl(1.4, 1.7, 0.7, (0, 0, 5.2), n=12, paint=BRZ); k.gear(0, 0, 6.0, 1.7, 0.3, STEEL, teeth=16, hub=BRZ)
    for i in range(6):
        a = i / 6 * 6.28 + 0.52; m = k.mark(); k.box((1.5, 1.2, 2.6), (0, 0, 0), paint=GP); k.cyl(0.45, 0.45, 0.3, (0, -0.5, 1.8), rot=(90, 0, 0), n=10, paint=BLACK); hazard(k, 1.2, 0, -0.64, 0.3); k.cyl(0.12, 0.12, 0.12, (0, -0.6, 2.35), rot=(90, 0, 0), n=8, paint=LAVA2 if i % 2 else RAD); k.pipe([(0, 0.2, 2.6), (0, 0.2, 3.2)], 0.2, TEAL); k.group(m, (math.cos(a) * 4.4, math.sin(a) * 4.4, 0.4), (0, 0, math.degrees(a) - 90 + 180 + 180))
    BOMB = P('#2a2a30', top='#4a4a54'); [(k.ball(0.35, (x, y, 1.15), paint=BOMB, sub=2), k.tube([(x, y, 1.45), (x + 0.1, y, 1.7)], 0.04, FIRE2, n=4)) for x, y in ((-2.4, -1.4), (2.5, -0.8), (1.2, 2.4))]; k.lamp(0, 0, 13, '#a0ff50')

# ==== The Scarlet Abbey: tan stone and flags, crimson cloth, gold trim; each wing with its own use of them ====
AW = P('#8a7456', top='#bea37a', blotch=0.22, var='#7a644e', freq=0.6); AD = P('#5a4632', top='#866a4c', blotch=0.25); CR = P('#8a1420', top='#c02a34', soft=True); DOVE = P('#d8d4cc', top='#f4f2ec', dark=0.85); STG = G('#e06a50', 0.35); STB = G('#5a80e0', 0.35)
def crusade(k, x, y, h=4.2, w=1.5, rot=0): k.banner(x, y, h, w, CR, GOLD, mark=DOVE, rot=rot)
def sm_low(k): k.low(AW, AD, 0.7)
def sm_col(k): k.col(0, 0, 4.2, 0.55, AW, AD, n=10, band=GOLD)
def wall_sm(k, h=3.5): k.wall(AW, AD, h); buttress(k, AW, AD, h - 0.1)
sm_torch = torch(GOLD, IRON)
TILE = P('#8a3c14', top='#c4662a', blotch=0.4, freq=2); LAWN = P('#3a5a2a', dark=1, blotch=0.3, refine=False)
def yard(k): k.floor('flags', F('#6c6072'), F('#383040'))  # (the cloisters' walks, under the sky)
def garden(k):  # (lawn, with stones let into it)
    k.plane((4, 4), (0, 0, -0.005), paint=LAWN, sub=2); [k.plane((k.u(0.8, 1.3), k.u(0.7, 1.1)), (x + k.u(-0.2, 0.2), y + k.u(-0.2, 0.2), 0.008), (0, 0, k.u(-12, 12)), paint=shade(F('#6c6072'), k.u(0.85, 1.15)), sub=0) for x, y in ((-1.1, -0.9),)]
def arcade(k):
    """A cloister's side: arches on a low wall under a pent roof of orange tiles."""
    k.box((4.04, 0.9, 0.7), (0, 0, 0), paint=AD); k.box((4.02, 0.3, 3.0), (0, 0.45, 0), paint=AW); k.box((4.02, 0.34, 1.9), (0, 0.42, 0.75), paint=BLACK)
    for x in (-1, 1): k.arch(x, -0.1, 1.7, 2.2, AW, AD, t=0.24, z=0.7, n=6)
    k.box((4.04, 0.6, 0.45), (0, -0.05, 2.85), paint=AW); k.box((4.08, 1.7, 0.16), (0, 0.15, 3.35), rot=(24, 0, 0), paint=TILE); [k.box((0.16, 1.72, 0.1), (x, 0.13, 3.47), rot=(24, 0, 0), paint=TILE) for x in (-1.5, -0.5, 0.5, 1.5)]
reg('sml', floor=lambda k: k.floor('flags', F('#96805f'), F('#463828')), floor2=lambda k: k.floor('slabs', F('#8a7454'), F('#463828')), floor_yard=yard, wall_d=arcade, low=sm_low, col=sm_col, torch=sm_torch,
    wall_a=lambda k: (wall_sm(k), k.shelf(0, -0.75, 2.8, 2.9, WOOD)), wall_b=lambda k: (wall_sm(k), window(k, AD, STG)), wall_c=lambda k: (wall_sm(k), crusade(k, 0, -0.6, 3.3, 1.3)),
    shelf=lambda k: (k.shelf(0, -0.3, 3.0, 2.8, WOOD), k.shelf(0, 0.3, 3.0, 2.8, WOOD, rot=180)), desk=lambda k: (k.table(0, 0, 2.2, 1.1, WOOD), k.box((0.7, 0.5, 0.02), (-0.2, 0, 0.87), rot=(0, 0, 10), paint=PAPER), k.box((0.4, 0.3, 0.18), (0.6, 0.1, 0.86), paint=RED), k.candles(0.8, -0.3, 0.12, GOLD, z=0.86, n=1), k.chair(0, -1.0, WOOD, 180)),
    books=lambda k: [k.box((0.5, 0.36, 0.12), (k.u(-0.4, 0.4) if i > 4 else 0, 0.6 if i > 4 else 0, (i % 5) * 0.12), rot=(0, 0, k.u(-30, 30)), paint=P(BOOKS[i % len(BOOKS)], refine=False)) for i in range(9)], cage=lambda k: (k.cage(0, 0, 2.0, 2.0, 1.8), k.box((1.7, 1.7, 0.1), paint=STRAW)), hay=lambda k: (k.box((1.3, 0.9, 0.8), paint=STRAW, rot=(0, 0, 8)), k.bone(1.1, 0.2, 0.7)), candle=lambda k: k.candles(0, 0, 1.6, GOLD), case=lambda k: (k.box((1.3, 1.0, 0.9), paint=WOOD), k.box((1.4, 1.1, 0.1), (0, 0, 0.9), paint=GOLD), k.urn(-0.25, 0, 0.7, GOLD, z=1.0), k.crystal(0.35, 0, 0.6, 0.14, STB, z=1.0)))
@model
def sml_kennel(k): 
    for x in (-3.2, 0, 3.2): k.cage(x, 1.8, 2.8, 2.8, 2.2, open_=x > 0); k.box((2.4, 2.4, 0.1), (x, 1.8, 0), paint=STRAW)
    k.box((10.0, 0.5, 3.2), (0, 3.6, 0), paint=AW); crusade(k, -1.6, 3.2, 4.0, 1.2); crusade(k, 1.6, 3.2, 4.0, 1.2); k.tube([(-1.4, -1.4, 0.35), (1.4, -1.4, 0.35)], 0.35, WOOD_D, n=7, flat=(1, 0.8)); k.ball(0.4, (0.4, -1.4, 0.6), scale=(1.5, 1, 0.7), paint=MEAT); k.bones(6, 0.8, -3.4, -1.6, 0.25); k.barrel(4.0, -1.2); k.brazier(-4.8, -0.4)
@model
def sml_hound(k):  # Houndmaster Loksey's
    k.statue(0, 1.6, 3.4, AW, GOLD, plinth=1.0, weapon='spear'); [(k.ball(0.5, (s * 1.5, 0.8, 1.2), scale=(0.7, 1.2, 0.8), paint=AW, sub=2), k.ball(0.32, (s * 1.5, 0.2, 1.8), scale=(0.8, 1.3, 0.9), paint=AW), k.box((0.9, 1.3, 0.8), (s * 1.5, 0.8, 0), paint=AD), k.tube([(s * 1.5, 0.35, 1.4), (s * 1.5, 0.3, 0.8)], 0.13, AW, n=5)) for s in (-1, 1)]; k.bed(-3.4, 1.4, WOOD, CR); k.table(3.2, 1.0, 1.8, 1.0, rot=80); k.chest(-3.4, -0.8); k.rug(3.0, 2.4, CR, GOLD, 0, -1.6); k.box((1.6, 1.2, 0.14), (2.8, -1.4, 0), rot=(0, 0, 15), paint=STRAW); k.candles(3.2, 0.6, 0.15, GOLD, z=0.86)
@model
def sml_gallery(k):
    k.rug(8.0, 2.0, CR, GOLD, 0, 0)
    for i, x in enumerate((-3.6, 0, 3.6)): k.box((1.5, 1.2, 1.0), (x, 1.9, 0), paint=WOOD); k.box((1.6, 1.3, 0.12), (x, 1.9, 1.0), paint=GOLD); (k.urn(x, 1.9, 1.1, GOLD, z=1.1) if i == 0 else k.crystal(x, 1.9, 1.1, 0.28, STB, z=1.1) if i == 1 else k.skull(x, 1.9, 1.1, 1.0, p=GOLD))
    for s in (-1, 1): k.statue(s * 1.8, 2.6, 3.0, AW, GOLD, plinth=0.8, robe=s > 0, weapon='sword' if s < 0 else 'staff'); k.chest(s * 2.4, -1.8, WOOD, GOLD, rot=180 + s * 12, open_=s < 0); k.candles(s * 5.0, 1.9, 1.7, GOLD)
    k.lamp(0, 1.9, 8, '#ffd080')
@model
def sml_athenaeum(k):  # a rotunda of books round a globe
    for i in range(7): a = -0.25 + i * 0.606; k.shelf(math.cos(a) * 4.6, 0.4 + math.sin(a) * 4.0, 2.4, 3.4, WOOD, rot=math.degrees(a) - 90, rows=5)
    k.rug(4.4, 3.6, CR, GOLD, 0, 0.2); k.cyl(0.7, 0.4, 0.9, (0, 0.4, 0), n=8, paint=WOOD); k.ball(0.85, (0, 0.4, 1.85), paint=P('#2e5a8a', top='#4e8ac0', blotch=0.7, var='#5a8a4a', freq=1.3, smooth=True), sub=3); k.tube([(math.cos(t * 0.52) * 1.02, 0.4, 1.85 + math.sin(t * 0.52) * 1.02) for t in range(13)], 0.06, GOLD, n=4)
    for s in (-1, 1): k.table(s * 2.4, -1.8, 1.8, 1.0, WOOD, rot=s * 20); k.box((0.6, 0.4, 0.02), (s * 2.4, -1.8, 0.87), paint=PAPER); k.candles(s * 2.9, -1.5, 0.12, GOLD, z=0.86)
@model
def sml_doan(k):
    k.dais(6.2, 4.8, 0.5, 0, 1.0, AW, 1); k.rug(3.6, 3.0, CR, GOLD, 0, 0.6, 0.53); k.table(0, 1.4, 3.0, 1.3, WOOD_D, z=0.5); k.throne(0, 2.9, WOOD_D, GOLD, CR, 0.8, 2.4, z=0.5); k.ball(0.3, (0.8, 1.4, 1.75), paint=STB, sub=2); k.box((0.9, 0.6, 0.05), (-0.4, 1.4, 1.37), paint=PAPER); k.shelf(-3.0, 3.2, 2.4, 3.2, WOOD); k.shelf(3.0, 3.2, 2.4, 3.2, WOOD); k.chest(2.4, 0.2, WOOD, GOLD, rot=-20); m = k.mark(); [k.box((0.5, 0.36, 0.12), (0, 0, i * 0.12), rot=(0, 0, k.u(-30, 30)), paint=P(BOOKS[i % len(BOOKS)], refine=False)) for i in range(6)]; k.group(m, (-2.2, 0.0, 0.5)); k.tube([(math.cos(i / 20 * 6.28) * 1.4, -2.2 + math.sin(i / 20 * 6.28) * 1.4, 0.04) for i in range(21)], 0.06, STB, n=3); k.candles(-1.0, 1.7, 0.14, GOLD, z=1.36); [k.brazier(s * 3.6, -1.6, GOLD, fire=STB, fire2=FROST, colour='#80b0ff') for s in (-1, 1)]
def cloister(k):
    k.fountain(1.6, AW, AD, G('#4a90b8', 0.3), 1); L = P('#3a5a2a', top='#5a8a3e', soft=True)
    for i in range(4): a = i * 1.57 + 0.78; x, y = math.cos(a) * 3.8, math.sin(a) * 3.8; k.box((2.2, 0.6, 0.7), (x, y, 0), rot=(0, 0, math.degrees(a) + 90), paint=L, jitter=0.06); k.col(math.cos(a) * 5.2, math.sin(a) * 5.2, 3.6, 0.36, AW, AD, band=GOLD)
@model
def sml_cloister(k): cloister(k); [k.bench(s * 3.4, 0, 1.6, AD, rot=90) for s in (-1, 1)]
def dummy(k, x=0, y=0): k.box((0.2, 0.2, 1.9), (x, y, 0), paint=WOOD_D); k.box((1.5, 0.18, 0.18), (x, y, 1.35), paint=WOOD_D); k.cyl(0.34, 0.3, 0.95, (x, y, 0.75), n=8, paint=STRAW); k.ball(0.26, (x, y, 1.98), paint=STRAW); k.box((0.5, 0.04, 0.5), (x, y - 0.33, 1.0), paint=CR); k.box((1.0, 1.0, 0.12), (x, y, 0), paint=WOOD)
reg('sma', floor=lambda k: k.floor('flags', F('#8c785a'), F('#403424')), floor2=lambda k: k.floor('slabs', F('#806c4e'), F('#403424')), low=sm_low, col=lambda k: (k.box((1.3, 1.3, 3.9), paint=AW), k.box((1.6, 1.6, 0.5), paint=AD), k.box((1.6, 1.6, 0.4), (0, 0, 3.8), paint=AD), k.box((0.8, 0.08, 1.1), (0, -0.7, 1.8), paint=CR), k.dia(0.4, 0, -0.74, 2.35, DOVE, 0.1)), torch=torch(IRON, IRON),
    wall_a=lambda k: (wall_sm(k, 3.3), k.rack(0, -0.8, WOOD, STEEL, w=2.2)), wall_b=lambda k: (wall_sm(k, 3.3), crusade(k, 0, -0.6, 3.2, 1.6)), wall_c=lambda k: (wall_sm(k, 3.3), [(k.cyl(0.55, 0.55, 0.14, (x, -0.4, 1.9), rot=(90, 0, 0), n=12, paint=CR), k.cyl(0.18, 0.12, 0.2, (x, -0.5, 1.9), rot=(90, 0, 0), n=8, paint=GOLD)) for x in (-0.8, 0.8)], [k.tube([(-0.8 + d, -0.55, 0.9), (0.8 + d, -0.55, 2.9)], 0.04, STEEL, n=4) for d in (0,)]),
    dummy=lambda k: dummy(k), rack=lambda k: k.rack(0, 0, WOOD, STEEL), bunk=lambda k: (k.bed(0, 0, WOOD, CR, two=True), k.chest(0, -1.5, WOOD, IRON)), table=feast(WOOD, CR, STEEL), target=lambda k: ([k.tube([(s * 0.6, 0.4, 0), (0, 0, 1.9)], 0.07, WOOD, n=4) for s in (-1, 1)], [k.cyl(r, r, 0.16 + i * 0.03, (0, -0.05, 1.2), rot=(90, 0, 0), n=16, paint=c) for i, (r, c) in enumerate(((0.75, STRAW), (0.52, DOVE), (0.28, CR)))]), crates=lambda k: k.stack(-0.5, 0))
@model
def sma_training(k):
    k.disc(3.6, (0, 0, 0.04), paint=P('#8a744e', top='#a89064', soft=True), n=18)
    for i in range(14): a = i / 14 * 6.28; x, y = math.cos(a) * 4.0, math.sin(a) * 4.0; (k.box((0.2, 0.2, 1.1), (x, y, 0), paint=WOOD_D), k.box((1.75, 0.12, 0.14), (math.cos(a + 0.224) * 3.95, math.sin(a + 0.224) * 3.95, 0.8), rot=(0, 0, math.degrees(a + 0.224) + 90), paint=WOOD)) if i not in (10, 11) else None
    dummy(k, -1.4, 1.2); dummy(k, 1.4, 1.2); k.rack(-5.0, 0.6, WOOD, STEEL, rot=75); k.rack(5.0, 0.6, WOOD, STEEL, rot=-75); crusade(k, -2.6, 4.6); crusade(k, 2.6, 4.6)
@model
def sma_footmen(k): k.rug(3.0, 6.0, CR, GOLD, 0, 0); [(k.statue(s * 3.0, y, 3.0, AW, GOLD, rot=-s * 90, plinth=0.8), k.brazier(s * 3.0, 0, GOLD)) for s in (-1, 1) for y in (-2.2, 2.2)]; k.box((3.0, 0.5, 4.4), (0, 3.6, 0), paint=AW); k.box((2.2, 0.1, 3.0), (0, 3.3, 0.9), paint=CR); k.dia(0.9, 0, 3.26, 2.7, DOVE, 0.14); k.box((0.2, 0.16, 1.6), (0, 3.24, 1.2), paint=DOVE)
@model
def sma_barracks(k): [k.bed(x, 1.8, WOOD, CR, two=True) for x in (-3.6, -1.2, 1.2, 3.6)]; [k.chest(x, 0.1, WOOD, IRON) for x in (-3.6, -1.2, 1.2, 3.6)]; k.table(0, -2.2, 3.0, 1.2, WOOD); k.bench(0, -3.3, 2.4); k.candles(0.6, -2.2, 0.15, z=0.86); k.cyl(0.1, 0.13, 0.25, (-0.6, -2.2, 0.86), n=6, paint=STEEL); k.rack(-4.6, -1.6, WOOD, STEEL, rot=80); crusade(k, 0, 3.2)
@model
def sma_champions(k):
    k.disc(3.7, (0, 0, 0.03), paint=GOLD, n=28); k.disc(3.35, (0, 0, 0.045), paint=P('#7a9484', top='#a4baa6', blotch=0.12, soft=True), n=28); k.disc(1.3, (0, 0, 0.06), paint=GOLD, n=20); k.disc(1.1, (0, 0, 0.07), paint=P('#6a8474', top='#92aa96', soft=True), n=20)
    k.dais(3.6, 3.6, 0.8, p=AW, n=2, round_=8); k.statue(0, 0, 4.6, AW, GOLD, plinth=0.8, z=0.8, wide=1.15)
    for i in range(4): a = i * 1.57 + 0.78; x, y = math.cos(a) * 4.4, math.sin(a) * 4.4; k.box((1.1, 1.1, 1.0), (x, y, 0), paint=AD); k.cyl(0.42, 0.34, 1.0, (x, y, 1.0), n=8, paint=STEEL); k.ball(0.28, (x, y, 2.25), paint=STEEL); k.box((0.7, 0.08, 0.6), (x, y - 0.36, 1.3), paint=CR); [k.ball(0.22, (x + s * 0.48, y, 1.85), paint=GOLD) for s in (-1, 1)]
    k.lamp(0, -2, 7)
@model
def sma_herod(k):  # Herod's ring
    k.dais(9.0, 9.0, 0.5, p=AW, n=1, round_=16); k.disc(3.6, (0, 0, 0.55), paint=CR, n=20); k.disc(3.2, (0, 0, 0.58), paint=P('#7a6e60', dark=1), n=20); m = k.mark(); k.box((0.5, 0.08, 4.4), (0, 0, 0), paint=CR); k.box((2.6, 0.08, 0.5), (0, 0, 2.8), paint=CR); k.group(m, (0, -2.2, 0.62), (-90, 0, 0))
    for i in range(6): a = i / 6 * 6.28; x, y = math.cos(a) * 4.8, math.sin(a) * 4.8; k.col(x, y, 3.0, 0.4, AW, AD, band=GOLD, cap=True); k.brazier(x, y, GOLD, 0.2, 0.45, legs=False, z=3.4, reach=0) if i % 2 else k.rack(x * 0.86, y * 0.86, WOOD, STEEL, rot=math.degrees(a) - 90, w=1.6)
    crusade(k, -1.8, 5.2, 5.0, 1.8); crusade(k, 1.8, 5.2, 5.0, 1.8); k.lamp(0, 0, 11)
LV = P('#2e4a22', top='#4e7a34', soft=True)
def sm_pew(k): [k.bench(0, y, 3.0, WOOD) for y in (-0.8, 0.8)]; [k.box((3.0, 0.1, 0.55), (0, y - 0.24, 0.45), rot=(12, 0, 0), paint=WOOD) for y in (-0.8, 0.8)]
reg('smc', floor=lambda k: k.floor('flags', F('#a08a68'), F('#4a3c2a')), floor2=lambda k: k.floor('slabs', F('#947e5c'), F('#4a3c2a')), floor_yard=garden, wall_d=arcade, low=sm_low, col=lambda k: (k.col(0, 0, 4.6, 0.6, AW, AD, n=12, band=GOLD), k.banner(0, -0.75, 3.4, 0.8, CR, GOLD, mark=GOLD)), torch=lambda k: (k.candles(0, 0, 1.3, GOLD, n=5, lamp=False), k.lamp(0, 0, 6)),
    wall_a=lambda k: (wall_sm(k, 3.9), window(k, GOLD, STG, 0, -0.4, 1.0, 1.3, 2.3), k.lamp(0, -1.2, 5, '#ff9070')), wall_b=lambda k: (wall_sm(k, 3.9), window(k, GOLD, STB, 0, -0.4, 1.0, 1.3, 2.3), k.lamp(0, -1.2, 5, '#90b0ff')), wall_c=lambda k: (wall_sm(k, 3.9), k.statue(0, -0.75, 2.6, AW, GOLD, robe=True, weapon=None, plinth=0.6)),
    pew=sm_pew, hedge=lambda k: (k.box((3.0, 0.8, 0.9), paint=LV, jitter=0.08), [k.ball(0.12, (k.u(-1.4, 1.4), k.u(-0.4, 0.4), 0.92), paint=CR) for _ in range(5)]), candle=lambda k: k.candles(0, 0, 1.8, GOLD, n=5), bunk=lambda k: (k.bed(0, 0, WOOD, CR, two=True), k.chest(0, -1.5, WOOD, GOLD)), urn=lambda k: (k.urn(0, 0, 1.3, AW), k.fern(0, 0, 0.7, LV)), lectern=lambda k: (k.box((0.5, 0.5, 1.1), paint=WOOD, taper=0.7), k.box((0.8, 0.6, 0.08), (0, 0, 1.1), rot=(20, 0, 0), paint=GOLD), k.box((0.6, 0.45, 0.06), (0, -0.02, 1.2), rot=(20, 0, 0), paint=PAPER)))
@model
def smc_gardens(k):
    k.fountain(2.4, AW, AD, G('#4a90b8', 0.3), 2)
    for i in range(4): a = i * 1.57; x, y = math.cos(a) * 4.6, math.sin(a) * 4.6; m = k.mark(); k.box((2.8, 0.8, 0.9), paint=LV, jitter=0.06); [k.ball(0.13, (k.u(-1.2, 1.2), k.u(-0.3, 0.3), 0.92), paint=CR) for _ in range(5)]; k.group(m, (x, y, 0), (0, 0, i * 90 + 90)); a += 0.78; x, y = math.cos(a) * 4.8, math.sin(a) * 4.8; k.cyl(0.16, 0.12, 1.4, (x, y, 0), n=6, paint=WOOD); k.ball(0.9, (x, y, 2.0), paint=LV, sub=2); k.box((1.2, 1.2, 0.4), (x, y, 0), paint=AW)
@model
def smc_fountain(k):
    k.dais(9.0, 9.0, 0.4, p=AW, n=1, round_=16); k.fountain(3.2, AW, AD, G('#4a90b8', 0.3), 1); k.statue(0, 0, 4.0, AW, GOLD, plinth=1.6, z=0.3, wide=1.1)
    for i in range(4): a = i * 1.57 + 0.78; k.brazier(math.cos(a) * 5.0, math.sin(a) * 5.0, GOLD); m = k.mark(); crusade(k, (-4.6, -3.0, 3.0, 4.6)[i], 4.4, 4.0, 1.2); k.group(m)
@model
def smc_cathedral(k):  # the altar under the great window
    k.dais(9.0, 6.0, 0.9, 0, 1.0, AW, 3); k.box((6.4, 0.9, 7.4), (0, 3.8, 0), paint=AW); k.cyl(2.0, 2.0, 0.3, (0, 3.35, 5.0), rot=(90, 0, 0), n=20, paint=GOLD); k.cyl(1.75, 1.75, 0.36, (0, 3.35, 5.0), rot=(90, 0, 0), n=20, paint=STG); k.cyl(0.6, 0.6, 0.44, (0, 3.35, 5.0), rot=(90, 0, 0), n=10, paint=G('#ffd070', 0.5))
    for i in range(6): a = i / 6 * 3.14; k.box((3.6, 0.1, 0.12), (0, 3.0, 5.0 - 0.06), rot=(0, math.degrees(a), 0), paint=GOLD)
    k.box((3.0, 1.2, 1.1), (0, 1.4, 0.9), paint=AD); k.box((3.1, 0.7, 0.05), (0, 1.4, 2.0), paint=CR); k.box((0.18, 0.18, 1.2), (0, 1.6, 2.05), paint=GOLD); k.box((0.7, 0.18, 0.18), (0, 1.6, 2.75), paint=GOLD)
    for s in (-1, 1): k.candles(s * 1.1, 1.4, 0.3, GOLD, z=2.05); k.col(s * 3.8, 3.2, 6.0, 0.5, AW, AD, band=GOLD); crusade(k, s * 2.5, 3.0, 4.6, 1.2); k.brazier(s * 3.4, -1.6, GOLD)
    k.rug(2.2, 3.4, CR, GOLD, 0, -3.4); k.lamp(0, 2.6, 11, '#ffb080')
@model
def smc_tomb(k): k.dais(5.0, 4.4, 0.5, 0, 0.6, AW, 1); k.tomb(0, 0.8, AW, GOLD, s=1.4, z=0.5); [(k.candles(s * 1.8, 1.8, 1.5, GOLD, z=0.5), k.candles(s * 1.8, -0.6, 1.5, GOLD, z=0.5), k.statue(s * 3.4, 1.4, 3.0, AW, GOLD, robe=True, hood=True, weapon=None)) for s in (-1, 1)]; crusade(k, 0, 2.8, 4.4, 1.6)
@model
def smc_vestry(k): k.shelf(-2.8, 2.0, 2.4, 2.8, WOOD); k.box((2.4, 1.0, 2.8), (0.2, 2.0, 0), paint=WOOD); k.box((0.06, 1.06, 2.5), (0.2, 1.98, 0.15), paint=GOLD); [k.box((0.7, 0.3, 1.5), (2.6 + i * 0.8, 2.0, 0.8), paint=(CR, DOVE)[i % 2], taper=0.6) for i in range(3)]; k.tube([(2.2, 2.0, 2.4), (4.8, 2.0, 2.4)], 0.06, WOOD, n=4); k.table(0, -0.8, 2.6, 1.2, WOOD); k.urn(-0.6, -0.8, 0.5, GOLD, z=0.86); k.chest(2.8, -0.6, WOOD, GOLD, open_=True, rot=-20); k.chest(-2.8, -0.6, WOOD, GOLD, rot=20); k.candles(0.7, -0.8, 0.15, GOLD, z=0.86); k.rug(3.4, 2.4, CR, GOLD, 0, -0.8)
@model
def smc_altar(k):  # the High Altar
    k.dais(7.0, 5.0, 1.2, 0, 1.0, AW, 3); k.throne(0, 2.2, AW, GOLD, CR, 1.3, 3.8, z=1.2); k.box((2.4, 0.9, 1.0), (0, 0.0, 1.2), paint=GOLD); k.box((2.5, 0.5, 0.04), (0, 0, 2.2), paint=DOVE); k.ball(0.28, (0, 0, 2.5), paint=G('#ffe090', 0.6), sub=2)
    for s in (-1, 1): k.statue(s * 3.0, 2.2, 3.8, AW, GOLD, robe=True, weapon='staff', z=0.8, plinth=0.6); k.candles(s * 1.8, -0.4, 1.4, GOLD, n=5, z=0.8); crusade(k, s * 1.9, 3.6, 5.6, 1.4)
    k.lamp(0, 0, 10, '#ffe0a0')
@model
def smc_barracks(k): sma_barracks(k); k.statue(4.8, 0.8, 2.6, AW, GOLD, rot=-60)
@model
def smc_footmen(k): sma_footmen(k)

# ==== The Scarlet Abbey's graveyard: turf, yew and leaning stones under a green dusk ====
TURF = P('#34502a', top='#4e7a38', blotch=0.4); GST = P('#5a5460', top='#8c8494', blotch=0.35, var='#465a44'); YEW = P('#1e3020', top='#38523a', soft=True)
def fence(k, x0, y0, x1, y1):
    n = max(1, round(math.hypot(x1 - x0, y1 - y0) / 0.42)); a = math.degrees(math.atan2(y1 - y0, x1 - x0)); L = math.hypot(x1 - x0, y1 - y0)
    [k.box((L, 0.07, 0.07), ((x0 + x1) / 2, (y0 + y1) / 2, z), rot=(0, 0, a), paint=IRON) for z in (0.25, 1.0)]; [k.cyl(0.05, 0.0, 1.35, (x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, 0), n=4, paint=IRON) for i in range(n + 1)]
def crazy(k, p, joint, n=4, seed=5, gap=0.035):
    """A cell of crazy paving: many-sided stones that run on over its edges into the next cell's (the same all round, so never turned)."""
    k.plane((4, 4), (0, 0, -0.012), paint=joint, sub=0); r = random.Random(seed); g = 4 / n
    at = [((i + 0.5 + r.uniform(-0.32, 0.32)) * g - 2, (j + 0.5 + (i % 2) * 0.4 - 0.2 + r.uniform(-0.25, 0.25)) * g - 2) for i in range(n) for j in range(n)]
    all_ = [(x + a * 4, y + b * 4) for x, y in at for a in (-1, 0, 1) for b in (-1, 0, 1)]; tones = [shade(p, s) for s in (0.84, 0.94, 1.0, 1.07, 1.15)]
    for x, y in at:
        poly = [(x - 3, y - 3), (x + 3, y - 3), (x + 3, y + 3), (x - 3, y + 3)]
        for u, v in all_:
            dx, dy = u - x, v - y; L = math.hypot(dx, dy)
            if L < 1e-6 or L > 4: continue
            side = lambda q: (q[0] - x) * dx / L + (q[1] - y) * dy / L - (L / 2 - gap); out = []
            for q, t in zip(poly, poly[1:] + poly[:1]):
                a, b = side(q), side(t)
                if a <= 0: out.append(q)
                if a * b < 0: out.append((q[0] + (t[0] - q[0]) * a / (a - b), q[1] + (t[1] - q[1]) * a / (a - b)))
            poly = out
        # (its corners worn off)
        worn = [(q[0] + (t[0] - q[0]) * f, q[1] + (t[1] - q[1]) * f) for q, t in zip(poly, poly[1:] + poly[:1]) for f in (0.2, 0.8)]
        k.sheet([(u, v, 0.004) for u, v in worn], [list(range(len(worn)))], r.choice(tones))
reg('smg', floor=lambda k: crazy(k, F('#685e6c'), F('#302a34')), kerb=lambda k: [k.box((1.3, 0.42, 0.2), (x, -0.05, 0), paint=c) for x, c in zip((-1.34, 0, 1.34), (F('#7c7080'), F('#746878'), F('#827686')))],
    floor_hall=lambda k: k.floor('flags', F('#84705a'), F('#3c3028')), wall_d=lambda k: (wall_sm(k), window(k, AD, STG)), wall_e=lambda k: (wall_sm(k), crusade(k, 0, -0.6, 3.3, 1.3)), low_hall=sm_low, col_hall=sm_col, torch_hall=sm_torch)
reg('smg', wall_a=lambda k: (k.wall(GST, AD, 2.6), buttress(k, GST, AD, 2.5), k.ivy(YEW, -0.42, 6, h=2.5)), wall_b=lambda k: (k.box((4.0, 0.6, 0.7), paint=GST), k.box((0.7, 0.7, 2.4), (-1.8, 0, 0), paint=AD), fence(k, -1.4, 0, 2.0, 0)), low=lambda k: k.low(GST, AD, 0.6), block=lambda k: (k.box((4.1, 4.1, 2.6), paint=GST), k.box((4.12, 0.3, 1.7), (0, -1.96, 0.5), paint=BLACK), [k.box((0.4, 0.5, 2.3), (x, -2.05, 0), paint=AD) for x in (-1.85, -0.6, 0.6, 1.85)], k.box((4.3, 4.5, 0.25), (0, 0, 2.6), paint=AD), [k.box((4.3, 2.6, 0.18), (0, s * 1.15, 3.3), rot=(-s * 32, 0, 0), paint=TILE) for s in (-1, 1)], k.box((4.32, 0.35, 0.25), (0, 0, 4.0), paint=TILE)),
    block_b=lambda k: (k.ball(2.3, (0, 0, 0.3), scale=(1.05, 1.05, 0.9), paint=YEW, sub=2, jitter=0.2), k.ball(1.5, (0.7, 0.5, 2.0), paint=YEW, sub=2, jitter=0.2), k.box((4.1, 4.1, 0.5), paint=TURF)), col=lambda k: (k.col(0, 0, 3.4, 0.45, GST, AD), k.ball(0.4, (0, 0, 4.0), paint=GST)), torch=torch(IRON, IRON, '#c8b0ff'),
    grave_a=lambda k: (k.ball(0.8, (0, -0.4, 0), scale=(0.7, 1.3, 0.25), paint=TURF, sub=2), k.grave(0, 0.8, GST, 0)), grave_b=lambda k: (k.ball(0.8, (0, -0.4, 0), scale=(0.7, 1.3, 0.25), paint=TURF, sub=2), k.grave(0, 0.8, GST, 1), k.candles(0.5, 0.3, 0.1, n=2, lamp=False)), grave_c=lambda k: (k.box((1.1, 2.2, 0.12), paint=BLACK), k.rubble(6, 0.8, 1.2, P('#4a3828', top='#6a5238'), (0.2, 0.35)), k.grave(0, 1.3, GST, 2), k.bone(0.4, -0.4, 0.6)), tombs=lambda k: k.tomb(0, 0, GST, AD, s=0.9), urn=lambda k: (k.urn(0, 0, 1.2, GST), k.fern(0, 0, 0.6, YEW)), yew=lambda k: (k.cyl(0.3, 0.2, 1.2, n=6, paint=WOOD_D), k.cyl(1.0, 0.1, 3.0, (0, 0, 0.7), n=8, paint=YEW, jitter=0.12, rings=3)))
@model
def smg_atonement(k):  # Vishas's rack and irons
    k.dais(6.4, 4.8, 0.3, 0, 0.6, AD, 1); k.box((1.6, 3.0, 0.2), (0, 0.8, 0.9), rot=(8, 0, 0), paint=WOOD); [k.box((0.18, 0.18, 1.0), (x, y, 0.2), paint=WOOD_D) for x in (-0.7, 0.7) for y in (-0.5, 2.0)]; [k.cyl(0.2, 0.2, 2.0, (-1.0, y, z), rot=(0, 90, 0), n=8, paint=WOOD_D) for y, z in ((-0.8, 0.9), (2.4, 1.3))]; k.chain((-0.5, 2.2, 1.4), (-0.4, 1.4, 1.2)); k.chain((0.5, 2.2, 1.4), (0.4, 1.4, 1.2))
    [(k.cage(x, 1.8, 1.3, 1.3, 2.0, P('#6a1a16', top='#a03028'), z=1.5), k.tube([(x, 1.8, 3.5), (x, 1.8, 5.4)], 0.05, IRON, n=4)) for x in (-3.4, -1.7)]; [k.candles(s * 4.6, 0.2, 2.0, GOLD, n=5) for s in (-1, 1)]; k.box((1.1, 1.0, 2.4), (3.2, 1.6, 0.3), paint=IRON, taper=0.8); [k.cyl(0.05, 0.0, 0.3, (3.0 + (i % 2) * 0.4, 1.1, 0.8 + i * 0.35), rot=(90, 0, 0), n=4, paint=STEEL) for i in range(5)]; k.brazier(-2.6, -1.6); k.table(2.8, -1.4, 1.8, 0.9, rot=-20); [k.tube([(2.3 + i * 0.35, -1.5, 0.9), (2.4 + i * 0.35, -1.0, 0.92)], 0.04, STEEL, n=4) for i in range(4)]; k.disc(0.9, (0, -1.2, 0.33), paint=P('#5a1010', soft=True), n=9)
@model
def smg_cloister(k): cloister(k); k.ball(0.1, (0, 0, 0.1), paint=GST)
@model
def smg_mausoleum(k):
    k.dais(7.0, 5.8, 0.8, 0, 1.0, GST, 2); k.box((5.4, 4.0, 3.8), (0, 1.6, 0.8), paint=GST); k.box((6.0, 4.6, 0.5), (0, 1.6, 4.6), paint=AD); k.box((5.6, 4.2, 1.6), (0, 1.6, 5.1), paint=GST, taper=0.35); k.box((1.6, 0.3, 2.4), (0, -0.5, 0.8), paint=BLACK); k.arch(0, -0.6, 1.8, 2.8, AD, z=0.8, pointed=True, t=0.4)
    for s in (-1, 1): k.col(s * 2.0, -0.9, 3.4, 0.35, GST, AD, z=0.8); k.brazier(s * 2.8, -2.6, colour='#c0a0ff', fire=VIOLET, fire2=G('#d8a0ff', 0.6)); k.statue(s * 4.2, 0.4, 2.6, GST, robe=True, hood=True, weapon=None)
@model
def smg_plots(k):
    fence(k, -4.6, -3.0, -1.2, -3.0); fence(k, 1.2, -3.0, 4.6, -3.0); fence(k, -4.6, 3.4, 4.6, 3.4); fence(k, -4.6, -3.0, -4.6, 3.4); fence(k, 4.6, -3.0, 4.6, 3.4)
    for i in range(8): x, y = -3.2 + (i % 4) * 2.15, 2.4 - (i // 4) * 2.8; k.ball(0.8, (x, y - 1.0, 0), scale=(0.65, 1.2, 0.25), paint=TURF, sub=2); k.grave(x, y, GST, i % 3, rot=k.u(-10, 10))
    k.statue(0, 0.9, 3.4, GST, robe=True, hood=True, weapon=None, plinth=0.9); k.candles(-0.8, -0.6, 0.2); k.lamp(0, 0, 6, '#c8b0ff')
@model
def smg_champion(k):  # the Fallen Champion's rest
    k.dais(6.0, 5.0, 0.9, 0, 0.6, GST, 3); k.tomb(0, 0.8, GST, GOLD, s=1.5, z=0.9, open_=True); m = k.mark(); k.box((0.3, 0.1, 2.4), (0, 0, 0), paint=STEEL); k.box((1.0, 0.2, 0.18), (0, 0, 2.4), paint=GOLD); k.cyl(0.08, 0.08, 0.6, (0, 0, 2.5), n=6, paint=RED); k.group(m, (0, 2.8, 0.8)); [(k.statue(s * 3.8, 1.8, 3.2, GST, STEEL), k.candles(s * 2.0, -0.8, 1.2, z=0.6), k.banner(s * 2.0, 3.2, 4.0, 1.2, CR, mark=DOVE, torn=True)) for s in (-1, 1)]; k.lamp(0, 1, 7, '#c0a0ff')

# ==== The Temple of Atal'Hakkar: teal-grey troll stone in great slabs, warm torches, moss and bones ====
TS = P('#46554f', top='#768a80', blotch=0.4, var='#4a5038', freq=0.7); TD = P('#2c3733', top='#4c5e56', blotch=0.4); TG = P('#8a6a1e', top='#d0a838', up=0.35, blotch=0.2); DREAM = G('#40e090', 0.42); BLOOD = P('#6a1410', top='#8a2018', soft=True)
def snakehead(k, x, y, z, s, p=TS, rot=0, eyes=FEL):
    m = k.mark(); k.box((1.5, 1.3, 0.9), (0, 0, 0.2), paint=p, taper=0.85); k.box((1.2, 1.4, 0.35), (0, -0.9, 0.75), rot=(-14, 0, 0), paint=p, taper=0.8); k.box((1.0, 1.1, 0.25), (0, -0.8, 0.1), rot=(10, 0, 0), paint=p); k.box((0.9, 0.9, 0.3), (0, -0.6, 0.45), paint=BLOOD)
    for q in (-1, 1): k.ball(0.17, (q * 0.6, -0.5, 1.0), paint=eyes); k.cyl(0.1, 0.0, 0.5, (q * 0.42, -1.4, 0.85), rot=(180, 0, 0), n=4, paint=BONE); k.box((0.4, 0.7, 1.2), (q * 0.95, 0.3, 0.1), rot=(0, q * 16, 0), paint=TG, taper=0.6)
    for i in range(5): k.box((0.26, 0.24, 0.9), (-0.7 + i * 0.35, 0.4, 1.0), rot=(0, (i - 2) * 10, 0), paint=TG if i % 2 else p, taper=0.5)
    k.group(m, (x, y, z), (0, 0, rot), s)
def steps_wall(k, p, d): k.box((4.02, 1.2, 1.4), (0, 0.2, 0), paint=p); k.box((4.02, 0.9, 1.2), (0, 0.3, 1.4), paint=p); k.box((4.02, 0.6, 0.9), (0, 0.4, 2.6), paint=p); k.box((4.04, 1.0, 0.22), (0, 0.3, 2.5), paint=d); k.box((4.04, 1.5, 0.35), (0, 0.2, 0), paint=d)
def glyph(k, x, y, z, s=1.0):
    k.box((0.9 * s, 0.1, 0.9 * s), (x, y, z), paint=TD); i = k.r.randrange(3)
    if i == 0: k.tube([(x + math.cos(t * 0.9) * (0.36 - t * 0.04) * s, y - 0.08, z + 0.45 * s + math.sin(t * 0.9) * (0.36 - t * 0.04) * s) for t in range(8)], 0.05 * s, TG, n=4)
    elif i == 1: k.box((0.5 * s, 0.14, 0.12 * s), (x, y, z + 0.6 * s), paint=TG); k.box((0.12 * s, 0.14, 0.4 * s), (x - 0.2 * s, y, z + 0.2 * s), paint=TG); k.box((0.12 * s, 0.14, 0.4 * s), (x + 0.2 * s, y, z + 0.2 * s), paint=TG)
    else: k.dia(0.45 * s, x, y, z + 0.45 * s, TG, 0.14); k.dia(0.18 * s, x, y, z + 0.45 * s, TD, 0.18)
reg('st', floor=lambda k: k.floor('slabs', F('#5a6a62'), F('#262e2a')), floor2=lambda k: k.floor('slabs', F('#4c5a54'), F('#222a26')), wall_a=lambda k: (steps_wall(k, TS, TD), [glyph(k, x, -0.45, 0.42) for x in (-1.35, 0, 1.35)]), wall_b=lambda k: (steps_wall(k, TS, TD), snakehead(k, 0, -0.6, 0.35, 0.95)), wall_c=lambda k: (steps_wall(k, TS, TD), k.ivy(P('#2e5a26', top='#5a9a38', soft=True), -0.45, 6, h=1.7), k.fern(1.0, -0.9, 0.7, P('#2e5a26', top='#5a9a38', soft=True))),
    low=lambda k: (k.low(TS, TD, 0.65), k.box((0.8, 0.8, 0.5), (0, 0, 0.85), paint=TG, taper=0.6)), col=lambda k: (k.box((1.7, 1.7, 0.6), paint=TD), k.box((1.2, 1.2, 3.0), (0, 0, 0.6), paint=TS, taper=0.85), k.tube([(math.cos(t * 0.8) * (0.95 - t * 0.015), math.sin(t * 0.8) * (0.95 - t * 0.015), 0.6 + t * 0.19) for t in range(17)], [0.05] + [0.2] * 15 + [0.24], TG, n=6), k.box((1.6, 1.6, 0.4), (0, 0, 3.6), paint=TD)),
    torch=lambda k: (k.box((0.7, 0.7, 0.4), paint=TD), k.box((0.4, 0.4, 0.8), (0, 0, 0.4), paint=TS), k.cyl(0.25, 0.52, 0.32, (0, 0, 1.15), n=8, paint=TG), k.lamp(0, 0, 6.5, '#ffb45c')), urns=lambda k: (k.urn(0, 0, 1.3, TS), k.urn(0.9, 0.3, 0.9, TG), k.urn(0.2, 0.9, 0.8, P('#7a4a2a', top='#a87048'))), stele=lambda k: (k.box((1.1, 0.5, 2.0), paint=TS, taper=0.85), glyph(k, 0, -0.28, 0.9, 0.8)), idol=lambda k: (k.box((1.2, 1.2, 0.7), paint=TD), snakehead(k, 0, 0, 0.7, 0.7, TG)), puddle=lambda k: (k.disc(1.4, (0, 0, 0.05), paint=G('#2a7a5a', 0.25), n=11), k.fern(1.0, 0.7, 0.8, P('#2e5a26', top='#5a9a38', soft=True)), [k.disc(0.3, (0.4 * i - 0.4, 0.2 * i - 0.3, 0.08), paint=P('#3a7a3a', top='#6ab04a', soft=True), n=7) for i in range(3)]), rubble=lambda k: (k.box((1.3, 0.9, 0.8), rot=(0, 8, 20), paint=TS, jitter=0.08), k.rubble(5, 0.8, 1.6, TS, (0.2, 0.45))), hook=lambda k: ([k.box((0.2, 0.2, 2.6), (s * 1.0, 0, 0), paint=WOOD_D) for s in (-1, 1)], k.box((2.4, 0.2, 0.2), (0, 0, 2.6), paint=WOOD), [k.tube([(x, 0, 2.6), (x, 0, 2.2), (x, 0, 1.2)], [0.03, 0.18, 0.26], MEAT, n=6) for x in (-0.5, 0.45)], k.disc(0.9, (0, 0, 0.03), paint=BLOOD, n=9)))
def mask(k, x, y, s, p, c): m = k.mark(); k.box((2.0, 0.6, 2.8), (0, 0, 0), paint=p, taper=0.85); [k.box((0.55, 0.14, 0.32), (q * 0.48, -0.36, 1.75), rot=(0, q * 14, 0), paint=c) for q in (-1, 1)]; k.box((0.4, 0.4, 0.9), (0, -0.4, 1.0), paint=p, taper=0.6); k.box((1.2, 0.16, 0.45), (0, -0.35, 0.35), paint=BLACK); [k.box((0.2, 0.2, 0.34), (-0.45 + i * 0.3, -0.4, 0.5), paint=BONE) for i in range(4)]; [k.tube([(q * 0.6, -0.4, 0.5), (q * 1.0, -0.8, 0.5), (q * 1.1, -0.9, 1.3)], [0.16, 0.13, 0.01], BONE, n=5) for q in (-1, 1)]; [k.box((0.3, 0.2, 1.1), (-0.8 + i * 0.4, 0, 2.6), rot=(0, (i - 2) * 11, 0), paint=TG if i % 2 else BLOOD, taper=0.5) for i in range(5)]; k.group(m, (x, y, 0.8), scale=s)
@model
def st_masks(k): k.dais(10.0, 3.6, 0.8, 0, 1.6, TD, 2); mask(k, -3.4, 1.8, 1.0, TS, FEL); mask(k, 0, 1.9, 1.35, TG, LAVA2); mask(k, 3.4, 1.8, 1.0, TS, FEL); k.brazier(-1.8, -1.2, TG); k.brazier(1.8, -1.2, TG)
@model
def st_serpents(k):  # the hall of serpents: the great coiled idol on its steps
    k.dais(9.6, 9.0, 2.0, 0, 0.6, TS, 4, step=0.8); SN = P('#3a5a34', top='#6e9a4a', smooth=True, blotch=0.3); L = [(math.cos(t * 0.8) * (2.2 - t * 0.09), 0.8 + math.sin(t * 0.8) * (2.2 - t * 0.09), 2.4 + t * 0.12) for t in range(14)]; k.tube(L, [0.05, 0.3, 0.5] + [0.58] * 11, SN, n=9); k.tube([L[-1], (0.4, 1.6, 4.8), (0, 1.4, 6.2), (0, 0.4, 7.0), (0, -0.3, 6.9)], [0.58, 0.55, 0.52, 0.5, 0.45], SN, n=9); m = k.mark(); snakehead(k, 0, 0, 0, 1.0, SN, eyes=LAVA2); k.group(m, (0, -0.5, 6.3)); [k.tube([(q * 0.4, 1.2, 5.2), (q * 1.7, 1.1, 6.0), (q * 0.4, 0.8, 7.2)], [0.05, 0.6, 0.05], TG, n=5, flat=(0.3, 1.4)) for q in (-1, 1)]
    [(k.brazier(s * 3.4, -2.8, TG, z=0.9, legs=False), k.urn(s * 3.6, 3.4, 1.4, TG, z=1.0)) for s in (-1, 1)]; k.box((2.0, 1.0, 0.7), (0, -1.6, 2.0), paint=TD); k.disc(0.5, (0, -1.6, 2.72), paint=BLOOD); k.lamp(0, 0, 11, '#c0ff90')
@model
def st_butchery(k): k.dais(4.4, 3.4, 0.5, 0, 1.0, TD, 1); k.box((2.6, 1.3, 0.9), (0, 1.0, 0.5), paint=TS); k.box((2.4, 1.1, 0.04), (0, 1.0, 1.4), paint=BLOOD); k.box((0.7, 0.1, 0.5), (0.7, 1.0, 1.45), rot=(0, 0, 25), paint=STEEL); m = k.mark(); MODELS['st_hook'](k); k.group(m, (-3.2, 1.4, 0), (0, 0, 20)); m = k.mark(); MODELS['st_hook'](k); k.group(m, (3.2, 1.4, 0), (0, 0, -20)); k.cauldron(0, -1.8, 1.1, P('#7a2a18', dark=1)); k.bones(10, 1.2, 2.6, -1.8, 0.4); k.pike(-2.4, -1.6); k.pike(-3.2, -1.0)
@model
def st_dreamers(k):  # the green flight's chamber: a dream portal between dragon heads
    k.dais(6.4, 5.0, 0.8, 0, 1.0, TS, 2); k.tube([(math.cos(t * 0.524) * 2.0, 1.6, 3.1 + math.sin(t * 0.524) * 2.2) for t in range(13)], 0.36, TD, n=7); m = k.mark(); k.disc(1.85, (0, 0, 0), paint=DREAM, n=18); k.disc(1.0, (0, 0, 0.05), paint=G('#c0ffd8', 0.5), n=14); k.group(m, (0, 1.62, 3.1), (90, 0, 0)); GR = P('#2a6a3a', top='#4eaa5a', smooth=True)
    for s in (-1, 1): k.box((1.2, 1.4, 1.2), (s * 3.2, 0.6, 0.4), paint=TD); k.tube([(s * 3.2, 1.0, 1.4), (s * 3.2, 0.9, 2.4), (s * 3.1, 0.2, 2.9)], [0.45, 0.36, 0.34], GR, n=8); k.ball(0.45, (s * 3.1, -0.15, 2.95), scale=(0.85, 1.5, 0.75), paint=GR, sub=2); [k.tube([(s * 3.1 + q * 0.25, 0.2, 3.2), (s * 3.1 + q * 0.5, 0.9, 3.8)], [0.13, 0.01], BONE, n=4) for q in (-1, 1)]; k.fern(s * 2.6, -1.8, 1.1, P('#2e5a26', top='#5a9a38', soft=True)); k.shroom(s * 3.4, -1.4, 0.8, 0.4, DREAM)
    k.lamp(0, 0, 10, '#70ffb0')
@model
def st_zolo(k): k.cauldron(0, 0, 1.3, FEL); [(k.pike(math.cos(a) * 2.6, math.sin(a) * 2.6), None) for a in (0.4, 1.2, 1.9, 2.7)]; mask(k, 0, 2.6, 0.8, TS, FEL); k.shelf(-3.2, 1.2, 1.8, 2.0, WOOD_D, rot=50, rows=2, books=False); k.urn(3.0, 0.8, 1.1, TG); k.bones(6, 0.8, 2.4, -1.4, 0.3); k.lamp(0, 0, 7, '#90ff50')
@model
def st_jammalan(k):  # the prophet's sealed door
    k.box((8.0, 1.2, 5.6), (0, 1.8, 0), paint=TS); k.box((8.6, 1.6, 0.6), (0, 1.8, 5.6), paint=TD); k.box((3.6, 0.4, 4.2), (0, 1.1, 0), paint=TG); k.box((3.2, 0.46, 3.9), (0, 1.1, 0), paint=TD); snakehead(k, 0, 0.8, 1.6, 1.2, TG, eyes=LAVA2); snakehead(k, 0, 1.5, 5.8, 1.1)
    [(k.box((1.0, 1.0, 6.2), (s * 3.2, 1.2, 0), paint=TD, taper=0.85), [glyph(k, s * 3.2, 0.66, z, 0.8) for z in (1.0, 2.4, 3.8)], k.brazier(s * 2.4, -1.2, TG), k.pike(s * 4.0, -1.0)) for s in (-1, 1)]; k.dais(5.0, 2.6, 0.4, 0, -0.2, TS, 1); k.disc(0.8, (0, -0.8, 0.44), paint=BLOOD, n=9)
@model
def st_shade(k):  # where the Shade of Eranikus lies
    k.dais(6.4, 6.4, 0.9, p=TS, n=2, round_=8); k.cluster(0, 0.6, 1.9, P('#1e8a50', top='#60f0a0', dark=0.85), 7, DREAM); [(k.eggs(3, 0.5, P('#2a6a4a', top='#60b080', smooth=True), math.cos(a) * 3.8, math.sin(a) * 3.8), k.fern(math.cos(a + 0.5) * 4.2, math.sin(a + 0.5) * 4.2, 1.1, P('#2e5a26', top='#5a9a38', soft=True))) for a in (0.3, 1.6, 2.9, 4.0, 5.4)]; k.lamp(0, 0, 11, '#60ffa0')
@model
def st_pit(k):  # the pit of refuse: the avatar's drowned face
    k.pool(5.0, TS, G('#2a7a5a', 0.28), stones=12); m = k.mark(); mask(k, 0, 0, 1.6, TS, FEL); k.group(m, (0.4, 1.4, -1.4), (-24, 10, 8)); k.bones(9, 1.2, -4.4, -2.0, 0.4); m = k.mark(); k.box((1.2, 1.2, 4.0), paint=TS); k.group(m, (-3.4, 2.4, 0.3), (0, 70, 30)); [k.disc(0.5, (math.cos(a) * 3.2, math.sin(a) * 3.0, 0.13), paint=P('#3a7a3a', top='#6ab04a', soft=True), n=8) for a in (3.6, 4.2, 4.9, 5.6)]; k.lamp(0, -1, 10, '#70e0a0')
@model
def st_sludge(k): k.disc(3.0, (0, 0, 0.05), paint=P('#3a5a18', top='#5a8020', dark=0.9), n=13); [k.box((1.3, 0.7, 0.9), (math.cos(i / 9 * 6.28) * 2.0, 0.6 + math.sin(i / 9 * 6.28) * 2.0, 0), rot=(0, 0, i * 40 + 90), paint=TS) for i in range(9)]; k.disc(1.7, (0, 0.6, 0.6), paint=FEL, n=12); [k.ball(k.u(0.12, 0.35), (k.u(-1.1, 1.1), 0.6 + k.u(-1.1, 1.1), 0.62), paint=FEL) for _ in range(6)]; snakehead(k, 0, 2.9, 0.9, 1.0); k.bones(6, 0.8, 2.6, -1.4, 0.3); k.lamp(0, 0, 9, '#90ff40')
