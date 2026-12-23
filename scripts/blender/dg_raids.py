# The raids' halls (docs/raids.md), our own designs through and through: the Drowned Glassworks (gw), the Hushed Eyrie (he),
# the Unfinished Temple (ut), the Borrowed City (bc) and Holdfast (hf). Each has its floors, walls, columns and light, what
# its rooms are furnished with, and a set piece for each of its named places (scripts/raids/raids.mjs).
from dungeonkit import *
from dg_halls import reg, F, torch, buttress, crenels
S = math.sin; C = math.cos
def ringed(n, r, a0=0.0): return [(C(a0 + i / n * 6.283) * r, S(a0 + i / n * 6.283) * r, math.degrees(a0 + i / n * 6.283)) for i in range(n)]
def at(k, x, y, rot, f, s=1.0, z=0): m = k.mark(); f(); k.group(m, (x, y, z), (0, 0, rot), s)

# ==== The Drowned Glassworks: soot-black brick, brass pipes, and glass in every colour with the fire behind it ====
GB = P('#3c302c', top='#665048', blotch=0.4, var='#4a2c22'); GD = P('#241e1e', top='#443836', blotch=0.3); HOT = G('#ff7a1a', 0.75); MELT = G('#ff5a10', 0.8)
GG = P('#1e6a48', top='#5ac890', smooth=True, dark=0.7, blotch=0.15); GA = P('#8a5210', top='#e0a040', smooth=True, dark=0.7, blotch=0.15); GC = P('#2a5a78', top='#80c0d8', smooth=True, dark=0.7, blotch=0.15); GR = P('#6a1a2a', top='#c05060', smooth=True, dark=0.7, blotch=0.15); GLASSES = [GG, GA, GC, GR]
SILVER = P('#7a8a98', top='#c0d0dc', smooth=True, dark=0.75, blotch=0.1); SAND = P('#9a8258', top='#c8b080', blotch=0.3, soft=True)
def bottle(k, x, y, s, p, z=0): k.cyl(0.26 * s, 0.28 * s, 0.6 * s, (x, y, z), n=8, paint=p); k.cyl(0.28 * s, 0.09 * s, 0.22 * s, (x, y, z + 0.6 * s), n=8, paint=p); k.cyl(0.09 * s, 0.1 * s, 0.3 * s, (x, y, z + 0.82 * s), n=8, paint=p)
def pane(k, x, y, w, h, p, rot=0, lean=-12): m = k.mark(); k.box((w, 0.07, h), paint=p); k.box((w + 0.12, 0.12, 0.1), paint=WOOD_D); k.group(m, (x, y, 0), (lean, 0, rot))
def gw_wall_a(k): k.wall(GB, GD); k.pipe([(-2, -0.55, 2.3), (0.4, -0.55, 2.3), (0.4, -0.55, 0.9), (2, -0.55, 0.9)], 0.15, BRASS); k.cyl(0.3, 0.3, 0.1, (0.4, -0.7, 2.3), rot=(90, 0, 0), n=10, paint=IRON)
def gw_wall_b(k):  # a long window, each pane a colour, lit from the works behind it
    k.wall(GB, GD); k.box((3.0, 0.16, 1.9), (0, -0.36, 1.0), paint=IRON)
    for i in range(4):
        for j in range(2): k.box((0.62, 0.12, 0.8), (-1.08 + i * 0.72, -0.42, 1.1 + j * 0.88), paint=[G('#e07018', 0.5), G('#30a060', 0.35), G('#e0a020', 0.45), G('#3080a0', 0.35)][(i + j * 2) % 4])
    k.lamp(0, -1.2, 5, '#ff9040')
def gw_wall_c(k): k.wall(GB, GD); [k.box((3.2, 0.5, 0.1), (0, -0.55, z), paint=WOOD_D) for z in (1.0, 2.1)]; [bottle(k, -1.3 + i * 0.52, -0.55, k.u(0.6, 0.9), GLASSES[k.r.randrange(4)], z) for z in (1.1, 2.2) for i in range(6)]
def kiln(k, h=2.6, r=1.3):
    k.cyl(r, r * 0.9, h * 0.55, n=10, paint=GB); k.cyl(r * 0.9, r * 0.35, h * 0.45, (0, 0, h * 0.55), n=10, paint=GB); k.cyl(r * 0.4, r * 0.35, h * 0.5, (0, 0, h * 0.95), n=8, paint=GD); k.cyl(r * 1.05, r * 1.05, 0.2, (0, 0, h * 0.5), n=10, paint=IRON)
    k.box((r * 0.9, 0.3, r * 0.8), (0, -r * 0.92, 0.5), paint=IRON); k.box((r * 0.68, 0.3, r * 0.58), (0, -r * 0.97, 0.58), paint=HOT); k.lamp(0, -r * 1.5, 7, '#ff8030')
reg('gw', floor=lambda k: k.floor('check', F('#4c423e'), F('#433a38')), floor2=lambda k: k.floor('plates', F('#544a44'), F('#342c2a')), floor3=lambda k: k.floor('runner', F('#4c423e'), F('#2c2624'), F('#8a5c28')),
    wall_a=gw_wall_a, wall_b=gw_wall_b, wall_c=gw_wall_c, low=lambda k: (k.low(GB, GD, 0.7), k.pipe([(-2, -0.38, 0.45), (2, -0.38, 0.45)], 0.1, BRASS)), col=lambda k: k.col(0, 0, 4.0, 0.55, GB, GD, n=10, band=BRASS),
    torch=torch(BRASS, IRON, '#ff9040'), kiln=lambda k: kiln(k),
    bottles=lambda k: [bottle(k, x * 0.55 + k.u(-0.1, 0.1), y * 0.55, k.u(0.9, 1.5), GLASSES[(x + y * 2) % 4]) for x in range(-1, 2) for y in range(-1, 1)],
    panes=lambda k: (k.box((2.2, 0.9, 0.2), paint=WOOD_D), [k.box((0.14, 0.14, 1.9), (s * 1.0, 0.35, 0), paint=WOOD_D) for s in (-1, 1)], [pane(k, 0.1 * (i - 1), -0.25 + i * 0.22, 1.7, 1.7 - i * 0.12, GLASSES[(i * 3 + 2) % 4]) for i in range(3)]),
    sand=lambda k: (k.cyl(1.15, 0.1, 0.8, n=12, paint=SAND, jitter=0.08), k.cyl(0.03, 0.03, 1.4, (0.5, -0.3, 0.3), rot=(12, 10, 0), n=5, paint=WOOD), k.crate(1.4, 0.3, 0.7, rot=15)),
    shards=lambda k: [k.crystal(k.u(-0.6, 0.6), k.u(-0.6, 0.6), k.u(0.3, 0.7), 0.13, GLASSES[i % 4], lean=k.u(20, 70), rot=k.u(0, 360), n=3) for i in range(9)],
    pipes=lambda k: ([k.box((0.16, 0.6, 1.3), (q * 1.0, 0, 0), paint=WOOD_D) for q in (-1, 1)], [k.box((2.1, 0.12, 0.12), (0, 0, z), paint=WOOD_D) for z in (0.5, 1.15)], [(k.cyl(0.045, 0.045, 1.9, (-0.75 + i * 0.5, -0.3, 0), rot=(-12, 0, 0), n=5, paint=IRON), k.ball(0.17, (-0.75 + i * 0.5, 0.12, 1.98), scale=(1, 1, 1.35), paint=[GG, HOT, GA, GR][i], sub=2)) for i in range(4)]))  # (blowpipes, one still hot)
@model
def gw_kennel(k):  # where the stokers kept the hounds: iron runs over grates of embers
    k.dais(8.4, 4.4, 0.2, 0, 1.0, GD, 1)
    for x in (-2.8, 0, 2.8): k.cage(x, 1.2, 2.5, 2.8, 2.2, open_=x == 2.8, z=0.2); k.box((1.9, 2.1, 0.06), (x, 1.2, 0.2), paint=MELT)
    k.bones(7, 0.9, -1.8, -2.2, 0.3); k.cyl(0.5, 0.65, 0.4, (1.6, -2.0, 0), n=9, paint=IRON); k.chain((2.8, -0.2, 0.4), (3.8, -2.6, 0.05)); k.lamp(0, 0.5, 8, '#ff7030')
@model
def gw_tally(k):  # the day's work, chalked up, and what's to go out
    m = k.mark(); k.box((4.2, 0.2, 2.6), (0, 0, 0.8), paint=GD); [k.box((0.2, 0.3, 3.6), (s * 2.1, 0, 0), paint=WOOD) for s in (-1, 1)]; k.box((4.8, 0.4, 0.25), (0, 0, 3.5), paint=WOOD)
    for j in range(3):
        for i in range(5):
            X = -1.6 + i * 0.8; [k.box((0.05, 0.05, 0.42), (X + q * 0.11 - 0.2, -0.13, 1.1 + j * 0.75), paint=PAPER) for q in range(4 if (i + j) % 4 else 2)]
    k.group(m, (0, 2.0, 0)); k.stack(-3.0, 0.2); k.stack(2.2, 0.3); [bottle(k, -0.8 + i * 0.8, 0.2, 1.4, GLASSES[i]) for i in range(3)]; k.table(0, -1.6, 2.4, 1.1, WOOD_D); k.candles(-0.8, -1.6, 0.2, BRASS, z=0.85); k.crate(-2.6, -1.8, 0.9, rot=20)
@model
def gw_quench(k):  # the quenching pool: a tank sunk in brick, tongs hung over it, the water gone to steam and slag
    k.cyl(3.4, 3.5, 0.75, n=14, paint=GB); k.disc(3.0, (0, 0, 0.78), n=14, paint=P('#0e2a30', top='#1c4a50', dark=1, blotch=0.4, freq=2)); [k.rock(k.u(0.35, 0.7), (x * k.u(0.3, 0.8), y * k.u(0.3, 0.8), 0.6), paint=GD) for x, y, a in ringed(6, 2.6)]
    [k.box((0.3, 0.3, 4.0), (s * 3.9, 0.4, 0), paint=IRON) for s in (-1, 1)]; k.box((8.2, 0.35, 0.35), (0, 0.4, 4.0), paint=IRON)
    for x in (-1.4, 1.2): k.chain((x, 0.4, 4.0), (x, 0.4, 2.6)); [k.tube([(x, 0.4, 2.6), (x + s * 0.5, 0.4, 2.1), (x + s * 0.12, 0.4, 1.5)], 0.08, IRON, n=5) for s in (-1, 1)]
    bottle(k, 1.2, 0.4, 1.2, G('#ff8a30', 0.7), 1.0); k.lamp(1.2, 0, 6, '#ff9040')
@model
def gw_clock(k):  # the foremen's: the works' clock, stopped at the end of nobody's shift
    k.dais(6.0, 3.4, 0.4, 0, 0.6, GD, 2); k.box((2.4, 1.3, 4.2), (0, 1.2, 0.4), paint=GB); k.box((2.8, 1.6, 0.4), (0, 1.2, 4.6), paint=GD); k.cyl(1.4, 0.1, 1.2, (0, 1.2, 5.0), n=4, paint=BRASS)
    k.cyl(1.0, 1.0, 0.16, (0, 0.6, 3.5), rot=(90, 0, 0), n=18, paint=BRASS); k.cyl(0.85, 0.85, 0.12, (0, 0.48, 3.5), rot=(90, 0, 0), n=18, paint=G('#ffe0a0', 0.45)); k.box((0.08, 0.06, 0.65), (0, 0.32, 3.5), paint=BLACK); k.box((0.08, 0.06, 0.45), (0, 0.32, 3.5), rot=(0, 130, 0), paint=BLACK)
    k.gear(-1.9, 0.9, 1.2, 0.9, 0.25, BRASS, (90, 0, 0)); k.gear(2.0, 0.9, 1.9, 0.7, 0.25, IRON, (90, 0, 0)); k.pipe([(1.3, 1.6, 0.4), (2.6, 1.6, 0.4), (2.6, 1.6, 2.8), (1.2, 1.6, 2.8)], 0.16, BRASS)
    for s in (-1, 1): k.box((1.0, 0.7, 1.15), (s * 2.4, -1.0, 0), paint=WOOD_D, taper=0.9); k.box((0.8, 0.5, 0.05), (s * 2.4, -1.05, 1.15), rot=(12, 0, 0), paint=PAPER)
    k.lamp(0, -0.6, 7, '#ffc070')
@model
def gw_mirrors(k):  # a ring of tall mirrors, all turned in, one of them broken
    k.dais(3.2, 3.2, 0.25, p=GD, round_=14); k.cyl(1.2, 1.2, 0.03, (0, 0, 0.25), n=16, paint=SILVER)
    for i, (x, y, a) in enumerate(ringed(7, 4.0, 0.3)):
        def f(i=i):
            k.box((1.9, 0.2, 0.35), paint=GD); [k.box((0.18, 0.2, 3.2), (s * 0.85, 0, 0), paint=BRASS) for s in (-1, 1)]; k.box((1.9, 0.24, 0.2), (0, 0, 3.2), paint=BRASS); k.dia(0.5, 0, 0, 3.7, GC, 0.14)
            if i == 4: k.box((1.5, 0.08, 1.0), (0, 0, 0.35), paint=SILVER); k.box((0.5, 0.08, 0.9), (-0.45, 0, 1.3), rot=(0, 14, 0), paint=SILVER, taper=0.2)
            else: k.box((1.5, 0.08, 2.8), (0, 0, 0.35), paint=SILVER); k.box((0.18, 0.1, 2.3), (-0.35, 0, 0.6), rot=(0, 12, 0), paint=G('#c8e4f4', 0.35))
        at(k, x, y, a - 90, f)
    k.lamp(0, 0, 9, '#a8d0e8')
@model
def gw_mould(k):  # the colossus's mould, opened down the middle, and what ran out of it
    M = P('#4a4040', top='#7a6c66', blotch=0.35)
    for s in (-1, 1):
        def f(s=s):
            k.box((3.0, 1.5, 4.8), paint=M); k.box((2.0, 0.3, 1.5), (0, -0.66, 0.4), paint=BLACK, taper=0.9); k.box((1.6, 0.3, 1.8), (0, -0.66, 1.9), paint=BLACK, taper=1.3); k.cyl(0.55, 0.55, 0.3, (0, -0.52, 4.2), rot=(90, 0, 0), n=10, paint=BLACK)
            [k.box((3.2, 1.7, 0.25), (0, 0, z), paint=IRON) for z in (0.3, 1.8, 3.3)]; k.box((0.6, 0.12, 0.4), (0.4, -0.78, 0.7), paint=GG); k.box((0.3, 0.12, 1.4), (-0.6, -0.78, 1.9), paint=GG)
        at(k, s * 2.2, 0.8, s * 52, f)
    k.cyl(1.8, 1.2, 0.18, (0, -1.4, 0), n=12, paint=GG, jitter=0.12); [k.crystal(x, y - 1.2, k.u(0.4, 0.9), 0.18, GG, lean=35, rot=a, n=4) for x, y, a in ringed(6, 1.5)]
    k.cyl(0.9, 1.1, 0.9, (0, 1.6, 4.4), n=10, paint=IRON); k.disc(0.95, (0, 1.6, 5.28), n=10, paint=MELT); k.lamp(0, -1, 7, '#60e0a0')
@model
def gw_kiln_hall(k):  # the annealing hall's three kilns, and a bench of the best of it
    for x in (-3.2, 0, 3.2): at(k, x, 1.4, 0, lambda x=x: kiln(k, 3.4 if x == 0 else 2.7, 1.5 if x == 0 else 1.25))
    k.pipe([(-3.2, 1.8, 3.3), (0, 2.2, 4.2), (3.2, 1.8, 3.3)], 0.2, BRASS); k.table(0, -2.0, 3.4, 1.1, WOOD_D); [bottle(k, -1.3 + i * 0.52, -2.0, k.u(0.6, 1.0), GLASSES[i % 4], 0.85) for i in range(6)]; k.crate(-3.0, -1.8, rot=12)

# ==== The Hushed Eyrie: pale slate cut in scales, everything that might make a noise wrapped in quilts ====
HS = P('#525a6e', top='#8088a0', blotch=0.3, var='#48506a', freq=0.7); HD = P('#30364a', top='#525a74', blotch=0.3); QUILT = P('#5a4a78', top='#8a78a8', soft=True, blotch=0.35, freq=3); QUILT2 = P('#7a6a72', top='#b09ca4', soft=True, blotch=0.35, freq=3); FELT = P('#3e4a68', top='#64749a', soft=True); NIGHT = G('#c8a0ff', 0.45); DOWN = P('#a8a4b0', top='#d4d0dc', soft=True, blotch=0.2)
EGG = P('#7c8498', top='#b8c0d0', smooth=True, dark=0.65, blotch=0.4, freq=2); BELL = P('#5e6a5a', top='#94a088', up=0.35, var='#3c6a5a')
def quilt(k, w, h, p, x=0, y=-0.45, z=0.6, trim=GOLD):
    k.box((w, 0.16, h), (x, y, z), paint=p, jitter=0.02); q = P('#48406a', top='#6e6494', soft=True, refine=False)
    for i in range(3): k.box((0.07, 0.2, h), (x - w / 3 + i * w / 3, y, z), paint=q)
    for j in range(4): k.box((w, 0.2, 0.07), (x, y, z + h * (j + 0.5) / 4), paint=q)
    k.cyl(0.07, 0.07, w + 0.4, (x - w / 2 - 0.2, y, z + h + 0.06), rot=(0, 90, 0), n=6, paint=trim)
def scales(k, p, n=5, x0=-1.6, x1=1.6, zs=(0.9, 1.5, 2.1)):
    for j, z in enumerate(zs): [k.cyl(0.36, 0.36, 0.14, (x0 + (x1 - x0) * (i + 0.5 * (j % 2)) / n + 0.2, -0.34, z), rot=(90, 0, 0), n=6, paint=p) for i in range(n)]
def nightlight(k, x, y, z=0, lamp=True): k.cyl(0.24, 0.2, 0.08, (x, y, z), n=8, paint=GOLD); k.cyl(0.13, 0.17, 0.34, (x, y, z + 0.08), n=8, paint=NIGHT); k.cyl(0.19, 0.05, 0.12, (x, y, z + 0.42), n=8, paint=GOLD); lamp and k.lamp(x, y, 4.5, '#c0a0ff')
def bell(k, x, y, z, s, wrap=None):
    k.cyl(0.95 * s, 0.6 * s, 0.7 * s, (x, y, z), n=12, paint=BELL); k.cyl(0.6 * s, 0.35 * s, 0.5 * s, (x, y, z + 0.7 * s), n=12, paint=BELL); k.cyl(1.02 * s, 0.98 * s, 0.16 * s, (x, y, z), n=12, paint=BELL); k.cyl(0.12 * s, 0.12 * s, 0.3 * s, (x, y, z + 1.2 * s), n=6, paint=IRON)
    if wrap: k.cyl(0.92 * s, 0.72 * s, 0.5 * s, (x, y, z + 0.22 * s), n=10, paint=wrap, jitter=0.03); k.tube([(x - 0.7 * s, y - 0.5 * s, z + 0.5 * s), (x, y - 0.9 * s, z + 0.4 * s), (x + 0.7 * s, y - 0.5 * s, z + 0.55 * s)], 0.07 * s, ROPE, n=5)
def nest(k, r, eggs=0, x=0, y=0, p=DOWN):
    for i in range(3): k.tube([(x + X * (r - i * 0.18), y + Y * (r - i * 0.18), 0.18 + i * 0.2) for X, Y, _ in ringed(12, 1.0)] + [(x + r - i * 0.18, y, 0.18 + i * 0.2)], 0.24, WOOD if i % 2 else P('#5e5038', top='#8a7852', blotch=0.4), n=5); [k.cyl(0.04, 0.05, k.u(0.7, 1.1), (x + X * (r - 0.1), y + Y * (r - 0.1), 0.3), rot=(k.u(60, 85), 0, a + k.u(30, 60)), n=4, paint=WOOD_D) for X, Y, a in ringed(10, 1.0, i)]
    k.cyl(r * 0.9, r * 0.7, 0.35, (x, y, 0), n=12, paint=p)
    if eggs: k.eggs(eggs, r * 0.45, EGG, x, y, (0.35, 0.5))
reg('he', floor=lambda k: k.floor('check', F('#5a6278'), F('#525a70')), floor2=lambda k: k.floor('round', F('#5a6278'), F('#444c66')), floor3=lambda k: k.floor('runner', F('#5a6278'), F('#584a74', 0.2), F('#8a7a9c')),
    wall_a=lambda k: (k.wall(HS, HD), buttress(k, HS, HD), scales(k, HD)), wall_b=lambda k: (k.wall(HS, HD), buttress(k, HS, HD), quilt(k, 2.6, 2.2, QUILT)), wall_c=lambda k: (k.wall(HS, HD), buttress(k, HS, HD), quilt(k, 1.2, 1.9, QUILT2, x=-0.7, z=0.9), k.box((0.7, 0.4, 0.12), (0.9, -0.5, 1.5), paint=HD), nightlight(k, 0.9, -0.5, 1.62)),
    low=lambda k: (k.low(HS, HD, 0.7), k.box((2.4, 0.95, 0.12), (0, 0, 0.88), paint=QUILT, jitter=0.03)), col=lambda k: (k.col(0, 0, 4.0, 0.52, HS, HD, n=8), k.cyl(0.62, 0.6, 1.3, (0, 0, 0.7), n=9, paint=FELT, jitter=0.03), [k.cyl(0.66, 0.66, 0.08, (0, 0, z), n=9, paint=ROPE) for z in (0.95, 1.7)]),
    torch=lambda k: (k.cyl(0.3, 0.2, 0.15, n=8, paint=GOLD), k.cyl(0.07, 0.07, 1.2, n=6, paint=GOLD), k.cyl(0.22, 0.3, 0.1, (0, 0, 1.2), n=8, paint=GOLD), k.lamp(0, 0, 6, '#b8a0ff')),
    cushions=lambda k: [k.ball(0.6, (x, y, z), scale=(1.1, 0.95, 0.42), rot=(0, 0, r), paint=p, sub=2) for x, y, z, r, p in ((-0.5, 0, 0.24, 10, QUILT), (0.6, 0.2, 0.24, -20, QUILT2), (0.1, -0.7, 0.22, 40, FELT), (0.1, 0.1, 0.62, 25, FELT))],
    bell=lambda k: (bell(k, 0, 0, 0.12, 1.0, QUILT2), k.box((1.6, 1.6, 0.12), paint=WOOD_D)), eggs=lambda k: nest(k, 1.2, 3), sacks=lambda k: ([k.ball(0.5, (x, y, 0.42), scale=(0.9, 0.85, 1.0), paint=P('#7a684a', top='#a8946c', blotch=0.4), sub=2) for x, y in ((-0.5, 0), (0.5, 0.1), (0, -0.6))], [k.cyl(0.11, 0.11, 0.04, (k.u(-1, 1), k.u(-1.2, -0.7), 0.02), n=8, paint=GOLD) for _ in range(6)]),
    lights=lambda k: [nightlight(k, x, y, 0, i == 0) for i, (x, y) in enumerate(((0, 0), (0.5, -0.4), (-0.45, -0.3)))], rug=lambda k: k.rug(3.2, 3.2, QUILT, P('#8a7a9c', soft=True)))
@model
def he_perch(k):  # Old Clinker's: the ledge he used to leave from, now mostly cushions
    k.dais(6.4, 4.6, 1.2, 0, 1.4, HS, 3); k.box((1.6, 3.0, 0.35), (0, -0.8, 1.0), rot=(8, 0, 0), paint=WOOD); [k.tube([(s * 2.9, 3.2, 1.0), (s * 3.2, 2.6, 3.0), (s * 2.4, 1.6, 4.6)], [0.4, 0.3, 0.05], HD, n=7) for s in (-1, 1)]
    for i, (x, y, a) in enumerate(ringed(6, 1.6)): k.ball(1.0, (x, y * 0.7 + 1.7, 1.45), scale=(1.1, 1, 0.45), paint=[QUILT, QUILT2, FELT][i % 3], sub=2)
    k.bones(8, 0.9, -3.4, -2.0, 0.4); k.barrel(3.4, -1.6, s=1.3); k.barrel(4.2, -0.8, s=1.2, side=True, rot=30); k.lamp(0, 0, 8, '#a8b8ff')
@model
def he_bones(k):  # the ancestors, laid out along the way with their wings folded
    k.dais(8.6, 3.6, 0.3, 0, 0.6, HD, 1); m = k.mark(); k.ribs(0, 0, 4.4, 1.9, n=7, r=0.13); k.group(m, (0.2, 0.8, 0.3), (0, 0, 90)); k.skull(-3.4, 0.4, 0.3, 2.6, rot=-70, horns=True)
    k.tube([(2.4, 0.8, 1.7), (3.4, 0.9, 0.9), (4.2, 0.4, 0.45), (4.4, -0.6, 0.4)], [0.2, 0.16, 0.1, 0.03], BONE, n=6); [k.tube([(-0.8, 0.8 + s * 0.4, 1.9), (0.4, 0.8 + s * 1.3, 2.7), (2.6, 0.8 + s * 1.5, 1.3)], [0.13, 0.1, 0.03], BONE, n=5) for s in (-1, 1)]
    [nightlight(k, x, -1.9, 0, i % 2 == 0) for i, x in enumerate((-3.2, -1.1, 1.1, 3.2))]; k.rug(2.4, 1.0, QUILT, P('#8a7a9c', soft=True), 0, -2.0)
@model
def he_tithe(k):  # the tithe hall's scales: a tenth on one pan, and never quite enough
    k.dais(6.8, 4.2, 0.5, 0, 0.8, HS, 2); k.box((1.2, 1.2, 0.6), (0, 1.0, 0.5), paint=HD); k.cyl(0.24, 0.18, 4.0, (0, 1.0, 1.0), n=8, paint=BRASS); m = k.mark(); k.box((5.4, 0.22, 0.26), (0, 0, -0.13), paint=BRASS); k.group(m, (0, 1.0, 4.9), (0, 9, 0)); k.ball(0.32, (0, 1.0, 5.1), paint=GOLD)
    for s, z in ((-1, 2.3), (1, 1.4)):
        X = s * 2.6; [k.chain((X, 1.0, z + 3.1 - (0.1 if s > 0 else 0.15)), (X + C(a) * 1.0, 1.0 + S(a) * 1.0, z), BRASS, 0.05) for a in (0.5, 2.6, 4.7)]; k.cyl(0.8, 1.15, 0.2, (X, 1.0, z - 0.1), n=12, paint=BRASS)
        if s > 0: k.cyl(1.0, 0.3, 0.75, (X, 1.0, z + 0.1), n=12, paint=GOLD, jitter=0.1)
        else: k.ball(0.35, (X, 1.0, z + 0.4), paint=P('#7a684a', top='#a8946c'), sub=2)
    k.cyl(1.5, 0.25, 0.9, (2.7, -1.6, 0), n=12, paint=GOLD, jitter=0.12); k.chest(-2.6, -1.5, open_=True, s=1.4); k.chest(-0.8, -1.9, rot=15, s=1.1); k.lamp(0, -0.5, 8, '#ffd890')
@model
def he_belfry(k):  # every bell in the hold, taken down and swaddled, the clappers in a row
    [k.box((0.4, 0.4, 5.0), (sx * 2.4, 1.2 + sy * 1.6, 0), paint=WOOD_D) for sx in (-1, 1) for sy in (-1, 1)]; [k.box((5.4, 0.4, 0.4), (0, 1.2 + s * 1.6, 5.0), paint=WOOD_D) for s in (-1, 1)]; k.box((0.45, 3.8, 0.45), (0, 1.2, 5.2), paint=WOOD); bell(k, 0, 1.2, 2.3, 1.7, QUILT); k.box((3.2, 2.6, 0.7), (0, 1.2, 0), paint=QUILT2, jitter=0.05)
    bell(k, -3.6, -1.4, 0, 1.1, QUILT2); bell(k, 3.4, -1.6, 0, 0.85, FELT); bell(k, 4.6, 0.4, 0, 0.7, QUILT)
    for i in range(4): k.cyl(0.05, 0.05, 1.0, (-1.2 + i * 0.7, -2.4, 0.2), rot=(80, 0, 0), n=5, paint=IRON); k.ball(0.2, (-1.2 + i * 0.7, -2.4, 0.2), paint=IRON)
    nightlight(k, 1.9, -2.2)
@model
def he_cradle(k):  # the nursery: a rocking cradle big enough for the clutch, and the little stool beside it
    for s in (-1, 1): k.tube([(s * 2.0, y, 0.12 + (y * 0.36) ** 2) for y in (-2.2, -1.2, 0, 1.2, 2.2)], 0.18, WOOD, n=6)
    k.box((4.2, 2.6, 0.3), (0, 0, 0.7), paint=WOOD); [k.box((4.4, 0.2, 1.0), (0, s * 1.35, 0.8), rot=(s * -12, 0, 0), paint=WOOD) for s in (-1, 1)]; [k.box((0.22, 2.8, 1.3 if s < 0 else 1.9), (s * 2.1, 0, 0.8), paint=WOOD) for s in (-1, 1)]
    k.box((3.8, 2.3, 0.5), (0, 0, 1.0), paint=DOWN, jitter=0.05); k.eggs(6, 1.2, P('#8c94a8', top='#c8d0dc', smooth=True, dark=0.7, blotch=0.4, freq=2), 0, 0, (0.4, 0.55)); [k.ball(0.45, (x, y, 1.75), scale=(0.8, 0.8, 1.2), paint=EGG, sub=2) for x, y in ((-1.1, 0.3), (0.1, -0.2), (1.1, 0.4))]
    k.tube([(2.1, 0, 2.4), (2.4, 0, 4.2), (1.2, 0, 4.8), (0.2, 0, 4.6)], 0.09, WOOD, n=5); [(k.chain((0.2 + C(a) * 0.1, S(a) * 0.1, 4.6), (0.2 + C(a) * 0.8, S(a) * 0.8, 3.7), ROPE, 0.03), k.dia(0.34, 0.2 + C(a) * 0.8, S(a) * 0.8, 3.6, NIGHT)) for a in (0.4, 1.97, 3.54, 5.1)]
    nest(k, 1.3, 3, -3.8, 0.8); nest(k, 1.1, 0, 3.8, -0.9); k.cyl(0.4, 0.45, 0.5, (0.4, -2.5, 0), n=8, paint=WOOD_L); k.shelf(-0.8, 2.9, 2.6, 2.0, WOOD, fill=0.5); k.lamp(0, -1, 8, '#c0a0ff')

# ==== The Unfinished Temple: honey stone fresh from the chisel, scaffolding, and gaps where the best of it should be ====
US = P('#8a7448', top='#b89c64', blotch=0.3, var='#9a6a40', freq=0.7); UD = P('#5a4a30', top='#846e48', blotch=0.3); UR = P('#8a3424', top='#b85438', blotch=0.2); UT = P('#1e6a62', top='#40a090', blotch=0.2); MORTAR = P('#8a8478', top='#b4aea0', soft=True, dark=0.8); POLE = P('#6e5030', top='#96724a', blotch=0.3)
def ublock(k, x, y, s=1.0, z=0, rot=0, p=US): k.box((1.5 * s, 1.0 * s, 0.8 * s), (x, y, z), rot=(0, 0, rot), paint=p, bevel=0.05)
def frieze(k, z, y=-0.42, p=UR, q=UT, x0=-1.6, n=5): [(k.box((0.5, 0.14, 0.5), (x0 + i * 0.8, y, z), paint=p if i % 2 else q), k.box((0.22, 0.2, 0.22), (x0 + i * 0.8, y, z + 0.14), paint=UD)) for i in range(n)]
def scaff(k, w=3.0, d=1.2, h=3.2):
    for x in (-w / 2, w / 2): [k.cyl(0.07, 0.06, h, (x, y, 0), n=5, paint=POLE) for y in (-d / 2, d / 2)]; k.tube([(x, -d / 2, 0.2), (x, d / 2, h * 0.55)], 0.05, POLE, n=4)
    for z in (h * 0.45, h * 0.9): k.box((w + 0.5, d, 0.09), (0, 0, z), paint=WOOD_L)
    k.tube([(-w / 2, -d / 2, 0.2), (w / 2, -d / 2, h * 0.45)], 0.05, POLE, n=4)
def ut_wall_c(k):  # given up on part way
    k.box((4.04, 1.0, 0.5), paint=UD); [k.box((1.0 - 0.02, 0.7, 0.55), (-1.5 + i + (0.25 if j % 2 else 0), 0, 0.5 + j * 0.56), paint=US, bevel=0.03) for j in range(4) for i in range(4 - j)]; m = k.mark(); scaff(k, 1.6, 0.8, 2.9); k.group(m, (0.9, -0.3, 0))
reg('ut', floor=lambda k: k.floor('check', F('#827a6c'), F('#787064')), floor2=lambda k: k.floor('diamond', F('#827a6c'), F('#5e6e58')), floor3=lambda k: k.floor('runner', F('#827a6c'), F('#6e4030'), F('#3e7068')),
    wall_a=lambda k: (k.wall(US, UD, 3.2), buttress(k, US, UD, 2.8), frieze(k, 2.0)), wall_b=lambda k: (k.wall(US, UD, 3.2), k.box((1.9, 0.3, 1.9), (0, -0.4, 0.8), paint=UD), k.cyl(0.8, 0.8, 0.2, (0, -0.5, 1.75), rot=(90, 0, 0), n=12, paint=US)), wall_c=ut_wall_c,  # (b: a niche for a face nobody'd carve)
    low=lambda k: (k.low(US, UD, 0.6), ublock(k, -1.0, 0, 0.7, 0.8), ublock(k, 1.1, 0, 0.6, 0.8, 8)), col=lambda k: ([k.cyl(0.62 - i * 0.02, 0.6 - i * 0.02, 0.72, (k.u(-0.04, 0.04), k.u(-0.04, 0.04), 0.4 + i * 0.75), n=10, paint=US if i % 2 else UD) for i in range(4)], k.box((1.6, 1.6, 0.42), paint=UD)),
    torch=lambda k: (k.cyl(0.3, 0.42, 0.9, n=8, paint=US), k.cyl(0.42, 0.55, 0.25, (0, 0, 0.9), n=8, paint=UD), k.lamp(0, 0, 6, '#ffb050')),
    blocks=lambda k: (ublock(k, 0, 0.3), ublock(k, 0.2, -0.75, 0.9, 0, 5), ublock(k, 0.1, -0.1, 0.9, 0.8, -8)), scaffold=lambda k: (scaff(k), ublock(k, 0.6, 0, 0.5, 1.53), k.tube([(-0.9, -0.62, 0), (-0.9, -0.62, 1.6)], 0.05, POLE, n=4)),
    trough=lambda k: (k.box((2.2, 1.0, 0.45), paint=WOOD), k.box((1.9, 0.75, 0.06), (0, 0, 0.42), paint=MORTAR), k.cyl(0.04, 0.04, 1.6, (0.5, 0, 0.4), rot=(15, 20, 0), n=5, paint=POLE), k.ball(0.5, (1.6, 0.4, 0.2), scale=(1, 1, 0.6), paint=MORTAR)),
    stele=lambda k: (k.box((1.7, 1.0, 0.35), paint=UD), k.box((1.2, 0.5, 2.5), (0, 0, 0.35), paint=US, taper=0.92), k.box((0.8, 0.12, 0.9), (0, -0.26, 1.6), paint=UD), [k.box((0.8, 0.14, 0.14), (0, -0.26, 0.7 + i * 0.28), paint=[UR, UT][i % 2]) for i in range(3)]),
    ropes=lambda k: ([k.tube([(X * r, Y * r, 0.12 + j * 0.2) for X, Y, _ in ringed(12, 1)] + [(r, 0, 0.12 + j * 0.2)], 0.12, ROPE, n=5) for j, r in enumerate((0.7, 0.66, 0.6))], k.cyl(0.13, 0.13, 2.4, (0.9, -1.2, 0.14), rot=(90, 0, 15), n=6, paint=POLE)),
    chips=lambda k: [k.rock(k.u(0.12, 0.3), (k.u(-0.9, 0.9), k.u(-0.9, 0.9), 0), paint=US) for _ in range(8)])
@model
def ut_crane(k):  # the cutting yard's crane, a block hung in it longer than anyone remembers
    [k.tube([(s * 1.8, 1.6, 0), (0, 0.6, 5.2)], 0.16, POLE, n=6) for s in (-1, 1)]; k.tube([(0, 3.0, 0.2), (0, 0.6, 5.2), (0, -2.0, 5.9)], [0.16, 0.18, 0.12], POLE, n=6); k.cyl(0.35, 0.35, 0.3, (-0.15, -2.0, 5.6), rot=(0, 90, 0), n=10, paint=WOOD); k.chain((0, -2.0, 5.5), (0, -2.0, 3.3), ROPE, 0.06); ublock(k, 0, -2.0, 1.4, 1.9, 12); [k.box((2.2, 0.1, 0.12), (0, -2.0, 2.4), rot=(0, 0, r), paint=ROPE) for r in (12, 102)]
    k.cyl(0.8, 0.8, 0.5, (-0.25, 1.9, 1.0), rot=(0, 90, 0), n=10, paint=WOOD); [ublock(k, -3.4, y, 1.1, z, r) for y, z, r in ((0.5, 0, 4), (-0.8, 0, -4), (-0.1, 0.9, 10))]; ublock(k, 3.3, 0.4, 1.2, 0, 80); k.box((1.0, 0.1, 0.5), (3.3, 0.4, 1.0), rot=(0, 0, 80), paint=STEEL); k.rubble(9, 2.2, 3.6, US, (0.15, 0.35), 0, -1)
@model
def ut_quarry(k):  # the statues: workers, all caught in the middle of something
    STAT = P('#6e6e6a', top='#a4a49c', blotch=0.3)
    k.rock(2.2, (0, 2.8, 0), paint=US, scale=(1.9, 0.8, 1.1), rough=0.35, sub=2); k.rock(1.3, (3.2, 2.2, 0), paint=US, rough=0.4); k.rock(1.2, (-3.3, 2.2, 0), paint=US, rough=0.4)
    for x, y, r, w in ((-2.6, -0.6, 30, 'hammer'), (0.2, -0.2, -15, 'staff'), (2.7, -0.7, -50, None)): k.statue(x, y, 2.9, STAT, STAT, rot=r, weapon=w, plinth=0.0, ears=True)
    m = k.mark(); k.statue(0, 0, 2.8, STAT, STAT, weapon=None, plinth=0.0, ears=True); k.group(m, (0.6, -2.4, 0.4), (-80, 0, 35)); k.rubble(10, 2.0, 3.8, STAT, (0.15, 0.35), 0, -0.6)
@model
def ut_sledge(k):  # the haulers' sledge on its rollers, the block on it half hidden under palm leaves
    for i in range(5): k.cyl(0.24, 0.24, 3.0, (-1.5, -2.2 + i * 1.1, 0.24), rot=(0, 90, 0), n=8, paint=POLE)
    [k.box((0.3, 5.4, 0.3), (s * 1.0, 0.1, 0.5), paint=WOOD) for s in (-1, 1)]; k.box((2.5, 4.0, 0.15), (0, 0.4, 0.8), paint=WOOD_L); k.box((2.0, 3.0, 1.9), (0, 0.6, 0.95), paint=US, bevel=0.06); [k.box((2.1, 0.12, 1.95), (0, y, 0.96), paint=ROPE) for y in (-0.3, 1.5)]
    LEAF = P('#2e5a26', top='#5a8a3e', soft=True, blotch=0.4); [k.box((0.7, 1.9, 0.08), (x, y, 2.88 + i * 0.04), rot=(k.u(-8, 8), k.u(-10, 10), k.u(0, 180)), paint=LEAF) for i, (x, y) in enumerate(((-0.4, 0.2), (0.5, 0.5), (-0.1, 1.2), (0.3, 1.6)))]
    [k.tube([(s * 1.0, -2.6, 0.6), (s * 1.4, -3.8, 0.2), (s * 1.0, -5.0, 0.12)], 0.08, ROPE, n=5) for s in (-1, 1)]; [k.cyl(0.24, 0.24, 2.2, (3.0, y, z), rot=(0, 90, 85), n=8, paint=POLE) for y, z in ((-0.6, 0.24), (-0.6, 0.7))]; ublock(k, -3.0, 1.0, 1.1, 0, 60)
@model
def ut_plans(k):  # the surveyor's: a model of the temple as it's meant to be, taller each year, and the plans for the rest
    k.table(0, 0.6, 4.2, 3.0, WOOD, h=0.9); [k.box((2.4 - i * 0.42, 2.4 - i * 0.42, 0.38), (0, 0.6, 0.9 + i * 0.38), paint=US if i % 2 else UR) for i in range(5)]; k.box((0.35, 0.35, 1.4), (0, 0.6, 2.8), paint=UT); [k.cyl(0.04, 0.04, 3.6, (sx * 1.35, 0.6 + sy * 1.35, 0.9), n=4, paint=POLE) for sx in (-1, 1) for sy in (-1, 1)]
    for x, r in ((-3.4, 25), (3.4, -25)):
        def f(): k.box((2.2, 0.1, 1.5), (0, 0, 1.1), rot=(-14, 0, 0), paint=PAPER); [k.cyl(0.06, 0.05, 2.7, (q * 0.9, 0.15, 0), n=4, paint=POLE) for q in (-1, 1)]; [k.box((1.6 - i * 0.4, 0.04, 0.06), (0, -0.1 + 0.07 * i, 1.35 + i * 0.27), paint=UR) for i in range(4)]
        at(k, x, 0.8, r, f)
    [k.cyl(0.09, 0.09, 1.1, (-1.0 + i * 0.35, -1.9, 0.1 + 0.16 * (i % 2)), rot=(90, 0, 70 + i * 9), n=6, paint=PAPER) for i in range(5)]; k.brazier(-2.0, -2.0, UD, legs=False); k.cyl(0.35, 0.4, 0.5, (1.2, -1.7, 0), n=8, paint=WOOD_L)
@model
def ut_gate(k):  # the first stone, and the great door they built after it, with nothing behind
    k.dais(7.6, 3.4, 0.6, 0, 1.0, UD, 3); [k.box((1.5, 1.4, 4.4), (s * 2.3, 1.2, 0.6), paint=US, taper=0.88) for s in (-1, 1)]; k.box((4.6, 1.5, 0.9), (-0.7, 1.2, 5.0), paint=UD); [k.box((0.8, 0.2, 0.8), (s * 2.3, 0.42, 2.4), paint=UR if s < 0 else UT) for s in (-1, 1)]; k.box((1.6, 1.4, 0.9), (3.6, -0.9, 0), rot=(0, 18, 30), paint=UD)
    ublock(k, 0, 0.6, 1.2, 0.6); k.box((1.0, 0.1, 0.5), (0, -0.02, 0.85), paint=GOLD); m = k.mark(); scaff(k, 2.2, 1.2, 4.4); k.group(m, (-3.9, 0.2, 0)); k.rubble(6, 3.0, 4.4, US, (0.2, 0.4), 0, 0)
@model
def ut_mixer(k):  # the mortar ring the beast treads, round and round
    k.pool(3.2, US, MORTAR, stones=16); k.cyl(0.3, 0.26, 2.4, n=8, paint=POLE); m = k.mark(); k.box((6.0, 0.24, 0.24), (0.6, 0, 0), paint=POLE); k.group(m, (0, 0, 2.0), (0, -4, 25)); [k.box((0.5, 0.16, 1.2), (C(0.44) * x, S(0.44) * x, 0.5 + x * 0.05), rot=(0, 0, 25), paint=WOOD) for x in (1.2, 2.0, 2.8)]
    k.chain((3.4, 1.6, 2.2), (2.6, 2.9, 0.3), ROPE, 0.08); at(k, -3.4, -2.6, 20, lambda: (k.box((2.2, 1.0, 0.45), paint=WOOD), k.box((1.9, 0.75, 0.06), (0, 0, 0.42), paint=MORTAR))); [k.ball(0.55, (x, y, 0.35), scale=(0.9, 0.8, 0.8), paint=P('#7a684a', top='#a8946c'), sub=2) for x, y in ((3.6, -2.2), (4.5, -1.8), (4.1, -2.9))]

# ==== The Borrowed City: plastered houses along paved streets, lamps lit, washing out, and every small thing a little wrong ====
BS = P('#8a6448', top='#b88a62', blotch=0.35, var='#7a4e3a', freq=0.6); BD = P('#4e382c', top='#785844', blotch=0.3); DOOR = [P('#24505a', top='#3e8088'), P('#5a2e4a', top='#8a5078'), P('#5a5020', top='#8e803a')]; CHIT = P('#3c2038', top='#7a4870', smooth=True, dark=0.6, blotch=0.3); AMBER = G('#ffb040', 0.6); LINEN = P('#a89a86', top='#d0c4ae', soft=True, blotch=0.2); SILK = [P('#7a2c3c', top='#b85868', soft=True), P('#2c5a6a', top='#58949c', soft=True), P('#8a6a24', top='#c89c48', soft=True)]
def bc_wall(k, h=3.4): k.box((4.02, 0.7, h), paint=BS); k.box((4.04, 0.9, 0.45), paint=BD); k.box((4.06, 1.0, 0.25), (0, 0, h), paint=BD); [k.cyl(0.09, 0.09, 0.8, (x, -0.3, h - 0.45), rot=(90, 0, 0), n=6, paint=WOOD_D) for x in (-1.5, -0.5, 0.5, 1.5)]
def lit(k, x, z, w=0.8, h=0.95, y=-0.4): k.box((w + 0.25, 0.14, h + 0.25), (x, y, z - 0.12), paint=BD); k.box((w, 0.16, h), (x, y - 0.02, z), paint=AMBER); k.box((0.07, 0.2, h), (x, y - 0.03, z), paint=BD); k.box((w, 0.2, 0.07), (x, y - 0.03, z + h / 2), paint=BD)
def bc_wall_a(k): bc_wall(k); d = DOOR[0]; k.box((1.3, 0.2, 2.2), (-0.8, -0.38, 0), paint=BD); k.box((1.0, 0.24, 2.0), (-0.8, -0.4, 0), paint=d); k.ball(0.07, (-0.45, -0.55, 1.0), paint=BRASS); lit(k, 1.0, 1.3); k.lamp(1.0, -1.2, 4.5, '#ffb860')
def bc_wall_b(k):  # washing out: nobody has told them which of it was people's
    bc_wall(k); lit(k, -1.0, 1.5); k.chain((-1.9, -0.75, 2.7), (1.9, -0.75, 2.7), ROPE, 0.03, 0.2); [k.box((0.7, 0.06, 1.0 + 0.2 * i), (-0.6 + i * 0.95, -0.75, 1.45 - 0.2 * i), paint=[LINEN, SILK[0], SILK[1]][i], taper=0.8) for i in range(3)]; k.lamp(-1.0, -1.2, 4.5, '#ffb860')
def bc_wall_c(k): bc_wall(k); k.box((2.4, 0.2, 2.0), (0, -0.38, 0.6), paint=BD); k.box((2.7, 1.1, 0.1), (0, -0.75, 2.6), rot=(18, 0, 0), paint=SILK[2]); k.box((2.4, 0.7, 0.8), (0, -0.7, 0), paint=WOOD_D); [k.urn(-0.8 + i * 0.8, -0.7, 0.6, [BS, CHIT, BD][i], 0.8) for i in range(3)]
def lamppost(k, x=0, y=0, h=3.0, lamp=True): k.cyl(0.28, 0.2, 0.35, (x, y, 0), n=8, paint=IRON); k.cyl(0.08, 0.06, h, (x, y, 0), n=6, paint=IRON); k.cyl(0.14, 0.26, 0.5, (x, y, h), n=6, paint=AMBER); k.cyl(0.34, 0.04, 0.3, (x, y, h + 0.5), n=6, paint=IRON); lamp and k.lamp(x, y, 7, '#ffb050')
def dummy(k, x, y, p, rot=0, legs=2):
    def f():
        k.cyl(0.35, 0.1, 0.12, n=8, paint=WOOD_D); k.cyl(0.05, 0.05, 0.9, n=5, paint=WOOD_D); k.cyl(0.55, 0.28, 0.9, (0, 0, 0.45), n=9, paint=p); k.cyl(0.26, 0.38, 0.6, (0, 0, 1.3), n=9, paint=p); k.ball(0.17, (0, 0, 2.05), paint=LINEN)
        for i in range(legs): [k.tube([(s * 0.3, 0, 1.75 - i * 0.28), (s * 0.75, -0.2, 1.6 - i * 0.3), (s * 0.8, -0.5, 1.2 - i * 0.3)], [0.11, 0.09, 0.05], p, n=5) for s in (-1, 1)]
    at(k, x, y, rot, f)
def moult(k, x, y, s=1.0, rot=0):
    def f(): k.ball(0.8, (0, 0, 0.55), scale=(0.75, 1.15, 0.6), paint=CHIT, sub=2); k.box((0.2, 1.4, 0.2), (0, 0, 0.98), paint=BLACK, taper=0.4); k.ball(0.35, (0, -1.0, 0.45), paint=CHIT, sub=2); [k.tube([(q * 0.45, y, 0.5), (q * 1.05, y - 0.1, 0.85), (q * 1.35, y - 0.2, 0.05)], [0.1, 0.07, 0.02], CHIT, n=5) for q in (-1, 1) for y in (-0.5, 0, 0.5)]
    at(k, x, y, rot, f, s)
reg('bc', floor=lambda k: k.floor('check', F('#6c6460'), F('#645c58')), floor2=lambda k: k.floor('border', F('#746a64'), F('#4e4440')), floor3=lambda k: k.floor('runner', F('#6c6460'), F('#5a4e4a'), F('#8a7864')),
    wall_a=bc_wall_a, wall_b=bc_wall_b, wall_c=bc_wall_c, low=lambda k: (k.low(BS, BD, 0.55), k.cyl(0.35, 0.3, 0.3, (1.2, 0, 0.75), n=8, paint=BD)), col=lambda k: (k.col(0, 0, 3.4, 0.4, BS, BD, n=6), k.box((1.4, 0.1, 0.1), (0, -0.4, 2.9), paint=WOOD_D)), torch=lambda k: (k.cyl(0.26, 0.18, 0.3, n=8, paint=IRON), k.cyl(0.07, 0.06, 1.3, n=6, paint=IRON), k.cyl(0.1, 0.26, 0.2, (0, 0, 1.25), n=8, paint=IRON), k.lamp(0, 0, 6, '#ffb050')),
    lamp=lambda k: lamppost(k), pots=lambda k: (k.urn(0, 0, 1.3, BS), k.urn(0.8, 0.2, 1.0, CHIT), k.urn(0.3, -0.7, 0.8, BD)), moult=lambda k: moult(k, 0, 0),
    dummy=lambda k: dummy(k, 0, 0, SILK[0], legs=3), bench=lambda k: (k.bench(0, 0, 2.2, WOOD), k.box((2.2, 0.1, 0.5), (0, 0.22, 0.6), paint=WOOD), k.box((0.5, 0.35, 0.3), (0.6, 0, 0.5), paint=LINEN)),
    stall=lambda k: (k.box((2.6, 1.2, 0.9), paint=WOOD), [k.cyl(0.06, 0.06, 2.6, (sx * 1.25, sy * 0.6, 0), n=5, paint=WOOD_D) for sx in (-1, 1) for sy in (-1, 1)], [k.box((0.56, 1.7, 0.08), (-1.12 + i * 0.56, 0, 2.55), rot=(10, 0, 0), paint=[SILK[1], LINEN][i % 2]) for i in range(5)], [k.ball(0.2, (-0.9 + i * 0.36, k.u(-0.3, 0.3), 1.0), paint=[MEAT, CHIT, BONE][i % 3]) for i in range(6)]),
    sand=lambda k: k.cyl(1.4, 0.2, 0.35, n=12, paint=P('#94704a', top='#c09868', soft=True, blotch=0.3), jitter=0.1))
@model
def bc_market(k):  # the long market: four stalls, all selling the same stone
    for i, (x, y, r) in enumerate(((-3.0, 1.8, 8), (3.0, 1.8, -8), (-3.2, -1.9, 0), (3.2, -1.9, 0))): at(k, x, y, r, lambda i=i: (k.box((2.8, 1.2, 0.9), paint=WOOD), [k.cyl(0.07, 0.07, 2.7, (sx * 1.3, sy * 0.6, 0), n=5, paint=WOOD_D) for sx in (-1, 1) for sy in (-1, 1)], [k.box((0.6, 1.8, 0.08), (-1.2 + j * 0.6, 0, 2.65), rot=(10, 0, 0), paint=[SILK[i % 3], LINEN][j % 2]) for j in range(5)], [k.ball(0.24, (-0.9 + j * 0.6, 0, 1.05), scale=(1.2, 1, 0.8), paint=P('#6a645c', top='#9a948a'), sub=1) for j in range(4)]))
    lamppost(k, 0, 0, 3.6); k.box((1.6, 0.3, 0.1), (0, 0, 2.6), paint=WOOD); k.box((1.4, 0.08, 0.7), (0, 0, 1.8), paint=PAPER); [k.box((0.9, 0.12, 0.05), (0, 0, 2.3 - i * 0.18), rot=(0, 0, 0), paint=CHIT) for i in range(3)]
@model
def bc_court(k):  # the magistrate's bench, the dock, and twelve seats
    k.dais(6.4, 2.6, 1.0, 0, 2.2, BD, 2); k.box((4.4, 0.9, 1.5), (0, 1.5, 1.0), paint=WOOD_D); k.box((4.7, 1.1, 0.16), (0, 1.5, 2.5), paint=WOOD); k.dia(1.0, 0, 1.0, 1.75, BRASS, 0.12); k.throne(0, 2.7, WOOD_D, BRASS, SILK[1], 1.0, 3.2, z=1.0); k.cyl(0.14, 0.14, 0.4, (1.2, 1.4, 2.72), rot=(0, 90, 30), n=8, paint=WOOD)
    k.cage(0, -1.8, 1.8, 1.4, 1.3, WOOD_D, roof=False, gap=0.36); moult(k, 0, -1.7, 0.6, 20)
    for i in range(3): [k.chair(s * (3.4 + (i % 2) * 0.0), -1.8 + i * 1.1, WOOD, rot=s * -90, s=1.1) for s in (-1, 1)]
    k.lamp(0, 0, 8, '#ffb860'); [lamppost(k, s * 3.6, 2.4, 2.8, False) for s in (-1, 1)]
@model
def bc_fitting(k):  # Madam Husk's: dresses with room for the legs, and the customers waiting to be let out
    dummy(k, -2.6, 0.6, SILK[0], 20, 3); dummy(k, 0, 1.4, SILK[1], 0, 4); dummy(k, 2.6, 0.6, SILK[2], -20, 3); k.table(0, -1.6, 3.0, 1.2, WOOD); k.box((2.4, 0.8, 0.06), (0, -1.6, 0.86), rot=(0, 0, 4), paint=SILK[0]); [k.cyl(0.14, 0.14, 1.2, (-3.8, -1.6 + i * 0.4, 0.2 + 0.24 * (i % 2)), rot=(0, 90, 10), n=8, paint=SILK[i % 3]) for i in range(4)]
    [k.cocoon(x, y, h, r=0.5) for x, y, h in ((-3.6, 2.4, 2.2), (-2.4, 3.0, 1.9), (3.4, 2.5, 2.3))]; k.box((1.7, 0.2, 2.8), (3.9, -0.9, 0), rot=(0, 0, 70), paint=BRASS); k.box((1.35, 0.24, 2.4), (3.88, -0.9, 0.2), rot=(0, 0, 70), paint=P('#7a8a98', top='#b0c0cc', smooth=True)); k.lamp(0, 0, 8, '#ffb0a0')
@model
def bc_lamps(k):  # every lamp he could find, brought home
    for i, (x, y, a) in enumerate(ringed(7, 3.2, 0.2)): lamppost(k, x, y, 2.2 + (i * 37 % 5) * 0.4, i % 3 == 0)
    k.box((0.14, 0.14, 4.2), (-0.35, 0.3, 0), rot=(8, 0, 0), paint=WOOD); k.box((0.14, 0.14, 4.2), (0.35, 0.3, 0), rot=(8, 0, 0), paint=WOOD); [k.box((0.7, 0.1, 0.1), (0, 0.3 - i * 0.075, 0.5 + i * 0.55), paint=WOOD) for i in range(7)]; k.barrel(1.4, -0.6); k.barrel(-1.4, -0.4, s=0.9); [k.lantern(x, y, 0, lamp=0) for x, y in ((0.4, -1.4), (-0.4, -1.6), (0, -1.0))]; k.lamp(0, -0.5, 9, '#ffb050')
@model
def bc_graves(k):  # Old Delver's: the holes first, very neat, and the names left blank
    EARTH = P('#4a3426', top='#6e503a', blotch=0.5, soft=True); ST = P('#7a6a58', top='#a89480', blotch=0.3)
    for j in (0, 1):
        for i in range(3): X, Y = -3.2 + i * 3.2, 1.8 - j * 3.6; k.box((1.3, 2.2, 0.06), (X, Y, 0.06), paint=BLACK); k.grave(X, Y + 1.4, ST, (i + j) % 3, s=1.2); k.ball(0.8, (X + 1.2, Y, 0.1), scale=(0.7, 1.4, 0.6), paint=EARTH, sub=2)
    k.cyl(0.05, 0.05, 1.7, (-1.5, 0, 0), rot=(8, 6, 0), n=5, paint=WOOD); k.box((0.4, 0.06, 0.5), (-1.5, 0, 0), paint=STEEL); lamppost(k, 1.7, 0, 2.4)
@model
def bc_arch(k):  # the buried gate, sand to its shoulders
    k.arch(0, 0.4, 4.0, 5.4, BS, BD, t=0.9); [k.box((1.6, 1.5, 4.2), (s * 3.4, 0.5, 0), paint=BS, taper=0.92) for s in (-1, 1)]; [k.cyl(0.95, 0.0, 1.2, (s * 3.4, 0.5, 4.2), n=6, paint=DOOR[0]) for s in (-1, 1)]; SA = P('#94704a', top='#c09868', soft=True, blotch=0.3)
    k.cyl(3.0, 0.4, 1.5, (-3.0, -0.6, 0), n=12, paint=SA, jitter=0.1); k.cyl(2.2, 0.3, 1.0, (3.4, -0.9, 0), n=12, paint=SA, jitter=0.1); lit(k, -3.4, 2.5, 0.6, 0.8, -0.28); lit(k, 3.4, 2.5, 0.6, 0.8, -0.28); k.lamp(0, -1.0, 8, '#ffb860')

# ==== Holdfast: weathered grey-blue ramparts, faded flags, and four hundred years of keeping things ready ====
FS = P('#4c5a62', top='#7c8c94', blotch=0.35, var='#465248', freq=0.7); FD = P('#2e383e', top='#4e5c64', blotch=0.3); FLAG = P('#28486a', top='#4c78a0', soft=True, blotch=0.3); GUN = P('#3a3e3c', top='#66706a', up=0.4, var='#4a6a5a'); PALE = G('#80d8d0', 0.45); OLDW = P('#4c463e', top='#746c60', blotch=0.35)
def hf_wall(k): k.wall(FS, FD, 3.0, cornice=False); k.box((4.06, 1.0, 0.25), (0, 0, 3.0), paint=FD); crenels(k, FS, 3.25); buttress(k, FS, FD, 2.6)
def hf_wall_b(k):  # days, in fives
    hf_wall(k); [k.box((0.05, 0.06, 0.4), (-1.35 + g * 0.72 + q * 0.12, -0.38, 0.8 + r * 0.58), paint=PAPER) for r in range(3) for g in range(4) for q in range(4)]; [k.box((0.05, 0.07, 0.62), (-1.42 + g * 0.72, -0.38, 0.8 + r * 0.58), rot=(0, 55, 0), paint=PAPER) for r in range(3) for g in range(4)]
def cannon(k, x=0, y=0, rot=0, s=1.0):
    def f():
        k.cyl(0.4, 0.27, 2.2, (0, 0.5, 0.95), rot=(86, 0, 0), n=10, paint=GUN); k.ball(0.38, (0, 0.55, 0.95), paint=GUN, sub=2); [k.cyl(0.45 - i * 0.05, 0.45 - i * 0.05, 0.14, (0, 0.3 - i * 0.9, 0.98 + i * 0.06), rot=(86, 0, 0), n=10, paint=GUN) for i in range(3)]; k.box((0.75, 1.9, 0.4), (0, 0.3, 0.4), paint=OLDW); k.cyl(0.17, 0.17, 0.04, (0, -1.69, 1.1), rot=(86, 0, 0), n=10, paint=BLACK)
        [k.cyl(0.42, 0.42, 0.16, (q * 0.48 - 0.08, yy, 0.42), rot=(0, 90, 0), n=10, paint=OLDW) for q in (-1, 1) for yy in (-0.35, 0.85)]
    at(k, x, y, rot, f, s)
def balls(k, x=0, y=0, n=3):
    for z in range(n): [k.ball(0.2, (x + (i - (n - z - 1) / 2) * 0.4, y + (j - (n - z - 1) / 2) * 0.4, 0.2 + z * 0.3), paint=GUN) for i in range(n - z) for j in range(n - z)]
def drum(k, x, y, s=1.0, z=0, rot=(0, 0, 0)):
    m = k.mark(); k.cyl(0.6, 0.6, 0.8, n=12, paint=FLAG); [k.cyl(0.65, 0.65, 0.12, (0, 0, q), n=12, paint=OLDW) for q in (0, 0.7)]; k.cyl(0.58, 0.58, 0.04, (0, 0, 0.82), n=12, paint=PAPER); [k.tube([(C(a) * 0.62, S(a) * 0.62, 0.1), (C(a + 0.26) * 0.62, S(a + 0.26) * 0.62, 0.72), (C(a + 0.52) * 0.62, S(a + 0.52) * 0.62, 0.1)], 0.025, ROPE, n=3) for a in [i * 0.785 for i in range(8)]]; k.group(m, (x, y, z), rot, s)
def plinthflag(k, x, y, h=4.0, rot=0): k.banner(x, y, h, 1.2, FLAG, OLDW, mark=P('#8a9088', top='#bcc4bc'), rot=rot, torn=True)
reg('hf', floor=lambda k: k.floor('check', F('#56646a'), F('#4e5c62')), floor2=lambda k: k.floor('border', F('#56646a'), F('#3e4a50')), floor3=lambda k: k.floor('runner', F('#56646a'), F('#34506c'), F('#7c8a88')),
    wall_a=hf_wall, wall_b=hf_wall_b, wall_c=lambda k: (hf_wall(k), k.box((0.9, 0.5, 0.9), (0, -0.2, 1.2), paint=BLACK), k.box((1.3, 0.3, 0.2), (0, -0.4, 2.1), paint=FD), k.banner(-1.0, -0.6, 2.9, 0.9, FLAG, OLDW, torn=True)),
    low=lambda k: (k.low(FS, FD, 0.6), [k.box((0.7, 0.6, 0.45), (x, 0, 0.8), paint=FS) for x in (-1.3, 0, 1.3)]), col=lambda k: (k.col(0, 0, 3.4, 0.62, FS, FD, n=8, cap=False), k.box((1.9, 1.9, 0.4), (0, 0, 3.4), paint=FD), [k.box((0.5, 0.5, 0.45), (sx * 0.65, sy * 0.65, 3.8), paint=FS) for sx in (-1, 1) for sy in (-1, 1)]), torch=torch(IRON, IRON, '#80d8d0'),
    cannon=lambda k: cannon(k), balls=lambda k: (balls(k), k.barrel(1.1, 0.2, OLDW)), bunk=lambda k: (k.bed(0, 0, OLDW, FLAG, two=True), k.chest(0, -1.6, OLDW, IRON, s=0.8)), drum=lambda k: drum(k, 0, 0), crates=lambda k: (k.crate(0, 0, 1.0, OLDW, 6, d=WOOD_D), k.crate(1.0, 0.2, 0.8, OLDW, -8, d=WOOD_D), k.crate(0.4, 0.1, 0.7, OLDW, 25, 1.0, d=WOOD_D)),
    dummy=lambda k: (k.cyl(0.08, 0.08, 1.7, n=5, paint=OLDW), k.box((1.7, 0.12, 0.12), (0, 0, 1.35), paint=OLDW), k.cyl(0.32, 0.4, 0.9, (0, 0, 0.75), n=8, paint=STRAW), k.ball(0.26, (0, 0, 1.9), paint=STRAW, sub=2), k.box((0.6, 0.1, 0.8), (0, -0.42, 0.85), paint=FLAG)), flag=lambda k: (k.box((0.9, 0.9, 0.4), paint=FD), plinthflag(k, 0, 0)), helms=lambda k: [(k.cyl(0.3, 0.2, 0.26, (x, y, 0.02), rot=(r, 0, r * 2), n=9, paint=GUN), k.cyl(0.36, 0.34, 0.06, (x, y, 0.02), rot=(r, 0, r * 2), n=9, paint=OLDW)) for x, y, r in ((-0.5, 0.2, 25), (0.5, -0.1, -70), (0, -0.7, 8))])
@model
def hf_rations(k):  # the ration store: the pot, the queue's rope, and four hundred empty bowls
    k.cauldron(0, 0.8, 1.6, P('#1e2a24', dark=1), fire=False); [k.box((0.2, 0.2, 3.6), (s * 2.0, 0.8, 0), paint=OLDW) for s in (-1, 1)]; k.box((4.6, 0.24, 0.24), (0, 0.8, 3.6), paint=OLDW); k.chain((0, 0.8, 3.6), (0, 0.8, 2.0)); BOWL = P('#6a5a44', top='#94806a')
    for x, y in ((-3.4, 1.2), (3.4, 1.4), (3.0, -0.4)): k.table(x, y, 1.9, 1.0, OLDW, rot=90); [k.cyl(0.12, 0.2, 0.12, (x + k.u(-0.3, 0.3), y + k.u(-0.7, 0.7), 0.85 + 0.1 * (i % 3)), n=8, paint=BOWL) for i in range(7)]
    for x in (-2.0, -0.7, 0.7): k.cyl(0.05, 0.05, 1.0, (x, -2.0, 0), n=5, paint=IRON); k.ball(0.09, (x, -2.0, 1.05), paint=BRASS)
    [k.chain((x, -2.0, 0.95), (x + 1.3, -2.0, 0.95), ROPE, 0.04, 0.25) for x in (-2.0, -0.7)]; k.stack(-3.8, 2.6, OLDW); k.lamp(0, 0, 7, '#80d8d0')
@model
def hf_drill(k):  # the yard: a rank of straw men, dressed by the right, and the sergeant's box
    for j in range(2): [at(k, -3.0 + i * 1.5, 1.8 - j * 1.8, 0, lambda: (k.cyl(0.08, 0.08, 1.7, n=5, paint=OLDW), k.box((1.2, 0.1, 0.1), (0, 0, 1.35), paint=OLDW), k.cyl(0.28, 0.36, 0.9, (0, 0, 0.75), n=8, paint=STRAW), k.ball(0.24, (0, 0, 1.88), paint=STRAW, sub=2), k.cyl(0.3, 0.18, 0.2, (0, 0, 2.0), n=8, paint=GUN))) for i in range(5)]
    k.box((1.6, 1.2, 0.8), (0, -2.6, 0), paint=OLDW); k.box((1.2, 0.5, 0.4), (0, -3.4, 0), paint=OLDW); plinthflag(k, -4.4, 2.0, 5.0); plinthflag(k, 4.4, 2.0, 5.0); k.rack(4.2, -1.2, OLDW, GUN, rot=-80); k.lamp(0, -1, 7, '#a0c8e0')
@model
def hf_drums(k):  # Pell's: the great drum in its frame, and the small ones he's worn out
    k.dais(3.0, 3.0, 0.4, 0, 0.8, FD, 2, round_=12); [k.box((0.35, 2.6, 0.35), (s * 1.9, 0.8, 0.4), paint=OLDW) for s in (-1, 1)]; [k.box((0.35, 0.35, 3.4), (s * 1.9, 0.8, 0.4), paint=OLDW) for s in (-1, 1)]; k.cyl(1.6, 1.6, 1.5, (0, 1.6, 2.7), rot=(90, 0, 0), n=16, paint=FLAG); [k.cyl(1.7, 1.7, 0.18, (0, y, 2.7), rot=(90, 0, 0), n=16, paint=OLDW) for y in (1.6, 0.35)]; k.cyl(1.5, 1.5, 0.06, (0, 0.14, 2.7), rot=(90, 0, 0), n=16, paint=PAPER)
    k.box((0.5, 0.05, 0.08), (0.2, 0.06, 2.9), rot=(0, 30, 0), paint=FD); drum(k, -3.2, -0.6, 1.1); drum(k, 3.1, -0.4, 1.0); drum(k, 2.5, -2.0, 0.9, 0.5, (80, 0, 30)); drum(k, -2.4, -2.2, 0.8); [k.cyl(0.04, 0.05, 1.1, (-0.6 + i * 0.3, -1.7, 0.06), rot=(90, 0, 60 + i * 25), n=5, paint=OLDW) for i in range(5)]; k.lamp(0, -0.8, 8, '#80d8d0')
@model
def hf_guns(k):  # the dead battery: three guns run out over the edge, and a nest in the fourth's place
    [cannon(k, x, 1.0, 180, 1.4) for x in (-3.2, 0)]; k.box((9.0, 0.8, 0.7), (0, 3.4, 0), paint=FS); [k.box((1.2, 0.9, 1.0), (x, 3.4, 0.7), paint=FS) for x in (-4.6, -1.6, 1.6, 4.6)]; balls(k, -1.6, -1.2, 4); k.barrel(1.4, -1.0, OLDW); k.barrel(2.2, -1.4, OLDW, side=True, rot=20)
    for i in range(4): k.tube([(3.2 + X * (1.5 - i * 0.12), 1.0 + Y * (1.5 - i * 0.12), 0.2 + i * 0.2) for X, Y, _ in ringed(9, 1)] + [(4.7 - i * 0.12, 1.0, 0.2 + i * 0.2)], 0.2, OLDW if i % 2 else FLAG, n=5)
    k.bones(6, 0.9, 3.2, 1.0, 0.4); k.lamp(0, -0.5, 7, '#ffb070')
@model
def hf_chapel(k):  # the chapel of relief: an altar to whoever's coming, a boat's lantern lit for them
    k.dais(6.0, 4.0, 0.7, 0, 1.4, FS, 3); k.box((2.6, 1.1, 1.0), (0, 1.8, 0.7), paint=FD); k.box((2.7, 0.7, 0.05), (0, 1.8, 1.7), paint=FLAG); k.arch(0, 3.0, 3.2, 5.0, FS, FD, t=0.6, pointed=True, z=0.4); k.chain((0, 3.0, 5.0), (0, 2.4, 3.6)); k.cyl(0.4, 0.4, 0.1, (0, 2.4, 2.6), n=8, paint=BRASS); k.cyl(0.3, 0.3, 0.8, (0, 2.4, 2.7), n=8, paint=PALE); k.cyl(0.45, 0.08, 0.4, (0, 2.4, 3.5), n=8, paint=BRASS)
    for s in (-1, 1): [k.bench(s * 1.8, -1.7 - i * 1.3, 2.3, OLDW) for i in range(2)]; plinthflag(k, s * 3.6, 2.6, 4.6); k.candles(s * 1.0, 1.7, 0.2, BRASS, z=1.72, lamp=False)
    k.lamp(0, 1.0, 9, '#80d8d0')
