# The Longshade Giraffe, the Barrens' giraffes, in the broad Vanilla WoW style, on the horse rig of Quaternius's Ultimate
# Animated Animals (KayKit has no quadruped), its neck bones drawn up to a giraffe's; the horse's clips kept. A smooth
# metaball body: high shoulders and a back sloping to the rump, a neck as long as the legs, a small wedge of a head
# with two black horns swept back like a gazelle's; cream, covered in orange-brown patches (a Voronoi's cells), white
# from the knees down, a short stiff brown mane from the poll to the withers, a white-tufted tail, black hooves.
#
#   python scripts/blender/giraffe.py <Horse.gltf> <out dir>
# writes <out>/giraffe.glb, giraffe.blend and giraffe_texture.png. (Brief: mobs/giraffe, models branch.)
import bpy, math, sys, os
import numpy as np
from mathutils import Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from elemkit import V, Part, BODY, EYE, rgb, mix, ss, fbm, cells
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = os.path.abspath(args[1])
rig = K.adopt(args[0], OUT, 'Giraffe_Rig', 'AnimalArmature')
K.POS = 0.08
B = K.blob
MANE, HORN, HOOF, EAR, TAIL, NOSE, HEAD = 3, 4, 6, 7, 8, 9, 10
# ---- The neck drawn up ----
NECK = [V((0, -1.42, 3.05)), V((0, -1.72, 3.95)), V((0, -1.98, 4.9)), V((0, -2.2, 5.8))]
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT'); eb = rig.data.edit_bones
off = NECK[3] - eb['Head'].head
for b in eb:
    if b.name.startswith(('Head', 'Ear')): b.use_connect = False; b.head += off; b.tail += off
for i in range(3): b = eb[f'Neck{i + 1}']; b.use_connect = False; b.head = NECK[i]; b.tail = NECK[i + 1]
bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update()

# ---- The body ----
mb, mbo = K.family('body', 0.04)
B(mb, V((0, 1.08, 2.78)), 0.5, 0.95, 1.0, 0.95); B(mb, V((0, 0.5, 2.78)), 0.54, 0.95, 1.2, 0.95); B(mb, V((0, -0.2, 2.82)), 0.58, 0.92, 1.15, 1.0)
B(mb, V((0, -0.9, 2.95)), 0.6, 0.85, 0.95, 1.1); B(mb, V((0, -1.05, 3.4)), 0.36, 0.75, 1.3, 0.9); B(mb, V((0, -1.4, 2.8)), 0.42, 0.9, 0.85, 1.1)
K.tube(mb, V((0, -1.3, 3.25)), NECK[1], 0.46, 0.34, 7, sx=0.75); K.tube(mb, NECK[1], NECK[2], 0.33, 0.25, 8, sx=0.8); K.tube(mb, NECK[2], NECK[3] + V((0, -0.02, -0.05)), 0.25, 0.2, 8, sx=0.85)
for s in (1, -1):
    B(mb, V((0.28 * s, -1.2, 2.6)), 0.4, 0.7, 1.0, 1.35)
    K.tube(mb, V((0.4 * s, -1.34, 2.15)), V((0.42 * s, -1.4, 1.3)), 0.2, 0.13, 7); B(mb, V((0.42 * s, -1.42, 1.2)), 0.155)
    K.tube(mb, V((0.42 * s, -1.4, 1.1)), V((0.42 * s, -1.34, 0.4)), 0.11, 0.105, 7); B(mb, V((0.42 * s, -1.36, 0.3)), 0.14)
    B(mb, V((0.31 * s, 1.08, 2.5)), 0.46, 0.72, 1.05, 1.25)
    K.tube(mb, V((0.4 * s, 1.08, 2.1)), V((0.42 * s, 1.78, 1.45)), 0.25, 0.14, 7); B(mb, V((0.42 * s, 1.83, 1.38)), 0.145, 1, 1.1, 1.1)
    K.tube(mb, V((0.42 * s, 1.82, 1.28)), V((0.42 * s, 1.8, 0.4)), 0.115, 0.105, 8); B(mb, V((0.42 * s, 1.78, 0.3)), 0.14)
body = K.to_mesh(mbo, 'body', voxel=0.03, ratio=0.09, smooth_it=4)
BONES = ['Back', 'Torso', 'Torso2', 'Torso3', 'Neck1', 'Neck2', 'Neck3'] + [f'{n}.{x}' for n in ('FrontUpperLeg', 'FrontLowerLeg', 'BackLeg', 'BackUpperLeg', 'BackLowerLeg') for x in 'LR']
K.soft_weights(body, BONES, power=5, t0={f'{n}.{x}': 0.25 for n in ('FrontUpperLeg', 'BackLeg') for x in 'LR'})
# (a leg's vertex never takes the other side's bones)
for v in body.data.vertices:
    if v.co.z < 2.1:
        o = 'R' if v.co.x > 0 else 'L'
        for n in BONES:
            if n.endswith('.' + o): body.vertex_groups[n].remove([v.index])
        for n in ('Back', 'Torso', 'Torso2', 'Torso3'):
            if v.co.z < 1.9: body.vertex_groups[n].remove([v.index])
bpy.context.view_layer.objects.active = body; bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)

# ---- The head ----
H = NECK[3]; HF = V((0, -0.82, -0.5)).normalized(); X = V((1, 0, 0)); UP = HF.cross(X).normalized()
if UP.z < 0: UP = -UP
HS = 1.12
hp = lambda f, x, u: H + (HF * f + X * x + UP * u) * HS
HQ = V((0, 1, 0)).rotation_difference(HF)
hm, ho = K.family('head', 0.025)
def hb(f, x, u, r, sx=1, sy=1, sz=1): B(hm, hp(f, x, u), r * HS, sx, sy, sz, rot=HQ)
hb(0.02, 0, 0.02, 0.25, 0.85, 1.1, 0.95); hb(0.28, 0, 0.05, 0.215, 0.95, 1.4, 0.85); hb(0.62, 0, -0.03, 0.15, 0.9, 2.0, 0.9); hb(0.93, 0, -0.07, 0.145, 1.0, 1.1, 0.95); hb(0.6, 0, -0.16, 0.1, 0.9, 2.6, 0.8)
for s in (1, -1): hb(0.2, 0.09 * s, -0.1, 0.17, 0.7, 1.1, 1.0); hb(0.3, 0.13 * s, 0.1, 0.075, 0.8, 1.5, 0.7)
head = K.to_mesh(ho, 'head', voxel=0.018, ratio=0.12, smooth_it=3)
K.rigid(head, 'Head')
for a in head.data.attributes['pid'].data: a.value = HEAD
ht, bt_ = K.surface([head]), K.surface([body])
bits = Part('bits')
def path(pts, radii, pid, bones, sides=8, flat=1.0, n0=X, g0=0.0, g1=1.0):
    vs, gs, fs, bn = [], [], [], []; n = len(pts)
    for i, (p, r) in enumerate(zip(pts, radii)):
        t = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized(); sd = n0.cross(t).normalized(); nn = t.cross(sd).normalized()
        for k in range(sides):
            a = 2 * math.pi * k / sides; vs.append(p + sd * math.cos(a) * r + nn * math.sin(a) * r * flat); gs.append(g0 + (g1 - g0) * i / (n - 1)); bn.append(bones if isinstance(bones, str) else bones[i])
    for i in range(n - 1):
        for k in range(sides): a, b = i * sides + k, i * sides + (k + 1) % sides; fs.append((a, b, b + sides, a + sides))
    fs += [tuple(range(sides))[::-1], tuple(range((n - 1) * sides, n * sides))]; bits.add(vs, fs, pid, gs, bn)
for s in (1, -1):
    # the horns: black, ringed, up and swept back
    pts = [hp(0.12, 0.08 * s, 0.17) + V((0.26 * s * math.sin(t * 2.6), 0.25 * t + 1.05 * t * t, 0.75 * t - 0.62 * t * t)) for t in (i / 9 for i in range(10))]      # (long, back over the neck in one sweep)
    path(pts, [0.095 * (1 - 0.8 * i / 9) * (1.1 if i % 2 else 0.95) for i in range(9)] + [0.006], HORN, 'Head')
    e0 = hp(-0.02, 0.17 * s, 0.08); ed = (X * s * 0.95 + V((0, 0.3, 0.22))).normalized()
    path([e0 + ed * (0.42 * t) for t in (i / 5 for i in range(6))], [0.05, 0.095, 0.11, 0.09, 0.05, 0.004], EAR, 'Head', flat=0.35, n0=V((0, 1, 0)))
    d = (X * s + HF * 0.2 + UP * 0.25).normalized(); loc, n = K.hit(ht, hp(0.34, 0.08 * s, 0.05) + d, -d)
    K.ellipsoid(bits, loc - n * 0.012, (0.045, 0.075, 0.062), EYE, 'Head', rot=HQ, seg=10, rings=7, g=1.0)
    loc, n = K.hit(ht, hp(1.03, 0.07 * s, 0.6), -UP); K.ellipsoid(bits, loc, (0.025, 0.045, 0.02), NOSE, 'Head', rot=HQ, seg=8, rings=5)
    for y, bone in ((-1.42, 'FF'), (1.72, 'FFB')):
        c = V((0.42 * s, y, 0)); path([c + V((0, 0.03, 0.25)), c + V((0, 0.0, 0.13)), c + V((0, -0.03, 0.0))], [0.13, 0.155, 0.185], HOOF, f'{bone}.{"L" if s > 0 else "R"}', sides=10, flat=1.1, n0=V((0, 1, 0)))
# the mane: one standing crest, notched, from the poll to the withers
line = [H + V((0, 0.12, 0.16)), NECK[2] + V((0, 0.2, 0.3)), NECK[2] + V((0, 0.24, 0)), NECK[1] + V((0, 0.3, 0.35)), NECK[1] + V((0, 0.34, 0)), V((0, -1.0, 3.7))]
N = 26
for k in range(N):
    t = k / (N - 1) * (len(line) - 1); i = min(int(t), len(line) - 2); p = line[i].lerp(line[i + 1], t - i); d = V((0, 1, 0.25)).normalized()
    loc, _ = K.hit(bt_, p + d * 1.2, -d); loc = loc or p
    bone = min(('Neck1', 'Neck2', 'Neck3', 'Head', 'Torso3'), key=lambda n: K.dist_seg(loc, *K.seg(n)))
    K.tongue(bits, loc - d * 0.06, d + V((0, 0, 0.35)), 0.5 + 0.1 * (k % 2), 0.15, MANE, bone, bend=V((0, 0.4, -1)), bendk=0.7, sides=6, rings=5, flat=0.55, profile=lambda t: 1 - t ** 2.4)
# the tail: a thin dock and a white tuft
TB = [f'Tail{i}' for i in range(1, 8)]; tp = [K.seg(b)[0] for b in TB] + [K.seg('Tail7')[1]]
tp[0] = V((0, 1.45, 3.0)); path(tp, [0.09, 0.07, 0.055, 0.05, 0.12, 0.17, 0.12, 0.01], TAIL, TB + ['Tail7'], sides=7)
bits = bits.build(); parts = [body, head, bits]
print('TRIS', {o.name: K.tris(o) for o in parts}, sum(K.tris(o) for o in parts))

def paint(P):
    pid, g, pos, nrm, ao = P['pid'], P['grad'][..., None], P['pos'], P['nrm'], P['ao'][..., None]
    x, y, z = pos[..., 0:1], pos[..., 1:2], pos[..., 2:3]; up = nrm[..., 2:3]
    n1 = fbm(pos, 2.2, 3, 3)[..., None]; occ = 0.5 + 0.5 * ss(0.1, 0.95, ao)
    cream, patch, deep, white = rgb(238, 200, 140), rgb(196, 84, 24), rgb(122, 44, 14), rgb(238, 226, 202)
    small = ss(3.6, 5.6, z)     # (patches smaller up the neck and down the legs)
    w = pos + (fbm(pos, 2.0, 2, 5)[..., None] - 0.5) * 0.15
    e = np.where(z > 4.3, cells(w * np.array([1, 1, 0.8], np.float32), 3.9, 3), np.where(z < 2.0, cells(w * np.array([1, 1, 0.8], np.float32), 4.2, 4), cells(w, 2.7, 2)))
    inside = ss(0.028, 0.055, e); col = mix(cream, mix(patch, deep, ss(0.04, 0.15, e) * 0.35 + (1 - np.clip(up, -1, 1)) * 0.12 + (n1 - 0.5) * 0.4), inside)
    belly = ss(0.35, 0.8, -up) * (z > 1.9); col = mix(col, white, belly * 0.85)
    col = mix(col, white, ss(1.35, 0.95, z + (n1 - 0.5) * 0.5)); col = mix(col, rgb(92, 72, 60), ss(0.36, 0.24, z) * 0.6)
    f = ((pos - np.array(H, np.float32)) * np.array(HF, np.float32)).sum(-1, keepdims=True) / HS; u = ((pos - np.array(H, np.float32)) * np.array(UP, np.float32)).sum(-1, keepdims=True) / HS
    face = mix(mix(patch, cream, 0.25), white, ss(-0.02, -0.12, u) * 0.8); face = mix(face, deep, ss(0.05, 0.15, u) * ss(0.75, 0.2, f) * 0.45)
    face = mix(face, white, ss(0.66, 0.85, f)); face = mix(face, rgb(74, 52, 46), ss(1.0, 1.08, f) * 0.6)
    face = mix(face, rgb(66, 34, 22), np.exp(-(((f - 0.34) / 0.13) ** 2 + ((u - 0.05) / 0.08) ** 2)) * ss(0.06, 0.12, np.abs(x)) * 0.8)
    col = np.where((pid == HEAD)[..., None], face, col) * occ
    st = 0.5 + 0.5 * np.sin(fbm(pos, 9.0, 2, 9)[..., None] * 30)
    for k, c in ((MANE, mix(rgb(84, 34, 14), rgb(176, 86, 36), g * 0.7 + st * 0.3) * occ), (HORN, mix(rgb(52, 44, 46), rgb(20, 18, 24), g) * (0.8 + 0.5 * (np.sin(g * 9 * np.pi) > 0))), (HOOF, rgb(50, 42, 42) * (0.8 + 0.4 * st)),
                 (EAR, mix(cream, deep, ss(0.6, 1, g)) * occ), (TAIL, mix(mix(cream, patch, st * 0.6), white, ss(0.5, 0.62, g)) * occ), (NOSE, rgb(40, 26, 24)), (EYE, mix(rgb(16, 10, 10), rgb(255, 255, 255), ss(0.86, 0.93, (nrm * np.array([0, -0.5, 0.86], np.float32)).sum(-1, keepdims=True))))):
        col = np.where((pid == k)[..., None], c * np.ones_like(col), col)
    return col
K.save_tex(paint(K.bake(parts)), f'{OUT}/giraffe_texture.png')
K.materials('giraffe', parts, f'{OUT}/giraffe_texture.png', {'': (list(range(1, 16)), 0, None)})
K.strip_attrs(parts); K.export([K.join(parts, 'Giraffe')], 'giraffe')
