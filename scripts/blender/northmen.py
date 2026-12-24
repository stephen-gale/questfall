# Northrend's big men on KayKit's Barbarian rig (elemkit.py: the rig, part builders, bake and export; northkit.py: bands,
# ruffs, skirts and brushes), so they play the Adventurers' own clips. One muscled body, five builds of it:
#
#   (these four moved to northkin.py, on the players' bodies)
#   drakkari        the ice trolls of Zul'Drak: WoW's great hunched forest-troll males, arms to the knee, a long tusked
#                   face thrust forward, a high blue crest, violet scale bracers and shin guards, a spiked mace and shield.
#   drakkarioracle  their seers: a tan robe cut in golden zigzags, bare blue arms, an ember crest.
#   irondwarf       a dwarf made of iron: square and bare-headed, a beard of chiselled slabs, blue runes burning down both
#                   arms and in the belt, a mace of cold light.
#   ironrunner      their storm-callers: bronze-bearded, no weapon, storm light round the fists.
#   frostgiant      the sons of the frost king: a mountain in hides and buckles, ram's horns hung with icicles, a beard of
#                   solid ice to the belt, a round boss on the girdle, one shin in iron, an axe of ice.
#
#   python scripts/blender/northmen.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import bpy, math, sys, os
import numpy as np
from mathutils import Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K, northkit as N
from elemkit import V, Part, BODY, EYE, rgb, mix, ss
from northkit import R, bh, bt, ring, tufts, line
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]
assert FORM in ('drakkari', 'drakkarioracle', 'irondwarf', 'ironrunner', 'frostgiant')
ORACLE, RUNNER, GIANT = FORM == 'drakkarioracle', FORM == 'ironrunner', FORM == 'frostgiant'; TROLL, IRON = FORM.startswith('drakkari'), FORM.startswith('iron')
LEGS, HAIR, LEATHER, METAL, TRIM, HEAD, FUR, GLOW, BONE, ROBE, WOOD, SHIELD = 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14      # part ids (1 the body, 5 the eyes)
# leg length, shoulder, arm length, torso, arm, leg, hand, foot
LEG, K.SHOULDER, K.ARM_K, W, AK, LK, HK, FK = (2.8, 0.36, 1.6, 1.12, 1.16, 0.6 if ORACLE else 0.76, 1.25, 1.15) if TROLL else (2.1, 0.37, 1.22, 1.1, 1.22, 0.98, 1.3, 1.3) if IRON else (2.4, 0.42, 1.38, 1.42, 1.42, 1.2, 1.35, 1.5)
rig = K.load(KK, OUT, 'Northman_Rig'); B = K.blob
def shape(eb):
    z0, z1 = eb['foot.l'].head.z, eb['upperleg.l'].head.z; up = (z1 - z0) * (LEG - 1)
    for b in eb:
        n = b.name.split('.')[0]
        if n in ('root', 'Rig') or 'IK' in n and 'elbow' not in n and 'hand' not in n or 'control' in n: continue
        for p in (b.head, b.tail):
            if 'foot' not in n and 'toe' not in n: p.z = z0 + (p.z - z0) * LEG if n in ('upperleg', 'lowerleg') else p.z + up
            if GIANT and n in ('upperleg', 'lowerleg', 'foot', 'toes'): p.x *= 1.45
            elif n in ('upperleg', 'lowerleg', 'foot', 'toes'): p.x *= 1.18
N.edit(shape)
N.stoop({'spine': 14, 'chest': 26, 'head': -30} if TROLL else {'chest': 5, 'head': -5} if IRON else {'spine': 5, 'chest': 12, 'head': -14})
CH, SP, HP, HD = bh('chest'), bh('spine'), bh('hips'), bh('head'); SIDES = ((1, 'l'), (-1, 'r'))
print('BONES', {n: tuple(round(x, 2) for x in bh(n)) for n in ('hips', 'spine', 'chest', 'head', 'upperarm.l', 'hand.l', 'upperleg.l', 'lowerleg.l', 'foot.l')})

# ---- The body ----
mb, mbo = K.family('body', 0.022); mid = CH.lerp(HD, 0.5); up_ = (HD - CH).normalized(); fwd = up_.cross(V((1, 0, 0)))
if fwd.y > 0: fwd = -fwd
bl = lambda c, r, *a, **k: B(mb, c, r, *a, **k)
for s, x in SIDES:
    bl(mid + V((0.14 * s * W, 0, -0.02)) + fwd * 0.115 * W, 0.175 * W, 1.15, 0.8, 0.88); bl(mid + V((0.155 * s * W, 0, 0)) - fwd * 0.075 * W, 0.195 * W, 1.05, 1, 1.12)
    bl(SP.lerp(CH, 0.7) + V((0.16 * s * W, 0.02, 0)), 0.15 * W, 0.88, 1, 1.25); bl(HD + V((0.15 * s * W, 0.06, -0.03)), 0.135 * W, 1.35, 1, 0.78)
    ua, ue, la, le, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}')
    bl(ua + V((0.03 * s, 0, 0.03)), 0.19 * AK); K.tube(mb, ua, ue, 0.125 * AK, 0.105 * AK, 6)
    bl(ua.lerp(ue, 0.6) + V((0, -0.045, 0.02)) * AK, 0.115 * AK, 1.3, 0.9, 0.95); bl(ua.lerp(ue, 0.6) + V((0, 0.055, 0)) * AK, 0.105 * AK, 1.3, 0.9, 0.95)
    K.tube(mb, la, le, 0.115 * AK, 0.1 * AK, 6); bl(la.lerp(le, 0.4) + V((0, 0, 0.02)), 0.14 * AK, 1.3, 1, 0.95)
    c = ha.lerp(he, 0.55); bl(c, 0.115 * HK, 1.15, 1.15, 0.9, stiff=3)
    for dy in (-0.1, -0.033, 0.033, 0.1): q = he + V((0.02 * s, dy * HK, 0.02)); bl(q + V((0.035 * s, 0, 0)), 0.047 * HK); bl(q + V((0.055 * s, 0, -0.075 * HK)), 0.043 * HK)
    bl(ha.lerp(he, 0.4) + V((0.03 * s, -0.13 * HK, -0.05 * HK)), 0.052 * HK, 1.3, 1, 1)
bl(SP.lerp(CH, 0.35), 0.225 * W * (0.88 if TROLL else 1.05), 1.1, 0.88 if not GIANT else 1.0, 1.15); bl(HP + V((0, 0, 0.05)), 0.23 * W * (0.86 if TROLL else 1), 1.12, 0.94, 0.92); bl(HD + V((0, 0.0, 0.0)), 0.135 * W, 1, 1.05, 1.1)
if TROLL: bl(mid + V((0, 0.12, 0.06)), 0.23, 1.5, 0.9, 1.0)       # the hump of the shoulders
body = K.to_mesh(mbo, 'body', voxel=0.016, ratio=0.075, smooth_it=4)
K.soft_weights(body, ['hips', 'spine', 'chest', 'head'] + [f'{n}.{x}' for n in ('upperarm', 'lowerarm', 'hand') for x in 'lr'], t0={'upperarm.l': 0.3, 'upperarm.r': 0.3}, bias={'head': 1.7})
legs = []
for s, x in SIDES:
    ua, ue, la, le, fa = bh(f'upperleg.{x}'), bt(f'upperleg.{x}'), bh(f'lowerleg.{x}'), bt(f'lowerleg.{x}'), bh(f'foot.{x}'); lm, lo = K.family(f'leg.{x}', 0.018)
    kn = V((0.05 * s, -0.11, 0)) if TROLL else V((0, -0.03, 0))       # (the trolls stand with bent knees)
    K.tube(lm, ua, ue + kn, 0.175 * LK, 0.125 * LK, 8); B(lm, ua.lerp(ue + kn, 0.4) + V((0.03 * s, -0.03, 0)), 0.15 * LK, 1, 0.95, 1.3); B(lm, ue + kn, 0.105 * LK)
    K.tube(lm, la + kn, le, 0.12 * LK, 0.1 * LK, 7); B(lm, (la + kn).lerp(le, 0.4) + V((0.01 * s, 0.045 * LK, 0)), 0.12 * LK, 1, 0.95, 1.3)
    B(lm, V((fa.x, fa.y - 0.06, 0.08)), 0.12 * FK, 1.05, 1.5, 0.62)
    if TROLL:
        for k in (-0.5, 0.5): B(lm, V((fa.x + 0.12 * k * FK, fa.y - 0.25 * FK, 0.06)), 0.075 * FK, 0.9, 1.5, 0.85)       # two great toes
    elif GIANT:
        for k in range(4): B(lm, V((fa.x + 0.07 * (k - 1.5) * FK, fa.y - (0.21 - 0.02 * abs(k - 1.5)) * FK, 0.06)), 0.05 * FK, 0.95, 1.4, 0.9)
    else: B(lm, V((fa.x, fa.y - 0.17 * FK, 0.075)), 0.11 * FK, 1.0, 1.1, 0.68)
    leg = K.to_mesh(lo, f'leg.{x}', voxel=0.016, ratio=0.1, smooth_it=4)
    for a in leg.data.attributes['pid'].data: a.value = LEGS
    K.soft_weights(leg, ['hips', f'upperleg.{x}', f'lowerleg.{x}', f'foot.{x}', f'toes.{x}'], t0={f'upperleg.{x}': 0.15}); legs.append(leg)
btree, wtree = K.surface([body]), K.surface([body] + legs); LT = {'l': K.surface([legs[0]]), 'r': K.surface([legs[1]])}
bits, hair = Part('bits'), Part('hair'); loose = []

# ---- The head ----
hs = 0.88 if TROLL else 1.02 if IRON else 0.95
HC = HD + (V((0, -0.17, 0.12)) if TROLL else V((0, -0.05, 0.2)) if IRON else V((0, -0.14, 0.13)))
hp = lambda x, y, z: HC + V((x, y, z)) * hs; hm, ho = K.family('head', 0.013); hb = lambda x, y, z, r, *a, **k: B(hm, hp(x, y, z), r * hs, *a, **k); tilt = lambda a: Quaternion(V((0, 1, 0)), a)
if TROLL:
    hb(0, 0.05, 0.06, 0.155, 0.95, 1.2, 0.95); hb(0, -0.05, -0.05, 0.115, 1.0, 1.0, 1.1); hb(0, -0.1, -0.15, 0.095, 1.15, 1.0, 0.75); hb(0, -0.12, -0.22, 0.06, 1, 1, 1.0)
    hb(0, -0.19, 0.0, 0.032, 1, 1, 1.9); hb(0, -0.235, -0.065, 0.043, 1, 1.15, 0.9); hb(0, -0.245, -0.1, 0.028, 0.9, 1, 1.1)      # the long hooked nose
else:
    hb(0, 0.02, 0.05, 0.18, 0.97, 1.05, 1.0); hb(0, -0.06, -0.09, 0.135, 1.05, 1.0, 1.0); hb(0, -0.2, -0.03, 0.034, 1, 1, 1.6); hb(0, -0.225, -0.075, 0.046, 1.2, 0.95, 0.9)
for s in (1, -1):
    e = (0.066, 0.045) if TROLL else (0.074, 0.05)
    hb(e[0] * s, -0.15, e[1], 0.044, 1.5, 0.85, 0.62, rot=tilt(0.3 * s)); hb(e[0] * s, -0.19, -0.008, 0.036, 1.1, 0.9, 0.8, neg=True, stiff=3); hb(0.105 * s, -0.11, -0.065, 0.05, 1, 0.95, 0.9)
    if not TROLL: hb(0.18 * s, 0.015, 0, 0.038, 0.55, 1, 1.35)
head = K.to_mesh(ho, 'head', voxel=0.011, ratio=0.13, smooth_it=3)
for a in head.data.attributes['pid'].data: a.value = HEAD
K.rigid(head, 'head'); htree = K.surface([head]); TG = lambda p, d, L, w, pid, bone='head', part=bits, **k: K.tongue(part, p, d, L, w, pid, bone, **{'sides': 6, 'rings': 6, **k})
for s in (1, -1): loc, _ = K.hit(htree, hp(0.07 * s, -2, -0.01), V((0, 1, 0))); K.ellipsoid(bits, loc + V((0, 0.004, 0)), (0.032 * hs, 0.016 * hs, 0.018 * hs), EYE, 'head', rot=tilt(0.25 * s), seg=10, rings=6, g=1)
slab = lambda t: 1 - 0.25 * t - 0.75 * t ** 5       # a chisel's profile: broad, then cut off
if TROLL:
    for s in (1, -1):
        TG(hp(0.12 * s, 0.05, 0.03), V((0.75 * s, 0.35, 0.8)), 0.46 * hs, 0.085 * hs, HEAD, flat=0.32, bend=V((0.2 * s, 0.3, 0.3)), bendk=0.4, sides=8, rings=8, profile=lambda t: 0.55 + 1.0 * t - 1.55 * t ** 2.4)       # the ears, long and standing
        TG(hp(0.07 * s, -0.15, -0.155), V((0.75 * s, -0.7, -0.15)), 0.34 * hs, 0.04 * hs, BONE, bend=V((0.05 * s, -0.1, 1)), bendk=1.9, sides=7, rings=9)
        for k in range(2): TG(hp(0.045 * s * (k + 0.6), -0.18, -0.19), V((0, -0.4, -1)), 0.14, 0.022, HAIR, part=hair, rings=4)
    for k in range(9):         # the crest, brow to nape
        a = -0.55 + 2.35 * k / 8; q = V((0, -math.cos(a + 0.25), math.sin(a + 0.6))); q = V((0, -math.cos(a + 0.9), math.sin(a + 0.9))); loc, _ = K.hit(htree, hp(0, 0.05, 0.05) + q * 0.7, -q)
        if loc:
            for sx in (-0.014, 0.014): TG(loc - q * 0.03 + V((sx, 0, 0)), q + V((sx * 1.2, 0.3, 0.25)), (0.42 if not ORACLE else 0.36) * (1 - 0.35 * abs(k - 3.5) / 4), 0.052, HAIR, part=hair, bend=V((0, 0.8, 0)), bendk=0.7, flat=0.75, rings=6, profile=lambda t: 1 - t ** 2.2)
elif IRON:
    for j, (n_, z, L, o) in enumerate(((7, -0.09, 0.44, 0.0), (6, -0.12, 0.38, 0.055), (3, -0.13, 0.3, 0.1))):     # a beard of flat iron slabs
        for i in range(n_):
            u = (i - (n_ - 1) / 2) / ((n_ - 1) / 2); loc, _ = K.hit(htree, hp(0.155 * u, -2, z + 0.03 * abs(u)), V((0, 1, 0)))
            if loc: TG(loc + V((0, 0.03 - o, 0)), V((0.35 * u, -0.42, -1)), L * hs * (1 - 0.35 * abs(u)), 0.072, HAIR, part=hair, bend=V((-0.2 * u, 0.4, -0.4)), bendk=0.5, sides=5, rings=5, flat=0.55, profile=slab)
    for s in (1, -1): TG(hp(0.03 * s, -0.22, -0.105), V((s, -0.3, -0.45)), 0.27, 0.042, HAIR, part=hair, bend=V((0, 0, -1)), bendk=1.0, sides=5, rings=5, flat=0.7, profile=slab); TG(hp(0.03 * s, -0.2, 0.075), V((s, -0.15, 0.4)), 0.15, 0.035, HAIR, part=hair, sides=5, rings=4)
    for j, e in enumerate((0.1, 0.55, 1.0)):
        for i in range(10 - 2 * j):
            u = i / (9 - 2 * j) * 2 - 1; a = u * 1.75; q = V((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))); loc, _ = K.hit(htree, hp(0, 0.02, 0.05) + q * 0.7, -q)
            if loc: TG(loc - q * 0.03, q * 0.9 + V((0, 0.45, 0.15 - 0.75 * (1 - 0.4 * j))), 0.32, 0.075, HAIR, part=hair, bend=V((0, 0.1, -1)), bendk=1.1, sides=5, rings=5, flat=0.55, profile=slab)
else:
    # The helm: a leather cap low over the eyes, a studded band, and a ram's two horns up and out, hung with icicles
    K.lathe(bits, hp(0, 0.05, 0.1), V((0, 0.05, 1)), [(0.0, 0.175), (0.0, 0.205), (0.055, 0.21), (0.1, 0.19), (0.16, 0.13), (0.2, 0.05), (0.205, 0)], LEATHER, 'head', sides=18); ring(bits, hp(0, 0.05, 0.12), V((0, 0.05, 1)), 0.2, 0.055, 0.022, METAL, 'head', sides=18)
    for s in (1, -1):
        o_, d, bd = hp(0.1 * s, 0.03, 0.14), V((1.0 * s, 0.05, 0.62)).normalized(), V((-0.2 * s, -0.12, 1)); TG(o_, d, 1.0, 0.115, BONE, bend=bd, bendk=1.25, sides=10, rings=13, profile=lambda t: (1 - t ** 1.7) * 0.98 + 0.02)
        pts = [o_]
        for k in range(12): pts.append(pts[-1] + d * (1.0 / 12)); d = (d + bd * (1.25 / 12)).normalized()
        for k in range(1, 4): ring(bits, pts[k], pts[k + 1] - pts[k], 0.108 - 0.004 * k, 0.05, 0.022, LEATHER, 'head', sides=11)
        for k, L in zip(range(5, 11), (0.16, 0.28, 0.36, 0.26, 0.2, 0.12)): TG(pts[k] + V((0, -0.01, -0.02)), V((0.05 * s, 0, -1)), L, 0.042, ROBE, sides=5, rings=4, profile=lambda t: 1 - t)
    for j, (n_, z, L, o, w) in enumerate(((9, -0.07, 0.6, 0.0, 0.115), (8, -0.1, 0.74, 0.07, 0.12), (6, -0.1, 0.64, 0.14, 0.115), (5, -0.11, 0.46, 0.2, 0.105), (4, -0.1, 0.28, 0.245, 0.085))):      # the beard: shard on shard of ice
        for i in range(n_):
            u = (i - (n_ - 1) / 2) / ((n_ - 1) / 2); LL = L * (1 - 0.48 * abs(u)) * R.uniform(0.9, 1.08)
            TG(hp(0.21 * u, -0.1 - o - 0.05 * (1 - abs(u)), z + 0.03 * abs(u)), V((0.62 * u, -0.5, -1)), LL, w, HAIR, part=hair, bend=V((-0.35 * u, 0.42, -0.5)), bendk=0.85, sides=5, rings=6, flat=0.6, profile=lambda t: (1 - t ** 2.2) * (0.92 + 0.16 * math.sin(t * 11)))
    for s in (1, -1): TG(hp(0.03 * s, -0.24, -0.09), V((s, -0.35, -0.2)), 0.3, 0.05, HAIR, part=hair, bend=V((0, 0, -1)), bendk=1.4, sides=5, rings=6, flat=0.7)

# ---- What they wear ----
WZ = HP.z + 0.13; front = lambda z, x=0: K.hit(wtree, V((x, -2, z)), V((0, 1, 0)))[0]
def band(bone, t0, t1, th, pid, edge=None, tree=None, flare=0.0):       # a guard round a limb from t0 to t1 along it, a trim at each end
    c0, d, r0 = N.around(tree or btree, bone, t0); c1, _, r1 = N.around(tree or btree, bone, t1); L = (c1 - c0).length
    K.lathe(bits, c0, d, [(0, r0 - 0.02), (0, r0 + th + flare), (L * 0.5, max(r0, r1) + th), (L, r1 + th), (L, r1 - 0.02), (0, r0 - 0.02)], pid, bone, sides=14)
    if edge:
        for c, r in ((c0, r0 + flare), (c1, r1)): ring(bits, c, d, r + th * 0.4, 0.045, 0.026, edge, bone, sides=14)
def rune(bone, pts, w=0.021):        # a rune of cold light lying on a limb: points (along it, round it), a bar between each two
    for (t0, a0), (t1, a1) in zip(pts, pts[1:]):
        P = []
        for t, a in ((t0, a0), (t1, a1)):
            c = bh(bone).lerp(bt(bone), t); q = V((0, -math.cos(a), math.sin(a))); loc, _ = K.hit(btree, c + q * 0.7, -q); P.append((loc if loc else c + q * 0.15) + q * 0.004)
        TG(P[0], P[1] - P[0], (P[1] - P[0]).length * 1.08, w, GLOW, bone, rings=3, sides=5, profile=lambda t: 1)
hl = N.slot('r'); hd_ = (hl(0, 1, 0) - hl(0, 0, 0)).normalized()
if TROLL:
    A_, B_ = (LEATHER, TRIM)
    for s, x in SIDES:
        band(f'lowerarm.{x}', 0.25 if not ORACLE else 0.5, 0.95, 0.024, A_, B_, flare=0.02); band(f'upperarm.{x}', 0.72, 0.98, 0.016, A_, B_)
        if ORACLE:
            c, d, r = N.around(btree, f'upperarm.{x}', 0.72)
            for k in range(7): a = math.tau * k / 7; TG(c + V((0, math.cos(a) * r, math.sin(a) * r)), V((-s, 0.1 * math.cos(a), 0.1 * math.sin(a))), 0.1, 0.05, B_, f'upperarm.{x}', flat=0.4, rings=3, profile=lambda t: 1 - t)
        if not ORACLE:
            band(f'lowerleg.{x}', 0.35, 0.92, 0.024, A_, B_, tree=LT[x], flare=0.02)
        f_ = bh(f'foot.{x}')
        for k in (-0.5, 0.5): TG(V((f_.x + 0.12 * k * FK, f_.y - 0.33 * FK, 0.075)), V((0, -1, 0.1)), 0.1, 0.045, BONE, f'toes.{x}', bend=V((0, 0, -1)), bendk=0.9, rings=4)
        h, e = bh(f'hand.{x}'), bt(f'hand.{x}')
    # a harness from the shoulders to the breast, a scale panel between
    for s in (1, -1):
        P = []
        for i in range(9): t = i / 8; loc, n = K.hit(btree, V((s * (0.2 - 0.05 * t), -2, HD.z - 0.02 - t * (HD.z - SP.z - 0.02))), V((0, 1, 0))); P.append(loc + V((0, -0.012, 0)) if loc else None)
        P = [p for p in P if p]; N.panel(bits, P, 0.038, 0.014, B_, 'chest')
    if not ORACLE:
        N.girdle(bits, btree, WZ, -0.006, 0.1, 0.03, A_, 'hips'); N.girdle(bits, btree, WZ + 0.05, -0.004, 0.025, 0.04, B_, 'hips'); f = front(WZ - 0.02)
        for s, x in SIDES:
            for j in range(2): q = V((s * 0.24, -0.06, WZ - 0.03 - 0.02 * j)); loc, _ = K.hit(wtree, V((s * 1.2, -0.03, WZ - 0.06)), V((-s, 0, 0))); TG((loc or q) + V((0.01 * s, -0.09 + 0.16 * j, 0)), V((0.22 * s, 0, -1)), 0.4, 0.13, A_, 'hips', flat=0.22, rings=5, profile=slab)
        loc = f; N.panel(bits, [loc + V((0, -0.03 - 0.03 * i, -0.02 - 0.1 * i)) for i in range(5)], 0.12, 0.014, ROBE, ['hips'] * 5, taper=0.3)
        # a flanged mace, and a round shield of pale wood in a bronze rim
        N.haft(bits, hl, -0.3, 0.72, 0.03, WOOD, 'hand.r'); c = hl(0, 0.8, 0); K.ellipsoid(bits, c, (0.12, 0.12, 0.12), METAL, 'hand.r', seg=10, rings=7, g=0.6); u, w = K.frame(hd_)
        for j in (-1, 0, 1):
            for k in range(6): a = math.tau * (k + 0.5 * j) / 6; q = u * math.cos(a) + w * math.sin(a); TG(c + hd_ * 0.06 * j + q * 0.08, q + hd_ * 0.55 * j, 0.16, 0.05, METAL, 'hand.r', sides=4, rings=3, profile=lambda t: 1 - t)
        TG(c + hd_ * 0.08, hd_, 0.18, 0.06, METAL, 'hand.r', sides=4, rings=3, profile=lambda t: 1 - t)
        ML = N.slot('l'); ax = (ML(0, 0, 1) - ML(0, 0, 0)).normalized(); r = 0.37; o = ML(0, 0, 0.09)
        K.lathe(bits, o, ax, [(0, 0), (0, r * 0.9), (0.03, r * 0.9), (0.07, 0.1), (0.075, 0)], SHIELD, 'hand.l', sides=20); K.lathe(bits, o - ax * 0.015, ax, [(0, r * 0.88), (0, r), (0.06, r), (0.06, r * 0.88), (0, r * 0.88)], METAL, 'hand.l', sides=20); K.ellipsoid(bits, o + ax * 0.06, (0.1, 0.1, 0.06), METAL, 'hand.l', rot=V((0, 0, 1)).rotation_difference(ax), seg=12, rings=6, g=0.8)
    else:
        loose.append(N.skirt(wtree, WZ + 0.02, WZ - 0.05, 0.44, ROBE, off=0.045)); N.girdle(bits, btree, WZ + 0.02, 0.012, 0.085, 0.03, TRIM, 'hips'); f = front(WZ + 0.02); K.ellipsoid(bits, f + V((0, -0.055, 0)), (0.075, 0.03, 0.055), LEATHER, 'hips', seg=10, rings=6, g=0.8)
        for k in range(15):       # the zigzag hem of the tunic over the robe
            a = math.tau * k / 15; q = V((math.sin(a), -math.cos(a), 0)); loc, _ = K.hit(wtree, V((0, 0, WZ - 0.02)) + q * 0.7, -q)
            if loc: TG(loc + q * 0.025, V((q.x * 0.3, q.y * 0.3, -1)), 0.28 if k % 2 else 0.2, 0.095, TRIM if k % 2 else BODY, 'hips', flat=0.25, rings=4, profile=lambda t: 1 - t)
if IRON:
    for s, x in SIDES:
        ua = bh(f'upperarm.{x}'); c = ua + V((0.05 * s, 0, 0.11))
        K.ellipsoid(bits, c, (0.25, 0.27, 0.2), LEATHER, f'upperarm.{x}', rot=tilt(0.35 * s), seg=14, rings=8, g=0.6)
        for k in range(5): a = -1.2 + 0.6 * k; K.ellipsoid(bits, c + V((0.14 * s, 0.24 * math.sin(a), 0.16 * math.cos(a) - 0.02)), (0.024, 0.024, 0.024), METAL, f'upperarm.{x}', seg=6, rings=4, g=1)
        band(f'lowerarm.{x}', 0.45, 1.05, 0.035, LEATHER, METAL, flare=0.03)
        rune(f'upperarm.{x}', [(0.45, 1.2), (0.62, 0.2), (0.8, 1.0), (0.98, 0.1)]); rune(f'upperarm.{x}', [(0.55, 1.5), (0.8, 1.9), (0.95, 1.2)]); rune(f'lowerarm.{x}', [(0.02, 0.9), (0.2, 0.0), (0.38, 0.9)]); rune(f'lowerarm.{x}', [(0.05, 1.8), (0.25, 1.2), (0.4, 1.9)])
        c, d, r = N.around(btree, f'lowerarm.{x}', 0.72); P = [c + V((s * 0.075 * math.cos(a), -math.cos(0.9) * (r + 0.045), math.sin(0.9) * (r + 0.045))) + V((0, -math.sin(0.9), -math.cos(0.9))) * 0.075 * math.sin(a) for a in [math.tau * k / 6 for k in range(7)]]
        for p, q in zip(P, P[1:]): TG(p, q - p, (q - p).length * 1.1, 0.016, GLOW, f'lowerarm.{x}', rings=3, sides=5, profile=lambda t: 1)       # a ring of light on the gauntlet
        band(f'lowerleg.{x}', 0.0, 0.62, 0.035, LEATHER, None, tree=LT[x], flare=0.025); kz = bh(f'lowerleg.{x}'); K.ellipsoid(bits, kz + V((0, -0.13, 0.03)), (0.085, 0.045, 0.1), METAL, f'lowerleg.{x}', seg=9, rings=6, g=0.5)
    N.girdle(bits, btree, WZ - 0.01, -0.006, 0.17, 0.045, LEATHER, 'hips'); f = front(WZ - 0.01)
    K.ellipsoid(bits, f + V((0, -0.045, 0)), (0.2, 0.05, 0.14), METAL, 'hips', seg=14, rings=7, g=0.4); o = f + V((0, -0.1, 0))
    for pts in ([(-0.08, -0.065), (-0.08, 0.065), (0, -0.005), (0.08, 0.065), (0.08, -0.065)], [(-0.08, -0.065), (0, 0.02), (0.08, -0.065)]):      # the rune in the buckle
        for (a, b), (c_, d_) in zip(pts, pts[1:]): TG(o + V((a, 0, b)), V((c_ - a, 0, d_ - b)), math.hypot(c_ - a, d_ - b) * 1.08, 0.016, GLOW, 'hips', rings=3, sides=5, profile=lambda t: 1)
    for k in range(10):
        a = math.tau * (k + 0.5) / 10
        if k in (0, 9): continue       # (the buckle's place)
        q = V((math.sin(a), -math.cos(a), 0)); loc, _ = K.hit(wtree, V((0, 0, WZ - 0.08)) + q * 0.7, -q)
        if loc: TG(loc + q * 0.015, V((q.x * 0.35, q.y * 0.35, -1)), 0.24, 0.115, LEATHER, 'hips', flat=0.25, rings=4, profile=slab)
    if RUNNER:
        for s, x in SIDES:
            h, e = bh(f'hand.{x}'), bt(f'hand.{x}')
            for k in range(6): a = math.tau * k / 6; TG(h.lerp(e, 0.8) + V((0, 0.13 * math.cos(a), 0.12 * math.sin(a))), V((0.6 * s, 0.6 * math.cos(a), 0.8 + 0.5 * math.sin(a))), 0.24 + 0.08 * (k % 2), 0.034, GLOW, f'hand.{x}', bend=V((0, 0.3, 1)), bendk=1.4, rings=5)
    else:
        N.haft(bits, hl, -0.28, 0.42, 0.034, METAL, 'hand.r'); u, w = K.frame(hd_)
        N.haft(bits, hl, 0.4, 0.86, 0.075, GLOW, 'hand.r', r1=0.09)
        for k in range(6):
            a = math.tau * k / 6; q = u * math.cos(a) + w * math.sin(a)
            for y in (0.42, 0.6, 0.76): TG(hl(0, y, 0) + q * 0.07, q + hd_ * 0.7, 0.19, 0.055, METAL, 'hand.r', sides=4, rings=4, profile=lambda t: 1 - t ** 1.4)
        ring(bits, hl(0, 0.41, 0), hd_, 0.03, 0.06, 0.07, METAL, 'hand.r', sides=10)
if GIANT:
    for s, x in SIDES:
        ua = bh(f'upperarm.{x}'); c = ua + V((0.0 * s, 0, 0.19))         # the mantle: a great stitched hide over each shoulder, its frosted fleece hanging
        K.ellipsoid(bits, c, (0.38, 0.38, 0.25), LEATHER, f'upperarm.{x}', rot=tilt(0.42 * s), seg=16, rings=9, g=0.6)
        tufts(bits, c + V((0.06 * s, 0, -0.06)), V((0.75 * s, 0, -0.7)), 0.33, 18, 0.24, 0.12, FUR, f'upperarm.{x}', out=0.35)
        for k in range(3): TG(c + V((0.1 * s - 0.1 * k * s, -0.3, -0.16)), V((0, -0.1, -1)), 0.2 + 0.06 * k, 0.034, ROBE, f'upperarm.{x}', sides=5, rings=4, profile=lambda t: 1 - t)
        band(f'lowerarm.{x}', 0.18, 0.95, 0.045, LEATHER, FUR, flare=0.03)
        for t in (0.42, 0.68):
            c, d, r = N.around(btree, f'lowerarm.{x}', t); ring(bits, c, d, r + 0.035, 0.05, 0.03, WOOD, f'lowerarm.{x}', sides=14)
            for a in (0.3, 1.3): q = V((0, -math.cos(a), math.sin(a))); K.ellipsoid(bits, c + q * (r + 0.07), (0.035, 0.03, 0.035), METAL, f'lowerarm.{x}', seg=6, rings=5, g=0.9)
    for s in (1, -1):           # the hide crossing the breast
        P = []
        for i in range(8): t = i / 7; loc, n = K.hit(btree, V((s * (0.4 - 0.28 * t), -2, HD.z + 0.02 - t * (HD.z - CH.z + 0.1))), V((0, 1, 0))); loc and P.append(loc + V((0, -0.02, 0)))
        N.panel(bits, P, 0.13, 0.025, LEATHER, 'chest'); 
        for p in P[1::2]: TG(p + V((-0.1 * s, -0.02, 0)), V((-0.6 * s, -0.4, -1)), 0.16, 0.07, FUR, 'chest', flat=0.5, rings=4)
    N.girdle(bits, btree, WZ + 0.03, -0.006, 0.3, 0.05, WOOD, 'hips'); N.girdle(bits, btree, WZ + 0.17, 0.0, 0.05, 0.065, FUR, 'hips'); f = front(WZ + 0.02)
    K.lathe(bits, f + V((0, 0.0, 0)), V((0, -1, 0)), [(0, 0.21), (0.085, 0.21), (0.1, 0.17), (0.08, 0.15), (0.115, 0.08), (0.135, 0.0)], METAL, 'hips', sides=18)
    for k in range(10):
        a = math.tau * k / 10 + 0.55
        if abs(math.atan2(math.sin(a), math.cos(a))) < 0.5: continue
        q = V((math.sin(a), -math.cos(a), 0)); loc, _ = K.hit(btree, V((0, 0, WZ + 0.03)) + q * 0.9, -q)
        if loc: K.ellipsoid(bits, loc + q * 0.05, (0.105, 0.09, 0.12), METAL if k % 2 else BONE, 'hips', seg=9, rings=6, g=0.7)       # plates and skulls round the girdle
    for k in range(15):
        a = math.tau * k / 15; q = V((math.sin(a), -math.cos(a), 0)); loc, _ = K.hit(wtree, V((0, 0, WZ - 0.1)) + q * 0.9, -q)
        if loc: TG(loc + q * 0.02, V((q.x * 0.3, q.y * 0.3, -1)), 0.24 + 0.06 * (k % 2), 0.14, FUR if k % 2 else LEATHER, 'hips', flat=0.3, rings=5, profile=lambda t: 1 - t ** 3)
    c, d, r = N.around(LT['r'], 'lowerleg.r', 0.1); tufts(bits, c, V((0, 0, -1)), r - 0.03, 14, 0.24, 0.085, FUR, 'lowerleg.r', out=0.5); band('lowerleg.r', 0.3, 0.9, 0.035, LEATHER, FUR, tree=LT['r']); kz = bh('lowerleg.r'); K.ellipsoid(bits, kz + V((0, -0.2, -0.03)), (0.11, 0.06, 0.12), BONE, 'lowerleg.r', seg=10, rings=6, g=0.8)
    for j in range(5):       # the other shin in courses of iron
        t = 0.05 + 0.2 * j; c, d, r = N.around(LT['l'], 'lowerleg.l', min(t, 0.95)); ring(bits, c, d, r - 0.01, 0.085, 0.055, METAL, 'lowerleg.l', sides=12, bulge=0.012)
        for k in range(8): a = math.tau * k / 8; K.ellipsoid(bits, c + V((math.cos(a) * (r + 0.055), math.sin(a) * (r + 0.055), 0)), (0.03, 0.03, 0.05), METAL, 'lowerleg.l', seg=5, rings=4, g=1)
    # The axe: a bone haft and one great block of ice
    N.haft(bits, hl, -0.35, 0.95, 0.045, BONE, 'hand.r', wob=0.006)
    pts = [(-0.05, 0.62), (0.16, 0.6), (0.42, 0.46), (0.56, 0.68), (0.54, 0.98), (0.36, 1.12), (0.12, 1.02), (-0.08, 1.05), (-0.16, 0.84)]; m = len(pts); cx, cy = 0.2, 0.82
    vs = [hl(a, b, z * 0.02) for z in (1, -1) for a, b in pts] + [hl(cx, cy, 0.1), hl(cx, cy, -0.1)]
    bits.add(vs, [(i, (i + 1) % m, 2 * m) for i in range(m)] + [((i + 1) % m + m, i + m, 2 * m + 1) for i in range(m)] + [(i, i + m, (i + 1) % m + m, (i + 1) % m) for i in range(m)], GLOW, [1] * (2 * m) + [0, 0], 'hand.r')

parts = [body, head] + legs + loose + [bits.build(), hair.build()]
def paint(b):
    b.ao = np.where((b.pid == LEATHER)[..., None], np.maximum(b.ao, 0.55), b.ao); b.occ = 0.5 + 0.5 * ss(0.1, 0.85, b.ao)      # (pads raised in the rest pose lie against the head: no soot for that)
    z, x, y, ax = b.z, b.x, b.y, b.ax; n2 = b.noise(13.0, 2, 6); fr = ss(0.0, 0.5, b.front); hz = z - HC.z; one = np.ones_like(b.pos)
    lines = lambda k: (line(ax, 0.012) * ss(SP.z - 0.05, SP.z + 0.05, z) * ss(HD.z - 0.05, HD.z - 0.12, z) + line(np.mod(z - SP.z, 0.12) - 0.06, 0.011) * ss(0.15 * W, 0.1 * W, ax) * ss(CH.z + 0.04, CH.z, z)) * fr * k
    bone = b.horn(rgb(120, 96, 66), rgb(214, 196, 156), rgb(250, 242, 218))
    mouth = np.exp(-((ax / 0.075) ** 4 + ((hz + (0.13 if TROLL else 0.125)) / 0.012) ** 2)) * fr
    if TROLL:
        skin = b.hide(rgb(22, 52, 110), rgb(54, 128, 200), rgb(134, 206, 240), 5.0) * b.occ; skin = mix(skin, rgb(26, 58, 118), np.clip(lines(0.6), 0, 1))
        hd = mix(skin, rgb(20, 34, 72), np.exp(-(((ax - 0.062) / 0.036) ** 2 + ((hz + 0.005) / 0.022) ** 2)) * fr * 0.8); hd = mix(hd, rgb(14, 18, 40), mouth * 0.9); hd = mix(hd, rgb(120, 110, 190), ss(0.6, 1.0, b.g) * (ax > 0.16) * 0.5)
        if ORACLE:
            crest = b.fur(rgb(110, 30, 14), rgb(214, 84, 30), rgb(255, 176, 84)); gold = b.metal(rgb(150, 100, 34), rgb(246, 206, 104)); robe = b.hide(rgb(92, 72, 44), rgb(188, 160, 104), rgb(232, 210, 156), 6.0); robe = robe * (0.9 + 0.1 * np.sin(np.arctan2(x, -y) * 18))
            hem = ss(0.3, 0.29, z); robe = mix(robe, rgb(96, 52, 34) * (0.75 + 0.4 * (np.sin(np.arctan2(x, -y) * 40) > 0)), hem); tun = (z > SP.z - 0.1) & (z < HD.z - 0.02) & (ax < 0.24); base = np.where(tun, mix(rgb(32, 74, 150), rgb(70, 130, 206), b.up * 0.5 + 0.5) * b.occ, skin)
            zig = np.abs(np.mod(ax, 0.1) - 0.05); base = np.where(tun & (np.abs(z - CH.z - 0.03 - zig) < 0.045), gold, base); lea = mix(rgb(96, 44, 26), rgb(172, 92, 48), b.g) * b.occ
        else:
            crest = b.fur(rgb(10, 22, 60), rgb(28, 62, 128), rgb(80, 130, 200)); gold = b.metal(rgb(24, 92, 116), rgb(104, 206, 222)); robe = b.hide(rgb(60, 54, 96), rgb(140, 134, 178), rgb(196, 192, 222), 7.0); sc = np.sin(z * 90 + np.sin(x * 90) * 1.4) * 0.5 + 0.5; sc2 = np.sin(x * 80 + y * 80) * 0.5 + 0.5
            lea = mix(rgb(26, 20, 58), rgb(92, 72, 150), sc * 0.6 + sc2 * 0.4) * b.occ; panel = (ax < 0.17 - 0.12 * ss(CH.z, HD.z, HD.z - z + CH.z)) & (z > CH.z - 0.02) & (z < HD.z - 0.08) & (b.front > 0.05); base = np.where(panel, lea, skin)
        lg = np.where(z < 0.0, skin, skin); wood = mix(rgb(56, 40, 30), rgb(118, 86, 58), b.strands(10.0, 4)) * b.occ; sh = b.hide(rgb(120, 104, 78), rgb(210, 198, 168), rgb(244, 238, 220), 8.0) * (1 - 0.35 * line(np.mod(x + 0.05, 0.12) - 0.06, 0.006))
        return b.layer(base, ((LEGS, lg), (HEAD, hd), (HAIR, crest), (LEATHER, lea), (TRIM, gold), (METAL, b.metal(rgb(70, 76, 90), rgb(214, 220, 228))), (ROBE, robe), (BONE, bone), (WOOD, wood), (SHIELD, sh), (EYE, rgb(255, 214, 120) * one)))
    if IRON:
        stone = b.hide(rgb(24, 22, 26), rgb(84, 76, 78), rgb(140, 130, 126), 5.0) * b.occ; stone = mix(stone, rgb(30, 26, 32), ss(0.62, 0.75, n2) * 0.5); arm = (ax > 0.3); cuir = b.hide(rgb(30, 22, 24), rgb(84, 62, 60), rgb(132, 106, 98), 6.0) * b.occ
        cuir = mix(cuir, rgb(24, 16, 18), np.clip(line(np.mod(z - SP.z, 0.1) - 0.05, 0.01) + line(ax - 0.12, 0.008), 0, 1) * 0.7 * (z < CH.z + 0.12)); base = np.where(arm, stone, cuir); lg = np.where(z < 0.16, cuir * 0.75, cuir)
        hd = mix(stone, rgb(150, 138, 130), 0.25 * fr) * b.occ; hd = mix(hd, rgb(16, 20, 36), np.exp(-(((ax - 0.07) / 0.045) ** 2 + ((hz + 0.01) / 0.026) ** 2)) * fr * 0.8); hd = mix(hd, rgb(60, 170, 255), mouth * 0.9)
        beard = b.horn(rgb(76, 48, 30), rgb(156, 104, 66), rgb(222, 176, 124)) if RUNNER else b.horn(rgb(78, 76, 70), rgb(172, 168, 150), rgb(238, 234, 212)); beard = beard * (0.88 + 0.2 * b.strands(14.0, 3))
        blue = mix(rgb(30, 130, 255), rgb(130, 220, 255), 0.35 + 0.3 * b.up)
        return b.layer(base, ((LEGS, lg), (HEAD, hd), (HAIR, beard), (LEATHER, b.hide(rgb(28, 24, 28), rgb(82, 72, 74), rgb(136, 122, 118), 7.0) * b.occ), (METAL, b.metal(rgb(50, 46, 52), rgb(150, 142, 146))), (GLOW, blue * one), (EYE, rgb(110, 210, 255) * one)))
    skin = b.hide(rgb(70, 72, 92), rgb(142, 140, 156), rgb(198, 196, 206), 5.0) * b.occ; lea = b.hide(rgb(34, 26, 28), rgb(100, 80, 72), rgb(152, 128, 112), 6.0) * b.occ; st = line(np.mod(x + 0.5 * y + 0.3 * z, 0.19) - 0.095, 0.008); lea = mix(mix(lea, rgb(30, 22, 24), st * 0.8), rgb(196, 176, 140), st * line(np.mod(z - 0.3 * x, 0.05) - 0.025, 0.012) * 0.9)
    wrap = b.hide(rgb(56, 44, 44), rgb(132, 108, 100), rgb(184, 162, 146), 7.0) * b.occ; wrap = mix(wrap, rgb(48, 36, 38), line(np.mod(ax * 1.0 + 0.25 * y, 0.14) - 0.07, 0.01) * 0.8)     # the arms bound in a dozen skins
    base = np.where((ax > 0.45), wrap, np.where(z < SP.z + 0.1, lea, skin)); lg = np.where(z > 0.24, lea, b.hide(rgb(70, 64, 70), rgb(140, 130, 132), rgb(196, 190, 190)) * b.occ); lg = mix(lg, rgb(214, 226, 240), ss(0.62, 0.72, n2) * (z < 0.3) * 0.7)
    hd = mix(skin, rgb(18, 24, 48), np.exp(-(((ax - 0.07) / 0.05) ** 2 + ((hz + 0.01) / 0.03) ** 2)) * fr * 0.85)
    ice = mix(mix(rgb(48, 128, 200), rgb(120, 196, 240), ss(0.0, 0.5, b.g)), rgb(226, 246, 255), ss(0.45, 1.0, b.g * 0.6 + 0.5 * np.clip(b.up, 0, 1) + 0.2 * b.front)) * (0.62 + 0.38 * b.occ)
    horn = b.horn(rgb(66, 54, 50), rgb(134, 116, 100), rgb(196, 182, 160), 70.0); horn = mix(horn, rgb(214, 232, 246), ss(0.5, 0.8, b.up) * 0.35)
    return b.layer(base, ((LEGS, lg), (HEAD, hd), (HAIR, ice), (ROBE, ice), (LEATHER, lea), (METAL, b.metal(rgb(66, 70, 82), rgb(206, 212, 222))), (FUR, mix(b.fur(rgb(96, 92, 100), rgb(176, 172, 176), rgb(236, 240, 248), 12.0), rgb(206, 228, 248), 0.25 * b.g)), (BONE, horn), (WOOD, mix(rgb(40, 28, 24), rgb(98, 70, 54), b.g + 0.2) * b.occ), (GLOW, mix(rgb(206, 250, 255), rgb(70, 204, 244), b.g) * one), (EYE, rgb(120, 220, 255) * one)))
N.finish(FORM, parts, paint, glow=[EYE, GLOW], strength=0.7, warp=(lambda ps: N.grow(ps, 'head', HD, (1.12, 1.12, 1.12), (0, -0.08, 0.13))) if GIANT else None)
