# Leather armour that reads as leather (Steve, 2026-12-23, after plate: platekit.py): panels with a thickness that lap
# over one another, piped and stitched along their edges, with laces, straps, buckles, fur and folded cuffs, over an
# atlas painted as worn hide (grain, creases, scuffs, edges rubbed pale). Used by leather.py; the parts hang on the
# bones as armourkit's do.
import math
import numpy as np
from gnollkit import V, swatch_uv, ss, tube, blade_geo
import bpy
from armourkit import hexc, shell, ft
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


def embroidered(base, thread, reps=8):
    """A border: `base` between two corded lines, a scroll of diamonds and dots worked along it in `thread`."""
    t = hexc(thread)
    def fn(u, v):
        out = np.array(np.broadcast_to(base(u, v), u.shape[:2] + (3,)), dtype=np.float32) * 0.85
        x = np.abs(((u * reps) % 1) - 0.5); y = np.abs(v - 0.5)
        d = x * 1.1 + y * 1.5
        m = (np.abs(d - 0.36) < 0.055) | (d < 0.13) | (np.hypot((x - 0.5) * 1.1, y * 1.3) < 0.09) | (np.abs(y - 0.41) < 0.045)
        m = m * 1.0; sh = np.roll(np.roll(m, -2, 0), 2, 1)
        lit = 0.75 + 0.45 * v + 0.35 * np.sin((u * reps * 9 + v * 14) * 2 * math.pi) * 0.35
        return out * (1 - 0.55 * np.clip(sh - m, 0, 1)) * (1 - m) + t[None, None] * m * lit
    return fn


def brocade(base, c, across=4, down=5):
    """Cloth with a figure woven in, its thread `c` catching the light: a lattice of petalled flowers."""
    t = hexc(c)
    def fn(u, v):
        n = np.floor(v * down); x = ((u * across + 0.5 * (n % 2)) % 1) - 0.5; y = ((v * down) % 1) - 0.5
        r = np.hypot(x, y); a = np.arctan2(y, x)
        m = (np.abs(r - 0.24 - 0.09 * np.cos(4 * a)) < 0.045) | (r < 0.07)
        return base(u, v) * (1 - 0.5 * m) + t[None, None] * m * 0.5 * (0.6 + 0.5 * v)
    return fn


def rings(c, across=16, down=13):
    """Mail: rows of little rings, dark between, lit at the top of each, blotched with wear."""
    m = hexc(c)
    def fn(u, v):
        x, y = u * across, v * down; x = x + 0.5 * (np.floor(y) % 2)
        d = np.hypot((x % 1) - 0.5, ((y % 1) - 0.5) * 1.1); ring = np.exp(-((d - 0.34) / 0.13) ** 2)
        k = (0.28 + 1.05 * ring * (0.7 + 0.6 * (y % 1))) * (0.78 + 0.34 * v) * (1 + (value(u, v, 5, 5, 81) - 0.5) * 0.4)
        return m[None, None] * k + 0.12 * ring * np.clip((y % 1) - 0.6, 0, 1)
    return fn


def banded(base, cord, rows=5):
    """Bands of metal laced one over the next: each lit at its lower lip, dark under it, `cord` knotted through."""
    t = hexc(cord)
    def fn(u, v):
        y = (v * rows) % 1; x = ((u * 9) % 1) - 0.5
        out = base(u, v) * (1.05 - 0.4 * y + 0.4 * np.exp(-((y - 0.1) / 0.06) ** 2)) * (1 - 0.7 * np.exp(-(np.minimum(y, 1 - y) / 0.035) ** 2))
        on = (np.abs(x) < 0.09) & (np.abs(y - 0.5) < 0.27)
        return np.where(on, t[None, None] * (0.6 + 0.6 * y), np.where((np.abs(x) < 0.13) & (np.abs(y - 0.5) < 0.31), out * 0.45, out))
    return fn


def rock(c, vein=None, seed=83, cracks=1.0):
    """Rough stone: chipped facets and dark cracks, with `vein` glowing in them."""
    s = hexc(c); g = hexc(vein) if vein is not None else None
    def fn(u, v):
        a = value(u, v, 5, 5, seed); b = value(u, v, 11, 11, seed + 1); f = value(u, v, 40, 40, seed + 2)
        k = 0.62 + 0.3 * v + 0.55 * (np.round(a * 5) / 5 - 0.5) + 0.35 * (b - 0.5) + 0.2 * (f - 0.5)
        w = np.abs(value(u, v, 6, 6, seed + 3) - 0.5) / 0.045 / cracks
        crack, halo = np.clip(1 - w, 0, 1), np.clip(1 - w / 3.5, 0, 1)
        out = warm(s, k) * (1 - 0.75 * halo)
        return out if g is None else out + g[None, None] * (crack * 1.1 + halo * halo * 0.35)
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
        blade_geo(p, sw, at + za * L * 0.1, D, za.cross(out), l, w, t=w * 0.55, bend=out * -0.1 * l, bones=bones(at) if callable(bones) else bones)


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


def hang_weight(x, t):
    """What a skirt goes with, x to the side and t of the way down it (anything sewn to its hem goes with the same: t = 1)."""
    side = max(-1.0, min(1.0, x / 0.15)); hip = 1 - 0.75 * t
    return {'hips': hip, 'upperleg.l': (1 - hip) * (1 + side) / 2 + 1e-4, 'upperleg.r': (1 - hip) * (1 - side) / 2 + 1e-4}


def skirt(p, sw, top=0.7, bottom=0.14, r_top=(0.3, 0.29), r_bot=(0.38, 0.36), ns=30, rings=4, front_cut=0.0, hem=None, open_=0, edge=None, back=0.235, fold=0.055, hem_h=0.12):
    """A robe's skirt from the waist to the ankles: hung from the hips at the top, each side swinging more with its own
    thigh further down (so it follows her stride), in folds that deepen to a turned hem (swatch `hem`). front_cut opens a slit up the front (0: closed);
    open_ leaves it open in front all the way up, that many degrees either side at the foot (an over-robe), its edges rolled in `edge`. hem_h: how much of its height the hem takes."""
    verts, w = [], []
    n = ns + 1 if open_ else ns
    weight = hang_weight
    def ring_at(t, out=0.0):
        z = top + (bottom - top) * t; ring = []
        rx, ry = r_top[0] + (r_bot[0] - r_top[0]) * t + out, r_top[1] + (r_bot[1] - r_top[1]) * t + out
        o = math.radians(open_ * (0.35 + 0.65 * t))
        for k in range(n):
            a = o + (2 * math.pi - 2 * o) * k / ns; f = 1 + fold * t * math.cos(a * ns / 5)
            x, y = rx * f * math.sin(a), min(-ry * f * math.cos(a), back + out * 0.5)  # (flat behind, under the cape)
            verts.append(V(x, y, z)); ring.append(len(verts) - 1); w.append(weight(x, t))
        return ring
    rs = [ring_at(i / rings) for i in range(rings + 1)]
    faces, fuv = [], []
    def strip(A, B, s, v0, v1, slit_):
        for k in range(ns):
            if slit_ and k in (0, ns - 1): continue
            k2 = (k + 1) % n
            faces.append((A[k], B[k], B[k2], A[k2]))
            u = (k * 3 / ns) % 1; u1 = u + 3 / ns  # (three times round, so its grain stays fine)
            fuv.append([swatch_uv(s, u, v0), swatch_uv(s, u, v1), swatch_uv(s, u1, v1), swatch_uv(s, u1, v0)])
    slit = lambda i: front_cut and i >= rings * (1 - front_cut)
    for i in range(rings): strip(rs[i], rs[i + 1], sw, 1 - i / rings, 1 - (i + 1) / rings, slit(i))
    if hem:  # (the hem: a raised band round the foot of it)
        A, B, C = ring_at(1 - hem_h, 0.006), ring_at(1 - hem_h, 0.018), ring_at(1.01, 0.018); D = ring_at(1.01, -0.008)
        for a, b, v0, v1 in ((A, B, 1, 0.95), (B, C, 0.95, 0.05), (C, D, 0.05, 0)): strip(a, b, hem, v0, v1, slit(rings - 1))
    if open_ and edge:
        for k in (0, ns): tube(p, edge, [verts[r[k]] for r in rs], [0.016] * len(rs), [w[r[k]] for r in rs], sides=5)
    p.add(verts, faces, fuv, w)


def leaf_fan(p, sw, at, dirs, length, width, bones, curl=0.0):
    """Leaves or feathers, fanned out from `at` along each direction in dirs, their tips drooping by `curl`."""
    for i, d in enumerate(dirs):
        d = V(*d).normalized(); L = length * (1 - 0.12 * (i % 2)); dn = V(0, 0, -curl * L)
        tube(p, sw, [V(*at), V(*at) + d * L * 0.35, V(*at) + d * L * 0.7 + dn * 0.4, V(*at) + d * L + dn], [width * 0.35, width, width * 0.8, 0.0], bones, sides=4, squash=(0.22, 1))


def welt(p, sw, x):
    """A shoe's sole: a welt round the whole left foot, centred at x, bending at the toes."""
    verts, faces, uvs, w, n = [], [], [], [], 16
    for j, (z, k) in enumerate(((0.034, 1.0), (0.034, 1.09), (-0.004, 1.09), (-0.004, 0.6))):
        for i in range(n):
            a = 2 * math.pi * i / n; y = -0.075 - 0.198 * k * math.cos(a)
            verts.append(V(x + 0.108 * k * math.sin(a), y, z)); w.append({'toes.l': 1.0} if y < -0.13 else ft())
            if j: b = (j - 1) * n; i2 = (i + 1) % n; faces.append((b + i, b + i2, b + n + i2, b + n + i)); uvs.append([swatch_uv(sw, i / n, 0.9), swatch_uv(sw, (i + 1) / n, 0.9), swatch_uv(sw, (i + 1) / n, 0.5), swatch_uv(sw, i / n, 0.5)])
    p.add(verts, faces, uvs, w)


CAPE_OFF = 0.075


def own_cape(objs, slot, src, sw, rig, mat, name, off=CAPE_OFF):
    """A copy of her cape `src` in swatch `sw`, for the set to carry (hers hangs whole on the chest's bone; so does this)."""
    o = shell(src, lambda q: True, 0.0, sw, mat, name); objs[slot].append(o)
    o.data.transform(rig.matrix_world.inverted() @ bpy.data.objects[src].matrix_world); o.parent = rig; o.parent_type = 'OBJECT'
    o.matrix_parent_inverse.identity(); o.matrix_basis.identity()
    zs = [v.co.z for v in o.data.vertices]; xs = [v.co.x for v in o.data.vertices]; uv = o.data.uv_layers.active.data
    for l in o.data.loops:
        q = o.data.vertices[l.vertex_index].co
        uv[l.index].uv = swatch_uv(sw, (q.x - min(xs)) / (max(xs) - min(xs)), (q.z - min(zs)) / (max(zs) - min(zs)))
    top, drop = max(zs), max(zs) - min(zs)  # (standing off the back as it falls, so a belt's or skirt's edge doesn't cut through it on the slim races)
    for v in o.data.vertices: v.co.y += off * min(1.0, (top - v.co.z) / drop / 0.35)
    o.vertex_groups.clear(); o.vertex_groups.new(name='chest').add(range(len(o.data.vertices)), 1.0, 'REPLACE')
