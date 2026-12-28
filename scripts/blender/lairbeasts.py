# Dungeon bosses WoW gave a creature's body of their own, or one ours was too far from (Steve 2026-12-28: "Shouldn't you correct the ones further
# from wows?"), each on a rig made here (outfliers.py's `Own`) and shaped from its own large WoW picture:
#
#   eck            Eck the Ferocious: a squat black frog of a thing sat up on splayed feet, a head as wide as his chest and mostly mouth, crowded
#                  with long fangs, ears like a bat's standing over it, a ribbed teal belly, spined flanks, two little arms hung before him
#
#   python scripts/blender/lairbeasts.py <unused> <out dir> <form>
import math, os, sys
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


if __name__ == '__main__':
    args = sys.argv[1:]; OUT = F.OUT = os.path.abspath(args[1]); X = V((1, 0, 0))
    done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k)); FORMS[args[2]](); N.finish = fin      # (the clips are keyed before the export, so finish() waits for them)
    for a, k in done: fin(*a, **k)
