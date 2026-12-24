# Outland's sixteen dungeons, each after its own self in The Burning Crusade: Hellfire Citadel's three wings, Coilfang's three,
# Auchindoun's four, the two Caverns of Time, Tempest Keep's three and the Magisters' Terrace. Each has its floor, walls (or
# rock, or trees), columns and light, what its rooms are furnished with, and its set pieces. Rooms' names are in
# scripts/wow-maps/outland/dungeons.txt.
from dungeonkit import *
from dg_halls import reg, F, buttress, window, crenels, torch, feast

def ring(k, r, z, w, p, x=0, y=0, n=28): k.tube([(x + math.cos(i / n * 6.2832) * r, y + math.sin(i / n * 6.2832) * r, z) for i in range(n + 1)], w, p, n=4, flat=(1, 0.5))
def star(k, r, z, w, p, pts=5, x=0, y=0): [k.tube([(x + math.cos(i / pts * 6.2832 + 1.5708) * r, y + math.sin(i / pts * 6.2832 + 1.5708) * r, z), (x + math.cos((i + 2) / pts * 6.2832 + 1.5708) * r, y + math.sin((i + 2) / pts * 6.2832 + 1.5708) * r, z)], w, p, n=3) for i in range(pts)]
def around(n, r, a0=0.0): return [(math.cos(i / n * 6.2832 + a0) * r, math.sin(i / n * 6.2832 + a0) * r, math.degrees(i / n * 6.2832 + a0)) for i in range(n)]
def at(k, x, y, rot, f, z=0): m = k.mark(); f(); k.group(m, (x, y, z), (0, 0, rot))
def horn(k, pts, r, p, n=6): k.tube(pts, [r * (1 - 0.92 * (i / (len(pts) - 1)) ** 1.3) for i in range(len(pts))], p, n=n)
def cell(k, x, y, rot, p, bars=IRON, w=2.6, h=2.8):
    def f(): k.box((w + 0.4, 0.3, h + 0.3), (0, 1.3, 0), paint=p); [k.box((0.35, 2.4, h + 0.3), (s * (w / 2 + 0.1), 0.1, 0), paint=p) for s in (-1, 1)]; k.box((w + 0.6, 2.8, 0.3), (0, 0.1, h + 0.2), paint=p); [k.cyl(0.05, 0.05, h, (-w / 2 + 0.2 + i * (w - 0.4) / 6, -1.0, 0), n=5, paint=flat(bars)) for i in range(7)]; k.box((w, 0.12, 0.12), (0, -1.0, h * 0.5), paint=bars)
    at(k, x, y, rot, f)

# ==== Hellfire Citadel: fel orcs' iron and dark hide, spikes leaning inward, red cloth ====
HF = P('#4c3630', top='#7a5648', blotch=0.4, var='#33222a', freq=0.7); HFD = P('#2a1f20', top='#4a383a', blotch=0.35); HFI = P('#2c2a30', top='#5c5a66', up=0.35, var='#40302c'); HFR = P('#6a1614', top='#9a2a20', dark=0.6, soft=True); TUSK = P('#8a7a60', top='#d0c09a', smooth=True, dark=0.5)
def spikes(k, p, z, n=4, out=0.9, h=1.3, y=0): [horn(k, [(-1.5 + i * 3.0 / (n - 1), y, z), (-1.5 + i * 3.0 / (n - 1), y - out * 0.7, z + h * 0.5), (-1.5 + i * 3.0 / (n - 1), y - out * 0.45, z + h)], 0.2, p) for i in range(n)]
def hf(code, stone, dark, iron, cloth, glow, col):
    reg(code, wall_a=lambda k: (k.wall(stone, dark, 3.2), buttress(k, iron, iron), spikes(k, iron, 3.0), k.box((3.6, 0.12, 0.35), (0, -0.4, 2.2), paint=iron)),
        wall_b=lambda k: (k.wall(stone, dark, 3.2), buttress(k, iron, iron), k.banner(0, -0.55, 3.0, 1.4, cloth, mark=iron, torn=True), spikes(k, iron, 3.0, 3)),
        wall_c=lambda k: (k.wall(stone, dark, 3.2), buttress(k, iron, iron), k.box((1.7, 0.2, 1.9), (0, -0.38, 0.6), paint=BLACK), [k.cyl(0.05, 0.05, 1.9, (x, -0.5, 0.6), n=5, paint=flat(iron)) for x in (-0.6, -0.2, 0.2, 0.6)], k.dia(0.5, 0, -0.45, 2.8, glow, 0.12), k.lamp(0, -1.2, 4, col)),
        low=lambda k: (k.low(stone, dark, 0.7), [k.cyl(0.13, 0.01, 0.8, (x, 0, 0.7), n=5, paint=iron) for x in (-1.3, 0, 1.3)]),
        col=lambda k: (k.box((1.3, 1.3, 0.6), paint=dark), k.box((0.95, 0.95, 3.7), (0, 0, 0.5), paint=iron, taper=0.72), [horn(k, [(s * 0.4, 0, 3.0), (s * 1.1, 0, 3.7), (s * 0.8, 0, 4.9)], 0.2, iron) for s in (-1, 1)]),
        torch=lambda k: ([k.tube([(math.cos(a) * 0.5, math.sin(a) * 0.5, 0), (math.cos(a) * 0.15, math.sin(a) * 0.15, 0.7), (math.cos(a) * 0.5, math.sin(a) * 0.5, 1.4)], [0.09, 0.07, 0.03], iron, n=5) for a in (0.5, 2.6, 4.7)], k.cyl(0.2, 0.42, 0.3, (0, 0, 0.95), n=8, paint=iron), k.lamp(0, 0, 6, col)),
        rack=lambda k: k.rack(0, 0), crates=lambda k: (k.crate(0, 0), k.crate(1.0, 0.2, 0.75, rot=15), k.crate(0.3, 0.1, 0.7, rot=30, z=0.9)), bones=lambda k: k.bones(7, 0.9, h=0.35), pikes=lambda k: (k.pike(-0.6, 0, 2.3), k.pike(0.5, 0.2, 2.0, lean=6)))
hf('hfr', HF, HFD, HFI, HFR, G('#ff6a20', 0.6), '#ff8a3a'); reg('hfr', floor=lambda k: k.floor('slabs', F('#5e463c'), F('#46342e')), floor2=lambda k: k.floor('plates', F('#4a3c3c'), F('#2e2628')), tent=lambda k: (k.cyl(1.7, 0.2, 2.2, n=6, paint=HFR, rings=3, jitter=0.08), [k.tube([(math.cos(a) * 1.7, math.sin(a) * 1.7, 0), (math.cos(a + 3.3) * 0.25, math.sin(a + 3.3) * 0.25, 2.9)], 0.06, WOOD_D, n=4) for a in (0.2, 1.8, 3.4, 5.0)], k.box((0.9, 0.5, 1.2), (0, -1.4, 0), paint=BLACK, taper=0.5)), fire=lambda k: (k.rubble(8, 0.6, 0.75, HFD, (0.2, 0.3)), k.flame(0, 0, 0.05, 0.5), k.lamp(0, 0, 7)))
@model
def hfr_barricade(k):
    for x in (-3.4, 0, 3.4):
        k.tube([(x - 1.7, 0, 0.5), (x + 1.7, 0, 0.6)], 0.2, WOOD_D, n=6)
        for i in range(5): u = -1.4 + i * 0.7; w = 1 if i % 2 else -1; k.tube([(x + u - w * 0.75, 0.5, 0.0), (x + u, 0, 0.75), (x + u + w * 0.9, -0.5, 1.9)], [0.16, 0.14, 0.01], WOOD, n=5)
    k.banner(-5.4, 0.6, 4.0, 1.4, HFR, mark=HFI, torn=True); k.banner(5.4, 0.6, 4.0, 1.4, HFR, mark=HFI, torn=True); k.brazier(-5.4, -1.4, HFI); k.brazier(5.4, -1.4, HFI); k.crate(1.8, 2.2); k.crate(2.8, 2.4, 0.7, rot=20); k.pike(-2, 2.4); k.bones(6, 0.8, -3.2, 2.4)
@model
def hfr_kennel(k):
    for x in (-3.3, 0, 3.3): k.cage(x, 1.6, 2.8, 3.0, 2.4, HFI, open_=x == 3.3); k.box((2.2, 2.4, 0.08), (x, 1.6, 0), paint=STRAW); [horn(k, [(x + s * 1.4, 0.1, 2.2), (x + s * 1.7, -0.5, 2.8), (x + s * 1.4, -0.5, 3.7)], 0.17, TUSK) for s in (-1, 1)]
    k.bones(9, 1.1, 0.4, -2.0, 0.4); k.box((1.8, 0.9, 0.45), (-3.2, -1.8, 0), paint=WOOD_D); k.ball(0.35, (-3.2, -1.8, 0.5), scale=(1.8, 1, 0.6), paint=MEAT); k.brazier(3.6, -2.0, HFI); k.cyl(0.18, 0.14, 1.2, (1.6, -1.8, 0), n=6, paint=WOOD_D); k.chain((1.6, -1.8, 1.1), (2.6, -2.8, 0.1))
@model
def hfr_warmachine(k):   # a fel orc demolisher: wheels, a hide roof, a ram under it with a horned head
    k.box((3.0, 5.4, 0.4), (0, 0, 1.0), paint=WOOD_D)
    for s in (-1, 1):
        for y in (-1.8, 1.8): k.cyl(1.0, 1.0, 0.35, (s * 1.7, y, 1.0), rot=(0, 90 * s, 0), n=12, paint=WOOD); k.cyl(0.3, 0.2, 0.55, (s * 1.75, y, 1.0), rot=(0, 90 * s, 0), n=8, paint=HFI)
        [k.box((0.25, 0.25, 2.2), (s * 1.35, y, 1.3), paint=WOOD) for y in (-2.3, 0, 2.3)]; k.box((2.2, 5.6, 0.16), (s * 0.95, 0, 3.75), rot=(0, 30 * s, 0), paint=HFR)
    k.tube([(0, 2.8, 2.0), (0, -3.4, 1.9)], 0.38, WOOD, n=8); k.cyl(0.62, 0.25, 1.0, (0, -3.2, 1.9), rot=(90, 0, 0), n=8, paint=HFI); [horn(k, [(s * 0.4, -3.4, 2.1), (s * 1.2, -3.8, 2.4), (s * 1.1, -4.7, 2.9)], 0.22, TUSK) for s in (-1, 1)]; [k.chain((0, y, 3.9), (0, y, 2.2)) for y in (-1.6, 1.6)]; k.rubble(6, 3, 4, HFD); k.barrel(2.9, 2.6)
@model
def hfr_felcircle(k):
    k.dais(9, 9, 0.5, p=HFD, n=2, round_=12); ring(k, 3.3, 0.53, 0.12, FEL); ring(k, 2.7, 0.53, 0.07, FEL); star(k, 2.7, 0.53, 0.07, FEL); k.flame(0, 0, 0.5, 0.7, FEL, GHOST); k.lamp(0, 0, 9, '#70ff40')
    for x, y, r in around(6, 5.2, 0.5): horn(k, [(x, y, 0), (x * 1.06, y * 1.06, 1.8), (x * 0.86, y * 0.86, 3.6)], 0.42, HFI); k.skull(x * 0.86, y * 0.86, 0.45, 0.8, rot=r + 90, eyes=FEL)
@model
def hfr_banner(k):   # where the Herald flies in from: a jutting perch with great horns, and the citadel's colours
    k.dais(7, 6, 0.6, p=HFI, n=2)
    for s in (-1, 1): horn(k, [(s * 3.6, 1.4, 0), (s * 4.8, 1.2, 2.6), (s * 4.2, 0.8, 5.0), (s * 2.6, 0.4, 6.4)], 0.62, HFI, 7); k.brazier(s * 2.6, -1.6, HFI, z=0.6); horn(k, [(s * 2.0, 2.2, 0.6), (s * 2.5, 2.4, 1.8), (s * 2.1, 2.2, 3.0)], 0.3, TUSK)
    k.box((0.4, 0.4, 6.0), (0, 1.9, 0.6), paint=WOOD_D); k.box((3.4, 0.3, 0.3), (0, 1.8, 5.9), paint=HFI); k.box((2.6, 0.08, 4.0), (0, 1.65, 1.9), paint=HFR); k.dia(1.3, 0, 1.55, 4.0, HFI, 0.1); k.skull(0, 1.6, 6.1, 1.8, horns=True, p=TUSK); k.bones(5, 0.8, 1.2, -0.4, 0.3)

# ---- the Blood Furnaces: black-violet iron, vats and lamps of fel green ----
BF = P('#3a3444', top='#5e566e', blotch=0.35, var='#262a34', freq=0.7); BFD = P('#1e1b26', top='#383446', blotch=0.3); BFI = P('#2a2834', top='#565468', up=0.35); BFP = P('#3c1c44', top='#5e2e68', soft=True)
hf('bfu', BF, BFD, BFI, BFP, FEL, '#80ff50'); reg('bfu', floor=lambda k: k.floor('slabs', F('#454052'), F('#332f40')), floor2=lambda k: k.floor('plates', F('#3a3846'), F('#24222e')), vat=lambda k: (k.tank(0, 0, 2.4, 0.75, BFI, FEL), k.lamp(0, 0, 4, '#70ff40')), table=lambda k: (k.box((2.4, 1.1, 0.18), (0, 0, 0.85), paint=BFI), [k.box((0.2, 0.9, 0.85), (s * 0.95, 0, 0), paint=BFD) for s in (-1, 1)], k.box((1.9, 0.8, 0.05), (0, 0, 1.03), paint=MEAT), k.cyl(0.14, 0.1, 0.35, (0.9, 0.3, 1.03), n=7, paint=FEL)), slime=lambda k: (k.disc(0.95, (0, 0, 0.05), paint=F('#2c5a1c'), n=12), k.disc(0.6, (0.1, 0.05, 0.07), paint=G('#3f8f28', 0.4), n=10), k.disc(0.35, (1.1, 0.6, 0.05), paint=F('#2c5a1c'), n=8)), pipes=lambda k: (k.pipe([(-1.6, 0, 0.5), (0.6, 0, 0.5), (0.6, 0, 2.6)], 0.22, BFI, BFD), k.pipe([(-1.6, 0.2, 1.1), (1.6, 0.2, 1.1)], 0.15, BFI, BFD)))
def lampvat(k, x, y, s=1.0):   # the furnace's own: a bulb of fel fire held between hooked arms
    k.cyl(0.9 * s, 0.7 * s, 0.6 * s, (x, y, 0), n=8, paint=BFI); k.ball(0.75 * s, (x, y, 1.9 * s), scale=(1, 1, 1.15), paint=FEL, sub=2); k.cyl(0.35 * s, 0.6 * s, 0.6 * s, (x, y, 0.6 * s), n=8, paint=BFD); k.cyl(0.6 * s, 0.1 * s, 0.7 * s, (x, y, 2.6 * s), n=8, paint=BFI)
    for a in range(4): c, d = math.cos(a * 1.57 + 0.78), math.sin(a * 1.57 + 0.78); k.tube([(x + c * 0.6 * s, y + d * 0.6 * s, 0.5 * s), (x + c * 1.25 * s, y + d * 1.25 * s, 1.7 * s), (x + c * 0.4 * s, y + d * 0.4 * s, 3.0 * s)], [0.14 * s, 0.12 * s, 0.08 * s], BFI, n=5)
    k.lamp(x, y, 6, '#70ff40')
@model
def bfu_maker(k):   # the steps where an orc is made: a grille stair to a seat under a lamp of fel
    k.dais(6.4, 4.0, 1.4, 0, 1.8, BFD, 1); k.stairs(3.0, 5, 0, -0.4, BFI, 0.28, 0.45); [k.box((2.8, 0.12, 0.04), (0, -0.5 - i * 0.42, 0.24 + (4 - i) * 0.28), paint=FEL) for i in range(5)]; k.throne(0, 2.2, BFI, BFD, FEL, 1.1, 3.2, z=1.4)
    for s in (-1, 1): [horn(k, [(s * (1.9 + 0.55 * i), 0.4, 1.3), (s * (2.2 + 0.55 * i), -0.2, 2.0), (s * (2.1 + 0.55 * i), -0.3, 2.9)], 0.15, TUSK) for i in range(3)]; lampvat(k, s * 4.6, 0.4, 0.95)
    k.cyl(1.5, 0.5, 0.7, (0, 2.0, 5.2), n=10, paint=FEL); [k.tube([(s * 2.6, 3.4, 1.0), (s * 2.6, 3.0, 4.6), (0, 2.2, 6.1)], [0.32, 0.26, 0.2], BFI, n=6) for s in (-1, 1)]; k.lamp(0, 1.0, 9, '#70ff40')
@model
def bfu_cells(k): [cell(k, x, 1.6, 0, BF, BFI) for x in (-3.4, 0, 3.4)]; [k.chain((x, 0.9, 2.7), (x + 0.4, 0.8, 1.2)) for x in (-3.8, 0.2, 3.0)]; k.bones(8, 0.9, -2, -1.6, 0.4); lampvat(k, 0, -3.0, 0.7)
@model
def bfu_vats(k): [(k.tank(x, 1.2, 3.8, 1.15, BFI, FEL, BFD), k.lamp(x, 0, 5, '#70ff40')) for x in (-3.6, 0, 3.6)]; k.pipe([(-3.6, 1.2, 4.5), (-3.6, 1.2, 5.2), (3.6, 1.2, 5.2), (3.6, 1.2, 4.5)], 0.25, BFI, BFD); k.disc(1.6, (1.6, -1.7, 0.05), paint=FEL, n=11); k.disc(0.9, (-2.2, -2.0, 0.05), paint=FEL, n=9); k.bones(5, 0.7, -0.4, -2.8, 0.3)
@model
def bfu_pit(k):   # Keli'dan's ring: a grating of iron, a white star laid on it, five who channel round it
    k.dais(10.5, 10.5, 0.35, p=BFD, round_=16); k.disc(4.3, (0, 0, 0.37), paint=G('#1f7a50', 0.4), n=20); WH = G('#a8d8c0', 0.5)
    [k.box((0.14, 2 * math.sqrt(max(0.1, 18 - u * u)), 0.12), (u, 0, 0.36), paint=flat(BFI)) for u in [-3.6 + 0.9 * i for i in range(9)]]; [k.box((2 * math.sqrt(max(0.1, 18 - u * u)), 0.14, 0.12), (0, u, 0.36), paint=flat(BFI)) for u in [-3.6 + 0.9 * i for i in range(9)]]
    star(k, 3.6, 0.55, 0.09, WH); ring(k, 4.4, 0.5, 0.2, BFI); k.lamp(0, 0, 10, '#60ffb0')
    for x, y, r in around(5, 4.6, 1.5708): horn(k, [(x, y, 0.3), (x * 1.12, y * 1.12, 1.5), (x * 1.0, y * 1.0, 2.9)], 0.35, BFI); k.ball(0.22, (x, y, 0.75), paint=FEL)

# ---- the Shattered Hall: red-brown stone, braziers, the fel orcs' trophies ----
SH = P('#5a3a30', top='#866050', blotch=0.4, var='#3c2628', freq=0.7); SHD = P('#2e2022', top='#503a38', blotch=0.3); SHI = P('#38343a', top='#6e6a74', up=0.35)
hf('shh', SH, SHD, SHI, HFR, G('#ff3a10', 0.6), '#ff7030'); reg('shh', floor=lambda k: k.floor('slabs', F('#64463a'), F('#4a332c')), floor2=lambda k: k.floor('border', F('#56403a'), F('#7a3a28')), brazier=lambda k: k.brazier(0, 0, SHI), dummy=lambda k: (k.cyl(0.14, 0.12, 1.9, n=6, paint=WOOD_D), k.box((1.5, 0.16, 0.16), (0, 0, 1.4), paint=WOOD), k.ball(0.42, (0, 0, 1.3), scale=(1, 0.8, 1.3), paint=STRAW), k.ball(0.26, (0, 0, 2.05), paint=STRAW)))
@model
def shh_statue(k):   # the father of them: a warlord in iron, axe grounded
    k.statue(0, 0.6, 6.0, SHI, SHD, plinth=1.4, weapon='axe', wide=1.35); [horn(k, [(s * 1.0, 0.6, 5.7), (s * 2.0, 0.5, 6.4), (s * 1.8, 0.3, 7.6)], 0.3, TUSK) for s in (-1, 1)]; [k.brazier(s * 2.8, -1.4, SHI) for s in (-1, 1)]; [k.skull(-1.2 + i * 0.6, -1.0, 0.1, 0.8) for i in range(5)]
@model
def shh_throne(k):
    k.dais(8, 6, 0.9, 0, 0.8, SHD, 3); k.throne(0, 1.6, SHI, SHD, HFR, 1.3, 4.0, z=0.9)
    for s in (-1, 1): horn(k, [(s * 1.5, 2.2, 0.9), (s * 3.0, 2.0, 3.0), (s * 2.6, 1.6, 5.0), (s * 1.3, 1.4, 6.0)], 0.42, TUSK, 7); k.brazier(s * 3.2, -0.6, SHI, fire=FEL, fire2=GHOST, colour='#80ff40', z=0.6); k.banner(s * 4.9, 1.8, 4.2, 1.4, HFR, mark=SHI, torn=True)
    ring(k, 1.6, 0.05, 0.1, FEL, 0, -4.0); star(k, 1.6, 0.05, 0.06, FEL, 5, 0, -4.0)
@model
def shh_sewer(k):   # an arch in the wall, a grating, and what comes out of it
    k.arch(0, 2.0, 4.0, 3.4, SH, SHD, 0.9); k.box((3.8, 0.2, 3.2), (0, 2.6, 0), paint=BLACK); [k.cyl(0.08, 0.08, 3.4, (x, 2.0, 0), n=5, paint=flat(SHI)) for x in (-1.5, -1.0, 1.0, 1.5)]; k.box((3.0, 5.4, 0.1), (0, -0.9, 0), paint=G('#4a8a2a', 0.35)); [k.box((0.5, 5.6, 0.45), (s * 1.8, -0.9, 0), paint=SHD) for s in (-1, 1)]; k.barrel(3.0, 0.4); k.barrel(3.3, -0.8, side=True, rot=40); k.bones(6, 0.8, -3.0, -0.6, 0.3); k.lamp(0, -1, 7, '#90e040')
@model
def shh_ring(k):   # a sparring ring roped with chain
    k.dais(8, 8, 0.3, p=SHD, round_=8); k.disc(3.3, (0, 0, 0.32), paint=F('#8a6a4a'), n=16); P_ = around(8, 3.9, 0.39)
    for i, (x, y, r) in enumerate(P_): k.cyl(0.17, 0.13, 1.5, (x, y, 0.3), n=6, paint=SHI); k.cyl(0.17, 0.0, 0.4, (x, y, 1.8), n=6, paint=SHI); X, Y, _ = P_[(i + 1) % 8]; i == 5 or k.chain((x, y, 1.6), (X, Y, 1.6), SHI, sag=0.4)
    k.rack(-5.6, 1.0, rot=90); k.rack(5.6, 1.0, rot=-90); k.box((0.5, 0.1, 0.02), (0.6, 0.8, 0.34), paint=STEEL)
@model
def shh_arena(k):
    k.dais(11, 11, 0.3, p=SHD, round_=14); k.disc(4.6, (0, 0, 0.32), paint=F('#7a5640'), n=18); ring(k, 4.8, 0.36, 0.2, SHI)
    for x, y, r in around(6, 5.6, 0.52): horn(k, [(x, y, 0), (x * 1.12, y * 1.12, 2.2), (x * 0.92, y * 0.92, 4.6)], 0.5, SHI, 7); k.skull(x * 0.94, y * 0.94, 1.6, 1.1, rot=r + 90)
    [k.brazier(math.cos(a) * 5.4, math.sin(a) * 5.4, SHI) for a in (0, 3.1416)]; k.bones(6, 0.8, 1.6, 1.4, 0.3)
@model
def shh_blades(k):   # Kargath's gate of swords
    for i in range(7):
        a = 0.35 + i * 0.405; x, y = math.cos(a) * 5.0, math.sin(a) * 2.6 + 0.2; h = 4.4 + 1.6 * math.sin(a); m = k.mark(); k.box((0.75, 0.16, h), (0, 0, 0), paint=STEEL, taper=0.75); k.cyl(0.3, 0.0, 0.8, (0, 0, h), n=4, paint=STEEL); k.box((1.5, 0.35, 0.35), (0, 0, 0.9), paint=SHI); k.group(m, (x, y, 0), (0, (a - 1.57) * 14, 0))
    k.dais(6, 3.4, 0.4, 0, 0.6, SHD, 2); k.throne(0, 1.2, SHI, SHD, HFR, 1.1, 3.0, z=0.4); [k.brazier(s * 3.4, -1.8, SHI) for s in (-1, 1)]; k.bones(5, 0.7, 0.8, -1.8, 0.3)

# ==== Coilfang Reservoir: violet caves, the naga's copper pipes over them, glowing water and mushrooms ====
VR = P('#4a4062', top='#7a6c92', blotch=0.45, var='#3a4a5c', freq=0.6); VRD = P('#2c2840', top='#4c4664', blotch=0.35); COP = P('#6a4030', top='#b0704a', up=0.4, var='#3a6a64', freq=1.2); TEAL = P('#1e4a50', top='#4a8a88', up=0.35, blotch=0.3); AQUA = G('#40d8e0', 0.55); CAPB = G('#3aa0e0', 0.45, '#2a6ab0'); CAPO = P('#a04a22', top='#e08040', smooth=True, soft=True); STEM = P('#8a86a0', top='#d0c8dc', smooth=True, soft=True); ALGA = P('#1e5a4a', top='#4aa07a', smooth=True, soft=True)
def coral(k, x, y, s, p=TEAL): [horn(k, [(x, y, 0), (x + math.cos(a) * 0.5 * s, y + math.sin(a) * 0.5 * s, 0.7 * s), (x + math.cos(a + 0.5) * 0.7 * s, y + math.sin(a + 0.5) * 0.7 * s, 1.5 * s)], 0.17 * s, p, 5) for a in (0.2, 1.5, 2.9, 4.2, 5.3)]
def caves(code, rock, dark, glow, col):
    reg(code, rock_a=lambda k: (k.heap(rock, 2.4, 3.4), k.cyl(0.7, 0.06, 3.4, (0.7, 0.4, 0.6), n=7, paint=rock, jitter=0.2, rings=3)), rock_b=lambda k: (k.heap(rock, 2.3, 2.7, 6), [k.shroom(x, y, h, r, CAPB) for x, y, h, r in ((1.6, -1.9, 0.8, 0.4), (0.9, -2.3, 0.5, 0.28))]), rock_c=lambda k: (k.heap(dark, 2.4, 3.0), k.pipe([(-2.4, -1.9, 1.0), (0.4, -2.1, 1.1), (0.6, -1.6, 2.8)], 0.3, COP, TEAL)),
        torch=lambda k: (k.tube([(0, 0, 0), (0.1, 0, 1.0), (0, -0.1, 1.9)], [0.13, 0.08, 0.05], COP, n=5), k.ball(0.3, (0, -0.15, 2.0), paint=glow, sub=2), k.lamp(0, 0, 6, col)), shrooms=lambda k: [k.shroom(*q, CAPB if i % 2 else CAPO) for i, q in enumerate(((0, 0, 1.3, 0.55), (0.7, 0.3, 0.8, 0.36), (-0.5, 0.5, 0.6, 0.3)))], coral=lambda k: coral(k, 0, 0, 0.9), weed=lambda k: k.fern(0, 0, 0.9, ALGA), stalag=lambda k: [k.cyl(0.35 - 0.07 * i, 0.03, 1.8 - 0.4 * i, (0.5 * i - 0.4, 0.3 * (i % 2), 0), n=6, paint=rock, jitter=0.12, rings=2) for i in range(3)])
caves('spn', VR, VRD, AQUA, '#50d0e0')
@model
def spn_cage(k):
    for x, y, r in ((-2.8, 0.8, 8), (0.6, 1.8, -6), (3.6, 0.2, 14)): m = k.mark(); k.cyl(1.5, 1.5, 0.25, n=10, paint=COP); [k.tube([(math.cos(a) * 1.35, math.sin(a) * 1.35, 0.2), (math.cos(a) * 1.5, math.sin(a) * 1.5, 1.5), (0, 0, 3.0)], 0.06, flat(COP), n=4) for a in [i * 0.628 for i in range(10)]]; k.ball(0.24, (0, 0, 3.05), paint=TEAL); k.group(m, (x, y, 0), (0, 0, r))
    k.bones(5, 0.7, -0.6, -1.6, 0.3); k.chain((0.6, 1.8, 3.0), (3.6, 0.2, 3.0), sag=0.5); coral(k, 5.6, 1.8, 1.0); k.shroom(-5.0, 1.8, 1.9, 0.9, CAPB)
@model
def spn_crystal(k): k.rubble(9, 2.2, 3.2, VR, (0.5, 1.0)); k.crystal(0, 0, 5.6, 0.95, ARCANE, 3); [k.crystal(x, y, h, 0.45, FROST, l, r) for x, y, h, l, r in ((1.3, 0.5, 3.0, 16, 10), (-1.2, 0.3, 2.6, -18, 0), (0.3, -1.3, 1.9, 8, 40), (-0.8, 1.2, 3.2, -8, 70))]; k.lamp(0, -1, 10, '#60b0ff')
@model
def spn_pens(k):   # the slaves' pens: hurdles of copper and shell
    for x in (-3.6, 0, 3.6):
        for i in range(4): k.cyl(0.13, 0.05, 2.0 + 0.3 * (i % 2), (x - 1.5 + i, -0.6, 0), n=5, paint=COP)
        k.box((3.4, 0.14, 0.16), (x, -0.6, 0.7), paint=COP); k.box((3.4, 0.14, 0.16), (x, -0.6, 1.4), paint=COP); k.box((2.2, 1.6, 0.08), (x, 1.4, 0), paint=STRAW)
        for s in (-1, 1): k.box((0.14, 3.0, 0.16), (x + s * 1.75, 0.9, 1.1), paint=COP)
    k.urn(-1.8, 2.2, 0.8, TEAL); k.bones(4, 0.5, 3.2, 1.4, 0.2); k.crate(5.8, 0.2, d=TEAL); k.lantern(0, -0.8, 1.9, COP, AQUA)
@model
def spn_pump(k):   # Mennu's: a naga engine drawing at the pool
    k.cyl(2.3, 1.9, 1.0, n=12, paint=TEAL); k.cyl(1.5, 1.3, 3.2, (0, 0, 1.0), n=10, paint=COP); k.ball(1.4, (0, 0, 4.3), scale=(1, 1, 0.7), paint=COP, sub=2); [k.cyl(1.6, 1.6, 0.25, (0, 0, z), n=12, paint=TEAL) for z in (1.6, 3.4)]; k.ball(0.5, (0, -1.35, 2.5), paint=AQUA, sub=2)
    for s in (-1, 1): k.pipe([(s * 1.2, 0, 2.0), (s * 3.4, 0, 2.0), (s * 3.4, -0.4, 0.2)], 0.42, COP, TEAL); k.pipe([(s * 0.9, 0.8, 4.2), (s * 2.4, 1.6, 4.6), (s * 3.0, 2.8, 0.2)], 0.3, COP, TEAL); horn(k, [(s * 1.0, -0.6, 4.7), (s * 1.8, -0.8, 5.5), (s * 1.5, -0.8, 6.6)], 0.24, TEAL)
    k.pool(1.4, VRD, AQUA, 3.8, -1.8); k.lamp(0, -2, 8, '#50e0e0')
@model
def spn_pipes(k):
    for x, h in ((-4.2, 4.2), (-1.4, 5.2), (1.4, 4.6), (4.2, 3.8)): k.pipe([(x, 2.0, 0), (x, 1.6, h * 0.6), (x, 0.4, h), (x, -1.4, h * 0.75), (x, -1.8, 0.1)], 0.5, COP, TEAL); k.cyl(0.8, 0.7, 0.4, (x, -1.8, 0), n=9, paint=TEAL); k.cyl(0.85, 0.75, 0.4, (x, 2.0, 0), n=9, paint=TEAL)
    k.gear(0, 0.1, 2.0, 1.1, 0.25, COP, rot=(90, 0, 0)); k.box((10, 0.25, 0.25), (0, 0.8, 2.6), paint=TEAL); k.lamp(0, -2, 7, '#50d0e0')
@model
def spn_shells(k):   # the crab's midden
    SHE = P('#8a5a4a', top='#d89a78', smooth=True, blotch=0.3); k.heap(VRD, 0.1, 0.1, 0)
    for x, y, s in ((-1.8, 0.8, 1.5), (1.6, 1.2, 1.2), (0.2, -1.0, 0.9), (3.6, -0.4, 0.8), (-3.8, -0.8, 0.8)): k.ball(s, (x, y, s * 0.15), scale=(1.25, 1, 0.65), paint=SHE, sub=2); [horn(k, [(x + math.cos(a) * s * 0.9, y + math.sin(a) * s * 0.75, s * 0.4), (x + math.cos(a) * s * 1.3, y + math.sin(a) * s * 1.1, s * 0.7), (x + math.cos(a) * s * 1.4, y + math.sin(a) * s * 1.2, s * 1.1)], s * 0.12, BONE, 5) for a in (0.3, 1.4, 2.6, 3.8, 5.2)]
    k.bones(8, 1.4, 1.6, -2.6, 0.3); coral(k, -3.4, 2.4, 1.2); coral(k, 4.4, 2.0, 1.0); k.lamp(0, 0, 6, '#50c0e0')
@model
def spn_quagmire(k): k.pool(3.6, VRD, G('#4a7a3a', 0.35), n=18, stones=14); [k.shroom(x, y, h, r, c, STEM) for x, y, h, r, c in ((-4.0, 2.0, 4.2, 1.9, CAPB), (4.2, 2.2, 3.2, 1.5, CAPO), (3.4, -3.0, 1.4, 0.7, CAPB), (-3.8, -2.6, 1.0, 0.5, CAPO))]; k.fern(-1.8, 3.8, 1.2, ALGA); k.fern(2.0, 4.0, 1.4, ALGA); k.bones(6, 0.9, 0, -4.2, 0.3); k.lamp(-3, 1, 8, '#60c0f0'); k.lamp(0, 0, 6, '#90d060')

# ---- the Underbogs: warm murk, giant fungus, spores ----
UR = P('#5a4a3e', top='#8a7a58', blotch=0.5, var='#4a5a3a', freq=0.6); URD = P('#3a3230', top='#5e5444', blotch=0.4); GIL = P('#b89a70', top='#ecd4a0', smooth=True, soft=True); CAPR = P('#5a2450', top='#94487c', smooth=True, soft=True); SPOT = G('#ffd070', 0.5); SPORE = G('#ffb850', 0.55)
caves('ubg', UR, URD, SPORE, '#ffc060'); reg('ubg', rock_b=lambda k: (k.heap(UR, 2.3, 2.7, 6), [k.shroom(x, y, h, r, c) for x, y, h, r, c in ((1.6, -1.9, 1.2, 0.6, CAPO), (0.7, -2.4, 0.7, 0.35, CAPR))]), rock_c=lambda k: (k.heap(URD, 2.3, 2.6), k.shroom(0.2, 0.2, 4.4, 1.9, CAPO, GIL)), shrooms=lambda k: [k.shroom(*q, (CAPO, CAPR, CAPO)[i], GIL) for i, q in enumerate(((0, 0, 1.6, 0.7), (0.8, 0.3, 0.9, 0.4), (-0.6, 0.5, 0.7, 0.35)))], weed=lambda k: k.fern(0, 0, 1.0, P('#5a5a1e', top='#a8a03a', smooth=True, soft=True)), pods=lambda k: (k.eggs(4, 0.6, SPORE, s=(0.22, 0.4)), k.lamp(0, 0, 3, '#ffc060')))
@model
def ubg_mushrooms(k): [k.shroom(x, y, h, r, c, GIL, SPOT) for x, y, h, r, c in ((-1.6, 1.4, 6.0, 2.8, CAPO), (3.0, 1.8, 4.6, 2.1, CAPR), (0.8, -0.8, 2.2, 1.0, CAPO), (-4.2, -0.4, 2.8, 1.3, CAPR), (4.4, -1.4, 1.4, 0.7, CAPO), (-2.0, -2.2, 1.1, 0.55, CAPR))]; k.fern(1.8, 3.4, 1.4, ALGA); k.lamp(0, -1, 9, '#ffc070')
@model
def ubg_shroomthrone(k):   # Hungarfen's: a dead cap for a seat
    k.cyl(2.2, 1.7, 1.3, (0, 1.2, 0), n=12, paint=GIL); k.cyl(2.8, 2.3, 0.45, (0, 1.2, 1.3), n=14, paint=CAPR); k.ball(2.6, (0, 3.0, 2.6), scale=(1.1, 0.5, 1.0), paint=CAPR, sub=2); [k.shroom(x, y, h, r, c, GIL, SPOT) for x, y, h, r, c in ((-3.8, 1.8, 4.6, 1.9, CAPO), (3.9, 1.6, 4.0, 1.7, CAPO), (-3.0, -1.4, 1.2, 0.6, CAPR), (3.2, -1.6, 1.0, 0.5, CAPR))]; k.bones(8, 1.2, 0, -1.6, 0.4); k.eggs(5, 0.7, SPORE, -1.8, -2.6, (0.25, 0.4)); k.lamp(0, -1, 9, '#ffc070')
@model
def ubg_stump(k): R_ = P('#4a3a2e', top='#7a6448', blotch=0.4, soft=False); k.cyl(2.6, 2.0, 2.0, n=12, paint=R_, jitter=0.2, rings=3); k.disc(1.8, (0, 0, 2.02), paint=P('#8a7050', top='#b09468'), n=12); [k.tube([(x * 0.4, y * 0.4, 1.0), (x * 0.8, y * 0.8, 0.5), (x, y, 0.05)], [0.7, 0.45, 0.1], R_, n=7) for x, y, _ in around(7, 4.0, 0.3)]; [k.shroom(math.cos(a) * 2.2, math.sin(a) * 2.2, 0.9 + 0.3 * (i % 3), 0.5, (CAPO, CAPR)[i % 2], GIL) for i, a in enumerate((0.8, 1.9, 3.4, 4.6, 5.5))]; k.vines(9, 2.0, 2.4, 2.0, ALGA); k.lamp(0, -2, 6, '#ffc070')
@model
def ubg_cistern(k): k.cyl(3.4, 3.2, 1.3, n=18, paint=COP); k.cyl(2.9, 2.9, 0.06, (0, 0, 1.31), n=18, paint=AQUA); [k.cyl(3.55, 3.55, 0.22, (0, 0, z), n=18, paint=TEAL) for z in (0.2, 1.1)]; k.pipe([(-3.0, 1.0, 1.0), (-4.6, 1.6, 1.2), (-4.8, 1.8, 4.4), (-1.4, 1.2, 4.8), (0, 0.6, 3.2)], 0.4, COP, TEAL); k.pipe([(3.2, 0.4, 0.6), (5.2, 0.8, 0.6), (5.4, 0.8, 0.1)], 0.35, COP, TEAL); coral(k, 4.0, 2.8, 1.1); k.shroom(-4.4, -1.8, 1.8, 0.8, CAPO, GIL); k.lamp(0, 0, 9, '#50e0e0')
@model
def ubg_hive(k):   # the wasps' nest: paper combs hung from a fungus
    k.shroom(0, 1.0, 5.4, 2.8, CAPO, GIL); H_ = P('#8a6a38', top='#c89e58', blotch=0.4, freq=2, soft=True)
    for x, y, z, s in ((-1.4, 0.2, 2.2, 1.0), (1.3, 0.0, 2.7, 0.8), (0.2, 2.4, 2.4, 0.9)): [k.ball(s * (1 - 0.18 * i), (x, y, z - i * 0.55 * s + 0.6), scale=(1, 1, 0.5), paint=H_, sub=2) for i in range(4)]; k.ball(0.16 * s, (x, y - s * 0.82, z + 0.1), paint=BLACK)
    k.eggs(6, 1.0, SPORE, 2.6, -1.4, (0.25, 0.45)); k.eggs(4, 0.7, SPORE, -2.6, -1.6, (0.2, 0.4)); k.lamp(0, -1, 7, '#ffc060')
@model
def ubg_eggs(k): k.pool(2.0, URD, AQUA, 0, 0.4, 14, 10); SP_ = G('#a050d0', 0.4); [k.eggs(5, 0.9, SP_, x, y, (0.35, 0.65), SPOT) for x, y in ((-3.4, 0.6), (3.4, 0.8), (0.2, 3.4))]; [horn(k, [(x, y, 0), (x * 1.12, y * 1.12, 2.2), (x * 0.8, y * 0.8, 4.2)], 0.4, URD, 7) for x, y, _ in around(5, 4.8, 0.95)]; k.bones(7, 1.0, 0.4, -3.2, 0.3); k.lamp(0, 0, 8, '#a080f0')

# ---- the Steam Vault: the naga's engine halls ----
SV = P('#2e4a50', top='#5a868a', blotch=0.35, var='#4a4a5a', freq=0.7); SVD = P('#1c2e36', top='#3a5660', blotch=0.3); STEAM = G('#c8f0f0', 0.3)
reg('stv', floor=lambda k: k.floor('plates', F('#48686c'), F('#304a50')), floor2=lambda k: k.floor('border', F('#48686c'), F('#8a5a3e')),
    wall_a=lambda k: (k.wall(SV, SVD, 3.4), buttress(k, COP, COP), k.pipe([(-2, -0.55, 2.4), (2, -0.55, 2.4)], 0.22, COP, TEAL)), wall_b=lambda k: (k.wall(SV, SVD, 3.4), buttress(k, COP, COP), k.cyl(0.85, 0.85, 0.16, (0, -0.35, 1.7), rot=(90, 0, 0), n=14, paint=COP), k.cyl(0.62, 0.62, 0.2, (0, -0.36, 1.7), rot=(90, 0, 0), n=14, paint=AQUA), k.lamp(0, -1.2, 5, '#50e0e0')), wall_c=lambda k: (k.wall(SV, SVD, 3.4), buttress(k, COP, COP), k.pipe([(-0.7, -0.6, 0), (-0.7, -0.6, 2.2), (0.8, -0.6, 2.2), (0.8, -0.6, 3.4)], 0.26, COP, TEAL)),
    low=lambda k: (k.low(SV, SVD, 0.6), k.pipe([(-2, 0, 0.85), (2, 0, 0.85)], 0.15, COP, TEAL)), col=lambda k: k.col(0, 0, 4.0, 0.5, COP, SVD, n=10, band=TEAL), torch=lambda k: (k.cyl(0.3, 0.2, 0.3, n=8, paint=COP), k.cyl(0.08, 0.08, 1.4, n=6, paint=COP), k.ball(0.32, (0, 0, 1.6), paint=AQUA, sub=2), k.lamp(0, 0, 6, '#50e0e0')),
    barrels=lambda k: (k.barrel(0, 0, TEAL, band=COP), k.barrel(1.0, 0.2, TEAL, band=COP)), valve=lambda k: (k.pipe([(0, 0, 0), (0, 0, 1.3)], 0.24, COP, TEAL), ring(k, 0.5, 1.45, 0.07, COP, n=14), k.box((0.95, 0.08, 0.08), (0, 0, 1.42), paint=COP), k.box((0.08, 0.95, 0.08), (0, 0, 1.42), paint=COP)), tank=lambda k: (k.tank(0, 0, 2.6, 0.8, COP, AQUA), k.lamp(0, 0, 4, '#50e0e0')), coral=lambda k: coral(k, 0, 0, 0.9), gears=lambda k: (k.gear(0, 0, 0.12, 0.7, 0.18, COP), k.gear(0.9, 0.5, 0.12, 0.45, 0.16, BRASS), k.crate(-1.0, 0.2, 0.7)))
@model
def stv_condenser(k):
    k.cyl(2.6, 2.3, 0.8, n=14, paint=SVD); k.tank(0, 0, 4.6, 1.5, COP, AQUA, TEAL, z=0.8)
    for x, y, r in around(4, 3.8, 0.785): k.cyl(0.8, 0.8, 2.6, (x, y, 0), n=10, paint=COP); k.ball(0.8, (x, y, 2.6), scale=(1, 1, 0.6), paint=COP); k.pipe([(x, y, 2.9), (x * 0.7, y * 0.7, 3.8), (x * 0.4, y * 0.4, 3.6)], 0.24, COP, TEAL)
    k.lamp(0, -1, 10, '#50e0e0')
@model
def stv_font(k): k.fountain(3.4, SV, SVD, AQUA, 2); [horn(k, [(x, y, 0), (x * 1.15, y * 1.15, 1.6), (x * 0.95, y * 0.95, 3.4)], 0.34, TEAL) for x, y, _ in around(6, 4.4, 0.5)]; k.lamp(0, 0, 9, '#50e0f0')
@model
def stv_boilers(k):
    for x in (-3.4, 0, 3.4): k.cyl(1.2, 1.2, 3.0, (x, 1.0, 0.4), n=12, paint=COP); k.ball(1.2, (x, 1.0, 3.4), scale=(1, 1, 0.55), paint=COP, sub=2); k.box((1.1, 0.3, 0.8), (x, -0.2, 0.6), paint=SVD); k.box((0.8, 0.34, 0.5), (x, -0.23, 0.75), paint=FIRE); k.cyl(1.3, 1.3, 0.2, (x, 1.0, 2.2), n=12, paint=TEAL); k.pipe([(x, 1.0, 3.8), (x, 1.0, 5.0)], 0.25, COP, TEAL); k.lamp(x, -1.4, 5, '#ff9040')
    k.pipe([(-4.6, 1.0, 5.0), (4.6, 1.0, 5.0)], 0.32, COP, TEAL); k.rubble(8, 0.5, 0.9, P('#1c1a1c'), (0.2, 0.35), 5.4, -0.8)
@model
def stv_workshop(k):   # Steamrigger's bench, and a half-built tonk on it
    k.box((5.4, 1.6, 0.2), (0, 1.6, 1.0), paint=WOOD); [k.box((0.25, 1.4, 1.0), (x, 1.6, 0), paint=WOOD_D) for x in (-2.5, 0, 2.5)]; k.gear(-1.6, 1.6, 1.3, 0.5, 0.16, BRASS); k.gear(1.8, 1.4, 1.3, 0.35, 0.14, COP); k.ball(0.6, (0.3, 1.6, 1.8), paint=COP, sub=2); k.ball(0.2, (0.3, 1.05, 1.9), paint=FIRE2)
    k.cyl(1.3, 1.3, 0.9, (-4.4, -0.6, 0.9), n=10, paint=COP); k.ball(1.2, (-4.4, -0.6, 1.8), scale=(1, 1, 0.8), paint=BRASS, sub=2); [k.box((0.5, 1.2, 0.4), (-4.4 + s * 0.8, -0.8, 0), paint=SVD) for s in (-1, 1)]; [k.cyl(0.2, 0.26, 1.2, (-4.4 + s * 1.3, -0.9, 1.7), rot=(90, 0, 0), n=8, paint=SVD) for s in (-1, 1)]; k.crate(4.2, 0.4); k.crate(4.4, -0.8, 0.7, rot=20); k.gear(3.0, -1.4, 0.12, 0.8, 0.18, COP); k.rack(0, 3.0); k.lantern(2.3, 1.6, 1.2)
@model
def stv_distiller(k):   # Kalithresh's: a globe of water on coiled pipes
    k.cyl(1.7, 1.3, 1.2, n=12, paint=TEAL); k.ball(1.7, (0, 0, 3.0), paint=AQUA, sub=3); ring(k, 1.78, 3.0, 0.13, COP); [k.tube([(math.cos(a) * 1.2, math.sin(a) * 1.2, 1.1), (math.cos(a) * 1.95, math.sin(a) * 1.95, 3.0), (0, 0, 5.0)], 0.14, COP, n=6) for a in (0.78, 2.36, 3.93, 5.5)]; k.cyl(0.4, 0.1, 1.0, (0, 0, 4.8), n=8, paint=COP)
    for s in (-1, 1): k.pipe([(s * 1.2, 0, 0.6), (s * 3.6, 0, 0.6), (s * 3.6, 0, 2.6), (s * 5.0, 0, 2.6), (s * 5.0, 0, 0)], 0.3, COP, TEAL)
    k.lamp(0, -1, 10, '#50e0f0')

# ==== Auchindoun: the draenei's tombs, great ribbed stone hung with lamps; each wing under its own light ====
def auch(code, base, top, dark, glow, col, cloth, f1, f2):
    S, D, T_ = P(base, top=top, blotch=0.35, var=dark, freq=0.7), P(dark, top=base, blotch=0.3), P('#5a5468', top='#a49cb0', up=0.35)
    def ribs(k): [k.tube([(s * 1.75, -0.35, 0), (s * 1.7, -0.6, 1.8), (s * 1.0, -0.55, 3.4)], [0.36, 0.28, 0.16], D, n=6) for s in (-1, 1)]
    reg(code, floor=lambda k: k.floor('diamond', F(f1), F(f2)), floor2=lambda k: k.floor('round', F(f1), F(f2)), wall_a=lambda k: (k.wall(S, D, 3.5), ribs(k)), wall_b=lambda k: (k.wall(S, D, 3.5), ribs(k), k.box((1.3, 0.2, 2.1), (0, -0.36, 0.5), paint=D), k.dia(0.75, 0, -0.5, 1.6, glow, 0.14), k.lamp(0, -1.2, 4, col)), wall_c=lambda k: (k.wall(S, D, 3.5), ribs(k), k.box((1.5, 0.3, 1.0), (0, -0.4, 0.3), paint=D), k.skull(0, -0.55, 0.45, 0.7)),
        low=lambda k: (k.low(S, D, 0.65), [k.ball(0.22, (x, 0, 0.8), paint=D) for x in (-1.4, 1.4)]), col=lambda k: (k.box((1.5, 1.5, 0.6), paint=D), k.cyl(0.62, 0.42, 3.9, (0, 0, 0.5), n=8, paint=S, rings=3), [k.tube([(math.cos(a) * 0.55, math.sin(a) * 0.55, 0.5), (math.cos(a) * 0.6, math.sin(a) * 0.6, 2.4), (math.cos(a) * 1.0, math.sin(a) * 1.0, 4.3)], [0.15, 0.12, 0.1], D, n=5) for a in (0.78, 2.36, 3.93, 5.5)], k.cyl(0.6, 1.1, 0.5, (0, 0, 4.1), n=8, paint=D)),
        torch=lambda k: (k.cyl(0.35, 0.2, 0.25, n=8, paint=T_), k.cyl(0.08, 0.08, 1.5, n=6, paint=T_), [k.tube([(0, 0, 1.2), (math.cos(a) * 0.4, math.sin(a) * 0.4, 1.4), (math.cos(a) * 0.2, math.sin(a) * 0.2, 2.1)], 0.05, T_, n=4) for a in (0.5, 2.6, 4.7)], k.crystal(0, 0, 0.7, 0.15, glow, z=1.35), k.lamp(0, 0, 6, col)),
        sarc=lambda k: k.tomb(0, 0, S, D, gem=glow), urn=lambda k: (k.urn(0, 0, 1.0, T_), k.urn(0.8, 0.3, 0.7, T_)), bones=lambda k: k.bones(8, 1.0, h=0.4), rubble=lambda k: k.rubble(6, 0.4, 1.3, S, (0.25, 0.55)), candles=lambda k: (k.candles(0, 0, 1.4, T_, fire=glow, lamp=False), k.lamp(0, 0, 4, col)))
    return S, D, T_
MS, MD, MT = auch('mnt', '#3a5a62', '#6a9498', '#223842', VIOLET, '#a060ff', None, '#4e7076', '#38545c'); NETH = G('#c060ff', 0.6)
def etherlamp(k, x, y, h=2.6): k.cyl(0.5, 0.3, 0.2, (x, y, 0), n=8, paint=MT); k.tube([(x, y, 0), (x + 0.25, y, h * 0.5), (x, y, h)], 0.07, MT, n=5); [k.tube([(x, y, h), (x + math.cos(a) * 0.55, y + math.sin(a) * 0.55, h + 0.3), (x + math.cos(a) * 0.3, y + math.sin(a) * 0.3, h + 1.0)], [0.05, 0.05, 0.01], MT, n=4) for a in (0.3, 1.9, 3.4, 5.0)]; k.crystal(x, y, 0.8, 0.18, NETH, z=h + 0.1); k.lamp(x, y, 6, '#b060ff')
@model
def mnt_sarcophagus(k): k.dais(7, 5, 0.5, p=MD, n=2); k.tomb(0, 0.4, MS, MD, open_=True, s=1.5, z=0.5, gem=NETH); etherlamp(k, -4.4, 0.6); etherlamp(k, 4.4, 0.6); k.crate(-3.4, -2.2); k.crate(-4.4, -2.0, 0.7, rot=20); k.chest(2.8, -2.4, open_=True); k.rubble(5, 2.6, 3.4, MS)
@model
def mnt_beacon(k):   # the ethereals' beacon: a crown of dark prongs round a violet light, like a tree of it
    k.cyl(1.6, 1.1, 0.5, n=10, paint=MT); k.cyl(0.35, 0.22, 3.0, (0, 0, 0.4), n=8, paint=MT); k.ball(0.7, (0, 0, 4.3), paint=NETH, sub=2)
    for x, y, _ in around(9, 1.0): k.tube([(0, 0, 3.2), (x * 1.0, y * 1.0, 3.5), (x * 2.2, y * 2.2, 4.4), (x * 2.5, y * 2.5, 5.6)], [0.1, 0.1, 0.07, 0.01], MT, n=4); k.crystal(x * 1.9, y * 1.9, 0.6, 0.12, NETH, z=4.3)
    etherlamp(k, -3.8, 1.2, 1.6); etherlamp(k, 3.8, 1.2, 1.6); k.crate(3.0, -1.6); k.crate(3.9, -1.3, 0.75, rot=30); k.crate(3.3, -1.5, 0.7, rot=12, z=0.9); k.chest(-3.0, -1.8); k.lamp(0, 0, 10, '#b060ff')
@model
def mnt_crystal(k): k.rubble(10, 2.4, 3.6, MS, (0.5, 1.1)); [k.crystal(x, y, h, r, VIOLET if i % 2 else NETH, l, a) for i, (x, y, h, r, l, a) in enumerate(((0, 0.6, 5.2, 0.9, 4, 0), (1.5, 0.4, 3.6, 0.6, 18, 0), (-1.5, 0.6, 3.9, 0.65, -16, 0), (0.6, -1.0, 2.2, 0.45, 12, 50), (-0.8, -1.0, 1.8, 0.4, -14, 30), (2.8, -0.6, 1.6, 0.35, 26, 0)))]; k.lamp(0, -1, 10, '#a050ff')
@model
def mnt_rotunda(k):
    k.dais(9, 9, 0.6, p=MD, n=2, round_=12); ring(k, 2.6, 0.64, 0.1, NETH)
    P_ = around(6, 4.6, 0.52)
    for x, y, r in P_: k.col(x, y, 4.2, 0.45, MS, MD)
    for i, (x, y, r) in enumerate(P_): X, Y, _ = P_[(i + 1) % 6]; i in (3, 4) or k.tube([(x, y, 4.7), ((x + X) / 2 * 1.08, (y + Y) / 2 * 1.08, 5.1), (X, Y, 4.7)], 0.3, MD, n=5)
    k.urn(0, 0, 1.8, MT, z=0.6); k.crystal(0, 0, 1.4, 0.3, NETH, z=2.4); k.lamp(0, 0, 9, '#b060ff')
def gate(k, r, frame, dark, glow, y=0, base=0.5):   # an upright ring of a doorway, the light standing in it
    k.dais(r * 2.6, 3.0, base, 0, y, dark, 2); C = [(math.cos(i / 22 * 6.2832) * r, y, base + r * 1.02 + math.sin(i / 22 * 6.2832) * r) for i in range(23)]; k.tube(C, 0.34, frame, n=6); m = k.mark(); k.cyl(r * 0.94, r * 0.94, 0.08, n=22, paint=glow); k.group(m, (0, y + 0.04, base + r * 1.02), (90, 0, 0))
@model
def mnt_portal(k): gate(k, 2.6, MT, MD, NETH, 0.6); [k.tube([(s * 2.2, 0.6, 0.4), (s * 3.6, 0.3, 2.6), (s * 2.6, 0.2, 5.4), (s * 1.6, 0.2, 6.6)], [0.3, 0.26, 0.18, 0.02], MT, n=6) for s in (-1, 1)]; etherlamp(k, -5.0, -0.8); etherlamp(k, 5.0, -0.8); k.lamp(0, -1.4, 10, '#c070ff')

AS, AD, AT_ = auch('auc', '#4a4460', '#7c7494', '#2c283e', G('#8060ff', 0.55), '#8060f0', None, '#5a5472', '#443f58'); SOUL = G('#70a0ff', 0.5); CRIM = G('#e02050', 0.5)
@model
def auc_tombs(k): [k.tomb(x, y, AS, AD, s=1.15, open_=(x == 0 and y > 0), gem=SOUL) for x in (-3.4, 0, 3.4) for y in (-1.4, 2.0)]; [k.candles(x, 0.3, 1.5, AT_, fire=SOUL, lamp=False) for x in (-1.7, 1.7)]; k.lamp(0, 0, 9, '#8090ff'); k.bones(6, 0.8, 5.4, -0.4, 0.3)
@model
def auc_brazier(k): k.dais(6.5, 6.5, 0.7, p=AD, n=2, round_=8); k.cyl(0.6, 0.4, 1.2, (0, 0, 0.7), n=8, paint=AS); k.cyl(0.6, 1.6, 0.8, (0, 0, 1.8), n=10, paint=AT_); k.flame(0, 0, 2.4, 1.1, SOUL, MOON); [k.tube([(x, y, 0), (x * 1.1, y * 1.1, 1.8), (x * 0.75, y * 0.75, 3.4)], [0.35, 0.28, 0.04], AD, n=6) for x, y, _ in around(6, 3.4, 0.5)]; k.lamp(0, 0, 11, '#80a0ff')
@model
def auc_gate(k):   # the red gate of Auchindoun, ribs of stone about a drape of light
    k.dais(9, 3.4, 0.5, 0, 1.0, AD, 2)
    for s in (-1, 1): [k.tube([(s * (2.2 + 1.1 * i), 1.6 - 0.5 * i, 0), (s * (3.0 + 1.1 * i), 1.4 - 0.5 * i, 3.0), (s * (1.4 + 0.9 * i), 1.3 - 0.5 * i, 6.6 - 0.8 * i)], [0.55, 0.42, 0.12], AS if i else AD, n=7) for i in range(3)]; k.brazier(s * 5.0, -1.8, AT_, fire=CRIM, fire2=CRIM, colour='#ff3060')
    k.box((3.6, 0.12, 5.2), (0, 1.9, 0.5), paint=CRIM, taper=0.4); k.skull(0, 1.3, 5.6, 2.0, eyes=CRIM); k.lamp(0, 0, 10, '#ff3060')
@model
def auc_ossuary(k):
    for z, r in ((0, 3.0), (0.6, 2.4), (1.2, 1.7)): k.bones(18, r, 0, 0.6, z + 0.5)
    k.cyl(2.8, 0.8, 1.6, (0, 0.8, 0), n=14, paint=P('#6e6248', top='#a89a78', blotch=0.4, freq=2), rings=4, jitter=0.2); [k.skull(math.cos(a) * r, 0.6 + math.sin(a) * r * 0.8, z, 1.0, rot=math.degrees(a) + 90) for a, r, z in ((4.0, 2.4, 0.5), (4.7, 2.6, 0.4), (5.4, 2.4, 0.5), (4.4, 1.6, 1.1), (5.0, 1.5, 1.2), (4.7, 0.6, 1.7), (0.4, 2.6, 0.3), (3.0, 2.6, 0.3))]; k.ribs(3.8, -1.0, 2.6, 1.5); k.candles(-3.8, -0.8, 1.5, AT_, fire=SOUL); k.urn(-4.2, 1.8, 1.4, AT_)
@model
def auc_dais(k):   # Maladaar's: a rise of steps, a draenei seal, souls' stones about it
    k.dais(9.5, 9.5, 1.0, p=AD, n=3, round_=12); ring(k, 2.8, 1.04, 0.1, SOUL); star(k, 2.8, 1.04, 0.07, SOUL, 7); [k.crystal(x, y, 2.4, 0.38, SOUL, 0, 0, z=0.4) for x, y, _ in around(4, 4.0, 0.785)]; [k.tomb(x, y, AS, AD, rot=r + 90, s=0.9) for x, y, r in around(4, 6.6, 0.785)]; k.lamp(0, 0, 10, '#7090ff')

SS_, SD, ST_ = auch('sth', '#443a5e', '#74649a', '#28223c', G('#a050ff', 0.55), '#a060ff', None, '#54486e', '#3c3452'); FEA = P('#2a2250', top='#5a48a0', soft=True, blotch=0.4, freq=3); FEO = P('#8a3a10', top='#e08030', soft=True, blotch=0.4, freq=3); TWIG = P('#4a3a28', top='#7a6040', blotch=0.4, freq=3)
def nest(k, x, y, r, eggs=3):
    for i in range(22): a = k.u(0, 6.28); q = r * k.u(0.75, 1.0); b = a + k.u(0.5, 1.1); k.tube([(x + math.cos(a) * q, y + math.sin(a) * q, k.u(0.05, 0.3) * r), (x + math.cos(b) * q * 1.05, y + math.sin(b) * q * 1.05, k.u(0.2, 0.6) * r)], 0.06 * r ** 0.5, flat(TWIG), n=3)
    k.disc(r * 0.8, (x, y, 0.1), paint=STRAW, n=10); eggs and k.eggs(eggs, r * 0.45, P('#7a90a8', top='#c8d8e0', smooth=True, soft=True), x, y, (r * 0.24, r * 0.34))
def feathers(k, x, y, z, n=5, s=1.0, p=FEA): [k.tube([(x, y, z), (x + math.sin(u) * 0.5 * s, y - 0.1, z - 0.6 * s), (x + math.sin(u) * 0.8 * s, y - 0.05, z - 1.4 * s)], [0.05 * s, 0.16 * s, 0.01], p, n=4, flat=(1, 0.25)) for u in [(-0.6 + 1.2 * i / (n - 1)) for i in range(n)]]
reg('sth', nest=lambda k: nest(k, 0, 0, 1.2), totem=lambda k: (k.tube([(0, 0, 0), (0.1, 0, 1.3), (0, 0, 2.6)], 0.09, TWIG, n=5), k.box((1.3, 0.1, 0.1), (0, 0, 2.2), paint=TWIG), k.skull(0, -0.1, 2.5, 0.8), feathers(k, -0.5, 0, 2.2, 3), feathers(k, 0.5, 0, 2.2, 3, p=FEO)), fire=lambda k: (k.rubble(8, 0.6, 0.75, SD, (0.2, 0.3)), k.flame(0, 0, 0.05, 0.5), k.lamp(0, 0, 7)))
@model
def sth_nests(k): nest(k, -2.8, 0.8, 2.0, 4); nest(k, 2.4, 1.6, 1.7, 3); nest(k, 0.6, -2.2, 1.3, 3); [(k.tube([(x, y, 0), (x + 0.2, y, 2.0), (x, y, 3.8)], 0.12, TWIG, n=5), feathers(k, x, y, 3.8, 5, 1.2, c)) for x, y, c in ((-5.4, 1.8, FEA), (5.0, 0.0, FEO))]; k.bones(6, 0.8, -2.4, -2.4, 0.3)
@model
def sth_idol(k):   # a raven in stone
    k.dais(5.5, 5.5, 0.9, p=SD, n=2, round_=8); k.tube([(0, 0.8, 1.0), (0, 0.4, 2.6), (0, -0.1, 4.0), (0, -0.3, 4.9)], [0.9, 1.2, 0.9, 0.55], SS_, n=8); k.ball(0.75, (0, -0.5, 5.2), paint=SS_, sub=2); k.tube([(0, -0.9, 5.3), (0, -1.7, 5.2), (0, -2.1, 4.6)], [0.38, 0.26, 0.02], SD, n=5); [k.ball(0.12, (s * 0.4, -1.0, 5.45), paint=VIOLET) for s in (-1, 1)]
    for s in (-1, 1): [k.tube([(s * 0.9, 0.3, 4.0 - 0.3 * i), (s * (2.2 - 0.2 * i), 0.5, 4.0 - 0.6 * i), (s * (2.6 - 0.3 * i), 0.8, 2.0 - 0.3 * i)], [0.3, 0.3, 0.03], SS_, n=5, flat=(1, 0.4)) for i in range(4)]; k.brazier(s * 3.6, -1.8, ST_, fire=VIOLET, fire2=NETH, colour='#a050ff')
@model
def sth_circle(k): ring(k, 3.4, 0.05, 0.12, VIOLET); ring(k, 2.4, 0.05, 0.08, VIOLET); star(k, 3.4, 0.05, 0.07, VIOLET, 8); [(k.rock(0.8, (x, y, 0), paint=SD, scale=(0.8, 0.8, 1.8)), k.ball(0.35, (x, y, 2.2), paint=c), k.lamp(x, y, 4, h)) for (x, y, _), c, h in zip(around(4, 4.4, 0.785), (G('#ff6a20', 0.6), G('#60b0ff', 0.6), VIOLET, G('#70e060', 0.6)), ('#ff7030', '#60b0ff', '#a050ff', '#70e060'))]; k.lamp(0, 0, 8, '#a050ff')
@model
def sth_cage(k):   # Lakka's
    k.cage(0, 0.6, 3.4, 3.4, 3.4, ST_); k.box((2.8, 2.8, 0.1), (0, 0.6, 0), paint=STRAW); feathers(k, -1.6, -1.1, 3.6, 5, 1.0); feathers(k, 1.6, -1.1, 3.6, 5, 1.0, FEO); k.chain((0, 0.6, 3.8), (0, 0.6, 6.0)); nest(k, 3.8, 0.0, 1.1, 2); k.bones(5, 0.6, -3.2, -0.6, 0.3); k.lantern(-3.2, 1.6, 0, ST_, VIOLET)
@model
def sth_stolen(k):   # the hoard: what the birds have carried off
    k.cyl(3.0, 0.5, 1.5, (0, 0.8, 0), n=14, paint=GOLD, rings=4, jitter=0.16); k.chest(-2.2, 0.0, open_=True, s=1.2); k.chest(2.0, -0.4, rot=20); k.chest(0.4, 2.2, rot=-10, open_=True); [k.urn(x, y, s, ST_) for x, y, s in ((-3.4, 1.8, 1.1), (3.4, 1.6, 1.3), (1.0, -1.6, 0.8))]; k.statue(-1.0, 2.6, 2.4, GOLD, plinth=0.3); [k.disc(0.16, (k.u(-3, 3), k.u(-2.6, -1), 0.03), paint=GOLD, n=6) for _ in range(12)]; nest(k, 4.6, -1.2, 1.0, 0); k.lamp(0, -1, 7, '#ffd070')
@model
def sth_perch(k):   # Anzu's roost
    k.cyl(2.7, 1.2, 1.4, (0, 0.6, 0), n=11, paint=SS_, rings=3, jitter=0.2); T_ = TWIG; k.tube([(0, 0.6, 0.8), (0.3, 0.6, 3.0), (-0.2, 0.6, 5.4)], [0.6, 0.45, 0.25], T_, n=7); [k.tube([(0.1, 0.6, z), (s * 1.6, 0.4, z + 0.7), (s * 3.0, 0.2, z + 0.8 + 0.4 * s)], [0.3, 0.2, 0.05], T_, n=5) for s, z in ((-1, 2.8), (1, 3.6), (-1, 4.4))]; [feathers(k, x, 0.1, z, 5, 1.1, p) for x, z, p in ((-2.4, 3.5, FEA), (2.5, 4.6, FEO), (-1.8, 5.0, FEA))]; k.bones(8, 1.2, 0.4, -2.4, 0.3); nest(k, -3.6, -1.2, 1.4, 3); k.lamp(0, -1, 8, '#9060ff')
@model
def sth_throne(k): k.dais(8, 6, 1.0, 0, 0.8, SD, 3); k.throne(0, 1.6, SS_, SD, FEA, 1.3, 3.8, z=1.0); [(k.tube([(s * 1.4, 2.4, 1.0), (s * (2.6 + 0.5 * i), 2.3, 3.4 - 0.4 * i), (s * (2.4 + 1.0 * i), 2.0, 6.0 - 1.1 * i)], [0.25, 0.32, 0.02], FEO if i % 2 else FEA, n=5, flat=(1, 0.3)), ) for s in (-1, 1) for i in range(4)]; [k.brazier(s * 3.4, -1.0, ST_, fire=VIOLET, fire2=NETH, colour='#a050ff', z=0.3) for s in (-1, 1)]; nest(k, -5.4, 0.4, 1.3); nest(k, 5.4, 0.4, 1.3)

LS, LD, LT = auch('shl', '#36524c', '#668a7c', '#1e302e', G('#40e0a0', 0.5), '#50e0b0', None, '#48665e', '#344c46'); PURP = P('#2e1c50', top='#4e3488', dark=0.6, soft=True); SHA = G('#8a40e0', 0.55)
reg('shl', banner=lambda k: k.banner(0, 0, 3.4, 1.4, PURP, mark=P('#8a80a8', top='#c8c0e0'), torn=True), brazier=lambda k: ([horn(k, [(math.cos(a) * 0.5, math.sin(a) * 0.5, 0.2), (math.cos(a) * 1.0, math.sin(a) * 1.0, 0.5), (math.cos(a) * 1.1, math.sin(a) * 1.1, 1.1)], 0.16, LD) for a in (0, 1.26, 2.5, 3.8, 5.0)], k.cyl(0.4, 0.7, 0.4, (0, 0, 0.2), n=8, paint=LD), k.flame(0, 0, 0.5, 0.5, GHOST, MOON), k.lamp(0, 0, 7, '#60ffc0')), table=feast(WOOD_D, PURP))
def council(k, x, y): k.banner(x, y, 4.2, 1.5, PURP, mark=P('#8a80a8', top='#c8c0e0'), torn=True)
@model
def shl_cage(k): [k.cage(x, 1.0, 2.6, 2.8, 2.8, LT, open_=x == 0) for x in (-3.2, 0, 3.2)]; council(k, -5.4, 1.6); council(k, 5.4, 1.6); ring(k, 1.4, 0.05, 0.08, FEL, 0, -2.4); star(k, 1.4, 0.05, 0.05, FEL, 5, 0, -2.4); k.bones(5, 0.7, 3.2, -1.6, 0.3); k.lamp(0, -2, 6, '#80ff50')
@model
def shl_tables(k):
    for x in (-2.8, 2.8): m = k.mark(); feast(WOOD_D, PURP, w=4.0)(k); k.group(m, (x, 0, 0), (0, 0, 90))
    council(k, 0, 3.2); k.cauldron(0, -3.2, 0.9, FEL); k.barrel(-5.2, 2.0); k.barrel(-5.0, 1.0); k.crate(5.2, 2.0); k.lamp(0, 0, 8, '#60e0b0')
@model
def shl_stage(k):   # Blackheart's: a boarded stage with torn curtains
    k.box((10, 4.6, 0.9), (0, 1.2, 0), paint=WOOD_D); k.box((10.2, 0.2, 0.3), (0, -1.15, 0.7), paint=WOOD); [k.box((0.4, 0.4, 5.2), (s * 4.8, 0.2, 0), paint=WOOD) for s in (-1, 1)]; k.box((10.4, 0.4, 0.5), (0, 0.2, 5.2), paint=WOOD)
    for s in (-1, 1): [k.tube([(s * (4.4 - 0.45 * i), 0.3, 5.2), (s * (4.5 - 0.35 * i), 0.3, 3.0), (s * (4.6 - 0.25 * i), 0.3, 1.0)], [0.3, 0.26, 0.34], RED if i % 2 else PURP, n=5, flat=(1, 0.5)) for i in range(5)]; k.candles(s * 2.8, -0.7, 0.4, lamp=False, z=0.9)
    k.skull(0, 0.0, 5.3, 1.8, horns=True); k.bones(6, 0.8, 0.6, 1.4, 1.2); k.stairs(2.2, 3, 0, -1.4, WOOD_D, 0.3, 0.4); k.lamp(0, -1, 8, '#ffb060')
@model
def shl_bonepile(k): k.rubble(12, 1.4, 4.4, LS, (0.5, 1.3)); k.fallen(-1.0, 1.0, 5.4, 0.55, LS, 24); k.col(3.4, 1.8, 2.4, 0.55, LS, LD, broken=True); k.bones(16, 1.8, -0.6, -1.4, 0.5); k.ribs(2.6, -1.6, 2.6, 1.5, rot=20); k.lamp(0, -1, 6, '#50d0a0')
@model
def shl_portal(k): gate(k, 2.8, LD, LD, SHA, 0.8); [horn(k, [(s * 3.0, 0.8, 0.2), (s * 4.6, 0.6, 2.6), (s * 3.6, 0.4, 5.6)], 0.55, LD, 7) for s in (-1, 1)]; k.skull(0, 0.4, 6.0, 2.2, horns=True, eyes=SHA); council(k, -6.0, 0.4); council(k, 6.0, 0.4); k.lamp(0, -1.5, 10, '#9040ff')
@model
def shl_pillar(k):   # the halls that scream: a pillar of faces
    k.dais(4.6, 4.6, 0.6, p=LD, n=2, round_=8); k.cyl(1.3, 1.0, 5.0, (0, 0, 0.6), n=10, paint=LS, jitter=0.12, rings=5); [k.skull(math.cos(a) * r, math.sin(a) * r, z, 1.3, rot=math.degrees(a) + 90, eyes=GHOST, p=LT) for a, r, z in ((4.71, 1.15, 1.2), (0.4, 1.15, 1.6), (2.8, 1.15, 1.5), (4.2, 1.05, 2.8), (5.6, 1.05, 3.0), (1.6, 1.05, 2.6), (4.71, 0.98, 4.2), (0.9, 0.98, 4.2))]; k.box((2.8, 2.8, 0.7), (0, 0, 5.5), paint=LD); k.lamp(0, -1, 8, '#50f0b0')
@model
def shl_seal(k):   # Murmur's prison: the floor shattered in rings, pillars of light holding him
    k.dais(11, 11, 0.4, p=LD, round_=18); WH = G('#a0fff0', 0.55); [ring(k, r, 0.44, w, WH) for r, w in ((4.8, 0.14), (3.6, 0.1), (2.2, 0.08))]; [k.tube([(x * 0.3, y * 0.3, 0.45), (x * 0.65 + 0.2, y * 0.65, 0.45), (x, y, 0.45)], [0.12, 0.08, 0.02], WH, n=3) for x, y, _ in around(8, 4.8, 0.2)]
    for x, y, r in around(6, 6.0, 0.52): k.box((1.1, 1.1, 0.7), (x, y, 0), paint=LD); k.cyl(0.4, 0.28, 3.4, (x, y, 0.6), n=8, paint=LS); k.crystal(x, y, 1.7, 0.36, WH, z=3.9); k.lamp(x, y, 5, '#a0fff0')
    k.rubble(8, 4.8, 5.4, LS, (0.3, 0.7))

# ==== The Caverns of Time: Hillsbrad as it was, and the Black Morass before the Portal ====
GRY = P('#5c5c60', top='#8c8c8c', blotch=0.35, var='#4a5440', freq=0.6); GRYD = P('#3a3a42', top='#5e5e64', blotch=0.3); PINE = P('#1e3c22', top='#4a7030', blotch=0.4, freq=2, soft=True); PINEG = P('#4a4a1c', top='#a08a30', blotch=0.4, freq=2, soft=True); BARK = P('#3c2c20', top='#5e4834', blotch=0.4); TURF = P('#3a5222', top='#6a8a34', blotch=0.4, freq=1.2); ROOFB = P('#3a3230', top='#665448', blotch=0.4); PLAS = P('#a89878', top='#d0c4a0', blotch=0.3)
def pine(k, x, y, h, p): k.cyl(0.22 * h / 5, 0.12 * h / 5, h * 0.4, (x, y, 0), n=6, paint=BARK); [k.cyl((1.5 - 0.3 * i) * h / 6, 0.05, h * 0.36, (x, y, h * (0.2 + 0.19 * i)), n=8, paint=p, jitter=0.12) for i in range(4)]
def house(k, x, y, w, d, rot=0, h=2.6):
    def f():
        k.box((w + 0.2, d + 0.2, 0.7), paint=GRY); k.box((w, d, h), (0, 0, 0.4), paint=PLAS); [k.box((0.22, d + 0.1, h), (s * w / 2, 0, 0.4), paint=WOOD_D) for s in (-1, 1)]; [k.box((w + 0.1, 0.2, 0.2), (0, -d / 2, z), paint=WOOD_D) for z in (0.6, h * 0.6, h + 0.25)]; k.box((1.0, 0.2, 1.8), (0, -d / 2 - 0.05, 0.4), paint=WOOD_D); [(k.box((0.7, 0.2, 0.7), (s * w * 0.32, -d / 2 - 0.04, 1.5), paint=FIRE2), ) for s in (-1, 1)]
        for s in (-1, 1): k.box((w + 0.8, d * 0.72, 0.2), (0, s * d * 0.29, h + 1.05), rot=(-s * 40, 0, 0), paint=ROOFB)
        k.box((w - 0.1, d * 0.5, 1.0), (0, 0, h + 0.3), paint=PLAS, taper=0.4); k.box((0.7, 0.7, 2.6), (w * 0.32, d * 0.2, h + 0.4), paint=GRY)
    at(k, x, y, rot, f)
reg('ohb', rock_a=lambda k: (k.heap(TURF, 2.4, 1.5), pine(k, 0.2, 0.2, 6.4, PINE)), rock_b=lambda k: (k.heap(GRY, 2.3, 2.4), k.rock(1.6, (0.4, 0.6, 1.0), paint=TURF, scale=(1, 1, 0.5))), rock_c=lambda k: (k.heap(TURF, 2.3, 1.3), pine(k, -0.7, 0.4, 5.2, PINEG), pine(k, 1.1, -0.5, 4.0, PINE)),
    torch=lambda k: (k.cyl(0.12, 0.1, 2.4, n=6, paint=WOOD_D), k.box((0.7, 0.1, 0.1), (0.3, 0, 2.2), paint=WOOD_D), k.lantern(0.6, 0, 1.7)), fern=lambda k: k.fern(0, 0, 0.9, P('#3a6a22', top='#7aa03a', smooth=True, soft=True)), crates=lambda k: (k.crate(0, 0), k.barrel(1.0, 0.2)), fence=lambda k: ([k.box((0.2, 0.2, 1.2), (x, 0, 0), paint=WOOD) for x in (-1.5, 0, 1.5)], [k.box((3.4, 0.1, 0.16), (0, -0.08, z), paint=WOOD) for z in (0.5, 0.9)]), logs=lambda k: [k.cyl(0.22, 0.22, 2.2, (-1.1, 0.45 * (i % 3) - 0.45 + 0.22 * (i // 3), 0.22 + 0.38 * (i // 3)), rot=(0, 90, 0), n=8, paint=BARK) for i in range(5)])
@model
def ohb_cart(k): k.box((2.4, 4.2, 0.2), (0, 0, 1.0), paint=WOOD); [k.box((0.15, 4.2, 0.7), (s * 1.2, 0, 1.1), paint=WOOD) for s in (-1, 1)]; [k.cyl(0.9, 0.9, 0.2, (s * 1.4, y, 0.9), rot=(0, 90 * s, 0), n=12, paint=WOOD_D) for s in (-1, 1) for y in (-1.3, 1.3)]; k.tube([(0, -2.0, 1.0), (0, -4.2, 0.3)], 0.1, WOOD_D, n=5); ORE = P('#3a4a80', top='#7a8ad0', blotch=0.4); [k.rock(0.55, (x, y, 1.3), paint=ORE) for x, y in ((-0.5, -1), (0.5, -0.6), (-0.4, 0.2), (0.5, 0.6), (0, 1.3))]; k.crate(2.6, -0.8); k.barrel(2.8, 0.6); [k.box((0.2, 0.2, 2.0), (x, 3.0, 0), paint=WOOD) for x in (-3, 0, 3)]; k.box((6.4, 0.12, 0.2), (0, 2.9, 1.2), paint=WOOD); pine(k, -4.4, 2.0, 6.0, PINEG)
@model
def ohb_docks(k):
    k.box((2.8, 9, 0.25), (0, 0, 0.6), paint=WOOD); [k.cyl(0.2, 0.2, 1.8, (s * 1.4, y, 0), n=6, paint=WOOD_D) for s in (-1, 1) for y in (-4, -1.3, 1.3, 4)]; B_ = P('#4a3222', top='#7a583a', blotch=0.3); m = k.mark(); [k.tube([(0, -2.2, 0.9), (s * 0.8, -1.0, 0.55), (s * 0.9, 0.6, 0.5), (s * 0.5, 1.9, 0.7)], [0.1, 0.32, 0.34, 0.2], B_, n=5) for s in (-1, 1)]; k.box((1.5, 3.2, 0.2), (0, 0, 0.2), paint=B_); [k.box((1.5, 0.35, 0.1), (0, y, 0.75), paint=WOOD) for y in (-0.7, 0.7)]; k.group(m, (3.4, -1.0, 0), (0, 0, 12)); k.barrel(0.8, 3.4, z=0.85); k.crate(-0.7, 3.2, 0.8, z=0.85); k.lantern(-1.4, -4, 1.8); k.crate(-3.0, 2.6); k.barrel(-3.2, 1.4); house(k, -5.6, 1.4, 4.0, 3.4, 90)
@model
def ohb_keep(k):   # Durnholde's gate
    k.arch(0, 0, 4.4, 4.0, GRY, GRYD, 1.6); [(k.box((3.4, 1.6, 5.4), (s * 4.2, 0, 0), paint=GRY), [k.box((0.7, 1.7, 0.7), (s * 4.2 + x, 0, 5.4), paint=GRY) for x in (-1.3, 0, 1.3)]) for s in (-1, 1)]; k.box((5.2, 1.6, 1.0), (0, 0, 5.0), paint=GRYD)
    for s in (-1, 1): k.cyl(2.0, 1.8, 7.0, (s * 7.0, 0, 0), n=12, paint=GRY, rings=3); k.cyl(2.2, 2.2, 0.5, (s * 7.0, 0, 7.0), n=12, paint=GRYD); [k.box((0.7, 0.5, 0.7), (s * 7.0 + math.cos(a) * 1.9, math.sin(a) * 1.9, 7.5), rot=(0, 0, math.degrees(a) + 90), paint=GRY) for a in [i * 0.785 for i in range(8)]]; k.banner(s * 3.6, -1.0, 4.4, 1.4, P('#7a5a1a', top='#c8982c', soft=True), mark=BLACK); k.brazier(s * 3.2, -2.4)
@model
def ohb_cells(k): [cell(k, x, 1.4, 0, GRY) for x in (-3.4, 0, 3.4)]; k.box((1.8, 0.8, 0.5), (0, -1.6, 0), paint=WOOD_D); k.cyl(0.14, 0.14, 2.6, (2.6, -2.0, 0), n=6, paint=WOOD_D); k.box((1.6, 0.18, 0.18), (2.6, -2.0, 2.4), paint=WOOD); k.chain((2.0, -2.0, 2.4), (2.0, -2.0, 1.2)); k.lantern(-1.7, -0.2, 2.2)
@model
def ohb_barrels(k):   # the powder Thrall's friends set light to
    for x, y, z in ((-1.2, 0, 0), (-0.1, 0.2, 0), (1.0, 0, 0), (-0.6, 1.0, 0), (0.5, 1.1, 0), (-0.6, 0.4, 1.1), (0.5, 0.4, 1.1), (0, 0.5, 2.2)): k.barrel(x, y, P('#5a2a1a', top='#8a4a2c'), z=z)
    k.tube([(1.0, -0.6, 0.05), (2.2, -1.6, 0.05), (3.4, -1.4, 0.05), (4.2, -2.4, 0.05)], 0.05, ROPE, n=4); k.crate(-3.0, 0.4); k.crate(-3.2, -0.7, 0.7, rot=20); k.rack(3.4, 1.4); k.lantern(-3.0, 0.4, 0.9)
@model
def ohb_mill(k):   # Tarren's inn, its well and a stack of hay
    house(k, -2.6, 1.6, 5.4, 4.0, 0, 3.0); k.cyl(1.0, 0.95, 0.9, (3.6, 0.6, 0), n=10, paint=GRY); k.disc(0.8, (3.6, 0.6, 0.92), paint=G('#2a5a80', 0.25), n=10); [k.box((0.16, 0.16, 2.2), (3.6 + s * 0.9, 0.6, 0), paint=WOOD_D) for s in (-1, 1)]; [k.box((2.4, 1.0, 0.12), (3.6, 0.6 + s * 0.4, 2.5), rot=(-s * 35, 0, 0), paint=ROOFB) for s in (-1, 1)]; k.cyl(1.1, 0.3, 1.9, (4.6, -2.6, 0), n=9, paint=STRAW, rings=3, jitter=0.1); k.barrel(0.8, -1.2); pine(k, 5.6, 3.0, 6.5, PINEG); k.lamp(-2.6, -1.6, 7)
@model
def ohb_hourglass(k):   # the bronze dragons' sand, left standing in a field
    BR = P('#6a4a20', top='#c89a48', up=0.4); SAND = G('#ffd880', 0.45); k.dais(4.4, 4.4, 0.6, p=GRY, n=2, round_=10); k.cyl(1.7, 1.7, 0.35, (0, 0, 0.6), n=12, paint=BR); k.cyl(1.7, 1.7, 0.35, (0, 0, 5.4), n=12, paint=BR); GL = G('#c8e8f0', 0.2); k.cyl(1.3, 0.22, 2.2, (0, 0, 0.95), n=12, paint=SAND); k.cyl(0.22, 1.3, 2.2, (0, 0, 3.2), n=12, paint=GL); k.cyl(0.2, 0.9, 1.4, (0, 0, 3.2), n=12, paint=SAND); [k.tube([(x, y, 0.8), (x * 1.12, y * 1.12, 3.2), (x, y, 5.5)], 0.13, BR, n=6) for x, y, _ in around(4, 1.45, 0.785)]; k.rock(1.0, (0.8, -2.4, 0), paint=P('#c89a50', top='#f0cc80', soft=True), scale=(1.6, 1, 0.25)); k.lamp(0, -1, 9, '#ffd070')

SWT = P('#3c3626', top='#5e5438', blotch=0.45, var='#2c3a22', freq=0.7); SWL = P('#2a3a16', top='#5a6424', blotch=0.45, freq=2, soft=True); MOSSY = P('#3a4020', top='#6a702e', blotch=0.5, freq=1.5); RIFT = G('#e0d0ff', 0.6)
def swtree(k, x, y, h, s=1.0):
    k.tube([(x, y, 0), (x + 0.3 * s, y, h * 0.45), (x - 0.1 * s, y, h)], [0.7 * s, 0.45 * s, 0.32 * s], SWT, n=8); [k.tube([(x + c * 0.35 * s, y + d * 0.35 * s, 1.4 * s), (x + c * 1.1 * s, y + d * 1.1 * s, 0.6 * s), (x + c * 1.9 * s, y + d * 1.9 * s, 0.0)], [0.3 * s, 0.22 * s, 0.05], SWT, n=5) for c, d in ((1, 0.2), (-0.3, 1), (-0.9, -0.4), (0.3, -1))]
    [k.ball(1.5 * s, (x + dx * s, y + dy * s, h + dz * s), scale=(1.2, 1.1, 0.5), paint=SWL, sub=2) for dx, dy, dz in ((0, 0, 0.3), (1.3, 0.3, -0.2), (-1.2, 0.5, -0.1), (0.1, -1.1, -0.3))]; [k.tube([(x + dx * s, y + dy * s, h), (x + dx * s, y + dy * s, h - 1.8 * s)], [0.07, 0.01], SWL, n=4) for dx, dy in ((1.6, -0.5), (-1.5, -0.2), (0.6, -1.7))]
reg('bmo', rock_a=lambda k: (k.heap(MOSSY, 2.2, 1.0), swtree(k, 0, 0.3, 5.8)), rock_b=lambda k: (k.heap(MOSSY, 2.4, 1.8), k.fern(1.2, -1.8, 1.0, SWL)), rock_c=lambda k: (k.heap(MOSSY, 2.2, 0.9), swtree(k, -0.6, 0.5, 4.6, 0.8), k.tube([(1.2, 0, 0), (1.3, 0, 2.6), (1.0, 0, 5.0)], [0.35, 0.25, 0.1], SWT, n=6)),
    torch=lambda k: (k.shroom(0, 0, 1.1, 0.45, G('#a0d060', 0.45)), k.shroom(0.5, 0.3, 0.7, 0.3, G('#a0d060', 0.45)), k.lamp(0, 0, 6, '#b0d870')), fern=lambda k: k.fern(0, 0, 1.0, SWL), roots=lambda k: [k.tube([(-1.4, 0.3 * i, 0), (0, 0.4 * i - 0.2, 0.5 + 0.15 * i), (1.4, 0.2 * i, 0)], [0.1, 0.16, 0.05], SWT, n=5) for i in range(3)], reeds=lambda k: [k.tube([(x, y, 0), (x + 0.1, y, h)], [0.035, 0.02], SWL, n=3) for x, y, h in ((0, 0, 1.4), (0.3, 0.2, 1.1), (-0.3, 0.1, 1.6), (0.1, -0.3, 1.2), (-0.2, 0.4, 0.9))], log=lambda k: (k.tube([(-1.8, 0, 0.35), (0, 0.1, 0.42), (1.8, 0, 0.35)], [0.42, 0.45, 0.36], SWT, n=8), k.shroom(0.6, -0.3, 0.8, 0.22, CAPO)))
@model
def bmo_rootarch(k): [k.tube([(s * 4.2, 0.6, 0), (s * 3.6, 0.3, 3.0), (0.3 * s, 0, 5.0)], [0.9, 0.7, 0.5], SWT, n=8) for s in (-1, 1)]; k.tube([(-3.4, 1.0, 0), (-1.4, 0.6, 3.4), (2.0, 0.4, 5.4), (4.6, 0.8, 3.0), (5.4, 1.0, 0)], [0.5, 0.42, 0.4, 0.35, 0.2], SWT, n=7); [k.tube([(x, 0, z), (x + 0.1, -0.1, z - 1.6)], [0.07, 0.01], SWL, n=4) for x, z in ((-2.4, 4.0), (-1.0, 4.8), (0.8, 5.0), (2.2, 4.6), (3.2, 3.8))]; k.ball(1.6, (0, 0.2, 5.4), scale=(2.0, 1, 0.4), paint=SWL, sub=2); k.fern(-3.4, -1.4, 1.2, SWL); k.fern(3.6, -1.4, 1.0, SWL)
@model
def bmo_rift(k):   # a time rift: a torn eye of white and violet standing in the air, the ground cracked under it
    m = k.mark(); [k.ball(1.0, (0, y, 0), scale=(w, 0.12, h), paint=p, sub=3) for y, w, h, p in ((0.12, 1.75, 2.9, G('#5a30b0', 0.45)), (0.0, 1.35, 2.4, G('#a080f0', 0.5)), (-0.12, 0.8, 1.8, RIFT))]; k.group(m, (0, 0, 3.4), (0, 12, 0)); [k.tube([(math.cos(a) * 1.4, 0, 3.4 + math.sin(a) * 2.6), (math.cos(a + 0.2) * 2.4, 0.1, 3.4 + math.sin(a + 0.2) * 3.4), (math.cos(a - 0.1) * 3.0, 0, 3.4 + math.sin(a - 0.1) * 4.0)], [0.1, 0.07, 0.01], RIFT, n=3) for a in (0.4, 1.2, 2.2, 3.5, 5.6)]
    [k.tube([(x * 0.2, y * 0.2, 0.06), (x * 0.6 + 0.2, y * 0.6, 0.06), (x, y, 0.05)], [0.14, 0.1, 0.02], G('#a080f0', 0.5), n=3) for x, y, _ in around(7, 3.2)]; [k.rock(0.4, (x, y, z), paint=MOSSY) for x, y, z in ((2.4, 0.4, 1.4), (-2.6, -0.2, 2.0), (2.0, -0.4, 4.8), (-1.9, 0.3, 5.2))]; k.lamp(0, -1, 10, '#b090ff')
@model
def bmo_trees(k): swtree(k, -3.0, 1.2, 7.0, 1.3); swtree(k, 3.2, 1.8, 6.0, 1.1); swtree(k, 0.6, -1.4, 4.6, 0.8); k.shroom(-1.2, -2.2, 1.0, 0.4, G('#a0d060', 0.45)); k.fern(1.8, -2.6, 1.1, SWL); k.pool(1.3, MOSSY, G('#4a6a2a', 0.25), 4.4, -1.8); k.lamp(-1, -2, 6, '#b0d870')
@model
def bmo_portal(k):   # the Dark Portal, new-made
    DP = P('#3a3c3a', top='#64685e', blotch=0.35, var='#2a3a2a', freq=0.7); DPD = P('#222422', top='#40443e'); k.dais(13, 7, 1.2, 0, 0.6, DPD, 4); GR = G('#40e030', 0.55)
    for s in (-1, 1): k.box((2.4, 2.2, 8.0), (s * 4.2, 1.6, 1.0), paint=DP, taper=0.86); k.box((2.9, 2.6, 0.7), (s * 4.2, 1.6, 1.2), paint=DPD); k.statue(s * 4.2, 0.0, 4.4, DP, DPD, robe=True, hood=True, plinth=0.6, z=1.2, weapon='sword'); k.brazier(s * 6.4, -2.4, fire=GR, fire2=FEL, colour='#70ff40'); [k.ball(0.14, (s * 4.2 + x, -0.6, 4.95), paint=GR) for x in (-0.13, 0.13)]
    k.box((11.6, 2.6, 1.6), (0, 1.6, 8.6), paint=DP); k.box((9.6, 2.2, 0.8), (0, 1.6, 10.2), paint=DPD); k.skull(0, 0.2, 8.7, 2.6, horns=True, eyes=GR, p=DP); k.box((6.2, 0.2, 7.4), (0, 1.8, 1.2), paint=GR); [k.tube([(x, 1.55, 1.4), (x + 0.6, 1.5, 4.6), (x - 0.2, 1.55, 8.4)], [0.12, 0.22, 0.05], G('#a0ff60', 0.6), n=4) for x in (-1.8, -0.4, 1.2, 2.2)]; k.stairs(6.0, 5, 0, -3.0, DPD, 0.24, 0.5); k.lamp(0, -2, 13, '#60ff40'); k.lamp(0, 1, 8, '#60ff40')

# ==== Tempest Keep: the naaru's ships, violet crystal and curved blue metal; each wing its own trade ====
TK = P('#3e3a7a', top='#7672b8', blotch=0.25, var='#2e4a8a', freq=0.6); TKD = P('#26234e', top='#46427e', blotch=0.25); TKM = P('#5e5a9a', top='#b0a8e0', up=0.4); PINK = G('#e070ff', 0.55); BLUE = G('#5a80ff', 0.55); REDC = G('#ff4a50', 0.5); MANA = G('#ff80f0', 0.5)
def keep(code, glow, col, f1, f2, trim=TKM):
    def rib(k): [k.tube([(s * 1.8, -0.3, 0), (s * 1.75, -0.75, 1.6), (s * 1.2, -0.6, 3.0), (s * 1.6, -0.35, 4.0)], [0.34, 0.3, 0.22, 0.05], trim, n=6) for s in (-1, 1)]
    reg(code, floor=lambda k: k.floor('plates', F(f1), F(f2)), floor2=lambda k: k.floor('round', F(f1), F(f2)), wall_a=lambda k: (k.wall(TK, TKD, 3.6), rib(k), k.tube([(-1.4, -0.42, 1.0), (-0.4, -0.45, 2.2), (0.4, -0.45, 1.2), (1.4, -0.42, 2.4)], 0.07, glow, n=4)), wall_b=lambda k: (k.wall(TK, TKD, 3.6), rib(k), k.box((1.2, 0.2, 2.2), (0, -0.36, 0.7), paint=TKD), k.crystal(0, -0.5, 2.0, 0.42, glow, z=0.8), k.lamp(0, -1.2, 5, col)), wall_c=lambda k: (k.wall(TK, TKD, 3.6), rib(k), [k.box((2.0, 0.12, 0.1), (0, -0.4, z), paint=glow) for z in (1.2, 1.6, 2.0)]),
        low=lambda k: (k.low(TK, TKD, 0.6), k.tube([(-2, 0, 0.85), (2, 0, 0.85)], 0.12, trim, n=6)), col=lambda k: (k.cyl(0.9, 0.6, 0.6, n=8, paint=TKD), k.tube([(0, 0, 0.4), (0, 0, 2.0), (0, 0, 4.0)], [0.55, 0.36, 0.6], trim, n=8), k.crystal(0, 0, 1.6, 0.4, glow, z=4.0)), torch=lambda k: (k.cyl(0.5, 0.3, 0.3, n=8, paint=trim), [k.tube([(math.cos(a) * 0.4, math.sin(a) * 0.4, 0.2), (math.cos(a) * 0.6, math.sin(a) * 0.6, 0.9), (math.cos(a) * 0.25, math.sin(a) * 0.25, 1.7)], [0.09, 0.08, 0.02], trim, n=5) for a in (0.5, 2.6, 4.7)], k.crystal(0, 0, 1.5, 0.26, glow, z=0.3), k.lamp(0, 0, 6, col)), crystal=lambda k: (k.cluster(0, 0, 0.9, glow, 5), k.lamp(0, 0, 4, col)))
def cube(k, x, y, z=0, s=1.1, rot=0):   # an arcane container: a lit cube in a corner frame
    m = k.mark(); k.box((s * 0.84, s * 0.84, s * 0.84), (0, 0, s * 0.08), paint=MANA); [k.ball(s * 0.13, (a * s * 0.45, b * s * 0.45, c), paint=TKD) for a in (-1, 1) for b in (-1, 1) for c in (s * 0.08, s * 0.92)]; [k.box((s * 0.9, s * 0.09, s * 0.09), (0, b * s * 0.45, c), paint=flat(TKM)) for b in (-1, 1) for c in (0.02, s * 0.88)]; k.group(m, (x, y, z), (0, 0, rot))
keep('mec', PINK, '#e080ff', '#4c4890', '#38356e'); reg('mec', cubes=lambda k: (cube(k, 0, 0), cube(k, 1.2, 0.1, rot=8), cube(k, 0.6, 0, 1.1, rot=20), k.lamp(0.5, 0, 4, '#ff80f0')), bench=lambda k: (k.box((2.4, 1.0, 0.16), (0, 0, 0.85), paint=TKM), [k.box((0.2, 0.8, 0.85), (s, 0, 0), paint=TKD) for s in (-1, 1)], k.gear(-0.5, 0, 1.05, 0.35, 0.1, BRASS), k.ball(0.2, (0.6, 0, 1.15), paint=FEL)), gears=lambda k: (k.gear(0, 0, 0.14, 0.8, 0.2, TKM), k.gear(1.0, 0.6, 0.14, 0.5, 0.18, BRASS)))
@model
def mec_anvil(k): k.dais(5.5, 4.5, 0.4, p=TKD, n=2); k.box((1.6, 0.9, 0.9), (0, 0, 0.4), paint=IRON, taper=0.8); k.box((2.4, 1.0, 0.5), (0, 0, 1.3), paint=STEEL); k.box((1.4, 0.3, 0.08), (0, 0, 1.8), paint=FIRE); k.cyl(1.5, 1.2, 1.2, (-3.6, 1.0, 0), n=10, paint=TKM); k.disc(1.1, (-3.6, 1.0, 1.22), paint=FEL, n=10); k.pipe([(-3.6, 1.0, 1.0), (-3.6, 2.6, 1.6), (0, 2.6, 3.6), (3.4, 2.4, 1.0), (3.4, 2.4, 0)], 0.25, TKM, TKD); k.rack(3.4, 1.0, rot=-90); k.gear(0, 2.5, 3.0, 1.0, 0.25, BRASS, rot=(90, 0, 0)); k.lamp(-3.6, 0, 6, '#80ff50'); k.lamp(0, -1, 6, '#ff9040')
@model
def mec_cradle(k):   # a cradle with a machine half made in it
    [k.tube([(s * 2.6, y, 0), (s * 3.2, y, 2.6), (s * 1.2, y, 4.6)], [0.4, 0.32, 0.14], TKM, n=6) for s in (-1, 1) for y in (-1.4, 1.6)]; k.box((4.8, 0.3, 0.3), (0, 0.1, 4.4), paint=TKD); k.ball(1.3, (0, 0.1, 2.2), scale=(1, 0.9, 1.05), paint=TKM, sub=2); k.ball(0.4, (0, -1.0, 2.4), paint=FEL); [k.tube([(s * 1.1, 0.1, 2.4), (s * 1.9, -0.4, 1.8), (s * 1.7, -1.2, 1.0)], [0.3, 0.26, 0.2], TKD, n=6) for s in (-1, 1)]; k.chain((0, 0.1, 4.4), (0, 0.1, 3.4)); k.gear(-3.6, -1.6, 0.14, 0.8, 0.2, BRASS); k.gear(3.4, -1.8, 0.14, 0.6, 0.2, TKM); k.crate(4.0, 2.4, d=TKD); k.lamp(0, -1.5, 8, '#e080ff')
@model
def mec_gears(k): [k.gear(x, y, z, r, 0.35, p, rot=(90, 0, a), hub=TKD) for x, y, z, r, p, a in ((-2.2, 1.0, 2.6, 2.3, TKM, 0), (1.5, 0.9, 3.4, 1.6, BRASS, 0), (3.6, 1.0, 1.7, 1.3, TKM, 0), (0.6, 0.6, 1.2, 0.9, BRASS, 0))]; k.box((10, 0.8, 0.5), (0, 1.8, 0), paint=TKD); [k.box((0.5, 0.8, 5.4), (x, 1.9, 0), paint=TKD) for x in (-4.8, 4.8)]; k.box((10.2, 0.6, 0.5), (0, 1.9, 5.3), paint=TKD); k.crystal(0.2, 1.8, 2.0, 0.4, PINK, z=5.6); k.lamp(0, -1, 9, '#e080ff')
@model
def mec_crates(k): [cube(k, x, y, z, 1.7, r) for x, y, z, r in ((-3.6, 0.6, 0, 0), (-1.8, 0.7, 0, 4), (0, 0.6, 0, -3), (1.9, 0.7, 0, 0), (-2.7, 0.7, 1.75, 0), (-0.9, 0.7, 1.75, 8), (0.9, 0.7, 1.75, 0), (-1.8, 0.7, 3.5, 0), (3.8, -1.0, 0, 20), (-3.4, -2.0, 0, 30))]; k.lamp(-1, -1, 9, '#ff80f0')
@model
def mec_vat(k): [(k.tank(x, 0.6, 3.6, 1.2, TKM, c, TKD), k.lamp(x, -1, 6, h)) for x, c, h in ((-3.4, FEL, '#80ff50'), (0, PINK, '#e080ff'), (3.4, FEL, '#80ff50'))]; k.pipe([(-3.4, 0.6, 4.3), (-3.4, 0.6, 5.1), (3.4, 0.6, 5.1), (3.4, 0.6, 4.3)], 0.26, TKM, TKD); k.box((3.0, 1.0, 1.0), (0, -2.4, 0), paint=TKD, taper=0.9); [k.ball(0.14, (x, -2.6, 1.05), paint=c) for x, c in ((-0.9, PINK), (0, FEL), (0.9, BLUE))]
def orrery(k, frame, base, z=0):
    k.cyl(1.7, 1.1, 0.7, (0, 0, z), n=12, paint=base); k.cyl(0.3, 0.2, 2.0, (0, 0, z + 0.6), n=8, paint=frame); c = z + 3.6; k.ball(0.75, (0, 0, c), paint=FIRE2, sub=2)
    for r, tx, ty, p, s, a in ((1.5, 14, 0, BLUE, 0.24, 0.6), (2.2, -10, 16, REDC, 0.32, 2.4), (2.9, 6, -12, PINK, 0.4, 4.6)): m = k.mark(); ring(k, r, 0, 0.07, frame); k.ball(s, (math.cos(a) * r, math.sin(a) * r, 0), paint=p, sub=2); k.group(m, (0, 0, c), (tx, ty, 0))
    k.lamp(0, 0, 10, '#ffd090')
@model
def mec_orrery(k): orrery(k, BRASS, TKD); [k.shelf(x, 3.6, 2.6, 2.8, TKM) for x in (-3.2, 3.2)]; [k.brazier(s * 4.2, -1.6, TKM, fire=FIRE, fire2=FIRE2) for s in (-1, 1)]
@model
def mec_console(k):   # Pathaleon's bridge
    k.dais(9, 5.6, 0.6, 0, 0.6, TKD, 2, 0); [at(k, x, y, r, lambda: (k.box((2.4, 0.9, 1.0), paint=TKM, taper=0.85), k.box((2.2, 0.9, 0.12), (0, -0.1, 1.05), rot=(18, 0, 0), paint=PINK)), 0.6) for x, y, r in ((-3.0, 0.6, 34), (0, 1.6, 0), (3.0, 0.6, -34))]; [k.crystal(s * 4.6, 2.4, 4.6, 0.7, PINK, s * 6) for s in (-1, 1)]; k.tube([(-3.4, 3.0, 0.4), (-2.4, 2.8, 4.4), (0, 2.6, 5.6), (2.4, 2.8, 4.4), (3.4, 3.0, 0.4)], [0.5, 0.36, 0.3, 0.36, 0.5], TKM, n=7); k.crystal(0, 2.7, 1.8, 0.45, BLUE, z=3.4); k.lamp(0, -1, 10, '#e080ff')

keep('bot', G('#90d060', 0.5), '#a0e070', '#4a4a80', '#3a5a4a'); LVG = P('#2e5a26', top='#6aa03a', blotch=0.4, freq=2, soft=True); LVO = P('#a04a1a', top='#e88a34', blotch=0.4, freq=2, soft=True); LVP = P('#6a2468', top='#c060b0', blotch=0.4, freq=2, soft=True); SOIL = P('#3a2c22', top='#5a4632')
def planter(k, x, y, r=1.1): k.cyl(r, r * 1.15, 0.7, (x, y, 0), n=10, paint=TKM); k.disc(r, (x, y, 0.71), paint=SOIL, n=10); [k.tube([(x + math.cos(a) * r, y + math.sin(a) * r, 0.1), (x + math.cos(a) * r * 1.4, y + math.sin(a) * r * 1.4, 0.7), (x + math.cos(a) * r * 1.25, y + math.sin(a) * r * 1.25, 1.4)], [0.16, 0.14, 0.02], TKM, n=5) for a in (0.78, 2.36, 3.93, 5.5)]
def ptree(k, x, y, h, p, s=1.0, z=0.7): k.tube([(x, y, z), (x + 0.2, y, z + h * 0.5), (x, y, z + h)], [0.3 * s, 0.22 * s, 0.14 * s], BARK, n=7); [k.ball(1.1 * s, (x + a * s, y + b * s, z + h + c * s), scale=(1.15, 1.1, 0.7), paint=p, sub=2) for a, b, c in ((0, 0, 0.5), (1.0, 0.2, 0), (-0.95, 0.3, 0.1), (0.1, -0.9, 0))]
reg('bot', planter=lambda k: (planter(k, 0, 0), at(k, 0, 0, 0, lambda: k.fern(0, 0, 1.3, LVG), 0.65)), tree=lambda k: (planter(k, 0, 0, 1.2), ptree(k, 0, 0, 2.4, LVO)), fern=lambda k: k.fern(0, 0, 1.0, LVG), bloom=lambda k: (k.tube([(0, 0, 0), (0.1, 0, 0.7), (0, 0, 1.3)], [0.06, 0.05, 0.04], LVG, n=4), [k.tube([(0, 0, 1.3), (math.cos(a) * 0.4, math.sin(a) * 0.4, 1.5), (math.cos(a) * 0.6, math.sin(a) * 0.6, 1.3)], [0.05, 0.17, 0.02], LVP, n=4, flat=(1, 0.3)) for a in [i * 1.047 for i in range(6)]], k.ball(0.14, (0, 0, 1.36), paint=SPORE)), pods=lambda k: k.eggs(4, 0.6, G('#90d060', 0.4), s=(0.25, 0.45)))
@model
def bot_fountain(k): k.fountain(3.2, TKM, TKD, BLUE, 2); [(planter(k, x, y, 0.9), ptree(k, x, y, 2.2, LVO, 0.8)) for x, y, _ in around(4, 5.0, 0.785)]; k.lamp(0, 0, 9, '#80a0ff')
@model
def bot_perch(k): [(k.cyl(0.6, 0.4, 0.3, (x, y, 0), n=8, paint=TKD), k.cyl(0.13, 0.1, h, (x, y, 0.2), n=6, paint=TKM), k.box((2.4, 0.2, 0.2), (x, y, h), paint=TKM), k.tube([(x - 1.2, y, h), (x - 1.5, y, h + 0.5), (x - 1.2, y, h + 1.0)], 0.07, TKM, n=4), k.tube([(x + 1.2, y, h), (x + 1.5, y, h + 0.5), (x + 1.2, y, h + 1.0)], 0.07, TKM, n=4)) for x, y, h in ((-3.0, 0.6, 3.0), (0.4, 1.8, 3.8), (3.4, 0.2, 2.6))]; nest(k, 0, -1.4, 1.2, 3); [feathers(k, x, y, z, 4, 0.8, FEO) for x, y, z in ((-3.6, 0.5, 3.0), (1.0, 1.7, 3.8))]; k.cage(-5.4, 1.6, 2.0, 2.0, 2.2, TKM); k.bones(4, 0.5, 3.4, -1.6, 0.2)
@model
def bot_pods(k):
    for x in (-3.4, 0, 3.4):
        for y in (-0.8, 1.8): planter(k, x, y, 0.95); k.ball(0.75, (x, y, 1.5), scale=(1, 1, 1.35), paint=G('#90d060', 0.4), sub=2); [k.tube([(x + math.cos(a) * 0.5, y + math.sin(a) * 0.5, 0.7), (x + math.cos(a) * 0.95, y + math.sin(a) * 0.95, 1.4), (x + math.cos(a) * 0.4, y + math.sin(a) * 0.4, 2.5)], [0.15, 0.2, 0.02], LVG, n=4, flat=(1, 0.4)) for a in (0, 1.57, 3.14, 4.71)]
    k.lamp(0, 0, 9, '#a0f070')
@model
def bot_vines(k): [k.thorn([(s * 4.6, 0.8, 0), (s * 4.0, 0.4, 2.6), (s * 1.6, 0, 4.4), (0.2 * s, 0.2, 4.6)], 0.42, P('#4a2468', top='#8a50b0', blotch=0.3), 8) for s in (-1, 1)]; k.thorn([(-3.0, 1.6, 0), (-0.6, 1.0, 3.4), (2.4, 1.2, 4.2), (4.0, 1.8, 0)], 0.3, P('#2e5a26', top='#5a8a34'), 7); [k.fern(x, y, 1.2, LVP) for x, y in ((-3.6, -1.0), (3.4, -1.2), (0.2, 2.2))]; [k.ball(0.35, (x, y, z), paint=PINK) for x, y, z in ((-2.6, 0, 3.6), (0, -0.1, 4.2), (2.4, 0, 3.8))]; k.lamp(0, 0, 8, '#e080ff')
@model
def bot_flower(k):   # an orchid as big as a tree
    planter(k, 0, 0, 1.8); k.tube([(0, 0, 0.7), (0.4, 0, 2.6), (0, -0.2, 4.4)], [0.35, 0.26, 0.2], LVP, n=7); WHT = P('#d8b8c8', top='#ffffff', soft=True, blotch=0.35, var='#d05a90', freq=2.5); m = k.mark(); [k.tube([(0, 0, 0), (math.cos(a) * 1.1, -0.25, math.sin(a) * 1.1), (math.cos(a) * L, 0.0, math.sin(a) * L)], [0.2, w, 0.1], WHT, n=8, flat=(1, 0.2)) for a, L, w in ((0.25, 2.1, 0.95), (2.89, 2.1, 0.95), (1.57, 2.0, 0.7), (4.0, 1.7, 0.5), (5.4, 1.7, 0.5))]; k.ball(0.4, (0, -0.4, -0.1), paint=SPORE); k.group(m, (0, -0.4, 4.6), (-14, 0, 0)); [k.tube([(0, 0, 0.8), (x * 0.6, y * 0.6, 1.8), (x, y, 1.0)], [0.12, 0.4, 0.02], LVG, n=4, flat=(1, 0.25)) for x, y, _ in around(6, 2.4)]; k.eggs(4, 0.7, G('#90d060', 0.4), 3.2, -1.2, (0.25, 0.4)); k.lamp(0, -1.5, 8, '#ffb0e0')
@model
def bot_tanks(k): [(k.tank(x, 1.0, 3.4, 1.0, TKM, c, TKD), k.lamp(x, -0.4, 5, '#90f060')) for x, c in ((-4.0, G('#90d060', 0.45)), (-1.4, G('#60d0a0', 0.45)), (1.4, G('#90d060', 0.45)), (4.0, G('#d070d0', 0.45)))]; k.box((3.6, 1.2, 0.18), (0, -1.8, 0.95), paint=TKM); [k.box((0.25, 1.0, 0.95), (s * 1.5, -1.8, 0), paint=TKD) for s in (-1, 1)]; [k.cyl(0.12, 0.09, 0.4, (x, -1.8, 1.13), n=7, paint=c) for x, c in ((-1.2, FEL), (-0.6, PINK), (0.8, BLUE), (1.3, FEL))]; k.fern(0.1, -1.8, 0.5, LVG)
@model
def bot_mutation(k): k.pool(2.8, TKD, G('#70c040', 0.4), n=16, stones=12); k.thorn([(0, 0, 0), (0.6, 0.2, 2.0), (-0.4, 0, 4.0), (0.8, -0.4, 5.2)], 0.6, P('#3a3a5a', top='#6a7a8a', blotch=0.4), 10); [k.tube([(0, 0, 3.0 + 0.5 * i), (math.cos(a) * 1.4, math.sin(a) * 1.4, 3.6 + 0.5 * i), (math.cos(a) * 2.2, math.sin(a) * 2.2, 2.4 + 0.4 * i)], [0.12, 0.36, 0.02], LVP if i % 2 else LVG, n=4, flat=(1, 0.3)) for i, a in enumerate((0.4, 1.6, 2.9, 4.1, 5.3))]; k.eggs(6, 1.0, G('#d070d0', 0.4), 3.0, 2.0, (0.25, 0.5)); k.lamp(0, -1, 8, '#a0f060')
@model
def bot_tree(k):   # the arboretum's great planters
    k.dais(9, 7, 0.4, p=TKD, n=2); planter(k, 0, 0.6, 2.4); ptree(k, 0, 0.6, 4.6, LVO, 2.0); [(planter(k, s * 4.4, -0.6, 1.1), ptree(k, s * 4.4, -0.6, 2.6, LVP, 1.0)) for s in (-1, 1)]; [k.crystal(s * 2.6, 3.2, 4.0, 0.6, PINK, s * 8) for s in (-1, 1)]; k.lamp(0, -2, 9, '#ffb070'); k.lamp(0, 2.4, 7, '#e080ff')

keep('arc', REDC, '#ff6070', '#3e3c78', '#2c2a58'); CHN = P('#30304a', top='#6a6a90', up=0.35)
reg('arc', pod=lambda k: (k.cyl(0.9, 0.7, 0.4, n=8, paint=TKD), k.ball(0.8, (0, 0, 1.6), scale=(1, 1, 1.5), paint=BLUE, sub=2), k.cyl(0.7, 0.5, 0.4, (0, 0, 2.7), n=8, paint=TKM), k.lamp(0, 0, 4, '#6090ff')), chains=lambda k: (k.cyl(0.2, 0.2, 0.3, n=6, paint=CHN), k.chain((0, 0, 0.3), (1.4, 0.4, 0.1), CHN), k.chain((0, 0, 0.3), (-1.0, 0.8, 0.1), CHN)), bones=lambda k: k.bones(6, 0.8, h=0.3), rubble=lambda k: k.rubble(6, 0.4, 1.2, TK, (0.25, 0.5)))
def stasis(k, x, y, r, glow, h=3.2, rot=0):   # a stasis pod: a pane of light held between two curved arms
    def f(): k.cyl(r, r * 0.8, 0.5, n=10, paint=TKD); k.cyl(r * 0.72, r * 0.72, h, (0, 0, 0.45), n=12, paint=glow); [k.tube([(s * r * 0.95, 0, 0.3), (s * r * 1.25, 0, h * 0.55), (s * r * 0.5, 0, h + 0.9)], [0.24, 0.2, 0.08], TKM, n=6) for s in (-1, 1)]; k.cyl(r * 0.8, r * 0.5, 0.45, (0, 0, h + 0.4), n=10, paint=TKD)
    at(k, x, y, rot, f)
VOID = G('#7a40e0', 0.5)
@model
def arc_stand(k): k.dais(5, 5, 0.5, p=TKD, n=2, round_=8); stasis(k, 0, 0.4, 1.3, REDC); [(k.crystal(s * 3.4, 1.0, 3.6, 0.6, REDC, s * 10), k.crystal(s * 4.4, 0.4, 2.4, 0.45, REDC, s * 20)) for s in (-1, 1)]; k.bones(6, 0.8, 1.6, -2.4, 0.3); k.lamp(0, -1, 8, '#ff5060')
@model
def arc_cells(k): [(stasis(k, x, 0.8, 1.15, c), k.lamp(x, -0.6, 5, h)) for x, c, h in ((-4.2, BLUE, '#6090ff'), (-1.4, VOID, '#8050f0'), (1.4, BLUE, '#6090ff'), (4.2, REDC, '#ff5060'))]; k.box((11, 0.8, 0.4), (0, 2.2, 0), paint=TKD); k.tube([(-5.4, 2.2, 0), (-5.0, 2.2, 4.6), (5.0, 2.2, 4.6), (5.4, 2.2, 0)], 0.3, TKM, n=6)
@model
def arc_field(k): k.dais(7.5, 7.5, 0.4, p=TKD, round_=6); P_ = around(6, 3.6, 0.52); [(k.box((0.8, 0.8, 0.6), (x, y, 0.3), paint=TKD), k.tube([(x, y, 0.6), (x * 1.12, y * 1.12, 2.4), (x * 0.95, y * 0.95, 4.2)], [0.3, 0.24, 0.06], TKM, n=6)) for x, y, _ in P_]; [[k.tube([(P_[i][0], P_[i][1], z), (P_[(i + 1) % 6][0], P_[(i + 1) % 6][1], z)], 0.05, VOID, n=3) for z in (1.2, 2.2, 3.2)] for i in range(6) if i != 4]; k.ball(0.8, (0, 0, 2.0), paint=VOID, sub=2); k.lamp(0, 0, 9, '#8050f0')
@model
def arc_dais(k): k.dais(9, 9, 0.8, p=TKD, n=3, round_=10); ring(k, 2.8, 0.84, 0.1, REDC); ring(k, 2.0, 0.84, 0.07, REDC); [k.crystal(x, y, 3.8, 0.55, REDC, 0, 0) for x, y, _ in around(5, 5.0, 0.94)]; [k.chain((x * 0.95, y * 0.95, 3.0), (x * 0.4, y * 0.4, 0.9), CHN, sag=0.4) for x, y, _ in around(5, 5.0, 0.94)]; k.lamp(0, 0, 10, '#ff5060')
@model
def arc_pods(k):   # the cells that are empty now
    [stasis(k, x, y, 1.05, G('#304a80', 0.15), 2.8) for x, y in ((-3.6, 1.4), (0, 1.8), (3.6, 1.4))]; m = k.mark(); stasis(k, 0, 0, 1.05, BLACK, 2.8); k.group(m, (-1.0, -2.0, 0.9), (84, 0, 50)); [k.crystal(k.u(-3, 3), k.u(-3, -1), 0.4, 0.14, BLUE, k.u(-60, 60)) for _ in range(9)]; k.rubble(7, 0.6, 2.0, TK, (0.25, 0.5), 2.6, -2.0); k.lamp(0, 0, 6, '#6080e0')
@model
def arc_core(k):   # Skyriss's own prison: a great dark pod, broken open, over a well of light
    k.dais(10, 10, 0.6, p=TKD, n=2, round_=14); k.disc(3.0, (0, 0.4, 0.63), paint=VOID, n=18); ring(k, 3.1, 0.66, 0.22, TKM, 0, 0.4)
    for x, y, r in around(7, 4.2, 0.35): (r > 200 and r < 340) or k.tube([(x, y + 0.4, 0.5), (x * 1.2, y * 1.2 + 0.4, 3.4), (x * 0.55, y * 0.55 + 0.4, 6.4)], [0.5, 0.42, 0.08], TKM, n=7)
    k.crystal(0, 1.6, 5.4, 0.9, PINK, 0, 0, z=3.0); [k.crystal(s * 5.0, -1.0, 2.8, 0.5, REDC, s * 12) for s in (-1, 1)]; [k.chain((s * 3.6, 1.8, 3.2), (s * 1.2, -1.6, 0.7), CHN, sag=0.6) for s in (-1, 1)]; k.lamp(0, 0, 12, '#a060ff')

# ==== The Magisters' Terrace: the blood elves' red and gold on white stone ====
MW = P('#a8947c', top='#e4d4b8', blotch=0.2, var='#c0a080', freq=0.5); MR = P('#581418', top='#8a2422', blotch=0.2); MG = P('#8a6420', top='#e8bc54', up=0.4); MB = P('#22306a', top='#4a5cb0', soft=True, dark=0.6); LVA = P('#a8541c', top='#f0a838', blotch=0.4, freq=2, soft=True); ELF = G('#50a0ff', 0.55)
def mwall(k): k.wall(MW, MR, 3.6); [k.cyl(0.24, 0.2, 3.5, (s * 1.75, -0.45, 0), n=8, paint=MR) for s in (-1, 1)]; k.box((4.0, 0.2, 0.2), (0, -0.42, 2.9), paint=MG); [k.dia(0.35, s * 1.75, -0.68, 3.0, MG, 0.1) for s in (-1, 1)]
def cypress(k, x, y, h=3.0, p=LVA): k.cyl(0.7, 0.55, 0.6, (x, y, 0), n=8, paint=MG); k.cyl(0.6, 0.06, h, (x, y, 0.6), n=8, paint=p, rings=4, jitter=0.08)
def elflamp(k, x, y, h=2.4, z=0): k.cyl(0.4, 0.2, 0.25, (x, y, z), n=8, paint=MG); k.cyl(0.07, 0.07, h, (x, y, z), n=6, paint=MG); [k.tube([(x, y, z + h - 0.2), (x + s * 0.5, y, z + h + 0.1), (x + s * 0.3, y, z + h + 0.9)], [0.07, 0.07, 0.01], MG, n=5) for s in (-1, 1)]; k.crystal(x, y, 0.8, 0.17, ELF, z=z + h); k.lamp(x, y, 6, '#70b0ff')
reg('mgt', floor=lambda k: k.floor('check', F('#b8a488'), F('#9a8468')), floor2=lambda k: k.floor('border', F('#b8a488'), F('#7a2426')), wall_a=mwall, wall_b=lambda k: (mwall(k), k.box((1.7, 0.1, 2.7), (0, -0.5, 0.3), paint=RED), k.dia(0.8, 0, -0.58, 1.8, MG, 0.08), k.box((1.8, 0.16, 0.16), (0, -0.52, 2.95), paint=MG)), wall_c=lambda k: (mwall(k), window(k, MG, G('#6a80e0', 0.35)), k.lamp(0, -1.2, 5, '#80a0ff')),
    low=lambda k: (k.low(MW, MR, 0.7), [k.ball(0.24, (x, 0, 0.9), paint=MG) for x in (-1.4, 1.4)]), col=lambda k: k.col(0, 0, 4.2, 0.5, MW, MR, n=12, band=MG), torch=lambda k: elflamp(k, 0, 0, 1.6),
    shelf=lambda k: k.shelf(0, 0, 2.8, 3.0, MR), planter=lambda k: cypress(k, 0, 0, 2.6), bench=lambda k: (k.box((2.4, 0.8, 0.18), (0, 0, 0.5), paint=RED), [k.box((0.25, 0.7, 0.5), (s * 0.9, 0, 0), paint=MG) for s in (-1, 1)]), urn=lambda k: (k.urn(0, 0, 1.3, MG), ), desk=lambda k: (k.table(0, 0, 2.2, 1.0, MR), k.chair(0, 0.9, MR, 180), k.box((0.5, 0.35, 0.1), (-0.4, 0, 0.87), paint=PAPER), k.crystal(0.6, 0.1, 0.4, 0.09, ELF, z=0.9)), crystal=lambda k: (k.cluster(0, 0, 0.8, ELF, 5), k.lamp(0, 0, 4, '#70b0ff')))
@model
def mgt_orrery(k): k.dais(6, 6, 0.6, p=MW, n=2, round_=12); orrery(k, MG, MR, 0.6); [elflamp(k, s * 4.4, -0.6) for s in (-1, 1)]
@model
def mgt_crystal(k):   # Selin's: fel crystals racked in gold
    k.dais(7, 4.4, 0.5, 0, 0.4, MR, 2); [(k.cyl(0.6, 0.45, 0.5, (x, y, 0.5), n=8, paint=MG), k.crystal(x, y, 3.0, 0.5, FEL, z=0.9), [k.tube([(x + s * 0.5, y, 0.8), (x + s * 0.85, y, 2.0), (x + s * 0.45, y, 3.0)], 0.07, MG, n=5) for s in (-1, 1)]) for x, y in ((-2.6, 0.6), (0, 1.2), (2.6, 0.6))]; k.crate(-4.8, -1.0, p=MR, d=MG); k.crate(4.6, -0.8, p=MR, d=MG, rot=14); k.lamp(0, -1, 9, '#80ff50')
@model
def mgt_books(k): [k.shelf(x, 2.2, 3.0, 3.6, MR) for x in (-4.0, -0.0, 4.0)]; k.table(0, -0.8, 3.4, 1.4, MR); [k.box((0.5, 0.35, 0.12), (x, y, 0.87 + z), rot=(0, 0, a), paint=P(c)) for x, y, z, a, c in ((-1.0, -0.7, 0, 10, BOOKS[0]), (-1.0, -0.7, 0.12, 40, BOOKS[1]), (0.2, -0.9, 0, -20, BOOKS[3]), (1.2, -0.6, 0, 5, BOOKS[4]))]; [k.chair(x, -2.0, MR) for x in (-0.9, 0.9)]; elflamp(k, -3.0, -1.0); elflamp(k, 3.0, -1.0); [k.ball(0.13, (x, 1.4, z), paint=ELF) for x, z in ((-2, 4.2), (0, 4.5), (2, 4.2))]
@model
def mgt_prism(k): k.dais(7, 7, 0.6, p=MR, n=2, round_=8); m = k.mark(); k.crystal(0, 0, 2.0, 0.95, ELF, z=0); m2 = k.mark(); k.crystal(0, 0, 2.0, 0.95, ELF, z=0); k.group(m2, (0, 0, 0), (180, 0, 0)); k.group(m, (0, 0, 3.2), (0, 0, 0)); [(k.tube([(x, y, 0.4), (x * 1.15, y * 1.15, 2.6), (x * 0.6, y * 0.6, 4.8)], [0.28, 0.2, 0.05], MG, n=6), k.tube([(x * 0.62, y * 0.62, 4.6), (0, 0, 3.2)], 0.05, ELF, n=3)) for x, y, _ in around(5, 2.8, 0.94)]; k.chest(-3.8, -1.6, MR, MG, open_=True); k.chest(3.8, -1.6, MR, MG); k.lamp(0, 0, 10, '#70b0ff')
@model
def mgt_fountain(k): k.fountain(3.2, MW, MR, ELF, 2); k.statue(0, 0, 2.6, MG, plinth=0.2, robe=True, z=2.0, ears=True); [cypress(k, x, y, 3.2) for x, y, _ in around(4, 5.0, 0.785)]; k.lamp(0, 0, 8, '#80b0ff')
@model
def mgt_garden(k): [k.box((w, d, 0.5), (x, y, 0), paint=MW) for x, y, w, d in ((-3.4, 1.2, 3.4, 2.6), (3.4, 1.2, 3.4, 2.6))]; [k.box((w - 0.3, d - 0.3, 0.12), (x, y, 0.45), paint=TURF) for x, y, w, d in ((-3.4, 1.2, 3.4, 2.6), (3.4, 1.2, 3.4, 2.6))]; [ptree(k, x, 1.4, 2.8, LVA, 1.2, 0.5) for x in (-3.4, 3.4)]; [k.fern(x, 0.3, 0.7, P('#a03028', top='#e86a40', soft=True)) for x in (-4.4, -2.4, 2.4, 4.4)]; k.statue(0, 1.8, 4.0, MW, MR, robe=True, plinth=1.0, ears=True); k.box((2.4, 0.7, 0.5), (0, -1.6, 0), paint=MW); elflamp(k, -1.6, -0.4); elflamp(k, 1.6, -0.4)
@model
def mgt_throne(k):   # Kael'thas's asylum: a stair, blue drapes, the seat between two great books' lecterns
    k.dais(10, 7, 1.2, 0, 1.2, MR, 4); k.throne(0, 2.2, MG, MW, RED, 1.3, 4.0, z=1.2); [[k.box((0.75, 0.3 + 0.2 * (i % 2), 6.6), (s * (2.3 + 0.72 * i), 3.5, 0.4), paint=MB, taper=0.85) for i in range(4)] for s in (-1, 1)]; k.tube([(-5.2, 3.6, 7.0), (0, 3.4, 7.4), (5.2, 3.6, 7.0)], 0.16, MG, n=6)
    for s in (-1, 1): elflamp(k, s * 3.4, -0.2, 2.2, 0.9); k.tube([(s * 1.7, 3.0, 1.2), (s * 2.6, 2.8, 3.6), (s * 1.5, 2.6, 6.0)], [0.28, 0.26, 0.03], MG, n=6); k.crystal(s * 5.6, -0.6, 2.8, 0.45, PINK, s * 8)
    k.lamp(0, -1, 10, '#ffb080')
