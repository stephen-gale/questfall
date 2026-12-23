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
