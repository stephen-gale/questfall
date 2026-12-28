"""The raids put right by pictures of the real rooms (Steve, 2026-12-24; docs/dungeon-rooms.md): the stone underfoot, and the trees
that were missing. Read after the files that model the rest of each."""
from dungeonkit import *
from dg_halls import reg, F
from dg_yonder import inset, lined, same

from dg_raids_south import TIM, LEAF, BAMB, MOS

for code, kind, stone, joint, second, let, cloth, edge in (
    ('bwl', 'flags', '#70543f', '#30221a', same, '', '#6a1a12', '#8a6830'), ('kz', 'flags', '#676579', '#33324a', None, '', '#1a6a4c', '#c8963c'),
    ('mag', 'flags', '#3e6a62', '#1c3430', same, '', '#3a4e4a', '#22322f'), ('ssc', 'slabs', '#5a6638', '#2e3a22', lined, '#a8b848', '#48542e', '#a8b848'),
    ('tk', 'slabs', '#9a6680', '#6a3c58', lined, '#c088a0', '#8a2440', '#e0a840'), ('bt', 'flags', '#6a5850', '#30262a', inset, '#745c70', '#4c2464', '#a87c38'),
    ('sw', 'slabs', '#d6c096', '#aa8c5e', None, '', '#8a2430', '#d0a044'), ('nax', 'flags', '#584a64', '#2a2234', same, '', '#4a2c58', '#80604a'),
    ('eye', 'laid', '#625f80', '#3a3858', lined, '#6a6a94', '#3c4a8c', '#4a9ac8'), ('vau', 'slabs', '#5c6250', '#343a30', lined, '#7a6440', '#5a4e3a', '#8a7444'),
    ('ulr', 'slabs', '#5e686c', '#343c40', lined, '#74704e', '#4a5058', '#b08c4a')):
    reg(code, floor=lambda k, a=(kind, stone, joint): k.floor(a[0], F(a[1]), F(a[2])),
        floor3=lambda k, a=(kind, stone, joint, cloth, edge): (k.floor(a[0], F(a[1]), F(a[2])), k.floor('strip', F(a[3], 0.12), F(a[4]))))
    if second: reg(code, floor2=lambda k, a=(kind, stone, joint, let or stone), f=second: f(k, *a))
boards = lambda a, b: (lambda k: k.floor('planks', F(a), F(b)))
reg('tcr', floor=boards('#54483c', '#493e34'), floor2=boards('#4c4036', '#41362c'))   # the arena's dark boards, as the Trial of the Champion's
reg('icc', floor2=lambda k: k.floor('slabs', F('#404e64'), F('#2c384c')), floor2_vat=lambda k: k.floor('slabs', F('#4c5a62'), F('#34424a')))
reg('aqr', floor=lambda k: k.floor('plain', F('#94707a', 0.25)), floor2=lambda k: k.floor('laid', F('#7c6474'), F('#4a3a4a')))
reg('aqt', floor=lambda k: k.floor('plain', F('#9a6234', 0.4)))
reg('za', floor=lambda k: k.floor('plain', F('#6a5c36', 0.35)), floor2=lambda k: k.floor('laid', F('#6c7468'), F('#3c443c')))
reg('zg', floor2=lambda k: k.floor('laid', F('#8a7048'), F('#5c5a34')), floor3=lambda k: k.floor('laid', F('#94784e'), F('#6a5232')))
reg('sw', floor2=lambda k: k.floor('slabs', F('#4a3e46'), F('#241c24')))
reg('ssc', floor_deck=lambda k: k.floor('plates', F('#74402c', 0.25), F('#3c1e18')), floor2_deck=lambda k: k.floor('plates', F('#643422', 0.25), F('#341a16')))   # the lake's round decks: rust-red plates (2026-12-28)
reg('grl', floor=lambda k: k.floor('plain', F('#7a4a34', 0.35)))

# Ulduar's wings, each its own ground (the runs, 2026-12-26): violet dusk on the broken city's paving, orange brick at the forge, slate under Thorim, ice under Hodir, bronze plate for Mimiron,
# green-black stone where the Old God's blood has come through, and the stars; the Crusader's cavern is ice-worn rock, not laid tiles.
reg('ulr', floor_siege=lambda k: k.floor('slabs', F('#625a70'), F('#3a3448')), floor2_siege=lambda k: k.floor('slabs', F('#6e6478'), F('#40384c')), floor_forge=lambda k: k.floor('flags', F('#8a5434'), F('#4c2a1c')), floor2_forge=lambda k: k.floor('flags', F('#74442c'), F('#40241a')),
    floor_scrap=lambda k: k.floor('slabs', F('#5a5264'), F('#342e3e')), floor2_scrap=lambda k: k.floor('plates', F('#5a4a40', 0.25), F('#34363e', 0.2)), floor_thunder=lambda k: k.floor('slabs', F('#454e5e'), F('#262c38')), floor2_thunder=lambda k: k.floor('slabs', F('#535c6c'), F('#2c3240')),
    floor_winter=lambda k: k.floor('slabs', F('#4a6c90'), F('#345070')), floor2_winter=lambda k: k.floor('slabs', F('#567aa0'), F('#3a5878')), floor_works=lambda k: k.floor('plates', F('#6e5632'), F('#42321c')), floor2_works=lambda k: k.floor('plates', F('#7c623a'), F('#463620')),
    floor_saron=lambda k: k.floor('cobbles', F('#46605c'), F('#22342f')), floor2_saron=lambda k: k.floor('cobbles', F('#3c5452'), F('#1e2e2c')), floor_stars=lambda k: k.floor('slabs', F('#3c4868'), F('#242c46')), floor2_stars=lambda k: k.floor('slabs', F('#465478'), F('#2a3452')))
reg('tcr', floor_ice=lambda k: k.floor('plain', F('#5c7884', 0.3)), floor2_ice=lambda k: k.floor('plain', F('#506a72', 0.3)))

# ---- Zul'Gurub's tall trees, vines let down from them; Zul'Aman's dark pines (never autumn's: the runs' own pictures, 2026-12-25)
def jtree(k, h=6.6):
    k.tube([(0, 0, 0), (0.25, 0, h * 0.5), (0, 0, h)], [0.5, 0.32, 0.24], TIM, n=8); [k.tube([(0, 0, 1.0), (x * 0.9, y * 0.9, 0.3), (x * 1.5, y * 1.5, -0.1)], [0.3, 0.22, 0.08], TIM, n=5) for x, y in ((1, 0.2), (-0.8, 0.6), (-0.1, -1))]
    [k.ball(1.7, (x, y, h + z), scale=(1.2, 1.1, 0.45), paint=(LEAF, MOS)[i % 2], sub=2, jitter=0.06) for i, (x, y, z) in enumerate(((0, 0, 0.5), (1.6, 0.4, -0.1), (-1.5, 0.6, 0), (0.1, -1.4, -0.2)))]
    [k.tube([(x, y, h), (x + 0.1, y, h - d)], 0.05, BAMB, n=3) for x, y, d in ((1.9, -0.3, 2.0), (-1.7, -0.2, 2.6), (0.5, -1.9, 1.6))]
reg('zg', tree=jtree)
PINE = P('#16301e', top='#3c6a38', dark=0.65, soft=True)
def darkpine(k): k.cyl(0.47, 0.26, 2.3, n=7, paint=P('#5a3620', top='#8c5a38')); [k.cyl(5.2 * (0.27 - 0.052 * i), 0.15, 1.66, (0, 0, 5.2 * (0.24 + 0.17 * i)), rot=(0, 0, i * 31), n=8, paint=PINE, jitter=0.07) for i in range(5)]
reg('za', pine_b=darkpine)
