# Leather armour that reads as leather (Steve, 2026-12-23, after plate: platekit.py): panels with a thickness that lap
# over one another, piped and stitched along their edges, with laces, straps, buckles, fur and folded cuffs, over an
# atlas painted as worn hide (grain, creases, scuffs, edges rubbed pale). Used by leather.py; the parts hang on the
# bones as armourkit's do.
import math
import numpy as np
from gnollkit import V, swatch_uv, ss, tube, blade_geo
from armourkit import hexc, box, band
from platekit import Sheet, sheet, value


# ── Paint ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def warm(c, k):
    """Colour c at brightness k: past its own it goes towards a pale tan, below towards a warm dark."""
    hi, lo = np.clip(k - 1, 0, 1), np.clip(1 - k, 0, 1)
    out = c[None, None] * np.clip(k, 0, 1.3)
    return out + (np.array([0.95, 0.84, 0.68], dtype=np.float32) - out) * hi * (0.1 + 0.3 * min(1.0, float(c.max()) * 1.4)) + np.array([0.012, 0.005, 0.008], dtype=np.float32) * lo


def hide(c, seed=1, lo=0.66, hi=1.1, creases=7):
    """Worn hide in colour c: blotched where it's been handled, a pebbled grain, creases (a dark line, lit under it)
    and scuffs rubbed pale."""
    c = hexc(c)
    def fn(u, v):
        k = lo + (hi - lo) * v
        k = k * (1 + (value(u, v, 3, 4, seed) - 0.5) * 0.42 + (value(u, v, 9, 9, seed + 1) - 0.5) * 0.2 + (value(u, v, 48, 48, seed + 2) - 0.5) * 0.2)
        g = np.random.default_rng(seed + 3)
        for _ in range(creases):
            x, y, a, l, b = g.random(), g.uniform(0.15, 0.85), g.uniform(-0.5, 0.5), g.uniform(0.06, 0.16), g.uniform(-1.5, 1.5)
            t = (u - x) * math.cos(a) + (v - y) * math.sin(a); d = -(u - x) * math.sin(a) + (v - y) * math.cos(a) - b * t * t
            on = np.clip(1 - np.abs(t) / l, 0, 1)
            k = k - on * 0.34 * np.exp(-(d / 0.008) ** 2) + on * 0.2 * np.exp(-((d + 0.017) / 0.01) ** 2)
        scuff = ss(0.62, 0.86, value(u, v, 7, 6, seed + 4)) * value(u, v, 30, 14, seed + 5)
        return warm(c, k + scuff * 0.3)
    return fn


def panel(base, thread=0xd8c49a, stitch=16, studs=0, metal=None, under=0.18, lip=0.05, seams=(), top=False):
    """A panel cut from `base`: in shadow at the top where the one above laps it, its cut edge rubbed pale with a line
    of stitching over it (`stitch` stitches across; `top`: along its top too), `studs` along that, upright `seams`."""
    th = hexc(thread); mt = hexc(metal) if metal is not None else None
    def fn(u, v):
        out = np.array(np.broadcast_to(base(u, v), u.shape[:2] + (3,)), dtype=np.float32)
        out *= 1 - 0.5 * ss(1 - under, 1.0, v)
        nick = value(u, v, 24, 3, 77)
        out = np.where(v < lip, out + (np.array([0.93, 0.8, 0.62], dtype=np.float32) - out) * (0.12 + 0.3 * nick), out)
        out *= 1 - 0.55 * np.exp(-((v - lip - 0.012) / 0.012) ** 2)
        def sewn(out, d, along, n):
            groove = np.exp(-(d / 0.024) ** 2); on = (np.abs(((along * n) % 1) - 0.5) < 0.3) & (np.abs(d) < 0.011)
            return np.where(on, th[None, None] * (0.8 + 0.3 * v), out * (1 - 0.4 * groove))
        if stitch:
            out = sewn(out, v - lip - 0.065, u, stitch)
            if top: out = sewn(out, v - 0.88, u, stitch)
        for s in seams: out = sewn(out, u - s, v, stitch or 14)
        if studs and mt is not None:
            x = (u * studs) % 1 - 0.5; y = (v - lip - 0.16) * studs; d = np.sqrt(x * x + y * y)
            dome = np.sqrt((x + 0.04) ** 2 + (y - 0.06) ** 2)
            out = np.where(d < 0.27, out * 0.4, out)
            out = np.where(d < 0.2, mt[None, None] * (0.6 + 0.9 * np.clip(1 - dome / 0.22, 0, 1)), out)
        return out
    return fn


def piping(c, seed=5):
    """An edge's rolled strip of hide: lit along its crown, whip-stitched round."""
    c = hexc(c)
    def fn(u, v):
        k = 0.55 + 0.7 * np.exp(-((v - 0.6) / 0.24) ** 2) + (value(u, v, 20, 3, seed) - 0.5) * 0.3
        k = k * (1 - 0.4 * np.exp(-((((u * 18 + v * 0.7) % 1) - 0.5) / 0.1) ** 2))
        return warm(c, k)
    return fn


def scales(c, tip=None, across=11, down=8):
    """Overlapping scales of hide, each round-lipped, lit along its lip (in `tip`) with a dark line under it."""
    sm = hexc(c); st = hexc(tip) if tip is not None else np.minimum(sm * 1.5 + 0.06, 1)
    def fn(u, v):
        x, y = u * across, v * down
        def row(n):
            fx = ((x + 0.5 * (n % 2)) % 1.0) - 0.5
            return y - n - 0.45 * (1 - np.sqrt(np.clip(1 - (2 * fx) ** 2, 0, 1)))
        n = np.floor(y); d = row(n); below = d < 0; d2 = row(n - 1); d = np.where(below, d2, d)
        k = 1.12 - 0.6 * np.clip(d, 0, 1.2) - 0.35 * np.exp(-(np.where(below, d2 - 1, 1) / 0.1) ** 2) + (value(u, v, 9, 7, 31) - 0.5) * 0.25
        lip = np.exp(-((d - 0.12) / 0.08) ** 2); ink = np.exp(-(d / 0.05) ** 2)
        return (sm[None, None] * k * (1 - lip * 0.6) + st[None, None] * lip * 0.6) * (1 - 0.6 * ink)
    return fn


def woven(c, seed=7, folds=5):
    """Cloth: soft upright folds, a weave, a hem."""
    c = hexc(c)
    def fn(u, v):
        f = np.sin(u * math.pi * 2 * folds + (value(u, v, 5, 3, seed) - 0.5) * 3)
        k = (0.74 + 0.34 * v) * (1 + 0.17 * f + (value(u, v, 4, 4, seed + 1) - 0.5) * 0.25) + 0.05 * np.sin(u * 400) * np.sin(v * 400)
        k = k * (1 - 0.4 * np.exp(-((v - 0.07) / 0.012) ** 2))
        return warm(c, k)
    return fn


def pelt(c, seed=9):
    """Fur: strands in locks, dark at the root and pale at the tips (v 0)."""
    c = hexc(c)
    def fn(u, v):
        lock = value(u + 0.03 * np.sin(v * 9), v, 14, 4, seed); hair = value(u, v, 56, 5, seed + 1)
        return warm(c, 0.55 + 0.4 * (1 - v) + 0.4 * (lock - 0.3) + 0.35 * (hair - 0.5))
    return fn


# ── Parts ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def cowl(p, sw, hem, c, rings, bones, ns=16, cap=None, tip=(0, 0), r=0.022):
    """A hood round (x, y) = c: rings of (z, rx, front depth, back depth, half the opening's angle in degrees: 0 closed),
    its edge round the face rolled into a hem in swatch `hem`, closed at the height `cap` (drawn to `tip`)."""
    verts, faces, fuv, edge = [], [], [], [[], []]
    z0, z1 = rings[0][0], cap if cap is not None else rings[-1][0]
    for z, rx, rf, rb, o in rings:
        for k in range(ns + 1):
            a = math.radians(o + (360 - 2 * o) * k / ns)
            fold = 1 + 0.018 * math.cos(5 * a) * (1 if z < 1.5 else 0.3)
            y = -(rf if math.cos(a) > 0 else rb) * math.cos(a)
            verts.append(V(c[0] + rx * math.sin(a) * fold, c[1] + y * fold, z))
        if o > 0: edge[0].append(verts[-ns - 1]); edge[1].append(verts[-1])
    vv = lambda z: (z - z0) / (z1 - z0)
    for i in range(len(rings) - 1):
        for k in range(ns):
            a = i * (ns + 1) + k; b = a + ns + 1
            faces.append((a, a + 1, b + 1, b)); va, vb = vv(rings[i][0]), vv(rings[i + 1][0])
            fuv.append([swatch_uv(sw, k / ns, va), swatch_uv(sw, (k + 1) / ns, va), swatch_uv(sw, (k + 1) / ns, vb), swatch_uv(sw, k / ns, vb)])
    if cap is not None:
        verts.append(V(c[0] + tip[0], c[1] + tip[1], cap)); t = len(verts) - 1; n = (len(rings) - 1) * (ns + 1)
        for k in range(ns): faces.append((n + k, n + k + 1, t)); fuv.append([swatch_uv(sw, k / ns, 0.92), swatch_uv(sw, (k + 1) / ns, 0.92), swatch_uv(sw, 0.5, 1)])
    p.add(verts, faces, fuv, bones)
    top = next((q for q in rings if q[4] == 0), None)
    path = edge[0] + ([V(c[0], c[1] - top[2], top[0])] if top else []) + edge[1][::-1]
    tube(p, hem, path, [r] * len(path), bones, sides=6)


def tuft_ring(p, sw, c, za, front, rx, ry, L, n, bones, a0=0, a1=360, flare=0.5, w=None, seed=0):
    """Fur: a ring of pointed locks hanging from the ellipse (rx, ry) round c the way -za points, spread by `flare`."""
    g = np.random.default_rng(seed + n)
    c, za = V(*c), V(*za).normalized(); f = V(*front); f = (f - za * f.dot(za)).normalized(); s = za.cross(f)
    w = w or 2.9 * math.pi * max(rx, ry) * abs(a1 - a0) / 360 / n
    full = abs(a1 - a0) >= 359
    for k in range(n):
        a = math.radians(a0 + (a1 - a0) * (k + (0 if full else 0.5)) / n)
        out = s * math.sin(a) + f * math.cos(a); at = c + s * (rx * math.sin(a)) + f * (ry * math.cos(a))
        l = L * g.uniform(0.95, 1.45)
        D = (out * flare - za + (za.cross(out)) * g.uniform(-0.25, 0.25)).normalized()
        blade_geo(p, sw, at + za * L * 0.1, D, za.cross(out), l, w, t=w * 0.55, bend=out * -0.1 * l, bones=bones)


def lace(p, sw, at, z0, z1, w, rows, bones, r=0.009):
    """Lacing: crosses up from z0 to z1, `w` either side of the middle; at(x, z) gives the point on the surface."""
    h = (z1 - z0) / rows
    for i in range(rows):
        for q in (-1, 1): tube(p, sw, [at(-w * q, z0 + h * i), at(0, z0 + h * (i + 0.5)), at(w * q, z0 + h * (i + 1))], [r] * 3, bones, sides=4)


def buckle(p, sw, c, n, up, w, h, bones, t=0.011):
    """A buckle's frame and tongue, facing `n`, `up` across the strap, w and h its half-sizes."""
    c, n = V(*c), V(*n).normalized(); u = V(*up); u = (u - n * u.dot(n)).normalized(); s = u.cross(n)
    q = [c + s * w * a + u * h * b for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]
    for a, b in zip(q, q[1:]): d = (b - a).normalized() * t * 0.7; tube(p, sw, [a - d, b + d], [t, t], bones, sides=4)
    tube(p, sw, [c - s * w, c + s * w * 1.05 + n * t], [t * 0.7, t * 0.6], bones, sides=4)
