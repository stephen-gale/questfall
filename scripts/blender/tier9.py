# Tier 9 (Nether Rift C's), the crusade's: each kept in a hero's name. Warrior and paladin share a smith, as do mage and warlock,
# hunter and shaman, so those pairs share a shape and part in colour and dressing, as WoW's do (tiers.py builds them).
from tierkin import *
SETS = {}; tier = register(SETS)


# ═════════ Wrynn's and Turalyon's: gold over blue or white, a crest of light on the brow between two boards, great pale blades behind the shoulders ═════════
def crusader(k, w, blade_, boards):
    hx, hy = k.hc
    B, F = helm(k, w.gold, w.rim, cheek=w.gold, dark=w.dark, brow=w.gold, open_=20, keel=0.1); eyes(k, w.light_g, r=0.036)
    with k.on('head', 'metal') as p:
        for q in (-1, 1):  # boards set along the crown, their tops cut slantwise
            plaque(p, boards, w.rim, [(-0.13, -0.12), (0.1, -0.12), (0.17, 0.06), (0.15, 0.36), (0.0, 0.2), (-0.12, 0.06)] if q > 0 else [(-0.1, -0.12), (0.13, -0.12), (0.12, 0.06), (0.0, 0.2), (-0.15, 0.36), (-0.17, 0.06)], (0.24 * q, hy - 0.36, 2.02), (0.86, 0.5 * q, 0), (0.12 * q, 0.1, 1), HEAD, thick=0.05, rim_w=0.024)
            plaque(p, w.gold, w.rim, [(0.0, -0.05), (0.24, 0.02), (0.36, 0.2), (0.14, 0.13), (0.0, 0.1)], (0.36 * q, hy - 0.36, 1.86), (0.72 * q, 0.6, 0.1), UP, HEAD, thick=0.03, rim_w=0.018)
    with k.on('head', 'glow') as p: plaque(p, w.light_g, w.light_g, [(0, -0.2), (0.05, -0.02), (0.18, 0.02), (0.1, 0.1), (0.07, 0.26), (0, 0.18), (-0.07, 0.26), (-0.1, 0.1), (-0.18, 0.02), (-0.05, -0.02)], (0, hy - 0.57, 1.9), (1, 0, 0), (0, 0.2, 1), HEAD, thick=0.05, rim_w=0.012, rim_h=0, warp=lambda x, y: 1.0 * x * x)
    with k.on('head') as p: s = k.HD(0.41, 0.45, [(1.3, 0.98), (1.2, 1.0), (1.08, 1.16)], -70, 70); sheet(p, w.scarf, HEAD, s, ns=9)
    k.lames(3, 0.21, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.plate, w.rim, 0.32, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        plaque(p, blade_, w.rim, [(-0.14, -0.1), (0.3, -0.22), (0.46, 0.0), (0.44, 0.34), (0.3, 0.62), (0.12, 0.86), (0.06, 0.5), (-0.08, 0.3)], Q + V(0.02, 0.15, 0.08), (1, 0.15, 0), UP, SHO, thick=0.07, rim_w=0.03)
        blade(p, w.gold, w.rim, Q + V(-0.06, 0.02, 0.1), 78, 0.42, 0.1, SHO, thick=0.05, rim_w=0.024, hook=0.6); blade(p, w.gold, w.rim, Q + V(0.08, 0.02, 0.06), 18, 0.42, 0.1, SHO, thick=0.05, rim_w=0.024, hook=0.6); ring(p, w.gold, Q + V(0.08, -0.29, 0.05), 0.12, 0.034, SHO, X=(1, 0.15, 0), Y=(0, 0.3, 1))
    k.gem('shoulders', w.light_g, Q + V(0.08, -0.275, 0.05), (0.1, 0.06, 0.1), SHO, True, True, rings=6, sides=12)
    F, G, B = trunk(k, w, waist=w.plate, wrim=w.rim, collar=w.gold, belt=w.gold, h=0.1, skirt=[w.gold, w.plate, w.gold], L=0.26)
    with k.on('chest', 'metal') as p:  # a lion's mask between two chevrons
        for z in (0.95, 0.87): plaque(p, w.gold, w.rim, [(0, -0.09), (0.19, 0.03), (0.2, 0.09), (0, -0.02), (-0.2, 0.09), (-0.19, 0.03)], G.at(0, *G.row_at(z), 0.03), (1, 0, 0), UP, SPINE, thick=0.03, rim_w=0.012, warp=lambda x, y: 1.1 * x * x)
        plaque(p, w.lion, w.rim, [(0, -0.12), (0.06, -0.05), (0.13, 0.0), (0.1, 0.07), (0.12, 0.13), (0.04, 0.09), (0, 0.13), (-0.04, 0.09), (-0.12, 0.13), (-0.1, 0.07), (-0.13, 0.0), (-0.06, -0.05)], G.at(0, *G.row_at(1.06), 0.035), (1, 0, 0), UP, CHEST, thick=0.045, rim_w=0.014)
        for q in (-1, 1): ball(p, w.dark, G.at(8 * q, *G.row_at(1.07), 0.065), (0.016, 0.01, 0.01), CHEST, rings=4, sides=6)
    badge(k, w, B, w.gold, w.jade_g, pts=HEX, r=(0.11, 0.085)); C, N = limbs(k, w, brac=w.gold, thigh=w.plate, knee=w.gold, greave=w.boot, toe=w.gold, kk=1.25, r=0.16, flare=1.5, bflare=1.55); k.cape(w.cape)
_cg = 0xc8983c
_common = dict(rim=rolled(0xe8c468), gold=framed(edged(worn(_cg, 1, 0.55, 1.25)), 0xf4dc90, 0.06), lion=worn(0xe0b858, 2, 0.55, 1.25), dark=DK, boot=framed(edged(worn(0xb0a078, 3, 0.55, 1.2)), 0xe8c468, 0.07), glove=worn(0x6a5834, 4, 0.6, 1.25))
@tier('knight9', glow=0xc0f0ff, **_common, plate=framed(edge_line(worn(0x2e4a7a, 5, 0.55, 1.3), _cg, ((0.3, 0.05),)), 0xe0bc60, 0.07), stone=framed(edged(worn(0xb0bcc8, 6, 0.6, 1.2)), 0xe8f0f4, 0.04), board=framed(worn(0x28548c, 7, 0.55, 1.35), 0xe8c468, 0.1), scarf=woven(0x2a5a94, 8), under=worn(0x2a3450, 9), breast=framed(edged(worn(0x30507e, 10, 0.55, 1.3)), 0xe0bc60, 0.06), light_g=bright(0xd0f8ff), jade_g=bright(0x70ffe0), cape=cape_cloth(woven(0x244a80, 11, folds=3), 0xe8c468, mark_sun))
def wrynn(k, w): crusader(k, w, w.stone, w.board)
@tier('paladin9', glow=0xd8fff8, **_common, plate=framed(edge_line(worn(0xd8d2c0, 5, 0.6, 1.15), _cg, ((0.3, 0.05),)), 0xe0b850, 0.07), stone=framed(edged(worn(0xd0a448, 6, 0.55, 1.25)), 0xf8e4a0, 0.05), board=framed(worn(0xe0b84c, 7, 0.55, 1.2), 0xfff0b0, 0.08), scarf=woven(0x2a6a94, 8), under=worn(0x6a5a40, 9), breast=framed(edged(worn(0xe0dac8, 10, 0.65, 1.12)), 0xe0b850, 0.06), light_g=bright(0xe8fff0), jade_g=bright(0x70ffe0), cape=cape_cloth(woven(0xe0dccc, 11, folds=3), 0xd8a840, mark_sun))
def turalyon(k, w): crusader(k, w, w.stone, w.board)


# ═════════ VanCleef's: navy cloth and gold, a mask in a hood, an eagle's head perched on each shoulder over a row of claws ═════════
@tier('rogue9', glow=0x80f0ff, hood=woven(0x24365e, 1, folds=3), rim=rolled(0xc89048), gold=framed(edged(worn(0xb87a34, 2, 0.55, 1.25)), 0xe8b468, 0.06), navy=framed(hide(0x2a3c66, 3, 0.55, 1.3), 0xb8803c, 0.05), blue=framed(edged(worn(0x3a6a9a, 4, 0.55, 1.35)), 0xc89048, 0.08), claw=fade(worn(0xb87a34, 5, 0.55, 1.2), 0xf8dca0, 0.6), under=hide(0x1e2a48, 6), glove=hide(0x4a3424, 7), dark=DK, mask=framed(worn(0xc88a44, 8, 0.55, 1.25), 0xf0c078, 0.05), mouth=bright(0xc04a10), breast=framed(scrolls(hide(0x2c4272, 9), 0xc89048, reps=1), 0xb8803c, 0.05), lamp_g=bright(0xa0f8ff), buckle=framed(chevrons(hide(0x26365c, 10), (0x6a4a2c,), n=3, w=0.1, slope=0.0), 0xb8803c, 0.06), belt=framed(scrolls(worn(0x8a5a28, 11), 0xf0c078, reps=4), 0xe8b468, 0.12), cape=cape_cloth(woven(0x1e2e54, 12, folds=3), 0xc89048, mark_skull))
def vancleef(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.1, tip=(0, 0.12), deep=0.04, a=0.95, r=0.028); k.mantle(w.hood, w.rim, a=17); k.inside(w.dark, a=62, rows=((1.9, 0.9), (1.6, 1.0), (1.2, 0.86))); eyes(k, w.lamp_g, z=1.68, x=(0.05, 0.125, 0.21), r=0.045, up=0.05, y=0.48)
    with k.on('head', 'metal') as p:  # a mask of brass: brow and cheeks, a grin cut in it
        plaque(p, w.mask, w.rim, [(0, -0.1), (0.05, 0.03), (0.2, 0.1), (0.17, 0.2), (0.0, 0.26), (-0.17, 0.2), (-0.2, 0.1), (-0.05, 0.03)], (0, hy - 0.475, 1.72), (1, 0, 0), (0, 0.14, 1), HEAD, thick=0.035, rim_w=0.014, warp=lambda x, y: 1.0 * x * x)
        M = k.HD(0.34, 0.48, [(1.6, 1.0, 0.03), (1.48, 1.03, 0.05), (1.34, 0.9, 0.04), (1.22, 0.7, 0.02)], -44, 44, keel=0.05); sheet(p, w.mask, HEAD, M, ns=8, rim=w.rim, top_rim=True, rim_w=0.016)
        spine_tube(p, w.dark, [M.at(a, *M.row_at(1.4 + abs(a) * 0.0014), 0.004) for a in (-28, -14, 0, 14, 28)], [0.008, 0.026, 0.032, 0.026, 0.008], HEAD, sides=6)
    k.lames(3, 0.2, w.navy, w.rim, sleeve=w.under, m='metal'); k.cap(w.blue, w.rim, 0.31, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the eagle: a smooth crown, a hooked beak, feathers swept back off the neck
        n = V(0.25, -1, 0).normalized(); c = Q + V(0.02, -0.06, 0.27); ball(p, w.gold, c, (0.12, 0.15, 0.115), SHO, rings=6, sides=10); great_horn(p, w.claw, c + n * 0.1 + V(0, 0, 0.02), n, 0.24, 0.075, SHO, curl=(0, 0, -1.7), sides=8, n=6, squash=(0.8, 1), power=0.6)
        for q in (-1, 1): spine_tube(p, w.gold, [c + n * 0.11 + V(0.03 * q, 0, 0.055), c + V(0.1 * q, -0.02, 0.085), c + V(0.11 * q, 0.1, 0.1)], [0.02, 0.032, 0.012], SHO, sides=6); ball(p, w.dark, c + n * 0.07 + V(0.085 * q, 0, 0.035), (0.02, 0.026, 0.018), SHO, rings=4, sides=6)
        for a, L in ((-0.35, 0.26), (0, 0.32), (0.35, 0.28), (0.8, 0.26)): blade_geo(p, w.gold, c + V(0.05 * a, 0.07, 0.03 - abs(a) * 0.04), V(a, 0.9, 0.55), V(1, 0, 0), L, 0.11, t=0.035, bones=SHO)
        for y, L in ((-0.2, 0.24), (-0.08, 0.3), (0.05, 0.32), (0.17, 0.28)): great_horn(p, w.claw, Q + V(0.25, y, 0.0), (1, y, 0.15), L, 0.05, SHO, curl=(-0.4, 0, 1.0), sides=6, n=6)
        ring(p, w.gold, Q + V(0.1, -0.31, 0.03), 0.095, 0.03, SHO, X=(1, 0.2, 0), Y=(0, 0.25, 1))
    k.gem('shoulders', w.lamp_g, Q + V(0.1, -0.3, 0.03), (0.08, 0.05, 0.08), SHO, True, True, rings=6, sides=12)
    F, G, B = trunk(k, w, waist=w.navy, wrim=w.rim, collar=w.gold, belt=w.belt, h=0.12, skirt=[w.gold, w.navy, w.gold], L=0.22)
    with k.on('chest', 'metal') as p:
        emblem(p, w.gold, G, 1.08, 0, 0.11, 0.1, CHEST, w.rim, out=0.03, pts=CREST)
        for z in (0.98, 0.92, 0.86): spine_tube(p, w.claw, [G.at(-7, *G.row_at(z), 0.015), G.at(7, *G.row_at(z + 0.012), 0.015)], [0.014, 0.014], SPINE, sides=5)
    badge(k, w, B, w.gold, pts=((-1.3, 0.3), (0, 1), (1.3, 0.3), (0.9, -0.6), (0, -0.9), (-0.9, -0.6)), r=(0.09, 0.09)); C, N = limbs(k, w, brac=w.blue, thigh=w.buckle, knee=w.gold, greave=w.navy, toe=w.gold, r=0.148, flare=1.4, bflare=1.45, kk=1.2)
    k.gem('feet', w.lamp_g, N.at(0, *N.row_at(0.29), 0.025), (0.03, 0.016, 0.035), ll(), True); k.gem('hands', w.lamp_g, (0.6, 0, 1.107 + 0.155), (0.034, 0.04, 0.018), la(), True); k.cape(w.cape)


# ═════════ Windrunner's and Nobundo's: a helm drawn to a point, and at each shoulder a great scroll of horn fringed below, an amber set in it ═════════
def ranger(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        S_ = k.HD(0.44, 0.49, [(2.46, 0.1, 0.02), (2.32, 0.34, 0.05), (2.14, 0.66, 0.06), (1.97, 0.92, 0.05), (1.82, 1.05, 0.05)], 0, 360, keel=0.07, kw=44); sheet(p, w.helm, HEAD, S_, ns=18, rim=w.rim, rim_w=0.034, cap=2.52); k.sides(p, w.helm, a=72, rim=w.rim)
        for q in (-1, 1): sheet(p, w.helm, HEAD, k.HD(0.45, 0.51, [(1.64, 1.03, 0.06), (1.5, 1.06, 0.1), (1.36, 0.98, 0.09), (1.18, 0.78, 0.05)], *sorted((q * 9, q * 88)), keel=0.12, kw=40), ns=8, rim=w.rim, top_rim=True, rim_w=0.022)
        plaque(p, w.gold, w.rim, [(-0.045, -0.3), (0.045, -0.3), (0.06, -0.02), (0.13, 0.08), (0.05, 0.2), (0, 0.42), (-0.05, 0.2), (-0.13, 0.08), (-0.06, -0.02)], (0, hy - 0.59, 1.88), (1, 0, 0), (0, 0.26, 1), HEAD, thick=0.045, rim_w=0.018)
    k.inside(w.dark); eyes(k, w.eye_g, r=0.036); k.gem('head', w.amber_g, (0, hy - 0.6, 1.95), (0.035, 0.022, 0.05), HEAD)
    k.lames(3, 0.2, w.cloth, w.rim, sleeve=w.under, m='metal'); k.cap(w.scale, w.rim, 0.32, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the scroll: from behind the shoulder, over, and curled in towards the head
        spine_tube(p, w.scroll, [Q + V(*c) for c in ((0.02, -0.12, 0.1), (0.2, -0.06, 0.12), (0.36, 0.02, 0.22), (0.45, 0.06, 0.38), (0.42, 0.08, 0.55), (0.29, 0.08, 0.63), (0.18, 0.06, 0.58), (0.15, 0.04, 0.48), (0.22, 0.03, 0.43))], [0.09, 0.13, 0.135, 0.125, 0.11, 0.09, 0.07, 0.05, 0.02], SHO, sides=9)
        for x, y, z in ((0.2, -0.06, 0.12), (0.4, 0.04, 0.3)): ring(p, w.gold, Q + V(x, y, z), 0.14, 0.03, SHO, X=(0, 1, 0), Y=(-0.6, 0, 0.8) if x < 0.3 else (-0.9, 0, 0.35))
        plaque(p, w.gold, w.rim, [(x * 0.13, y * 0.13) for x, y in ((0, -1.2), (1, -0.4), (1, 0.6), (0, 1.1), (-1, 0.6), (-1, -0.4))], Q + V(0.09, -0.3, 0.06), (1, 0.2, 0), (0, 0.35, 1), SHO, thick=0.05, rim_w=0.026)
    with k.on('shoulders', 'matte', True, True) as p: tuft_ring(p, w.fringe, Q - AX * 0.05, AX, FRONT, 0.32, 0.33, 0.2, 17, SHO, flare=0.3)
    k.gem('shoulders', w.amber_g, Q + V(0.09, -0.335, 0.06), (0.07, 0.035, 0.08), SHO, True, True, rings=5, sides=8)
    k.gem('hands', w.amber_g, (0.5, 0, 1.107 - 0.16), (0.04, 0.04, 0.05), la(), True)
_rn = dict(dark=DK)
@tier('archer9', glow=0xffb040, **_rn, helm=framed(edged(worn(0x7a4e34, 1, 0.55, 1.25)), 0xc88a4c, 0.05), gold=framed(worn(0xc88a34, 2, 0.6, 1.2), 0xf0c470, 0.07), rim=rolled(0xc88c48), scroll=ringed(0xb07a3c, 0x5a3a20, 12), scale=framed(scales(0x34427e, 0x6a80c0, 7, 5), 0xc88c48, 0.07), cloth=framed(hide(0x38468a, 3, 0.55, 1.3), 0xc88c48, 0.06), fringe=pelt(0xb08448, 4), under=hide(0x2c3468, 5), glove=hide(0x5a3a2a, 6), breast=framed(scrolls(worn(0x3c4c90, 7, 0.55, 1.3), 0xe0a850, reps=1), 0xc88c48, 0.06), white=framed(woven(0xe0d8c8, 8), 0xc88c48, 0.08), pelt_=framed(spots(hide(0x6a4430, 9), 0xc09060, n=4, r=0.13), 0xc88c48, 0.07), amber_g=bright(0xffa830), eye_g=bright(0xffffff), cape=cape_cloth(woven(0x2c3a78, 10, folds=3), 0xc88c48, mark_leaf))
def windrunner(k, w):
    ranger(k, w); F, G, B = trunk(k, w, waist=w.cloth, wrim=w.rim, collar=w.gold, belt=w.gold, h=0.1, skirt=[w.white, w.pelt_, w.cloth], L=0.3)
    with k.on('chest', 'metal') as p: emblem(p, w.gold, G, 1.05, 0, 0.14, 0.12, CHEST, w.rim, out=0.03, pts=CREST)
    k.gem('chest', w.amber_g, G.at(0, *G.row_at(1.06), 0.05), (0.036, 0.024, 0.055), CHEST); badge(k, w, B, w.gold, w.amber_g, pts=CREST, r=(0.12, 0.09)); limbs(k, w, brac=w.cloth, thigh=w.pelt_, knee=w.gold, greave=w.cloth, toe=w.gold, kk=1.3, r=0.15, flare=1.5, bflare=1.55); k.cape(w.cape)
@tier('shaman9', glow=0xffa040, **_rn, helm=framed(edged(worn(0x8a4e24, 1, 0.55, 1.25)), 0xd08c44, 0.05), gold=framed(worn(0xc8803a, 2, 0.6, 1.2), 0xf0b870, 0.07), rim=rolled(0xd08c48), scroll=ringed(0xa89a98, 0x5a5054, 12), scale=framed(scales(0x1c6a64, 0x50b098, 7, 5), 0xd08c48, 0.07), cloth=framed(woven(0x6a5478, 3, folds=2), 0xd08c48, 0.06), fringe=pelt(0xa87a48, 4), under=woven(0x4a3a5a, 5), glove=hide(0x2a5a54, 6), breast=framed(scrolls(worn(0x7a4a44, 7, 0.55, 1.3), 0xe8a860, reps=1), 0xd08c48, 0.06), teal=framed(woven(0x1e7a68, 8, folds=2), 0xd08c48, 0.09), robe=flow(woven(0x6e5a80, 9, folds=5), 0x2a7a6a, n=2, seed=37, w=0.2, halo=0.0), hem=framed(woven(0x1e6a5c, 10), 0xe0943c, 0.18), front=framed(scales(0x5a2030, 0x9a4a50, 6, 7), 0xd08c48, 0.08), amber_g=bright(0xff8828), eye_g=bright(0xd8f0ff), cape=cape_cloth(woven(0x1c5e54, 11, folds=3), 0xd08c48, mark_flame))
def nobundo(k, w):
    ranger(k, w); F, G, B = trunk(k, w, collar=w.gold, belt=w.teal, h=0.1, back=w.cloth, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.cloth); s = k.HD(0.41, 0.44, [(1.28, 0.98), (1.18, 1.02), (1.06, 1.2)], -75, 75)
    with k.on('head') as p: sheet(p, w.teal, HEAD, s, ns=10, rim=w.rim, rim_w=0.016)
    with k.on('chest', 'metal') as p: emblem(p, w.gold, G, 0.98, 0, 0.15, 0.13, CHEST, w.rim, out=0.03, pts=CREST)
    k.gem('chest', w.amber_g, G.at(0, *G.row_at(0.98), 0.05), (0.04, 0.024, 0.055), CHEST); badge(k, w, B, w.gold, w.amber_g, pts=((0, -1.5), (0.8, 0), (0.5, 0.9), (-0.5, 0.9), (-0.8, 0)), r=(0.09, 0.1))
    gown(k, w, w.robe, w.hem, front=w.front, fw=24, side=w.teal, sa=45, sw=11, brac=w.teal, back=w.gold, m='metal', shoe=w.gold); k.hang(w.teal, w.rim, [(-0.13, 0), (0.13, 0), (0.14, 0.1), (0.0, 0.27), (-0.14, 0.1)], at=(0, -0.4, 0.62), tilt=0.13); k.cape(w.cape)


# ═════════ Malfurion's: moss and old gold, a cowl with an owl's beak, small birds' heads at the shoulders holding violet stones ═════════
@tier('druid9', glow=0xd080ff, hood=woven(0x4a4a26, 1, folds=3), rim=rolled(0xc09048), gold=framed(edged(worn(0xb08040, 2, 0.55, 1.25)), 0xe8c078, 0.06), teal=framed(scrolls(woven(0x1e5a5c, 3, folds=2), 0xc89848, reps=1), 0xc09048, 0.07), olive=framed(leaves(0x4a5226, 0x7a7e40, 3, 5), 0xc09048, 0.06), claw=fade(worn(0xb08040, 4, 0.55, 1.2), 0xf4e0a8, 0.6), robe=flow(woven(0x3c3e1e, 5, folds=5), 0x7a6430, n=2, seed=38, w=0.07, halo=0.0), hem=framed(spots(woven(0x2a3a3c, 6), 0xb060f0, n=5, r=0.16), 0xc09048, 0.13), front=framed(flow(woven(0x5a2a3a, 7), 0xc89848, n=2, seed=39, w=0.08, halo=0.0), 0xc09048, 0.1), under=woven(0x2c2e18, 8), glove=hide(0x4a4a28, 9), dark=DK, gem_g=bright(0xc070ff), breast=framed(scrolls(hide(0x54582c, 10), 0xd8a858, reps=1), 0xc09048, 0.06), fur=pelt(0xb8b0a0, 11), cape=cape_cloth(leaves(0x34401c, 0x5e6a30, 4, 6), 0xc09048, mark_leaf))
def malfurion(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.12, tip=(0, 0.12), deep=0.04, a=1.02, r=0.028); k.mantle(w.hood, w.rim, a=17)
    with k.on('head', 'metal') as p:
        great_horn(p, w.claw, (0, hy - 0.52, 1.93), (0, -0.85, -0.5), 0.26, 0.075, HEAD, curl=(0, 0.7, -1.0), sides=8, n=6, squash=(0.8, 1), power=0.6); plaque(p, w.gold, w.rim, [(0, -0.08), (0.1, -0.02), (0.26, 0.0), (0.2, 0.09), (0.07, 0.12), (0, 0.28), (-0.07, 0.12), (-0.2, 0.09), (-0.26, 0.0), (-0.1, -0.02)], (0, hy - 0.55, 1.97), (1, 0, 0), (0, 0.42, 1), HEAD, thick=0.035, rim_w=0.016, warp=lambda x, y: 1.6 * x * x)
        for q in (-1, 1): [plaque(p, w.gold, w.rim, [(0, -0.05), (L * 0.6, -0.07), (L, 0.03), (L * 0.6, 0.05), (0, 0.05)], (0.42 * q, hy - 0.1, z), (0.9 * q, 0.3, u), (-u * q, 0, 0.9), HEAD, thick=0.03, rim_w=0.016) for z, u, L in ((1.86, 0.45, 0.36), (1.74, 0.15, 0.28))]
    for q in (-1, 1): k.gem('head', w.gem_g, (0.12 * q, hy - 0.55, 2.0), (0.034, 0.022, 0.03), HEAD)
    k.lames(3, 0.2, w.olive, w.rim, sleeve=w.under, m='metal'); k.cap(w.teal, w.rim, 0.31, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        n = V(0.3, -1, 0).normalized(); c = Q + V(-0.01, -0.08, 0.24); ball(p, w.gold, c, (0.1, 0.13, 0.095), SHO, rings=6, sides=9); great_horn(p, w.claw, c + n * 0.09, n, 0.2, 0.06, SHO, curl=(0, 0, -1.5), sides=7, n=5, power=0.6)
        for q in (-1, 1): ball(p, w.dark, c + n * 0.06 + V(0.07 * q, 0, 0.03), (0.018, 0.022, 0.016), SHO, rings=4, sides=6)
        for a, L in ((-0.3, 0.26), (0.1, 0.32), (0.5, 0.28)): blade_geo(p, w.gold, c + V(0.05 * a, 0.06, 0.03), V(a, 0.8, 0.7), V(1, 0, 0), L, 0.1, t=0.03, bones=SHO)
        for x, y, t, L in ((0.12, 0.08, 0.35, 0.34), (0.22, 0.06, 0.75, 0.38), (0.27, 0.03, 1.3, 0.36), (0.28, 0.0, 2.6, 0.3)): great_horn(p, w.claw, Q + V(x, y, 0.08), (t, 0, 1), L, 0.05, SHO, curl=(-0.6, 0, 0.5), sides=6, n=6)
        ring(p, w.gold, Q + V(0.09, -0.3, 0.05), 0.105, 0.032, SHO, X=(1, 0.2, 0), Y=(0, 0.3, 1))
    k.gem('shoulders', w.gem_g, Q + V(0.09, -0.29, 0.05), (0.088, 0.055, 0.088), SHO, True, True, rings=6, sides=12)
    with k.on('shoulders', 'matte', True, True) as p: tuft_ring(p, w.fur, Q - AX * 0.06, AX, FRONT, 0.31, 0.32, 0.15, 17, SHO, flare=0.3)
    F, G, B = trunk(k, w, m='matte', back=w.olive, collar=w.gold, belt=w.gold, h=0.08, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.olive)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): spine_tube(p, w.gold, [G.at(3 * q, *G.row_at(0.88), 0.02), G.at(12 * q, *G.row_at(0.98), 0.025), G.at(22 * q, *G.row_at(1.08), 0.025), G.at(32 * q, *G.row_at(1.12), 0.015)], [0.01, 0.022, 0.024, 0.01], CHEST, sides=6)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.07), 0.03), (0.034, 0.022, 0.05), CHEST); badge(k, w, B, w.gold, w.gem_g, pts=CREST, r=(0.12, 0.08))
    gown(k, w, w.robe, w.hem, side=w.teal, sa=38, sw=17, brac=w.teal, back=w.gold, m='metal', shoe=w.gold); k.hang(w.front, w.rim, [(-0.09, 0), (0.09, 0), (0.13, 0.22), (0.0, 0.42), (-0.13, 0.22)], at=(0, -0.385, 0.66), tilt=0.13); k.gem('chest', w.gem_g, (0, -0.46, 0.42), (0.032, 0.02, 0.085), HIPS); k.cape(w.cape)


# ═════════ Khadgar's and Kel'Thuzad's: a cowl behind a mask of steel, collar-high plates at the shoulders lapped by broad fins, a pointed apron ═════════
def archmage(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.12, tip=(0, 0.12), deep=0.05, a=0.92, r=0.028); k.mantle(w.hood, w.rim, a=17); k.inside(w.dark, a=62, rows=((1.9, 0.9), (1.6, 1.0), (1.2, 0.86))); eyes(k, w.eye_g, z=1.66, x=(0.06, 0.13, 0.2), r=0.032, up=0.03, y=0.49)
    with k.on('head', 'metal') as p:
        plaque(p, w.steel, w.rim, [(0, -0.3), (0.045, -0.06), (0.17, -0.12), (0.24, 0.0), (0.12, 0.13), (0, 0.24), (-0.12, 0.13), (-0.24, 0.0), (-0.17, -0.12), (-0.045, -0.06)], (0, hy - 0.55, 1.9), (1, 0, 0), (0, 0.26, 1), HEAD, thick=0.04, rim_w=0.018, warp=lambda x, y: 1.6 * x * x)
        for q in (-1, 1): plaque(p, w.steel, w.rim, [(-0.05, 0.2), (0.05, 0.16), (0.06, -0.08), (0.02, -0.26), (-0.05, -0.1)] if q > 0 else [(-0.05, 0.16), (0.05, 0.2), (0.05, -0.1), (-0.02, -0.26), (-0.06, -0.08)], (0.27 * q, hy - 0.5, 1.5), (0.82, 0.57 * q, 0), UP, HEAD, thick=0.035, rim_w=0.016)
    k.gem('head', w.gem_g, (0, hy - 0.58, 1.97), (0.036, 0.022, 0.055), HEAD)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.plate, w.rim, 0.33, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        plaque(p, w.steel, w.rim, [(-0.16, -0.1), (0.16, -0.14), (0.24, 0.1), (0.2, 0.38), (0.02, 0.66), (-0.05, 0.4), (-0.17, 0.2)], Q + V(-0.03, 0.06, 0.1), (0.92, -0.35, 0), (0.12, 0, 1), SHO, thick=0.07, rim_w=0.032)
        for x, y, z, a, L, W in ((0.08, 0.02, 0.1, 40, 0.46, 0.13), (0.13, -0.02, 0.03, 12, 0.52, 0.13), (0.12, -0.07, -0.05, -18, 0.44, 0.11)): blade(p, w.steel, w.rim, Q + V(x, y, z), a, L, W, SHO, thick=0.05, rim_w=0.028, hook=0.8)
        plaque(p, w.plate, w.rim, [(-0.12, 0.08), (0.12, 0.06), (0.14, -0.06), (0, -0.18), (-0.13, -0.06)], Q + V(0.05, -0.29, 0.1), (1, 0.2, 0), (0, 0.4, 1), SHO, thick=0.05, rim_w=0.024); ball(p, w.gold, Q + V(0.05, -0.32, 0.1), (0.05, 0.03, 0.05), SHO, rings=5, sides=9)
    k.gem('shoulders', w.gem_g, Q + V(0.27, 0.1, 0.24), (0.06, 0.05, 0.09), SHO, True, True, rings=5, sides=7)
    F, G, B = trunk(k, w, collar=w.steel, belt=w.belt, h=0.13, back=w.plate, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98)), pouch=w.hood)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): plaque(p, w.steel, w.rim, [(0.0, -0.1), (0.08 * q, -0.04), (0.17 * q, 0.1), (0.07 * q, 0.1), (0.0, 0.0)][::q], G.at(4 * q, *G.row_at(1.02), 0.03), (1, 0.15 * q, 0), UP, CHEST, thick=0.03, rim_w=0.013)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.1), 0.035), (0.06, 0.026, 0.05), CHEST, rings=5, sides=10); badge(k, w, B, w.steel, w.jewel_g, pts=((-1.6, 0.4), (0, 1), (1.6, 0.4), (0.9, -0.5), (0, -1), (-0.9, -0.5)), r=(0.1, 0.1))
    gown(k, w, w.robe, w.hem, front=w.front, fw=13, side=w.steel, sa=36, sw=9, brac=w.steel, back=w.plate, m='metal', shoe=w.plate)
    with k.on('chest', 'metal') as p: plaque(p, w.steel, w.rim, [(-0.17, 0.1), (-0.06, 0.04), (0, 0.13), (0.06, 0.04), (0.17, 0.1), (0.13, -0.05), (0, -0.16), (-0.13, -0.05)], (0, -0.475, 0.32), (1, 0, 0), (0, 0.1, 1), HIPS, thick=0.03, rim_w=0.018)
    k.gem('chest', w.gem_g, (0, -0.5, 0.32), (0.034, 0.02, 0.038), HIPS); k.gem('hands', w.gem_g, (0.6, 0, 1.107 + 0.158), (0.034, 0.04, 0.018), la(), True); k.cape(w.cape)
@tier('mage9', glow=0xffe0b0, hood=woven(0x6a3a6a, 1, folds=3), rim=rolled(0xb0b0c4), steel=framed(edged(worn(0x8a90b0, 2, 0.55, 1.25)), 0xd0d4e4, 0.06), plate=framed(flow(worn(0x6a7098, 3, 0.55, 1.3), 0x9a6a9a, n=2, seed=40, w=0.1, halo=0.0), 0xb8bcd0, 0.06), robe=flow(woven(0x5a3460, 4, folds=5), 0x40407a, n=2, seed=41, w=0.2, halo=0.0), hem=framed(scrolls(woven(0x4a3a5a, 5), 0xb0b0c4, reps=6), 0xb0b0c4, 0.12), front=framed(woven(0x8a3a6a, 6), 0xb0b0c4, 0.13), belt=framed(scrolls(hide(0x6a4a44, 7), 0xb0a8b8, reps=5), 0xb0a8b8, 0.12), under=woven(0x3c2c48, 8), glove=hide(0x3a3444, 9), dark=DK, gold=worn(0xe0a840, 10, 0.6, 1.2), gem_g=bright(0xffc040), jewel_g=bright(0x50ffd8), eye_g=bright(0xffe0a0), breast=framed(woven(0x74406e, 11, folds=2), 0xb0b0c4, 0.05), cape=cape_cloth(woven(0x4a2850, 12, folds=3), 0xb0b0c4, mark_star))
def khadgar(k, w): archmage(k, w)
@tier('warlock9', glow=0xc0ff80, hood=woven(0x2a2e58, 1, folds=3), rim=rolled(0xa86850), steel=framed(edged(worn(0x8a5a4c, 2, 0.55, 1.25)), 0xd09a80, 0.06), plate=framed(flow(worn(0x34406c, 3, 0.55, 1.3), 0x7a4a4a, n=2, seed=40, w=0.1, halo=0.0), 0xb87c64, 0.06), robe=flow(woven(0x262a48, 4, folds=5), 0x4a3440, n=2, seed=41, w=0.2, halo=0.0), hem=framed(scrolls(woven(0x3a2c38, 5), 0xa86850, reps=6), 0xa86850, 0.12), front=framed(woven(0x36407a, 6), 0xa86850, 0.13), belt=framed(scrolls(hide(0x5a3430, 7), 0xc08468, reps=5), 0xb87c64, 0.12), under=woven(0x1e2036, 8), glove=hide(0x2c2a34, 9), dark=DK, gold=worn(0xb87c50, 10, 0.6, 1.2), gem_g=bright(0x90ff50), jewel_g=bright(0x60ff70), eye_g=bright(0xb0ff70), breast=framed(woven(0x303a68, 11, folds=2), 0xa86850, 0.05), thorn=fade(worn(0x7a4a40, 12, 0.55, 1.2), 0xd0a088, 0.7), cape=cape_cloth(woven(0x222648, 13, folds=3), 0xa86850, mark_skull))
def kelthuzad(k, w):
    archmage(k, w)
    with k.on('shoulders', 'metal', True, True) as p: [great_horn(p, w.thorn, Q + V(x, y, z), (1, y * 2, 0.4), 0.2, 0.034, SHO, curl=(0, 0, 0.8), sides=6, n=4) for x, y, z in ((0.27, -0.15, -0.02), (0.2, -0.24, -0.06), (0.3, 0.0, 0.02))]
    with k.on('chest', 'metal') as p: [great_horn(p, w.thorn, (0.105 * q, -0.43 - (0.6 - z) * 0.14, z), (1 * q, -0.2, 0.35), 0.1, 0.02, HIPS, sides=5, n=3) for z in (0.55, 0.47, 0.4) for q in (-1, 1)]


# ═════════ Velen's: gold shells on sea-blue, a crown with a dark veil falling from it, stones like deep water ═════════
@tier('priest9', glow=0x70f0ff, veil=woven(0x24487a, 1, folds=3), rim=rolled(0xc89a50), gold=framed(edged(worn(0xb88844, 2, 0.55, 1.25)), 0xf0cc80, 0.07), teal=framed(edged(worn(0x3a8a98, 3, 0.55, 1.35)), 0xd8a858, 0.07), robe=flow(woven(0x5a4234, 4, folds=5), 0x3a5a7a, n=2, seed=42, w=0.12, halo=0.0), hem=framed(scrolls(woven(0x4a3428, 5), 0xd8a858, reps=5), 0xc89a50, 0.12), front=framed(edge_line(woven(0x24588a, 6, folds=1), 0xd8a858, ((0.25, 0.03),)), 0xc89a50, 0.12), under=woven(0x2c3c50, 7), glove=hide(0x4a3a34, 8), dark=lambda u, v: hexc(0x101828)[None, None] * (0.7 + 0.5 * v), gem_g=bright(0x40e8ff), smoke_g=lambda u, v: hexc(0x3080c0)[None, None] * (1.0 - 0.5 * v), breast=framed(edged(worn(0x44909c, 9, 0.55, 1.35)), 0xd8a858, 0.06), orange=framed(woven(0x9a5a28, 10, folds=1), 0xd8a858, 0.09), blue=framed(woven(0x2a5a8a, 11, folds=2), 0xc89a50, 0.07), cape=cape_cloth(woven(0x20446e, 12, folds=3), 0xc89a50, mark_diamonds))
def velen(k, w):
    hx, hy = k.hc
    k.hood(w.veil, w.rim, top=2.07, tip=(0, 0.1), deep=0.02, a=1.0, r=0.024); k.mantle(w.veil, w.rim, a=17)
    with k.on('head') as p: s = k.HD(0.36, 0.475, [(1.62, 1.0, 0.03), (1.46, 1.03, 0.04), (1.3, 0.94, 0.02), (1.16, 0.84)], -44, 44, keel=0.02); sheet(p, w.dark, HEAD, s, ns=8)
    with k.on('head', 'metal') as p:  # the crown over the hood: five leaves of gold, the middle one tall
        sheet(p, w.gold, HEAD, k.HD(0.47, 0.545, [(2.0, 0.84, 0.0), (1.92, 0.94, 0.02), (1.84, 1.0, 0.03)], -84, 84, keel=0.05), ns=12, rim=w.rim, top_rim=True, rim_w=0.022)
        for a, L in ((0, 0.42), (32, 0.3), (62, 0.24)):
            for q in ((1,) if a == 0 else (-1, 1)): t = math.radians(a); o = V(math.sin(t) * q, -math.cos(t), 0); plaque(p, w.gold, w.rim, [(-0.085, -0.05), (0, -0.1), (0.085, -0.05), (0.08, L * 0.45), (0, L), (-0.08, L * 0.45)], V(0, hy, 1.95) + V(o.x * 0.43, o.y * 0.5, 0), (math.cos(t), math.sin(t) * q, 0), V(-o.x * 0.25, -o.y * 0.3, 1), HEAD, thick=0.035, rim_w=0.018)
    k.gem('head', w.gem_g, (0, hy - 0.54, 2.02), (0.04, 0.026, 0.07), HEAD)
    k.lames(3, 0.19, w.blue, w.rim, sleeve=w.under, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # shells, lip over lip
        for r, z in ((0.34, 0.0), (0.27, 0.09), (0.19, 0.17)): sheet(p, w.gold if r != 0.27 else w.teal, SHO, Sheet(Q + AX * z, AX, FRONT, r * 1.05, r, [(0.12, 0.42), (0.08, 0.76), (0.0, 1.04), (-0.05, 1.12)], 0, 360), ns=12, rim=w.rim, rim_w=0.028, cap=0.13)
        blade(p, w.gold, w.rim, Q + V(-0.04, 0.02, 0.14), 82, 0.4, 0.1, SHO, thick=0.045, rim_w=0.022, hook=-0.8); blade(p, w.gold, w.rim, Q + V(0.2, 0.0, 0.0), 14, 0.34, 0.1, SHO, thick=0.045, rim_w=0.022, hook=0.8)
    for a in (-75, -10): t = math.radians(a); k.gem('shoulders', w.gem_g, Q + V(0.31 * math.cos(t), 0.31 * math.sin(t), 0.06), (0.05, 0.05, 0.05), SHO, True, True, rings=5, sides=9)
    with k.on('shoulders', 'glow', True, True) as p: [great_horn(p, w.smoke_g, Q + V(x, 0.14, 0.14), (0.3, 0.1, 1), L, 0.055, SHO, curl=(c, 0, 0.1), sides=6, n=6) for x, L, c in ((0.06, 0.42, 0.4), (0.18, 0.46, -0.4), (0.3, 0.36, 0.3))]
    F, G, B = trunk(k, w, collar=w.gold, belt=w.gold, h=0.08, back=w.blue, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.blue)
    with k.on('chest', 'metal') as p: sheet(p, w.orange, SPINE, k.BD(0.32, 0.345, [(0.92, 1.0), (0.84, 0.99), (0.75, 1.0)], -58, 58), ns=10, rim=w.rim, top_rim=True, rim_w=0.016); emblem(p, w.gold, G, 1.04, 0, 0.13, 0.11, CHEST, w.rim, out=0.03, pts=CREST)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.05), 0.05), (0.038, 0.024, 0.045), CHEST); badge(k, w, B, w.gold, w.gem_g, pts=CREST, r=(0.12, 0.09))
    gown(k, w, w.robe, w.hem, front=w.front, fw=18, side=w.blue, sa=40, sw=11, brac=w.teal, back=w.gold, m='metal', shoe=w.gold)
    with k.on('chest', 'metal') as p: ring(p, w.gold, (0, -0.475, 0.34), 0.085, 0.026, HIPS, Y=(0, 0.12, 1), sq=1.35)
    k.gem('chest', w.gem_g, (0, -0.475, 0.34), (0.06, 0.026, 0.085), HIPS, rings=6, sides=10); k.cape(w.cape)
