# The greater beasts of Northrend's dungeons that stand on another mob's finished rig and clips:
#
#   crusher    the Anub'ar crusher, a lesser crypt lord, on the crypt fiend's rig: a great split teal beetle dome over a low
#              horned head, wings folded behind it, two violet shields edged in gold flanking the face, four thick legs ending
#              in dark hooves, orange scythe arms.
#   anubarak   the lord himself: the same build grown heavier, its horns two tall hooks, thorns down the dome and over the
#              legs, green-lit shell bound with bronze.
#   tharonja   the Prophet of Drak'Tharon, a wind serpent long dead, on the wind serpent's rig: a brown-white spine and ribs, a
#              long toothed skull, wings of bare finger bones with rags of blue web, gold rings on neck and tail.
#
#   python scripts/blender/northlords.py <mobs dir of the models branch> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import bpy, math, sys, os
import numpy as np
from mathutils import Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K, northkit as N
from elemkit import V, Part, EYE, rgb, mix, ss
from northkit import bh, bt, line
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]
SHELL, PLATE, LEGC, HOOF, HORN, TRIM, BELLY, WING, HEAD, BONE, WEB, GOLD, WRAP = 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14
B = K.blob; rot = lambda ax, a: Quaternion(V(ax), a)
def tg(p, a, d, L, w, pid, bone, **k): k.setdefault('sides', 6); k.setdefault('rings', 7); K.tongue(p, V(a), V(d), L, w, pid, bone, **k)
def curve(ps, t):
    ps = [V(p) for p in ps]; q = [ps[0] * 2 - ps[1]] + ps + [ps[-1] * 2 - ps[-2]]; t = t * (len(ps) - 1); i = min(int(t), len(ps) - 2); t -= i; a, b, c, d = q[i:i + 4]; return (b * 2 + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * t * t + (b * 3 - a - c * 3 + d) * t ** 3) * 0.5
def tube(p, ps, r, pid, bone, n=12, sides=8, g=None, flat=1.0):
    P = [curve(ps, i / (n - 1)) for i in range(n)]; vs, gs, fs = [], [], []; nn = None
    for i, q in enumerate(P):
        d = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized(); u = d.cross(V((0.01, 0, 1)) if abs(d.z) < 0.9 else V((1, 0, 0))).normalized() if nn is None else (nn - d * nn.dot(d)).normalized(); nn = u; w = d.cross(u)
        for k in range(sides): a = math.tau * k / sides; vs.append(q + (u * math.cos(a) + w * math.sin(a) * flat) * r(i / (n - 1))); gs.append(i / (n - 1) if g is None else g)
    for i in range(n - 1):
        for k in range(sides): fs.append((i * sides + k, i * sides + (k + 1) % sides, (i + 1) * sides + (k + 1) % sides, (i + 1) * sides + k))
    p.add(vs, fs + [tuple(range(sides))[::-1], tuple(range((n - 1) * sides, n * sides))], pid, gs, bone if isinstance(bone, str) else [bone[min(len(bone) - 1, i * len(bone) // n)] for i in range(n) for _ in range(sides)])


def cryptlord(LORD):
    K.adopt(f'{SRC}/cryptfiend/cryptfiend.glb', OUT, f'{FORM.title()}_Rig', 'cryptfiend_rig')
    for a in bpy.data.actions: a.name = a.name.replace('Cryptfiend', FORM.title())
    K.POS, K.AO_DIST = 0.13, 0.4; bits, limbs = Part('bits'), Part('limbs'); ball = lambda c, r, pid, bone='Body', q=None, g=0.5, seg=12, rings=8: K.ellipsoid(bits, V(c), r if isinstance(r, tuple) else (r, r, r), pid, bone, seg=seg, rings=rings, g=g, **({'rot': q} if q else {}))
    H_ = lambda p: (p[0], p[1] - (0.12 if LORD else 0), p[2] + (0.5 if LORD else 0))     # the lord rears: his face is up between the shields
    # the dome: tall and round, split down the back into two wing cases; the lesser shell behind
    def mesh(name, blobs, pid, bone, voxel=0.045, ratio=0.12):
        m, o = K.family(name, 0.05); [B(m, V(c), r, *s) for c, r, s in blobs]; h = K.to_mesh(o, name, voxel=voxel, ratio=ratio, smooth_it=4)
        for a in h.data.attributes['pid'].data: a.value = pid
        K.rigid(h, bone); return h
    D = V((0, 0.42, 2.12)); dome = mesh('dome', [(D, 1.0, (0.92, 1.08, 1.12)), (D + V((0, -0.45, 0.15)), 0.75, (0.95, 0.9, 1.0))], SHELL, 'Body'); tail = mesh('tail', [((0, 1.75, 1.2), 0.74, (0.95, 1.1, 0.9)), ((0, 2.25, 1.0), 0.5, (0.9, 1.1, 0.85))], SHELL, 'Abdomen')
    under = mesh('under', [((0, 0.3, 1.35), 0.72, (1.0, 1.35, 0.7)), ((0, -0.55, 1.65), 0.52, (1.0, 0.9, 1.15)), ((0, 1.1, 1.1), 0.4, (1, 1.2, 0.8))] + ([((0, -0.72, 1.95), 0.4, (1, 0.9, 1.2))] if LORD else []), BELLY, 'Body')
    head = mesh('head', [(H_(c), r, s_) for c, r, s_ in (((0, -1.12, 1.5), 0.31, (1.1, 1.1, 0.95)), ((0, -1.35, 1.36), 0.22, (1.0, 1.1, 0.9)), ((0, -0.9, 1.6), 0.28, (1, 1, 1)))], HEAD, 'Body', 0.028, 0.14); dt, ht, tt = K.surface([dome]), K.surface([head]), K.surface([tail])
    for s in (1, -1):       # the gilt edge of each wing case, front to back
        P = []
        for i in range(12): a = -1.0 + 2.5 * i / 11; o = V((0.075 * s * (1 + 2.2 * max(0, a)), 0, 0)); d = V((0, math.sin(a), math.cos(a))); q = K.hit(dt, D + o + d * 3, -d)[0]; q and P.append(q + d * 0.01)
        tube(bits, P, lambda t: 0.05, TRIM, 'Body', n=16, sides=6)
        for y, L, w, out in ((1.02, 1.35, 0.26, 0.38), (1.25, 1.0, 0.22, 0.75)): tg(bits, (0.22 * s, y, 2.55), (out * s, 0.75, 1.0), L * (1.15 if not LORD else 1), w, WING, 'Body', flat=0.07, rings=7, profile=lambda t: 0.35 + 1.1 * t if t < 0.65 else 1.07 - 1.4 * (t - 0.65) ** 1.2)
    # the shields either side of his face, gilt all round
    for s in (1, -1):
        c = V((0.66 * s, -0.72, 1.98)); q = rot((0, 0, 1), 0.62 * s) @ rot((1, 0, 0), 0.12); pts = [(-0.36, 0.42), (-0.1, 0.66), (0.24, 0.5), (0.4, 0.05), (0.26, -0.5), (0.0, -0.74), (-0.24, -0.42), (-0.4, 0.0)]; k = 1.12 if LORD else 1.0; n = len(pts); vs, gs, fs, ids = [], [], [], []
        for lay, (sc, y) in enumerate(((1.0, 0.02), (1.0, -0.06), (0.84, -0.13), (0.45, -0.2))): vs += [c + q @ V((x * s * sc * k, y, z * sc * k)) for x, z in pts]; gs += [0.9 - 0.25 * lay] * n
        vs.append(c + q @ V((0, -0.22, 0))); gs.append(0.2)
        for lay, pid in ((0, TRIM), (1, TRIM), (2, PLATE)): bits.add(vs[lay * n:(lay + 2) * n], [((i + 1) % n, i, n + i, n + (i + 1) % n)[::-s] for i in range(n)], pid, gs[lay * n:(lay + 2) * n], 'Body')
        bits.add(vs[3 * n:], [((i + 1) % n, i, n)[::-s] for i in range(n)], PLATE, gs[3 * n:], 'Body'); bits.add(vs[:n], [tuple(range(n))[::s]], TRIM, gs[:n], 'Body')
        # horns: the crusher's curl down before his jaw, the lord's stand up like hooks; mandibles; eyes
        if LORD: tube(bits, [H_(p) for p in ((0.16 * s, -1.3, 1.6), (0.42 * s, -1.65, 1.7), (0.62 * s, -1.75, 2.1), (0.56 * s, -1.6, 2.55), (0.72 * s, -1.55, 2.9))], lambda t: 0.13 * (1 - 0.92 * t ** 1.4), HORN, 'Body', sides=7); tg(bits, H_((0.6 * s, -1.73, 2.05)), (0.8 * s, -0.4, 0.5), 0.3, 0.08, HORN, 'Body')
        else: tube(bits, [(0.16 * s, -1.3, 1.6), (0.36 * s, -1.6, 1.62), (0.42 * s, -1.85, 1.35), (0.3 * s, -1.95, 1.0)], lambda t: 0.12 * (1 - 0.92 * t ** 1.4), HORN, 'Body', sides=7); tg(bits, (0.15 * s, -1.2, 1.72), (0.35 * s, -0.4, 1), 0.36, 0.08, HORN, 'Body', bend=V((0, -1, 0.3)), bendk=0.7)
        tg(bits, H_((0.1 * s, -1.48, 1.26)), (0.5 * s, -0.7, -0.6), 0.34, 0.06, TRIM, 'Body', bend=V((-1 * s, 0, -0.3)), bendk=1.6)
        for x, z, r in ((0.1, 1.55, 0.05), (0.19, 1.48, 0.036)): loc = K.hit(ht, V(H_((x * s, -4, z))), V((0, 1, 0)))[0]; loc and ball(loc, (r, r * 0.6, r * 0.7), EYE, g=1, seg=8, rings=6)
        # the legs: a plated thigh rising to the knee, a gilt cuff, a hoof like a dark cone
        for n_, a, b, c_, r in (('MidFront', (0.5, -0.35, 1.25), (1.22, -0.72, 1.55), (1.45, -1.12, 0.0), 0.27), ('Back', (0.5, 0.75, 1.15), (1.18, 1.05, 1.5), (1.5, 1.45, 0.0), 0.24)):
            a, b, c_ = (V((q_[0] * s, q_[1], q_[2])) for q_ in (a, b, c_)); x = 'L' if s > 0 else 'R'; b1, b2 = f'{n_}Leg.{x}', f'{n_}Leg2.{x}'
            tube(limbs, [a, a.lerp(b, 0.5) + V((0, 0, 0.16)), b], lambda t: r * (0.8 + 0.35 * math.sin(math.pi * t)), LEGC, b1, n=8, sides=9); ball(b, (r * 1.02,) * 3, LEGC, b2, g=0.6); m1 = b.lerp(c_, 0.42)
            tube(limbs, [b, b.lerp(c_, 0.22) + V((0.05 * s, 0, 0)), m1], lambda t: r * (0.95 + 0.25 * t), LEGC, b2, n=6, sides=9); N.ring(bits, m1, c_ - m1, r * 1.17, 0.15, 0.07, TRIM, b2, sides=11)
            tube(limbs, [m1, m1.lerp(c_, 0.45), c_], lambda t: r * (1.18 - 0.08 * t - 0.95 * t ** 3), HOOF, b2, n=9, sides=9)
            tg(bits, b + V((0.05 * s, 0, 0.12)), (0.6 * s, 0.3 * (1 if n_ == 'Back' else -1), 1), 0.62 if LORD else 0.36, 0.13, HORN if LORD else TRIM, b2, bend=V((0, 0, 1)), bendk=0.5); tg(bits, a.lerp(b, 0.55) + V((0, 0, 0.3)), (0.8 * s, 0, 0.6), 0.5, 0.2, PLATE, b1, flat=0.3, rings=5)
            if LORD: tg(bits, b.lerp(c_, 0.3) + V((0.2 * s, 0, 0)), (1 * s, 0, 0.5), 0.4, 0.09, HORN, b2, bend=V((0, 0, 1)), bendk=0.7)
        # scythe arms held before him
        x = 'L' if s > 0 else 'R'; p0, p1, p2 = V((0.42 * s, -0.9, 1.35)), V((0.78 * s, -1.4, 1.42)), V((0.72 * s, -1.85, 0.85)); tube(limbs, [p0, p1], lambda t: 0.13, LEGC, f'FrontLeg.{x}', n=5, sides=8); ball(p1, 0.16, PLATE, f'FrontLeg2.{x}', g=0.7); tube(limbs, [p1, p2], lambda t: 0.13 - 0.02 * t, LEGC, f'FrontLeg2.{x}', n=5, sides=8); N.ring(bits, p2, p2 - p1, 0.12, 0.13, 0.05, TRIM, f'FrontLeg2.{x}', sides=9)
        for dx, L in ((0.0, 0.75), (0.13, 0.5)): tg(bits, p2 + V((dx * s, 0, 0)), (0.15 * s, -0.7, -0.75), L, 0.1, TRIM if not LORD else HORN, f'FrontLeg2.{x}', bend=V((-0.3 * s, 0.5, -0.8)), bendk=1.0)
    if LORD:
        for y, z in ((-0.4, 4), (0.1, 4), (0.6, 4), (1.05, 4)):
            for s in (1, -1): q = K.hit(dt, V((0.4 * s, y, 5)), V((0, 0, -1)))[0]; q and tg(bits, q - V((0, 0, 0.04)), (0.55 * s, 0.35, 1), 0.44, 0.1, HORN, 'Body', bend=V((0, 1, 0)), bendk=0.6)
        for y in (1.5, 1.95, 2.4): q = K.hit(tt, V((0, y, 5)), V((0, 0, -1)))[0]; q and tg(bits, q, (0, 0.6, 1), 0.34, 0.09, HORN, 'Abdomen')
    [N.ring(bits, V((0, -0.62, z)), V((0, 0.25, 1)), 0.5 * k, 0.09, 0.03, WRAP, 'Body', sides=16) for z, k in ((1.42, 1.0), (1.22, 0.92))]
    C = dict(sh=((4, 48, 60), (14, 128, 132), (110, 220, 214)), pl=((34, 30, 92), (84, 88, 172), (150, 176, 226)), tr=((110, 50, 20), (224, 136, 70), (255, 206, 150)), st=((38, 64, 150), (232, 214, 184)), hf=((14, 14, 18), (52, 50, 54), (112, 108, 108)), eye=(120, 220, 255)) if not LORD else dict(sh=((4, 34, 30), (28, 108, 82), (150, 232, 180)), pl=((8, 34, 26), (40, 98, 66), (134, 206, 150)), tr=((40, 32, 16), (112, 96, 52), (180, 164, 104)), st=((20, 40, 40), (62, 84, 72)), hf=((8, 30, 34), (34, 80, 84), (110, 164, 160)), eye=(150, 190, 255))
    def paint(b):
        T = lambda k: [rgb(*c) for c in C[k]]; sh = b.hide(*T('sh'), 3.0); sh = sh * (1 - 0.14 * ss(0.4, 1, np.sin(b.y * 26))); sh = mix(sh, T('sh')[2], ss(0.75, 1.0, b.up) * 0.3); sh = mix(sh, rgb(8, 16, 22), line(b.x, 0.045) * (b.pid == SHELL)[..., None] * (b.z > 1.6) * 0.9)
        if LORD: vein = ss(0.03, 0.012, np.abs(np.mod(b.noise(2.0, 2, 6) * 5, 1) - 0.5)); sh = mix(sh, rgb(200, 255, 220), vein * 0.4)
        pl = b.hide(*T('pl'), 4.0); fl = ss(0.05, 0.03, np.abs(np.mod(b.noise(2.4, 1, 12) * 4.5, 1) - 0.5)); pl = mix(pl, T('tr')[1], fl * 0.45); st = np.where(np.sin(b.x * 34)[...] > 0, T('st')[0], T('st')[1]) * (0.4 + 0.6 * b.occ)
        return b.layer(sh * b.occ, ((SHELL, sh * b.occ), (PLATE, pl * b.occ), (LEGC, b.hide(*T('pl'), 5.0) * b.occ * 0.9), (HOOF, b.hide(*T('hf'), 5.0) * b.occ), (HORN, b.horn(T('tr')[0], T('tr')[1] if not LORD else rgb(70, 78, 56), T('tr')[2])), (TRIM, mix(T('tr')[0], T('tr')[2], 0.25 + 0.6 * b.g) * b.occ), (BELLY, st), (WRAP, mix(rgb(70, 74, 130), rgb(176, 182, 220), b.noise(6.0, 2, 3)) * b.occ if LORD else st), (WING, mix(rgb(96, 88, 92), rgb(190, 178, 170), b.g) * (1 - 0.3 * ss(0.75, 0.95, np.maximum(np.sin(b.z * 45), np.sin(b.x * 45 + 3 * (np.sin(b.z * 22) > 0)))))), (HEAD, b.hide(*T('pl'), 6.0) * b.occ * 0.85), (EYE, rgb(*C['eye']) * np.ones_like(sh))))
    N.finish(FORM, [dome, tail, under, head, limbs.build(), bits.build()], paint, glow=[EYE], strength=0.7)


def tharonja():
    K.adopt(f'{SRC}/windserpent/windserpent.glb', OUT, 'Tharonja_Rig', 'WindSerpent_Rig'); K.POS, K.AO_DIST = 0.07, 0.16; b = Part('bones'); J = ['tail_5', 'tail_4', 'tail_3', 'tail_2', 'tail_1', 'tail_0', 'hips', 'chest', 'neck_0', 'neck_1', 'neck_2']
    P = [(bt('tail_5'), 'tail_5')] + [(bh(j), j) for j in J] + [(bh('head'), 'neck_2')]; pts = [p for p, _ in P]; n = 34
    for i in range(n):        # the spine: one knuckle after another, a thorn on the back of each
        t = i / (n - 1); c = curve(pts, t); d = (curve(pts, min(1, t + 0.02)) - curve(pts, max(0, t - 0.02))).normalized(); bone = P[min(len(P) - 1, max(1, int(t * (len(P) - 1) + 1)))][1]; r = 0.042 + 0.062 * min(1, t * 1.8) - 0.012 * max(0, t - 0.7) / 0.3; q = V((0, 0, 1)).rotation_difference(d)
        K.ellipsoid(b, c, (r, r * 1.05, 0.062), BONE, bone, rot=q, seg=7, rings=5, g=0.35 + 0.4 * (i % 2)); back = V((0, d.z, -d.y)); back = back if back.y > 0 or abs(back.y) < 0.2 and back.z > 0 else back * (1 if t > 0.25 else -1); tg(b, c, back + d * 0.2, 0.1 + 0.05 * min(1, t * 2), 0.032, BONE, bone, rings=4, sides=5)
        if 0.36 < t < 0.8 and i % 2 == 0:       # ribs, open at the breast, longest at the chest
            L = 0.17 + 0.17 * math.exp(-((t - 0.64) / 0.1) ** 2)
            for s in (1, -1): f = -back; tube(b, [c, c + V((L * 0.95 * s, 0, 0)) + back * 0.03 + d * 0.02, c + V((L * 1.05 * s, 0, 0)) + f * L * 0.9 - d * 0.05, c + V((L * 0.35 * s, 0, 0)) + f * L * 1.45 - d * 0.1], lambda t_: 0.046 * (1 - 0.5 * t_), BONE, bone, n=8, sides=5, g=0.6)
    for t in (0.03, 0.4, 0.88): c = curve(pts, t); d = (curve(pts, min(1, t + 0.02)) - curve(pts, max(0, t - 0.02))).normalized(); bone = P[min(len(P) - 1, max(1, int(t * (len(P) - 1) + 1)))][1]; [N.ring(b, c + d * o, d, 0.095, 0.045, 0.035, GOLD, bone, sides=13, bulge=0.02) for o in (-0.05, 0.02)]
    # the skull: long, low, hollow-eyed, horned behind, hung with long teeth; the jaw on its own bone
    H = bh('head'); D = (bt('head') - H).normalized(); U = V((0, -D.z, D.y)) * -1; U = U if U.z > 0 else -U; h = lambda x, f, u: H + V((x, 0, 0)) * 1.25 + D * f * 1.25 + U * u * 1.25; m, o = K.family('skull', 0.012); hb = lambda x, f, u, r, *a, **k: B(m, h(x, f, u), r * 1.25, *a, **k)
    hb(0, 0.02, 0.03, 0.105, 1.05, 1.1, 0.8); hb(0, 0.16, 0.02, 0.085, 1.05, 1.2, 0.7); hb(0, 0.3, 0.0, 0.07, 1.05, 1.2, 0.6); hb(0, 0.4, -0.005, 0.055, 1.15, 1.0, 0.65)
    for s in (1, -1): hb(0.075 * s, 0.1, 0.055, 0.042, neg=True); hb(0.085 * s, 0.07, 0.1, 0.035, 1.0, 1.6, 0.7); hb(0.035 * s, 0.4, 0.04, 0.018, neg=True); hb(0.1 * s, -0.02, -0.02, 0.05)
    skull = K.to_mesh(o, 'skull', voxel=0.011, ratio=0.16, smooth_it=2)
    for a in skull.data.attributes['pid'].data: a.value = HEAD
    K.rigid(skull, 'head'); st = K.surface([skull]); E = lambda c, r, pid, bone, g=0.5: K.ellipsoid(b, c, r, pid, bone, seg=8, rings=6, g=g)
    for s in (1, -1):
        E(h(0.078 * s, 0.1, 0.055), (0.024, 0.024, 0.024), EYE, 'head', 1); tg(b, h(0.08 * s, -0.05, 0.07), D * -1 + V((0.45 * s, 0, 0)) + U * 0.5, 0.34, 0.045, BONE, 'head', bend=U, bendk=0.6); tg(b, h(0.1 * s, -0.05, -0.02), D * -1 + V((0.7 * s, 0, 0)), 0.22, 0.035, BONE, 'head')
        for f, L in ((0.42, 0.13), (0.34, 0.1), (0.27, 0.085), (0.2, 0.07)): tg(b, h(0.05 * s, f, -0.03), U * -1 + D * 0.1, L, 0.02, BONE, 'head', rings=4, sides=5)
        jh, jd = bh('jaw'), (bt('jaw') - bh('jaw')).normalized(); tube(b, [jh + V((0.09 * s, 0, 0)), jh + V((0.085 * s, 0, 0)) + jd * 0.22, jh + V((0.02 * s, 0, 0)) + jd * 0.46], lambda t: 0.033 * (1 - 0.2 * t), BONE, 'jaw', n=7, sides=6, g=0.5)
        for f, L in ((0.42, 0.1), (0.32, 0.08), (0.22, 0.06)): tg(b, jh + V((0.055 * s, 0, 0)) + jd * f, V((0, 0, 1)), L, 0.018, BONE, 'jaw', rings=4, sides=5)
    E(bh('jaw') + (bt('jaw') - bh('jaw')).normalized() * 0.46, (0.04, 0.035, 0.03), BONE, 'jaw')
    # the wings: an arm of bone, long bare fingers bowed at the knuckle, a rag of blue web strung high between them
    for x, s in (('L', 1), ('R', -1)):
        w1, w2, w3, e3 = bh(f'wing1.{x}'), bh(f'wing2.{x}'), bh(f'wing3.{x}'), bt(f'wing3.{x}'); up = V((0, 0, 1)); q = lambda a, c, r0, r1, bone: (tube(b, [a, a.lerp(c, 0.5) + V((0, 0.02, 0.02)), c], lambda t: r0 + (r1 - r0) * t + 0.012 * abs(2 * t - 1) ** 3, BONE, bone, n=7, sides=6, g=0.5), E(c, (r1 * 1.5,) * 3, BONE, bone, 0.8))
        q(w1, w2, 0.068, 0.055, f'wing1.{x}'); q(w2, w3, 0.06, 0.05, f'wing2.{x}'); tg(b, w3, V((0.25 * s, -0.1, 1)), 0.62, 0.05, BONE, f'wing3.{x}', bend=V((-0.6 * s, 0, 0.3)), bendk=0.5)
        tips = [[(0.55, 0.05, 0.2), (1.0, 0.1, 0.02), (1.25, 0.14, -0.42)], [(0.5, 0.1, -0.02), (0.82, 0.16, -0.35), (0.9, 0.2, -0.95)], [(0.3, 0.14, -0.15), (0.45, 0.2, -0.55), (0.42, 0.24, -1.1)], [(0.02, 0.14, -0.25), (0.05, 0.2, -0.6), (-0.05, 0.24, -1.0)]]; F = [[w3] + [w3 + V((p[0] * s, p[1], p[2])) for p in f] for f in tips]
        for i, f in enumerate(F): tube(b, f, lambda t: 0.052 * (1 - 0.8 * t ** 1.5) + 0.008 * math.exp(-((t - 0.45) / 0.07) ** 2), BONE, f'wing3.{x}', n=11, sides=6)
        R_ = [w3, w2 + V((0.1 * s, 0.1, -0.35)), w1 + V((0.08 * s, 0.12, -0.45))]; edges = F + [R_]
        for i in range(len(edges) - 1):     # each web hangs from the knuckle out to about half the finger, its edge torn
            A, C_ = edges[i], edges[i + 1]; m_, k = 7, 5; vs, gs = [], []
            for side in (-1, 1):
                for a in range(k + 1):
                    u = a / k
                    for c in range(m_ + 1): v = c / m_; reach = 0.68 - 0.13 * math.sin(math.pi * v) - 0.09 * (c % 2); p = curve(A, u * reach).lerp(curve(C_, u * reach * (1.6 if i == len(edges) - 2 else 1)), v); vs.append(p + V((0, 0.05 * math.sin(math.pi * v) * u + side * 0.006, 0))); gs.append(u)
            W = m_ + 1; o = (k + 1) * W; fs = []
            for a in range(k):
                for c in range(m_): z = a * W + c; fs += [(z, z + 1, z + W + 1, z + W), (o + z, o + z + W, o + z + W + 1, o + z + 1)]
            for c in range(m_): z = k * W + c; fs.append((z, z + 1, o + z + 1, o + z))
            b.add(vs, fs, WEB, gs, f'wing3.{x}' if i < len(edges) - 2 else f'wing2.{x}')
    def paint(p):
        n = p.noise(9.0, 3, 5); bn = mix(rgb(80, 40, 22), rgb(184, 122, 80), 0.25 + 0.75 * p.g); bn = mix(bn, rgb(232, 206, 172), ss(0.45, 0.75, n) * 0.6) * (0.35 + 0.65 * p.occ); bn = mix(bn, rgb(50, 24, 14), ss(0.62, 0.8, p.noise(20.0, 2, 8)) * 0.3)
        wb = mix(rgb(16, 40, 66), rgb(80, 150, 178), ss(0.0, 1.0, p.g + 0.25 * np.sin(p.noise(7.0, 2, 4) * 24)))
        return p.layer(bn, ((HEAD, mix(bn, rgb(222, 200, 170), 0.45) * (0.4 + 0.6 * p.occ)), (WEB, wb), (GOLD, p.metal(rgb(110, 70, 16), rgb(250, 206, 86))), (EYE, rgb(110, 230, 255) * np.ones_like(bn))))
    N.finish(FORM, [skull, b.build()], paint, glow=[EYE], strength=0.8)


if __name__ == '__main__': tharonja() if FORM == 'tharonja' else cryptlord(FORM == 'anubarak')
