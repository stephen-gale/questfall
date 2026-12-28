# Northrend's half-giants on KayKit's Barbarian rig (scripts/blender/elemkit.py does the rig, the part builders, the bake
# and the export), so they play the Adventurers' own clips. All are one road, hulk.py's: a muscled body in metaballs,
# voxel remeshed and skinned by distance; a head sculpted the same way; hair and beard in thick locks; painted in numpy.
#
#   vrykul        the warrior: bare arms and chest, studded straps, leather trousers, fur-topped boots, a long braided
#                 beard and swept-back hair, a bearded axe and a round plank shield.
#   rarevrykulqueen  Queen Angerboda and Overseer Syra (named villains): the shield-maiden in a long gown, her waist bare, a stone in her girdle
#   vrykulmaiden  the shield-maiden: tall and lean, a brown leather cuirass and tassets, high boots, her hair tied back in
#                 a long tail, a broad sword and the round shield.
#   vrykulseer    the rune-seer: a long tan robe trimmed with bronze runes, one shoulder bare and tattooed, a beard to the
#                 belt, light in both hands.
#   vargul        a vrykul risen: stooped, grey-violet, horned and tusked, ragged beard, an ember burning in the ribs, a
#                 great notched axe.
#   kvaldir       a drowned vrykul: pale green, hair and beard of weed, barnacled leather, a harpoon's cruel hook of an axe.
#
#   python scripts/blender/vrykul.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import bpy, math, sys, os, random
import numpy as np
from mathutils import Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K, northkit as N
from elemkit import V, Part, BODY, EYE, rgb, mix, ss, fbm, cells

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]
assert FORM in ('vrykul', 'vrykulmaiden', 'vrykulseer', 'vargul', 'kvaldir', 'rarevrykulqueen')
MAIDEN, SEER, VARGUL, KVALDIR = (FORM == f for f in ('vrykulmaiden', 'vrykulseer', 'vargul', 'kvaldir'))
WARRIOR = FORM == 'vrykul'
QUEEN = FORM == 'rarevrykulqueen'; MAIDEN = MAIDEN or QUEEN
LEGS, LEATHER, GEM, WOOD, METAL, FUR, SHIELD, ROBE, BONE, HEAD, HAIR, TRIM = 2, 3, 4, 6, 7, 8, 9, 10, 11, 13, 14, 12   # part ids (5 the eyes)
R = random.Random(9)
TALL = WARRIOR or SEER      # these two stand on the bones every vrykul boss does: kinds.py's BODY['vrykul'], kept the same here
K.SHOULDER, K.ARM_K = (0.235, 1.12) if MAIDEN else (0.36, 1.32) if TALL else (0.31, 1.22)
rig = K.load(KK, OUT, 'Vrykul_Rig')
B = K.blob

# ---- The rest pose: legs half as long again, everything above them raised to match; the vargul stooped ----
LEG = 2.3 if MAIDEN else 3.0 if TALL else 2.35
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT'); eb = rig.data.edit_bones
z0, z1 = eb['foot.l'].head.z, eb['upperleg.l'].head.z; lift = (z1 - z0) * (LEG - 1)
for b in eb:
    n = b.name.split('.')[0]
    if TALL and n in ('upperleg', 'lowerleg', 'foot', 'toes'):
        for p in (b.head, b.tail): p.x *= 1.25
    if n in ('root', 'Rig') or 'foot' in n or 'toe' in n or 'heel' in n: continue
    for p in (b.head, b.tail): p.z = z0 + (p.z - z0) * LEG if n in ('upperleg', 'lowerleg', 'kneeIK') else p.z + lift
bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update()
if TALL: N.stoop({'spine': 4, 'chest': 10, 'head': -12})
if VARGUL or KVALDIR:
    rig.data.pose_position = 'POSE'
    def bend(n, deg): rig.pose.bones[n].rotation_quaternion = Quaternion(V((1, 0, 0)), math.radians(deg))
    bend('spine', 10); bpy.context.view_layer.update()
    sgn = 1 if (rig.matrix_world @ rig.pose.bones['spine'].tail).y < 0 else -1
    k = 1.0 if VARGUL else 0.55
    bend('spine', 8 * k * sgn); bend('chest', 17 * k * sgn); bend('head', -22 * k * sgn)
    bpy.context.view_layer.update(); rig.select_set(True)
    bpy.ops.object.mode_set(mode='POSE'); bpy.ops.pose.select_all(action='SELECT'); bpy.ops.pose.armature_apply(selected=False)
    bpy.ops.object.mode_set(mode='OBJECT')
    for pb in rig.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0)
    rig.data.pose_position = 'REST'; bpy.context.view_layer.update()
bh = lambda n: rig.matrix_world @ rig.data.bones[n].head_local
bt = lambda n: rig.matrix_world @ rig.data.bones[n].tail_local
CH, SP, HP, HD = bh('chest'), bh('spine'), bh('hips'), bh('head')
side = lambda s: 'l' if s > 0 else 'r'
print('BONES', {n: tuple(round(x, 2) for x in bh(n)) for n in ('hips', 'spine', 'chest', 'head', 'upperarm.l', 'hand.l', 'upperleg.l', 'lowerleg.l', 'foot.l')})

# ---- The body ----
W = 0.74 if MAIDEN else 1.0          # (how broad and thick)
mb, mbo = K.family('body', 0.02)
mid = CH.lerp(HD, 0.5); up_ = (HD - CH).normalized(); fwd = V((0, -1, 0)) if not VARGUL else up_.cross(V((1, 0, 0))) * -1
if fwd.y > 0: fwd = -fwd
for s in (1, -1):
    if MAIDEN:
        B(mb, mid + V((0.085 * s, -0.125, -0.035)), 0.115, 1.0, 0.95, 0.95); B(mb, mid + V((0.11 * s, 0.03, 0.0)), 0.15, 1.05, 0.95, 1.1)
        B(mb, HD + V((0.1 * s, 0.03, -0.05)), 0.085, 1.4, 0.95, 0.7)
    else:
        B(mb, mid + V((0.14 * s, 0, -0.02)) + fwd * 0.125, 0.175, 1.15, 0.8, 0.85)      # the chest
        B(mb, mid + V((0.155 * s, 0, -0.02)) - fwd * 0.07, 0.19, 1.0, 1.0, 1.15)        # the back
        B(mb, SP.lerp(CH, 0.75) + V((0.165 * s, 0.02, 0.0)), 0.145, 0.85, 1.0, 1.25)    # the flanks
        B(mb, HD + V((0.13 * s, 0.05, -0.03)), 0.12, 1.35, 1.0, 0.75)                   # the yoke of the neck
B(mb, SP.lerp(CH, 0.35), 0.225 * (0.72 if MAIDEN else 1), 1.08, 0.86, 1.15)
B(mb, HP + V((0, 0, 0.05)), 0.225 * (0.86 if MAIDEN else 1), 1.12, 0.92, 0.9)
B(mb, HD + V((0, 0.01, 0.02)), 0.125 * (0.72 if MAIDEN else 1), 1.0, 1.0, 1.1)
ak = 0.66 if MAIDEN else 1.0
for s in (1, -1):
    x = side(s)
    ua, ue, la, le, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}')
    B(mb, ua + V((0.04 * s, 0, 0.035 * ak)), 0.18 * (0.62 if MAIDEN else 1))
    K.tube(mb, ua, ue, 0.12 * ak, 0.1 * ak, 5)
    B(mb, ua.lerp(ue, 0.62) + V((0, -0.04 * ak, 0.02 * ak)), 0.108 * ak, 1.25, 0.9, 0.95)
    B(mb, ua.lerp(ue, 0.62) + V((0, 0.055 * ak, -0.01)), 0.1 * ak, 1.25, 0.9, 0.95)
    K.tube(mb, la, le, 0.11 * ak, 0.088 * ak, 5)
    B(mb, la.lerp(le, 0.35) + V((0, 0, 0.025 * ak)), 0.13 * ak, 1.25, 1.0, 0.95)
    fc = ha.lerp(he, 0.6); k = 0.72 if MAIDEN else 0.94
    B(mb, fc, 0.115 * k, 1.15, 1.1, 0.95, stiff=3)
    for dy in (-0.1, -0.033, 0.033, 0.1):
        r = he + V((0.0, dy * k, 0.02)); B(mb, r + V((0.03 * s, 0, 0)), 0.045 * k); B(mb, r + V((0.05 * s, 0, -0.07 * k)), 0.042 * k)
    B(mb, ha.lerp(he, 0.45) + V((0.03 * s, -0.13 * k, -0.05 * k)), 0.05 * k, 1.3, 1, 1)
body = K.to_mesh(mbo, 'body', voxel=0.014, ratio=0.075, smooth_it=4)
K.soft_weights(body, ['hips', 'spine', 'chest', 'head'] + [f'{n}.{x}' for n in ('upperarm', 'lowerarm', 'hand') for x in 'lr'],
               t0={'upperarm.l': 0.3, 'upperarm.r': 0.3}, bias={'head': 1.7})
legs = []
lk = 0.76 if MAIDEN else 0.78 if SEER else 1.0      # (his legs thinner: the robe hides them)
for s in (1, -1):
    x = side(s)
    ua, ue, la, le, fa = bh(f'upperleg.{x}'), bt(f'upperleg.{x}'), bh(f'lowerleg.{x}'), bt(f'lowerleg.{x}'), bh(f'foot.{x}')
    lm, lo = K.family(f'leg.{x}', 0.018)
    K.tube(lm, ua, ue, 0.17 * lk, 0.12 * lk, 7); B(lm, ua.lerp(ue, 0.4) + V((0.03 * s, -0.04, 0)), 0.14 * lk, 1, 0.9, 1.3)
    B(lm, ue + V((0, -0.05 * lk, 0)), 0.085 * lk); K.tube(lm, la, le, 0.115 * lk, 0.095 * lk, 5)
    B(lm, la.lerp(le, 0.4) + V((0.01 * s, 0.045 * lk, 0)), 0.115 * lk, 1, 0.9, 1.3)
    B(lm, V((fa.x, fa.y - 0.08, 0.075)), 0.115 * (0.84 if MAIDEN else 1), 1.05, 1.75, 0.68)       # the boot
    leg = K.to_mesh(lo, f'leg.{x}', voxel=0.015, ratio=0.1, smooth_it=4)
    for a in leg.data.attributes['pid'].data: a.value = LEGS
    K.soft_weights(leg, ['hips', f'upperleg.{x}', f'lowerleg.{x}', f'foot.{x}', f'toes.{x}'], t0={f'upperleg.{x}': 0.15})
    if QUEEN:        # (nothing above the knee: it would only come through her gown)
        import bmesh
        bm = bmesh.new(); bm.from_mesh(leg.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > la.z * 0.95], context='VERTS'); bm.to_mesh(leg.data); bm.free()
    legs.append(leg)

# ---- The head ----
hs = 0.72 if MAIDEN else 0.8
HC = HD + V((0, -0.03 if not VARGUL else -0.13, 0.215 * hs)) if not KVALDIR else HD + V((0, -0.08, 0.2 * hs))
hp_ = lambda x, y, z: HC + V((x, y, z)) * hs
hm, ho = K.family('head', 0.013)
hb = lambda x, y, z, r, *a, **k: B(hm, hp_(x, y, z), r * hs, *a, **k)
hb(0, 0.02, 0.05, 0.18, 0.93, 1.08, 1.0)
if MAIDEN: hb(0, -0.06, -0.085, 0.105, 0.98, 1.0, 1.05); hb(0, -0.14, -0.16, 0.045, 0.9, 1, 0.8)
else: hb(0, -0.06, -0.1, 0.13, 1.02, 1.0, 1.0)
for s in (1, -1):
    hb(0.07 * s, -0.16, 0.045, 0.045 if not MAIDEN else 0.034, 1.5, 0.85, 0.62, rot=Quaternion(V((0, 1, 0)), (0.28 if not MAIDEN else 0.1) * s))
    hb(0.072 * s, -0.195, -0.008, 0.036, 1.1, 0.9, 0.8, neg=True, stiff=3)
    hb(0.1 * s, -0.13, -0.065, 0.046, 1.0, 0.9, 0.85)
    if not MAIDEN: hb(0.028 * s, -0.2, -0.08, 0.02)
    hb(0.175 * s, 0.015, 0.0, 0.036, 0.5, 1.0, 1.35)
nz = 0.8 if MAIDEN else 1.0
hb(0, -0.185, -0.02, 0.025 * nz, 0.9, 1, 1.7); hb(0, -0.212, -0.07, 0.031 * nz)
if MAIDEN: hb(0, -0.168, -0.115, 0.026, 1.7, 1, 0.75)       # the lips
head = K.to_mesh(ho, 'head', voxel=0.011, ratio=0.12, smooth_it=3)
for a in head.data.attributes['pid'].data: a.value = HEAD
K.rigid(head, 'head')
htree, btree, wtree = K.surface([head]), K.surface([body]), K.surface([body] + (legs if not QUEEN else []))

bits, hair = Part('bits'), Part('hair')
for s in (1, -1):
    loc, _ = K.hit(htree, hp_(0.072 * s, -2, -0.012), V((0, 1, 0)))
    K.ellipsoid(bits, loc + V((0, 0.005, 0)), (0.031 * hs, 0.015 * hs, 0.016 * hs), EYE, 'head', rot=Quaternion(V((0, 1, 0)), (0.2 if not MAIDEN else -0.05) * s), seg=10, rings=6, g=1.0)

# ---- Hair and beard ----
def lock(x, z, L, w, spread, out=0.0, bone='head'):
    loc, n = K.hit(htree, hp_(x, -2, z), V((0, 1, 0)))
    if not loc: return
    K.tongue(hair, loc + V((0, 0.035, 0.02)), V((x * spread, -0.42 - out, -1)), L * hs, w * hs, HAIR, bone, bend=V((-x * 0.9, 0.38, -0.5)), bendk=0.75, sides=6, rings=7, flat=0.75,
             twist=R.uniform(-0.5, 0.5), profile=lambda t: (1 - t ** 2.2) * (0.85 + 0.25 * math.sin(t * 9)))
def mane(a, e, L, w, down=1.0, drop=2.0):      # a lock off the skull: a round from the nape, e up from the ears
    q = V((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))); c = hp_(0, 0.02, 0.05)
    loc, _ = K.hit(htree, c + q * 0.7, -q)
    if not loc: return
    K.tongue(hair, loc - q * 0.02, (q * 0.6 + V((0, 0.12, -down))).normalized(), L * hs, w * hs * 1.15, HAIR, 'head', bend=V((0, 0.02, -1)), bendk=drop, sides=6, rings=7, flat=0.55,
             profile=lambda t: (1 - t ** 2.4) * (0.9 + 0.2 * math.sin(t * 8 + a * 3)))
def braid(p, d, L, w, bone, n=6, bend=V((0, 0, -1)), bendk=0.4, cap=True):    # beads of hair, bound with a metal ring
    d = d.normalized(); q = p.copy()
    for i in range(n):
        r = w * (1 - 0.45 * i / n); K.ellipsoid(hair, q, (r, r * 0.85, L / n * 0.68), HAIR, bone, rot=V((0, 0, 1)).rotation_difference(d) @ Quaternion(V((0, 0, 1)), i * 0.8), seg=7, rings=5, g=0.3 + 0.4 * (i % 2))
        q = q + d * (L / n); d = (d + bend * (bendk / n)).normalized()
    if cap:
        K.lathe(bits, q - d * 0.012, d, [(0, w * 0.45), (0, w * 0.68), (0.045, w * 0.68), (0.045, w * 0.45), (0, w * 0.45)], METAL, bone, sides=8)
        K.tongue(hair, q + d * 0.03, d, L * 0.24, w * 0.55, HAIR, bone, bend=bend, bendk=0.2, sides=6, rings=4)
if MAIDEN:        # drawn back smooth into a high tail, a braid falling before each ear
    K.ellipsoid(hair, hp_(0, 0.16, 0.16), (0.065 * hs, 0.06 * hs, 0.06 * hs), HAIR, 'head', seg=8, rings=6)
    K.lathe(bits, hp_(0, 0.185, 0.165), V((0, 1, 0.1)), [(0, 0.03), (0, 0.047), (0.035, 0.047), (0.035, 0.03), (0, 0.03)], METAL, 'head', sides=10)
    for k in range(5): K.tongue(hair, hp_(0.02 * (k - 2), 0.21, 0.165), V((0.12 * (k - 2), 1, 0.25)), 0.6 + 0.05 * (k % 2), 0.045, HAIR, 'head', bend=V((0, -0.12, -1)), bendk=2.2, sides=6, rings=9, flat=0.8, profile=lambda t: 0.75 + 0.6 * math.sin(t * 3.0) - 1.1 * t ** 3)
    for s in (1, -1): braid(hp_(0.155 * s, -0.06, -0.03), V((0.18 * s, -0.1, -1)), 0.32, 0.03, 'head', n=6)
else:
    LB = {'vrykul': 0.58, 'vrykulseer': 0.8, 'vargul': 0.42, 'kvaldir': 0.75}[FORM]
    for i in range(9):
        u = (i - 4) / 4; lock(0.145 * u, -0.12 - 0.02 * (1 - abs(u)), LB * (1 - 0.42 * abs(u)) + R.uniform(-0.03, 0.03) * (2 if VARGUL else 1), 0.05, 1.0)
    for i in range(4 if WARRIOR else 6):
        u = (i - (1.5 if WARRIOR else 2.5)) / 2.5; lock(0.12 * u, -0.145, LB * (0.86 - 0.3 * abs(u)), 0.05, 0.8, 0.22)
    for s in (1, -1):
        K.tongue(hair, hp_(0.02 * s, -0.215, -0.1), V((s, -0.25, -0.35)), 0.23 * hs, 0.034 * hs, HAIR, 'head', bend=V((0.1 * s, 0.1, -1)), bendk=1.5, sides=6, rings=6)
        for k in range(3): lock(0.155 * s, -0.03 - 0.045 * k, 0.2 + 0.05 * k, 0.038, 1.6)
        if WARRIOR: braid(hp_(0.055 * s, -0.24, -0.2), V((0.14 * s, -0.35, -1)), 0.6, 0.052, 'head', n=8)
    if SEER: braid(hp_(0, -0.29, -0.3), V((0, -0.3, -1)), 0.42, 0.058, 'head', n=6)
    n1 = 9 if not VARGUL else 7
    for j, e in enumerate((0.05, 0.5, 0.95) if not KVALDIR else (-0.1, 0.12)):       # (the drowned are bald on top)
        for i in range(n1 - 2 * j):
            u = (i / (n1 - 2 * j - 1) * 2 - 1); L = (0.6 if WARRIOR else 0.95 if KVALDIR else 0.7) * (1 - 0.28 * abs(u)) * (0.8 if VARGUL else 1) - 0.02 * j + R.uniform(-0.05, 0.05)
            mane(u * (1.72 - 0.1 * j), e, L, 0.062 if not VARGUL else 0.045, down=0.9 - 0.3 * j)
    if WARRIOR:      # a topknot, bound and spilling backwards
        K.lathe(bits, hp_(0, 0.05, 0.215), V((0, 0.35, 1)), [(0, 0.035), (0, 0.056), (0.05, 0.05), (0.05, 0.03), (0, 0.035)], METAL, 'head', sides=10)
        for k in range(6): K.tongue(hair, hp_(0.018 * (k - 2.5), 0.075, 0.25), V((0.13 * (k - 2.5), 0.55 + 0.1 * (k % 2), 1)), 0.42 * hs, 0.042, HAIR, 'head', bend=V((0.02 * (k - 2.5), 0.45, -1)), bendk=2.6, sides=6, rings=8, profile=lambda t: 0.8 + 0.5 * math.sin(t * 3) - 1.05 * t ** 3)
if VARGUL:         # a tusk either side of the mouth (his horn is on the shoulder)
    for s in (1, -1):
        K.tongue(bits, hp_(0.075 * s, -0.185, -0.125), V((0.6 * s, -0.8, 0.1)), 0.2, 0.03, BONE, 'head', bend=V((0.1 * s, 0, 1)), bendk=1.8, sides=6, rings=6)

# ---- The gear's helpers ----
def ring(part, c, axis, r0, h, th, pid, bone, sides=16, bulge=0.0, wob=None):
    a = axis.normalized()
    K.lathe(part, c - a * h / 2, a, [(0, r0), (0, r0 + th), (h * 0.5, r0 + th + bulge), (h, r0 + th), (h, r0)], pid, bone, sides=sides, wob=wob)
def around(bone, t, tree=None):
    a, b = bh(bone), bt(bone); c = a.lerp(b, t); d = (b - a).normalized(); u, w = K.frame(d); rs = []
    for k in range(8):
        q = u * math.cos(k * math.pi / 4) + w * math.sin(k * math.pi / 4); loc, _ = K.hit(tree or btree, c + q * 0.6, -q)
        if loc: rs.append((loc - c).length)
    return c, d, sorted(rs)[len(rs) // 2 + 1] if rs else 0.12
def tufts(c, axis, r, n, L, w, bone, pid=FUR, out=0.55, jag=0.3, flat=0.55):      # a ruff of fur: tufts lying along the limb
    u, v = K.frame(axis); a0 = axis.normalized()
    for k in range(n):
        a = 2 * math.pi * k / n; q = u * math.cos(a) + v * math.sin(a)
        K.tongue(bits, c + q * r, q * out + a0, L * (1 + jag * R.uniform(-1, 1)), w * 1.45, pid, bone, bend=a0, bendk=0.6, sides=6, rings=4, flat=flat, twist=0, profile=lambda t: (1 - t ** 1.7) * 1.0)
def waist(z, off, h, th, pid, bone='hips', n=26, tree=None):
    verts, faces = [], []
    for k in range(n):
        a = 2 * math.pi * k / n; q = V((math.sin(a), -math.cos(a), 0)); loc, _ = K.hit(tree or wtree, V((0, 0, z)) + q * 0.6, -q)
        r = ((loc - V((0, 0, z))).length if loc else 0.26) + off
        for dz, dr in ((-h / 2, 0), (-h / 2, th), (h / 2, th), (h / 2, 0)): verts.append(V((0, 0, z + dz)) + q * (r + dr))
    for k in range(n):
        for j in range(4): faces.append((k * 4 + j, k * 4 + (j + 1) % 4, ((k + 1) % n) * 4 + (j + 1) % 4, ((k + 1) % n) * 4 + j))
    bits.add(verts, faces, pid, 0.5, bone)
def strap(pts, w, pid=LEATHER, bone='chest', studs=0, off=0.012):     # a band laid over the body through front (or back) points (x, z, side)
    vs, fs, C = [], [], []
    for x, z, yy in pts:
        loc, n = K.hit(btree, V((x, 2 * yy, z)), V((0, -yy, 0)))
        if loc: C.append((loc, n if n.y * yy > 0 else -n))
    for i, (c, n) in enumerate(C):
        t = (C[min(i + 1, len(C) - 1)][0] - C[max(i - 1, 0)][0]).normalized(); b = t.cross(n).normalized()
        for sx, h in ((-1, -0.02), (-1, off), (1, off), (1, -0.02)): vs.append(c + b * sx * w / 2 + n * h)
        if studs and i % studs == studs // 2: K.ellipsoid(bits, c + n * off, (0.02, 0.02, 0.02), METAL, bone, seg=6, rings=4, g=0.9)
    for i in range(len(C) - 1):
        for j in range(4): fs.append((i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j))
    fs += [(0, 1, 2, 3), tuple(len(vs) - 4 + j for j in (3, 2, 1, 0))]
    bits.add(vs, fs, pid, 0.5, bone)
skirt = lambda *a, **k: N.skirt(wtree, *a, **k)     # cloth hung from the waist
front = lambda z, x=0: K.hit(wtree, V((x, -2, z)), V((0, 1, 0)))[0]
M = {s: rig.matrix_world @ rig.data.bones[f'handslot.{s}'].matrix_local for s in 'lr'}
hl = lambda x, y, z: M['r'] @ V((x, y, z))
def haft(y0, y1, r, pid, r1=None):
    n = 7; vs, fs = [], []; r1 = r1 or r
    for j in range(4):
        y = y0 + (y1 - y0) * j / 3; q = r + (r1 - r) * j / 3
        for k in range(n): a = 2 * math.pi * k / n; vs.append(hl(math.cos(a) * q, y, math.sin(a) * q))
    for j in range(3):
        for k in range(n): fs.append((j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k))
    fs += [tuple(range(n))[::-1], tuple(range(3 * n, 4 * n))]; bits.add(vs, fs, pid, 0.5, 'hand.r')
def plate(outline, th, pid, edge=None):     # a blade: an outline in the slot's x, y, thick at the middle, thin where edge(x, y) is 1
    n = len(outline); cx = sum(p[0] for p in outline) / n; cy = sum(p[1] for p in outline) / n; vs, gs, fs = [], [], []
    for sgn in (1, -1):
        for x, y in outline: e = edge(x, y) if edge else 0.5; vs.append(hl(x, y, sgn * th * (1 - 0.88 * e))); gs.append(e)
        for x, y in outline: X, Y = cx + (x - cx) * 0.62, cy + (y - cy) * 0.72; vs.append(hl(X, Y, sgn * th)); gs.append(0.15)
        vs.append(hl(cx, cy, sgn * th)); gs.append(0.1)
    m = 2 * n + 1
    for o in (0, m):
        for k in range(n): q = (k + 1) % n; fs += [(o + k, o + q, o + n + q, o + n + k), (o + n + k, o + n + q, o + 2 * n)]
    for k in range(n): q = (k + 1) % n; fs.append((k, q, m + q, m + k))
    bits.add(vs, fs, pid, gs, 'hand.r')
def axe(L, S, notched=False):
    haft(-0.3, L, 0.03, WOOD); y = L - 0.2 * S
    pts = [(0.0, y - 0.08 * S), (0.12 * S, y - 0.08 * S), (0.24 * S, y - 0.26 * S), (0.4 * S, y - 0.36 * S)]
    for k in range(7):
        a = -0.85 + 1.75 * k / 6; r = 0.47 * S - (0.05 * S if notched and k in (2, 5) else 0); pts.append((math.cos(a) * r + 0.02, y - 0.02 + math.sin(a) * r * 0.86))
    pts += [(0.2 * S, y + 0.19 * S), (0.1 * S, y + 0.09 * S), (0.0, y + 0.09 * S)]
    plate(pts, 0.034, METAL, lambda a, b: float(ss(0.22 * S, 0.4 * S, a)))
    for yy in (y - 0.09 * S, y + 0.09 * S): K.lathe(bits, hl(0, yy - 0.02, 0), hl(0, 1, 0) - hl(0, 0, 0), [(0, 0.02), (0, 0.05), (0.04, 0.05), (0.04, 0.02), (0, 0.02)], TRIM, 'hand.r', sides=8)
    K.tongue(bits, hl(0, y, 0), hl(-1, 0.1, 0) - hl(0, 0, 0), 0.17 * S, 0.045, METAL, 'hand.r', sides=6, rings=4)
def round_shield(r, c=(0.0, 0.0, 0.11)):
    ML = M['l']; q = lambda x, y, z: ML @ V((c[0] + x, c[1] + y, c[2] + z)); n = 24; vs, fs, gs = [], [], []
    prof = ((0.0, 0.05), (0.35, 0.045), (0.7, 0.025), (0.93, 0.0))
    for z in (0.0, -0.035):
        for t, h in prof[1:]:
            for k in range(n): a = 2 * math.pi * k / n; vs.append(q(math.cos(a) * r * t, math.sin(a) * r * t, h + z)); gs.append(t)
        vs.append(q(0, 0, 0.05 + z)); gs.append(0)
    m = 3 * n + 1
    for o in (0, m):
        for k in range(n):
            p = (k + 1) % n; fs.append((o + k, o + p, o + 3 * n))
            for j in range(2): fs.append((o + j * n + k, o + j * n + p, o + (j + 1) * n + p, o + (j + 1) * n + k))
    for k in range(n): p = (k + 1) % n; fs.append((2 * n + k, 2 * n + p, m + 2 * n + p, m + 2 * n + k))
    bits.add(vs, fs, SHIELD, gs, 'hand.l')
    ax = q(0, 0, 1) - q(0, 0, 0)
    K.lathe(bits, q(0, 0, -0.05), ax, [(0, r * 0.89), (0, r), (0.03, r * 1.03), (0.065, r), (0.065, r * 0.89), (0, r * 0.89)], METAL, 'hand.l', sides=n, g=lambda j, k: 0.35 + 0.4 * (k % 6 == 0))
    K.ellipsoid(bits, q(0, 0, 0.05), (r * 0.27, r * 0.27, 0.075), METAL, 'hand.l', rot=V((0, 0, 1)).rotation_difference(ax), seg=12, rings=6, g=0.75)
    for k in range(6): a = 2 * math.pi * k / 6; K.ellipsoid(bits, q(math.cos(a) * r * 0.965, math.sin(a) * r * 0.965, 0.02), (0.022, 0.022, 0.022), METAL, 'hand.l', seg=6, rings=4, g=1)

skirts = []
WZ = HP.z + 0.12
f = front(WZ)
if not SEER and not QUEEN:       # boots: fur at the top, turned down, and straps round the shins
    for s in (1, -1):
        x = side(s); lt = K.surface([legs[0 if s > 0 else 1]]); c, d, r = around(f'lowerleg.{x}', 0.12, lt)
        if not MAIDEN: tufts(c + V((0, 0, 0.02)), V((0, 0, -1)), r - 0.02, 13, 0.19, 0.055, f'lowerleg.{x}', out=0.5); ring(bits, c + V((0, 0, 0.02)), d, r - 0.02, 0.06, 0.035, LEATHER if not KVALDIR else HAIR, f'lowerleg.{x}')
        else: ring(bits, c, d, r - 0.012, 0.07, 0.03, FUR, f'lowerleg.{x}', bulge=0.02)
        for t in (0.55, 0.8): c, d, r = around(f'lowerleg.{x}', t, lt); ring(bits, c, V((0, 0.1, -1)), r - 0.006, 0.035, 0.016, TRIM if MAIDEN else LEATHER, f'lowerleg.{x}', sides=12)
for s in (1, -1):  # bracers
    x = side(s)
    c, d, r = around(f'lowerarm.{x}', 0.6); ring(bits, c, d, r - 0.012, 0.2 if not MAIDEN else 0.17, 0.02, LEATHER, f'lowerarm.{x}', bulge=0.006)
    for t in (0.28, 0.92): c, d, r = around(f'lowerarm.{x}', t); ring(bits, c, d, r - 0.01, 0.035, 0.032, METAL if not KVALDIR else TRIM, f'lowerarm.{x}', sides=14)
if WARRIOR or VARGUL or KVALDIR:
    waist(WZ, -0.008, 0.11, 0.035, LEATHER)
    K.ellipsoid(bits, f + V((0, -0.035, 0)), (0.085, 0.035, 0.075), METAL if not VARGUL else BONE, 'hips', seg=12, rings=7, g=0.8)
    for k in range(17):      # a fur kilt's edge (rags on the dead)
        a = 2 * math.pi * k / 17; q = V((math.sin(a), -math.cos(a), 0)); loc, _ = K.hit(wtree, V((0, 0, WZ - 0.03)) + q * 0.6, -q)
        if loc: K.tongue(bits, loc + q * 0.008, V((q.x * 0.4, q.y * 0.4, -1)), 0.2 + R.uniform(-0.03, 0.05), 0.095, FUR if WARRIOR else HAIR if KVALDIR and k % 2 else LEATHER, 'hips', bend=V((0, 0, -1)), bendk=0.5, sides=6, rings=4, flat=0.35, profile=lambda t: 1 - t ** 3)
if WARRIOR:
    zc = CH.z
    for s in (1, -1):        # two studded straps crossing under a bronze disc, and over the back
        P = [(s * (0.25 - 0.045 * i), zc + 0.2 - 0.052 * i, -1) for i in range(10)]; strap(P, 0.07, studs=2, off=0.014 + 0.006 * (s > 0)); strap([(a, b, 1) for a, b, _ in P], 0.07, off=0.014 + 0.006 * (s > 0))
    c = front(zc - 0.075); K.ellipsoid(bits, c + V((0, -0.02, 0)), (0.075, 0.03, 0.075), METAL, 'chest', seg=12, rings=6, g=0.9)
if WARRIOR or KVALDIR:
    for s in ((1, -1) if WARRIOR else (1,)):       # shoulder pads: a leather cap trimmed with fur, a horn spike
        x = side(s); ua = bh(f'upperarm.{x}'); c = ua + V((0.055 * s, 0, 0.06))
        K.ellipsoid(bits, c, (0.2, 0.2, 0.15), LEATHER, f'upperarm.{x}', rot=Quaternion(V((0, 1, 0)), 0.35 * s), seg=14, rings=8, g=0.6)
        tufts(c + V((0.05 * s, 0, -0.03)), V((0.8 * s, 0, -0.6)), 0.165, 14, 0.16, 0.055, f'upperarm.{x}', out=0.5, pid=FUR if WARRIOR else HAIR)
        for yy in (-0.08, 0.08): K.tongue(bits, c + V((0.04 * s, yy, 0.12)), V((0.5 * s, yy, 1)), 0.17, 0.035, BONE if WARRIOR else TRIM, f'upperarm.{x}', bend=V((0, 0, 1)), bendk=0.5, sides=6, rings=4)
if WARRIOR: axe(0.86, 1.0); round_shield(0.42)
if VARGUL or KVALDIR:       # the long rag hanging before and behind, to the knee
    for yy, z0 in ((-1, 0), (1, 0)):
        c = K.hit(wtree, V((0, 2 * yy, WZ - 0.04)), V((0, -yy, 0)))[0]
        for k in range(4 if VARGUL else 5): u = k - (1.5 if VARGUL else 2); K.tongue(bits, c + V((0.075 * u, 0.02 * yy + 0.008 * (k % 2) * yy, 0)), V((0.05 * u, 0.12 * yy, -1)), 0.62 - 0.07 * abs(u) + R.uniform(-0.05, 0.05), 0.085, LEATHER if k % 2 or KVALDIR else HAIR, 'hips', sides=6, rings=5, flat=0.25, profile=lambda t: 1 - 0.7 * t ** 4)
if KVALDIR:
    strap([(0.25 - 0.045 * i, CH.z + 0.2 - 0.052 * i, -1) for i in range(10)], 0.08); strap([(0.25 - 0.045 * i, CH.z + 0.2 - 0.052 * i, 1) for i in range(10)], 0.08)
    for k in range(9):       # barnacles
        a = R.uniform(-1, 1); loc, n = K.hit(btree, V((0.2 * a, -2 if k % 2 else 2, CH.z + R.uniform(-0.05, 0.2))), V((0, 1 if k % 2 else -1, 0)))
        if loc: K.lathe(bits, loc - n * 0.01, n, [(0, 0.045), (0.03, 0.022), (0.02, 0.012)], TRIM, 'chest', sides=7)
    axe(0.95, 0.95, True)
if VARGUL:
    haft(-0.42, 0.98, 0.034, WOOD); L = 1.04
    axe(1.0, 1.2, True)
    c = K.hit(btree, V((0, CH.y - 2, CH.z + 0.02)), V((0, 1, 0)))[0]       # the ember in the ribs, ribs across it
    K.ellipsoid(bits, c + V((0, 0.012, 0)), (0.1, 0.035, 0.12), GEM, 'chest', seg=12, rings=7, g=1.0)
    for k, dz in enumerate((0.085, 0.02, -0.045)):
        for s in (1, -1): K.tongue(bits, c + V((0.125 * s, 0.0, dz + 0.02)), V((-s, -0.32, -0.12)), 0.135, 0.02, BONE, 'chest', bend=V((0, 1, -0.2)), bendk=0.7, sides=6, rings=5, profile=lambda t: 1 - 0.6 * t * t)
    ua = bh('upperarm.r'); cc = ua + V((-0.05, 0, 0.06)); K.ellipsoid(bits, cc, (0.21, 0.21, 0.16), LEATHER, 'upperarm.r', rot=Quaternion(V((0, 1, 0)), -0.35), seg=14, rings=8, g=0.6)
    for a, l, w in ((-0.13, 0.17, 0.04), (0.02, 0.56, 0.085), (0.15, 0.17, 0.04)): K.tongue(bits, cc + V((-0.03, a, 0.1)), V((-0.6, a * 2, 1)), l, w, BONE, 'upperarm.r', bend=V((1, 0, 0.3)), bendk=0.5, sides=6, rings=5)
if MAIDEN:
    # A leather cuirass over the painted leather, a bronze-edged neckline, a skirt of overlapping tassets, pauldrons.
    waist(WZ + 0.01, -0.004, 0.075, 0.03, TRIM); K.ellipsoid(bits, front(WZ) + V((0, -0.03, 0.01)), (0.055, 0.025, 0.055), METAL, 'hips', seg=10, rings=6, g=0.9)
    for row, (n, L, o, dz) in enumerate(((13, 0.3, 0.0, -0.02), (13, 0.17, 0.02, 0.0))):
        for k in range(n) if not QUEEN else ():
            a = 2 * math.pi * (k + 0.5 * row) / n; q = V((math.sin(a), -math.cos(a), 0)); loc, _ = K.hit(wtree, V((0, 0, WZ - 0.03)) + q * 0.6, -q)
            if loc: K.tongue(bits, loc + q * (0.006 + o) + V((0, 0, dz)), V((q.x * 0.33, q.y * 0.33, -1)), L, 0.07, LEATHER, 'hips', bend=V((0, 0, -1)), bendk=0.3, sides=6, rings=5, flat=0.24, profile=lambda t: 1.0 - 0.75 * max(0, t - 0.6) * 1.6)
    for s in (1, -1):
        x = side(s); ua = bh(f'upperarm.{x}')
        for k, (ox, oz, sz) in enumerate(((0.02, 0.055, 1.0), (0.075, 0.02, 0.86))): K.ellipsoid(bits, ua + V((ox * s, 0, oz)), (0.115 * sz, 0.135 * sz, 0.09 * sz), LEATHER, f'upperarm.{x}', rot=Quaternion(V((0, 1, 0)), (0.3 + 0.3 * k) * s), seg=12, rings=7, g=0.75 - 0.35 * k)
        tufts(ua + V((0.02 * s, 0.03, 0.085)), V((0.6 * s, 0.1, 0.1)), 0.05, 7, 0.11, 0.045, f'upperarm.{x}', out=1.0)
    if QUEEN:            # a long gown from the hips, a wide girdle with its stone, a leather flap under it, gauntlets
        skirts.append(skirt(WZ + 0.02, WZ - 0.03, 0.42, ROBE, off=0.02)); waist(WZ + 0.0, 0.016, 0.13, 0.03, LEATHER); f = front(WZ)
        K.ellipsoid(bits, f + V((0, -0.045, 0.0)), (0.075, 0.03, 0.085), TRIM, 'hips', seg=14, rings=7, g=0.7); K.ellipsoid(bits, f + V((0, -0.065, 0.0)), (0.042, 0.028, 0.055), GEM, 'hips', seg=12, rings=7, g=1.0)
        for q in (-1, 0, 1): K.tongue(bits, f + V((0.13 * q, 0.03 * abs(q) - 0.03, -0.04)), V((0.35 * q, -0.2, -1)), 0.26 - 0.05 * abs(q), 0.085, LEATHER, 'hips', bend=V((0, 0, -1)), bendk=0.3, sides=6, rings=5, flat=0.24, profile=lambda t: 1.0 - 0.7 * max(0, t - 0.6) * 1.6)
        for x in 'lr': c, d, r_ = around(f'lowerarm.{x}', 0.35); ring(bits, c, d, r_ - 0.004, 0.07, 0.035, LEATHER, f'lowerarm.{x}'); c, d, r_ = around(f'lowerarm.{x}', 0.75); ring(bits, c, d, r_ - 0.004, 0.13, 0.022, LEATHER, f'lowerarm.{x}')
    else: haft(-0.13, 0.13, 0.024, LEATHER); K.ellipsoid(bits, hl(0, -0.15, 0), (0.04, 0.04, 0.04), TRIM, 'hand.r', seg=8, rings=6, g=0.8)
    QUEEN or K.tongue(bits, hl(-0.14, 0.14, 0), hl(1, 0, 0) - hl(0, 0, 0), 0.28, 0.03, TRIM, 'hand.r', sides=6, rings=5, profile=lambda t: 1)
    QUEEN or plate([(-0.055, 0.14), (0.055, 0.14), (0.06, 0.5), (0.066, 0.8), (0.0, 1.0), (-0.066, 0.8), (-0.06, 0.5)], 0.022, METAL, lambda a, b: 0.9); QUEEN or round_shield(0.39)
if SEER:
    skirts.append(skirt(WZ + 0.03, WZ - 0.03, 0.45, ROBE, off=0.055)); waist(WZ + 0.02, 0.012, 0.1, 0.035, LEATHER)
    K.ellipsoid(bits, front(WZ + 0.02) + V((0, -0.05, 0)), (0.075, 0.035, 0.075), TRIM, 'hips', seg=12, rings=7, g=0.9)
    # The robe's front panel, a strip of runes from the belt to the hem.
    vs, fs, gs = [], [], []
    for j in range(6):
        t = j / 5; y0 = f.y - 0.055 - (0.45 + f.y) * t ** 0.55
        for sx, dy in ((-1, 0.03), (-1, 0), (1, 0), (1, 0.03)): vs.append(V((0.085 * sx * (1 + 0.15 * t), y0 + dy, WZ - (WZ - 0.06) * t))); gs.append(1 - t)
    for j in range(5):
        for k in range(4): fs.append((j * 4 + k, j * 4 + (k + 1) % 4, j * 4 + 4 + (k + 1) % 4, j * 4 + 4 + k))
    fs += [(0, 1, 2, 3), (23, 22, 21, 20)]
    p = Part('panel'); p.add(vs, fs, TRIM, gs, None); ob = p.build()
    for i in range(24):
        t = (i // 4) / 5; wl = min(0.8, t * 1.3)
        for g, w in (('hips', 1 - wl), ('upperleg.l', wl / 2), ('upperleg.r', wl / 2)):
            if w > 0: (ob.vertex_groups.get(g) or ob.vertex_groups.new(name=g)).add([i], w, 'REPLACE')
    skirts.append(ob)
    # A fur mantle over the left shoulder and a strap across; rings of runes lit about the fists.
    ua = bh('upperarm.l'); c = ua + V((0.04, 0, 0.07)); K.ellipsoid(bits, c, (0.2, 0.21, 0.14), LEATHER, 'upperarm.l', rot=Quaternion(V((0, 1, 0)), 0.3), seg=14, rings=8, g=0.6)
    tufts(c + V((0.04, 0, -0.03)), V((0.8, 0, -0.6)), 0.165, 14, 0.18, 0.06, 'upperarm.l'); tufts(c + V((-0.08, 0, 0.06)), V((0.3, 0, 1)), 0.1, 9, 0.13, 0.055, 'upperarm.l', out=1.2)
    for yy in (-1, 1): strap([(0.24 - 0.045 * i, CH.z + 0.21 - 0.05 * i, yy) for i in range(11)], 0.1, pid=TRIM)
    for s in (1, -1):
        x = side(s); h = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.75)
        for k in range(6): a = 2 * math.pi * k / 6; q = V((0.25 * math.sin(a * 2), math.cos(a), math.sin(a))); K.tongue(bits, h + q * 0.15, V((0.25 * s, -math.sin(a), math.cos(a))), 0.17, 0.03, GEM, f'hand.{x}', bend=-q, bendk=1.1, sides=5, rings=5)

bits, hair = bits.build(), hair.build()
parts = [body] + legs + [head, hair, bits] + skirts
print('TRIS', {o.name: K.tris(o) for o in parts}, sum(K.tris(o) for o in parts))

# ---- Paint ----
P0 = dict(skin=(206, 142, 104), light=(244, 194, 152), dark=(140, 78, 58), deep=(82, 42, 36), hair=(158, 78, 30), hair_l=(226, 140, 60), hair_d=(78, 34, 16), eye=(190, 226, 250), gem=(110, 190, 255),
          pants=(92, 62, 42), pants_l=(136, 96, 64), boot=(72, 48, 34), leather=(104, 64, 36), leather_l=(168, 112, 64), fur=(196, 170, 130), fur_l=(244, 230, 200), fur_d=(112, 84, 58),
          metal=(196, 202, 208), metal_d=(78, 84, 94), trim=(210, 150, 62), trim_d=(100, 58, 24), wood=(112, 74, 44), shield=(150, 92, 48), shield2=(52, 78, 108), robe=(150, 112, 70), robe_l=(206, 168, 114), robe_d=(84, 56, 34), bone=(232, 218, 180), bone_d=(120, 98, 72))
P0.update({'vrykulmaiden': dict(skin=(222, 160, 122), light=(250, 208, 170), dark=(166, 98, 72), hair=(196, 140, 62), hair_l=(246, 204, 116), hair_d=(112, 68, 30), leather=(110, 64, 38), leather_l=(182, 116, 66), pants=(96, 60, 40), pants_l=(146, 98, 62), shield2=(142, 44, 34)),
           'vrykulseer': dict(hair=(176, 170, 164), hair_l=(236, 234, 226), hair_d=(98, 92, 94)),
           'vargul': dict(skin=(132, 104, 128), light=(186, 158, 178), dark=(82, 56, 82), deep=(50, 26, 52), hair=(92, 92, 104), hair_l=(150, 150, 160), hair_d=(44, 42, 54), eye=(255, 190, 80), gem=(255, 138, 30), leather=(70, 58, 54), leather_l=(122, 104, 94), pants=(66, 72, 66), pants_l=(104, 110, 96), boot=(56, 48, 48), fur=(140, 134, 134), fur_l=(196, 190, 188), fur_d=(74, 68, 74), metal=(150, 160, 170), metal_d=(62, 56, 60)),
           'kvaldir': dict(skin=(142, 176, 148), light=(204, 226, 192), dark=(84, 118, 104), deep=(44, 66, 64), hair=(62, 92, 44), hair_l=(128, 158, 74), hair_d=(28, 48, 30), eye=(224, 255, 226), leather=(84, 78, 58), leather_l=(140, 134, 100), pants=(74, 84, 70), pants_l=(118, 130, 104), boot=(58, 62, 52), metal=(148, 172, 160), metal_d=(66, 84, 76), trim=(206, 204, 176), trim_d=(110, 116, 96), wood=(88, 80, 62))}.get('vrykulmaiden' if QUEEN else FORM, {}))
if QUEEN: P0.update(hair=(150, 30, 22), hair_l=(214, 66, 44), hair_d=(76, 12, 12), leather=(96, 50, 34), leather_l=(164, 96, 62), robe=(84, 44, 52), robe_l=(128, 76, 84), robe_d=(44, 22, 30), gem=(96, 190, 160))
C = {k: rgb(*v) for k, v in P0.items()}
FZ = {s: around(f'lowerleg.{side(s)}', 0.12, wtree)[0].z for s in (1,)}[1]

def paint(P):
    pid, g, pos, nrm, ao = P['pid'], P['grad'][..., None], P['pos'], P['nrm'], P['ao'][..., None]
    x, y, z = pos[..., 0:1], pos[..., 1:2], pos[..., 2:3]; ax = np.abs(x); up = nrm[..., 2:3]
    n1, n2 = fbm(pos, 3.0, 3, 3)[..., None], fbm(pos, 9.0, 3, 4)[..., None]
    occ = 0.45 + 0.55 * ss(0.15, 0.9, ao); line = lambda d, w: np.exp(-(d / w) ** 2)
    cavity = lambda c, d: mix(d, c, ss(0.1, 0.8, ao)) * (0.88 + 0.2 * np.clip(up, -0.4, 1))
    skin = mix(C['skin'], C['light'], np.clip(up, 0, 1) * 0.45 + (n1 - 0.5) * 0.4); skin = mix(skin, C['dark'], np.clip(-up, 0, 1) * 0.4 + ss(0.6, 0.85, n2) * 0.15)
    zz = z - CH.z; fr = ss(0.04, -0.04, y - CH.y) * (pid == BODY)[..., None]
    if not MAIDEN:       # the muscles, painted
        pec = line(zz + 0.03 - 0.9 * np.clip(ax - 0.13, 0, 1) ** 1.6 - 0.05 * np.clip(0.06 - ax, 0, 1), 0.02) * ss(0.33, 0.27, ax)
        mid_ = line(x, 0.013) * ss(0.24, 0.16, zz); rows = sum(line(zz - k, 0.013) for k in (-0.13, -0.225, -0.32)) * ss(0.13, 0.1, ax); edge = line(ax - 0.135, 0.015) * ss(-0.05, -0.09, zz)
        skin = mix(skin, C['dark'], np.clip(np.maximum.reduce([pec, mid_, rows, edge]) * fr, 0, 1) * 0.6); skin = mix(skin, C['light'], fr * line(zz - 0.075, 0.06) * line(ax - 0.17, 0.1) * 0.4)
    skin = mix(skin, C['deep'], (1 - ss(0.2, 0.7, ao)) * 0.5)
    if VARGUL or KVALDIR: skin = mix(skin, C['dark'], ss(0.52, 0.62, n1) * 0.55); skin = mix(skin, C['deep'], ss(0.66, 0.74, n2) * 0.45)
    if WARRIOR or SEER:  # blue war paint in broken bands on the arms
        t = ss(0.35, 0.8, np.sin(ax * 46 + 3.2 * np.sin(np.arctan2(z - bh('upperarm.l').z, y) * 3))) * ss(0.4, 0.44, ax) * ss(0.6, 0.56, ax)
        if SEER: t = t * (x < 0)
        skin = mix(skin, rgb(44, 78, 112) if WARRIOR else rgb(40, 110, 150), t * 0.7)
    lea = lambda a, b: mix(a, b, 0.3 * n1 + 0.45 * np.clip(up, 0, 1) + 0.25 * ss(0.55, 0.75, n2)); leather = cavity(lea(C['leather'], C['leather_l']), C['leather'] * 0.4)
    stud = lambda u, v: ss(0.012, 0.008, np.hypot(u - np.round(u / 0.07) * 0.07, v - np.round(v / 0.07) * 0.07))
    pants = cavity(lea(C['pants'], C['pants_l']), C['pants'] * 0.4); boots = cavity(lea(C['boot'], C['leather_l'] * 0.8), C['boot'] * 0.45)
    base = skin
    if MAIDEN:           # her leathers: a cuirass, moulded and edged; arms bare
        neck = CH.z + 0.185 - 0.35 * np.clip(0.11 - ax, 0, 1); cui = (ax < 0.215) & (z < neck)
        cu = mix(leather, C['trim'], ss(0.014, 0.008, np.abs(z - neck + 0.008))); cu = mix(cu, C['leather'] * 0.35, line(x, 0.007) * ss(0.12, 0.08, zz) * 0.9)
        cu = mix(cu, C['leather'] * 0.4, line(zz + 0.03 - 0.4 * np.clip(ax - 0.09, 0, 1), 0.012) * 0.7 * fr); lace = line(np.mod(zz, 0.05) - 0.025, 0.006) * ss(0.035, 0.028, ax) * fr * (zz < 0.05) * (not QUEEN); cu = mix(cu, C['fur_l'], lace * 0.8)
        base = np.where(cui, cu, skin)
        base = np.where(z < (WZ + 0.02 if QUEEN else SP.z - 0.02), leather, np.where((z < CH.z + 0.0) & QUEEN, skin, base))
    elif not SEER: base = np.where((z < WZ + 0.02) & (pid[..., None] == BODY), pants, skin)
    else:                # the robe's body, left shoulder to right hip
        cut = CH.z + 0.13 + 0.55 * x; rb = mix(C['robe'], C['robe_l'], 0.5 * n1 + 0.4 * np.clip(up, 0, 1)); base = np.where((z < cut) & (ax < 0.36), cavity(rb, C['robe_d']), skin)
    base = base * occ
    legc = np.where(z < FZ, boots, pants); 
    if not MAIDEN and not SEER: knee = line(z - bh('lowerleg.l').z, 0.07) * ss(0.0, -0.05, y - bh('lowerleg.l').y); legc = mix(legc, C['leather_l'], knee * 0.5)
    if MAIDEN: legc = np.where((z > FZ) & (z < HP.z - 0.06), skin, legc)
    legc = legc * occ
    hz = (z - HC.z) / hs; hx = ax / hs; hy = (y - HC.y) / hs; face = ss(-0.02, -0.1, hy)
    head_c = mix(skin, C['light'], ss(0.2, 0.9, -nrm[..., 1:2]) * 0.18); head_c = mix(head_c, C['dark'], ss(0.03, 0.01, np.hypot(hx, (hz + 0.075))) * 0.25 * (0 if MAIDEN else 1))
    head_c = mix(head_c, C['deep'], np.exp(-(((hx - 0.072) / 0.05) ** 2 + ((hz + 0.01) / 0.026) ** 2)) * face * (0.8 if not MAIDEN else 0.6))
    brow = line(hz - 0.05 - (0.22 if not MAIDEN else 0.1) * (hx - 0.05), 0.012 if not MAIDEN else 0.008) * ss(0.012, 0.03, hx) * ss(0.14, 0.115, hx) * face; head_c = mix(head_c, C['hair_d'], brow * 0.95)
    if MAIDEN:
        head_c = mix(head_c, rgb(178, 74, 62), np.exp(-((hx / 0.045) ** 2 + ((hz + 0.115) / 0.016) ** 2)) * face * 0.85); head_c = mix(head_c, rgb(150, 38, 30), line(hx - 0.075, 0.014) * ss(-0.03, -0.045, hz) * ss(-0.12, -0.1, hz) * face * 0.75)     # lips, a red stripe down each cheek
    strand = 0.5 + 0.5 * np.sin(fbm(pos * np.array([1, 1, 0.12], np.float32), 16.0, 2, 9)[..., None] * 34)
    hairc = mix(C['hair_d'], C['hair'], ss(0.1, 0.7, ao) * 0.7 + 0.3 * strand); hairc = mix(hairc, C['hair_l'], strand * ss(0.1, 0.9, 1 - np.abs(g - 0.45)) * 0.5 * ss(0.3, 0.8, ao))
    if KVALDIR: hairc = mix(hairc, C['trim'], ss(0.7, 0.78, n2) * 0.6)
    line_ = 0.135 - 0.9 * np.clip(hx - 0.1, 0, 1); hairy = (hz > np.where(hy < 0.0, line_ - 0.3 * np.clip(hy + 0.12, 0, 1), -0.13 - 0.3 * hy)) & (hy > -0.17) & ~((hy < 0.05) & (hx > 0.165) & (hz < 0.04))
    capc = mix(C['hair_d'], C['hair'], 0.35 + 0.6 * (0.5 + 0.5 * np.sin(hx * 160 + 5 * n1))) * (0.9 + 0.25 * np.clip(up, 0, 1)); head_c = np.where(hairy & (not KVALDIR or hz < 0.02), capc, head_c) * occ
    metal = mix(C['metal_d'], C['metal'], g * 0.65 + ss(-0.4, 0.8, up) * 0.35) * (0.85 + 0.3 * n1) * occ
    if VARGUL or KVALDIR: metal = mix(metal, rgb(120, 66, 38) if VARGUL else rgb(66, 120, 100), ss(0.55, 0.7, n2) * 0.5)
    rune = 0.5 + 0.5 * np.sign(np.sin(x * 90) * np.sin(z * 62 + 1.5 * np.sign(np.sin(x * 45)))); trim = cavity(mix(C['trim_d'], C['trim'], 0.55 + 0.45 * ss(-0.3, 0.8, up)), C['trim_d'] * 0.5)
    if SEER: trim = mix(trim, C['trim_d'] * 0.7, rune * 0.6)
    if KVALDIR: trim = mix(C['trim_d'], C['trim'], g) * occ
    furs = 0.5 + 0.5 * np.sin(fbm(pos * np.array([1, 1, 0.3], np.float32), 22.0, 2, 12)[..., None] * 26); fur = mix(C['fur_d'], C['fur'], ss(0.0, 0.5, ao) * 0.7 + 0.3 * furs); fur = mix(fur, C['fur_l'], ss(0.45, 1.0, g) * (0.15 + 0.45 * furs))
    Mi = M['l'].inverted(); sx = Mi[0][0] * x + Mi[0][1] * y + Mi[0][2] * z + Mi[0][3]; sy = Mi[1][0] * x + Mi[1][1] * y + Mi[1][2] * z + Mi[1][3]
    plank = np.abs(np.mod(sx + 0.05, 0.1) - 0.05); grain = 0.5 + 0.5 * np.sin(fbm(np.concatenate([sx * 5, sy * 0.7, sx * 0], -1) + 2, 6.0, 2, 5)[..., None] * 30)
    quarter = (np.sin(2 * np.arctan2(sy, sx)) > 0); sh = np.where(quarter, C['shield'], C['shield2']) * (0.8 + 0.35 * grain); sh = mix(sh, C['shield'] * 0.3, ss(0.047, 0.05, plank) * 0.8); sh = mix(sh, C['shield'] * 1.2, ss(0.66, 0.78, n2) * 0.5) * occ
    robe = mix(C['robe_d'], mix(C['robe'], C['robe_l'], 0.35 + 0.3 * n1 + 0.35 * np.sin(np.arctan2(x, -y) * 7 + 1.3)), ss(0.05, 0.75, ao)); hem = z < 0.12; robe = np.where(hem, mix(C['trim_d'], C['trim'], 0.35 + 0.65 * (1 - (0.5 + 0.5 * np.sign(np.sin(np.arctan2(x, -y) * 26) * np.sin(z * 110))))), robe)
    robe = mix(robe, C['robe_d'] * 0.6, ss(0.008, 0.004, np.abs(z - 0.125)))
    bone = mix(C['bone_d'], C['bone'], ss(0.0, 0.6, g)) * occ
    wood = mix(C['wood'] * 0.6, C['wood'] * 1.3, 0.5 + 0.5 * np.sin(n2 * 40)) * occ
    col = base
    for k, c in ((LEGS, legc), (HEAD, head_c), (HAIR, hairc), (LEATHER, leather), (WOOD, wood), (METAL, metal), (FUR, fur), (SHIELD, sh), (ROBE, robe), (BONE, bone), (TRIM, trim),
                 (GEM, mix(C['gem'], np.minimum(C['gem'] * 1.6, 1), g * 0.5 + 0.3 * n1)), (EYE, C['eye'] * np.ones_like(base))):
        col = np.where((pid == k)[..., None], c, col)
    return col

K.save_tex(paint(K.bake(parts)), f'{OUT}/{FORM}_texture.png')
K.materials(FORM, parts, f'{OUT}/{FORM}_texture.png', {'': ([i for i in range(1, 16) if i not in (EYE, GEM)], 0, None), '_glow': ([EYE, GEM], 0.6, None)})
K.strip_attrs(parts)
K.export([K.join(parts, FORM.capitalize())], FORM)
