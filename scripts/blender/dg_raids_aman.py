# Zul'Aman, as dg_raids.py; the rooms are in scripts/wow-maps/outland/dungeons.txt.
# (za): the Amani's city under the northern pines: grey-blue blocks as big as carts, teal fretwork in bands, great curved
# tusks of stone over the roads, straw mats up the stairs behind rails of orange rope, violet-leaved trees, skull pillars.
from dungeonkit import *
from dg_halls import reg, F
from dg_outland import ring, around, at, horn
from dg_raids_south import spiral, mask, drum, cat

AS = P('#4c585c', top='#7f8d8c', blotch=0.4, var='#4c5c40', freq=0.7); AD = P('#333c42', top='#566266', blotch=0.35); ATE = P('#17585c', top='#2f9a90', dark=0.7, blotch=0.3, var='#124650', freq=2); AMOS = P('#38501e', top='#64823a', smooth=True, soft=True, blotch=0.5, var='#4e5a26')
BRK = P('#5a3620', top='#8c5a38', blotch=0.35, var='#40281a'); PINE = P('#1c4024', top='#3e6e34', dark=0.65, soft=True); PLUM = P('#4a1c56', top='#94449a', dark=0.65, soft=True); MAT = P('#7a4e22', top='#ac7834', blotch=0.35); ROPE = P('#a8481c', top='#d87838', dark=0.7); TUSK = P('#59636c', top='#8c969c', blotch=0.35, var='#465040')
ABONE = P('#a89c84', top='#e0d6bc', blotch=0.2); FEAT = P('#2858b0', top='#60a0f0', dark=0.7); FEAR = P('#9c1c18', top='#e04830', dark=0.7); GRN = P('#2c6428', top='#64ac48', dark=0.7); AEGG = P('#c87828', top='#f8c068', smooth=True); HEX = G('#58f088', 0.6); AWAT = G('#3c8c94', 0.35)
def acourse(k, w, d, h, z=0, x=0, y=0, band=True):   # a step of their building: blocks, the teal fret, a coping
    k.box((w, d, h), (x, y, z), paint=AS, jitter=0.06)
    if band: k.box((w + 0.1, d + 0.1, 0.42), (x, y, z + h - 0.46), paint=ATE); k.box((w + 0.34, d + 0.34, 0.24), (x, y, z + h), paint=AD, jitter=0.04)
def fret(k, x, y, z, s, n=3, p=AD): [spiral(k, x + (i - (n - 1) / 2) * 1.05 * s, y, z, s * 0.8, p) for i in range(n)]
def tusk(k, x, y, h, lean, r=0.6): k.tube([(x, y, -0.1), (x - lean * 0.06, y, h * 0.34), (x + lean * 0.24, y, h * 0.7), (x + lean, y, h)], [r, r * 0.92, r * 0.62, 0.06], TUSK, n=6)
def pine(k, x, y, h): k.cyl(0.09 * h, 0.05 * h, h * 0.45, (x, y, 0), n=7, paint=BRK); [k.cyl(h * (0.27 - 0.052 * i), h * 0.03, h * 0.32, (x, y, h * (0.24 + 0.17 * i)), rot=(0, 0, i * 31), n=8, paint=PINE, jitter=0.07) for i in range(5)]
def plum(k, x, y, h): k.tube([(x, y, 0), (x + 0.12, y, h * 0.35), (x - 0.05, y, h * 0.7)], [0.07 * h, 0.05 * h, 0.03 * h], BRK, n=6); [k.ball(h * 0.2, (x + math.cos(a) * h * 0.17, y + math.sin(a) * h * 0.17, h * z), scale=(1, 1, 0.7), paint=PLUM, sub=2, jitter=0.06) for a, z in ((0, 0.58), (2.1, 0.64), (4.2, 0.6), (1, 0.8), (3.6, 0.92))]
def rail(k, a, b, n=3):   # posts and two orange ropes
    k.tube([(a[0], a[1], a[2] + 0.72), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2 + 0.6), (b[0], b[1], b[2] + 0.72)], 0.08, ROPE, n=4); [k.box((0.22, 0.22, 0.95), tuple(a[j] + (b[j] - a[j]) * i / (n - 1) for j in range(3)), paint=BRK) for i in range(n)]
def ramp(k, w, h, y, d, x=0):   # a matted stair up to a height, its foot toward the door, roped either side
    n = max(4, int(h / 0.24)); [k.box((w, d / n + 0.04, h * (i + 1) / n), (x, y - d + d * (i + 0.5) / n, 0), paint=MAT) for i in range(n)]
    [(k.box((0.42, d, h * 0.4), (x + s * (w / 2 + 0.2), y - d / 2, 0), paint=AS), rail(k, (x + s * (w / 2 + 0.2), y - d, 0.2), (x + s * (w / 2 + 0.2), y, h))) for s in (-1, 1)]
def fire(k, x, y, h=1.4, z=0): k.box((0.95, 0.95, h * 0.75), (x, y, z), paint=AS, jitter=0.04); k.box((1.1, 1.1, 0.24), (x, y, z + h * 0.7), paint=ATE); k.box((0.8, 0.8, 0.3), (x, y, z + h * 0.7 + 0.2), paint=AD, taper=1.25); k.flame(x, y, z + h * 0.7 + 0.45, 0.36); k.lamp(x, y, 7, '#ffa850')
def skullpost(k, x, y, h): k.cyl(0.55, 0.5, h, (x, y, 0), n=9, paint=AS); [k.cyl(0.62, 0.62, 0.2, (x, y, z), n=9, paint=AD) for z in (0, h * 0.42, h)]; k.skull(x, y - 0.46, h * 0.52, 1.5, p=ABONE)
def gong(k, x, y, s=1.0, z=0): [k.box((0.3 * s, 0.3 * s, 2.9 * s), (x + q * 1.25 * s, y, z), paint=BRK) for q in (-1, 1)]; k.box((3.4 * s, 0.4 * s, 0.35 * s), (x, y, z + 2.8 * s), paint=BRK); k.cyl(0.95 * s, 0.95 * s, 0.16 * s, (x, y + 0.08, z + 1.5 * s), rot=(90, 0, 0), n=16, paint=P('#6c7078', top='#b0b4b8')); k.cyl(0.34 * s, 0.34 * s, 0.1 * s, (x, y - 0.06, z + 1.5 * s), rot=(90, 0, 0), n=10, paint=OCHR); [k.chain((x + q * 0.6 * s, y, z + 2.8 * s), (x + q * 0.5 * s, y, z + 2.25 * s), IRON) for q in (-1, 1)]
OCHR = P('#9a5a1c', top='#d89c44', dark=0.7)
def beastface(k, x, y, z, s, kind, rot=0):   # the four gods' stone heads: bear, lynx, eagle, dragonhawk
    def f():
        k.ball(1, scale=(1.15, 1.0, 1.0), paint=AS, sub=2)
        [(k.box((0.42, 0.16, 0.2), (q * 0.45, -0.88, 0.2), rot=(0, q * 16, 0), paint=G('#ffd040', 0.7)), k.box((0.62, 0.3, 0.18), (q * 0.45, -0.86, 0.42), rot=(0, q * 16, 0), paint=AD)) for q in (-1, 1)]
        if kind in ('bear', 'lynx'):
            k.box((0.95, 0.8, 0.6), (0, -1.15, -0.5), paint=AS, taper=0.8, bevel=0.1); k.box((0.42, 0.14, 0.24), (0, -1.55, -0.12), paint=AD); k.box((0.8, 0.6, 0.12), (0, -1.12, -0.68), paint=BLACK); [k.cyl(0.1, 0, 0.45, (q * 0.3, -1.42, -0.42), rot=(180, 0, 0), n=5, paint=ABONE) for q in (-1, 1)]; k.box((0.8, 0.7, 0.24), (0, -1.05, -1.0), paint=AS)
            [k.ball(0.36, (q * 0.9, 0, 0.85), scale=(1, 0.5, 1), paint=ATE, sub=2) if kind == 'bear' else k.cyl(0.36, 0.02, 1.2, (q * 0.72, 0, 0.72), rot=(0, q * 18, 0), n=5, paint=ATE) for q in (-1, 1)]
            if kind == 'lynx': [k.cyl(0.24, 0, 0.9, (q * 1.0, -0.2, -0.5), rot=(0, q * 140, 0), n=4, paint=AS) for q in (-1, 1)]
        else:
            k.tube([(0, -0.7, 0.1), (0, -1.55, 0.0), (0, -1.85, -0.55)], [0.5, 0.36, 0.04], OCHR if kind == 'eagle' else GRN, n=6)
            [k.tube([(q * 0.2 * i, 0.1, 0.8), (q * 0.42 * i, 0.4, 1.5), (q * 0.6 * i, 0.9, 1.9)], [0.24, 0.2, 0.02], FEAT if kind == 'eagle' else FEAR, n=4, flat=(1, 0.4)) for i in range(4) for q in ((-1, 1) if i else (1,))]
    at(k, x, y, rot, lambda: (lambda m: (f(), k.group(m, (0, 0, 0), (0, 0, 0), s)))(k.mark()), z)
def crown(k, x, y, z, s, a, b): [k.tube([(x + math.sin(t) * 0.25 * s, y, z + 0.2 * s), (x + math.sin(t) * 0.9 * s, y, z + math.cos(t) * 1.1 * s), (x + math.sin(t) * 1.5 * s, y, z + math.cos(t) * 1.75 * s)], [0.12 * s, 0.24 * s, 0.02], (a, b)[i % 2], n=4, flat=(1, 0.3)) for i, t in enumerate((-1.2, -0.8, -0.4, 0, 0.4, 0.8, 1.2))]

reg('za',
    block=lambda k: (acourse(k, 4.1, 4.1, 2.5), acourse(k, 3.3, 3.2, 1.5, 2.7, -0.2, 0.3), fret(k, 0, -2.08, 0.6, 1.05), k.ball(1.0, (1.2, -0.9, 2.7), scale=(1, 1, 0.4), paint=AMOS, sub=2)),
    block_b=lambda k: (k.box((4.1, 4.1, 1.6), paint=AS, jitter=0.14), k.box((2.4, 2.6, 1.4), (-0.7, 0.5, 1.6), paint=AD, jitter=0.14), k.ball(1.6, (0.9, 0.3, 1.3), scale=(1, 1.1, 0.5), paint=AMOS, sub=2), pine(k, 1.0, 0.7, 6.4), k.rock(0.6, (1.3, -1.8, 0.4), paint=AD)),
    block_c=lambda k: (k.heap(AMOS, 2.5, 2.2, 5), pine(k, -0.6, 0.3, 7.4), pine(k, 1.3, 0.9, 5.2), k.fern(1.5, -1.6, 0.8, GRN, 6)),
    low=lambda k: (k.box((4.02, 0.8, 0.6), paint=AS, jitter=0.05), k.box((4.04, 0.95, 0.22), (0, 0, 0.6), paint=ATE), [k.box((0.7, 1.05, 0.35), (x, 0, 0.75), paint=AD) for x in (-1.6, 1.6)]),
    col=lambda k: (k.box((1.3, 1.3, 0.5), paint=AD), skullpost(k, 0, 0, 3.3)),
    torch=lambda k: fire(k, 0, 0, 1.5),
    floor=lambda k: k.floor('plain', F('#4e5a34', 0.35)), floor2=lambda k: k.floor('slabs', F('#6c7468'), F('#4a5248')), floor3=lambda k: k.floor('border', F('#66706a'), F('#2c6c68')),
    pine=lambda k: pine(k, 0, 0, 5.2), plum=lambda k: plum(k, 0, 0, 4.8), fern=lambda k: (k.fern(0, 0, 1.1, GRN, 8), k.fern(0.9, 0.3, 0.7, AMOS, 6)),
    urns=lambda k: (k.urn(0, 0, 1.5, ATE), k.urn(0.95, 0.35, 1.1, AD), k.urn(0.2, 1.0, 0.9, ATE)), drums=lambda k: (drum(k, 0, 0, 1.1), drum(k, 1.0, 0.4, 0.75)), pikes=lambda k: (k.pike(0, 0, 2.6, BRK), k.pike(0.7, 0.4, 2.0, BRK, lean=8), k.bones(4, 0.6, 0.2, -0.4)),
    stele=lambda k: (k.cyl(0.65, 0.5, 1.9, rot=(9, 0, 5), n=9, paint=AS), k.cyl(0.55, 0.08, 0.6, (0.1, 0.28, 1.85), rot=(9, 0, 5), n=9, paint=AD), k.rubble(4, 0.8, 1.2, AD, (0.15, 0.3))),
    eggs=lambda k: (k.eggs(5, 0.7, AEGG), k.fern(-0.8, 0.5, 0.5, AMOS, 5)), bones=lambda k: (k.bones(9, 0.8, 0, 0, 0.35, p=ABONE), k.skull(0.2, 0.1, 0, 1.3, p=ABONE)), mat=lambda k: (k.rug(2.4, 1.7, MAT, ROPE), k.urn(0.8, 0.4, 0.6, ATE)), bowl=lambda k: (k.cyl(0.5, 0.95, 0.4, (0, 0, 0.3), n=9, paint=BRK), k.cyl(0.4, 0.3, 0.32, n=8, paint=AD), k.flame(0, 0, 0.75, 0.42), k.lamp(0, 0, 6, '#ff9c40')))
@model
def za_gate(k):   # the city's gate: tusks of stone bent over the road, the great wall's towers behind, fires
    [(tusk(k, s * 4.6, -2.6, 5.4, -s * 1.9, 0.75), tusk(k, s * 5.0, 0.2, 6.6, -s * 2.2, 0.85), acourse(k, 2.6, 2.4, 3.6, 0, s * 3.9, 3.2), acourse(k, 2.0, 1.9, 1.9, 3.8, s * 3.9, 3.3), fret(k, s * 3.9, 1.96, 1.5, 0.9, 2), fire(k, s * 2.4, -3.0, 1.5)) for s in (-1, 1)]
    k.box((5.4, 1.5, 1.2), (0, 3.3, 4.6), paint=AS, jitter=0.05); k.box((5.5, 1.6, 0.4), (0, 3.3, 5.4), paint=ATE); mask(k, 0, 2.4, 4.6, 1.3, BRK); crown(k, 0, 2.9, 6.2, 1.1, FEAR, OCHR)
@model
def za_gong(k):   # the yard before the great door: a matted stair up to the gong that wakes the city
    acourse(k, 8.4, 3.6, 1.9, 0, 0, 2.4); ramp(k, 2.6, 2.1, 0.55, 2.9); gong(k, 0, 2.6, 1.15, 2.1); [(fire(k, s * 3.3, 1.7, 1.2, 2.1), fret(k, s * 2.9, 0.58, 0.4, 0.85, 2), rail(k, (s * 1.7, 0.8, 2.1), (s * 4.0, 0.8, 2.1)), k.pike(s * 4.7, -1.2, 3.0, BRK), k.urn(s * 3.6, -0.8, 1.3, ATE)) for s in (-1, 1)]
@model
def za_eagle(k):   # Akil'zon's platform, open to the storm: his god's head over spread wings of stone, blue feathers on poles
    k.cyl(5.2, 5.5, 0.35, (0, -0.4, 0), n=8, paint=AD); k.cyl(4.6, 4.8, 0.35, (0, -0.4, 0.3), n=8, paint=AS); ring(k, 3.8, 0.7, 0.16, ATE, 0, -0.4, 8); ring(k, 2.0, 0.7, 0.12, ATE, 0, -0.4, 8); acourse(k, 3.0, 1.8, 2.2, 0.5, 0, 3.0); beastface(k, 0, 2.7, 4.0, 1.15, 'eagle')
    [([k.tube([(s * 1.0, 3.2, 3.4 - 0.3 * i), (s * (2.6 + 0.3 * i), 3.3, 5.6 - 0.75 * i), (s * (4.9 - 0.25 * i), 3.4, 5.9 - 1.15 * i)], [0.3, 0.42, 0.05], (AS, FEAT)[i % 2], n=4, flat=(1, 0.35)) for i in range(4)], k.box((0.2, 0.2, 3.8), (s * 4.8, -1.6, 0), paint=BRK), crown(k, s * 4.8, -1.6, 3.6, 0.6, FEAT, OCHR), fire(k, s * 3.3, 0.8, 1.2, 0.6)) for s in (-1, 1)]
@model
def za_bear(k):   # Nalorakk's: the bear god's head at the top of a matted stair, tusks and claw-scored posts round it
    acourse(k, 6.4, 3.4, 1.6, 0, 0, 2.5); ramp(k, 2.2, 1.8, 0.75, 2.5); acourse(k, 3.4, 1.8, 1.0, 1.8, 0, 3.0); beastface(k, 0, 2.6, 4.2, 1.45, 'bear')
    [(tusk(k, s * 4.4, 1.6, 5.0, -s * 1.5, 0.6), skullpost(k, s * 2.7, 1.5, 1.6) if 0 else fire(k, s * 2.5, 1.4, 1.1, 1.8), k.box((0.6, 0.6, 2.6), (s * 3.9, -1.4, 0), paint=BRK, taper=0.8), [k.box((0.1, 0.1, 1.0), (s * 3.9 + 0.16 * j, -1.72, 1.0), rot=(0, 14, 0), paint=ABONE) for j in (-1, 0, 1)], k.bones(4, 0.7, s * 2.6, -2.2, 0.3, p=ABONE)) for s in (-1, 1)]
@model
def za_pool(k):   # the temple on the water: the drowned stair, a green idol over a basin, rope rails
    k.box((7.4, 5.6, 0.5), (0, 0, 0), paint=AS, jitter=0.05); k.box((6.6, 4.8, 0.12), (0, 0, 0.5), paint=AD); k.box((3.4, 2.6, 0.06), (0, 0, 0.62), paint=ATE); acourse(k, 1.9, 1.7, 1.0, 0.6, 0, 0.6); k.disc(0.7, (0, 0.6, 1.86), n=10, paint=AWAT)
    k.ball(0.75, (0, 0.6, 2.5), scale=(1, 0.95, 1.15), paint=GRN, sub=2); k.box((0.9, 0.3, 0.2), (0, 0.0, 2.45), paint=BLACK); [(k.ball(0.14, (q * 0.3, -0.08, 2.8), paint=G('#ffe060', 0.7)), k.tube([(q * 0.3, 0.6, 3.1), (q * 0.9, 0.6, 3.5)], [0.2, 0.02], GRN, n=4)) for q in (-1, 1)]
    [(rail(k, (s * 3.6, -2.7, 0.5), (s * 3.6, 2.7, 0.5), 4), rail(k, (s * 1.3, 2.7, 0.5), (s * 3.6, 2.7, 0.5), 2), fire(k, s * 3.0, -2.2, 1.4, 0.5), fire(k, s * 3.0, 2.0, 1.4, 0.5)) for s in (-1, 1)]
@model
def za_hatchery(k):   # Jan'alai's: the dragonhawk god over two clutches of glowing eggs
    k.dais(5.6, 3.0, 1.2, 0, 2.2, AS, 3); k.box((5.7, 0.2, 0.3), (0, 0.72, 0.85), paint=ATE); acourse(k, 2.4, 1.6, 1.4, 1.2, 0, 2.7); beastface(k, 0, 2.4, 3.8, 1.1, 'dragonhawk'); [k.tube([(s * 0.9, 2.7, 3.5), (s * 2.4, 2.8, 5.2 - i * 0.6), (s * (3.9 - 0.4 * i), 2.9, 4.9 - i * 1.0)], [0.2, 0.55, 0.04], (FEAR, PLUM, GRN)[i], n=4, flat=(1, 0.3)) for i in range(3) for s in (-1, 1)]
    [(k.cyl(1.7, 1.8, 0.35, (s * 3.8, -1.2, 0), n=9, paint=AD), k.cyl(1.4, 1.4, 0.1, (s * 3.8, -1.2, 0.35), n=9, paint=AMOS), k.eggs(8, 1.0, AEGG, s * 3.8, -1.2, (0.45, 0.75), G('#ff9030', 0.5)), k.lamp(s * 3.8, -1.2, 5, '#ffb050'), fire(k, s * 1.9, 0.9, 1.0, 1.2)) for s in (-1, 1)]
@model
def za_lynx(k):   # Halazzi's: the lynx god's head over a pool, two seated cats of stone beside it
    k.cyl(3.0, 3.2, 0.5, (0, -0.8, 0), n=8, paint=AS); k.disc(2.6, (0, -0.8, 0.53), n=8, paint=AWAT); ring(k, 2.8, 0.55, 0.16, ATE, 0, -0.8, 8); acourse(k, 4.6, 1.8, 1.7, 0, 0, 3.1); beastface(k, 0, 2.6, 3.2, 1.35, 'lynx'); k.tube([(0, 0.7, 2.2), (0, 0.2, 1.8), (0, 0.0, 0.6)], [0.16, 0.2, 0.3], AWAT, n=6)
    [(cat(k, s * 3.9, 0.6, 0, 1.0, AS, None, -s * 14), fire(k, s * 2.7, 3.0, 1.2, 1.9), k.fern(s * 3.4, -2.6, 0.8, GRN, 7)) for s in (-1, 1)]
@model
def za_hex(k):   # the Hex Lord's: his fire bowl before a fan of feathered shields, skull pillars, hexes burning green on the floor
    k.dais(6.4, 3.0, 0.7, 0, 2.0, AD, 2); k.cyl(0.8, 1.7, 0.6, (0, 1.0, 0.9), n=10, paint=BRK); k.cyl(0.7, 0.5, 0.35, (0, 1.0, 0.6), n=8, paint=AD); k.flame(0, 1.0, 1.5, 0.8); k.lamp(0, 0, 9, '#ff9a48'); ring(k, 3.0, 0.08, 0.14, HEX, 0, -1.4, 8); [k.tube([(x * 0.35, -1.4 + y * 0.35, 0.08), (x, -1.4 + y, 0.08)], 0.09, HEX, n=3) for x, y, d in around(8, 2.9)]
    [at(k, 0, 3.0, 0, lambda t=t, i=i: (k.box((0.16, 0.16, 3.0), (math.sin(t) * 1.5, 0.1, 1.2 + math.cos(t) * 0.6), rot=(0, math.degrees(t), 0), paint=BRK), k.ball(1, (math.sin(t) * 2.7, 0, 1.5 + math.cos(t) * 2.7), scale=(0.55, 0.18, 0.9), rot=(0, math.degrees(t), 0), paint=(FEAR, OCHR)[i % 2], sub=2), k.ball(0.2, (math.sin(t) * 2.7, -0.2, 1.5 + math.cos(t) * 2.7), paint=ABONE))) for i, t in enumerate((-1.1, -0.55, 0, 0.55, 1.1))]
    [(skullpost(k, s * 4.4, 1.6, 3.6), k.bones(6, 0.8, s * 3.4, -0.4, 0.4, p=ABONE), k.urn(s * 4.6, -1.2, 1.4, ATE)) for s in (-1, 1)]
@model
def za_court(k):   # Zul'jin's: his seat under all four gods, the Amani's banners, the gate of the last stair
    acourse(k, 9.0, 3.4, 1.3, 0, 0, 2.6); ramp(k, 2.4, 1.5, 0.9, 2.2); k.box((1.8, 1.4, 0.8), (0, 2.6, 1.5), paint=BRK); k.box((1.9, 0.5, 3.4), (0, 3.4, 1.5), paint=BRK, taper=1.2); k.box((1.3, 1.0, 0.2), (0, 2.4, 2.3), paint=FEAR); [horn(k, [(s * 0.9, 3.3, 3.6), (s * 1.9, 3.1, 4.6), (s * 1.5, 2.9, 5.9)], 0.26, ABONE) for s in (-1, 1)]; crown(k, 0, 3.4, 4.6, 1.0, PLUM, FEAR)
    [(acourse(k, 1.4, 1.3, 1.1, 1.5, x, 3.4, False), beastface(k, x, 3.1, 3.3, 0.66, g), k.cyl(0.4, 0.4, 0.01, (x, 3.1, 2.6), n=6, paint=AD)) for x, g in ((-3.7, 'eagle'), (-2.1, 'bear'), (2.1, 'lynx'), (3.7, 'dragonhawk'))]; [(tusk(k, s * 5.3, 0.4, 5.6, -s * 1.7, 0.65), fire(k, s * 2.4, -1.2, 1.4), k.pike(s * 4.2, -1.8, 3.0, BRK), gong(k, s * 4.6, -3.0, 0.7) if s > 0 else drum(k, s * 4.4, -3.0, 1.4)) for s in (-1, 1)]
