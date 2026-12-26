# The companions that are WoW's own babies, not a grown mob shrunk (2026-12-25, each beside a large picture of WoW's):
#   pig        Golden Pig: a smooth plump piglet, no tusks or bristles              (Quaternius's Wolf rig)
#   cub        Baby Blizzard Bear: a round white cub that sits, soles to you         (Wolf rig, its `Sit` keyed here)
#   corepup    Core Hound Pup: two great heads in a spiked iron yoke, fire down its back  (Wolf rig)
#   hatchling  the seven raptor hatchlings: all head, a horn as tall as its face     (raptor.blend's rig; a coat each)
#   toothy     Toothy: a chubby six-legged crocolisk with big eyes and two tusks     (crocolisk.blend's rig)
#   bananas    Bananas: a bald, big-eared, blue-eyed baby gorilla on its knuckles    (gorilla.blend's rig)
#   oozeling   Disgusting Oozeling: a low glossy dome full of bubbles                (ooze.blend's rig)
#   monkey     no pet: Gib the Banana-Hoarder, the rare elite, on the same hands and knees: a pale-faced, big-toothed
#              olive ape in a red fez                                                (gorilla.blend's rig)
# Each stands on its grown kind's rig drawn in to a baby's shape, so it keeps that kind's clips. (Frosty: frosty.py.)
#
#   python scripts/blender/babies.py <Wolf.gltf | grown kind's .blend> <out dir> <form>
# writes <out>/baby_<form>.glb, .blend and baby_<form>_texture.png (hatchling: pet-<coat>_texture.png too).
import bpy, math, sys, os, random
import numpy as np
from mathutils import Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from elemkit import rgb, mix, ss, fbm, blob
from mountkit import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]; NAME = f'baby_{FORM}' if FORM != 'monkey' else FORM
R = random.Random(5); rad = math.radians
SKIN, EYE, PUPIL, SHINE, CLAW, TOOTH, MOUTH, EAR, NOSE, HORN, IRON, STRAP, LEAF, FIRE, HAIR = range(1, 16)
RIGS = dict(hatchling='Raptor_Rig', toothy='Crocolisk_Rig', bananas='Gorilla_Rig', monkey='Gorilla_Rig', oozeling='Ooze_Rig')
WOLF = FORM not in RIGS
rig = K.adopt(SRC, OUT, f'{NAME}_Rig', 'AnimalArmature') if WOLF else K.reopen(SRC, OUT, f'{NAME}_Rig', RIGS[FORM])
M, MI = rig.matrix_world.copy(), rig.matrix_world.inverted()

def draw_in(fn, k, lay=(), still=()):
    """The rig drawn in: every joint moved by fn, the clips' own shifts scaled by k; lay: {bone: (head, tail)} set outright;
    still: bones whose keys are re-based so that Idle begins as they now rest."""
    bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT')
    for b in rig.data.edit_bones: b.use_connect = False
    for b in rig.data.edit_bones: h, t = fn(M @ b.head), fn(M @ b.tail); t = t if (t - h).length > 0.02 else h + (t - h).normalized() * 0.02; b.head, b.tail = MI @ h, MI @ t
    for n, (h, t) in dict(lay).items(): b = rig.data.edit_bones[n]; b.head, b.tail = MI @ V(h), MI @ V(t)
    bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update()
    for act in bpy.data.actions:
        for f in act.layers[0].strips[0].channelbags[0].fcurves:
            if f.data_path.endswith('.location'):
                for p in f.keyframe_points: p.co[1] *= k; p.handle_left[1] *= k; p.handle_right[1] *= k
    if still: settle(still)

def calm(k, clips=('Gallop', 'Walk')):
    """A squat body can't fling its legs as far as a wolf's: each leg's keys drawn `k` of the way back to how it stands."""
    cur = lambda a: {(f.data_path, f.array_index): f for f in a.layers[0].strips[0].channelbags[0].fcurves}; I = cur(bpy.data.actions['Idle'])
    for c in clips:
        for key, f in cur(bpy.data.actions[c]).items():
            if not any(q in key[0] for q in ('Leg', 'FF', 'Shoulder', '"Body"')) or key not in I or 'scale' in key[0]: continue
            v0 = I[key].evaluate(0); same = 'location' in key[0] or sum(I[(key[0], i)].evaluate(0) * cur(bpy.data.actions[c])[(key[0], i)].evaluate(0) for i in range(4)) > 0; v0 = v0 if same else -v0
            for p in f.keyframe_points: d = (v0 - p.co[1]) * k; p.co[1] += d; p.handle_left[1] += d; p.handle_right[1] += d

class Head:
    """A head's own measure: hp(f, x, u) is f forward, x to the left and u up from its joint, all times its size."""
    def __init__(s, H, F, size, roll=0.0):
        s.H, s.F, s.S = V(H), V(F).normalized(), size; s.U = s.F.cross(X).normalized(); s.U = s.U if s.U.z > 0 else -s.U; s.X = s.U.cross(s.F).normalized(); s.X = s.X if s.X.x > 0 else -s.X; s.Q = Y.rotation_difference(s.F)
    def __call__(s, f, x, u): return s.H + (s.F * f + s.X * x + s.U * u) * s.S
def tube(mb, a, b, ra, rb, n=5, sx=1.0):
    a, b = V(a), V(b); n = max(n, math.ceil((b - a).length / (min(ra, rb) * 0.5)) + 1)
    for i in range(n): t = i / (n - 1); blob(mb, a.lerp(b, t), ra + (rb - ra) * t, sx, 1, 1)
def flesh(name, fill, vox, tris, bone=None, skip=()):
    """A smooth body out of blobs: weighted by the bones' heat, or to one bone."""
    mb, o = K.family(name, vox * 1.15); fill(mb); o = K.to_mesh(o, name, vox, 1.0, 3)
    m = o.modifiers.new('D', 'DECIMATE'); m.ratio = min(1, tris / K.tris(o)); bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier=m.name)
    if bone: K.rigid(o, bone); return o
    no = [b for b in rig.data.bones if b.use_deform and b.name.startswith(('PoleTarget', 'IK', 'Ear', 'root', 'control', 'knee', 'elbow', 'heel', 'hand', 'Jaw', 'jaw') + tuple(skip)) and not (FORM == 'toothy' and b.name.startswith('hand')) and not (FORM in ('bananas', 'monkey') and b.name in ('hand.l', 'hand.r'))]
    for b in no: b.use_deform = False
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); rig.select_set(True); bpy.context.view_layer.objects.active = rig
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    for b in no: b.use_deform = True
    if not any(v.groups for v in o.data.vertices): raise SystemExit('bone heat failed')
    bpy.context.view_layer.objects.active = o; bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL', limit=4); bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
    o.modifiers.clear(); mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = Matrix.Identity(4); return o
bits = Part(f'{NAME}_bits')
def horn(p, d, ln, r, w, pid=HORN, curl=V((0, 0, 0)), nref=X, flat=1.0, sides=7, part=None, prof=(1, 0.95, 0.8, 0.55, 0.28, 0.0)): path(part or bits, curve(V(p), V(d), ln, curl, len(prof)), [r * k for k in prof], nref, pid, w, flat, sides)
def eye(c, n, r, w, iris=(0.62, 0.62), slit=False, lid=None, squash=0.8):
    """An eye set in the skin at c, looking along n: the ball, its pupil and the light in it; lid: how heavy a brow lies on it."""
    n = n.normalized(); q = Z.rotation_difference(n); up = (Z - n * n.z).normalized(); sd = up.cross(n).normalized(); q = Matrix((sd, up, n)).transposed().to_quaternion()
    ball(bits, c, r, EYE, w, (1.0, squash, 0.55), q, 14, 8)
    ball(bits, c + n * r * 0.42, r * (0.5 if not slit else 0.55), PUPIL, w, ((0.32 if slit else 1.0), squash * (1.25 if slit else 1.0), 0.32), q, 12, 6); ball(bits, c + n * r * 0.58 + up * r * 0.2 + V((0, -1, 0)) * r * 0.1, r * 0.15, SHINE, w, seg=6, rings=4)
    if lid: path(bits, [c + n * r * 0.3 + (sd * a * 1.12 + up * (squash * 1.02 - 0.42 * a * a)) * r for a in (-1.05, -0.6, 0.0, 0.6, 1.05)], [r * k * lid for k in (0.12, 0.3, 0.36, 0.3, 0.12)], n, SKIN, w, 0.9, 6, 0.5, 0.5)
def claws(at, d, n, wide, ln, r, w, splay=0.35):
    for i in range(n): a = (i - (n - 1) / 2) / max(1, (n - 1) / 2); horn(V(at) + X * a * wide, V(d) + X * a * splay, ln, r, w, CLAW, V((0, 0, -0.35)))
lr = ((1, 'L'), (-1, 'R'))
parts = []; GLOW = (); COATS = None

if WOLF:
    kx, ky, kz = {'pig': (0.76, 0.6, 0.6), 'cub': (0.82, 0.55, 0.52), 'corepup': (1.25, 0.56, 0.52)}[FORM]
    H0, HF_ = {'pig': ((0, -0.74, 1.1), (0, -0.96, -0.2)), 'cub': ((0, -0.7, 1.12), (0, -0.97, -0.12)), 'corepup': ((0, -0.62, 0.98), (0, -1, -0.12))}[FORM]
    n0 = V((0, -0.55 if FORM != 'corepup' else -0.45, 0.98 if FORM != 'corepup' else 0.92)); J = [n0.lerp(V(H0), t) for t in (0, 0.33, 0.66, 1)]
    tl = {'pig': 0.3, 'cub': 0.12, 'corepup': 0.4}[FORM]
    draw_in(lambda p: V((p.x * kx, p.y * ky if p.y < 0.81 or p.z < 1.7 else 0.81 * ky + (p.y - 0.81) * tl, p.z * kz)), kz, {**{f'Neck{i + 1}': (J[i], J[i + 1]) for i in range(3)}, 'Head': (H0, V(H0) + V(HF_).normalized() * 0.25)}, ('Neck1', 'Neck2', 'Neck3', 'Head'))
    calm(0.45); HW = [('Head', 1.0)]

if FORM == 'pig':
    hd = Head(H0, HF_, 0.92)
    def fill(mb):
        blob(mb, V((0, 0.36, 0.9)), 0.42, 0.98, 1.0, 1.02); blob(mb, V((0, 0.02, 0.84)), 0.45, 1.05, 1.15, 1.0); blob(mb, V((0, -0.36, 0.9)), 0.42, 0.98, 1.0, 1.02); tube(mb, (0, -0.45, 0.97), (0, -0.78, 1.08), 0.36, 0.33, 4)
        for s in (1, -1):
            tube(mb, (0.2 * s, -0.5, 0.72), (0.24 * s, -0.6, 0.1), 0.185, 0.105); tube(mb, (0.2 * s, 0.36, 0.76), (0.25 * s, 0.5, 0.42), 0.22, 0.13); tube(mb, (0.25 * s, 0.5, 0.42), (0.25 * s, 0.44, 0.1), 0.125, 0.105)
            blob(mb, hd(0.18, 0.19 * s, -0.06), 0.2 * 0.92, 0.9, 1.1, 1.0, hd.Q)
        blob(mb, hd(0.06, 0, 0.04), 0.33 * 0.92, 1.0, 1.0, 0.98, hd.Q); tube(mb, hd(0.25, 0, 0.0), hd(0.55, 0, -0.07), 0.215, 0.155, 5, 1.05); blob(mb, hd(0.42, 0, -0.17), 0.13, 1.0, 1.4, 0.8, hd.Q)
    body = flesh('pig_body', fill, 0.022, 2300); sk = Skin([body]); parts = [body]
    ball(bits, hd(0.71, 0, -0.07), 0.158, NOSE, HW, (1.12, 0.32, 0.92), hd.Q, 14, 7)
    for s in (1, -1):
        ball(bits, hd(0.758, 0.056 * s, -0.06), 0.034, PUPIL, HW, (0.8, 0.5, 1.3), hd.Q, 8, 5)
        h = sk.cast(hd(0.34, 1.0 * s, 0.14), -hd.X * s); eye(h[0] - h[1] * 0.012, h[1] * 0.8 + hd.F * 0.45, 0.06, HW, lid=0.35)
        e = sk.cast(hd(0.02, 0.2 * s, 1.5), -hd.U)[0]; path(bits, [e - hd.U * 0.04, e + (hd.U * 0.55 + hd.X * s * 0.35) * 0.09, e + (hd.U * 0.75 + hd.X * s * 0.8 + hd.F * 0.35) * 0.13, e + (hd.U * 0.5 + hd.X * s * 1.2 + hd.F * 0.85) * 0.14, e + (hd.U * 0.05 + hd.X * s * 1.45 + hd.F * 1.15) * 0.16], [0.09, 0.115, 0.1, 0.065, 0.0], hd.F, EAR, HW, 0.3, 8)
        for y, b in ((-0.63, 'FF'), (0.42, 'FFB')):   # little cloven hooves
            for k in (-1, 1): ball(bits, V((0.245 * s + 0.045 * k, y, 0.055)), 0.068, CLAW, [(f'{b}.{"L" if s > 0 else "R"}', 1.0)], (0.8, 1.35, 0.85), None, 8, 6)
    T = [V((0, 0.6, 1.0)), V((0, 0.73, 1.08)), V((0.03, 0.81, 1.18)), V((0.03, 0.78, 1.27)), V((-0.02, 0.72, 1.24)), V((-0.02, 0.76, 1.16)), V((0.05, 0.88, 1.16))]
    path(bits, T, [0.05, 0.045, 0.04, 0.038, 0.036, 0.034, 0.0], X, EAR, [('Back', 1.0)], sides=7)
if FORM == 'cub':
    hd = Head(H0, HF_, 1.14); fx, fy, bx, by = 0.27, -0.66, 0.29, 0.42
    def fill(mb):
        blob(mb, V((0, 0.3, 0.8)), 0.44, 1.0, 1.0, 1.02); blob(mb, V((0, -0.02, 0.82)), 0.43, 1.0, 1.1, 1.0); blob(mb, V((0, -0.32, 0.86)), 0.4, 1.0, 1.0, 1.0); tube(mb, (0, -0.4, 0.95), (0, -0.7, 1.12), 0.3, 0.3, 4)
        for s in (1, -1):
            tube(mb, (0.24 * s, -0.46, 0.72), (fx * s, -0.56, 0.16), 0.2, 0.16); blob(mb, V((fx * s, fy, 0.11)), 0.165, 1.0, 1.25, 0.72)
            tube(mb, (0.22 * s, 0.32, 0.66), (bx * s, 0.46, 0.36), 0.25, 0.18); tube(mb, (bx * s, 0.46, 0.34), (bx * s, 0.46, 0.14), 0.17, 0.16); blob(mb, V((bx * s, by, 0.11)), 0.17, 1.05, 1.35, 0.72)
            blob(mb, hd(0.12, 0.23 * s, -0.08), 0.26, 0.9, 1.0, 1.0, hd.Q)
        blob(mb, hd(0.05, 0, 0.06), 0.42, 1.08, 0.95, 0.93, hd.Q); tube(mb, hd(0.28, 0, -0.03), hd(0.5, 0, -0.1), 0.21, 0.145, 4, 1.02); blob(mb, V((0, 0.76, 0.96)), 0.12)
    body = flesh('cub_body', fill, 0.022, 2500); sk = Skin([body]); parts = [body]
    ball(bits, hd(0.64, 0, -0.035), 0.075, NOSE, HW, (1.25, 0.7, 0.85), hd.Q, 12, 7)
    path(bits, [hd(0.6, a * 0.11, -0.2 - 0.02 * (1 - a * a)) + hd.F * (0.03 * (1 - a * a) - 0.005) for a in (-1, -0.5, 0, 0.5, 1)], [0.0, 0.013, 0.015, 0.013, 0.0], hd.F, NOSE, HW, sides=5)   # its mouth
    for s in (1, -1):
        h = sk.cast(hd(1.2, 0.17 * s, 0.1), -hd.F); eye(h[0] - h[1] * 0.012, h[1] + hd.F * 0.6, 0.06, HW, lid=0.4)
        e = hd(0.0, 0.3 * s, 0.32); q = (hd.U + hd.X * s * 0.7).normalized()
        ball(bits, e, 0.19, SKIN, HW, (1.0, 0.42, 1.1), Matrix((hd.X, -hd.F, hd.U)).transposed().to_quaternion() if False else hd.Q, 14, 9); ball(bits, e + hd.F * 0.045, 0.125, EAR, HW, (1.0, 0.36, 1.1), hd.Q, 12, 7)
        sd = 'L' if s > 0 else 'R'
        for y, b, x0 in ((fy, 'FF', fx), (by, 'FFB', bx)):
            c = V((x0 * s, y - 0.02, 0.0)); w = [(f'{b}.{sd}', 1.0)]; ball(bits, c + V((0, 0.05, -0.002)), 0.11, NOSE, w, (1.1, 0.95, 0.4), None, 12, 6)
            for k in range(4): a = (k - 1.5) / 1.5; ball(bits, c + V((a * 0.105, -0.12 + 0.035 * abs(a), 0.012)), 0.045, NOSE, w, (0.85, 1.2, 0.7), None, 8, 5)
if FORM == 'corepup':
    hds = [Head((0.4 * s, -0.64, 1.02), (0.16 * s, -1, -0.14), 0.94) for s in (1, -1)]
    def fill(mb):
        blob(mb, V((0, 0.34, 0.68)), 0.34, 1.1, 1.0, 0.95); blob(mb, V((0, 0.06, 0.74)), 0.38, 1.1, 1.2, 0.95); blob(mb, V((0, -0.3, 0.84)), 0.45, 1.25, 1.0, 0.95)
        for s in (1, -1):
            blob(mb, V((0.4 * s, -0.36, 0.8)), 0.3); tube(mb, (0.42 * s, -0.42, 0.7), (0.42 * s, -0.55, 0.14), 0.2, 0.16); blob(mb, V((0.42 * s, -0.66, 0.1)), 0.17, 1.1, 1.2, 0.68)
            tube(mb, (0.32 * s, 0.34, 0.6), (0.42 * s, 0.52, 0.34), 0.2, 0.135); tube(mb, (0.42 * s, 0.52, 0.32), (0.42 * s, 0.5, 0.12), 0.13, 0.13); blob(mb, V((0.42 * s, 0.42, 0.09)), 0.14, 1.1, 1.3, 0.68)
            tube(mb, (0.2 * s, -0.4, 0.92), hds[0 if s > 0 else 1](0, 0, 0), 0.34, 0.33, 4)
        for h in hds:
            blob(mb, h(0.04, 0, 0.08), 0.3, 1.0, 1.05, 0.95, h.Q); tube(mb, h(0.3, 0, 0.07), h(0.72, 0, 0.0), 0.2, 0.165, 5, 1.2); [blob(mb, h(0.77, 0.09 * x, 0.06), 0.085, hd_, 1, 1, h.Q) for x, hd_ in ((1, 1), (-1, 1))]
            for x in (1, -1): blob(mb, h(0.02, 0.2 * x, -0.12), 0.19, 0.9, 1.1, 1.0, h.Q); blob(mb, h(0.3, 0.17 * x, 0.25), 0.1, 1.1, 1.9, 0.8, h.Q)
            tube(mb, h(0.08, 0, -0.32), h(0.56, 0, -0.5), 0.19, 0.17, 5, 1.2)
        T = [V((0, 0.5, 0.72)), V((0, 0.72, 0.8)), V((0, 0.86, 0.94))]; tube(mb, T[0], T[1], 0.16, 0.1); tube(mb, T[1], T[2], 0.1, 0.05)
    body = flesh('corepup_body', fill, 0.024, 3000); sk = Skin([body]); parts = [body]; GLOW = (EYE, FIRE, MOUTH)
    for i, h in enumerate(hds):
        s0 = 1 if i == 0 else -1
        ball(bits, h(0.42, 0, -0.17), 0.2, MOUTH, HW, (1.05, 1.5, 0.62), h.Q, 14, 8); path(bits, [h(0.2, 0, -0.28), h(0.4, 0, -0.31), h(0.6, 0, -0.33), h(0.72, 0, -0.36)], [0.12, 0.15, 0.12, 0.0], h.U, MOUTH, HW, 0.35, 8)
        for x in (1, -1):
            d_ = (h.X * x * 0.8 + h.F * 0.75 + h.U * 0.12).normalized(); e = sk.cast(h(0.3, 0.13 * x, 0.12) + d_ * 1.5, -d_); n = (e[1] * 0.4 + d_ * 0.7).normalized(); q = Z.rotation_difference(n); ball(bits, e[0] - n * 0.01, 0.105, EYE, HW, (1.0, 1.15, 0.45), q, 12, 7)
            path(bits, [e[0] + n * 0.03 + (h.F * a * 1.1 + h.U * (0.95 - 0.35 * a)) * 0.11 for a in (-1.1, -0.5, 0.1, 0.7, 1.15)], [0.02, 0.05, 0.06, 0.05, 0.02], n, SKIN, HW, 0.9, 6, 0.5, 0.5)
            horn(h(0.5, 0.17 * x, 0.2), h.U + h.X * x * 0.45 - h.F * 0.35, 0.28, 0.1, HW, SKIN, h.F * 0.1, h.F, 0.7)          # the spur over its nose
            horn(h(-0.04, 0.24 * x, 0.18), h.U * 0.7 + h.X * x * 0.7 - h.F * 0.5, 0.26, 0.1, HW, SKIN, nref=h.F, flat=0.6)     # its ear, a chip of rock
            horn(h(0.12, 0.25 * x, -0.16), h.X * x * 0.9 - h.U * 0.35 + h.F * 0.5, 0.36, 0.05, HW, TOOTH, h.F * 0.7 + h.U * 0.9 - h.X * x * 0.8)   # the pale hooks at its cheeks
            horn(h(0.74, 0.13 * x, -0.07), -h.U, 0.13, 0.035, HW, TOOTH); horn(h(0.6, 0.15 * x, -0.4), h.U, 0.16, 0.042, HW, TOOTH, sides=6); horn(h(0.42, 0.18 * x, -0.38), h.U, 0.1, 0.035, HW, TOOTH, sides=6); horn(h(0.56, 0.19 * x, -0.06), -h.U, 0.09, 0.03, HW, TOOTH, sides=6)
            horn(h(0.5, 0.1 * x, -0.62), -h.U + h.F * 0.3, 0.12, 0.05, HW, SKIN)
    # The yoke: one iron band over the withers behind both heads, and one round each neck; spikes on it; a plate on each shoulder; a cuff on each foreleg.
    TW = [('Torso3', 0.6), ('Torso2', 0.4)]; prof = lambda w, t: [(-w, 0), (-w * 0.9, t), (-w * 0.6, t * 1.3), (w * 0.6, t * 1.3), (w * 0.9, t), (w, 0), (-w, 0)]
    def band(c, ax, r, w, t, wt, sx=1.0, n=16, rim=True):
        ax = V(ax).normalized(); u, q = K.frame(ax); vs, fs = [], []; P = prof(w, t); m = len(P) - 1
        for a in range(n): d = (u * math.cos(TAU * a / n) + q * math.sin(TAU * a / n)); d = V((d.x * sx, d.y, d.z)); vs += [V(c) + d * (r + e) + ax * y for y, e in P[:-1]]
        for a in range(n):
            for j in range(m): fs.append((a * m + j, a * m + (j + 1) % m, (a + 1) % n * m + (j + 1) % m, (a + 1) % n * m + j))
        bits.add(vs, fs, IRON, [0.9, 0.95, 0.5, 0.5, 0.95, 0.9] * n, wt)
    for s, h in zip((1, -1), hds):
        band(h(-0.2, 0, -0.03), h.F * 1 + V((0, 0, 0.12)), 0.385, 0.1, 0.05, [('Neck2', 0.7), ('Head', 0.3)])
        for a in (-0.9, -0.2, 0.5, 1.2): d = (h.U * math.cos(a) + h.X * s * math.sin(a)); horn(h(-0.2, 0, -0.03) + d * 0.42, d + h.F * 0.2, 0.19, 0.075, [('Neck2', 0.7), ('Head', 0.3)], HORN, sides=5)
        side = 'L' if s > 0 else 'R'; c = V((0.62 * s, -0.34, 0.86)); q = Z.rotation_difference(V((0.8 * s, 0.05, 0.6)).normalized()); ball(bits, c, 0.27, IRON, [(f'FrontShoulder.{side}', 0.5), ('Torso2', 0.5)], (1.0, 1.1, 0.42), q, 14, 7, 0.6)
        for dx, dy, dz in ((0.06, -0.08, 0.1), (0.1, 0.1, 0.06), (0.14, -0.1, -0.06), (0.14, 0.08, -0.08)): horn(c + V((dx * s, dy, dz)), V((0.8 * s, dy, 0.5 + dz * 3)), 0.19, 0.075, [(f'FrontShoulder.{side}', 0.5), ('Torso2', 0.5)], HORN, sides=5)
        band((0.42 * s, -0.5, 0.36), (0, -0.12, -1), 0.2, 0.17, 0.05, [(f'FrontLowerLeg.{side}', 1.0)], n=14)
        claws((0.42 * s, -0.84, 0.1), (0, -1, -0.1), 3, 0.11, 0.15, 0.045, [(f'FF.{side}', 1.0)]); claws((0.42 * s, 0.25, 0.08), (0, -1, -0.1), 3, 0.09, 0.13, 0.038, [(f'FFB.{side}', 1.0)])
    # the fire: a molten rim down each side of its back and flames between
    for k in range(16):
        t = k / 15; y = -0.22 + 0.84 * t
        for s in (1, -1):
            h_ = sk.cast(V((0.2 * s * (1 - 0.4 * t), y, 3)), -Z)
            if h_: ball(bits, h_[0] - h_[1] * 0.02, 0.05 * R.uniform(0.8, 1.25), FIRE, h_[2], (1, 1.5, 0.8), seg=7, rings=5, g=0.3)
    for k in range(17):
        t = (k + 0.5) / 17; y = -0.18 + 0.78 * t; x = (0.0, 0.1, -0.09)[k % 3] * (1 - 0.4 * t); mid = sk.cast(V((x, y, 3)), -Z)
        if mid: horn(mid[0] - Z * 0.06, V((x * 1.6 + R.uniform(-0.12, 0.12), 0.55, 1)), (0.36 - 0.12 * t) * R.uniform(0.65, 1.35), 0.095, mid[2], FIRE, V((R.uniform(-0.5, 0.5), R.uniform(0.1, 0.9), 0)), sides=6, flat=0.75, prof=(0.7, 1.0, 1.05, 0.8, 0.5, 0.22, 0.0))
if FORM == 'hatchling':
    draw_in(lambda p: V((p.x * 0.82, p.y * 0.55 if p.y < 0.17 or p.z < 0.6 else 0.094 + (p.y - 0.17) * 0.26, p.z * 0.76)), 0.66,
            {'Shoulders': ((0, -0.28, 0.86), (0, -0.31, 1.0)), 'Neck': ((0, -0.31, 1.0), (0, -0.36, 1.16)), 'Head': ((0, -0.36, 1.16), (0, -0.7, 1.16)), 'Jaw': ((0, -0.42, 1.1), (0, -0.7, 1.08))}, ('Torso', 'Shoulders', 'Neck', 'Head'))
    for act in bpy.data.actions:   # (its mouth all but shut)
        for f in act.layers[0].strips[0].channelbags[0].fcurves:
            if f.data_path == 'pose.bones["Jaw"].rotation_quaternion' and f.array_index:
                for p in f.keyframe_points: p.co[1] *= 0.3; p.handle_left[1] *= 0.3; p.handle_right[1] *= 0.3
    hd = Head((0, -0.36, 1.2), (0, -1, -0.02), 1.0); HW, JW = [('Head', 1.0)], [('Jaw', 1.0)]
    def fill(mb):
        blob(mb, V((0, -0.05, 0.75)), 0.2, 0.95, 1.3, 1.0); blob(mb, V((0, -0.25, 0.82)), 0.17, 0.95, 1.0, 1.1); tube(mb, (0, 0.08, 0.78), (0, 0.64, 0.84), 0.165, 0.028, 9); tube(mb, (0, -0.25, 0.9), (0, -0.36, 1.12), 0.14, 0.17, 5)
        blob(mb, hd(0.08, 0, 0.13), 0.235, 0.95, 1.0, 1.0, hd.Q); blob(mb, hd(0.34, 0, 0.17), 0.235, 0.92, 1.15, 0.98, hd.Q)
        for s in (1, -1):
            for q, u, rr in ((0.42, 0.26, 0.12), (0.62, 0.26, 0.12), (0.8, 0.22, 0.11), (0.42, 0.06, 0.13), (0.62, 0.05, 0.13), (0.82, 0.05, 0.12)): blob(mb, hd(q, 0.095 * s, u), rr, 1.0, 1.2, 1.0, hd.Q)
            blob(mb, hd(0.24, 0.16 * s, 0.33), 0.09, 0.8, 1.7, 0.6, hd.Q); blob(mb, hd(0.05, 0.14 * s, -0.06), 0.13, 0.8, 1.0, 1.1, hd.Q)
            hip, kn, an = V((0.18 * s, -0.03, 0.66)), V((0.235 * s, 0.1, 0.34)), V((0.235 * s, 0.03, 0.09)); blob(mb, V((0.14 * s, -0.02, 0.66)), 0.14, 0.8, 1.15, 1.25); tube(mb, hip, kn, 0.115, 0.066); tube(mb, kn, an, 0.062, 0.07); tube(mb, an, an + V((0, -0.13, -0.03)), 0.085, 0.08)
            sh, el, wr = V((0.13 * s, -0.34, 0.75)), V((0.17 * s, -0.4, 0.62)), V((0.14 * s, -0.52, 0.575)); tube(mb, sh, el, 0.06, 0.046); tube(mb, el, wr, 0.046, 0.04); blob(mb, wr + V((0, -0.04, -0.03)), 0.053, 0.8, 1.2, 1.0)
    body = flesh('hatchling_body', fill, 0.017, 2700)
    def jaw(mb): tube(mb, hd(0.02, 0, -0.115), hd(0.4, 0, -0.13), 0.14, 0.13, 5, 1.3); tube(mb, hd(0.4, 0, -0.13), hd(0.86, 0, -0.1), 0.13, 0.1, 5, 1.55)
    jw = flesh('hatchling_jaw', jaw, 0.017, 600, 'Jaw'); parts = [body, jw]; sk = Skin([body])
    ball(bits, hd(0.48, 0, -0.055), 0.16, MOUTH, HW, (1.0, 2.45, 0.36), hd.Q, 14, 6)
    for k in range(33):   # a tight fence of small teeth all round, shut between its lips
        a = -1 + 2 * k / 32; t = min(1, (1 - abs(a)) / 0.8); sd = 1 if a > 0 else -1; fr = 0.2 + 0.72 * t; x = (0.196 if t < 1 else 0.196 * abs(a) / 0.2) * (1 - 0.1 * max(0, t - 0.6) / 0.4) * sd
        horn(hd(fr, x, -0.02), -hd.U, 0.052, 0.021, HW, TOOTH, sides=4, prof=(1, 1, 0.55)); horn(hd(fr - 0.02, x * 0.97, -0.085), hd.U, 0.032, 0.019, JW, TOOTH, sides=4, prof=(1, 0.9, 0.3))
    horn(hd(0.78, 0, 0.29), hd.U * 1.0 + hd.F * 0.2, 0.47, 0.115, HW, HORN, -hd.F * 0.42, sides=10, flat=1.15, prof=(1, 0.93, 0.8, 0.62, 0.42, 0.22, 0.0)); horn(hd(0.52, 0, 0.33), hd.U + hd.F * 0.05, 0.2, 0.06, HW, HORN, -hd.F * 0.35, sides=8)
    for s in (1, -1):
        h = sk.cast(hd(0.24, 1.0 * s, 0.24), -hd.X * s); eye(h[0] - h[1] * 0.02, h[1] * 0.75 + hd.F * 0.35 + X * s * 0.3, 0.115, HW, slit=True, lid=1.15, squash=0.78)
        h = sk.cast(hd(0.72, 0.17 * s, 1), -hd.U + hd.X * -0.2 * s); ball(bits, hd(0.8, 0.185 * s, 0.22), 0.035, PUPIL, HW, (0.6, 1.2, 0.9), hd.Q, 8, 5)
        sd = 'L' if s > 0 else 'R'; fw, lw, aw = [(f'BackFoot.{sd}', 1.0)], [(f'BackLowLeg.{sd}', 1.0)], [(f'FrontFoot.{sd}', 1.0)]
        for a, ln in ((-0.6, 0.2), (0.0, 0.25), (0.6, 0.2)): b = V((0.235 * s + a * 0.11, -0.1 + 0.03 * abs(a), 0.07)); d = V((a * 0.6, -1, 0.12)); path(bits, curve(b, d, ln, V((0, 0, -0.75)), 6), [0.05, 0.062, 0.058, 0.045, 0.024, 0.0], X, CLAW, fw, sides=7)
        horn(V((0.175 * s, 0.0, 0.14)), V((-0.2 * s, -1, 0.6)), 0.14, 0.036, fw, CLAW, V((0, 0, -0.8)))   # the sickle one, raised
        for a in (-1, 0, 1): horn(V((0.14 * s + a * 0.03, -0.6, 0.545)), V((a * 0.25, -0.7, -0.8)), 0.12, 0.022, aw, CLAW, V((0, 0.4, 0)), sides=5)
        for (p, d, r, w) in (((0.235 * s, 0.065, 0.22), (0, 0.22, 1), 0.074, lw), ((0.155 * s, -0.46, 0.6), (-0.25 * s, -1, -0.35), 0.052, [(f'FrontLowLeg.{sd}', 1.0)])):   # wraps
            for k in (-1, 0, 1): K.lathe(bits, V(p) + V(d).normalized() * 0.026 * k, V(d), [(-0.017, r * 0.9), (-0.012, r * 1.08), (0.012, r * 1.08), (0.017, r * 0.9)], STRAP, w[0][0], 10)
        for (p, d, ln, w) in (((0.27 * s, 0.13, 0.24), (0.25 * s, 0.75, 0.75), 0.26, lw), ((0.2 * s, -0.4, 0.65), (0.3 * s, 0.9, 0.15), 0.19, [(f'FrontUpLeg.{sd}', 1.0)])): horn(p, d, ln, 0.042, w, LEAF, V((0, 0.1, 0.25)), sides=6, flat=0.25, prof=(0.3, 1, 0.9, 0.55, 0.0))
    for a in range(0, 360, 24):   # beads on a cord round its neck, hung to the breast
        q = rad(a); o = V((0, -0.28, 0.94)); d = V((math.sin(q), -math.cos(q) * 0.8, -0.42 * math.cos(q) + 0.18)); h = sk.cast(o + d.normalized(), -d); h and ball(bits, h[0], 0.024, LEAF if (a // 24) % 3 else TOOTH, h[2], seg=7, rings=5)
if FORM == 'toothy':
    draw_in(lambda p: V((p.x * 0.7, p.y * 0.72 if p.y < 0.5 else 0.36 + (p.y - 0.5) * 0.42, p.z * 1.35)), 0.8, {'head': ((0, -0.62, 0.6), (0, -1.2, 0.5)), 'jaw': ((0, -0.68, 0.44), (0, -1.25, 0.36))})
    hd = Head((0, -0.62, 0.6), (0, -1, -0.1), 1.0); HW, JW = [('head', 1.0)], [('jaw', 1.0)]; LEG = [('upperarm', -0.4), ('midarm', 0.02), ('thigh', 0.42)]
    def fill(mb):
        blob(mb, V((0, 0.34, 0.6)), 0.31, 1.12, 1.0, 0.98); blob(mb, V((0, 0.0, 0.62)), 0.33, 1.15, 1.2, 1.02); blob(mb, V((0, -0.36, 0.6)), 0.32, 1.12, 1.0, 1.0); tube(mb, (0, 0.45, 0.62), (0, 1.35, 0.14), 0.27, 0.035, 9, 1.0)
        blob(mb, hd(0.0, 0, 0.04), 0.31, 1.1, 1.05, 1.0, hd.Q); blob(mb, hd(0.22, 0, 0.08), 0.26, 1.15, 1.1, 0.95, hd.Q); tube(mb, hd(0.35, 0, 0.02), hd(0.72, 0, -0.01), 0.185, 0.125, 5, 1.3)
        for s in (1, -1):
            blob(mb, hd(0.78, 0.085 * s, 0.07), 0.12, 1.0, 1.0, 1.0, hd.Q); blob(mb, hd(0.24, 0.17 * s, 0.24), 0.13, 0.9, 1.1, 1.0, hd.Q); blob(mb, hd(0.06, 0.24 * s, -0.12), 0.18, 0.8, 1.1, 0.9, hd.Q)
            for n, y in LEG: a, k, w, t = K.seg(f'{n}.{"L" if s > 0 else "R"}')[0], K.seg({'upperarm': 'forearm', 'midarm': 'midfore', 'thigh': 'shin'}[n] + ('.L' if s > 0 else '.R'))[0], None, None; blob(mb, V((0.31 * s, y, 0.5)), 0.18, 0.85, 1.0, 1.15); tube(mb, (0.36 * s, y, 0.44), (0.42 * s, y - 0.03, 0.12), 0.13, 0.095); blob(mb, V((0.43 * s, y - 0.09, 0.075)), 0.1, 1.1, 1.25, 0.65)
    body = flesh('toothy_body', fill, 0.019, 2800)
    def jaw(mb): tube(mb, hd(0.0, 0, -0.2), hd(0.4, 0, -0.33), 0.18, 0.14, 5, 1.4); tube(mb, hd(0.4, 0, -0.33), hd(0.8, 0, -0.36), 0.14, 0.105, 5, 1.5)
    jw = flesh('toothy_jaw', jaw, 0.019, 600, 'jaw'); parts = [body, jw]; sk = Skin([body])
    ball(bits, hd(0.42, 0, -0.14), 0.17, MOUTH, HW, (1.15, 2.0, 0.45), hd.Q, 14, 6); path(bits, [hd(q, 0, u) for q, u in ((0.1, -0.16), (0.35, -0.21), (0.6, -0.245), (0.86, -0.27))], [0.13, 0.19, 0.17, 0.09], hd.U, MOUTH, JW, 0.4, 10)
    for s in (1, -1):
        h = sk.cast(hd(0.27, 1.2 * s, 0.14), -hd.X * s); eye(h[0] - h[1] * 0.03, h[1] * 0.7 + hd.F * 0.5 + X * s * 0.35, 0.135, HW, slit=False, lid=0.55, squash=1.0)
        horn(hd(0.55, 0.225 * s, -0.3), hd.U + hd.F * 0.2 + hd.X * s * 0.14, 0.46, 0.055, JW, TOOTH, -hd.F * 0.3); horn(hd(0.76, 0.14 * s, -0.27), hd.U, 0.09, 0.03, JW, TOOTH); horn(hd(0.42, 0.2 * s, -0.22), hd.U, 0.1, 0.032, JW, TOOTH); horn(hd(0.62, 0.17 * s, -0.08), -hd.U, 0.1, 0.032, HW, TOOTH)
        ball(bits, hd(0.88, 0.085 * s, 0.11), 0.03, PUPIL, HW, seg=8, rings=5)
        for n, y in LEG: claws((0.43 * s, y - 0.19, 0.065), (0, -1, -0.05), 3, 0.07, 0.11, 0.036, [({'upperarm': 'fingers', 'midarm': 'midfingers', 'thigh': 'toe'}[n] + ('.L' if s > 0 else '.R'), 1.0)])
if FORM == 'bananas':
    hd = Head((0, -0.42, 1.06), (0, -1, -0.12), 1.0); HW = [('head', 1.0)]
    def fill(mb):
        blob(mb, V((0, 0.03, 0.42)), 0.2, 1.08, 1.0, 0.95); blob(mb, V((0, -0.08, 0.62)), 0.215, 1.1, 1.05, 1.1); blob(mb, V((0, -0.24, 0.84)), 0.23, 1.15, 0.95, 1.0); blob(mb, V((0, -0.33, 1.0)), 0.16, 1.1, 1, 1)
        blob(mb, V((0, -0.44, 1.33)), 0.255, 1.0, 1.0, 1.02); blob(mb, V((0, -0.55, 1.2)), 0.2, 1.05, 0.9, 1.0); blob(mb, V((0, -0.68, 1.09)), 0.165, 1.2, 0.9, 1.0); blob(mb, V((0, -0.6, 1.0)), 0.12, 1.15, 0.9, 0.8); blob(mb, V((0, -0.64, 1.335)), 0.075, 2.4, 0.8, 0.7)
        for s in (1, -1):
            blob(mb, V((0.23 * s, -0.27, 0.94)), 0.15); tube(mb, (0.26 * s, -0.27, 0.955), (0.52 * s, -0.27, 0.955), 0.115, 0.09); tube(mb, (0.52 * s, -0.27, 0.955), (0.88 * s, -0.28, 0.94), 0.1, 0.105); blob(mb, V((1.0 * s, -0.28, 0.94)), 0.105, 1.1, 1.05, 0.7)
            for k in range(4): y = -0.375 + 0.063 * k; tube(mb, (1.04 * s, y, 0.94), (1.2 * s, y, 0.915), 0.042, 0.036, 4)
            tube(mb, (0.97 * s, -0.37, 0.93), (1.06 * s, -0.45, 0.9), 0.038, 0.032, 4)
            blob(mb, V((0.17 * s, 0.0, 0.42)), 0.15); tube(mb, (0.18 * s, 0, 0.4), (0.18 * s, 0.0, 0.14), 0.125, 0.09); tube(mb, (0.18 * s, 0.03, 0.07), (0.19 * s, -0.16, 0.055), 0.08, 0.075)
            for k in range(4): tube(mb, (0.19 * s + (k - 1.5) * 0.05, -0.2, 0.05), (0.19 * s + (k - 1.5) * 0.062, -0.3 + 0.02 * abs(k - 1.5), 0.04), 0.038, 0.033, 4)
    body = flesh('bananas_body', fill, 0.016, 3600); sk = Skin([body]); parts = [body]
    h = sk.cast(V((0, -3, 1.04)), Y)[0]; ball(bits, h + Y * 0.01, 0.1, MOUTH, HW, (1.15, 0.32, 0.5), None, 14, 7)
    for x, dz in ((-0.04, 0.034), (0.035, 0.036), (-0.055, -0.03), (0.0, -0.036), (0.05, -0.03)): ball(bits, h + V((x, -0.018, dz)), 0.014, TOOTH, HW, (1.2, 0.5, 0.9), seg=8, rings=5)
    for s in (1, -1):
        h = sk.cast(V((0.092 * s, -2, 1.26)), Y); eye(h[0] - h[1] * 0.012, h[1] + V((0, -1, 0)), 0.062, HW, lid=0.5, squash=0.9); h = sk.cast(V((0.034 * s, -3, 1.16)), Y); ball(bits, h[0], 0.02, PUPIL, HW, (1.3, 0.4, 0.8), seg=8, rings=5)
        c = V((0.285 * s, -0.42, 1.27)); q = Z.rotation_difference(V((0.55 * s, -0.8, 0)).normalized()); ball(bits, c, 0.13, SKIN, HW, (0.95, 1.05, 0.32), q, 14, 7); ball(bits, c + V((0.55 * s, -0.8, 0)).normalized() * 0.03, 0.088, EAR, HW, (0.9, 1.05, 0.28), q, 12, 6)
    for k in range(7): a = TAU * k / 7; lock(bits, V((math.sin(a) * 0.025, -0.42 + math.cos(a) * 0.025, 1.565)), V((math.sin(a) * 0.35, math.cos(a) * 0.35 + 0.15, 1)), 0.17 * R.uniform(0.7, 1.2), 0.02, V((0, 0.4, 0)), HAIR, HW)
if FORM == 'monkey':
    HW = [('head', 1.0)]; HD = V((0, -0.46, 1.17)); CLOTH, TASSEL = IRON, STRAP
    def fill(mb):
        blob(mb, V((0, 0.03, 0.42)), 0.19, 1.05, 1.0, 0.95); blob(mb, V((0, -0.08, 0.62)), 0.205, 1.1, 1.05, 1.1); blob(mb, V((0, -0.24, 0.84)), 0.24, 1.2, 0.95, 1.0); blob(mb, V((0, -0.33, 1.0)), 0.16, 1.1, 1, 1)
        blob(mb, HD + V((0, 0.03, 0.08)), 0.2, 1.05, 1.0, 1.0); blob(mb, HD + V((0, -0.09, 0.0)), 0.17, 1.1, 0.85, 1.0); blob(mb, HD + V((0, -0.17, 0.075)), 0.06, 2.4, 0.8, 0.7); blob(mb, HD + V((0, -0.2, -0.055)), 0.115, 1.12, 0.95, 1.0); blob(mb, HD + V((0, -0.21, -0.15)), 0.1, 1.45, 0.95, 0.75); blob(mb, HD + V((0, -0.2, 0.0)), 0.05, 0.9, 1.0, 1.7)
        for s in (1, -1):
            blob(mb, HD + V((0.15 * s, -0.02, -0.06)), 0.115, 0.9, 0.9, 1.25)
            blob(mb, V((0.23 * s, -0.27, 0.94)), 0.15); tube(mb, (0.26 * s, -0.27, 0.955), (0.52 * s, -0.27, 0.955), 0.115, 0.085); tube(mb, (0.52 * s, -0.27, 0.955), (0.88 * s, -0.28, 0.94), 0.105, 0.1); blob(mb, V((1.0 * s, -0.28, 0.94)), 0.105, 1.1, 1.05, 0.7)
            for k in range(4): y = -0.375 + 0.063 * k; tube(mb, (1.04 * s, y, 0.94), (1.22 * s, y, 0.915), 0.042, 0.034, 4)
            tube(mb, (0.97 * s, -0.37, 0.93), (1.06 * s, -0.45, 0.9), 0.038, 0.032, 4)
            blob(mb, V((0.17 * s, 0.0, 0.42)), 0.15); tube(mb, (0.18 * s, 0, 0.4), (0.18 * s, 0.0, 0.14), 0.12, 0.085); tube(mb, (0.18 * s, 0.03, 0.07), (0.19 * s, -0.16, 0.055), 0.08, 0.075)
            for k in range(4): tube(mb, (0.19 * s + (k - 1.5) * 0.05, -0.2, 0.05), (0.19 * s + (k - 1.5) * 0.066, -0.33 + 0.02 * abs(k - 1.5), 0.04), 0.038, 0.032, 4)
    body = flesh('monkey_body', fill, 0.016, 3400); sk = Skin([body]); parts = [body]
    h = sk.cast(HD + V((0, -3, -0.12)), Y)[0]; ball(bits, h + Y * 0.012, 0.1, MOUTH, HW, (1.25, 0.32, 0.52), None, 14, 7)                       # a great grin, gappy teeth in it
    for i, x in enumerate((-0.075, -0.03, 0.02, 0.07)): ball(bits, h + V((x, -0.014 + 1.2 * x * x, 0.032 - 2 * x * x)), 0.022, TOOTH, HW, (1.0, 0.5, 1.15), seg=8, rings=5)
    for i, x in enumerate((-0.06, 0.035)): ball(bits, h + V((x, -0.012, -0.034)), 0.02, TOOTH, HW, (1.05, 0.5, 1.0), seg=8, rings=5)
    for s in (1, -1):
        h = sk.cast(HD + V((0.072 * s, -2, 0.045)), Y); eye(h[0] - h[1] * 0.006, h[1] + V((0, -1, 0)), 0.05, HW, lid=0.35, squash=1.0); h = sk.cast(HD + V((0.03 * s, -3, -0.055)), Y); ball(bits, h[0], 0.015, PUPIL, HW, (1.0, 0.4, 1.4), seg=8, rings=5)
        c = HD + V((0.235 * s, 0.0, 0.06)); d = V((0.85 * s, -0.35, 0.45)).normalized(); horn(c - d * 0.04, d, 0.2, 0.085, HW, SKIN, V((0, 0.1, 0.35)), Y, 0.4, prof=(0.7, 1.0, 1.0, 0.75, 0.4, 0.0)); horn(c - d * 0.02 + V((0, -0.022, 0)), d, 0.15, 0.055, HW, EAR, V((0, 0.1, 0.35)), Y, 0.4, prof=(0.7, 1.0, 1.0, 0.75, 0.4, 0.0))
        for k in range(8):           # the pale ruff round its face
            a = rad(20 + 17 * k); d = V((math.sin(a) * s, 0, math.cos(a))); h = sk.cast(HD + V((0, -0.1, -0.02)) + d * 2, -d); lock(bits, h[0] - d * 0.05, d * 0.6 + V((0, -0.05, -0.6)), 0.17, 0.07, V((0, 0.1, -0.3)), HAIR, HW)
    for k in range(6): a = TAU * k / 6; lock(bits, HD + V((math.sin(a) * 0.1, 0.03 + math.cos(a) * 0.1, 0.25)), V((math.sin(a), math.cos(a), 0.3)), 0.12, 0.035, V((0, 0, -0.4)), SKIN, HW)
    F0, up_ = HD + V((0, 0.03, 0.25)), V((0.03, 0.06, 1)).normalized(); path(bits, [F0 + up_ * t for t in (0, 0.0, 0.03, 0.13, 0.23, 0.235)], [0.02, 0.135, 0.136, 0.12, 0.104, 0.02], X, CLOTH, HW, sides=16)                # the fez
    T_ = F0 + up_ * 0.24; path(bits, [T_, T_ + V((0.07, -0.03, 0.012)), T_ + V((0.112, -0.05, -0.02)), T_ + V((0.13, -0.055, -0.1))], [0.01, 0.009, 0.009, 0.01], X, TASSEL, HW, sides=5); horn(T_ + V((0.13, -0.055, -0.09)), V((0.02, 0, -1)), 0.08, 0.02, HW, TASSEL)
if FORM == 'oozeling':
    fr = lambda a: 1 + 0.1 * math.sin(3 * a + 0.5) + 0.07 * math.sin(7 * a + 1.2) + 0.05 * math.sin(11 * a)
    vs, fs, gs, ws = [], [], [], []; N = 44; prof = [(1.02, 0.0), (0.99, 0.05), (0.93, 0.075), (0.87, 0.1), (0.815, 0.15), (0.775, 0.22), (0.745, 0.34), (0.69, 0.47), (0.6, 0.6), (0.47, 0.71), (0.31, 0.785), (0.15, 0.82)]
    for i, (r, z) in enumerate(prof):
        k = min(1, max(0, (i - 0) / 4)); k = 1 - k
        for a in range(N): q = TAU * a / N; w = 1 + (fr(q) - 1) * (k * 1.5) + 0.012 * math.sin(9 * q) * (i in (4, 5)); vs.append(V((math.sin(q) * r * w * 0.8, -math.cos(q) * r * w * 0.92 + 0.02, z * (0.98 - 0.0 * i)))); gs.append(i / len(prof)); ws.append([('front', 0.8), ('base', 0.2)] if i < 4 and math.cos(q) > 0.3 else [('back', 0.8), ('base', 0.2)] if i < 4 and math.cos(q) < -0.3 else [('base', 1.0)] if i < 4 else [('body0', 1 - (z - 0.13) / 0.7), ('body1', (z - 0.13) / 0.7)])
    vs.append(V((0, 0.02, 0.83))); gs.append(1.0); ws.append([('body1', 1.0)])
    for i in range(len(prof) - 1): fs += [(i * N + a, i * N + (a + 1) % N, (i + 1) * N + (a + 1) % N, (i + 1) * N + a) for a in range(N)]
    fs += [((len(prof) - 1) * N + a, (len(prof) - 1) * N + (a + 1) % N, len(prof) * N) for a in range(N)]
    dome = Part('ooze_dome'); dome.add(vs, fs, SKIN, gs, ws); body = dome.build(); sk = Skin([body]); parts = [body]; BUB = []
    for az, el, r in ((22, 16, 0.25), (-20, 34, 0.18), (-55, 8, 0.15), (34, 52, 0.11), (-62, 44, 0.07), (80, 28, 0.2), (128, 34, 0.16), (165, 12, 0.22), (-105, 26, 0.2), (-145, 42, 0.14)):
        d = V((math.sin(rad(az)) * math.cos(rad(el)), -math.cos(rad(az)) * math.cos(rad(el)), math.sin(rad(el)))); h = sk.cast(V((0, 0.02, 0.2)) + d * 3, -d); BUB.append((h[0], h[1], r)); ball(bits, h[0] - h[1] * r * 0.72, r, EAR, h[2], seg=20, rings=12)
    for az, q, r in ((60, 0.9, 0.06), (-75, 0.93, 0.05), (165, 0.9, 0.06), (-20, 0.95, 0.045)): ball(bits, V((math.sin(rad(az)) * q * 0.8, -math.cos(rad(az)) * q * 0.92, 0.07)), r, EAR, [('base', 1.0)], (1, 1, 0.8), seg=12, rings=7)
parts.append(bits.build()); print('TRIS', [K.tris(o) for o in parts])

# ---- Paint -----------------------------------------------------------------------------------------------------------
K.POS = 0.3; K.RES = 1024; K.AO_DIST = 0.12
B = K.bake(parts); pid, g, pos, nrm, ao = B['pid'], B['grad'][..., None], B['pos'], B['nrm'], B['ao'][..., None]
if rig.matrix_world != Matrix.Identity(4) and FORM != 'hatchling': pass
x, y, z = pos[..., 0:1], pos[..., 1:2], pos[..., 2:3]; up = nrm[..., 2:3]; ax_ = np.abs(x); one = np.ones_like(pos)
n1, n2, n3 = fbm(pos, 3.0, 3, 1)[..., None], fbm(pos, 9.0, 3, 2)[..., None], fbm(pos, 22.0, 2, 3)[..., None]; st = np.clip((n2 - 0.5) * 2.4, -1, 1); npv = lambda v: np.array(tuple(v), np.float32)
def around(H, col, cen, r0, r1, c, k=1.0): return mix(col, c, ss(r1, r0, np.linalg.norm(pos - npv(cen), axis=-1)[..., None]) * k)
def lay(col, table):
    for k, c in table.items(): col = np.where((pid == k)[..., None], c * one, col)
    return col
band = lambda ph, w: ss(w, w + 0.25, np.sin(ph))
def paint(P=None):
    if FORM == 'pig':
        gold, deep, pale = rgb(250, 160, 18), rgb(222, 92, 8), rgb(255, 192, 58); f = -(y + 0.74); col = mix(gold, pale, ss(0.1, 0.9, up) * 0.55 + 0.2 * (n1 - 0.5)); col = mix(col, deep, ss(-0.1, -0.9, up) * 0.45 + ss(0.42, 0.1, z) * 0.85); col = mix(col, deep, ss(0.38, 0.6, f) * 0.35) * (1 + 0.05 * st)
        for s in (1, -1): col = around(None, col, hd(0.36, 0.29 * s, 0.13), 0.05, 0.13, rgb(190, 92, 20), 0.6)
        return lay(col, {EAR: mix(deep, gold, ss(0.0, 0.5, g)) * (0.8 + 0.2 * (up > 0)), NOSE: mix(rgb(238, 134, 40), rgb(255, 176, 74), ss(-0.3, 0.8, up)), CLAW: rgb(212, 92, 14), EYE: rgb(118, 62, 18), PUPIL: rgb(60, 26, 10), SHINE: rgb(255, 250, 230)})
    if FORM == 'cub':
        col = mix(rgb(196, 212, 240), rgb(250, 252, 255), np.clip(0.72 + 0.35 * up + 0.35 * st * 0.5, 0, 1)); hair = fbm(pos * np.array([1.3, 0.9, 0.3], np.float32), 34, 2, 8)[..., None]; col = col * (0.93 + 0.13 * hair)
        for s in (1, -1): col = around(None, col, hd(0.38, 0.17 * s, 0.1), 0.04, 0.12, rgb(120, 132, 170), 0.65)
        return lay(col, {EAR: rgb(150, 160, 196) * (0.85 + 0.3 * n2), NOSE: rgb(44, 48, 74) * (0.85 + 0.35 * ss(0, 1, up)), EYE: rgb(56, 74, 120), PUPIL: rgb(14, 16, 28), SHINE: rgb(255, 255, 255)})
    if FORM == 'corepup':
        c = K.cells(pos * np.array([1, 0.8, 1.2], np.float32) + 0.1 * (n1 - 0.5), 5.0, 5); rock = mix(rgb(24, 18, 20), rgb(92, 74, 74), np.clip(ss(0.0, 0.06, c) * (0.25 + 0.55 * ss(-0.2, 1.0, up) + 0.45 * st), 0, 1)); hot = rgb(230, 76, 14)
        heat = np.clip(ss(0.2, -0.75, up) * 0.5 + ss(0.42, 0.1, z) * 0.7 + ss(0.52, 0.66, n1) * 0.7, 0, 1); col = mix(rock, hot, ss(0.02, 0.0, c) * heat); col = mix(col, rgb(180, 56, 16), heat * 0.6 * ss(0.52, 0.42, n2))
        back = ss(0.26, 0.16, ax_) * ss(0.2, 0.7, up) * ss(-0.32, -0.2, y) * ss(0.7, 0.55, y); col = mix(col, mix(rgb(240, 90, 16), rgb(255, 200, 70), n2), back * 0.95)
        for h in hds:
            for q in (1, -1): col = around(None, col, h(0.36, 0.24 * q, 0.12), 0.09, 0.17, rgb(200, 70, 16), 0.7)
        iron = mix(rgb(50, 60, 88), rgb(128, 146, 184), np.clip(0.4 + 0.4 * up + 0.5 * st * 0.6, 0, 1)); iron = mix(iron, rgb(178, 194, 222), ss(0.8, 0.95, g) * 0.6); fl = mix(mix(rgb(196, 36, 4), rgb(240, 96, 6), ss(0, 0.45, g)), rgb(255, 176, 30), ss(0.4, 0.95, g))
        return lay(col, {EYE: rgb(250, 164, 0), MOUTH: mix(rgb(206, 44, 4), rgb(240, 110, 8), n1), TOOTH: mix(rgb(150, 128, 112), rgb(240, 232, 220), ss(0, 0.5, g)), CLAW: mix(rgb(40, 40, 50), rgb(130, 134, 150), g), IRON: iron, HORN: mix(rgb(120, 84, 48), rgb(232, 194, 134), ss(0, 0.8, g)), FIRE: fl})
    if FORM == 'hatchling':
        f = -(y + 0.36); head = ss(1.0, 1.08, z) * ss(-0.22, -0.3, y); onhead = np.where((pid == SKIN)[..., None], head, 0)
        col = mix(P['main'], P['dark'], ss(0.35, 1.0, up + (n1 - 0.5) * 0.8) * 0.55); belly = ss(0.05, -0.75, up + (n1 - 0.5) * 0.3) * (1 - 0.3 * head) ; col = mix(col, P['pale'], belly * 0.75)
        stripe = band(y * 46 + (n1 - 0.5) * 7 + z * 6, 0.25) * ss(0.66, 0.76, z + 0.05 * up) * (1 - head) * ss(-0.36, -0.28, y); col = mix(col, P['mark'], stripe * 0.9)
        col = mix(col, P['snout'], head * ss(0.3, 0.75, f) * 0.85); col = mix(col, P['pale'], head * ss(1.12, 1.0, z) * 0.6); wrinkle = (0.5 + 0.5 * np.sin((f * 0.6 + n1 * 0.5) * 60)) ** 3 * head * ss(1.3, 1.1, z) * 0.18; col = col * (1 - wrinkle) * (1 + 0.1 * st); col = mix(col, P['dark'], head * ss(0.62, 0.7, n2) * ss(1.35, 1.52, z) * 0.6)
        for s in (1, -1): col = around(None, col, hd(0.26, 0.22 * s, 0.24), 0.09, 0.17, P['dark'] * 0.55, 0.8)
        leaf = mix(P['leaf'] * 0.45, P['leaf'], np.clip(ss(0.02, 0.2, np.abs(np.sin(g * 26))) * 0.7 + 0.3, 0, 1))
        return lay(col, {EYE: P['eye'], PUPIL: rgb(16, 12, 10), SHINE: rgb(255, 255, 240), CLAW: mix(rgb(96, 70, 72), rgb(44, 30, 38), g), HORN: mix(rgb(74, 42, 48), rgb(188, 160, 156), ss(0.1, 1.0, g)) * (0.92 + 0.16 * n3), TOOTH: rgb(238, 226, 196) * (0.8 + 0.2 * ss(0, 0.6, g)), MOUTH: rgb(126, 30, 30), STRAP: mix(rgb(120, 84, 48), rgb(212, 174, 116), ss(0.2, 0.8, n3)), LEAF: leaf})
    if FORM == 'toothy':
        yel, mid, dark = rgb(200, 184, 44), rgb(126, 108, 26), rgb(84, 46, 20); col = mix(mid, yel, np.clip(0.55 + 0.5 * st * 0.4 + 0.4 * up, 0, 1)); T_ = ss(0.36, 0.6, y)
        ph = np.where(y > 0.42, y * 40, y * 24) + (n1 - 0.5) * 2.2; s_ = np.sin(ph); lowz = np.where(y > 0.42, 0.62 - (y - 0.42) * 0.52, 0.64 + 0.06 * np.sin(y * 9)); on = ss(lowz - 0.03, lowz + 0.03, z) * ss(-0.72, -0.62, y); pl = ss(-0.15, 0.05, s_) * on; rim = ss(-0.32, -0.15, s_) * on
        col = mix(col, rgb(218, 206, 80), rim * 0.8); col = mix(col, mix(dark, rgb(176, 112, 36), ss(0.3, 0.95, s_)), pl)
        col = mix(col, rgb(150, 116, 112), ss(-0.45, -0.85, up) * ss(-0.9, -0.6, y) * ss(0.2, 0.3, z) * 0.8); col = mix(col, rgb(112, 84, 34), ss(0.3, 0.14, z) * 0.75)
        for s in (1, -1):
            for yy in (-0.4, 0.02, 0.42): col = around(None, col, (0.46 * s, yy - 0.02, 0.58), 0.02, 0.09, rgb(252, 246, 130), 0.85)
            col = around(None, col, hd(0.27, 0.32 * s, 0.14), 0.11, 0.18, rgb(92, 78, 22), 0.55)
        return lay(col, {EYE: rgb(250, 240, 200), PUPIL: rgb(74, 30, 48), SHINE: rgb(255, 255, 250), CLAW: mix(rgb(70, 52, 36), rgb(34, 26, 24), g), TOOTH: mix(rgb(196, 170, 110), rgb(250, 240, 210), ss(0, 0.6, g)), MOUTH: mix(rgb(186, 50, 16), rgb(255, 126, 40), ss(-0.6, 0.8, up))})
    if FORM == 'monkey':
        fur, lo, hi, face_ = rgb(92, 86, 42), rgb(44, 40, 22), rgb(140, 132, 72), rgb(214, 158, 104); hair = fbm(pos * np.array([1.3, 1.3, 0.35], np.float32), 36, 2, 8)[..., None] * 1.4 - 0.2; col = mix(lo, fur, np.clip(0.5 + 0.35 * up + 0.35 * (hair - 0.5) + 0.3 * st, 0, 1)); col = mix(col, hi, ss(0.4, 1.0, up) * 0.35)
        q = pos - npv(HD); fx, fz = np.abs(q[..., 0:1]), q[..., 2:3]; front = ss(-0.02, -0.1, q[..., 1:2])
        col = mix(col, face_ * (0.9 + 0.2 * n2), front * ss(1.12, 0.92, np.sqrt((fx / 0.155) ** 2 + ((fz + 0.04) / 0.2) ** 2))); col = mix(col, hi * 1.15, front * ss(0.1, 0.14, fz) * ss(0.2, 0.1, fx) * 0.5)
        col = mix(col, rgb(236, 196, 150), front * np.exp(-(((fz + 0.13) / 0.06) ** 2 + (fx / 0.12) ** 2)) * 0.6); col = mix(col, rgb(150, 92, 58), front * np.exp(-(((fx - 0.05) / 0.012) ** 2 + ((fz + 0.02) / 0.05) ** 2)) * 0.6)
        for s in (1, -1): col = mix(col, rgb(130, 76, 46), np.exp(-(((q[..., 0:1] - 0.072 * s) / 0.06) ** 2 + ((fz - 0.045) / 0.055) ** 2)) * front * 0.7)
        chest = ss(-0.1, -0.7, nrm[..., 1:2]) * ss(0.2, 0.1, ax_) * ss(0.45, 0.55, z) * ss(0.98, 0.9, z); col = mix(col, hi, chest * 0.6); col = mix(col, rgb(108, 84, 58), np.maximum(ss(1.0, 1.08, ax_) * (z > 0.8), ss(0.1, 0.05, z)) * 0.8)
        return lay(col, {EYE: mix(rgb(196, 232, 90), rgb(246, 248, 226), ss(0.022, 0.032, np.sqrt((fx - 0.072) ** 2 + (fz - 0.045) ** 2))), PUPIL: rgb(20, 14, 10), SHINE: rgb(255, 255, 255), EAR: rgb(180, 118, 82), MOUTH: rgb(80, 22, 24), TOOTH: rgb(246, 236, 206), HAIR: mix(rgb(122, 116, 66), rgb(206, 196, 140), ss(0.3, 0.75, n2)), IRON: mix(rgb(120, 14, 12), rgb(206, 38, 28), np.clip(0.5 + 0.5 * nrm[..., 0:1] + 0.3 * n1, 0, 1)), STRAP: rgb(236, 190, 70)})
    if FORM == 'bananas':
        fur, lo, sk_, hi = rgb(70, 64, 84), rgb(40, 36, 50), rgb(152, 146, 172), rgb(186, 180, 204); hair = fbm(pos * np.array([1.3, 1.3, 0.35], np.float32), 36, 2, 8)[..., None] * 1.4 - 0.2; col = mix(lo, fur, np.clip(0.5 + 0.35 * up + 0.35 * (hair - 0.5) + 0.3 * st, 0, 1))
        chest = ss(-0.1, -0.7, nrm[..., 1:2]) * ss(0.22, 0.12, ax_) * ss(0.45, 0.55, z) * ss(1.02, 0.95, z); col = mix(col, sk_ * (1 + 0.08 * st), chest * 0.9)
        face = ss(-0.56, -0.62, y) * ss(0.98, 1.0, z + 0.05) * ss(1.44, 1.36, z + ax_ * 0.4); col = mix(col, mix(sk_ * 0.72, hi, ss(-0.5, 0.7, up) * 0.6 + 0.3 * n2), face * 0.92); wr = (0.5 + 0.5 * np.sin(z * 120 + n2 * 6)) ** 4 * ss(1.33, 1.37, z) * ss(-0.5, -0.62, y); col = mix(col, lo, wr * 0.35)
        col = mix(col, sk_ * 0.75, ss(0.98, 1.06, ax_) * 0.85 * (z > 0.8)); col = mix(col, sk_ * 0.7, ss(0.1, 0.05, z) * 0.8)
        for s in (1, -1): col = around(None, col, (0.092 * s, -0.72, 1.26), 0.05, 0.09, lo, 0.7)
        fr_ = mix(rgb(84, 156, 230), rgb(236, 238, 244), ss(0.036, 0.042, np.minimum(np.abs(ax_ - 0.1), 9)  + np.abs(z - 1.26) * 0.0)); return lay(col, {EYE: fr_, PUPIL: rgb(10, 14, 30), SHINE: rgb(255, 255, 255), EAR: rgb(150, 126, 146) * (0.8 + 0.3 * n2), MOUTH: rgb(62, 18, 24), TOOTH: rgb(248, 244, 232), HAIR: rgb(30, 28, 34)})
    gr, dk, lt = rgb(12, 104, 36), rgb(2, 36, 16), rgb(76, 208, 104)
    col = mix(dk, gr, np.clip(0.25 + 0.75 * ss(-0.1, 1.0, up) + 0.3 * (n1 - 0.5), 0, 1)); col = mix(col, lt, np.exp(-((up - 0.72 + 0.12 * (n1 - 0.5)) / 0.1) ** 2) * ss(0.3, 0.5, z) * ss(0.2, 0.5, -nrm[..., 0:1]) * 0.75); fold = np.exp(-((z - 0.5 - 0.05 * np.sin(np.arctan2(x, y) * 5)) / 0.012) ** 2) * 0.55 + np.exp(-((z - 0.46 - 0.03 * np.sin(np.arctan2(x, y) * 4 + 1)) / 0.01) ** 2) * 0.35; col = mix(col, lt * 0.8, fold * ss(-1.0, 1.0, np.sin(np.arctan2(x, y) * 3)))
    rr = np.sqrt((x / 0.8) ** 2 + ((y - 0.02) / 0.92) ** 2); skirt = ss(0.16, 0.1, z); col = mix(col, mix(gr, lt, ss(0.3, 1.0, np.sin(rr * 24 + (n1 - 0.5) * 9)) * 0.5), skirt)
    d = np.full(z.shape, 9.0, np.float32); bub = one * 0
    for c, n, r in BUB:   # each bubble: glass, a thin bright rim, a crescent of light up to one side
        cc = c - n * r * 0.72; q = pos - npv(cc); ln = np.linalg.norm(q, axis=-1, keepdims=True); q = q / np.maximum(1e-4, ln); t = (q * npv(n)).sum(-1, keepdims=True); side = V((-0.45, 0, 0.75)); side = (side - n * side.dot(n)).normalized(); rho = np.sqrt(np.clip(1 - t * t, 0, 1)); lean = (q * npv(side)).sum(-1, keepdims=True)
        b_ = mix(gr * 1.05, gr * 0.62, ss(0.1, 0.6, rho)); b_ = mix(b_, lt, ss(0.56, 0.64, rho) * (0.45 + 0.55 * ss(-0.3, 0.4, lean))); b_ = mix(b_, rgb(196, 255, 204), ss(0.4, 0.46, rho) * ss(0.56, 0.5, rho) * ss(0.3, 0.44, lean)); bub = np.where(ln < r * 1.06, b_, bub)
    bub = np.where(bub.sum(-1, keepdims=True) < 0.01, mix(gr, lt, ss(0.3, 0.9, up)), bub); return lay(col, {EAR: bub, SHINE: rgb(240, 255, 240)})
if FORM == 'hatchling':
    c = lambda *a: dict(zip(('main', 'dark', 'snout', 'pale', 'mark', 'eye', 'leaf'), (rgb(*q) for q in a)))
    COATS = {'razormaw': c((236, 142, 44), (196, 92, 24), (240, 160, 62), (244, 190, 104), (60, 116, 104), (150, 214, 40), (24, 130, 92)), 'darting': c((228, 98, 34), (178, 58, 22), (240, 134, 58), (236, 156, 84), (72, 160, 150), (120, 210, 40), (24, 130, 104)),
             'deviate': c((132, 36, 78), (88, 24, 74), (168, 74, 56), (206, 124, 84), (92, 78, 140), (232, 210, 30), (22, 128, 92)), 'gundrak': c((64, 138, 156), (28, 44, 124), (96, 164, 150), (214, 190, 126), (30, 34, 118), (250, 196, 40), (170, 84, 30)),
             'leaping': c((44, 78, 76), (24, 42, 46), (88, 122, 108), (150, 160, 156), (108, 66, 60), (250, 176, 50), (66, 112, 60)), 'ravasaur': c((44, 134, 40), (18, 82, 30), (74, 146, 88), (176, 170, 116), (216, 120, 44), (248, 150, 30), (150, 84, 40)), 'razzashi': c((172, 28, 18), (110, 14, 14), (206, 84, 42), (206, 118, 76), (44, 60, 58), (64, 226, 214), (150, 40, 36))}
lit = (0.55 + 0.45 * np.clip(ao, 0, 1)) * (0.95 + 0.08 * up)
def save(c, n):
    c = np.where(np.isin(pid, (EYE, SHINE, FIRE) + tuple(GLOW))[..., None], c, c * lit); have = B['cover'].copy()   # (what lies between the patches takes its neighbours' colour, or seams show as specks)
    for _ in range(14):
        tot, cnt = np.zeros_like(c), np.zeros(have.shape, np.float32)
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)): h = np.roll(have, (a, b), (0, 1)); tot += np.roll(c, (a, b), (0, 1)) * h[..., None]; cnt += h
        new = ~have & (cnt > 0); c = np.where(new[..., None], tot / np.maximum(cnt, 1)[..., None], c); have |= new
    K.save_tex(c, f'{OUT}/{n}_texture.png', 512)
if COATS:
    for k, P in COATS.items(): save(paint(P), f'pet-{k}')
    save(paint(COATS['razormaw']), NAME)
else: save(paint(), NAME)
def mend(o, px=60.0):
    """Patches of the picture hardly bigger than its dots (they'd show a neighbour's colour as a speck) read the skin beside them instead."""
    me = o.data; uv = me.uv_layers.active.data; n = len(me.polygons); up_ = list(range(n)); seen, at = {}, {}
    def root(i):
        while up_[i] != i: up_[i] = up_[up_[i]]; i = up_[i]
        return i
    area = [abs(sum(uv[a].uv.x * uv[b].uv.y - uv[b].uv.x * uv[a].uv.y for a, b in zip(p.loop_indices, list(p.loop_indices)[1:] + [p.loop_start]))) / 2 * 512 * 512 for p in me.polygons]
    for p in me.polygons:
        L = list(p.loop_indices); K_ = [(me.loops[l].vertex_index, round(uv[l].uv.x, 5), round(uv[l].uv.y, 5)) for l in L]
        for a, b in zip(K_, K_[1:] + K_[:1]):
            e = tuple(sorted((a, b)))
            if e in seen: up_[root(p.index)] = root(seen[e])
            seen[e] = p.index
    tot = {}
    for i in range(n): tot[root(i)] = tot.get(root(i), 0) + area[i]
    for _ in range(3):
        for p in me.polygons:
            if tot[root(p.index)] >= px:
                for li in p.loop_indices: v = me.loops[li].vertex_index; at[v] = max(at.get(v, (0, None)), (area[p.index], tuple(sum((uv[l].uv for l in p.loop_indices), uv[li].uv * 0) / p.loop_total)))
        for p in me.polygons:
            if tot[root(p.index)] < px:
                c = max((at[v] for v in p.vertices if v in at), default=None)
                if c:
                    for li in p.loop_indices: uv[li].uv = c[1]
                    for v in p.vertices: at.setdefault(v, (0.001, c[1]))
for o in parts: mend(o)
K.materials(NAME, parts, f'{OUT}/{NAME}_texture.png', {'': (list(range(16)), 0, None)} if not GLOW else {'': ([i for i in range(16) if i not in GLOW], 0, None), '_glow': (list(GLOW), 0.6, None)}); K.strip_attrs(parts)

# ---- Sitting: the cub's idle, everything but its head and arms tipped back on to its rump, its soles to you ----
if FORM == 'cub':
    rig.data.pose_position = 'POSE'; act = bpy.data.actions.new('Sit'); act.use_fake_user = True; rig.animation_data_create(); rig.animation_data.action = act
    if hasattr(act, 'slots'): rig.animation_data.action_slot = act.slots.new('OBJECT', rig.name)
    rest = {b.name: b.matrix_local.copy() for b in rig.data.bones}; order = [b.name for b in rig.data.bones]
    turn = lambda piv, a: Matrix.Translation(piv) @ Matrix.Rotation(rad(a), 4, 'X') @ Matrix.Translation(-V(piv))
    hip = V((0, 0.4, 0.62))
    for fr_, br, nod, look in ((0, 0, 0, 0), (24, 1, 3, 0), (48, 0, 0, 14), (72, 1, 3, 14), (96, 0, 0, 0), (120, 1, 2, -12), (144, 0, 0, 0)):
        T1 = Matrix.Translation(V((0, 0.06, -0.24))) @ turn(hip, -52 - br * 1.2); G = {}
        for n in order:
            sd = 0.12 if n.endswith('.L') else -0.12
            if n.startswith(('Front', 'IKFront', 'FF.')):
                sh = V((0.27 * (1 if sd > 0 else -1), -0.46, 0.76)); d = T1 @ sh - sh; G[n] = Matrix.Translation(d + V((0, -0.02, 0))) @ turn(sh, 9) if n.startswith('Front') else Matrix.Translation(V((0, d.y + 0.1, 0.0)))
                k = V((sh.x, sh.y, 0.0)); G[n] = Matrix.Translation(V((0, d.y + 0.06, 0.03))) if not n.startswith('FrontShoulder') else G[n]
            elif n.startswith(('BackLeg', 'BackUpper', 'BackLower', 'IKBack', 'FFB')): G[n] = Matrix.Translation(V((sd * 0.9, -0.12, -0.3))) @ turn(V((0, 0.4, 0.52)), -84) @ Matrix.Translation(V((0, 0, 0)))
            elif n.startswith(('Neck', 'Head', 'Ear')): p = V((0, -0.55, 0.98)); d = T1 @ p - p; G[n] = Matrix.Translation(d + V((0, -0.02, -0.02))) @ Matrix.Translation(p) @ Matrix.Rotation(rad(look), 4, 'Z') @ Matrix.Translation(-p) @ turn(p, -4 + nod)
            else: G[n] = T1
        for n in order:
            pb = rig.pose.bones[n]; pb.rotation_mode = 'QUATERNION'; pb.matrix = MI @ G[n] @ M @ rest[n]; bpy.context.view_layer.update()
        for n in order: rig.pose.bones[n].keyframe_insert('rotation_quaternion', frame=fr_); rig.pose.bones[n].keyframe_insert('location', frame=fr_); rig.pose.bones[n].keyframe_insert('scale', frame=fr_)
    print('SIT', act.frame_range[:])
def knuckles(name, frames):
    """A clip on all fours, keyed here: (frame, breath, look, stride) a row; stride swings each leg with the other side's arm."""
    if name in bpy.data.actions: bpy.data.actions.remove(bpy.data.actions[name])
    rig.data.pose_position = 'POSE'; act = bpy.data.actions.new(name); act.use_fake_user = True; rig.animation_data_create(); rig.animation_data.action = act
    if hasattr(act, 'slots'): rig.animation_data.action_slot = act.slots.new('OBJECT', rig.name)
    rest = {b.name: b.matrix_local.copy() for b in rig.data.bones}; order = [b.name for b in rig.data.bones]
    turn = lambda piv, a, ax='X': Matrix.Translation(piv) @ Matrix.Rotation(rad(a), 4, ax) @ Matrix.Translation(-V(piv))
    for pb in rig.pose.bones: [pb.constraints.remove(c) for c in list(pb.constraints)]
    for fr_, br, look, go in frames:
        T = turn((0, 0.02, 0.5), 20 + br * 1.3); G = {}
        for n in order:
            s = 1 if n.endswith('.l') else -1
            if n.startswith(('upperarm', 'lowerarm', 'wrist', 'hand')) and 'IK' not in n:
                sh = V((0.26 * s, -0.27, 0.95)); d = T @ sh - sh; A = Matrix.Translation(d) @ turn(sh, 12 - 34 * go * s) @ turn(sh, 78 * s, 'Y'); G[n] = A
                if n.startswith(('hand', 'wrist')): w = V((0.98 * s, -0.28, 0.94)); G[n] = A @ turn(w, 45 * s, 'Y')
            elif n in ('spine', 'chest'): G[n] = T
            elif n == 'head': p = V((0, -0.4, 1.02)); d = T @ p - p; G[n] = Matrix.Translation(d) @ Matrix.Translation(p) @ Matrix.Rotation(rad(look), 4, 'Z') @ Matrix.Translation(-p) @ turn(p, 3)
            elif n == 'hips': G[n] = turn((0, 0.02, 0.5), 8)
            elif n.startswith(('upperleg', 'lowerleg', 'foot', 'toes')): G[n] = Matrix.Translation(V((0.05 * s, 0.05, 0.05 * abs(go)))) @ turn(V((0.18 * s, 0, 0.42)), 36 * go * s) if FORM == 'monkey' or not go else Matrix.Identity(4)
            else: G[n] = Matrix.Identity(4)
        for n in order: pb = rig.pose.bones[n]; pb.rotation_mode = 'QUATERNION'; pb.matrix = MI @ G[n] @ M @ rest[n]; bpy.context.view_layer.update()
        for n in order: [rig.pose.bones[n].keyframe_insert(q, frame=fr_) for q in ('rotation_quaternion', 'location', 'scale')]
AT_REST = ((0, 0, 0, 0), (20, 1, 0, 0), (40, 0, 16, 0), (60, 1, 16, 0), (80, 0, 0, 0), (100, 1, -14, 0), (120, 0, 0, 0))
if FORM == 'bananas': knuckles('Knuckles', AT_REST)
if FORM == 'monkey':
    knuckles('Unarmed_Idle', AT_REST); knuckles('Running_A', [(2 * k, 2 * math.cos(TAU * k / 4), 0, math.sin(TAU * k / 8)) for k in range(9)])
K.export(parts, NAME)
