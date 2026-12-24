# Tier 2.5 (Nether Rift XXX's), all of it cut from the shells of the desert's insects: the Conqueror, the Avenger, the
# Deathdealer, the Striker, Genesis, Enigma, the Oracle, the Doomcaller and the Stormcaller. As WoW's do, the two plate
# sets share a shape in colours of their own; the three robes share theirs under crowns and shoulders that differ.
from tierkit import *
SETS = {}
def tier(name, glow=None, **paint):
    def reg(fn): SETS[name] = (dict(glow=glow, paint=paint), fn); return fn
    return reg
DK = lambda u, v: hexc(0x121014)[None, None] * (0.8 + 0.2 * v)


# ═════════ Conqueror's and Avenger's: a V of white over the eyes, shoulders like an insect's jaws agape ═════════
def jaws(shell_, low, line, in_, rib, ear, plate, chest, knot, cape, mark):
    return dict(shell=carapace(shell_, line, 2), top=fade(flow(worn(shell_, 2, 0.5, 1.25), low, n=2, seed=4, w=0.09, halo=0.2, mirror=False), low, 0.85, 0.35), low=fade(worn(low, 3, 0.5, 1.2), line, 0.85, 0.3), inner=chevrons(worn(in_, 4), (rib,), n=6, w=0.09, slope=0.2), rib=fade(worn(rib, 5, 0.6, 1.3), 0xfff0a0, 0.95, 0.4), visor=worn(0xeae4dc, 6, 0.7, 1.12, 0.4), white=rolled(0xf4f0ea), ear=worn(ear, 7, 0.55, 1.35), spike=fade(worn(shell_, 8, 0.6, 1.2), line, 0.75),
                plate=edged(worn(plate, 9)), platerim=rolled(0xa8a09c), breast=carapace(chest, line, 2, 0.05, 10), knot=flow(worn(knot, 11, 0.5, 1.2), line, n=3, seed=5, w=0.12, cu=3, cv=3), under=worn(0x3c3438, 12), cheek=worn(0x9ab0b8 if ear != 0xc03018 else 0xb03c1c, 13), greave=flames(carapace(chest, line, 2, seed=14), (0x2a1a20,), reps=2, h=0.5), split=worn(0x5a1010, 15), dark=DK, cape=cape_cloth(woven(cape, 16, folds=3), line, mark), edge=rolled(line))
def jawplate(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.shell, rx=0.445, ry=0.5, top=2.16, low=1.78, k=1.15); k.sides(p, w.shell, a=84, rim=w.edge, rows=((1.84, 0.99), (1.7, 1.03), (1.52, 1.04), (1.4, 1.06)))
        V_ = k.HD(0.445, 0.505, [(1.94, 0.95), (1.83, 1.04, 0.03), (1.74, 1.06, 0.06), (1.62, 1.06, 0.07), (1.46, 1.04, 0.07)], -88, 88, keel=0.07, kw=60)
        for q in (-1, 1):  # (the visor: two broad white wings meeting in a point over the nose, sweeping up at the temples)
            o = [V_.at(q * a, *V_.row_at(z), 0.012) for a, z in ((0, 1.83), (34, 1.9), (66, 1.99), (92, 2.09), (90, 1.8), (62, 1.65), (30, 1.575), (0, 1.48))]
            i = [V_.at(q * a, *V_.row_at(z), -0.02) for a, z in ((0, 1.83), (34, 1.9), (66, 1.96), (92, 2.02), (90, 1.8), (62, 1.65), (30, 1.575), (0, 1.48))]
            n = 4; f, u = [], []
            for j in range(3): f.append((j, j + 1, 6 - j, 7 - j)); u.append([swatch_uv(w.visor, j / 3, 0.9), swatch_uv(w.visor, (j + 1) / 3, 0.95), swatch_uv(w.visor, (j + 1) / 3, 0.25), swatch_uv(w.visor, j / 3, 0.2)])
            f, u = f + [tuple(8 + x for x in g) for g in f], u + u
            for j in range(8): a, b = j, (j + 1) % 8; f.append((a, b, 8 + b, 8 + a)); u.append([swatch_uv(w.visor, 0.1, 0.05)] * 4)
            p.add(o + i, f, u, HEAD); spine_tube(p, w.white, o[:4], [0.014, 0.018, 0.018, 0.005], HEAD, sides=5); spine_tube(p, w.dark, [V_.at(q * a, *V_.row_at(z), 0.012) for a, z in ((6, 1.585), (30, 1.67), (60, 1.75))], [0.01, 0.02, 0.006], HEAD, sides=5)
            plaque(p, w.cheek, w.white, [(-0.1, 0.12), (0.08, 0.16), (0.09, -0.1), (0.03, -0.32), (-0.05, -0.2)], (0.36 * q, hy - 0.27, 1.56), (0.66 * -q, -0.75, 0), UP, HEAD, thick=0.03, rim_w=0.014)
            sheet(p, w.ear, HEAD, Sheet((0.4 * q, hy + 0.02, 1.7), (1 * q, 0, 0.1), UP, 0.13, 0.13, [(0.09, 0.45), (0.075, 0.8), (0.03, 1.05), (0.0, 1.0)], 0, 360), ns=12, rim=w.edge, rim_w=0.02, cap=0.1)
        spine_tube(p, w.split, [(0, hy - 0.36, 2.0), (0, hy - 0.16, 2.115), (0, hy + 0.1, 2.115), (0, hy + 0.36, 1.98)], [0.01, 0.034, 0.034, 0.01], HEAD, sides=6)
        for y, L in ((-0.2, 0.26), (0.0, 0.36), (0.19, 0.28)): great_horn(p, w.spike, (0, hy + y, 2.08), (0, 0.18 + y * 0.4, 1), L, 0.05, HEAD, curl=(0, 0.3, 0), sides=6, n=4)
    k.lames(3, 0.19, w.shell, w.edge, sleeve=w.under, m='metal')
    with k.on('shoulders', 'metal', True, True) as p:  # the jaws: a broad upper shell and a lower, both drawn out to a point, ribs aglow between
        great_horn(p, w.top, Q + V(-0.2, 0, 0.16), (1, 0, 0.12), 0.92, 0.3, SHO, curl=(0, 0, 0.62), sides=12, n=8, squash=(0.5, 1.0), power=0.55)
        great_horn(p, w.low, Q + V(-0.16, 0, -0.04), (1, 0, -0.24), 0.78, 0.27, SHO, curl=(0, 0, 0.3), sides=12, n=8, squash=(0.34, 1.0), power=0.55)
        great_horn(p, w.inner, Q + V(-0.14, 0, 0.07), (1, 0, 0.02), 0.62, 0.23, SHO, sides=10, n=5, squash=(0.7, 1.0), power=0.5)
        for i in range(4):  # (the ribs, along the front and the back of the gape)
            for y in (-1, 1): x = 0.02 + 0.12 * i; t = 0.235 - 0.036 * i; ball(p, w.rib, Q + V(x, y * t, 0.06 + 0.014 * i), (0.06, 0.036, 0.08 - 0.008 * i), SHO, rings=4, sides=7)
        for x, L in ((0.12, 0.3), (0.28, 0.34), (0.43, 0.26)): great_horn(p, w.spike, Q + V(x, 0.03, 0.23 + 0.09 * x), (0.12, 0.1, 1), L, 0.045, SHO, sides=6, n=3)
        spine_tube(p, w.edge, [Q + V(-0.19, 0.3 * math.cos(t), 0.16 + 0.11 * math.sin(t)) for t in np.linspace(-0.4, math.pi + 0.4, 11)], [0.022] * 11, SHO, sides=5)
    k.body(w.under, m='metal'); F = k.breast(w.breast, w.shell, w.edge, m='metal', collar=w.plate); k.waist(w.shell, None, 3, m='metal'); G = k.front()
    with k.on('chest', 'metal') as p:  # a knot of carved shell on the breast
        emblem(p, w.knot, G, 1.07, 0, 0.17, 0.085, CHEST, w.edge, out=0.035, pts=((0, -1.4), (0.35, -0.2), (0.75, -0.7), (1, 0.4), (0.6, 1), (0.25, 0.45), (0, 0.9), (-0.25, 0.45), (-0.6, 1), (-1, 0.4), (-0.75, -0.7), (-0.35, -0.2)))
        for a in (-15, 15): emblem(p, w.ear, G, 1.07, a, 0.03, 0.04, CHEST, w.edge, out=0.055)
        for q in (-1, 1): emblem(p, w.shell, G, 0.82, 15 * q, 0.085, 0.07, SPINE, w.edge, out=0.02, pts=((-0.9, 0.8), (0.9, 0.8), (1, -0.2), (0.2, -1), (-0.8, -0.6)))
    k.belt(w.plate, w.platerim, h=0.075, m='metal')
    k.tassets([w.plate, w.shell, w.plate], w.platerim, seg=((6, 46), (50, 106), (110, 168)), L=0.21, m='metal')
    k.glove(w.under, w.plate, w.platerim, m='metal'); C = k.bracer(w.greave, w.edge, r=0.138, flare=1.28, m='metal')
    with k.on('hands', 'metal', True) as p: jags(p, w.spike, C, 0.08, [(-32, 0.11), (0, 0.16), (32, 0.11)], 0.1, 0.08, la(), d=(1, 0.5), t=0.03)
    k.leg('legs', w.breast, m='metal'); k.thigh(w.plate, w.platerim, m='metal'); k.knee(w.plate, w.platerim, 1.2, m='metal', slot='feet')
    k.boot(w.plate, w.greave, w.edge, 1.15, plates=w.plate, m='metal')
    k.cape(w.cape)
tier('knight25', **jaws(0x5a34c8, 0x3a6ad8, 0x3ac0c0, 0x6a1410, 0xe88a28, 0x2aa088, 0x857a78, 0x4a58c8, 0x1c4a5a, 0x3a2a86, mark_flame))(jawplate)
tier('paladin25', **jaws(0xd8601c, 0xc0245a, 0xf0b040, 0x5a1010, 0xf0a030, 0xc03018, 0x85767a, 0xe08820, 0x7a1a50, 0xb05a14, mark_sun))(jawplate)


# ═════════ Deathdealer's: a golden mask with an insect's lit eyes and pointed fins, a thicket of bronze legs on each shoulder ═════════
_b, _gz = 0x1e2026, 0xb08a48
@tier('rogue25', glow=0x58f0f0, black=panel(hide(_b, 1, 0.6, 1.3), 0x6a5a3a), line=flow(hide(_b, 2, 0.6, 1.25), _gz, n=3, seed=7, w=0.09, halo=0.1), gold=worn(_gz, 3, 0.55, 1.25), rim=rolled(0xc8a050), leg_=fade(worn(0x8a6a34, 4, 0.5, 1.2), 0xe0cc90, 0.8, 0.3), shell=carapace(0x4a3c24, _gz, 4), edge=piping(0x6a5430), eye_g=bright(0x70ffff), under=hide(0x1a1a20, 5), dark=DK, boot=framed(panel(hide(0x2a2830, 6), stitch=0), _gz, 0.07), wine=hide(0x3a2230, 7), cape=cape_cloth(woven(0x1c1c22, 8, folds=3), _gz, mark_skull), breast=chevrons(hide(_b, 9, 0.6, 1.3), (_gz, 0x6a5430), n=3, w=0.1, slope=1.1))
def deathdealer(k, w):
    hx, hy = k.hc
    k.hood(w.under, w.edge, top=2.08, tip=(0, 0.14), a=1.05); k.mantle(w.black, w.edge, a=22)
    with k.on('head', 'metal') as p:
        M = k.HD(0.43, 0.5, [(1.98, 0.88, 0.02), (1.86, 1.0, 0.04), (1.74, 1.04, 0.06), (1.6, 1.04, 0.07), (1.44, 0.99, 0.07), (1.28, 0.86, 0.05), (1.2, 0.7, 0.03)], -76, 76, keel=0.08, kw=55); sheet(p, w.gold, HEAD, M, ns=12, rim=w.rim, top_rim=True, rim_w=0.02)
        for q in (-1, 1):
            plaque(p, w.gold, w.rim, [(-0.1, -0.05), (0.1, -0.06), (0.24, 0.12), (0.34, 0.42), (0.14, 0.24), (-0.05, 0.13)], (0.16 * q, hy - 0.47, 1.88), (0.9 * q, 0.35, 0.1), (0, 0.15, 1), HEAD, thick=0.035, rim_w=0.02)  # the fins, swept out from the brow
            plaque(p, w.gold, w.rim, [(0, -0.06), (0.2, -0.02), (0.42, 0.14), (0.18, 0.12), (0, 0.08)], (0.38 * q, hy - 0.16, 1.62), (0.9 * q, 0.35, 0.2), UP, HEAD, thick=0.03, rim_w=0.018)
            spine_tube(p, w.dark, [M.at(q * a, *M.row_at(z), 0.004) for a, z in ((9, 1.6), (22, 1.68), (42, 1.74))], [0.012, 0.045, 0.012], HEAD, sides=6)
            spine_tube(p, w.rim, [M.at(q * a, *M.row_at(z), 0.012) for a, z in ((4, 1.52), (16, 1.42), (34, 1.4), (54, 1.5))], [0.01, 0.018, 0.018, 0.008], HEAD, sides=5)
        plaque(p, w.gold, w.rim, [(-0.07, 0.0), (0, -0.16), (0.07, 0.0), (0.045, 0.16), (0, 0.4), (-0.045, 0.16)], (0, hy - 0.5, 1.93), (1, 0, 0), (0, 0.3, 1), HEAD, thick=0.035, rim_w=0.018)
    with k.on('head', 'glow') as p:
        for q in (-1, 1): spine_tube(p, w.eye_g, [M.at(q * a, *M.row_at(z), 0.022) for a, z in ((13, 1.63), (23, 1.685), (37, 1.73))], [0.008, 0.028, 0.008], HEAD, sides=6)
    k.lames(3, 0.19, w.shell, w.edge, sleeve=w.under); k.cap(w.shell, w.rim, 0.215)
    with k.on('shoulders', 'metal', True, True) as p:  # the legs: jointed, thin and crooked, bristling every way
        for a, y, L in ((80, -0.1, 0.4), (62, 0.09, 0.5), (44, -0.13, 0.52), (30, 0.04, 0.56), (14, -0.08, 0.46), (6, 0.13, 0.44), (-12, 0.0, 0.36), (-20, -0.15, 0.3)):
            t = math.radians(a); d = V(math.cos(t), y * 2.4, math.sin(t)); s = Q + V(0.02 + 0.1 * math.cos(t), y, 0.03 + 0.09 * math.sin(t)); m_ = s + d.normalized() * L * 0.45
            spine_tube(p, w.leg_, [s, m_, m_ + (d.normalized() * 0.25 + V(0.05, 0, 0.2)) * L, m_ + (d.normalized() * 0.4 + V(-0.05, y * 0.3, 0.5)) * L], [0.042, 0.05, 0.026, 0.0], SHO, sides=6); ball(p, w.gold, m_, (0.055, 0.055, 0.055), SHO, rings=4, sides=6)
            great_horn(p, w.leg_, m_, d + V(0.4, 0, -0.6), L * 0.3, 0.026, SHO, sides=5, n=2)
    k.body(w.under); F = k.breast(w.breast, w.black, w.rim, rows=((1.19, 0.8), (1.1, 0.96), (0.98, 1.02), (0.88, 0.99), (0.8, 0.98)), m='metal'); G = k.front()
    with k.on('chest', 'metal') as p:
        emblem(p, w.gold, G, 1.03, 0, 0.12, 0.13, CHEST, w.rim, out=0.03, pts=((0, -1.3), (0.3, -0.3), (1, -0.1), (0.55, 0.3), (0.9, 1), (0.15, 0.5), (-0.15, 0.5), (-0.9, 1), (-0.55, 0.3), (-1, -0.1), (-0.3, -0.3)))
        for q in (-1, 1): emblem(p, w.gold, G, 1.1, 42 * q, 0.09, 0.05, CHEST, w.rim, out=0.02)
        sheet(p, w.line, SPINE, k.BD(0.302, 0.31, [(0.82, 0.99), (0.7, 1.0)], back=0.245), ns=18, rim=w.edge, top_rim=True, rim_w=0.016)
    B = k.belt(w.black, w.rim, h=0.07)
    with k.on('chest', 'metal') as p: emblem(p, w.gold, B, 0.68, 0, 0.08, 0.07, HIPS, w.rim, out=0.03, pts=((0, -1.2), (1, 0.3), (0.5, 1), (-0.5, 1), (-1, 0.3)))
    k.tassets(w.line, w.rim, seg=((16, 56), (60, 112), (116, 168)), L=0.2)
    k.glove(w.under, w.black, w.edge); C = k.bracer(w.boot, w.rim, r=0.128, flare=1.2, m='metal')
    with k.on('hands', 'metal', True) as p:
        for i in range(3): great_horn(p, w.leg_, (0.55 + 0.06 * i, 0, 1.107 + 0.13), (-0.7, 0, 1), 0.16, 0.024, la(), curl=(-0.6, 0, 0), sides=5, n=3)
    k.leg('legs', w.line); k.thigh(w.line, w.edge); N = k.knee(w.gold, w.rim, 1.15, m='metal', slot='feet')
    k.boot(w.wine, w.boot, w.rim, 1.35, sole=w.dark, toe=w.wine, m='metal')
    k.cape(w.cape)


# ═════════ Striker's: a scorpion's sting for a crest, red knuckled shoulders set with rows of violet spines ═════════
_sv, _sr = 0x432460, 0xb81814
@tier('archer25', glow=0xff3a20, violet=flow(hide(_sv, 1, 0.55, 1.15), 0x7a48a0, n=3, seed=8, w=0.1, halo=0.1), shell=carapace(_sv, 0x6a4490, 2), red=worn(_sr, 2, 0.5, 1.2), redp=carapace(_sr, 0xf05a30, 3), spine_=fade(worn(0x4a2a6c, 3, 0.55, 1.2), 0xa07ac8, 0.8, 0.3), rim=rolled(0x6a4488), rrim=rolled(0xe03a20), bone=bone(0xc8b48a), brown=hide(0x5a3c2c, 4), under=hide(0x2a1a38, 5), sting=fade(ringed(0x6a3a90, 0x2a143c, 9), 0xd04038, 0.92, 0.15), eye_g=bright(0xff5030), dark=DK, breast=chevrons(carapace(_sv, 0x6a4490, 3, seed=6), (_sr, _sr), n=2, w=0.12, slope=0.9), cape=cape_cloth(woven(0x331c4c, 7, folds=3), _sr, mark_star), edge=piping(0x5a3a78))
def striker(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.shell, top=2.13, low=1.8); k.sides(p, w.shell, a=72, rim=w.rim, rows=((1.88, 0.98), (1.7, 1.03), (1.5, 1.05), (1.34, 1.1)))
        B = k.HD(0.435, 0.485, [(1.92, 0.95), (1.83, 1.04, 0.02), (1.75, 1.04, 0.05)], -92, 92, keel=0.05, kw=50); sheet(p, w.shell, HEAD, B, ns=12, rim=w.rrim, top_rim=True, rim_w=0.02)
        pts = [(0, hy + 0.38, 1.86), (0, hy + 0.36, 2.06), (0, hy + 0.16, 2.24), (0, hy - 0.1, 2.33), (0, hy - 0.33, 2.36), (0, hy - 0.5, 2.46), (0, hy - 0.52, 2.62), (0, hy - 0.42, 2.76)]  # the tail over the crown, its sting reared at the brow
        spine_tube(p, w.sting, pts, [0.14, 0.15, 0.14, 0.12, 0.1, 0.085, 0.05, 0.0], HEAD, sides=9)
        for i in (1, 2, 3, 4): ball(p, w.red, V(*pts[i]) + V(0, 0, 0.03), (0.14 - 0.012 * i, 0.055, 0.14 - 0.012 * i), HEAD, rings=5, sides=9)
        for q in (-1, 1):
            great_horn(p, w.spine_, (0.36 * q, hy - 0.26, 1.88), (0.8 * q, -0.5, 0.6), 0.34, 0.05, HEAD, curl=(0, 0.3, 0.9), sides=6, n=5)
            plaque(p, w.shell, w.rrim, [(-0.08, 0.16), (0.09, 0.18), (0.08, -0.06), (0.0, -0.3), (-0.06, -0.1)], (0.375 * q, hy - 0.27, 1.58), (0.65 * -q, -0.75, 0), UP, HEAD, thick=0.03, rim_w=0.016)
    k.gem('head', w.eye_g, B.at(0, *B.row_at(1.84), 0.02), (0.05, 0.03, 0.06), HEAD)
    k.lames(3, 0.19, w.shell, w.rrim, sleeve=w.under); k.cap(w.shell, w.rim, 0.22)
    with k.on('shoulders', 'metal', True, True) as p:  # three rows of knuckles from the neck to the arm, a spine through each
        for j, y in enumerate((-0.15, 0.0, 0.15)):
            for i, a in enumerate((84, 56, 28, 0)):
                t = math.radians(a); d = V(math.cos(t) * 1.05, y * 2.2, math.sin(t)); s = Q + V(0.01 + 0.2 * math.cos(t), y, 0.0 + 0.175 * math.sin(t)); r = 0.082 - 0.008 * abs(j - 1)
                ball(p, w.redp, s, (r, r, r), SHO, rings=5, sides=8); great_horn(p, w.spine_, s + d.normalized() * r * 0.5, d, 0.27 + (0.07 if j == 1 else 0) - 0.015 * i, 0.044, SHO, curl=(0, 0, 0.35), sides=6, n=3)
    k.body(w.under); F = k.breast(w.breast, w.shell, w.rim, rows=((1.19, 0.8), (1.1, 0.96), (0.98, 1.02), (0.86, 1.0)), m='metal', collar=w.shell); G = k.front()
    with k.on('chest', 'metal') as p:
        emblem(p, w.red, G, 1.0, 0, 0.08, 0.12, CHEST, w.rrim, out=0.03, pts=((0, -1.2), (0.4, -0.3), (1, 0.5), (0.35, 0.3), (0, 1), (-0.35, 0.3), (-1, 0.5), (-0.4, -0.3)))
        sheet(p, w.violet, SPINE, k.BD(0.3, 0.308, [(0.86, 0.99), (0.7, 1.0)], back=0.245), ns=18, rim=w.rim, rim_w=0.016)
        for a in (-60, -48, 48, 60): jag(p, w.red, G.at(a, *G.row_at(0.9), 0.0), (0, 0, 1), G.s, 0.16, 0.06, SPINE)
    B = k.belt(w.brown, w.edge, h=0.085)
    with k.on('chest') as p:  # a buckle of knuckle bones
        for x in (-0.085, 0.0, 0.085): ball(p, w.bone, (x, -0.375 + 0.25 * x * x, 0.68), (0.045, 0.03, 0.055), HIPS, rings=5, sides=8)
        for x in (-0.045, 0.045): ball(p, w.bone, (x, -0.38, 0.65), (0.03, 0.025, 0.035), HIPS, rings=4, sides=7)
    k.tassets([w.violet, w.redp, w.shell], w.rim, seg=((14, 54), (58, 110), (114, 168)), L=0.22)
    k.glove(w.violet, w.shell, w.rim); C = k.bracer(w.violet, w.rrim, r=0.125, flare=1.2)
    with k.on('hands', 'metal', True) as p:
        sheet(p, w.redp, la(), k.ARM(0.52, 0.152, [(-0.035, 0.95), (0.0, 1.03), (0.04, 1.08)]), ns=14, rim=w.rrim, top_rim=True, rim_w=0.016)
        for y in (-0.08, 0.0, 0.08): great_horn(p, w.spine_, (0.6, y, 1.107 + 0.12), (-0.5, y * 3, 1), 0.15, 0.03, la(), sides=5, n=3)
    k.leg('legs', w.violet); k.thigh(w.violet, w.rim); k.knee(w.redp, w.rrim, 1.12, m='metal', slot='feet')
    k.boot(w.violet, w.shell, w.rrim, 1.3, cuff=w.redp, sole=w.dark, toe=w.shell, m='metal')
    k.cape(w.cape)


# ═════════ Genesis: a V of olive fins over a lilac brow, tall curled fins on tan shoulders, great green-swirled bracers ═════════
_gt, _gg, _grs = 0xd8a878, 0x3f8c34, 0xa84848
@tier('druid25', glow=0x8af0e0, tan=flow(worn(_gt, 1, 0.6, 1.12), _gg, n=2, seed=5, w=0.14, halo=0.0, cu=3, cv=3), fin=fade(flow(worn(_gt, 2, 0.6, 1.1), _grs, n=3, seed=9, w=0.12, halo=0.0), 0xf0d8a8, 0.85), rose=flow(carapace(_grs, 0xe0a070, 4), 0xe0b080, n=3, seed=11, w=0.1, halo=0.0), green=flow(worn(0x2f7a2c, 3, 0.5, 1.2), 0x8ad860, n=3, seed=14, w=0.13, halo=0.3, cu=3, cv=3), olive=worn(0x7a7434, 4, 0.55, 1.2), orim=rolled(0xa89a50), rim=rolled(0xe0b484), lilac=worn(0xb8a0e8, 5, 0.6, 1.25), blue=worn(0x58b8d8, 6, 0.6, 1.3), leaf=fade(worn(0x3a4a1c, 7, 0.5, 1.2), 0x7a8a3a, 0.7), under=hide(0x5a3a2a, 8), red=hide(0x6a2420, 9), dark=DK, eye_g=bright(0xa0fff0), breast=chevrons(carapace(0xc08a58, 0x7a8a34, 3, 0.07, 10), (0x7a8a34, _grs), n=3, w=0.12, slope=1.2), cape=cape_cloth(woven(0x3f5a26, 11, folds=3), _gt, mark_leaf))
def genesis(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.lilac, top=2.12, low=1.84); k.sides(p, w.tan, a=80, rim=w.rim, rows=((1.88, 0.98), (1.72, 1.03), (1.54, 1.05), (1.42, 1.08)))
        M = k.HD(0.435, 0.485, [(1.94, 0.94), (1.82, 1.03, 0.03), (1.7, 1.03, 0.04), (1.6, 1.0, 0.03)], -86, 86, keel=0.05, kw=50)
        for q in (-1, 1):
            plaque(p, w.blue, w.orim, [(-0.13 * q, 0.07), (0.02 * q, 0.08), (0.17 * q, 0.16), (0.15 * q, -0.03), (0.02 * q, -0.1), (-0.13 * q, -0.05)], M.at(27 * q, *M.row_at(1.8), 0.012), (1, 0.45 * q, 0), (0, 0.05, 1), HEAD, thick=0.03, rim_w=0.016)  # the painted brow over the eyes
            plaque(p, w.olive, w.orim, [(-0.01, -0.13), (0.09, -0.05), (0.32, 0.22), (0.56, 0.62), (0.28, 0.36), (0.0, 0.08)], (0.0, hy - 0.52, 1.88), (0.96 * q, 0.22, 0), (0, 0.2, 1), HEAD, thick=0.045, rim_w=0.024)  # the V
            plaque(p, w.lilac, w.rim, [(-0.07, 0.14), (0.08, 0.16), (0.08, -0.06), (0.0, -0.28), (-0.06, -0.1)], (0.375 * q, hy - 0.27, 1.58), (0.65 * -q, -0.75, 0), UP, HEAD, thick=0.03, rim_w=0.016)
    k.gem('head', w.eye_g, (0, hy - 0.555, 1.92), (0.038, 0.022, 0.055), HEAD)
    k.lames(3, 0.2, w.tan, w.rim, sleeve=w.under); k.cap(w.tan, w.rim, 0.24, deep=0.3)
    with k.on('shoulders', 'metal', True, True) as p:  # the fins: one tall and curled in at the tip, others stepping down the arm
        fin = lambda L, W: [(0.0, -W), (0.45 * L, -W * 0.95), (0.8 * L, -W * 0.35), (0.98 * L, W * 0.7), (1.03 * L, W * 1.5), (0.8 * L, W * 0.75), (0.5 * L, W * 0.7), (0.0, W)]
        for y in (-0.1, 0.07):
            for a, L, W in ((84, 0.62 if y > 0 else 0.5, 0.1), (48, 0.44, 0.085), (16, 0.38, 0.08), (-14, 0.3, 0.07)):
                d = V(math.cos(math.radians(a)), y * 0.7, math.sin(math.radians(a))).normalized(); plaque(p, w.fin, w.rim, fin(L, W), Q + V(0.02 + 0.09 * math.cos(math.radians(a)), y, 0.04 + 0.05 * math.sin(math.radians(a))), d, V(0, -1, 0).cross(d) * -1, SHO, thick=0.035, rim_w=0.02)
        for x, y, r in ((0.05, -0.235, 0.055), (0.15, -0.19, 0.04)): ball(p, w.green if x < 0.1 else w.blue, Q + V(x, y, 0.03), (r, 0.03, r * 1.3), SHO, rings=5, sides=8)
    k.body(w.under); F = k.breast(w.breast, w.tan, w.rim, rows=((1.19, 0.8), (1.1, 0.97), (0.98, 1.03), (0.86, 0.99), (0.76, 0.98)), m='metal'); G = k.front()
    with k.on('chest', 'metal') as p:
        plaque(p, w.olive, w.orim, [(-0.2, 0.09), (0, -0.05), (0.2, 0.09), (0.09, -0.07), (0, -0.2), (-0.09, -0.07)], G.at(0, *G.row_at(0.84), 0.03), (1, 0, 0), UP, SPINE, thick=0.03, rim_w=0.018)
        for q in (-1, 1): emblem(p, w.rose, G, 1.06, 36 * q, 0.11, 0.08, CHEST, w.rim, out=0.02, pts=((-1, -0.2), (-0.2, -1), (1, -0.3), (0.9, 0.8), (-0.3, 0.8)))
    k.belt(w.green, w.rim, h=0.09, m='metal'); k.tassets([w.green, w.rose, w.tan], w.rim, seg=((0.5, 34), (38, 96), (100, 168)), L=0.23, m='metal')
    k.arm('hands', w.leaf)
    C = k.bracer(w.green, w.rim, x=0.59, r=0.162, w=0.115, flare=1.18, m='metal', rim_w=0.032)
    with k.on('hands', 'metal', True) as p:
        emblem_ = [(-0.085, -0.03), (0.0, -0.065), (0.085, -0.03), (0.06, 0.045), (-0.06, 0.045)]; plaque(p, w.blue, w.rim, emblem_, (0.6, 0, 1.107 + 0.176), (-1, 0, 0.1), (0, 1, 0), la(), thick=0.03, rim_w=0.018)
        jags(p, w.fin, C, 0.105, [(-40, 0.1), (0, 0.15), (40, 0.1)], 0.1, 0.1, la(), d=(1, 0.5), t=0.03)
        for y, L in ((-0.07, 0.18), (0.0, 0.24), (0.07, 0.18)): blade_geo(p, w.leaf, V(0.8, y, 1.107 + 0.11), V(1, y * 1.5, 0.05), V(0, 1, 0), L, 0.075, t=0.025, bend=V(0, 0, -0.25) * L * 4, bones=hand())  # leaves over the hand
    k.leg('legs', w.red); k.thigh(w.rose, w.rim); k.knee(w.tan, w.rim, 1.12, m='metal', slot='feet')
    k.boot(w.red, w.tan, w.rim, 1.25, cuff=w.rose, sole=w.dark, toe=w.rose, m='metal')
    with k.on('feet', 'metal', True) as p: diamond(p, w.green, w.rim, (LX, -0.155, 0.145), (0, -1, 0), UP, 0.034, 0.07, ll())
    k.cape(w.cape)


# ═════════ Enigma, the Oracle's and the Doomcaller's: robes cased in an insect's folded wings, open down the front on the cloth beneath ═════════
def wings(case, vein, cloth, cloth2, dark_, scarab, leather, mark):
    return dict(case=flow(worn(case, 1, 0.55, 1.15), vein, n=2, seed=6, w=0.05, halo=0.15, cu=3, cv=2, stretch=0.4, mirror=False), long=framed(flow(worn(case, 2, 0.5, 1.15), dark_, n=3, seed=9, w=0.07, halo=0.0, cu=4, cv=1, stretch=0.15, mirror=False), vein, 0.06), rim=rolled(vein), fin=fade(worn(case, 3, 0.45, 1.05), dark_, 0.95, 0.4), fine=fade(worn(dark_, 4, 0.7, 1.4), case, 0.9, 0.5), cloth=woven(cloth, 5, folds=5), cloth2=woven(cloth2, 6, folds=4), corset=carapace(case, vein, 5, 0.06, 7), under=woven(cloth, 8, folds=3), scarab=worn(scarab, 9, 0.6, 1.35), dark=DK, glove=hide(leather, 10), gloves=panel(hide(leather, 11)), cape=cape_cloth(woven(cloth2, 12, folds=3), vein, mark), edge=piping(vein))
def wingrobe(k, w, cuff=True):
    """The robe the four casters of Ahn'Qiraj share. (Its girdle of shell cases is the belt.)"""
    hx, hy = k.hc; k.body(w.under, pouch=w.glove)
    F = k.breast(w.cloth, w.case, None, rows=((1.18, 0.78), (1.08, 0.9), (0.96, 0.97), (0.84, 0.98), (0.72, 0.99)), keel=0.0); G = k.front()
    with k.on('chest', 'metal') as p:
        for q in (-1, 1):  # (the cases folded back from the breast, and a corset of shell below it, scalloped at the top)
            sheet(p, w.case, CHEST, k.BD(0.3, 0.318, [(1.2, 0.8), (1.08, 0.94), (0.96, 1.01), (0.86, 1.0)], *sorted((q * 34, q * 94))), ns=6, thick=0.03, rim=w.rim, rim_w=0.02)
            emblem(p, w.corset, G, 0.94, 20 * q, 0.105, 0.06, SPINE, w.rim, out=0.03, pts=((-1, -0.8), (1, -0.8), (1, 0.1), (0.3, 1), (-0.5, 0.9), (-1, 0.2)))
        sheet(p, w.corset, SPINE, k.BD(0.305, 0.325, [(0.93, 1.0), (0.82, 0.985), (0.7, 1.01)], back=0.245), ns=18, thick=0.026, rim=w.rim, top_rim=True, rim_w=0.016)
        sheet(p, w.case, CHEST, k.BD(0.25, 0.245, [(1.245, 0.95), (1.16, 1.08)], 40, 320, back=0.21), ns=14, rim=w.rim, rim_w=0.018)
    k.robe(w.cloth2, w.cloth, None, bottom=0.13, flare=(0.39, 0.37), gap=30, rim=w.edge)
    with k.on('chest', 'metal') as p:  # four long cases hung to the hem, over a row of short ones
        for q in (-1, 1):
            for a0, a1, z1 in ((22, 62, 0.13), (58, 102, 0.15), (98, 142, 0.15), (138, 179, 0.15)): sheet(p, w.long, {'hips': 0.75, f"upperleg.{'l' if q > 0 else 'r'}": 0.25}, k.BD(0.333, 0.345, [(0.7, 0.96), (0.52, 1.05), (0.34, 1.13), (z1, 1.23)], *sorted((q * a0, q * a1)), back=0.262), ns=4, thick=0.022, rim=w.rim, rim_w=0.022)
    with k.on('waist', 'metal') as p:
        for q in (-1, 1):
            for a0, a1 in ((4, 38), (36, 74), (72, 116), (114, 170)): sheet(p, w.case, HIPS, k.BD(0.35, 0.365, [(0.71, 0.96), (0.62, 1.04), (0.52, 1.08), (0.48, 1.04)], *sorted((q * a0, q * a1)), back=0.275), ns=4, thick=0.026, rim=w.rim, rim_w=0.018)
    k.lames(3, 0.19, w.case, w.rim, sleeve=w.cloth); k.cap(w.case, w.rim, 0.22, m='metal')
    k.glove(w.glove, w.gloves, w.edge); k.sleeve(w.cloth2, w.cloth, w.edge, wide=0.175, drop=0.05)
    if cuff: k.cuff(w.corset, w.rim, m='metal')
    k.leg('legs', w.cloth); k.boot(w.glove, None, w.edge, sole=w.dark, toe=w.case, tip=0.05); k.cape(w.cape)
def finfan(k, w, rows, W=0.11):
    """Fins of shell fanned from the shoulder: (angle up, front to back, length) each."""
    with k.on('shoulders', 'metal', True, True) as p:
        for a, y, L in rows:
            t = math.radians(a); d = V(math.cos(t), y * 1.4, math.sin(t)).normalized(); great_horn(p, w.fin, Q + V(0.02 + 0.1 * math.cos(t), y, 0.02 + 0.1 * math.sin(t)), d, L, W, SHO, curl=(-0.25 * math.sin(t), 0, 0.45), sides=6, n=5, squash=(1.0, 0.36), power=0.7)
def prong(p, sw, rim, at, d, L, W, curl=0.0):
    d = V(*d).normalized(); s = V(0, 1, 0).cross(d).normalized() if abs(d.x) < 0.9 else V(1, 0, 0)
    plaque(p, sw, rim, [(-W, 0), (W, 0), (W * 0.9, 0.35 * L), (W * 0.35 + curl, 0.72 * L), (curl, L), (-W * 0.45 + curl * 0.6, 0.7 * L), (-W * 0.9, 0.35 * L)], at, s, d, HEAD, thick=0.05, rim_w=0.018)

@tier('mage25', **wings(0x6f97ac, 0xc8a850, 0x0f4a5e, 0x18566a, 0x2c4a5a, 0x3aa03a, 0x34424c, mark_star))
def enigma(k, w):
    hx, hy = k.hc; wingrobe(k, w); B = k.band(w.case, w.rim, z=1.83, h=0.06)
    with k.on('head', 'metal') as p:  # the crown: three tall straight prongs, the middle one highest, shorter ones round the back
        for a, L, W in ((0, 0.78, 0.07), (-52, 0.58, 0.065), (52, 0.58, 0.065), (-105, 0.34, 0.06), (105, 0.34, 0.06), (-150, 0.3, 0.06), (150, 0.3, 0.06)):
            q = B.at(a, *B.row_at(1.8), 0.0); great_horn(p, w.fin, q, (0.1 * math.sin(math.radians(a)), 0, 1), L, W * 1.25, HEAD, sides=6, n=5, squash=(1, 0.8), power=0.9)
            sheet(p, w.case, HEAD, k.HD(0.43, 0.47, [(1.84 + L * 0.28, 0.98), (1.86, 1.01)], a - 9, a + 9), ns=2, thick=0.05, rim=w.rim, top_rim=True, rim_w=0.016)
        ball(p, w.scarab, B.at(0, *B.row_at(1.83), 0.05), (0.045, 0.03, 0.06), HEAD, rings=5, sides=8)
        for q in (-1, 1): plaque(p, w.case, w.rim, [(-0.05, 0.08), (0.06, 0.08), (0.04, -0.12), (-0.02, -0.26), (-0.05, -0.1)], (0.385 * q, hy - 0.2, 1.72), (0.5 * -q, -0.85, 0), UP, HEAD, thick=0.028, rim_w=0.014)
    finfan(k, w, ((74, 0.05, 0.42), (48, -0.09, 0.44), (30, 0.1, 0.46), (8, -0.04, 0.4), (-12, 0.09, 0.3)), 0.12)
    G = k.front()
    with k.on('chest', 'metal') as p:  # the scarab at the breast
        c = G.at(0, *G.row_at(1.07), 0.03); ball(p, w.scarab, c, (0.06, 0.035, 0.075), CHEST, rings=6, sides=9)
        for q in (-1, 1):
            for i in range(3): great_horn(p, w.scarab, c + V(0.05 * q, 0, 0.03 - 0.035 * i), (1 * q, -0.1, 0.8 - 0.8 * i), 0.13, 0.016, CHEST, curl=(0, 0, 0.7 - 0.5 * i), sides=5, n=3)

@tier('priest25', **wings(0x76913f, 0xc8c070, 0xa01214, 0x4a5a28, 0x2e3e1c, 0xc83020, 0x5a4a28, mark_leaf))
def oracle(k, w):
    hx, hy = k.hc; wingrobe(k, w, cuff=False); B = k.band(w.case, w.rim, z=1.82, h=0.045)
    with k.on('head', 'metal') as p:  # the crown: four tall blades standing at the corners of the band, bent in like a flame's tongues
        for q in (-1, 1):
            for a, L in ((28, 0.82), (118, 0.66)):
                pts = great_horn(p, w.fin, B.at(a * q, *B.row_at(1.8), -0.01), (0.22 * q, -0.12 if a < 90 else 0.2, 1), L, 0.1, HEAD, curl=(-0.3 * q, 0.05, 0.25), sides=6, n=6, squash=(1.0, 0.42), power=0.75)
                great_horn(p, w.fin, pts[1], (0.75 * q, 0, 0.9), 0.24, 0.05, HEAD, curl=(-0.6 * q, 0, 0.6), sides=5, n=4, squash=(1, 0.45))
        plaque(p, w.scarab, w.rim, [(0, -0.1), (0.055, 0.0), (0, 0.11), (-0.055, 0.0)], B.at(0, *B.row_at(1.83), 0.02), (1, 0, 0), UP, HEAD, thick=0.03, rim_w=0.016)
    finfan(k, w, ((88, 0.0, 0.66), (62, -0.1, 0.52), (56, 0.11, 0.56), (28, 0.0, 0.42), (4, -0.1, 0.3)), 0.13)
    with k.on('shoulders', 'metal', True, True) as p:
        for a in (-50, 0, 50): t = math.radians(a); d = V(math.cos(t) * 0.8, math.sin(t), -0.7); plaque(p, w.case, w.rim, [(-0.09, 0), (0.09, 0), (0.1, 0.16), (0, 0.27), (-0.1, 0.16)], Q + V(0.06, math.sin(t) * 0.1, 0.0), V(-math.sin(t), math.cos(t), 0), d, SHO, thick=0.028, rim_w=0.018)
    k.bracer(w.case, w.rim, x=0.64, r=0.165, w=0.05, flare=0.86, m='metal')
    G = k.front()
    with k.on('chest', 'metal') as p: emblem(p, w.scarab, G, 1.09, 0, 0.1, 0.06, CHEST, w.rim, out=0.02, pts=((0, -1.1), (1, 0.2), (0.7, 0.9), (0, 0.35), (-0.7, 0.9), (-1, 0.2)))

@tier('warlock25', **wings(0x7c4470, 0x8a8a40, 0x4c5222, 0x4a2444, 0x3a1a34, 0xb8b848, 0x3c2a38, mark_flame))
def doomcaller(k, w):
    hx, hy = k.hc; wingrobe(k, w); B = k.band(w.case, w.rim, z=1.84, h=0.035)
    with k.on('head', 'metal') as p:  # a low circlet: a hooked prong at the brow, two thin horns either side of it, thorns round the rest
        plaque(p, w.case, w.rim, [(-0.06, -0.09), (0, -0.2), (0.06, -0.09), (0.075, 0.08), (0.03, 0.22), (0, 0.42), (-0.03, 0.22), (-0.075, 0.08)], B.at(0, *B.row_at(1.85), 0.01), (1, 0, 0), (0, 0.12, 1), HEAD, thick=0.05, rim_w=0.018)
        for q in (-1, 1):
            great_horn(p, w.fin, B.at(40 * q, *B.row_at(1.85), 0.0), (0.9 * q, -0.5, 0.7), 0.5, 0.055, HEAD, curl=(-0.7 * q, 0.2, 1.2), sides=7, n=7)
            for a, L in ((74, 0.24), (104, 0.2), (134, 0.17), (162, 0.15)): great_horn(p, w.fin, B.at(a * q, *B.row_at(1.85), 0.0), (0.6 * q * math.sin(math.radians(a)), -0.6 * math.cos(math.radians(a)), 1), L, 0.04, HEAD, curl=(0, 0, 0.4), sides=5, n=3)
            plaque(p, w.case, w.rim, [(-0.05, 0.08), (0.07, 0.09), (0.05, -0.1), (0.0, -0.34), (-0.045, -0.12)], (0.385 * q, hy - 0.2, 1.74), (0.5 * -q, -0.85, 0), UP, HEAD, thick=0.028, rim_w=0.014)
    with k.on('shoulders', 'metal', True, True) as p:  # hooked thorns in two tiers, closer set than the others' fins
        for y in (-0.14, -0.045, 0.05, 0.145):
            great_horn(p, w.fin, Q + V(0.02, y, 0.1), (0.35, y * 1.3, 1), 0.5 - 0.7 * abs(y), 0.06, SHO, curl=(0.9, 0, -0.1), sides=6, n=6); great_horn(p, w.fin, Q + V(0.15, y, 0.02), (1, y * 1.3, 0.35), 0.34, 0.05, SHO, curl=(0, 0, 0.9), sides=6, n=5)
        sheet(p, w.corset, SHO, Sheet(Q + AX * 0.06, AX, FRONT, 0.17, 0.2, [(0.1, 0.35), (0.07, 0.75), (0.0, 1.04)], 0, 360), ns=12, rim=w.rim, rim_w=0.02, cap=0.12)
    G = k.front()
    with k.on('chest', 'metal') as p: emblem(p, w.scarab, G, 1.04, 0, 0.1, 0.07, CHEST, w.rim, out=0.02, pts=((0, -1), (0.4, 0), (1, -0.3), (0.8, 0.8), (0, 0.5), (-0.8, 0.8), (-1, -0.3), (-0.4, 0)))


# ═════════ Stormcaller's: red shell inlaid with amber, a golden spike at the brow, shoulders fanned with red and amber spines, dark violet gauntlets ═════════
_cr, _ca = 0xa82014, 0xf0a030
@tier('shaman25', glow=0xffb040, red=flow(worn(_cr, 1, 0.5, 1.15), 0x4a0c10, n=4, seed=6, w=0.12, halo=0.0), shell=carapace(_cr, _ca, 3), rim=rolled(_ca), amber=worn(_ca, 2, 0.6, 1.25), spine_=fade(worn(_cr, 3, 0.55, 1.2), 0xf0a838, 0.75, 0.35), spinea=fade(worn(_ca, 4, 0.6, 1.2), 0xfff0b0, 0.9), breast=flames(flow(worn(_cr, 5, 0.5, 1.15), 0x5a0c10, n=3, seed=8, w=0.1, halo=0.0), (_ca, 0xffe080), reps=5, h=0.35), violet=carapace(0x3c2858, 0x7a5a9a, 3), vrim=rolled(0x7a5a9a), vio=hide(0x2c1e40, 6), under=hide(0x5a1412, 7), brown=panel(hide(0x4a3222, 8), 0xc89a50), edge=piping(0x7a5a30), dark=DK, gem_g=bright(0xffd060), cape=cape_cloth(woven(0x6e1612, 9, folds=3), _ca, mark_flame))
def stormcaller(k, w):
    hx, hy = k.hc
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.shell, top=2.15, low=1.8, k=1.0); k.sides(p, w.shell, a=70, rim=w.rim)
        B = k.HD(0.44, 0.49, [(1.95, 0.93), (1.85, 1.03, 0.03), (1.75, 1.05, 0.07)], -94, 94, keel=0.08, kw=50); sheet(p, w.red, HEAD, B, ns=14, rim=w.rim, top_rim=True, rim_w=0.022)
        plaque(p, w.amber, w.rim, [(-0.05, -0.1), (0, -0.24), (0.05, -0.1), (0.085, 0.08), (0.05, 0.3), (0, 0.72), (-0.05, 0.3), (-0.085, 0.08)], (0, hy - 0.545, 1.86), (1, 0, 0), (0, 0.28, 1), HEAD, thick=0.06, rim_w=0.02)
        for q in (-1, 1):
            great_horn(p, w.spine_, (0.4 * q, hy - 0.14, 1.88), (1 * q, 0, 0.55), 0.5, 0.075, HEAD, curl=(-0.4 * q, 0.2, 0.9), sides=7, n=6)
            great_horn(p, w.spinea, (0.18 * q, hy - 0.4, 1.96), (0.5 * q, -0.1, 1), 0.3, 0.05, HEAD, curl=(0, 0.3, 0), sides=6, n=4)
            plaque(p, w.shell, w.rim, [(-0.1, 0.16), (0.09, 0.2), (0.11, -0.04), (0.02, -0.36), (-0.07, -0.12)], (0.37 * q, hy - 0.29, 1.6), (0.62 * -q, -0.78, 0), UP, HEAD, thick=0.04, rim_w=0.022)
        for i in range(3): great_horn(p, w.spine_, (0, hy - 0.12 + 0.19 * i, 2.11 - 0.05 * i), (0, 0.6, 1), 0.28, 0.05, HEAD, curl=(0, 0.5, 0), sides=6, n=4)
    k.lames(3, 0.2, w.shell, w.rim, sleeve=w.under, m='metal'); k.cap(w.breast, w.rim, 0.245, m='metal', deep=0.3)
    with k.on('shoulders', 'metal', True, True) as p:  # two fans of spines by turns red and amber, from beside the neck round to the arm
        for y, ks in ((-0.09, 1.0), (0.09, 1.1)):
            for i, a in enumerate((92, 70, 48, 26, 4, -18)):
                t = math.radians(a); d = V(math.cos(t), y * 1.5, math.sin(t)); great_horn(p, w.spine_ if i % 2 == 0 else w.spinea, Q + V(0.02 + 0.13 * math.cos(t), y, 0.11 * math.sin(t)), d, (0.5 if i % 2 == 0 else 0.34) * ks * (1 - 0.05 * i), 0.066 if i % 2 == 0 else 0.075, SHO, sides=6, n=3, squash=(1, 0.75))
    k.body(w.under, pouch=w.brown); F = k.breast(w.breast, w.shell, w.rim, rows=((1.19, 0.8), (1.1, 0.96), (0.98, 1.03), (0.84, 1.0)), m='metal', collar=w.shell); G = k.front()
    with k.on('chest', 'metal') as p:
        for q in (-1, 1): emblem(p, w.amber, G, 1.05, 32 * q, 0.12, 0.09, CHEST, w.rim, out=0.03, pts=((-1 * q, -0.9), (0.2 * q, -0.4), (1.1 * q, 0.9), (0.1 * q, 0.5), (-0.7 * q, 0.7)))
        sheet(p, w.red, SPINE, k.BD(0.3, 0.32, [(0.86, 1.0), (0.7, 1.0)], back=0.245), ns=18, rim=w.rim, rim_w=0.016)
    k.gem('chest', w.gem_g, G.at(0, *G.row_at(1.03), 0.04), (0.045, 0.028, 0.06), CHEST)
    B = k.belt(w.brown, w.edge, h=0.1)
    with k.on('chest', 'metal') as p: emblem(p, w.amber, B, 0.68, 0, 0.1, 0.09, HIPS, w.rim, out=0.03, pts=((0, -1.2), (0.6, -0.2), (1, 0.8), (0.3, 0.45), (-0.3, 0.45), (-1, 0.8), (-0.6, -0.2)))
    k.tassets([w.shell, w.breast, w.shell], w.rim, seg=((1, 44), (48, 106), (110, 168)), L=0.27, m='metal', k=1.03)
    k.glove(w.vio, w.violet, w.vrim, m='metal'); C = k.bracer(w.violet, w.vrim, r=0.158, w=0.11, flare=1.16, m='metal', rim_w=0.03)
    with k.on('hands', 'metal', True) as p:
        for i in range(3): great_horn(p, w.spinea, (0.53 + 0.065 * i, 0, 1.107 + 0.16), (-0.5, 0, 1), 0.13, 0.032, la(), sides=5, n=2)
    k.leg('legs', w.red); k.thigh(w.red, w.rim, m='metal'); N = k.knee(w.amber, w.rim, 1.18, m='metal', slot='feet')
    k.boot(w.under, w.shell, w.rim, 1.25, sole=w.dark, toe=w.shell, m='metal')
    k.cape(w.cape)
