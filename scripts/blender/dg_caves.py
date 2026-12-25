# The dungeons in the rock and the thorns: Ragefire Cavern, the Wailing Caves, the Dead Mines, Razorfen Krall and Barrow,
# Maraudan, Zul'Farrag and Uldamon, each after its Classic WoW self. Rooms' names are in scripts/wow-maps/dungeons.txt.
from dungeonkit import *

# ==== Ragefire Cavern: black basalt split by lava, and the Searing Blade's altars in it ====
BAS = P('#3e2a22', top='#6e4a38', blotch=0.45, var='#5a2a18', freq=0.8); BAS_D = P('#2a1c17', top='#4a3228', blotch=0.4); ORC = P('#5a3a24', top='#7a5434', var='#3e2618'); HIDE = P('#6a4a30', top='#927050', blotch=0.4, freq=2, soft=True)
def cracks(k, r0, r1, n, z=0.0):
    if r0 < 0.3: k.fissure(r1, LAVA, z=z + 0.04); return
    for i in range(n):
        a = i / n * 6.28 + k.u(-0.2, 0.2); q = [(math.cos(a + k.u(-0.12, 0.12)) * d, math.sin(a + k.u(-0.12, 0.12)) * d, z + 0.04) for d in (r0, (r0 * 2 + r1) / 3, (r0 + r1 * 2) / 3, r1)]; k.tube(q, [0.16, 0.13, 0.1, 0.02], LAVA, n=4, flat=(1, 0.3))
@model
def rfc_rock_a(k):
    k.heap(BAS, 2.4, 3.2)
    for s in (-1, 0.3, 1): k.tube([(s * 1.0, -2.6, 0.1), (s * 1.2 + 0.3, -2.4, 0.9), (s * 0.8, -2.0, 1.7)], [0.12, 0.1, 0.02], LAVA, n=4)
@model
def rfc_rock_b(k):
    k.heap(BAS, 2.2, 2.4, 4)
    for x, y, h in ((-0.6, 0.2, 3.8), (0.9, -0.3, 3.0), (0.2, 0.9, 4.4)): k.cyl(0.75, 0.08, h, (x, y, 0), n=7, paint=BAS, jitter=0.2, rings=3)
@model
def rfc_spikes(k):  # fangs of rock, leaning in
    for i in range(6): a = i * 1.05 + 0.3; c, s = math.cos(a), math.sin(a); h = k.u(1.4, 3.6) * (1.25 if i in (1, 2) else 0.8); k.tube([(c * 1.5, s * 1.2, -0.2), (c * 1.45, s * 1.15, h * 0.45), (c * 0.8, s * 0.7, h)], [0.55, 0.36, 0.02], BAS, n=6)
    k.rubble(6, 1.0, 1.9, BAS_D, (0.25, 0.5))
@model
def rfc_vent(k):
    k.rubble(8, 1.0, 1.3, BAS_D, (0.25, 0.45)); k.disc(1.0, (0, 0, 0.09), paint=LAVA, n=10); k.disc(0.5, (0.1, 0, 0.12), paint=LAVA2, n=8); k.lamp(0, 0, 5, '#ff5a18')
@model
def rfc_cracks(k):  # a seam opened in the floor, the melt showing down it
    q=[(-1.9,-0.5),(-1.2,0.1),(-0.7,-0.15),(0.0,0.35),(0.5,0.1),(1.2,0.6),(1.9,0.45)];w=[0.02,0.1,0.14,0.2,0.15,0.1,0.02]
    for z,g,p in ((-0.03,2.4,BAS),(0.09,1.0,LAVA)): k.tube([(x,y,z) for x,y in q],[v*g+0.01 for v in w],p,n=4,flat=(1,0.2))
@model
def rfc_torch(k):
    for i in range(3): a = i / 3 * 6.28; k.tube([(math.cos(a) * 0.45, math.sin(a) * 0.45, 0), (0, 0, 0.9), (math.cos(a + 3) * 0.28, math.sin(a + 3) * 0.28, 1.45)], 0.06, ORC, n=4)
    k.cyl(0.2, 0.42, 0.3, (0, 0, 1.25), n=7, paint=IRON); k.lamp(0, 0, 6, '#ff7a28')
@model
def rfc_tent(k):
    k.cyl(1.7, 0.15, 2.3, n=6, paint=HIDE, rings=3, jitter=0.08)
    for i in range(6): a = i / 6 * 6.28; k.tube([(math.cos(a) * 1.75, math.sin(a) * 1.75, 0), (math.cos(a + 3.3) * 0.25, math.sin(a + 3.3) * 0.25, 2.8)], 0.06, ORC, n=4)
    k.box((0.9, 0.5, 1.2), (0, -1.45, 0), paint=BLACK, taper=0.5)
@model
def rfc_gate(k):  # the way down from Orgrimmar
    for s in (-1, 1):
        k.box((2.0, 2.0, 5.2), (s * 3.9, 0, 0), paint=ORC, taper=0.72); k.box((2.3, 2.3, 0.6), (s * 3.9, 0, 1.4), paint=IRON); k.box((1.8, 1.8, 0.4), (s * 3.9, 0, 4.2), paint=IRON)
        for i in range(4): a = i * 1.57 + 0.78; k.tube([(s * 3.9 + math.cos(a) * 0.7, math.sin(a) * 0.7, 5.0), (s * 3.9 + math.cos(a) * 1.4, math.sin(a) * 1.4, 5.7), (s * 3.9 + math.cos(a) * 1.2, math.sin(a) * 1.2, 6.8)], [0.2, 0.16, 0.01], BONE, n=5)
        k.box((1.3, 0.08, 2.4), (s * 3.9, -1.12, 1.9), rot=(-6, 0, 0), paint=RED); k.dia(0.6, s * 3.9, -1.2, 3.2, BLACK, 0.1); k.brazier(s * 5.6, -1.6, reach=6)
    k.box((7.4, 0.9, 0.8), (0, 0, 4.4), paint=ORC); k.box((6.6, 0.7, 0.4), (0, 0, 5.2), paint=IRON); k.skull(0, -0.5, 4.3, 3.0, horns=True)
    for x in range(-2, 3): k.cyl(0.2, 0.0, 1.2, (x * 1.1, -0.1, 4.4), rot=(180, 0, 0), n=5, paint=IRON)
    k.heap(BAS, 0.1, 0.1, 0); k.rubble(9, 6, 7.4, BAS, (0.6, 1.2)); k.rock(3.4, (0, 3.2, 0), paint=BAS, scale=(1.5, 0.7, 0.9), sub=2)
@model
def rfc_warren(k):  # the troggs' heap and burrow
    k.rock(3.2, (0, 1.6, 0), paint=BAS, scale=(1.4, 0.9, 0.95), sub=2, rough=0.4); k.ball(1.4, (0, -1.25, 0.4), scale=(1, 0.5, 1.1), paint=BLACK)
    for s in (-1, 1): k.tube([(s * 1.6, -1.7, 0), (s * 1.5, -1.9, 1.5), (s * 0.4, -1.8, 2.3)], [0.28, 0.22, 0.1], BONE, n=6)
    k.bones(12, 1.6, 3.6, -2.0, 0.6); k.bones(8, 1.2, -3.8, -1.6, 0.4); k.skull(-3.4, -3.2, 0, 1.6, horns=True); k.flame(-1.0, -4.0, 0.1, 0.4, FIRE, FIRE2); k.rubble(6, 0.6, 0.7, BAS, (0.18, 0.26), -1.0, -4.0); k.lamp(-1, -4, 7)
@model
def rfc_hoard(k):
    k.rubble(9, 3.0, 4.2, BAS, (0.6, 1.2)); cracks(k, 0.6, 3.0, 6); k.chest(0, 0.4, ORC, IRON, open_=True, s=1.5); k.bones(6, 0.9, 1.8, 0.6, 0.3); k.crate(-1.8, 0.8, 0.9, rot=14); k.barrel(-2.4, -0.6); k.pike(1.9, -1.4); k.pike(-1.2, -1.9); k.lamp(0, 0, 6, '#ff6a20')
@model
def rfc_chief(k):  # Oggleflint's: a seat hacked from the rock over a pit of coals
    k.rock(2.4, (0, 4.2, 0), paint=BAS, scale=(1.6, 0.7, 1.1), sub=2); k.box((2.2, 1.6, 1.0), (0, 1.0, 0), paint=BAS_D, jitter=0.12); k.box((2.0, 0.6, 2.6), (0, 1.9, 0.4), paint=BAS_D, taper=0.7, jitter=0.12)
    for s in (-1, 1): k.tube([(s * 1.1, 1.6, 0.2), (s * 1.9, 1.4, 2.0), (s * 1.3, 1.1, 3.6)], [0.25, 0.2, 0.02], BONE, n=6); k.pike(s * 2.6, -0.4, 2.4); k.skull(s * 0.85, 0.4, 0.95, 0.8)
    k.rubble(10, 1.4, 1.6, BAS_D, (0.25, 0.4), 0, -2.8); k.disc(1.3, (0, -2.8, 0.1), paint=LAVA); k.flame(0, -2.8, 0.1, 0.55, FIRE, FIRE2); k.lamp(0, -2.8, 8, '#ff6a20'); k.bones(7, 1.0, 3.0, -2.2, 0.35)
def blade(k, x, y, h, rot=0, lean=0):
    m = k.mark(); k.box((0.42, 0.12, h * 0.7), (0, 0, 0), paint=IRON, taper=0.9); k.box((0.2, 0.14, h * 0.66), (0, 0, 0.05), paint=LAVA); k.box((1.1, 0.24, 0.18), (0, 0, h * 0.7), paint=GOLD); k.cyl(0.09, 0.09, h * 0.24, (0, 0, h * 0.72), n=6, paint=ORC); k.ball(0.14, (0, 0, h * 0.98), paint=GOLD); k.group(m, (x, y, 0), (lean, 0, rot))
@model
def rfc_summon(k):  # the Searing Blade's altar
    k.dais(6.4, 6.4, 0.8, p=BAS_D, n=2, round_=10); cracks(k, 0.9, 2.9, 7, 0.8); k.disc(0.9, (0, 0, 0.85), paint=LAVA2)
    for i in range(5): a = i / 5 * 6.28 + 1.57; m = k.mark(); blade(k, 0, 0, 3.6); k.group(m, (math.cos(a) * 4.4, math.sin(a) * 4.4, 0), (0, 0, math.degrees(a) - 90))
    k.box((1.9, 1.0, 1.0), (0, 1.6, 0.8), paint=BAS); k.skull(0, 1.4, 1.8, 1.3, horns=True, eyes=LAVA2); k.candles(-1.5, 1.5, 0.6, lamp=False, z=0.8); k.candles(1.5, 1.5, 0.6, lamp=False, z=0.8); k.lamp(0, 0, 9, '#ff5a18')
@model
def rfc_circle(k):  # Jergosh's: a summoning ring round a cauldron
    for r in (3.6, 2.6): k.tube([(math.cos(i / 24 * 6.28) * r, math.sin(i / 24 * 6.28) * r, 0.05) for i in range(25)], 0.08, VIOLET, n=3)
    for i in range(6): a = i / 6 * 6.28; b = a + 2.094; k.tube([(math.cos(a) * 2.6, math.sin(a) * 2.6, 0.05), (math.cos(b) * 2.6, math.sin(b) * 2.6, 0.05)], 0.06, VIOLET, n=3)
    k.cauldron(0, 0, 1.3, VIOLET)
    for i in range(6): a = i / 6 * 6.28 + 0.52; X, Y = math.cos(a) * 4.4, math.sin(a) * 4.4; k.box((0.8, 0.8, 1.6), (X, Y, 0), paint=BAS, taper=0.6, jitter=0.1); k.skull(X, Y, 1.55, 0.9, rot=math.degrees(a) + 90 + 180, eyes=VIOLET)
    k.lamp(0, 0, 8, '#a050ff')

# ==== The Wailing Caves: green water, ferns and serpents, and a druid who won't wake ====
MOSS = P('#4e4232', top='#786a4a', blotch=0.4, var='#48552e', freq=0.7); LIME = P('#5e5440', top='#8a7c60', blotch=0.35, var='#4a5a38', freq=0.7); LEAF = P('#1e5a3c', top='#46a068', smooth=True, soft=True); LEAF2 = P('#2a6a52', top='#5ab88c', smooth=True, soft=True); JADE = P('#1e6a5a', top='#3aa088', dark=0.9, blotch=0.15); FANG = P('#3a5a4a', top='#6a8a6a', blotch=0.3, var='#5a5a3a'); SPRING = G('#2a9a80', 0.35)
@model
def wc_rock_a(k): k.heap(MOSS, 2.4, 3.2); k.vines(7, 1.4, 1.9, 2.0, LEAF); k.fern(0.8, -2.3, 0.9, LEAF)
@model
def wc_rock_b(k):
    k.heap(LIME, 2.2, 2.2, 5); k.tube([(0.2, 0.3, 0), (0.1, 0.2, 1.8), (0.3, 0.3, 4.2)], [1.4, 0.8, 0.05], LIME, n=9); k.vines(5, 0.9, 1.1, 3.6, LEAF, 0.3, 0.3); k.fern(-1.6, -1.6, 1.0, LEAF2)
@model
def wc_fern(k): k.fern(0, 0, 2.3, LEAF, 9); k.fern(1.5, 0.8, 1.3, LEAF2)
@model
def wc_shrooms(k):  # small ones, white and red
    PALE = P('#c8bc9c', top='#f0e8d0', smooth=True); REDC = P('#8a2a1c', top='#c04a30', smooth=True)
    for x, y, h, r, c in ((0, 0, 0.9, 0.42, REDC), (0.7, 0.3, 0.55, 0.28, PALE), (-0.5, -0.4, 0.45, 0.24, PALE), (0.25, -0.6, 0.35, 0.18, REDC), (-0.7, 0.35, 0.6, 0.26, REDC)): k.shroom(x, y, h, r, c, spots=PALE if c is REDC else None)
@model
def wc_drip(k):
    for x, y, h in ((0, 0, 1.6), (0.7, 0.3, 0.9), (-0.5, 0.5, 1.1)): k.cyl(0.42, 0.05, h, (x, y, 0), n=8, paint=LIME, rings=3, jitter=0.08)
    k.disc(1.2, (0.3, -0.5, 0.05), paint=JADE)
@model
def wc_torch(k):
    k.tube([(0, 0, 0), (0.12, 0, 0.7), (0, 0, 1.4)], [0.12, 0.09, 0.13], FANG, n=6); k.cyl(0.18, 0.36, 0.25, (0, 0, 1.3), n=8, paint=FANG)
    for i in range(4): a = i * 1.57; k.tube([(math.cos(a) * 0.3, math.sin(a) * 0.3, 1.4), (math.cos(a) * 0.5, math.sin(a) * 0.5, 1.7), (math.cos(a) * 0.38, math.sin(a) * 0.38, 2.0)], [0.07, 0.05, 0.005], BONE, n=4)
    k.lamp(0, 0, 6, '#60e0a0')
def serpent(k, x, y, s, p, rot=0, eyes=FEL):
    m = k.mark(); L = [(math.cos(t * 1.1) * (1.5 - t * 0.07), math.sin(t * 1.1) * (1.5 - t * 0.07), 0.45 + t * 0.09) for t in range(11)]; k.tube(L, [0.05, 0.25, 0.4, 0.46, 0.5, 0.5, 0.5, 0.5, 0.48, 0.46, 0.44], p, n=9)
    e = L[-1]; k.tube([e, (0.3, 0.7, 2.4), (0.0, 0.5, 3.6), (0, -0.3, 4.3), (0, -0.9, 4.2)], [0.44, 0.44, 0.42, 0.4, 0.34], p, n=9)
    for q in (-1, 1): k.tube([(q * 0.3, 0.5, 2.7), (q * 1.15, 0.45, 3.4), (q * 0.3, 0.1, 4.3)], [0.05, 0.35, 0.05], p, n=5, flat=(0.35, 1.4)); k.ball(0.11, (q * 0.26, -0.95, 4.45), paint=eyes); k.tube([(q * 0.16, -1.45, 4.05), (q * 0.15, -1.5, 3.5)], [0.08, 0.005], BONE, n=5)
    k.ball(0.5, (0, -1.0, 4.25), scale=(0.95, 1.35, 0.65), paint=p, sub=2); k.group(m, (x, y, 0), (0, 0, rot), s)
@model
def wc_serpent(k):  # the Fang's shrine
    k.dais(5.4, 5.4, 0.7, p=LIME, n=2, round_=9); m = k.mark(); serpent(k, 0, 0, 1.15, FANG); k.group(m, (0, 0.2, 0.6))
    for s in (-1, 1): k.brazier(s * 3.6, -1.6, FANG, fire=G('#40d080', 0.7), fire2=G('#a0ffc0', 0.7), colour='#50e090'); k.fern(s * 3.8, 1.6, 1.3, LEAF)
@model
def wc_pool(k):
    k.pool(4.0, LIME, SPRING, stones=13); k.disc(2.2, (0.2, 0.3, 0.09), paint=JADE, n=12)
    for i in range(6): a = i * 1.1; k.disc(0.5, (math.cos(a) * 2.6, math.sin(a) * 2.6, 0.12), n=8, paint=LEAF)
    k.fern(-4.4, 1.2, 1.5, LEAF); k.fern(4.3, -0.6, 1.2, LEAF2); k.shroom(3.9, 2.0, 1.5, 0.7, P('#8a2a1c', top='#c04a30', smooth=True)); m = k.mark(); k.ribs(0, 0, 3.0, 1.5, n=5); k.group(m, (-1.0, 1.0, -0.2), (0, 0, 40)); k.lamp(0, 0, 8, '#40d0b0')
@model
def wc_falls(k):
    for x, y, r, h in ((0, 3.0, 3.0, 1.5), (-3.2, 2.2, 2.2, 1.2), (3.2, 2.4, 2.3, 1.3)): k.rock(r, (x, y, 0), paint=MOSS, scale=(1, 0.8, h), sub=2)
    W = G('#4ab8a8', 0.3); k.plane((2.2, 4.4), (0, 0.35, 2.1), (72, 0, 0), paint=W, sub=2, jitter=0.12); k.plane((1.0, 4.2), (0.2, 0.15, 2.0), (72, 0, 0), paint=G('#a0f0e0', 0.35), sub=2, jitter=0.12)
    k.pool(3.0, LIME, SPRING, 0, -2.6, stones=9); k.vines(8, 0.4, 1.0, 3.0, LEAF, -3.0, 1.0); k.vines(6, 0.4, 1.0, 3.0, LEAF, 3.0, 1.2); k.fern(-3.4, -2.6, 1.3, LEAF); k.fern(3.4, -3.0, 1.3, LEAF2); k.lamp(0, -1.5, 8, '#50d8c0')
@model
def wc_dreamer(k):  # Naralex, asleep in the Dream's vines
    k.dais(6.0, 6.0, 0.6, p=LIME, n=2, round_=10); D = G('#50e090', 0.4); k.box((1.6, 3.0, 0.5), (0, 0, 0.6), paint=LIME, bevel=0.08); ROBE = P('#4a3a24', top='#6a5a34', soft=True); SKIN = P('#7a5a8a', top='#a084b0', smooth=True)
    k.ball(0.45, (0, -0.1, 1.35), scale=(0.85, 2.1, 0.55), paint=ROBE, sub=2); k.ball(0.24, (0, 1.1, 1.4), paint=SKIN, sub=2); k.ball(0.3, (0, 1.25, 1.32), scale=(1.4, 1.1, 0.7), paint=LEAF2)
    for q in (-1, 1): k.tube([(q * 0.4, 0.6, 1.35), (q * 0.2, 0.1, 1.65)], 0.1, ROBE, n=5)
    for i in range(7): a = i / 7 * 6.28; c, s = math.cos(a), math.sin(a); k.tube([(c * 2.9, s * 2.9, 0.4), (c * 2.6, s * 2.6, 2.0), (c * 1.3, s * 1.3, 3.2), (c * 0.3, s * 0.3, 2.9)], [0.22, 0.16, 0.11, 0.02], D if i % 3 == 0 else LEAF, n=6)
    for i in range(4): a = i * 1.57 + 0.78; k.fern(math.cos(a) * 3.7, math.sin(a) * 3.7, 1.2, LEAF)
    k.lamp(0, 0, 9, '#60ff9a')
@model
def wc_bloom(k):  # Verdan's kin: a flower the size of a cart
    PET = P('#7a2a5a', top='#c85a90', smooth=True, soft=True); k.rubble(8, 2.6, 3.4, MOSS, (0.4, 0.8)); k.cyl(1.3, 0.8, 1.3, n=9, paint=LEAF2, jitter=0.1)
    for q, n, L, z in ((0, 7, 2.8, 1.5), (0.4, 6, 1.9, 2.5)):
        for i in range(n): a = i / n * 6.28 + q; c, s = math.cos(a), math.sin(a); k.tube([(c * 0.4, s * 0.4, 1.0), (c * L * 0.55, s * L * 0.55, z + 0.4), (c * L, s * L, z)], [0.2, 0.75, 0.06], PET, n=5, flat=(1, 0.2))
    k.ball(0.8, (0, 0, 1.6), scale=(1, 1, 0.7), paint=G('#e0c040', 0.45), sub=2)
    for i in range(6): a = i / 6 * 6.28 + 0.4; c, s = math.cos(a), math.sin(a); k.tube([(c, s, 0.4), (c * 2.4, s * 2.4, 1.1), (c * 3.8, s * 3.8, 0.1)], [0.3, 0.2, 0.03], LEAF, n=6)
    k.lamp(0, 0, 6, '#ffe080')
@model
def wc_idol(k):  # Skum's: old bones in the mud
    k.ribs(0, 0.5, 6.0, 2.8, n=7, rot=70, r=0.16); k.skull(-3.4, -1.2, 0, 3.0, rot=-40); k.disc(3.6, (0.4, -0.4, 0.05), paint=JADE, n=14); k.fern(3.4, 1.8, 1.4, LEAF); k.fern(-2.8, 2.4, 1.3, LEAF2); k.shroom(3.0, -2.2, 1.4, 0.65, P('#8a2a1c', top='#c04a30', smooth=True)); k.shroom(2.3, -2.6, 0.8, 0.4, P('#8a2a1c', top='#c04a30', smooth=True)); k.lamp(2.8, -2.2, 6, '#70d8c0')

# ==== The Dead Mines: a gang's mine, a goblin foundry and an ironclad in a cavern ====
EARTH = P('#4e3c2c', top='#7a6044', blotch=0.45, var='#3a2c20', freq=0.8); ORE = P('#a87a30', top='#e0b050', dark=0.7, up=0.4)
def props_frame(k, w=3.4, h=3.2, y=0, lamp=True):
    for s in (-1, 1): k.box((0.34, 0.34, h), (s * w / 2, y, 0), rot=(0, -s * 3, 0), paint=WOOD); k.tube([(s * w * 0.48, y, h * 0.7), (s * w * 0.26, y, h)], 0.1, WOOD, n=4)
    k.box((w + 0.9, 0.4, 0.36), (0, y, h), paint=WOOD)
    if lamp: k.tube([(0.5, y - 0.1, h), (0.5, y - 0.15, h - 0.4)], 0.02, IRON, n=3); k.lantern(0.5, y - 0.15, h - 0.75, lamp=5)
@model
def dm_rock_a(k):
    k.heap(EARTH, 2.4, 3.0)
    for _ in range(5): k.rock(0.22, (k.u(-1.4, 1.4), -2.2 + k.u(-0.1, 0.2), k.u(0.3, 1.3)), paint=ORE)
@model
def dm_rock_b(k):
    k.heap(EARTH, 2.3, 2.6, 4); m = k.mark(); props_frame(k, 3.0, 2.7, 0, False)
    for i in range(4): k.box((3.0, 0.12, 0.5), (0, 0.25, 0.3 + i * 0.6), rot=(0, k.u(-3, 3), 0), paint=WOOD_D)
    k.group(m, (0, -2.0, 0))
@model
def dm_frame(k): props_frame(k, 3.4, 3.1)
@model
def dm_rails(k):
    for i in range(5): k.box((1.6, 0.24, 0.07), (0, -1.6 + i * 0.8, 0), rot=(0, 0, k.u(-4, 4)), paint=WOOD_D)
    for s in (-1, 1): k.box((0.1, 4.0, 0.12), (s * 0.55, 0, 0.05), paint=IRON)
@model
def dm_cart(k):
    k.box((1.2, 1.7, 0.85), (0, 0, 0.35), paint=IRON, taper=1.15)
    for x in (-1, 1):
        for y in (-0.55, 0.55): k.cyl(0.26, 0.26, 0.12, (x * 0.62 - 0.06, y, 0.26), rot=(0, 90, 0), n=9, paint=STEEL)
    for i in range(9): k.rock(k.u(0.2, 0.34), (k.u(-0.4, 0.4), k.u(-0.6, 0.6), 1.15), paint=ORE if i % 2 else EARTH)
@model
def dm_powder(k):
    KEG = P('#6a2a1c', top='#8e3c28'); k.barrel(0, 0, KEG, 1.35); k.barrel(1.35, 0.2, KEG, 1.35); k.barrel(0.6, 1.2, WOOD, 1.35); k.barrel(-0.3, -1.4, KEG, 1.2, side=True, rot=30)
@model
def dm_crates(k): k.stack(-0.5, 0)
@model
def dm_planks(k):
    for i in range(7): k.box((3.0, 0.34, 0.14), (k.u(-0.2, 0.2), -0.6 + (i % 4) * 0.38, (i // 4) * 0.16), rot=(0, 0, k.u(-4, 4)), paint=WOOD_L if i % 2 else WOOD)
@model
def dm_torch(k): k.box((0.2, 0.2, 1.5), paint=WOOD); k.box((0.14, 0.7, 0.14), (0, -0.2, 1.35), paint=WOOD); k.cyl(0.14, 0.24, 0.25, (0, 0, 1.45), n=7, paint=IRON); k.lamp(0, 0, 6)
MASK = P('#8a1e1a', top='#b8322a', soft=True)
@model
def dm_hideout(k):
    k.table(0, 0, 3.0, 1.4); k.bench(0, -1.3, 2.6); k.bench(0, 1.3, 2.6); k.candles(-0.8, 0, 0.1, z=0.85); k.box((1.1, 0.8, 0.02), (0.6, 0, 0.86), rot=(0, 0, 12), paint=PAPER)
    for x, r in ((-4.2, 0), (-4.2, 1), (4.2, 0)): k.bed(x + (0 if r == 0 else 0), 1.8 - r * 3.4, WOOD, MASK, rot=0, two=True)
    k.chest(3.9, -1.8, open_=True, rot=-30); k.stack(-1.4, 4.0); k.barrel(1.4, 4.0); k.barrel(2.4, 3.7); k.banner(-2.6, 4.4, 4.0, 1.4, MASK, mark=BLACK); k.banner(3.4, 4.4, 4.0, 1.4, MASK, mark=BLACK); k.lamp(0, 0, 8)
@model
def dm_camp(k):
    k.rubble(9, 0.8, 0.95, EARTH, (0.2, 0.3)); k.flame(0, 0, 0.05, 0.5, FIRE, FIRE2); k.lamp(0, 0, 8); m = k.mark(); props_frame(k, 4.6, 3.4); k.group(m, (0, 3.4, 0)); k.rock(2.2, (0, 5.2, 0), paint=EARTH, scale=(1.6, 0.7, 1.2), sub=2)
    for i, (x, y) in enumerate(((-2.6, 0.6), (2.6, 0.8), (-1.9, -2.2))): k.box((0.9, 2.0, 0.18), (x, y, 0), rot=(0, 0, 30 * i), paint=STRAW)
    k.bench(1.4, -2.2, 1.8, rot=30); k.crate(3.8, 2.8, 1.0, rot=12); k.barrel(-3.9, 2.9)
    for i in range(3): k.tube([(-3.4 + i * 0.4, 3.3, 0), (-3.2 + i * 0.4, 3.6, 1.6)], 0.05, WOOD_L, n=4); k.tube([(-3.7 + i * 0.4, 3.5, 1.35), (-3.2 + i * 0.4, 3.62, 1.65), (-2.7 + i * 0.4, 3.5, 1.4)], [0.02, 0.09, 0.02], STEEL, n=4)
@model
def dm_dig(k):  # Rhakzor's: a wheel-winch over the ore face
    for x, y, r in ((0, 4.6, 3.0), (-3.6, 3.6, 2.2), (3.6, 3.8, 2.3)): k.rock(r, (x, y, 0), paint=EARTH, scale=(1.1, 0.8, 1.2), sub=2)
    for _ in range(14): k.rock(k.u(0.25, 0.5), (k.u(-3.6, 3.6), 2.2 + k.u(-0.3, 0.4), k.u(0, 1.8)), paint=ORE)
    for s in (-1, 1): k.tube([(s * 1.5, -0.8, 0), (s * 0.15, 0.2, 4.2)], 0.17, WOOD, n=5); k.tube([(s * 1.5, 1.2, 0), (s * 0.15, 0.2, 4.2)], 0.17, WOOD, n=5)
    k.cyl(0.35, 0.35, 0.3, (-0.15, 0.2, 3.8), rot=(0, 90, 0), n=10, paint=IRON); k.chain((0, 0.2, 3.7), (0, 0.2, 1.7)); k.rock(0.8, (0, 0.2, 0.9), paint=ORE, sub=2); k.stack(-4.4, -0.6); k.lantern(3.0, -0.4, 0.9); k.barrel(3.0, -0.4, s=0.9); k.rubble(8, 1.8, 3.6, EARTH, (0.2, 0.5))
@model
def dm_sawmill(k):  # Sneed's: a blade taller than he is, and a log on the bed
    k.box((3.2, 7.0, 0.9), (0, 0, 0), paint=WOOD_D); k.box((3.4, 7.2, 0.18), (0, 0, 0.9), paint=WOOD); k.gear(-0.08, 0.6, 1.5, 1.7, 0.12, STEEL, rot=(0, 90, 0), teeth=18, hub=IRON)
    k.tube([(0.2, -3.3, 1.6), (0.2, 0.0, 1.6)], 0.6, P('#5a4430', top='#806448'), n=10); k.tube([(-0.6, 1.4, 1.5), (-0.6, 3.6, 1.5)], 0.45, WOOD_L, n=8); k.tube([(0.7, 1.4, 1.5), (0.7, 3.6, 1.5)], 0.45, WOOD_L, n=8)
    k.gear(2.2, 0.6, 1.2, 1.0, 0.25, BRASS, rot=(0, 90, 0), hub=IRON); k.gear(2.2, 2.0, 1.9, 0.6, 0.25, BRASS, rot=(0, 90, 0), teeth=8, hub=IRON); k.cyl(0.8, 0.7, 2.4, (3.6, 2.2, 0), n=10, paint=IRON); k.pipe([(3.6, 2.2, 2.4), (3.6, 2.2, 4.2), (4.3, 2.2, 4.8)], 0.28, IRON); k.flame(3.6, 1.3, 0.2, 0.3)
    for i in range(6): k.tube([(-5.2 + (i % 3) * 0.9 + (i // 3) * 0.45, -2.2, 0.45 + (i // 3) * 0.75), (-5.2 + (i % 3) * 0.9 + (i // 3) * 0.45, 2.4, 0.45 + (i // 3) * 0.75)], 0.43, P('#5a4430', top='#806448'), n=8)
    k.lamp(3.6, 1.2, 6)
@model
def dm_foundry(k):  # Gilnid's: a crucible pouring into the moulds
    k.dais(5.0, 3.4, 1.0, 0, 2.6, P('#5a4a40', top='#7a685a'), 1); k.cyl(1.2, 1.6, 2.2, (0, 2.6, 2.4), n=12, paint=IRON); k.disc(1.45, (0, 2.6, 4.55), paint=LAVA2, n=12)
    for s in (-1, 1): k.box((0.4, 0.8, 3.6), (s * 2.0, 2.6, 1.0), paint=IRON); k.cyl(0.2, 0.2, 0.7, (s * 1.7 - 0.35, 2.6, 3.4), rot=(0, 90, 0), n=8, paint=BRASS)
    k.tube([(0, 1.2, 4.2), (0, 0.6, 3.6), (0, 0.4, 0.7)], [0.3, 0.25, 0.22], LAVA2, n=6); k.box((1.6, 3.6, 0.6), (0, -0.8, 0), paint=IRON); k.box((1.1, 3.1, 0.06), (0, -0.8, 0.6), paint=LAVA)
    for s in (-1, 1): k.box((2.4, 0.6, 0.45), (s * 1.9, -1.6, 0), paint=IRON); k.box((2.3, 0.3, 0.05), (s * 1.9, -1.6, 0.45), paint=LAVA); k.box((1.7, 1.3, 0.5), (s * 3.7, -1.6, 0), paint=IRON); k.box((1.2, 0.8, 0.06), (s * 3.7, -1.6, 0.5), paint=LAVA)
    k.cyl(0.9, 0.7, 5.4, (4.2, 3.0, 0), n=10, paint=P('#6a4030', top='#8a5a44')); k.pipe([(4.2, 3.0, 3.6), (2.6, 3.0, 4.2)], 0.25, BRASS); k.gear(-3.4, 3.4, 1.4, 1.2, 0.3, BRASS, rot=(90, 0, 0), hub=IRON); k.crate(-4.3, 0.6, 1.0, rot=8); k.lamp(0, -0.8, 9, '#ff7a28'); k.lamp(0, 2.6, 7, '#ff9a40')
def cannon(k, x, y, rot=0, s=1.0):
    m = k.mark(); k.box((0.9, 1.7, 0.5), (0, 0.3, 0.25), paint=WOOD)
    for a in (-1, 1):
        for b in (-0.3, 0.9): k.cyl(0.28, 0.28, 0.16, (a * 0.52 - 0.08, b, 0.28), rot=(0, 90, 0), n=9, paint=WOOD_D)
    k.cyl(0.36, 0.24, 2.3, (0, 1.0, 0.95), rot=(84, 0, 0), n=10, paint=IRON); k.cyl(0.3, 0.3, 0.2, (0, -1.15, 1.18), rot=(84, 0, 0), n=10, paint=IRON); k.group(m, (x, y, 0), (0, 0, rot), s)
@model
def dm_cannon(k): cannon(k, 0, 0); [k.ball(0.2, (1.0 + (i % 2) * 0.38, 0.5 + (i // 2 % 2) * 0.38, 0.18 + (i // 4) * 0.3), paint=IRON) for i in range(5)]
@model
def dm_dock(k):  # Ironclad Cove: the dock's battery
    for i in range(12): k.box((8.0, 0.62, 0.2), (0, -3.6 + i * 0.66, 0.4), rot=(0, 0, k.u(-1, 1)), paint=WOOD if i % 3 else WOOD_D)
    for x in (-3.9, 3.9):
        for y in (-3.4, 0, 3.4): k.cyl(0.24, 0.22, 1.9, (x, y, 0), n=7, paint=WOOD_D); k.cyl(0.29, 0.29, 0.18, (x, y, 1.45), n=7, paint=ROPE)
        k.chain((x, -3.4, 1.5), (x, 0, 1.5), ROPE, 0.06, 0.35); k.chain((x, 0, 1.5), (x, 3.4, 1.5), ROPE, 0.06, 0.35)
    m = k.mark(); cannon(k, -2.0, 1.4); cannon(k, 2.0, 1.4); k.stack(-0.5, 2.6); k.barrel(-3.0, -1.8); k.barrel(-2.0, -2.2, P('#6a2a1c', top='#8e3c28')); k.group(m, (0, 0, 0.6)); k.stairs(2.4, 2, 0, -4.6, WOOD, 0.28, 0.4); k.lamp(0, -2, 6); m = k.mark(); k.lantern(0, 0, 0); k.group(m, (3.9, -3.4, 1.9)); k.box((0.5, 2.0, 0.5), (0, 0.6, 0.6), paint=ROPE)
@model
def dm_ship(k):  # the Ironclad: a juggernaut upright in its cavern
    HULL = P('#4a3224', top='#6e4c34', var='#3a2618', blotch=0.3); n = 11; rows = []
    import bmesh as bm_; b = bm_.new()
    for i in range(n):
        t = i / (n - 1); y = -9.5 + 19 * t; w = 3.2 * (math.sin(min(1, t * 2.6) * 1.57) ** 0.8) * (1 if t < 0.75 else 1 - (t - 0.75) * 0.7); top = 3.2 + 1.6 * abs(t - 0.45) ** 1.4 * 2; rows.append([b.verts.new(q) for q in ((-w, y, top), (-w * 1.04, y, 1.9), (-w * 0.72, y, 0.2), (0, y, -0.2), (w * 0.72, y, 0.2), (w * 1.04, y, 1.9), (w, y, top))])
    for a, c in zip(rows, rows[1:]):
        for i in range(6): b.faces.new((a[i], a[i + 1], c[i + 1], c[i]))
        b.faces.new((a[6], a[0], c[0], c[6]))  # (the deck)
    b.faces.new(rows[-1]); b.faces.new(list(reversed(rows[0]))); bm_.ops.recalc_face_normals(b, faces=b.faces[:]); k._add(b, HULL)
    for s in (-1, 1):
        for y in (-4.5, -1.8, 0.9, 3.6): k.box((0.3, 1.0, 0.9), (s * 3.2, y, 1.7), paint=IRON); k.cyl(0.26, 0.2, 1.3, (s * 3.1, y, 2.15), rot=(0, s * 90, 0), n=8, paint=IRON)
        k.tube([(s * 3.0 * min(1, 0.5 + abs(1 - abs(y) / 10)), y, 4.1 + abs(y) * 0.13) for y in (-6, -3, 0, 3, 6, 9)], 0.12, WOOD_L, n=4)
    for y, h in ((-3.8, 10.5), (3.2, 12)):
        k.cyl(0.32, 0.18, h - 3, (0, y, 3.0), n=7, paint=WOOD_L); k.tube([(-3.2, y, h - 1.6), (3.2, y, h - 1.6)], 0.14, WOOD, n=5); k.tube([(-3.0, y, h - 1.95), (-1, y - 0.2, h - 2.15), (1, y - 0.2, h - 2.15), (3.0, y, h - 1.95)], 0.34, P('#a89878', top='#c8b898', soft=True), n=6)
        for s in (-1, 1): k.tube([(s * 2.7, y - 0.8, 4.0), (0, y, h - 1.4)], 0.04, ROPE, n=3); k.tube([(s * 2.7, y + 0.8, 4.0), (0, y, h - 1.4)], 0.04, ROPE, n=3)
    k.box((4.4, 3.4, 1.7), (0, 7.4, 4.2), paint=HULL); k.box((4.8, 3.8, 0.2), (0, 7.4, 5.9), paint=WOOD)
    for x in (-1.2, 0, 1.2): k.box((0.7, 0.1, 0.8), (x, 5.68, 4.6), paint=G('#ffb040', 0.6))
    k.tube([(0, -8.8, 4.2), (0, -12, 5.8)], [0.24, 0.1], WOOD, n=6); k.ball(0.9, (0, -9.8, 2.6), scale=(0.9, 1.1, 1), paint=IRON, sub=2); k.cyl(0.6, 0.5, 2.6, (0, 0, 3.6), n=9, paint=IRON); k.box((1.6, 0.06, 1.1), (0.9, 3.2, 11.0), paint=MASK); k.lamp(0, 5, 9); k.lamp(0, -6, 7)
@model
def dm_stash(k):
    m = k.mark(); k.tube([(0, -2.0, 0.65), (0, -1.2, 0.3), (0, 1.2, 0.3), (0, 2.0, 0.6)], [0.1, 0.9, 0.9, 0.5], WOOD, n=8, flat=(1, 0.6)); k.box((1.3, 2.4, 0.06), (0, 0, 0.82), paint=WOOD_D); k.box((1.7, 0.25, 0.08), (0, 0.6, 0.88), paint=WOOD_L); k.group(m, (-2.6, 0, 0), (0, 0, 25), 1.4)
    k.stack(1.0, 1.4); k.chest(1.2, -1.0, open_=True, rot=-15, s=1.3); k.barrel(3.3, 0.2); k.barrel(3.0, 1.2, P('#6a2a1c', top='#8e3c28')); k.box((1.9, 1.3, 0.35), (0.2, 3.2, 0), paint=P('#7a6a48', top='#a08e62', soft=True), taper=0.7); k.tube([(3.4, -1.6, 0), (3.4, -1.6, 2.0)], 0.07, WOOD, n=5); k.lantern(3.4, -1.75, 1.6)

# ==== Razorfen Krall: brambles thicker than trees, and the quilboar living under them ====
BRAM = P('#48512a', top='#7e8a48', blotch=0.35, var='#5a4a2a', smooth=True); SPIKE = P('#8a7a4e', top='#c8b882', smooth=True); MUD = P('#5e3a28', top='#8a5a3e', blotch=0.4, var='#4a2e22'); THATCH = P('#7a6436', top='#a88c50', blotch=0.45, freq=3)
def bramble_rock(k, p, sp, seed=0, soil=MUD, bone=False):
    k.rock(2.1, (0, 0.2, 0), paint=soil, scale=(1.1, 1.0, 0.7), sub=2, rough=0.4)
    for i in range(3): a = i * 2.1 + seed; c, s = math.cos(a), math.sin(a); k.thorn([(c * 2.2, s * 2.2, -0.2), (c * 1.4, s * 1.4, 2.0 + i * 0.4), (-c * 0.4 + s, -s * 0.4 - c * 0.3, 2.9 + i * 0.3), (-c * 2.0, -s * 1.9, 1.4), (-c * 2.6, -s * 2.4, -0.2)], 0.52 - i * 0.07, p, 9, 0.5, sp)
@model
def rfk_thorn_a(k): bramble_rock(k, BRAM, SPIKE)
@model
def rfk_thorn_b(k): bramble_rock(k, BRAM, SPIKE, 1.2); k.thorn([(0.5, 0.5, 1.0), (0.2, 0.3, 3.4), (1.0, -0.6, 5.0), (2.2, -1.2, 4.6)], 0.4, BRAM, 7, 0.1, SPIKE)
@model
def rfk_sprig(k): [k.thorn([(k.u(-0.3, 0.3), k.u(-0.3, 0.3), 0), (math.cos(i * 1.6) * 0.6, math.sin(i * 1.6) * 0.6, 0.9), (math.cos(i * 1.6) * 1.4, math.sin(i * 1.6) * 1.4, 0.3)], 0.14, BRAM, 5, 0.2, SPIKE) for i in range(4)]
@model
def rfk_vine(k):  # a bramble thick as a tree, over the way from side to side
    k.thorn([(-3.6, 0.6, -0.4), (-3.3, 0.3, 2.6), (-1.6, 0, 4.9), (0.6, -0.2, 5.3), (2.6, 0.1, 3.9), (3.7, 0.5, 1.2), (3.9, 0.6, -0.4)], 0.62, BRAM, 15, 0.75, SPIKE); k.thorn([(-2.9, -0.7, -0.3), (-2.4, -0.5, 1.7), (-0.8, -0.1, 3.9), (0.6, 0.3, 5.0), (1.8, 0.8, 6.2)], 0.34, BRAM, 9, 0.15, SPIKE)
    k.thorn([(3.0, -0.6, -0.3), (3.6, -0.9, 1.4), (4.6, -0.6, 2.0), (5.2, 0.2, 1.0)], 0.3, BRAM, 6, 0.1, SPIKE)
@model
def rfk_hut(k):
    k.ball(1.7, (0, 0, 0), scale=(1, 1, 1.0), paint=MUD, sub=2, jitter=0.12); k.cyl(1.9, 0.2, 1.5, (0, 0, 1.2), n=10, paint=THATCH, jitter=0.12, rings=2); k.box((0.9, 0.5, 1.1), (0, -1.55, 0), paint=BLACK, taper=0.7)
    for s in (-1, 1): k.tube([(s * 0.6, -1.75, 0), (s * 0.7, -1.9, 0.8), (s * 0.15, -1.8, 1.5)], [0.12, 0.1, 0.01], SPIKE, n=5)
@model
def rfk_totem(k):
    k.cyl(0.3, 0.24, 2.6, n=8, paint=WOOD); k.skull(0, -0.1, 2.2, 1.4, horns=True); k.box((0.75, 0.6, 0.5), (0, 0, 1.2), paint=RED); k.tube([(-0.9, 0, 1.0), (0, -0.2, 1.15), (0.9, 0, 1.0)], 0.05, ROPE, n=4)
    for s in (-0.7, 0.7): k.tube([(s, 0, 1.0), (s, 0, 0.5)], [0.02, 0.1], P('#a04028', soft=True), n=4)
@model
def rfk_gourds(k): [k.urn(x, y, s, P(c, top=t)) for x, y, s, c, t in ((0, 0, 1.0, '#8a5a30', '#b88048'), (0.8, 0.2, 0.7, '#7a6a30', '#a89444'), (0.3, 0.8, 0.8, '#8a4028', '#b85c3c'))]
@model
def rfk_torch(k): k.thorn([(0, 0, 0), (0.15, 0, 0.7), (0, 0, 1.4)], 0.13, BRAM, 4, 0.8, SPIKE); k.cyl(0.15, 0.36, 0.28, (0, 0, 1.3), n=7, paint=P('#8a5a30', top='#b88048')); k.lamp(0, 0, 6)
@model
def rfk_gate(k):
    for s in (-1, 1): k.thorn([(s * 4.6, 0.6, -0.3), (s * 4.4, 0, 3.0), (s * 2.8, 0, 5.4), (0, 0, 6.2), (-s * 1.8, -0.3, 5.2)], 0.85, BRAM, 14, 0.25, SPIKE); k.thorn([(s * 5.6, -0.8, -0.3), (s * 5.2, -0.6, 2.2), (s * 3.6, -0.6, 3.6), (s * 2.0, -0.6, 3.2)], 0.5, BRAM, 9, 0.15, SPIKE); k.pike(s * 2.6, -2.2, 2.6); k.box((1.2, 0.08, 1.9), (s * 4.3, -1.0, 1.2), paint=RED); k.brazier(s * 5.6, -2.8)
    k.skull(0, -0.6, 4.4, 2.6, horns=True)
@model
def rfk_pens(k):
    for x in (-3, 0, 3):
        k.box((2.6, 2.8, 0.1), (x, 0.6, 0), paint=STRAW)
        for y in (2.2,): k.thorn([(x - 1.6, y, 0), (x - 0.8, y, 1.0), (x + 0.8, y, 1.0), (x + 1.6, y, 0)], 0.16, BRAM, 6, 0.8, SPIKE)
    for x in (-4.6, -1.5, 1.5, 4.6): k.thorn([(x, 2.4, 0), (x, 1.4, 1.1), (x, 0, 1.1), (x, -1.2, 0)], 0.17, BRAM, 7, 0.7, SPIKE); k.cyl(0.13, 0.1, 1.5, (x, -1.2, 0), n=5, paint=WOOD)
    for x in (-3, 3): k.tube([(x - 1.0, -0.6, 0.3), (x + 1.0, -0.6, 0.3)], 0.3, WOOD_D, n=6, flat=(1, 0.7)); k.disc(0.2, (x, -0.6, 0.52), paint=MUD)
    k.bones(5, 0.8, 0, 0.8, 0.25)
@model
def rfk_ring(k):  # Aggem's: totems round a war fire
    k.dais(3.0, 3.0, 0.4, p=MUD, n=1, round_=10); k.flame(0, 0, 0.35, 0.8, FIRE, FIRE2); k.lamp(0, 0, 10)
    for i in range(5): a = i / 5 * 6.28 + 1.57; m = k.mark(); rfk_totem(k); k.group(m, (math.cos(a) * 4.4, math.sin(a) * 4.4, 0), (0, 0, math.degrees(a) - 90), 1.25)
    for i in range(3): a = i * 2.1 + 0.4; k.cyl(0.5, 0.42, 0.7, (math.cos(a) * 3.0, math.sin(a) * 3.0, 0), n=9, paint=WOOD); k.cyl(0.52, 0.52, 0.08, (math.cos(a) * 3.0, math.sin(a) * 3.0, 0.7), n=9, paint=HIDE)
@model
def rfk_deathspeaker(k):
    k.dais(4.6, 3.4, 0.6, 0, 1.0, MUD, 2); k.box((2.6, 1.2, 0.9), (0, 1.0, 0.6), paint=P('#6a5c48', top='#94846a')); k.skull(0, 0.9, 1.5, 1.6, horns=True, eyes=FEL); k.skull(-0.95, 0.8, 1.5, 0.8); k.skull(0.95, 0.8, 1.5, 0.8)
    for s in (-1, 1): k.thorn([(s * 3.0, 2.0, 0), (s * 3.2, 1.8, 2.4), (s * 1.8, 1.4, 4.0), (s * 0.3, 1.0, 3.8)], 0.42, BRAM, 9, 0.15, SPIKE); k.candles(s * 1.9, -0.4, 0.9, WOOD, z=0.3); k.bones(8, 1.1, s * 3.2, -1.6, 0.45)
    k.rug(2.0, 2.6, RED, P('#2a1a14'), 0, -2.2)
@model
def rfk_roost(k):
    D = P('#4a3a2c', top='#6e5a44'); k.tree(6.4, 0.75, D, 7, 0.4)
    for i in range(7): a = i * 0.95; k.tube([(0.4 + math.cos(a) * 1.7, math.sin(a) * 1.7, 5.0), (0.4 + math.cos(a) * 1.75, math.sin(a) * 1.75, 3.8)], [0.05, 0.28], P('#3a2c30', top='#5a4448', soft=True), n=6)
    k.disc(1.8, (0.4, 0, 0.05), paint=P('#c0b8a0', soft=True), n=9); k.thorn([(-3.0, 1.5, 0), (-1.6, 1.0, 2.0), (0.4, 0.8, 1.6), (2.6, 1.6, 0)], 0.4, BRAM, 9, 0.4, SPIKE); k.bones(9, 1.1, 2.4, -1.6, 0.4)
@model
def rfk_warlord(k):
    m = k.mark(); rfk_hut(k); k.group(m, (0, 2.8, 0), (0, 0, 0), 1.9); k.thorn([(-4.6, 2.4, 0), (-3.4, 2.4, 3.6), (0, 3.4, 5.6), (3.6, 2.6, 3.6), (4.8, 2.4, 0)], 0.5, BRAM, 14, 0.8, SPIKE)
    for s in (-1, 1): k.banner(s * 3.4, -0.4, 3.6, 1.2, RED, mark=BONE, torn=True); k.pike(s * 2.2, -1.6); m = k.mark(); k.cyl(0.9, 0.7, 1.0, (0, 0, 0), n=10, paint=WOOD); k.cyl(0.94, 0.94, 0.1, (0, 0, 1.0), n=10, paint=HIDE); k.group(m, (s * 4.4, -2.0, 0), (10, 0, 0))
    k.flame(0, -2.8, 0.05, 0.5, FIRE, FIRE2); k.rubble(8, 0.8, 0.95, MUD, (0.2, 0.3), 0, -2.8); k.lamp(0, -2.8, 8)
@model
def rfk_heart(k):  # the bramble the rest grew from
    EM = G('#ff6a30', 0.5)
    for i in range(6): a = i / 6 * 6.28; c, s = math.cos(a), math.sin(a); k.thorn([(c * 4.2, s * 4.2, -0.3), (c * 2.4, s * 2.4, 1.1), (c * 0.8 - s * 0.6, s * 0.8 + c * 0.6, 3.0), (-c * 0.4 - s * 0.3, -s * 0.4 + c * 0.3, 5.0), (-c * 1.6, -s * 1.6, 6.8 + (i % 2))], 0.62, BRAM, 10, 0.12, SPIKE)
    k.ball(0.8, (0, 0, 2.2), scale=(1, 1, 1.7), paint=EM, sub=2); k.lamp(0, 0, 9, '#ff8040')
    for i in range(3): a = i * 2.1 + 0.3; k.candles(math.cos(a) * 3.2, math.sin(a) * 3.2, 0.3, WOOD, lamp=False)
@model
def rfk_wallow(k):
    W = P('#3a2c1e', top='#4a3a28', dark=0.9, blotch=0.15); k.pool(3.8, MUD, W, stones=12); k.disc(2.4, (0.6, 0.3, 0.1), paint=P('#4e3c28', dark=0.9), n=11); k.ribs(-1.2, 0.6, 3.6, 1.8, rot=30); k.skull(1.8, -1.4, 0, 1.5, horns=True, rot=30); k.thorn([(-4.4, 2.0, 0), (-3.0, 2.4, 2.4), (-0.4, 3.4, 3.0), (2.6, 3.8, 0)], 0.46, BRAM, 10, 0.5, SPIKE); m = k.mark(); rfk_gourds(k); k.group(m, (4.0, -1.0, 0))
@model
def rfk_shaft(k):  # Willix the importer's
    k.rock(2.6, (0, 2.8, 0), paint=MUD, scale=(1.5, 0.8, 1.1), sub=2); m = k.mark(); props_frame(k, 3.2, 2.7); k.group(m, (0, 0.7, 0)); k.box((2.4, 1.0, 2.4), (0, 1.4, 0), paint=BLACK); k.stack(2.6, -0.2); k.chest(-2.6, -0.4, open_=True, rot=20); k.barrel(-3.4, 0.8); m = k.mark(); dm_cart(k); k.group(m, (0, -2.0, 0)); k.thorn([(-3.4, 1.8, 0), (-2.6, 1.4, 3.4), (0, 1.4, 4.4), (2.6, 1.4, 3.2), (3.4, 1.8, 0)], 0.35, BRAM, 10, 0.7, SPIKE)

# ==== Razorfen Barrow: the same thorns dead and white, and the Scourge moved in ====
DEADB = P('#4e5038', top='#86886a', blotch=0.35, var='#5a5244', smooth=True); DSPIKE = P('#98927a', top='#ccc6aa', smooth=True); ASH = P('#46483a', top='#6c6e58', blotch=0.4, var='#3a4238'); PALIS = P('#4a3a2a', top='#74604a', blotch=0.35); ICE = G('#7ac8f0', 0.4)
@model
def rfd_thorn_a(k): bramble_rock(k, DEADB, DSPIKE, 0.5, ASH); k.web((-1.8, -2.0, 0.3), (1.4, -1.8, 0.4), (-0.4, -0.8, 3.0))
@model
def rfd_thorn_b(k): bramble_rock(k, DEADB, DSPIKE, 1.7, ASH); k.skull(1.2, -1.9, 0.4, 1.2, rot=20); k.skull(-0.6, -2.2, 0.1, 0.9)
@model
def rfd_bones(k): k.bones(8, 0.9, h=0.35, p=P('#8a8468', top='#b8b294', smooth=True))
@model
def rfd_ribs(k): k.ribs(0, 0, 3.0, 1.9, rot=20); k.skull(0.3, -2.2, 0, 1.7, rot=-15)
@model
def rfd_sprig(k): [k.thorn([(k.u(-0.3, 0.3), k.u(-0.3, 0.3), 0), (math.cos(i * 1.6) * 0.6, math.sin(i * 1.6) * 0.6, 1.0), (math.cos(i * 1.6) * 1.4, math.sin(i * 1.6) * 1.4, 0.3)], 0.14, DEADB, 5, 0.2, DSPIKE) for i in range(4)]
@model
def rfd_vine(k):  # a bramble thick as a tree, over the way from side to side
    k.thorn([(-3.6, 0.6, -0.4), (-3.3, 0.3, 2.6), (-1.6, 0, 4.9), (0.6, -0.2, 5.3), (2.6, 0.1, 3.9), (3.7, 0.5, 1.2), (3.9, 0.6, -0.4)], 0.62, DEADB, 15, 0.75, DSPIKE); k.thorn([(-2.9, -0.7, -0.3), (-2.4, -0.5, 1.7), (-0.8, -0.1, 3.9), (0.6, 0.3, 5.0), (1.8, 0.8, 6.2)], 0.34, DEADB, 9, 0.15, DSPIKE)
    k.thorn([(3.0, -0.6, -0.3), (3.6, -0.9, 1.4), (4.6, -0.6, 2.0), (5.2, 0.2, 1.0)], 0.3, DEADB, 6, 0.1, DSPIKE)
@model
def rfd_fence(k):  # the quilboar's palisade
    for i in range(9): x = -1.9 + i * 0.475; k.cyl(0.21, 0.17, 1.7 + (i * 7 % 5) * 0.14, (x, (i % 2) * 0.1, 0), rot=(k.u(-5, 5), k.u(-5, 5), 0), n=6, paint=PALIS); k.cyl(0.17, 0.0, 0.45, (x, (i % 2) * 0.1, 1.68 + (i * 7 % 5) * 0.14), n=6, paint=PALIS)
    for z in (0.55, 1.3): k.box((4.1, 0.16, 0.18), (0, -0.2, z), rot=(0, k.u(-2, 2), 0), paint=PALIS)
@model
def rfd_torch(k): k.cyl(0.1, 0.08, 1.3, n=5, paint=BONE); k.skull(0, 0, 1.2, 1.1, eyes=ICE); k.lamp(0, 0, 6, '#80d0ff')
@model
def rfd_gate(k):
    for s in (-1, 1): k.thorn([(s * 4.4, 0.4, -0.3), (s * 4.4, 0, 2.8), (s * 2.6, 0, 5.0), (0.3 * s, 0, 5.6), (-s * 1.6, -0.3, 4.6)], 0.75, DEADB, 13, 0.25, DSPIKE); k.pike(s * 2.4, -1.8, 2.8); k.bones(8, 1.2, s * 4.2, -2.0, 0.5); k.brazier(s * 2.8, -3.2, BONE, fire=ICE, fire2=FROST, colour='#80d0ff')
    k.skull(0, -0.5, 3.8, 2.6, horns=True, eyes=ICE); k.web((-3.4, 0.2, 3.6), (3.4, 0.2, 3.6), (0, 0.2, 1.4), 5)
@model
def rfd_mordresh(k):  # Mordresh's ring of fire
    for i in range(10): a = i / 10 * 6.28; k.flame(math.cos(a) * 3.8, math.sin(a) * 3.8, 0.02, 0.45, FIRE, FIRE2)
    k.tube([(math.cos(i / 24 * 6.28) * 3.8, math.sin(i / 24 * 6.28) * 3.8, 0.04) for i in range(25)], 0.14, LAVA, n=3); k.dais(3.0, 3.0, 0.7, p=ASH, n=2, round_=8); k.bones(14, 1.2, h=1.0); k.skull(0, -0.3, 1.5, 2.0, horns=True, eyes=FIRE2)
    for i in range(4): a = i * 1.57 + 0.78; k.pike(math.cos(a) * 5.2, math.sin(a) * 5.2, 2.6)
    k.lamp(0, 0, 11, '#ff7a28')
@model
def rfd_gong(k):  # Tuten'kah's
    for s in (-1, 1): k.tube([(s * 2.3, 0, 0), (s * 2.1, 0, 2.2), (s * 1.9, 0, 4.4)], [0.36, 0.28, 0.24], WOOD, n=8); k.box((1.1, 1.5, 0.4), (s * 2.3, 0, 0), paint=ASH); k.tube([(s * 1.9, 0, 4.3), (s * 2.8, 0, 5.0), (s * 2.6, 0, 6.0)], [0.2, 0.16, 0.01], BONE, n=5)
    k.tube([(-2.6, 0, 4.4), (0, 0, 4.6), (2.6, 0, 4.4)], 0.24, WOOD, n=6); k.cyl(1.55, 1.55, 0.16, (0, 0.08, 2.4), rot=(90, 0, 0), n=22, paint=GOLD); k.cyl(1.25, 1.25, 0.2, (0, 0.1, 2.4), rot=(90, 0, 0), n=20, paint=BRASS); k.cyl(0.45, 0.35, 0.34, (0, 0.17, 2.4), rot=(90, 0, 0), n=14, paint=GOLD)
    for s in (-1, 1): k.chain((s * 1.0, 0, 4.4), (s * 0.9, 0, 3.6)); k.cocoon(s * 3.8, 1.4, 1.9); k.web((s * 2.2, 0.2, 4.2), (s * 5.0, 1.6, 0.1), (s * 2.4, 2.6, 0.1))
    k.tube([(1.6, -1.2, 0.1), (2.8, -1.8, 0.1)], 0.08, WOOD, n=5); k.ball(0.28, (1.5, -1.15, 0.25), paint=HIDE); k.cocoon(-1.0, 2.4, 1.6)
@model
def rfd_plague(k):
    k.cauldron(0, 0.4, 1.9, FEL, fire=True); k.stairs(1.4, 5, 2.2, -0.4, WOOD_D, rot=90); k.cauldron(-3.4, -0.6, 1.0, FEL); k.cauldron(3.6, 1.8, 0.9, FEL); k.barrel(-2.8, 2.2, P('#4a5230', top='#6e7a44')); k.barrel(-3.8, 1.6, P('#4a5230', top='#6e7a44')); k.disc(1.5, (1.2, -2.4, 0.05), paint=P('#5a8a1a', dark=0.9), n=10); k.bones(8, 1.0, -1.6, -2.8, 0.35); k.lamp(0, 0, 9, '#90ff40')
@model
def rfd_boneyard(k):
    k.ribs(0, 0.6, 8.0, 4.6, n=8, rot=75, r=0.24); k.skull(-4.4, -1.6, 0, 4.2, rot=-50, horns=True); k.bones(16, 2.0, 3.0, -2.2, 0.9); k.bones(10, 1.5, -1.2, 3.2, 0.7); k.pike(1.0, -3.4, 2.6); k.pike(5.2, 0.8, 2.4)
@model
def rfd_spiral(k):  # the Spiral of Thorns
    L = [(math.cos(t * 0.75) * (4.6 - t * 0.27), math.sin(t * 0.75) * (4.6 - t * 0.27), t * 0.62 - 0.2) for t in range(16)]; k.thorn(L, 1.0, DEADB, 30, 0.12, DSPIKE); k.thorn([(math.cos(t * 0.75 + 3.1) * (4.2 - t * 0.27), math.sin(t * 0.75 + 3.1) * (4.2 - t * 0.27), t * 0.55 - 0.2) for t in range(14)], 0.6, DEADB, 20, 0.1, DSPIKE)
    k.cyl(1.8, 0.7, 7.6, n=9, paint=ASH, jitter=0.3, rings=5); k.ball(0.9, (0, 0, 8.2), paint=ICE, sub=2); k.lamp(0, -3, 9, '#80d0ff')
    for i in range(4): a = i * 1.57 + 0.3; k.bones(6, 0.9, math.cos(a) * 5.6, math.sin(a) * 5.6, 0.35)
@model
def rfd_web(k):
    for i, (x, y, h) in enumerate(((-2.6, 0.6, 2.2), (-1.2, 2.2, 1.8), (1.4, 2.0, 2.4), (2.8, 0.4, 1.7), (0.2, 0.2, 1.2))): k.cocoon(x, y, h, lean=k.u(-12, 12))
    k.thorn([(-4.2, 1.4, 0), (-3.4, 1.8, 3.2), (0, 2.8, 4.6), (3.4, 1.8, 3.2), (4.2, 1.4, 0)], 0.45, DEADB, 9, 0.7, DSPIKE); k.web((-3.4, 1.8, 3.2), (3.4, 1.8, 3.2), (0, 0.4, 0.1), 6); k.web((-3.6, 1.6, 2.4), (-4.6, -1.8, 0.1), (-0.6, -0.6, 0.1)); k.web((3.6, 1.6, 2.4), (4.6, -1.8, 0.1), (0.8, -0.6, 0.1)); k.eggs(8, 1.0, P('#b8b8a0', top='#dcdcc8', smooth=True), 1.0, -1.8, (0.25, 0.4))
@model
def rfd_lich(k):  # Amnennar the Coldbringer's
    k.dais(6.0, 5.0, 1.0, 0, 1.0, ASH, 3); k.throne(0, 1.8, ASH, BONE, P('#2a4a6a', top='#4a7a9a'), 1.5, 3.2, z=1.0)
    for s in (-1, 1): k.crystal(s * 1.9, 2.4, 3.6, 0.5, ICE, lean=8 * s, z=0.8); k.crystal(s * 2.7, 1.9, 2.4, 0.38, ICE, lean=16, rot=90 * s, z=0.5); k.brazier(s * 3.0, -2.0, BONE, fire=ICE, fire2=FROST, colour='#80d0ff'); k.pike(s * 4.0, 0, 2.6)
    k.rug(1.8, 3.0, P('#24405a', top='#34607e'), P('#8a8270'), 0, -2.8); k.lamp(0, 1, 9, '#80d0ff')

# ==== Maraudan: orange crystal, purple crystal, and the green water under both ====
CLAY = P('#5a4a44', top='#7e6a5c', blotch=0.4, var='#4a3a4a', freq=0.8); MRK = P('#3e5450', top='#6a8074', blotch=0.4, var='#3a5a3a', freq=0.8); PAL = P('#a89cae', top='#e4dcea', blotch=0.2, var='#8a7a96', freq=0.6); OC = P('#b85a18', top='#ffa040', dark=0.85, up=0.35); OG = G('#e06a18', 0.45); PC = P('#6a2a9a', top='#c070f0', dark=0.85, up=0.35); PG = G('#8a38d0', 0.45); LILY = P('#3a7a3a', top='#6ab04a', soft=True)
@model
def mar_rock_a(k): k.heap(CLAY, 2.4, 2.8); k.cluster(0.6, -1.9, 0.9, OC, 5, OG)
@model
def mar_rock_b(k): k.heap(CLAY, 2.3, 3.0); k.cluster(-0.5, -1.9, 1.0, PC, 5, PG)
@model
def mar_rock_c(k): k.heap(MRK, 2.4, 3.0); k.vines(8, 1.5, 2.0, 2.0, LEAF); k.fern(1.0, -2.2, 1.0, LEAF2)
@model
def mar_orange(k): k.cluster(0, 0, 0.8, OC, 5, OG); k.lamp(0, 0, 4.5, '#ff9040')
@model
def mar_purple(k): k.cluster(0, 0, 0.8, PC, 5, PG); k.lamp(0, 0, 4.5, '#b060ff')
@model
def mar_lily(k): [k.disc(0.55 - i * 0.08, (math.cos(i * 2.1) * 0.7, math.sin(i * 2.1) * 0.7, 0.07), paint=LILY, n=8) for i in range(4)]; k.ball(0.14, (0.7, 0.05, 0.2), paint=P('#e0a0d0', soft=True))
@model
def mar_fern(k): k.fern(0, 0, 2.0, LEAF, 9); k.fern(1.3, 0.7, 1.2, LEAF2); k.fern(-0.9, 1.0, 1.0, LEAF)
@model
def mar_pods(k):  # the Foulspore's hanging lanterns, on vines from a leaning stem
    ST = P('#5a5a24', top='#8a8a3a', smooth=True); POD = G('#e8c040', 0.6, '#c89a28'); k.tube([(0, 0, -0.1), (0.2, 0.1, 1.8), (0.9, 0.2, 3.2), (1.9, 0.1, 3.4)], [0.22, 0.17, 0.12, 0.05], ST, n=6); k.tube([(0.2, 0.1, 1.8), (-0.5, -0.2, 2.8), (-1.2, -0.2, 2.9)], [0.12, 0.09, 0.03], ST, n=5)
    for x, y, z, r in ((1.9, 0.1, 2.7, 0.3), (1.2, 0.2, 2.5, 0.24), (-1.2, -0.2, 2.2, 0.28)): k.tube([(x, y, z + 0.7), (x, y, z + 0.2)], 0.03, ST, n=3); k.ball(r, (x, y, z), scale=(0.8, 0.8, 1.3), paint=POD, sub=2)
    k.fern(-0.3, 0.4, 0.9, LEAF); k.lamp(0.5, 0, 5, '#ffd060')
@model
def mar_torch(k): k.rock(0.4, paint=CLAY); k.crystal(0, 0, 1.5, 0.2, PG); k.crystal(0.2, 0, 0.9, 0.14, PC, 25, 90); k.lamp(0, 0, 6, '#c080ff')
def crystal_way(k, a, b, col):
    for s in (-1, 1): k.rock(2.0, (s * 4.0, 0.5, 0), paint=CLAY, scale=(0.9, 1, 1.5), sub=2); k.cluster(s * 3.0, -0.8, 1.3, a, 6, b); k.crystal(s * 3.4, 0, 6.2, 0.65, a if s < 0 else b, lean=0, rot=0, z=1.0); m = k.mark(); k.crystal(0, 0, 4.6, 0.6, a); k.group(m, (s * 3.4, 0.2, 3.6), (0, -s * 58, 0))
    k.rubble(8, 4.6, 6.0, CLAY, (0.4, 0.8)); [k.cluster(math.cos(i * 1.4) * 5.4, math.sin(i * 1.4) * 4.0 + 1, 0.5, b, 4) for i in range(4)]; k.lamp(0, 0, 10, col)
@model
def mar_way_orange(k): crystal_way(k, OC, OG, '#ff9040')
@model
def mar_way_purple(k): crystal_way(k, PC, PG, '#b060ff')
@model
def mar_khan(k):  # a centaur khan's rest
    k.dais(5.0, 4.4, 0.6, 0, 0.6, CLAY, 2); k.tomb(0, 0.8, CLAY, P('#7a5a40', top='#a07c58'), rot=90, s=1.3, z=0.6)
    for s in (-1, 1): k.tube([(s * 3.4, 0.6, 0), (s * 3.0, 0.4, 2.6), (s * 1.4, 0.2, 4.4), (0, 0, 4.8)], [0.34, 0.28, 0.2, 0.08], BONE, n=6); k.pike(s * 2.8, -2.0); k.banner(s * 4.2, -0.4, 3.4, 1.0, P('#8a5a20', top='#b88030', soft=True), mark=BONE, torn=True)
    k.cluster(-3.4, 2.4, 0.8, OC, 5, OG); k.urn(1.6, -1.6, 1.1, P('#8a4a2a', top='#b06a40')); k.urn(-1.6, -1.8, 0.9, P('#8a4a2a', top='#b06a40')); k.lamp(0, 0, 7, '#ff9040')
@model
def mar_noxxion(k):  # what fouls the water
    V = P('#3e5a24', top='#7a9a34', smooth=True, blotch=0.35); k.disc(4.0, (0, 0, 0.06), paint=P('#4a6a14', top='#6a8a1a', dark=0.9, blotch=0.2), n=14); k.rubble(10, 3.8, 4.6, CLAY, (0.4, 0.8)); k.ball(1.8, (0, 0, 0.8), scale=(1, 1, 0.9), paint=V, sub=2, jitter=0.15); k.ball(0.9, (0, 0, 2.3), scale=(1, 1, 0.5), paint=FEL, sub=2)
    for i in range(6): a = i / 6 * 6.28; c, s = math.cos(a), math.sin(a); k.tube([(c * 1.2, s * 1.2, 0.8), (c * 2.3, s * 2.3, 1.8), (c * 3.3, s * 3.3, 0.9), (c * 3.8, s * 3.8, -0.1)], [0.5, 0.35, 0.22, 0.05], V, n=7); k.ball(0.22, (c * 2.2, s * 2.2, 2.05), paint=FEL)
    k.lamp(0, 0, 9, '#90ff40')
@model
def mar_satyr(k):  # Lord Vyletongue's: the white steps and terrace of a fallen palace
    k.stairs(6.4, 5, 0, -3.6, PAL, 0.26, 0.55); k.box((10.0, 5.4, 1.3), (0, 1.9, 0), paint=PAL); k.box((10.3, 5.7, 0.22), (0, 1.9, 1.2), paint=PAL)
    for s in (-1, 1):
        k.box((0.7, 3.2, 0.9), (s * 3.6, -2.2, 0), paint=PAL); k.box((1.0, 1.0, 1.9), (s * 3.6, -3.7, 0), paint=PAL); k.urn(s * 3.6, -3.7, 1.2, PAL, z=1.9); k.box((1.5, 0.35, 0.2), (s * 4.3, -0.7, 2.2), paint=PAL); [k.cyl(0.1, 0.14, 0.8, (s * (3.8 + i * 0.4), -0.7, 1.4), n=6, paint=PAL) for i in range(4)]
        k.col(s * 4.2, 3.6, 4.6, 0.45, PAL, PAL, z=1.3, broken=s > 0); k.col(s * 1.9, 3.8, 5.0, 0.45, PAL, PAL, z=1.3); k.tube([(s * 4.8, 4.2, 0), (s * 4.7, 3.2, 3.0), (s * 4.4, 3.0, 5.6)], [0.3, 0.2, 0.03], LEAF, n=6); k.lamp(s * 2.4, -1, 8, '#ff60d8')
    k.arch(0, 3.8, 3.8, 4.4, PAL, z=1.3, pointed=True, t=0.45); k.lamp(0, 2, 10, '#e060ff')
@model
def mar_falls(k):  # Earthsong Falls: sheets of water down a teal cliff into the lake
    for x, y, r, h in ((-3.6, 5.2, 3.2, 1.9), (3.6, 5.2, 3.2, 2.1), (0, 6.6, 3.4, 1.9), (-6.0, 3.4, 2.4, 1.3), (6.0, 3.6, 2.5, 1.4)): k.rock(r, (x, y, 0), paint=MRK, scale=(1.05, 0.8, h), sub=2)
    top = [(-1.7, 4.2, 6.6), (-0.6, 4.4, 6.9), (0.7, 4.4, 6.8), (1.8, 4.2, 6.5)]
    for i, (x, y, z) in enumerate(top): c = ('#58c0c8', '#8ce0e0', '#6accd2', '#b8f2f0')[i]; k.tube([(x, y + 0.7, z), (x, y - 0.5, z * 0.94), (x * 1.05, y - 1.0, z * 0.5), (x * 1.15, y - 1.2, 0.0)], [0.5, 0.62, 0.7, 0.85], G(c, 0.32), n=6, flat=(1.3, 0.4))
    k.pool(4.4, MRK, G('#1e98a0', 0.3), 0, -1.4, stones=14); [k.ball(0.55, (x, 2.0 + 0.2 * (i % 2), 0.1), scale=(1.2, 0.8, 0.6), paint=G('#c8f8f4', 0.35), sub=1) for i, x in enumerate((-1.9, -0.9, 0.2, 1.2, 2.1))]
    k.vines(9, 0.4, 1.4, 4.0, LEAF, -4.6, 2.4); k.vines(9, 0.4, 1.4, 4.0, LEAF, 4.6, 2.6); k.fern(-4.9, -1.6, 2.0, LEAF); k.fern(4.9, -1.0, 2.0, LEAF2); k.fern(-3.6, -4.6, 1.4, LEAF2); k.lamp(0, -1, 11, '#70e8e8')
@model
def mar_garden(k):
    for i in range(5): a = i / 5 * 6.28 + 0.5; c, s = math.cos(a), math.sin(a); k.thorn([(c * 3.6, s * 3.6, 0), (c * 3.0, s * 3.0, 2.4), (c * 0.8 - s, s * 0.8 + c, 3.4), (-c * 1.6, -s * 1.6, 2.2)], 0.36, P('#3a5a2a', top='#5a8a3a', smooth=True), 8, 0.15, P('#a03a6a', top='#d86a98'))
    for i in range(8): a = k.u(0, 6.28); d = k.u(0.4, 3.0); k.fern(math.cos(a) * d, math.sin(a) * d, 0.9, LEAF if i % 2 else LEAF2)
    k.ball(0.7, (0, 0, 0.9), paint=P('#c04a80', top='#f090b8', smooth=True), sub=2); k.lamp(0, 0, 6, '#ff90c0')
@model
def mar_landslide(k):
    for i in range(7): a = i * 0.9; k.rock(k.u(1.2, 2.2), (math.cos(a) * 2.6, 1.4 + math.sin(a) * 2.0, 0), paint=MRK, scale=(1, 1, k.u(0.7, 1.3)), sub=2)
    k.rock(2.4, (0, 1.6, 1.2), paint=MRK, scale=(1.1, 1, 0.9), sub=2); k.cluster(2.4, -1.4, 0.8, PC, 5, PG); k.fern(-2.8, -1.4, 1.2, LEAF); k.rubble(8, 3.2, 4.6, MRK, (0.3, 0.6)); k.lamp(2.4, -1.4, 5, '#b060ff')
@model
def mar_celebras(k):  # the grove of Celebras
    T = P('#5a4a3a', top='#7e6a50', smooth=True); k.tube([(0, 1.4, 0), (0.2, 1.4, 2.4), (-0.1, 1.2, 4.6)], [1.3, 0.9, 0.8], T, n=10)
    for i in range(6): a = i / 6 * 6.28; c, s = math.cos(a), math.sin(a); k.tube([(c * 0.8, 1.4 + s * 0.8, 0.9), (c * 2.2, 1.4 + s * 2.2, 0.35), (c * 3.4, 1.4 + s * 3.4, -0.05)], [0.45, 0.3, 0.05], T, n=6); k.ball(1.4, (c * 1.7, 1.2 + s * 1.7, 5.2 + (i % 2) * 0.5), scale=(1, 1, 0.7), paint=LEAF, sub=2, jitter=0.2)
    k.ball(1.7, (0, 1.2, 6.2), scale=(1, 1, 0.7), paint=LEAF2, sub=2, jitter=0.2); k.cyl(0.8, 0.6, 1.0, (0, -1.8, 0), n=8, paint=MRK); k.disc(0.65, (0, -1.8, 1.02), paint=MOON, n=8); k.tube([(0, -1.8, 1.0), (0, -1.8, 2.6)], 0.06, WOOD, n=5); k.ball(0.24, (0, -1.8, 2.8), paint=MOON); k.lamp(0, -1.8, 7, '#a0d0ff')
    for s in (-1, 1): k.fern(s * 2.6, -1.4, 1.2, LEAF)
@model
def mar_zaetar(k):  # Zaetar's grave
    k.ball(3.2, (0, 1.4, 0), scale=(1.2, 0.9, 0.5), paint=P('#4a5a30', top='#6e8a40', blotch=0.4), sub=2, jitter=0.12); k.box((1.6, 0.7, 3.0), (0, 1.6, 1.0), paint=MRK, taper=0.75); k.box((0.5, 0.1, 1.2), (0, 1.22, 2.0), paint=G('#60e090', 0.45))
    for s in (-1, 1):
        k.tube([(s * 0.4, 1.6, 3.8), (s * 1.6, 1.6, 4.8), (s * 2.4, 1.5, 6.2)], [0.22, 0.18, 0.02], BONE, n=6); k.tube([(s * 1.5, 1.6, 4.7), (s * 2.6, 1.5, 4.9)], [0.13, 0.01], BONE, n=5); k.tube([(s * 1.0, 1.6, 4.3), (s * 0.9, 1.5, 5.4)], [0.13, 0.01], BONE, n=5); k.fern(s * 3.4, 0, 1.4, LEAF); k.cluster(s * 4.2, 2.6, 0.7, PC, 4, PG)
    for i in range(9): a = k.u(3.4, 6.0); k.shroom(math.cos(a) * 3.4, 1.4 + math.sin(a) * 3.0, 0.5, 0.25, G('#60e090', 0.4))
    k.lamp(0, 0, 8, '#80ffb0')

# ==== Zul'Farrag: a sand-choked troll city under the sun ====
SAND = P('#ac8e60', top='#dcc494', blotch=0.25, var='#987848', freq=0.8); SAND_D = P('#80643e', top='#ae8c5c', blotch=0.3); TURQ = P('#1e7a78', top='#38b0a4', dark=0.8, blotch=0.15); OCHRE = P('#a03c1c', top='#cc5a2c', dark=0.8, blotch=0.15)
def frieze(k, x, y, z, w, rot=0):
    m = k.mark(); n = max(2, int(w / 0.8))
    for i in range(n): X = -w / 2 + w * (i + 0.5) / n; k.box((w / n * 0.7, 0.12, 0.34), (X, 0, 0), paint=TURQ if i % 2 else OCHRE); 
    k.group(m, (x, y, z), (0, 0, rot))
def trollface(k, x, y, z, s, p=SAND, rot=0, eyes=None):
    m = k.mark(); k.box((1.6, 0.7, 1.8), (0, 0, 0), paint=p, taper=0.9); k.box((1.7, 0.4, 0.35), (0, -0.4, 1.15), paint=SAND_D); k.box((0.4, 0.6, 0.8), (0, -0.5, 0.5), paint=p, taper=0.6); k.box((0.9, 0.2, 0.25), (0, -0.4, 0.15), paint=BLACK)
    for q in (-1, 1): k.box((0.34, 0.12, 0.26), (q * 0.42, -0.38, 0.88), paint=eyes or TURQ); k.tube([(q * 0.45, -0.45, 0.15), (q * 0.8, -0.7, 0.1), (q * 0.9, -0.8, 0.75)], [0.13, 0.11, 0.01], BONE, n=5); k.box((0.3, 0.3, 0.8), (q * 0.95, 0, 0.7), rot=(0, q * 25, 0), paint=p, taper=0.3)
    k.box((1.3, 0.6, 0.4), (0, 0, 1.75), paint=SAND_D, taper=0.8)
    k.group(m, (x, y, z), (0, 0, rot), s)
@model
def zf_wall_a(k): k.box((4.02, 1.4, 2.0), (0, 0.3, 0), paint=SAND); k.box((4.02, 1.0, 1.5), (0, 0.4, 2.0), paint=SAND); k.box((4.04, 1.7, 0.35), (0, 0.3, 0), paint=SAND_D); k.box((4.04, 1.25, 0.25), (0, 0.4, 3.5), paint=SAND_D); frieze(k, 0, -0.42, 1.5, 4.0)
@model
def zf_wall_b(k): k.box((4.02, 1.4, 2.0), (0, 0.3, 0), paint=SAND); k.box((2.6, 1.0, 1.1), (-0.7, 0.4, 2.0), paint=SAND, jitter=0.1); k.box((4.04, 1.7, 0.35), (0, 0.3, 0), paint=SAND_D); trollface(k, 0, -0.45, 0.3, 0.85); k.rock(0.5, (1.5, -0.7, 0), paint=SAND); k.rock(0.35, (1.0, -1.0, 0), paint=SAND)
@model
def zf_low(k): k.box((4.02, 1.0, 0.7), paint=SAND); k.box((1.6, 0.8, 0.5), (-1.0, 0, 0.7), paint=SAND_D); k.box((0.9, 0.8, 0.5), (1.4, 0, 0.7), paint=SAND_D)
@model
def zf_block(k): k.box((4.1, 4.1, 2.4), paint=SAND); k.box((3.2, 3.2, 1.4), (0, 0, 2.4), paint=SAND); k.box((3.4, 3.4, 0.3), (0, 0, 3.8), paint=SAND_D)
@model
def zf_block_b(k): k.box((4.1, 4.1, 2.0), paint=SAND, jitter=0.06); k.box((2.6, 3.0, 1.0), (-0.5, 0.3, 2.0), paint=SAND, jitter=0.12); k.rubble(5, 0.8, 1.6, SAND, (0.4, 0.7)); [k.rock(0.6, (1.3, i - 1.0, 1.8), paint=SAND) for i in range(3)]
@model
def zf_col(k): k.box((1.5, 1.5, 0.5), paint=SAND_D); k.box((1.0, 1.0, 3.2), (0, 0, 0.5), paint=SAND, taper=0.9); [frieze(k, 0 if r % 180 == 0 else (0.5 if r == 90 else -0.5), (-0.5 if r == 0 else 0.5) if r % 180 == 0 else 0, 2.2, 0.95, r) for r in (0, 90, 180, 270)]; k.box((1.4, 1.4, 0.4), (0, 0, 3.7), paint=SAND_D)
@model
def zf_ruin(k): k.box((1.4, 1.4, 0.45), paint=SAND_D); k.box((1.0, 1.0, 1.5), (0, 0, 0.45), paint=SAND, jitter=0.12); k.box((0.95, 1.6, 0.95), (1.4, -0.6, 0), rot=(0, 0, 25), paint=SAND); k.rubble(4, 1.0, 1.8, SAND, (0.2, 0.4))
@model
def zf_urns(k): k.urn(0, 0, 1.2, P('#9a4a2a', top='#c87048')); k.urn(0.9, 0.3, 0.9, TURQ); k.urn(0.2, 0.9, 0.8, P('#9a4a2a', top='#c87048'))
@model
def zf_drift(k): k.ball(2.2, (0, 0, -0.16), scale=(1.3, 0.8, 0.16), paint=P('#b89460', top='#d0ae78', smooth=True, soft=True), sub=2); k.rubble(4, 0.8, 1.9, SAND, (0.12, 0.3))
@model
def zf_skulls(k):  # the Sandfury's heaps
    for i in range(10): a = i * 2.4; r = 0.85 * (1 - i / 11); k.skull(math.cos(a) * r, math.sin(a) * r, i * 0.1, 1.0, rot=math.degrees(a) + 90)
    k.pike(1.3, 0.3, 2.2)
@model
def zf_torch(k): k.box((0.6, 0.6, 1.1), paint=SAND, taper=0.8); k.cyl(0.25, 0.55, 0.35, (0, 0, 1.1), n=8, paint=SAND_D); k.lamp(0, 0, 6)
@model
def zf_gate(k):
    for s in (-1, 1): k.box((2.6, 2.4, 4.6), (s * 3.8, 0, 0), paint=SAND, taper=0.82); k.box((2.9, 2.7, 0.6), (s * 3.8, 0, 0), paint=SAND_D); trollface(k, s * 3.8, -1.2, 1.8, 1.1); k.brazier(s * 3.8, 0, SAND_D, h=0.4, legs=False, z=4.6); k.box((1.2, 1.2, 1.0), (s * 5.8, -1.0, 0), paint=SAND, jitter=0.1)
    k.box((10.4, 1.6, 0.9), (0, 0, 4.6), paint=SAND_D); frieze(k, 0, -0.85, 4.9, 5.0); trollface(k, 0, -0.5, 5.4, 1.2); k.rubble(6, 5.6, 7, SAND, (0.4, 0.8))
@model
def zf_scarabs(k):
    k.dais(5.0, 5.0, 0.7, p=SAND, n=2, round_=8); SH = P('#1e4a6a', top='#3a88b0', up=0.4, smooth=True); k.ball(1.3, (0, 0, 1.6), scale=(1, 1.35, 0.75), paint=SH, sub=2); k.ball(0.7, (0, -1.7, 1.3), paint=SH, sub=2); k.tube([(0, -0.9, 2.45), (0, 0.6, 2.6), (0, 1.6, 1.9)], 0.05, GOLD, n=4)
    for s in (-1, 1):
        for i in range(3): k.tube([(s * 0.9, -0.9 + i * 0.9, 1.4), (s * 1.9, -1.1 + i * 1.1, 1.7), (s * 2.3, -1.2 + i * 1.2, 0.6)], [0.16, 0.12, 0.05], SH, n=5)
        k.tube([(s * 0.3, -2.1, 1.3), (s * 0.7, -2.8, 1.4), (s * 0.15, -3.2, 1.5)], [0.14, 0.12, 0.02], GOLD, n=5)
    for i in range(6): a = i / 6 * 6.28 + 0.4; k.ball(0.25, (math.cos(a) * 3.8, math.sin(a) * 3.8, 0.15), scale=(1, 1.3, 0.7), paint=SH)
@model
def zf_tomb(k):  # Theka the Martyr's
    k.dais(6.0, 5.0, 0.9, 0, 0.6, SAND, 2); k.tomb(0, 0.8, SAND, SAND_D, s=1.6, z=0.9, gem=TURQ)
    for s in (-1, 1):
        for y in (-1.4, 2.6): k.box((0.8, 0.8, 3.4), (s * 2.9, y, 0), paint=SAND, taper=0.75); k.box((1.0, 1.0, 0.3), (s * 2.9, y, 3.4), paint=SAND_D)
        k.brazier(s * 1.6, -2.6, SAND_D, legs=False)
    k.box((6.8, 0.7, 0.5), (0, 2.6, 3.7), paint=SAND_D); trollface(k, 0, 2.2, 3.9, 0.9)
@model
def zf_graves(k):  # Zum'rah's shallow graves
    for i in range(7):
        x, y = -4.2 + (i % 4) * 2.8 + (i // 4) * 1.2, 1.6 - (i // 4) * 3.4; k.ball(0.9, (x, y, 0), scale=(0.7, 1.3, 0.35), paint=P('#a07848', top='#c89c64', soft=True), sub=2); k.pike(x, y + 1.4, 1.5, skull=i % 2 == 0)
        if i % 2: k.box((0.7, 0.14, 0.12), (x, y + 1.4, 1.1), paint=WOOD_D)
        if i % 3 == 0: k.tube([(x, y - 0.4, 0.1), (x + 0.15, y - 0.55, 0.7), (x, y - 0.75, 0.9)], [0.09, 0.08, 0.05], P('#5a6a4a', smooth=True), n=5)
@model
def zf_hexer(k):  # Zum'rah's own: a mask, a fire and what he's brewing
    k.dais(4.4, 3.4, 0.6, 0, 1.4, SAND, 2); trollface(k, 0, 1.8, 0.6, 2.0, eyes=VIOLET); k.cauldron(0, -1.6, 1.1, VIOLET)
    for s in (-1, 1): k.pike(s * 1.8, -1.2); k.brazier(s * 3.0, 0.4, SAND_D, legs=False, fire=VIOLET, fire2=G('#d8a0ff', 0.6), colour='#b060ff'); k.bones(7, 1.0, s * 3.2, -2.0, 0.4); k.shelf(s * 3.8, 2.4, 1.6, 1.8, WOOD, rows=2, books=False); k.urn(s * 3.8, 2.3, 0.8, OCHRE, z=1.0)
@model
def zf_den(k):  # Antu'sul's basilisks
    k.rock(3.2, (0, 2.4, 0), paint=SAND, scale=(1.4, 0.8, 0.9), sub=2); k.ball(1.6, (0, -0.15, 0.4), scale=(1.1, 0.5, 0.95), paint=BLACK); k.box((3.4, 3.0, 0.12), (0, -1.6, 0), paint=STRAW, jitter=0.15); k.eggs(7, 1.0, P('#6a8a7a', top='#a0c8b0', smooth=True), 0, -1.6)
    for s in (-1, 1): k.pike(s * 2.8, -0.6, 2.4); m = k.mark(); k.statue(0, 0, 1.9, P('#7a7670', top='#a8a49a'), plinth=0, weapon='sword'); k.group(m, (s * 3.8, -1.8, 0), (0, 0, s * -30))
    k.bones(8, 1.0, 2.2, -3.2, 0.35)
@model
def zf_hydra(k):  # Gahz'rilla's pool and the gong that calls her
    k.pool(4.0, SAND, G('#1e8a90', 0.3), stones=0)
    for i in range(16): a = i / 16 * 6.28; k.box((1.7, 0.8, 0.7), (math.cos(a) * 4.2, math.sin(a) * 4.2, 0), rot=(0, 0, math.degrees(a) + 90), paint=SAND if i % 2 else SAND_D)
    m = k.mark(); 
    for s in (-1, 1): k.box((0.4, 0.4, 3.2), (s * 1.3, 0, 0), paint=WOOD); k.box((0.8, 0.8, 0.4), (s * 1.3, 0, 0), paint=SAND_D)
    k.box((3.4, 0.4, 0.4), (0, 0, 3.2), paint=WOOD); k.cyl(1.0, 1.0, 0.14, (0, 0.07, 1.9), rot=(90, 0, 0), n=18, paint=GOLD); k.cyl(0.3, 0.2, 0.3, (0, 0.15, 1.9), rot=(90, 0, 0), n=10, paint=BRASS); k.group(m, (0, 5.2, 0))
    HY = P('#2a5a5a', top='#4a8a80', smooth=True)
    for x, y, h, r in ((-1.7, 0.4, 3.4, 20), (1.7, 0.3, 4.0, -15), (0, 1.2, 5.2, 0)): k.tube([(x * 0.4, y, -0.3), (x * 1.2, y + 0.4, h * 0.5), (x, y, h * 0.92), (x, y - 0.7, h)], [0.7, 0.5, 0.4, 0.36], HY, n=8); k.ball(0.52, (x, y - 0.95, h), scale=(0.85, 1.4, 0.7), paint=HY, sub=2); [k.ball(0.07, (x + q * 0.22, y - 1.1, h + 0.17), paint=FIRE2) for q in (-1, 1)]
    k.lamp(0, 0, 7, '#50d0d0')
@model
def zf_altar(k):
    k.dais(5.6, 5.0, 1.5, 0, 0.6, SAND, 3, step=0.6); k.box((2.4, 1.2, 0.9), (0, 0.8, 1.5), paint=SAND_D); k.box((2.0, 0.9, 0.04), (0, 0.8, 2.4), paint=P('#6a1410', soft=True)); trollface(k, 0, 2.6, 1.5, 1.4)
    for s in (-1, 1): k.brazier(s * 2.2, -0.8, SAND_D, 0.7, legs=False, z=0.5); k.pike(s * 3.6, -1.6); k.urn(s * 3.8, 1.6, 1.2, TURQ)
@model
def zf_stair(k):  # the executioners' pyramid
    n = 7
    for i in range(n): w = 12.5 - i * 1.45; k.box((w, w * 0.82, 0.75), (0, 1.0, i * 0.7), paint=SAND if i % 2 == 0 else SAND_D)
    for i in range(12): k.box((2.6, 0.5, 0.42 * (i + 1)), (0, -4.6 + i * 0.4, 0), paint=SAND)
    for s in (-1, 1): k.box((0.6, 4.8, 0.6), (s * 1.6, -2.2, 2.2), rot=(45, 0, 0), paint=SAND_D); k.cage(s * 3.4, -2.6, 1.6, 1.4, 2.0, z=0.7); k.brazier(s * 1.3, 0.2, SAND_D, 0.4, legs=False, z=4.9)
    k.box((2.8, 1.6, 2.0), (0, 1.8, 4.9), paint=SAND); k.box((1.1, 0.3, 1.5), (0, 0.95, 4.9), paint=BLACK); trollface(k, 0, 1.2, 6.6, 0.9)
@model
def zf_chief(k):
    k.dais(6.4, 5.2, 0.8, 0, 0.8, SAND, 2); k.throne(0, 1.6, SAND_D, GOLD, OCHRE, 1.4, 2.8, z=0.8); CL = P('#9a3a1c', top='#c85c30', soft=True)
    for s in (-1, 1):
        for y in (-1.4, 2.8): k.cyl(0.13, 0.1, 4.2, (s * 2.9, y, 0), n=6, paint=WOOD)
        k.pike(s * 3.6, -2.0); k.urn(s * 2.0, 0.2, 1.1, GOLD, z=0.8); k.brazier(s * 1.9, -2.8, SAND_D, legs=False)
    k.plane((6.6, 5.0), (0, 0.7, 4.1), paint=CL, sub=4, sag=0.8); k.plane((6.6, 0.8), (0, -1.8, 4.0), (75, 0, 0), paint=TURQ, sub=1)
@model
def zf_god(k):  # a fallen troll colossus, its face in the sand
    m = k.mark(); trollface(k, 0, 0, 0, 2.6); k.group(m, (0, 0.6, -0.4), (-14, 12, 14)); k.box((2.2, 2.4, 1.8), (-4.4, 1.8, 0), rot=(0, 0, 25), paint=SAND, jitter=0.1); k.box((1.4, 3.4, 1.4), (4.6, 0.4, 0), rot=(0, 0, -20), paint=SAND, jitter=0.1)
    m = k.mark(); zf_drift(k); k.group(m, (0.6, -1.6, 0), scale=1.5); k.rubble(7, 3.4, 5.4, SAND, (0.3, 0.7))

# ==== Uldamon: the dig, then the Titans' own halls: square-cut gold stone and runes still lit ====
TIT = P('#7a4a2e', top='#b0754a', blotch=0.25, var='#6a4632', freq=0.6); TIT_D = P('#2c4238', top='#4e7060', blotch=0.22); DUG = P('#6a3220', top='#a05634', blotch=0.45, var='#4e2620', freq=0.8); PROP = P('#44283a', top='#744a60', blotch=0.45, var='#54342e'); TGOLD = P('#8a6a2a', top='#d0a44a', up=0.4, blotch=0.15); RUNE = G('#40b0ff', 0.55); RUNE_F = P('#3a86b0', top='#58b0d8', dark=1, blotch=0.05, refine=False)
def runes(k, x, y, z, w, h, n=3, rot=0, p=RUNE):
    m = k.mark(); 
    for i in range(n):
        X = -w / 2 + w * (i + 0.5) / n; t = (i + k.r.randrange(3)) % 3; k.box((0.07, 0.06, h), (X, 0, 0), paint=p)
        if t == 0: k.box((w / n * 0.6, 0.06, 0.07), (X, 0, h * 0.7), paint=p); k.box((w / n * 0.4, 0.06, 0.07), (X, 0, h * 0.25), paint=p)
        elif t == 1: k.box((0.07, 0.06, h * 0.5), (X + 0.14, 0, h * 0.4), rot=(0, 40, 0), paint=p)
        else: k.dia(0.3, X, 0, h * 0.5, p, 0.06)
    k.group(m, (x, y, z), (0, 0, rot))
@model
def uld_floor(k): k.floor('slabs', P('#587e6c', dark=1, blotch=0.12, refine=False), P('#36423a', dark=1, blotch=0.05))
@model
def uld_floor2(k): k.floor('border', P('#587e6c', dark=1, blotch=0.1), P('#3e5a4c', dark=1, blotch=0.05), 0.35)
@model
def uld_floor_dig(k): k.plane((4, 4), (0, 0, 0), paint=P('#54382e', dark=1, blotch=0.4, refine=False), sub=3); [k.rock(k.u(0.1, 0.2), (k.u(-1.8, 1.8), k.u(-1.8, 1.8), 0), paint=P('#3c2a24', top='#5e443a')) for _ in range(3)]
@model
def uld_wall_d(k):  # the dig's side: raw earth behind the explorers' props
    k.box((4.1, 1.0, 3.3), (0, 0.4, 0), paint=DUG, jitter=0.12); [k.rock(k.u(0.5, 0.8), (x, -0.1, k.u(0.2, 2.4)), paint=DUG) for x in (-1.0, 0.1, 1.1)]
    for x in (-1.75, 1.75): k.box((0.4, 0.4, 3.5), (x, -0.45, 0), paint=PROP)
    k.box((4.2, 0.45, 0.4), (0, -0.45, 3.2), paint=PROP); k.tube([(-1.7, -0.5, 2.3), (-0.8, -0.5, 3.2)], 0.12, PROP, n=4); k.tube([(1.7, -0.5, 2.3), (0.8, -0.5, 3.2)], 0.12, PROP, n=4)
@model
def uld_wall_e(k):  # and a ladder up it
    uld_wall_d(k); [k.tube([(s * 0.35, -1.0, 0), (s * 0.35, -0.5, 3.6)], 0.06, WOOD_L, n=4) for s in (-1, 1)]; [k.box((0.7, 0.08, 0.08), (0, -0.98 + i * 0.066, 0.3 + i * 0.45), paint=WOOD_L) for i in range(7)]
@model
def uld_col_dig(k): k.box((0.55, 0.55, 3.9), paint=PROP); k.box((2.4, 0.5, 0.45), (0, 0, 3.8), paint=PROP); [k.tube([(0, 0, 2.8), (s * 0.95, 0, 3.8)], 0.13, PROP, n=4) for s in (-1, 1)]; k.lantern(0.42, -0.35, 2.2, lamp=0)
@model
def uld_low_dig(k): k.box((4.1, 0.5, 0.35), paint=DUG, jitter=0.1); [k.cyl(0.08, 0.08, 1.0, (x, 0, 0), n=5, paint=PROP) for x in (-1.6, 0, 1.6)]; k.box((3.8, 0.1, 0.14), (0, 0, 0.85), paint=PROP)
@model
def uld_torch_dig(k): k.box((0.2, 0.2, 1.9), paint=PROP); k.box((0.75, 0.14, 0.14), (0.25, 0, 1.8), paint=PROP); k.lantern(0.55, 0, 1.3, lamp=0); k.lamp(0.5, 0, 6.5)
@model
def uld_tent(k):  # the explorers' tents
    TT = P('#4a2434', top='#7a4252', soft=True, blotch=0.2); k.box((2.6, 2.4, 0.06), paint=P('#5a3a34', soft=True)); [k.box((1.75, 2.6, 0.09), (s * 0.62, 0, 1.0), rot=(0, s * 52, 0), paint=TT) for s in (-1, 1)]; [k.cyl(0.06, 0.06, 2.0, (0, y, 0), n=5, paint=WOOD_L) for y in (-1.3, 1.3)]; k.box((0.8, 1.8, 0.14), (0.2, 0.1, 0.05), paint=HIDE)
@model
def uld_wall_a(k): k.wall(TIT, TIT_D, 3.6); [k.box((0.5, 0.3, 3.0), (s * 1.75, -0.42, 0.5), paint=TIT_D, taper=0.85) for s in (-1, 1)]; k.box((2.4, 0.12, 1.5), (0, -0.38, 1.2), paint=TIT_D)
@model
def uld_wall_b(k): k.wall(TIT, TIT_D, 3.6); [k.box((0.5, 0.3, 3.0), (s * 1.75, -0.42, 0.5), paint=TIT_D, taper=0.85) for s in (-1, 1)]; k.box((2.6, 0.12, 0.3), (0, -0.4, 2.9), paint=TGOLD); k.cyl(0.75, 0.75, 0.16, (0, -0.32, 1.75), rot=(90, 0, 0), n=16, paint=TIT_D); k.cyl(0.42, 0.42, 0.22, (0, -0.32, 1.75), rot=(90, 0, 0), n=12, paint=TGOLD)
@model
def uld_low(k): k.low(TIT, TIT_D, 0.7)
@model
def uld_col(k): k.box((1.9, 1.9, 0.6), paint=TIT); k.cyl(0.72, 0.66, 3.6, (0, 0, 0.6), n=10, paint=TIT_D); [k.cyl(0.8, 0.8, 0.2, (0, 0, z), n=10, paint=TGOLD) for z in (0.8, 3.7)]; k.box((1.9, 1.9, 0.6), (0, 0, 4.2), paint=TIT)
@model
def uld_post(k): k.cyl(0.62, 0.5, 0.6, n=8, paint=TIT_D); k.cyl(0.5, 0.95, 0.45, (0, 0, 0.6), n=8, paint=TGOLD); k.disc(0.78, (0, 0, 1.03), paint=LAVA, n=8); k.flame(0, 0, 0.95, 0.5, FIRE, FIRE2); k.lamp(0, 0, 6.5, '#ff9a48')
@model
def uld_urn(k): k.urn(0, 0, 1.5, TIT); k.fern(0, 0, 0.1, LEAF); m = k.mark(); k.fern(0, 0, 1.0, LEAF, 8); k.group(m, (0, 0, 1.25)); k.urn(1.1, 0.4, 1.0, TIT_D)
@model
def uld_dig(k): k.crate(0, 0, 0.9, rot=8); k.barrel(1.1, 0.3); k.tube([(-0.9, -0.3, 0), (-0.6, 0.2, 1.7)], 0.05, WOOD_L, n=4); k.box((0.4, 0.06, 0.5), (-0.95, -0.35, 0), paint=STEEL); k.lantern(0, 0, 0.9)
@model
def uld_rubble(k): k.box((1.3, 0.9, 0.8), (0, 0, 0), rot=(0, 8, 20), paint=TIT, jitter=0.08); k.box((0.8, 0.7, 0.6), (1.1, -0.4, 0), rot=(5, 0, -30), paint=TIT_D, jitter=0.08); k.rubble(5, 0.8, 1.6, TIT, (0.15, 0.35))
@model
def uld_torch(k): k.box((0.7, 0.7, 0.9), paint=TIT_D, taper=0.7); k.cyl(0.25, 0.5, 0.4, (0, 0, 0.9), n=8, paint=TGOLD); k.lamp(0, 0, 6)
@model
def uld_keepers(k):  # two stone keepers and the door between them
    for s in (-1, 1): k.statue(s * 4.0, 0, 5.6, TIT, TGOLD, weapon='hammer', beard=True, plinth=1.0, wide=1.25)
    k.box((5.0, 1.2, 5.4), (0, 1.8, 0), paint=TIT); k.box((3.2, 0.3, 4.2), (0, 1.1, 0), paint=TIT_D); k.box((0.12, 0.36, 4.2), (0, 1.05, 0), paint=BLACK); k.cyl(0.8, 0.8, 0.3, (0, 1.05, 2.4), rot=(90, 0, 0), n=16, paint=TGOLD); k.cyl(0.4, 0.4, 0.36, (0, 1.05, 2.4), rot=(90, 0, 0), n=12, paint=RUNE); k.box((5.6, 1.6, 0.6), (0, 1.8, 5.4), paint=TGOLD); runes(k, 0, 1.12, 4.4, 2.6, 0.7, 5); k.lamp(0, 0, 8, '#60b8ff')
@model
def uld_dig_camp(k):  # the explorers' dig
    k.box((6.0, 4.6, 0.06), (0, 0.4, 0), paint=P('#5e3424', soft=True)); m = k.mark(); k.box((2.2, 1.4, 1.2), (0, 0, 0), rot=(10, -8, 20), paint=TIT, jitter=0.08); runes(k, 0, -0.95, 0.4, 1.4, 0.7, 3, 20); k.group(m, (0, 1.0, 0))
    for x, y in ((-3, 2.6), (3, 2.6), (-3, -1.8), (3, -1.8)): k.cyl(0.06, 0.06, 1.1, (x, y, 0), n=5, paint=WOOD_L)
    k.chain((-3, 2.6, 1.0), (3, 2.6, 1.0), ROPE, 0.03, 0.15); k.chain((-3, 2.6, 1.0), (-3, -1.8, 1.0), ROPE, 0.03, 0.15); k.chain((3, 2.6, 1.0), (3, -1.8, 1.0), ROPE, 0.03, 0.15)
    k.table(-4.6, 0.4, 2.0, 1.2, rot=80); k.box((0.8, 0.6, 0.02), (-4.6, 0.4, 0.87), paint=PAPER); k.stack(4.2, 1.6); m = k.mark(); uld_tent(k); k.group(m, (4.4, -2.0, 0), (0, 0, 45)); k.lantern(-4.6, 0.8, 0.87); k.barrel(-4.0, -1.8)
@model
def uld_map(k):  # the Map Room: the city in little, and the staff that lights it
    k.dais(7.6, 6.4, 0.45, 0, 0.4, TIT_D, 1); k.box((6.8, 5.6, 0.1), (0, 0.4, 0.45), paint=P('#9a8458', top='#b89c68')); 
    for i in range(20): x, y = -3.0 + (i % 5) * 1.5 + k.u(-0.3, 0.3), 2.6 - (i // 5) * 1.35 + k.u(-0.2, 0.2); h = k.u(0.25, 0.9); k.box((k.u(0.5, 0.9), k.u(0.5, 0.8), h), (x, y, 0.55), paint=TIT, taper=0.85)
    for a, b in (((-3.2, -1.8), (3.0, 2.4)), ((-3.2, 2.0), (3.2, -1.2))): k.tube([(a[0], a[1], 0.58), (b[0], b[1], 0.58)], 0.05, RUNE, n=3)
    k.box((0.9, 0.9, 1.2), (0, -3.6, 0), paint=TGOLD, taper=0.8); k.cyl(0.06, 0.06, 3.0, (0, -3.6, 1.2), n=6, paint=WOOD); k.crystal(0, -3.6, 0.9, 0.22, RUNE, z=4.1); k.tube([(0, -3.6, 4.6), (1.2, 1.0, 1.0)], [0.03, 0.14], RUNE, n=4); k.lamp(0, 0, 9, '#60b8ff')
@model
def uld_crystals(k):  # a fallen gallery: props down, the roof with them
    [k.rock(r, (x, y, 0), paint=DUG, scale=(1.2, 0.9, h), sub=2) for x, y, r, h in ((0, 3.0, 2.8, 1.1), (-3.2, 2.0, 2.0, 0.9), (3.2, 2.2, 2.1, 1.0))]; k.rubble(12, 1.4, 3.8, DUG, (0.3, 0.8)); [k.box((0.4, 0.4, 3.8), (x, y, 0.2), rot=(r, q, 0), paint=PROP) for x, y, r, q in ((-1.4, 0.6, 38, 20), (1.2, 1.0, 50, -24), (2.6, -0.4, 74, 30))]; k.box((4.4, 0.42, 0.4), (0, -0.6, 0.3), rot=(0, 9, 14), paint=PROP); k.lantern(-2.4, -1.6, 0.0); k.crate(2.8, -2.0, 0.9, rot=20); k.barrel(-2.9, -0.9)
@model
def uld_ironaya(k):  # the seal Ironaya sleeps behind
    k.box((9.0, 1.6, 6.4), (0, 1.6, 0), paint=TIT); k.box((9.8, 2.0, 0.8), (0, 1.6, 6.4), paint=TIT_D); k.cyl(2.7, 2.7, 0.5, (0, 0.9, 3.1), rot=(90, 0, 0), n=24, paint=TIT_D); k.cyl(2.2, 2.2, 0.65, (0, 0.9, 3.1), rot=(90, 0, 0), n=22, paint=TGOLD); k.cyl(1.7, 1.7, 0.75, (0, 0.9, 3.1), rot=(90, 0, 0), n=20, paint=TIT); k.cyl(0.6, 0.6, 0.9, (0, 0.9, 3.1), rot=(90, 0, 0), n=12, paint=RUNE)
    for i in range(6): a = i / 6 * 6.28; k.box((0.2, 0.2, 0.9), (math.cos(a) * 1.15, 0.12, 3.1 + math.sin(a) * 1.15 - 0.3), rot=(0, 90 - math.degrees(a), 0), paint=RUNE)
    for s in (-1, 1): k.box((1.4, 1.4, 7.4), (s * 4.6, 0.8, 0), paint=TIT_D, taper=0.85); runes(k, s * 4.6, 0.0, 2.4, 0.8, 1.6, 2); k.brazier(s * 3.6, -2.0, TGOLD, legs=False)
    k.lamp(0, -0.5, 9, '#60b8ff')
@model
def uld_warren(k):
    k.rock(3.0, (0, 2.2, 0), paint=EARTH, scale=(1.4, 0.9, 0.9), sub=2); k.ball(1.4, (0, 0, 0.4), scale=(1.1, 0.5, 1), paint=BLACK); k.box((1.2, 1.0, 1.4), (-3.2, 0, 0), rot=(0, 14, 20), paint=TIT, jitter=0.1); k.box((2.6, 1.0, 0.9), (3.0, -0.6, 0), rot=(0, 0, -25), paint=TIT, jitter=0.1); k.bones(8, 1.0, -1.6, -2.4, 0.35); k.flame(1.2, -2.6, 0.05, 0.4, FIRE, FIRE2); k.rubble(7, 0.7, 0.8, EARTH, (0.18, 0.28), 1.2, -2.6); k.lamp(1.2, -2.6, 7)
@model
def uld_nest(k): k.ball(2.4, (0, 0.4, 0), scale=(1.2, 1, 0.35), paint=EARTH, sub=2, jitter=0.15); k.eggs(9, 1.5, P('#8a6a3a', top='#c8a060', smooth=True), 0, 0.2, (0.35, 0.6)); k.bones(7, 1.0, 2.6, -1.8, 0.35); k.box((1.2, 1.2, 2.2), (-2.8, 1.4, 0), rot=(0, 10, 15), paint=TIT, jitter=0.1)
@model
def uld_annora(k):  # the enchantress's bench
    k.table(0, 0.8, 3.0, 1.3, TIT_D); k.ball(0.3, (0, 0.8, 1.3), paint=VIOLET, sub=2); k.cyl(0.2, 0.12, 0.2, (0, 0.8, 0.85), n=8, paint=GOLD); k.shelf(-3.0, 2.2, 2.2, 2.6); k.shelf(3.0, 2.2, 2.2, 2.6); k.tube([(math.cos(i / 20 * 6.28) * 1.6, -2.0 + math.sin(i / 20 * 6.28) * 1.6, 0.04) for i in range(21)], 0.06, VIOLET, n=3); k.candles(-1.9, 0.4); k.candles(1.9, 0.4); k.crystal(1.0, 0.9, 0.5, 0.1, ARCANE, z=0.85); k.lamp(0, 0, 7, '#b080ff')
DARKI = P('#34302e', top='#5a524c', blotch=0.25, var='#4a2a1c')
@model
def uld_shadowforge(k):  # the Dark Iron's gate
    for s in (-1, 1): k.box((2.4, 2.2, 5.0), (s * 3.6, 0.6, 0), paint=DARKI, taper=0.85); k.box((0.8, 0.1, 1.8), (s * 3.6, -0.52, 1.6), paint=LAVA); k.brazier(s * 3.4, -2.0); k.box((2.0, 1.8, 0.5), (s * 3.6, 0.6, 5.0), paint=BRASS)
    k.box((5.4, 1.4, 1.2), (0, 0.8, 4.2), paint=DARKI); k.box((4.8, 0.5, 4.2), (0, 0.9, 0), paint=IRON); 
    for i in range(5): k.box((0.22, 0.7, 4.2), (-2 + i, 0.8, 0), paint=BRASS)
    k.cyl(0.7, 0.7, 0.4, (0, 0.5, 4.8), rot=(90, 0, 0), n=8, paint=BRASS); k.gear(-5.6, 0.4, 1.4, 1.3, 0.4, BRASS, rot=(90, 0, 0), hub=IRON); k.lamp(0, -1, 7, '#ff8030')
@model
def uld_hearth(k): k.dais(5.0, 4.0, 0.5, 0, 0.8, DARKI, 1); k.box((3.6, 1.6, 3.4), (0, 1.8, 0.5), paint=DARKI, taper=0.75); k.box((1.8, 0.4, 1.4), (0, 0.95, 0.8), paint=LAVA); k.box((2.3, 0.5, 0.3), (0, 0.85, 2.2), paint=BRASS); k.box((1.4, 0.6, 0.35), (0, -1.0, 1.0), paint=IRON); k.box((0.6, 0.45, 0.6), (0, -1.0, 0.5), paint=IRON); [k.brazier(s * 3.0, -1.2) for s in (-1, 1)]; k.rack(3.0, 2.2, rot=0); k.barrel(-3.0, 2.0); k.lamp(0, 0, 9, '#ff7a28')
@model
def uld_altar(k):  # the Altar of the Keepers, and Archaedas seated behind it
    k.dais(9.0, 7.0, 0.9, 0, 1.4, TIT_D, 2); m = k.mark(); k.box((3.4, 2.6, 2.2), (0, 0, 0), paint=TIT); k.box((3.8, 0.9, 5.4), (0, 1.4, 0), paint=TIT_D, taper=0.85)
    k.box((2.2, 1.3, 2.2), (0, 0.4, 2.2), paint=TIT, taper=1.25); k.ball(0.75, (0, 0.2, 5.0), paint=TIT, sub=2); k.box((1.0, 0.5, 1.4), (0, -0.35, 3.5), paint=TGOLD, taper=1.2)
    for s in (-1, 1): k.box((0.9, 2.2, 0.8), (s * 0.75, -0.9, 1.8), paint=TIT); k.box((0.8, 0.9, 2.2), (s * 0.75, -1.8, 0), paint=TIT); k.ball(0.6, (s * 1.55, 0.3, 4.1), paint=TGOLD); k.box((0.6, 1.9, 0.55), (s * 1.6, -0.5, 2.7), paint=TIT); k.ball(0.09, (s * 0.25, -0.45, 5.15), paint=RUNE)
    k.group(m, (0, 3.0, 0.9)); k.cyl(1.3, 1.5, 0.8, (0, -1.0, 0.9), n=8, paint=TIT); k.disc(1.0, (0, -1.0, 1.72), paint=RUNE, n=8)
    for s in (-1, 1): k.box((0.9, 0.9, 2.6), (s * 3.8, -1.2, 0.4), paint=TGOLD, taper=0.7); k.crystal(s * 3.8, -1.2, 0.8, 0.22, RUNE, z=3.1)
    k.lamp(0, -1, 10, '#60b8ff')
@model
def uld_discs(k):  # the Discs of Norgannon
    k.dais(5.6, 5.6, 0.8, p=TIT_D, n=2, round_=12); k.cyl(1.2, 0.8, 1.3, (0, 0, 0.8), n=8, paint=TIT)
    for z, r, c in ((2.7, 1.9, TGOLD), (3.5, 1.5, RUNE_F), (4.2, 1.1, TGOLD)): k.cyl(r, r, 0.14, (0, 0, z), rot=(8, 6, 0), n=24, paint=c); k.cyl(r * 0.72, r * 0.72, 0.2, (0, 0, z - 0.02), rot=(8, 6, 0), n=20, paint=TIT)
    k.cyl(0.16, 0.16, 3.0, (0, 0, 2.0), n=8, paint=RUNE)
    for i in range(4): a = i * 1.57 + 0.78; k.box((0.9, 0.9, 3.2), (math.cos(a) * 4.0, math.sin(a) * 4.0, 0), rot=(0, 0, 45), paint=TIT, taper=0.65); k.ball(0.35, (math.cos(a) * 4.0, math.sin(a) * 4.0, 3.5), paint=RUNE)
    k.lamp(0, 0, 10, '#60b8ff')
