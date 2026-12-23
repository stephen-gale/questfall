# The zhevra, the Barrens' unicorn zebra, in the broad Vanilla WoW style, on the rig of Quaternius's Ultimate Animated
# Animals horse (KayKit has no quadruped rig; the pack's horse has the right skeleton and every clip it needs: Idle, Walk,
# Gallop, Attack_Headbutt, the hit reactions and Death). Its armature and all thirteen clips kept; its faceted mesh set
# aside, and a new smooth body grown round the bones from soft blobs (metaballs, as the stag). What the census's five
# pictures share, and what must read at phone distance: a stocky striped horse, cream with red-brown stripes that turn
# with the body (upright on the barrel, across the neck, round the haunches); one ridged tan horn thrust forward from the
# brow; a tall, shaggy, dark red-brown mane from the forelock to the withers; a tuft under the chin and a shaggy bib down
# the chest; dark stockings to above the knee on heavy hooves; a dark muzzle and a long dark tail.
# Skinned with bone-heat weights (the body) or by the nearest skin (mane, tufts), smooth-shaded, and painted through
# masks and positions baked in Cycles with the palette laid on in numpy.
#
#   pip install bpy pillow numpy   (Python 3.11; Blender 5.0 as a module, Cycles on the CPU)
#   python scripts/blender/zhevra.py <Horse.gltf> <out dir>
# writes <out>/zhevra.glb, zhevra.blend, zhevra_texture.png and zhevra-variant-a/b_texture.png.
import bpy, bmesh, math, random, sys, os
import numpy as np
from mathutils import Vector, Matrix, Quaternion
from mathutils.bvhtree import BVHTree

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT = args[0], os.path.abspath(args[1])  # (absolute: a relative texture path is lost on export)
STAGE = os.environ.get('STAGE', 'all')
os.makedirs(OUT, exist_ok=True)
R = random.Random(11)
V = Vector
X, Y, Z = V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1))

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=SRC)
for o in list(bpy.data.objects):
    if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
rig = bpy.data.objects['AnimalArmature']; rig.name = 'Zhevra_Rig'
for a in bpy.data.actions: a.use_fake_user = True
rig.animation_data_create(); rig.animation_data.action = None
for pb in rig.pose.bones: pb.location = (0, 0, 0); pb.rotation_quaternion = (1, 0, 0, 0); pb.rotation_euler = (0, 0, 0); pb.scale = (1, 1, 1)
bpy.context.view_layer.update()
# The pack's mesh goes into a hidden collection (kept, not used).
gone = bpy.data.collections.new('removed-original-parts'); scene.collection.children.link(gone)
for n in ('Horse',):
    o = bpy.data.objects[n]
    for c in o.users_collection: c.objects.unlink(o)
    gone.objects.link(o)
gone.hide_viewport = gone.hide_render = True


B = {b.name: (rig.matrix_world @ b.head_local, rig.matrix_world @ b.tail_local) for b in rig.data.bones}
H = B['Head'][0]
HF = V((0, -0.72, -0.69)).normalized()  # along the head: forward and down (the rig's own head bone is a stub)
UP = HF.cross(X).normalized()
if UP.z < 0: UP = -UP
HS = 1.18  # the head drawn a size up, to read at phone distance
def hp(f, x, u): return H + (HF * f + X * x + UP * u) * HS
def along(d): return V((0, 1, 0)).rotation_difference(d.normalized())  # (an ellipsoid's long axis, its local Y, laid along d)
HQ = along(HF)

# ---- 1. The body: metaballs round the bones --------------------------------------------------------------------------
def family(name, res=0.03):
    mb = bpy.data.metaballs.new(name); mb.resolution = res; mb.render_resolution = res; mb.threshold = 0.6
    o = bpy.data.objects.new(name, mb); scene.collection.objects.link(o); return mb, o
def blob(mb, c, r, sx=1, sy=1, sz=1, rot=None, neg=False):
    e = mb.elements.new(type='ELLIPSOID'); e.co = c; e.radius = r / 0.58; e.size_x, e.size_y, e.size_z = sx, sy, sz
    e.stiffness = 2.0
    if rot is not None: e.rotation = rot
    if neg: e.use_negative = True
    return e
def tube(mb, a, b, ra, rb, n=6, sx=1.0):
    n = max(n, math.ceil((b - a).length / (min(ra, rb) * 0.55)) + 1)  # (close enough to run together, not beads)
    for i in range(n):
        t = i / (n - 1); blob(mb, a.lerp(b, t), ra + (rb - ra) * t, sx, 1, 1)
mb, mbo = family('ZhevraBody')
# Trunk: heavy round haunches, a short level back, a deep barrel and chest, the withers a little above the rump.
blob(mb, V((0, 1.12, 2.92)), 0.6, 1.0, 1.0, 0.92)
blob(mb, V((0, 0.5, 2.76)), 0.62, 1.0, 1.15, 0.95)
blob(mb, V((0, -0.2, 2.7)), 0.66, 0.98, 1.1, 1.0)
blob(mb, V((0, -0.95, 2.74)), 0.66, 0.92, 0.95, 1.05)
blob(mb, V((0, -1.1, 3.16)), 0.34, 0.85, 1.5, 0.8)  # the withers
blob(mb, V((0, -1.55, 2.5)), 0.4, 1.0, 0.9, 1.05)  # the brisket
# The neck: thick and arched, carried up and forward, flattened sideways.
tube(mb, V((0, -1.4, 3.0)), V((0, -2.36, 4.1)), 0.5, 0.29, 8, sx=0.72)
blob(mb, V((0, -1.75, 3.62)), 0.3, 0.6, 1.0, 1.0)  # (the crest's arch)
for s in (1, -1):
    # Forelegs: the shoulder's mass, a strong forearm, a knobbly knee, a sturdy cannon, a feathered fetlock.
    blob(mb, V((0.31 * s, -1.18, 2.55)), 0.44, 0.72, 1.0, 1.35)
    tube(mb, V((0.4 * s, -1.33, 2.1)), V((0.42 * s, -1.4, 1.3)), 0.24, 0.15, 6)
    blob(mb, V((0.42 * s, -1.41, 1.2)), 0.16)
    tube(mb, V((0.42 * s, -1.4, 1.12)), V((0.42 * s, -1.34, 0.42)), 0.125, 0.125, 6)
    blob(mb, V((0.42 * s, -1.35, 0.32)), 0.165, 1, 1.05, 0.9)
    tube(mb, V((0.42 * s, -1.37, 0.28)), V((0.42 * s, -1.44, 0.14)), 0.15, 0.17, 3)
    # Hind legs: a deep round haunch, the gaskin back to the hock, the cannon straight down.
    blob(mb, V((0.34 * s, 1.1, 2.6)), 0.54, 0.75, 1.1, 1.25)
    tube(mb, V((0.4 * s, 1.08, 2.1)), V((0.42 * s, 1.8, 1.45)), 0.31, 0.16, 6)
    blob(mb, V((0.42 * s, 1.84, 1.38)), 0.155, 1, 1.15, 1.1)
    tube(mb, V((0.42 * s, 1.83, 1.3)), V((0.42 * s, 1.8, 0.42)), 0.13, 0.125, 6)
    blob(mb, V((0.42 * s, 1.79, 0.32)), 0.165, 1, 1.05, 0.9)
    tube(mb, V((0.42 * s, 1.77, 0.28)), V((0.42 * s, 1.7, 0.14)), 0.15, 0.17, 3)
# Head: a horse's: a deep round jowl, a long straight nose, a square soft muzzle.
blob(mb, hp(0.02, 0, 0.0), 0.29 * HS, 0.85, 1.15, 0.95, rot=HQ)  # the crown
blob(mb, hp(0.3, 0, 0.05), 0.24 * HS, 0.88, 1.4, 0.9, rot=HQ)  # the brow
for s in (1, -1): blob(mb, hp(0.24, 0.1 * s, -0.14), 0.23 * HS, 0.7, 1.1, 1.0, rot=HQ)  # the jowls
blob(mb, hp(0.68, 0, -0.02), 0.18 * HS, 0.85, 2.0, 0.95, rot=HQ)  # the nose
blob(mb, hp(1.02, 0, -0.06), 0.175 * HS, 0.95, 1.05, 0.95, rot=HQ)  # the muzzle
blob(mb, hp(0.62, 0, -0.19), 0.13 * HS, 0.85, 2.4, 0.8, rot=HQ)  # the lower jaw
blob(mb, hp(0.96, 0, -0.2), 0.11 * HS)  # the chin
bpy.context.view_layer.update()

def to_mesh(o, name):
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    me.name = name; ob = bpy.data.objects.new(name, me); scene.collection.objects.link(ob)
    return ob
body = to_mesh(mbo, 'zhevra_body'); bpy.data.objects.remove(mbo)
def tidy(o, voxel, ratio):
    bpy.context.view_layer.objects.active = o
    m = o.modifiers.new('Remesh', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = voxel
    bpy.ops.object.modifier_apply(modifier=m.name)
    m = o.modifiers.new('Smooth', 'SMOOTH'); m.factor = 0.5; m.iterations = 3
    bpy.ops.object.modifier_apply(modifier=m.name)
    m = o.modifiers.new('Decimate', 'DECIMATE'); m.ratio = ratio
    bpy.ops.object.modifier_apply(modifier=m.name)
    for p in o.data.polygons: p.use_smooth = True
tidy(body, 0.028, float(os.environ.get('DECIM', 0.04)))
def tris(o): return sum(len(p.vertices) - 2 for p in o.data.polygons)
print('BODY tris', tris(body))

# ---- 2. Skin: bone-heat weights on the body (IK targets and pole targets kept out) ---------------------------------
NODEF = [b for b in rig.data.bones if b.name.startswith(('PoleTarget', 'IK'))]
for b in NODEF: b.use_deform = False
for o in bpy.data.objects: o.select_set(False)
body.select_set(True); rig.select_set(True); bpy.context.view_layer.objects.active = rig
bpy.ops.object.parent_set(type='ARMATURE_AUTO')
for b in NODEF: b.use_deform = True
if not body.vertex_groups: raise SystemExit('bone heat failed')
bpy.context.view_layer.objects.active = body; body.select_set(True)
bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL', limit=4)
bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
me = body.data
gname = {g.index: g.name for g in body.vertex_groups}

# ---- 3. The parts: mane, tufts, tail, horn, ears, eyes, hooves --------------------------------------------------
bm0 = bmesh.new(); bm0.from_mesh(me); bm0.verts.ensure_lookup_table(); bm0.faces.ensure_lookup_table()
bvh = BVHTree.FromBMesh(bm0)
def face_weights(fi, hit):
    f = bm0.faces[fi]; acc = {}
    for v in f.verts:
        d = max(1e-4, (v.co - hit).length)
        for g in me.vertices[v.index].groups: acc[g.group] = acc.get(g.group, 0) + g.weight / d
    best = sorted(acc.items(), key=lambda kv: -kv[1])[:4]; tot = sum(w for _, w in best)
    return [(gname[g], w / tot) for g, w in best]
def cast(o, d):
    hit, n, fi, _ = bvh.ray_cast(o, d.normalized())
    return (hit, n, fi) if hit is not None else None

# Part ids painted in the mask
FUR, HORN, HOOF, NOSE, EYE, SHINE, EARIN, MANE = range(8)
NPART = 10.0
class Part:
    def __init__(self, name):
        self.name = name; self.verts = []; self.faces = []; self.wts = []; self.pid = []; self.g = []
    def _v(self, p, w, pid, g):
        self.verts.append(p); self.wts.append(w); self.pid.append(pid); self.g.append(g); return len(self.verts) - 1
    def path(self, pts, radii, nref, pid, weights, flat=1.0, sides=7, g0=0.0, g1=1.0):
        """A tube along the points, its cross-section an ellipse (flat = thickness / width, the thin way along nref);
        a radius of 0 at the end closes it to a point. g runs g0 to g1 along it."""
        rings = []; n = len(pts)
        for i, (p, r) in enumerate(zip(pts, radii)):
            t = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized()
            side = nref.cross(t)
            if side.length < 1e-4: side = t.orthogonal()
            side.normalize(); nn = t.cross(side).normalized()
            g = g0 + (g1 - g0) * i / (n - 1)
            if r <= 1e-5: rings.append([self._v(p, weights, pid, g)]); continue
            rings.append([self._v(p + side * math.cos(a * 2 * math.pi / sides) * r + nn * math.sin(a * 2 * math.pi / sides) * r * flat, weights, pid, g) for a in range(sides)])
        for a, b in zip(rings, rings[1:]):
            if len(b) == 1:
                for i in range(sides): self.faces.append((a[i], a[(i + 1) % sides], b[0]))
            else:
                for i in range(sides): j = (i + 1) % sides; self.faces.append((a[i], a[j], b[j], b[i]))
        if len(rings[0]) > 1: self.faces.append(tuple(reversed(rings[0])))
    def ball(self, c, r, pid, weights, sq=(1, 1, 1), rot=None, seg=10, ring=7):
        st = len(self.verts); q = rot or Quaternion()
        def P(x, y, z): return c + q @ V((x * r * sq[0], y * r * sq[1], z * r * sq[2]))
        for i in range(1, ring):
            th = math.pi * i / ring
            for j in range(seg):
                ph = 2 * math.pi * j / seg
                self._v(P(math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)), weights, pid, 0.5)
        top = self._v(P(0, 0, 1), weights, pid, 0.5); bot = self._v(P(0, 0, -1), weights, pid, 0.5)
        for i in range(ring - 2):
            for j in range(seg):
                a = st + i * seg + j; b = st + i * seg + (j + 1) % seg
                self.faces.append((a, b, b + seg, a + seg))
        for j in range(seg):
            self.faces.append((top, st + (j + 1) % seg, st + j))
            l = st + (ring - 2) * seg; self.faces.append((bot, l + j, l + (j + 1) % seg))
    def build(self):
        m = bpy.data.meshes.new(self.name); m.from_pydata([tuple(v) for v in self.verts], [], self.faces)
        m.validate(); o = bpy.data.objects.new(self.name, m); scene.collection.objects.link(o)
        for vi, ws in enumerate(self.wts):
            for g, w in ws:
                vg = o.vertex_groups.get(g) or o.vertex_groups.new(name=g); vg.add([vi], w, 'REPLACE')
        a = m.attributes.new('pid', 'FLOAT', 'POINT'); a.data.foreach_set('value', [float(x) for x in self.pid])
        a = m.attributes.new('grad', 'FLOAT', 'POINT'); a.data.foreach_set('value', [float(x) for x in self.g])
        md = o.modifiers.new('Armature', 'ARMATURE'); md.object = rig; o.parent = rig
        for p in m.polygons: p.use_smooth = True
        return o

HEADW = [('Head', 1.0)]
hair = Part('zhevra_hair'); bits = Part('zhevra_bits')
def curve(base, d, length, curl, n=5):
    d = d.normalized(); return [base + d * (length * t) + curl * (length * t * t) for t in (i / (n - 1) for i in range(n))]
def skin_at(p):
    """The nearest skin's weights (the hair moves with what it grows from)."""
    hit, n, fi, _ = bvh.find_nearest(p); return hit, n, face_weights(fi, hit)
def lock(base, d, ln, r, curl, w, nref=X, flat=0.45, n=5):
    """One thick, flattened lock of hair: fat in the middle, closing to a point."""
    prof = [0.75, 1.0, 0.9, 0.55, 0.0] if n == 5 else [0.75, 1.0, 1.0, 0.8, 0.5, 0.0]
    hair.path(curve(base, d, ln, curl, n), [r * k for k in prof], nref, MANE, w, flat=flat, sides=6)

# The mane: thick upstanding locks along the crest from the poll to the withers, overlapping, tips falling back,
# uneven, so its edge is ragged against the sky.
CREST = [hp(-0.1, 0, 0.26), V((0, -2.05, 4.16)), V((0, -1.7, 3.86)), V((0, -1.36, 3.6)), V((0, -1.0, 3.44))]
def crest(t):
    t *= len(CREST) - 1; i = min(int(t), len(CREST) - 2); return CREST[i].lerp(CREST[i + 1], t - i)
for k in range(13):
    t = k / 12; p = crest(t); q = crest(min(1, t + 0.02)) - crest(max(0, t - 0.02)); q.normalize()
    out = V((0, q.z, -q.y)); out = out if out.z > 0 else -out  # square to the crest, up
    hit, _, w = skin_at(p)
    size = 0.62 + 0.38 * math.sin(math.pi * min(1, 0.15 + t * 0.95))
    lock(hit - out * 0.12, out + q * R.uniform(0.3, 0.7) + X * (0.16 * (-1) ** k), size * R.uniform(0.85, 1.12), 0.2 * size, q * 0.45, w)
# The forelock, over the brow and behind the horn.
for s in (0.6, -0.6): lock(hp(-0.04, 0.05 * s, 0.24), HF * 0.7 + UP * 0.45 + X * 0.35 * s, 0.4, 0.1, -UP * 0.4, HEADW)
# The chin's tuft.
for x, ln in ((0.0, 0.46), (0.06, 0.34), (-0.06, 0.36)):
    lock(hp(0.86, x, -0.22), -Z + Y * 0.12 + X * x, ln, 0.095, Y * 0.2, HEADW)
# The bib: shaggy locks down the throat and the front of the chest.
for k in range(9):
    t = k / 8; p = V((0, -2.5, 3.5)).lerp(V((0, -2.02, 2.3)), t); x = (0.0, 0.11, -0.11)[k % 3]
    h = cast(p + X * x - Y * 0.6, Y)
    if h: lock(h[0] + Y * 0.08, -Z * 0.9 - Y * 0.42, 0.42 + 0.22 * math.sin(math.pi * t), 0.12, Y * 0.25 - Z * 0.1, face_weights(h[2], h[0]))
# The tail: a dock of its own hair on the rig's tail bones, spreading, then drawn to a point.
TB = [f'Tail{i}' for i in range(1, 8)]
tp = [B[b][0] for b in TB] + [B['Tail7'][1]]
for x, rr in ((0.0, 1.0), (0.07, 0.72), (-0.07, 0.72)):
    n = 7 if x == 0 else 6
    st = len(hair.verts)
    hair.path([tp[i] + X * x * min(1, i / 2) + Y * (0.0 if x == 0 else 0.05) for i in range(1 if x else 0, n + 1)],
              [r * rr for r in ([0.13, 0.13, 0.16, 0.2, 0.21, 0.18, 0.12, 0.0] if x == 0 else [0.13, 0.16, 0.2, 0.19, 0.12, 0.0])], Y, MANE, None, flat=0.75, sides=7)
    for vi in range(st, len(hair.verts)):
        p = hair.verts[vi]; ds = sorted(((p - (B[b][0] + B[b][1]) / 2).length, b) for b in TB)[:2]
        a, b = 1 / (ds[0][0] ** 2 + 1e-3), 1 / (ds[1][0] ** 2 + 1e-3); hair.wts[vi] = [(ds[0][1], a / (a + b)), (ds[1][1], b / (a + b))]

# The horn: from the brow between the eyes, forward and a little up, stout, ringed with ridges.
hb = hp(0.2, 0, 0.17); hd = (HF * 0.72 + UP * 0.75).normalized()
N_R = 15; pts = [hb + hd * (0.98 * i / (N_R - 1)) + UP * (0.07 * (i / (N_R - 1)) ** 2) for i in range(N_R)]
bits.path(pts, [0.125 * (1 - i / (N_R - 1)) ** 0.75 * (1.12 if i % 2 else 0.9) for i in range(N_R - 1)] + [0.0], X, HORN, HEADW, sides=9)
# Ears: upright, leaf-shaped, the opening to the front.
for s in (1, -1):
    pts = curve(hp(-0.04, 0.15 * s, 0.2), X * s * 0.35 + Z * 0.95 + Y * 0.05, 0.44, V((0, 0, 0)), 6)
    bits.path(pts, [0.06, 0.1, 0.115, 0.1, 0.06, 0.0], HF, EARIN, HEADW, flat=0.4, sides=8)
EYES = []
for s in (1, -1):
    d = (X * s * 0.9 + HF * 0.25 + UP * 0.2).normalized()
    h = cast(hp(0.34, 0.1 * s, 0.06) + d * 0.8, -d)
    if h:
        c = h[0] - h[1] * 0.02; EYES.append(c)
        bits.ball(c, 0.075, EYE, HEADW, sq=(0.7, 1.15, 0.9), rot=along(HF))
        bits.ball(c + (h[1] * 0.8 + UP * 0.4 + HF * 0.3).normalized() * 0.055, 0.015, SHINE, HEADW, seg=6, ring=4)
# Nostrils.
for s in (1, -1):
    h = cast(hp(1.12, 0.09 * s, 0.6), -UP)
    if h: bits.ball(h[0], 0.04, NOSE, HEADW, sq=(0.8, 1.3, 0.5), rot=HQ, seg=8, ring=5)
# Hooves: one broad flared bell under each leg.
for (y, bone) in ((-1.47, 'FF'), (1.67, 'FFB')):
    for s in (1, -1):
        w = [(f'{bone}.{"L" if s > 0 else "R"}', 1.0)]; c = V((0.42 * s, y, 0))
        bits.path([c + V((0, 0.03, 0.27)), c + V((0, 0.0, 0.14)), c + V((0, -0.04, 0.0))], [0.165, 0.19, 0.235], Y, HOOF, w, flat=1.1, sides=12)
        bits.faces.append(tuple(range(len(bits.verts) - 12, len(bits.verts))))
ho = hair.build(); bo = bits.build()
print('PARTS tris hair', tris(ho), 'bits', tris(bo))

if STAGE == 'body':
    bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/zhevra_stage.blend'); sys.exit(0)

# ---- 4. Paint: masks and positions baked in Cycles, the palettes laid on them in numpy -----------------------------
# mask: R = part, G = legs, B = root to tip (hair, horn); mask2: R = muzzle, G = the ears' insides, B = round the eyes
LEGB = ('Front', 'BackLeg', 'BackUpper', 'BackLower', 'FF', 'FFB')
def dom(o, v):
    gn = {g.index: g.name for g in o.vertex_groups}
    return gn[max(v.groups, key=lambda g: g.weight).group] if v.groups else ''
def layer(o, name): return o.data.color_attributes.new(name, 'FLOAT_COLOR', 'CORNER')
def clamp(x): return max(0.0, min(1.0, x))
m1, m2 = layer(body, 'mask'), layer(body, 'mask2')
for p in body.data.polygons:
    for li in p.loop_indices:
        v = body.data.vertices[body.data.loops[li].vertex_index]; co = v.co; b = dom(body, v)
        leg = 1.0 if b.startswith(LEGB) or co.z < 1.6 else 0.0
        f = (co - H).dot(HF) / HS
        mz = clamp((f - 0.72) / 0.2) if co.y < -2.6 else 0.0
        ey = max([clamp((0.17 - (co - e).length) / 0.06) for e in EYES] or [0])
        m1.data[li].color = (FUR / NPART, leg, 0, 1); m2.data[li].color = (mz, 0, ey, 1)
for o in (ho, bo):
    m1, m2 = layer(o, 'mask'), layer(o, 'mask2'); pa = o.data.attributes['pid'].data; ga = o.data.attributes['grad'].data
    for p in o.data.polygons:
        for li in p.loop_indices:
            vi = o.data.loops[li].vertex_index; pv = round(pa[vi].value)
            m1.data[li].color = (pv / NPART, 0, ga[vi].value, 1)
            m2.data[li].color = (0, 1.0 if pv == EARIN and p.normal.dot(HF) > 0.2 else 0.0, 0, 1)
parts = [body, ho, bo]
mat = bpy.data.materials.new('zhevra'); mat.use_nodes = True
for o in parts:
    o.data.materials.clear(); o.data.materials.append(mat)
for o in bpy.data.objects: o.select_set(False)
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = body
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.003, area_weight=0.0, scale_to_bounds=False)
bpy.ops.uv.pack_islands(margin=0.003, rotate=True)
bpy.ops.object.mode_set(mode='OBJECT')

rig.data.pose_position = 'REST'; bpy.context.view_layer.update()
RES = 1024
scene.render.engine = 'CYCLES'; scene.cycles.device = 'CPU'; scene.cycles.samples = 4
def bake_img(name):
    im = bpy.data.images.new(name, RES, RES, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; return im
imgs = {k: bake_img(k) for k in ('mask', 'mask2', 'detail', 'pos', 'ao')}
def graph(m, which):
    nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; Lk = nt.links.new
    em = N('ShaderNodeEmission'); Lk(em.outputs[0], N('ShaderNodeOutputMaterial').inputs['Surface'])
    if which in ('mask', 'mask2'):
        a = N('ShaderNodeAttribute'); a.attribute_name = which; Lk(a.outputs['Color'], em.inputs[0])
    elif which == 'detail':
        # Coat strokes: noise drawn out along the body (R) and down the legs (G); B = which way the surface faces (up).
        tc = N('ShaderNodeTexCoord'); comb = N('ShaderNodeCombineColor')
        for ch, sc in ((0, (14, 2.4, 14)), (1, (14, 14, 2.4))):
            mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = sc; Lk(tc.outputs['Object'], mp.inputs['Vector'])
            nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.4; nz.inputs['Detail'].default_value = 4; nz.inputs['Roughness'].default_value = 0.6
            Lk(mp.outputs['Vector'], nz.inputs['Vector']); Lk(nz.outputs['Fac'], comb.inputs[ch])
        geo = N('ShaderNodeNewGeometry'); sep = N('ShaderNodeSeparateXYZ'); Lk(geo.outputs['Normal'], sep.inputs[0])
        ma = N('ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; ma.inputs[1].default_value = 0.5; ma.inputs[2].default_value = 0.5
        Lk(sep.outputs['Z'], ma.inputs[0]); Lk(ma.outputs[0], comb.inputs[2]); Lk(comb.outputs[0], em.inputs[0])
    elif which == 'pos':
        tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Location'].default_value = (0.5, 0.5, 0.0)
        mp.inputs['Scale'].default_value = (0.1, 0.1, 0.1)
        Lk(tc.outputs['Object'], mp.inputs['Vector']); Lk(mp.outputs['Vector'], em.inputs[0])
    t = N('ShaderNodeTexImage'); t.image = imgs[which]; nt.nodes.active = t
for o in bpy.data.objects: o.select_set(o in parts)
bpy.context.view_layer.objects.active = body
scene.render.bake.margin = 6
for which in ('mask', 'mask2', 'detail', 'pos'):
    graph(mat, which); bpy.ops.object.bake(type='EMIT')
for n in mat.node_tree.nodes:
    if n.type == 'TEX_IMAGE': n.image = imgs['ao']
scene.cycles.samples = 48
bpy.ops.object.bake(type='AO')
rig.data.pose_position = 'POSE'
def px(k): return np.array(imgs[k].pixels[:], dtype=np.float32).reshape(RES, RES, 4)
M, M2, D, P3, AO = px('mask'), px('mask2'), px('detail'), px('pos'), px('ao')[..., 0]
def box(x, r=3):
    k = np.ones(2 * r + 1, np.float32) / (2 * r + 1)
    x = np.apply_along_axis(lambda c: np.convolve(c, k, 'same'), 0, x)
    return np.apply_along_axis(lambda c: np.convolve(c, k, 'same'), 1, x)
AO = box(AO)
pid = np.rint(M[..., 0] * NPART).astype(int); leg = M[..., 1]; tip = M[..., 2:3]
mz = M2[..., 0:1]; earin = M2[..., 1:2]; eye = M2[..., 2:3]
px_, py, pz = P3[..., 0] * 10 - 5, P3[..., 1] * 10 - 5, P3[..., 2] * 10
streak = np.where(leg[..., None] > 0.3, D[..., 1:2], D[..., 0:1]); up_ = np.clip((D[..., 2:3] - 0.5) * 2, -1, 1)
ao = (0.5 + 0.5 * np.clip(AO, 0, 1))[..., None]
def rgb(*c): return np.array(c, dtype=np.float32) / 255
def mix(a, b, t): return a * (1 - t) + b * t
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
# The stripes: one running length along the animal, so they turn with the body. Upright on the barrel (the length is y);
# round the haunches they fan about the flank, to lie level at the rump and thighs; up the neck they fan about a point
# above the withers, to lie across it, and on over the face. On the legs they are level hoops.
run = py.copy()
a = np.arctan2(pz - 1.5, py - 0.35); run = np.where(py > 0.35, 0.35 + 1.25 * (np.pi / 2 - a), run)
a = np.arctan2(-(py + 1.2), 4.55 - pz); run = np.where(py < -1.2, -1.2 - 1.55 * np.clip(a, -0.5, 3), run)
wob = (D[..., 0] - 0.5) * 0.16 + 0.05 * np.sin(px_ * 5 + pz * 3)
lg = ss(2.15, 1.9, pz) * (leg > 0.5)
face = ss(-2.55, -2.75, py)
phase = np.where(lg > 0.5, pz / 0.24, (run + wob) / np.where(py < -1.5, 0.27, 0.33))
wave = np.sin(phase * 2 * np.pi)
thick = 0.05 + 0.45 * ss(3.1, 2.1, pz) * (py > -1.5) + 0.25 * face  # (they thin out toward the belly and on the face)
stripe = ss(thick - 0.14, thick + 0.14, wave)[..., None]
stock = ss(1.62, 1.42, pz + (streak[..., 0] - 0.5) * 0.7)[..., None]
PALETTES = {
    # The Barrens' zhevra: warm cream, red-brown stripes (rustier along the back), near-black stockings, a dark red-brown mane.
    'zhevra': dict(coat=rgb(240, 226, 200), belly=rgb(250, 242, 224), stripe=rgb(78, 34, 22), rust=rgb(164, 80, 30), leg=rgb(42, 33, 32),
                   mane=rgb(38, 14, 12), manetip=rgb(98, 34, 22), muzzle=rgb(62, 52, 52), horn=rgb(120, 84, 48), horntip=rgb(224, 188, 124)),
    # Variant a, a night zebra: blue-white and black.
    'zhevra-variant-a': dict(coat=rgb(214, 226, 240), belly=rgb(236, 242, 250), stripe=rgb(24, 28, 44), rust=rgb(40, 48, 74), leg=rgb(22, 24, 34),
                             mane=rgb(18, 18, 28), manetip=rgb(60, 66, 96), muzzle=rgb(40, 42, 54), horn=rgb(90, 90, 100), horntip=rgb(210, 214, 224)),
    # Variant b, a dun one: sand and umber.
    'zhevra-variant-b': dict(coat=rgb(214, 176, 118), belly=rgb(238, 212, 164), stripe=rgb(92, 56, 28), rust=rgb(120, 70, 32), leg=rgb(58, 40, 28),
                             mane=rgb(40, 26, 18), manetip=rgb(104, 66, 38), muzzle=rgb(66, 50, 42), horn=rgb(70, 60, 54), horntip=rgb(190, 176, 150)),
}
COMMON = dict(hoof=rgb(74, 64, 62), nose=rgb(18, 14, 14), eye=rgb(26, 14, 10), shine=rgb(255, 255, 250), ear=rgb(196, 150, 130))
def paint(P):
    P = {**COMMON, **P}
    st = np.clip((streak - 0.5) * 2.2, -1, 1)
    coat = mix(P['coat'], P['belly'], np.clip(-up_ - 0.2, 0, 1))
    coat = coat * (1 + st * 0.09)
    sc = mix(P['stripe'], P['rust'], np.clip(up_ - 0.15, 0, 1) * ss(-0.9, 0.6, py)[..., None]) * (1 + st * 0.2)
    coat = mix(coat, sc, stripe)
    coat = mix(coat, P['leg'] * (1 + st * 0.35) * mix(0.9, 1.35, ss(0.7, 0.2, pz)[..., None]), stock)
    coat = mix(coat, P['stripe'] * 0.6, eye * 0.7)
    coat = mix(coat, P['muzzle'] * (1 + st * 0.15), np.clip(mz, 0, 1))
    col = np.zeros((RES, RES, 3), np.float32)
    sel = lambda k: (pid == k)[..., None]
    col = np.where(sel(FUR), coat, col)
    col = np.where(sel(EARIN), mix(P['coat'], P['ear'], earin) * mix(1.0, 0.45, ss(0.6, 1.0, tip)), col)
    col = np.where(sel(MANE), mix(P['mane'], P['manetip'], np.clip(tip * 0.75 + st * 0.35 + up_ * 0.15, 0, 1)), col)
    ring = 0.5 + 0.5 * np.sin(tip * 14 * np.pi)
    col = np.where(sel(HORN), mix(P['horn'], P['horntip'], np.clip(tip * 0.75 + ring * 0.35, 0, 1)), col)
    col = np.where(sel(HOOF), P['hoof'] * (1 + st * 0.3), col)
    for k, n in ((NOSE, 'nose'), (EYE, 'eye'), (SHINE, 'shine')): col = np.where(sel(k), P[n] * np.ones_like(col), col)
    return np.clip(col * ao, 0, 1)
def save(col, path):
    from PIL import Image
    Image.fromarray((np.flipud(col) * 255 + 0.5).astype(np.uint8)).resize((512, 512), Image.LANCZOS).quantize(160, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).convert('RGB').save(path)
for k, P in PALETTES.items(): save(paint(P), f'{OUT}/{k}_texture.png')

# ---- The game's material: the atlas, matte -------------------------------------------------------------------------
nt = mat.node_tree; nt.nodes.clear(); N = nt.nodes.new; Lk = nt.links.new
bsdf = N('ShaderNodeBsdfPrincipled'); bsdf.inputs['Roughness'].default_value = 0.85; bsdf.inputs['Specular IOR Level'].default_value = 0.2
it = N('ShaderNodeTexImage'); it.image = bpy.data.images.load(f'{OUT}/zhevra_texture.png'); it.image.name = 'zhevra_texture'
Lk(it.outputs['Color'], bsdf.inputs['Base Color']); Lk(bsdf.outputs[0], N('ShaderNodeOutputMaterial').inputs['Surface'])
for o in parts:
    for k in ('mask', 'mask2'): o.data.color_attributes.remove(o.data.color_attributes[k])
    for k in ('pid', 'grad'):
        if k in o.data.attributes: o.data.attributes.remove(o.data.attributes[k])

# ---- 5. Export --------------------------------------------------------------------------------------------------------
rig.data.pose_position = 'POSE'
print('TRIANGLES', sum(tris(o) for o in parts))
bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/zhevra.blend')
for o in bpy.data.objects: o.select_set(o == rig or o in parts)
bpy.ops.export_scene.gltf(filepath=f'{OUT}/zhevra.glb', export_format='GLB', use_selection=True, export_animations=True,
                          export_animation_mode='ACTIONS', export_skins=True, export_image_format='AUTO')
print('WROTE', f'{OUT}/zhevra.glb')
