# What the Meeting Stone stands in the middle of, in the city's square (Steve 2026-12-24: "it stands on its own and looks
# intentional"): WoW's stands on pale flags in a round of worn brick, so ours does too: rings of brick laid round it, a pale
# kerb with a blue line let into it, and four low waystones of its own rock at the corners. Flat but for the waystones
# (nothing to trip on: town.ts gives them and the stone their posts to bump into).
#
#   python scripts/blender/meeting_ring.py <out dir>   then: node scripts/landmarks.mjs <out dir>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from propkit import Kit, Paint
import bmesh # (after propkit's bpy, which brings it)

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
BRICKS = [Paint(c, top=t, dark=0.85, blotch=0.25, freq=0.9, refine=False) for c, t in (('#7c5c46', '#94705a'), ('#6e5140', '#866652'), ('#87664c', '#a07c60'))]
JOINT = Paint('#3c332c', dark=0.9, blotch=0.3, refine=False)
FLAG = [Paint(c, top=t, dark=0.85, blotch=0.22, freq=0.9, refine=False) for c, t in (('#a8a28e', '#c4bea8'), ('#9c9684', '#b8b29e'))]
STONE = Paint('#76859e', top='#5b7396', dark=0.62, blotch=0.5, freq=1.1, edge=0.6)
RUNE = Paint('#0c6cf0', top='#2c9cff', dark=1.0, glow=('#0a60ff', 0.6), refine=False)

k = Kit('lm_meeting_ring', seed=1224)
R = k.r

def slab(r0, r1, a, b, z, paint):
    """A flat piece of a ring, from r0 to r1 out and a to b round."""
    n = max(1, round((b - a) * r1 / 0.7)); bm = bmesh.new()
    rows = [[bm.verts.new((math.cos(a + (b - a) * j / n) * r, math.sin(a + (b - a) * j / n) * r, z)) for j in range(n + 1)] for r in (r0, r1)]
    for j in range(n): bm.faces.new((rows[0][j], rows[1][j], rows[1][j + 1], rows[0][j + 1]))
    bm.normal_update()
    if bm.faces[:][0].normal.z < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    k._add(bm, paint)

def course(r0, r1, n, paints, z=0.075, gap=0.035, turn=0.0):
    """A ring of `n` stones, `gap` m of joint between them."""
    for i in range(n):
        g = gap / ((r0 + r1) / 2) / 2; a, b = ((i + turn) / n) * math.tau + g, ((i + 1 + turn) / n) * math.tau - g
        slab(r0 + gap / 2, r1 - gap / 2, a, b, z + R.uniform(0, 0.008), paints[R.randrange(len(paints))])

slab(2.2, 5.3, 0, math.tau, 0.05, JOINT)
edges = [2.45, 2.95, 3.45, 3.95, 4.4]
for i, (a, b) in enumerate(zip(edges, edges[1:])): course(a, b, 22 + i * 4, BRICKS, turn=0.5 * (i % 2))
course(4.4, 5.3, 24, FLAG, z=0.085)
slab(4.79, 4.9, 0, math.tau, 0.1, RUNE)

# The waystones, between the ways in: squat, leaning a little, a lit stroke on the side toward the stone and the camera's.
for deg in (45, 135, 225, 315):
    a = math.radians(deg); s = k.mark(); h = R.uniform(1.15, 1.4)
    k.box((0.78, 0.62, h), (0, 0, -0.05), rot=(R.uniform(-4, 4), R.uniform(-4, 4), R.uniform(-10, 10)), paint=STONE, taper=0.6, bevel=0.1, jitter=0.05)
    for sy in (-1, 1): k.tube([(0.1, sy * 0.27, h * 0.74), (-0.07, sy * 0.31, h * 0.54), (0.05, sy * 0.34, h * 0.32)], [0.015, 0.06, 0.015], RUNE, n=4)
    k.group(s, (math.cos(a) * 4.85, math.sin(a) * 4.85, 0), (0, 0, 0))
k.export(ARGS[0])
