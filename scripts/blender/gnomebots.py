# Gnomeregan's machines, in the broad Vanilla WoW style, built from riveted hard parts (scripts/blender/elemkit.py does
# the bake, the materials and the export; scripts/blender/dragonkit.py the keyed clips). Every part rides one bone.
#
#   gnometank    the Gearspur Crawler (Mechano-Tanks, Mechano-Flamewalkers): a green car of a hull on four clawed spider
#                legs, two headlamps and a gun in front, a boiler with a brass funnel behind, a leper gnome at the wheel
#   gnomestrider the Cogwing Sentry (Mechanized Sentries): a red mechanical ostrich: a ringed steel neck, a long brass
#                beak under two great green lamps, exhaust pipes fanned out for a tail, sprung legs on three-toed feet
#   gnomebot     the Nullbolt Enforcer (Arcane Nullifiers, Techbot): a barrel-chested steel walker, one yellow lamp for a
#                face under a peaked brow, pipes over its shoulders, two pincer arms and two small ones, boiler boots
#
#   python scripts/blender/gnomebots.py <KayKit Adventurers dir> <out dir> gnometank|gnomestrider|gnomebot|mountstrider
# writes <out>/<form>.glb, .blend and _texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.) The bot is
# on KayKit's Barbarian rig and plays the Adventurers' clips; the other two have their own rigs and five clips.
import bpy, math, sys, os
import numpy as np
from mathutils import Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from elemkit import V, Part, rgb, mix, ss, fbm
from dragonkit import Poser, key_clip, merge, sm
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]; os.makedirs(OUT, exist_ok=True)
HULL, STEEL, BRASS, DARK, LAMP, SKIN, PIPE, TRIM, CLOTH = 1, 2, 3, 4, 5, 6, 7, 8, 9
P = Part(FORM); rad = math.radians; TAU = 2 * math.pi
X_, Y_, Z_ = (1, 0, 0), (0, 1, 0), (0, 0, 1)

# ---- Parts ----
def drum(a, b, ra, rb, pid, bone, sides=12, bev=0.18, g=0.5, hollow=False):
    """A turned part from a to b, its ends bevelled; hollow: the far end a dark mouth."""
    a, b = V(a), V(b); L = (b - a).length; e = min(bev * min(ra, rb) if min(ra, rb) > 0.01 else 0.0, L * 0.3)
    prof = [(0, 0.0), (0, ra - e), (e, ra), (L - e, rb), (L, max(rb - e, 0.001))]
    K.lathe(P, a, b - a, prof + ([(L, rb * 0.72), (L - rb * 0.7, rb * 0.66)] if hollow else [(L, 0.0)]), pid, bone, sides=sides, g=lambda j, k: 0.2 if j in (0, len(prof)) else 0.9 if j in (1, 2, 3, 4) else 0.5)
    if hollow: K.ellipsoid(P, a + (b - a).normalized() * (L - rb * 0.45), (rb * 0.72, rb * 0.72, rb * 0.72), DARK, bone, seg=8, rings=5)
def box(c, s, pid, bone, bev=0.03, taper=(1, 1), rot=None):
    """A bevelled block, size s about c; taper: its top's size across and along."""
    c = V(c); vs, gs = [], []; q = rot or Quaternion()
    for z, k in ((-1, 1), (-1, 0), (1, 0), (1, 1)):
        tx, ty = taper if z > 0 else (1, 1); hx, hy = s[0] / 2 * tx, s[1] / 2 * ty; zz = z * (s[2] / 2 - (0 if k else bev)); i = bev if k else 0
        for x, y in ((-hx + bev + i * 0.4, -hy + i), (hx - bev - i * 0.4, -hy + i), (hx - i, -hy + bev + i * 0.4), (hx - i, hy - bev - i * 0.4), (hx - bev - i * 0.4, hy - i), (-hx + bev + i * 0.4, hy - i), (-hx + i, hy - bev - i * 0.4), (-hx + i, -hy + bev + i * 0.4)):
            vs.append(c + q @ V((x, y, zz))); gs.append(0.9 if k else 0.45)
    fs = [(j * 8 + k, j * 8 + (k + 1) % 8, j * 8 + 8 + (k + 1) % 8, j * 8 + 8 + k) for j in range(3) for k in range(8)] + [tuple(range(8))[::-1], tuple(range(24, 32))]
    P.add(vs, fs, pid, gs, bone)
def ball(c, r, pid, bone, seg=10, rings=7, g=0.6, rot=None): K.ellipsoid(P, V(c), r if isinstance(r, tuple) else (r, r, r), pid, bone, rot=rot, seg=seg, rings=rings, g=g)
def spike(a, b, r, pid, bone, sides=8): a, b = V(a), V(b); K.tongue(P, a, b - a, (b - a).length, r, pid, bone, sides=sides, rings=4, profile=lambda t: 1 - t)
def rivets(c, axis, r, n, bone, size=0.018, a0=0.0):
    u, w = K.frame(V(axis))
    for k in range(n): a = a0 + TAU * k / n; ball(V(c) + (u * math.cos(a) + w * math.sin(a)) * r, size, BRASS, bone, seg=5, rings=4, g=1.0)
def lamp(c, d, r, bone):
    c, d = V(c), V(d).normalized(); drum(c - d * r * 0.7, c + d * r * 0.25, r * 0.8, r * 1.2, BRASS, bone, sides=12); ball(c + d * r * 0.2, r * 0.95, LAMP, bone, seg=10, rings=7, g=1.0)
def pipe(a, b, r, bone):
    """An exhaust: a pale perforated pipe, a dark mouth."""
    a, b = V(a), V(b); drum(a, b, r * 0.9, r, PIPE, bone, sides=9, hollow=True); d = (b - a).normalized(); u, w = K.frame(d)
    for j in range(3):
        for k in range(4): q = TAU * (k + 0.5 * (j % 2)) / 4; o = u * math.cos(q) + w * math.sin(q); ball(a.lerp(b, 0.3 + 0.2 * j) + o * r * 0.9, r * 0.24, DARK, bone, seg=6, rings=4)

def plates(secs, pid, bone, lift=0.022, gap=0.05, skip=()):
    """A hull of bolted panels: eight-sided sections (y, z, half width, half height, chamfer 0..1) along it, dark in the seams."""
    ring = lambda q: [V((x * q[2], q[0], q[1] + z * q[3])) for x, z in ((-q[4], -1), (q[4], -1), (1, -q[4]), (1, q[4]), (q[4], 1), (-q[4], 1), (-1, q[4]), (-1, -q[4]))]
    R = [ring(q) for q in secs]; n = len(R)
    P.add([v for r in R for v in r], [(i * 8 + k, i * 8 + (k + 1) % 8, i * 8 + 8 + (k + 1) % 8, i * 8 + 8 + k) for i in range(n - 1) for k in range(8)] + [tuple(range(8))[::-1], tuple(range(n * 8 - 8, n * 8))], DARK, 0.3, bone)
    for i in range(n - 1):
        mid = V((0, (secs[i][0] + secs[i + 1][0]) / 2, (secs[i][1] + secs[i + 1][1]) / 2))
        for k in range(8):
            if k in skip: continue
            q = [R[i][k], R[i][(k + 1) % 8], R[i + 1][(k + 1) % 8], R[i + 1][k]]; c = sum(q, V((0, 0, 0))) / 4; nn = (q[2] - q[0]).cross(q[3] - q[1])
            if nn.length < 1e-5: continue
            nn = nn.normalized() * (1 if nn.dot(c - mid) > 0 else -1); sz = min((q[1] - q[0]).length, (q[2] - q[1]).length); e = min(gap, sz * 0.4)
            inn = lambda v, m: v + (c - v) * min(0.45, m / max((c - v).length, 1e-4))
            P.add([inn(v, e * 0.3) for v in q] + [inn(v, e) + nn * lift for v in q], [(4, 5, 6, 7)] + [(j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j) for j in range(4)], pid, [0.35] * 4 + [0.75] * 4, bone)

def mountstrider():
    """The mechanostrider you ride (reference: mobs/mount_strider/reference-brief.md): a slab-sided hull of bolted panels, a
    thick ribbed neck, a broad flat bill under a peaked visor, hexagonal joints, three flared perforated pipes for a tail."""
    H, h = 'hips', 'head'
    plates([(-0.56, 1.5, 0.15, 0.17, 0.5), (-0.4, 1.4, 0.3, 0.33, 0.5), (0.02, 1.4, 0.37, 0.37, 0.5), (0.38, 1.49, 0.29, 0.27, 0.5), (0.54, 1.54, 0.18, 0.15, 0.5)], HULL, H)
    for s in (1, -1):
        for y, z in ((-0.3, 1.62), (-0.3, 1.24), (0.0, 1.66), (0.0, 1.2), (0.28, 1.66), (0.28, 1.34)): ball(((0.35 - abs(y) * 0.12) * s, y, z), 0.026, BRASS, H, 5, 3, g=1)
    # the neck: broad ribs, wide at the chest
    for b, a, c, r0, r1 in (('neck_0', (0, -0.38, 1.42), (0, -0.62, 1.86), 0.215, 0.165), ('neck_1', (0, -0.62, 1.86), (0, -0.66, 2.27), 0.165, 0.135)):
        a, c = V(a), V(c); drum(a, c, r0 * 0.82, r1 * 0.82, DARK, b, 12)
        for k in range(5): t = k / 5; drum(a.lerp(c, t), a.lerp(c, t + 0.19), r0 + (r1 - r0) * t, r0 + (r1 - r0) * (t + 0.1), PIPE, b, 11, bev=0.32)
    # the head: a blunt skull running into a flat bill, the visor over it to a peak, a great lens each side, a fin swept back
    plates([(-0.46, 2.38, 0.1, 0.1, 0.5), (-0.56, 2.39, 0.19, 0.165, 0.5), (-0.84, 2.39, 0.2, 0.15, 0.5), (-1.02, 2.345, 0.17, 0.075, 0.5), (-1.3, 2.31, 0.12, 0.035, 0.5)], HULL, h, 0.016, 0.03)
    plates([(-0.6, 2.235, 0.13, 0.05, 0.5), (-0.98, 2.24, 0.13, 0.04, 0.5), (-1.2, 2.255, 0.08, 0.022, 0.5)], PIPE, h, 0.01, 0.02)
    plates([(-0.52, 2.56, 0.17, 0.025, 0.7), (-0.76, 2.545, 0.27, 0.03, 0.7), (-0.98, 2.49, 0.23, 0.025, 0.7), (-1.24, 2.41, 0.07, 0.015, 0.7)], HULL, h, 0.012, 0.025)
    for s in (1, -1): lamp((0.185 * s, -0.78, 2.425), (0.9 * s, -0.42, 0.08), 0.092, h); drum((0.17 * s, -0.57, 2.34), (0.225 * s, -0.57, 2.34), 0.06, 0.05, STEEL, h, 6)
    K.tongue(P, V((0, -0.62, 2.55)), V((0, 0.75, 0.75)), 0.26, 0.075, HULL, h, bend=V((0, 1, -0.2)), bendk=0.6, sides=7, rings=5, flat=0.35, profile=lambda t: 1 - t ** 1.4)
    # the tail
    for a, L, up in ((-0.42, 0.74, 0.42), (0, 0.86, 0.62), (0.42, 0.74, 0.42)):
        b0 = V((0.13 * math.sin(a) * 2, 0.42, 1.52)); d = V((math.sin(a), math.cos(a), up)).normalized(); e = b0 + d * L; u, w = K.frame(d)
        drum(b0, e, 0.07, 0.125, PIPE, 'tail', 12, bev=0.1, hollow=True)
        for j in range(4):
            for k in range(5): q = TAU * (k + 0.5 * (j % 2)) / 5; t = 0.3 + 0.18 * j; ball(b0.lerp(e, t) + (u * math.cos(q) + w * math.sin(q)) * (0.07 + 0.055 * t - 0.006), 0.021, DARK, 'tail', 4, 3)
    box((0, 0.46, 1.52), (0.34, 0.16, 0.24), STEEL, 'tail', 0.04)
    def beam(a, b, wd, dp, pid, bone, k=0.0):
        a, b = V(a), V(b); d = b - a; box((a + b) / 2, (wd, dp, d.length + k), pid, bone, 0.022, rot=V((0, 0, 1)).rotation_difference(d.normalized()))
    def hexjoint(c, r, w, bone, s): drum((c.x - w, c.y, c.z), (c.x + w, c.y, c.z), r, r, STEEL, bone, 6, bev=0.22); drum((c.x + w * s * 0.9, c.y, c.z), (c.x + (w + 0.045) * s, c.y, c.z), r * 0.55, r * 0.48, HULL, bone, 6, bev=0.2)
    for s, n in ((1, 'L'), (-1, 'R')):
        p, k, q, f = (V(((x[0] + 0.05) * s, x[1], x[2])) for x in ((0.27, 0.06, 1.28), (0.31, -0.16, 0.86), (0.31, 0.2, 0.46), (0.31, 0.02, 0.09))); a, b, c, d = (f'{x}.{n}' for x in ('thigh', 'shin', 'foot', 'toes'))
        drum((0.2 * s, p.y, p.z), p, 0.1, 0.1, DARK, H, 10)
        hexjoint(p, 0.165, 0.09, a, s); beam(p, k, 0.13, 0.17, STEEL, a, -0.1); hexjoint(k, 0.135, 0.085, b, s)
        beam(k, q, 0.075, 0.09, STEEL, b); hexjoint(q, 0.115, 0.08, c, s); beam(q, f, 0.11, 0.12, STEEL, c, -0.04)
        o = V((0, 0.085, 0.02)); drum(k.lerp(q, 0.2) - o, k.lerp(q, 0.85) - o, 0.03, 0.03, DARK, b, 7)
        for t in (0.26, 0.4, 0.54, 0.68): drum(k.lerp(q, t) - o, k.lerp(q, t + 0.07) - o, 0.055, 0.055, PIPE, b, 9)
        hexjoint(f + V((0, 0, 0.03)), 0.1, 0.09, d, s)
        for ang, L, wd in ((-0.48, 0.34, 0.13), (0, 0.42, 0.15), (0.48, 0.34, 0.13), (math.pi, 0.24, 0.13)):
            e = V((math.sin(ang), -math.cos(ang), -0.1)).normalized(); rot = V((0, 0, 1)).rotation_difference(e); g0 = f + V((0, 0, 0.0))
            rot = rot @ Quaternion(V((0, 0, 1)), 0) ; box(g0 + e * (0.07 + L * 0.3), (0.12, wd, L * 0.6) if abs(e.x) > 0.9 else (wd, 0.12, L * 0.6), PIPE, d, 0.02, rot=rot); box(g0 + e * (0.07 + L * 0.82), (wd, 0.11, L * 0.55), TRIM, d, 0.02, (0.4, 0.25), rot=rot)

def make_rig(bones):
    bpy.ops.wm.read_factory_settings(use_empty=True); K.scene = bpy.context.scene; K.OUT = OUT
    arm = bpy.data.armatures.new(FORM + '_Rig'); rig = K.link(bpy.data.objects.new(FORM + '_Rig', arm)); K.rig = rig
    bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT')
    for n, h, t, parent in bones:
        b = arm.edit_bones.new(n); b.head, b.tail = V(h), V(t)
        if parent: b.parent = arm.edit_bones[parent]
    bpy.ops.object.mode_set(mode='OBJECT'); return rig
def mirror(bones): return [(n + '.' + s, (h[0] * x, h[1], h[2]), (t[0] * x, t[1], t[2]), (p + '.' + s) if p in {b[0] for b in bones} else p) for s, x in (('L', 1), ('R', -1)) for n, h, t, p in bones]
CLIPS = []

# =====================================================================================================================
if FORM == 'gnometank':
    J = {'f': ((0.42, -0.42, 0.92), (0.98, -0.86, 1.22), (1.22, -1.22, 0.02)), 'b': ((0.42, 0.5, 0.92), (1.0, 0.86, 1.24), (1.24, 1.16, 0.02))}
    rig = make_rig([('root', (0, 0, 0), (0, 0.3, 0), None), ('hips', (0, 0, 0.9), (0, -0.5, 0.9), 'root'), ('driver', (0, 0.1, 1.2), (0, 0.1, 1.6), 'hips'), ('boiler', (0, 0.55, 1.1), (0, 0.55, 1.6), 'hips')]
                   + mirror([x for k, (a, b, c) in J.items() for x in ((f'{k}up', a, b, 'hips'), (f'{k}low', b, c, f'{k}up'))]))
    H = 'hips'
    # the hull: a tub, a sloping bonnet, mudguards, a grille, a bumper
    box((0, 0.1, 0.92), (0.98, 1.3, 0.36), STEEL, H, 0.06); box((0, 0.2, 1.12), (1.02, 1.05, 0.34), HULL, H, 0.06, (0.9, 0.95)); box((0, -0.55, 1.08), (0.86, 0.6, 0.32), HULL, H, 0.07, (0.72, 0.6))
    box((0, -0.86, 0.94), (0.96, 0.14, 0.16), BRASS, H, 0.03); box((0, -0.86, 1.08), (0.4, 0.06, 0.14), DARK, H, 0.015)
    for k in range(5): box((-0.14 + 0.07 * k, -0.9, 1.08), (0.025, 0.05, 0.14), STEEL, H, 0.006)
    for s in (1, -1):
        lamp((0.36 * s, -0.86, 1.14), (0.1 * s, -1, 0.05), 0.12, H); box((0.52 * s, 0.1, 1.12), (0.1, 1.1, 0.12), TRIM, H, 0.03)
        for k in range(5): ball((0.575 * s, -0.36 + 0.23 * k, 1.12), 0.026, BRASS, H, seg=6, rings=4, g=1)
        pipe((0.42 * s, 0.55, 1.2), (0.66 * s, 1.0, 1.72), 0.1, H)
    drum((0, -0.6, 1.0), (0, -1.28, 1.0), 0.09, 0.11, STEEL, H, hollow=True); drum((0, -0.95, 1.0), (0, -1.05, 1.0), 0.13, 0.13, BRASS, H)          # the gun
    box((0, -0.27, 1.38), (0.66, 0.05, 0.22), PIPE, H, 0.015, (0.85, 1), rot=Quaternion(V((1, 0, 0)), -0.35)); box((0, -0.05, 1.29), (0.7, 0.55, 0.06), DARK, H, 0.02)      # screen and cockpit
    # the boiler, banded, with a brass funnel
    o = 'boiler'; drum((0, 0.58, 1.0), (0, 0.58, 1.78), 0.31, 0.29, HULL, o, 16); K.lathe(P, V((0, 0.58, 1.78)), V((0, 0, 1)), [(0, 0.29), (0.08, 0.24), (0.14, 0.13), (0.3, 0.12), (0.4, 0.2), (0.5, 0.25), (0.5, 0.19), (0.38, 0.13)], BRASS, o, sides=14)
    ball((0, 0.58, 2.2), (0.15, 0.15, 0.04), DARK, o)
    for z in (1.12, 1.42, 1.7): drum((0, 0.58, z - 0.03), (0, 0.58, z + 0.03), 0.335, 0.335, STEEL, o, 16); rivets((0, 0.58, z), Z_, 0.335, 8, o, 0.022)
    drum((0, 0.24, 1.55), (0, 0.17, 1.55), 0.1, 0.1, BRASS, o); ball((0, 0.17, 1.55), (0.075, 0.02, 0.075), PIPE, o)
    # the driver: a leper gnome, bald, goggled, ears out
    d = 'driver'; ball((0, 0.02, 1.36), (0.19, 0.14, 0.16), CLOTH, d); ball((0, -0.02, 1.62), (0.165, 0.16, 0.175), SKIN, d, 14, 10); ball((0, -0.185, 1.585), (0.05, 0.06, 0.045), SKIN, d, g=1.0); ball((0, -0.115, 1.52), (0.11, 0.07, 0.05), SKIN, d, g=0.8)
    for s in (1, -1):
        spike((0.14 * s, 0, 1.64), (0.36 * s, 0.06, 1.74), 0.06, SKIN, d); drum((0.068 * s, -0.13, 1.655), (0.068 * s, -0.2, 1.65), 0.058, 0.058, BRASS, d, 10); ball((0.068 * s, -0.2, 1.65), (0.042, 0.018, 0.042), LAMP, d, g=1)
        drum((0.17 * s, 0, 1.42), (0.13 * s, -0.13, 1.4), 0.05, 0.045, CLOTH, d, 8); ball((0.12 * s, -0.15, 1.4), 0.045, SKIN, d)
    drum((0, 0.0, 1.68), (0, 0.001, 1.72), 0.172, 0.168, DARK, d, 14)
    # the legs
    for k, (a, b, c) in J.items():
        for s, n in ((1, 'L'), (-1, 'R')):
            m = lambda p: V((p[0] * s, p[1], p[2])); a_, b_, c_ = m(a), m(b), m(c); u, l = f'{k}up.{n}', f'{k}low.{n}'
            ball(a_, 0.19, STEEL, H, 12, 8); drum(a_, a_.lerp(b_, 0.85), 0.1, 0.085, DARK, u, 10)
            for t in (0.3, 0.46, 0.62): drum(a_.lerp(b_, t), a_.lerp(b_, t + 0.09), 0.135, 0.135, STEEL, u, 10)
            ball(b_, 0.16, BRASS, l, 12, 8); mid = b_.lerp(c_, 0.42); drum(b_, mid, 0.11, 0.13, STEEL, l, 10); drum(b_.lerp(c_, 0.3), b_.lerp(c_, 0.42), 0.165, 0.165, BRASS, l, 10); spike(mid - (c_ - b_) * 0.04, c_, 0.185, HULL, l, 9)
            spike(b_ + V((0.03 * s, 0, 0.06)), b_ + V((0.16 * s, 0, 0.32)), 0.09, HULL, l)
    def legs(fn):
        d = {}
        for i, k in enumerate('fb'):
            for s, X in (('L', 1), ('R', -1)): d[f'{k}up.{s}'], d[f'{k}low.{s}'] = [(r, None) for r in fn(i, X)]
        return d
    puff = lambda t, n=4: {'boiler': ([(Y_, rad(2.2) * math.sin(TAU * n * t)), (X_, rad(1.4) * math.cos(TAU * n * t))], None)}
    idle = lambda t: merge(puff(t, 6), {'hips': ([(X_, rad(1) * math.sin(TAU * t))], (0, 0, 0.035 * math.sin(TAU * t))), 'driver': ([(Z_, rad(16) * math.sin(TAU * t))], None)}, legs(lambda i, X: [[(Y_, X * rad(2.5) * math.sin(TAU * t))], []]))
    def run(t):
        def leg(i, X): p = TAU * t + (0 if (i == 0) == (X > 0) else math.pi); up = max(0, math.cos(p)); return [[(Z_, X * rad(-19) * math.sin(p)), (Y_, -X * rad(15) * up)], [(Y_, X * rad(12) * up)]]
        return merge(puff(t, 2), legs(leg), {'hips': ([(Y_, rad(3) * math.sin(TAU * t))], (0, 0, 0.05 * math.cos(2 * TAU * t))), 'driver': ([(X_, rad(6) * math.cos(2 * TAU * t))], None)})
    def hit_(t):      # rears up, front claws high, then drives both down
        w = sm(t / 0.42) * (1 - sm((t - 0.45) / 0.1)); h = sm((t - 0.45) / 0.1) * (1 - sm((t - 0.65) / 0.35))
        return merge(puff(t), legs(lambda i, X: [[(Y_, -X * rad(38 * w - 8 * h)), (Z_, X * rad(-26 * w - 22 * h))], [(Y_, X * rad(-26 * w + 10 * h))]] if i == 0 else [[(X_, rad(17 * w - 6 * h))], []]),
                     {'hips': ([(X_, rad(-20 * w + 7 * h))], (0, 0.14 * w - 0.32 * h, 0.2 * w - 0.08 * h)), 'driver': ([(X_, rad(-10 * w + 16 * h))], None)})
    def hurt(t): e = math.sin(math.pi * sm(t)) * (1 - 0.3 * t); return merge({'hips': ([(X_, rad(-8 * e)), (Z_, rad(6 * e))], (0, 0.14 * e, -0.05 * e)), 'driver': ([(X_, rad(20 * e))], None), 'boiler': ([(X_, rad(-8 * e))], None)}, legs(lambda i, X: [[(Y_, -X * rad(6 * e))], []]))
    def death(t):     # the legs splay and it drops on its belly, the boiler knocked askew, the driver slumped over the wheel
        k = sm(t / 0.5); q = math.exp(-5 * max(0, t - 0.45)) * math.sin(max(0, t - 0.45) * 30) * (t > 0.45)
        return merge(legs(lambda i, X: [[(Y_, -X * rad(40 * k))], [(Y_, -X * rad(34 * k))]]), {'hips': ([(X_, rad(5 * k)), (Y_, rad(7 * k + 3 * q))], (0, 0, -0.66 * k + 0.05 * q)), 'boiler': ([(Y_, rad(20 * k + 5 * q)), (X_, rad(-12 * k))], None), 'driver': ([(X_, rad(52 * k)), (Y_, rad(14 * k))], None)})
    CLIPS = [('Idle', 48, idle), ('Run', 16, run), ('Slam', 24, hit_), ('Hit', 12, hurt), ('Death', 28, death)]

# =====================================================================================================================
elif FORM in ('gnomestrider', 'mountstrider'):
    HIP, KN, HK, FT = (0.27, 0.06, 1.28), (0.31, -0.16, 0.86), (0.31, 0.2, 0.46), (0.31, 0.02, 0.09)
    N = [(0, -0.42, 1.5), (0, -0.62, 1.86), (0, -0.66, 2.25)]
    rig = make_rig([('root', (0, 0, 0), (0, 0.3, 0), None), ('hips', (0, 0, 1.35), (0, -0.4, 1.4), 'root'), ('neck_0', N[0], N[1], 'hips'), ('neck_1', N[1], N[2], 'neck_0'), ('head', N[2], (0, -1.1, 2.3), 'neck_1'), ('tail', (0, 0.42, 1.5), (0, 0.9, 1.8), 'hips')]
                   + mirror([('thigh', HIP, KN, 'hips'), ('shin', KN, HK, 'thigh'), ('foot', HK, FT, 'shin'), ('toes', FT, (0.31, -0.25, 0.04), 'foot')]))
    if FORM == 'mountstrider': mountstrider()
    else:
        H = 'hips'; tilt = Quaternion(V((1, 0, 0)), rad(-12))
        # the hull: a riveted egg in red plates, a brass keel, a saddle ridge
        ball((0, 0.02, 1.42), (0.37, 0.58, 0.36), HULL, H, 18, 12, rot=tilt); ball((0, -0.02, 1.28), (0.27, 0.46, 0.3), STEEL, H, 14, 9, rot=tilt)
        for y, r, z in ((-0.26, 0.335, 1.47), (0.05, 0.378, 1.415), (0.34, 0.3, 1.35)): ax = tilt @ V((0, 1, 0)); c = V((0, y, z)); drum(c - ax * 0.028, c + ax * 0.028, r, r, BRASS, H, 18, bev=0.05); rivets(c, ax, r, 10, H, 0.022, 0.3)
        drum((0, -0.34, 1.46), (0, -0.52, 1.62), 0.2, 0.15, BRASS, H, 12); box((0, 0.1, 1.79), (0.2, 0.5, 0.09), DARK, H, 0.03)
        for s in (1, -1): drum((0.3 * s, 0.05, 1.3), (0.46 * s, 0.05, 1.3), 0.19, 0.16, STEEL, H, 14); drum((0.44 * s, 0.05, 1.3), (0.5 * s, 0.05, 1.3), 0.08, 0.06, BRASS, H, 8)
        # the neck: steel rings on a dark hose, bending
        for b, (a, c) in (('neck_0', N[:2]), ('neck_1', N[1:])):
            a, c = V(a), V(c); drum(a - (c - a) * 0.08, c + (c - a) * 0.06, 0.095, 0.09, DARK, b, 10)
            for k in range(4): drum(a.lerp(c, 0.02 + 0.25 * k), a.lerp(c, 0.17 + 0.25 * k), 0.142 - 0.006 * k - (0.02 if b == 'neck_1' else 0), 0.138 - 0.006 * k - (0.02 if b == 'neck_1' else 0), STEEL, b, 12, bev=0.3)
        # the head: a helmet, two great lamps, a long two-part beak, a brass crest
        h = 'head'; ball((0, -0.7, 2.36), (0.18, 0.25, 0.17), HULL, h, 14, 10); drum((0, -0.88, 2.33), (0, -0.95, 2.32), 0.15, 0.13, BRASS, h, 12)
        K.tongue(P, V((0, -0.93, 2.34)), V((0, -1, -0.08)), 0.5, 0.115, BRASS, h, bend=V((0, 0, -1)), bendk=0.35, sides=8, rings=6, flat=0.75, profile=lambda t: 1 - t ** 1.6); K.tongue(P, V((0, -0.93, 2.25)), V((0, -1, -0.12)), 0.36, 0.085, STEEL, h, sides=8, rings=5, flat=0.5, profile=lambda t: 1 - t ** 1.6)
        for s in (1, -1): lamp((0.15 * s, -0.78, 2.45), (0.72 * s, -0.68, 0.2), 0.115, h); drum((0.12 * s, -0.55, 2.3), (0.2 * s, -0.55, 2.3), 0.07, 0.06, STEEL, h, 9)
        for k in range(3): box((0, -0.68 + 0.13 * k, 2.55 - 0.03 * k), (0.035, 0.12, 0.17 - 0.03 * k), BRASS, h, 0.012, (1, 0.45), rot=Quaternion(V((1, 0, 0)), -0.4))
        # the tail: five exhausts in a fan
        for a, L, z in ((-0.7, 0.55, 0.16), (-0.35, 0.68, 0.3), (0, 0.72, 0.36), (0.35, 0.68, 0.3), (0.7, 0.55, 0.16)): b0 = V((0.2 * math.sin(a), 0.42, 1.45)); pipe(b0, b0 + V((math.sin(a) * 0.75, 0.8, z * 1.4)).normalized() * L, 0.085, 'tail')
        ball((0, 0.44, 1.44), (0.24, 0.14, 0.17), STEEL, 'tail', 12, 8)
        for s, n in ((1, 'L'), (-1, 'R')):
            p, k, q, f = (V((x[0] * s, x[1], x[2])) for x in (HIP, KN, HK, FT)); a, b, c, d = (f'{x}.{n}' for x in ('thigh', 'shin', 'foot', 'toes'))
            ball(p, 0.13, BRASS, a); drum(p, k, 0.14, 0.1, HULL, a, 11); ball(k, 0.12, BRASS, b); drum(k, q, 0.065, 0.06, STEEL, b, 9); ball(q, 0.105, BRASS, c); drum(q, f, 0.075, 0.065, STEEL, c, 9)
            for t in (0.25, 0.4, 0.55, 0.7): drum(k.lerp(q, t), k.lerp(q, t + 0.07), 0.095, 0.095, PIPE, b, 9)      # the spring
            ball(f, (0.12, 0.12, 0.085), HULL, d)
            for ang, L in ((-0.5, 0.3), (0, 0.36), (0.5, 0.3), (math.pi, 0.2)): e = V((math.sin(ang) * s, -math.cos(ang), 0)); drum(f - V((0, 0, 0.015)), f + e * L * 0.6 - V((0, 0, 0.03)), 0.065, 0.06, STEEL, d, 8); spike(f + e * L * 0.5 - V((0, 0, 0.02)), f + e * L * 1.05 - V((0, 0, 0.07)), 0.07, BRASS, d)
    def legs(fn):
        d = {}
        for s, X in (('L', 1), ('R', -1)):
            t, k, f, o = fn(X)
            for b, a in (('thigh', t), ('shin', k), ('foot', f), ('toes', o)): d[f'{b}.{s}'] = ([(X_, rad(a))], None)
        return d
    neck = lambda a, b, h, z=0: {'neck_0': ([(X_, rad(a))], None), 'neck_1': ([(X_, rad(b)), (Z_, rad(z * 0.4))], None), 'head': ([(X_, rad(h)), (Z_, rad(z))], None)}
    def idle(t):       # it looks about in jerks, as clockwork does
        z = 34 * (sm((t - 0.1) / 0.06) - 2 * sm((t - 0.45) / 0.09) + sm((t - 0.85) / 0.06)); b = math.sin(TAU * 2 * t)
        return merge({'hips': ([], (0, 0, 0.018 * b)), 'tail': ([(X_, rad(2.5) * math.sin(TAU * 8 * t))], None)}, neck(1.5 * b, -1.5 * b, 0, z), legs(lambda X: (-1.5 * b, 3 * b, -1.5 * b, 0)))
    def run(t):
        def leg(X): p = TAU * t + (0 if X > 0 else math.pi); up = max(0, math.cos(p)); return (-30 * math.sin(p) - 14 * up, 30 * up, -34 * up, 26 * math.sin(p) + 14 * up)
        c = math.cos(2 * TAU * t); return merge(legs(leg), {'hips': ([(X_, rad(6)), (Y_, rad(3) * math.sin(TAU * t))], (0, 0, 0.05 * c)), 'tail': ([(X_, rad(5 * c))], None)}, neck(7 + 5 * c, -5 - 7 * c, -7 + 3 * c))
    def peck(t):
        w = sm(t / 0.4) * (1 - sm((t - 0.43) / 0.1)); h = sm((t - 0.43) / 0.1) * (1 - sm((t - 0.65) / 0.35))
        return merge({'hips': ([(X_, rad(-10 * w + 17 * h))], (0, 0.08 * w - 0.2 * h, -0.03 * w - 0.06 * h)), 'tail': ([(X_, rad(-14 * w + 14 * h))], None)}, neck(-26 * w + 46 * h, -20 * w + 40 * h, 22 * w - 34 * h), legs(lambda X: (9 * w - 16 * h, 4 * h, 0, -9 * h)))
    def hurt(t): e = math.sin(math.pi * sm(t)) * (1 - 0.3 * t); return merge({'hips': ([(X_, rad(-8 * e)), (Z_, rad(8 * e))], (0, 0.1 * e, -0.03 * e))}, neck(-12 * e, 24 * e, -16 * e, 18 * e), legs(lambda X: (8 * e, 0, 0, 0)))
    def death(t):      # its legs give and it topples onto its side, the neck unwinding along the ground
        k = sm(t / 0.5); q = math.exp(-5 * max(0, t - 0.45)) * math.sin(max(0, t - 0.45) * 30) * (t > 0.45)
        return merge({'hips': ([(Y_, rad(84 * k + 4 * q))], (0.3 * k, 0, -1.02 * k + 0.04 * q))}, neck(20 * k, 30 * k, 20 * k, 10 * k), legs(lambda X: ((-28 if X > 0 else 16) * k, 24 * k, -14 * k, 20 * k)))
    CLIPS = [('Idle', 60, idle), ('Run', 15, run), ('Peck', 22, peck), ('Hit', 12, hurt), ('Death', 28, death)]

# =====================================================================================================================
else:
    rig = K.load(KK, OUT, 'Gnomebot_Rig'); H, C = 'hips', 'chest'
    drum((0, 0, 0.42), (0, 0, 0.6), 0.2, 0.25, DARK, H, 12); drum((0, 0, 0.55), (0, 0, 0.7), 0.29, 0.29, BRASS, 'spine', 14); rivets((0, 0, 0.625), Z_, 0.29, 10, 'spine', 0.022)
    K.lathe(P, V((0, 0.02, 0.68)), V((0, 0, 1)), [(0, 0.0), (0, 0.25), (0.12, 0.36), (0.3, 0.42), (0.48, 0.41), (0.62, 0.32), (0.7, 0.2), (0.7, 0.0)], HULL, C, sides=16)      # the barrel chest
    for z, r in ((0.84, 0.378), (1.18, 0.418)): drum((0, 0.02, z - 0.03), (0, 0.02, z + 0.03), r + 0.012, r + 0.012, STEEL, C, 16, bev=0.05); rivets((0, 0.02, z), Z_, r + 0.012, 12, C, 0.02)
    box((0, -0.37, 1.0), (0.32, 0.13, 0.22), DARK, C, 0.03)                                                                                    # the furnace door
    for k in range(4): box((-0.105 + 0.07 * k, -0.435, 1.0), (0.028, 0.03, 0.2), BRASS, C, 0.008)
    # the head: a dome set low, one lamp, a peaked brow, a jaw of plates
    h = 'head'; drum((0, -0.06, 1.3), (0, -0.08, 1.4), 0.2, 0.19, DARK, h, 12); box((0, -0.14, 1.47), (0.4, 0.36, 0.24), HULL, h, 0.05, (0.8, 0.8)); box((0, -0.14, 1.63), (0.34, 0.34, 0.12), STEEL, h, 0.04, (0.55, 0.6))
    lamp((0, -0.32, 1.48), (0, -1, -0.05), 0.105, h); box((0, -0.345, 1.61), (0.44, 0.13, 0.06), BRASS, h, 0.02, (0.7, 0.8), rot=Quaternion(V((1, 0, 0)), 0.35)); box((0, -0.3, 1.35), (0.27, 0.13, 0.09), STEEL, h, 0.025)
    for s in (1, -1):
        x = 'l' if s > 0 else 'r'; m = lambda a, y, z: V((a * s, y, z))
        pipe(m(0.24, 0.24, 1.2), m(0.42, 0.42, 1.85), 0.085, C); pipe(m(0.1, 0.3, 1.2), m(0.16, 0.46, 1.68), 0.07, C)
        # the small arms, under the great ones: a hose and a two-pronged grip
        a, b, c = m(0.33, -0.2, 0.9), m(0.5, -0.42, 0.78), m(0.4, -0.66, 0.84); ball(a, 0.07, BRASS, C); drum(a, b, 0.04, 0.04, DARK, C, 8); ball(b, 0.06, STEEL, C); drum(b, c, 0.045, 0.05, STEEL, C, 8)
        for q in (1, -1): spike(c + V((0.03 * q, 0, 0)), c + V((0.05 * q, -0.17, 0.02)), 0.035, BRASS, C, 6)
        ua, ue = K.seg(f'upperarm.{x}'); la, le = K.seg(f'lowerarm.{x}'); ha, he = K.seg(f'hand.{x}'); D = V((s, 0, 0))
        ball(ua + V((0.03 * s, 0, 0.03)), (0.2, 0.2, 0.2), HULL, f'upperarm.{x}', 14, 9); drum(ua + D * 0.13, ua + D * 0.17, 0.2, 0.185, BRASS, f'upperarm.{x}', 14); drum(ua, la, 0.085, 0.08, DARK, f'upperarm.{x}', 10)
        ball(la, 0.115, BRASS, f'lowerarm.{x}'); drum(la + D * 0.06, le - D * 0.02, 0.12, 0.175, HULL, f'lowerarm.{x}', 13); drum(le - D * 0.08, le + D * 0.02, 0.19, 0.19, STEEL, f'lowerarm.{x}', 13); rivets(le - D * 0.03, D, 0.19, 8, f'lowerarm.{x}', 0.02)
        o = f'hand.{x}'; ball(le + D * 0.06, 0.13, DARK, o)                                                                                     # the pincer: three hooked claws
        for q in range(3):
            an = TAU * q / 3 + math.pi / 2; e = V((0, math.cos(an), math.sin(an))); r0 = le + D * 0.06 + e * 0.1; ball(r0, 0.055, BRASS, o)
            K.tongue(P, r0, D + e * 0.75, 0.36, 0.062, STEEL, o, bend=-e + D * 0.3, bendk=2.1, sides=7, rings=7, flat=0.7, profile=lambda t: 1 - t ** 1.8)
        u0, u1 = K.seg(f'upperleg.{x}'); l0, l1 = K.seg(f'lowerleg.{x}'); f = K.seg(f'foot.{x}')[0]
        drum(u0, u1, 0.1, 0.085, DARK, f'upperleg.{x}', 10); ball(l0, 0.105, BRASS, f'lowerleg.{x}'); drum(l0 - V((0, 0, 0.02)), V((f.x, f.y, 0.14)), 0.14, 0.18, HULL, f'lowerleg.{x}', 13); drum(V((f.x, f.y, 0.14)), V((f.x, f.y, 0.19)), 0.195, 0.195, BRASS, f'lowerleg.{x}', 13)
        box((f.x + 0.02 * s, f.y - 0.09, 0.075), (0.33, 0.52, 0.15), HULL, f'foot.{x}', 0.04, (0.8, 0.72)); box((f.x + 0.02 * s, f.y - 0.09, 0.02), (0.36, 0.56, 0.05), DARK, f'foot.{x}', 0.015)
        for q in (-0.1, 0, 0.1): ball((f.x + 0.02 * s + q, f.y - 0.335, 0.075), 0.026, BRASS, f'foot.{x}', 6, 4, g=1)

obj = P.build(); print('TRIS', K.tris(obj)); K.POS = 0.16
def paint(B, coat=None, toe=None):
    pid, g, pos, nrm, ao = B['pid'], B['grad'][..., None], B['pos'], B['nrm'], B['ao'][..., None]
    up = nrm[..., 2:3]; n1 = fbm(pos, 4.0, 3, 1)[..., None]; n2 = fbm(pos, 14.0, 2, 2)[..., None]; n3 = fbm(pos * np.array([4, 4, 0.7], np.float32), 6.0, 2, 3)[..., None]
    lit = np.clip(0.42 + 0.3 * up + (n3 - 0.5) * 0.5 + (g - 0.5) * 0.35, 0, 1) * (0.45 + 0.55 * ss(0.05, 0.9, ao))
    ramp = lambda d, m, l: np.where(lit < 0.5, mix(d, m, ss(0, 0.5, lit)), mix(m, l, ss(0.5, 1.0, lit)))
    hull = {'gnometank': (rgb(22, 62, 20), rgb(78, 150, 40), rgb(186, 224, 96)), 'gnomestrider': (rgb(84, 14, 12), rgb(190, 46, 28), rgb(255, 136, 84)), 'gnomebot': (rgb(24, 28, 42), rgb(78, 88, 108), rgb(158, 170, 184)), 'mountstrider': (rgb(96, 24, 14), rgb(196, 62, 34), rgb(246, 150, 92))}[FORM] if coat is None else coat
    steel = ramp(rgb(28, 32, 42), rgb(86, 94, 108), rgb(176, 186, 194)); body = ramp(*hull)
    rust = rgb(126, 66, 32); body = mix(body, steel, ss(0.66, 0.74, n2 * 0.7 + (g - 0.5) * 0.3 + 0.12) * 0.8); body = mix(body, rust * (0.7 + 0.6 * n1), ss(0.58, 0.72, n1) * 0.4 * ss(0.95, 0.4, ao) + ss(0.62, 0.75, n1) * 0.22)
    steel = mix(steel, rust, ss(0.58, 0.75, n1) * 0.45); pipe_ = ramp(rgb(62, 60, 66), rgb(140, 138, 138), rgb(208, 204, 194)); trim = ramp(rgb(120, 52, 8), rgb(234, 126, 26), rgb(255, 206, 104))
    if FORM == 'mountstrider':  # (clean painted panels, no blotches of rust, pale steel, white pipes; toes their own colour)
        t = 0; body = mix(ramp(*hull), steel, t); steel = ramp(rgb(52, 56, 66), rgb(142, 146, 154), rgb(216, 218, 218)); pipe_ = ramp(rgb(84, 84, 90), rgb(190, 188, 182), rgb(244, 242, 234)); trim = ramp(*(toe or (rgb(120, 112, 98), rgb(214, 206, 184), rgb(250, 246, 230))))
    col = body
    for k, c in ((STEEL, steel), (BRASS, ramp(rgb(92, 42, 14), rgb(206, 128, 44), rgb(255, 222, 130))), (DARK, ramp(rgb(16, 14, 18), rgb(46, 42, 48), rgb(104, 98, 100))), (LAMP, {'gnometank': rgb(255, 236, 140), 'gnomestrider': rgb(90, 255, 110), 'gnomebot': rgb(255, 224, 70), 'mountstrider': rgb(90, 255, 110)}[FORM]),
                 (SKIN, ramp(rgb(48, 80, 26), rgb(134, 170, 66), rgb(214, 232, 130))), (PIPE, pipe_), (TRIM, trim), (CLOTH, ramp(rgb(58, 34, 22), rgb(136, 84, 50), rgb(204, 150, 96)))):
        col = np.where((pid == k)[..., None], c * np.ones_like(col), col)
    return col
BAKED = K.bake([obj]); K.save_tex(paint(BAKED), f'{OUT}/{FORM}_texture.png')
if FORM == 'mountstrider':  # (the red one's coat is its own; the rest: hull, toes)
    BLACK = (rgb(16, 16, 20), rgb(52, 50, 54), rgb(120, 116, 116))
    for k, c, toe in (('blue', (rgb(16, 44, 110), rgb(48, 116, 214), rgb(160, 212, 252)), (rgb(70, 110, 112), rgb(150, 200, 192), rgb(222, 246, 236))), ('green', (rgb(44, 58, 22), rgb(112, 134, 62), rgb(190, 204, 128)), None),
                      ('bare', (rgb(58, 46, 40), rgb(126, 108, 96), rgb(194, 178, 162)), (rgb(58, 48, 44), rgb(128, 112, 102), rgb(190, 176, 164))), ('lime', (rgb(8, 74, 24), rgb(30, 172, 54), rgb(170, 248, 110)), BLACK),
                      ('white', (rgb(120, 122, 126), rgb(222, 222, 218), rgb(255, 254, 248)), BLACK), ('yellow', (rgb(104, 82, 20), rgb(204, 176, 62), rgb(250, 236, 150)), BLACK), ('black', (rgb(18, 18, 22), rgb(62, 62, 68), rgb(150, 150, 154)), (rgb(84, 76, 66), rgb(176, 164, 144), rgb(238, 228, 208)))): K.save_tex(paint(BAKED, c, toe), f'{OUT}/mount-strider-{k}.png', 512)
K.materials(FORM, [obj], f'{OUT}/{FORM}_texture.png', {'': ([i for i in range(1, 16) if i != LAMP], 0, None), '_glow': ([LAMP], 0.9, None)})
K.strip_attrs([obj])
if CLIPS:
    ps = Poser(rig)
    for n, f, fn in CLIPS: key_clip(rig, n, f, fn, ps)
    rig.animation_data.action = None
    for pb in rig.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0)
K.export([obj], FORM)
