# Dungeon bosses WoW gave a creature's body of their own, or one ours was too far from (Steve 2026-12-28: "Shouldn't you correct the ones further
# from wows?"), each on a rig made here (outfliers.py's `Own`) and shaped from its own large WoW picture:
#
#   eck            Eck the Ferocious: a squat black frog of a thing sat up on splayed feet, a head as wide as his chest and mostly mouth, crowded
#                  with long fangs, ears like a bat's standing over it, a ribbed teal belly, spined flanks, two little arms hung before him
#   tendris        Tendris Warpwood: an ancient, stumps of trunk for horns, a bearded face in his breast, root toes and long hooked hands
#
#   python scripts/blender/lairbeasts.py <unused> <out dir> <form>
import math, os, sys
import bpy
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outfliers as F, northkit as N, elemkit as K
from outfliers import (Own, SIDES, S, X_, Y_, Z_, V, SKIN, EYE, HEAD, FUR, HORN, WING, WING2, GLOW, SPIKE, TOOTH, MOUTH, LEG, SHELL, curve, merge, mix, one, rad, rgb, rot, rt, sm, ss)
from outdens import crawler
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f


@form
def eck():
    B = [('hips', (0, 0.25, 0.62), (0, 0.02, 1.1), 'root'), ('chest', (0, 0.02, 1.1), (0, -0.08, 1.6), 'hips'), ('head', (0, -0.05, 1.66), (0, -0.8, 1.95), 'chest'), ('jaw', (0, -0.12, 1.6), (0, -0.78, 1.52), 'head'),
         ('ear.*', (0.46, -0.05, 2.1), (0.95, 0.1, 2.85), 'head'), ('thigh.*', (0.32, 0.2, 0.68), (0.66, 0.02, 0.72), 'hips'), ('shin.*', (0.66, 0.02, 0.72), (0.72, 0.12, 0.2), 'thigh.*'), ('foot.*', (0.72, 0.12, 0.2), (1.12, -0.42, 0.06), 'shin.*'),
         ('arm.*', (0.38, -0.12, 1.28), (0.5, -0.3, 0.86), 'chest'), ('hand.*', (0.5, -0.3, 0.86), (0.28, -0.6, 0.5), 'arm.*')]
    def flesh(bl, tb):
        bl((0, 0.22, 0.72), 0.45, 1.0, 1.0, 0.95); bl((0, 0.08, 1.0), 0.41, 1.0, 0.95, 1.1); bl((0, 0.02, 1.35), 0.4, 1.08, 0.92, 1.0); bl((0, 0.04, 1.62), 0.4, 1.15, 0.9, 0.8)
        # the head: broader than it's deep, coming to a low peak, brows heavy over the eyes, the jaw as wide as the skull
        bl((0, -0.12, 2.06), 0.47, 1.12, 0.98, 0.76); bl((0, -0.04, 2.32), 0.27, 1.15, 1.05, 0.85); tb((0, -0.02, 2.36), (0, 0.04, 2.62), 0.17, 0.05, 5); bl((0, -0.46, 1.98), 0.36, 1.32, 0.9, 0.62); bl((0, -0.62, 1.93), 0.24, 1.6, 0.85, 0.6)
        bl((0, -0.22, 1.56), 0.38, 1.24, 1.05, 0.5); bl((0, -0.5, 1.5), 0.3, 1.42, 1.0, 0.42)
        for s in (1, -1):
            bl((0.33 * s, -0.4, 2.13), 0.17, 1.25, 1.1, 0.6, rot=rot(Y_, 0.42 * s)); bl((0.42 * s, -0.12, 1.78), 0.22, 0.75, 1.1, 1.3); bl((0.4 * s, 0.02, 1.45), 0.24, 0.9, 0.9, 1.0)
            tb((0.3 * s, 0.22, 0.66), (0.66 * s, 0.02, 0.74), 0.3, 0.21); tb((0.66 * s, 0.02, 0.72), (0.72 * s, 0.12, 0.2), 0.2, 0.13); tb((0.72 * s, 0.12, 0.17), (1.05 * s, -0.34, 0.1), 0.14, 0.17); bl((1.08 * s, -0.38, 0.08), 0.21, 1.25, 1.25, 0.42)
            tb((0.4 * s, -0.1, 1.3), (0.52 * s, -0.3, 0.88), 0.15, 0.11); tb((0.52 * s, -0.3, 0.86), (0.3 * s, -0.56, 0.54), 0.12, 0.1); bl((0.28 * s, -0.62, 0.48), 0.13, 1.1, 1.0, 0.8)
        bl((0, -0.68, 1.7), 0.17, 2.9, 2.2, 0.62, neg=True, stiff=4)
    o = Own('eck', B, flesh, pos=0.14, voxel=0.022, ratio=0.13, ao=0.3, bias={'head': 1.4, 'jaw': 1.2}); tg = o.tg
    o.ball((0, -0.42, 1.71), (0.43, 0.36, 0.14), MOUTH, 'head', g=0, seg=16); o.ball((0, -0.52, 1.63), (0.15, 0.26, 0.05), SHELL, 'jaw', g=0.7)      # (his gullet, and a red tongue)
    for k in range(13):      # long fangs crowded all round his mouth, both ways
        u = (k - 6) / 6; a = u * 1.25; x, y = 0.5 * math.sin(a), -0.32 - 0.5 * math.cos(a) * (1 - 0.1 * abs(u)); L = 0.24 + 0.08 * (k % 2); tg((x, y + 0.04, 1.87 - 0.03 * u * u), (0.1 * u, -0.12, -1), L, 0.042, TOOTH, 'head', rings=5)
        u = (k - 5.5) / 6; a = u * 1.2; x, y = 0.49 * math.sin(a), -0.32 - 0.5 * math.cos(a); k < 12 and tg((x, y + 0.05, 1.53), (0.12 * u, -0.1, 1), L * 0.95, 0.042, TOOTH, 'jaw', rings=5)
    o.eyes(0.36, -0.55, 2.06, (0.1, 0.085, 0.085), d=(0.55, -0.85, 0.12))
    tg((0, 0.03, 2.55), (0, 0.25, 1), 0.24, 0.07, SPIKE, 'head', flat=0.45)
    for i in range(5): tg((0, 0.3 + 0.04 * (i % 2), 2.12 - 0.26 * i), (0, 1, 0.5), 0.26 - 0.02 * i, 0.09, SPIKE, 'head' if i < 1 else 'chest' if i < 3 else 'hips', flat=0.4)
    for s, x in SIDES:
        e = [V((0.47 * s, -0.08, 2.02)), V((0.66 * s, 0.0, 2.4)), V((1.0 * s, 0.12, 2.98))]; back = [V((0.44 * s, 0.16, 1.82)), V((0.86 * s, 0.24, 2.18)), V((1.0 * s, 0.12, 2.98))]      # an ear like a bat's: its skin between two ribs, wide at its foot, come to a point
        C1, C2 = curve([e[0], e[1], e[2]], 21), curve([back[0], back[1], back[2]], 21); o.sheet(lambda t: C1[int(round(t * 20))], lambda t: C2[int(round(t * 20))], 12, 5, WING, [f'ear.{x}'], th=0.02, camber=0.05 * s, up=(1, 0, 0), name=f'ear{x}')
        o.path(C1[::4], [0.06, 0.055, 0.045, 0.035, 0.025, 0.008], LEG, f'ear.{x}', sides=6); o.path(C2[::4], [0.045, 0.04, 0.035, 0.03, 0.02, 0.006], LEG, f'ear.{x}', sides=6)
        P = curve([(0.5 * s, -0.36, 1.88), (0.6 * s, -0.44, 1.7), (0.58 * s, -0.4, 1.4), (0.55 * s, -0.36, 1.08)], 8); o.path(P, [0.04, 0.036, 0.032, 0.03, 0.028, 0.024, 0.018, 0.005], LEG, 'head', sides=6)      # a thin feeler at each corner of his mouth
        for i, z in enumerate((1.42, 1.22)): tg((0.4 * s, 0.02, z), (1, 0.0, 0.15) if s > 0 else (-1, 0.0, 0.15), 0.5, 0.085, SPIKE, 'chest', bend=V((0, 0, 1)), bendk=0.7, rings=6); tg((0.54 * s, 0.02, z + 0.02), (0.35 * s, 0, 1), 0.15, 0.04, SPIKE, 'chest', rings=4)
        for a in (-0.7, -0.25, 0.2, 0.65):      # great splayed feet, four long toes each
            q = 0.72 * s; d = V((math.sin(q + a), -math.cos(q + a), 0)); c = V((1.08 * s, -0.38, 0.09)); tg(c + d * 0.06, d + V((0, 0, 0.12)), 0.42, 0.095, LEG, f'foot.{x}', flat=0.7, bend=V((0, 0, -1)), bendk=0.35, rings=7); tg(c + d * 0.4, d + V((0, 0, -0.1)), 0.21, 0.05, TOOTH, f'foot.{x}', bend=V((0, 0, -1)), bendk=0.3, rings=5)
        for a in (-0.5, 0, 0.5): c = V((0.28 * s, -0.66, 0.46)); d = V((0.6 * math.sin(a), -0.55, -0.8)); tg(c, d, 0.24, 0.055, LEG, f'hand.{x}', rings=5); tg(c + d.normalized() * 0.2, d + V((0, 0.35, -0.2)), 0.17, 0.036, TOOTH, f'hand.{x}', rings=4)
    def paint(p):
        n = p.noise(5.0, 3, 6); sk = p.hide(rgb(6, 7, 11), rgb(27, 29, 38), rgb(84, 88, 104), 2.6); sk = sk * (0.76 + 0.4 * n) * p.occ
        band = ss(0.3, 0.7, np.sin(p.z * 26 + 2.5 * n)) * ss(0.42, 0.55, p.ax) * ss(1.2, 1.0, p.z); sk = mix(sk, rgb(12, 12, 18) * p.occ, band * 0.6)
        fr = ss(-0.02, -0.14, p.y) * ss(0.38, 0.3, p.ax) * ss(0.45, 0.6, p.z) * ss(1.58, 1.46, p.z); rib = 0.35 + 0.3 * np.cos(p.z * 58 - 7 * p.ax); bel = mix(rgb(26, 84, 92), rgb(104, 178, 176), rib) * (0.7 + 0.35 * n); bel = mix(bel, rgb(150, 250, 246), ss(0.045, 0.012, p.ax) * 0.9); bel = mix(bel, rgb(92, 44, 66), ss(0.2, 0.32, p.ax) * 0.75); sk = mix(sk, bel * (0.4 + 0.6 * p.occ), fr)
        soc = np.clip(1.5 * np.exp(-(((p.ax - 0.4) / 0.13) ** 2 + ((p.z - 2.06) / 0.1) ** 2)), 0, 1) * ss(-0.25, -0.4, p.y); sk = mix(sk, rgb(10, 12, 16) * one(p), soc * 0.8)
        fn = mix(rgb(14, 26, 28), rgb(58, 104, 84), ss(0.0, 0.8, p.g)) * (0.7 + 0.35 * p.strands(9.0, 5, (1, 0.2, 0.2), 24)) * (0.5 + 0.5 * p.occ)
        return p.layer(sk, ((WING, fn), (LEG, mix(rgb(16, 18, 28), rgb(56, 62, 84), p.g) * (0.5 + 0.5 * p.occ)), (SPIKE, p.horn(rgb(46, 50, 62), rgb(116, 122, 134), rgb(196, 202, 206))), (TOOTH, p.horn(rgb(140, 132, 128), rgb(222, 218, 212), rgb(255, 255, 252))), (SHELL, mix(rgb(120, 34, 40), rgb(226, 112, 108), p.g)), (MOUTH, rgb(52, 12, 18) * one(p)), (EYE, rgb(110, 255, 186) * one(p))))
    o.paint(paint, strength=0.5); crawler(o, [('thigh', 0.7, 0), ('shin', -0.5, 0.12), ('foot', 0.35, 0.2), ('arm', 0.8, 0.5), ('hand', 0.5, 0.55), ('ear', 0.12, 0.3)], jaw='jaw', idle=3, swing=34, bob=0.09, lunge=0.5, rear=14, fall=0.42, lie=-10, roll=80, tamp=8)


@form
def tendris():      # Tendris Warpwood: an ancient, two trunks of legs in ruffs of bark, long arms ending in great hooked hands, a bearded skull of a face set in his breast under a bush, carved stumps standing up from his head and out from his shoulders
    B = [('hips', (0, 0.05, 1.45), (0, 0.02, 1.95), 'root'), ('chest', (0, 0.02, 1.95), (0, 0, 2.6), 'hips'), ('head', (0, -0.05, 2.5), (0, -0.1, 3.05), 'chest'), ('jaw', (0, -0.3, 2.3), (0, -0.5, 1.95), 'chest'),
         ('thigh.*', (0.36, 0.05, 1.4), (0.52, -0.04, 0.82), 'hips'), ('shin.*', (0.52, -0.04, 0.82), (0.58, 0.04, 0.16), 'thigh.*'), ('foot.*', (0.58, 0.04, 0.16), (0.62, -0.4, 0.06), 'shin.*'),
         ('arm.*', (0.68, 0.02, 2.5), (1.08, 0.02, 1.85), 'chest'), ('fore.*', (1.08, 0.02, 1.85), (1.3, -0.15, 1.08), 'arm.*'), ('hand.*', (1.3, -0.15, 1.08), (1.26, -0.4, 0.62), 'fore.*')]
    def flesh(bl, tb):
        bl((0, 0.04, 1.42), 0.33, 1.2, 0.95, 0.8); bl((0, 0.03, 1.75), 0.32, 1.05, 0.95, 1.0); bl((0, 0.03, 2.15), 0.42, 1.12, 0.95, 1.0); bl((0, 0.08, 2.5), 0.45, 1.35, 0.95, 0.85); bl((0, 0.0, 2.78), 0.35, 1.1, 1.0, 0.85)
        # his face: heavy brow, deep sockets, a snub of a nose, broad cheeks, a long jaw
        bl((0, -0.34, 2.72), 0.2, 1.7, 0.8, 0.6); bl((0, -0.36, 2.42), 0.22, 1.2, 0.85, 0.9); bl((0, -0.4, 2.12), 0.18, 1.2, 0.9, 1.1); bl((0, -0.54, 2.5), 0.075, 1.0, 0.8, 1.3)
        for s in (1, -1):
            bl((0.22 * s, -0.36, 2.44), 0.13, 1.0, 0.9, 1.0); bl((0.145 * s, -0.56, 2.59), 0.085, 1.2, 0.9, 0.8, neg=True, stiff=4); tb((0.05 * s, -0.5, 2.68), (0.32 * s, -0.42, 2.8), 0.075, 0.06, 4)
            tb((0.55 * s, 0.05, 2.5), (1.08 * s, 0.02, 1.86), 0.21, 0.13, 7); tb((1.08 * s, 0.02, 1.86), (1.3 * s, -0.13, 1.1), 0.14, 0.27, 8); bl((1.3 * s, -0.2, 0.98), 0.24, 0.85, 1.05, 1.0)
            tb((0.34 * s, 0.05, 1.38), (0.52 * s, -0.04, 0.86), 0.27, 0.23, 6); tb((0.52 * s, -0.03, 0.8), (0.6 * s, 0.03, 0.14), 0.24, 0.32, 6); bl((0.6 * s, -0.08, 0.1), 0.34, 1.1, 1.25, 0.4)
    o = Own('tendris', B, flesh, pos=0.14, voxel=0.028, ratio=0.12, ao=0.35, bias={'jaw': 0.6}); tg = o.tg; R = np.random.RandomState(5); bark = K.surface([o.body])
    o.eyes(0.145, -0.47, 2.59, (0.05, 0.03, 0.03), d=(0.1, -1, 0))
    o.ball((0, -0.545, 2.25), (0.15, 0.05, 0.05), MOUTH, 'chest', g=0, seg=12); [tg((0.045 * k, -0.57, 2.3), (0, -0.1, -1), 0.075, 0.026, TOOTH, 'chest', rings=3) for k in (-2, -1, 1, 2)]
    for k in range(13):      # the beard: roots and moss hanging from cheek to cheek
        u = (k - 6) / 6; p = V((0.32 * u, -0.5 + 0.16 * u * u, 2.17 + 0.2 * u * u)); tg(p, (0.12 * u, -0.25, -1), 0.62 * (1 - 0.45 * abs(u)) + 0.1 * (k % 2), 0.06, FUR if k % 2 else SPIKE, 'jaw' if abs(u) < 0.7 else 'chest', rings=6, bend=V((0, 0.4, -1)), bendk=0.4, flat=0.6)
    for s in (1, -1): tg((0.24 * s, -0.5, 2.28), (0.55 * s, -0.5, -0.5), 0.36, 0.05, TOOTH, 'chest', bend=V((0.2 * s, -0.1, 1)), bendk=1.3, rings=7)      # (small tusks)
    def stump(a, b, r0, r1, bone, n=3):      # a sawn, carved length of trunk: bands cut round it, a pale face to the cut
        a, b = V(a), V(b); L = (b - a).length; pr = [(0, 0), (0, r0)]
        for i in range(n): z = L * (0.35 + 0.55 * i / n); r_ = r0 + (r1 - r0) * z / L; pr += [(z - 0.045, r_), (z - 0.03, r_ * 0.84), (z + 0.03, r_ * 0.84), (z + 0.045, r_)]
        pr += [(L, r1), (L, r1 * 0.8), (L - 0.05, 0)]; K.lathe(o.bits, a, b - a, pr, SHELL, bone, sides=9, g=lambda j, k: 1.0 if j >= len(pr) - 2 else 0.12 if j > 1 and (j - 2) % 4 in (1, 2) and j < len(pr) - 3 else 0.6)
    for s, x in SIDES:
        stump((0.2 * s, 0.05, 2.85), (0.36 * s, 0.05, 3.78), 0.13, 0.2, 'head', 4); stump((0.5 * s, 0.08, 2.62), (1.02 * s, 0.1, 2.86), 0.15, 0.2, 'chest', 2)
        for b, z0, r_, n_, L in (('thigh', 1.02, 0.27, 10, 0.24), ('shin', 0.74, 0.27, 11, 0.26), ('shin', 0.44, 0.3, 11, 0.26)):      # ruffs of split bark down each leg
            cx = 0.46 * s if z0 > 0.9 else 0.55 * s
            for i in range(n_): a = 2 * math.pi * i / n_ + R.rand() * 0.2; d = V((math.sin(a), math.cos(a), 0)); tg(V((cx, 0, z0)) + d * r_ * 0.86, d * 0.55 + V((0, 0, 1)), L, 0.1, SPIKE, f'{b}.{x}', flat=0.4, rings=4)
        for a in (-0.9, -0.3, 0.35, 1.0, 2.2, -2.3): d = V((math.sin(a * 1.0 + 0.1 * s), -math.cos(a), 0)); tg(V((0.6 * s, -0.06, 0.12)) + d * 0.24, d + V((0, 0, 0.1)), 0.42, 0.13, SPIKE, f'foot.{x}', bend=V((0, 0, -1)), bendk=0.4, rings=6)      # roots for toes
        for i in range(7): a = 2 * math.pi * i / 7; d = V((math.sin(a), math.cos(a), 0)); tg(V((1.12 * s, 0, 1.72)) + d * 0.13, d * 0.5 + V((0.05 * s, 0, 1)), 0.26, 0.08, SPIKE, f'fore.{x}', flat=0.4, rings=4)
        for a, L in ((-0.75, 0.62), (-0.2, 0.72), (0.35, 0.68), (1.5, 0.42)):      # long hooked fingers of wood
            c = V((1.3 * s, -0.24, 0.9)) + V((0.17 * math.sin(a) * s, -0.12 * math.cos(a), 0)); d = V((0.35 * math.sin(a) * s, -0.45 * math.cos(a), -1)); tg(c, d, L, 0.085, LEG, f'hand.{x}', bend=V((-0.6 * s, 0.35, -0.2)), bendk=1.2, rings=8)
    for i in range(46):      # a bush over his crown and shoulders, sprigs of it at the waist
        a, q = R.rand() * 6.28, R.rand(); low = i > 35
        p = V((0.36 * math.sin(a), 0.03 + 0.28 * math.cos(a), 1.62 + 0.15 * q)) if low else V((0.5 * math.sin(a) * (0.45 + 0.7 * q), 0.05 + 0.32 * math.cos(a), 3.04 - 0.26 * q)); d = V((math.sin(a), math.cos(a), (0.2 if low else 0.9) - 0.5 * q)); tg(p, d, 0.26 + 0.12 * R.rand(), 0.1, FUR, 'hips' if low else 'head' if q < 0.6 else 'chest', flat=0.35, rings=4)
    def paint(p):
        n = p.noise(4.0, 3, 6); st = p.strands(9.0, 5, (1, 1, 0.16), 22); bk = mix(rgb(36, 38, 27), rgb(80, 83, 62), 0.3 + 0.7 * st); bk = mix(bk, rgb(118, 120, 94), ss(0.7, 0.95, st) * 0.4); bk = bk * (0.75 + 0.5 * n); bk = mix(bk, rgb(64, 88, 32), ss(0.52, 0.66, n) * 0.6 * ss(-0.2, 0.6, p.up)) * (0.35 + 0.65 * p.occ)
        fc = ss(-0.3, -0.42, p.y) * ss(0.4, 0.3, p.ax) * ss(2.0, 2.2, p.z) * ss(2.95, 2.8, p.z); bk = mix(bk, mix(rgb(96, 98, 78), rgb(176, 174, 148), st) * p.occ, fc * 0.75)
        soc = np.clip(1.5 * np.exp(-(((p.ax - 0.145) / 0.075) ** 2 + ((p.z - 2.59) / 0.06) ** 2)), 0, 1) * ss(-0.3, -0.42, p.y); bk = mix(bk, rgb(12, 12, 8) * one(p), soc * 0.9)
        cut = mix(mix(rgb(38, 38, 26), rgb(112, 116, 88), ss(0.1, 0.7, p.g)), rgb(168, 160, 122), ss(0.85, 1.0, p.g)) * (0.7 + 0.4 * st) * (0.5 + 0.5 * p.occ); lf = mix(rgb(20, 30, 10), rgb(98, 122, 42), ss(0, 0.9, p.g)) * (0.75 + 0.4 * n) * (0.5 + 0.5 * p.occ)
        return p.layer(bk, ((SHELL, cut), (FUR, lf), (SPIKE, mix(rgb(34, 34, 22), rgb(120, 122, 90), p.g) * (0.55 + 0.45 * p.occ)), (LEG, mix(rgb(44, 42, 30), rgb(140, 134, 104), 1 - p.g) * (0.6 + 0.4 * p.occ)), (TOOTH, p.horn(rgb(100, 96, 60), rgb(176, 170, 124), rgb(226, 222, 184))), (MOUTH, rgb(14, 12, 8) * one(p)), (EYE, rgb(190, 255, 90) * one(p))))
    o.paint(paint, strength=0.45); crawler(o, [('thigh', 1.0, 0), ('shin', -0.45, 0.14), ('arm', 0.6, 0.5), ('fore', 0.25, 0.6), ('hand', 0.3, 0.6)], jaw='jaw', idle=2.5, swing=24, bob=0.06, lunge=0.4, rear=12, fall=0.95, lie=68, roll=12, tamp=5, sway=3)
    for a, b in (('Run', 'Running_A'), ('Bite', 'Unarmed_Melee_Attack_Punch_A'), ('Hit', 'Hit_A'), ('Death', 'Death_A')): bpy.data.actions[a].name = b      # (the treants' clips, by their names)


if __name__ == '__main__':
    args = sys.argv[1:]; OUT = F.OUT = os.path.abspath(args[1]); X = V((1, 0, 0))
    done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k)); FORMS[args[2]](); N.finish = fin      # (the clips are keyed before the export, so finish() waits for them)
    for a, k in done: fin(*a, **k)
