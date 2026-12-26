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
    ('eye', 'laid', '#66729e', '#3c4878', lined, '#6c80ac', '#3c4a8c', '#4a9ac8'), ('vau', 'slabs', '#746850', '#463c2a', lined, '#806c44', '#5a4e3a', '#8a7444'),
    ('ulr', 'slabs', '#766a58', '#443a2c', lined, '#86724c', '#5e5344', '#b08c4a')):
    reg(code, floor=lambda k, a=(kind, stone, joint): k.floor(a[0], F(a[1]), F(a[2])),
        floor3=lambda k, a=(kind, stone, joint, cloth, edge): (k.floor(a[0], F(a[1]), F(a[2])), k.floor('strip', F(a[3], 0.12), F(a[4]))))
    if second: reg(code, floor2=lambda k, a=(kind, stone, joint, let or stone), f=second: f(k, *a))
boards = lambda a, b: (lambda k: k.floor('planks', F(a), F(b)))
reg('tcr', floor=boards('#6a5442', '#5c4838'), floor2=boards('#5e4634', '#523c2c'))   # the arena's dark boards, as the Trial of the Champion's
reg('icc', floor2=lambda k: k.floor('slabs', F('#404e64'), F('#2c384c')), floor2_vat=lambda k: k.floor('slabs', F('#4c5a62'), F('#34424a')))
reg('aqr', floor=lambda k: k.floor('plain', F('#94707a', 0.25)), floor2=lambda k: k.floor('laid', F('#7c6474'), F('#4a3a4a')))
reg('aqt', floor=lambda k: k.floor('plain', F('#9a6234', 0.4)))
reg('za', floor=lambda k: k.floor('plain', F('#6a5c36', 0.35)), floor2=lambda k: k.floor('laid', F('#6c7468'), F('#3c443c')))
reg('zg', floor2=lambda k: k.floor('laid', F('#8a7048'), F('#5c5a34')), floor3=lambda k: k.floor('laid', F('#94784e'), F('#6a5232')))
reg('sw', floor2=lambda k: k.floor('slabs', F('#4a3e46'), F('#241c24')))
reg('grl', floor=lambda k: k.floor('plain', F('#7a4a34', 0.35)))

# ---- Zul'Gurub's tall trees, vines let down from them; Zul'Aman's dark pines (never autumn's: the runs' own pictures, 2026-12-25)
def jtree(k, h=6.6):
    k.tube([(0, 0, 0), (0.25, 0, h * 0.5), (0, 0, h)], [0.5, 0.32, 0.24], TIM, n=8); [k.tube([(0, 0, 1.0), (x * 0.9, y * 0.9, 0.3), (x * 1.5, y * 1.5, -0.1)], [0.3, 0.22, 0.08], TIM, n=5) for x, y in ((1, 0.2), (-0.8, 0.6), (-0.1, -1))]
    [k.ball(1.7, (x, y, h + z), scale=(1.2, 1.1, 0.45), paint=(LEAF, MOS)[i % 2], sub=2, jitter=0.06) for i, (x, y, z) in enumerate(((0, 0, 0.5), (1.6, 0.4, -0.1), (-1.5, 0.6, 0), (0.1, -1.4, -0.2)))]
    [k.tube([(x, y, h), (x + 0.1, y, h - d)], 0.05, BAMB, n=3) for x, y, d in ((1.9, -0.3, 2.0), (-1.7, -0.2, 2.6), (0.5, -1.9, 1.6))]
reg('zg', tree=jtree)
PINE = P('#16301e', top='#3c6a38', dark=0.65, soft=True)
def darkpine(k): k.cyl(0.47, 0.26, 2.3, n=7, paint=P('#5a3620', top='#8c5a38')); [k.cyl(5.2 * (0.27 - 0.052 * i), 0.15, 1.66, (0, 0, 5.2 * (0.24 + 0.17 * i)), rot=(0, 0, i * 31), n=8, paint=PINE, jitter=0.07) for i in range(5)]
reg('za', pine_b=darkpine)
