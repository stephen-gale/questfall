"""What the old world's dungeons were short of beside pictures of the real ones (Steve, 2026-12-24: "Always use visual
references and a census"; the census, room by room: docs/dungeon-rooms.md): candelabra benches and cloister trees, hanging
lamps, iron tusks, torn banners, hedges, rugs, cobwebs, vats."""
from dungeonkit import *
from dg_halls import reg, F, AW, TS, TD, GP, hazard
from dg_halls2 import DD, DG, HB, HBD, PAN, SD
from dg_caves import cannon

HEDGE = P('#26401e', top='#48702e', blotch=0.4, freq=2, soft=True); IVORY = P('#8a8468', top='#b8b294', smooth=True)
def tree(k, h=4.2, leaf=HEDGE):  # a broad garden tree
    k.tube([(0, 0, -0.1), (0.1, 0, h * 0.35), (-0.1, 0.1, h * 0.7)], [0.3, 0.2, 0.14], WOOD_D, n=7)
    for i in range(5): a = i * 1.26; k.tube([(0, 0, h * 0.5), (math.cos(a) * 0.7, math.sin(a) * 0.7, h * 0.75)], [0.12, 0.05], WOOD_D, n=5); k.ball(1.0, (math.cos(a) * 1.0, math.sin(a) * 1.0, h * 0.85), scale=(1, 1, 0.75), paint=leaf, sub=2, jitter=0.18)
    k.ball(1.2, (0, 0, h * 1.02), scale=(1, 1, 0.75), paint=leaf, sub=2, jitter=0.18)
def cypress(k): k.cyl(0.16, 0.14, 0.7, n=6, paint=WOOD_D); k.cyl(0.75, 0.55, 1.6, (0, 0, 0.5), n=9, paint=HEDGE, rings=3, jitter=0.1); k.cyl(0.55, 0.05, 2.6, (0, 0, 2.0), n=9, paint=HEDGE, rings=4, jitter=0.08)
def hedge(k, stone): k.box((3.6, 1.0, 0.35), paint=stone); k.box((3.4, 0.85, 0.95), (0, 0, 0.3), paint=HEDGE, jitter=0.1)
def tusks(k):  # the orcs' row of iron tusks, curving up out of the floor
    k.box((3.4, 0.7, 0.22), paint=IRON)
    for i in range(5): x = -1.36 + i * 0.68; k.tube([(x, 0.2, 0.1), (x, 0.1, 0.9), (x, -0.25, 1.6), (x, -0.8, 2.1)], [0.2, 0.17, 0.11, 0.01], IRON, n=6)
def lamps(k):  # a chain of lamps from an iron arm
    k.box((0.9, 0.9, 0.4), paint=DD); k.cyl(0.13, 0.1, 3.7, n=6, paint=IRON); k.tube([(0, 0, 3.6), (0.8, 0, 3.9), (1.3, 0, 3.6)], 0.08, IRON, n=5); k.tube([(0, 0, 3.6), (-0.8, 0, 3.9), (-1.3, 0, 3.6)], 0.08, IRON, n=5)
    for s in (-1, 1): k.tube([(s * 1.3, 0, 3.6), (s * 1.3, 0, 2.9)], 0.04, IRON, n=3); k.cyl(0.28, 0.28, 0.1, (s * 1.3, 0, 2.8), n=6, paint=DG); k.cyl(0.2, 0.2, 0.5, (s * 1.3, 0, 2.3), n=6, paint=FIRE2); k.cyl(0.3, 0.12, 0.14, (s * 1.3, 0, 2.18), n=6, paint=DG)
    k.lamp(0, 0, 7, '#ffa050')
def torn(k):  # a highborne banner, long in rags, on its pole
    CL = P('#3e2260', top='#6a4696', soft=True); k.cyl(0.4, 0.3, 0.3, n=8, paint=HBD); k.cyl(0.08, 0.06, 4.6, n=6, paint=WOOD_D); k.tube([(-0.95, 0, 4.3), (0, 0, 4.5), (0.95, 0, 4.3)], 0.06, WOOD_D, n=5)
    for i, L in enumerate((2.5, 1.6, 3.0, 2.0, 2.7)): k.box((0.36, 0.05, L), (-0.76 + i * 0.38, -0.08, 4.25 - L), rot=(0, k.u(-3, 3), 0), paint=CL, taper=1.25)
def web(k): [k.box((0.2, 0.2, h), (x, y, 0), paint=PAN) for x, y, h in ((-1.4, 0.4, 3.0), (1.3, 0.6, 2.3))]; k.box((3.0, 0.2, 0.2), (0, 0.5, 2.7), rot=(0, 13, 0), paint=PAN); k.web((-1.4, 0.4, 2.8), (1.3, 0.6, 2.2), (0.2, -1.2, 0.05), 6); k.web((-1.4, 0.4, 2.6), (-1.4, 0.4, 0.2), (-0.4, -1.0, 0.05), 4)
def vat(k): BREW = G('#7ad83a', 0.4); k.tank(-0.8, 0, 2.7, 0.75, IRON, BREW, SD); k.tank(0.95, 0.2, 2.1, 0.6, IRON, BREW, SD); k.pipe([(-0.8, 0, 2.6), (0.1, 0, 3.0), (0.95, 0.2, 2.1)], 0.1, IRON); k.disc(0.7, (0.2, -0.9, 0.05), paint=BREW, n=9); k.lamp(0, -0.4, 5, '#a0f060')
def hung(k): RC = P('#6a1a16', top='#a03028'); k.box((0.3, 0.3, 4.2), (0.9, 0.5, 0), paint=PAN); k.box((2.0, 0.24, 0.24), (0.1, 0.5, 4.1), paint=PAN); k.tube([(-0.6, 0.5, 4.1), (-0.6, 0.5, 3.4)], 0.05, IRON, n=4); k.cage(-0.6, 0.5, 1.2, 1.2, 1.9, RC, z=1.5)
def rug(k): k.rug(3.2, 5.0, P('#5a2620', top='#7a3a30'), P('#8a6a34')); k.box((1.6, 3.2, 0.055), (0, 0, 0.02), paint=P('#3c1a28', soft=True))
def moss(k):  # a fallen beam and what hangs from it
    MS = P('#3e5a2a', top='#6e8a44', soft=True); [k.box((0.7, 0.7, h), (x, 0, 0), paint=TS) for x, h in ((-1.3, 3.2), (1.3, 3.0))]; k.box((3.8, 0.6, 0.5), (0, 0, 3.0), rot=(0, 3, 0), paint=TD)
    for i in range(8): x = -1.6 + i * 0.45; L = k.u(0.7, 1.9); k.box((0.34, 0.12, L), (x, -0.32, 3.3 - L), rot=(0, k.u(-5, 5), 0), paint=MS, jitter=0.05, taper=1.5)
reg('sfk', bench=lambda k: (k.bench(0, -0.6, 3.0, WOOD_D), k.bench(0, 0.6, 3.0, WOOD_D)))
reg('gno', barrier=lambda k: (k.box((3.2, 0.24, 0.9), (0, 0, 0.45), paint=GP), hazard(k, 3.1, 0, -0.16, 0.7), [k.box((0.2, 0.9, 0.5), (x, 0, 0), paint=IRON) for x in (-1.3, 1.3)], [(k.cyl(0.14, 0.14, 0.12, (x, 0, 1.35), n=7, paint=IRON), k.ball(0.15, (x, 0, 1.52), paint=LAVA2)) for x in (-1.3, 1.3)]))
reg('sml', bench=lambda k: (k.box((2.8, 0.7, 0.16), (0, 0, 0.5), paint=WOOD), [k.box((0.3, 0.6, 0.5), (x, 0, 0), paint=WOOD_D) for x in (-1.1, 1.1)], k.box((2.8, 0.12, 0.7), (0, 0.32, 0.6), rot=(-10, 0, 0), paint=WOOD)), tree=lambda k: (k.cyl(1.4, 1.5, 0.45, n=12, paint=AW), k.cyl(1.2, 1.2, 0.5, n=12, paint=HEDGE), tree(k)))
reg('sma', cannon=lambda k: cannon(k, 0, 0, s=1.15))
reg('smc', cypress=cypress)
reg('smg', yew=cypress)
reg('st', slab=lambda k: (k.box((2.8, 1.5, 0.4), paint=TD), k.box((2.4, 1.1, 0.6), (0, 0, 0.4), paint=TS), k.box((3.0, 1.6, 0.28), (0, 0, 1.0), paint=TD)), bones=lambda k: k.bones(16, 1.3, h=0.7, p=IVORY), moss=moss)
reg('brd', lamps=lamps)
for code in ('lbrs', 'ubrs'): reg(code, tusks=tusks)
for code in ('dme', 'dmw'): reg(code, banner=torn)
for code in ('dme', 'dmw', 'dmn'): reg(code, hedge=lambda k: hedge(k, HB))
reg('dmw', tree=lambda k: (k.box((2.2, 2.2, 0.55), paint=HB), k.box((1.9, 1.9, 0.6), paint=HEDGE), tree(k, 4.6, P('#2a4428', top='#4a6a3c', blotch=0.4, soft=True))))
reg('sch', rug=rug, web=web, vat=vat, cage_red=hung)
