# The Stormstone Circle, where the Shaman learns their talents in the city (Steve, 2026-12-23: totems are Shaman lore, the
# Tree Shrine the Druid's; then "make it smaller", no grander than the other classes' halls): four small carved stone totems in an arc round a
# fire, three rough standing stones behind them, one for each element (earth, fire, water, air), each with a gryphon's beaked face: dwarves' work, not the Horde's.
#
#   python scripts/blender/totem_circle.py <out dir>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from propkit import Kit, Paint

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = ARGS[0]
STONE = Paint('#6c7078', top='#a4a8ac', dark=0.5, blotch=0.3, var='#5e6a62', freq=0.8)
CARVED = Paint('#8c8478', top='#c0b6a2', dark=0.5, blotch=0.22, freq=1.0)
CARVED_D = Paint('#5c564e', top='#8a8274', dark=0.5, blotch=0.25, refine=False)
FLAG = Paint('#7c7a74', top='#9c9a90', dark=0.6, blotch=0.35, var='#6a7260', freq=0.9, refine=False)
SOIL = Paint('#5a4a34', top='#75624a', dark=0.6, blotch=0.35, smooth=True, refine=False)
GOLD = Paint('#a87824', top='#e8bc50', dark=0.6, blotch=0.15, refine=False)
LOG = Paint('#3e2c1e', top='#5e4530', dark=0.55, blotch=0.3, refine=False)
FLAME = Paint('#f0560c', top='#ffb02a', dark=1.0, glow=('#ff5a0a', 0.55), smooth=True, refine=False)
STORM = Paint('#3aa0f0', dark=1.0, glow=('#1a80f0', 0.6), refine=False)
EARTH = Paint('#4aa82e', top='#7ed050', dark=0.8, glow=('#3a8a1a', 0.3), refine=False)
WATER = Paint('#2470d0', top='#5ab4f0', dark=0.8, glow=('#1a60d0', 0.35), smooth=True, refine=False)
AIR = Paint('#a8bcd0', top='#dde8f2', dark=0.7, blotch=0.1, glow=('#6a90c0', 0.12), refine=False)

k = Kit('lm_totem_circle', seed=2312)
R = k.r

# The ground: worn soil, flagstones round the fire and out to the street (-Y, the game's front).
k.ball(2.5, (0, 0, 0), scale=(1, 1, 0.045), paint=SOIL, sub=3)
for deg, d in ((-90, 1.15), (-62, 1.75), (-118, 1.7), (-90, 2.05), (-20, 1.3), (200, 1.3)):
    a = math.radians(deg)
    k.box((0.72, 0.5, 0.1), (math.cos(a) * d, math.sin(a) * d, 0.07), rot=(0, 0, R.uniform(-14, 14)), paint=FLAG, bevel=0.03, jitter=0.03)

# The standing stones, tallest at the back, the middle one with a forked storm rune on its inner face.
for deg, h in ((142, 1.5), (90, 2.3), (38, 1.4)):
    a = math.radians(deg); s = k.mark()
    k.box((0.8, 0.5, h), (0, 0, -0.1), rot=(R.uniform(-3, 3), R.uniform(-3, 3), 0), paint=STONE, taper=0.68, bevel=0.09, jitter=0.05)
    z, y = h * 0.6, -0.25
    if deg == 90:
        for p in ([(0.12, y, z + 0.5), (-0.1, y - 0.01, z + 0.12), (0.1, y - 0.01, z + 0.06), (-0.12, y - 0.03, z - 0.42)], [(0.1, y - 0.01, z + 0.06), (0.22, y - 0.02, z - 0.2)]):
            k.tube(p, 0.035, STORM, n=4)
    k.group(s, (math.cos(a) * 2.1, math.sin(a) * 2.1, 0), (0, 0, deg - 90))

def face(z, w, glow):
    """A gryphon's face on a block's front: heavy brow, lit eyes, a hooked gold beak, ear tufts at the sides."""
    y = -w / 2
    for sx in (-1, 1):
        k.box((w * 0.46, 0.14, 0.12), (sx * w * 0.24, y - 0.03, z + 0.42), rot=(0, sx * -16, 0), paint=CARVED_D)
        k.ball(0.075, (sx * w * 0.25, y - 0.02, z + 0.34), scale=(1.2, 0.6, 0.8), paint=glow)
        k.cyl(0.13, 0.0, 0.42, (sx * w * 0.5, 0, z + 0.45), rot=(0, sx * 38, 0), n=4, paint=CARVED_D)
    k.tube([(0, y + 0.05, z + 0.38), (0, y - 0.24, z + 0.3), (0, y - 0.29, z + 0.08)], [0.15, 0.12, 0.02], GOLD, n=5)

def totem(deg, d, glow, top, h=0.0):
    a = math.radians(deg); s = k.mark()
    k.box((1.02, 1.02, 0.3), (0, 0, 0), paint=CARVED_D, bevel=0.05, jitter=0.01)
    k.box((0.78, 0.78, 0.72 + h), (0, 0, 0.3), paint=CARVED, taper=0.92, bevel=0.05)
    z = 0.42 + h / 2  # (the element's knot: a lit diamond, dwarf-carved)
    k.tube([(0, -0.41, z), (-0.2, -0.41, z + 0.24), (0, -0.41, z + 0.48), (0.2, -0.41, z + 0.24), (0, -0.41, z)], 0.032, glow, n=4)
    k.box((0.88, 0.88, 0.14), (0, 0, 1.02 + h), paint=CARVED_D, bevel=0.03)
    k.box((0.86, 0.8, 0.74), (0, 0, 1.16 + h), paint=CARVED, taper=0.94, bevel=0.06)
    face(1.2 + h, 0.8, glow)
    k.box((0.98, 0.94, 0.16), (0, 0, 1.9 + h), paint=CARVED_D, bevel=0.04)
    top(2.06 + h)
    k.group(s, (math.cos(a) * d, math.sin(a) * d, 0.05), (0, 0, (deg - 90) * 0.55), 0.7)

def earth(z):
    k.rock(0.4, (0, 0, z + 0.1), paint=STONE)
    for x, y, h, tx, ty in ((0, 0, 0.95, 0, 0), (-0.22, -0.1, 0.6, -20, 8), (0.24, -0.05, 0.66, 22, 6), (0.03, -0.26, 0.45, 0, 24)):
        k.cyl(0.15, 0.17, h * 0.65, (x, y, z), rot=(ty, tx, 0), n=5, paint=EARTH)
        r = [math.radians(v) for v in (ty, tx)]
        k.cyl(0.17, 0, h * 0.35, (x + math.sin(r[1]) * h * 0.64, y - math.sin(r[0]) * h * 0.64, z + h * 0.64), rot=(ty, tx, 0), n=5, paint=EARTH)

def fire(z):
    k.cyl(0.28, 0.46, 0.26, (0, 0, z), n=8, paint=CARVED_D)
    for i in range(6):
        a = i / 6 * math.tau; o = 0.2 if i else 0
        k.tube([(math.cos(a) * o, math.sin(a) * o, z + 0.2), (math.cos(a) * o * 1.5, math.sin(a) * o * 1.5, z + 0.5), (math.cos(a) * o * 0.7, math.sin(a) * o * 0.7, z + (1.1 if not i else 0.75))], [0.16, 0.13, 0.01], FLAME, n=6)

def water(z):
    k.cyl(0.3, 0.46, 0.24, (0, 0, z), n=8, paint=CARVED_D)
    k.tube([(0.3, 0, z + 0.2), (0.32, 0, z + 0.55), (0.05, 0, z + 0.86), (-0.27, 0, z + 0.68), (-0.2, 0, z + 0.42), (0.0, 0, z + 0.46)], [0.24, 0.23, 0.19, 0.14, 0.09, 0.03], WATER, n=8)  # (a curling wave)
    k.ball(0.38, (0, 0, z + 0.2), scale=(1, 1, 0.35), paint=WATER, sub=2)

def air(z):
    k.ball(0.24, (0, 0, z + 0.3), scale=(0.9, 0.8, 1.3), paint=AIR, sub=2)
    k.ball(0.17, (0, -0.1, z + 0.7), paint=AIR, sub=2)
    k.cyl(0.07, 0, 0.2, (0, -0.22, z + 0.68), rot=(100, 0, 0), n=5, paint=GOLD)
    for sx in (-1, 1):
        for i in range(5):  # (wings raised, feather by feather)
            t = math.radians(18 + i * 19); L = 0.9 - i * 0.1
            k.tube([(sx * 0.12, 0.05, z + 0.36), (sx * (0.12 + math.sin(t) * L * 0.6), 0.09, z + 0.36 + math.cos(t) * L * 0.6), (sx * (0.12 + math.sin(t) * L), 0.03, z + 0.36 + math.cos(t) * L)], [0.09, 0.12, 0.015], AIR, n=5)

totem(172, 1.65, EARTH, earth)
totem(120, 1.5, FLAME, fire, 0.25)
totem(60, 1.5, WATER, water, 0.25)
totem(8, 1.65, STORM, air)

# The fire in the middle: a ring of stones, logs leant together, flames.
s = k.mark()
for i in range(9):
    a = i / 9 * math.tau
    k.rock(0.2, (math.cos(a) * 0.72, math.sin(a) * 0.72, 0.18), paint=STONE)
for i in range(5):
    a = i / 5 * math.tau + 0.3
    k.tube([(math.cos(a) * 0.52, math.sin(a) * 0.52, 0.16), (math.cos(a) * -0.08, math.sin(a) * -0.08, 0.6)], 0.085, LOG, n=6)
for i in range(6):
    a = i / 6 * math.tau; o = 0.22 if i else 0
    k.tube([(math.cos(a) * o, math.sin(a) * o, 0.2), (math.cos(a) * o * 1.3, math.sin(a) * o * 1.3, 0.6), (math.cos(a) * o * 0.4, math.sin(a) * o * 0.4, 1.35 if not i else 0.95)], [0.18, 0.15, 0.01], FLAME, n=6)
k.group(s, (0, -0.1, 0), scale=0.6)
k.export(OUT)
