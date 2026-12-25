# The Hollow Barrow, where the Death Knight learns their talents in the city: a burial mound older than the walls round it,
# grown over with grass, a door of three great stones open into the dark, cold green lamps either side, kerb stones round
# its foot, and the swords of those laid there standing in the turf.
#
#   python scripts/blender/barrow_hall.py <out dir>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from propkit import Kit, Paint

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = ARGS[0]
TURF = Paint('#46562f', top='#6f8446', dark=0.5, blotch=0.35, var='#5c5a38', smooth=True, freq=0.9)
SOIL = Paint('#4e4232', top='#6a5a44', dark=0.6, blotch=0.35, smooth=True, refine=False)
STONE = Paint('#666a64', top='#9a9e92', dark=0.45, blotch=0.32, var='#56624c', freq=0.8)
KERB = Paint('#5c605a', top='#8c9084', dark=0.5, blotch=0.32, var='#50603f', refine=False)
FLAG = Paint('#6c6c64', top='#8c8c80', dark=0.6, blotch=0.35, var='#5e6a50', freq=0.9, refine=False)
DARK = Paint('#0c100c', dark=1.0, refine=False)
IRON = Paint('#3c3a38', top='#6a625a', dark=0.55, blotch=0.35, var='#524438', refine=False)
BONE = Paint('#cbbf9e', top='#e6dcc2', dark=0.6, blotch=0.15, refine=False)
CLOTH = Paint('#4a5240', top='#646e54', dark=0.5, blotch=0.3, refine=False)
LAMP = Paint('#8fe07a', dark=1.0, glow=('#58c040', 0.7), smooth=True, refine=False)

k = Kit('lm_barrow_hall', seed=1224)
R = k.r

# The ground, then the mound: long, highest behind the door, its brow come down over the lintel (-Y is the game's front).
k.ball(3.6, (0, 0, 0), scale=(1, 1, 0.04), paint=SOIL, sub=3)
k.ball(2.75, (0, 0.55, -0.2), scale=(1.12, 0.98, 1.02), paint=TURF, sub=4, jitter=0.05)
k.ball(1.5, (-1.5, 1.2, -0.1), scale=(1.1, 1.1, 1.2), paint=TURF, sub=3, jitter=0.05)
k.ball(1.4, (1.7, 0.9, -0.1), scale=(1.1, 1.1, 1.0), paint=TURF, sub=3, jitter=0.05)

# The way in: walls of set stones out from the mound, two great uprights, a lintel, and the dark behind.
k.box((1.5, 0.3, 2.1), (0, -1.95, 0), paint=DARK)
for sx in (-1, 1):
    k.box((0.62, 0.8, 2.25), (sx * 1.02, -2.2, -0.05), rot=(R.uniform(-2, 2), sx * 3, sx * 5), paint=STONE, taper=0.86, bevel=0.09, jitter=0.05)
    k.box((0.7, 0.6, 1.5), (sx * 1.72, -1.95, -0.05), rot=(0, sx * 5, sx * 22), paint=STONE, taper=0.8, bevel=0.09, jitter=0.05)
    k.box((0.7, 0.55, 0.95), (sx * 2.32, -1.6, -0.05), rot=(0, sx * 6, sx * 36), paint=STONE, taper=0.78, bevel=0.08, jitter=0.05)
k.box((3.0, 0.95, 0.62), (0, -2.22, 2.1), rot=(2, -1.5, 0), paint=STONE, taper=0.92, bevel=0.1, jitter=0.05)
# Cut in the lintel: a spiral each side of a plain ring, lit from within.
for cx in (-0.85, 0.85):
    pts = [(cx + math.cos(t) * (0.03 + t * 0.021) * (1 if cx < 0 else -1), -2.72, 2.42 + math.sin(t) * (0.03 + t * 0.021)) for t in [i * 0.55 for i in range(17)]]
    k.tube(pts, 0.026, LAMP, n=4)
k.tube([(math.cos(a) * 0.17, -2.72, 2.42 + math.sin(a) * 0.17) for a in [i / 10 * math.tau for i in range(11)]], 0.03, LAMP, n=4)

# Torn grave cloth over the way in.
for x, L, w in ((-0.5, 0.95, 0.34), (-0.12, 0.6, 0.3), (0.28, 0.8, 0.34), (0.58, 1.15, 0.22)):
    k.box((w, 0.05, L), (x, -2.36, 2.12 - L), rot=(R.uniform(-4, 4), R.uniform(-3, 3), 0), paint=CLOTH, jitter=0.03)

# Flagstones out to the street, worn and tilted.
for i, y in enumerate((-2.75, -3.25, -3.75)):
    for x in (-0.42, 0.42): k.box((0.74, 0.44, 0.1), (x + R.uniform(-0.05, 0.05), y, 0.05), rot=(R.uniform(-2, 2), R.uniform(-2, 2), R.uniform(-9, 9)), paint=FLAG, bevel=0.03, jitter=0.02)

# Kerb stones round the mound's foot.
for i in range(15):
    a = math.radians(-32 + i * 244 / 14); s = R.uniform(0.75, 1.15)
    k.box((0.55 * s, 0.34, 0.62 * s), (math.cos(a) * 3.1, 0.55 + math.sin(a) * 2.72, -0.08), rot=(R.uniform(-8, 8), R.uniform(-6, 6), math.degrees(a) + 90), paint=KERB, taper=0.75, bevel=0.06, jitter=0.05)

# The lamps: an iron post each side with a hanging cage and a cold green flame.
for sx in (-1, 1):
    x, y = sx * 1.75, -3.0
    k.box((0.42, 0.42, 0.2), (x, y, 0), paint=KERB, bevel=0.04)
    k.tube([(x, y, 0.1), (x, y, 1.75), (x - sx * 0.12, y, 2.0), (x - sx * 0.4, y, 2.02)], [0.07, 0.06, 0.05, 0.035], IRON, n=6)
    cx = x - sx * 0.4
    k.ball(0.15, (cx, y, 1.62), scale=(0.85, 0.85, 1.35), paint=LAMP, sub=2)
    for a in (45, 135, 225, 315):
        c, s_ = math.cos(math.radians(a)) * 0.17, math.sin(math.radians(a)) * 0.17
        k.tube([(cx, y, 1.98), (cx + c, y + s_, 1.82), (cx + c, y + s_, 1.45), (cx, y, 1.34)], 0.022, IRON, n=4)

# Swords in the turf, one with a rag still on it; a stag's skull over the lintel.
def sword(x, y, z, h, lean, turn, rag=False):
    s = k.mark()
    k.box((0.15, 0.045, h), (0, 0, 0), paint=IRON, taper=1.1)
    k.box((0.52, 0.1, 0.09), (0, 0, h), paint=IRON, bevel=0.02)
    k.tube([(0, 0, h + 0.08), (0, 0, h + 0.38)], 0.042, CLOTH, n=6)
    k.ball(0.075, (0, 0, h + 0.42), paint=IRON)
    if rag: k.box((0.3, 0.03, 0.55), (0.2, -0.05, h - 0.48), rot=(4, 8, 0), paint=CLOTH, jitter=0.04)
    k.group(s, (x, y, z), (lean, lean * 0.4, turn))
sword(-1.15, -0.55, 2.0, 0.95, 7, 12, True); sword(0.1, 0.45, 2.5, 1.15, -4, -8); sword(1.35, -0.35, 1.9, 0.85, -8, 20)
sword(-2.5, -2.45, 0, 0.85, 9, -20); sword(2.75, -2.3, 0, 0.9, -7, 24)
k.ball(0.19, (0, -2.72, 2.88), scale=(0.85, 1.0, 0.95), paint=BONE, sub=2)
k.cyl(0.13, 0.07, 0.36, (0, -2.84, 2.84), rot=(112, 0, 0), n=6, paint=BONE)
for sx in (-1, 1):
    k.ball(0.045, (sx * 0.085, -2.89, 2.9), paint=DARK)
    k.tube([(sx * 0.12, -2.68, 3.0), (sx * 0.42, -2.62, 3.2), (sx * 0.52, -2.66, 3.62)], [0.05, 0.04, 0.012], BONE, n=5)
    k.tube([(sx * 0.42, -2.62, 3.2), (sx * 0.74, -2.7, 3.36)], [0.035, 0.01], BONE, n=5)
    k.tube([(sx * 0.49, -2.64, 3.42), (sx * 0.28, -2.74, 3.62)], [0.028, 0.01], BONE, n=5)
k.export(OUT)
