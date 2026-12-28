# The mounts that aren't beasts: the engineers' motorcycle, rockets and flying machines, the tailors' carpets, the witch's broom and
# Mimiron's Head, each on a few bones of its own (a body that rocks, wheels and blades that turn) and drawn, like the saddles, in the
# tack's eight colours, so that one model is every one WoW has of its shape.
#   python scripts/blender/mountmachines.py <out dir> bike|rocket|shark|copter|carpet|broom|mimiron ...
import bpy, sys, os, math, random
from mathutils import Vector, Quaternion, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from mountkit import *
from mountfar import box, tube
from farbodies import leaf
W = [('body', 1.0)]; rad = math.radians; R = random.Random(5)
FWD, UP = -Y, Z

def ring(part, c, ax, r, r2, pid, w, sides=20, g=0.7, square=False):
    """A hoop of round (or flat) bar."""
    ax = V(ax).normalized(); m = [(-r2, r - r2), (-r2, r + r2), (r2, r + r2), (r2, r - r2), (-r2, r - r2)] if square else [(math.sin(TAU * k / 8) * r2, r + math.cos(TAU * k / 8) * r2) for k in range(9)]
    K.lathe(part, V(c), ax, m, pid, w, sides, g=lambda j, k: g)
def disc(part, c, ax, r, h, pid, w, sides=16, g=0.6, dome=0.0):
    c = V(c); ax = V(ax).normalized(); K.lathe(part, c, ax, [(0, r), (h * 0.8, r), (h, r * 0.93), (h + dome * 0.6, r * 0.6), (h + dome, 0.001)], pid, w, sides, g=lambda j, k: (0.35, 0.6, 1.0, g + 0.1, g)[j])
def rivet(part, pts, r=0.02, pid=TRIM, w=W):
    for p, n in pts: ball(part, V(p), r, pid, w, (1, 1, 1), None, 6, 4, 0.95)
def hexlamp(part, c, n, r, w=W, frame=METAL, glow=GEM, deep=0.05):
    """A six-sided window: a bevelled frame round a glowing pane."""
    c, n = V(c), V(n).normalized(); K.lathe(part, c, n, [(-deep, r * 1.18), (deep * 0.7, r * 1.15), (deep, r * 1.05), (deep, r * 0.92), (deep * 0.2, r * 0.8)], frame, w, 6, g=lambda j, k: (0.2, 0.7, 1.0, 0.9, 0.3)[j]); K.lathe(part, c, n, [(deep * 0.2, r * 0.82), (deep * 0.6, r * 0.4), (deep * 0.7, 0.001)], glow, w, 6, g=lambda j, k: (0.5, 0.85, 1.0)[j])
def flame(part, c, d, ln, r, w, n=7, pid=GEM):
    c, d = V(c), V(d).normalized(); u = d.orthogonal().normalized(); v = d.cross(u)
    path(part, [c, c + d * ln * 0.25, c + d * ln * 0.6, c + d * ln], [r * 0.6, r * 0.8, r * 0.45, 0.0], u, pid, w, sides=8, g0=1.0, g1=0.6)
    for k in range(n): a = TAU * k / n; q = u * math.cos(a) + v * math.sin(a); L = ln * R.uniform(0.45, 0.8); path(part, [c + q * r * 0.6, c + q * r * 0.95 + d * L * 0.4, c + q * r * 0.7 + d * L], [r * 0.3, r * 0.26, 0.0], q, pid, w, 0.6, 6, 0.85, 0.35)
def fin(part, root0, root1, tip0, tip1, thick, pid, w, rim=None):
    """A flat vane between a root edge and a tip edge, bevelled."""
    a, b, c, d = V(root0), V(root1), V(tip1), V(tip0); n = (b - a).cross(d - a).normalized() * thick; m = (a + b + c + d) / 4; q = [a, b, c, d]
    vs = [p - n for p in q] + [p + n for p in q] + [m + (p - m) * 0.78 + n * 1.5 for p in q] + [m + (p - m) * 0.78 - n * 1.5 for p in q]
    fs = [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)] + [(4 + i, 4 + (i + 1) % 4, 8 + (i + 1) % 4, 8 + i) for i in range(4)] + [(8, 9, 10, 11)] + [((i + 1) % 4, i, 12 + i, 12 + (i + 1) % 4) for i in range(4)] + [(15, 14, 13, 12)]
    o = rim if rim is not None else pid; part.add(vs, fs, [o] * 8 + [pid] * 8, [0.8] * 8 + [0.55] * 8, w)
def cushion(part, c, up_, fw, w_, l_, h_, pid, w): 
    c, up_, fw = V(c), V(up_).normalized(), V(fw).normalized(); sd = fw.cross(up_)
    n = 14; vs, gs = [], []
    for k, u, g in ((1.0, 0, 0.2), (1.06, 0.5, 0.6), (0.9, 0.95, 0.9), (0.4, 1.1, 0.7)): vs += [c + (sd * w_ * math.copysign(abs(math.cos(TAU * i / n)) ** 0.7, math.cos(TAU * i / n)) + fw * l_ * math.copysign(abs(math.sin(TAU * i / n)) ** 0.7, math.sin(TAU * i / n))) * k + up_ * h_ * u for i in range(n)]; gs += [g] * n
    part.add(vs, [(r * n + i, r * n + (i + 1) % n, r * n + n + (i + 1) % n, r * n + n + i) for r in range(3) for i in range(n)] + [tuple(range(3 * n, 4 * n)), tuple(reversed(range(n)))], pid, gs, w)
def nose(part, prof, w, z, y0, sides=20, sq=(1, 1)):
    """A hull turned about the line of flight: [(how far back, radius, colour, light)], each stretch in its first ring's colour."""
    for (a, ra, pid, g), (b, rb, _, g2) in zip(prof, prof[1:]):
        if pid is not None: K.lathe(part, V((0, y0, z)), Y, [(a, ra), (b, rb)], pid, w, sides, g=lambda j, k, g=g, g2=g2: g if j == 0 else g2)

# ---- The motorcycle: Mekgineer's Chopper in the Alliance's blue and gold, the Mechano-hog in the Horde's red and iron ----
def bike(P):
    def wheel(y, r, wd, bone):
        w = [(bone, 1.0)]; c = V((0, y, r)); K.lathe(P, c, X, [(-wd * 0.8, r * 0.62), (-wd, r * 0.8), (-wd * 0.72, r * 0.97), (0, r), (wd * 0.72, r * 0.97), (wd, r * 0.8), (wd * 0.8, r * 0.62)], DARK, w, 22, g=lambda j, k: (0.25, 0.45, 0.7, 0.35, 0.7, 0.45, 0.25)[j])
        for k in range(16):   # the tread, in chevrons
            a = TAU * k / 16; d = V((0, math.sin(a), math.cos(a))); t = V((0, math.cos(a), -math.sin(a)))
            for s in (1, -1): path(P, [c + d * r * 1.0, c + d * r * 0.99 + X * s * wd * 0.45 + t * r * 0.09, c + d * r * 0.9 + X * s * wd * 0.88 + t * r * 0.16], [r * 0.055, r * 0.055, r * 0.04], d, DARK, w, 0.8, 4, 0.75, 0.6)
        for s in (1, -1):
            ring(P, c + X * s * wd * 0.72, X, r * 0.6, r * 0.05, TRIM, w); disc(P, c + X * s * wd * 0.3, X * s, r * 0.2, wd * 0.6, METAL, w, 12, 0.8, 0.05)
            for k in range(7): a = TAU * k / 7; d = V((0, math.sin(a), math.cos(a))); tube(P, c + X * s * wd * 0.6 + d * r * 0.12, c + X * s * wd * 0.7 + d * r * 0.6, 0.032, METAL, w, sides=6)
    wheel(-1.36, 0.5, 0.2, 'front'); wheel(0.92, 0.54, 0.28, 'rear')
    # the fork, raked, sprung in coils, to a fairing with its emblem and two lamps; the mudguard over the wheel in plates
    for s in (1, -1):
        a, b = V((0.27 * s, -1.36, 0.5)), V((0.2 * s, -0.72, 1.62)); tube(P, a, b, 0.045, METAL, W, sides=8, g0=0.9, g1=0.6)
        for k in range(7): c = a.lerp(b, 0.48 + 0.055 * k); ring(P, c, b - a, 0.065, 0.022, TRIM, W, 10, 0.85)
        disc(P, a - X * s * 0.02, X * s, 0.09, 0.05, TRIM, W, 10, 0.9)
        hb = [V((0.12 * s, -0.68, 1.7)), V((0.3 * s, -0.62, 1.86)), V((0.55 * s, -0.4, 1.86)), V((0.66 * s, -0.18, 1.76))]; path(P, bezier(*hb, 8), [0.04] * 8, Z, METAL, W, sides=8, g0=0.8, g1=0.8); tube(P, hb[3], hb[3] + (hb[3] - hb[2]).normalized() * 0.16, 0.06, DARK, W); K.lathe(P, V((0.36 * s, -0.72, 1.62)), FWD, [(-0.12, 0.03), (-0.08, 0.11), (0.02, 0.13), (0.06, 0.12), (0.07, 0.1)], METAL, W, 14); disc(P, V((0.36 * s, -0.78, 1.62)), FWD, 0.105, 0.03, GEM, W, 14, 1.0, 0.03)
    def guard(y, z, r, wd, a0, a1, n, pid, rim):
        for k in range(n):
            t0, t1 = a0 + (a1 - a0) * k / n, a0 + (a1 - a0) * (k + 1.12) / n; vs, gs, pp = [], [], []; m = 8
            for i, (t, o) in enumerate(((t0, 0.0), (t0, 0.045), (t1, 0.02), (t1, -0.03))):
                for j in range(m + 1): q = 2 * j / m - 1; d = V((0, -math.cos(rad(t)), math.sin(rad(t)))); vs.append(V((0, y, z)) + d * (r + o - 0.12 * abs(q) ** 2.5) + X * wd * q); gs.append((0.2, 0.9, 0.5, 0.2)[i]); pp.append(rim if abs(q) > 0.9 or i == 0 else pid)
            P.add(vs, [(i * (m + 1) + j, i * (m + 1) + j + 1, i * (m + 1) + m + 2 + j, i * (m + 1) + m + 1 + j) for i in range(3) for j in range(m)], pp, gs, W)
    guard(-1.36, 0.5, 0.62, 0.3, 28, 128, 3, METAL, TRIM); fin(P, (-0.13, -1.98, 0.86), (0.13, -1.98, 0.86), (-0.17, -1.4, 1.2), (0.17, -1.4, 1.2), 0.03, CLOTH, W, TRIM); disc(P, V((0, -1.5, 1.2)), V((0, -0.9, 0.4)), 0.08, 0.05, GEM, W, 12, 1.0, 0.03)
    guard(0.92, 0.54, 0.68, 0.36, 60, 172, 4, METAL, TRIM)
    n = V((0, -0.93, 0.36)); c = V((0, -0.86, 1.68)); u = X.cross(n).normalized(); u = u if u.z > 0 else -u   # the fairing: a shield of six sides
    out = [(0.0, 0.34), (0.26, 0.24), (0.27, -0.06), (0.14, -0.27), (-0.14, -0.27), (-0.27, -0.06), (-0.26, 0.24)]; m = len(out); vs, gs, pp = [], [], []
    for k, o, g, pid in ((1.0, -0.1, 0.2, METAL), (1.05, 0.0, 0.7, METAL), (0.95, 0.05, 1.0, METAL), (0.8, 0.035, 0.5, CLOTH), (0.3, 0.09, 0.8, CLOTH)): vs += [c + (X * x + u * y) * k + n * o for x, y in out]; gs += [g] * m; pp += [pid] * m
    P.add(vs, [(r * m + i, r * m + (i + 1) % m, r * m + m + (i + 1) % m, r * m + m + i) for r in range(4) for i in range(m)] + [tuple(range(4 * m, 5 * m))], pp, gs, W)
    ball(P, c + n * 0.09, 0.115, TRIM, W, (1, 0.5, 1), Y.rotation_difference(n), 10, 7, 0.85)
    for k in range(8): a = TAU * k / 8; d = X * math.cos(a) + u * math.sin(a); path(P, [c + d * 0.08 + n * 0.08, c + d * 0.16 + n * 0.07, c + d * 0.21 + n * 0.05], [0.04, 0.025, 0.0], n, TRIM, W, 0.5, 5, 0.9, 0.6)
    # the frame, the tank, a great round of an engine with a bright drum, the seat, two pipes sweeping back and up
    for s in (1, -1): path(P, bezier(V((0.1 * s, -0.7, 1.45)), V((0.22 * s, -0.62, 0.7)), V((0.3 * s, -0.5, 0.36)), V((0.3 * s, 0.9, 0.42)), 10), [0.055] * 10, X, TRIM, W, sides=8, g0=0.75, g1=0.7); tube(P, V((0.18 * s, -0.5, 1.12)), V((0.26 * s, 0.86, 0.6)), 0.045, TRIM, W)
    for q in ((0.0, 0.33), (0.75, 0.0)): pass
    K.lathe(P, V((0, -0.78, 1.42)), V((0, 1, -0.24)), [(0, 0.04), (0.06, 0.15), (0.22, 0.23), (0.45, 0.22), (0.66, 0.12), (0.72, 0.02)], CLOTH, W, 14, g=lambda j, k: 0.45 + 0.4 * max(0, math.sin(TAU * k / 14))); ring(P, V((0, -0.56, 1.37)), V((0, 1, -0.24)), 0.232, 0.022, TRIM, W, 14, 0.9)
    K.lathe(P, V((-0.34, -0.42, 0.72)), X, [(0, 0.05), (0.02, 0.24), (0.08, 0.33), (0.6, 0.33), (0.66, 0.24), (0.68, 0.05)], SPARE, W, 18, g=lambda j, k: (0.4, 0.5, 0.95, 0.95, 0.5, 0.4)[j] * (0.7 + 0.3 * math.sin(TAU * k / 18)))
    for s in (1, -1): ring(P, V((0.27 * s, -0.42, 0.72)), X, 0.335, 0.03, TRIM, W, 18, 0.9); disc(P, V((0.33 * s, -0.42, 0.72)), X * s, 0.15, 0.05, TRIM, W, 10, 0.8, 0.03); disc(P, V((0.38 * s, -0.42, 0.72)), X * s, 0.07, 0.03, GEM, W, 10, 0.95, 0.02)
    box(P, V((0, 0.24, 0.66)), X, Y, Z, 0.27, 0.36, 0.22, METAL, W, 0.85)
    for k in range(6): box(P, V((0, -0.02 + 0.105 * k, 0.72)), X, Y, Z, 0.31, 0.03, 0.17, DARK if k % 2 else METAL, W, 0.9)
    for s in (1, -1): disc(P, V((0.27 * s, 0.32, 0.62)), X * s, 0.17, 0.06, METAL, W, 12, 0.8, 0.03); ring(P, V((0.335 * s, 0.32, 0.62)), X, 0.12, 0.018, TRIM, W, 12, 0.95)
    cushion(P, V((0, 0.2, 0.96)), Z, FWD, 0.24, 0.36, 0.13, LEATHER, W); cushion(P, V((0, 0.6, 1.02)), V((0, -0.62, 0.78)), V((0, -0.78, -0.62)), 0.23, 0.17, 0.12, LEATHER, W)
    for s in (1, -1):
        for z0, r, y1, z1 in ((0.42, 0.075, 1.72, 0.92), (0.6, 0.065, 1.6, 1.24)):
            L = bezier(V((0.3 * s, -0.36, z0 + 0.04)), V((0.42 * s, 0.1, z0 - 0.1)), V((0.44 * s, 0.75, z0 - 0.12)), V((0.44 * s, y1 - 0.42, z1 - 0.4)), 10); path(P, L, [r * 0.85] * 10, X, TRIM, W, sides=9, g0=0.75, g1=0.85); a, b = L[-1], V((0.45 * s, y1, z1)); path(P, [a, a.lerp(b, 0.1), b], [r * 0.95, r * 1.25, r * 1.25], X, DARK, W, sides=9, g0=0.7, g1=0.8)
            for k in range(5): c = a.lerp(b, 0.2 + 0.16 * k); d = (b - a).normalized(); ball(P, c + X * s * r * 1.15 + d.cross(X) * 0.0, r * 0.4, DARK, W, (0.5, 1, 1), None, 7, 5, 0.08)
    # a bedroll and a bundle strapped behind, two levers standing up from them, a stand
    K.lathe(P, V((-0.42, 0.98, 1.34)), X, [(0, 0.03), (0.0, 0.2), (0.84, 0.2), (0.84, 0.03)], FLEECE, W, 14, g=lambda j, k: 0.35 + 0.45 * max(0, math.sin(TAU * k / 14 + 1)))
    for s in (1, -1):
        path(P, [V((0.425 * s, 0.98, 1.34)) + V((0, math.cos(k * 0.9), math.sin(k * 0.9))) * (0.17 - 0.017 * k) for k in range(10)], [0.018] * 10, X, DARK, W, sides=4, g0=0.4, g1=0.4); ring(P, V((0.24 * s, 0.98, 1.34)), X, 0.205, 0.024, LEATHER, W, 14, 0.7)
        a = V((0.2 * s, 1.12, 1.4)); b = a + V((0.08 * s, 0.3, 0.52)); tube(P, a, b, 0.03, TRIM, W); tube(P, b, b + (b - a) * 0.28, 0.045, METAL, W, 0.05); disc(P, V((0.2 * s, 1.58, 0.98)), Y, 0.06, 0.03, GEM, W, 10, 0.7, 0.02)
    tube(P, V((0.34, 0.5, 0.36)), V((0.46, 0.66, 0.1)), 0.03, METAL, W); box(P, V((0.46, 0.66, 0.09)), X, Y, Z, 0.1, 0.14, 0.02, METAL, W)
    return dict(seat=(0, 0.16, 1.09), spin=dict(front=((0, -1.36, 0.5), X), rear=((0, 0.92, 0.54), X)), rattle=0.012)

# ---- Rockets to straddle ----
def seatback(P, c, h, r, w, frame_, pad, lean=0.18):
    c = V(c); n = V((0, -1, lean)).normalized(); u = V((0, lean, 1)).normalized(); m = c + u * h
    K.lathe(P, m, n, [(-0.07, r), (0.05, r * 1.06), (0.08, r * 0.96), (0.06, r * 0.8)], frame_, w, 6, g=lambda j, k: (0.2, 0.7, 1, 0.4)[j]); K.lathe(P, m - n * 0.07, -n, [(0, r), (0.03, r * 0.6), (0.03, 0.001)], frame_, w, 6); K.lathe(P, m, n, [(0.05, r * 0.82), (0.12, r * 0.6), (0.14, 0.001)], pad, w, 6, g=lambda j, k: (0.35, 0.8, 0.95)[j])
def rocket(P):
    T = P.more = Part('tack_love')   # (the Big Love Rocket's stripes, on its nose and its seat)
    z, y0 = 0.86, -1.62
    nose(P, [(0, 0.01, METAL, 0.95), (0.3, 0.17, METAL, 0.85), (0.48, 0.26, METAL, 0.7), (0.6, 0.31, DARK, 0.4), (0.62, 0.36, METAL, 0.9), (0.7, 0.37, METAL, 0.6), (0.7, 0.35, CLOTH, 0.5), (1.0, 0.6, CLOTH, 0.75), (1.2, 0.66, CLOTH, 0.9), (1.55, 0.62, CLOTH, 0.75), (1.95, 0.47, CLOTH, 0.55), (1.95, 0.5, LEATHER, 0.8), (2.1, 0.47, LEATHER, 0.55), (2.1, 0.4, CLOTH, 0.7), (2.62, 0.36, CLOTH, 0.5), (2.62, 0.41, TRIM, 0.85), (2.78, 0.4, TRIM, 0.6), (2.86, 0.3, DARK, 0.3), (2.7, 0.2, DARK, 0.1)], W, z, y0, 10)
    for t in (0.03, 0.09): ring(P, V((0, y0 + 1.97 + t * 1.1, z)), Y, 0.52, 0.035, FLEECE, W, 20, 0.85)
    path(P, bezier(V((0.42, 0.42, z - 0.28)), V((0.5, 0.6, z - 0.35)), V((0.46, 0.85, z - 0.2)), V((0.4, 0.95, z + 0.05)), 8), [0.035] * 8, X, FLEECE, W, sides=6, g0=0.8, g1=0.8)
    for s in (1, -1):   # planks bolted over the worst of it, a painted skull
        for t, h, a in ((0.0, 0.11, 0.1), (0.2, 0.12, -0.06), (-0.17, 0.07, 0.04)): c = V((0.63 * s, y0 + 1.33 + abs(t) * 0.1, z + 0.02 + t)); n = V((s, 0, t * 1.2)).normalized(); f = V((0, math.cos(a), math.sin(a))); box(P, c, f, n.cross(f), n, 0.3, h * 0.72, 0.03, LEATHER, W, 0.93); rivet(P, [(c + f * 0.24 * e + n * 0.04, n) for e in (1, -1)], 0.026, METAL)
        c = V((0.385 * s, y0 + 2.36, z + 0.03)); n = X * s; ring(P, c, n, 0.15, 0.014, FLEECE, W, 14, 0.95)
        for e in (1, -1): ball(P, c + Y * 0.055 * e + Z * 0.03 + n * 0.01, 0.038, FLEECE, W, (0.4, 1, 0.7), None, 7, 5, 0.95)
        for k in range(4): p = c + Y * (0.035 * k - 0.052) - Z * 0.07; tube(P, p + n * 0.015, p - Z * 0.045 + n * 0.015, 0.011, FLEECE, W, sides=4)
    for k in range(10): a = TAU * k / 10; rivet(P, [(V((math.cos(a) * 0.375, y0 + 0.66, z + math.sin(a) * 0.375)), Z)], 0.024, METAL)
    for a in (45, 135, 225, 315):   # copper fins
        d = V((math.cos(rad(a)), 0, math.sin(rad(a)))); c = V((0, y0, z)); fin(P, c + d * 0.36 + Y * 2.3, c + d * 0.36 + Y * 2.8, c + d * 0.82 + Y * 2.72, c + d * 0.72 + Y * 3.06, 0.03, TRIM, W, METAL)
    flame(P, V((0, y0 + 2.8, z)), Y, 0.85, 0.24, [('flame', 1.0)])
    box(P, V((0, y0 + 1.6, z + 0.56)), X, Y, Z, 0.2, 0.3, 0.14, LEATHER, W, 0.85); cushion(P, V((0, y0 + 1.52, z + 0.68)), Z, FWD, 0.24, 0.32, 0.1, SPARE, W); tube(P, V((0, y0 + 1.86, z + 0.5)), V((0, y0 + 1.96, z + 0.95)), 0.06, METAL, W); seatback(P, (0, y0 + 1.93, z + 0.7), 0.5, 0.36, W, LEATHER, SPARE)
    tube(P, V((0, y0 + 0.98, z + 0.55)), V((0, y0 + 0.92, z + 0.95)), 0.035, METAL, W); c = V((0, y0 + 0.9, z + 1.08)); n = V((0, -1, 0.1)); K.lathe(P, c, n, [(-0.03, 0.17), (-0.03, 0.2), (0.03, 0.2), (0.03, 0.16), (-0.03, 0.17)], METAL, W, 6, g=lambda j, k: (0.3, 0.7, 1, 0.6, 0.3)[j])
    for k in range(3): a = TAU * k / 6 + 0.52; d = V((math.cos(a), 0, math.sin(a))); tube(P, c - d * 0.17, c + d * 0.17, 0.014, METAL, W, sides=5)
    for s in (1, -1): tube(P, V((0.1 * s, y0 + 1.05, z + 0.62)), V((0.34 * s, y0 + 1.12, z + 0.86)), 0.03, METAL, W); tube(P, V((0.34 * s, y0 + 1.12, z + 0.86)), V((0.46 * s, y0 + 1.16, z + 0.9)), 0.045, LEATHER, W)
    for a, b in ((0.1, 0.17), (0.25, 0.33), (0.41, 0.49)): K.lathe(T, V((0, y0, z)), Y, [(a - 0.01, a * 0.5), (a, a * 0.56 + 0.014), (b, b * 0.56 + 0.014), (b + 0.01, b * 0.5)], CLOTH, W, 10, g=lambda j, k: 0.85)
    n = V((0, -1, 0.18)).normalized(); u = V((0, 0.18, 1)).normalized(); c = V((0, y0 + 1.93, z + 0.7)) + u * 0.5
    for k in range(5):
        for s in (1, -1): h = -0.2 + 0.1 * k; wd = 0.25 - abs(h) * 0.35; path(T, [c + X * s * wd + u * (h + 0.05) + n * 0.09, c + X * s * wd * 0.5 + u * h + n * 0.135, c + X * s * 0.02 + u * (h - 0.05) + n * 0.145], [0.012, 0.024, 0.0], n, DARK, W, 0.5, 5, 0.1, 0.1)
    return dict(seat=(0, y0 + 1.5, z + 0.76), flame=(0, y0 + 2.8, z), hover=0.09, rattle=0.008)

def shark(P):
    # The X-53: a long hull of dull steel plates, the nose painted for a shark's, two seats on brass blocks, blue fins, a green fire.
    z, y0 = 0.8, -2.1
    nose(P, [(0, 0.01, METAL, 0.95), (0.25, 0.14, METAL, 0.85), (0.6, 0.3, METAL, 0.75), (0.95, 0.42, CLOTH, 0.5), (0.97, 0.48, CLOTH, 0.95), (1.12, 0.48, CLOTH, 0.6), (1.12, 0.44, METAL, 0.8), (1.7, 0.47, METAL, 0.65), (1.7, 0.455, METAL, 0.85), (2.3, 0.45, METAL, 0.6), (2.3, 0.435, METAL, 0.85), (2.85, 0.38, METAL, 0.55), (2.85, 0.42, CLOTH, 0.95), (3.0, 0.41, CLOTH, 0.6), (3.0, 0.34, TRIM, 0.8), (3.35, 0.29, TRIM, 0.5), (3.4, 0.24, DARK, 0.3), (3.2, 0.14, DARK, 0.1)], W, z, y0, 14)
    for s in (1, -1):
        L = [V((0.02 * s, y0 + 0.16, z - 0.09)), V((0.14 * s, y0 + 0.36, z - 0.13)), V((0.26 * s, y0 + 0.62, z - 0.14)), V((0.37 * s, y0 + 0.86, z - 0.04))]; path(P, L, [0.02, 0.055, 0.075, 0.0], X, DARK, W, 0.5, 7, 0.05, 0.05)
        for k in range(7):
            t = 0.08 + 0.125 * k; i = min(int(t * 3), 2); p = L[i].lerp(L[i + 1], t * 3 - i) + X * s * 0.03
            for e in (1, -1): path(P, [p + Z * 0.06 * e, p + X * s * 0.012 + Z * 0.0 + Y * 0.03], [0.035, 0.0], X, FLEECE, W, 0.5, 5, 0.95, 0.8)
        c = V((0.285 * s, y0 + 0.62, z + 0.13)); ball(P, c, 0.055, FLEECE, W, (0.6, 1.2, 0.9), None, 9, 6, 1.0); ball(P, c + V((0.03 * s, -0.01, 0)), 0.026, DARK, W, (0.6, 1, 1), None, 7, 5, 0.05); path(P, [c + V((0.01 * s, -0.12, 0.02)), c + V((0.035 * s, 0, 0.085)), c + V((0.05 * s, 0.13, 0.13))], [0.02, 0.035, 0.01], X, METAL, W, 0.8, 6, 0.5, 0.5)
        for k in range(3): p = V((0.40 * s, y0 + 0.86 + 0.05 * k, z + 0.06)); path(P, [p + Z * 0.13, p + Y * 0.03, p - Z * 0.13], [0.0, 0.016, 0.0], X, DARK, W, sides=4, g0=0.1, g1=0.1)
        fin(P, (0.4 * s, y0 + 1.35, z - 0.12), (0.4 * s, y0 + 1.75, z - 0.12), (0.82 * s, y0 + 1.72, z - 0.42), (0.74 * s, y0 + 2.02, z - 0.4), 0.03, CLOTH, W, METAL); path(P, bezier(V((0.3 * s, y0 + 2.55, z - 0.25)), V((0.5 * s, y0 + 2.7, z - 0.35)), V((0.55 * s, y0 + 2.9, z - 0.38)), V((0.55 * s, y0 + 3.2, z - 0.4)), 6), [0.07, 0.08, 0.09, 0.09, 0.1, 0.11], X, TRIM, W, sides=9, g0=0.8, g1=0.8); K.lathe(P, V((0.4 * s, y0 + 2.72, z + 0.2)), X * s, [(-0.05, 0.05), (0.05, 0.09), (0.08, 0.05), (0.09, 0.001)], TRIM, W, 10)
        path(P, [V((0.455 * s, y0 + 1.1, z + 0.02)), V((0.48 * s, y0 + 1.7, z + 0.02)), V((0.44 * s, y0 + 2.85, z + 0.02))], [0.035] * 3, X, CLOTH, W, sides=6, g0=0.7, g1=0.7)
    fin(P, (0, y0 + 0.98, z + 0.44), (0, y0 + 1.35, z + 0.44), (0, y0 + 1.2, z + 0.86), (0, y0 + 1.42, z + 0.82), 0.05, CLOTH, W, METAL)
    for a in (90, 30, 150, 270, 210, 330): d = V((math.cos(rad(a)), 0, math.sin(rad(a)))); c = V((0, y0, z)); fin(P, c + d * 0.38 + Y * 2.8, c + d * 0.34 + Y * 3.25, c + d * 0.78 + Y * 3.2, c + d * 0.62 + Y * 3.6, 0.028, CLOTH, W, METAL)
    for y in (1.78, 2.42): box(P, V((0, y0 + y, z + 0.47)), X, Y, Z, 0.24, 0.22, 0.09, TRIM, W, 0.85); cushion(P, V((0, y0 + y - 0.02, z + 0.55)), Z, FWD, 0.23, 0.22, 0.09, LEATHER, W); tube(P, V((0, y0 + y + 0.2, z + 0.5)), V((0, y0 + y + 0.25, z + 0.82)), 0.04, METAL, W); seatback(P, (0, y0 + y + 0.22, z + 0.66), 0.34, 0.23, W, METAL, LEATHER)
    for k in range(12): a = TAU * k / 12; rivet(P, [(V((math.cos(a) * r, y0 + y, z + math.sin(a) * r)), Z) for y, r in ((1.04, 0.485), (2.92, 0.42))], 0.022, TRIM)
    flame(P, V((0, y0 + 3.3, z)), Y, 0.95, 0.22, [('flame', 1.0)]); return dict(seat=(0, y0 + 1.72, z + 0.63), flame=(0, y0 + 3.3, z), hover=0.09, rattle=0.006)

# ---- The engineers' flying machines ----
def copter(P):
    T = P.more = Part('tack_turbo')   # (the Turbo-Charged one's paint: a jagged band round the nose and each drum)
    z, y0 = 1.12, -1.75
    nose(P, [(0, 0.01, SPARE, 1.0), (0.08, 0.1, METAL, 0.9), (0.14, 0.13, SPARE, 0.9), (0.24, 0.2, METAL, 0.7), (0.3, 0.24, DARK, 0.3), (0.3, 0.4, LEATHER, 0.9), (0.42, 0.44, LEATHER, 0.6), (0.42, 0.42, METAL, 0.8), (0.75, 0.6, METAL, 0.7), (0.78, 0.61, METAL, 0.85), (1.15, 0.64, METAL, 0.7), (1.17, 0.67, METAL, 0.95), (1.27, 0.66, METAL, 0.6), (1.8, 0.55, METAL, 0.45), (2.4, 0.33, METAL, 0.4), (2.42, 0.36, TRIM, 0.9), (2.52, 0.34, TRIM, 0.6), (3.0, 0.16, LEATHER, 0.5), (3.02, 0.01, LEATHER, 0.3)], W, z, y0, 12)
    K.lathe(T, V((0, y0, z)), Y, [(0.41, 0.4), (0.42, 0.44), (0.75, 0.615), (0.76, 0.58)], CLOTH, W, 12, g=lambda j, k: 0.7)
    for k in range(14): a = TAU * k / 14; d = V((math.cos(a), 0, math.sin(a))); box(P, V((0, y0 + 0.35, z)) + d * 0.41, Y, d.cross(Y), d, 0.06, 0.06, 0.05, LEATHER, W, 0.8); path(T, [V((0, y0 + 0.74, z)) + d * 0.6, V((0, y0 + 0.9, z)) + d * 0.635, V((0, y0 + 1.06, z)) + d * 0.65], [0.13, 0.075, 0.0], d, CLOTH, W, 0.14, 5, 0.75, 0.6); rivet(P, [(V((0, y0 + 1.22, z)) + d * 0.675, d)], 0.026, METAL)
    # a cockpit let into the top, its screen in two panes, a tall padded seat with a wooden back
    ring(P, V((0, y0 + 1.72, z + 0.5)), V((0, 0.12, 1)), 0.4, 0.05, LEATHER, W, 14, 0.75)
    for s in (1, -1): fin(P, (0.02 * s, y0 + 1.12, z + 0.6), (0.36 * s, y0 + 1.32, z + 0.52), (0.02 * s, y0 + 1.3, z + 1.0), (0.24 * s, y0 + 1.42, z + 0.88), 0.012, FLEECE, W, DARK)
    c = V((0, y0 + 2.12, z + 0.72)); n = V((0, -1, 0.12)).normalized(); vs, gs, pp = [], [], []; out = [(-0.36, -0.45), (-0.4, 0.2), (-0.24, 0.52), (0.24, 0.52), (0.4, 0.2), (0.36, -0.45)]; m = 6
    for k, o, g, pid in ((1.0, -0.12, 0.2, METAL), (1.05, 0.0, 0.7, METAL), (0.96, 0.05, 1.0, METAL), (0.8, 0.03, 0.4, LEATHER), (0.5, 0.05, 0.75, LEATHER)): vs += [c + (X * x + V((0, 0.12, 1)).normalized() * y) * k + n * o for x, y in out]; gs += [g] * m; pp += [pid] * m
    P.add(vs, [(r * m + i, r * m + (i + 1) % m, r * m + m + (i + 1) % m, r * m + m + i) for r in range(4) for i in range(m)] + [tuple(range(4 * m, 5 * m)), tuple(reversed(range(m)))], pp, gs, W)
    cushion(P, V((0, y0 + 1.72, z + 0.44)), Z, FWD, 0.28, 0.3, 0.12, LEATHER, W); K.lathe(P, V((-0.36, y0 + 2.36, z + 0.62)), X, [(0, 0.03), (0, 0.13), (0.72, 0.13), (0.72, 0.03)], FLEECE, W, 12, g=lambda j, k: 0.4 + 0.4 * max(0, math.sin(TAU * k / 12 + 1)))
    for s in (1, -1):   # the turbines: a drum on two struts either side, a little rotor on top, blue fire beneath
        q = V((1.22 * s, y0 + 1.7, z)); bn = 'rotor.L' if s > 0 else 'rotor.R'
        K.lathe(P, q - Z * 0.52, Z, [(0, 0.2), (0.06, 0.27), (0.14, 0.3), (0.14, 0.34), (0.66, 0.38), (0.68, 0.41)], SPARE, W, 14, g=lambda j, k: (0.3, 0.5, 0.8, 0.75, 0.55, 0.9)[j]); K.lathe(P, q + Z * 0.16, Z, [(0, 0.41), (0.2, 0.4)], SPARE, W, 14, g=lambda j, k: 0.75); K.lathe(T, q + Z * 0.3, Z, [(0, 0.4), (0.0, 0.42), (0.1, 0.415), (0.1, 0.39)], CLOTH, W, 14, g=lambda j, k: 0.8); K.lathe(P, q + Z * 0.36, Z, [(0, 0.4), (0.02, 0.43), (0.1, 0.4), (0.16, 0.22), (0.17, 0.001)], SPARE, W, 14, g=lambda j, k: (0.5, 0.95, 0.7, 0.4, 0.3)[j])
        for k in range(8): a = TAU * k / 8; d = V((math.cos(a), math.sin(a), 0)); path(T, [q + d * 0.41 + Z * 0.36, q + d * 0.415 + Z * 0.22, q + d * 0.41 + Z * 0.1], [0.15, 0.09, 0.0], d, CLOTH, W, 0.12, 5, 0.8, 0.6)
        tube(P, q + Z * 0.5, q + Z * 0.6, 0.05, METAL, [(bn, 1.0)]); K.lathe(P, q + Z * 0.58, Z, [(0, 0.08), (0.06, 0.07), (0.16, 0.001)], METAL, [(bn, 1.0)], 10)
        for k in range(4): a = TAU * k / 4; d = V((math.cos(a), math.sin(a), 0)); t = V((-math.sin(a), math.cos(a), 0.35)); path(P, [q + Z * 0.6 + d * 0.06, q + Z * 0.61 + d * 0.3, q + Z * 0.61 + d * 0.56], [0.05, 0.08, 0.06], t.cross(d), METAL, [(bn, 1.0)], 0.15, 6, 0.8, 0.95)
        flame(P, q - Z * 0.5, -Z, 0.42, 0.17, [('flame', 1.0)], 5)
        for dy, dz in ((-0.25, 0.1), (0.2, -0.12)): tube(P, V((0.45 * s, y0 + 1.7 + dy, z + dz)), q + V((-0.3 * s, dy * 0.5, dz * 0.5)), 0.045, LEATHER, W); tube(P, V((0.45 * s, y0 + 1.7 + dy, z - 0.2 + dz)), q + V((-0.32 * s, dy * 0.5, dz * 0.5)), 0.03, METAL, W)
        # skids, turned up at the toe
        path(P, [V((0.58 * s, y0 + 0.45, 0.3)), V((0.58 * s, y0 + 0.62, 0.12)), V((0.58 * s, y0 + 0.95, 0.05)), V((0.58 * s, y0 + 1.9, 0.05)), V((0.58 * s, y0 + 2.6, 0.07))], [0.06, 0.12, 0.14, 0.12, 0.09], Z, LEATHER, W, 0.35, 8, 0.8, 0.6); path(P, [V((0.58 * s, y0 + 0.36, 0.42)), V((0.58 * s, y0 + 0.52, 0.2)), V((0.58 * s, y0 + 0.9, 0.07))], [0.04, 0.15, 0.16], Z, METAL, W, 0.4, 8, 0.9, 0.7)
        for y1, y2 in ((0.95, 1.0), (1.95, 1.85)): tube(P, V((0.3 * s, y0 + y2, z - 0.48)), V((0.58 * s, y0 + y1, 0.08)), 0.045, METAL, W); tube(P, V((0.32 * s, y0 + y2, z - 0.42)), V((0.42 * s, y0 + (y1 + y2) / 2, z - 0.72)), 0.07, TRIM, W)
        fin(P, (0.12 * s, y0 + 2.62, z + 0.05), (0.1 * s, y0 + 2.95, z + 0.05), (0.72 * s, y0 + 2.78, z + 0.1), (0.68 * s, y0 + 3.05, z + 0.1), 0.02, FLEECE, W, LEATHER)
        path(P, bezier(V((0.42 * s, y0 + 2.0, z + 0.25)), V((0.6 * s, y0 + 2.2, z + 0.3)), V((0.62 * s, y0 + 2.4, z + 0.42)), V((0.6 * s, y0 + 2.62, z + 0.56)), 6), [0.075, 0.07, 0.07, 0.07, 0.085, 0.1], X, METAL, W, sides=8, g0=0.7, g1=0.8)
    fin(P, (0, y0 + 2.5, z + 0.25), (0, y0 + 2.95, z + 0.12), (0, y0 + 2.85, z + 1.15), (0, y0 + 3.12, z + 1.1), 0.03, FLEECE, W, LEATHER)
    return dict(seat=(0, y0 + 1.72, z + 0.56), spin={'rotor.L': ((1.22, y0 + 1.7, z), Z), 'rotor.R': ((-1.22, y0 + 1.7, z), Z)}, flame=(0, y0 + 1.7, z - 0.5), hover=0.05, rattle=0.01)

# ---- The tailors' carpets ----
def carpet(P):
    HX, HY = 1.02, 1.5; nx, ny = 14, 22; z0 = 0.62
    bones_ = [('b1', -1.5), ('b2', -0.75), ('body', 0.0), ('b4', 0.75), ('b5', 1.5)]
    def wt(y):
        for (a, p), (b, q) in zip(bones_, bones_[1:]):
            if p <= y <= q: t = sm((y - p) / (q - p)); return [(a, 1 - t), (b, t)]
        return [(bones_[0][0] if y < 0 else bones_[-1][0], 1.0)]
    top = lambda x, y: z0 + 0.13 * abs(x / HX) ** 3 + 0.22 * max(0, (abs(y) - 0.85) / 0.65) ** 2
    def sheet(hx, hy, up_, pid, g, dn=0.0):
        vs = [V((hx * (2 * i / nx - 1), hy * (2 * j / ny - 1), 0)) for j in range(ny + 1) for i in range(nx + 1)]; vs = [V((v.x, v.y, top(v.x, v.y) + up_)) for v in vs]; P.add(vs, [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i)[::1 if not dn else -1] for j in range(ny) for i in range(nx)], pid, g, [wt(v.y) for v in vs])
    sheet(HX, HY, 0.0, TRIM, 0.75); sheet(HX * 0.86, HY * 0.9, 0.018, CLOTH, 0.55); sheet(HX, HY, -0.045, LEATHER, 0.35, 1)
    edge = [V((HX * a, HY * b, 0)) for a, b in [(-1 + 2 * k / 12, -1) for k in range(13)] + [(1, -1 + 2 * k / 18) for k in range(1, 19)] + [(1 - 2 * k / 12, 1) for k in range(1, 13)] + [(-1, 1 - 2 * k / 18) for k in range(1, 19)]]; pts = [V((p.x, p.y, top(p.x, p.y) - 0.02)) for p in edge]
    path(P, pts, [0.042] * len(pts), Z, TRIM, [wt(p.y) for p in pts], sides=7, g0=0.85, g1=0.85, cap=False)
    def vine(pts, r, w0=TRIM): q = [V((x, y, top(x, y) + 0.028)) for x, y in pts]; path(P, q, [r * k for k in ([0.6] + [1.0] * (len(q) - 3) + [0.7, 0.3])], Z, w0, [wt(p.y) for p in q], 0.35, 5, 0.75, 0.75)
    for sx in (1, -1):   # the pattern: great curling leaves mirrored in each quarter round a medallion
        for sy in (1, -1):
            for (cx, cy), r0, a0, turns, r in (((0.42, 0.92), 0.27, 200, 1.25, 0.035), ((0.5, 0.36), 0.2, 80, -1.2, 0.03)):
                vine([(sx * (cx + math.cos(rad(a0) + TAU * turns * t) * r0 * (1 - 0.78 * t)), sy * (cy + math.sin(rad(a0) + TAU * turns * t) * r0 * (1 - 0.78 * t))) for t in [k / 21 for k in range(22)]], r * 1.15)
            vine([(sx * x, sy * y) for x, y in ((0.03, 0.5), (0.1, 0.68), (0.06, 0.88), (0.12, 1.05), (0.28, 1.2), (0.5, 1.22), (0.66, 1.12))], 0.034); vine([(sx * x, sy * y) for x, y in ((0.74, 1.2), (0.72, 0.9), (0.76, 0.65), (0.7, 0.4), (0.74, 0.2), (0.72, 0.05))], 0.026)
    vine([(math.cos(TAU * k / 20) * 0.27, math.sin(TAU * k / 20) * 0.34) for k in range(21)], 0.032); vine([(math.cos(TAU * k / 14) * 0.12, math.sin(TAU * k / 14) * 0.16) for k in range(15)], 0.03)
    for sx in (1, -1):   # a round lantern hung from each corner
        for sy in (1, -1):
            w = wt(HY * sy); c = V((HX * sx, HY * sy, top(HX, HY))); d = V((sx * 0.7, sy * 0.7, 0)); a = c + d * 0.17 + Z * 0.02; tube(P, c, a, 0.035, DARK, w); q = a - Z * 0.17; ball(P, q, 0.125, GEM, w, (1, 1, 1.05), None, 10, 7, 0.9)
            for k in range(3): e = V((math.cos(TAU * k / 6), math.sin(TAU * k / 6), 0)); ring(P, q, e, 0.128, 0.012, DARK, w, 12, 0.5)
            disc(P, q + Z * 0.11, Z, 0.05, 0.05, DARK, w, 8, 0.6)
    q = lambda s, y=1.16: V((0.4 * s, y, top(0.4, y) + 0.14)); w = wt(1.16); K.lathe(P, q(-1), X, [(-0.02, 0.02), (0.02, 0.1), (0.1, 0.14), (0.7, 0.14), (0.78, 0.1), (0.82, 0.02)], SPARE, w, 14, g=lambda j, k: 0.45 + 0.4 * max(0, math.sin(TAU * k / 14 + 1.5)))   # a bolster with tasselled ends
    for s in (1, -1): p = q(s) + X * s * 0.03; ball(P, p, 0.05, TRIM, w, g=0.9); path(P, [p, p + V((0.09 * s, 0, -0.01)), p + V((0.2 * s, 0, -0.06))], [0.03, 0.05, 0.035], Y, TRIM, w, sides=7, g0=0.8, g1=0.5); ring(P, q(s * 0.7), X, 0.142, 0.016, TRIM, w, 14, 0.9)
    return dict(seat=(0, 0.1, z0 + 0.05), waves=[('b1', -1.5), ('b2', -0.75), ('b4', 0.75), ('b5', 1.5)], hover=0.05)

def broom(P):
    # A crooked branch of a staff, leather bound where it's held, straw lashed on in a rope ring, a pale witch light round it.
    L = [V((0, -1.55, 1.2)), V((0.02, -1.3, 1.08)), V((0.0, -1.0, 0.92)), V((-0.03, -0.65, 0.84)), V((0.03, -0.3, 0.86)), V((0.02, 0.0, 0.84)), V((-0.05, 0.3, 0.76)), V((0.03, 0.62, 0.74)), V((0.0, 0.95, 0.78)), V((0, 1.15, 0.8))]
    path(P, L, [0.09, 0.14, 0.12, 0.1, 0.085, 0.075, 0.07, 0.072, 0.07, 0.07], X, LEATHER, W, sides=9, g0=0.9, g1=0.5); ball(P, L[0], 0.1, LEATHER, W, (1, 0.9, 1.05), None, 9, 6, 0.9)
    for k in range(7): t = 2.9 + 0.33 * k; i = int(t); p = L[i].lerp(L[i + 1], t - i); ring(P, p, L[i + 1] - L[i] + V((0.25 * (-1) ** k, 0, 0.12)), 0.09, 0.03, SPARE, W, 10, 0.8)
    for p, d in ((L[2], V((0.5, 0.3, 0.6))), (L[6], V((-0.7, 0.4, 0.3)))): path(P, [p, p + d * 0.16, p + d * 0.24 + Z * 0.05], [0.045, 0.03, 0.0], X, LEATHER, W, sides=6, g0=0.7, g1=0.9)
    for y, r in ((1.06, 0.16), (1.13, 0.175), (1.2, 0.165)): ring(P, V((0, y, 0.8)), Y, r - 0.03, 0.045, TRIM, W, 14, 0.85)
    ring(P, V((0, 1.34, 0.8)), Y, 0.2, 0.03, METAL, W, 14, 0.8)
    for row, n, r, ln in ((0, 16, 0.3, 0.95), (1, 11, 0.19, 1.05), (2, 6, 0.08, 1.1)):
        for k in range(n):
            a = TAU * (k + 0.5 * row) / n; d = V((math.cos(a), 0, math.sin(a))); l = ln * R.uniform(0.85, 1.1); b = V((0, 1.12, 0.8)); path(P, [b + d * 0.06, b + d * (0.12 + 0.03 * (row == 0)) + Y * l * 0.22, b + d * r * 1.05 + Y * l * 0.6, b + d * r * R.uniform(0.75, 1.15) + Y * l], [0.04, 0.05, 0.062, 0.0], d, FLEECE, W, 0.6, 6, 0.55, 0.95)
    for k in range(5): a = TAU * k / 5; d = V((math.cos(a), 0.2, math.sin(a))); path(P, curve(V((0, 1.5, 0.8)) + d * 0.3, Y + d * 0.25, 0.75, V((d.z, 0, -d.x)) * 0.3, 7), [0.0, 0.03, 0.04, 0.035, 0.025, 0.015, 0.0], d, GEM, [('flame', 1.0)], sides=5, g0=0.9, g1=0.5)
    return dict(seat=(0, -0.12, 0.93), flame=(0, 1.5, 0.8), hover=0.1, rattle=0.0)

def mimiron(P):
    # The V-07-TR-0N's head: a blunt helm of golden plates, brow and jaw, a cyan lamp for either eye, glass over the seat on its
    # crown, a rotor on a mast behind, a thruster to each side at the back.
    z = 1.35; prof = [(-1.0, 0.2, 0.4), (-0.92, 0.5, 0.5), (-0.7, 0.78, 0.6), (-0.35, 0.95, 0.7), (0.05, 1.0, 0.85), (0.4, 0.96, 0.95), (0.62, 0.86, 1.0), (0.66, 0.8, 0.8)]; N = 28
    def r_(a, t):   # (the outline from above: flat of face, square at the cheeks, drawn in behind)
        c, s = math.cos(a), math.sin(a); return 1.0 / (abs(c * 1.12) ** 3.2 + abs(s * (0.86 if s < 0 else 0.8)) ** 3.2) ** (1 / 3.2)
    def at(a, k, o=0.0): h, r, g = prof[k]; q = r_(a, k) * r + o; return V((math.cos(a) * q, math.sin(a) * q * (1 + 0.05 * (k < 3)), z + h))
    vs, gs = [], []
    for k in range(len(prof)): vs += [at(TAU * i / N, k) for i in range(N)]; gs += [prof[k][2]] * N
    P.add(vs, [(k * N + i, k * N + (i + 1) % N, k * N + N + (i + 1) % N, k * N + N + i) for k in range(len(prof) - 1) for i in range(N)] + [tuple(reversed(range(N))), tuple(range(len(vs) - N, len(vs)))], CLOTH, gs, W)
    def band(k0, k1, pid, o, g=0.8, a0=0.0, a1=TAU, n=N):
        q = []; ks = [k0, k1]
        for i in range(n + 1): a = a0 + (a1 - a0) * i / n; b = [at(a, int(k), 0).lerp(at(a, min(int(k) + 1, len(prof) - 1), 0), k % 1) for k in ks]; d = V((math.cos(a), math.sin(a), 0)); q.append([b[0] - d * 0.03, b[0] + d * o, b[1] + d * o, b[1] - d * 0.03])
        P.add([v for r in q for v in r], [(4 * i + j, 4 * i + 4 + j, 4 * i + 5 + j, 4 * i + 1 + j) for i in range(n) for j in range(3)], pid, [x for _ in q for x in (0.3, g, g, 0.3)], W)
    band(6.2, 6.95, METAL, 0.05, 0.9); band(2.6, 3.05, TRIM, 0.05, 0.95); band(5.0, 5.35, TRIM, 0.04, 0.95)
    for k in range(20): a = TAU * k / 20; d = V((math.cos(a), math.sin(a), 0)); rivet(P, [(at(a, 3) + d * 0.045 - Z * 0.04, d), (at(a, 6) + d * 0.06 + Z * 0.025, d)], 0.035)
    # the face: a wedge of a nose under a heavy brow, a slot of a mouth in the jaw
    f = lambda x, y, h: V((x, y, z + h)); yf = -1.18
    P.add([f(-0.15, yf + 0.1, 0.42), f(0.15, yf + 0.1, 0.42), f(0.24, yf, -0.32), f(-0.24, yf, -0.32), f(-0.09, yf - 0.1, 0.34), f(0.09, yf - 0.1, 0.34), f(0.17, yf - 0.26, -0.3), f(-0.17, yf - 0.26, -0.3)], [(0, 4, 7, 3), (1, 2, 6, 5), (0, 1, 5, 4), (3, 7, 6, 2), (4, 5, 6, 7)], CLOTH, [0.5, 0.5, 0.4, 0.4, 1, 1, 0.8, 0.8], W)
    for s in (1, -1): box(P, V((0.34 * s, yf + 0.13, z + 0.47)), V((1, 0.22 * s, 0.1 * s)).normalized(), V((-0.22 * s, 1, 0)).normalized(), Z, 0.36, 0.12, 0.08, CLOTH, W, 0.8)
    # the jaw: a great rounded chin thrust out under the slot of a mouth, its seams riveted
    ball(P, f(0, -0.72, -0.78), 0.62, CLOTH, W, (1.18, 0.92, 0.78), None, 20, 12, 0.6); path(P, [f(math.sin(rad(a)) * 0.8, -0.74 - math.cos(rad(a)) * 0.6, -0.52) for a in range(-80, 81, 16)], [0.07] * 11, Z, TRIM, W, sides=7, g0=0.9, g1=0.9); path(P, [f(math.sin(rad(a)) * 0.78, -0.72 - math.cos(rad(a)) * 0.57, -0.4) for a in range(-60, 61, 15)], [0.055] * 9, Z, DARK, W, sides=6, g0=0.15, g1=0.15)
    for s in (1, -1): path(P, [f(0.3 * s, -0.72 - 0.57 * math.cos(rad(e)) * 0.93, -0.78 + 0.5 * math.sin(rad(e))) for e in (20, 0, -20, -40, -60)], [0.025] * 5, X, TRIM, W, sides=5, g0=0.6, g1=0.4); rivet(P, [(f(0.36 * s, -0.72 - 0.57 * math.cos(rad(e)) * 0.92, -0.78 + 0.5 * math.sin(rad(e))), Z) for e in (12, -8, -28, -48)], 0.03)
    for s in (1, -1):
        n = V((0.62 * s, -0.78, 0.02)).normalized(); hexlamp(P, V((0.6 * s, -1.0, z + 0.1)) + n * 0.1, n, 0.27, frame=TRIM, deep=0.09); K.lathe(P, V((0.6 * s, -1.0, z + 0.1)), n, [(0, 0.44), (0.07, 0.42), (0.09, 0.36)], CLOTH, W, 6, g=lambda j, k: (0.3, 1, 0.6)[j])
        n = V((s, 0.0, 0.05)).normalized(); hexlamp(P, V((0.95 * s, 0.02, z + 0.08)), n, 0.3, frame=TRIM, deep=0.09); K.lathe(P, V((0.88 * s, 0.02, z + 0.08)), n, [(0, 0.5), (0.07, 0.47), (0.09, 0.4)], CLOTH, W, 6, g=lambda j, k: (0.3, 1, 0.6)[j])
        path(P, [V((1.0 * s, 0.5 + math.cos(k * 0.8) * (0.13 - 0.012 * k), z - 0.18 + math.sin(k * 0.8) * (0.13 - 0.012 * k))) for k in range(9)], [0.022] * 9, X, TRIM, W, sides=5, g0=0.95, g1=0.95)
        # the thruster behind: a steel arm to a flat round drum, a cold jet beneath
        q = V((0.86 * s, 1.55, z - 0.42)); tube(P, V((0.45 * s, 0.95, z - 0.1)), q + Z * 0.18, 0.11, METAL, W, 0.08); ball(P, V((0.5 * s, 0.98, z - 0.1)), 0.18, METAL, W, g=0.7); K.lathe(P, q, Z, [(-0.22, 0.05), (-0.18, 0.2), (-0.04, 0.4), (0.04, 0.42), (0.14, 0.32), (0.2, 0.12), (0.2, 0.001)], CLOTH, W, 16, g=lambda j, k: (0.2, 0.4, 0.7, 1, 0.8, 0.6, 0.5)[j]); ring(P, q, Z, 0.42, 0.03, METAL, W, 16, 0.9); flame(P, q - Z * 0.2, -Z, 0.4, 0.13, [('flame', 1.0)], 5)
    # on the crown: a well with a rail and panes of glass before the seat
    ring(P, V((0, -0.12, z + 0.68)), Z, 0.66, 0.06, METAL, W, 18, 0.85); disc(P, V((0, -0.12, z + 0.645)), Z, 0.62, 0.05, DARK, W, 18, 0.3); cushion(P, V((0, 0.02, z + 0.66)), Z, FWD, 0.3, 0.34, 0.12, LEATHER, W); box(P, V((0, 0.44, z + 0.92)), X, V((0, 0.2, 1)).normalized(), V((0, 1, -0.2)).normalized(), 0.3, 0.3, 0.06, LEATHER, W, 0.85)
    for k in range(5):
        a0, a1 = rad(198 + 29 * k), rad(198 + 29 * (k + 1)); p = lambda a, r, h: V((math.cos(a) * r, -0.12 + math.sin(a) * r, z + 0.7 + h)); fin(P, p(a0, 0.66, 0), p(a1, 0.66, 0), p(a0, 0.52, 0.34), p(a1, 0.52, 0.34), 0.012, SPARE, W, METAL)
    q = V((0, 0.82, z + 0.6)); w = [('rotor', 1.0)]; K.lathe(P, q, Z, [(0, 0.16), (0.1, 0.15), (0.14, 0.09)], CLOTH, W, 10); tube(P, q, q + Z * 1.25, 0.05, METAL, W); [ring(P, q + Z * (0.35 + 0.22 * k), Z, 0.05, 0.03, GEM if k % 2 else TRIM, W, 10, 0.9) for k in range(4)]; K.lathe(P, q + Z * 1.22, Z, [(0, 0.06), (0.03, 0.14), (0.12, 0.13), (0.18, 0.05), (0.19, 0.001)], TRIM, w, 10)
    for k in range(4): a = TAU * k / 4 + 0.4; d = V((math.cos(a), math.sin(a), 0)); t = V((-math.sin(a), math.cos(a), 0)); m = q + Z * 1.29; path(P, [m + d * 0.1, m + d * 0.5, m + d * 1.2, m + d * 1.5], [0.04, 0.08, 0.12, 0.07], (t * 0.25 + Z).normalized(), METAL, w, 0.15, 6, 0.7, 0.9); path(P, [m + d * 1.05, m + d * 1.3, m + d * 1.54], [0.11, 0.135, 0.09], (t * 0.25 + Z).normalized(), TRIM, w, 0.2, 6, 0.9, 1.0)
    return dict(seat=(0, -0.05, z + 0.76), spin={'rotor': (tuple(q), Z)}, flame=(0, 1.55, z - 0.6), hover=0.06, rattle=0.006)

FORMS = dict(bike=bike, rocket=rocket, shark=shark, copter=copter, carpet=carpet, broom=broom, mimiron=mimiron)

def rigged(m):
    arm = bpy.data.armatures.new('rig'); rig = bpy.data.objects.new('rig', arm); bpy.context.scene.collection.objects.link(rig); bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT')
    def add(n, p, par=None): b = arm.edit_bones.new(n); b.head = V(p); b.tail = V(p) + Y * 0.3; b.parent = arm.edit_bones.get(par) if par else None
    add('root', (0, 0, 0)); add('body', (0, 0, 0.6), 'root')
    for n, (p, _) in m.get('spin', {}).items(): add(n, p, 'body')
    if 'flame' in m: add('flame', m['flame'], 'body')
    for n, y in m.get('waves', []): add(n, (0, y, 0.62), 'body')
    bpy.ops.object.mode_set(mode='OBJECT'); return rig

def moved(rig, m, name, n, run):
    """Two loops: ticking over, and off at speed (wheels and blades going round, the hull trembling, a carpet rolling in waves)."""
    act = bpy.data.actions.new(name); rig.animation_data_create(); rig.animation_data.action = act; pb = rig.pose.bones
    for b in pb: b.rotation_mode = 'QUATERNION'
    keys = 16
    for i in range(keys + 1):
        f = 1 + n * i / keys; t = i / keys; b = pb['body']; h = m.get('hover', 0); s_ = m.get('rattle', 0); j = 1.0 if run else 0.6
        b.location = V((0, 0, h * math.sin(TAU * t) + s_ * j * math.sin(TAU * t * 4))); b.rotation_quaternion = Quaternion(X, (0.035 if run else 0.015) * math.sin(TAU * t + 1) * (h > 0) - (0.07 if run and h else 0)) @ Quaternion(Y, 0.02 * math.sin(TAU * t) + s_ * 0.5 * math.sin(TAU * 3 * t))
        b.keyframe_insert('location', frame=f); b.keyframe_insert('rotation_quaternion', frame=f)
        for k, (p, ax) in m.get('spin', {}).items():
            wheel = ax == X; r = (3 if wheel else 4) * t * TAU if run else (0 if wheel else 2 * t * TAU); pb[k].rotation_quaternion = Quaternion(ax, r * (-1 if wheel else 1)); pb[k].keyframe_insert('rotation_quaternion', frame=f)
        if 'flame' in m: k = 1 + (0.14 if run else 0.08) * math.sin(TAU * t * 4) + (0.25 if run else -0.1); pb['flame'].scale = (k ** 0.5, k, k ** 0.5) if m['flame'][1] > 0.9 and abs(m['flame'][2] - 0.8) < 0.2 else (k ** 0.5, k ** 0.5, k); pb['flame'].keyframe_insert('scale', frame=f)
        for k, y in m.get('waves', []): q = TAU * t * (2 if run else 1) - y * 1.5; a = 0.09 if run else 0.05; pb[k].location = V((0, 0, a * abs(y) * math.sin(q))); pb[k].rotation_quaternion = Quaternion(X, a * 1.3 * math.cos(q) * (-1)); pb[k].keyframe_insert('location', frame=f); pb[k].keyframe_insert('rotation_quaternion', frame=f)
    for fc in act.layers[0].strips[0].channelbags[0].fcurves:
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR' if fc.data_path.startswith('pose.bones["rotor') or 'front' in fc.data_path or 'rear' in fc.data_path else 'BEZIER'
    act.use_fake_user = True; rig.animation_data.action = None
    for b in pb: b.location = (0, 0, 0); b.rotation_quaternion = (1, 0, 0, 0); b.scale = (1, 1, 1)

if __name__ == '__main__':
    out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
    for form in sys.argv[2:] or FORMS:
        bpy.ops.wm.read_factory_settings(use_empty=True); K.scene = bpy.context.scene; bpy.context.scene.render.fps = 24; P = Part('coat'); m = FORMS[form](P); rig = K.rig = rigged(m); moved(rig, m, 'Idle', 48, False); moved(rig, m, 'Run', 24, True)
        T = getattr(P, 'more', None); o = lit(P, [P], 0.6); o.name = o.data.name = 'coat'; os_ = [o] + ([lit(T, [P, T], 0.6)] if T else []); [K.bind(q) for q in os_]; print(f'{form}: tris {K.tris(o)} seat {m["seat"]}')
        bpy.ops.wm.save_as_mainfile(filepath=f'{out}/mount_{form}.blend'); bpy.ops.object.select_all(action='DESELECT'); rig.select_set(True); [q.select_set(True) for q in os_]
        bpy.ops.export_scene.gltf(filepath=f'{out}/mount_{form}.glb', export_format='GLB', use_selection=True, export_animation_mode='ACTIONS', export_skins=True)
