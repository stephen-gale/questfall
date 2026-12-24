# The Black Temple, as dg_raids.py; the rooms are in scripts/wow-maps/outland/dungeons.txt.
# (bt): the draenei's temple blackened: slate-green stone under horned black iron, fel fire in the bowls, chains, and in the
# upper halls the violet silks and gilt of those who took it over.
from dungeonkit import *
from dg_halls import reg, F
from dg_outland import ring, around, at, horn, star, GRY, GRYD

BS = P('#38443f', top='#66766c', blotch=0.4, var='#2c3444', freq=0.7); BSD = P('#1c2422', top='#3a4642', blotch=0.35); BI = P('#24222c', top='#565464', up=0.4, var='#30242c'); FG = G('#8cff48', 0.65, '#3cb020'); FW = G('#2c9050', 0.4); VS = P('#4a1c66', top='#8a48b0', dark=0.65, blotch=0.15, soft=True); AU = P('#94641c', top='#f4bc4c', up=0.4); RD = P('#6c1418', top='#b83430', dark=0.65, soft=True); SOUL = G('#70e0ff', 0.7); PCR = G('#c070ff', 0.6); PDK = G('#5c2a88', 0.35); HID = P('#5a4230', top='#96724e', blotch=0.4)
def claws(k, x, y, z, s=1.0, p=BI, n=4, r=0.7): [horn(k, [(x + math.cos(a) * r * s, y + math.sin(a) * r * s, z), (x + math.cos(a) * r * 1.5 * s, y + math.sin(a) * r * 1.5 * s, z + 0.7 * s), (x + math.cos(a) * r * 0.8 * s, y + math.sin(a) * r * 0.8 * s, z + 1.6 * s)], 0.15 * s, p, 5) for a in [i / n * 6.2832 + 0.4 for i in range(n)]]
def felbowl(k, x, y, s=1.0): k.cyl(0.6 * s, 0.4 * s, 0.35 * s, (x, y, 0), n=8, paint=BSD); k.cyl(0.2 * s, 0.26 * s, 0.9 * s, (x, y, 0.3 * s), n=6, paint=BI); k.cyl(0.35 * s, 0.75 * s, 0.45 * s, (x, y, 1.1 * s), n=8, paint=BI); claws(k, x, y, 1.3 * s, 0.55 * s, BI, 4, 1.2); k.flame(x, y, 1.5 * s, 0.75 * s, FG); k.lamp(x, y, 6, '#80ff50')
def bwall(k): k.wall(BS, BSD, 3.6); k.box((4.05, 0.86, 0.2), (0, 0, 3.15), paint=BI); [horn(k, [(s * 1.75, -0.3, 0), (s * 1.95, -0.9, 1.5), (s * 1.5, -0.95, 2.9), (s * 1.0, -0.7, 4.4)], 0.34, BI, 6) for s in (-1, 1)]
reg('bt',
    wall_a=lambda k: (bwall(k), k.box((1.7, 0.2, 2.4), (0, -0.36, 0.5), paint=BSD), k.dia(0.5, 0, -0.5, 1.75, FG), [k.box((0.14, 0.2, 2.2), (x, -0.46, 0.6), paint=BI) for x in (-0.7, 0.7)], k.lamp(0, -1.2, 4, '#70f050')),
    wall_b=lambda k: (bwall(k), k.banner(0, -0.5, 3.3, 1.5, VS, BI), k.dia(0.3, 0, -0.62, 2.1, PCR)),
    wall_c=lambda k: (bwall(k), [k.chain((s * 1.2, -0.5, 3.1), (s * 0.3, -0.5, 1.2 + 0.4 * s), BI) for s in (-1, 1)], k.box((2.2, 0.24, 0.9), (0, -0.38, 0.3), paint=BI), [horn(k, [(-0.9 + 0.6 * i, -0.45, 1.1), (-0.9 + 0.6 * i, -0.8, 1.5), (-0.9 + 0.6 * i, -0.65, 2.1)], 0.13, BI, 5) for i in range(4)]),
    low=lambda k: (k.low(BS, BSD, 0.65), [horn(k, [(-1.6 + 0.8 * i, 0, 0.6), (-1.6 + 0.8 * i, -0.2, 1.0), (-1.6 + 0.8 * i, -0.1, 1.5)], 0.13, BI, 5) for i in range(5)]),
    col=lambda k: (k.cyl(1.05, 0.8, 0.6, n=8, paint=BSD), k.cyl(0.62, 0.5, 3.4, (0, 0, 0.5), n=8, paint=BS), [k.cyl(0.68, 0.64, 0.2, (0, 0, z), n=8, paint=BI) for z in (1.1, 2.4)], k.cyl(0.6, 1.0, 0.45, (0, 0, 3.8), n=8, paint=BI), claws(k, 0, 0, 0.5, 1.1, BI, 4)),
    torch=lambda k: felbowl(k, 0, 0, 0.8),
    floor=lambda k: k.floor('plates', F('#46544c'), F('#38443e')), floor2=lambda k: k.floor('round', F('#46544c'), F('#5a3c6c')), floor3=lambda k: k.floor('runner', F('#46544c', 0.1), F('#4c2464', 0.12), F('#a87c38')),
    bones=lambda k: (k.bones(9, 0.9, 0, 0, 0.35), k.skull(0.2, 0.1, 0, 1.6, horns=True)),
    cage=lambda k: (k.cage(0, 0, 1.6, 1.6, 2.2, BI), k.bones(3, 0.4, 0, 0, 0.3)),
    rack=lambda k: k.rack(0, 0, WOOD_D, BI),
    urn=lambda k: (k.urn(-0.4, 0, 1.0, BSD), k.urn(0.45, 0.25, 0.75, AU)),
    pipe=lambda k: (k.pipe([(-1.4, 0, 0.35), (0.4, 0, 0.35), (0.4, 0, 1.5)], 0.3, BI, BSD), k.disc(0.6, (0.4, -0.7, 0.03), n=10, paint=FW)),
    anvil=lambda k: (k.cyl(0.4, 0.5, 0.6, n=6, paint=WOOD_D), k.box((1.2, 0.5, 0.35), (0, 0, 0.6), paint=BI), k.crate(1.0, 0.4, 0.7), k.bone(-0.8, 0.2, 0.8)),
    dummy=lambda k: (k.cyl(0.5, 0.4, 0.15, n=8, paint=WOOD_D), k.cyl(0.1, 0.1, 1.9, n=6, paint=WOOD), k.box((1.5, 0.14, 0.14), (0, 0, 1.3), paint=WOOD), k.ball(0.36, (0, 0, 1.2), scale=(0.9, 0.7, 1.3), paint=HID), k.ball(0.22, (0, 0, 1.9), paint=HID)),
    drape=lambda k: ([k.box((0.12, 0.12, 2.8), (x, 0, 0), paint=AU) for x in (-1.2, 1.2)], k.box((2.6, 0.1, 0.12), (0, 0, 2.7), paint=AU), [k.box((0.7, 0.1, 2.4), (x, 0, 0.3), paint=VS, taper=1.25) for x in (-0.75, 0.75)]),
    cushion=lambda k: (k.rug(2.2, 1.8, RD, AU), [k.ball(0.36, (x, y, 0.2), scale=(1.2, 0.9, 0.5), paint=p, sub=2) for x, y, p in ((-0.5, 0.2, VS), (0.45, 0.35, RD), (0.1, -0.4, AU))]),
    soul=lambda k: (k.cyl(0.5, 0.3, 0.3, n=8, paint=BSD), claws(k, 0, 0, 0.2, 0.7, BI, 4, 0.5), k.ball(0.28, (0, 0, 1.0), scale=(1, 1, 1.35), paint=SOUL, sub=2), k.lamp(0, 0, 4, '#70d8ff')),
    crystal=lambda k: (k.cluster(0, 0, 0.95, PCR, 5, G('#e0b0ff', 0.6)), k.lamp(0, 0, 4, '#c080ff')))
@model
def bt_sewer(k):   # the grate the raiders come in by: a great drain's mouth with its bars bent
    k.cyl(3.4, 3.6, 0.25, (0, -0.4, 0), n=20, paint=BSD); k.disc(2.9, (0, -0.4, 0.27), n=20, paint=FW); k.arch(0, 1.6, 5.4, 5.2, BS, BSD, 1.4, 0, 9); [k.tube([(x, 0.9, 0.2), (x + b, 0.4, 2.0), (x, 0.9, 4.2 - 0.25 * x * x)], 0.13, BI, n=5) for x, b in ((-2.0, 0), (-1.2, -0.5), (1.2, 0.6), (2.0, 0))]; [horn(k, [(s * 3.2, 1.0, 0), (s * 4.0, 0.2, 2.6), (s * 3.4, 0.2, 5.0), (s * 2.4, 0.6, 6.6)], 0.5, BI, 6) for s in (-1, 1)]; [k.pipe([(s * 4.6, 1.6, 0.5), (s * 3.4, 1.6, 0.5)], 0.45, BI, BSD) for s in (-1, 1)]; k.lamp(0, -1, 9, '#60e890')
@model
def bt_pool(k):   # Naj'entus's: his spine-stuck shell throne over the green water
    SHL = P('#a8a08a', top='#ece4cc', smooth=True, blotch=0.25); k.dais(8.0, 4.2, 0.8, 0, 1.0, BS, 2); [k.tube([(0, 2.2, 1.0), (math.sin(a) * 1.5, 2.3, 1.4 + math.cos(a) * 1.7), (math.sin(a) * 2.9, 2.1, 1.5 + math.cos(a) * 3.3)], [0.3, 0.48, 0.2], SHL, n=6) for a in [-1.3 + 0.325 * i for i in range(9)]]; k.box((2.2, 1.4, 0.7), (0, 1.3, 0.8), paint=BI)
    [horn(k, [(x, y, 0), (x * 1.05, y - 0.3, 1.4), (x * 1.1, y - 0.8, 2.9)], 0.24, P('#c83830', top='#ff8870'), 5) for x, y in ((-4.4, 0), (-3.6, -1.4), (3.8, -1.2), (4.6, 0.4))]; [felbowl(k, s * 3.4, 1.4, 0.9) for s in (-1, 1)]; k.lamp(0, -1, 10, '#60f0a0')
@model
def bt_yard(k):   # the courtyard: a fel reaver's forge gate, siege arms, the drill ground's standards
    k.cyl(4.6, 4.8, 0.2, (0, -0.8, 0), n=24, paint=BSD); ring(k, 4.4, 0.24, 0.16, BI, 0, -0.8, 30); star(k, 4.0, 0.22, 0.1, FG, 7, 0, -0.8); [(k.box((1.6, 1.8, 5.0), (s * 4.4, 2.0, 0), paint=BS, taper=0.8), claws(k, s * 4.4, 2.0, 4.6, 1.3, BI, 4), k.banner(s * 4.4, 0.9, 4.4, 1.3, RD, BI)) for s in (-1, 1)]; k.arch(0, 2.2, 7.0, 6.4, BI, BSD, 1.0, 0, 9, pointed=True); [k.pike(x, -4.6, 2.6, WOOD_D) for x in (-3.6, -2.4, 2.4, 3.6)]; k.lamp(0, 0, 12, '#80ff58')
@model
def bt_pens(k):   # where the Dragonmaw break their drakes: a ring of stakes and chain, a hide tent, eggs
    [(k.box((0.4, 0.4, 2.6), (x, y, 0), rot=(0, 0, d), paint=WOOD_D, taper=0.6), horn(k, [(x, y, 2.4), (x * 1.08, y * 1.08, 2.9), (x * 0.98, y * 0.98, 3.6)], 0.16, BONE, 5)) for x, y, d in around(9, 3.6, 0.7) if y > -3]; [k.chain((x, y, 2.2), (x * 0.3, y * 0.3, 0.3), BI) for x, y, _ in around(4, 3.5, 0.75)]; k.eggs(6, 1.2, P('#6a3cb0', top='#b090ff'), 0, 0, (0.35, 0.55)); [k.tube([(s * 2.2, 5.4, 0), (s * 1.4, 4.9, 2.4), (0, 4.8, 3.6)], 0.16, BONE, n=5) for s in (-1, 1)]; k.box((3.8, 1.6, 0.12), (-0.95, 5.0, 2.4), rot=(0, -40, 0), paint=HID); k.box((3.8, 1.6, 0.12), (0.95, 5.0, 2.4), rot=(0, 40, 0), paint=HID); k.lamp(0, 0, 9, '#b088ff')
@model
def bt_sanctum(k):   # the Ashtongue's sanctuary round the great well of shadow
    [k.cyl(r, r + 0.2, 0.3, (0, 0, 0.3 * i), n=8, paint=p) for i, (r, p) in enumerate(((5.0, BSD), (4.2, BS)))]; k.cyl(2.6, 2.6, 0.7, (0, 0, 0.6), n=8, paint=BI); k.disc(2.3, (0, 0, 1.32), n=8, paint=PDK); [(horn(k, [(x, y, 0.5), (x * 1.12, y * 1.12, 2.4), (x * 0.8, y * 0.8, 4.4), (x * 0.4, y * 0.4, 5.4)], 0.36, BI, 6)) for x, y, _ in around(4, 3.4, 0.785)]; k.crystal(0, 0, 2.6, 0.6, PCR, z=2.4); [felbowl(k, x, y, 0.8) for x, y, _ in around(4, 5.4, 0)]; k.lamp(0, 0, 12, '#c078ff')
@model
def bt_refectory(k):   # Akama's shade is held here: a stair, a barred niche, channellers' stones with lines of violet
    k.dais(8.4, 4.4, 0.9, 0, 1.4, BS, 3); k.arch(0, 3.0, 4.2, 5.4, BI, BSD, 0.9, 0, 9, pointed=True, z=0.8); k.box((3.4, 0.2, 4.0), (0, 3.1, 0.9), paint=PDK); [(k.cyl(0.6, 0.45, 0.8, (x, y, 0), n=8, paint=BI), k.crystal(x, y, 1.2, 0.26, PCR, z=0.8), k.tube([(x, y, 1.7), (x * 0.5, y * 0.5 + 1.2, 2.6), (0, 2.6, 2.6)], [0.09, 0.05, 0.05], PCR, n=4)) for x, y in ((-4.6, -0.6), (-3.4, -2.6), (3.4, -2.6), (4.6, -0.6))]; [k.table(x, -4.0, 2.6, 1.0, WOOD_D) for x in (-2.0, 2.0)]; k.lamp(0, 0, 11, '#c080ff')
@model
def bt_vigil(k):   # Gorefiend's: open to the sky, graves of his own planting round a black gate
    [k.cyl(r, r + 0.15, 0.25, (0, 0.6, 0.25 * i), n=20, paint=p) for i, (r, p) in enumerate(((3.6, BSD), (2.8, BS)))]; ring(k, 2.2, 0.54, 0.12, SOUL, 0, 0.6, 24); [k.tube([(x, 3.6, 0), (x * 1.1, 3.2, 2.6), (x * 0.7, 3.2, 5.0)], [0.4, 0.3, 0.12], BI, n=6) for x in (-2.4, 2.4)]; k.tube([(-1.7, 3.2, 4.8), (0, 3.2, 5.7), (1.7, 3.2, 4.8)], 0.2, BI, n=6); k.skull(0, 3.0, 5.3, 2.6, horns=True, eyes=SOUL)
    [k.grave(x, y, GRYD, i % 3, i * 9 - 20, 1.0) for i, (x, y) in enumerate(((-4.6, 1.2), (-4.9, -1.0), (-3.4, -2.6), (3.4, -2.6), (4.9, -1.0), (4.6, 1.2)))]; [k.tube([(x, y, 0.3), (x + 0.2, y, 1.0), (x - 0.1, y, 1.8)], [0.18, 0.13, 0.02], SOUL, n=5) for x, y in ((-3.6, -1.0), (3.7, 0.4))]; k.bones(8, 1.2, 0, -3.0, 0.35); k.lamp(0, 0, 11, '#78d0ff')
@model
def bt_anguish(k):   # the arena of the halls: blood in the drains, hooks, racks of arms
    k.cyl(3.8, 4.0, 0.2, n=20, paint=BSD); k.disc(3.5, (0, 0, 0.22), n=20, paint=F('#5a2c24', 0.4)); ring(k, 3.6, 0.26, 0.2, BI, n=26); [horn(k, [(x, y, 0), (x * 1.12, y * 1.12, 1.0), (x * 0.96, y * 0.96, 2.3)], 0.24, BI, 5) for x, y, d in around(12, 4.1, 0.26) if y > -3.4]; [k.rack(s * 5.2, 1.0, WOOD_D, BI, -s * 60) for s in (-1, 1)]; [k.chain((s * 1.6, 3.9, 4.2), (s * 1.2, 3.2, 2.0), BI) for s in (-1, 1)]; k.box((4.6, 0.3, 0.3), (0, 4.0, 4.2), paint=BI); [k.box((0.36, 0.36, 4.3), (s * 2.3, 4.0, 0), paint=BI) for s in (-1, 1)]; k.bones(7, 1.4, 0, 0, 0.4); k.lamp(0, 0, 9, '#ff7040')
@model
def bt_shrine(k):   # the Shrine: souls drawn down from cages into a seat of blue ice
    [k.cyl(r, r + 0.2, 0.3, (0, 0, 0.3 * i), n=8, paint=p) for i, (r, p) in enumerate(((4.6, BSD), (3.7, BS)))]; k.disc(3.3, (0, 0, 0.62), n=8, paint=G('#3890d0', 0.35)); star(k, 3.0, 0.66, 0.09, SOUL, 8); [(k.tube([(x, y, 0.2), (x * 1.15, y * 1.15, 2.6), (x * 0.7, y * 0.7, 4.8)], [0.36, 0.28, 0.1], BI, n=6), k.crystal(x * 0.72, y * 0.72, 1.4, 0.3, SOUL, z=3.0), k.tube([(x * 0.7, y * 0.7, 3.2), (x * 0.4, y * 0.4, 1.8), (0, 0, 0.9)], [0.08, 0.05, 0.1], SOUL, n=4)) for x, y, _ in around(6, 4.5, 0.52)]; k.lamp(0, 0, 13, '#70d0ff')
@model
def bt_den(k):   # the den: a pool, silks on gilt poles, cushions, low tables
    k.cyl(2.6, 2.8, 0.5, n=12, paint=BS); k.disc(2.3, (0, 0, 0.52), n=12, paint=G('#70c8e8', 0.45)); ring(k, 2.6, 0.5, 0.14, AU, n=20); [(k.cyl(0.1, 0.14, 4.4, (x, y, 0), n=6, paint=AU), k.ball(0.22, (x, y, 4.5), paint=AU)) for x, y in ((-4.6, 2.6), (4.6, 2.6), (-4.6, -1.6), (4.6, -1.6))]; [k.tube([(-4.6, y, 4.3), (-2.3, y, 3.5), (0, y, 4.0), (2.3, y, 3.5), (4.6, y, 4.3)], 0.3, VS, n=6, flat=(1, 0.35)) for y in (2.6,)]; [k.box((1.1, 0.12, 3.4), (s * 4.6, 2.5, 0.8), paint=VS, taper=0.6) for s in (-1, 1)]
    [(k.rug(2.2, 1.6, RD, AU, x, y), [k.ball(0.4, (x + dx, y + dy, 0.22), scale=(1.2, 0.9, 0.5), paint=p, sub=2) for dx, dy, p in ((-0.5, 0.2, VS), (0.5, 0.1, RD))]) for x, y in ((-3.8, 0.8), (3.8, 0.8))]; k.table(0, 3.4, 2.6, 0.9, AU, h=0.5); k.urn(0.5, 3.4, 0.5, AU, 0.5); [k.candles(s * 3.4, -2.6, 1.6, AU) for s in (-1, 1)]; k.lamp(0, 0, 11, '#e0a0ff')
@model
def bt_promenade(k):   # the promenade's fountain under a pair of winged guards in stone
    k.fountain(2.4, BS, BSD, G('#60b8e0', 0.45), 2); [(k.statue(s * 4.0, 1.4, 4.4, BS, BSD, -s * 16, robe=False, weapon='sword', plinth=1.0, wide=1.1), [horn(k, [(s * 4.0 + q * 0.4, 1.8, 3.8), (s * 4.0 + q * 1.4, 2.1, 5.2), (s * 4.0 + q * 2.0, 2.1, 4.0 - 0.8 * i)], 0.22, BSD, 5) for q in (-1, 1) for i in range(3)]) for s in (-1, 1)]; k.lamp(0, 0, 10, '#90c8ff')
@model
def bt_command(k):   # the council's chamber: four gilt seats on a stepped half round
    k.dais(9.4, 5.0, 0.9, 0, 1.4, BS, 3); [k.throne(x, y, AU, BSD, c, 0.95, h, 0.9, r) for x, y, c, h, r in ((-3.4, 1.6, RD, 3.2, 24), (-1.2, 2.4, VS, 3.8, 8), (1.2, 2.4, VS, 3.8, -8), (3.4, 1.6, RD, 3.2, -24))]; [horn(k, [(s * 5.0, 2.6, 0), (s * 5.6, 2.2, 2.8), (s * 4.6, 2.2, 5.4), (s * 3.0, 2.4, 6.6)], 0.46, BI, 6) for s in (-1, 1)]; k.rug(3.0, 3.6, RD, AU, 0, -2.6); [felbowl(k, s * 4.4, -1.6, 1.0) for s in (-1, 1)]; k.lamp(0, 0, 12, '#ffd080')
@model
def bt_summit(k):   # the top of the temple: the great green seal, four horned towers leaning in
    k.cyl(5.6, 5.8, 0.18, n=32, paint=BSD); [ring(k, r, 0.22, w, p, n=34) for r, w, p in ((5.4, 0.2, BI), (4.4, 0.12, FG), (2.4, 0.1, FG))]; star(k, 4.3, 0.2, 0.08, FG, 8); k.disc(1.0, (0, 0, 0.22), n=16, paint=FG); [(k.cyl(1.1, 0.8, 1.2, (x, y, 0), n=6, paint=BS), horn(k, [(x, y, 1.0), (x * 1.14, y * 1.14, 3.4), (x * 1.0, y * 1.0, 5.8), (x * 0.66, y * 0.66, 7.6)], 0.62, BI, 6), k.dia(0.4, x * 0.93, y * 0.93, 1.6, FG)) for x, y, _ in around(4, 6.4, 0.785)]; k.lamp(0, 0, 14, '#80ff50')
