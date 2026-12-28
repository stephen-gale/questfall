# Northrend's great beasts, in the broad Vanilla WoW style, on the bull rig of Quaternius's Ultimate Animated Animals
# (KayKit has no quadruped), its neck and head bones moved to each beast's; the bull's clips kept. Smooth metaball bodies
# under painted fur with hanging locks along the flanks:
#
#   mammoth     a high domed head with a topknot, a ridged trunk to the ground, great curling ivory tusks, the back
#               sloping to a low rump, brown fur in long skirts over stone-grey legs.
#   mammothcalf the same, its tusks only just through
#   rhino       low and vast: a mountain of pale fur over blue-grey hide, the head carried near the ground, a great
#               upswept nose horn and a row of bony plates climbing the brow and neck, white nails.
#   shoveltusk  a black shaggy bull moose: a long mask of bleached bone from the nose up into broad branching antlers, two
#               shovel-ended tusks scooping out and up from the jaw, pale hindquarters.
#
#   python scripts/blender/northbeasts.py <dir with Bull.gltf> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import bpy, math, sys, os, random
import numpy as np
from mathutils import Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from elemkit import V, Part, BODY, EYE, rgb, mix, ss, fbm
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, FORM = os.path.abspath(args[1]), args[2]
CALF = FORM == 'mammothcalf'      # (WoW's calves have no tusks to speak of)
if CALF: FORM = 'mammoth'
assert FORM in ('mammoth', 'rhino', 'shoveltusk')
MAM, RHI, SHO = (FORM == f for f in ('mammoth', 'rhino', 'shoveltusk'))
rig = K.adopt(f'{args[0]}/Bull.gltf', OUT, 'Beast_Rig', 'AnimalArmature')
K.POS, K.AO_DIST = 0.075, 0.6
B, X = K.blob, V((1, 0, 0))
FUR, IVORY, PLATE, NAIL, NOSE, HEAD, SKIN, TONGUE, SHINE = 3, 4, 6, 7, 8, 9, 10, 12, 13
R = random.Random(5)
# ---- The neck and head bones moved to where this beast carries them ----
NECK = {'mammoth': [(0, -1.7, 3.6), (0, -2.1, 3.85), (0, -2.45, 4.05), (0, -2.8, 4.2)],
        'rhino': [(0, -1.8, 2.9), (0, -2.3, 2.6), (0, -2.75, 2.25), (0, -3.15, 1.85)],
        'shoveltusk': [(0, -1.8, 3.15), (0, -2.2, 3.2), (0, -2.6, 3.25), (0, -3.0, 3.3)]}[FORM]
NECK = [V(p) for p in NECK]
HF = {'mammoth': V((0, -0.55, -0.83)), 'rhino': V((0, -0.95, -0.3)), 'shoveltusk': V((0, -0.62, -0.78))}[FORM].normalized()
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT'); eb = rig.data.edit_bones
for i in range(3): b = eb[f'Neck{i + 1}']; b.use_connect = False; b.head, b.tail = NECK[i], NECK[i + 1]
h = eb['Head']; h.use_connect = False; h.head = NECK[3]; h.tail = NECK[3] + HF * 0.93
bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update()
H = NECK[3]; UP = HF.cross(X).normalized()
if UP.z < 0: UP = -UP
hp = lambda f, x, u: H + HF * f + X * x + UP * u
HQ = V((0, 1, 0)).rotation_difference(HF)

# ---- The body: trunk, shoulders, haunches, pillar legs ----
mb, mbo = K.family('body', 0.07)
T = {'mammoth': [(-1.5, 3.0, 1.0, 1.0, 1.0, 1.15), (-1.15, 4.35, 0.82, 1.0, 1.05, 1.0), (-0.4, 3.35, 0.95, 1.0, 1.2, 1.0), (0.6, 3.05, 0.95, 1.0, 1.1, 0.95), (1.5, 2.6, 0.82, 1.05, 0.95, 1.0), (0.1, 2.5, 0.9, 1.05, 1.7, 0.75), (-2.0, 3.6, 0.8, 0.95, 0.9, 1.1)],
     'rhino': [(-1.6, 2.7, 1.05, 1.1, 1.0, 1.0), (-1.1, 3.6, 0.85, 1.05, 1.2, 1.0), (-0.75, 4.15, 0.72, 1.0, 1.4, 1.1), (-0.2, 3.3, 1.0, 1.15, 1.2, 0.95), (0.9, 2.95, 1.0, 1.15, 1.1, 0.95), (1.7, 2.6, 0.9, 1.1, 0.9, 0.95), (0.0, 1.85, 1.0, 1.2, 1.8, 0.8), (-2.3, 2.4, 0.85, 1.0, 0.95, 0.95)],
     'shoveltusk': [(-1.5, 2.75, 0.95, 0.95, 1.0, 1.15), (-1.2, 3.55, 0.75, 0.95, 1.2, 1.0), (-0.3, 3.05, 0.9, 0.95, 1.2, 0.95), (0.7, 2.85, 0.82, 0.95, 1.1, 0.95), (1.6, 2.75, 0.78, 0.95, 0.95, 1.0), (-0.1, 2.4, 0.78, 0.95, 1.6, 0.7), (-2.15, 3.05, 0.78, 0.9, 0.95, 1.05)]}[FORM]
for y, z, r, sx, sy, sz in T: B(mb, V((0, y, z)), r, sx, sy, sz)
rf, rb_ = {'mammoth': (0.5, 0.5), 'rhino': (0.52, 0.48), 'shoveltusk': (0.34, 0.32)}[FORM]
lx = {'mammoth': 0.74, 'rhino': 0.86, 'shoveltusk': 0.6}[FORM]
for s in (1, -1):
    x = lx * s
    B(mb, V((x * 0.86, -1.85, 2.5)), 0.72 if not SHO else 0.58, 0.85, 1.05, 1.2); B(mb, V((x * 0.86, 1.65, 2.45)), 0.74 if not SHO else 0.62, 0.85, 1.1, 1.15)
    K.tube(mb, V((x, -1.95, 2.0)), V((x, -2.0, 1.15)), rf * 1.1, rf * 0.92, 5); K.tube(mb, V((x, -1.98, 1.1)), V((x, -1.95, 0.4)), rf * 0.88, rf * 0.92, 4)
    K.tube(mb, V((x * 0.95, 1.75, 2.1)), V((x, 2.35, 1.35)), rb_ * 1.3, rb_ * 0.98, 5); K.tube(mb, V((x, 2.4, 1.25)), V((x, 2.3, 0.4)), rb_ * 0.9, rb_ * 0.92, 4)
    if not SHO:
        B(mb, V((x, -2.05, 0.25)), rf * 1.18, 1.0, 1.1, 0.55); B(mb, V((x, 2.2, 0.25)), rb_ * 1.18, 1.0, 1.1, 0.55)
K.tube(mb, NECK[0] + V((0, 0, -0.35)), NECK[3] + V((0, 0.1, -0.25)), 0.85 if not SHO else 0.66, 0.7 if not SHO else 0.55, 5, sx=0.95)
body = K.to_mesh(mbo, 'body', voxel=0.055, ratio=0.085, smooth_it=4)
SIDES = 'LR'
BONES = ['Back', 'Torso', 'Torso2', 'Torso3', 'Neck1', 'Neck2', 'Neck3', 'Head'] + [f'{n}.{q}' for n in ('FrontUpperLeg', 'FrontLowerLeg', 'BackLeg', 'BackUpperLeg', 'BackLowerLeg') for q in SIDES]
K.soft_weights(body, BONES, power=5, t0={f'{n}.{q}': 0.3 for n in ('FrontUpperLeg', 'BackLeg') for q in SIDES}, bias={'Head': 1.5})
for v in body.data.vertices:
    o = 'R' if v.co.x > 0 else 'L'
    if v.co.z < 2.2:
        for n in BONES:
            if n.endswith('.' + o): body.vertex_groups[n].remove([v.index])
    if v.co.z < 1.5:
        for n in ('Back', 'Torso', 'Torso2', 'Torso3', 'Neck1', 'Neck2', 'Neck3', 'Head'): body.vertex_groups[n].remove([v.index])
bpy.context.view_layer.objects.active = body; bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
btree = K.surface([body])

# ---- The head ----
hm, ho = K.family('head', 0.05)
def hb(f, x, u, r, sx=1, sy=1, sz=1, **k): B(hm, hp(f, x, u), r, sx, sy, sz, rot=HQ, **k)
bits = Part('bits')
def path(pts, radii, pid, bone, sides=8, flat=1.0, n0=X, g0=0.0, g1=1.0):
    vs, gs, fs = [], [], []; n = len(pts)
    for i, (p, r) in enumerate(zip(pts, radii)):
        t = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized(); sd = n0.cross(t).normalized(); nn = t.cross(sd).normalized(); fl = flat[i] if isinstance(flat, (list, tuple)) else flat
        for k in range(sides): a = 2 * math.pi * k / sides; vs.append(p + sd * math.cos(a) * r + nn * math.sin(a) * r * fl); gs.append(g0 + (g1 - g0) * i / (n - 1))
    for i in range(n - 1):
        for k in range(sides): a, b = i * sides + k, i * sides + (k + 1) % sides; fs.append((a, b, b + sides, a + sides))
    fs += [tuple(range(sides))[::-1], tuple(range((n - 1) * sides, n * sides))]; bits.add(vs, fs, pid, gs, bone)
def curve(ps, n):       # a smooth run through control points (Catmull-Rom)
    ps = [V(p) for p in ps]; ps = [ps[0] * 2 - ps[1]] + ps + [ps[-1] * 2 - ps[-2]]; out = []
    for k in range(n):
        t = k / (n - 1) * (len(ps) - 3); i = min(int(t), len(ps) - 4); t -= i; a, b, c, d = ps[i:i + 4]
        out.append((b * 2 + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * t * t + (b * 3 - a - c * 3 + d) * t ** 3) * 0.5)
    return out
def eye(f, x, u, r):
    for s in (1, -1):
        d = (X * s + HF * 0.35 + UP * 0.1).normalized(); loc, n = K.hit(ht, hp(f, x * s, u) + d * 1.5, -d)
        if loc: K.ellipsoid(bits, loc - n * r * 0.3, (r * 0.75, r, r * 0.8), EYE, 'Head', rot=HQ, seg=10, rings=7, g=1.0)
if MAM:
    hb(-0.15, 0, 0.3, 0.74, 0.95, 1.0, 1.0); hb(-0.75, 0, 0.5, 0.62, 0.9, 1.1, 1.0); hb(0.35, 0, 0.2, 0.55, 0.95, 1.0, 0.9)
    hb(0.45, 0, -0.35, 0.42, 1.1, 1.0, 0.9)                                          # the mouth's fleshy mass
    for s in (1, -1): hb(0.1, 0.36 * s, 0.42, 0.24, 0.9, 1.4, 0.8); hb(0.65, 0.4 * s, 0.02, 0.3, 0.9, 1.2, 1.0)        # brows, tusk sockets
elif RHI:
    hb(-0.1, 0, 0.05, 0.84, 1.0, 1.0, 0.95); hb(0.55, 0, -0.05, 0.68, 1.0, 1.25, 0.85); hb(1.15, 0, -0.05, 0.58, 1.05, 1.0, 0.8); hb(1.4, 0, 0.12, 0.42, 1.0, 0.8, 0.9)
    hb(0.75, 0, -0.5, 0.42, 1.25, 1.7, 0.6)                                           # the jaw
    for s in (1, -1): hb(0.45, 0.42 * s, 0.24, 0.24, 0.8, 1.6, 0.7); hb(0.35, 0.45 * s, -0.25, 0.36, 0.8, 1.1, 1.0); hb(1.5, 0.2 * s, -0.02, 0.08, neg=True)
    hb(1.0, 0, -0.33, 0.2, 2.2, 2.6, 0.35, neg=True)                                  # the mouth's line
else:
    hb(-0.05, 0, 0.05, 0.55, 0.95, 1.0, 1.0); hb(0.6, 0, -0.02, 0.4, 0.85, 1.6, 0.9); hb(1.25, 0, -0.02, 0.34, 0.95, 1.1, 0.95); hb(0.8, 0, -0.32, 0.28, 0.9, 2.0, 0.8)
    for s in (1, -1): hb(1.42, 0.16 * s, 0.05, 0.07, neg=True)
head = K.to_mesh(ho, 'head', voxel=0.035, ratio=0.12, smooth_it=3)
for a in head.data.attributes['pid'].data: a.value = HEAD
K.rigid(head, 'Head'); ht = K.surface([head]); at = K.surface([body, head])

# ---- Hanging fur ----
def near(p, names=('Back', 'Torso', 'Torso2', 'Torso3', 'Neck1', 'Neck2', 'Neck3')): return min(names, key=lambda n: K.dist_seg(p, *K.seg(n)))
def lock(y, z, s, L, w, back=0.12, out=0.35, tip=0.5, ang=0.0):       # one lock off the flank at y, z on side s
    d = V((s * math.cos(ang), math.sin(ang), 0)); loc, n = K.hit(btree, V((0, y, z)) + d * 4, -d)
    if not loc: return
    K.tongue(bits, loc - n * w * 0.35, (n * out + V((0, back, -1))).normalized(), L * R.uniform(0.85, 1.15), w, FUR, near(loc), bend=V((-0.15 * s, back, -1)), bendk=0.6, sides=6, rings=5, flat=0.42, profile=lambda t: (1 - t ** 2.0) * (0.9 + 0.25 * math.sin(t * 5)))
def rows(spec):
    for y0, y1, n, z0, z1, L, w in spec:
        for k in range(n):
            t = k / (n - 1); y = y0 + (y1 - y0) * t; z = z0 + (z1 - z0) * t
            for s in (1, -1): lock(y + R.uniform(-0.06, 0.06), z + R.uniform(-0.08, 0.08), s, L, w)
if MAM:
    rows([(-2.35, 2.2, 15, 2.05, 1.95, 1.15, 0.3), (-2.3, 2.1, 13, 2.6, 2.4, 1.1, 0.3), (-2.0, 1.9, 10, 3.3, 2.9, 1.0, 0.3)])
    for s in (1, -1):
        for a in (-0.5, -0.9, -1.3): lock(-2.0, 2.4, s, 0.9, 0.26, ang=a)
        for a in (0.6, 1.0, 1.4): lock(1.7, 2.5, s, 0.85, 0.27, ang=a)
    # the topknot, the ears, the trunk, the tusks
    for s in (1, -1):
        e = hp(-0.15, 0.62 * s, 0.05); path([e, e + V((0.2 * s, 0.1, 0.02)), e + V((0.38 * s, 0.26, -0.15)), e + V((0.42 * s, 0.36, -0.5)), e + V((0.34 * s, 0.38, -0.85))], [0.12, 0.26, 0.3, 0.24, 0.05], FUR, 'Head', sides=8, flat=0.25, n0=V((s * 0.3, 1, 0)))
        b = hp(0.8, 0.4 * s, 0.05)
        P = curve([b, b + V((0.12 * s, -0.25, -0.95)), b + V((0.42 * s, -0.7, -1.95)), b + V((0.72 * s, -1.6, -2.2)), b + V((0.68 * s, -2.4, -1.6)), b + V((0.3 * s, -2.55, -0.65))], 15)
        if CALF: P = curve([b, b + V((0.05 * s, -0.15, -0.4)), b + V((0.12 * s, -0.4, -0.75))], 15)
        path(P, [0.3, 0.33, 0.335, 0.33, 0.32, 0.31, 0.295, 0.28, 0.26, 0.235, 0.205, 0.17, 0.13, 0.08, 0.012], IVORY, 'Head', sides=8, n0=V((0.2, 0, 1)))
        for k in range(5): p = hp(0.05 + 0.13 * k, (0.55 - 0.05 * k) * s, -0.25 - 0.06 * k); K.tongue(bits, p, V((0.3 * s, 0.1, -1)), 0.7, 0.2, FUR, 'Head', bend=V((0, 0.1, -1)), bendk=0.5, sides=6, rings=4, flat=0.5, profile=lambda t: 1 - t ** 2)
    P = curve([hp(0.35, 0, 0.35), hp(0.95, 0, 0.25), hp(1.5, 0, 0.1) + V((0, -0.1, 0)), V((0, -4.45, 2.0)), V((0, -4.8, 1.55)), V((0, -5.3, 1.4)), V((0, -5.7, 1.6)), V((0, -5.85, 1.95))], 24)
    path(P, [0.46 * (1 - 0.62 * (i / 23) ** 0.8) * (1.07 if i % 2 else 0.97) for i in range(24)], SKIN, 'Head', sides=10, n0=X)
    eye(0.18, 0.4, 0.3, 0.1)
if RHI:
    rows([(-2.4, 2.1, 15, 1.65, 1.6, 0.8, 0.27), (-2.3, 2.1, 14, 2.2, 2.05, 1.0, 0.29), (-2.0, 1.9, 11, 2.9, 2.65, 1.0, 0.3)])
    for s in (1, -1):
        for a in (-0.5, -0.9, -1.3): lock(-1.9, 2.2, s, 0.8, 0.3, ang=a)
        for a in (0.6, 1.0, 1.4): lock(1.6, 2.4, s, 0.8, 0.3, ang=a)
        for k in range(4): p = hp(-0.35 + 0.18 * k, 0.6 * s, -0.05 - 0.08 * k); K.tongue(bits, p, V((0.3 * s, 0.2, -1)), 0.6, 0.22, FUR, 'Head', bend=V((0, 0.1, -1)), bendk=0.5, sides=6, rings=4, flat=0.5, profile=lambda t: 1 - t ** 2)
        e = hp(0.02, 0.5 * s, 0.5); K.tongue(bits, e, V((0.6 * s, 0.35, 0.7)), 0.5, 0.17, SKIN, 'Head', bend=V((0, 0, 1)), bendk=0.4, flat=0.35, sides=7, rings=5, profile=lambda t: 0.6 + 1.2 * t - 1.75 * t ** 2.4)
        for f, L in ((0.75, 0.16), (1.0, 0.2), (1.22, 0.26)): c, n = K.hit(ht, hp(f, 1.5 * s, -0.4), -X * s); K.tongue(bits, (c or hp(f, 0.4 * s, -0.4)) - X * s * 0.04, UP + X * s * 0.25, L, 0.065, IVORY, 'Head', sides=6, rings=4, g0=0.5)
        path(curve([hp(0.3, 0.6 * s, 0.42), hp(0.58, 0.62 * s, 0.34), hp(0.9, 0.5 * s, 0.22)], 5), [0.1, 0.2, 0.22, 0.17, 0.05], SKIN, 'Head', sides=7, flat=0.7, n0=UP)     # a bony brow over the eye
    b = hp(1.38, 0, 0.22); P = curve([b, b + V((0, -0.3, 0.45)), b + V((0, -0.5, 1.2)), b + V((0, -0.45, 2.1)), b + V((0, -0.15, 2.85))], 11)
    path(P, [0.52, 0.48, 0.44, 0.4, 0.36, 0.315, 0.265, 0.21, 0.15, 0.085, 0.012], IVORY, 'Head', sides=9, flat=1.15, n0=X)
    for i, (f, u, L, w) in enumerate(((0.85, 0.45, 0.7, 0.24), (0.45, 0.6, 0.95, 0.27), (0.0, 0.76, 1.15, 0.3), (-0.45, 0.8, 1.2, 0.3))):       # the plates up the brow
        K.tongue(bits, hp(f, 0, u - 0.12), (UP * 0.9 - HF * 0.25).normalized(), L, w, PLATE, 'Head', bend=-HF, bendk=0.25, sides=8, rings=5, flat=0.6, profile=lambda t: 1 - t ** 1.4)
    for y, z, bone in ((-2.45, 3.4, 'Neck1'), (-1.95, 4.0, 'Torso3')):
        c = K.hit(btree, V((0, y, 9)), V((0, 0, -1)))[0]; K.tongue(bits, c - V((0, 0, 0.12)), V((0, -0.35, 1)), 1.15, 0.33, PLATE, bone, bend=V((0, 1, 0)), bendk=0.25, sides=8, rings=5, flat=0.6, profile=lambda t: 1 - t ** 1.4)
    eye(0.62, 0.5, 0.16, 0.1)
if SHO:
    rows([(-2.4, 0.9, 11, 2.05, 2.05, 0.8, 0.24), (-2.3, 1.0, 11, 2.6, 2.5, 0.72, 0.24), (-2.1, 1.1, 10, 3.15, 2.95, 0.6, 0.23)])
    for s in (1, -1):
        for a in (-0.4, -0.8, -1.2, -1.5): lock(-2.0, 2.3, s, 0.9, 0.25, ang=a); lock(-2.2, 2.9, s, 0.7, 0.24, ang=a)
    for k in range(9):      # the crest down the neck and withers
        y = -2.6 + 0.3 * k; c = K.hit(btree, V((0, y, 9)), V((0, 0, -1)))[0]
        if c: K.tongue(bits, c - V((0, 0, 0.1)), V((0, 0.75, 1)), 0.55, 0.24, FUR, near(c), bend=V((0, 0.5, -1)), bendk=0.8, sides=6, rings=4, flat=0.6, g0=0.35, profile=lambda t: 1 - t ** 2)
    # The bone mask: a slab down the face from the antlers to the nose, standing proud of it.
    P = curve([hp(1.5, 0, 0.3), hp(1.1, 0, 0.36), hp(0.5, 0, 0.42), hp(-0.1, 0, 0.6), hp(-0.65, 0, 0.75), hp(-1.15, 0, 0.8)], 12)
    path(P, [0.14, 0.3, 0.36, 0.4, 0.43, 0.46, 0.5, 0.55, 0.62, 0.66, 0.6, 0.25], IVORY, 'Head', sides=8, flat=0.42, n0=UP, g0=0.95, g1=0.3)
    top = hp(-1.0, 0, 0.78)
    for s in (1, -1):
        A = curve([top, top + V((0.6 * s, 0.0, 0.16)), top + V((1.25 * s, 0.02, 0.2)), top + V((1.85 * s, 0.0, 0.5)), top + V((2.1 * s, -0.05, 1.25))], 10)
        path(A, [0.5, 0.46, 0.44, 0.46, 0.5, 0.48, 0.4, 0.3, 0.18, 0.015], IVORY, 'Head', sides=8, flat=0.28, n0=V((0, 0, 1)), g0=0.3)
        for i, L, dx, dy in ((1, 1.0, -0.1, 0.0), (4, 1.0, 0.0, 0.0), (6, 0.95, 0.15, 0.0)): K.tongue(bits, A[i] - V((0, 0, 0.05)), V((dx * s, dy, 1)), L, 0.26, IVORY, 'Head', bend=V((-0.3 * s, 0, 1)), bendk=0.4, sides=6, rings=5, g0=0.4)
        b = hp(1.0, 0.25 * s, -0.3)       # the shovel tusks
        P = curve([b, b + V((0.3 * s, -0.15, -0.35)), b + V((0.72 * s, -0.6, -0.6)), b + V((1.12 * s, -1.15, -0.45)), b + V((1.28 * s, -1.5, 0.3)), b + V((1.2 * s, -1.5, 1.15))], 13); [K.tongue(bits, P[-1] + V((0.2 * q * s, 0.0, -0.1)), V((0.15 * q * s, 0.05, 1)), 0.55 if q > 0 else 0.4, 0.2, IVORY, 'Head', sides=6, rings=5, flat=0.5, g0=0.4) for q in (1, -1)]
        path(P, [0.2, 0.22, 0.23, 0.24, 0.26, 0.29, 0.33, 0.38, 0.42, 0.43, 0.42, 0.4, 0.36], IVORY, 'Head', sides=8, flat=[1, 1, 1, 1, 0.9, 0.8, 0.65, 0.5, 0.4, 0.34, 0.32, 0.3, 0.3], n0=V((0, -1, 0.3)), g0=0.2)
        e = hp(-0.05, 0.42 * s, 0.2); K.tongue(bits, e, V((1 * s, 0.25, 0.05)), 0.62, 0.17, HEAD, 'Head', bend=V((0, 0.3, -0.3)), bendk=0.5, flat=0.35, sides=7, rings=5, profile=lambda t: 0.55 + 1.3 * t - 1.8 * t ** 2.4)
    for k in range(5): K.tongue(bits, hp(0.45 + 0.16 * k, 0.0, -0.5), V((0.08 * (k % 3 - 1), 0.1, -1)), 0.62, 0.17, FUR, 'Head', bend=V((0, 0.2, -1)), bendk=0.4, sides=6, rings=4, flat=0.8, profile=lambda t: 1 - t ** 2)
    eye(0.18, 0.4, 0.12, 0.085)
# ---- Feet and tail ----
for s in (1, -1):
    for y, r, bone in ((-2.05, rf, 'FrontLowerLeg'), (2.2, rb_, 'BackLowerLeg')):
        bn = f'{bone}.{"L" if s > 0 else "R"}'
        if SHO:
            for t in (1, -1): K.ellipsoid(bits, V((lx * s + 0.13 * t, y - 0.12, 0.13)), (0.15, 0.3, 0.17), NAIL, bn, seg=9, rings=6, g=0.5)
        else:
            for a in (-0.75, 0, 0.75): c, n = K.hit(btree, V((lx * s + 3 * math.sin(a), y - 3 * math.cos(a), 0.2)), V((-math.sin(a), math.cos(a), 0))); K.ellipsoid(bits, (c or V((lx * s, y - r, 0.2))) + V((-math.sin(a), math.cos(a), 0)) * 0.06 - V((0, 0, 0.06)), (0.16, 0.16, 0.17), NAIL, bn, rot=Quaternion(V((0, 0, 1)), a), seg=9, rings=6, g=0.6)
TB = [f'Tail{i}' for i in range(1, 8)]; r0 = K.hit(btree, V((0, 6, 3.0 if not RHI else 2.7)), V((0, -1, 0)))[0] or V((0, 2.4, 3))
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT')       # (the tail's bones brought to the rump)
off = r0 - rig.data.edit_bones['Tail2'].head
for n in TB: rig.data.edit_bones[n].use_connect = False
for n in TB: b = rig.data.edit_bones[n]; b.head += off; b.tail += off
bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update()
q = [r0 + V((0, -0.15, 0.05))] + [K.seg(n)[1] for n in TB[1:5]]
for i in range(4): K.tongue(bits, q[i], q[i + 1] - q[i], (q[i + 1] - q[i]).length * 1.35, 0.12 if i < 3 else 0.2, FUR if i == 3 or not MAM else SKIN, TB[i + 1], sides=6, rings=4, profile=(lambda t: 1 - 0.3 * t) if i < 3 else (lambda t: 0.6 + 1.2 * t - 1.8 * t ** 2.5))
bits = bits.build(); parts = [body, head, bits]
print('TRIS', {o.name: K.tris(o) for o in parts}, sum(K.tris(o) for o in parts))

C = {'mammoth': dict(fur=(132, 82, 50), fur_l=(192, 134, 86), fur_d=(74, 42, 28), hide=(112, 116, 112), hide_l=(158, 162, 152), hide_d=(62, 64, 66), eye=(236, 176, 60), ivory=(244, 230, 190), ivory_d=(158, 120, 76), nail=(196, 188, 170)),
     'rhino': dict(fur=(142, 126, 120), fur_l=(204, 188, 174), fur_d=(80, 66, 66), hide=(82, 98, 118), hide_l=(126, 146, 166), hide_d=(42, 50, 68), eye=(226, 48, 48), ivory=(224, 214, 192), ivory_d=(98, 84, 74), nail=(196, 190, 176)),
     'shoveltusk': dict(fur=(54, 42, 58), fur_l=(98, 80, 100), fur_d=(24, 18, 30), hide=(62, 46, 52), hide_l=(100, 76, 78), hide_d=(32, 22, 28), eye=(240, 190, 70), ivory=(234, 216, 180), ivory_d=(142, 106, 70), nail=(70, 58, 56))}[FORM]
C = {k: rgb(*v) for k, v in C.items()}
def paint(P):
    pid, g, pos, nrm, ao = P['pid'], P['grad'][..., None], P['pos'], P['nrm'], P['ao'][..., None]
    x, y, z = pos[..., 0:1], pos[..., 1:2], pos[..., 2:3]; up = nrm[..., 2:3]; ax = np.abs(x)
    n1, n2 = fbm(pos, 1.2, 3, 3)[..., None], fbm(pos, 4.0, 3, 6)[..., None]; occ = 0.55 + 0.45 * ss(0.08, 0.9, ao)
    st = 0.5 + 0.5 * np.sin(fbm(pos * np.array([1, 1, 0.18], np.float32), 5.5, 2, 9)[..., None] * 24)       # strands, running down
    st = 0.5 + (st - 0.5) * (0.35 + 0.65 * ss(0.75, 0.2, np.abs(up)))
    fur = mix(C['fur_d'], C['fur'], 0.55 + 0.4 * st); fur = mix(fur, C['fur_l'], np.clip(up, 0, 1) * 0.35 + ss(0.55, 0.8, n1) * 0.3 + 0.25 * st * ss(0.5, 0.8, n2)); fur = mix(fur, C['fur_d'], ss(0.3, 0.9, -up) * 0.5)
    lockc = mix(C['fur_d'], C['fur'], ss(0.0, 0.45, g) * 0.8 + 0.2 * st); lockc = mix(lockc, C['fur_l'], ss(0.45, 1.0, g) * (0.35 + 0.5 * st))
    wr = 0.5 + 0.5 * np.sin(z * 24 + 6 * n2); hide = mix(C['hide_d'], C['hide'], 0.45 + 0.55 * wr); hide = mix(hide, C['hide_l'], np.clip(up, 0, 1) * 0.5 + ss(0.5, 0.75, n2) * 0.35)
    line = {'mammoth': 1.05, 'rhino': 1.45, 'shoveltusk': 1.3}[FORM] + (n2 - 0.5) * 0.7
    col = mix(hide, fur, ss(-0.1, 0.12, z - line))
    if SHO:          # the pale hindquarters, the dark shanks
        pale = ss(0.9, 1.5, y + (n2 - 0.5) * 0.8) * ss(0.7, 1.2, z); col = mix(col, mix(rgb(150, 126, 120), rgb(222, 204, 190), 0.4 + 0.6 * st), pale * 0.9)
    f = ((pos - np.array(H, np.float32)) * np.array(HF, np.float32)).sum(-1, keepdims=True); u = ((pos - np.array(H, np.float32)) * np.array(UP, np.float32)).sum(-1, keepdims=True)
    if MAM: hc = fur
    elif RHI: hc = mix(fur, hide, ss(-0.15, 0.2, f + (n2 - 0.5) * 0.4)); hc = mix(hc, rgb(126, 50, 48), np.exp(-(((u + 0.33) / 0.06) ** 2)) * ss(0.45, 0.7, f) * 0.9)
    else: hc = mix(fur, hide, ss(0.2, 0.6, f)); hc = mix(hc, rgb(150, 106, 98), ss(1.35, 1.5, f) * 0.7)
    ef, eu = {'mammoth': (0.18, 0.3), 'rhino': (0.6, 0.18), 'shoveltusk': (0.18, 0.12)}[FORM]
    hc = mix(hc, C['fur_d'] * 0.5, np.exp(-(((f - ef) / 0.19) ** 2 + ((u - eu) / 0.13) ** 2)) * ss(0.2, 0.3, ax) * 0.85)
    col = np.where((pid == HEAD)[..., None], hc, col) * occ
    rings = 0.5 + 0.5 * np.sin(g * 70 + 3 * n2); iv = mix(C['ivory_d'], C['ivory'], ss(0.0, 0.45 if not RHI else 0.8, g)) * (0.9 + 0.12 * rings); iv = mix(iv, C['ivory_d'], ss(0.62, 0.8, n2) * 0.35) * (0.6 + 0.4 * ss(0.05, 0.8, ao))
    plate = mix(mix(C['ivory_d'], C['ivory'], 0.25 + 0.65 * g), C['ivory_d'] * 0.8, ss(0.55, 0.75, n2) * 0.4) * occ
    trunk = 0.5 + 0.5 * np.sin(g * 22 * math.pi); skin = mix(mix(C['fur_d'], C['fur'], 0.3 + 0.7 * trunk), C['fur_l'], 0.4 * ss(0.6, 1.0, g)) if MAM else hide
    if MAM: lockc = mix(lockc, rgb(214, 180, 140), ss(0.25, 0.7, g) * ss(2.6, 1.7, z) * ss(-1.6, -0.6, y) * 0.9)      # (the skirts' pale hem)
    glint = ss(0.9, 0.95, (nrm * np.array([0, -0.55, 0.83], np.float32)).sum(-1, keepdims=True))
    for k, c in ((FUR, lockc * (0.6 + 0.4 * ss(0.0, 0.6, ao))), (IVORY, iv), (PLATE, plate), (NAIL, mix(C['nail'] * 0.55, C['nail'], ss(0.05, 0.7, ao))), (SKIN, skin * occ), (EYE, mix(C['eye'], rgb(20, 10, 8), 0.0) * np.ones_like(col))):
        col = np.where((pid == k)[..., None], c, col)
    return col
K.save_tex(paint(K.bake(parts)), f'{OUT}/{FORM}_texture.png')
K.materials(FORM, parts, f'{OUT}/{FORM}_texture.png', {'': ([i for i in range(1, 16) if i != EYE], 0, None), '_glow': ([EYE], 0.3, None)})
K.strip_attrs(parts); K.export([K.join(parts, FORM.capitalize())], 'mammothcalf' if CALF else FORM)
