# The rare elites of the sea with a body of their own, on shorefolk.py's rigs and clips.
#
#   oleary     Ol' Eary, the terror of Booty Bay: a great white grown old and huge. A blunt cone of a snout with a brow over a small dark eye, the mouth
#              slung beneath it in ragged white lips, five deep gills, a torn dorsal fin, old scars, and a harpoon broken off in his back.
#
#   python scripts/blender/rarefish.py <unused> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Picture: warcraft.wiki.gg, Ol' Eary.jpg.)
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outfliers as F, shorefolk as W, northkit as N, elemkit as K
from outfliers import (Own, SIDES, X_, Y_, Z_, V, SKIN, EYE, HORN, WING, TOOTH, MOUTH, SHELL, FUR, SPIKE, curve, line, mix, one, rgb, ss)
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f


def on(o, s, y, z):
    """Where his skin is on that side, at that height."""
    return K.hit(o.bt, V((2 * s, y, z)), V((-s, 0, 0)))[0]


@form
def oleary():
    T = [(0, 0.55, 1.0), (0, 1.05, 1.03), (0, 1.55, 1.06), (0, 2.0, 1.08)]
    B = [('hips', (0, 0.2, 0.98), (0, -0.4, 0.98), 'root'), ('head', (0, -0.62, 1.0), (0, -1.5, 1.04), 'hips'), ('jaw', (0, -0.72, 0.8), (0, -1.2, 0.72), 'head'), ('tail_0', T[0], T[1], 'hips'), ('tail_1', T[1], T[2], 'tail_0'), ('tail_2', T[2], T[3], 'tail_1'), ('fin.*', (0.36, -0.3, 0.72), (1.0, 0.12, 0.36), 'hips')]
    def flesh(bl, tb):
        tb((0, -0.62, 1.0), (0, -0.1, 0.96), 0.45, 0.55, 7, sx=0.92); tb((0, -0.1, 0.96), T[0], 0.55, 0.42, 7, sx=0.9); tb(T[0], T[1], 0.42, 0.24, 7, sx=0.88); tb(T[1], T[2], 0.24, 0.13, 7, sx=0.95); tb(T[2], (0, 1.68, 1.08), 0.13, 0.11, 3)
        bl((0, 0.02, 1.32), 0.3, 0.8, 1.7, 0.6)      # (the hump his fin stands on)
        tb((0, -0.62, 1.12), (0, -1.2, 1.16), 0.4, 0.26, 8, sx=1.12); tb((0, -1.2, 1.16), (0, -1.74, 1.1), 0.25, 0.14, 7, sx=1.15)      # (a blunt cone)
        tb((0, -0.56, 0.68), (0, -0.98, 0.62), 0.32, 0.2, 7, sx=1.2); bl((0, -1.1, 0.62), 0.19, 1.25, 0.95, 0.6)
        for y, w in ((-1.34, 1.0), (-1.12, 1.15), (-0.92, 1.1)): bl((0, y, 0.86), 0.4, w, 0.75, 0.36, neg=True)
        for s, _ in SIDES: tb((0.3 * s, -0.9, 1.27), (0.27 * s, -1.24, 1.2), 0.1, 0.075, 5); tb((0.31 * s, -0.74, 0.92), (0.36 * s, -0.56, 0.9), 0.12, 0.12, 3)      # (the brow; the corner of the jaw)
    o = Own('oleary', B, flesh, ratio=0.15, voxel=0.024, bias={'jaw': 1.4}); tg = o.tg
    W.teeth(o, 9, 0.3, -0.82, -1.3, 1.0, 0.72, 0.15, 0.036)
    for s, x in SIDES:      # (a second row behind, all ways)
        for k in range(6): a = (k + 0.3) / 6 * math.pi / 2; tg((0.2 * math.cos(a) * s, -0.8 - 0.38 * math.sin(a), 1.0), (0.2 * s * (-1) ** k, 0.25, -1), 0.09, 0.024, TOOTH, 'head', rings=3, sides=5)
    o.ball((0, -0.94, 0.86), (0.3, 0.32, 0.13), MOUTH, 'head', g=0.4)
    fin = lambda nm, a, b, bones, th=0.045, up=(1, 0, 0), sc=0.0: o.sheet(line(*a), line(*b), 11, 6, WING, bones, th=th, up=up, scallop=sc, ribs=4, name=nm)
    fin('dorsal', [(0, -0.42, 1.4), (0, -0.02, 1.86), (0, 0.42, 2.14)], [(0, 0.54, 1.34), (0, 0.42, 1.68), (0, 0.66, 2.08)], ['hips'], 0.045, sc=0.16)
    fin('second', [(0, 1.0, 1.2), (0, 1.1, 1.34), (0, 1.24, 1.42)], [(0, 1.24, 1.18), (0, 1.2, 1.26), (0, 1.27, 1.41)], ['tail_0'], 0.024); fin('vent', [(0, 0.94, 0.8), (0, 1.04, 0.64), (0, 1.2, 0.54)], [(0, 1.2, 0.86), (0, 1.17, 0.72), (0, 1.23, 0.55)], ['tail_0'], 0.024)
    fin('upper', [(0, 1.5, 1.14), (0, 1.82, 1.54), (0, 2.34, 2.06)], [(0, 1.94, 1.08), (0, 2.16, 1.42), (0, 2.42, 2.02)], ['tail_2'], 0.034, sc=0.1); fin('lower', [(0, 1.52, 1.04), (0, 1.7, 0.74), (0, 2.04, 0.36)], [(0, 1.92, 1.1), (0, 2.02, 0.8), (0, 2.12, 0.38)], ['tail_2'], 0.03)
    for s, x in SIDES:
        fin('pec' + x, [(0.38 * s, -0.46, 0.74), (0.78 * s, -0.16, 0.5), (1.3 * s, 0.5, 0.2)], [(0.38 * s, 0.12, 0.7), (0.74 * s, 0.3, 0.5), (1.3 * s, 0.56, 0.2)], [f'fin.{x}'], 0.045, (0, 0, 1), sc=0.08); fin('pelvic' + x, [(0.22 * s, 0.66, 0.74), (0.36 * s, 0.84, 0.6), (0.46 * s, 1.04, 0.5)], [(0.2 * s, 0.96, 0.8), (0.32 * s, 1.03, 0.64), (0.46 * s, 1.09, 0.5)], ['tail_0'], 0.022, (0, 0, 1))
        tg((0.12 * s, -1.6, 1.12), (0.4 * s, 0.7, 0.2), 0.08, 0.024, MOUTH, 'head', rings=3)
        for k in range(5):      # (the gills: each a dark cut lying on his side)
            y = -0.56 + 0.1 * k; o.path([on(o, s, y + 0.05 * math.sin(t * 2.4), 1.2 - 0.42 * t) for t in np.linspace(0, 1, 7)], [0.006, 0.02, 0.026, 0.028, 0.026, 0.02, 0.006], MOUTH, 'hips', sides=5)
        # scars raked across his flank and snout
        for b, y0, z0, y1, z1 in (('head', -0.98, 1.3, -0.84, 1.1), ('head', -0.9, 1.32, -0.76, 1.13), ('hips', 0.06, 1.24, 0.36, 1.06), ('hips', 0.16, 1.28, 0.44, 1.12), ('tail_0', 0.68, 1.14, 0.9, 1.0)):
            o.path([on(o, s, y0 + (y1 - y0) * t, z0 + (z1 - z0) * t) for t in np.linspace(0, 1, 5)], [0.003, 0.008, 0.01, 0.008, 0.003], SPIKE, b, sides=4)
    for s, _ in SIDES: o.path([on(o, s, y, z) for y, z in ((-1.32, 1.12), (-1.2, 1.2), (-1.06, 1.26), (-0.9, 1.3))], [0.012, 0.034, 0.038, 0.012], SKIN, 'head', sides=6)      # (a scowl over each eye)
    o.eyes(0.29, -1.14, 1.12, (0.034, 0.05, 0.04))
    # the harpoon: a stout haft leaning back out of him, an iron collar with an eye for its rope, split where it broke
    a, d = V((0.3, -0.2, 1.32)), V((0.5, 0.78, 0.46)).normalized(); P = lambda t: a + d * t
    o.path([P(-0.12), P(0.2), P(0.6), P(0.98)], [0.036, 0.038, 0.042, 0.05], HORN, 'hips', sides=8)
    o.path([P(-0.1), P(0.1)], [0.075, 0.05], SHELL, 'hips', sides=8); o.path([P(0.7), P(0.78), P(0.86)], [0.066, 0.07, 0.066], SHELL, 'hips', sides=8)
    n0 = d.cross(V((0, 0, 1))).normalized(); n1 = d.cross(n0)
    for k in range(9): q = 2 * math.pi * k / 9; r = n0 * math.cos(q) + n1 * math.sin(q); tg(P(0.92) + r * 0.03, d + r * (0.16 + 0.16 * (k % 3) / 2), 0.3 + 0.2 * ((k * 5) % 4) / 3, 0.032, HORN, 'hips', rings=4, sides=4)
    o.path(curve([P(0.78) + n0 * 0.06, P(0.64) + n0 * 0.16 + V((0, 0.05, -0.12)), P(0.54) + n0 * 0.14 + V((0, 0.2, -0.36)), P(0.5) + n0 * 0.1 + V((0, 0.42, -0.5))], 9), [0.018] * 9, FUR, 'hips', sides=5)
    top, low = ((46, 66, 98), (108, 138, 176)), ((150, 166, 188), (226, 232, 238))
    def paint(p):
        q, fine = p.noise(2.4), p.noise(9.0); back = mix(rgb(*top[0]), rgb(*top[1]), ss(0.15, 0.85, q) * 0.55 + 0.3 * ss(1.05, 1.5, p.z) + 0.15 * fine); belly = mix(rgb(*low[0]), rgb(*low[1]), 0.6 * ss(0.2, 0.8, q) + 0.4 * ss(0.8, 0.5, p.z))
        edge = 0.78 + 0.05 * np.sin(p.y * 7) + 0.09 * (q - 0.5) + 0.05 * np.sin(p.y * 31) * fine + 0.2 * ss(-0.72, -1.0, p.y) - 0.07 * ss(0.22, 0.1, np.abs(p.y + 1.12))
        sk = mix(belly, back, ss(edge - 0.07, edge + 0.09, p.z))
        # ragged pale lips, wrinkles over the snout and before the gills, old nicks
        lip = ss(0.17, 0.05, np.abs(p.z - 0.95 - 0.02 * np.sin(p.y * 40))) * ss(-0.66, -0.84, p.y); sk = mix(sk, rgb(212, 216, 222), lip * 0.75); sk = mix(sk, rgb(120, 40, 50), ss(0.08, 0.05, np.abs(p.z - 0.84)) * ss(-0.72, -0.8, p.y) * ss(0.36, 0.3, np.abs(p.x)) * 0.9)
        wr = ss(0.45, 0.6, q) * ss(0.7, 1.0, np.sin(p.y * 60 + 22 * p.z)) * ss(1.0, 1.12, p.z) * ss(-0.5, -0.66, p.y) * ss(-1.6, -1.3, p.y); sk = sk * (1 - 0.26 * wr)
        nick = ss(0.88, 0.97, np.sin(p.y * 23 - p.z * 17 + 7 * q)) * ss(0.62, 0.8, fine) * ss(-0.1, 0.1, p.y); sk = mix(sk, rgb(150, 170, 196), nick * 0.6)
        sk = sk * (0.42 + 0.58 * p.occ)
        f = mix(rgb(*top[0]), rgb(*top[1]), 0.6 * (1 - p.g) + 0.3 * q) * (0.94 + 0.06 * np.sin(p.y * 44 + p.z * 20)) * (0.55 + 0.45 * p.occ); f = mix(f, rgb(*low[0]) * 0.95, ss(-0.3, -0.7, p.up) * ss(0.78, 0.6, p.z) * 0.85)
        wood = mix(rgb(74, 46, 22), rgb(168, 118, 58), 0.45 * p.g + 0.55 * fine) * (0.6 + 0.4 * p.occ)
        return p.layer(sk, ((WING, f), (TOOTH, p.horn(rgb(206, 192, 160), rgb(248, 242, 226), rgb(255, 252, 242))), (MOUTH, mix(rgb(16, 18, 30), rgb(110, 26, 34), ss(-0.66, -0.76, p.y))), (HORN, wood), (SHELL, mix(rgb(70, 70, 78), rgb(150, 150, 158), fine)), (FUR, mix(rgb(120, 96, 58), rgb(186, 156, 104), 0.5 + 0.5 * np.sin(p.y * 160))), (SPIKE, rgb(170, 184, 204) * one(p)), (EYE, rgb(12, 14, 20) * one(p) + rgb(190, 196, 210) * ss(0.7, 0.95, p.up))))
    o.paint(paint, strength=0.25); W.swims(o, ['tail_0', 'tail_1', 'tail_2'], ['fin'], sway=9, fall=0.55)


if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    F.OUT = os.path.abspath(args[1])
    # (the clips are keyed before the export: finish() writes the file, so it waits for them)
    done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k))
    FORMS[args[2]](); [fin(*a, **k) for a, k in done]
