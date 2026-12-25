# The bosses' own helms, shoulders and chests that are famous enough for a model each (src/engine/bossArmour.ts: the rest are
# the shared shapes in their own colours, src/ui/repaint.ts), after WoW's pictures of them (the census: gear_weapons/
# boss-armour-brief.md on the `models` branch). One piece a file, <material>_<id>, id its name's (idOf in bossLoot.ts):
#
#   python scripts/blender/tiers.py <hero.glb> <out dir> plate_golem_skull_helm ...
#
# Plate is drawn on the Knight, leather on the Rogue, cloth and mail on the Mage. This file has the helms, iconic2.py the rest.
from tierkin import *
from gnollkit import swatch_uv
SETS = {}; piece = register(SETS)
GOLD, STEEL = 0xd8a83c, 0xa8acb8


# ═════════ Parts ═════════
def surf(p, sw, fn, nu, nv, bones, thick=0.02, rim=None, r=0.02, wrap=True):
    """A sheet through fn(u, v), both 0 to 1 (closed on itself across u with wrap), its edge at v = 1 rolled in `rim`."""
    P = [[V(*fn(i / nu, j / nv)) for i in range(nu if wrap else nu + 1)] for j in range(nv + 1)]; n = len(P[0]); verts, faces, uvs = [], [], []
    def nrm(i, j):
        a, b = (P[j][(i + 1) % n], P[j][i - 1]) if wrap else (P[j][min(n - 1, i + 1)], P[j][max(0, i - 1)])
        m = (a - b).cross(P[min(nv, j + 1)][i] - P[max(0, j - 1)][i]); return m.normalized() if m.length > 1e-9 else V(0, 0, 1)
    for s in (0.5, -0.5): verts += [P[j][i] + nrm(i, j) * thick * s for j in range(nv + 1) for i in range(n)]
    N = n * (nv + 1); at = lambda s, j, i: s * N + j * n + i % n
    for i in range(nu):
        uv = lambda *q: [swatch_uv(sw, min(1, x / nu), 1 - y / nv) for x, y in q]
        for j in range(nv):
            for s in (0, 1): f = [at(s, j, i), at(s, j, i + 1), at(s, j + 1, i + 1), at(s, j + 1, i)]; faces.append(tuple(f)); uvs.append(uv((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)))
        for j in (0, nv): faces.append((at(0, j, i), at(0, j, i + 1), at(1, j, i + 1), at(1, j, i))); uvs.append(uv((i, j), (i + 1, j), (i + 1, j), (i, j)))
    p.add(verts, faces, uvs, bones)
    if rim: E = P[-1] + ([P[-1][0]] if wrap else []); spine_tube(p, rim, E, [r] * len(E), bones, sides=6)
def keyed(keys):
    """Values by how far round from the front (degrees, the same both sides), eased between the ones given."""
    def fn(a):
        a = abs((a + 180) % 360 - 180)
        for x, y in zip(keys, keys[1:]):
            if a <= y[0]: t = (a - x[0]) / (y[0] - x[0]); t = t * t * (3 - 2 * t); return [p + (q - p) * t for p, q in zip(x[1:], y[1:])]
        return keys[-1][1:]
    return fn
def round_(k, a, rx, ry, z): t = math.radians(a); return (k.hc[0] + rx * math.sin(t), k.hc[1] - ry * math.cos(t), z)
def brim(k, p, sw, rim, keys, z0=1.86, rx=0.42, ry=0.46, nu=36, nv=3, bow=0.0, r=0.02):
    """A hat's brim from its band out to (radius across, radius along, height) by keys (degrees from the front, those); bow: how it swells on the way."""
    K_ = keyed(keys)
    def fn(u, v): X, Y, Z = K_(u * 360); b = bow * math.sin(v * math.pi); return round_(k, u * 360, rx + (X - rx) * v + b, ry + (Y - ry) * v + b, z0 + (Z - z0) * v)
    surf(p, sw, fn, nu, nv, HEAD, rim=rim, r=r)
def crown(k, p, sw, rows, cap, tip=None, ns=20): s = k.HD(0.42, 0.46, rows); sheet(p, sw, HEAD, s, ns=ns, cap=cap); return s
def drop_cone(k, p, sw, pts, ns=14):
    """A hat's cone through (x, y, z, radius), the last its point."""
    spine_tube(p, sw, [(k.hc[0] + x, k.hc[1] + y, z) for x, y, z, _ in pts], [q[3] for q in pts], HEAD, sides=ns)
def horns2(k, sw, at, d, L, r, curl, m='matte', bands=(), **o):
    """A horn on each side of the helm."""
    with k.on('head', m) as p:
        for q in (-1, 1): great_horn(p, sw, (at[0] * q, k.hc[1] + at[1], at[2]), (d[0] * q, d[1], d[2]), L, r, HEAD, curl=(curl[0] * q, curl[1], curl[2]), bands=bands, **o)
def face_t(k, plate, rim, open_=9, z=1.69, bottom=1.16, keel=0.05, brow=1.98, bulge=0.06, m='metal'):
    """The front of a great helm: a brow, and cheeks that leave a T for the eyes and mouth (open_: half its upright's width, degrees)."""
    with k.on('head', m) as p:
        sheet(p, plate, HEAD, k.HD(0.45, 0.5, [(brow, 0.92), (z + 0.03, 1.05, bulge * 0.7)], -92, 92, keel=keel), ns=14, rim=rim, top_rim=True, rim_w=0.03)
        for q in (-1, 1):
            sheet(p, plate, HEAD, k.HD(0.455, 0.505, [(z - 0.13, 1.06, bulge), (1.42, 1.08, bulge), (1.3, 1.02, bulge), (bottom, 0.9, bulge * 0.5)], *sorted((q * open_, q * 92)), keel=keel), ns=8, rim=rim, top_rim=True, rim_w=0.028)
            sheet(p, plate, HEAD, k.HD(0.452, 0.5, [(z + 0.04, 1.04, bulge), (z - 0.15, 1.05, bulge)], *sorted((q * 34, q * 92))), ns=6)
def deep_hood(k, w, cloth, hem, dark=None, peak=None, wide=1.06, deep=0.03, top=2.1, a=1.0, r=0.026, mantle=True):
    """A hood drawn forward over the brow: `peak` (forward, up) draws its front edge out to a point; `dark` fills it."""
    k.hood(cloth, hem, top=top, wide=wide, deep=deep, a=a, r=r)
    if peak:
        with k.on('head') as p:
            hy = k.hc[1]; F, U = peak
            def fn(u, v): x = (u - 0.5) * 2; s = 1 - abs(x) ** 1.6 * 0.94; return (x * (0.3 - 0.02 * v), hy - 0.36 - (0.13 + F * v) * s, 1.9 + 0.09 * s * (1 - v) - 0.08 * abs(x) * (1 - v) - 0.18 * abs(x) ** 1.4 * v + U * v * s)
            surf(p, cloth, fn, 12, 3, HEAD, thick=0.03, rim=hem, r=r * 0.8, wrap=False)
    if dark: k.inside(dark, a=62, rows=((1.95, 0.72), (1.75, 0.96), (1.4, 0.98), (1.18, 0.8)), ry=0.5)
    if mantle: k.mantle(cloth, hem, a=18)


# ═════════ Plate helms ═════════
def horned(k, w, L=0.62, curl=(0.05, -0.3, 1.5)):  # (Raging Berserker's and the Vikings': a plain helm open in a T, a horn out of each side)
    hy = k.hc[1]
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.plate, top=2.16, keel=0.03); k.sides(p, w.plate, a=84, rim=w.rim)
        spine_tube(p, w.rim, [V(0, hy - 0.5, 1.97), V(0, hy - 0.3, 2.12), V(0, hy, 2.18), V(0, hy + 0.35, 2.06)], [0.03, 0.042, 0.042, 0.02], HEAD, sides=6)
        for q in (-1, 1): plaque(p, w.rim, w.rim, [(0, 0), (0.24, 0.01), (0.27, 0.07), (0.1, 0.09), (0, 0.17)], (0.0, hy - 0.575, 1.74), (q, -0.0, 0), (0, 0.25, 1), HEAD, thick=0.05, rim_w=0.012, warp=lambda x, y: -1.25 * q * x * x)
        diamond(p, w.gem, w.rim, (0, hy - 0.58, 1.85), (0, -1, 0.2), UP, 0.045, 0.055, HEAD)
        for q in (-1, 1): k_ = V(0.44 * q, hy - 0.06, 1.9); spine_tube(p, w.rim, [k_, k_ + V(0.08 * q, 0, 0.02)], [0.115, 0.1], HEAD, sides=10)
    face_t(k, w.face, w.rim, open_=10)
    horns2(k, w.horn, (0.5, -0.06, 1.92), (1, -0.1, 0.05), L, 0.092, curl, n=8, sides=9)
_horn = ringed(0xe0cfa4, 0x7a5a34, 9)
piece('plate_raging_berserkers_helm', plate=worn(0x9a2a20, 1, 0.55, 1.2), face=framed(worn(0x9a2a20, 4, 0.55, 1.2), 0x5a1410, 0.05), rim=rolled(0xc89440), gem=worn(0xe0b050, 2), horn=ringed(0xc8a060, 0x5a3418, 9))(lambda k, w: horned(k, w, 0.6, (0.1, -0.5, 1.7)))
piece('plate_horned_viking_helmet', plate=worn(0x9a9ca4, 1, 0.55, 1.2), face=worn(0xa8a8ac, 4, 0.55, 1.2), rim=rolled(0xc07a34), gem=worn(0xe8c070, 2), horn=_horn)(lambda k, w: horned(k, w, 0.74, (-0.3, 0.0, 2.2)))


@piece('plate_golem_skull_helm', plate=worn(0x6e6272, 1, 0.55, 1.2), cheek=framed(worn(0x766a7a, 2, 0.55, 1.2), 0x4a4250, 0.09), rim=rolled(0x8a7c90))
def golem_skull(k, w):  # a smooth skullcap over a heavy squared band, flat cheeks closing to a chin, the eyes and nose bare
    hy = k.hc[1]
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.plate, rx=0.425, ry=0.47, top=2.2, low=1.86, k=1.05)
        k.sides(p, w.plate, a=88, rim=w.rim, rows=((1.9, 1.0), (1.65, 1.06), (1.42, 1.06), (1.18, 0.98)))
        sheet(p, w.plate, HEAD, k.HD(0.455, 0.5, [(1.96, 1.03, 0.02), (1.76, 1.08, 0.04)], 0, 360), ns=20, thick=0.04, rim=w.rim, top_rim=True, rim_w=0.025)
        plaque(p, w.rim, w.rim, [(-0.36, 0.05), (-0.12, 0.05), (0, 0.11), (0.12, 0.05), (0.36, 0.05), (0.33, -0.02), (0.1, -0.02), (0, 0.03), (-0.1, -0.02), (-0.33, -0.02)], (0, hy - 0.575, 1.82), (1, 0, 0), UP, HEAD, thick=0.03, rim_w=0.01, warp=lambda x, y: -1.05 * x * x)
        for q in (-1, 1): sheet(p, w.cheek, HEAD, k.HD(0.46, 0.51, [(1.56, 1.07, 0.05), (1.42, 1.09, 0.09), (1.28, 1.04, 0.1), (1.12, 0.86, 0.09)], *sorted((q * 9, q * 90)), keel=0.06), ns=8, thick=0.03, rim=w.rim, top_rim=True, rim_w=0.028)
        for q in (-1, 1): sheet(p, w.plate, HEAD, k.HD(0.46, 0.505, [(1.85, 1.05), (1.54, 1.07)], *sorted((q * 34, q * 92))), ns=6)


@piece('plate_helm_of_endless_rage', plate=worn(0x5e5048, 1, 0.55, 1.2), rim=rolled(0xb89c78), stud=worn(0xc8c4bc, 2), dark=DK)
def endless_rage(k, w):  # a tall brown great helm, a cross cut in its face in a pale edge, riveted round the foot
    hy = k.hc[1]
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.plate, top=2.3, keel=0.05, low=1.86, k=0.86)
        S = k.HD(0.45, 0.5, [(1.9, 1.0, 0.03), (1.6, 1.07, 0.06), (1.35, 1.1, 0.07), (1.12, 1.12, 0.07)], 0, 360, keel=0.06, kw=60); sheet(p, w.plate, HEAD, S, ns=22, rim=w.rim, rim_w=0.03)
        for z, a in ((1.24, (18, 50, 85, 120, 155)),):
            for q in (-1, 1):
                for x in a: ball(p, w.stud, S.at(x * q, *S.row_at(z), 0.012), 0.032, HEAD, rings=4, sides=7)
        C = [(-0.085, 0.2), (0.085, 0.2), (0.085, 0.09), (0.31, 0.06), (0.31, -0.08), (0.085, -0.06), (0.085, -0.57), (-0.085, -0.57), (-0.085, -0.06), (-0.31, -0.08), (-0.31, 0.06), (-0.085, 0.09)]
        plaque(p, w.dark, w.rim, C, (0, hy - 0.615, 1.73), (1, 0, 0), (0, 0.19, 1), HEAD, thick=0.02, rim_w=0.028, rim_h=0.02, warp=lambda x, y: -0.9 * x * x - 0.22 * abs(x))


@piece('plate_thundering_greathelm', plate=worn(0x6a7484, 1, 0.55, 1.2), red=worn(0x7e2a20, 2, 0.55, 1.2), rim=rolled(0x9aa2ae))
def thundering(k, w):  # a legionary's: a blue-grey comb front to back over dark red, a peaked brow, long cheeks swept forward
    hy = k.hc[1]
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.red, top=2.16, low=1.84); k.sides(p, w.red, a=70, rim=w.rim, rows=((1.88, 1.0), (1.65, 1.04), (1.42, 1.05), (1.2, 1.2)))
        def comb(u, v): t = math.radians(-8 + 168 * u); r = 0.9 + 0.38 * v * math.sin(math.pi * (0.05 + 0.76 * u)) ** 0.6; return (0.0, hy - 0.5 * r * math.cos(t), 1.74 + 0.44 * r * math.sin(t))
        surf(p, w.plate, comb, 14, 2, HEAD, thick=0.1, rim=w.rim, r=0.032, wrap=False)
        sheet(p, w.plate, HEAD, k.HD(0.445, 0.495, [(1.99, 0.92, 0.0), (1.84, 1.05, 0.06), (1.77, 1.08, 0.11)], -100, 100, keel=0.05, kw=50), ns=16, rim=w.rim, rim_w=0.028)
        sheet(p, w.plate, HEAD, k.HD(0.44, 0.47, [(1.3, 1.06), (1.16, 1.24)], 98, 262), ns=10, rim=w.rim)
        for q in (-1, 1):
            plaque(p, w.red, w.rim, [(-0.17, 0.2), (0.12, 0.17), (0.02, -0.02), (0.14, -0.2), (0.1, -0.5), (-0.02, -0.4), (-0.17, -0.25)], (0.35 * q, hy - 0.33, 1.63), (-0.72 * q, -0.7, 0), (0, 0, 1), HEAD, thick=0.05, rim_w=0.026)
            plaque(p, w.plate, w.plate, [(-0.02, 0.1), (0.05, 0.08), (0.05, -0.36), (0.0, -0.3)], (0.33 * q, hy - 0.39, 1.55), (-0.72 * q, -0.7, 0), (0, 0, 1), HEAD, thick=0.05, rim_w=0.01)


@piece('plate_faceplate_of_the_impenetrable', plate=worn(0x4c4236, 1, 0.55, 1.3), face=worn(0x84705a, 7, 0.8, 1.3), rim=rolled(0xe0b83c), stud=worn(0x8a7448, 2, 0.6, 1.3), dark=DK)
def impenetrable(k, w):  # dark and gold, closed: a mask of overlapping plates set with diamond studs, a slit for the eyes, a crest
    hy = k.hc[1]; B, F = helm(k, w.plate, w.rim, cheek=w.face, dark=w.dark, open_=3, keel=0.1, top=2.2)
    with k.on('head', 'metal') as p:
        for q, f in zip((-1, 1), F):
            for a, z in ((20, 1.5), (42, 1.5), (31, 1.34), (64, 1.42)): emblem(p, w.stud, f, z, a * q, 0.052, 0.07, HEAD, w.rim, out=0.02)
        plaque(p, w.plate, w.rim, [(-0.05, 0), (0.05, 0), (0.07, 0.24), (0, 0.4), (-0.07, 0.24)], (0, hy - 0.56, 1.88), (1, 0, 0), (0, 0.5, 1), HEAD, thick=0.05, rim_w=0.02)
        for q in (-1, 1): fan(p, w.plate, w.rim, (0.36 * q, hy - 0.2, 1.93), ((55, 0.34), (28, 0.3)), 0.075, HEAD, back=0.5, k=q, rim_w=0.018)


@piece('plate_crown_of_anasterrian', glow=0x90ff30, plate=worn(0x3e444a, 1, 0.55, 1.35), red=worn(0x5e2a20, 2, 0.6, 1.25), rim=rolled(0x6c747c), gem_g=bright(0xa8ff50), dark=DK)
def anasterian(k, w):  # a blackened mask under two great square-shouldered horns that stand up either side, a green eye at the brow
    hy = k.hc[1]; helm(k, w.plate, w.rim, dark=w.dark, cheek=w.red, open_=5, keel=0.09)
    with k.on('head', 'metal') as p:
        plaque(p, w.plate, w.rim, [(-0.13, 0.14), (0, 0.22), (0.13, 0.14), (0.1, -0.02), (0.05, -0.1), (0.04, -0.48), (0, -0.56), (-0.04, -0.48), (-0.05, -0.1), (-0.1, -0.02)], (0, hy - 0.61, 1.84), (1, 0, 0), (0, 0.1, 1), HEAD, thick=0.05, rim_w=0.02, warp=lambda x, y: -0.8 * x * x)
        for q in (-1, 1):
            plaque(p, w.plate, w.rim, [(-0.02, -0.5), (0.15, -0.44), (0.19, 0.0), (0.32, 0.22), (0.35, 0.46), (0.2, 0.8), (0.2, 0.5), (0.13, 0.28), (-0.02, 0.14), (-0.08, -0.1)], (0.46 * q, hy - 0.16, 1.74), (q, 0.25, 0.0), (0.0, 0.06, 1), HEAD, thick=0.09, rim_w=0.03)
            for i in range(3): spine_tube(p, w.rim, [(0.14 * q, hy - 0.61, 1.58 - 0.11 * i), (0.3 * q, hy - 0.52, 1.62 - 0.11 * i)], [0.02, 0.012], HEAD, sides=5)
    k.gem('head', w.gem_g, (0, hy - 0.645, 1.87), (0.055, 0.028, 0.065), HEAD); eyes(k, w.gem_g, z=1.69, r=0.022)


def ram(k, w, L=1.0):  # (Broken Ram Skull and Landsoul's: a rune-lit iron helm, a beast's horns curled down past its cheeks, teeth on its crown)
    hy = k.hc[1]; B, F = helm(k, w.plate, w.rim, cheek=w.face, dark=w.dark, open_=16, keel=0.05, jaw=1.08)
    horns2(k, w.horn, (0.36, -0.08, 2.0), (1, 0.05, 0.42), 1.05 * L, 0.125, (-0.1, -0.55, -3.0), n=10, sides=9, power=0.7)
    with k.on('head') as p:
        for x, y, L_ in ((0, -0.36, 0.2), (0.12, -0.26, 0.17), (-0.12, -0.26, 0.17)): great_horn(p, w.horn, (x, hy + y, 2.05), (x * 1.5, -0.3, 1), L_, 0.05, HEAD, curl=(0, 0.6, 0), n=4, sides=7)
    with k.on('head', 'glow') as p:
        ring(p, w.rune_g, (0, hy - 0.525, 1.93), 0.06, 0.014, HEAD, X=(1, 0, 0), Y=(0, 0.28, 1)); ball(p, w.rune_g, (0, hy - 0.53, 1.93), 0.02, HEAD, rings=4, sides=6)
        for q in (-1, 1): spine_tube(p, w.rune_g, [(0.12 * q, hy - 0.5, 1.95), (0.2 * q, hy - 0.46, 1.98), (0.24 * q, hy - 0.45, 1.92)], [0.012, 0.012, 0.004], HEAD, sides=5)
    eyes(k, w.rune_g, z=1.68, r=0.02)
piece('plate_broken_ram_skull_helm', glow=0x40e8ff, plate=worn(0x6c708a, 1, 0.6, 1.25), face=worn(0x9094b0, 7, 0.8, 1.3), rim=rolled(0x8a8ea4), horn=ringed(0xd0d8cc, 0x5a7a7c, 10), rune_g=bright(0x60f0ff), dark=DK)(ram)
piece('plate_landsoules_horned_greathelm', glow=0x40e8ff, plate=worn(0x666a72, 1, 0.6, 1.25), face=worn(0x9a968c, 7, 0.8, 1.3), rim=rolled(0xa89a78), horn=ringed(0xd8ccb0, 0x6a5a48, 10), rune_g=bright(0x60f0ff), dark=DK)(lambda k, w: ram(k, w, 1.2))


# ═════════ Mail helms ═════════
@piece('mail_crown_of_destruction', glow=0xff7a10, plate=worn(0x4a2c24, 1, 0.5, 1.3), rim=rolled(0xc8862c), flame_g=flames(bright(0xff6a10), (0xffc040, 0xfff0a0), reps=2), gem_g=bright(0xff8020), dark=DK)
def destruction(k, w):  # a spiked crown of dark iron with fire standing up out of it
    hy = k.hc[1]; S = k.HD(0.43, 0.475, [(1.98, 1.06), (1.86, 1.0), (1.76, 1.03, 0.02)], keel=0.04)
    with k.on('head', 'metal') as p:
        sheet(p, w.plate, HEAD, S, ns=24, thick=0.03, rim=w.rim, top_rim=True, rim_w=0.026)
        for a, L in ((0, 0.36), (36, 0.2), (-36, 0.2), (72, 0.28), (-72, 0.28), (108, 0.2), (-108, 0.2), (144, 0.26), (-144, 0.26), (180, 0.2)):
            q = S.at(a, *S.rows[0]); o = S.at(a, *S.rows[0], 0.05) - q; plaque(p, w.plate, w.rim, [(-0.07, -0.06), (0.07, -0.06), (0.055, L * 0.45), (0, L), (-0.055, L * 0.45)], q, V(*UP).cross(o), V(*UP) + o * 4, HEAD, thick=0.035, rim_w=0.018)
    with k.on('head', 'glow') as p:
        for i, a in enumerate(range(18, 360, 36)):
            q = S.at(a, *S.rows[0], -0.05); blade_geo(p, w.flame_g, q - V(0, 0, 0.05), V(0, 0.12, 1), V(*UP).cross(q - V(*k.hc, q.z)), 0.3 + 0.1 * (i % 3), 0.17, t=0.05, bend=V(0.12 * (-1) ** i, 0.1, 0), bones=HEAD)
    k.gem('head', w.gem_g, (0, hy - 0.54, 1.92), (0.05, 0.028, 0.06), HEAD)


def beast_helm(k, w, z=1.9, s=1.9, y=-0.12, snout=1.0, a=80, jaw=None, mouth=None, open_=0, teeth=4, nose=None):
    """A beast's head worn as a helm, its hide down the back: its upper jaw over the brow, or closed over the face with `jaw`."""
    hy = k.hc[1]
    with k.on('head') as p:
        k.skullcap(p, w.skin, rx=0.44, ry=0.49, top=2.16, low=1.82); k.sides(p, w.skin, a=a, rows=((1.88, 1.02), (1.6, 1.06), (1.36, 1.08), (1.12, 1.24)), rim=w.hem)
    X = beast(k, 'head', (0, hy + y, z), (0, -1, -0.06), UP, s, w.skin, jaw, w.eye_g, w.tooth, mouth, HEAD, snout=snout, open_=open_, brow=w.brow, teeth=teeth, mirror=False, stand=False, width=1.2)
    if nose:
        with k.on('head') as p: lump(p, nose, (0, 0.18 + 0.24 * snout, 0.02), (0.05, 0.035, 0.035), HEAD, X, 5, 8)
    return X


@piece('mail_big_bad_wolfs_head', glow=0xffb020, skin=pelt(0x7a4a34, 3), brow=pelt(0x54301f, 4), tooth=worn(0xe8dcc0, 5, 0.8, 1.2), eye_g=bright(0xffc030), hem=pelt(0x9a6a4a, 6), nose=worn(0x1c1614, 7), ear=pelt(0x5e3826, 8))
def big_bad_wolf(k, w):  # his whole head over the wearer's: long muzzle, bared teeth, tall ears, a ragged ruff at the cheeks
    hy = k.hc[1]; X = beast_helm(k, w, z=1.76, s=2.3, y=-0.1, snout=0.8, a=24, jaw=w.hem, mouth=w.nose, open_=0.45, nose=w.nose, teeth=5)
    with k.on('head') as p:
        for q in (-1, 1):
            blade_geo(p, w.ear, (0.27 * q, hy + 0.0, 1.98), V(0.32 * q, 0.1, 1), V(1, 0.3 * q, 0), 0.44, 0.24, t=0.08, bones=HEAD, profile=(0.8, 1.0, 0.75, 0.4, 0.0))
            for i in range(5): blade_geo(p, w.hem, (0.44 * q, hy - 0.2 + 0.1 * i, 1.76 - 0.05 * i), V(0.35 * q, -0.15 + 0.2 * i, -1), V(0, 1, 0), 0.4 + 0.04 * (i % 2), 0.16, t=0.06, bones=HEAD)
            great_horn(p, w.tooth, (0.17 * q, hy - 0.82, 1.68), (0.1 * q, -0.1, -1), 0.3, 0.045, HEAD, curl=(0, 0.4, 0), sides=6, n=4)
        for i in range(4): blade_geo(p, w.brow, (0, hy - 0.05 + 0.13 * i, 2.12 - 0.05 * i * i * 0.6), V(0, 0.9, 0.8), V(1, 0, 0), 0.26, 0.2, t=0.07, bones=HEAD)


@piece('mail_maulgarrs_warhelm', glow=0xd030e0, skin=scales(0xb8542a, 0xf0a058, 8, 6), brow=worn(0xd8883c, 4), tooth=worn(0xf0e0b8, 5, 0.8, 1.2), eye_g=bright(0xe050f0), hem=rolled(0xe09a48), horn=ringed(0xe8b878, 0x9a5a28, 9), fin=framed(worn(0x8a1c14, 6, 0.6, 1.3), 0xd07a30, 0.05))
def maulgar(k, w):  # a red dragon's head: horns swept up and back, webbed crests behind the jaw and over the crown
    hy = k.hc[1]; beast_helm(k, w, z=1.93, s=1.95, y=-0.1, snout=0.85, teeth=5)
    horns2(k, w.horn, (0.22, 0.06, 2.1), (0.35, 0.35, 1), 0.8, 0.1, (0.0, 1.0, 0.1), n=8, sides=8)
    with k.on('head') as p:
        for q in (-1, 1):
            plaque(p, w.fin, w.hem, [(0, 0.16), (0.2, 0.36), (0.24, 0.2), (0.42, 0.2), (0.36, 0.04), (0.5, -0.06), (0.34, -0.12), (0.36, -0.3), (0.16, -0.22), (0, -0.26)], (0.4 * q, hy - 0.05, 1.74), (0.45 * q, 0.9, 0), (0, 0, 1), HEAD, thick=0.03, rim_w=0.016)
            great_horn(p, w.horn, (0.38 * q, hy - 0.3, 1.62), (0.5 * q, -0.3, -0.5), 0.3, 0.045, HEAD, curl=(0, -0.6, 0.6), n=5, sides=6)
        plaque(p, w.fin, w.hem, [(-0.3, -0.05), (-0.2, 0.16), (-0.1, 0.1), (0.02, 0.28), (0.1, 0.14), (0.26, 0.24), (0.3, 0.06), (0.42, 0.04), (0.38, -0.2)], (0, hy + 0.08, 2.2), (0, 1, -0.3), (0, 0.3, 1), HEAD, thick=0.03, rim_w=0.016)


@piece('mail_steelspine_faceguard', plate=worn(0x8a7a5c, 1, 0.55, 1.25), rim=rolled(0xd8ccb0), spine=fade(worn(0xc8c0b0, 2), 0xf0ece0, 0.5), under=rings(0x7a7a80))
def steelspine(k, w):  # a mask over the mouth and jaw that rises to a point at the nose, two spines standing up at each cheek; the head is bare
    hy = k.hc[1]
    with k.on('head', 'metal') as p:
        for q in (-1, 1): sheet(p, w.plate, HEAD, k.HD(0.445, 0.51, [(1.53, 1.0, 0.06), (1.42, 1.04, 0.1), (1.28, 0.99, 0.1), (1.12, 0.82, 0.05)], *sorted((q * 0.5, q * 100)), keel=0.09, kw=45), ns=9, rim=w.rim, rim_w=0.03, top_rim=True)
        plaque(p, w.plate, w.rim, [(-0.17, -0.14), (0.17, -0.14), (0.06, 0.02), (0, 0.2), (-0.06, 0.02)], (0, hy - 0.61, 1.55), (1, 0, 0), (0, 0.12, 1), HEAD, thick=0.05, rim_w=0.022, warp=lambda x, y: -0.8 * x * x)
        for q in (-1, 1):
            for x, y, L, r in ((0.41, -0.22, 0.6, 0.075), (0.46, -0.06, 0.8, 0.085), (0.34, -0.36, 0.27, 0.055)): great_horn(p, w.spine, (x * q, hy + y, 1.4), (0.35 * q, 0.0, 1), L, r, HEAD, curl=(-0.25 * q, 0.1, 0.4), sides=6, n=6, squash=(1, 0.6))
        sheet(p, w.under, HEAD, k.HD(0.42, 0.44, [(1.3, 1.0), (1.14, 1.12)], 60, 300), ns=12, rim=w.rim)


@piece('mail_blue_aspect_helm', plate=worn(0x54443c, 1, 0.6, 1.25), rim=rolled(0xb8bcc8), steel=worn(0xb0b4c0, 2, 0.55, 1.2), mail=rings(0x5a6478))
def blue_aspect(k, w):  # a brown bowl in a frame of bright steel: a ridge, a brow band, a long nose guard and hooked cheeks
    hy = k.hc[1]
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.plate, top=2.26, low=1.84, k=0.85)
        B = k.HD(0.44, 0.49, [(1.94, 1.0, 0.02), (1.82, 1.06, 0.05)]); sheet(p, w.steel, HEAD, B, ns=20, thick=0.035, rim=w.rim, top_rim=True, rim_w=0.022)
        spine_tube(p, w.steel, [V(0, hy - 0.52, 1.9), V(0, hy - 0.36, 2.12), V(0, hy, 2.29), V(0, hy + 0.34, 2.1), V(0, hy + 0.47, 1.88)], [0.045, 0.05, 0.05, 0.05, 0.04], HEAD, sides=6, squash=(1.2, 0.6))
        plaque(p, w.steel, w.rim, [(-0.06, 0.1), (0.06, 0.1), (0.045, -0.2), (0, -0.33), (-0.045, -0.2)], (0, hy - 0.58, 1.82), (1, 0, 0), (0, 0.06, 1), HEAD, thick=0.045, rim_w=0.018)
        for q in (-1, 1):
            plaque(p, w.steel, w.rim, [(-0.14, 0.08), (0.02, 0.08), (0.05, -0.18), (0.17, -0.42), (0.13, -0.58), (-0.02, -0.42), (-0.12, -0.14)], (0.405 * q, hy - 0.2, 1.76), (-0.5 * q, -0.86, 0), UP, HEAD, thick=0.04, rim_w=0.02)
            ball(p, w.rim, (0.47 * q, hy - 0.1, 1.86), (0.05, 0.075, 0.075), HEAD, rings=5, sides=9)
        sheet(p, w.mail, HEAD, k.HD(0.43, 0.46, [(1.84, 1.0), (1.55, 1.04), (1.16, 1.2)], 92, 268), ns=12, rim=w.rim, rim_w=0.022)


# ═════════ Leather helms ═════════
def bare(a, z, o=0.0):
    """A point on the bare head (its hair on), a degrees round at height z, o out from it."""
    T = ((1.4, 0.39, 0.46, 0.36), (1.7, 0.385, 0.445, 0.36), (1.8, 0.365, 0.43, 0.34), (1.9, 0.315, 0.38, 0.29), (2.0, 0.17, 0.2, 0.16)); c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    x, f, b = (float(np.interp(z, [t[0] for t in T], [t[i] for t in T])) for i in (1, 2, 3)); return V((x + o) * s, -(f + o) * c if c > 0 else -(b + o) * c, z)
def eyepatch(k, w, side=-1):
    """A patch over one eye on a strap slung round the bare head."""
    hy = k.hc[1]
    with k.on('head') as p:
        L = [bare(a * side, 1.75 - 0.08 * math.cos(math.radians(a - 20)), 0.012) for a in range(20, 381, 20)]; spine_tube(p, w.strap, L, [0.022] * len(L), HEAD, sides=6, squash=(0.45, 1.2))
        c = V(0.15 * side, hy - 0.43, 1.64); X = V(1, 0.33 * side, 0).normalized()
        plaque(p, w.patch, w.rim, [(-0.13, 0.1), (0.0, 0.13), (0.13, 0.09), (0.12, -0.05), (0.04, -0.15), (-0.05, -0.14), (-0.12, -0.04)], c + V(0, -0.03, 0), X, UP, HEAD, thick=0.035, rim_w=0.016, warp=lambda x, y: 0.02 - 1.0 * (x * x + y * y))
        for x in (-0.115, 0.115): ball(p, w.stud, c + X * x + V(0, -0.055, 0.075), 0.017, HEAD, rings=4, sides=6)
piece('leather_eye_of_rende', patch=hide(0x3a2a20, 1), rim=rolled(0x1e1612), strap=hide(0x2a1e18, 2), stud=worn(0xc89a40, 3))(eyepatch)
piece('leather_lizardscale_eyepatch', patch=scales(0x24242a, 0x5a5c66, 6, 5), rim=rolled(0x15151a), strap=hide(0x1c1c20, 2), stud=worn(0xd0a848, 3))(lambda k, w: eyepatch(k, w, 1))


@piece('leather_moon_crown_antlers', hide=hide(0x4a3040, 1), rim=rolled(0xc8b8a0), antler=ringed(0xd8c8a8, 0x8a7458, 9), moon=worn(0xd8e0f0, 2, 0.8, 1.3), feather=fade(pelt(0xb8a48c, 3), 0xf4ecdc, 0.4))
def moon_crown(k, w):  # a band of hide with a pale moon at the brow, branching antlers from its sides, feathers behind them
    hy = k.hc[1]; S = k.HD(0.385, 0.425, [(1.86, 0.97), (1.8, 1.02), (1.73, 1.01)])
    with k.on('head') as p: sheet(p, w.hide, HEAD, S, ns=20, rim=w.rim, top_rim=True, rim_w=0.016)
    with k.on('head', 'metal') as p:
        out_ = [(math.cos(t) * 0.115, math.sin(t) * 0.115) for t in np.linspace(math.radians(150), math.radians(390), 11)]; in_ = [(math.cos(t) * 0.085, 0.045 + math.sin(t) * 0.085) for t in np.linspace(math.radians(380), math.radians(160), 9)]
        plaque(p, w.moon, w.moon, out_ + in_, (0, hy - 0.475, 1.86), (1, 0, 0), (0, 0.1, 1), HEAD, thick=0.03, rim_w=0.006)
    with k.on('head') as p:
        for q in (-1, 1):
            M = great_horn(p, w.antler, (0.34 * q, hy - 0.08, 1.83), (0.75 * q, 0.15, 0.75), 0.95, 0.05, HEAD, curl=(-0.5 * q, -0.2, 1.1), n=8, sides=7)
            for i, d, L in ((2, (0.2, -0.9, 0.6), 0.28), (4, (0.9, -0.3, 0.5), 0.3), (5, (-0.35, -0.5, 0.8), 0.26), (6, (0.9, 0.1, 0.6), 0.2)): great_horn(p, w.antler, M[i], (d[0] * q, d[1], d[2]), L, 0.03, HEAD, curl=(0, 0.2, 0.7), n=4, sides=6)
            for i, (u, L) in enumerate(((-0.1, 0.34), (0.35, 0.4), (0.8, 0.36))): blade_geo(p, w.feather, (0.385 * q, hy + 0.02, 1.8), V(0.35 * q, 1, u), V(0, -u, 1), L, 0.13, t=0.03, bones=HEAD)


@piece('leather_cowl_of_defiance', glow=0xff2020, cloth=hide(0x3a383e, 1), hem=rolled(0x5a5860), dark=DK, eye_g=bright(0xff3020), ear=hide(0x4a484e, 3), mark=worn(0x9a98a0, 4))
def defiance(k, w):  # a black peaked cowl, red eyes in its shadow, long pointed ears standing out of its sides
    hy = k.hc[1]; deep_hood(k, w, w.cloth, w.hem, w.dark, peak=(0.14, -0.04), top=2.2, mantle=False)
    with k.on('head') as p:
        great_horn(p, w.cloth, (0, hy + 0.05, 2.1), (0, 0.25, 1), 0.34, 0.17, HEAD, curl=(0, 0.7, 0), n=5, sides=10)
        for q in (-1, 1): blade_geo(p, w.ear, (0.42 * q, hy - 0.05, 1.78), V(1 * q, 0.25, 0.36), V(0, -0.2, 1), 0.62, 0.2, t=0.06, bend=V(0, 0.1, -0.1), bones=HEAD, profile=(1.1, 1.05, 0.8, 0.42, 0.0)); spine_tube(p, w.mark, [(0.5 * q, hy - 0.08, 1.82), (0.68 * q, hy - 0.04, 1.88), (0.88 * q, hy + 0.04, 1.93)], [0.014, 0.012, 0.004], HEAD, sides=5)
    eyes(k, w.eye_g, z=1.66, x=(0.07, 0.13, 0.2), r=0.026, y=0.485, up=0.03)


@piece('leather_malefic_mask_of_the_shadows', glow=0xff2020, cloth=flow(hide(0x34343a, 1), 0x6a6a74, n=2, seed=4, w=0.05, halo=0.0), hem=rolled(0x8a8a94), dark=DK, eye_g=bright(0xff3020), mark=worn(0xa8a8b2, 4), cord=rolled(0x5a2620))
def malefic(k, w):  # a tall pointed cowl worked with pale scrolls, its edge drawn to a beak at the brow, red eyes within
    hy = k.hc[1]; deep_hood(k, w, w.cloth, w.hem, w.dark, peak=(0.17, -0.09), top=2.24, wide=1.1, r=0.036, mantle=False)
    with k.on('head') as p:
        great_horn(p, w.cloth, (0, hy, 2.08), (0, 0.1, 1), 0.38, 0.22, HEAD, curl=(0, 0.35, 0), n=5, sides=10, power=1.0)
        for q in (-1, 1):
            for x, z in ((0.05, 2.05), (0.13, 2.0)): spine_tube(p, w.mark, [(x * 0.4 * q, hy - 0.55, z - 0.1), (x * q, hy - 0.5, z - 0.03), (x * 1.9 * q, hy - 0.43, z)], [0.006, 0.02, 0.004], HEAD, sides=5)
            spine_tube(p, w.cord, [(0.12 * q, hy - 0.5, 1.82), (0.24 * q, hy - 0.49, 1.6), (0.24 * q, hy - 0.48, 1.36), (0.12 * q, hy - 0.45, 1.2)], [0.012, 0.02, 0.02, 0.012], HEAD, sides=5)
    eyes(k, w.eye_g, z=1.67, x=(0.07, 0.14, 0.21), r=0.03, y=0.485, up=0.03)


@piece('leather_cursed_vision_of_sargerras', glow=0x9aff20, cloth=woven(0x2e2a26, 1), rim=rolled(0x54483a), eye_g=bright(0xb0ff40), tail=woven(0x3a342c, 3))
def cursed_vision(k, w):  # Illidan's own: a dark blindfold, fel light burning through it, its ends trailing behind
    hy = k.hc[1]; S = k.HD(0.39, 0.43, [(1.71, 1.0), (1.62, 1.05), (1.52, 1.03)])
    with k.on('head') as p:
        sheet(p, w.cloth, HEAD, S, ns=24, thick=0.02, rim=w.rim, top_rim=True, rim_w=0.016, rim_h=0.01)
        for q in (-1, 1): plaque(p, w.tail, w.rim, [(-0.05, 0), (0.05, 0), (0.09, -0.42), (0.02, -0.5), (-0.03, -0.44), (-0.08, -0.52)], (0.06 * q, hy + 0.45, 1.62), (1, 0.2 * q, 0), (-0.15 * q, -0.25, 1), HEAD, thick=0.014, rim_w=0.01)
        ball(p, w.cloth, (0, hy + 0.45, 1.62), (0.075, 0.05, 0.06), HEAD, rings=5, sides=8)
    with k.on('head', 'glow') as p:
        for q in (-1, 1): r = S.row_at(1.62); spine_tube(p, w.eye_g, [S.at(a * q, *r, 0.012) + V(0, 0, 0.012 * i) for i, a in enumerate((9, 20, 32))], [0.012, 0.04, 0.01], HEAD, sides=6, squash=(0.5, 1))


@piece('leather_geistlordes_punishment_sack', sack=flow(woven(0x6a7c7c, 1, folds=3), 0x4a5a5a, n=2, seed=6, w=0.09, halo=0.0), hem=rolled(0x9a7a44), rope=rolled(0x8a6a3a, beads=9), stitch=worn(0x2a2622, 3), dark=DK, frill=woven(0x8a6c44, 5))
def punishment_sack(k, w):  # a hangman's sack over the whole head, its mouth sewn shut, tied in a ruff at the neck
    hy = k.hc[1]; S = k.HD(0.43, 0.475, [(2.14, 0.42), (2.05, 0.78), (1.9, 0.98), (1.65, 1.06, 0.02), (1.42, 1.04, 0.01), (1.26, 0.82), (1.2, 0.78)])
    with k.on('head') as p:
        sheet(p, w.sack, HEAD, S, ns=22, cap=2.22)
        great_horn(p, w.sack, (0.03, hy + 0.08, 2.1), (0.25, 0.2, 1), 0.26, 0.19, HEAD, curl=(0.8, 0.4, -0.4), n=5, sides=10, power=0.8)
        ring(p, w.rope, (0, hy, 1.235), 0.365, 0.034, HEAD, Y=(0, 1, 0), n=21, sq=1.1)
        sheet(p, w.frill, HEAD, k.HD(0.4, 0.42, [(1.24, 0.86), (1.18, 1.1), (1.08, 1.26)]), ns=22, rim=w.hem, rim_w=0.03)
        L = [S.at(a, *S.row_at(1.5), 0.01) + V(0, 0, 0.02 * math.cos(math.radians(a * 4))) for a in range(-34, 35, 8)]; spine_tube(p, w.stitch, L, [0.012] * len(L), HEAD, sides=5)
        for a in range(-28, 29, 11): spine_tube(p, w.stitch, [S.at(a, *S.row_at(1.56), 0.0), S.at(a, *S.row_at(1.5), 0.026), S.at(a, *S.row_at(1.44), 0.0)], [0.011] * 3, HEAD, sides=5)
        L = [S.at(14, *S.row_at(1.62 + 0.09 * i), 0.008) for i in range(5)]; spine_tube(p, w.stitch, L, [0.011] * 5, HEAD, sides=5)
        for i in range(4): spine_tube(p, w.stitch, [S.at(8, *S.row_at(1.66 + 0.09 * i), 0.0), S.at(14, *S.row_at(1.66 + 0.09 * i), 0.026), S.at(20, *S.row_at(1.66 + 0.09 * i), 0.0)], [0.011] * 3, HEAD, sides=5)


# ═════════ Cloth hats and hoods ═════════
def cocked(k, w, keys, band=None, z0=1.84):
    """A cocked hat: a low crown, its brim turned up all round to the heights of `keys`."""
    with k.on('head') as p:
        crown(k, p, w.felt, [(2.16, 0.6), (2.06, 0.86), (1.94, 0.98), (1.82, 1.02)], 2.2); brim(k, p, w.felt, w.trim, keys, z0=z0, bow=0.035, r=0.026)
    if band: k.band(band, w.trim, z=1.81, h=0.05)
@piece('cloth_captains_tricorne', felt=worn(0x26242a, 1, 0.7, 1.3), trim=rolled(0xc8923c), bone=worn(0xe6e0d0, 2, 0.75, 1.2), dark=DK, band=worn(0x8a2a1e, 3))
def tricorne(k, w):  # a pirate captain's: black, gold braid, a skull and crossed bones on the front
    hy = k.hc[1]; cocked(k, w, [(0, 0.62, 0.62, 2.2), (30, 0.62, 0.62, 2.32), (78, 0.82, 0.66, 2.08), (92, 0.84, 0.66, 2.04), (130, 0.62, 0.62, 2.24), (180, 0.6, 0.6, 2.3)], band=w.band)
    with k.on('head') as p:
        skull3(p, w.bone, w.dark, (0, hy - 0.655, 2.08), 1.0, HEAD, n=(0, -1, -0.28))
        for q in (-1, 1): spine_tube(p, w.bone, [(-0.17 * q, hy - 0.6, 1.98), (-0.15 * q, hy - 0.61, 1.99), (0.15 * q, hy - 0.64, 2.17), (0.17 * q, hy - 0.64, 2.18)], [0.028, 0.017, 0.017, 0.028], HEAD, sides=6)


@piece('cloth_whitemaynes_chapeau', glow=0xa01008, felt=woven(0x8c1420, 1, folds=2), trim=rolled(0xd8a040), band=framed(worn(0xb0701e, 2), 0xf0c868, 0.1), gem_g=bright(0xc81410), gold=worn(0xe0b050, 3))
def chapeau(k, w):  # the High Inquisitor's: crimson, its two front wings swept high and apart, a ruby on a gold band
    hy = k.hc[1]; cocked(k, w, [(0, 0.56, 0.58, 2.0), (14, 0.56, 0.59, 2.1), (34, 0.66, 0.62, 2.5), (72, 0.84, 0.66, 2.22), (95, 0.86, 0.64, 2.1), (135, 0.62, 0.62, 2.3), (180, 0.58, 0.6, 2.36)], band=w.band)
    with k.on('head', 'metal') as p:
        fan(p, w.gold, w.trim, (0, hy - 0.57, 1.9), ((90, 0.24), (62, 0.2), (118, 0.2), (36, 0.17), (144, 0.17)), 0.035, HEAD, back=-0.05, thick=0.02, rim_w=0.008)
    k.gem('head', w.gem_g, (0, hy - 0.53, 1.83), (0.055, 0.035, 0.07), HEAD, rings=6, sides=10)


def fedora(k, w):  # (the Crimson Felt Hat and Don Rigoberto's: a pinched crown, a wide brim dipped in front and behind, a ribbon)
    hy = k.hc[1]
    with k.on('head') as p:
        def top(u, v):
            a = u * 360; c = math.cos(math.radians(a)); s = math.sin(math.radians(a)); R = [1.0, 0.97, 0.9, 0.78, 0.45, 0.0]; Z = [1.86, 2.0, 2.14, 2.24, 2.25, 2.22]
            i = min(4, int(v * 5)); t = v * 5 - i; r = R[i] + (R[i + 1] - R[i]) * t; z = Z[i] + (Z[i + 1] - Z[i]) * t; f = max(0.0, c) * v
            return round_(k, a, 0.41 * r * (1 - 0.28 * f * abs(s)), 0.455 * r, z + 0.05 * f - (0.09 * max(0, 1 - r * 2.2) if v > 0.7 else 0))
        surf(p, w.felt, top, 24, 5, HEAD, thick=0.015)
        brim(k, p, w.felt, w.trim, [(0, 0.8, 0.94, 1.78), (45, 0.86, 0.9, 1.86), (90, 0.93, 0.84, 2.03), (135, 0.87, 0.84, 1.95), (180, 0.78, 0.86, 1.82)], z0=1.87, nv=4, r=0.018)
        S = k.HD(0.418, 0.463, [(1.97, 0.99), (1.88, 1.02)]); sheet(p, w.ribbon, HEAD, S, ns=22, rim=w.ribbon, top_rim=True, rim_w=0.012, rim_h=0.008)
        for i in (-1, 1): plaque(p, w.ribbon, w.ribbon, [(0, -0.02), (0.12, -0.07), (0.1, 0), (0.12, 0.07), (0, 0.02)], (0.435, hy - 0.05, 1.93), (0, i, 0.12), UP, HEAD, thick=0.03, rim_w=0.01)
piece('cloth_crimson_felt_hat', felt=woven(0xb0281c, 1, folds=2), trim=rolled(0xe8a030), ribbon=worn(0xe08a28, 2))(fedora)
piece('cloth_don_rigoberttos_lost_hat', felt=woven(0x4a4c78, 1, folds=2), trim=rolled(0x6a6c9c), ribbon=worn(0x2a2c4c, 2))(fedora)


def pointed(k, w, R=0.92, lean=0.3, H=1.05, dip=0.16):
    """A witch's hat: a tall bent cone over a broad drooping brim, a band about it."""
    hy = k.hc[1]
    with k.on('head') as p:
        n = 7; drop_cone(k, p, w.felt, [(0.06 * math.sin(3 * t) * t * 2, lean * t * t, 1.84 + H * t, 0.44 * (1 - t) ** 0.92 + 0.0) for t in np.linspace(0, 0.93, n)] + [(0.1, lean * 1.05, 1.84 + H, 0.0)], ns=18)
        brim(k, p, w.felt, w.trim, [(0, R, R, 1.8 - dip * 0.2), (90, R * 1.02, R, 1.78 - dip * 0.8), (180, R, R * 0.96, 1.78 - dip)], z0=1.88, nv=4, r=0.018)
        S = k.HD(0.43, 0.45, [(2.03, 0.86), (1.9, 1.0)]); sheet(p, w.band, HEAD, S, ns=20, rim=w.edge, top_rim=True, rim_w=0.016)
@piece('cloth_wicked_witchs_hat', felt=woven(0x2a2438, 1, folds=3), trim=rolled(0x1a1626), band=flow(worn(0x5a4a8a, 2), 0x9a88c8, n=3, seed=4, w=0.09), edge=rolled(0x7a68b0))
def witchs_hat(k, w): pointed(k, w)
@piece('cloth_preceptors_hat', glow=0x40f0ff, felt=woven(0x33323e, 1, folds=3), trim=rolled(0x9a9086), band=framed(worn(0x5a5866, 2), 0xa89e90, 0.12), edge=rolled(0xa89e90), gem_g=bright(0x60f0ff))
def preceptor(k, w):  # a scholar's: straight, tall and slim, its brim short, a pale stone in the band
    pointed(k, w, R=0.62, lean=0.1, H=0.98, dip=0.0); k.gem('head', w.gem_g, (0, k.hc[1] - 0.455, 1.965), (0.045, 0.03, 0.05), HEAD)


@piece('cloth_mishundar_circlet_of_the_mind_flayer', glow=0xff40a0, cloth=woven(0xa81420, 1, folds=2), trim=rolled(0xd8a83c), gold=framed(worn(0xc89030, 2), 0xf0d070, 0.12), gem_g=bright(0xc02070), scroll=worn(0xe0b850, 3))
def mishundar(k, w):  # a red mitre in gold: a tall panel up its front edge, a scrolled band, an arch of gold wire behind
    hy = k.hc[1]
    with k.on('head') as p:
        def side(u, v):
            a = u * 360; c = math.cos(math.radians(a)); h = 1.82 + (0.26 + 0.5 * max(0, c) ** 1.4 + 0.1 * max(0, -c)) * v; s = 1.0 + 0.05 * math.sin(v * math.pi) - 0.32 * v
            return round_(k, a, 0.425 * s * (1 - 0.3 * v), 0.465 * (1.0 + 0.06 * v), h)
        surf(p, w.cloth, side, 28, 4, HEAD, thick=0.025, rim=w.trim, r=0.022); sheet(p, w.cloth, HEAD, k.HD(0.42, 0.46, [(2.05, 0.6), (1.95, 0.85), (1.84, 0.98)]), ns=18, cap=2.09)
    with k.on('head', 'metal') as p:
        plaque(p, w.gold, w.trim, [(-0.055, 0), (0.055, 0), (0.05, 0.66), (0, 0.8), (-0.05, 0.66)], (0, hy - 0.51, 1.84), (1, 0, 0), (0, 0.01, 1), HEAD, thick=0.05, rim_w=0.018)
        ring(p, w.trim, (0, hy + 0.12, 2.1), 0.3, 0.022, HEAD, X=(0, 1, 0), Y=(0, 0.2, 1), n=17, sq=1.05)
        for q in (-1, 1): coil(p, w.scroll, (0.3 * q, hy - 0.42, 1.95), 0.075, 0.018, HEAD, (0.75 * q, 0.66, 0), UP, n=11, sides=6)
    k.band(w.gold, w.trim, z=1.83, h=0.06); k.gem('head', w.gem_g, (0, hy - 0.575, 1.99), (0.04, 0.03, 0.06), HEAD, rings=6, sides=9)


@piece('cloth_uni_mind_headdress', cloth=woven(0x4a2a54, 1, folds=3), top=worn(0x7a1c1c, 2, 0.55, 1.2), hem=rolled(0x6c4a74), trim=rolled(0x9a3830))
def uni_mind(k, w):  # a violet hood open round the whole face, a peaked dark red cap laid over its crown
    hy = k.hc[1]; k.hood(w.cloth, w.hem, top=2.13, wide=1.04, a=1.3, r=0.03)
    with k.on('head') as p:
        S = k.HD(0.455, 0.535, [(2.16, 0.5), (2.11, 0.74), (2.04, 0.93, 0.03)], keel=0.06); sheet(p, w.top, HEAD, S, ns=22, cap=2.22, rim=w.trim, rim_w=0.028)
        spine_tube(p, w.trim, [V(0, hy - 0.56, 2.05), V(0, hy - 0.4, 2.16), V(0, hy, 2.24), V(0, hy + 0.35, 2.12)], [0.02, 0.026, 0.026, 0.01], HEAD, sides=6)


@piece('cloth_crown_of_the_ogre_king', iron=flow(worn(0x6e2c20, 1, 0.5, 1.25), 0xb86a4a, n=3, seed=5, w=0.06, halo=0.0), rim=rolled(0x9a4a34), horn=fade(worn(0x5a6a7c, 2), 0xc8d4dc, 0.55), gem=worn(0xf08a28, 3, 0.8, 1.4), gold=worn(0xc87a40, 4))
def ogre_king(k, w):  # a hoop of rust-red iron, its points curled horns, a crest at the brow round an amber stone
    hy = k.hc[1]; S = k.HD(0.44, 0.49, [(1.95, 1.02), (1.87, 1.0), (1.8, 1.02)])
    with k.on('head', 'metal') as p:
        sheet(p, w.iron, HEAD, S, ns=26, thick=0.035, rim=w.rim, top_rim=True, rim_w=0.022)
        for q in (-1, 1):
            for a, L in ((48, 0.22), (80, 0.25), (112, 0.25), (146, 0.22)): great_horn(p, w.horn, S.at(a * q, *S.rows[0], -0.01), (0.25 * math.sin(math.radians(a)) * q, -0.25 * math.cos(math.radians(a)), 1), L, 0.036, HEAD, curl=(-0.6 * math.sin(math.radians(a)) * q, 0.6 * math.cos(math.radians(a)), 0.3), n=5, sides=6)
            great_horn(p, w.horn, (0.12 * q, hy - 0.52, 1.96), (0.9 * q, -0.1, 0.5), 0.36, 0.045, HEAD, curl=(-1.3 * q, 0.2, 1.4), n=7, sides=7)
        plaque(p, w.gold, w.rim, [(0, -0.17), (0.11, -0.03), (0.14, 0.12), (0.06, 0.1), (0.06, 0.24), (0, 0.33), (-0.06, 0.24), (-0.06, 0.1), (-0.14, 0.12), (-0.11, -0.03)], (0, hy - 0.54, 1.93), (1, 0, 0), (0, 0.08, 1), HEAD, thick=0.05, rim_w=0.02)
        ball(p, w.gem, (0, hy - 0.585, 1.97), (0.04, 0.025, 0.06), HEAD, rings=5, sides=8)


@piece('cloth_electromagnetic_gigaflux_reactivator', glow=0x60c0ff, steel=worn(0x9aa0a8, 1, 0.55, 1.2), rim=rolled(0xc89a40), brass=worn(0xc08a34, 2, 0.6, 1.25), coil=ringed(0xb0683a, 0x5a2a14, 12), lens_g=bright(0x80d0ff), strap=hide(0x4a3222, 3), blade=fade(worn(0xb0b4bc, 4), 0xf0f0f0, 0.5), bulb_g=bright(0xffe8a0))
def gigaflux(k, w):  # a gnome's contraption: a steel cap, goggles, two bright fins at its sides, a coil and a lit bulb on top
    hy = k.hc[1]; S = k.HD(0.43, 0.48, [(1.95, 0.96), (1.84, 1.03)])
    with k.on('head', 'metal') as p:
        k.skullcap(p, w.steel, top=2.1, low=1.88); sheet(p, w.brass, HEAD, S, ns=20, thick=0.03, rim=w.rim, top_rim=True, rim_w=0.02)
        for q in (-1, 1):
            c = V(0.15 * q, hy - 0.53, 1.72); spine_tube(p, w.brass, [c + V(0, 0.1, 0), c + V(0, -0.05, 0)], [0.105, 0.1], HEAD, sides=12); ring(p, w.rim, c + V(0, -0.05, 0), 0.095, 0.02, HEAD, n=15)
            blade_geo(p, w.blade, (0.43 * q, hy - 0.05, 1.82), V(0.4 * q, 0.1, 1), V(0, 1, 0), 0.62, 0.17, t=0.04, bend=V(-0.12 * q, 0.05, 0), bones=HEAD); ball(p, w.brass, (0.44 * q, hy - 0.05, 1.83), (0.05, 0.09, 0.09), HEAD, rings=5, sides=9)
        spine_tube(p, w.coil, [V(0, hy, 2.05), V(0, hy, 2.28)], [0.075, 0.06], HEAD, sides=10)
        for z in (2.11, 2.17, 2.23): ring(p, w.rim, (0, hy, z), 0.078, 0.014, HEAD, Y=(0, 1, 0))
        tube(p, w.coil, [V(0.05, hy, 2.27), V(0.26, hy + 0.06, 2.3), V(0.4, hy + 0.08, 2.1), V(0.43, hy + 0.05, 1.92)], [0.018] * 4, HEAD, sides=6)
    with k.on('head', 'glow') as p:
        for q in (-1, 1): ball(p, w.lens_g, (0.15 * q, hy - 0.58, 1.72), (0.082, 0.022, 0.082), HEAD, rings=5, sides=10)
        ball(p, w.bulb_g, (0, hy, 2.35), (0.065, 0.065, 0.085), HEAD, rings=6, sides=9)
    with k.on('head') as p: sheet(p, w.strap, HEAD, k.HD(0.42, 0.455, [(1.75, 1.0), (1.69, 1.0)], 32, 328), ns=18)
