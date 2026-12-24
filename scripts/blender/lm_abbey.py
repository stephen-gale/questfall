# Northshire's abbey (Alderwood's, `lm_abbey`), rebuilt from WoW's pictures (Steve 2026-12-24: "Keep the abbey in the forest
# accurate to visual references"). The plan is WoW's own on its Northshire map: a square tower house on the diagonal, two long
# red-roofed wings out behind it, two short ones ending in great stone gables in front, and the door in a stone porch on the
# corner between those. In metres on the ground at the origin, the door toward -Y.
#
#   python scripts/blender/lm_abbey.py <out dir>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))

from propkit import Kit, Paint
import bmesh
from lm_census import WOOD, WOOD_D, IRON

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
STONE = Paint('#8a8f97', top='#aaaeb2', dark=0.65, blotch=0.3, var='#a09f96')
TRIM = Paint('#9ba0a6', top='#c0c3c4', dark=0.65, blotch=0.22)
SHADE = Paint('#5c626d', top='#737984', dark=0.65, blotch=0.25)
TILE = Paint('#a8381e', top='#cc5230', dark=0.7, blotch=0.35, var='#8e2e1a')
TILE_D = Paint('#7e2a18', top='#a03c24', dark=0.7, blotch=0.3)
GLASS = Paint('#2f7fae', dark=1.0, glow=('#1c6c9c', 0.25))
LEAD = Paint('#c89c30', dark=1.0, glow=('#a87818', 0.25))
PANE = Paint('#6e6428', top='#94812e', dark=0.8, blotch=0.3)
DARK = Paint('#1d1c22', dark=0.8, blotch=0.1)
WHITE = Paint('#dfe2e6', top='#ffffff', dark=0.8, blotch=0.1)
BLUE = Paint('#2446b4', top='#3c66dc', dark=0.6, blotch=0.2)
CYPRESS = Paint('#4c6a20', top='#9aa83a', dark=0.55, blotch=0.4, smooth=True)
EARTH = Paint('#5c5e62', top='#7c8084', dark=0.6, blotch=0.3)

k = Kit('lm_abbey', seed=911)
k.fine = 1.6

def prism(outline, y0, y1, paint):
    """An outline in x and z (anticlockwise seen from the front), run back from y0 to y1."""
    bm = bmesh.new()
    a = [bm.verts.new((x, y0, z)) for x, z in outline]; b = [bm.verts.new((x, y1, z)) for x, z in outline]
    bm.faces.new(a); bm.faces.new(list(reversed(b)))
    for i in range(len(a)): j = (i + 1) % len(a); bm.faces.new((a[j], a[i], b[i], b[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return k._add(bm, paint)

def slab(plan, z0, z1, paint, grow=0.0):
    """A plan (x, y) stood from z0 to z1, its top `grow` times as big again."""
    bm = bmesh.new()
    a = [bm.verts.new((x, y, z0)) for x, y in plan]; b = [bm.verts.new((x * (1 + grow), y * (1 + grow), z1)) for x, y in plan]
    bm.faces.new(a); bm.faces.new(b)
    for i in range(len(a)): j = (i + 1) % len(a); bm.faces.new((a[i], a[j], b[j], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return k._add(bm, paint)

def gable(w, h, top, s=1.0):
    """The great gables' outline: straight sides, a hunched shoulder, then a steep point."""
    w, h, top = w * s, h * s, top * s
    return [(-w, 0), (w, 0), (w, h), (w * 0.72, h + (top - h) * 0.42), (0, top), (-w * 0.72, h + (top - h) * 0.42), (-w, h)]

def roof(w, z, rise, y0, y1, rows=4):
    """A red tiled roof along y, its courses lapped, over walls `w` either side of the middle."""
    w += 0.35; ang = math.atan2(rise, w); run = math.hypot(w, rise) / rows
    for s in (-1, 1):
        for i in range(rows):
            t = (i + 0.5) / rows
            k.box((run * 1.14, y1 - y0, 0.2), (s * w * (1 - t), (y0 + y1) / 2, z + rise * t - 0.06), rot=(0, s * math.degrees(ang) * 0.9, 0), paint=TILE if i % 2 else TILE_D)
    prism([(-w + 0.3, z), (w - 0.3, z), (0, z + rise - 0.1)], y0 + 0.05, y1 - 0.05, TILE_D)
    k.box((0.24, y1 - y0, 0.2), (0, (y0 + y1) / 2, z + rise - 0.04), paint=TILE_D)

def head(x, y, z, q, out, paint, side):
    """The point over a window: a triangle standing on z."""
    m = k.mark(); prism([(-q * 0.7, 0), (q * 0.7, 0), (0, q)], -0.05 - out / 2, 0.05 + out / 2, paint)
    k.group(m, loc=(x, y, z), rot=(0, 0, 90 if side else 0))


def lancet(x, y, z, w, h, side=0):
    """A stained window, blue in gold leading, on the wall at y (or, `side`, on the wall at x, facing that way)."""
    def put(sx, sz, dx, dz, out, p):
        if side: k.box((0.1 + out, sx, sz), (x, y + dx, z + dz), paint=p)
        else: k.box((sx, 0.1 + out, sz), (x + dx, y, z + dz), paint=p)
    put(w + 0.26, h + 0.3, 0, -0.14, 0.02, TRIM); put(w, h, 0, 0, 0.08, GLASS)
    d = w * 0.72  # (its pointed head)
    for q, out, p in ((d + 0.18, 0.02, TRIM), (d, 0.08, GLASS)):
        if side: head(x, y, z + h, q, out, p, 1)
        else: head(x, y, z + h, q, out, p, 0)
    put(0.06, h, 0, 0, 0.12, LEAD)
    for t in (0.0, 0.5, 0.96): put(w, 0.07, 0, h * t, 0.12, LEAD)

def rose(y, z, r, glass=SHADE):
    """A round window of stone tracery."""
    k.cyl(r + 0.16, r + 0.16, 0.16, (0, y, z), rot=(90, 0, 0), n=12, paint=TRIM)
    k.cyl(r, r, 0.22, (0, y, z), rot=(90, 0, 0), n=12, paint=glass)
    for a in (0, 60, 120): k.box((r * 1.9, 0.06, 0.08), (0, y - 0.23, z - 0.04), rot=(0, a, 0), paint=TRIM)

def end(y, w, h, top, deep):
    """A wing's end: the great stone gable, standing proud of the roof, its front sunk between ribs with a rose over tall lights."""
    prism(gable(w, h, top), y, y + deep, STONE)
    prism([(x * 1.03, z + (0.05 if z else 0)) for x, z in gable(w, h, top)], y - 0.04, y + 0.32, TRIM)
    prism(gable(w - 0.38, h - 0.1, top - 0.55), y - 0.06, y + 0.2, SHADE)
    k.box((2 * w + 0.4, deep + 0.4, 0.4), (0, y + deep / 2, 0), paint=TRIM)
    k.box((2 * w - 0.7, 0.2, 0.22), (0, y - 0.08, h * 0.98), paint=TRIM)
    rose(y - 0.03, h + (top - h) * 0.33, 0.52)
    for x in (-0.95, 0, 0.95): lancet(x, y - 0.1, 1.2, 0.34, h * 0.98 - (2.3 if x else 1.95))
    for x in (-1.42, -0.48, 0.48, 1.42): k.box((0.16, 0.2, h * 0.98 - 0.4), (x, y - 0.1, 0.4), paint=TRIM)

def cypress(x, y, h):
    k.cyl(0.1, 0.1, 0.5, (x, y, 0), n=5, paint=WOOD_D)
    k.ball(0.5, (x, y, h * 0.53), scale=(0.95, 0.95, h * 0.98), paint=CYPRESS, sub=2, jitter=0.05)

H = 7.2        # (the tower house's walls)
C = 3.7        # (half its side)
W, WH = 2.1, 4.0  # (the wings: half their width, their walls' height)

def wing(out):
    """One arm, toward -Y: its walls, windows, roof and end."""
    long = out > 7
    deep = 1.5
    y0, y1 = -out + deep, -C + 0.3
    k.box((2 * W, y1 - y0, WH), (0, (y0 + y1) / 2, 0), paint=STONE)
    for s in (-1, 1):
        k.box((0.16, y1 - y0, 0.55), (s * (W + 0.05), (y0 + y1) / 2, 0), paint=TRIM)
        k.box((0.2, y1 - y0, 0.2), (s * (W + 0.1), (y0 + y1) / 2, WH - 0.3), paint=TRIM)
        n = max(2, round((y1 - y0) / 0.55))
        for i in range(n): k.box((0.18, 0.26, 0.24), (s * (W + 0.08), y0 + (i + 0.5) * (y1 - y0) / n, WH - 0.54), paint=TRIM)
        if long:
            mid = (y0 + y1) / 2
            k.box((0.5, 0.7, WH - 0.2), (s * (W + 0.12), mid, 0), paint=TRIM, taper=0.85)
            for y in (y0 + 0.62, mid - 0.78, mid + 0.78, y1 - 0.62):
                lancet(s * (W + 0.02), y, 0.95, 0.5, 1.15, 1); lancet(s * (W + 0.02), y, 2.6, 0.5, 0.65, 1)
        else: lancet(s * (W + 0.02), (y0 + y1) / 2, 1.0, 0.45, 1.9, 1)
    roof(W, WH, 1.75, y0 - 0.1, y1 + 0.2)
    if long:
        ridge = WH + 1.85
        k.box((0.05, y1 - y0, 0.05), (0, (y0 + y1) / 2, ridge + 0.32), paint=IRON)
        for i in range(8): k.box((0.05, 0.05, 0.5), (0, y0 + (i + 0.5) * (y1 - y0) / 8, ridge), paint=IRON)
    end(-out, 2.35, 4.9 if not long else 4.7, 7.7 if not long else 7.3, deep)

for turn, out in ((45, 6.6), (-45, 6.6), (135, 10.6), (-135, 10.6)):
    m = k.mark(); wing(out); k.group(m, rot=(0, 0, turn))

# ---- The tower house: square on the diagonal, its front corner cut flat behind the porch.
m = k.mark()
cut = 2.3
plan = lambda c, q=cut: [(-c, -c + q), (-c + q, -c), (c, -c), (c, c), (-c, c)]  # (cut at -x -y, which turns to the front)
slab(plan(C), 0, H, STONE)
slab(plan(C + 0.12), 0, 0.6, TRIM)
slab(plan(C + 0.18), H - 0.75, H - 0.5, TRIM)
slab(plan(C + 0.3), H - 0.12, H + 0.1, TRIM)
for x, y in ((C, C), (C, -C), (-C, C)): k.box((0.95, 0.95, H - 0.5), (x - 0.18 * (1 if x > 0 else -1), y - 0.18 * (1 if y > 0 else -1), 0), paint=TRIM)
for i in range(8):  # (its corbels)
    t = -C + 0.5 + i * (2 * C - 1) / 7
    for s in (-1, 1):
        if s > 0 or t > -C + cut: k.box((0.42, 0.3, 0.42), (t, s * (C + 0.08), H - 0.5), paint=TRIM); k.box((0.3, 0.42, 0.42), (s * (C + 0.08), t, H - 0.5), paint=TRIM)
# (Blind arcading round its upper walls, over the wings.)
for i in range(7):
    t = -C + 1.2 + i * (2 * C - 2.4) / 6
    for s in (-1, 1):
        if s > 0 or t > -C + cut + 0.2: k.box((0.16, 0.2, 2.1), (t, s * (C + 0.03), 4.35), paint=TRIM); k.box((0.2, 0.16, 2.1), (s * (C + 0.03), t, 4.35), paint=TRIM)
slab(plan(C + 0.6), H + 0.1, H + 0.3, TILE_D)
slab(plan(C + 0.5), H + 0.3, H + 0.95, TILE, grow=-0.2)
RAIL = C - 0.35
for s in (-1, 1):
    k.box((2 * RAIL, 0.05, 0.05), (0, s * RAIL, H + 1.35), paint=IRON); k.box((0.05, 2 * RAIL, 0.05), (s * RAIL, 0, H + 1.35), paint=IRON)
    for i in range(8):
        t = -RAIL + i * 2 * RAIL / 7
        k.box((0.05, 0.05, 0.75), (t, s * RAIL, H + 0.8), paint=IRON); k.box((0.05, 0.05, 0.75), (s * RAIL, t, H + 0.8), paint=IRON)
# The upper storey: a smaller block, a dormer leaning out of each side under its own red gable.
U = 1.75; UZ = H + 0.8
k.box((2 * U, 2 * U, 2.9), (0, 0, UZ), paint=STONE)
k.box((2 * U + 0.3, 2 * U + 0.3, 0.22), (0, 0, UZ + 2.8), paint=TRIM)
for turn in (0, 90, 180, 270):
    d = k.mark()
    prism([(-0.95, UZ), (0.95, UZ), (1.3, UZ + 1.6), (0, UZ + 2.75), (-1.3, UZ + 1.6)], -3.0, -U + 0.1, STONE)
    k.box((0.7, 0.12, 1.05), (0, -3.02, UZ + 0.3), paint=TRIM); k.box((0.52, 0.18, 0.9), (0, -3.02, UZ + 0.36), paint=PANE); k.box((0.08, 0.24, 0.9), (0, -3.02, UZ + 0.36), paint=DARK)
    k.cyl(0.42, 0.42, 0.12, (0, -2.98, UZ + 1.85), rot=(90, 0, 0), n=10, paint=TRIM); k.cyl(0.31, 0.31, 0.18, (0, -2.98, UZ + 1.85), rot=(90, 0, 0), n=10, paint=PANE)
    for s in (-1, 1): k.box((1.95, 1.75, 0.18), (s * 0.72, -2.4, UZ + 2.14), rot=(0, s * 41, 0), paint=TILE)
    k.group(d, rot=(0, 0, turn))
# The great pyramid roof, steepening as it climbs, and the lantern on it.
R2 = math.sqrt(2); RZ = UZ + 2.95
for r0, r1, z, h, p in ((2.15, 1.78, 0, 0.5, TILE_D), (1.85, 1.46, 0.42, 0.62, TILE), (1.53, 1.14, 0.96, 0.66, TILE_D), (1.2, 0.8, 1.54, 0.72, TILE)):
    k.cyl(r0 * R2, r1 * R2, h, (0, 0, RZ + z), rot=(0, 0, 45), n=4, paint=p)
LZ = RZ + 2.2
k.box((1.5, 1.5, 0.16), (0, 0, LZ), paint=TRIM)
for sx in (-1, 1):
    for sy in (-1, 1): k.box((0.2, 0.2, 0.85), (sx * 0.55, sy * 0.55, LZ + 0.1), paint=WOOD)
k.cyl(1.0 * R2, 0.7 * R2, 0.85, (0, 0, LZ + 0.9), rot=(0, 0, 45), n=4, paint=TILE)
for s in (-1, 1):
    k.box((1.4, 0.05, 0.05), (0, s * 0.7, LZ + 2.05), paint=IRON); k.box((0.05, 1.4, 0.05), (s * 0.7, 0, LZ + 2.05), paint=IRON)
    for t in (-0.7, 0, 0.7): k.box((0.05, 0.05, 0.4), (t, s * 0.7, LZ + 1.7), paint=IRON); k.box((0.05, 0.05, 0.4), (s * 0.7, t, LZ + 1.7), paint=IRON)
k.cyl(0.42, 0.1, 0.8, (0, 0, LZ + 1.72), n=8, paint=WHITE); k.cyl(0.09, 0.02, 2.6, (0, 0, LZ + 2.5), n=6, paint=WHITE)
k.group(m, rot=(0, 0, 45))

# ---- The porch on the front corner: a lower stone gable, a pointed doorway, its doors open, a red roof back to the house.
P = -7.3
roof(1.7, 2.9, 1.5, P + 1.0, -2.6, rows=3)
k.box((3.2, 4.4, 3.0), (0, P + 3.0, 0), paint=STONE)
prism(gable(2.15, 3.0, 5.2), P, P + 1.1, STONE); prism([(x * 1.03, z + (0.05 if z else 0)) for x, z in gable(2.15, 3.0, 5.2)], P - 0.04, P + 0.32, TRIM)
prism(gable(1.75, 2.9, 4.65), P - 0.07, P + 0.2, SHADE)
prism([(-0.95, 0.3), (0.95, 0.3), (0.95, 2.0), (0, 3.05), (-0.95, 2.0)], P - 0.16, P + 0.1, TRIM)
prism([(-0.72, 0.3), (0.72, 0.3), (0.72, 1.95), (0, 2.75), (-0.72, 1.95)], P - 0.2, P + 0.1, DARK)
k.box((0.4, 0.1, 1.4), (0.42, P - 0.17, 0.9), paint=BLUE)
for s in (-1, 1): k.box((0.72, 0.12, 2.0), (s * 1.08, P - 0.5, 0.3), rot=(0, 0, s * 62), paint=WOOD)
rose(P - 0.05, 3.62, 0.34)
for i in range(3): k.box((3.0 - i * 0.35, 1.5 - i * 0.42, 0.13), (0, P - 0.35, i * 0.13), paint=TRIM)

# ---- Round about: the stone urns by the steps, cypresses, the blue stall, the graveyard to the right of the doors, the stable behind.
for s in (-1, 1):
    x, y = s * 2.75, P - 0.7
    k.cyl(0.55, 0.34, 0.7, (x, y, 0), n=8, paint=TRIM); k.cyl(0.34, 0.52, 0.55, (x, y, 0.7), n=8, paint=TRIM); k.cyl(0.62, 0.1, 0.3, (x, y, 1.3), n=8, paint=TILE)
for x, y, h in ((-2.75, -5.7, 2.0), (2.75, -5.7, 2.0), (7.4, -2.2, 2.7), (8.9, 2.4, 2.9), (-7.4, -2.2, 2.7), (-8.9, 2.4, 2.9), (-6.7, 0.6, 2.7), (3.0, 7.0, 2.8), (-3.0, 7.0, 2.8)): cypress(x, y, h)
for sx in (-1, 1):
    for sy in (-1, 1): k.cyl(0.05, 0.05, 1.3, (4.6 + sx * 0.75, -8.2 + sy * 0.6, 0), n=5, paint=WOOD_D)
k.cyl(1.35, 0.1, 0.75, (4.6, -8.2, 1.25), rot=(0, 0, 45), n=4, paint=BLUE); k.box((1.1, 0.6, 0.6), (4.6, -8.2, 0), paint=WOOD)
for x, y, a in ((6.6, 0.4, 20), (7.8, -0.4, -10), (5.8, -0.5, 10), (7.1, -1.0, 5)):
    k.box((0.55, 0.18, 0.7), (x, y, 0), rot=(0, 0, a), paint=EARTH); k.cyl(0.275, 0.275, 0.18, (x, y + 0.09, 0.7), rot=(90, 0, a), n=8, paint=EARTH)
for x, y, l, a in ((9.35, -0.9, 3.2, 78), (8.1, -2.75, 2.2, 18)): k.box((l, 0.35, 0.6), (x, y, 0), rot=(0, 0, a), paint=TRIM)
for sx in (-1, 1):
    for sy in (-1, 1): k.box((0.3, 0.3, 1.9), (sx * 1.1, 9.0 + sy * 0.8, 0), paint=WOOD_D)
m = k.mark(); roof(1.25, 1.9, 0.75, -1.2, 1.2, rows=2); k.group(m, loc=(0, 9.0, 0))
k.export(ARGS[0])
