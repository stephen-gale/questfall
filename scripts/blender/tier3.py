# Tier 3 (Nether Rift XL's, the last): Dreadnaught, Redemption, Bonescythe, Cryptstalker, Dreamwalker, Frostfire, Faith,
# Plagueheart and the Earthshatterer (tiers.py builds them, tierkit.py has the parts).
from tierkit import *
SETS = {}
def tier(name, glow=None, **paint):
    def reg(fn): SETS[name] = (dict(glow=glow, paint=paint), fn); return fn
    return reg
DK = lambda u, v: hexc(0x100f13)[None, None] * (0.8 + 0.2 * v)
DISC = [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 13)[:-1]]


# ═════════ Dreadnaught's: a horned steel skull with eyes of ice, a skull over each shoulder lit from inside, a tall plate beside the neck ═════════
_st, _sd, _ic = 0x5c6580, 0x343a50, 0x48c8ff
@tier('knight3', glow=0x50d0ff, steel=edged(worn(_st, 1, 0.5, 1.2)), dark=DK, plate=framed(edged(worn(_sd, 2, 0.6, 1.3)), 0x747c98, 0.05), skull=worn(0x6a7492, 3, 0.45, 1.3), rim=rolled(0x7a829c), blk=edged(worn(0x24252e, 4, 0.7, 1.5)), brim=rolled(0x44464e), purple=worn(0x6a2a90, 5), horn=fade(worn(0x3a4666, 6, 0.6, 1.3), 0x8a98b8, 0.9, 0.4), under=worn(0x282a36, 7), breast=framed(flow(worn(0x4e566e, 8, 0.55, 1.25), 0x8a94b0, n=2, seed=5, w=0.08, halo=0.0), 0x868ea8, 0.05), ice_g=bright(0x7ae0ff), iced=fade(worn(0x3a78b0, 9, 0.6, 1.3), 0xa8f0ff, 0.6), greave=flames(edged(worn(_sd, 10)), (0x2a7ab8, 0x8af0ff), reps=2, h=0.0), cape=cape_cloth(woven(0x262a3a, 11, folds=3), 0x5a9ac8, mark_skull))
def dreadnaught(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.steel, top=2.17, keel=0.05, low=1.8); k.sides(p, w.steel, a=74, rim=w.rim)
        B = k.HD(0.45, 0.505, [(1.97, 0.9), (1.86, 1.03, 0.04), (1.76, 1.07, 0.08)], -92, 92, keel=0.1, kw=50); sheet(p, w.steel, HEAD, B, ns=14, rim=w.rim, rim_w=0.03)
        for q in (-1, 1):  # (the skull's brow bearing down on the eyes, its cheeks, and the teeth over an open mouth)
            spine_tube(p, w.skull, [B.at(4 * q, *B.row_at(1.755), 0.0), B.at(24 * q, *B.row_at(1.79), 0.03), B.at(48 * q, *B.row_at(1.85), 0.02), B.at(72 * q, *B.row_at(1.88), 0.0)], [0.035, 0.05, 0.045, 0.02], HEAD, sides=7)
            F = k.HD(0.452, 0.51, [(1.62, 1.04, 0.05), (1.52, 1.08, 0.07), (1.4, 1.03, 0.05), (1.26, 0.9, 0.02), (1.18, 0.8)], *sorted((q * 21, q * 94)), keel=0.05, kw=70)
            sheet(p, w.skull, HEAD, F, ns=7, rim=w.rim, top_rim=True, rim_w=0.022); spine_tube(p, w.skull, [F.at(18 * q, *F.row_at(1.58), 0.01), F.at(42 * q, *F.row_at(1.55), 0.035), F.at(80 * q, *F.row_at(1.64), 0.01)], [0.025, 0.05, 0.02], HEAD, sides=7)
            for a, L in ((23, 0.13), (31, 0.1)): great_horn(p, w.rim, F.at(a * q, *F.row_at(1.42), 0.01), (-1.0 * q, -0.2, -0.45), L, 0.03, HEAD, sides=5, n=2)
            great_horn(p, w.horn, (0.36 * q, hy - 0.06, 1.93), (1 * q, 0.0, 0.12), 0.66, 0.12, HEAD, curl=(-0.2 * q, -0.75, 0.75), sides=9, n=7, power=0.6, bands=((0.08, w.rim, 1.15, 0.08),))
        T = k.HD(0.45, 0.52, [(1.6, 1.03, 0.06), (1.5, 1.06, 0.08)], -22, 22, keel=0.05); sheet(p, w.skull, HEAD, T, ns=5)
        for a in (-15, -5, 5, 15): great_horn(p, w.rim, T.at(a, *T.row_at(1.51), -0.01), (0, 0, -1), 0.12, 0.026, HEAD, sides=5, n=2)
        plaque(p, w.steel, w.rim, [(-0.05, -0.1), (0.05, -0.1), (0.075, 0.08), (0.03, 0.3), (0, 0.44), (-0.03, 0.3), (-0.075, 0.08)], (0, hy - 0.5, 1.92), (1, 0, 0), (0, 0.45, 1), HEAD, thick=0.06, rim_w=0.02)
    k.inside(w.dark)
    with k.on('head', 'glow') as p:
        for q in (-1, 1): spine_tube(p, w.ice_g, [V(0.075 * q, hy - 0.512, 1.68), V(0.15 * q, hy - 0.505, 1.705), V(0.24 * q, hy - 0.46, 1.745)], [0.012, 0.036, 0.008], HEAD, sides=6)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.under, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the skull: a great dome of a brow turned to the outside, sockets below it, spikes under its jaw
        n, u = V(1, -0.55, 0.05).normalized(), V(-0.15, 0, 1); u = (u - n * u.dot(n)).normalized(); r = u.cross(n); C = Q + V(0.05, 0, 0.09); X = lambda x, y, z: C + r * x + n * y + u * z
        lump(p, w.plate, (0, 0, 0.03), (0.27, 0.25, 0.22), SHO, X, 8, 14); lump(p, w.skull, (0, 0.12, -0.12), (0.19, 0.15, 0.12), SHO, X, 6, 10)
        for q in (-1, 1):
            spine_tube(p, w.skull, [X(0.015 * q, 0.25, 0.0), X(0.1 * q, 0.255, 0.05), X(0.21 * q, 0.16, 0.03)], [0.035, 0.05, 0.02], SHO, sides=7); spine_tube(p, w.skull, [X(0.06 * q, 0.25, -0.13), X(0.16 * q, 0.2, -0.1), X(0.23 * q, 0.06, -0.05)], [0.03, 0.042, 0.02], SHO, sides=7)
        for x in (-0.12, -0.04, 0.04, 0.12): great_horn(p, w.rim, X(x, 0.2 - x * x * 3, -0.2), u * -1 + n * 0.25, 0.17 - abs(x) * 0.4, 0.035, SHO, sides=5, n=2)
        plaque(p, w.plate, w.blk, [(-0.17, -0.12), (0.17, -0.12), (0.19, 0.1), (0.1, 0.28), (0.03, 0.56), (-0.07, 0.3), (-0.19, 0.1)], Q + V(-0.09, 0.0, 0.08), (0, 1, 0), (0.12, 0, 1), SHO, thick=0.06, rim_w=0.032)  # the plate by the neck
        for y in (-0.1, 0.1): ball(p, w.rim, Q + V(-0.045, y, 0.08), (0.03, 0.035, 0.035), SHO, rings=4, sides=7)
        for a, L in ((-55, 0.24), (0, 0.27), (55, 0.24)): t = math.radians(a); jag(p, w.plate, Q + V(0.12 * math.cos(t), 0.15 * math.sin(t), -0.05), (math.cos(t), math.sin(t), -0.75), (-math.sin(t), math.cos(t), 0), L, 0.18, SHO, t=0.04)
    with k.on('shoulders', 'glow', True, True) as p:
        for q in (-1, 1): lump(p, w.ice_g, (0.095 * q, 0.225, -0.035), (0.062, 0.035, 0.05), SHO, X, 5, 8)
        lump(p, w.ice_g, (0, 0.265, -0.115), (0.02, 0.015, 0.035), SHO, X, 4, 6)
    k.body(w.under, m='metal'); F = k.breast(w.breast, w.plate, w.rim, m='metal', collar=w.steel); k.waist(w.plate, None, 3, m='metal'); G = k.front()
    with k.on('chest', 'metal') as p:  # light in a collar at the throat
        sheet(p, w.iced, CHEST, k.BD(0.3, 0.31, [(1.21, 0.83), (1.14, 0.93)], -50, 50, keel=0.02), ns=10, thick=0.03, rim=w.rim, top_rim=True, rim_w=0.014)
        emblem(p, w.purple, G, 0.86, 0, 0.05, 0.09, SPINE, w.rim, out=0.035, pts=((-0.7, -1), (0.7, -1), (1, 0.4), (0, 1), (-1, 0.4)))
        for q in (-1, 1): emblem(p, w.steel, G, 0.97, 33 * q, 0.12, 0.1, CHEST, w.rim, out=0.035, pts=((-0.9 * q, -0.9), (0.3 * q, -0.7), (1 * q, 0.6), (0.2 * q, 0.7), (-0.8 * q, 0.2)))
    k.gem('chest', w.ice_g, G.at(0, *G.row_at(1.09), 0.045), (0.06, 0.03, 0.055), CHEST)
    B = k.belt(w.blk, w.brim, h=0.085, m='metal')
    with k.on('waist', 'metal') as p:
        for a in (-40, 0, 40): emblem(p, w.purple, B, 0.68, a, 0.045, 0.04, HIPS, w.rim, out=0.03)
    k.tassets([w.steel, w.plate, w.plate], w.rim, seg=((3, 46), (50, 106), (110, 168)), L=0.24, m='metal')
    k.glove(w.blk, w.blk, w.brim, m='metal'); C2 = k.bracer(w.plate, w.rim, r=0.155, w=0.115, flare=1.16, m='metal', rim_w=0.034)
    with k.on('hands', 'metal', True) as p: diamond(p, w.steel, w.rim, (0.6, 0, 1.107 + 0.168), (0.1, 0, 1), (1, 0, 0), 0.05, 0.08, la())
    k.leg('legs', w.under, m='metal'); k.thigh(w.plate, w.rim, m='metal'); N = k.knee(w.steel, w.rim, 1.25, m='metal', slot='feet')
    k.boot(w.blk, w.plate, w.rim, 1.3, plates=w.blk, m='metal')
    with k.on('feet', 'glow', True) as p:
        for a in (-24, 0, 24): spine_tube(p, w.ice_g, [N.at(a, *N.row_at(0.27), 0.012), N.at(a * 0.8, *N.row_at(0.232), 0.015), V(LX + a * 0.0012, -0.15, 0.14)], [0.006, 0.016, 0.0], ll(), sides=5)
    k.cape(w.cape)


# ═════════ Redemption: a winged half-helm with a visor of blue light, white wings rising from the shoulders ═════════
_wh, _bs, _gl = 0xd4d8ea, 0x7480a8, 0xd8a848
@tier('paladin3', glow=0x68d4ff, white=worn(_wh, 1, 0.6, 1.1, 0.6), feather=framed(edge_line(worn(0xe6e8f2, 2, 0.62, 1.08, 0.3), 0x9aa8d0, ((0.35, 0.03), (0.62, 0.03))), 0xaab4d4, 0.06), plate=framed(edged(worn(_wh, 3)), 0x98a2c4, 0.05, 0.01), steel=framed(edged(worn(_bs, 4)), 0xa8b2d4, 0.05), rim=rolled(0xc4cce4), gold=worn(_gl, 5, 0.6, 1.25), grim=rolled(0xe0b860), blue=worn(0x3a9ae8, 6, 0.6, 1.4), under=worn(0x3a4468, 7), legp=chevrons(edged(worn(0x5a668e, 8)), (_gl, 0x9aa8d4), n=2, w=0.07, slope=1.1), glove=edged(worn(0x49527a, 9)), eye_g=bright(0x9ae8ff), breast=framed(scrolls(worn(_wh, 10, 0.62, 1.1, 0.4), 0x4aa8f0, reps=1), 0xa8b2d4, 0.05), dark=DK, cape=cape_cloth(woven(0x4a5a92, 11, folds=3), 0xd8dcf0, mark_sun))
def redemption(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.plate, rx=0.445, ry=0.5, top=2.17, low=1.8, k=1.1); k.sides(p, w.plate, a=80, rim=w.rim, rows=((1.86, 0.99), (1.7, 1.03), (1.52, 1.04), (1.38, 1.07)))
        B = k.HD(0.445, 0.5, [(1.96, 0.92), (1.87, 1.03, 0.04), (1.79, 1.06, 0.07)], -92, 92, keel=0.08, kw=50); sheet(p, w.white, HEAD, B, ns=14, rim=w.grim, rim_w=0.022)
        L_ = k.HD(0.445, 0.505, [(1.69, 1.05, 0.06), (1.6, 1.05, 0.08), (1.54, 1.02, 0.06)], -92, 92, keel=0.08, kw=45); sheet(p, w.white, HEAD, L_, ns=14, rim=w.rim, top_rim=True, rim_w=0.016)
        sheet(p, w.blue, HEAD, k.HD(0.43, 0.495, [(1.81, 1.02, 0.03), (1.67, 1.02, 0.04)], -92, 92, keel=0.06, kw=45), ns=14, thick=0.02)
        for q in (-1, 1):
            for i, (up, L, W) in enumerate(((0.95, 0.62, 0.105), (0.55, 0.54, 0.1), (0.2, 0.42, 0.09))):  # the wings at the temples, three blades swept back and up
                d = V(0.42 * q, 0.7, up).normalized(); plaque(p, w.feather, w.rim, [(0, -W), (0.5 * L, -W * 0.95), (L, 0.02), (0.72 * L, W * 0.75), (0.0, W * 0.8)], V(0.41 * q, hy - 0.16, 1.86 - 0.075 * i), d, V(0, -up, 0.7) if up > 0.3 else UP, HEAD, thick=0.035, rim_w=0.02)
            plaque(p, w.white, w.rim, [(-0.08, 0.1), (0.09, 0.14), (0.08, -0.06), (0.0, -0.24), (-0.05, -0.08)], (0.38 * q, hy - 0.26, 1.52), (0.62 * -q, -0.78, 0), UP, HEAD, thick=0.035, rim_w=0.016)
        plaque(p, w.gold, w.grim, [(-0.045, -0.12), (0, -0.2), (0.045, -0.12), (0.075, 0.06), (0.04, 0.26), (0, 0.48), (-0.04, 0.26), (-0.075, 0.06)], (0, hy - 0.545, 1.91), (1, 0, 0), (0, 0.38, 1), HEAD, thick=0.06, rim_w=0.018)
        spine_tube(p, w.gold, [(0, hy - 0.36, 2.06), (0, hy - 0.1, 2.17), (0, hy + 0.2, 2.13), (0, hy + 0.42, 1.92)], [0.03, 0.04, 0.036, 0.012], HEAD, sides=6)
    with k.on('head', 'glow') as p:
        for q in (-1, 1): spine_tube(p, w.eye_g, [V(0.05 * q, hy - 0.56, 1.715), V(0.16 * q, hy - 0.535, 1.74), V(0.28 * q, hy - 0.465, 1.775)], [0.01, 0.036, 0.008], HEAD, sides=6)
    k.lames(3, 0.2, w.steel, w.rim, sleeve=w.under, m='metal'); k.cap(w.plate, w.rim, 0.24, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the wings: long white feathers in a fan standing behind the cap, a second row before it
        for i, (a, L) in enumerate(((84, 0.82), (66, 0.78), (48, 0.68), (30, 0.55), (12, 0.42))):
            d = V(math.cos(math.radians(a)), 0.06, math.sin(math.radians(a))).normalized(); s = V(0, -1, 0).cross(d) * -1
            plaque(p, w.feather, w.rim, [(0, -0.05), (0.45 * L, -0.115), (0.8 * L, -0.1), (L, -0.01), (0.9 * L, 0.075), (0.5 * L, 0.09), (0, 0.05)], Q + V(-0.01, 0.12 - 0.022 * i, 0.03), d, s, SHO, thick=0.03, rim_w=0.02)
        for a, L in ((70, 0.36), (42, 0.34), (14, 0.3)):
            d = V(math.cos(math.radians(a)), -0.1, math.sin(math.radians(a))).normalized(); s = V(0, -1, 0).cross(d) * -1
            plaque(p, w.gold, w.grim, [(0, -0.045), (0.6 * L, -0.07), (L, 0.0), (0.6 * L, 0.07), (0, 0.045)], Q + V(0.02, 0.0, 0.08), d, s, SHO, thick=0.03, rim_w=0.016)
        plaque(p, w.white, w.rim, [(x * 0.12, y * 0.12) for x, y in DISC], Q + V(0.07, -0.225, 0.03), (1, 0.3, -0.3), (0.3, 0.15, 1), SHO, thick=0.04, rim_w=0.026)
    k.gem('shoulders', w.eye_g, Q + V(0.075, -0.255, 0.03), (0.055, 0.028, 0.055), SHO, True, True)
    k.body(w.under, m='metal'); F = k.breast(w.breast, w.plate, w.rim, m='metal', collar=w.white); k.waist(w.steel, w.rim, 3, m='metal'); G = k.front()
    with k.on('chest', 'metal') as p: emblem(p, w.white, G, 1.04, 0, 0.15, 0.13, CHEST, w.rim, out=0.03, pts=((0, -1.2), (0.35, -0.4), (1, 0.5), (0.45, 0.35), (0, 1), (-0.45, 0.35), (-1, 0.5), (-0.35, -0.4)))
    with k.on('chest', 'glow') as p:
        at, n = G.at(0, *G.row_at(1.04), 0.055), V(0, -1, 0)
        diamond(p, w.eye_g, w.eye_g, at, n, UP, 0.028, 0.085, CHEST, thick=0.012, rim_w=0.006)
        for q in (-1, 1): spine_tube(p, w.eye_g, [at + V(0.03 * q, 0, -0.01), at + V(0.07 * q, 0.005, 0.02), at + V(0.105 * q, 0.012, 0.06)], [0.012, 0.012, 0.0], CHEST, sides=5)
    B = k.belt(w.steel, w.rim, h=0.08, m='metal')
    with k.on('chest', 'metal') as p: ball(p, w.white, (0, -0.375, 0.68), (0.055, 0.035, 0.055), HIPS, rings=6, sides=10); tube(p, w.rim, [(0.062 * math.cos(t), -0.37, 0.68 + 0.062 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 13)], [0.014] * 13, HIPS, sides=5)
    k.tassets(w.legp, w.rim, seg=((8, 50), (54, 108), (112, 168)), L=0.23, m='metal')
    k.glove(w.glove, w.steel, w.rim, m='metal'); C = k.bracer(w.plate, w.rim, r=0.142, flare=1.3, m='metal')
    with k.on('hands', 'metal', True) as p: plaque(p, w.white, w.rim, [(-0.1, -0.05), (0.06, -0.06), (0.12, 0), (0.06, 0.06), (-0.1, 0.05)], (0.6, 0, 1.107 + 0.16), (-1, 0, 0.2), (0, 1, 0), la(), thick=0.03, rim_w=0.016); ball(p, w.blue, (0.6, 0, 1.107 + 0.178), (0.034, 0.025, 0.014), la(), rings=4, sides=8)
    k.leg('legs', w.under, m='metal'); k.thigh(w.legp, w.rim, m='metal'); k.knee(w.plate, w.rim, 1.2, m='metal', slot='feet')
    k.boot(w.glove, w.plate, w.rim, 1.25, plates=w.steel, m='metal')
    with k.on('feet', 'metal', True) as p: ball(p, w.white, (LX, -0.145, 0.29), (0.062, 0.03, 0.062), ll(), rings=6, sides=10); spine_tube(p, w.gold, [V(LX, -0.16, 0.2), V(LX, -0.155, 0.14), V(LX, -0.15, 0.09)], [0.004, 0.012, 0.0], ll(), sides=5)
    k.cape(w.cape)


# ═════════ Bonescythe: a grey face guard under bare hair, great round shoulders spiked with bone, copper lines on olive plate, a belt of teeth ═════════
_ol, _cu, _tl = 0x55544a, 0xc87a34, 0x1c6e74
@tier('rogue3', glow=0xff4a5a, plate=framed(worn(_ol, 1, 0.55, 1.25), 0x7a786a, 0.045), line=edge_line(chevrons(worn(0x45443c, 2, 0.6, 1.25), (_cu, _tl), n=5, w=0.055, slope=0.45), _cu, ((0.06, 0.03),)), rim=rolled(0x8a8878), crim=rolled(_cu), teal=framed(worn(_tl, 3, 0.55, 1.3), 0xb8923a, 0.09), under=chevrons(hide(0x33322c, 4, 0.6, 1.2), (0x6a4a28,), n=5, w=0.04, slope=0.5, reps=2), bone=bone(0xd8d0b8, 5), spike=fade(bone(0x8a8674, 6), 0xf0ecd8, 0.55, 0.35), mask=worn(0x7e7e74, 7, 0.55, 1.2), dark=DK, breast=framed(scrolls(worn(0x5c5a4c, 8, 0.6, 1.2), 0xd8a03a, reps=1), _cu, 0.045), boot=framed(worn(0x4a483c, 9, 0.55, 1.2), 0x6a6858, 0.06), glove=hide(0x3a3830, 10), ruby_g=bright(0xff5a6a), cape=cape_cloth(woven(0x2c2c26, 11, folds=3), _cu, mark_skull))
def bonescythe(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:  # only the lower face is covered: a beaked guard strapped round the back of the head
        M = k.HD(0.425, 0.5, [(1.6, 1.0, 0.05), (1.52, 1.05, 0.1), (1.42, 1.03, 0.09), (1.28, 0.88, 0.04), (1.19, 0.72, 0.0)], -98, 98, keel=0.06, kw=40); sheet(p, w.mask, HEAD, M, ns=14, rim=w.rim, top_rim=True, rim_w=0.02)
        sheet(p, w.mask, HEAD, k.HD(0.43, 0.45, [(1.52, 1.01), (1.38, 1.03)], 92, 268), ns=10, rim=w.rim, top_rim=True, rim_w=0.016)
        for q in (-1, 1):
            plaque(p, w.mask, w.rim, [(-0.12, -0.05), (0.03, -0.09), (0.16, 0.0), (0.27, 0.19), (0.08, 0.08), (-0.1, 0.05)], (0.27 * q, hy - 0.41, 1.55), (0.72 * q, 0.6, 0), UP, HEAD, thick=0.03, rim_w=0.016)
            for i in range(3): spine_tube(p, w.dark, [M.at((14 + 9 * i) * q, *M.row_at(1.47), 0.004), M.at((13 + 9 * i) * q, *M.row_at(1.36), 0.004)], [0.012, 0.007], HEAD, sides=5)
        spine_tube(p, w.crim, [M.at(a, *M.row_at(z), 0.012) for a, z in ((-60, 1.32), (-25, 1.285), (0, 1.27), (25, 1.285), (60, 1.32))], [0.008, 0.014, 0.016, 0.014, 0.008], HEAD, sides=5)
    k.lames(3, 0.2, w.line, w.crim, sleeve=w.under, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # three heavy round sheets, each lapping the next, a tall collar inside them
        for i, r in enumerate((0.3, 0.25, 0.19)):
            q = Q + AX * (0.07 * i - 0.01); sheet(p, w.plate, SHO, Sheet(q, AX, FRONT, r, r * 1.05, [(r * 0.62, 0.32), (r * 0.54, 0.62), (r * 0.36, 0.87), (r * 0.06, 1.03), (-r * 0.2, 1.06)], 0, 360), ns=16, rim=w.crim if i == 1 else w.rim, rim_w=0.03, rim_h=0.016, cap=r * 0.66)
        plaque(p, w.plate, w.rim, [(-0.2, -0.1), (0.2, -0.1), (0.21, 0.08), (0.1, 0.24), (-0.1, 0.24), (-0.21, 0.08)], Q + V(-0.13, 0, 0.12), (0, 1, 0), (-0.05, 0, 1), SHO, thick=0.05, rim_w=0.028)
        for a, y, L in ((74, -0.13, 0.36), (74, 0.09, 0.5), (46, -0.03, 0.46), (40, 0.16, 0.4), (16, -0.14, 0.32), (12, 0.06, 0.38)): t = math.radians(a); great_horn(p, w.spike, Q + V(0.02 + 0.2 * math.cos(t), y, 0.0 + 0.2 * math.sin(t)), (math.cos(t), y * 1.4, math.sin(t)), L, 0.05, SHO, curl=(0, 0, 0.35), sides=6, n=4, bands=((0.09, w.crim, 1.3, 0.09),))
        for q in (-1, 1): plaque(p, w.teal, w.crim, [(-0.05, 0.07), (0.07, 0.06), (0.03, -0.09)], Q + V(0.11, 0.245 * q, 0.08), (1, -0.35 * q, -0.4), (0.3, 0.2 * -q, 1), SHO, thick=0.03, rim_w=0.014)
    k.body(w.under); F = k.breast(w.breast, w.plate, w.crim, rows=((1.2, 0.8), (1.12, 0.98), (1.01, 1.07), (0.9, 1.03)), m='metal', collar=w.plate); G = k.front()
    with k.on('chest', 'metal') as p:
        emblem(p, w.teal, G, 1.05, 0, 0.07, 0.13, CHEST, w.crim, out=0.035, pts=((0, -1.2), (0.6, -0.3), (1, 0.8), (0, 0.5), (-1, 0.8), (-0.6, -0.3)))
        for q in (-1, 1): emblem(p, w.plate, G, 0.97, 36 * q, 0.12, 0.1, CHEST, w.crim, out=0.035, pts=((-1 * q, -0.6), (0, -1), (1 * q, 0.4), (0.4 * q, 0.9), (-0.8 * q, 0.5)))
        for i in range(3): z = 0.9 - 0.065 * i; sheet(p, w.line, SPINE, k.BD(0.295, 0.302, [(z, 0.97 + 0.015 * i), (z - 0.085, 1.02 + 0.015 * i)], keel=0.015, back=0.24), ns=18, thick=0.02, rim=w.crim, rim_w=0.012)
    B = k.belt(w.glove, w.rim, h=0.075)
    with k.on('chest') as p:  # the belt: teeth, side by side, all the way round
        for i in range(24):
            a = 360 * i / 24
            if 14 < a < 346: q = B.at(a, *B.row_at(0.68), 0.02); ball(p, w.bone, q, (0.03, 0.03, 0.042), HIPS, rings=4, sides=6)
    with k.on('chest', 'metal') as p: emblem(p, w.bone, B, 0.68, 0, 0.07, 0.065, HIPS, w.rim, out=0.04, pts=DISC)
    k.gem('chest', w.ruby_g, (0, -0.415, 0.68), (0.036, 0.022, 0.036), HIPS)
    k.tassets([w.line, w.plate, w.line], w.crim, seg=((8, 50), (54, 108), (112, 168)), L=0.21, m='metal')
    k.glove(w.glove, w.plate, w.rim, m='metal'); C = k.bracer(w.line, w.crim, r=0.135, flare=1.22, m='metal')
    with k.on('hands', 'metal', True) as p:  # a scythe's blade back along each forearm
        blade_geo(p, w.spike, V(0.66, 0, 1.107 + 0.12), V(-1, 0, 0.45), V(0, 1, 0).cross(V(-1, 0, 0.45)), 0.36, 0.11, t=0.035, bend=V(0.12, 0, 0.12), bones=la())
    k.leg('legs', w.under); k.thigh(w.line, w.crim, m='metal'); k.knee(w.plate, w.crim, 1.18, m='metal', slot='feet')
    k.boot(w.glove, w.boot, w.rim, 1.35, sole=w.dark, toe=w.boot, m='metal')
    with k.on('feet', 'metal', True) as p: diamond(p, w.teal, w.crim, (LX, -0.152, 0.14), (0, -1, 0), UP, 0.03, 0.055, ll())
    k.cape(w.cape)


# ═════════ Cryptstalker: a crypt lord's head for a helm, bone mandibles and too many red eyes, layered russet shell smoking violet ═════════
_ru, _rl, _vg = 0x8a4420, 0xc87838, 0x7a5aff
@tier('archer3', glow=0xff2a18, shell=framed(carapace(_ru, 0x4a2414, 2), _rl, 0.05), dome=worn(0x9a5228, 1, 0.5, 1.2), rim=rolled(0x6e6a6c), rrim=rolled(_rl), bone=bone(0xe0d0b0, 2), mand=fade(bone(0xc8a880, 3), 0xf4ecd8, 0.6, 0.35), dark=DK, grey=worn(0x5a5658, 4), violet=worn(0x7a60f0, 5, 0.6, 1.5), smoke=fade(worn(0x3a2470, 6, 0.8, 1.2), 0x9a78ff, 0.45, 0.35), breast=framed(flow(carapace(_ru, 0x5a2c16, 3, seed=7), 0x3a1c10, n=3, seed=4, w=0.1, halo=0.0), _rl, 0.045), under=hide(0x4a4448, 8), brown=panel(hide(0x6a3c1c, 9), 0xc89a5a), boot=hide(0x6a4a18, 10), cuff=spots(framed(worn(0x5e4a40, 11), 0x9a6a40, 0.08), 0xff2a30, n=2, r=0.13, seed=3), glove=hide(0x3a3638, 12), eye_g=bright(0xff3a20), cape=cape_cloth(woven(0x4a2416, 13, folds=3), 0x8a6aff, mark_star))
def cryptstalker(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.sides(p, w.shell, a=66, rim=w.rrim); k.skullcap(p, w.dome, top=2.12, low=1.78)
        B = k.HD(0.45, 0.51, [(2.02, 0.82, 0.04), (1.92, 0.98, 0.1), (1.82, 1.04, 0.14), (1.75, 1.02, 0.14)], -100, 100, keel=0.1, kw=60); sheet(p, w.dome, HEAD, B, ns=14, rim=w.bone, rim_w=0.03, rim_h=0.018)
        for q in (-1, 1):
            G_ = k.HD(0.455, 0.52, [(1.6, 1.0, 0.02), (1.46, 1.02, 0.03), (1.3, 0.92), (1.2, 0.82)], *sorted((q * 34, q * 96))); sheet(p, w.shell, HEAD, G_, ns=6, rim=w.rrim, top_rim=True, rim_w=0.02)
            great_horn(p, w.mand, (0.25 * q, hy - 0.5, 1.64), (0.4 * q, -0.5, -0.55), 0.62, 0.085, HEAD, curl=(-1.25 * q, 0.1, -0.7), sides=8, n=8, squash=(1, 0.7))      # the great mandibles, meeting under the chin
            great_horn(p, w.mand, (0.1 * q, hy - 0.57, 1.58), (0.35 * q, -0.4, -1), 0.3, 0.045, HEAD, curl=(-0.9 * q, 0, 0), sides=6, n=5)
            for a, L, r in ((26, 0.34, 0.055), (58, 0.42, 0.06), (94, 0.36, 0.055)): t = math.radians(a); great_horn(p, w.bone, (0.36 * math.sin(t) * q, hy - 0.36 * math.cos(t), 1.96), (0.7 * math.sin(t) * q, -0.4 * math.cos(t) + 0.25, 1), L, r, HEAD, curl=(0, 0.7, 0), sides=6, n=5)
        spine_tube(p, w.bone, [(0, hy - 0.6, 1.84), (0, hy - 0.5, 1.98), (0, hy - 0.25, 2.12), (0, hy + 0.1, 2.15), (0, hy + 0.4, 1.96)], [0.03, 0.05, 0.05, 0.045, 0.01], HEAD, sides=6, squash=(1, 0.8))
    k.inside(w.dark, a=60, rows=((1.88, 0.98), (1.6, 1.02), (1.24, 0.86)))
    with k.on('head', 'glow') as p:
        for x, z, r in ((0.1, 1.68, 0.044), (0.2, 1.705, 0.034), (0.15, 1.6, 0.026), (0.07, 1.6, 0.02), (0.265, 1.655, 0.022)):
            for q in (-1, 1): ball(p, w.eye_g, (x * q, hy - 0.505 + x * x * 0.75, z), (r, r * 0.6, r), HEAD, rings=4, sides=7)
    k.lames(3, 0.2, w.shell, w.rrim, sleeve=w.under, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # four ragged plates of shell stepping down and out, each pointed, over grey
        for i, r in enumerate((0.33, 0.285, 0.235, 0.18)):
            S_ = Sheet(Q + AX * (0.065 * i - 0.02), AX, FRONT, r, r * 1.05, [(r * 0.5, 0.36), (r * 0.42, 0.68), (r * 0.24, 0.92), (-r * 0.05, 1.05), (-r * 0.3, 1.1)], 0, 360)
            sheet(p, w.shell if i % 2 else w.dome, SHO, S_, ns=16, rim=w.rrim, rim_w=0.026, rim_h=0.014, cap=r * 0.54)
            jags(p, w.dome if i % 2 else w.shell, S_, -r * 0.26, [(a + 14 * (i % 2), 0.17 - 0.02 * i) for a in (-64, -32, 0, 32, 64)], 0.13, 0.13, SHO, d=(1, 0.5), t=0.035)
        plaque(p, w.grey, w.under, [(-0.16, -0.1), (0.16, -0.1), (0.18, 0.08), (0.05, 0.22), (-0.02, 0.52), (-0.1, 0.24), (-0.18, 0.08)], Q + V(-0.13, 0.03, 0.12), (0, 1, 0), (0.05, 0, 1), SHO, thick=0.055, rim_w=0.03)  # the collar's horn
    with k.on('shoulders', 'matte', True, True) as p:  # smoke rising off them
        for x, y, L in ((0.1, 0.16, 0.42), (0.22, 0.07, 0.36), (0.0, 0.2, 0.34), (0.3, 0.17, 0.3), (0.17, -0.09, 0.26)): great_horn(p, w.smoke, Q + V(x, y, 0.03), (0.35, 0.35, 1), L, 0.062, SHO, curl=(0.7, 0.3, 0.1) if x < 0.15 else (-0.6, 0.3, 0.4), sides=6, n=6)
    k.body(w.under); F = k.breast(w.breast, w.shell, w.rrim, rows=((1.2, 0.8), (1.12, 0.98), (1.01, 1.06), (0.9, 1.0), (0.82, 0.98)), m='metal', collar=w.grey); G = k.front()
    with k.on('chest', 'metal') as p:
        emblem(p, w.violet, G, 1.06, 0, 0.085, 0.085, CHEST, w.rim, out=0.035, pts=[(math.sin(t) * (1.25 if i % 2 == 0 else 0.5), math.cos(t) * (1.25 if i % 2 == 0 else 0.5)) for i, t in enumerate(np.linspace(0, 2 * math.pi, 11)[:-1])])
        for a in (-48, -36, -24, -12, 0, 12, 24, 36, 48): great_horn(p, w.bone, G.at(a, *G.row_at(0.8), 0.015), (0, -0.1, -1), 0.085, 0.022, SPINE, sides=5, n=2)
        for q in (-1, 1): emblem(p, w.violet, G, 0.95, 30 * q, 0.03, 0.07, CHEST, w.rim, out=0.03, pts=((0, -1), (0.8, 0.2), (0, 1), (-0.8, 0.2)))
    k.belt(w.brown, w.rim, h=0.085); k.tassets(w.shell, w.rim, seg=((16, 58), (62, 114), (118, 168)), L=0.25, m='metal')
    k.glove(w.glove, w.grey, w.rim); C = k.bracer(w.shell, w.rrim, r=0.138, flare=1.4, m='metal')
    with k.on('hands', 'metal', True) as p: jags(p, w.dome, C, 0.09, [(-55, 0.1), (0, 0.15), (55, 0.1)], 0.1, 0.1, la(), d=(1, 0.6), t=0.03)
    k.leg('legs', w.under); k.thigh(w.brown, w.rrim)
    k.boot(w.boot, None, w.rim, sole=w.dark, toe=w.grey)
    with k.on('feet', 'metal', True) as p:  # tall flared cuffs, dotted with red
        sheet(p, w.cuff, ll(), k.LEG(0.122, 0.128, [(0.36, 1.22), (0.3, 1.12), (0.24, 1.14), (0.185, 1.3)], keel=0.02), ns=14, thick=0.025, rim=w.rrim, top_rim=True, rim_w=0.02)
    k.cape(w.cape)


# ═════════ Dreamwalker: a pointed golden helm set with a great emerald over a face in shadow, green domes edged in gold with wisps of the Dream, gold filigree on green ═════════
_dg, _dd, _py = 0x1f7a34, 0x174a2c, 0xd8c060
@tier('druid3', glow=0x5affe0, gold=worn(_py, 1, 0.6, 1.2), rim=rolled(0xe8d480), green=framed(worn(0x2f9a34, 2, 0.5, 1.25), _py, 0.06), fil=framed(scrolls(woven(_dg, 3, folds=2), _py, reps=2), _py, 0.05), robe=flow(woven(_dd, 4, folds=4), _py, n=2, seed=7, w=0.09, halo=0.0, cu=3, cv=3), breast=framed(scrolls(worn(0x1f6a30, 5), _py, reps=1), _py, 0.05), scale=scales(0x2a5a20, 0xe89a2a, 4, 9), side=flow(woven(0x5a7488, 6, folds=2), _py, n=2, seed=13, w=0.08, halo=0.0), stripe=edge_line(worn(0x5e7a7c, 7), 0xe8d070, ((0.18, 0.08), (0.5, 0.08), (0.82, 0.08))), emerald=worn(0x3ae02a, 8, 0.55, 1.4), under=woven(_dd, 9), glove=hide(0x1c4426, 10), claw=worn(0x8a9ab8, 11), dark=DK, wisp_g=bright(0x7afff0), hem=framed(woven(0x5a7488, 12), _py, 0.16), cape=cape_cloth(woven(0x1c5a30, 13, folds=3), _py, mark_leaf))
def dreamwalker(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.sides(p, w.fil, a=70, rim=w.rim)
        S_ = k.HD(0.44, 0.49, [(2.42, 0.1, 0.1), (2.22, 0.42, 0.06), (2.06, 0.76, 0.03), (1.9, 0.97), (1.78, 1.03, 0.03)], 0, 360, keel=0.05, kw=50); sheet(p, w.gold, HEAD, S_, ns=18, rim=w.rim, rim_w=0.03, cap=2.52)
        sheet(p, w.gold, HEAD, k.HD(0.46, 0.53, [(1.84, 1.0, 0.03), (1.74, 1.05, 0.09)], -96, 96, keel=0.09, kw=40), ns=14, rim=w.rim, top_rim=True, rim_w=0.022)
        ball(p, w.emerald, (0, hy - 0.46, 2.0), (0.125, 0.07, 0.115), HEAD, rings=7, sides=12); tube(p, w.rim, [(0.135 * math.cos(t), hy - 0.45 - 0.02 * math.cos(t) ** 2 + 0.05 * math.sin(t), 2.0 + 0.125 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 15)], [0.024] * 15, HEAD, sides=6)
        for q in (-1, 1):
            plaque(p, w.gold, w.rim, [(-0.09, 0.18), (0.1, 0.2), (0.12, -0.04), (0.02, -0.42), (-0.07, -0.16)], (0.345 * q, hy - 0.33, 1.62), (0.68 * -q, -0.72, 0), UP, HEAD, thick=0.045, rim_w=0.024)
            great_horn(p, w.gold, (0.4 * q, hy + 0.0, 1.9), (0.8 * q, 0.5, 0.7), 0.4, 0.06, HEAD, curl=(0, 0.4, 0.6), sides=6, n=5, squash=(1, 0.6))
    k.inside(w.dark, a=70, rows=((1.8, 1.0), (1.6, 1.02), (1.22, 0.85)))
    with k.on('head', 'glow') as p:
        for q in (-1, 1): ball(p, w.wisp_g, (0.13 * q, hy - 0.475, 1.65), (0.045, 0.02, 0.022), HEAD, rings=4, sides=7)
    k.lames(3, 0.2, w.stripe, w.rim, sleeve=w.robe, m='metal'); C = k.cap(w.green, w.rim, 0.29, m='metal', h=0.66, deep=0.25, rim_w=0.05)
    with k.on('shoulders', 'metal', True, True) as p:
        tube(p, w.rim, [C.at(a, *C.row_at(0.06 + 0.06 * math.sin(math.radians(a * 1.5 + 60))), 0.012) for a in range(-150, 151, 25)], [0.012] + [0.022] * 11 + [0.012], SHO, sides=5)  # (a gold curl over the green)
        for a, L in ((-72, 0.24), (-30, 0.3), (12, 0.36), (50, 0.3)): t = math.radians(a); d = V(math.cos(t), math.sin(t), -0.3); plaque(p, w.gold, w.rim, [(-0.11, -0.03), (0.11, -0.03), (0.09, 0.5 * L), (0, L), (-0.09, 0.5 * L)], Q + V(0.24 * math.cos(t) - 0.02, 0.26 * math.sin(t), -0.06), V(-math.sin(t), math.cos(t), 0), d, SHO, thick=0.035, rim_w=0.022)
    with k.on('shoulders', 'glow', True, True) as p:
        for x, y, L in ((0.0, 0.1, 0.55), (0.12, 0.16, 0.42), (-0.06, 0.2, 0.36), (0.16, 0.02, 0.32)): great_horn(p, w.wisp_g, Q + V(x, y, 0.15), (0.1, 0.12, 1), L, 0.032, SHO, curl=(0.25, 0, 0), sides=5, n=5)
    k.body(w.under); F = k.breast(w.breast, w.fil, w.rim, rows=((1.19, 0.8), (1.1, 0.95), (0.97, 1.0), (0.84, 0.99), (0.74, 0.99)), keel=0.015, m='metal'); G = k.front()
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): emblem(p, w.side, G, 0.96, 56 * q, 0.07, 0.18, SPINE, w.rim, out=0.02, pts=((-0.8, -1), (0.8, -1), (1, 0.6), (0, 1), (-1, 0.6)))
        plaque(p, w.gold, w.rim, [(-0.16, 0.1), (0, 0.02), (0.16, 0.1), (0.055, -0.08), (0, -0.22), (-0.055, -0.08)], G.at(0, *G.row_at(1.1), 0.03), (1, 0, 0), (0, 0.25, 1), CHEST, thick=0.03, rim_w=0.016); ball(p, w.emerald, G.at(0, *G.row_at(1.08), 0.055), (0.03, 0.02, 0.04), CHEST, rings=5, sides=8)
    k.robe(w.robe, w.under, w.hem, bottom=0.12, flare=(0.42, 0.4), gap=12, rim=w.rim, hem_h=0.12)
    for a in (-52, 52): k.panel(w.side, w.rim, w=17, bottom=0.14, at=a, k=1.02, ns=4)
    for a in (-24, 24): k.panel(w.fil, w.rim, w=13, bottom=0.13, at=a, k=1.03, m='metal', ns=3)
    k.panel(w.scale, w.rim, w=9, bottom=0.12, k=1.04, ns=3)
    B = k.belt(w.fil, w.rim, h=0.08, m='metal')
    with k.on('chest', 'metal') as p: emblem(p, w.gold, B, 0.67, 0, 0.13, 0.12, HIPS, w.rim, out=0.04, pts=((0, -1.3), (0.35, -0.3), (1, 0.6), (0.3, 0.35), (0, 0.7), (-0.3, 0.35), (-1, 0.6), (-0.35, -0.3)))
    k.glove(w.glove, w.glove, w.rim); C2 = k.bracer(w.stripe, w.rim, r=0.16, w=0.12, flare=1.14, m='metal', rim_w=0.03)
    with k.on('hands', 'metal', True) as p:
        for y in (-0.06, 0.0, 0.06): great_horn(p, w.claw, (0.9, y, 1.107 + 0.09), (1, 0, 0.1), 0.14, 0.024, hand(), curl=(0, 0, -0.8), sides=5, n=3)
    k.leg('legs', w.under); k.boot(w.glove, w.stripe, w.rim, 1.15, sole=w.dark, toe=w.gold, tip=0.06, m='metal'); k.cape(w.cape)


# ═════════ Frostfire: a blue hood before two great silver crescents tipped with light, ice crystals on the shoulders, cyan fire down a silver robe ═════════
_fb, _fs, _fc = 0x1c5690, 0xb4b8cc, 0x38f0e8
@tier('mage3', glow=0x48ffee, hood=woven(_fb, 1, folds=3), silver=framed(scrolls(worn(0xd4d8e6, 2, 0.7, 1.1, 0.4), 0x8a90b0, reps=1), 0x6a3a7a, 0.05), horn=fade(worn(0xdcdfec, 3, 0.55, 1.15), 0x3aece0, 0.72, 0.18), edge=piping(0x6a3a78), vrim=rolled(0x7a4a8c), robe=chevrons(woven(_fb, 4, folds=4), (0x0c2850, 0x7a8ac0, 0x0c2850), n=5, w=0.05, slope=0.5), pale=framed(flow(woven(0x9a94ac, 5, folds=2), 0x5a4a78, n=3, seed=5, w=0.05, halo=0.0), 0x6a3a7a, 0.05), hem=chevrons(woven(0x143e6e, 6), (0x9aa0c0, 0x6a3a7a), n=3, w=0.12, slope=0.8, reps=4), ice=fade(worn(0x2ab0d8, 7, 0.6, 1.4), 0xc8fff8, 0.65, 0.35), ice_g=bright(0x6afff0), blue=worn(0x2a78b8, 8, 0.55, 1.3), under=woven(0x163c64, 9), glove=hide(0xa8a8bc, 10), dark=DK, shoe=hide(0x5a3466, 11), breast=framed(chevrons(worn(_fs, 12, 0.6, 1.12), (_fb, 0x36c8d0), n=2, w=0.12, slope=0.9), 0x6a3a7a, 0.05), cape=cape_cloth(woven(0x17457a, 13, folds=3), 0x5ae8e8, mark_star))
def frostfire(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.edge, top=2.07, tip=(0, 0.16), a=1.05); k.mantle(w.hood, w.edge, a=24)
    with k.on('head', 'metal') as p:
        for q in (-1, 1):  # the crescents: broad at the back of the hood, curving out and up and in again at the tips
            o = [(-0.02, -0.4), (0.2, -0.36), (0.42, -0.14), (0.5, 0.1), (0.51, 0.3), (0.42, 0.56), (0.39, 0.38), (0.32, 0.2), (0.2, 0.09), (-0.02, 0.05)]
            plaque(p, w.silver, w.vrim, [(x * q, y) for x, y in o], (0, hy + 0.36, 2.02), (1, -0.12 * q, 0), (0, 0.1, 1), HEAD, thick=0.06, rim_w=0.035, back=w.silver)
            great_horn(p, w.horn, (0.475 * q, hy + 0.35, 2.3), (0.15 * q, 0, 1), 0.48, 0.05, HEAD, curl=(-0.75 * q, 0.1, 0.35), sides=6, n=5); great_horn(p, w.horn, (0.48 * q, hy + 0.34, 2.1), (1 * q, 0, 0.35), 0.22, 0.04, HEAD, curl=(0, 0, 0.9), sides=6, n=4)
            plaque(p, w.silver, w.vrim, [(-0.06, 0.1), (0.07, 0.12), (0.06, -0.08), (0.0, -0.36), (-0.05, -0.12)], (0.36 * q, hy - 0.35, 1.64), (0.66 * -q, -0.74, 0), UP, HEAD, thick=0.03, rim_w=0.016)
        B = k.HD(0.42, 0.5, [(1.93, 0.96, 0.03), (1.86, 1.03, 0.05), (1.79, 1.04, 0.07)], -76, 76, keel=0.05, kw=40); sheet(p, w.blue, HEAD, B, ns=12, rim=w.vrim, top_rim=True, rim_w=0.018)
        for a, s in ((0, 0.085), (-24, 0.055), (24, 0.055)): emblem(p, w.pale if a else w.silver, B, 1.86, a, s * 0.8, s * 1.1, HEAD, w.vrim, out=0.02)
    k.lames(2, 0.19, w.silver, w.vrim, sleeve=w.under, m='metal'); k.cap(w.blue, w.vrim, 0.215, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the ice: a cluster of crystals, and icicles hanging off the edge
        for i, (a, y, L, r) in enumerate(((86, 0.03, 0.46, 0.085), (64, -0.11, 0.4, 0.075), (60, 0.12, 0.42, 0.08), (40, 0.0, 0.44, 0.09), (22, -0.12, 0.34, 0.07), (18, 0.11, 0.36, 0.075), (2, 0.0, 0.32, 0.07))):
            t = math.radians(a); d = V(math.cos(t), y * 2, math.sin(t)).normalized(); b = Q + V(0.02 + 0.1 * math.cos(t), y, 0.02 + 0.08 * math.sin(t)); spine_tube(p, w.ice, [b, b + d * L * 0.55, b + d * L * 0.72, b + d * L], [r * 0.7, r, r * 0.95, 0.0], SHO, sides=6)
        for a, L in ((-75, 0.2), (-45, 0.27), (-15, 0.24), (15, 0.3), (45, 0.23), (75, 0.2)): t = math.radians(a); great_horn(p, w.ice, Q + V(0.21 * math.cos(t), 0.22 * math.sin(t), -0.02), (0.35 * math.cos(t), 0.35 * math.sin(t), -1), L, 0.036, SHO, sides=5, n=3)
    with k.on('shoulders', 'glow', True, True) as p:
        for x, y, z in ((0.17, -0.17, 0.1), (0.08, 0.14, 0.26), (0.26, 0.05, 0.1)): ball(p, w.ice_g, Q + V(x, y, z), (0.03, 0.03, 0.045), SHO, rings=3, sides=6)
    k.body(w.under, pouch=w.shoe); F = k.breast(w.breast, w.hood, w.vrim, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), keel=0.012); G = k.front()
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): emblem(p, w.silver, G, 1.05, 32 * q, 0.13, 0.09, CHEST, w.vrim, out=0.025, pts=((-1 * q, -0.9), (0.1 * q, -0.8), (1 * q, 0.1), (0.8 * q, 0.9), (-0.2 * q, 0.5)))
        emblem(p, w.blue, G, 1.03, 0, 0.055, 0.13, CHEST, w.vrim, out=0.04, pts=((0, -1.3), (0.8, 0.1), (1.2, 0.9), (0, 0.6), (-1.2, 0.9), (-0.8, 0.1)))
    k.gem('chest', w.ice_g, G.at(0, *G.row_at(1.05), 0.06), (0.026, 0.018, 0.045), CHEST)
    k.robe(w.robe, None, w.hem, bottom=0.12, flare=(0.42, 0.4), hem_h=0.15, fold=0.035); k.panel(w.pale, w.vrim, w=25, bottom=0.13)
    with k.on('chest', 'glow') as p:  # the light down the front of it: a line swelling into diamonds
        D = k.BD(0.336, 0.348, [(0.68, 0.985), (0.5, 1.06), (0.13, 1.16)], -30, 30); at = lambda z: D.at(0, *D.row_at(z), 0.022)
        spine_tube(p, w.ice_g, [at(z) for z in (0.64, 0.52, 0.38, 0.2)], [0.004, 0.011, 0.012, 0.0], HIPS, sides=5)
        for z, s in ((0.53, 0.03), (0.32, 0.045)): diamond(p, w.ice_g, w.ice_g, at(z), (0, -1, 0.1), UP, s * 0.55, s * 1.9, HIPS, thick=0.02, rim_w=0.004)
        for q in (-1, 1): spine_tube(p, w.ice_g, [at(0.32), D.at(9 * q, *D.row_at(0.27), 0.022), D.at(17 * q, *D.row_at(0.17), 0.022)], [0.01, 0.01, 0.0], HIPS, sides=5)
    B = k.belt(w.blue, w.vrim, h=0.07, m='metal')
    with k.on('chest', 'metal') as p: emblem(p, w.silver, B, 0.67, 0, 0.1, 0.09, HIPS, w.vrim, out=0.035, pts=((0, -1.2), (0.6, -0.1), (1, 0.7), (0, 0.4), (-1, 0.7), (-0.6, -0.1)))
    k.glove(w.glove, w.glove, w.vrim); k.bracer(w.silver, w.vrim, x=0.62, r=0.13, w=0.09, flare=1.1, m='metal'); C = k.bracer(w.hood, w.edge, x=0.5, r=0.152, w=0.045, flare=1.12)
    k.leg('legs', w.under); k.boot(w.shoe, None, w.edge, sole=w.dark, toe=w.shoe, tip=0.03); k.cape(w.cape)


# ═════════ Faith: bare-headed under a ring of blue light, winged silver shoulders with rays about them, cream scrolls on silver-blue ═════════
_fw, _fl, _fg = 0xd4dcea, 0x5a8ab8, 0xd8c08c
@tier('priest3', glow=0x68d8ff, white=framed(worn(_fw, 1, 0.62, 1.1, 0.4), _fg, 0.06), blue=framed(flow(woven(0x3f84bc, 2, folds=2), _fg, n=2, seed=6, w=0.1, halo=0.0), _fg, 0.05), slate=woven(0x4a6078, 3, folds=5), front=framed(scrolls(woven(0x54708a, 4, folds=2), 0xe0cc98, reps=1), 0xe0cc98, 0.08), side=flow(woven(0x4a90c8, 5, folds=3), 0xe4d4a4, n=2, seed=12, w=0.13, halo=0.0, cu=3, cv=3), rim=rolled(0xdcc894), srim=rolled(0xc8d4e4), breast=framed(scrolls(worn(0xc4d0e0, 6, 0.62, 1.1, 0.4), 0x5a7a98, reps=1), _fg, 0.05), wing=fade(worn(0xa8c0dc, 7, 0.6, 1.15, 0.4), 0xf4f8ff, 0.75, 0.3), glove=hide(0x4a86b4, 8), hem=embroidered(woven(0x3a6a94, 9), 0xe0cc98, 7), under=woven(0x54708a, 10), dark=DK, orb_g=bright(0xc8f4ff), ray_g=bright(0x8ae0ff), cape=cape_cloth(woven(0x3f6e9a, 11, folds=3), 0xe4d4a4, mark_sun), shoe=hide(0x3a5a78, 12))
def faith(k, w):
    hx, hy = k.hc
    with k.on('head', 'glow') as p:  # the halo, and little licks of light off it
        n = 28; c = V(0, hy + 0.02, 2.31)
        spine_tube(p, w.ray_g, [c + V(0.27 * math.cos(t), 0.27 * math.sin(t), 0.02 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n + 1)], [0.026] * (n + 1), HEAD, sides=6)
        for i in range(10): t = 2 * math.pi * i / 10; great_horn(p, w.ray_g, c + V(0.27 * math.cos(t), 0.27 * math.sin(t), 0.015), (0.2 * math.cos(t), 0.2 * math.sin(t) + 0.1, 1), 0.2 if i % 2 else 0.13, 0.017, HEAD, curl=(0.3 * math.sin(t), 0, 0), sides=4, n=4)
    with k.on('head', 'metal') as p:  # a thin fillet at the brow, so there's something to wear
        B = k.HD(0.408, 0.445, [(1.8, 0.985), (1.77, 1.0), (1.74, 0.995)], keel=0.01); sheet(p, w.white, HEAD, B, ns=18, thick=0.012, rim=w.srim, top_rim=True, rim_w=0.01, rim_h=0.006); emblem(p, w.white, B, 1.78, 0, 0.032, 0.05, HEAD, w.srim, out=0.012)
    k.lames(3, 0.19, w.blue, w.rim, sleeve=w.slate); k.cap(w.white, w.rim, 0.24, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # wings: three broad blades by the neck swept up, three stepping down the arm
        for a, y, L, W in ((86, 0.06, 0.6, 0.13), (62, 0.02, 0.55, 0.13), (38, -0.02, 0.5, 0.12), (12, -0.04, 0.44, 0.11), (-14, 0.0, 0.36, 0.1)):
            d = V(math.cos(math.radians(a)), 0.05, math.sin(math.radians(a))).normalized(); s = V(0, -1, 0).cross(d) * -1
            plaque(p, w.wing, w.rim if a in (86, 38) else w.srim, [(0, -W * 0.6), (0.4 * L, -W), (0.78 * L, -W * 0.8), (L, W * 0.35), (0.7 * L, W * 0.5), (0.4 * L, W * 0.75), (0, W * 0.6)], Q + V(0.02, y + 0.03, 0.03), d, s, SHO, thick=0.04, rim_w=0.024)
        plaque(p, w.white, w.rim, [(x * 0.115, y * 0.115) for x, y in DISC], Q + V(0.07, -0.23, 0.05), (1, 0.3, -0.3), (0.3, 0.15, 1), SHO, thick=0.04, rim_w=0.026)
    k.gem('shoulders', w.orb_g, Q + V(0.075, -0.255, 0.05), (0.075, 0.05, 0.075), SHO, True, True, rings=6, sides=10)
    with k.on('shoulders', 'glow', True, True) as p:
        for a in (104, 84, 64, 44, 24, 4): d = V(math.cos(math.radians(a)), 0.25, math.sin(math.radians(a))).normalized(); spine_tube(p, w.ray_g, [Q + V(0, 0.14, 0.08) + d * 0.3, Q + V(0, 0.14, 0.08) + d * 0.5, Q + V(0, 0.14, 0.08) + d * (0.86 if a in (84, 44, 4) else 0.72)], [0.002, 0.011, 0.0], SHO, sides=4)
    k.body(w.under, pouch=w.shoe); F = k.breast(w.breast, w.white, w.rim, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.86, 0.99)), keel=0.015, m='metal'); G = k.front()
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): emblem(p, w.white, G, 1.04, 35 * q, 0.12, 0.1, CHEST, w.rim, out=0.025, pts=((-0.9 * q, -1), (0.4 * q, -0.7), (1 * q, 0.4), (0.4 * q, 0.9), (-0.7 * q, 0.4)))
        sheet(p, w.blue, SPINE, k.BD(0.3, 0.32, [(0.88, 1.0), (0.7, 1.0)], back=0.245), ns=18, rim=w.rim, top_rim=True, rim_w=0.018)
    k.gem('chest', w.orb_g, G.at(0, *G.row_at(1.09), 0.035), (0.032, 0.02, 0.042), CHEST)
    k.robe(w.side, None, w.hem, bottom=0.12, flare=(0.42, 0.4), hem_h=0.1, fold=0.03)
    for a in (-32, 32): k.panel(w.slate, w.rim, w=13, bottom=0.13, at=a, k=1.01, ns=4)
    k.panel(w.front, w.rim, w=17, bottom=0.12, k=1.03)
    B = k.belt(w.white, w.rim, h=0.085, m='metal')
    with k.on('chest', 'metal') as p: emblem(p, w.blue, B, 0.67, 0, 0.12, 0.1, HIPS, w.rim, out=0.035, pts=((0, -1.2), (0.5, -0.2), (1.1, 0.4), (0.4, 0.9), (0, 0.4), (-0.4, 0.9), (-1.1, 0.4), (-0.5, -0.2)))
    k.glove(w.glove, w.glove, w.srim); k.sleeve(w.white, w.under, w.hem, wide=0.19, drop=0.06); k.bracer(w.blue, w.rim, x=0.52, r=0.134, w=0.05, flare=1.12)
    k.leg('legs', w.under); k.boot(w.shoe, None, w.rim, sole=w.dark, toe=w.shoe, tip=0.03); k.cape(w.cape)


# ═════════ Plagueheart: a black hood barred with amber over goggles and green fangs, shoulders of bubbling vials, amber and sea-green running down black ═════════
_pb, _pa, _pg = 0x2a1418, 0xe08a20, 0x2c9a78
@tier('warlock3', glow=0x7aff4a, hood=hide(_pb, 1, 0.55, 1.2), amber=worn(_pa, 2, 0.55, 1.3), rim=rolled(0xe8a040), robe=flow(woven(0x22161a, 3, folds=3), _pg, n=2, seed=5, w=0.12, halo=0.15, cu=4, cv=3), stripe=chevrons(woven(0xa85818, 4, folds=2), (0x181014, _pg), n=3, w=0.16, slope=2.2), front=framed(flow(woven(0xc06818, 5, folds=2), 0x5a2a10, n=3, seed=9, w=0.1, halo=0.0), _pg, 0.1), black=framed(flow(worn(0x241a1e, 6, 0.6, 1.4), _pa, n=2, seed=14, w=0.1, halo=0.1), _pa, 0.05), green=worn(0x3ab088, 7, 0.55, 1.35), jade=framed(worn(0x2a7a60, 8), 0x181014, 0.08), violet=worn(0x5a3a6a, 9), breast=framed(chevrons(worn(0xb86a1a, 10), (0x2a1418,), n=3, w=0.12, slope=0.8), 0x2a1418, 0.05), under=woven(0x1e1418, 11), glove=hide(0x20222a, 12), dark=DK, goo_g=bright(0x9aff5a), lens_g=bright(0xffa030), hem=flames(woven(0x1a1216, 13), (_pg, 0x6ae0b0), reps=5, h=0.7), cape=cape_cloth(woven(0x26141a, 14, folds=3), _pa, mark_flame), tooth=fade(worn(0x3a8a50, 15), 0xb8ff90, 0.7))
def plagueheart(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.17, tip=(0, 0.12), deep=0.05, a=1.0, r=0.026); k.mantle(w.hood, w.rim, a=18)
    k.inside(w.dark, a=62, rows=((1.9, 0.9), (1.6, 1.0), (1.2, 0.86)))
    with k.on('head', 'metal') as p:  # the mask: amber bars from the brow down either side, round goggles, a muzzle with fangs
        plaque(p, w.amber, w.rim, [(-0.24, -0.01), (-0.1, 0.07), (0, 0.02), (0.1, 0.07), (0.24, -0.01), (0.2, -0.08), (0.05, -0.05), (0, -0.1), (-0.05, -0.05), (-0.2, -0.08)], (0, hy - 0.545, 1.83), (1, 0, 0), (0, 0.1, 1), HEAD, thick=0.035, rim_w=0.014)
        for q in (-1, 1):
            plaque(p, w.amber, w.rim, [(-0.035, 0.3), (0.045, 0.32), (0.05, 0.0), (0.02, -0.3), (-0.02, -0.3), (-0.045, 0.0)], (0.265 * q, hy - 0.475, 1.52), (0.85 * q, 0.5, 0), UP, HEAD, thick=0.03, rim_w=0.012)
            tube(p, w.amber, [(0.125 * q + 0.068 * math.cos(t), hy - 0.525, 1.68 + 0.06 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 13)], [0.021] * 13, HEAD, sides=6)
            great_horn(p, w.tooth, (0.075 * q, hy - 0.56, 1.46), (0.12 * q, -0.2, -1), 0.24, 0.036, HEAD, curl=(-0.2 * q, 0.2, 0), sides=6, n=4); great_horn(p, w.tooth, (0.15 * q, hy - 0.53, 1.47), (0.3 * q, -0.15, -1), 0.15, 0.028, HEAD, sides=6, n=3)
        M = k.HD(0.32, 0.5, [(1.58, 0.96, 0.03), (1.5, 1.04, 0.08), (1.42, 1.0, 0.07)], -44, 44, keel=0.05); sheet(p, w.black, HEAD, M, ns=8, rim=w.rim, top_rim=True, rim_w=0.016)
        tube(p, w.green, [(0.085 * math.cos(t), hy - 0.545 - 0.03 * math.sin(t), 2.0 + 0.085 * math.sin(t)) for t in np.linspace(-0.5, math.pi + 0.5, 11)], [0.012] + [0.03] * 9 + [0.012], HEAD, sides=6)
    with k.on('head', 'glow') as p:
        for q in (-1, 1): ball(p, w.lens_g, (0.125 * q, hy - 0.52, 1.68), (0.056, 0.022, 0.048), HEAD, rings=5, sides=9)
        ball(p, w.goo_g, (0, hy - 0.55, 1.985), (0.035, 0.025, 0.04), HEAD, rings=5, sides=8)
    k.lames(3, 0.19, w.black, w.rim, sleeve=w.under); k.cap(w.breast, w.rim, 0.23, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # vials: short pipes standing off the shoulder every way, bunged with something that glows
        T = ((82, -0.09, 0.3, 0.062), (78, 0.11, 0.36, 0.068), (52, 0.0, 0.34, 0.075), (40, -0.15, 0.25, 0.055), (32, 0.15, 0.3, 0.06), (10, -0.06, 0.26, 0.06), (4, 0.11, 0.22, 0.052)); ends = []
        for a, y, L, r in T:
            t = math.radians(a); d = V(math.cos(t), y * 1.8, math.sin(t)).normalized(); b = Q + V(0.02 + 0.13 * math.cos(t), y, 0.02 + 0.1 * math.sin(t)); e = b + d * L; ends.append((e, d, r))
            spine_tube(p, w.jade, [b, b + d * L * 0.5, b + d * L * 0.56, b + d * L * 0.94, e], [r * 0.8, r * 0.85, r * 1.05, r, r * 1.2], SHO, sides=8); spine_tube(p, w.rim, [b + d * L * 0.46, b + d * L * 0.58], [r * 1.18, r * 1.18], SHO, sides=8)
        plaque(p, w.black, w.rim, [(x * 0.125, y * 0.125) for x, y in DISC], Q + V(0.05, -0.23, 0.02), (1, 0.3, -0.3), (0.3, 0.15, 1), SHO, thick=0.045, rim_w=0.03)
        for a in (-40, 0, 40): t = math.radians(a); great_horn(p, w.tooth, Q + V(0.22 * math.cos(t), 0.22 * math.sin(t), -0.04), (math.cos(t), math.sin(t), -0.3), 0.2, 0.035, SHO, curl=(0, 0, 0.6), sides=5, n=3)
    with k.on('shoulders', 'glow', True, True) as p:
        for e, d, r in ends: ball(p, w.goo_g, e + d * 0.005, (r * 0.98, r * 0.98, r * 0.98), SHO, rings=4, sides=8)
        ball(p, w.goo_g, Q + V(0.055, -0.255, 0.02), (0.07, 0.04, 0.07), SHO, rings=6, sides=10)
    k.body(w.under, pouch=w.jade); F = k.breast(w.breast, w.black, w.rim, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), keel=0.012, m='metal'); G = k.front()
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): emblem(p, w.violet, G, 1.06, 24 * q, 0.06, 0.05, CHEST, w.rim, out=0.03, pts=DISC); emblem(p, w.black, G, 0.93, 36 * q, 0.08, 0.13, SPINE, w.rim, out=0.02, pts=((-0.9 * q, -0.8), (0.4 * q, -1), (1 * q, 0.6), (0.1 * q, 1), (-0.5 * q, 0.2)))
        spine_tube(p, w.green, [G.at(0, *G.row_at(z), 0.03) for z in (1.14, 1.02, 0.9, 0.76)], [0.008, 0.02, 0.024, 0.008], SPINE, sides=6)
    k.robe(w.robe, None, w.hem, bottom=0.12, flare=(0.42, 0.4), hem_h=0.17, fold=0.035); k.panel(w.front, w.rim, w=12, bottom=0.13, k=1.03)
    for a in (-29, 29): k.panel(w.stripe, w.green, w=12, bottom=0.13, at=a, k=1.015, ns=4)
    B = k.belt(w.amber, w.rim, h=0.075, m='metal')
    with k.on('chest', 'metal') as p: emblem(p, w.black, B, 0.68, 0, 0.09, 0.07, HIPS, w.rim, out=0.03, pts=DISC)
    k.gem('chest', w.goo_g, (0, -0.4, 0.68), (0.048, 0.028, 0.036), HIPS)
    k.glove(w.glove, w.glove, w.rim); C = k.bracer(w.black, w.rim, r=0.14, w=0.11, flare=1.35, m='metal')
    with k.on('hands', 'metal', True) as p:
        for x in (0.54, 0.62): ball(p, w.green, (x, 0, 1.107 + 0.15 + (0.6 - x) * 0.2), (0.032, 0.032, 0.018), la(), rings=4, sides=8)
    k.leg('legs', w.under); k.boot(w.glove, None, w.rim, sole=w.dark, toe=w.breast, tip=0.05, m='metal'); k.cape(w.cape)


# ═════════ The Earthshatterer: a closed iron-red helm of upright horns with fire behind it, a molten orb ringed in spikes on each shoulder, runes of lava round the hem ═════════
_eb, _er, _el = 0x7c2a16, 0xa8421c, 0xff8a20
def handprints(base, c, reps=3):
    """Marks like a splayed hand daubed round it, over a jagged line."""
    t = hexc(c)
    def fn(u, v):
        x = (((u * reps) % 1) - 0.5) * 2.2; y = (v - 0.52) * 2.6; m = np.hypot(x / 0.24, (y + 0.12) / 0.3) < 1
        for a, L in ((-1.05, 0.5), (-0.5, 0.72), (0.0, 0.8), (0.5, 0.72), (1.05, 0.5)): s, c_ = math.sin(a), math.cos(a); r = x * s + (y + 0.05) * c_; q = np.abs(x * c_ - (y + 0.05) * s); m = m | ((r > 0) & (r < L) & (q < 0.075))
        z = np.abs(((u * reps * 3) % 1) - 0.5) * 0.16; line = (np.abs(v - 0.06 - z) < 0.035) | (np.abs(v - 0.9 + z) < 0.03); m = (m | line) * 1.0
        return base(u, v) * (1 - m) + t[None, None] * m * (0.75 + 0.35 * v)
    return fn
@tier('shaman3', glow=0xff7a18, plate=framed(rock(_er, 0xff7a20, 1, 0.5), 0xd8904a, 0.05), iron=worn(_er, 2, 0.5, 1.2), rim=rolled(0xd08848), horn=fade(worn(0x6a2012, 3, 0.55, 1.2), 0xf0a050, 0.9, 0.35), tan=worn(0xc8884a, 4, 0.6, 1.2), robe=chevrons(scales(0x6a1e10, 0x9a3a1a, 7, 9), (0xc05a20,), n=2, w=0.03, slope=0.6, reps=4), hem=handprints(rock(0x5e1a0e, None, 5), 0xffa030), breast=framed(flames(rock(_er, 0xff8a28, 6, 0.6), (0xd8641a, 0xffc040), reps=4, h=0.32), 0xd8904a, 0.045), under=hide(0x4a160c, 7), edge=piping(0xb8743a), orb_g=lambda u, v: hexc(0xffa030)[None, None] * (0.55 + 0.75 * value(u, v, 6, 6, 8)), eye_g=bright(0xffb040), belt=framed(handprints(hide(0x5a2414, 9), 0xf09a30, 4), 0xc8884a, 0.08), dark=DK, glove=hide(0x5e2a18, 10), front=framed(handprints(rock(0x6a2010, 0xff7a20, 11, 0.5), 0xffa030, 1), 0xc8884a, 0.06), cape=cape_cloth(woven(0x5a1a0e, 12, folds=3), 0xf09030, mark_flame))
def earthshatterer(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.iron, top=2.14, low=1.8, keel=0.03); k.sides(p, w.plate, a=74, rim=w.rim)
        B = k.HD(0.45, 0.505, [(1.97, 0.9), (1.86, 1.03, 0.04), (1.755, 1.06, 0.09)], -94, 94, keel=0.11, kw=45); sheet(p, w.iron, HEAD, B, ns=14, rim=w.rim, top_rim=True, rim_w=0.024)
        for q in (-1, 1):
            F = k.HD(0.455, 0.515, [(1.66, 1.05, 0.05), (1.52, 1.08, 0.08), (1.38, 1.02, 0.07), (1.22, 0.86, 0.02)], *sorted((q * 13, q * 94)), keel=0.09, kw=60); sheet(p, w.plate, HEAD, F, ns=8, rim=w.rim, top_rim=True, rim_w=0.024)
            jags(p, w.tan, F, 1.23, [(q * 22, 0.12), (q * 44, 0.1)], 0.1, 0.12, HEAD, d=(-1, 0.2), t=0.03)
            for (x, y, L, r, d, cu) in ((0.2, -0.14, 0.62, 0.08, (0.35, -0.05, 1), (0.15, 0, 0.3)), (0.36, 0.05, 0.5, 0.075, (0.8, 0.0, 0.9), (-0.35, 0, 0.8)), (0.13, 0.2, 0.42, 0.06, (0.2, 0.3, 1), (0, 0.3, 0))): great_horn(p, w.horn, (x * q, hy + y, 2.0), (d[0] * q, d[1], d[2]), L, r, HEAD, curl=(cu[0] * q, cu[1], cu[2]), sides=7, n=6)
        plaque(p, w.tan, w.rim, [(-0.05, -0.1), (0, -0.26), (0.05, -0.1), (0.075, 0.05), (0.035, 0.24), (0, 0.42), (-0.035, 0.24), (-0.075, 0.05)], (0, hy - 0.565, 1.87), (1, 0, 0), (0, 0.3, 1), HEAD, thick=0.055, rim_w=0.018)
    k.inside(w.dark)
    with k.on('head', 'glow') as p:
        for q in (-1, 1): spine_tube(p, w.eye_g, [V(0.07 * q, hy - 0.52, 1.69), V(0.16 * q, hy - 0.505, 1.71), V(0.27 * q, hy - 0.45, 1.75)], [0.01, 0.034, 0.008], HEAD, sides=6)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.under, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # broad slabs with stepped edges, and on them a socket ringed with spikes
        for i, r in enumerate((0.35, 0.29)):
            S_ = Sheet(Q + AX * (0.075 * i - 0.02), AX, FRONT, r, r * 1.05, [(r * 0.42, 0.5), (r * 0.36, 0.8), (r * 0.16, 1.0), (-r * 0.12, 1.12), (-r * 0.3, 1.16)], 0, 360)
            sheet(p, w.plate, SHO, S_, ns=8, rim=w.rim, rim_w=0.036, rim_h=0.018, cap=r * 0.44)
            jags(p, w.iron, S_, -r * 0.24, [(a, 0.17 - 0.04 * i) for a in (-68, -23, 23, 68)], 0.2, 0.12, SHO, d=(1, 0.35), t=0.05)
        c = Q + V(0.1, -0.02, 0.17); ax = V(0.35, -0.3, 1).normalized(); e1 = ax.cross(V(0, 1, 0)).normalized(); e2 = ax.cross(e1)
        spine_tube(p, w.tan, [c + (e1 * math.cos(t) + e2 * math.sin(t)) * 0.175 - ax * 0.03 for t in np.linspace(0, 2 * math.pi, 17)], [0.04] * 17, SHO, sides=7)
        for i in range(9):
            t = 2 * math.pi * i / 9; o = e1 * math.cos(t) + e2 * math.sin(t); great_horn(p, w.horn, c + o * 0.18 - ax * 0.03, o * 0.9 + ax * 0.55, 0.32 if i % 2 == 0 else 0.22, 0.045, SHO, curl=ax * 1.1 - o * 0.3, sides=6, n=5)
    k.gem('shoulders', w.orb_g, c + ax * 0.02, (0.145, 0.145, 0.145), SHO, True, True, rings=8, sides=14)
    k.body(w.under, pouch=w.glove); F = k.breast(w.breast, w.plate, w.rim, rows=((1.2, 0.8), (1.11, 0.97), (1.0, 1.05), (0.88, 1.01)), m='metal', collar=w.iron); G = k.front()
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): emblem(p, w.iron, G, 1.05, 34 * q, 0.13, 0.085, CHEST, w.rim, out=0.03, pts=((-1 * q, -1), (-0.1 * q, -0.6), (0.1 * q, -0.9), (1 * q, 0.2), (0.7 * q, 0.9), (-0.6 * q, 0.6)))
        sheet(p, w.plate, SPINE, k.BD(0.302, 0.322, [(0.88, 1.0), (0.7, 1.0)], back=0.245), ns=18, rim=w.rim, rim_w=0.016)
    k.gem('chest', w.eye_g, G.at(0, *G.row_at(1.04), 0.045), (0.05, 0.028, 0.065), CHEST)
    k.robe(w.robe, None, w.hem, bottom=0.12, flare=(0.42, 0.4), hem_h=0.34, fold=0.03); k.panel(w.front, w.rim, w=20, bottom=0.2, k=1.01)
    B = k.belt(w.belt, w.rim, h=0.11, m='metal')
    with k.on('chest', 'metal') as p: emblem(p, w.tan, B, 0.68, 0, 0.09, 0.085, HIPS, w.rim, out=0.03, pts=DISC)
    k.gem('chest', w.eye_g, (0, -0.4, 0.68), (0.042, 0.024, 0.042), HIPS)
    k.glove(w.glove, w.iron, w.rim, m='metal'); C = k.bracer(w.belt, w.rim, r=0.165, w=0.12, flare=1.12, m='metal', rim_w=0.036)
    k.leg('legs', w.under); k.boot(w.glove, w.iron, w.rim, 1.15, sole=w.dark, toe=w.iron, tip=0.05, m='metal'); k.cape(w.cape)
