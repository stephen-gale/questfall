# The horse and the ram you ride, in the broad Vanilla WoW style: new smooth bodies grown round the bones of Quaternius's
# Ultimate Animated Animals horse (as zhevra.py), every clip kept. Their coats are palettes on one
# atlas layout, so a colour is one small picture. Saddles, bridles and armour are laid over them by mounts.py.
#   horse  the heavy draught horse of the old world's human riders: a thick arched neck, a long mane fallen to one side,
#          a white blaze, great white feathers over its hooves
#   ram    the dwarves' (rebuilt 2026-12-25 beside large pictures of WoW's): high in the shoulder on long legs, a mane lying
#          close from the crest to the knee, feathers flaring over its hooves, ridged horns bigger than its head coiled right round
#
#   python scripts/blender/mountbodies.py <Horse.gltf> <out dir> horse|ram
# writes <out>/<form>_body.blend and <out>/mount-<form>-<coat>.png for every coat.
import bpy, math, sys, os, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from elemkit import rgb, mix, ss, fbm, blob
from mountkit import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]
R = random.Random(5)
rig = K.adopt(SRC, OUT, f'{FORM}_Rig', 'AnimalArmature')
FUR, HAIR, HOOF, HORN, EYE, SHINE, EAR, NOSE, FEATHER, WOOL = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
B = lambda n: K.seg(n)
rot_along = lambda d: Y.rotation_difference(d.normalized())
def tube(mb, a, b, ra, rb, n=6, sx=1.0):
    a, b = V(a), V(b); n = max(n, math.ceil((b - a).length / (min(ra, rb) * 0.55)) + 1)
    for i in range(n): t = i / (n - 1); blob(mb, a.lerp(b, t), ra + (rb - ra) * t, sx, 1, 1)
if FORM == 'ram':   # (the horse's neck shortened and let down: its clips turn each bone from wherever it rests)
    bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT'); E = rig.data.edit_bones; J = [V(p) for p in ((0, -1.42, 3.0), (0, -1.66, 3.2), (0, -1.92, 3.4), (0, -2.2, 3.6))]
    by = J[3] - E['Head'].head; ears = [b for b in E if b.name.startswith('Ear')]
    for b in ears: b.use_connect = False
    for i, n in enumerate(('Neck1', 'Neck2', 'Neck3')): E[n].use_connect = False; E[n].head, E[n].tail = J[i], J[i + 1]
    E['Head'].use_connect = False; E['Head'].head = J[3]; E['Head'].tail = J[3] + V((0, -0.11, -0.19))
    for b in ears: b.head += by; b.tail += by
    bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update(); settle(('Neck1', 'Neck2', 'Neck3', 'Head'))
mb, mbo = K.family(f'{FORM}_body', 0.035)
hair, bits, low = Part(f'{FORM}_hair'), Part(f'{FORM}_bits'), Part(f'{FORM}_low')
H = B('Head')[0]

if FORM == 'horse':
    HF = V((0, -0.72, -0.69)).normalized(); UP = HF.cross(X).normalized(); UP = UP if UP.z > 0 else -UP; HS = 1.24
    hp = lambda f, x, u: H + (HF * f + X * x + UP * u) * HS
    HQ = rot_along(HF); RATIO = 0.045
    # Heavier all through than the zhevra: a draught horse's deep barrel, broad chest and rump.
    blob(mb, V((0, 1.12, 2.92)), 0.68, 1.05, 1.0, 0.92); blob(mb, V((0, 0.5, 2.74)), 0.68, 1.05, 1.15, 0.95); blob(mb, V((0, -0.2, 2.68)), 0.72, 1.02, 1.1, 1.0)
    blob(mb, V((0, -0.95, 2.72)), 0.74, 0.98, 0.95, 1.05); blob(mb, V((0, -1.1, 3.18)), 0.36, 0.9, 1.5, 0.8); blob(mb, V((0, -1.6, 2.5)), 0.47, 1.1, 0.9, 1.05)
    NECK = [V((0, -1.3, 2.92)), V((0, -1.62, 3.42)), V((0, -1.95, 3.86)), V((0, -2.36, 4.1))]   # (arched: it rises steeply and bends over to the head)
    for a, b, ra, rb in zip(NECK, NECK[1:], (0.62, 0.52, 0.42), (0.52, 0.42, 0.33)): tube(mb, a, b, ra, rb, 4, 0.72)
    blob(mb, V((0, -1.5, 3.75)), 0.34, 0.6, 1.0, 1.1); blob(mb, V((0, -1.88, 4.14)), 0.28, 0.6, 1.2, 0.95)
    for s in (1, -1):
        blob(mb, V((0.36 * s, -1.18, 2.52)), 0.5, 0.74, 1.0, 1.35); tube(mb, (0.42 * s, -1.33, 2.1), (0.42 * s, -1.4, 1.3), 0.28, 0.18); blob(mb, V((0.42 * s, -1.42, 1.2)), 0.19)
        tube(mb, (0.42 * s, -1.4, 1.12), (0.42 * s, -1.34, 0.42), 0.155, 0.16); tube(mb, (0.42 * s, -1.36, 0.32), (0.42 * s, -1.44, 0.14), 0.19, 0.2, 3)
        blob(mb, V((0.38 * s, 1.1, 2.6)), 0.6, 0.76, 1.1, 1.25); tube(mb, (0.42 * s, 1.08, 2.1), (0.42 * s, 1.8, 1.45), 0.36, 0.19); blob(mb, V((0.42 * s, 1.84, 1.38)), 0.185, 1, 1.15, 1.1)
        tube(mb, (0.42 * s, 1.83, 1.3), (0.42 * s, 1.8, 0.42), 0.155, 0.16); tube(mb, (0.42 * s, 1.78, 0.32), (0.42 * s, 1.7, 0.14), 0.19, 0.2, 3)
        blob(mb, hp(0.24, 0.1 * s, -0.15), 0.25 * HS, 0.72, 1.1, 1.0, HQ)
    blob(mb, hp(0.02, 0, 0), 0.29 * HS, 0.88, 1.15, 0.95, HQ); blob(mb, hp(0.3, 0, 0.05), 0.24 * HS, 0.92, 1.4, 0.9, HQ); blob(mb, hp(0.68, 0, -0.02), 0.185 * HS, 0.9, 2.0, 0.95, HQ)
    blob(mb, hp(1.02, 0, -0.06), 0.19 * HS, 1.0, 1.05, 0.95, HQ); blob(mb, hp(0.62, 0, -0.19), 0.135 * HS, 0.9, 2.4, 0.8, HQ); blob(mb, hp(0.96, 0, -0.2), 0.12 * HS)
    FEET = [((0.42 * s, y, 0), f'{b}.{"L" if s > 0 else "R"}', l) for y, b, l in ((-1.47, 'FF', 'FrontLowerLeg'), (1.67, 'FFB', 'BackLowerLeg')) for s in (1, -1)]
    HR = (0.2, 0.225, 0.27)
else:
    HF = V((0, -0.5, -0.87)).normalized(); UP = HF.cross(X).normalized(); UP = UP if UP.z > 0 else -UP; HS = 1.12
    hp = lambda f, x, u: H + (HF * f + X * x + UP * u) * HS
    HQ = rot_along(HF); RATIO = 0.04
    # High at the shoulder and falling away to the rump, clear of the ground on straight legs; the neck carried low and
    # thick with mane, so the head hangs before the breast; each shin widening into its feathers.
    blob(mb, V((0, 1.2, 2.82)), 0.66, 1.0, 0.95, 0.92); blob(mb, V((0, 0.55, 2.78)), 0.66, 1.05, 1.15, 0.95); blob(mb, V((0, -0.15, 2.8)), 0.74, 1.02, 1.1, 1.02)
    blob(mb, V((0, -0.8, 2.9)), 0.84, 1.0, 0.95, 1.08); blob(mb, V((0, -1.25, 3.0)), 0.86, 1.0, 0.85, 1.12); blob(mb, V((0, -1.0, 3.62)), 0.5, 0.95, 1.35, 0.95); blob(mb, V((0, -1.5, 2.55)), 0.6, 1.1, 0.9, 1.1)
    tube(mb, (0, -1.35, 3.35), (0, -2.1, 3.52), 0.68, 0.42, 6, 0.9); blob(mb, V((0, -1.6, 3.82)), 0.4, 0.8, 1.4, 0.8)
    for s in (1, -1):
        blob(mb, V((0.4 * s, -1.22, 2.45)), 0.52, 0.78, 1.0, 1.35); tube(mb, (0.44 * s, -1.33, 2.0), (0.43 * s, -1.4, 1.35), 0.32, 0.2); tube(mb, (0.42 * s, -1.4, 1.3), (0.42 * s, -1.42, 0.35), 0.19, 0.27)
        blob(mb, V((0.38 * s, 1.12, 2.55)), 0.58, 0.76, 1.1, 1.25); tube(mb, (0.42 * s, 1.1, 2.05), (0.42 * s, 1.8, 1.45), 0.35, 0.19); blob(mb, V((0.42 * s, 1.84, 1.38)), 0.19, 1, 1.15, 1.1)
        tube(mb, (0.42 * s, 1.83, 1.25), (0.42 * s, 1.72, 0.35), 0.18, 0.27); blob(mb, hp(0.22, 0.12 * s, -0.08), 0.24 * HS, 0.72, 1.15, 1.0, HQ)
    blob(mb, hp(0.02, 0, 0.0), 0.32 * HS, 0.92, 1.1, 1.0, HQ); blob(mb, hp(0.34, 0, 0.06), 0.24 * HS, 0.92, 1.5, 0.95, HQ); blob(mb, hp(0.7, 0, 0.04), 0.175 * HS, 0.9, 1.9, 1.0, HQ)
    blob(mb, hp(0.98, 0, -0.03), 0.165 * HS, 0.95, 1.0, 1.0, HQ); blob(mb, hp(0.66, 0, -0.13), 0.125 * HS, 0.9, 2.2, 0.85, HQ)
    FEET = [((0.42 * s, y, 0), f'{b}.{"L" if s > 0 else "R"}', l) for y, b, l in ((-1.47, 'FF', 'FrontLowerLeg'), (1.67, 'FFB', 'BackLowerLeg')) for s in (1, -1)]
    HR = (0.24, 0.31, 0.39)
bpy.context.view_layer.update()
body = K.to_mesh(mbo, f'{FORM}_body', 0.032, RATIO, 3)
print('BODY', K.tris(body), 'low', min(v.co.z for v in body.data.vertices))
NODEF = [b for b in rig.data.bones if b.name.startswith(('PoleTarget', 'IK'))]
for b in NODEF: b.use_deform = False
bpy.ops.object.select_all(action='DESELECT'); body.select_set(True); rig.select_set(True); bpy.context.view_layer.objects.active = rig
bpy.ops.object.parent_set(type='ARMATURE_AUTO')
for b in NODEF: b.use_deform = True
if not body.vertex_groups: raise SystemExit('bone heat failed')
bpy.context.view_layer.objects.active = body
bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL', limit=4); bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
body.modifiers.clear(); body.parent = None
skin = Skin([body]); HW = [('Head', 1.0)]
BONES = {b.name for b in rig.data.bones}

def feathers(z0, ln, r, n, spread, pid):
    """Long hair falling over the hooves, all round."""
    for (x, y, _), foot, leg in FEET:
        side = foot[-1]
        for k in range(n):
            a = TAU * (k + 0.5 * R.random()) / n; d = V((math.cos(a), math.sin(a), 0)); h = skin.cast(V((x, y, z0)) + V((0, 0.05, 0)) + d * 0.6, -d, 0.8)
            p = h[0] if h else V((x, y, z0)) + d * 0.17
            lock(low, p - d * 0.07, -Z + d * 0.14, ln * R.uniform(0.85, 1.1), r, d * spread, pid, [(f'{leg}.{side}', 0.6), (foot, 0.4)] if foot in BONES else [(f'{leg}.{side}', 1.0)], nref=d)
def tail(radii, n, pid, xs):
    TB = [f'Tail{i}' for i in range(1, 8)]; tp = [B(b)[0] for b in TB] + [B('Tail7')[1]]
    for x, rr in xs:
        pts = [tp[i] + X * x * min(1, i / 2) + Y * (0 if x == 0 else 0.05) for i in range(n + 1)]
        path(hair, pts, [r * rr for r in radii[:n]] + [0.0], Y, pid, [[(TB[max(0, i - 1)], 0.5), (TB[min(i, 6)], 0.5)] if i else [(TB[0], 1.0)] for i in range(n + 1)], flat=0.8, sides=8)
EYES = []
def face(ex, ef, eu, er, nf, nx):
    for s in (1, -1):
        d = (X * s * 0.95 + HF * 0.1 + UP * 0.15).normalized(); h = skin.cast(hp(ef, ex * s, eu) + d * 0.9, -d)
        c = h[0] - h[1] * er * 0.35; EYES.append(h[0])
        ball(bits, c, er, EYE, HW, (0.7, 1.15, 0.9), rot_along(HF)); ball(bits, c + (h[1] * 0.75 + UP * 0.45 + HF * 0.3).normalized() * er * 0.78, er * 0.24, SHINE, HW, seg=6, rings=4)
        lid = [c + (HF * math.cos(a) * 1.35 + UP * (0.35 + 0.62 * math.sin(a)) + h[1] * 0.62).normalized() * er * 1.12 for a in [math.pi * k / 5 for k in range(6)]]
        path(bits, lid, [er * 0.12, er * 0.3, er * 0.34, er * 0.34, er * 0.3, er * 0.12], h[1], FUR, HW, sides=6, g0=0.4, g1=0.4)
        h = skin.cast(hp(nf, nx * s, 0.7), -UP)
        if h: ball(bits, h[0] - UP * 0.01, 0.055, NOSE, HW, (0.8, 1.4, 0.5), HQ, 8, 5)

if FORM == 'horse':
    CREST = [hp(-0.08, 0, 0.24), V((0, -2.05, 4.4)), V((0, -1.66, 4.2)), V((0, -1.32, 3.86)), V((0, -0.98, 3.48))]
    def crest(t): t *= len(CREST) - 1; i = min(int(t), len(CREST) - 2); return CREST[i].lerp(CREST[i + 1], t - i)
    for side, ln0, m in ((1, 1.05, 13), (-1, 0.62, 10)):          # the mane: long down its left, shorter down its right
        for k in range(m):
            t = k / (m - 1); p, n, w = skin.near(crest(t)); q = (crest(min(1, t + 0.03)) - crest(max(0, t - 0.03))).normalized(); out = q.cross(X); out = out if out.z > 0 else -out
            z = 0.6 + 0.4 * math.sin(math.pi * min(1, 0.1 + t)); lock(hair, p - out * 0.08 + X * 0.05 * side, out * 0.55 + X * side * 0.85 + q * R.uniform(-0.1, 0.25), ln0 * z * R.uniform(0.88, 1.12), 0.2 * z + 0.03, -Z * 0.95 + X * side * -0.1 + q * 0.12, HAIR, w, nref=X * side + out * 0.3, flat=0.42)
    for k in range(13):   # and shaggy along the crest: tufts standing up out of it, blown back
        t = k / 12; q = (crest(min(1, t + 0.03)) - crest(max(0, t - 0.03))).normalized(); out = q.cross(X); out = out if out.z > 0 else -out; p, n, w = skin.near(crest(t)); lock(hair, p - out * 0.1, out * 0.9 + q * 0.55 + X * R.uniform(-0.25, 0.25), 0.55 * R.uniform(0.8, 1.15), 0.15, q * 0.25 - Z * 0.12, HAIR, w, nref=X, flat=0.6)
    for x in (0.0, 0.09, -0.08): lock(hair, hp(-0.06, x, 0.24), HF * 0.75 + UP * 0.5 + X * x * 2, 0.55, 0.11, -UP * 0.55, HAIR, HW, nref=UP)
    tail([0.14, 0.17, 0.22, 0.27, 0.27, 0.22, 0.14], 7, HAIR, ((0.0, 1.0), (0.1, 0.72), (-0.1, 0.72)))
    feathers(1.0, 0.86, 0.13, 15, 0.14, FEATHER); feathers(0.62, 0.5, 0.12, 13, 0.16, FEATHER)
    for s in (1, -1): path(bits, curve(hp(-0.05, 0.15 * s, 0.2), X * s * 0.35 + Z * 0.95 + Y * 0.05, 0.42, V((0, 0, 0)), 6), [0.06, 0.1, 0.115, 0.1, 0.06, 0.0], HF, EAR, HW, flat=0.45, sides=8)
    face(0.1, 0.34, 0.06, 0.085, 1.12, 0.09)
else:
    tail([0.1, 0.13, 0.17, 0.18, 0.14], 5, WOOL, ((0.0, 1.0), (0.07, 0.7), (-0.07, 0.7)))
    # Its coat lies close: the mane is the body's own bulk, its strands painted; only where it ends, on the flanks, over the
    # knees, under the belly, does it hang in long pointed locks, laid flat to the skin.
    def hang(o, d, ln, r, along=-Z, out=0.06, w=None, pid=WOOL, sink=0.0):
        h = skin.cast(o, d, 4) or skin.near(o); n = h[1]; t = along - n * along.dot(n); t = t.normalized() if t.length > 0.2 else along; ln *= R.uniform(0.75, 1.25); r *= R.uniform(0.85, 1.2)
        path(hair, curve(h[0] - n * r * sink - t * r * 1.5, t + n * out, ln, -n * 0.05 + (along - t) * 0.2, 4), [r * 0.7, r, r * 0.62, 0.0], n, pid, w or h[2], 0.3, 6, 0.25, 1.0)
    def ring(c, a, f): d = V((math.sin(math.radians(a)), 0, math.cos(math.radians(a)))); return c + d * 3, -d
    for k, (y, z, ln) in enumerate(((-0.4, 3.0, 0.9), (-0.62, 3.02, 0.9), (-0.86, 3.06, 0.85), (-1.1, 3.1, 0.8), (-1.36, 3.2, 0.75), (-1.62, 3.3, 0.65))):   # the mane down its sides, hindmost first
        for a in range(10, 150, 13):
            for s in (1, -1): o, d = ring(V((0, y, z)), (a + 6 * (k % 2)) * s, 0); hang(o, d, ln * (0.7 + 0.4 * a / 150), 0.13, (-Z + Y * (0.7 - 0.6 * a / 150)).normalized(), 0.04)
    for z, ln, n in ((2.95, 0.9, 7), (2.6, 1.0, 9), (2.25, 1.0, 9), (1.95, 0.85, 8)):   # the breast's, hanging to the knee
        for i in range(n): x = (i - (n - 1) / 2) * 0.15; hang(V((x, -1.35, z)), -Y, ln, 0.13, (-Z - Y * 0.02).normalized(), 0.02)
    for s in (1, -1):
        for i in range(15): hang(V((0.4 * s, -0.75 + 0.12 * i, 1.0)), Z, 0.5 - 0.012 * i, 0.09, (-Z + X * s * 0.15 + Y * 0.15).normalized(), 0.0)          # the belly's fringe
        for y in (-1.72, -1.56, -1.4, -1.24, -1.08, -0.92): hang(V((3 * s, y, 2.05)), -X * s, 0.8, 0.12, -Z, 0.02)   # the forelegs', to the knee
    for k in range(10): t = k / 9; p = skin.cast(V((0, -0.3 - 1.7 * t, 6)), -Z); path(hair, curve(p[0] - Z * 0.1, Y * 0.95 + Z * 0.3, 0.5, -Z * 0.22, 4), [0.1, 0.16, 0.1, 0.0], X, WOOL, p[2], 0.45, 6, 0.0, 0.3)   # the crest, swept back
    for x in (0, 0.08, -0.08): lock(hair, hp(0.72, x, -0.2), -Z + Y * 0.6, 0.55, 0.085, -Y * 0.1, WOOL, HW)   # the beard
    for (x, y, _), foot, leg in FEET:   # its feathers: long and close, flaring out over the hoof
        side = foot[-1]
        for z0, ln, n, r0 in ((0.72, 0.62, 13, 0.095), (1.2, 0.95, 12, 0.1)):
            for k in range(n):
                a = TAU * (k + 0.5 * R.random()) / n; d = V((math.cos(a), math.sin(a), 0)); c = V((x, y + (0.05 if y < 0 else 0.08 + 0.05 * (z0 > 1)), z0)); h = skin.cast(c + d * 0.6, -d, 0.6); p = h[0] if h else c + d * 0.16
                path(hair, curve(p - d * 0.03, -Z + d * 0.16, ln * R.uniform(0.82, 1.1), d * 0.12, 4), [r0 * 0.7, r0, r0 * 0.7, 0.0], d, FEATHER, [(f'{leg}.{side}', 0.65), (foot, 0.35)], 0.35, 5)
    # The horns: as thick as its brow, up out of the crown, back and right round beside the cheek, then forward and out to a point.
    for s in (1, -1):
        n = 40; pts, rad = [], []
        for i in range(n):
            t = i / (n - 1); pts.append(ram_horn(H, s, t)); rad.append((0.38 * (1 - t) ** 0.6 * (0.8 + 0.2 * math.cos(t * 2)) + 0.012) * (1.05 if i % 2 else 0.95))
        rad[-1] = 0.0; path(bits, pts, rad, X, HORN, HW, sides=10)
        path(bits, curve(hp(0.16, 0.25 * s, -0.02), X * s + Y * 0.3 - Z * 0.35, 0.42, -Z * 0.2, 6), [0.05, 0.09, 0.11, 0.09, 0.055, 0.0], UP, EAR, HW, flat=0.45, sides=8)
    face(0.12, 0.4, 0.06, 0.085, 1.02, 0.07)
for (x, y, _), foot, leg in FEET:
    w = [(foot, 1.0)] if foot in BONES else [(f'{leg}.{foot[-1]}', 1.0)]; c = V((x, y, 0))
    path(bits, [c + V((0, 0.03, 0.3)), c + V((0, 0, 0.15)), c + V((0, -0.05, 0))], list(HR), Y, HOOF, w, flat=1.1, sides=12)
parts = [body, hair.build(), bits.build()] + ([low.build()] if low.verts else [])
print('TRIS', [K.tris(o) for o in parts])

# ---- Paint -----------------------------------------------------------------------------------------------------------
K.POS = 0.095; K.RES = 1024
Bk = K.bake(parts); pid, tip, pos, nrm, ao = Bk['pid'], Bk['grad'][..., None], Bk['pos'], Bk['nrm'], Bk['ao'][..., None]
x, y, z = pos[..., 0:1], pos[..., 1:2], pos[..., 2:3]; up = nrm[..., 2:3]
n1, n2 = fbm(pos, 1.1, 3, 1)[..., None], fbm(pos * np.array([3, 0.8, 3], np.float32), 3.2, 3, 2)[..., None]
Hn, hf, hu = (np.array(tuple(v), np.float32) for v in (H, HF, UP))
f = ((pos - Hn) @ hf)[..., None] / HS; u = ((pos - Hn) @ hu)[..., None] / HS
onhead = ss(H.y + 0.55, H.y + 0.1, y) * ss(-0.15, 0.05, f)
eyes = np.max([ss(0.24, 0.1, np.linalg.norm(pos - np.array(tuple(e), np.float32), axis=-1)) for e in EYES], 0)[..., None]
# body: back, coat, belly; sock: feathers and lower legs; hair: root, tip; blaze: how much of the white face; patch: pinto
COATS = {'horse': {
    'brown': dict(back=rgb(96, 46, 24), coat=rgb(150, 78, 40), belly=rgb(186, 116, 70), sock=rgb(236, 226, 212), hair=(rgb(26, 18, 18), rgb(74, 52, 44)), muzzle=rgb(66, 44, 42), blaze=0.0),
    'chestnut': dict(back=rgb(92, 36, 20), coat=rgb(138, 58, 32), belly=rgb(172, 92, 56), sock=rgb(246, 240, 230), hair=(rgb(38, 20, 16), rgb(96, 54, 38)), muzzle=rgb(120, 74, 62), blaze=1.0),
    'black': dict(back=rgb(22, 22, 30), coat=rgb(46, 46, 58), belly=rgb(66, 66, 80), sock=rgb(238, 238, 240), hair=(rgb(10, 10, 16), rgb(52, 54, 72)), muzzle=rgb(34, 32, 40), blaze=0.8),
    'palomino': dict(back=rgb(196, 130, 58), coat=rgb(230, 172, 92), belly=rgb(248, 214, 154), sock=rgb(252, 246, 232), hair=(rgb(214, 194, 160), rgb(255, 250, 236)), muzzle=rgb(150, 104, 84), blaze=0.9),
    'white': dict(back=rgb(198, 202, 212), coat=rgb(232, 234, 238), belly=rgb(248, 248, 250), sock=rgb(250, 250, 250), hair=(rgb(16, 16, 22), rgb(66, 68, 82)), muzzle=rgb(58, 54, 62), blaze=0.0, points=rgb(58, 56, 66)),
    'pinto': dict(back=rgb(116, 58, 30), coat=rgb(164, 88, 46), belly=rgb(196, 124, 78), sock=rgb(248, 242, 232), hair=(rgb(34, 22, 20), rgb(92, 62, 52)), muzzle=rgb(150, 110, 100), blaze=1.0, patch=rgb(248, 242, 232))},
  'ram': {
    'white': dict(back=rgb(208, 202, 200), coat=rgb(236, 232, 226), belly=rgb(214, 204, 192), sock=rgb(250, 248, 242), hair=(rgb(150, 142, 144), rgb(255, 253, 248)), muzzle=rgb(190, 160, 150), face=rgb(236, 228, 216), horn=(rgb(74, 60, 84), rgb(176, 158, 184)), blaze=0),
    'grey': dict(back=rgb(92, 98, 110), coat=rgb(128, 136, 148), belly=rgb(108, 114, 126), sock=rgb(222, 226, 230), hair=(rgb(78, 84, 96), rgb(214, 220, 228)), muzzle=rgb(84, 78, 84), face=rgb(88, 92, 104), horn=(rgb(96, 84, 74), rgb(220, 206, 180)), blaze=0),
    'brown': dict(back=rgb(136, 86, 46), coat=rgb(188, 132, 78), belly=rgb(140, 94, 56), sock=rgb(240, 226, 202), hair=(rgb(118, 66, 32), rgb(246, 214, 164)), muzzle=rgb(92, 62, 52), face=rgb(138, 84, 44), horn=(rgb(132, 104, 72), rgb(238, 220, 182)), blaze=0),
    'black': dict(back=rgb(26, 26, 34), coat=rgb(46, 46, 58), belly=rgb(34, 34, 44), sock=rgb(206, 208, 216), hair=(rgb(22, 22, 30), rgb(150, 154, 168)), muzzle=rgb(40, 36, 42), face=rgb(34, 34, 44), horn=(rgb(112, 100, 92), rgb(236, 228, 208)), blaze=0),
    'frost': dict(back=rgb(96, 132, 176), coat=rgb(148, 184, 216), belly=rgb(110, 144, 188), sock=rgb(238, 248, 255), hair=(rgb(92, 128, 176), rgb(232, 246, 255)), muzzle=rgb(82, 96, 130), face=rgb(112, 146, 190), horn=(rgb(120, 134, 158), rgb(232, 242, 250)), blaze=0),
    'war': dict(back=rgb(26, 26, 34), coat=rgb(46, 46, 56), belly=rgb(34, 34, 42), sock=rgb(84, 88, 100), hair=(rgb(20, 20, 28), rgb(112, 116, 132)), muzzle=rgb(40, 36, 42), face=rgb(34, 34, 44), horn=(rgb(36, 32, 38), rgb(122, 112, 122)), blaze=0),
    'dun': dict(back=rgb(150, 144, 130), coat=rgb(188, 182, 164), belly=rgb(150, 144, 130), sock=rgb(216, 210, 192), hair=(rgb(112, 106, 96), rgb(226, 220, 202)), muzzle=rgb(120, 108, 100), face=rgb(150, 146, 138), horn=(rgb(44, 40, 26), rgb(126, 118, 88)), blaze=0),
    'storm': dict(back=rgb(222, 222, 226), coat=rgb(236, 238, 242), belly=rgb(206, 210, 218), sock=rgb(248, 250, 252), hair=(rgb(176, 184, 200), rgb(252, 254, 255)), muzzle=rgb(160, 140, 140), face=rgb(226, 226, 230), horn=(rgb(40, 34, 32), rgb(128, 114, 104)), blaze=0)}}[FORM]
def paint(P):
    st = np.clip((n2 - 0.5) * 2.4, -1, 1); coat = mix(P['coat'], P['back'], ss(0.1, 0.95, up + (n1 - 0.5) * 0.5)); coat = mix(coat, P['belly'], ss(-0.1, -0.8, up)) * (1 + 0.1 * st)
    if FORM == 'ram':   # the mane's strands, dark along the crest and light at its foot, over the smooth coat behind
        strand = fbm(pos * np.array([2.2, 1.6, 0.32], np.float32), 5.0, 3, 6)[..., None]; clump = fbm(pos * np.array([1.6, 1.2, 0.4], np.float32), 2.6, 2, 7)[..., None]
        k = np.clip(ss(3.7, 2.2, z) * 0.75 + (strand - 0.5) * 1.5 + (clump - 0.5) * 0.8, 0, 1); inmane = ss(-0.38, -0.55, y + (strand - 0.5) * 0.5) * (1 - onhead)
        coat = mix(coat * (1 + 0.2 * (strand - 0.5)), mix(mix(P['back'], P['hair'][0], 0.5), P['hair'][1], k), inmane)
    if 'patch' in P: coat = mix(coat, P['patch'] * (1 + 0.05 * st), ss(0.5, 0.53, fbm(pos + 3.1, 0.62, 2, 9)[..., None] + 0.02 * st))
    if 'points' in P: coat = mix(coat, P['points'] * (1 + 0.08 * st), ss(2.3, 1.5, z + (n2 - 0.5) * 0.4) * (1 - onhead))  # (dark legs down to the white feathers)
    if 'face' in P: coat = mix(coat, P['face'] * (1 + 0.1 * st), onhead * ss(0.05, 0.2, f))
    coat = mix(coat, P['sock'] * (1 + 0.05 * st), ss(1.15, 0.95, z + (n2 - 0.5) * 0.5) * (1 - onhead))
    bw = 0.055 + 0.05 * ss(0.5, 0.2, f); coat = mix(coat, rgb(252, 248, 242), P['blaze'] * onhead * ss(bw + 0.03, bw, np.abs(x) / HS + 0.012 * st) * ss(0.0, 0.08, u) * ss(0.02, 0.1, f))
    coat = mix(coat, P['muzzle'] * (1 + 0.1 * st), onhead * ss(0.84, 1.02, f + 0.05 * st)); coat = mix(coat, P['back'] * 0.55, eyes * 0.75)
    ho, hi = P['horn'] if 'horn' in P else (rgb(0, 0, 0),) * 2; ring = 0.5 + 0.5 * np.sin(tip * 29 * np.pi)
    h0, h1 = P['hair']; hairc = mix(h0, h1, np.clip(tip * 0.8 + st * 0.3 + up * 0.18, 0, 1)); wool = mix(mix(P['back'], h0, 0.5), h1, np.clip(tip * 0.35 + st * 0.45 + ss(3.7, 2.2, z) * 0.6, 0, 1))
    fe = mix(mix(P['sock'], P['coat'], 0.45), P['sock'], np.clip(tip * 1.8 + st * 0.3, 0, 1)); hoof = mix(rgb(44, 36, 34), rgb(112, 96, 86), np.clip(0.4 + st * 0.4 + (1 - tip) * 0.3, 0, 1))
    col = coat
    for k, c in ((HAIR, hairc), (WOOL, wool), (FEATHER, fe), (HOOF, hoof), (HORN, mix(hi, ho, np.clip(ring * 0.75 - tip * 0.1, 0, 1)) * (1 + 0.12 * st)), (EYE, rgb(30, 16, 12)), (SHINE, rgb(255, 255, 250)), (NOSE, rgb(24, 16, 18)),
                 (EAR, mix(P.get('face', P['coat']), rgb(206, 156, 138), ss(0.35, 0.8, -nrm[..., 1:2]) * ss(1, 0.5, tip)))): col = np.where((pid == k)[..., None], c * np.ones_like(col), col)
    return np.clip(col * (0.52 + 0.48 * np.clip(ao, 0, 1)) * (0.94 + 0.1 * up), 0, 1)
for k, P in COATS.items(): K.save_tex(paint(P), f'{OUT}/mount-{FORM}-{k}.png', 512)
K.materials(f'mount_{FORM}', parts, f'{OUT}/mount-{FORM}-{list(COATS)[0]}.png', {'': (list(range(16)), 0, None)}); K.strip_attrs(parts); fell(parts[1], skin)
if FORM == 'horse': mane = parts.pop(1); mane.name = 'horse_fur_mane'   # (kept apart, so that armour's laid on the neck under it)
o = K.join(parts if FORM != 'ram' else parts[:2], f'{FORM}_coat'); objs = [o] + ([mane] if FORM == 'horse' else [])
if FORM == 'ram': parts[2].name = 'ram_fur_bits'; objs.append(parts[2])   # (its horns and face kept apart, so that no strap or plate is laid over them: mounts.py)
rig['head'] = [*H, *HF, *UP, HS]
rig.data.pose_position = 'POSE'; [K.bind(q) for q in objs]
bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/{FORM}_body.blend')
bpy.ops.object.select_all(action='DESELECT'); [q.select_set(True) for q in objs + [rig]]
bpy.ops.export_scene.gltf(filepath=f'{OUT}/{FORM}_body.glb', export_format='GLB', use_selection=True, export_animation_mode='ACTIONS')
