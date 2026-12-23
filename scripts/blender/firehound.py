# The Cindermane Hound (Blackrock Depths' Bloodhounds), in the broad Vanilla WoW style, on the wolf rig of Quaternius's
# Ultimate Animated Animals (KayKit has no quadruped), the wolf's clips kept. A smooth metaball body: lean and
# high-shouldered with a tucked belly, crimson hide going to charcoal down the legs, heavy dark paws with pale claws; a
# long jackal's head carried low, tall notched ears, a jaw of fangs, lit yellow eyes; a crest of flame standing from the
# brow to the shoulders, yellow at the tips; a thin tail.
#
#   python scripts/blender/firehound.py <Wolf.gltf> <out dir>
# writes <out>/firehound.glb, firehound.blend and firehound_texture.png. (Brief: mobs/firehound, models branch.)
import bpy, math, sys, os, random
import numpy as np
from mathutils import Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from elemkit import V, Part, BODY, EYE, rgb, mix, ss, fbm
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = os.path.abspath(args[1]); R = random.Random(7)
rig = K.adopt(args[0], OUT, 'Firehound_Rig', 'AnimalArmature')
K.POS = 0.14
B = K.blob
MANE, CLAW, EAR, NOSE, TOOTH, MOUTH, HEAD = 3, 4, 6, 7, 8, 9, 10
X = V((1, 0, 0))
# ---- The body ----
mb, mbo = K.family('body', 0.03)
B(mb, V((0, 0.62, 1.72)), 0.34, 0.95, 1.05, 0.95); B(mb, V((0, 0.25, 1.68)), 0.32, 0.9, 1.2, 0.9); B(mb, V((0, -0.2, 1.68)), 0.36, 0.95, 1.2, 1.0)
B(mb, V((0, -0.65, 1.68)), 0.47, 0.88, 1.05, 1.1); B(mb, V((0, -0.95, 1.95)), 0.34, 0.95, 1.1, 0.9); B(mb, V((0, -1.12, 1.6)), 0.33, 0.9, 0.9, 1.05)
K.tube(mb, V((0, -1.05, 1.85)), V((0, -1.8, 2.06)), 0.36, 0.25, 7, sx=0.85)
for s in (1, -1):
    B(mb, V((0.25 * s, -0.88, 1.55)), 0.27, 0.75, 1.05, 1.35)
    K.tube(mb, V((0.32 * s, -0.88, 1.3)), V((0.335 * s, -0.9, 0.8)), 0.155, 0.115, 6); K.tube(mb, V((0.335 * s, -0.92, 0.75)), V((0.335 * s, -1.05, 0.22)), 0.11, 0.115, 6)
    B(mb, V((0.335 * s, -1.2, 0.12)), 0.15, 1.05, 1.45, 0.75)
    B(mb, V((0.25 * s, 0.6, 1.5)), 0.32, 0.72, 1.05, 1.25)
    K.tube(mb, V((0.32 * s, 0.6, 1.25)), V((0.34 * s, 1.16, 0.84)), 0.18, 0.1, 6); K.tube(mb, V((0.34 * s, 1.16, 0.8)), V((0.34 * s, 0.99, 0.22)), 0.095, 0.105, 6)
    B(mb, V((0.34 * s, 0.84, 0.12)), 0.14, 1.05, 1.45, 0.75)
    for k in range(3):
        for y in (-1.4, 0.65): B(mb, V((0.335 * s + (k - 1) * 0.095, y + 0.03 * abs(k - 1), 0.08)), 0.062, 1, 1.4, 0.95)
body = K.to_mesh(mbo, 'body', voxel=0.021, ratio=0.1, smooth_it=4)
BN = ['Back', 'Torso', 'Torso2', 'Torso3', 'Neck1', 'Neck2', 'Neck3'] + [f'{n}.{x}' for n in ('FrontUpperLeg', 'FrontLowerLeg', 'BackLeg', 'BackUpperLeg', 'BackLowerLeg', 'FF', 'FFB') for x in 'LR']
K.soft_weights(body, BN, power=5, t0={f'{n}.{x}': 0.3 for n in ('FrontUpperLeg', 'BackLeg') for x in 'LR'})
for v in body.data.vertices:
    z = v.co.z; o = 'R' if v.co.x > 0 else 'L'
    if z < 1.3:
        for n in BN:
            if n.endswith('.' + o) or (z < 1.15 and '.' not in n): body.vertex_groups[n].remove([v.index])
bpy.context.view_layer.objects.active = body; bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)

# ---- The head: a long jackal's wedge, the mouth a little open on its fangs ----
H = V((0, -1.86, 2.1)); HF = V((0, -0.95, -0.3)).normalized(); UP = HF.cross(X).normalized(); UP = UP if UP.z > 0 else -UP
HS = 1.22
hp = lambda f, x, u: H + (HF * f + X * x + UP * u) * HS
HQ = V((0, 1, 0)).rotation_difference(HF)
hm, ho = K.family('head', 0.02)
def hb(f, x, u, r, sx=1, sy=1, sz=1, **k): B(hm, hp(f, x, u), r * HS, sx, sy, sz, rot=HQ, **k)
hb(-0.02, 0, 0.0, 0.23, 1.0, 1.1, 0.95); hb(0.2, 0, 0.04, 0.17, 1.05, 1.3, 0.8); hb(0.5, 0, 0.0, 0.115, 0.95, 2.4, 0.8); hb(0.74, 0, 0.0, 0.1, 1.0, 1.0, 0.85)
for s in (1, -1): hb(0.2, 0.1 * s, 0.1, 0.06, 1.0, 1.7, 0.7); hb(0.06, 0.13 * s, -0.07, 0.12, 0.8, 1.2, 1.0)
hb(0.12, 0, -0.17, 0.11, 0.95, 1.4, 0.7); hb(0.38, 0, -0.2, 0.07, 1.05, 2.4, 0.7); hb(0.56, 0, -0.205, 0.06, 1.1, 1.2, 0.75)
head = K.to_mesh(ho, 'head', voxel=0.014, ratio=0.13, smooth_it=2)
K.rigid(head, 'Head')
for a in head.data.attributes['pid'].data: a.value = HEAD
ht, bt = K.surface([head]), K.surface([body])
bits, fire = Part('bits'), Part('fire')
K.ellipsoid(bits, hp(0.36, 0, -0.12), (0.075 * HS, 0.3 * HS, 0.045 * HS), MOUTH, 'Head', rot=HQ, seg=10, rings=6)
K.ellipsoid(bits, hp(0.83, 0, 0.035), (0.055, 0.05, 0.042), NOSE, 'Head', seg=8, rings=6)
for s in (1, -1):
    d = (X * s + HF * 0.35 + UP * 0.35).normalized(); loc, n = K.hit(ht, hp(0.23, 0.07 * s, 0.03) + d, -d)
    K.ellipsoid(bits, loc, (0.03, 0.06, 0.036), EYE, 'Head', rot=HQ, seg=8, rings=6, g=1.0)
    for f, L in ((0.76, 0.15), (0.64, 0.075), (0.54, 0.09), (0.44, 0.075), (0.34, 0.07)): K.tongue(bits, hp(f, 0.075 * s, -0.045), (-UP + HF * 0.1), L * HS, 0.026 * HS, TOOTH, 'Head', sides=6, rings=4)
    for f, L in ((0.6, 0.12), (0.5, 0.06), (0.41, 0.06)): K.tongue(bits, hp(f, 0.055 * s, -0.17), (UP + X * s * 0.15), L * HS, 0.022 * HS, TOOTH, 'Head', sides=6, rings=4)
    K.tongue(bits, hp(-0.06, 0.13 * s, 0.1), (X * s * 0.42 + UP * 0.9 - HF * 0.55), 0.5, 0.11, EAR, f'Ear1.{"L" if s > 0 else "R"}', bend=V((0, 1, 0)), bendk=0.3, sides=8, rings=7, flat=0.35, profile=lambda t: 0.55 + 1.2 * t - 1.75 * t * t)
    for y, bone in ((-1.46, 'FF'), (0.59, 'FFB')):
        for k in range(3): K.tongue(bits, V((0.335 * s + (k - 1) * 0.095, y + 0.03 * abs(k - 1), 0.085)), V((0, -1, -0.25)), 0.13, 0.034, CLAW, f'{bone}.{"L" if s > 0 else "R"}', bend=V((0, 0, -1)), bendk=0.6, sides=6, rings=4)
# the tail
TB = [f'Tail{i}' for i in range(1, 8)]
for i in range(7):
    a, b = K.seg(TB[i])
    if i == 0: a = V((0, 0.78, 1.8))
    vs, fs = [], []; r0, r1 = 0.1 * (1 - i / 7.6), 0.1 * (1 - (i + 1) / 7.6)
    for p, r in ((a, r0), (b, r1)):
        for k in range(8): q = 2 * math.pi * k / 8; vs.append(p + V((math.cos(q) * r, 0, math.sin(q) * r)))
    for k in range(8): fs.append((k, (k + 1) % 8, 8 + (k + 1) % 8, 8 + k))
    if i == 6: fs.append(tuple(range(8, 16)))
    bits.add(vs, fs, BODY, 0.0, [TB[max(0, i - 1)]] * 8 + [TB[i]] * 8 if i else TB[0])
# the crest of flame: three ranks of tongues from the brow back to the shoulders
line = [hp(0.16, 0, 0.12), hp(-0.1, 0, 0.2), V((0, -1.55, 2.3)), V((0, -1.2, 2.25)), V((0, -0.8, 2.24))]
for k in range(17):
    t = k / 16 * (len(line) - 1); i = min(int(t), len(line) - 2); p = line[i].lerp(line[i + 1], t - i); q = k / 16
    bone = 'Head' if t < 1.2 else min(('Neck1', 'Neck2', 'Neck3', 'Torso3'), key=lambda n: K.dist_seg(p, *K.seg(n)))
    size = 0.45 + 0.55 * math.sin(math.pi * min(1, 0.22 + q * 0.75))
    for s in ((0,) if k % 2 else (-1, 1)) if k % 4 else (-1, 0, 1):
        K.tongue(fire, p + V((0.09 * s, 0, -0.1)), V((0.42 * s, 0.25 + 0.5 * q, 1)), (0.66 if s == 0 else 0.5) * size * R.uniform(0.88, 1.12), 0.115 * (0.75 + 0.25 * size), MANE, bone, bend=V((0, 1, 0.1)), bendk=0.55, sides=6, rings=6, flat=0.55,
                 profile=lambda t: (0.75 + 1.1 * t - 1.85 * t * t) if t < 0.95 else 0.05)
bits, fire = bits.build(), fire.build(); parts = [body, head, bits, fire]
print('TRIS', {o.name: K.tris(o) for o in parts}, sum(K.tris(o) for o in parts))

def paint(P):
    pid, g, pos, nrm, ao = P['pid'], P['grad'][..., None], P['pos'], P['nrm'], P['ao'][..., None]
    x, y, z = pos[..., 0:1], pos[..., 1:2], pos[..., 2:3]; up = nrm[..., 2:3]
    n1, n2 = fbm(pos, 3.0, 3, 3)[..., None], fbm(pos * np.array([1, 0.35, 1], np.float32), 12.0, 2, 4)[..., None]; occ = 0.45 + 0.55 * ss(0.1, 0.95, ao)
    red, lit, deep, dark = rgb(186, 34, 28), rgb(238, 84, 52), rgb(98, 12, 20), rgb(48, 30, 36)
    col = mix(red, lit, np.clip(up, 0, 1) * 0.45 + (n1 - 0.5) * 0.5); col = mix(col, deep, np.clip(-up, 0, 1) * 0.55 + ss(0.52, 0.75, n2) * 0.3)
    ribs = (0.5 + 0.5 * np.cos((y + 0.18 * z) * 2 * np.pi / 0.2)) ** 3 * ss(-0.75, -0.55, y) * ss(0.35, 0.15, y) * ss(1.35, 1.5, z) * ss(1.95, 1.75, z); col = mix(col, deep, ribs * 0.45)
    legd = ss(1.15, 0.6, z + (n1 - 0.5) * 0.5) * (pid == BODY)[..., None]; col = mix(col, dark * (0.8 + 0.5 * n2), legd)
    col = mix(col, rgb(255, 120, 40), np.exp(-((np.abs(x) - 0.0) / 0.13) ** 2) * ss(1.95, 2.1, z) * ss(0.0, -0.6, y) * 0.75)
    f = ((pos - np.array(H, np.float32)) * np.array(HF, np.float32)).sum(-1, keepdims=True) / HS; u = ((pos - np.array(H, np.float32)) * np.array(UP, np.float32)).sum(-1, keepdims=True) / HS
    face = mix(col, deep, ss(0.45, 0.8, f) * 0.6); face = mix(face, dark, np.exp(-(((f - 0.24) / 0.1) ** 2 + ((u - 0.05) / 0.06) ** 2)) * ss(0.04, 0.09, np.abs(x)) * 0.9); face = mix(face, deep, ss(-0.05, -0.12, u) * 0.4)
    col = np.where((pid == HEAD)[..., None], face, col) * occ
    fire_ = mix(mix(rgb(190, 30, 14), rgb(255, 132, 20), ss(0.0, 0.42, g)), rgb(255, 234, 96), ss(0.35, 0.85, g))
    for k, c in ((MANE, fire_), (CLAW, mix(rgb(120, 96, 84), rgb(240, 224, 196), g)), (EAR, mix(red, dark, ss(0.35, 0.95, g)) * occ), (NOSE, rgb(26, 16, 20)), (TOOTH, mix(rgb(206, 178, 130), rgb(255, 248, 226), g)), (MOUTH, rgb(96, 14, 22)), (EYE, rgb(255, 226, 90))):
        col = np.where((pid == k)[..., None], c * np.ones_like(col), col)
    return col
K.save_tex(paint(K.bake(parts)), f'{OUT}/firehound_texture.png')
K.materials('firehound', parts, f'{OUT}/firehound_texture.png', {'': ([i for i in range(1, 16) if i not in (EYE, MANE)], 0, None), '_glow': ([EYE, MANE], 0.55, None)})
K.strip_attrs(parts); K.export([K.join(parts, 'Firehound')], 'firehound')
