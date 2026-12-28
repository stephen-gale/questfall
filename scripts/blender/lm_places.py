# Smaller landmarks for the named places that had nothing standing at them (Steve 2026-12-23): made to be used in more
# than one zone. Our own designs; each piece's front toward -Y.
#
#   boatlanding (lakes), elfpool (the elves' lakes), waterfall, homestead (a farm long left), tunnelgate (the dwarves'
#   road tunnels), cabin (mountain lodges), trollruin (Stranglethorn's smaller ruins), overlook (a crag with a ruined post)
#
#   python scripts/blender/lm_places.py <out dir> [names...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from propkit import Kit, Paint
import bmesh  # (after bpy, which propkit brings in)
from lm_census import (STONE, STONE_D, WOOD, WOOD_D, CANVAS, RED, HIDE, IRON, IVY, MOSS, LAMP, TIER, TIER_D, TROLL_D, JADE,
                       MOON, MOON_D, MOON_TRIM, crenels, barrel, sack, fire)
from lm_famous import OUT, HOLE, BRASS, SNOW, arch, doorway, build
from lm_sights import KEEPS, KEEPD, WATER, LOGP, gable, pool, rubble

ROCK = Paint('#66645e', top='#88857a', dark=0.45, blotch=0.4, var='#56604a', freq=0.5, refine=False)
FOAM = Paint('#d8ecf4', dark=1.0, blotch=0.25, smooth=True)


def reeds(k, x, y, n=7, h=1.6):
    for i in range(n):
        a = i * 2.4; r = 0.12 + 0.07 * i; q = h * (0.75 + (i * 5 % 4) * 0.1)
        k.tube([(x + math.cos(a) * r, y + math.sin(a) * r, 0), (x + math.cos(a) * r * 1.5, y + math.sin(a) * r * 1.5, q)], [0.05, 0.02], MOSS, n=4)
        if i % 3 == 0: k.cyl(0.08, 0.08, 0.35, (x + math.cos(a) * r * 1.5, y + math.sin(a) * r * 1.5, q - 0.1), n=5, paint=WOOD_D)


def boatlanding():
    """A lake landing: a plank pier on piles over its own reach of water, a rowing boat tied to it, nets hung to dry, a
    lantern post, creels, reeds along the bank."""
    k = Kit('lm_boat_landing', seed=1401)
    pool(k, 0, 2.2, 7.6, 5.0, WATER, n=22)
    for i in range(20):
        a = i / 20 * math.tau
        if not 4.35 < a < 5.05: k.rock(0.32 + (i * 7 % 4) * 0.08, (math.cos(a) * 7.6, 2.2 + math.sin(a) * 5.0, 0), scale=(1.3, 1, 0.6), paint=ROCK)
    for i in range(17): k.box((2.0, 0.42, 0.12), (0, -3.6 + i * 0.47, 0.75), rot=(0, 0, (i * 7 % 5 - 2) * 1.2), paint=WOOD)
    for i in range(6): k.box((0.44, 2.4, 0.12), (-2.2 + i * 0.9, 4.6, 0.72), paint=WOOD)
    for y in (-3.4, -1.0, 1.4, 3.6):
        for s in (-1, 1): k.cyl(0.15, 0.13, 1.5, (s * 1.05, y, -0.1), n=6, paint=WOOD_D)
    for x in (-2.4, 2.5): k.cyl(0.15, 0.13, 1.7, (x, 5.7, -0.1), n=6, paint=WOOD_D)
    st = k.mark()  # (the boat)
    k.tube([(-2.0, 0, 0.62), (-1.4, 0, 0.42), (0, 0, 0.36), (1.4, 0, 0.42), (2.2, 0, 0.75)], [0.18, 0.62, 0.8, 0.6, 0.06], WOOD, n=8, flat=(1.0, 0.55)); k.tube([(-1.7, 0, 0.72), (0, 0, 0.62), (1.6, 0, 0.74)], [0.34, 0.58, 0.28], WOOD_D, n=8, flat=(1, 0.35))
    for x in (-0.7, 0.6): k.box((0.3, 1.2, 0.08), (x, 0, 0.82), paint=WOOD)
    k.tube([(-0.6, -0.3, 0.9), (1.8, -1.2, 0.5)], 0.05, WOOD, n=4); k.group(st, (3.4, 1.6, 0), (0, 0, 72))
    k.cyl(0.12, 0.1, 3.0, (-1.5, -3.6, 0), n=6, paint=WOOD_D); k.box((0.9, 0.1, 0.1), (-1.15, -3.6, 2.8), paint=WOOD_D); k.cyl(0.18, 0.18, 0.4, (-0.8, -3.6, 2.35), n=6, paint=LAMP)
    for s in (-1, 1): k.cyl(0.09, 0.08, 2.0, (-4.4 + s * 1.3, -3.6, 0), n=5, paint=WOOD_D)
    k.box((2.8, 0.09, 0.09), (-4.4, -3.6, 1.9), paint=WOOD_D); k.plane((2.4, 1.3), (-4.4, -3.62, 1.25), rot=(90, 0, 0), paint=CANVAS, sub=3, jitter=0.18)
    barrel(k, 2.2, -4.0); k.cyl(0.42, 0.34, 0.6, (3.1, -3.7, 0), n=8, paint=HIDE); k.cyl(0.42, 0.34, 0.6, (2.9, -4.6, 0), n=8, paint=HIDE)
    for x, y in ((-6.2, -0.6), (6.0, -1.0), (-6.8, 2.6), (5.4, 5.4)): reeds(k, x, y)
    k.export(OUT)


def elfpool():
    """An elven lake shrine: a still pool that holds the moonlight, a leaning ring of pale stones, a kneeling marble
    maiden pouring water in at its head, lilies, violet lanterns."""
    k = Kit('lm_elf_pool', seed=1402)
    POOL = Paint('#7ab8e8', dark=1.0, blotch=0.15, glow=('#4a88c8', 0.45)); LANT = Paint('#c8a0ff', dark=1.0, glow=('#a070ff', 0.6)); PAD = Paint('#2e6a4a', top='#4a8a60', dark=0.8, blotch=0.3)
    pool(k, 0, 0, 5.0, 4.0, POOL, n=22)
    for i in range(20): a = i / 20 * math.tau; k.box((1.5, 0.7, 0.42), (math.cos(a) * 5.2, math.sin(a) * 4.2, 0), rot=(0, 0, math.degrees(math.atan2(math.sin(a) * 5.2, math.cos(a) * 4.2)) + 90), paint=MOON if i % 2 else MOON_D, bevel=0.05)
    for i in range(7):
        a = math.radians(-10 + i * 33); h = 2.4 + (i * 5 % 3) * 0.6; k.box((0.9, 0.5, h), (math.cos(a) * 6.8, math.sin(a) * 5.7, -0.1), rot=(5 - i, (i - 3) * 2, math.degrees(a) + 90), paint=MOON_D, taper=0.72, bevel=0.05); k.box((0.3, 0.56, 0.6), (math.cos(a) * 6.8, math.sin(a) * 5.7, h * 0.5), rot=(0, 0, math.degrees(a) + 90), paint=LANT)
    k.cyl(1.4, 1.2, 1.2, (0, 4.4, 0), n=10, paint=MOON_D); k.cyl(1.5, 1.5, 0.2, (0, 4.4, 1.2), n=10, paint=MOON_TRIM)  # (the maiden)
    k.cyl(1.0, 0.42, 1.5, (0, 4.4, 1.4), n=9, paint=MOON, rings=2); k.cyl(0.42, 0.5, 1.0, (0, 4.4, 2.8), n=8, paint=MOON); k.ball(0.34, (0, 4.3, 4.2), scale=(0.9, 1, 1.15), paint=MOON, sub=2); k.tube([(0, 4.45, 4.5), (0, 4.75, 4.0), (0, 4.8, 3.1)], [0.32, 0.3, 0.08], MOON_TRIM, n=6)
    for s in (-1, 1): k.tube([(s * 0.5, 4.4, 3.6), (s * 0.6, 3.8, 3.1), (s * 0.15, 3.2, 3.0)], [0.17, 0.14, 0.1], MOON, n=6); k.cyl(0.05, 0.02, 0.6, (s * 0.38, 4.35, 4.15), rot=(0, s * 70, 0), n=4, paint=MOON)
    k.ball(0.34, (0, 3.0, 3.0), scale=(0.9, 1.2, 0.9), paint=MOON_TRIM, sub=2); k.tube([(0, 2.7, 2.9), (0, 2.4, 1.8), (0, 2.3, 0.1)], [0.1, 0.13, 0.2], POOL, n=5)
    for x, y in ((-2.4, -1.4), (-1.6, -2.2), (2.2, -1.8), (3.0, 0.8), (-3.0, 1.0)): k.cyl(0.45, 0.45, 0.05, (x, y, 0.09), n=9, paint=PAD)
    for x, y in ((-2.4, -1.4), (2.2, -1.8), (3.0, 0.8)): k.ball(0.17, (x, y, 0.22), paint=LANT)
    k.export(OUT)


def sheet(k, pts, wide, paint, thick=0.35):
    """Water running along `pts` (y, z) and over their edges, `wide` across at each: a slab bent to them, crowned a little."""
    bm = bmesh.new(); rows = []
    for i, (y, z) in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]; L = math.hypot(b[0] - a[0], b[1] - a[1]); ny, nz = (b[1] - a[1]) / L, -(b[0] - a[0]) / L  # (outward: up on the flat, forward on the drop)
        w = wide[i] / 2; rows.append([bm.verts.new((x * w, y + ny * o, z + nz * o)) for x, o in ((-1, 0), (-0.45, 0.12), (0.45, 0.12), (1, 0), (1, -thick), (-1, -thick))])
    for a, b in zip(rows, rows[1:]):
        for i in range(6): bm.faces.new((a[i], a[(i + 1) % 6], b[(i + 1) % 6], b[i]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); k.lumps.add(id(bm)); k._add(bm, paint)


def waterfall():
    """A waterfall: a stream out of a cleft in tall crags, along its bed on a shelf high up and over the lip, down two leaps
    into a pool; spray, mossy boulders, a fallen trunk across the outflow."""
    k = Kit('lm_waterfall', seed=1403)
    # The crags: a horseshoe, those at the back and either side of the stream standing well over the water.
    for x, y, r, h in ((-8, 1.6, 2.8, 5.5), (-5.6, 4.0, 3.2, 9.0), (5.6, 4.0, 3.2, 8.6), (8, 1.4, 2.7, 5.0), (-4.1, 6.9, 3.3, 12.6), (4.1, 7.0, 3.3, 11.8)): k.rock(r, (x, y, 0), scale=(1.1, 0.95, h / r / 1.1), paint=ROCK, sub=2, rough=0.28, sink=0.4)
    k.rock(2.6, (0.3, 8.9, 9.6), scale=(1.5, 0.8, 0.85), paint=ROCK, sub=1, rough=0.35, sink=0.3); k.rock(1.5, (-1.3, 7.7, 11.0), scale=(1.4, 0.8, 0.6), paint=ROCK, sink=0.3)  # (over the cleft)
    k.box((5.4, 1.6, 11.0), (0, 8.4, 0), paint=ROCK, jitter=0.3)
    k.box((1.9, 0.5, 2.4), (0, 7.45, 8.3), paint=HOLE, taper=0.6)
    # The shelf the stream runs along, and the ledge it lands on; its banks, higher than the water.
    k.box((4.6, 5.2, 8.35), (0, 5.4, 0), paint=ROCK, jitter=0.2); k.box((4.8, 3.0, 4.7), (0, 2.4, 0), paint=ROCK, jitter=0.2)
    for s in (-1, 1):
        for i, (y, r) in enumerate(((3.1, 0.75), (4.3, 0.85), (5.6, 0.9), (6.8, 0.9))): k.rock(r, (s * (1.75 + 0.12 * (i % 2)), y, 8.2), scale=(0.9, 1.1, 1.0), paint=ROCK if (i + s) % 3 else MOSS, sink=0.3)
        k.rock(0.8, (s * 2.25, 1.3, 4.5), scale=(0.9, 1.0, 1.0), paint=ROCK, sink=0.3); k.rock(0.55, (s * 2.1, 0.75, 4.3), paint=MOSS, sink=0.3)
    sheet(k, [(7.7, 8.66), (5.6, 8.6), (3.4, 8.54), (2.75, 8.38), (2.4, 7.9), (2.2, 6.6), (2.0, 4.6)], [1.5, 2.1, 2.5, 2.6, 2.6, 2.7, 2.9], WATER)
    sheet(k, [(2.9, 4.94), (1.3, 4.9), (0.65, 4.72), (0.3, 4.2), (0.1, 2.6), (-0.1, 0.0)], [3.0, 3.2, 3.3, 3.3, 3.5, 3.8], WATER)
    for i in range(6): k.ball(0.32 + (i % 3) * 0.1, (-1.15 + i * 0.46, 1.62, 4.9), scale=(1, 0.8, 0.55), paint=FOAM)
    pool(k, 0, -1.4, 5.6, 3.4, WATER, n=20)
    for i in range(9): a = math.pi * i / 8; k.ball(0.5 + (i % 3) * 0.14, (math.cos(a) * 2.2, -0.2 - math.sin(a) * 0.8, 0.05), scale=(1, 1, 0.6), paint=FOAM)
    for i in range(13): a = math.pi * (0.95 + 1.1 * i / 12); k.rock(0.5 + (i * 5 % 4) * 0.12, (math.cos(a) * 5.8, -1.4 + math.sin(a) * 3.5, 0), scale=(1.3, 1, 0.75), paint=ROCK if i % 3 else MOSS)
    k.tube([(-4.0, -4.6, 0.7), (-0.4, -4.8, 0.95), (3.6, -4.3, 0.75)], [0.42, 0.38, 0.28], LOGP, n=8); k.tube([(1.0, -4.7, 1.1), (1.5, -4.9, 2.1)], [0.14, 0.03], LOGP, n=5)
    for x, y in ((-6.4, -1.6), (6.2, -2.2)): reeds(k, x, y)
    k.export(OUT)


def homestead():
    """A farmstead long left: a fieldstone cottage with half its thatch fallen in, a stone well with a crooked roof, a
    broken cart, a fence, a scarecrow over a gone-to-seed patch."""
    k = Kit('lm_homestead', seed=1404)
    TH = Paint('#8a7240', top='#b0985a', dark=0.55, blotch=0.45, var='#6a5a30', freq=2.0); FS = Paint('#8c8270', top='#aea48e', dark=0.45, blotch=0.4, var='#706a58')
    for x, y, w, d, h in ((-1.6, 1.0, 6.0, 0.5, 2.6), (-1.6, 4.6, 6.0, 0.5, 2.7), (-4.4, 2.8, 0.5, 4.0, 2.8), (1.2, 2.8, 0.5, 4.0, 1.7)): k.box((w, d, h), (x, y, 0), paint=FS, jitter=0.05)
    for i in range(3): k.box((0.45, 4.0 * (0.74 - i * 0.3), 0.75), (-4.4, 2.8, 2.7 + i * 0.75), paint=FS)
    k.box((4.0, 2.7, 0.28), (-2.8, 1.75, 2.75), rot=(42, 0, 0), paint=TH) ; k.box((3.0, 2.7, 0.28), (-3.3, 3.85, 2.75), rot=(-42, 0, 0), paint=TH)
    st = k.mark(); k.box((2.2, 2.4, 0.26), (0, 0, 0), paint=TH, jitter=0.1); k.group(st, (0.4, 2.6, 0.7), (16, 34, 10))
    for x in (-0.6, 0.5): k.tube([(x, 0.9, 2.5), (x + 0.1, 2.8, 4.4), (x + 0.1, 3.6, 3.7)], 0.1, WOOD_D, n=5)
    k.box((1.1, 0.16, 1.9), (-1.8, 0.7, 0), paint=HOLE); k.box((1.0, 0.1, 1.8), (-0.9, 0.3, 0), rot=(0, 0, 55), paint=WOOD); k.box((0.7, 0.16, 0.7), (-3.4, 0.7, 1.1), paint=HOLE); k.box((0.9, 0.9, 4.6), (-4.9, 4.2, 0), paint=STONE)
    for i in range(9): a = i / 9 * math.tau; k.rock(0.36, (4.6 + math.cos(a) * 0.95, 0.4 + math.sin(a) * 0.95, 0.2), scale=(1.1, 1, 1.1), paint=STONE); k.rock(0.34, (4.6 + math.cos(a + 0.3) * 0.95, 0.4 + math.sin(a + 0.3) * 0.95, 0.65), paint=STONE)
    k.disc(0.75, (4.6, 0.4, 0.5), n=10, paint=HOLE)
    for s in (-1, 1): k.box((0.16, 0.16, 2.5), (4.6 + s * 0.95, 0.4, 0), rot=(0, 4, 0), paint=WOOD_D)
    gable(k, 4.75, 0.4, 2.45, 2.2, 1.6, 0.8, WOOD_D)
    k.box((2.0, 1.1, 0.16), (3.0, -3.2, 0.6), rot=(0, 18, 20), paint=WOOD); k.cyl(0.62, 0.62, 0.12, (2.2, -3.9, 0.62), rot=(90, 0, 20), n=10, paint=WOOD_D); k.cyl(0.62, 0.62, 0.12, (4.4, -2.2, 0.08), n=10, paint=WOOD_D)
    k.cyl(0.08, 0.07, 2.4, (-4.6, -3.2, 0), n=5, paint=WOOD_D); k.box((1.9, 0.1, 0.1), (-4.6, -3.2, 1.7), rot=(0, 5, 0), paint=WOOD_D); k.box((0.8, 0.3, 1.0), (-4.6, -3.2, 1.0), paint=RED, taper=0.8, jitter=0.06); k.ball(0.3, (-4.6, -3.2, 2.45), paint=CANVAS, sub=2); k.cyl(0.5, 0.5, 0.06, (-4.6, -3.2, 2.62), n=9, paint=TH); k.cyl(0.3, 0.12, 0.45, (-4.6, -3.2, 2.66), n=8, paint=TH)
    for i in range(6): k.box((0.12, 0.12, 1.1), (-7.0 + i * 1.0, -4.8 + (i % 2) * 0.1, 0), rot=((i * 7 % 5 - 2) * 4, 0, 0), paint=WOOD_D)
    for x in (-6.5, -4.5, -2.6): k.box((1.9, 0.08, 0.12), (x, -4.8, 0.7), rot=(0, (x + 4.5) * 2, 0), paint=WOOD)
    rubble(k, 8, 0.6, 3.0, -0.4, 5.0, FS, 0.25); k.box((1.0, 0.2, 2.2), (-3.0, 0.66, 0), paint=IVY, taper=0.4, jitter=0.15)
    k.export(OUT)


def tunnelgate():
    """A dwarven road tunnel (Coldridge Pass, the outposts): a squared stone portal in a snowy bank, iron-bound doors
    folded back, a shield over the arch, lamp posts, a barrier pole and a watchman's fire."""
    k = Kit('lm_tunnel_gate', seed=1405)
    for x, y, r, h in ((-6.4, 3.4, 3.0, 5.2), (-2.6, 5.0, 3.4, 7.6), (2.6, 5.0, 3.4, 7.8), (6.4, 3.4, 3.0, 5.4)): k.rock(r, (x, y, 0), scale=(1.15, 0.95, h / r / 1.1), paint=ROCK, sub=2, rough=0.24, sink=0.4); k.ball(r * 0.62, (x, y - 0.1, h * 0.92), scale=(1.4, 1.2, 0.36), paint=SNOW, sub=2, jitter=0.2)
    k.box((7.4, 2.4, 5.6), (0, 2.2, 0), paint=KEEPS, bevel=0.1, taper=0.94); k.box((7.6, 2.8, 0.6), (0, 2.2, 5.5), paint=KEEPD, bevel=0.06); k.box((7.2, 2.4, 0.22), (0, 2.2, 6.1), paint=SNOW)
    doorway(k, 0, 0.8, 3.4, 2.5); arch(k, 0, 0.6, 2.5, 1.7, 0.9, 0.55, KEEPD, n=9)
    for s in (-1, 1):
        k.box((1.0, 1.2, 4.2), (s * 2.7, 0.7, 0), paint=KEEPD, bevel=0.06, taper=0.88); k.box((1.1, 1.3, 0.25), (s * 2.65, 0.7, 4.2), paint=BRASS)
        st = k.mark(); k.box((1.7, 0.22, 3.4), (s * 0.85, 0, 0), paint=WOOD)
        for z in (0.5, 1.7, 2.9): k.box((1.74, 0.28, 0.2), (s * 0.85, 0, z), paint=IRON)
        k.group(st, (s * 1.75, 0.5, 0), (0, 0, -s * 62))
        k.cyl(0.13, 0.1, 3.2, (s * 3.6, -3.4, 0), n=6, paint=IRON); k.cyl(0.24, 0.24, 0.5, (s * 3.6, -3.4, 3.2), n=6, paint=LAMP); k.cyl(0.36, 0.02, 0.35, (s * 3.6, -3.4, 3.7), n=6, paint=IRON)
    k.cyl(0.85, 0.85, 0.24, (0, 0.95, 4.95), rot=(90, 0, 0), n=8, paint=BRASS); k.cyl(0.66, 0.66, 0.3, (0, 0.95, 4.95), rot=(90, 0, 0), n=8, paint=Paint('#2a4a8a', top='#3a5aa0', dark=0.6, blotch=0.2)); k.box((0.18, 0.1, 0.8), (0, 0.6, 4.5), paint=BRASS); k.box((0.6, 0.1, 0.28), (0, 0.6, 5.1), paint=BRASS)
    k.cyl(0.2, 0.18, 1.3, (-2.4, -2.4, 0), n=7, paint=WOOD_D); k.tube([(-2.8, -2.4, 1.0), (2.0, -2.4, 2.4)], [0.13, 0.08], RED, n=6); fire(k, 5.4, -1.6, 0.7)
    barrel(k, 4.6, -0.4); barrel(k, 5.4, -0.2); k.cyl(0.36, 0.36, 0.95, (4.9, 0.0, 0.95), n=10, paint=WOOD)
    k.export(OUT)


def cabin():
    """A mountain cabin (Brewnall, Misty Pine Refuge): stacked round logs under a deep snowy roof, a stone chimney, a
    porch with kegs, firewood, skis by the door, a sledge."""
    k = Kit('lm_mountain_cabin', seed=1406)
    k.box((6.6, 5.0, 0.5), (0, 2.0, 0), paint=STONE)
    for i in range(6):
        z = 0.5 + i * 0.44
        for s in (-1, 1): k.cyl(0.24, 0.24, 6.6, (-3.3, 2.0 + s * 2.1, z + 0.22), rot=(0, 90, 0), n=6, paint=LOGP); k.cyl(0.24, 0.24, 5.0, (s * 2.9, 4.5, z + 0.44), rot=(90, 0, 0), n=6, paint=LOGP)
    for sx in (-1, 1):
        for i in range(3): k.box((0.22, 4.2 * (0.72 - i * 0.31), 0.8), (sx * 2.9, 2.0, 3.2 + i * 0.75), paint=WOOD)
    gable(k, 0, 2.0, 3.2, 6.8, 5.0, 2.4, WOOD_D); gable(k, 0, 2.0, 3.38, 6.6, 4.8, 2.4, SNOW)
    k.box((1.1, 1.1, 6.6), (3.5, 3.0, 0), paint=STONE, taper=0.8); k.box((1.1, 1.1, 0.2), (3.5, 3.0, 6.6), paint=SNOW)
    k.box((6.4, 1.7, 0.36), (0, -1.0, 0), paint=WOOD)
    for x in (-3.0, 3.0): k.cyl(0.14, 0.13, 2.6, (x, -1.6, 0.3), n=6, paint=WOOD_D)
    k.box((6.8, 2.3, 0.18), (0, -1.0, 2.9), rot=(16, 0, 0), paint=WOOD_D); k.box((6.7, 2.2, 0.2), (0, -1.0, 3.06), rot=(16, 0, 0), paint=SNOW)
    k.box((1.1, 0.2, 2.0), (-0.4, -0.38, 0.4), paint=WOOD); k.cyl(0.09, 0.09, 0.1, (0.0, -0.46, 1.4), rot=(90, 0, 0), n=6, paint=BRASS)
    for x in (-2.0, 1.4): k.box((0.9, 0.14, 0.8), (x, -0.38, 1.3), paint=LAMP); k.box((0.08, 0.18, 0.8), (x, -0.4, 1.3), paint=WOOD_D)
    for x, z in ((1.7, 0), (2.5, 0), (2.1, 0.62)): k.cyl(0.36, 0.36, 0.8, (x, -0.9, 0.72 + z), rot=(90, 0, 0), n=9, paint=WOOD); k.cyl(0.08, 0.06, 0.2, (x, -1.65, 0.6 + z), rot=(90, 0, 0), n=5, paint=BRASS)
    for i in range(9): k.cyl(0.2, 0.2, 1.3, (-4.8 + (i % 4) * 0.42 + (i // 4) * 0.2, 1.4, 0.2 + (i // 4) * 0.36), rot=(90, 0, 0), n=6, paint=LOGP)
    for i in range(2): k.box((0.14, 0.05, 2.2), (0.4 + i * 0.24, -0.6, 0.36), rot=(-7, 0, 0), paint=RED)
    k.box((1.7, 0.8, 0.1), (-4.0, -3.0, 0.45), rot=(0, 0, 24), paint=WOOD)
    for s in (-1, 1): st = k.mark(); k.tube([(-1.2, s * 0.36, 0.1), (0.9, s * 0.36, 0.1), (1.35, s * 0.36, 0.5)], 0.06, IRON, n=4); k.group(st, (-4.0, -3.0, 0), (0, 0, 24))
    k.export(OUT)


def trollruin():
    """One of Stranglethorn's smaller ruins: a cracked stepped terrace, two leaning pillars with stone skull caps, a snake
    head altar with a green fire, a broken wall with a carved face, vines over all of it."""
    k = Kit('lm_troll_ruin', seed=1407)
    G = Paint('#60d060', dark=1.0, glow=('#30b050', 0.6)); T2 = Paint('#2a7a78', top='#46a09a', dark=0.45, blotch=0.35)
    for i in range(3): k.box((10.0 - i * 2.2, 7.4 - i * 1.7, 0.6), (0, 2.0 + i * 0.3, i * 0.6), paint=TIER if i % 2 else TIER_D, bevel=0.08, jitter=0.05)
    for i in range(3): k.box((2.6, 0.55, 0.6 * (3 - i) - 0.2), (0, -0.4 - (i) * 0.5 - 0.6 * 0 , 0), paint=TROLL_D)
    for i, h in enumerate((2.6, 4.2, 4.6, 3.6, 1.6)): k.box((1.5, 0.9, h), (-3.0 + i * 1.5, 4.4, 1.2), paint=TIER, jitter=0.08)
    k.box((2.2, 0.5, 2.4), (0, 3.9, 2.6), paint=TIER_D, bevel=0.12); k.box((2.4, 0.4, 0.4), (0, 3.7, 4.4), paint=T2)
    for s in (-1, 1): k.box((0.55, 0.14, 0.4), (s * 0.55, 3.62, 3.85), paint=HOLE); k.cyl(0.14, 0.0, 0.9, (s * 0.6, 3.6, 2.9), n=5, paint=Paint('#c4b088', top='#f2e8cc', dark=0.4))
    k.box((1.3, 0.14, 0.3), (0, 3.62, 3.0), paint=HOLE); k.box((0.45, 0.4, 0.8), (0, 3.5, 3.2), paint=TIER_D, taper=0.6)
    for s, h, l in ((-1, 5.6, 7), (1, 3.6, -12)):
        st = k.mark(); k.cyl(0.75, 0.62, h, (0, 0, 0), n=9, paint=TIER, rings=2, jitter=0.05); k.cyl(0.85, 0.85, 0.35, (0, 0, h * 0.5), n=9, paint=T2)
        if s < 0: k.box((1.4, 1.4, 1.2), (0, 0, h), paint=TIER_D, bevel=0.14); [k.box((0.32, 0.1, 0.34), (q * 0.36, -0.72, h + 0.55), paint=HOLE) for q in (-1, 1)]
        k.group(st, (s * 4.4, -0.6, 0), (0, l, 0))
    k.box((1.4, 1.4, 1.2), (6.6, -2.4, -0.1), rot=(18, 40, 30), paint=TIER_D, bevel=0.14); k.cyl(0.62, 0.6, 1.8, (5.4, -3.0, 0.5), rot=(0, 92, 40), n=9, paint=TIER)
    k.tube([(0, 2.6, 1.6), (0, 2.2, 2.4), (0, 1.4, 2.6), (0, 0.9, 2.3)], [0.55, 0.5, 0.5, 0.35], T2, n=8); k.cyl(0.8, 0.6, 0.5, (0, 0.7, 1.2), n=8, paint=TROLL_D); k.cyl(0.4, 0.0, 0.8, (0, 0.7, 1.65), n=6, paint=G)
    for q in (-1, 1): k.ball(0.1, (q * 0.3, 1.0, 2.7), paint=G)
    for x, y, z, l in ((-2.6, 3.86, 4.6, 2.6), (1.8, 3.86, 4.4, 2.0), (-3.6, -1.7, 0.6, 0.6), (3.4, 3.86, 3.4, 1.6)): k.box((0.8, 0.18, l), (x, y, z - l), paint=IVY, taper=1.4, jitter=0.15)
    rubble(k, 8, -6, 4, -4.2, -1.8, TIER_D, 0.35)
    k.export(OUT)


def overlook():
    """A lookout crag: a tongue of rock thrust up over the country, steps cut up it, a ruined watch wall and a signal beacon
    on its point, a torn pennant."""
    k = Kit('lm_overlook', seed=1408)
    for x, y, r, h in ((3.6, 4.0, 3.2, 3.6), (0.6, 3.2, 3.4, 4.6), (-2.6, 2.2, 3.0, 5.6), (-5.0, 1.0, 2.5, 6.6)): k.rock(r, (x, y, 0), scale=(1.15, 1, h / r / 1.1), paint=ROCK, sub=2, rough=0.22, sink=0.4)
    k.cyl(2.7, 2.5, 0.6, (-4.6, 1.2, 5.9), n=9, paint=ROCK, jitter=0.25)
    for i in range(7): a = math.radians(70 + i * 40); h = (1.9, 2.4, 1.0, 0.5, 1.4, 2.6, 1.6)[i]; k.box((1.2, 0.55, h), (-4.6 + math.cos(a) * 2.0, 1.2 + math.sin(a) * 2.0, 6.4), rot=(0, 0, math.degrees(a) + 90), paint=KEEPS, jitter=0.08)
    k.cyl(0.5, 0.8, 0.7, (-4.6, 1.2, 6.5), n=8, paint=IRON); k.cyl(0.6, 0.0, 1.5, (-4.6, 1.2, 7.1), n=6, paint=Paint('#ff8a20', dark=1.0, glow=('#ff7010', 1.2)))
    k.cyl(0.09, 0.07, 4.0, (-3.0, 2.4, 6.2), n=5, paint=WOOD_D); k.plane((1.7, 0.9), (-2.1, 2.4, 9.6), rot=(90, 0, 0), paint=RED, sub=2, jitter=0.12)
    for i in range(9): t = i / 8; k.box((1.3, 0.8, 0.5), (4.6 - t * 7.0, -0.4 - math.sin(t * 2.6) * 1.0, 0.1 + t * 5.0), rot=(0, 0, -t * 30), paint=KEEPD); k.box((1.2, 0.7, 0.1 + t * 5.0), (4.6 - t * 7.0, -0.1 - math.sin(t * 2.6) * 0.9, 0), paint=ROCK, jitter=0.12)
    rubble(k, 9, -7, 6, -3.6, -1.6, ROCK, 0.4)
    k.export(OUT)


PIECES = {'boatlanding': boatlanding, 'elfpool': elfpool, 'waterfall': waterfall, 'homestead': homestead, 'tunnelgate': tunnelgate,
          'cabin': cabin, 'trollruin': trollruin, 'overlook': overlook}
if __name__ == '__main__': build(PIECES)
