# The Meeting Stone in the city, where the dungeons are picked (Steve 2026-12-24: "check wow visual references"): a tall, rough,
# blue-grey stone, broken in two uneven points at the top, wide at the foot, with a glowing blue curl and a shard of
# light cut into its face, standing on pale flagstones. After WoW's of the old world (docs/design.md); our own mesh and paint,
# blue where theirs is red (Steve: "red looks nefarious").
#
#   python scripts/blender/meeting_stone.py <out dir>   then: node scripts/landmarks.mjs <out dir>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import bpy, bmesh
from mathutils import Vector, noise
from propkit import Kit, Paint

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
STONE = Paint('#76859e', top='#5b7396', dark=0.62, blotch=0.5, freq=1.1, edge=0.6)
CRACK = Paint('#36455c', dark=0.8, blotch=0.15, refine=False)
FLAG = Paint('#a8a28e', top='#c4bea8', dark=0.75, blotch=0.25, var='#928e80', freq=0.9, refine=False)
RUNE = Paint('#0c6cf0', top='#2c9cff', dark=1.0, glow=('#0a60ff', 0.6), smooth=True, refine=False)
EMBER = Paint('#2a78c8', dark=1.0, glow=('#1450a0', 0.3), refine=False)

k = Kit('lm_meeting_stone', seed=911)
R = k.r

# Eight pale flags laid round it, an eight-sided floor.
for i in range(8):
    a, b, m = i / 8 * math.tau, (i + 1) / 8 * math.tau, (i + 0.5) / 8 * math.tau
    bm = bmesh.new(); o, inn, g = 1.95, 0.5, 0.02
    pts = [(inn, a + g), (o, a + g * 0.6), (o, b - g * 0.6), (inn, b - g)]
    lo = [bm.verts.new((math.cos(t) * r, math.sin(t) * r, -0.05)) for r, t in pts]; h = 0.13 + R.uniform(-0.015, 0.015)
    hi = [bm.verts.new((math.cos(t) * (r - 0.04), math.sin(t) * (r - 0.04), h)) for r, t in pts]
    bm.faces.new(hi)
    for j in range(4): bm.faces.new((lo[j], lo[(j + 1) % 4], hi[(j + 1) % 4], hi[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); k._add(bm, FLAG)

# The stone: rings of ten corners, drawn in as it climbs with shoulders either side, the last ring broken into two points.
N = 10
RINGS = [(0.0, 1.36, 0.92, 0.0), (0.5, 1.27, 0.86, 0.0), (1.15, 1.08, 0.76, -0.02), (1.9, 0.95, 0.66, 0.0), (2.6, 0.9, 0.58, 0.05), (3.15, 0.76, 0.5, 0.04), (3.75, 0.6, 0.4, -0.02)]
def corner(i): return (i + 0.5) / N * math.tau
off = Vector((3.1, 7.7, 1.9))
def ring(bm, z, w, d, x0, tops=None):
    out = []
    for i in range(N):
        a = corner(i); c, s = math.cos(a), math.sin(a)
        # (Squared a little, so it has a face to carve; knocked about by noise.)
        q = 1 / max(abs(c), abs(s)) ** 0.45
        n = 1 + 0.1 * noise.noise(Vector((c * 1.7, s * 1.7, z * 0.9)) + off)
        out.append(bm.verts.new((x0 + c * w * q * n * 0.86, s * d * q * (1 + (n - 1) * 0.4) * 0.86, z if tops is None else tops[i])))
    return out
bm = bmesh.new(); rows = [ring(bm, *r) for r in RINGS]
# The broken top: the left of it high, the right a lower tooth, a notch cut between them.
tops = []
for i in range(N):
    x = math.cos(corner(i))
    tops.append(4.72 if x < -0.8 else 5.0 if x < -0.3 else 4.02 if x < 0.3 else 4.5 if x < 0.8 else 4.36)
rows.append(ring(bm, 0, 0.5, 0.29, -0.04, tops))
for a, b in zip(rows, rows[1:]):
    for i in range(N): bm.faces.new((a[i], a[(i + 1) % N], b[(i + 1) % N], b[i]))
peak = bm.verts.new((-0.26, 0.0, 5.08)); notch = bm.verts.new((0.14, 0.0, 4.05))
top = rows[-1]
for i in range(N):
    p, q = top[i], top[(i + 1) % N]; x = (p.co.x + q.co.x) / 2
    bm.faces.new((p, q, peak if x < -0.2 else notch))
bm.faces.new(list(reversed(rows[0])))
bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3])
bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-4)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
stone = bm.copy(); k._add(bm, STONE)

from mathutils.bvhtree import BVHTree
tree = BVHTree.FromBMesh(stone)
def face(x, z, out=0.0):
    """The point of the stone's front at (x, z), `out` m proud of it."""
    hit = tree.ray_cast(Vector((x, -5, z)), Vector((0, 1, 0)))[0]
    return Vector((x, (hit.y if hit else -0.4) - out, z))
def ribbon(pts, widths, paint, out=0.05, deep=0.07):
    """A flat carved stroke laid over the stone's front: `widths` half its breadth at each point, raised `out`."""
    b = bmesh.new(); rows = []
    for j, (x, z) in enumerate(pts):
        p, q = Vector(pts[max(0, j - 1)]), Vector(pts[min(len(pts) - 1, j + 1)]); t = (q - p).normalized(); n = Vector((-t.y, t.x)) * widths[j]
        l, r, m = face(x + n.x, z + n.y, -deep), face(x - n.x, z - n.y, -deep), face(x, z, out)
        l2, r2 = face(x + n.x * 0.8, z + n.y * 0.8, out * 0.6), face(x - n.x * 0.8, z - n.y * 0.8, out * 0.6)
        rows.append([b.verts.new(v) for v in (l, l2, m, r2, r)])
    for a, c in zip(rows, rows[1:]):
        for i in range(4): b.faces.new((a[i], a[i + 1], c[i + 1], c[i]))
    for f in b.faces: f.normal_update()
    if sum(f.normal.y for f in b.faces) > 0: bmesh.ops.reverse_faces(b, faces=b.faces[:])
    k._add(b, paint)
# The curl: from a sharp tip up on the right, in to a corner, round and under to a point at the left; the shard inside it.
cx, cz = 0.06, 2.78
def at(pts): return [(cx + x, cz + z) for x, z in pts]
curl = [(0.37, 0.5), (0.24, 0.45), (0.08, 0.3), (0.13, 0.17), (0.23, 0.04), (0.24, -0.12), (0.15, -0.27), (0.0, -0.33), (-0.16, -0.27), (-0.27, -0.13), (-0.3, 0.05)]
ribbon(at(curl), [0.12 * w for w in (0.12, 0.55, 0.85, 1.0, 0.95, 0.95, 0.95, 0.9, 0.75, 0.5, 0.05)], RUNE)
ribbon(at([(-0.17, 0.2), (-0.11, 0.09), (-0.04, -0.02)]), [0.02, 0.085, 0.02], RUNE)
# Heat in the stone about it, and the cracks down its face and round its foot.
for pts in ([(-0.36, 3.0), (-0.4, 2.7), (-0.33, 2.4)], [(0.38, 2.55), (0.44, 2.3), (0.4, 2.05)], [(0.02, 2.36), (0.06, 2.15), (0.02, 1.95)]): ribbon(pts, [0.008, 0.026, 0.006], EMBER, out=0.012)
for pts in ([(-0.62, 1.75), (-0.5, 1.4), (-0.58, 1.1), (-0.85, 0.95)], [(0.12, 1.55), (0.28, 1.1), (0.2, 0.7), (0.16, 0.2)], [(-0.2, 3.9), (-0.14, 3.6), (-0.22, 3.35)], [(0.75, 1.3), (0.6, 0.95), (0.28, 0.85)]):
    ribbon(pts, [0.008, 0.035, 0.03, 0.008][:len(pts)] if len(pts) == 4 else [0.006, 0.025, 0.006], CRACK, out=0.008)
k.export(ARGS[0])
