# The raids of the old world, each after its own self: the Molten Core's black-violet rock split by lava and cut with the
# fire lords' runes; Blackwing Lair's great halls of brown stone, red dragon banners and rose-coloured eggs; Onyxia's cave
# of charred rock over lava. Each has its floor, walls (or rock) and light, what its rooms are furnished with, and its set
# pieces. Rooms' names are in scripts/wow-maps/raids/dungeons.txt.
from dungeonkit import *
from dg_halls import reg, F, buttress
from dg_outland import ring, around, at, horn

def seam(k, pts, w=0.16):   # lava run through rock
    k.tube(pts, [w * (1 if 0 < i < len(pts) - 1 else 0.4) for i in range(len(pts))], LAVA, n=5, flat=(1, 0.6))
def cracks(k, r0, r1, n, z=0.0, x=0, y=0, w=0.14):   # and across a floor
    if r0 < 0.3: k.fissure(r1, LAVA, z=z + 0.04, x=x, y=y); return
    for i in range(n):
        a = i / n * 6.28 + k.u(-0.2, 0.2); k.tube([(x + math.cos(a + k.u(-0.12, 0.12)) * d, y + math.sin(a + k.u(-0.12, 0.12)) * d, z + 0.04) for d in (r0, (r0 * 2 + r1) / 3, (r0 + r1 * 2) / 3, r1)], [w, w * 0.8, w * 0.6, 0.02], LAVA, n=4, flat=(1, 0.3))
def spire(k, x, y, h, r, p, lean=0, rot=0):   # a fang of rock
    m = k.mark(); k.cyl(r, r * 0.55, h * 0.55, (0, 0, 0), n=7, paint=p, jitter=0.16, rings=2); k.cyl(r * 0.6, 0.04, h * 0.5, (0, 0, h * 0.5), n=7, paint=p, jitter=0.08); k.group(m, (0, 0, 0), (lean, 0, 0)); k.group(m, (x, y, -0.1), (0, 0, rot))
def rune(k, s, p, kind=0, t=0.12):   # one of the seven fire lords' runes, drawn on the ground facing the door (X, Y as on a page)
    bar = lambda x0, y0, x1, y1, w=0.2: k.tube([(x0 * s, y0 * s, 0), (x1 * s, y1 * s, 0)], w * s * 0.7, p, n=4, spin=math.pi / 4, flat=(1, t / (w * s)))
    lines = ([(-0.8, 0.2, -0.7, 0.8), (-0.7, 0.75, 0.3, 0.9), (0.25, 0.9, 0.25, -0.5), (0.2, -0.2, 0.8, -0.25), (0.65, -0.95, 0.95, -0.65), (0.65, -0.65, 0.95, -0.95)],
             [(-0.5, 0.9, -0.5, -0.9), (-0.5, 0.8, 0.6, 0.5), (0.6, 0.5, 0.5, -0.2), (0.5, -0.2, -0.4, -0.1), (0.3, -0.6, 0.8, -0.9)],
             [(-0.8, 0.7, 0.8, 0.7), (0, 0.7, 0, -0.6), (-0.6, -0.1, -0.6, -0.8), (-0.6, -0.8, 0.7, -0.7), (0.7, -0.7, 0.7, -0.1)])[kind]
    for q in lines: bar(*q)

# ==== the Molten Core ====
MR = P('#2e2226', top='#5a4444', blotch=0.45, var='#3c2430', freq=0.7, dark=0.5); MRD = P('#1c1518', top='#3c2e30', blotch=0.35, dark=0.55); MRV = P('#3a2434', top='#62404e', blotch=0.4, dark=0.5); MRO = P('#4c2c22', top='#84503a', blotch=0.4, dark=0.5)
MI = P('#3a3a42', top='#74747e', up=0.4); MGO = P('#7a4a1c', top='#c8862c', up=0.45); ASH = P('#6a5a56', top='#9c8a82', soft=True, blotch=0.4)
reg('mc', rock_a=lambda k: (k.heap(MR, 2.4, 3.6), spire(k, 0.6, 0.4, 4.2, 1.0, MR), seam(k, [(-1.9, -1.9, 0.1), (-1.2, -1.95, 1.0), (-0.9, -1.6, 1.8), (-0.2, -1.3, 2.5)])),
    rock_b=lambda k: (k.heap(MRV, 2.3, 3.0, 6), seam(k, [(1.6, -2.0, 0.1), (0.9, -1.95, 0.9), (1.0, -1.6, 1.7)]), seam(k, [(0.9, -1.95, 0.9), (0.1, -1.9, 1.1)], 0.1)),
    rock_c=lambda k: (k.heap(MRO, 2.4, 3.0), k.tube([(-0.2, -1.2, 2.7), (0.0, -1.9, 2.0), (-0.1, -2.15, 1.0), (0.1, -2.4, 0.1)], [0.34, 0.3, 0.34, 0.5], LAVA, n=7), k.disc(0.9, (0.1, -2.5, 0.09), paint=LAVA2, n=10)),
    floor=lambda k: k.floor('plain', F('#3c2e2e', 0.3)), torch=lambda k: (k.cyl(0.55, 0.3, 0.8, n=7, paint=MRD, jitter=0.12), k.flame(0, 0, 0.75, 0.4, FIRE, FIRE2), k.lamp(0, 0, 6, '#ff6a28')),
    fang=lambda k: (spire(k, 0, 0, 2.6, 0.6, MRD, 6), spire(k, 0.8, 0.3, 1.5, 0.4, MR, 14, 40)), cracks=lambda k: cracks(k, 0.05, 1.7, 5), vent=lambda k: (k.rubble(8, 0.9, 1.15, MRD, (0.25, 0.45)), k.disc(0.9, (0, 0, 0.09), paint=LAVA, n=10), k.disc(0.45, (0.1, 0, 0.12), paint=LAVA2, n=8), k.lamp(0, 0, 5, '#ff5a18')),
    slag=lambda k: (k.rock(0.7, (0, 0, 0), paint=MRD, scale=(1.3, 1, 0.8)), k.rock(0.45, (0.8, 0.3, 0), paint=MR), seam(k, [(-0.7, -0.5, 0.1), (-0.1, -0.62, 0.4), (0.4, -0.5, 0.5)], 0.09)), ashes=lambda k: k.rock(0.9, (0, 0, 0), paint=ASH, scale=(1.5, 1.1, 0.3), sink=0.2),
    glyph=lambda k: rune(k, 1.0, LAVA2, 2), bones=lambda k: k.bones(7, 0.9, h=0.35))
@model
def mc_arch(k):   # the way in: two leaning fangs and a bridge of rock with lava falling through it
    for s in (-1, 1): spire(k, s * 3.6, 0.8, 6.6, 1.7, MR, 0, 30); k.tube([(s * 3.4, 0.8, 3.2), (s * 2.6, 0.8, 4.9), (s * 0.9, 0.8, 5.9), (0, 0.8, 6.0)], [1.3, 1.0, 0.8, 0.75], MRV, n=7); spire(k, s * 5.0, -0.8, 2.6, 0.8, MRD, 10, 90 * s)
    k.tube([(1.4, 0.2, 5.8), (1.5, -0.1, 4.0), (1.4, -0.1, 2.0), (1.6, -0.3, 0.1)], [0.3, 0.24, 0.3, 0.5], LAVA, n=7); k.disc(1.1, (1.7, -0.5, 0.1), paint=LAVA2, n=12); [seam(k, [(s * 4.0, -0.7, 0.4), (s * 3.6, -0.75, 1.8), (s * 3.9, -0.4, 3.2)]) for s in (-1, 1)]; k.lamp(1, -1, 10, '#ff6a28')
@model
def mc_rune(k):   # a fire lord's rune burning in the ground, ringed with fangs
    k.dais(7.4, 7.4, 0.25, p=MRD, round_=14); m = k.mark(); rune(k, 2.3, LAVA2); k.group(m, (0, 0, 0.3)); ring(k, 3.3, 0.28, 0.14, LAVA)
    for i, (x, y, r) in enumerate(around(7, 4.3, 0.45)): spire(k, x, y, 2.4 + (i % 3) * 0.9, 0.6, MR, -8, r + 90) if y > -2.6 else k.rock(0.5, (x, y, 0), paint=MRD)
    k.lamp(0, 0, 10, '#ff7a30')
@model
def mc_stones(k):   # Garr's: eight sworn stones standing round their lord's
    k.rock(1.7, (0, 0.6, 0), paint=MRD, scale=(1.4, 1, 1.0)); k.box((2.0, 1.5, 1.6), (0, 0.6, 0.9), paint=MR, jitter=0.14, taper=0.8); seam(k, [(-1.0, -0.3, 1.0), (-0.3, -0.35, 1.7), (0.5, -0.3, 1.4), (1.0, -0.2, 2.0)])
    for i, (x, y, r) in enumerate(around(8, 4.4, 0.2)):
        def stone(): k.box((1.0, 0.8, 1.6), paint=MRD, jitter=0.1, taper=0.9); k.box((0.9, 0.7, 0.8), (0.05, 0, 1.75), rot=(0, 6, 12), paint=MR, jitter=0.1); k.box((0.95, 0.75, 0.12), (0, 0, 1.62), paint=LAVA)
        at(k, x, y, r + 90, stone)
    cracks(k, 1.9, 3.8, 8); k.lamp(0, 0, 9, '#ff6a28')
@model
def mc_vent(k):   # Shazzrah's: a chimney the mountain breathes through
    for i, (x, y, r) in enumerate(around(9, 2.3)): spire(k, x, y, 2.0 + (i * 5 % 4) * 0.7 + (1.2 if y > 0.5 else 0), 0.85, (MR, MRO, MRD)[i % 3], 10, r + 90)
    k.disc(2.0, (0, 0, 0.35), paint=LAVA, n=14); k.disc(1.1, (0.2, 0.1, 0.4), paint=LAVA2, n=10); [k.flame(x, y, 0.4, s, FIRE, FIRE2) for x, y, s in ((-0.6, 0.3, 0.6), (0.5, -0.2, 0.8), (0.1, 0.8, 0.5))]; k.rubble(9, 3.2, 4.4, MRD); cracks(k, 3.0, 4.8, 6); k.lamp(0, 0, 12, '#ff6a20')
@model
def mc_den(k):   # Magmadar's: what's left of the last ones, heaped in the back of his cavern
    k.rock(2.4, (0, 2.0, 0), paint=MR, scale=(1.9, 1, 1.0)); [spire(k, s * 3.8, 1.6, 4.4 - (s > 0), 1.1, MRV, -6, 20 * s) for s in (-1, 1)]; k.bones(14, 1.9, -0.6, -0.6, 0.6); k.ribs(2.8, -0.8, 3.0, 1.5, rot=70); k.skull(-3.0, -1.0, 0, 2.6, p=P('#5a4a42', top='#8a7868'), rot=20, horns=True)
    k.tube([(-1.0, 1.1, 2.0), (-1.1, 0.4, 1.0), (-1.3, 0.1, 0.1)], [0.3, 0.26, 0.45], LAVA, n=7); k.disc(0.9, (-1.4, -0.1, 0.12), paint=LAVA2, n=10); [k.chain((s * 3.6, 1.0, 2.2), (s * 2.6, -1.8, 0.15), MI, 0.12, 0.2) for s in (-1, 1)]; k.lamp(-1, 0, 9, '#ff6a28')
@model
def mc_forge(k):   # Golemagg's: a crucible of the mountain's iron, tipped on its chains
    k.cyl(2.3, 2.5, 0.6, (0, 1.0, 0), n=10, paint=MRD, jitter=0.1); k.cyl(1.1, 1.9, 1.7, (0, 1.0, 0.8), n=12, paint=MI); k.cyl(1.95, 1.95, 0.25, (0, 1.0, 2.4), n=12, paint=MGO); k.disc(1.7, (0, 1.0, 2.67), paint=LAVA2, n=12)
    for s in (-1, 1): spire(k, s * 3.3, 1.4, 5.4, 1.0, MR, 0, 20 * s); k.chain((s * 3.2, 1.3, 4.6), (s * 1.8, 1.0, 2.5), MI, 0.13, 0.2); k.box((1.3, 0.6, 0.45), (s * 3.2, -1.6, 0.7), paint=MI, bevel=0.05); k.rock(0.6, (s * 3.2, -1.6, 0), paint=MRD, scale=(1, 1, 1))
    k.tube([(0, -0.9, 2.3), (0, -1.3, 1.4), (0, -1.4, 0.1)], [0.24, 0.2, 0.35], LAVA, n=7); k.box((1.0, 2.0, 0.14), (0, -2.4, 0), paint=LAVA); [k.box((0.25, 2.2, 0.3), (s * 0.62, -2.4, 0), paint=MI) for s in (-1, 1)]; k.lamp(0, -0.6, 11, '#ff7028')
@model
def mc_cache(k):   # the Cache of the Firelord, on the step his majordomo guards
    k.dais(6.4, 5.0, 0.7, 0, 0.8, MRD, 2); k.box((2.6, 1.6, 1.0), (0, 1.0, 0.7), paint=P('#3a1c16', top='#7a3a26', up=0.4), bevel=0.05); m = k.mark(); k.cyl(0.8, 0.8, 2.6, (-1.3, 0, 0), rot=(0, 90, 0), n=10, paint=P('#4a221a', top='#8a4228', up=0.4)); k.group(m, (0, 1.0, 1.7), (0, 0, 0))
    for x in (-1.0, 0, 1.0): k.cyl(0.86, 0.86, 0.26, (x - 0.13, 1.0, 1.7), rot=(0, 90, 0), n=10, paint=MGO); k.box((0.28, 1.72, 1.0), (x, 1.0, 0.72), paint=MGO)
    k.dia(0.62, 0, 0.1, 1.6, LAVA2, 0.2); [horn(k, [(s * 1.4, 1.0, 1.6), (s * 2.2, 0.9, 2.3), (s * 2.1, 0.7, 3.3)], 0.3, MRD) for s in (-1, 1)]; [k.brazier(s * 3.6, -0.6, MI) for s in (-1, 1)]; [spire(k, s * 3.0, 3.0, 4.2, 0.9, MR, 0, 0) for s in (-1, 1)]; m = k.mark(); rune(k, 1.2, LAVA2, 2); k.group(m, (0, -2.7, 0.08))
@model
def mc_ragnaros(k):   # where he rises: a vent of slag in the lava, runes burning on the wall behind
    for i, (x, y, r) in enumerate(around(10, 3.0)): k.rock(1.15, (x, y, 0), paint=(MRD, MR)[i % 2], scale=(1.3, 1.1, 0.7 + (i * 3 % 4) * 0.12))
    k.cyl(2.7, 1.7, 1.0, (0, 0, 0), n=12, paint=MRO, jitter=0.18, rings=2); k.disc(1.6, (0, 0, 1.03), paint=LAVA2, n=12); [k.tube([(math.cos(a) * 1.4, math.sin(a) * 1.4, 1.02), (math.cos(a) * 2.3, math.sin(a) * 2.3, 0.75), (math.cos(a) * 3.4, math.sin(a) * 3.4, 0.1)], [0.3, 0.26, 0.4], LAVA, n=6) for a in (0.7, 2.4, 3.9, 5.2)]
    for s in (-1, 1): spire(k, s * 4.2, 2.6, 6.0, 1.3, MRV, -6, 0); m = k.mark(); rune(k, 0.8, LAVA2, 0 if s < 0 else 2); k.group(m, (s * 4.1, 1.25, 2.4), (84, 0, 0))
    [k.flame(x, y, 1.05, q, FIRE, FIRE2) for x, y, q in ((0, 0.4, 0.8), (-0.7, -0.4, 0.55), (0.7, -0.3, 0.6))]; k.lamp(0, 0, 14, '#ff7020')

# ==== Blackwing Lair ====
BW = P('#5c4638', top='#8a7058', blotch=0.4, var='#483628', freq=0.7); BWD = P('#3a2c26', top='#5e4a3e', blotch=0.35); BWB = P('#33383e', top='#5c646c', blotch=0.3); BWI = P('#2c2a2c', top='#5a565a', up=0.4); BWR = P('#8a1c10', top='#c03a18', dark=0.6, blotch=0.35, var='#5a0e0a', freq=1.4); BWG = P('#7e5a24', top='#c89a44', up=0.4)
EGG = P('#a85a5a', top='#e8b09a', smooth=True, dark=0.55, blotch=0.4, var='#c07a70', freq=2.2); EGGS_ = P('#b4706a', top='#ecbaa6', smooth=True, dark=0.7); HOT = G('#ff5a20', 0.6); ORB_ = G('#b8f020', 0.7); VIAL = G('#ff6a30', 0.55); BLUEF = G('#a090ff', 0.8)
def egg(k, x, y, h, open_=False, lean=0, rot=0):   # rose-coloured, knobbed; the big ones split
    def f():
        k.ball(1, (0, 0, h * 0.48), scale=(h * 0.36, h * 0.36, h * 0.5), paint=EGG, sub=3)
        for i in range(12): a = i * 2.4; z = h * (0.15 + 0.7 * i / 12); r = h * 0.36 * math.sqrt(max(0, 1 - ((z - h * 0.48) / (h * 0.5)) ** 2)); k.ball(h * 0.13, (math.cos(a) * r * 0.76, math.sin(a) * r * 0.76, z), scale=(1, 1, 0.9), paint=EGG if i % 3 else EGGS_)
        if open_: k.box((h * 0.12, h * 0.1, h * 0.42), (0, -h * 0.34, h * 0.32), rot=(-6, 14, 0), paint=P('#ffb09a', dark=0.95), taper=0.3)
    m = k.mark(); f(); k.group(m, (x, y, -0.05), (lean, 0, rot))
def dragoncloth(k, x, y, h, w=1.6):   # the black flight's banner: a red dragon's face on a torn cloth
    k.box((w + 0.4, 0.14, 0.14), (x, y, h), paint=BWI); k.box((w, 0.08, h * 0.55), (x, y - 0.02, h * 0.45), paint=BWR); [k.cyl(w / 6, 0, 0.5 + 0.25 * (i % 2), (x - w / 3 + i * w / 3, y - 0.02, h * 0.46), rot=(180, 0, 0), n=4, paint=BWR) for i in range(3)]
    z = h * 0.72; [k.dia(w * 0.13, x + s * w * 0.18, y - 0.08, z, HOT, 0.05) for s in (-1, 1)]; [horn(k, [(x + s * w * 0.12, y - 0.1, z + 0.14), (x + s * w * 0.32, y - 0.1, z + 0.3), (x + s * w * 0.36, y - 0.1, z + 0.55)], 0.07, BWG, 4) for s in (-1, 1)]; k.box((w * 0.3, 0.06, 0.4), (x, y - 0.08, z - 0.65), paint=BWG, taper=1.5)
def pillar(k, x, y, h, s=1.0):   # their fat stepped columns, a band of diamonds round each
    k.box((1.9 * s, 1.9 * s, 0.7), (x, y, 0), paint=BWD); k.box((1.55 * s, 1.55 * s, h * 0.34), (x, y, 0.7), paint=BW, taper=0.9); k.box((1.2 * s, 1.2 * s, h * 0.5), (x, y, 0.7 + h * 0.3), paint=BW); k.box((1.6 * s, 1.6 * s, 0.35), (x, y, h * 0.62), paint=BWB); [k.dia(0.4 * s, x + i * 0.5 * s, y - 0.82 * s, h * 0.62 + 0.17, BWG, 0.06) for i in (-1, 0, 1)]; k.box((2.0 * s, 2.0 * s, 0.5), (x, y, h), paint=BWD)
hall = lambda k: (k.wall(BW, BWD, 3.6), k.box((4.02, 0.8, 0.4), (0, 0, 2.6), paint=BWB), [k.dia(0.3, x, -0.42, 2.8, BWG, 0.06) for x in (-1.5, -0.5, 0.5, 1.5)])
reg('bwl', wall_a=lambda k: (hall(k), buttress(k, BW, BWD, 3.4)), wall_b=lambda k: (hall(k), dragoncloth(k, 0, -0.5, 3.0)), wall_c=lambda k: (hall(k), buttress(k, BW, BWD, 3.4), k.box((1.5, 0.5, 1.9), (0, -0.3, 0), paint=BWD), k.box((1.0, 0.52, 1.3), (0, -0.34, 0.1), paint=HOT), [k.box((0.07, 0.6, 1.3), (x, -0.36, 0.1), paint=BWI) for x in (-0.3, 0, 0.3)]), low=lambda k: k.low(BW, BWB, 0.8),
    col=lambda k: pillar(k, 0, 0, 3.6, 0.85), torch=lambda k: (k.cyl(0.4, 0.25, 0.7, n=8, paint=BWI), k.cyl(0.3, 0.6, 0.4, (0, 0, 0.65), n=8, paint=BWI), [horn(k, [(x * 0.5, y * 0.5, 0.9), (x * 0.75, y * 0.75, 1.2), (x * 0.6, y * 0.6, 1.6)], 0.09, BWI, 4) for x, y, _ in around(4, 1.0, 0.78)], k.flame(0, 0, 0.95, 0.3, FIRE, FIRE2), k.lamp(0, 0, 6, '#ff8a40')),
    floor=lambda k: k.floor('slabs', F('#6c5442'), F('#4c3a2e')), floor2=lambda k: k.floor('diamond', F('#5e4a3c'), F('#3e3230')), floor3=lambda k: k.floor('runner', F('#5e4a3c', 0.1), F('#7a1e12', 0.12), F('#8a6830')),
    eggs=lambda k: (egg(k, 0, 0, 1.5), egg(k, 0.8, 0.35, 1.0, lean=8, rot=70), egg(k, -0.6, 0.5, 0.8, lean=10, rot=200)), bones=lambda k: (k.ribs(0, 0.2, 2.0, 0.9, rot=80), k.skull(1.5, -0.1, 0, 1.4, rot=60, horns=True)), device=lambda k: (k.cyl(0.55, 0.55, 0.35, n=8, paint=BWI), k.cyl(0.4, 0.4, 1.2, (0, 0, 0.35), n=8, paint=BW), k.cyl(0.55, 0.5, 0.35, (0, 0, 1.5), n=8, paint=BWD), k.box((0.2, 0.1, 0.2), (0, -0.52, 0.08), paint=HOT)),
    vials=lambda k: (k.table(0, 0, 2.2, 1.0, WOOD_D), [k.tank(-0.7 + i * 0.45, 0.1 * (i % 2), 0.75, 0.15, BWI, (VIAL, G('#80e040', 0.5), VIAL, VIOLET)[i], z=0.86) for i in range(4)]), kettle=lambda k: k.cauldron(0, 0, 0.8, VIAL, BWI), rack=lambda k: k.rack(0, 0, WOOD_D), rubble=lambda k: k.rubble(5, 0.1, 0.9, BWB, (0.2, 0.42)))
@model
def bwl_orb(k):   # the Orb of Domination on its clawed stand, over the hatching floor
    k.dais(6.6, 5.4, 0.9, 0, 0.6, BWB, 2); k.cyl(0.5, 0.28, 0.9, (0, 0.6, 0.9), n=8, paint=BWG); [k.tube([(math.cos(a) * 0.25, 0.6 + math.sin(a) * 0.25, 1.5), (math.cos(a) * 0.95, 0.6 + math.sin(a) * 0.95, 2.0), (math.cos(a) * 0.8, 0.6 + math.sin(a) * 0.8, 2.9)], [0.16, 0.14, 0.04], BWG, n=5) for a in (0.5, 2.6, 4.7)]
    k.ball(0.78, (0, 0.6, 2.45), paint=ORB_, sub=2); [(k.cyl(0.35, 0.55, 0.9, (s * 2.7, -1.0, 0.45), n=8, paint=BWI), k.flame(s * 2.7, -1.0, 1.3, 0.28, BLUEF, FROST)) for s in (-1, 1)]; egg(k, -4.2, 0.8, 2.6, True, rot=24); egg(k, 4.3, 1.2, 2.0, rot=-30); egg(k, 3.6, -1.4, 1.2); k.lamp(0, 0, 10, '#c8f060')
@model
def bwl_chains(k):   # Vaelastrasz's: a black dragon's likeness on its plinth, the seat below it, and the chains
    k.box((5.4, 2.0, 2.0), (0, 2.6, 0), paint=BW); k.box((5.7, 2.2, 0.4), (0, 2.6, 2.0), paint=BWB); [k.dia(0.4, x, 1.5, 2.2, BWG, 0.06) for x in (-2, -1, 0, 1, 2)]; ST = P('#7a5a34', top='#c09858', blotch=0.3)
    k.tube([(0, 3.0, 2.4), (0, 2.9, 3.4), (0, 2.5, 4.3), (0, 1.8, 4.7), (0, 1.0, 4.4)], [0.8, 0.75, 0.5, 0.48, 0.2], ST, n=8); [horn(k, [(s * 0.25, 2.1, 4.9), (s * 0.6, 2.6, 5.5), (s * 0.5, 3.0, 6.0)], 0.18, ST) for s in (-1, 1)]; [k.tube([(s * 0.5, 2.9, 3.4), (s * 1.5, 3.0, 4.6), (s * 2.4, 2.9, 3.6), (s * 2.5, 2.7, 2.5)], [0.3, 0.24, 0.2, 0.1], ST, n=6) for s in (-1, 1)]; [k.box((1.5, 0.14, 1.6), (s * 1.6, 3.0, 2.5), rot=(0, s * 12, 0), paint=ST) for s in (-1, 1)]
    k.throne(0, 0.8, BWD, BWG, BWR, 1.2, 2.6); [(k.cyl(0.35, 0.3, 0.8, (s * 3.8, -1.4, 0), n=8, paint=BWI), k.chain((s * 3.8, -1.4, 0.7), (s * 1.4, -2.4, 0.12), BWI, 0.13, 0.15)) for s in (-1, 1)]; [k.brazier(s * 3.6, 1.4, BWI) for s in (-1, 1)]
@model
def bwl_device(k):   # the Suppression Room's: one of the great devices, its pipes and steam cocks
    k.cyl(1.9, 1.9, 0.6, (0, 0.6, 0), n=8, paint=BWI); k.cyl(1.3, 1.2, 3.2, (0, 0.6, 0.6), n=10, paint=BW, rings=3); k.cyl(1.9, 1.7, 0.7, (0, 0.6, 3.6), n=8, paint=BWD); k.cyl(1.0, 0.8, 0.25, (0, 0.6, 4.3), n=8, paint=HOT); [k.box((0.55, 0.3, 0.55), (math.cos(a) * 1.75, 0.6 + math.sin(a) * 1.75, 0.1), rot=(0, 0, math.degrees(a) + 90), paint=HOT) for a in (-1.57, 0.2, 2.9)]
    for s in (-1, 1): k.pipe([(s * 1.0, 0.6, 2.6), (s * 2.6, 0.6, 2.6), (s * 3.4, 0.6, 1.8), (s * 3.4, 0.6, 0.1)], 0.26, BWI, BWG); k.gear(s * 2.6, 0.2, 2.6, 0.55, 0.16, BWG, (90, 0, 0), 8)
    egg(k, -3.0, -1.6, 1.4); egg(k, 3.2, -1.6, 1.1, lean=8); k.box((2.8, 1.6, 0.12), (0, -1.7, 0), paint=STRAW, jitter=0.1); k.lamp(0, -1, 9, '#ff7a38')
@model
def bwl_vats(k):   # the technicians': glass drums of red brew in a cradle, a bench of powder beside
    k.box((7.0, 2.4, 0.4), (0, 1.0, 0), paint=BWI); [k.tank(x, 1.0, 3.0, 0.72, BWI, VIAL, BWG, 0.4) for x in (-2.5, -0.85, 0.85, 2.5)]; k.pipe([(-2.5, 1.0, 3.5), (-2.5, 1.0, 4.0), (2.5, 1.0, 4.0), (2.5, 1.0, 3.5)], 0.18, BWI, BWG)
    k.table(-2.6, -1.6, 2.4, 1.1, WOOD_D); [k.ball(0.22, (-3.3 + i * 0.5, -1.6, 1.05), paint=BWI) for i in range(3)]; [k.barrel(2.4 + i, -1.4 - 0.3 * i, WOOD_D) for i in range(2)]; k.crate(0.4, -1.8, 0.8); k.lamp(0, 0, 9, '#ff5a30')
@model
def bwl_table(k):   # the Crimson Laboratories: a cauldron on its gallows over the coals, a rack with a drake on it
    [k.box((0.4, 0.4, 4.4), (s * 1.9, 1.2, 0), paint=BWI) for s in (-1, 1)]; k.box((4.4, 0.45, 0.45), (0, 1.2, 4.3), paint=BWI); [k.chain((s * 0.8, 1.2, 4.3), (s * 0.8, 1.2, 2.2), BWI) for s in (-1, 1)]; k.cauldron(0, 1.2, 1.25, VIAL, BWI, fire=False, z=0.7); k.disc(1.2, (0, 1.2, 0.1), paint=LAVA, n=10); k.rubble(8, 1.1, 1.3, BWD, (0.2, 0.35), 0, 1.2)
    k.box((4.6, 1.8, 0.9), (0, -1.9, 0), paint=BWD); k.box((4.8, 2.0, 0.16), (0, -1.9, 0.9), paint=BW); D_ = P('#1c4a34', top='#3e8a5a'); k.tube([(-1.9, -1.9, 1.2), (-0.8, -1.9, 1.4), (0.6, -1.9, 1.35), (1.6, -1.8, 1.25), (2.4, -1.5, 1.2)], [0.18, 0.42, 0.42, 0.22, 0.05], D_, n=8); k.box((0.6, 0.4, 0.34), (-2.2, -1.9, 1.06), paint=D_, taper=0.8); [k.box((0.1, 1.9, 0.1), (x, -1.9, 1.7), paint=BWI) for x in (-0.9, 0.7)]
    k.shelf(-4.2, 1.6, 2.0, 2.8); k.table(4.2, 0.6, 1.8, 1.0, WOOD_D, rot=90); [k.tank(4.2, 0.0 + i * 0.5, 0.7, 0.16, BWI, (VIAL, VIOLET, G('#80e040', 0.5))[i], z=0.86) for i in range(3)]; k.lamp(0, 0, 9, '#ff6030')
@model
def bwl_pen(k):   # Chromaggus's gate: a portcullis of black spikes, the lever by it
    [pillar(k, s * 3.2, 1.6, 4.6) for s in (-1, 1)]; k.box((6.0, 1.2, 0.9), (0, 1.6, 4.3), paint=BWD); [k.dia(0.5, x, 0.95, 4.75, BWG, 0.08) for x in (-1.8, -0.6, 0.6, 1.8)]; [k.box((0.5, 0.3, 2.7), (x, 1.6, 1.6), paint=BWI) for x in (-1.9, -1.15, -0.4, 0.35, 1.1, 1.85)]; [k.cyl(0.32, 0, 0.7, (x, 1.6, 1.62), rot=(180, 0, 0), n=4, paint=BWI) for x in (-1.9, -1.15, -0.4, 0.35, 1.1, 1.85)]; [k.box((5.0, 0.4, 0.3), (0, 1.5, z), paint=BWI) for z in (2.0, 3.4)]
    k.box((0.7, 0.7, 0.6), (4.8, -0.8, 0), paint=BWD); k.box((0.12, 0.12, 1.3), (4.8, -0.8, 0.5), rot=(24, 0, 0), paint=BWI); k.ball(0.17, (4.8, -1.35, 1.72), paint=BWG); k.bones(9, 1.1, -3.4, -1.2, 0.35); k.ribs(0.4, -1.4, 2.2, 1.0, rot=70)
@model
def bwl_throne(k):   # Nefarian's: a seat of black stone, wings spread over it, the bones of his kin before it
    k.dais(8.4, 5.6, 1.4, 0, 1.6, BWB, 3); k.throne(0, 2.2, BWI, BWG, BWR, 1.7, 5.0, z=1.4); [pillar(k, s * 4.6, 3.2, 5.6) for s in (-1, 1)]
    for s in (-1, 1): k.tube([(s * 1.0, 3.2, 3.4), (s * 2.0, 3.3, 6.4), (s * 3.9, 3.2, 5.2)], [0.26, 0.2, 0.06], BWI, n=6); [k.tube([(s * 2.0, 3.3, 6.3), (s * (2.2 + i * 0.6), 3.25, 4.3 - i * 0.1), (s * (1.9 + i * 0.85), 3.2, 2.6 + i * 0.5)], [0.15, 0.1, 0.03], BWI, n=5) for i in range(3)]; k.brazier(s * 3.2, -0.6, BWI, z=0.5)
    dragoncloth(k, 0, 1.95, 4.6, 1.3); k.ribs(-2.6, -2.7, 3.0, 1.3, rot=80); k.skull(2.7, -2.4, 0, 2.2, rot=-20, horns=True); k.rubble(8, 3.6, 5.0, BWB, y=-1)

# ==== Onyxia's Lair ====
OR = P('#4a3a30', top='#7c6450', blotch=0.45, var='#3a2a26', freq=0.7, dark=0.5); ORD = P('#2a2220', top='#4c3e38', blotch=0.35, dark=0.55); ORB = P('#5a4a3a', top='#94785a', blotch=0.4, dark=0.5); DBONE = P('#a89a80', top='#dccfae', smooth=True, dark=0.55); OEGG = P('#3c2a4a', top='#8a6aa0', smooth=True, dark=0.5, blotch=0.4, var='#5a3a5a', freq=2)
def oegg(k, x, y, h, lean=0, rot=0): m = k.mark(); k.ball(1, (0, 0, h * 0.46), scale=(h * 0.36, h * 0.36, h * 0.5), paint=OEGG, sub=2); [k.ball(h * 0.06, (math.cos(a) * h * 0.33, math.sin(a) * h * 0.33, h * (0.3 + 0.05 * i)), paint=P('#6a4a80')) for i, a in enumerate((4.2, 5.0, 5.7, 0.6, 2.0))]; k.group(m, (x, y, -0.05), (lean, 0, rot))
reg('ony', rock_a=lambda k: (k.heap(OR, 2.4, 3.4), spire(k, 0.5, 0.4, 4.0, 1.0, OR)), rock_b=lambda k: (k.heap(ORB, 2.3, 2.8, 6), spire(k, 1.3, -1.5, 1.8, 0.5, OR)), rock_c=lambda k: (k.heap(ORD, 2.4, 3.0), seam(k, [(-1.5, -2.0, 0.1), (-0.7, -1.95, 0.8), (-0.8, -1.6, 1.6)], 0.13)),
    floor=lambda k: k.floor('plain', F('#5a483a', 0.3)), torch=lambda k: (k.cyl(0.5, 0.3, 0.7, n=7, paint=ORD, jitter=0.12), k.flame(0, 0, 0.65, 0.36, FIRE, FIRE2), k.lamp(0, 0, 6, '#ff8a40')),
    stalag=lambda k: (spire(k, 0, 0, 2.2, 0.55, OR), spire(k, 0.75, 0.25, 1.2, 0.36, ORB, 8)), cracks=lambda k: cracks(k, 0.05, 1.7, 5), eggs=lambda k: (oegg(k, 0, 0, 1.3), oegg(k, 0.75, 0.3, 0.9, 10, 60), oegg(k, -0.65, 0.35, 0.8, 12, 210), k.rubble(4, 0.8, 1.2, ORD, (0.15, 0.3))), bones=lambda k: k.bones(7, 0.9, h=0.35, p=DBONE), ribs=lambda k: k.ribs(0, 0, 2.6, 1.3, DBONE, rot=75), charred=lambda k: (k.box((0.5, 0.35, 0.8), (0, 0, 0), rot=(0, 24, 30), paint=ORD), k.ball(0.2, (0.5, -0.2, 0.2), paint=BWI), k.box((0.12, 0.06, 1.2), (-0.4, 0.1, 0), rot=(0, -30, 0), paint=BWI)))
@model
def ony_gate(k):   # the warders' tunnel: two carved fangs of rock hung with old banners
    for s in (-1, 1): spire(k, s * 3.0, 0.8, 6.0, 1.4, OR, 0, 20 * s); k.tube([(s * 2.8, 0.8, 3.4), (s * 1.9, 0.8, 4.9), (0, 0.8, 5.4)], [0.9, 0.7, 0.6], ORB, n=7); dragoncloth(k, s * 3.0, -0.5, 3.2, 1.2); k.brazier(s * 1.6, -1.4, BWI)
    k.skull(0, 0.4, 4.9, 2.2, DBONE, horns=True)
@model
def ony_bones(k):   # a dragon that came courting: skull, ribs and all
    k.skull(-3.4, -0.6, 0, 4.2, DBONE, rot=-24, horns=True); k.ribs(1.0, 0.4, 5.2, 2.6, DBONE, 8, rot=78, r=0.2); k.tube([(-2.6, 0.2, 0.7), (-1.9, 0.5, 1.4), (-1.0, 0.3, 2.3)], [0.26, 0.3, 0.32], DBONE, n=6); k.tube([(3.4, 0.9, 1.9), (4.6, 1.2, 0.7), (5.6, 0.6, 0.2), (6.0, -0.6, 0.1)], [0.26, 0.2, 0.14, 0.04], DBONE, n=6)
    [k.bone(x, y, 1.6, 0.11, p=DBONE) for x, y in ((-1.2, -2.0), (1.2, -2.2), (3.2, -1.6))]; k.rubble(8, 3.6, 5.2, ORD); [spire(k, x, 2.4, h, 0.7, OR) for x, h in ((-2.4, 2.6), (0.4, 3.6), (3.0, 2.2))]
@model
def ony_nest(k):   # the broodmother's nest: a bowl of slag and bone round her clutch, lava showing through
    for i, (x, y, r) in enumerate(around(12, 3.7)): k.rock(0.95, (x, y, 0), paint=(ORD, OR, ORB)[i % 3], scale=(1.3, 1, 0.7 if y < -1 else 1.0))
    k.cyl(3.4, 3.0, 0.2, (0, 0, 0), n=14, paint=ORD); cracks(k, 0.3, 3.2, 8, 0.22); [oegg(k, x, y, h, l, r) for x, y, h, l, r in ((0, 0.6, 2.2, 0, 0), (-1.5, 0.2, 1.7, 8, 100), (1.5, 0.4, 1.8, 6, 250), (-0.7, -1.2, 1.4, 6, 20), (0.9, -1.1, 1.5, 8, 300), (-2.2, -1.0, 1.1, 10, 80), (2.3, -0.9, 1.0, 8, 200), (0, 2.1, 1.6, -6, 0))]
    [spire(k, x, y, h, 0.9, OR, -8, 0) for x, y, h in ((-3.6, 2.8, 4.4), (3.7, 2.6, 5.0), (0.2, 3.9, 3.4))]; k.ribs(4.4, -2.2, 2.2, 1.1, DBONE, rot=40); k.lamp(0, 0, 10, '#ff7a38')
