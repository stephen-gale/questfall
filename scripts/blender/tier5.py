# Tier 5 (Nether Rift LX's): Destroyer, Crystalforge, Deathmantle, Rift Stalker, Nordrassil, Tirisfal, Avatar, Corruptor and
# Cataclysm (tiers.py builds them; tierkit.py and tierkin.py have the parts).
from tierkin import *
SETS = {}; tier = register(SETS)


# ═════════ Destroyer: black plate licked with orange fire, two tall curved horns, a great axe-blade of a fan behind each burning shoulder ═════════
_k, _o = 0x2e2830, 0xf07a18
@tier('knight5', glow=0xff9020, plate=framed(flames(worn(_k, 1, 0.55, 1.3), (_o, 0xffb840), reps=2, h=0.45), 0xb05a20, 0.05), fire=framed(flow(worn(0xc4561a, 2, 0.5, 1.2), 0xffb050, n=2, seed=4, w=0.09, halo=0.0), 0xe89048, 0.05), black=framed(edged(worn(_k, 3, 0.6, 1.4)), 0x8a5030, 0.05), rim=rolled(0xd07a34), horn=ringed(0x3a323a, 0x18141a, 9), blade=framed(worn(0x3a3440, 4, 0.55, 1.4), _o, 0.07, 0.012), under=worn(0x241e24, 5), glove=worn(0x342c34, 6, 0.6, 1.3), dark=DK, breast=framed(flames(worn(0xc05a1c, 7, 0.55, 1.2), (0xffa030, 0xffe080), reps=2, h=0.7), 0xffb058, 0.05), eye_g=bright(0xffc060), fire_g=lambda u, v: hexc(0xff7a10)[None, None] * (1.2 - 0.6 * v), blue=worn(0x6a9ae8, 8, 0.6, 1.4), mail=scales(0x2a242a, 0x6a4a3a, 9, 7), cape=cape_cloth(woven(0x2a2028, 9, folds=3), _o, mark_flame))
def destroyer(k, w):
    hx, hy = k.hc
    B, F = helm(k, w.black, w.rim, cheek=w.black, dark=w.dark, brow=w.fire, open_=16, keel=0.12)
    with k.on('head', 'metal') as p:
        for q in (-1, 1): great_horn(p, w.horn, (0.25 * q, hy - 0.12, 1.98), (0.75 * q, 0.0, 0.75), 0.86, 0.105, HEAD, curl=(-1.2 * q, -0.1, 1.0), sides=9, n=9, power=0.55, bands=((0.08, w.rim, 1.2, 0.07),))
        plaque(p, w.fire, w.rim, [(-0.045, -0.24), (0.045, -0.24), (0.07, 0.04), (0.14, 0.2), (0, 0.14), (-0.14, 0.2), (-0.07, 0.04)], (0, hy - 0.58, 1.72), (1, 0, 0), (0, 0.12, 1), HEAD, thick=0.045, rim_w=0.016)
        for q in (-1, 1): jags(p, w.black, F[0 if q < 0 else 1], 1.22, [(q * 26, 0.14), (q * 50, 0.12)], 0.1, 0.13, HEAD, d=(-1, 0.2), t=0.035)
    eyes(k, w.eye_g, r=0.04)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.fire, w.rim, 0.25, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the axe's crescent, edge outward, standing behind the shoulder
        plaque(p, w.blade, w.rim, [(-0.12, -0.12), (-0.05, 0.24), (0.06, 0.58), (0.3, 0.52), (0.5, 0.28), (0.56, 0.0), (0.5, -0.26), (0.38, -0.42), (0.28, -0.2), (0.08, -0.14)], Q + V(0.02, 0.17, 0.08), (1, 0.16, 0), UP, SHO, thick=0.055, rim_w=0.045)
        for a, L in ((-50, 0.24), (0, 0.28), (50, 0.22)): t = math.radians(a); great_horn(p, w.horn, Q + V(0.17 * math.cos(t), 0.2 * math.sin(t), 0.0), (math.cos(t), math.sin(t), 0.2), L, 0.06, SHO, curl=(0, 0, 0.7), sides=6, n=4)
    with k.on('shoulders', 'glow', True, True) as p:
        for x, y, L in ((-0.05, 0.0, 0.32), (0.05, 0.06, 0.4), (0.02, -0.08, 0.28), (0.13, 0.0, 0.26)): great_horn(p, w.fire_g, Q + V(x, y, 0.1), (0.15, 0.1, 1), L, 0.06, SHO, curl=(0.5 if x < 0 else -0.5, 0, 0.2), sides=6, n=6)
    F, G, B = trunk(k, w, waist=w.black, wrim=w.rim, collar=w.black, belt=w.fire, skirt=[w.black, w.plate, w.black], L=0.25)
    with k.on('chest', 'metal') as p:
        emblem(p, w.black, G, 1.0, 0, 0.13, 0.15, CHEST, w.rim, out=0.03, pts=CREST); emblem(p, w.blue, G, 1.03, 0, 0.05, 0.06, CHEST, w.rim, out=0.05, pts=DISC)
    with k.on('chest') as p: sheet(p, w.mail, HIPS, k.BD(0.32, 0.335, [(0.66, 1.0), (0.5, 1.1), (0.42, 1.15)], -26, 26), ns=8, rim=w.rim, rim_w=0.016)
    badge(k, w, B, w.black, pts=CREST, r=(0.11, 0.09)); limbs(k, w, brac=w.plate, thigh=w.plate, knee=w.fire, greave=w.plate, plates=w.glove, kk=1.22, r=0.15, flare=1.35); k.cape(w.cape)


# ═════════ Crystalforge: plate cut from lavender crystal, a smooth closed visor, shards adrift over the shoulders ═════════
_l, _lb, _ls = 0x8a6ae0, 0x3a5ad8, 0xb8a8d8
def facets(c, hi, n=5, seed=71):
    """Cut crystal: flat facets, each its own shade, lit along their edges."""
    a, b = hexc(c), hexc(hi); g = np.random.default_rng(seed); P = g.random((n * n, 2)); S = g.uniform(0.55, 1.2, n * n)
    def fn(u, v):
        d = np.stack([np.abs(u - x) + np.abs(v - y) * 0.8 for x, y in P]); i = np.argsort(d, axis=0); d0 = np.take_along_axis(d, i[:1], 0)[0]; d1 = np.take_along_axis(d, i[1:2], 0)[0]; e = np.exp(-((d1 - d0) / 0.022) ** 2)
        return a[None, None] * S[i[0]] * (0.75 + 0.45 * v) * (1 - e) + b[None, None] * e
    return fn
@tier('paladin5', glow=0xd0b8ff, plate=framed(facets(_l, 0xd8c8ff, 4), _ls, 0.06), rim=rolled(0xa898c8), steel=framed(edged(worn(0x7a6e98, 1)), _ls, 0.05), blue=framed(facets(_lb, 0x9ab8ff, 3, 5), _ls, 0.08), breast=framed(chevrons(facets(0x9a7aee, 0xe0d4ff, 4, 9), (0x4a5ad8,), n=2, w=0.1, slope=0.9), _ls, 0.06), under=worn(0x3a2e68, 2), glove=worn(0x5a4e80, 3, 0.6, 1.3), dark=DK, shard_g=lambda u, v: hexc(0xe0d0ff)[None, None] * (0.7 + 0.4 * v), eye_g=bright(0xf0e8ff), cape=cape_cloth(woven(0x4a3a9a, 4, folds=3), 0xd0c4f0, mark_diamonds))
def crystalforge(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:  # smooth facets drawn up to a point, a visor meeting in a ridge down the middle
        k.sides(p, w.plate, a=76, rim=w.rim); S_ = k.HD(0.445, 0.49, [(2.2, 0.2, 0.1), (2.1, 0.56, 0.07), (1.98, 0.85, 0.04), (1.82, 1.03)], 0, 360, keel=0.05, kw=50); sheet(p, w.plate, HEAD, S_, ns=12, rim=w.rim, rim_w=0.026, cap=2.25)
        for q in (-1, 1):
            sheet(p, w.plate, HEAD, k.HD(0.45, 0.51, [(1.68, 1.05, 0.09), (1.5, 1.07, 0.11), (1.34, 0.98, 0.07), (1.2, 0.8, 0.02)], *sorted((q * 1, q * 94)), keel=0.12, kw=50), ns=7, rim=w.rim, top_rim=True, rim_w=0.022)
            plaque(p, w.blue, w.rim, [(-0.05, 0.16), (0.09, 0.22), (0.07, -0.1), (0, -0.2), (-0.05, -0.05)], (0.4 * q, hy - 0.26, 1.72), (0.62 * -q, -0.78, 0), UP, HEAD, thick=0.05, rim_w=0.018)
        plaque(p, w.blue, w.rim, [(-0.05, -0.14), (0.05, -0.14), (0.08, 0.06), (0, 0.34), (-0.08, 0.06)], (0, hy - 0.53, 1.92), (1, 0, 0), (0, 0.38, 1), HEAD, thick=0.05, rim_w=0.018)
    k.inside(w.dark); eyes(k, w.eye_g, z=1.715, r=0.03, up=0.04)
    k.lames(3, 0.2, w.steel, w.rim, sleeve=w.under, m='metal'); k.cap(w.plate, w.rim, 0.3, m='metal', ns=10); k.cap(w.blue, w.rim, 0.21, m='metal', ns=10, q=Q + AX * 0.1)
    with k.on('shoulders', 'glow', True, True) as p:
        for x, y, z, L, t in ((0.0, 0.05, 0.36, 0.26, -0.3), (0.16, 0.0, 0.4, 0.3, 0.2), (0.31, 0.03, 0.3, 0.24, 0.7), (0.4, 0.0, 0.13, 0.18, 1.2), (0.08, -0.14, 0.27, 0.14, 0.1), (0.24, -0.13, 0.2, 0.12, 0.6)):  # shards, each a long double point
            d = V(t, 0, 1).normalized(); spine_tube(p, w.shard_g, [Q + V(x, y, z) - d * L * 0.4, Q + V(x, y, z) + d * L * 0.08, Q + V(x, y, z) + d * L * 0.6], [0.012, L * 0.2, 0.0], SHO, sides=5)
    F, G, B = trunk(k, w, waist=w.steel, wrim=w.rim, collar=w.steel, belt=w.steel, skirt=[w.plate, w.blue, w.plate], L=0.23)
    with k.on('chest', 'metal') as p: emblem(p, w.blue, G, 0.96, 0, 0.09, 0.17, CHEST, w.rim, out=0.03, pts=SHIELD)
    badge(k, w, B, w.blue, pts=((0, -1.3), (0.9, 0), (0, 1), (-0.9, 0)), r=(0.09, 0.1)); limbs(k, w, brac=w.plate, thigh=w.plate, knee=w.steel, plates=w.glove, kk=1.25, r=0.15, bflare=1.4); k.cape(w.cape)


# ═════════ Deathmantle: a charcoal hood over a bone mask with violet eyes, ribs of dark horn curled up off the shoulders, little violet skulls ═════════
_dc, _dp, _db = 0x3c3a40, 0xc050d8, 0xc8c0b0
@tier('rogue5', glow=0xe060ff, hood=hide(0x3a383c, 1, 0.55, 1.15), rim=rolled(0x6a6470), plate=framed(worn(_dc, 2, 0.5, 1.35), 0x6e6874, 0.055), mask=bone(_db, 3), rib=fade(ringed(0x4a4650, 0x242028, 8), 0x9a86a4, 0.75, 0.3), breast=framed(panel(hide(0x3e3a42, 4, 0.55, 1.2), stitch=0), 0x6e6874, 0.05), under=hide(0x242226, 5), glove=hide(0x2c2a30, 6), dark=DK, violet=worn(_dp, 7, 0.55, 1.4), eye_g=bright(0xe880ff), boot=framed(chevrons(hide(0x36333a, 8), (0x7a4a88,), n=3, w=0.08, slope=0.7), 0x6e6874, 0.06), cape=cape_cloth(woven(0x2a282e, 9, folds=3), 0x9a4ab0, mark_skull))
def deathmantle(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.14, tip=(0, 0.18), deep=0.04, a=1.0, r=0.026); k.mantle(w.hood, w.rim, a=16, rows=((1.32, 0.94), (1.2, 1.06), (1.04, 1.24))); k.inside(w.dark, a=62, rows=((1.9, 0.9), (1.6, 1.0), (1.2, 0.86)))
    with k.on('head') as p:  # the death's head: a brow, sockets left dark, cheeks, long teeth
        M = k.HD(0.36, 0.49, [(1.6, 1.0, 0.03), (1.5, 1.0, 0.05), (1.36, 0.84, 0.04), (1.24, 0.64, 0.02)], -42, 42, keel=0.04); sheet(p, w.mask, HEAD, M, ns=8, thick=0.03)
        plaque(p, w.mask, w.mask, [(-0.23, 0.02), (-0.14, -0.05), (-0.04, -0.03), (-0.035, -0.2), (0.035, -0.2), (0.04, -0.03), (0.14, -0.05), (0.23, 0.02), (0.17, 0.2), (0, 0.24), (-0.17, 0.2)], (0, hy - 0.475, 1.76), (1, 0, 0), (0, 0.12, 1), HEAD, thick=0.045, rim_w=0.01, rim_h=0.004)
        for a in (-20, -12, -4, 4, 12, 20): spine_tube(p, w.dark, [M.at(a, *M.row_at(1.45), 0.008), M.at(a * 0.85, *M.row_at(1.28), 0.008)], [0.009, 0.004], HEAD, sides=4)
    eyes(k, w.eye_g, z=1.65, x=(0.07, 0.125, 0.19), r=0.034, up=0.03, y=0.47)
    k.lames(3, 0.19, w.plate, w.rim, sleeve=w.under); C = k.cap(w.plate, w.rim, 0.25)
    with k.on('shoulders', 'matte', True, True) as p:  # the ribs, in two rows, curling up and in
        for y, L, x in ((-0.17, 0.42, 0.1), (-0.06, 0.58, 0.14), (0.06, 0.66, 0.15), (0.17, 0.54, 0.12)): great_horn(p, w.rib, Q + V(x, y, 0.0), (1.0, y * 1.4, 0.15), L, 0.075, SHO, curl=(-1.0, 0, 1.7), sides=7, n=8, squash=(0.7, 1.0), power=0.6)
        for y, L in ((-0.1, 0.36), (0.05, 0.42)): great_horn(p, w.rib, Q + V(-0.02, y, 0.1), (0.7, y, 0.6), L, 0.055, SHO, curl=(-0.6, 0, 1.3), sides=6, n=6)
        for a in (-60, -20, 20): t = math.radians(a); ball(p, w.rib, Q + V(0.24 * math.cos(t), 0.26 * math.sin(t), -0.02), (0.045, 0.045, 0.045), SHO, rings=4, sides=7)
    F, G, B = trunk(k, w, m='matte', waist=w.plate, wrim=w.rim, collar=w.hood, belt=w.glove, skirt=[w.plate, w.breast, w.plate], L=0.22)
    with k.on('chest') as p: skull3(p, w.violet, w.dark, G.at(0, *G.row_at(1.03), 0.02), 0.8, CHEST, n=(0, -1, 0.05), eyes=w.dark)
    badge(k, w, B, w.plate, pts=SHIELD, m='matte'); C, N = limbs(k, w, m='matte', brac=w.boot, back=w.plate, thigh=w.boot, knee=w.plate, greave=w.boot, toe=w.plate, r=0.142, flare=1.4, bflare=1.4)
    with k.on('hands', 'matte', True) as p: skull3(p, w.violet, w.dark, (0.6, -0.03, 1.107 + 0.155), 0.42, la(), n=(0, -0.55, 1), up=(1, 0, 0), eyes=w.dark)
    with k.on('feet', 'matte', True) as p: skull3(p, w.violet, w.dark, N.at(0, *N.row_at(0.29), 0.02), 0.5, ll(), eyes=w.dark)
    k.cape(w.cape)


# ═════════ Rift Stalker: a horned beast's bare skull over blue mail, tusks and jagged bone bristling from shoulders that crackle with cyan ═════════
_rb, _rg, _rn = 0x2a4eb0, 0xb88a44, 0xe0d4b8
@tier('archer5', glow=0x50f0ff, skull=bone(_rn, 1), rim=rolled(_rg), horn=fade(ringed(0x9a6a34, 0x5a3a1c, 9), 0xe8d0a0, 0.8), plate=framed(edged(worn(_rb, 2, 0.55, 1.25)), _rg, 0.06), mail=scales(0x24407e, 0x5a84d8, 10, 8), mailb=scales(0x4a4a58, 0x8a8a98, 9, 7), gold=worn(_rg, 3, 0.55, 1.2), breast=framed(scales(0x2e58c0, 0x80a8f0, 8, 6), _rg, 0.055), under=hide(0x1e2a50, 4), glove=hide(0x3a3a4c, 5), dark=DK, tooth=bone(0xf0e8d4, 6), eye_g=bright(0x90ffff), bolt_g=bright(0x80f4ff), belt=hide(0x5a4030, 7), cape=cape_cloth(woven(0x1e3678, 8, folds=3), _rg, mark_diamonds))
def rift_stalker(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p: k.sides(p, w.plate, a=72, rim=w.rim); k.skullcap(p, w.mail, top=2.1, low=1.8); [plaque(p, w.gold, w.rim, [(-0.07, 0.2), (0.08, 0.18), (0.06, -0.1), (0, -0.28), (-0.06, -0.1)], (0.385 * q, hy - 0.27, 1.52), (0.64 * -q, -0.77, 0), UP, HEAD, thick=0.04, rim_w=0.018) for q in (-1, 1)]
    beast(k, 'head', (0, hy - 0.26, 1.87), (0, -1, -0.36), UP, 1.62, w.skull, w.skull, w.eye_g, w.tooth, None, HEAD, snout=0.75, open_=0.55, mirror=False, stand=False, teeth=4, brow=w.skull, width=1.12, m='matte', horns=(((1.0, 0.25, 0.1), 0.62, 0.085, (-0.65, 1.5, -0.1), w.horn), ((0.5, 1.0, 0.1), 0.24, 0.045, (0, 0.6, 0), w.tooth)))
    k.inside(w.dark, a=72, rows=((1.95, 0.92), (1.7, 1.0), (1.45, 1.0))); visor(k, w.breast, w.rim, z=(1.56, 1.46, 1.34, 1.2), a=74, keel=0.06)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.mail, m='metal'); C = k.cap(w.plate, w.rim, 0.26, m='metal')
    with k.on('shoulders', 'matte', True, True) as p:  # jagged bone standing round the light, a great tusk swept out below it
        for x, y, L, t in ((-0.08, -0.05, 0.46, -0.05), (0.05, 0.12, 0.56, 0.15), (0.17, 0.08, 0.46, 0.4), (0.12, -0.14, 0.34, 0.3)): plaque(p, w.skull, w.skull, [(-0.075, -0.05), (0.075, -0.05), (0.1, L * 0.35), (0.03, L * 0.5), (0.05, L), (-0.05, L * 0.62), (-0.09, L * 0.4)], Q + V(x, y, 0.1), (1, 0.15, 0), (t, 0, 1), SHO, thick=0.055, rim_w=0.012, rim_h=0.005)
        great_horn(p, w.horn, Q + V(0.12, -0.02, -0.06), (1.0, -0.1, -0.35), 0.68, 0.095, SHO, curl=(-0.3, 0, 1.7), sides=8, n=9, power=0.6)
        great_horn(p, w.horn, Q + V(0.08, -0.2, -0.02), (0.9, -0.5, -0.2), 0.42, 0.06, SHO, curl=(-0.2, 0, 1.4), sides=7, n=7)
    k.gem('shoulders', w.gold, Q + V(0.08, -0.255, 0.03), (0.085, 0.03, 0.085), SHO, True, True, m='metal'); k.gem('shoulders', w.bolt_g, Q + V(0.082, -0.28, 0.03), (0.045, 0.024, 0.045), SHO, True, True)
    with k.on('shoulders', 'glow', True, True) as p:
        for x0, y in ((0.02, 0.0), (0.16, 0.02)): spine_tube(p, w.bolt_g, [Q + V(x0 + dx, y, 0.12 + dz) for dx, dz in ((0, 0), (0.07, 0.09), (0.0, 0.15), (0.09, 0.26), (0.05, 0.36))], [0.016, 0.024, 0.02, 0.02, 0.0], SHO, sides=4)
    F, G, B = trunk(k, w, waist=w.mailb, wrim=w.rim, collar=w.plate, belt=w.belt, skirt=[w.plate, w.mail, w.plate], L=0.23)
    with k.on('chest', 'metal') as p: emblem(p, w.gold, G, 1.04, 0, 0.13, 0.12, CHEST, w.rim, out=0.03, pts=CREST)
    k.gem('chest', w.bolt_g, G.at(0, *G.row_at(1.03), 0.05), (0.03, 0.02, 0.05), CHEST); badge(k, w, B, w.gold, pts=DISC)
    C, N = limbs(k, w, brac=w.plate, thigh=w.mail, knee=w.gold, greave=w.plate, toe=w.plate, cuff=w.gold, r=0.142)
    with k.on('hands', 'matte', True) as p: jags(p, w.tooth, C, 0.09, [(-40, 0.1), (0, 0.16), (40, 0.1)], 0.1, 0.07, la(), d=(1, 0.7), t=0.035)
    k.cape(w.cape)


# ═════════ Nordrassil: woven boughs in bud, small antlers about a violet stone, shoulders of branches with violet light among the twigs, a skirt of bark over moss ═════════
_nb, _ng, _nu = 0x6e4a26, 0x4c6a1e, 0xb040ff
@tier('druid5', glow=0xc050ff, bark=framed(rock(_nb, None, 1), 0xa07838, 0.05), bough=rock(0x7a522c, None, 2, 1.2), moss=leaves(_ng, 0x8aa83a, 4, 5), rim=rolled(0xa87e3c), carved=framed(scrolls(worn(0x7e5830, 3, 0.55, 1.15), 0xc8a050, reps=1), 0xa07838, 0.06), robe=flow(woven(_ng, 4, folds=4), 0x8a6a30, n=2, seed=6, w=0.14, halo=0.0), hem=framed(scrolls(hide(0x5c3e20, 5), 0xb89040, reps=6), 0xa07838, 0.1), front=framed(rock(0x5e4024, None, 6), 0xb89040, 0.08), feather=leaves(0x4a3c2e, 0x7a6850, 3, 6), under=woven(0x34481a, 7), glove=hide(0x4e341e, 8), dark=DK, gem_g=bright(0xd070ff), twig_g=fade(bright(0x8a30e0), 0xe090ff, 0.5), leaf=leaves(0x4a8a24, 0x9ad048, 2, 3), cape=cape_cloth(leaves(0x3a5218, 0x6a8a30, 4, 6), 0xa87e3c, mark_leaf))
def nordrassil(k, w):
    hx, hy = k.hc
    circlet(k, w.carved, w.rim, None, z=1.85, h=0.05)
    with k.on('head') as p:
        for q in (-1, 1):
            pts = great_horn(p, w.bough, (0.2 * q, hy - 0.32, 1.92), (0.7 * q, -0.15, 0.8), 0.44, 0.05, HEAD, curl=(-0.6 * q, 0.1, 1.0), sides=7, n=6, power=0.45); great_horn(p, w.bough, pts[3], (0.9 * q, 0, 0.5), 0.2, 0.032, HEAD, sides=6, n=3); great_horn(p, w.bough, pts[2], (-0.4 * q, -0.2, 1), 0.18, 0.03, HEAD, sides=6, n=3)
            for a, z, L in ((60, 1.9, 0.26), (85, 1.92, 0.32), (112, 1.92, 0.3)): t = math.radians(a); blade_geo(p, w.leaf, V(0.44 * math.sin(t) * q, hy - 0.46 * math.cos(t), z), V(math.sin(t) * q, -math.cos(t) * 0.7, 0.5), V(0, 0.3, 1), L, 0.13, t=0.025, bones=HEAD)
        plaque(p, w.carved, w.rim, [(0, -0.16), (0.1, 0.0), (0.06, 0.16), (0, 0.1), (-0.06, 0.16), (-0.1, 0.0)], (0, hy - 0.5, 1.88), (1, 0, 0), (0, 0.22, 1), HEAD, thick=0.04, rim_w=0.018)
    k.gem('head', w.gem_g, (0, hy - 0.535, 1.89), (0.05, 0.03, 0.07), HEAD)
    k.lames(2, 0.2, w.bark, w.rim, sleeve=w.moss); k.cap(w.carved, w.rim, 0.28, deep=0.3); k.cap(w.bark, w.rim, 0.19, q=Q + AX * 0.1)
    with k.on('shoulders', 'matte', True, True) as p:  # boughs reaching out and up, forked
        for a, y, L in ((68, 0.08, 0.6), (40, 0.14, 0.62), (14, 0.05, 0.56), (28, -0.12, 0.44)):
            t = math.radians(a); pts = great_horn(p, w.bough, Q + V(0.05, y, 0.08), (math.cos(t), y, math.sin(t)), L, 0.05, SHO, curl=(0.0, 0, 0.8), sides=6, n=6, power=0.5)
            for i, s in ((2, -0.7), (3, 0.9), (4, -0.8)): great_horn(p, w.bough, pts[i], (math.cos(t + s), y, math.sin(t + s)), 0.17, 0.028, SHO, curl=(0, 0, 0.6), sides=5, n=3)
        for a in (-60, -25, 10, 45): t = math.radians(a); blade_geo(p, w.leaf, Q + V(0.22 * math.cos(t), 0.26 * math.sin(t), -0.02), V(math.cos(t), math.sin(t), -0.7), V(-math.sin(t), math.cos(t), 0), 0.22, 0.13, t=0.025, bones=SHO)
    with k.on('shoulders', 'glow', True, True) as p:
        for a, L in ((78, 0.4), (54, 0.46), (30, 0.46), (6, 0.36)): t = math.radians(a); great_horn(p, w.twig_g, Q + V(0.08, 0.06, 0.1), (math.cos(t), 0.0, math.sin(t)), L, 0.04, SHO, curl=(0, 0, 0.5), sides=5, n=5)
    F, G, B = trunk(k, w, m='matte', breast=w.moss, back=w.bark, collar=w.carved, belt=w.carved, h=0.1, rows=((1.2, 0.8), (1.12, 0.96), (1.0, 1.04), (0.86, 1.0)))
    with k.on('chest') as p:
        for q in (-1, 1): emblem(p, w.carved, G, 1.0, 34 * q, 0.1, 0.17, CHEST, w.rim, out=0.03, pts=((-0.9 * q, -1), (0.6 * q, -0.7), (1 * q, 0.7), (0.0, 1), (-0.7 * q, 0.3)))
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.06), 0.04), (0.035, 0.024, 0.05), CHEST); badge(k, w, B, w.bark, pts=SHIELD, r=(0.11, 0.12), m='matte')
    gown(k, w, w.robe, w.hem, front=w.front, fw=18, side=w.feather, sa=38, sw=14, brac=w.bark, back=w.bark, hem_h=0.17, shoe=w.carved); k.cape(w.cape)


# ═════════ Tirisfal: crimson under brown leather edged in steel, a cowl bound across one eye, great round shoulders scored with burning runes ═════════
_tr, _tb, _ts = 0xb01c18, 0x5e4638, 0xa89c98
@tier('mage5', glow=0xff3020, red=framed(flow(worn(_tr, 1, 0.5, 1.2), 0x3a0c0c, n=3, seed=12, w=0.1, halo=0.0), 0x6a5a54, 0.06), hood=woven(0x4e3a32, 2, folds=3), wrap=framed(chevrons(woven(_tr, 3, folds=1), (0xf08060,), n=2, w=0.08, slope=0.0), 0x3a1414, 0.12), rim=rolled(_ts), brown=framed(hide(_tb, 4), _ts, 0.05), robe=woven(_tr, 5, folds=4), hem=framed(scrolls(woven(0x4c3a34, 6), _ts, reps=6), _ts, 0.1), front=framed(chevrons(hide(0x54403a, 7), (_ts,), n=2, w=0.07, slope=-1.1), _ts, 0.07), under=woven(0x38282a, 8), glove=hide(0x3e2e2a, 9), dark=DK, rune_g=bright(0xff5038), breast=framed(chevrons(woven(0xc02420, 10, folds=2), (0xe8c0a0,), n=1, w=0.08, slope=-1.4), 0x7a6a62, 0.05), side=framed(woven(0x3e302c, 11, folds=2), _ts, 0.08), cape=cape_cloth(woven(0x5a1414, 12, folds=3), _ts, mark_flame))
def tirisfal(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.09, tip=(0, 0.1), a=1.12, r=0.026); k.mantle(w.brown, w.rim, a=20)
    with k.on('head') as p:  # the band across one eye, studded with red
        spine_tube(p, w.wrap, [V(-0.31, hy - 0.33, 1.87), V(-0.18, hy - 0.45, 1.83), V(0.02, hy - 0.49, 1.77), V(0.2, hy - 0.445, 1.69), V(0.33, hy - 0.32, 1.62)], [0.075, 0.085, 0.09, 0.09, 0.08], HEAD, sides=8, squash=(1, 0.28))
    with k.on('head', 'glow') as p:
        for x, z in ((-0.12, 1.84), (0.02, 1.79), (0.14, 1.735), (0.25, 1.68)): ball(p, w.rune_g, (x, hy - 0.51 + x * x * 0.8, z), (0.024, 0.014, 0.024), HEAD, rings=4, sides=7)
    k.lames(2, 0.2, w.red, w.rim, sleeve=w.robe, m='metal'); C = k.cap(w.red, w.rim, 0.34, m='metal', h=0.55, deep=0.3)
    with k.on('shoulders', 'metal', True, True) as p:
        sheet(p, w.brown, SHO, Sheet(Q + AX * 0.12, AX, FRONT, 0.2, 0.21, [(0.09, 0.4), (0.07, 0.75), (0.0, 1.05)], 0, 360), ns=12, rim=w.rim, rim_w=0.026, cap=0.105)
        jags(p, w.brown, C, -0.05, [(a, 0.16) for a in (-70, -35, 0, 35, 70)], 0.12, 0.13, SHO, d=(1, -0.4), t=0.035)
    with k.on('shoulders', 'glow', True, True) as p:  # the runes: strokes lying over the dome
        for a0, a1, z0, z1 in ((-72, -52, 0.13, -0.01), (-52, -30, -0.01, 0.12), (-8, 14, 0.13, 0.0), (14, 24, 0.0, 0.1), (48, 66, 0.12, 0.0), (-60, -38, 0.06, 0.05)): spine_tube(p, w.rune_g, [C.at(a0 + (a1 - a0) * t, *C.row_at(z0 + (z1 - z0) * t), 0.012) for t in (0, 0.33, 0.67, 1)], [0.008, 0.02, 0.018, 0.005], SHO, sides=5)
        great_horn(p, w.rune_g, Q + AX * 0.2, (0.3, 0, 1), 0.2, 0.05, SHO, curl=(0.6, 0, 0), sides=6, n=5)
    F, G, B = trunk(k, w, m='matte', back=w.red, belt=w.brown, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98), (0.74, 0.99)), pouch=w.brown)
    with k.on('chest', 'metal') as p: diamond(p, w.hood, w.rim, G.at(0, *G.row_at(1.0), 0.03), (0, -1, 0), UP, 0.06, 0.1, CHEST)
    k.gem('chest', w.rune_g, G.at(0, *G.row_at(1.0), 0.05), (0.03, 0.02, 0.05), CHEST); badge(k, w, B, w.red, pts=CREST, r=(0.11, 0.09))
    C2 = gown(k, w, w.robe, w.hem, front=w.front, fw=22, side=w.side, sa=40, sw=13, brac=w.red, back=w.brown, shoe=w.brown)
    k.hang(w.front, w.rim, [(-0.12, 0), (0.12, 0), (0.15, 0.16), (0.0, 0.42), (-0.15, 0.16)], at=(0, -0.385, 0.68), tilt=0.13); k.cape(w.cape)


# ═════════ Avatar: a white hood empty but for the dark, stars turning over it, scrolls of gold standing at each shoulder, a seal hung on chains ═════════
_aw, _ag, _as = 0xf0ece4, 0xd8a440, 0x8a9ab0
@tier('priest5', glow=0xffffff, hood=woven(_aw, 1, folds=2), white=framed(worn(_aw, 2, 0.72, 1.08, 0.3), _ag, 0.07), rim=rolled(0xe8b850), gold=worn(_ag, 3, 0.6, 1.2), steel=framed(edged(worn(_as, 4, 0.55, 1.2)), _ag, 0.05), robe=woven(0x5a6e88, 5, folds=5), hem=framed(woven(0x445670, 6), _ag, 0.14), front=framed(loops(woven(0x4e627c, 7, folds=2), _ag, n=2), _ag, 0.09), under=woven(0x3c4c62, 8), glove=worn(0x6a7a92, 9, 0.6, 1.2), dark=lambda u, v: hexc(0x0c1018)[None, None] * (0.7 + 0.5 * v), breast=framed(edge_line(worn(0x9aaac0, 10, 0.6, 1.2), _ag, ((0.35, 0.03), (0.7, 0.03))), _ag, 0.05), scroll=banded(worn(0xe8d8b0, 11, 0.65, 1.1), 0xc89838, 6), star_g=bright(0xffffff), eye_g=bright(0xc0e0ff), side=framed(worn(0x7a8aa4, 12), _ag, 0.1), cape=cape_cloth(woven(0xd8d8dc, 13, folds=3), _ag, mark_sun))
def avatar(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.2, tip=(0, 0.1), deep=0.05, a=0.9, r=0.03); k.mantle(w.hood, w.rim, a=15, rows=((1.32, 0.94), (1.2, 1.06), (1.05, 1.24))); k.inside(w.dark, a=62, rows=((1.9, 0.9), (1.6, 1.0), (1.2, 0.86)))
    eyes(k, w.eye_g, z=1.66, x=(0.08, 0.14, 0.2), r=0.022, up=0.02, y=0.49)
    with k.on('head', 'glow') as p:  # the stars, in an arc over the hood
        for a, r in ((-64, 0.045), (-34, 0.06), (0, 0.08), (34, 0.06), (64, 0.045)):
            t = math.radians(a); c = V(0.62 * math.sin(t), hy - 0.08, 1.78 + 0.62 * math.cos(t))
            plaque(p, w.star_g, w.star_g, [(x * r, y * r) for x, y in star(4, 0.3)], c, (1, 0, 0), UP, HEAD, thick=0.02, rim_w=0.004, rim_h=0)
    k.lames(3, 0.19, w.white, w.rim, sleeve=w.robe, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # a broad white slab bent over the shoulder, and a tall scroll standing at its inner edge
        sheet(p, w.white, SHO, Sheet(Q, AX, FRONT, 0.33, 0.3, [(0.16, 0.42), (0.13, 0.76), (0.04, 1.0), (-0.08, 1.08), (-0.14, 1.06)], 0, 360), ns=10, rim=w.rim, rim_w=0.034, rim_h=0.018, cap=0.175)
        spine_tube(p, w.scroll, [Q + V(0.0, 0.02, 0.1), Q + V(0.02, 0.02, 0.3), Q + V(0.03, 0.02, 0.56)], [0.105, 0.095, 0.11], SHO, sides=10); ball(p, w.gold, Q + V(0.03, 0.02, 0.57), (0.12, 0.12, 0.045), SHO, rings=4, sides=10)
        for z in (0.17, 0.33, 0.48): ring(p, w.rim, Q + V(0.015, 0.02, z), 0.112, 0.02, SHO, X=(1, 0, 0), Y=(0, 1, 0))
        plaque(p, w.white, w.rim, [(-0.09, 0.05), (0.09, 0.05), (0.08, -0.2), (0, -0.3), (-0.08, -0.2)], Q + V(0.06, -0.3, 0.02), (1, 0.15, 0), (0.12, 0.25, 1), SHO, thick=0.035, rim_w=0.02)
    k.gem('shoulders', w.eye_g, Q + V(0.05, -0.345, -0.06), (0.03, 0.02, 0.045), SHO, True, True)
    F, G, B = trunk(k, w, waist=w.steel, wrim=w.rim, belt=w.gold, h=0.07, pouch=w.steel)
    with k.on('chest', 'metal') as p:
        emblem(p, w.gold, G, 1.06, 0, 0.13, 0.08, CHEST, w.rim, out=0.03, pts=CREST)
        for q in (-1, 1):
            plaque(p, w.white, w.rim, [(-0.035, 0.14), (0.035, 0.14), (0.045, -0.28), (0, -0.34), (-0.045, -0.28)], G.at(30 * q, *G.row_at(1.04), 0.05), (1, 0.4 * q, 0), UP, CHEST, thick=0.02, rim_w=0.012)
            chain(p, w.gold, (0.21 * q, -0.32, 0.68), (0.02 * q, -0.395, 0.5), 0.03, 5, HIPS, r=0.026)
    gown(k, w, w.robe, w.hem, front=w.front, fw=18, side=w.side, sa=37, sw=10, brac=w.white, back=w.steel, m='metal', shoe=w.gold)
    with k.on('chest', 'metal') as p: plaque(p, w.white, w.rim, [(x * 0.075, y * 0.085) for x, y in DISC], (0, -0.42, 0.46), (1, 0, 0), (0, 0.1, 1), HIPS, thick=0.04, rim_w=0.02); ball(p, w.gold, (0, -0.445, 0.46), (0.03, 0.02, 0.035), HIPS, rings=4, sides=8)
    badge(k, w, B, w.white, pts=DISC); k.cape(w.cape)


# ═════════ Corruptor: a dun hood under a hoop of thorns, heads on stakes over spiked shoulders with coals burning in a cage, chains ═════════
_cb, _cs, _cr = 0x3a2a2c, 0x8a6a60, 0xff3018
def coals(c=0xff3a18, dark=0x1c0c0c, n=5):
    """Hot coals seen through a wire cage."""
    a, d = hexc(c), hexc(dark)
    def fn(u, v): x = np.abs(((u * n + v * n) % 1) - 0.5) * 2; y = np.abs(((u * n - v * n) % 1) - 0.5) * 2; m = np.clip(np.maximum(x, y) * 4 - 2.9, 0, 1); return a[None, None] * (0.65 + 0.6 * value(u, v, 5, 5, 3)) * (1 - m) + d[None, None] * m
    return fn
@tier('warlock5', glow=0xff4020, hood=hide(_cb, 1, 0.55, 1.2), rim=rolled(0x7a5a52), thorn=worn(0x7a625a, 2, 0.5, 1.2), plate=framed(edged(worn(0x54403e, 3, 0.55, 1.25)), 0x8a6a5e, 0.06), skull=bone(0xb89880, 4), robe=flow(woven(0x2c2022, 5, folds=5), 0x5a2420, n=2, seed=8, w=0.12, halo=0.0), hem=framed(spots(woven(0x2a1a1a, 6), 0xff3820, n=3, r=0.13, seed=9), 0x7a5a52, 0.12), front=framed(woven(0x241a1c, 7, folds=2), 0x7a5a52, 0.1), under=woven(0x20181a, 8), glove=hide(0x2a2022, 9), dark=DK, iron=worn(0x6a5a58, 10, 0.5, 1.3), coal_g=coals(), eye_g=bright(0xff6040), breast=framed(rock(0x4a3836, 0xa02818, 11, 0.6), 0x8a6a5e, 0.05), brac=framed(chevrons(worn(0x5a4442, 12), (0xb03020,), n=2, w=0.12, slope=0.8), 0x8a6a5e, 0.07), cape=cape_cloth(woven(0x2a1c1e, 13, folds=3), 0x9a3020, mark_skull))
def corruptor(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.12, tip=(0, 0.12), deep=0.05, a=0.95, r=0.026); k.mantle(w.hood, w.rim, a=16); k.inside(w.dark, a=62, rows=((1.9, 0.9), (1.6, 1.0), (1.2, 0.86))); eyes(k, w.eye_g, z=1.66, x=(0.07, 0.13, 0.2), r=0.032, up=0.04, y=0.49)
    with k.on('head', 'metal') as p:  # the hoop of thorns standing behind the head, a band of them round the brow
        for i, t in enumerate(np.linspace(-0.25, math.pi + 0.25, 13)):
            o = V(math.cos(t), 0, math.sin(t)); c = V(0, hy + 0.2, 1.84) + o * 0.5; great_horn(p, w.thorn, c, o + V(0.3 * (-1) ** i, 0, 0), 0.2 if i % 3 else 0.32, 0.03, HEAD, sides=5, n=3)
        spine_tube(p, w.thorn, [V(0.5 * math.cos(t), hy + 0.2, 1.84 + 0.5 * math.sin(t)) for t in np.linspace(-0.3, math.pi + 0.3, 15)], [0.034] * 15, HEAD, sides=6)
    k.lames(3, 0.19, w.plate, w.rim, sleeve=w.under, m='metal'); C = k.cap(w.plate, w.rim, 0.31, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for a, L in ((-80, 0.2), (-40, 0.24), (0, 0.28), (40, 0.24), (80, 0.2)): t = math.radians(a); great_horn(p, w.thorn, Q + V(0.27 * math.cos(t), 0.29 * math.sin(t), -0.03), (math.cos(t), math.sin(t), 0.1), L, 0.055, SHO, sides=6, n=3)
        for x, y, L, t in ((0.0, 0.1, 0.5, -0.05), (0.2, 0.03, 0.34, 0.5)):  # stakes, a head on each
            d = V(t, 0, 1).normalized(); b = Q + V(x, y, 0.1); spine_tube(p, w.iron, [b, b + d * L, b + d * (L + 0.3)], [0.032, 0.028, 0.0], SHO, sides=6)
        ring(p, w.rim, Q + V(0.06, -0.31, 0.02), 0.125, 0.026, SHO, X=(1, 0.2, 0), Y=(0.0, 0.3, 1))
    with k.on('shoulders', 'matte', True, True) as p:
        for x, y, L, t in ((0.0, 0.1, 0.42, -0.05), (0.2, 0.03, 0.27, 0.5)): d = V(t, 0, 1).normalized(); skull3(p, w.skull, w.dark, Q + V(x, y - 0.03, 0.1) + d * L, 1.05, SHO, n=(0.35, -1, 0), up=d, eyes=w.dark)
    k.gem('shoulders', w.coal_g, Q + V(0.06, -0.3, 0.02), (0.11, 0.05, 0.11), SHO, True, True, rings=7, sides=12)
    F, G, B = trunk(k, w, waist=w.plate, wrim=w.rim, collar=w.plate, belt=w.plate, h=0.1, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98)), pouch=w.hood)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): [great_horn(p, w.thorn, G.at(16 * q, *G.row_at(z), 0.03), (1 * q, -0.4, -0.25), 0.15, 0.024, CHEST, curl=(0, 0, -0.5), sides=5, n=3) for z in (1.1, 1.02, 0.94)]
    with k.on('waist', 'metal') as p:
        for z in (0.62, 0.5): chain(p, w.iron, (-0.28, -0.29, z), (0.28, -0.29, z), 0.06, 12, HIPS, r=0.026)
    badge(k, w, B, w.plate, None, r=(0.11, 0.1)); k.gem('chest', w.coal_g, (0, -0.4, 0.68), (0.075, 0.03, 0.07), HIPS); C2 = gown(k, w, w.robe, w.hem, front=w.front, fw=14, brac=w.brac, back=w.plate, hem_h=0.18, shoe=w.plate, m='metal')
    with k.on('hands', 'metal', True) as p: jags(p, w.thorn, C2, 0.08, [(-50, 0.12), (0, 0.18), (50, 0.12)], 0.1, 0.08, la(), d=(1, 0.6), t=0.03)
    k.cape(w.cape)


# ═════════ Cataclysm: black-brown rock split by lava, a peaked helm of stone, shoulders like craters alight, hung with chains ═════════
_ca, _cl = 0x4a3028, 0xff8020
@tier('shaman5', glow=0xffa030, rockp=framed(rock(_ca, _cl, 1, 0.8), 0x8a6454, 0.045), stone=rock(0x5a3e34, None, 2, 1.0), rim=rolled(0x8a6a5a), lava=rock(0x3a1c12, 0xffa030, 3, 1.6), iron=worn(0x8a7468, 4, 0.5, 1.3), horn=fade(worn(0x4a3832, 5, 0.5, 1.2), 0xe88a3a, 0.75), under=hide(0x2e1e1a, 6), glove=rock(0x4a3028, 0xe06a18, 7, 0.5), dark=DK, fire_g=lambda u, v: hexc(0xff9020)[None, None] * (1.25 - 0.55 * v), eye_g=bright(0xffc870), breast=framed(rock(0x5a3426, 0xff8a28, 8, 1.1), 0x9a7060, 0.05), robe=chevrons(hide(0x3a241e, 9), (0x9a4a20,), n=2, w=0.04, slope=0.7, reps=4), hem=framed(rock(0x3e2018, 0xff8a28, 10, 1.0), 0x8a6454, 0.09), front=framed(rock(0x4e2c20, 0xffa030, 11, 0.8), 0x8a6454, 0.07), cape=cape_cloth(woven(0x3a1e16, 12, folds=3), _cl, mark_flame))
def cataclysm(k, w):
    hx, hy = k.hc
    B, F = helm(k, w.rockp, w.rim, cheek=w.rockp, dark=w.dark, brow=w.stone, open_=11, keel=0.12)
    with k.on('head', 'metal') as p:
        for x, y, z, L, r in ((0, -0.32, 2.0, 0.3, 0.09), (0.2, -0.22, 1.98, 0.22, 0.07), (-0.2, -0.22, 1.98, 0.22, 0.07), (0, 0.06, 2.08, 0.22, 0.09), (0.33, 0.0, 1.92, 0.2, 0.07), (-0.33, 0.0, 1.92, 0.2, 0.07)): great_horn(p, w.stone, (x, hy + y, z), (x * 1.2, y * 0.4, 1), L, r, HEAD, sides=5, n=3, power=0.7)
        for q in (-1, 1): great_horn(p, w.horn, (0.4 * q, hy - 0.2, 1.75), (1 * q, -0.4, 0.1), 0.36, 0.06, HEAD, curl=(-0.4 * q, 0, 1.2), sides=7, n=6)
        plaque(p, w.lava, w.rim, [(-0.05, -0.2), (0.05, -0.2), (0.08, 0.06), (0, 0.22), (-0.08, 0.06)], (0, hy - 0.58, 1.84), (1, 0, 0), (0, 0.15, 1), HEAD, thick=0.045, rim_w=0.014)
    eyes(k, w.eye_g, r=0.044)
    k.lames(3, 0.2, w.rockp, w.rim, sleeve=w.under, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the crater: walls of rock leaning out about a mouth of fire
        sheet(p, w.rockp, SHO, Sheet(Q + V(0.01, 0, -0.02), AX, FRONT, 0.31, 0.31, [(0.2, 0.62), (0.1, 0.92), (-0.02, 1.06), (-0.1, 1.08)], 0, 360), ns=10, rim=w.rim, rim_w=0.034, rim_h=0.018)
        for i, (a, L) in enumerate(((-90, 0.24), (-45, 0.3), (0, 0.36), (45, 0.32), (90, 0.4), (135, 0.42), (180, 0.36), (225, 0.3))): t = math.radians(a); great_horn(p, w.stone, Q + V(0.2 * math.cos(t) + 0.03, 0.2 * math.sin(t), 0.1), (math.cos(t) * 0.55, math.sin(t) * 0.55, 1), L, 0.1, SHO, curl=(-math.cos(t) * 0.3, -math.sin(t) * 0.3, 0.2), sides=5, n=4, power=0.7)
        chain(p, w.iron, Q + V(-0.12, -0.31, 0.03), Q + V(0.28, -0.22, -0.02), 0.09, 8, SHO, r=0.034); chain(p, w.iron, Q + V(-0.05, -0.32, 0.04), Q + V(0.2, -0.27, 0.0), 0.2, 9, SHO, r=0.03)
    with k.on('shoulders', 'glow', True, True) as p:
        ball(p, w.fire_g, Q + V(0.03, 0, 0.13), (0.17, 0.17, 0.09), SHO, rings=6, sides=10)
        for x, y, L in ((0.0, 0.03, 0.42), (0.1, -0.03, 0.36), (0.05, -0.1, 0.28), (-0.07, 0.0, 0.32), (0.16, 0.05, 0.3)): great_horn(p, w.fire_g, Q + V(x, y, 0.14), (x, y, 1), L, 0.07, SHO, curl=(0.4 if x < 0.06 else -0.4, 0, 0), sides=6, n=6)
    F, G, B = trunk(k, w, waist=w.rockp, wrim=w.rim, collar=w.stone, belt=w.rockp, h=0.1, pouch=w.stone)
    with k.on('chest', 'metal') as p:
        great_horn(p, w.horn, G.at(0, *G.row_at(1.1), 0.02), (0, -0.35, -1), 0.4, 0.075, SPINE, sides=7, n=5, curl=(0, 0.4, 0))
        for q in (-1, 1): great_horn(p, w.horn, G.at(26 * q, *G.row_at(1.08), 0.02), (0.1 * q, -0.35, -1), 0.26, 0.05, CHEST, sides=6, n=4)
        for z in (0.6, 0.5): chain(p, w.iron, (-0.29, -0.28, z), (0.29, -0.28, z), 0.05, 11, HIPS, r=0.03)
    badge(k, w, B, w.stone, w.fire_g); gown(k, w, w.robe, w.hem, front=w.front, fw=18, side=w.rockp, sa=38, sw=13, brac=w.rockp, back=w.stone, m='metal', hem_h=0.2, shoe=w.stone, tip=0.0); k.cape(w.cape)
