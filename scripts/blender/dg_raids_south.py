# The old world's southern raids. Zul'Gurub: warm carved stone in steps under teal bands, timber props, snakes' heads and
# jungle over all of it. The Ruins of Ahn'Qiraj: grey-violet blocks cut with square spirals, six-sided doors, violet
# obelisks, orange crystal and the hive's red flesh growing over them. The Temple of Ahn'Qiraj: violet-blue hive walls
# ribbed and combed, orange drops hanging in them, a brown sand floor, and dark blue stone where the temple shows through.
# As dg_raids.py; the rooms are in scripts/wow-maps/raids/dungeons.txt.
from dungeonkit import *
from dg_halls import reg, F
from dg_outland import ring, around, at, horn

def spiral(k, x, y, z, s, p, rot=0, t=0.09):   # their square spiral, cut in a face that looks toward the door
    m = k.mark(); w = 0.14 * s
    for x0, z0, x1, z1 in ((-0.5, 0, -0.5, 1), (-0.5, 1, 0.5, 1), (0.5, 0.2, 0.5, 1), (-0.22, 0.2, 0.5, 0.2), (-0.22, 0.2, -0.22, 0.7), (-0.22, 0.68, 0.2, 0.68)):
        k.box((abs(x1 - x0) * s + w, t, abs(z1 - z0) * s + w), ((x0 + x1) / 2 * s, 0, min(z0, z1) * s), paint=p)
    k.group(m, (x, y, z), (0, 0, rot))
def hexring(k, r, w, p, z=0, y=0, d=0.5, x=0, n=6):   # a six-sided frame, standing
    for i in range(n):
        a = (i + 0.5) / n * 6.2832; L = 2 * (r + w / 2) * math.tan(math.pi / n)
        m = k.mark(); k.box((L, d, w), (0, 0, r - w * 0.1), paint=p); k.group(m, (0, 0, 0), (0, math.degrees(a) + 90, 0)); k.group(m, (x, y, z))
def hexcell(k, x, y, z, r, rim, core, d=0.35):   # one cell of a comb, facing the door
    k.cyl(r, r * 0.86, d, (x, y, z), rot=(90, 0, 0), n=6, paint=rim); k.cyl(r * 0.68, r * 0.62, 0.06, (x, y - d + 0.02, z), rot=(90, 0, 0), n=6, paint=core)

# ==== Zul'Gurub ====
ZS = P('#7c6040', top='#b8955f', blotch=0.35, var='#5e6a34', freq=0.8); ZD = P('#523c26', top='#806240', blotch=0.3); ZB = P('#6c5a3c', top='#9c8a58', blotch=0.45, var='#4c6230', freq=0.9); TEAL = P('#1c5e58', top='#36988a', dark=0.7, blotch=0.3, var='#164a4e', freq=2)
TIM = P('#4c3622', top='#7c5e3c', blotch=0.35, var='#3a2a1a'); VINE = P('#33481e', top='#5e7a34', smooth=True, blotch=0.3); LEAF = P('#2c6420', top='#6aae3c', dark=0.7, soft=True); BAMB = P('#4a7a26', top='#96b84a', dark=0.7); MOS = P('#3c5a22', top='#6c8c36', smooth=True, soft=True, blotch=0.5, var='#56662a')
BLUD = P('#5c0a0c', top='#8e1814', dark=0.8); BLOOD = G('#b01410', 0.45); MOJO = G('#70e848', 0.6); SNAK = P('#5c5038', top='#94825a', blotch=0.35, var='#46502e'); OCH = P('#9a3a1c', top='#cc6430', dark=0.7); TIGR = P('#a85a20', top='#d88838', blotch=0.2); PANT = P('#1c1c26', top='#3e3e50', blotch=0.2); EYE = G('#ffc030', 0.8)
def course(k, w, d, h, z=0, x=0, y=0, band=True, j=0.04):   # a step of a Gurubashi building: stone, a teal band, a coping
    k.box((w, d, h), (x, y, z), paint=ZS, jitter=j)
    if band: k.box((w + 0.1, d + 0.1, 0.34), (x, y, z + h - 0.36), paint=TEAL); k.box((w + 0.36, d + 0.36, 0.24), (x, y, z + h), paint=ZD)
def bamboo(k, x, y, n, h):
    for i in range(n):
        a = i * 2.4; r = 0.18 + 0.16 * i ** 0.6; hx = h * (0.7 + 0.3 * ((i * 7) % 5) / 4); lx, ly = math.cos(a) * r, math.sin(a) * r
        k.cyl(0.075, 0.05, hx, (x + lx, y + ly, 0), rot=(ly * 9, -lx * 9, 0), n=5, paint=BAMB)
        for j in range(3): b = a + j * 2.1; z = hx * (0.6 + 0.18 * j); k.tube([(x + lx * 1.2, y + ly * 1.2, z), (x + lx * 1.4 + math.cos(b) * 0.45, y + ly * 1.4 + math.sin(b) * 0.45, z + 0.2), (x + lx * 1.5 + math.cos(b) * 0.95, y + ly * 1.5 + math.sin(b) * 0.95, z - 0.12)], [0.05, 0.16, 0.02], LEAF, n=3, flat=(1, 0.25))
def drape(k, x, y, z, L, n=3, dx=0.35):   # vines down a face
    for i in range(n): q = L * (0.6 + 0.4 * ((i * 3) % 4) / 3); X = x + i * dx; k.tube([(X, y, z), (X + 0.06, y - 0.08, z - q * 0.5), (X - 0.04, y - 0.04, z - q)], [0.08, 0.07, 0.03], VINE, n=4); [k.dia(0.17, X + 0.05 * (-1) ** j, y - 0.1, z - q * (0.2 + 0.25 * j), LEAF, 0.05) for j in range(3)]
def post(k, x, y, h, r=0.2): k.box((r * 2.2, r * 2.2, h), (x, y, 0), paint=TIM, jitter=0.03); k.box((r * 3.2, r * 3.2, 0.3), (x, y, h), paint=ZB, jitter=0.05)
def cobra(k, x, y, s, rot=0, p=SNAK):   # one of the great stone snakes' heads that watch the roads
    def f():
        k.tube([(0, 0.7, 0), (0, 0.55, 1.2), (0, 0.35, 2.3), (0, 0.05, 3.1)], [0.75, 0.62, 0.55, 0.5], p, n=8)
        k.ball(1, (0, 0.38, 2.15), scale=(1.45, 0.34, 1.5), paint=p, sub=2); k.ball(1, (0, -0.35, 3.2), scale=(0.6, 0.95, 0.42), paint=p, sub=2); k.box((0.8, 1.0, 0.16), (0, -0.45, 2.78), rot=(10, 0, 0), paint=P('#3a3020'))
        [k.ball(0.13, (q * 0.42, -0.75, 3.36), paint=OCH) for q in (-1, 1)]; [k.cyl(0.08, 0, 0.42, (q * 0.3, -1.02, 3.0), rot=(180, 0, 0), n=5, paint=BONE) for q in (-1, 1)]
        [k.box((1.0 - 0.1 * i, 0.1, 0.16), (0, 0.06 - 0.03 * i, 1.1 + i * 0.42), paint=(TEAL, OCH)[i % 2]) for i in range(4)]; [k.dia(0.3, q * 0.85, 0.06, 2.3, OCH, 0.08) for q in (-1, 1)]
    m = k.mark(); f(); k.group(m, (x, y, 0), (0, 0, rot), s)
def mask(k, x, y, z, s, p=TIM, rot=0, eyes=EYE):   # a voodoo mask: long, horned, painted
    m = k.mark(); k.box((1.1, 0.3, 1.7), (0, 0, 0), paint=p, taper=1.25); k.box((0.3, 0.3, 0.8), (0, -0.2, 0.55), paint=OCH, taper=0.6); k.box((0.7, 0.14, 0.26), (0, -0.14, 0.18), paint=BLACK); [k.cyl(0.05, 0, 0.2, (q * 0.2, -0.22, 0.44), rot=(180, 0, 0), n=4, paint=BONE) for q in (-1, 0, 1)]
    for q in (-1, 1): k.box((0.3, 0.12, 0.2), (q * 0.33, -0.15, 1.08), rot=(0, q * 14, 0), paint=eyes); k.box((0.4, 0.1, 0.12), (q * 0.35, -0.14, 0.75), rot=(0, -q * 20, 0), paint=TEAL); horn(k, [(q * 0.55, 0, 1.5), (q * 1.0, 0, 1.8), (q * 1.05, 0, 2.4)], 0.13, BONE, 5)
    [k.box((0.16, 0.1, 0.7), ((i - 2) * 0.24, 0.05, 1.65), rot=(0, (i - 2) * 10, 0), paint=(OCH, TEAL, OCH)[i % 3], taper=0.4) for i in range(5)]; k.group(m, (x, y, z), (0, 0, rot), s)
def cat(k, x, y, z, s, p, stripe=None, rot=0):   # a seated great cat in stone
    def f():
        k.tube([(0, 0.8, 0.35), (0, 0.55, 1.1), (0, 0.1, 1.95), (0, -0.05, 2.5)], [0.62, 0.72, 0.55, 0.4], p, n=9); [k.ball(1, (q * 0.55, 0.55, 0.42), scale=(0.34, 0.62, 0.44), paint=p, sub=2) for q in (-1, 1)]; [k.tube([(q * 0.36, -0.1, 1.7), (q * 0.38, -0.35, 0.9), (q * 0.38, -0.4, 0.1)], [0.27, 0.2, 0.2], p, n=7) for q in (-1, 1)]; [k.box((0.4, 0.6, 0.22), (q * 0.38, -0.55, 0), paint=p) for q in (-1, 1)]
        k.ball(0.5, (0, -0.2, 2.75), scale=(1, 1, 0.9), paint=p, sub=2); k.box((0.42, 0.42, 0.34), (0, -0.62, 2.48), paint=p, bevel=0.06, taper=0.8); k.box((0.3, 0.1, 0.1), (0, -0.84, 2.54), paint=BLACK)
        for q in (-1, 1): k.cyl(0.18, 0.02, 0.4, (q * 0.34, -0.08, 3.05), n=4, paint=p); k.box((0.16, 0.08, 0.1), (q * 0.22, -0.63, 2.86), paint=EYE); k.cyl(0.05, 0, 0.26, (q * 0.13, -0.78, 2.5), rot=(180, 0, 0), n=4, paint=BONE)
        if stripe: [k.tube([(-0.62 + 0.06 * i, 0.15 - 0.1 * i, 0.9 + i * 0.42), (0, -0.62 + 0.09 * i, 0.95 + i * 0.42), (0.62 - 0.06 * i, 0.15 - 0.1 * i, 0.9 + i * 0.42)], 0.07, stripe, n=4) for i in range(3)]
        k.tube([(0.2, 1.3, 0.2), (1.0, 1.2, 0.2), (1.25, 0.4, 0.2), (1.1, -0.2, 0.25)], [0.2, 0.17, 0.15, 0.1], p, n=6)
    m = k.mark(); f(); k.group(m, (x, y, z), (0, 0, rot), s)
def drum(k, x, y, s=1.0, z=0): k.cyl(0.42 * s, 0.55 * s, 0.85 * s, (x, y, z), n=9, paint=TIM); k.cyl(0.6 * s, 0.6 * s, 0.1 * s, (x, y, z + 0.8 * s), n=9, paint=OCH); k.disc(0.54 * s, (x, y, z + 0.92 * s), n=9, paint=P('#c8ac7c', dark=0.8)); [k.dia(0.22 * s, x + math.cos(a) * 0.5 * s, y + math.sin(a) * 0.5 * s, z + 0.45 * s, TEAL, 0.05) for a in (4.0, 4.71, 5.4)]
reg('zg',
    block=lambda k: (course(k, 4.1, 4.1, 2.3), course(k, 3.1, 3.1, 1.5, 2.5, 0.1, 0.2), spiral(k, -1.0, -2.08, 0.55, 0.9, ZD), spiral(k, 1.0, -2.08, 0.55, 0.9, ZD), drape(k, 0.2, -2.25, 2.3, 1.7)),
    block_b=lambda k: (k.box((4.1, 4.1, 1.7), paint=ZB, jitter=0.12), k.box((2.3, 2.7, 1.2), (-0.7, 0.4, 1.7), paint=ZS, jitter=0.14), k.ball(1.5, (1.0, 0.4, 1.4), scale=(1, 1.1, 0.5), paint=MOS, sub=2), k.rock(0.6, (1.1, -1.7, 0.6), paint=ZB), bamboo(k, 1.0, 0.6, 5, 4.6), drape(k, -1.7, -2.1, 1.7, 1.3)),
    block_c=lambda k: (k.heap(MOS, 2.5, 2.4, 5), k.tube([(0, 0.4, 0), (0.1, 0.4, 2.4), (-0.1, 0.5, 5.4)], [1.0, 0.62, 0.5], TIM, n=8), [k.tube([(0, 0.4, 1.4), (math.cos(a) * 1.2, 0.4 + math.sin(a) * 1.2, 0.8), (math.cos(a) * 2.1, 0.4 + math.sin(a) * 2.1, 0.2)], [0.4, 0.3, 0.12], TIM, n=6) for a in (3.6, 4.8, 5.9)], [k.fern(x, y, 0.9, LEAF, 6) for x, y in ((-1.7, -1.5), (1.6, -1.6))]),
    low=lambda k: (k.box((4.02, 0.8, 0.6), paint=ZS, jitter=0.05), k.box((4.04, 0.95, 0.2), (0, 0, 0.6), paint=TEAL), [k.box((0.7, 1.05, 0.3), (x, 0, 0.72), paint=ZD) for x in (-1.6, 1.6)]),
    col=lambda k: (k.box((1.3, 1.3, 0.5), paint=ZD), k.box((0.9, 0.9, 3.0), (0, 0, 0.5), paint=ZS, jitter=0.05), k.box((1.2, 1.2, 0.35), (0, 0, 2.3), paint=TEAL), k.box((1.3, 1.3, 0.4), (0, 0, 3.5), paint=ZD), spiral(k, 0, -0.48, 0.9, 0.7, ZD)),
    torch=lambda k: (k.box((0.7, 0.7, 0.3), paint=ZD), k.box((0.42, 0.42, 1.2), (0, 0, 0.3), paint=TIM), k.box((0.6, 0.6, 0.18), (0, 0, 1.0), paint=TEAL), k.cyl(0.25, 0.48, 0.35, (0, 0, 1.5), n=8, paint=ZB), k.flame(0, 0, 1.8, 0.4), k.lamp(0, 0, 7, '#ffb060')),
    floor=lambda k: k.floor('plain', F('#5a6a34', 0.35)), floor2=lambda k: k.floor('slabs', F('#8a7048'), F('#5c5a34')), floor3=lambda k: k.floor('slabs', F('#94784e'), F('#6a5232')),
    fern=lambda k: (k.fern(0, 0, 1.2, LEAF, 8), k.fern(0.9, 0.3, 0.8, BAMB, 6)), bamboo=lambda k: bamboo(k, 0, 0, 8, 4.4), urns=lambda k: (k.urn(0, 0, 1.2, OCH), k.urn(0.8, 0.3, 0.9, TEAL), k.urn(0.15, 0.85, 0.7, ZB)), drums=lambda k: (drum(k, 0, 0, 1.1), drum(k, 1.0, 0.4, 0.75)),
    pikes=lambda k: (k.pike(0, 0, 2.6, TIM), k.pike(0.7, 0.4, 2.0, TIM, lean=8), k.bones(4, 0.6, 0.2, -0.4)), stele=lambda k: (k.box((1.3, 0.5, 2.3), rot=(4, 0, 5), paint=ZB, jitter=0.06, taper=0.9), spiral(k, 0, -0.34, 0.9, 0.7, ZD), k.fern(0.8, -0.2, 0.6, LEAF, 5)), head=lambda k: (cobra(k, 0, 0, 0.62), k.rubble(4, 0.8, 1.2, ZB, (0.15, 0.3))),
    thorns=lambda k: k.thorn([(-1.5, 0.2, -0.2), (-1.0, 0, 1.3), (0.2, 0.1, 1.9), (1.1, -0.1, 0.9), (1.6, 0, -0.2)], 0.24, VINE, 9), eggs=lambda k: (k.eggs(5, 0.7, P('#c8c4b0', top='#f0ecd8', smooth=True)), k.web((-1, 0.3, 0), (1, 0.3, 0), (0, 0.5, 1.4))), skulls=lambda k: (k.cyl(0.8, 0.7, 0.5, n=9, paint=ZD), [k.skull(x, y, z, 0.8, rot=r) for x, y, z, r in ((-0.3, -0.2, 0.5, 10), (0.35, 0, 0.5, -20), (0, 0.05, 0.9, 0))]))
def stair(k, w, h, y, d, n=7, x=0):   # a long timbered stair up to a height, its foot toward the door, rails of rope
    for i in range(n): k.box((w, d / n + 0.05, h * (i + 1) / n), (x, y - d + d * (i + 0.5) / n, 0), paint=ZS if i % 2 else ZB)
    for s in (-1, 1): X = x + s * (w / 2 + 0.2); k.tube([(X, y - d - 0.1, 0.5), (X, y, h + 0.5)], 0.17, TIM, n=4); [k.box((0.42, 0.42, 0.55), (X, y - d + d * t, h * t + 0.3), paint=ZB) for t in (0.02, 0.5, 0.98)]
@model
def zg_gate(k):   # the way in from the jungle: a stepped arch crowned with a stone wheel, two snakes before it
    for s in (-1, 1): course(k, 2.0, 2.2, 2.4, 0, s * 2.7, 1.4); course(k, 1.6, 1.8, 2.0, 2.6, s * 2.6, 1.4); k.box((0.4, 0.4, 4.2), (s * 1.5, 0.4, 0), paint=TIM); cobra(k, s * 4.4, -1.4, 0.95, s * 12); drape(k, s * 2.7 - 0.4, 0.2, 4.4, 2.2)
    k.box((5.8, 1.7, 0.9), (0, 1.4, 4.8), paint=ZS); k.box((6.0, 1.9, 0.3), (0, 1.4, 5.5), paint=TEAL); k.box((6.3, 2.2, 0.25), (0, 1.4, 5.8), paint=ZD); k.cyl(1.15, 1.15, 0.7, (0, 1.75, 6.6), rot=(90, 0, 0), n=12, paint=ZB); k.cyl(0.75, 0.75, 0.12, (0, 1.07, 6.6), rot=(90, 0, 0), n=12, paint=ZD); k.dia(0.7, 0, 0.93, 6.6, OCH, 0.1); [k.pike(s * 1.9, -2.2, 2.6, TIM, lean=s * 6) for s in (-1, 1)]
@model
def zg_coil(k):   # Venoxis's: a stone serpent wound round a pillar, his altar before it
    k.dais(6.6, 6.0, 0.6, 0, 0.8, ZD, 2); k.box((1.8, 1.8, 5.0), (0, 1.4, 0.6), paint=ZS, jitter=0.06); k.box((2.0, 2.0, 0.35), (0, 1.4, 5.3), paint=TEAL); k.box((2.3, 2.3, 0.3), (0, 1.4, 5.65), paint=ZD); spiral(k, 0, 0.46, 1.2, 1.1, ZD)
    pts = [(math.cos(a) * (2.3 - a * 0.045), 1.4 + math.sin(a) * (2.3 - a * 0.045), 0.9 + a * 0.26) for a in [i * 0.62 for i in range(24)]]; k.tube(pts + [(0.6, -0.4, 5.6), (0.1, -1.2, 5.9)], [0.12 + min(1, i / 8) * 0.4 for i in range(24)] + [0.5, 0.4], P('#2e6a38', top='#6aa84a', blotch=0.3, var='#8a9a3a', freq=2, smooth=True), n=8)
    k.ball(1, (0.0, -1.75, 5.85), scale=(0.62, 0.9, 0.4), paint=SNAK, sub=2); [k.ball(0.13, (s * 0.42, -2.1, 6.0), paint=EYE) for s in (-1, 1)]; [k.cyl(0.07, 0, 0.5, (s * 0.25, -2.4, 5.7), rot=(180, 0, 0), n=4, paint=BONE) for s in (-1, 1)]
    k.box((2.0, 1.0, 0.9), (0, -2.0, 0.0), paint=ZS); k.box((2.1, 1.1, 0.2), (0, -2.0, 0.72), paint=TEAL); k.box((2.3, 1.3, 0.18), (0, -2.0, 0.92), paint=ZD); k.cyl(0.35, 0.6, 0.3, (0, -2.0, 1.1), n=9, paint=ZB); k.disc(0.5, (0, -2.0, 1.42), paint=MOJO, n=9); [k.brazier(s * 3.6, -1.6, ZD, fire=MOJO, fire2=G('#c0ff80', 0.8), colour='#90e860') for s in (-1, 1)]
@model
def zg_roost(k):   # Jeklik's: the bat god over a guano-streaked stone, his wings a roof
    k.dais(5.6, 4.6, 0.5, 0, 0.8, ZD, 1); k.box((1.7, 1.5, 3.0), (0, 1.5, 0.5), paint=ZS, jitter=0.07); B = P('#3a2a2c', top='#6e5450', blotch=0.3); k.ball(1, (0, 1.2, 4.0), scale=(0.85, 0.7, 1.05), paint=B, sub=2); k.ball(0.6, (0, 0.75, 5.05), paint=B, sub=2); k.box((0.36, 0.4, 0.26), (0, 0.25, 4.85), paint=B)
    for s in (-1, 1):
        k.cyl(0.24, 0.02, 0.9, (s * 0.38, 0.85, 5.4), rot=(0, s * 14, 0), n=4, paint=B); k.ball(0.11, (s * 0.24, 0.22, 5.18), paint=EYE); k.tube([(s * 0.6, 1.4, 4.5), (s * 2.0, 1.5, 6.0), (s * 3.9, 1.2, 5.3)], [0.24, 0.18, 0.06], B, n=6)
        for i in range(3): k.tube([(s * 2.0, 1.5, 5.95), (s * (1.5 + i * 1.0), 1.35, 4.3), (s * (1.2 + i * 1.15), 1.1, 3.0 + i * 0.4)], [0.12, 0.09, 0.03], B, n=4)
        for i in range(2): k.box((1.0, 0.06, 1.9), (s * (1.75 + i * 0.95), 1.45, 3.4 + i * 0.4), rot=(0, s * (14 + i * 8), 0), paint=BLUD, taper=1.2)
        k.pike(s * 2.6, -1.4, 2.6, TIM, lean=s * 5); k.candles(s * 1.6, -0.7, 1.2, ZD)
    k.bones(12, 1.6, 0, -1.9, 0.4); k.rubble(6, 2.6, 3.8, ZB)
@model
def zg_totem(k):   # Nat's old spot: a plank pier's end, his rod and tub, the fish the trolls carved
    [k.box((0.62, 3.6, 0.14), (-1.5 + i * 0.66, 0.4 + 0.1 * (i % 2), 0.45), paint=(WOOD, WOOD_L)[i % 2], jitter=0.02) for i in range(5)]; [k.cyl(0.16, 0.14, 1.1, (x, y, 0), n=6, paint=TIM) for x in (-1.9, 1.5) for y in (-1.3, 2.1)]
    k.barrel(-1.1, 1.2, z=0.59, s=0.8); k.crate(0.0, 1.5, 0.7, z=0.59); k.tube([(0.9, 0.2, 0.6), (1.2, -1.0, 1.9), (1.7, -2.6, 2.9), (2.1, -3.3, 2.9)], [0.07, 0.05, 0.03, 0.02], WOOD_L, n=5); k.tube([(2.1, -3.3, 2.9), (2.15, -3.4, 0.1)], 0.02, ROPE, n=3)
    k.box((0.9, 0.9, 3.4), (3.0, 1.6, 0), paint=TIM, jitter=0.05); mask(k, 3.0, 1.1, 0.8, 0.8); FISH = P('#2e6a72', top='#6ab0a8', smooth=True); k.tube([(2.0, 1.6, 4.1), (2.9, 1.5, 4.2), (3.7, 1.6, 4.1), (4.2, 1.6, 4.1), (4.7, 1.6, 4.5)], [0.12, 0.62, 0.45, 0.14, 0.34], FISH, n=8, flat=(0.6, 1)); k.ball(0.1, (2.35, 1.22, 4.3), paint=EYE); [k.fern(x, y, 0.8, LEAF, 6) for x, y in ((-2.6, 1.8), (3.6, 0.3), (2.2, 2.4))]
@model
def zg_altar(k):   # the Altar of the Blood God: his stepped island, stair and siphons, blood running down it
    course(k, 9.0, 5.6, 1.6, 0, 0, 2.6); course(k, 6.6, 4.2, 1.6, 1.85, 0, 3.0); course(k, 3.4, 2.6, 1.7, 3.7, 0, 3.3); stair(k, 2.0, 3.4, 0.9, 3.6, 9); k.box((2.2, 1.0, 1.5), (0, 3.4, 5.6), paint=ZS); k.box((2.4, 1.2, 0.3), (0, 3.4, 6.8), paint=TEAL); k.box((2.6, 1.4, 0.25), (0, 3.4, 7.1), paint=ZD); mask(k, 0, 2.8, 5.5, 0.85, OCH)
    [k.box((0.35, 0.35, 1.9), (s * x, 0.0 if x > 3 else 1.1, 0 if x > 3 else 1.8), paint=TIM) for s in (-1, 1) for x in (4.2, 2.9)]; [spiral(k, s * 2.9, -0.24, 0.35, 0.8, ZD) for s in (-1, 1)]
    for s in (-1, 1): k.box((0.5, 0.12, 3.2), (s * 1.6, 0.75, 0.2), paint=BLUD); k.tube([(s * 4.0, 1.0, 1.9), (s * 5.2, 0.4, 3.4), (s * 5.0, -0.4, 4.8), (s * 4.0, -0.9, 5.1)], [0.34, 0.28, 0.2, 0.04], P('#7a1418', top='#c0342a', smooth=True), n=7); k.brazier(s * 2.2, -1.9, ZD, h=1.0); k.cyl(0.9, 1.1, 0.4, (s * 3.8, -1.7, 0), n=10, paint=ZD); k.disc(0.95, (s * 3.8, -1.7, 0.42), paint=BLOOD, n=10); drape(k, s * 3.9 - 0.3, -0.25, 1.5, 1.2)
    k.lamp(0, -1.5, 10, '#ff8a60')
@model
def zg_cauldron(k):   # Jin'do's: three brews under a gallows of masks, skulls set round them
    k.dais(6.8, 4.6, 0.4, 0, 0.8, ZD, 1); [post(k, s * 3.2, 2.2, 4.6, 0.24) for s in (-1, 1)]; k.box((7.4, 0.4, 0.4), (0, 2.2, 4.4), paint=TIM); [mask(k, x, 2.0, 2.6 + (x == 0) * 0.2, 0.9 + 0.35 * (x == 0), (TIM, OCH, P('#3a2a48', top='#6a4a80'))[int(x / 2 + 1)]) for x in (-2, 0, 2)]
    k.cauldron(0, 0.2, 1.25, MOJO, IRON, z=0.4); k.cauldron(-2.4, -0.9, 0.8, VIOLET, IRON); k.cauldron(2.4, -0.9, 0.8, BLOOD, IRON); [k.pike(x, y, 2.4, TIM, lean=l) for x, y, l in ((-4.2, 0.6, -6), (4.2, 0.6, 6), (-1.1, -2.4, -4), (1.3, -2.5, 5))]; drum(k, -3.9, -1.9, 1.0); drum(k, 4.0, -2.0, 1.2); k.bones(6, 1.0, 0, -1.9, 0.3); k.lamp(0, -0.5, 11, '#a0f070')
@model
def zg_panther(k):   # Bethekk's temple: timbered storeys under a teal eave, her black likeness at the stair
    course(k, 8.0, 4.0, 1.9, 0, 0, 2.6, j=0.03); course(k, 6.0, 3.0, 1.9, 2.15, 0, 2.9, j=0.03); k.box((6.8, 3.6, 0.3), (0, 2.9, 4.3), paint=TEAL); k.box((7.0, 3.9, 1.1), (0, 2.9, 4.6), paint=ZS, taper=0.62); k.box((4.4, 2.4, 0.3), (0, 2.9, 5.6), paint=TEAL); k.box((4.6, 2.6, 0.22), (0, 2.9, 5.9), paint=ZD); [k.box((0.38, 0.38, 2.4), (x, 0.4, 0), paint=TIM) for x in (-3.8, 3.8)]; [k.box((0.34, 0.34, 2.0), (x, 1.2, 2.2), paint=TIM) for x in (-2.8, -1.0, 1.0, 2.8)]
    k.box((1.5, 0.2, 1.5), (0, 1.36, 2.3), paint=BLACK); stair(k, 1.9, 2.0, 0.6, 2.2, 6); [cat(k, s * 2.7, -0.7, 0.55, 0.85, PANT, rot=s * 10) for s in (-1, 1)]; [k.box((1.7, 2.0, 0.55), (s * 2.7, -0.65, 0), paint=ZD) for s in (-1, 1)]; [spiral(k, s * 1.9, 1.36, 2.6, 0.8, ZD) for s in (-1, 1)]; [k.brazier(s * 4.2, -1.4, ZD) for s in (-1, 1)]; drape(k, 3.0, 0.4, 1.9, 1.5)
@model
def zg_tiger(k):   # Thekal's: Shirvallah's great tiger in ochre stone, a gong and the claw posts
    k.dais(5.8, 4.6, 0.9, 0, 1.2, ZD, 2); cat(k, 0, 1.4, 0.9, 1.6, TIGR, PANT); [k.box((0.3, 0.3, 3.2), (3.4 + s * 1.1, -0.4, 0), paint=TIM) for s in (-1, 1)]; k.box((2.9, 0.3, 0.3), (3.4, -0.4, 3.1), paint=TIM); k.cyl(0.95, 0.95, 0.12, (3.4, -0.34, 1.9), rot=(90, 0, 0), n=14, paint=BRASS); k.cyl(0.3, 0.3, 0.2, (3.4, -0.3, 1.9), rot=(90, 0, 0), n=10, paint=GOLD); [k.chain((3.4 + s * 0.6, -0.4, 3.1), (3.4 + s * 0.6, -0.4, 2.6)) for s in (-1, 1)]
    for x, y in ((-3.4, 0.2), (-4.2, 1.4)): k.box((0.55, 0.55, 2.8), (x, y, 0), paint=TIM, jitter=0.05); [k.box((0.5, 0.06, 0.08), (x, y - 0.3, 1.5 + i * 0.25), rot=(0, 28, 0), paint=WOOD_L) for i in range(3)]; k.cyl(0.4, 0.4, 0.16, (x, y, 2.2), n=8, paint=OCH)
    drum(k, -2.6, -1.7, 1.2); drum(k, -3.7, -1.5, 0.85); k.bones(7, 1.0, 1.3, -2.2, 0.35); [k.brazier(s * 1.9, -1.2, ZD) for s in (-1, 1)]
@model
def zg_madness(k):   # the Edge of Madness: thorned vines thick as trees through a carved tower, the summoning fire
    k.box((2.8, 2.2, 5.6), (0, 2.8, 0), paint=ZS, jitter=0.06, taper=0.86); k.box((2.7, 2.1, 0.4), (0, 2.8, 5.2), paint=TEAL); k.box((3.0, 2.4, 0.3), (0, 2.8, 5.6), paint=ZD); spiral(k, 0, 1.72, 2.6, 1.3, ZD); k.skull(0, 1.55, 4.6, 1.3)
    k.thorn([(-1.4, 3.0, -0.2), (-2.4, 2.4, 2.0), (-4.2, 2.0, 3.6), (-5.0, 1.6, 2.2), (-4.2, 1.3, 1.0), (-3.2, 1.2, 1.8), (-3.4, 1.0, 2.8)], 0.42, VINE, 16); k.thorn([(1.2, 3.2, -0.2), (2.0, 2.2, 3.4), (3.6, 1.8, 5.0), (5.0, 1.5, 3.4), (4.4, 1.2, 1.8), (3.4, 1.0, 2.4)], 0.44, VINE, 16); k.thorn([(4.6, 1.8, -0.2), (4.0, -0.4, 1.0), (4.8, -1.8, -0.1)], 0.3, VINE, 8)
    k.cyl(1.5, 1.4, 0.35, (0, -1.0, 0), n=6, paint=ZD); k.cyl(0.7, 0.95, 0.5, (0, -1.0, 0.35), n=8, paint=ZB); k.flame(0, -1.0, 0.8, 0.8); k.flame(0.3, -1.1, 0.8, 0.5, VIOLET, VIOLET); [(k.box((0.9, 0.9, 1.7), (x, y, 0), paint=ZS, taper=0.85), k.skull(x, y - 0.1, 1.7, 1.0, rot=-x * 6)) for x, y in ((-2.7, -1.3), (2.5, -1.5))]; k.lamp(0, -1, 10, '#ffa870')
@model
def zg_web(k):   # Mar'li's: the spider goddess on her stone, webbed to the posts, her brood's eggs under her
    k.dais(5.4, 4.2, 0.8, 0, 1.4, ZD, 2); S = P('#2e2630', top='#5c4a58', blotch=0.3); k.ball(1, (0, 2.2, 2.6), scale=(1.35, 1.5, 1.2), paint=S, sub=2); k.ball(0.75, (0, 0.7, 2.2), paint=S, sub=2); k.dia(0.4, 0, 0.8, 3.4, BLOOD, 0.05); [k.ball(0.1, (s * x, 0.02, 2.35 + z), paint=EYE) for s in (-1, 1) for x, z in ((0.16, 0), (0.38, 0.12), (0.2, 0.28))]; [horn(k, [(s * 0.25, 0.1, 1.9), (s * 0.35, -0.2, 1.6), (s * 0.15, -0.3, 1.2)], 0.13, BONE, 5) for s in (-1, 1)]
    for s in (-1, 1): [k.tube([(s * 0.6, 1.0 + i * 0.35, 2.3), (s * (1.9 + (i % 2) * 0.4), 0.2 + i * 1.0, 3.7), (s * (3.0 + (i % 3 == 1) * 0.5), -0.7 + i * 1.35, 0.1)], [0.2, 0.17, 0.05], S, n=5) for i in range(4)]; post(k, s * 4.2, 2.6, 4.4, 0.24); k.web((s * 4.2, 2.6, 4.2), (s * 1.0, 2.6, 3.6), (s * 4.2, 2.6, 0.4), 5); k.web((s * 4.1, 2.5, 3.0), (s * 4.4, -0.8, 0.0), (s * 2.6, 2.2, 0.8), 4); k.cocoon(s * 3.7, -1.2, 1.7, 0, 0.42, s * 6)
    k.eggs(9, 1.1, P('#c8c4b0', top='#f0ecd8', smooth=True), 0, -1.6)
@model
def zg_arena(k):   # Mandokir's: the overlook's rail of teal and timber, a raptor's great skull, his victims' spears
    k.dais(8.0, 3.4, 1.2, 0, 2.6, ZS, 2); [post(k, x, 1.4, 3.4, 0.24) for x in (-3.8, 3.8)]; [k.box((2.4, 0.5, 0.7), (s * 2.6, 1.3, 1.2), paint=TEAL) for s in (-1, 1)]; [k.box((2.7, 0.7, 0.2), (s * 2.6, 1.3, 1.9), paint=ZD) for s in (-1, 1)]; [post(k, x, 3.9, 4.6, 0.26) for x in (-3.6, 0, 3.6)]; k.box((8.4, 0.4, 0.4), (0, 3.9, 4.5), paint=TIM)
    for x in (-1.8, 1.8): k.box((1.9, 0.08, 2.4), (x, 3.7, 2.0), paint=BLUD); k.dia(0.8, x, 3.6, 3.3, EYE, 0.05); [k.cyl(0.3, 0, 0.5, (x - 0.6 + i * 0.6, 3.7, 2.02), rot=(180, 0, 0), n=4, paint=BLUD) for i in range(3)]
    k.skull(0, 0.6, 0.6, 2.6, horns=True); k.box((2.4, 1.6, 0.6), (0, 0.6, 0), paint=ZD); [k.pike(x, y, h, TIM, lean=l) for x, y, h, l in ((-2.6, -0.8, 2.8, -8), (-3.6, -0.3, 2.3, -14), (2.7, -0.9, 2.7, 8), (3.7, -0.2, 2.4, 12))]; [k.brazier(s * 1.9, -0.5, ZD) for s in (-1, 1)]; k.bones(8, 1.3, 0, -1.4, 0.35)

# ==== the Ruins of Ahn'Qiraj ====
QS = P('#564c50', top='#8e7f7c', blotch=0.35, var='#6a5652', freq=0.7); QD = P('#362f38', top='#5e535c', blotch=0.3); QC = P('#463c42', top='#72656a', blotch=0.3); OBE = P('#322a5a', top='#5c50a0', blotch=0.3, var='#26305e', freq=1.2); OBG = G('#5a6aff', 0.4); QSA = P('#8c6440', top='#c89a64', smooth=True, soft=True, blotch=0.25)
QXT = G('#ff7a20', 0.55, '#c0521c'); QXD = P('#7a2a12', top='#e0702a', dark=0.7, blotch=0.4, var='#ff9a40', freq=2); FLS = P('#5a2622', top='#a8523c', smooth=True, blotch=0.45, var='#7a3040', freq=1.4); FLD = P('#34151c', top='#6a2c2c', smooth=True, blotch=0.3); PIT = P('#16080c', dark=1); AMB = G('#ffa030', 0.65); SHL = P('#c8b8a0', top='#f4e8d4', smooth=True, dark=0.65)
def bigblocks(k, seed=0, spir=True):   # their walls: squared blocks as big as carts, a little out of true
    for i, (x, y, z, w, d, h, r) in enumerate(((-1.0, 0, 0, 2.2, 4.1, 1.7, 0), (1.1, 0, 0, 1.95, 4.1, 2.0, 0), (-0.3, 0.2, 1.7, 2.8, 3.4, 1.4, 2), (1.3, 0.4, 2.0, 1.5, 3.0, 1.0, -3), (-0.5, 0.4, 3.1, 2.0, 2.4, 1.1, 5 - seed * 3))): k.box((w, d, h), (x, y, z), rot=(0, 0, r), paint=(QS, QC, QS)[(i + seed) % 3], jitter=0.09)
    if spir: spiral(k, -1.0, -2.1, 0.35, 0.95, QD); k.box((1.2, 0.12, 0.2), (1.1, -2.08, 1.55), paint=QD)
def obelisk(k, x, y, h, w=0.9, lean=0, p=OBE, rot=0):   # four-sided, glyphs down its face, a banded waist
    m = k.mark(); k.box((w * 1.6, w * 1.6, 0.4), (0, 0, 0), paint=QD); k.box((w, w, h * 0.78), (0, 0, 0.4), paint=p, taper=0.78); k.box((w * 1.1, w * 1.1, 0.24), (0, 0, h * 0.68), paint=QD); k.cyl(w * 0.56, 0.02, h * 0.2, (0, 0, 0.4 + h * 0.78), rot=(0, 0, 45), n=4, paint=p); [k.box((w * (0.3 + 0.2 * (i % 2)), 0.05, 0.1), (0, -w * 0.5 * (1 - 0.2 * t), 0.4 + h * 0.66 * t), rot=(0, (0, 45, 0)[i % 3], 0), paint=OBG) for i, t in enumerate((0.2, 0.34, 0.48, 0.62, 0.76, 0.9))]; k.group(m, (x, y, 0), (lean, 0, rot))
def shards(k, x, y, n, h, r=1.0, p=QXT, q=QXD): [k.crystal(x + math.cos(i * 2.4) * r * (i / n) ** 0.5, y + math.sin(i * 2.4) * r * (i / n) ** 0.5, h * (1 - 0.55 * i / n), 0.2 + 0.12 * h * (1 - i / n) * 0.8, p if i % 3 == 1 else q, 6 + 26 * i / n, math.degrees(i * 2.4) + 90) for i in range(n)]
def flesh(k, x, y, r, n=9):   # the hive's growth: a lump all holes, drops of amber in it
    k.ball(1, (x, y, r * 0.45), scale=(r * 1.15, r, r * 0.85), paint=FLS, sub=3, jitter=0.08)
    for i in range(n): a = 3.3 + (i * 0.618) % 1 * 2.8; t = 0.12 + (i * 0.414) % 1 * 0.75; c = math.cos(t * 1.5); k.ball(r * 0.2, (x + math.cos(a) * c * r * 1.06, y + math.sin(a) * c * r * 0.93, r * 0.45 + math.sin(t * 1.5) * r * 0.8), scale=(1, 1, 1), paint=AMB if i % 4 == 2 else PIT, sub=1)
reg('aqr', block=lambda k: bigblocks(k), block_b=lambda k: (bigblocks(k, 1, False), hexring(k, 0.8, 0.28, QD, 1.35, -2.08, 0.18), k.box((0.9, 0.1, 0.9), (0, -2.04, 0.9), paint=PIT)), block_c=lambda k: (k.box((4.1, 4.1, 1.3), paint=QC, jitter=0.12), k.box((2.4, 2.2, 1.5), (0.6, 0.7, 1.0), rot=(8, 14, 20), paint=QS, jitter=0.1), obelisk(k, -1.1, 0.2, 5.0, 0.95), k.ball(1.5, (0.9, -1.5, 0), scale=(1.4, 0.9, 0.5), paint=QSA, sub=2)),
    low=lambda k: (k.box((2.2, 0.9, 0.8), (-0.9, 0, 0), paint=QS, jitter=0.08), k.box((1.8, 0.9, 0.55), (1.1, 0, 0), paint=QC, jitter=0.1)), col=lambda k: (k.box((1.4, 1.4, 0.5), paint=QD), k.box((1.0, 1.0, 3.2), (0, 0, 0.5), paint=QS, jitter=0.05), spiral(k, 0, -0.53, 1.4, 0.75, QD), k.box((1.4, 1.4, 0.5), (0, 0, 3.7), paint=QD)),
    torch=lambda k: (k.cyl(0.55, 0.4, 0.4, n=6, paint=QD), k.cyl(0.25, 0.2, 0.9, (0, 0, 0.4), n=6, paint=QS), k.cyl(0.3, 0.55, 0.3, (0, 0, 1.3), n=6, paint=QD), shards(k, 0, 0, 1, 1.0), k.crystal(0, 0, 1.1, 0.24, QXT, z=1.4), k.crystal(0.18, 0.1, 0.8, 0.16, QXD, 20, 60, z=1.4), k.lamp(0, 0, 7, '#ff9a50')),
    floor=lambda k: k.floor('plain', F('#a87c50', 0.25)), floor2=lambda k: k.floor('slabs', F('#8a6c54'), F('#6a5448')), floor3=lambda k: k.floor('runner', F('#8a6c54', 0.1), F('#4a3e60', 0.1), F('#5a4c4c')),
    drift=lambda k: k.ball(2.2, (0, 0, -0.1), scale=(1.2, 0.8, 0.22), paint=QSA, sub=2), rubble=lambda k: (k.box((1.1, 0.9, 0.9), rot=(0, 9, 20), paint=QS, jitter=0.12), k.rubble(5, 0.7, 1.4, QC, (0.2, 0.45))), shards=lambda k: shards(k, 0, 0, 5, 1.5, 0.6), growth=lambda k: flesh(k, 0, 0, 0.9, 7), chitin=lambda k: (horn(k, [(0, 0, -0.1), (0.3, 0, 1.0), (1.1, 0, 1.7)], 0.24, FLD), horn(k, [(-0.5, 0.3, -0.1), (-0.5, 0.3, 0.7), (0, 0.3, 1.3)], 0.17, FLS)),
    eggs=lambda k: k.eggs(5, 0.75, SHL, s=(0.45, 0.75)), pillar=lambda k: (k.box((1.3, 1.3, 0.4), paint=QD), k.box((0.95, 0.95, 1.4), (0, 0, 0.4), paint=QS, jitter=0.13), k.box((0.95, 1.7, 0.9), (1.4, -0.5, 0), rot=(0, 0, 24), paint=QS, jitter=0.06)))
@model
def aqr_gate(k):   # the way down: a six-sided door in a wall of blocks, obelisks and steps before it
    for s in (-1, 1): k.box((2.2, 2.4, 3.2), (s * 3.6, 1.8, 0), paint=QS, jitter=0.08); k.box((1.9, 2.1, 1.7), (s * 3.4, 1.8, 3.2), paint=QC, jitter=0.08); spiral(k, s * 3.6, 0.56, 1.0, 1.2, QD); obelisk(k, s * 4.6, -1.2, 5.4, 0.95)
    hexring(k, 2.0, 0.75, QS, 2.35, 1.2, 1.4); hexring(k, 1.95, 0.25, QD, 2.35, 0.46, 0.16); k.box((5.4, 1.6, 0.9), (0, 1.8, 5.0), paint=QC, jitter=0.06); k.cyl(0.8, 0.8, 0.3, (0, 1.2, 5.6), rot=(90, 0, 0), n=6, paint=QD); k.cyl(0.5, 0.5, 0.2, (0, 0.98, 5.6), rot=(90, 0, 0), n=6, paint=QXT); [k.box((4.6 + i * 0.6, 0.6, 0.45 - i * 0.15), (0, 0.1 - i * 0.55, 0), paint=(OBE, QD)[i % 2]) for i in range(3)]; k.ball(2.0, (-2.8, -2.4, -0.1), scale=(1.2, 0.7, 0.2), paint=QSA, sub=2)
@model
def aqr_dune(k):   # Kurinnaxx's: a pit of loose sand, what it's swallowed standing out of it
    [k.ball(1.7, (x, y, -0.15), scale=(1.3, 0.8, 0.34 + 0.12 * (y > 0)), rot=(0, 0, r + 90), paint=QSA, sub=2) for x, y, r in around(8, 3.3)]; k.disc(2.2, (0, 0, 0.04), paint=P('#6a4a30', soft=True), n=16); ring(k, 1.5, 0.05, 0.12, P('#a87c50', soft=True)); ring(k, 0.8, 0.06, 0.1, P('#5a3c28', soft=True))
    k.ribs(-2.8, 1.6, 3.4, 2.0, rot=30, r=0.17); k.skull(2.6, 1.8, 0.3, 2.0, rot=-30, horns=True); m = k.mark(); obelisk(k, 0, 0, 5.0, 0.9); k.group(m, (1.2, 3.0, -0.6), (0, 22, 14)); [horn(k, [(x, y, -0.2), (x * 1.1, y * 1.1, 1.3), (x * 0.7, y * 0.7, 2.2)], 0.24, FLD) for x, y, _ in around(3, 2.5, 3.6)]; k.box((1.4, 1.2, 1.0), (-3.6, -1.6, -0.2), rot=(10, 12, 30), paint=QS, jitter=0.08)
@model
def aqr_banner(k):   # Rajaxx's: violet steps to a six-sided seal, the swarm's standards either side
    [k.box((7.6 - i * 0.7, 3.8 - i * 0.6, 0.3), (0, 2.2 + i * 0.3, i * 0.3), paint=(OBE, QD)[i % 2]) for i in range(4)]; hexring(k, 1.5, 0.6, QS, 3.1, 3.0, 1.0); k.cyl(1.5, 1.5, 0.3, (0, 3.3, 3.1), rot=(90, 0, 0), n=6, paint=QD); k.ball(0.5, (0, 2.85, 3.0), scale=(0.9, 0.4, 1.2), paint=FLD, sub=2); [k.tube([(s * 0.35, 2.85, 2.9 + z), (s * 1.0, 2.8, 3.2 + z * 1.4), (s * 1.2, 2.8, 2.8 + z * 2)], [0.09, 0.08, 0.03], FLD, n=4) for s in (-1, 1) for z in (-0.35, 0, 0.35)]; [k.box((1.7, 1.7, 4.2), (s * 3.2, 3.0, 0), paint=QS, jitter=0.07) for s in (-1, 1)]
    for s in (-1, 1): k.cyl(0.09, 0.07, 4.6, (s * 3.3, 0.0, 0), n=6, paint=FLD); k.box((1.7, 0.1, 0.12), (s * 3.3, 0, 4.1), paint=GOLD); k.box((1.4, 0.07, 2.4), (s * 3.3, -0.03, 1.7), paint=P('#5a1430', top='#8e2a4a', soft=True)); k.dia(0.8, s * 3.3, -0.1, 3.0, GOLD, 0.05); [horn(k, [(s * 3.3, 0, 4.5), (s * 3.3 + q * 0.5, 0, 4.9), (s * 3.3 + q * 0.4, 0, 5.6)], 0.12, FLD) for q in (-1, 1)]; k.rack(s * 1.6, -1.2, FLD, rot=s * 10)
@model
def aqr_obelisk(k):   # Moam's: the great obelisk, the magic it drinks burning in the bowl under it
    k.cyl(3.4, 3.1, 0.5, n=6, paint=QD); k.cyl(2.6, 2.6, 0.2, (0, 0, 0.5), n=6, paint=QS); obelisk(k, 0, 0.9, 7.0, 1.5); shards(k, 0, -1.4, 6, 1.7, 0.9, ARCANE, P('#2a3a8a', top='#6a90e0')); [obelisk(k, s * 3.6, 0.2, 3.6, 0.7, lean=0) for s in (-1, 1)]; [k.tube([(s * 3.3, -0.2, 0.55), (s * 2.0, -0.9, 0.62), (s * 0.7, -1.3, 0.72)], 0.1, OBG, n=4) for s in (-1, 1)]; k.rubble(7, 3.8, 4.8, QS); k.lamp(0, -1.4, 9, '#80a0ff')
@model
def aqr_crystal(k):   # Ossirian's: a crystal of the Ruins in its stone claws, the great dish of orange shards behind
    k.cyl(3.3, 3.0, 0.5, (0, 1.8, 0), n=6, paint=QD); k.cyl(2.6, 2.6, 0.12, (0, 1.8, 0.5), n=6, paint=PIT); shards(k, 0, 1.8, 13, 3.6, 2.0); k.lamp(0, 1.5, 11, '#ff9040'); BL = G('#60c0ff', 0.6)
    for s in (-1, 1): m = k.mark(); k.cyl(0.62, 0.5, 0.35, n=6, paint=QD); k.cyl(0.2, 0.5, 0.9, (0, 0, 0.35), n=6, paint=BL); k.cyl(0.5, 0.3, 1.9, (0, 0, 1.25), n=6, paint=BL); k.cyl(0.3, 0, 0.5, (0, 0, 3.15), n=6, paint=QD); [k.tube([(math.cos(a) * 0.5, math.sin(a) * 0.5, 0.2), (math.cos(a) * 0.62, math.sin(a) * 0.62, 1.4), (math.cos(a) * 0.3, math.sin(a) * 0.3, 3.2)], [0.14, 0.17, 0.1], QS, n=4) for a in (0.5, 2.6, 4.71)]; k.group(m, (s * 3.7, -1.5, 0))
    [k.box((1.4, 1.2, 2.6 + i), (s * (3.9 - i), 3.4 + i * 0.4, 0), paint=(QS, QC)[i], jitter=0.09) for s in (-1, 1) for i in range(2)]
@model
def aqr_eggs(k):   # Buru's: the hatchery's bed of flesh, pale eggs taller than a man in it
    k.cyl(4.0, 3.6, 0.22, (0, 0.4, 0), n=16, paint=FLD); [flesh(k, x, y, r, 7) for x, y, r in ((-3.2, 2.2, 1.6), (0.2, 3.2, 1.9), (3.4, 1.9, 1.5))]; [k.ball(1, (x, y, h * 0.46), scale=(h * 0.36, h * 0.36, h * 0.5), paint=SHL, sub=3) for x, y, h in ((-1.5, 0.6, 2.4), (0.5, 0.9, 2.8), (2.1, 0.0, 2.1), (-2.9, -0.6, 1.7), (-0.5, -1.1, 1.8), (1.2, -1.5, 1.3))]; [k.tube([(x, y, 0.1), (x * 1.05, y * 1.05 - 0.2, 0.4), (x * 1.25, y * 1.25, 0.1)], 0.16, FLS, n=6) for x, y in ((-2.2, -1.6), (2.6, -1.4), (0.3, -2.3))]; k.lamp(0, 0, 9, '#ff9a60')
@model
def aqr_comb(k):   # Ayamiss's: the nest itself, shelves of red flesh on ribs, amber drops under them, holes all through
    [flesh(k, x, y, r, 10) for x, y, r in ((-3.4, 2.0, 1.9), (3.4, 2.2, 2.0), (4.2, -0.6, 1.1))]; k.tube([(-3.8, 2.6, 3.4), (-1.6, 2.4, 4.3), (1.4, 2.4, 4.3), (3.8, 2.6, 3.4)], [1.0, 1.4, 1.4, 1.0], FLS, n=9, flat=(1, 0.4)); [k.tube([(x, 2.6, 4.2), (x * 1.1, 2.9, 2.0), (x * 1.3, 2.7, 0)], [0.4, 0.3, 0.5], FLD, n=7) for x in (-2.4, 0.2, 2.5)]
    [(k.tube([(x, 1.5, 4.0), (x, 1.45, z + 0.8)], 0.07, FLD, n=5), k.ball(1, (x, 1.45, z), scale=(0.36, 0.36, 0.8), paint=AMB, sub=2)) for x, z in ((-1.7, 2.5), (-0.5, 2.0), (0.9, 2.7), (2.0, 2.2))]; [k.tube([(x, y, 0), (x + 0.1, y, 0.8), (x, y - 0.1, 1.3)], [0.5, 0.36, 0.42], FLS, n=8) for x, y in ((-1.6, -0.9), (1.9, -1.2))]; [k.disc(0.32, (x, y - 0.1, 1.34), paint=PIT, n=8) for x, y in ((-1.6, -0.9), (1.9, -1.2))]; k.lamp(0, 1, 11, '#ffa050')

# ==== the Temple of Ahn'Qiraj ====
HV = P('#2c2460', top='#5e4aa0', smooth=True, blotch=0.5, var='#4a2a78', freq=1.1, dark=0.5); HVD = P('#1c1838', top='#3c3268', smooth=True, blotch=0.35, dark=0.5); HVP = P('#4a2a5e', top='#8e5a94', smooth=True, blotch=0.4, var='#8a4a4a', freq=1.2, dark=0.5); ORN = P('#8e3a1c', top='#e07a40', smooth=True, dark=0.6, blotch=0.35, var='#ffa050', freq=1.6); ORG = G('#ff8a38', 0.5)
TS = P('#2c3050', top='#5a6490', blotch=0.3, var='#38305a', freq=0.8); TSD = P('#1c1e34', top='#3a4062', blotch=0.25); VBR = P('#7a5a34', top='#c09a5a', up=0.4); SLM = G('#30d0b0', 0.5); TSAND = P('#7a5236', top='#b07e50', smooth=True, soft=True, blotch=0.3)
def ribbed(k, pts, r, p=HV, q=HVD, n=8):   # one of the hive's ribbed ducts
    k.tube(pts, r, p, n=n)
    for i in range(len(pts) - 1):
        for t in (0.25, 0.75): a, b = pts[i], pts[i + 1]; c = [a[j] + (b[j] - a[j]) * t for j in range(3)]; d = [(b[j] - a[j]) * 0.06 / max(0.1, math.dist(a, b)) for j in range(3)]; R = (r if isinstance(r, (int, float)) else r[i] + (r[i + 1] - r[i]) * t) * 1.16; k.tube([[c[j] - d[j] for j in range(3)], [c[j] + d[j] for j in range(3)]], R, q, n=n)
def drop(k, x, y, z, s, glow=True): k.ball(1, (x, y, z), scale=(0.34 * s, 0.34 * s, 0.72 * s), paint=ORG if glow else ORN, sub=2); k.tube([(x, y, z + 0.6 * s), (x, y + 0.1, z + 1.1 * s), (x, y + 0.4, z + 1.5 * s)], [0.2 * s, 0.09 * s, 0.12 * s], ORN, n=6)
def pod(k, x, y, z, r, core=PIT):   # a black-celled ball of comb
    k.ball(r, (x, y, z), scale=(1, 0.8, 1.1), paint=HVP, sub=2); [k.ball(r * 0.24, (x + math.sin(a) * r * 0.72 * c, y - 0.62 * r * (1.25 - 0.5 * c), z + math.cos(a) * r * 0.8 * c), scale=(1, 0.6, 1), paint=core if i % 3 else ORG) for i, (a, c) in enumerate(((0, 0), (0.3, 0.7), (1.35, 0.7), (2.4, 0.7), (3.45, 0.7), (4.5, 0.7), (5.5, 0.7)))]
reg('aqt', rock_a=lambda k: (k.heap(HV, 2.4, 3.8), ribbed(k, [(-2.0, -1.4, 0), (-1.6, -1.9, 1.8), (-0.3, -1.6, 3.2), (1.2, -0.8, 3.9)], 0.42, HV), drop(k, 1.0, -1.9, 1.7, 0.85)),
    rock_b=lambda k: (k.heap(HVP, 2.4, 3.4, 6), pod(k, -0.5, -1.7, 1.7, 0.95), ribbed(k, [(1.7, -1.3, 0), (1.6, -1.6, 1.6), (0.9, -0.8, 3.4)], 0.34, HVD, HV)),
    rock_c=lambda k: (k.heap(HV, 2.4, 3.2), [hexcell(k, -0.9 + (i % 3) * 0.82 + (0.41 if i // 3 % 2 else 0), -1.95 + 0.22 * (i // 3), 0.65 + (i // 3) * 0.72, 0.46, HVD, ORG if i in (4, 6) else PIT, 0.7) for i in range(8)]),
    floor=lambda k: k.floor('plain', F('#8a5e40', 0.4)), torch=lambda k: (k.cyl(0.5, 0.3, 0.4, n=8, paint=HVD), k.tube([(0, 0, 0.2), (0.2, 0.1, 1.2), (0.5, 0.1, 2.0), (0.1, 0, 2.5), (-0.2, 0, 2.2)], [0.22, 0.16, 0.13, 0.1, 0.06], HV, n=7), k.ball(1, (-0.2, 0, 1.55), scale=(0.3, 0.3, 0.6), paint=ORG, sub=2), k.lamp(0, 0, 8, '#ff9a58')),
    comb=lambda k: (k.ball(1, (0, 0.2, 0.4), scale=(1.0, 0.7, 0.9), paint=HVP, sub=2), [hexcell(k, x, -0.38, z, 0.3, HVD, ORG if i == 1 else PIT, 0.2) for i, (x, z) in enumerate(((-0.45, 0.4), (0.12, 0.4), (-0.16, 0.9), (0.4, 0.88)))]), curl=lambda k: (k.tube([(0, 0, 0), (0.1, 0, 1.4), (0.5, 0, 2.6), (1.3, 0, 2.9), (1.6, 0, 2.2), (1.2, 0, 1.8), (0.95, 0, 2.1)], [0.42, 0.3, 0.24, 0.2, 0.15, 0.1, 0.04], HV, n=8)), eggs=lambda k: k.eggs(6, 0.8, P('#8a5a78', top='#d8a0a8', smooth=True), s=(0.4, 0.7)),
    drops=lambda k: (k.tube([(-1.1, 0.2, 0), (-1.0, 0.1, 1.9), (0, 0, 2.7), (1.0, 0.1, 1.9), (1.1, 0.2, 0)], [0.32, 0.24, 0.26, 0.24, 0.32], HVD, n=7), drop(k, 0, -0.05, 1.3, 0.7)), slime=lambda k: (k.disc(1.2, (0, 0, 0.05), paint=SLM, n=12), k.disc(0.6, (1.2, 0.5, 0.05), paint=SLM, n=10), k.ball(0.35, (0.2, 0.1, 0.05), scale=(1, 1, 0.5), paint=SLM, sub=2)), sand=lambda k: k.ball(2.0, (0, 0, -0.1), scale=(1.2, 0.8, 0.2), paint=TSAND, sub=2),
    block=lambda k: (k.box((1.5, 1.2, 1.1), rot=(0, 7, 16), paint=TS, jitter=0.08), k.rubble(4, 0.8, 1.4, TSD, (0.2, 0.4))), pillar=lambda k: (k.box((1.4, 1.4, 0.45), paint=TSD), k.box((1.0, 1.0, 3.4), (0, 0, 0.45), paint=TS, taper=0.88), spiral(k, 0, -0.52, 1.3, 0.7, TSD), k.box((1.3, 1.3, 0.35), (0, 0, 3.85), paint=TSD)), glyph=lambda k: (k.cyl(1.4, 1.4, 0.05, n=6, paint=TSD), ring(k, 1.1, 0.07, 0.07, VIOLET, n=6), k.disc(0.35, (0, 0, 0.07), paint=VIOLET, n=6)), eyes=lambda k: (k.ball(0.7, (0, 0, 0.2), scale=(1.2, 1, 0.8), paint=HVP, sub=2), [(k.ball(0.2, (x, y, z), paint=P('#e8dcb0', top='#fff4d0', smooth=True), sub=2), k.ball(0.11, (x * 1.18, y * 1.28, z + 0.05), paint=VIOLET)) for x, y, z in ((-0.4, -0.5, 0.45), (0.3, -0.55, 0.6), (0.0, -0.6, 0.2))]))
@model
def aqt_altar(k):   # Skeram's: the temple's stepped front, its dish and ring over the altar, obelisks at the corners
    [k.box((9.0 - i * 1.5, 4.6 - i * 0.8, 0.6), (0, 2.0 + i * 0.35, i * 0.6), paint=(TSD, TS)[i % 2]) for i in range(4)]; k.box((2.0, 3.0, 1.2), (0, 0.2, 0), paint=TS); [k.box((1.8, 0.45, 0.3 * (i + 1)), (0, -2.95 + i * 0.42, 0), paint=(TS, TSD)[i % 2]) for i in range(4)]; [obelisk(k, s * 3.8, 0.9, 5.4, 0.85) for s in (-1, 1)]; [k.box((0.6, 0.5, 2.2), (s * 1.6, 2.6, 2.4), paint=TS, taper=0.8) for s in (-1, 1)]
    for i in range(8): a = i / 8 * 6.2832; k.box((0.95, 0.35, 0.34), (math.cos(a) * 1.15, 2.6, 4.6 + math.sin(a) * 1.15 - 0.17), rot=(0, 90 - math.degrees(a), 0), paint=VBR)
    k.ball(0.75, (0, 2.6, 4.6), paint=ORG, sub=2); [horn(k, [(s * 1.2, 2.6, 5.4), (s * 1.9, 2.6, 6.2), (s * 1.3, 2.6, 7.1)], 0.24, VBR) for s in (-1, 1)]; k.lamp(0, 1, 10, '#ff9a60'); [spiral(k, s * 2.7, -0.32, 0.02, 0.45, TS) for s in (-1, 1)]
@model
def aqt_statue(k):   # the East Court: two of the destroyers' likenesses, still stone, by a fallen third's head
    for s in (-1, 1): m = k.mark(); k.box((2.0, 2.6, 0.9), paint=TSD); k.box((1.6, 2.2, 0.2), (0, 0, 0.9), paint=TS); k.tube([(0, 0.9, 1.9), (0, 0.1, 2.0), (0, -0.4, 2.7), (0, -0.4, 3.6)], [0.5, 0.55, 0.6, 0.45], QD, n=8); [k.tube([(q * 0.4, y, 2.0), (q * 0.5, y - 0.1, 1.5), (q * 0.45, y - 0.2, 1.1)], [0.24, 0.17, 0.14], QD, n=6) for q in (-1, 1) for y in (-0.3, 0.9)]; [k.tube([(q * 0.5, -0.4, 3.4), (q * 1.0, -0.6, 2.8), (q * 0.7, -1.1, 2.5)], [0.22, 0.17, 0.12], QD, n=6) for q in (-1, 1)]; k.ball(0.38, (0, -0.55, 4.1), paint=QD, sub=2); k.box((0.3, 0.5, 0.26), (0, -0.95, 3.88), paint=QD, taper=0.7); [horn(k, [(q * 0.25, -0.45, 4.3), (q * 0.4, -0.3, 4.9), (q * 0.35, -0.3, 5.3)], 0.12, QD) for q in (-1, 1)]; [k.tube([(q * 0.3, -0.1, 3.3), (q * 1.2, 0.5, 4.6), (q * 1.6, 0.9, 3.4)], [0.18, 0.3, 0.05], QD, n=5, flat=(1, 0.4)) for q in (-1, 1)]; k.group(m, (s * 2.9, 1.2, 0), (0, 0, s * 10))
    k.box((1.6, 1.3, 1.1), (0.2, -0.6, 0), rot=(0, 16, 24), paint=QD, jitter=0.06); k.box((0.5, 0.1, 0.16), (0.0, -1.28, 0.6), rot=(0, 16, 24), paint=VIOLET); k.rubble(8, 1.4, 3.4, QD, y=-0.8); k.ball(2, (-3.2, -1.8, -0.1), scale=(1.1, 0.6, 0.2), paint=TSAND, sub=2)
@model
def aqt_cocoon(k):   # the Royal Cell: the three's own chambers, a cell of comb each, amber behind the middle one
    k.tube([(-4.4, 1.8, 0), (-3.8, 2.0, 2.8), (0, 2.4, 5.2), (3.8, 2.0, 2.8), (4.4, 1.8, 0)], [0.7, 0.6, 0.7, 0.6, 0.7], HV, n=8)
    for x, z, c in ((-2.2, 1.5, PIT), (2.2, 1.5, PIT), (0, 2.6, ORG)): hexcell(k, x, 2.4, z, 1.5, HVP, c, 0.9); ribbed(k, [(x - 1.2, 1.3, z - 1.1), (x, 1.2, z - 1.45), (x + 1.2, 1.3, z - 1.1)], 0.2, HVD, HV, 6)
    [k.cocoon(x, y, h, 0, 0.5, l) for x, y, h, l in ((-3.6, -0.6, 2.0, -6), (3.6, -0.7, 2.2, 6), (-2.6, -1.3, 1.4, 4))]; k.eggs(6, 0.8, P('#8a5a78', top='#d8a0a8', smooth=True), 1.6, -1.2); [drop(k, s * 2.0, 1.2, 3.3, 0.8) for s in (-1, 1)]; k.lamp(0, 1, 10, '#ff9a60')
@model
def aqt_ribs(k):   # Sartura's: the ducts come up through her floor and over it, her guards' blades stood under them
    for y, s in ((2.6, 1.0), (0.9, 0.85)): ribbed(k, [(-3.9 * s, y, -0.2), (-3.6 * s, y, 2.4 * s), (-1.8 * s, y + 0.2, 4.3 * s), (1.0 * s, y + 0.1, 4.6 * s), (3.3 * s, y, 2.9 * s), (3.9 * s, y, -0.2)], 0.5 * s, (HV, HVP)[y < 1], HVD)
    [drop(k, x, 1.7, z, s) for x, z, s in ((-1.4, 2.6, 0.9), (0.5, 2.2, 1.15), (1.8, 2.7, 0.8))]; [(k.tube([(x, y, 0), (x * 1.04, y, 1.4), (x * 0.96, y - 0.2, 2.6)], [0.06, 0.2, 0.02], P('#2a6a5a', top='#70c0a0'), n=4, flat=(1, 0.3)), k.rock(0.3, (x, y, 0), paint=HVD)) for x, y in ((-2.4, -1.2), (-1.7, -1.7), (2.2, -1.3), (2.9, -0.8))]; k.lamp(0, 1, 10, '#ff9a60')
@model
def aqt_eggs(k):   # Fankriss's: the brood wall, hundreds of cells and the ones about to open
    for r in range(5):
        for i in range(8 - r % 2): x = -3.5 + i + (r % 2) * 0.5; k.cyl(0.56, 0.5, 0.8 + 0.2 * ((i * 3 + r) % 3), (x, 2.6 + 0.12 * r + abs(x) * -0.18, 0.5 + r * 0.86), rot=(90, 0, 0), n=6, paint=(HVP, HVD)[(i + r) % 2]); k.cyl(0.38, 0.36, 0.1, (x, 1.75 + 0.12 * r + abs(x) * -0.18 - 0.2 * ((i * 3 + r) % 3), 0.5 + r * 0.86), rot=(90, 0, 0), n=6, paint=ORG if (i * 5 + r * 3) % 7 == 0 else PIT)
    [k.ball(1, (x, y, h * 0.45), scale=(h * 0.36, h * 0.36, h * 0.5), paint=P('#8a5a78', top='#d8a0a8', smooth=True), sub=3) for x, y, h in ((-2.8, -0.6, 1.6), (-1.6, -1.2, 1.2), (1.7, -0.9, 1.8), (2.9, -0.3, 1.3), (0.4, -1.6, 0.9))]; ribbed(k, [(-4.6, 1.6, 0), (-4.5, 1.7, 3.2), (-3.0, 2.2, 5.2)], 0.45); ribbed(k, [(4.6, 1.6, 0), (4.5, 1.7, 3.2), (3.0, 2.2, 5.2)], 0.45); k.lamp(0, 0.5, 10, '#ff9a60')
@model
def aqt_slime(k):   # Viscidus's: the vat, brimming, fed by two dripping ducts
    for i, (x, y, r) in enumerate(around(10, 2.9)): k.ball(1.0, (x, y + 0.6, 0.1), scale=(1.1, 0.8, 0.75), rot=(0, 0, r + 90), paint=(HV, HVP)[i % 2], sub=2)
    k.disc(2.6, (0, 0.6, 0.5), paint=SLM, n=18); [k.ball(r, (x, y, 0.5), scale=(1, 1, 0.6), paint=SLM, sub=2) for x, y, r in ((-1.0, 0.9, 0.4), (0.7, 0.2, 0.55), (0.2, 1.7, 0.3))]
    for s in (-1, 1): ribbed(k, [(s * 4.0, 2.4, 0), (s * 3.9, 2.4, 2.6), (s * 2.6, 2.0, 4.0), (s * 1.3, 1.5, 3.5)], [0.6, 0.5, 0.45, 0.4], HV); k.tube([(s * 1.25, 1.45, 3.4), (s * 1.2, 1.4, 1.8), (s * 1.2, 1.4, 0.5)], [0.24, 0.12, 0.3], SLM, n=7)
    [k.disc(r, (x, y, 0.06), paint=SLM, n=12) for x, y, r in ((-2.6, -3.0, 0.8), (1.8, -3.2, 1.1))]; k.lamp(0, 0, 11, '#60f0d0')
@model
def aqt_hive(k):   # Huhuran's: tall combs between ribs, the wasps' lights in them
    for x, h in ((-3.0, 4), (0, 5), (3.0, 4)):
        for r in range(h):
            for i in range(3 - r % 2): X = x - 0.8 + i * 0.82 + (r % 2) * 0.41; k.cyl(0.5, 0.44, 0.6, (X, 2.6, 0.6 + r * 0.76), rot=(90, 0, 0), n=6, paint=HVD); k.cyl(0.36, 0.33, 0.08, (X, 2.04, 0.6 + r * 0.76), rot=(90, 0, 0), n=6, paint=ORG if (i + r * 2 + int(x)) % 4 == 0 else PIT)
    for x in (-4.6, -1.5, 1.5, 4.6): ribbed(k, [(x, 1.9, -0.1), (x * 0.98, 2.2, 2.6), (x * 0.8, 2.7, 5.0)], [0.55, 0.42, 0.3], HV)
    [pod(k, x, y, z, r) for x, y, z, r in ((-3.9, -0.4, 0.7, 0.9), (3.8, -0.6, 0.6, 0.8))]; [k.ball(0.12, (x, y, z), paint=G('#ffc060', 0.9)) for x, y, z in ((-2, 0.8, 3.2), (-0.7, 0.4, 2.4), (0.6, 0.9, 3.6), (1.9, 0.6, 2.6), (-1.2, 0.2, 1.5), (2.6, 0.1, 1.8))]; [k.disc(r, (x, y, 0.05), paint=P('#1e6a5a', dark=0.8), n=12) for x, y, r in ((-1.4, -1.2, 1.1), (1.6, -1.0, 0.8))]; k.lamp(0, 0.5, 10, '#ffa860')
@model
def aqt_mouth(k):   # where Ouro comes up: the burrow's lip of thrown sand, stone the worm broke in it
    [k.ball(1.5, (x, y, -0.1), scale=(1.3, 0.75, 0.5 + 0.14 * (i % 3)), rot=(0, 0, r + 90), paint=TSAND, sub=2) for i, (x, y, r) in enumerate(around(10, 3.7))]; k.cyl(2.7, 2.7, 0.06, n=18, paint=PIT); ring(k, 2.6, 0.12, 0.2, TSAND); [k.box((1.6, 1.2, 1.4 + 0.4 * i), (x, y, -0.3), rot=(10, 18 - 8 * i, r), paint=(TS, TSD)[i % 2], jitter=0.07) for i, (x, y, r) in enumerate(((-4.0, 2.2, 20), (3.6, 2.8, -30), (4.6, -0.8, 10)))]; m = k.mark(); k.box((1.0, 1.0, 4.2), paint=TS); spiral(k, 0, -0.52, 1.6, 0.7, TSD); k.group(m, (-1.6, 4.0, -0.4), (0, 28, 12)); [ribbed(k, [(s * 5.0, 2.8, 0), (s * 4.8, 3.2, 3.0), (s * 3.0, 3.8, 4.8)], 0.42, HVP) for s in (-1, 1)]
@model
def aqt_throne(k):   # the emperors' two seats, as far apart as the hall allows, over its blue steps
    [k.box((10.4 - i * 0.8, 3.6 - i * 0.7, 0.45), (0, 2.2 + i * 0.3, i * 0.45), paint=(TSD, TS)[i % 2]) for i in range(3)]; k.box((9.0, 0.8, 3.4), (0, 4.0, 0.9), paint=TS); k.box((9.3, 1.0, 0.4), (0, 4.0, 4.3), paint=TSD); [spiral(k, x, 3.54, 1.8, 1.0, TSD) for x in (-1.2, 1.2)]; k.cyl(0.8, 0.8, 0.2, (0, 3.6, 3.4), rot=(90, 0, 0), n=6, paint=VBR); k.dia(0.7, 0, 3.36, 3.4, VIOLET, 0.08)
    for s, c, g in ((-1, P('#5a1c5a', top='#8a3a8a'), VIOLET), (1, RED, FIRE)): k.throne(s * 3.4, 2.8, TSD, VBR, c, 1.4, 4.2, z=1.35); [horn(k, [(s * 3.4 + q * 0.9, 3.1, 4.2), (s * 3.4 + q * 1.6, 3.1, 5.2), (s * 3.4 + q * 1.2, 3.1, 6.2)], 0.24, VBR) for q in (-1, 1)]; k.dia(0.6, s * 3.4, 2.95, 5.1, g, 0.1); k.brazier(s * 1.5, 0.6, VBR, fire=g, fire2=G('#ffd0a0', 0.8) if s > 0 else G('#d0a0ff', 0.8), colour='#ff9050' if s > 0 else '#b080ff')
    k.box((1.4, 3.6, 0.05), (0, -1.2, 0), paint=P('#3e2a5e', top='#5a3e86')); [ring(k, 0.45, 0.07, 0.05, VBR, y=-0.2 - i, n=6) for i in range(3)]
@model
def aqt_maw(k):   # C'Thun's: the black pool he fills, white teeth round it, the old way's stones up to it
    k.cyl(5.6, 5.5, 0.05, n=26, paint=P('#0a0812', dark=1)); ring(k, 5.5, 0.08, 0.2, TSD, n=26); WH = P('#a8a4b4', top='#f0ecf0', smooth=True, dark=0.6); [horn(k, [(x, y, -0.1), (x * 1.1, y * 1.1, 0.5 + 0.25 * (i % 3)), (x * 1.02, y * 1.02, 1.0 + 0.45 * (i % 3))], 0.3, WH) for i, (x, y, _) in enumerate(around(18, 5.9, 0.17)) if y > -4.6]
    [(k.box((1.7, 0.95, 0.12), (0, -6.0 - i * 1.0, 0), paint=(TS, TSD)[i % 2]), k.disc(0.32, (0, -6.0 - i, 0.14), paint=ARCANE, n=10)) for i in range(2)]; [obelisk(k, s * 6.8, 1.5, 5.2, 0.9) for s in (-1, 1)]; k.lamp(0, 0, 14, '#c8a0ff')
