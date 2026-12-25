# The Death Knight's armour, each sculpted after WoW's own Death Knight's (the census: mobs/tiers/dreadknight-brief.md on the
# `models` branch): the suit he starts in (his ordinary armour of item levels 51 to 60; `dreadknight0`) and his four sets, Tiers 7 to 10.
# WoW has none before Tier 7, so neither do we (Steve 2026-12-25). tiers.py builds them.
from tierkin import *
SETS = {}


def tier(name, glow=None, lift=1.25, **paint):
    """tierkin's register, its paint lifted a little (WoW's own are lit from within; ours are dark metal under one sun) and its fires kept deep."""
    up = lambda f, k_: lambda u, v: np.clip(f(u, v) * k_, 0, 1)
    pal = {n: up(f, 1.0 if n in ('dark', 'cape') or n.endswith('_g') else lift) for n, f in paint.items()}
    def reg(fn): SETS[name] = (dict(glow=glow, paint=pal), fn); return fn
    return reg


def lit_skull(k, slot, F, z, size, sw, dark, eye=None, a=0, out_=0.03, bones=CHEST, mirror=False, mouth=False, stand=False):
    """A skull set on the Sheet F, its eyes (and mouth) burning."""
    r = F.row_at(z); at = F.at(a, *r, out_); n = (F.at(a, *r, 0.1) - F.at(a, *r)).normalized(); u = V(0, 0, 1); u = (u - n * u.dot(n)).normalized(); s = u.cross(n)
    with k.on(slot, 'matte', mirror, stand) as p: skull3(p, sw, dark, at, size, bones, n=n)
    if eye:
        for q in (-1, 1): k.gem(slot, eye, at + (s * 0.041 * q + u * -0.004 + n * 0.062) * size, (0.024 * size, 0.014 * size, 0.018 * size), bones, mirror, stand)
        if mouth: k.gem(slot, eye, at + (u * -0.095 + n * 0.05) * size, (0.034 * size, 0.018 * size, 0.045 * size), bones, mirror, stand)


def flame(k, sw, at, L=0.5, r=0.1, n=4, slot='shoulders', bones=SHO, lean=(0.1, 0.05, 1), mirror=True):
    """Tongues of fire standing up from `at`."""
    with k.on(slot, 'glow', mirror, mirror) as p:
        for i in range(n):
            t = i * 2.4; o = V(math.cos(t), math.sin(t), 0) * r * 0.55 * (i > 0)
            great_horn(p, sw, V(*at) + o, V(*lean) + o * 2, L * (1 - 0.16 * i), r * (1 - 0.1 * i), bones, curl=(math.sin(t) * 0.7, 0.1, 0.2), sides=6, n=7, power=0.8)


def robe_front(k, w, front, fw, side, sa, sw, top=0.62):
    """A robe's panels, set out clear of its folds."""
    for a in (-sa, sa): k.panel(side, w.rim, w=sw, bottom=0.17, top=top, at=a, k=1.13, ns=4, out=0.028)
    k.panel(front, w.rim, w=fw, bottom=0.14, top=top, k=1.16, out=0.035)


def tribal(base, line, reps=1, w=0.05):
    """Thorned lines curling up either side of the middle, meeting in points."""
    t = hexc(line)
    def fn(u, v):
        x = np.abs(((u * reps) % 1) - 0.5) * 2; m = np.zeros_like(x)
        for k_, o in ((1.0, 0.0), (1.0, 0.5)):
            y = (v * 2.4 + o) % 1; c = 0.18 + 0.7 * y ** 0.7; m = np.maximum(m, np.exp(-((x - c) / (w * (1.5 - y))) ** 2) * (y > 0.03)); m = np.maximum(m, np.exp(-((x - 0.95 + 0.6 * (1 - y) ** 2) / w) ** 2) * (y > 0.4) * 0.9)
        m = np.clip(m * 1.3, 0, 1); b = base(u, v); ink = np.exp(-((x - 0.5) / 0.9) ** 2) * 0
        return b * (1 - m) + t[None, None] * m * (0.7 + 0.45 * v) + ink
    return fn


def teeth_row(p, sw, S, z, angles, L, r, bones, up=False, out_=0.02, lean=0.25):
    """Teeth set along a Sheet, pointing down (or up)."""
    for i, a in enumerate(angles):
        q = S.at(a, *S.row_at(z), out_); n = (S.at(a, *S.row_at(z), 0.1) - S.at(a, *S.row_at(z))).normalized()
        great_horn(p, sw, q, n * lean + V(0, 0, 1 if up else -1), L * (1.25 if i % 2 == 0 else 0.85), r, bones, curl=n * -0.3, sides=6, n=4, power=0.75)


# ═════════ Tier 0, the Acherus Knight's: what he rises in. Near-black plate and grave cloth, slab shoulders set with studs, skulls that still see ═════════
@tier('dreadknight0', glow=0x4a7cff, plate=framed(worn(0x3c3a4c, 1, 0.55, 1.3), 0x77768e, 0.05), slab=studs(framed(worn(0x363444, 2, 0.55, 1.3), 0x6a687e, 0.05), 0x8a88a0, n=5, y=0.12, r=0.12), rim=rolled(0x6c6a82), stud=worn(0x6a6880, 3, 0.55, 1.3), hood=woven(0x2e2a3a, 4, folds=3), robe=woven(0x2a2434, 5, folds=5), hem=framed(woven(0x3a3444, 6), 0x5a5468, 0.1), front=framed(woven(0x54405e, 7, folds=2), 0x3c3044, 0.06), side=framed(worn(0x343242, 8, 0.55, 1.25), 0x6a687e, 0.06), under=woven(0x2a2634, 9), glove=hide(0x3a3440, 10), dark=DK, skull=bone(0x8088a8, 11), breast=framed(woven(0x322e40, 12, folds=2), 0x5a5870, 0.05), fur=pelt(0x4a3c40, 13), eye_g=bright(0x6a9cff), cape=cape_cloth(woven(0x3a4660, 14, folds=3), 0x6c6a82, mark_skull))
def acherus(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.1, tip=(0, 0.1), deep=0.04, a=0.95, r=0.03); k.mantle(w.hood, w.rim, a=15); k.inside(w.dark, a=70, rows=((1.92, 0.9), (1.6, 1.0), (1.2, 0.86)))
    eyes(k, w.eye_g, z=1.66, x=(0.05, 0.14, 0.24), r=0.05, up=0.04, y=0.47)
    k.lames(2, 0.2, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.plate, w.rim, 0.33, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # a broad slab laid over it, turned up at the neck, square at its end
        S = Sheet(Q + V(0.02, 0, 0.02), V(0.32, 0, 1).normalized(), FRONT, 0.4, 0.37, [(0.19, 0.62), (0.17, 0.86), (0.08, 1.02), (-0.06, 1.1)], 0, 360); sheet(p, w.slab, SHO, S, ns=8, rim=w.rim, top_rim=True, rim_w=0.04, cap=0.22)
        plaque(p, w.plate, w.rim, [(-0.27, -0.06), (0.27, -0.06), (0.24, 0.24), (0, 0.3), (-0.24, 0.24)], Q + V(-0.17, 0, 0.1), (0, -1, 0), (-0.22, 0, 1), SHO, thick=0.045, rim_w=0.03)
        for x, y, z in ((0.12, -0.17, 0.16), (0.27, -0.12, 0.08), (0.27, 0.12, 0.08), (0.12, 0.17, 0.16), (0.16, 0.0, 0.2), (0.0, -0.22, 0.17), (0.32, 0.0, 0.04)): great_horn(p, w.stud, Q + V(x, y, z - 0.03), (x * 1.4, y * 1.6, 0.8), 0.17, 0.06, SHO, sides=4, n=2, power=1.0)
    with k.on('shoulders', 'matte', True) as p: tuft_ring(p, w.fur, (0.56, 0, 1.107), (-1, 0, 0), UP, 0.13, 0.13, 0.1, 11, ua(), flare=0.35)
    F, G, B = trunk(k, w, m='matte', back=w.plate, collar=w.hood, belt=w.plate, h=0.11, rows=((1.18, 0.78), (1.08, 0.92), (0.97, 1.0), (0.85, 0.98)))
    lit_skull(k, 'chest', G, 1.05, 1.15, w.skull, w.dark, w.eye_g); lit_skull(k, 'waist', B, 0.69, 1.0, w.skull, w.dark, w.eye_g, bones=HIPS)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): chain(p, w.rim, G.at(12 * q, *G.row_at(1.03), 0.03), G.at(68 * q, *G.row_at(1.04), 0.03), 0.05, 7, CHEST, r=0.02)
    gown(k, w, w.robe, w.hem, front=w.front, fw=17, side=w.side, sa=52, sw=10, brac=w.plate, back=w.plate, m='metal', hem_h=0.14, shoe=w.plate); robe_front(k, w, w.front, 15, w.side, 40, 11)
    with k.on('hands', 'metal', True) as p:
        for y in (-0.06, 0.0, 0.06): ball(p, w.stud, (0.6, y, 1.107 + 0.155), (0.018, 0.018, 0.014), la(), rings=4, sides=6)
    k.cape(w.cape)


# ═════════ Tier 0.5, the Lost Catacomb: pale verdigris plate over purple grave cloth, a dead king's skull between spreading horns, skulls aflame ═════════
@tier('dreadknight7', glow=0xff1810, plate=framed(tribal(worn(0x38343a, 1, 0.55, 1.35), 0xb08466), 0xa87c60, 0.05), copper=framed(edged(worn(0xa07860, 2, 0.5, 1.25)), 0xd0a888, 0.05), rim=rolled(0xb08a6c), black=framed(worn(0x323036, 3, 0.55, 1.4), 0x6a5a54, 0.05), spike=fade(worn(0xb08a74, 4, 0.5, 1.2), 0xe0c8b0, 0.9), under=tribal(worn(0x2c2a30, 5, 0.6, 1.25), 0x8a684e, reps=2, w=0.04), glove=framed(worn(0x34323a, 6, 0.55, 1.35), 0x8a6a54, 0.06), dark=DK, breast=framed(tribal(worn(0x343238, 7, 0.55, 1.35), 0xb89070), 0xb08a6c, 0.05), skull=bone(0xc09c84, 8), belt=framed(edge_line(worn(0x9a6e38, 9, 0.5, 1.2), 0xe0b060, ((0.5, 0.1),)), 0xc89850, 0.12), cuff=chevrons(worn(0xa07a66, 10, 0.55, 1.2), (0x5a4038,), n=1, w=0.0), red_g=bright(0xff2010), eye_g=bright(0xffe8d8), gold=worn(0xc89848, 11, 0.5, 1.2), cape=cape_cloth(woven(0x2c2830, 12, folds=3), 0xb08a6c, mark_skull))
def scourgeborne(k, w):
    hx, hy = k.hc
    B, F = helm(k, w.black, w.rim, cheek=w.copper, dark=w.dark, brow=w.copper, open_=17, keel=0.09, jaw=1.12, z=1.8)
    with k.on('head', 'metal') as p:
        for q in (-1, 1):  # jagged horns up from the temples, barbed on their outer edge
            plaque(p, w.copper, w.rim, [(0, -0.12), (0.12, -0.1), (0.2, 0.06), (0.3, 0.1), (0.27, 0.2), (0.38, 0.3), (0.3, 0.38), (0.36, 0.54), (0.16, 0.78), (0.18, 0.5), (0.08, 0.3), (0.0, 0.1)], (0.26 * q, hy - 0.16, 1.98), (q, -0.1, 0), (0, 0, 1), HEAD, thick=0.075, rim_w=0.026)
            spine_tube(p, w.copper, [V(0.14 * q, hy - 0.57, 1.66), V(0.13 * q, hy - 0.59, 1.45), V(0.09 * q, hy - 0.58, 1.26), V(0.07 * q, hy - 0.52, 1.1)], [0.03, 0.045, 0.04, 0.012], HEAD, sides=6)
        plaque(p, w.gold, w.rim, [(0, -0.12), (0.12, 0.0), (0.18, 0.18), (0.09, 0.12), (0, 0.26), (-0.09, 0.12), (-0.18, 0.18), (-0.12, 0.0)], (0, hy - 0.5, 2.02), (1, 0, 0), (0, 0.35, 1), HEAD, thick=0.05, rim_w=0.022)
    with k.on('head') as p: skull3(p, w.skull, w.dark, (0, hy - 0.53, 2.02), 0.95, HEAD, n=(0, -1, 0.35))
    eyes(k, w.eye_g, r=0.05, y=0.485, x=(0.05, 0.14, 0.25))
    k.lames(3, 0.21, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.plate, w.rim, 0.33, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        for (x, y, z), d, L, r, c in (((0.14, -0.1, 0.15), (1, -0.18, 0.05), 0.78, 0.125, 0.5), ((0.16, -0.06, -0.06), (1, -0.15, -0.28), 0.82, 0.12, 0.75), ((0.1, 0.18, 0.08), (0.9, 0.45, 0.0), 0.5, 0.095, 0.5)): great_horn(p, w.spike, Q + V(x, y, z), d, L, r, SHO, curl=(0, 0, c), sides=8, n=8, power=0.8, bands=((0.07, w.copper, 1.2, 0.12),))
        plaque(p, w.black, w.rim, [(-0.06, -0.1), (0.16, -0.08), (0.17, 0.08), (0.1, 0.15), (0.14, 0.24), (0.06, 0.3), (0.12, 0.4), (0.12, 0.58), (-0.04, 0.4), (-0.1, 0.12)], Q + V(-0.06, 0.1, 0.14), (1, -0.35, 0), (-0.05, 0, 1), SHO, thick=0.06, rim_w=0.022)
        for q_ in ((0.06, -0.24, 0.2), (0.2, -0.2, 0.1)): ring(p, w.rim, Q + V(*q_), 0.055, 0.018, SHO, X=(1, 0.2, 0), Y=(0, 0.4, 1), n=11)
        plaque(p, w.copper, w.rim, [(-0.18, -0.08), (0.18, -0.12), (0.2, 0.08), (0.02, 0.22), (-0.16, 0.12)], Q + V(0.06, -0.29, 0.06), (1, 0.15, 0), (0.05, 0.35, 1), SHO, thick=0.045, rim_w=0.026)
    k.gem('shoulders', w.red_g, Q + V(0.2, -0.24, -0.05), (0.06, 0.03, 0.028), SHO, True, True)
    F, G, B = trunk(k, w, collar=w.copper, waist=w.black, wrim=w.rim, belt=w.belt, h=0.12, skirt=[w.plate, w.black, w.plate], L=0.17, back=w.plate)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): plaque(p, w.copper, w.rim, [(0, -0.28), (0.05, -0.24), (0.12, 0.0), (0.12, 0.18), (0.06, 0.2), (0.05, 0.0), (0.0, -0.12)], G.at(6 * q, *G.row_at(1.0), 0.035), (q, 0.3, 0), (0, 0.05, 1), CHEST, thick=0.03, rim_w=0.014)
    lit_skull(k, 'chest', G, 1.02, 1.35, w.skull, w.dark, w.red_g, out_=0.03)
    k.gem('waist', w.red_g, B.at(0, *B.row_at(0.68), 0.03), (0.042, 0.022, 0.034), HIPS)
    C, N = limbs(k, w, brac=w.plate, thigh=w.plate, greave=w.plate, toe=w.black, r=0.155, flare=1.35, bflare=1.35, cuff=None)
    with k.on('feet', 'metal', True) as p:  # a wide ribbed cuff flared out over the knee
        U = k.LEG(0.128, 0.135, [(0.39, 1.4), (0.33, 1.3), (0.27, 1.06)], 180, keel=0.01); sheet(p, w.cuff, ll(), U, ns=16, thick=0.025, rim=w.rim, top_rim=True, rim_w=0.02)
        for a in range(-160, 161, 32): spine_tube(p, w.rim, [U.at(a, *U.row_at(0.38), 0.01), U.at(a, *U.row_at(0.33), 0.018), U.at(a, *U.row_at(0.275), 0.01)], [0.006, 0.012, 0.006], ll(), sides=4)
    lit_skull(k, 'feet', k.LEG(0.115, 0.125, [(0.3, 1.05), (0.1, 1.0)]), 0.21, 0.85, w.skull, w.dark, w.red_g, bones=ll(), mirror=True, out_=0.02); k.gem('hands', w.red_g, (0.6, -0.05, 1.107 + 0.165), (0.04, 0.02, 0.02), la(), True); k.cape(w.cape)


# ═════════ Tier 8, Darkruned: violet-black plate, tall square-bent horns, and a howling skull across the whole breast with cold fire in its mouth ═════════
@tier('dreadknight8', glow=0x2478ff, plate=framed(edged(worn(0x4a4660, 1, 0.55, 1.3)), 0x83829a, 0.05), rim=rolled(0x8c8ca2), grey=framed(edged(worn(0x84849a, 2, 0.5, 1.2)), 0xb0b0c4, 0.05), under=worn(0x343046, 3, 0.6, 1.25), glove=framed(worn(0x443f58, 4, 0.55, 1.3), 0x7c7b92, 0.06), dark=DK, breast=framed(studs(worn(0x46425c, 5, 0.55, 1.3), 0x85849c, n=6, y=0.75, r=0.08), 0x8c8ca2, 0.05), skull=bone(0x807e96, 6), black=worn(0x343046, 7, 0.55, 1.35), thigh=framed(edge_line(worn(0x48445c, 8, 0.55, 1.3), 0x7c7b92, ((0.5, 0.05),)), 0x8c8ca2, 0.06), eye_g=bright(0x50a4ff), fire_g=lambda u, v: hexc(0x2070f0)[None, None] * (1.1 - 0.6 * v), cape=cape_cloth(woven(0x33304a, 9, folds=3), 0x8c8ca2, mark_skull))
def darkruned(k, w):
    hx, hy = k.hc
    B, F = helm(k, w.plate, w.rim, cheek=w.plate, dark=w.dark, brow=w.plate, open_=11, keel=0.13, top=2.2, jaw=1.24); eyes(k, w.eye_g, r=0.044, up=0.08)
    with k.on('head', 'metal') as p:
        plaque(p, w.plate, w.rim, [(0, -0.3), (0.09, -0.06), (0.14, 0.1), (0, 0.46), (-0.14, 0.1), (-0.09, -0.06)], (0, hy - 0.57, 1.92), (1, 0, 0), (0, 0.4, 1), HEAD, thick=0.05, rim_w=0.022, warp=lambda x, y: -abs(x) * 0.4)
        for q in (-1, 1):  # out, sharply up, in, and up again: planes, not curves
            pts = [V(0.34 * q, hy - 0.08, 1.86), V(0.62 * q, hy - 0.08, 2.0), V(0.72 * q, hy - 0.06, 2.2), V(0.62 * q, hy - 0.04, 2.46), V(0.42 * q, hy - 0.02, 2.62), V(0.38 * q, hy, 2.92)]; spine_tube(p, w.grey, pts, [0.11, 0.12, 0.115, 0.095, 0.075, 0.0], HEAD, sides=5, squash=(1, 0.7))
            for x, z, dz in ((0.5, 1.88, -0.5), (0.4, 1.8, -0.7), (0.6, 1.95, -0.3)): great_horn(p, w.grey, (x * q, hy - 0.12, z), (0.5 * q, -0.2, dz), 0.17, 0.05, HEAD, sides=5, n=3)
        for x in (-0.2, -0.12, -0.04, 0.04, 0.12, 0.2): great_horn(p, w.grey, (x, hy - 0.56 + abs(x) * 0.35, 1.45), (0, -0.08, -1), 0.2 - abs(x) * 0.3, 0.032, HEAD, sides=5, n=3)
    with k.on('head', 'glow') as p: spine_tube(p, w.eye_g, [V(0, hy - 0.52, 1.42), V(0, hy - 0.54, 1.32), V(0, hy - 0.5, 1.2)], [0.03, 0.06, 0.02], HEAD, sides=6)
    with k.on('head', 'metal') as p: sheet(p, w.plate, HEAD, k.HD(0.5, 0.55, [(1.36, 1.08), (1.24, 1.0), (1.12, 1.04)], 24, 336), ns=16, rim=w.rim, top_rim=True, rim_w=0.03)
    k.lames(3, 0.21, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.plate, w.rim, 0.33, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        T = Sheet(Q + V(0.08, 0, -0.02), V(0.1, 0, 1).normalized(), FRONT, 0.4, 0.34, [(0.12, 0.6), (0.09, 0.95), (0.0, 1.05), (-0.08, 1.08)], 0, 360); sheet(p, w.plate, SHO, T, ns=6, rim=w.grey, rim_w=0.05, rim_h=0.025, cap=0.14)
        plaque(p, w.grey, w.rim, [(-0.3, -0.12), (0.3, -0.12), (0.34, 0.22), (0.24, 0.52), (0.18, 0.28), (0, 0.2), (-0.18, 0.28), (-0.24, 0.52), (-0.34, 0.22)], Q + V(-0.17, 0.0, 0.14), (0, -1, 0), (-0.12, 0, 1), SHO, thick=0.07, rim_w=0.034)
        for (x, y, z), d, L, c in (((0.3, -0.2, 0.04), (0.9, -0.3, 0.2), 0.44, (-0.5, 0, 1.6)), ((0.38, 0.0, 0.04), (1, 0, 0.2), 0.52, (-0.6, 0, 1.6)), ((0.3, 0.2, 0.04), (0.9, 0.3, 0.2), 0.42, (-0.5, 0, 1.6))): great_horn(p, w.grey, Q + V(x, y, z), d, L, 0.09, SHO, curl=c, sides=5, n=6, power=0.7)
        for y in (-0.24, 0.0, 0.22): great_horn(p, w.grey, Q + V(0.4, y, -0.08), (1, y, -0.1), 0.15, 0.05, SHO, sides=4, n=2)
        spine_tube(p, w.black, [Q + V(0.1, -0.02, 0.1), Q + V(0.1, -0.02, 0.2), Q + V(0.12, -0.02, 0.27)], [0.14, 0.13, 0.17], SHO, sides=8)
    flame(k, w.fire_g, Q + V(0.12, -0.02, 0.24), 0.46, 0.115, 5, lean=(0.15, 0.05, 1))
    F, G, B = trunk(k, w, collar=w.plate, belt=w.plate, h=0.1, waist=w.plate, wrim=w.rim, skirt=[w.plate, w.black, w.plate], L=0.18, back=w.plate)
    with k.on('chest', 'metal') as p:
        for z in (1.16, 1.08): plaque(p, w.plate, w.rim, [(0, 0.02), (0.13, -0.02), (0.27, 0.05), (0.27, 0.11), (0.12, 0.06), (0, 0.1), (-0.12, 0.06), (-0.27, 0.11), (-0.27, 0.05), (-0.13, -0.02)], G.at(0, *G.row_at(z), 0.05), (1, 0, 0), (0, 0.12, 1), CHEST, thick=0.03, rim_w=0.012, warp=lambda x, y: -abs(x) ** 1.4 * 0.6)
    lit_skull(k, 'chest', G, 0.95, 2.5, w.skull, w.dark, w.eye_g, bones=SPINE, out_=-0.01, mouth=True)
    with k.on('waist', 'metal') as p: plaque(p, w.plate, w.rim, [(-0.17, 0.08), (0.17, 0.08), (0.12, -0.08), (0, -0.2), (-0.12, -0.08)], (0, -0.4, 0.68), (1, 0, 0), (0, 0.1, 1), HIPS, thick=0.04, rim_w=0.022); plaque(p, w.black, w.rim, [(-0.08, 0.04), (0.08, 0.04), (0, -0.1)], (0, -0.43, 0.68), (1, 0, 0), (0, 0.1, 1), HIPS, thick=0.03, rim_w=0.014)
    C, N = limbs(k, w, brac=w.plate, thigh=w.thigh, knee=w.grey, greave=w.plate, plates=w.plate, kk=1.3, r=0.158, flare=1.4, bflare=1.45)
    with k.on('hands', 'metal', True) as p: great_horn(p, w.grey, (0.54, 0.0, 1.24), (-0.4, 0, 1), 0.16, 0.045, la(), sides=5, n=3)
    with k.on('feet', 'glow', True) as p: [spine_tube(p, w.eye_g, [N.at(8 * q, *N.row_at(0.27), 0.02), N.at(34 * q, *N.row_at(0.285), 0.02)], [0.014, 0.004], ll(), sides=5) for q in (-1, 1)]
    k.cape(w.cape)


# ═════════ Tier 9, Thassarian's: royal blue under pale gold, half-moon fins at the helm and great crescent blades standing on the shoulders ═════════
@tier('dreadknight9', glow=0x40a8f0, plate=framed(worn(0x3e4a72, 1, 0.55, 1.3), 0xb0a878, 0.07), gold=framed(edged(worn(0xa09a70, 2, 0.5, 1.25)), 0xd0c89c, 0.05), rim=rolled(0xb8b080), fin=framed(edged(worn(0xa8a48c, 3, 0.55, 1.2)), 0xd8d0b0, 0.05), blue=framed(woven(0x2c5a80, 4, folds=3), 0xb0a878, 0.05), scarf=woven(0x24547a, 5, folds=3), under=woven(0x2a3a5c, 6), glove=framed(hide(0x4a4a50, 7), 0x8a8460, 0.06), dark=DK, breast=framed(scrolls(worn(0x3c4870, 8, 0.55, 1.3), 0x9098b0, reps=1), 0xb8b080, 0.06), fur=pelt(0xc08a40, 9), skull=bone(0xc4bc94, 10), boot=framed(edged(worn(0x7a6440, 11, 0.55, 1.2)), 0xb8b080, 0.06), thigh=framed(worn(0x42507a, 12, 0.55, 1.3), 0xb8b080, 0.08), gem_g=bright(0x60c0ff), cape=cape_cloth(woven(0x26436c, 13, folds=3), 0xb8b080, mark_skull))
def thassarion(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.gold, top=2.14, keel=0.03, low=1.8); k.sides(p, w.plate, a=64, rim=w.rim); B = k.HD(0.45, 0.505, [(2.02, 0.84, 0.02), (1.9, 1.02, 0.05), (1.78, 1.07, 0.08)], -96, 96, keel=0.08); sheet(p, w.plate, HEAD, B, ns=14, rim=w.rim, top_rim=True, rim_w=0.028)
        for q in (-1, 1):  # the spectacles of the face plate, open round the mouth
            sheet(p, w.plate, HEAD, k.HD(0.455, 0.51, [(1.66, 1.05, 0.05), (1.5, 1.06, 0.05), (1.34, 1.0, 0.03)], *sorted((q * 34, q * 95))), ns=6, rim=w.rim, top_rim=True, rim_w=0.024); spine_tube(p, w.rim, [V(0.03 * q, hy - 0.57, 1.72), V(0.06 * q, hy - 0.58, 1.6), V(0.17 * q, hy - 0.52, 1.55), V(0.33 * q, hy - 0.42, 1.6)], [0.03, 0.04, 0.032, 0.015], HEAD, sides=6)
            # a half-moon standing up either side of the crown, its hollow to the middle
            plaque(p, w.fin, w.rim, [(0.0, -0.22), (0.18, -0.26), (0.32, -0.08), (0.38, 0.14), (0.34, 0.38), (0.22, 0.58), (0.0, 0.74), (0.03, 0.5), (0.03, 0.3), (-0.02, 0.14)], (0.19 * q, hy + 0.0, 1.98), (q, 0.15, 0), (0, 0.04, 1), HEAD, thick=0.06, rim_w=0.03)
        plaque(p, w.gold, w.rim, [(0, -0.2), (0.08, -0.06), (0.11, 0.1), (0, 0.26), (-0.11, 0.1), (-0.08, -0.06)], (0, hy - 0.56, 1.92), (1, 0, 0), (0, 0.3, 1), HEAD, thick=0.05, rim_w=0.022)
    k.gem('head', w.gem_g, (0, hy - 0.58, 1.94), (0.045, 0.028, 0.085), HEAD)
    with k.on('head') as p: sheet(p, w.scarf, HEAD, k.HD(0.43, 0.44, [(1.32, 0.98), (1.2, 1.04), (1.06, 1.24)], 0, 360), ns=18)
    k.lames(3, 0.21, w.blue, w.rim, sleeve=w.blue, m='metal'); k.cap(w.plate, w.rim, 0.33, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        plaque(p, w.fin, w.rim, [(0.0, -0.46), (0.14, -0.34), (0.24, -0.08), (0.26, 0.22), (0.2, 0.5), (0.02, 0.84), (0.02, 0.5), (0.06, 0.34), (-0.02, 0.2), (0.02, 0.0), (-0.06, -0.2)], Q + V(0.2, 0.08, 0.06), (1, -0.35, 0), (0.0, 0, 1), SHO, thick=0.07, rim_w=0.032)
        plaque(p, w.gold, w.rim, [(-0.24, -0.1), (0.24, -0.1), (0.22, 0.14), (0.1, 0.22), (0, 0.16), (-0.1, 0.22), (-0.22, 0.14)], Q + V(-0.18, 0, 0.14), (0, -1, 0), (-0.2, 0, 1), SHO, thick=0.05, rim_w=0.03)
        ring(p, w.gold, Q + V(0.1, -0.36, 0.08), 0.1, 0.028, SHO, X=(1, 0.1, 0), Y=(0, 0.25, 1), n=15); plaque(p, w.gold, w.rim, [(-0.18, 0.12), (0.18, 0.12), (0.2, -0.02), (0, -0.2), (-0.2, -0.02)], Q + V(0.1, -0.31, 0.06), (1, 0.1, 0), (0, 0.25, 1), SHO, thick=0.045, rim_w=0.024)
    k.gem('shoulders', w.gem_g, Q + V(0.1, -0.355, 0.08), (0.075, 0.045, 0.075), SHO, True, True, rings=6, sides=12)
    with k.on('shoulders', 'matte', True) as p: tuft_ring(p, w.fur, (0.6, 0, 1.107), (-1, 0, 0), UP, 0.17, 0.17, 0.15, 14, ua(), flare=0.3)
    F, G, B = trunk(k, w, collar=w.gold, waist=w.gold, wrim=w.rim, belt=w.gold, h=0.12, skirt=[w.plate, w.gold, w.plate], L=0.18, back=w.plate)
    lit_skull(k, 'chest', G, 1.05, 1.5, w.skull, w.dark, w.gem_g, mouth=True)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): plaque(p, w.gold, w.rim, [(0, -0.05), (0.1, -0.08), (0.18, 0.0), (0.2, 0.14), (0.12, 0.06), (0.02, 0.05)], G.at(16 * q, *G.row_at(1.06), 0.03), (q, 0.45, 0), UP, CHEST, thick=0.03, rim_w=0.014)
        emblem(p, w.plate, G, 0.88, 0, 0.09, 0.08, SPINE, w.rim, out=0.045, pts=((-0.9, 0.8), (0, 1), (0.9, 0.8), (0, -1.1)))
    with k.on('chest') as p: tuft_ring(p, w.fur, (0, 0, 0.93), UP, FRONT, 0.32, 0.345, 0.11, 15, SPINE, a0=-75, a1=75, flare=0.15); tuft_ring(p, w.fur, (0, 0, 0.62), UP, FRONT, 0.35, 0.36, 0.17, 22, HIPS, a0=30, a1=330, flare=0.25)
    with k.on('waist', 'glow') as p: teeth_row(p, w.gem_g, B, 0.715, range(-26, 27, 9), 0.075, 0.022, HIPS, out_=0.03, lean=0.0)
    C, N = limbs(k, w, brac=w.gold, thigh=w.thigh, knee=w.gold, greave=w.boot, toe=w.boot, kk=1.35, r=0.155, flare=1.45, bflare=1.45)
    lit_skull(k, 'feet', N, 0.29, 0.95, w.skull, w.dark, w.gem_g, bones=ll(), mirror=True, mouth=True, out_=0.02); k.cape(w.cape)


# ═════════ Tier 10, the Scourgelord's: cold steel blue over fur and scale, a spike set with ice between two curved prongs, blocks of iron at the shoulders ═════════
@tier('dreadknight10', glow=0x10c0d8, plate=framed(edged(worn(0x506880, 1, 0.55, 1.3)), 0x8c949c, 0.06), rim=rolled(0x90969e), grey=framed(edged(worn(0x767c86, 2, 0.5, 1.25)), 0xa8aeb8, 0.05), scale=scales(0x5a5a62, 0x8a8a92, 10, 7), under=hide(0x3e3638, 3), glove=framed(worn(0x4c5060, 4, 0.55, 1.3), 0x80848e, 0.06), dark=DK, breast=framed(studs(worn(0x4e6880, 5, 0.55, 1.3), 0x9aa2aa, n=6, y=0.4, r=0.08), 0x90969e, 0.06), block=framed(edged(worn(0x48627c, 6, 0.55, 1.3)), 0x8c949c, 0.08), fur=pelt(0x78707c, 7), skull=worn(0x7c828a, 8, 0.55, 1.2), brown=framed(hide(0x54423e, 9), 0x80807e, 0.07), strap=hide(0x4a3a34, 10), boot=framed(chevrons(worn(0x4a4e52, 11, 0.55, 1.3), (0x34383c,), n=5, w=0.08, slope=0.0), 0x8c949c, 0.06), gem_g=bright(0x20d8f0), eye_g=bright(0x38e4ff), cape=cape_cloth(woven(0x33404e, 12, folds=3), 0x90969e, mark_skull))
def scourgelord(k, w):
    hx, hy = k.hc
    B, F = helm(k, w.plate, w.rim, cheek=w.plate, dark=w.dark, brow=w.grey, open_=10, keel=0.12, top=2.18, jaw=1.2); eyes(k, w.eye_g, r=0.04)
    with k.on('head', 'metal') as p:
        great_horn(p, w.grey, (0, hy - 0.42, 1.98), (0, 0.06, 1), 1.0, 0.135, HEAD, sides=4, n=6, squash=(1.0, 0.6), power=0.95)
        diamond(p, w.dark, w.rim, (0, hy - 0.5, 2.36), (0, -1, 0.0), UP, 0.07, 0.17, HEAD, thick=0.04)
        for q in (-1, 1):  # the prongs: out from the brow and curling back up to points
            plaque(p, w.grey, w.rim, [(0.0, -0.08), (0.16, -0.1), (0.32, 0.02), (0.38, 0.22), (0.34, 0.44), (0.2, 0.68), (0.22, 0.42), (0.19, 0.24), (0.1, 0.12), (0, 0.1)], (0.18 * q, hy - 0.26, 1.98), (q, 0.05, 0), (0, 0.04, 1), HEAD, thick=0.085, rim_w=0.03)
            for x in (0.07, 0.15): spine_tube(p, w.plate, [V(x * q, hy - 0.59 + x * 0.3, 1.5), V(x * q, hy - 0.61 + x * 0.3, 1.36), V(x * q * 0.9, hy - 0.57 + x * 0.3, 1.16)], [0.035, 0.038, 0.0], HEAD, sides=6)
        for a in (-60, -36, -14, 14, 36, 60): ball(p, w.rim, B.at(a, *B.row_at(1.93), 0.01), (0.022, 0.022, 0.022), HEAD, rings=4, sides=6)
    k.gem('head', w.gem_g, (0, hy - 0.525, 2.36), (0.045, 0.028, 0.125), HEAD, rings=5, sides=8)
    k.lames(3, 0.21, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.block, w.rim, 0.33, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        T = Sheet(Q + V(0.06, 0, 0.06), V(0.34, 0, 1).normalized(), FRONT, 0.41, 0.37, [(0.24, 0.5), (0.2, 0.82), (0.08, 1.0), (-0.12, 1.08)], 0, 360); sheet(p, w.block, SHO, T, ns=7, rim=w.grey, top_rim=True, rim_w=0.05, rim_h=0.025, cap=0.26)
        plaque(p, w.grey, w.rim, [(-0.29, -0.16), (0.29, -0.16), (0.33, 0.1), (0.2, 0.34), (-0.2, 0.34), (-0.33, 0.1)], Q + V(-0.16, 0, 0.18), (0, -1, 0), (-0.28, 0, 1), SHO, thick=0.07, rim_w=0.04)
        plaque(p, w.grey, w.rim, [(x * 0.15, y * 0.15) for x, y in HEX], Q + V(0.02, -0.36, 0.0), (1, 0.1, 0), (0, 0.15, 1), SHO, thick=0.06, rim_w=0.03)
        for (x, y, z), d, L in (((0.36, -0.1, 0.12), (1, -0.15, 0.55), 0.34), ((0.4, 0.06, 0.0), (1, 0.1, 0.1), 0.3), ((0.36, -0.12, -0.08), (1, -0.2, -0.3), 0.26)): great_horn(p, w.grey, Q + V(x, y, z), d, L, 0.085, SHO, sides=4, n=3, power=0.9)
    with k.on('shoulders', 'glow', True, True) as p: ball(p, w.gem_g, Q + V(0.02, -0.415, 0.0), (0.075, 0.03, 0.06), SHO, rings=5, sides=8)
    for z in (0.12, 0.02): k.gem('shoulders', w.gem_g, Q + V(0.33, -0.26, z), (0.022, 0.03, 0.04), SHO, True, True)
    F, G, B = trunk(k, w, collar=w.grey, waist=w.scale, wrim=None, belt=w.plate, h=0.14, skirt=[w.brown, w.plate, w.plate], L=0.24, back=w.plate, seg=((14, 48), (52, 108), (112, 168)))
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): plaque(p, w.plate, w.rim, [(0.03, 0.12), (0.2, 0.13), (0.24, -0.02), (0.14, -0.1), (0.05, -0.07), (0.08, 0.02)], G.at(3 * q, *G.row_at(1.08), 0.04), (q, 0.4, 0), (0, 0.1, 1), CHEST, thick=0.035, rim_w=0.018); great_horn(p, w.grey, (0.15 * q, -0.395, 1.12), (q, 0.15, 0), 0.1, 0.05, CHEST, sides=4, n=2, power=1.0)
        tube(p, w.strap, [(-0.16, -0.4, 1.12), (0, -0.43, 1.12), (0.16, -0.4, 1.12)], [0.026] * 3, CHEST, sides=7); plaque(p, w.grey, w.rim, [(-0.26, -0.05), (0, 0.1), (0.26, -0.05), (0.24, 0.0), (0, 0.17), (-0.24, 0.0)], G.at(0, *G.row_at(0.83), 0.04), (1, 0, 0), (0, 0.05, 1), SPINE, thick=0.03, rim_w=0.012, warp=lambda x, y: -abs(x) ** 1.4 * 0.5)
    lit_skull(k, 'waist', B, 0.71, 1.65, w.skull, w.dark, w.gem_g, bones=HIPS)
    C, N = limbs(k, w, brac=w.plate, thigh=w.plate, greave=w.boot, plates=w.plate, r=0.158, flare=1.4, bflare=1.35)
    with k.on('hands', 'matte', True) as p: tuft_ring(p, w.fur, (0.515, 0, 1.107), (-1, 0, 0), UP, 0.165, 0.165, 0.1, 13, la(), flare=0.35)
    with k.on('feet', 'matte', True) as p: tuft_ring(p, w.fur, (LX, 0, 0.36), UP, FRONT, 0.14, 0.15, 0.12, 13, ll(), flare=0.35)
    lit_skull(k, 'feet', k.LEG(0.115, 0.125, [(0.34, 1.05), (0.1, 1.0)]), 0.3, 0.85, w.skull, w.dark, None, bones=ll(), mirror=True, out_=0.03); k.gem('hands', w.gem_g, (0.6, -0.04, 1.107 + 0.17), (0.05, 0.02, 0.022), la(), True); k.cape(w.cape)
