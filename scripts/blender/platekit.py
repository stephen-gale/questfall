# Plate armour that reads as plate (Steve, 2026-12-23: "it looks smooth like a bowling ball"): every piece is made of
# overlapping sheets with a thickness and a raised rim, so its edges catch the light, over an atlas painted as worn
# metal (a dark line where the sheet above overlaps, a lit lower edge, rivets, brushing, scratches and dents).
# Used by plate.py; the parts hang on the bones as armourkit's do.
import math
import numpy as np
import gnollkit as K
from gnollkit import V, swatch_uv, ss
from armourkit import hexc


# ── Sheets ────────────────────────────────────────────────────────────────────────────────────────────────────────
class Sheet:
    """A sheet of metal bent round an axis `za` through `c`: radii rx (to the side) and ry (to the `front`), from angle
    a0 to a1 (degrees from the front, + towards the side), down through `rows` of (height along za, scale[, forward]).
    `keel` pushes the front out into a ridge, fading over `kw` degrees either side of it. `back`: as far as it goes
    the other way (flat against the cape)."""
    def __init__(self, c, za, front, rx, ry, rows, a0, a1, keel=0.0, kw=40, back=None):
        self.c, self.za = V(*c), V(*za).normalized()
        f = V(*front); self.f = (f - self.za * f.dot(self.za)).normalized(); self.s = self.za.cross(self.f)
        self.rx, self.ry, self.keel, self.kw = rx, ry, keel, kw
        self.rows = [(r[0], r[1], r[2] if len(r) > 2 else 0.0) for r in rows]
        self.a0, self.a1, self.back = a0, a1, back

    def at(self, a, z, s, fwd=0.0, out=0.0):
        """The point at angle a (degrees) on a row, `out` metres off the surface."""
        r = math.radians(a); a = (a + 180) % 360 - 180
        push = (self.keel * s + fwd) * max(0.0, 1 - abs(a) / self.kw)
        n = V(math.sin(r) / self.rx, math.cos(r) / self.ry, 0).normalized()
        x, y = self.rx * s * math.sin(r) + n.x * out, self.ry * s * math.cos(r) + push + n.y * out
        if self.back is not None and y < 0: y = max(y, -self.back - out * 0.5)
        return self.c + self.s * x + self.f * y + self.za * z

    def row_at(self, z):
        """The row at height z, between the ones given."""
        R = self.rows
        for (z0, s0, f0), (z1, s1, f1) in zip(R, R[1:]):
            if min(z0, z1) - 1e-6 <= z <= max(z0, z1) + 1e-6:
                t = (z - z0) / ((z1 - z0) or 1); return (z, s0 + (s1 - s0) * t, f0 + (f1 - f0) * t)
        return R[-1] if abs(z - R[-1][0]) < abs(z - R[0][0]) else R[0]


def sheet(p, sw, bones, sh, ns=10, thick=0.018, rim=None, rim_w=0.03, rim_h=0.014, top_rim=False, cap=None):
    """Build a Sheet into part p in swatch `sw` (u along it, v up it). `rim`: the swatch of a raised strip along its
    lower edge (and its upper with top_rim). `cap`: a height its top closes to a point at."""
    full = abs(sh.a1 - sh.a0) >= 359.9
    ang = [sh.a0 + (sh.a1 - sh.a0) * k / ns for k in range(ns + 1)]
    if not full and sh.keel and sh.a0 < 0 < sh.a1:  # (a corner exactly on the ridge)
        ang[min(range(1, ns), key=lambda k: abs(ang[k]))] = 0.0
    U = [k / ns for k in range(ns + 1)]
    verts, faces, uvs = [], [], []
    def strip(A, B, swt, va, vb):
        """A row of quads from the points A (above) to B (below)."""
        i = len(verts); verts.extend(A); verts.extend(B); n = len(A)
        for k in range(n - 1):
            faces.append((i + k, i + k + 1, i + n + k + 1, i + n + k))
            uvs.append([swatch_uv(swt, U[k], va), swatch_uv(swt, U[k + 1], va), swatch_uv(swt, U[k + 1], vb), swatch_uv(swt, U[k], vb)])
    pts = lambda row, out=0.0: [sh.at(a, *row, out) for a in ang]
    top, bot = sh.rows[0][0], sh.rows[-1][0]
    v = lambda z: (z - bot) / ((top - bot) or 1)
    rows, dn = list(sh.rows), 1 if top > bot else -1
    if rim: r1 = sh.row_at(bot + dn * rim_w); rows = [r for r in rows if (r[0] - r1[0]) * dn > 1e-4] + [r1]
    if rim and top_rim: r0 = sh.row_at(top - dn * rim_w); rows = [r0] + [r for r in rows if (r0[0] - r[0]) * dn > 1e-4]
    for a, b in zip(rows, rows[1:]): strip(pts(a), pts(b), sw, v(a[0]), v(b[0]))
    e = sh.rows[-1]
    if rim:
        strip(pts(rows[-1]), pts(rows[-1], rim_h), rim, 0.0, 0.1); strip(pts(rows[-1], rim_h), pts(e, rim_h), rim, 1, 0.12)
        strip(pts(e, rim_h), pts(e, -thick), rim, 0.12, 0)
    else: strip(pts(e), pts(e, -thick), sw, 0.05, 0)
    if rim and top_rim:
        t = sh.rows[0]
        strip(pts(t, -thick), pts(t, rim_h), rim, 1, 0.9); strip(pts(t, rim_h), pts(rows[0], rim_h), rim, 1, 0.12); strip(pts(rows[0], rim_h), pts(rows[0]), rim, 0.1, 0)
    if not full:  # (the thickness of its two ends)
        for k in (0, ns):
            for a, b in zip(sh.rows, sh.rows[1:]):
                i = len(verts); lift = rim_h if rim else 0
                verts.extend([sh.at(ang[k], *a, lift * 0.5), sh.at(ang[k], *b, lift), sh.at(ang[k], *b, -thick), sh.at(ang[k], *a, -thick)])
                faces.append((i, i + 1, i + 2, i + 3)); uvs.append([swatch_uv(rim or sw, 0.5, x) for x in (0.9, 0.9, 0.5, 0.5)])
    if cap is not None:
        i = len(verts); verts.extend(pts(sh.rows[0])); verts.append(sh.c + sh.za * cap)
        for k in range(ns): faces.append((i + k, i + k + 1, i + ns + 1)); uvs.append([swatch_uv(sw, U[k], 0.82), swatch_uv(sw, U[k + 1], 0.82), swatch_uv(sw, 0.5, 0.88)])
    p.add(verts, faces, uvs, bones)


class Form(Sheet):
    """A Sheet with muscle: `bump`(a, z) metres stand out of it at an angle and a height."""
    def __init__(self, *a, bump=None, **k): super().__init__(*a, **k); self.bump = bump
    def at(self, a, z, s, fwd=0.0, out=0.0): return super().at(a, z, s, fwd, out + (self.bump(a, z) if self.bump else 0.0))


def patch(p, sw, F, edge, bones, nz=8, step=7, thick=0.02, out=0.0, uv=None):
    """A piece of the Sheet F between two lines across it: `edge` = [(angle, top, bottom) ...], straight from one to the next
    (so a neckline, a pointed hem), its edge given a thickness. uv: (a, z) -> (u, v) in the swatch."""
    cols = []
    for (a0, t0, b0), (a1, t1, b1) in zip(edge, edge[1:]):
        m = max(1, math.ceil(abs(a1 - a0) / step)); cols += [(a0 + (a1 - a0) * k / m, t0 + (t1 - t0) * k / m, b0 + (b1 - b0) * k / m) for k in range(m)]
    cols.append(edge[-1]); n, zt, zb = len(cols), max(c[1] for c in cols), min(c[2] for c in cols)
    uv = uv or (lambda a, z: ((a - cols[0][0]) / (cols[-1][0] - cols[0][0]), 0.28 + 0.6 * (z - zb) / (zt - zb)))
    V_, U_ = [], []
    for a, t, b in cols:
        for k in range(nz + 1): z = t + (b - t) * k / nz; V_.append(F.at(a, *F.row_at(z), out)); U_.append(uv(a, z))
    F_ = [(i * (nz + 1) + k, (i + 1) * (nz + 1) + k, (i + 1) * (nz + 1) + k + 1, i * (nz + 1) + k + 1) for i in range(n - 1) for k in range(nz)]
    p.add(V_, F_, [[swatch_uv(sw, *(min(1, max(0, x)) for x in U_[i])) for i in f] for f in F_], bones)
    rim = [i * (nz + 1) for i in range(n)] + [(n - 1) * (nz + 1) + k for k in range(1, nz + 1)] + [i * (nz + 1) + nz for i in range(n - 2, -1, -1)] + list(range(nz - 1, 0, -1))
    az = [(cols[i // (nz + 1)][0], cols[i // (nz + 1)][1] + (cols[i // (nz + 1)][2] - cols[i // (nz + 1)][1]) * (i % (nz + 1)) / nz) for i in rim]
    m = len(rim); W_ = [V_[i] for i in rim] + [F.at(a, *F.row_at(z), out - thick) for a, z in az]
    F_ = [((i + 1) % m, i, m + i, m + (i + 1) % m) for i in range(m)]
    p.add(W_, F_, [[swatch_uv(sw, 0.5, 0.05)] * 4 for _ in F_], bones)


def ribbon(p, sw, F, L, width, h, bones, closed=False, D=0.0056, side=1, step=9, base=0.0):
    """A raised strip along the line L = [(angle, height) ...] on the Sheet F, on one side of it (side 0: astride it).
    D: metres to a degree there."""
    K_ = []
    for i in range(len(L) - (0 if closed else 1)):
        (a0, z0), (a1, z1) = L[i], L[(i + 1) % len(L)]; m = max(1, math.ceil(max(abs(a1 - a0) / step, abs(z1 - z0) / 0.07)))
        K_ += [(a0 + (a1 - a0) * k / m, z0 + (z1 - z0) * k / m) for k in range(m)]
    if not closed: K_.append(L[-1])
    n = len(K_); rows = [[], [], [], []]
    nrm = lambda u, v: (lambda x, y, l: (-y / l, x / l) if l > 1e-9 else None)((v[0] - u[0]) * D, v[1] - u[1], math.hypot((v[0] - u[0]) * D, v[1] - u[1]))
    for i in range(n):
        g, j = K_[(i - 1) % n] if closed or i else K_[i], K_[(i + 1) % n] if closed or i < n - 1 else K_[i]
        n0, n1 = nrm(g, K_[i]) or nrm(K_[i], j), nrm(K_[i], j) or nrm(g, K_[i])
        x, y = n0[0] + n1[0], n0[1] + n1[1]; l = math.hypot(x, y) or 1; x, y = x / l, y / l; k = width / max(0.6, x * n0[0] + y * n0[1])
        def go(f, o): f = f * side if side else f - 0.5; z = K_[i][1] + y * k * f; return F.at(K_[i][0] + x * k * f / D, *F.row_at(z), o + base)
        rows[0].append(go(0, -0.045 if side else -0.004)); rows[1].append(go(0 if side else 0.2, h * (0.75 if side else 1))); rows[2].append(go(0.5 if side else 0.8, h)); rows[3].append(go(1, -0.004))
    for A, B, va, vb in zip(rows, rows[1:], (0.0, 0.3, 1.0), (0.3, 1.0, 0.25)):
        F_ = [(i, n + i, n + (i + 1) % n, (i + 1) % n)[::-1 if side < 0 else 1] for i in range(n if closed else n - 1)]
        p.add(A + B, F_, [[swatch_uv(sw, 0.5, v) for v in (va, vb, vb, va)] for _ in F_], bones)


def crest_pad(p, sw, rim, at, bones, W, outline, start, end, arch=0.1, spread=1.0, thick=0.03, rim_w=0.035, rim_h=0.012, back=None, nt=6):
    """A curved plate springing off the left shoulder at `at`, W wide from front to back: it sets out along `start` and bends to `end`
    ((x, z) directions), as long at each place across it as `outline` says ([(u, length) ...], u from -1, the front, to 1, the back).
    `arch`: how far its front and back hang lower than its middle; `spread`: its width at the tip against its root."""
    at = V(*at); R = max(l for _, l in outline)
    d0, d1 = math.atan2(start[1], start[0]), math.atan2(end[1], end[0])
    def path(s):  # (a bend, evenly spread along its length)
        k = max(1e-4, d1 - d0) if d1 >= d0 else min(-1e-4, d1 - d0); q = d0 + k * s / R
        return R / k * (math.sin(q) - math.sin(d0)), R / k * (math.cos(d0) - math.cos(q)), q
    us = []
    for (u0, l0), (u1, l1) in zip(outline, outline[1:]): m = max(1, math.ceil((u1 - u0) / 0.34)); us += [(u0 + (u1 - u0) * k / m, l0 + (l1 - l0) * k / m) for k in range(m)]
    us.append(outline[-1]); e = rim_w / W
    us = [us[0], (us[0][0] + e, us[0][1] + (us[1][1] - us[0][1]) * min(1, e / (us[1][0] - us[0][0])))] + [q for q in us[1:-1] if -1 + e * 1.4 < q[0] < 1 - e * 1.4] + [(us[-1][0] - e, us[-1][1] + (us[-2][1] - us[-1][1]) * min(1, e / (us[-1][0] - us[-2][0]))), us[-1]]
    n = len(us)
    def P(i, t, o):
        u, l = us[i]; x, z, q = path(l * t); N = V(-math.sin(q), 0, math.cos(q)); w = W * (1 + (spread - 1) * l * t / R)
        return at + V(x, u * w, z) - N * arch * u * u + N * o
    ts = lambda l: [0.0] + [k / nt * (1 - rim_w / l) for k in range(1, nt + 1)] + [1.0]
    for sd, s in ((1, sw), (-1, back or sw)):
        V_, edge = [], lambda i, j: i in (0, n - 1) or j == nt + 1
        for i in range(n):
            for j, t in enumerate(ts(us[i][1])): V_.append(P(i, t, sd * (thick / 2 + (rim_h if edge(i, j) else 0))))
        m = nt + 2; F_, U_ = [], []
        for i in range(n - 1):
            for j in range(m - 1):
                f = (i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j); F_.append(f[::sd]); r = i in (0, n - 2) or j == m - 2
                U_.append([swatch_uv(rim, 0.5, 0.9 if edge(k // m, k % m) else 0.35) if r else swatch_uv(s, 0.5 + us[k // m][0] / 2, 0.05 + 0.9 * (k % m) / m) for k in F_[-1]])
        p.add(V_, F_, U_, bones)
    ring = [(i, 1.0) for i in range(n)]; ring = [(0, t / 3) for t in range(3)] + ring + [(n - 1, 1 - t / 3) for t in range(1, 4)]
    a, b = [P(i, t, thick / 2 + rim_h) for i, t in ring], [P(i, t, -thick / 2 - rim_h) for i, t in ring]; m = len(ring)
    F_ = [(i, m + i, m + i + 1, i + 1) for i in range(m - 1)]; p.add(a + b, F_, [[swatch_uv(rim, 0.5, v) for v in (0.95, 0.6, 0.6, 0.95)] for _ in F_], bones)


def chest_form(k=1.0, rx=0.29, ry=0.285, back=0.23, soft=1.0):
    """The body's own shape under a close-fitting chest piece, muscled in front (soft: less so), k times as wide as plate's."""
    def bump(a, z):
        q = abs((a + 180) % 360 - 180)
        b = 0.05 * math.exp(-((q - 25) / 18) ** 2 - ((z - 1.045) / 0.07) ** 2) - 0.012 * math.exp(-((q - 27) / 24) ** 2 - ((z - 0.945) / 0.018) ** 2)
        for zz in (0.9, 0.825): b += 0.016 * math.exp(-((q - 11) / 8) ** 2 - ((z - zz) / 0.03) ** 2)
        return b * soft
    return Form((0, 0, 0), (0, 0, 1), (0, -1, 0), rx * k, ry * k, [(1.24, 0.72), (1.18, 0.86), (1.1, 0.99), (1.02, 1.04), (0.94, 1.02), (0.86, 1.0), (0.78, 1.04), (0.68, 1.1), (0.56, 1.17), (0.4, 1.25)], -180, 180, back=back, bump=bump)


def vest(p, sw, rim, F, neck=0.13, hem=0.68, dip=0.0, lines=(), line=None, w=0.02, wide=34, bones=None, thick=0.022, out=0.008, split=None):
    """A close-fitting front on chest_form's F: cut to a V `neck` deep and, below, `dip` to a point, bound in `rim`, `lines` raised on it
    in `line` (each drawn both sides). split: open down the middle by so many degrees at the foot."""
    bones = bones or {'chest': 0.6, 'spine': 0.4}
    E = [(-90, 1.1, hem + 0.03), (-62, 1.18, hem + 0.02), (-wide, 1.215, hem), (0, 1.215 - neck, hem - dip), (wide, 1.215, hem), (62, 1.18, hem + 0.02), (90, 1.1, hem + 0.03)]
    patch(p, sw, F, E, bones, nz=12, step=6, thick=thick, out=out)
    if rim: ribbon(p, rim, F, [(a, t) for a, t, _ in E], w, 0.012, bones, side=-1, base=out); ribbon(p, rim, F, [(a, b) for a, _, b in E], w, 0.012, bones, base=out)
    for L in lines:
        for q in ((-1, 1) if any(a for a, _ in L) else (1,)): ribbon(p, line or rim, F, [(q * a, z) for a, z in L], w * 0.7, 0.009, bones, side=0, base=out, step=6)


def face_helm(new, new_dark, done, SH, HEAD, dark, sw, border, back=None, eyes='slant', slit=5.5, keel=0.1, chin=0.09, w=0.034, h=0.026, g=0.0):
    """A closed helm with a face plate, as WoW's: eye openings either side of the nose running into one slit down
    the middle to the chin, a raised `border` all round the opening and another along the plate's lower edge.
    `new`, `new_dark`: fresh parts (metal, and matt for the dark inside); SH: a Sheet round the head; g: drawn in by so much."""
    p = new()
    sheet(p, back or sw, HEAD, SH(0.44 - g, 0.49 - g, [(2.14, 0.32), (2.06, 0.67), (1.96, 0.89), (1.85, 1.0)], 0, 360), ns=18, cap=2.18)
    sheet(p, back or sw, HEAD, SH(0.44 - g, 0.47 - g, [(1.93, 0.88), (1.8, 0.995), (1.55, 1.03), (1.36, 1.05), (1.235, 1.06)], 84, 276), ns=12, rim=border, rim_w=0.03)
    M = SH(0.455 - g, 0.52 - g, [(1.98, 0.81), (1.9, 0.98), (1.78, 1.05), (1.6, 1.07, 0.02), (1.42, 1.06, 0.015), (1.3, 1.05, -0.02), (1.1, 1.05, -0.09)], -98, 98, keel=keel, kw=52)
    at = lambda a, z, out=0.0: M.at(a, *M.row_at(z), out)
    # the opening, its right half: along the brow, round the eye's corner, back to the nose and down the slit
    E = dict(slant=[(0, 1.775), (14, 1.8), (36, 1.865), (56, 1.885), (61, 1.83), (52, 1.755), (32, 1.7), (15, 1.672), (slit, 1.62), (slit, 1.46), (slit, 1.31), (0, 1.285)],
             wide=[(0, 1.79), (14, 1.81), (36, 1.86), (58, 1.875), (64, 1.82), (56, 1.72), (34, 1.66), (15, 1.64), (slit, 1.6), (slit, 1.46), (slit, 1.31), (0, 1.285)],
             tee=[(0, 1.762), (20, 1.772), (46, 1.785), (51, 1.75), (45, 1.712), (28, 1.7), (9.5, 1.692), (8, 1.6), (6.5, 1.5), (5, 1.43), (0, 1.39)],
             hood=[(0, 1.93), (11, 1.88), (25, 1.78), (35, 1.64), (30, 1.48), (18, 1.34), (0, 1.25)])[eyes]
    wide_ = max(range(len(E)), key=lambda i: E[i][0]); foot = lambda a: 1.265 - chin * max(0.0, 1 - abs(a) / 48)
    def edge(P_, mid):  # the stretch of the opening's edge over an angle
        for (a0, z0), (a1, z1) in zip(P_, P_[1:]):
            if min(a0, a1) < mid < max(a0, a1): return lambda a: z0 + (z1 - z0) * (a - a0) / (a1 - a0)
    def fill(a0, a1, hi, lo, n):  # a stretch of the plate between two edges, both sides of the nose
        for q in (-1, 1):
            V_, F_, U_ = [], [], []
            for a in (a0, a1):
                for k in range(n + 1): z = hi(a) + (lo(a) - hi(a)) * k / n; V_.append((at(q * a, z), a, z))
            for k in range(n): F_.append((k, k + 1, n + 2 + k, n + 1 + k)[::q])
            uv = lambda i: swatch_uv(sw, 0.5 + q * V_[i][1] / 200, min(1, max(0, (V_[i][2] - 1.17) / 0.82)))
            p.add([v[0] for v in V_], F_, [[uv(i) for i in f] for f in F_], HEAD)
    cuts = sorted({0, slit, 98, 72, 85, 7 + slit, 24, 44, *(a for a, _ in E)})
    for a0, a1 in zip(cuts, cuts[1:]):
        mid = (a0 + a1) / 2
        hi, lo = edge(E[:wide_ + 1], mid), edge(E[wide_:], mid)
        if hi: fill(a0, a1, lambda a: 1.98, hi, 3); fill(a0, a1, lo, foot, 2 if mid < slit else 5)
        else: fill(a0, a1, lambda a: 1.98, foot, 7)
    ribbon(p, border, M, E + [(-a, z) for a, z in E[-2:0:-1]], w, h, HEAD, closed=True, D=0.0088)
    ribbon(p, border, M, [(a, foot(a)) for a in (-98, -74, -48, -24, 0, 24, 48, 74, 98)], w, h, HEAD, D=0.0088)
    done(p)
    p = new_dark(); sheet(p, dark, HEAD, SH(0.42 - g, 0.485 - g, [(1.96, 0.9), (1.8, 1.0), (1.6, 1.02), (1.42, 1.03), (1.2, 0.9)], -98, 98), ns=10); done(p)


# ── Paint ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def value(u, v, cu, cv, seed):
    """Smooth noise 0..1 over a swatch, cu by cv blotches, wrapping across u."""
    g = np.random.default_rng(seed).random((cv + 2, cu)).astype(np.float32)
    x, y = u[..., 0] * cu, v[..., 0] * cv
    x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int).clip(0, cv); fx, fy = x - x0, y - y0
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy); x0 %= cu; x1 = (x0 + 1) % cu
    return ((g[y0, x0] * (1 - fx) + g[y0, x1] * fx) * (1 - fy) + (g[y0 + 1, x0] * (1 - fx) + g[y0 + 1, x1] * fx) * fy)[..., None]


def worn(c, seed=1, lo=0.62, hi=1.12, wear=1.0):
    """Worn metal in colour c: blotched and brushed, scratched, nicked. Its lit parts lean to white, its dark to blue."""
    c = hexc(c)
    def fn(u, v):
        k = lo + (hi - lo) * v
        k = k * (1 + (value(u, v, 4, 5, seed) - 0.5) * 0.3 + (value(u, v, 16, 16, seed + 1) - 0.5) * 0.12)
        g = np.random.default_rng(seed + 2)
        for _ in range(int(8 * wear)):  # (scratches: a lit line beside a dark one)
            x, y, a, l = g.random(), g.uniform(0.12, 0.9), g.uniform(0.6, 2.2), g.uniform(0.04, 0.1)
            dx, dy = u - x, v - y; t = dx * math.cos(a) + dy * math.sin(a); d = -dx * math.sin(a) + dy * math.cos(a)
            on = np.abs(t) < l
            k = k + on * (0.22 * (np.abs(d) < 0.006) - 0.18 * (np.abs(d - 0.013) < 0.007))
        for _ in range(int(6 * wear)):  # (dents: dark above, lit below)
            x, y, r = g.random(), g.uniform(0.15, 0.85), g.uniform(0.03, 0.06)
            d = np.sqrt((u - x) ** 2 + (v - y) ** 2) / r
            k = k + (d < 1) * (1 - np.clip(d, 0, 1)) * np.clip(-(v - y) / r, -1, 1) * 0.5
        return tone(c, k)
    return fn


def tone(c, k):
    """Colour c at brightness k: past its own it goes towards white, below towards a cool dark."""
    hi, lo = np.clip(k - 1, 0, 1), np.clip(1 - k, 0, 1)
    out = c[None, None] * np.clip(k, 0, 1.25)
    return out + (1 - out) * hi * 0.55 + np.array([0.0, 0.006, 0.02], dtype=np.float32) * lo


def edged(base, rivets=0, seams=(), under=0.2, lip=0.07, ink=0.4):
    """A sheet of `base`: in shadow at the top where the one above laps it, a bright worn lower edge with a dark line
    over it, `rivets` along that edge, and upright `seams` (at u)."""
    def fn(u, v):
        out = np.array(np.broadcast_to(base(u, v), u.shape[:2] + (3,)), dtype=np.float32)
        out *= 1 - 0.55 * ss(1 - under, 1.0, v)
        nick = value(u, v, 24, 3, 91)
        out = np.where(v < lip, out + (1 - out) * (0.25 + 0.4 * nick), out)
        out *= 1 - (1 - ink) * np.exp(-((v - lip - 0.02) / 0.016) ** 2)
        for s in seams:
            out *= 1 - 0.6 * np.exp(-((u - s) / 0.012) ** 2); out += 0.16 * np.exp(-((u - s - 0.026) / 0.01) ** 2)
        if rivets:
            x = (u * rivets) % 1 - 0.5; y = (v - lip - 0.1) * rivets
            d = np.sqrt(x * x + y * y)
            out = np.where(d < 0.2, out * 0.35, out)
            dome = np.sqrt((x + 0.03) ** 2 + (y - 0.04) ** 2)
            out = np.where(d < 0.14, out * 2.2 + 0.28 * np.clip(1 - dome / 0.12, 0, 1), out)
        return out
    return fn


def engraved(base, trim, kind):
    """`base` with a pattern worked into it in the trim's metal: 'flutes' (an inlaid border round fanning flutes), 'knot' (a border and
    chevrons) or 'rib' (raised flutes in the sheet's own metal)."""
    t = hexc(trim)
    def fn(u, v):
        out = np.array(np.broadcast_to(base(u, v), u.shape[:2] + (3,)), dtype=np.float32)
        if kind == 'rib':
            f = np.cos((u - 0.5) * math.pi * 14); inside = ss(0.16, 0.24, v) * (1 - ss(0.78, 0.88, v))
            return out * (1 + inside * (0.42 * np.clip(f, 0, 1) - 0.45 * np.clip(-f, 0, 1) ** 2))
        x = np.abs(u - 0.5) * 2
        if kind == 'flutes':  # an inlaid border, and flutes fanning up from the waist
            e = np.minimum(1 - x, np.minimum(v - 0.13, 0.86 - v) * 1.6)
            m = (np.abs(e - 0.1) < 0.022) * 1.0
            a = np.arctan2(u - 0.5, v + 0.25); f = (a * 6.5 + 0.5) % 1 - 0.5; inside = ss(0.17, 0.22, e)
            out = out * (1 - inside * 0.55 * np.exp(-(f / 0.07) ** 2)) + inside * 0.17 * np.exp(-((f - 0.15) / 0.07) ** 2)
        else:
            w = np.abs(((u * 6) % 1) - 0.5) * 0.3
            m = ((np.abs(v - 0.62 - w) < 0.022) | (np.abs(v - 0.45 - w) < 0.022)) * 1.0
        sh = np.roll(np.roll(m, -2, 0), 2, 1)
        out = out * (1 - 0.6 * np.clip(sh - m, 0, 1))
        return out * (1 - m) + t[None, None] * m * (0.75 + 0.6 * v)
    return fn


def rolled(c, seed=3, beads=0):
    """A rim's strip: a rolled edge, lit along its crown, dark either side; `beads` along it."""
    c = hexc(c)
    def fn(u, v):
        k = 0.55 + 0.85 * np.exp(-((v - 0.62) / 0.2) ** 2) + (value(u, v, 22, 3, seed) - 0.5) * 0.4
        if beads:
            x = np.abs(((u * beads) % 1) - 0.5); k = k * (1 - 0.55 * np.exp(-((x - 0.5) / 0.09) ** 2))
        return tone(c, k)
    return fn
