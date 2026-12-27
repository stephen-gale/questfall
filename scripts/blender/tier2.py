# Tier 2 (Nether Rift XX's): Wrath, Judgement, Bloodfang, Dragonstalker, Stormrage, Netherwind, Transcendence, Nemesis and
# the Ten Storms (tiers.py builds them, tierkit.py has the parts).
from tierkit import *
SETS = {}
def tier(name, glow=None, **paint):
    def reg(fn): SETS[name] = (dict(glow=glow, paint=paint), fn); return fn
    return reg
DK = lambda u, v: hexc(0x121014)[None, None] * (0.8 + 0.2 * v)


# ═════════ Wrath: indigo plate bound in bronze, a T of green light in a closed helm, a crescent blade for a crest and one on each shoulder ═════════
_v, _vl, _g, _s, _br = 0x40357c, 0x8a80cc, 0xc08e3c, 0xc9ccd6, 0x7c5a38
@tier('knight2', glow=0x58ff20, plate=edged(worn(_v, 1), rivets=0), pale=edged(worn(_vl, 2)), gold=worn(_g, 3, 0.6, 1.25), rim=rolled(_g), steel=worn(_s, 4, 0.55, 1.25), bronze=edged(worn(_br, 5)), dark=DK,
      breast=framed(edge_line(worn(_v, 6), _g, ((0.3, 0.02), (0.62, 0.02))), _g, 0.05, 0.012), skull=bone(0xd8d0b0), brass=worn(0xa88046, 8), under=worn(0x2c2552, 9), green_g=bright(0x6aff30), cape=cape_cloth(woven(0x332a62, 10, folds=3), _g, mark_skull), lame=edge_line(worn(_v, 11), _g, ((0.16, 0.035), (0.5, 0.02))))
def wrath(k, w):
    hx, hy = k.hc
    def new(m='metal'): p = Part(f'Tier_head_{len(k.head)}', k.mats[m]); k.head.append((p, False)); return p
    k.helmed = True; H = lambda *a, **q: k.HD(*a, **q)
    # the helm: closed over the face but for a T bound in gold, its light behind it
    face_helm(new, lambda: new('matte'), lambda p: None, H, HEAD, w.dark, w.plate, w.gold, back=w.plate, eyes='tee', slit=8, keel=0.09, chin=0.04, w=0.04, h=0.03)
    J = H(0.475, 0.545, [(1.72, 1.03, 0.0), (1.5, 1.05, 0.03), (1.34, 1.03, 0.05), (1.2, 0.98, 0.04), (1.06, 0.88, 0.02)], -110, 110, keel=0.1, kw=55)
    with k.on('head', 'metal') as p:  # the jaw: a guard of its own over the plate, rising in points either side of the slot, higher towards the ears
        E = [(0, 1.34, 1.13), (7, 1.39, 1.135), (17, 1.565, 1.145), (27, 1.4, 1.155), (43, 1.635, 1.17), (56, 1.44, 1.19), (76, 1.7, 1.2), (92, 1.5, 1.21), (104, 1.46, 1.21)]
        patch(p, w.pale, J, [(-a, t, b) for a, t, b in E[:0:-1]] + E, HEAD, nz=5, step=8, thick=0.03)
        for q in (-1, 1):  # (a tusk of bone at the corner of the jaw, a smaller before it)
            great_horn(p, w.skull, J.at(58 * q, *J.row_at(1.3)), (0.8 * q, -0.75, 0.35), 0.2, 0.045, HEAD, curl=(0, 0, 0.9), sides=6, n=4)
            great_horn(p, w.skull, J.at(30 * q, *J.row_at(1.24)), (0.35 * q, -1, 0.15), 0.12, 0.034, HEAD, curl=(0, 0, 0.9), sides=6, n=3)
    M = H(0.455, 0.52, [(2.0, 0.8), (1.92, 0.95), (1.78, 1.05), (1.6, 1.07, 0.02), (1.42, 1.06, 0.015), (1.2, 1.05, -0.02)], -180, 180, keel=0.09, kw=52)
    with k.on('head', 'metal') as p:
        for q in (-1, 1):
            ribbon(p, w.gold, M, [(0, 1.875), (q * 22, 1.862), (q * 50, 1.88), (q * 78, 1.9), (q * 96, 1.8), (q * 100, 1.6), (q * 100, 1.36)], 0.05, 0.026, HEAD, side=0, base=0.006)   # gold over the brow and down behind the cheek
            plaque(p, w.gold, w.rim, [(-0.05, -0.09), (0.05, -0.09), (0.075, 0.02), (0.02, 0.17), (-0.03, 0.12), (-0.075, 0.02)], (0.465 * q, hy + 0.05, 1.86), (0, 1, 0), (0.12 * -q, 0, 1), HEAD, thick=0.04, rim_w=0.016)
        # the crest: an axe's crescent along the crown, springing from the brow, its front tip much the taller, held in a gold ridge
        cres = [(-0.44, -0.16), (-0.505, 0.02), (-0.53, 0.3), (-0.49, 0.62), (-0.36, 1.02), (-0.3, 0.68), (-0.18, 0.42), (-0.02, 0.29), (0.14, 0.3), (0.27, 0.41), (0.42, 0.66), (0.445, 0.38), (0.42, 0.12), (0.34, -0.12)]
        plaque(p, w.steel, w.steel, cres, (0, hy + 0.02, 2.06), BACK, UP, HEAD, thick=0.075, rim_w=0.05, rim_h=-0.02)
        plaque(p, w.gold, w.rim, [(-0.455, -0.2), (-0.475, 0.0), (-0.455, 0.22), (-0.375, 0.6), (-0.33, 0.36), (-0.21, 0.19), (-0.03, 0.13), (0.16, 0.13), (0.29, 0.2), (0.385, 0.4), (0.385, 0.12), (0.4, -0.1), (0.42, -0.24), (0.3, -0.2)], (0, hy + 0.02, 2.06), BACK, UP, HEAD, thick=0.115, rim_w=0.022)
    with k.on('head', 'glow') as p:
        sheet(p, w.green_g, HEAD, k.HD(0.435, 0.505, [(1.85, 1.0, 0.05), (1.69, 1.0, 0.05)], -56, 56, kw=52), ns=10, thick=0.004); sheet(p, w.green_g, HEAD, k.HD(0.435, 0.51, [(1.7, 1.0, 0.05), (1.37, 1.0, 0.05)], -9, 9, kw=52), ns=2, thick=0.004)
    k.lames(3, 0.2, w.lame, w.rim, m='metal')
    C = k.cap(w.lame, w.rim, 0.235, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the crescent: a broad axe's blade standing off the shoulder's edge
        at = Q + V(0.16, 0.05, 0.1)
        plaque(p, w.steel, w.steel, [(-0.12, 0.3), (0.12, 0.38), (0.3, 0.26), (0.39, 0.06), (0.38, -0.16), (0.27, -0.36), (0.2, -0.2), (0.08, -0.1), (-0.02, 0.06)], at, (1, 0.0, -0.12), (0.12, 0, 1), SHO, thick=0.05, rim_w=0.05, rim_h=-0.014)
        plaque(p, w.lame, w.rim, [(-0.1, 0.26), (0.08, 0.28), (0.22, 0.17), (0.28, 0.02), (0.26, -0.14), (0.2, -0.24), (0.08, -0.14), (-0.04, 0.02)], at, (1, 0.0, -0.12), (0.12, 0, 1), SHO, thick=0.085, rim_w=0.03)
        skull3(p, w.brass, w.dark, Q + V(0.12, -0.23, 0.04), 1.15, SHO, n=(0.35, -1, 0.1), eyes=w.dark)
    k.gem('shoulders', w.green_g, Q + V(0.12, -0.2, 0.16), (0.1, 0.035, 0.06), SHO, True, True)
    k.body(w.under, m='metal'); F = k.breast(w.breast, w.plate, w.rim, m='metal', collar=w.plate); k.waist(w.lame, w.rim, m='metal')
    with k.on('chest', 'metal') as p:
        skull3(p, w.skull, w.dark, F.at(0, *F.row_at(0.99), 0.0), 1.25, CHEST, n=(0, -1, 0.05), eyes=w.green_g)
        G = k.front()
        for a in (-38, 38): emblem(p, w.pale, G, 1.09, a, 0.1, 0.09, CHEST, w.rim, out=0.03, pts=((0, -1), (1, -0.2), (0.7, 0.8), (-0.7, 0.8), (-1, -0.2)))
    k.belt(w.bronze, w.rim, m='metal')
    with k.on('chest', 'metal') as p: emblem(p, w.brass, k.BD(0.33, 0.35, [(0.75, 1), (0.6, 1.02)]), 0.68, 0, 0.085, 0.07, HIPS, w.rim, out=0.03, pts=((-1, 0.6), (-0.6, -0.8), (0.6, -0.8), (1, 0.6)))
    k.tassets(w.lame, w.rim, L=0.2, m='metal')
    k.glove(w.bronze, w.bronze, w.rim, m='metal'); B = k.bracer(w.lame, w.rim, r=0.14, flare=1.2, m='metal')
    k.gem('hands', w.green_g, (0.62, -0.02, 1.107 + 0.147), (0.035, 0.028, 0.014), la(), True)
    k.leg('legs', w.under, m='metal'); k.thigh(w.lame, w.rim, m='metal'); k.knee(w.bronze, w.rim, 1.12, m='metal', slot='feet')
    k.boot(w.bronze, w.bronze, w.rim, 1.4, plates=w.bronze, m='metal')
    with k.on('feet', 'metal', True) as p: skull3(p, w.brass, w.dark, (LX, -0.165, 0.29), 0.75, ll(), eyes=w.dark)
    k.cape(w.cape)


# ═════════ Judgement: a charcoal hood over a barred mask, shoulders like great bound books with a sword laid on each, a gold tabard on a red robe ═════════
_ch, _r, _go, _wh = 0x2a2628, 0x8e1a16, 0xe09a22, 0xd8d2c8
@tier('paladin2', glow=0xffe9c8, dark=DK, hood=woven(_ch, 1, folds=3), hem=piping(0x7a5a28), gold=worn(_go, 2, 0.6, 1.2, 0.5), rim=rolled(0xf0b440), red=edged(worn(0xb8340e, 3)), robe=woven(_r, 4, folds=4), white=framed(worn(_wh, 5, 0.65, 1.1), 0x5a4a40, 0.06, 0.012),
      hems=fields(woven(_r, 6), _wh, 0xd89a30, reps=5, y=0.4, h=0.34, w=0.42), book=framed(edge_line(worn(_go, 7), 0xb03a10, ((0.35, 0.04), (0.68, 0.04))), 0xc05010, 0.08), orange=framed(worn(0xc4520e, 8), 0xf0b440, 0.09), breast=framed(worn(0x4a4248, 9), 0x9a7434, 0.05), eye_g=bright(0xfff0d8),
      tab=framed(chevrons(worn(_go, 10), (0xb86a10, 0xf6c860), n=3, w=0.09, slope=-0.7), 0xf6cc60, 0.07, 0.014), ruby=worn(0xd02a18, 11, 0.6, 1.3), under=woven(0x302a2c, 12), blade=worn(0xd8d4cc, 13), cape=cape_cloth(woven(0x6e1414, 14, folds=3), _go, mark_sun))
def judgement(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.hem, top=2.12, tip=(0, 0.16), deep=0.03, a=0.78)
    k.mantle(w.hood, w.hem, a=16)
    k.inside(w.dark, a=62, rows=((1.9, 0.9), (1.6, 1.0), (1.2, 0.86)))
    with k.on('head', 'metal') as p:  # the mask: a red bar down the face edged in gold, spread at the brow
        plaque(p, w.ruby, w.rim, [(-0.045, -0.34), (0.045, -0.34), (0.055, 0.02), (0.17, 0.19), (0.12, 0.25), (0.0, 0.16), (-0.12, 0.25), (-0.17, 0.19), (-0.055, 0.02)], (0, hy - 0.5, 1.62), (1, 0, 0), (0, 0.02, 1), HEAD, thick=0.04, rim_w=0.016)
        plaque(p, w.gold, w.rim, [(0, -0.12), (0.08, 0), (0, 0.13), (-0.08, 0)], (0, hy - 0.545, 1.98), (1, 0, 0), (0, 0.45, 1), HEAD, thick=0.03, rim_w=0.018)
    with k.on('head', 'glow') as p:
        for q in (-1, 1): plaque(p, w.eye_g, w.eye_g, [(-0.055 * q, -0.012), (0.055 * q, 0.022), (0.05 * q, 0.05), (-0.05 * q, 0.024)], (0.125 * q, hy - 0.5, 1.64), (1, 0.25 * q, 0), UP, HEAD, thick=0.012, rim_w=0.004, rim_h=0.0)
    k.lames(3, 0.19, w.orange, w.rim, sleeve=w.under, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the book: two thick boards, gold over red-orange, tipped down to the outside, spiked along the lower
        n = V(0.2, 0, 1); X = V(1, 0, -0.2)
        plaque(p, w.book, w.rim, [(-0.16, -0.22), (0.3, -0.25), (0.42, -0.12), (0.36, 0.0), (0.42, 0.12), (0.3, 0.25), (-0.16, 0.22)], Q + V(0.04, 0, 0.17), X, V(0, 1, 0), SHO, thick=0.06, rim_w=0.03)
        plaque(p, w.orange, w.rim, [(-0.12, -0.27), (0.24, -0.29), (0.5, -0.2), (0.4, -0.04), (0.5, 0.2), (0.24, 0.29), (-0.12, 0.27)], Q + V(0.04, 0, 0.07), V(1, 0, -0.3), V(0, 1, 0), SHO, thick=0.07, rim_w=0.03)
        for y in (-1, 1):  # (its covers, down the front and the back, a red medallion on each)
            plaque(p, w.gold, w.rim, [(-0.14, 0.1), (0.3, 0.06), (0.42, -0.05), (0.3, -0.12), (0.2, -0.24), (0.08, -0.14), (-0.06, -0.22), (-0.15, -0.1)], Q + V(0.03, 0.255 * y, 0.05), V(1, 0, -0.28), V(0, 0.18 * y, 1), SHO, thick=0.045, rim_w=0.024)
            plaque(p, w.ruby, w.rim, [(0.085 * math.cos(t), 0.095 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 11)[:-1]], Q + V(0.06, 0.285 * y, 0.03), V(1, 0, -0.28), V(0, 0.18 * y, 1), SHO, thick=0.03, rim_w=0.022)
        for a in (-0.13, 0.0, 0.13): great_horn(p, w.gold, Q + V(0.42, a, 0.0), (1, a, -0.25), 0.2, 0.045, SHO, sides=5, curl=(0, 0, 0.6))
        b = Q + V(-0.14, 0, 0.27); d = V(1, 0, -0.2).normalized()  # the sword along the top
        spine_tube(p, w.blade, [b + d * 0.12, b + d * 0.5, b + d * 0.62], [0.05, 0.045, 0.0], SHO, sides=4, squash=(1, 0.45)); spine_tube(p, w.gold, [b + d * 0.11 + V(0, -0.11, 0), b + d * 0.11, b + d * 0.11 + V(0, 0.11, 0)], [0.022, 0.032, 0.022], SHO, sides=6); spine_tube(p, w.gold, [b - d * 0.05, b + d * 0.1], [0.022, 0.022], SHO, sides=6); ball(p, w.gold, b - d * 0.07, (0.035, 0.035, 0.035), SHO, rings=4, sides=6)
    k.body(w.under); F = k.breast(w.breast, w.breast, w.rim, m='metal', collar=w.white); k.waist(w.breast, None, 2, m='metal'); G = k.front()
    with k.on('chest', 'metal') as p:
        for a in (-40, 40): emblem(p, w.white, G, 0.98, a, 0.055, 0.19, CHEST, w.rim, out=0.03, pts=((-1, -1), (1, -1), (1, 1), (-1, 1))); emblem(p, w.ruby, G, 1.02, a, 0.034, 0.045, CHEST, w.rim, out=0.045)
        emblem(p, w.tab, G, 1.02, 0, 0.12, 0.13, CHEST, w.rim, out=0.03, pts=((0, -1.3), (0.8, -0.1), (1, 0.8), (0.3, 0.5), (0, 1), (-0.3, 0.5), (-1, 0.8), (-0.8, -0.1)))
    k.robe(w.hood, w.robe, w.hems, bottom=0.12, gap=30, rim=w.hem, hem_h=0.16, fold=0.03)
    k.panel(w.robe, w.hem, w=30, bottom=0.14)
    for a in (-27, 27): k.panel(w.white, w.rim, w=6.5, bottom=0.2, at=a, k=1.03, m='metal', ns=2)
    k.hang(w.tab, w.rim, [(-0.13, 0), (0.13, 0), (0.15, 0.2), (0.09, 0.3), (0.0, 0.52), (-0.09, 0.3), (-0.15, 0.2)], at=(0, -0.375, 0.7), tilt=0.13, m='metal', thick=0.03, rim_w=0.024)
    B = k.belt(w.gold, w.rim, h=0.09, m='metal')
    with k.on('waist', 'metal') as p:
        for a in (-52, 52): emblem(p, w.ruby, B, 0.68, a, 0.05, 0.055, HIPS, w.rim, out=0.03)
        emblem(p, w.gold, B, 0.69, 0, 0.12, 0.08, HIPS, w.rim, out=0.045)
    k.glove(w.under, w.gold, w.rim, m='metal'); k.bracer(w.gold, w.rim, r=0.142, flare=1.3, m='metal')
    with k.on('hands', 'metal', True) as p: plaque(p, w.white, w.rim, [(-0.09, -0.04), (0.08, -0.055), (0.08, 0.055), (-0.09, 0.04)], (0.6, 0, 1.107 + 0.158), (-1, 0, 0.18), (0, 1, 0), la(), thick=0.02, rim_w=0.012)
    k.leg('legs', w.robe); k.boot(w.gold, w.gold, w.rim, 1.15, plates=w.gold, m='metal')
    k.cape(w.cape)


# ═════════ Bloodfang: a deep blood-red hood drawn to a point over a black face and red eyes, red fangs swept up off each shoulder ═════════
_bk, _bl, _bb = 0x26222a, 0x7c1216, 0xc01c18
@tier('rogue2', glow=0xff2414, dark=DK, hood=hide(_bl, 1, 0.5, 1.0), hem=embroidered(hide(0x5a0c10, 2), 0xe03020, 12), red=panel(hide(_bb, 3, 0.55, 1.1), stitch=0), fang=fade(worn(0x8e1416, 4, 0.5, 1.0), 0xf03a24, 0.75, 0.3), black=panel(hide(_bk, 5, 0.6, 1.2), 0x5a5560), plate=framed(panel(worn(0x3a3640, 6), stitch=0), 0x8e1a1c, 0.06),
      edge=piping(_bb), edged=piping(0x3a343c), under=hide(_bk, 7, 0.45, 0.9), mail=scales(0x2e2a32, 0x55505c, 9, 7), tan=panel(hide(0x8a6a50, 8), 0x3a2a22), buck=worn(0x8a8a92, 9), eye_g=bright(0xff3a20), cape=cape_cloth(woven(0x4a0c10, 10, folds=3), 0xb02020, mark_flame), strap=panel(hide(_bb, 11, 0.5, 1.0), 0x3a0808, top=True))
def bloodfang(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.hem, top=2.26, tip=(0, 0.24), deep=0.05, a=0.92, r=0.03)
    k.mantle(w.hood, w.edge, a=20, rows=((1.32, 0.94), (1.2, 1.06), (1.04, 1.24)))
    k.inside(w.dark, a=62, rows=((1.9, 0.9), (1.6, 1.0), (1.2, 0.86)))
    with k.on('head') as p:
        sheet(p, w.plate, HEAD, k.HD(0.41, 0.49, [(1.58, 0.98), (1.48, 1.04, 0.05), (1.36, 0.98, 0.04), (1.22, 0.82)], -78, 78, keel=0.05, kw=40), ns=10, rim=w.edged, top_rim=True, rim_w=0.018)
        for q in (-1, 1): great_horn(p, w.fang, (0.1 * q, hy - 0.545, 1.96), (0.3 * q, -0.1, 1), 0.2, 0.03, HEAD, curl=(0.8 * q, 0.6, 0), sides=5, n=4)
        plaque(p, w.red, w.edge, [(0, -0.13), (0.07, 0.0), (0.03, 0.12), (-0.03, 0.12), (-0.07, 0.0)], (0, hy - 0.565, 1.93), (1, 0, 0), (0, 0.35, 1), HEAD, thick=0.03, rim_w=0.014)
    with k.on('head', 'glow') as p:
        for q in (-1, 1): plaque(p, w.eye_g, w.eye_g, [(-0.05 * q, -0.02), (0.06 * q, 0.025), (0.04 * q, 0.055), (-0.05 * q, 0.015)], (0.13 * q, hy - 0.49, 1.65), (1, 0.25 * q, 0), UP, HEAD, thick=0.012, rim_w=0.004, rim_h=0.0)
    k.lames(3, 0.19, w.plate, w.edge, sleeve=w.under)
    C = k.cap(w.plate, w.edge, 0.22)
    with k.on('shoulders', 'matte', True, True) as p:  # the fangs, fanned from front to back, the middle ones longest
        for y, L, up in ((-0.16, 0.36, 0.75), (-0.07, 0.52, 1.0), (0.04, 0.62, 1.15), (0.15, 0.5, 1.0)):
            great_horn(p, w.fang, Q + V(0.1, y, 0.06), (1.0, y * 1.3, up * 0.55), L, 0.085, SHO, curl=(-0.35, 0.15, 0.95 * up), sides=6, n=6, squash=(0.42, 1.0), power=0.7)
        for y, L in ((-0.12, 0.2), (0.0, 0.24), (0.12, 0.2)): great_horn(p, w.fang, Q + V(0.17, y, -0.05), (1, y * 2, -0.1), L, 0.05, SHO, curl=(0, 0, 0.9), sides=5, n=4, squash=(0.5, 1))
        sheet(p, w.red, SHO, Sheet(Q + AX * 0.075, AX, FRONT, 0.15, 0.17, [(0.075, 0.35), (0.055, 0.75), (0.0, 1.02)], 0, 360), ns=12, rim=w.edge, rim_w=0.02, cap=0.09)
    k.body(w.under); F = k.breast(w.black, w.black, w.edged, rows=((1.19, 0.8), (1.1, 0.95), (0.97, 1.0), (0.84, 1.0), (0.74, 1.0)), keel=0.015); G = k.front()
    with k.on('chest') as p:
        sheet(p, w.plate, CHEST, k.BD(0.25, 0.245, [(1.235, 0.92), (1.14, 1.08), (1.06, 1.17)], keel=0.03, back=0.21), ns=16, rim=w.edge, rim_w=0.022)
        for q in (-1, 1):  # the crossed straps
            pts = [G.at(a, *G.row_at(z), 0.03) for a, z in ((-58 * q, 1.12), (-28 * q, 1.04), (0, 0.965), (28 * q, 0.89), (58 * q, 0.8))]; spine_tube(p, w.strap, pts, [0.036] * 5, SPINE, sides=6, squash=(0.4, 1))
        emblem(p, w.red, G, 0.965, 0, 0.055, 0.065, SPINE, w.buck, out=0.055)
        for a in (-44, 44): emblem(p, w.red, G, 1.1, a, 0.07, 0.05, CHEST, w.edge, out=0.045)
        sheet(p, w.mail, SPINE, k.BD(0.305, 0.31, [(0.84, 1.0), (0.68, 1.0)], back=0.245), ns=18, rim=w.edge, top_rim=True, rim_w=0.016)
    B = k.belt(w.black, w.edge, h=0.07)
    with k.on('chest', 'metal') as p: emblem(p, w.buck, B, 0.68, 0, 0.06, 0.05, HIPS, w.buck, out=0.03, pts=((-1, -1), (1, -1), (1, 1), (-1, 1)))
    k.tassets([w.plate, w.black, w.black], w.edge, L=0.21, k=1.0)
    k.glove(w.under, w.black, w.edged); k.bracer(w.tan, w.edge, r=0.122, flare=1.15); 
    with k.on('hands', 'matte', True) as p:
        sheet(p, w.plate, la(), k.ARM(0.585, 0.138, [(-0.05, 0.95), (0.0, 1.0), (0.06, 1.2)], 100), ns=9, rim=w.edge, rim_w=0.02, top_rim=True)
        great_horn(p, w.fang, (0.56, 0, 1.24), (-0.7, 0, 1), 0.2, 0.045, la(), curl=(-0.6, 0, 0), sides=5, n=4, squash=(0.5, 1))
        for y in (-0.05, 0.0, 0.05): great_horn(p, w.buck, (0.91, y, 1.107 + 0.105), (1, 0, 0.15), 0.12, 0.016, hand(), curl=(0, 0, -0.7), sides=5, n=3)
    k.leg('legs', w.under); k.thigh(w.black, w.edged); k.knee(w.plate, w.edge, 1.05)
    k.boot(w.under, w.black, w.edged, 1.2, cuff=w.plate, sole=w.dark, toe=w.black)
    with k.on('feet', 'matte', True) as p: plaque(p, w.red, w.edge, [(-0.05, 0.06), (0, 0.1), (0.05, 0.06), (0.03, -0.05), (0, -0.09), (-0.03, -0.05)], (LX, -0.15, 0.2), (1, 0, 0), (0, -0.05, 1), ll(), thick=0.025, rim_w=0.012)
    k.cape(w.cape)


# ═════════ Dragonstalker: a golden dragon's head for a helm and one on each shoulder, tall horns and webbed fins, violet plate lined in gold ═════════
_pu, _og, _ho = 0x5a2486, 0xd8872a, 0xe8c078
@tier('archer2', glow=0xff3a14, plate=framed(edged(worn(_pu, 1)), 0xe09a34, 0.055, 0.012), gold=scales(_og, 0xf6c870, 7, 6), goldp=worn(_og, 2, 0.6, 1.2), rim=rolled(0xe8a040), horn=fade(worn(0xc87024, 12, 0.6, 1.2), 0xf0d49a, 0.45, 0.35), mail=scales(0x3a2f3c, 0x6e5a64, 11, 9), fin=chevrons(woven(0x8a5ab8, 3), (0xe0a050,), n=6, w=0.06, slope=1.6, reps=1), jaw=scales(0xb0641c, 0xe0a050, 7, 5), tooth=bone(), mouth=flat(0x5a1410), eye_g=bright(0xff4a1c), dark=DK, under=hide(0x2a2430, 4), red=worn(0xc03a1c, 5), cape=cape_cloth(woven(0x431a66, 6, folds=3), 0xe09a34, mark_flame), glove=hide(0x4a5068, 7), belt=embroidered(hide(0x3a2230, 8), 0xe0a040, 9))
def dragonstalker(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.sides(p, w.plate, a=70, rim=w.rim); sheet(p, w.gold, HEAD, k.HD(0.43, 0.46, [(2.08, 0.4), (2.0, 0.72), (1.9, 0.92), (1.76, 1.0)], 0, 360), ns=18, cap=2.13, rim=w.rim, rim_w=0.03)
        for q in (-1, 1): plaque(p, w.goldp, w.rim, [(-0.09, 0.2), (0.09, 0.2), (0.07, -0.02), (0.0, -0.28), (-0.07, -0.05)], (0.375 * q, hy - 0.26, 1.56), (0.65 * -q, -0.75, 0), (0, 0, 1), HEAD, thick=0.03, rim_w=0.018)
        for i in range(5): great_horn(p, w.horn, (0, hy - 0.22 + 0.13 * i, 2.1 - 0.02 * abs(i - 1)), (0, 0.45, 1), 0.3 - 0.03 * abs(i - 1), 0.04, HEAD, curl=(0, 0.5, 0), sides=5, n=4, squash=(0.5, 1))
    beast(k, 'head', (0, hy - 0.27, 1.99), (0, -1, -0.28), UP, 1.25, w.gold, None, w.eye_g, w.tooth, None, HEAD, snout=0.85, open_=0, mirror=False, stand=False, teeth=3, brow=w.goldp,
          horns=(((0.55, 1.0, 0.1), 0.62, 0.065, (0.1, 0.7, -0.25), w.horn), ((1.0, 0.5, 0.35), 0.34, 0.045, (0.2, 0.9, 0), w.horn)))
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.mail, m='metal'); k.cap(w.plate, w.rim, 0.225, m='metal')
    beast(k, 'shoulders', Q + V(0.05, -0.05, 0.17), (0.6, -1, 0.22), (-0.1, 0, 1), 1.25, w.gold, w.jaw, w.eye_g, w.tooth, w.mouth, SHO, snout=0.95, open_=0.75, brow=w.goldp,
          horns=(((0.45, 1.0, 0.45), 0.62, 0.06, (-0.1, 0.9, -0.35), w.horn), ((1.1, 0.5, 0.4), 0.42, 0.045, (0.0, 1.0, -0.1), w.horn), ((0.9, -0.2, 0.7), 0.24, 0.035, (0, 0.6, 0), w.horn)))
    with k.on('shoulders', 'matte', True, True) as p:  # webbed fins fanned behind each head
        for a, L in ((82, 0.44), (52, 0.42), (22, 0.38), (-8, 0.3)):
            d = V(math.cos(math.radians(a)), 0.28, math.sin(math.radians(a))).normalized(); s = V(0, -1, 0).cross(d) * -1
            plaque(p, w.fin, w.rim, [(0.0, -0.05), (0.55 * L, -0.13), (0.8 * L, -0.05), (L, 0.0), (0.82 * L, 0.06), (0.6 * L, 0.14), (0.0, 0.05)], Q + V(0, 0.14, 0.02), d, s, SHO, thick=0.02, rim_w=0.016, rim_h=0.008)
    k.body(w.mail); F = k.breast(w.plate, w.plate, w.rim, rows=((1.2, 0.8), (1.12, 0.97), (1.02, 1.06), (0.92, 1.03)), m='metal', collar=w.plate); G = k.front()
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): emblem(p, w.goldp, G, 0.93, 34 * q, 0.13, 0.12, CHEST, w.rim, out=0.035, pts=((-0.2 * q, 0.2), (1 * q, 1), (0.6 * q, -0.1), (0.1 * q, -1), (-0.7 * q, -0.2)))
        emblem(p, w.red, G, 1.05, 0, 0.05, 0.07, CHEST, w.rim, out=0.05); sheet(p, w.plate, SPINE, k.BD(0.3, 0.31, [(0.8, 1.0), (0.7, 1.02)], back=0.245), ns=18, rim=w.rim, top_rim=True, rim_w=0.016)
    B = k.belt(w.belt, w.rim, h=0.075, m='metal')
    with k.on('chest', 'metal') as p: emblem(p, w.goldp, B, 0.67, 0, 0.09, 0.1, HIPS, w.rim, out=0.03, pts=((0, -1.1), (0.6, -0.2), (1, 0.8), (0.3, 0.4), (-0.3, 0.4), (-1, 0.8), (-0.6, -0.2)))
    k.tassets(w.plate, w.rim, seg=((14, 56), (60, 112), (116, 168)), L=0.24, m='metal')
    k.glove(w.glove, w.plate, w.rim, m='metal'); C = k.bracer(w.plate, w.rim, r=0.132, flare=1.35, m='metal')
    with k.on('hands', 'metal', True) as p: jags(p, w.goldp, C, 0.09, [(-40, 0.1), (0, 0.17), (40, 0.1)], 0.1, 0.1, la(), d=(-1, 0.4), t=0.03)
    k.leg('legs', w.mail); k.thigh(w.plate, w.rim, m='metal'); N = k.knee(w.plate, w.rim, 1.15, m='metal', slot='feet')
    k.boot(w.plate, w.plate, w.rim, 1.45, plates=w.plate, m='metal')
    with k.on('feet', 'metal', True) as p:
        jags(p, w.goldp, N, 0.35, [(-50, 0.08), (0, 0.13), (50, 0.08)], 0.1, 0.1, ll(), d=(1, 0.4), t=0.03); diamond(p, w.red, w.rim, (LX, -0.17, 0.29), (0, -1, 0.1), UP, 0.032, 0.045, ll())
    k.cape(w.cape)


# ═════════ Stormrage: a golden cowl between great antlers, bark shoulders hung with claws, a robe of leaves with the crescent moon at the waist ═════════
_ba, _gd, _gr = 0x6a4526, 0xd89a26, 0x2c7428
@tier('druid2', glow=0xffd23c, cowl=framed(woven(0xc8851c, 1, folds=3), 0xf0b83a, 0.05), hem=piping(0xf4c448), antler=rock(0x74583e, None, 2, 1.2), bark=edge_line(rock(0x6e4a2a, None, 3), 0xc8902c, ((0.12, 0.04),)), barkp=framed(hide(0x7a4c26, 4), 0xd89a26, 0.05, 0.012), claw=fade(bone(0xd8d0c0, 5), 0xf6f2e8, 0.7), gold=worn(_gd, 6, 0.6, 1.25), rim=rolled(0xe8b03a), leaf=leaves(_gr, 0x9ad048, 4, 5), fur=pelt(0xe8e6e0, 7), under=leaves(0x23581f, 0x6aa038, 5, 6), brown=framed(scrolls(hide(0x5e3a22, 8), 0xe0a834, reps=1), 0xe0a834, 0.06), hemb=framed(woven(0x24505a, 9), 0xd89a26, 0.1), glove=hide(0x7a5232, 10), dark=DK, moon_g=bright(0xffd860), stone=worn(0xb8bcc8, 11), breast=chevrons(leaves(0x3e8a2a, 0xb8e050, 3, 3), (_gd, _gd), n=2, w=0.1, slope=0.9), cape=cape_cloth(leaves(0x2a5a26, 0x6a9a38, 4, 6), _gd, mark_leaf))
def stormrage(k, w):
    hx, hy = k.hc
    k.hood(w.cowl, w.hem, top=2.12, tip=(0, 0.1), a=0.95, r=0.03); k.mantle(w.cowl, w.hem, a=18)
    with k.on('head', 'matte', True) as p:  # the antlers: a broad trunk out and up, forked into thick blunt boughs
        pts = great_horn(p, w.antler, (0.26, hy - 0.02, 1.98), (0.75, 0.05, 1), 0.66, 0.1, HEAD, curl=(0.15, 0.1, 0.4), sides=8, n=6, squash=(1.25, 0.75), power=0.45)
        for i, d, L, r in ((2, (-0.35, -0.2, 1), 0.38, 0.075), (3, (1, -0.15, 0.55), 0.3, 0.07), (4, (-0.1, 0.35, 1), 0.3, 0.06), (1, (1, -0.4, 0.3), 0.18, 0.05)): great_horn(p, w.antler, pts[i], d, L, r, HEAD, curl=(0.1, 0, 0.5), sides=7, n=4, squash=(1.2, 0.75), power=0.5)
        spine_tube(p, w.rim, [V(0.23, hy - 0.02, 1.95), V(0.29, hy - 0.02, 2.03)], [0.13, 0.12], HEAD, sides=9)
    with k.on('head', 'metal') as p: plaque(p, w.gold, w.rim, [(0, -0.12), (0.075, 0.02), (0, 0.16), (-0.075, 0.02)], (0, hy - 0.52, 1.93), (1, 0, 0), (0, 0.4, 1), HEAD, thick=0.035, rim_w=0.018)
    k.lames(3, 0.2, w.barkp, w.rim, sleeve=w.under); k.cap(w.bark, w.rim, 0.25, deep=0.3)
    with k.on('shoulders', 'matte', True, True) as p:
        sheet(p, w.bark, SHO, Sheet(Q + AX * 0.08, AX, FRONT, 0.19, 0.21, [(0.11, 0.3), (0.08, 0.7), (0.0, 1.05)], 0, 360), ns=11, rim=w.bark, rim_w=0.03, rim_h=0.02, cap=0.13)
        for a, L in ((-70, 0.24), (-30, 0.3), (8, 0.34), (46, 0.3), (82, 0.26), (122, 0.2)):  # claws hooked down off its edge
            t = math.radians(a); d = V(math.cos(t), math.sin(t), 0.12); great_horn(p, w.claw, Q + V(0.17 * math.cos(t) + 0.02, 0.2 * math.sin(t), 0.0), d, L, 0.052, SHO, curl=(0, 0, -1.3), sides=6, n=5)
        for y, L in ((-0.08, 0.2), (0.06, 0.26)): great_horn(p, w.antler, Q + V(0.02, y, 0.14), (0.35, y, 1), L, 0.045, SHO, curl=(0.6, 0, 0), sides=6, n=4)
    k.gem('shoulders', w.moon_g, Q + V(-0.02, -0.265, 0.04), (0.075, 0.03, 0.075), SHO, True, True, m='metal')
    with k.on('shoulders', 'metal', True, True) as p: tube(p, w.rim, [Q + V(-0.02 + 0.09 * math.cos(t), -0.265, 0.04 + 0.09 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 13)], [0.018] * 13, SHO, sides=5)
    k.body(w.under); F = k.breast(w.breast, w.barkp, w.rim, rows=((1.19, 0.8), (1.1, 0.95), (0.97, 1.0), (0.84, 0.99), (0.74, 0.99)), keel=0.015); G = k.front()
    with k.on('chest', 'metal') as p:
        for a in (-52, 52): emblem(p, w.barkp, G, 0.94, a, 0.075, 0.2, SPINE, w.rim, out=0.02, pts=((-0.6, -1), (0.6, -1), (1, 0.3), (0, 1), (-1, 0.3)))
        plaque(p, w.gold, w.rim, [(-0.17, 0.06), (0, -0.03), (0.17, 0.06), (0.07, -0.06), (0, -0.15), (-0.07, -0.06)], G.at(0, *G.row_at(1.14), 0.02), (1, 0, 0), (0, 0.4, 1), CHEST, thick=0.03, rim_w=0.016)
    k.robe(w.leaf, None, w.hemb, bottom=0.12, flare=(0.41, 0.39), hem_h=0.17, fold=0.035)
    k.panel(w.brown, w.rim, w=22, bottom=0.12, k=1.02)
    for a in (-42, 42): k.panel(w.barkp, w.rim, w=12, bottom=0.42, at=a, k=1.04, ns=3)
    with k.on('chest', 'metal') as p: diamond(p, w.stone, w.rim, (0, -0.425, 0.3), (0, -1, 0.15), UP, 0.05, 0.08, HIPS)
    with k.on('chest') as p:
        for z, r in ((0.735, 0.3), (0.7, 0.312)): tuft_ring(p, w.fur, (0, -0.02, z), UP, FRONT, r + 0.015, r, 0.075, 34, HIPS, flare=0.7, seed=int(z * 100))
    k.belt(w.fur, w.fur, h=0.07)
    with k.on('chest', 'metal') as p:  # the crescent moon
        t = np.linspace(math.radians(200), math.radians(340), 9); o = [(0.135 * math.cos(a), 0.135 * math.sin(a) + 0.05) for a in t]; i = [(0.1 * math.cos(a), 0.085 * math.sin(a) + 0.055) for a in t[::-1]]
        plaque(p, w.gold, w.rim, [(-0.13, 0.09)] + o + [(0.13, 0.09)] + i, (0, -0.37, 0.69), (1, 0, 0), UP, HIPS, thick=0.045, rim_w=0.008)
    k.glove(w.glove, w.barkp, w.rim); C = k.bracer(w.bark, w.rim, r=0.142, flare=1.2)
    with k.on('hands', 'matte', True) as p:
        tuft_ring(p, w.fur, (0.47, 0, 1.107), (-1, 0, 0), UP, 0.135, 0.135, 0.09, 18, la(), flare=0.7); jags(p, w.bark, C, -0.08, [(-60, 0.1), (-20, 0.14), (20, 0.12), (60, 0.1)], 0.1, 0.09, la(), d=(1, 0.2), t=0.03)
    k.leg('legs', w.under); k.boot(w.glove, w.barkp, w.rim, 1.15, sole=w.dark, toe=w.gold, tip=0.02)
    k.cape(w.cape)


# ═════════ Netherwind: violet cloth running with blue light, a crown of two tall horns with a guard down each cheek, a star of violet light over each shoulder ═════════
_nv, _nb = 0x5a2a86, 0x3aa8f4
@tier('mage2', glow=0xc890ff, robe=flow(woven(_nv, 1, folds=3), 0x2a6af0, n=4, seed=4, w=0.07, cu=4, cv=3), panel=flow(woven(0x6a3a96, 2, folds=2), _nb, n=5, seed=9, w=0.09, cu=3, cv=3), front=loops(woven(0x4a2478, 3, folds=2), 0x58d0ff, n=2), grey=flow(woven(0x8a78a8, 4, folds=4), 0x4a5ae0, n=3, seed=12, w=0.05), hem=embroidered(woven(0x3a1a66, 5), 0x4ab8ff, 6), blue=worn(0x3e8ee0, 6, 0.55, 1.3), pale=worn(0x8ad8ff, 7, 0.6, 1.2), edge=rolled(0x3aa0f0), plate=flow(worn(0x5a2f8e, 8), 0x4ac0ff, n=4, seed=6, w=0.08, cu=3, cv=2), dark=DK, dk=woven(0x2e1650, 9), orb_g=bright(0xd8a8ff), core_g=bright(0xffe8ff), pink=worn(0xff9ac8, 10, 0.7, 1.3), cape=cape_cloth(woven(0x42206c, 11, folds=3), 0x4ab8ff, mark_star))
def netherwind(k, w):
    hx, hy = k.hc
    B = k.band(w.plate, w.edge, z=1.8, h=0.06)
    with k.on('head', 'metal') as p:
        for q in (-1, 1):
            plaque(p, w.blue, w.edge, [(-0.1, -0.04), (0.11, -0.04), (0.1, 0.2), (0.04, 0.42), (0.055, 0.72), (-0.05, 0.46), (-0.13, 0.2)], (0.2 * q, hy - 0.36, 1.85), (0.75 * q, 0.6, 0), (0.12 * q, 0.02, 1), HEAD, thick=0.05, rim_w=0.03, back=w.plate)  # the horns
            plaque(p, w.plate, w.edge, [(-0.06, 0.08), (0.06, 0.08), (0.075, -0.1), (0.03, -0.3), (-0.015, -0.46), (-0.05, -0.28), (-0.035, -0.1)], (0.36 * q, hy - 0.29, 1.74), (0.6 * -q, -0.8, 0), UP, HEAD, thick=0.035, rim_w=0.018)  # the cheek guards
            plaque(p, w.blue, w.edge, [(0.0, -0.08), (0.26, 0.1), (0.42, 0.34), (0.2, 0.22), (0.0, 0.12)], (0.38 * q, hy + 0.0, 1.84), (0.55 * q, 0.8, 0), UP, HEAD, thick=0.035, rim_w=0.02)  # and a fin swept back
        plaque(p, w.blue, w.edge, [(0, -0.17), (0.075, 0.0), (0.05, 0.14), (-0.05, 0.14), (-0.075, 0.0)], (0, hy - 0.475, 1.82), (1, 0, 0), (0, 0.12, 1), HEAD, thick=0.035, rim_w=0.018)
        ball(p, w.pink, (0, hy - 0.5, 1.86), (0.05, 0.03, 0.055), HEAD, rings=5, sides=8)
    k.lames(2, 0.19, w.plate, w.edge, sleeve=w.robe)
    with k.on('shoulders', 'metal', True, True) as p:  # three broad sheets, each wider than the one over it, drawn out to points
        for i, (x0, W, z, d) in enumerate(((-0.08, 0.46, -0.02, 0.27), (-0.1, 0.36, 0.06, 0.235), (-0.11, 0.25, 0.13, 0.19))):
            plaque(p, w.plate, w.edge, [(x0, -d), (W * 0.62, -d * 1.08), (W, -d * 0.62), (W * 0.86, 0), (W, d * 0.62), (W * 0.62, d * 1.08), (x0, d)], Q + V(0, 0, z), V(1, 0, -0.38), V(0, 1, 0), SHO, thick=0.055, rim_w=0.03, warp=lambda x, y: -0.9 * y * y)
        for y in (-0.12, 0.0, 0.12): ball(p, w.pale, Q + V(0.3, y * 1.2, -0.09), (0.028, 0.028, 0.028), SHO, rings=4, sides=6)
    k.gem('shoulders', w.orb_g, Q + V(0.1, 0, 0.42), (0.1, 0.1, 0.1), SHO, True, True, rings=7, sides=12)
    with k.on('shoulders', 'glow', True, True) as p:
        for i in range(4): a = math.pi * i / 2 + 0.4; great_horn(p, w.core_g, Q + V(0.1 + 0.07 * math.cos(a), 0, 0.42 + 0.07 * math.sin(a)), (math.cos(a), 0, math.sin(a)), 0.075, 0.03, SHO, sides=4, n=2)
    k.body(w.dk, pouch=w.plate); F = k.breast(w.panel, w.robe, w.edge, rows=((1.18, 0.78), (1.08, 0.9), (0.96, 0.97), (0.84, 0.98), (0.72, 0.99)), keel=0.01); G = k.front()
    with k.on('chest', 'metal') as p:
        emblem(p, w.blue, G, 0.96, 0, 0.12, 0.15, CHEST, w.edge, out=0.022, pts=((0, -1.1), (0.45, -0.3), (1, 0.75), (0.35, 0.45), (0, 0.9), (-0.35, 0.45), (-1, 0.75), (-0.45, -0.3))); emblem(p, w.pale, G, 0.94, 0, 0.03, 0.07, CHEST, w.edge, out=0.045)
        sheet(p, w.plate, CHEST, k.BD(0.235, 0.225, [(1.3, 1.1), (1.24, 1.0), (1.17, 1.08)], 40, 320), ns=14, rim=w.edge, top_rim=True, rim_w=0.018)
    k.robe(w.robe, w.grey, w.hem, bottom=0.12, flare=(0.41, 0.39), gap=26, rim=w.edge); k.panel(w.front, w.edge, w=20, bottom=0.14)
    B = k.belt(w.hem, w.edge, h=0.085, m='metal')
    with k.on('chest', 'metal') as p: emblem(p, w.blue, B, 0.68, 0, 0.07, 0.075, HIPS, w.edge, out=0.03, pts=[(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 9)[:-1]]); ball(p, w.pale, (0, -0.415, 0.68), (0.032, 0.02, 0.036), HIPS, rings=4, sides=8)
    k.glove(w.dk, w.plate, w.edge); k.sleeve(w.robe, w.dk, w.hem, wide=0.215, drop=0.08); k.bracer(w.plate, w.edge, x=0.52, r=0.135, w=0.05, flare=1.12, m='metal')
    k.leg('legs', w.dk); k.boot(w.dk, None, w.edge, sole=w.dark, toe=w.robe, tip=0.05)
    k.cape(w.cape)


# ═════════ Transcendence: a gilded halo with light streaming up from it, cream wings curling beside the head, teal runes down the robe ═════════
_cr, _bz, _te = 0xe8d090, 0xa87434, 0x2a8a92
@tier('priest2', glow=0xa8f4ff, cream=worn(_cr, 1, 0.6, 1.12, 0.5), wing=fade(chevrons(worn(_cr, 2, 0.6, 1.1, 0.4), (0xb08038,), n=3, w=0.05, slope=0.9), 0xb8843a, 0.92, 0.1), rim=rolled(0xc8923c), bronze=worn(_bz, 3), teal=flow(woven(0x1f6a78, 4, folds=3), 0x6adcf0, n=3, seed=8, w=0.07), front=framed(loops(woven(0x155058, 5, folds=2), 0x5af0ff, n=2), 0xc8bcb0, 0.08), side=blocks(0x8a4a2a, 0xd8c49a, 2, 5), hem=embroidered(woven(0x1a4a54, 6), 0xd8c090, 8), quilt=lattice(worn(_cr, 7), 0x2a3a3c, None, nx=4, ny=3, w=0.05), breast=framed(chevrons(worn(_cr, 8), (_bz, 0x3a8a98)), 0xb8843a, 0.06), glove=hide(0x3a3a3e, 9), blue=worn(0x4ab0d8, 10, 0.5, 1.4), steel=worn(0xb8c4cc, 11), ray_g=bright(0xd8fbff), dark=DK, under=woven(0x2a3e44, 12), cape=cape_cloth(woven(0x1f5a66, 13, folds=3), 0xd8b060, mark_sun))
def transcendence(k, w):
    hx, hy = k.hc
    k.band(w.bronze, w.rim, z=1.8, h=0.04)
    with k.on('head', 'metal') as p:  # the halo: a crescent fan standing behind the crown, points rising from it
        for i in range(7):
            a = math.radians(-66 + 22 * i); d = V(math.sin(a), 0.0, math.cos(a)); L = 0.36 - 0.03 * abs(i - 3)
            plaque(p, w.cream if i % 2 == 0 else w.blue, w.rim, [(-0.055, 0), (0.055, 0), (0.085, 0.55 * L), (0.0, L), (-0.085, 0.55 * L)], V(0, hy + 0.3, 1.86) + d * 0.3, V(math.cos(a), 0, -math.sin(a)), d + V(0, -0.12, 0), HEAD, thick=0.035, rim_w=0.018)
        tube(p, w.rim, [(0.34 * math.sin(t), hy + 0.29, 1.86 + 0.34 * math.cos(t)) for t in np.linspace(-1.5, 1.5, 13)], [0.02] + [0.034] * 11 + [0.02], HEAD, sides=7)
        for q in (-1, 1): great_horn(p, w.wing, (0.36 * q, hy + 0.2, 1.9), (1 * q, 0, 0.7), 0.42, 0.055, HEAD, curl=(-0.7 * q, -0.2, 0.9), sides=7, n=6, squash=(1.3, 0.6))
    with k.on('head', 'glow') as p:  # the light
        for x, y, L in ((-0.2, 0.18, 0.5), (-0.1, 0.05, 0.72), (0.0, 0.2, 0.85), (0.11, 0.06, 0.68), (0.21, 0.18, 0.54), (-0.03, -0.1, 0.5), (0.06, 0.28, 0.6)): spine_tube(p, w.ray_g, [(x, hy + y, 2.12), (x * 1.05, hy + y, 2.12 + L * 0.4), (x * 1.1, hy + y, 2.12 + L)], [0.006, 0.017, 0.0], HEAD, sides=4)
        ball(p, w.ray_g, (0, hy - 0.47, 1.81), (0.045, 0.025, 0.055), HEAD, rings=5, sides=8)
    k.lames(3, 0.185, w.breast, w.rim, sleeve=w.quilt); k.cap(w.breast, w.rim, 0.21, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for (x, y, d, L, W, cu) in ((0.0, 0.05, (0.35, 0.1, 1), 0.78, 0.13, (-0.5, 0, 0.3)), (0.1, -0.02, (0.8, 0, 0.8), 0.52, 0.1, (-0.2, 0, 0.7))): great_horn(p, w.wing, Q + V(x, y, 0.05), d, L, W, SHO, curl=cu, sides=8, n=7, squash=(1.35, 0.5), power=0.55, bands=((0.1, w.rim, 1.18, 0.07),))
        for a, L in ((20, 0.3), (-8, 0.34), (-36, 0.28)): d = V(math.cos(math.radians(a)), 0.0, math.sin(math.radians(a))); blade_geo(p, w.steel, Q + V(0.12, 0.02, -0.02), d, V(0, 1, 0).cross(d), L, 0.12, t=0.03, bend=V(0, 0, -0.12), bones=SHO)
    k.gem('shoulders', w.blue, Q + V(0.05, -0.21, 0.07), (0.06, 0.045, 0.06), SHO, True, True, m='metal')
    with k.on('shoulders', 'metal', True, True) as p: tube(p, w.rim, [Q + V(0.05 + 0.07 * math.cos(t), -0.215, 0.07 + 0.07 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 11)], [0.016] * 11, SHO, sides=5)
    k.body(w.under, pouch=w.bronze); F = k.breast(w.breast, w.quilt, w.rim, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.99)), m='metal', collar=w.bronze); G = k.front()
    with k.on('chest', 'metal') as p:
        emblem(p, w.bronze, G, 0.97, 0, 0.09, 0.17, CHEST, w.rim, out=0.025, pts=((0, -1), (0.6, -0.4), (0.5, 0.2), (1, 0.8), (0, 0.55), (-1, 0.8), (-0.5, 0.2), (-0.6, -0.4)))
        for z, a, s in ((1.07, -36, 0.04), (1.07, 36, 0.04), (0.98, 0, 0.045)): emblem(p, w.blue, G, z, a, s, s * 1.2, CHEST, w.rim, out=0.045)
        sheet(p, w.quilt, SPINE, k.BD(0.3, 0.308, [(0.86, 0.99), (0.7, 1.0)], back=0.245), ns=18, rim=w.rim, top_rim=True, rim_w=0.016)
    k.robe(w.teal, None, w.hem, bottom=0.12, flare=(0.41, 0.39), hem_h=0.13, fold=0.03)
    k.panel(w.front, w.rim, w=24, bottom=0.12, k=1.01)
    for a in (-60, 60): k.panel(w.side, w.rim, w=26, bottom=0.17, top=0.5, at=a, k=1.02, ns=5)
    B = k.belt(w.bronze, w.rim, h=0.09, m='metal')
    with k.on('waist', 'metal') as p:
        emblem(p, w.cream, B, 0.68, 0, 0.12, 0.085, HIPS, w.rim, out=0.035, pts=((0, -1.2), (0.6, -0.6), (1.1, 0.5), (0.4, 0.5), (0, 0.9), (-0.4, 0.5), (-1.1, 0.5), (-0.6, -0.6))); ball(p, w.blue, (0, -0.415, 0.675), (0.036, 0.022, 0.045), HIPS, rings=5, sides=8)
    k.glove(w.glove, w.glove, w.rim); k.sleeve(w.quilt, w.under, w.hem, wide=0.18, drop=0.05); k.bracer(w.teal, w.rim, x=0.53, r=0.13, w=0.055, flare=1.15)
    k.leg('legs', w.under); k.boot(w.bronze, None, w.rim, sole=w.dark, toe=w.bronze, tip=0.04)
    k.cape(w.cape)


# ═════════ Nemesis: a horned skull for a mask, serpents' heads for shoulders with green fire in their jaws, dark green robes veined with light ═════════
_ng, _nl, _np = 0x123c1c, 0x8ae02a, 0x5a2a88
@tier('warlock2', glow=0x7dff28, robe=woven(_ng, 1, folds=4), vein=flow(woven(_ng, 2, folds=3), _nl, n=3, seed=15, w=0.05, cu=4, cv=3), front=chevrons(woven(0x0e3218, 3, folds=2), (_nl, 0x4a8a24), n=6, w=0.05, slope=0.35, lo=0.08, hi=0.95), violet=framed(woven(_np, 4, folds=3), 0x8a7090, 0.05), sleeve=chevrons(woven(_np, 5, folds=3), (0x3a1a5a, 0x7a48ac), n=5, w=0.1, slope=0.2), hem=embroidered(woven(0x5a4458, 6), 0x9a849a, 9), edge=piping(0x8a7488), skull=bone(0xcfd0a8, 7), horn=ringed(0xb8ac98, 0x4a4238, 14), snake=rock(0x8e9a7c, None, 8), jaw=rock(0x5e6e50, None, 9), tooth=bone(0xe8e8d0), mouth=flat(0x1a2a12), eye_g=bright(0x9aff3a), orb_g=bright(0xb8ff60), dark=DK, plate=framed(worn(0x5c2c8c, 10), 0x9a94a0, 0.07), belt=edged(worn(0x6a4e6a, 11)), scarf=woven(0x0f3a1c, 12, folds=2), cape=cape_cloth(woven(0x1a3a1e, 13, folds=3), _nl, mark_skull))
def nemesis(k, w):
    hx, hy = k.hc
    k.hood(w.scarf, w.edge, top=2.04, tip=(0, 0.14), a=1.1); k.mantle(w.scarf, w.edge, a=14)
    with k.on('head') as p:  # the lower face wrapped, and the skull over the rest: a brow, sockets, a nose, long cheeks with a tusk each
        sheet(p, w.scarf, HEAD, k.HD(0.405, 0.475, [(1.5, 1.0, 0.02), (1.38, 0.99, 0.03), (1.24, 0.84)], -96, 96, keel=0.03), ns=10, rim=w.edge, top_rim=True, rim_w=0.016)
        sheet(p, w.dark, HEAD, k.HD(0.41, 0.475, [(1.78, 1.0), (1.56, 1.0)], -60, 60), ns=8, thick=0.004)
        sheet(p, w.skull, HEAD, k.HD(0.43, 0.5, [(2.14, 0.4), (2.06, 0.78), (1.95, 1.0), (1.84, 1.08, 0.03), (1.76, 1.08, 0.05)], -98, 98, keel=0.03), ns=14, cap=2.17, rim=w.skull, rim_w=0.03, rim_h=0.02)
        plaque(p, w.skull, w.skull, [(-0.04, 0.16), (0.04, 0.16), (0.075, -0.06), (0.03, -0.1), (0, -0.06), (-0.03, -0.1), (-0.075, -0.06)], (0, hy - 0.525, 1.64), (1, 0, 0), (0, -0.1, 1), HEAD, thick=0.05, rim_w=0.012)
        for q in (-1, 1):
            plaque(p, w.skull, w.skull, [(-0.12, 0.02), (0.05, 0.11), (0.17, 0.24), (0.2, 0.0), (0.12, -0.2), (0.05, -0.38), (0.0, -0.16)] if q > 0 else [(0.12, 0.02), (-0.05, 0.11), (-0.17, 0.24), (-0.2, 0.0), (-0.12, -0.2), (-0.05, -0.38), (0.0, -0.16)], (0.23 * q, hy - 0.455, 1.55), (1, 0.7 * q, 0), UP, HEAD, thick=0.05, rim_w=0.016)
            great_horn(p, w.horn, (0.3 * q, hy - 0.12, 1.97), (1 * q, -0.1, 0.5), 0.95, 0.088, HEAD, curl=(-1.05 * q, 0.05, 1.25), sides=9, n=9, power=0.7)
    with k.on('head', 'glow') as p:
        for q in (-1, 1): ball(p, w.eye_g, (0.13 * q, hy - 0.475, 1.68), (0.06, 0.02, 0.035), HEAD, rings=4, sides=8)
    k.lames(3, 0.2, w.plate, w.edge, sleeve=w.sleeve)
    with k.on('shoulders', 'matte', True, True) as p:  # violet plates in points under the head
        for a, L in ((-35, 0.34), (0, 0.36), (35, 0.34)):
            t = math.radians(a); d = V(math.cos(t) * 0.55, math.sin(t), -0.85); plaque(p, w.plate, w.edge, [(-0.13, -0.02), (0.13, -0.02), (0.15, 0.6 * L), (0.0, L), (-0.15, 0.6 * L)], Q + V(0.05, math.sin(t) * 0.12, 0.05), V(-math.sin(t), math.cos(t), 0), d, SHO, thick=0.03, rim_w=0.024)
    X = beast(k, 'shoulders', Q + V(0.0, 0.0, 0.17), (0.9, -0.75, 0.3), (-0.2, 0.1, 1), 1.45, w.snake, w.jaw, w.eye_g, w.tooth, w.mouth, SHO, snout=0.95, open_=1.0, teeth=3, width=1.05)
    k.gem('shoulders', w.orb_g, X(0, 0.24, -0.07), (0.085, 0.085, 0.085), SHO, True, True, rings=6, sides=10)
    k.body(w.robe, pouch=w.belt); F = k.breast(w.vein, w.robe, w.edge, rows=((1.18, 0.78), (1.08, 0.9), (0.96, 0.98), (0.84, 0.99), (0.72, 0.99)), keel=0.01); G = k.front()
    with k.on('chest') as p:
        sheet(p, w.front, SPINE, k.BD(0.3, 0.325, [(1.2, 0.76), (1.08, 0.9), (0.95, 0.99), (0.72, 1.0)], -19, 19), ns=5, thick=0.014, rim=w.edge, rim_w=0.016)
        sheet(p, w.violet, CHEST, k.BD(0.255, 0.25, [(1.27, 0.96), (1.2, 0.98), (1.12, 1.1)], 26, 334), ns=14, rim=w.edge, top_rim=True, rim_w=0.018)
    k.robe(w.vein, w.robe, w.hem, bottom=0.12, flare=(0.41, 0.39), gap=22, rim=w.edge, hem_h=0.12)
    k.panel(w.front, w.edge, w=19, bottom=0.15)
    for a in (-46, 46): k.panel(w.violet, w.edge, w=9, bottom=0.14, at=a, k=1.02, ns=2)
    B = k.belt(w.belt, w.edge, h=0.085)
    with k.on('chest') as p: skull3(p, w.skull, w.dark, (0, -0.395, 0.695), 0.85, HIPS, eyes=w.eye_g); skull3(p, w.skull, w.dark, (0, -0.435, 0.3), 0.95, HIPS, n=(0, -1, 0.15), eyes=w.eye_g)
    k.glove(w.dark, w.sleeve, w.edge); k.bracer(w.vein, w.edge, x=0.55, r=0.14, w=0.07, flare=1.18); k.bracer(w.sleeve, w.edge, x=0.68, r=0.125, w=0.05, flare=1.0)
    k.leg('legs', w.robe); k.boot(w.violet, None, w.edge, sole=w.dark, toe=w.violet, tip=0.07)
    k.cape(w.cape)


# ═════════ The Ten Storms: a silver crest-helm, a silver wolf's head on each shoulder, a violet kilt of blue lozenges hung with chain and edged in fur ═════════
_si, _tv, _tb = 0xb4b6d2, 0x4a2f96, 0x66b8f4
@tier('shaman2', glow=0x8adcff, silver=worn(_si, 1, 0.5, 1.2), wolf=pelt(0xa8a8c8, 2), rim=rolled(0xc8cae0), violet=framed(edged(worn(_tv, 3)), 0xa8a8cc, 0.06), kilt=fields(woven(_tv, 4, folds=6), _tb, 0x2c2a6a, reps=3, y=0.62, h=0.13, w=0.13), hem=edge_line(fields(woven(0x3e2a86, 5), _tb, 0xd0d8f0, reps=2, y=0.5, h=0.3, w=0.2), _tb, ((0.9, 0.05), (0.1, 0.05))), brown=panel(hide(0x6a3e22, 6), 0xc8a070), tan=framed(hide(0x9a6a40, 7), 0x5a3218, 0.07), fur=pelt(0xa87848, 8), tooth=bone(), mouth=flat(0x3a2a4a), eye_g=bright(0xb8f0ff), dark=DK, link=worn(0x8a8ca4, 9), under=woven(0x35246e, 10), blue=worn(_tb, 11, 0.6, 1.35), cape=cape_cloth(woven(0x37257a, 12, folds=3), _tb, mark_diamonds), edge=piping(0x7a4a28))
def tenstorms(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.sides(p, w.violet, a=72, rim=w.rim, rows=((1.9, 0.98), (1.7, 1.03), (1.5, 1.04), (1.36, 1.08)))
        k.skullcap(p, w.silver, top=2.13, low=1.84)
        B = k.HD(0.435, 0.485, [(1.93, 0.95), (1.85, 1.03, 0.02), (1.76, 1.03, 0.05)], -100, 100, keel=0.05, kw=45); sheet(p, w.silver, HEAD, B, ns=14, rim=w.rim, top_rim=True, rim_w=0.022)
        plaque(p, w.silver, w.rim, [(-0.09, -0.16), (0.0, -0.3), (0.09, -0.16), (0.07, 0.06), (0.05, 0.2), (0.0, 0.56), (-0.05, 0.2), (-0.07, 0.06)], (0, hy - 0.52, 1.88), (1, 0, 0), (0, 0.22, 1), HEAD, thick=0.05, rim_w=0.022)  # the tall fin at the brow, its point coming down between the eyes
        plaque(p, w.violet, w.rim, [(-0.32, 0.0), (0.3, 0.0), (0.36, 0.2), (0.12, 0.2), (-0.1, 0.3), (-0.34, 0.5), (-0.38, 0.2)], (0, hy + 0.05, 2.05), BACK, UP, HEAD, thick=0.04, rim_w=0.03)
        for q in (-1, 1):
            plaque(p, w.silver, w.rim, [(-0.07, 0.16), (0.09, 0.2), (0.1, -0.02), (0.02, -0.36), (-0.06, -0.12)], (0.37 * q, hy - 0.29, 1.62), (0.62 * -q, -0.78, 0), UP, HEAD, thick=0.04, rim_w=0.02)
            great_horn(p, w.silver, (0.42 * q, hy - 0.06, 1.78), (1 * q, -0.1, 0.35), 0.46, 0.065, HEAD, curl=(-0.4 * q, 0, 1.3), sides=7, n=6)
    k.gem('head', w.eye_g, (0, hy - 0.565, 1.87), (0.035, 0.022, 0.05), HEAD)
    k.lames(3, 0.2, w.violet, w.rim, sleeve=w.under, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # pointed violet plates fanned out under the wolf
        for a, L in ((-62, 0.36), (-22, 0.44), (20, 0.44), (60, 0.36)):
            t = math.radians(a); d = V(math.cos(t), math.sin(t), -0.42); plaque(p, w.violet, w.rim, [(-0.12, 0), (0.12, 0), (0.13, 0.55 * L), (0.0, L), (-0.13, 0.55 * L)], Q + V(0.02, 0, 0.03), V(-math.sin(t), math.cos(t), 0), d, SHO, thick=0.035, rim_w=0.022)
    beast(k, 'shoulders', Q + V(0.04, -0.02, 0.19), (0.75, -0.9, 0.2), (-0.15, 0, 1), 1.35, w.wolf, w.wolf, w.eye_g, w.tooth, w.mouth, SHO, snout=0.75, open_=0.5, ears=w.silver, teeth=2, brow=w.silver)
    with k.on('shoulders', 'metal', True, True) as p: tuft_ring(p, w.wolf, Q + V(0.0, 0.06, 0.16), (-0.6, 0.75, 0.3), UP, 0.18, 0.17, 0.2, 16, SHO, flare=0.75)
    k.body(w.under, pouch=w.brown); F = k.breast(w.silver, w.violet, w.rim, rows=((1.18, 0.78), (1.1, 0.95), (1.02, 1.03), (0.93, 1.0)), m='metal', collar=w.violet); G = k.front()
    with k.on('chest', 'metal') as p:
        emblem(p, w.violet, G, 1.03, 0, 0.09, 0.14, CHEST, w.rim, out=0.035, pts=((0, -1.2), (0.7, 0), (1, 0.8), (0, 0.4), (-1, 0.8), (-0.7, 0)))
        for q in (-1, 1): emblem(p, w.silver, G, 0.9, 30 * q, 0.09, 0.13, SPINE, w.rim, out=0.015, pts=((-0.9 * q, -1), (-0.2 * q, -0.6), (1 * q, 0.9), (0, 0.6)))
        for q in (-1, 1): chain(p, w.link, G.at(40 * q, *G.row_at(0.95), 0.03), G.at(6 * q, *G.row_at(0.78), 0.03), 0.02, 6, SPINE, r=0.017)
        sheet(p, w.brown, SPINE, k.BD(0.3, 0.308, [(0.84, 0.99), (0.7, 1.0)], back=0.245), ns=18, rim=w.edge, top_rim=True, rim_w=0.016)
    k.robe(w.kilt, None, w.hem, bottom=0.16, flare=(0.42, 0.4), hem_h=0.2, fold=0.04)
    with k.on('chest') as p: tuft_ring(p, w.fur, (0, -0.03, 0.19), UP, FRONT, 0.425, 0.39, 0.09, 44, lambda at: hang_weight(at.x, 1.0), flare=0.5)
    for a in (-30, 0, 30): k.hang(w.tan, w.edge, [(-0.075, 0), (0.075, 0), (0.05, 0.16), (0.0, 0.27 if a == 0 else 0.22), (-0.05, 0.16)], at=k.BD(0.34, 0.36, [(0.7, 1), (0.6, 1)]).at(a, 0.69, 1), X=(math.cos(math.radians(a)), math.sin(math.radians(a)), 0))
    with k.on('chest', 'metal') as p:
        D = k.BD(0.375, 0.375, [(0.6, 1.0), (0.4, 1.06)], -90, 90)
        for a, b, z in ((-62, -4, 0.5), (4, 62, 0.5), (-34, 34, 0.42)): chain(p, w.link, D.at(a, *D.row_at(z), 0.01), D.at(b, *D.row_at(z), 0.01), 0.05, 9, HIPS, r=0.024)
    B = k.belt(w.brown, w.edge, h=0.09)
    with k.on('waist', 'metal') as p:
        for a in (-28, 0, 28): emblem(p, w.blue, B, 0.69, a, 0.05, 0.045, HIPS, w.rim, out=0.03, pts=[(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 9)[:-1]])
    k.glove(w.brown, w.brown, w.edge); C = k.bracer(w.violet, w.rim, x=0.6, r=0.135, w=0.09, flare=1.15, m='metal')
    with k.on('hands', 'metal', True) as p: diamond(p, w.blue, w.rim, (0.6, 0, 1.107 + 0.142), (0.05, 0, 1), (1, 0, 0), 0.035, 0.06, la())
    with k.on('hands', 'matte', True) as p:
        for x, r in ((0.49, 0.15), (0.71, 0.13)): tuft_ring(p, w.fur, (x, 0, 1.107), (-1, 0, 0) if x < 0.6 else (1, 0, 0), UP, r, r, 0.08, 18, la(), flare=0.7)
    k.leg('legs', w.under); k.boot(w.brown, w.brown, w.edge, 1.1, sole=w.dark, toe=w.brown)
    k.cape(w.cape)
