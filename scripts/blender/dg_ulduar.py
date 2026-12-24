# The rest of Northrend's dungeons (dg_northrend.py's first half): the Drakkari's Drak'Tharon and Gundrak, the Violet Hold, Ulduar's Halls
# of Stone and Lightning, Stratholme's set pieces from before it burned, the Argent Coliseum, and Icecrown's three frozen halls.
from dungeonkit import *
from dg_halls import reg, F, buttress, window, crenels, torch, feast
from dg_outland import ring, star, around, at, horn, cell
from dg_northrend import SNOW, ICE, ICEG, FUR, NXB, NXV, NXP, NXG, TW, tent_, orb, slab, drum, shield, carpet

# ==== the Drakkari: pale weathered blocks, stepped and heavy, trolls' faces cut in them, teal paint and gold ====
DK = P('#7a7466', top='#aea694', blotch=0.4, var='#5e6458', freq=0.7); DKD = P('#4a4840', top='#6e6a5e', blotch=0.35); DKT = P('#1e6a6a', top='#38a09a', soft=True); DKR = P('#8a3420', top='#b8552e', soft=True); GDS = P('#6e7a62', top='#a2ac88', blotch=0.45, var='#4e6a4e', freq=0.7); GDD = P('#3e483c', top='#5e6a54', blotch=0.35); JADE = G('#50f0a0', 0.5, '#30a070'); LEAF = P('#2e5a2a', top='#5a8e40', soft=True)
def face(k, x, y, z, s, p, d, eye, rot=0, tongue=None):   # a troll's face in stone: brow, long nose, tusks
    def f():
        k.box((2.2, 0.7, 2.4), paint=p, taper=0.86); k.box((2.4, 0.95, 0.42), (0, -0.1, 1.55), paint=d); k.box((0.42, 0.7, 1.0), (0, -0.5, 0.8), paint=d, taper=0.6); k.box((1.5, 0.3, 0.42), (0, -0.36, 0.25), paint=BLACK)
        for q in (-1, 1): k.box((0.42, 0.12, 0.2), (q * 0.55, -0.38, 1.28), rot=(0, 12 * q, 0), paint=eye); horn(k, [(q * 0.6, -0.4, 0.2), (q * 1.05, -0.8, 0.45), (q * 1.0, -0.95, 1.1)], 0.15, BONE); horn(k, [(q * 1.05, 0, 1.4), (q * 1.7, 0.1, 1.8), (q * 1.9, 0.1, 2.5)], 0.2, p)
        for i in range(5): horn(k, [((i - 2) * 0.42, 0, 2.3), ((i - 2) * 0.55, 0.05, 2.9 + (2 - abs(i - 2)) * 0.25)], 0.2, DKR if i % 2 else DKT, 5)
        if tongue: k.box((0.7, 1.2, 0.12), (0, -0.8, 0.2), paint=tongue)
    m = k.mark(); f(); k.group(m, (x, y, z), (0, 0, rot), s)
def drakkari(code, st, d, eye, col, fa, fb, fc):
    W_ = lambda k: (k.wall(st, d, 3.2), [k.box((0.7, 0.5, 2.6), (s * 1.65, -0.35, 0), paint=d, taper=0.85) for s in (-1, 1)], [k.box((0.5, 0.12, 0.3), (-1.0 + i * 0.67, -0.4, 2.65), paint=DKT if i % 2 else DKR) for i in range(4)])
    reg(code, wall_a=lambda k: (W_(k), k.box((1.7, 0.1, 0.18), (0, -0.4, 1.6), paint=d), k.box((0.18, 0.1, 0.9), (0.76, -0.4, 0.8), paint=d), k.box((1.1, 0.1, 0.18), (0.3, -0.4, 0.7), paint=d)), wall_b=lambda k: (W_(k), face(k, 0, -0.45, 0.6, 0.62, st, d, eye)), wall_c=lambda k: (W_(k), k.ivy(LEAF, -0.42, 7)),
        low=lambda k: (k.low(st, d, 0.7), [k.box((0.7, 0.66, 0.5), (x, 0, 0.75), paint=d) for x in (-1.3, 0, 1.3)]), col=lambda k: (k.box((1.5, 1.5, 0.6), paint=d), k.box((1.05, 1.05, 3.6), (0, 0, 0.6), paint=st, taper=0.88), face(k, 0, -0.42, 2.0, 0.44, st, d, eye), k.box((1.4, 1.4, 0.5), (0, 0, 4.2), paint=d), k.box((0.9, 0.9, 0.3), (0, 0, 4.7), paint=GOLD)),
        torch=lambda k: (k.box((0.7, 0.7, 0.8), paint=d, taper=0.75), k.cyl(0.3, 0.55, 0.35, (0, 0, 0.8), n=8, paint=GOLD), k.lamp(0, 0, 6, col)), floor=lambda k: k.floor('slabs', F(fa), F(fb)), floor2=lambda k: k.floor('border', F(fa), F(fb)), floor3=lambda k: k.floor('runner', F(fa, 0.1), F(fc, 0.12), F('#b8903c')),
        urns=lambda k: (k.urn(0, 0, 0.8, DKR), k.urn(0.8, 0.2, 0.6, DKT), k.urn(0.3, 0.7, 0.5, st)), drums=lambda k: (drum(k, 0, 0, 0.55, 0.9, DKR), drum(k, 1.0, 0.2, 0.4, 0.7, DKT)), fern=lambda k: (k.fern(0, 0, 1.1, LEAF), k.fern(0.7, 0.5, 0.7, LEAF)), bones=lambda k: k.bones(7, 0.9, h=0.35), rubble=lambda k: k.rubble(6, 0.2, 1.2, d), totem=lambda k: [face(k, 0, 0, i * 1.1, 0.5, (st, d, st)[i], DKR if i % 2 else DKT, eye) for i in range(3)])
drakkari('dtk', DK, DKD, G('#80ff70', 0.5), '#ffb060', '#84806e', '#605c50', '#7a2e20'); drakkari('gdk', GDS, GDD, JADE, '#80f0b0', '#7a866a', '#56624c', '#1e6a66')
@model
def dtk_idol(k): k.dais(7, 5, 0.6, 0, 0.4, DKD, 2); face(k, 0, 0.8, 0.6, 1.9, DK, DKD, G('#80ff70', 0.5), tongue=DKR); [k.brazier(s * 3.0, -1.0, GOLD, z=0.3) for s in (-1, 1)]; [k.urn(s * 4.2, 0.6, 0.9, DKT) for s in (-1, 1)]; k.bones(5, 0.7, 0.4, -2.2, 0.3)
@model
def dtk_mask(k): [k.box((0.5, 0.5, 4.8), (s * 2.6, 0.8, 0), paint=DKR) for s in (-1, 1)]; k.box((6.2, 0.5, 0.5), (0, 0.8, 4.6), paint=DKR); face(k, 0, 0.6, 1.4, 1.35, DKT, GOLD, FIRE2); [k.tube([(s * 2.6, 0.8, 4.9), (s * 3.5, 0.8, 5.6), (s * 3.2, 0.8, 6.6)], [0.25, 0.2, 0.02], BONE, n=6) for s in (-1, 1)]; [drum(k, s * 3.8, -0.8, 0.75, 1.1, DKR) for s in (-1, 1)]; [k.chain((s * 1.6, 0.8, 4.5), (s * 1.6, 0.6, 3.2)) for s in (-1, 1)]; k.lamp(0, -1, 7)
@model
def dtk_pyre(k): k.dais(6, 6, 0.5, p=DKD, n=2); [k.tube([(math.cos(a) * 2.0, math.sin(a) * 2.0, 0.4), (math.cos(a + 2.8) * 0.5, math.sin(a + 2.8) * 0.5, 2.4)], 0.2, WOOD_D, n=6) for a in [i * 0.9 for i in range(7)]]; k.flame(0, 0, 0.9, 1.3, FEL, GHOST); [k.skull(x, y, 0.5, 0.8, rot=r + 90) for x, y, r in around(6, 2.5, 0.3)]; [k.pike(s * 3.8, -1.2, 2.6) for s in (-1, 1)]; k.lamp(0, 0, 10, '#90ff60')
@model
def dtk_webs(k): [k.col(x, y, h, 0.55, DK, DKD, n=4, broken=b) for x, y, h, b in ((-3.6, 1.8, 4.2, False), (3.6, 1.8, 4.2, False), (3.4, -2.2, 1.6, True))]; k.web((-3.4, 1.8, 0.4), (3.4, 1.8, 0.4), (0, 2.0, 4.4), 8); [k.cocoon(x, y, h) for x, y, h in ((-1.6, 0.6, 2.0), (0.4, 1.0, 2.3), (2.0, 0.2, 1.7))]; k.eggs(7, 1.2, WEB, -2.0, -1.8); k.bones(5, 0.7, 1.0, -1.8, 0.3)
@model
def dtk_summoning(k): k.dais(9, 8, 0.4, p=DKD, n=2); ring(k, 3.0, 0.43, 0.13, G('#80ff70', 0.5)); star(k, 2.9, 0.43, 0.08, G('#80ff70', 0.5), 6); [face(k, x, y, 0, 0.95, DK, DKD, G('#80ff70', 0.5), rot=r + 90) for x, y, r in ((-4.2, 1.6, 200), (4.2, 1.6, -20))]; k.skull(0, 0.2, 0.4, 2.4, horns=True, eyes=FEL); [k.candles(x, y, 0.9, IRON, z=0.4) for x, y, _ in around(4, 2.2, 0.78)]; k.lamp(0, 0, 9, '#90ff70')
@model
def dtk_perch(k): [k.tube([(x, 1.0, 0), (x + 0.2, 1.0, 2.6), (x - 0.1, 1.0, h)], [0.34, 0.26, 0.2], WOOD_D, n=6) for x, h in ((-2.8, 5.0), (0, 5.6), (2.8, 5.0))]; [k.tube([(-3.8, 1.0, z), (0, 1.0, z + 0.3), (3.8, 1.0, z)], 0.17, WOOD, n=6) for z in (3.0, 4.6)]; [k.tube([(x, 1.0, 4.5), (x, 0.9, 3.9), (x, 0.9, 3.3)], [0.05, 0.24, 0.1], P('#3a2e36', top='#5e4c56'), n=6) for x in (-2.0, -1.2, 0.9, 1.9)]; k.rock(1.1, (0, -0.4, 0), paint=P('#a8a494', soft=True), scale=(1.8, 1, 0.2)); k.bones(8, 1.0, 1.4, -1.2, 0.3)
@model
def dtk_nest(k): [k.tube([(math.cos(a) * 2.6, math.sin(a) * 2.6, 0.1 + 0.2 * (i % 3)), (math.cos(a + 0.5) * 2.7, math.sin(a + 0.5) * 2.7, 0.5 + 0.15 * (i % 3)), (math.cos(a + 1.0) * 2.5, math.sin(a + 1.0) * 2.5, 0.2)], 0.14, WOOD, n=5) for i, a in enumerate([j * 0.42 for j in range(15)])]; k.box((3.6, 3.6, 0.2), paint=STRAW, jitter=0.2); k.eggs(6, 1.1, P('#7a8a5e', top='#c0c894', smooth=True), s=(0.45, 0.6)); k.ribs(3.8, 1.6, 2.6, 1.3, rot=60); k.bones(8, 1.0, -3.6, -1.4, 0.4); k.pike(-3.8, 2.0, 2.4); [k.fern(x, y, 1.1, LEAF) for x, y in ((3.8, -1.6), (-3.8, 0.4))]
@model
def dtk_serpents(k):   # Tharon'ja's dais: two winged snakes of stone rearing over an altar
    k.dais(9, 7, 1.0, 0, 0.8, DKD, 3); k.box((3.0, 1.4, 1.0), (0, 1.2, 1.0), paint=DK); k.skull(0, 1.2, 2.0, 1.5, horns=True, eyes=ICEG)
    for s in (-1, 1): k.tube([(s * 2.6, 2.4, 0.8), (s * 3.6, 2.4, 2.2), (s * 2.8, 2.2, 3.8), (s * 3.2, 1.6, 5.2), (s * 2.6, 0.6, 5.6), (s * 2.3, -0.3, 5.1)], [0.55, 0.52, 0.46, 0.42, 0.48, 0.14], DK, n=8); [horn(k, [(s * 3.0, 2.2, 3.8), (s * (4.6 + 0.5 * i), 2.6, 5.4 - i * 1.1), (s * (5.6 + 0.2 * i), 2.6, 4.6 - i * 1.3)], 0.26, DKT) for i in range(3)]; k.ball(0.13, (s * 2.75, 0.3, 5.75), paint=FEL); k.brazier(s * 2.8, -1.8, GOLD, z=0.35)
    k.lamp(0, -0.5, 10, '#90ffb0')
@model
def gdk_snake(k):   # the altar of Sseratus: a great coiled cobra
    k.dais(6, 6, 0.6, p=GDD, n=2); k.tube([(math.cos(a) * (2.0 - i * 0.05), 0.4 + math.sin(a) * (2.0 - i * 0.05), 0.95 + i * 0.09) for i, a in enumerate([j * 0.55 for j in range(17)])], 0.42, GDS, n=7); k.tube([(1.2, 1.2, 1.9), (0.3, 1.2, 3.2), (0, 0.8, 4.6), (0, 0.1, 5.4), (0, -0.7, 5.2)], [0.42, 0.42, 0.4, 0.44, 0.15], GDS, n=8); k.ball(1.05, (0, 0.75, 4.3), scale=(1.2, 0.28, 1.2), paint=GDS, sub=2); [k.ball(0.13, (s * 0.26, -0.15, 5.6), paint=JADE) for s in (-1, 1)]; [k.brazier(s * 2.8, -2.2, GOLD, fire=JADE, fire2=GHOST, colour='#60ffa0', z=0.2) for s in (-1, 1)]; k.lamp(0, -1, 8, '#70f0a0')
@model
def gdk_colossus(k):   # the Drakkari Colossus: a kneeling giant of stone with mojo in its cracks
    k.dais(7, 6, 0.4, p=GDD); k.box((2.8, 1.9, 2.4), (0, 0.8, 1.9), paint=GDS, taper=1.25); [k.box((1.1, 1.8, 1.8), (s * 0.95, 0.2, 0.3), paint=GDD) for s in (-1, 1)]; [k.box((1.0, 1.1, 2.6), (s * 2.3, 0.4, 1.5), rot=(0, -8 * s, 0), paint=GDS) for s in (-1, 1)]; [k.box((1.2, 1.3, 1.0), (s * 2.5, -0.1, 0.4), paint=GDD) for s in (-1, 1)]; [k.ball(0.95, (s * 2.0, 0.7, 4.2), paint=GDD) for s in (-1, 1)]; face(k, 0, 0.1, 3.9, 0.85, GDS, GDD, JADE); k.dia(1.0, 0, -0.45, 2.4, JADE, 0.16); [k.box((0.12, 0.1, 1.3), (x, -0.28, 2.0), rot=(0, r, 0), paint=JADE) for x, r in ((-0.8, 25), (0.8, -30))]; k.lamp(0, -1, 8, '#70ffb0')
@model
def gdk_idol(k): face(k, 0, 0.8, 0, 1.5, GDS, GDD, JADE); k.rubble(9, 1.6, 3.6, GDD); k.box((1.6, 1.0, 0.8), (0, -1.2, 0), paint=GDD); k.ball(0.4, (0, -1.2, 0.95), scale=(1.6, 1, 0.6), paint=MEAT); [k.fern(x, y, 1.2, LEAF) for x, y in ((-2.8, 0.2), (2.9, -0.4), (2.0, 2.2))]; k.bones(7, 0.9, -2.4, -1.8, 0.4)
def tusker(k, x, y, s, p, d, rhino=False):
    k.ball(1.5 * s, (x, y + 0.8 * s, 2.3 * s), scale=(0.9, 1.35, 0.95), paint=p, sub=2); k.ball(0.95 * s, (x, y - 1.2 * s, 2.6 * s), scale=(0.9, 1.05, 1.0), paint=p, sub=2); [k.cyl(0.5 * s, 0.42 * s, 1.7 * s, (x + a * 0.8 * s, y + b * s, 0), n=7, paint=d) for a in (-1, 1) for b in (-0.3, 1.8)]
    if rhino: horn(k, [(x, y - 2.0 * s, 2.7 * s), (x, y - 2.6 * s, 3.4 * s), (x, y - 2.5 * s, 4.6 * s)], 0.42 * s, BONE); horn(k, [(x, y - 1.5 * s, 3.3 * s), (x, y - 1.7 * s, 4.1 * s)], 0.26 * s, BONE)
    else: k.tube([(x, y - 1.9 * s, 2.5 * s), (x, y - 2.5 * s, 1.5 * s), (x, y - 2.4 * s, 0.6 * s)], [0.4 * s, 0.28 * s, 0.18 * s], p, n=7); [horn(k, [(x + a * 0.5 * s, y - 1.9 * s, 2.2 * s), (x + a * 1.1 * s, y - 2.9 * s, 1.7 * s), (x + a * 0.6 * s, y - 3.7 * s, 2.5 * s)], 0.24 * s, BONE) for a in (-1, 1)]; k.ball(0.7 * s, (x, y - 0.7 * s, 3.6 * s), paint=d)
@model
def gdk_mammoth(k): k.dais(6, 7, 0.6, p=GDD, n=2); m = k.mark(); tusker(k, 0, 0.6, 1.05, GDS, GDD); k.group(m, (0, 0, 0.6)); [k.brazier(s * 2.8, -2.4, GOLD, fire=JADE, fire2=GHOST, colour='#60ffa0', z=0.2) for s in (-1, 1)]; [k.urn(s * 3.6, 1.8, 0.9, DKR) for s in (-1, 1)]; k.lamp(0, -1, 7, '#70f0a0')
@model
def gdk_rhino(k):   # Akali's chamber: his golden rhino over the ritual ring
    k.dais(10, 9, 0.9, 0, 0.6, GDD, 3); m = k.mark(); tusker(k, 0, 1.6, 1.15, GOLD, GDD, True); k.group(m, (0, 0, 0.9)); ring(k, 2.0, 0.93, 0.1, JADE, 0, -1.6); [face(k, s * 4.6, 2.0, 0, 1.1, GDS, GDD, JADE, rot=14 * -s) for s in (-1, 1)]; [k.brazier(s * 3.6, -2.0, GOLD, z=0.4) for s in (-1, 1)]; [drum(k, s * 5.2, -0.8, 0.7, 1.0, DKR) for s in (-1, 1)]; k.lamp(0, -1, 10, '#a0ffb0')

# ==== the Violet Hold: Dalaran's violet and white stone, gold bands, cells shut with light ====
VH = P('#6a5c86', top='#a294bc', blotch=0.3, var='#544a78'); VHD = P('#38304e', top='#584e74', blotch=0.3); VHC = P('#4a1e74', top='#7436a8', soft=True); VHS = P('#8a8698', top='#c4c0d0', blotch=0.3)
def vcell(k, x, y, g, rot=0, w=3.4, h=3.6): at(k, x, y, rot, lambda: ([k.box((0.7, 1.2, h), (s * (w / 2 + 0.3), 0, 0), paint=VHD, taper=0.85) for s in (-1, 1)], k.box((w + 1.8, 1.3, 0.6), (0, 0, h), paint=VH), k.box((w + 0.2, 0.2, 0.16), (0, -0.6, h - 0.1), paint=NXG), k.box((w, 0.2, h), (0, 0.4, 0), paint=BLACK), [k.box((0.1, 0.1, h), (-w / 2 + 0.3 + i * (w - 0.6) / 5, -0.35, 0), paint=g) for i in range(6)], k.dia(0.8, 0, -0.68, h + 0.3, g, 0.14)))
WV = lambda k: (k.wall(VH, VHD, 3.4), buttress(k, VHS, VHS), k.box((3.0, 0.1, 0.12), (0, -0.4, 2.6), paint=NXG))
reg('vlh', wall_a=WV, wall_b=lambda k: (WV(k), k.banner(0, -0.6, 3.0, 1.4, VHC, pole=NXG, mark=NXG)), wall_c=lambda k: (WV(k), k.box((2.2, 0.16, 2.3), (0, -0.4, 0.2), paint=BLACK), [k.box((0.08, 0.1, 2.3), (-0.85 + i * 0.42, -0.5, 0.2), paint=NXV) for i in range(5)], k.lamp(0, -1.2, 4, '#b080ff')), low=lambda k: (k.low(VHS, VHD, 0.7), [k.ball(0.2, (x, 0, 1.05), paint=NXG) for x in (-1.6, 0, 1.6)]), col=lambda k: (k.col(0, 0, 4.0, 0.5, VHS, VHD, n=8, band=NXG), orb(k, 0, 0, 5.0, 0.3, NXV)), torch=lambda k: (k.cyl(0.32, 0.2, 1.1, n=8, paint=VHD), orb(k, 0, 0, 1.5, 0.24, NXV), k.lamp(0, 0, 6, '#c090ff')),
    floor=lambda k: k.floor('check', F('#847a9a'), F('#6c6288')), floor2=lambda k: k.floor('diamond', F('#7a7094'), F('#564a7a')), floor3=lambda k: k.floor('runner', F('#847a9a', 0.1), F('#4a2070', 0.12), F('#c8a850')), rack=lambda k: k.rack(0, 0, VHD), crates=lambda k: (k.crate(0, 0), k.crate(1.0, 0.2, 0.75, rot=15)), rune=lambda k: (k.disc(1.2, (0, 0, 0.03), paint=VHD, n=14), ring(k, 1.0, 0.06, 0.07, NXV), star(k, 0.9, 0.06, 0.04, NXV, 6)), rubble=lambda k: k.rubble(6, 0.2, 1.2, VH), books=lambda k: k.shelf(0, 0, 1.8, 2.2, VHD))
@model
def vlh_desk(k): k.dais(7, 3.4, 0.3, 0, 0.8, VHD); k.box((5.0, 0.9, 1.15), (0, 0.4, 0.3), paint=VHS); k.box((5.3, 1.1, 0.14), (0, 0.4, 1.45), paint=NXG); [k.box((0.7, 0.5, 0.07), (x, 0.4, 1.6), rot=(0, 0, x * 9), paint=PAPER) for x in (-1.4, 0.2, 1.7)]; k.candles(-2.2, 0.4, 0.3, NXG, z=1.58); [k.rack(s * 4.6, 0.8, VHD, rot=-20 * s) for s in (-1, 1)]; k.shelf(0, 2.4, 3.6, 2.8, VHD); [k.banner(s * 2.9, 2.4, 4.0, 1.3, VHC, pole=NXG, mark=NXG) for s in (-1, 1)]
@model
def vlh_eye(k):   # the seal in the middle of the hold, under Dalaran's eye
    k.dais(11, 11, 0.6, p=VHD, n=2, round_=18); k.disc(4.4, (0, 0, 0.62), paint=F('#7a6e9c'), n=24); ring(k, 4.3, 0.66, 0.16, NXG); ring(k, 3.0, 0.66, 0.1, NXV); star(k, 4.2, 0.66, 0.08, NXG, 8); k.ball(0.95, (0, 0, 0.55), scale=(1.5, 0.9, 0.35), paint=NXV); [(k.cyl(0.4, 0.3, 1.8, (x, y, 0.3), n=8, paint=VHS), orb(k, x, y, 2.6, 0.3, NXV)) for x, y, _ in around(4, 4.9, 0.785)]; k.lamp(0, 0, 11, '#c090ff')
@model
def vlh_voidcell(k): vcell(k, 0, 1.4, NXV, w=5.0, h=4.2); k.ball(1.1, (0, 1.0, 2.0), scale=(1, 0.3, 1.2), paint=NXV, sub=2); [k.rock(0.3, (x, y, 0), paint=VHD) for x, y, _ in around(5, 1.8)]; ring(k, 1.8, 0.05, 0.1, NXV, 0, -1.4); star(k, 1.7, 0.05, 0.06, NXV, 7, 0, -1.4); [k.chain((s * 2.4, 0.8, 3.8), (s * 1.6, -0.8, 0.1)) for s in (-1, 1)]; k.lamp(0, -1, 8, '#a060ff')
@model
def vlh_rubble(k): k.arch(-1.0, 1.4, 4.0, 3.8, VH, VHD, 0.9); k.rubble(16, 0.8, 4.0, VH, (0.3, 0.7)); k.fallen(1.8, -1.4, 4.0, 0.5, VHS, 25); k.rock(1.6, (2.8, 1.6, 0), paint=VHD, scale=(1.2, 1, 0.9)); k.ball(0.4, (3.0, -1.6, 0.3), paint=NXV); k.lamp(3, -1.4, 5, '#b080ff')
@model
def vlh_watercell(k): vcell(k, 0, 1.6, NXB, w=5.0, h=4.0); k.pool(2.4, VHS, G('#4090e0', 0.4), 0, -1.2); [k.tube([(x, y - 1.2, 0.1), (x * 0.9, y * 0.9 - 1.2, 1.1), (x * 0.5, y * 0.5 - 1.2, 1.7)], [0.2, 0.14, 0.02], NXB, n=5) for x, y, _ in around(4, 0.8)]; k.lamp(0, -1, 7, '#70b0ff')
@model
def vlh_cells(k): [vcell(k, x, 1.6, g, w=2.6, h=3.2) for x, g in ((-4.0, NXV), (0, FEL), (4.0, NXB))]; k.box((0.9, 0.7, 0.2), (0, -1.0, 0), paint=NXG); k.bones(5, 0.7, -2.6, -1.0, 0.3); k.box((0.3, 0.7, 0.04), (1.8, -1.2, 0.02), rot=(0, 0, 40), paint=UKC_); k.lamp(0, -1, 7, '#b0a0ff')
UKC_ = P('#2a5a9a', top='#4a8ad0', soft=True)

# ==== Ulduar: the titans' bronze and grey, cut true, lit along its seams ====
TI = P('#6a6c74', top='#a4a6ac', blotch=0.3, var='#565a66'); TID = P('#383a44', top='#5a5c68', blotch=0.3); TIB = P('#7a5630', top='#c4925a', up=0.4, blotch=0.25); TIL = G('#70c8ff', 0.55, '#4a90c0'); TIY = G('#ffd060', 0.6); HL = P('#5e5a5c', top='#968e88', blotch=0.35, var='#4a4650'); HLD = P('#322f36', top='#54505a', blotch=0.3); BOLT = G('#a0d0ff', 0.8)
def titan(code, st, d, metal, g, col, fa, fb, fc):
    def w_(k): k.wall(st, d, 3.6, 0.8); [(k.box((0.7, 0.6, 3.9), (s * 1.65, -0.35, 0), paint=d, taper=0.8), k.box((0.12, 0.08, 2.6), (s * 1.6, -0.66, 0.6), paint=g)) for s in (-1, 1)]; k.box((2.7, 0.14, 0.3), (0, -0.44, 2.9), paint=metal)
    reg(code, wall_a=lambda k: (w_(k), k.box((1.5, 0.12, 1.7), (0, -0.42, 0.8), paint=d), k.dia(0.7, 0, -0.5, 1.65, metal, 0.12)), wall_b=lambda k: (w_(k), k.gear(0, -0.5, 1.6, 0.85, 0.16, metal, rot=(90, 0, 0)), k.ball(0.26, (0, -0.6, 1.6), paint=g)), wall_c=lambda k: (w_(k), [k.box((0.9 - 0.3 * abs(i - 1), 0.1, 0.12), (0, -0.44, 0.9 + i * 0.6), paint=g) for i in range(3)], k.box((0.1, 0.1, 1.6), (0, -0.44, 0.7), paint=g), k.lamp(0, -1.2, 4, col)),
        low=lambda k: (k.low(st, d, 0.7), k.box((3.6, 0.1, 0.1), (0, -0.33, 0.4), paint=metal)), col=lambda k: (k.box((1.6, 1.6, 0.7), paint=d), k.box((1.05, 1.05, 4.2), (0, 0, 0.6), paint=st, taper=0.82), [k.box((0.14, 0.06, 3.2), (0, s * 0.5, 1.0), rot=(s * 1.2, 0, 0), paint=g) for s in (-1, 1)], [k.box((1.2, 1.2, 0.2), (0, 0, z), paint=metal) for z in (1.3, 4.2)], k.box((1.6, 1.6, 0.5), (0, 0, 4.8), paint=d)),
        torch=lambda k: (k.box((0.7, 0.7, 0.9), paint=d, taper=0.7), k.box((0.6, 0.6, 0.12), (0, 0, 0.9), paint=metal), k.ball(0.3, (0, 0, 1.3), paint=g), k.lamp(0, 0, 6, col)), floor=lambda k: k.floor('plates', F(fa), F(fb)), floor2=lambda k: k.floor('round', F(fa), F(fb)), floor3=lambda k: k.floor('runner', F(fa, 0.1), F(fc, 0.12), F('#b08850')),
        rubble=lambda k: k.rubble(6, 0.2, 1.2, st), anvil=lambda k: (k.box((0.8, 0.6, 0.5), paint=d), k.box((1.2, 0.5, 0.35), (0, 0, 0.5), paint=metal)), stele=lambda k: slab(k, 0, 0, 1.0, 2.2, st, g), crystals=lambda k: k.cluster(0, 0, 0.9, G('#ff9a40', 0.45, '#c07030'), 5), gears=lambda k: (k.gear(0, 0, 0.14, 0.8, 0.2, metal), k.gear(1.0, 0.6, 0.14, 0.5, 0.18, d)), coil=lambda k: (k.cyl(0.5, 0.4, 0.6, n=8, paint=d), [k.cyl(0.34, 0.34, 0.12, (0, 0, 0.7 + i * 0.26), n=8, paint=metal) for i in range(4)], k.ball(0.32, (0, 0, 2.0), paint=g), k.lamp(0, 0, 4, col)))
titan('hos', TI, TID, TIB, TIL, '#80c8ff', '#767a84', '#50545e', '#3a5a7a'); titan('hol', HL, HLD, TIB, TIY, '#ffd880', '#706a6a', '#4a464c', '#7a5a34')
def keeper(k, x, y, h, p, d, g, weapon='hammer', rot=0, beard=True, plinth=1.0): k.statue(x, y, h, p, d, rot=rot, weapon=weapon, plinth=plinth, wide=1.25, beard=beard); k.dia(0.6, x, y - 1.05, plinth * 0.5, g, 0.1)
@model
def hos_orb(k): k.dais(8, 8, 0.6, p=TID, n=2, round_=12); ring(k, 3.2, 0.63, 0.14, TIL); [k.box((0.7, 0.7, 2.6), (x, y, 0.3), paint=TI, taper=0.6) for x, y, _ in around(4, 3.4, 0.785)]; orb(k, 0, 0, 2.7, 1.0, TIL, 3, TIB); k.cyl(1.2, 0.5, 1.0, (0, 0, 0.6), n=8, paint=TIB); k.lamp(0, 0, 9, '#80c8ff')
@model
def hos_keeper(k): keeper(k, 0, 0.8, 6.6, TI, TID, TIL, 'staff'); [k.brazier(s * 2.8, -0.8, TIB, fire=TIL, fire2=FROST, colour='#80c8ff') for s in (-1, 1)]; [slab(k, s * 4.2, 1.0, 1.4, 3.4, TI, TIL, rot=-10 * s) for s in (-1, 1)]
OCH = G('#ff9a40', 0.45, '#c07030')
@model
def hos_quarry(k): [k.crystal(x, y, h, r, OCH, l, q) for x, y, h, r, l, q in ((-2.6, 1.2, 3.6, 0.8, 10, 40), (-1.4, 1.8, 2.6, 0.6, 14, 120), (0.8, 1.6, 4.2, 0.9, 4, 0), (2.4, 1.0, 2.8, 0.7, 14, 250))]; k.rock(1.6, (0, 1.8, 0), paint=TID, scale=(2.2, 1, 0.6)); k.crate(-3.4, -1.4); k.crate(-2.5, -1.7, 0.7, rot=20); [k.box((0.5, 0.35, 0.3), (2.6 + i * 0.6, -1.5 + 0.2 * i, 0), rot=(0, 0, i * 30), paint=OCH) for i in range(3)]; k.rack(4.2, 0.2, WOOD_D, rot=-90, kind='mix'); k.lamp(0, 0, 8, '#ffb070')
@model
def hos_crystals(k): [k.crystal(x, y, 2.2 + (i * 5 % 4) * 0.7, 0.6, OCH if i % 3 else ICE, 16, r) for i, (x, y, r) in enumerate(around(9, 4.0, 0.2))]; k.rock(1.7, (0, 0.2, 0), paint=TID, scale=(1.3, 1.1, 0.5)); k.cluster(0, 0.2, 1.8, OCH, 7); k.lamp(0, 0, 9, '#ffa860')
@model
def hos_maiden(k):   # the Maiden of Grief: a hooded woman of stone bowed over a bier
    k.dais(7, 7, 0.6, p=TID, n=2, round_=12); k.statue(0, 1.6, 5.6, TI, TID, robe=True, hood=True, weapon=None, plinth=0.8); k.tomb(0, -1.2, TI, TID, z=0.6, gem=TIL); [k.candles(s * 2.4, -0.6, 1.4, TIB, z=0.3) for s in (-1, 1)]; ring(k, 3.0, 0.4, 0.1, G('#a080ff', 0.5)); k.lamp(0, 0, 8, '#a0b0ff')
@model
def hos_tribunal(k):   # three great faces of bronze that judge: Kaddrak, Marnak, Abedneum
    k.dais(10, 5, 0.8, 0, 1.4, TID, 2)
    for x, g in ((-3.4, FIRE2), (0, TIL), (3.4, NXV)): z = 1.0 if x else 1.6; k.box((2.4, 1.0, 3.6), (x, 2.2, z), paint=TIB, taper=0.88); k.box((2.6, 1.3, 0.5), (x, 2.0, z + 2.7), paint=TID); k.box((0.5, 0.6, 1.2), (x, 1.6, z + 1.5), paint=TI, taper=0.7); [k.box((0.55, 0.12, 0.24), (x + s * 0.6, 1.66, z + 2.35), paint=g) for s in (-1, 1)]; k.box((1.5, 0.2, 0.5), (x, 1.62, z + 0.75), paint=BLACK); k.box((1.8, 0.7, 1.4), (x, 1.7, z - 0.9), paint=TID, taper=1.15); k.lamp(x, 0, 6, '#ffd080' if g is FIRE2 else '#80c0ff')
    k.box((3.0, 1.2, 1.0), (0, -1.6, 0), paint=TI); k.box((2.4, 0.8, 0.08), (0, -1.6, 1.0), paint=TIL)
@model
def hos_forge(k):   # the Forge of Wills: a bowl of light under a great arch, pipes in from both sides
    k.dais(10, 7, 0.8, 0, 0.4, TID, 2); k.cyl(1.9, 2.5, 1.5, (0, 0.6, 0.8), n=12, paint=TIB); k.cyl(2.1, 2.1, 0.1, (0, 0.6, 2.25), n=12, paint=TIL); k.arch(0, 2.8, 6.4, 4.8, TI, TID, 1.0); k.gear(0, 2.2, 6.4, 1.4, 0.4, TIB, rot=(90, 0, 0)); [k.pipe([(s * 5.2, 1.6, 0.4), (s * 5.2, 1.6, 2.6), (s * 2.2, 0.9, 2.6), (s * 2.0, 0.8, 1.6)], 0.34, TIB, TID) for s in (-1, 1)]; [k.tank(s * 5.2, -1.4, 2.6, 0.7, TIB, TIL) for s in (-1, 1)]; k.lamp(0, -0.5, 12, '#80d0ff')
@model
def hol_guardian(k): [keeper(k, s * 3.2, 0.6, 6.0, HL, HLD, TIY, 'sword', rot=-14 * s, beard=False) for s in (-1, 1)]; k.dais(3.6, 4.0, 0.3, p=HLD); k.disc(1.2, (0, 0, 0.32), paint=TIY, n=6); k.lamp(0, 0, 8, '#ffd880')
@model
def hol_dial(k): k.dais(9, 9, 0.4, p=HLD, n=2, round_=16); k.disc(3.6, (0, 0, 0.42), paint=F('#8a7a62'), n=22); ring(k, 3.6, 0.46, 0.16, TIB); [k.box((0.2, 0.7, 0.06), (x, y, 0.42), rot=(0, 0, r + 90), paint=TIY) for x, y, r in around(12, 2.9)]; m = k.mark(); k.box((0.3, 3.0, 0.3), (0, 0.8, 0), paint=TIB); k.cyl(0.35, 0.0, 0.9, (0, 2.3, 0.15), rot=(-90, 0, 0), n=4, paint=TIB); k.group(m, (0, 0, 0.6), (0, 0, 35)); k.gear(0, 0, 0.6, 1.0, 0.4, TIB); [k.box((0.6, 0.6, 2.2), (x, y, 0.2), paint=HL, taper=0.6) for x, y, _ in around(4, 4.2, 0.785)]; k.lamp(0, 0, 8, '#ffd880')
@model
def hol_crucible(k):   # the slag pits: a great ladle tipped over a trough
    k.box((7.0, 2.4, 0.7), (0, -1.0, 0), paint=HLD); k.box((6.2, 1.6, 0.1), (0, -1.0, 0.68), paint=LAVA); [k.box((0.7, 0.8, 4.6), (s * 2.6, 1.6, 0), paint=HL, taper=0.8) for s in (-1, 1)]; k.box((6.2, 0.6, 0.6), (0, 1.6, 4.4), paint=TIB); m = k.mark(); k.cyl(1.0, 1.5, 2.0, n=12, paint=TIB); k.cyl(1.3, 1.3, 0.1, (0, 0, 1.92), n=12, paint=LAVA2); k.group(m, (0, 1.4, 2.2), (32, 0, 0)); k.tube([(0, 0.2, 3.0), (0, -0.5, 2.2), (0, -0.7, 0.7)], [0.4, 0.3, 0.26], LAVA2, n=6); [k.chain((s * 1.4, 1.6, 4.4), (s * 1.3, 1.4, 3.6)) for s in (-1, 1)]; k.lamp(0, -1, 11, '#ff8030')
@model
def hol_anvil(k):   # Volkhan's anvil, and golems unfinished
    k.dais(7, 6, 0.6, p=HLD, n=2); k.box((1.6, 1.3, 1.0), (0, 0.4, 0.6), paint=HLD); k.box((3.2, 1.4, 0.8), (0, 0.4, 1.6), paint=TIB); k.cyl(0.6, 0.05, 1.5, (1.6, 0.4, 2.0), rot=(0, 90, 0), n=6, paint=TIB); k.box((1.4, 0.4, 0.14), (-0.3, 0.4, 2.4), paint=LAVA2); k.box((0.3, 0.3, 2.4), (-1.6, -0.6, 0.9), rot=(0, 38, 0), paint=WOOD_D); k.box((1.3, 0.8, 0.8), (-0.4, -0.6, 2.6), rot=(0, 38, 0), paint=TID)
    for s in (-1, 1): k.box((1.2, 0.8, 1.2), (s * 4.0, 1.0, 1.1), paint=TIB, taper=1.2); [k.box((0.45, 0.5, 1.1), (s * 4.0 + q * 0.36, 1.0, 0), paint=TID) for q in (-1, 1)]; k.ball(0.32, (s * 4.0, 1.0, 2.6), paint=TIB) if s > 0 else k.ball(0.32, (s * 3.2, -0.6, 0.3), paint=TIB); k.dia(0.4, s * 4.0, 0.55, 1.8, LAVA2, 0.1)
    k.lamp(0, -0.6, 9, '#ffa050')
@model
def hol_watchers(k): [keeper(k, x, 1.4, 5.0, HL, HLD, TIY, w, plinth=0.9) for x, w in ((-3.8, 'sword'), (0, 'staff'), (3.8, 'axe'))]; carpet(k, 9.0, 1.4, P('#7a5a34', soft=True), TIB, 0, -1.4); [k.brazier(s * 1.9, 0.6, TIB) for s in (-1, 1)]
@model
def hol_storm(k):   # Ionar's height: rods that draw the lightning
    k.dais(8, 8, 0.5, p=HLD, n=2, round_=12); tops = []
    for x, y, r in around(5, 3.4, 0.31): k.cyl(0.6, 0.4, 0.8, (x, y, 0.3), n=8, paint=TID); k.cyl(0.18, 0.12, 4.0, (x, y, 1.0), n=6, paint=TIB); [k.cyl(0.36, 0.36, 0.12, (x, y, 1.6 + i * 0.5), n=8, paint=TIB) for i in range(4)]; k.ball(0.4, (x, y, 5.1), paint=BOLT); tops.append((x, y, 5.1))
    for a, b in ((0, 2), (2, 4), (1, 3)): A, B_ = Vector(tops[a]), Vector(tops[b]); k.tube([tuple(A.lerp(B_, i / 6) + Vector((k.u(-0.3, 0.3), k.u(-0.3, 0.3), k.u(-0.4, 0.4) if 0 < i < 6 else 0))) for i in range(7)], 0.06, BOLT, n=4)
    ring(k, 2.2, 0.53, 0.1, BOLT); k.lamp(0, 0, 10, '#a0c8ff')
@model
def hol_runes(k): k.dais(10, 10, 0.4, p=HLD, n=2, round_=16); ring(k, 4.2, 0.43, 0.14, TIY); ring(k, 2.0, 0.43, 0.1, TIL); star(k, 4.0, 0.43, 0.08, TIY, 8); [slab(k, x, y, 1.3, 3.0, HL, (TIY, TIL)[i % 2], rot=r + 90) for i, (x, y, r) in enumerate(around(8, 5.0, 0.39))]; k.lamp(0, 0, 9, '#ffe0a0')
@model
def hol_globe(k):   # the Terrestrial Watchtower's: Azeroth in bronze rings
    k.dais(9, 9, 0.6, p=HLD, n=2, round_=16); k.cyl(1.6, 0.8, 1.2, (0, 0, 0.6), n=10, paint=TIB); W_ = P('#24508a', top='#3e7ac0', smooth=True); L_ = P('#4a7a3a', top='#74a454', smooth=True); k.ball(2.0, (0, 0, 3.8), paint=W_, sub=3); [k.ball(q, (x, y, z), scale=(1.1, 1, 1), paint=L_, sub=2) for x, y, z, q in ((-0.9, -1.1, 4.4, 0.85), (1.1, -1.0, 3.7, 0.8), (0.0, -0.9, 5.0, 0.6), (0.4, 1.2, 4.2, 1.0), (-1.1, 0.8, 3.2, 0.7))]; [k.ball(0.8, (0, 0, 3.8 + s * 1.35), scale=(1, 1, 0.9), paint=SNOW, sub=2) for s in (-1, 1)]
    for t in (0.35, -0.5): k.tube([(math.cos(a) * 3.0, math.sin(a) * 3.0 * math.cos(t), 3.8 + math.sin(a) * 3.0 * math.sin(t)) for a in [i / 24 * 6.2832 for i in range(25)]], 0.14, TIB, n=4)
    [k.box((0.5, 0.5, 3.0), (x, y, 0.3), paint=HL, taper=0.6) for x, y, _ in around(4, 3.6, 0.785)]; k.lamp(0, -2, 9, '#a0c8ff')
@model
def hol_throne(k):   # Loken's: a titan's seat in a halo of stars
    k.dais(9, 7, 1.4, 0, 0.8, HLD, 4); k.throne(0, 1.8, TIB, HLD, P('#4a90a0', soft=True), 1.9, 5.0, z=1.4); k.tube([(math.cos(a) * 2.8, 2.9, 5.2 + math.sin(a) * 2.8) for a in [i / 28 * 6.2832 for i in range(29)]], 0.16, TIY, n=4); k.tube([(math.cos(a) * 2.3, 2.9, 5.2 + math.sin(a) * 2.3) for a in [i / 28 * 6.2832 for i in range(29)]], 0.07, BOLT, n=4); [k.ball(0.2, (math.cos(a) * 2.8, 2.8, 5.2 + math.sin(a) * 2.8), paint=BOLT) for a in (0.3, 1.0, 1.7, 2.6, 3.6)]
    [(k.box((1.0, 1.0, 3.4), (s * 3.8, 1.6, 0.4), paint=HL, taper=0.7), k.ball(0.45, (s * 3.8, 1.6, 4.1), paint=BOLT)) for s in (-1, 1)]; carpet(k, 2.0, 3.6, P('#3a7a8a', soft=True), TIB, 0, -3.6); k.lamp(0, -1, 12, '#ffe0a0')

# ==== Stratholme before it burned (its houses are Stratholme's own, dg_town.py) ====
SS = P('#76706a', top='#aaa296', blotch=0.35, var='#5e5a58'); SSD = P('#46424a', top='#66606a', blotch=0.3); PLA = P('#a89a82', top='#d0c4aa', blotch=0.3); SROOF = P('#38506e', top='#5a7898'); GREEN = P('#3e5e2e', top='#6a8e44', soft=True); BLU = P('#24468a', top='#3a68b8', soft=True)
def stall(k, x, y, c1, c2, rot=0):
    def f(): k.box((2.8, 1.2, 0.9), paint=WOOD); [k.cyl(0.08, 0.08, 2.6, (a * 1.35, b * 0.9, 0), n=5, paint=WOOD_D) for a in (-1, 1) for b in (-1, 1)]; [k.box((0.56, 2.3, 0.1), (-1.12 + i * 0.56, 0, 2.6 ), rot=(10, 0, 0), paint=c1 if i % 2 else c2) for i in range(5)]; [k.ball(0.17, (-1.0 + i * 0.33, -0.2 + 0.2 * (i % 2), 1.02), paint=(RED, GREEN, GOLD)[i % 3]) for i in range(7)]
    at(k, x, y, rot, f)
@model
def cul_fountain(k): k.fountain(3.4, SS, SSD, G('#4a80b0', 0.3), 2); k.statue(0, 0, 3.0, SS, SSD, plinth=0.2, z=2.2, weapon='sword'); [k.bench(s * 4.8, 0, 2.2, WOOD, rot=90) for s in (-1, 1)]; [k.lantern(x, y, 2.4, IRON) or k.cyl(0.08, 0.1, 2.4, (x, y, 0), n=6, paint=IRON) for x, y in ((-3.8, -3.0), (3.8, -3.0))]
@model
def cul_grain(k): [k.crate(x, y, s, rot=r, z=z) for x, y, s, r, z in ((-2.8, 0.8, 1.2, 5, 0), (-1.5, 1.0, 1.1, -8, 0), (-2.2, 0.9, 1.0, 14, 1.15), (2.6, 1.2, 1.2, 10, 0))]; SACK = P('#8a7650', top='#bca67a', soft=True); [k.ball(0.55, (x, y, 0.35 + z), scale=(1, 0.8, 0.9), paint=SACK) for x, y, z in ((0.2, 0.8, 0), (1.1, 0.9, 0), (0.65, 0.8, 0.7), (0.6, -0.6, 0))]; k.ball(0.8, (-0.6, -1.4, 0), scale=(1.5, 1, 0.35), paint=P('#a0a040', top='#c8d060')); k.box((2.4, 1.4, 0.2), (3.0, -1.0, 0.7), paint=WOOD); [k.cyl(0.6, 0.6, 0.14, (3.0 + s * 0.9, -1.75, 0.6), rot=(90, 0, 0), n=10, paint=WOOD_D) for s in (-1, 1)]; k.ball(0.24, (-0.6, -1.4, 0.6), paint=G('#90ff40', 0.35)); k.lamp(-0.6, -1.4, 3, '#a0ff60')
@model
def cul_cathedral(k):   # the front of the Light's house on Crusaders' Square
    k.box((9.0, 2.4, 5.4), (0, 2.6, 0), paint=SS); k.box((3.6, 2.8, 8.4), (0, 2.6, 0), paint=SS); k.cyl(2.4, 0.05, 3.6, (0, 2.6, 8.3), rot=(0, 0, 45), n=4, paint=SROOF); [k.box((5.0, 3.0, 0.3), (s * 3.2, 2.6, 5.2), rot=(0, 16 * s, 0), paint=SROOF) for s in (-1, 1)]; k.arch(0, 1.3, 2.4, 2.8, SSD, SSD, 0.5, pointed=True); k.box((2.2, 0.2, 2.9), (0, 1.2, 0), paint=WOOD_D); k.disc(1.1, (0, 1.14, 5.4), rot=(90, 0, 0), paint=G('#ffd080', 0.45), n=14); [window(k, SSD, G('#80a0ff', 0.4), s * 3.0, 1.36, 1.6, 1.1, 2.0) for s in (-1, 1)]; k.dais(5.0, 2.4, 0.5, 0, 0.2, SSD, 2); [k.col(s * 2.0, 0.6, 2.2, 0.24, SS, SSD) for s in (-1, 1)]; k.box((0.2, 0.2, 1.4), (0, 2.6, 11.7), paint=GOLD); k.box((0.9, 0.2, 0.2), (0, 2.6, 12.4), paint=GOLD); k.lamp(0, -1, 8, '#ffd090')
@model
def cul_market(k): stall(k, -3.2, 0.8, RED, PAPER, 8); stall(k, 0.4, 1.4, BLU, PAPER, -4); stall(k, 3.8, 0.6, GREEN, PAPER, -14); k.barrel(-1.4, -1.0); k.crate(2.2, -1.4, 0.7, rot=12); k.barrel(2.0, 1.8); k.box((1.6, 0.9, 0.1), (-0.4, -1.8, 0.0), rot=(0, 0, 20), paint=WOOD)
@model
def cul_festival(k):   # the festival lane's maypole, bunting and tables
    k.cyl(0.18, 0.12, 5.4, n=8, paint=PAPER); k.tube([(math.cos(a) * 0.6, math.sin(a) * 0.6, 5.0) for a in [i * 0.785 for i in range(9)]], 0.14, GREEN, n=5); [k.box((0.14, 0.05, 5.2), (math.cos(a) * 1.3, math.sin(a) * 1.3, 0.2), rot=(math.sin(a) * 28, -math.cos(a) * 28, 0), paint=(RED, BLU, GOLD)[i % 3]) for i, a in enumerate([j * 1.047 for j in range(6)])]; [k.table(s * 3.8, 0, 3.2, 1.2, WOOD, rot=90) for s in (-1, 1)]; [k.bench(s * 2.8, 0, 2.8, WOOD, rot=90) for s in (-1, 1)]; [k.cyl(0.12, 0.13, 0.26, (s * 3.8, y, 0.86), n=6, paint=BRASS) for s in (-1, 1) for y in (-1, 0.2, 1.1)]; k.barrel(-4.0, 2.4); k.barrel(-3.2, 2.6); [k.lantern(s * 2.0, 2.4, 2.6) or k.cyl(0.07, 0.09, 2.6, (s * 2.0, 2.4, 0), n=5, paint=IRON) for s in (-1, 1)]
@model
def cul_statue(k): k.dais(5, 5, 0.6, p=SSD, n=2, round_=10); k.statue(0, 0, 5.4, SS, SSD, robe=True, beard=True, weapon='staff', plinth=1.6, z=0.6); [k.bench(x, y, 1.8, SS, rot=r + 90) for x, y, r in around(4, 3.6, 0.785)]; [k.ball(0.5, (x, y, 0.4), paint=GREEN, sub=2) for x, y, _ in around(4, 3.2)]
@model
def cul_barricade(k): [k.crate(x, y, s, rot=r, z=z) for x, y, s, r, z in ((-3.0, 0.4, 1.2, 10, 0), (-1.8, 0.8, 1.1, -14, 0), (-2.4, 0.6, 0.9, 30, 1.15), (2.8, 0.6, 1.2, -10, 0))]; k.table(0.4, 0.4, 2.6, 1.2, WOOD, z=0); m = k.mark(); k.box((3.0, 0.14, 1.6), paint=WOOD); k.group(m, (0.6, -0.4, 0), (-18, 0, 6)); k.barrel(3.9, -0.4); k.barrel(1.6, 1.6, side=True, rot=30); [k.tube([(x, -0.2, 0), (x + 0.3, -1.4, 1.5)], [0.12, 0.02], WOOD_D, n=5) for x in (-3.6, -2.4, -1.2, 1.4, 2.6)]; k.flame(-4.2, 1.4, 0, 0.7); k.flame(4.4, 1.2, 0, 0.6); k.lamp(-4, 1, 7); k.lamp(4, 1, 6); k.bones(5, 0.7, 0, -1.8, 0.3)
@model
def cul_gate(k):   # the gate the Dreadlord waits at, fire behind it
    k.arch(0, 1.6, 5.0, 4.4, SS, SSD, 1.4); [k.box((2.4, 2.4, 6.2), (s * 4.2, 1.6, 0), paint=SS, taper=0.92) for s in (-1, 1)]; [k.cyl(2.0, 0.05, 2.6, (s * 4.2, 1.6, 6.1), rot=(0, 0, 45), n=4, paint=SROOF) for s in (-1, 1)]; k.box((4.8, 0.3, 4.0), (0, 2.4, 0), paint=G('#ff6a20', 0.4)); [k.box((0.14, 0.2, 2.0), (-1.8 + i * 0.9, 1.4, 3.2), paint=IRON) for i in range(5)]; [k.flame(x, y, 0, s) for x, y, s in ((-3.0, -0.4, 0.9), (3.4, -0.6, 0.7))]; k.banner(-4.2, 0.2, 4.4, 1.4, BLU, mark=GOLD, torn=True); k.banner(4.2, 0.2, 4.4, 1.4, BLU, mark=GOLD, torn=True); k.lamp(0, -0.5, 11, '#ff8a40')

# ==== the Argent Coliseum: pale stone and timber, white and gold, every people's colours round the ring ====
TC = P('#8a8478', top='#c0b8a8', blotch=0.3, var='#706a62'); TCD = P('#504a46', top='#76706a', blotch=0.3); TCW = P('#6a4a2e', top='#946a44', blotch=0.35); WHI = P('#c0bcae', top='#ece8da', soft=True, dark=0.7); ARG = G('#ffe080', 0.4, '#d0a040')
def sun(k, x, y, z, s, rot=0): m = k.mark(); k.cyl(0.4, 0.4, 0.12, (0, 0, 0), rot=(90, 0, 0), n=10, paint=GOLD); [k.group(a_(k, i), (0, 0, 0), (0, i * 45, 0)) for i in range(8)]; k.group(m, (x, y, z), (0, 0, rot), s)
def a_(k, i): m = k.mark(); k.cyl(0.13, 0.0, 0.5 if i % 2 else 0.8, (0, 0, 0.4), n=4, paint=GOLD); return m
def tourney(k, x, y, h, c, c2, rot=0): k.banner(x, y, h, 1.5, c, pole=TCW, mark=c2, rot=rot)
wc_ = lambda k: (k.wall(TC, TCD, 2.6), [k.box((0.4, 0.45, 3.0), (s * 1.8, -0.35, 0), paint=TCW) for s in (-1, 1)], k.box((4.0, 0.45, 0.3), (0, -0.35, 2.6), paint=TCW))
reg('toc', wall_a=wc_, wall_b=lambda k: (wc_(k), k.box((1.6, 0.08, 2.0), (0, -0.44, 0.5), paint=WHI), sun(k, 0, -0.55, 1.5, 0.75)), wall_c=lambda k: (wc_(k), k.box((1.5, 0.08, 2.0), (0, -0.44, 0.5), paint=BLU), shield(k, 0, -0.55, 1.5, 0.5, WHI, GOLD)), low=lambda k: (k.low(TC, TCD, 0.8), k.box((4.0, 0.2, 0.2), (0, 0, 1.0), paint=TCW)), col=lambda k: (k.col(0, 0, 3.8, 0.45, TC, TCD, n=8), k.box((0.9, 0.06, 1.8), (0, -0.62, 1.8), paint=WHI), sun(k, 0, -0.7, 2.7, 0.45)), torch=torch(IRON, GOLD, '#ffc070'),
    floor=lambda k: k.floor('plain', F('#8a7658', 0.16)), floor2=lambda k: k.floor('border', F('#8a7658', 0.14), F('#a89a80')), floor3=lambda k: k.floor('runner', F('#8a7658', 0.14), F('#d8d2c0', 0.12), F('#c89a3c')), lance=lambda k: (k.rack(0, 0, TCW), [k.cyl(0.07, 0.03, 3.4, (x, 0.2, 0), rot=(-6, 0, 0), n=5, paint=(RED, WHI, BLU)[i]) for i, x in enumerate((-0.5, 0, 0.5))]), hay=lambda k: (k.box((1.4, 0.8, 0.7), paint=STRAW), k.box((1.3, 0.8, 0.6), (0.2, 0.1, 0.7), rot=(0, 0, 14), paint=STRAW)), dummy=lambda k: (k.cyl(0.14, 0.12, 1.9, n=6, paint=TCW), k.box((1.5, 0.16, 0.16), (0, 0, 1.4), paint=TCW), k.ball(0.42, (0, 0, 1.3), scale=(1, 0.8, 1.3), paint=STRAW), k.ball(0.26, (0, 0, 2.05), paint=STRAW), shield(k, 0.6, -0.2, 1.3, 0.35, RED, WHI)), barrels=lambda k: (k.barrel(0, 0), k.barrel(0.9, 0.2)), stands=lambda k: [k.box((3.6, 0.7, 0.45 * (i + 1)), (0, -0.7 + i * 0.7, 0), paint=TCW) for i in range(3)])
@model
def toc_gate(k): k.arch(0, 1.4, 4.4, 4.2, TC, TCD, 1.2); [k.cyl(1.3, 1.1, 5.4, (s * 3.8, 1.6, 0), n=10, paint=TC) for s in (-1, 1)]; [k.cyl(1.5, 0.05, 2.0, (s * 3.8, 1.6, 5.4), n=10, paint=BLU) for s in (-1, 1)]; [k.box((0.16, 0.2, 2.0), (-1.6 + i * 0.64, 1.3, 2.6), paint=IRON) for i in range(6)]; sun(k, 0, 0.6, 5.2, 1.4); [k.banner(s * 3.8, 0.1, 4.4, 1.4, WHI, pole=TCW, mark=GOLD) for s in (-1, 1)]; k.lamp(0, -1, 7, '#ffd090')
@model
def toc_star(k):   # the star laid in the middle of the sand
    k.dais(12, 12, 0.16, p=TCD, round_=20); k.disc(5.4, (0, 0, 0.18), paint=F('#a08c68'), n=26); ring(k, 5.2, 0.2, 0.18, GOLD); [k.group(sm(k, i), (0, 0, 0.22), (0, 0, i * 45)) for i in range(8)]; k.disc(1.2, (0, 0, 0.27), paint=ARG, n=14); [k.brazier(x, y, GOLD) for x, y, _ in around(4, 5.5, 0.785)]
def sm(k, i): m = k.mark(); L = 4.6 if i % 2 == 0 else 3.0; k.box((0.9, 0.9, 0.05), (0, L * 0.35, 0), rot=(0, 0, 45), paint=WHI if i % 2 else GOLD); k.box((0.36, L - 1.2, 0.05), (0, L * 0.5 + 0.4, 0), paint=GOLD if i % 2 == 0 else WHI); return m
@model
def toc_lists(k):   # a tilt rail and lances
    k.box((9.0, 0.16, 0.9), (0, 0, 0.7), paint=WHI); [k.box((1.0, 0.18, 0.9), (-4.0 + i * 2.0, 0, 0.7), paint=RED if i % 2 else BLU) for i in range(5)]; [k.cyl(0.12, 0.1, 1.9, (-4.5 + i * 2.25, 0, 0), n=6, paint=TCW) for i in range(5)]; [(k.cyl(0.08, 0.02, 4.2, (x, 2.2, 0), rot=(0, 5 * s, 0), n=6, paint=c)) for x, c, s in ((-2.0, RED, -1), (-1.4, WHI, 0), (-0.8, BLU, 1))]; k.box((2.6, 0.4, 0.9), (-1.4, 2.4, 0), paint=TCW); tourney(k, 4.6, 2.0, 4.6, RED, GOLD); tourney(k, -4.8, 2.0, 4.6, BLU, GOLD)
@model
def toc_racks(k): [k.rack(x, 1.8, TCW, w=2.4) for x in (-3.0, 0, 3.0)]; [shield(k, x, -1.4, 0.8, 0.7, c, GOLD) or k.box((0.2, 0.2, 1.0), (x, -1.2, 0), paint=TCW) for x, c in ((-3.0, RED), (-1.0, BLU), (1.0, GREEN), (3.0, WHI))]; k.crate(4.8, 0.2); tourney(k, -5.0, 0.8, 4.4, WHI, GOLD)
@model
def toc_shrine(k): k.dais(6, 5, 0.6, 0, 0.6, TC, 2); k.box((2.6, 1.0, 1.0), (0, 1.2, 0.6), paint=TC); k.box((2.7, 0.6, 0.04), (0, 1.2, 1.6), paint=WHI); k.box((0.4, 0.3, 3.2), (0, 2.6, 0.6), paint=GOLD); sun(k, 0, 2.4, 4.4, 1.5); k.ball(0.35, (0, 1.2, 2.0), paint=ARG); [k.candles(s * 1.8, 0.4, 1.3, GOLD, z=0.6) for s in (-1, 1)]; [k.bench(s * 1.7, -1.8, 2.4, TCW) for s in (-1, 1)]; k.lamp(0, 0, 9, '#ffe0a0')
@model
def toc_stand(k):   # the Highlord's box
    k.box((8.0, 3.0, 2.2), (0, 1.6, 0), paint=TC); k.box((8.2, 0.3, 0.9), (0, 0.1, 2.2), paint=TCW); [k.box((1.3, 0.1, 1.5), (x, 0.0, 1.3), paint=c) for x, c in ((-3.0, BLU), (-1.5, WHI), (0, GOLD), (1.5, WHI), (3.0, RED))]; k.throne(0, 2.0, GOLD, TCD, BLU, 1.0, 2.8, z=2.2); [k.cyl(0.14, 0.12, 3.6, (s * 3.8, y, 2.0), n=6, paint=TCW) for s in (-1, 1) for y in (0.3, 2.9)]; m = k.mark(); k.box((8.6, 3.6, 0.16), paint=WHI); k.group(m, (0, 1.6, 5.7), (8, 0, 0)); [k.box((1.0, 0.08, 0.5), (-3.8 + i * 1.08, -0.2, 5.1), paint=(BLU, WHI)[i % 2]) for i in range(8)]; [k.brazier(s * 3.2, -1.4, GOLD) for s in (-1, 1)]

# ==== Icecrown: saronite, black-green and hard-edged, spiked; the Scourge's blue light, frost over all ====
SA = P('#36424a', top='#66787e', up=0.35, blotch=0.35, var='#2a3640'); SAD = P('#1c2228', top='#38424a', blotch=0.3); SAS = P('#4a5a62', top='#8aa0a8', up=0.45); SOUL = G('#70e0ff', 0.6, '#3aa0c8'); SOULV = G('#a070ff', 0.6); PLAG = G('#a0f040', 0.45)
def jag(k, x, y, h, p=SAS, lean=0.3, rot=0, r=0.3): at(k, x, y, rot, lambda: (horn(k, [(0, 0, 0), (0, -lean * h * 0.4, h * 0.4), (0, -lean * h * 0.2, h * 0.75), (0, -lean * h * 0.7, h)], r, p, 5), horn(k, [(0, -lean * h * 0.3, h * 0.3), (0, -lean * h * 0.9, h * 0.42)], r * 0.6, p, 4)))
def saron(code, st, d, g, col, fa, fb, fc, frost=False):
    def w_(k): k.wall(st, d, 3.6, 0.8); [(k.box((0.6, 0.6, 3.8), (s * 1.7, -0.35, 0), paint=d, taper=0.75), jag(k, s * 1.7, -0.5, 4.6, SAS, 0.16)) for s in (-1, 1)]; k.box((2.8, 0.14, 0.24), (0, -0.45, 2.8), paint=SAS); frost and k.rock(0.7, (0.8, -0.7, 0), paint=SNOW, scale=(1.8, 0.7, 0.35), sink=0.1)
    reg(code, wall_a=lambda k: (w_(k), k.box((1.8, 0.12, 1.5), (0, -0.44, 0.8), paint=d), [k.box((0.08, 0.14, 1.5), (x, -0.5, 0.8), paint=SAS) for x in (-0.5, 0, 0.5)]), wall_b=lambda k: (w_(k), k.skull(0, -0.6, 1.4, 1.7, p=SAS, eyes=g), k.lamp(0, -1.2, 4, col)), wall_c=lambda k: (w_(k), k.banner(0, -0.7, 3.0, 1.3, P('#1c2c44', top='#2e4a6e', soft=True), pole=SAS, mark=g, torn=True)),
        low=lambda k: (k.low(st, d, 0.7), [jag(k, x, 0, 1.5, SAS, 0.2, r=0.16) for x in (-1.3, 0, 1.3)]), col=lambda k: (k.box((1.6, 1.6, 0.7), paint=d), k.box((0.95, 0.95, 4.2), (0, 0, 0.6), paint=st, taper=0.72), [jag(k, x * 0.5, y * 0.5, 5.4, SAS, -0.12, r + 90, 0.24) for x, y, r in around(4, 1.0, 0.785)], k.dia(0.6, 0, -0.5, 2.6, g, 0.14)), torch=lambda k: ([jag(k, x * 0.3, y * 0.3, 1.5, SAS, 0.25, r + 90, 0.13) for x, y, r in around(3, 1.0, 0.5)], k.ball(0.26, (0, 0, 1.3), paint=g), k.lamp(0, 0, 6, col)),
        floor=lambda k: k.floor('plates', F(fa), F(fb)), floor2=lambda k: k.floor('border', F(fa), F(fb)), floor3=lambda k: k.floor('runner', F(fa, 0.1), F(fc, 0.12), F('#6a8090')), bones=lambda k: k.bones(7, 0.9, h=0.35), jags=lambda k: [jag(k, x, y, h, SAS, 0.25, r) for x, y, h, r in ((0, 0, 2.6, 0), (0.8, 0.3, 1.8, 30), (-0.6, 0.3, 1.5, -30))], cage=lambda k: k.cage(0, 0, 1.8, 1.8, 2.2, SAS), chain=lambda k: (k.cyl(0.24, 0.2, 1.4, n=6, paint=SAD), k.chain((0, 0, 1.3), (1.2, -0.6, 0.1), SAS)), souls=lambda k: (k.tank(0, 0, 2.4, 0.7, SAS, g), k.lamp(0, 0, 4, col)), ice=lambda k: k.cluster(0, 0, 0.9, ICE, 5, ICEG), drift=lambda k: k.rock(1.0, (0, 0, 0), paint=SNOW, scale=(1.4, 1, 0.35), sink=0.2), rack=lambda k: k.rack(0, 0, SAD))
saron('fos', SA, SAD, SOULV, '#a080ff', '#46545e', '#2e3a44', '#2a2050'); saron('hor', P('#465c70', top='#86a4ba', up=0.35, blotch=0.35, var='#34465c'), P('#202c3a', top='#40546a', blotch=0.3), SOUL, '#80d8ff', '#566e84', '#3a4c60', '#20406a', True)
def spirit(k, x, y, z, s, g=SOUL): k.tube([(x, y, z), (x + 0.2 * s, y, z + 0.5 * s), (x - 0.1 * s, y - 0.1, z + 1.0 * s), (x, y - 0.1, z + 1.3 * s)], [0.03, 0.2 * s, 0.3 * s, 0.22 * s], g, n=6); k.ball(0.24 * s, (x, y - 0.12, z + 1.5 * s), paint=g)
@model
def fos_gate(k): k.arch(0, 1.6, 4.6, 4.4, SA, SAD, 1.2, pointed=True); [jag(k, s * (3.0 + i * 0.9), 1.4 - i * 0.4, 7.0 - i * 1.6, SAS, 0.2, r=0.5) for s in (-1, 1) for i in range(3)]; k.skull(0, 0.8, 5.6, 2.6, p=SAS, eyes=SOULV, horns=True); [k.brazier(s * 3.0, -1.2, SAS, fire=SOULV, fire2=SOUL, colour='#a080ff') for s in (-1, 1)]; k.lamp(0, -1, 7, '#a080ff')
@model
def fos_lanterns(k): [(k.cyl(0.4, 0.25, 0.4, (x, y, 0), n=6, paint=SAD), k.tube([(x, y, 0.2), (x, y, 3.0), (x + 0.5, y, 3.6), (x + 1.0, y, 3.3)], 0.14, SAS, n=5), k.chain((x + 1.0, y, 3.3), (x + 1.0, y, 2.7), SAS), k.cyl(0.42, 0.42, 0.9, (x + 1.0, y, 1.8), n=6, paint=SOULV), k.cyl(0.5, 0.5, 0.12, (x + 1.0, y, 1.7), n=6, paint=SAS), k.cyl(0.5, 0.1, 0.4, (x + 1.0, y, 2.7), n=6, paint=SAS), k.lamp(x + 1, y, 6, '#a080ff')) for x, y in ((-4.0, 0.8), (-0.6, 1.8), (2.6, 0.4))]; [k.tomb(x, -1.6, SA, SAD, open_=True, rot=r) for x, r in ((-1.8, 14), (2.0, -10))]; k.bones(6, 0.9, 0, -2.4, 0.3)
@model
def fos_grinder(k):   # the soul grinder: two spiked wheels turning over a pit of spirits
    k.dais(8, 7, 0.5, p=SAD, n=2); k.disc(2.4, (0, -1.0, 0.53), paint=SOULV, n=14); [k.box((1.0, 3.2, 3.6), (s * 3.2, 0.2, 0.4), paint=SA, taper=0.8) for s in (-1, 1)]; [k.cyl(0.95, 0.95, 5.4, (-2.7, y, z), rot=(0, 90, 0), n=10, paint=SAS) for y, z in ((-0.9, 2.6), (1.3, 2.6))]
    [k.cyl(0.18, 0.0, 0.6, (-2.2 + i * 0.74, y + math.cos(a) * 0.9, 2.6 + math.sin(a) * 0.9), rot=(math.degrees(a) - 90, 0, 0), n=4, paint=SAD) for y in (-0.9, 1.3) for i in range(7) for a in (i * 0.9, i * 0.9 + 3.14)]; k.box((5.6, 3.4, 0.9), (0, 0.2, 4.2), paint=SAD, taper=1.25); [spirit(k, x, y, z, 1.0, SOULV) for x, y, z in ((-1.2, 0, 5.0), (0.6, 0.6, 5.2), (0.4, -2.4, 0.5))]; k.lamp(0, -1, 10, '#a070ff')
@model
def fos_well(k):   # Bronjahm's: a well of souls swirling
    k.dais(8, 8, 0.7, p=SAD, n=2, round_=12); k.cyl(2.4, 2.1, 0.8, (0, 0, 0.7), n=14, paint=SA); k.disc(2.0, (0, 0, 1.52), paint=SOULV, n=14); k.tube([(math.cos(a) * (1.8 - i * 0.07), math.sin(a) * (1.8 - i * 0.07), 1.6 + i * 0.2) for i, a in enumerate([j * 0.6 for j in range(22)])], [0.2 - i * 0.007 for i in range(22)], SOUL, n=5); [jag(k, x, y, 4.6, SAS, 0.3, r + 90 + 180, 0.42) for x, y, r in around(6, 3.3)]; k.lamp(0, 0, 10, '#a080ff')
@model
def fos_forge(k): k.box((4.4, 2.6, 3.0), (0, 1.8, 0), paint=SAD, taper=0.8); k.box((2.2, 0.5, 1.5), (0, 0.55, 0.6), paint=SOUL); k.box((2.8, 0.9, 0.5), (0, 0.4, 0.1), paint=SAS); [jag(k, s * 2.4, 1.4, 5.4, SAS, 0.2, r=0.4) for s in (-1, 1)]; k.box((1.4, 0.6, 0.9), (-2.4, -1.4, 0), paint=SAS); k.box((1.6, 0.3, 0.12), (-2.4, -1.4, 0.9), paint=SOUL); k.rack(3.4, -0.4, SAD, rot=-60); spirit(k, 0, 0.2, 2.2, 1.2); k.lamp(0, -0.6, 9, '#80d8ff')
@model
def fos_mirrors(k):   # the Devourer's door: faces drowning in the wall
    k.box((10.0, 1.6, 6.4), (0, 2.8, 0), paint=SAD); FC = P('#6a8a96', top='#a8c8d0', smooth=True)
    for x, z, s in ((-3.4, 1.4, 1.0), (0, 2.4, 1.6), (3.4, 1.4, 1.0)): k.ball(1.1 * s, (x, 2.0, z + s), scale=(0.85, 0.4, 1.15), paint=FC, sub=2); [k.ball(0.2 * s, (x + q * 0.38 * s, 1.58, z + 1.2 * s), scale=(1.2, 0.5, 0.6), paint=SOULV) for q in (-1, 1)]; k.ball(0.32 * s, (x, 1.6, z + 0.45 * s), scale=(0.9, 0.5, 1.3), paint=BLACK); k.tube([(x + math.cos(a) * 1.15 * s, 1.9, z + s + math.sin(a) * 1.5 * s) for a in [i * 0.5236 for i in range(13)]], 0.16 * s, SAS, n=5)
    [jag(k, s * 5.0, 2.0, 8.0, SAS, 0.2, r=0.55) for s in (-1, 1)]; k.dais(8, 3, 0.4, 0, 0.2, SA, 1); [k.brazier(s * 4.2, -1.0, SAS, fire=SOULV, fire2=SOUL, colour='#a080ff') for s in (-1, 1)]; k.lamp(0, 0, 10, '#b080ff')
# ---- the Pit: open snow and black rock, ore and slaves' gear ----
PR = P('#4a5662', top='#7e8e9c', blotch=0.45, var='#3a4450', freq=0.6)
reg('pos', rock_a=lambda k: (k.heap(PR, 2.4, 3.4), k.rock(1.4, (0, 0, 2.0), paint=SNOW, scale=(1.3, 1.2, 0.5))), rock_b=lambda k: (k.heap(PR, 2.3, 2.7, 6), k.cluster(0.8, -1.9, 0.9, ICE, 5)), rock_c=lambda k: (k.heap(SAD, 2.4, 3.0), k.cluster(-0.5, -1.9, 0.9, P('#3a5a4e', top='#7ab09a', up=0.4), 5)), floor=lambda k: k.floor('plain', F('#94a4b2', 0.2)), torch=lambda k: (k.tube([(0, 0, 0), (0, 0, 2.2)], 0.12, SAS, n=5), k.cyl(0.14, 0.36, 0.34, (0, 0, 2.1), n=6, paint=SAS), k.ball(0.22, (0, 0, 2.55), paint=SOUL), k.lamp(0, 0, 6, '#80d8ff')),
    drift=lambda k: k.rock(1.0, (0, 0, 0), paint=SNOW, scale=(1.4, 1, 0.35), sink=0.2), ore=lambda k: k.cluster(0, 0, 0.9, P('#3a5a4e', top='#7ab09a', up=0.4), 5), ice=lambda k: k.cluster(0, 0, 0.9, ICE, 5, ICEG), bones=lambda k: k.bones(7, 0.9, h=0.35), jags=lambda k: [jag(k, x, y, h, SAS, 0.25, r) for x, y, h, r in ((0, 0, 2.6, 0), (0.8, 0.3, 1.8, 30))], tools=lambda k: (k.crate(0, 0, 0.8), k.box((0.1, 0.1, 1.4), (0.7, 0, 0), rot=(0, 18, 0), paint=WOOD), k.tube([(0.7, 0, 1.35), (1.15, 0, 1.45), (1.6, 0, 1.2)], [0.03, 0.07, 0.02], IRON, n=5)))
ORE = P('#3a5a4e', top='#7ab09a', up=0.4)
@model
def pos_gate(k): [jag(k, s * (2.6 + i * 1.1), 1.2 - i * 0.3, 6.4 - i * 1.3, SAS, 0.2, r=0.5) for s in (-1, 1) for i in range(3)]; k.tube([(-2.6, 1.2, 5.0), (0, 1.2, 6.0), (2.6, 1.2, 5.0)], [0.3, 0.36, 0.3], SAS, n=6); k.skull(0, 0.9, 5.4, 1.7, p=SAS, eyes=SOUL); [k.chain((x, 1.2, 5.6), (x, 1.0, 3.6), SAS) for x in (-1.2, 1.2)]; [k.cage(x, 1.0, 1.0, 1.0, 1.3, SAS, z=2.3) for x in (-1.2, 1.2)]; k.rock(1.2, (-4.4, -0.6, 0), paint=SNOW, scale=(1.5, 1, 0.4)); k.lamp(0, -1, 8, '#80d8ff')
@model
def pos_diggings(k): k.rock(2.2, (0, 1.6, 0), paint=PR, scale=(1.7, 1, 0.8)); k.cluster(-0.8, 0.4, 1.4, ORE, 7); k.cluster(1.8, 0.6, 1.0, ORE, 5); [k.box((0.12, 0.12, 1.7), (x, -1.0, 0), rot=(0, r, 0), paint=WOOD) for x, r in ((-2.8, 14), (2.8, -12))]; [k.tube([(x - 0.5, -1.0, 1.5), (x, -1.0, 1.75), (x + 0.5, -1.0, 1.5)], [0.02, 0.07, 0.02], IRON, n=5) for x in (-2.4, 2.45)]; k.cyl(0.3, 0.25, 1.4, (0, -1.6, 0), n=6, paint=SAD); [k.chain((0, -1.6, 1.3), (s * 1.6, -2.4, 0.1), SAS) for s in (-1, 1)]; k.crate(3.8, -0.2, 0.8)
@model
def pos_cart(k):
    [k.box((9.0, 0.14, 0.12), (0, y - 0.6, 0.1), paint=IRON) for y in (-0.6, 0.6)]; [k.box((0.3, 2.0, 0.1), (-4 + i * 1.0, -0.6, 0), paint=WOOD_D) for i in range(9)]
    for x in (-1.9, 1.5): k.box((2.2, 1.5, 1.0), (x, -0.6, 0.6), paint=SAD, taper=1.18); [k.cyl(0.36, 0.36, 0.14, (x + a * 0.7, -0.6 + b * 0.68, 0.45), rot=(90, 0, 0), n=10, paint=IRON) for a in (-1, 1) for b in (-1, 1)]; m = k.mark(); k.cluster(0, 0, 0.7, ORE, 6); k.group(m, (x, -0.6, 1.4))
    k.cluster(-3.6, 1.8, 1.3, ORE, 6); k.rock(1.4, (2.6, 2.0, 0), paint=PR); k.cluster(3.2, 1.6, 1.0, ORE, 5)
@model
def pos_saronite(k): [k.crystal(x, y, h, r, ORE, l, q) for x, y, h, r, l, q in ((0, 0.8, 5.2, 1.0, 4, 0), (-1.8, 0.6, 3.6, 0.8, 14, 160), (1.8, 0.4, 4.0, 0.8, 12, 20), (-0.6, -1.0, 2.4, 0.6, 18, 250), (3.2, 1.2, 2.2, 0.6, 20, 30), (-3.4, 1.0, 2.6, 0.6, 18, 150))]; k.rock(1.8, (0, 0.8, 0), paint=PR, scale=(1.8, 1.1, 0.4)); k.dia(0.5, 0, -0.1, 2.4, PLAG, 0.1); k.lamp(0, -1, 7, '#90e0b0')
@model
def pos_forge(k):   # Garfrost's: a frozen anvil and a trough of cold fire
    k.dais(7, 5, 0.4, p=SAD, n=1); k.box((1.6, 1.2, 0.9), (0, 0, 0.4), paint=SAD); k.box((3.4, 1.4, 0.8), (0, 0, 1.3), paint=SAS); k.cyl(0.6, 0.05, 1.4, (1.7, 0, 1.7), rot=(0, 90, 0), n=6, paint=SAS); k.box((1.6, 0.4, 0.14), (-0.2, 0, 2.1), paint=SOUL); k.box((2.4, 1.8, 1.8), (-4.0, 1.4, 0), paint=PR, taper=0.8); k.box((1.4, 0.4, 0.9), (-4.0, 0.5, 0.4), paint=SOUL); k.cluster(3.8, 1.2, 1.2, ORE, 6); k.crystal(2.8, 2.2, 3.0, 0.7, ICE, 8); m = k.mark(); k.box((0.3, 0.3, 2.8), paint=WOOD_D); k.box((1.5, 0.9, 0.9), (0, 0, 2.6), paint=SAS); k.group(m, (-1.6, -1.4, 0.4), (0, -16, 0)); k.lamp(-1, -0.6, 9, '#80d8ff')
@model
def pos_cauldron(k): k.cauldron(0, 0.4, 1.7, PLAG, SAS, fire=False); [jag(k, x, y + 0.4, 2.6, SAS, -0.2, r + 90, 0.26) for x, y, r in around(4, 1.9, 0.785)]; k.table(3.4, 0.6, 2.0, 1.1, SAD, rot=80); [k.cyl(0.13, 0.05, 0.4, (3.4 + q * 0.2, 0.2 + q * 0.6, 0.88), n=6, paint=c) for q, c in ((-0.6, PLAG), (0.3, SOUL), (1.0, G('#ff80c0', 0.4)))]; k.ball(0.9, (-3.2, 1.0, 0), scale=(1.3, 1, 0.5), paint=MEAT); k.bones(8, 0.9, -3.0, -0.6, 0.5); k.disc(1.2, (1.0, -2.0, 0.04), paint=PLAG, n=10); k.lamp(0, 0, 7, '#b0ff60')
@model
def pos_icicles(k):
    k.tube([(-3.8, 0.6, 0), (-3.4, 0.6, 3.4), (-1.6, 0.6, 5.2), (1.6, 0.6, 5.2), (3.4, 0.6, 3.4), (3.8, 0.6, 0)], [1.3, 1.1, 0.95, 0.95, 1.1, 1.3], PR, n=7); [k.cyl(0.26 + 0.1 * (i % 2), 0.0, 1.4 + (i * 3 % 4) * 0.35, (-2.3 + i * 0.66, 0.4, 4.7), rot=(180, 0, 0), n=5, paint=ICE) for i in range(8)]; k.cluster(-3.0, -0.8, 1.1, ICE, 6, ICEG); k.crystal(2.6, -1.2, 1.4, 0.36, ICE, 24, 40); k.rock(1.3, (0, 0.6, 5.4), paint=SNOW, scale=(2.2, 1, 0.4)); k.lamp(0, -0.6, 6, '#a0d8ff')
@model
def pos_throne(k):   # the ledge under the Citadel's own door
    k.dais(11, 6, 1.0, 0, 1.0, SA, 3); k.arch(0, 3.0, 4.4, 5.0, SAD, SAD, 1.2, pointed=True); k.box((4.2, 0.3, 5.0), (0, 3.4, 0.8), paint=SOUL); [jag(k, s * (3.2 + i * 1.2), 2.8 - i * 0.6, 8.0 - i * 1.8, SAS, 0.22, r=0.6) for s in (-1, 1) for i in range(3)]; k.skull(0, 2.2, 6.6, 2.4, p=SAS, eyes=SOUL, horns=True); [k.brazier(s * 2.8, -0.6, SAS, fire=SOUL, fire2=FROST, colour='#80d8ff', z=0.7) for s in (-1, 1)]; k.lamp(0, 0, 11, '#80d8ff')
# ---- the Halls of Reflection ----
HR = P('#465c70', top='#86a4ba', up=0.35, blotch=0.35, var='#34465c'); HRD = P('#202c3a', top='#40546a', blotch=0.3)
@model
def hor_altar(k):   # where the runeblade hangs, turning
    k.dais(9, 9, 1.2, p=HRD, n=4, round_=14); k.cyl(1.1, 0.7, 1.0, (0, 0, 1.2), n=8, paint=SAS); k.box((0.42, 0.14, 3.0), (0, 0, 3.0), paint=SOUL, taper=1.5); k.cyl(0.32, 0.0, 0.7, (0, 0, 3.0), rot=(180, 0, 0), n=4, paint=SOUL); k.box((1.7, 0.3, 0.36), (0, 0, 6.0), paint=SAS); [horn(k, [(s * 0.7, 0, 6.2), (s * 1.3, 0, 6.3), (s * 1.4, 0, 6.9)], 0.16, SAS) for s in (-1, 1)]; k.skull(0, -0.1, 5.95, 0.8, p=SAS, eyes=SOUL); k.cyl(0.11, 0.11, 1.0, (0, 0, 6.3), n=6, paint=SAD); ring(k, 2.4, 1.0, 0.1, SOUL); [jag(k, x, y, 3.8, SAS, 0.25, r + 270, 0.36) for x, y, r in around(6, 4.4, 0.52)]; k.lamp(0, 0, 11, '#80e0ff')
@model
def hor_fountain(k): k.fountain(3.0, HR, HRD, SOUL, 2); k.skull(0, 0, 2.6, 1.9, p=SAS, eyes=SOUL, horns=True); [spirit(k, x, y, 0.6, 0.9) for x, y, _ in around(3, 2.0, 0.6)]; [k.cluster(x, y, 0.7, ICE, 4) for x, y in ((-3.6, 1.0), (3.5, -0.8))]; k.lamp(0, 0, 9, '#80e0ff')
@model
def hor_statues(k): [k.statue(x, 1.2, 5.0, HR, HRD, weapon=w, plinth=1.0, hood=h, robe=h) for x, w, h in ((-3.6, 'sword', False), (0, 'staff', True), (3.6, 'axe', False))]; [k.dia(0.5, x, 0.1, 0.5, SOUL, 0.1) for x in (-3.6, 0, 3.6)]; [k.brazier(s * 1.8, -0.6, SAS, fire=SOUL, fire2=FROST, colour='#80d8ff') for s in (-1, 1)]; k.rock(0.9, (3.0, -1.4, 0), paint=SNOW, scale=(1.6, 1, 0.35))
@model
def hor_mirror(k): k.box((3.6, 0.5, 5.4), (0, 1.6, 0.4), paint=SAS); k.box((3.0, 0.14, 4.6), (0, 1.3, 0.8), paint=G('#a8dcf4', 0.4)); [jag(k, s * 2.0, 1.5, 7.0, SAS, 0.12, r=0.42) for s in (-1, 1)]; k.skull(0, 1.2, 5.8, 1.6, p=SAS, eyes=SOUL); k.dais(5, 3, 0.4, 0, 1.2, HRD, 1); [k.candles(s * 2.6, -0.4, 1.4, SAS, fire=SOUL) for s in (-1, 1)]; k.lamp(0, -0.5, 8, '#a0e0ff')
@model
def hor_icewall(k): [k.crystal(-4.2 + i * 1.05, 1.0 + 0.4 * (i % 2), 4.4 + (i * 5 % 4) * 0.6, 0.95, ICE, 5, i * 70) for i in range(9)]; [k.crystal(x, -0.4, 1.8, 0.45, ICEG, 22, 270) for x in (-3.4, -1.0, 1.6, 3.6)]; k.rock(1.6, (0, 0.4, 0), paint=SNOW, scale=(3.0, 1, 0.35)); k.bones(6, 0.8, 0.8, -1.8, 0.4); k.lamp(0, -0.6, 7, '#a0dcff')
@model
def hor_ledge(k):   # the ledge at the end of the run, an airship's gangway let down to it
    k.rock(2.6, (0, 1.6, 0), paint=PR, scale=(1.9, 1, 0.4)); k.rock(2.0, (0, 1.6, 0.8), paint=SNOW, scale=(2.0, 1, 0.3)); m = k.mark(); k.box((1.8, 6.0, 0.18), paint=WOOD); [k.box((1.9, 0.14, 0.08), (0, -2.6 + i * 0.75, 0.18), paint=WOOD_D) for i in range(8)]; [k.box((0.12, 6.0, 0.12), (s * 0.95, 0, 0.9), paint=ROPE) for s in (-1, 1)]; [k.cyl(0.07, 0.07, 0.9, (s * 0.95, -2.8 + i * 1.4, 0), n=5, paint=WOOD_D) for s in (-1, 1) for i in range(5)]; k.group(m, (0, 2.0, 2.0), (18, 0, 0)); [k.cluster(x, y, 0.9, ICE, 5) for x, y in ((-4.0, 0.6), (4.0, 0.4))]; k.banner(3.0, 2.0, 5.0, 1.4, BLU, mark=GOLD); k.lamp(0, 0, 7, '#a0d8ff')
