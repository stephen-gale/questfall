# Builds the Gravel Scarab (models/scarab source GLB) in Blender, headless: no pack has a beetle, so it stands on a small
# rig of its own, with parts and painting from bugkit.py (the silithids') and keyed clips by dragonkit.py's poser.
#
# Classic's scarabs (Zul'Farrak's Scarabs, the Spire Scarabs, the Carrion Swarmers, the Vile and Spitting Scarabs): a
# high, hard, oval shell split down the middle into two wing cases, licked with flame marks along their length; a broad
# collar plate in front of it, a small head tucked low with hooked jaws and red eyes; six jagged legs, the thighs
# arching up level with the shell and the bladed shins coming down to points, the front pair longest.
#
#   python scripts/blender/scarab.py <out dir> [variant]      (variant: tomb (default: black, red flames), spire (yellow, blue))
#
# Writes <out>/scarab.glb (Idle, Run, Slash, Hit, Death), <out>/scarab.blend and <out>/scarab_texture.png.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import numpy as np
import bugkit as K
from bugkit import V, Part, rgb, ss, mix, blotch, paint, sweep, tube, ball, spike, leaf, swatch_uv
from dragonkit import Poser, key_clip, merge, export, sm, TAU

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = os.path.abspath(args[0]); VARIANT = args[1] if len(args) > 1 else 'tomb'
os.makedirs(OUT, exist_ok=True)
rad = math.radians
X_, Y_, Z_ = (1, 0, 0), (0, 1, 0), (0, 0, 1)
bpy.ops.wm.read_factory_settings(use_empty=True)

# ---- The paint ----
P = {
    'tomb': dict(shell=(rgb(12, 18, 24), rgb(46, 62, 72), rgb(132, 158, 162)), mark=(rgb(140, 14, 18), rgb(232, 52, 34)), leg=(rgb(16, 24, 24), rgb(56, 80, 76), rgb(150, 184, 168)),
                 body=(rgb(40, 14, 16), rgb(120, 44, 40)), tip=(rgb(20, 14, 14), rgb(190, 120, 92)), eye=(1.0, 0.16, 0.08)),
    'spire': dict(shell=(rgb(112, 70, 8), rgb(214, 160, 26), rgb(255, 238, 140)), mark=(rgb(16, 56, 120), rgb(40, 140, 210)), leg=(rgb(110, 72, 12), rgb(214, 168, 40), rgb(255, 232, 140)),
                  body=(rgb(40, 34, 22), rgb(110, 90, 50)), tip=(rgb(24, 20, 16), rgb(120, 100, 70)), eye=(1.0, 0.3, 0.1)),
}[VARIANT]
S_CASE, S_COLLAR, S_BODY, S_LEG, S_SHIN, S_TIP, S_HEAD, S_EYE, S_RIM = (0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (1, 0)

def flames(u, v):
    """Flame marks: long licks running back along the case, each rooted at the front and curling to a point."""
    m = np.zeros(np.broadcast(u, v).shape)
    for c0, v0, L, w, curl in ((0.70, 0.02, 0.62, 0.13, 0.16), (0.36, 0.05, 0.5, 0.12, -0.12), (0.52, 0.38, 0.5, 0.12, 0.2), (0.22, 0.42, 0.42, 0.1, 0.1), (0.8, 0.52, 0.4, 0.1, -0.14)):
        t = (v - v0) / L
        c = c0 + curl * np.sin(np.clip(t, 0, 1) * math.pi * 1.3)
        half = w * np.sin(np.clip(t, 0, 1) ** 0.55 * math.pi) * (1 - 0.35 * t)
        m = np.maximum(m, ss(0.0, 0.014, half - np.abs(u - c)) * ((t > 0) & (t < 1)))
    return m
def case(u, v):     # (u: from the rim, 0, to the seam, 1; v: from front to back)
    d, c, l = P['shell']
    col = mix(d, c, ss(0.0, 0.7, u)) * blotch(amt=0.05)
    col = mix(col, l * np.ones_like(col), ss(0.55, 0.9, u) * (1 - ss(0.3, 0.9, np.abs(v - 0.4) * 2)) * 0.45)
    m = flames(u, v); heart = flames(u + 0.0, np.clip(v + 0.02, 0, 1)) * m
    col = mix(col, mix(P['mark'][0], P['mark'][1], 0.35 + 0.65 * ss(0.9, 0.1, v)) * np.ones_like(col), m)
    edge = (np.abs(u - 0.06) < 0.02) | (u > 0.965)
    return mix(col, d * 0.6 * np.ones_like(col), edge * 0.85)
paint(S_CASE, case)
paint(S_COLLAR, lambda u, v: mix(mix(P['shell'][0], P['shell'][1], ss(0.05, 0.6, 1 - np.abs(u - 0.5) * 2)) * blotch(amt=0.05), P['mark'][1] * np.ones((K.SH, K.SW, 3)),
      ((np.abs(np.abs(u - 0.5) - 0.12 - 0.05 * np.sin(v * 6)) < 0.028) & (v > 0.12) & (v < 0.9)) * 0.95))
paint(S_BODY, lambda u, v: mix(P['body'][0], P['body'][1], ss(0.2, 0.9, (v * 6) % 1.0)) * blotch(amt=0.06))
seg = lambda k: (lambda u, v: mix(mix(P['leg'][0], P['leg'][1], ss(0.05, 0.75, 1 - np.abs(u - 0.5) * 2)), P['leg'][2] * np.ones((K.SH, K.SW, 3)),
                 np.exp(-((u - 0.5) / 0.09) ** 2) * 0.75) * blotch(amt=0.05) * (1 - 0.35 * (np.abs(((v * k) % 1) - 0.06) < 0.06)))
paint(S_LEG, seg(3)); paint(S_SHIN, seg(5))
paint(S_TIP, lambda u, v: mix(P['tip'][1], P['tip'][0], ss(0.0, 0.7, v)))
paint(S_HEAD, lambda u, v: mix(P['body'][0], P['body'][1] * 1.15, ss(0.1, 0.9, 1 - np.abs(u - 0.5) * 2)) * blotch(amt=0.05))
paint(S_EYE, lambda u, v: np.array(P['eye'])[None, None] * np.ones((K.SH, K.SW, 3)))
paint(S_RIM, lambda u, v: mix(P['leg'][1], P['leg'][2], ss(0, 1, v)))
MAT = K.material('scarab', K.save_png('scarab_texture', f'{OUT}/scarab_texture.png'))

# ---- The rig: front is -Y, up Z, metres ----
LEGS = [  # hip, knee, ankle, tip (left)
    [(0.36, -0.46, 0.56), (0.82, -0.86, 1.08), (1.06, -1.2, 0.62), (1.12, -1.5, 0.0)],
    [(0.44, -0.08, 0.56), (1.06, -0.1, 1.12), (1.4, -0.14, 0.58), (1.6, -0.2, 0.0)],
    [(0.4, 0.34, 0.56), (0.92, 0.66, 1.06), (1.18, 0.96, 0.56), (1.32, 1.2, 0.0)]]
arm = bpy.data.armatures.new('Scarab_Rig'); rig = bpy.data.objects.new('Scarab_Rig', arm)
bpy.context.scene.collection.objects.link(rig); bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='EDIT')
def bone(n, h, t, parent=None):
    b = arm.edit_bones.new(n); b.head = V(*h); b.tail = V(*t); b.use_connect = False
    if parent: b.parent = arm.edit_bones[parent]
bone('root', (0, 0, 0), (0, 0.3, 0)); bone('hips', (0, 0.1, 0.62), (0, -0.4, 0.62), 'root')
bone('head', (0, -0.62, 0.55), (0, -1.0, 0.45), 'hips')
for s, X in (('L', 1), ('R', -1)):
    bone(f'case.{s}', (0.06 * X, -0.42, 0.95), (0.2 * X, 0.9, 0.8), 'hips')
    bone(f'jaw.{s}', (0.13 * X, -0.92, 0.42), (0.08 * X, -1.25, 0.36), 'head')
    for i, J in enumerate(LEGS):
        prev = 'hips'
        for n, a, b in zip(('thigh', 'shin', 'foot'), J, J[1:]):
            bone(f'{n}{i}.{s}', (a[0] * X, *a[1:]), (b[0] * X, *b[1:]), prev); prev = f'{n}{i}.{s}'
bpy.ops.object.mode_set(mode='OBJECT')
K.setup(rig, MAT)
GLOW = K.glow('scarab_glow', P['eye'], 0.8)
obs = []

# ---- The wing cases: each half a tall dome, highest a third back, its rim turned in under it; a gap at the seam ----
def case_part(X, s):
    c = Part(f'Case_{s}')
    NU, NV = 9, 13
    def at(i, j, inset=0.0):
        t = j / (NV - 1); th = rad(-14) + rad(104) * i / (NU - 1)
        prof = max(0.0, 1 - abs(2 * (t ** 0.86) - 1) ** 2.5) ** 0.5
        y = -0.5 + 1.5 * t; w = (0.66 * prof + 0.06) - inset; h = (0.68 * (prof ** 1.05) * (1.12 - 0.3 * t) + 0.05) - inset
        ridge = 1 + 0.035 * math.cos(th * 9)        # (shallow ribs along its length)
        return V(X * (max(0.0, math.cos(th)) ** 0.85 * w * ridge + 0.012), y, 0.56 - 0.08 * t + (math.sin(th)) * h * ridge)
    verts, faces, fuv = [], [], []
    for inset in (0.0, 0.05):
        for j in range(NV):
            for i in range(NU): verts.append(at(i, j, inset))
    o = NU * NV; idx = lambda i, j, k=0: k * o + j * NU + i
    uv = lambda i, j: swatch_uv(S_CASE, i / (NU - 1), j / (NV - 1))
    for j in range(NV - 1):
        for i in range(NU - 1):
            faces.append((idx(i, j), idx(i + 1, j), idx(i + 1, j + 1), idx(i, j + 1))); fuv.append([uv(i, j), uv(i + 1, j), uv(i + 1, j + 1), uv(i, j + 1)])
            faces.append((idx(i, j, 1), idx(i, j + 1, 1), idx(i + 1, j + 1, 1), idx(i + 1, j, 1))); fuv.append([swatch_uv(S_BODY, 0.5, 0.1)] * 4)
        for i in (0, NU - 1):
            faces.append((idx(i, j), idx(i, j + 1), idx(i, j + 1, 1), idx(i, j, 1))); fuv.append([swatch_uv(S_RIM, 0.5, 0.6 if i == 0 else 0.05)] * 4)
    for j in (0, NV - 1):
        for i in range(NU - 1):
            faces.append((idx(i, j), idx(i + 1, j), idx(i + 1, j, 1), idx(i, j, 1))); fuv.append([swatch_uv(S_RIM, 0.5, 0.4)] * 4)
    c.add(verts, faces, fuv, {f'case.{s}': 1.0})
    return c.build(subdiv=0)
obs += [case_part(1, 'L'), case_part(-1, 'R')]

# ---- The body under them, the collar plate, the head ----
HB = {'hips': 1.0}
bd = Part('Body')
sweep(bd, S_BODY, [(0, -0.72, 0.56), (0, -0.55, 0.57), (0, -0.2, 0.58), (0, 0.3, 0.58), (0, 0.7, 0.54), (0, 0.98, 0.5)],
      [0.2, 0.42, 0.55, 0.55, 0.4, 0.0], [0.15, 0.3, 0.4, 0.4, 0.26, 0.0], [0.12, 0.22, 0.26, 0.26, 0.18, 0.0], HB, sides=12)
obs.append(bd.build(subdiv=0))
cl = Part('Collar')
sweep(cl, S_COLLAR, [(0, -0.42, 0.68), (0, -0.52, 0.7), (0, -0.7, 0.66), (0, -0.86, 0.58), (0, -0.92, 0.55)],
      [0.5, 0.6, 0.53, 0.36, 0.25], [0.52, 0.5, 0.36, 0.2, 0.1], [0.12, 0.14, 0.12, 0.08, 0.05], HB, sides=16)
for X in (1, -1):      # (a stub of a horn at each corner)
    spike(cl, S_TIP, (X * 0.42, -0.66, 0.78), V(X * 0.5, -0.9, 0.45), 0.24, 0.07, HB, sides=6)
obs.append(cl.build(subdiv=0))
HD = {'head': 1.0}
hd = Part('Head')
sweep(hd, S_HEAD, [(0, -0.72, 0.5), (0, -0.88, 0.5), (0, -1.02, 0.45), (0, -1.12, 0.4)], [0.2, 0.25, 0.2, 0.08], [0.14, 0.17, 0.13, 0.05], [0.12, 0.13, 0.1, 0.05], HD, sides=10)
obs.append(hd.build(subdiv=0))
ey, jw = Part('Eyes', GLOW), Part('Jaws')
for s, X in (('L', 1), ('R', -1)):
    ball(ey, S_EYE, (X * 0.19, -0.98, 0.53), (0.06, 0.07, 0.055), HD, rings=5, sides=8)
    tube(jw, S_TIP, [(X * 0.13, -0.98, 0.4), (X * 0.26, -1.16, 0.38), (X * 0.23, -1.34, 0.34), (X * 0.06, -1.42, 0.32)], [0.06, 0.055, 0.04, 0.0], {f'jaw.{s}': 1.0}, sides=7)
    tube(jw, S_LEG, [(X * 0.1, -1.0, 0.58), (X * 0.24, -1.22, 0.74), (X * 0.38, -1.5, 0.72)], [0.022, 0.018, 0.0], HD, sides=5)
obs += [ey.build(subdiv=0), jw.build(subdiv=0)]

# ---- The legs: a plated thigh, a broad bladed shin with barbs along its outer edge, a black hooked foot ----
lg = Part('Legs')
for s, X in (('L', 1), ('R', -1)):
    for i, J in enumerate(LEGS):
        a, b, c, d = [V(p[0] * X, p[1], p[2]) for p in J]
        T, S, F = ({f'{n}{i}.{s}': 1.0} for n in ('thigh', 'shin', 'foot'))
        k = (1.15, 1.0, 1.05)[i]
        ball(lg, S_BODY, tuple(a), 0.13, HB, rings=4, sides=8)
        leaf(lg, S_LEG, a, b, 0.135 * k, 0.085 * k, T, V(0, 0, 1), profile=(0.65, 1.0, 1.05, 0.95, 0.75, 0.55), bulge=0.05, sides=8)
        ball(lg, S_LEG, tuple(b), 0.1 * k, T, rings=5, sides=8)
        leaf(lg, S_SHIN, b, c, 0.155 * k, 0.075 * k, S, (b - a) * V(1, 1, 0).length, profile=(0.5, 1.0, 1.1, 0.95, 0.7, 0.5), bulge=0.03, sides=8)
        out = V(b.x - a.x, b.y - a.y, 0).normalized()
        for t, L in ((0.28, 0.17), (0.6, 0.15)):
            p = b.lerp(c, t) + out * 0.1 * k
            spike(lg, S_TIP, tuple(p), out + V(0, 0, 0.55), L * k, 0.05, S, sides=5)
        tube(lg, S_TIP, [tuple(c + V(0, 0, 0.05)), tuple(c.lerp(d, 0.35) + out * 0.05), tuple(d)], [0.085 * k, 0.07 * k, 0.0], F, sides=7)
obs.append(lg.build(subdiv=0))
print('SCARAB triangles', sum(len(p.vertices) - 2 for o in obs for p in o.data.polygons), 'bones', len(arm.bones))

# ---- The clips ----
poser = Poser(rig)
def legs(fn):
    d = {}
    for s, X in (('L', 1), ('R', -1)):
        for i in range(3):
            for b, rots in zip(('thigh', 'shin', 'foot'), fn(i, X, s)): d[f'{b}{i}.{s}'] = (rots, None)
    return d
jaws = lambda a: {'jaw.L': ([(Z_, rad(a))], None), 'jaw.R': ([(Z_, rad(-a))], None)}
cases = lambda a: {'case.L': ([(Y_, rad(a)), (Z_, rad(a * 0.5))], None), 'case.R': ([(Y_, rad(-a)), (Z_, rad(-a * 0.5))], None)}
def idle(t):
    ph = TAU * t; q = max(0.0, math.sin(ph * 3)) ** 3 * (0.5 + 0.5 * math.sin(ph))
    return merge({'hips': ([(X_, rad(1.2 * math.sin(ph)))], (0, 0, 0.02 * math.sin(ph))), 'head': ([(Z_, rad(9 * math.sin(ph))), (X_, rad(4 * math.sin(2 * ph)))], None)},
                 jaws(8 + 12 * math.sin(ph * 2)), cases(1 + 3.5 * q))
key_clip(rig, 'Idle', 48, idle, poser)
def run(t):         # three legs at a time, as a beetle runs
    ph = TAU * t
    def leg(i, X, s):
        p = ph + (0 if (i + (X > 0)) % 2 else math.pi); lift = max(0.0, math.cos(p))
        return [[(Z_, X * rad(-20) * math.sin(p)), (Y_, -X * rad(16) * lift)], [(Y_, X * rad(10) * lift)], []]
    return merge(legs(leg), {'hips': ([(Y_, rad(3) * math.sin(ph)), (Z_, rad(3) * math.cos(ph))], (0, 0, 0.03 * math.cos(2 * ph)))}, jaws(10))
key_clip(rig, 'Run', 14, run, poser)
def slash(t):       # it rears, front legs high and jaws wide (to 45%), then stamps both down in front of it (55%)
    w = sm(t / 0.42) * (1 - sm((t - 0.45) / 0.1)); h = sm((t - 0.45) / 0.1) * (1 - sm((t - 0.65) / 0.35))
    def leg(i, X, s):
        if i == 0: return [[(X_, rad(-52 * w + 14 * h)), (Z_, X * rad(-8 * w - 10 * h))], [(X_, rad(-34 * w + 12 * h))], [(X_, rad(-20 * w))]]
        return [[(X_, rad(30 * w - 6 * h) if i == 2 else rad(8 * w - 6 * h))], [], []]
    return merge(legs(leg), {'hips': ([(X_, rad(-24 * w + 8 * h))], (0, 0.12 * w - 0.3 * h, 0.42 * w - 0.05 * h)), 'head': ([(X_, rad(-8 * w + 10 * h))], None)},
                 jaws(34 * w - 8 * h), cases(16 * w))
key_clip(rig, 'Slash', 24, slash, poser)
def hit(t):
    e = math.sin(math.pi * sm(t)) * (1 - 0.3 * t)
    return merge({'hips': ([(X_, rad(-9 * e)), (Z_, rad(7 * e))], (0, 0.14 * e, -0.06 * e)), 'head': ([(X_, rad(-14 * e))], None)}, jaws(24 * e), cases(20 * e),
                 legs(lambda i, X, s: [[(Y_, -X * rad(7 * e))], [], []]))
key_clip(rig, 'Hit', 12, hit, poser)
def death(t):       # thrown onto its back, its legs curling in over it
    k = sm(t / 0.45); c = sm((t - 0.35) / 0.55); kick = math.sin(t * 40) * (1 - sm((t - 0.3) / 0.5)) * k
    return merge(legs(lambda i, X, s: [[(Y_, X * rad(30 * c + 8 * kick * (1 if i % 2 else -1)))], [(Y_, X * rad(46 * c))], [(Y_, X * rad(30 * c))]]),
                 {'hips': ([(Y_, rad(172) * k)], (0, 0, 0.42 * math.sin(math.pi * k) + 0.02 * k)), 'head': ([(X_, rad(16 * c))], None)}, jaws(20 * c), cases(5 * k))
key_clip(rig, 'Death', 30, death, poser)
rig.animation_data.action = None
for pb in rig.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0)
bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/scarab.blend')
export(rig, obs, f'{OUT}/scarab.glb')
