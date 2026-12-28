# The rare mounts' own bodies, for mounts.py: two beasts no mob of ours is, each grown in the tack's own colours (mounts.py:
# which part across, how light up), so one model is any colour the game paints it and needs no picture of its own.
#   bones  the undead's warhorse, on the horse's rig: a long bare skull under two tall ringed horns, a gaunt hide over ribs
#          and spine, ragged fetlocks, eyes and hooves alight
#   tank   the silithids' great war beast, on the drone's rig: a low beaked head on a neck of lapped plates, two armoured
#          forearms, four long black blades to stand on, wing cases raised behind the saddle
import bpy, math, random
import elemkit as K
from elemkit import blob
from mountkit import *
CLOTH, TRIM, LEATHER, METAL, DARK, GEM, FLEECE = range(7)
R = random.Random(11)

def solid(part, name, blobs, pid, w, g=0.5, voxel=0.035, ratio=0.07, res=0.04, smooth=4, floor=None):
    """Metaballs run into one smooth skin of one colour. blobs: (centre, r, sx, sy, sz[, turn]); w: weights, or f(p); g: a number or f(p)."""
    mb, o = K.family(name, res)
    for c, r, *sq in blobs: blob(mb, V(c), r, *sq)
    bpy.context.view_layer.update(); o = K.to_mesh(o, name, voxel, ratio, smooth); me = o.data
    vs = [v.co.copy() if floor is None or v.co.z > floor else V((v.co.x, v.co.y, floor)) for v in me.vertices]; call = lambda f, p: f(p) if callable(f) else f
    part.add(vs, [tuple(p.vertices) for p in me.polygons], pid, [call(g, p) for p in vs], [call(w, p) for p in vs]); bpy.data.objects.remove(o)
def near_bones(names, power=4, keep=3):
    segs = [(n, *K.seg(n)) for n in names]
    def f(p):
        d = sorted(((1 / max(K.dist_seg(p, a, b), 0.02) ** power, n) for n, a, b in segs), reverse=True)[:keep]; t = sum(k for k, _ in d); return [(n, k / t) for k, n in d]
    return f
def rope(a, b, ra, rb, n=6, sx=1.0, **_): a, b = V(a), V(b); return [(a.lerp(b, i / (n - 1)), ra + (rb - ra) * i / (n - 1), sx, 1, 1) for i in range(n)]
def ridged(part, pts, r, pid, w, rings, lo=0.35, hi=0.95, sides=9):
    """A horn, ringed: fat pale rings and thin dark ones by turns, to a pale point."""
    n = len(pts); f = lambda i: r * (1 - i / (n - 1)) ** 0.7
    for i in range(n - 1): pale = i % 2 == 0 or i > n - 5; path(part, [pts[i], pts[i].lerp(pts[i + 1], 0.5), pts[i + 1]], [f(i) * (1.05 if pale else 0.88), f(i) * (1.14 if pale else 0.86), f(i + 1) * (1.05 if pale else 0.88) if i < n - 2 else 0.0], X, pid if pale else DARK, w, sides=sides, g0=hi if pale else 0.45, g1=hi if pale else 0.45)

def bones(rig, horned=True):
    """horned: the rare ones' ringed horns and lank mane; without, the Forsaken's own: a bare brow and a mane of cold fire."""
    P = Part('coat'); H = K.seg('Head')[0]; HF = V((0, -0.62, -0.78)).normalized(); UP = HF.cross(X); UP = UP if UP.z > 0 else -UP; HS = 1.3; HW = [('Head', 1.0)]
    hp = lambda f, x, u: H + (HF * f + X * x + UP * u) * HS; HQ = Y.rotation_difference(HF)
    trunk = ['Back', 'Torso', 'Torso2', 'Torso3', 'Neck1', 'Neck2', 'Neck3', 'FrontUpperLeg.L', 'FrontUpperLeg.R', 'BackLeg.L', 'BackLeg.R', 'BackUpperLeg.L', 'BackUpperLeg.R']
    # The hide, shrunk on to the bones: a tucked belly, a neck thin enough to show the bones of it.
    B_ = [((0, 1.12, 2.88), 0.56, 1.0, 1.0, 0.95), ((0, 0.5, 2.78), 0.5, 1.0, 1.15, 0.9), ((0, -0.2, 2.66), 0.58, 1.0, 1.1, 1.05), ((0, -0.95, 2.68), 0.64, 0.95, 0.95, 1.08), ((0, -1.1, 3.1), 0.34, 0.8, 1.5, 0.8), ((0, -1.55, 2.5), 0.4, 1.0, 0.9, 1.05)]
    B_ += rope((0, -1.35, 2.95), (0, -2.42, 4.05), 0.4, 0.2, 9, 0.62)
    for s in (1, -1): B_ += [((0.33 * s, -1.18, 2.45), 0.42, 0.7, 1.0, 1.35), ((0.35 * s, 1.08, 2.55), 0.5, 0.74, 1.1, 1.25)] + rope((0.42 * s, -1.33, 2.0), (0.42 * s, -1.4, 1.3), 0.22, 0.13) + rope((0.42 * s, 1.08, 2.0), (0.42 * s, 1.8, 1.45), 0.28, 0.14)
    solid(P, 'hide', B_, DARK, near_bones(trunk), lambda p: 0.55 + 0.2 * sm((p.z - 2.2) / 1.2), ratio=0.055)
    for y in [-0.9 + 0.3 * i for i in range(6)]:  # (ribs, standing out through it)
        for s in (1, -1):
            pts = [V((s * 0.66 * math.sin(math.radians(a)) * (1 - 0.03 * abs(y)), y + 0.12 * math.sin(math.radians(a)), 2.68 + 0.62 * math.cos(math.radians(a)))) for a in (12, 40, 68, 96, 124, 148)]
            path(P, pts, [0.05, 0.07, 0.07, 0.065, 0.055, 0.0], Y, FLEECE, [('Torso2' if y < -0.2 else 'Torso', 1.0)], sides=6, g0=0.75, g1=0.5)
    spine = [V((0, 1.5, 3.28)), V((0, 0.9, 3.36)), V((0, 0.2, 3.3)), V((0, -0.5, 3.24)), V((0, -1.1, 3.42)), V((0, -1.6, 3.78)), V((0, -2.05, 4.16)), V((0, -2.42, 4.42))]; nb = near_bones(trunk[:7])
    for i in range(24):
        t = i / 23 * 7; k = min(int(t), 6); p = spine[k].lerp(spine[k + 1], t - k); d = (spine[k + 1] - spine[k]).normalized(); up = X.cross(d); up = up if up.z > 0 else -up
        ball(P, p - up * 0.06, 0.13, FLEECE, nb(p), (0.95, 0.75, 0.8), None, 8, 5, 0.7); path(P, curve(p, up + Y * 0.3, 0.2, V((0, 0, 0)), 3), [0.05, 0.035, 0.0], X, FLEECE, nb(p), sides=5, g0=0.7, g1=0.95)
    for i in range(6): p = V((0, -1.5, 3.05)).lerp(V((0, -2.3, 3.85)), i / 5); ball(P, p + V((0, -0.12, -0.12)), 0.16 - 0.01 * i, FLEECE, nb(p), (1.15, 0.6, 0.9), None, 8, 5, 0.55)
    # The skull: a deep jaw, a long thin muzzle, black sockets with a light in them.
    solid(P, 'skull', [(hp(0.0, 0, 0.02), 0.27 * HS, 0.86, 1.1, 0.95), (hp(0.3, 0, 0.07), 0.2 * HS, 0.95, 1.3, 0.9)] + [(hp(0.42 + 0.13 * i, 0, 0.05 - 0.015 * i), (0.15 - 0.011 * i) * HS, 0.9, 1.1, 1.0) for i in range(5)] + [(hp(0.98, 0, -0.04), 0.105 * HS, 1.1, 0.9, 0.9)]
          + [(hp(0.2, 0.13 * s, -0.17), 0.16 * HS, 0.4, 1.1, 1.1) for s in (1, -1)] + [(hp(0.42 + 0.12 * i, 0, -0.16), 0.075 * HS, 1.1, 1.1, 0.8) for i in range(5)], FLEECE, HW, lambda p: 0.86 - 0.3 * sm(((p - H).dot(HF) / HS - 0.75) / 0.3), 0.025, 0.16, 0.03)
    for s in (1, -1):
        ball(P, hp(0.27, 0.165 * s, 0.09), 0.1 * HS, DARK, HW, (0.55, 1.15, 0.95), HQ, 12, 8, 0.08); ball(P, hp(0.28, 0.2 * s, 0.09), 0.042 * HS, GEM, HW, (1, 1, 1), None, 8, 6, 0.95)
        path(P, [hp(0.12, 0.17 * s, 0.2), hp(0.24, 0.235 * s, 0.2), hp(0.36, 0.2 * s, 0.17), hp(0.46, 0.14 * s, 0.13)], [0.02, 0.05, 0.05, 0.015], UP, FLEECE, HW, sides=6, g0=0.95, g1=0.8)
        path(P, [hp(0.7, 0.07 * s, 0.1), hp(0.82, 0.075 * s, 0.085), hp(0.96, 0.05 * s, 0.05)], [0.012, 0.04, 0.012], UP, DARK, HW, sides=6, g0=0.06, g1=0.06)
        for i in range(8): p = hp(0.46 + 0.07 * i, (0.115 - 0.005 * i) * s, -0.085); path(P, [p, p - UP * 0.09], [0.026, 0.016], X, FLEECE, HW, sides=5, g0=0.95, g1=0.6)
        ln = [V((0.16 * s, -0.02, 0)), V((0.3 * s, 0.06, 0.55)), V((0.5 * s, 0.24, 1.05)), V((0.6 * s, 0.32, 1.5)), V((0.5 * s, 0.24, 1.95))]; b0 = hp(-0.04, 0, 0.2); n = 23   # (the horns: up, out and back, in again at the tips)
        def bz(t): t *= 4; k = min(int(t), 3); u = t - k; g = lambda j: ln[clamp(j, 0, 4)]; a, b, c, d = g(k - 1), g(k), g(k + 1), g(k + 2); return b0 + 0.5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)
        if horned: ridged(P, [bz(i / (n - 1)) for i in range(n)], 0.135, FLEECE, HW, 11, 0.42, 1.0)
    if not horned:
        for i in range(13): c = V((0, -2.36, 4.38)).lerp(V((0, -1.05, 3.4)), i / 12); path(P, curve(c, Z * 0.8 + Y * 0.75, 0.62 + 0.28 * R.random(), Y * 0.22 + X * R.uniform(-0.12, 0.12), 6), [0.05, 0.1, 0.09, 0.06, 0.03, 0.0], X, GEM, nb(c), flat=0.45, sides=6, g0=0.95, g1=0.4)
    for t0, k in ((0.12, 4), (0.55, 3), (0.86, 3)) if horned else ():  # what's left of a mane: lank hanks hanging from the bare bones, gaps between
        for i in range(k):
            for s in (1, -1): c = V((0, -2.3, 4.32)).lerp(V((0, -1.1, 3.45)), t0 + 0.055 * i); lock(P, c + X * s * 0.05, X * s * 0.55 - Z * 0.35, 1.0 + 0.35 * R.random(), 0.12, -Z * 0.75 - X * s * 0.32, DARK, nb(c), nref=X, flat=0.35)
        t = i / 10; c = V((0, -2.3, 4.36)).lerp(V((0, -1.1, 3.42)), t); s = 1 if i % 2 else -1; lock(P, c + V((0, 0, 0.0)), Z * 0.5 + X * s * 0.7 + Y * 0.3, 0.75 + 0.3 * R.random(), 0.12, -Z * 0.8 + X * s * -0.1, DARK, nb(c), nref=X, flat=0.35)
    tb = [K.seg(f'Tail{i}')[0] for i in range(1, 8)] + [K.seg('Tail7')[1]]
    for x in (0, 0.09, -0.09): path(P, [tb[i] + X * x * min(1, i / 2) for i in range(8)], [0.08, 0.1, 0.12, 0.13, 0.12, 0.09, 0.06, 0.0], Y, DARK, [[(f'Tail{max(1, i)}', 1.0)] for i in range(8)], flat=0.6, sides=6, g0=0.4, g1=0.8)
    # Its legs: bone, bound in rags of hide that fray over hooves of white horn, a cold light licking up from under them.
    for leg_, foot, y0, y1, yf, z0 in (('FrontLowerLeg', 'FF', -1.4, -1.36, -1.47, 1.25), ('BackLowerLeg', 'FFB', 1.84, 1.78, 1.67, 1.4)):
        for s, n in ((1, 'L'), (-1, 'R')):
            w = [(f'{leg_}.{n}', 1.0)]; fw = [(f'{foot}.{n}', 1.0)]; x = 0.42 * s
            path(P, [V((x, y0, z0 + 0.12)), V((x, y0, z0)), V((x, y0, z0 - 0.15)), V((x, (y0 + y1) / 2, 0.75)), V((x, y1, 0.4)), V((x, y1, 0.3))], [0.1, 0.17, 0.1, 0.085, 0.13, 0.12], Y, FLEECE, w, sides=9, g0=0.75, g1=0.6)
            for k in range(9): a = TAU * k / 9; d = V((math.cos(a), math.sin(a), 0)); lock(P, V((x, (y0 + y1) / 2, 0.98)) + d * 0.09, -Z + d * 0.16, 0.62 + 0.15 * R.random(), 0.11, d * 0.16, LEATHER, w, nref=d)
            c = V((x, yf, 0)); path(P, [c + V((0, 0.03, 0.36)), c + V((0, 0, 0.18)), c + V((0, -0.05, 0))], [0.18, 0.24, 0.31], Y, FLEECE, fw, flat=1.1, sides=12, g0=0.6, g1=0.95)
            for k in range(14): a = TAU * (k + 0.5) / 14; d = V((math.cos(a), math.sin(a), 0)); lock(P, V((x, yf + 0.04, 0.72)) + d * 0.08, -Z + d * 0.42, 0.5 + 0.16 * R.random(), 0.1, d * 0.06, DARK, fw, nref=d)
            for k in range(5): a = TAU * (k + 0.5) / 5; d = V((math.cos(a), math.sin(a), 0)); path(P, curve(c + d * 0.29 + Z * 0.02, Z + d * 0.35, 0.26 + 0.1 * R.random(), d * -0.12, 5), [0.03, 0.045, 0.035, 0.02, 0.0], d, GEM, fw, flat=0.4, sides=5, g0=0.75, g1=0.4)
    head = (H, HF, UP, HS); return P, head

def tank(rig):
    P = Part('coat'); BW = [('Body', 1.0)]; TH = [('Thorax', 1.0)]; HW = [('Head', 1.0)]
    # The dark body slung between the legs, the tail drawn under.
    solid(P, 'under', [((0, 0.25, 1.0), 0.42, 1.0, 1.5, 0.75), ((0, 0.75, 1.08), 0.36, 1.0, 1.1, 0.9), ((0, 1.1, 1.0), 0.33, 0.95, 1.2, 0.95), ((0, 1.5, 0.8), 0.24, 0.9, 1.2, 0.95), ((0, 1.78, 0.58), 0.15, 0.9, 1.2, 1.0), ((0, -0.35, 1.02), 0.34, 1.0, 1.1, 0.9)], DARK, lambda p: BW if p.y < 0.9 else [('Abdomen', 1.0)], lambda p: 0.35 + 0.35 * sm((p.z - 0.8) / 0.6), 0.03, 0.07)
    # The neck: broad lapped plates, shell and pale by turns, each with a toothed hem, down to the head.
    N0, N1 = V((0, -0.2, 1.16)), V((0, -1.18, 0.84)); ax = (N1 - N0).normalized(); up = X.cross(ax); up = up if up.z > 0 else -up
    for k in range(4):
        c = N0.lerp(N1, k / 4); r = 0.47 - 0.055 * k; w = [('Thorax', 1 - k / 4), ('Head', k / 4)] if k else TH; pid = FLEECE if k % 2 else CLOTH; vs, fs, gs = [], [], []; n = 20
        for i, (d, rr, g) in enumerate(((0.0, 0.97, 0.35), (0.12, 1.06, 0.7), (0.3, 1.0, 0.85), (0.42, 0.9, 0.55), (0.42, 0.78, 0.1))):
            for j in range(n): a = TAU * j / n; tooth = (0.1 if j % 2 else 0) * (i in (0,)) ; q = c + ax * (d - tooth * 1.3) + (X * math.sin(a) * 1.02 + up * math.cos(a) * 0.86) * r * rr * (1 + tooth); vs.append(q); gs.append(g + 0.12 * math.cos(a))
        for i in range(4): fs += [(i * n + j, i * n + (j + 1) % n, i * n + n + (j + 1) % n, i * n + n + j) for j in range(n)]
        P.add(vs, fs, pid, gs, w)
        for s in (1, -1): path(P, curve(c + ax * 0.2 + X * s * r * 0.95 + up * 0.1, X * s + up * 0.3 - ax * 0.6, 0.24, -ax * 0.1, 4), [0.07, 0.06, 0.035, 0.0], up, pid, w, flat=0.5, sides=6, g0=0.6, g1=0.95)
    # The head: a long beak like a bird's of prey, brows swept back to points, a light in each eye.
    H = V((0, -1.2, 0.84)); F = V((0, -0.9, -0.42)).normalized(); U_ = X.cross(F); U_ = U_ if U_.z > 0 else -U_; hp = lambda f, x, u: H + F * f + X * x + U_ * u; HQ = Y.rotation_difference(F)
    solid(P, 'head', [(hp(0.02, 0, 0), 0.34, 1.0, 1.1, 0.85), (hp(0.3, 0, 0.03), 0.28, 1.0, 1.1, 0.8), (hp(0.55, 0, 0.03), 0.2, 0.95, 1.2, 0.8), (hp(0.76, 0, 0.0), 0.14, 0.9, 1.3, 0.85), (hp(0.92, 0, -0.07), 0.085, 0.8, 1.1, 1.1), (hp(1.0, 0, -0.15), 0.05, 0.8, 1.0, 1.4)], CLOTH, HW, lambda p: 0.55 + 0.35 * sm((p - H).dot(U_) / 0.25), 0.022, 0.12, 0.03)
    solid(P, 'jaw', [(hp(0.12, 0, -0.22), 0.2, 1.05, 1.2, 0.6), (hp(0.38, 0, -0.23), 0.15, 1.0, 1.3, 0.55), (hp(0.6, 0, -0.24), 0.1, 0.9, 1.4, 0.6), (hp(0.76, 0, -0.23), 0.055, 0.8, 1.3, 0.8)], CLOTH, HW, 0.42, 0.022, 0.12, 0.03)
    for s in (1, -1):
        ball(P, hp(0.32, 0.2 * s, 0.09), 0.075, GEM, HW, (0.7, 1.35, 0.75), HQ, 10, 7, 0.95)
        path(P, [hp(0.56, 0.13 * s, 0.15), hp(0.34, 0.24 * s, 0.2), hp(0.05, 0.32 * s, 0.24), hp(-0.3, 0.42 * s, 0.36)], [0.03, 0.065, 0.085, 0.0], U_, CLOTH, HW, flat=0.6, sides=7, g0=0.8, g1=1.0)
        path(P, [hp(0.1, 0.3 * s, -0.12), hp(-0.08, 0.4 * s, -0.14), hp(-0.32, 0.5 * s, -0.1)], [0.08, 0.06, 0.0], U_, CLOTH, HW, flat=0.6, sides=7, g0=0.5, g1=0.85)
        for k in range(4): p = hp(0.42 + 0.12 * k, (0.15 - 0.022 * k) * s, -0.13); path(P, [p, p - U_ * 0.08 + F * 0.02], [0.022, 0.0], X, FLEECE, HW, sides=5, g0=0.7, g1=1.0)
    path(P, [hp(0.62, 0, 0.17), hp(0.35, 0, 0.27), hp(0.05, 0, 0.33), hp(-0.25, 0, 0.5)], [0.03, 0.06, 0.07, 0.0], X, FLEECE, HW, flat=0.7, sides=7, g0=0.7, g1=0.95)
    for i in range(3): p = hp(-0.02 + 0.2 * i, 0, 0.0) - U_ * 0.3; path(P, curve(p, -U_ + F * -0.3, 0.2 - 0.03 * i, V((0, 0, 0)), 3), [0.06, 0.04, 0.0], X, CLOTH, HW, sides=5, g0=0.4, g1=0.8)
    # The wing cases, standing open behind the rider: a pale shell below, its colour above, seams of light between.
    for s in (1, -1):
        base, tip = V((0.2 * s, 0.78, 1.22)), V((0.4 * s, 1.5, 2.95)); ax = (tip - base); L_ = ax.length; ax.normalize(); out = (X * s * 0.75 - Y * 0.0 + Z * 0.0); out = (out - ax * out.dot(ax)).normalized(); wd = ax.cross(out).normalized(); W = 0.62; ni, nj = 14, 10
        prof = lambda t: (math.sin(math.pi * min(1, 0.16 + 0.84 * t) ** 0.8)) ** 0.75 if t < 0.999 else 0.0
        for face, dn in ((1, 0.05), (-1, 0.0)):
            for lo, hi, pid in ((0, 6, FLEECE), (6, 14, CLOTH)):
                pid = pid if face > 0 else DARK; vs, gs, fs = [], [], []
                for i in range(lo, hi + 1):
                    t = i / ni
                    for j in range(nj + 1): v = 2 * j / nj - 1; bow = 0.2 * (1 - v * v) * math.sin(math.pi * clamp(0.12 + 0.88 * t)); vs.append(base + ax * L_ * t + wd * W * prof(t) * v + out * (bow + dn + (0.04 if pid == CLOTH and face > 0 else 0))); gs.append(0.5 + 0.35 * (1 - abs(v)) + (0.12 if j % 3 == 0 else 0) * face)
                m = nj + 1; fs = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(hi - lo) for j in range(nj)]
                P.add(vs, fs if (face * s > 0) else [f[::-1] for f in fs], pid, gs, BW)
        for v0, t0, t1 in ((-0.42, 0.12, 0.4), (0.02, 0.06, 0.42), (0.45, 0.14, 0.38)):  # (the light through its seams)
            q = [t0 + (t1 - t0) * i / 7 for i in range(8)]; path(P, [base + ax * L_ * t + wd * W * prof(t) * (v0 + 0.07 * (i % 2)) + out * (0.2 * (1 - v0 * v0) * math.sin(math.pi * (0.12 + 0.88 * t)) + 0.06) for i, t in enumerate(q)], [0.0, 0.022, 0.034, 0.03, 0.036, 0.028, 0.018, 0.0], out, GEM, BW, flat=0.6, sides=5, g0=0.9, g1=0.9)
        rim = [base + ax * L_ * t + wd * W * prof(t) * v + out * 0.025 for t, v in [(i / 14, -1) for i in range(14)] + [(1, 0)] + [(1 - i / 14, 1) for i in range(1, 15)]]; path(P, rim, [0.04] * len(rim), out, DARK, BW, sides=5, g0=0.7, g1=0.7)
    for k in range(3): p = V((0, 0.95 + 0.25 * k, 1.36 - 0.1 * k)); path(P, curve(p, Z + Y * 0.7, 0.3, V((0, 0, 0)), 3), [0.08, 0.05, 0.0], X, CLOTH, BW if k < 1 else [('Abdomen', 1.0)], sides=6, g0=0.5, g1=0.9)
    # Its limbs. In front two arms in plate, ending in short blades; behind them four long black ones to the ground.
    TIP = {'FrontLeg': (1.29, -1.81), 'MidFrontLeg': (1.8, -1.11), 'MidBackLeg': (1.91, 0.73), 'BackLeg': (1.39, 1.5)}
    for leg_, arm in (('FrontLeg', True), ('MidFrontLeg', False), ('BackLeg', False)):
        for s, n in ((1, 'L'), (-1, 'R')):
            m = lambda v: V((abs(v[0]) * s, v[1], v[2])); a, b, c = (m(K.seg(f'{leg_}{i}.{n}')[0]) for i in ('', '2', '3')); tx, ty = TIP[leg_]; tip = V((tx * s, ty, 0.02)); w1, w2, w3 = ([(f'{leg_}{i}.{n}', 1.0)] for i in ('', '2', '3')); a = a.lerp(V((0.2 * s, a.y, 0.95)), 0.6); side = (b - a).normalized().cross(Z).normalized()
            if arm:
                def seg_(p, q, r0, r1, pid, w):
                    d = (q - p).normalized(); pts = [p + (q - p) * t for t in (0, 0.12, 0.5, 0.85, 1.0)]; path(P, pts, [r0 * 0.6, r0, (r0 + r1) / 2 * 1.15, r1, r1 * 0.55], side, pid, w, sides=10, flat=1.1, g0=0.55, g1=0.85)
                    for t in (0.25, 0.5, 0.75): o = -Z * 0.9 + d * 0.5; path(P, curve(p.lerp(q, t) - Z * r0 * 0.8, o, 0.2, V((0, 0, 0)), 3), [0.06, 0.04, 0.0], side, CLOTH, w, sides=5, g0=0.5, g1=0.9)
                seg_(a, b, 0.17, 0.15, FLEECE, w1); seg_(b + (a - b) * 0.05 + Z * 0.03, c, 0.2, 0.17, CLOTH, w2); path(P, curve(b, Z + (b - a).normalized() * 0.4, 0.3, V((0, 0, 0)), 3), [0.09, 0.05, 0.0], side, CLOTH, w2, sides=6, g0=0.6, g1=1.0)
                path(P, [c + (b - c) * 0.1, c, c.lerp(tip, 0.4) + Z * 0.06, tip], [0.1, 0.12, 0.09, 0.0], side, LEATHER, w3, flat=0.55, sides=8, g0=0.45, g1=0.95)
            else:
                path(P, [a, a.lerp(b, 0.5) + Z * 0.05, b], [0.13, 0.12, 0.1], side, LEATHER, w1, sides=8, g0=0.3, g1=0.55); ball(P, b, 0.13, LEATHER, w1, (1, 1, 1), None, 8, 6, 0.75)
                path(P, [b + (b - c) * 0.35 + Z * 0.12, b, b.lerp(c, 0.5) + Z * 0.02, c, c.lerp(tip, 0.5), tip], [0.0, 0.1, 0.15, 0.135, 0.09, 0.0], side, LEATHER, [w2, w2, w2, [(w2[0][0], 0.5), (w3[0][0], 0.5)], w3, w3], flat=0.5, sides=8, g0=0.9, g1=0.8)
                path(P, curve(b, Z + (b - a).normalized() * 0.7, 0.34, V((0, 0, 0)), 3), [0.1, 0.06, 0.0], side, CLOTH, w2, sides=6, g0=0.6, g1=1.0)
    return P, (H, F, U_, 1.0)

# ---- Two of our own (2026-12-28), each coat only a row of colours: HIDE is the strip's last column ----
HIDE = 7
def heron(rig):
    """The Blood Elves' riding bird, on the strider's rig: a slim wader, a long neck in an S, a straight bill, ribbons for a
    crest, wings folded to a point and a train of eyed feathers held clear of the ground."""
    P = Part('coat'); R = random.Random(5); HW = [('Head', 1.0)]; H = V((0, -0.93, 1.98)); HF, UP = V((0, -0.99, -0.12)).normalized(), V((0, -0.12, 0.99)); HS = 0.36
    trunk = near_bones(['Hips', 'Torso', 'Shoulders', 'Back', 'Tail1']); neck = near_bones(['Shoulders', 'Neck', 'Head'])
    solid(P, 'body', [((0, 0.12, 1.12), 0.2, 1.0, 1.35, 0.95), ((0, -0.18, 1.12), 0.27, 1.0, 1.3, 1.0), ((0, -0.48, 1.18), 0.25, 0.95, 1.1, 1.05), ((0, -0.68, 1.28), 0.17, 0.95, 1.0, 1.1)] + [((0.17 * s, -0.02, 0.98), 0.14, 0.8, 1.1, 1.2) for s in (1, -1)], HIDE, trunk, lambda p: 0.5 + 0.3 * sm((p.z - 0.95) / 0.4), voxel=0.018, ratio=0.09, res=0.02)
    S = [V(q) for q in ((0, -0.7, 1.3), (0, -0.84, 1.42), (0, -0.89, 1.56), (0, -0.84, 1.7), (0, -0.82, 1.83), (0, -0.89, 1.94), (0, -0.96, 1.98))]
    path(P, S, [0.15, 0.115, 0.09, 0.075, 0.068, 0.07, 0.05], X, HIDE, [neck(p) for p in S], sides=12, g0=0.62, g1=0.9)
    for i in range(11): a = (i - 5) * 24; d = V((math.sin(math.radians(a)), -math.cos(math.radians(a)), 0)); lock(P, V((0, -0.76, 1.4)) + d * 0.1, -Z * 0.9 + d * 0.5, 0.3, 0.045, -d * 0.1, FLEECE, neck(V((0, -0.76, 1.36))), nref=d)      # (a ruff at the neck's foot)
    ball(P, H + HF * 0.02, 0.088, HIDE, HW, (0.85, 1.3, 0.95), None, 12, 8, 0.85)
    path(P, [H + HF * t - Z * z for t, z in ((0.08, 0.0), (0.18, 0.005), (0.32, 0.02), (0.46, 0.045))], [0.045, 0.034, 0.02, 0.0], UP, TRIM, HW, flat=0.8, sides=8, g0=0.75, g1=0.95)
    for s in (1, -1):
        c = H + HF * 0.05 + X * 0.066 * s + UP * 0.02; ball(P, c, 0.03, DARK, HW, (0.5, 1.2, 1), None, 8, 6, 0.1); ball(P, c + X * 0.008 * s, 0.018, GEM, HW, g=0.95, seg=8, rings=5)
        for k in range(4):      # the crest: ribbons off the nape, streaming back
            p = H - HF * 0.05 + UP * 0.05 + X * 0.02 * s; path(P, curve(p, -HF * 1.0 + UP * (0.75 - 0.24 * k) + X * s * (0.1 + 0.1 * k), 0.42 + 0.05 * k, -UP * 0.24, 8), [0.012, 0.018, 0.017, 0.016, 0.018, 0.026, 0.024, 0.0], X, CLOTH if k % 2 else FLEECE, HW, flat=0.4, sides=5, g0=0.6, g1=0.95)
        for row, (n, l, z, pid) in enumerate(((7, 0.62, 1.12, CLOTH), (6, 0.46, 1.2, HIDE), (5, 0.3, 1.27, FLEECE))):     # the folded wing, three rows of feathers
            for k in range(n): q = k / (n - 1); b = V((s * (0.27 - 0.012 * row), -0.55 + 0.32 * q, z + 0.07 - 0.17 * q)); path(P, curve(b, Y + Z * (0.16 - 0.2 * q) + X * s * 0.05, l * (1 - 0.25 * q), -X * s * 0.1, 5), [0.03, 0.055, 0.055, 0.04, 0.0], X, pid, [('Torso', 0.7), ('Hips', 0.3)], flat=0.3, sides=6, g0=0.5, g1=0.9)
        n = 'L' if s > 0 else 'R'; UL, LL, FW = [(f'BackUpLeg.{n}', 1.0)], [(f'BackLowLeg.{n}', 1.0)], [(f'BackFoot.{n}', 1.0)]
        path(P, [V((0.18 * s, -0.04, 1.0)), V((0.195 * s, 0.03, 0.8)), V((0.2 * s, 0.1, 0.62)), V((0.2 * s, 0.14, 0.5))], [0.13, 0.115, 0.07, 0.04], X, HIDE, UL, sides=10, g0=0.7, g1=0.5)
        path(P, [V((0.2 * s, 0.14, 0.52)), V((0.2 * s, 0.14, 0.48)), V((0.2 * s, 0.11, 0.26)), V((0.2 * s, 0.08, 0.04))], [0.036, 0.045, 0.027, 0.036], X, TRIM, LL, sides=8, g0=0.8, g1=0.6)
        for a in (-32, 0, 32, 180): d = V((math.sin(math.radians(a)), -math.cos(math.radians(a)), 0)); path(P, [V((0.2 * s, 0.08, 0.05)), V((0.2 * s, 0.08, 0.035)) + d * 0.13, V((0.2 * s, 0.08, 0.015)) + d * (0.27 if a != 180 else 0.16)], [0.034, 0.026, 0.0], Z, TRIM, FW, sides=6, g0=0.7, g1=0.9)
    tail = near_bones(['Tail1', 'Tail2', 'Tail3'])
    for row, (n, l, z) in enumerate(((9, 1.25, 1.2), (8, 0.95, 1.24), (5, 0.6, 1.27))):      # the train: each feather a quill and an eye
        for k in range(n):
            a = (k / (n - 1) * 2 - 1) * (0.42 - 0.06 * row); q = curve(V((0.12 * a, 0.22, z)), Y + X * a + Z * (0.34 - 0.12 * abs(a)), l, -Z * 0.36, 7); path(P, q, [0.02, 0.026, 0.028, 0.03, 0.045, 0.062, 0.0], Z, HIDE if (k + row) % 2 else CLOTH, [tail(p) for p in q], flat=0.3, sides=6, g0=0.45, g1=0.85)
            t = (q[5] - q[4]).normalized(); e = q[5]; w = tail(e); ball(P, e + Z * 0.012, 0.05, TRIM, w, (0.75, 1.1, 0.35), None, 8, 5, 0.85); ball(P, e + Z * 0.022, 0.028, GEM, w, (0.8, 1.1, 0.4), None, 7, 5, 0.8)
    return P, (H, HF, UP, HS)

def crystalback(rig):
    """The Draenei's, on the bull's rig: an elephant with ears like sails, short capped tusks and crystals grown along its spine."""
    P = Part('coat'); R = random.Random(9); HW = [('Head', 1.0)]; H = V((0, -2.75, 3.75)); HF = V((0, -0.93, -0.36)).normalized(); UP = X.cross(HF); UP = UP if UP.z > 0 else -UP; HS = 1.25
    trunk = near_bones(['Back', 'Torso', 'Torso2', 'Torso3', 'Neck1', 'Neck2'])
    B_ = [((0, 1.75, 3.0), 1.0, 1.0, 1.0, 1.0), ((0, 0.8, 3.0), 1.12, 1.0, 1.15, 0.95), ((0, -0.3, 3.05), 1.15, 1.0, 1.15, 0.98), ((0, -1.3, 3.15), 1.08, 1.0, 1.0, 1.05), ((0, -2.0, 3.45), 0.78, 0.95, 1.0, 1.0)]
    LG = [('FrontUpperLeg', 'FrontLowerLeg', 'FF', 0.64, ((-1.7, 2.7), (-1.88, 2.0), (-1.98, 1.25), (-1.93, 0.6), (-1.95, 0.12))), ('BackUpperLeg', 'BackLowerLeg', 'FFB', 0.62, ((1.7, 2.7), (1.95, 2.0), (2.28, 1.35), (2.32, 0.65), (2.28, 0.12)))]
    for s in (1, -1):
        for _, _, _, x, ys in LG:
            q = [V((x * s, y, z)) for y, z in ys]
            for (a, ra), (b, rb) in zip(zip(q, (0.72, 0.6, 0.46, 0.42, 0.5)), list(zip(q, (0.72, 0.6, 0.46, 0.42, 0.5)))[1:]): B_ += rope(a, b, ra, rb, 4)
    legs = near_bones([f'{b}.{n}' for b in ('FrontUpperLeg', 'FrontLowerLeg', 'BackUpperLeg', 'BackLowerLeg') for n in 'LR'], 6, 2)
    def hold(p):      # (the trunk's bones above, each leg's own below, run together at the shoulder and the haunch)
        k = sm((2.7 - p.z) / 0.9) * sm(abs(p.x) / 0.35); return [(n, w * (1 - k)) for n, w in trunk(p) if k < 1] + [(n, w * k) for n, w in legs(p) if k > 0 and n.endswith('.L' if p.x > 0 else '.R')]
    solid(P, 'body', B_, HIDE, hold, lambda p: 0.36 + 0.42 * sm((p.z - 0.6) / 3.3), voxel=0.07, ratio=0.16, res=0.08, floor=0.0)
    for s, n in ((1, 'L'), (-1, 'R')):
        for _, _, f, xs, ys in LG:
            q = [V((xs * s, ys[-1][0], 0))]
            for t in (-38, 0, 38): d = V((math.sin(math.radians(t)), -math.cos(math.radians(t)), 0)); ball(P, q[0] + d * 0.5 + Z * 0.13, 0.15, FLEECE, [(f'{f}.{n}', 1.0)], (1, 0.8, 1.0), None, 8, 6, 0.85)
    solid(P, 'head', [(H + HF * 0.1, 0.72, 0.95, 1.0, 1.0), (H + HF * 0.1 + UP * 0.38, 0.5, 1.15, 0.9, 0.8), (H + HF * 0.62 - UP * 0.12, 0.5, 0.9, 1.0, 0.95), (H + HF * 0.45 - UP * 0.5, 0.33, 1.0, 1.1, 0.8)], HIDE, HW, lambda p: 0.5 + 0.3 * sm((p.z - 3.2) / 1.0), voxel=0.05, ratio=0.12, res=0.06)
    tr = [H + HF * 0.85 - UP * 0.1, H + HF * 1.2 - UP * 0.35, H + V((0, -1.35, -1.25)), H + V((0, -1.32, -1.85)), H + V((0, -1.2, -2.35)), H + V((0, -1.3, -2.72)), H + V((0, -1.58, -2.8)), H + V((0, -1.75, -2.62))]; T = []
    for a, b in zip(tr, tr[1:]): T += [a, a.lerp(b, 0.5)]
    T.append(tr[-1]); path(P, T, [(0.36 - 0.022 * i) * (1.05 if i % 2 else 0.97) for i in range(len(T))], X, HIDE, HW, sides=12, g0=0.7, g1=0.5)
    for s in (1, -1):
        q = [H + X * s * (0.36 + 0.1 * t) + HF * (0.62 + 0.75 * t) - UP * (0.45 + 0.35 * t - 0.75 * t * t) for t in (0, 0.25, 0.5, 0.75, 1.0)]; path(P, q, [0.15, 0.15, 0.13, 0.1, 0.05], X, FLEECE, HW, sides=9, g0=0.6, g1=0.9); d = (q[4] - q[3]).normalized(); K.lathe(P, q[3], d, [(0, 0.1), (0, 0.135), (0.1, 0.13), (0.26, 0.09), (0.36, 0.001)], TRIM, HW, sides=10, g=lambda j, k: (0.3, 0.9, 0.6, 0.85, 1.0)[j])
        c = H + HF * 0.52 + X * s * 0.5 + UP * 0.12; ball(P, c, 0.1, DARK, HW, (0.6, 1.2, 1.0), None, 9, 6, 0.1); ball(P, c + X * s * 0.035, 0.06, GEM, HW, (0.7, 1, 1), None, 8, 5, 0.95)
        root = H + X * s * 0.55 + UP * 0.2 - HF * 0.05; vs, gs, fs = [], [], []; n = 13      # the ear: a scalloped sail, thick at its root, ribbed
        for f_ in (1, -1):
            for i in range(5):
                for j in range(n): a = math.radians(105 - 215 * j / (n - 1)); r = i / 4 * (1.2 + 0.12 * math.cos(j * math.pi)) * (1.0 if j < 7 else 1.0 - 0.05 * (j - 6)); vs.append(root + X * s * (0.1 + math.cos(a) * r * 0.72) + UP * math.sin(a) * r - HF * (0.05 + 0.35 * i / 4 + 0.05 * math.cos(j * math.pi) * i / 4 - f_ * (0.07 - 0.012 * i))); gs.append(0.72 - 0.12 * (j % 2) + 0.04 * i if f_ > 0 else 0.45)
        m = 5 * n; fs = [(i * n + j, i * n + j + 1, i * n + n + j + 1, i * n + n + j) for i in range(4) for j in range(n - 1)]; fs = fs + [tuple(m + k for k in f[::-1]) for f in fs] + [(4 * n + j + 1, 4 * n + j, m + 4 * n + j, m + 4 * n + j + 1) for j in range(n - 1)]; fs = fs if s < 0 else [f[::-1] for f in fs]
        P.add(vs, fs, HIDE, gs, HW)
    for i in range(11):      # the crystals: tallest over the rump and the withers, small under the saddle (left clear for the rider)
        y = -2.1 + 0.42 * i
        if -1.35 < y < 0.75: continue
        for s in (0, 1, -1):
            p = V((0.3 * s, y + 0.12 * abs(s), 4.12 - 0.16 * abs(s) - 0.1 * max(0, y - 0.9))); d = (Z + Y * 0.35 + X * s * 0.7).normalized(); l = (0.72 if not s else 0.45) * (0.8 + 0.4 * R.random()); path(P, [p - d * 0.25, p + d * l * 0.1, p + d * l * 0.7, p + d * l], [0.13, 0.17, 0.12, 0.0], X if s == 0 else Y, GEM, trunk(p), sides=6, g0=0.45, g1=1.0)
    tb = [K.seg(f'Tail{i}')[0] for i in range(1, 7)]; path(P, tb, [0.14, 0.11, 0.085, 0.07, 0.06, 0.05], X, HIDE, [[(f'Tail{i}', 1.0)] for i in range(1, 7)], sides=8, g0=0.5, g1=0.5); ball(P, tb[-1] - Z * 0.12, 0.13, DARK, [('Tail6', 1.0)], (0.8, 0.8, 1.7), None, 8, 6, 0.5)
    return P, (H, HF, UP, HS)

def kudu(rig):
    """Outland's, on the horse's rig: a slim antelope with corkscrew horns, a dewlap, pale bands down its flanks and a fan of a tail."""
    P = Part('coat'); HW = [('Head', 1.0)]; H = K.seg('Head')[0]; HF = V((0, -0.8, -0.6)).normalized(); UP = X.cross(HF); UP = UP if UP.z > 0 else -UP; HS = 1.05; hp = lambda f, x, u: H + (HF * f + X * x + UP * u) * HS
    trunk = near_bones(['Back', 'Torso', 'Torso2', 'Torso3', 'Neck1', 'Neck2', 'Neck3', 'FrontUpperLeg.L', 'FrontUpperLeg.R', 'BackLeg.L', 'BackLeg.R', 'BackUpperLeg.L', 'BackUpperLeg.R'])
    B_ = [((0, 1.1, 2.85), 0.58, 0.95, 1.0, 1.0), ((0, 0.45, 2.72), 0.56, 0.95, 1.2, 0.95), ((0, -0.3, 2.68), 0.6, 0.95, 1.15, 1.05), ((0, -0.95, 2.75), 0.64, 0.9, 1.0, 1.1)] + rope((0, -1.2, 3.0), (0, -2.35, 4.1), 0.44, 0.23, 10, 0.78)
    for s in (1, -1): B_ += [((0.32 * s, -1.15, 2.4), 0.4, 0.72, 1.0, 1.3), ((0.33 * s, 1.1, 2.55), 0.5, 0.75, 1.1, 1.25)] + rope((0.42 * s, -1.33, 2.0), (0.42 * s, -1.4, 1.25), 0.23, 0.14) + rope((0.42 * s, 1.08, 2.0), (0.42 * s, 1.82, 1.4), 0.3, 0.15)
    solid(P, 'hide', B_, HIDE, trunk, lambda p: 0.42 + 0.35 * sm((p.z - 1.9) / 1.4), ratio=0.06)
    solid(P, 'head', [(hp(0.0, 0, 0), 0.27 * HS, 0.9, 1.1, 0.95), (hp(0.3, 0, 0.0), 0.2 * HS, 0.9, 1.3, 0.95)] + [(hp(0.48 + 0.12 * i, 0, -0.03 - 0.01 * i), (0.15 - 0.012 * i) * HS, 0.95, 1.1, 1.0) for i in range(4)], HIDE, HW, lambda p: 0.75 - 0.3 * sm(((p - H).dot(HF) / HS - 0.6) / 0.25), 0.03, 0.16, 0.03)
    ball(P, hp(0.92, 0, -0.03), 0.1 * HS, DARK, HW, (1.0, 0.7, 0.8), None, 9, 6, 0.3)
    for s in (1, -1):
        ball(P, hp(0.24, 0.19 * s, 0.06), 0.06 * HS, DARK, HW, (0.5, 1.2, 1), None, 9, 6, 0.1); ball(P, hp(0.24, 0.215 * s, 0.065), 0.03 * HS, GEM, HW, g=0.95, seg=7, rings=5)
        path(P, curve(hp(-0.06, 0.2 * s, 0.12), X * s * 1.0 + UP * 0.35 - HF * 0.35, 0.62, -UP * 0.12, 6), [0.05, 0.12, 0.15, 0.13, 0.08, 0.0], UP, HIDE, HW, flat=0.3, sides=8, g0=0.5, g1=0.85)
        n = 34; ax = lambda t: hp(0.05, 0.1 * s, 0.2) + UP * 1.95 * t * HS - HF * 0.75 * t * HS + X * s * (0.5 * t) * HS      # the horn: wound round a line leaning up, back and out
        pts = []
        for i in range(n): t = i / (n - 1); a = s * TAU * 2.4 * t; r = 0.17 * sm(t / 0.15) * (1 - 0.55 * t); pts.append(ax(t) + (X * math.cos(a) + HF * math.sin(a)) * r)
        path(P, pts, [0.13 * (1 - i / (n - 1)) ** 0.7 * (1.08 if i % 2 else 0.95) for i in range(n - 1)] + [0.0], X, FLEECE, HW, sides=8, g0=0.35, g1=1.0)
    for i in range(9): c = V((0, -2.2, 3.6)).lerp(V((0, -1.5, 2.5)), i / 8); lock(P, c, V((0, -0.35, -1)), 0.5 + 0.03 * i, 0.12, Y * 0.1, FLEECE, trunk(c), nref=X, flat=0.5)
    me = P.verts; tree = BVHTree.FromPolygons([V(v) for v in P.verts], P.faces)
    for y in [-0.75 + 0.32 * i for i in range(7)]:      # the bands, laid on the skin
        for s in (1, -1):
            q = []
            for a in (8, 30, 52, 74, 96, 112): d = V((s * math.sin(math.radians(a)), 0, math.cos(math.radians(a)))); h = tree.ray_cast(V((0, y + 0.0011 * a, 2.72)) + d * 3, -d, 3); q.append(h[0] + d * 0.012 if h[0] else V((0, y, 2.72)) + d * 0.6)
            path(P, q, [0.02, 0.045, 0.05, 0.05, 0.04, 0.0], Y, FLEECE, [trunk(p) for p in q], flat=0.6, sides=5, g0=0.9, g1=0.8)
    tb = K.seg('Tail1')[0]
    for k in range(5): a = (k - 2) * 0.32; path(P, curve(tb, Y * 0.9 + X * a - Z * 0.35, 0.8, -Z * 0.3, 6), [0.05, 0.1, 0.12, 0.11, 0.07, 0.0], X, FLEECE if k % 2 else HIDE, [('Tail1', 1.0)], flat=0.4, sides=6, g0=0.6, g1=0.9)
    for leg_, foot, y0, y1, yf, z0 in (('FrontLowerLeg', 'FF', -1.4, -1.36, -1.47, 1.28), ('BackLowerLeg', 'FFB', 1.84, 1.78, 1.67, 1.42)):
        for s, n in ((1, 'L'), (-1, 'R')):
            w, fw, x = [(f'{leg_}.{n}', 1.0)], [(f'{foot}.{n}', 1.0)], 0.42 * s
            path(P, [V((x, y0, z0 + 0.1)), V((x, y0, z0 - 0.1)), V((x, (y0 + y1) / 2, 0.8)), V((x, y1, 0.42)), V((x, y1, 0.28))], [0.13, 0.15, 0.09, 0.115, 0.11], Y, HIDE, w, sides=9, g0=0.5, g1=0.3)
            path(P, [V((x, y1, 0.62)), V((x, y1, 0.5)), V((x, y1, 0.38))], [0.105, 0.135, 0.135], Y, FLEECE, w, sides=9, g0=0.9, g1=0.8)
            for e in (1, -1): c = V((x + 0.075 * e, yf, 0)); path(P, [c + V((0, 0.08, 0.3)), c + V((0, 0, 0.15)), c + V((0, -0.1, 0))], [0.08, 0.1, 0.12], Y, DARK, fw, sides=8, g0=0.5, g1=0.25)
    return P, (H, HF, UP, HS)
