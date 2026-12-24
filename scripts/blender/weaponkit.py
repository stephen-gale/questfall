# The building kit for the gear's weapons, shields, quivers and orbs (weapons.py): shapes that gather faces, each corner
# with its own painted colour, into one mesh of at most three materials (metal, matt, glow), so a weapon is two or three
# draws however many colours it has. Every blade and plate has real thickness, a bright ground edge, a lit and a shaded
# side; what's in a crease is darkened as it's built (`shade`), as a hand-painted texture would.
import bpy, bmesh, math
from mathutils import Vector as V, Matrix, Euler
from mathutils.bvhtree import BVHTree
from mathutils.geometry import tessellate_polygon
from shapely.geometry import Polygon, Point

# ── Colours ───────────────────────────────────────────────────────────────────────────────────────────────────────────
# name: (colour, material: m metal, c matt, g glow)
COL = {
    'steel': (0x98a2b0, 'm'), 'bright': (0xe4eaf2, 'm'), 'white': (0xf2f0ea, 'm'), 'grey': (0x6e7684, 'm'), 'dark': (0x3e444e, 'm'),
    'black': (0x22222a, 'm'), 'blued': (0x5a7896, 'm'), 'ice': (0xb8d4e8, 'm'), 'violetsteel': (0x8a88b4, 'm'), 'purple': (0x5c3c92, 'm'),
    'lilac': (0xa88ad8, 'm'), 'gold': (0xd8a036, 'm'), 'palegold': (0xf0d488, 'm'), 'oldgold': (0x9a6a22, 'm'), 'bronze': (0x9a6232, 'm'),
    'copper': (0xc4683a, 'm'), 'brass': (0xb88a34, 'm'), 'teal': (0x3a9890, 'm'), 'tealdark': (0x1e5a5c, 'm'), 'redmetal': (0xa42a22, 'm'),
    'rust': (0x7a4a34, 'm'), 'emberred': (0x7a2412, 'm'),
    'wood': (0x8a5a30, 'c'), 'woodlight': (0xb8864e, 'c'), 'wooddark': (0x4e3220, 'c'), 'ash': (0xc89a5c, 'c'), 'bark': (0x5a4632, 'c'),
    'leather': (0x7a4a28, 'c'), 'leatherdark': (0x40281a, 'c'), 'tan': (0xb48a58, 'c'), 'cord': (0xc8a872, 'c'), 'red': (0xb42420, 'c'),
    'crimson': (0x7c1420, 'c'), 'blue': (0x2c4a9c, 'c'), 'navy': (0x1e2a58, 'c'), 'violet': (0x5a2e88, 'c'), 'green': (0x3e7a30, 'c'),
    'moss': (0x6a7a34, 'c'), 'bone': (0xe2d4b0, 'c'), 'boneold': (0xb09a70, 'c'), 'bonedark': (0x6e5a3c, 'c'), 'stone': (0x8c8c8c, 'c'),
    'stonelight': (0xb8b6b0, 'c'), 'stonedark': (0x5a5a60, 'c'), 'palestone': (0xd6d2c4, 'c'), 'fur': (0x9a5240, 'c'), 'cloth': (0xe8e2d4, 'c'),
    'soot': (0x1a1618, 'c'), 'orange': (0xd86a1e, 'c'), 'cloud': (0xf4f2f0, 'c'), 'gemred': (0xd01c24, 'm'), 'gemblue': (0x2450d8, 'm'), 'gemgreen': (0x28a848, 'm'),
    'g_blue': (0x58b8ff, 'g'), 'g_ice': (0xc0f0ff, 'g'), 'g_green': (0x58f060, 'g'), 'g_fel': (0xa8f040, 'g'), 'g_red': (0xff4028, 'g'), 'g_fire': (0xff8a24, 'g'),
    'g_yellow': (0xffd850, 'g'), 'g_violet': (0xc078ff, 'g'), 'g_pink': (0xff70d0, 'g'), 'g_white': (0xf6fbff, 'g'), 'g_teal': (0x48e8d0, 'g'),
}
class Col(tuple):
    """r, g, b (0-1, as painted) and which material."""
    def __mul__(self, k): return Col((min(1, self[0] * k), min(1, self[1] * k), min(1, self[2] * k), self[3]))
def C(c):
    if isinstance(c, Col): return c
    if isinstance(c, str): h, m = COL[c]
    else: h, m = c
    return Col((((h >> 16) & 255) / 255, ((h >> 8) & 255) / 255, (h & 255) / 255, m))
def mix(a, b, t):
    a, b = C(a), C(b)
    return Col((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t, a[3]))

# ── Outlines: lists of (x, z) ─────────────────────────────────────────────────────────────────────────────────────────
def smooth(pts, n=4, closed=False):
    """A curve through the points (Catmull-Rom), n steps between each two. A point given as (x, z, 1) stays a corner."""
    P = [V(p[:2]) for p in pts]; K = [len(p) > 2 and bool(p[2]) for p in pts]; N = len(P); out = []
    for i in range(N if closed else N - 1):
        a, b = i, (i + 1) % N
        p1, p2 = P[a], P[b]
        p0 = p1 * 2 - p2 if K[a] or (not closed and a == 0) else P[a - 1]
        p3 = p2 * 2 - p1 if K[b] or (not closed and b == N - 1) else P[(b + 1) % N]
        for k in range(n):
            t = k / n
            q = 0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3)
            out.append((q.x, q.y))
    if not closed: out.append(tuple(P[-1]))
    return out
def arc(cx, cz, r, a0, a1, n=8, rz=None):
    rz = rz or r
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cz + rz * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
def flip(o): return [(-x, z) for x, z in reversed(o)]
def move(o, x=0, z=0, s=1, rot=0):
    c, n = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return [((a * c - b * n) * s + x, (a * n + b * c) * s + z) for a, b in o]
def both(half):
    """The right half of a symmetrical outline, bottom to top, closed by its mirror."""
    return list(half) + [(-q[0], *q[1:]) for q in reversed(half) if abs(q[0]) > 1e-4]


def turned(rot):
    """A matrix, or angles about X, Y and Z, or one about Z; none for no turn."""
    if isinstance(rot, (int, float)): rot = (0, 0, rot)
    return rot.to_3x3() if isinstance(rot, Matrix) else Euler(rot).to_matrix() if rot else Matrix.Identity(3)

class W:
    def __init__(self): self.v = []; self.f = []; self.part = 0
    def add(self, verts, faces):
        """faces: (indices, colour or a colour a corner)"""
        b = len(self.v); self.part += 1
        self.v += [(V(p), self.part) for p in verts]
        for idx, col in faces:
            cols = [C(c) for c in col] if isinstance(col, list) else [C(col)] * len(idx)
            self.f.append((tuple(b + i for i in idx), cols))

    # ── Round things ──
    def loft(self, rings, cols, cap0=True, cap1=True, blend=False):
        """Rings of equal length joined in order; cols: a colour, or one a band (or a list a band: one a side). blend: cols
        are one a ring (a list: one a side) instead, each running into the next."""
        n = len(rings[0]); verts = [p for r in rings for p in r]; faces = []
        def col(i, k):
            c = cols[i % len(cols)] if isinstance(cols, list) else cols
            return c[k % len(c)] if isinstance(c, list) else c
        for i in range(len(rings) - 1):
            for k in range(n):
                k2 = (k + 1) % n
                faces.append(((i * n + k, i * n + k2, (i + 1) * n + k2, (i + 1) * n + k), [col(i, k), col(i, k), col(i + 1, k), col(i + 1, k)] if blend else col(i, k)))
        if cap0: faces.append((tuple(reversed(range(n))), col(0, 0)))
        if cap1: faces.append((tuple((len(rings) - 1) * n + k for k in range(n)), col(len(rings) - 2, 0)))
        self.add(verts, faces)

    def tube(self, pts, radii, col, sides=8, squash=1.0, flat=None, blend=False):
        """A tube along pts; squash flattens it across `flat` (default Y)."""
        pts = [V(p) for p in pts]; rings = []
        if not isinstance(radii, (list, tuple)): radii = [radii] * len(pts)
        u0 = None
        for i, p in enumerate(pts):
            d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
            y = V(flat) if flat else V((0, 1, 0))
            if abs(d.dot(y)) > 0.95: y = V((0, 0, 1)) if u0 is None else u0
            u = d.cross(y).normalized(); w = u.cross(d).normalized(); u0 = w
            r = max(radii[i], 0.0006)
            rings.append([p + u * math.cos(2 * math.pi * k / sides) * r - w * math.sin(2 * math.pi * k / sides) * r * squash for k in range(sides)])
        self.loft(rings, col, blend=blend)

    def horn(self, pts, r, col, tip=None, sides=6, squash=1.0, n=4):
        """A curved, tapering spike through pts (smoothed), from colour to tip colour."""
        P = [V(p) for p in pts]; path = []
        for i in range(len(P) - 1):
            p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
            for k in range(n):
                t = k / n
                path.append(0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
        path.append(P[-1]); m = len(path)
        self.tube(path, [r * (1 - (i / (m - 1)) ** 1.4) for i in range(m)], [mix(col, tip or col, i / (m - 1)) for i in range(m)], sides=sides, squash=squash, blend=True)

    def spike(self, at, d, length, r, col, tip=None, sides=5, squash=1.0):
        at, d = V(at), V(d).normalized()
        self.tube([at, at + d * length * 0.5, at + d * length], [r, r * 0.55, 0], [C(col), C(tip or col)], sides=sides, squash=squash)

    def ball(self, c, r, col, sides=8, rings=5, top=None):
        c = V(c); r = (r, r, r) if isinstance(r, (int, float)) else r
        rs = [[c + V((math.sin(t) * math.cos(a) * r[0], math.sin(t) * math.sin(a) * r[1], -math.cos(t) * r[2])) for a in [2 * math.pi * k / sides for k in range(sides)]]
              for t in [math.pi * i / rings for i in range(1, rings)]]
        verts = [c - V((0, 0, r[2]))] + [p for ring in rs for p in ring] + [c + V((0, 0, r[2]))]
        shade = lambda i: mix(col, top, i / (rings - 1)) if top else C(col) * (0.86 + 0.2 * i / (rings - 1))
        faces = [((0, 1 + (k + 1) % sides, 1 + k), shade(0)) for k in range(sides)]
        for i in range(len(rs) - 1):
            for k in range(sides):
                k2 = (k + 1) % sides; a = 1 + i * sides
                faces.append(((a + k, a + k2, a + sides + k2, a + sides + k), [shade(i + 0.5), shade(i + 0.5), shade(i + 1.5), shade(i + 1.5)]))
        last = len(verts) - 1; a = 1 + (len(rs) - 1) * sides
        faces += [((last, a + k, a + (k + 1) % sides), shade(rings - 1)) for k in range(sides)]
        self.add(verts, faces)

    def band(self, z, r, h, col, sides=8, at=(0, 0), fat=1.28, axis='z', y=0):
        """A raised, rounded collar round the haft (axis z), or round an axis across it ('x', 'y')."""
        def p(k, dz, rr):
            a = 2 * math.pi * (k + 0.5) / sides; u, w = math.cos(a) * rr, math.sin(a) * rr
            return V((at[0] + u, at[1] + y + w, z + dz)) if axis == 'z' else V((at[0] + dz, y + u, z + w)) if axis == 'x' else V((at[0] + u, y + dz, z - w))
        rr = [(-h / 2, r * 0.98), (-h * 0.3, r * fat), (h * 0.3, r * fat), (h / 2, r * 0.98)]
        self.loft([[p(k, dz, q) for k in range(sides)] for dz, q in rr], [C(col) * 0.72, C(col), C(col) * 1.25], cap0=True, cap1=True)

    def wrap(self, z0, z1, r, a, b=None, turns=5, x=0, sides=8):
        """A grip or haft wound with cord or leather: turns of it, each bulging, in two tones."""
        b = b or C(a) * 0.68; pts = []; rad = []; cols = []
        for k in range(turns):
            za, zb = z0 + (z1 - z0) * k / turns, z0 + (z1 - z0) * (k + 1) / turns
            pts += [(x, 0, za), (x, 0, za * 0.4 + zb * 0.6)]; rad += [r * 0.9, r * 1.1]; cols += [C(b), C(a)]
        pts.append((x, 0, z1)); rad.append(r * 0.9)
        self.tube(pts, rad, cols, sides=sides)

    def haft(self, z0, z1, r, col, sides=8, grain=True, taper=0.92):
        """A pole, its sides in slightly different tones (the grain)."""
        c = C(col); tones = [c * k for k in (1.0, 0.86, 1.12, 0.92, 1.06, 0.8, 1.08, 0.94)] if grain else c
        n = 4; rings = []
        for i in range(n + 1):
            t = i / n; rr = r * (1 + (taper - 1) * t)
            rings.append([V((math.cos(2 * math.pi * k / sides) * rr, math.sin(2 * math.pi * k / sides) * rr, z0 + (z1 - z0) * t)) for k in range(sides)])
        self.loft(rings, [tones] * n if grain else c)

    # ── Flat things ──
    def blade(self, prof, col='steel', edge='bright', core=None, t=0.032, edge_w=0.3, core_w=0.3, bend=None, tip=None, y=0, sink=0.6):
        """A blade up Z: prof = [(z, half-width) or (z, left, right)], a zero width a point. A bright ground edge each side, the
        left lit and the right in shade, a sunk middle (the fuller) in `core`'s colour. bend(z) -> x."""
        rings = []; c, e = C(col), C(edge); k = C(core) if core else c * 0.74; fuller = core is not None
        zs = [p[0] for p in prof]; lo, hi = min(zs), max(zs)
        for p in prof:
            z, wl, wr = p if len(p) == 3 else (p[0], p[1], p[1])
            x0 = bend(z) if bend else 0.0; w = wl + wr; tt = t * min(1, w / (t * 2.4)) if w > 0 else 0
            m = x0 + (wr - wl) / 2; h = w / 2
            xs = [m - h, m - h * (1 - edge_w), m - h * core_w, m + h * core_w, m + h * (1 - edge_w), m + h]
            ys = [0, tt * 0.72, tt * (1 if fuller else 0.94), tt * (1 if fuller else 0.94), tt * 0.72, 0]
            mid = tt * sink if fuller else tt * 1.12
            front = [V((xs[i], y - ys[i], z)) for i in range(3)] + [V((m, y - mid, z))] + [V((xs[i], y - ys[i], z)) for i in range(3, 6)]
            back = [V((xs[i], y + ys[i], z)) for i in (4, 3)] + [V((m, y + mid, z))] + [V((xs[i], y + ys[i], z)) for i in (2, 1)]
            rings.append(front + back)
        bands = []
        for i in range(len(rings)):
            g = (zs[i] - lo) / ((hi - lo) or 1); s = 0.78 + 0.34 * g
            body, ed = (mix(c, tip, max(0, g * 1.6 - 0.6)) if tip else c) * s, (mix(e, tip, max(0, g * 1.4 - 0.4)) if tip else e) * (0.86 + 0.16 * g)
            co = k if k[3] == 'g' else k * s
            L, R = body * 1.14, body * 0.86
            bands.append([ed, L, co, co, R, ed * 0.9, ed * 0.9, L, co, co, R, ed])
        self.loft(rings, bands, cap0=True, cap1=True, blend=True)

    def plate(self, outline, t=0.03, inset=0.05, col='steel', edge='bright', inner=None, inner_w=0.05, y=0, eth=0.003, cut=None, dull=None, shade=None, on=None, sink=0.4, back=True):
        """A flat shape with a ground edge: outline (x, z), its rim at half-thickness eth, sloping over `inset` up to t. inner: a
        second colour for a sunk middle, inner_w in from there. cut(x, z): where the edge is bright (else `dull`). on(x, z): a depth to lie on."""
        P = [V(p[:2]) for p in outline]
        P = [p for i, p in enumerate(P) if (p - P[i - 1]).length > 1e-4]
        if sum(P[i - 1].x * P[i].y - P[i].x * P[i - 1].y for i in range(len(P))) < 0: P.reverse()
        n = len(P); c, e = C(col), C(edge); d = C(dull) if dull else c * 0.7
        zs = [p.y for p in P]; lo, hi = min(zs), max(zs)
        sh = shade or (lambda x, z: 0.84 + 0.26 * (z - lo) / ((hi - lo) or 1))
        def shrink(ring, by):
            poly = Polygon([tuple(p) for p in ring]).buffer(0); out = []; m = len(ring)
            for i in range(m):
                a, b, q = ring[i - 1], ring[(i + 1) % m], ring[i]
                n1 = V((-(q - a).y, (q - a).x)).normalized(); n2 = V((-(b - q).y, (b - q).x)).normalized()
                h = n1 + n2; h = h.normalized() if h.length > 0.05 else n1
                L = min(by / max(0.35, h.dot(n1)), by * 2.2)
                for _ in range(14):
                    r = q + h * L; pt = Point(r.x, r.y)
                    if poly.contains(pt) and poly.exterior.distance(pt) >= min(by, L) * 0.55: break
                    L *= 0.78
                out.append(q + h * L)
            for _ in range(6): # (never folded over itself)
                if Polygon([tuple(p) for p in out]).is_valid: break
                out = [ring[i].lerp(out[i], 0.6) for i in range(m)]
            return out
        A = shrink(P, inset); rings = [(P, eth), (A, t)]
        if inner: B = shrink(A, inner_w); D = shrink(B, min(inner_w * 0.4, 0.012)); rings += [(B, t), (D, t * (1 - sink))]
        dep = (lambda p: on(p.x, p.y)) if on else (lambda p: 0)
        for s in ((-1, 1) if back else (-1,)):
            verts = [V((p.x, y + s * th + dep(p), p.y)) for ring, th in rings for p in ring]; faces = []
            for r in range(len(rings) - 1):
                for i in range(n):
                    j = (i + 1) % n; idx = (r * n + i, r * n + j, (r + 1) * n + j, (r + 1) * n + i)
                    mx, mz = (P[i].x + P[j].x) / 2, (P[i].y + P[j].y) / 2
                    if r == 0:
                        k = e if (cut is None or cut(mx, mz)) else d
                        k = k * sh(mx, mz)
                    elif r == 1: k = [c * sh(p.x, p.y) for p in (rings[1][0][i], rings[1][0][j], rings[2][0][j], rings[2][0][i])]
                    else: k = C(inner) if C(inner)[3] == 'g' else C(inner) * 0.6
                    faces.append((idx if s < 0 else tuple(reversed(idx)), (k if not isinstance(k, list) or s < 0 else list(reversed(k)))))
            last = (len(rings) - 1) * n; R = rings[-1][0]; ic = C(inner) if inner else c
            for tri in tessellate_polygon([[V((p.x, p.y, 0)) for p in R]]):
                a, b, q = (R[k] for k in tri)
                if (b - a).cross(q - a) < 0: tri = (tri[0], tri[2], tri[1])
                cols = [ic if ic[3] == 'g' else ic * sh(R[k].x, R[k].y) for k in tri]; idx = tuple(last + k for k in tri)
                faces.append((idx if s < 0 else tuple(reversed(idx)), cols if s < 0 else list(reversed(cols))))
            self.add(verts, faces)
        if eth > 0.0045 or not back: # the rim's own thickness
            b = eth if back else 0
            verts = [V((p.x, y - eth + dep(p), p.y)) for p in P] + [V((p.x, y + (eth if back else 0.004) + dep(p), p.y)) for p in P]
            self.add(verts, [((i, i + n, (i + 1) % n + n, (i + 1) % n), d * 0.9) for i in range(n)])

    def box(self, c, h, col, edge=None, bev=0.12, rot=None):
        """A block with its corners taken off, the chamfers in the (lighter) edge's colour."""
        c = V(c); R = turned(rot); co = C(col); e = C(edge) if edge else mix(co, (0xffffff, 'c'), 0.28); e = Col((*e[:3], co[3])) if not edge else e
        b = bev * min(h); vid = {}; verts = []
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1):
                    for ax in range(3):
                        p = [sx * (h[0] - (0 if ax == 0 else b)), sy * (h[1] - (0 if ax == 1 else b)), sz * (h[2] - (0 if ax == 2 else b))]
                        vid[(sx, sy, sz, ax)] = len(verts); verts.append(c + R @ V(p))
        faces = []
        def quad(ids, k, out):
            q = [verts[i] for i in ids]; nn = (q[1] - q[0]).cross(q[2] - q[0])
            faces.append((tuple(ids) if nn.dot(R @ V(out)) > 0 else tuple(reversed(ids)), k))
        for ax in range(3):
            o1, o2 = [a for a in range(3) if a != ax]
            for s in (-1, 1):
                ids = []
                for a, b2 in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    k = [0, 0, 0]; k[ax] = s; k[o1] = a; k[o2] = b2; ids.append(vid[(*k, ax)])
                out = [0, 0, 0]; out[ax] = s; quad(ids, co * {0: 0.94, 1: 1.0, 2: 1.12 if s > 0 else 0.7}[ax], out)
                for t in (-1, 1): # the chamfer between this face and o1's, once a pair
                    if ax > o1: continue
                    k1 = [0, 0, 0]; k1[ax] = s; k1[o1] = t; a = dict(); ids = []
                    for q, w in ((-1, ax), (1, ax), (1, o1), (-1, o1)): k1[o2] = q; ids.append(vid[(*k1, w)])
                    out = [0, 0, 0]; out[ax] = s; out[o1] = t; quad(ids, e, out)
                for t in (-1, 1):
                    if ax > o2: continue
                    k1 = [0, 0, 0]; k1[ax] = s; k1[o2] = t; ids = []
                    for q, w in ((-1, ax), (1, ax), (1, o2), (-1, o2)): k1[o1] = q; ids.append(vid[(*k1, w)])
                    out = [0, 0, 0]; out[ax] = s; out[o2] = t; quad(ids, e, out)
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1): quad([vid[(sx, sy, sz, a)] for a in range(3)], e * 1.1, (sx, sy, sz))
        self.add(verts, faces)

    def gem(self, c, r, col, setting='gold', tall=1.0, back=True, sides=8, wide=1.0):
        """A cut stone in a raised setting, on the front (and the back)."""
        c = V(c); g = C(col)
        for s in ((-1, 1) if back else (-1,)):
            y = lambda d: c.y * (1 if s < 0 else -1) + s * d
            ring = lambda rr, d: [V((c.x + math.cos(2 * math.pi * (k + 0.5) / sides) * rr * wide, y(d), c.z + s * -math.sin(2 * math.pi * (k + 0.5) / sides) * rr * tall)) for k in range(sides)]
            if setting: self.loft([ring(r * 1.45, -r * 0.3), ring(r * 1.4, r * 0.25), ring(r * 1.08, r * 0.38)], [C(setting) * 0.7, C(setting) * 1.12], cap0=False, cap1=False)
            tones = [g * k for k in ((0.8, 0.9, 1.1, 1.3, 1.5, 1.2, 0.9, 0.7) if g[3] != 'g' else (0.85, 0.95, 1, 1, 1, 1, 0.95, 0.85))]
            self.loft([ring(r * 1.1, r * 0.2), ring(r * 0.62, r * 0.68)], [tones], cap0=False, cap1=True)

    def crystal(self, at, d, length, r, col, tip=None, sides=5, base=0.6):
        """A crystal: facets in different tones, widest a third of the way up, to a point."""
        at, d = V(at), V(d).normalized(); a = V((0, 1, 0)) if abs(d.y) < 0.9 else V((1, 0, 0)); u = d.cross(a).normalized(); w = u.cross(d)
        ring = lambda s, rr: [at + d * length * s + (u * math.cos(2 * math.pi * k / sides) - w * math.sin(2 * math.pi * k / sides)) * rr for k in range(sides)]
        c, t = C(col), C(tip or col); tones = (0.72, 1.0, 1.22, 0.86, 1.1, 0.78)
        self.loft([ring(0, r * base), ring(0.35, r), ring(0.72, r * 0.72), ring(1, 0.0005)],
                  [[c * (0.85 * tones[k % 6]) for k in range(sides)], [mix(c, t, 0.5) * tones[k % 6] for k in range(sides)], [t * (1.1 * tones[k % 6]) for k in range(sides)]])

    def feather(self, at, d, length, w, col, tip=None):
        at, d = V(at), V(d).normalized(); n = V((0, 1, 0)) if abs(d.y) < 0.9 else V((1, 0, 0)); u = d.cross(n).normalized(); n = u.cross(d).normalized(); c, t = C(col), C(tip or col)
        prof = [(0, 0.2), (0.25, 0.9), (0.6, 1.0), (0.85, 0.65), (1, 0.02)]; rings = []
        for s, k in prof:
            q = at + d * length * s + n * (-0.12 * length * s * s)
            rings.append([q + n * 0.008, q + u * w * k, q - n * 0.008, q - u * w * k])
        self.loft(rings, [[mix(c, t, i / 3) * k for k in (1.12, 0.84, 0.84, 1.12)] for i in range(4)])

    def skull(self, c, s, col='bone', eye='soot', jaw=True, rot=None, fangs=False):
        """A skull facing -Y, s its half-height."""
        c = V(c); R = turned(rot); b = len(self.v); m = lambda x, y, z: (x * s, y * s, z * s)
        o = V((0, 0, 0)); k = C(col)
        def at(fn):
            i = len(self.v); fn()
            for j in range(i, len(self.v)): p, q = self.v[j]; self.v[j] = (c + R @ p, q)
        at(lambda: self.ball(m(0, 0.1, 0.32), (0.72 * s, 0.85 * s, 0.68 * s), k, sides=10, rings=6, top=k * 1.12))
        at(lambda: self.box(m(0, -0.38, -0.12), (0.5 * s, 0.32 * s, 0.32 * s), k * 0.96, k * 1.1, bev=0.45)) # the cheeks
        at(lambda: self.box(m(0, -0.62, 0.28), (0.5 * s, 0.12 * s, 0.07 * s), k * 1.08, k * 1.2, bev=0.9)) # the brow
        for sx in (1, -1): at(lambda: self.ball(m(0.28 * sx, -0.66, 0.05), (0.16 * s, 0.12 * s, 0.155 * s), eye, sides=8, rings=5))
        if C(eye)[3] == 'g':
            for sx in (1, -1): at(lambda: self.band(0.06 * s, 0.17 * s, 0.08 * s, 'soot', sides=8, at=(0.28 * sx * s, 0), axis='y', y=-0.68 * s, fat=1.15))
        at(lambda: self.plate([(-0.09 * s, -0.24 * s), (0.09 * s, -0.24 * s), (0, -0.02 * s)], t=0.02 * s, inset=0.01 * s, col='soot', edge='soot', y=-0.71 * s))
        for x in (-0.3, -0.1, 0.1, 0.3): at(lambda: self.box(m(x, -0.6, -0.44), (0.085 * s, 0.1 * s, 0.13 * s), k * 1.12, bev=0.4))
        if fangs:
            for sx in (1, -1): at(lambda: self.spike(m(0.3 * sx, -0.62, -0.4), (0, -0.1, -1), 0.42 * s, 0.1 * s, k * 1.15))
        if jaw:
            at(lambda: self.box(m(0, -0.36, -0.8), (0.4 * s, 0.32 * s, 0.17 * s), k * 0.88, k, bev=0.5))
            for x in (-0.22, 0, 0.22): at(lambda: self.box(m(x, -0.62, -0.62), (0.09 * s, 0.08 * s, 0.09 * s), k * 1.05, bev=0.4))

    # ── The usual fittings ──
    def pommel(self, z, r, col, sides=8): self.ball((0, 0, z), (r, r * 0.8, r), col, sides=sides, rings=5)
    def guard(self, z, half, col, h=0.045, d=0.05, sweep=0.0, tip=None, taper=0.75, edge=None):
        """A cross guard: a chamfered bar swept up (or down) at its ends."""
        for sx in (1, -1):
            pts = [(0, 0, z), (half * 0.45 * sx, 0, z + sweep * 0.15), (half * 0.8 * sx, 0, z + sweep * 0.55), (half * sx, 0, z + sweep)]
            self.tube(pts, [h * 1.1, h, h * taper, h * taper * 0.8], [C(col) * 0.9, C(col), C(edge or col) * 1.15], sides=6, squash=d / h)
            if tip: self.ball((half * sx, 0, z + sweep), h * 1.05, tip, sides=6, rings=4)
        self.box((0, 0, z), (h * 1.25, d * 1.15, h * 1.15), col, edge, bev=0.3)

    # ── Finishing ──
    def finish(self, name):
        """One mesh: corners' colours, darkened in the creases (rays out from each corner), a material each for metal, matt and glow."""
        bm = bmesh.new(); vs = [bm.verts.new(p) for p, _ in self.v]; lay = bm.loops.layers.float_color.new('Color'); mats = {'m': 0, 'c': 1, 'g': 2}
        for idx, cols in self.f:
            seen = []; [seen.append(i) for i in idx if i not in seen]
            if len(seen) < 3: continue
            try: f = bm.faces.new([vs[i] for i in idx])
            except ValueError: continue
            f.material_index = mats[cols[0][3]]
            for l, c in zip(f.loops, cols): l[lay] = (c[0], c[1], c[2], 1)
        # (corners at one place joined, within a part only)
        groups = {}
        for v, (_, p) in zip(vs, self.v): groups.setdefault(p, []).append(v)
        for g in groups.values(): bmesh.ops.remove_doubles(bm, verts=[v for v in g if v.is_valid], dist=0.0004)
        bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=0.0003)
        bmesh.ops.triangulate(bm, faces=bm.faces)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
        for f in bm.faces: f.smooth = True
        bm.normal_update(); tree = BVHTree.FromBMesh(bm); size = max((max(v.co[i] for v in bm.verts) - min(v.co[i] for v in bm.verts)) for i in range(3)); reach = min(0.16, size * 0.12)
        dirs = [V((math.cos(a) * s, math.sin(a) * s, h)) for h, s, m in ((0.35, 0.94, 6), (0.8, 0.6, 4)) for a in [2 * math.pi * (k + 0.5 * (m == 4)) / m for k in range(m)]]
        lin = lambda x: x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
        for f in bm.faces:
            n = f.normal; q = n.to_track_quat('Z', 'Y'); glow = f.material_index == 2; cen = f.calc_center_median()
            for l in f.loops:
                c = l[lay]; k = 1.0
                if not glow:
                    o = l.vert.co.lerp(cen, 0.12) + n * 0.003; hit = 0
                    for d in dirs:
                        r = tree.ray_cast(o, q @ d, reach)
                        if r[0] is not None: hit += 1 - r[3] / reach
                    k = (1 - 0.62 * hit / len(dirs)) * (0.95 + 0.07 * n.z)
                l[lay] = (lin(min(1, c[0] * k)), lin(min(1, c[1] * k)), lin(min(1, c[2] * k)), 1)
        me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
        for mk, (metal, rough) in (('metal', (0.45, 0.42)), ('matt', (0.0, 0.8)), ('glow', (0.0, 0.5))):
            m = bpy.data.materials.new('gw_' + mk); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
            b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough
            a = m.node_tree.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Color'; m.node_tree.links.new(a.outputs['Color'], b.inputs['Base Color'])
            if mk == 'glow': m.node_tree.links.new(a.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.0
            me.materials.append(m)
        me.color_attributes.active_color_index = 0
        me.set_sharp_from_angle(angle=math.radians(38))
        o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
        used = {p.material_index for p in me.polygons}
        for i in (2, 1, 0):
            if i not in used: me.materials.pop(index=i)
        return o
