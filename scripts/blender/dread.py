# The Dread Knight's thirteen sets, Tier 0 to Tier 10, each sculpted after one of WoW's own Death Knight sets (the census:
# mobs/tiers/dreadknight-brief.md on the `models` branch). WoW's class begins with Tier 7, so Tier 0 is its starting suit and
# Tiers 0.5 to 6 are its later sets (Tiers 11 to 18), each where its look belongs: the lava one in the black dragon's lair, the
# bone one in the necropolis. tiers.py builds them.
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


def cracks(base, c, n=5, seed=3, w=0.05): return flow(base, c, n=n, seed=seed, w=w, cu=5, cv=5, halo=0.35, stretch=0.6)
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
@tier('dreadknight05', glow=0x18a0ff, plate=framed(edged(worn(0x8fb4aa, 1, 0.55, 1.2)), 0xa89a8a, 0.07), rim=rolled(0xb4a696), hood=woven(0x5c3c68, 2, folds=3), wrap=framed(woven(0x6a4676, 3, folds=3), 0x8a7a70, 0.08), horn=ringed(0xc8bca4, 0x8a7a66, 9), tooth=bone(0xd0c4b0, 4), skull=bone(0xd8d0c0, 5), brown=framed(worn(0x7a6a60, 6, 0.55, 1.25), 0xb4a696, 0.09), robe=woven(0x56386a, 7, folds=5), hem=scales(0x2c5a86, 0x58a8d8, 7, 5), front=framed(leaves(0x8a8480, 0xb8b0a8, 2, 6), 0xa89a8a, 0.05), side=framed(scrolls(worn(0x86aaa2, 8, 0.55, 1.2), 0x54506a, reps=1), 0xa89a8a, 0.08), under=woven(0x3e2c4a, 9), glove=hide(0x5a4664, 10), dark=DK, breast=framed(edge_line(scrolls(worn(0x94b8ae, 11, 0.55, 1.2), 0x6a625e, reps=1), 0x40a0d0, ((0.1, 0.03),)), 0xb4a696, 0.07), eye_g=bright(0x38b8ff), fire_g=lambda u, v: hexc(0x1c84f0)[None, None] * (1.1 - 0.5 * v), rose=worn(0x7a6448, 12, 0.5, 1.2), cape=cape_cloth(woven(0x4a3058, 13, folds=3), 0xb4a696, mark_skull))
def catacomb(k, w):
    hx, hy = k.hc
    k.hood(w.hood, w.rim, top=2.12, tip=(0, 0.06), deep=0.03, a=0.95, r=0.03); k.mantle(w.wrap, w.rim, a=14); k.inside(w.dark, a=70, rows=((1.92, 0.9), (1.6, 1.0), (1.2, 0.86)))
    with k.on('head') as p:
        skull3(p, w.skull, w.dark, (0, hy - 0.41, 1.66), 3.0, HEAD, n=(0, -1, 0), jaw=True)
        for q in (-1, 1):
            great_horn(p, w.horn, (0.3 * q, hy - 0.1, 1.95), (1 * q, -0.05, 0.05), 0.95, 0.15, HEAD, curl=(-0.35 * q, 0, 1.25), sides=9, n=9, power=0.7, bands=((0.14, w.brown, 1.12, 0.07),))
            ball(p, w.rose, (0.5 * q, hy - 0.22, 2.02), (0.055, 0.05, 0.05), HEAD, rings=5, sides=7); ball(p, w.rose, (0.12 * q, hy - 0.42, 2.06), (0.045, 0.04, 0.04), HEAD, rings=5, sides=7)
    with k.on('head', 'metal') as p:  # the plates that part under his jaw like a moustache
        for q in (-1, 1): plaque(p, w.plate, w.rim, [(0, 0.06), (0.1, 0.02), (0.22, -0.04), (0.33, 0.06), (0.36, 0.3), (0.42, 0.02), (0.34, -0.18), (0.18, -0.26), (0.04, -0.12)], (0.01 * q, hy - 0.5, 1.4), (q, 0.35, 0), (0, 0.1, 1), HEAD, thick=0.045, rim_w=0.022)
    for q in (-1, 1): k.gem('head', w.eye_g, (0.122 * q, hy - 0.57, 1.65), (0.075, 0.04, 0.058), HEAD, rings=5, sides=9)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.wrap, m='metal'); k.cap(w.plate, w.rim, 0.34, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        ring(p, w.brown, Q + V(-0.08, 0, 0.16), 0.27, 0.05, SHO, X=(0, 1, 0), Y=(-0.15, 0, 1), n=17, sides=7); ring(p, w.plate, Q + V(-0.14, 0, 0.18), 0.23, 0.035, SHO, X=(0, 1, 0), Y=(-0.15, 0, 1), n=15)
        for t in np.linspace(-1.3, 1.3, 7): great_horn(p, w.tooth, Q + V(-0.03, 0.25 * math.sin(t), 0.15 + 0.25 * math.cos(t)), (1, 0.3 * math.sin(t), 0.35 * math.cos(t)), 0.19, 0.045, SHO, curl=(0, 0, -0.5), sides=5, n=4)
    X = out(n=(1, -0.55, -0.1), c=(0.22, -0.1, -0.02))
    with k.on('shoulders', 'matte', True, True) as p: skull3(p, w.skull, w.dark, X(0, 0.06, 0), 1.55, SHO, n=(1, -0.55, 0.0)); ball(p, w.rose, X(0, 0.07, 0.17), (0.05, 0.05, 0.05), SHO, rings=5, sides=7); [ball(p, w.rose, X(0.07 * q, 0.05, 0.15), (0.04, 0.04, 0.04), SHO, rings=4, sides=6) for q in (-1, 1)]
    for q in (-1, 1): k.gem('shoulders', w.eye_g, X(0.064 * q, 0.155, -0.006), (0.036, 0.03, 0.03), SHO, True, True)
    flame(k, w.fire_g, X(0.12, -0.05, 0.02), 0.42, 0.075, 4, lean=(0.9, 0.2, 0.8))
    F, G, B = trunk(k, w, collar=w.wrap, belt=w.plate, h=0.14, skirt=[w.plate, w.brown, w.plate], L=0.12, back=w.plate, seg=((14, 50), (54, 108), (112, 168)))
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): plaque(p, w.brown, w.rim, [(0.0, 0.0), (0.12, 0.03), (0.2, 0.12), (0.17, -0.02), (0.06, -0.09)], G.at(3 * q, *G.row_at(0.98), 0.02), (q, 0.3, 0), (0, 0, 1), CHEST, thick=0.03, rim_w=0.014)
        emblem(p, w.brown, G, 0.86, 0, 0.13, 0.07, SPINE, w.rim, out=0.03, pts=((-1, 0.6), (0, -1), (1, 0.6), (0, 0)))
    k.gem('chest', w.eye_g, G.at(0, *G.row_at(0.96), 0.03), (0.022, 0.018, 0.05), CHEST)
    badge(k, w, B, w.brown, w.eye_g, pts=((-1.4, 0.4), (0, 1), (1.4, 0.4), (0, -1.2)), r=(0.11, 0.085)); gown(k, w, w.robe, w.hem, front=w.front, fw=12, side=w.side, sa=27, sw=12, brac=w.plate, back=w.plate, m='metal', hem_h=0.17, shoe=w.brown); robe_front(k, w, w.front, 9, w.side, 30, 12); k.cape(w.cape)


# ═════════ Tier 1, the Elementium Deathplate: fire-red blades over green-black scale, a bat-winged helm bearded with fangs, violet fire in the shoulders ═════════
_ed = 0xc04a2c
@tier('dreadknight1', glow=0x4a24ff, plate=framed(edged(worn(_ed, 1, 0.5, 1.3)), 0xe08058, 0.05), rim=rolled(0xd86a44), iron=framed(worn(0x4a5048, 2, 0.55, 1.3), 0xb85a3a, 0.07), black=worn(0x3a3e3c, 3, 0.55, 1.35), scale=scales(0x3a4046, 0x6a7078, 9, 8), under=scales(0x343a3e, 0x5e646a, 11, 9), glove=framed(hide(0x4e463c, 4), 0x8a5a40, 0.05), dark=DK, breast=framed(chevrons(worn(0x4c544a, 5, 0.55, 1.3), (_ed, 0xa8a89a), n=3, w=0.1, slope=-1.5), 0xc85a38, 0.05), belt=framed(scrolls(worn(0x4e5248, 6, 0.55, 1.25), _ed, reps=3), 0xd06a44, 0.12), thigh=framed(tribal(worn(0x444a44, 7, 0.55, 1.3), _ed), 0xb85a3a, 0.05), web_g=lambda u, v: hexc(0x4224d0)[None, None] * (0.45 + 0.75 * v), gem_g=bright(0x6a48ff), eye_g=bright(0x8068ff), fire_g=lambda u, v: hexc(0x3a1ce8)[None, None] * (1.05 - 0.55 * v), green=worn(0x6a7244, 8, 0.55, 1.2), cape=cape_cloth(woven(0x3a2220, 9, folds=3), 0xd86a44, mark_flame))
def deathplate(k, w):
    hx, hy = k.hc
    B, F = helm(k, w.plate, w.rim, cheek=w.plate, dark=w.dark, brow=w.plate, open_=9, keel=0.14, top=2.18, jaw=1.24); eyes(k, w.eye_g, r=0.036)
    with k.on('head', 'metal') as p:
        great_horn(p, w.plate, (0, hy - 0.05, 2.12), (0, -0.1, 1), 0.2, 0.06, HEAD, sides=5, n=3)
        for q in (-1, 1):  # two bat's wings standing out and up, a thumb hooked over each
            pts = [(0, 0), (0.2, 0.06), (0.36, 0.22), (0.5, 0.52), (0.62, 0.78), (0.7, 0.62), (0.62, 0.5), (0.66, 0.4), (0.55, 0.32), (0.57, 0.2), (0.44, 0.12), (0.42, 0.0), (0.28, -0.06), (0.1, -0.1)]
            plaque(p, w.plate, w.rim, pts, (0.3 * q, hy - 0.06, 1.98), (q, 0.12, 0), (0, 0.06, 1), HEAD, thick=0.05, rim_w=0.03)
            spine_tube(p, w.rim, [V(0.3 * q, hy - 0.1, 1.95), V(0.62 * q, hy - 0.08, 2.16), V(0.84 * q, hy - 0.05, 2.5), V(0.94 * q, hy - 0.04, 2.8)], [0.055, 0.05, 0.035, 0.0], HEAD, sides=7)
            spine_tube(p, w.plate, [V(0.4 * q, hy - 0.3, 1.74), V(0.5 * q, hy - 0.4, 1.55), V(0.44 * q, hy - 0.5, 1.36), V(0.34 * q, hy - 0.54, 1.26)], [0.06, 0.055, 0.04, 0.0], HEAD, sides=7)
        for x, z, L in ((-0.21, 1.42, 0.24), (-0.14, 1.4, 0.32), (-0.07, 1.38, 0.38), (0.07, 1.38, 0.38), (0.14, 1.4, 0.32), (0.21, 1.42, 0.24)): great_horn(p, w.plate, (x, hy - 0.52 + abs(x) * 0.3, z), (x * 0.2, -0.12, -1), L, 0.045, HEAD, curl=(0, 0.35, 0), sides=6, n=4)
    with k.on('head') as p: sheet(p, w.green, HEAD, k.HD(0.4, 0.49, [(1.46, 0.98), (1.3, 0.94), (1.16, 0.84)], -40, 40, keel=0.05), ns=8)
    with k.on('head', 'glow') as p:
        for q in (-1, 1):
            for a, b in (((0.2, 0.1), (0.42, 0.42)), ((0.28, 0.08), (0.53, 0.42)), ((0.36, 0.1), (0.54, 0.28))): spine_tube(p, w.web_g, [V((0.3 + a[0]) * q, hy - 0.07, 1.98 + a[1]), V((0.3 + (a[0] + b[0]) / 2) * q, hy - 0.095, 1.98 + (a[1] + b[1]) / 2), V((0.3 + b[0]) * q, hy - 0.07, 1.98 + b[1])], [0.012, 0.045, 0.012], HEAD, sides=6)
    k.lames(3, 0.2, w.scale, w.rim, sleeve=w.under, m='metal'); k.cap(w.iron, w.rim, 0.29, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # long red blades curving over the shoulder from below, points high
        for y, k_, x in ((-0.17, 1.0, 0.0), (0.02, 1.12, 0.07), (0.2, 0.95, 0.02)):
            plaque(p, w.plate, w.rim, [(0.02, -0.42), (0.13, -0.24), (0.2, 0.0), (0.2, 0.22), (0.1, 0.42), (-0.06, 0.56), (0.0, 0.36), (0.02, 0.16), (-0.02, -0.06), (-0.06, -0.24)][::1], Q + V(0.12 + x, y, 0.06), (1, -0.25, 0), (0.0, 0, 1), SHO, thick=0.06, rim_w=0.03)
        for y in (-0.12, 0.12): great_horn(p, w.black, Q + V(-0.14, y, 0.14), (-0.2, 0, 1), 0.38, 0.07, SHO, curl=(0.7, 0, 0), sides=6, n=5)
    flame(k, w.fire_g, Q + V(0.36, 0.0, -0.06), 0.5, 0.1, 5, lean=(0.8, 0.1, 0.8))
    F, G, B = trunk(k, w, collar=w.iron, waist=w.iron, wrim=w.rim, belt=w.belt, h=0.17, skirt=[w.iron, w.black, w.iron], L=0.13, back=w.iron)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): plaque(p, w.plate, w.rim, [(0, -0.2), (0.06, -0.05), (0.2, 0.16), (0.24, 0.24), (0.14, 0.2), (0.03, 0.04), (-0.0, -0.05)], G.at(1 * q, *G.row_at(1.0), 0.03), (q, 0.28, 0), UP, CHEST, thick=0.03, rim_w=0.014)
        diamond(p, w.dark, w.rim, G.at(0, *G.row_at(1.07), 0.05), (0, -1, 0.1), UP, 0.04, 0.1, CHEST)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.07), 0.065), (0.022, 0.016, 0.07), CHEST)
    badge(k, w, B, w.plate, w.gem_g, pts=((0, -1.3), (0.8, 0), (0, 1.3), (-0.8, 0)), r=(0.085, 0.1)); C, N = limbs(k, w, brac=w.iron, thigh=w.thigh, knee=w.plate, greave=w.iron, toe=w.iron, kk=1.25, r=0.15, flare=1.4, bflare=1.35, tip=0.03)
    k.gem('feet', w.gem_g, (LX, -0.13, 0.15), (0.018, 0.016, 0.045), ll(), True); k.cape(w.cape)


# ═════════ Tier 2, Magma Plated: black iron split by lava, a grinning death's-head crowned in bronze, horns bowed from the shoulders under chimneys of fire ═════════
@tier('dreadknight2', glow=0xff6408, plate=framed(cracks(worn(0x44444c, 1, 0.55, 1.3), 0xff6a18, n=3, seed=4), 0x9a6e3c, 0.06), iron=framed(edged(worn(0x4a4a52, 2, 0.55, 1.35)), 0x9a6e3c, 0.06), rim=rolled(0xa87a44), bronze=worn(0xa07038, 3, 0.5, 1.25), mask=cracks(worn(0x5c5450, 4, 0.55, 1.2), 0xe05a14, n=2, seed=17, w=0.03), horn=ringed(0x7a4a34, 0x3e2620, 9), maw=framed(chevrons(worn(0x4a3424, 5, 0.5, 1.2), (0x1c1412,), n=4, w=0.05, slope=0.1), 0xb08048, 0.13), under=cracks(worn(0x322e32, 6, 0.6, 1.2), 0xd04a10, n=3, seed=8, w=0.035), glove=worn(0x44424a, 7, 0.55, 1.3), dark=DK, breast=framed(cracks(worn(0x46444c, 8, 0.55, 1.3), 0xff7420, n=4, seed=11), 0xa87a44, 0.05), thigh=framed(cracks(worn(0x3e3e46, 9, 0.55, 1.3), 0xe05812, n=2, seed=21, w=0.035), 0x9a6e3c, 0.08), eye_g=bright(0xff8410), gem_g=bright(0xff9c18), fire_g=lambda u, v: (hexc(0xffa020)[None, None] * (1 - v) + hexc(0xc83404)[None, None] * v) * 0.95, tooth=bone(0xc8b48c, 10), cape=cape_cloth(woven(0x33292a, 11, folds=3), 0xc06a24, mark_flame))
def magma(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.iron, top=2.12, low=1.8); k.sides(p, w.iron, a=70, rim=w.rim)
        M = k.HD(0.43, 0.5, [(1.86, 1.02, 0.04), (1.74, 1.04, 0.05), (1.6, 1.02, 0.06), (1.44, 0.94, 0.07), (1.3, 0.74, 0.07), (1.2, 0.56, 0.05)], -82, 82, keel=0.05, kw=40); sheet(p, w.mask, HEAD, M, ns=16, rim=w.rim, rim_w=0.02)
        for q in (-1, 1):
            spine_tube(p, w.mask, [V(0.03 * q, hy - 0.57, 1.72), V(0.15 * q, hy - 0.54, 1.79), V(0.31 * q, hy - 0.43, 1.85)], [0.035, 0.05, 0.02], HEAD, sides=7); spine_tube(p, w.mask, [V(0.1 * q, hy - 0.53, 1.52), V(0.24 * q, hy - 0.46, 1.58), V(0.36 * q, hy - 0.33, 1.68)], [0.02, 0.045, 0.02], HEAD, sides=7)
            coil(p, w.bronze, (0.45 * q, hy + 0.02, 1.76), 0.17, 0.085, HEAD, (0, 1, 0), UP, turns=1.35, n=17, sides=8, start=math.pi * 0.3, out_=0.1 * q)
        great_horn(p, w.mask, (0, hy - 0.55, 1.26), (0, -0.2, -1), 0.24, 0.075, HEAD, curl=(0, 0.4, 0), sides=7, n=4)
        C_ = k.HD(0.4, 0.43, [(2.08, 1.02), (2.0, 1.02), (1.9, 1.04)]); sheet(p, w.bronze, HEAD, C_, ns=20, thick=0.03, rim=w.rim, top_rim=True, rim_w=0.024)
        for i in range(10): a = i * 36; plaque(p, w.bronze, w.rim, [(-0.09, -0.02), (0.09, -0.02), (0.06, 0.1), (0, 0.26 if i == 0 else 0.19), (-0.06, 0.1)], C_.at(a, *C_.row_at(2.06), 0.01), C_.at(a + 5, *C_.row_at(2.06)) - C_.at(a - 5, *C_.row_at(2.06)), UP, HEAD, thick=0.03, rim_w=0.018)
    for a in (-36, 0, 36): k.gem('head', w.gem_g, C_.at(a, *C_.row_at(2.02), 0.035), (0.032, 0.022, 0.06), HEAD)
    eyes(k, w.eye_g, z=1.675, x=(0.05, 0.15, 0.26), r=0.045, up=0.05, y=0.525)
    with k.on('head', 'glow') as p: spine_tube(p, w.eye_g, [M.at(a, *M.row_at(1.42 + abs(a) * 0.0045), 0.005) for a in (-46, -24, 0, 24, 46)], [0.008, 0.04, 0.055, 0.04, 0.008], HEAD, sides=7)
    with k.on('head') as p:
        for a in (-36, -24, -12, 0, 12, 24, 36): c = M.at(a, *M.row_at(1.42 + abs(a) * 0.0045), 0.035); tube(p, w.mask, [c + V(0, 0, 0.055), c, c + V(0, 0, -0.055)], [0.016, 0.022, 0.012], HEAD, sides=5)
    k.lames(3, 0.21, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.plate, w.rim, 0.32, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        great_horn(p, w.horn, Q + V(-0.06, -0.2, 0.22), (0.5, -0.55, 0.1), 0.72, 0.135, SHO, curl=(1.1, 0.35, -1.5), sides=9, n=10, power=0.6, bands=((0.08, w.bronze, 1.14, 0.12),))
        great_horn(p, w.horn, Q + V(-0.06, 0.2, 0.22), (0.5, 0.55, 0.1), 0.62, 0.12, SHO, curl=(1.1, -0.2, -1.5), sides=8, n=9, power=0.6)
        spine_tube(p, w.bronze, [Q + V(0.05, 0, 0.12), Q + V(0.07, 0, 0.24), Q + V(0.09, 0, 0.38), Q + V(0.1, 0, 0.5)], [0.19, 0.15, 0.16, 0.19], SHO, sides=9)
        for t in np.linspace(0, 2 * math.pi, 7)[:-1]: great_horn(p, w.bronze, Q + V(0.1 + 0.16 * math.cos(t), 0.16 * math.sin(t), 0.46), (math.cos(t) * 0.35, math.sin(t) * 0.35, 1), 0.26, 0.05, SHO, curl=(-math.cos(t) * 0.5, -math.sin(t) * 0.5, 0), sides=5, n=4)
        for a, L in ((6, 0.4), (-22, 0.36)): blade(p, w.plate, w.rim, Q + V(0.12, 0.05, 0.0), a, L, 0.13, SHO, thick=0.05, rim_w=0.024)
    flame(k, w.fire_g, Q + V(0.1, 0, 0.44), 0.55, 0.125, 5, lean=(0.05, 0.05, 1))
    F, G, B = trunk(k, w, collar=w.iron, belt=w.maw, h=0.21, skirt=[w.iron, w.plate, w.iron], L=0.16, back=w.iron, waist=w.plate, wrim=w.rim)
    with k.on('chest', 'metal') as p:
        for z, k_ in ((1.12, 1.0), (1.02, 0.8)): plaque(p, w.iron, w.rim, [(0, -0.09), (0.19, 0.04), (0.23, 0.12), (0, 0.02), (-0.23, 0.12), (-0.19, 0.04)], G.at(0, *G.row_at(z), 0.045), (1, 0, 0), (0, 0.1, 1), CHEST, thick=0.035, rim_w=0.016, warp=lambda x, y: -abs(x) * 0.5)
    for a in (-13, 0, 13): k.gem('chest', w.gem_g, G.at(a, *G.row_at(1.14 - (a == 0) * 0.03), 0.055), (0.02, 0.016, 0.042), CHEST)
    for q in (-1, 1): k.gem('chest', w.eye_g, G.at(28 * q, *G.row_at(0.97), 0.02), (0.05, 0.02, 0.026), CHEST)
    k.gem('waist', w.gem_g, B.at(0, *B.row_at(0.68), 0.01), (0.12, 0.03, 0.052), HIPS, rings=5, sides=10)
    with k.on('waist') as p: teeth_row(p, w.tooth, B, 0.76, range(-48, 49, 12), 0.085, 0.024, HIPS); teeth_row(p, w.tooth, B, 0.6, range(-42, 43, 12), 0.085, 0.024, HIPS, up=True)
    C, N = limbs(k, w, brac=w.plate, thigh=w.thigh, knee=w.iron, greave=w.plate, toe=w.iron, kk=1.4, r=0.16, flare=1.4, bflare=1.45)
    with k.on('feet', 'metal', True) as p: diamond(p, w.dark, w.rim, N.at(0, *N.row_at(0.3), 0.03), (0, -1, 0.1), UP, 0.06, 0.085, ll())
    k.gem('feet', w.gem_g, N.at(0, *N.row_at(0.3), 0.045), (0.038, 0.016, 0.056), ll(), True); k.gem('hands', w.gem_g, (0.6, 0, 1.107 + 0.178), (0.045, 0.035, 0.018), la(), True); k.cape(w.cape)


# ═════════ Tier 2.5, Cyclopean Dread: tarnished blue steel and brown ram's horn, a smooth face with no features but one burning eye ═════════
@tier('dreadknight25', glow=0x1c88ff, plate=framed(edged(worn(0x7c9c9c, 1, 0.5, 1.3)), 0xa8c0b8, 0.05), rim=rolled(0x9cb8b0), horn=ringed(0x7a5044, 0x44282a, 12), scroll=framed(scrolls(worn(0x6c8c8c, 2, 0.5, 1.25), 0xa0c0b8, reps=1), 0xa8c0b8, 0.06), brown=framed(worn(0x5e4244, 3, 0.55, 1.25), 0x8aa8a4, 0.06), under=banded(worn(0x4c363c, 4, 0.6, 1.2), 0x33242c, 6), glove=worn(0x5a4046, 5, 0.55, 1.25), dark=DK, breast=framed(scrolls(worn(0x76989a, 6, 0.5, 1.25), 0xa4c4bc, reps=1), 0xa8c0b8, 0.05), eye_g=bright(0x50b4ff), line_g=bright(0x3090f0), spark_g=lambda u, v: hexc(0x1c74f0)[None, None] * (1.05 - 0.4 * v), cape=cape_cloth(woven(0x3a3038, 7, folds=3), 0x9cb8b0, mark_key))
def cyclopean(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:  # one bell of a helm, keeled down the front, drawn to a point over the breast
        S_ = k.HD(0.44, 0.5, [(2.12, 0.34, 0.02), (2.05, 0.66, 0.04), (1.92, 0.93, 0.06), (1.74, 1.03, 0.08), (1.54, 1.03, 0.1), (1.36, 0.95, 0.11), (1.22, 0.84, 0.1)], 0, 360, keel=0.06, kw=35); sheet(p, w.plate, HEAD, S_, ns=24, rim=w.rim, rim_w=0.03, cap=2.15)
        plaque(p, w.scroll, w.rim, [(0, -0.62), (0.1, -0.4), (0.14, -0.1), (0.24, 0.1), (0.2, 0.24), (0, 0.32), (-0.2, 0.24), (-0.24, 0.1), (-0.14, -0.1), (-0.1, -0.4)], (0, hy - 0.605, 1.78), (1, 0, 0), (0, 0.06, 1), HEAD, thick=0.05, rim_w=0.022, warp=lambda x, y: -abs(x) * 0.55)
        plaque(p, w.plate, w.rim, [(0, -0.28), (0.12, -0.1), (0.24, 0.08), (0, 0.0), (-0.24, 0.08), (-0.12, -0.1)], (0, hy - 0.56, 1.26), (1, 0, 0), (0, -0.15, 1), HEAD, thick=0.05, rim_w=0.022, warp=lambda x, y: -abs(x) * 0.6)
        for q in (-1, 1): coil(p, w.horn, (0.45 * q, hy - 0.0, 1.8), 0.27, 0.135, HEAD, (0, 0.75, 1), (0, -1, 0.6), turns=1.45, n=22, sides=10, start=0, out_=0.13 * q)
        spine_tube(p, w.horn, [V(-0.42, hy + 0.12, 2.02), V(-0.22, hy + 0.04, 2.15), V(0, hy + 0.02, 2.18), V(0.22, hy + 0.04, 2.15), V(0.42, hy + 0.12, 2.02)], [0.12, 0.12, 0.11, 0.12, 0.12], HEAD, sides=9)
        ring(p, w.rim, (0, hy - 0.625, 1.86), 0.085, 0.022, HEAD, n=15)
    k.gem('head', w.eye_g, (0, hy - 0.625, 1.86), (0.066, 0.04, 0.066), HEAD, rings=6, sides=12)
    with k.on('head', 'glow') as p: spine_tube(p, w.line_g, [V(0, hy - 0.64, 1.76), V(0, hy - 0.645, 1.62), V(0, hy - 0.64, 1.46)], [0.022, 0.016, 0.0], HEAD, sides=6)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.brown, w.rim, 0.31, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        coil(p, w.horn, Q + V(-0.02, -0.2, 0.12), 0.22, 0.115, SHO, (0.25, 0, 1), (0.9, -0.4, 0), turns=1.35, n=18, sides=9, start=0.4, out_=-0.05)
        plaque(p, w.scroll, w.rim, [(-0.08, -0.3), (0.06, -0.36), (0.22, -0.2), (0.27, 0.1), (0.3, 0.5), (0.14, 0.36), (0.0, 0.3), (-0.1, 0.1)], Q + V(0.12, 0.08, 0.1), (1, -0.15, 0), (0.06, 0, 1), SHO, thick=0.06, rim_w=0.034)
        for z, L, a in ((-0.02, 0.42, -4), (-0.1, 0.36, -20)): blade(p, w.plate, w.rim, Q + V(0.12, -0.06, z), a, L, 0.12, SHO, thick=0.055, rim_w=0.026, hook=0.5)
        plaque(p, w.plate, w.rim, [(-0.25, -0.1), (0.25, -0.1), (0.22, 0.2), (0.05, 0.3), (-0.18, 0.22)], Q + V(-0.19, 0.02, 0.12), (0, -1, 0), (-0.15, 0, 1), SHO, thick=0.05, rim_w=0.03)
    with k.on('shoulders', 'glow', True, True) as p: [great_horn(p, w.spark_g, Q + V(0.36, -0.06 + y, 0.16), d, L, 0.06, SHO, sides=6, n=4, power=1.0) for y, d, L in ((0, (1, 0, 0.35), 0.4), (0.02, (0.5, 0.2, 1), 0.2), (0, (0.7, -0.4, -0.5), 0.2))]
    k.gem('shoulders', w.eye_g, Q + V(0.35, -0.08, 0.16), (0.06, 0.05, 0.06), SHO, True, True)
    F, G, B = trunk(k, w, collar=w.plate, waist=w.brown, wrim=w.rim, belt=w.plate, h=0.11, skirt=[w.plate, w.brown, w.plate], L=0.24, back=w.plate)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): coil(p, w.rim, G.at(20 * q, *G.row_at(1.06), 0.02), 0.075, 0.022, CHEST, (q, 0.4, 0), UP, turns=1.2, start=math.pi * 0.5, n=12, sides=6)
    with k.on('waist', 'metal') as p: emblem(p, w.scroll, B, 0.7, 0, 0.13, 0.13, HIPS, w.rim, out=0.03, pts=((0, -1), (0.75, -0.2), (0.6, 0.7), (0, 1.1), (-0.6, 0.7), (-0.75, -0.2))); ring(p, w.rim, (0, -0.4, 0.69), 0.07, 0.018, HIPS, n=13)
    k.gem('waist', w.eye_g, (0, -0.405, 0.69), (0.055, 0.032, 0.055), HIPS, rings=6, sides=11)
    C, N = limbs(k, w, brac=w.scroll, thigh=w.plate, knee=w.brown, greave=w.plate, plates=w.plate, kk=1.4, r=0.155, flare=1.4, bflare=1.4)
    with k.on('hands', 'metal', True) as p: spine_tube(p, w.horn, [V(0.52, -0.09, 1.25), V(0.58, -0.14, 1.2), V(0.65, -0.12, 1.15), V(0.68, -0.06, 1.2)], [0.045, 0.04, 0.025, 0.0], la(), sides=7)
    with k.on('feet', 'metal', True) as p: plaque(p, w.plate, w.rim, [(0, -0.11), (0.09, 0.0), (0.1, 0.09), (0, 0.04), (-0.1, 0.09), (-0.09, 0.0)], N.at(0, *N.row_at(0.29), 0.03), (1, 0, 0), (0, 0.1, 1), ll(), thick=0.03, rim_w=0.016)
    k.gem('feet', w.line_g, N.at(0, *N.row_at(0.31), 0.055), (0.02, 0.018, 0.045), ll(), True); k.cape(w.cape)


# ═════════ Tier 3, the Necrotic Boneplate: wine-dark plate strapped in bone, great skeletal hands clutching ghost crystal on the shoulders ═════════
@tier('dreadknight3', glow=0x0cb890, plate=framed(worn(0x5a3444, 1, 0.55, 1.3), 0xb8a898, 0.06), bone=bone(0xcbbeae, 2), rim=rolled(0xc4b6a6, 3), knuckle=bone(0xd8ccbc, 4), red=framed(woven(0x8c2c28, 5, folds=3), 0x5a2424, 0.05), violet=framed(edged(worn(0x7a6478, 6, 0.55, 1.25)), 0xb8a8a0, 0.05), under=woven(0x3e2430, 7), glove=worn(0x6a5866, 8, 0.55, 1.25), dark=DK, breast=framed(worn(0x54323e, 9, 0.55, 1.3), 0xc4b6a6, 0.05), skull=bone(0xb8aca0, 10), gem_g=lambda u, v: hexc(0x10b090)[None, None] * (0.55 + 0.75 * v), eye_g=bright(0x30e8c0), horn=ringed(0xc8bcac, 0x8a7a72, 7), cape=cape_cloth(woven(0x4a2a34, 11, folds=3), 0xc4b6a6, mark_skull))
def boneplate(k, w):
    hx, hy = k.hc
    B, F = helm(k, w.plate, w.rim, cheek=w.plate, dark=w.dark, brow=w.bone, open_=8, keel=0.1, jaw=1.22); eyes(k, w.eye_g, r=0.036)
    with k.on('head') as p:
        for q in (-1, 1):  # horns out level, then up, sawn square at the ends
            pts = [V(0.34 * q, hy - 0.04, 1.92), V(0.52 * q, hy - 0.06, 1.95), V(0.7 * q, hy - 0.06, 2.0), V(0.78 * q, hy - 0.06, 2.12), V(0.78 * q, hy - 0.05, 2.28)]; spine_tube(p, w.horn, pts, [0.09, 0.085, 0.08, 0.075, 0.065], HEAD, sides=8)
            spine_tube(p, w.bone, [V(0.78 * q, hy - 0.05, 2.25), V(0.78 * q, hy - 0.05, 2.3), V(0.79 * q, hy - 0.05, 2.42), V(0.86 * q, hy - 0.05, 2.5), V(1.0 * q, hy - 0.05, 2.55)], [0.06, 0.095, 0.1, 0.07, 0.0], HEAD, sides=8)
            spine_tube(p, w.red, [V(0.48 * q, hy - 0.06, 1.94), V(0.5 * q, hy - 0.06, 1.945), V(0.62 * q, hy - 0.06, 1.97), V(0.64 * q, hy - 0.06, 1.975)], [0.07, 0.1, 0.1, 0.07], HEAD, sides=8)
            spine_tube(p, w.bone, [V(0.02 * q, hy - 0.62, 1.7), V(0.14 * q, hy - 0.58, 1.79), V(0.34 * q, hy - 0.46, 1.88)], [0.03, 0.06, 0.02], HEAD, sides=7)
            spine_tube(p, w.bone, [V(0.02 * q, hy - 0.6, 1.4), V(0.17 * q, hy - 0.55, 1.36), V(0.33 * q, hy - 0.42, 1.46)], [0.03, 0.055, 0.015], HEAD, sides=7)
        for i, a in enumerate((-36, -24, -12, 0, 12, 24, 36)): great_horn(p, w.bone, (math.sin(math.radians(a)) * 0.42, hy - 0.5 * math.cos(math.radians(a)), 1.3), (a * 0.01, -0.1, -1), 0.24 - abs(a) * 0.003, 0.05, HEAD, sides=6, n=3)
        skull3(p, w.skull, w.dark, (0, hy - 0.5, 2.0), 1.35, HEAD, n=(0, -1, 0.25))
    with k.on('head', 'glow') as p: [great_horn(p, w.gem_g, (x, hy - 0.26, 2.1), (x * 1.6, -0.05, 1), L, 0.055, HEAD, sides=5, n=3, power=0.7) for x, L in ((0, 0.34), (0.1, 0.24), (-0.1, 0.26), (0.18, 0.17), (-0.19, 0.18))]
    k.lames(3, 0.21, w.violet, w.rim, sleeve=w.red, m='metal'); k.cap(w.plate, w.rim, 0.32, m='metal')
    with k.on('shoulders', 'matte', True, True) as p:
        W = Q + V(-0.14, 0.12, 0.34); spine_tube(p, w.knuckle, [Q + V(-0.16, 0.3, 0.1), Q + V(-0.17, 0.22, 0.28), W], [0.07, 0.075, 0.08], SHO, sides=7)
        for a, L in ((-0.16, 0.86), (0.06, 1.0), (0.3, 1.0), (0.56, 0.9)):  # a dead hand reaching over from behind: fingers splayed from the wrist, bent at the knuckles, clawed
            d = lambda f, z: W + V(math.sin(a) * f * L * 1.15, -math.cos(a) * f * L, z); pts = [W, d(0.2, 0.09), d(0.38, 0.05), d(0.5, -0.12), d(0.49, -0.27), d(0.42, -0.4)]
            spine_tube(p, w.knuckle, pts, [0.05, 0.062, 0.04, 0.055, 0.036, 0.0], SHO, sides=7)
        for a, L, z in ((48, 0.6, 0.12), (14, 0.66, 0.05), (-18, 0.6, -0.04), (-46, 0.46, -0.1)): c_ = math.radians(a); great_horn(p, w.bone, Q + V(0.22, 0.0, z), (math.cos(c_), -0.05, math.sin(c_)), L, 0.12, SHO, curl=(-0.3 * math.cos(c_), 0, 1.5), sides=7, n=8, squash=(1, 0.5), power=0.65)
    with k.on('shoulders', 'metal', True, True) as p: plaque(p, w.violet, w.rim, [(-0.24, -0.12), (0.2, -0.12), (0.24, 0.12), (0.06, 0.26), (-0.22, 0.2)], Q + V(-0.2, 0.0, 0.12), (0, -1, 0), (-0.2, 0, 1), SHO, thick=0.05, rim_w=0.03)
    with k.on('shoulders', 'glow', True, True) as p: [great_horn(p, w.gem_g, Q + V(0.1 + x, -0.08 + y, 0.16), (x * 2, y, 1), L, 0.1, SHO, sides=5, n=3, power=0.6) for x, y, L in ((0, 0, 0.42), (0.13, 0.03, 0.34), (-0.1, 0.06, 0.32), (0.05, 0.14, 0.3))]
    F, G, B = trunk(k, w, collar=w.bone, belt=w.plate, h=0.15, waist=w.red, wrim=None, skirt=[w.plate, w.red, w.plate], L=0.17, back=w.plate)
    with k.on('chest') as p:
        for z, L in ((1.1, 0.27), (1.03, 0.29), (0.96, 0.25), (0.9, 0.2)):
            for q in (-1, 1): great_horn(p, w.bone, G.at(3 * q, *G.row_at(z), 0.03), (1 * q, -0.05, 0.35), L, 0.03, CHEST, curl=(0, 1.1, -0.3), sides=6, n=6, power=0.5)
    with k.on('chest', 'metal') as p: diamond(p, w.bone, w.rim, G.at(0, *G.row_at(1.03), 0.045), (0, -1, 0.1), UP, 0.055, 0.15, CHEST)
    k.gem('chest', w.eye_g, G.at(0, *G.row_at(1.03), 0.065), (0.032, 0.022, 0.115), CHEST); lit_skull(k, 'waist', B, 0.71, 1.35, w.skull, w.dark, w.eye_g, bones=HIPS, out_=0.0)
    C, N = limbs(k, w, brac=w.plate, thigh=w.plate, knee=w.bone, greave=w.plate, plates=w.plate, kk=1.35, r=0.155, flare=1.35, bflare=1.4, back=w.violet)
    with k.on('hands', 'matte', True) as p: [spine_tube(p, w.bone, [V(x, 0.155 * math.sin(t), 1.107 + 0.158 * math.cos(t)) for t in np.linspace(-1.5, 1.5, 7)], [0.008, 0.02, 0.024, 0.026, 0.024, 0.02, 0.008], la(), sides=5) for x in (0.54, 0.64)]
    with k.on('feet', 'glow', True) as p:
        for q in (-1, 1): spine_tube(p, w.eye_g, [N.at(5 * q, *N.row_at(0.275), 0.02), N.at(18 * q, *N.row_at(0.29), 0.022), N.at(34 * q, *N.row_at(0.31), 0.02)], [0.006, 0.02, 0.005], ll(), sides=5)
    k.cape(w.cape)


# ═════════ Tier 4, the Ogreskull Boneplate: a brute's gear, slate and copper, one lamp-bright eye under a tusk, skull and horns of an ogre at belt and shoulder ═════════
@tier('dreadknight4', glow=0x10c0b8, plate=framed(edged(worn(0x5a6680, 1, 0.55, 1.3)), 0x8c94a8, 0.05), copper=worn(0xb0623a, 2, 0.5, 1.25), rim=rolled(0x8890a4), crim=rolled(0xb86a40), bone=bone(0xb4bfa8, 3), horn=fade(ringed(0xd0ccb4, 0x9a9880, 7), 0x8a7a68, 0.85), steel=framed(worn(0x4e586e, 4, 0.55, 1.3), 0xb0623a, 0.07), under=hide(0x3e4458, 5), glove=framed(hide(0x8a3c30, 6), 0xb0623a, 0.06), dark=DK, breast=framed(edge_line(worn(0x56627e, 7, 0.55, 1.3), 0x343c50, ((0.45, 0.04), (0.7, 0.03))), 0x8c94a8, 0.05), red=framed(studs(woven(0x8a342e, 8, folds=2), 0xc87040, n=1, y=0.5, r=0.1), 0xb0623a, 0.07), boot=framed(edged(worn(0xa45a36, 9, 0.5, 1.25)), 0xc87a50, 0.05), eye_g=bright(0x30e8d8), glow_g=lambda u, v: hexc(0x18c0b8)[None, None] * (0.7 + 0.6 * v), cape=cape_cloth(woven(0x5a2a28, 10, folds=3), 0xb0623a, mark_skull))
def ogreskull(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:  # a square iron pot, its face plate framed, a high collar standing round it
        S_ = k.HD(0.45, 0.49, [(2.08, 0.62), (2.02, 0.9), (1.88, 1.02), (1.6, 1.05), (1.34, 1.0), (1.2, 0.92)], 48, 312); sheet(p, w.plate, HEAD, S_, ns=12, rim=w.rim, rim_w=0.04, cap=2.1)
        for q in (-1, 1): plaque(p, w.plate, w.rim, [(0.0, -0.38), (0.13, -0.36), (0.2, 0.0), (0.24, 0.4), (0.08, 0.44), (-0.03, 0.16), (-0.02, -0.1)], (0.24 * q, hy - 0.42, 1.62), (q, 0.65, 0), (0.06 * q, 0.02, 1), HEAD, thick=0.06, rim_w=0.03)
        plaque(p, w.steel, w.rim, [(-0.24, -0.14), (0.24, -0.14), (0.27, 0.22), (0.16, 0.3), (-0.16, 0.3), (-0.27, 0.22)], (0, hy - 0.47, 1.82), (1, 0, 0), (0, 0.12, 1), HEAD, thick=0.05, rim_w=0.03)
        plaque(p, w.copper, w.crim, [(0, 0.24), (0.06, 0.02), (0.2, -0.02), (0.27, -0.24), (0.12, -0.3), (0, -0.44), (-0.12, -0.3), (-0.27, -0.24), (-0.2, -0.02), (-0.06, 0.02)], (0, hy - 0.51, 1.54), (1, 0, 0), (0, 0.04, 1), HEAD, thick=0.06, rim_w=0.026, warp=lambda x, y: -abs(x) * 0.35)
        for z in (1.42, 1.33): spine_tube(p, w.dark, [V(-0.15, hy - 0.51, z + 0.05), V(0, hy - 0.57, z), V(0.15, hy - 0.51, z + 0.05)], [0.008, 0.024, 0.008], HEAD, sides=5)
        for q in (-1, 1): great_horn(p, w.horn, (0.2 * q, hy - 0.5, 1.4), (0.7 * q, -0.5, 0.1), 0.26, 0.05, HEAD, curl=(0, 0, 1.3), sides=7, n=6)
        great_horn(p, w.horn, (0, hy - 0.34, 2.02), (0, -0.12, 1), 0.5, 0.115, HEAD, sides=8, n=5, power=0.9, bands=((0.1, w.rim, 1.12, 0.1),))
        sheet(p, w.plate, HEAD, k.HD(0.5, 0.52, [(1.5, 1.14), (1.32, 1.04), (1.16, 1.02)], 68, 292), ns=12, rim=w.crim, top_rim=True, rim_w=0.03); ring(p, w.rim, (0, hy - 0.53, 1.84), 0.13, 0.028, HEAD, n=15, Y=(0, 0.12, 1))
    k.inside(w.dark, a=80, rows=((1.8, 1.0), (1.5, 1.02), (1.2, 0.86)), ry=0.475)
    k.gem('head', w.eye_g, (0, hy - 0.52, 1.84), (0.12, 0.06, 0.12), HEAD, rings=7, sides=14)
    k.lames(3, 0.21, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.bone, w.crim, 0.34, m='matte', h=0.75)
    with k.on('shoulders', 'metal', True, True) as p:
        plaque(p, w.plate, w.rim, [(-0.26, -0.1), (0.26, -0.1), (0.28, 0.2), (0.12, 0.3), (-0.2, 0.26)], Q + V(-0.2, 0, 0.14), (0, -1, 0), (-0.25, 0, 1), SHO, thick=0.055, rim_w=0.032)
        for y in (-0.16, 0.0, 0.16): great_horn(p, w.copper, Q + V(-0.17, y, 0.38), (-0.1, 0, 1), 0.13, 0.035, SHO, sides=5, n=2)
        for (x, y, z), d, L, r in (((0.2, -0.04, 0.14), (1, -0.1, 0.15), 0.52, 0.115), ((0.24, -0.02, -0.05), (1, -0.15, -0.15), 0.44, 0.095), ((0.2, 0.16, 0.1), (0.8, 0.5, 0.2), 0.36, 0.08)): great_horn(p, w.horn, Q + V(x, y, z), d, L, r, SHO, curl=(-0.3, 0, 1.35), sides=8, n=8, power=0.7, bands=((0.09, w.copper, 1.15, 0.13),))
        for a in (-0.5, 0.35): great_horn(p, w.copper, Q + V(0.12, a * 0.5, 0.25), (0.35, a, 0.8), 0.13, 0.04, SHO, sides=5, n=2)
        ring(p, w.copper, Q + V(0.1, -0.35, 0.0), 0.075, 0.022, SHO, X=(1, 0, 0), Y=(0, 0.15, 1), n=11); chain(p, w.rim, Q + V(0.1, -0.35, -0.07), Q + V(0.17, -0.27, -0.26), 0.0, 4, SHO, r=0.034)
    F, G, B = trunk(k, w, collar=w.plate, waist=w.steel, wrim=w.rim, belt=w.plate, h=0.13, skirt=[w.plate, w.steel, w.plate], L=0.27, back=w.plate)
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): sheet(p, w.steel, CHEST, k.BD(0.305, 0.315, [(1.18, 0.84), (1.02, 1.05), (0.9, 1.04)], *sorted((q * 24, q * 62))), ns=5, rim=w.rim, rim_w=0.022); [ball(p, w.copper, G.at(43 * q, *G.row_at(z), 0.05), (0.022, 0.022, 0.022), CHEST, rings=4, sides=6) for z in (1.12, 0.94)]
    k.panel(w.red, w.crim, w=17, bottom=0.27, top=0.62, k=1.02); k.hang(w.copper, w.crim, [(-0.075, 0), (0.075, 0), (0, 0.13)], at=(0, -0.41, 0.3))
    with k.on('chest', 'metal') as p: [diamond(p, w.copper, w.crim, (0, -0.375 - (0.6 - z) * 0.14, z), (0, -1, 0.1), UP, 0.024, 0.032, HIPS) for z in (0.54, 0.44, 0.34)]
    lit_skull(k, 'waist', B, 0.7, 1.7, w.bone, w.dark, None, bones=HIPS)
    k.gem('waist', w.glow_g, (0, -0.47, 0.745), (0.07, 0.04, 0.05), HIPS, rings=6, sides=10)
    with k.on('waist') as p:
        great_horn(p, w.horn, (0, -0.42, 0.81), (0, -0.3, 1), 0.27, 0.06, HIPS, sides=7, n=4)
        for q in (-1, 1): great_horn(p, w.copper, (0.1 * q, -0.42, 0.66), (q, -0.4, 0), 0.2, 0.042, HIPS, curl=(0, 0, 1.4), sides=6, n=6)
    C, N = limbs(k, w, brac=w.steel, thigh=w.steel, knee=w.plate, greave=w.boot, plates=w.boot, kk=1.4, r=0.158, flare=1.35, bflare=1.45, glove=w.glove, back=w.copper)
    with k.on('feet', 'metal', True) as p: diamond(p, w.copper, w.crim, N.at(0, *N.row_at(0.29), 0.03), (0, -1, 0.1), UP, 0.03, 0.045, ll())
    k.cape(w.cape)


# ═════════ Tier 5, the All-Consuming Maw: flayed red hide sewn with teeth, great pale horns, a mouth at the belt and another at each knee ═════════
@tier('dreadknight5', glow=0x5a98d0, hide_=framed(flow(hide(0x9a3a34, 1, 0.55, 1.25), 0x64201f, n=4, seed=7, w=0.12, halo=0.0), 0x7a2a28, 0.04), plate=framed(edged(worn(0x86706e, 2, 0.55, 1.25)), 0xb8a4a0, 0.05), rim=rolled(0xb09c98), horn=ringed(0xe0dccf, 0xb0a89a, 10), tooth=fade(bone(0xe4ddcc, 3), 0xa88a80, 0.95, 0.4), dark=DK, meat=hide(0x5a1c20, 4), under=framed(hide(0x4a2c30, 5), 0x6a4a4a, 0.04), glove=framed(worn(0x7a5a5a, 6, 0.55, 1.25), 0xa89490, 0.06), breast=framed(worn(0x5e3a3c, 7, 0.55, 1.3), 0xb8a4a0, 0.1), thigh=framed(tribal(worn(0x5a3234, 8, 0.55, 1.25), 0xa8908c, w=0.09), 0xb09c98, 0.06), beard_g=lambda u, v: hexc(0x6c9cc8)[None, None] * (1.0 - 0.5 * v), eye_g=bright(0xc0e8ff), cape=cape_cloth(woven(0x5a2424, 9, folds=3), 0xb09c98, mark_skull))
def maw(k, w):
    hx, hy = k.hc
    with k.on('head') as p:  # a beast's upper jaw drawn down over the face to the teeth
        S_ = k.HD(0.45, 0.52, [(2.1, 0.36, 0.02), (2.03, 0.66, 0.04), (1.9, 0.94, 0.05), (1.74, 1.04, 0.07), (1.62, 1.06, 0.08)], 0, 360, keel=0.08, kw=30); sheet(p, w.hide_, HEAD, S_, ns=22, rim=w.hide_, rim_w=0.05, rim_h=0.03, cap=2.15); k.sides(p, w.hide_, a=64, rows=((1.7, 1.02), (1.5, 1.04), (1.32, 1.02), (1.18, 1.06)))
        teeth_row(p, w.tooth, S_, 1.63, range(-54, 55, 12), 0.15, 0.036, HEAD, lean=0.1)
        for y, z, L, r in ((-0.42, 1.98, 0.2, 0.05), (-0.26, 2.08, 0.46, 0.085), (0.0, 2.13, 0.3, 0.065), (0.24, 2.05, 0.22, 0.05)): great_horn(p, w.tooth, (0, hy + y, z), (0, -0.05, 1), L, r, HEAD, sides=7, n=4)
        for q in (-1, 1): [great_horn(p, w.tooth, (0.17 * q, hy + y, z), (0.35 * q, -0.05, 1), L, 0.045, HEAD, sides=6, n=3) for y, z, L in ((-0.3, 2.03, 0.2), (0.0, 2.08, 0.22))]
    with k.on('head', 'matte') as p:
        for q in (-1, 1): great_horn(p, w.horn, (0.36 * q, hy - 0.08, 1.72), (1 * q, -0.2, -0.05), 1.2, 0.145, HEAD, curl=(-0.95 * q, 0, 2.3), sides=10, n=13, power=0.6, bands=((0.05, w.hide_, 1.2, 0.09),))
    k.inside(w.dark, a=66, rows=((1.72, 1.0), (1.5, 0.98), (1.2, 0.82)), ry=0.44); eyes(k, w.eye_g, z=1.6, x=(0.06, 0.14, 0.23), r=0.036, up=0.03, y=0.455)
    with k.on('head', 'glow') as p: [great_horn(p, w.beard_g, (x, hy - 0.42 + abs(x) * 0.4, 1.44 + abs(x) * 0.5), (x * 1.6, -0.3, -1), L, 0.1, HEAD, curl=(-x * 3, 0.5, 0), sides=7, n=7, power=0.6) for x, L in ((-0.33, 0.36), (-0.22, 0.44), (-0.11, 0.42), (0.0, 0.52), (0.11, 0.42), (0.22, 0.44), (0.33, 0.36))]
    k.arm('shoulders', w.under); D = Sheet(Q + V(0.02, 0, -0.04), V(0.3, 0, 1).normalized(), FRONT, 0.38, 0.38, [(0.44, 0.36), (0.37, 0.7), (0.23, 0.96), (0.04, 1.06), (-0.12, 1.0)], 0, 360)
    with k.on('shoulders', 'matte', True, True) as p:
        sheet(p, w.hide_, SHO, D, ns=20, rim=w.hide_, rim_w=0.05, rim_h=0.03, cap=0.48)
        for h, L, off, n in ((0.37, 0.2, 0, 7), (0.23, 0.24, 18, 10), (0.06, 0.26, 0, 11)):
            for a in np.linspace(0, 360, n + 1)[:-1] + off:
                q = D.at(a, *D.row_at(h), 0.0); nrm = (D.at(a, *D.row_at(h), 0.1) - q).normalized(); great_horn(p, w.tooth, q, nrm * 0.5 + V(0, 0, -0.9), L, 0.06, SHO, curl=nrm * 0.5, sides=6, n=4, power=0.75)
        for y in (-0.12, 0.1): great_horn(p, w.tooth, Q + V(-0.06, y, 0.28), (-0.1, 0, 1), 0.26, 0.055, SHO, sides=6, n=3)
    with k.on('shoulders', 'metal', True) as p: sheet(p, w.plate, ua(), Sheet((0.5, 0, 1.107), (-1, 0, 0), UP, 0.17, 0.17, [(0.06, 0.9), (0.0, 1.1), (-0.06, 1.5)], -125, 125), ns=11, rim=w.rim, rim_w=0.03)
    F, G, B = trunk(k, w, collar=w.hide_, waist=w.plate, wrim=w.rim, belt=w.hide_, h=0.19, skirt=[w.plate, w.hide_, w.plate], L=0.2, back=w.plate, seg=((26, 60), (64, 112), (114, 168)))
    with k.on('chest', 'metal') as p:
        plaque(p, w.plate, w.rim, [(0, -0.1), (0.12, 0.02), (0.22, 0.14), (0.08, 0.1), (0, 0.18), (-0.08, 0.1), (-0.22, 0.14), (-0.12, 0.02)], G.at(0, *G.row_at(1.1), 0.045), (1, 0, 0), (0, 0.1, 1), CHEST, thick=0.035, rim_w=0.018, warp=lambda x, y: -abs(x) * 0.4)
        for q in (-1, 1): [plaque(p, w.plate, w.rim, [(0, 0), (0.05, 0.06), (0.16, 0.04), (0.1, -0.06), (0.02, -0.07)], G.at(a * q, *G.row_at(z), 0.035), (q, 0.5, 0), UP, CHEST, thick=0.03, rim_w=0.014) for a, z in ((36, 1.12), (42, 1.03), (40, 0.94))]
    with k.on('waist') as p:  # the mouth: gums, a dark gape and two rows of teeth
        spine_tube(p, w.meat, [B.at(a, *B.row_at(0.68), 0.015) for a in (-40, -20, 0, 20, 40)], [0.01, 0.05, 0.062, 0.05, 0.01], HIPS, sides=8); teeth_row(p, w.tooth, B, 0.745, range(-35, 36, 10), 0.09, 0.026, HIPS, out_=0.06, lean=0.05); teeth_row(p, w.tooth, B, 0.61, range(-30, 31, 10), 0.09, 0.026, HIPS, up=True, out_=0.06, lean=0.05)
        great_horn(p, w.tooth, B.at(0, *B.row_at(0.76), 0.02), (0, -0.15, 1), 0.16, 0.045, HIPS, sides=6, n=3)
    C, N = limbs(k, w, m='matte', brac=w.hide_, thigh=w.thigh, knee=w.plate, greave=w.hide_, toe=w.hide_, kk=1.35, r=0.165, flare=1.3, bflare=1.5)
    with k.on('hands', 'matte', True) as p: [great_horn(p, w.tooth, V(0.52, 0.18 * math.sin(t), 1.107 + 0.185 * math.cos(t)), (1, 0.3 * math.sin(t), 0.2 * math.cos(t)), 0.15, 0.034, la(), sides=5, n=3) for t in np.linspace(-1.7, 1.7, 7)]
    with k.on('feet', 'matte', True) as p:
        teeth_row(p, w.tooth, Sheet((LX, 0, 0), UP, FRONT, 0.13, 0.14, [(0.24, 1.0), (0.1, 1.0)], -90, 90), 0.21, range(-50, 51, 25), 0.09, 0.024, ll())
        for x in (-0.07, 0.0, 0.07): great_horn(p, w.tooth, (LX + x, -0.27 + abs(x) * 0.5, 0.075), (x * 1.5, -1, 0.1), 0.17, 0.042, {'toes.l': 1.0}, curl=(0, 0, -1.3), sides=6, n=5, power=0.7)
    k.cape(w.cape)


# ═════════ Tier 6, Demongaze: dark slate edged in silver, a crown of iron round a bare face, horns cracked with fel fire, a demon's head for a buckle ═════════
@tier('dreadknight6', glow=0x60d008, plate=framed(edged(worn(0x465262, 1, 0.55, 1.35)), 0x98a0a8, 0.05), rim=rolled(0xa0a6ae), silver=worn(0x9aa0a8, 2, 0.5, 1.25), horn=cracks(ringed(0x5a5048, 0x2e2a28, 9), 0x80e818, n=4, seed=5, w=0.06), under=scales(0x3a2446, 0x5e3e6c, 10, 9), glove=framed(worn(0x4a5564, 3, 0.55, 1.3), 0x8a929c, 0.06), dark=DK, breast=framed(edge_line(chevrons(worn(0x465466, 4, 0.55, 1.3), (0x2e3846,), n=3, w=0.05, slope=-0.8), 0x98a0a8, ((0.08, 0.02),)), 0xa0a6ae, 0.05), demon=worn(0x4a4642, 5, 0.55, 1.35), thigh=framed(tribal(worn(0x42505e, 6, 0.55, 1.3), 0x98a0a8), 0xa0a6ae, 0.05), skull=worn(0x6a7078, 7, 0.55, 1.3), tab=framed(leaves(0x3e4a5a, 0x64748a, 1, 4), 0xa0a6ae, 0.1), gem_g=bright(0x78e010), eye_g=bright(0x90f020), cape=cape_cloth(woven(0x2c3440, 8, folds=3), 0x7ac020, mark_flame))
def demongaze(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:  # the back of the head cased, the front a tall frame to a point over the brow, the face bare
        k.skullcap(p, w.plate, top=2.12, low=1.8, a=180); k.sides(p, w.plate, a=62, rim=w.rim)
        S_ = k.HD(0.45, 0.5, [(2.02, 0.9), (1.92, 1.03, 0.03), (1.84, 1.05, 0.05)], -80, 80, keel=0.06); sheet(p, w.plate, HEAD, S_, ns=12, rim=w.rim, top_rim=True, rim_w=0.028)
        plaque(p, w.plate, w.rim, [(0, -0.16), (0.1, -0.02), (0.22, 0.0), (0.16, 0.14), (0, 0.42), (-0.16, 0.14), (-0.22, 0.0), (-0.1, -0.02)], (0, hy - 0.52, 1.96), (1, 0, 0), (0, 0.18, 1), HEAD, thick=0.055, rim_w=0.028)
        for q in (-1, 1):
            plaque(p, w.plate, w.rim, [(0, -0.4), (0.08, -0.3), (0.12, 0.0), (0.18, 0.42), (0.04, 0.3), (-0.02, 0.0)], (0.38 * q, hy - 0.3, 1.66), (q, 0.75, 0), (0.04 * q, 0, 1), HEAD, thick=0.05, rim_w=0.026)
            great_horn(p, w.horn, (0.34 * q, hy - 0.14, 1.98), (0.95 * q, -0.1, 0.35), 0.95, 0.125, HEAD, curl=(-1.0 * q, 0, 1.75), sides=9, n=11, power=0.65, bands=((0.06, w.silver, 1.14, 0.06),))
        diamond(p, w.dark, w.rim, (0, hy - 0.555, 2.06), (0, -1, 0.18), UP, 0.05, 0.1, HEAD)
    k.gem('head', w.gem_g, (0, hy - 0.57, 2.06), (0.032, 0.022, 0.07), HEAD)
    k.lames(3, 0.2, w.plate, w.rim, sleeve=w.under, m='metal'); k.cap(w.plate, w.rim, 0.32, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:
        coil(p, w.horn, Q + V(-0.06, -0.14, 0.2), 0.21, 0.12, SHO, (-0.35, 0.1, 1), (0.9, -0.4, 0.3), turns=1.3, n=18, sides=9, start=0.2, out_=-0.04)
        great_horn(p, w.horn, Q + V(0.12, 0.02, 0.16), (0.7, -0.05, 0.6), 0.56, 0.095, SHO, curl=(-0.6, 0, 1.4), sides=8, n=8, power=0.7)
        for a, L, z, y in ((26, 0.42, 0.1, 0.1), (2, 0.52, 0.02, 0.02), (-20, 0.56, -0.05, -0.04)): blade(p, w.plate, w.rim, Q + V(0.06, y, z), a, L, 0.15, SHO, thick=0.055, rim_w=0.028, hook=-0.2)
    F, G, B = trunk(k, w, collar=w.plate, waist=w.plate, wrim=w.rim, belt=w.plate, h=0.1, skirt=[w.plate, w.under, w.plate], L=0.22, back=w.plate, seg=((22, 58), (62, 112), (114, 168)))
    with k.on('chest', 'metal') as p: emblem(p, w.silver, G, 1.06, 0, 0.1, 0.11, CHEST, w.rim, out=0.035)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.06), 0.06), (0.055, 0.022, 0.065), CHEST)
    k.panel(w.tab, w.rim, w=10, bottom=0.2, top=0.6, k=1.02); k.hang(w.silver, w.rim, [(-0.05, 0), (0.05, 0), (0, 0.12)], at=(0, -0.42, 0.21))
    X = beast(k, 'waist', (0, -0.37, 0.71), (0, -1, -0.05), UP, 0.8, w.demon, w.demon, w.eye_g, w.silver, None, HIPS, snout=0.35, open_=0.55, mirror=False, stand=False, teeth=3, width=1.25, m='metal', horns=(((0.5, 1, 0.0), 0.46, 0.09, (-0.4, 0.8, 0), w.horn),))
    k.gem('waist', w.gem_g, X(0, 0.17, -0.13), (0.07, 0.04, 0.06), HIPS)
    C, N = limbs(k, w, brac=w.plate, thigh=w.thigh, knee=w.plate, greave=w.plate, plates=w.plate, kk=1.35, r=0.155, flare=1.45, bflare=1.4)
    lit_skull(k, 'feet', N, 0.295, 1.0, w.skull, w.dark, w.eye_g, bones=ll(), mirror=True, out_=0.015); k.gem('hands', w.gem_g, (0.58, 0.0, 1.107 + 0.19), (0.06, 0.02, 0.02), la(), True); k.cape(w.cape)


# ═════════ Tier 7, Scourgeborne: black plate crawling with copper thorns, a skull burning red on the breast, spikes like tusks from the shoulders ═════════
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


# ═════════ Tier 9, Thassarion's: royal blue under pale gold, half-moon fins at the helm and great crescent blades standing on the shoulders ═════════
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
