# The two gunships' crews (Icecrown Citadel's Gunship Battle; who wears what: src/ui/foePeople.ts, census: docs/raid-encounters.md), each after
# WoW's own: High Overlord Saurfang's and Muradin's Colossal Dragonplate, the Skybreaker's marines, sergeant, riflemen and sorcerers, and
# what Orgrim's Hammer's crew wear besides the Horde's Tier 9 (tier9horde.py). Not for players.
from tierkin import *
from tier9horde import lifting, tabard, strap, wings, badge, open_helm, crest
SETS = {}
tier = lifting(SETS)

HORDE = [(0, -1), (0.4, -0.55), (0.34, -0.2), (0.75, -0.3), (1, 0.2), (0.75, 0.85), (0.62, 0.3), (0.28, 0.2), (0, 0.55), (-0.28, 0.2), (-0.62, 0.3), (-0.75, 0.85), (-1, 0.2), (-0.75, -0.3), (-0.34, -0.2), (-0.4, -0.55)]


def mark_lion(x, y):
    """A lion's head in gold: a mane of ten locks, its brow, eyes, nose and jaw left dark."""
    r = np.hypot(x, (y - 0.05) * 0.95); a = np.arctan2(x, y - 0.05); mane = r < 0.62 + 0.3 * np.abs(((a / (2 * math.pi) * 11) % 1) * 2 - 1)
    ax = np.abs(x); ring_ = np.abs(r - (0.56 - 0.1 * (y < 0))) < 0.035
    eye = (np.abs(y - 0.16 - ax * 0.35) < 0.055) & (ax > 0.12) & (ax < 0.36); nose = (np.abs(y + 0.12) < 0.07) & (ax < 0.13 * (1 + (y + 0.12) * 5)); muzzle = (np.abs(ax - 0.1 - (0.1 - y) * 0.06) < 0.02) & (y > -0.05) & (y < 0.42)
    mouth = (np.abs(y + 0.3 + ax * 0.45) < 0.035) & (ax < 0.27) | (ax < 0.022) & (y < -0.15) & (y > -0.32)
    return mane & ~(ring_ & (ax > 0.1)) & ~eye & ~nose & ~muzzle & ~mouth
def mark_horde(x, y):
    """The Horde's mark: a ring open at the top between two horns, a blade down from it."""
    ax = np.abs(x); r = np.hypot(x, y + 0.02); ring_ = (r > 0.3) & (r < 0.56) & ~((y > 0.2) & (ax < 0.2)); horn = (np.hypot(ax - 0.5, y - 0.42) < 0.3) & (np.hypot(ax - 0.4, y - 0.56) > 0.28); blade_ = (y < -0.3) & (ax < 0.24 * (y + 1.0) / 0.7)
    return ring_ | horn | blade_ | (r < 0.13)


def braid(k, sw, tie, pts, r, n=2, tuft=0.16):
    """A plait of hair down pts, in lumps, bound with `n` bands above the tuft it ends in."""
    P = [V(*c) for c in pts]; at = lambda t: P[min(int(t * (len(P) - 1)), len(P) - 2)].lerp(P[min(int(t * (len(P) - 1)), len(P) - 2) + 1], t * (len(P) - 1) - min(int(t * (len(P) - 1)), len(P) - 2))
    with k.on('head') as p:
        p.loose = True
        for i in range(9): t = i / 8; q = r * (1.05 - 0.25 * t); ball(p, sw, at(t) + V(r * 0.3 * (1 if i % 2 else -1), 0, 0), (q, q * 0.85, q * 1.05), HEAD, rings=5, sides=7)
        e = P[-1]
        for i in range(n): ball(p, tie, e + V(0, -0.005, 0.02 + 0.045 * i), (r * 0.95, r * 0.9, 0.022), HEAD, rings=4, sides=9)
        for a in (-0.35, 0, 0.35): blade_geo(p, sw, e, V(a, -0.05, -1), V(1, 0, 0), tuft, r * 1.5, t=r * 0.8, bones=HEAD)


# ═════════ Colossal Dragonplate: a slab over each arm with a dragon's head behind it, its snout and horn turned up; a winged crest, cheeks to the chest, a ram's horns ═════════
def dragonplate(k, w, big=1.0):
    hy = k.hc[1]
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.plate, top=2.12, keel=0.05, low=1.9); k.sides(p, w.plate, a=80, rim=w.rim)
        sheet(p, w.plate, HEAD, k.HD(0.45, 0.5, [(2.02, 0.88), (1.94, 0.99, 0.02), (1.875, 1.04, 0.04)], -92, 92, keel=0.05, kw=46), ns=14, rim=w.rim, top_rim=True, rim_w=0.026)
        plaque(p, w.panel, w.lit, [(0, 0.36), (0.09, 0.24), (0.2, 0.13), (0.24, 0.0), (0.12, 0.0), (0.05, -0.08), (0, -0.16), (-0.05, -0.08), (-0.12, 0.0), (-0.24, 0.0), (-0.2, 0.13), (-0.09, 0.24)], (0, hy - 0.52, 1.94), (1, 0, 0), (0, 0.32, 1), HEAD, thick=0.05, rim_w=0.028, warp=lambda x, y: -1.3 * x * x)  # the crest
        plaque(p, w.lit, w.rim, [(0, 0.12), (0.06, 0.03), (0, -0.08), (-0.06, 0.03)], (0, hy - 0.545, 2.05), (1, 0, 0), (0, 0.32, 1), HEAD, thick=0.03, rim_w=0.012)
        for q in (-1, 1):
            plaque(p, w.plate, w.rim, [(x * q, y) for x, y in ((-0.05, 0.2), (0.1, 0.24), (0.15, 0.0), (0.1, -0.34), (0.02, -0.5), (-0.06, -0.4), (-0.09, -0.1))][::q], (0.27 * q, hy - 0.475, 1.56), (1, 0.75 * q, 0), (-0.03 * q, 0.05, 1), HEAD, thick=0.05, rim_w=0.024)  # its long cheeks
    with k.on('head', 'metal') as p:
        p.loose = True
        for q in (-1, 1): coil(p, w.horn, (0.5 * q, hy + 0.02, 1.8), 0.21 * big, 0.115 * big, HEAD, (0, 0.6, 0.8), (0.12 * q, -0.8, 0.6), turns=0.95, n=16, out_=0.13 * q, sides=9, start=0.3)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.plate, w.rim, 0.3, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        S = [(-0.2, 0.36), (0.02, 0.44), (0.22, 0.3), (0.27, 0.02), (0.2, -0.24), (0.06, -0.44), (-0.08, -0.3), (-0.1, -0.05), (-0.22, 0.08)]
        plaque(p, w.panel, w.rim, S, Q + V(0.03, -0.3, 0.1), (0.94, 0.3, 0.08), (0.12, 0.14, 1), SHO, thick=0.09, rim_w=0.062, rim_h=0.02)  # the slab before it
        plaque(p, w.plate, w.rim, [(x * 0.9, y * 0.8) for x, y in S], Q + V(0.02, 0.28, 0.12), (0.94, -0.25, 0.08), (0.1, -0.1, 1), SHO, thick=0.07, rim_w=0.05)
        plaque(p, w.plate, w.rim, [(-0.26, -0.13), (0.26, -0.13), (0.26, 0.13), (-0.26, 0.13)], Q + V(-0.1, 0.0, 0.36), (0, 1, 0), (0.9, 0, 0.35), SHO, thick=0.05, rim_w=0.03)  # its lid
        for c, L in (((0.12, -0.1, 0.42), 0.13), ((0.24, 0.08, 0.36), 0.12)): great_horn(p, w.spike, Q + V(*c), (0.4, 0, 1), L, 0.045, SHO, sides=6, n=3, power=1.0)
    beast(k, 'shoulders', Q + V(0.3, -0.04, 0.1), (1, -0.3, 0.12), (0, 0, 1), 0.98, w.hide_, w.hide_, w.eye_g, w.spike, None, SHO, snout=1.1, open_=0.35, horns=(((0.25, 0.75, 0.6), 0.2, 0.045, (0, 0.4, 0), w.spike),), brow=w.plate, teeth=3, m='metal')
    X = lambda y, z: Q + V(0.3 + y * 0.94, -0.04 - y * 0.28, 0.1 + y * 0.12 + z)
    with k.on('shoulders', 'metal', True, True) as p: great_horn(p, w.spike, X(0.36, 0.0), (0.35, -0.1, 1), 0.3, 0.07, SHO, curl=(-0.3, 0, 0.2), sides=7, n=5, power=0.8)  # the horn on its nose
    C, N = limbs(k, w, brac=w.panel, thigh=w.plate, knee=w.panel, greave=w.plate, toe=w.plate, kk=1.4, r=0.165, flare=1.5, bflare=1.45, width=0.13)
    with k.on('feet', 'metal', True) as p: plaque(p, w.panel, w.lit, [(-0.09, 0.02), (0, 0.12), (0.09, 0.02), (0, -0.12)], N.at(0, *N.row_at(0.3), 0.025), (1, 0, 0), (0, -0.12, 1), ll(), thick=0.03, rim_w=0.016)


def saurfang(k, w):
    dragonplate(k, w, 0.86); hy = k.hc[1]
    trunk(k, w, m='matte', waist=w.plate, wrim=w.rim, collar=w.plate, belt=w.panel, h=0.15, skirt=[w.plate, w.panel, w.plate], L=0.26)
    F = tabard(k, w, w.cloth, w.red, w.mark, W=0.13, L=0.46, fur=w.fur, low=0.76, belt_y=-0.42)
    k.hang(w.red, w.rim, [(-0.13, 0), (0.13, 0), (0.14, 0.4), (0, 0.44), (-0.14, 0.4)], at=(0, -0.435, 0.66), tilt=0.1)
    with k.on('chest') as p:
        for q in (-1, 1):
            for i in range(7): t = i / 6; blade_geo(p, w.fur, F.at(q * (58 - 8 * t), *F.row_at(1.2 - 0.36 * t), 0.01), V(0.75 * q, -0.55, -0.7), V(0, 0.3, 1), 0.13, 0.055, t=0.04, bones=CHEST)
    k.gem('waist', w.eye_g, (0, -0.42, 0.7), (0.07, 0.035, 0.06), HIPS)
    for q in (-1, 1): braid(k, w.hair, w.tie, [(0.23 * q, hy - 0.5, 1.34), (0.21 * q, hy - 0.55, 1.12), (0.19 * q, hy - 0.52, 0.86)], 0.06, n=3)
    k.cape(w.cape)
_dp = dict(dark=DK, under=hide(0x2c2226, 6), spike=fade(worn(0x4a4450, 4, 0.6, 1.2), 0xa49aa4, 0.8))
@tier('knight91', glow=0xff5030, lift=1.35, **_dp, rim=rolled(0x7c7684), plate=framed(edged(worn(0x4c4650, 1, 0.6, 1.25)), 0x7c7684, 0.05), panel=framed(scrolls(worn(0x3a343e, 2, 0.6, 1.25), 0xe03820, reps=1), 0x6c6470, 0.07), lit=worn(0xd8341c, 3, 0.8, 1.2), hide_=framed(edged(worn(0x524450, 7, 0.6, 1.25)), 0x8c2c24, 0.05), horn=ringed(0x5a5058, 0x2c262c, 12), eye_g=bright(0xff3818), glove=hide(0x3c3640, 8), breast=framed(edged(worn(0x4c4650, 9, 0.6, 1.25)), 0x7c7684, 0.06), cloth=woven(0xd8d0c4, 10, folds=2), red=woven(0x9c1814, 11, folds=2), mark=crest(woven(0xd8d0c4, 10, folds=2), 0x9c1814, mark_horde), fur=pelt(0xd8d0bc, 12), hair=pelt(0xc4c0b8, 13), tie=hide(0xc06020, 14), cape=cape_cloth(woven(0x7c1614, 15, folds=3), 0x5c5660, mark_flame))
def saurfang_(k, w): saurfang(k, w)


def muradin(k, w):
    dragonplate(k, w, 1.12); hy = k.hc[1]
    F, G, B = trunk(k, w, waist=w.plate, wrim=w.rim, collar=w.plate, belt=w.plate, h=0.16, skirt=[w.plate, w.panel, w.plate], L=0.25)
    with k.on('chest', 'metal') as p:
        for z in (1.08, 0.96): emblem(p, w.lit, G, z, 0, 0.21, 0.07, CHEST, w.lit, out=0.03, pts=[(-1, 1), (-0.8, 1), (0, -0.5), (0.8, 1), (1, 1), (0, -1.1)])
    with k.on('waist', 'metal') as p: emblem(p, w.panel, B, 0.7, 0, 0.17, 0.13, HIPS, w.lit, out=0.04, pts=HEX); ring(p, w.lit, (0, -0.45, 0.7), 0.07, 0.016, HIPS, Y=(0, 0.05, 1))
    k.gem('waist', w.eye_g, (0, -0.45, 0.7), (0.045, 0.03, 0.055), HIPS)
    k.cape(w.cape)
@tier('knight92', glow=0x60e0ff, lift=1.35, **_dp, rim=rolled(0x9ca4b0), plate=framed(edged(worn(0x7c8494, 1, 0.6, 1.25)), 0xa4acb8, 0.05), panel=framed(scrolls(worn(0x5c6880, 2, 0.6, 1.25), 0x60e0f0, reps=1), 0x9ca4b0, 0.07), lit=worn(0x50c8dc, 3, 0.8, 1.2), hide_=framed(edged(worn(0x646c84, 7, 0.6, 1.25)), 0x50a8c0, 0.05), horn=ringed(0x7c6c5c, 0x40342c, 12), eye_g=bright(0x50e0ff), glove=hide(0x504a5c, 8), breast=framed(edged(worn(0x7c8494, 9, 0.6, 1.25)), 0xa4acb8, 0.06), hair=pelt(0xb87a20, 13), tie=worn(0xd8a838, 14, 0.7, 1.2), cape=cape_cloth(woven(0x2c4068, 15, folds=3), 0xa4acb8, mark_star))
def muradin_(k, w): muradin(k, w)


# ═════════ The Skybreaker's: Stormwind's blue tabard with its gold lion over each one's own armour ═════════
_blue = dict(dark=DK, cloth=woven(0x1c2c9c, 1, folds=2), gold=rolled(0xe0b030), lion=worn(0xf0c040, 2, 0.8, 1.2), mark=crest(woven(0x1c2c9c, 1, folds=2), 0xf0c040, mark_lion), white=woven(0xd8d4cc, 3, folds=1))
def lion_tabard(k, w, **o):
    F = tabard(k, w, w.cloth, w.gold, w.mark, W=0.15, L=0.42, **o)
    k.hang(w.white, w.gold, [(-0.13, 0.0), (0.13, 0.0), (0.0, 0.09)], at=(0, -0.402, 0.66), tilt=0.1, rim_w=0.012); k.hang(w.white, w.gold, [(-0.15, 0.26), (0, 0.33), (0.15, 0.26), (0.155, 0.34), (0, 0.42), (-0.155, 0.34)], at=(0, -0.402, 0.68), tilt=0.1, rim_w=0.012)
    return F


def marine(k, w):
    hy = k.hc[1]
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.steel, top=2.12, keel=0.03, low=1.9); k.sides(p, w.steel, a=72, rim=w.rim)
        sheet(p, w.band_, HEAD, k.HD(0.45, 0.5, [(1.98, 0.93), (1.92, 1.0, 0.02), (1.85, 1.03, 0.03)], -180, 180, keel=0.03, kw=46), ns=22, rim=w.rim, top_rim=True, rim_w=0.022)
        plaque(p, w.steel, w.rim, [(-0.05, 0.28), (0.05, 0.28), (0.055, 0.0), (0.045, -0.2), (0, -0.25), (-0.045, -0.2), (-0.055, 0.0)], (0, hy - 0.55, 1.86), (1, 0, 0), (0, 0.06, 1), HEAD, thick=0.04, rim_w=0.014)  # over the nose
        plaque(p, w.steel, w.rim, [(-0.42, -0.02), (0.44, -0.04), (0.38, 0.06), (0.1, 0.13), (-0.2, 0.12), (-0.44, 0.05)], (0, hy, 2.12), (0, 1, 0), UP, HEAD, thick=0.05, rim_w=0.02)  # its crest
        for q in (-1, 1):
            for z, y, L in ((1.98, 0.05, 0.16), (1.84, 0.1, 0.18), (1.7, 0.14, 0.17), (1.55, 0.16, 0.15)): great_horn(p, w.steel, (0.42 * q, hy + y - 0.08, z), (q, 0.35, 0.5), L, 0.05, HEAD, sides=5, n=3, power=1.0)
    k.lames(3, 0.2, w.scale, w.rim, sleeve=w.scale, m='metal')
    for i, (x, r) in enumerate(((0.12, 0.25), (0.03, 0.29), (-0.07, 0.33))):  # three lapping plates, squared and notched
        s = Sheet(Q + AX * (x - 0.02), AX, FRONT, r, r * 1.02, [(0.08, 0.82), (0.0, 1.0), (-0.075, 1.04)], 0, 360)
        with k.on('shoulders', 'metal', True, True) as p:
            sheet(p, w.steel, SHO, s, ns=16, thick=0.04, rim=w.rim, top_rim=True, rim_w=0.03, cap=0.12 if not i else None)
            for t in (-70, -20, 30, 80): plaque(p, w.steel, w.rim, [(-0.05, -0.05), (0.05, -0.05), (0.035, 0.08), (-0.035, 0.08)], s.at(t + 90, *s.row_at(0.0), 0.02), s.at(t + 96, *s.row_at(0.0)) - s.at(t + 84, *s.row_at(0.0)), s.at(t + 90, *s.row_at(0.0), 0.1) - s.at(t + 90, *s.row_at(0.0)), SHO, thick=0.05, rim_w=0.012)
    with k.on('shoulders', 'metal', True, True) as p: plaque(p, w.navy, w.rim, [(-0.07, -0.1), (0.07, -0.1), (0.08, 0.05), (0, 0.13), (-0.08, 0.05)], Q + AX * 0.2 + V(0.02, -0.12, 0), (0.3, -0.9, 0.1), (-0.2, 0, 1), SHO, thick=0.04, rim_w=0.02)
    trunk(k, w, m='matte', belt=w.navy, h=0.11, waist=w.scale, collar=w.scale, skirt=[w.scale], L=0.24, seg=((8, 88), (92, 170)))
    lion_tabard(k, w); B = k.BD(0.328, 0.338, [(0.74, 1.0), (0.68, 1.02), (0.62, 1.0)])
    with k.on('waist', 'metal') as p: emblem(p, w.rim, B, 0.68, 0, 0.085, 0.075, HIPS, w.rim, out=0.055, pts=[(-1, -1), (1, -1), (1, 1), (-1, 1)]); emblem(p, w.navy, B, 0.68, 0, 0.05, 0.04, HIPS, w.rim, out=0.075, pts=[(-1, -1), (1, -1), (1, 1), (-1, 1)])
    limbs(k, w, brac=w.gild, thigh=w.scale, knee=w.navy, greave=w.navy, toe=w.navy, kk=1.25, r=0.155, flare=1.5, bflare=1.45, width=0.12)
@tier('knight93', lift=1.35, **_blue, rim=rolled(0xb4946c), steel=framed(edged(worn(0x7a5636, 5, 0.6, 1.25)), 0xb48c5c, 0.05), band_=framed(edged(worn(0x8c6844, 6, 0.6, 1.25)), 0xc09868, 0.08), gild=framed(edged(worn(0xa87828, 12, 0.6, 1.25)), 0xe0b858, 0.07), navy=framed(edged(worn(0x2c2e36, 7, 0.6, 1.25)), 0xc8ccd0, 0.05), scale=scales(0x84482c, 0xc47c54, 7, 7), under=scales(0x7c4228, 0xb87048, 8, 9), glove=hide(0x4c3828, 8), breast=scales(0x84482c, 0xc47c54, 8, 8))
def marine_(k, w): marine(k, w)


def eagle(k, w):
    """An eagle's wing swept up and out from each shoulder, a lion's shield before it (and a scroll slung beside)."""
    k.lames(2, 0.18, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.plate, w.rim, 0.27, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for i, (a, L, W) in enumerate(((80, 0.5, 0.1), (63, 0.64, 0.11), (47, 0.72, 0.115), (32, 0.74, 0.12), (17, 0.7, 0.115), (2, 0.6, 0.105), (-13, 0.48, 0.095))): blade(p, w.wing, w.rim, Q + V(-0.02, -0.02 + 0.035 * i - 0.06, 0.12), a, L, W, SHO, y=0.12, thick=0.045, rim_w=0.016, hook=0.5)
        ball(p, w.wing, Q + V(0.04, -0.06, 0.16), (0.2, 0.17, 0.17), SHO, rings=6, sides=10)
        P = [(-0.1, 0.12), (0, 0.16), (0.1, 0.12), (0.1, -0.03), (0, -0.17), (-0.1, -0.03)]
        plaque(p, w.badge_, w.rim, P, Q + V(0.02, -0.31, -0.02), (1, 0.25, 0), (0, 0.12, 1), SHO, thick=0.04, rim_w=0.024)


def sky_sergeant(k, w):
    eagle(k, w); trunk(k, w, m='matte', belt=w.plate, h=0.13, waist=w.white, collar=w.cloth, skirt=[w.plate], L=0.24, seg=((22, 88), (92, 170)), wrim=w.rim); lion_tabard(k, w)
    with k.on('shoulders', 'matte', False, False) as p: tube(p, w.paper, [Q + V(-0.17, -0.34, 0.3), Q + V(-0.17, -0.36, 0.0), Q + V(-0.17, -0.38, -0.46)], [0.05, 0.047, 0.055], SHO, sides=9)
    limbs(k, w, brac=w.plate, thigh=w.plate, knee=w.plate, greave=w.plate, toe=w.plate, kk=1.35, r=0.16, flare=1.5, bflare=1.55, width=0.13)
@tier('knight94', lift=1.35, **_blue, rim=rolled(0xe0b04c), plate=framed(flow(worn(0xb4781c, 5, 0.6, 1.25), 0xe0b048, n=3), 0xe0b44c, 0.05), wing=framed(edged(worn(0xcc8c24, 6, 0.65, 1.2)), 0xf0cc68, 0.06), badge_=crest(worn(0xa85c1c, 7, 0.6, 1.2), 0xf0c860, mark_lion), under=woven(0xb0a490, 8), glove=hide(0xa06818, 9), breast=framed(worn(0xb4781c, 10, 0.6, 1.2), 0xe0b44c, 0.06), paper=woven(0xd8d8d0, 11))
def sky_sergeant_(k, w): sky_sergeant(k, w)


def rifleman(k, w):
    k.hood(w.hood, w.hood, top=2.14, tip=(0.0, 0.34), a=1.12, r=0.03, wide=1.07)
    k.lames(3, 0.19, w.mail, w.rim, sleeve=w.mail, m='metal'); k.cap(w.mail, w.rim, 0.29, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        plaque(p, w.steel, w.rim, [(-0.16, -0.14), (0.1, -0.16), (0.2, -0.02), (0.14, 0.16), (-0.1, 0.2)], Q + V(0.06, -0.06, 0.28), (0.95, 0, -0.35), (0.1, 1, 0.1), SHO, thick=0.05, rim_w=0.026)
        great_horn(p, w.steel, Q + V(0.2, -0.06, 0.16), (1, -0.15, 0.0), 0.36, 0.09, SHO, sides=6, n=4, power=1.0, bands=((0.08, w.rim, 1.2, 0.1),))
        for i in range(3): ring(p, w.steel, Q + V(-0.05, -0.33 - 0.004 * i, 0.08 - 0.1 * i), 0.05, 0.016, SHO, X=(1, 0, 0) if i % 2 else (0.5, -1, 0), n=9)
    with k.on('shoulders', 'matte', True, True) as p: tuft_ring(p, w.fur, Q - AX * 0.07, AX, FRONT, 0.29, 0.3, 0.13, 15, SHO, flare=0.4)
    F, G, B = trunk(k, w, m='matte', belt=w.belt, h=0.12, waist=w.mail, collar=w.hood, skirt=[w.mail, w.steel], L=0.26, wrim=w.rim, seg=((24, 88), (92, 170))); lion_tabard(k, w)
    badge(k, w, B, w.steel, pts=HEX, r=(0.1, 0.075)); limbs(k, w, brac=w.mail, thigh=w.belt, knee=w.mail, greave=w.belt, toe=w.belt, kk=1.25, r=0.15, flare=1.45, bflare=1.4, width=0.13); k.cape(w.cape)
@tier('rogue93', lift=1.35, **_blue, rim=rolled(0x787480), hood=woven(0x2848a0, 5, folds=3), steel=framed(edged(worn(0x74747e, 6, 0.6, 1.25)), 0x9c9ca4, 0.06), mail=framed(scales(0x40363c, 0x6c6068, 8, 6), 0x74707a, 0.05), belt=framed(studs(hide(0x40343a, 7), 0x8c8890, n=7), 0x5c545c, 0.08), fur=pelt(0x8c3818, 8), under=hide(0x342a2e, 9), glove=hide(0x282630, 10), breast=scales(0x40363c, 0x6c6068, 8, 8), cape=cape_cloth(woven(0x20348c, 11, folds=3), 0xe0b030, mark_star))
def rifleman_(k, w): rifleman(k, w)


def two_tone(top, low, trim, at=0.5):
    t = hexc(trim)
    return lambda u, v: np.where(np.abs(v - at) < 0.035, t[None, None], np.where(v < at, low(u, v), top(u, v)))
_navy = dict(_blue, cloth=woven(0x223a78, 1, folds=2), mark=crest(woven(0x223a78, 1, folds=2), 0xf0c868, mark_lion))
def sorcerer(k, w):
    k.hood(w.hood, w.gold, top=2.12, tip=(0, 0.14), deep=0.05, a=1.0, r=0.034); k.mantle(w.hood, w.gold, a=22, rows=((1.3, 0.86), (1.2, 1.0), (1.08, 1.14)))
    k.lames(2, 0.17, w.blue, w.gold, sleeve=w.under, m='metal'); k.cap(w.red, w.gold, 0.3, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # red pads laid over blue, drawn out to three dark points
        for i, (a, L) in enumerate(((48, 0.3), (18, 0.34), (-10, 0.28))): blade(p, w.fin, w.gold, Q + V(0.04, -0.06 + 0.06 * i, 0.08 - 0.05 * i), a, L, 0.1, SHO, y=0.1, thick=0.05, rim_w=0.022, hook=0.5)
        plaque(p, w.red, w.gold, [(-0.15, -0.02), (-0.04, 0.05), (0.06, 0.15), (0.15, 0.04), (0.1, -0.12), (0, -0.19), (-0.1, -0.13)], Q + V(0.05, -0.28, 0.08), (1, 0.15, 0), (0, 0.4, 1), SHO, thick=0.04, rim_w=0.022)
    F, G, B = trunk(k, w, m='matte', back=w.blue, belt=w.belt, h=0.1, collar=w.blue, pouch=w.blue, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98)))
    T = k.BD(0.305, 0.335, [(1.22, 0.74), (1.12, 0.95), (1.0, 1.03), (0.86, 1.0), (0.74, 1.0)], -60, 60)
    with k.on('chest') as p: sheet(p, w.cloth, CHEST, T, ns=14, thick=0.016, rim=w.white, top_rim=True, rim_w=0.03, rim_h=0.008); sheet(p, w.mark, CHEST, k.BD(0.311, 0.342, [(1.16, 0.9), (1.0, 1.03), (0.84, 1.0)], -32, 32), ns=6, thick=0.01)
    badge(k, w, B, w.gold_, r=(0.1, 0.06))
    gown(k, w, w.robe, w.hem, front=w.front, fw=24, side=w.blue, sa=44, sw=12, brac=w.blue, shoe=w.boot, hem_h=0.08, tip=0, back=w.blue)
    with k.on('chest', 'metal') as p: plaque(p, w.dark_, w.gold, [(-0.2, 0.17), (0.2, 0.17), (0.17, 0.0), (0, -0.16), (-0.17, 0.0)], (0, -0.43, 0.5), (1, 0, 0), (0, 0.17, 1), HIPS, thick=0.03, rim_w=0.02, warp=lambda x, y: -0.4 * x * x)  # a dark scaled point below the belt
@tier('mage93', lift=1.3, **_navy, rim=rolled(0xc89030), hood=framed(woven(0x243a6c, 5, folds=2), 0x9a6c24, 0.05), blue=framed(scrolls(woven(0x243a78, 5, folds=1), 0xc89030, reps=1), 0xc89030, 0.06), red=framed(flow(worn(0x9a2018, 6, 0.6, 1.25), 0xc09070, n=1, seed=12, w=0.08, halo=0.0), 0xc8a060, 0.07), fin=framed(edged(worn(0x4a4c5c, 6, 0.6, 1.25)), 0xc8a060, 0.08), gold_=framed(worn(0xc07c24, 8, 0.65, 1.2), 0xf0c050, 0.08), belt=hide(0x6e3a1c, 8), dark_=framed(scales(0x24262c, 0x565a60, 7, 6), 0xb88838, 0.07), under=woven(0x1c2850, 9), robe=woven(0x20346a, 10, folds=6), front=framed(woven(0x8c6428, 11, folds=6), 0xc89030, 0.05), hem=framed(worn(0x6a2418, 11, 0.7, 1.2), 0xc89030, 0.16), glove=hide(0x26242a, 12), boot=hide(0x2a2422, 13), breast=woven(0x243a78, 14))
def sorcerer_(k, w): sorcerer(k, w)


# ═════════ Orgrim's Hammer's: the Horde's tabard, orange above, dark red below, piped in white; an axethrower's horned mantle ═════════
_horde = dict(dark=DK, orange=fade(woven(0xc84818, 1, folds=1), 0xd85c20, 0.6), red=fade(woven(0x5c1210, 2, folds=2), 0xa82018, 0.5), pipe=rolled(0xc8b8a8), mark=crest(woven(0xc04416, 1, folds=1), 0x34201c, mark_horde), collar_=hide(0x3c2620, 4))
def horde_tabard(k, w, belt=True):
    F = k.BD(0.31, 0.344, [(1.23, 0.8), (1.13, 0.98), (1.0, 1.07), (0.86, 1.02), (0.7, 1.0)], -64, 64)
    with k.on('chest') as p:
        sheet(p, w.orange, CHEST, F, ns=14, thick=0.016, rim=w.pipe, top_rim=True, rim_w=0.016, rim_h=0.008)
        sheet(p, w.red, CHEST, k.BD(0.3, 0.25, [(1.23, 0.76), (1.1, 1.0), (0.9, 1.05), (0.7, 1.02)], -62, 62, front=BACK), ns=10, thick=0.016, rim=w.pipe, top_rim=True, rim_w=0.016, rim_h=0.008)
        for q in (-1, 1): sheet(p, w.red, CHEST, k.BD(0.315, 0.35, [(1.2, 0.85), (1.1, 1.0), (0.98, 1.07), (0.7, 1.0)], *sorted((q * 40, q * 63))), ns=4, thick=0.012, rim=w.pipe, rim_w=0.012, rim_h=0.006)
        sheet(p, w.mark, CHEST, k.BD(0.316, 0.351, [(1.1, 1.0), (1.0, 1.07), (0.84, 1.018)], -26, 26), ns=6, thick=0.01)
    k.hang(w.red, w.collar_, [(-0.12, 0), (0.12, 0), (0.15, 0.4), (0, 0.45), (-0.15, 0.4)], at=(0, -0.412, 0.66), tilt=0.1, rim_w=0.028)
    with k.on('chest') as p:
        for q in (-1, 1): tube(p, w.pipe, [(0.0, -0.44, 0.63), (0.05 * q, -0.45, 0.55), (0.11 * q, -0.462, 0.47)], [0.007] * 3, HIPS, sides=5)


def korkron(k, w):
    F, G, B = trunk(k, w, m='matte', belt=w.plate, h=0.15, collar=w.collar_, skirt=[w.plate, w.panel, w.plate], L=0.25); horde_tabard(k, w)
    with k.on('waist', 'metal') as p: emblem(p, w.plate, B, 0.7, 0, 0.19, 0.14, HIPS, w.rim, out=0.045, pts=((-1, 0.75), (-0.45, 1), (0.45, 1), (1, 0.75), (0.85, -0.15), (0, -1.15), (-0.85, -0.15))); emblem(p, w.rim, B, 0.7, 0, 0.09, 0.07, HIPS, w.rim, out=0.07, pts=HORDE)
@tier('knight95', lift=1.35, **_horde, rim=rolled(0x8a8078), plate=framed(edged(worn(0x5c5048, 5, 0.6, 1.25)), 0x8a7c6c, 0.05), panel=framed(worn(0x8a4024, 6, 0.6, 1.25), 0x6c5e50, 0.09), under=hide(0x402c22, 7), glove=hide(0x4c3426, 8), breast=woven(0x8c1c14, 9))
def korkron_(k, w): korkron(k, w)
# (the Reavers': the same plate, their tabard dark red, its mark in cream)
@tier('knight96', lift=1.35, **{**_horde, 'orange': woven(0x7c1418, 15), 'mark': crest(woven(0x7c1418, 15), 0xf0e6d4, mark_horde), 'pipe': rolled(0xf0e6d4)}, rim=rolled(0x8a8078), plate=framed(edged(worn(0x5c2c28, 5, 0.6, 1.25)), 0x8a7c6c, 0.05), panel=framed(worn(0x7c2c24, 6, 0.6, 1.25), 0x6c5e50, 0.09), under=hide(0x402c22, 7), glove=hide(0x4c3426, 8), breast=woven(0x8c1c14, 9))
def reaver_(k, w): korkron(k, w)


def axethrower(k, w):
    k.lames(2, 0.18, w.mail, w.rim, sleeve=w.mail, m='metal'); k.cap(w.hide_, w.bone_, 0.31, m='metal', deep=0.4, h=0.45, rim_w=0.05)
    with k.on('shoulders', 'matte', True, True) as p:
        tuft_ring(p, w.fur, Q - AX * 0.1, AX, FRONT, 0.32, 0.33, 0.1, 18, SHO, flare=0.35)
        plaque(p, w.strap_, w.bone_, [(-0.2, -0.1), (0.2, -0.12), (0.22, 0.1), (-0.2, 0.12)], Q + V(0.08, -0.14, 0.26), (0.85, -0.2, -0.45), (0.1, 1, -0.3), SHO, thick=0.05, rim_w=0.02)
        tube(p, w.log_, [Q + V(-0.24, -0.16, 0.3), Q + V(-0.06, -0.16, 0.42), Q + V(0.02, -0.16, 0.46)], [0.1, 0.1, 0.098], SHO, sides=9)
        for y, z, L in ((-0.2, 0.06, 0.44), (-0.03, 0.1, 0.52), (0.14, 0.06, 0.44)): great_horn(p, w.claw, Q + V(0.2, y, z), (1, y * 0.6, -0.1), L, 0.075, SHO, curl=(-0.35, 0, -0.85), sides=7, n=6, power=0.75)
        for x, y in ((0.0, -0.3), (0.14, -0.27), (0.04, 0.2)): great_horn(p, w.bone_, Q + V(x, y, 0.2), (0.2, y, 0.8), 0.1, 0.03, SHO, sides=5, n=3, power=1.0)
    F, G, B = trunk(k, w, m='matte', belt=w.belt, h=0.12, collar=w.collar_, skirt=[w.mail], L=0.24, seg=((30, 100),)); horde_tabard(k, w); badge(k, w, B, w.belt, pts=HEX, r=(0.11, 0.08))
    k.glove(w.glove, w.mail, w.rim, m='metal'); C = k.bracer(w.mail, w.rim, r=0.15, w=0.13, flare=1.4, m='metal'); k.leg('legs', w.under); k.thigh(w.mail, w.rim, m='metal'); k.knee(w.mail, w.rim, 1.35, m='metal')
    with k.on('legs', 'metal', True) as p: sheet(p, w.mail, ll(), k.LEG(0.125, 0.13, [(0.25, 1.1), (0.17, 1.05), (0.09, 0.92)], 125, keel=0.03, kw=50), ns=12, rim=w.rim, rim_w=0.018)
    k.gem('hands', w.gem_g, C.at(200, *C.row_at(0.03), 0.02), (0.05, 0.03, 0.03), la(), True)
@tier('rogue95', glow=0x9070ff, lift=1.35, **_horde, rim=rolled(0x5c5a68), hide_=hide(0x5c3a24, 5), strap_=hide(0x2c2a34, 6), bone_=worn(0xc8b48c, 7, 0.7, 1.2), log_=banded(worn(0x9c8468, 8, 0.6, 1.2), 0x6c543c, 5), claw=fade(worn(0x3c2418, 9, 0.6, 1.2), 0x8c6444, 0.6), fur=pelt(0xb8a078, 10), mail=framed(edged(hide(0x34323e, 11)), 0x5c5a68, 0.05), under=hide(0x5c1c1c, 12), glove=hide(0x5c2024, 13), belt=framed(studs(hide(0x4c4238, 14), 0x9c9080, n=6), 0x6c6050, 0.1), breast=woven(0x8c1c14, 15), gem_g=bright(0x7050ff))
def axethrower_(k, w): axethrower(k, w)


def battlemage(k, w):
    wings(k, w); F, G, B = trunk(k, w, m='matte', belt=w.belt, h=0.18, collar=w.trim_, skirt=[w.cloth, w.dark_], L=0.28, seg=((26, 92), (96, 168)), pouch=w.red, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98))); horde_tabard(k, w)
    with k.on('waist', 'metal') as p: emblem(p, w.dark_, B, 0.69, 0, 0.12, 0.12, HIPS, w.rim, out=0.045, pts=DISC); ring(p, w.gemrim, (0, -0.44, 0.69), 0.06, 0.016, HIPS, Y=(0, 0.05, 1))
    C, N = limbs(k, w, brac=w.sleeve, thigh=w.cloth, knee=w.dark_, greave=w.dark_, toe=w.dark_, kk=1.25, r=0.13, flare=1.12, bflare=1.35, width=0.13, rim=w.trim_)
    with k.on('hands', 'metal', True) as p: sheet(p, w.trim_, la(), k.ARM(0.7, 0.135, [(0.035, 1.02), (-0.035, 1.0)]), ns=14, thick=0.02, rim=w.trim_, top_rim=True, rim_w=0.014)
@tier('mage95', glow=0xff4030, lift=1.45, **_horde, rim=rolled(0x8c7480), trim_=rolled(0xc89430), cloth=framed(woven(0x35243f, 5, folds=2), 0x8c7480, 0.05), wing=fade(framed(edged(worn(0x5c2838, 6, 0.6, 1.25)), 0x8c7480, 0.05), 0x3c2830, 0.75), dark_=framed(edged(worn(0x3c2c3c, 7, 0.6, 1.3)), 0x8c7480, 0.06), tooth=fade(worn(0x6a6670, 8, 0.6, 1.2), 0xe0dce0, 0.5), sleeve=woven(0x9c1c14, 9, folds=2), under=woven(0x8c1814, 10), glove=hide(0x7c2018, 11), belt=framed(studs(hide(0x34283a, 12), 0xc8c4c8, n=9), 0x8c7480, 0.1), breast=woven(0x8c1c14, 13), gemrim=rolled(0xe04838), gem_g=bright(0xff3a28))
def battlemage_(k, w): battlemage(k, w)


# ═════════ Wushoolay of the Edge of Madness: shoulders of lapped lames by turns plum and green, a brown vest strung with teeth, long gauntlets with green rings, plum scale breeches ═════════
def wushoolay(k, w):
    hy = k.hc[1]; B = k.band(w.leather, w.rim, z=1.83, h=0.036, m='matte')
    with k.on('head', 'matte') as p:  # the band's cheek straps, and the green cloth over his nose and mouth
        sheet(p, w.veil, HEAD, k.HD(0.425, 0.475, [(1.6, 1.04, 0.05), (1.48, 1.06, 0.07), (1.32, 0.98, 0.05), (1.14, 0.7, 0.0)], -74, 74, keel=0.05, kw=40), ns=12, thick=0.014, rim=w.veilrim, top_rim=True, rim_w=0.016, rim_h=0.006)
        for q in (-1, 1): sheet(p, w.leather, HEAD, k.HD(0.43, 0.47, [(1.82, 1.02), (1.66, 1.05), (1.54, 1.05)], *sorted((q * 58, q * 72))), ns=3, thick=0.02, rim=w.rim, rim_w=0.012)
        plaque(p, w.leather, w.rim, [(-0.07, 0.03), (0.0, 0.06), (0.07, 0.03), (0.05, -0.03), (0.0, -0.08), (-0.05, -0.03)], (0, hy - 0.475, 1.83), (1, 0, 0), UP, HEAD, thick=0.03, rim_w=0.012)
    k.gem('head', w.gem_, (0, hy - 0.5, 1.83), (0.024, 0.016, 0.024), HEAD, m='metal')
    k.arm('shoulders', w.sleeve)
    with k.on('shoulders', 'matte', True, True) as p:  # five lames, each out from under the last, down over the arm; a green plate with a boss at the neck
        for i in range(5, 0, -1):
            t = i / 5; o = V(-0.17 + 0.092 * i, 0, 0.05 - 0.15 * t * t); ax = V(1, 0, 0.5 - 1.05 * t).normalized()
            sheet(p, w.lame if i % 2 else w.lame2, SHO, Sheet(Q + o, ax, UP, 0.205 + 0.03 * math.sin(math.pi * t), 0.265 + 0.02 * math.sin(math.pi * t), [(-0.1, 0.93), (0.0, 1.0), (0.075, 1.05)], -128, 128), ns=12, thick=0.03, rim=w.edge, top_rim=False, rim_w=0.022, rim_h=0.012)
        plaque(p, w.lame2, w.edge, [(-0.13, -0.2), (0.13, -0.2), (0.15, 0.08), (0.08, 0.2), (-0.08, 0.2), (-0.15, 0.08)], Q + V(-0.17, -0.05, 0.1), (0, 1, 0), (-0.35, 0, 1), SHO, thick=0.05, rim_w=0.022)
        ball(p, w.edge, Q + V(-0.2, -0.05, 0.17), (0.04, 0.045, 0.04), SHO, rings=5, sides=9)
    for x in (0.4, 0.46):  # bones and beads strung round the upper arm
        with k.on('shoulders', 'matte', True) as p:
            for a in range(0, 360, 36): t = math.radians(a); ball(p, w.tooth if a % 72 else w.bead, (x, 0.118 * math.sin(t), 1.107 + 0.118 * math.cos(t)), (0.038, 0.016, 0.016), ua(), rings=4, sides=6)
    F, G, W_ = trunk(k, w, m='matte', belt=w.belt, h=0.1, collar=w.leather, rows=((1.16, 0.8), (1.08, 0.94), (0.97, 1.0), (0.85, 0.98), (0.74, 0.98)))
    with k.on('chest', 'matte') as p:
        sheet(p, w.skin_, CHEST, k.BD(0.312, 0.332, [(1.2, 0.84), (1.1, 0.97), (0.98, 1.0)], -24, 24), ns=6, thick=0.012, rim=w.cord, rim_w=0.02)  # (the vest open on his chest)
        for i, a in enumerate((-22, -13, -4.5, 4.5, 13, 22)): great_horn(p, w.tooth, F.at(a, *F.row_at(0.985 - 0.035 * math.cos(math.radians(a * 3.5))), 0.03), (0.0, -0.12, -1), 0.13, 0.03, CHEST, curl=(0, -0.2, 0), sides=6, n=4, power=0.9)
    k.gem('chest', w.gem_, F.at(-34, *F.row_at(1.06), 0.03), (0.026, 0.018, 0.026), CHEST, m='metal'); k.gem('chest', w.gem_, F.at(34, *F.row_at(1.06), 0.03), (0.026, 0.018, 0.026), CHEST, m='metal')
    k.glove(w.plum, w.plum, w.edge); C = k.bracer(w.plum, w.ring_, x=0.62, r=0.128, w=0.15, flare=1.42, rim_w=0.03)
    with k.on('hands', 'matte', True) as p:  # the thick green ring at the elbow, its points, and a thinner one at the wrist
        for x, r, th in ((0.475, 0.185, 0.032), (0.755, 0.128, 0.02)): ring(p, w.ring_, (x, 0, 1.107), r, th, la(), Y=(1, 0, 0), sq=1.0)
        for a in range(20, 360, 40): t = math.radians(a); great_horn(p, w.ring_, (0.475, 0.185 * math.sin(t), 1.107 + 0.185 * math.cos(t)), (-0.3, math.sin(t), math.cos(t)), 0.07, 0.03, la(), sides=5, n=2, power=1.0)
    k.leg('legs', w.scale, hi=0.62); k.leg('legs', w.wrap, lo=0.13, hi=0.24)
    with k.on('legs', 'matte', True) as p:
        tuft_ring(p, w.fur, V(LX, 0, 0.32), V(0, 0, 1), FRONT, 0.112, 0.112, 0.12, 13, ll(), flare=0.35)
        for z in (0.225, 0.145): sheet(p, w.gold, ll(), k.LEG(0.112, 0.118, [(z + 0.022, 1.0), (z - 0.022, 1.0)]), ns=12, thick=0.02, rim=w.gold, top_rim=True, rim_w=0.01)
@tier('rogue96', glow=0x303030, lift=1.3, dark=DK, under=hide(0x2c1c30, 17), glove=hide(0x4c3054, 18), rim=rolled(0xb08a78), leather=hide(0x54302e, 1), veil=fade(woven(0x1c6a54, 2, folds=2), 0x3aa88a, 0.6), veilrim=woven(0x1c5a48, 3), gem_=worn(0x5c3c6c, 4, 0.7, 1.3), sleeve=hide(0x3c2440, 5), lame=edged(worn(0x36183a, 6, 0.6, 1.25)), lame2=edged(worn(0x24503e, 7, 0.6, 1.25)), edge=rolled(0x64608a), tooth=worn(0xe0cc90, 8, 0.75, 1.15), bead=worn(0x7a4a8c, 9), belt=framed(hide(0x1e1a22, 10), 0x7a6a88, 0.12), breast=framed(scrolls(hide(0x7a4a18, 11), 0xc89438, reps=2), 0x5a3668, 0.07), skin_=hide(0x6a8c90, 12), cord=rolled(0x5a3a6c), plum=scales(0x3c2040, 0x64406c, 3, 5), ring_=worn(0x246a30, 13, 0.6, 1.3), scale=scales(0x34182c, 0x5c3850, 4, 6), wrap=studs(hide(0x2a1c30, 14), 0xb08a4c, n=6), fur=pelt(0x3a6c50, 15), gold=worn(0xb08430, 16, 0.6, 1.2))
def wushoolay_(k, w): wushoolay(k, w)
