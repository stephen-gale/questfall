# The sample's body, clothes, hair and paint, into <out>/<outfit>.bin/.json/.png:  python build.py <out> <bare|scarlet> [triangles for the body]
import sys, json, math, numpy as np, bpy, os
import figure as f, paintwork as P
from figure import X, KW, KB, J2, FB, UV, unit, HAND
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import scipy.sparse as sp
OUT, WHICH, NT = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 7600
os.makedirs(OUT, exist_ok=True); FIT, HAIR = (WHICH.split('_') + ['short'])[:2]; ARMOUR = FIT == 'scarlet'; DEF = FIT == 'defias'; SHOD = ARMOUR or DEF
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.engine = 'CYCLES'; S.cycles.samples = 1
ki = KB.index; W = lambda *n: sum(KW[:, ki(k)] for k in n)
use = np.unique([i for q in FB for i in q[0]]); NB = int(f.ids('body')[-1]) + 1
E_ = {(min(a, b), max(a, b)) for q, _, _ in FB for a, b in zip(q, q[1:] + q[:1])}; E_ = np.array(list(E_)); n = len(X)
A = sp.coo_matrix((np.ones(len(E_) * 2), (np.r_[E_[:, 0], E_[:, 1]], np.r_[E_[:, 1], E_[:, 0]])), (n, n)).tocsr(); deg = np.maximum(np.asarray(A.sum(1)).ravel(), 1); L = sp.diags(1 / deg) @ A
def soft(V, w, k):      # (the shape smoothed where w says)
    V = V.copy(); w = w[:, None]
    for _ in range(k): V = V + w * 0.6 * (L @ V - V); V = V - w * 0.0 * V
    return V
def norms(V):
    N = np.zeros_like(V)
    for q, _, _ in FB:
        c = np.cross(V[q[2]] - V[q[0]], V[q[3 if len(q) > 3 else 1]] - V[q[1 if len(q) > 3 else 0]]); N[q] += c
    return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
ss = P.ss; V = X.copy(); body = np.zeros(n); body[:NB] = 1; y = X[:, 1]
arm = W('upperarml', 'upperarmr'); fore = W('lowerarml', 'lowerarmr'); hand = W('wristl', 'handl', 'wristr', 'handr'); calf = W('lowerlegl', 'lowerlegr'); foot = W('footl', 'footr', 'toesl', 'toesr'); thigh = W('upperlegl', 'upperlegr'); limb = np.clip(arm + fore + hand, 0, 1)
low = np.clip(1 - limb, 0, 1) * body
def along(s, a, b, V=X): p, q = J2[f'{a}_{s}'], J2[f'{b}_{s}']; return (V - p) @ (q - p) / ((q - p) @ (q - p))
side = X[:, 0] > 0; fa = np.where(side, along('l', 'lowerarm', 'hand'), along('r', 'lowerarm', 'hand'))
if ARMOUR:
    V = soft(V, low * ss(1.45, 1.38, y) * ss(.55, .65, y) * .5, 5)      # (cloth over the navel and the rest)
    N = norms(V); V += N * (low * ss(1.60, 1.56, y) * ss(.42, .5, y) * .006 + low * ss(1.06, 1.02, y) * ss(.5, .6, y) * .006 + (arm + fore) * .005)[:, None]
    V += norms(V) * (np.clip(foot + calf * ss(.5, .42, y), 0, 1) * .016)[:, None]
    V = soft(V, calf * ss(.5, .4, y) * .5, 8)
    V += norms(V) * (np.clip(hand + fore * ss(.45, .6, fa), 0, 1) * .005)[:, None]
    V[(foot > .5) & (V[:, 1] < .012), 1] = 0
elif DEF:      # (a vest, trousers tucked into boots, gloves and a band)
    V = soft(V, low * ss(1.45, 1.38, y) * ss(.55, .65, y) * .5, 5); N = norms(V); V += N * (low * ss(1.58, 1.55, y) * ss(.4, .46, y) * .007)[:, None]; V += norms(V) * (low * ss(.52, .47, y) * ss(.42, .46, y) * .008)[:, None]
    V += norms(V) * (np.clip(foot + calf * ss(.40, .36, y), 0, 1) * .012)[:, None]; V += norms(V) * (np.clip(hand + fore * ss(.40, .44, fa), 0, 1) * .006)[:, None]; V[(foot > .5) & (V[:, 1] < .012), 1] = 0
else:
    w = low * ss(1.075, 1.065, y) * np.clip(thigh * 2 + W('hips') * 2 + W('spine') * 2, 0, 1) * ss(.70, .71, y)
    V = soft(V, w * .8, 8); V += norms(V) * (w * .011)[:, None]
V[NB:] = X[NB:]
# ---- The meshes: body (with its own unwrap), then parts ----
def obj(name, V, F, uvs=None, w=None, part=None):
    me = bpy.data.meshes.new(name); me.from_pydata([(x, -z, y) for x, y, z in V], [], F); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    u = me.uv_layers.new(name='uv')
    if uvs is not None: u.data.foreach_set('uv', np.array(uvs, float).ravel())
    if w is not None:
        for k, b in enumerate(KB):
            g = o.vertex_groups.new(name=b); nz = np.nonzero(w[:, k] > .004)[0]
            for i in nz: g.add([int(i)], float(w[i, k]), 'REPLACE')
    a = me.attributes.new('part', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', np.zeros(len(V) * 3) if part is None else np.array(part, float).ravel())
    me.polygons.foreach_set('use_smooth', [True] * len(F)); return o
def mod(o, kind, **k):
    bpy.context.view_layer.objects.active = o; o.select_set(True); m = o.modifiers.new(kind, kind); [setattr(m, a, b) for a, b in k.items()]; bpy.ops.object.modifier_apply(modifier=m.name)
def dup(o, name): q = o.copy(); q.data = o.data.copy(); q.name = name; bpy.context.collection.objects.link(q); return q
def join(os_):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in os_]; bpy.context.view_layer.objects.active = os_[0]; bpy.ops.object.join(); return os_[0]
drop = lambda q: SHOD and all(foot[i] > .5 and V[i, 1] < .10 for i in q)
re = -np.ones(n, int); re[use] = range(len(use)); fb = [q for q in FB if not drop(q[0])]
base = obj('body', V[use], [[re[i] for i in q[0]] for q in fb], [UV[t] * [.5, 1] for q in fb for t in q[1]], KW[use])
tree = BVHTree.FromPolygons([tuple(p) for p in V[use]], [[re[i] for i in q[0]] for q in fb]); parts = []
def ray(c, d, back=.5):      # (the body's surface from inside, out along d: the farthest hit within `back`)
    h = tree.ray_cast(Vector(c + d * back), Vector(-d), back); return back - h[3] if h[0] is not None else None
import scipy.spatial as sps; kd = sps.cKDTree(V[:NB])
def near(p): return KW[kd.query(p)[1]]
def loft(name, rings, pid, w=None, close=True, cap=False):
    """rings: [[points]...], each round the thing the same way."""
    R = np.array(rings); m, k = R.shape[:2]; vs = R.reshape(-1, 3); F = [[i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j] for i in range(m - 1) for j in range(k if close else k - 1)]
    if cap: F += [list(range(k))[::-1], [(m - 1) * k + j for j in range(k)]]
    pp = [(j / k, i / max(m - 1, 1), pid) for i in range(m) for j in range(k)]; ww = near(vs) if w is None else np.tile(np.eye(len(KB))[ki(w)], (len(vs), 1)); parts.append(obj(name, vs, F, None, ww, pp)); fixn(parts[-1]); return parts[-1]
def fixn(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
def cuff(name, c0, ax, h, prof, pid, bone, k=18, peak=None, least=0):
    """A flared cuff round a limb: prof: [(along, out from the limb)]."""
    a = unit(ax); u = unit(np.cross(a, h)); v = np.cross(a, u); rings = []
    for t, r in prof:
        ring = []
        for j in range(k):
            th = 2 * math.pi * j / k; d = u * math.cos(th) + v * math.sin(th); lift = 0 if peak is None else peak(d) * ss(.4, 1, abs(t) / max(abs(p[0]) for p in prof)); c = c0 + a * t
            b = ray(c, d, .22); ring.append((c0 + a * (t + lift)) + d * (max(b or least, least) + r))
        q = np.array(ring); m = q.mean(0); rr = np.linalg.norm(q - m, axis=1); rr2 = .5 * rr + .25 * (np.roll(rr, 1) + np.roll(rr, -1)); rings.append(m + (q - m) * (rr2 / rr)[:, None])
    return loft(name, rings, pid, bone)
if ARMOUR:
    for s in 'lr':
        e, h = J2[f'lowerarm_{s}'], J2[f'hand_{s}']; ax = unit(e - h); Lf = np.linalg.norm(e - h)
        cuff(f'cuff{s}', h + ax * Lf * .30, ax, HAND[s][1], [(0, .010), (.012, .017), (.05, .021), (.095, .029), (.125, .036), (.128, .026), (.10, .012)], 1, f'lowerarm{s}', 16)
        k, a = J2[f'calf_{s}'], J2[f'foot_{s}']; ax = unit(k - a); fwd = np.array([0, 0, 1.])
        cuff(f'boot{s}', k - ax * .16, ax, fwd, [(-.12, .010), (-.115, .020), (-.02, .022), (0, .036), (.06, .038), (.14, .044), (.19, .050), (.195, .038), (.15, .016)], 2, f'lowerleg{s}', 18, peak=lambda d: .035 * max(0, d[2]) ** 2 - .02 * max(0, -d[2]), least=.06)
if SHOD:
    from scipy.spatial import ConvexHull
    for s in 'lr':
        i = np.nonzero((W(f'foot{s}', f'toes{s}') > .3) & (y < .125) & (body > 0))[0]; hq = X[i]; hh = ConvexHull(hq); ht = BVHTree.FromPolygons([tuple(p) for p in hq], [list(map(int, q)) for q in hh.simplices]); z0, z1 = hq[:, 2].min(), hq[:, 2].max(); rings = []; fw = []
        for t in (0, .05, .16, .32, .48, .62, .76, .88, .96, 1):
            zz = z0 + .006 + (z1 - z0 - .012) * t; m_ = np.abs(hq[:, 2] - np.clip(zz, z0 + .03, z1 - .03)) < .03; cx = (hq[m_][:, 0].min() + hq[m_][:, 0].max()) / 2; cy = .03; g_ = {0: -.022, .05: .010, 1: -.010, .96: .010}.get(t, .015); ring = []
            for a_ in range(14):
                th = 2 * math.pi * a_ / 14; d = np.array([math.cos(th), math.sin(th), 0]); h_ = ht.ray_cast(Vector((cx, cy, zz)), Vector(d)); p_ = np.array([cx, cy, zz + (.012 if t == 1 else -.012 if t == 0 else 0)]) + d * max((h_[3] or .02) + g_, .012); p_[1] = max(p_[1], 0) + (.012 if t > .9 and d[1] < -.2 else 0); ring.append(p_)
            if t == .88: toe = (np.array(ring), np.array([cx, .034, zz]))
            if t > .9: q_, c_ = toe; f_ = {.96: .74, 1: .36}[t]; ring = [c_ + (v_ - c_) * f_ + [0, 0, {.96: .026, 1: .036}[t]] for v_ in q_]
            rings.append(ring); tw = float(ss(.55, .72, t)); fw += [[(f'foot{s}', 1 - tw), (f'toes{s}', tw)]] * 14
        o = loft(f'shoe{s}', rings, 9, f'foot{s}', cap=True)
        if sum(((v_ := [np.array(o.data.vertices[k].co) for k in q.vertices])[0] @ np.cross(v_[1], v_[2])) + (v_[0] @ np.cross(v_[2], v_[-1]) if len(v_) > 3 else 0) for q in o.data.polygons if len(q.vertices) < 5) < 0: print('flipped'); o.data.flip_normals()
        for vi, l_ in enumerate(fw):
            for nm, w_ in l_: o.vertex_groups[nm].add([vi], w_, 'REPLACE') if nm in o.vertex_groups else o.vertex_groups.new(name=nm).add([vi], w_, 'REPLACE')
    def beltring(yy, r, k=28):
        o = []
        for j in range(k):
            t = 2 * math.pi * j / k; d = np.array([math.sin(t), 0, math.cos(t)]); c = np.array([0, yy, .0]); o.append(c + d * ((ray(c, d, .4) or .15) + r))
        return o
    loft('belt', [beltring(a, r) for a, r in ((1.025, .004), (1.027, .017), (1.055, .021), (1.095, .021), (1.122, .017), (1.124, .004))], 3)
    # (the buckle: a shield-shaped plate with three studs, stood off the belt's front)
    if ARMOUR: o = [(-.100, .018), (-.088, .043), (-.03, .036), (0, .043), (.03, .036), (.088, .043), (.100, .018), (.062, -.036), (.028, -.05), (0, -.056), (-.028, -.05), (-.062, -.036)]
    else: o = [(-.066, .046), (0, .040), (.066, .046), (.062, 0), (.054, -.050), (0, -.050), (-.054, -.050), (-.062, 0)]
    def plate(k, z): return [np.array([a * k, 1.076 + b * k, 0]) + [0, 0, (ray(np.array([0, 1.076, 0.]), unit(np.array([a * k, 0, .16])), .4) or .15) * unit(np.array([a * k, 0, .16]))[2] + z] for a, b in o]
    loft('buckle', [plate(1, .014), plate(1, .030), plate(.88, .036), plate(.45, .037), plate(.02, .037)], 4, 'hips')
    for cx, cy, r in ((0, .002, .021), (-.056, .008, .013), (.056, .008, .013)) if ARMOUR else ():
        c = np.array([cx, 1.076 + cy, 0]); z = (ray(np.array([0, 1.076, 0.]), unit(np.array([cx, 0, .16])), .4) or .15) * unit(np.array([cx, 0, .16]))[2] + .034
        loft('stud', [[c + [r * q * math.cos(t), r * q * 1.25 * math.sin(t), z + h] for t in np.arange(8) * math.pi / 4] for q, h in ((1, 0), (.8, .009), (.35, .014), (.02, .015))], 5, 'hips')
# ---- Hair: a cap close to the skull and locks swept back over it ----
eye = X[f.ids('helper-l-eye')].mean(0); HC = np.array([0, eye[1] + .035, .045]); hd = np.eye(len(KB))[ki('head')]
def scalp(az, el, r=0): d = np.array([math.sin(az) * math.cos(el), math.sin(el), math.cos(az) * math.cos(el)]); b = ray(HC, d, .3); return HC + d * ((b or .1) + r)
def hairline(az):      # (how low the hair comes, by how far round from his brow: over the forehead, down before the ears, the nape)
    a = abs(math.degrees(az)); return math.radians(np.interp(a, [0, 25, 48, 62, 78, 92, 105, 125, 180], [40, 38, 30, 12, -18, 2, 6, -28, -42] if HAIR == 'short' else [34, 33, 28, 14, -12, 0, 2, -36, -52]))
az = [math.radians(a) for a in np.linspace(-180, 180, 29)[:-1]]
az = [math.radians(a) for a in np.linspace(-180, 180, 53)[:-1]]
def ridge(p):      # (locks as ridges that run from the brow back over the skull, and down the nape)
    d = p - HC; f1 = math.atan2(d[0], max(d[1], -.02) + .02); f2 = math.atan2(d[0], -d[2]); back = float(ss(.02, -.07, d[2])); q = lambda a: 1 - abs(math.sin(a)) ** .7
    return (q(f1 * 4.5 + .5 + .9 * math.sin(d[2] * 22 + f1)) * (1 - back) + q(f2 * 4 + .6 * math.sin(d[1] * 30)) * back)
rows = []
for t, r0, k in ((0, -.003, 0), (.025, .006, .3), (.09, .011, 1), (.2, .014, 1), (.34, .015, 1), (.5, .016, 1), (.66, .017, 1), (.82, .018, .8), (.94, .018, .4), (.997, .018, 0)):
    ring = []
    for a in az:
        e = hairline(a) + (math.pi / 2 - hairline(a)) * t; p = scalp(a, e); rg = ridge(p); fr_ = math.exp(-(a / .75) ** 2) * math.exp(-((t - .26) / .26) ** 2); jag = (.10 * (rg - .5) if t < .05 else 0)
        ring.append(scalp(a, e - jag, r0 + k * (.013 * rg + (.022 if HAIR == 'short' else .006) * fr_ * (1 + .25 * math.sin(a * 3 + .8)))))
    rows.append(ring)
loft('cap', rows, 6, 'head')
rng = np.random.default_rng(4)
def lock(p0, p1, p2, wide, thick, pid=7):
    """A tapering lock along a bow through three points, its flat side to the skull."""
    R = []; n_ = 5
    for i in range(n_):
        t = i / (n_ - 1); c = p0 * (1 - t) ** 2 + 2 * p1 * t * (1 - t) + p2 * t * t; tan = unit((p1 - p0) * (1 - t) + (p2 - p1) * t + 1e-6); up = unit(c - HC - tan * ((c - HC) @ tan)); sd = np.cross(tan, up)
        k = (.55 + 1.0 * t) if t < .45 else max(.03, (1 - ((t - .45) / .55) ** 1.7)); R.append([c + sd * wide * k + up * -.002, c + sd * wide * .45 * k + up * thick * k, c + up * thick * 1.25 * k, c - sd * wide * .45 * k + up * thick * k, c - sd * wide * k + up * -.002, c - up * thick * .4 * k])
    loft('lock', R, pid, 'head', cap=True)
def sweep(a0, e0, a1, e1, r0, rm, r1, w, t): lock(scalp(a0, e0, r0), scalp((a0 + a1) / 2, (e0 + e1) / 2, rm), scalp(a1, e1, r1), w, t)
r = math.radians
if HAIR != 'short': import hair; hair.make(HAIR, globals())
for sgn in (1, -1) if HAIR == 'short' else (): lock(scalp(sgn * r(73), r(14), .001), scalp(sgn * r(77), r(-6), .005), scalp(sgn * r(76), r(-27), .001), .013, .004)
for a, a1, e1, w in ((-30, -42, 26, .010), (22, 34, 29, .010)) if HAIR == 'short' else (): lock(scalp(r(a), r(48), .020), scalp(r(a1), r(42), .022), scalp(r(a1 * 1.08), r(e1), .004), w, .005)
for a in (-165, -150, -132, 132, 150, 165, 180) if HAIR == 'short' else (): lock(scalp(r(a), r(-8), .012), scalp(r(a), r(-32), .015), scalp(r(a + 3), r(-52), .010), .017, .006)
ys = np.linspace(eye[1] - .125, eye[1] - .075, 101); zs = [.5 - (tree.ray_cast(Vector((0.004, q, .5)), Vector((0, 0, -1)), 1)[3] or .5) for q in ys]; zs = np.array(zs); dent = np.array([min(zs[max(0, i - 14):i + 1].max(), zs[i:i + 15].max()) - zs[i] for i in range(101)]); MOUTH = np.array([0, ys[dent[10:90].argmax() + 10], zs.max()]); print('mouth', MOUTH - eye, dent.max())
for sgn in (1, -1):      # (heavy brows)
    q = lambda dx, dy: np.array([sgn * (eye[0] + dx), eye[1] + dy, 0])
    def onface(p): h = tree.ray_cast(Vector((p[0], p[1], .5)), Vector((0, 0, -1)), 1); return np.array([p[0], p[1], .5 - h[3] + .001])
    a, b, c, d = onface(q(-.027, .021)), onface(q(-.008, .027)), onface(q(.016, .031)), onface(q(.034, .021))
    R = []
    for p, wd in ((a, .0062), (b, .0075), (c, .0062), (d, .0012)): R.append([p + [0, wd, -.003], p + [0, wd * .5, .0042], p + [0, -wd * .6, .004], p + [0, -wd, -.003]])
    loft('brow', R, 8, 'head', cap=True)
if DEF:      # (the red mask: over his nose and round his neck, its point on his chest)
    rows_ = []; yt = eye[1] - .018
    for t in np.linspace(0, 1, 9):
        ring = []
        for q in range(32):
            th = 2 * math.pi * q / 32; fr_ = max(0, math.cos(th)); d = np.array([math.sin(th), 0, math.cos(th)]); yy = yt - .012 * (1 - fr_) - (.030 + .11 * t if False else 0) - t * (.125 + .115 * fr_ ** 3); c = np.array([0, yy, .035]); cy_ = np.array([0, max(yy, eye[1] - .105), .035]); b = ray(c, d, .26) or .05; b2 = ray(cy_, d, .26) or .05
            k = ss(.42, .8, t); b = max(b, b2 * (1 - k) + b * k) if yy < eye[1] - .105 else b; fr2 = max(0, math.cos(th)) ** 2; b = max([b] + [(ray(np.array([0, max(yy + dy_, eye[1] - .125), .035]), unit(np.array([math.sin(th + da), 0, math.cos(th + da)])), .26) or 0) * math.cos(da) for dy_ in (-.022, 0, .022) for da in (-.2, -.1, 0, .1, .2)]) if yy > eye[1] - .14 else b; ring.append(c + d * (b + .009 + .006 * fr2 + .006 * math.sin(th * 5 + t * 7) * t * (1 - t) * 2))
        rows_.append(ring)
    rows_ = [[p - unit(p - [0, p[1], .035]) * .010 for p in rows_[0]]] + rows_ + [[p - unit(p - [0, p[1], .035]) * .014 + [0, .004, 0] for p in rows_[-1]]]
    loft('mask', rows_, 11); 
hi_parts = join(parts); bpy.ops.object.select_all(action='DESELECT'); hi_parts.select_set(True); bpy.context.view_layer.objects.active = hi_parts
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(62), island_margin=.004); bpy.ops.object.mode_set(mode='OBJECT')
u = np.zeros(len(hi_parts.data.loops) * 2); hi_parts.data.uv_layers[0].data.foreach_get('uv', u); u = u.reshape(-1, 2) * [.49, .98] + [.505, .01]; hi_parts.data.uv_layers[0].data.foreach_set('uv', u.ravel())
low_parts = dup(hi_parts, 'low_parts')
# ---- What the game gets: fewer triangles, the full shape's shading ----
lowb = dup(base, 'low'); tri = lambda o: sum(len(p.vertices) - 2 for p in o.data.polygons)
g = lowb.vertex_groups.new(name='_less'); hw = KW[use]; k_ = np.clip(.25 + .75 * (1 - hw[:, ki('head')]), 0, 1) * np.where(hand[use] > .5, 1.0, 1); q_ = np.clip(hand[use] + W('toesl', 'toesr')[use], 0, 1); hh_ = hw[:, ki('head')]; mo = (hh_ > .5) & (abs(X[use][:, 0]) < .045) & (X[use][:, 2] < .135) & (X[use][:, 1] < eye[1] - .06) & (X[use][:, 1] > eye[1] - .14); ld = np.where(hh_ > .5, np.where(X[use][:, 2] > .06, .22, .8), .42 + .5 * q_); ld[mo] = 1; ld[(X[use][:, 1] > 1.55) & (hh_ < .97) & (hh_ > .03)] = .25; [g.add([i], float(ld[i]), 'REPLACE') for i in range(len(use))]
mod(lowb, 'TRIANGULATE'); mod(lowb, 'DECIMATE', ratio=NT / tri(lowb), vertex_group='_less', vertex_group_factor=1.0, use_symmetry=False)
hi = dup(base, 'hi'); mod(hi, 'SUBSURF', levels=1, render_levels=1); mod(hi_parts, 'SUBSURF', levels=1, render_levels=1, subdivision_type='SIMPLE')
print('TRIS body', tri(lowb), 'parts', tri(low_parts), 'high', tri(hi))
# ---- What the paint needs to know, laid out on the atlas ----
def geo(o):
    me = o.data; m = len(me.vertices); a = np.zeros(m * 3); me.vertices.foreach_get('co', a); a = a.reshape(-1, 3); b = np.zeros(m * 3); me.vertices.foreach_get('normal', b); b = b.reshape(-1, 3); t = lambda q: np.stack([q[:, 0], q[:, 2], -q[:, 1]], 1); return t(a), t(b)
def cavity(o, steps):
    P_, N_ = geo(o); e = np.zeros(len(o.data.edges) * 2, int); o.data.edges.foreach_get('vertices', e); e = e.reshape(-1, 2); m = len(P_); a = sp.coo_matrix((np.ones(len(e) * 2), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), (m, m)).tocsr(); lp = sp.diags(1 / np.maximum(np.asarray(a.sum(1)).ravel(), 1)) @ a
    Q, out = P_.copy(), []
    for i in range(max(steps)):
        Q = lp @ Q
        if i + 1 in steps: out.append(((P_ - Q) * N_).sum(1))
    return out
R_ = 2048; res = (R_, R_ // 2)
def bake(attr_by_obj, kind='EMIT', samples=1):
    im = bpy.data.images.new('b', *res, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; mat = bpy.data.materials.new('b'); mat.use_nodes = True; nt = mat.node_tree; nt.nodes.clear(); e = nt.nodes.new('ShaderNodeEmission'); at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'tmp'; ou = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(at.outputs['Vector'], e.inputs[0]); nt.links.new(e.outputs[0], ou.inputs[0]); tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = im; nt.nodes.active = tx
    S.cycles.samples = samples; S.render.bake.margin = 6; S.render.bake.use_clear = False
    for o, d in attr_by_obj.items():
        ob = bpy.data.objects[o]; ob.data.materials.clear(); ob.data.materials.append(mat)
        if d is not None: a = ob.data.attributes.get('tmp') or ob.data.attributes.new('tmp', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', np.asarray(d, float).ravel())
    bpy.ops.object.select_all(action='DESELECT'); [bpy.data.objects[o].select_set(True) for o in attr_by_obj]; bpy.context.view_layer.objects.active = bpy.data.objects[list(attr_by_obj)[0]]
    bpy.ops.object.bake(type=kind); a = np.array(im.pixels[:], np.float32).reshape(res[1], res[0], 4); return a[..., :3]
hi.name, hi_parts.name = 'hi', 'hip'
[setattr(o, 'hide_render', True) for o in (base, lowb, low_parts)]
def groups(o):
    w = np.zeros((len(o.data.vertices), len(KB))); names = [g.name for g in o.vertex_groups]
    for i, v_ in enumerate(o.data.vertices):
        for g in v_.groups:
            if names[g.group] in KB: w[i, ki(names[g.group])] += g.weight
    return w
B = {}; Gb, Gp = geo(hi), geo(hi_parts); wb, wp = groups(hi), groups(hi_parts); sm = lambda w, *n_: sum(w[:, ki(k)] for k in n_); cb, cp = cavity(hi, (3, 14)), cavity(hi_parts, (2, 5))
three = lambda fn: {'hi': np.stack(fn(wb), 1), 'hip': np.stack(fn(wp), 1)}
B['pos'] = bake({'hi': Gb[0], 'hip': Gp[0]}); B['nrm'] = bake({'hi': Gb[1], 'hip': Gp[1]})
B['w1'] = bake(three(lambda w: [sm(w, 'upperarml', 'upperarmr'), sm(w, 'lowerarml', 'lowerarmr'), sm(w, 'wristl', 'handl', 'wristr', 'handr')])); B['w2'] = bake(three(lambda w: [sm(w, 'upperlegl', 'upperlegr'), sm(w, 'lowerlegl', 'lowerlegr'), sm(w, 'footl', 'footr', 'toesl', 'toesr')]))
eyev = np.zeros(len(Gb[0])); q = Gb[0] - [0, 0, 0]
part = np.zeros(len(hi_parts.data.vertices) * 3); hi_parts.data.attributes['part'].data.foreach_get('vector', part)
B['part'] = bake({'hi': np.zeros_like(Gb[0]), 'hip': part.reshape(-1, 3)}); B['cav'] = bake({'hi': np.stack([cb[0], cb[1], sm(wb, 'head')], 1), 'hip': np.stack([cp[0], cp[1], sm(wp, 'head')], 1)})
B['ao'] = bake({'hi': None, 'hip': None}, 'AO', 24)
ex = f.UV[np.array([i for q, u_, h in zip(f.F, f.FT, f.G) if 'eye' in h and 'helper' in h and 'lash' not in h for i in u_])]
np.savez(f'{OUT}/{WHICH}_bake.npz', **{k: v_.astype(np.float32) for k, v_ in B.items()}, eye=eye, HC=HC, mouth=MOUTH, eyeuv=np.r_[ex.min(0), ex.max(0)], joints=json.dumps({k: v_.tolist() for k, v_ in J2.items()}))
# ---- Export: corners split where the paint's seams are, normals off the full shape ----
bv = {}; pack = []
for lo_, hi_ in ((lowb, hi), (low_parts, None)):
    me = lo_.data; me.calc_loop_triangles(); Pn = geo(lo_); wl = groups(lo_); uv = np.zeros(len(me.loops) * 2); me.uv_layers[0].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
    if hi_ is not None:
        t = sps.cKDTree(Gb[0]); d, i = t.query(Pn[0], k=4); nn = Gb[1][i]; ok = (nn * Pn[1][:, None]).sum(2) > .3; w_ = ok / (d + 1e-5); nn = (nn * w_[..., None]).sum(1); bad = ~ok.any(1); nn[bad] = Pn[1][bad]; Pn = (Pn[0], nn / np.linalg.norm(nn, axis=1, keepdims=True))
    lt = np.array([(t.loops[0], t.loops[1], t.loops[2]) for t in me.loop_triangles]); lv = np.zeros(len(me.loops), int); me.loops.foreach_get('vertex_index', lv); pack.append((Pn[0], Pn[1], wl, uv, lt, lv))
vs, key, idx = [], {}, []
for m_, (p, nn, wl, uv, lt, lv) in enumerate(pack):
    for l in lt.ravel():
        k = (m_, lv[l], round(uv[l, 0], 5), round(uv[l, 1], 5))
        if k not in key:
            w = wl[lv[l]]; o4 = np.argsort(-w)[:4]; w4 = w[o4] / max(w[o4].sum(), 1e-9); key[k] = len(vs); vs.append(np.r_[p[lv[l]], nn[lv[l]], uv[l], o4, w4])
        idx.append(key[k])
vs = np.array(vs, np.float32); vs.tofile(f'{OUT}/{WHICH}.bin'); np.array(idx, np.uint32).tofile(f'{OUT}/{WHICH}.idx'); json.dump({**f.RIG, 'verts': len(vs), 'tris': len(idx) // 3, 'body': tri(lowb), 'parts': tri(low_parts)}, open(f'{OUT}/{WHICH}.json', 'w')); print('VERTS', len(vs), 'TRIS', len(idx) // 3)
P.main(OUT, WHICH)
