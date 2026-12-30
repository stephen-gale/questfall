"""The single houses of the villages (Steve 2026-12-30, "Both, villages first"): each people's own building, one model a building, so a
village can stand as many as WoW's does, each where it stands there (scripts/wow-maps/villages.py sets them out). What was already in
the big pieces (lm_skipped.py, lm_northrend.py, lm_draenor*.py, lm_ghostlands.py) is the same shape here, alone.

python lm_houses.py <out> [name ...]"""
import sys
from lm_northrend import *
from lm_draenor2 import *
from lm_ghostlands import *
from lm_skipped import *
from lm_draenor2 import Legion
import lm_skipped, lm_humantowns as HT
OUT = sys.argv[1]; WANT = sys.argv[2:]
for c in (North, Legion, Out):
    for n in vars(c):
        if n[:2] != '__' and not hasattr(Town, n): setattr(Town, n, getattr(c, n))
def V(name, seed, st=None): return Town('lm_vh_' + name, seed, *([st] if st else []))
def one(name, seed, f, st=None):
    def go(): k = V(name, seed, st); f(k); return k
    return go
ALL = {}
def add(name, f, st=None): ALL[name] = one(name, 1200 + len(ALL), f, st)

# ---- the oracles, the vrykul ----
ORLD = P('#3c5a26', '#567a34', 0.5, 0.45, '#2e4a1e'); ORLT = P('#5c7a30', '#7c9a42', 0.55, 0.4, '#4a6626'); ORPOLE = P('#8a7a54', '#b0a074', 0.6, 0.35, '#6e6040'); ORORB = P('#b8782a', '#dc9c40', 0.7, 0.2)
def leafhood(k, r, z, h, n=16, drop=0.3):
    """Two tiers of big dark leaves hung from a peak, their tips ragged."""
    for q, zz, p in ((1.0, z, ORLD), (0.66, z + h * 0.42, ORLT)): k.lathe([(r * q * 1.06, -drop * 0.5), (r * q, 0), (r * q * 0.62, h * 0.32), (r * q * 0.2, h * 0.56)], (0, 0, zz), n, p, wob=lambda i, a, w: (a * (1.1 if i % 2 else 0.9), w - (drop if i % 2 and w < 0.05 else 0)))
def pendant(k, x, y, z, p, s=1.0): k.tube([(x, y, z), (x, y, z - 0.4 * s)], 0.025, ORPOLE, n=4); [k.ball(q * s, (x, y, z - d * s), scale=(0.8, 0.8, 1.2), paint=p, sub=1) for q, d in ((0.13, 0.5), (0.1, 0.72))]
def oraclebuilt(k, kind):
    """The oracles' huts: walls of hanging leaves inside a cage of pale crooked poles that lean together over the peak and stick out past the
    eaves with crystals and gourds hung from them. 1 is raised on a deck, a great teal crystal in its crown; 2 the low hut; 3 has a ladder."""
    n = 6; hi = kind != 2; r = 1.5 if hi else 1.55; z0 = 1.3 if hi else 0
    if hi:
        k.lathe([(r * 1.0, 0), (r * 0.94, 0.5), (r * 0.9, 1.25)], (0, 0, 0), 16, ORLD, wob=lambda i, a, z: (a * (1.06 if i % 2 else 0.95), z)); k.lathe([(r * 1.08, 0.82), (r * 0.98, 1.0), (r * 0.9, 1.15)], (0, 0, 0), 16, ORLT, wob=lambda i, a, z: (a * (1.05 if i % 2 else 0.95), z - (0.22 if i % 2 and z < 0.9 else 0)))
        for i in range(9): k.box((0.42, r * 2.5 * (1 - 0.09 * abs(i - 4) ** 1.3 / 2), 0.13), (-1.68 + 0.42 * i, 0.06 * (i % 2), z0 - 0.02 + 0.02 * (i % 3)), rot=(0, 0, k.r.uniform(-3, 3)), paint=ORPOLE if i % 2 else BHDARK)
        [k.tube([(c * r * 1.24, s * r * 1.24, 0), (c * r * 1.12, s * r * 1.12, 1.4)], [0.15, 0.12], ORPOLE, n=6) for c, s in ring(n, 1)]; [k.tube([(*a_, 1.95), (*b_, 1.9)], 0.07, ORPOLE, n=5) for i, (a_, b_) in enumerate(zip(ring(n, r * 1.12), ring(n, r * 1.12)[1:] + ring(n, r * 1.12)[:1])) if i != n - 2]; k.cyl(0.55, 0.45, 1.3, (0, 0.1, z0), n=8, paint=VOID)
    else: k.lathe([(r * 1.02, 0), (r * 0.94, 0.7), (r * 0.8, 1.35)], (0, 0, 0), 16, ORLD, wob=lambda i, a, z: (a * (1.06 if i % 2 else 0.95), z)); k.lathe([(r * 1.04, 0.62), (r * 0.94, 0.85), (r * 0.85, 1.1)], (0, 0, 0), 16, ORLT, wob=lambda i, a, z: (a * (1.05 if i % 2 else 0.95), z - (0.2 if i % 2 and z < 0.7 else 0)))
    e = z0 + 1.35; H = 1.7; leafhood(k, r * 1.12, e, H * 1.05); top = e + H * 1.02
    for i, (c, s) in enumerate(ring(n, 1)): k.tube([(c * r * 1.12, s * r * 1.12, z0), (c * r * 0.98, s * r * 0.98, e + 0.1)], [0.14, 0.11], ORPOLE, n=6); q = 1.5 + 0.12 * (i % 2); k.tube([(c * r * q, s * r * q, e - 0.18), (c * r * 0.98, s * r * 0.98, e + 0.42), (c * r * 0.4, s * r * 0.4, e + H * 0.78), (-c * 0.12 + s * 0.1, -s * 0.12 + c * 0.1, top + 0.45 + 0.2 * (i % 2))], [0.1, 0.12, 0.11, 0.09], ORPOLE, n=6); pendant(k, c * r * (q - 0.05), s * r * (q - 0.05), e - 0.12, (AQUA if kind != 2 else ORORB), 0.9)
    k.ring(0.34, top - 0.14, 0.16, n=8, paint=ORLT); F = -r * 0.98
    if kind == 1: k.lathe([(0.02, 0), (0.3, 0.5), (0.24, 1.0), (0.02, 1.5)], (0, 0, top - 0.15), 6, AQUA)
    z = 0; k.prism([(-0.42, z), (0.42, z), (0.05, z + 1.15), (-0.05, z + 1.15)], F - 0.14, F + 0.5, VOID); [k.tube([(s * 0.66, F - 0.28, z), (-s * 0.12, F - 0.12, z + 1.55)], [0.14, 0.1], BHDARK, n=6) for s in (-1, 1)]; k.tube([(-0.34, F - 0.3, z + 0.62), (0.34, F - 0.3, z + 0.66)], 0.06, ORPOLE, n=5)
    if kind == 3: q = k.mark(); [k.tube([(a * 0.36, 0, 0), (a * 0.36, 2.1, 1.35)], 0.09, ORPOLE, n=5) for a in (-1, 1)]; [k.box((0.98, 0.16, 0.09), (0, 0.25 + 0.3 * i, 0.14 + 0.193 * i), rot=(0, 0, 3 * (i % 3 - 1)), paint=ORPOLE if i % 2 else BHDARK) for i in range(6)]; k.group(q, rot=(0, 0, 40)); k.group(q, loc=(2.35, -2.2, 0))
    [k.ball(0.2, (x, y, 0.1), scale=(1.3, 0.8, 0.7), paint=ORORB if i % 2 else ORPOLE, sub=1) for i, (x, y) in enumerate(((1.25, -1.9), (1.55, -1.7), (1.4, -2.15)))]
for i in (1, 2, 3): add(f'oracle{i}', lambda k, i=i: oraclebuilt(k, i))

VGREY = [P('#5a564c', '#767064', 0.55, 0.45, '#48443a'), P('#4e4a42', '#686258', 0.55, 0.45, '#3e3a32'), P('#645e50', '#807866', 0.55, 0.45, '#524c40')]; VBEAM = P('#3c3626', '#544c36', 0.55, 0.45, '#2e291c'); VEND = P('#7a5a3e', '#9a7654', 0.7, 0.3); VHIDE = [P('#6e2620', '#94422e', 0.5, 0.5, '#54201c'), P('#5a201c', '#7a3226', 0.5, 0.5, '#441816'), P('#8a4028', '#b0603a', 0.55, 0.45, '#6e2e20')]
NIRON = P('#4a4448', '#645c62', 0.6, 0.4, '#3a3438'); BRONZE = P('#8a5a2c', '#b8803e', 0.65, 0.3); VWIN = P('#e0962c', '#ffd070', 1.0, 0.1); ICEROOF = [P('#2c3236', '#444c50', 0.5, 0.5, '#20262a'), P('#262c30', '#3a4246', 0.5, 0.5, '#1c2226'), P('#3a4448', '#566266', 0.5, 0.5, '#2c3438')]; ICEW = P('#34443e', '#4c6058', 0.55, 0.4, '#28362f')
try: VWIN = VGLOW
except NameError: pass
def vend(k, a, b, r, p=None): k.tube([a, b], r, p or VBEAM, n=5); d = [b[i] - a[i] for i in range(3)]; L = math.sqrt(sum(q * q for q in d)); [k.tube([e, tuple(e[i] + sg * d[i] / L * 0.05 for i in range(3))], r * 0.86, VEND, n=5) for e, sg in ((a, -1), (b, 1))]
def dragonhead(k, y, z, s, paint=None, eye=None, d=-1):
    """The ridge beam run out into a dragon: a thick neck, a crested skull, hooked upper and lower jaws set with teeth."""
    p = paint or VBEAM; Y = lambda f: y + d * f * s; k.tube([(0, Y(-0.9), z - 0.35 * s), (0, Y(0.3), z + 0.05 * s), (0, Y(1.0), z + 0.6 * s), (0, Y(1.5), z + 1.05 * s)], [0.24 * s, 0.25 * s, 0.22 * s, 0.24 * s], p, n=6)
    k.box((0.5 * s, 0.62 * s, 0.5 * s), (0, Y(1.62), z + 0.92 * s), paint=p, taper=0.8); k.fin([(0, Y(1.75), z + 1.28 * s), (0, Y(2.3), z + 1.34 * s), (0, Y(2.75), z + 1.16 * s), (0, Y(2.86), z + 0.86 * s)], [0.44 * s, 0.38 * s, 0.26 * s, 0.05], [0.26 * s, 0.24 * s, 0.18 * s, 0.05], p); k.fin([(0, Y(1.7), z + 0.98 * s), (0, Y(2.2), z + 0.72 * s), (0, Y(2.6), z + 0.78 * s)], [0.36 * s, 0.28 * s, 0.05], [0.18 * s, 0.14 * s, 0.04], p)
    [k.tube([(q * 0.14 * s, Y(f), z + 1.2 * s), (q * 0.14 * s, Y(f), z + 0.98 * s)], [0.05 * s, 0.01], TUSK, n=4) for q in (-1, 1) for f in (2.1, 2.4, 2.65)]; [k.tube([(q * 0.2 * s, Y(1.5), z + 1.35 * s), (q * 0.36 * s, Y(1.0), z + 1.62 * s), (q * 0.4 * s, Y(0.75), z + 2.0 * s)], [0.12 * s, 0.09 * s, 0.01], p, n=5) for q in (-1, 1)]
    [k.fin([(0, Y(f), z + h * s), (0, Y(f - 0.3), z + (h + 0.42) * s)], [0.34 * s, 0.03], [0.1 * s, 0.02], p, side=(0, 1, 0)) for f, h in ((1.1, 0.85), (0.65, 0.5), (0.2, 0.2))]
    if eye: [k.ball(0.07 * s, (q * 0.24 * s, Y(1.75), z + 1.28 * s), paint=eye, sub=1) for q in (-1, 1)]
def chainlamp(k, x, y, z, glow): k.tube([(x, y, z + 0.8), (x, y, z + 0.3)], 0.035, IRON, n=4); k.box((0.24, 0.24, 0.34), (x, y, z - 0.05), paint=glow); k.cyl(0.24, 0.04, 0.18, (x, y, z + 0.28), n=4, paint=IRON); k.box((0.32, 0.32, 0.07), (x, y, z - 0.1), paint=IRON); [k.box((0.05, 0.05, 0.36), (x + a * 0.13, y + b * 0.13, z - 0.06), paint=IRON) for a in (-1, 1) for b in (-1, 1)]
def vlodge(k, w, d, h, hide, glow, snow=False, prow=0.9, door=True, side=True, back=True, foot=True):
    """A vrykul house after Skorn's: walls of grey weathered boards between leaning beams on iron-shod stone, courses of split logs jutting
    ragged out of the eaves, one great scaled hide flung over the ridge, a dragon run out of the gable, bronze shields along the wall."""
    R = w * 0.56; zr = lambda t: h + R * 1.0 + 0.4 * (2 * t - 1) ** 2; ze = lambda t: h + 0.05 + 0.12 * (2 * t - 1) ** 2
    if foot: k.box((w + 0.35, d + 0.35, 0.45), (0, 0, 0), paint=NIRON, taper=0.95, jitter=0.04)
    k.box((w * 0.94, d * 0.94, h), (0, 0, 0), paint=VGREY[1]); n = max(5, round(w / 0.42)); m = max(5, round(d / 0.46))
    for e in ((-1, 1) if back else (-1,)):
        for i in range(n): x = -w * 0.47 + w * 0.94 * (i + 0.5) / n; t = h + max(0, R * 0.92 * (1 - abs(x) / R)); k.box((w * 0.94 / n * 0.92, 0.14, t - 0.1), (x, e * d * 0.47, 0.1), rot=(0, 0, 0), paint=VGREY[(i * 2 + (e > 0)) % 3], jitter=0.015)
    [k.box((0.14, d * 0.94 / m * 0.92, h - 0.1), (e * w * 0.47, -d * 0.47 + d * 0.94 * (i + 0.5) / m, 0.1), paint=VGREY[(i * 2) % 3], jitter=0.015) for e in (-1, 1) for i in range(m)]
    for a in (-1, 1):
        for b in (-1, 1): k.box((0.7, 0.7, 0.75), (a * w * 0.5, b * d * 0.5, 0), paint=NIRON, taper=0.68); k.cyl(0.09, 0.07, 0.08, (a * w * 0.5, b * (d * 0.5 + 0.3), 0.36), rot=(90, 0, 0), n=6, paint=VOID); k.fin([(a * w * 0.52, b * d * 0.52, 0.5), (a * w * 0.47, b * d * 0.49, h * 0.55), (a * w * 0.56, b * d * 0.53, h + 0.35)], [0.42, 0.32, 0.42], [0.42, 0.32, 0.42], VBEAM)
    for e in (-1, 1): vend(k, (-w * 0.62, e * d * 0.53, h - 0.02), (w * 0.62, e * d * 0.53, h + 0.04), 0.15); vend(k, (e * w * 0.53, -d * 0.6, h * 0.5), (e * w * 0.53, d * 0.6, h * 0.52), 0.11)
    N = max(6, round(d / 0.42))
    for s in (-1, 1):
        for j, (q0, q1, up) in enumerate(((1.16, 0.6, 0.0), (0.78, 0.26, 0.1), (0.42, 0.0, 0.2))):
            for i in range(N):
                t0, t1 = i / N, (i + 0.9) / N; y0, y1 = -d * 0.58 + d * 1.16 * t0, -d * 0.58 + d * 1.16 * t1; q = q0 + 0.09 * ((i * 7 + j * 3) % 4 - 1.5) / 1.5; g = lambda e, t: zr(t) - (zr(t) - ze(t)) * e + up * 0.5; v = [(s * R * q, y0, g(q, t0)), (s * R * q, y1, g(q, t1)), (s * R * q1, y1, g(q1, t1)), (s * R * q1, y0, g(q1, t0))]; k.mesh(v + [(a, b, c + 0.11) for a, b, c in v], [[0, 1, 2, 3], [7, 6, 5, 4]] + [[u, (u + 1) % 4, 4 + (u + 1) % 4, 4 + u] for u in range(4)], VGREY[(i + j) % 3])
        H = 9; Hh = lambda i: (1.0, 0.86, 1.04, 0.8, 1.08, 0.84, 1.0, 0.78, 0.96, 1.06)[i % 10]; g = []
        for i in range(H + 1): t = 0.2 + 0.6 * i / H; y = -d * 0.58 + d * 1.16 * t; e1 = Hh(i + (3 if s > 0 else 0)) * 0.98; g.append([(s * R * e, y + (0.12 if e > 0.9 else 0) * math.sin(i * 2.0), zr(t) - (zr(t) - ze(t)) * e + 0.27 - (0.16 if e == e1 else 0)) for e in (0.0, e1 * 0.36, e1 * 0.7, e1)])
        v = [p for r in g for p in r]; M = len(v); L = 4
        for c in range(3): k.mesh(v + [(a, b, z - 0.1) for a, b, z in v], [[i * L + c, i * L + c + 1, i * L + c + L + 1, i * L + c + L] for i in range(H)] + [[M + i * L + c + L, M + i * L + c + L + 1, M + i * L + c + 1, M + i * L + c] for i in range(H)] + ([[M + i * L + 3, M + i * L + 3 + L, i * L + 3 + L, i * L + 3] for i in range(H)] if c == 2 else []) + [[M + c, M + c + 1, c + 1, c], [H * L + c, H * L + c + 1, M + H * L + c + 1, M + H * L + c]], hide[(0, 1, 2)[c]])
    vend(k, (0, -d * 0.62, zr(0) + 0.12), (0, d * 0.66, zr(1) + 0.16), 0.15); [k.tube([(s * R * 0.98, e * d * 0.6, ze(0) - 0.05), (0, e * d * 0.62, zr(0) + 0.1), (-s * R * 0.12, e * d * 0.62, zr(0) + 0.34)], [0.13, 0.13, 0.1], VBEAM, n=5) for s in (-1, 1) for e in (-1, 1)]
    if prow: dragonhead(k, -d * 0.58, zr(0) + 0.15, prow)
    F = -d * 0.5; z = h + R * 0.12; ww = w * 0.09
    k.prism([(-ww * 1.6, z - 0.1), (ww * 1.6, z - 0.1), (ww * 1.6, z + ww * 3.6), (0, z + ww * 5), (-ww * 1.6, z + ww * 3.6)], F - 0.12, F, VBEAM); k.prism([(-ww, z), (ww, z), (ww, z + ww * 3.2), (0, z + ww * 4.2), (-ww, z + ww * 3.2)], F - 0.16, F, glow); k.box((0.07, 0.08, ww * 4), (0, F - 0.17, z), paint=VBEAM)
    if door: D = min(1.75, h * 0.8); k.prism([(-0.72, 0.2), (0.72, 0.2), (0.78, D * 0.8), (0, D * 1.12), (-0.78, D * 0.8)], F - 0.2, F, VBEAM); k.prism([(-0.5, 0.2), (0.5, 0.2), (0.54, D * 0.72), (0, D * 0.95), (-0.54, D * 0.72)], F - 0.26, F, VOID); [k.fin([(s * 0.95, F - 0.45, 0), (s * 0.72, F - 0.42, D * 0.6), (s * 0.95, F - 0.5, D * 1.05), (s * 0.3, F - 0.55, D * 1.4)], [0.24, 0.2, 0.2, 0.1], [0.24, 0.2, 0.2, 0.1], VBEAM) for s in (-1, 1)]; [k.box((1.5, 0.3, 0.09), (0.05 * (i % 2), F - 0.5 - 0.34 * i, 0.12 - 0.04 * i), rot=(0, 0, 4 * (i % 3 - 1)), paint=VGREY[i % 3]) for i in range(3)]
    if side:
        for e in (-1, 1):
            for i in range(3): y = -d * 0.26 + d * 0.26 * i; k.cyl(0.3, 0.27, 0.1, (e * (w * 0.5 + 0.08), y, h * 0.66), rot=(0, 90 * e, 0), n=11, paint=BRONZE); k.cyl(0.21, 0.19, 0.06, (e * (w * 0.5 + 0.16), y, h * 0.66), rot=(0, 90 * e, 0), n=11, paint=VBEAM); k.ball(0.11, (e * (w * 0.5 + 0.2), y, h * 0.66), paint=BRONZE, sub=1)
        chainlamp(k, w * 0.36, F - 0.3, h * 0.62, glow); k.tube([(w * 0.36, F, h * 0.62 + 0.8), (w * 0.36, F - 0.4, h * 0.62 + 0.8)], 0.05, IRON, n=4)
    if snow: k.snowcap([(-R * 0.5, -d * 0.3, h + R * 0.72, w * 0.13), (R * 0.72, d * 0.36, h + R * 0.52, w * 0.15), (R * 0.4, -d * 0.44, h + R * 0.8, w * 0.1), (-w * 0.5, d * 0.5, 0.75, 0.4)], 0.3)
def wing(k, x, y, turn, *a, **q): m = k.mark(); vlodge(k, *a, **q); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
def vwatch(k, hide, glow, snow=False, h=5.2):
    """Their watchtower: a tall waist of grey boards between four beams that splay at foot and head, two rows of great crossed logs out past it, a hide over the loft."""
    k.box((2.7, 2.7, 0.35), (0, 0, 0), paint=NIRON, jitter=0.03); w = lambda z: 1.05 + 0.3 * (2 * z / h - 0.9) ** 2
    for j in range(4):
        q = k.mark()
        for i in range(5): a, b = -0.9 + 0.36 * i, -0.9 + 0.36 * (i + 0.93); v = [(x * w(z) / 0.98, -w(z) * 0.9 - 0.03 * (i % 2), z) for z in (0.1, h * 0.5, h) for x in (a, b)]; v += [(x * 0.96, y + 0.12, z) for x, y, z in v]; k.mesh(v, [[0, 1, 3, 2], [2, 3, 5, 4], [7, 6, 8, 9], [9, 8, 10, 11]] + [[0, 2, 8, 6], [2, 4, 10, 8], [3, 1, 7, 9], [5, 3, 9, 11]], VGREY[(i + j) % 3])
        k.group(q, rot=(0, 0, 90 * j)); c, s = math.cos(math.pi / 4 + j * math.pi / 2), math.sin(math.pi / 4 + j * math.pi / 2); k.fin([(c * 2.1, s * 2.1, 0.4), (c * 1.62, s * 1.62, h * 0.24), (c * 1.42, s * 1.42, h * 0.5), (c * 1.85, s * 1.85, h * 1.02)], [0.5, 0.4, 0.34, 0.4], [0.5, 0.4, 0.34, 0.4], VBEAM, side=(-s, c, 0)); k.box((0.95, 0.95, 0.7), (c * 2.05, s * 2.05, 0), rot=(0, 0, math.degrees(math.atan2(s, c))), paint=NIRON, taper=0.68)
    k.box((2.2, 2.2, 0.14), (0, 0, h - 0.1), paint=VGREY[0])
    for z, L in ((h * 0.56, 1.75), (h * 0.78, 2.45)): [vend(k, (-L, e * 1.35, z + 0.03 * e), (L, e * 1.35, z + 0.1), 0.17) for e in (-1, 1)]; [vend(k, (e * 1.35, -L * 0.86, z + 0.28), (e * 1.35, L * 0.86, z + 0.24), 0.15) for e in (-1, 1)]
    [k.box((0.4, 4.0, 0.1), (-1.9 + 0.42 * i, 0, h * 0.84), rot=(0, 0, 3 * (i % 3 - 1)), paint=VGREY[i % 3]) for i in range(10) if i in (0, 1, 8, 9)]; [k.box((4.4, 0.4, 0.1), (0, e * 1.6, h * 0.84 + 0.05), rot=(0, 0, 2), paint=VGREY[1]) for e in (-1, 1)]
    q = k.mark(); vlodge(k, 2.6, 2.5, 0.75, hide, glow, snow, 0.8, False, False, foot=False); k.group(q, loc=(0, 0, h - 0.1))
    F = -1.12; k.box((0.62, 0.14, 1.25), (0, F - 0.05, h * 0.2), paint=VBEAM); k.box((0.42, 0.16, 1.05), (0, F - 0.08, h * 0.2 + 0.1), paint=glow); k.box((0.06, 0.2, 1.1), (0, F - 0.1, h * 0.2 + 0.08), paint=VBEAM); k.box((0.44, 0.2, 0.06), (0, F - 0.1, h * 0.2 + 0.6), paint=VBEAM); chainlamp(k, 1.9, -1.35, h * 0.42, glow)
for tag, glow, snow in (('', VWIN, False), ('s', VBLUE, True)):
    add('vrhall' + tag, lambda k, g=glow, s=snow: (wing(k, 0.9, 0.5, 0, 4.0, 5.2, 2.3, VHIDE, g, s, 1.05), wing(k, -2.5, 0.9, -90, 2.8, 2.9, 1.7, VHIDE, g, s, 0.8, False)))
    add('vrhouse' + tag, lambda k, g=glow, s=snow: (wing(k, 0, 0.3, 0, 3.3, 3.7, 1.9, VHIDE, g, s, 0.95), k.barrel(-2.3, -1.6, 0.3)))
    add('vrhut' + tag, lambda k, g=glow, s=snow: (wing(k, 0, 0.2, 0, 3.1, 2.7, 1.6, VHIDE, g, s, 0), k.logs(2.4, 0.4, 3, 1.4, 0.18, 84)))
    add('vrlong' + tag, lambda k, g=glow, s=snow: (wing(k, 0, 0.6, 0, 4.8, 7.0, 2.8, VHIDE, g, s, 1.3), wing(k, -3.2, 1.4, -90, 2.9, 2.6, 1.8, VHIDE, g, s, 0.8, False), wing(k, 3.2, 1.4, 90, 2.9, 2.6, 1.8, VHIDE, g, s, 0.8, False)))
    add('vrtower' + tag, lambda k, g=glow, s=snow: vwatch(k, VHIDE, g, s))
def icetower(k, h=4.2, twin=False):
    """Jotunheim's: a great barrel of riveted iron plates swollen toward the head, a jagged grin of fire in its brow, painted eyes on its flanks,
    a black scaled hide with a torn fringe over a spined ridge, chains to the ground, a dragon thrust from it."""
    n = 16; k.lathe([(1.9, 0), (1.55, 0.5), (1.5, 0.9)], (0, 0, 0), n, NIRON); [k.fin([(c * 1.7, s * 1.7, 0.5), (c * 2.35, s * 2.35, 0.72), (c * 2.7, s * 2.7, 0.62)], [0.62, 0.5, 0.04], [0.16, 0.14, 0.04], ICEW, side=(-s, c, 0)) for c, s in ring(12, 1)]
    B = [(1.5, 0.9), (1.75, 1.7), (1.95, 2.7), (1.9, h)]
    for (r0, z0), (r1, z1) in zip(B, B[1:]): k.lathe([(r0, z0), ((r0 + r1) / 2 * 1.02, (z0 + z1) / 2), (r1, z1)], (0, 0, 0), n, ICEW); k.lathe([(r1 * 1.0, z1 - 0.1), (r1 * 1.07, z1 - 0.02), (r1 * 1.0, z1 + 0.1)], (0, 0, 0), n, NIRON); [k.ball(0.075, (c * (r0 * 0.4 + r1 * 0.6) * 1.02, s * (r0 * 0.4 + r1 * 0.6) * 1.02, z0 * 0.4 + z1 * 0.6), paint=NIRON, sub=1) for c, s in ring(8, 1)]
    F = -1.98; k.box((1.5, 0.3, 0.62), (0, F + 0.05, 2.75), paint=NIRON); k.prism([(-0.62, 3.2), (-0.62, 2.95), (-0.42, 2.84), (-0.24, 2.98), (-0.06, 2.84), (0.12, 2.98), (0.3, 2.84), (0.48, 2.98), (0.62, 2.9), (0.62, 3.2)], F - 0.16, F, FIRE); 
    for s in (-1, 1): [k.cyl(q, q * 0.96, 0.1, (s * (1.9 + 0.05 * i), -0.2, 3.1), rot=(0, 90 * s, 0), n=14, paint=p) for i, (q, p) in enumerate(((0.62, NIRON), (0.5, PALHIDE_), (0.26, CRIMG)))]; [k.tube([(s * 2.35, e * 1.5, h + 0.2), (s * 2.7, e * 1.9, 1.6), (s * 2.5, e * 1.8, 0.05)], 0.06, IRON, n=4) for e in (-1, 1)]
    k.prism([(-0.6, 0.1), (0.6, 0.1), (0.6, 1.3), (0, 1.8), (-0.6, 1.3)], -1.95, -1.3, NIRON); k.prism([(-0.42, 0.1), (0.42, 0.1), (0.42, 1.2), (0, 1.55), (-0.42, 1.2)], -2.02, -1.3, VOID); k.box((1.1, 0.6, 0.16), (0, -2.2, 0), paint=NIRON)
    q = k.mark(); vlodge(k, 3.7, 3.9, 0.35, ICEROOF, VBLUE, True, 1.0, False, False, foot=False); k.group(q, loc=(0, 0, h)); zt = h + 0.35 + 3.7 * 0.56 + 0.3
    [k.fin([(0, y, zt), (0, y + 0.18, zt + 0.6)], [0.44, 0.04], [0.12, 0.03], VBEAM, side=(0, 1, 0)) for y in (-1.3, -0.7, -0.1, 0.5, 1.1, 1.7)]
    for s in (-1, 1): [k.fin([(s * 2.05, -1.35 + 0.34 * i, h + 0.45), (s * 2.2, -1.35 + 0.34 * i, h - 0.35 - 0.28 * (i % 3))], [0.36, 0.06], [0.07, 0.03], ICEROOF[i % 2], side=(0, 1, 0)) for i in range(9)]
    if twin: q = k.mark(); vwatch(k, ICEROOF, VBLUE, True, 3.2); k.group(q, scale=0.62); k.group(q, loc=(2.9, 1.4, 0))
PALHIDE_ = P('#a89a80', '#c8bc9e', 0.6, 0.35)
add('icetower', icetower); add('icetower2', lambda k: icetower(k, 4.2, True))
def icehall(k):
    """Jotunheim's own hall: three black-hided gables stepped one over another, iron spires between, every ridge a dragon."""
    wing(k, 0, 1.0, 0, 5.0, 6.0, 3.4, ICEROOF, VBLUE, snow=True, prow=1.4); [wing(k, s * 3.9, 1.2, 0, 3.1, 4.2, 2.1, ICEROOF, VBLUE, snow=True, prow=0.9, door=False) for s in (-1, 1)]; [k.lathe([(0.6, 0), (0.42, 0.4), (0.36, 4.2), (0.52, 4.5), (0.02, 5.8)], (s * 2.6, -1.9, 0), 6, NIRON) for s in (-1, 1)]; k.steps(-2.6, 2, 2.2)
add('icehall', icehall)

# ---- the draenei's fallen town, the Broken ----
BST = Stone('#6e5c3c', '#5e4e32', '#7e6a46', '#8c784e', '#4c4028', '#30281a')
def podruin(k):
    """A pod come down whole and split: tall plates of ochre hull leaning on each other, teal crystal grown through the breaks."""
    k.ball(1.5, (0, 0.2, 0.2), scale=(1.2, 1.05, 0.7), paint=HIDEHULL[1], sub=2, jitter=0.08)
    for i, (a, h, w, l) in enumerate(((250, 3.6, 1.5, 0.35), (320, 2.6, 1.4, 0.6), (30, 3.9, 1.6, 0.2), (100, 2.4, 1.5, 0.7), (170, 3.2, 1.5, 0.4))):
        t = math.radians(a); c, s = math.cos(t), math.sin(t); f = lambda q, z: (c * q, s * q + 0.2, z); k.fin([f(1.9, -0.2), f(2.0, h * 0.34), f(1.45, h * 0.7), f(0.7 + l * 0.5, h)], [w, w * 1.15, w * 0.8, 0.2], [0.34, 0.34, 0.28, 0.12], HIDEHULL[i % 3], side=(-s, c, 0)); [k.tube([f(q, z) for q, z in ((2.12, 0), (2.2, h * 0.34), (1.62, h * 0.7), (0.8, h * 0.98))], [0.12, 0.12, 0.1, 0.05], HIDELIP, n=5)]
    for x, y, z, d, L in ((0.3, -0.2, 1.4, (0.3, -0.2, 1), 1.9), (-0.4, 0.4, 1.4, (-0.5, 0.2, 1), 1.5), (1.4, -1.2, 0.5, (0.8, -0.6, 0.7), 1.0), (-1.5, -1.0, 0.4, (-0.7, -0.6, 0.6), 0.9)): k.crystal((x, y, z), d, L, 0.26)
    k.prism([(-0.55, 0), (0.55, 0), (0.6, 0.9), (0, 1.5), (-0.6, 0.9)], -1.75, -0.8, VOID); [k.box((0.7, 0.5, 0.4), (x, y, -0.05), rot=(9, 6, t), paint=k.st.tones[1], jitter=0.05) for x, y, t in ((2.2, -1.6, 30), (-2.4, -0.9, 70))]
add('drpod', podruin, BST); add('drhut', lambda k: k.egghut(0, 0, 2.3, 0, 3), BST)
def drwing(k, big):
    """One of the ruined halls: a broken dome of ribs on a drum of carved wall, its near side fallen."""
    r = 3.6 if big else 3.0; st = k.st; k.drum(r, r * 0.96, 0, 2.2, 3, n=16, arc=(-50, 230)); k.ring(r * 1.02, 2.1, 0.0001, n=16)
    for a in (-40, 5, 50, 90, 130, 175, 215): t = math.radians(a); c, s = math.cos(t), math.sin(t); q = 1 if a not in (5, 130) else 0.6; k.fin([(c * r * 1.1, s * r * 1.1, 0), (c * r * 1.12, s * r * 1.12, 2.2)] + ([(c * r * 0.8, s * r * 0.8, 4.2), (c * r * 0.3, s * r * 0.3, 5.2)] if q == 1 else [(c * r * 1.0, s * r * 1.0, 3.2)]), [0.6, 0.6, 0.5, 0.2][:4 if q == 1 else 3], [0.5, 0.46, 0.34, 0.16][:4 if q == 1 else 3], st.trim, side=(-s, c, 0))
    for a0, a1 in ((50, 90), (90, 130), (175, 215)):
        v = []; 
        for t in (a0, (a0 + a1) / 2, a1): u = math.radians(t); v += [(math.cos(u) * r * q, math.sin(u) * r * q, z) for q, z in ((1.0, 2.2), (0.95, 3.2), (0.74, 4.2), (0.3, 5.0))]
        k.mesh(v + [(x * 0.94, y * 0.94, z - 0.08) for x, y, z in v], [[i * 4 + j, i * 4 + j + 1, i * 4 + j + 5, i * 4 + j + 4] for i in range(2) for j in range(3)] + [[12 + i * 4 + j + 4, 12 + i * 4 + j + 5, 12 + i * 4 + j + 1, 12 + i * 4 + j] for i in range(2) for j in range(3)], HIDEHULL[1])
    k.disc(r * 0.95, (0, 0, 0.08), n=16, paint=st.tones[1]); [k.crystal((x, y, z), d, 1.6, 0.26) for x, y, z, d in ((-1.2, 1.4, 0, (-0.3, 0.1, 1)), (1.6, 1.0, 0, (0.4, 0, 1)), (0.2, 0.4, 0.1, (0.1, -0.2, 1)))]; [k.box((s, s * 0.7, s * 0.6), (x, y, 0), rot=(12, 8, t), paint=st.tones[0], jitter=0.05) for x, y, s, t in ((-1.5, -2.6, 0.9, 20), (1.9, -2.3, 0.8, 70), (0.3, -3.6, 0.6, 40))]
add('drruin', lambda k: drwing(k, True), BST)
def brokentower(k):
    """The Broken's great house: a wide drum of hides and roots on crooked legs, three curled cones of a roof, lamps hung from their tips, a long slatted ramp."""
    for a in range(9): t = a / 9 * math.tau + 0.17; c, s = math.cos(t), math.sin(t); k.tube([(c * 3.4, s * 3.4, 0), (c * 2.7, s * 2.7, 1.2), (c * 2.8, s * 2.8, 3.0)], [0.3, 0.2, 0.14], TIMBER, n=6)
    fr = lambda i, a, z: (a * (1 + 0.05 * math.sin(i * 2.3)), z - (0.22 * (i % 2) if z < 1.0 else 0)); k.cyl(2.9, 2.9, 0.24, (0, 0, 0.85), n=14, paint=OLDWOOD); k.lathe([(2.7, 0.95), (2.6, 2.0), (2.75, 3.0)], (0, 0, 0), 20, HIDER, wob=fr); [k.ring(2.72, z, 0.12, n=18, paint=LASH) for z in (1.4, 2.5)]
    for z, r, h, sgn in ((2.9, 3.5, 1.5, 1), (4.0, 2.4, 1.5, -1)): k.lathe([(r, z - 0.2), (r * 0.8, z + h * 0.35), (r * 0.5, z + h * 0.8), (r * 0.42, z + h)], (0, 0, 0), 20, HIDER if sgn > 0 else P('#5a2a20', '#743828', 0.6, 0.35), wob=lambda i, a, w, z=z: (a * (1.05 if i % 2 else 0.95), w - (0.35 * (i % 2) if w < z else 0)))
    k.tube(spline([(0, 0, 5.0), (0.05, 0, 6.2), (0.5, -0.1, 7.2), (1.4, -0.2, 7.4), (1.9, -0.3, 6.7)], 3), [1.2, 0.8, 0.5, 0.25, 0.03], HIDER, n=10); k.tube([(1.85, -0.3, 6.7), (1.85, -0.3, 6.2)], 0.04, LASH, n=4); k.ball(0.2, (1.85, -0.3, 6.05), paint=PURPLE, sub=1)
    k.prism([(-0.7, 0.95), (0.7, 0.95), (0.66, 2.1), (0, 2.7), (-0.66, 2.1)], -2.95, -1.8, VOID); [k.tube([(s * 0.85, -2.6, 2.9), (s * 0.95, -3.2, 1.6), (s * 1.05, -4.2, 0.2)], [0.14, 0.2, 0.26], TIMBER, n=7) for s in (-1, 1)]; [k.box((1.5, 0.26, 0.1), (0, -2.95 - 0.28 * i, 0.9 - 0.13 * i), rot=(22, k.r.uniform(-3, 3), 0), paint=OLDWOOD) for i in range(7)]
    k.pots([(2.6, -2.8, 0.34), (3.1, -2.4, 0.26)]); [k.spike((x, y, 0), (d, 0, 1), 1.7, 0.2, TUSK) for x, y, d in ((-2.6, -2.9, -0.2), (-3.2, -2.3, -0.3))]
add('brtower', brokentower)

# ---- the Alliance's farms and the Scarlets' white halls ----
def silo(k, tiles):
    """The farm's grain silo: a tall drum of upright boards hooped in iron on a stone foot, a hopper of a cap, a hatch at the top of its ladder."""
    st = k.st; k.drum(1.75, 1.7, 0, 0.7, 2, n=14, paints=[st.foot, st.tones[0]]); n = 16
    for i in range(n): a = (i + 0.5) / n * math.tau; k.box((0.62, 0.16, 5.0), (math.cos(a) * 1.5, math.sin(a) * 1.5, 0.65), rot=(0, 0, math.degrees(a) + 90), paint=OLDWOOD if i % 3 else TIMBER)
    k.cyl(1.4, 1.4, 5.0, (0, 0, 0.6), n=14, paint=TIMBER_D); [k.ring(1.66, z, 0.16, n=18, paint=IRON) for z in (1.3, 2.7, 4.1, 5.4)]; k.hip(3.6, 3.6, 5.6, 1.5, tiles, rows=4, over=0.3, n=8, curve=0.12); k.box((0.6, 0.6, 0.45), (0, 0, 6.95), paint=TIMBER); k.hip(0.8, 0.8, 7.35, 0.5, tiles, rows=2, over=0.15)
    k.box((0.75, 0.2, 0.8), (0, -1.6, 4.4), paint=VOID); [k.box((0.12, 0.26, 0.95), (s * 0.42, -1.62, 4.35), paint=TIMBER_D) for s in (-1, 1)]; [k.tube([(s * 0.26, -2.1, 0), (s * 0.26, -1.72, 4.4)], 0.05, TIMBER, n=4) for s in (-1, 1)]; [k.box((0.55, 0.07, 0.07), (0, -2.08 + 0.036 * i, 0.4 + 0.41 * i), paint=TIMBER) for i in range(10)]
    k.box((0.8, 0.12, 1.2), (1.0, -1.42, 0.1), rot=(0, 0, 35), paint=TIMBER_D); sacks(k, ((-1.6, -1.6, 0.34), (-2.0, -1.1, 0.3), (-1.75, -1.4, 0.24)))
def greenhouse(k, tiles, wood=TIMBER):
    """The glasshouse: a low stone sill, tall leaded panes in a green-painted frame, a glass gable, beds of cabbages showing through."""
    W, D, H = 3.8, 2.6, 1.5; y = 0.2; F = y - D / 2; k.house(W, D, 0, 0.6, 2, at=(0, y), nw=5, nd=3); k.box((W - 0.2, D - 0.2, 0.3), (0, y, 0.35), paint=EARTH); [k.ball(0.2, (-1.4 + 0.56 * i, y + s * 0.6, 0.78), paint=BUSH, sub=1, jitter=0.04) for i in range(6) for s in (-1, 1)]
    n = 6
    for s in (-1, 1): k.box((W - 0.1, 0.06, H), (0, y + s * D / 2, 0.6), paint=GLASSG); [k.box((0.12, 0.16, H), (-W / 2 + W * i / n, y + s * D / 2, 0.6), paint=wood) for i in range(n + 1)]; [k.box((W + 0.1, 0.17, 0.12), (0, y + s * D / 2, z), paint=wood) for z in (0.6, 1.35, 0.6 + H)]
    for s in (-1, 1): k.box((0.06, D - 0.1, H), (s * W / 2, y, 0.6), paint=GLASSG); [k.box((0.16, 0.12, H), (s * W / 2, y - D / 2 + D * i / 4, 0.6), paint=wood) for i in range(5)]; k.fin([(s * W / 2, y - D / 2, 0.62 + H), (s * W / 2, y, 0.62 + H)], [0.1, 0.1], [0.1, 0.1], wood)
    z = 0.6 + H; R = 1.15; T = math.degrees(math.atan2(R, D / 2)); L = math.hypot(R, D / 2) + 0.25
    for s in (-1, 1): k.box((W + 0.2, L, 0.06), (0, y + s * (D / 4 + 0.05), z + R / 2 - 0.02), rot=(-s * T, 0, 0), paint=GLASSG); [k.box((0.12, L, 0.13), (-W / 2 + W * i / n, y + s * (D / 4 + 0.05), z + R / 2 - 0.02), rot=(-s * T, 0, 0), paint=wood) for i in range(n + 1)]; k.box((W + 0.2, 0.1, 0.12), (0, y + s * D / 4, z + R / 2), paint=wood)
    [k.prism([(-0, 0)] and [(-D / 2, z), (D / 2, z), (0, z + R)], 0, 0.05, GLASSG) for _ in ()]; k.box((W + 0.3, 0.2, 0.18), (0, y, z + R - 0.02), paint=wood); k.box((0.9, 0.14, 1.7), (0, F - 0.06, 0), paint=wood); k.box((0.7, 0.16, 1.0), (0, F - 0.08, 0.55), paint=GLASSG); k.box((0.08, 0.2, 1.0), (0, F - 0.1, 0.55), paint=wood); k.barrel(1.6, F - 0.5, 0.28); k.pots([(-1.5, F - 0.4, 0.26), (-1.0, F - 0.5, 0.2)])
GLASSG = P('#5c7a68', '#8cac94', 0.75, 0.3)
def barn(k, tiles, wood): m = k.mark(); k.barn(tiles=tiles, wood=wood); k.group(m, scale=0.92)
add('silo', lambda k: silo(k, HT.ELW.roof), GREY); add('silod', lambda k: silo(k, HT.DUSK.roof), HT.DUSK.stone); add('greenhouse', lambda k: greenhouse(k, HT.ELW.roof), GREY)
add('barn', lambda k: barn(k, HT.ELW.roof, OLDWOOD), GREY); add('barnd', lambda k: barn(k, HT.DUSK.roof, HT.GREYPLANK), HT.DUSK.stone)
def redhall(k, chapel=False):
    """The Scarlets' chapel: white walls, long red windows in pointed frames, a red tiled nave, a square bell-tower under its own steep cap."""
    st = k.st; T = HT.RED.roof; y = 1.0; k.house(4.0, 5.0, 0, 2.6, 4, at=(0, y), nw=5, nd=6); m = k.mark(); k.pitched(2.0, 2.65, 2.0, y - 2.6, y + 2.7, T, rows=7, over=0.4, ends=PLASTER)
    lancet = lambda x, yy, z, w, h, s=None: (k.prism([(x - w * 0.8, z - 0.1), (x + w * 0.8, z - 0.1), (x + w * 0.8, z + h * 0.65), (x, z + h * 1.2), (x - w * 0.8, z + h * 0.65)], yy - 0.06, yy + 0.2, st.trim), k.prism([(x - w * 0.5, z), (x + w * 0.5, z), (x + w * 0.5, z + h * 0.6), (x, z + h), (x - w * 0.5, z + h * 0.6)], yy - 0.14, yy, CRIMG))
    for s in (-1, 1): [k.box((0.36, 0.5, 2.2), (s * 2.1, y - 1.9 + 1.4 * i, 0), paint=st.trim, taper=0.7) for i in range(4)]; q = k.mark(); [lancet(-1.2 + 1.4 * i, 0, 0.9, 0.5, 1.3) for i in range(3)]; k.group(q, rot=(0, 0, 90 * s)); k.group(q, loc=(s * 2.02, y, 0))
    m = k.mark(); k.house(1.9, 1.9, 0, 4.6, 7, at=(0, 0), nw=3, nd=3); k.box((2.2, 2.2, 0.24), (0, 0, 4.5), paint=st.trim); [k.box((0.28, 0.28, 1.1), (a * 0.8, b * 0.8, 4.7), paint=PLASTER) for a in (-1, 1) for b in (-1, 1)]; k.lathe([(0.42, 0), (0.3, 0.25), (0.2, 0.55), (0.05, 0.62)], (0, 0, 4.95), 10, GOLD); k.hip(2.2, 2.2, 5.75, 2.4, T, rows=5, over=0.3, curve=0.2); k.cyl(0.07, 0.03, 0.8, (0, 0, 8.1), n=5, paint=GOLD); lancet(0, -0.98, 2.7, 0.5, 1.2); k.prism([(-0.62, 0), (0.62, 0), (0.62, 1.2), (0, 1.9), (-0.62, 1.2)], -1.1, -0.8, st.trim); k.prism([(-0.45, 0), (0.45, 0), (0.45, 1.1), (0, 1.65), (-0.45, 1.1)], -1.18, -0.8, TIMBER_D); k.group(m, loc=(0, y - 3.0, 0))
    k.steps(y - 4.0, 2, 1.7); RB = P('#9c1c1c', '#b82c26', 0.8, 0.15); [k.banner(s * 1.45, y - 2.7, 2.5, RB, 0.7) for s in (-1, 1)]
WHITEW = Stone('#8c877e', '#807b72', '#98938a', '#a29c92', '#6c6860', '#4c4944')
add('redchapel', redhall, WHITEW)
def redabbey(k):
    """The Scarlets' abbey: a wide white eight-sided hall under a red pyramid, gabled wings to either side, a tall lantern over the crossing."""
    st = k.st; T = HT.RED.roof; k.drum(2.8, 2.7, 0, 3.0, 4, n=8, at=(0, 0.8), proud=0.05); k.ring(2.95, 2.95, 0.24, (0, 0.8), n=8); k.hip(5.8, 5.8, 3.1, 2.1, T, at=(0, 0.8), rows=6, over=0.3, n=8, curve=0.12); k.drum(1.0, 1.0, 4.4, 5.6, 2, n=8, at=(0, 0.8), proud=0.04); [k.box((0.36, 0.12, 0.7), (math.cos(a) * 1.0, 0.8 + math.sin(a) * 1.0, 4.7), rot=(0, 0, math.degrees(a) + 90), paint=CRIMG) for a in (i / 4 * math.tau - math.pi / 2 for i in range(4))]; k.hip(2.4, 2.4, 5.6, 1.8, T, at=(0, 0.8), rows=4, over=0.25, n=8, curve=0.2); k.cyl(0.07, 0.03, 0.8, (0, 0.8, 7.3), n=5, paint=GOLD)
    for s in (-1, 1): m = k.mark(); k.house(2.4, 3.0, 0, 2.3, 3, at=(0, 0), nw=3, nd=4); k.pitched(1.2, 2.35, 1.3, -1.6, 1.6, T, rows=4, over=0.3, ends=PLASTER); k.prism([(-0.5, 0.6), (0.5, 0.6), (0.5, 1.5), (0, 2.1), (-0.5, 1.5)], -1.62, -1.4, st.trim); k.prism([(-0.34, 0.7), (0.34, 0.7), (0.34, 1.45), (0, 1.9), (-0.34, 1.45)], -1.7, -1.4, CRIMG); [k.box((0.4, 0.4, 2.6), (a * 1.25, -1.5, 0), paint=st.trim, taper=0.8) for a in (-1, 1)]; k.group(m, rot=(0, 0, s * 22)); k.group(m, loc=(s * 3.3, 0.4, 0))
    m = k.mark(); k.box((2.2, 1.0, 2.6), (0, 0, 0), paint=st.tones[1]); k.pitched(1.1, 2.6, 1.1, -0.6, 0.8, T, rows=4, over=0.25, ends=PLASTER); k.prism([(-0.78, 0), (0.78, 0), (0.78, 1.4), (0, 2.2), (-0.78, 1.4)], -0.62, -0.3, st.trim); k.prism([(-0.58, 0), (0.58, 0), (0.58, 1.3), (0, 1.95), (-0.58, 1.3)], -0.7, -0.3, TIMBER_D); k.group(m, loc=(0, -2.2, 0)); k.steps(-2.8, 3, 1.9); RB = P('#9c1c1c', '#b82c26', 0.8, 0.15); [k.banner(s * 1.4, -2.4, 2.7, RB, 0.7) for s in (-1, 1)]
add('redabbey', redabbey, WHITEW)
ALL['redbarracks'] = lambda: HT.foothold('lm_vh_redbarracks', WHITEW, HT.HRED, TIMBER, 1290, P('#7a2018', '#983024', 0.85, 0.2), False)
ALL['redmill'] = lambda: rename(HT.lumbermill('vh', HT.RED, 1291), 'lm_vh_redmill'); ALL['redsmith'] = lambda: rename(HT.smithy('vh', HT.RED, 1292), 'lm_vh_redsmith'); ALL['dmill'] = lambda: rename(HT.lumbermill('vh', HT.DUSK, 1293), 'lm_vh_dmill')
def rename(k, n): k.name = n; return k
def magetower_(name, roof, st):
    def go(): from lm_human import magetower; k = magetower(name, roof, st); m = 0; k.group(m, scale=0.62); return k
    return go
ALL['magetowerd'] = magetower_('lm_vh_magetowerd', HT.DUSK.roof, HT.DUSK.stone); ALL['magetowerr'] = magetower_('lm_vh_magetowerr', HT.RED.roof, WHITEW)
def curtainkeep(k, broken=False):
    """A tower of the old keep's curtain: square stone, battlements on corbels, arrow slits, a leaning buttress at each corner."""
    k.house(3.2, 3.2, 0, 5.2, 7, nw=4, nd=4); [k.box((0.7, 0.7, 3.4), (a * 1.6, b * 1.6, 0), paint=k.st.trim, taper=0.7) for a in (-1, 1) for b in (-1, 1)]; k.box((3.7, 3.7, 0.4), (0, 0, 5.1), paint=k.st.trim); [k.box((0.62, 0.5, 0.8), (x, s * 1.6, 5.5), paint=k.st.tones[i % 3]) for i, x in enumerate((-1.5, -0.5, 0.5, 1.5)) for s in (-1, 1)]; [k.box((0.5, 0.62, 0.8), (s * 1.6, y, 5.5), paint=k.st.tones[i % 3]) for i, y in enumerate((-0.5, 0.5)) for s in (-1, 1)]; [k.box((0.2, 0.2, 0.9), (x, -1.62, z), paint=VOID) for x, z in ((-0.8, 3.4), (0.8, 3.4), (0, 2.4))]; k.round_door(-1.5, 0.9, 1.6)
add('keeptower', curtainkeep, HT.DUSK.stone)

# ---- the gaols, the Venture Company ----
add('gaol', lambda k: longhouse(k)); add('gaol2', lambda k: longhouse(k, 5.0, 2.8, 1.45, -1)); add('gaoltower', lambda k: guardtower(k, 5.6)); add('gaolhq', prisonhq); add('gaolpit', lambda k: oubliette(k, 1.7, True))
REDPR = Roof('#94402e', '#7e3424', '#5a261a')
def redgaol(k):
    global PRISONR; old = lm_skipped.PRISONR; lm_skipped.PRISONR = REDPR; prisonhq(k); lm_skipped.PRISONR = old
def redlong(k): old = lm_skipped.PRISONR; lm_skipped.PRISONR = REDPR; longhouse(k, broken=-1); lm_skipped.PRISONR = old
add('redgaolhq', redgaol); add('redgaol', redlong)
def logger(k):
    """The Venture Company's log machine: a riveted boiler on a sledge of beams, a jib and grab over it, saw at its flank, logs fed up a chute."""
    [k.box((0.4, 5.0, 0.4), (s * 1.3, 0, 0), paint=TIMBER_D) for s in (-1, 1)]; [k.box((3.2, 0.36, 0.3), (0, y, 0.35), paint=TIMBER) for y in (-2.0, -0.7, 0.7, 2.0)]; k.cyl(1.05, 1.05, 3.0, (0, 2.0, 1.75), rot=(90, 0, 0), n=14, paint=RUST); [k.cyl(1.13, 1.13, 0.2, (0, y, 1.75), rot=(90, 0, 0), n=14, paint=IRON) for y in (2.0, 0.8, -0.4, -0.85)]; k.cyl(0.55, 0.55, 0.12, (0, -1.02, 1.75), rot=(90, 0, 0), n=10, paint=FIRE); [k.box((0.08, 0.16, 1.1), (x, -1.1, 1.2), paint=IRON) for x in (-0.3, 0, 0.3)]
    [k.lathe([(0.34, 0), (0.26, 0.2), (0.24, h), (0.38, h + 0.2), (0.3, h + 0.4)], (x, y, 2.6), 9, IRON) for x, y, h in ((-0.4, 1.4, 1.7), (0.45, 1.5, 1.2))]; k.box((1.3, 1.2, 1.6), (0, -1.9, 0.6), paint=TIMBER); k.box((1.6, 1.5, 0.14), (0, -1.9, 2.75), rot=(6, 0, 0), paint=RUST); [k.tube([(a * 0.6, -1.9 + b * 0.55, 2.1), (a * 0.7, -1.9 + b * 0.62, 2.8)], 0.06, IRON, n=4) for a in (-1, 1) for b in (-1, 1)]
    k.tube([(1.0, 0.2, 2.0), (2.0, -0.8, 5.2), (3.4, -2.0, 5.4)], [0.2, 0.17, 0.12], RUST, n=5); k.tube([(1.0, 1.2, 2.4), (2.0, -0.8, 5.2)], 0.07, IRON, n=4); k.tube([(3.4, -2.0, 5.4), (3.4, -2.0, 3.4)], 0.04, IRON, n=4); [k.tube([(3.4, -2.0, 3.5), (3.4 + s * 0.5, -2.0, 3.1), (3.4 + s * 0.3, -2.0, 2.6)], [0.09, 0.08, 0.03], IRON, n=4) for s in (-1, 1)]; k.tube([(3.4, -2.9, 2.7), (3.4, -1.1, 2.7)], 0.3, TIMBER, n=9)
    k.cyl(1.0, 1.0, 0.07, (-1.75, -0.4, 1.3), rot=(0, 90, 0), n=20, paint=P('#7c8288', '#a4aab0')); [k.box((0.1, 0.22, 0.18), (-1.72, -0.4 + math.cos(a) * 1.03, 1.22 + math.sin(a) * 1.03), paint=IRON) for a in (i / 16 * math.tau for i in range(16))]; k.box((0.7, 3.4, 0.16), (-2.2, 0.2, 0.62), paint=OLDWOOD); k.logs(-3.3, 1.0, 3, 2.6, 0.28, 90); k.tube([(-2.2, -1.2, 1.0), (-2.2, 1.6, 1.0)], 0.28, TIMBER, n=9)
RUST = P('#6c4430', '#8a5c40', 0.65, 0.4, '#54362a'); add('logger', logger)
def submarine(k):
    """The company's submarine: a fat riveted hull half out of the water, portholes, a conning tower with its glass, a screw at its tail."""
    k.lathe([(0.02, -3.4), (0.9, -2.9), (1.35, -1.6), (1.45, 0), (1.3, 1.6), (0.8, 2.8), (0.3, 3.4)], (0, 0, 0), 14, RUST); m = 0; k.group(m, rot=(90, 0, 0)); k.group(m, loc=(0, 0, 0.9))
    for y in (-2.0, -0.8, 0.8, 2.0): q = k.mark(); k.ring(1.46 - 0.09 * abs(y), 0, 0.14, n=16, paint=IRON); k.group(q, rot=(90, 0, 0)); k.group(q, loc=(0, y, 0.9))
    k.lathe([(0.75, 0), (0.66, 0.9), (0.72, 1.0), (0.4, 1.3)], (0, 0.3, 2.1), 12, IRON); k.lathe([(0.7, 2.55), (0.72, 2.8)], (0, 0.3, 0), 12, HT.GLASSW); k.tube([(0.2, 0.3, 3.3), (0.2, 0.3, 4.2), (0.2, -0.2, 4.2)], 0.09, IRON, n=5)
    for s in (-1, 1): [k.cyl(0.26, 0.26, 0.16, (s * 1.36, y, 1.25), rot=(0, 90, 0), n=10, paint=IRON) for y in (-1.3, 0, 1.3)]; [k.cyl(0.18, 0.18, 0.2, (s * 1.38, y, 1.25), rot=(0, 90, 0), n=10, paint=HT.GLASSW) for y in (-1.3, 0, 1.3)]; k.fin([(s * 0.6, 3.0, 0.9), (s * 1.6, 3.4, 0.9)], [1.0, 0.5], [0.1, 0.06], IRON, side=(0, 1, 0))
    k.fin([(0, 3.0, 1.2), (0, 3.4, 2.4)], [1.0, 0.4], [0.1, 0.06], IRON, side=(0, 1, 0)); [k.fin([(0, 3.7, 0.9), (math.cos(a) * 0.8, 3.75, 0.9 + math.sin(a) * 0.8)], [0.2, 0.5], [0.08, 0.05], GOLD, side=(-math.sin(a), 0.4, math.cos(a))) for a in (0.4, 2.5, 4.6)]
add('submarine', submarine)

# ---- the ogres, the amani, the arakkoa ----
import lm_draenor as DR
def ogrewise(f):
    """In Bladespire Hold's own colours: orange hide with teal blots, dun fur, dark grey stone-hide, tusks flushed pink."""
    def go(k):
        w = dict(OGPALE=P('#6c6660', '#8a8278', 0.5, 0.45, '#585248'), OGHIDE=P('#4a4642', '#625c56', 0.5, 0.45, '#3a3632'), OGRED=P('#a8421a', '#cc6028', 0.6, 0.45, '#8a3214'), OGOR=P('#c87428', '#e09a40', 0.7, 0.3), TEAL=P('#1e5a58', '#2e7a74', 0.7, 0.2), FUR=P('#a08c78', '#c4b09a', 0.55, 0.45, '#84705e'), TUSK=P('#a48c80', '#dcc8b8', 0.5, 0.4, '#8c6c64'))
        old = {(m, n): getattr(m, n) for m in (DR, lm_skipped) for n in w if hasattr(m, n)}; [setattr(m, n, w[n]) for m, n in old]; f(k); [setattr(m, n, v) for (m, n), v in old.items()]
    return go
add('ogrehut', ogrewise(lambda k: k.ogredome(0, 0, 2.3, 0, 4, 1))); add('ogrehut2', ogrewise(lambda k: k.ogredome(0, 0, 2.9, 0, 5, 2))); add('ogrehuge', ogrewise(lambda k: (spikehut(k, 3.7, 2, 7, 4.0), [k.ogrepost(s * 2.9, -4.4, 3.2) for s in (-1, 1)]))); add('ogretower', ogrewise(lambda k: ogretower(k, 5.8)))
AMP = P('#8a4a22', '#b86c34', 0.6, 0.4, '#6c3818'); AMW = P('#6e4a2c', '#8e6440', 0.6, 0.4, '#58391f'); AML = P('#2e5a2c', '#44783a', 0.5, 0.45, '#224622'); AML2 = P('#3c6c30', '#588c42', 0.5, 0.45, '#2c5424')
def amround(k, r, z=0, tusk=True):
    """An Amani hut: a low wall of upright boards, a wide cap of layered leaves, stout orange ribs over it pinned past the peak and out beyond the eaves, a doorway between two bound tusks."""
    n = 26; [k.box((r * 6.0 / n, 0.16, 1.5 + 0.12 * (i % 3)), (c * r * 0.96, s * r * 0.96, z), rot=(0, 0, math.degrees(math.atan2(s, c)) + 90), paint=AMW if i % 3 else AMP, jitter=0.02) for i, (c, s) in enumerate(ring(n, 1))]; k.cyl(r * 0.9, r * 0.9, 1.4, (0, 0, z), n=14, paint=VOID); k.ring(r * 1.02, z + 0.85, 0.12, n=18, paint=AMP)
    for q, zz, h, p in ((1.4, 1.35, 0.9, AML), (1.12, 1.8, 0.8, AML2), (0.8, 2.25, 0.7, AML), (0.46, 2.62, 0.5, AML2)): k.lathe([(r * q * 1.03, z + zz - 0.12), (r * q, z + zz), (r * q * 0.72, z + zz + h * 0.55), (r * q * 0.3, z + zz + h * 0.85)], (0, 0, 0), 22, p, wob=lambda i, a, w, zz=zz: (a * (1.07 if i % 2 else 0.94), w - (0.24 if i % 2 and w < z + zz + 0.05 else 0)))
    m = 7
    for i, (c, s) in enumerate(ring(m, 1)): k.tube(spline([(c * r * 1.58, s * r * 1.58, z + 1.02), (c * r * 1.2, s * r * 1.2, z + 1.86), (c * r * 0.62, s * r * 0.62, z + 2.72), (-c * r * 0.05, -s * r * 0.05, z + 3.2), (-c * r * 0.24, -s * r * 0.24, z + 3.75)], 2), [0.17, 0.19, 0.18, 0.17, 0.16, 0.15, 0.12, 0.09, 0.02], AMP, n=7); k.ring(0.24, z + 1.05, 0.14, (c * r * 1.54, s * r * 1.54), n=7, paint=TUSK)
    k.ring(r * 0.2, z + 3.08, 0.24, n=10, paint=LASH); F = -r
    if tusk: k.prism([(-0.62, z), (0.62, z), (0.55, z + 1.35), (-0.55, z + 1.35)], F * 1.5, F * 0.8, VOID); [(k.tube(spline([(q * r * 0.46, F * 1.5, z), (q * r * 0.6, F * 1.64, z + 1.0), (q * r * 0.44, F * 1.7, z + 1.9), (q * r * 0.08, F * 1.7, z + 2.5)], 3), [0.2, 0.2, 0.19, 0.17, 0.15, 0.12, 0.09, 0.06, 0.05, 0.02], TUSK, n=8), k.ring(0.24, z + 0.5, 0.2, (q * r * 0.54, F * 1.57), n=8, paint=AMP)) for q in (-1, 1)]
def amtall(k): 
    """Their two-storeyed one: the same hut up on a railed deck with a smaller one standing on its crown."""
    k.cyl(3.3, 3.3, 0.22, (0, 0, 0.7), n=16, paint=AMW); [k.tube([(c * 3.15, s * 3.15, 0), (c * 3.15, s * 3.15, 1.55)], [0.18, 0.13], AMP, n=6) for c, s in ring(12, 1)]; R = ring(12, 3.15); [k.tube([(*a, 1.35), (*b, 1.35)], 0.07, AMW, n=5) for i, (a, b) in enumerate(zip(R, R[1:] + R[:1])) if -math.pi / 2 not in (a,) and not (a[1] < -2.5 and b[1] < -2.5)]; [k.box((1.5, 0.42, 0.2), (0, -3.5 - 0.4 * i, 0.52 - 0.2 * i), paint=AMW) for i in range(3)]
    amround(k, 1.9, 0.9); q = k.mark(); amround(k, 1.5, 0, True); k.group(q, scale=0.72); k.group(q, loc=(0, 0, 3.75))
add('amani', lambda k: amround(k, 1.9)); add('amani2', amtall)
def veilwise(f):
    """In Veil Lashh's magenta, violet vines wound round every spar."""
    def go(k):
        w = dict(CRIMSON=P('#7a1c42', '#a02e58', 0.55, 0.4, '#5e1634'), CRIMD=P('#64163a', '#86264c', 0.55, 0.4, '#4e102c')); import lm_ghostlands, lm_draenor2 as D2; ms = [m for m in (DR, D2, lm_skipped) if hasattr(m, 'CRIMSON')]; old = [(m, n, getattr(m, n)) for m in ms for n in w if hasattr(m, n)]; [setattr(m, n, w[n]) for m, n, _ in old]; f(k); [setattr(m, n, v) for m, n, v in old]
    return go
add('veilhouse', veilwise(lambda k: veiltree(k, 7.6, 1.15))); add('veilshack', veilwise(lambda k: veilshack(k, 2.2))); add('veilhut', veilwise(lambda k: veilhut(k, 1.5))); add('veilshackx', veilwise(lambda k: bowlwreck(k, 2.1))); add('veilhutx', veilwise(lambda k: hutwreck(k, 1.4)))

# ---- the orcs of Outland, the Mag'har ----
ORB = Stone('#5e5a5c', '#524e50', '#6a6668', '#767274', '#423f42', '#2a282a'); ORBARK = P('#3e3226', '#584836', 0.55, 0.45, '#30271e'); ORSH = Roof('#5a3630', '#4a2c28', '#3a2420'); ORHIDE = P('#6a5a48', '#84725c', 0.6, 0.45, '#564838')
def orcwatch(k, h=5.6, deck=True):
    """The Hellfire orcs' watchtower: four raking trunks still in their bark, a deck lashed half-way, a hat of ragged hide on crooked spars."""
    [k.tube([(a * 1.35, b * 1.35, 0), (a * 0.98, b * 0.98, h * 0.5), (a * 0.86, b * 0.86, h * 0.86)], [0.27, 0.22, 0.18], ORBARK, n=7) for a in (-1, 1) for b in (-1, 1)]
    for i in range(4): q = k.mark(); [k.tube([(-1.35, -1.25 + z * 0.06, z), (1.35, -1.25 + z * 0.06, z + 0.1)], 0.13, ORBARK, n=5) for z in (h * 0.2, h * 0.46)]; k.tube([(-1.15, -1.2, h * 0.22), (1.0, -1.0, h * 0.44)], 0.09, ORBARK, n=4); k.group(q, rot=(0, 0, 90 * i))
    k.box((2.5, 2.5, 0.16), (0, 0, h * 0.5), paint=OLDWOOD); [k.box((0.42, 2.6, 0.08), (-1.0 + 0.5 * i, 0, h * 0.5 + 0.15), rot=(0, 0, k.r.uniform(-2, 2)), paint=OLDWOOD if i % 2 else ORBARK) for i in range(5)]
    n = 16; k.lathe([(2.0, h * 0.8), (1.5, h * 0.88), (0.8, h * 0.99), (0.1, h * 1.08)], (0, 0, 0), n, P('#5e342e', '#7a4a40', 0.6, 0.4), wob=lambda i, a, z: (a * (1.1 if i % 4 == 2 else 0.93), z - (0.2 if i % 2 and z < h * 0.82 else 0))); [k.tube([(c * 0.1, s * 0.1, h * 1.12), (c * 2.3, s * 2.3, h * 0.78)], [0.09, 0.07], ORBARK, n=5) for c, s in ring(8, 1)]
    [k.tube([(x, -2.3, 0), (x, -1.2, h * 0.5)], 0.07, ORBARK, n=4) for x in (-0.3, 0.3)]; [k.box((0.7, 0.08, 0.08), (0, -2.3 + 1.1 * i / 7, h * 0.5 * i / 7), paint=ORBARK) for i in range(1, 7)]
def orcpig(k):
    """Their pig farm: a round of heaped grey stone, a wide roof of dark hide and shingle on poles leaning out over it, a trough and a sty of stakes."""
    st = k.st; k.drum(2.3, 2.0, 0, 1.1, 2, n=11, proud=0.2); [k.rock(0.55, (c * 2.5, s * 2.5, 0.1), paint=st.tones[i % 3]) for i, (c, s) in enumerate(ring(9, 1)) if i != 7]; [k.tube([(c * 2.2, s * 2.2, 0.8), (c * 2.0, s * 2.0, 2.2)], 0.16, ORBARK, n=6) for c, s in ring(8, 1)]; k.cyl(1.9, 1.9, 1.2, (0, 0, 1.0), n=11, paint=VOID)
    n = 18; k.lathe([(2.9, 1.9), (2.1, 2.5), (1.1, 3.15), (0.4, 3.45)], (0, 0, 0), n, P('#56332e', '#704840', 0.6, 0.4), wob=lambda i, a, z: (a * (1.07 if i % 3 == 0 else 0.95), z - (0.22 if i % 2 and z < 2 else 0))); k.lathe([(1.7, 2.62), (1.2, 3.0), (0.6, 3.4), (0.06, 3.7)], (0, 0, 0), 12, ORHIDE, wob=lambda i, a, z: (a * (1.1 if i % 2 else 0.9), z)); [k.tube([(c * 0.2, s * 0.2, 3.9), (c * 3.0, s * 3.0, 1.95)], [0.1, 0.08], ORBARK, n=5) for c, s in ring(7, 1)]; [k.tube([(s * 0.6, 0, 3.5), (s * 1.2, -0.2, 4.0), (s * 1.0, -0.4, 4.8)], [0.18, 0.13, 0.01], TUSK, n=6) for s in (-1, 1)]
    k.prism([(-0.6, 0), (0.6, 0), (0.55, 1.4), (-0.55, 1.4)], -2.6, -1.6, VOID); [k.box((0.36, 0.5, 1.7), (s * 0.78, -2.35, 0), rot=(0, s * 6, 0), paint=ORBARK) for s in (-1, 1)]; k.box((2.1, 0.4, 0.3), (0, -2.4, 1.6), paint=ORBARK)
    [k.tube([(x, y, 0), (x + 0.05, y, 1.0)], [0.13, 0.03], ORBARK, n=5) for x, y in ((2.0, -3.4), (2.6, -3.3), (3.2, -2.9), (3.6, -2.3), (3.7, -1.7), (1.4, -3.5))]; k.box((1.1, 0.42, 0.34), (2.5, -2.5, 0), paint=OLDWOOD); k.box((0.9, 0.28, 0.05), (2.5, -2.5, 0.32), paint=EARTH)
def orcbarrack(k):
    """Their barracks: a broad round hall of hides and grey stone under a low shingled cone, four great bark beams leaning out past it, a gate between two rough piers, a horned skull on the roof."""
    st = k.st; k.drum(3.6, 3.4, 0, 1.2, 2, n=14, proud=0.16, at=(0, 0.6)); k.lathe([(3.3, 1.1), (3.4, 2.0), (3.6, 2.7)], (0, 0.6, 0), 20, ORHIDE, wob=lambda i, a, z: (a * (1 + 0.03 * math.sin(i * 2.7)), z)); n = 20
    for r0, z0, r1, z1 in ((4.3, 2.5, 3.2, 3.05), (3.4, 3.0, 2.2, 3.55), (2.4, 3.5, 1.1, 4.1)): k.lathe([(r0, z0), (r0 * 0.98, z0 + 0.16), (r1, z1 + 0.1)], (0, 0.6, 0), n, ORSH.rows[0] if r0 != 3.4 else ORSH.rows[1], wob=lambda i, a, z, z0=z0: (a * (1.03 if i % 2 else 0.97), z - (0.13 if i % 2 and z < z0 + 0.05 else 0)))
    for i in range(4): a = math.radians(35 + 90 * i + (10 if i % 2 else 0)); c, s = math.cos(a), math.sin(a); k.tube([(c * 5.0, 0.6 + s * 4.4, 0), (c * 3.6, 0.6 + s * 3.3, 3.0), (c * 2.6, 0.6 + s * 2.5, 5.0)], [0.55, 0.42, 0.28], ORBARK, n=7); k.ring(0.52, 2.4, 0.2, (c * 3.88, 0.6 + s * 3.52), n=8, paint=LASH)
    for s in (-1, 1): k.box((1.1, 1.1, 3.0), (s * 1.7, -3.3, 0), rot=(0, -s * 4, 0), paint=st.tones[1], taper=0.72, jitter=0.08); k.box((0.95, 0.95, 0.4), (s * 1.6, -3.3, 2.95), rot=(6, 0, 12 * s), paint=st.trim, jitter=0.05); k.spike((s * 1.6, -3.3, 3.2), (s * 0.3, -0.1, 1), 1.1, 0.2, TUSK); k.prism([(s * 2.6 - 0.36, 2.4), (s * 2.6 + 0.36, 2.4), (s * 2.6 + 0.36, 0.8), (s * 2.6, 0.5), (s * 2.6 - 0.36, 0.8)], -3.35, -3.25, REDHIDE2)
    k.box((3.4, 1.5, 0.34), (0, -3.0, 2.7), rot=(6, 0, 0), paint=ORBARK); k.prism([(-1.0, 0), (1.0, 0), (0.95, 2.5), (-0.95, 2.5)], -3.1, -2.2, VOID); k.skull(0, -0.4, 4.5, 0.75); [k.tube([(s * 0.5, -0.3, 4.9), (s * 1.6, -0.2, 5.0), (s * 1.9, -0.3, 5.9)], [0.26, 0.2, 0.02], TUSK, n=7) for s in (-1, 1)]; k.torch(-2.9, -4.0, 1.8); k.torch(2.9, -4.0, 1.8)
add('orcwatch', orcwatch, ORB); add('orcwatch2', lambda k: orcwatch(k, 6.6), ORB); add('orcpig', orcpig, ORB); add('orcbarrack', orcbarrack, ORB)
def orcturret(k):
    """The squat tower: a pier of heaped stone bound with bark beams, a hide cap over its loft."""
    st = k.st; k.drum(1.9, 1.4, 0, 3.0, 4, n=10, proud=0.18); [k.tube([(c * 2.1, s * 2.1, 0), (c * 1.4, s * 1.4, 3.4), (c * 1.75, s * 1.75, 4.4)], [0.24, 0.2, 0.14], ORBARK, n=6) for c, s in ring(6, 1)]; k.cyl(1.8, 1.8, 0.2, (0, 0, 3.1), n=12, paint=OLDWOOD); k.cyl(1.0, 1.0, 1.0, (0, 0, 3.3), n=10, paint=VOID); k.lathe([(2.4, 4.0), (1.6, 4.6), (0.7, 5.3), (0.05, 5.9)], (0, 0, 0), 14, P('#5e342e', '#7a4a40', 0.6, 0.4), wob=lambda i, a, z: (a * (1.08 if i % 2 else 0.94), z - (0.24 if i % 2 and z < 4.1 else 0))); [k.tube([(c * 0.1, s * 0.1, 6.0), (c * 2.5, s * 2.5, 3.95)], 0.08, ORBARK, n=4) for c, s in ring(7, 1)]; k.prism([(-0.5, 0), (0.5, 0), (0.45, 1.5), (-0.45, 1.5)], -1.95, -1.2, VOID); [k.box((0.3, 0.4, 1.7), (s * 0.65, -1.8, 0), paint=ORBARK) for s in (-1, 1)]; k.box((1.8, 0.4, 0.28), (0, -1.75, 1.6), paint=ORBARK)
add('orcturret', orcturret, ORB)
OLCLAY = P('#5c5c3e', '#7a7a54', 0.55, 0.45, '#484a30'); OLD_ = P('#44462e', '#5e603e', 0.55, 0.45, '#343622')
def claywreck(k, r=2.2):
    """One of the Mag'har's clay jars of a house stove in: the shell gone olive with moss, its whole front torn out from the hem to the
    shoulder, the neck still on, a round window, ribs of its frame and rubble lying in the gap."""
    n = 22; prof = [(1.0, 0), (1.06, 0.55), (1.0, 1.25), (0.84, 1.95), (0.56, 2.55), (0.4, 2.8)]; gap = lambda i, j: abs(((i + 5.5) % n) - 0.5 - 1.5) < (4.2, 3.6, 3.9, 2.4, 0.9, -1)[min(j, 5)]
    pt = lambda i, j, q=1.0: (math.cos((i % n) / n * math.tau) * r * prof[j][0] * q, math.sin((i % n) / n * math.tau) * r * prof[j][0] * q, prof[j][1] * r / 2.2)
    for j in range(5):
        for i in range(n):
            a_ = (i + 0.5) / n * math.tau; d = abs((a_ + math.pi / 2 + math.pi + 0.25) % math.tau - math.pi)
            if d < (0.95, 0.8, 0.9, 0.5, 0.0)[j] + 0.12 * math.sin(i * 3.1): continue
            v = [pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1)]; w = [pt(i, j, 0.9), pt(i + 1, j, 0.9), pt(i + 1, j + 1, 0.9), pt(i, j + 1, 0.9)]; k.mesh(v + w, [[0, 1, 2, 3], [7, 6, 5, 4]] + [[u, 4 + u, 4 + (u + 1) % 4, (u + 1) % 4] for u in range(4)], OLCLAY if (i * 3 + j) % 7 else MHCLAY)
    zt = 2.8 * r / 2.2; k.lathe([(r * 0.42, zt - 0.1), (r * 0.46, zt + 0.3), (r * 0.52, zt + 0.42), (r * 0.4, zt + 0.46), (r * 0.34, zt + 0.1)], (0, 0, 0), 16, OLD_); k.cyl(r * 0.36, r * 0.36, 0.05, (0, 0, zt + 0.34), n=12, paint=VOID)
    for i in range(16): a_ = -math.pi / 2 + 0.95 + (math.tau - 1.9) * i / 15; c, s = math.cos(a_), math.sin(a_); k.box((r * 0.36, 0.22, 0.26), (c * r * 1.05, s * r * 1.05, 0.85), rot=(0, 0, math.degrees(a_) + 90), paint=OLD_)
    k.moss([(math.cos(a_) * r * 0.6, math.sin(a_) * r * 0.6, 2.35, 0.5) for a_ in (0.3, 1.4, 2.6, 3.6)] + [(r * 0.95, 0.6, 1.5, 0.4)]); q = k.mark(); k.tube([(math.cos(t) * 0.07 * (1 + t), 0, math.sin(t) * 0.07 * (1 + t)) for t in (j * 0.55 for j in range(13))], 0.08, MHMARK, n=4); k.group(q, rot=(-14, 0, 62)); k.group(q, loc=(r * 0.98, -r * 0.3, 1.5))
    k.disc(r * 0.88, (0, 0, 0.05), n=16, paint=EARTH); [k.tube(p_, [0.15, 0.13, 0.08], BEAM_L, n=6) for p_ in ([(-1.5, -r - 0.5, 0), (-1.2, -r + 0.1, 1.2), (-0.7, -r + 0.9, 2.6)], [(1.3, -r - 0.3, 0), (1.0, -r + 0.4, 1.0), (0.5, -r + 1.0, 2.0)])]; k.tube([(-1.0, -r - 0.7, 0.1), (1.2, -r + 0.4, 0.35)], 0.13, BEAM_L, n=6)
    [k.box((0.62, 0.26, 0.5), (x, y, 0), rot=(60, 6, t), paint=OLCLAY, jitter=0.05) for x, y, t in ((-0.3, -r - 0.5, 20), (0.7, -r - 0.8, 80), (0.3, -r + 0.7, 40), (1.9, -r - 0.1, 120))]; [k.rock(0.36, (x, y, 0.05), paint=OLD_) for x, y in ((-1.9, -r + 0.1), (0.0, -r + 0.2), (1.4, -r - 1.0))]; k.fin([(0.2, 0.3, 0.9), (0.7, -0.6, 0.35), (0.8, -1.4, 0.1)], [1.0, 1.2, 0.8], [0.07] * 3, REDHIDE2)
add('claywreck', claywreck)
def clayfarm(k, wreck=False):
    """The Mag'har's farm: a clay drum under a wide cone of straw, pens of stakes on both sides, a stack of fodder."""
    r = 2.0; k.lathe([(r * 1.05, 0), (r, 0.3), (r, 1.7)], (0, 0.6, 0), 16, MHCLAY); k.ring(r * 1.03, 1.0, 0.14, (0, 0.6), n=16, paint=MHMARK); 
    if not wreck: k.lathe([(r * 1.6, 1.55), (r * 1.1, 2.2), (r * 0.5, 3.1), (r * 0.1, 3.7)], (0, 0.6, 0), 18, STRAW, wob=lambda i, a, z: (a * (1.05 if i % 2 else 0.95), z - (0.2 if i % 2 and z < 1.6 else 0))); k.ring(r * 0.52, 3.0, 0.14, (0, 0.6), n=12, paint=BHLACE); [k.tube([(c * r * 1.4, 0.6 + s * r * 1.4, 0), (c * r * 1.4, 0.6 + s * r * 1.4, 1.75)], 0.1, BEAM_L, n=5) for c, s in ring(8, 1)]
    else: k.disc(r * 0.9, (0, 0.6, 1.5), n=16, paint=VOID); [k.tube([(c * r * 1.2, 0.6 + s * r * 1.2, 1.2), (c * 0.4, 0.6 + s * 0.4, 2.6 + 0.4 * (i % 2))], [0.1, 0.06], BEAM_L, n=5) for i, (c, s) in enumerate(ring(6, 1)) if i != 2]; k.fin([(-1.2, 1.2, 1.7), (-0.6, 0.6, 2.3), (0, 0.6, 2.5)], [1.4, 1.2, 0.4], [0.16] * 3, STRAW, side=(0, 1, 0))
    k.prism([(-0.55, 0), (0.55, 0), (0.5, 1.2), (0, 1.5), (-0.5, 1.2)], 0.6 - r * 1.1, 0.6 - r * 0.6, VOID)
    for s in (-1, 1): P_ = [(s * 2.0, -0.6), (s * 2.6, -1.4), (s * 3.4, -1.5), (s * 3.9, -0.8), (s * 3.9, 0.2), (s * 3.5, 1.0)]; [k.tube([(x, y, 0), (x, y, 1.1)], [0.12, 0.05], BEAM_L, n=5) for x, y in P_]; [k.tube([(*a, 0.6), (*b, 0.7)], 0.07, BEAM_L, n=4) for i, (a, b) in enumerate(zip(P_, P_[1:])) if not (wreck and i == 2)]
    k.lathe([(0.7, 0), (0.75, 0.4), (0.4, 0.8), (0.05, 0.95)], (3.0, 0, 0), 10, STRAW); k.box((0.9, 0.4, 0.3), (-3.0, -0.4, 0), paint=BEAM_L); k.pots([(1.1, -2.0, 0.3), (1.5, -1.8, 0.22)])
add('clayfarm', clayfarm); add('clayfarmx', lambda k: clayfarm(k, True))
def claymill(k, wreck=False):
    """Their saw-yard: a long roof of red hides on lashed trunks, open all round, a toothed blade in its bench and logs heaped by."""
    W, D, H = 5.0, 3.2, 2.0; [k.tube([(a * W / 2, b * D / 2, 0), (a * W / 2 * 0.94, b * D / 2 * 0.9, H)], [0.24, 0.18], BEAM_L, n=7) for a in (-1, 0, 1) for b in (-1, 1)]; k.tube([(-W / 2 - 0.5, 0, H + 1.2), (W / 2 + 0.5, 0, H + 1.2)], 0.16, BEAM_L, n=6)
    for a in (-1, 0, 1): [k.tube([(a * W / 2, b * D / 2 * 1.25, H - 0.35), (a * W / 2, -b * 0.35, H + 1.55)], 0.12, BEAM_L, n=5) for b in (-1, 1)]
    for b in (-1, 1):
        for i, x in enumerate((-1.25, 1.25)):
            if wreck and b < 0 and i: continue
            k.fin([(x, 0, H + 1.2), (x, b * D * 0.3, H + 0.45), (x, b * D * 0.62, H - 0.3)], [W * 0.5, W * 0.48, W * 0.5], [0.09] * 3, REDHIDE2, side=(1, 0, 0))
    if wreck: k.fin([(1.4, -0.6, 0.9), (1.6, -1.4, 0.2), (1.7, -2.3, 0.06)], [1.8, 2.0, 1.4], [0.08] * 3, REDHIDE2); k.tube([(2.4, -1.8, 0.1), (0.8, -0.4, 1.6)], 0.14, BEAM_L, n=5)
    k.box((1.2, 2.0, 0.7), (-0.6, -0.2, 0), paint=BEAM_L); k.cyl(0.75, 0.75, 0.07, (-0.6, -0.2, 0.95), rot=(0, 90, 0), n=18, paint=IRON); [k.box((0.09, 0.18, 0.15), (-0.57, -0.2 + math.cos(a) * 0.78, 0.88 + math.sin(a) * 0.78), paint=FSTEEL) for a in (i / 14 * math.tau for i in range(14))]; k.logs(1.6, 0.2, 3, 2.2, 0.24, 90); k.stump(-3.2, -1.6, 0.4, 0.5); [k.box((1.8, 0.28, 0.09), (-1.2, -2.0 - 0.3 * (i % 2), 0.02 + 0.1 * (i // 2)), rot=(0, 0, 4 * (i % 3)), paint=OLDWOOD) for i in range(4)]
add('claymill', claymill); add('claymillx', lambda k: claymill(k, True))
KST = Stone('#4c5a5e', '#424e52', '#586668', '#667270', '#384246', '#262c30'); KT = Roof('#54522c', '#464424', '#6e7440'); MOSSB = P('#7c7c4c', '#9c9a64', 0.6, 0.4)
def kilhat(k, r, z, h, n=8): k.hip(r * 2, r * 2, z, h, KT, rows=4, tip=0.08, over=0.35, curve=0.3, n=n); [k.tube([(c * r * 0.3, s * r * 0.3, z + h * 0.78), (c * r * 0.8, s * r * 0.8, z + h * 0.36), (c * r * 1.18, s * r * 1.18, z - 0.02), (c * r * 1.4, s * r * 1.4, z + 0.42)], [0.13, 0.14, 0.13, 0.02], MOSSB, n=6) for c, s in ring(n // 2, 1)]
def kilgreat(k):
    """Kil'sorrow's hall: eight-sided blue-grey stone, hipped moss-green shingles held by curved beams, squat piers at its corners, a door of timber."""
    k.drum(2.9, 2.6, 0, 1.9, 3, n=8, proud=0.14); [k.box((0.8, 0.8, 2.1), (c * 2.8, s * 2.8, 0), rot=(0, 0, math.degrees(math.atan2(s, c))), paint=k.st.trim, taper=0.72) for c, s in ring(8, 1)]; kilhat(k, 2.9, 1.95, 1.6); k.drum(1.0, 1.0, 3.2, 3.9, 1, n=8); [k.box((0.3, 0.1, 0.4), (c * 1.03, s * 1.03, 3.35), rot=(0, 0, math.degrees(math.atan2(s, c)) + 90), paint=LIGHTY) for c, s in ring(4, 1)]; kilhat(k, 1.25, 3.9, 0.9); k.box((1.7, 0.7, 2.1), (0, -2.55, 0), paint=TIMBER_D); k.prism([(-0.6, 0), (0.6, 0), (0.6, 1.3), (0, 1.8), (-0.6, 1.3)], -3.0, -2.3, VOID); [k.tube([(s * 0.9, -2.9, 0), (s * 0.95, -3.05, 1.5), (s * 0.5, -3.05, 2.4)], [0.2, 0.17, 0.05], MOSSB, n=6) for s in (-1, 1)]
def kiltower(k):
    """Their watchtower: legs of mossy timber, two decks, a peaked hide roof on spars with lamps at its rim."""
    [k.tube([(a * 1.4, b * 1.4, 0), (a * 1.0, b * 1.0, 2.4), (a * 0.95, b * 0.95, 4.4)], [0.34, 0.24, 0.16], MOSSB if (a + b) else TIMBER, n=7) for a in (-1, 1) for b in (-1, 1)]; [k.cyl(q, q, 0.18, (0, 0, z), n=8, paint=OLDWOOD) for q, z in ((1.6, 2.2), (1.75, 3.0))]; k.lathe([(1.7, 3.1), (1.85, 3.7)], (0, 0, 0), 8, TIMBER_D); k.lathe([(2.4, 4.2), (1.3, 4.9), (0.05, 5.6)], (0, 0, 0), 8, P('#74683c', '#948654', 0.65, 0.35)); [(k.tube([(c * 0.1, s * 0.1, 5.75), (c * 2.7, s * 2.7, 4.1)], 0.09, MOSSB, n=5), k.box((0.18, 0.18, 0.26), (c * 2.6, s * 2.6, 3.75), paint=LIGHTY)) for c, s in ring(8, 1)]; [k.tube([(x, -2.5, 0), (x, -1.5, 3.0)], 0.06, TIMBER, n=4) for x in (-0.28, 0.28)]; [k.box((0.6, 0.07, 0.07), (0, -2.5 + i / 8, 3.0 * i / 8), paint=TIMBER) for i in range(1, 8)]
def kilmage(k):
    """Their sorcerers' tower: a stone hall below, a slim shaft out of its roof, an open belfry under a sweeping cap with three iron prongs."""
    k.drum(2.4, 2.1, 0, 2.0, 3, n=8, proud=0.12); kilhat(k, 2.3, 2.0, 1.2); k.drum(1.1, 0.95, 2.8, 5.2, 4, n=8, proud=0.08); k.ring(1.15, 4.1, 0.16, n=10, paint=MOSSB); k.cyl(1.5, 1.5, 0.2, (0, 0, 5.2), n=8, paint=TIMBER_D); [k.tube([(c * 1.2, s * 1.2, 5.3), (c * 1.0, s * 1.0, 6.4)], 0.11, MOSSB, n=5) for c, s in ring(6, 1)]; k.ball(0.36, (0, 0, 5.8), paint=PURPLE, sub=2); kilhat(k, 1.4, 6.3, 1.4); [k.tube([(c * 0.25, s * 0.25, 7.5), (c * 0.42, s * 0.42, 8.1), (c * 0.24, s * 0.24, 8.8)], [0.1, 0.08, 0.01], IRON, n=5) for c, s in ring(3, 1)]; k.prism([(-0.5, 0), (0.5, 0), (0.5, 1.2), (0, 1.65), (-0.5, 1.2)], -2.5, -1.8, TIMBER_D); [k.box((0.26, 0.12, 0.6), (0, -1.05 - 0.04, z), paint=LIGHTY) for z in (3.4, 4.5)]
def kilfort(k):
    """The fortress: a wide keep of blue-grey stone, a round hatted turret at each corner, the great hipped roof with its lantern over all, steps up to a timbered gate."""
    k.house(5.6, 4.6, 0, 2.7, 4, at=(0, 0.6), nw=6, nd=5); k.box((5.9, 4.9, 0.26), (0, 0.6, 2.6), paint=k.st.trim); m = k.mark(); kilhat(k, 2.7, 2.8, 1.8); k.drum(1.2, 1.15, 4.0, 4.9, 1, n=8); [k.box((0.34, 0.1, 0.5), (c * 1.22, s * 1.22, 4.25), rot=(0, 0, math.degrees(math.atan2(s, c)) + 90), paint=LIGHTY) for c, s in ring(4, 1)]; kilhat(k, 1.5, 4.9, 1.1); k.group(m, loc=(0, 0.6, 0))
    for a in (-1, 1):
        for b in (-1, 1): m = k.mark(); k.drum(1.25, 1.0, 0, 2.9, 4, n=8, proud=0.1); k.cyl(1.0, 1.25, 0.6, (0, 0, 2.9), n=8, paint=TIMBER_D); [k.box((0.24, 0.1, 0.34), (c * 1.16, s * 1.16, 3.05), rot=(0, 0, math.degrees(math.atan2(s, c)) + 90), paint=LIGHTY) for c, s in ring(4, 1)]; kilhat(k, 1.25, 3.5, 1.1); k.group(m, loc=(a * 2.95, 0.6 + b * 2.4, 0))
    k.box((2.0, 0.8, 2.6), (0, -1.9, 0), paint=TIMBER_D); k.prism([(-0.7, 0.3), (0.7, 0.3), (0.7, 1.7), (0, 2.3), (-0.7, 1.7)], -2.4, -1.7, VOID); [k.tube([(s * 1.1, -2.3, 0), (s * 1.15, -2.55, 1.9), (s * 0.4, -2.55, 3.0)], [0.26, 0.22, 0.05], MOSSB, n=6) for s in (-1, 1)]; k.steps(-2.3, 3, 1.8); VB = P('#4a2a78', '#643c9a', 0.8, 0.15); [k.banner(s * 1.7, -2.6, 2.4, VB, 0.7) for s in (-1, 1)]
for n, f in (('kilhall', kilgreat), ('kiltower', kiltower), ('kilmage', kilmage), ('kilfort', kilfort)): add(n, f, KST)

# ---- Northrend: the taunka, the trappers, the trolls, the iron dwarves ----
def tbeam(k, pts, r=0.24): k.tube(pts, [r, r * 0.95, r * 0.9][:len(pts)], TOTEMW, n=8); x, y, z = pts[-1]; k.cyl(r * 1.25, r * 1.1, r * 1.1, (x, y, z - r * 0.3), n=6, paint=INLAY if False else TOTEMW); [k.tube([Vector(pts[-1]) + (Vector(pts[-2]) - Vector(pts[-1])) * t, Vector(pts[-1]) + (Vector(pts[-2]) - Vector(pts[-1])) * (t + 0.12)], r * 1.18, TPLUME, n=8) for t in (0.2,)]
def taunkalong(k, wreck=False):
    """The taunka's longhouse: humped hides, near black, over a frame of pale trunks lashed in teal, great tusks curling before a gabled porch up a few steps."""
    W, D, H = 5.6, 4.0, 2.4; n = 7; M = 9; y0 = 0.6; g = []; HD = P('#3a302a', '#54473d', 0.6, 0.45, '#2e2621')
    k.box((W + 0.6, D + 1.0, 0.4), (0, y0 - 0.3, 0), paint=TOTEMW)
    for i in range(n + 1):
        x = -W / 2 + W * i / n; h = H * (1 + 0.12 * math.cos(i * math.pi)) * (0.86 if i in (0, n) else 1)
        if wreck and i in (5, 6): h *= 0.45
        g += [(x, y0 + math.cos(a) * D / 2 * 1.05, 0.35 + max(0, math.sin(a)) ** 0.75 * h) for a in (math.pi * j / (M - 1) for j in range(M))]
    k.mesh(g, [[i * M + j, i * M + M + j, i * M + M + j + 1, i * M + j + 1] for i in range(n) for j in range(M - 1)] + [[j for j in range(M)], [n * M + j for j in range(M - 1, -1, -1)]], HD)
    for i in (0, 2, 5, 7): tb = [(p[0], y0 + (p[1] - y0) * 1.04, p[2] * 1.03) for p in g[i * M:i * M + M]]; k.tube(tb, 0.11, TPLUME if i in (2, 5) else TOTEMW, n=5)
    for a in (-1, 1): [tbeam(k, [(a * W * 0.5, y0 + b * D * 0.52, 0), (a * W * 0.46, y0 + b * D * 0.34, H * 0.8), (a * W * 0.4, y0 - b * 0.4, H * 1.35)], 0.2) for b in (-1, 1)]
    F = y0 - D / 2; [tbeam(k, [(s * 1.35, F - 1.0, 0), (s * 0.95, F - 0.9, 1.7), (-s * 0.3, F - 0.8, 3.2)], 0.26) for s in (-1, 1)]; k.prism([(-1.0, 1.7), (1.0, 1.7), (0, 2.9)], F - 0.7, F + 0.6, TOTEMW); k.cyl(0.36, 0.36, 0.1, (0, F - 0.72, 2.1), rot=(90, 0, 0), n=10, paint=TPLUME); k.cyl(0.2, 0.2, 0.12, (0, F - 0.74, 2.1), rot=(90, 0, 0), n=8, paint=INLAY); k.prism([(-0.7, 0.4), (0.7, 0.4), (0.6, 1.5), (-0.6, 1.5)], F - 0.62, F + 0.5, VOID); [k.box((0.26, 0.06, 0.5), (x, F - 0.72, 1.25), paint=REDLEAF2) for x in (-0.45, -0.15, 0.15, 0.45)]
    [k.rib([(s * 1.9, F - 0.6, 0), (s * 2.7, F - 1.2, 1.1), (s * 2.5, F - 1.3, 2.3)], 0.26, TUSK) for s in (-1, 1)]; [k.box((1.7, 0.4, 0.4 - 0.13 * i), (0, F - 1.2 - 0.36 * i, 0), paint=TOTEMW) for i in range(3)]
    if wreck: k.disc(0.9, (1.3, y0, 1.6), n=9, paint=VOID); [k.tube([(1.0 + 0.5 * i, y0 - 0.8, 1.0), (0.8 + 0.6 * i, y0 + 0.5, 2.3 - 0.2 * i)], 0.1, TOTEMW, n=5) for i in range(3)]
def taunkatower(k):
    """Their tower: four pale trunks leaning together, lashed in teal, two decks, a cap of dark pelt and a bull-faced totem at the front."""
    HD = P('#3a302a', '#54473d', 0.6, 0.45, '#2e2621'); [k.tube([(a * 1.6, b * 1.6, 0), (a * 1.05, b * 1.05, 3.0), (a * 0.95, b * 0.95, 5.4)], [0.32, 0.26, 0.2], TOTEMW, n=7) for a in (-1, 1) for b in (-1, 1)]; [k.tube([(a * q, b * q, z), (a * q * 0.985, b * q * 0.985, z + 0.35)], 0.36 - 0.02 * z, TPLUME, n=8) for a in (-1, 1) for b in (-1, 1) for q, z in ((1.36, 1.3), (1.03, 3.4))]
    for z, w in ((2.0, 2.9), (3.7, 3.2)): k.box((w, w, 0.2), (0, 0, z), paint=TOTEMW); [k.box((w * 0.98, 0.08, 0.5), (0, b * w * 0.49, z + 0.15), paint=PALHIDE) for b in (-1, 1)]; [k.box((0.08, w * 0.98, 0.5), (b * w * 0.49, 0, z + 0.15), paint=PALHIDE) for b in (-1, 1)]
    k.lathe([(2.1, 5.0), (1.5, 5.6), (0.7, 6.1), (0.1, 6.3)], (0, 0, 0), 14, HD, wob=lambda i, a, z: (a * (1.06 if i % 2 else 0.95), z - (0.26 if i % 2 and z < 5.1 else 0))); [k.rib([(c * 0.9, s * 0.9, 5.7), (c * 1.8, s * 1.8, 6.1), (c * 1.7, s * 1.7, 7.1)], 0.17, TUSK) for c, s in ring(4, 1)]; k.totem(0, -1.9, 2.9, True, 0.7); [k.tube([(1.0 + x, -2.6, 0), (1.0 + x, -1.5, 2.1)], 0.07, TOTEMW, n=5) for x in (-0.25, 0.3)]; [k.box((0.65, 0.08, 0.08), (1.02, -2.6 + 1.1 * i / 6, 2.1 * i / 6), paint=TOTEMW) for i in range(1, 6)]
add('taulong', taunkalong); add('taulongx', lambda k: taunkalong(k, True)); add('tautower', taunkatower); add('tausmoke', smokehut); add('tausmoke2', lambda k: smokehut(k, False))
LOGK = P('#4a3020', '#66462e', 0.55, 0.45, '#382416'); LOGN = P('#8a7a62', '#b0a088', 0.65, 0.3); GHIDE = P('#5c5e5c', '#8a8c86', 0.5, 0.5, '#444644')
def logkeep(k, h=5.0):
    """The trappers' tower: great logs crossed at the corners, their pale round ends standing well out, a deck on braces, over it a frame of
    lashed beams with knotted ends and a grey hide slung across, a fire's light under it, a pelt and a skull by the door."""
    w = 1.45; r = 0.2; n = int(h / 0.36)
    for i in range(n):
        z = r + i * 0.36; q = w * (1.05 - 0.12 * i / n); p = LOGK if i % 3 else LOGW
        for s in (-1, 1):
            a, b = ((-q - 0.5, s * q, z), (q + 0.5, s * q, z)) if i % 2 else ((s * q, -q - 0.5, z), (s * q, q + 0.5, z)); k.tube([a, b], r, p, n=6)
            for e, d in ((a, -1), (b, 1)): k.ball(r * 1.22, e, scale=(0.62, 1, 1) if i % 2 else (1, 0.62, 1), paint=LOGN, sub=1)
    k.box((w * 1.9, w * 1.9, h), (0, 0, 0), paint=LOGK, taper=0.9); k.box((4.4, 3.9, 0.2), (0, 0, h), paint=LOGK); [k.box((0.42, 4.1, 0.1), (-1.9 + 0.48 * i, 0, h + 0.2), rot=(0, 0, 2 * (i % 3 - 1)), paint=LOGW if i % 2 else LOGK) for i in range(9)]
    [(k.tube([(a * 1.2, b * 1.55, h - 1.3), (a * 2.0, b * 1.75, h)], 0.15, LOGK, n=5), k.tube([(a * 1.4, b * 1.6, h + 0.08), (a * 2.6, b * 1.65, h + 0.08)], 0.2, LOGK, n=6), k.ball(0.25, (a * 2.62, b * 1.65, h + 0.08), scale=(0.6, 1, 1), paint=LOGN, sub=1)) for a in (-1, 1) for b in (-1, 1)]
    H = h + 2.9
    for e in (-1, 1): [(k.tube([(s * 1.75, e * 1.55, h + 0.2), (s * 1.05, e * 1.6, h + 1.7), (-s * 0.3, e * 1.65, H + 0.35)], [0.21, 0.19, 0.17], LOGW, n=6), k.ball(0.27, (-s * 0.36, e * 1.65, H + 0.46), paint=LOGN, sub=1)) for s in (-1, 1)]; k.ring(0.32, H - 0.12, 0.34, (0, e * 1.65), n=8, paint=LASH)
    k.tube([(0, -2.2, H + 0.05), (0, 2.2, H + 0.05)], 0.17, LOGW, n=6); [k.ball(0.25, (0, e * 2.25, H + 0.05), paint=LOGN, sub=1) for e in (-1, 1)]; N = 8; hem = (1.0, 0.84, 1.06, 0.88, 1.0, 0.8, 1.05, 0.9, 1.0)
    for s in (-1, 1): v = [(s * (0.05 + 2.05 * e * hem[(i + (2 if s > 0 else 0)) % 9]), -1.75 + 3.5 * i / N, H + 0.24 - 0.16 * math.sin(math.pi * i / N) - 1.55 * e * hem[(i + (2 if s > 0 else 0)) % 9] + 0.32 * math.sin(math.pi * e) * -1) for i in range(N + 1) for e in (0, 0.35, 0.7, 1)]; M = len(v); [k.mesh(v + [(x, y, z - 0.1) for x, y, z in v], [[i * 4 + c, i * 4 + c + 1, i * 4 + c + 5, i * 4 + c + 4] for i in range(N)] + [[M + i * 4 + c + 4, M + i * 4 + c + 5, M + i * 4 + c + 1, M + i * 4 + c] for i in range(N)], p) for c, p in ((0, GHIDE), (1, P('#6e706c', '#9a9c94', 0.5, 0.5, '#565854')), (2, PELT))]
    F = -w * 1.05 - 0.24; k.box((1.3, 0.3, 1.75), (0, F - 0.02, 0), paint=LOGW); k.prism([(-0.45, 0), (0.45, 0), (0.45, 1.3), (0, 1.5), (-0.45, 1.3)], F - 0.24, F, VOID); k.skull(0, F - 0.28, 1.75, 0.28); [k.rib([(s * 0.2, F - 0.3, 2.0), (s * 0.7, F - 0.35, 2.15), (s * 0.85, F - 0.35, 2.65)], 0.1, TUSK) for s in (-1, 1)]; k.box((0.6, 0.14, 0.55), (0, F + 0.05, h * 0.68), paint=VGLOW); [k.box((0.09, 0.2, 0.62), (0, F + 0.02, h * 0.68 - 0.03), paint=LOGK), k.box((0.66, 0.2, 0.09), (0, F + 0.02, h * 0.68 + 0.24), paint=LOGK)]
    [k.box((1.5, 0.34, 0.12), (0, F - 0.5 - 0.36 * i, 0.16 - 0.06 * i), paint=LOGW) for i in range(2)]
add('traptower', lambda k: (logkeep(k), k.logs(2.6, -0.4, 3, 1.6, 0.2, 80), k.barrel(-2.3, -1.2, 0.3)))
def traphut(k, long=False):
    """The trappers' cabin: whole logs notched at the corners, a steep swaybacked roof of slates with pelts thrown over, a bear's skin stretched by the door."""
    w, d, n = (4.0, 2.6, 5) if long else (2.9, 2.7, 5); r = 0.19; y0 = 0.3
    for i in range(n):
        z = r + i * 0.35
        for s in (-1, 1):
            if i % 2: k.tube([(-w / 2 - 0.35, y0 + s * d / 2, z), (w / 2 + 0.35, y0 + s * d / 2, z)], r, LOGW if i % 3 else LOGD, n=6); [k.ball(r * 1.05, (a * (w / 2 + 0.36), y0 + s * d / 2, z), scale=(0.5, 1, 1), paint=LOGEND, sub=1) for a in (-1, 1)]
            else: k.tube([(s * w / 2, y0 - d / 2 - 0.35, z), (s * w / 2, y0 + d / 2 + 0.35, z)], r, LOGW, n=6); [k.ball(r * 1.05, (s * w / 2, y0 + a * (d / 2 + 0.36), z), scale=(1, 0.5, 1), paint=LOGEND, sub=1) for a in (-1, 1)]
    k.box((w, d, n * 0.35), (0, y0, 0), paint=LOGD); q = k.mark(); k.pitched((d if long else w) / 2, n * 0.35 + 0.05, 1.7, -(w if long else d) / 2 - 0.5, (w if long else d) / 2 + 0.4, GREY_R, rows=5, over=0.45, sag=0.25, ends=LOGD); k.group(q, rot=(0, 0, 90 if long else 0)); k.group(q, loc=(0, y0, 0)); F = y0 - d / 2
    k.fin([(-0.6 if long else -0.3, F + (0.9 if long else 0.4), n * 0.35 + 1.35), (-1.2, F + (0.4 if long else 0.6), n * 0.35 + 0.95), (-1.45, F - (0.2 if long else -0.6), n * 0.35 + 0.35)], [0.9, 1.3, 1.0], [0.1] * 3, PELT, side=(1, 0, 0) if long else (0, 1, 0)); x = 0.9 if long else 0; k.box((0.95, 0.24, 1.5), (x, F - 0.2, 0), paint=LOGW); k.box((0.72, 0.28, 1.3), (x, F - 0.22, 0), paint=TIMBER_D); [k.rib([(x + s * 0.2, F - 0.35, 1.75), (x + s * 0.7, F - 0.45, 1.95), (x + s * 0.8, F - 0.4, 2.4)], 0.1, TUSK) for s in (-1, 1)]
    k.box((0.5, 0.12, 0.46), (-1.0 if long else 0.95, F - 0.2, 0.85), paint=VGLOW); [k.tube([(-2.6 + s * 0.6, F - 0.2, 0), (-2.6 + s * 0.6, F - 0.2, 1.7)], 0.08, LOGW, n=5) for s in (-1, 1)]; k.tube([(-3.35, F - 0.2, 1.65), (-1.85, F - 0.2, 1.65)], 0.07, LOGW, n=5); k.fin([(-2.6, F - 0.22, 1.55), (-2.6, F - 0.26, 0.9), (-2.6, F - 0.22, 0.35)], [0.7, 1.15, 0.5], [0.06] * 3, PELT); k.logs(w / 2 + 0.75, y0 + 0.2, 3, 1.4, 0.17, 88)
add('trapcabin', traphut); add('traplodge', lambda k: traphut(k, True))
ZST = Stone('#5a544e', '#4c4742', '#68625a', '#746c62', '#3e3a36', '#282624'); TEALST = P('#3c4e48', '#54685e', 0.6, 0.4, '#2e3e38')
def curl(k, x, y, z, a, s=1.0): return drakscroll(k, x - a * 0.2 * s, y, z, a, s * 0.95, TEALST)
def curl0(k, x, y, z, a, s=1.0): k.box((0.5 * s, 0.5 * s, 1.0 * s), (x, y, z), paint=k.st.trim); k.box((0.9 * s, 0.5 * s, 0.38 * s), (x + a * 0.22 * s, y, z + 0.95 * s), paint=k.st.trim); k.box((0.34 * s, 0.46 * s, 0.5 * s), (x + a * 0.52 * s, y, z + 0.6 * s), paint=k.st.trim)
def drakhouse(k, tiers=2):
    """A Drakkari house of Zol'Maz: a block of squared stone set in with fretwork, slab on slab for a roof, square scrolls at the corners, fires in its brow."""
    st = k.st; w = 4.2; z = 0; k.box((w + 0.9, w + 0.7, 0.35), (0, 0, 0), paint=st.foot)
    for t in range(tiers):
        h = 2.1 if t == 0 else 1.2; k.house(w, w * 0.9, z + 0.3, z + 0.3 + h, 3 if t == 0 else 2, nw=5, nd=4); k.box((w + 0.8, w * 0.9 + 0.7, 0.36), (0, 0, z + 0.3 + h), paint=st.trim, bevel=0.05); k.box((w + 0.3, w * 0.9 + 0.3, 0.3), (0, 0, z + 0.66 + h), paint=st.tones[1], taper=0.92); n = 5; [k.box((0.36, 0.12, 0.3), (-w * 0.4 + w * 0.8 * i / (n - 1), -w * 0.45 - 0.36, z + 0.33 + h), paint=TEAL if i % 2 else st.tones[2]) for i in range(n)]; [curl(k, a * w * 0.5, b * w * 0.42, z + 0.9 + h, a, 0.8 if t == 0 else 0.6) for a in (-1, 1) for b in (-1, 1)]; z += h + 0.6; w *= 0.62
    k.prism([(-0.62, 0.3), (0.62, 0.3), (0.5, 1.8), (-0.5, 1.8)], -2.1, -1.4, VOID); [k.box((0.5, 0.5, 2.0), (s * 0.95, -1.95, 0.3), paint=st.trim, taper=0.85) for s in (-1, 1)]; k.box((2.5, 0.6, 0.34), (0, -1.95, 2.0), paint=st.trim); [k.box((0.4, 0.14, 0.36), (s * 1.55, -1.95, 1.3), paint=FIRE) for s in (-1, 1)]; [k.box((1.6, 0.36, 0.32 - 0.12 * i), (0, -2.4 - 0.34 * i, 0), paint=st.tones[i]) for i in range(2)]; k.snowcap([(0, 0.2, z + 0.1, w * 0.7), (1.5, -1.0, 3.05, 0.6), (-1.5, 0.8, 3.05, 0.7)], 0.24)
def drakscroll(k, x, y, z, a, s=1.0, p=None):
    """A square scroll cut from one slab, turned in on itself."""
    for i, (u, w, dx, dz) in enumerate(((0.3, 1.24, 0, 0), (1.2, 0.3, 0.43, 1.0), (0.29, 0.72, 0.86, 0.5), (0.56, 0.27, 0.66, 0.44))): k.box((u * s, (0.5 + 0.05 * (i % 2)) * s, w * s), (x + a * dx * s, y, z + dz * s), paint=p or k.st.trim, bevel=0.04)
def draktower(k):
    """The tall one: a round stone keep hooped with scrollwork on a square foot, great blocks jutting under its crown."""
    st = k.st; k.box((3.8, 3.8, 0.5), (0, 0, 0), paint=st.foot); k.house(3.0, 3.0, 0.4, 2.6, 3, nw=4, nd=4); k.box((3.7, 3.7, 0.34), (0, 0, 2.6), paint=st.trim); k.drum(1.4, 1.3, 2.9, 4.6, 3, n=12); [k.ring(1.5, z, 0.2, n=14) for z in (3.1, 4.4)]; [curl(k, a * 1.55, b * 1.55, 2.9, a, 0.85) for a in (-1, 1) for b in (-1, 1)]; [k.box((0.6, 0.6, 0.5), (c * 1.5, s * 1.5, 4.55), rot=(0, 0, math.degrees(math.atan2(s, c))), paint=st.trim) for c, s in ring(8, 1)]; k.cyl(1.35, 1.35, 0.3, (0, 0, 4.95), n=4, rot=(0, 0, 45), paint=st.trim); k.fire(0, 0, 0.8) if False else [k.lathe([(0.02, 0), (0.42, 0.25), (0.3, 0.65), (0.01, 1.15)], (0, 0, 5.2), 7, FIRE)]; [k.box((0.34, 0.34, 1.2), (a * 0.85, b * 0.85, 5.2), paint=st.trim) for a in (-1, 1) for b in (-1, 1)]; [k.box((w, w, 0.3), (0, 0, z), paint=st.tones[i]) for i, (w, z) in enumerate(((2.7, 6.35), (2.0, 6.65), (1.3, 6.95)))]; k.prism([(-0.55, 0.4), (0.55, 0.4), (0.45, 1.8), (-0.45, 1.8)], -1.7, -1.2, VOID); [k.box((0.44, 0.44, 1.8), (s * 0.85, -1.65, 0.4), paint=st.trim, taper=0.85) for s in (-1, 1)]; k.box((2.2, 0.5, 0.3), (0, -1.65, 2.0), paint=st.trim); k.steps(-1.9, 2, 1.5); k.snowcap([(1.2, -1.2, 2.95, 0.5), (-1.2, 0.9, 2.95, 0.6)], 0.24)
add('drakhouse', drakhouse, ZST); add('drakhouse3', lambda k: drakhouse(k, 3), ZST); add('draktower', draktower, ZST); add('drakslab', lambda k: slabhouse(k, k.st, 1.7, True, FIRE), ZST)
def trollburnt(k): 
    r = 2.2; [k.tube([(c * r, s * r, 0), (c * r * 0.6, s * r * 0.6, 1.8 + 0.5 * (i % 3)), (c * 0.2, s * 0.2, 2.9 + 0.3 * (i % 2))][:3 if i % 3 else 2], [0.18, 0.14, 0.05][:3 if i % 3 else 2], CHARW, n=6) for i, (c, s) in enumerate(ring(9, 1))]; k.disc(r * 0.9, (0, 0, 0.05), n=14, paint=CHARW); [k.fin([(c * r * 1.05, s * r * 1.05, 0.1), (c * r * 0.9, s * r * 0.9, 0.9 + 0.3 * (i % 2))], [1.2, 0.5], [0.12, 0.08], CHARW, side=(-s, c, 0)) for i, (c, s) in enumerate(ring(9, 1)) if i in (0, 1, 3, 4, 5)]; [k.box((0.2, 1.8, 0.18), (q * 0.5, 0.2, 0.12), rot=(11 * q, 0, 48 * q), paint=CHARW) for q in (-1, 1)]; [k.rib([(s * 0.9, -r - 0.1, 0), (s * 1.2, -r - 0.3, 0.9), (s * 0.7, -r - 0.3, 1.7)], 0.16, TUSK) for s in (-1, 1)]; k.fin([(-0.6, 0.9, 1.7), (-0.9, 1.4, 1.0), (-1.1, 1.9, 0.3)], [0.8, 1.2, 1.0], [0.1] * 3, STRAW)
add('trollburnt', trollburnt)
IRST = Stone('#4a5258', '#40474d', '#565f66', '#646c72', '#363c42', '#24282c'); IRBR = P('#7c6434', '#9c8248', 0.65, 0.3)
def ironribs(k, W, D, h, y=0, n=4):
    for s in (-1, 1):
        for i in range(n): x = -W / 2 + 0.3 + (W - 0.6) * i / (n - 1); k.box((0.42, 0.5, h), (x, y + s * (D / 2 + 0.05), 0), rot=(s * 7, 0, 0), paint=k.st.trim, taper=0.82); [k.cyl(0.07, 0.05, 0.08, (x, y + s * (D / 2 + 0.34), z), rot=(90 * -s, 0, 0), n=6, paint=IRBR) for z in (0.5, h * 0.72)]
def ironsmall(k, W=5.4, D=3.4):
    """The iron dwarves' block-house: low walls of dark plate between raking buttresses, blue light in its slits, a heavy lid of a roof with bands bolted over it."""
    st = k.st; h = 1.9; k.box((W + 0.5, D + 0.5, 0.4), (0, 0, 0), paint=st.foot); k.box((W, D, h), (0, 0, 0.2), paint=st.tones[0], taper=0.95); ironribs(k, W, D, h + 0.2); [k.box((0.5, 0.12, 0.8), (x, s * (D / 2 + 0.02), 0.7), paint=VBLUE) for x in (-W * 0.31, W * 0.31) for s in (-1, 1)]; k.box((W + 0.9, D + 0.9, 0.36), (0, 0, h + 0.1), paint=st.trim, bevel=0.05); k.box((W + 0.6, D + 0.6, 0.14), (0, 0, h + 0.46), paint=IRBR)
    k.box((W + 0.4, D + 0.4, 0.8), (0, 0, h + 0.58), paint=st.tones[1], taper=0.68, bevel=0.05); [k.box((0.44, D * 0.98, 0.26), (x, 0, h + 1.24), paint=st.trim) for x in (-W * 0.24, 0, W * 0.24)]; F = -D / 2; k.box((1.8, 0.8, 2.3), (0, F - 0.1, 0), paint=st.trim, taper=0.9); k.prism([(-0.58, 0), (0.58, 0), (0.58, 1.3), (0.3, 1.7), (-0.3, 1.7), (-0.58, 1.3)], F - 0.62, F, VBLUE); k.prism([(-0.4, 0), (0.4, 0), (0.4, 1.2), (0.2, 1.5), (-0.2, 1.5), (-0.4, 1.2)], F - 0.68, F, VOID); k.box((2.0, 0.9, 0.24), (0, F - 0.1, 2.25), paint=IRBR); k.steps(F - 0.4, 2, 1.6); k.snowcap([(-W * 0.12, 0.2, h + 1.42, 0.7), (W * 0.36, -0.4, h + 1.0, 0.5)], 0.22)
def ironround(k):
    """Their round hall: a long drum-ended shed of plate with a ribbed vault over it, light down both sides."""
    st = k.st; W, D = 6.0, 3.8; h = 1.5; m = k.mark(); k.box((W * 0.56, D, h), (0, 0, 0), paint=st.tones[0]); [k.cyl(D / 2, D / 2, h, (s * W * 0.28, 0, 0), n=16, paint=st.tones[0]) for s in (-1, 1)]; [k.cyl(D / 2 + 0.24, D / 2 + 0.24, 0.24, (s * W * 0.28, 0, z), n=16, paint=st.trim) for s in (-1, 1) for z in (0, h)]; [k.box((W * 0.56, D + 0.48, 0.24), (0, 0, z), paint=st.trim) for z in (0, h)]; ironribs(k, W * 0.6, D, h + 0.2, 0, 3)
    n = 8; prof = [(1.0, h + 0.2), (0.96, h + 0.7), (0.72, h + 1.25), (0.36, h + 1.55), (0.02, h + 1.62)]; [k.lathe([(D / 2 * q, z) for q, z in prof], (s * W * 0.28, 0, 0), 16, st.foot) for s in (-1, 1)]
    v = [(x, s * D / 2 * q, z) for x in (-W * 0.28, W * 0.28) for s, L in ((-1, prof), (1, prof[::-1])) for q, z in L]; N = len(prof) * 2; k.mesh(v, [[i, N + i, N + i + 1, i + 1] for i in range(N - 1)] + [list(range(N)), list(range(2 * N - 1, N - 1, -1))], st.foot); [k.tube([(x, y * 1.03, z + 0.04) for _, y, z in v[:N]], 0.13, st.trim, n=4) for x in (-W * 0.28, 0, W * 0.28)]
    for s in (-1, 1): [k.box((0.4, 0.1, 0.65), (s * W * 0.28 + math.cos(a) * (D / 2 + 0.02), math.sin(a) * (D / 2 + 0.02), 0.55), rot=(0, 0, math.degrees(a) + 90), paint=VBLUE) for a in ((-0.9, 0, 0.9) if s > 0 else (math.pi - 0.9, math.pi, math.pi + 0.9))]
    F = -D / 2; k.box((1.6, 0.8, 2.0), (0, F - 0.1, 0), paint=st.trim, taper=0.9); k.prism([(-0.5, 0), (0.5, 0), (0.5, 1.2), (0, 1.6), (-0.5, 1.2)], F - 0.58, F, VOID); k.box((0.9, 0.1, 0.16), (0, F - 0.56, 1.66), paint=VBLUE); k.box((1.8, 0.9, 0.22), (0, F - 0.1, 1.95), paint=IRBR); k.snowcap([(-1.2, 0.1, h + 1.66, 0.7), (1.6, -0.5, h + 1.45, 0.6)], 0.22)
def irongreat(k):
    """The great hall of Dun Argol: a plinth of plate up broad steps, blue light standing in tall slots between its piers, a stepped roof ringed in brass, a dwarf's stern iron head over the door."""
    st = k.st; W, D = 7.6, 5.0; y = 0.9; k.box((W + 1.0, D + 1.0, 0.7), (0, y, 0), paint=st.foot, taper=0.96); k.box((W, D, 2.9), (0, y, 0.6), paint=st.tones[0], taper=0.95); m = k.mark(); ironribs(k, W, D, 3.4, 0, 6); k.group(m, loc=(0, y, 0)); [k.box((0.62, 0.12, 1.9), (x, y - D / 2 + 0.02, 1.0), paint=VBLUE) for x in (-W * 0.38, -W * 0.22, W * 0.22, W * 0.38)]; k.box((W + 0.8, D + 0.8, 0.36), (0, y, 3.4), paint=st.trim, bevel=0.05); k.box((W + 0.5, D + 0.5, 0.16), (0, y, 3.76), paint=IRBR); k.box((W * 0.86, D * 0.84, 1.0), (0, y, 3.9), paint=st.tones[1], taper=0.8); k.box((W * 0.5, D * 0.5, 0.9), (0, y, 4.85), paint=st.tones[2], taper=0.75); k.box((W * 0.54, D * 0.54, 0.16), (0, y, 4.85), paint=IRBR)
    F = y - D / 2; k.box((2.8, 1.4, 4.0), (0, F - 0.1, 0.2), paint=st.trim, taper=0.88); k.prism([(-0.85, 0.6), (0.85, 0.6), (0.85, 2.2), (0.45, 2.8), (-0.45, 2.8), (-0.85, 2.2)], F - 0.86, F, VBLUE); k.prism([(-0.62, 0.6), (0.62, 0.6), (0.62, 2.1), (0.32, 2.6), (-0.32, 2.6), (-0.62, 2.1)], F - 0.94, F, VOID); k.box((1.3, 1.0, 1.2), (0, F - 0.3, 4.2), paint=st.tones[2], taper=0.86, bevel=0.1); k.box((1.0, 0.4, 0.2), (0, F - 0.84, 4.85), paint=st.trim); [k.box((0.22, 0.12, 0.12), (s * 0.26, F - 0.86, 4.72), paint=VBLUE) for s in (-1, 1)]; k.fin([(0, F - 0.9, 4.6), (0, F - 1.0, 4.0), (0, F - 0.8, 3.2)], [1.1, 1.2, 0.5], [0.3, 0.3, 0.2], st.foot); k.box((1.5, 1.2, 0.3), (0, F - 0.3, 5.3), paint=IRBR); [k.box((3.0, 0.42, 0.6 - 0.15 * i), (0, F - 1.0 - 0.38 * i, 0), paint=st.tones[i % 3]) for i in range(4)]
    for s in (-1, 1): k.drum(0.95, 0.8, 0, 4.4, 4, n=10, at=(s * 4.0, F + 0.5), proud=0.06); k.ring(1.0, 3.4, 0.24, (s * 4.0, F + 0.5), n=12, paint=IRBR); k.ring(1.02, 4.2, 0.3, (s * 4.0, F + 0.5), n=12); k.snowcap([(s * 4.0, F + 0.5, 4.5, 0.6)], 0.22)
    k.snowcap([(-2.2, y + 0.6, 4.9, 0.8), (2.4, y - 0.4, 4.85, 0.7), (0.3, y + 0.3, 5.75, 0.8)], 0.22)
add('ironblock', ironsmall, IRST); add('ironround', ironround, IRST); add('irongreat', irongreat, IRST)

# ---- the Scourge ----
SCALEP = P("#4a5a5e", "#66787a", 0.6, 0.4, "#3c4a4e"); SCST = Stone('#5c5660', '#504a54', '#68626c', '#74706e', '#403c44', '#2a282e'); SCRED = P('#6a4038', '#885448', 0.66, 0.3)
def slaughter(k):
    """The slaughterhouse: a squat drum of ribbed stone, a wheel of rust-red beams hung over it on four horned piers, meat on its hooks, slime running from the door."""
    st = k.st; k.drum(3.0, 2.7, 0, 2.2, 3, n=12, at=(0, 0.6)); k.lathe([(2.9, 2.1), (3.1, 2.35), (2.4, 2.8), (1.6, 3.2), (1.3, 3.2)], (0, 0.6, 0), 12, SCALEP); k.disc(1.35, (0, 0.6, 3.16), n=12, paint=SLIMEG)
    for i, (c, s) in enumerate(ring(4, 1)):
        a = math.atan2(s, c) + math.pi / 4; c, s = math.cos(a), math.sin(a); x, y = c * 3.7, 0.6 + s * 3.5; k.fin([(x, y, 0), (x * 0.98, y, 2.2), (x * 0.9, 0.6 + s * 3.15, 4.6)], [1.3, 0.95, 0.75], [1.2, 0.9, 0.7], st.tones[0], side=(-s, c, 0)); [k.fin([(x * 1.02 - s * q * 0.6, y + c * q * 0.6 + s * 0.1, 0), (x * 0.99 - s * q * 0.45, y + c * q * 0.45, 2.3), (x * 0.92 - s * q * 0.36, 0.6 + s * 3.2 + c * q * 0.36, 4.7), (x * 0.95 - s * q * 0.6, 0.6 + s * 3.3 + c * q * 0.6, 5.5)], [0.34, 0.26, 0.24, 0.03], [0.3, 0.24, 0.2, 0.03], BONEG) for q in (-1, 1)]
    R = 3.0; [k.box((R * 0.86, 0.5, 0.5), (math.cos(a) * R, 0.6 + math.sin(a) * R, 4.4), rot=(0, 0, math.degrees(a) + 90), paint=SCRED) for a in (i / 8 * math.tau for i in range(8))]; [k.skull(math.cos(a) * R * 1.1, 0.6 + math.sin(a) * R * 1.1, 4.75, 0.34, math.degrees(a) + 90) for a in (math.pi * 1.25, math.pi * 1.75)]
    for a in (0.8, 2.2, 3.6, 5.0): x, y = math.cos(a) * R, 0.6 + math.sin(a) * R; k.tube([(x, y, 4.4), (x, y, 3.5)], 0.05, IRON, n=4); k.lathe([(0.05, 0), (0.26, 0.25), (0.22, 0.7), (0.05, 0.95)], (x, y, 2.6), 8, P('#7a3430', '#984a42', 0.7, 0.35))
    F = 0.6 - 2.95; k.prism([(-0.95, 0), (0.95, 0), (0.95, 1.4), (0, 2.3), (-0.95, 1.4)], F - 0.2, F + 0.4, BONEG); k.prism([(-0.7, 0), (0.7, 0), (0.7, 1.3), (0, 2.0), (-0.7, 1.3)], F - 0.28, F + 0.4, VOID); k.skull(0, F - 0.15, 2.4, 0.5); k.fin([(0, F - 0.3, 0.12), (0.2, F - 1.0, 0.08), (0.5, F - 1.7, 0.05)], [0.9, 1.2, 0.8], [0.1] * 3, SLIMEG); [k.tube([(s * 1.4, F - 0.2, 0), (s * 1.6, F - 0.8, 0.9), (s * 1.1, F - 0.9, 1.9)], [0.24, 0.18, 0.02], BONEG, n=6) for s in (-1, 1)]
def skulltower(k):
    """The Tower of the Damned: a banded drum with a huge skull on it pouring slime between two tusks."""
    st = k.st; Y = 0.8; k.drum(2.5, 2.1, 0, 1.2, 2, n=12, at=(0, Y), paints=st.tones); k.lathe([(2.6, 1.1), (2.7, 1.3), (2.1, 1.4)], (0, Y, 0), 12, SCALEP); k.drum(1.9, 1.5, 1.3, 3.2, 3, n=10, at=(0, Y), paints=[SCRED, st.tones[0]]); k.lathe([(1.6, 3.1), (1.85, 3.3), (1.2, 3.5)], (0, Y, 0), 10, SCRED); k.box((2.0, 1.5, 0.5), (0, Y - 0.35, 5.0), paint=BONEG, taper=0.85, bevel=0.16); k.ball(1.3, (0, Y + 0.3, 4.75), scale=(1.0, 1.05, 0.86), paint=BONEG, sub=3); k.box((1.6, 1.3, 0.8), (0, Y - 0.8, 3.35), paint=BONEG, taper=1.12, bevel=0.12); [k.prism([(q * 0.2, 4.4), (q * 0.82, 4.52), (q * 0.9, 4.96), (q * 0.28, 4.76)], Y - 1.42, Y - 0.7, VOID) for q in (-1, 1)]; k.prism([(-0.18, 3.96), (0.18, 3.96), (0, 4.36)], Y - 1.5, Y - 1, VOID); [k.box((0.17, 0.2, 0.34), (-0.6 + 0.24 * i, Y - 1.46, 3.5), paint=BONEG) for i in range(6)]
    k.fin([(0, Y - 1.5, 3.4), (0, Y - 1.95, 2.8), (0, Y - 2.2, 1.2), (0, Y - 2.8, 0.5), (0, Y - 3.4, 0.08)], [0.9, 0.85, 0.85, 1.0, 1.5], [0.26] * 5, SLIMEG); [k.tube(spline([(s * 1.9, Y - 0.6, 1.0), (s * 3.2, Y - 1.1, 0.9), (s * 3.9, Y - 1.4, 1.8), (s * 3.8, Y - 1.4, 3.2)], 4), [0.66, 0.58, 0.4, 0.03], BONEG, n=9) for s in (-1, 1)]
def cryptspire(k):
    """The Rogue's temple: a tall dark pylon of blue-grey stone, ribs of bone up its corners curling out at the head, a purple light in its door."""
    st = k.st; 
    for w, z, h in ((3.4, 0, 0.6), (2.9, 0.6, 1.8), (2.2, 2.4, 2.2), (1.7, 4.6, 1.6)): k.box((w, w, h), (0, 0.3, z), paint=st.tones[int(z) % 3], taper=0.86); k.box((w * 1.04, w * 1.04, 0.16), (0, 0.3, z + h * 0.02), paint=st.trim)
    k.cyl(1.2, 0, 1.0, (0, 0.3, 6.1), n=4, rot=(0, 0, 45), paint=SCRED); [k.fin([(a * 1.75, 0.3 + b * 1.75, 0), (a * 1.25, 0.3 + b * 1.25, 2.6), (a * 0.95, 0.3 + b * 0.95, 5.2), (a * 1.3, 0.3 + b * 1.3, 6.8), (a * 1.05, 0.3 + b * 1.05, 7.6)], [0.5, 0.4, 0.36, 0.26, 0.03], [0.5, 0.4, 0.36, 0.26, 0.03], BONEG) for a in (-1, 1) for b in (-1, 1)]; [k.box((0.62, 0.1, 0.34), (0, -0.9 + 0.12 * i, 2.7 + 0.72 * i), paint=st.trim) for i in range(4)]; k.prism([(-0.75, 0), (0.75, 0), (0.75, 1.3), (0, 2.1), (-0.75, 1.3)], -1.5, -0.9, BONEG); k.prism([(-0.55, 0), (0.55, 0), (0.55, 1.2), (0, 1.85), (-0.55, 1.2)], -1.58, -0.9, PURPLE); k.skull(0, -1.35, 2.3, 0.42); k.steps(-1.6, 2, 1.7)
add('slaughter', slaughter, SCST); add('skulltower', skulltower, SCST); add('cryptspire', cryptspire, SCST); add('ziggurat', lambda k: zig(k, 7, 3.4, 2.7, True, 0.4), SCST)

if __name__ == '__main__':
    print(' '.join(ALL)) if WANT == ['?'] else [f().export(OUT) for n, f in ALL.items() if not WANT or n in WANT]
