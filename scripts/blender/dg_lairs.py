# What a raid boss stands on: the floor of his own room, as the pictures of it show (the census: docs/boss-rooms.md). Each is
# `dg_<raid>_lair_<which>`, flat (nothing to trip on), laid over the hall's tiles with him at its middle; what stands round
# it is src/engine/lairs.ts's.
from dungeonkit import *
from dg_halls import F
from dg_outland import ring, around, star, horn
from dg_halls import reg

def cells(k, faces):
    """Flat faces, [(corners, paint)]: a mesh for each paint."""
    by = {}
    for pts, p in faces: by.setdefault(id(p), (p, []))[1].append(pts)
    for p, polys in by.values():
        bm = bmesh.new()
        for pts in polys: bm.faces.new([bm.verts.new(q) for q in pts])
        bm.normal_update(); bmesh.ops.reverse_faces(bm, faces=[f for f in bm.faces if f.normal.z < 0]); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-4)
        k._add(bm, p, None)
def plate(k, bands, n=32, z=0.02, x=0, y=0, turn=0.0, step=1.7):
    """A round floor from its middle out: [(how far, paint, or paints for its slabs in turn)], a little dais's step at most."""
    r0, out = 0.0, []
    for i, (r1, p) in enumerate(bands):
        ps = p if isinstance(p, (tuple, list)) else (p,); m = max(1, round((r1 - r0) / step))
        for j in range(m):
            a, b = r0 + (r1 - r0) * j / m, r0 + (r1 - r0) * (j + 1) / m
            for s in range(n):
                t, u = (s / n + turn) * math.tau, ((s + 1) / n + turn) * math.tau; c = [(x + math.cos(q) * r, y + math.sin(q) * r, z) for q, r in ((t, a), (t, b), (u, b), (u, a))]
                out.append((c[1:] if a < 0.01 else c, ps[(s + j) % len(ps)]))
        r0 = r1
    cells(k, out)
def blob(k, r, p, z=0.02, x=0, y=0, jag=0.25, n=32, edge=None, sx=1.0):
    """A patch with no made edge (grass, ice, burnt ground, web, slime)."""
    rs = [r * (1 + k.u(-jag, jag * 0.4)) for _ in range(n)]
    for _ in range(2): rs = [(rs[i - 1] + 2 * rs[i] + rs[(i + 1) % n]) / 4 for i in range(n)]   # (worn, not a star)
    m = max(2, round(r / 1.9)); out = []
    for j in range(m):
        for s in range(n):
            at = lambda q, f: (x + math.cos(q % n / n * math.tau) * rs[q % n] * f * sx, y + math.sin(q % n / n * math.tau) * rs[q % n] * f, z); a, b = j / m, (j + 1) / m
            c = [at(s, a), at(s, b), at(s + 1, b), at(s + 1, a)]; out.append((c[1:] if not j else c, edge if edge and j == m - 1 else p))
    cells(k, out)
def slabs(k, w, d, size, pick, z=0.02, x=0, y=0):
    """A square floor of slabs: pick(i, j, across, down) gives each its paint, or None for a hole."""
    nx, ny, out = round(w / size), round(d / size), []
    for i in range(nx):
        for j in range(ny):
            p = pick(i, j, nx, ny)
            if p: a, b = x - w / 2 + i * size, y - d / 2 + j * size; out.append(([(a, b, z), (a + size, b, z), (a + size, b + size, z), (a, b + size, z)], p))
    cells(k, out)
def rays(k, n, r0, r1, w, p, a0=0.0, z=0.05, tip=0.2):
    for i in range(n): a = (i / n + a0) * math.tau; k.tube([(math.cos(a) * r0, math.sin(a) * r0, z), (math.cos(a) * r1, math.sin(a) * r1, z)], [w, w * tip], p, n=4, flat=(1, 0.3))
def cracks(k, n, r0, r1, p, w=0.12, z=0.05):
    for i in range(n):
        a = i / n * math.tau + k.u(-0.2, 0.2); pts = []
        for j in range(5): t = j / 4; r = r0 + (r1 - r0) * t; a += k.u(-0.14, 0.14); pts.append((math.cos(a) * r, math.sin(a) * r, z))
        k.tube(pts, [w * (1 - 0.8 * j / 4) for j in range(5)], p, n=4, flat=(1, 0.4))
def veins(k, n, R, p, w=0.12, z=0.05):
    """Cracks that wander across a floor, forking as they go."""
    for i in range(n):
        a, r = k.u(0, math.tau), R * math.sqrt(k.u(0.02, 0.7)); x, y, d = math.cos(a) * r, math.sin(a) * r, k.u(0, math.tau); pts = [(x, y, z)]
        for j in range(5):
            d += k.u(-0.8, 0.8); x += math.cos(d) * R * 0.13; y += math.sin(d) * R * 0.13
            if math.hypot(x, y) > R: break
            pts.append((x, y, z))
            if j == 2: f = d + k.u(0.6, 1.0) * (-1) ** i; k.tube([(x, y, z), (x + math.cos(f) * R * 0.1, y + math.sin(f) * R * 0.1, z), (x + math.cos(f + 0.4) * R * 0.17, y + math.sin(f + 0.4) * R * 0.17, z)], [w * 0.7, w * 0.5, w * 0.1], p, n=4, flat=(1, 0.4))
        if len(pts) > 2: k.tube(pts, [w * (0.35 + 0.65 * math.sin(math.pi * (j + 0.4) / len(pts))) for j in range(len(pts))], p, n=4, flat=(1, 0.4))
def crazed(k, r, ps, gap=0.12, z=0.05, step=1.9):
    """Broken slabs with no two alike, what's under them showing in the cracks between."""
    m, n, out = max(2, round(r / step)), 18, []; at = {(j, s): (r * j / m + (k.u(-0.3, 0.3) * step if 0 < j < m else 0), (s + (k.u(-0.32, 0.32) if j < m else 0)) / n * math.tau) for j in range(1, m + 1) for s in range(n)}
    P2 = lambda j, s: (math.cos(at[j, s % n][1]) * at[j, s % n][0], math.sin(at[j, s % n][1]) * at[j, s % n][0])
    for j in range(1, m + 1):
        s = 0
        while s < n:
            w = min(n - s, {1: 6, 2: 3}.get(j, 2) if k.u(0, 1) < 0.8 or j < 3 else 1); c = [P2(j, s + q) for q in range(w + 1)] + ([P2(j - 1, s + q) for q in range(w, -1, -1)] if j > 1 else [(0, 0)])
            mx, my = sum(q[0] for q in c) / len(c), sum(q[1] for q in c) / len(c); f = [(x + (mx - x) / max(0.01, math.hypot(mx - x, my - y)) * gap, y + (my - y) / max(0.01, math.hypot(mx - x, my - y)) * gap, z) for x, y in c]
            out.append((f, ps[int(k.u(0, len(ps) - 0.01))])); s += w
    cells(k, out)
def runes(k, n, r, p, s=0.34, z=0.05): [k.group(m, (x, y, z), (0, 0, d)) for x, y, d in around(n, r) for m in [k.mark()] if [k.box((s, s * 0.2, 0.03), (0, s * 0.5 * q, 0), rot=(0, 0, 25 * q), paint=p) for q in (-1, 0, 1)]]
def frame(k, w, d, t, p, z=0.04, x=0, y=0): [k.box(s, c, paint=p) for s, c in (((w + t, t, 0.05), (x, y - d / 2, z)), ((w + t, t, 0.05), (x, y + d / 2, z)), ((t, d, 0.05), (x - w / 2, y, z)), ((t, d, 0.05), (x + w / 2, y, z)))]
def pool(k, r, water, rim, x=0, y=0): plate(k, [(r, water)], 22, 0.03, x, y); ring(k, r, 0.06, 0.24, rim, x, y, 26)

GOLDY = P('#a87820', top='#f4cc58', dark=0.8); BRONZE = P('#7a4a1c', top='#c07c34', dark=0.75)

# ==== Molten Core ====
MA, MB, MO = F('#2a2326', 0.3), F('#1d181b', 0.3), G('#ff6a14', 0.7)
@model
def mc_lair_executis(k): plate(k, [(7.4, MO), (9.4, MB)], 24); blob(k, 11.0, F('#3a2c26', 0.4), 0.01, jag=0.25); crazed(k, 7.6, (MA, MB, F('#352b2c', 0.3)))
@model
def mc_lair_ragnaros(k): plate(k, [(5.6, (MA, MB)), (6.4, MB), (11.2, G('#ff5208', 0.75))], 26); blob(k, 11.8, MB, 0.01, jag=0.08); veins(k, 7, 5.4, MO, 0.1); [blob(k, r, MB, 0.035, x, y, 0.4, 14) for x, y, r in ((8.6, 2.0, 1.2), (-7.4, 5.2, 1.5), (-8.4, -3.0, 1.1), (3.0, -8.6, 1.3), (1.0, 8.9, 1.0), (7.0, -6.0, 0.8))]; [ring(k, r, 0.04, 0.12, LAVA2, n=30) for r in (6.6,)]; [k.rock(k.u(0.5, 0.9), (x, y, 0), paint=P('#2a2224', top='#54423c', blotch=0.4)) for x, y, d in around(11, 11.3, 0.2)]
# ==== Blackwing Lair ====
BA, BB, BR = F('#6c5442', 0.2), F('#4c3a2e', 0.2), F('#7a1e12', 0.12)
@model
def bwl_lair_nefarian(k): slabs(k, 20, 16, 2, lambda i, j, w, h: BB if i in (0, w - 1) or j in (0, h - 1) else (BA, F('#5c483a', 0.2))[(i + j) % 2]); frame(k, 16, 12, 0.3, BRONZE)
# ==== Onyxia ====
@model
def ony_lair_nest(k): blob(k, 11.8, F('#3c2a22', 0.4), 0.01, jag=0.25); plate(k, [(10.2, G('#e85a14', 0.45))], 26); crazed(k, 10.6, (F('#4c3a30', 0.4), F('#5a4434', 0.4), F('#423026', 0.4)), 0.09, step=2.1)
# ==== Zul'Gurub ====
ZA, ZB, ZT, ZW = F('#94784e', 0.25), F('#7c6440', 0.25), F('#3c7468', 0.2), F('#2e5a56', 0.2)
@model
def zg_lair_square(k): slabs(k, 18, 18, 2, lambda i, j, w, h: ZT if i in (1, w - 2) and 0 < j < h - 1 or j in (1, h - 2) and 0 < i < w - 1 else (ZA, ZB)[(i + j) % 2]); frame(k, 5, 5, 0.3, P('#2c6c60', top='#4a9484', dark=0.8)); [k.dia(0.8, x, y, 0.04, P('#6c5030', dark=0.9), 0.06) for x, y in ((0, 0),)]
@model
def zg_lair_hakkar(k): plate(k, [(2.4, ZB), (3.2, F('#7a1c18', 0.15)), (7.4, (ZA, ZB)), (8.2, ZT), (10.6, (ZB, ZA))], 24); rays(k, 4, 3.0, 10.4, 0.3, F('#8a1c18', 0.15), 0.125, tip=1); ring(k, 10.6, 0.05, 0.22, P('#6c5030', top='#a08050', dark=0.8))
@model
def zg_lair_gahzranka(k): blob(k, 11.4, F('#8a7650', 0.3), jag=0.18); blob(k, 9.6, ZW, 0.03, jag=0.16, edge=F('#48786a', 0.2))
@model
def zg_lair_web(k): blob(k, 9.5, F('#4c5a34', 0.4), jag=0.3); [k.tube([(0, 0, 0.05), (x, y, 0.05)], [0.07, 0.05], WEB, n=3) for x, y, d in around(12, 9.0)]; [ring(k, r, 0.05, 0.05, WEB, n=12) for r in (2.0, 3.8, 5.8, 8.0)]
# ==== Ahn'Qiraj ====
SA, SB, SD = F('#a87c50', 0.3), F('#9a7048', 0.3), F('#7c5636', 0.3)
@model
def aqr_lair_sand(k): blob(k, 11.0, F('#987680', 0.3), 0.01, jag=0.2, edge=F('#8a6870', 0.3)); plate(k, [(1.6, F('#40303a', 0.2)), (3.6, F('#7a5a62', 0.25)), (6.0, F('#987680', 0.3))], 24, 0.03); [ring(k, r, 0.05, 0.16, P('#ae8c94', dark=0.9, blotch=0.3), n=28) for r in (3.6, 6.0, 8.2)]
@model
def aqr_lair_flesh(k): blob(k, 10.6, F('#7c3e44', 0.4), jag=0.3, edge=F('#5c3038', 0.4)); veins(k, 16, 10, P('#a85a60', top='#d08488', dark=0.8), 0.24, 0.04)
@model
def aqr_lair_terrace(k): slabs(k, 18, 18, 2, lambda i, j, w, h: (F('#7c6474', 0.2), F('#6c5666', 0.2))[(i + j) % 2]); frame(k, 18, 18, 0.4, P('#5c5870', top='#84809c', dark=0.8)); frame(k, 7, 7, 0.3, P('#5c5870', top='#84809c', dark=0.8))
@model
def aqt_lair_skeram(k): slabs(k, 18, 16, 2, lambda i, j, w, h: F_AQ[(i + 2 * j) % 3]); frame(k, 18, 16, 0.4, P('#5c4a34', top='#8c7450', dark=0.8)); star(k, 3.6, 0.05, 0.12, GOLDY, 6)
F_AQ = [F('#8c6c48', 0.2), F('#7c603f', 0.2), F('#947450', 0.2)]
@model
def aqt_lair_viscidus(k): blob(k, 9.8, F('#5a4a34', 0.4), jag=0.2); blob(k, 8.4, F('#4c8428', 0.35), 0.03, jag=0.25); [k.ball(k.u(0.2, 0.5), (x, y, 0), scale=(1, 1, 0.3), paint=G('#8ad848', 0.4), sub=1) for x, y, d in around(9, 5.5, 0.3)]
@model
def aqt_lair_ouro(k): blob(k, 10.5, SB, 0.01, jag=0.15); plate(k, [(2.0, F('#3c2818', 0.2)), (4.4, SD), (7.0, SB)], 24, 0.03); [ring(k, r, 0.06, 0.2, P('#a87c50', dark=0.9, blotch=0.4), n=26) for r in (4.4, 7.0)]
TA, TB, TG = F('#38446a', 0.2), F('#2c3658', 0.2), P('#7a6430', top='#c8a850', dark=0.8)
@model
def aqt_lair_twins(k): slabs(k, 24, 20, 2, lambda i, j, w, h: TB if i in (0, w - 1) or j in (0, h - 1) else (TA, F('#33406a', 0.2))[(i + j) % 2]); frame(k, 20, 16, 0.3, TG); star(k, 4.0, 0.05, 0.12, TG, 6); ring(k, 4.2, 0.05, 0.14, TG, n=6)
@model
def aqt_lair_cthun(k): plate(k, [(4.6, (F('#4a4660', 0.2), F('#403c58', 0.2))), (7.4, F('#0c0a10', 0.2)), (11.6, (F('#54405e', 0.2), F('#48364f', 0.2), F('#5c4a4e', 0.2)))], 30); ring(k, 11.6, 0.05, 0.2, P('#48406a', top='#6e64a0', dark=0.8), n=34); [k.box((1.9, 1.3, 0.05), (0, -y, 0.03), paint=F('#5a6a48' if i % 2 else '#4c5c40', 0.2)) for i, y in enumerate((7.9, 9.4, 10.9))]
# ==== Naxxramas ====
NA, NB, NC, NG = F('#4e4358', 0.2), F('#3e344a', 0.2), F('#2c2436', 0.2), F('#4f8a24', 0.35)
NW = P('#7e6a94', top='#b8a4cc', dark=0.85, blotch=0.1, soft=True); NI = P('#5a5268', top='#8a80a0', dark=0.8)
@model
def nax_lair_maexxna(k): plate(k, [(11.0, (NB, NA))], 24); [k.tube([(0, 0, 0.05), (x * 0.5 + k.u(-0.3, 0.3), y * 0.5, 0.05), (x, y, 0.05)], [0.16, 0.12, 0.2], NW, n=4, flat=(1, 0.4)) for x, y, d in around(14, 11.0)]; [ring(k, r, 0.05, 0.09, NW, n=14) for r in (1.8, 3.6, 5.6, 7.8, 10.2)]
@model
def nax_lair_anub(k): plate(k, [(3.0, NC), (8.0, (NA, NB)), (9.0, NC), (11.0, NB)], 28); [ring(k, r, 0.05, 0.14, NI, n=32) for r in (3.0, 9.0)]
@model
def nax_lair_faerlinna(k): slabs(k, 14, 14, 2, lambda i, j, w, h: F('#5a2030', 0.15) if 0 < i < w - 1 and 0 < j < h - 1 else NC); frame(k, 10, 10, 0.25, P('#8a6c3c', top='#c09c58', dark=0.8)); ring(k, 3.2, 0.05, 0.14, P('#8a6c3c', top='#c09c58', dark=0.8), n=28)
@model
def nax_lair_channel(k): [(k.box((2.6, 22, 0.02), (s * 8.4, 0, 0.02), paint=NG), [k.box((0.4, 22, 0.14), (s * (8.4 + q * 1.5), 0, 0), paint=NI) for q in (-1, 1)]) for s in (-1, 1)]
@model
def nax_lair_grate(k): slabs(k, 24, 24, 2, lambda i, j, w, h: F('#2a2c30', 0.15) if i in (0, 1, w - 2, w - 1) or j in (0, 1, h - 2, h - 1) else None); [k.box((0.12, 3.8, 0.05), (i * 1.0, s * 10, 0.04), paint=NI) for i in range(-12, 13) for s in (-1, 1)]; [k.box((3.8, 0.12, 0.05), (s * 10, i * 1.0, 0.04), paint=NI) for i in range(-8, 9) for s in (-1, 1)]; frame(k, 16, 16, 0.3, NI)
@model
def nax_lair_thaddius(k):
    plate(k, [(6.6, (NA, NB)), (7.4, NC), (11.2, NG), (11.9, NC)], 26); ring(k, 7.4, 0.08, 0.24, NI, n=30); ring(k, 3.2, 0.05, 0.14, NI, n=26); [k.box((3.4, 5.6, 0.1), (s * 9.4, 0, 0), paint=NI) for s in (-1, 1)]
@model
def nax_lair_razuvious(k): plate(k, [(5.6, F('#7c6a26', 0.25)), (6.4, F('#4c2a24', 0.15)), (10.0, (F('#6c3430', 0.2), F('#5e2c2c', 0.2))), (11.0, F('#4a2c50', 0.2))], 28); [ring(k, r, 0.06, 0.18, P('#8a6428', top='#d8a848', dark=0.8), n=34) for r in (5.7, 10.0)]
@model
def nax_lair_heigan(k): [(cracks(k, 1, 0, 0.01, NG), [k.tube([(x0 + k.u(-0.6, 0.6), y0, 0.05), (x0 + k.u(-1, 1), y0 + 1.6, 0.05), (x0 + k.u(-0.8, 0.8), y0 + 3.2, 0.05)], [0.2, 0.14, 0.08], NG, n=4, flat=(1, 0.4)) for y0 in (-7, -3, 1, 4.6)]) for x0 in (-9, -3.2, 3.2, 9)]; [k.box((0.3, 18, 0.05), (x, 0, 0.02), paint=NI) for x in (-6, 0, 6)]
@model
def nax_lair_loatheb(k): plate(k, [(8.8, (F('#3f6a30', 0.35), F('#385e2c', 0.35))), (10.4, (F('#4c5488', 0.2), F('#424a7a', 0.2)))], 26); [ring(k, r, 0.05, 0.2, P('#4a4a78', top='#7c80b4', dark=0.8), n=30) for r in (8.8, 10.5)]; [blob(k, r, F('#569030', 0.4), 0.035, x, y, 0.4, 12) for x, y, r in ((-4.5, 3.5, 2.0), (4.6, 3.4, 1.6), (3.2, -4.6, 2.2), (-4.0, -4.4, 1.5))]
FI, FJ = F('#7ea4cc', 0.25), F('#5c84b0', 0.25)
@model
def nax_lair_sapphiron(k): blob(k, 11.6, FJ, 0.02, jag=0.3, edge=F('#4c5a80', 0.25)); blob(k, 7.0, FI, 0.035, jag=0.35); veins(k, 14, 10.0, P('#b0d4f0', dark=0.95), 0.1)
@model
def nax_lair_kelthuzad(k): plate(k, [(2.2, F('#2c3860', 0.2)), (3.0, F('#7484b0', 0.12)), (7.2, (F('#4a5480', 0.2), F('#404a74', 0.2))), (8.0, F('#7484b0', 0.12)), (11.4, (F('#383c60', 0.2), F('#323656', 0.2)))], 32); [ring(k, r, 0.05, 0.14, G('#58a0ff', 0.45), n=36) for r in (3.0, 8.0)]; runes(k, 12, 5.2, G('#78b8ff', 0.5), 0.6)
# ==== Karazhan ====
KA, KB, KG = F('#6c6a94', 0.12), F('#5a587e', 0.12), P('#8a6a28', top='#d0a848', dark=0.8); PL, PM = F('#6a482c', 0.2), F('#5a3c24', 0.2)
@model
def kz_lair_maiden(k): plate(k, [(2.6, F('#b8b0c8', 0.1)), (3.2, F('#8a6a28', 0.1)), (8.2, (F('#9a94b4', 0.12), F('#847ea4', 0.12))), (9.0, F('#8a6a28', 0.1)), (10.4, KB)], 28); star(k, 2.4, 0.05, 0.08, KG, 8)
@model
def kz_lair_stage(k): slabs(k, 20, 14, 1, lambda i, j, w, h: (PL, PM)[(j + (i // 5) * 3) % 2]); k.box((20.4, 0.5, 0.3), (0, -7.1, 0), paint=PM); [(k.cyl(0.24, 0.3, 0.3, (x, -6.8, 0.1), n=8, paint=KG), k.ball(0.16, (x, -6.75, 0.4), paint=FIRE2)) for x in range(-9, 10, 3)]
@model
def kz_lair_curator(k): slabs(k, 8, 24, 2, lambda i, j, w, h: F('#742030', 0.12)); [k.box((0.3, 24, 0.04), (s * 3.6, 0, 0.02), paint=KG) for s in (-1, 1)]; [k.dia(1.2, 0, y, 0.04, KG, 0.05) for y in ()]
@model
def kz_lair_aran(k): plate(k, [(6.6, F('#b0a08c', 0.12)), (7.8, F('#6e3c26', 0.12)), (11.4, (F('#7c4c74', 0.15), F('#6c4068', 0.15)))], 30); [ring(k, r, 0.05, 0.14, KG, n=36) for r in (6.6, 7.8)]; [plate(k, [(q, F('#c4b6a0', 0.1)), (q + 0.25, F('#8a7460', 0.1))], 16, 0.035, x, y) for m, r, q in ((1, 0, 1.7), (7, 4.4, 1.35)) for x, y, d in around(m, r)]; [plate(k, [(0.95, F('#94628a', 0.12)), (1.15, F('#5a3458', 0.12))], 14, 0.035, x, y) for x, y, d in around(12, 9.6)]
@model
def kz_lair_illhoof(k): plate(k, [(7.4, (F('#4a4668', 0.2), F('#403c5c', 0.2)))], 24); [ring(k, r, 0.05, 0.12, G('#a048ff', 0.5), n=32) for r in (4.4, 7.0)]; star(k, 6.9, 0.05, 0.1, G('#a048ff', 0.5), 5); runes(k, 10, 5.7, G('#c080ff', 0.5), 0.5)
@model
def kz_lair_chess(k): slabs(k, 24, 24, 3, lambda i, j, w, h: (F('#c4c0dc', 0.1), F('#26263c', 0.1))[(i + j) % 2]); frame(k, 24.6, 24.6, 0.6, P('#5a3c24', top='#8a6040', dark=0.8)); frame(k, 25.4, 25.4, 0.2, KG)
# ==== Magtheridon's, Serpentshrine, the Eye ====
@model
def mag_lair_pit(k): plate(k, [(4.0, F('#3f8a24', 0.3)), (5.0, F('#26282a', 0.2)), (9.6, (F('#36443e', 0.2), F('#2e3a36', 0.2))), (10.6, F('#5a2c20', 0.2)), (12.0, F('#2a2e2e', 0.2))], 28); [k.box((0.22, 8.0 * math.sqrt(max(0.02, 1 - (x / 4.0) ** 2)), 0.06), (x, 0, 0.04), paint=IRON) for x in (-3.2, -1.6, 0, 1.6, 3.2)]; [k.box((8.0 * math.sqrt(1 - (y / 4.0) ** 2), 0.22, 0.06), (0, y, 0.05), paint=IRON) for y in (-2, 0, 2)]; [ring(k, r, 0.06, 0.24, P('#3c3634', top='#6a5a50', dark=0.8), n=32) for r in (4.4, 10.6)]
SEA, SEB, SEM = F('#4a685a', 0.2), F('#3c564c', 0.2), P('#7a4a24', top='#b8783c', dark=0.75); WATER = F('#1c5a68', 0.15)
@model
def ssc_lair_hydross(k): slabs(k, 8, 20, 2, lambda i, j, w, h: (SEA, SEB)[(i + j) % 2]); [pool(k, 5.0, p, SEM, x) for x, p in ((-8.6, F('#2c7ca0', 0.15)), (8.6, F('#55782a', 0.25)))]; plate(k, [(2.6, F('#5e8070', 0.15))], 20, 0.03); ring(k, 2.6, 0.05, 0.16, SEM, n=24)
@model
def ssc_lair_lurker(k): plate(k, [(4.2, F('#184854', 0.15)), (11.0, WATER), (12.0, F('#6a4830', 0.2))], 28); ring(k, 12.0, 0.08, 0.3, SEM, n=34); [ring(k, r, 0.05, 0.06, F('#4a8c98', 0.1), n=26) for r in (4.4, 6.4, 8.6)]
@model
def ssc_lair_leotheras(k): slabs(k, 18, 18, 2, lambda i, j, w, h: (F('#6a5240', 0.25), F('#5c4636', 0.25), F('#765c48', 0.25))[(i * 2 + j) % 3]); frame(k, 18, 18, 0.35, SEM)
@model
def ssc_lair_vashj(k):
    plate(k, [(3.4, F('#5e8070', 0.15)), (4.2, F('#8a5a30', 0.12)), (8.0, (SEA, SEB)), (8.8, F('#8a5a30', 0.12)), (11.6, (SEB, F('#33504a', 0.2)))], 32); [ring(k, r, 0.06, 0.2, SEM, n=36) for r in (4.2, 8.8, 11.6)]
    [(k.cyl(0.55, 0.4, 0.5, (x, y, 0), n=8, paint=SEM), k.crystal(x, y, 1.7, 0.3, VIOLET, z=0.4), k.lamp(x, y, 6, '#b070ff')) for x, y, d in around(4, 10.2, 0.785)]
TKA, TKB, TKR, TKG = F('#54487c', 0.12), F('#443868', 0.12), F('#7a2440', 0.12), P('#a06a24', top='#ecb850', dark=0.8)
@model
def tk_lair_alar(k): plate(k, [(3.4, F('#c06a28', 0.12)), (4.0, F('#a87a30', 0.1)), (8.6, (TKR, F('#6a2038', 0.12))), (9.4, F('#a87a30', 0.1)), (11.6, TKB)], 32); rays(k, 16, 4.2, 8.4, 0.3, TKG); [ring(k, r, 0.05, 0.16, TKG, n=36) for r in (4.0, 9.4)]
@model
def tk_lair_reaver(k): plate(k, [(4.0, F('#6a5ea4', 0.12)), (10.6, (TKA, F('#5a4e8c', 0.12))), (11.6, F('#a07a38', 0.12))], 32); [ring(k, r, 0.06, 0.2, TKG, n=36) for r in (4.0, 10.6, 11.8)]; runes(k, 14, 7.2, G('#b070ff', 0.4), 0.5)
@model
def tk_lair_solarian(k): plate(k, [(2.4, F('#2a2458', 0.1)), (8.8, (F('#383070', 0.12), F('#322a64', 0.12))), (9.6, F('#a07a38', 0.12)), (11.4, TKB)], 32); star(k, 2.3, 0.05, 0.09, TKG, 8); [ring(k, r, 0.05, 0.1, TKG, n=36) for r in (4.0, 6.4, 9.0)]; [k.ball(s, (math.cos(a) * r, math.sin(a) * r, 0.05), scale=(1, 1, 0.4), paint=p, sub=1) for r, a, s, p in ((4.0, 0.7, 0.36, FROST), (6.4, 2.4, 0.45, G('#ffb850', 0.5)), (9.0, 4.4, 0.5, VIOLET), (6.4, 5.4, 0.3, FROST))]
@model
def tk_lair_kael(k): plate(k, [(2.6, F('#a87a30', 0.1)), (7.6, (TKR, F('#6a2038', 0.12))), (8.4, F('#a87a30', 0.1)), (11.4, (TKA, TKB))], 32); rays(k, 12, 2.8, 7.4, 0.26, TKG); [ring(k, r, 0.05, 0.18, TKG, n=36) for r in (2.6, 8.4, 11.4)]
# ==== the Black Temple, Zul'Aman ====
TMA, TMB = F('#4a504e', 0.2), F('#3a4040', 0.2)
@model
def bt_lair_supremus(k): blob(k, 11.4, F('#5a4234', 0.4), jag=0.25, edge=F('#46382e', 0.4)); veins(k, 9, 9.5, G('#e8701c', 0.5), 0.13)
@model
def bt_lair_akama(k): plate(k, [(3.4, F('#3a2c50', 0.15)), (7.6, (TMB, F('#40384a', 0.2)))], 26); [ring(k, r, 0.05, 0.13, VIOLET, n=32) for r in (3.4, 7.6)]; star(k, 7.4, 0.05, 0.08, VIOLET, 6); runes(k, 6, 5.4, VIOLET, 0.6)
@model
def bt_lair_shahraz(k): slabs(k, 18, 18, 1.5, lambda i, j, w, h: (F('#2a2c34', 0.12), F('#383a46', 0.12))[(i + j) % 2]); frame(k, 18, 18, 0.35, P('#8a6428', top='#d0a048', dark=0.8)); k.rug(8, 8, P('#5a2048', dark=0.9, blotch=0.12), P('#b08838', dark=0.9), z=0.04)
@model
def bt_lair_council(k): crazed(k, 11.6, (F('#7a5234', 0.2), F('#6a462e', 0.2), F('#875c3a', 0.2)), 0.07, step=2.3); plate(k, [(11.7, F('#2e2018', 0.2))], 28, 0.01); [ring(k, r, 0.05, 0.16, P('#8a6428', top='#d0a048', dark=0.8), n=34) for r in (3.4, 11.6)]
@model
def bt_lair_illidan(k): plate(k, [(2.4, F('#1c1416', 0.2)), (3.2, F('#8a2418', 0.12)), (8.0, (F('#3a1e1e', 0.2), F('#2c1a1c', 0.2))), (8.8, F('#8a2418', 0.12)), (12.0, (F('#33282a', 0.2), F('#2a2224', 0.2)))], 32); [ring(k, r, 0.05, 0.14, G('#e04020', 0.4), n=36) for r in (3.2, 8.8)]; star(k, 7.8, 0.05, 0.1, G('#e04020', 0.35), 8)
AMA, AMB, AMT = F('#6c7468', 0.25), F('#5e665c', 0.25), F('#2c6c68', 0.2)
@model
def za_lair_square(k): slabs(k, 18, 18, 2, lambda i, j, w, h: AMT if i in (1, w - 2) and 0 < j < h - 1 or j in (1, h - 2) and 0 < i < w - 1 else (AMA, AMB)[(i + j) % 2]); frame(k, 18, 18, 0.4, P('#4c544c', top='#7a8478', dark=0.8))
@model
def za_lair_round(k): plate(k, [(2.8, AMT), (8.2, (AMA, AMB)), (9.0, AMT), (10.8, AMB)], 24); [ring(k, r, 0.05, 0.18, P('#4c544c', top='#8a9488', dark=0.8), n=30) for r in (2.8, 9.0)]
# ==== the Sunwell ====
SWC, SWD, SWG, SWR = F('#b8a890', 0.12), F('#a4947e', 0.12), P('#a87820', top='#f4cc58', dark=0.8), F('#8a2c30', 0.12)
@model
def sw_lair_kalecgos(k): plate(k, [(2.2, F('#d0a040', 0.1)), (3.0, SWR), (7.8, (SWC, SWR)), (8.6, F('#c09038', 0.1)), (11.4, (SWC, SWD))], 24); [ring(k, r, 0.05, 0.16, SWG, n=36) for r in (3.0, 7.8, 11.4)]; rays(k, 12, 3.0, 7.6, 0.16, SWG, tip=0.6)
@model
def sw_lair_spectral(k): plate(k, [(2.2, F('#3c2c60', 0.1)), (7.8, (F('#24243c', 0.12), F('#30284c', 0.12))), (8.6, F('#5a3c8a', 0.1)), (11.0, F('#20202e', 0.12))], 24); [ring(k, r, 0.05, 0.14, VIOLET, n=34) for r in (2.2, 8.2)]
@model
def sw_lair_scar(k): blob(k, 11.6, F('#2c2420', 0.4), jag=0.35, edge=F('#4c4038', 0.4)); veins(k, 10, 10.5, F('#15100e', 0.2), 0.16); [k.rock(k.u(0.2, 0.45), (x + k.u(-1, 1), y, 0), paint=P('#1c1614', top='#3c322c', blotch=0.3)) for x, y, d in around(9, 9.0, 0.4)]
@model
def sw_lair_muru(k): plate(k, [(4.6, G('#c8a830', 0.25)), (5.4, F('#5c7c20', 0.15)), (7.2, F('#3c2438', 0.15)), (8.0, F('#5c7c20', 0.15)), (11.4, (F('#3a2030', 0.15), F('#472638', 0.15)))], 28); [ring(k, r, 0.05, 0.18, G('#a8cc30', 0.3), n=36) for r in (4.6, 7.6, 11.2)]; rays(k, 16, 4.8, 7.4, 0.12, SWG, tip=1)
@model
def sw_lair_well(k): plate(k, [(3.0, G('#ffd870', 0.5)), (7.4, G('#c87c24', 0.3)), (8.4, F('#7a2420', 0.12)), (10.8, (F('#8a5c28', 0.12), F('#7a2420', 0.12))), (11.6, F('#2e2230', 0.2))], 32); [ring(k, r, 0.1, 0.3, SWG, n=40) for r in (7.5, 11.0)]; k.lamp(0, 0, 14, '#ffc050')
# ==== Northrend ====
WA, WB, WC = F('#8a8a98', 0.15), F('#747486', 0.15), F('#5a5e78', 0.15); WG = P('#6a6c80', top='#a4a8c0', dark=0.8)
@model
def eye_lair_disc(k): plate(k, [(2.0, F('#a8b4d8', 0.1)), (4.4, WB), (5.0, F('#4a6ab0', 0.12)), (6.8, (WA, WB)), (7.4, F('#4a6ab0', 0.12)), (11.8, (WC, F('#525670', 0.15)))], 32); star(k, 4.3, 0.05, 0.1, WG, 4); [ring(k, r, 0.05, 0.14, WG, n=40) for r in (4.7, 7.1, 11.8)]; rays(k, 8, 7.4, 11.6, 0.2, WG, tip=1); runes(k, 16, 5.9, G('#78a8ff', 0.4), 0.45)
VAS = P('#5a5848', top='#8c8870', dark=0.8)
def watcher(k, tint):
    plate(k, [(3.0, tint), (3.6, F('#4c4a3e', 0.15)), (10.8, (F('#7c7860', 0.15), F('#706c56', 0.15))), (11.4, F('#4c4a3e', 0.15))], 24); [ring(k, r, 0.05, 0.16, VAS, n=34) for r in (3.3, 11.2)]
    for x, y, d in around(6, 7.0): m = k.mark(); k.tube([(-2.6, 0, 0.05), (-0.6, 1.5, 0.05), (1.8, 0.9, 0.05), (1.6, -0.9, 0.05), (-0.2, -0.8, 0.05)], [0.08, 0.22, 0.26, 0.2, 0.06], tint, n=4, flat=(1, 0.25)); k.group(m, (x, y, 0), (0, 0, d))   # (the swirls cut in its floor)
reg('vau', lair_stone=lambda k: watcher(k, F('#a0987a', 0.12)), lair_flame=lambda k: watcher(k, F('#b0602c', 0.12)), lair_storm=lambda k: watcher(k, F('#4a7a8c', 0.12)), lair_ice=lambda k: watcher(k, F('#8ab4cc', 0.12)))
@model
def rub_lair_halion(k): blob(k, 11.8, F('#3c2a20', 0.4), 0.01, jag=0.12, edge=F('#5a4a2c', 0.4)); plate(k, [(8.6, F('#46301f', 0.4)), (9.4, F('#241814', 0.3))], 28, 0.02); cracks(k, 7, 8.8, 10.8, G('#ff7028', 0.5), 0.14)
ULA, ULB, ULC, ULG = F('#6c7c90', 0.15), F('#5c6c80', 0.15), F('#3c485c', 0.15), P('#8a6428', top='#d0a048', dark=0.8); UBLUE = G('#50b8ff', 0.45)
@model
def ulr_lair_courtyard(k): plate(k, [(2.6, ULC), (3.4, F('#8c98a4', 0.12)), (8.6, (ULA, ULB)), (9.4, F('#8c98a4', 0.12)), (11.8, (F('#7a7c80', 0.2), F('#6c6e74', 0.2)))], 28); [blob(k, r, F('#c4d0e0', 0.12), 0.04, x, y, 0.4, 14) for x, y, r in ((-8.4, 5.0, 2.6), (8.8, 3.4, 2.0), (6.0, -8.2, 2.3), (-7.2, -7.0, 1.7), (1.0, 9.6, 1.8))]
@model
def ulr_lair_ignis(k):   # the two pools his iron men are cooled in; the floor is the forge's own
    for s in (-1, 1): plate(k, [(3.0, G('#2c6c88', 0.12)), (3.5, P('#5a4032', top='#94704e', dark=0.9))], 24, 0.03, s * 8.6); ring(k, 3.5, 0.06, 0.24, BRONZE, s * 8.6, 0, 28)
@model
def ulr_lair_algalon(k): plate(k, [(3.0, F('#1c2450', 0.1)), (3.6, F('#a07a38', 0.1)), (9.0, (F('#141a3c', 0.1), F('#181f46', 0.1))), (9.8, F('#a07a38', 0.1)), (11.8, F('#28305c', 0.12))], 32); [ring(k, r, 0.05, 0.14, ULG, n=40) for r in (3.3, 9.4, 11.8)]; star(k, 2.9, 0.05, 0.08, UBLUE, 7); [k.ball(0.09, (math.cos(a) * r, math.sin(a) * r, 0.05), paint=G('#d0e8ff', 0.9), sub=1) for a, r in ((k.u(0, 6.28), k.u(4.0, 8.8)) for _ in range(34))]; [k.tube([(math.cos(a) * 4.6, math.sin(a) * 4.6, 0.05), (math.cos(a + 0.3) * 6.4, math.sin(a + 0.3) * 6.4, 0.05), (math.cos(a + 0.1) * 8.4, math.sin(a + 0.1) * 8.4, 0.05)], 0.05, UBLUE, n=3) for a in (0.4, 1.7, 2.9, 4.2, 5.4)]
@model
def ulr_lair_freya(k): blob(k, 11.6, F('#4a7a34', 0.4), jag=0.25, edge=F('#5c6c3c', 0.4)); blob(k, 3.0, F('#2c7088', 0.15), 0.035, 6.0, 4.0, 0.3, 16); [k.ball(0.12, (math.cos(a) * r, math.sin(a) * r, 0.1), paint=p, sub=1) for a, r, p in ((k.u(0, 6.28), k.u(2.5, 10.5), G(('#f0a0d0', '#ffe080', '#c0a0ff')[i % 3], 0.4)) for i in range(26))]
@model
def ulr_lair_thorim(k): plate(k, [(3.2, ULC), (9.6, (F('#8a8274', 0.25), F('#7c7468', 0.25))), (10.4, ULC), (11.8, ULB)], 28); [ring(k, r, 0.05, 0.16, ULG, n=36) for r in (3.2, 10.0)]; rays(k, 8, 0.4, 3.0, 0.14, UBLUE)
@model
def ulr_lair_hodir(k): blob(k, 11.8, F('#a8c4dc', 0.2), jag=0.25, edge=F('#7890b0', 0.2)); blob(k, 6.4, F('#7cacd4', 0.2), 0.035, jag=0.3); veins(k, 14, 9.6, P('#d8ecfa', dark=0.95), 0.09)
@model
def ulr_lair_mimiron(k): plate(k, [(2.6, G('#3a90d0', 0.3)), (3.4, F('#a07a38', 0.1)), (7.8, (ULB, ULC)), (8.6, F('#a07a38', 0.1)), (11.6, (ULA, ULB))], 24); [ring(k, r, 0.05, 0.16, ULG, n=36) for r in (3.0, 8.2, 11.6)]; rays(k, 8, 3.6, 7.6, 0.12, UBLUE, 0.0625, tip=1); [k.cyl(0.4, 0.4, 0.06, (x, y, 0.02), n=8, paint=ULG) for x, y, d in around(12, 10.1)]
@model
def ulr_lair_saronite(k): blob(k, 11.4, F('#26302c', 0.35), jag=0.25, edge=F('#34403c', 0.3)); veins(k, 14, 10.4, G('#3c8a58', 0.3), 0.12)
@model
def ulr_lair_yogg(k): blob(k, 11.8, F('#1f2a26', 0.35), 0.01, jag=0.12); plate(k, [(3.4, F('#0c1210', 0.2)), (4.2, F('#3c5040', 0.2))], 24, 0.03); cracks(k, 12, 4.2, 11.0, G('#58d060', 0.4), 0.2); ring(k, 4.2, 0.06, 0.24, P('#2c3a34', top='#56685c', dark=0.8), n=28)
# ==== the dungeons' last bosses ====
def seal(k, p, r=3.4):   # the Kirin Tor's eye, cut in the Violet Hold's floor
    for s in (-1, 1): k.tube([(-r, 0, 0.05), (-r * 0.5, s * r * 0.36, 0.05), (0, s * r * 0.46, 0.05), (r * 0.5, s * r * 0.36, 0.05), (r, 0, 0.05)], [0.1, 0.24, 0.28, 0.24, 0.1], p, n=4, flat=(1, 0.25))
    ring(k, r * 0.26, 0.05, 0.2, p, n=16); [k.tube([(x * 0.7, -r * 0.5, 0.05), (x * 0.45, -r * 0.95, 0.05), (0, -r * 1.35, 0.05)], [0.24, 0.2, 0.08], p, n=4, flat=(1, 0.25)) for x in (-r, 0.01, r)]
@model
def sfk_lair_arugal(k): slabs(k, 18, 18, 1, lambda i, j, w, h: (F('#5c6474', 0.2), F('#525a6a', 0.2), F('#666e7c', 0.2))[(i + (j // 6) * 2) % 3] if math.hypot(i - w / 2 + 0.5, j - h / 2 + 0.5) < 9.2 else None); ring(k, 9.4, 0.05, 0.3, P('#3c4250', top='#707a8c', dark=0.8), n=32)
@model
def gno_lair_thermaplugg(k): plate(k, [(2.8, F('#28407c', 0.15)), (3.8, F('#a0622a', 0.12)), (9.6, (F('#38426c', 0.15), F('#303a60', 0.15))), (11.4, F('#94582a', 0.15))], 24); rays(k, 6, 3.6, 9.6, 0.4, BRONZE, tip=1); [ring(k, r, 0.05, 0.2, BRONZE, n=34) for r in (2.8, 9.7, 11.5)]; [plate(k, [(1.3, F('#1c2440', 0.15)), (1.6, F('#a0622a', 0.12))], 14, 0.035, x, y) for x, y, d in around(6, 6.7, 0.52)]
@model
def sml_lair_doan(k): plate(k, [(3.4, F('#5a1418', 0.1)), (4.0, F('#a07a38', 0.1)), (4.8, F('#741c20', 0.1))], 30, 0.04)
@model
def sma_lair_herod(k): plate(k, [(3.0, F('#7a6448', 0.25)), (9.0, (F('#6a5a48', 0.25), F('#5e5040', 0.25))), (11.6, (F('#54483c', 0.25), F('#4c4136', 0.25)))], 24); [ring(k, r, 0.05, 0.2, P('#4c4034', top='#84705a', dark=0.8), n=34) for r in (9.0, 11.6)]
@model
def uld_lair_archaedas(k): plate(k, [(8.6, (F('#4c8a4c', 0.2), F('#437c44', 0.2))), (9.6, F('#26342a', 0.2)), (11.6, (F('#4a4438', 0.2), F('#403a30', 0.2)))], 24); ring(k, 8.7, 0.05, 0.2, G('#7aff80', 0.4), n=34); ring(k, 11.6, 0.05, 0.24, P('#4c4034', top='#8a7650', dark=0.8), n=34)
@model
def mar_lair_theradras(k): blob(k, 11.6, F('#5a8c24', 0.45), jag=0.25, edge=F('#4a6c28', 0.4)); [k.ball(0.13, (math.cos(a) * r, math.sin(a) * r, 0.12), paint=G(c, 0.3), sub=1) for i in range(26) for a, r, c in ((k.u(0, 6.28), k.u(3, 10.6), ('#ff7038', '#ffc040', '#f05858')[i % 3]),)]
@model
def dmn_lair_gordok(k): plate(k, [(10.8, F('#3c3e34', 0.3))], 26, 0.01); crazed(k, 10.8, (F('#74725e', 0.25), F('#66655a', 0.25), F('#7e7c68', 0.25)), 0.08, step=2.2); [blob(k, r, F('#66743a', 0.4), 0.06, x, y, 0.4, 12) for x, y, r in ((-6.5, 4.0, 2.0), (6.8, -3.0, 2.3), (2.0, 8.0, 1.5), (-3.5, -7.0, 1.7))]
@model
def dme_lair_alzzin(k): blob(k, 11.6, F('#4c6a30', 0.4), 0.01, jag=0.15); plate(k, [(7.0, F('#5a7434', 0.4)), (7.8, F('#84826e', 0.2)), (10.6, (F('#6e6e60', 0.25), F('#626256', 0.25)))], 28)
@model
def sch_lair_gandling(k): k.rug(9, 9, P('#3a1c58', dark=0.9, blotch=0.12), P('#b88a38', dark=0.9), z=0.03); star(k, 3.0, 0.07, 0.1, P('#8a6428', top='#c89a48', dark=0.8), 4)
@model
def stl_lair_balnazzar(k): plate(k, [(3.4, F('#5e3a30', 0.2)), (4.0, F('#8a5038', 0.15)), (10.4, (F('#7a4c3c', 0.2), F('#6c4234', 0.2)))], 24); [ring(k, r, 0.05, 0.16, P('#5a3024', top='#a8684a', dark=0.8), n=32) for r in (4.0, 10.4)]
# ==== Outland's ====
@model
def bfu_lair_kelidan(k):
    plate(k, [(11.4, F('#12302a', 0.3))], 28, 0.01); crazed(k, 11.4, (F('#2c6c54', 0.3), F('#28604c', 0.3), F('#347a5e', 0.3)), 0.07, step=1.5); plate(k, [(4.6, F('#1c3a34', 0.2)), (5.2, F('#3c8468', 0.2))], 28, 0.07)
    p = [(math.cos(a) * 4.7, math.sin(a) * 4.7) for a in (0.25 * math.tau + i * math.tau / 5 for i in range(5))]; [k.tube([(*p[i], 0.12), (*p[(i + 2) % 5], 0.12)], [0.1, 0.1], G('#ffb0f0', 0.6), n=4) for i in range(5)]
@model
def mnt_lair_shaffar(k): plate(k, [(11.2, F('#1c3c44', 0.2))], 26, 0.01); crazed(k, 11.2, (F('#3c6c74', 0.2), F('#346068', 0.2), F('#447880', 0.2)), 0.08, step=2.6)
@model
def sth_lair_ikiss(k): slabs(k, 18, 18, 3, lambda i, j, w, h: (F('#4c4278', 0.15), F('#42396a', 0.15))[(i + j) % 2]); frame(k, 18, 18, 0.35, P('#5c4a90', top='#8c78c8', dark=0.8))
@model
def shl_lair_murmur(k): plate(k, [(5.0, F('#3c9080', 0.2)), (5.8, F('#1c4c48', 0.2)), (10.6, (F('#2a665e', 0.2), F('#245a54', 0.2)))], 24); [ring(k, r, 0.05, 0.14, G('#70ffe0', 0.4), n=q) for r, q in ((3.4, 6), (5.4, 34), (10.6, 34))]; [ring(k, 1.0, 0.05, 0.1, G('#70ffe0', 0.4), x, y, 6) for x, y, d in around(6, 8.1)]
@model
def bot_lair_warpsplinter(k): blob(k, 11.6, F('#4c5c98', 0.2), 0.01, jag=0.08); blob(k, 10.0, F('#5a7a34', 0.4), 0.03, jag=0.2, edge=F('#4c6a50', 0.4))
@model
def mgt_lair_kaelthas(k): plate(k, [(2.2, F('#c09038', 0.1)), (6.6, (F('#8a2c30', 0.12), F('#7a2428', 0.12))), (7.4, F('#c09038', 0.1)), (11.2, (SWC, SWD))], 32); [ring(k, r, 0.05, 0.16, SWG, n=36) for r in (2.2, 7.0, 11.2)]
# ==== Northrend's ====
@model
def nex_lair_keristrasza(k): blob(k, 11.6, F('#3c68a4', 0.2), jag=0.2, edge=F('#345484', 0.2)); blob(k, 6.6, F('#5a8cc4', 0.15), 0.035, jag=0.3); veins(k, 10, 9.8, P('#a8d4f4', dark=0.95), 0.09)
@model
def ocu_lair_eregos(k): plate(k, [(3.0, F('#3c5c9c', 0.12)), (3.8, F('#8aa0cc', 0.1)), (8.8, (F('#54689c', 0.15), F('#4a5e90', 0.15))), (9.6, F('#8aa0cc', 0.1)), (11.6, F('#3c4c78', 0.15))], 30); [ring(k, r, 0.05, 0.15, G('#70c0ff', 0.35), n=36) for r in (3.4, 9.2)]
@model
def vlh_lair_cyanigosa(k): p = P('#2c4458', top='#5c8098', dark=0.8); plate(k, [(5.6, F('#34566a', 0.15)), (6.4, F('#24404f', 0.15)), (10.8, (F('#30505e', 0.2), F('#2a4654', 0.2)))], 28); [ring(k, r, 0.05, 0.2, p, n=34) for r in (5.6, 6.6, 10.8)]; seal(k, p)
@model
def hol_lair_loken(k): plate(k, [(3.2, F('#b08840', 0.15)), (4.0, F('#6a4c28', 0.15)), (9.4, (F('#9a7c50', 0.2), F('#8c7048', 0.2))), (11.2, F('#6a4c28', 0.15))], 28); [ring(k, r, 0.05, 0.18, SWG, n=36) for r in (3.6, 9.4, 11.2)]
@model
def fos_lair_devourer(k): plate(k, [(11.0, (F('#6a5430', 0.2), F('#5c4828', 0.2)))], 28); [ring(k, r, 0.05, 0.12, P('#4a3820', top='#a8843c', dark=0.75), n=36) for r in (2.4, 4.6, 6.8, 9.0, 11.0)]; rays(k, 18, 2.4, 11.0, 0.1, P('#4a3820', top='#a8843c', dark=0.75), tip=1)
@model
def hor_lair_marwyn(k):
    p = P('#4a5468', top='#8898b0', dark=0.8); plate(k, [(3.0, F('#2c3444', 0.15)), (10.8, (F('#343c4e', 0.2), F('#2e3646', 0.2)))], 28); [ring(k, r, 0.05, 0.16, p, n=36) for r in (3.0, 10.8)]
    for x, y, d in around(8, 6.8): m = k.mark(); k.tube([(-2.4, -1.0, 0.05), (-1.0, 1.0, 0.05), (1.0, 1.3, 0.05), (1.7, 0, 0.05), (0.7, -0.8, 0.05), (0.1, 0, 0.05)], [0.08, 0.2, 0.22, 0.2, 0.16, 0.06], p, n=4, flat=(1, 0.25)); k.group(m, (x, y, 0), (0, 0, d))   # (the scrolls cut in its floor)
