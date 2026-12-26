"""Outland's and Northrend's dungeons put right by pictures of the real rooms (Steve, 2026-12-24; docs/dungeon-rooms.md): the
stone underfoot, and the furniture that wasn't theirs. Read after the files that model the rest of each."""
from dungeonkit import *
from dg_halls import reg, F
from dg_outland import horn, pine, swtree, ptree, planter, around, TKM, TKD, SOIL, REDC, PINK, CAPB, STEM
from dg_northrend import UKW, SNOW, AZG

# ---- floors: a stone and its joints, what's let into some of them, and the strip up the middle where there is one
def inset(k, kind, p, q, d): k.floor(kind, F(p), F(q)); [k.plane((s, s), (0, 0, z), (0, 0, 45), paint=F(c), sub=0) for s, z, c in ((2.1, 0.012, q), (1.9, 0.018, d))]   # (Auchindoun's great diamonds)
def disc(k, kind, p, q, d): k.floor(kind, F(p), F(q)); [k.cyl(r, r, 0.012 + i * 0.006, n=20, paint=F(c)) for i, (r, c) in enumerate(((1.7, q), (1.55, d), (1.0, q), (0.88, p)))]
def lined(k, kind, p, q, d): k.floor(kind, F(p), F(q)); [k.plane((sx, sy), (x, y, 0.014), paint=F(d), sub=0) for sx, sy, x, y in ((4, 0.2, 0, 1.9), (4, 0.2, 0, -1.9), (0.2, 3.6, 1.9, 0), (0.2, 3.6, -1.9, 0))]
def same(k, kind, p, q, d): k.floor(kind, F(p), F(q))
def boards(k, kind, p, q, d): k.floor('planks', F('#5a3c26'), F('#4c3220'))
for code, kind, stone, joint, second, let, cloth, edge in (
    ('hfr', 'flags', '#6a5048', '#33242a', same, '', '#5a1a18', '#2e2628'), ('bfu', 'flags', '#5c6664', '#28302f', same, '', '#3a4644', '#28302f'), ('shh', 'flags', '#784e3c', '#331f1a', same, '', '#6a1a18', '#38343a'),
    ('stv', 'slabs', '#4e6c6a', '#263c3e', lined, '#7a5a3e', '#36565a', '#8a6444'),
    ('mnt', 'flags', '#4e7476', '#243a3e', inset, '#5c8484', '#3c6064', '#5c8484'), ('auc', 'flags', '#567072', '#263a40', inset, '#667e80', '#4a3a56', '#7a6c84'),
    ('sth', 'flags', '#4c6474', '#22323e', inset, '#5e586e', '#463e5e', '#6e6684'), ('shl', 'flags', '#5a7064', '#25362f', inset, '#688074', '#46584e', '#7a9486'),
    ('mec', 'slabs', '#5a56ac', '#434090', lined, '#7c78c8', '#4a46a0', '#8e88d8'), ('bot', 'slabs', '#5650a4', '#403c88', lined, '#7a74c4', '#46409a', '#8a84d0'), ('arc', 'slabs', '#504c9c', '#3a3680', lined, '#7470bc', '#7a2458', '#a098d8'),
    ('mgt', 'slabs', '#c8b088', '#a08658', lined, '#a87c34', '#8a1e22', '#d8ac48'),
    ('utk', 'flags', '#64503e', '#30241a', boards, '', '#5a2018', '#9a7430'), ('utp', 'flags', '#665648', '#32281e', boards, '', '#4a2458', '#9a7430'),
    ('ocu', 'slabs', '#46549a', '#303a78', disc, '#3a86c0', '#3a86c0', '#8aa0d8'), ('ahk', 'slabs', '#50507e', '#2c2a52', lined, '#8a6a3a', '#3e3c68', '#8a6a3a'),
    ('dtk', 'flags', '#665a4a', '#302822', same, '', '#5a4a3e', '#302822'), ('gdk', 'flags', '#645664', '#302834', same, '', '#52465a', '#302834'),
    ('vlh', 'flags', '#46406c', '#1e1c34', lined, '#342e54', '#3c2468', '#b08a48'),
    ('hos', 'slabs', '#766444', '#463a26', lined, '#8a6e42', '#8a6c3a', '#b8924c'), ('hol', 'slabs', '#5a5038', '#302a1c', lined, '#6a5a38', '#8e6c34', '#c89c4c'),
    ('fos', 'flags', '#42585a', '#1c2a2c', same, '', '#344a4c', '#1c2a2c'), ('hor', 'flags', '#40606c', '#1e323c', same, '', '#34525e', '#1e323c')):
    reg(code, floor=lambda k, a=(kind, stone, joint): k.floor(a[0], F(a[1]), F(a[2])), floor2=lambda k, a=(kind, stone, joint, let or stone), f=second: f(k, *a),
        floor3=lambda k, a=(kind, stone, joint, cloth, edge): (k.floor(a[0], F(a[1]), F(a[2])), k.floor('strip', F(a[3], 0.12), F(a[4]))))
reg('toc', floor=lambda k: k.floor('planks', F('#6a4a30'), F('#5c4028')), floor2=lambda k: k.floor('planks', F('#5e4029'), F('#523822')), floor3=lambda k: k.floor('planks', F('#6a4a30'), F('#5c4028')))
reg('pos', floor=lambda k: k.floor('plain', F('#3c5854', 0.2)))

# ---- Hellfire: iron braziers; the furnace's red ones
IRN = P('#2a2628', top='#585254', up=0.35)
reg('bfu', brazier=lambda k: ([horn(k, [(math.cos(a) * 0.5, math.sin(a) * 0.5, 0), (math.cos(a) * 0.9, math.sin(a) * 0.9, 0.7), (math.cos(a) * 0.6, math.sin(a) * 0.6, 1.5)], 0.14, IRN) for a in (0.4, 1.97, 3.54, 5.1)], k.cyl(0.3, 0.6, 0.4, (0, 0, 0.5), n=8, paint=IRN), k.flame(0, 0, 0.8, 0.55, G('#ff4a20', 0.6), G('#ffa040', 0.6)), k.lamp(0, 0, 7, '#ff6030')))
# ---- Coilfang: violet caps by the pens, bronze lamps; the bog's orange thickets and its great purple and blue caps
CAPV = P('#4a2a7a', top='#8a5ac8', smooth=True, soft=True); GILV = G('#c080ff', 0.45); CAPN = P('#22408a', top='#4a80d0', smooth=True, soft=True); STM = P('#8a8494', top='#cac4d4', smooth=True); BRO = P('#6a4a24', top='#b88a48', up=0.4)
def caps(k, p, q, g, s=1.0): [k.shroom(x * s, y * s, h * s, r * s, c, STM, g) for x, y, h, r, c in ((0, 0, 2.6, 1.15, p), (1.2, 0.4, 1.5, 0.7, q), (-0.95, 0.6, 1.0, 0.5, p))]
reg('spn', shrooms=lambda k: caps(k, CAPV, CAPN, GILV), lamp=lambda k: (k.cyl(0.45, 0.25, 0.3, n=8, paint=BRO), k.cyl(0.08, 0.08, 1.7, n=6, paint=BRO), k.ball(0.3, (0, 0, 1.95), paint=G('#50e8d0', 0.55)), k.cyl(0.34, 0.05, 0.3, (0, 0, 2.15), n=8, paint=BRO), k.lamp(0, 0, 6, '#50e0d0')))
THK = P('#8a3a12', top='#e88a30', blotch=0.45, freq=2.5, soft=True)
reg('ubg', shrooms=lambda k: caps(k, CAPV, CAPN, G('#80a0ff', 0.4)), pods=lambda k: caps(k, CAPN, CAPV, G('#60c0ff', 0.4), 0.6), thicket=lambda k: [(k.ball(r, (x, y, r * 0.55), scale=(1, 1, 0.8), paint=THK, sub=2, jitter=0.2), k.fern(x, y - r * 0.6, r, THK, 5)) for x, y, r in ((0, 0, 0.8), (1.0, 0.3, 0.55), (-0.9, 0.35, 0.6))])
# ---- Auchindoun: bones heaped along the walls, pale waymarks; the arakkoa's violet cloths
PAL = P('#8a8aa8', top='#dcdcf0', smooth=True)
def heaps(k): k.bones(16, 1.7, h=1.0); k.bones(9, 1.0, 1.3, 0.5, 0.6); k.bones(7, 0.9, -1.3, 0.4, 0.5)
def waymark(k): k.cyl(0.7, 0.5, 0.5, n=8, paint=P('#3c3a50', top='#6a6884')); k.cyl(0.42, 0.04, 2.4, (0, 0, 0.5), n=7, paint=PAL)
for c in ('auc', 'mnt', 'shl'): reg(c, heaps=heaps, waymark=waymark)
VIO = P('#3a1c5c', top='#6a3a98', soft=True, dark=0.6); reg('sth', cloth=lambda k: (k.cyl(0.09, 0.09, 3.6, (-1.1, 0, 0), n=5, paint=UKW), k.cyl(0.09, 0.09, 3.6, (1.1, 0, 0), n=5, paint=UKW), k.cyl(0.07, 0.07, 2.6, (-1.3, 0, 3.4), rot=(0, 90, 0), n=5, paint=UKW), k.box((1.9, 0.08, 2.3), (0, 0, 1.1), paint=VIO, taper=0.9), [k.tube([(x, 0, 1.2), (x + 0.05, 0, 0.7)], [0.12, 0.02], VIO, n=4) for x in (-0.7, -0.2, 0.3, 0.75)]))
# ---- old Hillsbrad's pines and wells, the Morass's trees
PNA = P('#3a4a1c', top='#8a8a30', blotch=0.4, freq=2, soft=True); PNB = P('#24401c', top='#56782e', blotch=0.4, freq=2, soft=True); WLS = P('#5a5a5c', top='#8a8a88', blotch=0.35)
reg('ohb', pine=lambda k: pine(k, 0, 0, 6.2, PNA), pine_b=lambda k: pine(k, 0, 0, 5.2, PNB), well=lambda k: (k.cyl(1.0, 1.05, 0.9, n=10, paint=WLS), k.disc(0.8, (0, 0, 0.92), paint=P('#1c3040', dark=0.9), n=10), [k.box((0.16, 0.16, 2.3), (s * 0.9, 0, 0.4), paint=UKW) for s in (-1, 1)], [k.box((2.3, 0.95, 0.12), (0, s * 0.4, 2.75), rot=(-s * 35, 0, 0), paint=UKW) for s in (-1, 1)]))
reg('bmo', tree=lambda k: swtree(k, 0, 0, 5.6))
# ---- Tempest Keep: gold and crimson trees, blue caps and red crystal under glass
LGO = P('#8a5a18', top='#d89a34', blotch=0.4, freq=2, soft=True); LCR = P('#7a1c30', top='#c8484c', blotch=0.4, freq=2, soft=True)
from dg_remade_far import trough, goldtree, cap, GLD, CRMS
reg('bot', tree=lambda k: (trough(k, 0, 0, 1.0, 4, 3, rot=0.785, h=0.7), goldtree(k, 0, 0, 3.0, 0.85, GLD, 0.6)), tree_b=lambda k: (trough(k, 0, 0, 1.0, 4, 3, rot=0.785, h=0.7), goldtree(k, 0, 0, 2.7, 0.8, CRMS, 0.6)), cap=lambda k: (trough(k, 0, 0, 0.9, 4, 3, rot=0.785, h=0.7), cap(k, 0, 0, 2.7, 1.4, P('#6a2c14', top='#c06a30', soft=True))), crystal=lambda k: (k.cluster(0, 0, 1.0, REDC, 6), k.lamp(0, 0, 4, '#ff6070')))
# ---- the Terrace: round golden trees in gilded pots, clipped hedges
MGP = P('#8a6420', top='#e8bc54', up=0.4); LAM = P('#7c3a0c', top='#d8861e', blotch=0.4, freq=2, soft=True); HDG = P('#3a5220', top='#748a38', blotch=0.4, freq=2.5, soft=True)
reg('mgt', planter=lambda k: (k.cyl(0.7, 0.95, 0.75, n=10, paint=MGP), ptree(k, 0, 0, 1.7, LAM, 0.85, 0.6)), hedge=lambda k: (k.box((3.2, 0.9, 0.35), paint=P('#a8947c', top='#e4d4b8')), k.box((3.0, 0.75, 0.9), (0, 0, 0.35), paint=HDG, jitter=0.1)))
# ---- Utgarde: gold lanterns on beams; the nerubians' great caps, violet with pink edges
def beamlamp(k): k.box((0.8, 0.8, 0.3), paint=UKW); k.box((0.3, 0.3, 3.0), paint=UKW); k.box((1.3, 0.22, 0.22), (0.45, 0, 2.7), paint=UKW); k.cyl(0.05, 0.05, 0.4, (0.95, 0, 2.3), n=4, paint=IRN); k.cyl(0.3, 0.38, 0.6, (0.95, 0, 1.75), n=6, paint=G('#ffb850', 0.55)); k.cyl(0.42, 0.1, 0.25, (0.95, 0, 2.32), n=6, paint=MGP); k.cyl(0.34, 0.2, 0.15, (0.95, 0, 1.62), n=6, paint=MGP); k.lamp(0.9, 0, 7, '#ffb050')
for c in ('utk', 'utp'): reg(c, lantern=beamlamp)
RIM = G('#ff80d0', 0.45)
for c in ('azn', 'ahk'): reg(c, shrooms=lambda k: caps(k, P('#5a2a6a', top='#a050b0', smooth=True, soft=True), P('#3a3478', top='#6e62c0', smooth=True, soft=True), RIM, 1.1))
# ---- the Drakkari's fires: orange in the keep, violet in Gundrak; webs in the recluses' den
DRB = P('#4a3e34', top='#84705c', blotch=0.3); WBS = P('#c8c8d0', top='#f0f0f8', soft=True)
def firebowl(k, a, b, col): k.box((1.0, 1.0, 0.5), paint=DRB, taper=0.85); k.box((0.7, 0.7, 0.5), (0, 0, 0.5), paint=DRB); k.box((1.1, 1.1, 0.3), (0, 0, 1.0), paint=DRB, taper=1.1); k.flame(0, 0, 1.25, 0.6, a, b); k.lamp(0, 0, 7, col)
reg('dtk', bowl=lambda k: firebowl(k, FIRE, FIRE2, '#ff9038'), web=lambda k: (k.web((-1.7, 0, 0), (1.7, 0.2, 0), (0, 0.5, 2.8), 6), k.cocoon(0.5, 0.2, 1.4))); reg('gdk', bowl=lambda k: firebowl(k, G('#b040ff', 0.55), G('#ffa0ff', 0.6), '#c070ff'))
# ---- Ulduar's halls: red columns in gold collars
RDC = P('#5a1814', top='#982e22', blotch=0.25, var='#3e1010'); BZE = P('#5a4a24', top='#a88a44', up=0.4)
for c in ('hos', 'hol'): reg(c, col=lambda k: (k.cyl(1.0, 0.95, 0.7, n=8, paint=BZE), k.cyl(0.62, 0.56, 3.4, (0, 0, 0.7), n=12, paint=RDC), [k.cyl(0.72, 0.72, 0.25, (0, 0, z), n=12, paint=MGP) for z in (0.9, 3.4)], k.cyl(0.6, 1.0, 0.5, (0, 0, 3.9), n=8, paint=BZE)))
# ---- the Pit's ore: green saronite, stacked on sledges
SAG = P('#1c4a40', top='#48a084', up=0.35, blotch=0.4, freq=1.5); reg('pos', bars=lambda k: ([k.cyl(0.14, 0.14, 2.6, (-1.3, y, 0.15), rot=(0, 90, 0), n=6, paint=P('#8a7a58', top='#c0b088')) for y in (-0.8, 0.8)], [k.box((0.75, 1.1, 0.42), (-0.85 + i * 0.85, -0.6 + j * 1.2, 0.3 + z * 0.46), paint=SAG, jitter=0.05) for z in range(3) for i in range(3) for j in range(2) if z < 2 or (i + j) % 2]))
