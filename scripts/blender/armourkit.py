# Shared builders for the armour sets (plate.py: the Knight's plate; leather.py: the Archer's leather): loading a
# character, the atlas's materials, shells of the body that keep its skin, and low-poly parts on one bone each, placed
# against the rig's bone heads (fit), so a reshaped rig (a race's) carries them along.
import bpy, bmesh, math, os, re, sys
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import Part, V, tube, ball, swatch_uv

SPIKE = (1, 0)  # (the atlas's spike swatch: every set paints one there)

def hexc(h): return np.array([(h >> 16) & 255, (h >> 8) & 255, h & 255], dtype=np.float32) / 255

# ── Scene ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def load(src):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=src)
    for o in list(bpy.data.objects):
        if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
    rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    rig.data.pose_position = 'REST'
    for pb in rig.pose.bones: pb.location = (0, 0, 0); pb.rotation_quaternion = (1, 0, 0, 0); pb.scale = (1, 1, 1)
    return rig


def material(name, image, metal, rough, glow=None, smooth=False):
    m = bpy.data.materials.new(name); m.use_nodes = True; m.use_backface_culling = False
    b = m.node_tree.nodes['Principled BSDF']
    t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = image; t.interpolation = 'Linear' if smooth else 'Closest'
    m.node_tree.links.new(t.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough
    if glow is not None:
        b.inputs['Emission Color'].default_value = (*hexc(glow), 1); b.inputs['Emission Strength'].default_value = 0.8
    return m


# ── Builders ──────────────────────────────────────────────────────────────────────────────────────────────────────
def to_ref(p):
    """A point on a race's body taken to where it would be on the human Knight (heights by the bones up the legs and
    spine, reach by the bones along the arm), so the sets' bands (`torso`, `in_leg`, `in_arm`) fall on the same parts of
    any body. The human's own points stay put."""
    if not BONES or 'foot.l' not in BONES: return p
    def piece(x, pts):  # (piecewise linear through (from, to) pairs, extended past the ends)
        pts = sorted(pts)
        for (a0, b0), (a1, b1) in zip(pts, pts[1:]):
            if x <= a1 or (a1, b1) == pts[-1]:
                return b0 + (x - a0) * (b1 - b0) / ((a1 - a0) or 1)
        return x
    zs = [(0.0, 0.0)] + [(BONES[n].z, REF[n].z) for n in ('foot.l', 'lowerleg.l', 'upperleg.l', 'hips', 'spine', 'chest', 'head') if n in BONES]
    xs = [(0.0, 0.0)] + [(abs(BONES[n].x), abs(REF[n].x)) for n in ('upperarm.l', 'lowerarm.l', 'wrist.l', 'hand.l') if n in BONES]
    ax = abs(p.x)
    x = piece(ax, xs) if ax > abs(BONES['upperarm.l'].x) else ax
    return V(math.copysign(x, p.x) if p.x else 0.0, p.y, piece(p.z, zs))


def shell(src, keep, off, sw, mat, name, axis='z', span=None, flat=True):
    """A shell of his own mesh `src` over the faces whose centre passes keep(c), pushed out `off` along the normals:
    it keeps his skin weights, so it bends as he does. Its UVs run round (u) and along `axis` (v) the swatch."""
    s = bpy.data.objects[src]
    me = s.data.copy(); me.name = name
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    ob.parent = s.parent; ob.matrix_world = s.matrix_world.copy()
    for g in s.vertex_groups: ob.vertex_groups.new(name=g.name)
    ob.modifiers.new('Armature', 'ARMATURE').object = s.parent
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if not keep(to_ref(s.matrix_world @ f.calc_center_median()))], context='FACES')
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.002)
    bm.normal_update()
    for v in bm.verts: v.co += v.normal * off
    lo, hi = span or (min(v.co[{'x': 0, 'y': 1, 'z': 2}[axis]] for v in bm.verts), max(v.co[{'x': 0, 'y': 1, 'z': 2}[axis]] for v in bm.verts))
    a = {'x': 0, 'y': 1, 'z': 2}[axis]
    uvl = bm.loops.layers.uv.verify()
    for f in bm.faces:
        f.material_index = 0; f.smooth = not flat
        for l in f.loops:
            p = l.vert.co
            if a == 2: u = (math.atan2(p.x, -p.y) / (2 * math.pi)) % 1
            else: u = (math.atan2(p.z - 1.1, p.y) / (2 * math.pi)) % 1
            l[uvl].uv = swatch_uv(sw, u, min(1, max(0, (p[a] - lo) / (hi - lo or 1))))
    bm.to_mesh(me); bm.free()
    me.materials.clear(); me.materials.append(mat)
    return ob


def box(part, sw, c, h, bones, rot=None, taper=1.0):
    """A box at c with half-sizes h (x, y, z), optionally turned (a Matrix) and tapered at its top (z) end."""
    c, h = V(*c), V(*h)
    pts = []
    for z in (-1, 1):
        t = taper if z > 0 else 1
        for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            p = V(x * h.x * t, y * h.y * t, z * h.z)
            pts.append(c + (rot @ p if rot else p))
    K.slab(part, sw, pts, bones)


def ring_stack(part, sw, cx, cy, rings, bones, ns=12, cap=None, skip=None, v_span=None, cap_xy=(0, 0)):
    """A helm-like stack of elliptical rings (z, rx, front depth, back depth) round (cx, cy), closed at the top by a
    point `cap` (a height). skip(k, i) -> True leaves face k of band i out (an open face, a visor slit)."""
    verts, faces, fuv = [], [], []
    z0, z1 = v_span or (rings[0][0], cap if cap is not None else rings[-1][0])
    for z, rx, rf, rb in rings:
        for k in range(ns):
            a = 2 * math.pi * k / ns
            y = -rf * math.cos(a) if math.cos(a) > 0 else -rb * math.cos(a)
            verts.append(V(cx + rx * math.sin(a), cy + y, z))
    vv = lambda z: (z - z0) / (z1 - z0 or 1)
    for i in range(len(rings) - 1):
        for k in range(ns):
            if skip and skip(k, i): continue
            k2 = (k + 1) % ns
            faces.append((i * ns + k, i * ns + k2, (i + 1) * ns + k2, (i + 1) * ns + k))
            fuv.append([swatch_uv(sw, k / ns, vv(rings[i][0])), swatch_uv(sw, (k + 1) / ns, vv(rings[i][0])),
                        swatch_uv(sw, (k + 1) / ns, vv(rings[i + 1][0])), swatch_uv(sw, k / ns, vv(rings[i + 1][0]))])
    if cap is not None:
        verts.append(V(cx + cap_xy[0], cy + cap_xy[1], cap)); t = len(verts) - 1; n = len(rings) - 1
        for k in range(ns):
            faces.append((n * ns + k, n * ns + (k + 1) % ns, t))
            fuv.append([swatch_uv(sw, k / ns, vv(rings[-1][0])), swatch_uv(sw, (k + 1) / ns, vv(rings[-1][0])), swatch_uv(sw, 0.5, 1)])
    part.add(verts, faces, fuv, bones)


def dome(part, sw, c, r, bones, axis=V(0, 0, 1), cover=0.55, rings=4, ns=10, side=V(1, 0, 0)):
    """A cap: the top `cover` of an ellipsoid (radii r along side, side x axis, axis), opening the other way."""
    c, r = V(*c), V(*r)
    ax = axis.normalized(); sd = (side - ax * side.dot(ax)).normalized(); fw = ax.cross(sd)
    verts = [c + ax * r.z]
    for i in range(1, rings + 1):
        th = math.pi * cover * i / rings
        for k in range(ns):
            ph = 2 * math.pi * k / ns
            verts.append(c + sd * (r.x * math.sin(th) * math.cos(ph)) + fw * (r.y * math.sin(th) * math.sin(ph)) + ax * (r.z * math.cos(th)))
    rid = lambda i, k: 1 + (i - 1) * ns + k % ns
    faces, fuv = [], []
    for k in range(ns):
        faces.append((0, rid(1, k), rid(1, k + 1))); fuv.append([swatch_uv(sw, 0.5, 1), swatch_uv(sw, k / ns, 1 - 1 / rings), swatch_uv(sw, (k + 1) / ns, 1 - 1 / rings)])
        for i in range(1, rings):
            faces.append((rid(i, k), rid(i + 1, k), rid(i + 1, k + 1), rid(i, k + 1)))
            fuv.append([swatch_uv(sw, k / ns, 1 - i / rings), swatch_uv(sw, k / ns, 1 - (i + 1) / rings), swatch_uv(sw, (k + 1) / ns, 1 - (i + 1) / rings), swatch_uv(sw, (k + 1) / ns, 1 - i / rings)])
    part.add(verts, faces, fuv, bones)


def spike(part, at, d, length, r, bones, sw=SPIKE, sides=5):
    at, d = V(*at), V(*d).normalized()
    tube(part, sw, [at - d * 0.01, at + d * length * 0.45, at + d * length], [r, r * 0.6, 0], bones, sides=sides)


def band(part, sw, c, rx, ry, h, bones, ns=12, z_axis=None):
    """A flat ring (a belt, a cuff's rim): a short tube round c, radii rx and ry, height h along z_axis (default z)."""
    c = V(*c); za = (z_axis or V(0, 0, 1)).normalized()
    xa = V(1, 0, 0) if abs(za.x) < 0.9 else V(0, 1, 0); xa = (xa - za * xa.dot(za)).normalized(); ya = za.cross(xa)
    verts, faces, fuv = [], [], []
    for j, dz in enumerate((-h / 2, h / 2)):
        for k in range(ns):
            a = 2 * math.pi * k / ns
            verts.append(c + xa * (rx * math.sin(a)) - ya * (ry * math.cos(a)) + za * dz)
    for k in range(ns):
        k2 = (k + 1) % ns
        faces.append((k, k2, ns + k2, ns + k)); fuv.append([swatch_uv(sw, k / ns, 0), swatch_uv(sw, (k + 1) / ns, 0), swatch_uv(sw, (k + 1) / ns, 1), swatch_uv(sw, k / ns, 1)])
    part.add(verts, faces, fuv, bones)


# Bones' weights
HEAD = {'head': 1.0}
CHEST = {'chest': 1.0}
HIPS = {'hips': 1.0}
def ua(s='l'): return {f'upperarm.{s}': 1.0}
def la(s='l'): return {f'lowerarm.{s}': 1.0}
def hand(s='l'): return {f'hand.{s}': 1.0}
def ul(s='l'): return {f'upperleg.{s}': 1.0}
def ll(s='l'): return {f'lowerleg.{s}': 1.0}
def ft(s='l'): return {f'foot.{s}': 1.0}

# Where things are on him (Blender's frame: +x his left, -y his front, z up; metres on the 1.4-tall Knight). The parts
# are authored against the Knight's bones (REF, their heads); on a rig whose bones have moved (a race's reshaped Knight),
# each part's points move with the head of the bone they hang on (fit()), so the same sets carry over.
REF = {'head': V(0, 0, 1.241), 'chest': V(0, 0, 0.973), 'spine': V(0, 0, 0.598), 'hips': V(0, 0, 0.406),
       'upperarm.l': V(0.212, 0, 1.107), 'lowerarm.l': V(0.454, 0.014, 1.107), 'wrist.l': V(0.713, 0, 1.107), 'hand.l': V(0.787, 0, 1.107),
       'upperleg.l': V(0.171, 0, 0.519), 'lowerleg.l': V(0.171, -0.008, 0.292), 'foot.l': V(0.171, 0.019, 0.145), 'toes.l': V(0.171, -0.096, 0.026)}
BONES = {}
FIT = {'bend': {}, 'helm': [1.0, 0.0, 0.0]}  # (a race's body: scripts/blender/race.py writes it on the rig, rig['fit'])
SEG = {'upperleg.l': 'lowerleg.l', 'lowerleg.l': 'foot.l', 'upperarm.l': 'lowerarm.l', 'lowerarm.l': 'wrist.l'}
# How far his body reaches round each bone (metres: to the side, the front and the back of the torso's; round a limb's), on
# the human Knight. A broader race's plate is let out to match (GIRTH, plate.py's `girth`), or its sheets sink into him.
GIRTH_REF = {'chest': (0.231, 0.207, 0.279), 'spine': (0.24, 0.252, 0.238), 'hips': (0.174, 0.172, 0.183), 'upperarm.l': (0.118,),
             'lowerarm.l': (0.108,), 'hand.l': (0.103,), 'upperleg.l': (0.091,), 'lowerleg.l': (0.106,)}
GIRTH = {}
def reach(body, arm, leg):
    """Measure that on the character loaded, each point taken back to where the human's bone would hold it."""
    from mathutils import Matrix
    at = {}
    for name in (body, arm, leg):
        o = bpy.data.objects[name]; names = {g.index: g.name for g in o.vertex_groups}
        for v in o.data.vertices:
            if not v.groups: continue
            b = names[max(v.groups, key=lambda g: g.weight).group]
            if b not in REF or b not in BONES: continue
            a = FIT['bend'].get(b, 0.0)
            at.setdefault(b, []).append(Matrix.Rotation(math.radians(-a), 3, 'X') @ (o.matrix_world @ v.co - BONES[b]))
    out = {}
    for b, ds in at.items():
        q = lambda xs: float(np.percentile(xs, 92)) if len(xs) else 0.0
        if b in TORSO: out[b] = (q([abs(d.x) for d in ds]), q([-d.y for d in ds if d.y < 0]), q([d.y for d in ds if d.y > 0]))
        elif 'arm' in b or 'hand' in b or 'wrist' in b: out[b] = (q([math.hypot(d.y, d.z) for d in ds]),)
        elif 'leg' in b: out[b] = (q([math.hypot(d.x, d.y) for d in ds]),)
    return out
TORSO = ('chest', 'spine', 'hips')
def let_out(b, d):
    """A part's point (from its bone) moved out by how much broader he is there than the human."""
    k = GIRTH.get({'foot.l': 'lowerleg.l', 'toes.l': 'lowerleg.l', 'wrist.l': 'lowerarm.l'}.get(b, b))
    if not k: return d
    if b in TORSO: return V(d.x * k[0], d.y * (k[1] if d.y < 0 else k[2]), d.z)
    if b in ('foot.l', 'toes.l'): return V(d.x * k[0], d.y, d.z)
    if 'leg' in b: return V(d.x * k[0], d.y * k[0], d.z)
    return V(d.x * (1 + (k[0] - 1) * 0.5 if b.startswith('upperarm') else 1), d.y * k[0], d.z * k[0])


# ── Shape ─────────────────────────────────────────────────────────────────────────────────────────────────────────
# Helms and trunks are laid out as sheets round upright ovals, which on their own make a barrel (Steve 2026-12-27: "the tier 2 helm
# looks too boxy"). These bend what's been laid out to a head's and a body's own shape, everything set on it carried along.
def _line(pts, x):
    if x <= pts[0][0]: return pts[0][1]
    for (a, p), (b, q) in zip(pts, pts[1:]):
        if x <= b: t = (x - a) / (b - a); return p + (q - p) * t * t * (3 - 2 * t)
    return pts[-1][1]
def _rise(a, b, x): t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
HELM_SIDE = [(1.12, 0.76), (1.2, 0.72), (1.3, 0.79), (1.4, 0.87), (1.52, 0.925), (1.72, 0.95), (1.9, 0.93), (2.05, 0.88), (2.2, 0.8)]   # by height: how wide against the oval
HELM_FRONT = [(1.12, 0.93), (1.25, 0.96), (1.4, 1.0), (1.7, 0.985), (1.9, 0.95), (2.1, 0.88)]
HELM_BACK = [(1.12, 0.93), (1.2, 0.86), (1.32, 0.81), (1.45, 0.86), (1.6, 0.95), (1.75, 1.0), (1.9, 0.98), (2.1, 0.88)]
def helm_form(v, jaw=1.0):
    """A point of a helm: the crown an egg, the brow swept up from the nose to the temples, the jaw drawn in to the chin and rising to the
    ears, the nape close under the swell of the skull. What stands off it (a horn, a wing) goes where its root goes, unbent."""
    x, y = v.x - HELM_C[0], v.y - HELM_C[1]; n = math.hypot(x / 0.48, y / 0.54); k = 1.12 / n if n > 1.12 else 1.0
    z = min(2.2, max(1.12, v.z)); X, Y = x * k, y * k; a = abs(math.degrees(math.atan2(x, -y)))
    dx = X * (_line(HELM_SIDE, z) - 1); dy = Y * (_line(HELM_FRONT if Y < 0 else HELM_BACK, z) - 1)
    low = 1 - _rise(1.2, 1.46, z); near = min(1.0, n * 2)
    dz = 0.05 * _rise(1.86, 2.16, z) + jaw * low * near * (0.1 * math.exp(-((a - 78) / 36) ** 2) - 0.03 * math.exp(-(a / 24) ** 2))
    dz += near * math.exp(-((z - 1.8) / 0.15) ** 2) * (0.045 * math.exp(-((a - 58) / 30) ** 2) - 0.025 * math.exp(-(a / 16) ** 2))
    return V(v.x + dx, v.y + dy, v.z + dz)
SKULL = {}
def skull():
    """How far the wearer's own head reaches, in the human's frame (as if fit() were undone): from the helm's axis by height and angle, and a
    tree to look down on its crown with. What stands out further than the old ovals did (ears, tusks, a muzzle) isn't counted."""
    if SKULL: return SKULL
    from mathutils import Matrix
    from mathutils.bvhtree import BVHTree
    o = next((o for o in bpy.data.objects if o.type == 'MESH' and re.fullmatch(r'(Knight|Rogue|Mage)_Head', o.name)), None)
    if not o: return None
    s, fwd, up = FIT['helm']; turn = Matrix.Rotation(math.radians(-FIT['bend'].get('head', 0.0)), 3, 'X'); at = BONES['head']
    vs = [REF['head'] + (turn @ (o.matrix_world @ v.co - at) - V(0, -fwd, up)) / s for v in o.data.vertices]
    tree = BVHTree.FromPolygons(vs, [tuple(p.vertices) for p in o.data.polygons]); R = np.zeros((29, 48))
    for i in range(29):
        for j in range(48):
            a = math.radians(j * 7.5); d = V(math.sin(a), -math.cos(a), 0); far = 1 / math.hypot(d.x / 0.455, d.y / 0.5); q = V(HELM_C[0], HELM_C[1], 1.08 + 0.04 * i); r = 1.5
            while r > 0:
                hit = tree.ray_cast(q + d * r, -d, r)[0]
                if hit is None: r = 0; break
                r = (hit - q).dot(d)
                if r <= far: break
                r -= 0.002
            R[i, j] = max(0.0, r)
    near = lambda A: np.maximum.reduce([np.roll(np.pad(A, ((1, 1), (0, 0)), 'edge'), k, 1)[1 + n:30 + n] for k in (-1, 0, 1) for n in (-1, 0, 1)])
    SKULL.update(R=near(R), tree=tree); return SKULL
def clear(was, now):
    """`now`, a corner of a helm bent from where it `was`, let back out as far as the head inside it needs."""
    S = skull()
    if not S: return now
    x, y = now.x - HELM_C[0], now.y - HELM_C[1]; r, r0 = math.hypot(x, y), math.hypot(was.x - HELM_C[0], was.y - HELM_C[1])
    if 1.1 < now.z < 2.16 and r > 0.15 and r0 > r:
        i, j = min(27.999, (now.z - 1.08) / 0.04), (math.degrees(math.atan2(x, -y)) % 360) / 7.5; a, b = int(i), int(j) % 48; u, v = i - a, j - int(j); R = S['R']
        head = (R[a, b] * (1 - v) + R[a, (b + 1) % 48] * v) * (1 - u) + (R[a + 1, b] * (1 - v) + R[a + 1, (b + 1) % 48] * v) * u
        need = min(r0 + 0.03, head + 0.012 + 0.5 * min(0.08, max(0.0, r0 - 0.39)))
        if head and need > r: now = V(HELM_C[0] + x * need / r, HELM_C[1] + y * need / r, now.z)
    if now.z > 1.85 and r < 0.4:
        top = S['tree'].ray_cast(V(now.x, now.y, 3), V(0, 0, -1))[0]
        if top is not None and 0 < top.z + 0.02 - now.z < 0.12: now = V(now.x, now.y, top.z + 0.02)
    return now
HOOD_SIDE = [(1.2, 1.0), (1.36, 0.94), (1.54, 0.93), (1.74, 0.925), (1.9, 0.9), (2.08, 0.82), (2.3, 0.8)]
HOOD_FRONT = [(1.2, 1.0), (1.5, 0.98), (1.75, 0.97), (1.95, 0.93), (2.2, 0.86)]
HOOD_BACK = [(1.2, 1.0), (1.38, 0.88), (1.54, 0.93), (1.76, 0.98), (1.95, 0.92), (2.2, 0.88)]
def hood_form(v):
    """A point of a hood: closer round the head and drawn in at the nape, its crown narrower and a little peaked. What stands off it goes unbent."""
    x, y = v.x - HELM_C[0], v.y - HELM_C[1]; n = math.hypot(x / 0.47, y / (0.55 if y < 0 else 0.62)); k = 1.12 / n if n > 1.12 else 1.0
    z = min(2.3, max(1.12, v.z)); Y = y * k
    return V(v.x + x * k * (_line(HOOD_SIDE, z) - 1), v.y + Y * (_line(HOOD_FRONT if Y < 0 else HOOD_BACK, z) - 1), v.z + 0.04 * _rise(1.86, 2.12, z))
TRUNK = [(0.36, 1.0), (0.5, 0.95), (0.64, 0.895), (0.74, 0.895), (0.86, 0.94), (0.97, 1.0)]
def trunk_form(v):
    """A point of what's worn round a Knight's middle: drawn in at the waist, so the chest is the broader."""
    k = _line(TRUNK, v.z); r = math.hypot(v.x, v.y); far = 0.37 / r if r > 0.37 else 1.0
    return V(v.x + v.x * far * (k - 1), v.y + v.y * far * (k - 1), v.z)


def fit(part):
    from mathutils import Matrix
    s, fwd, up = FIT['helm']
    for i, (p, w) in enumerate(zip(part.verts, part.weights)):
        anchor = getattr(part, 'anchor', None)  # (a piece placed by one bone but moving with others: tier1kit's shoulders)
        b = anchor or max(w, key=w.get)
        if b in REF and b in BONES:
            d = p - REF[b]
            if b == 'head': d = d * s + V(0, -fwd, up)  # (the helm sized and set for the race's own head)
            if not anchor and b in SEG and SEG[b] in BONES:  # (a limb longer or shorter than the human's: the piece stretched along it)
                ax = REF[SEG[b]] - REF[b]; L0 = ax.length; ax.normalize()
                k = (BONES[SEG[b]] - BONES[b]).length / L0
                if abs(k - 1) > 0.03: d = d + ax * (d.dot(ax) * (k - 1))
            d = let_out(b, d)
            a = FIT['bend'].get('chest' if anchor else b, 0.0)
            if a: d = Matrix.Rotation(math.radians(a), 3, 'X') @ d  # (bent forward with a hunched body)
            part.verts[i] = BONES[b] + d
SHOULDER = V(0.3, 0.0, 1.2)       # the top of his left shoulder
ELBOW, WRIST = V(0.454, 0.01, 1.107), V(0.713, 0, 1.107)
KNEE, ANKLE = V(0.171, -0.008, 0.292), V(0.171, 0.019, 0.145)
HELM_C = (0.0, -0.04)              # the helm's centre (x, y)



def make_sets(name, src, out, classes, pal, paint_atlas, build, drop=(), atlas=(512, 256), shine=(0.55, 0.38), girth=None, girth_ref=None):
    """Build each class's set: <out>/<name>_N.glb (the armour alone), <out>/<name>_N_preview.glb (on the character,
    with `drop` removed, every clip kept) and <out>/<name>_N.png (its atlas, `atlas` pixels: painted finer than 512 across, it's drawn
    smoothed). `shine`: the metal's metalness and roughness. `girth`: his body's, an arm's and a leg's mesh, to let the parts out to a broader race's
    (`girth_ref`: the human's, where the parts weren't made on the Knight)."""
    os.makedirs(out, exist_ok=True)
    for c in classes:
        rig = load(src); SKULL.clear()
        BONES.clear(); BONES.update({b.name: rig.matrix_world @ b.head_local for b in rig.data.bones})
        import json
        FIT.clear(); FIT.update({'bend': {}, 'helm': [1.0, 0.0, 0.0]}, **(json.loads(rig['fit']) if 'fit' in rig else {}))
        GIRTH.clear()
        if girth:
            ref = girth_ref or GIRTH_REF; now = reach(*girth); print('REACH', {b: tuple(round(x, 3) for x in v) for b, v in now.items()})
            GIRTH.update({b: tuple(max(1.0, x / y) for x, y in zip(now[b], ref[b])) for b in now if b in ref})
        img = bpy.data.images.new(f'{name}_{c}', *atlas)
        K.setup(rig, img, None)
        paint_atlas(pal[c])
        K.save(f'{name}_{c}', f'{out}/{name}_{c}.png')
        img = bpy.data.images.load(f'{out}/{name}_{c}.png'); img.pack()
        fine = atlas[0] > 512
        mats = {'metal': material(f'{name}_{c}_metal', img, *shine, smooth=fine), 'matte': material(f'{name}_{c}', img, 0.0, 0.85, smooth=fine)}
        if pal[c].get('glow') is not None: mats['glow'] = material(f'{name}_{c}_glow', img, 0.0, 0.6, pal[c]['glow'], smooth=fine)
        K.mat = mats['matte']
        pieces = build(c, rig, mats)
        rig.data.pose_position = 'POSE'
        tris = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in pieces)
        print(f'{name.upper()} {c} triangles {tris}', {o.name: sum(len(p.vertices) - 2 for p in o.data.polygons) for o in pieces})
        bpy.ops.object.select_all(action='DESELECT')
        for o in pieces: o.select_set(True)
        rig.select_set(True)  # (so the pieces keep their skin)
        bpy.ops.export_scene.gltf(filepath=f'{out}/{name}_{c}.glb', export_format='GLB', use_selection=True, export_animations=False,
                                  export_image_format='AUTO')
        if os.environ.get('PREVIEW') == '0': continue  # (only what the game loads: far quicker, for the races)
        for n in drop(c) if callable(drop) else drop:
            o = bpy.data.objects.get(n)
            if o: bpy.data.objects.remove(o)
        bpy.ops.object.select_all(action='SELECT')
        bpy.ops.export_scene.gltf(filepath=f'{out}/{name}_{c}_preview.glb', export_format='GLB', use_selection=True, export_animations=True,
                                  export_animation_mode='ACTIONS', export_image_format='AUTO')
        print('EXPORTED', name, c)


SLOTS = ('head', 'shoulders', 'chest', 'wrists', 'hands', 'waist', 'legs', 'feet')
BELT = (0.53, 0.815)  # (how low and high a belt and what's set on it reach, on the human)
def parted(part, slot):
    """What a part made for `slot` is, piece by piece: what's on the forearm in the hands' is the bracers (unless `part.whole`: a
    robe's sleeve), and a part of the chest's all at the belt (its buckle, a skull or a stone on it) is the belt's. Called before fit()."""
    if slot == 'chest' and part.verts and not getattr(part, 'whole', False):
        zs = [v.z for v in part.verts]
        if all(w == HIPS for w in part.weights) and min(zs) >= BELT[0] and max(zs) <= BELT[1]: return [('waist', part)]
    if slot != 'hands' or getattr(part, 'whole', False): return [(slot, part)]
    on = [w == la() for w in part.weights]
    if not any(on) or all(on): return [('wrists' if any(on) else slot, part)]
    out = []
    for to, want in (('wrists', True), (slot, False)):
        p = Part(part.name + to, part.mat); at = {}; k = 0
        for i, v in enumerate(part.verts):
            if on[i] == want: at[i] = len(p.verts); p.verts.append(v); p.weights.append(part.weights[i])
        for f, uv in zip(part.faces, part.uvs):
            if on[f[0]] == want: p.faces.append(tuple(at[i] for i in f)); p.uvs.append(uv)
        out.append((to, p))
    return out


def lay(objs, slot, part, mirror=False, form=None):
    """Fit a part and put it in its slot (parted). form: what bends it to shape first (helm_form, hood_form, trunk_form)."""
    if form: part.verts = [form(v) if form is trunk_form else clear(v, form(v)) for v in part.verts]
    anchor = getattr(part, 'anchor', None)
    for to, p in parted(part, slot):
        if anchor: p.anchor = anchor
        fit(p); objs[to].append(p.build())
        if mirror: objs[to].append(p.build(mirror=True))


def join_slots(objs, prefix):
    """One object per slot, named <prefix>_<slot>."""
    out = []
    for slot, obs in objs.items():
        if not obs: continue
        bpy.ops.object.select_all(action='DESELECT')
        for o in obs: o.select_set(True)
        bpy.context.view_layer.objects.active = obs[0]
        if len(obs) > 1: bpy.ops.object.join()
        o = bpy.context.view_layer.objects.active; o.name = f'{prefix}_{slot}'; o.data.name = f'{prefix}_{slot}'
        out.append(o)
    return out
