# Shared by the mounts' bodies (mountbodies.py) and their saddles and armour (mounts.py): finding the skin under a point
# and what bones move it, parts whose corners share several bones, locks of hair, and plates and cloths laid over a body
# (a grid of rays cast in at it from round an axis, so what's laid there follows every curve and bends with the skin).
import bpy, bmesh, math
from mathutils import Vector, Quaternion
from mathutils.bvhtree import BVHTree
import elemkit as K

V = Vector
X, Y, Z = V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1))
TAU = 2 * math.pi
clamp = lambda x, a=0.0, b=1.0: max(a, min(b, x))
sm = lambda x: (lambda t: t * t * (3 - 2 * t))(clamp(x))


class Skin:
    """The body's surface in rest pose, and the weights of whatever's nearest a point on it."""
    def __init__(self, objs, without=None):  # (without: bones whose skin isn't counted, such as a horse's tail behind its hocks)
        self.v, self.w, faces = [], [], []
        for o in objs:
            base = len(self.v); names = {g.index: g.name for g in o.vertex_groups}; o.data.calc_loop_triangles()
            for v in o.data.vertices:
                self.v.append(o.matrix_world @ v.co); self.w.append([(names[g.group], g.weight) for g in v.groups if g.weight > 0.001 and g.group in names])
            far = [bool(without and w and max(w, key=lambda q: q[1])[0].startswith(without)) for w in self.w[base:]]
            faces += [tuple(i + base for i in t.vertices) for t in o.data.loop_triangles if not any(far[i] for i in t.vertices)]
        self.f = faces; self.tree = BVHTree.FromPolygons(self.v, faces)
    def blend(self, fi, p):
        acc = {}
        for i in self.f[fi]:
            d = max(1e-3, (self.v[i] - p).length)
            for g, w in self.w[i]: acc[g] = acc.get(g, 0) + w / d
        best = sorted(acc.items(), key=lambda kv: -kv[1])[:4]; tot = sum(w for _, w in best) or 1
        return [(g, w / tot) for g, w in best]
    def near(self, p):
        hit, n, fi, _ = self.tree.find_nearest(p); return hit, n, self.blend(fi, hit)
    def cast(self, o, d, far=50):
        hit, n, fi, _ = self.tree.ray_cast(o, d.normalized(), far)
        return None if hit is None else (hit, n, self.blend(fi, hit))


class Part(K.Part):
    """elemkit's part, its corners each weighted to several bones ([(bone, weight), ...] in `bone`, or one bone's name)."""
    def add(self, verts, faces, pid, g, bone):
        many = isinstance(bone, list) and bone and isinstance(bone[0], list)  # (a list a corner)
        super().add(verts, faces, pid, g, bone if many else [bone] * len(verts))
    def build(self, smooth=True):
        ws, self.bone = self.bone, [None] * len(self.verts)
        o = super().build(smooth); self.bone = ws
        for i, w in enumerate(ws):
            for n, k in ([(w, 1.0)] if isinstance(w, str) else w or []):
                (o.vertex_groups.get(n) or o.vertex_groups.new(name=n)).add([i], k, 'REPLACE')
        return o


def path(part, pts, radii, nref, pid, w, flat=1.0, sides=7, g0=0.0, g1=1.0, cap=True):
    """A tube along the points, thin along nref by `flat`; a radius of 0 closes it to a point. w: weights, or one a point."""
    vs, gs, ws, rings, fs = [], [], [], [], []; n = len(pts); per = isinstance(w, list) and w and isinstance(w[0], list)
    for i, (p, r) in enumerate(zip(pts, radii)):
        t = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized(); side = nref.cross(t)
        side = side.normalized() if side.length > 1e-4 else t.orthogonal().normalized(); nn = t.cross(side).normalized()
        ring = [p] if r <= 1e-5 else [p + side * math.cos(a * TAU / sides) * r + nn * math.sin(a * TAU / sides) * r * flat for a in range(sides)]
        rings.append(list(range(len(vs), len(vs) + len(ring)))); vs += ring; gs += [g0 + (g1 - g0) * i / (n - 1)] * len(ring); ws += [w[i] if per else w] * len(ring)
    for a, b in zip(rings, rings[1:]):
        if len(b) == 1 and len(a) == 1: continue
        for i in range(sides):
            j = (i + 1) % sides
            fs.append((a[i], a[j], b[0]) if len(b) == 1 else (a[0], b[j], b[i]) if len(a) == 1 else (a[i], a[j], b[j], b[i]))
    if cap:
        for r in (rings[0], rings[-1]):
            if len(r) > 1: fs.append(tuple(r))
    part.add(vs, fs, pid, gs, ws)

def curve(base, d, length, curl, n=5):
    d = d.normalized(); return [base + d * (length * t) + curl * (length * t * t) for t in (i / (n - 1) for i in range(n))]

def lock(part, base, d, ln, r, curl, pid, w, nref=X, flat=0.45, sides=6):
    """One thick flattened lock of hair: fat in the middle, closing to a point."""
    path(part, curve(base, d, ln, curl, 5), [r * k for k in (0.75, 1.0, 0.9, 0.55, 0.0)], nref, pid, w, flat, sides)

def ball(part, c, r, pid, w, sq=(1, 1, 1), rot=None, seg=10, rings=7, g=0.5):
    K.ellipsoid(part, c, tuple(r * k for k in sq), pid, w, rot=rot, seg=seg, rings=rings, g=g)


def shell(part, skin, at, ns, nt, off, thick, pid, g=0.5, rim=None, rimw=1, far=3.0, closed=False, keep=None, rw=None, out=False):
    """A sheet laid over the body. at(s, t) (0..1 each) gives a point on an axis inside it and the way out from there: a
    ray cast back in finds the skin, and the sheet stands `off` (a number, or f(s, t)) above it, its edge turned down
    `thick`. rim: the part id of a border one cell wide, `rw` across. closed: t runs right round. keep(s, t): cells left out.
    out: the ray cast from the axis outward instead, to the first skin it leaves by (a chest under a low-slung head)."""
    val = lambda f, s, t: f(s, t) if callable(f) else f
    P, W, N = {}, {}, {}
    T = nt if closed else nt + 1
    S_, T_ = [i / ns for i in range(ns + 1)], [j / nt for j in range(nt + 1)]
    if rw and not keep:  # (the outermost cells narrowed to the border's width)
        def at_(s, t): o, d = at(s, t); h = skin.cast(o, d, far) if out else skin.cast(o + d.normalized() * far, -d, far); return h[0] if h else o + d.normalized() * far * 0.3
        Ls = sum((at_((i + 1) / 6, 0.5) - at_(i / 6, 0.5)).length for i in range(6)); Lt = sum((at_(0.5, (i + 1) / 10) - at_(0.5, i / 10)).length for i in range(10))
        def narrow(n, L): e = min(rw / max(L, 1e-6), 1 / n); return [0.0] + [e + (1 - 2 * e) * i / (n - 2) for i in range(n - 1)] + [1.0] if n > 2 else [i / n for i in range(n + 1)]
        S_ = narrow(ns, Ls); T_ = T_ if closed else narrow(nt, Lt)
    for i in range(ns + 1):
        for j in range(T):
            s, t = S_[i], T_[j]; o, d = at(s, t); d = d.normalized(); h = skin.cast(o, d, far) if out else skin.cast(o + d * far, -d, far)
            if h is None: q, _, w = skin.near(o + d * 0.3); h = (q, d, w)
            nn = (h[1] * 0.35 + d * 0.65).normalized(); P[i, j] = h[0]; N[i, j] = nn; W[i, j] = h[2]
    # Evened out along the sheet, so it bridges the hollows as cloth or plate would rather than sinking into them.
    H = {k: (P[k] - at(S_[k[0]], T_[k[1]])[0]).length for k in P}
    for _ in range(2):
        H2 = {}
        for (i, j), h in H.items():
            nb = [H[a, (b % nt) if closed else b] for a, b in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)) if 0 <= a <= ns and (closed or 0 <= b <= nt)]
            H2[i, j] = max(h, 0.4 * h + 0.6 * sum(nb) / len(nb))
        H = H2
    vs, gs, pids, ws, idx = [], [], [], [], {}
    def put(k, up):
        s, t = S_[k[0]], T_[k[1]]; o, d = at(s, t); d = d.normalized()
        vs.append(o + d * H[k] + N[k] * up); ws.append(W[k]); return len(vs) - 1
    live = lambda i, j: 0 <= i < ns and (closed or 0 <= j < nt) and (keep is None or keep((i + 0.5) / ns, ((j % nt) + 0.5) / nt))
    cells = [(i, j) for i in range(ns) for j in range(nt) if live(i, j)]
    def edge(i, j):  # how many cells in from the edge
        for r in range(1, rimw + 1):
            if any(not live(i + a * r, j + b * r) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))): return r - 1
        return rimw
    fs = []
    def vert(k, rimmed):
        key = (k, rimmed)
        if key not in idx:
            s, t = S_[k[0]], T_[k[1]]; idx[key] = put(k, val(off, s, t) + (thick * 0.55 if rimmed and rim is not None else 0)); gg = val(g, s, t); gs.append(clamp(gg + (0.25 if rimmed else 0))); pids.append(rim if rimmed and rim is not None else pid)
        return idx[key]
    low = {}
    def foot(k, rimmed):
        if k not in low: low[k] = put(k, val(off, S_[k[0]], T_[k[1]]) - thick); gs.append(0.12); pids.append(rim if rimmed and rim is not None else pid)
        return low[k]
    for i, j in cells:
        j1 = (j + 1) % nt if closed else j + 1; r = edge(i, j) < rimw and rim is not None
        q = [(i, j), (i + 1, j), (i + 1, j1), (i, j1)]; fs.append(tuple(vert(k, r) for k in q))
        for (a, b), (da, db) in zip(((0, 1), (1, 2), (2, 3), (3, 0)), ((0, -1), (1, 0), (0, 1), (-1, 0))):
            if not live(i + da, j + db): fs.append((vert(q[b], r), vert(q[a], r), foot(q[a], r), foot(q[b], r)))
            elif rim is not None and r and edge(i + da, (j + db) % nt if closed else j + db) >= rimw: fs.append((vert(q[b], True), vert(q[a], True), vert(q[a], False), vert(q[b], False)))
    part.add(vs, fs, pids, gs, ws)

def fell(o, skin, k=0.75):
    """Locks of hair lit as the coat they lie on: their normals turned `k` of the way to the skin's under them, so the light
    along an outline runs round the beast and not round every lock."""
    me = o.data; me.update(); out = []
    for v in me.vertices:
        _, n, fi, _ = skin.tree.find_nearest(v.co); a, b, c = (skin.v[i] for i in skin.f[fi]); f = (b - a).cross(c - a).normalized(); out.append((v.normal * (1 - k) + (f if f.dot(n) > 0 else -f) * k).normalized())
    me.normals_split_custom_set_from_vertices(out)

def settle(names, clip='Idle'):
    """Turns these bones' keys in every clip so that they stand just as they rest at the start of `clip`: a beast modelled as it stands."""
    keys = lambda act, n: {f.array_index: f for f in act.layers[0].strips[0].channelbags[0].fcurves if f.data_path == f'pose.bones["{n}"].rotation_quaternion'}
    act0 = bpy.data.actions[clip]; t0 = act0.frame_range[0]
    for n in names:
        k0 = keys(act0, n)
        if len(k0) < 4: continue
        q0 = Quaternion([k0[i].evaluate(t0) for i in range(4)]).normalized().inverted()
        for act in bpy.data.actions:
            k = keys(act, n)
            if len(k) < 4: continue
            for j in range(min(len(k[i].keyframe_points) for i in range(4))):
                q = q0 @ Quaternion([k[i].keyframe_points[j].co[1] for i in range(4)])
                for i in range(4): p = k[i].keyframe_points[j]; d = q[i] - p.co[1]; p.co[1] += d; p.handle_left[1] += d; p.handle_right[1] += d

def ram_horn(H, s, t):
    """The middle of a ram's horn (s: its side) at t along it: up from the brow and right round beside the head, then forward and out to a point."""
    q = min(t, 0.74) / 0.74; a = math.radians(48 + 232 * q); r = 0.8 * (1 - 0.12 * q); out = sm((t - 0.6) / 0.4)
    c = V((0.2 + 0.42 * sm(q / 0.45) + 0.36 * q, 0.38, 0.0)); f = max(0.0, t - 0.74) / 0.26
    return H + V((s * (c.x + 0.5 * out), c.y - math.cos(a) * r - 1.05 * f, c.z + math.sin(a) * r - 0.04 * f + 0.22 * f * f))
