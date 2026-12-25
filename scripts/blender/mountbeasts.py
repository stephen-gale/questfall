# The great cat and the wolf you ride (rebuilt 2026-12-25 beside large pictures of WoW's: until then they were the mobs'
# own tiger and Timber Wolf), new smooth bodies grown round the bones of Quaternius's Wolf, every clip kept:
#   sabre  the night elves': slung low and long, its shoulder blades the highest of it, a head a third as long as its body
#          carried at the height of its elbows, jaws apart round two fangs as long as its muzzle, great paws, a long tail
#          held out behind
#   wolf   the orcs': all forequarters, a mane as deep as its chest swept back in locks, a big square-jawed head carried
#          low with the teeth bared, thin legs on broad clawed paws, a great brush of a tail
#
#   python scripts/blender/mountbeasts.py <Wolf.gltf> <out dir> sabre|wolf
# writes <out>/<form>_body.blend (for mounts.py) and <out>/mount-<form>[-<coat>].png for every coat.
import bpy, math, sys, os, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from elemkit import rgb, mix, ss, fbm, blob
from mountkit import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]; CAT = FORM == 'sabre'
R = random.Random(11)
rig = K.adopt(SRC, OUT, f'{FORM}_Rig', 'AnimalArmature')
FUR, HAIR, CLAW, FANG, EYE, SHINE, EAR, NOSE, GUM, TUFT, PUPIL = range(1, 12)
rad = math.radians
# ---- The rig, drawn out to its shape: legs set wider and further apart, the neck let down (each clip turns the bones from
# wherever they rest) ----
BACK_, FORE, WIDE = (0.36, -0.12, 0.12) if CAT else (0.1, -0.06, 0.05)
JOINTS = ((-1.2, 1.64), (-1.4, 1.62), (-1.6, 1.6), (-1.84, 1.58)) if CAT else ((-1.2, 1.82), (-1.42, 1.86), (-1.62, 1.9), (-1.86, 1.94))
HF = V((0, -0.97, -0.24)).normalized() if CAT else V((0, -0.94, -0.34)).normalized()
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT'); E = rig.data.edit_bones
for b in E: b.use_connect = False
H = V((0, *JOINTS[3])); by = H - E['Head'].head
for b in E:
    n = b.name; d = V((0, 0, 0))
    if n.startswith(('BackShoulder', 'BackLeg', 'BackUpper', 'BackLower', 'IKBack', 'FFB')): d = V((WIDE * (1 if n.endswith('L') else -1), BACK_, 0))
    elif n.startswith(('Front', 'IKFront', 'FF.')): d = V((WIDE * (1 if n.endswith('L') else -1), FORE, 0))
    elif n.startswith('Tail') or n == 'Back': d = V((0, BACK_, 0))
    elif n.startswith('Ear'): d = by
    if d.length: b.head += d; b.tail += d
for n, a, b in (('Torso', 'Back', 'Torso2'),): E[n].head = E[a].head.lerp(E[b].head, 0.45); E[n].tail = E[b].head
for i, n in enumerate(('Neck1', 'Neck2', 'Neck3')): E[n].head, E[n].tail = V((0, *JOINTS[i])), V((0, *JOINTS[i + 1]))
E['Head'].head = H; E['Head'].tail = H + HF * 0.33
bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update(); settle(('Neck1', 'Neck2', 'Neck3', 'Head'))
UP = HF.cross(X).normalized(); UP = UP if UP.z > 0 else -UP; HS = 1.26 if CAT else 1.14
hp = lambda f, x, u: H + (HF * f + X * x + UP * u) * HS
HQ = Y.rotation_difference(HF); HW = [('Head', 1.0)]
def tube(mb, a, b, ra, rb, n=6, sx=1.0):
    a, b = V(a), V(b); n = max(n, math.ceil((b - a).length / (min(ra, rb) * 0.5)) + 1)
    for i in range(n): t = i / (n - 1); blob(mb, a.lerp(b, t), ra + (rb - ra) * t, sx, 1, 1)
mb, mbo = K.family(f'{FORM}_body', 0.03)
hair, bits = Part(f'{FORM}_hair'), Part(f'{FORM}_fur_bits')
if CAT:
    LX, FY, BY = 0.45, -1.42, 1.1
    blob(mb, V((0, 1.12, 1.5)), 0.5, 0.95, 1.05, 0.95); blob(mb, V((0, 0.6, 1.42)), 0.48, 1.0, 1.25, 0.95); blob(mb, V((0, 0.05, 1.3)), 0.5, 1.02, 1.2, 0.98)
    blob(mb, V((0, -0.5, 1.38)), 0.58, 1.02, 1.1, 1.02); blob(mb, V((0, -0.98, 1.38)), 0.55, 1.02, 0.95, 1.02); tube(mb, (0, -1.0, 1.55), (0, -1.75, 1.54), 0.54, 0.44, 5, 0.95)
    for s in (1, -1):
        blob(mb, V((0.25 * s, -0.74, 1.96)), 0.33, 0.62, 1.35, 1.0); blob(mb, V((0.46 * s, -0.95, 1.32)), 0.44, 0.72, 1.0, 1.4)   # (the blades, over a heavy shoulder)
        tube(mb, (0.47 * s, -0.98, 0.98), (LX * s, -1.02, 0.5), 0.27, 0.19); tube(mb, (LX * s, -1.02, 0.48), (LX * s, -1.16, 0.22), 0.19, 0.2)
        blob(mb, V((LX * s, FY + 0.04, 0.17)), 0.3, 1.02, 1.15, 0.6); [blob(mb, V((LX * s + q, FY - 0.2 + abs(q) * 0.35, 0.13)), 0.14, 0.9, 1.35, 0.95) for q in (-0.215, -0.072, 0.072, 0.215)]
        blob(mb, V((0.4 * s, 1.02, 1.32)), 0.44, 0.72, 1.15, 1.2); tube(mb, (0.44 * s, 0.98, 0.98), (0.45 * s, 1.52, 0.78), 0.29, 0.165); tube(mb, (0.45 * s, 1.55, 0.74), (LX * s, 1.3, 0.24), 0.155, 0.17)
        blob(mb, V((LX * s, BY + 0.06, 0.16)), 0.25, 1.0, 1.15, 0.62); [blob(mb, V((LX * s + q, BY - 0.16 + abs(q) * 0.35, 0.12)), 0.115, 0.9, 1.35, 0.95) for q in (-0.17, -0.058, 0.058, 0.17)]
        blob(mb, hp(0.06, 0.29 * s, -0.16), 0.3 * HS, 0.66, 0.95, 1.2, HQ); blob(mb, hp(0.36, 0.17 * s, 0.13), 0.13 * HS, 1.1, 1.3, 0.75, HQ); blob(mb, hp(0.72, 0.11 * s, -0.15), 0.155 * HS, 0.95, 1.05, 0.9, HQ)
    blob(mb, hp(0.02, 0, 0.0), 0.36 * HS, 1.12, 1.1, 0.88, HQ); blob(mb, hp(0.3, 0, 0.05), 0.27 * HS, 1.12, 1.15, 0.78, HQ); blob(mb, hp(0.58, 0, -0.01), 0.18 * HS, 1.1, 1.6, 0.85, HQ); blob(mb, hp(0.78, 0, -0.03), 0.14 * HS, 1.15, 0.85, 0.8, HQ)
    tube(mb, hp(0.12, 0, -0.42), hp(0.56, 0, -0.62), 0.17 * HS, 0.115 * HS, 6, 1.15)   # (the jaw, dropped)
    TB = [f'Tail{i}' for i in range(1, 9)]; TP = [K.seg(b)[0] for b in TB] + [K.seg('Tail8')[1]]; TP = [V((0, p.y + 0.02 + 0.05 * i, 1.62 + 0.035 * i + 0.012 * i * i * 0.6)) for i, p in enumerate(TP)]
    for a, b, r in zip(TP, TP[1:], (0.2, 0.165, 0.15, 0.145, 0.14, 0.135, 0.13, 0.125)): tube(mb, a, b, r, r * 0.97, 4)
    RATIO = 0.07
else:
    LX, FY, BY = 0.38, -1.36, 0.86
    blob(mb, V((0, 0.62, 1.66)), 0.42, 0.95, 1.05, 1.0); blob(mb, V((0, 0.2, 1.64)), 0.42, 0.98, 1.3, 1.0); blob(mb, V((0, -0.35, 1.62)), 0.55, 1.0, 1.1, 1.05)
    blob(mb, V((0, -0.8, 1.62)), 0.68, 0.96, 0.95, 1.08); blob(mb, V((0, -1.2, 1.66)), 0.66, 0.96, 0.85, 1.05); tube(mb, (0, -1.3, 1.78), (0, -1.8, 1.92), 0.56, 0.42, 5, 0.95); blob(mb, V((0, -1.25, 1.12)), 0.4, 0.95, 0.9, 1.0)
    for s in (1, -1):
        blob(mb, V((0.4 * s, -0.95, 1.4)), 0.34, 0.7, 1.0, 1.4); tube(mb, (0.4 * s, -0.96, 1.12), (LX * s, -1.0, 0.5), 0.2, 0.125); tube(mb, (LX * s, -1.0, 0.48), (LX * s, -1.14, 0.22), 0.125, 0.15)
        blob(mb, V((LX * s, FY + 0.06, 0.15)), 0.22, 1.0, 1.15, 0.62); [blob(mb, V((LX * s + q, FY - 0.13 + abs(q) * 0.35, 0.115)), 0.1, 0.9, 1.4, 0.95) for q in (-0.15, -0.05, 0.05, 0.15)]
        blob(mb, V((0.34 * s, 0.6, 1.42)), 0.36, 0.72, 1.05, 1.35); tube(mb, (0.38 * s, 0.6, 1.1), (0.39 * s, 1.26, 0.82), 0.24, 0.125); tube(mb, (0.39 * s, 1.28, 0.78), (LX * s, 1.05, 0.24), 0.12, 0.14)
        blob(mb, V((LX * s, BY + 0.06, 0.14)), 0.2, 1.0, 1.15, 0.62); [blob(mb, V((LX * s + q, BY - 0.13 + abs(q) * 0.35, 0.105)), 0.092, 0.9, 1.4, 0.95) for q in (-0.14, -0.047, 0.047, 0.14)]
        blob(mb, hp(-0.02, 0.27 * s, -0.12), 0.25 * HS, 0.7, 1.0, 1.15, HQ); blob(mb, hp(0.33, 0.15 * s, 0.14), 0.115 * HS, 1.05, 1.5, 0.75, HQ); blob(mb, hp(0.84, 0.075 * s, -0.12), 0.115 * HS, 0.95, 1.3, 0.85, HQ)
    blob(mb, hp(0.0, 0, 0.02), 0.34 * HS, 1.08, 1.1, 0.95, HQ); blob(mb, hp(0.28, 0, 0.05), 0.25 * HS, 1.05, 1.2, 0.85, HQ); tube(mb, hp(0.45, 0, 0.0), hp(0.92, 0, -0.05), 0.17 * HS, 0.13 * HS, 6, 1.0)
    tube(mb, hp(0.1, 0, -0.4), hp(0.76, 0, -0.52), 0.15 * HS, 0.09 * HS, 7, 1.15)   # (the jaw, dropped)
    TB = [f'Tail{i}' for i in range(1, 9)]; TP = [K.seg(b)[0] for b in TB] + [K.seg('Tail8')[1]]; TP = [V((0, 0.85 + 0.235 * i, 1.82 + 0.02 * i - 0.012 * i * i)) for i in range(9)]
    for a, b, r in zip(TP, TP[1:], (0.16, 0.2, 0.26, 0.3, 0.31, 0.28, 0.21, 0.12)): tube(mb, a, b, r, r, 4, 0.8)
    RATIO = 0.065
# (the tail's bones laid down the middle of the tail)
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT')
for i, n in enumerate(TB): rig.data.edit_bones[n].head, rig.data.edit_bones[n].tail = TP[i], TP[i + 1]
bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update(); settle(TB)
body = K.to_mesh(mbo, f'{FORM}_body', 0.026, RATIO, 3); print('BODY', K.tris(body))
NODEF = [b for b in rig.data.bones if b.name.startswith(('PoleTarget', 'IK', 'Ear'))]
for b in NODEF: b.use_deform = False
bpy.ops.object.select_all(action='DESELECT'); body.select_set(True); rig.select_set(True); bpy.context.view_layer.objects.active = rig
bpy.ops.object.parent_set(type='ARMATURE_AUTO')
for b in NODEF: b.use_deform = True
if not body.vertex_groups: raise SystemExit('bone heat failed')
bpy.context.view_layer.objects.active = body
bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL', limit=4); bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
body.modifiers.clear(); body.parent = None
skin = Skin([body])

# ---- What's laid on it ----
def hang(o, d, ln, r, along, out=0.05, w=None, pid=HAIR, flat=0.32):
    h = skin.cast(o, d, 4) or skin.near(o); n = h[1]; t = along - n * along.dot(n); t = t.normalized() if t.length > 0.2 else along.normalized(); ln *= R.uniform(0.8, 1.2); r *= R.uniform(0.85, 1.15)
    path(hair, curve(h[0] - t * r * 1.3 - n * r * 0.1, t + n * out, ln, -n * 0.03 + (along.normalized() - t) * 0.15, 4), [r * 0.7, r, r * 0.6, 0.0], n, pid, w or h[2], flat, 6, 0.2, 1.0)
around = lambda c, a: (V(c) + V((math.sin(rad(a)), 0, math.cos(rad(a)))) * 1.05, V((-math.sin(rad(a)), 0, -math.cos(rad(a)))))
def tooth(p, d, ln, r, curl=V((0, 0, 0)), sides=6): path(bits, curve(p, d, ln, curl, 6), [r, r * 0.98, r * 0.85, r * 0.62, r * 0.34, 0.0], X, FANG, HW, sides=sides)
for x0, y0, f in ((LX, FY, 'FF'), (LX, BY, 'FFB')):   # claws
    k = 1 if f == 'FF' else 0.9
    for s, n in ((1, 'L'), (-1, 'R')):
        for q in ((-0.215, -0.072, 0.072, 0.215) if CAT else (-0.15, -0.05, 0.05, 0.15)):
            tip = V((x0 * s + q * k, y0 - (0.33 if CAT else 0.24) * k + abs(q) * 0.35, 0.13)); path(bits, curve(tip, V((q * 0.5, -1, 0.12)), 0.23 if CAT else 0.2, V((0, 0, -0.13)), 5), [0.045, 0.05, 0.04, 0.022, 0.0], X, CLAW, [(f'{f}.{n}', 1.0)], sides=6)
EYES = []
for s in (1, -1):
    ef, ex, eu = (0.42, 0.13, 0.03) if CAT else (0.4, 0.11, 0.05); d = (X * s * 0.75 + HF * 0.45 + UP * 0.35).normalized(); h = skin.cast(hp(ef, ex * s, eu) + d * 0.9, -d); c = h[0] - h[1] * 0.03; EYES.append(h[0]); q = Z.rotation_difference(h[1])
    ball(bits, c, 0.075, EYE, HW, (1.15, 0.8, 0.7), q, 12, 7); ball(bits, c + h[1] * 0.045, 0.028, PUPIL, HW, (0.7, 1.4, 0.6), q, 8, 5); ball(bits, c + h[1] * 0.05 + UP * 0.02 - X * s * 0.015, 0.012, SHINE, HW, seg=6, rings=4)
    path(bits, [c + (HF * a + UP * (0.55 - 0.45 * a) + h[1] * 0.55) * 0.1 for a in (-1.1, -0.55, 0.0, 0.55, 1.1)], [0.012, 0.034, 0.04, 0.036, 0.014], h[1], FUR, HW, sides=6, g0=0.1, g1=0.1)   # its brow, drawn down over it
    if CAT:   # small, pointed, tufted ears laid back off the crown's corners
        path(bits, curve(hp(-0.06, 0.25 * s, 0.2), UP * 0.75 + X * s * 0.55 - HF * 0.3, 0.4, V((0, 0, 0)), 6), [0.13, 0.17, 0.155, 0.11, 0.055, 0.0], HF, EAR, HW, flat=0.35, sides=8)
    else:
        path(bits, curve(hp(-0.08, 0.21 * s, 0.2), UP * 0.9 + X * s * 0.22 - HF * 0.25, 0.46, V((0, 0, 0)), 6), [0.13, 0.17, 0.15, 0.1, 0.05, 0.0], HF, EAR, HW, flat=0.35, sides=8)
        for k in range(8): a = k / 7; hang(hp(-0.06 - 0.02 * k, 0.8 * s, 0.14 - 0.1 * k), -X * s, 0.5, 0.06, -HF * 0.9 - UP * (0.1 + 0.45 * a) + X * s * 0.05, 0.08, HW, TUFT)
nf = 0.9 if CAT else 1.04; ball(bits, hp(nf, 0, 0.0 if CAT else -0.01), 0.085 if CAT else 0.08, NOSE, HW, (1.25, 0.6, 0.8), HQ, 10, 6)
if CAT:
    ball(bits, hp(0.42, 0, -0.38), 0.2, GUM, HW, (0.9, 1.7, 0.75), HQ, 12, 8, 0.2); path(bits, [hp(f, 0, u) for f, u in ((0.2, -0.45), (0.4, -0.49), (0.58, -0.5), (0.68, -0.52))], [0.07, 0.085, 0.07, 0.0], UP, GUM, HW, flat=0.4, sides=8, g0=0.8, g1=1.0)
    for s in (1, -1):
        tooth(hp(0.74, 0.13 * s, -0.22), -UP * 0.98 + HF * 0.12 + X * s * 0.03, 0.78, 0.066, -HF * 0.12, 8)   # the fangs
        tooth(hp(0.64, 0.085 * s, -0.5), UP, 0.17, 0.035); [tooth(hp(0.84, x * s, -0.22), -UP, 0.07, 0.022) for x in (0.025, 0.07)]; [tooth(hp(f, 0.14 * s, -0.24), -UP, 0.09, 0.028) for f in (0.6, 0.5)]; [tooth(hp(f, 0.1 * s, -0.53), UP, 0.08, 0.025) for f in (0.54, 0.45)]
    for x in (0, 0.07, -0.07, 0.035, -0.035): lock(hair, hp(0.58, x, -0.66), -UP * 0.95 + HF * 0.12 + X * x, 0.36, 0.055, -HF * 0.12, TUFT, HW, nref=HF)   # the beard on its chin
else:
    ball(bits, hp(0.45, 0, -0.29), 0.17, GUM, HW, (0.85, 2.3, 0.7), HQ, 12, 8, 0.2); path(bits, [hp(f, 0, u) for f, u in ((0.2, -0.36), (0.45, -0.4), (0.7, -0.41), (0.84, -0.44))], [0.06, 0.07, 0.06, 0.0], UP, GUM, HW, flat=0.4, sides=8, g0=0.8, g1=1.0)
    for s in (1, -1):
        tooth(hp(0.92, 0.09 * s, -0.17), -UP, 0.2, 0.036); tooth(hp(0.79, 0.085 * s, -0.46), UP * 0.95 + X * s * 0.12, 0.26, 0.042); [tooth(hp(0.99, x * s, -0.15), -UP, 0.07, 0.02) for x in (0.02, 0.055)]
        [tooth(hp(f, 0.115 * s, -0.18), -UP, 0.1, 0.03) for f in (0.8, 0.7, 0.6, 0.5)]; [tooth(hp(f, 0.1 * s, -0.43), UP, 0.09, 0.027) for f in (0.68, 0.58, 0.48)]
    # its mane: long locks from behind the ears back past the shoulder and down over the breast, a crest standing on its neck
    for k, (y, z, ln) in enumerate(((-0.15, 1.62, 0.62), (-0.38, 1.62, 0.62), (-0.62, 1.62, 0.6), (-0.86, 1.64, 0.58), (-1.1, 1.68, 0.55), (-1.34, 1.74, 0.5), (-1.56, 1.8, 0.45))):
        for a in range(8, 176, 12):
            for s in (1, -1): o, d = around((0, y, z), (a + 6 * (k % 2)) * s); hang(o, d, ln * (1.0 + 0.3 * math.sin(rad(a))), 0.095, Y * (1.0 - 0.55 * a / 170) - Z * (0.25 + 0.7 * a / 170), 0.09)
    for z in (1.5, 1.25):
        for i in range(6): x = (i - 2.5) * (0.17 if z > 1.3 else 0.11); hang(V((x, -1.2, z)), -Y, 0.55, 0.09, -Z - Y * 0.1, 0.1)
    for k in range(13): t = k / 12; p = skin.cast(V((0.05 * (k % 3 - 1), 0.0 - 1.72 * t, 6)), -Z); path(hair, curve(p[0] - Z * 0.07, Y * 0.92 + Z * 0.5, 0.5 - 0.12 * t, -Z * 0.15, 4), [0.07, 0.11, 0.07, 0.0], X, HAIR, p[2], 0.5, 6, 0.0, 0.5)
    for i in range(7): f = 0.12 + 0.09 * i; lock(hair, hp(f, 0.06 * (i % 2 * 2 - 1), -0.5 - 0.02 * i), -UP * 0.8 - HF * 0.45, 0.34, 0.06, V((0, 0, 0)), TUFT, HW, nref=X)   # under its jaw
    for s in (1, -1):
        for k in range(5): hang(V((3 * s, 0.35 + 0.17 * k, 1.5 - 0.1 * abs(k - 2))), -X * s, 0.42, 0.11, Y * 0.5 - Z * 0.85, 0.06)   # the haunches
    for i in range(1, 8):   # its brush
        for k in range(11): a = TAU * (k + 0.5 * (i % 2)) / 11; d = V((math.cos(a) * 0.8, 0, math.sin(a))); hang(TP[i] + d * 0.8, -d, 0.62, 0.09, Y + d * 0.1 - Z * 0.12, 0.12)
    for k in range(5): a = TAU * k / 5; path(hair, curve(TP[8] - Y * 0.15 + V((math.cos(a) * 0.05, 0, math.sin(a) * 0.05)), Y + V((math.cos(a), 0, math.sin(a))) * 0.15, 0.45, -Z * 0.1, 4), [0.09, 0.1, 0.06, 0.0], X, HAIR, [('Tail8', 1.0)], 0.7, 6, 0.3, 1.0)
parts = [body, hair.build(), bits.build()]; print('TRIS', [K.tris(o) for o in parts])

# ---- Paint -----------------------------------------------------------------------------------------------------------
K.POS = 0.095; K.RES = 1024
Bk = K.bake(parts); pid, tip, pos, nrm, ao = Bk['pid'], Bk['grad'][..., None], Bk['pos'], Bk['nrm'], Bk['ao'][..., None]
x, y, z = pos[..., 0:1], pos[..., 1:2], pos[..., 2:3]; up = nrm[..., 2:3]; ax_ = np.abs(x)
n1, n2 = fbm(pos, 1.6, 3, 1)[..., None], fbm(pos * np.array([3, 0.9, 3], np.float32), 4.5, 3, 2)[..., None]; st = np.clip((n2 - 0.5) * 2.4, -1, 1)
Hn, hf, hu = (np.array(tuple(v), np.float32) for v in (H, HF, UP)); f = ((pos - Hn) @ hf)[..., None] / HS; u = ((pos - Hn) @ hu)[..., None] / HS
head = ss(-0.2, 0.05, f); eyes = np.max([ss(0.17, 0.07, np.linalg.norm(pos - np.array(tuple(e), np.float32), axis=-1)) for e in EYES], 0)[..., None]
onleg = ss(0.95, 0.75, z) * (1 - head); paw = ss(0.42, 0.26, z + 0.06 * st) * (1 - head)
if CAT:
    # The stripes: bands down its flanks, ragged and closing to points under the belly, across its legs and tail, and drawn round its face.
    w1 = fbm(pos, 2.1, 3, 5)[..., None]; w2 = fbm(pos + 7, 4.2, 2, 6)[..., None]; side = y * 23 + (w1 - 0.5) * 15 + ax_ * 2.0; legs_ = z * 27 + (w1 - 0.5) * 8
    band = lambda ph, w: ss(w, w + 0.22, np.sin(ph)); low = ss(1.7, 1.0, z)
    STR = np.where(z < 0.85, band(legs_, 0.35) * ss(0.3, 0.45, z), band(side, 0.18 + 0.75 * low + (w2 - 0.5) * 0.9)); STR = np.where(y > 1.6, np.where(z > 1.25, band(y * 19 + (w1 - 0.5) * 3, 0.2), STR), STR)
    fc = band(np.sqrt(np.clip((f - 0.62) ** 2 + (ax_ / HS * 1.1) ** 2 + (u + 0.05) ** 2, 0, 9)) * 52 + (w1 - 0.5) * 5, 0.35 + (w2 - 0.5)) * ss(0.42, 0.25, f + 0.15 * (u < 0.05)); STR = STR * (1 - head) + fc * head
    sp = fbm(pos * np.array([1, 0.8, 1], np.float32) + 3, 8.5, 1, 9)[..., None]; SPOT = ss(0.6, 0.66, sp) * (1 - paw) * (1 - head * ss(0.2, 0.4, f)) * ss(0.75, 1.2, z + 0.3 * up)
    PALE = np.clip(ss(-0.25, -0.75, up) * (1 - onleg) + paw * 0.9 + head * ss(0.0, -0.25, u) * 0.95 + head * ss(0.5, 0.75, f) * ss(0.12, 0.0, u) + eyes * 0.6 * ss(0.0, 0.06, u), 0, 1)
E_ = dict(orange=dict(back=rgb(188, 68, 14), coat=rgb(232, 112, 26), pale=rgb(250, 238, 220), mark=rgb(22, 14, 12), eye=rgb(170, 220, 50), nose=rgb(196, 90, 90)))
COATS = {'sabre': {
    '': E_['orange'],
    'night': dict(back=rgb(48, 38, 54), coat=rgb(88, 74, 92), pale=rgb(176, 162, 178), mark=rgb(18, 14, 28), eye=rgb(250, 220, 120), nose=rgb(70, 48, 78)),
    'frost': dict(back=rgb(188, 200, 218), coat=rgb(222, 230, 240), pale=rgb(252, 253, 255), mark=rgb(38, 44, 64), eye=rgb(96, 220, 255), nose=rgb(200, 130, 140)),
    'spotted': dict(back=rgb(206, 208, 212), coat=rgb(236, 236, 238), pale=rgb(253, 253, 253), mark=rgb(58, 60, 66), eye=rgb(255, 206, 80), nose=rgb(196, 130, 130), spots=True),
    'mist': dict(back=rgb(104, 90, 84), coat=rgb(146, 130, 122), pale=rgb(234, 230, 226), mark=rgb(66, 50, 46), eye=rgb(130, 230, 150), nose=rgb(134, 92, 86), plain=True),
    'storm': dict(back=rgb(28, 44, 78), coat=rgb(52, 80, 122), pale=rgb(236, 244, 250), mark=rgb(16, 24, 48), eye=rgb(255, 224, 110), nose=rgb(60, 74, 104), spots=True),
    'snow': dict(back=rgb(206, 216, 228), coat=rgb(236, 241, 247), pale=rgb(254, 254, 255), mark=rgb(206, 216, 228), eye=rgb(120, 255, 130), nose=rgb(190, 120, 126), plain=True),
    'war': dict(back=rgb(44, 52, 74), coat=rgb(82, 94, 124), pale=rgb(232, 236, 244), mark=rgb(30, 36, 52), eye=rgb(255, 90, 220), nose=rgb(90, 74, 92), plain=True),
    'winter': dict(back=rgb(160, 154, 204), coat=rgb(196, 190, 230), pale=rgb(246, 246, 254), mark=rgb(98, 88, 158), eye=rgb(110, 170, 255), nose=rgb(150, 110, 156))},
  'wolf': {
    '': dict(back=rgb(58, 62, 70), coat=rgb(112, 122, 132), pale=rgb(176, 184, 188), hair=(rgb(36, 36, 42), rgb(136, 142, 150)), eye=rgb(250, 200, 70)),
    'timber': dict(back=rgb(112, 80, 48), coat=rgb(176, 136, 88), pale=rgb(236, 212, 168), hair=(rgb(84, 58, 34), rgb(214, 172, 116)), eye=rgb(250, 200, 70)),
    'brown': dict(back=rgb(70, 44, 28), coat=rgb(124, 90, 64), pale=rgb(206, 172, 134), hair=(rgb(48, 30, 20), rgb(170, 130, 94)), eye=rgb(120, 200, 255)),
    'silver': dict(back=rgb(170, 186, 204), coat=rgb(214, 224, 234), pale=rgb(248, 251, 255), hair=(rgb(146, 164, 188), rgb(244, 250, 255)), eye=rgb(250, 210, 90)),
    'black': dict(back=rgb(20, 20, 26), coat=rgb(44, 43, 52), pale=rgb(82, 78, 88), hair=(rgb(14, 14, 20), rgb(80, 78, 92)), eye=rgb(130, 210, 255))}}[FORM]
def paint(P):
    strand = 0.5 + 0.5 * np.sin(fbm(pos * np.array([1, 0.7, 0.8], np.float32), 8.0, 2, 8)[..., None] * 34)
    if CAT:
        coat = mix(P['coat'], P['back'], ss(0.2, 0.95, up + (n1 - 0.5) * 0.6)) * (1 + 0.08 * st); coat = mix(coat, P['pale'] * (1 + 0.04 * st), np.clip(PALE + (n1 - 0.5) * 0.25 * (PALE > 0.05), 0, 1))
        if not P.get('plain'): coat = mix(coat, P['mark'], (SPOT if P.get('spots') else STR * (1 - 0.35 * PALE) * (1 - paw)) * 0.94)
        tuft = mix(P['pale'] * 0.8, P['pale'], tip); ear = mix(P['coat'], rgb(150, 86, 84), ss(0.2, 0.7, (nrm @ hf)[..., None]) * ss(0.9, 0.4, tip)); hairc = tuft
    else:
        h0, h1 = P['hair']; coat = mix(P['coat'], P['back'], ss(0.1, 0.9, up + (n1 - 0.5) * 0.6)); coat = mix(coat, P['pale'], np.clip(ss(-0.1, -0.7, up) * 0.8 + ss(0.75, 0.4, z) * 0.75 * (1 - head) + head * ss(0.02, -0.2, u) * 0.9, 0, 1)) * (1 + 0.16 * st)
        coat = mix(coat, P['back'], head * ss(0.06, 0.14, u) * ss(0.95, 0.6, f) * 0.7)
        low = ss(1.95, 1.05, z); hairc = mix(h0, h1, np.clip(tip * 0.55 + st * 0.3 + (strand - 0.5) * 0.35 + low * 0.25, 0, 1)); hairc = mix(hairc, P['pale'], low * 0.4 * ss(-0.5, -0.9, y)); tuft = mix(P['coat'], P['pale'], np.clip(tip * 0.7 + st * 0.3 + 0.2, 0, 1))
        ear = mix(P['back'], P['pale'], ss(0.2, 0.7, (nrm @ hf)[..., None]) * ss(0.95, 0.4, tip))
    coat = mix(coat, P['back'] * 0.3, eyes * (0.95 if not CAT else 0.55) * ss(0.1, -0.02, u) if CAT else eyes * 0.7)
    claw = mix(rgb(34, 32, 38), rgb(206, 208, 216), ss(0.35, 0.8, tip)); fang = mix(rgb(190, 160, 104), rgb(250, 244, 226), ss(0.0, 0.45, tip)) * (1 + 0.06 * st)
    gum = mix(rgb(70, 14, 20), rgb(206, 86, 84), ss(0.3, 0.9, tip)); col = coat
    for k, c in ((HAIR, hairc), (TUFT, tuft), (CLAW, claw), (FANG, fang), (EYE, P['eye']), (PUPIL, rgb(8, 8, 10)), (SHINE, rgb(255, 255, 250)), (EAR, ear), (NOSE, P.get('nose', rgb(26, 22, 26)) * (0.8 + 0.3 * ss(-0.2, 0.8, up))), (GUM, gum)): col = np.where((pid == k)[..., None], c * np.ones_like(col), col)
    lit = (0.48 + 0.52 * np.clip(ao, 0, 1)) * (0.94 + 0.1 * up); return np.clip(col * np.where((pid == EYE)[..., None], 1.0, lit), 0, 1)
name = lambda k: f'{OUT}/mount-{FORM}{"-" + k if k else ""}.png'
for k, P in COATS.items(): K.save_tex(paint(P), name(k), 512 if not CAT else 768)
K.materials(f'mount_{FORM}', parts, name(''), {'': (list(range(16)), 0, None)}); K.strip_attrs(parts); fell(parts[1], skin)
o = K.join(parts[:2], f'{FORM}_coat'); objs = [o, parts[2]]   # (its face, teeth and claws apart: no strap or plate is laid over them, mounts.py)
rig['head'] = [*H, *HF, *UP, HS]
rig.data.pose_position = 'POSE'; [K.bind(q) for q in objs]
bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/{FORM}_body.blend')
bpy.ops.object.select_all(action='DESELECT'); [q.select_set(True) for q in objs + [rig]]
bpy.ops.export_scene.gltf(filepath=f'{OUT}/{FORM}_body.glb', export_format='GLB', use_selection=True, export_animation_mode='ACTIONS')
