# Outland's four-footed beasts, in the broad Burning Crusade style, on the bull, stag and wolf rigs of Quaternius's Ultimate
# Animated Animals (KayKit has no quadruped), their neck, head and tail bones moved to each beast's, the packs' clips kept.
# Smooth metaball bodies (elemkit.py) with what grows on them, one painted atlas:
#
#   clefthoof    a hill of brown fur, highest at the shoulder, the head carried low: ridges of hide across the neck and
#                brow, a short horn on the nose, an underbite of blunt teeth, cloven feet, a ragged tail.   (Bull)
#   elekk        Nagrand's blue-grey elephant: two straight horns up from the brow, two tusks thrust forward, a short
#                ringed trunk, small finned ears, smooth hide.                                             (Bull)
#   talbuk       a proud antelope: ringed horns swept up and back, a white mane and beard, striped flanks, dark shaggy
#                fetlocks.                                                                                 (Stag)
#   helboar      a red boar of Hellfire: long black spikes standing from the shoulders, a black crest and beard, a ringed
#                snout, tusks, black legs.                                                                 (Bull)
#   warpstalker  a stout lizard with a lion's build: a blunt scaled head, two rows of tall spines, banded legs, a tail
#                ending in a fin.                                                                          (Wolf)
#
#   python scripts/blender/outbeasts.py <dir with the .gltf rigs> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import bpy, math, sys, os, random
import numpy as np
from mathutils import Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K, northkit as N
from elemkit import V, Part, rgb, mix, ss
X = V((1, 0, 0)); R = random.Random(5)
FUR, HORN, PLATE, EYE, NAIL, NOSE, HEAD, SKIN, FIN, TOOTH, SPIKE, MOUTH = 3, 4, 6, 5, 7, 8, 9, 10, 11, 12, 13, 14


class Beast:
    """`neck`: four joints from the shoulders to the head; `hf`: which way the head points; `trunk`: metaballs (y, z, r, sx, sy, sz);
    `legs`: (half the track, front radii, back radii), three down each leg; `rump`: where the tail leaves."""
    def __init__(b, rigname, form, neck, hf, trunk, legs, rump, u=1.0, throat=(0.8, 0.6), head_len=0.9, voxel=0.055, ratio=0.09, hoof=False, drop=0.3, power=5, tail_down=0.0, low=1.0, splay=0.0):
        # (`low` brings the rig down nearer the ground, legs and all; `splay` sets the knees out to the sides, as a lizard's.)
        b.form, b.u, b.rig = form, u, K.adopt(f'{SRC}/{rigname}.gltf', OUT, 'Beast_Rig', 'AnimalArmature'); b.WOLF = rigname == 'Wolf'
        K.POS, K.AO_DIST = 0.075 / u, 0.6 * u; b.H, b.hf = V(neck[3]), V(hf).normalized(); NK = [V(p) for p in neck]; b.up = b.hf.cross(X).normalized(); b.up = -b.up if b.up.z < 0 else b.up; b.q = V((0, 1, 0)).rotation_difference(b.hf)
        def shape(eb):
            if low != 1:
                for e in eb: e.use_connect = False
                for e in eb: e.head.z *= low; e.tail.z *= low
            for i in range(3): q = eb[f'Neck{i + 1}']; q.use_connect = False; q.head, q.tail = NK[i], NK[i + 1]
            h = eb['Head']; h.use_connect = False; h.head = NK[3]; h.tail = NK[3] + b.hf * head_len
            T = sorted((e for e in eb if e.name.startswith('Tail')), key=lambda e: e.name); off = V(rump) - T[1].head
            for e in T: e.use_connect = False
            for e in T: e.head += off; e.tail += off
        N.edit(shape); b.tails = sorted(e.name for e in b.rig.data.bones if e.name.startswith('Tail'))
        mb, mo = K.family('body', 0.07 * u); B = lambda p, r, *a, **k: K.blob(mb, V(p), r, *a, **k); b.B = B
        for y, z, r, sx, sy, sz in trunk: B((0, y, z), r, sx, sy, sz)
        lx, fr, br = legs; b.lx = lx; b.foot = {}
        for s, x in ((1, 'L'), (-1, 'R')):
            for nm, rr in (('Front', fr), ('Back', br)):
                S_ = K.seg
                if nm == 'Front': a, k, f = S_(f'FrontUpperLeg.{x}')[0], S_(f'FrontLowerLeg.{x}')[0], S_(f'IKFrontLeg.{x}')[0]
                else: a, k, f = S_(f'BackLeg.{x}')[1], S_(f'BackLowerLeg.{x}')[0], S_(f'IKBackLeg.{x}')[0]; top = S_(f'BackLeg.{x}')[0]
                a, k, f = (V(((lx + o * splay) * s, p.y, p.z)) for p, o in ((a, 0), (k, 1), (f, 0.75))); f.z = 0.32 * u * min(1, low * 1.15); b.foot[nm + x] = f
                if nm == 'Back': B((lx * s * 0.8, top.y + 0.05 * u, top.z - 0.3 * u), rr[0] * 1.25, 0.8, 1.1, 1.2)
                else: B((lx * s * 0.85, a.y, a.z), rr[0] * 1.2, 0.8, 1.05, 1.2)
                K.tube(mb, a, k, rr[0], rr[1], 6); K.tube(mb, k, f, rr[1] * 0.95, rr[2], 6)
                if not hoof: B((f.x, f.y - 0.12 * u, 0.2 * u), rr[2] * 1.25, 1.05, 1.35, 0.6)
        K.tube(mb, NK[0] + V((0, 0, -drop * u)), NK[3] - b.hf * 0.1 * u + V((0, 0, -drop * 0.6 * u)), throat[0], throat[1], 6, sx=0.92)
        b.body = K.to_mesh(mo, 'body', voxel=voxel * u, ratio=ratio, smooth_it=4)
        TR = ['Back', 'Torso', 'Torso2', 'Torso3', 'Neck1', 'Neck2', 'Neck3', 'Head']; b.spine = TR[:-1]; LG = ['FrontUpperLeg', 'FrontLowerLeg', 'BackLeg', 'BackUpperLeg', 'BackLowerLeg']; BN = TR + [f'{n}.{q}' for n in LG for q in 'LR']
        K.soft_weights(b.body, BN, power=power, t0={f'{n}.{q}': 0.3 for n in ('FrontUpperLeg', 'BackLeg') for q in 'LR'}, bias={'Head': 1.5}); vg = b.body.vertex_groups
        for v in b.body.data.vertices:
            z = v.co.z / u / low; o = 'R' if v.co.x > 0 else 'L'
            if z < 2.2 * (0.75 if b.WOLF else 1):
                for n in BN:
                    if n.endswith('.' + o): vg[n].remove([v.index])
            if z < (1.0 if b.WOLF else 1.5):
                for n in TR: vg[n].remove([v.index])
        bpy.context.view_layer.objects.active = b.body; bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
        b.bt = K.surface([b.body]); b.bits = Part('bits'); b.hair = Part('hair')
    hp = lambda b, f, x, u: b.H + (b.hf * f + X * x + b.up * u) * b.u
    def head(b, fn, voxel=0.035, ratio=0.12):
        hm, ho = K.family('head', 0.05 * b.u); fn(lambda f, x, u, r, sx=1, sy=1, sz=1, **k: K.blob(hm, b.hp(f, x, u), r * b.u, sx, sy, sz, rot=b.q, **k)); b.hm = K.to_mesh(ho, 'head', voxel=voxel * b.u, ratio=ratio, smooth_it=3)
        for a in b.hm.data.attributes['pid'].data: a.value = HEAD
        K.rigid(b.hm, 'Head'); b.ht = K.surface([b.hm])
    def tg(b, p, d, L, w, pid, bone='Head', part=None, **k): K.tongue(part or b.bits, V(p), V(d), L * b.u, w * b.u, pid, bone, **{'sides': 6, 'rings': 5, **k})
    def path(b, pts, radii, pid, bone='Head', sides=8, flat=1.0, n0=X, g0=0.0, g1=1.0):
        vs, gs, fs = [], [], []; n = len(pts); bn = []
        for i, (p, r) in enumerate(zip(pts, radii)):
            t = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized(); sd = V(n0).cross(t).normalized(); nn = t.cross(sd).normalized(); fl = flat[i] if isinstance(flat, (list, tuple)) else flat
            for k in range(sides): a = math.tau * k / sides; vs.append(p + (sd * math.cos(a) + nn * math.sin(a) * fl) * r * b.u); gs.append(g0 + (g1 - g0) * i / (n - 1)); bn.append(bone if isinstance(bone, str) else bone[min(len(bone) - 1, i * len(bone) // n)])
        for i in range(n - 1):
            for k in range(sides): a, c = i * sides + k, i * sides + (k + 1) % sides; fs.append((a, c, c + sides, a + sides))
        fs += [tuple(range(sides))[::-1], tuple(range((n - 1) * sides, n * sides))]; b.bits.add(vs, fs, pid, gs, bn)
    def eye(b, f, x, u, r):
        for s in (1, -1):
            d = (X * s + b.hf * 0.35 + b.up * 0.1).normalized(); loc, n = K.hit(b.ht, b.hp(f, x * s, u) + d * 1.5 * b.u, -d)
            if loc: K.ellipsoid(b.bits, loc - n * r * 0.25 * b.u, tuple(q * r * b.u for q in (0.75, 1.1, 0.8)), EYE, 'Head', rot=b.q, seg=10, rings=7, g=1.0)
    def near(b, p): return min(b.spine, key=lambda n: K.dist_seg(p, *K.seg(n)))
    def lock(b, y, z, s, L, w, out=0.35, ang=0.0, pid=FUR, back=0.12):
        d = V((s * math.cos(ang), math.sin(ang), 0)); loc, n = K.hit(b.bt, V((0, y, z)) + d * 4, -d)
        if loc: b.tg(loc - n * w * 0.35 * b.u, n * out + V((0, back, -1)), L * R.uniform(0.85, 1.15), w, pid, b.near(loc), b.hair, bend=V((-0.15 * s, back, -1)), bendk=0.6, flat=0.42, profile=lambda t: (1 - t ** 2.0) * (0.9 + 0.25 * math.sin(t * 5)))
    def rows(b, spec, **k):
        for y0, y1, n, z0, z1, L, w in spec:
            for i in range(n):
                t = i / max(1, n - 1)
                for s in (1, -1): b.lock(y0 + (y1 - y0) * t + R.uniform(-0.06, 0.06) * b.u, z0 + (z1 - z0) * t + R.uniform(-0.08, 0.08) * b.u, s, L, w, **k)
    def top(b, y, x=0.0): return K.hit(b.bt, V((x, y, 9)), V((0, 0, -1)))[0]
    def back(b, ys, L, w, pid, x=0.0, d=(0, 0.6, 1), **k):       # what stands along the back at each y
        for i, y in enumerate(ys):
            c = b.top(y, x)
            if c: LL = L(i / max(1, len(ys) - 1)) if callable(L) else L; dd = V(d); dd.x = d[0] * (1 if x > 0 else -1); b.tg(c - V((0, 0, 0.1 * b.u)), dd, LL, w, pid, b.near(c), b.hair if pid == FUR else None, **k)
    def toes(b, n, r, pid=NAIL, claw=0.0):
        for k_, f in b.foot.items():
            bone = ('FrontLowerLeg.' if 'Front' in k_ else 'BackLowerLeg.') + k_[-1]
            for i in range(n):
                q = i - (n - 1) / 2; a = q * (0.75 if n > 2 else 0.9)
                if claw: b.tg((f.x + 0.2 * b.u * math.sin(a) * 1.4, f.y - (0.12 + 0.3 * math.cos(a)) * b.u, 0.16 * b.u), (math.sin(a) * 0.6, -math.cos(a), 0.1), claw, r, pid, bone, bend=V((0, 0, -1)), bendk=1.2)
                elif n == 2: K.ellipsoid(b.bits, V((f.x + r * 0.72 * (1 if i else -1) * b.u, f.y - 0.12 * b.u, r * 0.72 * b.u)), (r * 0.85 * b.u, r * 1.6 * b.u, r * 0.85 * b.u), pid, bone, seg=9, rings=6, g=0.5)
                else:
                    d = V((-math.sin(a), math.cos(a), 0)); c = K.hit(b.bt, V((f.x, f.y, 0.2 * b.u)) - d * 3 * b.u, d)[0]; c and K.ellipsoid(b.bits, c + d * 0.05 * b.u - V((0, 0, 0.05 * b.u)), (r * b.u,) * 3, pid, bone, seg=9, rings=6, g=0.6)
    def tail(b, r0, L=None, pid=SKIN, tuft=None, n=None, prof=lambda t: 1 - 0.75 * t, flat=1.0):
        T = b.tails[1:n]; P = [K.seg(T[0])[0] + V((0, -0.2, 0)) * b.u] + [K.seg(t)[1] for t in T]; P = curve(P, 12); b.path(P, [r0 * prof(i / 11) for i in range(12)], pid, T, flat=flat); return P, T
    def ease(b, k, clips=('Attack_Headbutt',)):
        """The neck's turn in these clips scaled by k (a head carried low has less far to go)."""
        for c in clips:
            for bag in bpy.data.actions[c].layers[0].strips[0].channelbags:
                for fc in bag.fcurves:
                    if any(f'"{n}"' in fc.data_path for n in ('Neck1', 'Neck2', 'Neck3', 'Head')) and fc.data_path.endswith('quaternion') and fc.array_index:
                        for q in fc.keyframe_points: q.co.y *= k; q.handle_left.y *= k; q.handle_right.y *= k
    def paint(b, painter, glow=(EYE,), strength=0.5):
        N.finish(b.form, [b.body] + ([b.hm] if hasattr(b, 'hm') else []) + [p.build() for p in (b.bits, b.hair) if p.verts], painter, glow=list(glow), strength=strength)


def curve(ps, n):       # a smooth run through control points (Catmull-Rom)
    ps = [V(p) for p in ps]; ps = [ps[0] * 2 - ps[1]] + ps + [ps[-1] * 2 - ps[-2]]; out = []
    for k in range(n):
        t = k / (n - 1) * (len(ps) - 3); i = min(int(t), len(ps) - 4); t -= i; a, b, c, d = ps[i:i + 4]; out.append((b * 2 + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * t * t + (b * 3 - a - c * 3 + d) * t ** 3) * 0.5)
    return out
one = lambda p: np.ones_like(p.pos)
def hides(p, C, scale=1.8): return p.hide(*(rgb(*c) for c in C), scale)
def furs(p, C, scale=5.5, k=24):
    d, m, l = (rgb(*c) for c in C); s = p.strands(scale, 9, (1, 1, 0.18), k); s = 0.5 + (s - 0.5) * (0.35 + 0.65 * ss(0.75, 0.2, np.abs(p.up))); c = mix(d, m, 0.5 + 0.4 * s); return mix(mix(c, l, np.clip(p.up, 0, 1) * 0.35 + 0.3 * s * ss(0.5, 0.8, p.noise(4.0, 3, 6))), d, ss(0.3, 0.9, -p.up) * 0.5) * p.occ
def locks(p, C):
    d, m, l = (rgb(*c) for c in C); s = p.strands(5.5, 9, (1, 1, 0.18), 24); return mix(mix(d, m, ss(0.0, 0.45, p.g) * 0.8 + 0.2 * s), l, ss(0.45, 1.0, p.g) * (0.35 + 0.5 * s)) * (0.6 + 0.4 * ss(0.0, 0.6, p.ao))
def horns(p, C, rings=0): return p.horn(*(rgb(*c) for c in C), rings)
def local(p, b): q = p.pos - np.array(b.H, np.float32); return ((q * np.array(a, np.float32)).sum(-1, keepdims=True) / b.u for a in (b.hf, b.up))
def socket(p, f, u, ef, eu, x0): return np.exp(-(((f - ef) / 0.19) ** 2 + ((u - eu) / 0.14) ** 2)) * ss(x0, x0 + 0.1, p.ax)


def clefthoof():
    HK = 1.5
    b = Beast('Bull', 'clefthoof', [(0, -1.6, 2.35), (0, -2.05, 2.2), (0, -2.45, 2.02), (0, -2.8, 1.85)], (0, -0.98, -0.16), [(-1.45, 2.3, 1.15, 1.12, 1, 1), (-1.05, 3.0, 1.0, 1.05, 1.15, 1), (-0.75, 3.5, 0.66, 0.95, 1.25, 1.0), (0.1, 2.75, 1.05, 1.08, 1.25, 0.95), (1.0, 2.35, 0.95, 1.05, 1.1, 0.95), (1.7, 2.0, 0.85, 1.0, 0.9, 0.95), (0, 1.75, 1.0, 1.1, 1.7, 0.75), (-1.95, 2.2, 1.0, 1.05, 0.95, 1.0)], (0.9, (0.66, 0.56, 0.55), (0.6, 0.5, 0.5)), (0, 2.4, 2.3), throat=(1.0, 0.85), low=0.8); hp, tg = b.hp, b.tg
    def hd(h):          # a great low-slung head: heavy brow, blunt snout, an underjaw that juts past it
        h(-0.1, 0, 0.1, 0.72, 1.15, 1, 0.95); h(0.4, 0, 0.12, 0.56, 1.15, 1.2, 0.85); h(0.95, 0, 0.12, 0.44, 1.2, 1.1, 0.85); h(1.3, 0, 0.22, 0.33, 1.3, 0.8, 0.9); h(0.7, 0, -0.5, 0.42, 1.5, 1.6, 0.6); h(1.2, 0, -0.56, 0.32, 1.65, 0.95, 0.75)
        for s in (1, -1): h(0.5, 0.42 * s, 0.46, 0.26, 1.0, 1.7, 0.75, rot=None); h(0.2, 0.55 * s, -0.25, 0.4, 0.85, 1.2, 1.1); h(1.56, 0.2 * s, 0.2, 0.09, neg=True); h(0.72, 0.52 * s, 0.4, 0.17, 1.5, 1.0, 0.6)
        h(1.0, 0, -0.28, 0.17, 3.0, 2.8, 0.42, neg=True)
    b.u *= HK; b.head(lambda h: hd(lambda f, x, u, r, sx=1, sy=1, sz=1, rot=None, **k: h(f, x, u, r, sx, sy, sz, **k)))
    for s in (1, -1):
        for i in range(5): tg(hp(0.72 + 0.17 * i, (0.6 - 0.05 * i * i * 0.5) * s, -0.5), b.up + X * s * 0.1, 0.3 + 0.12 * (i == 3), 0.115, TOOTH, g0=0.4, sides=4, rings=4, twist=0.0, profile=lambda t: 1.05 - 0.2 * t)       # its lower teeth, bared
        for i in range(4): tg(hp(0.8 + 0.17 * i, (0.5 - 0.03 * i * i) * s, 0.0), -b.up, 0.24, 0.1, TOOTH, g0=0.4, sides=4, rings=4, profile=lambda t: 1.05 - 0.2 * t)
        for k in range(5): tg(hp(0.62 - 0.17 * k, (0.42 + 0.05 * k) * s, 0.55 - 0.04 * k), b.hf * -0.75 + X * s * (0.5 + 0.12 * k) + b.up * (0.25 - 0.12 * k), 0.6, 0.17, FUR, part=b.hair, flat=0.5, bend=V((0, 0.3, -1)), bendk=0.8)      # the brows, swept back
        for k in range(5): tg(hp(0.35 - 0.16 * k, 0.6 * s, -0.12 - 0.05 * k), V((0.35 * s, 0.35, -1)), 0.75, 0.19, FUR, part=b.hair, flat=0.5, bend=V((0, 0.1, -1)), bendk=0.5)
        for k in range(5): tg(hp(1.32 - 0.2 * k, (0.09 + 0.13 * k) * s, -0.74), V((0.1 * s, 0.15, -1)), 0.62 - 0.05 * (k % 3), 0.2, FUR, part=b.hair, flat=0.6, bend=V((0, 0.4, -1)), bendk=0.6)      # and the beard
        tg(hp(-0.1, 0.66 * s, 0.25), V((0.8 * s, 0.8, -0.35)), 0.62, 0.17, HEAD, flat=0.35, profile=lambda t: 0.6 + 1.2 * t - 1.75 * t ** 2.4, rings=6)
    b.path(curve([hp(1.12, 0, 0.42), hp(1.2, 0, 0.85), hp(1.12, 0, 1.4)], 7), [0.25, 0.23, 0.2, 0.155, 0.1, 0.055, 0.01], HORN)
    for s in (1, -1):         # a heavy shelf of brow, slanting down to the snout, the eye a slit in its shadow
        b.path(curve([hp(0.3, 0.72 * s, 0.42), hp(0.68, 0.62 * s, 0.4), hp(1.02, 0.36 * s, 0.3), hp(1.15, 0.12 * s, 0.34)], 8), [0.12, 0.2, 0.23, 0.23, 0.21, 0.18, 0.13, 0.05], FUR, sides=7, flat=0.75, n0=b.up, g0=0.6, g1=0.9)
        for k in range(4): tg(hp(0.95 - 0.2 * k, (0.4 + 0.1 * k) * s, 0.36), b.hf * -0.1 + X * s * 0.9 + b.up * -0.25, 0.36, 0.13, FUR, part=b.hair, flat=0.5, bend=V((0, 0.3, -1)), bendk=0.7)
    b.eye(0.84, 0.4, 0.13, 0.075); b.u /= HK
    # The armour of hide from the brow to the hump: each plate lies low in front, tucked under the one before it, and rears up behind to a point.
    tr = K.surface([b.body, b.hm]); vs, fs, gs, bn = [], [], [], []
    A, Z = V((0, -3.05, 1.75)), V((0, -0.95, 2.55)); NA, NS = 11, 5
    for t0, t1, half, rise in ((0.0, 0.3, 1.05, 0.3), (0.16, 0.56, 1.2, 0.5), (0.42, 0.82, 1.3, 0.66), (0.7, 1.04, 1.05, 0.42)):
        o0 = len(vs); bone = 'Neck3' if t1 < 0.35 else 'Neck2' if t1 < 0.6 else 'Neck1' if t1 < 0.9 else 'Torso3'
        for inner in (0, 1):
            for j in range(NS):
                q = j / (NS - 1); c = A.lerp(Z, t0 + (t1 - t0) * q)
                for k in range(NA):
                    a = half * (2 * k / (NA - 1) - 1); d = V((math.sin(a), -0.12 * (1 - q), math.cos(a))).normalized(); loc = K.hit(tr, c + d * 5, -d)[0] or c + d; pk = max(0.0, 1 - abs(a) / half)
                    up = (-0.2 if j == 0 and t0 else 0.07 if t0 else 0.16) + rise * q ** 1.4 * (0.28 + 0.9 * pk ** 1.3); vs.append(loc + d * (up if not inner else -0.06) + V((0, (0.16 * pk * q - 0.1 * q * (1 - pk)) * (1 - inner), 0))); gs.append(0.25 + 0.75 * q if not inner else 0.3); bn.append(bone)
        L = NS * NA
        for j in range(NS - 1):
            for k in range(NA - 1): p = o0 + j * NA + k; fs += [(p, p + 1, p + NA + 1, p + NA), (p + L, p + L + NA, p + L + NA + 1, p + L + 1)]
        for k in range(NA - 1): p = o0 + (NS - 1) * NA + k; fs += [(p, p + 1, p + L + 1, p + L), (o0 + k + 1, o0 + k, o0 + k + L, o0 + k + L + 1)]
        for j in range(NS - 1):
            for k in (0, NA - 1): p = o0 + j * NA + k; g_ = (p, p + NA, p + NA + L, p + L); fs.append(g_ if k == 0 else g_[::-1])
    b.bits.add(vs, fs, PLATE, gs, bn)
    # the coat: long hanks falling back from the spine, over the shoulders and down the legs
    for y0, y1, n, z0, z1, L, w, o in ((-1.0, 2.1, 9, 3.55, 2.45, 1.35, 0.36, 0.34), (-1.45, 2.1, 10, 2.85, 2.05, 1.3, 0.32, 0.18), (-1.75, 2.0, 10, 2.15, 1.65, 1.0, 0.3, 0.22)):
        b.rows([(y0, y1, n, z0, z1, L, w)], out=o, back=0.42)
    for s in (1, -1):
        for a in (-0.6, -1.1): b.lock(-1.7, 1.75, s, 1.0, 0.3, ang=a); b.lock(1.7, 1.8, s, 0.95, 0.3, ang=-a)
        for f in b.foot.values():
            if f.x * s < 0: continue
            for k in range(6): a = math.tau * k / 6; q = V((math.sin(a), math.cos(a), 0)); loc = K.hit(b.bt, V((f.x, f.y, 0.95)) + q * 1.5, -q)[0]; loc and abs(loc.x) > 0.3 and tg(loc - q * 0.08, q * 0.3 + V((0, 0, -1)), 0.55, 0.24, FUR, ('Front' if f.y < 0 else 'Back') + 'LowerLeg.' + ('L' if s > 0 else 'R'), b.hair, flat=0.45, rings=4)
    b.ease(0.25); b.toes(3, 0.21); P, T = b.tail(0.26, n=5, pid=FUR)
    for k in range(5): tg(P[4 + k], (0.3 * (k % 3 - 1), 0.5, -1), 0.7, 0.22, FUR, T[min(len(T) - 1, 1 + k // 2)], b.hair)
    F = ((44, 28, 22), (106, 70, 48), (172, 128, 88)); Hd = ((60, 48, 42), (122, 102, 88), (170, 148, 126))
    def paint(p):
        f, u = local(p, b); f, u = f / HK, u / HK; n = p.noise(4.0, 3, 6); c = mix(hides(p, Hd), furs(p, F), ss(-0.1, 0.12, p.z - 0.62 - (n - 0.5) * 0.4)); hc = mix(furs(p, ((66, 42, 28), (136, 96, 62), (196, 152, 104))), hides(p, ((40, 26, 24), (88, 60, 50), (132, 98, 80))), ss(0.55, 0.9, f + (n - 0.5) * 0.3)); hc = mix(hc, rgb(92, 34, 34), np.exp(-(((u + 0.28) / 0.13) ** 2)) * ss(0.5, 0.75, f) * 0.95); hc = mix(hc, rgb(24, 14, 12), socket(p, f, u, 0.86, 0.2, 0.3) * 0.9)
        return p.layer(c, ((HEAD, hc), (FUR, locks(p, F)), (PLATE, mix(rgb(58, 44, 38), rgb(160, 138, 116), p.g) * (0.72 + 0.5 * n) * p.occ), (HORN, horns(p, ((84, 66, 54), (168, 146, 120), (226, 210, 180)), 40)), (TOOTH, horns(p, ((130, 100, 66), (208, 186, 140), (240, 226, 190)))), (NAIL, rgb(98, 82, 72) * p.occ), (EYE, rgb(255, 176, 60) * one(p))))
    b.paint(paint, strength=0.6)


def elekk():
    b = Beast('Bull', 'elekk', [(0, -1.75, 3.35), (0, -2.15, 3.5), (0, -2.5, 3.6), (0, -2.8, 3.65)], (0, -0.62, -0.78), [(-1.5, 3.1, 1.08, 1.12, 1, 1.15), (-1.1, 3.95, 0.9, 1.05, 1.1, 1), (-0.3, 3.55, 1.0, 1.1, 1.2, 1), (0.7, 3.1, 0.95, 1.1, 1.1, 0.95), (1.5, 2.75, 0.88, 1.08, 0.95, 1.0), (0.1, 2.45, 0.9, 1.1, 1.7, 0.75), (-2.0, 3.35, 0.9, 1, 0.9, 1.1)], (0.8, (0.56, 0.5, 0.5), (0.56, 0.48, 0.48)), (0, 2.5, 3.3), throat=(0.9, 0.75)); hp, tg = b.hp, b.tg
    def hd(h):
        h(-0.15, 0, 0.2, 0.74, 1.0, 1, 1.0); h(-0.5, 0, 0.42, 0.5, 1.0, 1, 0.9); h(0.35, 0, 0.12, 0.6, 1.0, 1.05, 0.9); h(0.9, 0, 0.12, 0.42, 1.05, 1.1, 0.95); h(0.5, 0, -0.42, 0.4, 1.1, 1.1, 0.8)
        for s in (1, -1): h(0.1, 0.42 * s, 0.38, 0.25, 0.9, 1.4, 0.8); h(0.75, 0.42 * s, -0.05, 0.32, 0.95, 1.2, 1.0); h(-0.4, 0.35 * s, 0.6, 0.27, 1, 1, 1)
    b.head(hd)
    P = curve([hp(0.7, 0, 0.3), hp(1.2, 0, 0.18), hp(1.7, 0, 0.0), hp(2.25, 0, -0.2), hp(2.75, 0, -0.4), hp(3.05, 0, -0.35)], 18); b.path(P, [0.46 * (1 - 0.6 * (i / 17) ** 0.9) * (1.08 if i % 2 else 0.96) for i in range(18)], SKIN, sides=10)
    for s in (1, -1):
        a = hp(-0.35, 0.36 * s, 0.75); b.path(curve([a, a + V((0.25 * s, -0.12, 0.75)), a + V((0.55 * s, 0.0, 1.55)), a + V((0.8 * s, 0.35, 2.45))], 10), [0.33, 0.33, 0.31, 0.28, 0.245, 0.21, 0.165, 0.12, 0.07, 0.012], HORN, sides=9)
        a = hp(0.85, 0.46 * s, -0.1); b.path(curve([a, a + V((0.22 * s, -0.3, -0.75)), a + V((0.5 * s, -1.2, -1.4)), a + V((0.68 * s, -2.3, -1.75)), a + V((0.72 * s, -3.4, -1.7))], 13), [0.33, 0.34, 0.33, 0.32, 0.3, 0.28, 0.255, 0.225, 0.195, 0.16, 0.12, 0.07, 0.012], HORN, sides=9, n0=V((0.2, 0, 1)))
        e = hp(-0.1, 0.62 * s, 0.15); [tg(e + V((0, 0.02 * k, -0.1 * k)), (0.9 * s, 0.75, 0.35 - 0.45 * k), 1.15 - 0.15 * k, 0.32, FIN, flat=0.2, profile=lambda t: 0.6 + 1.1 * t - 1.7 * t ** 2.2, rings=6) for k in range(3)]
        for i in range(4): tg(hp(0.95 + 0.0 * i, 0.12 * s, -0.55), (0.1 * s, 0.1, -1), 0.3, 0.1, SKIN) if i == 0 else None
    for i in range(5): c = b.top(-1.9 + 0.55 * i); c and K.ellipsoid(b.bits, c - V((0, 0, 0.05)), (0.17, 0.24, 0.13), SKIN, b.near(c), seg=8, rings=5, g=0.7)
    b.ease(0.5); b.eye(0.2, 0.45, 0.22, 0.095); b.toes(3, 0.17); P, T = b.tail(0.13, n=6); [tg(P[-1], (0.25 * k, 0.1, -1), 0.45, 0.1, FUR, T[-1], b.hair) for k in (-1, 0, 1)]
    H_ = ((48, 54, 72), (98, 108, 130), (154, 164, 180))
    def paint(p):
        f, u = local(p, b); n = p.noise(4.0, 3, 6); wr = 0.5 + 0.5 * np.sin(p.z * 20 + 7 * n); c = mix(hides(p, H_), rgb(62, 74, 104), wr * 0.22 * ss(3.2, 1.6, p.z)); c = mix(c, rgb(186, 176, 180) * p.occ, ss(0.1, -0.7, p.up) * ss(1.5, 2.2, p.z) * 0.45); hc = mix(c, rgb(30, 30, 46), socket(p, f, u, 0.2, 0.22, 0.32) * 0.8); hc = mix(hc, rgb(196, 160, 160) * p.occ, ss(0.6, 0.9, f) * ss(0.0, -0.4, u) * 0.5); tk = mix(hides(p, H_), rgb(58, 66, 94), (0.5 + 0.5 * np.sin(p.g * 17 * math.pi)) * 0.45)
        return p.layer(c, ((HEAD, hc), (SKIN, tk), (FIN, mix(hides(p, H_), rgb(176, 122, 132), ss(0.3, 0.9, p.g) * 0.55)), (FUR, rgb(40, 44, 62) * p.occ), (HORN, horns(p, ((108, 74, 58), (190, 146, 112), (244, 226, 194)), 34)), (NAIL, rgb(196, 188, 180) * (0.5 + 0.5 * ss(0.05, 0.7, p.ao))), (EYE, rgb(240, 190, 90) * one(p))))
    b.paint(paint, strength=0.3)


def talbuk():
    b = Beast('Stag', 'talbuk', [(0, -1.35, 2.55), (0, -1.65, 2.95), (0, -1.85, 3.35), (0, -2.0, 3.72)], (0, -0.8, -0.6), [(-1.1, 2.35, 0.62, 0.92, 1, 1.15), (-0.9, 2.72, 0.5, 0.9, 1.1, 1), (-0.3, 2.35, 0.62, 0.95, 1.2, 0.95), (0.4, 2.35, 0.56, 0.95, 1.2, 0.9), (1.05, 2.45, 0.6, 0.95, 1.0, 0.98)], (0.36, (0.3, 0.17, 0.15), (0.34, 0.17, 0.15)), (0, 1.55, 2.75), u=0.72, throat=(0.52, 0.34), head_len=0.5, hoof=True, drop=0.25, voxel=0.05, ratio=0.14); hp, tg = b.hp, b.tg
    def hd(h):
        h(0, 0, 0.05, 0.36, 0.9, 1.05, 1.05); h(0.4, 0, -0.02, 0.28, 0.85, 1.4, 0.95); h(0.8, 0, -0.06, 0.21, 0.95, 1.2, 0.95); h(0.45, 0, -0.2, 0.2, 0.9, 1.8, 0.8)
        for s in (1, -1): h(0.22, 0.2 * s, 0.14, 0.12, 0.8, 1.5, 0.7); h(1.02, 0.1 * s, 0.02, 0.04, neg=True)
    b.head(hd, ratio=0.2)
    for s in (1, -1):         # the horns: ringed blades, up and swept back
        a = hp(-0.05, 0.17 * s, 0.32); P = curve([a, a + V((0.16 * s, 0.0, 0.5)), a + V((0.3 * s, 0.3, 1.0)), a + V((0.34 * s, 0.8, 1.38)), a + V((0.26 * s, 1.35, 1.5))], 17); b.path(P, [(0.25 * (1 - (i / 16) ** 1.6) + 0.012) * (1.12 if i % 2 else 0.93) for i in range(17)], HORN, sides=8, flat=1.5, n0=X)
        tg(hp(-0.08, 0.3 * s, 0.12), (1 * s, 0.4, 0.15), 0.62, 0.13, HEAD, flat=0.4, profile=lambda t: 0.6 + 1.2 * t - 1.75 * t ** 2.4, rings=6)
    for r, (t, w, L) in enumerate(((0.0, 0.42, 0.9), (0.25, 0.42, 0.9), (0.5, 0.38, 0.85), (0.75, 0.34, 0.75), (1.0, 0.3, 0.6))):         # the mane: ruffs of white down the neck and over the chest
        c = V((0, -1.4, 2.45)).lerp(V((0, -1.95, 3.45)), t)
        for k in range(12): a = math.tau * k / 12 + 0.25 * r; d = V((math.sin(a), -math.cos(a) * 0.9, 0.25 * math.cos(a))).normalized(); loc, n = K.hit(b.bt, c + d * 1.5, -d); loc and tg(loc - d * 0.06, d * 0.35 + V((0, 0.25 * (1 if math.cos(a) < 0 else -0.1), -1)), L * R.uniform(0.85, 1.15), 0.24, FUR, b.near(loc), b.hair, flat=0.5, bend=V((0, 0, -1)), bendk=0.4)
    for k in range(6): tg(hp(0.28 + 0.1 * k, 0, -0.32), (0.06 * (k % 3 - 1), -0.1, -1), 0.62 - 0.04 * k, 0.14, FUR, part=b.hair, flat=0.7)
    for k in range(5): c = K.hit(b.bt, V((0, -1.0 - 0.14 * k, 4)), V((0, 0, -1)))[0]; c and tg(c - V((0, 0, 0.04)), (0, 0.7, 1), 0.4, 0.15, FUR, b.near(c), b.hair, bend=V((0, 0.5, -1)), bendk=0.8)
    for k_, f in b.foot.items():
        bone = ('FrontLowerLeg.' if 'Front' in k_ else 'BackLowerLeg.') + k_[-1]
        for k in range(8): a = math.tau * k / 8; d = V((math.sin(a), math.cos(a), 0)); tg(V((f.x, f.y, 0.46)) + d * 0.08, d * 0.45 + V((0, 0, -1)), 0.5, 0.14, SPIKE, bone, b.hair, flat=0.6)
    b.eye(0.25, 0.25, 0.1, 0.06); b.toes(2, 0.17)
    c = V((0, 1.45, 2.72)); [tg(c + V((0.04 * k, 0, 0)), (0.12 * k, 0.8, -0.6), 1.0, 0.13, SPIKE, 'Tail2', b.hair, bend=V((0, 0, -1)), bendk=0.8, rings=6) for k in (-1, 0, 1)]
    F = ((58, 52, 80), (128, 118, 152), (188, 180, 204)); W = ((132, 130, 150), (220, 220, 228), (252, 252, 252)); D = ((18, 14, 20), (44, 36, 44), (82, 70, 78))
    def paint(p):
        f, u = local(p, b); n = p.noise(5.0, 3, 6); c = furs(p, F, 8.0, 20); st = ss(0.25, 0.75, np.sin(p.y * 15 + 1.5 * np.sin(p.z * 5) + 2 * n)) * ss(2.15, 2.5, p.z) * ss(-1.1, -0.7, p.y) * ss(0.1, 0.4, p.ax + 0.35 * ss(2.6, 2.9, p.z)); c = mix(c, rgb(38, 32, 50), st * 0.85); c = mix(c, rgb(232, 230, 236) * p.occ, ss(0.1, -0.6, p.up) * ss(1.6, 1.9, p.z) * 0.8); c = mix(c, furs(p, D, 8.0, 20), ss(1.75, 1.35, p.z + (n - 0.5) * 0.4))
        hc = mix(furs(p, F, 8.0, 20), rgb(236, 234, 238) * p.occ, ss(0.35, 0.65, f) * 0.85); hc = mix(hc, rgb(50, 40, 52), ss(0.95, 1.05, f)); hc = mix(hc, rgb(28, 22, 34), np.exp(-(((f - 0.25) / 0.13) ** 2 + ((u - 0.1) / 0.09) ** 2)) * ss(0.12, 0.2, p.ax) * 0.8); ring = 0.5 + 0.5 * np.sin(p.g * 16 * math.pi)
        return p.layer(c, ((HEAD, hc), (FUR, locks(p, W)), (SPIKE, locks(p, D)), (HORN, mix(rgb(44, 40, 58), rgb(140, 132, 156), 0.25 + 0.55 * ring) * p.occ), (NAIL, rgb(34, 28, 34) * p.occ), (EYE, rgb(130, 200, 255) * one(p))))
    b.paint(paint, strength=0.35)


def ram():       # (Northrend's: the Frosthorn herds of the Storm Peaks and Howling Fjord)
    b = Beast('Stag', 'ram', [(0, -1.2, 2.5), (0, -1.55, 2.85), (0, -1.85, 3.1), (0, -2.1, 3.25)], (0, -0.62, -0.78), [(-1.05, 2.25, 0.7, 0.92, 1, 1.15), (-0.85, 2.7, 0.56, 0.9, 1.15, 1), (-0.3, 2.25, 0.7, 0.98, 1.2, 0.95), (0.4, 2.25, 0.66, 0.98, 1.2, 0.95), (1.05, 2.4, 0.66, 0.95, 1.0, 1.0)], (0.38, (0.34, 0.2, 0.19), (0.38, 0.2, 0.19)), (0, 1.6, 2.75), u=0.72, throat=(0.6, 0.24), head_len=1.0, hoof=True, drop=0.25, voxel=0.05, ratio=0.14); hp, tg = b.hp, b.tg
    def hd(h):       # a long straight narrow face, heavy at the brow
        h(-0.1, 0, 0.08, 0.6, 0.86, 1.0, 1.0); h(0.35, 0, 0.12, 0.5, 0.82, 1.2, 0.95); h(0.8, 0, 0.1, 0.38, 0.8, 1.4, 0.95); h(1.25, 0, 0.05, 0.3, 0.85, 1.4, 0.95); h(1.65, 0, 0.0, 0.27, 1.0, 0.9, 0.95); h(0.7, 0, -0.2, 0.3, 0.8, 2.2, 0.8)
        for s in (1, -1): h(0.28, 0.32 * s, 0.26, 0.17, 0.8, 1.6, 0.7); h(1.86, 0.12 * s, 0.1, 0.06, neg=True)
    def near(p): q = min(b.body.data.vertices, key=lambda v: (v.co - p).length); return b.body.vertex_groups[max(q.groups, key=lambda g: g.weight).group].name
    b.near = near         # (every lock goes with the skin it hangs from)
    b.head(hd, ratio=0.2)
    for s in (1, -1):         # the horns: thick at the brow, high over the head, down behind the jaw and out to a point
        a = hp(-0.12, 0.26 * s, 0.4); P = curve([a, a + V((0.16 * s, 0.05, 0.62)), a + V((0.32 * s, 0.62, 0.98)), a + V((0.46 * s, 1.2, 0.62)), a + V((0.52 * s, 1.22, -0.1)), a + V((0.62 * s, 0.7, -0.5)), a + V((0.95 * s, 0.12, -0.42)), a + V((1.4 * s, -0.22, -0.18))], 34); b.path(P, [(0.42 * (1 - (i / 33) ** 1.5) + 0.012) * (1.06 if i % 2 else 0.95) for i in range(34)], HORN, sides=9)
        tg(hp(-0.05, 0.42 * s, 0.05), (1 * s, 0.35, -0.35), 0.75, 0.19, HEAD, flat=0.45, profile=lambda t: 0.6 + 1.2 * t - 1.75 * t ** 2.4, rings=6)
    for k in range(7): tg(hp(1.25 + 0.05 * k, 0.07 * (k % 3 - 1), -0.2), (0.05 * (k % 3 - 1), 0.12, -1), 0.6 - 0.05 * k, 0.13, FUR, part=b.hair, flat=0.7, rings=6)       # the beard
    for r, (t, L) in enumerate(((0.0, 0.8), (0.3, 0.75), (0.6, 0.65))):         # the bib, down the chest
        c = V((0, -1.3, 2.3)).lerp(V((0, -1.75, 3.0)), t)
        for k in range(7): a = -1.35 + 2.7 * k / 6; d = V((math.sin(a), -math.cos(a), 0)); loc, n = K.hit(b.bt, c + d * 1.6, -d); loc and tg(loc - d * 0.07, d * 0.3 + V((0, 0, -1)), L * R.uniform(0.85, 1.2), 0.33, FUR, b.near(loc), b.hair, flat=0.35, bend=V((0, 0.1, -1)), bendk=0.4)
    for k in range(10):       # a fringe under the belly
        for s in (1, -1): c = K.hit(b.bt, V((0.22 * s, -0.75 + 0.17 * k, 0.3)), V((0, 0, 1)))[0]; c and tg(c + V((0, 0, 0.08)), (0.1 * s, 0.25, -1), 0.55 * R.uniform(0.8, 1.2), 0.27, FUR, b.near(c), b.hair, flat=0.45)
    for k_, f in b.foot.items():       # breeches at the knee, and feathers spread over broad split hooves
        bone = ('FrontLowerLeg.' if 'Front' in k_ else 'BackLowerLeg.') + k_[-1]
        for k in range(9): a = math.tau * k / 9; d = V((math.sin(a), math.cos(a), 0)); tg(V((f.x, f.y, 0.66)) + d * 0.1, d * 0.42 + V((0, 0, -1)), 0.6, 0.22, FUR, bone, b.hair, flat=0.4)
        for sd in (1, -1): b.path([V((f.x + 0.06 * sd, f.y, 0.34)), V((f.x + 0.1 * sd, f.y - 0.06, 0.2)), V((f.x + 0.13 * sd, f.y - 0.16, 0.0))], [0.17, 0.2, 0.25], NAIL, bone, sides=8, flat=1.3)
    for y in (-1.0, 1.0):
        for s in (1, -1):
            for k in range(4): b.lock(y + 0.16 * (k - 1.5), 1.95 - 0.05 * (k % 2), s, 0.55, 0.28)
    b.eye(0.42, 0.4, 0.2, 0.105); c = V((0, 1.62, 2.8)); q = min(b.body.data.vertices, key=lambda v: (v.co - c).length); rump = b.body.vertex_groups[max(q.groups, key=lambda g: g.weight).group].name; [tg(c + V((0.05 * k, 0, 0)), (0.15 * k, 0.9, 0.15), 0.6, 0.18, FUR, rump, b.hair, bend=V((0, 0, -1)), bendk=0.9, rings=6) for k in (-1, 0, 1)]
    W = ((176, 188, 204), (224, 228, 232), (254, 254, 252))
    def paint(p):
        f, u = local(p, b); n = p.noise(4.0, 3, 6); c = furs(p, W, 7.0, 16); c = mix(c, rgb(150, 176, 166) * p.occ, ss(0.3, 0.8, p.up) * ss(2.55, 2.9, p.z) * ss(0.45, 0.65, n) * 0.6); c = mix(c, rgb(158, 172, 192) * p.occ, ss(0.1, -0.6, p.up) * 0.35)
        hc = furs(p, W, 7.0, 16); hc = mix(hc, rgb(112, 92, 100), ss(1.68, 1.86, f) * 0.8); hc = mix(hc, rgb(62, 58, 76), np.exp(-(((f - 0.42) / 0.22) ** 2 + ((u - 0.2) / 0.13) ** 2)) * ss(0.14, 0.24, p.ax) * 0.85); hc = mix(hc, rgb(96, 70, 80), np.exp(-(((f - 1.6) / 0.28) ** 2 + ((u + 0.09) / 0.03) ** 2)) * 0.85)
        ring = 0.5 + 0.5 * np.sin(p.g * 33 * math.pi); hn = mix(rgb(98, 80, 100), rgb(178, 156, 176), 0.3 + 0.6 * ring); hn = mix(hn, rgb(66, 52, 66), ss(0.75, 1.0, p.g))
        return p.layer(c, ((HEAD, hc), (FUR, locks(p, W)), (HORN, hn * p.occ), (NAIL, mix(rgb(70, 62, 56), rgb(150, 138, 122), ss(0.2, 0.9, p.ao)) * p.occ), (EYE, rgb(150, 120, 190) * one(p))))
    b.paint(paint, strength=0.15)


def helboar():
    b = Beast('Bull', 'helboar', [(0, -1.5, 2.45), (0, -2.0, 2.4), (0, -2.45, 2.28), (0, -2.85, 2.12)], (0, -1, -0.12), [(-1.4, 2.2, 0.95, 0.95, 1, 1.05), (-0.95, 2.75, 0.76, 0.95, 1.2, 0.95), (-0.1, 2.3, 0.84, 0.95, 1.2, 0.9), (0.8, 2.1, 0.7, 0.95, 1.1, 0.95), (1.45, 2.1, 0.68, 0.95, 0.95, 1.0), (-2.0, 2.35, 0.84, 0.92, 0.95, 1.0), (0.1, 1.85, 0.72, 0.95, 1.5, 0.7)], (0.62, (0.42, 0.29, 0.24), (0.42, 0.27, 0.22)), (0, 2.1, 2.45), throat=(0.84, 0.72), hoof=True, low=0.78); hp, tg = b.hp, b.tg
    def hd(h):
        h(-0.1, 0, 0.05, 0.62, 0.98, 1, 1.0); h(0.45, 0, 0.0, 0.48, 0.95, 1.2, 0.92); h(1.05, 0, -0.02, 0.36, 0.95, 1.5, 0.9); h(1.65, 0, 0.04, 0.31, 1.0, 1.3, 0.92); h(2.1, 0, 0.1, 0.32, 1.05, 0.8, 1.05); h(1.1, 0, -0.38, 0.27, 1.1, 2.6, 0.7)
        for s in (1, -1): h(0.4, 0.33 * s, 0.24, 0.2, 0.8, 1.7, 0.7); h(0.3, 0.42 * s, -0.22, 0.3, 0.8, 1.1, 1)
        h(1.5, 0, -0.27, 0.13, 2.6, 4.2, 0.4, neg=True)
    b.head(hd)
    K.lathe(b.bits, hp(2.2, 0, 0.12), b.hf + V((0, 0, 0.25)), [(0, 0.26), (0.05, 0.4), (0.16, 0.39), (0.19, 0.25), (0.17, 0.0)], NOSE, 'Head', sides=14)
    for s in (1, -1):
        K.ellipsoid(b.bits, hp(2.4, 0.14 * s, 0.17), (0.075, 0.035, 0.1), MOUTH, 'Head', rot=b.q, seg=8, rings=6, g=0)
        for f, L, r, cv in ((1.15, 1.0, 0.18, 0.42), (1.95, 0.42, 0.09, 0.2)): a = hp(f, 0.3 * s, -0.28); b.path(curve([a, a + X * s * cv * 0.7 + b.up * L * 0.25, a + X * s * cv + b.up * L * 0.7 + b.hf * 0.1, a + X * s * cv * 0.75 + b.up * L * 1.1 + b.hf * 0.05], 8), [r * q for q in (1, 1.05, 1.0, 0.9, 0.75, 0.55, 0.3, 0.05)], HORN, sides=7)
        tg(hp(-0.1, 0.42 * s, 0.4), (0.9 * s, 0.1, 0.75), 0.7, 0.2, HEAD, flat=0.35, rings=6, profile=lambda t: 0.7 + 1.0 * t - 1.68 * t ** 2.2)
        for i, (y, L, w, dx) in enumerate(((-1.75, 1.0, 0.2, 0.55), (-1.2, 1.75, 0.27, 0.45), (-0.5, 1.4, 0.24, 0.5), (0.2, 0.8, 0.2, 0.6), (0.95, 0.5, 0.16, 0.7), (1.5, 0.75, 0.18, 0.7))):
            c = b.top(y, 0.42 * s); c and tg(c - V((0, 0, 0.12)), (dx * s, 0.35, 1), L, w, SPIKE, b.near(c), bend=V((0.1 * s, 0.6, 1)), bendk=0.5, rings=7, profile=lambda t: 1.15 - 1.1 * t ** 0.8)
        for k in range(5): tg(hp(1.5 - 0.02 * k, (0.3 - 0.06 * k) * s, -0.42), (0.02 * s, 0.5, 0.35), 0.16, 0.05, NAIL); tg(hp(0.05 + 0.2 * k, 0.32 * s, -0.42), (0.15 * s, 0.2, -1), 0.85 - 0.08 * k, 0.19, FUR, part=b.hair, flat=0.5)
        tg(hp(0.62, 0.3 * s, 0.36), (0.6 * s, 0.9, 0.7), 0.5, 0.13, FUR, part=b.hair, flat=0.5)
    b.back([-2.6 + 0.26 * k for k in range(17)], lambda t: 0.85 - 0.5 * t, 0.2, FUR, d=(0, 0.6, 1), bend=V((0, 0.8, 0)), bendk=0.6, flat=0.7)
    for k in range(16): y = -2.6 + 0.2 * k; c = K.hit(b.bt, V((0, y, 0.2)), V((0, 0, 1)))[0]; c and tg(c + V((0.1 * (k % 3 - 1), 0, 0.08)), (0, 0.15, -1), 0.75, 0.2, FUR, b.near(c), b.hair, flat=0.6)
    b.eye(0.55, 0.3, 0.2, 0.08); 
    for k_, f in b.foot.items():       # great black split hooves, flared to the ground, under a fringe
        bone = ('FrontLowerLeg.' if 'Front' in k_ else 'BackLowerLeg.') + k_[-1]
        for sd in (1, -1): b.path([V((f.x + 0.08 * sd, f.y, 0.5)), V((f.x + 0.12 * sd, f.y - 0.08, 0.3)), V((f.x + 0.15 * sd, f.y - 0.2, 0.0))], [0.17, 0.2, 0.27], NAIL, bone, sides=8, flat=1.35)
        for q in range(8): a = math.tau * q / 8; tg((f.x + 0.2 * math.cos(a), f.y + 0.2 * math.sin(a), 0.62), (0.45 * math.cos(a), 0.45 * math.sin(a), -1), 0.42, 0.13, FUR, bone, b.hair, flat=0.5)
    P, T = b.tail(0.09, n=6); [tg(P[-2], (0.3 * k, 0.2, -1), 0.6, 0.13, FUR, T[-1], b.hair) for k in (-1, 0, 1)]
    S_ = ((72, 12, 18), (156, 34, 32), (212, 86, 62)); D = ((14, 10, 16), (38, 28, 36), (82, 62, 70))
    def paint(p):
        f, u = local(p, b); n = p.noise(3.0, 3, 6); c = mix(hides(p, S_), rgb(60, 14, 26), ss(0.5, 0.75, n) * 0.4); c = mix(c, hides(p, D), ss(1.35, 0.8, p.z + (n - 0.5) * 0.5)); c = mix(c, hides(p, D), ss(2.6, 3.0, p.z + (n - 0.5) * 0.3) * ss(0.55, 0.2, p.ax) * 0.75)
        hc = mix(hides(p, S_), rgb(44, 16, 30) * p.occ, ss(0.95, 1.5, f) * 0.75); hc = mix(hc, rgb(20, 8, 12), socket(p, f, u, 0.55, 0.22, 0.2) * 0.85); hc = mix(hc, rgb(20, 6, 8), np.exp(-(((u + 0.27) / 0.04) ** 2)) * ss(0.6, 0.85, f) * 0.8); hc = hc * (1 - 0.22 * ss(0.4, 0.9, np.sin(f * 34)) * ss(0.95, 1.1, f))
        return p.layer(c, ((HEAD, hc), (FUR, locks(p, D)), (SPIKE, horns(p, ((58, 30, 40), (52, 46, 58), (128, 122, 134)))), (NOSE, mix(rgb(44, 26, 50), rgb(112, 76, 116), ss(0.2, 0.9, p.ao))), (MOUTH, rgb(24, 8, 14) * one(p)), (HORN, horns(p, ((34, 26, 40), (62, 56, 72), (190, 184, 188)))), (NAIL, rgb(28, 22, 28) * p.occ), (SKIN, hides(p, S_)), (EYE, rgb(255, 214, 70) * one(p))))
    b.paint(paint, strength=0.5)


def warpstalker():
    HK = 1.28
    b = Beast('Wolf', 'warpstalker', [(0, -1.1, 0.98), (0, -1.45, 1.2), (0, -1.75, 1.42), (0, -1.98, 1.54)], (0, -0.98, -0.12), [(-0.95, 0.82, 0.44, 1.08, 1, 0.88), (-0.1, 0.8, 0.4, 1.08, 1.6, 0.85), (0.55, 0.82, 0.42, 1.05, 1.15, 0.88), (-0.3, 0.66, 0.36, 1.1, 1.9, 0.6), (-1.25, 0.98, 0.4, 1.05, 0.95, 1.0)], (0.5, (0.25, 0.2, 0.18), (0.29, 0.19, 0.18)), (0, 1.0, 0.95), u=0.55, throat=(0.42, 0.34), head_len=0.45, voxel=0.05, ratio=0.12, low=0.5, splay=0.34); hp, tg = b.hp, b.tg
    def hd(h):
        h(0, 0, 0.08, 0.6, 1.05, 1, 0.95); h(0.45, 0, 0.0, 0.5, 1.08, 1.1, 0.85); h(0.95, 0, -0.02, 0.42, 1.05, 1.0, 0.78); h(1.15, 0, 0.08, 0.3, 1.1, 0.8, 0.8); h(0.7, 0, -0.42, 0.32, 1.3, 1.9, 0.6); h(-0.3, 0, 0.3, 0.42, 1.1, 1, 0.9)
        for s in (1, -1): h(0.35, 0.38 * s, 0.32, 0.22, 0.8, 1.6, 0.7); h(0.05, 0.5 * s, -0.25, 0.36, 0.8, 1.1, 1); h(1.36, 0.14 * s, 0.14, 0.06, neg=True)
        h(0.95, 0, -0.28, 0.15, 3.0, 3.0, 0.4, neg=True)
    b.u *= HK; b.head(hd, voxel=0.05, ratio=0.13); W = b.u
    for s in (1, -1):
        for f, L in ((1.3, 0.24), (1.1, 0.16), (0.9, 0.15), (0.7, 0.13)): tg(hp(f, (0.42 - 0.16 * (f > 1.2)) * s, -0.2), -b.up, L, 0.055, TOOTH, g0=0.5); tg(hp(f - 0.08, (0.38 - 0.12 * (f > 1.2)) * s, -0.38), b.up, L * 0.9, 0.05, TOOTH, g0=0.5)
        for k in range(4): tg(hp(-0.2 + 0.05 * k, 0.55 * s, 0.35 - 0.26 * k), (0.8 * s, 1, 0.35 - 0.35 * k), 0.62 - 0.07 * k, 0.15, SPIKE, flat=0.5)
        for i, (y, L) in enumerate(((-1.35, 0.8), (-1.0, 1.25), (-0.55, 1.6), (-0.1, 1.45), (0.35, 1.15), (0.75, 0.8))):
            c = b.top(y, 0.17); c = V((c.x * s, c.y, c.z)) if c else None; c and tg(c - V((0, 0, 0.08)), (0.45 * s, 0.75, 1), L, 0.27, SPIKE, b.near(c), sides=5, flat=0.55, bend=V((0, 0.4, 1)), bendk=0.4, profile=lambda t: 0.8 + 0.3 * t - 1.1 * t ** 2.5)
    for f, L in ((0.55, 0.4), (0.2, 0.6), (-0.2, 0.8)): tg(hp(f, 0, 0.38), b.up * 0.8 - b.hf * 0.6, L, 0.2, SPIKE, flat=0.8, sides=5)
    b.eye(0.62, 0.35, 0.2, 0.085); b.u /= HK; b.toes(3, 0.085, claw=0.34); P, T = b.tail(0.46, prof=lambda t: 1 - 0.78 * t ** 0.8, n=8)
    for k, (dz, L) in enumerate(((1.0, 1.1), (0.3, 1.3), (-0.5, 1.0))): tg(P[-2], (0, 1, dz), L, 0.33, FIN, T[-1], flat=0.18, rings=6, profile=lambda t: 0.5 + 1.3 * t - 1.75 * t ** 2.4)
    for i in range(3, 10): tg(P[i] + V((0, 0, 0.3 * W * (1 - i / 14))), (0, 0.9, 1), 0.42 - 0.02 * i, 0.12, SPIKE, T[min(len(T) - 1, i * len(T) // 12)], flat=0.6)
    H_ = ((20, 44, 84), (54, 116, 168), (128, 196, 220)); Bn = rgb(18, 30, 66)
    def paint(p):
        f, u = local(p, b); f, u = f / HK, u / HK; n = p.noise(6.0, 3, 6); sc = 0.5 + 0.5 * np.sin(p.y * 42 + 2 * n) * np.sin(p.z * 42 + p.ax * 20); c = hides(p, H_, 3.0) * (0.9 + 0.14 * sc); belly = ss(0.0, -0.6, p.up) * ss(0.3, 0.45, p.z); c = mix(c, rgb(206, 232, 224) * p.occ, belly * 0.7); leg = ss(0.3, 0.42, p.ax) * ss(1.0, 0.8, p.z); c = mix(c, Bn * p.occ, leg * ss(0.35, 0.55, np.sin(p.z * 13 + p.y * 7 + 6 * n)) * 0.85); c = mix(c, Bn, ss(1.85, 2.1, p.z) * ss(0.35, 0.1, p.ax) * 0.5)
        hc = hides(p, H_, 3.0) * (0.9 + 0.14 * sc); hc = mix(hc, rgb(206, 232, 224) * p.occ, ss(-0.2, -0.5, u) * 0.7); hc = mix(hc, rgb(120, 34, 66), np.exp(-(((u + 0.28) / 0.06) ** 2)) * ss(0.45, 0.7, f) * 0.9); hc = mix(hc, rgb(12, 24, 50), socket(p, f, u, 0.62, 0.22, 0.25) * 0.8)
        tl = hides(p, H_, 3.0); tl = mix(tl, Bn * p.occ, ss(0.3, 0.6, np.sin(p.g * 40)) * 0.5)
        return p.layer(c, ((HEAD, hc), (SKIN, tl), (SPIKE, horns(p, ((40, 96, 150), (36, 52, 104), (150, 130, 220)))), (FIN, mix(rgb(50, 120, 180), rgb(150, 220, 246), p.g) * (0.8 + 0.25 * np.sin(p.y * 40)) * p.occ), (TOOTH, horns(p, ((170, 150, 110), (236, 226, 196), (255, 252, 236)))), (NAIL, horns(p, ((70, 70, 90), (40, 40, 60), (18, 18, 30)))), (EYE, rgb(190, 255, 250) * one(p))))
    b.paint(paint, strength=0.5)


if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    SRC, OUT = args[0], os.path.abspath(args[1])
    {'clefthoof': clefthoof, 'elekk': elekk, 'talbuk': talbuk, 'ram': ram, 'helboar': helboar, 'warpstalker': warpstalker}[args[2]]()
