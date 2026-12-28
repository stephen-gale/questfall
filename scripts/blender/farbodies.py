# The mounts no mob of ours could stand in for, for mounts.py: three birds on the tallstrider's rig, each grown in one smooth skin and feathered with
# broad blades, in eight colours of its own (`STRIPS`, scripts/mounts/strips.py: one column a colour, dark or feather's tip at the foot, light at the head),
# so another coat is only another strip (scripts/mounts/coats.py). What they wear is mountfar.py's.
import bpy, math, os, random, sys
import elemkit as K
from mathutils.bvhtree import BVHTree
from mountkit import *
from rarebodies import solid, near_bones, rope
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'mounts'))
from strips import STRIPS
R = random.Random(5)
# hawkstrider and the others: body, breast, feather (root to tip), beak, leg, crest (root to tip), eye, claw
BODY, BREAST, PLUME, BEAK, LEG, CREST, EYE, CLAW = range(8)
def rest(rig, **at):
    """Bones moved in the rig's rest, in its own measure: its clips turn them from there."""
    bpy.context.view_layer.objects.active = rig; rig.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); E = rig.data.edit_bones
    for b in E: b.use_connect = False
    for n, (h, t) in at.items(): b = E[n]; z = b.z_axis.copy(); b.head, b.tail = V(h), V(t); b.align_roll(z)
    bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update()
LIFT = {}   # (how far a body and its bones are raised once it's dressed, m: a bird on longer legs than the tallstrider's)
def longer(rig, k):
    """Its legs k times as long, turned in every clip just as they were (so the stride is k times as long too): the shins let down from the hips (raised
    to the ground again by `lift`), the feet, which its clips move by themselves, at the ends of the shins, and the body kept over the lower foot."""
    rig.data.pose_position = 'POSE'; pb, sc = rig.pose.bones, bpy.context.scene; ad = rig.animation_data or rig.animation_data_create(); was = {}; LEGS = ('BackLeg', 'BackUpLeg', 'BackLowLeg')
    def play(act):
        ad.action = act
        if act.slots: ad.action_slot = act.slots[0]
        return range(int(act.frame_range[0]), int(act.frame_range[1]) + 1)
    def put(b, m, f):
        b.matrix = m; b.keyframe_insert('location', frame=f); b.keyframe_insert('rotation_quaternion', frame=f); bpy.context.view_layer.update()
    for act in bpy.data.actions:
        for f in play(act):
            sc.frame_set(f); was[act.name, f] = {f'{b}.{n}': pb[f'{b}.{n}'].matrix.copy() for n in 'LR' for b in (*LEGS, 'BackFoot')}, {n: pb[f'BackLowLeg.{n}'].tail.copy() for n in 'LR'}
    E = rig.data.bones; at = {}
    for n in 'LR':
        hip, knee, sole, toe = E[f'BackUpLeg.{n}'].head_local, E[f'BackLowLeg.{n}'].head_local, E[f'BackLowLeg.{n}'].tail_local, E[f'BackFoot.{n}'].tail_local - E[f'BackFoot.{n}'].head_local
        a, b = hip + (knee - hip) * k, hip + (sole - hip) * k; at[f'BackUpLeg.{n}'] = (hip.copy(), a); at[f'BackLowLeg.{n}'] = (a, b); at[f'BackFoot.{n}'] = (b, b + toe)
    d = E['BackLowLeg.L'].tail_local.z - at['BackLowLeg.L'][1].z; rest(rig, **at)
    for n in 'LR':
        for c in list(pb[f'BackLowLeg.{n}'].constraints): pb[f'BackLowLeg.{n}'].constraints.remove(c)
    for act in bpy.data.actions:
        for f in play(act):
            m0, end = was[act.name, f]; sc.frame_set(f)
            low = min(end[n].z for n in 'LR') - d; new = min((m0[f'BackUpLeg.{n}'].translation + (end[n] - m0[f'BackUpLeg.{n}'].translation) * k).z for n in 'LR')
            b = pb['Body']; m = b.matrix.copy(); m.translation.z += low - new; put(b, m, f)
            for n in 'LR':
                for i, l in enumerate(LEGS):
                    m = m0[f'{l}.{n}'].copy(); m.translation = pb[f'{l}.{n}'].head if i == 0 else pb[f'{LEGS[i - 1]}.{n}'].tail; put(pb[f'{l}.{n}'], m, f)
                m = m0[f'BackFoot.{n}'].copy(); m.translation = pb[f'BackLowLeg.{n}'].tail + (m.translation - end[n]); put(pb[f'BackFoot.{n}'], m, f)
    ad.action = None
    for b in pb: b.matrix_basis.identity()
    return d * rig.matrix_world.to_scale().z
def lift(rig, objs, d):
    for o in objs: o.data.transform(__import__('mathutils').Matrix.Translation((0, 0, d)))
    u = d / rig.matrix_world.to_scale().z; bpy.context.view_layer.objects.active = rig; rig.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
    for b in rig.data.edit_bones:
        if b.name != 'root': b.use_connect = False
    for b in rig.data.edit_bones:
        if b.name != 'root': b.head.z += u; b.tail.z += u
    bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update()
def leaf(part, p, d, ln, wd, curl, pid, w, nn, flat=0.16, g=(0.95, 0.05), sides=6, blunt=0.0):
    """A feather: broad, thin along nn, to a point (or, blunt, a rounded end)."""
    r = [0.55, 0.95, 1.0, 0.72 + 0.2 * blunt, 0.0]; path(part, curve(V(p), V(d), ln, V(curl), 5), [wd * k for k in r], V(nn), pid, w, flat, sides, g[0], g[1])
def bird_leg(P, s, thigh, shin, foot, toe=0.27, claw=0.1, pid=LEG, top=0.35):
    n = 'L' if s > 0 else 'R'; hip, knee = K.seg(f'BackUpLeg.{n}'); ankle, sole = K.seg(f'BackLowLeg.{n}'); U_, L_, F_ = ([(f'Back{k}.{n}', 1.0)] for k in ('UpLeg', 'LowLeg', 'Foot'))
    path(P, [hip.lerp(knee, top), hip.lerp(knee, 0.7), knee], [thigh, shin * 1.25, shin * 1.1], X, pid, U_, sides=8, g0=0.5, g1=0.6); top < 0.35 and ball(P, hip.lerp(knee, top), thigh, pid, U_, g=0.5); ball(P, ankle, shin * 1.35, pid, [(f'BackUpLeg.{n}', 0.5), (f'BackLowLeg.{n}', 0.5)], g=0.6)
    path(P, [ankle, ankle.lerp(sole, 0.5), sole + Z * 0.05], [shin * 1.1, shin, shin * 1.3], X, pid, L_, sides=8, g0=0.6, g1=0.4)
    for k in range(5): p = ankle.lerp(sole, 0.15 + 0.17 * k); path(P, [p + V((0, -shin * 0.7, 0.02)), p + V((0, -shin * 1.25, -0.035))], [shin * 0.8, shin * 0.55], Y, pid, L_, flat=0.4, sides=6, g0=0.8, g1=0.7)
    f0 = sole + V((0, -0.02, 0.05)); ball(P, f0, foot, pid, F_, (1, 1.2, 0.75), g=0.5)
    for a, k in ((-0.5, 0.85), (0, 1), (0.5, 0.85), (math.pi, 0.45)):
        d = V((math.sin(a), -math.cos(a), 0)); L_t = toe * k; path(P, [f0, f0 + d * L_t * 0.5 + Z * 0.02, f0 + d * L_t - Z * 0.02], [foot * 0.72, foot * 0.62, foot * 0.5], Z, pid, F_, sides=7, g0=0.5, g1=0.6); q = f0 + d * L_t - Z * 0.015; path(P, [q - d * 0.01, q + d * claw * 0.5 + Z * 0.012, q + d * claw - Z * 0.03], [foot * 0.45, foot * 0.32, 0.0], X if a == 0 else Z, CLAW, F_, sides=6, g0=0.6, g1=0.95)
TRUNK = ['Torso', 'Shoulders', 'Neck', 'Back', 'Hips', 'BackUpLeg.L', 'BackUpLeg.R']
def hide(P, B_, slim, nb, g):
    """The bare skin, thinned by `slim` (metaballs swell where they run together); what feathers and saddle are laid on."""
    solid(P, 'hide', [(c, r * slim, *q) for c, r, *q in B_], BODY, nb, g, 0.022, 0.09, 0.03); P.core = (len(P.verts), len(P.faces)); P.tree = BVHTree.FromPolygons(P.verts, P.faces)
def onto(P, p, d, off=0.0):
    """Where the skin lies out from p along d."""
    d = V(d).normalized(); h = P.tree.ray_cast(V(p) + d * 2, -d); return h[0] + d * off if h[0] else V(p)
def eyes_at(P, c, r): [ball(P, V((c[0] * s, c[1], c[2])), r, EYE, [('Head', 1.0)], (0.6, 1.1, 0.9), None, 9, 6, 0.6) for s in (1, -1)]

def hawkstrider(rig):
    # A tall slim bird: a deep breast of tan scutes, a straight neck, a small head that's half beak, a spray of long quills behind it, a great bustle of
    # lapped plumes over rump and tail, legs dark, thin and very long.
    LIFT['hawkstrider'] = longer(rig, 1.42)
    P = Part('coat'); H = K.seg('Head')[0]; nb = near_bones(TRUNK); HW = [('Head', 1.0)]
    B_ = [((0, -0.36, 1.12), 0.27, 0.92, 1.5, 1.05), ((0, -0.64, 1.14), 0.27, 0.9, 0.95, 1.2), ((0, 0.0, 1.14), 0.22, 0.95, 1.2, 0.95), ((0, -0.5, 0.95), 0.2, 0.9, 1.2, 0.8)]
    pts = [V((0, -0.72, 1.3)), V((0, -0.82, 1.5)), V((0, -0.86, 1.72)), V((0, -0.9, 1.94))]; B_ += [b for a, c, ra, rc in zip(pts, pts[1:], (0.18, 0.125, 0.1), (0.125, 0.1, 0.095)) for b in rope(a, c, ra, rc, 4)]
    for s in (1, -1): B_ += [((0.17 * s, -0.04, 0.88), 0.15, 0.85, 1.0, 1.25)]
    hide(P, B_, 0.84, nb, lambda p: 0.45 + 0.35 * sm((p.z - 0.8) / 0.7))
    front = lambda z: -0.93 - 0.0 if z < 1.2 else 0
    for i in range(11):   # the breast's scutes, from the throat down under
        t = i / 10; c = [V((0, -0.98, 1.88)), V((0, -0.95, 1.62)), V((0, -0.955, 1.4)), V((0, -0.93, 1.16)), V((0, -0.82, 0.92)), V((0, -0.6, 0.78))]; q = t * 5; k = min(int(q), 4); p = c[k].lerp(c[k + 1], q - k); d = (c[k + 1] - c[k]).normalized(); wd = 0.075 + 0.13 * sm(t * 1.5) * (1 - 0.35 * max(0, t - 0.7) / 0.3)
        nn = d.cross(X); nn = nn if nn.y < 0 else -nn; leaf(P, onto(P, p + V((0, 0.2, 0)), nn, 0.0) - d * 0.09, d, 0.27, wd, (0, 0.02, 0), BREAST, nb(p), d.cross(X), 0.3, (0.55, 0.95), 8, 1)
    # the head, its beak curving down, quills behind
    c = H + V((0, -0.06, 0.03)); ball(P, c, 0.115, BODY, HW, (0.82, 1.2, 0.95), None, 12, 8, 0.6); path(P, [c + V((0, -0.06, 0.02)), c + V((0, -0.18, 0.03)), c + V((0, -0.3, -0.01)), c + V((0, -0.38, -0.08)), c + V((0, -0.41, -0.16))], [0.1, 0.088, 0.062, 0.036, 0.0], X, BEAK, HW, 0.72, 9, 0.35, 0.95)
    path(P, [c + V((0, -0.05, -0.05)), c + V((0, -0.17, -0.07)), c + V((0, -0.29, -0.11))], [0.07, 0.055, 0.0], X, BEAK, [('Jaw', 1.0)], 0.8, 8, 0.2, 0.5); eyes_at(P, (0.088, c.y - 0.06, c.z + 0.035), 0.026)
    for k in range(11): a = (k - 5) / 5; leaf(P, c + V((0.05 * a, 0.06, 0.07 - 0.09 * abs(a))), V((0.55 * a, 1, 0.75 - 1.05 * abs(a) + (0.15 if k % 2 else 0))), 0.42 - 0.12 * abs(a), 0.028, (0, 0.05, -0.06), CREST, HW, X if abs(a) < 0.5 else Z, 0.4)
    # the bustle: lapped rows, longest behind and lowest
    for row, (y, z, n, ln, wd, fan, dz) in enumerate(((0.14, 0.92, 7, 0.52, 0.085, 0.75, -0.42), (0.16, 1.04, 9, 0.6, 0.09, 0.85, -0.18), (0.12, 1.18, 9, 0.62, 0.09, 0.85, 0.06), (0.02, 1.28, 8, 0.56, 0.085, 0.7, 0.24), (-0.12, 1.32, 6, 0.46, 0.08, 0.55, 0.3))):
        for k in range(n): a = 2 * k / (n - 1) - 1; p = V((0.2 * a, y - 0.12 * a * a, z - 0.1 * a * a)); leaf(P, p, V((a * fan, 1, dz - 0.22 * a * a + R.uniform(-0.05, 0.05))), ln * (1 - 0.18 * a * a) + R.uniform(-0.03, 0.03), wd, (0, 0, -0.08), PLUME, [('Tail1', 0.55), ('Back', 0.45)], Z + X * a * 0.7, 0.18)
    for s in (1, -1):   # wings, folded along the flanks into it
        for row in range(3):
            for k in range(5): p = V((0.24 * s, -0.52 + 0.13 * k + 0.03 * row, 1.22 - 0.1 * row)); leaf(P, p, V((0.22 * s, 1, -0.26 - 0.1 * row)), 0.46 + 0.03 * k, 0.085, (-0.05 * s, 0, -0.02), PLUME, [('Torso', 0.7), ('Back', 0.3)], X * s + Z * 0.25, 0.18, (0.95, 0.35 - 0.06 * k))
        for k in range(6): a = -0.9 + 0.36 * k; leaf(P, V((0.17 * s + 0.1 * math.sin(a), -0.06 - 0.12 * math.cos(a), 0.86)), V((0.15 * math.sin(a), 0.1, -1)), 0.24, 0.06, (0, 0.02, 0), PLUME, [(f'BackUpLeg.{"L" if s > 0 else "R"}', 0.7), ('Hips', 0.3)], V((math.sin(a), -math.cos(a), 0)), 0.25, (0.9, 0.4))
        bird_leg(P, s, 0.08, 0.036, 0.06, top=0.08)
    return P, None

def rooster(rig):
    # A cockerel, deep and upright: a hackle of lapped feathers from crown to breast, comb and wattles, small wings held out, a dark
    # sickle tail, thick yellow-brown legs.
    P = Part('coat'); H = K.seg('Head')[0]; nb = near_bones(TRUNK); HW = [('Head', 1.0)]
    B_ = [((0, -0.4, 1.12), 0.31, 0.95, 1.25, 1.12), ((0, -0.62, 1.16), 0.28, 0.98, 1.0, 1.2), ((0, -0.05, 1.2), 0.22, 0.95, 1.1, 1.0), ((0, -0.42, 0.9), 0.24, 0.95, 1.1, 0.8)]
    pts = [V((0, -0.68, 1.35)), V((0, -0.78, 1.58)), V((0, -0.85, 1.8)), V((0, -0.9, 1.96))]; B_ += [b for a, c, ra, rc in zip(pts, pts[1:], (0.25, 0.18, 0.14), (0.18, 0.14, 0.12)) for b in rope(a, c, ra, rc, 4)] + [((0.17 * s, -0.04, 0.86), 0.17, 0.9, 1.0, 1.3) for s in (1, -1)]
    hide(P, B_, 0.8, nb, lambda p: 0.45 + 0.35 * sm((p.z - 0.8) / 0.8))
    for row in range(8):   # the hackle
        t = row / 7; c = pts[0].lerp(pts[3], 1 - t) if t < 0.75 else pts[0] + V((0, 0.06, -0.12 * (t - 0.75) / 0.25)); rr = 0.1 + 0.2 * t; n = 9 + row
        for k in range(n): a = TAU * k / n + row * 0.35; d = V((math.sin(a), -math.cos(a), 0)); leaf(P, onto(P, c, d, -0.008), d * 0.3 + V((0, 0, -1)), 0.2 + 0.07 * t, 0.05 + 0.018 * t, d * 0.05, BREAST if row % 2 else BODY, HW if t < 0.12 else nb(c + d * rr * 0.6), d, 0.25, (0.55, 0.95), 5, 0.6)
    c = H + V((0, -0.05, 0.04)); ball(P, c, 0.13, BREAST, HW, (0.85, 1.05, 0.95), None, 12, 8, 0.65)
    path(P, [c + V((0, -0.08, 0.0)), c + V((0, -0.17, 0.0)), c + V((0, -0.25, -0.04)), c + V((0, -0.29, -0.1))], [0.08, 0.06, 0.035, 0.0], X, BEAK, HW, 0.8, 8, 0.5, 0.95); path(P, [c + V((0, -0.08, -0.05)), c + V((0, -0.21, -0.085))], [0.055, 0.0], X, BEAK, [('Jaw', 1.0)], 0.8, 7, 0.3, 0.5); eyes_at(P, (0.1, c.y - 0.045, c.z + 0.03), 0.027)
    for k, h in enumerate((0.13, 0.2, 0.22, 0.17)): p = c + V((0, -0.07 + 0.06 * k, 0.09)); path(P, [p, p + V((0, 0.0, h * 0.5)), p + V((0, 0.025, h * 0.85)), p + V((0, 0.05, h))], [0.045, 0.055, 0.04, 0.0], X, CREST, HW, 0.4, 7, 0.4, 0.95)
    for s in (1, -1):
        path(P, [c + V((0.035 * s, -0.12, -0.07)), c + V((0.045 * s, -0.13, -0.15)), c + V((0.045 * s, -0.12, -0.24))], [0.022, 0.05, 0.0], X, CREST, [('Jaw', 1.0)], 0.5, 7, 0.5, 0.9)
        for row in range(2):
            for k in range(6): p = V((0.22 * s, -0.5 + 0.05 * k, 1.3 - 0.05 * row)); leaf(P, p, V(((1.0 - 0.13 * k) * s, 0.55 + 0.12 * k, -0.3 - 0.1 * row - 0.05 * k)), 0.56 - 0.14 * row, 0.085, (0, 0.05, -0.08), PLUME, [('Torso', 1.0)], V((0.3 * s, -0.3, 1)), 0.2, (0.9, 0.05))
        bird_leg(P, s, 0.13, 0.052, 0.075, 0.29, 0.08)
    for k in range(9): a = (k - 4) / 4; leaf(P, V((0.07 * a, 0.08, 1.24)), V((0.4 * a, 0.5, 1.2 - 0.3 * abs(a))), 0.62 - 0.14 * abs(a), 0.07, (0, 0.3, -0.28), CLAW, [('Tail1', 0.6), ('Back', 0.4)], X, 0.25, (0.5, 0.9))
    return P, None

def ravenlord(rig):
    # Anzu's own kind: a raven bent low, its head thrust forward off hunched shoulders, all black blades tipped with blue, a tail like an open
    # fan of swords, its wings hung before it to the ground.
    rest(rig, Neck=((0, -2.7, 4.3), (0, -3.9, 5.0)), Head=((0, -3.9, 5.0), (0, -5.1, 4.9)), Jaw=((0, -4.0, 4.8), (0, -5.0, 4.68)))
    P = Part('coat'); H = K.seg('Head')[0]; nb = near_bones(TRUNK); HW = [('Head', 1.0)]
    B_ = [((0, -0.38, 1.12), 0.29, 0.95, 1.4, 1.05), ((0, -0.66, 1.24), 0.29, 1.08, 1.0, 1.05), ((0, 0.0, 1.06), 0.22, 0.95, 1.2, 0.95), ((0, -0.5, 0.95), 0.2, 0.9, 1.2, 0.8)] + rope((0, -0.8, 1.32), (0, -1.16, 1.5), 0.22, 0.14, 6) + [((0.17 * s, -0.04, 0.88), 0.16, 0.85, 1.0, 1.25) for s in (1, -1)]
    hide(P, B_, 0.88, nb, lambda p: 0.4 + 0.35 * sm((p.z - 0.8) / 0.7))
    c = H + V((0, -0.07, 0.02)); ball(P, c, 0.15, BODY, HW, (0.85, 1.15, 0.9), None, 12, 8, 0.6); path(P, [c + V((0, -0.08, 0.01)), c + V((0, -0.22, 0.01)), c + V((0, -0.33, -0.05)), c + V((0, -0.38, -0.17))], [0.12, 0.1, 0.065, 0.0], X, BEAK, HW, 0.75, 9, 0.4, 0.95); path(P, [c + V((0, -0.06, -0.08)), c + V((0, -0.2, -0.12)), c + V((0, -0.3, -0.17))], [0.09, 0.07, 0.0], X, BREAST, [('Jaw', 1.0)], 0.8, 8, 0.4, 0.6); eyes_at(P, (0.115, c.y - 0.06, c.z + 0.03), 0.032)
    for row in range(3):
        for k in range(9): a = (k - 4) / 4; leaf(P, c + V((0.11 * a, 0.04 + 0.08 * row, 0.1 - 0.1 * abs(a) - 0.01 * row)), V((0.75 * a, 1, 0.45 - 0.6 * abs(a) - 0.1 * row)), 0.38 - 0.08 * abs(a) + 0.02 * row, 0.045, (0, 0, -0.04), CREST if (k + row) % 2 else BODY, HW, Z + X * a, 0.25, (0.8, 0.1))
    for row in range(6):   # ruff and mantle
        t = row / 5; o = V((0, -1.02 + 0.6 * t, 1.44 - 0.04 * t)); rr = 0.17 + 0.13 * t; n = 13
        for k in range(n): a = rad_(-128 + 256 * k / (n - 1)); d = V((math.sin(a), 0, math.cos(a))); leaf(P, onto(P, o, d, 0.0), V((d.x * 0.4, 1, d.z * 0.3 - 0.2)), 0.34, 0.06, (0, 0, -0.05), PLUME if (k + row) % 2 else BODY, nb(o + d * rr * 0.7), d, 0.22, (0.7, 0.2))
    for row, (n, ln, dz, z) in enumerate(((9, 0.95, -0.12, 1.06), (8, 0.8, 0.08, 1.14), (7, 0.6, 0.24, 1.22))):
        for k in range(n): a = 2 * k / (n - 1) - 1; leaf(P, V((0.13 * a, 0.12, z - 0.05 * a * a)), V((0.75 * a, 1, dz)), ln * (1 - 0.2 * abs(a)), 0.08, (0, 0, -0.05), PLUME, [('Tail1', 0.6), ('Back', 0.4)], Z, 0.14, (0.9, 0.05))
    for s in (1, -1):
        n = 'L' if s > 0 else 'R'; sh = V((0.3 * s, -0.72, 1.3)); wr = V((0.46 * s, -0.86, 0.86)); W1 = [('Torso', 0.6), ('Shoulders', 0.4)]; path(P, [sh, V((0.42 * s, -0.66, 1.1)), wr], [0.12, 0.09, 0.055], X, BODY, W1, sides=8, g0=0.5, g1=0.4)
        for k in range(7): t = k / 6; p = sh.lerp(wr, t); leaf(P, p, V((0.35 * s, 0.75 - 0.4 * t, -0.75 - 0.3 * t)), 0.52 - 0.1 * t, 0.06, (0, 0, -0.05), PLUME, W1, X * s, 0.2, (0.9, 0.1))
        for k in range(7): a = -1.1 + 0.4 * k; leaf(P, V((0.17 * s + 0.12 * math.sin(a), -0.06 - 0.14 * math.cos(a), 0.88)), V((0.2 * math.sin(a), 0.15, -1)), 0.32, 0.055, (0, 0.02, 0), PLUME if k % 2 else BODY, [(f'BackUpLeg.{n}', 0.7), ('Hips', 0.3)], V((math.sin(a), -math.cos(a), 0)), 0.25, (0.8, 0.2)); 
        bird_leg(P, s, 0.09, 0.048, 0.075, 0.3, 0.13)
    return P, None
rad_ = math.radians
BUILDS = dict(hawkstrider=hawkstrider, rooster=rooster, ravenlord=ravenlord)

def strip(cols, name, px=256):
    """Eight colours, a column each: the first of a pair at the foot, the second at the head."""
    h = lambda c: [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]; n = len(cols); w = px // n; row = lambda t: [x for a, b in cols for x in ([h(a)[i] + (h(b)[i] - h(a)[i]) * t for i in range(3)] + [1]) * w]
    im = bpy.data.images.new(name, px, px); im.pixels = [x for y in range(px) for x in row(y / (px - 1))]; im.pack(); return im
def own_strip(o, form):
    """Puts a finished body (mounts.py's occlusion) on its own strip."""
    m = bpy.data.materials.new(f'mount_{form}'); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value = 0.85; t = nt.nodes.new('ShaderNodeTexImage'); t.image = strip(STRIPS[form], f'mount_{form}_texture'); nt.links.new(t.outputs['Color'], bs.inputs['Base Color'])
    o.data.materials.clear(); o.data.materials.append(m)
    for p in o.data.polygons: p.material_index = 0
