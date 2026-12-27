# What the townsfolk work with (Steve 2026-12-27: "Give people jobs"; src/engine/townLife.ts): the smith's anvil on its stump, the block wood's split on, a bench to
# sit on, a stool; and what's carried (upright here, gripped at the origin: src/ui/folkLife.ts): a broom, a smith's hammer, a wood axe and a basket.
#
#   python scripts/blender/lm_townlife.py <out dir>
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from human import *

OUT = (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])[0]
WOOD = P('#7a4e2a', '#9a6a3c', 0.7, 0.3, var='#64401f'); DARK = P('#5a3a20', '#76502e', 0.7, 0.3); CUT = P('#c09058', '#d8ac74', 0.85, 0.2, var='#a87a46'); BARK = P('#4e3823', '#6a4e32', 0.6, 0.4, var='#3e2c1a')
STEEL = P('#4c5058', '#7c828c', 0.65, 0.2, var='#3c4048'); BRIGHT = P('#8a909a', '#b8bec6', 0.8, 0.12); STRAW = P('#b08a3c', '#d8b45c', 0.6, 0.3, var='#94702c'); TWINE = P('#8a2f1e', '#a8442c', 0.8, 0.15); WICKER = P('#8a6230', '#b08848', 0.65, 0.35, var='#74501f'); LOAF = P('#a86a2a', '#d09448', 0.7, 0.25); APPLE = P('#a01c18', '#d03a2a', 0.8)


def anvil():
    k = Human('lm_tl_anvil', 3)
    k.cyl(0.33, 0.29, 0.44, n=11, paint=BARK, jitter=0.015); k.cyl(0.27, 0.27, 0.02, (0, 0, 0.43), n=11, paint=CUT)
    for z in (0.1, 0.32): k.cyl(0.335 - z * 0.06, 0.335 - z * 0.06, 0.045, (0, 0, z), n=11, paint=STEEL)
    k.box((0.4, 0.26, 0.09), (0, 0, 0.44), paint=STEEL, bevel=0.02, taper=0.85); k.box((0.2, 0.15, 0.13), (0, 0, 0.52), paint=STEEL, bevel=0.015); k.box((0.46, 0.2, 0.13), (0.03, 0, 0.64), paint=STEEL, bevel=0.018)
    k.cyl(0.09, 0.015, 0.27, (-0.18, 0, 0.715), rot=(0, -90, 0), n=8, paint=STEEL); k.box((0.44, 0.17, 0.012), (0.03, 0, 0.768), paint=BRIGHT)
    return k


def block():
    k = Human('lm_tl_block', 5); r = k.r
    k.cyl(0.36, 0.32, 0.42, n=12, paint=BARK, jitter=0.02); k.cyl(0.3, 0.3, 0.02, (0, 0, 0.415), n=12, paint=CUT)
    k.cyl(0.11, 0.105, 0.3, (0, 0, 0.43), n=9, paint=BARK, jitter=0.008); k.cyl(0.095, 0.095, 0.012, (0, 0, 0.726), n=9, paint=CUT)
    for i in range(9):  # (split halves, thrown to either side)
        s = -1 if i % 2 else 1; x = s * r.uniform(0.55, 0.95); y = r.uniform(-0.35, 0.3); a = r.uniform(-50, 50)
        k.box((0.14, 0.34, 0.1), (x, y, 0.0 if i < 6 else 0.09), rot=(r.uniform(-4, 4), r.uniform(-14, 14), a), paint=CUT if i % 3 else BARK, bevel=0.03, jitter=0.01)
    return k


def bench():
    k = Human('lm_tl_bench', 7)
    for y in (-0.115, 0.115): k.box((1.7, 0.21, 0.07), (0, y, 0.39), rot=(0, 0, 0.6 if y > 0 else -0.4), paint=WOOD, bevel=0.015)
    for x in (-0.62, 0.62):
        k.box((0.1, 0.38, 0.39), (x, 0, 0), paint=DARK, bevel=0.015, taper=0.92)
    k.box((1.2, 0.06, 0.09), (0, 0, 0.16), paint=DARK, bevel=0.012)
    return k


def stool():
    k = Human('lm_tl_stool', 9)
    k.cyl(0.23, 0.24, 0.07, (0, 0, 0.39), n=12, paint=WOOD, jitter=0.006)
    for i in range(3):
        a = i / 3 * math.tau + 0.4; k.tube([(math.cos(a) * 0.12, math.sin(a) * 0.12, 0.4), (math.cos(a) * 0.23, math.sin(a) * 0.23, 0)], 0.032, DARK, n=6)
    return k


def broom():
    k = Human('lm_tl_broom', 11); r = k.r
    k.cyl(0.022, 0.022, 1.18, (0, 0, -0.72), n=7, paint=WOOD); k.cyl(0.07, 0.045, 0.1, (0, 0, -0.78), n=8, paint=TWINE)
    k.cyl(0.13, 0.065, 0.34, (0, 0, -1.1), n=9, paint=STRAW, jitter=0.012)
    for i in range(14): a = i / 14 * math.tau; k.tube([(math.cos(a) * 0.055, math.sin(a) * 0.055, -0.78), (math.cos(a) * r.uniform(0.12, 0.17), math.sin(a) * r.uniform(0.12, 0.17), r.uniform(-1.16, -1.1))], 0.016, STRAW, n=4)
    return k


def hammer():
    k = Human('lm_tl_hammer', 13)
    k.cyl(0.022, 0.02, 0.5, (0, 0, -0.1), n=7, paint=WOOD); k.box((0.2, 0.095, 0.095), (0, 0, 0.36), paint=STEEL, bevel=0.015); k.box((0.035, 0.105, 0.105), (0.1, 0, 0.355), paint=BRIGHT, bevel=0.012)
    return k


def axe():
    k = Human('lm_tl_axe', 15)
    k.cyl(0.024, 0.021, 0.74, (0, 0, -0.14), n=7, paint=WOOD); k.box((0.1, 0.06, 0.11), (0, 0, 0.47), paint=STEEL, bevel=0.01)
    k.box((0.13, 0.036, 0.15), (0.095, 0, 0.45), paint=STEEL, bevel=0.01); k.box((0.04, 0.018, 0.21), (0.17, 0, 0.42), paint=BRIGHT, bevel=0.006)
    return k


def basket():
    k = Human('lm_tl_basket', 19)
    k.cyl(0.14, 0.2, 0.2, (0, 0, -0.42), n=11, paint=WICKER)
    for z, q in ((-0.4, 0.152), (-0.32, 0.178), (-0.235, 0.21)): k.tube([(math.cos(i / 11 * math.tau) * q, math.sin(i / 11 * math.tau) * q, z) for i in range(12)], 0.016, WOOD, n=4)
    k.tube([(math.cos(a) * 0.2, 0, -0.23 + math.sin(a) * 0.23) for a in [i / 8 * math.pi for i in range(9)]], 0.017, WOOD, n=5)
    k.ball(0.09, (0.06, 0.04, -0.21), scale=(1.4, 0.8, 0.7), rot=(0, 0, 30), paint=LOAF); [k.ball(0.055, p, paint=APPLE) for p in ((-0.08, 0.06, -0.21), (-0.05, -0.08, -0.21), (0.05, -0.09, -0.21))]
    return k


for make in (anvil, block, bench, stool, broom, hammer, axe, basket): make().export(OUT)
