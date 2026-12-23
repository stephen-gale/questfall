# Shared pieces for the bosses dressed on the Redmask's bodies (bossmen.py): curved plates with painted rims (pauldrons,
# collars, bracers, knee guards, coat tails), blades in either hand, horns, and the tidying of what the body wore before.
import bpy, bmesh, math
import numpy as np
from mathutils import Vector, Matrix
import gnollkit as K
from gnollkit import V, rgb, ss, mix, paint, tube, ball, swatch_uv


def rimmed(sw, d, m, rim_d, rim, w=0.12, light=None, sides=True, mark=None):
    """Paint a swatch as a plate: its colour shaded up it, a metal rim round its edge with a dark line inside; `sides`
    False rims only its two ends (a cuff's); `mark` (u, v) -> 0..1 lays the rim's metal on it as a device."""
    def fn(u, v):
        c = mix(d, m, ss(0.0, 0.85, v)) * K.blotch(K.SH, K.SW, amt=0.05)
        if light is not None: c = mix(c, light * np.ones_like(c), np.exp(-((u - 0.4) / 0.13) ** 2) * 0.35)
        e = np.minimum(v, 1 - v) * 1.3
        if sides: e = np.minimum(e, np.minimum(u, 1 - u))
        g = mix(rim_d, rim, 0.45 + 0.55 * ss(0.0, 0.7, v))
        c = mix(c, c * 0.45, 1 - ss(w * 1.1, w * 1.35, e))
        c = mix(c, g, 1 - ss(w * 0.85, w, e))
        return mix(c, g, mark(u, v)) if mark else c
    paint(sw, fn)


def shell(part, sw, fn, nu, nv, th, bones, ur=(0.0, 1.0), vr=(0.0, 1.0)):
    """A thick curved plate: fn(a, b) -> its outer face, a across the swatch and b up it. `bones` one {bone: weight} for
    all, or a function of (a, b)."""
    P = [[V(*fn(i / nu, j / nv)) for j in range(nv + 1)] for i in range(nu + 1)]
    def nrm(i, j):
        n = (P[min(i + 1, nu)][j] - P[max(i - 1, 0)][j]).cross(P[i][min(j + 1, nv)] - P[i][max(j - 1, 0)])
        return n.normalized() if n.length > 1e-9 else V(0, 0, 1)
    verts, ws, idx = [], [], {}
    for lay in (0, 1):
        for i in range(nu + 1):
            for j in range(nv + 1):
                idx[lay, i, j] = len(verts); verts.append(P[i][j] - nrm(i, j) * th * lay)
                ws.append(bones(i / nu, j / nv) if callable(bones) else bones)
    uv = lambda i, j: swatch_uv(sw, ur[0] + (ur[1] - ur[0]) * i / nu, vr[0] + (vr[1] - vr[0]) * j / nv)
    faces, fuv = [], []
    for i in range(nu):
        for j in range(nv):
            q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            faces.append(tuple(idx[(0, *a)] for a in q)); fuv.append([uv(*a) for a in q])
            faces.append(tuple(idx[(1, *a)] for a in reversed(q))); fuv.append([uv(*a) for a in reversed(q)])
    edge = [(i, 0) for i in range(nu)] + [(nu, j) for j in range(nv)] + [(i, nv) for i in range(nu, 0, -1)] + [(0, j) for j in range(nv, 0, -1)]
    for a, b in zip(edge, edge[1:] + edge[:1]):
        faces.append((idx[(0, *b)], idx[(0, *a)], idx[(1, *a)], idx[(1, *b)])); fuv.append([uv(*b), uv(*a), uv(*a), uv(*b)])
    part.add(verts, faces, fuv, ws)


def lame(c, r, tilt, spread, flare=0.0, squash=1.0, arc=108):
    """The outer face of a lame over the left shoulder, as fn(a, b): see pauldron()."""
    R = Matrix.Rotation(math.radians(tilt), 3, 'Y')
    def fn(a, b):
        el = math.radians(84 - spread * (1 - b)); az = math.radians(-arc + 2 * arc * a); out = (1 - b)
        q = V(math.cos(el) * math.cos(az) * 1.12, math.cos(el) * math.sin(az), math.sin(el) * squash) * r
        q += V(0.5 * math.cos(az), 0.35 * math.sin(az), 0.75) * flare * out ** 2.4 * (0.35 + 0.65 * max(0, math.cos(az)))
        return V(*c) + R @ q
    return fn


def pauldron(part, sw, c, r, tilt, spread, bones, flare=0.0, squash=1.0, arc=108, n=(8, 3)):
    """One lame over the left shoulder: a quarter dome about c, tipped outward by `tilt` degrees, its hem `spread` degrees
    down from the crown and turned up by `flare`."""
    shell(part, sw, lame(c, r, tilt, spread, flare, squash, arc), n[0], n[1], 0.028, bones)


def tufts(part, sw, at, n, L, w, bones, t=0.05, jitter=0.25):
    """A fringe of fur: at(k) for k in 0..1 -> (root, which way it hangs, across), every other tuft shorter."""
    for i in range(n):
        q, d, x = at((i + 0.5) / n); K.blade_geo(part, sw, q, V(*d), V(*x), L * (1 - jitter * (i % 2)), w, t=t, bones=bones, profile=(0.9, 1.0, 0.8, 0.45, 0.0))


def cuff(part, sw, a, b, ra, rb, bones, sides=10, bulge=0.0, n=3, up=(0, 0, 1)):
    """A flaring band round a limb from a to b (rims painted at both ends)."""
    a, b = V(*a), V(*b); d = (b - a).normalized(); x = d.cross(V(*up)).normalized(); y = x.cross(d)
    def fn(s, t):
        an = 2 * math.pi * s; r = ra + (rb - ra) * t ** 1.5 + bulge * math.sin(math.pi * t)
        return a.lerp(b, t) + (x * math.cos(an) + y * math.sin(an)) * r
    shell(part, sw, fn, sides, n, 0.022, bones)


def horn(part, sw, pts, r, bones, sides=6, squash=(1, 1)):
    """A curved horn through a few points, thinning to a point."""
    P = [V(*p) for p in pts]; n = 6; out = []
    for i in range(n + 1):
        t = i / n * (len(P) - 1); k = min(len(P) - 2, int(t)); f = t - k
        p0, p1, p2, p3 = P[max(0, k - 1)], P[k], P[k + 1], P[min(len(P) - 1, k + 2)]
        out.append(0.5 * ((2 * p1) + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3))
    # (its rings carried along the curve without a twist, however it turns)
    verts, faces, fuv = [], [], []; a = None
    for i in range(n):
        d = (out[i + 1] - out[max(0, i - 1)]).normalized()
        a = d.cross(V(0, 1, 0) if abs(d.y) < 0.8 else V(1, 0, 0)) if a is None else a - d * a.dot(d)
        a.normalize(); b = d.cross(a); q = r * (1 - (i / n) ** 1.4)
        for k in range(sides):
            t = 2 * math.pi * k / sides; verts.append(out[i] + (a * math.cos(t) * squash[0] + b * math.sin(t) * squash[1]) * q)
    verts.append(out[n])
    for i in range(n):
        for k in range(sides):
            k2 = (k + 1) % sides; u0, u1 = k / sides, (k + 1) / sides
            if i < n - 1: faces.append((i * sides + k, i * sides + k2, (i + 1) * sides + k2, (i + 1) * sides + k)); fuv.append([swatch_uv(sw, u0, i / n), swatch_uv(sw, u1, i / n), swatch_uv(sw, u1, (i + 1) / n), swatch_uv(sw, u0, (i + 1) / n)])
            else: faces.append((i * sides + k, i * sides + k2, n * sides)); fuv.append([swatch_uv(sw, u0, i / n), swatch_uv(sw, u1, i / n), swatch_uv(sw, 0.5, 1)])
    part.add(verts, faces, fuv, bones)


def blade(part, sw, slot, prof, bones, T=0.03):
    """A one-edged blade in a hand slot's frame (+Y along it): `prof` a list of (y, back z, edge z); its edge is the
    swatch's foot (v = 0), its back the top."""
    hl = lambda x, y, z: slot @ V(x, y, z)
    vs, fs, fu = [], [], []
    for y, b, e in prof:
        k = min(1, abs(b - e) / 0.08); f = e + (b - e) * 0.35
        vs += [hl(-T * k, y, b), hl(T * k, y, b), hl(T * 0.75 * k, y, f), hl(0, y, e), hl(-T * 0.75 * k, y, f)]
    vv, m = [1.0, 1.0, 0.35, 0.0, 0.35], len(prof) - 1
    for i in range(m):
        for k in range(5):
            k2 = (k + 1) % 5
            fs.append((i * 5 + k, i * 5 + k2, (i + 1) * 5 + k2, (i + 1) * 5 + k))
            fu.append([swatch_uv(sw, i / m, vv[k]), swatch_uv(sw, i / m, vv[k2]), swatch_uv(sw, (i + 1) / m, vv[k2]), swatch_uv(sw, (i + 1) / m, vv[k])])
    fs += [(4, 3, 2, 1, 0), tuple(m * 5 + k for k in range(5))]; fu += [[swatch_uv(sw, 0.5, 0.8)] * 5] * 2
    part.add(vs, fs, fu, bones)


def swatch_of(ob, p):
    uv = ob.data.uv_layers.active.data
    u = sum(uv[i].uv.x for i in p.loop_indices) / p.loop_total; v = sum(uv[i].uv.y for i in p.loop_indices) / p.loop_total
    return 3 - int(v * 4), int(u * 8)


def drop(ob, pick):
    """Delete the loose pieces of a mesh (a pouch, a book, buttons) that pick(centre, size, swatches) names."""
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table(); mw = ob.matrix_world
    sw = [swatch_of(ob, p) for p in ob.data.polygons]
    # (pieces are joined by where their corners are: the packs' meshes are split along their hard edges)
    key = lambda v: tuple(round(c, 4) for c in v.co); at = {}
    for f in bm.faces:
        for v in f.verts: at.setdefault(key(v), []).append(f.index)
    seen, gone, log = set(), [], []
    for f in bm.faces:
        if f.index in seen: continue
        piece, todo = [], [f.index]; seen.add(f.index)
        while todo:
            i = todo.pop(); piece.append(i)
            for v in bm.faces[i].verts:
                for j in at[key(v)]:
                    if j not in seen: seen.add(j); todo.append(j)
        co = [mw @ v.co for i in piece for v in bm.faces[i].verts]
        lo = V(*(min(c[k] for c in co) for k in range(3))); hi = V(*(max(c[k] for c in co) for k in range(3)))
        s = {sw[i] for i in piece}; go = pick((lo + hi) / 2, hi - lo, s)
        log.append((tuple(round(x, 2) for x in (lo + hi) / 2), tuple(round(x, 2) for x in hi - lo), sorted(s), 'gone' if go else 'kept'))
        if go: gone += [bm.faces[i] for i in piece]
    bmesh.ops.delete(bm, geom=gone, context='FACES'); bm.to_mesh(ob.data); bm.free()
    return log


def reswatch(ob, pick):
    """Move each face onto the swatch pick(centre, normal, swatch) names (or leave it)."""
    uv = ob.data.uv_layers.active.data; mw = ob.matrix_world
    for p in ob.data.polygons:
        r, c = swatch_of(ob, p); to = pick(mw @ p.center, p.normal, (r, c))
        if to:
            for i in p.loop_indices: uv[i].uv.x += (to[1] - c) / 8; uv[i].uv.y -= (to[0] - r) / 4


def cull(ob, pick):
    """Delete the faces pick(centre, swatch) names (what's joined to the body, so drop() can't take it whole)."""
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.faces.ensure_lookup_table(); mw = ob.matrix_world
    gone = [bm.faces[p.index] for p in ob.data.polygons if pick(mw @ p.center, swatch_of(ob, p))]
    bmesh.ops.delete(bm, geom=gone, context='FACES'); bm.to_mesh(ob.data); bm.free(); return len(gone)


def swell(ob, pick, about, k):
    """Scale the corners of the faces pick(centre, swatch) names about a point (a scalp drawn in, a nose made smaller)."""
    mw = ob.matrix_world; mi = mw.inverted(); C = V(*about); k = V(k, k, k) if isinstance(k, (int, float)) else V(*k)
    key = lambda c: tuple(round(x, 4) for x in c); me = ob.data
    at = {key(me.vertices[i].co) for p in me.polygons if pick(mw @ p.center, swatch_of(ob, p)) for i in p.vertices}
    for v in me.vertices:
        if key(v.co) in at: d = (mw @ v.co) - C; v.co = mi @ (C + V(d.x * k.x, d.y * k.y, d.z * k.z))
    me.update(); return len(at)
