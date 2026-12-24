# The Black Temple's and the Sunwell's beasts, on rigs of their own (outfliers.py's `Own`, tempestbeasts.py's way):
#
#   dragonturtle   a turtle as big as a house with a dragon's head: a slate shell of stacked wedges over a skirt of pale ribs,
#                  four pillars of orange scale, a tall neck white down the front, a crested beak with long whisker fins.
#
#   python scripts/blender/templebeasts.py <dir with the .gltf rigs> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: models branch.)
from tempestbeasts import *
from tempestbeasts import FORMS as _T
import tempestbeasts as _tb
import numpy as np
globals().update({k: v for k, v in vars(_tb).items() if not k.startswith('__')})
SHELL = 31


def dragonturtle():
    L = {'f': (0.86, -0.62, 1.05), 'b': (0.84, 0.95, 1.0)}
    B = [('hips', (0, 0.5, 1.15), (0, -0.3, 1.25), 'root'), ('neck', (0, -0.6, 1.3), (0, -1.15, 2.1), 'hips'), ('head', (0, -1.15, 2.25), (0, -1.75, 2.45), 'neck'), ('jaw', (0, -1.25, 2.12), (0, -1.75, 2.1), 'head'), ('tail_0', (0, 1.35, 0.95), (0, 1.9, 0.6), 'hips')]
    for k, p in L.items(): B += [(f'leg{k}.*', p, (p[0] * 1.12, p[1] * 1.05, 0.45), 'hips'), (f'toe{k}.*', (p[0] * 1.12, p[1] * 1.05, 0.45), (p[0] * 1.14, p[1] * 1.05 - 0.2, 0.0), f'leg{k}.*')]
    def flesh(bl, tb):
        bl((0, 0.2, 1.1), 0.8, 1.05, 1.35, 0.75); P = curve([(0, -0.35, 1.05), (0, -0.85, 1.3), (0, -1.1, 1.8), (0, -1.2, 2.25)], 14); [bl(p, float(np.interp(i / 13, [0, 0.4, 1], [0.6, 0.48, 0.34])), 0.95, 0.95, 1.0) for i, p in enumerate(P)]
        bl((0, -1.32, 2.42), 0.32, 1.05, 1.15, 0.9); bl((0, -1.62, 2.44), 0.21, 1.1, 1.3, 0.85); bl((0, -1.84, 2.42), 0.13, 1.0, 1.1, 1.0); tb((0, -1.25, 2.14), (0, -1.72, 2.12), 0.21, 0.13, 6); bl((0, -1.75, 2.26), 0.13, 1.6, 1.3, 0.5, neg=True, stiff=4)
        tb((0, 1.25, 0.95), (0, 1.9, 0.6), 0.3, 0.06, 8)
        for s in (1, -1):
            bl((0.2 * s, -1.45, 2.58), 0.1, 1.1, 1.5, 0.7)
            for k, p in L.items(): x, y = p[0] * s, p[1]; bl((x, y, 1.0), 0.47, 0.95, 1.05, 1.0); tb((x * 1.05, y * 1.03, 0.9), (x * 1.14, y * 1.05, 0.2), 0.4, 0.33, 7); bl((x * 1.14, y * 1.05 - 0.08, 0.14), 0.36, 1.1, 1.2, 0.55)
    o = Own('dragonturtle', B, flesh, soft=['hips', 'neck', 'head', 'jaw', 'tail_0'] + [f'{a}{k}.{x}' for a in ('leg', 'toe') for k in 'fb' for x in 'LR'], voxel=0.034, ratio=0.12, ao=0.4); tg = o.tg
    # the shell: a dark dome, its skirt a fat roll of pale ribs, wedges of slate stacked up its back in rows, raked rearward
    K.lathe(o.bits, V((0, 0.35, 1.3)), V((0, 0.12, 1)), [(0, 1.1), (0.25, 1.16), (0.55, 0.98), (0.8, 0.62), (0.93, 0.0)], WEB2, 'hips', sides=18)
    n = 30; E = lambda a, r=1.0, z=0.0: V((1.17 * r * math.sin(a), 0.35 + 1.36 * r * math.cos(a), 1.32 + 0.2 * math.cos(a) * -0.6 + z))
    for k in range(n): a = TAU * k / n; o.path([E(a - 0.105, 0.94, 0.17), E(a, 1.07, 0.06), E(a + 0.0, 1.08, -0.08), E(a - 0.0, 0.96, -0.2)], [0.12, 0.165, 0.165, 0.11], BONE, 'hips', sides=6)
    def wedge(c, d, w, h, L_):      # a blunt slab with a sharp back edge
        d = d.normalized(); r = V((d.y, -d.x, 0)).normalized() if abs(d.z) < 0.98 else V((1, 0, 0)); u = r.cross(d).normalized(); u = u if u.z > 0 else -u
        vs = [c + r * a * w + u * b * h for a, b in ((-1, -0.7), (1, -0.7), (0.8, 0.8), (-0.8, 0.8))] + [c + d * L_ + r * a * w * 0.6 + u * b * h for a, b in ((-1, -0.1), (1, -0.1), (0.45, 1.25), (-0.45, 1.25))]; o.bits.add(vs, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], SHELL, [0.1] * 4 + [1.0] * 4, 'hips')
    for y, z, m_, w, h, l in ((-0.62, 1.8, 1, 0.33, 0.26, 0.72), (-0.2, 2.1, 1, 0.36, 0.3, 0.9), (0.25, 2.18, 2, 0.38, 0.3, 0.95), (0.7, 2.05, 1, 0.36, 0.28, 0.9), (1.05, 1.78, 1, 0.34, 0.24, 0.72)):
        for i in range(-m_, m_ + 1): wedge(V((0.5 * i, y + 0.05 * abs(i), z - 0.2 * abs(i) ** 1.5)), V((0.5 * i, 0.8, 0.62 - 0.1 * abs(i))), w, h, l * (1 - 0.08 * abs(i)))
    # crest, whisker fins, beak, claws
    tg((0, -1.5, 2.62), (0, 0.12, 1), 0.72, 0.3, HIDE2, 'head', flat=0.5, sides=6, rings=6); tg((0, -1.86, 2.5), (0, -0.7, -1), 0.3, 0.11, CLAW, 'head', rings=5); o.ball((0, -1.66, 2.26), (0.14, 0.2, 0.05), MOUTH, 'head', g=0)
    for s, x in SIDES:
        tg((0.22 * s, -1.4, 2.66), (0.35 * s, 0.7, 0.9), 0.36, 0.09, CLAW, 'head', rings=5); tg((0.24 * s, -1.6, 2.36), (0.75 * s, -0.25, -0.75), 0.75, 0.11, FINS, 'head', flat=0.3, rings=8, bend=V((0.4 * s, 0, 1)), bendk=0.35, profile=lambda t: 0.5 + 1.6 * t - 2.1 * t ** 2.6); tg((0.3 * s, -1.25, 2.4), (0.9 * s, 0.5, 0.2), 0.42, 0.13, HIDE2, 'head', flat=0.35)
        [tg((0.14 * s, -1.42 - 0.13 * i, 2.27), (0, -0.1, 1), 0.12, 0.035, BONE, 'jaw', rings=3) for i in range(3)]
        for k, p in L.items(): [tg((p[0] * 1.14 * s + 0.24 * q, p[1] * 1.05 - 0.42 + 0.1 * abs(q), 0.13), (0.25 * q, -1, -0.12), 0.28, 0.1, CLAW, f'toe{k}.{x}', rings=5) for q in (-1, 0, 1)]
    o.eyes(0.2, -1.58, 2.52, (0.05, 0.035, 0.04), d=(0.9, -0.4, 0.15))
    def paint(p):
        sc = p.hide(rgb(74, 38, 14), rgb(156, 92, 36), rgb(214, 158, 82), 3.0) * p.occ; row = np.abs(np.sin(p.z * 17)) * np.abs(np.sin((p.y + p.ax) * 9 + np.floor(p.z * 17 / math.pi) * 1.57)) * 2 - 0.9; sc = sc * (0.84 + 0.26 * ss(-0.5, 0.6, row)); br = p.hide(rgb(70, 34, 14), rgb(140, 80, 36), rgb(196, 134, 70), 4.0) * p.occ; pale = p.hide(rgb(110, 142, 132), rgb(188, 216, 202), rgb(240, 252, 244), 3.0) * p.occ; pale = pale * (0.88 + 0.14 * np.sin(p.z * 26 + p.ax * 9))
        nk = ss(-0.45, -0.7, p.y) * ss(0.55, 0.42, p.ax); body = mix(sc, br, nk); body = mix(body, pale, nk * ss(-0.1, 0.25, p.front - 0.2 * p.up) * ss(0.42, 0.3, p.ax) * ss(2.35, 2.2, p.z)); body = mix(body, pale, ss(0.85, 0.7, p.z) * ss(0.55, 0.4, p.ax))
        return p.layer(body, ((HIDE2, p.horn(rgb(120, 56, 18), rgb(206, 118, 46), rgb(244, 190, 100))), (WEB2, p.hide(rgb(60, 26, 16), rgb(122, 58, 34), rgb(172, 98, 60)) * p.occ), (SHELL, mix(p.metal(rgb(12, 24, 32), rgb(66, 98, 110)), rgb(150, 184, 188), ss(0.8, 1.0, p.g) * 0.6)), (BONE, mix(rgb(120, 78, 40), rgb(236, 226, 180), 0.5 + 0.5 * np.sin(p.z * 30 + p.x * 14)) * (0.6 + 0.4 * p.occ)), (CLAW, p.horn(rgb(30, 74, 76), rgb(104, 164, 160), rgb(214, 242, 232))), (FINS, mix(rgb(60, 110, 120), rgb(160, 214, 214), p.g)), (MOUTH, rgb(120, 40, 40) * one(p)), (EYE, rgb(80, 255, 236) * one(p))))
    o.paint(paint, glow=(EYE,), strength=0.7); crawler(o, [('legf', 1, 0), ('legb', -1, 0.1), ('toef', -0.5, 0.12), ('toeb', 0.5, 0.2)], ['tail_0'], jaw='jaw', idle=2, swing=20, bob=0.05, fall=0.5, lie=0, roll=22, rear=12, lunge=0.5, sway=2, tamp=8, spread=16)


FORMS = {'dragonturtle': dragonturtle}
if __name__ == '__main__': done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k)); FORMS[sys.argv[-1]](); N.finish = fin; [fin(*a, **k) for a, k in done]
