# The mounts of Outland, Northrend and after, and the old world's that no shop's six kinds cover (Steve 2026-12-28: "Now
# build the missing wow mounts"): mostly beasts that are mobs of ours already, in the saddle and armour each has in WoW. Used by mounts.py, which
# opens the body, lends its tools (`shell`, `strap`, `saddle`, `gem`, `spike`...) and finishes the model; here are each beast's
# measures and what it wears. A set only some of a kind have is a part by its own name (`tset('grand')`), shown by a mount's
# `sets` (src/ui/mounts.ts). The census and a verdict on each: mobs/mount_*/reference-brief.md, questfall-models.
import bpy, bmesh, math, random
import numpy as np
from mathutils import Matrix, Quaternion
from mountkit import *
from farbodies import leaf
CLOTH, TRIM, LEATHER, METAL, DARK, GEM, FLEECE, SPARE = range(8)
LOOSE = {'': ('Tail', 'tail', 'wing', 'tip', 'finger'), 'dragonhawk': ('wing', 'tip')}   # (what a cloth is never laid over)

# U: its scale. axis: a line inside its back; seat, cloth: how far along that they lie; head: the head's middle, its way, its size.
MEASURES = dict(
    elekk=dict(U=1.2, axis=((0, -1.0, 3.3), (0, 2.2, 3.0)), seat=(0.3, 0.62), cloth=(0.24, 0.74), girth=0.4, neck=((0, -1.4, 3.4), (0, -2.6, 3.7)), chest=((0, -1.2, 3.2), (0, -1.2, 2.2)), rump=(0.7, 1.0), head=((0, -2.8, 3.9), (0, -0.75, -0.66), 1.3)),
    talbuk=dict(U=0.85, axis=((0, -0.7, 2.4), (0, 1.35, 2.5)), seat=(0.16, 0.56), cloth=(0.12, 0.68), girth=0.3, neck=((0, -0.9, 2.6), (0, -1.8, 3.4)), chest=((0, -0.7, 2.7), (0, -0.7, 2.0)), rump=(0.7, 1.0), head=((0, -1.95, 3.78), (0, -0.62, -0.78), 0.8)),
    mammoth=dict(U=1.25, axis=((0, -0.9, 3.4), (0, 2.1, 2.9)), seat=(0.3, 0.6), cloth=(0.2, 0.74), girth=0.4, neck=((0, -1.4, 3.6), (0, -2.4, 4.1)), chest=((0, -1.2, 3.2), (0, -1.2, 2.2)), rump=(0.7, 1.0), head=((0, -2.75, 4.5), (0, -0.75, -0.66), 1.3)),
    bear=dict(U=0.8, axis=((0, -1.0, 1.55), (0, 1.0, 1.45)), seat=(0.42, 0.74), cloth=(0.36, 0.84), girth=0.55, neck=((0, -0.7, 1.7), (0, -1.75, 1.6)), chest=((0, -0.9, 1.7), (0, -0.9, 1.0)), rump=(0.7, 1.0), head=((0, -1.85, 1.6), (0, -0.93, -0.36), 0.62)),
    zhevra=dict(U=1.0, axis=((0, -0.8, 2.65), (0, 1.5, 2.8)), seat=(0.16, 0.56), cloth=(0.12, 0.7), girth=0.2, neck=((0, -1.0, 3.0), (0, -2.0, 4.0)), chest=((0, -0.9, 3.0), (0, -0.9, 2.2)), rump=(0.7, 1.0), head=((0, -2.55, 4.1), (0, -0.78, -0.62), 1.0)),
    rhino=dict(U=1.25, axis=((0, -1.2, 3.2), (0, 2.0, 2.9)), seat=(0.36, 0.66), cloth=(0.32, 0.72), girth=0.5, neck=((0, -1.4, 3.4), (0, -2.6, 3.0)), chest=((0, -1.2, 3.2), (0, -1.2, 2.2)), rump=(0.7, 1.0), head=((0, -3.3, 2.0), (0, -0.9, -0.4), 1.4)),
    # the fliers, as mountstance.py sets them down
    gryphon=dict(U=0.62, axis=((0, -0.5, 1.1), (0, 0.75, 1.05)), seat=(0.38, 0.72), cloth=(0.32, 0.82), girth=0.5, neck=((0, -0.45, 1.35), (0, -0.75, 1.9)), chest=((0, -0.5, 1.2), (0, -0.5, 0.8)), rump=(0.7, 1.0), head=((0, -0.92, 1.98), (0, -0.95, -0.25), 0.45), run='Run'),
    wyvern=dict(U=0.62, axis=((0, -0.5, 1.1), (0, 0.75, 1.05)), seat=(0.38, 0.72), cloth=(0.32, 0.82), girth=0.5, neck=((0, -0.45, 1.35), (0, -0.75, 1.8)), chest=((0, -0.5, 1.2), (0, -0.5, 0.8)), rump=(0.7, 1.0), head=((0, -1.0, 1.75), (0, -0.95, -0.25), 0.5), run='Run'),
    hippogryph=dict(U=0.62, axis=((0, -0.4, 1.25), (0, 0.75, 1.25)), seat=(0.32, 0.68), cloth=(0.26, 0.8), girth=0.45, neck=((0, -0.5, 1.4), (0, -0.85, 2.05)), chest=((0, -0.5, 1.3), (0, -0.5, 0.9)), rump=(0.7, 1.0), head=((0, -1.02, 2.16), (0, -0.95, -0.25), 0.45), run='Run'),
    drake=dict(U=0.72, axis=((0, -0.75, 1.36), (0, 0.6, 1.26)), seat=(0.4, 0.78), cloth=(0.32, 0.9), girth=0.6, neck=((0, -0.9, 1.5), (0, -2.0, 2.0)), chest=((0, -0.76, 1.4), (0, -0.76, 1.0)), rump=(0.8, 1.0), head=((0, -2.35, 1.98), (0, -0.96, -0.22), 0.6), run='Run'),
    protodrake=dict(U=0.8, axis=((0, -0.6, 1.35), (0, 0.9, 1.1)), seat=(0.32, 0.68), cloth=(0.26, 0.76), girth=0.5, neck=((0, -0.6, 1.4), (0, -1.6, 1.75)), chest=((0, -0.6, 1.4), (0, -0.6, 1.0)), rump=(0.7, 1.0), head=((0, -2.0, 1.75), (0, -0.96, -0.2), 0.8), run='Run'),
    frostwyrm=dict(U=0.72, axis=((0, -0.45, 1.05), (0, 0.8, 0.98)), seat=(0.3, 0.7), cloth=(0.24, 0.8), girth=0.5, neck=((0, -0.6, 1.2), (0, -1.35, 2.1)), chest=((0, -0.5, 1.1), (0, -0.5, 0.8)), rump=(0.7, 1.0), head=((0, -1.8, 2.3), (0, -0.96, -0.2), 0.6), run='Run'),
    netherray=dict(U=0.72, axis=((0, -0.7, 1.5), (0, 0.8, 1.45)), seat=(0.22, 0.56), cloth=(0.16, 0.66), girth=0.4, neck=((0, -0.7, 1.4), (0, -1.1, 1.4)), chest=((0, -0.6, 1.4), (0, -0.6, 1.1)), rump=(0.7, 1.0), head=((0, -1.2, 1.35), (0, -0.96, -0.2), 0.5), run='Run'),
    dragonhawk=dict(U=0.42, axis=((0, -0.35, 0.98), (0, 0.6, 0.77)), seat=(0.28, 0.72), cloth=(0.22, 0.82), girth=0.5, neck=((0, -0.35, 1.0), (0, -0.6, 1.2)), chest=((0, -0.3, 1.0), (0, -0.3, 0.8)), rump=(0.8, 1.0), head=((0, -0.75, 1.22), (0, -0.96, -0.2), 0.3), run='Run'),
    alar=dict(U=0.72, axis=((0, -0.4, 1.85), (0, 0.8, 1.7)), seat=(0.34, 0.7), cloth=(0.28, 0.8), girth=0.5, neck=((0, -0.4, 1.9), (0, -0.7, 2.1)), chest=((0, -0.4, 1.9), (0, -0.4, 1.6)), rump=(0.8, 1.0), head=((0, -0.85, 2.2), (0, -0.96, -0.2), 0.4), run='Run'),
    scourgegryphon=dict(U=0.62, axis=((0, -0.5, 1.1), (0, 0.75, 1.05)), seat=(0.38, 0.72), cloth=(0.32, 0.82), girth=0.5, neck=((0, -0.45, 1.35), (0, -0.75, 1.9)), chest=((0, -0.5, 1.2), (0, -0.5, 0.8)), rump=(0.7, 1.0), head=((0, -0.92, 1.98), (0, -0.95, -0.25), 0.45), run='Run'),
    hawkstrider=dict(U=0.42, axis=((0, -0.72, 1.16), (0, 0.1, 1.14)), seat=(0.3, 0.72), cloth=(0.24, 0.8), girth=0.5, neck=((0, -0.76, 1.36), (0, -0.88, 1.85)), chest=((0, -0.6, 1.2), (0, -0.6, 0.95)), rump=(0.8, 1.0), head=((0, -1.0, 1.98), (0, -0.98, -0.15), 0.3), run='Run'),
    rooster=dict(U=0.45, axis=((0, -0.72, 1.16), (0, 0.1, 1.16)), seat=(0.42, 0.8), cloth=(0.36, 0.86), girth=0.6, neck=((0, -0.7, 1.4), (0, -0.88, 1.85)), chest=((0, -0.6, 1.2), (0, -0.6, 0.95)), rump=(0.8, 1.0), head=((0, -1.0, 1.98), (0, -0.98, -0.15), 0.3), run='Run'),
    ravenlord=dict(U=0.42, axis=((0, -0.62, 1.16), (0, 0.15, 1.08)), seat=(0.36, 0.78), cloth=(0.3, 0.84), girth=0.55, neck=((0, -0.8, 1.32), (0, -1.12, 1.5)), chest=((0, -0.6, 1.2), (0, -0.6, 0.95)), rump=(0.8, 1.0), head=((0, -1.32, 1.5), (0, -0.98, -0.15), 0.3), run='Run'),
    turtle=dict(U=0.9, axis=((0, -1.0, 1.4), (0, 1.3, 1.3)), seat=(0.36, 0.64), cloth=(0.3, 0.7), girth=0.5, neck=((0, -1.4, 1.5), (0, -1.9, 1.4)), chest=((0, -1.0, 1.4), (0, -1.0, 1.0)), rump=(0.7, 1.0), head=((0, -2.2, 1.3), (0, -0.96, -0.2), 0.8)),
    warbear=dict(U=0.85, axis=((0, -1.0, 1.75), (0, 1.0, 1.6)), seat=(0.5, 0.74), cloth=(0.46, 0.86), girth=0.6, neck=((0, -0.9, 1.8), (0, -1.75, 1.6)), chest=((0, -0.9, 1.7), (0, -0.9, 1.2)), rump=(0.8, 1.0), head=((0, -2.2, 1.5), (0, -0.93, -0.36), 0.7)),
)
MEASURES['netherdrake'] = MEASURES['drake']
for k in ('dreadhorse', 'invincible', 'celestial'): MEASURES[k] = dict(U=1.0, axis=((0, -0.95, 2.62), (0, 1.5, 2.72)), seat=(0.12, 0.5), cloth=(0.05, 0.6), girth=0.13, neck=((0, -1.25, 2.9), (0, -2.15, 4.0)), chest=((0, -0.95, 3.0), (0, -0.95, 2.05)), rump=(0.6, 1.12))   # (on the horse)


def head(form):
    if 'head' not in MEASURES[form]: return None
    c, f, s = MEASURES[form]['head']; f = V(f).normalized(); u = X.cross(f); return V(c), f, u if u.z > 0 else -u, s

def body(form, rig, coat):
    """The body to be dressed: what a wild one has and a mount hasn't, taken off."""
    # (turtle: a snapping turtle's spikes are no sea turtle's)
    drop = {'turtle': ('spikes',)}.get(form, ())
    for o in [o for o in coat if any(d in o.name for d in drop)]: coat.remove(o); bpy.data.objects.remove(o)
    if form == 'turtle': turtle_head(coat)
    if form == 'dragonhawk': hawk_face(coat[0])
    return coat


def pieces(me):
    """A mesh's loose pieces, as lists of its vertices."""
    kin = [[] for _ in me.vertices]; seen, out = set(), []
    for e in me.edges: a, b = e.vertices; kin[a].append(b); kin[b].append(a)
    for i in range(len(kin)):
        if i in seen: continue
        seen.add(i); todo, own = [i], []
        while todo:
            j = todo.pop(); own.append(j); fresh = [k for k in kin[j] if k not in seen]; seen.update(fresh); todo += fresh
        out.append(own)
    return out
def turtle_head(coat):
    """A sea turtle's head in the snapjaw's place: smooth and round, a short beak hooked over a shut mouth, great eyes at its sides.
    The skin is the snapjaw's own, drawn in or out from the head's middle to the new shape, so it keeps its paint."""
    by = {o.name: o for o in coat}; c = V((0, -1.72, 1.3))
    lumps = [((0, -1.78, 1.34), (0.5, 0.5, 0.45)), ((0, -2.12, 1.22), (0.33, 0.36, 0.31)), ((0, -2.4, 1.1), (0.15, 0.2, 0.2)), ((0, -1.95, 1.08), (0.36, 0.42, 0.22)), ((0.25, -2.0, 1.52), (0.19, 0.27, 0.12)), ((-0.25, -2.0, 1.52), (0.19, 0.27, 0.12))]
    def inside(p):   # (smoothly joined: over 0 within)
        return math.log(sum(math.exp(7 * (1 - math.sqrt(sum(((p[k] - m[k]) / r[k]) ** 2 for k in range(3))))) for m, r in lumps)) / 7
    def out(d):
        lo, hi = 0.0, 1.6
        for _ in range(22): mid = (lo + hi) / 2; lo, hi = (mid, hi) if inside(c + d * mid) > 0 else (lo, mid)
        return c + d * lo
    skin_ = by['turtle_body']; M = skin_.matrix_world; back = M.inverted()
    for v in skin_.data.vertices:
        p = M @ v.co
        if p.z > 1.6 and abs(p.x) < 0.8: k = sm((-0.7 - p.y) / 0.3); p.z = p.z * (1 - k) + (1.6 + (p.z - 1.6) * 0.28) * k; v.co = back @ p   # (the snapjaw's hump of a neck, let down under the shell)
        w = sm((-1.42 - p.y) / 0.28) * sm((p.z - 0.5) / 0.3)
        if w > 0 and abs(p.x) < 0.75: v.co = back @ p.lerp(out((p - c).normalized()), w)
    bm = bmesh.new(); bm.from_mesh(skin_.data); near = [e for e in bm.edges if all((M @ v.co).y < -1.5 and abs((M @ v.co).x) < 0.6 and (M @ v.co).z > 0.75 for v in e.verts)]
    bmesh.ops.subdivide_edges(bm, edges=near, cuts=1, use_grid_fill=True); bm.verts.ensure_lookup_table()
    for v in bm.verts:
        p = M @ v.co
        if p.y < -1.72 and abs(p.x) < 0.7 and p.z > 0.6: v.co = back @ out((p - c).normalized())
    bm.to_mesh(skin_.data); bm.free(); skin_.data.update()
    # The snapjaw's own jaw and tusks off; of its mouth a thin red line is left, round under the beak.
    for n in ('turtle_jaw',): coat.remove(by[n]); bpy.data.objects.remove(by[n])
    lip = by['turtle_mouth']; ML = lip.matrix_world; own = lip.data; bm = bmesh.new(); bm.from_mesh(own); uv = bm.loops.layers.uv.active; bm.faces.ensure_lookup_table()
    red = bm.faces[len(bm.faces) // 2].loops[0][uv].uv.copy(); dl = bm.verts.layers.deform.verify(); g = lip.vertex_groups['Head'].index; bmesh.ops.delete(bm, geom=bm.verts[:], context='VERTS'); rows = []
    for i in range(17):
        a = -1.22 + 2.44 * i / 16; thick = 0.035 * math.cos(a * 1.2) + 0.004; row = []
        for u in (-1, 0, 1):
            d = V((math.sin(a) * 0.72, -math.cos(a) - 0.1, -0.34 + 0.05 * abs(math.sin(a)) + thick * u * 0.8)).normalized(); v = bm.verts.new(ML.inverted() @ (out(d) + d * 0.012)); v[dl][g] = 1.0; row.append(v)
        rows.append(row)
    for r0, r1 in zip(rows, rows[1:]):
        for k in (0, 1):
            f = bm.faces.new((r0[k], r1[k], r1[k + 1], r0[k + 1])); f.smooth = True
            for l in f.loops: l[uv].uv = red
    bm.normal_update()
    if sum((f.calc_center_median() - ML.inverted() @ c).dot(f.normal) for f in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    bm.to_mesh(own); bm.free()
    bits = by['turtle_bits']; MB = bits.matrix_world; me = bits.data; eyes = {}
    for own in pieces(me):
        m = sum((MB @ me.vertices[i].co for i in own), V((0, 0, 0))) / len(own); r = max((MB @ me.vertices[i].co - m).length for i in own)
        if r < 0.11 and m.z > 1.45: eyes.setdefault(m.x > 0, []).append((r, own, m))
    keep = set()
    for left, balls in eyes.items():
        balls.sort(key=lambda b: -b[0]); r0, _, m0 = balls[0]; s = 1 if left else -1; d = V((0.8 * s, -0.62, 0.2)).normalized(); at = out(d) - d * 0.12; turn = (balls[1][2] - m0).normalized().rotation_difference(V((0.88 * s, -0.46, 0.06)))
        for r, own, m in balls:
            grow = 2.3
            for i in own: q = MB @ me.vertices[i].co; me.vertices[i].co = MB.inverted() @ (at + turn @ ((m - m0) * 2.3 + (q - m) * grow)); keep.add(i)
    bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.index not in keep], context='VERTS'); bm.to_mesh(me); bm.free()
def hawk_face(o):
    """A dragonhawk's beak finer than the wild one's, and the feelers under it, each cut from one of its crest's plumes."""
    me = o.data; M = o.matrix_world; back = M.inverted(); g = {x.index: x.name for x in o.vertex_groups}; plume = None; root = V((0, -0.9, 1.16))
    for own in pieces(me):
        P = [M @ me.vertices[i].co for i in own]; lo = [min(p[k] for p in P) for k in range(3)]; hi = [max(p[k] for p in P) for k in range(3)]
        if len(own) < 60 and lo[1] < -1.0 and hi[1] < -0.8:
            for i, p in zip(own, P): q = p - root; me.vertices[i].co = back @ (root + V((q.x * 0.72, q.y * (0.66 if q.y < 0 else 1), q.z * 0.74)))
        if len(own) == 44 and lo[0] > 0.05 and hi[2] < 1.3 and lo[1] > -0.65: plume = set(own)
    bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); base = min((M @ bm.verts[i].co for i in plume), key=lambda p: p.y).copy(); tip = max((M @ bm.verts[i].co for i in plume), key=lambda p: (p - base).length).copy(); way = (tip - base).normalized()
    faces = [f for f in bm.faces if all(v.index in plume for v in f.verts)]
    for x, y, z, d, ln in ((0.045, -0.93, 1.1, (0.1, -0.35, -1), 0.9), (-0.045, -0.93, 1.1, (-0.1, -0.35, -1), 0.9), (0.075, -0.84, 1.08, (0.28, -0.05, -1), 0.72), (-0.075, -0.84, 1.08, (-0.28, -0.05, -1), 0.72)):
        dup = bmesh.ops.duplicate(bm, geom=faces + list({e for f in faces for e in f.edges}) + list({v for f in faces for v in f.verts}))['geom']; q = way.rotation_difference(V(d).normalized())
        for v in (v for v in dup if isinstance(v, bmesh.types.BMVert)): v.co = back @ (V((x, y, z)) + q @ (((M @ v.co) - base) * 0.62 * ln))
    bm.to_mesh(me); bm.free(); me.update()

# How a mount carries itself beside the mob it's made of: degrees a bone is pitched forward (its nose down) all through its clips.
LEAN = {'wyvern': {'neck_0': 24, 'neck_1': 18, 'neck_2': 10, 'head': -40, 'tail_0': -30, 'tail_1': -30, 'tail_2': -10},
        'dragonhawk': {'hips': -10, 'neck': -22, 'head': 26, 'tail_0': -16, 'tail_1': -10, 'tail_2': 6}}
def lean(form, rig):
    for name, deg in LEAN.get(form, {}).items():
        b = rig.data.bones[name]; q = Quaternion(b.matrix_local.to_3x3().inverted() @ X, math.radians(deg)); path_ = f'pose.bones["{name}"].rotation_quaternion'
        for a in bpy.data.actions:
            bag = a.layers[0].strips[0].channelbags[0]; fcs = [bag.fcurves.find(path_, index=i) for i in range(4)]
            if not all(fcs):
                for i in range(4): fc = fcs[i] or bag.fcurves.new(path_, index=i); fcs[i] = fc; fc.keyframe_points.insert(a.frame_range[0], q[i]) if not len(fc.keyframe_points) else None
                continue
            for k in range(min(len(fc.keyframe_points) for fc in fcs)):
                r = q @ Quaternion([fc.keyframe_points[k].co[1] for fc in fcs])
                for i, fc in enumerate(fcs): fc.keyframe_points[k].co[1] = r[i]
            for fc in fcs: fc.update()


def dress(form, g):
    globals().update({k: v for k, v in g.items() if not k.startswith('__') and k not in ('body', 'dress', 'head', 'MEASURES')}); globals()[f'dress_{form}']()


# ---- Tools of its own ----
def tail_of(q, k): return q[min(k, len(q) - 1)]
def sleeve(part, pick, a, b, pid, w, grow=0.05, n=5, sides=14, rim=None, taper=None, thick=0.18):
    """A cuff round a limb, a tusk or a horn, measured off whatever skin `pick` says is its own, from a to b."""
    a, b = V(a), V(b); ax = (b - a); L = ax.length; ax.normalize(); own = [v for v in skin.v if pick(v)]; C_, R_ = [], []
    for i in range(n):
        q = L * i / (n - 1); sl = [v for v in own if abs((v - a).dot(ax) - q) < max(L / n, 0.06) * 0.9]
        if len(sl) < 3: sl = sorted(own, key=lambda v: abs((v - a).dot(ax) - q))[:8]
        c = V([(min(v[k] for v in sl) + max(v[k] for v in sl)) / 2 for k in range(3)]); c += ax * (q - (c - a).dot(ax)); rr = sorted((v - c - ax * (v - c).dot(ax)).length for v in sl); C_.append(c); R_.append(rr[int(len(rr) * 0.85)] + grow * (taper(i / (n - 1)) if taper else 1))
    path(part, C_, R_, X if abs(ax.x) < 0.8 else Y, pid, w, sides=sides, g0=0.75, g1=0.45, cap=True)
    if rim is not None:
        for c, r_, d in ((C_[0], R_[0], ax), (C_[-1], R_[-1], -ax)): K.lathe(part, c, d, [(-0.02, r_ * 0.8), (-0.02, r_ * 1.12), (thick * L, r_ * 1.1), (thick * L, r_ * 0.9)], rim, w, sides=sides, g=lambda j, k: (0.3, 0.8, 0.95, 0.4)[j])
    return C_, R_
def chevron(part, sk, p0, p1, A, up, dip, pid, rim, off, rise=0.0, n=5, m=18, rw=0.07, thick=0.05, flip=1, far=3.0):
    """A band laid across a head, its middle drawn down into a V: dip, how far (a share of the axis)."""
    p0, p1 = V(p0), V(p1); at = round_(p0, p1, A, up=up); f = lambda s, t: at(s + flip * dip * (1 - abs(2 * t - 1)), t)
    shell(part, sk, f, n, m, lambda s, t: off + rise * s, thick, pid, g=lambda s, t: 0.75 - 0.35 * abs(2 * t - 1), rim=rim, rw=rw, far=far)
def mask(part, rows, stripes, w=None, vee=0.35, n=18, m=4, thick=0.07, pw=2.0, hang=None):
    """A mask free of the face under it: rows of (t, z, y, half its width, how far its edges sweep back), laid in stripes of
    (from, to, colour, how proud), each drawn down in a V."""
    def at(t):
        t = clamp(t, 0, 1); k = next((i for i in range(len(rows) - 1) if t <= rows[i + 1][0]), len(rows) - 2); a, b = rows[k], rows[k + 1]; q = (t - a[0]) / (b[0] - a[0]); p0, p3 = rows[max(k - 1, 0)], rows[min(k + 2, len(rows) - 1)]
        return [0.5 * (2 * a[i] + (b[i] - p0[i]) * q + (2 * p0[i] - 5 * a[i] + 4 * b[i] - p3[i]) * q * q + (3 * a[i] - p0[i] - 3 * b[i] + p3[i]) * q ** 3) for i in (1, 2, 3, 4)]
    w = w or HW
    def P(t, u, h): z, y, wd, bk = at(t); wd = max(wd, 0.02); return V((wd * u + h * u * 0.5, y + bk * abs(u) ** pw - h, z + vee * abs(u) + (hang(t, abs(u)) if hang else 0)))
    for t0, t1, pid, h in stripes:
        vs, gs, fs = [], [], []; M = n + 1
        for f_ in (0, 1):
            for i in range(m + 1):
                for j in range(M): u = 2 * j / n - 1; q = i / m; vs.append(P(t0 + (t1 - t0) * q, u, h + (0 if f_ else thick * math.sin(math.pi * (0.12 + 0.76 * q)) ))); gs.append(0.12 if f_ else 0.85 - 0.45 * abs(u) ** 1.5 - 0.15 * q)
        N = (m + 1) * M; q = [(i * M + j, i * M + j + 1, (i + 1) * M + j + 1, (i + 1) * M + j) for i in range(m) for j in range(n)]; ring = list(range(M)) + [i * M + n for i in range(1, m + 1)] + [m * M + j for j in range(n - 1, -1, -1)] + [i * M for i in range(m - 1, 0, -1)]
        fs = q + [tuple(N + k for k in f[::-1]) for f in q] + [(b, a, a + N, b + N) for a, b in zip(ring, ring[1:] + ring[:1])]
        part.add(vs, [f[::-1] for f in fs], pid, gs, w)
def drape(part, sa, sb, side_, a0, a1, foot, pid=CLOTH, rim=TRIM, off=0.08, n=8, m=9, flare=0.0, cut=0.0, thick=0.04, bone_=None, drop=0.0):
    """A cloth over one flank: on the back from a0 to a1 degrees, then hanging straight to `foot` (a height, or f(q))."""
    grid = {}; w = {}
    for i in range(n + 1):
        q = i / n; s = sa + (sb - sa) * q; h0 = [on(s, (a0 + (a1 - a0) * k / 3) * side_) for k in range(4)]; last = h0[-1]; fz = (foot(q) if callable(foot) else foot) + cut * abs(math.sin(math.pi * 3 * q))
        for j in range(m + 1):
            if j <= 3: p = h0[j][0] + h0[j][1] * off; ww = h0[j][2]
            else: t = (j - 3) / (m - 3); p = last[0] + last[1] * off; p = V((p.x + side_ * flare * t, p.y + drop * t, p.z + (fz - p.z) * t)); ww = last[2]
            grid[i, j] = p; w[i, j] = [(bone_, 1.0)] if bone_ else ww
    vs, gs, ws, pids, fs = [], [], [], [], []; M = m + 1
    for face in (0, 1):
        for i in range(n + 1):
            for j in range(M): a = grid[min(i + 1, n), j] - grid[max(i - 1, 0), j]; b = grid[i, min(j + 1, m)] - grid[i, max(j - 1, 0)]; nn = a.cross(b).normalized(); nn = nn if nn.x * side_ + nn.z * 0.3 > 0 else -nn; vs.append(grid[i, j] - nn * thick * face); gs.append(0.15 if face else 0.7 - 0.25 * j / m + 0.12 * math.sin(i * 1.9)); ws.append(w[i, j]); pids.append(rim if rim is not None and (i in (0, n) or j == m) else pid)
    N = (n + 1) * M; q = [(i * M + j, i * M + j + 1, (i + 1) * M + j + 1, (i + 1) * M + j) for i in range(n) for j in range(m)]; fs = q + [tuple(N + k for k in f[::-1]) for f in q]
    ring = [i * M for i in range(n + 1)] + [n * M + j for j in range(1, M)] + [i * M + m for i in range(n - 1, -1, -1)] + [j for j in range(m - 1, 0, -1)]; fs += [(a, b, b + N, a + N) for a, b in zip(ring, ring[1:] + ring[:1])]
    if side_ < 0: fs = [f[::-1] for f in fs]
    part.add(vs, fs, pids, gs, ws)
def plate_on(part, c, nn, down, ln, wd, w, pid=METAL, rim=TRIM, belly=0.08, thick=0.05, outline=None, n=16, rings=((1.0, -1, 0.15, 1), (1.04, 0, 0.6, 1), (0.98, 1, 0.95, 1), (0.84, 0.9, 0.55, 1), (0.8, 1.2, 0.5, 0), (0.45, 2.0, 0.7, 0))):
    """A plate set on the skin at c facing nn: its outline from f(angle) (0 is down), bevelled and rimmed, swelling to its middle."""
    nn = V(nn).normalized(); down = V(down); down = (down - nn * down.dot(nn)).normalized(); sd = nn.cross(down).normalized(); vs, gs, pids, fs = [], [], [], []; o = outline or (lambda a: (1.0, 1.0))
    def pt(a, k, h): x, y = o(a); return c + (down * (math.cos(a) * ln * y) + sd * (math.sin(a) * wd * x)) * k + nn * h
    for k, h, g_, r_ in rings: vs += [pt(TAU * i / n, k, h * thick + belly * (1 - k * k)) for i in range(n)]; gs += [g_] * n; pids += [rim if r_ else pid] * n
    m = len(rings); vs.append(c + nn * (belly + thick * 2.2)); gs.append(0.9); pids.append(pid)
    fs = [(r * n + i, r * n + (i + 1) % n, (r + 1) * n + (i + 1) % n, (r + 1) * n + i) for r in range(m - 1) for i in range(n)] + [((m - 1) * n + i, (m - 1) * n + (i + 1) % n, m * n) for i in range(n)]
    part.add(vs, fs if sd.cross(down).dot(nn) < 0 else [f[::-1] for f in fs], pids, gs, w); return nn, down, sd
def box(part, c, u, v, n, hu, hv, hn, pid, w, bev=0.86, g=(0.2, 0.8, 0.6)):
    """A block, its upper edges bevelled."""
    vs = [c + u * hu * a * k + v * hv * b * k + n * z for z, k in ((-hn, 1.0), (hn * 0.6, 1.0), (hn, bev)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    fs = [(r * 4 + i, r * 4 + (i + 1) % 4, r * 4 + 4 + (i + 1) % 4, r * 4 + 4 + i) for r in (0, 1) for i in range(4)] + [(8, 9, 10, 11), (3, 2, 1, 0)]
    part.add(vs, fs if u.cross(v).dot(n) > 0 else [f[::-1] for f in fs], pid, [g[0]] * 4 + [g[1]] * 4 + [g[2]] * 4, w)
def tube(part, a, b, r, pid, w, r2=None, sides=10, g0=0.6, g1=0.6, cap=True): path(part, [V(a), V(a).lerp(V(b), 0.5), V(b)], [r, (r + (r if r2 is None else r2)) / 2, r if r2 is None else r2], X if abs((V(b) - V(a)).normalized().x) < 0.8 else Y, pid, w, sides=sides, g0=g0, g1=g1, cap=cap)
def scoop(part, s, wide, high, lean=0.5, pid=LEATHER, rim=TRIM, thick=0.05, n=9, m=5, fwd=False):
    """A saddle's tall back: a curved leaf standing up off the back at s, leaning."""
    h = on(s, 0); w = h[2]; dirn = Y * (-1 if fwd else 1); vs, gs, pids = [], [], []
    for face in (0, 1):
        for i in range(m + 1):
            t = i / m
            for j in range(n + 1):
                v = 2 * j / n - 1; ww = wide * (0.8 + 0.3 * math.sin(math.pi * min(1, t * 0.8 + 0.1))) * (1 - 0.25 * t ** 3); side_h = on(s, 48 * v); base = side_h[0] if i == 0 else None
                p = h[0] + X * v * ww + UPB * (high * t * (1 - 0.35 * v * v) - 0.18 * wide * v * v * (1 - t)) + dirn * (lean * high * t * t - 0.35 * wide * v * v) - dirn * thick * face; p = p if base is None else base + UPB * 0.02 - dirn * thick * face
                vs.append(p); gs.append(0.35 + 0.4 * t if not face else 0.55); pids.append(rim if rim is not None and (i == m or j in (0, n)) else pid)
    M = n + 1; N = (m + 1) * M; q = [(i * M + j, i * M + j + 1, (i + 1) * M + j + 1, (i + 1) * M + j) for i in range(m) for j in range(n)]
    ring = [j for j in range(M)] + [i * M + n for i in range(1, m + 1)] + [m * M + j for j in range(n - 1, -1, -1)] + [i * M for i in range(m - 1, 0, -1)]
    fs = q + [tuple(N + k for k in f[::-1]) for f in q] + [(a, b, b + N, a + N) for a, b in zip(ring, ring[1:] + ring[:1])]
    part.add(vs, fs if (not fwd) else [f[::-1] for f in fs], pids, gs, w)
def belt(part, s, wide=0.13, pid=LEATHER, off=0.03, rim=None): shell(part, skin, back(s, s + wide * U / ALEN, 180), 2, 28, U * off + 0.03, U * 0.05, pid, g=0.6, closed=True, rim=rim, rw=U * 0.03)
top_at = lambda sk, y, x=0.0: sk.cast(V((x, y, 40)), -Z, 80)


# ---- Outland's ----
def dress_elekk():
    # The draenei's: a red leather seat with a great curved back, on a little cloth. The great ones': a mask of folded cloth and metal
    # down to the trunk, banded in chevrons, a high collar behind it, a bib before the trunk, cuffs on every tusk and horn and caps on their
    # points, long bordered cloths at the flanks, a plate and a dome at each knee.
    for part in (plain, epic): saddle(part, 0.6, LEATHER, TRIM); scoop(part, s1 - 0.03, 0.62, 0.85, 0.55, LEATHER, TRIM, 0.07)
    under(plain, 74, CLOTH, TRIM); under(epic, 80, CLOTH, TRIM, c0 - 0.03, c1 + 0.04); belt(plain, 0.52, 0.16)
    for s in (1, -1): h = on(0.66, 84 * s); boss(plain, h[0] + h[1] * 0.04, h[1], 0.2, h[2], gemr=0.3)
    hd = lambda v: v.y < -2.2; bald = skin.but(lambda v: hd(v) and (abs(v.x) > 0.3 and v.z > 4.72 or abs(v.x) > 0.62 or (v.y < -3.25 and v.z < 3.35 and abs(v.x) > 0.22)))
    mask(epic, [(0, 5.0, -3.3, 0.36, 0.25), (0.25, 4.55, -3.72, 0.78, 0.7), (0.5, 4.02, -3.95, 0.98, 1.0), (0.78, 3.4, -4.12, 0.8, 0.8), (1, 2.75, -4.35, 0.12, 0.1)],
         [(0.0, 0.12, TRIM, 0.05), (0.1, 0.22, CLOTH, 0.0), (0.2, 0.36, TRIM, 0.07), (0.34, 0.47, CLOTH, 0.0), (0.45, 0.55, TRIM, 0.06), (0.53, 0.8, CLOTH, 0.0), (0.78, 1.0, TRIM, 0.05)], vee=0.42)
    spike(epic, V((0, -3.6, 4.85)), V((0, -0.7, 0.7)), 0.45, 0.15, HW, GEM, ring=False, sides=5)
    # the collar: a hood standing off the back of the head
    n0, n1 = V((0, -1.5, 3.55)), V((0, -2.5, 3.95)); shell(epic, bald, round_(n0, n1, 88, S=lambda t: (0.28 + 0.2 * abs(2 * t - 1), 1.0)), 6, 20, lambda s, t: 0.14 + 0.34 * s * (1 - 0.4 * abs(2 * t - 1)), 0.08, TRIM, g=lambda s, t: 0.8 - 0.4 * abs(2 * t - 1), rim=TRIM, rw=0.1)
    shell(epic, bald, round_(n0 + Y * 0.5, n1 + Y * 0.7, 74, S=lambda t: (0.1 + 0.3 * abs(2 * t - 1), 1.0)), 5, 16, 0.13, 0.06, CLOTH, g=lambda s, t: 0.7 - 0.3 * abs(2 * t - 1), rim=TRIM, rw=0.09)
    # the bib, down before the trunk
    P_ = [bald.cast(V((0, -12, z)), Y, 20) for z in (3.15, 2.8, 2.45, 2.1, 1.8, 1.5)]; P_ = [(p[0] if p and p[0].y > -5.2 else V((0, -4.3, z))) - Y * 0.1 for p, z in zip(P_, (3.15, 2.8, 2.45, 2.1, 1.8, 1.5))]
    vs, gs, pids = [], [], []; M = 5
    for f_ in (0, 1):
        for i, p in enumerate(P_):
            wd = 0.42 * (1 - i / 5.6)
            for j in range(M): v = 2 * j / (M - 1) - 1; vs.append(p + X * v * wd + Y * (0.32 * v * v * wd / 0.42 + 0.05 * f_)); gs.append(0.7 if not f_ else 0.15); pids.append(TRIM if j in (0, M - 1) or i == 5 else CLOTH)
    N = 6 * M; q = [(i * M + j, i * M + j + 1, (i + 1) * M + j + 1, (i + 1) * M + j) for i in range(5) for j in range(M - 1)]; epic.add(vs, [f[::-1] for f in q] + [tuple(N + k for k in f) for f in q], pids, gs, HW)
    for s in (1, -1):
        up_ = lambda v, s=s: hd(v) and v.x * s > 0.25 and v.z > 4.85; low = lambda v, s=s: v.y < -3.5 and v.x * s > 0.3 and v.z < 3.0
        U_ = [v for v in skin.v if up_(v)]; L_ = [v for v in skin.v if low(v)]; tip = max(U_, key=lambda v: v.z); root = min(U_, key=lambda v: v.z); ltip = min(L_, key=lambda v: v.y); lroot = max(L_, key=lambda v: v.y)
        for a, b, pick, tp in ((root, tip, up_, tip), (lroot, ltip, low, ltip)):
            lo = 0.12 if a is root else 0.4; sleeve(epic, pick, a.lerp(b, lo), a.lerp(b, lo + 0.22), CLOTH, HW, 0.05 if a is root else -0.03, 4, 12, TRIM, thick=0.28); d = (b - a).normalized()
            sleeve(epic, pick, b - d * 0.42, b - d * 0.02, METAL, HW, 0.03, 4, 10)
        drape(epic, 0.6, 0.98, s, 40, 84, 0.9, CLOTH, TRIM, 0.16, flare=0.42); drape(epic, 0.14, 0.32, s, 30, 80, lambda q: 2.0 - 0.5 * q, METAL, TRIM, 0.14)
        n = 'L' if s > 0 else 'R'; w = [(f'FrontLowerLeg.{n}', 1.0)]; k = lambda z: skin.cast(V((0.85 * s, -9, z)), Y, 20)
        for z, ln, wd, pid in ((1.5, 0.66, 0.62, TRIM), (0.88, 0.42, 0.52, CLOTH)): h = k(z); plate_on(epic, V((0.88 * s, max(h[0].y, -2.75) - 0.06, z)), (0.18 * s, -1, 0.12), -Z, ln, wd, w, pid, TRIM, 0.18, 0.05, (lambda a: (1.0, 1.35 if math.cos(a) < -0.9 else 0.9)) if pid == TRIM else None)
    belt(epic, 0.16, 0.16, TRIM, 0.05, CLOTH)

def dress_talbuk():
    # A brown seat on a blanket with a worn hem; in war, a face plate of folded rose metal with violet stones at its nose and
    # brow, two teal plates standing at the neck, one on the breast.
    for part in (plain, epic):
        saddle(part, 0.2, LEATHER, DARK); under(part, ragged(86, 5, 0.12), CLOTH, TRIM, n=14); belt(part, 0.62, 0.09, LEATHER, 0.05)
        for s in (1, -1):
            h = on(0.44, 62 * s); path(part, [h[0] + h[1] * 0.12 + Y * 0.3, h[0] + h[1] * 0.17, h[0] + h[1] * 0.12 - Y * 0.3], [0.05, 0.075, 0.05], X, LEATHER, h[2], sides=8, g0=0.7, g1=0.7)
    bald = skin.but(lambda v: v.z > 4.0 and v.y < -1.6 or v.z > 4.35)
    q = lambda f0, f1, A, off, pid, dip=0.0, rim=METAL: chevron(epic, bald, hp(f0, 0, -0.1), hp(f1, 0, -0.1), A, UP, dip, pid, rim, off, 0.0, 6, 14, 0.035, 0.035, far=1.4)
    q(-0.05, 0.62, 92, 0.05, METAL, 0.1); q(0.5, 0.86, 62, 0.075, METAL, 0.1); q(0.0, 0.3, 50, 0.1, METAL, 0.2)
    h = bald.cast(hp(0.7, 0, 2), -UP, 4) or bald.near(hp(0.7, 0, 0.2)); gem(epic, h[0] + UP * 0.08, UP + HF * 0.5, 0.085, HW, False)
    for s in (1, -1):
        for f, ln in ((0.12, 0.5), (0.36, 0.34)): p = hp(f, 0.2 * s, 0.16); path(epic, curve(p, X * s * 0.75 - HF * 0.85 + UP * 0.35, ln, UP * 0.05, 5), [0.09, 0.08, 0.06, 0.035, 0.0], UP, METAL, HW, flat=0.35, sides=6, g0=0.6, g1=0.95)
    p = hp(0.02, 0, 0.3); path(epic, curve(p, UP * 0.9 - HF * 0.15, 0.75, HF * 0.1, 6), [0.1, 0.14, 0.12, 0.08, 0.04, 0.0], X, METAL, HW, flat=0.4, sides=6, g0=0.5, g1=0.95); path(epic, curve(p + UP * 0.1 + HF * 0.05, UP * 0.9 - HF * 0.15, 0.5, HF * 0.1, 5), [0.04, 0.08, 0.07, 0.04, 0.0], X, GEM, HW, flat=0.9, sides=6, g0=0.7, g1=0.7)
    for t, ln in ((0.75, 0.55), (0.42, 0.5)):   # the plates behind the head, standing off the mane either side
        for s in (1, -1): o = nk0.lerp(nk1, t); d = (NUP * 0.75 + X * s * 0.66).normalized(); h = skin.cast(o + d * 3, -d, 3); plate_on(epic, h[0] + d * 0.1, d + Y * 0.3, Y * 0.9 + Z * 0.5, ln, 0.26, h[2], CLOTH, METAL, 0.08, 0.035, lambda a: (1.0 - 0.45 * max(0, math.cos(a)), 1.0))
    for s in (1, -1):
        h = skin.cast(V((3 * s, -1.02, 2.72)), -X * s, 5); plate_on(epic, h[0] + X * s * 0.06, X * s - Y * 0.55, -Z, 0.36, 0.28, [('Torso3', 0.6), ('Torso2', 0.4)], CLOTH, METAL, 0.09, 0.035, lambda a: (1.0 - 0.3 * max(0, math.cos(a)), 1.0)); h = on(0.75, 48 * s); plate_on(epic, h[0] + h[1] * 0.05, h[1], Y - Z * 0.5, 0.36, 0.2, h[2], CLOTH, METAL, 0.05, 0.03)


# ---- Northrend's ----
def dress_mammoth():
    # A helm of beaten hide-bound iron over the whole brow, two great horns on it, runes painted on its cheeks; a broad studded collar
    # under it, spiked; a pack saddle with horn-ended rolls, shields hung at the shoulders, spiked cuffs on the tusks. The grand ones have
    # plates down the trunk and a dragon's head carved at either side of a howdah.
    ears = lambda v: abs(v.x) > 0.74 and v.y < -1.7 and v.z > 2.6; tusk = lambda v: v.y < -3.3 and abs(v.x) > 0.3 and v.z < 3.6
    bald = skin.but(lambda v: ears(v) or tusk(v)); a0, a1, fr = V((0, -2.1, 4.9)), V((0, -2.75, 3.4)), V((0, -0.95, 0.3))
    chevron(epic, bald, a0.lerp(a1, -0.28), a0.lerp(a1, 0.78), 118, fr, 0.0, METAL, METAL, 0.1, 0.02, 9, 20, 0.08, 0.08)
    shell(epic, bald, round_(V((0, -1.9, 4.2)), V((0, -2.45, 4.3)), 118), 3, 24, lambda s, t: 0.16 + 0.12 * (1 - s), 0.09, TRIM, g=0.7, rim=TRIM, rw=0.07)   # the binding round its hinder edge
    chevron(epic, bald, a0.lerp(a1, 0.72), a0.lerp(a1, 0.98), 112, fr, 0.0, TRIM, TRIM, 0.2, 0.06, 3, 20, 0.06, 0.09)
    for k in range(7):
        a = (k - 3) * 33; o = a0.lerp(a1, 0.86); f = (fr - (a1 - a0).normalized() * fr.dot((a1 - a0).normalized())).normalized(); d = f * math.cos(rad(a)) + X * math.sin(rad(a)); h = bald.cast(o + d * 4, -d, 4)
        if h: spike(epic, h[0] + d * 0.24, d - Z * 0.2, 0.42, 0.1, HW, FLEECE, ring=False) if k % 2 == 0 else ball(epic, h[0] + d * 0.28, 0.07, METAL, HW, g=0.9)
    for s in (1, -1):
        h = bald.cast(V((0.36 * s, -9, 4.75)), Y, 20); p = h[0]; K.lathe(epic, p + Y * 0.12, V((0.35 * s, -1, 0.35)), [(0, 0.36), (0.12, 0.38), (0.22, 0.28)], LEATHER, HW, sides=12); horn(epic, bezier(p, p + V((0.12 * s, -0.7, 0.15)), p + V((0.22 * s, -0.95, 0.75)), p + V((0.12 * s, -0.8, 1.35)), 9), 0.27, FLEECE, HW, False)
        h = bald.cast(V((5 * s, -2.7, 4.7)), -X * s, 9); horn(epic, bezier(h[0], h[0] + V((0.35 * s, -0.1, 0.05)), h[0] + V((0.5 * s, -0.2, 0.3)), h[0] + V((0.5 * s, -0.25, 0.7)), 6), 0.13, FLEECE, HW, False)
        def rune(P_, r=0.08):   # (a stroke of paint on the helm)
            Q = [bald.cast(V((5 * s, y, z)), -X * s, 9) for y, z in P_]; Q = [q[0] + q[1] * 0.2 for q in Q if q]; len(Q) > 1 and path(epic, Q, [r] * len(Q), X, CLOTH, HW, flat=0.4, sides=5, g0=0.8, g1=0.8)
        rune([(-2.62, 4.95), (-2.9, 4.7), (-2.6, 4.55), (-2.9, 4.3)]); rune([(-2.45, 4.35), (-2.6, 4.1), (-2.85, 4.15)])
        # shields at the shoulders, a chevron on each
        w = [('Torso3', 0.7), ('Torso2', 0.3)]; h = skin.cast(V((6 * s, -1.25, 3.25)), -X * s, 9); c = h[0] + X * s * 0.16; surf, nn = shield(epic, c + Z * 0.4, (s, -0.25, 0.1), -Z, 1.25, 0.5, w, belly=0.12, knob=0, swirl=False)
        for e in (1, -1): path(epic, [surf(0.3, 0.62 * e) + nn * 0.04, surf(0.62, 0) + nn * 0.05], [0.06, 0.06], nn, CLOTH, w, flat=0.5, sides=5, g0=0.85, g1=0.85)
        # cuffs on the tusks, a thorn on each
        own = lambda v, s=s: v.y < -3.4 and v.x * s > 0.32 and v.z < 3.2; T_ = [v for v in skin.v if own(v)]
        mid = sorted(T_, key=lambda v: v.z)[: max(20, len(T_) // 4)]; c = sum(mid, V((0, 0, 0))) / len(mid); a = c + V((0, 0.24, 0.12)); b = c + V((0, -0.24, -0.02)); C_, R_ = sleeve(epic, own, a, b, METAL, HW, 0.05, 4, 12, LEATHER, thick=0.3); spike(epic, C_[1] + Z * R_[1], Z + X * 0.3 * s, 0.38, 0.1, HW, FLEECE, ring=False)
    saddle(epic, 0.2, LEATHER, TRIM); under(epic, 78, METAL, TRIM, 0.08, 0.84, 14); belt(epic, 0.36, 0.18, TRIM, 0.08)
    for s0_, k in ((s1 + 0.1, 1.0),):   # the rolls of hide behind the seat, ended in horn
        h = on(s0_, 0); c = h[0] + UPB * 0.38; tube(epic, c - X * 0.85, c + X * 0.85, 0.32, FLEECE, h[2], sides=12, g0=0.5, g1=0.5)
        for s in (1, -1): K.lathe(epic, c + X * 0.8 * s, X * s, [(0, 0.34), (0.06, 0.36), (0.16, 0.34), (0.2, 0.24)], TRIM, h[2], sides=12); horn(epic, bezier(c + X * 0.95 * s, c + X * 1.25 * s, c + V((1.42 * s, 0, 0.25)), c + V((1.45 * s, -0.05, 0.7)), 7), 0.18, FLEECE, h[2], False)
        for x in (-0.4, 0.4): K.lathe(epic, c + X * (x - 0.05), X, [(0, 0.33), (0, 0.36), (0.1, 0.36), (0.1, 0.33)], LEATHER, h[2], sides=12)
    h = on(0.06, 0); c = h[0] + UPB * 0.1   # a forked post before it
    for s in (1, -1): horn(epic, bezier(c + X * 0.3 * s, c + V((0.35 * s, 0, 0.5)), c + V((0.6 * s, -0.1, 0.7)), c + V((0.4 * s, -0.1, 1.05)), 6), 0.09, FLEECE, h[2], False)
    tube(epic, c - X * 0.34 + Z * 0.35, c + X * 0.34 + Z * 0.35, 0.05, LEATHER, h[2])
    for x, y, f in ((0.62, -1.98, 'FrontLowerLeg'), (0.57, 2.42, 'BackLowerLeg')):
        for s, n in ((1, 'L'), (-1, 'R')): shell(epic, skin.but(lambda v: v.z > 1.15), round_((x * s, y, 1.05), (x * s, y, 0.55), 180, up=-Y), 3, 14, lambda q, t: 0.06 + 0.06 * q, 0.06, TRIM, g=0.6, rim=METAL, rw=0.06, closed=True, far=0.9)
    grand = tset('grand')
    for k in range(3):
        z = 3.05 - 0.42 * k; o = V((0, -3.35 - 0.25 * k, z)); chevron(grand, bald, o + Z * 0.18, o - Z * 0.22, 84, V((0, -1, 0.15)), 0.25, METAL, TRIM, 0.09, 0.04, 3, 12, 0.07, 0.07, far=1.6)
    for s in (1, -1):   # the howdah's rails, a carved dragon's head rising from the end of each
        w = on(0.8, 0)[2]; a, b = V((0.98 * s, -0.2, 4.05)), V((1.0 * s, 1.75, 3.75)); path(grand, [a, a.lerp(b, 0.5) - Z * 0.12, b], [0.12, 0.13, 0.12], X, LEATHER, w, sides=8, g0=0.6, g1=0.6)
        for t in (0.15, 0.5, 0.85): p = a.lerp(b, t) - Z * 0.1; h = skin.near(p - X * s * 0.3 - Z * 0.5); tube(grand, p, h[0], 0.07, LEATHER, w)
        N_ = bezier(b, b + V((0.1 * s, 0.8, -0.1)), b + V((0.15 * s, 0.75, 0.7)), b + V((0.15 * s, 1.15, 1.05)), 8); path(grand, N_, [0.14, 0.16, 0.15, 0.13, 0.12, 0.12, 0.13, 0.14], X, METAL, w, sides=8, g0=0.5, g1=0.8)
        for k in (2, 3, 4, 5, 6): spike(grand, N_[k] + V((0, -0.08, 0.06)), V((0, -0.6, 0.8)), 0.2, 0.06, w, TRIM, ring=False, sides=5)
        hd = N_[-1]; box(grand, hd + V((0, 0.2, 0.1)), X, V((0, 1, -0.1)).normalized(), V((0, 0.1, 1)).normalized(), 0.15, 0.34, 0.1, METAL, w, 0.7); box(grand, hd + V((0, 0.2, -0.13)), X, V((0, 1, -0.35)).normalized(), V((0, 0.35, 1)).normalized(), 0.12, 0.28, 0.05, METAL, w, 0.8)
        for e in (1, -1): spike(grand, hd + V((0.1 * e, 0.0, 0.16)), V((0.3 * e, -0.8, 0.5)), 0.4, 0.07, w, FLEECE, ring=False, sides=6); ball(grand, hd + V((0.14 * e, 0.2, 0.15)), 0.045, CLOTH, w, g=0.9)
        spike(grand, V((1.0 * s, 1.35, 3.72)), V((0.8 * s, 0.4, 0.3)), 0.6, 0.12, w, FLEECE)

def dress_bear():
    # Straps on neck and limbs for all; the armoured ones a mask over brow and cheeks with lights for eyes, two spiked plates over neck and
    # shoulders edged in steel, a quilt under a flat hard seat. The BlizzCon's: a robber's mask, a blue quilt, a murloc with a flag. The
    # battle bear's: a high shell of a seat framed in bone.
    bz, bt = tset('blizzard'), tset('battle'); far_ = lambda v: abs(v.x) > 0.34 and v.z > 1.75 and v.y < -1.7; bald = skin.but(far_)
    for t, wd in ((0.62, 0.12),): a = nk0.lerp(nk1, t); shell(both, bald, round_(a, nk0.lerp(nk1, t + 0.09), 112), 2, 22, 0.035, 0.04, LEATHER, g=0.6, rim=LEATHER, rw=0.03, far=0.9)
    for l, x, y, z in (('FrontUpperLeg', 0.33, -0.9, 1.02), ('BackUpperLeg', 0.34, 0.75, 0.98)):
        for s, n in ((1, 'L'), (-1, 'R')): shell(both, skin, round_((x * s, y, z + 0.08), (x * s, y, z - 0.08), 80, up=(s, -0.1, 0)), 2, 12, 0.03, 0.03, LEATHER, g=0.6, rim=LEATHER, rw=0.03, far=0.6)
    def quilt(part, pid=FLEECE):
        shell(part, skin, back(0.42, 0.78, ragged(84, 4, 0.12)), 8, 18, lambda s, t: 0.05 + 0.035 * abs(math.sin(s * 12.5)) * abs(math.sin(t * 22)), 0.05, pid, g=lambda s, t: 0.4 + 0.45 * abs(math.sin(s * 12.5)) * abs(math.sin(t * 22)))
    def pad(part, pid): shell(part, skin, back(0.46, 0.74, 44), 6, 10, lambda s, t: 0.13 + 0.05 * abs(2 * s - 1) ** 2, 0.09, pid, g=lambda s, t: 0.6 + 0.2 * abs(2 * s - 1), rim=pid, rw=0.05); [rivets(part, [(*on(q, a)[:3], 0.2) for a in (-36, 36)], 0.03, METAL) for q in (0.5, 0.7)]
    quilt(epic); pad(epic, CLOTH); quilt(bz); pad(bz, LEATHER); quilt(bt)
    e = (0.36, 0.2, 0.2)   # an eye: along, out, up
    F_ = [(0, 2.1, -1.8, 0.29, 0.2), (0.4, 1.94, -2.23, 0.5, 0.4), (0.75, 1.68, -2.47, 0.5, 0.42), (1, 1.5, -2.57, 0.4, 0.4)]
    mask(epic, F_, [(0, 1, CLOTH, 0.0), (0.93, 1.03, METAL, 0.015), (-0.02, 0.08, METAL, 0.015)], vee=-0.3, thick=0.04); gem(epic, V((0, -2.2, 1.9)), V((0, -0.8, 0.6)), 0.07, HW, False)
    mask(bz, F_, [(0.58, 1.0, DARK, 0.0), (0.54, 0.62, LEATHER, 0.012), (0.94, 1.02, LEATHER, 0.012)], vee=-0.12, thick=0.04)
    for part in (epic, bz):
        for s in (1, -1): ball(part, V((0.2 * s, -2.43, 1.66)), 0.075, GEM, HW, (1, 0.5, 0.75), None, 10, 7, 0.95)
    for lo, hi, A, up_ in ((0.42, 0.98, 80, 0.05), (-0.05, 0.55, 84, 0.07)):   # its two plates, and their spikes
        shell(epic, bald, round_(nk0.lerp(nk1, lo), nk0.lerp(nk1, hi), lambda s, A=A: A * (0.8 + 0.2 * (1 - s))), 6, 18, lambda s, t, u=up_: u + 0.05 * (1 - s), 0.045, CLOTH, g=lambda s, t: 0.75 - 0.35 * abs(2 * t - 1), rim=METAL, rw=0.045)
        for t, a in ((0.3, 0), (0.7, 0), (0.4, 44), (0.4, -44)):
            o = nk0.lerp(nk1, lo + (hi - lo) * t); d = NUP * math.cos(rad(a)) + X * math.sin(rad(a)); h = bald.cast(o + d * 3, -d, 3); spike(epic, h[0] + d * up_, d - (nk1 - nk0).normalized() * 0.35, 0.24, 0.06, h[2], METAL, ring=False)
        for s in (1, -1): o = nk0.lerp(nk1, lo + 0.06); d = NUP * math.cos(rad(66)) + X * s * math.sin(rad(66)); h = bald.cast(o + d * 3, -d, 3); gem(epic, h[0] + d * (up_ + 0.05), d, 0.04, h[2], False)
    spike(epic, bald.cast(hp(-0.1, 0, 2), -UP, 3)[0] + UP * 0.02, UP * 0.9 - HF * 0.5, 0.26, 0.06, HW, METAL, ring=False)
    # the murloc: squat on the bear's nape, all fins and eyes, a flagpole in his fist
    h = bald.cast(V((0.0, -1.2, 9)), -Z, 12); w = h[2]; b = h[0] + Z * 0.16; GR = FLEECE
    ball(bz, b, 0.16, SPARE, w, (1, 0.9, 1.05), None, 12, 8, 0.6); ball(bz, b + V((0, -0.08, 0.25)), 0.155, SPARE, w, (1.15, 1.05, 0.85), None, 12, 8, 0.75); path(bz, [b + V((-0.1, -0.23, 0.2)), b + V((0, -0.25, 0.18)), b + V((0.1, -0.23, 0.2))], [0.012, 0.022, 0.012], Z, DARK, w, sides=5)
    for s in (1, -1):
        ball(bz, b + V((0.12 * s, -0.14, 0.34)), 0.05, TRIM, w, g=0.95); ball(bz, b + V((0.135 * s, -0.18, 0.345)), 0.022, DARK, w, g=0.1)
        path(bz, [b + V((0.13 * s, 0, 0.1)), b + V((0.27 * s, -0.12, 0.06)), b + V((0.14 * s if s > 0 else -0.18, -0.24, 0.14))], [0.045, 0.035, 0.03], Y, SPARE, w, sides=6, g0=0.6, g1=0.7)
        path(bz, [b + V((0.09 * s, 0, -0.08)), b + V((0.27 * s, -0.14, 0.0)), b + V((0.24 * s, -0.16, -0.16)), b + V((0.3 * s, -0.32, -0.17))], [0.06, 0.055, 0.04, 0.05], Y, SPARE, w, sides=6, g0=0.6, g1=0.8)
        path(bz, curve(b + V((0.15 * s, -0.03, 0.25)), V((s, 0.3, 0.35)), 0.18, V((0, 0, 0)), 4), [0.05, 0.08, 0.05, 0.0], Y, GEM, w, flat=0.25, sides=6, g0=0.35, g1=0.5)
    for k in range(4): path(bz, curve(b + V((0, -0.12 + 0.08 * k, 0.36 - 0.02 * k)), V((0, 0.3 * k - 0.2, 1)), 0.22 - 0.03 * k, V((0, 0.1, 0)), 4), [0.03, 0.035, 0.02, 0.0], X, GEM, w, flat=0.4, sides=5, g0=0.4, g1=0.4)
    pole = b + V((0.15, -0.24, -0.1)); tube(bz, pole, pole + Z * 1.15, 0.022, LEATHER, w, sides=7)
    vs, gs = [], []
    for f_ in (0, 1):
        for i in range(7):
            for j in (0, 1): vs.append(pole + V((0.02 - 0.03 * f_ + 0.03 * math.sin(i * 1.1), 0.02 + 0.09 * i, 1.12 - 0.36 * j + 0.02 * math.sin(i)))); gs.append(0.7 + 0.15 * math.sin(i * 1.1))
    q = [(i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2) for i in range(6)]; bz.add(vs, q + [tuple(14 + k for k in f[::-1]) for f in q], CLOTH, gs, w)
    for s in (0.035, -0.03): ball(bz, pole + V((s, 0.29, 0.94)), 0.1, TRIM, w, (0.12, 1.0, 0.8), None, 10, 6, 0.8); [ball(bz, pole + V((s * 1.4, 0.29 + e * 0.06, 0.97)), 0.03, DARK, w, (0.2, 1, 1), None, 7, 5, 0.1) for e in (1, -1)]
    # the battle bear's seat
    scoop(bt, 0.76, 0.5, 1.0, 0.2, LEATHER, FLEECE, 0.07); pad(bt, LEATHER)
    for s in (1, -1):
        P_ = [on(0.4, 34 * s)[0], on(0.5, 60 * s)[0] + X * s * 0.1, on(0.66, 70 * s)[0] + X * s * 0.12, on(0.8, 60 * s)[0] + V((0.08 * s, 0, 0.2))]; path(bt, [p + Z * 0.06 for p in P_], [0.05, 0.085, 0.085, 0.06], X, FLEECE, on(0.6, 0)[2], sides=8, g0=0.8, g1=0.6)
    h = on(0.36, 0); path(bt, [h[0], h[0] + V((0, -0.05, 0.22)), h[0] + V((0, -0.02, 0.36))], [0.09, 0.065, 0.06], X, FLEECE, h[2], sides=8, g0=0.6, g1=0.9); [ball(bt, h[0] + V((0.055 * s, -0.02, 0.4)), 0.075, FLEECE, h[2], g=0.9) for s in (1, -1)]; h = on(0.76, 0); spike(bt, h[0] + V((0, 0.17, 0.95)), Z + Y * 0.3, 0.34, 0.07, h[2], FLEECE, ring=False)


# ---- The old world's others ----
def bridle(part, fb, fe, pid=LEATHER, slack=0.2, r=0.028):
    """Nose and brow bands, cheek pieces, and reins from the bit to the pommel."""
    for f, u0 in ((fb, -0.08), (fe, -0.05)): shell(part, skin, round_(hp(f - 0.045, 0, u0), hp(f + 0.045, 0, u0), 180, up=UP), 1, 18, U * 0.025, U * 0.02, pid, g=0.55, closed=True, far=1.2 * HS)
    pom = on(s0 + 0.03, 0); top_ = pom[0] + pom[1] * U * 0.35
    for s in (1, -1):
        b0, e0 = bit(fb), bit(fe); b0, e0 = (V((abs(q.x) * s, q.y, q.z)) for q in (b0, e0)); strap(part, [b0, b0.lerp(e0, 0.5) + X * 0.05 * s, e0], 0.075 * HS, pid, U * 0.02, U * 0.01, 8); ball(part, b0 + X * s * U * 0.03, U * 0.07, METAL, HW, (0.5, 1, 1), g=0.85)
        ctrl = [b0 + X * s * U * 0.05]
        for t in (0.75, 0.2): c = nk0.lerp(nk1, t); d = (X * s + UPB * 0.25).normalized(); h = skin.cast(c + d * 3, -d, 3) or skin.near(c); ctrl.append(h[0] + d * U * slack * 0.6)
        ctrl.append(top_ + X * s * U * 0.1); P_, W_ = [], []; n = 10
        for i in range(n + 1):
            q = i / n * 3; k = min(int(q), 2); t = q - k; g = lambda j: ctrl[clamp(j, 0, 3)]; a, b, c, d = g(k - 1), g(k), g(k + 1), g(k + 2); P_.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)); W_.append(HW if i == 0 else pom[2] if i == n else skin.near(P_[-1])[2])
        path(part, P_, [U * r] * (n + 1), X, pid, W_, sides=5, g0=0.6, g1=0.6)

def dress_zhevra():
    # A high brown seat on a blue-green cloth edged with gold, a dark bridle, a strap at the breast: the Swift Zhevra's and the
    # Quel'dorei Steed's alike.
    saddle(both, 0.5, LEATHER, DARK); under(both, 84, CLOTH, TRIM); bridle(both, 0.72, 0.2); cheststrap(both, 0.35, 0.12, LEATHER, 0.02, ())

def dress_rhino():
    # WoW's goes bare: only a little seat of hide in the dip behind its hump.
    saddle(both, -0.2, LEATHER, DARK)


# ---- What flies in WoW ----
def crest(part, p, d, ln, wd, curl, pid, rim=None, w=None):
    """A blade of a crest: thin, broad below its middle, bent by curl."""
    q = curve(V(p), V(d), ln, V(curl), 7); r = [wd * k for k in (0.7, 1.0, 1.05, 0.9, 0.65, 0.35, 0.0)]; path(part, q, r, X, pid, w or HW, flat=0.22, sides=8, g0=0.5, g1=0.9)
    if rim is not None: path(part, [a + V((0, -0.012, 0.012)) for a in q], [k * 0.3 for k in r], X, rim, w or HW, flat=1.6, sides=6, g0=0.8, g1=0.9)
def limb_plate(part, up_, low_, n, a, b, pid, rim, grow=0.03, r=0.35):
    """A greave or gauntlet round a limb between two of its bones' heads."""
    A_, B_ = (rig.matrix_world @ rig.data.bones[f'{k}.{n}'].head_local for k in (up_, low_)); p, q = A_.lerp(B_, a), A_.lerp(B_, b); sleeve(part, lambda v: (v - A_.lerp(B_, clamp((v - A_).dot(B_ - A_) / (B_ - A_).length_squared, 0, 1))).length < r and (v.x > 0) == (n == 'L'), p, q, pid, [(f'{up_}.{n}', 1.0)], grow, 4, 12, rim, thick=0.2)

def dress_gryphon():
    # A brown seat for all. The swift ones': a helm open at the eyes, gilt along its brow, two gilt blades swept back from it; a gilt band on the
    # beak; a breastplate cut in scrolls, a mantle over the shoulders held by a strap and buckle, dark gauntlets, a plate on each thigh.
    saddle(both, 0.3, LEATHER, DARK); under(both, 60, CLOTH, TRIM); belt(both, 0.52, 0.1)
    mask(epic, [(0, 2.12, -0.5, 0.3, 0.12), (0.45, 2.26, -0.78, 0.33, 0.12), (0.8, 2.17, -1.02, 0.31, 0.2), (1, 2.05, -1.17, 0.2, 0.2)], [(0, 0.98, CLOTH, 0.0), (0.88, 1.06, TRIM, 0.02), (-0.02, 0.1, TRIM, 0.02)], vee=-0.12, thick=0.035, n=14)
    mask(epic, [(0, 2.02, -1.22, 0.12, 0.16), (1, 1.86, -1.33, 0.14, 0.24)], [(0, 1, METAL, 0.01), (0.7, 1.05, TRIM, 0.02)], vee=-0.08, thick=0.03, n=10, m=3); ball(epic, V((0, -1.2, 2.08)), 0.045, GEM, HW, g=0.9)
    for s in (1, -1):
        crest(epic, V((0.24 * s, -0.82, 2.12)), V((0.3 * s, 1, 0.75)), 0.36, 0.1, (0, 0, 0.12), TRIM); crest(epic, V((0.13 * s, -0.78, 2.22)), V((0.08 * s, 1, 0.65)), 0.32, 0.09, (0, 0, 0.1), CLOTH, TRIM)
        path(epic, [V((0.3 * s, -0.86, 2.12)), V((0.34 * s, -0.84, 1.92)), V((0.27 * s, -0.95, 1.74))], [0.05, 0.075, 0.03], Y, TRIM, HW, flat=0.5, sides=7, g0=0.8, g1=0.6); ball(epic, V((0.34 * s, -0.88, 1.86)), 0.045, GEM, HW, g=0.9)
        limb_plate(epic, 'forearm', 'hand', 'L' if s > 0 else 'R', 0.15, 0.85, METAL, TRIM, 0.03, 0.2)
        P_ = [on(0.34, 20 * s)[0], on(0.2, 45 * s)[0], on(0.05, 70 * s)[0]]; drape(epic, 0.02, 0.4, s, 22, 78, lambda q: 0.98 + 0.12 * q, CLOTH, TRIM, 0.09, flare=0.06, thick=0.03)
        h = skin.cast(V((3 * s, 0.6, 1.0)), -X * s, 5); plate_on(epic, h[0] + X * s * 0.02, X * s, -Z + Y * 0.15, 0.3, 0.22, [('hips', 0.5), (f'thigh.{"L" if s > 0 else "R"}', 0.5)], CLOTH, TRIM, 0.05, 0.02, lambda a: (1.0 - 0.4 * max(0, math.cos(a)), 1.0))
    c = [('chest', 1.0)]
    mask(epic, [(0, 1.42, -0.92, 0.38, 0.22), (0.35, 1.2, -0.98, 0.4, 0.26), (0.75, 0.96, -0.98, 0.3, 0.24), (1, 0.74, -0.88, 0.05, 0.05)], [(0, 1, CLOTH, 0.0), (-0.02, 0.14, TRIM, 0.025), (0.3, 0.42, TRIM, 0.02), (0.88, 1.03, TRIM, 0.02)], c, 0.2, 14, 4, 0.04)
    for s in (1, -1): K.lathe(epic, V((0.36 * s, -0.72, 1.46)), V((s, -0.6, 0.1)), [(0, 0.06), (0, 0.09), (0.04, 0.09), (0.04, 0.06)], TRIM, c, sides=10); strap(epic, [V((0.36 * s, -0.7, 1.48)), nk0 + V((0.3 * s, 0.05, 0.2)), on(0.2, 30 * s)[0]], 0.07, LEATHER, 0.03, 0.02, 8)

def dress_wyvern():
    # A small dark red seat. The swift ones': a mask of red enamel cut round the eyes, a sunburst of steel blades round the crown,
    # red plates on the shoulders and forelegs, steel fins along the rump.
    saddle(both, 0.2, CLOTH, TRIM); under(both, 58, CLOTH, TRIM); belt(both, 0.52, 0.1)
    mask(epic, [(0, 2.12, -0.98, 0.26, 0.2), (0.4, 1.95, -1.17, 0.31, 0.3), (0.8, 1.76, -1.4, 0.2, 0.2), (1, 1.66, -1.52, 0.1, 0.1)], [(0, 1, CLOTH, 0.0), (-0.03, 0.12, METAL, 0.02), (0.92, 1.04, METAL, 0.015)], vee=0.1, thick=0.035, n=14)
    for s in (1, -1): K.lathe(epic, V((0.2 * s, -1.24, 1.81)), V((0.35 * s, -1, 0.15)), [(0, 0.055), (-0.01, 0.1), (0.03, 0.1), (0.03, 0.055)], METAL, HW, sides=12); ball(epic, V((0.2 * s, -1.24, 1.8)), 0.05, GEM, HW, g=0.95)
    for a in range(-5, 6):
        t = rad(a * 21); o = V((0.3 * math.sin(t), -0.86, 1.84 + 0.3 * math.cos(t))); crest(epic, o, V((math.sin(t), 0.35, math.cos(t))), 0.42 - 0.02 * abs(a), 0.075, (0, 0.01, 0), METAL)
        if abs(a) < 5: t = rad((a + 0.5) * 21); o = V((0.27 * math.sin(t), -0.93, 1.84 + 0.27 * math.cos(t))); crest(epic, o, V((math.sin(t), 0.2, math.cos(t))), 0.24, 0.06, (0, 0.01, 0), CLOTH)
    for s in (1, -1):
        n = 'L' if s > 0 else 'R'; h = skin.cast(V((3 * s, -0.5, 1.05)), -X * s, 5); plate_on(epic, h[0] + X * s * 0.05, X * s - Y * 0.3 + Z * 0.2, -Z, 0.34, 0.26, [(f'upperarm.{n}', 0.6), ('chest', 0.4)], CLOTH, METAL, 0.1, 0.025); spike(epic, h[0] + X * s * 0.14, X * s + Z * 0.4, 0.22, 0.06, [(f'upperarm.{n}', 0.6), ('chest', 0.4)], METAL)
        limb_plate(epic, 'forearm', 'hand', n, 0.05, 0.75, CLOTH, METAL, 0.03, 0.2);
        for k in range(3): h = on(0.84 + 0.07 * k, 38 * s); crest(epic, h[0], h[1] + Y * 0.9, 0.36 - 0.04 * k, 0.1, (0, 0, 0), METAL, None, h[2])
    for k in range(3): h = on(0.86 + 0.07 * k, 0); crest(epic, h[0], h[1] + Y * 0.9, 0.42 - 0.05 * k, 0.1, (0, 0, 0), METAL, CLOTH, h[2])

def dress_hippogryph():
    # The seat for all. The armoured ones': a helm with steel cheek pieces and brow, ribbons down from them, a broad breastplate with
    # steel horns at its shoulders, a mantle, gauntlets, and steel fins at the hips.
    saddle(both, 0.5, LEATHER, TRIM); belt(both, 0.5, 0.1); under(both, 56, CLOTH, TRIM)
    mask(epic, [(0, 2.3, -0.72, 0.2, 0.1), (0.5, 2.41, -0.98, 0.22, 0.14), (0.85, 2.3, -1.2, 0.17, 0.14), (1, 2.2, -1.36, 0.09, 0.1)], [(0, 1, CLOTH, 0.0), (0.86, 1.06, METAL, 0.02), (-0.03, 0.12, METAL, 0.02), (0.45, 0.56, METAL, 0.015)], vee=-0.1, thick=0.03, n=14)
    for s in (1, -1):
        n = 'L' if s > 0 else 'R'; path(epic, [V((0.2 * s, -0.98, 2.34)), V((0.25 * s, -0.92, 2.12)), V((0.19 * s, -1.04, 1.96))], [0.05, 0.08, 0.02], Y, METAL, HW, flat=0.5, sides=7, g0=0.8, g1=0.6); ball(epic, V((0.26 * s, -0.98, 2.1)), 0.04, GEM, HW, g=0.9)
        path(epic, [V((0.23 * s, -1.0, 2.02)), V((0.27 * s, -1.05, 1.78)), V((0.25 * s, -1.02, 1.5))], [0.05, 0.06, 0.07], Y, CLOTH, HW, flat=0.2, sides=6, g0=0.7, g1=0.4)
        limb_plate(epic, 'forearm', 'hand', n, 0.2, 0.9, LEATHER, METAL, 0.03, 0.16); drape(epic, 0.0, 0.34, s, 24, 78, lambda q: 1.05 + 0.1 * q, CLOTH, METAL, 0.09, flare=0.06, thick=0.03)
        h = on(0.86, 62 * s); crest(epic, h[0], X * s + Z * 0.4 + Y * 0.6, 0.5, 0.17, (0, 0.03, 0), METAL, None, h[2]); h = on(0.84, 78 * s); crest(epic, h[0], X * s + Y * 0.8 - Z * 0.1, 0.42, 0.15, (0, 0.03, 0), CLOTH, None, h[2]); spike(epic, V((0.36 * s, -0.78, 1.52)), V((s, -0.5, 0.5)), 0.36, 0.07, [('chest', 1.0)], METAL)
    mask(epic, [(0, 1.56, -1.02, 0.36, 0.24), (0.35, 1.34, -1.08, 0.38, 0.28), (0.75, 1.08, -1.0, 0.28, 0.24), (1, 0.84, -0.84, 0.05, 0.05)], [(0, 1, CLOTH, 0.0), (-0.02, 0.16, METAL, 0.025), (0.34, 0.48, METAL, 0.02), (0.88, 1.03, METAL, 0.02)], [('chest', 1.0)], 0.2, 14, 4, 0.04)

def drakes_seat(part, pid=LEATHER, rim=METAL, hi=0.42):
    """The dragons' seat: a tall shield of a pommel, a lower leaf behind."""
    saddle(part, 0.0, pid, rim); scoop(part, s0 - 0.02, 0.36, hi, 0.1, pid, rim, 0.05, fwd=True); belt(part, 0.6, 0.1, pid, 0.05)
def dress_drake():
    hs_ = tset('harness')   # the Azure's: a brow, a collar of leaves and shoulder and leg bands in old gold
    mask(hs_, [(0, 2.4, -2.02, 0.32, 0.12), (0.5, 2.42, -2.36, 0.33, 0.18), (1, 2.24, -2.72, 0.12, 0.1)], [(0, 1, CLOTH, 0.0), (-0.03, 0.16, TRIM, 0.02), (0.8, 1.0, TRIM, 0.015)], vee=-0.25, thick=0.03, n=14)
    for a, b in ((0.3, 0.56), (-0.02, 0.3)): shell(hs_, skin, round_(nk0.lerp(nk1, a), nk0.lerp(nk1, b), lambda s: 80 - 20 * s), 5, 16, lambda s, t: 0.04 + 0.05 * (1 - s), 0.04, CLOTH, g=lambda s, t: 0.75 - 0.35 * abs(2 * t - 1), rim=TRIM, rw=0.05)
    for s in (1, -1): n = 'L' if s > 0 else 'R'; limb_plate(hs_, 'forearm', 'hand', n, 0.45, 0.75, CLOTH, TRIM, 0.03, 0.12); limb_plate(hs_, 'shin', 'foot', n, 0.45, 0.75, CLOTH, TRIM, 0.03, 0.12)
    drakes_seat(both, LEATHER, METAL, 0.62); on_ = tset('onyx')   # the Onyxian: its mother's horns and a comb of long violet spines
    p = V((0, -2.95, 2.02)); horn(on_, bezier(p, p + V((0, -0.2, 0.1)), p + V((0, -0.45, 0.12)), p + V((0, -0.68, 0.28)), 8), 0.085, FLEECE, HW, False)
    for k in range(4):
        y = -2.4 + 0.17 * k; h = top_at(skin, y); 
        for x in (0.0,) if k % 2 else (0.13, -0.13): spike(on_, h[0] + X * x - Z * 0.02, V((x * 1.2, 0.35 + 0.1 * k, 1)), 0.62 - 0.05 * k, 0.05, HW, CLOTH, ring=False, sides=6)
    for t, ln in ((0.75, 0.4), (0.52, 0.48), (0.3, 0.5), (0.08, 0.44)): h = top_at(skin, nk0.lerp(nk1, t).y); spike(on_, h[0] - Z * 0.02, V((0, 0.45, 1)), ln, 0.05, h[2], CLOTH, ring=False, sides=6)
    for k in range(3): h = on(0.92 + 0.08 * k, 0); spike(on_, h[0] - Z * 0.02, V((0, 0.5, 1)), 0.3, 0.045, h[2], CLOTH, ring=False, sides=6)
def dress_netherdrake():
    # The Netherwing's: a high leaf of brown hide. The arena's: a long horned mask of pale gold with a stone at the nose, plates of
    # dark enamel lapped down the neck, each with a hooked fin, wings' shoulders and forelegs plated.
    drakes_seat(plain, LEATHER, DARK, 0.7); drakes_seat(epic, LEATHER, METAL, 0.4)
    mask(epic, [(0, 2.4, -2.02, 0.32, 0.12), (0.35, 2.42, -2.36, 0.34, 0.2), (0.7, 2.2, -2.8, 0.22, 0.16), (1, 2.02, -3.14, 0.05, 0.06)], [(0, 1, METAL, 0.0), (-0.03, 0.1, TRIM, 0.02), (0.36, 0.48, TRIM, 0.015)], vee=-0.2, thick=0.04, n=16)
    gem(epic, V((0, -2.83, 2.175)), V((0, -0.5, 0.85)), 0.085, HW, False); gem(epic, V((0, -2.37, 2.4)), V((0, -0.4, 0.9)), 0.06, HW, False)
    for s in (1, -1): horn(epic, bezier(V((0.22 * s, -2.2, 2.4)), V((0.3 * s, -2.1, 2.65)), V((0.34 * s, -1.95, 2.8)), V((0.3 * s, -1.75, 3.0)), 7), 0.08, METAL, HW, False); crest(epic, V((0.3 * s, -2.1, 2.2)), V((0.7 * s, 0.7, 0.1)), 0.4, 0.13, (0, 0.03, 0), METAL)
    spike(epic, V((0, -2.2, 2.46)), V((0, 0.2, 1)), 0.42, 0.075, HW, METAL, ring=False)
    for k, (a, b) in enumerate(((0.66, 1.0), (0.36, 0.72), (0.02, 0.42))):
        shell(epic, skin, round_(nk0.lerp(nk1, a), nk0.lerp(nk1, b), lambda s: 78 - 14 * s), 5, 16, lambda s, t: 0.07 + 0.09 * (1 - s), 0.05, CLOTH, g=lambda s, t: 0.75 - 0.35 * abs(2 * t - 1), rim=METAL, rw=0.05); c = nk0.lerp(nk1, a + 0.05)
        h = skin.cast(c + NUP * 3, -NUP, 3); crest(epic, h[0] + NUP * 0.1, NUP + Y * 0.5, 0.42, 0.1, (0, 0.05, 0), METAL, None, h[2])
        for s in (1, -1): d = NUP * 0.6 + X * s * 0.8; h = skin.cast(c + d * 3, -d, 3); crest(epic, h[0] + d * 0.09, d + Y * 0.8, 0.3, 0.09, (0, 0.03, 0), METAL, None, h[2])
    for s in (1, -1):
        n = 'L' if s > 0 else 'R'; limb_plate(epic, 'upperarm', 'forearm', n, 0.2, 0.75, CLOTH, METAL, 0.04, 0.3); limb_plate(epic, 'forearm', 'hand', n, 0.25, 0.8, CLOTH, METAL, 0.04, 0.25); limb_plate(epic, 'shin', 'foot', n, 0.25, 0.8, CLOTH, METAL, 0.04, 0.25)
        for q in (0.85, 1.0): h = on(q, 40 * s); plate_on(epic, h[0] + h[1] * 0.05, h[1], Y, 0.26, 0.2, h[2], CLOTH, METAL, 0.05, 0.03)
def dress_protodrake():
    saddle(both, 0.1, LEATHER, DARK); belt(both, 0.5, 0.12, LEATHER, 0.05); h = on(s0, 0); horn(both, bezier(h[0] + h[1] * 0.2, h[0] + V((0, -0.05, 0.4)), h[0] + V((0, -0.1, 0.5)), h[0] + V((0, -0.22, 0.6)), 6), 0.08, FLEECE, h[2], False)
    ir = tset('iron')   # the Ironbound and the Rusted: plates riveted into the hide, runes burning on them
    for t in (0.1, 0.45, 0.8): shell(ir, skin, round_(nk0.lerp(nk1, t), nk0.lerp(nk1, t + 0.26), 84), 4, 16, lambda s, t: 0.09 - 0.05 * s, 0.05, METAL, g=lambda s, t: 0.7 - 0.3 * abs(2 * t - 1), rim=METAL, rw=0.05)
    for s in (1, -1):
        for q, a in ((0.12, 62), (0.8, 58), (0.98, 60)):
            h = on(q, a * s); nn, dn, sd = plate_on(ir, h[0] + h[1] * 0.04, h[1], Y, 0.3, 0.24, h[2], METAL, METAL, 0.05, 0.035, n=6); c = h[0] + h[1] * 0.17
            for e in (1, -1): path(ir, [c + dn * 0.1 * e, c + sd * 0.07 * e, c - dn * 0.03 * e], [0.016, 0.02, 0.016], nn, GEM, h[2], flat=0.6, sides=5, g0=0.9, g1=0.9)
def dress_frostwyrm():
    drakes_seat(both, LEATHER, METAL, 0.55); v_ = tset('vanquisher')   # the Vanquishers': a crown of swept black horns, saronite over shoulder and haunch
    for s in (1, -1):
        for k, (x, ln) in enumerate(((0.1, 0.95), (0.26, 0.75), (0.34, 0.5))): p = V((x * s, -1.75 + 0.06 * k, 2.52 - 0.12 * k)); horn(v_, bezier(p, p + V((0.05 * s, 0.05, 0.3)), p + V((0.14 * s, 0.3, 0.55 * ln)), p + V((0.16 * s, 0.75 * ln, 0.85 * ln)), 7), 0.085, DARK, HW, False)
        for q, a, l1 in ((0.05, 66, 0.42), (0.9, 62, 0.4)):
            h = on(q, a * s); nn, dn, sd = plate_on(v_, h[0] + h[1] * 0.1, h[1] + X * s * 0.4, -Z, l1, 0.34, h[2], CLOTH, METAL, 0.12, 0.04, lambda t: (1.0 - 0.45 * max(0, math.cos(t)), 1.0)); spike(v_, h[0] + h[1] * 0.2, X * s + Z * 0.7, 0.34, 0.07, h[2], METAL)
        n = 'L' if s > 0 else 'R'; limb_plate(v_, 'forearm', 'hand', n, 0.0, 0.8, CLOTH, METAL, 0.05, 0.22)
def dress_netherray():
    saddle(both, 0.4, LEATHER, DARK); scoop(both, s1 - 0.04, 0.3, 0.45, 0.5, LEATHER, DARK, 0.05); under(both, 40, CLOTH, DARK)
def dress_dragonhawk(): saddle(both, 0.2, LEATHER, TRIM); under(both, 70, CLOTH, TRIM); belt(both, 0.5, 0.12)
def dress_alar(): pass      # (Al'ar takes no saddle)
def dress_scourgegryphon(): pass   # (it's built with its own)
def dress_warbear():
    # (Its gear is modelled on it, for the bear of Zul'Aman; the mount's is WoW's own colours for it: brown hide and dark red cloth, no green)
    im = next(i for i in bpy.data.images if i.name.startswith('warbear_kit')); a = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(a); a = a.reshape(-1, 4)
    c = a[:, :3]; hi, lo = c.max(1), c.min(1); green = (c[:, 1] >= hi - 1e-6) & (hi - lo > 0.25 * hi); red = (c[:, 0] >= hi - 1e-6) & (hi - lo > 0.6 * hi)
    for m, k in ((green, (0.62, 0.34, 0.17)), (red, (0.5, 0.075, 0.055))): c[m] = hi[m, None] * np.array(k)
    a[:, :3] = c; im.pixels.foreach_set(a.ravel()); im.update(); im.pack()
def dress_turtle():
    # a seat of crossed logs lashed on the crown of the shell
    h = on(0.5, 0); w = h[2]; c = h[0] - Z * 0.12
    for y in (-0.42, 0.42): tube(both, c + V((-0.42, y, 0.0)), c + V((0.42, y, 0.0)), 0.13, LEATHER, w, sides=8, g0=0.5, g1=0.7)
    for x in (-0.24, 0, 0.24): tube(both, c + V((x, -0.6, 0.14)), c + V((x, 0.6, 0.14)), 0.12, LEATHER, w, sides=8, g0=0.55, g1=0.75)
    for y in (-0.42, 0.42): path(both, [c + V((-0.4, y, 0.14)), c + V((-0.2, y, 0.29)), c + V((0.2, y, 0.29)), c + V((0.4, y, 0.14))], [0.035] * 4, Y, FLEECE, w, sides=6)


# ---- The birds (farbodies.py) ----
def dress_hawkstrider():
    # A gilt saddle of leaves: a pointed one before, two hooked ones behind, red cloth in the seat, a green stone at its back; a cuff with a
    # stone at each ankle. The swift ones': a gilt mask, a round breastplate cut with scrolls and strapped, great plates at the hips.
    w = on(0.5, 0)[2]; saddle(both, 0.1, CLOTH, TRIM); c0_, c1_ = on(s0, 0)[0], on(s1, 0)[0]
    path(both, [c0_ - Z * 0.05, c0_ + V((0, -0.03, 0.1)), c0_ + V((0, -0.08, 0.22)), c0_ + V((0, -0.16, 0.34))], [0.1, 0.14, 0.1, 0.0], Y, TRIM, w, 0.3, 8, 0.5, 0.95); ball(both, c1_ + V((0, 0.05, 0.1)), 0.045, GEM, w, g=0.9)
    for s in (1, -1):
        path(both, [c1_ + V((0.09 * s, 0.0, 0)), c1_ + V((0.13 * s, 0.09, 0.12)), c1_ + V((0.13 * s, 0.13, 0.24)), c1_ + V((0.1 * s, 0.08, 0.36))], [0.06, 0.075, 0.05, 0.0], Y, TRIM, w, 0.4, 7, 0.5, 0.95)
        n = 'L' if s > 0 else 'R'; a, b = K.seg(f'BackLowLeg.{n}'); q = a.lerp(b, 0.86); lw = [(f'BackLowLeg.{n}', 1.0)]; K.lathe(both, a.lerp(b, 0.7), (b - a), [(0, 0.05), (0, 0.075), (0.1, 0.085), (0.17, 0.11), (0.17, 0.06)], TRIM, lw, sides=9); path(both, [q + V((0, -0.05, -0.05)), q + V((0, -0.09, 0.05)), q + V((0, -0.08, 0.14))], [0.05, 0.05, 0.0], Y, TRIM, lw, 0.4, 7, 0.6, 0.95); ball(both, q + V((0, -0.1, 0.02)), 0.035, GEM, lw, (0.8, 0.6, 1.2), g=0.9)
        h = skin.cast(V((2 * s, -0.42, 1.12)), -X * s, 3)
        plate_on(epic, V((0.31 * s, -0.36, 1.12)), X * s + Z * 0.12, Y - Z * 0.35, 0.3, 0.21, [('Torso', 1.0)], TRIM, METAL, 0.09, 0.022, lambda t: (1.0 + 0.12 * math.cos(3 * t), 1.0 + 0.16 * math.cos(2 * t)), n=18)
        for k, (dy, dz, ln) in enumerate(((0.16, 0.06, 0.24), (0.18, -0.08, 0.2), (0.02, 0.16, 0.2))): path(epic, curve(V((0.38 * s, -0.36 + dy * 0.4, 1.12 + dz * 0.5)), V((0.1 * s, dy, dz)), ln, V((0, 0, 0.07)), 5), [0.02, 0.034, 0.03, 0.018, 0.0], X, METAL, [('Torso', 1.0)], 0.6, 6, 0.8, 0.95)
        strap(epic, [V((0.1 * s, -0.9, 1.34)), V((0.24 * s, -0.7, 1.38)), c0_ + X * 0.12 * s], 0.035, TRIM, 0.015, 0.012, 8)
    cw = [('Shoulders', 0.5), ('Torso', 0.5)]; plate_on(epic, V((0, -0.97, 1.2)), V((0, -1, 0.1)), -Z, 0.24, 0.22, cw, TRIM, METAL, 0.07, 0.022, lambda t: (1.0, 1.0 + 0.15 * max(0, math.cos(t))), n=18); gem(epic, V((0, -1.06, 1.3)), V((0, -1, 0.2)), 0.055, cw, False)
    for s in (1, -1): path(epic, [V((0.02 * s, -1.075, 1.1)), V((0.1 * s, -1.06, 1.08)), V((0.14 * s, -1.04, 1.18)), V((0.08 * s, -1.06, 1.24))], [0.0, 0.024, 0.022, 0.0], Y, METAL, cw, 0.6, 6, 0.85, 0.95)
    c = K.seg('Head')[0] + V((0, -0.06, 0.03)); mask(epic, [(0, c.z + 0.1, c.y + 0.1, 0.08, 0.03), (0.4, c.z + 0.125, c.y - 0.05, 0.1, 0.05), (0.75, c.z + 0.12, c.y - 0.18, 0.09, 0.07), (1, c.z + 0.085, c.y - 0.29, 0.03, 0.03)], [(0, 1, TRIM, 0.0), (0.3, 0.42, METAL, 0.008)], HW, -0.09, 12, 6, 0.02)
def dress_rooster():
    # A pale saddle, and a broad brown band buckled round its breast.
    saddle(both, 0.3, FLEECE, LEATHER); shell(both, skin, round_(V((0, -0.62, 1.24)), V((0, -0.58, 1.0)), 180, up=-Y), 5, 26, lambda s, t: 0.105, 0.035, LEATHER, g=0.55, rim=DARK, rw=0.02, closed=True, far=1.0)
    for s in (1, -1): h = skin.cast(V((0.12 * s, -4, 1.1)), Y, 9); box(both, h[0] - Y * 0.145, X, Z, -Y, 0.045, 0.04, 0.012, METAL, [('Torso', 1.0)])
def dress_ravenlord():
    # Gold over the brow, three long gold blades down each wing and a plate at its shoulder, gold cuffs on the shanks; a small dark saddle.
    saddle(both, 0.2, LEATHER, METAL); c = K.seg('Head')[0] + V((0, -0.07, 0.02))
    mask(both, [(0, c.z + 0.12, c.y + 0.12, 0.1, 0.04), (0.45, c.z + 0.155, c.y - 0.05, 0.13, 0.06), (0.8, c.z + 0.13, c.y - 0.19, 0.11, 0.08), (1, c.z + 0.08, c.y - 0.3, 0.05, 0.05)], [(0, 1, TRIM, 0.0), (0.86, 1.02, TRIM, 0.012)], HW, -0.12, 12, 6, 0.025)
    for s in (1, -1):
        n = 'L' if s > 0 else 'R'; W1 = [('Torso', 0.6), ('Shoulders', 0.4)]; plate_on(both, V((0.42 * s, -0.74, 1.22)), X * s + Z * 0.4 - Y * 0.2, -Z, 0.24, 0.14, W1, TRIM, TRIM, 0.06, 0.02, lambda t: (1.0 - 0.45 * max(0, math.cos(t)), 1.0))
        for k in range(3): crest(both, V(((0.47 + 0.03 * k) * s, -0.92 + 0.09 * k, 0.95)), V((0.14 * s, -0.32 + 0.3 * k, -1)), 0.74 - 0.05 * k, 0.07, (0, 0, 0), TRIM, None, W1)
        path(both, [V((0.44 * s, -0.8, 1.1)), V((0.5 * s, -0.88, 0.9)), V((0.5 * s, -0.92, 0.78))], [0.07, 0.09, 0.05], X, TRIM, W1, 0.7, 8, 0.6, 0.9); gem(both, V((0.36 * s, -0.86, 1.3)), V((s, -0.8, 0.2)), 0.04, W1, True)
        a, b = K.seg(f'BackLowLeg.{n}'); K.lathe(both, a.lerp(b, 0.45), (b - a), [(0, 0.05), (0, 0.075), (0.12, 0.085), (0.12, 0.05)], TRIM, [(f'BackLowLeg.{n}', 1.0)], sides=9)


# ---- Horses out of the ordinary, on the shops' own horse ----
CW = [('Torso3', 0.7), ('Torso2', 0.3)]
def skull(part, c, nn, r, w, up=Z):
    """A human skull, as the Scourge hang them on everything."""
    nn = V(nn).normalized(); sd = V(up).cross(nn).normalized(); u = nn.cross(sd)
    ball(part, c, r, FLEECE, w, (0.9, 0.9, 1.0), None, 10, 7, 0.85); box(part, c - u * r * 0.85 + nn * r * 0.3, sd, u, nn, r * 0.45, r * 0.4, r * 0.35, FLEECE, w, 0.8, (0.3, 0.8, 0.6))
    for e in (1, -1): ball(part, c + nn * r * 0.72 + sd * r * 0.36 * e - u * r * 0.08, r * 0.27, DARK, w, g=0.05)
    ball(part, c + nn * r * 0.86 - u * r * 0.42, r * 0.13, DARK, w, g=0.05)
    for k in range(4): path(part, [c + nn * r * 0.68 - u * r * 0.95 + sd * r * (0.15 * k - 0.22), c + nn * r * 0.68 - u * r * 1.25 + sd * r * (0.15 * k - 0.22)], [r * 0.07, r * 0.05], X if abs(nn.x) < 0.7 else Y, FLEECE, w, sides=5, g0=0.95, g1=0.7)
def rags(part, pts, ln, wd, pid, w, seed=1):
    """Long torn strips hung from a line of points (each with which way it faces)."""
    q = random.Random(seed)
    for p, n in pts:
        L = ln * q.uniform(0.55, 1.1); W_ = wd * q.uniform(0.8, 1.25); d = V((0, q.uniform(-0.06, 0.12), -1)); a = p + n * 0.05
        path(part, [a, a + d * L * 0.3 + n * 0.05, a + d * L * 0.65 + n * 0.04, a + d * L], [W_, W_ * 0.95, W_ * 0.55, 0.0], n, pid, w if w else skin.near(p)[2], 0.16, 6, 0.85, 0.25)
def flank(lo, hi, a, n): return [(on(lo + (hi - lo) * k / (n - 1), a * s)[0], X * s) for s in (1, -1) for k in range(n)]
def breast(part, pid, rim, wd=0.84, top=3.02, foot=2.05, bk=1.0, vee=0.3, band=False):
    mask(part, [(0, top, -2.18, wd, bk), (0.5, (top + foot) / 2, -2.2, wd * 0.94, bk * 0.95), (1, foot, -2.0, wd * 0.62, bk * 0.6)], [(0, 1, pid, 0.0), (-0.03, 0.17, rim, 0.03), (0.84, 1.03, rim, 0.03)] + ([(0.42, 0.56, rim, 0.03)] if band else []), CW, vee, 18, 5, 0.06, 2.0)
    for u in (-0.8, -0.4, 0, 0.4, 0.8):
        for z in (top - 0.07, foot + 0.1): x = wd * (1 if z > 2.6 else 0.66) * u; ball(part, V((x, -2.32 + bk * (1 if z > 2.6 else 0.62) * u * u + (0 if z > 2.6 else 0.14), z + vee * abs(u))), 0.04, METAL, CW, g=0.95)
def collar(part, n, pid, rim, A=112):
    for i in range(n):
        t = 0.06 + 0.78 * i / n; shell(part, skin, round_(nk0.lerp(nk1, t), nk0.lerp(nk1, t + 0.6 / n), A), 3, 20, 0.09, 0.06, pid, g=lambda s, t: 0.75 - 0.3 * abs(2 * t - 1), rim=rim, rw=0.045)

def dress_dreadhorse():
    # Barding of heavy plates bound in black iron: a breastplate like a ship's bow, stiff bands up the neck with a rope between, a
    # mask with its eyes alight. The Fiery Warhorse and the Horseman's: red
    # tatters, and the first a horn at brow and nose and iron wings at the cheeks. The Deathchargers': skulls at breast and flank, violet tatters.
    fi, ac, hn = tset('fiery'), tset('acherus'), tset('horns')
    saddle(both, 0.7, LEATHER, DARK); under(both, ragged(96, 6, 0.12), LEATHER, TRIM, n=16); breast(both, METAL, DARK, band=True); collar(both, 3, METAL, DARK); face(-0.1, 0.8, 104, u0=-0.12, off=0.05, narrow=0.5, rim=DARK, part=both); eyes(both, 0.085)
    h = nk0 - (nk1 - nk0) * 0.06; shell(both, skin, round_(h, h + (nk1 - nk0) * 0.08, 118), 2, 22, 0.13, 0.09, TRIM, g=0.7, rim=TRIM, rw=0.05)
    for s in (1, -1):
        P_ = [bit(0.74), hp(0.8, 0.5 * s, -0.35), nk0 + V((0.72 * s, -0.75, -0.2)), on(0.12, 14 * s)[0] + Z * 0.15]; P_[0] = V((abs(P_[0].x) * s, P_[0].y, P_[0].z)); path(both, bezier(*P_, 10), [0.045] * 10, X, CLOTH, [HW] * 2 + [skin.near(p)[2] for p in bezier(*P_, 10)[2:]], sides=6, g0=0.7, g1=0.7)
        ball(both, bit(0.74) * 1 if s > 0 else V((-bit(0.74).x, *bit(0.74)[1:])), 0.07, METAL, HW, (0.5, 1, 1), g=0.9)
    fr = [(V((x, -2.22 + 1.0 * (x / 0.84) ** 2 * 0.62, 2.3 + 0.25 * abs(x))), V((x * 0.6, -1, 0)).normalized()) for x in (-0.55, -0.36, -0.16, 0.05, 0.24, 0.42, 0.58)]
    rags(both, fr, 1.15, 0.15, CLOTH, CW, 3); rags(both, flank(0.0, 0.62, 99, 8), 0.95, 0.15, CLOTH, None, 5); rags(ac, flank(0.62, 0.95, 84, 5), 1.1, 0.14, CLOTH, None, 7); rags(fi, flank(0.62, 0.9, 92, 4), 0.85, 0.15, CLOTH, None, 8)
    p, n = top(0.16); horn(hn, bezier(p, p + UP * 0.25 + HF * 0.1, p + UP * 0.5 + HF * 0.2, p + UP * 0.72 + HF * 0.42, 7), 0.15, METAL, HW, False); p, n = top(0.58); spike(hn, p, UP * 0.8 + HF * 0.5, 0.3, 0.11, HW, METAL, HF * 0.05)
    for s in (1, -1):   # the iron wings behind the eyes
        shell(fi, skin, round_(hp(0.6, 0, 0), hp(0.72, 0, 0), 150, UP), 2, 20, 0.09, 0.05, METAL, g=0.7, rim=DARK, rw=0.05) if s > 0 else None; a = hp(0.2, 0.24 * s, 0.1); path(hn, bezier(a, a - HF * 0.45 + X * 0.22 * s, a - HF * 0.75 + X * 0.4 * s + UP * 0.1, a - HF * 0.8 + X * 0.55 * s + UP * 0.75, 8), [0.1, 0.17, 0.2, 0.19, 0.16, 0.12, 0.07, 0.0], X, DARK, HW, 0.3, 8, 0.7, 0.95); path(hn, bezier(a + X * 0.05 * s, a - HF * 0.4 + X * 0.28 * s, a - HF * 0.62 + X * 0.45 * s + UP * 0.1, a - HF * 0.72 + X * 0.56 * s + UP * 0.45, 6), [0.05, 0.1, 0.12, 0.1, 0.06, 0.0], X, METAL, HW, 0.4, 7, 0.6, 0.9)
    for s in (1, -1):
        horn(ac, bezier(hp(0.42, 0.2 * s, -0.2), hp(0.55, 0.34 * s, -0.25), hp(0.68, 0.42 * s, -0.2), hp(0.8, 0.44 * s, -0.02), 6), 0.075, FLEECE, HW, False); skull(ac, V((0.5 * s, -2.0, 2.6)), V((0.55 * s, -1, 0)), 0.23, CW); h = on(0.62, 74 * s); skull(ac, h[0] + X * s * 0.12, X * s, 0.21, h[2])
        for q in (0.72, 0.9): h = on(q, 34 * s); spike(ac, h[0], h[1] + Y * 0.3, 0.4, 0.09, h[2], FLEECE, ring=False)

def wing(part, s, root, elbow, wrist, pid, w, ln=1.5, n=9, wd=0.13, bony=None, dn=-0.55):
    """A wing half folded along the flank: an arm of two bones, long feathers off it and short ones over them."""
    root, elbow, wrist = (V((p[0] * s, p[1], p[2])) for p in (root, elbow, wrist)); path(part, [root, root.lerp(elbow, 0.6), elbow, elbow.lerp(wrist, 0.5), wrist], [0.13, 0.11, 0.12, 0.09, 0.05], X, bony if bony is not None else pid, w, sides=8, g0=0.6, g1=0.8)
    for row, (k0, L) in enumerate(((0.0, 1.0), (0.05, 0.6))):
        for k in range(n): t = k / (n - 1); p = root.lerp(elbow, 0.35 + 0.65 * t * 2) if t < 0.5 else elbow.lerp(wrist, (t - 0.5) * 2); leaf(part, p + X * s * 0.05 * row, V((0.12 * s, 0.75 + 0.25 * t, dn - 0.55 * (1 - t))), ln * L * (0.65 + 0.35 * t), wd, (0, 0.05, -0.04), pid, w, X * s, 0.15, (0.9, 0.25))

def dress_invincible():
    # The Lich King's: saronite edged with gold over a dead blue hide, a crown of three spikes on the helm, a great skull at the breast, chains
    # of black plaits, horned pauldrons, cuffs with a cold stone at each hoof, and wings of bare bone.
    saddle(both, 1.0, LEATHER, METAL); under(both, ragged(100, 7, 0.15), CLOTH, TRIM, n=18); breast(both, DARK, METAL, 0.86, 3.05, 1.85); collar(both, 4, METAL, TRIM, 116); face(-0.15, 0.62, 108, u0=-0.12, off=0.055, narrow=0.5, rim=TRIM, part=both); eyes(both, 0.09)
    skull(both, V((0, -2.4, 2.75)), V((0, -1, 0)), 0.27, CW); rags(both, flank(0.0, 0.95, 94, 12), 1.05, 0.14, CLOTH, None, 5)
    for x, ln in ((0, 0.85), (0.24, 0.62), (-0.24, 0.62)): p, n = top(0.0); p = p + X * x - UP * 0.4 * abs(x); K.lathe(both, p - UP * 0.05, UP + X * x * 0.8, [(0, 0.13), (0.1, 0.16), (0.2, 0.13)], TRIM, HW, sides=9); spike(both, p + UP * 0.1, UP + X * x * 0.8 - HF * 0.1, ln, 0.1, HW, METAL)
    for f in (0.3, 0.44): p, n = top(f); spike(both, p, UP + HF * 0.3, 0.2, 0.08, HW, TRIM, ring=False)
    for s in (1, -1):
        c = V((0.72 * s, -1.62, 3.12)); w = CW; plate_on(both, c, V((s, -0.4, 0.55)), V((0.3 * s, 0, -1)), 0.44, 0.42, w, METAL, TRIM, 0.14, 0.045)
        for k in range(3): spike(both, c + V((0.08 * s, 0.24 * k - 0.24, 0.12)), V((s, 0.3 * k - 0.4, 0.75)), 0.46, 0.085, w, FLEECE if k == 1 else METAL)
        for k in range(5): a = V((0.24 * s + 0.09 * s * k, -2.15 + 0.13 * k, 3.35 - 0.06 * k)); path(both, [a, a + V((0.02 * s, -0.06, -0.45)), a + V((0.0, -0.03, -0.95 + 0.08 * k))], [0.05, 0.055, 0.03], X, DARK, CW, sides=6, g0=0.5, g1=0.3); ball(both, a + V((0, -0.03, -0.98 + 0.08 * k)), 0.055, TRIM, CW, g=0.9)
        wing(both, s, (0.5, -0.5, 3.15), (0.95, 0.15, 3.95), (1.02, 1.25, 3.7), METAL, [('Torso2', 1.0)], 1.25, 9, 0.08, FLEECE)
        for side_, x, y in (('Front', 0.42, -1.4), ('Back', 0.42, 1.8)):
            n = 'L' if s > 0 else 'R'
    sabatons(both, METAL)
    for x, y, b in ((0.42, -1.72, 'FrontLowerLeg'), (0.42, 1.45, 'BackLowerLeg')):
        for s, n in ((1, 'L'), (-1, 'R')): h = skin.cast(V((x * s, y - 3, 0.5)), Y, 6); h and gem(both, h[0] - Y * 0.13, -Y + Z * 0.2, 0.09, h[2])

def dress_celestial():
    # Armour of violet enamel and gold on a horse of starlight: a crested helm down the neck, a dark collar with a gold crescent, a long
    # pointed drape at each shoulder, a jewelled saddlecloth, wings.
    saddle(both, 0.6, LEATHER, TRIM); under(both, ragged(74, 3, 0.2), CLOTH, TRIM, n=16); face(-0.12, 0.5, 100, u0=-0.1, off=0.05, narrow=0.5, pid=CLOTH, rim=TRIM, part=both)
    for i in range(4): t = 0.38 + 0.17 * i; shell(both, skin, round_(nk0.lerp(nk1, t), nk0.lerp(nk1, t + 0.2), lambda s, i=i: 44 + 8 * i), 4, 14, lambda s, t: 0.1 + 0.05 * (1 - s), 0.05, CLOTH, g=lambda s, t: 0.8 - 0.4 * abs(2 * t - 1), rim=TRIM, rw=0.05)
    h = nk0 + (nk1 - nk0) * 0.02; shell(both, skin, round_(h, h + (nk1 - nk0) * 0.16, 180), 3, 28, 0.08, 0.07, LEATHER, g=0.5, rim=DARK, rw=0.05, closed=True)
    for s in (1, -1): path(both, bezier(V((0.04 * s, -2.3, 2.62)), V((0.45 * s, -2.3, 2.6)), V((0.75 * s, -1.9, 2.85)), V((0.72 * s, -1.45, 3.35)), 9), [0.13, 0.13, 0.12, 0.11, 0.1, 0.085, 0.07, 0.045, 0.0], Y, TRIM, CW, 0.4, 8, 0.7, 0.95)
    gem(both, V((0, -2.38, 2.65)), -Y, 0.12, CW)
    for s in (1, -1):
        for k, (x0, ln) in enumerate(((0.2, 1.05), (0.5, 0.95), (0.76, 0.75))): p = V((x0 * s, -2.12 + 0.95 * (x0 / 0.86) ** 2, 2.62)); n = V((x0 * s, -0.75, 0)).normalized(); plate_on(both, p + V((0, 0, -ln * 0.42)) + n * 0.1, n, -Z, ln * 0.56, 0.2, CW, CLOTH, TRIM, 0.06, 0.035, lambda a: (1.0 - 0.55 * max(0, math.cos(a)), 1.0))
        wing(both, s, (0.48, -0.4, 3.2), (0.9, 0.3, 4.0), (1.0, 1.4, 3.8), GEM, [('Torso2', 1.0)], 1.45, 10, 0.13); h = on(0.8, 40 * s); plate_on(both, h[0] + h[1] * 0.04, h[1], Y - Z * 0.3, 0.44, 0.3, h[2], CLOTH, TRIM, 0.06, 0.035)
    p, n = top(-0.02); crest(both, p, UP - HF * 0.6, 0.55, 0.13, (0, 0.05, 0), CLOTH, TRIM)


# ---- The ordinary ones of two kinds that only had their armoured selves ----
def bareback(g):
    """The Skeletal Horse's: a tasselled saddlecloth over long weed-green rags, a collar of dark pads, a breast harness round a
    great stone, a rein of bone links; its own bones bare at shoulder and thigh."""
    globals().update({k: v for k, v in g.items() if not k.startswith('__')})
    saddle(plain, 0.9, CLOTH, CLOTH); under(plain, 54, CLOTH, FLEECE, 0.1, 0.66)
    rags(plain, [(on(0.2 + 0.4 * k / 5, 60 * s)[0], X * s) for s in (1, -1) for k in range(6)], 1.0, 0.13, TRIM, None, 4)
    for s in (1, -1):
        for k in range(7): h = on(0.13 + 0.5 * k / 6, 52 * s); spike(plain, h[0] + h[1] * 0.1, -Z + X * s * 0.25, 0.2, 0.05, h[2], FLEECE, ring=False)
        q = lambda y, z, s=s: skin.cast(V((3 * s, y, z)), -X * s, 4)   # the shoulder blade and the thigh
        for pts, r in (([(-0.72, 3.3), (-0.9, 2.95), (-1.1, 2.55), (-1.3, 2.15), (-1.36, 1.8)], (0.16, 0.23, 0.2, 0.15, 0.12)), ([(0.75, 3.05), (0.95, 2.75), (1.15, 2.4), (1.4, 2.05), (1.7, 1.7)], (0.13, 0.21, 0.2, 0.15, 0.12))):
            H_ = [q(*p) or skin.near(V((0.42 * s, *p))) for p in pts]; path(plain, [h[0] + X * s * 0.03 for h in H_], r, X, FLEECE, [h[2] for h in H_], 0.45, 9, 0.95, 0.65)
        for pts, r, b in ((((0.42, -1.3, 2.25), (0.42, -1.35, 1.75), (0.42, -1.4, 1.28)), (0.31, 0.25, 0.165), 'FrontLowerLeg'), (((0.42, 1.15, 2.25), (0.42, 1.45, 1.8), (0.42, 1.8, 1.42)), (0.35, 0.28, 0.165), 'BackLowerLeg')):
            P_ = [V((x * s, y, z)) for x, y, z in pts]; path(plain, P_, r, X, FLEECE, [skin.near(P_[0])[2], skin.near(P_[1])[2], [(b + ('.L' if s > 0 else '.R'), 1.0)]], sides=10, g0=0.9, g1=0.7)
        e = hp(-0.02, 0.17 * s, 0.17); leaf(plain, e, UP * 1.0 - HF * 0.25 + X * 0.35 * s, 0.5, 0.12, HF * 0.05, LEATHER, HW, HF, 0.3, (0.3, 0.8))   # an ear
    for a in range(-100, 101, 40):   # the collar's pads
        o = nk0.lerp(nk1, 0.1); d = NUP * math.cos(rad(a)) + X * math.sin(rad(a)); h = skin.cast(o + d * 3, -d, 3)
        if h: plate_on(plain, h[0] + d * 0.12, d, (nk1 - nk0).normalized() + X.cross(d) * 0.0, 0.26, 0.2, h[2], LEATHER, METAL, 0.05, 0.035, lambda a: (1 / max(abs(math.cos(a)), abs(math.sin(a)), 0.72),) * 2); gem(plain, h[0] + d * 0.2, d, 0.045, h[2])
    shell(plain, skin, round_(ch0 + Z * 0.0, ch1 + Z * 0.1, 50, up=-Y, S=lambda t: (0.05, 1.05 - 0.6 * abs(2 * t - 1) ** 1.3)), 9, 14, lambda s, t: U * (0.12 + 0.07 * (1 - abs(2 * t - 1))), U * 0.06, METAL, g=lambda s, t: 0.8 - 0.35 * abs(2 * t - 1), rim=LEATHER, rw=U * 0.07, far=3.0, out=True)
    h = skin.cast(ch0.lerp(ch1, 0.36), -Y, 3); gem(plain, h[0] - Y * 0.27, -Y, 0.17, h[2])
    for s in (1, -1):   # the rein of links
        b0 = bit(0.7); b0 = V((abs(b0.x) * s, b0.y, b0.z)) + X * s * 0.05; gem(plain, b0 + X * s * 0.04, X * s, 0.09, HW); L = bezier(b0, V((0.4 * s, -2.75, 3.0)), V((0.75 * s, -2.1, 2.7)), on(0.05, 40 * s)[0] + X * s * 0.1, 19)
        for i in range(18):
            c = L[i].lerp(L[i + 1], 0.5); d = (L[i + 1] - L[i]).normalized(); e = d.cross(X if i % 2 else Z).normalized(); w = HW if i < 5 else skin.near(c)[2]; path(plain, [c + d * math.cos(k * TAU / 7) * 0.105 + e * math.sin(k * TAU / 7) * 0.065 for k in range(8)], [0.03] * 8, d.cross(e), FLEECE, w, sides=4, g0=0.85, g1=0.85, cap=False)

def kodostraps(g):
    """The ordinary kodo's: a pad on the hump, broad dark straps before and behind it meeting in a gilt boss, a head-stall over brow and nose."""
    globals().update({k: v for k, v in g.items() if not k.startswith('__')})
    saddle(plain, 0.1, CLOTH, LEATHER); under(plain, 40, CLOTH, LEATHER, 0.0, 0.46, 10); belt(plain, 0.02, 0.3, LEATHER, 0.06); belt(plain, 0.44, 0.24, LEATHER, 0.06)
    for f, A in ((0.12, 128), (0.62, 104)): shell(plain, skin, round_(hp(f - 0.05, 0, 0), hp(f + 0.05, 0, 0), A, UP), 3, 26, 0.1, 0.07, LEATHER, g=0.5, rim=None, far=6)
    for s in (1, -1):
        L = []
        for t in range(9):
            q = V((0.9 * s, -3.2, 1.7)).lerp(V((1.0 * s, -1.75, 2.5)), t / 8); h = skin.cast(q + X * s * 3, -X * s, 5) or skin.near(q); L.append(h)
        path(plain, [h[0] + h[1] * 0.06 for h in L], [0.12] * 9, X, LEATHER, [h[2] for h in L], 0.4, 7, 0.5, 0.5)
        for h in (L[8], on(0.04, 60 * s), on(0.46, 60 * s), L[0]): ball(plain, h[0] + h[1] * 0.13, 0.16, TRIM, h[2], (0.6, 1, 1), None, 10, 7, 0.9)
    # The nose's horn: a thick post forked at the top on the common ones, one great curved horn on the war ones; the body's own is cut down under either.
    for o in bpy.data.objects:
        if o.type == 'MESH' and not o.name.startswith('tack'):
            M, I = o.matrix_world, o.matrix_world.inverted()
            for v in o.data.vertices:
                c = M @ v.co
                if abs(c.x) < 0.4 and c.y < -4.7 and c.z > 1.8: v.co = I @ V((c.x * 0.4, -5.0, 1.5))
    hn, fk = tset('horn'), tset('fork'); q = V((0, -5.12, 1.6))
    horn(hn, bezier(q, q + V((0, -0.35, 0.35)), q + V((0, -0.62, 0.95)), q + V((0, -0.42, 2.05)), 10), 0.31, SPARE, HW, False)
    path(fk, [q - Z * 0.1, q + V((0, -0.12, 0.3)), q + V((0, -0.2, 0.62))], [0.25, 0.2, 0.2], X, SPARE, HW, sides=9, g0=0.4, g1=0.65)
    for s in (1, -1): horn(fk, bezier(q + V((0, -0.18, 0.5)), q + V((0.2 * s, -0.24, 0.72)), q + V((0.42 * s, -0.3, 0.85)), q + V((0.4 * s, -0.36, 1.4)), 8), 0.17, SPARE, HW, False)
    for s in (1, -1):
        L = [on(0.05 + 0.4 * k / 8, 44 * s) for k in range(9)]; path(plain, [h[0] + h[1] * 0.08 for h in L], [0.11] * 9, X, LEATHER, [h[2] for h in L], 0.4, 7, 0.5, 0.5)
