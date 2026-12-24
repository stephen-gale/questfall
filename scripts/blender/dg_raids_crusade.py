# The Trial of the Crusader: the Argent Coliseum dressed for the raid (every people's stands and colours round the sand, the pens the
# beasts come out of, the warlock's circle, the light and dark halls of the Val'kyr), and the icy cavern of Azjol-Nerub its floor falls
# through to. As dg_raids.py: `tcr_*`, walls and furniture first, then the set pieces. (The cavern's own walls, posts and rubble are
# `wall_d`, `wall_e`, and `_ice`: src/engine/dungeons.ts `kin`.)
from dungeonkit import *
from dg_outland import ring, around, at, horn
from dg_halls import F, torch
from dg_ulduar import GREEN, BLU, TC, TCD, TCW, WHI, ARG, sun, tourney, shield, jag, SAS

HOR = P('#8a1c14', top='#c43a28', soft=True, dark=0.7); HOB = P('#2a2422', top='#4e4642', blotch=0.3); TAW = P('#7a5834', top='#b08a58', blotch=0.4); SNOB = P('#b8c8d4', top='#f0f6fa', dark=0.7, soft=True, blotch=0.15)
CI = P('#4a6c8c', top='#a4cce4', up=0.45, blotch=0.4, var='#365474'); CID = P('#22364c', top='#46688a', blotch=0.35); ICL = G('#a8e4ff', 0.3, '#5c98c4'); VIO = G('#a060f0', 0.5, '#4a2880'); FELG = G('#80ff40', 0.5, '#3a8820'); LIT = G('#fff0b8', 0.6, '#d8b460'); DRK = G('#8a58e8', 0.55, '#402470'); NIGHT = P('#241e38', top='#46406a', blotch=0.3); SILK = P('#a8a8b0', top='#e4e4ec', dark=0.75)

wt = lambda k: (k.wall(TC, TCD, 2.6), [k.box((0.4, 0.45, 3.0), (s * 1.8, -0.35, 0), paint=TCW) for s in (-1, 1)], k.box((4.0, 0.45, 0.3), (0, -0.35, 2.6), paint=TCW))
def tiers(k, cloth):      # a stretch of wall that is a grandstand: three steps of bench with a cloth over the front rail
    [(k.box((4.0, 0.9, 0.55 + 0.6 * i), (0, -1.2 + 0.85 * i, 0), paint=TCD if i % 2 else TC), k.box((3.8, 0.5, 0.12), (0, -1.25 + 0.85 * i, 0.55 + 0.6 * i), paint=TCW)) for i in range(3)]; k.box((4.0, 0.3, 3.2), (0, 1.0, 0), paint=TCD); [k.box((0.3, 0.3, 3.7), (s * 1.85, 0.8, 0), paint=TCW) for s in (-1, 1)]; k.box((1.9, 0.07, 0.95), (0, -1.68, 0.0), paint=cloth); k.dia(0.42, 0, -1.74, 0.5, GOLD, 0.06)
def cave(k, h, seed): [k.rock(r, (x, 0.15, z), paint=c, scale=(1.1, 0.7, sz), sink=0.2) for x, z, r, sz, c in ((-1.4, 0, 1.1, h, CI), (0.0, 0, 1.2, h * 1.15, CID), (1.35, 0, 1.1, h * 0.95, CI))]; [k.crystal(x, -0.5, q, 0.24, ICL, l, 270) for x, q, l in ((-0.7, 1.3, 14), (0.8, 0.9, 20))]
KIT = dict(
    wall_a=lambda k: (wt(k), k.box((1.6, 0.08, 2.0), (0, -0.44, 0.5), paint=WHI), sun(k, 0, -0.55, 1.5, 0.75)), wall_b=lambda k: tiers(k, BLU), wall_c=lambda k: tiers(k, HOR),
    wall_d=lambda k: cave(k, 1.7, 1), wall_e=lambda k: (cave(k, 1.5, 2), [k.tube([(s * 0.3, -0.7, 3.0), (s * 0.9, -0.95, 1.6), (s * 1.6, -0.9, 0.2)], 0.09, SILK, n=5) for s in (-1, 1)]),
    low=lambda k: (k.low(TC, TCD, 0.8), k.box((4.0, 0.2, 0.2), (0, 0, 1.0), paint=TCW)), low_ice=lambda k: [k.rock(0.6, (x, 0, 0), paint=c, scale=(1.4, 0.8, z), sink=0.3) for x, z, c in ((-1.4, 0.8, CI), (-0.4, 1.0, CID), (0.6, 0.75, CI), (1.5, 0.95, CID))],
    col=lambda k: (k.col(0, 0, 3.8, 0.45, TC, TCD, n=8), k.box((0.9, 0.06, 1.8), (0, -0.62, 1.8), paint=WHI), sun(k, 0, -0.7, 2.7, 0.45)), col_ice=lambda k: (k.rock(0.9, (0, 0, 0), paint=CID, scale=(1, 1, 1.6), sink=0.2), k.crystal(0, -0.3, 3.4, 0.5, ICL, 6, 200), k.crystal(0.5, -0.3, 2.2, 0.34, ICL, 18, 330)),
    torch=torch(IRON, GOLD, '#ffc070'), torch_ice=lambda k: (k.cluster(0, 0, 0.8, ICL, 5), k.lamp(0, 0, 7, '#90d8ff')),
    floor=lambda k: k.floor('slabs', F('#6e675c', 0.14), F('#544e46')), floor2=lambda k: k.floor('diamond', F('#5c564e', 0.14), F('#7e7462', 0.12)), floor_ice=lambda k: k.floor('plates', F('#6c94b0', 0.14), F('#4c7090')), floor2_ice=lambda k: k.floor('border', F('#5c84a4', 0.14), F('#8cb4cc')), floor3=lambda k: k.floor('runner', F('#6e675c', 0.14), F('#2e4a7c', 0.12), F('#b08a3c')),
    # ---- what stands about ----
    lances=lambda k: (k.rack(0, 0, TCW), [k.cyl(0.07, 0.03, 3.4, (x, 0.2, 0), rot=(-6, 0, 0), n=5, paint=(RED, WHI, BLU)[i]) for i, x in enumerate((-0.5, 0, 0.5))]),
    dummy=lambda k: (k.cyl(0.14, 0.12, 1.9, n=6, paint=TCW), k.box((1.5, 0.16, 0.16), (0, 0, 1.4), paint=TCW), k.ball(0.42, (0, 0, 1.3), scale=(1, 0.8, 1.3), paint=STRAW), k.ball(0.26, (0, 0, 2.05), paint=STRAW), shield(k, 0.5, -0.35, 1.3, 0.34, RED, GOLD)),
    hay=lambda k: (k.box((1.4, 0.8, 0.7), paint=STRAW), k.box((1.3, 0.8, 0.6), (0.2, 0.1, 0.7), rot=(0, 0, 14), paint=STRAW)), stores=lambda k: (k.barrel(-0.5, 0.1), k.crate(0.45, 0.2, 0.8), k.crate(0.4, 0.2, 0.5, z=0.8, rot=20), k.barrel(0.1, -0.6, s=0.7)),
    flag=lambda k: (k.cyl(0.5, 0.42, 0.4, n=8, paint=TCD), k.banner(0, 0, 4.0, 1.2, WHI, pole=TCW, mark=GOLD)), hflag=lambda k: (k.cyl(0.5, 0.42, 0.4, n=8, paint=HOB), k.banner(0, 0, 4.0, 1.2, HOR, pole=TCW, mark=HOB), [k.pike(s * 0.55, 0.1, 1.9, TCW, lean=8 * s) for s in (-1, 1)]),
    fire=lambda k: k.brazier(0, 0, GOLD), feed=lambda k: (k.box((1.9, 0.8, 0.5), paint=TCW), k.box((1.6, 0.55, 0.1), (0, 0, 0.46), paint=P('#6a1c18', top='#a83c30')), k.ribs(0, 0.9, 1.4, 0.7, n=4), k.bones(4, 0.4, 0.9, -0.5, 0.25)),
    pen=lambda k: (k.cage(0, 0, 2.4, 2.2, 2.3, IRON), k.box((2.2, 2.0, 0.12), paint=STRAW)), rune=lambda k: (k.cyl(0.3, 0.16, 1.7, n=5, paint=HOB), k.ball(0.24, (0, 0, 1.95), paint=FELG), k.disc(0.7, (0, 0, 0.03), paint=FELG, n=10), k.lamp(0, 0, 4, '#80ff40')),
    books=lambda k: (k.box((1.6, 0.8, 0.9), paint=TCW), k.box((0.6, 0.5, 0.12), (-0.3, 0, 0.9), rot=(0, 0, 14), paint=HOR), k.box((0.5, 0.4, 0.12), (-0.28, 0, 1.02), rot=(0, 0, -10), paint=NIGHT), k.candles(0.5, 0.0, 0.5, z=0.9)),
    light=lambda k: (k.col(0, 0, 2.2, 0.34, WHI, TC, n=8), k.ball(0.42, (0, 0, 2.75), paint=LIT), k.lamp(0, 0, 6, '#ffe8a0')), dark=lambda k: (k.col(0, 0, 2.2, 0.34, NIGHT, HOB, n=8), k.ball(0.42, (0, 0, 2.75), paint=DRK), k.lamp(0, 0, 5, '#9060ff')),
    ice=lambda k: (k.cluster(0, 0, 1.0, ICL, 6), k.ball(0.8, (0, 0, 0), scale=(1.4, 1.2, 0.3), paint=SNOB)), eggs=lambda k: (k.eggs(6, 0.9, SILK), k.ball(1.0, (0, 0, 0), scale=(1.3, 1.1, 0.16), paint=SILK)), cocoon=lambda k: (k.cocoon(0, 0, 2.1), k.cocoon(0.8, 0.3, 1.5, lean=14)), beams=lambda k: ([k.box((0.3, 0.3, L), (x, y, 0.1), rot=(a, 60, r), paint=TCW) for x, y, L, a, r in ((-0.8, 0, 2.8, 10, 20), (0.2, 0.5, 2.4, -20, 110), (0.6, -0.4, 2.0, 5, 200))], k.rubble(6, 0.3, 1.2, TC, (0.25, 0.5))), burrow=lambda k: (k.ball(1.3, (0, 0, 0), scale=(1.2, 1.1, 0.4), paint=CID, jitter=0.15), k.disc(0.62, (0, -0.35, 0.5), paint=HOB, n=10)), bones=lambda k: (k.ribs(0, 0, 2.2, 1.0, n=5), k.bones(5, 0.7, 0.6, -0.8, 0.3)))
def reg_(code, **k):
    for n, f in k.items(): f.__name__ = f'{code}_{n}'; model(f)
reg_('tcr', **KIT)

# ---- the set pieces, all square to the walls ----
@model
def tcr_gate(k):   # the champions' way in: a barbican of two drum towers, the crusade's sun over the portcullis
    k.arch(0, 1.6, 4.6, 4.6, TC, TCD, 1.4); [(k.cyl(1.6, 1.4, 6.2, (s * 4.2, 1.8, 0), n=12, paint=TC), k.cyl(1.75, 1.75, 0.5, (s * 4.2, 1.8, 6.0), n=12, paint=TCD), k.cyl(1.9, 0.05, 2.6, (s * 4.2, 1.8, 6.5), n=12, paint=BLU), k.ball(0.2, (s * 4.2, 1.8, 9.2), paint=GOLD), k.banner(s * 4.2, 0.1, 4.8, 1.5, WHI, pole=TCW, mark=GOLD)) for s in (-1, 1)]; [k.box((0.16, 0.2, 2.2), (-1.8 + i * 0.6, 1.5, 2.8), paint=IRON) for i in range(7)]; sun(k, 0, 0.7, 5.8, 1.6); [k.brazier(s * 2.6, -1.2, GOLD) for s in (-1, 1)]; k.lamp(0, -1, 9, '#ffd090')
@model
def tcr_star(k):   # the eight-pointed star of the crusade laid in the middle of the floor, its fist in the hub
    k.dais(13, 13, 0.16, p=TCD, round_=24); k.disc(6.0, (0, 0, 0.18), paint=F('#8e7c60'), n=30); ring(k, 5.8, 0.2, 0.18, GOLD); [k.group(ray(k, i), (0, 0, 0.2), (0, 0, i * 45)) for i in range(8)]; k.disc(1.9, (0, 0, 0.32), paint=TCD, n=8); k.disc(1.5, (0, 0, 0.36), paint=ARG, n=16); [k.box((0.34, 0.5, 0.08), (-0.54 + i * 0.36, 0.25, 0.37), paint=TCD) for i in range(4)]; k.box((1.42, 0.62, 0.08), (0, -0.3, 0.37), paint=TCD); [k.brazier(x, y, GOLD) for x, y, _ in around(4, 6.4, 0.785)]; k.lamp(0, 0, 10, '#ffe0a0')
def ray(k, i): m = k.mark(); L = 5.6 if i % 2 == 0 else 4.2; k.box((0.9, L * 0.45, 0.05), (0, L * 0.38, 0), paint=GOLD if i % 2 == 0 else WHI); k.box((0.64, 0.64, 0.05), (0, L * 0.62, 0), rot=(0, 0, 45), paint=GOLD if i % 2 == 0 else WHI); k.box((0.3, L * 0.36, 0.05), (0, L * 0.8, 0), paint=GOLD if i % 2 == 0 else WHI); return m
@model
def tcr_cages(k):   # the beasts' cage: a barred wagon of iron and timber as high as a house, its door hanging, chains and a feeding trough
    k.box((9.0, 5.0, 0.7), (0, 1.0, 0), paint=TCW); k.cage(0, 1.0, 8.4, 4.4, 4.6, IRON, gap=0.7, open_=True, z=0.7); [k.box((0.5, 0.5, 5.4), (sx * 4.3, 1.0 + sy * 2.3, 0.3), paint=TCW) for sx in (-1, 1) for sy in (-1, 1)]; [k.box((9.2, 0.4, 0.4), (0, 1.0 + s * 2.3, 5.3), paint=TCW) for s in (-1, 1)]; k.box((7.6, 3.6, 0.2), (0, 1.0, 0.7), paint=STRAW); [horn(k, [(s * 2.4, -1.5, 5.6), (s * 3.6, -1.9, 6.6), (s * 4.8, -2.0, 6.2), (s * 5.2, -2.1, 5.2)], 0.42, BONE) for s in (-1, 1)]; k.skull(0, -1.5, 5.8, 1.7, p=BONE); [k.chain((s * 4.3, -1.3, 4.6), (s * 5.2, -2.6, 0.2), r=0.1) for s in (-1, 1)]; k.bones(8, 1.0, 1.4, -2.6, 0.4); k.lamp(0, -2, 8, '#ffb870')
@model
def tcr_pit(k):   # where the worms come up: the boards burst, two mounds of frozen earth, acid in one hole and embers in the other
    for s, g, col in ((-1, FELG, '#80ff40'), (1, G('#ff7a28', 0.6), '#ff8030')): k.cyl(2.7, 1.9, 0.9, (s * 3.0, 0, 0), n=14, paint=CID); k.disc(1.75, (s * 3.0, 0, 0.93), paint=HOB, n=14); k.disc(1.2, (s * 3.0, 0, 0.96), paint=g, n=12); [k.rock(0.6, (s * 3.0 + x, y, 0.2), paint=CI if i % 2 else CID, scale=(1, 1, 0.9)) for i, (x, y, _) in enumerate(around(9, 2.5))]; [k.box((0.7, 0.18, 2.4), (s * 3.0 + x, y, 0.3), rot=(0, 34, r), paint=TCW) for x, y, r in around(7, 2.9, 0.3)]; k.lamp(s * 3.0, 0, 7, col)
    [k.crystal(x, 1.9, h, 0.36, ICL, 14, 80) for x, h in ((-0.4, 2.4), (0.4, 1.7))]
@model
def tcr_circle(k):   # the warlock's circle, that called up more than he meant to: a pentacle burning green, candles, a lectern, a torn gate over it
    k.dais(9.0, 9.0, 0.35, p=HOB, round_=20); ring(k, 4.0, 0.2, 0.36, FELG); ring(k, 2.5, 0.12, 0.36, FELG); pt = [(math.sin(i * 1.2566) * 3.9, -math.cos(i * 1.2566) * 3.9) for i in range(5)]
    for i in range(5): (x0, y0), (x1, y1) = pt[i], pt[(i + 2) % 5]; k.box((math.hypot(x1 - x0, y1 - y0), 0.18, 0.05), ((x0 + x1) / 2, (y0 + y1) / 2, 0.36), rot=(0, 0, math.degrees(math.atan2(y1 - y0, x1 - x0))), paint=FELG); k.candles(pt[i][0] * 1.08, pt[i][1] * 1.08, 0.5, HOB, z=0.35, lamp=False)
    [horn(k, [(s * 2.2, 3.2, 0.3), (s * 3.0, 3.4, 2.6), (s * 2.4, 3.3, 5.0), (s * 0.7, 3.2, 6.6)], 0.6, HOB) for s in (-1, 1)]; k.ball(1.7, (0, 3.35, 3.1), scale=(1, 0.12, 1.5), paint=FELG); k.box((0.9, 0.7, 1.2), (-3.4, -3.4, 0), paint=TCW); k.box((1.1, 0.8, 0.1), (-3.4, -3.45, 1.25), rot=(24, 0, 0), paint=HOR); k.lamp(0, 0, 12, '#80ff40')
@model
def tcr_horde(k):   # the Horde's stand: the Warchief's seat among tusks and red banners, a war drum either side
    k.box((10.0, 3.4, 1.8), (0, 1.8, 0), paint=TC); [k.box((3.0, 0.5, 1.8 - 0.36 * i), (0, -0.1 - 0.45 * i, 0), paint=TCD) for i in range(1, 5)]; k.box((10.2, 0.3, 0.8), (0, 0.2, 1.8), paint=TCW); k.throne(0, 2.2, HOB, TCD, HOR, 1.15, 3.2, z=1.8); [horn(k, [(s * 1.4, 2.6, 1.8), (s * 2.6, 2.4, 3.6), (s * 2.7, 2.0, 5.4), (s * 1.6, 1.6, 6.6)], 0.42, BONE) for s in (-1, 1)]; [k.banner(s * 3.9, 0.1, 5.6, 1.7, HOR, pole=TCW, mark=HOB) for s in (-1, 1)]
    [(k.cyl(0.9, 1.1, 1.3, (s * 3.9, -1.6, 0.2), n=10, paint=TCW), k.cyl(1.05, 1.05, 0.12, (s * 3.9, -1.6, 1.5), n=10, paint=TAW), k.box((0.12, 0.12, 1.1), (s * 3.6, -1.7, 1.6), rot=(60, 0, 20 * s), paint=WOOD)) for s in (-1, 1)]; k.lamp(0, 0, 9, '#ffa060')
@model
def tcr_alliance(k):   # the Alliance's stand, blue and gold, a lion's shield over the seat
    k.box((10.0, 3.4, 1.8), (0, 1.8, 0), paint=TC); [k.box((3.0, 0.5, 1.8 - 0.36 * i), (0, -0.1 - 0.45 * i, 0), paint=TCD) for i in range(1, 5)]; k.box((10.2, 0.3, 0.8), (0, 0.2, 1.8), paint=TCW); k.throne(0, 2.2, GOLD, TCD, BLU, 1.15, 3.2, z=1.8); shield(k, 0, 1.4, 5.7, 1.0, BLU, GOLD); [(k.banner(s * 3.9, 0.1, 5.6, 1.7, BLU, pole=TCW, mark=GOLD), k.statue(s * 2.6, -1.5, 3.0, TC, TCD, rot=0)) for s in (-1, 1)]; k.lamp(0, 0, 9, '#ffe0a0')
@model
def tcr_racks(k): [k.rack(x, 1.8, TCW, w=2.4) for x in (-3.0, 0, 3.0)]; [(shield(k, x, -1.4, 0.8, 0.7, c, GOLD), k.box((0.2, 0.2, 1.0), (x, -1.2, 0), paint=TCW)) for x, c in ((-3.0, RED), (-1.0, BLU), (1.0, GREEN), (3.0, WHI))]; k.box((9.4, 0.16, 0.9), (0, 0.2, 0.7), paint=WHI); [k.box((1.0, 0.18, 0.9), (-4.0 + i * 2.0, 0.2, 0.7), paint=RED if i % 2 else BLU) for i in range(5)]; [k.cyl(0.12, 0.1, 1.9, (-4.5 + i * 2.25, 0.2, 0), n=6, paint=TCW) for i in range(5)]; [tourney(k, s * 5.0, 1.6, 4.8, RED if s > 0 else BLU, GOLD) for s in (-1, 1)]
@model
def tcr_twins(k):   # light and dark: two winged pillars, white and night, a well between that is half of each
    k.dais(9.0, 5.6, 0.5, 0, 0.4, TCD, 2)
    for s, p, g, c in ((-1, WHI, LIT, '#ffe8a0'), (1, NIGHT, DRK, '#9060ff')): k.box((1.6, 1.6, 1.0), (s * 3.2, 0.9, 0.5), paint=p); k.cyl(0.7, 0.5, 3.6, (s * 3.2, 0.9, 1.5), n=8, paint=p); k.ball(0.75, (s * 3.2, 0.9, 5.7), paint=g); [k.tube([(s * 3.2 + q * 0.5, 1.1, 3.2 + 0.4 * i), (s * 3.2 + q * (1.5 + 0.1 * i), 1.2, 4.0 + 0.6 * i), (s * 3.2 + q * (1.3 + 0.1 * i), 1.1, 5.4 + 0.75 * i)], [0.26, 0.2, 0.04], p, n=5) for q in (-1, 1) for i in range(3)]; k.lamp(s * 3.2, 0, 9, c)
    k.cyl(1.7, 1.5, 0.9, (0, -0.2, 0.5), n=14, paint=TC); k.box((1.2, 2.2, 0.06), (-0.62, -0.2, 1.4), paint=LIT); k.box((1.2, 2.2, 0.06), (0.62, -0.2, 1.4), paint=DRK)
@model
def tcr_fall(k):   # where the coliseum's floor came down: a hill of its boards and stones on the ice, a banner still up, light falling from the hole
    k.ball(3.8, (0, 0.6, 0), scale=(1.2, 0.95, 0.42), paint=CID, sub=2, jitter=0.25); [k.box((0.9, 0.22, k.u(2.6, 4.4)), (x * 0.8, y * 0.7 + 0.6, 0.5), rot=(k.u(-30, 30), k.u(30, 75), r), paint=TCW) for x, y, r in around(11, 2.6)]; k.rubble(16, 1.0, 4.6, TC, (0.4, 0.95)); k.col(-2.2, 1.4, 3.0, 0.5, TC, TCD, broken=True, z=0.6); k.fallen(2.4, -1.6, 3.6, 0.45, TC, rot=24); k.banner(1.2, 1.0, 4.8, 1.4, WHI, pole=TCW, mark=GOLD, torn=True); k.box((2.6, 2.6, 0.2), (0.4, 0.2, 1.5), rot=(12, -9, 30), paint=ARG); k.lamp(0, 0, 11, '#ffe8c0')
@model
def tcr_burrow(k):   # the nerubians' way through: a throat of ice webbed shut, holes in the walls of it, silk
    [k.rock(1.5, (s * 3.4, 1.0, 0), paint=CID if s > 0 else CI, scale=(1, 1, 2.6), sink=0.2) for s in (-1, 1)]; k.rock(1.6, (0, 1.4, 5.0), paint=CI, scale=(2.4, 0.9, 0.7), sink=0); [k.disc(0.8, (s * 3.3, -0.55, 1.6 + 0.9 * (s > 0)), rot=(90, 0, 0), paint=HOB, n=12) for s in (-1, 1)]; [k.web((s * 2.6, 0.4, 0.3), (s * 2.5, 0.6, 5.0), (s * -0.3, 0.5, 5.2), 6) for s in (-1, 1)]; [k.cocoon(x, -1.2, h, lean=l) for x, h, l in ((-2.0, 2.4, 6), (2.3, 1.9, -8))]; k.eggs(8, 1.2, SILK, 0.6, -2.0); k.lamp(0, -1, 8, '#90c8ff')
@model
def tcr_nest(k):   # the traitor king's: a hole in the ice as wide as a house, ringed with spikes of his own shell, eggs and the frost sphere's light about it
    k.cyl(4.6, 3.6, 1.0, n=18, paint=CID); k.disc(3.4, (0, 0, 1.03), paint=HOB, n=18); k.disc(2.3, (0, 0, 1.07), paint=VIO, n=16); [horn(k, [(x, y, 0.4), (x * 1.18, y * 1.18, 2.0), (x * 1.0, y * 1.0, 3.6), (x * 0.66, y * 0.66, 4.6)], 0.42, NIGHT) for x, y, _ in around(8, 3.9, 0.4)]; [k.crystal(x, y, 1.8, 0.34, ICL, 20, r) for x, y, r in around(8, 4.6, 0.0)]; [k.eggs(5, 0.7, SILK, s * 5.2, -1.6) for s in (-1, 1)]; k.lamp(0, 0, 12, '#a080ff')
