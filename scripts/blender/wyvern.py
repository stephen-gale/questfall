# Builds the wyvern (Classic's wild wyverns, Thousand Needles' Highperch and Stonetalon's Pridewing) in Blender,
# headless, on the gryphon's rig (scripts/blender/gryphon.py: four legs, neck, jaw, tail and three-boned wings) with the
# same clips, all its shape its own.
#
# What makes it read as a wyvern at phone distance (reference brief: mobs/wyvern/reference-brief.md on the models branch):
#   - a lion's body, tan, spotted dark over the haunches and forearms, on big clawed paws;
#   - a dark shaggy mane round a pale snarling face with long fangs, tall pointed ears standing out of the mane;
#   - great bat's wings held high, the arm orange, the skin a dusty pink fading to cream, its edge torn;
#   - a scorpion's tail, ringed and purple-grey, arching up behind to a pale bulb and a black sting.
#
#   python scripts/blender/wyvern.py <out dir>
# writes wyvern.glb (Idle, Run, Strike, Hit, Death), wyvern.blend and wyvern_texture.png.
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh, numpy as np
from mathutils import Vector, Quaternion
from mathutils.bvhtree import BVHTree
from dragonkit import (Part, loft, cone, build_part, join, bake_maps, blotch, rgb, ss, sm, glow_material, Poser,
                       merge, export, TAU, X_, Y_, Z_)

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = os.path.abspath(args[0])
os.makedirs(OUT, exist_ok=True)
V = lambda *a: Vector(a[0]) if len(a) == 1 else Vector(a)
rad = math.radians
R = random.Random(11)

R_SKIN, R_LOCK, R_TOOTH, R_CLAW, R_TAIL, R_STING, R_MOUTH, R_ARM, R_WEB, R_JAW, R_EAR = range(11)

# ---------------------------------------------------------------- joints (front -Y, up Z, origin on the ground)
J = dict(
    hips=(0, 0.5, 1.0), mid=(0, 0.0, 1.12), chest=(0, -0.45, 1.28),
    neck=[(0, -0.45, 1.28), (0, -0.6, 1.5), (0, -0.72, 1.68), (0, -0.82, 1.78)],
    head=((0, -0.82, 1.78), (0, -1.3, 1.7)),
    jaw=((0, -0.9, 1.6), (0, -1.28, 1.5)),
    tail=[(0, 0.66, 1.04), (0, 1.02, 1.0), (0, 1.36, 1.12), (0, 1.6, 1.4), (0, 1.66, 1.74), (0, 1.5, 2.04)],
    back_leg=[(0.26, 0.55, 0.95), (0.3, 0.3, 0.55), (0.31, 0.6, 0.24), (0.31, 0.52, 0.06), (0.31, 0.36, 0.05)],
    front_leg=[(0.25, -0.52, 1.02), (0.3, -0.4, 0.62), (0.31, -0.58, 0.18), (0.31, -0.66, 0.06), (0.31, -0.84, 0.04)],
    wing=[(0.2, -0.36, 1.5), (0.68, -0.3, 1.72), (1.24, -0.24, 1.86), (2.15, 0.1, 1.84)],
)

def make_rig():
    arm = bpy.data.armatures.new('Wyvern_Rig'); rig = bpy.data.objects.new('Wyvern_Rig', arm)
    bpy.context.scene.collection.objects.link(rig); bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='EDIT'); eb = arm.edit_bones
    def bone(n, h, t, parent=None):
        b = eb.new(n); b.head = V(h); b.tail = V(t); b.use_connect = False
        if parent: b.parent = eb[parent]
    bone('root', (0, 0, 0), (0, 0.3, 0))
    bone('hips', J['hips'], J['mid'], 'root'); bone('chest', J['mid'], J['chest'], 'hips')
    prev = 'chest'
    for i in range(len(J['neck']) - 1):
        bone(f'neck_{i}', J['neck'][i], J['neck'][i + 1], prev); prev = f'neck_{i}'
    bone('head', *J['head'], prev); bone('jaw', *J['jaw'], 'head')
    prev = 'hips'
    for i in range(len(J['tail']) - 1):
        bone(f'tail_{i}', J['tail'][i], J['tail'][i + 1], prev); prev = f'tail_{i}'
    for s, X in (('L', 1), ('R', -1)):
        m = lambda p: (p[0] * X, p[1], p[2])
        L = J['back_leg']
        bone(f'thigh.{s}', m(L[0]), m(L[1]), 'hips'); bone(f'shin.{s}', m(L[1]), m(L[2]), f'thigh.{s}')
        bone(f'foot.{s}', m(L[2]), m(L[3]), f'shin.{s}'); bone(f'toe.{s}', m(L[3]), m(L[4]), f'foot.{s}')
        F = J['front_leg']
        bone(f'upperarm.{s}', m(F[0]), m(F[1]), 'chest'); bone(f'forearm.{s}', m(F[1]), m(F[2]), f'upperarm.{s}')
        bone(f'hand.{s}', m(F[2]), m(F[3]), f'forearm.{s}'); bone(f'fingers.{s}', m(F[3]), m(F[4]), f'hand.{s}')
        W = J['wing']
        bone(f'wing1.{s}', m(W[0]), m(W[1]), 'chest'); bone(f'wing2.{s}', m(W[1]), m(W[2]), f'wing1.{s}')
        bone(f'wing3.{s}', m(W[2]), m(W[3]), f'wing2.{s}')
    bpy.ops.object.mode_set(mode='OBJECT'); rig.data.display_type = 'STICK'
    return rig

# ---------------------------------------------------------------- the skin: metaballs round the bones
def family(name, res=0.035):
    mb = bpy.data.metaballs.new(name); mb.resolution = res; mb.render_resolution = res; mb.threshold = 0.6
    o = bpy.data.objects.new(name, mb); bpy.context.scene.collection.objects.link(o); return mb, o
def blob(mb, c, r, sx=1, sy=1, sz=1, rot=None):
    e = mb.elements.new(type='ELLIPSOID'); e.co = V(c); e.radius = r / 0.58; e.size_x, e.size_y, e.size_z = sx, sy, sz
    e.stiffness = 2.0
    if rot is not None: e.rotation = rot
    return e
def tube(mb, a, b, ra, rb, n=5, sx=1.0, sz=1.0):
    a, b = V(a), V(b)
    for i in range(n):
        t = i / (n - 1); blob(mb, a.lerp(b, t), ra + (rb - ra) * t, sx, 1, sz)

# The head's own frame: f forward along the muzzle, x aside, u up (a lion's head, as scripts/blender/bigcat.py's).
H = V(0, -0.86, 1.76); HF = V(0, -1, -0.16).normalized(); UP = V(0, -0.16, 1).normalized(); HK = 0.98
def hp(f, x, u): return H + (HF * f + V(x, 0, 0) + UP * u) * HK
HQ = V(0, 1, 0).rotation_difference(HF)
def tilt(ax, deg): return HQ @ Quaternion(ax, rad(deg))
CC = V(0, -0.55, 1.12)      # where the mane ends on the breast

def solid(o, name, voxel, ratio, smooth=4):
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.name = name
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); bpy.data.objects.remove(o)
    bpy.context.view_layer.objects.active = ob
    for typ, kw in (('REMESH', dict(mode='VOXEL', voxel_size=voxel)), ('SMOOTH', dict(factor=0.5, iterations=smooth)),
                    ('DECIMATE', dict(ratio=ratio))):
        m = ob.modifiers.new(typ, typ)
        for k, v in kw.items(): setattr(m, k, v)
        with bpy.context.temp_override(object=ob, active_object=ob): bpy.ops.object.modifier_apply(modifier=m.name)
    for p in me.polygons: p.use_smooth = True
    return ob

def grow_body():
    mb, o = family('WyvernBody')
    # the trunk: a deep chest under high shoulders, a lean waist, strong haunches
    blob(mb, (0, 0.52, 1.0), 0.33, 1.05, 1.15, 0.98)
    blob(mb, (0, 0.05, 1.1), 0.31, 1.0, 1.35, 0.9)
    blob(mb, (0, -0.38, 1.16), 0.42, 1.0, 1.05, 1.08)
    blob(mb, (0, -0.52, 0.96), 0.28, 1.05, 0.9, 1.0)
    for s in (1, -1): blob(mb, (0.2 * s, -0.36, 1.42), 0.19, 0.9, 1.4, 0.9)        # the shoulders the wings grow from
    tube(mb, (0, -0.48, 1.34), (0, -0.8, 1.72), 0.33, 0.27, 6)                     # the neck, thick under the mane
    # the head: a long broad skull, a heavy brow, a blunt muzzle with full whisker pads
    blob(mb, hp(0.04, 0, 0.02), 0.27 * HK, 1.0, 1.2, 0.86, rot=HQ)
    blob(mb, hp(0.28, 0, 0.09), 0.16 * HK, 1.55, 1.0, 0.55, rot=HQ)
    for s in (1, -1):
        blob(mb, hp(0.12, 0.2 * s, -0.1), 0.15 * HK, 1.2, 1.0, 1.0, rot=HQ)
        blob(mb, hp(0.46, 0.09 * s, -0.09), 0.12 * HK, 1.05, 1.25, 0.92, rot=HQ)
        blob(mb, hp(0.32, 0.115 * s, 0.125), 0.095 * HK, 1.6, 1.0, 0.5, rot=tilt((0, 1, 0), 32 * s))
    blob(mb, hp(0.4, 0, 0.0), 0.11 * HK, 0.8, 2.2, 0.66, rot=HQ)
    blob(mb, hp(0.6, 0, -0.02), 0.07 * HK, 1.35, 0.9, 0.75, rot=HQ)
    for s in (1, -1):
        # the forelegs: a heavy shoulder and forearm down to an oversized paw
        blob(mb, (0.23 * s, -0.48, 1.0), 0.25, 0.9, 1.05, 1.15)
        tube(mb, (0.27 * s, -0.46, 0.86), (0.3 * s, -0.43, 0.56), 0.17, 0.135, 4)
        tube(mb, (0.3 * s, -0.45, 0.52), (0.31 * s, -0.6, 0.16), 0.13, 0.115, 5)
        blob(mb, (0.31 * s, -0.74, 0.09), 0.165, 1.08, 1.3, 0.6)
        # the haunches and hind legs, to round paws
        blob(mb, (0.21 * s, 0.55, 0.86), 0.29, 0.85, 1.15, 1.2)
        tube(mb, (0.27 * s, 0.42, 0.72), (0.3 * s, 0.32, 0.52), 0.18, 0.13, 4)
        tube(mb, (0.3 * s, 0.34, 0.5), (0.31 * s, 0.6, 0.24), 0.105, 0.09, 5)
        tube(mb, (0.31 * s, 0.6, 0.24), (0.31 * s, 0.53, 0.1), 0.09, 0.09, 3)
        blob(mb, (0.31 * s, 0.44, 0.075), 0.135, 1.05, 1.4, 0.6)
    T = [V(p) for p in J['tail']]
    tube(mb, T[0] + V(0, -0.1, 0), T[0] + (T[1] - T[0]) * 0.35, 0.15, 0.11, 4)      # the root of the tail, furred
    bpy.context.view_layer.update()
    return solid(o, 'Wyvern_Skin', 0.022, 0.085)

HINGE = hp(0.08, 0, -0.17); JD = V(0, -1, -0.38).normalized()     # (the jaw hangs open in a snarl)
def grow_jaw():
    mb, o = family('WyvernJaw', 0.03)
    q = V(0, 1, 0).rotation_difference(JD)
    blob(mb, HINGE + JD * 0.26 * HK, 0.1 * HK, 1.25, 2.2, 0.5, rot=q)
    blob(mb, HINGE + JD * 0.42 * HK, 0.07 * HK, 1.1, 1.0, 0.75, rot=q)
    bpy.context.view_layer.update()
    ob = solid(o, 'Wyvern_Jaw', 0.018, 0.16, 2)
    ob.vertex_groups.new(name='jaw').add(list(range(len(ob.data.vertices))), 1.0, 'REPLACE')
    return ob

# ---------------------------------------------------------------- the wing: a bat's, skin between five long fingers
def wing_path(u):
    """A point on the left wing's arm (u from 0 at the shoulder to 3 at the tip) and the bone weights there."""
    W = [V(p) for p in J['wing']]; i = min(2, int(u)); f = u - i
    p = W[i] + (W[i + 1] - W[i]) * f
    bones = ['wing1.L', 'wing2.L', 'wing3.L']
    if i == 0 and f < 0.2: w = {'chest': 0.5 - f * 2.5, 'wing1.L': 0.5 + f * 2.5}
    elif f < 0.15 and i > 0: k = 0.5 + f / 0.3; w = {bones[i - 1]: 1 - k, bones[i]: k}
    elif f > 0.85 and i < 2: k = 0.5 + (1 - f) / 0.3; w = {bones[i]: k, bones[i + 1]: 1 - k}
    else: w = {bones[i]: 1.0}
    return p, {b: x for b, x in w.items() if x > 0.01}

def wing_parts():
    arm = Part('WingArm', smooth=True, subdiv=True); web = Part('WingSkin', smooth=True); claw = Part('WingClaw', smooth=True)
    W = [V(p) for p in J['wing']]
    n = (W[2] - W[0]).normalized().cross(V(0, 1, 0)).normalized()
    if n.z < 0: n = -n
    back, hand = V(0, 1, 0), (W[3] - W[2]).normalized()
    loft(arm, [W[0], (W[0] + W[1]) / 2, W[1], (W[1] + W[2]) / 2, W[2], W[2].lerp(W[3], 0.5), W[3]],
         [(0.15, 0.12), (0.115, 0.095), (0.1, 0.085), (0.075, 0.065), (0.085, 0.07), (0.045, 0.036), 0], R_ARM,
         ['chest', 'wing1.L', 'wing2.L', 'wing3.L'], sides=8, up=tuple(n), cap1=False)
    # each finger: where it leaves the arm, its way and its length; the skin hangs between, its edge drawn in and torn
    F = [(0.12, back + V(-0.12, 0, -0.42), 0.78), (0.95, back + V(0.1, 0, -0.3), 0.98), (1.7, back + V(0.32, 0, -0.16), 1.12),
         (2.06, back * 0.9 + hand * 0.75, 1.16), (2.2, back * 0.42 + hand, 1.05), (2.9, hand, 0.1)]
    F = [(u, V(d).normalized(), L) for u, d, L in F]
    NU, NV = 6, 5
    for k in range(len(F) - 1):
        (u0, d0, L0), (u1, d1, L1) = F[k], F[k + 1]
        verts, faces, par, wts = [], [], [], []
        for i in range(NU + 1):
            f = i / NU; u = u0 + (u1 - u0) * f; p, w = wing_path(u)
            d = d0.lerp(d1, f).normalized(); L = L0 + (L1 - L0) * f
            L *= 1 - 0.2 * math.sin(math.pi * f) + (0.05 if i % 2 else -0.05) * (0 < i < NU)
            for j in range(NV + 1):
                v = j / NV
                verts.append(p + d * L * v - n * (0.1 * math.sin(math.pi * v * 0.8) * (0.5 + 0.5 * math.sin(math.pi * f))))
                wts.append(w)
        m = len(verts)
        verts += [p - n * 0.014 for p in verts]; wts += wts       # (two skins, so it shades from above and below)
        for i in range(NU):
            for j in range(NV):
                a = i * (NV + 1) + j; q = (a, a + NV + 1, a + NV + 2, a + 1)
                c = [((x // (NV + 1)) / NU, x) for x in q]
                uv = [((x % (NV + 1)) / NV, (k + (x // (NV + 1)) / NU) / 8) for x in q]
                faces.append(q); par.append(uv)
                faces.append(tuple(x + m for x in reversed(q))); par.append(list(reversed(uv)))
        b = len(web.verts)
        web.add(verts, faces, par, R_WEB, ['wing1.L'])
        for i, w in enumerate(wts): web.fixed[b + i] = w
        # the finger bone along the panel's first edge
        if k:
            p, w = wing_path(u0); b = len(arm.verts)
            pts = [p + d0 * L0 * v - n * (0.05 * math.sin(math.pi * v * 0.8)) for v in (0, 0.35, 0.7, 1.03)]
            loft(arm, pts, [0.038, 0.03, 0.022, 0], R_ARM, ['wing1.L'], sides=5, up=tuple(n), cap1=False)
            for i in range(b, len(arm.verts)): arm.fixed[i] = w
    p, w = wing_path(2.0)
    cone(claw, p + V(0, -0.03, 0.02), p + V(0.03, -0.24, 0.1), 0.04, ['wing2.L'], region=R_CLAW, sides=6, bend=V(0, -0.02, 0.06))
    return [(arm, True), (web, True), (claw, True)]

# ---------------------------------------------------------------- build
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
rig = make_rig()
segs = {b.name: (b.head_local.copy(), b.tail_local.copy()) for b in rig.data.bones}
skin = grow_body(); jaw = grow_jaw()

NODEF = [b for b in rig.data.bones if b.name.startswith(('wing', 'root', 'jaw'))]
for b in NODEF: b.use_deform = False
for o in bpy.data.objects: o.select_set(False)
skin.select_set(True); rig.select_set(True); bpy.context.view_layer.objects.active = rig
bpy.ops.object.parent_set(type='ARMATURE_AUTO')
for b in NODEF: b.use_deform = True
if not skin.vertex_groups: raise SystemExit('bone heat failed')
skin.modifiers.clear(); skin.parent = None
bpy.context.view_layer.objects.active = skin; skin.select_set(True)
bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL', limit=4)
bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
sme = skin.data
gname = {g.index: g.name for g in skin.vertex_groups}
bm0 = bmesh.new(); bm0.from_mesh(sme); bm0.verts.ensure_lookup_table(); bm0.faces.ensure_lookup_table()
bvh = BVHTree.FromBMesh(bm0)
def face_weights(fi, hit):
    f = bm0.faces[fi]; acc = {}
    for v in f.verts:
        d = max(1e-4, (v.co - hit).length)
        for g in sme.vertices[v.index].groups: acc[g.group] = acc.get(g.group, 0) + g.weight / d
    best = sorted(acc.items(), key=lambda kv: -kv[1])[:4]; tot = sum(w for _, w in best)
    return {gname[g]: w / tot for g, w in best}
def cast(o, d):
    hit, n, fi, _ = bvh.ray_cast(V(o), V(d).normalized())
    return (hit, n, fi) if hit is not None else None
def surface(c, d): return cast(V(c) + V(d).normalized() * 2.0, -V(d))

EYES = []
for X in (1, -1):
    h = surface(hp(0.27, 0.115 * X, 0.055), HF * 0.85 + V(0.55 * X, 0, 0))
    if not h: raise SystemExit('eye missed the head')
    EYES.append(h)

# --- the mane: shaggy dark locks from behind the face down the neck to the breast, lying back in rings
mane = Part('Mane', smooth=True)
def lock(hit, nrm, fi, flow, ln, w, lift):
    flow = V(flow).normalized(); d = ((flow - nrm * flow.dot(nrm)).normalized() + nrm * lift).normalized()
    side = nrm.cross(d).normalized(); b = len(mane.verts); droop = V(0, 0.2, -1) * 0.12 * ln
    pts = [hit - nrm * 0.04, hit + d * ln * 0.4, hit + d * ln * 0.75 + droop * 0.5, hit + d * ln + droop]
    loft(mane, pts, [(w * 0.5, w * 0.36), (w * 0.46, w * 0.3), (w * 0.26, w * 0.17), 0], R_LOCK, ['chest'], sides=5,
         up=tuple(nrm), cap1=False, extra=R.random())
    fw = face_weights(fi, hit)
    for i in range(b, len(mane.verts)): mane.fixed[i] = fw
A = CC - hp(-0.06, 0, 0.0); AD = A.normalized()
SIDE = V(1, 0, 0); BACK = SIDE.cross(AD).normalized()
if BACK.y < 0: BACK = -BACK
for ri, (t, n_, L, w, span, lift) in enumerate([(-0.06, 13, 0.34, 0.17, 180, 0.62), (0.1, 13, 0.4, 0.18, 180, 0.42), (0.27, 12, 0.42, 0.19, 180, 0.3),
                                         (0.45, 12, 0.42, 0.19, 180, 0.24), (0.64, 11, 0.4, 0.19, 180, 0.2), (0.86, 7, 0.36, 0.18, 75, 0.16)]):
    c = hp(-0.06, 0, 0.0) + A * t
    for k in range(n_):
        a = -180 + 360 * (k + 0.5 * (ri % 2)) / n_ if span == 180 else 180 - span + 2 * span * (k + 0.5) / n_
        th = rad(a); o = (BACK * math.cos(th) + SIDE * math.sin(th)).normalized()
        h = surface(c, o)
        if not h or (h[0] - H).dot(HF) > 0.12 * HK: continue
        lock(*h, AD * 0.7 + V(0, 0.8, -0.1) + o * 0.25, L * R.uniform(0.85, 1.15), w * R.uniform(0.9, 1.1), lift)

# (over the crown, from the brow back, standing up)
for f_, n_, L, lift in ((0.17, 4, 0.26, 0.75), (0.07, 5, 0.34, 0.7), (-0.04, 6, 0.4, 0.6)):
    for k in range(n_):
        xx = (k - (n_ - 1) / 2) * 0.095
        h = cast(hp(f_ - 0.5 * abs(xx) ** 2, xx, 0.9), -UP)
        if h: lock(*h, -HF + V(xx * 1.6, 0, 0.1), L * R.uniform(0.85, 1.15), 0.15, lift)

# --- the ears: tall and pointed, standing up and out of the mane
ears = Part('Ears', smooth=True)
for X in (1, -1):
    b0 = hp(0.0, 0.18 * X, 0.16); tip = b0 + V(0.24 * X, 0.08, 0.46)
    loft(ears, [b0, b0.lerp(tip, 0.35) + V(0.02 * X, 0, 0), b0.lerp(tip, 0.7) + V(0.015 * X, 0, 0), tip],
         [(0.075, 0.035), (0.085, 0.03), (0.05, 0.02), 0], R_EAR, ['head'], sides=8, up=(0, -1, 0.2), cap1=False)
for i in range(len(ears.verts)): ears.fixed[i] = {'head': 1.0}

# --- the teeth: two long fangs above, two shorter below, a row of small ones between; the tongue on the jaw
teeth = Part('Teeth', smooth=True)
def fixed_from(part, b, w):
    for i in range(b, len(part.verts)): part.fixed[i] = w
for X in (1, -1):
    h = cast(hp(0.46, 0.1 * X, -0.5), UP)
    if h: cone(teeth, h[0] + UP * 0.03, h[0] - UP * 0.17 * HK, 0.03, ['head'], region=R_TOOTH, sides=6, bend=HF * 0.02)
for x in (-0.05, 0.0, 0.05):
    h = cast(hp(0.54, x, -0.5), UP)
    if h: cone(teeth, h[0] + UP * 0.02, h[0] - UP * 0.055, 0.016, ['head'], region=R_TOOTH, sides=5, n=3)
fixed_from(teeth, 0, {'head': 1.0}); b = len(teeth.verts)
JU = V(1, 0, 0).cross(JD).normalized(); JU = JU if JU.z > 0 else -JU
for x, L in ((0.075, 0.12), (-0.075, 0.12), (0.035, 0.05), (-0.035, 0.05)):
    q = HINGE + (JD * 0.42 + V(x, 0, 0) + JU * 0.02) * HK
    cone(teeth, q, q + JU * L, 0.024 if L > 0.1 else 0.015, ['jaw'], region=R_TOOTH, sides=5, n=4)
loft(teeth, [HINGE + JD * 0.12 + JU * 0.06, HINGE + JD * 0.26 + JU * 0.07, HINGE + JD * 0.38 + JU * 0.05], [(0.06, 0.02), (0.055, 0.02), 0],
     R_MOUTH, ['jaw'], sides=7, cap1=False)
fixed_from(teeth, b, {'jaw': 1.0})
# the back of the mouth, dark, so nothing pale shows between the jaws
b = len(teeth.verts)
loft(teeth, [HINGE + HF * 0.02, HINGE + (HF + JD).normalized() * 0.2, HINGE + (HF + JD).normalized() * 0.32], [(0.13, 0.05), (0.11, 0.045), (0.07, 0.02)],
     R_MOUTH, ['head'], sides=8, extra=1.0)
fixed_from(teeth, b, {'head': 1.0})

# --- claws: four black hooks to a paw
claws = Part('Claws', smooth=True)
for cy, bone, L in ((-0.74, 'fingers.L', 0.15), (0.44, 'toe.L', 0.11)):
    for k in range(4):
        x = 0.31 + (k - 1.5) * 0.07
        h = cast((x, cy - 0.6, 0.075), (0, 1, 0))
        if not h: continue
        b = len(claws.verts); q = h[0]
        cone(claws, q + V(0, 0.04, 0.01), q + V((k - 1.5) * 0.015, -L, -0.055), 0.03, [bone], region=R_CLAW, sides=6, bend=V(0, -0.02, 0.05))
        fixed_from(claws, b, {bone: 1.0})

# --- the tail: rings of plate narrowing to a neck, then the pale bulb and its black sting hooked forward and down
tail = Part('Tail', smooth=True)
T = [V(p) for p in J['tail']]
from dragonkit import resample
path, fr = resample([T[0] + (T[1] - T[0]) * 0.15] + T[1:], 15)
for i in range(len(path) - 1):
    a, c = path[i], path[i + 1]; f = i / (len(path) - 2); r = 0.115 - 0.05 * f
    bi = min(4, int(fr[i] * 5 + 0.2)); b = len(tail.verts)
    up = (0, -0.4, 1)
    loft(tail, [a - (c - a) * 0.12, a.lerp(c, 0.45), a.lerp(c, 1.05)], [(r * 0.82, r * 0.82), (r, r * 1.08), (r * 1.02, r * 1.16)], R_TAIL,
         ['tail_0'], sides=8, up=up, extra=f)
    fixed_from(tail, b, {f'tail_{bi}': 1.0})
te = path[-1]; b = len(tail.verts)
loft(tail, [te + V(0, 0.03, -0.06), te + V(0, -0.02, 0.05), te + V(0, -0.12, 0.13), te + V(0, -0.24, 0.12), te + V(0, -0.33, 0.04)],
     [(0.06, 0.06), (0.125, 0.12), (0.15, 0.145), (0.11, 0.105), (0.04, 0.04)], R_STING, ['tail_4'], sides=10, up=(0, 0.6, 1))
cone(tail, te + V(0, -0.27, 0.1), te + V(0, -0.44, -0.2), 0.058, ['tail_4'], region=R_CLAW, sides=7, bend=V(0, -0.08, 0.05), n=6)
fixed_from(tail, b, {'tail_4': 1.0})

tmp = bpy.data.materials.new('tmp')
for ob, reg in ((skin, R_SKIN), (jaw, R_JAW)):
    for lname, val in (('par', (0.0, 0.0)), ('reg', (reg / 16 + 1 / 32, 0.0))):
        uvl = ob.data.uv_layers.new(name=lname)
        for l in uvl.data: l.uv = val
    ob.data.materials.append(tmp)
obs = [skin, jaw]
for part, both in [(mane, False), (ears, False), (teeth, False), (claws, True), (tail, False)] + wing_parts():
    obs.append(build_part(part, rig, segs, tmp, False))
    if both: obs.append(build_part(part, rig, segs, tmp, True))
    print('PART', part.name, sum(len(p.vertices) - 2 for p in obs[-1].data.polygons) * (2 if both else 1))
body = join(obs, 'Wyvern_Body')
print('BODY triangles', sum(len(p.vertices) - 2 for p in body.data.polygons))

# ---------------------------------------------------------------- painting
PAL = dict(tan=rgb(212, 140, 54), tan_d=rgb(122, 64, 28), tan_l=rgb(248, 212, 142), spot=rgb(82, 38, 22), face=rgb(222, 206, 184),
           face_d=rgb(140, 112, 98), mane=rgb(88, 46, 26), mane_d=rgb(34, 17, 14), mane_l=rgb(158, 92, 46), claw=rgb(30, 28, 34),
           claw_l=rgb(134, 132, 146), tooth=rgb(250, 240, 212), tooth_d=rgb(190, 152, 100), tail=rgb(112, 88, 112), tail_d=rgb(52, 38, 58),
           tail_l=rgb(182, 156, 176), bulb=rgb(226, 178, 166), bulb_d=rgb(150, 92, 100), arm=rgb(214, 122, 38), arm_d=rgb(132, 62, 24), arm_l=rgb(250, 186, 92),
           web=rgb(206, 142, 136), web_d=rgb(134, 76, 84), web_l=rgb(250, 230, 212), mouth=rgb(168, 52, 58), mouth_d=rgb(48, 12, 18), nose=rgb(48, 30, 32))

def spots(pos, cell, seed):
    """How much of a rosette (a broken dark ring) each point is on: one in each jittered cell."""
    P = pos / cell; base = np.floor(P); best = np.full(P.shape[:2], 9.0, np.float32); which = np.zeros(P.shape[:2], np.float32)
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for dz in (-1, 0, 1):
                c = base + np.array([dx, dy, dz], np.float32)
                h = np.modf(np.abs(np.sin(c @ np.array([[12.98, 39.34, 73.15], [78.23, 11.13, 52.23], [37.71, 83.15, 9.15]], np.float32) + seed)) * 43758.5)[0]
                d = np.linalg.norm(P - c - 0.2 - 0.6 * h, axis=2)
                m = d < best; best = np.where(m, d, best); which = np.where(m, h[..., 0], which)
    r = 0.24 + 0.14 * which
    return (1 - ss(0.07, 0.13, np.abs(best - r))) * (which > 0.18) + (1 - ss(0.05, 0.12, best)) * (which <= 0.35)

def paint(maps):
    pos, nor, par, ext, ao = (maps[k] for k in ('pos', 'nor', 'par', 'ext', 'ao'))
    hh, ww = pos.shape[:2]
    reg = np.floor(par[..., 2] * 16).astype(int); s, t, kind = par[..., 0], par[..., 1], ext[..., 0]
    p3 = pos[..., :3].astype(np.float32); x, y, z = p3[..., 0], p3[..., 1], p3[..., 2]
    nz = nor[..., 2]; rng = np.random.default_rng(5)
    def mx(a, b, k):
        k = np.asarray(k); k = k[..., None] if k.ndim == 2 else k
        return a * (1 - k) + b * k
    rel = p3 - np.array(H, np.float32)
    f, u = rel @ np.array(HF, np.float32) / HK, rel @ np.array(UP, np.float32) / HK
    fur = 0.5 + 0.5 * np.sin(z * 90 + 6 * np.sin(x * 31) + 5 * np.sin(y * 27))
    body = mx(PAL['tan'], PAL['tan_l'], ss(0.1, -0.8, nz) * 0.75)
    body = mx(body, PAL['tan_d'], ss(0.45, 0.95, nz) * 0.45 + 0.12 * fur)
    where = np.maximum(ss(0.05, 0.3, y) * ss(0.35, 0.6, z), ss(0.95, 0.8, z) * ss(0.25, 0.4, z) * (y < -0.2)) * ss(0.12, 0.2, np.abs(x)) + ss(0.3, 0.7, nz) * ss(-0.2, 0.1, y)
    body = mx(body, PAL['spot'], spots(p3, 0.135, 3.0) * ss(0.42, 0.5, 0.5 + 0.5 * np.sin(x * 47 + 2) * np.sin(y * 53) + 0.35 * np.sin(z * 59 + x * 20)) * np.clip(where, 0, 1) * ss(-0.5, -0.1, nz) * 0.9)
    body = mx(body, PAL['tan_l'], ss(0.2, 0.06, z) * 0.35)
    # the dark mane's own ground: the neck and breast under the locks
    ta = (p3 - np.array(hp(-0.06, 0, 0), np.float32)) @ np.array(AD, np.float32) / A.length
    neck = (1 - ss(0.8, 0.95, ta)) * (1 - ss(-0.36, -0.22, y)) * (1 - ss(0.02, 0.12, f) * ss(-0.36, -0.28, u))
    body = mx(body, PAL['mane_d'], neck)
    # the face: bone-pale, darker down the bridge and in the folds of the snarl, a dark nose
    fc = mx(PAL['face'], PAL['face_d'], ss(0.1, 0.8, nz) * 0.25 + 0.12 * fur)
    fc = mx(fc, PAL['tan_d'], ss(0.3, 0.12, f) * 0.75)
    fc = mx(fc, PAL['mane_d'], ss(0.03, 0.0, np.abs(u + 0.16 - 0.1 * f)) * ss(0.3, 0.34, f) * 0.8)     # (the line of the lip)
    fc = mx(fc, PAL['mane'], ss(0.1, 0.2, np.abs(x)) * ss(0.02, -0.06, np.abs(u - 0.1) - 0.05) * ss(0.4, 0.3, f) * 0.6)
    wr = 0.5 + 0.5 * np.sin(f * 78 + np.abs(x) * 20)
    fc = mx(fc, PAL['face_d'] * 0.75, ss(0.6, 0.95, wr) * ss(0.3, 0.36, f) * (1 - ss(0.48, 0.54, f)) * ss(-0.08, 0.02, u) * 0.75)
    fc = mx(fc, PAL['nose'], ss(0.61, 0.63, f) * ss(-0.065, -0.045, u) * (1 - ss(0.06, 0.08, np.abs(x))))
    fc = mx(fc, PAL['mouth_d'], ss(-0.5, -0.85, nz) * ss(0.2, 0.3, f))
    for e in [h[0] for h in EYES]:
        d = np.linalg.norm(p3 - np.array(e, np.float32), axis=2)
        fc = mx(fc, PAL['mane_d'], (1 - ss(0.05, 0.1, d)) * 0.92)
    head = ss(0.04, 0.12, f) * ss(-0.36, -0.28, u)
    col = mx(body, fc, head)
    jw = mx(PAL['face'], PAL['face_d'], ss(0.0, -0.8, nz) * 0.5); jw = mx(jw, PAL['mouth_d'], ss(0.45, 0.75, nz))
    def put(r, c):
        nonlocal col
        col = np.where((reg == r)[..., None], c, col)
    put(R_JAW, jw)
    round_ = np.abs(((t + 0.5) % 1.0) - 0.5) * 2
    lk = mx(PAL['mane_d'], PAL['mane'], ss(0.0, 0.5, s)); lk = mx(lk, PAL['mane_l'], ss(0.45, 1.0, s) * (0.25 + 0.6 * kind))
    lk = mx(lk, PAL['mane_d'], (0.5 + 0.5 * np.sin(t * TAU * 5)) * 0.35)
    put(R_LOCK, lk)
    er = mx(PAL['tan'], PAL['mane'], ss(0.3, 1.0, s)); er = mx(er, PAL['web'] * 0.8, (round_ < 0.3) * ss(0.95, 0.6, s) * 0.8)
    put(R_EAR, er)
    put(R_TOOTH, mx(PAL['tooth_d'], PAL['tooth'], ss(0.0, 0.45, s)))
    put(R_CLAW, mx(PAL['claw'], PAL['claw_l'], ss(0.15, 0.5, s) * (1 - ss(0.6, 0.9, s)) * (round_ < 0.4) * 0.7))
    put(R_MOUTH, np.where((kind > 0.5)[..., None], PAL['mouth_d'], PAL['mouth']))
    tl = mx(PAL['tail'], PAL['tail_l'], ss(0.35, 0.9, s) * (1 - round_) * 0.8); tl = mx(tl, PAL['tail_d'], (1 - ss(0.05, 0.3, s)) * 0.9 + ss(0.6, 1.0, round_) * 0.35)
    tl = mx(tl, PAL['tan_d'], (1 - ss(0.0, 0.2, kind)) * 0.6)
    put(R_TAIL, tl)
    put(R_STING, mx(mx(PAL['bulb'], PAL['bulb_d'], ss(0.4, 1.0, round_) * 0.6), PAL['bulb_d'], ss(0.75, 1.0, s) + 0.35 * (1 - ss(0.0, 0.25, s))))
    am = mx(PAL['arm'], PAL['arm_d'], ss(0.5, 1.0, round_) * 0.6); am = mx(am, PAL['arm_l'], (1 - ss(0.0, 0.35, round_)) * 0.55)
    am = mx(am, PAL['mane_d'], ss(0.78, 1.0, s) * 0.85)
    put(R_ARM, am)
    # the wings' skin: orange by the arm, a dusty pink, paling to cream at its torn edge; fine veins, creases by the fingers
    pf = (t * 8) % 1.0; cr = np.minimum(pf, 1 - pf) * 2
    wb = mx(PAL['web_d'], PAL['web'], ss(0.0, 0.4, cr) * 0.65 + 0.35); wb = mx(wb, PAL['web_l'], ss(0.45, 1.0, s) * (0.45 + 0.4 * cr))
    wb = mx(wb, PAL['arm'], (1 - ss(0.0, 0.3, s)) * 0.75)
    vein = 1 - ss(0.0, 0.12, np.abs(np.sin(pf * 12 + 3.5 * np.sin(s * 7 + np.floor(t * 8)) )))
    wb = mx(wb, PAL['web_d'], vein * 0.28 * ss(0.1, 0.4, s) * (1 - ss(0.75, 1.0, s)))
    wb = mx(wb, PAL['arm_d'], ss(0.95, 1.0, s) * 0.5)
    put(R_WEB, wb)
    light = 0.84 + 0.22 * np.clip(nz, -1, 1); light = np.where(reg == R_WEB, 0.96, light)
    occ = 0.5 + 0.5 * np.clip(ao[..., 0], 0, 1) ** 1.1
    occ = np.where((reg == R_LOCK) | (reg == R_WEB), 0.7 + 0.3 * np.clip(ao[..., 0], 0, 1), occ)
    col = col * (light * occ)[..., None] * blotch(hh, ww, rng, cells=(16, 16), amt=0.05)[..., None]
    return np.clip(col, 0, 1)

maps = bake_maps(body, 1024)
from PIL import Image
Image.fromarray((np.flipud(paint(maps)) * 255 + 0.5).astype(np.uint8)).save(f'{OUT}/wyvern_texture.png')
TEX = bpy.data.images.load(f'{OUT}/wyvern_texture.png'); TEX.pack()
mat = bpy.data.materials.new('wyvern'); mat.use_nodes = True
bsdf = mat.node_tree.nodes['Principled BSDF']
tx = mat.node_tree.nodes.new('ShaderNodeTexImage'); tx.image = TEX
mat.node_tree.links.new(tx.outputs[0], bsdf.inputs['Base Color'])
bsdf.inputs['Roughness'].default_value = 0.85; bsdf.inputs['Metallic'].default_value = 0.0
body.data.materials.clear(); body.data.materials.append(mat)
for n in ('par', 'reg'): body.data.uv_layers.remove(body.data.uv_layers[n])

# --- the eyes: amber, slanted under the brow, a dark pupil
obs = []
for h in EYES:
    c = h[0] - h[1] * 0.012
    n_ = h[1]
    for r, sq, mat_ in ((0.05, (0.7, 1.35, 0.46), 'eye'), (0.02, (0.6, 0.75, 1.05), 'pupil')):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=r)
        e = bpy.context.active_object
        e.location = c + (n_ * 0.03 + V(0, -0.006, 0)) * (mat_ == 'pupil')
        e.rotation_euler = (Quaternion(n_, rad(-26 if n_.x > 0 else 26)) @ n_.to_track_quat('X', 'Z')).to_euler(); e.scale = sq  # (the inner corner low)
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        e['kind'] = mat_
        g = e.vertex_groups.new(name='head'); g.add(list(range(len(e.data.vertices))), 1.0, 'REPLACE')
        for p in e.data.polygons: p.use_smooth = True
        obs.append(e)
gm = glow_material('wyvern', (1.0, 0.72, 0.15), 0.35)
pm = bpy.data.materials.new('wyvern_pupil'); pm.use_nodes = True
pm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.02, 0.015, 0.01, 1)
for e in obs:
    e.data.materials.clear(); e.data.materials.append(gm if e['kind'] == 'eye' else pm)
eye = join(obs, 'Wyvern_Eyes')
for ob in (body, eye):
    ob.parent = rig; ob.modifiers.new('Armature', 'ARMATURE').object = rig
tris = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in (body, eye))
print('WYVERN triangles', tris, 'bones', len(rig.data.bones))

# ---------------------------------------------------------------- clips
def key_clip(name, frames, fn, poser):
    act = bpy.data.actions.new(name); act.use_fake_user = True
    rig.animation_data_create(); rig.animation_data.action = act
    for f in range(frames + 1):
        pose = fn(f / frames)
        for pb in rig.pose.bones:
            pb.rotation_mode = 'QUATERNION'
            rots, off = pose.get(pb.name, ([], None))
            pb.rotation_quaternion = poser.q(pb.name, rots) if rots else (1, 0, 0, 0)
            pb.location = poser.loc(pb.name, off) if off is not None else V(0, 0, 0)
            pb.keyframe_insert('rotation_quaternion', frame=f)
            if pb.name in ('root', 'hips'): pb.keyframe_insert('location', frame=f)
    return act

TWIST = 55  # (and turned on the arm so the feathers hang outward: their face toward the front, as in the old world)
WUP = 48   # the wings at rest in the clips: raised in a V (as the gryphon's: the old world's stand with their wings up)
def clips():
    poser = Poser(rig)
    nT = len(J['tail']) - 1
    def wings(up, mid=0.0, tip=0.0, sweep=0.0, tsweep=0.0, twist=0.0):
        d = {}
        for s, X in (('L', 1), ('R', -1)):
            d[f'wing1.{s}'] = ([(X_, rad(-twist)), (Y_, -X * rad(up)), (Z_, X * rad(sweep))], None)
            d[f'wing2.{s}'] = ([(Y_, -X * rad(mid))], None)
            d[f'wing3.{s}'] = ([(Y_, -X * rad(tip)), (Z_, X * rad(tsweep))], None)
        return d
    def stand(k=1.0):  # the wings' resting V: raised, the hand bent back down a little, swept back
        return wings(WUP * k, 8 * k, -14 * k, -14 * k, 18 * k, TWIST * k)
    def tail(amp, ph, lift=0.0):
        return {f'tail_{i}': ([(Z_, rad(amp) * (0.4 + 0.15 * i) * math.sin(ph - i * 0.7)), (X_, rad(lift))], None)
                for i in range(nT)}
    def neck(pitch, yaw=0.0):
        return {f'neck_{i}': ([(X_, rad(pitch) / 3), (Z_, rad(yaw) / 3)], None) for i in range(3)}
    # Idle: breathing, the raised wings easing open and shut, the tail swishing, the head turning to look about
    def idle(t):
        ph = TAU * t
        return merge(stand(), wings(5 * math.sin(ph), 3 * math.sin(ph - 0.6), 4 * math.sin(ph - 1.0)), tail(10, ph, 0),
                     neck(3 * math.sin(ph), 14 * math.sin(ph)), {'head': ([(X_, rad(-3 * math.sin(ph + 1))), (Y_, rad(6 * math.sin(ph)))], None)},
                     {'chest': ([(X_, rad(-1.5 * math.sin(ph)))], None), 'hips': ([], (0, 0, 0.012 * math.sin(2 * ph)))},
                     {'jaw': ([(X_, rad(3 + 3 * math.sin(ph)))], None)})
    key_clip('Idle', 48, idle, poser)
    # Run: a bounding lope, the forelegs reaching together and the hind legs driving, the wings beating once a stride
    def run(t):
        ph = TAU * t; d = {}
        for s, X, ofs in (('L', 1, 0.0), ('R', -1, 0.35)):
            pb, pf = ph + ofs, ph + ofs + math.pi
            d[f'thigh.{s}'] = ([(X_, rad(-30) * math.sin(pb))], None)
            d[f'shin.{s}'] = ([(X_, rad(28) * max(0, math.sin(pb + 1.2)))], None)
            d[f'foot.{s}'] = ([(X_, rad(-22) * max(0, math.sin(pb + 1.6)))], None)
            d[f'upperarm.{s}'] = ([(X_, rad(-34) * math.sin(pf))], None)
            d[f'forearm.{s}'] = ([(X_, rad(-42) * max(0, math.sin(pf + 1.3)))], None)
            d[f'hand.{s}'] = ([(X_, rad(28) * max(0, math.sin(pf + 1.8)))], None)
        bob = 0.05 * math.cos(ph)
        a = math.sin(ph)
        return merge(d, wings(30 + 30 * a, 12 * math.sin(ph - 0.7), 16 * math.sin(ph - 1.3) - 8, -10, 14),
                     tail(10, ph, -6), neck(-8 + 5 * math.cos(ph)),
                     {'hips': ([(X_, rad(4) * math.cos(ph))], (0, 0, bob))}, {'jaw': ([(X_, rad(6))], None)})
    key_clip('Run', 16, run, poser)
    # Strike: rear up on the haunches with the wings thrown high and the talons drawn up (to 45%), then lunge: the
    # jaws driving down and the claws raking out ahead, landing at 55%; back to standing
    def strike(t):
        wind = sm(t / 0.42) * (1 - sm((t - 0.45) / 0.12))
        hit = sm((t - 0.44) / 0.12) * (1 - sm((t - 0.68) / 0.32))
        d = {}
        for s in ('L', 'R'):
            d[f'upperarm.{s}'] = ([(X_, rad(-50 * wind - 40 * hit))], None)
            d[f'forearm.{s}'] = ([(X_, rad(-70 * wind + 30 * hit))], None)
            d[f'hand.{s}'] = ([(X_, rad(30 * wind - 20 * hit))], None)
            d[f'fingers.{s}'] = ([(X_, rad(-30 * wind + 30 * hit))], None)
            d[f'thigh.{s}'] = ([(X_, rad(26 * wind - 10 * hit))], None)   # (the hind feet kept on the ground)
            d[f'shin.{s}'] = ([(X_, rad(10 * wind))], None)
            d[f'foot.{s}'] = ([(X_, rad(-8 * wind))], None)
        return merge(stand(1 - 0.3 * hit), d, wings(34 * wind - 40 * hit, 10 * wind - 16 * hit, 12 * wind - 20 * hit, -8 * wind, 14 * wind),
                     {'hips': ([(X_, rad(-30 * wind + 14 * hit))], (0, 0.12 * wind - 0.3 * hit, -0.04 * wind))},
                     neck(-26 * wind + 34 * hit), {'head': ([(X_, rad(-16 * wind + 22 * hit))], None),
                     'jaw': ([(X_, rad(4 + 32 * (wind + 0.6 * hit)))], None)}, tail(14, TAU * t, 10 * wind))
    key_clip('Strike', 24, strike, poser)
    # Hit: a flinch, the head thrown back and aside, the wings flaring
    def hit(t):
        e = math.sin(math.pi * sm(t)) * (1 - 0.3 * t)
        return merge(stand(), wings(16 * e, 6 * e, 12 * e), neck(-20 * e, 16 * e), {'head': ([(X_, rad(-14 * e))], None)},
                     {'chest': ([(X_, rad(-6 * e)), (Y_, rad(5 * e))], None), 'hips': ([], (0, 0.12 * e, 0))},
                     {'jaw': ([(X_, rad(4 + 26 * e))], None)}, tail(16 * e, 1.0))
    key_clip('Hit', 12, hit, poser)
    # Death: the legs give way, it slumps onto its breast and rolls onto one side, the neck flopping to the ground,
    # the wings falling open across the ground
    def death(t):
        k = sm(t / 0.6); k2 = sm((t - 0.25) / 0.6)
        d = {}
        for s, X in (('L', 1), ('R', -1)):
            d[f'thigh.{s}'] = ([(Y_, -X * rad(50) * k), (X_, rad(-25) * k)], None); d[f'shin.{s}'] = ([(X_, rad(40) * k)], None)
            d[f'upperarm.{s}'] = ([(Y_, -X * rad(45) * k), (X_, rad(-30) * k)], None); d[f'forearm.{s}'] = ([(X_, rad(-50) * k)], None)
        return merge(stand(1 - k2), d, wings(-18 * k2, -6 * k2, -8 * k2, -6 * k2, 0),
                     {'hips': ([(Y_, rad(16) * k)], (0, 0, -0.52 * k))},
                     neck(40 * k2, 40 * k2), {'head': ([(X_, rad(12 * k2)), (Y_, rad(28) * k2)], None)},
                     tail(25 * k2, 1.5, 6 * k2), {'jaw': ([(X_, rad(4 + 24 * k2))], None)})
    key_clip('Death', 30, death, poser)
    rig.animation_data.action = None
    for pb in rig.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0)

clips()
bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/wyvern.blend')
export(rig, [body, eye], f'{OUT}/wyvern.glb')
