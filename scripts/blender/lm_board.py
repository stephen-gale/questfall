# The quest board by each settlement's landing (Steve, 2026-12-26: the old one, drawn from bare boxes, looked "stuck in the ground
# with no shadow or texture"): two stout posts wedged in heaped stones, a framed panel of planks under a shingled gable, and notices nailed to it.
# Set down by `boardSpot` in src/engine/town.ts; the gold ! over it is main.ts's.
#
#   python scripts/blender/lm_board.py <out dir>
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from human import *

OUT = (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])[0]
POST = P('#4e341f', '#6a492c', 0.7, 0.35, var='#40291a'); RAIL = P('#5c3e25', '#75512f', 0.75, 0.3, var='#4c321d')
BOARDS = [P(a, None, 0.8, 0.35, var=b) for a, b in (('#7c5a38', '#66482c'), ('#6d4e30', '#7c5a38'), ('#87643f', '#6d4e30'))]
TILES = [P(a, None, 0.8, 0.35, var=b) for a, b in (('#5e4630', '#4a3726'), ('#523c28', '#66503a'), ('#6a5038', '#523c28'))]
PAGE = [P(a, None, 0.95, 0.12, var=b) for a, b in (('#cdbb8a', '#b8a474'), ('#d8c89c', '#c4b080'), ('#bfa878', '#cdbb8a'))]
STONES = [P(a, None, 0.7, 0.3, var=b) for a, b in (('#7c776e', '#68645e'), ('#6c6862', '#807a70'))]; INK = P('#5a4630', None, 0.95, 0.1); WAX = P('#9a2018', '#c03428', 0.9)


def notice(k, x, z, w, h, turn, page, seal=False):
    """A sheet nailed up by its top edge, its foot curling off the boards, lines of writing on it."""
    m = k.mark(); y = -0.02
    k.mesh([(-w / 2, y, h / 2), (w / 2, y, h / 2), (w / 2, y - 0.012, -h * 0.22), (-w / 2, y - 0.012, -h * 0.22), (w / 2, y - 0.075, -h / 2), (-w / 2, y - 0.055, -h / 2),
            (-w / 2, 0.01, h / 2), (w / 2, 0.01, h / 2), (w / 2, 0.01, -h * 0.22), (-w / 2, 0.01, -h * 0.22), (w / 2, y - 0.055, -h / 2), (-w / 2, y - 0.035, -h / 2)],
           [(0, 3, 2, 1), (3, 5, 4, 2), (6, 7, 8, 9), (9, 8, 10, 11), (0, 1, 7, 6), (5, 11, 10, 4), (0, 6, 9, 3), (3, 9, 11, 5), (1, 2, 8, 7), (2, 4, 10, 8)], page)
    for i in range(3): k.box((w * (0.7 if i else 0.45), 0.012, 0.035), (0 if i else -w * 0.06, y - 0.01, h * (0.24 - i * 0.17)), paint=INK)
    k.ball(0.028, (0, y - 0.015, h * 0.42), paint=IRON, sub=1)
    if seal: k.cyl(0.055, 0.05, 0.03, (w * 0.24, y - 0.045, -h * 0.3), rot=(90, 0, 0), n=8, paint=WAX)
    k.group(m, (x, -0.075, z), (0, turn, 0))


def board():
    k = Human('t_quest_board', 41); r = k.r
    for sx in (-1, 1):
        k.box((0.24, 0.24, 2.75), (sx * 1.08, 0, 0), paint=POST, bevel=0.03, jitter=0.02); k.box((0.3, 0.3, 0.1), (sx * 1.08, 0, 2.3), paint=IRON)
        for i in range(7):  # (heaped stones about its foot)
            a = i / 7 * math.tau + sx * 0.3; q = r.uniform(0.13, 0.19); k.ball(q, (sx * 1.08 + math.cos(a) * 0.25, math.sin(a) * 0.25, 0.06), scale=(1.1, 1, 0.8), rot=(0, 0, r.uniform(0, 90)), paint=STONES[i % 2], sub=1, jitter=0.05)
        k.tube([(sx * 1.08, 0.05, 1.0), (sx * 1.08, 0.62, 0.02)], [0.06, 0.07], POST, n=6)  # (a prop behind)
        k.tube([(sx * 1.05, -0.02, 2.05), (sx * 0.72, -0.02, 2.42)], [0.055, 0.055], POST, n=5)
    for i in range(5): k.box((1.98, 0.08, 0.262), (0, 0.0, 0.86 + i * 0.27), rot=(0, r.uniform(-0.5, 0.5), 0), paint=BOARDS[(i * 2) % 3], bevel=0.015)
    for z in (0.76, 2.2): k.box((2.14, 0.17, 0.13), (0, -0.01, z), paint=RAIL, bevel=0.02)
    for x, z, w, h, t, p, s in ((-0.62, 1.68, 0.52, 0.66, 4, 0, True), (0.03, 1.55, 0.5, 0.74, -3, 1, False), (0.66, 1.72, 0.48, 0.56, 5, 2, False), (-0.55, 1.08, 0.4, 0.34, -7, 1, False), (0.62, 1.12, 0.46, 0.42, -4, 0, True)): notice(k, x, z, w, h, t, PAGE[p], s)
    # The roof: a beam, a triangle of boards at each end, and three courses of shingles down either slope (front and back), so its face shows from above.
    k.box((2.9, 0.16, 0.16), (0, 0, 3.02), paint=POST, bevel=0.02)
    for sx in (-1, 1): k.mesh([(sx * 1.08 + d, y, z) for d in (-0.05, 0.05) for y, z in ((-0.3, 2.78), (0.5, 2.62), (0, 3.06))], [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], RAIL)
    for sy in (-1, 1):
        for row in range(2 if sy < 0 else 3):  # (short in front, so the notices show from above)
            n = 8 if row % 2 else 7; L = 2.8 / n
            for i in range(n):
                t = 0.13 + row * 0.215; y, z = sy * t, 3.13 - t * 0.86 + (2 - row) * 0.018
                k.box((L * 0.95, 0.31, 0.055), (-1.4 + (i + 0.5) * L, y, z + r.uniform(-0.01, 0.012)), rot=(sy * -39, 0, r.uniform(-2, 2)), paint=TILES[(i * 2 + row + (sy > 0)) % 3], bevel=0.012)
    k.box((2.9, 0.2, 0.09), (0, 0, 3.12), paint=POST, bevel=0.025)
    return k


if __name__ == '__main__': board().export(OUT)
