# What the Tier 1 sets (Nether Rift X's: Might and Lawbringer in plate.py, Nightslayer, Giantstalker and Cenarion in
# leather.py, Arcanist, Prophecy, Felheart and Earthfury in cloth.py) are sculpted from, beyond the shared kits: cut-out
# plaques in raised frames, banded horns, jagged edges, diamond studs, and shoulders that stand up beside the head
# (weighted mostly to the chest: hung on the arm alone they'd swing down with it and vanish under the helm). Plus the
# patterns their atlases are painted with. Each set follows WoW's own (docs/mechanics.md, Gear looks).
import math
import numpy as np
from mathutils.geometry import tessellate_polygon
from gnollkit import V, tube, ball, blade_geo, swatch_uv, ss
from armourkit import hexc
from platekit import value

# A shoulder piece's weights: mostly the chest's, a little the arm's. Its part is placed by the shoulder (Part.anchor, armourkit.fit).
SHO = {'chest': 0.74, 'upperarm.l': 0.26}


# ── Parts ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def plaque(p, sw, rim, pts, at, X, Y, bones, thick=0.03, rim_w=0.022, rim_h=0.012, warp=None, back=None, uv=None):
    """A flat piece cut to the outline `pts` ((x, y), any simple shape, either way round) in the plane of X and Y at `at`, in a raised
    frame of swatch `rim` on both faces. `warp`(x, y) -> how far that point stands out of the plane; `back`: the far face's swatch."""
    at, X, Y = V(*at), V(*X).normalized(), V(*Y); Y = (Y - X * Y.dot(X)).normalized(); N = X.cross(Y)
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1])) < 0: pts = pts[::-1]
    n = len(pts); inner = []
    for i in range(n):  # (each corner moved in, along the bisector of its two edges)
        a, b, c = (np.array(pts[j % n], dtype=float) for j in (i - 1, i, i + 1))
        d1, d2 = (b - a) / np.linalg.norm(b - a), (c - b) / np.linalg.norm(c - b)
        n1, n2 = np.array((-d1[1], d1[0])), np.array((-d2[1], d2[0])); m = n1 + n2
        inner.append(tuple(b + m * rim_w / max(0.35, 1 + n1.dot(n2))))
    P = lambda q, z: at + X * q[0] + Y * q[1] + N * (z + (warp(*q) if warp else 0.0))
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]; x0, y0, w, h = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
    F = uv or (lambda x, y: ((x - x0) / w, (y - y0) / h))
    verts, faces, uvs = [], [], []
    def strip(A, B, s, va, vb):
        i = len(verts); verts.extend(A); verts.extend(B)
        for k in range(n):
            k2 = (k + 1) % n; faces.append((i + k, i + k2, i + n + k2, i + n + k)); u, u1 = (k * 0.31) % 1, (k * 0.31) % 1 + 0.3
            uvs.append([swatch_uv(s, min(1, u), va), swatch_uv(s, min(1, u1), va), swatch_uv(s, min(1, u1), vb), swatch_uv(s, min(1, u), vb)])
    tris = tessellate_polygon([[V(*q, 0) for q in inner]])
    t = thick / 2
    for sd in (1, -1):
        s = sw if sd > 0 else back or sw
        strip([P(q, sd * (t + rim_h)) for q in pts], [P(q, sd * (t + rim_h)) for q in inner], rim, 0.95, 0.45)
        strip([P(q, sd * (t + rim_h)) for q in inner], [P(q, sd * t) for q in inner], rim, 0.4, 0.05)
        i = len(verts); verts.extend(P(q, sd * t) for q in inner)
        for f in tris: faces.append(tuple(i + k for k in f)); uvs.append([swatch_uv(s, *np.clip(F(*inner[k]), 0, 1)) for k in f])
    strip([P(q, t + rim_h) for q in pts], [P(q, -t - rim_h) for q in pts], rim, 0.9, 0.3)
    p.add(verts, faces, uvs, bones)


def diamond(p, sw, rim, at, n, up, w, h, bones, thick=0.022, rim_w=None):
    """A framed diamond, w by h (half-sizes), facing n."""
    n, up = V(*n).normalized(), V(*up); up = (up - n * up.dot(n)).normalized()
    plaque(p, sw, rim, [(0, -h), (w, 0), (0, h), (-w, 0)], at, up.cross(n), up, bones, thick=thick, rim_w=rim_w or min(w, h) * 0.3, rim_h=0.008)


def spine_tube(p, sw, pts, radii, bones, sides=8, squash=None):
    """gnollkit's tube, its section carried along without a twist (a horn curling past upright pinched there); the last radius may be 0."""
    pts = [V(*q) for q in pts]; n = len(pts); sa, sb = squash or (1, 1); verts, faces, uvs = [], [], []
    d = (pts[1] - pts[0]).normalized(); a = d.cross(V(0, 1, 0)) if abs(d.y) < 0.8 else d.cross(V(1, 0, 0)); a.normalize()
    for i, (q, r) in enumerate(zip(pts, radii)):
        d = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized(); a = (a - d * a.dot(d)).normalized(); b = d.cross(a)
        if r == 0: verts.append(q); continue
        for k in range(sides): t = 2 * math.pi * k / sides; verts.append(q + (a * math.cos(t) * sa + b * math.sin(t) * sb) * r)
    for i in range(n - 1):
        v0, v1 = i / (n - 1), (i + 1) / (n - 1)
        for k in range(sides):
            k2 = (k + 1) % sides; A, B = i * sides, (i + 1) * sides; u0, u1 = k / sides, (k + 1) / sides
            if radii[i + 1] == 0: faces.append((A + k, A + k2, B)); uvs.append([swatch_uv(sw, u0, v0), swatch_uv(sw, u1, v0), swatch_uv(sw, (u0 + u1) / 2, v1)])
            else: faces.append((A + k, A + k2, B + k2, B + k)); uvs.append([swatch_uv(sw, u0, v0), swatch_uv(sw, u1, v0), swatch_uv(sw, u1, v1), swatch_uv(sw, u0, v1)])
    p.add(verts, faces, uvs, bones)


def great_horn(p, sw, at, d, length, r, bones, curl=(0, 0, 0), sides=8, n=6, bands=(), power=0.85, squash=None):
    """A horn or a great spike: out along d, turned a little towards `curl` at each step, tapering to a point. `bands`: (how far
    along, swatch, how much proud of it, how long)."""
    d, cu = V(*d).normalized(), V(*curl); pts, dd = [V(*at)], d.copy()
    for k in range(n): dd = (dd + cu / n).normalized(); pts.append(pts[-1] + dd * length / n)
    rad = lambda t: r * (1 - t) ** power
    spine_tube(p, sw, pts, [rad(k / n) for k in range(n)] + [0], bones, sides=sides, squash=squash)
    def on(t): k = min(n - 1, int(t * n)); return pts[k] + (pts[k + 1] - pts[k]) * (t * n - k)
    for t, s, proud, l in bands:
        a, b = on(max(0.0, t - l / 2)), on(min(0.98, t + l / 2)); ra, rb = rad(max(0.0, t - l / 2)) * proud, rad(min(0.98, t + l / 2)) * proud
        ax = (b - a) * 0.06
        spine_tube(p, s, [a, a + ax, b - ax, b], [ra * 0.8, ra, rb, rb * 0.78], bones, sides=sides, squash=squash)
    return pts


def jag(p, sw, at, d, side, L, w, bones, t=0.03, bend=None):
    """A tooth of plate: a thick triangle along d, w wide along `side`."""
    blade_geo(p, sw, V(*at), V(*d), V(*side), L, w, t=t, bend=bend or V(0, 0, 0), bones=bones, profile=(1.0, 0.86, 0.54, 0.22, 0.0))


def jags(p, sw, sh, z, angles, L, w, bones, d=(0, 1), t=0.03, into=0.02):
    """Teeth round a Sheet at its height z, one at each angle (or (angle, length)), pointing d = (along its axis, out from it)."""
    row = sh.row_at(z)
    for a in angles:
        a, l = a if isinstance(a, tuple) else (a, L)
        q = sh.at(a, *row); out = sh.at(a, *row, 0.05) - q; out = (out - sh.za * out.dot(sh.za)).normalized()
        dd = (sh.za * d[0] + out * d[1]).normalized()
        jag(p, sw, q - dd * into, dd, sh.za.cross(out), l + into, w, bones, t=t)


def emblem(p, sw, F, z, a, w, h, bones, rim, out=0.02, pts=None):
    """A plaque laid on the Sheet F at (angle a, height z), its outline `pts` in units of w and h (a diamond by default)."""
    r = F.row_at(z); q = F.at(a, *r, out); n = F.at(a, *r, 0.1) - F.at(a, *r)
    up = F.at(a, *F.row_at(z + 0.04), 0.0) - F.at(a, *F.row_at(z - 0.04), 0.0); up = (up - n * (up.dot(n) / n.dot(n))).normalized()
    plaque(p, sw, rim, [(x * w, y * h) for x, y in pts or ((0, -1), (1, 0), (0, 1), (-1, 0))], q, up.cross(n), up, bones, thick=0.02, rim_w=min(w, h) * 0.26, rim_h=0.008)


def skull3(p, bone, dark, at, k, bones, n=(0, -1, 0), up=(0, 0, 1), jaw=True, eyes=None):
    """A skull facing n, k its size: a crown, brow, cheekbones, sockets, nose and teeth."""
    n = V(*n).normalized(); u = V(*up); u = (u - n * u.dot(n)).normalized(); s = u.cross(n)
    X = lambda x, y, z: V(*at) + (s * x + u * y + n * z) * k
    def lump(sw, c, r, rings=5, sides=9):
        from gnollkit import Part
        q = Part('_'); ball(q, sw, (0, 0, 0), (r[0] * k, r[2] * k, r[1] * k), bones, rings=rings, sides=sides)
        c = X(*c); p.add([c + s * v.x + u * v.z + n * v.y for v in q.verts], q.faces, q.uvs, bones)
    lump(bone, (0, 0.03, 0), (0.095, 0.085, 0.06)); lump(bone, (0, -0.05, 0.018), (0.055, 0.045, 0.045))
    for q in (-1, 1):
        tube(p, bone, [X(0.005 * q, 0.012, 0.066), X(0.045 * q, 0.03, 0.062), X(0.088 * q, 0.012, 0.03)], [0.015 * k, 0.019 * k, 0.01 * k], bones, sides=6)
        tube(p, bone, [X(0.03 * q, -0.045, 0.056), X(0.07 * q, -0.03, 0.036), X(0.088 * q, 0.0, 0.01)], [0.012 * k, 0.017 * k, 0.012 * k], bones, sides=6)
        lump(eyes or dark, (0.041 * q, -0.006, 0.048), (0.026, 0.022, 0.017), 4, 7)
    lump(dark, (0, -0.038, 0.062), (0.011, 0.015, 0.008), 3, 5)
    if jaw:
        for i in range(5): tube(p, bone, [X(-0.036 + 0.018 * i, -0.07, 0.05), X(-0.036 + 0.018 * i, -0.1, 0.052), X(-0.036 + 0.018 * i, -0.112, 0.048)], [0.0085 * k, 0.008 * k, 0.004 * k], bones, sides=5)


# ── Paint ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def lattice(base, line, fill=None, nx=4, ny=3, w=0.07, every=1, phase=0.0):
    """`base` crossed by a lattice of raised lines in `line`, the diamonds between filled with `fill` (every nth)."""
    ln = hexc(line); fl = hexc(fill) if fill is not None else None
    def fn(u, v):
        a, b = u * nx + v * ny + phase, u * nx - v * ny + phase
        da, db = np.abs(a - np.round(a)), np.abs(b - np.round(b)); e = np.minimum(da, db)
        out = np.array(np.broadcast_to(base(u, v), u.shape[:2] + (3,)), dtype=np.float32)
        if fl is not None:
            on = (np.floor(a) + np.floor(b)) % every == 0
            facet = 0.75 + 0.5 * v + 0.25 * np.sign((b - np.floor(b)) - (1 - (a - np.floor(a)))) * 0.6
            out = np.where(on & (e > w * 1.7), fl[None, None] * facet, out)
        out = out * (1 - 0.65 * np.exp(-((e - w * 1.35) / (w * 0.45)) ** 2))
        lit = 0.72 + 0.5 * v + 0.4 * np.clip(1 - e / w, 0, 1)
        return np.where(e < w, ln[None, None] * lit, out)
    return fn


def quilted(c, nx=5, ny=5, seed=61):
    """Padded diamonds, each domed and lit from above, stitched between."""
    c = hexc(c)
    def fn(u, v):
        a, b = u * nx + v * ny, u * nx - v * ny
        fa, fb = a - np.floor(a), b - np.floor(b); e = np.minimum(np.minimum(fa, 1 - fa), np.minimum(fb, 1 - fb))
        up = (fa - fb)  # (towards the top of its diamond)
        k = (0.62 + 0.4 * v) * (0.6 + 0.9 * np.clip(e * 3, 0, 1)) + 0.45 * up * np.clip(e * 4, 0, 1) + (value(u, v, 9, 9, seed) - 0.5) * 0.14
        k = np.clip(k, 0.12, 2); hi = np.clip(k - 1, 0, 1)
        out = c[None, None] * np.clip(k, 0, 1.15); return out + (1 - out) * hi * 0.5
    return fn


def chevrons(base, cols, n=3, w=0.11, slope=0.5, reps=1, lo=0.0, hi=1.0):
    """`base` with nested V stripes pointing down its middle, in each of `cols` by turns."""
    cs = [hexc(c) for c in cols]
    def fn(u, v):
        x = np.abs(((u * reps) % 1) - 0.5) * 2; y = (v - lo) / (hi - lo) - x * slope + slope * 0.5
        out = np.array(np.broadcast_to(base(u, v), u.shape[:2] + (3,)), dtype=np.float32)
        for i in range(n):
            d = (y - (i + 0.5) / n) / w; on = np.abs(d) < 0.5
            sh = np.exp(-((d + 0.72) / 0.2) ** 2)
            out = np.where(on, cs[i % len(cs)][None, None] * (0.8 + 0.3 * v + 0.45 * d), out * (1 - 0.6 * sh))
        return out
    return fn


def scrolls(base, c, reps=1, seed=0):
    """`base` with a tall symmetrical scroll worked down it in thread `c`: paired curls either side of a stem."""
    t = hexc(c)
    def fn(u, v):
        x = np.abs(((u * reps) % 1) - 0.5) * 2; y = (v * 3) % 1; m = np.zeros_like(x)
        for cx, cy, r in ((0.42, 0.3, 0.26), (0.36, 0.74, 0.18)):
            d = np.hypot((x - cx), (y - cy) * 1.15); a = np.arctan2(y - cy, x - cx)
            m = np.maximum(m, np.exp(-((d - r * (0.62 + 0.38 * (a + math.pi) / (2 * math.pi))) / 0.05) ** 2)); m = np.maximum(m, (d < r * 0.24) * 1.0)
        m = np.maximum(m, np.exp(-((x - 0.03 - 0.05 * np.abs(np.sin(v * 3 * math.pi))) / 0.045) ** 2)); m = np.clip(m * 1.5, 0, 1)
        sh = np.roll(np.roll(m, -2, 0), 1, 1)
        return base(u, v) * (1 - 0.55 * np.clip(sh - m, 0, 1)) * (1 - m) + t[None, None] * m * (0.75 + 0.45 * v)
    return fn


def mix_up(lower, upper, at=0.5, soft=0.04, teeth=0, depth=0.12):
    """`lower` below the height `at` and `upper` over it, meeting along a line (or `teeth` points up into the upper)."""
    def fn(u, v):
        line = at + (depth * (1 - 2 * np.abs(((u * teeth) % 1) - 0.5)) if teeth else 0)
        t = ss(-soft, soft, v - line); return lower(u, v) * (1 - t) + upper(u, v) * t
    return fn


def edge_line(base, c, lines=((0.06, 0.03),)):
    """`base` with level lines (height, half-width) across it in `c`, each lit along its top and shadowed beneath."""
    t = hexc(c)
    def fn(u, v):
        out = np.array(np.broadcast_to(base(u, v), u.shape[:2] + (3,)), dtype=np.float32)
        for y, w in lines:
            d = (v - y) / w; out = out * (1 - 0.6 * np.exp(-((d + 1.4) / 0.45) ** 2)); out = np.where(np.abs(d) < 1, t[None, None] * (0.95 + 0.4 * d), out)
        return out
    return fn


def studs(base, c, n=6, y=0.5, r=0.16):
    """`base` with a row of round studs in `c` across it at the height y."""
    t = hexc(c)
    def fn(u, v):
        x = ((u * n) % 1) - 0.5; z = (v - y) * n * 0.9; d = np.hypot(x, z)
        out = np.where(d < r * 1.35, base(u, v) * 0.4, base(u, v)); lit = np.clip(1 - np.hypot(x + 0.05, z - 0.06) / (r * 1.1), 0, 1)
        return np.where(d < r, t[None, None] * (0.6 + 0.8 * lit) + 0.25 * lit ** 3, out)
    return fn


def skulls(c, dark=0x101014, eyes=None, across=4, down=4):
    """Little carved skulls, packed in rows: a brow and cheeks standing out of the dark, sockets sunk (or lit in `eyes`)."""
    b, dk = hexc(c), hexc(dark); ey = hexc(eyes) if eyes is not None else dk * 0.3
    def fn(u, v):
        n = np.floor(v * down); x = (((u * across + 0.5 * (n % 2)) % 1) - 0.5) * 2; y = (((v * down) % 1) - 0.5) * 2
        head = np.hypot(x / 0.74, (y - 0.18) / 0.74); jaw = np.maximum(np.abs(x) / 0.42, np.abs(y + 0.55) / 0.36)
        on = (head < 1) | (jaw < 1); sock = np.hypot((np.abs(x) - 0.31) / 0.21, (y - 0.08) / 0.2) < 1
        nose = np.hypot(x / 0.09, (y + 0.26) / 0.13) < 1; gap = (y < -0.5) & (np.abs(((x * 5) % 1) - 0.5) > 0.38)
        k = np.clip(1.15 - 0.55 * np.minimum(head, 1.2) ** 2 + 0.28 * y, 0.3, 1.3)
        out = np.where(on, b[None, None] * k, dk[None, None]); out = np.where(on & (nose | gap), dk[None, None] * 0.6, out)
        return np.where(on & sock, ey[None, None], out) * (0.75 + 0.3 * v)
    return fn


def cape_cloth(base, trim, mark=None, w=0.05):
    """A cape: `base` bordered in `trim`, a `mark`(x, y) -> on, x and y -1..1 round its middle, worked on it."""
    t = hexc(trim)
    def fn(u, v):
        out = base(u, v) * (0.82 + 0.22 * v)
        e = np.minimum(np.minimum(u, 1 - u), (v - 0.06) * 1.7)
        on = (np.abs(e - 0.1) < w * 0.55) | (np.abs(e - 0.1 - w * 1.15) < w * 0.16)
        if mark is not None: on = on | mark((u - 0.5) * 2.6, (v - 0.56) * 4.2)
        m = on * 1.0; sh = np.roll(np.roll(m, -2, 0), 1, 1)
        return out * (1 - 0.5 * np.clip(sh - m, 0, 1)) * (1 - m) + t[None, None] * m * (0.7 + 0.4 * v)
    return fn


# Marks for the capes.
def _ring(x, y, r, w): return np.abs(np.hypot(x, y) - r) < w
def mark_diamonds(x, y): d = np.abs(x) + np.abs(y) * 0.8; return (np.abs(d - 0.75) < 0.09) | (d < 0.36)
def mark_sun(x, y): r = np.hypot(x, y); a = np.arctan2(y, x); return (r < 0.3) | ((r > 0.4) & (r < 0.62 + 0.3 * (np.cos(a * 4) > 0)) & (np.cos(a * 8) > 0.35))
def mark_skull(x, y):
    head = np.hypot(x / 0.62, (y - 0.15) / 0.56) < 1; jaw = (np.abs(x) < 0.34) & (y < -0.2) & (y > -0.72) & (np.abs(((x * 4.4) % 1) - 0.5) < 0.4)
    return (head | jaw) & ~(np.hypot((np.abs(x) - 0.26) / 0.18, (y - 0.08) / 0.17) < 1) & ~(np.hypot(x / 0.07, (y + 0.2) / 0.1) < 1)
def mark_leaf(x, y): return (np.abs(x) < 0.42 * np.clip(np.cos(y * 1.6), 0, 1) ** 0.8) & (np.abs(x) > 0.035) & (np.abs(((y * 3 - np.abs(x) * 3) % 1) - 0.5) < 0.42) & (np.abs(y) < 0.95) | ((np.abs(x) < 0.05) & (y < -0.6) & (y > -1.25))
def mark_star(x, y): r = np.hypot(x, y); a = np.arctan2(x, y); return (r < 0.28 + 0.5 * np.abs(np.cos(a * 2)) ** 6) | _ring(x, y, 0.62, 0.05)
def mark_key(x, y): x = np.abs(x); return ((x > 0.12) & (x < 0.3) & (np.abs(y) < 0.8)) | ((x >= 0.3) & (x < 0.75) & (y > 0.5) & (y < 0.8)) | ((x > 0.58) & (x < 0.75) & (y > 0.05) & (y < 0.8))
def mark_flame(x, y): return (np.abs(x - 0.12 * np.sin(y * 5)) < 0.42 * np.clip((0.95 - y) / 1.5, 0, 1) ** 0.8) & (y > -0.75) & ~(np.hypot(x / 0.17, (y + 0.42) / 0.26) < 1)
def mark_crusade(x, y):  # a flame: a round body, its five tongues licking up, the middle one highest
    out = np.hypot(x / 0.62, (y + 0.45) / 0.45) < 1
    for c, top, w in ((0.0, 1.0, 0.24), (-0.36, 0.62, 0.2), (0.38, 0.55, 0.2), (-0.68, 0.18, 0.15), (0.7, 0.12, 0.15)):
        k = np.clip((top - y) / (top + 0.55), 0, 1); out |= (np.abs(x - c * (0.62 + 0.38 * np.clip(y + 0.6, 0, 1)) - 0.06 * np.sin(y * 6 + c * 5)) < w * k ** 0.8) & (y > -0.5)
    return out
