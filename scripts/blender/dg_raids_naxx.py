# Naxxramas. Walls of violet stone in great blocks between carved brown courses, arcades with the green slime running
# behind them, blue drapes caught up on skulls, little yellow lanterns on crooks, bone for every arch and rail. The
# Construct Quarter is all vats and pipes, the Arachnid all web, the Plague Quarter mushrooms and spill, the Military its
# racks and stalls; below, the Frostwyrm Lair, the same stone gone blue with ice. As dg_raids.py; the rooms are in
# scripts/wow-maps/raids/dungeons.txt.
from dungeonkit import *
from dg_halls import reg, F
from dg_outland import ring, around, at, horn

NW = P('#43355e', top='#75619c', blotch=0.4, var='#5a3a5a', freq=0.7); ND = P('#2e2544', top='#544672', blotch=0.35); NB = P('#4c3428', top='#86644a', blotch=0.35, var='#5c3c30', freq=1.2); NI = P('#2a2630', top='#5c5666', up=0.4)
DRAPE = P('#20387c', top='#3c62b8', dark=0.65, blotch=0.3, var='#2c2c6a', freq=1.6); DRAPE2 = P('#3a2068', top='#6a3ca4', dark=0.65, blotch=0.3); SLIME = G('#74f01c', 0.6, '#4ca818'); SLIMEG = G('#4cc830', 0.4, '#2e7a20'); LANT = G('#ffd860', 0.9); PALE = P('#a89a88', top='#dccfb8', smooth=True, dark=0.6, blotch=0.25)
SICK = P('#8a7c5c', top='#c4b68c', smooth=True, blotch=0.4, var='#a05c5c', freq=1.6); STIT = P('#3a2020'); GORE = P('#6a1418', top='#a02c28', blotch=0.4, soft=True); ICE = P('#5c9cc8', top='#bfe8fa', dark=0.75, blotch=0.25); ICEG = G('#8cdcff', 0.4, '#5cb0e0'); CAPR = P('#8c2c3c', top='#d85c50', smooth=True, dark=0.6, blotch=0.5, var='#a83c60', freq=2); CAPV = P('#4c2c74', top='#8c58b8', smooth=True, dark=0.6, blotch=0.4); STEM = P('#8c7c6c', top='#c8b8a0', smooth=True)
SILK = P('#b4a8c8', top='#ece4f8', smooth=True, soft=True, dark=0.8); SPARK = G('#70c8ff', 0.9); COIL = P('#8a5a2c', top='#d8984c', up=0.4); BLUEG = G('#70b8ff', 0.7)

def wall(k): k.wall(NW, NB, 3.6); k.box((4.02, 0.82, 0.34), (0, 0, 2.55), paint=NB); [k.box((0.5, 0.1, 0.12), (x, -0.42, 2.66), rot=(0, 24 * (-1) ** i, 0), paint=BONE) for i, x in enumerate((-1.5, -0.5, 0.5, 1.5))]
def skullface(k, x, y, z, s, eyes=SLIME, p=PALE, rot=0):   # the great grinning skull set in every wall: heavy brow, long teeth
    m = k.mark(); k.ball(1, (0, 0, 0.62), scale=(0.62, 0.45, 0.58), paint=p, sub=2); k.box((0.72, 0.5, 0.42), (0, -0.12, 0.02), paint=p, taper=1.15); k.box((1.1, 0.26, 0.16), (0, -0.36, 0.72), paint=p)
    for q in (-1, 1): k.box((0.3, 0.12, 0.2), (q * 0.26, -0.42, 0.5), rot=(0, q * 16, 0), paint=eyes)
    k.box((0.14, 0.1, 0.18), (0, -0.44, 0.34), paint=BLACK); [k.cyl(0.055, 0.02, 0.34, ((i - 2) * 0.14, -0.36, 0.1), rot=(180, 0, 0), n=4, paint=BONE) for i in range(5)]; k.group(m, (x, y, z), (0, 0, rot), s)
def lantern(k, x, y, h=2.6, lamp=True, side=1):   # a crook of iron, a square yellow lantern hung from it
    k.tube([(x, y, 0), (x, y, h * 0.8), (x + side * 0.15, y, h), (x + side * 0.5, y, h * 0.98), (x + side * 0.58, y, h * 0.86)], [0.09, 0.07, 0.06, 0.05, 0.04], NI, n=5); X = x + side * 0.58; k.box((0.26, 0.26, 0.34), (X, y, h * 0.86 - 0.44), paint=LANT); k.box((0.36, 0.36, 0.08), (X, y, h * 0.86 - 0.1), paint=NI); k.box((0.34, 0.34, 0.07), (X, y, h * 0.86 - 0.5), paint=NI); k.box((0.3, 0.3, 0.12), (x, y, 0), paint=NB)
    if lamp: k.lamp(X, y, 5, '#ffcc60')
def drape(k, x, y, z, w, h, p=DRAPE, skulls=True):   # a cloth caught up at both ends, its middle hanging in folds
    for i in range(7): t = (i - 3) / 3; L = h * (1 - 0.42 * abs(t) ** 1.4) * (0.94 + 0.06 * (i % 2)); k.box((w / 7 * 1.12, 0.16 + 0.07 * (i % 2), L), (x + t * w * 0.43, y - 0.03 * (i % 2), z - L), paint=p, jitter=0.02)
    k.tube([(x - w / 2 - 0.1, y, z + 0.06), (x, y - 0.06, z - 0.06), (x + w / 2 + 0.1, y, z + 0.06)], 0.09, p, n=5); skulls and [k.skull(x + s * w / 2, y - 0.14, z - 0.12, 0.62) for s in (-1, 1)]
def runnel(k, x, y, z, h, w=0.5):   # slime coming down, and the pool it makes
    k.box((w, 0.12, h), (x, y, z - h), paint=SLIME, taper=1.3); k.cyl(w * 1.3, w * 1.3, 0.06, (x, y - 0.2, z - h), n=9, paint=SLIME)
def ribarch(k, w, h, y=0, r=0.22, p=BONE):   # two great ribs meeting over a way
    for s in (-1, 1): k.tube([(s * w / 2, y, -0.1), (s * w * 0.56, y, h * 0.45), (s * w * 0.42, y, h * 0.8), (s * 0.12, y, h)], [r * 1.3, r * 1.1, r, r * 0.5], p, n=7); horn(k, [(s * w * 0.55, y, h * 0.5), (s * w * 0.72, y, h * 0.6), (s * w * 0.78, y, h * 0.82)], r * 0.7, p, 5)
def icicles(k, x, y, z, n, w): [k.cyl(0.02, 0.09 + 0.03 * (i % 3), 0.4 + 0.35 * ((i * 5) % 4) / 3, (x - w / 2 + w * i / max(1, n - 1), y, z - (0.4 + 0.35 * ((i * 5) % 4) / 3)), n=5, paint=ICEG) for i in range(n)]
def vat(k, x, y, r, h, z=0, glass=SLIME): k.cyl(r, r * 0.92, h, (x, y, z), n=12, paint=NI); [k.cyl(r * 1.06, r * 1.06, 0.16, (x, y, z + t * h), n=12, paint=NB) for t in (0.1, 0.55)]; k.cyl(r * 1.1, r * 1.1, 0.2, (x, y, z + h - 0.1), n=12, paint=NB); k.disc(r * 0.86, (x, y, z + h + 0.12), n=12, paint=glass); [k.ball(0.16 * r, (x + math.cos(a) * r * 0.4, y + math.sin(a) * r * 0.4, z + h + 0.12), scale=(1, 1, 0.6), paint=glass) for a in (0.6, 2.9, 4.6)]
def limb(k, x, y, z, L=0.9, rot=0, p=SICK): m = k.mark(); k.tube([(-L / 2, 0, 0.12), (0, 0.05, 0.2), (L * 0.4, 0, 0.13)], [0.14, 0.12, 0.09], p, n=6); k.ball(0.14, (L * 0.5, 0, 0.12), scale=(1.2, 1, 0.7), paint=p); k.box((0.05, 0.3, 0.05), (-0.05, 0, 0.27), paint=STIT); k.cyl(0.13, 0.13, 0.05, (-L / 2, 0, 0.12), rot=(0, 90, 0), n=6, paint=GORE); k.group(m, (x, y, z), (0, 0, rot))
def spill(k, x, y, r, p=SLIME): [k.cyl(q * r, q * r, 0.05 + 0.01 * i, (x + dx * r, y + dy * r, 0), n=9, paint=p) for i, (dx, dy, q) in enumerate(((0, 0, 0.7), (0.6, 0.2, 0.45), (-0.5, 0.35, 0.4), (0.1, -0.6, 0.38)))]
def web(k, a, b, c, n=5): k.web(a, b, c, n, p=SILK)

reg('nax',
    wall_a=lambda k: (wall(k), k.box((0.9, 0.24, 3.3), (0, -0.4, 0), paint=NB), skullface(k, 0, -0.62, 1.25, 0.9)),
    wall_b=lambda k: (wall(k), drape(k, 0, -0.55, 3.1, 2.7, 2.1), lantern(k, 1.75, -0.6, 2.4, False, -1)),
    wall_c=lambda k: (wall(k), k.arch(0, -0.36, 2.0, 2.0, PALE, t=0.4), k.box((1.95, 0.2, 1.6), (0, -0.34, 0.1), paint=BLACK), runnel(k, 0, -0.42, 1.9, 1.5, 0.9), k.box((3.0, 0.8, 0.45), (0, -0.7, 0), paint=NB), k.box((2.6, 0.5, 0.06), (0, -0.7, 0.45), paint=SLIME), k.lamp(0, -0.8, 4, '#70e030')),
    low=lambda k: k.low(NW, NB, 0.8),
    col=lambda k: (k.box((1.7, 1.7, 0.6), paint=NB), k.cyl(0.68, 0.56, 3.0, (0, 0, 0.6), n=8, paint=NW), [k.tube([(x * 0.85, y * 0.85, 0.4), (x * 0.72, y * 0.72, 1.8), (x * 0.95, y * 0.95, 3.5)], [0.13, 0.1, 0.16], BONE, n=5) for x, y, _ in around(4, 1, 0.785)], k.box((1.8, 1.8, 0.5), (0, 0, 3.5), paint=NB), k.skull(0, -0.72, 2.2, 0.85)),
    torch=lambda k: lantern(k, 0, 0, 2.9),
    floor=lambda k: k.floor('slabs', F('#4e4358'), F('#362c40')), floor2=lambda k: k.floor('bricks', F('#6e4c40'), F('#46302c')), floor3=lambda k: k.floor('runner', F('#4e4358', 0.1), F('#5a3a64', 0.12), F('#80604a')),
    slime=lambda k: (spill(k, 0, 0, 1.2), [k.ball(0.14, (x, y, 0.06), scale=(1, 1, 0.6), paint=SLIME) for x, y in ((0.3, 0.2), (-0.4, -0.3), (0.7, -0.2))]),
    web=lambda k: (web(k, (-1.2, 0.4, 2.6), (1.2, 0.4, 2.2), (-0.9, 0.4, 0)), web(k, (1.2, 0.4, 2.2), (-1.2, 0.4, 2.6), (1.1, 0.2, 0.1)), k.cocoon(0.3, 0.1, 1.5, r=0.34), [k.tube([(x, 0.4, 0), (x * 1.06, 0.4, 1.4), (x, 0.4, 2.7)], [0.1, 0.08, 0.05], BONE, n=5) for x in (-1.25, 1.25)]),
    eggs=lambda k: k.eggs(5, 0.55, SILK, s=(0.28, 0.5)),
    vat=lambda k: (vat(k, 0, 0, 0.85, 1.2), k.pipe([(0.85, 0, 0.5), (1.25, 0, 0.5), (1.25, 0, 0.08)], 0.12, NI, NB)),
    slab=lambda k: (k.box((2.2, 1.0, 0.7), paint=ND), k.box((2.4, 1.16, 0.14), (0, 0, 0.7), paint=NI), limb(k, -0.5, 0, 0.84, 0.9, 10), limb(k, 0.5, 0.1, 0.84, 0.8, 160, PALE), k.box((0.5, 0.2, 0.04), (0.1, -0.4, 0.84), paint=GORE)),
    crate=lambda k: (k.crate(0, 0, 1.0, WOOD, d=WOOD_D), k.crate(0.8, 0.4, 0.75, WOOD, rot=20, d=WOOD_D), k.crate(0.05, 0.1, 0.6, WOOD, rot=-14, z=1.0, d=WOOD_D)),
    rack=lambda k: k.rack(0, 0, WOOD_D), dummy=lambda k: (k.cyl(0.08, 0.08, 1.5, n=6, paint=WOOD), k.box((1.2, 0.12, 0.12), (0, 0, 1.15), paint=WOOD), k.cyl(0.3, 0.24, 0.75, (0, 0, 0.7), n=8, paint=STRAW), k.ball(0.22, (0, 0, 1.66), paint=STRAW), k.box((0.8, 0.8, 0.1), paint=WOOD_D)),
    bones=lambda k: (k.bones(6, 0.8), k.skull(0.3, 0.1, 0.1, 0.9, rot=20)), hay=lambda k: (k.box((1.2, 0.7, 0.6), paint=STRAW, jitter=0.06), k.box((0.9, 0.6, 0.5), (0.1, 0.1, 0.6), rot=(0, 0, 14), paint=STRAW, jitter=0.06)),
    shroom=lambda k: (k.shroom(0, 0, 1.7, 0.95, CAPR, STEM, PALE), k.shroom(0.9, -0.3, 0.8, 0.5, CAPV, STEM), k.shroom(-0.7, -0.4, 0.55, 0.38, CAPR, STEM, PALE)),
    bench=lambda k: (k.table(0, 0, 2.0, 0.9, WOOD_D), [k.tank(-0.6 + i * 0.4, 0.1 * (i % 2), 0.55 + 0.15 * (i % 2), 0.13, NI, (SLIME, VIOLET, BLUEG, SLIME)[i], z=0.86) for i in range(4)]),
    pew=lambda k: (k.box((2.2, 0.5, 0.14), (0, 0, 0.45), paint=WOOD_D), k.box((2.2, 0.12, 0.7), (0, 0.24, 0.5), paint=WOOD_D), [k.box((0.14, 0.6, 1.2), (x, 0.05, 0), paint=NB) for x in (-1.1, 1.1)]),
    ice=lambda k: (k.crystal(0, 0, 2.3, 0.5, ICE, 6), k.crystal(0.6, -0.2, 1.4, 0.34, ICEG, 16, 40), k.crystal(-0.55, 0.15, 1.6, 0.36, ICE, 14, 200)),
    frost=lambda k: [k.cyl(r, r, 0.05, (x, y, 0), n=8, paint=ICE) for x, y, r in ((0, 0, 1.1), (0.9, 0.4, 0.7), (-0.8, 0.5, 0.6))])

@model
def nax_cocoons(k):   # the Arachnid Quarter's: silk slung between ribs, last week's callers wound in it
    k.box((8.4, 1.2, 0.9), (0, 2.8, 0), paint=NW); k.box((8.7, 1.5, 0.3), (0, 2.8, 0.9), paint=NB); [k.tube([(x, 2.6, 0.9), (x * 1.06, 2.4, 3.0), (x * 0.86, 1.6, 4.6), (x * 0.55, 0.6, 5.2)], [0.3, 0.26, 0.2, 0.06], BONE, n=7) for x in (-3.8, -1.3, 1.3, 3.8)]
    [web(k, a, b, c, 6) for a, b, c in (((-3.8, 2.3, 4.2), (-1.3, 2.3, 4.2), (-3.4, 2.2, 1.0)), ((-1.3, 2.2, 4.2), (1.3, 2.2, 4.2), (0, 2.2, 1.0)), ((3.8, 2.3, 4.2), (1.3, 2.3, 4.2), (3.4, 2.2, 1.0)))]; [k.cocoon(x, y, h, z, 0.45, l) for x, y, h, z, l in ((-2.6, 1.6, 2.0, 1.5, 6), (0.2, 1.4, 2.3, 1.2, -4), (2.7, 1.7, 1.9, 1.7, 8), (-3.6, -0.6, 1.8, 0, 14), (3.4, -0.8, 2.0, 0, -12))]
    k.eggs(8, 1.0, SILK, 0, -0.8); k.eggs(5, 0.6, SILK, -2.0, -1.8); lantern(k, -4.6, 0.8, 3.0); lantern(k, 4.6, 0.8, 3.0, side=-1)
@model
def nax_bowl(k):   # Anub'Rekhan's vault: a sunken bowl ringed with drapes, slime behind the rail
    [at(k, x, y, d + 90, lambda: (k.box((2.6, 0.7, 1.0), paint=NW), k.box((2.8, 0.9, 0.24), (0, 0, 1.0), paint=NB), k.box((2.3, 0.5, 0.06), (0, 0.75, 0.6), paint=SLIME))) for x, y, d in around(9, 4.6, 0.35)[0:4] + around(9, 4.6, 0.35)[4:5]]
    [k.tube([(x, y, 0), (x * 1.08, y * 1.08, 2.6), (x * 0.9, y * 0.9, 4.6), (x * 0.5, y * 0.5, 5.4)], [0.3, 0.26, 0.2, 0.05], BONE, n=7) for x, y in ((-4.4, 1.2), (-2.4, 3.9), (2.4, 3.9), (4.4, 1.2))]; drape(k, 0, 4.0, 4.7, 4.4, 3.0, DRAPE); [web(k, (s * 4.4, 1.2, 4.0), (s * 2.4, 3.9, 4.2), (s * 3.6, 2.6, 1.3), 6) for s in (-1, 1)]
    k.cyl(2.2, 2.4, 0.2, (0, 0.2, 0), n=16, paint=NB); k.disc(1.7, (0, 0.2, 0.24), n=16, paint=ND); ring(k, 1.75, 0.26, 0.14, BONE, 0, 0.2); k.bones(8, 1.2, 0, 0.2, 0.4); k.lamp(0, 2, 9, '#80e040')
@model
def nax_altar(k):   # Faerlina's: the altar under her drapes, candles on every step, a widow in the window over it
    k.dais(7.4, 4.0, 1.0, 0, 1.6, NW, 3); k.box((3.0, 1.1, 1.0), (0, 1.8, 1.0), paint=NB); k.box((3.3, 1.3, 0.2), (0, 1.8, 2.0), paint=ND); k.box((1.1, 1.36, 0.06), (0, 1.8, 2.2), paint=DRAPE2); k.box((1.1, 0.08, 0.9), (0, 1.12, 1.3), paint=DRAPE2); k.skull(0, 1.7, 2.24, 0.9)
    k.arch(0, 3.6, 3.4, 4.4, BONE, t=0.6, pointed=True); k.box((3.2, 0.2, 4.6), (0, 3.8, 0.9), paint=ND); k.ball(0.5, (0, 3.6, 3.4), scale=(1, 0.3, 1.2), paint=SLIME); k.ball(0.28, (0, 3.6, 4.15), scale=(1, 0.4, 1), paint=SLIME); [k.tube([(0, 3.6, 3.7), (s * (0.75 + 0.1 * i), 3.6, 4.5 - 0.42 * i), (s * (1.25 - 0.08 * abs(i - 1)), 3.6, 3.7 - 0.62 * i)], [0.06, 0.05, 0.03], SLIME, n=4) for s in (-1, 1) for i in range(4)]
    [drape(k, s * 3.1, 3.4, 5.0, 2.6, 3.4, DRAPE2) for s in (-1, 1)]; [k.candles(x, y, h, NI, 4, lamp=False) for x, y, h in ((-2.6, 0.5, 1.7), (2.6, 0.5, 1.7), (-3.4, -0.6, 1.4), (3.4, -0.6, 1.4))]; k.rug(1.8, 3.4, F('#5a2068'), F('#a8843c'), 0, -1.6); k.lamp(0, 0, 9, '#ffc070')
@model
def nax_grate(k):   # the outer ring's: the round grate over the dark, crooked lanterns about it
    k.cyl(3.4, 3.6, 0.26, (0, 0, 0), n=20, paint=NB); k.disc(2.6, (0, 0, 0.3), n=20, paint=BLACK); ring(k, 2.65, 0.32, 0.16, NW); [k.box((5.0 * math.cos(math.asin(min(0.99, abs(x) / 2.6))), 0.1, 0.1), (0, x, 0.33), paint=NI) for x in (-1.8, -0.9, 0, 0.9, 1.8)]; [k.box((0.1, 5.0 * math.cos(math.asin(abs(x) / 2.6)), 0.1), (x, 0, 0.36), paint=NI) for x in (-1.5, 0, 1.5)]; k.disc(1.6, (0, 0, 0.31), n=14, paint=SLIMEG)
    [lantern(k, x, y, 3.0, i % 2 == 0, -1 if x > 0 else 1) for i, (x, y, d) in enumerate(around(4, 3.9, 0.785))]
@model
def nax_web(k):   # Maexxna's: a web as wide as the room on great bone legs, what's left of her suppers hung in it
    [k.tube([(x, y, -0.1), (x * 1.12, y * 1.05, 2.8), (x * 0.95, y, 4.8), (x * 0.55, y * 0.9, 5.8)], [0.36, 0.3, 0.22, 0.05], BONE, n=7) for x, y in ((-4.8, 1.0), (-2.6, 3.4), (2.6, 3.4), (4.8, 1.0))]; C = V3(0, 2.6, 2.9)
    pts = [(math.cos(a) * 4.0, 3.2 - 0.3 * abs(math.cos(a)) * 4, 2.9 + math.sin(a) * 2.5) for a in [i / 12 * 6.2832 for i in range(13)]]
    [k.tube([tuple(C), p], [0.035, 0.05], SILK, n=3) for p in pts[:-1]]; [k.tube([tuple(C[j] + (p[j] - C[j]) * t for j in range(3)) for p in pts], 0.03, SILK, n=3) for t in (0.22, 0.42, 0.62, 0.82, 1.0)]
    [k.cocoon(x, y, h, z, 0.45, l) for x, y, h, z, l in ((-2.4, 2.3, 1.9, 1.7, 10), (2.0, 2.2, 2.1, 2.2, -8), (-4.0, -0.8, 1.9, 0, 10), (4.0, -1.0, 1.7, 0, -14))]; k.eggs(12, 1.4, SILK, 0, 0.8, (0.4, 0.8)); k.eggs(6, 0.7, SILK, -2.6, -1.4); k.eggs(6, 0.7, SILK, 2.8, -1.8); k.bones(8, 1.2, 0, -1.8, 0.35); k.lamp(0, 1, 10, '#b090ff')
def V3(*a): return a
@model
def nax_vats(k):   # the Construct Quarter's: two great vats, the pipe from a skull filling them
    skullface(k, 0, 2.9, 2.6, 2.2); k.box((3.6, 1.2, 2.7), (0, 3.2, 0), paint=NW); k.box((3.9, 1.5, 0.3), (0, 3.2, 2.4), paint=NB); runnel(k, 0, 2.2, 2.7, 1.9, 0.7); k.box((3.4, 1.5, 0.8), (0, 1.7, 0), paint=NB); k.box((2.9, 1.0, 0.08), (0, 1.7, 0.8), paint=SLIME)
    vat(k, -3.3, 1.0, 1.4, 2.2); vat(k, 3.3, 1.0, 1.4, 2.2); [k.pipe([(s * 1.9, 3.2, 1.8), (s * 3.3, 3.2, 1.8), (s * 3.3, 2.4, 1.8)], 0.2, NI, NB) for s in (-1, 1)]; [limb(k, x, y, 2.3, 0.9, r) for x, y, r in ((-3.4, 1.0, 40), (3.5, 0.8, 100))]; k.crate(-1.6, -1.2, 0.9, WOOD); limb(k, 1.6, -1.4, 0, 1.0, 30, PALE); spill(k, 0, -0.2, 1.1); k.lamp(0, 0, 9, '#78f030')
@model
def nax_pillar(k):   # Patchwerk's hall: the fat pillar the slime runs round, hooks and a side of something on chains
    k.cyl(2.5, 2.6, 0.5, (0, 0.8, 0), n=16, paint=NB); k.cyl(2.2, 2.2, 0.1, (0, 0.8, 0.46), n=16, paint=SLIME); k.cyl(1.3, 1.15, 5.2, (0, 0.8, 0.3), n=12, paint=NW, rings=3); [k.cyl(1.42, 1.42, 0.35, (0, 0.8, z), n=12, paint=NB) for z in (1.2, 3.6, 5.2)]; [skullface(k, math.cos(a) * 1.15, 0.8 + math.sin(a) * 1.15, 1.9, 1.0, rot=math.degrees(a) + 90) for a in (-1.571, 0.5, 2.64)]
    for s in (-1, 1): k.box((0.3, 0.3, 4.6), (s * 3.9, 1.4, 0), paint=NI); k.box((1.8, 0.24, 0.24), (s * 3.3, 1.4, 4.4), paint=NI); k.chain((s * 2.7, 1.4, 4.4), (s * 2.7, 1.4, 2.7), NI); k.ball(0.42, (s * 2.7, 1.4, 2.1), scale=(0.9, 0.6, 1.4), paint=(GORE, SICK)[s > 0]); k.box((0.6, 0.1, 0.06), (s * 2.7, 1.12, 2.1), paint=STIT)
    limb(k, -2.6, -1.4, 0, 1.1, 20); limb(k, 2.4, -1.7, 0, 1.0, 140, PALE); k.lamp(0, -1, 9, '#90f040')
@model
def nax_slab(k):   # the operating floor: something nearly finished on the slab, the lamp, the saws, the spare parts
    k.box((3.8, 1.9, 0.8), (0, 0.4, 0), paint=ND); k.box((4.1, 2.1, 0.18), (0, 0.4, 0.8), paint=NI); k.ball(1, (0, 0.4, 1.35), scale=(1.1, 0.7, 0.5), paint=SICK, sub=2); k.ball(0.36, (-1.35, 0.4, 1.3), paint=PALE); [k.tube([(0.7, 0.4 + s * 0.3, 1.25), (1.4, 0.4 + s * 0.45, 1.2), (2.0, 0.4 + s * 0.4, 1.1)], [0.3, 0.24, 0.18], (SICK, PALE)[s > 0], n=7) for s in (-1, 1)]; [k.box((0.06, 0.5, 0.07), (-0.6 + i * 0.4, 0.1, 1.72 - 0.07 * abs(i - 1.5)), rot=(18, 0, 0), paint=STIT) for i in range(4)]
    k.tube([(-2.6, 1.9, 0), (-2.6, 1.9, 3.6), (-1.6, 1.3, 4.2), (0, 0.6, 4.0)], [0.14, 0.12, 0.1, 0.08], NI, n=6); k.cyl(0.6, 0.2, 0.5, (0, 0.6, 3.5), n=10, paint=NI); k.disc(0.5, (0, 0.6, 3.48), n=10, paint=LANT); k.rack(3.2, 1.8, WOOD_D, rot=-20); k.table(-3.2, -0.6, 1.8, 0.9, WOOD_D, rot=70); limb(k, -3.2, -0.9, 0.86, 0.8, 70); limb(k, -3.1, -0.2, 0.86, 0.8, 100, PALE); k.barrel(3.0, -1.0, WOOD_D); limb(k, 3.0, -1.0, 0.95, 0.8, 60); k.lamp(0, -0.5, 9, '#ffe0a0')
@model
def nax_slime(k):   # Grobbulus's: three pipes out of the wall emptying down a stepped fall into his pool
    k.box((8.2, 1.4, 3.6), (0, 3.4, 0), paint=NW); k.box((8.5, 1.7, 0.4), (0, 3.4, 3.6), paint=NB); [(k.cyl(0.62, 0.62, 1.0, (x, 3.0, 2.2), rot=(90, 0, 0), n=10, paint=NI), k.cyl(0.45, 0.45, 0.1, (x, 2.02, 2.2), rot=(90, 0, 0), n=10, paint=SLIME), runnel(k, x, 1.95, 2.3, 1.5, 0.7)) for x in (-2.7, 0, 2.7)]
    k.box((8.0, 1.9, 0.8), (0, 1.4, 0), paint=NB); k.box((7.4, 1.4, 0.08), (0, 1.4, 0.8), paint=SLIME); [runnel(k, x, 0.35, 0.85, 0.78, 1.0) for x in (-1.6, 1.6)]; spill(k, 0, -0.9, 1.9); vat(k, -4.2, -0.6, 0.8, 1.2); vat(k, 4.2, -0.6, 0.8, 1.2); k.lamp(0, 0, 11, '#78f030')
@model
def nax_pen(k):   # Gluth's: his bowl, his chain, the grates his dinner comes through
    [(k.box((2.5, 0.8, 3.6), (x, 3.2, 0), paint=NW), k.box((1.6, 0.86, 2.2), (x, 3.16, 0), paint=BLACK), [k.cyl(0.07, 0.07, 2.2, (x - 0.6 + i * 0.4, 2.7, 0), n=5, paint=NI) for i in range(4)], k.box((1.8, 0.2, 0.2), (x, 2.7, 1.5), paint=NI)) for x in (-2.9, 0, 2.9)]; k.box((8.8, 1.1, 0.4), (0, 3.2, 3.6), paint=NB); [skullface(k, x, 2.75, 2.35, 0.9) for x in (-2.9, 0, 2.9)]
    k.cyl(1.5, 1.2, 0.7, (0, 0, 0), n=14, paint=NI); k.disc(1.3, (0, 0, 0.72), n=14, paint=GORE); limb(k, -0.3, 0.1, 0.72, 1.0, 30); limb(k, 0.5, -0.3, 0.72, 0.8, 120, PALE); k.skull(0.2, 0.5, 0.72, 0.8); k.box((1.6, 0.06, 0.34), (0, -1.36, 0.2), paint=BONE)
    k.cyl(0.5, 0.45, 0.6, (3.2, -0.2, 0), n=8, paint=NB); ring(k, 0.4, 0.75, 0.1, NI, 3.2, -0.2, 12); k.chain((3.2, -0.2, 0.6), (1.7, -2.0, 0.1), NI, 0.14, 0.2); k.bone(-2.8, -0.8, 1.6, 0.14, rot=30); k.bones(9, 1.4, -2.6, -0.6, 0.4); k.lamp(0, -0.5, 8, '#ffb060')
@model
def nax_reanimator(k):   # the Halls of Reanimation: the slab he hung on under a skull pouring slime, a coil on either side
    k.dais(6.4, 3.6, 1.0, 0, 2.2, NB, 2); k.box((3.0, 0.9, 5.6), (0, 3.6, 0), paint=NW, taper=0.86); skullface(k, 0, 3.0, 4.8, 2.0); runnel(k, 0, 2.75, 4.9, 3.9, 0.8); [k.box((0.9, 0.5, 2.2), (s * 1.6, 3.0, 4.2), rot=(0, s * 24, 0), paint=P('#4c5a20', top='#8a9c3c', blotch=0.4), taper=0.5) for s in (-1, 1)]
    [k.pipe([(s * 0.5, 3.6, 5.4), (s * 0.9, 3.6, 6.4), (s * 1.7, 3.6, 6.4), (s * 1.7, 3.6, 4.6)], 0.2, COIL, NB) for s in (-1, 1)]; [k.box((0.7, 0.3, 0.3), (s * 1.25, 2.6, 3.0), paint=NI) for s in (-1, 1)]; [k.box((0.7, 0.3, 0.3), (s * 0.9, 2.6, 1.3), paint=NI) for s in (-1, 1)]
    for s in (-1, 1):   # the coils
        x = s * 4.0; k.cyl(0.95, 0.85, 0.6, (x, 0.4, 0), n=10, paint=NB); k.cyl(0.32, 0.26, 3.2, (x, 0.4, 0.6), n=8, paint=NI); [k.cyl(0.62 - 0.05 * i, 0.62 - 0.05 * i, 0.16, (x, 0.4, 0.8 + i * 0.44), n=10, paint=COIL) for i in range(7)]; k.ball(0.5, (x, 0.4, 4.2), paint=SPARK, sub=2)
        k.tube([(x, 0.4, 4.2), (x - s * 0.8, 1.2, 4.7), (x - s * 1.3, 1.6, 4.0), (x - s * 2.1, 2.4, 4.5)], [0.07, 0.06, 0.05, 0.03], SPARK, n=4)
    k.box((7.2, 1.0, 0.4), (0, -0.4, 0), paint=NB); k.box((6.6, 0.6, 0.06), (0, -0.4, 0.4), paint=SLIME); k.lamp(-4, 0, 8, '#70c0ff'); k.lamp(4, 0, 8, '#70c0ff')
@model
def nax_rack(k):   # the Military Quarter's: a trophy of arms under blue drapes, the racks filled
    k.box((7.2, 0.8, 3.4), (0, 2.8, 0), paint=NW); k.box((7.5, 1.1, 0.4), (0, 2.8, 3.4), paint=NB); [drape(k, s * 2.5, 2.3, 3.6, 2.0, 2.4) for s in (-1, 1)]; k.cyl(1.0, 1.0, 0.18, (0, 2.3, 2.1), rot=(90, 0, 0), n=10, paint=NI); k.cyl(0.78, 0.78, 0.2, (0, 2.24, 2.1), rot=(90, 0, 0), n=10, paint=DRAPE); skullface(k, 0, 2.15, 1.7, 0.75, BLUEG); [k.box((0.16, 0.08, 3.2), (s * 0.15, 2.36, 0.6), rot=(0, s * 40, 0), paint=STEEL, taper=0.4) for s in (-1, 1)]
    k.rack(-2.6, 0.8, WOOD_D, rot=12, w=2.4); k.rack(2.6, 0.8, WOOD_D, rot=-12, w=2.4); k.crate(0, 1.0, 0.9, WOOD); k.crate(-0.2, 1.1, 0.6, WOOD, rot=20, z=0.9); lantern(k, -4.2, 0.6, 3.0); lantern(k, 4.2, 0.6, 3.0, side=-1)
@model
def nax_dummies(k):   # the yard: straw men in a row, one of them badly out of luck
    k.box((7.0, 3.6, 0.16), (0, 0.6, 0), paint=STRAW, jitter=0.1); [k.box((7.4, 0.24, 0.5), (0, y, 0), paint=NB) for y in (-1.3, 2.5)]
    for i, x in enumerate((-2.5, 0, 2.5)):
        k.cyl(0.12, 0.12, 2.1, (x, 0.8, 0), n=6, paint=WOOD); k.box((1.7, 0.16, 0.16), (x, 0.8, 1.6), paint=WOOD); k.cyl(0.42, 0.34, 1.05, (x, 0.8, 0.95), n=8, paint=STRAW); (i != 2) and k.ball(0.3, (x, 0.8, 2.3), paint=STRAW); k.box((0.7, 0.1, 0.6), (x, 0.42, 1.2), paint=(NI, DRAPE, NI)[i]); (i == 1) and k.box((0.12, 0.7, 0.14), (x + 0.1, 0.1, 1.5), rot=(20, 0, 0), paint=STEEL)
    k.ball(0.3, (3.0, -0.4, 0.4), paint=STRAW); k.rack(-4.0, 2.3, WOOD_D, rot=24); lantern(k, 4.2, 2.2, 3.0, side=-1)
@model
def nax_stall(k):   # the hall of axes, that was the stable: stall walls, a trough, hay, and the hooks where the axes hung
    k.box((8.0, 0.7, 3.2), (0, 2.8, 0), paint=NW); k.box((8.3, 1.0, 0.36), (0, 2.8, 3.2), paint=NB); [(k.box((0.24, 2.6, 1.5), (x, 1.2, 0), paint=WOOD_D), k.cyl(0.18, 0.18, 2.4, (x, 0, 0), n=6, paint=WOOD), k.skull(x, 0, 2.4, 0.7)) for x in (-3.4, -1.1, 1.1, 3.4)]; [k.box((1.7, 1.6, 0.14), (x, 1.4, 0), paint=STRAW, jitter=0.12) for x in (-2.25, 0, 2.25)]
    k.box((1.7, 0.7, 0.6), (0, 2.0, 0), paint=WOOD); k.box((1.5, 0.5, 0.04), (0, 2.0, 0.6), paint=SLIMEG)
    for x in (-2.25, 2.25): k.box((0.14, 0.12, 2.2), (x, 2.34, 0.9), rot=(0, 12, 0), paint=WOOD_D); [k.box((0.8, 0.08, 0.9), (x + 0.45 + s * 0.42, 2.3, 2.4), paint=STEEL, taper=0.6) for s in (-1, 1)]
    k.box((1.1, 0.7, 0.6), (-4.2, -0.6, 0), rot=(0, 0, 20), paint=STRAW, jitter=0.06); lantern(k, 4.4, -0.4, 3.0, side=-1); lantern(k, -4.4, 1.0, 3.0)
@model
def nax_gate(k):   # Gothik's: the balcony he harvests from, the iron gate that cuts the room in half
    k.box((7.6, 2.4, 2.4), (0, 2.8, 0), paint=NW); k.box((8.0, 2.8, 0.36), (0, 2.8, 2.4), paint=NB); [k.cyl(0.14, 0.14, 0.9, (x, 1.5, 2.76), n=6, paint=BONE) for x in np_(-3.6, 3.6, 9)]; k.box((7.8, 0.3, 0.2), (0, 1.5, 3.66), paint=NB); drape(k, 0, 1.38, 3.5, 3.0, 1.9); [skullface(k, s * 2.7, 1.5, 0.9, 1.1, BLUEG) for s in (-1, 1)]; k.throne(0, 3.0, ND, NB, DRAPE, 1.0, 2.4, z=2.76)
    for s in (-1, 1): k.box((0.7, 0.7, 3.4), (s * 3.6, -1.3, 0), paint=NW); k.box((0.95, 0.95, 0.3), (s * 3.6, -1.3, 3.4), paint=NB); k.skull(s * 3.6, -1.3, 3.7, 1.0); [k.cyl(0.08, 0.08, 3.0, (s * (1.5 + 0.42 * i), -1.3, 0), n=5, paint=NI) for i in range(5)]; [k.box((2.0, 0.14, 0.16), (s * 2.35, -1.3, z), paint=NI) for z in (0.6, 2.5)]
    k.lamp(0, 0, 9, '#80a0ff')
def np_(a, b, n): return [a + (b - a) * i / (n - 1) for i in range(n)]
@model
def nax_forge(k):   # the skeletal smiths': an anvil, a skull-mouthed forge, the day's blades
    k.box((3.4, 1.8, 2.4), (0, 2.6, 0), paint=NW, taper=0.9); k.box((3.6, 2.0, 0.3), (0, 2.6, 2.4), paint=NB); k.box((1.4, 1.2, 2.4), (0, 2.8, 2.6), paint=ND, taper=0.7); skullface(k, 0, 1.75, 0.75, 1.9, FIRE); k.box((1.5, 0.3, 0.6), (0, 1.55, 0.1), paint=LAVA); k.box((0.7, 0.5, 0.6), (0, -0.5, 0), paint=WOOD_D); k.box((1.3, 0.5, 0.36), (0, -0.5, 0.6), paint=NI, taper=1.2); k.cyl(0.18, 0, 0.6, (-0.7, -0.5, 0.8), rot=(0, -90, 0), n=6, paint=NI); k.box((0.18, 0.06, 1.2), (0.2, -0.5, 1.0), rot=(0, 90, 10), paint=HOTB)
    k.rack(-2.9, 1.0, WOOD_D, rot=20, w=2.2); k.barrel(2.5, 0.8, WOOD_D); k.barrel(3.3, 0.4, WOOD_D); [k.box((0.14, 0.05, 1.6), (2.4 + 0.16 * i, 0.8, 0.5), rot=(0, 6 - 6 * i, 0), paint=STEEL, taper=0.5) for i in range(3)]; k.crate(-2.6, -0.9, 0.8, WOOD); k.lamp(0, 0, 8, '#ff9040')
HOTB = G('#ff7a30', 0.7)
@model
def nax_dais(k):   # the Horsemen's chapel: the low cross of a platform, a great door of bone behind it
    k.box((7.6, 3.0, 0.5), (0, 0.8, 0), paint=NB); k.box((3.0, 6.2, 0.5), (0, 0.6, 0), paint=NB); k.box((2.6, 5.8, 0.1), (0, 0.6, 0.5), paint=ND); k.box((7.2, 2.6, 0.1), (0, 0.8, 0.49), paint=ND); ring(k, 1.1, 0.66, 0.1, BLUEG, 0, 0.7); [k.dia(0.4, x, y, 0.62, BLUEG, 0.05) for x, y in ((-2.6, 0.8), (2.6, 0.8))]
    k.box((3.6, 0.8, 4.6), (0, 4.1, 0), paint=NW); k.arch(0, 3.7, 2.4, 3.2, BONE, t=0.5, pointed=True); k.box((2.2, 0.2, 3.4), (0, 3.6, 0), paint=ND); [k.box((0.1, 0.12, 3.0), (x, 3.5, 0), paint=NB) for x in (-0.8, 0, 0.8)]; skullface(k, 0, 3.4, 4.2, 1.5, BLUEG); ribarch(k, 6.4, 5.4, 4.0, 0.26); [drape(k, s * 3.6, 3.7, 4.2, 2.0, 2.8, (DRAPE, DRAPE2)[s > 0]) for s in (-1, 1)]; [k.brazier(s * 3.2, 2.6, NI, fire=BLUEG, fire2=FROST, colour='#80b0ff') for s in (-1, 1)]
@model
def nax_lab(k):   # the Plague Quarter's: the brewers' cauldron, shelves of jars, a table of spill
    k.cauldron(0, 0.6, 1.3, SLIME, NI); k.shelf(-3.0, 2.0, 2.6, 3.0, WOOD_D, rot=16); k.shelf(3.0, 2.0, 2.6, 3.0, WOOD_D, rot=-16); [k.tank(x, 2.6, h, 0.5, NI, g, NB) for x, h, g in ((-0.9, 2.4, SLIME), (0.9, 2.4, VIOLET))]; k.table(-2.8, -0.8, 2.0, 1.0, WOOD_D, rot=60); [k.tank(-2.9 + 0.2 * i, -1.3 + 0.45 * i, 0.55, 0.14, NI, (SLIME, BLUEG, VIOLET)[i], z=0.86) for i in range(3)]
    k.barrel(2.9, -0.6, WOOD_D); k.barrel(3.6, 0.1, WOOD_D, side=True, rot=30); spill(k, 2.2, -1.7, 1.0); k.lamp(0, 0, 9, '#80f040')
@model
def nax_pots(k):   # Noth's: his balcony stair, plague pots along the rail, a grave each side for the soldiers to get out of
    k.box((7.0, 1.8, 1.9), (0, 3.0, 0), paint=NW); k.box((7.3, 2.1, 0.32), (0, 3.0, 1.9), paint=NB); k.stairs(1.9, 6, 0, 1.0, NB, 0.32, 0.34); [k.cauldron(x, 2.7, 0.6, SLIME, NI, fire=False, z=2.22) for x in (-2.6, 2.6)]; [runnel(k, x, 1.95, 1.9, 1.8, 0.45) for x in (-2.6, 2.6)]; k.arch(0, 3.6, 1.8, 2.0, BONE, t=0.36, z=2.2, pointed=True)
    for s in (-1, 1): k.tomb(s * 3.4, -0.6, ND, NB, rot=s * 10, open_=True); k.bones(4, 0.7, s * 2.2, -1.8, 0.3)
    lantern(k, -4.4, 1.0, 3.0); lantern(k, 4.4, 1.0, 3.0, side=-1); k.lamp(0, 1, 8, '#80f040')
@model
def nax_growth(k):   # the rotting garden: caps as wide as carts pushing up through the flags
    k.shroom(-1.7, 1.4, 4.2, 2.1, CAPR, STEM, PALE); k.shroom(1.9, 1.9, 3.3, 1.7, CAPV, STEM, SLIMEG); k.shroom(0.3, -0.6, 1.9, 1.0, CAPR, STEM, PALE); [k.shroom(x, y, h, r, p, STEM) for x, y, h, r, p in ((-3.4, -0.3, 1.2, 0.7, CAPV), (3.4, 0.2, 1.5, 0.8, CAPR), (-0.9, -1.8, 0.6, 0.4, CAPV), (2.2, -1.5, 0.8, 0.5, CAPR), (-2.5, -1.6, 0.5, 0.36, CAPR))]
    k.rubble(9, 1.0, 3.6, ND, (0.25, 0.5), 0, 0.6); spill(k, 1.1, -0.2, 0.9, SLIMEG); [k.ball(0.24, (x, y, 0.2), paint=SLIME) for x, y in ((-0.6, 0.2), (3.0, -0.9), (-2.9, 0.8))]; k.lamp(0, 0, 9, '#ff8090')
@model
def nax_geysers(k):   # Heigan's floor: grates in four strips, three of them up in green
    k.box((7.8, 4.8, 0.14), (0, 0.4, 0), paint=ND)
    for i, x in enumerate((-2.85, -0.95, 0.95, 2.85)):
        k.box((1.6, 4.4, 0.08), (x, 0.4, 0.14), paint=NB if i == 2 else SLIMEG)
        for y in (-1.0, 0.4, 1.8):
            k.cyl(0.5, 0.55, 0.2, (x, y, 0.18), n=9, paint=NI)
            if i != 2: k.disc(0.38, (x, y, 0.4), n=9, paint=SLIME); [k.cyl(0.22 - 0.03 * j, 0, 1.5 + 0.5 * ((i + j) % 3) - 0.3 * j, (x + math.cos(j * 2.1 + i) * 0.2, y + math.sin(j * 2.1 + i) * 0.2, 0.36), rot=(6 * (j - 1), 5 * (1 - j), 0), n=5, paint=SLIME) for j in range(3)]
            else: k.box((0.8, 0.08, 0.08), (x, y, 0.38), paint=IRON)
    k.box((8.2, 0.8, 1.4), (0, 3.6, 0), paint=NW); k.box((8.4, 1.0, 0.26), (0, 3.6, 1.4), paint=NB); [skullface(k, x, 3.2, 1.5, 1.2) for x in (-2.8, 0, 2.8)]; k.lamp(-1, 0, 10, '#80f030')
@model
def nax_spores(k):   # Loatheb's: the round stone he grew on, a skull's mouth for a drain, spores everywhere
    k.cyl(3.4, 3.7, 0.4, (0, 0.6, 0), n=18, paint=NW); k.disc(3.0, (0, 0.6, 0.44), n=18, paint=P('#28401c', top='#466a2c', blotch=0.5)); ring(k, 3.05, 0.46, 0.18, NB, 0, 0.6); k.box((3.4, 0.9, 2.2), (0, 4.4, 0), paint=NW); skullface(k, 0, 4.0, 1.0, 2.6); runnel(k, 0, 3.5, 1.4, 1.3, 0.9)
    [k.shroom(x, y, h, r, p, STEM, PALE) for x, y, h, r, p in ((-3.9, 2.4, 2.8, 1.4, CAPR), (3.9, 2.4, 2.3, 1.2, CAPR), (-4.4, 0.0, 1.2, 0.7, CAPV), (4.5, 0.2, 1.4, 0.75, CAPR), (-2.6, 1.8, 0.8, 0.45, CAPR), (2.4, 2.0, 0.7, 0.4, CAPV))]
    [(k.cyl(0.05, 0.05, z, (x, y, 0.4), n=4, paint=STEM), k.ball(0.3, (x, y, 0.4 + z), paint=SLIME)) for x, y, z in ((-1.4, 0.2, 0.9), (1.2, -0.6, 0.7), (0.3, 1.6, 1.1), (1.9, 1.0, 0.8))]; k.lamp(0, 0, 10, '#a0e050')
@model
def nax_maw(k):   # Sapphiron's lair: the horned skull tall as a gate, a frozen fall out of its mouth, broken pillars in ice
    k.box((4.6, 1.4, 5.6), (0, 4.2, 0), paint=P('#33486c', top='#6c94bc', blotch=0.4), taper=0.8); S = P('#5c7890', top='#a8c8dc', smooth=True, blotch=0.3); skullface(k, 0, 3.4, 4.0, 3.0, ICEG, S)
    for s in (-1, 1): horn(k, [(s * 1.5, 3.4, 5.4), (s * 2.9, 3.0, 5.5), (s * 3.6, 2.6, 6.6), (s * 3.3, 2.5, 7.6)], 0.5, S, 7); horn(k, [(s * 1.9, 3.4, 2.4), (s * 3.2, 2.8, 2.3), (s * 4.0, 2.3, 3.4)], 0.4, S, 7); k.tube([(s * 1.6, 3.2, 4.4), (s * 2.0, 3.0, 2.4), (s * 2.1, 2.8, -0.1)], [0.4, 0.45, 0.55], S, n=7)
    k.box((1.5, 0.4, 3.9), (0, 3.1, 0.2), paint=ICEG, taper=0.7); icicles(k, 0, 2.8, 4.2, 9, 2.8); [k.ball(1, (x, y, 0), scale=(r, r * 0.8, 0.5), paint=ICE, sub=2) for x, y, r in ((0, 2.2, 1.8), (-1.8, 1.6, 1.2), (1.9, 1.7, 1.3))]
    for s in (-1, 1): k.cyl(0.62, 0.55, 3.6, (s * 5.0, 1.8, 0), n=8, paint=P('#33486c', top='#6c94bc', blotch=0.4)); k.box((1.6, 1.6, 0.4), (s * 5.0, 1.8, 3.6), paint=S); icicles(k, s * 5.0, 1.1, 3.6, 5, 1.3); k.cluster(s * 4.6, -0.2, 1.1, ICE, 5, ICEG)
    k.lamp(0, 1, 12, '#70c0ff')
@model
def nax_throne(k):   # Kel'Thuzad's: his seat in a tall green-lit arch, blue drapes the height of the wall, skulls for posts, the ring he stands in
    k.cyl(2.6, 2.7, 0.2, (0, -0.8, 0), n=20, paint=NB); k.disc(2.2, (0, -0.8, 0.22), n=20, paint=P('#28385c', top='#48648c')); ring(k, 1.7, 0.26, 0.12, ICEG, 0, -0.8); [k.dia(0.3, x, y - 0.8, 0.26, ICEG, 0.05) for x, y, _ in around(8, 1.2)]
    k.dais(6.0, 2.4, 0.9, 0, 3.2, NW, 2); k.throne(0, 3.3, NB, COIL, DRAPE, 1.4, 3.4, z=0.9); k.box((4.2, 0.6, 6.4), (0, 4.8, 0), paint=ND); k.arch(0, 4.4, 2.6, 5.0, NB, t=0.55, pointed=True); k.box((2.4, 0.2, 5.0), (0, 4.5, 0.6), paint=SLIMEG); [k.tube([(s * 0.9, 4.3, 0.9), (s * 0.5, 4.3, 3.4), (s * 0.1, 4.3, 5.6)], 0.09, NB, n=5) for s in (-1, 1)]
    [drape(k, s * 2.9, 4.3, 6.2, 2.0, 4.8) for s in (-1, 1)]; k.skull(0, 4.2, 6.2, 1.8, horns=True)
    for s in (-1, 1): skullface(k, s * 3.6, 1.4, 0.3, 1.7, BLUEG); k.box((2.0, 1.2, 0.5), (s * 3.6, 1.5, 0), paint=NB); k.skull(s * 4.6, 2.6, 0, 1.4); k.ball(0.9, (s * 5.0, 3.6, 1.9), scale=(1, 0.3, 1.5), paint=BLUEG, sub=2); k.arch(s * 5.0, 3.6, 2.0, 2.6, PALE, t=0.34)
    k.lamp(0, 1, 11, '#70b8ff')
