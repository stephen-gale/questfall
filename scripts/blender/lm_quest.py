# Small things the game sets down or throws by itself, which were bare boxes, balls and cones made in the code (2026-12-26, found after Steve's quest board): the
# proclamation on its post and the pegged earth a snare goes in (src/ui/questThings.ts), the Paladin's Hammer of Justice, and a thrown rock and spear (view.ts makeShot;
# those three stand upright here, the way they fly being up).
#
#   python scripts/blender/lm_quest.py <out dir>
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from human import *
from lm_board import notice, POST, RAIL, BOARDS, STONES, PAGE

OUT = (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])[0]
SOIL = [P(a, None, 0.7, 0.4, var=b) for a, b in (('#5c4228', '#4a341f'), ('#6e5234', '#5c4228'), ('#4a341f', '#64492d'))]
HOLY = P('#b8780f', '#d89a24', 0.7, 0.15, var='#a0660c'); HOLY_D = P('#7a4a0c', '#a06a18', 0.75, 0.15); GRIP = P('#7a4a22', '#96602e', 0.75, 0.2)
CRAG = [P(a, None, 0.6, 0.35, var=b) for a, b in (('#8a7a66', '#6e6152'), ('#75685a', '#94846e'))]; VEIN = P('#a8997e', None, 0.8, 0.2)
SHAFT = P('#8a2f1e', '#a8442c', 0.75, 0.25, var='#74261a'); LEAFGOLD = P('#b07a18', '#d09a30', 0.75, 0.12); BIND = P('#5a7a2c', '#7c9c40', 0.75, 0.2)


def poster():
    k = Human('lm_q_poster', 7); r = k.r
    k.box((0.2, 0.2, 2.05), (0, 0.04, 0), rot=(0, 1.5, 0), paint=POST, bevel=0.03, jitter=0.015); k.cyl(0.15, 0.0, 0.16, (0.05, 0.04, 2.04), n=4, rot=(0, 0, 45), paint=RAIL)
    for i in range(7):
        a = i / 7 * math.tau; k.ball(r.uniform(0.1, 0.15), (math.cos(a) * 0.21, 0.04 + math.sin(a) * 0.21, 0.05), scale=(1.1, 1, 0.8), rot=(0, 0, r.uniform(0, 90)), paint=STONES[i % 2], sub=1, jitter=0.04)
    for i in range(3): k.box((0.92, 0.06, 0.29), (0.02, -0.08, 1.02 + i * 0.3), rot=(0, r.uniform(-1.5, 1.5), 0), paint=BOARDS[i], bevel=0.015)
    for z in (1.0, 1.86): k.box((1.0, 0.09, 0.08), (0.02, -0.08, z), paint=RAIL, bevel=0.015)
    m = k.mark(); notice(k, 0.02, 1.48, 0.62, 0.74, -3, PAGE[1], True); k.group(m, (0, -0.045, 0))
    return k


def spot():
    k = Human('lm_q_spot', 9); r = k.r
    k.cyl(0.62, 0.5, 0.07, (0, 0, 0), n=16, paint=SOIL[0], jitter=0.03)
    for i in range(26):  # (turned clods, heaped at the rim)
        a = r.uniform(0, math.tau); d = r.uniform(0.38, 0.66) if i < 18 else r.uniform(0.1, 0.35); q = r.uniform(0.05, 0.11)
        k.ball(q, (math.cos(a) * d, math.sin(a) * d, 0.06), scale=(1.2, 1, 0.75), rot=(0, 0, r.uniform(0, 180)), paint=SOIL[i % 3], sub=1, jitter=0.025)
    m = k.mark(); k.cyl(0.03, 0.055, 0.62, (0, 0, 0), n=7, paint=POST); k.cyl(0.075, 0.07, 0.07, (0, 0, 0.6), n=7, paint=LOGEND)
    k.tube([(0.07 * math.cos(t), 0.07 * math.sin(t), 0.44 + t * 0.006) for t in [i * math.tau / 8 for i in range(17)]], [0.016] * 17, BOARDS[2], n=5)
    k.group(m, (0, 0, 0.02), (6, -9, 0)); k.tube([(0.02, -0.06, 0.46), (0.2, -0.2, 0.2), (0.36, -0.3, 0.09), (0.52, -0.22, 0.1)], [0.016] * 4, BOARDS[2], n=5)
    return k


def hammer():
    k = Human('lm_q_hammer', 11)
    k.cyl(0.045, 0.045, 0.86, (0, 0, -0.5), n=8, paint=GRIP); k.cyl(0.075, 0.05, 0.09, (0, 0, -0.56), n=8, paint=HOLY_D)
    for z in (-0.38, -0.24, -0.1): k.cyl(0.056, 0.056, 0.035, (0, 0, z), n=8, paint=HOLY_D)
    k.box((0.36, 0.25, 0.25), (0, 0, 0.2), paint=HOLY, bevel=0.03)
    for s in (-1, 1):
        k.box((0.13, 0.35, 0.35), (s * 0.23, 0, 0.15), paint=HOLY, bevel=0.045); k.box((0.045, 0.26, 0.26), (s * 0.31, 0, 0.195), paint=HOLY_D, bevel=0.02)
        k.box((0.18, 0.02, 0.045), (0, s * 0.13, 0.3), paint=HOLY_D); k.box((0.045, 0.02, 0.18), (0, s * 0.13, 0.235), paint=HOLY_D)  # (a cross on either face)
    k.cyl(0.07, 0.0, 0.13, (0, 0, 0.44), n=8, paint=HOLY_D)
    return k


def rock():
    k = Human('lm_q_rock', 5); r = k.r
    k.ball(0.27, (0, 0, 0), scale=(1.1, 0.95, 0.9), paint=CRAG[0], sub=2, jitter=0.035)
    for i in range(7):  # (broken faces standing proud of it)
        a = i * 2.4; z = -0.16 + i * 0.055; k.box((0.2, 0.17, 0.13), (math.cos(a) * 0.17, math.sin(a) * 0.15, z - 0.06), rot=(r.uniform(-35, 35), r.uniform(-35, 35), math.degrees(a)), paint=CRAG[i % 2], bevel=0.03, jitter=0.02)
    k.box((0.36, 0.05, 0.05), (0, -0.2, 0.06), rot=(0, 24, 8), paint=VEIN, bevel=0.015)
    return k


def spear():
    k = Human('lm_q_spear', 6)
    k.cyl(0.032, 0.036, 1.62, (0, 0, -0.85), n=8, paint=SHAFT); k.cyl(0.0, 0.045, 0.14, (0, 0, -0.98), n=8, paint=LEAFGOLD)
    for z in (-0.3, -0.22, 0.6, 0.67): k.cyl(0.048, 0.048, 0.045, (0, 0, z), n=8, paint=BIND)
    def leaf(out, thick, z0, turn):  # (a blade of two sloping faces either side of its rib)
        m = k.mark(); n = len(out); pts = [(x, 0, z) for x, z in out]; rib = [(0, s * thick, z) for s in (-1, 1) for _, z in out]
        k.mesh(pts + [(-x, 0, z) for x, z in out] + rib, [(i, i + 1, 2 * n + b * n + i + 1, 2 * n + b * n + i) for b in (0, 1) for i in range(n - 1)] + [(n + i, n + i + 1, 2 * n + b * n + i + 1, 2 * n + b * n + i) for b in (0, 1) for i in range(n - 1)], LEAFGOLD)
        k.group(m, (0, 0, z0), turn)
    leaf([(0.03, 0), (0.12, 0.13), (0.115, 0.24), (0.06, 0.42), (0.004, 0.56)], 0.028, 0.74, (0, 0, 0))
    for s in (-1, 1): leaf([(0.012, 0), (0.045, 0.07), (0.03, 0.15), (0.003, 0.23)], 0.014, 0.74, (0, s * 42, 0))
    return k


if __name__ == '__main__':
    for make in (poster, spot, hammer, rock, spear): make().export(OUT)
