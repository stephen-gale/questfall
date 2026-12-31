# Builds the borer worms (models/borer source GLB) in Blender, headless: the old world's burrowing worm, reared up out
# of its hole with the back half of its body trailing along the ground.
#
# Neither pack has one (KayKit has no worm; Quaternius's snake is a thin tube with no neck to rear), so this is new
# geometry on a small rig of its own: two bones back along the tail, five up the reared body to the head, and a jaw,
# with its own five clips. The elementals' kit (scripts/blender/elemkit.py) makes the parts, the bake and the materials.
#
# What makes it read at phone distance (reference brief: mobs/borer/reference-brief.md on the models branch; eight of
# the census's nine pictures share this one look):
#   - an L with an S in it: the tail flat along the ground, the body rearing straight up, leaning back, the head forward;
#   - a broad pale belly of seven or so overlapping plates up the whole front, a dark, blotched, jagged-edged back;
#   - the tail closely ringed, tapering to a blunt end;
#   - a small hooked, beaked face with a fierce amber eye, under a big pointed cowl of shell that rises behind it;
#   - two shell flaps on stalks at the cheeks, like mandibles.
#
#   python scripts/blender/borer.py <out dir> [borer | jormungar | sandworm]
#
# `sandworm` is Outland's (WoW's `sandworm`: Marauding Crust Burster, Greater Crust Burster, Nethermine Burster, Bone Crawler): planted in the ground with no
# tail, a breastplate of great keeled plates down the front, a smooth lapped back, a parrot's beak agape with a hooked jaw, a ruff of shell with one horn, and
# four pairs of jointed feelers down the neck, two of them with ragged webs.
#
# Writes <out>/<form>.glb (Idle, Crawl, Strike, Hit, Death), <out>/borer.blend, <out>/borer_texture.png (slate and lilac)
# and the other palettes on the same layout: borer-teal, borer-red and borer-green (_texture.png).
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np
from mathutils import Vector, Quaternion
import elemkit as ek
from elemkit import Part, tongue, ellipsoid, bake, materials, save_tex, fbm, rgb, mix, ss, tris, family, blob, to_mesh
from dragonkit import Poser

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = os.path.abspath(args[0]); FORM = args[1] if len(args) > 1 else 'borer'
JOR = FORM == 'jormungar'        # Northrend's: far longer and flatter, a maned back, crystal teeth down both flanks and a great maw between crystal hooks
SAND = FORM == 'sandworm'
os.makedirs(OUT, exist_ok=True)
V = lambda *a: Vector(a[0]) if len(a) == 1 else Vector(a)
rad = math.radians
HIDE, SHELL, MOUTH, EYE, PUPIL, HEAD, TOOTH, MANE = 1, 2, 3, 4, 5, 6, 7, 8

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
ek.scene = scene; ek.OUT = OUT

# ---------------------------------------------------------------- the spine (front -Y, up Z, origin on the ground)
# (y, z, radius) from the tail's end to the neck, smoothed through.
KEYS = [(2.02, 0.2, 0.13), (1.75, 0.22, 0.2), (1.3, 0.27, 0.26), (0.8, 0.31, 0.31), (0.32, 0.36, 0.36), (-0.08, 0.5, 0.42), (-0.32, 0.86, 0.44),
        (-0.32, 1.28, 0.42), (-0.12, 1.68, 0.38), (0.06, 2.06, 0.34), (0.06, 2.4, 0.3), (-0.12, 2.68, 0.27), (-0.34, 2.82, 0.25)]

if JOR: KEYS = [(3.3, 0.1, 0.07), (2.9, 0.16, 0.13), (2.3, 0.2, 0.18), (1.6, 0.24, 0.23), (0.9, 0.28, 0.27), (0.3, 0.34, 0.31), (-0.14, 0.5, 0.35), (-0.4, 0.92, 0.37),
                (-0.36, 1.4, 0.35), (-0.1, 1.84, 0.32), (0.14, 2.22, 0.3), (0.18, 2.58, 0.28), (-0.02, 2.88, 0.28), (-0.3, 3.0, 0.27)]


if SAND: KEYS = [(0.0, -0.55, 0.5), (0.0, -0.3, 0.56), (0.0, 0.0, 0.58), (-0.05, 0.5, 0.51), (-0.07, 0.95, 0.45), (0.02, 1.36, 0.385), (0.15, 1.74, 0.335), (0.22, 2.08, 0.31), (0.17, 2.4, 0.31), (0.0, 2.62, 0.3)]


def catmull(P, n):
    out = []
    Q = [P[0]] + P + [P[-1]]
    for i in range(1, len(Q) - 2):
        a, b, c, d = (np.array(x, float) for x in Q[i - 1:i + 3])
        for k in range(n):
            t = k / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [np.array(P[-1], float)])


FINE = catmull(KEYS, 24)
ARC = np.concatenate([[0], np.cumsum(np.hypot(np.diff(FINE[:, 0]), np.diff(FINE[:, 1])))]); LEN = ARC[-1]
def at(u):
    s = u * LEN; return tuple(float(np.interp(s, ARC, FINE[:, k])) for k in range(3))
def sp(u): y, z, _ = at(u); return V(0, y, z)
def tangent(u): return (sp(min(1, u + 0.01)) - sp(max(0, u - 0.01))).normalized()
def u_near(p):
    d = np.hypot(FINE[:, 0] - p[1], FINE[:, 1] - p[2]); return float(ARC[int(d.argmin())] / LEN)
UB = u_near((0, -0.08, 0.5)) if not SAND else u_near((0, 0, -0.02))                       # where the tail turns up into the reared body
print('length', LEN, 'bend at', UB)
TAILN, BELLYN = (18, 9) if JOR else (13, 7)                              # rings round the tail, plates up the belly


def plate(f): return 1.0 + 0.10 * f ** 1.5 - 0.02   # an overlapping plate: it swells to its lip, then steps in


SIDES, NR = 22, 104


def build_body():
    p = Part('Borer_Body'); verts, faces, gs, us = [], [], [], []
    ub = [i / NR for i in range(NR + 1)]
    for u in ub:
        c, t = sp(u), tangent(u); r = at(u)[2]
        side = V(1, 0, 0); front = side.cross(t).normalized()          # toward the belly: down on the tail, forward when reared
        if u < 0.02: r *= math.sqrt(max(0.05, u / 0.02))
        for k in range(SIDES):
            a = 2 * math.pi * k / SIDES; ca, sa = math.cos(a), math.sin(a)   # a = 0 at the belly's middle
            if u < UB:
                f = (u / UB * TAILN) % 1.0; m = 0.95 + 0.07 * math.sin(math.pi * f) ** 0.5; g = math.sin(math.pi * f)
            else:
                f = 1 - ((u - UB) / (1 - UB) * BELLYN) % 1.0            # each plate's lip at its lower edge
                fb = 1 - ((u - UB) / (1 - UB) * BELLYN * 1.6) % 1.0
                bel = max(0.0, min(1.0, (ca + 0.1) / 0.45))
                m = plate(f) * bel + plate(fb) * (1 - bel); g = f * bel + fb * (1 - bel)
            rx, rf = r * (1.32 if JOR else 1.04), r * ((0.9 if ca > 0 else 1.0) if not JOR else 0.74)
            if u < UB and ca > 0: rf = r * 0.62                          # (flat on the ground)
            if SAND and u >= UB:
                uu = min(1.0, u + (0.035 * abs(sa) if ca > -0.05 else -0.012 * ca) * min(1, (1 - u) / 0.08)); c, t = sp(uu), tangent(uu); r = at(uu)[2]; front = side.cross(t).normalized()
                w = (u - UB) / (1 - UB); fr = max(0.0, min(1.0, (ca + 0.02) / 0.1)); q = w ** 1.25 * 6.0     # the breastplates' lips dip to a point on the keel
                f = 1 - q % 1.0; fb = 1 - (w ** 1.1 * 7.5) % 1.0
                mf = (0.94 + 0.17 * f ** 1.3) * (1.0 + 0.10 * max(0, ca) ** 10) * (1.04 + 0.08 * max(0, 1 - abs(ca - 0.12) / 0.2)); mb_ = (0.86 + 0.10 * fb ** 1.4) * (1 - 0.05 * w)
                m = mf * fr + mb_ * (1 - fr); g = f * fr + fb * (1 - fr); rx, rf = r * 0.98, r * 0.94
            verts.append(c + side * sa * rx * m + front * ca * rf * m); gs.append(g); us.append(u)
    for i in range(NR):
        for k in range(SIDES):
            a, b = i * SIDES + k, i * SIDES + (k + 1) % SIDES; faces.append((a, b, b + SIDES, a + SIDES))
    n = len(verts); verts += [sp(0) - tangent(0) * 0.03, sp(1.0) + tangent(1.0) * 0.05]; gs += [0.5, 0.5]
    for k in range(SIDES):
        faces.append(((k + 1) % SIDES, k, n)); b = NR * SIDES; faces.append((b + k, b + (k + 1) % SIDES, n + 1))
    p.add(verts, faces, HIDE, gs, None)
    return p.build()


body = build_body()

# ---------------------------------------------------------------- the head: a hooked, beaked face
HC = V(0, -0.46, 2.84) if not JOR else V(0, -0.52, 3.02)                             # the skull's middle
if SAND: HC = V(0, -0.22, 2.74)
HF = V(0, -0.93, -0.36).normalized(); HU = V(0, -0.36, 0.93).normalized(); X = V(1, 0, 0)
def hp(f, x, u): return HC + HF * f + X * x + HU * u
HQ = V(0, 1, 0).rotation_difference(HF)


def tag(o, pid, bone, g=0.5):
    for k in ('pid', 'grad'):   # (a remeshed blob comes with its own, all hide: ours replace them)
        if SAND and k in o.data.attributes: o.data.attributes.remove(o.data.attributes[k])
    for k, v in (('pid', pid), ('grad', g)):   # (one at a time: adding a second attribute moves the first)
        o.data.attributes.new(k, 'FLOAT', 'POINT').data.foreach_set('value', [float(v)] * len(o.data.vertices))
    ek.rigid(o, bone); return o


if JOR:
    # A broad flat hood of a head over a round pit of a mouth, two pairs of crystal hooks reaching round it.
    mb, mo = family('BorerHead', 0.035)
    blob(mb, hp(-0.05, 0, 0.06), 0.33, 1.35, 1.15, 0.8, rot=HQ); blob(mb, hp(0.2, 0, 0.12), 0.27, 1.25, 1.15, 0.6, rot=HQ); blob(mb, hp(0.42, 0, 0.1), 0.17, 1.35, 1.0, 0.6, rot=HQ)
    for s in (1, -1): blob(mb, hp(0.08, 0.33 * s, -0.02), 0.19, 1.1, 1.2, 0.95, rot=HQ); blob(mb, hp(0.3, 0.22 * s, 0.2), 0.09, 1.0, 1.8, 0.8, rot=HQ)
    blob(mb, hp(0.42, 0, -0.14), 0.27, 1.1, 1.5, 0.8, rot=HQ, neg=True, stiff=3)
    head = tag(to_mesh(mo, 'Borer_Head', voxel=0.022, ratio=0.1, smooth_it=3), HEAD, 'head')
    mb, mo = family('BorerJaw', 0.03)
    for s in (1, 0, -1): blob(mb, hp(0.02, 0.14 * s, -0.24), 0.15, 1.2, 1.2, 0.8, rot=HQ); blob(mb, hp(0.26, 0.09 * s, -0.31), 0.11, 1.1, 1.5, 0.7, rot=HQ)
    jaw = tag(to_mesh(mo, 'Borer_Jaw', voxel=0.02, ratio=0.1, smooth_it=4), HEAD, 'jaw')
    tree = ek.surface([head]); btree = ek.surface([body]); bits, shell = Part('Borer_Bits'), Part('Borer_Shell'); T = lambda p, d, L, w, pid, bone, part=shell, **k: tongue(part, p, d, L, w, pid, bone, **{'sides': 5, 'rings': 5, **k})
    ellipsoid(bits, hp(0.14, 0, -0.11), (0.27, 0.26, 0.13), MOUTH, 'head', rot=HQ, seg=14, rings=8)
    for k in range(9):       # teeth round the pit
        a = (k - 4) / 4; T(hp(0.44 - 0.16 * a * a, 0.27 * a, -0.0), -HU * 0.9 - HF * 0.2 - X * a * 0.3, 0.13 - 0.03 * (k % 2), 0.025, TOOTH, 'head', bits, rings=4, profile=lambda t: 1 - t); T(hp(0.36 - 0.14 * a * a, 0.18 * a, -0.26), HU * 0.9 - X * a * 0.3, 0.1, 0.022, TOOTH, 'jaw', bits, rings=4, profile=lambda t: 1 - t)
    hook = lambda t: (0.7 + 0.9 * t - 1.6 * t ** 2.2) if t < 1 else 0
    for s in (1, -1):
        loc, _ = ek.hit(tree, hp(0.36, 0.9 * s, 0.16), X * -s); ellipsoid(bits, loc, (0.03, 0.06, 0.035), EYE, 'head', rot=HQ, seg=9, rings=6); ellipsoid(bits, loc + X * s * 0.02 + HF * 0.015, (0.018, 0.015, 0.03), PUPIL, 'head', rot=HQ, seg=6, rings=5)
        T(hp(0.02, 0.42 * s, -0.06), X * s * 1.0 + HF * 0.35 - HU * 0.1, 1.1, 0.19, SHELL, 'head', sides=6, rings=8, flat=0.6, bend=HF * 1.0 - X * s * 0.85, bendk=2.0, profile=hook)        # the great hooks
        T(hp(0.22, 0.27 * s, 0.17), X * s * 0.7 + HF * 0.8 + HU * 0.15, 0.78, 0.13, SHELL, 'head', sides=6, rings=7, flat=0.6, bend=HF * 0.6 - X * s * 0.8 - HU * 0.6, bendk=1.4, profile=hook)      # the lesser pair above
        T(hp(-0.1, 0.36 * s, -0.12), X * s * 0.9 - HU * 0.6, 0.5, 0.13, SHELL, 'head', profile=lambda t: 1 - t ** 1.5)
    UJ_ = [UB + (1 - UB) * k / 5 for k in range(6)]; own = lambda u: 'tail1' if u < UB * 0.5 else 'tail0' if u < UB else f'sp{min(4, int((u - UB) / (1 - UB) * 5))}'
    for k in range(20):      # crystal teeth down either flank
        u = 0.05 + 0.9 * k / 19; c, t = sp(u), tangent(u); r = at(u)[2]; b = X.cross(t).normalized()
        for s in (1, -1): T(c + X * s * r * 1.2, X * s * 1.0 + t * (0.25 if u > UB else -0.5) + b * 0.12, 0.2 + 0.55 * r, 0.06 + 0.22 * r, SHELL, own(u), sides=4, rings=4, flat=0.55, profile=lambda t: (0.65 + 0.8 * t if t < 0.35 else 0.93 * (1 - t) / 0.65 ))
    for k in range(38):      # the mane, a double row of pale spines from the brow to the tail's end
        u = 0.03 + 0.95 * k / 37; c, t = sp(u), tangent(u); r = at(u)[2]; b = -X.cross(t).normalized()
        for s in (1, -1): T(c + b * r * 0.66 + X * s * r * (0.16 + 0.12 * (k % 2)), b * 1.0 - t * 0.55 + X * s * 0.28, 0.12 + 0.8 * r + 0.05 * (k % 3), 0.035 + 0.07 * r, MANE, own(u), flat=0.45, rings=4, profile=lambda t: 1 - t ** 1.6)
    for k in range(7):
        a = (k - 3) / 3
        for j in range(3): loc, n = ek.hit(tree, hp(0.3 - 0.2 * j - 0.1 * abs(a), 0.27 * a, 1.0), -HU); loc and T(loc - n * 0.02, HU * 0.9 - HF * 0.7 + X * a * 0.5, 0.26 + 0.05 * j, 0.05, MANE, 'head', flat=0.45, rings=4, profile=lambda t: 1 - t ** 1.6)
    bits, shell = bits.build(), shell.build()
elif SAND:
    mb, mo = family('BorerHead', 0.028)
    blob(mb, hp(-0.12, 0, 0.03), 0.31, 1.0, 1.15, 0.95, rot=HQ); blob(mb, hp(0.12, 0, 0.09), 0.23, 1.05, 1.3, 0.8, rot=HQ); blob(mb, hp(0.36, 0, 0.09), 0.16, 0.95, 1.4, 0.8, rot=HQ)
    blob(mb, hp(0.53, 0, 0.01), 0.09, 0.8, 1.1, 1.3, rot=HQ); blob(mb, hp(0.58, 0, -0.09), 0.05, 0.7, 0.9, 1.7, rot=HQ)
    for s in (1, -1): blob(mb, hp(0.16, 0.18 * s, 0.17), 0.085, 0.9, 2.3, 0.7, rot=HQ); blob(mb, hp(0.0, 0.21 * s, -0.06), 0.14, 1, 1.3, 1, rot=HQ)
    head = tag(to_mesh(mo, 'Borer_Head', voxel=0.02, ratio=0.09, smooth_it=3), HEAD, 'head')
    JD = HF * 0.86 - HU * 0.51                                     # the jaw hangs open, its tip hooked up
    jp = lambda f, x, u: hp(-0.02, x, -0.2) + JD * f + HU * u
    mb, mo = family('BorerJaw', 0.026)
    blob(mb, jp(0.02, 0, 0), 0.14, 1.25, 1.2, 0.75, rot=HQ); blob(mb, jp(0.22, 0, -0.01), 0.105, 1.15, 1.6, 0.65, rot=HQ); blob(mb, jp(0.4, 0, 0.0), 0.075, 0.9, 1.4, 0.85, rot=HQ); blob(mb, jp(0.5, 0, 0.07), 0.045, 0.75, 0.9, 1.9, rot=HQ)
    jaw = tag(to_mesh(mo, 'Borer_Jaw', voxel=0.018, ratio=0.1, smooth_it=3), HEAD, 'jaw')
    tree = ek.surface([head]); bits, shell = Part('Borer_Bits'), Part('Borer_Shell')
    T = lambda p, d, L, w, pid, bone, part=shell, **k: tongue(part, p, d, L, w, pid, bone, **{'sides': 6, 'rings': 5, **k})
    ellipsoid(bits, hp(0.14, 0, -0.1), (0.15, 0.34, 0.055), MOUTH, 'head', rot=HQ, seg=10, rings=6); ellipsoid(bits, jp(0.18, 0, 0.05), (0.1, 0.24, 0.04), MOUTH, 'jaw', rot=HQ, seg=10, rings=6)
    T(jp(0.1, 0, 0.07), JD * 0.9 + HU * 0.35, 0.3, 0.05, MOUTH, 'jaw', bits, flat=0.5)
    for s in (1, -1):
        loc, _ = ek.hit(tree, hp(0.23, 0.8 * s, 0.065), X * -s); c = loc - X * s * 0.012
        ellipsoid(bits, c, (0.036, 0.07, 0.05), EYE, 'head', rot=HQ, seg=10, rings=6); ellipsoid(bits, c + X * s * 0.024 + HF * 0.02, (0.02, 0.018, 0.042), PUPIL, 'head', rot=HQ, seg=6, rings=5)
        for k in range(5): f = 0.16 + 0.08 * k; T(hp(f, (0.15 - 0.018 * k) * s, -0.03), -HU, 0.1 - 0.008 * k, 0.022, TOOTH, 'head', bits, sides=5, rings=4)
        for k in range(4): f = 0.16 + 0.075 * k; T(jp(f, (0.09 - 0.012 * k) * s, 0.04), HU, 0.075, 0.018, TOOTH, 'jaw', bits, sides=5, rings=4)

    def sheet(grid, bone, th=0.03, pid=SHELL):
        """A thick shell through a grid of points; its grade runs from the root row (0.15) to the lip (1)."""
        R_, C_ = len(grid), len(grid[0]); vs, fs, gs = [], [], []
        for sd in (0, 1):
            for i in range(R_):
                for j in range(C_):
                    a = grid[min(i + 1, R_ - 1)][j] - grid[max(i - 1, 0)][j]; b = grid[i][min(j + 1, C_ - 1)] - grid[i][max(j - 1, 0)]; n = a.cross(b); n = n.normalized() if n.length > 1e-9 else V(0, 0, 1)
                    vs.append(grid[i][j] - n * th * sd); gs.append((0.15 + 0.85 * i / (R_ - 1)) * (1 if not sd else 0.4))
        I = lambda sd, i, j: sd * R_ * C_ + i * C_ + j
        for i in range(R_ - 1):
            for j in range(C_ - 1): fs += [(I(0, i, j), I(0, i + 1, j), I(0, i + 1, j + 1), I(0, i, j + 1)), (I(1, i, j), I(1, i, j + 1), I(1, i + 1, j + 1), I(1, i + 1, j))]
            fs += [(I(0, i, 0), I(1, i, 0), I(1, i + 1, 0), I(0, i + 1, 0)), (I(0, i, C_ - 1), I(0, i + 1, C_ - 1), I(1, i + 1, C_ - 1), I(1, i, C_ - 1))]
        for j in range(C_ - 1): fs += [(I(0, 0, j), I(0, 0, j + 1), I(1, 0, j + 1), I(1, 0, j)), (I(0, R_ - 1, j), I(1, R_ - 1, j), I(1, R_ - 1, j + 1), I(0, R_ - 1, j + 1))]
        shell.add(vs, fs, pid, gs, bone)

    # The ruff: three great plates lapped over the skull and nape, each scalloped at its lip, the last running into the back.
    for f0, f1, wd, hu0, hu1, bn in ((0.24, -0.04, 0.37, 0.22, 0.34, 'head'), (0.02, -0.28, 0.42, 0.29, 0.38, 'head'), (-0.2, -0.64, 0.42, 0.32, 0.2, 'neck')):
        rows = []
        for i in range(4):
            t = i / 3; rows.append([hp(f0 + (f1 - f0) * t + 0.10 * abs(q) ** 2 - (0.05 * (abs(math.sin(q * 7.5)) - 0.5) if i == 3 else 0), wd * (0.86 + 0.16 * t) * math.sin(q * 1.75), (hu0 + (hu1 - hu0) * t) * math.cos(q * 1.75) + 0.02) for q in [j / 6 - 1 for j in range(13)]])
        sheet(rows, bn)
    T(hp(0.02, 0, 0.32), HU * 1.0 - HF * 0.25, 0.27, 0.085, SHELL, 'head', flat=0.8)
    for s in (1, -1): T(hp(-0.05, 0.4 * s, 0.13), X * s * 1.0 + HU * 0.45 - HF * 0.2, 0.17, 0.08, SHELL, 'head', flat=0.6)
    # The feelers: jointed, each out from the flank, up, and stabbing forward; the second and fourth pairs carry webs.
    own = lambda u: f'sp{max(0, min(4, int((u - UB) / (1 - UB) * 5)))}'
    for f, L, web in ((0.97, 1.45, 0), (0.86, 0.55, 1), (0.82, 1.15, 0), (0.71, 0.8, 0), (0.55, 0.62, 1)):
        u = UB + (1 - UB) * f; c = sp(u); rr = at(u)[2]; bn = own(u) if f < 0.95 else 'neck'
        for s in (1, -1):
            a = c + X * s * rr * 0.86 + V(0, 0.02 if web else -0.05, 0)
            if web:
                k1 = a + V(s * 0.2, 0.06, 0.18) * (L / 0.45); k2 = k1 + V(s * 0.05, 0.02, -0.62) * (L / 0.45)
                T(a, k1 - a, (k1 - a).length * 1.08, 0.06, SHELL, bn, profile=lambda t: 1 - 0.35 * t); ellipsoid(shell, k1, (0.045, 0.045, 0.045), SHELL, bn, seg=7, rings=5)
                T(k1, k2 - k1, (k2 - k1).length, 0.05, SHELL, bn, bend=V(-s * 0.06, 0, 0), profile=lambda t: 1 - t ** 1.6)
                b0, b1 = a + V(0, 0, 0.02), a + V(0, 0.02, -0.34) * (L / 0.45)
                sheet([[b0.lerp(k1, t) for t in (0, 0.33, 0.66, 1)], [b0.lerp(b1, 0.5).lerp(k1.lerp(k2, 0.4), t) for t in (0, 0.33, 0.66, 1)], [b1.lerp(k1.lerp(k2, 0.75), t) + V(0, 0, 0.09 * (j % 2)) for j, t in enumerate((0, 0.33, 0.66, 1))]], bn, th=0.015, pid=MANE)
            else:
                k1 = a + V(s * 0.22, -0.02, 0.16) * L; k2 = k1 + V(s * 0.1, -0.34, 0.12) * L; k3 = k2 + V(s * 0.04, -0.36, -0.1) * L
                for p0, p1, w0, pr in ((a, k1, 0.055, lambda t: 1 - 0.3 * t), (k1, k2, 0.045, lambda t: 0.8 + 0.3 * t), (k2, k3, 0.042, lambda t: 1 - t ** 1.4)): T(p0, p1 - p0, (p1 - p0).length * 1.05, w0 * (0.7 + 0.4 * L), SHELL, bn, profile=pr)
                for q in (k1, k2): ellipsoid(shell, q, (0.034 * (0.7 + 0.4 * L),) * 3, SHELL, bn, seg=7, rings=5)
    bits, shell = bits.build(), shell.build()
else:
    mb, mo = family('BorerHead', 0.03)
    blob(mb, hp(-0.02, 0, 0.0), 0.27, 1.0, 1.1, 0.95, rot=HQ)
    blob(mb, hp(0.2, 0, 0.05), 0.2, 0.95, 1.2, 0.85, rot=HQ)
    blob(mb, hp(0.38, 0, 0.0), 0.145, 0.85, 1.3, 0.95, rot=HQ)
    blob(mb, hp(0.51, 0, -0.07), 0.07, 0.75, 1.0, 1.35, rot=HQ)     # the beak's hook
    for s in (1, -1):
        blob(mb, hp(0.21, 0.155 * s, 0.155), 0.085, 0.9, 2.1, 0.7, rot=HQ)   # heavy brows
        blob(mb, hp(0.1, 0.16 * s, -0.05), 0.13)
    head = tag(to_mesh(mo, 'Borer_Head', voxel=0.02, ratio=0.09, smooth_it=4), HEAD, 'head')
    mb, mo = family('BorerJaw', 0.03)
    blob(mb, hp(0.02, 0, -0.19), 0.13, 1.1, 1.2, 0.7, rot=HQ); blob(mb, hp(0.24, 0, -0.2), 0.1, 1.0, 1.6, 0.6, rot=HQ); blob(mb, hp(0.4, 0, -0.18), 0.06, 0.9, 1.3, 0.8, rot=HQ)
    jaw = tag(to_mesh(mo, 'Borer_Jaw', voxel=0.02, ratio=0.1, smooth_it=4), HEAD, 'jaw')

    tree = ek.surface([head]); bits = Part('Borer_Bits')
    ellipsoid(bits, hp(0.2, 0, -0.115), (0.115, 0.26, 0.05), MOUTH, 'head', rot=HQ, seg=10, rings=6)
    for s in (1, -1):
        loc, _ = ek.hit(tree, hp(0.27, 0.8 * s, 0.06), X * -s); c = loc - X * s * 0.012
        ellipsoid(bits, c, (0.04, 0.085, 0.062), EYE, 'head', rot=HQ, seg=10, rings=6)
        ellipsoid(bits, c + X * s * 0.027 + HF * 0.02, (0.022, 0.02, 0.052), PUPIL, 'head', rot=HQ, seg=6, rings=5)
        for f in (0.3, 0.42): tongue(bits, hp(f, 0.07 * s, -0.09), -HU, 0.07, 0.018, TOOTH, 'head', sides=5, rings=4)


    def leaf(part, root, d, nrm, length, width, th, bone, prof, bend=0.0, cup=0.0, nu=9, nv=7):
        """A thick, cupped leaf of shell from root along d; prof(t) its half-width; bend curls it along nrm."""
        d = d.normalized(); side = d.cross(nrm).normalized(); nrm = side.cross(d).normalized(); verts, faces, gs = [], [], []
        for face in (1, -1):
            for i in range(nu):
                t = i / (nu - 1); c = root + d * length * t + nrm * bend * length * t * t
                for j in range(nv):
                    q = 2 * j / (nv - 1) - 1; w = max(0.004, prof(t)) * width
                    edge = (1 - abs(q) ** 3) * (1 - t ** 6)
                    verts.append(c + side * q * w - nrm * cup * width * q * q * prof(t) + nrm * face * th * (0.15 + 0.85 * edge)); gs.append(0.15 + 0.85 * max(t, abs(q)) if face > 0 else 0.35 * t)
        n = nu * nv
        for off, fl in ((0, 0), (n, 1)):
            for i in range(nu - 1):
                for j in range(nv - 1):
                    a = off + i * nv + j; f = (a, a + 1, a + nv + 1, a + nv); faces.append(f if not fl else f[::-1])
        rim = [i * nv for i in range(nu)] + [(nu - 1) * nv + j for j in range(1, nv)] + [i * nv + nv - 1 for i in range(nu - 2, -1, -1)] + list(range(nv - 2, 0, -1))
        for a, b in zip(rim, rim[1:] + rim[:1]): faces.append((a, b, b + n, a + n))
        part.add(verts, faces, SHELL, gs, bone)


    shell = Part('Borer_Shell')
    # The cowl: a big pointed hood of shell rising from the nape over the skull, cupped round it.
    leaf(shell, hp(-0.4, 0, -0.16), HU * 0.86 + HF * 0.32, HF * -0.86 + HU * 0.32, 0.98, 0.42, 0.035, 'head',
         lambda t: 0.72 + 0.5 * math.sin(math.pi * min(1, t * 1.25)) ** 1.0 if t < 0.55 else (0.72 + 0.5 * math.sin(math.pi * 0.6875)) * (1 - ((t - 0.55) / 0.45) ** 1.4), bend=-0.2, cup=0.75, nu=12, nv=11)
    # Two lower lappets of the hood, down the neck's sides.
    for s in (1, -1):
        leaf(shell, hp(-0.26, 0.2 * s, 0.05), -HU * 0.9 + HF * 0.3 + X * s * 0.25, X * s, 0.46, 0.17, 0.028, 'neck', lambda t: 1 - t ** 1.6, bend=0.1, cup=0.3)
        # The cheek flaps: a stalk out from the jaw's hinge, a hinged plate of shell held forward beside the beak.
        tongue(shell, hp(0.0, 0.18 * s, -0.08), X * s * 0.9 + HF * 0.3, 0.22, 0.055, SHELL, 'head', sides=7, rings=5, g0=0.1, g1=0.4)
        leaf(shell, hp(0.02, 0.31 * s, -0.1), HF * 0.95 + HU * 0.12 + X * s * 0.22, X * s * 0.95 - HF * 0.2, 0.46, 0.17, 0.03, 'head', lambda t: 0.55 + 0.75 * t - 1.15 * max(0, t - 0.55) ** 1.1 * 1.9, bend=-0.12, cup=0.25)
    # Jagged shell points down the back's middle.
    for k in range(6):
        u = UB + (1 - UB) * (0.16 + 0.125 * k); t = tangent(u); back = -X.cross(t).normalized(); y, z, r = at(u)
        tongue(shell, sp(u) + back * r * 0.86, back * 0.75 - t * 0.55, 0.24 - 0.012 * k, 0.085, SHELL, f'sp{min(4, int((u - UB) / (1 - UB) * 5))}', sides=6, rings=5, flat=0.7)
    bits, shell = bits.build(), shell.build()

# ---------------------------------------------------------------- the rig
UJ = [UB + (1 - UB) * k / 5 for k in range(6)]
J = dict(root=(V(0, 0, 0), V(0, 0.3, 0)), tail0=(sp(UB), sp(UB * 0.55)), tail1=(sp(UB * 0.55), sp(0)))
for k in range(4): J[f'sp{k}'] = (sp(UJ[k]), sp(UJ[k + 1]))
J['sp4'] = (sp(UJ[4]), sp(0.93)); J['neck'] = (sp(0.93), HC); J['head'] = (HC, hp(0.5, 0, 0)); J['jaw'] = (hp(-0.04, 0, -0.14), hp(0.4, 0, -0.18))
PARENT = dict(sp0='root', tail0='root', tail1='tail0', sp1='sp0', sp2='sp1', sp3='sp2', sp4='sp3', neck='sp4', head='neck', jaw='head')
arm = bpy.data.armatures.new('Borer_Rig'); rig = bpy.data.objects.new('Borer_Rig', arm)
scene.collection.objects.link(rig); bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='EDIT')
for n, (h, t) in J.items():
    b = arm.edit_bones.new(n); b.head = h; b.tail = t
for n, p in PARENT.items(): arm.edit_bones[n].parent = arm.edit_bones[p]
bpy.ops.object.mode_set(mode='OBJECT'); ek.rig = rig

# The body's weights by how far along it each ring is, blended smoothly between neighbours.
CH = [('tail1', UB * 0.27), ('tail0', UB * 0.78)] + [(f'sp{k}', (UJ[k] + UJ[k + 1]) / 2) for k in range(5)] + [('neck', 1.0)]
for n, _ in CH: body.vertex_groups.new(name=n)
for i, v in enumerate(body.data.vertices):
    u = min(1.0, (i // SIDES) / NR) if i < (NR + 1) * SIDES else (0.0 if i == (NR + 1) * SIDES else 1.0)
    k = max(0, min(len(CH) - 2, sum(1 for _, c in CH if c <= u) - 1)); (na, ca), (nb, cb) = CH[k], CH[k + 1]
    t = max(0.0, min(1.0, (u - ca) / (cb - ca))); t = t * t * (3 - 2 * t)
    body.vertex_groups[na].add([i], 1 - t, 'REPLACE'); body.vertex_groups[nb].add([i], t, 'REPLACE')
parts = [body, head, jaw, bits, shell]
print('triangles', {o.name: tris(o) for o in parts}, sum(tris(o) for o in parts))

# ---------------------------------------------------------------- paint
maps = bake(parts, ao=True, ao_samples=48)
pid, grad, pos, nrm, ao = maps['pid'], maps['grad'], maps['pos'], maps['nrm'], maps['ao']
mott, fine = fbm(pos, 3.2, 3, seed=5), fbm(pos, 10.0, 2, seed=9)
d2 = np.full(pid.shape, 1e9, np.float32); U = np.zeros(pid.shape, np.float32)
for i in range(0, len(FINE), 3):                   # how far along the spine each texel is
    d = (pos[..., 1] - FINE[i, 0]) ** 2 + (pos[..., 2] - FINE[i, 1]) ** 2; m = d < d2; d2[m] = d[m]; U[m] = ARC[i] / LEN
ty = np.interp(U, np.linspace(0, 1, 200), [tangent(u).y for u in np.linspace(0, 1, 200)]); tz = np.interp(U, np.linspace(0, 1, 200), [tangent(u).z for u in np.linspace(0, 1, 200)])
cy, cz, cr = (np.interp(U * LEN, ARC, FINE[:, k]) for k in range(3))
belly = ((pos[..., 1] - cy) * -tz + (pos[..., 2] - cz) * ty) / cr   # +1 the belly's middle, -1 the spine


def paint(P):
    up = np.clip(nrm[..., 2], -1, 1)
    edge = belly + (mott - 0.5) * 0.7 + 0.16 * np.sign(np.sin(U * LEN * 14)) * 0.5
    pale = ss(0.02, 0.2, edge) * ss(UB - 0.03, UB + 0.03, U)
    back = mix(P['back'], P['backlight'], np.clip(ss(0.45, 0.75, mott) * 0.6 + ss(0.2, 0.9, up) * 0.35 + ss(0.7, 1.0, grad) * 0.3, 0, 1)[..., None])
    tailk = (1 - ss(UB - 0.05, UB + 0.02, U)); back = mix(back, P['tail'], (tailk * (0.35 + 0.5 * grad))[..., None])
    lit = mix(P['bellydark'], P['belly'], np.clip(0.05 + 0.85 * ss(0.0, 0.8, 1 - grad) + 0.5 * (mott - 0.5), 0, 1)[..., None])
    lit = mix(lit, P['shine'], (ss(0.55, 0.95, grad) * ss(0.98, 0.9, grad) * 0.7)[..., None])   # each plate's lip catches the light
    hide = mix(back, lit, pale[..., None])
    blot = ss(0.6, 0.68, fine) * ss(0.0, 0.25, edge) * ss(0.65, 0.3, edge) * ss(UB, UB + 0.05, U)
    hide = mix(hide, P['back'], (blot * 0.8)[..., None])
    crease = np.where(U < UB, ss(0.45, 0.0, grad), np.maximum(ss(0.1, 0.0, grad), ss(0.94, 1.0, grad) * 0.6))
    hide = mix(hide, P['back'] * 0.45, (crease * 0.8)[..., None])
    sh = mix(P['back'] * 0.8, P['shell'], ss(0.1, 0.75, grad + (mott - 0.5) * 0.5)[..., None])
    sh = mix(sh, P['shine'], (ss(0.86, 1.0, grad) * 0.55)[..., None])
    fw = ((pos[..., 1] - HC.y) * HF.y + (pos[..., 2] - HC.z) * HF.z); hu = ((pos[..., 1] - HC.y) * HU.y + (pos[..., 2] - HC.z) * HU.z)
    hd = mix(P['back'], P['face'], np.clip(0.3 + 0.6 * up + 0.5 * (mott - 0.5) + 0.4 * ss(0.1, 0.45, fw), 0, 1)[..., None])
    hd = mix(hd, P['belly'], (ss(-0.1, -0.24, hu) * 0.8)[..., None])
    sock = ss(0.15, 0.07, np.hypot(fw - 0.27, hu - 0.06)); hd = mix(hd, P['back'] * 0.35, (sock * 0.85)[..., None])
    hd = mix(hd, P['back'] * 0.4, (ss(0.03, 0.012, np.abs(hu + 0.115)) * ss(0.0, 0.1, fw) * 0.8)[..., None])
    hd = mix(hd, P['beak'], (ss(0.42, 0.54, fw) * 0.8)[..., None])
    col = hide.astype(np.float32)
    for k, c in ((SHELL, sh), (HEAD, hd)): m = pid == k; col[m] = c[m]
    for k, c in ((MOUTH, rgb(150, 28, 34)), (EYE, P['eye']), (PUPIL, rgb(14, 8, 6)), (TOOTH, rgb(236, 226, 196))): col[pid == k] = c
    k = np.where((pid == EYE), 1.0, 0.5 + 0.5 * ao)
    return col * k[..., None]


PALS = {
    # Slate and lilac: the Deep Borers, and Silithus's and Desolace's Dredge Strikers.
    'borer': dict(back=rgb(50, 48, 72), backlight=rgb(96, 94, 128), tail=rgb(112, 112, 138), belly=rgb(200, 176, 210), bellydark=rgb(116, 92, 138), shine=rgb(250, 240, 252),
                  shell=rgb(82, 78, 116), face=rgb(120, 108, 156), beak=rgb(70, 62, 90), eye=rgb(255, 176, 40)),
    # Teal over near-black: the Murk Worms and Rock Worms.
    'borer-teal': dict(back=rgb(18, 96, 104), backlight=rgb(52, 168, 168), tail=rgb(60, 186, 184), belly=rgb(74, 104, 112), bellydark=rgb(22, 40, 50), shine=rgb(170, 232, 228),
                       shell=rgb(34, 138, 142), face=rgb(84, 196, 192), beak=rgb(24, 70, 78), eye=rgb(255, 206, 60)),
    # Brick and bone: Ragefire's Earthborers.
    'borer-red': dict(back=rgb(94, 36, 30), backlight=rgb(154, 72, 54), tail=rgb(168, 92, 68), belly=rgb(240, 208, 148), bellydark=rgb(184, 122, 76), shine=rgb(255, 242, 206),
                      shell=rgb(140, 58, 44), face=rgb(180, 92, 66), beak=rgb(92, 44, 32), eye=rgb(255, 190, 50)),
    # Bright green over coal: the Rock Borers.
    'borer-green': dict(back=rgb(24, 104, 62), backlight=rgb(64, 180, 104), tail=rgb(84, 204, 126), belly=rgb(110, 122, 86), bellydark=rgb(32, 44, 30), shine=rgb(206, 240, 180),
                        shell=rgb(44, 148, 86), face=rgb(104, 212, 134), beak=rgb(30, 84, 52), eye=rgb(255, 210, 60)),
}
def paint_jor(P):         # an orange belly in plates, a dark scaled back, a purple hem between them, cold crystal
    up = np.clip(nrm[..., 2], -1, 1); w = belly + (mott - 0.5) * 0.12 + 0.1 * np.sin(U * LEN * 16); pale = ss(0.05, 0.16, w); hem = ss(-0.3, -0.18, w) * ss(0.22, 0.1, w); scal = 0.5 + 0.5 * np.sin(U * LEN * 60 + np.sin(pos[..., 0] * 46) * 1.5)
    back = mix(P['back'], P['backlight'], np.clip(0.55 * scal * ss(0.2, 0.8, mott) + 0.35 * ss(0.2, 0.9, up), 0, 1)[..., None]); lit = mix(P['bellydark'], P['belly'], np.clip(0.2 + 0.7 * ss(0.0, 0.7, 1 - grad) + 0.4 * (mott - 0.5) + 0.12 * scal, 0, 1)[..., None])
    hide = mix(mix(back, lit, pale[..., None]), P['hem'], (hem * 0.85)[..., None]); crease = np.where(U < UB, ss(0.4, 0.0, grad), np.maximum(ss(0.1, 0.0, grad), ss(0.94, 1.0, grad) * 0.6)); hide = mix(hide, P['bellydark'] * 0.5, (crease * pale * 0.8)[..., None])
    sh = mix(P['shell'] * 0.55, P['shell'], ss(0.0, 0.5, grad)[..., None]); sh = mix(sh, P['shine'], np.clip(ss(0.55, 1.0, grad) * 0.7 + 0.35 * ss(0.3, 0.9, up), 0, 1)[..., None])
    fw = ((pos[..., 1] - HC.y) * HF.y + (pos[..., 2] - HC.z) * HF.z); hu = ((pos[..., 1] - HC.y) * HU.y + (pos[..., 2] - HC.z) * HU.z)
    hd = mix(back, P['belly'] * 0.8, (ss(0.1, -0.12, hu) * 0.9)[..., None]); hd = mix(hd, P['hem'], (ss(0.06, 0.12, hu) * ss(0.24, 0.16, hu) * 0.7)[..., None]); hd = mix(hd, rgb(120, 34, 40), (ss(0.1, 0.02, np.abs(hu + 0.12)) * ss(0.1, 0.25, fw) * 0.6)[..., None])
    mane = mix(P['mane'] * 0.45, P['mane'], ss(0.0, 0.7, grad)[..., None]); col = hide.astype(np.float32)
    for k, c in ((SHELL, sh), (HEAD, hd), (MANE, mane)): m = pid == k; col[m] = c[m]
    for k, c in ((MOUTH, rgb(110, 20, 28)), (EYE, P['eye']), (PUPIL, rgb(14, 8, 6)), (TOOTH, rgb(226, 238, 244))): col[pid == k] = c
    return col * np.where(pid == EYE, 1.0, 0.5 + 0.5 * ao)[..., None]


if JOR:
    PALS = {'jormungar': dict(back=rgb(46, 40, 84), backlight=rgb(98, 88, 158), belly=rgb(214, 112, 44), bellydark=rgb(122, 48, 26), hem=rgb(104, 36, 62), shell=rgb(108, 194, 218), shine=rgb(232, 250, 255), mane=rgb(206, 200, 240), eye=rgb(255, 196, 70))}
def paint_sand(P):      # amber breastplates grained upright with pale lips; a back deepening from the neck's colour to the foot's; a head and feelers of the brightest
    up = np.clip(nrm[..., 2], -1, 1); w = np.clip((U - UB) / (1 - UB), 0, 1); front = ss(0.0, 0.06, belly); print('PIDS', np.unique(np.round(pid, 2), return_counts=True))
    grain = 0.5 + 0.5 * np.sin(pos[..., 0] * 52 + 2.5 * fine); lit = mix(P['bellydark'], P['belly'], np.clip(0.15 + 0.6 * grain * ss(0.2, 0.8, mott) + 0.35 * w + 0.2 * up, 0, 1)[..., None])
    lip = np.maximum(ss(0.74, 0.88, grad), ss(0.07, 0.03, np.abs(pos[..., 0])) * 0.8); lit = mix(lit, P['shine'] * (0.72 + 0.28 * w)[..., None], (lip * 0.9)[..., None]); lit = mix(lit, P['bellydark'] * 0.45, (ss(0.12, 0.02, grad) * 0.85 + ss(0.06, 0.02, np.abs(np.abs(pos[..., 0]) - 0.17)) * ss(0.7, 0.6, grad) * 0.25)[..., None])
    back = mix(P['back'], P['backlight'], ss(0.35, 1.0, w + (mott - 0.5) * 0.3)[..., None]) * (0.8 + 0.4 * mott)[..., None]; back = mix(back, P['face'], (ss(0.8, 0.98, grad) * (0.25 + 0.4 * w))[..., None]); back = mix(back, P['back'] * 0.5, (ss(0.1, 0.0, grad) * 0.8)[..., None])
    hide = mix(back, lit, front[..., None]); fw = ((pos[..., 1] - HC.y) * HF.y + (pos[..., 2] - HC.z) * HF.z); hu = ((pos[..., 1] - HC.y) * HU.y + (pos[..., 2] - HC.z) * HU.z)
    sh = mix(P['backlight'] * 0.75, P['shell'], ss(0.1, 0.8, grad + (mott - 0.5) * 0.5)[..., None]); sh = mix(sh, P['beak'], (ss(0.85, 1.0, grad) * 0.55 + ss(0.5, 1, up) * 0.12)[..., None])
    hd = mix(P['backlight'], P['face'], np.clip(0.35 + 0.5 * up + 0.4 * (mott - 0.5) + 0.5 * ss(0.0, 0.4, fw), 0, 1)[..., None]); hd = mix(hd, P['beak'], (ss(0.32, 0.5, fw) * 0.75)[..., None]); hd = mix(hd, P['back'] * 0.4, (ss(0.13, 0.06, np.hypot(fw - 0.23, hu - 0.065)) * 0.85)[..., None])
    web = mix(P['back'] * 0.7, P['backlight'], (0.4 * grain + 0.5 * mott)[..., None]); col = hide.astype(np.float32)
    for k, c in ((SHELL, sh), (HEAD, hd), (MANE, web)): m = pid == k; col[m] = c[m]
    for k, c in ((MOUTH, rgb(120, 22, 30)), (EYE, P['eye']), (PUPIL, rgb(14, 8, 6)), (TOOTH, rgb(240, 220, 170))): col[pid == k] = c
    return col * np.where(pid == EYE, 1.0, 0.45 + 0.55 * ao)[..., None]


if SAND:
    PALS = {'sandworm': dict(back=rgb(58, 18, 84), backlight=rgb(126, 30, 92), shell=rgb(204, 62, 58), face=rgb(196, 40, 70), beak=rgb(240, 124, 100), belly=rgb(178, 104, 36), bellydark=rgb(84, 40, 12), shine=rgb(236, 184, 120), eye=rgb(255, 214, 80))}
for name, P in PALS.items(): save_tex((paint_sand if SAND else paint_jor if JOR else paint)(P), f'{OUT}/{name}_texture.png')
mats = materials(FORM, parts, f'{OUT}/{FORM}_texture.png', {'': ([HIDE, SHELL, MOUTH, HEAD, TOOTH, PUPIL, MANE], 0, None), '_glow': ([EYE], 0.6, None)})
for m in mats:
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = 0.55
ek.strip_attrs(parts)
whole = ek.join(parts, 'Borer')

# ---------------------------------------------------------------- clips
poser = Poser(rig); X_, Y_, Z_ = (1, 0, 0), (0, 1, 0), (0, 0, 1)   # (+X throws the reared body forward and the nose down, -X tips them back)
S = math.sin; TAU = 2 * math.pi; CHAIN = ['sp0', 'sp1', 'sp2', 'sp3', 'sp4', 'neck']
def sm(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def key(name, frames, fn):
    """fn(t) -> {bone: (rots [(world axis, deg)], offset or None)}, keyed on every frame."""
    act = bpy.data.actions.new(name); act.use_fake_user = True
    rig.animation_data_create(); rig.animation_data.action = act
    for f in range(frames + 1):
        pose = fn(f / frames)
        for pb in rig.pose.bones:
            pb.rotation_mode = 'QUATERNION'; rots, off = pose.get(pb.name, ([], None))
            pb.rotation_quaternion = poser.q(pb.name, [(a, rad(d)) for a, d in rots]) if rots else Quaternion()
            pb.location = poser.loc(pb.name, off) if off is not None else V(0, 0, 0)
            pb.keyframe_insert('rotation_quaternion', frame=f)
            if pb.name == 'root': pb.keyframe_insert('location', frame=f)


def idle(t):
    a = TAU * t; p = {b: ([(X_, 2.4 * S(a - k * 0.7)), (Y_, 2.6 * S(a - k * 0.6 + 1))], None) for k, b in enumerate(CHAIN)}
    p['head'] = ([(X_, 3 * S(a + 1.6)), (Z_, 7 * S(a))], None); p['jaw'] = ([(X_, 5 + 4 * S(2 * a))], None)
    p['tail0'] = ([(Z_, 4 * S(a))], None); p['tail1'] = ([(Z_, 9 * S(a - 0.9))], None); return p


def crawl(t):
    # It heaves itself along: the reared body rocks forward and back, the tail bunching and sweeping behind.
    a = TAU * t; p = {b: ([(X_, 6 * S(a - k * 0.75)), (Y_, 2 * S(a - k * 0.5))], None) for k, b in enumerate(CHAIN)}
    p['root'] = ([], (0, 0, 0.05 * max(0, S(a)))); p['head'] = ([(X_, -8 * S(a - 3.4))], None); p['jaw'] = ([(X_, 6)], None)
    p['tail0'] = ([(Z_, 13 * S(a))], None); p['tail1'] = ([(Z_, 24 * S(a - 1.1))], None); return p


def strike(t):
    # Coils back with its beak agape (to 0.4), then the whole body whips over and stabs down in front (0.52), and recovers.
    up = sm(t / 0.4) * (1 - sm((t - 0.4) / 0.12)); hit = sm((t - 0.4) / 0.12) * (1 - sm((t - 0.64) / 0.36))
    w = [8, 10, 10, 8, 6, 4]; h = [10, 15, 17, 16, 10, 4]
    p = {b: ([(X_, h[k] * hit - w[k] * up)], None) for k, b in enumerate(CHAIN)}
    p['root'] = ([], (0, 0.1 * up - 0.3 * hit, 0)); p['head'] = ([(X_, -14 * up - 20 * hit)], None); p['jaw'] = ([(X_, 32 * up + 4 * hit)], None)
    p['tail1'] = ([(X_, -10 * up)], None); return p


def hurt(t):
    k = math.exp(-4.5 * t) * S(t * TAU * 1.4)
    p = {b: ([(X_, -7 * k), (Y_, 4 * k)], None) for b in CHAIN}; p['head'] = ([(X_, -14 * k)], None); p['jaw'] = ([(X_, 22 * abs(k))], None); return p


def death(t):
    # A last writhe upright, then it topples to its side, the length of it slapping down.
    wr = S(t * TAU * 3) * (1 - sm(t / 0.4)) * 9; c = sm((t - 0.18) / 0.6) ** 1.4
    p = {b: ([(Y_, wr * (1 if k % 2 else -1) * 0.7 + [54, 22, 8, 2, 0, 0][k] * c), (Z_, 6 * c)], None) for k, b in enumerate(CHAIN)}
    p['head'] = ([(Y_, 6 * c), (Z_, 12 * c)], None); p['jaw'] = ([(X_, 24 * c)], None)
    p['tail0'] = ([(Z_, wr)], None); p['tail1'] = ([(Z_, -wr * 2 - 18 * c)], None); return p


for nm, fr, fn in [('Idle', 48, idle), ('Crawl', 26, crawl), ('Strike', 30, strike), ('Hit', 12, hurt), ('Death', 32, death)]: key(nm, fr, fn)
rig.animation_data.action = bpy.data.actions['Idle']
for pb in rig.pose.bones: pb.rotation_quaternion = Quaternion(); pb.location = (0, 0, 0)
ek.export([whole], FORM)
