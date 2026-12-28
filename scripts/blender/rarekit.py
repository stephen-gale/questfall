# What the rare elites' forms (rares.py) are made with: a finished mob's GLB opened at rest, its atlas recoloured by hue,
# parts of its body made bigger, and new pieces (horns, crystals, plates, barnacles, egg sacs, iron, feathers) set on its
# skin wherever a ray meets it, each following the bones the skin under it follows, so every clip works as it did.
#
#   import rarekit as R
#   R.open_mob(glb, name); R.coat(...); R.bulk(...); R.spike('bone', R.top(0, 1), ...); R.done(out)
import bpy, math, os, sys
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import gnollkit as K
import bosskit as B
from gnollkit import V, rgb, ss, mix, paint
from guardian_tints import pick, ramp

name = rig = None
tall = 1.0   # (how high the mob stood before)
mob, parts, swatches = [], {}, {}
_tree = None


def open_mob(glb, form):
    """The mob's GLB into an empty scene at rest, everything of it named for the form."""
    global name, rig, _tree, tall
    name, _tree = form, None; mob.clear(); parts.clear(); swatches.clear()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=glb)
    rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); rig.data.pose_position = 'REST'; rig.name = f'{form}_Rig'
    for o in list(bpy.data.objects):
        if o.type != 'MESH': continue
        if o.name.startswith('Icosphere'): bpy.data.objects.remove(o); continue   # (the importer's own bone widget)
        o.name = f'{form}_{o.name}'; mob.append(o)
    for m in list(bpy.data.materials): m.name = f'{form}_{m.name}'
    bpy.context.view_layer.update()
    tall = height()
    # The new pieces' atlas: small, eight swatches by four, painted as they're asked for (`swatch`).
    im = bpy.data.images.new(f'{form}_kit', 256, 256); mat = bpy.data.materials.new(f'{form}_kit'); mat.use_nodes = True
    mat.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 1.0
    K.setup(rig, im, mat); parts['kit'] = K.Part(f'{form}_Kit', mat)


def height(): z = [(o.matrix_world @ v.co).z for o in bpy.data.objects if o.type == 'MESH' for v in o.data.vertices]; return max(z) - min(z)


def images(only=None):
    """The atlases (of the meshes `only` names) not yet recoloured, and where each is used."""
    out = {}
    for o in mob:
        if only and not any(x in o.name for x in only): continue
        for i, m in enumerate(o.data.materials):
            if only and m and not m.get('coated'): m = o.data.materials[i] = m.copy(); m['coated'] = 1   # (these pieces' own colours, whatever the rest is given after)
            elif not only and m and m.get('coated'): continue
            for n in (m.node_tree.nodes if m and m.node_tree else []):
                if n.type == 'TEX_IMAGE' and n.image and n.image.size[0]: out.setdefault(n.image.name, (n.image, []))[1].append(n)
    return out


def coat(*rows, light=1.0, only=None):
    """The mob's atlas in other colours, as the guardians' coats (guardian_tints.py): rows of (texels by hue, sat and val;
    their colours, darkest first; gain), the first that takes a texel keeping it."""
    for im, nodes in images(only).values():
        w, h = im.size; px = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4); c = px[..., :3].copy()
        mx, mn = c.max(-1), c.min(-1); d = mx - mn; safe = np.where(d == 0, 1, d); r, g, b = c[..., 0], c[..., 1], c[..., 2]
        hue = np.where(mx == r, ((g - b) / safe) % 6, np.where(mx == g, (b - r) / safe + 2, (r - g) / safe + 4)) * 60
        hsv = (np.where(d == 0, 0, hue), d / np.where(mx == 0, 1, mx), mx); out = c * light; left = np.ones(mx.shape, bool)
        for sel, stops, gain in rows:
            m = pick(hsv, **sel) & left; left &= ~m; out[m] = (ramp(np.clip(mx * gain, 0, 1), stops) / 255)[m]
        px[..., :3] = np.clip(out, 0, 1)
        ni = bpy.data.images.new(f'{name}_{im.name}', w, h); ni.pixels[:] = px.ravel(); ni.pack()
        for n in nodes: n.image = ni


def byplace(fn, only=None):
    """The mob's own skin painted by where each speck of it lies on the body, not by its old colour alone: fn(points, normals,
    colours, bones) -> colours, all for the specks at once, `bones` the name of the one each hangs on most (a swirl round a
    shoulder, plates down a back). After coat()."""
    for im, nodes in images(only).values():
        w, h = im.size; px = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, 4); P = np.zeros((h, w, 3), np.float32); N = np.zeros((h, w, 3), np.float32); B = np.full((h, w), -1); names = []
        for o in mob:
            if only and not any(x in o.name for x in only) or not o.data.uv_layers: continue
            mine = {i for i, m in enumerate(o.data.materials) if m and m.node_tree and any(n in nodes for n in m.node_tree.nodes if n.type == 'TEX_IMAGE')}
            if not mine: continue
            mw = o.matrix_world; at = np.array([mw @ v.co for v in o.data.vertices], np.float32); n3 = mw.to_3x3(); nr = np.array([(n3 @ v.normal).normalized() for v in o.data.vertices], np.float32); ws = [max(x, key=x.get) if x else '' for x in weights(o)]
            uv = np.array([d.uv for d in o.data.uv_layers[0].data], np.float32) * (w, h) - .5; o.data.calc_loop_triangles()
            for t in o.data.loop_triangles:
                if t.material_index not in mine: continue
                a, b, c = uv[list(t.loops)]; x0, y0 = np.floor(np.minimum(np.minimum(a, b), c) - 1).astype(int); x1, y1 = np.ceil(np.maximum(np.maximum(a, b), c) + 1).astype(int); x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, w - 1), min(y1, h - 1)
                d = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
                if abs(d) < 1e-6 or x1 < x0 or y1 < y0: continue
                X, Y = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1)); v = ((X - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (Y - a[1])) / d; q = ((b[0] - a[0]) * (Y - a[1]) - (X - a[0]) * (b[1] - a[1])) / d
                pad = 1.2 / max(1.0, abs(d) ** .5); hit = (v >= -pad) & (q >= -pad) & (v + q <= 1 + pad); hit &= (B[Y, X] < 0) | ((v >= 0) & (q >= 0) & (v + q <= 1))
                if not hit.any(): continue
                v, q = v[hit][:, None], q[hit][:, None]; i, j, k = t.vertices; bone = ws[i]
                if bone not in names: names.append(bone)
                P[Y[hit], X[hit]] = at[i] * (1 - v - q) + at[j] * v + at[k] * q; N[Y[hit], X[hit]] = nr[i] * (1 - v - q) + nr[j] * v + nr[k] * q; B[Y[hit], X[hit]] = names.index(bone)
        on = B >= 0; px[on, :3] = np.clip(fn(P[on], N[on], px[on][:, :3], np.array(names)[B[on]]), 0, 1)
        for _ in range(6):      # (run on past each piece's edge, so no thread of the old colour shows at a seam)
            for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                near = np.roll(on, (dy, dx), (0, 1)) & ~on; px[near, :3] = np.roll(px[..., :3], (dy, dx), (0, 1))[near]; on = on | near
        ni = bpy.data.images.new(f'{name}_{im.name}', w, h); ni.pixels[:] = px.ravel(); ni.pack()
        for n in nodes: n.image = ni


def grain(P, size, seed=0):
    """Soft lumps in space, 0 to 1, `size` metres across."""
    q = P / size; i = np.floor(q).astype(int); f = q - i; f = f * f * (3 - 2 * f); out = 0
    for c in range(8):
        o = np.array([c & 1, c >> 1 & 1, c >> 2 & 1]); k = i + o; r = np.sin(k[:, 0] * 127.1 + k[:, 1] * 311.7 + k[:, 2] * 74.7 + seed * 19.3) * 43758.5453; out = out + (r - np.floor(r)) * np.prod(np.where(o, f, 1 - f), -1)
    return out


def scales(P, N, size):
    """Overlapping scales: 0 at each one's edge to 1 at its middle, laid over whichever way the skin faces."""
    a = np.argmax(np.abs(N), -1); u = np.where(a == 0, P[:, 1], P[:, 0]) / size; v = np.where(a == 2, P[:, 1], P[:, 2]) / size; best = 9
    for row in (0, 1):
        x = u + .5 * row; y = v / .8 + .5 * row; best = np.minimum(best, np.hypot(x - np.round(x), (y - np.round(y)) * .8))
    return np.clip(1 - best / .52, 0, 1)


def lamp(part, colour, strength=0.9):
    """The mob's own glowing materials whose name holds `part`, in another colour."""
    for m in {m for o in mob for m in o.data.materials if m and part in m.name}:
        s = m.node_tree.nodes['Principled BSDF']
        for k in ('Base Color', 'Emission Color'):
            for l in list(s.inputs[k].links): m.node_tree.links.remove(l)
            s.inputs[k].default_value = (*colour, 1)
        s.inputs['Emission Strength'].default_value = strength


def swatch(sw, dark, light, bands=0, rim=None):
    """A named colour for the new pieces: dark at their foot, light at their tip; `bands` darker rings, `rim` a lighter edge."""
    at = (len(swatches) // 8, len(swatches) % 8); swatches[sw] = at; d, l = (rgb(*(int(x[i:i + 2], 16) for i in (0, 2, 4))) for x in (dark, light))
    def fn(u, v):
        c = mix(d, l, ss(0.0, 0.95, v)) * K.blotch(K.SH, K.SW, amt=0.07)
        if bands: c = c * (1 - 0.22 * (np.sin(v * math.pi * 2 * bands) > 0.35))
        if rim: e = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)); r = rgb(*(int(rim[i:i + 2], 16) for i in (0, 2, 4))); c = mix(c, r * np.ones_like(c), 1 - ss(0.07, 0.12, e))
        return c
    paint(at, fn)


def glow(sw, colour, strength=0.8):
    """A named colour that is its own light."""
    m = K.glow(f'{name}_{sw}_glow', colour, strength); parts[sw] = K.Part(f'{name}_Glow_{sw}', m); swatches[sw] = (0, 0)


def part(sw): return parts.get(sw, parts['kit'])


# ---- The body ----
def weights(o): n = {g.index: g.name for g in o.vertex_groups}; return [{n[g.group]: g.weight for g in v.groups if g.weight > 0.001} for v in o.data.vertices]


def bulk(bones, f, only=None):
    """Move what hangs on `bones` ({bone: how much}): f(point, share 0..1) -> point."""
    global _tree
    _tree = None
    for o in mob:
        if only and not any(x in o.name for x in only): continue
        mw = o.matrix_world; mi = mw.inverted()
        for v, w in zip(o.data.vertices, weights(o)):
            t = sum(w.values()) or 1; k = sum(x * bones.get(b, 0) for b, x in w.items()) / t
            if k > 0: v.co = mi @ V(*f(mw @ v.co, k))
        o.data.update()


def swell(bones, about, k):
    """Scale what hangs on `bones` about a point (k one number, or one an axis)."""
    c = V(*about); k = V(k, k, k) if isinstance(k, (int, float)) else V(*k)
    bulk({b: 1 for b in bones} if not isinstance(bones, dict) else bones, lambda p, s: c + V(*((p - c)[i] * (1 + (k[i] - 1) * s) for i in range(3))))


def cut(want, only=None):
    """Take away the faces want(centre) names."""
    global _tree
    _tree = None
    import bmesh
    n = 0
    for o in mob:
        if only and not any(x in o.name for x in only): continue
        bm = bmesh.new(); bm.from_mesh(o.data); mw = o.matrix_world; gone = [f for f in bm.faces if want(mw @ f.calc_center_median())]; n += len(gone)
        bmesh.ops.delete(bm, geom=gone, context='FACES'); bm.to_mesh(o.data); bm.free()
    print(name, 'cut', n, 'faces')


def twin(bones, swings, keep=False):
    """Copy what hangs on `bones` ({bone: how far along, 0..1}) once for each swing(point, along) (another tail, another head)."""
    import bmesh
    for o in list(mob):
        ks = [sum(x * bones.get(b, 0) for b, x in w.items()) / (sum(w.values()) or 1) for w in weights(o)]
        if not any(k > 0 for k in ks): continue
        def prune(ob, side):
            bm = bmesh.new(); bm.from_mesh(ob.data); bm.verts.ensure_lookup_table()
            bmesh.ops.delete(bm, geom=[f for f in bm.faces if not any((ks[v.index] > 0) == side for v in f.verts)], context='FACES'); bm.to_mesh(ob.data); bm.free()
        for i, sw in enumerate(swings):
            n = o.copy(); n.data = o.data.copy(); n.name = f'{o.name}_{i}'; bpy.context.scene.collection.objects.link(n); mw = n.matrix_world; mi = mw.inverted()
            for v, k in zip(n.data.vertices, ks):
                if k > 0: v.co = mi @ V(*sw(mw @ v.co, k))
            prune(n, True); mob.append(n)
        if not keep: prune(o, False)


# ---- Where to set things ----
class Hit:
    def __init__(s, p, n, w): s.p, s.n, s.w = p, n, w


def _grow():
    global _tree
    vs, fs, ws = [], [], []
    for o in mob:
        if 'eyes' in o.name.lower(): continue
        b = len(vs); mw = o.matrix_world; vs += [mw @ v.co for v in o.data.vertices]; ws += weights(o); fs += [[b + i for i in p.vertices] for p in o.data.polygons]
    _tree = (BVHTree.FromPolygons(vs, fs), fs, ws)


def ray(at, way):
    """Where a ray first meets the body: the point, which way the skin faces, and the bones it follows (none: None)."""
    if not _tree: _grow()
    t, fs, ws = _tree; p, n, i, _ = t.ray_cast(V(*at), V(*way).normalized())
    if p is None: return None
    if n.dot(V(*way)) > 0: n = -n
    w = {}
    for v in fs[i]:
        for b, x in ws[v].items(): w[b] = w.get(b, 0) + x
    top = sorted(w.items(), key=lambda x: -x[1])[:3]; t = sum(x for _, x in top) or 1
    return Hit(p, n, {b: x / t for b, x in top})


def top(x, y): return ray((x, y, 50), (0, 0, -1))
def side(s, y, z): return ray((50 * s, y, z), (-s, 0, 0))
def front(x, z): return ray((x, -50, z), (0, 1, 0))
def back(x, z): return ray((x, 50, z), (0, -1, 0))
def round_(c, way, far=50):
    """From outside, back toward `c`: the skin on that side of it."""
    c, way = V(*c), V(*way).normalized(); return ray(c + way * far, -way)
def middle(bone, only=None):
    """The middle of what follows a bone."""
    P = [o.matrix_world @ v.co for o in mob if not only or only in o.name for v, w in zip(o.data.vertices, weights(o)) if w.get(bone, 0) > .6]; return sum(P, V(0, 0, 0)) / max(1, len(P))
def ends(piece):
    """The two ends of a long piece (a weapon): the heavy one first, each facing out along it."""
    o = next(o for o in mob if piece in o.name); ws = weights(o); P = [o.matrix_world @ v.co for v in o.data.vertices]; c = sum(P, V(0, 0, 0)) / len(P)
    a = max(range(len(P)), key=lambda i: (P[i] - c).length); b = max(range(len(P)), key=lambda i: (P[i] - P[a]).length); d = (P[a] - P[b]).normalized()
    wide = lambda e: max(((p - P[a]) - d * (p - P[a]).dot(d)).length for p in P if (p - P[e]).length < (P[a] - P[b]).length * .25)
    hs = [Hit(P[a], d, ws[a]), Hit(P[b], -d, ws[b])]; return hs if wide(a) >= wide(b) else hs[::-1]
def on(bone, p): return Hit(V(*p), V(0, 0, 1), {bone: 1.0} if isinstance(bone, str) else bone)


# ---- What to set ----
def way(h, d, lean):
    """The skin's own way out, leant toward `d`."""
    return (h.n * (1 - lean) + V(*d).normalized() * lean).normalized() if d is not None else h.n


def spike(sw, h, L, r, d=None, lean=0.5, curl=(0, 0, 0), sides=5, squash=(1, 1)):
    """A horn, thorn or fang out of the skin, curling toward `curl`."""
    if not h: return
    w = way(h, d, lean); c = V(*curl) * L; B.horn(part(sw), swatches[sw], [h.p - w * r * 0.7, h.p + w * L * 0.45 + c * 0.2, h.p + w * L + c], r, h.w, sides=sides, squash=squash)


def horn(sw, h, pts, r, sides=8, n=6):
    """A great horn along points given from its root, in `n` lengths, thinning to a point."""
    if not h: return
    P = [h.p + V(*p) for p in pts]; out = []
    for i in range(n + 1):
        t = i / n * (len(P) - 1); k = min(len(P) - 2, int(t)); f = t - k; p0, p1, p2, p3 = P[max(0, k - 1)], P[k], P[k + 1], P[min(len(P) - 1, k + 2)]
        out.append(0.5 * ((2 * p1) + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3))
    vs, fs, uv = [], [], []; a = None; u = lambda k, i: K.swatch_uv(swatches[sw], k / sides, i / n)   # (its rings carried along it without a twist)
    for i, p in enumerate(out):
        d = (out[min(n, i + 1)] - out[max(0, i - 1)]).normalized(); a = d.cross(V(0, 1, 0) if abs(d.y) < .8 else V(1, 0, 0)) if a is None else a - d * a.dot(d); a.normalize(); b = d.cross(a); q = max(r * .04, r * (1 - (i / n) ** 1.6))
        vs += [p + (a * math.cos(2 * math.pi * k / sides) + b * math.sin(2 * math.pi * k / sides)) * q for k in range(sides)]
    for i in range(n):
        for k in range(sides): j = (k + 1) % sides; fs.append((i * sides + k, i * sides + j, (i + 1) * sides + j, (i + 1) * sides + k)); uv.append([u(k, i), u(k + 1, i), u(k + 1, i + 1), u(k, i + 1)])
    part(sw).add(vs, fs, uv, h.w)


def crystal(sw, h, L, r, d=None, lean=0.4, sides=6, tip=0.3):
    """A cut crystal: a prism that swells a little and ends in a point."""
    if not h: return
    w = way(h, d, lean); a = w.cross(V(0.3, 0.9, 0.2)).normalized(); b = w.cross(a); vs, fs, uv = [], [], []; u = lambda i, v: K.swatch_uv(swatches[sw], i / sides, v)
    for t, k in ((-0.15, 0.7), (1 - tip, 1.0)):
        for i in range(sides): q = 2 * math.pi * i / sides; vs.append(h.p + w * L * t + (a * math.cos(q) + b * math.sin(q)) * r * k)
    vs.append(h.p + w * L + a * r * 0.2)
    for i in range(sides):
        j = (i + 1) % sides; fs += [(i, j, sides + j, sides + i), (sides + i, sides + j, 2 * sides)]
        uv += [[u(i, 0), u(i + 1, 0), u(i + 1, 0.7), u(i, 0.7)], [u(i, 0.7), u(i + 1, 0.7), u(i + 0.5, 1)]]
    part(sw).add(vs, fs, uv, h.w)


def cluster(sw, h, L, r, n=5, spread=0.55, seed=1, d=None, lean=0.4, make=crystal):
    """A tall one with shorter ones leaning out round it."""
    if not h: return
    g = np.random.default_rng(seed); w = way(h, d, lean); a = w.cross(V(0.3, 0.9, 0.2)).normalized(); b = w.cross(a); make(sw, Hit(h.p, w, h.w), L, r)
    for i in range(n): q = 2 * math.pi * (i + g.uniform(-0.2, 0.2)) / n; o = a * math.cos(q) + b * math.sin(q); k = g.uniform(0.45, 0.75); make(sw, Hit(h.p + o * r * 1.1 - w * r * 0.3, (w + o * spread).normalized(), h.w), L * k, r * (0.5 + k * 0.4))


def barnacle(sw, hole, h, r):
    """A little ringed cone, open at the top."""
    if not h: return
    w = h.n; a = w.cross(V(0.3, 0.9, 0.2)).normalized(); b = w.cross(a); n = 7; vs, fs, uv = [], [], []
    for z, k in ((-0.2, 1.15), (0.75, 0.62), (0.75, 0.4), (0.35, 0.3)):
        for i in range(n): q = 2 * math.pi * i / n; vs.append(h.p + w * r * z + (a * math.cos(q) + b * math.sin(q)) * r * k)
    for j in range(3):
        for i in range(n): i2 = (i + 1) % n; fs.append((j * n + i, j * n + i2, (j + 1) * n + i2, (j + 1) * n + i)); s = swatches[sw if j < 2 else hole]; uv.append([K.swatch_uv(s, x, y) for x, y in ((i / n, j / 2), ((i + 1) / n, j / 2), ((i + 1) / n, min(1, (j + 1) / 2)), (i / n, min(1, (j + 1) / 2)))])
    fs.append(tuple(3 * n + i for i in range(n))); uv.append([K.swatch_uv(swatches[hole], 0.5, 0.2)] * n); parts['kit'].add(vs, fs, uv, h.w)


def sac(sw, h, r, sink=0.35, squash=1.0):
    """A round thing half sunk in the skin."""
    if h: K.ball(part(sw), swatches[sw], tuple(h.p + h.n * r * (1 - sink)), r if squash == 1 else (r, r, r * squash), h.w, rings=5, sides=8)


def feather(sw, h, d, L, w, across=(1, 0, 0), bend=None, t=0.03):
    """A broad feather, tuft or leaf with some thickness."""
    if h: K.blade_geo(part(sw), swatches[sw], h.p - V(*d).normalized() * L * 0.06, V(*d), V(*across), L, w, t=t, bend=V(*bend) * L if bend else None, bones=h.w, profile=(0.45, 0.85, 1.0, 0.75, 0.0))


def board(sw, h, d, across, L, w, t=0.05, shape=(1.0, 1.0, 1.0, 0.85, 0.4)):
    """A flat piece: a plate, a slab, a blade, `w` its half width along it by `shape`."""
    if h: K.blade_geo(part(sw), swatches[sw], h.p, V(*d), V(*across), L, w, t=t, bend=None, bones=h.w, profile=shape)


def shaft(sw, h, d, L, r, head=None, headL=0.0):
    """A pole stuck in it (a spear, an arrow), broken off or with its butt out."""
    if not h: return
    d = V(*d).normalized(); K.tube(part(sw), swatches[sw], [h.p - d * L * 0.15, h.p + d * L * 0.5, h.p + d * L], [r, r, r], h.w, sides=6)


def ring(sw, a, b, ra, rb, w, sides=12, bulge=0.0):
    """A band round a limb from a to b."""
    B.cuff(part(sw), swatches[sw], a, b, ra, rb, w, sides=sides, bulge=bulge)


def chain(sw, at, w, n=5, r=0.05, way_=(0, 0, -1)):
    """Links hanging from a point."""
    d = V(*way_).normalized(); a = d.cross(V(0.2, 1, 0.1)).normalized(); b = d.cross(a); p = V(*at)
    for i in range(n):
        x = a if i % 2 else b; c = p + d * r * 1.5 * i; pts = [c + d * math.cos(q) * r * 1.1 + x * math.sin(q) * r * 0.7 for q in np.linspace(0, 2 * math.pi, 7)]
        K.tube(part(sw), swatches[sw], pts, [r * 0.27] * 7, w, sides=4, cap_end=False)


def done(out):
    """Build the pieces, save the .blend, the atlases and the GLB (every clip)."""
    os.makedirs(out, exist_ok=True); im = K.save(f'{name}_kit_texture', f'{out}/{name}_kit.png'); im.pack()
    nt = parts['kit'].mat.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; nt.links.new(t.outputs['Color'], nt.nodes['Principled BSDF'].inputs['Base Color'])
    for p in parts.values():
        if p.verts: p.build(smooth='Glow' in p.name).matrix_parent_inverse = rig.matrix_world.inverted()   # (some rigs are drawn a hundred times over)
    bpy.context.view_layer.update(); print('HEIGHT', name, round(height() / tall, 3), 'x its kind, all told (for its row in models.ts)')
    K.export(name, out, name)
