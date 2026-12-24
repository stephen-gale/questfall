# The raid of Ulduar: the titans' city itself. Its halls are the kin of dg_ulduar.py's (titan()), in cooler stone, brighter bronze and
# blue light; what each keeper has made of his own wing is here: Freya's garden, Hodir's frost, Mimiron's workshop, the scrapyard,
# the Old God's saronite underneath. As dg_raids.py: `ulr_*`, walls and furniture first, then the set pieces.
from dungeonkit import *
from dg_outland import ring, star, around, at, horn
from dg_halls import F, reg
from dg_northrend import slab, orb, carpet
from dg_ulduar import titan, keeper

US = P('#5e6a7a', top='#9aa8b8', blotch=0.3, var='#4e5668', freq=0.7); USD = P('#323a4a', top='#566072', blotch=0.3); UB = P('#8a5e24', top='#dca850', up=0.4, blotch=0.25); UBD = P('#54381a', top='#8e6430', blotch=0.25); UC = G('#60e0ff', 0.6, '#2c7c98'); UO = G('#ff8c28', 0.7); UG = G('#60ff90', 0.5, '#2c8048')
MOSS = P('#3a6428', top='#74a444', dark=0.7, soft=True, blotch=0.4); PET = P('#7a3c8c', top='#c078c8', dark=0.7, soft=True); PETB = P('#3a58a8', top='#80a0e8', dark=0.7, soft=True); VINE = P('#3c5a24', top='#5e8838', soft=True); ORL = P('#b0741c', top='#f0b840', dark=0.7, soft=True, blotch=0.4)
UICE = G('#a8e4ff', 0.3, '#5c98c4'); SNO = P('#a8bccc', top='#eef6fc', dark=0.7, soft=True, blotch=0.15); SAR = P('#1c1826', top='#443c58', dark=0.9, blotch=0.35); SARG = G('#8a50e0', 0.5, '#4a2880'); FLESH = P('#3c5a3e', top='#7c9c58', blotch=0.5, soft=True); RUST = P('#6a3c22', top='#a06a3c', blotch=0.5)
titan('ulr', US, USD, UB, UC, '#80e0ff', '#6e7a8a', '#4c5666', '#3a4a86')

# ---- what stands about ----
@model
def ulr_fern(k): k.fern(0, 0, 1.1, VINE); k.fern(0.7, 0.4, 0.7, MOSS)
@model
def ulr_bloom(k): [(k.tube([(x, y, 0), (x * 1.1, y * 1.1, h)], 0.06, VINE, n=5), [k.ball(0.26, (x * 1.1 + math.cos(a) * 0.26, y * 1.1 + math.sin(a) * 0.26, h), scale=(1, 1, 0.3), paint=p) for a in (i * 1.257 for i in range(5))], k.ball(0.14, (x * 1.1, y * 1.1, h + 0.06), paint=ORL)) for x, y, h, p in ((-0.4, 0, 1.1, PET), (0.5, 0.3, 0.8, PETB), (0.1, -0.5, 0.6, PET))]
@model
def ulr_icicle(k): k.cluster(0, 0, 1.0, UICE, 6); k.ball(0.8, (0, 0, 0), scale=(1.4, 1.2, 0.3), paint=SNO)
@model
def ulr_drift(k): k.ball(1.2, (0, 0, 0), scale=(1.4, 1, 0.34), paint=SNO, sub=2, jitter=0.1); k.ball(0.7, (1.1, 0.3, 0), scale=(1.2, 1, 0.3), paint=SNO, sub=2)
@model
def ulr_scrapheap(k): [k.box((k.u(0.4, 1.0), k.u(0.3, 0.7), k.u(0.15, 0.4)), (x * 0.5, y * 0.5, 0.1 + 0.2 * (i % 3)), rot=(k.u(-30, 30), k.u(-30, 30), r), paint=(UB, STEEL, RUST)[i % 3]) for i, (x, y, r) in enumerate(around(9, 1.4))]; k.gear(0.2, -0.2, 0.75, 0.7, 0.16, UB, rot=(60, 10, 0)); k.gear(-0.8, 0.4, 0.3, 0.45, 0.14, STEEL, rot=(20, 0, 0))
@model
def ulr_bench(k): k.box((2.2, 1.0, 0.16), (0, 0, 0.95), paint=UB); [k.box((0.2, 0.8, 0.95), (s * 0.9, 0, 0), paint=USD) for s in (-1, 1)]; k.gear(-0.5, 0, 1.2, 0.35, 0.12, STEEL); k.cyl(0.16, 0.16, 0.5, (0.4, 0.1, 1.1), n=8, paint=UC); k.box((0.5, 0.3, 0.2), (0.8, -0.1, 1.1), paint=RUST); k.lamp(0.4, 0, 3, '#80e0ff')
@model
def ulr_saron(k): [k.crystal(x, y, h, 0.4, SAR, l, r) for x, y, h, l, r in ((0, 0, 1.8, 6, 0), (0.6, 0.2, 1.2, 22, 20), (-0.6, 0.1, 1.3, 20, 170), (0.1, -0.5, 0.9, 25, 270))]; k.crystal(0.25, 0.35, 1.3, 0.2, SARG, 14, 60)
@model
def ulr_tendril(k): [horn(k, [(x, y, 0), (x * 1.3, y * 1.3, h * 0.6), (x * 1.1 + 0.2, y * 1.6, h), (x * 0.6 + 0.3, y * 1.9, h * 1.05)], 0.26, FLESH, 6) for x, y, h in ((0.2, 0.1, 1.7), (-0.6, 0.3, 1.1), (0.5, -0.5, 0.8))]
@model
def ulr_tools(k): k.cyl(0.8, 0.9, 0.2, n=8, paint=USD); k.box((0.9, 0.7, 0.7), (0, 0, 0.2), paint=UBD); k.box((1.5, 0.6, 0.35), (0, 0, 0.9), paint=STEEL); k.box((0.16, 0.16, 1.0), (0.9, 0.4, 0), rot=(0, 18, 0), paint=WOOD); k.box((0.5, 0.3, 0.3), (1.2, 0.4, 0.95), rot=(0, 18, 0), paint=IRON)

# ---- the set pieces ----
def bigwheel(k, x, y, r, rot=0, lean=0): m = k.mark(); k.cyl(r, r, 0.5, (0, 0, 0), n=8, paint=UB); k.cyl(r * 0.78, r * 0.78, 0.56, (0, 0, -0.03), n=8, paint=USD); k.cyl(r * 0.3, r * 0.22, 0.7, (0, 0, -0.1), n=8, paint=UB); [k.box((0.14, r * 1.4, 0.6), (0, 0, -0.04), rot=(0, 0, a), paint=STEEL) for a in (0, 60, 120)]; k.group(m, (x, y, r * math.sin(math.radians(90 - lean)) if lean < 60 else 0.3), (90 - lean, 0, rot))
@model
def ulr_tower(k):   # one of the four towers that charge the Leviathan: a stepped spire, a stone of light held in three claws over it
    k.dais(6.4, 6.4, 0.9, 0, 0, USD, 3, round_=8); k.cyl(2.0, 1.5, 3.2, (0, 0, 0.9), n=8, paint=US); [k.cyl(r, r, 0.3, (0, 0, z), n=8, paint=UB) for r, z in ((2.1, 1.2), (1.85, 2.5), (1.8, 4.0))]; [k.box((0.24, 0.1, 1.6), (x, y, 1.6), rot=(0, 0, r + 90), paint=UC) for x, y, r in around(4, 1.8, 0.785)]
    [horn(k, [(x, y, 4.1), (x * 1.5, y * 1.5, 5.4), (x * 1.2, y * 1.2, 6.8), (x * 0.5, y * 0.5, 7.5)], 0.4, UB) for x, y, _ in around(3, 1.3, 0.5)]; k.dia(1.3, 0, 0, 5.6, UC, 1.0); k.lamp(0, 0, 12, '#80e0ff')
@model
def ulr_wreck(k):   # a siege engine of the expedition's, broken-backed, one wheel off
    k.box((3.0, 5.0, 1.1), (0, 0, 0.6), rot=(6, 9, 14), paint=WOOD); k.box((3.3, 1.2, 1.5), (-0.5, -2.3, 0.6), rot=(12, 8, 14), paint=IRON); k.box((2.2, 2.2, 1.3), (0.2, 0.9, 1.6), rot=(4, 14, 20), paint=P('#2c4c8c', top='#5078c0')); k.cyl(0.42, 0.34, 3.0, (0.2, 0.2, 2.6), rot=(70, 0, 20), n=8, paint=IRON); [bigwheel(k, x, y, 1.0, r, l) for x, y, r, l in ((1.9, -1.6, 104, 4), (2.2, 1.6, 104, 8), (-1.7, 1.9, 104, 4), (-3.4, -1.2, 30, 90))]
    k.rubble(10, 2.6, 4.2, WOOD_D, (0.2, 0.5)); k.flame(0.6, 1.8, 2.2, 0.8); k.flame(-0.8, -1.0, 1.5, 0.5); k.lamp(0, 0, 9, '#ff9048')
@model
def ulr_gate(k):   # the way into the city: two leaves of bronze twice as high as a giant, a keeper either side
    k.dais(9.0, 4.0, 0.6, 0, 0.8, USD, 2); [k.box((1.3, 1.5, 7.6), (s * 3.3, 1.4, 0.4), paint=US, taper=0.86) for s in (-1, 1)]; k.box((8.2, 1.6, 1.1), (0, 1.4, 7.4), paint=USD); k.dia(1.9, 0, 0.5, 8.0, UB, 0.6); k.dia(1.0, 0, 0.1, 8.0, UC, 0.3)
    for s in (-1, 1): k.box((2.6, 0.5, 6.8), (s * 1.35, 1.5, 0.6), paint=UB); [k.box((2.0, 0.14, 0.24), (s * 1.35, 1.2, 1.4 + i * 1.5), paint=UBD) for i in range(4)]; k.box((0.14, 0.12, 6.0), (s * 0.22, 1.2, 0.9), paint=UC); keeper(k, s * 4.6, -0.6, 4.6, US, USD, UC, 'hammer', rot=-12 * s)
    k.lamp(0, -1, 12, '#a0e4ff')
# The Colossal Forge, after its picture (Colossal Forge.jpg): brown stone in fluted columns and bronze mouldings lit orange, long
# windows of fire over the wall, burning basins, a floor of red-brown boards; and the great furnace itself, a hearth a giant could walk into.
FS = P('#8c5a34', top='#dc9c5c', blotch=0.3, var='#7a4a2c', freq=0.7); FSD = P('#5a3420', top='#a06a3a', blotch=0.3); FGL = G('#ff7a1c', 0.6, '#b0481a')
def flute(k, x, y, h, r, z=0): k.box((r * 2.9, r * 2.9, r * 1.1), (x, y, z), paint=FSD); k.cyl(r, r * 0.84, h, (x, y, z + r), n=10, paint=FS); k.cyl(r * 1.1, r * 1.25, r * 0.6, (x, y, z + h + r * 0.7), n=10, paint=UB); k.box((r * 2.8, r * 2.8, r * 0.6), (x, y, z + h + r * 1.2), paint=FSD)
def basin(k, x=0, y=0, r=0.75): k.box((r * 1.9, r * 1.9, 0.35), (x, y, 0), paint=FSD); k.cyl(r * 0.7, r, 0.55, (x, y, 0.35), n=8, paint=FS); k.cyl(r * 1.06, r * 1.06, 0.12, (x, y, 0.84), n=8, paint=UB); k.flame(x, y, 0.9, r * 0.62, UO, FIRE2)
def forge_wall(k): k.wall(FS, FSD, 3.7, 0.8); k.box((4.04, 0.16, 0.22), (0, -0.46, 1.05), paint=UB); k.box((4.04, 0.2, 0.2), (0, -0.46, 3.3), paint=UB)
reg('ulr', wall_d=lambda k: (forge_wall(k), [(k.box((0.62, 0.1, 1.7), (x, -0.42, 1.35), paint=FSD), k.box((0.4, 0.14, 1.5), (x, -0.43, 1.42), paint=FGL)) for x in (-1.05, 0, 1.05)], k.lamp(0, -1.4, 5, '#ff8c40')),
    wall_e=lambda k: (forge_wall(k), [k.cyl(0.24, 0.2, 2.1, (x, -0.62, 1.15), n=8, paint=FS) for x in (-1.3, 1.3)], k.box((1.9, 0.1, 1.5), (0, -0.42, 1.45), paint=FSD), [k.box((0.12, 0.16, 0.8), (-1.5 + i * 0.6, -0.5, 0.2), paint=FS, taper=0.7) for i in range(6)]),
    low_forge=lambda k: (k.low(FS, FSD, 0.75), k.box((4.0, 0.7, 0.1), (0, 0, 0.72), paint=UB)), col_forge=lambda k: flute(k, 0, 0, 3.9, 0.52), torch_forge=lambda k: (basin(k), k.lamp(0, 0, 8, '#ff9040')), basin=lambda k: (basin(k, r=0.95), k.lamp(0, 0, 8, '#ff9040')),
    floor_forge=lambda k: k.floor('planks', F('#6a4234', 0.14), F('#5c382c', 0.14)), floor2_forge=lambda k: k.floor('planks', F('#5e3a2e', 0.14), F('#523026', 0.14)))
@model
def ulr_forge(k):   # the furnace: a hearth under a bronze arch, a keystone as big as a man, five round vents and five tall windows of fire over it
    k.box((11.0, 3.2, 0.5), (0, 0.4, 0), paint=FSD)
    for s in (-1, 1): k.box((2.4, 2.4, 3.4), (s * 3.1, 0.9, 0.4), paint=FS); k.box((2.6, 2.8, 0.9), (s * 3.1, 0.8, 0.4), paint=FSD); k.box((2.66, 2.84, 0.16), (s * 3.1, 0.8, 1.24), paint=UB); flute(k, s * 3.0, -0.75, 1.9, 0.36, 1.3); flute(k, s * 5.0, 0.6, 6.2, 0.6, 0.3); flute(k, s * 3.3, 0.0, 1.9, 0.32, 4.5)
    k.box((3.9, 0.3, 3.4), (0, 1.9, 0.4), paint=BLACK); k.arch(0, -0.2, 4.0, 3.4, UB, UBD, 0.55, z=0.4); k.box((1.0, 0.7, 1.1), (0, -0.4, 3.2), paint=UB, taper=1.4)
    k.box((8.6, 3.0, 0.7), (0, 0.6, 3.75), paint=FSD); k.box((8.9, 3.3, 0.2), (0, 0.6, 4.4), paint=UB)
    k.box((6.6, 1.8, 3.0), (0, 1.0, 4.5), paint=FS); [k.cyl(0.3, 0.3, 0.12, (-2.2 + i * 1.1, 0.06, 4.95), rot=(90, 0, 0), n=8, paint=FGL) for i in range(5)]; k.box((6.8, 2.0, 0.16), (0, 0.98, 5.3), paint=UB)
    [(k.box((0.72, 0.12, 1.7), (-2.4 + i * 1.2, 0.08, 5.5), paint=FSD), k.box((0.5, 0.16, 1.5), (-2.4 + i * 1.2, 0.05, 5.6), paint=FGL)) for i in range(5)]; k.box((7.4, 2.4, 0.5), (0, 0.9, 7.4), paint=FSD); k.box((7.6, 2.6, 0.14), (0, 0.9, 7.86), paint=UB)
    k.box((3.4, 1.8, 0.3), (0, 0.9, 0.45), paint=LAVA); [k.flame(x, y, 0.6, r, UO, FIRE2) for x, y, r in ((-1.1, 0.7, 0.7), (0.1, 0.4, 0.95), (1.2, 0.8, 0.65), (-0.4, 1.2, 0.8))]; [basin(k, s * 6.6, -0.6) for s in (-1, 1)]; k.lamp(0, -2.5, 14, '#ff8a3c')
@model
def ulr_harpoon(k):   # the expedition's harpoon guns that bring Razorscale down
    k.dais(6.0, 5.0, 0.4, p=USD); k.cyl(1.1, 0.8, 1.4, (0, 0, 0.4), n=8, paint=UBD); m = k.mark(); k.box((1.1, 3.6, 0.7), (0, 0, 0), paint=WOOD); [k.box((2.2, 0.3, 0.4), (s * 1.2, -1.2, 0.2), rot=(0, 0, -24 * s), paint=IRON) for s in (-1, 1)]; k.cyl(0.14, 0.14, 5.0, (0, 1.4, 0.85), rot=(90, 0, 0), n=6, paint=STEEL); k.cyl(0.5, 0.0, 1.0, (0, -3.4, 0.85), rot=(90, 0, 0), n=4, paint=STEEL); k.group(m, (0, 0, 2.0), (-28, 0, 16))
    [k.chain((0.6, 0.6, 2.0), (3.0, -1.6, 0.3), r=0.1), k.chain((-0.6, 0.6, 2.0), (-3.0, -0.8, 0.3), r=0.1)]; k.crate(-2.4, 1.6, 1.0); k.crate(-1.5, 2.0, 0.8, rot=20); k.barrel(2.4, 1.8); [k.cyl(0.08, 0.08, 2.6, (2.6 + i * 0.25, 1.0, 0), rot=(8, 6 * i, 0), n=5, paint=STEEL) for i in range(3)]; k.lamp(0, 0, 7, '#ffd0a0')
@model
def ulr_scrap(k):   # the scrapyard: a hill of broken machines, XT's toys at its foot
    k.ball(3.6, (0, 0.8, 0), scale=(1.2, 0.9, 0.6), paint=RUST, sub=2, jitter=0.35); [k.box((k.u(0.6, 1.6), k.u(0.5, 1.0), k.u(0.2, 0.6)), (x * 0.9, y * 0.65 + 0.8, 1.9 - 0.45 * (i % 4)), rot=(k.u(-40, 40), k.u(-40, 40), r), paint=(UB, STEEL, RUST, USD)[i % 4]) for i, (x, y, r) in enumerate(around(16, 3.3))]; [k.gear(x, y, z, r, 0.3, p, rot=(a, b, 0)) for x, y, z, r, p, a, b in ((-1.6, -0.6, 2.2, 1.4, UB, 70, 20), (2.0, 0.2, 1.9, 1.1, STEEL, 60, -30), (0.3, 1.6, 2.9, 1.2, UBD, 30, 10))]
    bigwheel(k, 3.8, -1.0, 1.2, 40, 20); k.box((1.2, 1.0, 1.2), (-0.4, 0.2, 2.6), rot=(20, 14, 10), paint=UB); k.ball(0.2, (-0.55, -0.42, 3.4), paint=UC); [k.box((0.5, 0.5, 0.5), (x, -2.9, 0), rot=(0, 0, r), paint=p) for x, r, p in ((-1.8, 10, RED), (-1.1, 40, P('#2c5ca0')), (1.4, 20, ORL))]; k.ball(0.45, (0.2, -3.0, 0.45), paint=RED, sub=2); k.lamp(0, -1, 8, '#ffd8a0')
@model
def ulr_ring(k):   # the Observation Ring: a disc of stars in the floor, four consoles, the keepers' lights
    k.dais(10, 10, 0.4, p=USD, n=2, round_=20); k.disc(4.2, (0, 0, 0.42), paint=F('#2c3a6a'), n=28); ring(k, 4.2, 0.46, 0.16, UB); ring(k, 2.6, 0.46, 0.1, UC); star(k, 4.0, 0.45, 0.07, UC, 7); [(k.box((1.1, 0.8, 1.2), (x, y, 0.3), rot=(0, 0, r + 90), paint=US, taper=0.8), k.box((0.9, 0.7, 0.1), (x * 0.98, y * 0.98, 1.5), rot=(0, 0, r + 90), paint=g)) for (x, y, r), g in zip(around(4, 4.6, 0.785), (UG, UO, UICE, UC))]; k.lamp(0, 0, 12, '#80e0ff')
@model
def ulr_council(k):   # the Assembly's floor: four flowers of rune light, a throne for each, a storm rod between
    [(k.cyl(2.0, 2.2, 0.2, (x, y, 0), n=20, paint=USD), ring(k, 1.7, 0.24, 0.12, UB, x, y, 18), star(k, 1.6, 0.23, 0.09, UC, 4, x, y), star(k, 1.1, 0.23, 0.07, UC, 5, x, y)) for x, y in ((0, 2.9), (-2.9, 0), (2.9, 0), (0, -2.9))]; k.cyl(0.9, 0.6, 0.7, n=8, paint=USD); k.cyl(0.24, 0.16, 4.2, (0, 0, 0.7), n=6, paint=UBD); [k.cyl(0.55 - 0.06 * i, 0.55 - 0.06 * i, 0.18, (0, 0, 1.4 + 0.6 * i), n=10, paint=UB) for i in range(5)]; k.ball(0.5, (0, 0, 5.2), paint=UC, sub=2)
    [k.throne(s * 3.4, 3.6, UBD, USD, P('#2c4474', soft=True), 1.0, 3.0, rot=-20 * s) for s in (-1, 1)]; k.lamp(0, 0, 13, '#a0d8ff')
@model
def ulr_archive(k):   # the Archivum: a console with a disc of all the titans knew spinning in it, walls of shelves of plates
    k.dais(6, 6, 0.6, p=USD, n=2, round_=10); k.cyl(1.4, 1.0, 1.2, (0, 0, 0.6), n=8, paint=US); k.cyl(1.7, 1.7, 0.18, (0, 0, 1.8), n=10, paint=UB); k.cyl(1.2, 1.2, 0.14, (0, 0, 2.8), rot=(24, 10, 0), n=20, paint=UB); k.cyl(0.8, 0.8, 0.2, (0, 0, 2.78), rot=(24, 10, 0), n=20, paint=UC); [k.box((2.4, 0.7, 4.0), (x, 3.2 - abs(x) * 0.25, 0), rot=(0, 0, -x * 6), paint=USD) for x in (-3.4, 0, 3.4)]; [k.box((0.28, 0.5, 0.7), (x + (i % 6 - 2.5) * 0.34, 2.75 - abs(x) * 0.25, 0.5 + (i // 6) * 1.1), rot=(0, 0, -x * 6), paint=(UB, UC, UBD, US)[(i * 7) % 4]) for x in (-3.4, 0, 3.4) for i in range(18)]; k.lamp(0, 0, 9, '#80e0ff')
@model
def ulr_orrery(k):   # the Planetarium: a world and its moons on arms of bronze, under rings
    k.dais(9, 9, 0.5, p=USD, n=2, round_=20); ring(k, 4.0, 0.53, 0.14, UB); star(k, 3.9, 0.52, 0.07, UC, 8); k.cyl(1.0, 0.5, 1.6, (0, 0, 0.5), n=8, paint=UBD); k.ball(1.6, (0, 0, 4.0), paint=P('#2a4a90', top='#6a9ce0', smooth=True), sub=3); [k.ball(0.7, p, scale=(1, 1, 0.8), paint=P('#4a7a3c', top='#80ac58', smooth=True), sub=1) for p in ((0.7, -1.05, 4.2), (-0.8, -0.95, 3.6))]
    for t in (0.35, -0.55): k.tube([(math.cos(a) * 3.2, math.sin(a) * 3.2 * math.cos(t), 4.0 + math.sin(a) * 3.2 * math.sin(t)) for a in [i / 26 * 6.2832 for i in range(27)]], 0.13, UB, n=4)
    for a, r, s, p in ((0.4, 3.2, 0.45, UC), (2.5, 3.2, 0.36, ORL), (4.4, 3.2, 0.55, US)): x, y = math.cos(a) * r, math.sin(a) * r; k.ball(s, (x, y, 4.0 + y * 0.36), paint=p, sub=2)
    k.lamp(0, 0, 13, '#a0c8ff')
@model
def ulr_bridge(k):   # the Shattered Walkway: the bridge's broken end, a giant's open hand of stone left on it
    [k.box((3.0, 2.0, 0.8), (x, y, z), rot=(a, b, r), paint=US) for x, y, z, a, b, r in ((-2.6, 1.6, 0, 0, 0, 4), (1.4, 2.2, 0.1, 8, 0, -8), (3.6, 0.2, -0.1, 0, 14, 20))]; k.box((2.8, 2.4, 0.9), (-0.6, -0.4, 0.2), rot=(10, 0, 12), paint=USD); [k.tube([(-1.6 + i * 0.7, -0.4, 1.0), (-1.8 + i * 0.8, -0.9, 2.2), (-1.6 + i * 0.7, -1.7, 2.9), (-1.5 + i * 0.65, -2.4, 2.6)], [0.42, 0.36, 0.3, 0.2], US, n=6) for i in range(4)]; k.tube([(1.2, 0.2, 0.9), (2.3, -0.4, 1.6), (2.4, -1.3, 2.0)], [0.44, 0.36, 0.2], US, n=6)
    [k.box((0.3, 0.12, 1.0), (-1.2 + i * 0.6, -0.2, 1.12), rot=(80, 0, 12), paint=UC) for i in range(3)]; k.rubble(12, 2.8, 4.4, USD, (0.25, 0.6)); k.lamp(0, -1, 8, '#80e0ff')
@model
def ulr_garden(k):   # the Conservatory's heart: a tree in gold leaf over a spring, great flowers round it
    k.pool(3.6, US, G('#50b0c0', 0.3), 0, -0.6, stones=12); k.tube([(0, 1.6, 0), (0.3, 1.5, 2.6), (-0.2, 1.4, 4.8)], [1.2, 0.8, 0.55], WOOD, n=9); [k.tube([(0, 1.5, 3.8), (x * 0.6, y * 0.5 + 1.4, 5.2), (x, y * 0.8 + 1.4, 5.9)], [0.42, 0.28, 0.12], WOOD, n=6) for x, y, _ in around(6, 2.4)]; [k.ball(1.5, (x, y * 0.8 + 1.4, 6.2 + 0.3 * (i % 2)), scale=(1.1, 1.1, 0.7), paint=(ORL, MOSS)[i % 3 == 2], sub=2, jitter=0.2) for i, (x, y, _) in enumerate(around(7, 2.3))]; k.ball(1.9, (0, 1.4, 7.0), scale=(1.1, 1.1, 0.7), paint=ORL, sub=2, jitter=0.25)
    for x, y, h, p in ((-3.8, -1.4, 2.6, PET), (3.9, -1.0, 2.2, PETB), (3.0, 2.6, 2.8, PET)): k.tube([(x, y, 0), (x * 1.04, y, h)], [0.16, 0.1], VINE, n=6); [k.ball(0.62, (x * 1.04 + math.cos(a) * 0.62, y + math.sin(a) * 0.62, h), scale=(1, 1, 0.3), paint=p, sub=2) for a in (i * 1.257 for i in range(5))]; k.ball(0.34, (x * 1.04, y, h + 0.12), paint=ORL)
    [k.fern(x, y, 1.0, VINE) for x, y in ((-2.6, 2.8), (-4.4, 0.8), (1.8, 3.6))]; k.lamp(0, -1, 10, '#ffe8a0')
@model
def ulr_arena(k):   # Thorim's: the storm-lord's seat over the pit, a gate of iron under it
    k.dais(9, 5, 1.8, 0, 1.2, USD, 4); k.throne(0, 2.2, UB, USD, P('#2c5a9c', soft=True), 1.7, 4.6, z=1.8); [(k.box((1.1, 1.1, 5.0), (s * 3.6, 1.8, 0.8), paint=US, taper=0.8), k.ball(0.5, (s * 3.6, 1.8, 6.2), paint=UC, sub=2)) for s in (-1, 1)]; k.tube([(-3.6, 1.8, 6.2), (-2.4, 1.8, 6.9), (-1.2, 1.8, 6.1), (0.2, 1.8, 7.0), (1.4, 1.8, 6.2), (2.6, 1.8, 6.8), (3.6, 1.8, 6.2)], 0.08, UC, n=4); [k.box((0.14, 0.14, 1.5), (-1.4 + i * 0.4, -1.5, 0), paint=IRON) for i in range(8)]; k.box((3.4, 0.3, 0.3), (0, -1.5, 1.5), paint=UB); k.lamp(0, 0, 12, '#a0d0ff')
@model
def ulr_frost(k):   # Hodir's: a great spur of ice, a champion caught standing in it, snow over all
    k.ball(4.2, (0, 0.6, 0), scale=(1.15, 0.9, 0.2), paint=SNO, sub=2, jitter=0.12); [k.crystal(x, y, h, r, UICE, l, q) for x, y, h, r, l, q in ((0, 1.8, 6.4, 1.1, 4, 90), (-1.7, 1.5, 4.6, 0.8, 14, 160), (1.8, 1.4, 5.0, 0.9, 12, 20), (-3.2, 0.4, 2.8, 0.6, 20, 200), (3.3, 0.2, 2.6, 0.6, 22, 340))]; k.statue(0, -0.9, 2.8, P('#5c7c98', top='#a4c4dc'), weapon='sword', plinth=0.3); [k.crystal(s * 0.95, -0.9, 2.4, 0.45, UICE, 10, 0 if s > 0 else 180) for s in (-1, 1)]; k.lamp(0, 0, 11, '#b0e4ff')
@model
def ulr_lab(k):   # the Spark of Imagination: three engines on a round floor, their pipes, and one red button
    k.dais(9, 9, 0.5, p=USD, n=2, round_=18); ring(k, 4.0, 0.53, 0.14, UB); [k.box((0.3, 3.0, 0.06), (x * 0.5, y * 0.5, 0.5), rot=(0, 0, r - 90), paint=UC) for x, y, r in around(6, 4.0)]
    for x, y, r in around(3, 3.2, 0.52): k.cyl(1.0, 0.9, 2.0, (x, y, 0.5), n=8, paint=UB); k.cyl(0.7, 0.7, 1.4, (x, y, 2.5), n=10, paint=UC); k.cyl(0.9, 0.5, 0.5, (x, y, 3.9), n=8, paint=UBD); k.gear(x * 1.28, y * 1.28, 1.4, 0.7, 0.2, STEEL, rot=(90, 0, r + 90)); k.pipe([(x, y, 4.2), (x * 0.7, y * 0.7, 5.4), (0, 0, 5.4)], 0.2, BRASS, UBD)
    k.cyl(0.9, 0.9, 0.7, (0, 0, 4.9), n=8, paint=USD); k.box((0.9, 0.9, 1.1), (0, 0, 0.5), paint=US, taper=0.8); k.cyl(0.42, 0.42, 0.18, (0, 0, 1.6), n=12, paint=UBD); k.ball(0.34, (0, 0, 1.78), scale=(1, 1, 0.6), paint=G('#ff3020', 0.7), sub=2); k.lamp(0, 0, 12, '#80e8ff')
@model
def ulr_saronite(k):   # the Descent: the Old God's black blood risen through the titans' floor
    k.dais(7, 6, 0.3, p=USD); [k.crystal(x, y, h, r, p, l, q) for x, y, h, r, p, l, q in ((0, 1.2, 5.6, 1.0, SAR, 4, 90), (-1.6, 0.9, 4.0, 0.8, SAR, 16, 170), (1.7, 0.8, 4.2, 0.8, SAR, 16, 10), (0.6, 0.1, 2.6, 0.5, SARG, 14, 300), (-0.7, 0.0, 2.2, 0.45, SARG, 18, 230), (-3.0, 0.0, 2.0, 0.6, SAR, 26, 190), (3.0, -0.2, 1.8, 0.6, SAR, 26, 350))]; [k.box((0.18, 1.6, 0.05), (x, y, 0.31), rot=(0, 0, r), paint=SARG) for x, y, r in ((-1.4, -1.9, 30), (0.4, -2.3, -14), (1.9, -1.7, 50))]; k.lamp(0, 0, 10, '#a070ff')
@model
def ulr_prison(k):   # Yogg-Saron's: four chains of titan steel run from bronze rings to nothing they can hold any longer
    k.disc(4.4, (0, 0, 0.06), paint=G('#48d0a0', 0.4, '#1c6054'), n=24); ring(k, 4.6, 0.2, 0.3, USD)
    for i, (x, y, r) in enumerate(around(4, 4.6, 0.785)): k.box((1.3, 1.3, 3.4), (x, y, 0), rot=(0, 0, r), paint=US, taper=0.75); k.cyl(0.8, 0.8, 0.3, (x, y, 3.4), n=8, paint=UB); k.ball(0.35, (x, y, 4.0), paint=UG, sub=2); k.chain((x * 0.9, y * 0.9, 3.0), (x * 0.25, y * 0.25, 0.2), UB, 0.16)
    [horn(k, [(x, y, 0), (x * 1.3, y * 1.2, 2.0), (x * 0.9, y * 1.4, 3.6), (x * 0.4, y * 1.2, 4.0)], 0.5, FLESH, 7) for x, y in ((0.9, 0.7), (-1.0, 0.3), (0.1, -1.0))]; k.lamp(0, 0, 13, '#60e8b0')
# (XT's scrapyard: dark iron plates, bolted and mended with brown ones, from wall to wall)
reg('ulr', floor_scrap=lambda k: k.floor('plates', F('#4a4c54', 0.25), F('#34363e', 0.2)), floor2_scrap=lambda k: k.floor('plates', F('#5a4a40', 0.25), F('#34363e', 0.2)))
