# Karazhan, Gruul's Lair and Magtheridon's Lair. As dg_raids.py; the rooms are in scripts/wow-maps/outland/dungeons.txt.
# Karazhan (kz): blue-violet blocks, navy pillars banded in gold, tall windows of orange leaded glass, green carpets, teal swags,
# gold chandeliers; busts, benches, bookshelves; higher up chequered marble, brass and arcane light.
# Gruul's (grl): red-brown rock grown through with great thorns of stone, ogre huts of hide and tusk, the bones of dragons.
# Magtheridon's (mag): black iron and green-lit stone, warding cubes, chains as thick as a man.
from dungeonkit import *
from dg_halls import reg, F
from dg_outland import ring, around, at, horn, star

KW = P('#4a4668', top='#7a74a0', blotch=0.35, var='#5a4c5c', freq=0.8); KD = P('#2c2a48', top='#4c4a74', blotch=0.3); NAVY = P('#1c2c50', top='#38588c', blotch=0.25, up=0.3); GILT = P('#94681c', top='#f0b848', up=0.4); PANE = G('#ff8420', 0.75, '#e06010'); PANEB = G('#58d8f0', 0.7, '#2898c0')
TEAL = P('#164a50', top='#2c8888', dark=0.65, blotch=0.25); GREEN = F('#0c7050', 0.12); TRIM_ = F('#c8963c'); CRIM = P('#6a0e18', top='#b42430', dark=0.6, blotch=0.2); MARB = P('#a8a4c8', top='#ece8fc', smooth=True, blotch=0.2); KWOOD = P('#4a2e22', top='#7a5038', blotch=0.35, var='#38221c'); LINEN = P('#a4a4c0', top='#e4e4f4', dark=0.8, soft=True); FLAME = G('#ffc850', 0.95); ARCV = G('#b468ff', 0.8); ARCB = G('#60a8ff', 0.8); HAY = P('#8a7030', top='#c8a850', blotch=0.5, freq=3, soft=True)
def kwall(k): k.wall(KW, NAVY, 3.6); k.box((4.05, 0.85, 0.12), (0, 0, 3.3), paint=GILT)
def pane(k, x, y, z, w, h, g=PANE, f=KD):   # a tall arched window: leading in curves over the light
    k.box((w + 0.4, 0.2, h * 0.72 + 0.2), (x, y, z - 0.2), paint=f); k.cyl(w / 2 + 0.2, w / 2 + 0.2, 0.2, (x, y + 0.1, z + h * 0.72), rot=(90, 0, 0), n=14, paint=f); k.box((w, 0.2, h * 0.72), (x, y - 0.06, z), paint=g); k.cyl(w / 2, w / 2, 0.2, (x, y + 0.04, z + h * 0.72), rot=(90, 0, 0), n=14, paint=g)
    Y = y - 0.18; k.tube([(x, Y, z), (x, Y, z + h * 0.72 + w / 2)], 0.05, IRON, n=4); [k.tube([(x + s * w / 2, Y, z + h * a), (x + s * w * 0.1, Y, z + h * (a + 0.12)), (x + s * w / 2, Y, z + h * (a + 0.26))], 0.045, IRON, n=4) for s in (-1, 1) for a in (0.0, 0.3, 0.58)]; k.dia(w * 0.3, x, Y, z + h * 0.45, IRON, 0.06)
def swag(k, x0, x1, y, z, drop, p=TEAL):   # a cloth caught up at both ends
    for i in range(5): d = 0.5 + 0.13 * i; k.tube([(x0 + (x1 - x0) * t, y - 0.05 * i, z - drop * d * (1 - (2 * t - 1) ** 2) - 0.05 * i) for t in (0, 0.17, 0.33, 0.5, 0.67, 0.83, 1)], 0.13, p, n=5)
    [k.box((0.3, 0.2, drop * 1.3), (x, y, z - drop * 1.3), paint=p, taper=0.6) for x in (x0, x1)]
def pillar(k, x, y, h=5.0, r=0.5): k.box((r * 3, r * 3, 0.5), (x, y, 0), paint=KD); k.cyl(r * 1.25, r * 1.25, 0.3, (x, y, 0.5), n=10, paint=GILT); k.cyl(r, r * 0.92, h - 1.3, (x, y, 0.8), n=10, paint=NAVY); [k.cyl(r * 1.14, r * 1.14, 0.16, (x, y, 0.8 + (h - 1.3) * t), n=10, paint=GILT) for t in (0.3, 0.94)]; k.cyl(r * 1.0, r * 1.5, 0.5, (x, y, h - 0.5), n=10, paint=GILT)
def bust(k, x, y, s=1.0, rot=0):
    m = k.mark(); k.cyl(0.3, 0.34, 0.12, n=8, paint=KWOOD); k.cyl(0.2, 0.26, 0.95, (0, 0, 0.12), n=8, paint=KWOOD); k.box((0.6, 0.5, 0.1), (0, 0, 1.07), paint=GILT); k.ball(0.3, (0, 0, 1.38), scale=(1.1, 0.6, 0.7), paint=MARB); k.cyl(0.1, 0.09, 0.2, (0, 0, 1.5), n=7, paint=MARB); k.ball(0.18, (0, -0.02, 1.84), scale=(0.9, 1, 1.15), paint=MARB); k.group(m, (x, y, 0), (0, 0, rot), s)
def chandelier(k, x, y, z, r=1.1): k.chain((x, y, z + 1.6), (x, y, z + 0.4), GILT, 0.06); ring(k, r, z, 0.14, GILT, x, y, 14); ring(k, r * 0.55, z - 0.35, 0.11, GILT, x, y, 10); [(k.tube([(x, y, z + 0.5), (x + a, y + b, z)], 0.045, GILT, n=4), k.cyl(0.06, 0.06, 0.26, (x + a, y + b, z + 0.08), n=5, paint=WAX), k.flame(x + a, y + b, z + 0.34, 0.24, FLAME)) for a, b, _ in around(8, r)]
def carpet(k, w, d, x=0, y=0, p=None, t=None): k.rug(w, d, p or GREEN, t or TRIM_, x, y)

reg('kz',
    wall_a=lambda k: (kwall(k), pane(k, 0, -0.4, 0.9, 1.5, 2.3), [k.cyl(0.3, 0.27, 3.2, (x, -0.35, 0.3), n=8, paint=NAVY) for x in (-1.75, 1.75)]),
    wall_b=lambda k: (kwall(k), swag(k, -1.8, 1.8, -0.5, 3.3, 0.8), k.box((1.5, 0.14, 1.7), (0, -0.4, 0.9), paint=GILT), k.box((1.2, 0.2, 1.4), (0, -0.42, 1.05), paint=KD), k.ball(0.26, (0, -0.5, 1.85), scale=(0.9, 0.3, 1.1), paint=MARB), k.ball(0.45, (0, -0.48, 1.2), scale=(1, 0.2, 0.7), paint=CRIM)),
    wall_c=lambda k: (kwall(k), k.shelf(-0.95, -0.55, 1.75, 2.8, KWOOD), k.shelf(0.95, -0.55, 1.75, 2.8, KWOOD)),
    low=lambda k: (k.low(KW, NAVY, 0.7), [k.cyl(0.12, 0.09, 0.3, (x, 0, 0.88), n=6, paint=GILT) for x in (-1.5, 0, 1.5)]),
    col=lambda k: pillar(k, 0, 0, 4.4, 0.55),
    torch=lambda k: (k.cyl(0.35, 0.28, 0.14, n=8, paint=GILT), k.cyl(0.07, 0.06, 1.8, n=6, paint=GILT), [k.tube([(0, 0, 1.4), (s * 0.35, 0, 1.45), (s * 0.4, 0, 1.75)], 0.05, GILT, n=5) for s in (-1, 1)], [(k.cyl(0.06, 0.06, 0.24, (x, 0, z), n=5, paint=WAX), k.flame(x, 0, z + 0.24, 0.26, FLAME)) for x, z in ((-0.4, 1.75), (0, 1.85), (0.4, 1.75))], k.lamp(0, 0, 6, '#ffb860')),
    floor=lambda k: k.floor('slabs', F('#6c6a94'), F('#4c4a72')), floor3=lambda k: k.floor('runner', F('#6c6a94', 0.1), F('#0c7050', 0.12), F('#c8963c')), floor2=lambda k: k.floor('check', F('#c4c0dc', 0.12), F('#26263c', 0.12)),
    bust=lambda k: bust(k, 0, 0, 1.1),
    chairs=lambda k: (k.table(0, 0, 1.6, 1.0, KWOOD), k.box((1.7, 1.1, 0.06), (0, 0, 0.85), paint=LINEN), [k.chair(x, y, KWOOD, r) for x, y, r in ((-1.2, 0, 90), (1.2, 0, -90))], k.candles(0, 0, 0.5, GILT, 3, lamp=False, z=0.9)),
    feast=lambda k: (k.table(0, 0, 3.0, 1.1, KWOOD), k.box((3.2, 1.3, 0.08), (0, 0, 0.84), paint=LINEN), [k.box((3.2, 0.06, 0.5), (0, s * 0.65, 0.38), paint=LINEN) for s in (-1, 1)], [k.cyl(0.24, 0.3, 0.06, (x, 0, 0.92), n=9, paint=GILT) for x in (-1, 0, 1)], k.ball(0.26, (0, 0, 1.05), scale=(1.4, 1, 0.8), paint=MEAT), [k.ball(0.1, (x, 0.1, 1.04), paint=CRIM) for x in (-1.05, -0.9, 1.0)], [k.cyl(0.05, 0.08, 0.2, (x, y, 0.92), n=6, paint=GILT) for x, y in ((-0.5, 0.4), (0.5, -0.4), (1.3, 0.35), (-1.3, -0.35))]),
    pew=lambda k: (k.box((2.6, 0.45, 0.12), (0, 0, 0.45), paint=KWOOD), [k.box((0.3, 0.4, 0.45), (x, 0, 0), paint=KWOOD, taper=1.2) for x in (-0.95, 0.95)]),
    books=lambda k: (k.shelf(0, 0.1, 2.2, 2.6, KWOOD), [k.box((0.5, 0.36, 0.12), (0.5 + 0.03 * i, -0.75, 0.12 * i), rot=(0, 0, 14 * i), paint=P(BOOKS[i], dark=0.7)) for i in range(4)]),
    hay=lambda k: (k.box((1.5, 0.9, 0.7), paint=HAY, jitter=0.07), k.box((1.1, 0.7, 0.6), (0.1, 0.1, 0.7), rot=(0, 0, 18), paint=HAY, jitter=0.07)),
    barrel=lambda k: (k.barrel(-0.45, 0, KWOOD), k.barrel(0.45, 0.15, KWOOD), k.crate(0.1, -0.7, 0.6, KWOOD, rot=20)),
    web=lambda k: (k.web((-1.2, 0.4, 2.6), (1.2, 0.4, 2.2), (-0.9, 0.4, 0), 5), k.web((1.2, 0.4, 2.2), (-1.2, 0.4, 2.6), (1.1, 0.2, 0.1), 5), k.cocoon(0.3, 0.1, 1.3, r=0.32), [k.box((0.16, 0.16, 2.7), (x, 0.4, 0), paint=KWOOD) for x in (-1.2, 1.2)]),
    orb=lambda k: (k.cyl(0.5, 0.36, 0.3, n=8, paint=KD), k.cyl(0.14, 0.2, 0.7, (0, 0, 0.3), n=8, paint=GILT), k.cyl(0.2, 0.4, 0.14, (0, 0, 1.0), n=8, paint=GILT), k.ball(0.34, (0, 0, 1.46), paint=ARCV, sub=2)),
    crystal=lambda k: (k.crystal(0, 0, 2.2, 0.45, ARCV, 6), k.crystal(0.6, -0.2, 1.3, 0.3, ARCB, 16, 40), k.crystal(-0.5, 0.15, 1.5, 0.32, ARCV, 14, 200)),
    shard=lambda k: [k.box((0.8, 0.8, 0.14), (x, y, z), rot=(a, b, c), paint=p) for x, y, z, a, b, c, p in ((0, 0, 0.1, 0, 0, 10, MARB), (0.7, 0.3, 0.7, 24, 10, 40, KD), (-0.5, 0.4, 1.3, -20, 24, 70, MARB), (0.2, -0.3, 1.9, 30, -20, 15, KD))])

@model
def kz_ballroom(k):   # the Grand Ballroom: a floor worked in gold on navy, chandeliers over it, busts and swags at the wall
    k.box((8.0, 5.6, 0.12), (0, 0, 0), paint=F('#1c2844', 0.15)); [k.box((w, d, 0.05), (x, y, 0.12), paint=TRIM_) for w, d, x, y in ((7.8, 0.16, 0, 2.6), (7.8, 0.16, 0, -2.6), (0.16, 5.2, 3.8, 0), (0.16, 5.2, -3.8, 0))]; ring(k, 2.0, 0.16, 0.13, TRIM_, n=28); ring(k, 1.0, 0.16, 0.1, TRIM_, n=20); star(k, 2.0, 0.17, 0.08, TRIM_, 8)
    [k.tube([(s * 2.2, q * 0.4, 0.16), (s * 3.0, q * 1.4, 0.16), (s * 3.5, q * 0.7, 0.16), (s * 3.1, q * 2.2, 0.16), (s * 2.0, q * 2.3, 0.16)], 0.08, TRIM_, n=4) for s in (-1, 1) for q in (-1, 1)]
    [pillar(k, s * 4.6, 3.2, 5.2, 0.45) for s in (-1, 1)]; swag(k, -4.6, 0, 3.0, 4.8, 1.0); swag(k, 0, 4.6, 3.0, 4.8, 1.0); [bust(k, x, 3.3, 1.2) for x in (-2.3, 0, 2.3)]; k.lamp(0, 0, 11, '#ffc070'); [k.candles(s * 4.6, -2.8, 2.0, GILT, 5, lamp=False) for s in (-1, 1)]
@model
def kz_banquet(k):   # the Banquet Hall: the long table laid for a party that's never got up, Moroes's window behind it
    [pane(k, x, 3.4, 1.0, 1.9, 3.6) for x in (-2.8, 0, 2.8)]; k.box((8.8, 0.8, 0.9), (0, 3.7, 0), paint=KW); k.table(0, 0, 6.4, 1.7, KWOOD); k.box((6.7, 2.0, 0.08), (0, 0, 0.84), paint=LINEN); [k.box((6.7, 0.07, 0.6), (0, s, 0.3), paint=LINEN) for s in (-1, 1)]
    [k.cyl(0.36, 0.42, 0.07, (x, 0, 0.92), n=10, paint=GILT) for x in (-2.4, -0.8, 0.8, 2.4)]; k.ball(0.42, (-0.8, 0, 1.12), scale=(1.4, 1, 0.75), paint=MEAT); k.ball(0.3, (2.4, 0, 1.08), scale=(1.5, 0.8, 0.8), paint=MEAT); [k.ball(0.13, (-2.4 + a * 0.2, b * 0.2, 1.05), paint=(CRIM, GILT)[i % 2]) for i, (a, b, _) in enumerate(around(5, 1))]; k.cyl(0.3, 0.1, 0.5, (0.8, 0, 0.98), n=9, paint=CRIM); [k.candles(x, 0, 0.7, GILT, 3, lamp=False, z=0.92) for x in (-1.6, 1.6)]
    [k.chair(x, s * 1.6, KWOOD, 0 if s > 0 else 180) for x in (-2.4, -0.8, 0.8, 2.4) for s in (-1, 1)]; k.lamp(0, 0, 10, '#ffb060')
@model
def kz_stalls(k):   # the Livery Stables: timber stalls, a loft, hay to the knee, a saddle on the rail
    k.box((8.4, 0.7, 3.4), (0, 3.2, 0), paint=KW); [(k.box((0.3, 0.3, 3.6), (x, 0.2, 0), paint=KWOOD), k.box((0.24, 2.8, 1.5), (x, 1.7, 0), paint=KWOOD)) for x in (-4, -1.35, 1.35, 4)]; k.box((8.6, 0.35, 0.35), (0, 0.2, 3.4), paint=KWOOD); k.box((8.4, 2.8, 0.16), (0, 1.9, 3.5), paint=KWOOD); [k.box((1.3, 1.0, 0.8), (x, 2.0, 3.66), paint=HAY, jitter=0.08) for x in (-3, -1.4, 2.4)]
    [k.box((2.2, 2.4, 0.3), (x, 1.7, 0), paint=HAY, jitter=0.12) for x in (-2.7, 0, 2.7)]; [k.box((2.4, 0.14, 0.2), (x, 0.2, z), paint=KWOOD) for x in (-2.7, 2.7) for z in (0.6, 1.2)]; k.ball(0.5, (-2.7, 0.15, 1.45), scale=(0.8, 1.0, 0.5), paint=CRIM); k.box((1.8, 0.7, 0.6), (0, -1.4, 0), paint=KWOOD); k.box((1.6, 0.5, 0.05), (0, -1.4, 0.6), paint=P('#2c4c6c', top='#6c98b8')); k.barrel(-3.4, -1.4, KWOOD); k.barrel(-2.6, -1.7, KWOOD, 0.8); k.box((1.2, 0.8, 0.7), (3.2, -1.4, 0), rot=(0, 0, 16), paint=HAY, jitter=0.07); k.lantern(1.35, 0, 2.6); k.lantern(-1.35, 0, 2.6)
@model
def kz_scullery(k):   # the servants' hall: a hearth gone cold and blue, pots, everything webbed over
    k.box((5.0, 1.6, 3.0), (0, 3.0, 0), paint=KW); k.box((5.4, 1.9, 0.36), (0, 3.0, 3.0), paint=KD); k.box((2.8, 1.2, 1.9), (0, 2.4, 0), paint=BLACK); k.box((2.4, 1.2, 1.6), (0, 3.2, 3.3), paint=KW, taper=0.7); [k.flame(x, 2.0, 0.2, s, PANEB) for x, s in ((-0.6, 0.8), (0, 1.1), (0.6, 0.7))]; k.cauldron(0, 0.6, 1.1, P('#3c5020', top='#6c8838'), IRON, False)
    k.table(-3.0, 0.4, 2.0, 1.0, KWOOD, rot=80); k.shelf(3.6, 2.6, 2.0, 2.6, KWOOD, rot=-10, books=False); k.barrel(3.4, 0.6, KWOOD); k.barrel(3.0, -0.4, KWOOD, 0.85); [k.cyl(0.24, 0.18, 0.24, (-3.0 + x, 0.4 + y, 0.86), n=8, paint=BRASS) for x, y in ((0.1, -0.5), (-0.1, 0.3))]; k.web((-4.4, 2.8, 3.8), (-2.4, 2.6, 3.4), (-3.9, 2.0, 0.8), 6); k.web((4.6, 2.8, 3.9), (2.6, 2.4, 3.6), (4.4, 1.4, 1.0), 6); k.cocoon(-3.9, 1.8, 1.7, r=0.42, lean=8); k.eggs(6, 0.6, WEB, 1.8, -1.0); k.lamp(0, 1, 9, '#70b8ff')
@model
def kz_shrine(k):   # the Guest Chambers' end: the Maiden's round dais under a window, stone lions, her carpet
    k.cyl(3.4, 3.6, 0.3, (0, 0.8, 0), n=20, paint=NAVY); k.cyl(3.0, 3.0, 0.14, (0, 0.8, 0.3), n=20, paint=MARB); ring(k, 2.6, 0.46, 0.13, GILT, 0, 0.8); star(k, 2.4, 0.46, 0.08, TRIM_, 6, 0, 0.8); [pane(k, x, 4.0, 1.2, w, h) for x, w, h in ((-2.6, 1.3, 2.8), (0, 1.9, 3.8), (2.6, 1.3, 2.8))]; k.box((8.0, 0.8, 1.1), (0, 4.2, 0), paint=KW)
    for s in (-1, 1): k.box((1.0, 1.9, 0.6), (s * 3.9, -0.6, 0), paint=KD); k.ball(0.55, (s * 3.9, -0.2, 1.05), scale=(0.75, 1.2, 0.75), paint=MARB); k.ball(0.46, (s * 3.9, -0.95, 1.6), paint=MARB); k.ball(0.32, (s * 3.9, -1.25, 1.65), scale=(0.8, 0.9, 0.9), paint=MARB); [k.cyl(0.13, 0.11, 0.7, (s * 3.9 + q * 0.24, -1.2, 0.6), n=6, paint=MARB) for q in (-1, 1)]
    carpet(k, 2.0, 2.4, 0, -3.0); k.candles(-3.6, 1.8, 1.9, GILT, 5); k.candles(3.6, 1.8, 1.9, GILT, 5); k.lamp(0, 1, 9, '#ffb060')
@model
def kz_stage(k):   # the Opera: the stage, its red curtain half drawn, the organ's pipes beside it
    k.box((8.0, 3.2, 1.0), (0, 2.6, 0), paint=KWOOD); k.box((8.2, 0.2, 0.3), (0, 1.0, 0.8), paint=GILT); [k.box((0.8, 0.9, 5.4), (s * 3.7, 2.2, 0), paint=NAVY) for s in (-1, 1)]; k.box((8.6, 1.0, 0.9), (0, 2.2, 5.2), paint=NAVY); k.box((8.7, 1.1, 0.14), (0, 2.2, 5.1), paint=GILT)
    k.box((6.6, 0.2, 4.2), (0, 3.9, 1.0), paint=P('#4c0a14', top='#7c1420')); [k.box((0.46, 0.3 + 0.12 * (i % 2), 4.1), (s * (3.1 - 0.4 * i), 2.3 - 0.05 * (i % 2), 1.0), paint=CRIM) for s in (-1, 1) for i in range(4)]; swag(k, -3.3, 0, 2.0, 5.0, 0.9, CRIM); swag(k, 0, 3.3, 2.0, 5.0, 0.9, CRIM); k.box((6.6, 0.12, 0.3), (0, 3.7, 1.0), paint=GILT)
    for i in range(5): h = 2.0 + 0.7 * i; k.cyl(0.3, 0.3, h, (-5.9 + 0.42 * i, 2.8 - 0.1 * i, 0.9), n=6, paint=BRASS); k.cyl(0.2, 0.2, 0.05, (-5.9 + 0.42 * i, 2.8 - 0.1 * i, 0.9 + h), n=6, paint=BLACK)
    k.box((2.5, 1.0, 1.1), (-5.0, 2.4, 0), paint=KWOOD); k.box((1.8, 0.4, 0.1), (-5.0, 1.8, 0.8), paint=MARB); [k.box((1.0, 0.1, 1.5 - 0.3 * i), (1.4 + 0.7 * i, 3.4, 1.0), paint=P(c, dark=0.8), taper=0.5) for i, c in enumerate(('#3c6c34', '#2c5428'))]; [(k.cyl(0.12, 0.2, 0.16, (x, 1.15, 1.0), n=7, paint=GILT), k.flame(x, 1.15, 1.14, 0.3, FLAME)) for x in (-2.4, -0.8, 0.8, 2.4)]; k.lamp(0, 0.5, 11, '#ffb070')
@model
def kz_backstage(k):   # behind the scenes: flats of a painted wood and a house, a rack of costumes, ropes, a dressing table
    for x, r, c in ((-3.0, 14, '#2c5c30'), (-1.0, -6, '#3c7038')): m = k.mark(); k.box((1.8, 0.12, 3.2), (0, 0, 0), paint=KWOOD); [k.ball(0.8, (a, -0.1, z), scale=(1, 0.12, 0.9), paint=P(c, dark=0.75, blotch=0.4)) for a, z in ((-0.4, 2.5), (0.4, 2.7), (0, 3.3))]; k.box((0.4, 0.14, 1.8), (0, -0.08, 0), paint=WOOD); k.group(m, (x, 2.6, 0), (0, 0, r))
    k.box((2.4, 0.14, 2.2), (1.7, 2.9, 0), paint=P('#94744c', dark=0.8)); k.box((2.9, 0.16, 1.1), (1.7, 2.88, 2.2), paint=CRIM, taper=0.2); k.box((0.7, 0.18, 1.3), (1.7, 2.84, 0), paint=KWOOD); [k.tube([(x, 0.3, 0), (x, 0.3, 2.0)], 0.06, KWOOD, n=5) for x in (2.4, 4.6)]; k.box((2.4, 0.1, 0.1), (3.5, 0.3, 2.0), paint=KWOOD); [k.box((0.34, 0.5, 1.3), (2.7 + 0.38 * i, 0.3, 0.6), paint=P(c, top=d, dark=0.7), taper=0.5) for i, (c, d) in enumerate((('#7a1c24', '#b83c40'), ('#24508c', '#5c90cc'), ('#8c6c20', '#d8b048'), ('#4c2c64', '#8c5cac'), ('#8c8ca0', '#dcdcec')))]
    k.table(-3.2, -0.4, 1.7, 0.8, KWOOD, rot=70); k.crate(-0.8, 0.2, 0.9, KWOOD, rot=14); k.crate(0.2, 0.4, 0.7, KWOOD); k.chest(0.8, -0.9, KWOOD, GILT, rot=16, open_=True); k.candles(-3.3, -0.4, 0.5, GILT, 3, z=0.86)
@model
def kz_terrace(k):   # the Master's Terrace: a broken parapet over the pass, the blackened urn on its plinth
    [k.box((0.9, 0.9, h), (x, 3.2 + 0.05 * x * x * -0.5, 0), rot=(0, 0, 4 * x), paint=KW) for x, h in ((-4, 1.6), (-2.7, 1.5), (-1.4, 0.7), (1.4, 1.5), (2.7, 1.1), (4, 1.7))]; k.box((8.8, 0.7, 0.8), (0, 3.0, 0), paint=KD); k.rubble(8, 0.4, 2.2, KW, x=-1.0, y=1.8); k.cyl(1.5, 1.7, 0.4, (0, 0.2, 0), n=12, paint=KD); k.cyl(1.1, 1.2, 0.4, (0, 0.2, 0.4), n=12, paint=KW)
    URN = P('#18161c', top='#4c4854', up=0.3); k.cyl(0.3, 0.45, 0.3, (0, 0.2, 0.8), n=10, paint=URN); k.cyl(0.4, 0.75, 0.9, (0, 0.2, 1.1), n=10, paint=URN); k.cyl(0.75, 0.45, 0.4, (0, 0.2, 2.0), n=10, paint=URN); k.cyl(0.6, 0.6, 0.12, (0, 0.2, 2.4), n=10, paint=GILT); [k.flame(x, 0.2, 2.5, s, FIRE) for x, s in ((-0.2, 0.7), (0.15, 1.0))]; ring(k, 0.72, 1.6, 0.08, GILT, 0, 0.2); k.bones(9, 1.4, 2.8, 0.6, 0.35, p=P('#2c2624', top='#5c5048')); k.ribs(-3.0, 0.4, 2.6, 1.5, P('#2c2624', top='#5c5048'), 5); k.lamp(0, 0, 9, '#ff9040')
@model
def kz_display(k):   # the Menagerie: a glass case of relics between armours, a sleeping golem's hand on a plinth
    k.box((4.4, 1.6, 0.9), (0, 2.2, 0), paint=KWOOD); k.box((4.6, 1.8, 0.14), (0, 2.2, 0.9), paint=GILT); k.box((4.2, 1.4, 1.6), (0, 2.2, 1.04), paint=PANEB); [k.box((0.12, 0.12, 1.7), (x, y, 1.0), paint=GILT) for x in (-2.1, 0, 2.1) for y in (1.5, 2.9)]; k.box((4.6, 1.8, 0.2), (0, 2.2, 2.6), paint=GILT)
    for s in (-1, 1): k.statue(s * 3.6, 2.2, 3.0, NAVY, GILT, weapon='sword'); k.cyl(0.7, 0.8, 0.8, (s * 3.0, -0.8, 0), n=8, paint=KD); k.cyl(0.76, 0.76, 0.1, (s * 3.0, -0.8, 0.8), n=8, paint=GILT)
    k.box((0.7, 0.5, 0.7), (-3.0, -0.8, 0.9), paint=P('#5c4c94', top='#a898e0')); [k.box((0.14, 0.4, 0.5), (-3.27 + 0.18 * i, -0.8, 1.6), paint=P('#5c4c94', top='#a898e0')) for i in range(4)]; k.crystal(3.0, -0.8, 1.5, 0.34, ARCV, 0, 0, 0.9); carpet(k, 2.4, 3.6, 0, -1.0, F('#4c1c6c', 0.12)); k.lamp(0, 0, 10, '#b898ff')
@model
def kz_books(k):   # the Guardian's Library: shelves to the ceiling round a reading table, a ladder, a book turning in the air
    [k.shelf(x, y, 2.6, 4.6, KWOOD, rot=r, rows=6) for x, y, r in ((-3.3, 2.6, 24), (0, 3.4, 0), (3.3, 2.6, -24))]; [k.box((2.8, 0.7, 0.3), (x, y, 4.6), rot=(0, 0, r), paint=GILT) for x, y, r in ((-3.3, 2.6, 24), (0, 3.4, 0), (3.3, 2.6, -24))]; [k.tube([(1.0 + q * 0.3, 1.9, 0), (1.0 + q * 0.3, 2.9, 4.2)], 0.06, KWOOD, n=5) for q in (-1, 1)]; [k.box((0.6, 0.08, 0.08), (1.0, 1.95 + 0.17 * i, 0.4 + 0.66 * i), paint=KWOOD) for i in range(6)]
    k.cyl(1.4, 1.4, 0.14, (-0.3, -0.4, 0.9), n=12, paint=KWOOD); k.cyl(0.3, 0.5, 0.9, (-0.3, -0.4, 0), n=8, paint=KWOOD); [k.box((0.6, 0.45, 0.14), (-0.9 + 0.05 * i, -0.4, 1.04 + 0.14 * i), rot=(0, 0, 12 * i), paint=P(BOOKS[i], dark=0.7)) for i in range(4)]; [k.box((0.6, 0.8, 0.08), (0.3 + s * 0.28, -0.3, 1.9), rot=(0, s * -18, 0), paint=PAPER) for s in (-1, 1)]; k.ball(0.14, (0.3, -0.3, 2.3), paint=ARCB); k.chair(-0.3, -2.1, KWOOD, 180); k.candles(-1.2, 0.2, 0.5, GILT, 3, lamp=False, z=1.04); k.lamp(0, 0, 10, '#90b0ff')
@model
def kz_circle(k):   # Aran's study: his desk and chair on their rug, stacks behind, his four braziers of each school (the ring he paces: dg_lairs.py)
    k.rug(6.4, 4.4, P('#2c2858', dark=0.9, blotch=0.12), P('#b08838', dark=0.9)); k.table(0, -0.2, 2.6, 1.2, KWOOD); k.chair(0, 1.0, KWOOD, 0, 1.2); [k.box((0.5, 0.36, 0.12), (x, -0.2, 0.86 + z), rot=(0, 0, r), paint=P(c)) for x, z, r, c in ((-0.8, 0, 12, '#6a2420'), (-0.78, 0.12, -8, '#24405a'), (0.7, 0, 20, '#3a5a2e'))]; k.candles(0.95, -0.1, 0.4, GILT, z=0.86)
    [k.shelf(x, 3.0, 2.4, 3.2, KWOOD) for x in (-2.6, 0, 2.6)]
    for i, (x, y, d) in enumerate(((-3.8, -1.6, 0), (3.8, -1.6, 0), (-3.9, 1.4, 0), (3.9, 1.4, 0))): k.cyl(0.42, 0.3, 0.2, (x, y, 0), n=8, paint=KD); k.cyl(0.12, 0.14, 1.3, (x, y, 0.2), n=7, paint=GILT); k.cyl(0.2, 0.5, 0.3, (x, y, 1.5), n=8, paint=GILT); k.flame(x, y, 1.75, 0.8, (FIRE, PANEB, ARCV, FLAME)[i])
    k.lamp(0, 0, 9, '#90a8ff')
@model
def kz_summon(k):   # the Repository, where Illhoof works: two green gates standing open, books between them, candles (his ring: dg_lairs.py)
    for s in (-1, 1): at(k, s * 3.0, 1.4, -s * 18, lambda: (k.arch(0, 0, 1.8, 2.8, KD, GILT, t=0.6), k.box((1.7, 0.1, 2.7), (0, 0.1, 0), paint=FEL), k.skull(0, -0.35, 3.3, 1.0, horns=True)))
    k.shelf(0, 2.2, 2.4, 3.2, KWOOD); k.table(0, -0.6, 2.0, 1.0, KWOOD); k.skull(0.5, -0.6, 0.86, 0.8); k.box((0.7, 0.5, 0.1), (-0.3, -0.6, 0.86), paint=PAPER); [(k.cyl(0.12, 0.14, 0.4, (x, y, 0), n=6, paint=WAX), k.flame(x, y, 0.4, 0.28, FEL)) for x, y in ((-1.8, -1.6), (1.8, -1.6), (-2.6, -0.4), (2.6, -0.4))]; k.lamp(0, 0, 9, '#80ff60')
@model
def kz_telescope(k):   # the Celestial Watch: a brass telescope as long as a ship, on its wheel, stars laid out in the floor
    k.cyl(3.2, 3.4, 0.4, (0, 0.4, 0), n=22, paint=NAVY); ring(k, 3.0, 0.44, 0.14, GILT, 0, 0.4); [k.ball(0.09, (math.cos(a) * r, 0.4 + math.sin(a) * r, 0.42), paint=PANEB) for a, r in ((0.3, 2.3), (1.1, 1.8), (2.0, 2.5), (2.9, 1.9), (3.9, 2.4), (4.8, 2.2), (5.6, 2.6))]; k.cyl(1.0, 1.2, 0.8, (0, 0.6, 0.4), n=12, paint=KD); [k.box((0.3, 0.9, 2.2), (s * 0.75, 0.6, 1.1), paint=GILT, taper=0.6) for s in (-1, 1)]
    A, B = (0, -1.9, 1.7), (0, 3.6, 5.3); at_ = lambda t: tuple(A[i] + (B[i] - A[i]) * t for i in range(3)); [k.tube([at_(a), at_(b)], r, p, n=12) for a, b, r, p in ((0, 0.3, 0.3, BRASS), (0.28, 0.65, 0.45, NAVY), (0.62, 1.0, 0.62, BRASS), (0.27, 0.31, 0.52, GILT), (0.62, 0.66, 0.7, GILT), (0.96, 1.0, 0.74, GILT))]; k.gear(1.1, 0.6, 2.6, 0.7, 0.16, GILT, (0, 90, 0)); k.gear(-1.1, 0.6, 2.6, 0.5, 0.16, BRASS, (0, 90, 0)); k.stairs(1.2, 3, 0, -3.0, KD); k.table(-3.6, -1.0, 1.4, 0.9, KWOOD, rot=60); k.box((0.9, 0.6, 0.04), (-3.6, -1.0, 0.87), rot=(0, 0, 60), paint=PAPER); k.lamp(0, 0, 10, '#70c8ff')
@model
def kz_chess(k):   # the Gamesman's Hall: the board itself, kings and queens of it standing at the ends
    n = 7; [k.box((0.98, 0.98, 0.1), ((i - 3) * 1.0, (j - 3) * 1.0, 0), paint=(MARB, KD)[(i + j) % 2]) for i in range(n) for j in range(n)]; [k.box((w, d, 0.18), (x, y, 0), paint=GILT) for w, d, x, y in ((7.4, 0.2, 0, 3.6), (7.4, 0.2, 0, -3.6), (0.2, 7.4, 3.6, 0), (0.2, 7.4, -3.6, 0))]
    def man(x, y, p, h, top):
        k.cyl(0.34, 0.3, 0.14, (x, y, 0.1), n=9, paint=p); k.cyl(0.26, 0.13, h, (x, y, 0.24), n=9, paint=p); k.cyl(0.24, 0.24, 0.08, (x, y, 0.24 + h), n=9, paint=GILT)
        if top == 'k': k.cyl(0.14, 0.24, 0.3, (x, y, 0.3 + h), n=8, paint=p); k.box((0.08, 0.08, 0.34), (x, y, 0.6 + h), paint=GILT); k.box((0.26, 0.08, 0.08), (x, y, 0.74 + h), paint=GILT)
        elif top == 'r': k.cyl(0.24, 0.26, 0.4, (x, y, 0.3 + h), n=8, paint=p); [k.box((0.1, 0.1, 0.14), (x + a, y + b, 0.7 + h), paint=p) for a, b, _ in around(5, 0.19)]
        else: k.ball(0.2, (x, y, 0.46 + h), paint=p)
    RD = P('#4c1418', top='#a03c34'); BL = P('#a8acd0', top='#f4f4ff'); [man(x, 3, RD, h, t) for x, h, t in ((-3, 0.7, 'r'), (-1, 1.1, 'p'), (0, 1.3, 'k'), (2, 0.8, 'p'), (3, 0.7, 'r'))]; [man(x, -3, BL, h, t) for x, h, t in ((-3, 0.7, 'r'), (0, 1.3, 'k'), (1, 1.1, 'p'), (3, 0.7, 'r'))]; [man(x, y, (RD if y > 0 else BL), 0.45, 'p') for x, y in ((-2, 2), (1, 2), (3, 1), (-3, -2), (2, -2), (-1, -1))]; k.lamp(0, 0, 12, '#d0c8ff')
@model
def kz_bed(k):   # Medivh's: the bed on its stepped dais with a ramp up, four gold posts, blue drapes
    k.cyl(4.0, 4.1, 0.2, (0, 0.8, 0), n=22, paint=P('#8a7434', top='#c8a850')); [k.box((5.4 - 1.1 * i, 4.4 - 0.9 * i, 0.7), (0, 1.3, 0.2 + 0.7 * i), paint=(KD, NAVY)[i % 2]) for i in range(3)]; [k.box((5.5 - 1.1 * i, 4.5 - 0.9 * i, 0.1), (0, 1.3, 0.8 + 0.7 * i), paint=GILT) for i in range(3)]; k.box((1.2, 2.9, 0.18), (0, -1.0, 1.05), rot=(38, 0, 0), paint=MARB)
    k.box((1.9, 1.9, 0.4), (0, 1.4, 2.3), paint=LINEN); k.box((1.95, 1.2, 0.44), (0, 1.1, 2.3), paint=P('#1c3c74', top='#3c70b4')); [k.cyl(0.13, 0.13, 3.0, (x, y, 2.3), n=7, paint=GILT) for x in (-1.3, 1.3) for y in (0.4, 2.3)]; k.box((3.0, 2.3, 0.2), (0, 1.35, 5.2), paint=NAVY); swag(k, -1.3, 1.3, 0.3, 5.2, 0.6, NAVY); k.candles(-3.2, -0.8, 1.7, GILT, 5); k.candles(3.2, -0.8, 1.7, GILT, 5); k.lamp(0, -1, 9, '#90b0ff')
@model
def kz_rift(k):   # Netherspace: the tiles tearing up into a whirl of light, a chandelier still hanging in it
    for i in range(34):
        a = i * 0.62; r = 4.4 - 0.095 * i; z = 0.12 * i + 0.004 * i * i; k.box((0.9, 0.9, 0.14), (math.cos(a) * r, 1.4 + math.sin(a) * r * 0.72, z), rot=(i * 5, -i * 6, math.degrees(a)), paint=(MARB, KD, P('#2c7c88', top='#70c8d0'))[i % 3])
    k.ball(0.9, (0, 1.4, 5.2), scale=(1, 0.7, 1), paint=PANEB, sub=2); [k.tube([(math.cos(a + t * 2.4) * (0.7 + 2.2 * t), 1.4 + math.sin(a + t * 2.4) * (0.6 + 1.5 * t), 5.2 - 1.2 * t) for t in (0, 0.2, 0.4, 0.6, 0.8, 1)], [0.2, 0.17, 0.14, 0.1, 0.06, 0.02], ARCB, n=5) for a in (0, 1.57, 3.14, 4.71)]; k.lamp(0, 0, 12, '#70d8ff')

# ---- Gruul's Lair ----
GR = P('#6a4232', top='#a87050', blotch=0.45, var='#50302a', freq=0.7); GD = P('#40261e', top='#6c4434', blotch=0.4); THN = P('#7c5c48', top='#c8a888', blotch=0.35, var='#5c3c30'); HIDE = P('#6c6058', top='#a89c90', blotch=0.4, soft=True); HRED = P('#8a2010', top='#d85428', blotch=0.35, soft=True); TUSK = P('#c0ac8c', top='#f0e4cc', smooth=True); OLDB = P('#988468', top='#d4c4a4', smooth=True); POST = P('#5c3c28', top='#8a6040', blotch=0.35)
def thorn(k, x, y, h, lx, ly, r=0.45): horn(k, [(x, y, -0.2), (x + lx * 0.3, y + ly * 0.3, h * 0.5), (x + lx, y + ly, h)], r, THN, 7)
def rock(k, seed=0): k.wall(GR, GD, 2.9, cornice=False); [k.ball(0.85 + 0.2 * ((i * 7 + seed) % 3), (-1.6 + i * 1.07, -0.25, 0.5 + 0.8 * ((i + seed) % 3)), scale=(1, 0.7, 1.1), paint=(GR, GD)[(i + seed) % 2]) for i in range(4)]
def hut(k, x, y, r=1.7):
    k.cyl(r, r * 0.95, 1.5, (x, y, 0), n=10, paint=HIDE); k.cyl(r * 1.02, r * 1.02, 0.5, (x, y, 0.7), n=10, paint=HRED); k.cyl(r * 1.25, r * 0.3, 1.1, (x, y, 1.5), n=10, paint=HIDE); k.box((0.9, 0.3, 1.2), (x, y - r * 0.92, 0), paint=BLACK); [horn(k, [(x + a, y + b, 1.4), (x + a * 1.35, y + b * 1.35, 2.2), (x + a * 1.15, y + b * 1.15, 3.1)], 0.18, TUSK) for a, b, _ in around(6, r)]; [k.cyl(0.12, 0.16, 0.5, (x + q * 0.6, y - r * 1.05, 0), n=6, paint=OLDB) for q in (-1, 1)]
reg('grl',
    wall_a=lambda k: (rock(k), thorn(k, -1.1, -0.5, 3.6, 0.7, -0.9), thorn(k, 1.2, -0.5, 2.6, -0.5, -0.8, 0.35)), wall_b=lambda k: (rock(k, 1), thorn(k, 0.2, -0.5, 4.0, -1.0, -1.0, 0.5)),
    wall_c=lambda k: (rock(k, 2), [k.box((0.24, 0.24, 2.7), (x, -0.8, 0), paint=POST) for x in (-1.2, 1.2)], k.box((2.8, 0.2, 0.2), (0, -0.8, 2.5), paint=POST), k.box((1.9, 0.1, 1.7), (0, -0.85, 0.75), paint=HRED, taper=1.1), k.skull(0, -0.95, 2.6, 1.3, horns=True)),
    low=lambda k: [k.ball(0.55, (x, 0, 0.2), scale=(1.1, 0.8, 0.8), paint=(GR, GD)[i % 2]) for i, x in enumerate((-1.6, -0.55, 0.5, 1.55))],
    col=lambda k: (k.cyl(1.0, 0.6, 1.6, n=8, paint=GD, jitter=0.12), k.cyl(0.6, 0.75, 2.6, (0, 0, 1.5), n=8, paint=GR, jitter=0.12), thorn(k, 0.5, -0.3, 2.4, 0.9, -0.4, 0.3), thorn(k, -0.5, 0.2, 3.2, -0.8, -0.3, 0.3)),
    torch=lambda k: (k.cyl(0.3, 0.4, 0.3, n=7, paint=GD), k.cyl(0.13, 0.1, 1.9, n=6, paint=POST), k.skull(0, -0.1, 1.5, 0.9), k.flame(0, 0, 1.95, 0.7, FIRE), k.lamp(0, 0, 7, '#ffb070')),
    floor=lambda k: k.floor('plain', F('#6c4838', 0.35)), floor2=lambda k: k.floor('slabs', F('#6c4838', 0.3), F('#583a2e')), floor3=lambda k: k.floor('plain', F('#583628', 0.4)),
    thorns=lambda k: (thorn(k, 0, 0, 2.8, 0.7, -0.5, 0.4), thorn(k, 0.6, 0.3, 1.8, 0.8, 0.2, 0.3), thorn(k, -0.5, 0.2, 2.1, -0.7, -0.3, 0.32), k.ball(0.6, (0, 0.1, 0), scale=(1.3, 1, 0.6), paint=GD)),
    bones=lambda k: (k.bones(8, 0.9, p=OLDB), k.skull(0.3, 0, 0.1, 1.4, OLDB)), rib=lambda k: k.ribs(0, 0, 2.6, 1.9, OLDB, 5),
    crates=lambda k: (k.crate(0, 0, 1.1, POST), k.barrel(0.95, 0.3, POST), k.crate(0.1, 0.1, 0.7, POST, rot=22, z=1.1)), spit=lambda k: ([k.tube([(s * 0.9, 0, 0), (s * 0.9, 0, 1.3)], 0.08, POST, n=5) for s in (-1, 1)], k.box((2.1, 0.09, 0.09), (0, 0, 1.25), paint=IRON), k.ball(0.42, (0, 0, 1.25), scale=(1.6, 0.9, 0.9), paint=MEAT), k.flame(0, 0, 0.1, 0.8, FIRE), k.lamp(0, 0, 5, '#ffa060')))
@model
def grl_huts(k): hut(k, -2.8, 1.6, 1.7); hut(k, 2.9, 1.9, 1.5); k.cauldron(0, -0.6, 1.3, P('#6c3c1c', top='#a86c34')); k.bones(8, 1.0, 1.4, -1.4, 0.4, p=OLDB); k.pike(-0.9, 1.8, 2.8, POST); k.pike(0.9, 2.2, 2.6, POST); k.lamp(0, 0, 9, '#ffb070')   # the brutes' camp
@model
def grl_throne(k):   # Maulgar's: a seat hacked out of the rock under a dragon's skull, his banners, a drum
    k.dais(6.4, 3.4, 0.9, 0, 2.0, GD, 2); k.box((2.6, 1.6, 1.0), (0, 2.6, 0.9), paint=GR); k.box((2.9, 0.7, 3.0), (0, 3.3, 0.9), paint=GR, taper=0.7); k.box((2.2, 1.3, 0.2), (0, 2.5, 1.9), paint=HRED); [thorn(k, s * 1.7, 3.0, 5.4, s * 1.2, -0.6, 0.4) for s in (-1, 1)]; [thorn(k, s * 2.9, 2.6, 3.8, s * 0.9, -0.8, 0.36) for s in (-1, 1)]; k.skull(0, 2.7, 3.8, 3.0, OLDB, horns=True)
    [k.banner(s * 4.2, 1.6, 4.0, 1.3, HRED, POST, torn=True) for s in (-1, 1)]; k.cyl(0.8, 0.9, 1.0, (-3.0, -0.8, 0), n=10, paint=POST); k.disc(0.86, (-3.0, -0.8, 1.02), n=10, paint=HIDE); k.brazier(2.8, -0.8, IRON); k.lamp(0, 0, 10, '#ffb070')
@model
def grl_dragon(k):   # what he's named for: a black dragon run through on a spire, its bones picked
    k.cyl(1.9, 0.9, 1.2, (0, 1.6, 0), n=9, paint=GD, jitter=0.12); horn(k, [(0, 1.6, 0.8), (0.3, 1.6, 3.6), (-0.1, 1.4, 6.0)], 0.7, THN, 8); k.tube([(-4.2, 0.4, 0.4), (-2.6, 1.2, 1.4), (-0.9, 1.5, 3.0), (0.6, 1.5, 3.5), (2.2, 1.2, 2.6), (3.4, 0.4, 1.4)], [0.12, 0.2, 0.3, 0.32, 0.26, 0.2], OLDB, n=7)
    [[k.tube([(x, 1.45, z), (x + 0.1, 1.45 + s * 1.0, z - 0.2), (x + 0.2, 1.45 + s * 0.8, z - 1.3)], [0.13, 0.1, 0.03], OLDB, n=5) for s in (-1, 1)] for x, z in ((-1.4, 2.5), (-0.8, 3.0), (0.5, 3.4), (1.1, 3.2), (1.7, 2.9))]; k.skull(3.9, 0.0, 0.9, 2.6, OLDB, rot=60, horns=True); [k.tube([(0.3, 1.5 + 0.5 * s, 3.3), (0.6 + s * 0.4, 2.2 * s + 1.4, 4.6), (1.4, 3.2 * s + 1.2, 3.0)], [0.16, 0.12, 0.05], OLDB, n=5) for s in (-1, 1)]; k.bones(8, 1.2, -2.6, -0.8, 0.5, p=OLDB); k.lamp(0, 0, 9, '#ffb080')
@model
def grl_den(k):   # Gruul's own: a fallen slab for a bed, a ring of stone thorns, everything he ever ate
    k.box((5.4, 2.8, 0.8), (0, 2.2, 0), rot=(0, 3, 6), paint=GR); k.box((4.6, 2.2, 0.3), (0, 2.2, 0.85), rot=(0, 3, 6), paint=HIDE, jitter=0.1); [thorn(k, x, y, h, -x * 0.25, -0.9, 0.55) for x, y, h in ((-4.6, 1.6, 4.6), (-3.2, 3.6, 5.6), (0, 4.2, 6.0), (3.2, 3.6, 5.2), (4.7, 1.4, 4.8))]; k.ribs(-2.6, -1.0, 2.8, 2.0, OLDB, 5, rot=30); k.bones(14, 1.6, 2.2, -0.9, 0.6, p=OLDB); k.skull(0.4, -0.8, 0.3, 2.0, OLDB, horns=True); k.lamp(0, 0, 11, '#ff9860')

# ---- Magtheridon's Lair ----
MW = P('#2c3c3c', top='#587470', blotch=0.4, var='#3c3432', freq=0.8); MD = P('#181e20', top='#38484a', blotch=0.35); MI = P('#241c1c', top='#5c4c48', up=0.4); MB = P('#5c1c14', top='#a03c28', blotch=0.35); FG = G('#50f870', 0.7, '#28b848'); FG2 = G('#a0ffb0', 0.9); CUBE = P('#3c2c64', top='#7858b8', blotch=0.3); CUBEG = G('#c080ff', 0.9)
def mspike(k, x, y, z, h, lx=0, ly=-0.5, r=0.24): horn(k, [(x, y, z), (x + lx * 0.7, y + ly, z + h * 0.5), (x + lx, y + ly * 0.5, z + h)], r, MI, 6)
def mwall(k): k.wall(MW, MD, 3.5); k.box((4.05, 0.9, 0.24), (0, 0, 2.6), paint=MI); [k.ball(0.09, (x, -0.47, 2.72), paint=MI) for x in (-1.6, -0.8, 0, 0.8, 1.6)]
reg('mag',
    wall_a=lambda k: (mwall(k), [k.box((0.5, 0.5, 3.6), (x, -0.4, 0), paint=MI, taper=0.7) for x in (-1.75, 1.75)], [mspike(k, x, -0.3, 3.5, 1.3) for x in (-1.75, 1.75)], k.box((1.1, 0.12, 1.9), (0, -0.38, 0.6), paint=FG), [k.box((0.1, 0.2, 2.0), (x, -0.4, 0.55), paint=MI) for x in (-0.36, 0, 0.36)]),
    wall_b=lambda k: (mwall(k), [k.chain((x, -0.5, 3.4), (x, -0.6, 1.0), MI, 0.1) for x in (-1.0, 1.0)], k.box((2.4, 0.14, 0.2), (0, -0.62, 0.95), paint=MI), k.skull(0, -0.5, 1.9, 1.7, horns=True, eyes=FG)),
    wall_c=lambda k: (mwall(k), k.banner(0, -0.55, 3.3, 1.5, MB, MI, torn=True), [mspike(k, x, -0.3, 3.5, 1.1) for x in (-1.2, 1.2)]),
    low=lambda k: (k.low(MW, MI, 0.8), [mspike(k, x, 0, 0.9, 0.7, 0, -0.2, 0.12) for x in (-1.5, 0, 1.5)]),
    col=lambda k: (k.box((1.7, 1.7, 0.6), paint=MD), k.cyl(0.7, 0.55, 3.2, (0, 0, 0.6), n=8, paint=MW), [k.cyl(0.78, 0.78, 0.26, (0, 0, z), n=8, paint=MI) for z in (1.0, 3.4)], [horn(k, [(x * 0.6, y * 0.6, 3.4), (x * 1.3, y * 1.3, 4.0), (x * 1.0, y * 1.0, 4.9)], 0.22, MI) for x, y, _ in around(4, 1, 0.785)]),
    torch=lambda k: (k.cyl(0.34, 0.26, 0.2, n=6, paint=MD), k.cyl(0.1, 0.1, 1.3, n=6, paint=MI), [horn(k, [(0, 0, 1.2), (x * 0.4, y * 0.4, 1.4), (x * 0.3, y * 0.3, 2.0)], 0.09, MI, 5) for x, y, _ in around(4, 1)], k.flame(0, 0, 1.4, 0.7, FG), k.lamp(0, 0, 7, '#70ff90')),
    floor=lambda k: k.floor('plates', F('#364646'), F('#222c2e')), floor2=lambda k: k.floor('slabs', F('#40524e'), F('#263230')), floor3=lambda k: k.floor('border', F('#364646'), F('#7c3426')),
    chain=lambda k: (k.box((0.8, 0.8, 0.5), paint=MI), ring(k, 0.35, 0.6, 0.1, MI, n=10), k.chain((0, 0, 0.5), (1.3, -0.4, 0.1), MI, 0.12)), spikes=lambda k: (k.box((2.4, 0.5, 0.4), paint=MD), [mspike(k, x, 0, 0.3, 1.5, 0.1 * x, -0.4) for x in (-0.9, -0.3, 0.3, 0.9)]),
    crate=lambda k: (k.crate(0, 0, 1.1, MB, d=MI), k.crate(0.1, 0.1, 0.7, MB, rot=24, z=1.1, d=MI)), cage=lambda k: (k.cage(0, 0, 1.6, 1.6, 2.0, MI), k.bones(4, 0.4)), pool=lambda k: (k.cyl(1.2, 1.3, 0.3, n=10, paint=MD), k.disc(1.0, (0, 0, 0.32), n=10, paint=FG)))
@model
def mag_gate(k):   # the way in: the horned gate over the long stair, two braziers of green fire
    [k.box((1.5, 1.7, 4.6), (s * 3.0, 2.6, 0), paint=MW, taper=0.8) for s in (-1, 1)]; k.box((7.8, 1.6, 1.0), (0, 2.6, 4.4), paint=MI); k.box((4.4, 0.5, 4.4), (0, 3.0, 0), paint=BLACK); [k.box((0.2, 0.2, 4.4), (x, 2.6, 0), paint=MI) for x in (-1.6, -0.8, 0, 0.8, 1.6)]; k.skull(0, 1.9, 4.9, 2.6, horns=True, eyes=FG); [mspike(k, s * x, 2.4, 5.2, 2.4, s * 0.8, -0.8, 0.36) for s in (-1, 1) for x in (2.2, 3.5)]; [k.brazier(s * 3.2, -0.6, MI, fire=FG, fire2=FG2, colour='#70ff90') for s in (-1, 1)]
@model
def mag_cube(k):   # a Manticron cube on its stand, the beam of it going down the room
    k.cyl(1.7, 1.9, 0.4, (0, 0.6, 0), n=8, paint=MD); k.cyl(1.2, 1.4, 0.4, (0, 0.6, 0.4), n=8, paint=MI); [horn(k, [(x, 0.6 + y, 0.6), (x * 1.4, 0.6 + y * 1.4, 1.5), (x * 0.9, 0.6 + y * 0.9, 2.3)], 0.2, MI) for x, y, _ in around(4, 1.0, 0.785)]; k.box((1.3, 1.3, 1.3), (0, 0.6, 1.6), rot=(0, 0, 20), paint=CUBE); [k.box((1.36, 1.36, 0.12), (0, 0.6, z), rot=(0, 0, 20), paint=CUBEG) for z in (1.9, 2.5)]; k.box((0.6, 1.4, 0.5), (0, 0.6, 2.0), rot=(0, 0, 20), paint=CUBEG); ring(k, 2.3, 0.05, 0.1, CUBEG, 0, 0.6); k.lamp(0, 0, 9, '#c090ff')
@model
def mag_grille(k):   # what came down from the roof when he shook it: blocks of the vault, a broken pier, the chain that held him (the pit's grille: dg_lairs.py)
    k.col(-2.6, 1.4, 2.6, 0.7, MW, MD, broken=True); k.fallen(-0.6, -1.0, 4.4, 0.6, MW, rot=24); k.rubble(16, 0.6, 4.2, MD, (0.25, 0.7)); [k.box((s, s * 0.8, s * 0.7), (x, y, 0), rot=(k.u(-14, 14), k.u(-14, 14), k.u(0, 90)), paint=MW) for x, y, s in ((2.4, 1.8, 1.7), (3.4, 0.2, 1.1), (1.0, 2.9, 1.3), (-3.6, -1.8, 1.2))]
    k.box((1.0, 1.0, 1.6), (0.4, 1.2, 0), paint=MW, taper=0.8); k.ball(0.32, (0.4, 1.2, 1.7), paint=MI); k.chain((0.4, 1.1, 1.5), (3.0, -2.6, 0.15), MI, 0.17, 0.4)
@model
def mag_press(k):   # where they bottle him: an iron press on a pillar, blood running off green into vats
    k.box((6.4, 1.0, 3.8), (0, 3.0, 0), paint=MW); k.box((6.7, 1.3, 0.4), (0, 3.0, 3.8), paint=MI); k.cyl(1.1, 1.3, 2.4, (0, 1.8, 0), n=10, paint=MI); k.cyl(1.2, 0.7, 0.9, (0, 1.8, 2.4), n=10, paint=MD); [k.pipe([(s * 0.9, 1.8, 1.8), (s * 2.6, 1.8, 1.8), (s * 2.6, 1.2, 1.2)], 0.2, MI, MB) for s in (-1, 1)]
    for s in (-1, 1): k.cyl(1.0, 0.9, 1.2, (s * 2.8, 0.6, 0), n=10, paint=MD); k.cyl(1.06, 1.06, 0.16, (s * 2.8, 0.6, 1.1), n=10, paint=MI); k.disc(0.88, (s * 2.8, 0.6, 1.27), n=10, paint=FG); [k.barrel(s * (1.2 + 0.7 * i), -1.2 - 0.3 * i, MB, 0.8) for i in range(2)]
    k.gear(0, 1.0, 3.0, 0.9, 0.2, MI, (90, 0, 0)); k.skull(0, 2.3, 3.6, 1.6, horns=True, eyes=FG); k.lamp(0, 0, 10, '#60ff88')
