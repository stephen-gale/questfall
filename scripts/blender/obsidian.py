# The obsidian destroyer of Ahn'Qiraj on the magnataur's build of the centaur's rig (magnataur.py: a man's trunk on a beast's body): cut from
# blue-black stone in flat facets, a golden cat's mask and headdress, a lioness's body and paws, great wings of blue stone feathers
# tipped in gold, a carved gold belt and anklets, a long tail with a leaf of stone at its end. (Moam is the same, brighter.)
#   python scripts/blender/obsidian.py <dir with centaur.blend> <out dir> obsidian
# writes <out>/obsidian.glb, .blend, _texture.png and obsidian-moam_texture.png. (Brief: models branch.)
import bpy, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import elemkit as K, northkit as N, outkit as O
from elemkit import V, Part, rgb, mix, ss
from northkit import R, bh, bt, ring
args = sys.argv[1:]; OUT = os.path.abspath(args[1]); rig = K.reopen(f'{args[0]}/centaur.blend', OUT, 'Obsidian_Rig', 'Centaur_Rig'); K.POS, K.AO_DIST = 0.18, 0.3
STONE, LEG, GOLD, EYE, FEATHER, HEAD, CLAW, MOUTH = 1, 2, 4, 5, 6, 8, 9, 13
B = K.blob; SIDES = ((1, 'l'), (-1, 'r')); W = {}
def shape(eb):
    for b in eb:
        n = b.name; s = 1 if n.endswith('.l') or '_fl' in n or '_hl' in n else -1
        if n.startswith('leg_'):
            for p in (b.head, b.tail): p.x += 0.05 * s
        elif n.startswith(('upperarm', 'lowerarm', 'wrist', 'hand', 'elbowIK')):
            for p in (b.head, b.tail): p.x = s * 0.33 + (p.x - s * 0.21) * 1.3; p.z += 0.16
        elif n in ('chest', 'head'): b.head.z += 0.16; b.tail.z += 0.16
        elif n == 'spine': b.tail.z += 0.16
    y0, z0 = 0.62, 1.32
    for s, x in SIDES: p = V((0.2 * s, y0, z0)); q = p + V((0.75 * s, 0.35, 0.35)); e = eb.new(f'wing.{x}'); e.head, e.tail, e.parent = p, q, eb['barrel']; W[x] = (V(p), V(q))
N.edit(shape); CH, SP, HP, HD = bh('chest'), bh('spine'), bh('hips'), bh('head')
mb, mbo = K.family('body', 0.026)
for y, z, r, sx, sy, sz in ((-0.02, 1.05, 0.27, 1.0, 0.95, 1.2), (0.35, 1.08, 0.27, 1.0, 1.2, 1.0), (0.75, 1.1, 0.25, 1.0, 1.1, 1.0), (1.08, 1.08, 0.27, 1.05, 0.9, 1.05)): B(mb, V((0, y, z)), r, sx, sy, sz)
B(mb, V((0, -0.02, 1.45)), 0.21, 1.1, 0.9, 1.2); B(mb, V((0, -0.03, 1.7)), 0.23, 1.15, 0.9, 1.0); B(mb, V((0, 0.0, 1.98)), 0.25, 1.3, 0.88, 1.0); B(mb, HD + V((0, 0, -0.04)), 0.13, 1, 1, 1.3)
for s, x in SIDES:
    B(mb, V((0.15 * s, -0.12, 2.0)), 0.16, 1.15, 0.75, 0.9); ua, ue, la, le, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}')
    B(mb, ua, 0.17); K.tube(mb, ua, ue, 0.125, 0.105, 5); B(mb, ua.lerp(ue, 0.6), 0.12, 1.3, 1, 1); K.tube(mb, la, le, 0.11, 0.095, 5); B(mb, la.lerp(le, 0.35), 0.13, 1.3, 1, 1); B(mb, ha.lerp(he, 0.55), 0.12, 1.2, 1.1, 0.8, stiff=3); B(mb, ha.lerp(he, 0.45) + V((0.03 * s, -0.13, -0.05)), 0.05, 1.3, 1, 1)
    B(mb, V((0.2 * s, -0.05, 1.0)), 0.19, 0.85, 1, 1.3); B(mb, V((0.21 * s, 1.08, 1.0)), 0.21, 0.85, 1.1, 1.25)
body = K.to_mesh(mbo, 'body', voxel=0.03, ratio=0.055, smooth_it=2); arms = [f'{n}.{x}' for n in ('upperarm', 'lowerarm', 'hand') for x in 'lr']; K.soft_weights(body, ['barrel', 'hips', 'spine', 'chest', 'head'] + arms, t0={'upperarm.l': 0.25, 'upperarm.r': 0.25}, bias={'head': 2.0})
g = {n: body.vertex_groups[n] for n in ['barrel', 'hips', 'spine', 'chest', 'head'] + arms}
for v in body.data.vertices:
    k = float(ss(1.18, 1.5, v.co.z)) if v.co.y < 0.45 else float(ss(1.35, 1.8, v.co.z))
    if k < 1:
        for n, vg in g.items():
            try: w = vg.weight(v.index)
            except RuntimeError: w = 0
            vg.add([v.index], w * k + (1 - k if n == 'barrel' else 0), 'REPLACE')
bits = Part('bits'); legs = []; tg = lambda p, d, L, w, pid, bone, **k: K.tongue(bits, V(p), V(d), L, w, pid, bone, **{'sides': 5, 'rings': 5, **k})
for q in ('fl', 'fr', 'hl', 'hr'):
    J = [bh(f'leg_{q}_0')] + [bt(f'leg_{q}_{i}') for i in range(3)]; hind = q[0] == 'h'; lm, lo = K.family(f'leg_{q}', 0.024)
    K.tube(lm, J[0] + V((0, 0, 0.05)), J[1], 0.17 if hind else 0.15, 0.11, 6); K.tube(lm, J[1], J[2], 0.105, 0.095, 4); f = V((J[3].x, J[2].y - 0.04, 0.08)); B(lm, f, 0.135, 1, 1.35, 0.62)
    leg = K.to_mesh(lo, f'leg_{q}', voxel=0.026, ratio=0.09, smooth_it=2)
    for a in leg.data.attributes['pid'].data: a.value = LEG
    K.soft_weights(leg, ['barrel'] + [f'leg_{q}_{i}' for i in range(3)], t0={f'leg_{q}_0': 0.12}); legs.append(leg)
    for k in (-1, 0, 1): B_ = V((f.x + 0.075 * k, f.y - 0.13, 0.06)); K.ellipsoid(bits, B_, (0.055, 0.09, 0.06), LEG, f'leg_{q}_2', seg=7, rings=5, g=0.5); tg(B_ + V((0, -0.06, 0)), (0, -1, -0.3), 0.14, 0.035, CLAW, f'leg_{q}_2')
    lt = K.surface([leg])
    c, d, r = N.around(lt, f'leg_{q}_1', 0.92); ring(bits, c, d, r - 0.005, 0.1, 0.035, GOLD, f'leg_{q}_1', sides=10)
btree = K.surface([body])
# ---- The mask: a cat's face in gold under a striped headdress that falls to the collar, one blade of stone on the crown ----
HC = HD + V((0, -0.06, 0.14)); k_ = 1.3; hp = lambda x, y, z: HC + V((x, y, z)) * k_; hm, ho = K.family('head', 0.014); hb = lambda x, y, z, r, *a, **k: B(hm, hp(x, y, z), r * k_, *a, **k)
hb(0, 0.02, 0.05, 0.13, 1.0, 1.05, 1.0); hb(0, -0.1, -0.01, 0.075, 1.15, 1.0, 0.8); hb(0, -0.17, -0.005, 0.055, 1.2, 1.1, 0.75); hb(0, -0.22, -0.01, 0.045, 1.2, 1.0, 0.8); hb(0, -0.12, -0.115, 0.055, 1.05, 1.7, 0.5); hb(0, -0.1, 0.06, 0.04, 2.2, 0.9, 0.7)
for s in (1, -1): hb(0.055 * s, -0.12, 0.035, 0.026, 1.4, 0.9, 0.7, neg=True); hb(0.085 * s, -0.04, -0.03, 0.05)
head = K.to_mesh(ho, 'head', voxel=0.016, ratio=0.12, smooth_it=2)
for a in head.data.attributes['pid'].data: a.value = HEAD
K.rigid(head, 'head'); ht = K.surface([head]); K.ellipsoid(bits, hp(0, -0.16, -0.07), (0.085, 0.1, 0.035), MOUTH, 'head', g=0)
for s in (1, -1):
    loc = K.hit(ht, hp(0.055 * s, -3, 0.035), V((0, 1, 0)))[0]; loc and K.ellipsoid(bits, loc, (0.036, 0.014, 0.018), EYE, 'head', rot=O.rot((0, 1, 0), -0.25 * s), seg=8, rings=5, g=1)
    [tg(hp(0.045 * s * (1 - 0.3 * j), -0.24 + 0.04 * j, -0.035), (0, -0.1, -1), 0.07, 0.016, CLAW, 'head') for j in (0, 1)]; tg(hp(0.1 * s, 0.04, 0.13), (0.5 * s, 0.1, 1), 0.17, 0.07, GOLD, 'head', flat=0.4)
K.ellipsoid(bits, hp(0, 0.05, 0.1), (0.2, 0.21, 0.17), GOLD, 'head', seg=12, rings=7, g=0.8); tg(hp(0, 0.0, 0.2), (0, 0.2, 1), 0.3, 0.08, FEATHER, 'head', flat=0.4)
n, k = 8, 21; vs, gs, fs = [], [], []
for q in (0, 1):
    for i in range(n):
        t = i / (n - 1)
        for j in range(k): a = 0.62 + (math.tau - 1.24) * j / (k - 1); r_ = (0.17 + 0.13 * math.sin(math.pi * min(1, t * 1.05) * 0.62)) * (1 - 0.12 * q) * (1 + 0.05 * (j % 2)); vs.append(hp(math.sin(a) * r_ * 1.05, 0.05 - math.cos(a) * r_ * 0.95, 0.15 - (0.52 + 0.12 * max(0, math.cos(a))) * t)); gs.append(0.5 + 0.5 * (j % 2))
Q_ = lambda i, j, q: q * n * k + i * k + j
for i in range(n - 1):
    for j in range(k - 1): fs += [(Q_(i, j, 0), Q_(i + 1, j, 0), Q_(i + 1, j + 1, 0), Q_(i, j + 1, 0)), (Q_(i, j, 1), Q_(i, j + 1, 1), Q_(i + 1, j + 1, 1), Q_(i + 1, j, 1))]
    fs += [(Q_(i, 0, 0), Q_(i, 0, 1), Q_(i + 1, 0, 1), Q_(i + 1, 0, 0)), (Q_(i, k - 1, 0), Q_(i + 1, k - 1, 0), Q_(i + 1, k - 1, 1), Q_(i, k - 1, 1))]
fs += [(Q_(n - 1, j, 0), Q_(n - 1, j, 1), Q_(n - 1, j + 1, 1), Q_(n - 1, j + 1, 0)) for j in range(k - 1)]; bits.add(vs, fs, GOLD, gs, 'head')
[tg(HD + V((0.03 * j, 0.14, 0.0 - 0.13 * j)), (0, 1, 0.75), 0.28, 0.11, STONE, 'chest', flat=0.4) for j in range(3)]
def vane(o, d, L, w, bone, back=0.03):      # one feather of stone, broad in the wing's plane: a ridge down its middle, a cut point
    d = d.normalized(); sd = d.cross(V((0, 1, 0))).normalized(); n = sd.cross(d).normalized(); vs, gs, fs = [], [], []
    for t, k in ((0, 0.6), (0.45, 1.0), (0.84, 0.85)): c = o + d * L * t; vs += [c - sd * w * k, c + n * back, c + sd * w * k, c - n * back]; gs += [t] * 4
    vs.append(o + d * L); gs.append(1.0)
    for i in range(2):
        for k in range(4): fs.append((i * 4 + k, i * 4 + (k + 1) % 4, i * 4 + 4 + (k + 1) % 4, i * 4 + 4 + k))
    fs += [(8 + k, 8 + (k + 1) % 4, 12) for k in range(4)] + [(3, 2, 1, 0)]; bits.add(vs, fs, FEATHER, gs, bone)
# ---- Belt, shoulders' facets, tail and wings ----
WZ = 1.42; N.girdle(bits, btree, WZ, -0.012, 0.2, 0.05, GOLD, 'hips'); [N.girdle(bits, btree, WZ + dz, -0.01, 0.035, 0.07, GOLD, 'hips') for dz in (-0.1, 0.1)]; f = K.hit(btree, V((0, -2, WZ)), V((0, 1, 0)))[0]; K.ellipsoid(bits, f + V((0, -0.06, 0)), (0.05, 0.03, 0.12), GOLD, 'hips', seg=6, rings=5, g=1)
for s, x in SIDES:
    ua = bh(f'upperarm.{x}'); [tg(ua + V((0.03 * s + 0.07 * j * s, 0.03, 0.08 - 0.03 * j)), (1 * s, 0.1, 0.55 - 0.4 * j), 0.27, 0.14, STONE, f'upperarm.{x}', flat=0.5) for j in (0, 1)]; c, d, r = N.around(btree, f'lowerarm.{x}', 0.1); tg(c + V((0, 0.06, 0)), (-0.2 * s, 1, 0.2), 0.2, 0.09, STONE, f'lowerarm.{x}')
    A, T = W[x]; P = [A, A + V((0.42 * s, 0.22, -0.12)), A + V((0.72 * s, 0.34, 0.3)), A + V((0.86 * s, 0.36, 0.95)), A + V((1.0 * s, 0.34, 1.35))]; pts = [O_ for O_ in P]
    def along(t): t = t * (len(P) - 1); i = min(int(t), len(P) - 2); return P[i].lerp(P[i + 1], t - i)
    for i in range(8): a, b = along(i / 8), along((i + 1) / 8); r = 0.115 * (1 - 0.6 * i / 8); K.lathe(bits, a, b - a, [(0, 0), (0, r), ((b - a).length * 1.05, r * 0.86), ((b - a).length * 1.05, 0)], STONE, f'wing.{x}', sides=6)
    for rank, (n_, L0, L1, w) in enumerate(((13, 0.5, 1.3, 0.095), (11, 0.32, 0.78, 0.09), (9, 0.2, 0.42, 0.085))):
        for i in range(n_): t = (i + 0.5) / n_; an = -1.75 + 2.2 * t ** 1.1; vane(along(t) + V((0, -0.045 * rank - 0.006 * i, 0)), V((math.cos(an) * s, 0.12, math.sin(an))), L0 + (L1 - L0) * t, w * (1 + 0.25 * t), f'wing.{x}')
tb = [b.name for b in rig.data.bones if b.name.startswith('tail_')]; t0 = bh('tail_0'); Q = [t0 - V((0, 0.2, 0.02)), t0 + V((0, 0.2, -0.03)), t0 + V((0, 0.55, -0.32)), t0 + V((0.05, 0.85, -0.52)), t0 + V((0.08, 1.15, -0.5))]
for i in range(4): a, b = Q[i], Q[i + 1]; r = 0.055 - 0.008 * i; K.lathe(bits, a, b - a, [(0, 0), (0, r), ((b - a).length * 1.08, r * 0.85), ((b - a).length * 1.08, 0)], STONE, tb[min(i // 2, len(tb) - 1)], sides=6)
tg(Q[4], (0.02, 1, 0.05), 0.42, 0.11, FEATHER, tb[-1], flat=0.35, profile=lambda t: 0.4 + 2.2 * t - 2.6 * t ** 1.8)
acts = [a.name for a in bpy.data.actions]; print('CLIPS', acts)
for c, amp, k in (('Idle', 5, 1), ('Running_A', 14, 1), ('Hit_A', 14, 0.5)): c in acts and O.key(c, lambda t, amp=amp, k=k: {f'wing.{x}': ((0, 1, 0), -s * amp * O.S(t, k)) for s, x in SIDES})
'1H_Melee_Attack_Chop' in acts and O.key('1H_Melee_Attack_Chop', lambda t: {f'wing.{x}': ((0, 1, 0), -s * 26 * O.S(min(1, t * 1.2), 0.5)) for s, x in SIDES}); 'Death_A' in acts and O.key('Death_A', lambda t: {f'wing.{x}': ((0, 1, 0), s * 50 * float(ss(0.1, 0.8, t))) for s, x in SIDES})
PAL = {'moam': dict(st=((9, 10, 38), (34, 38, 92), (112, 120, 196)), gd=((130, 92, 20), (255, 226, 96)), eye=(90, 255, 140)), 'base': dict(st=((5, 5, 20), (20, 19, 54), (84, 82, 150)), gd=((104, 58, 16), (236, 168, 72)), eye=(60, 240, 120))}
def paint(b, C=PAL['base']):
    T = [rgb(*c) for c in C['st']]; n = b.nrm; fc = 0.5 + 0.5 * np.sin(np.round(n[..., 0:1] * 3) * 5.1 + np.round(n[..., 1:2] * 3) * 3.7 + np.round(n[..., 2:3] * 3) * 7.3); st = mix(mix(T[0], T[1], 0.35 + 0.65 * fc), T[2], ss(0.2, 0.95, b.up) * 0.55 + 0.15 * fc) * b.occ; ed = ss(0.055, 0.02, np.abs(b.noise(3.2, 1, 6) - 0.5)); st = mix(st, T[2], ed * 0.25)
    gd = b.metal(*(rgb(*c) for c in C['gd'])); gd = mix(gd, rgb(90, 34, 10) * b.occ, ss(0.07, 0.03, np.abs(b.noise(7.0, 2, 9) - 0.5)) * 0.75); hd = mix(gd, rgb(16, 14, 30), ss(-0.035, -0.06, (b.z - HC.z) / k_) * 0.0)
    fe = mix(T[0], T[1], 0.4 + 0.6 * fc) * b.occ; fe = mix(fe, T[2], ss(0.3, 0.6, b.g) * 0.4); fe = mix(fe, rgb(*C['gd'][1]) * (0.6 + 0.4 * b.occ), ss(0.68, 0.8, b.g)); one = np.ones_like(b.g)
    return b.layer(st, ((LEG, st), (HEAD, hd), (GOLD, gd), (FEATHER, fe), (CLAW, T[0] * 1.4 * one), (MOUTH, rgb(20, 8, 20) * one), (EYE, rgb(*C['eye']) * one)))
def every(b): K.save_tex(paint(b, PAL['moam']), f'{OUT}/obsidian-moam_texture.png'); return paint(b)
for o in [body, head] + legs:      # cut stone: flat facets
    for p in o.data.polygons: p.use_smooth = False
N.finish('obsidian', [body, head] + legs + [bits.build(smooth=False)], every, glow=[EYE], strength=0.8)
