"""The settlements our lists had left out (Steve 2026-12-30: "How were these missed, and what else could be missing still?"): prison
islands, villages, camps and farms that WoW builds and `places.txt` had passed over as land. Each holds as many buildings as WoW's,
laid out as they stand there (their spots measured in its map files; the table: docs/landmark-census.md).

python lm_skipped.py <out> [name ...]"""
import math, random, sys
from lm_named5 import *
from lm_draenor import Out
from quelkit import Quel
from lm_pact2 import Taur, BROWNHIDE, BEAM_L, LOGT, LASH, ring
from lm_eversong import trollhut
OUT = sys.argv[1]; WANT = sys.argv[2:]

for n in ('at', 'basin', 'flame'): setattr(Town, n, getattr(Quel, n))
for n in ('cone', 'carvedpost'): setattr(Town, n, getattr(Taur, n))
P = lambda a, b=None, d=0.7, bl=0.3, var=None: Paint(a, top=b, dark=d, blotch=bl, var=var)
_tube = Town.tube
def tube(self, pts, radii, paint=None, **q):
    """As the kit's, its radii spread along however many points the line was drawn with."""
    pts = list(pts)
    if isinstance(radii, (list, tuple)) and len(radii) != len(pts):
        n = len(radii) - 1; radii = [radii[min(n, int(t))] + (radii[min(n, int(t) + 1)] - radii[min(n, int(t))]) * (t % 1) for t in (i / (len(pts) - 1) * n for i in range(len(pts)))]
    return _tube(self, pts, radii, paint, **q)
Town.tube = tube
# (Alcaz: planks bleached by the sea.)
PRISONW = P('#837664', '#a09280', 0.7, 0.35, '#6c604f'); PRISOND = P('#54493c', '#6a5d4d', 0.7, 0.3); PRISONR = Roof('#8b7c68', '#746755', '#50463a')
# (Ravenholdt.)
RAVST = Stone('#8c8880', '#7a7770', '#9c968a', '#b4ae9e', '#6c6a68', '#4a4844'); RAVR = Roof('#a5834e', '#8c6c3e', '#5e4628'); RAVPL = P('#b9ae98', '#cfc4ac', 0.8, 0.15); RAVBLUE = P('#2c4684', '#3c5ca4', 0.8, 0.2); RAVPUR = P('#6a3c8c', '#8c58b0', 0.8, 0.2)
# (Blackhoof: tan hide, dark lacing, red marks.)
BHHIDE = P('#8f6e4c', '#ab8862', 0.6, 0.45, '#7a5c3e'); BHDARK = P('#6b4c30', '#82603e', 0.65, 0.35); BHLACE = P('#33261b', '#44342a'); BHRED = P('#9a2c1c', '#b83c28', 0.8, 0.2); DEADW = P('#3d3630', '#544b42', 0.55, 0.35)
# (Zul'Aman's outriders in the Hatchet Hills.)
HATST = P('#6c705c', '#8c9076', 0.55, 0.4, '#5a5e4c'); HATSTD = P('#4c5042', '#62664f', 0.55, 0.35); CHARW = P('#26211e', '#3a332e', 0.6, 0.3)
# (The oracles' leaves.)
ORLEAF = P('#4e6a2a', '#70883c', 0.5, 0.45, '#40581f'); ORLEAF2 = P('#66702e', '#878c44', 0.5, 0.45); ORWOOD = P('#7c6644', '#9a8258', 0.65, 0.3); ORMUD = P('#41402a', '#54523a', 0.7, 0.5, '#353420')
# (Northrend's tuskarr, taunka and trolls.)
PALHIDE = P('#8a7c6c', '#a6988a', 0.6, 0.4, '#766a5c'); SMOKEH = P('#4c4138', '#665a4e', 0.6, 0.4, '#3e352e'); TPLUME = P('#1f6a72', '#2f8c92', 0.75, 0.25); JST = Stone('#6c6e66', '#5c5f58', '#7c7e74', '#8c8e82', '#50544e', '#383c38'); DRAKST = Stone('#8a7a70', '#766860', '#9a8a7e', '#a6968a', '#645a52', '#443c38'); DRAKRED = P('#8e2a22', '#ac3a2e', 0.8, 0.2); REDLEAF2 = P('#6a1e1c', '#8a3028', 0.5, 0.45)
# (Hellfire's Mag'har; Zangarmarsh's drowned temple.)
MHCLAY = P('#84695a', '#a08474', 0.6, 0.4, '#725a4c'); MHMARK = P('#6e2016', '#8a2c20', 0.8, 0.2); PODSH = P('#8c8250', '#aaa06a', 0.6, 0.35, '#766c42')
SACK = P('#8c7c60', '#a89676', 0.65, 0.3); DOLM = P('#94785a', '#b29474', 0.6, 0.4, '#7e654a'); GREYSAND = P('#75736e', '#918e86', 0.6, 0.35, '#65635f'); CAPO = P('#a85c28', '#c87c3c', 0.65, 0.3, '#8f4c20'); BOHST = Stone('#7e7050', '#6c6044', '#8e8060', '#9a8c66', '#5a503c', '#3e3830'); WEB = P('#b8bab8', '#d4d6d2', 0.85, 0.15); WEEDS = P('#5a6a34', '#7a8a48', 0.55, 0.4)


def at(k, f, x, y, turn=0, s=1.0, z=0):
    """Whatever `f` builds round the middle, set down at (x, y)."""
    m = k.mark(); f(); k.group(m, scale=s, rot=(0, 0, turn)); k.group(m, loc=(x, y, z))
def plankroof(k, w, d, z, rise, tiles, over=0.4, sag=0.12, ends=None, rows=4):
    """A gable whose ridge runs across, along x."""
    q = k.mark(); k.pitched(d / 2, z, rise, -w / 2, w / 2, tiles, rows=rows, over=over, ends=ends, sag=sag); k.group(q, rot=(0, 0, 90))
def hole(k, x, y, z, w, d, tilt):
    """Where a roof has fallen in: the dark under it, the rafters bare across, snapped boards lifting at its rim."""
    k.box((w, d, 0.14), (x, y, z), rot=(tilt, 0, 0), paint=VOID); t = math.radians(tilt)
    for i in range(3): a = (i - 1) * w * 0.32; k.box((0.13, d * 1.1, 0.12), (x + a, y, z + 0.08), rot=(tilt, 0, (i - 1) * 7), paint=PRISOND)
    for i, (a, b) in enumerate(((-0.55, -0.4), (0.56, 0.1), (-0.3, 0.55), (0.35, -0.55))): k.box((0.26, d * 0.42, 0.07), (x + a * w, y + b * d * math.cos(t), z + b * d * math.sin(t) + 0.14), rot=(tilt + 9, (i % 2) * 14 - 7, 20 * a), paint=PRISONW)
def treepalm(k, x, y, h, lean=(0.8, 0.2), seed=0):
    """A jungle palm: a ringed leaning trunk, long split fronds."""
    a, b = lean; k.tube(spline([(x, y, -0.1), (x + a * 0.25, y + b * 0.25, h * 0.4), (x + a, y + b, h)], 4), [0.26, 0.2, 0.17, 0.15, 0.15, 0.14, 0.13, 0.12, 0.12], ORWOOD, n=7)
    for i in range(8): t = i / 8 * math.tau + seed; c, s = math.cos(t), math.sin(t); k.fin([(x + a, y + b, h - 0.05), (x + a + c * 0.9, y + b + s * 0.9, h + 0.42), (x + a + c * 1.8, y + b + s * 1.8, h - 0.05), (x + a + c * 2.3, y + b + s * 2.3, h - 0.85)], [0.2, 0.7, 0.6, 0.04], [0.06, 0.07, 0.05, 0.02], JLEAF if i % 2 else JLEAF2, side=(-s, c, 0.12))
    [k.ball(0.15, (x + a + math.cos(i * 2.1) * 0.2, y + b + math.sin(i * 2.1) * 0.2, h - 0.2), paint=BHDARK, sub=1) for i in range(3)]
JLEAF = P('#4c6c28', '#6e8e3a', 0.55, 0.35); JLEAF2 = P('#5c7a30', '#82a048', 0.55, 0.35)
def leaftree(k, x, y, h, leaf=LEAF, seed=0, bark=TIMBER, s=1.0):
    """A broad tree in leaf: a rooted trunk forking into its crown, leaves in heaped lumps."""
    k.tube([(x, y, -0.1), (x + 0.1, y, h * 0.3), (x - 0.1, y + 0.1, h * 0.62)], [0.42 * s, 0.26 * s, 0.2 * s], bark, n=7); [k.tube([(x, y, h * 0.42), (x + math.cos(t) * s, y + math.sin(t) * s, h * 0.72)], [0.16 * s, 0.07 * s], bark, n=5) for t in (seed + j * 2.1 for j in range(3))]; [k.tube([(x, y, 0.3), (x + math.cos(t) * 0.8 * s, y + math.sin(t) * 0.8 * s, -0.08)], [0.2 * s, 0.05], bark, n=5) for t in (seed + j * 1.6 for j in range(4))]
    [k.ball(r * s, (x + math.cos(seed + a) * d * s, y + math.sin(seed + a) * d * s, h * z), scale=(1, 1, 0.78), paint=leaf, sub=2, jitter=0.12) for a, d, z, r in ((0, 0, 0.98, 1.05), (0.4, 1.0, 0.78, 0.95), (2.4, 1.05, 0.82, 0.9), (4.3, 1.0, 0.74, 1.0), (5.6, 0.7, 0.92, 0.75))]
GOLDLEAF = P('#a8841e', '#c8a432', 0.55, 0.4, '#8f6c18')
def deadtree(k, x, y, h, paint=DEADW, seed=0, r=0.24, boughs=5):
    """Bare and crooked, boughs forked like claws."""
    w = lambda i: math.sin(seed * 3.1 + i * 1.7); q = [(x, y, -0.1), (x + w(1) * 0.3, y + w(2) * 0.2, h * 0.36), (x + w(3) * 0.35, y + w(4) * 0.3, h * 0.7), (x + w(5) * 0.6, y + w(6) * 0.4, h)]; k.tube(spline(q, 2), [r * 1.6, r * 1.1, r, r * 0.8, r * 0.6, r * 0.35, 0.02], paint, n=7)
    for i in range(boughs):
        t = i / boughs * math.tau + seed; z = h * (0.42 + 0.1 * i); c, s = math.cos(t), math.sin(t); L = h * (0.36 - 0.03 * i); j = q[1] if i < 2 else q[2]; bx, by = j[0], j[1]
        k.tube([(bx, by, z), (bx + c * L * 0.55, by + s * L * 0.55, z + L * 0.25), (bx + c * L, by + s * L, z + L * 0.75)], [r * 0.5, r * 0.34, 0.02], paint, n=5); k.tube([(bx + c * L * 0.55, by + s * L * 0.55, z + L * 0.25), (bx + (c - s * 0.6) * L * 0.8, by + (s + c * 0.6) * L * 0.8, z + L * 0.38)], [r * 0.26, 0.02], paint, n=4)
    for i in range(3): t = i * 2.1 + seed; k.tube([(x, y, 0.35), (x + math.cos(t) * r * 4, y + math.sin(t) * r * 4, -0.08)], [r, 0.04], paint, n=5)
def spear(k, x, y, h=2.6, skull=True, cloth=None):
    k.cyl(0.07, 0.05, h, (x, y, 0), n=5, paint=BHDARK); k.fin([(x, y, h - 0.05), (x, y, h + 0.25), (x, y, h + 0.65)], [0.14, 0.24, 0.02], [0.07, 0.07, 0.02], TUSK)
    if skull: k.skull(x, y - 0.12, h - 0.55, 0.24)
    if cloth: k.fin([(x, y - 0.08, h - 0.7), (x + 0.1, y - 0.1, h - 1.4)], [0.36, 0.2], [0.05, 0.04], cloth)


# ---- Alcaz Island ----------------------------------------------------------------------------------------------------------------
def stilts(k, w, d, h, n=3): [k.cyl(0.17, 0.15, h, (-w / 2 + 0.25 + (w - 0.5) * i / (n - 1), s * (d / 2 - 0.2), 0), n=6, paint=PRISOND) for i in range(n) for s in (-1, 1)]
def plankwalls(k, w, d, z, h):
    """Upright boards, no two of a height, over a dark core; a rail at head and foot."""
    k.box((w - 0.16, d - 0.16, h - 0.05), (0, 0, z), paint=PRISOND); r = k.r
    for s in (-1, 1):
        n = round(w / 0.42); [k.box((w / n - 0.05, 0.12, h * r.uniform(0.9, 1.0)), (-w / 2 + w / n * (i + 0.5), s * d / 2, z), rot=(0, r.uniform(-1.5, 1.5), 0), paint=PRISONW if (i * 7) % 3 else PRISOND) for i in range(n)]
        n = round(d / 0.42); [k.box((0.12, d / n - 0.05, h * r.uniform(0.9, 1.0)), (s * w / 2, -d / 2 + d / n * (i + 0.5), z), paint=PRISONW if (i * 5) % 3 else PRISOND) for i in range(n)]
        [k.box((w + 0.2, 0.14, 0.15), (0, s * (d / 2 + 0.06), z + h * q), paint=PRISOND) for q in (0.06, 0.86)]
def longhouse(k, w=5.6, d=3.0, h=1.45, broken=1):
    """The gaol's long hut: one plain gable of boards on short stilts, a hole in its roof, the end boards of a corner gone, a ramp to its door."""
    z = 0.6; stilts(k, w, d, z, 4); k.box((w + 0.35, d + 0.3, 0.16), (0, 0, z - 0.1), paint=PRISONW); plankwalls(k, w, d, z, h); plankroof(k, w, d, z + h, 1.35, PRISONR, 0.38, 0.16, PRISONW); tilt = math.degrees(math.atan2(1.35, d / 2))
    hole(k, broken * w * 0.2, -d * 0.24, z + h + 0.78, 1.35, 1.0, tilt); k.prism([(-1.55, z), (-0.75, z), (-0.75, z + 1.2), (-1.55, z + 1.2)], -d / 2 - 0.14, -d / 2 + 0.1, VOID); [k.box((0.13, 0.16, 1.3), (x, -d / 2 - 0.12, z), paint=PRISOND) for x in (-1.62, -0.68)]; k.box((1.2, 0.18, 0.15), (-1.15, -d / 2 - 0.13, z + 1.22), paint=PRISOND)
    k.box((1.0, 1.45, 0.1), (-1.15, -d / 2 - 0.72, 0.24), rot=(24, 0, 0), paint=PRISONW); [k.box((1.0, 0.1, 0.07), (-1.15, -d / 2 - 0.35 - 0.36 * i, 0.5 - 0.16 * i), rot=(24, 0, 0), paint=PRISOND) for i in range(4)]
    x = broken * w / 2; k.box((0.7, 0.16, 0.8), (x - broken * 0.4, -d / 2 - 0.06, z + 0.55), paint=VOID); [k.box((0.24, 0.1, 0.55 + 0.25 * i), (x - broken * (0.2 + 0.36 * i), -d / 2 - 0.16, z), rot=(0, broken * 9, 0), paint=PRISONW) for i in range(2)]
    [k.box((0.62, 0.14, 0.44), (q, -d / 2 - 0.1, z + 0.62), paint=VOID) for q in (0.35,)]; [k.box((0.06, 0.18, 0.46), (0.35 + q, -d / 2 - 0.12, z + 0.62), paint=IRON) for q in (-0.18, 0, 0.18)]
def prisonhq(k):
    """The warden's: a two-storey hall of boards on stilts with a gallery, and a long low broken-backed house across its front."""
    def up(): stilts(k, 4.4, 3.8, 0.7, 3); k.box((4.9, 4.4, 0.18), (0, 0, 0.6), paint=PRISONW); plankwalls(k, 4.2, 3.6, 0.7, 3.4); k.box((5.0, 4.5, 0.18), (0, 0, 2.3), paint=PRISOND); [k.box((0.13, 0.13, 0.7), (x, y, 2.45), paint=PRISOND) for x in (-2.35, -0.8, 0.8, 2.35) for y in (-2.1, 2.1)]; [k.box((4.9, 0.1, 0.1), (0, y, 3.1), paint=PRISONW) for y in (-2.1, 2.1)]; plankroof(k, 4.2, 3.6, 4.1, 1.7, PRISONR, 0.5, 0.18, PRISONW); [k.box((0.7, 0.14, 0.6), (x, -1.86, 3.1), paint=VOID) for x in (-1.2, 1.2)]; [k.box((0.07, 0.2, 0.62), (x + q, -1.88, 3.1), paint=IRON) for x in (-1.2, 1.2) for q in (-0.2, 0, 0.2)]; k.box((0.9, 0.16, 1.45), (0, -1.86, 2.5), paint=VOID); hole(k, -1.1, -0.95, 5.0, 1.1, 0.9, 43)
    at(k, up, 0.3, 1.5); at(k, lambda: longhouse(k, 5.8, 2.6, 1.2, 1), -0.2, -2.6)
    k.cyl(0.07, 0.06, 1.9, (2.4, 2.8, 5.0), n=5, paint=PRISOND)
def guardtower(k, h=5.2, ruined=False):
    """The gaolers' tower: four legs drawn in as they climb, braces crossed on every side, a railed square cab under a pyramid of boards."""
    [k.tube([(a * 1.05, b * 1.05, 0), (a * 0.62, b * 0.62, h * 0.66)], [0.17, 0.13], PRISOND, n=6) for a in (-1, 1) for b in (-1, 1)]; z = h * 0.64; k.box((2.0, 2.0, 0.17), (0, 0, z), paint=PRISONW)
    for i in range(4):
        q = k.mark(); [k.tube([(-1.0 * e + 0.05, -1.0 * e, 0.3), (0.72 * e, -0.74, z * 0.86)], 0.07, PRISONW, n=4) for e in (-1, 1)]; k.box((1.55, 0.1, 0.13), (0, -0.86, z * 0.5), paint=PRISONW)
        n = 5; [k.box((0.33, 0.09, (0.72 if (j + i) % 4 else 0.5)), (-0.76 + 0.38 * j, -0.92, z + 0.1), paint=PRISONW if j % 2 else PRISOND) for j in range(n)] if not (ruined and i == 1) else None; k.box((2.05, 0.13, 0.12), (0, -0.95, z + 0.8), paint=PRISOND); k.box((0.15, 0.15, h * 0.25 + 0.1), (0.84, -0.84, z), paint=PRISOND); k.group(q, rot=(0, 0, 90 * i))
    k.hip(1.9, 1.9, h * 0.9, 0.95, PRISONR, rows=3, over=0.3)
    if ruined: k.box((0.8, 0.7, 0.12), (0.5, -0.65, h * 0.9 + 0.42), rot=(38, 0, 8), paint=VOID); [k.box((0.14, 1.0, 0.1), (0.3 + q, -0.65, h * 0.9 + 0.5), rot=(38, 0, 14 * q), paint=PRISOND) for q in (0, 0.42)]
    k.tube([(0.2, -1.25, 0), (0.2, -0.95, z)], 0.05, PRISOND, n=4); k.tube([(-0.25, -1.25, 0), (-0.25, -0.95, z)], 0.05, PRISOND, n=4); [k.box((0.5, 0.06, 0.06), (-0.02, -1.22 + 0.035 * i, 0.35 + 0.36 * i), paint=PRISONW) for i in range(int(z / 0.36) - 1)]
def oubliette(k, r=0.95, big=False):
    """A pit with a lid of boards, a barred iron round let into it."""
    n = 6 if not big else 10; w = r * 2 / n; [k.box((w - 0.04, r * 2 * k.r.uniform(0.94, 1.04), 0.16), (-r + w * (i + 0.5), 0, 0.12), paint=PRISONW if i % 3 else PRISOND) for i in range(n)]; k.box((r * 2.05, 0.2, 0.2), (0, -r * 0.92, 0), paint=PRISOND); k.box((r * 2.05, 0.2, 0.2), (0, r * 0.92, 0), paint=PRISOND)
    q = r * (0.56 if not big else 0.5); k.disc(q, (0, 0, 0.31), n=8, paint=VOID); k.lathe([(q * 1.24, 0), (q * 1.24, 0.12), (q, 0.14), (q, 0)], (0, 0, 0.27), 8, IRON); b = 3 if not big else 5; [k.box((0.08, q * 1.9 * math.sqrt(max(0.1, 1 - ((i + 0.5) / b * 2 - 1) ** 2)), 0.08), (-q + (i + 0.5) / b * q * 2, 0, 0.34), paint=IRON) for i in range(b)]; k.box((q * 1.9, 0.08, 0.07), (0, 0, 0.36), paint=IRON)
    if big: k.box((r * 0.7, r * 0.62, 0.1), (r * 0.58, -r * 0.6, 0.27), paint=VOID); [k.box((r * 0.66, 0.16, 0.08), (r * 0.58, -r * 0.82 + 0.24 * i, 0.31 - 0.02 * i), paint=PRISONW) for i in range(2)]; [k.cyl(0.09, 0.08, 1.0, (a * r, b * r, 0), n=5, paint=PRISOND) for a in (-1, 1) for b in (-1, 1)]; k.box((r * 2, 0.08, 0.08), (0, r, 0.85), paint=PRISOND); [k.box((0.08, r * 2, 0.08), (a * r, 0, 0.85), paint=PRISOND) for a in (-1, 1)]
def ruintower(k, h=5.4):
    """A fallen watchtower of the Alliance's: a wide ringed foot with a ramp up it, the drum over it broken off on a slant and open down one side."""
    st = k.st; k.drum(3.5, 3.3, 0, 0.5, 1, n=16, paints=[st.foot]); k.ring(3.3, 0.45, 0.12, paint=st.tones[1]); k.drum(2.9, 2.75, 0.55, 1.15, 1, n=14, paints=[st.foot, st.tones[0]]); k.ring(2.8, 1.1, 0.16)
    k.drum(2.35, 2.15, 1.2, 2.4, 2, n=13, core=False, arc=(-60, 240)); k.drum(2.14, 2.0, 2.4, 3.6, 2, n=13, core=False, arc=(-20, 235)); k.drum(1.99, 1.92, 3.6, 4.6, 2, n=13, core=False, arc=(25, 205)); k.drum(1.92, 1.9, 4.6, h, 1, n=13, core=False, arc=(60, 160))
    k.cyl(1.72, 1.6, 3.2, (0, 0.12, 1.1), n=13, paint=st.joint); k.disc(1.55, (0, 0.05, 4.32), n=12, paint=VOID); [k.box((0.16, 2.9, 0.16), (x, 0.1, 4.3), rot=(6 * x, 0, 14 * x), paint=TIMBER_D) for x in (-0.7, 0.2)]
    k.round_door(-2.4, 1.0, 1.75, 1.15, deep=0.4, wood=False); [k.box((1.7, 0.42, 1.12 - 0.19 * i), (0, -2.95 - 0.36 * i, 0), paint=st.tones[i % 3]) for i in range(6)]
    for i, (a, d, s) in enumerate(((-20, 3.7, 0.5), (15, 3.3, 0.42), (-48, 4.0, 0.36), (200, 3.9, 0.4), (232, 3.6, 0.5))): t = math.radians(a); k.box((s * 1.4, s, s * 0.8), (math.cos(t) * d, math.sin(t) * d, 0), rot=(12, 8 * (i % 3), 40 * i), paint=st.tones[i % 3], jitter=0.05)
def rowboat(k):
    n = 6; L = [(-1.3 + 2.6 * i / n, 0.55 * math.sin(math.pi * (0.12 + 0.8 * i / n)) ** 0.7) for i in range(n + 1)]
    v = [p for x, w in L for p in ((x, -w, 0.5 + 0.12 * abs(x)), (x, -w * 0.5, 0.05), (x, w * 0.5, 0.05), (x, w, 0.5 + 0.12 * abs(x)))]; m = len(v); f = [[i * 4 + j, i * 4 + j + 4, i * 4 + j + 5, i * 4 + j + 1] for i in range(n) for j in range(3)] + [[0, 1, 2, 3], [n * 4 + 3, n * 4 + 2, n * 4 + 1, n * 4]]
    k.mesh(v + [(x * 0.95, y * 0.88, z + 0.06) for x, y, z in v], f + [[m + j for j in q[::-1]] for q in f], PRISONW)
    for s in (0, 3): k.tube([v[i * 4 + s] for i in range(n + 1)], 0.05, PRISOND, n=4)
    [k.box((0.26, 0.92, 0.07), (x, 0, 0.32), paint=PRISOND) for x in (-0.45, 0.45)]; k.tube([(-0.6, -0.9, 0.7), (0.5, 0.5, 0.45)], 0.04, PRISOND, n=4)

def alcaz():
    """Alcaz Island: the prison camp hidden in the jungle: the warden's hall, three long huts, five towers, the oubliettes sunk between them,
    and a fallen Alliance tower on the rise."""
    k = Town('lm_pl_alcaz', 1101, GREY)
    at(k, lambda: prisonhq(k), 9.4, 4.6, -12); at(k, lambda: longhouse(k), -2.6, 11.0, 8); at(k, lambda: longhouse(k, broken=-1), 2.2, 4.4, 80); at(k, lambda: longhouse(k), 8.4, -5.8, -24)
    for x, y, t, r in ((-0.6, 0.2, 0, 1), (12.8, -1.6, 20, 0), (2.4, -7.6, -10, 0), (-12.0, -5.4, 30, 1), (-12.6, 1.6, 10, 0)): at(k, lambda: guardtower(k, 5.4, r), x, y, t)
    for x, y, t in ((-6.6, 12.0, 14), (1.8, 12.8, -8), (-4.6, 7.4, 30), (4.4, -1.4, 0), (6.4, -2.4, 12), (3.4, -4.0, -20)): at(k, lambda: oubliette(k), x, y, t)
    at(k, lambda: oubliette(k, 1.7, True), 9.2, -0.7, 4); k.crag(-6.2, -7.0, 3.4, 0.9, ROCK); at(k, lambda: ruintower(k), -6.0, -8.0, 12, 0.92, 0.2)
    for i, (x, y, h) in enumerate(((-9.4, 8.2, 5.2), (-8.2, 4.4, 4.4), (13.2, 9.0, 5.4), (5.4, 11.4, 5.0), (-10.8, -9.6, 4.6), (13.0, -6.6, 4.8), (-2.2, -12.4, 4.4), (-5.0, 2.6, 4.8))): treepalm(k, x, y, h, (math.cos(i * 2) * 0.9, math.sin(i * 2) * 0.7), i)
    k.crates([(5.6, 7.6, 0.8, 10), (6.3, 8.1, 0.6, 40), (-0.2, 7.6, 0.7, -14)]); [k.barrel(x, y) for x, y in ((4.6, 7.4), (5.0, 1.0), (11.2, -7.6), (-1.2, 8.4))]; [k.lantern(x, y) for x, y in ((-0.6, 5.6), (6.4, 0.8), (5.0, -7.2))]
    at(k, lambda: rowboat(k), -13.2, 5.4, 70); at(k, lambda: rowboat(k), 11.8, -10.0, -30); [k.bush(x, y, s) for x, y, s in ((-7.6, 9.6, 0.8), (-3.2, 3.6, 0.6), (12.6, 7.2, 0.8), (-10.0, -2.4, 0.7), (0.6, -10.4, 0.7), (5.2, 13.4, 0.7))]
    return k


# ---- Ravenholdt Manor ------------------------------------------------------------------------------------------------------------
def shingles(k, w, d, z, rise, x=0, y=0, turn=0, over=0.45): m = k.mark(); plankroof(k, w, d, z, rise, RAVR, over, 0.22, RAVPL, 6); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
def halftimber(k, w, d, z, h, at_=(0, 0), n=4, wall=RAVPL, glass=PANE):
    x0, y0 = at_; k.box((w, d, h), (x0, y0, z), paint=wall); [k.box((w + 0.2, d + 0.2, 0.2), (x0, y0, zz), paint=TIMBER_D) for zz in (z, z + h - 0.18)]
    for s in (-1, 1):
        for i in range(n + 1): k.box((0.16, 0.1, h), (x0 - w / 2 + 0.08 + (w - 0.16) * i / n, y0 + s * (d / 2 + 0.03), z), paint=TIMBER)
        for i in range(n): X = x0 - w / 2 + w * (i + 0.5) / n; k.tube([(X - w / n * 0.4, y0 + s * (d / 2 + 0.05), z + 0.2), (X + w / n * 0.4, y0 + s * (d / 2 + 0.05), z + h - 0.2)], 0.07, TIMBER, n=4) if i % 2 == 0 else k.window(X, y0 + s * (d / 2 + 0.03), z + h * 0.3, 0.6, 0.75, glass=glass, out=s)
        for i in range(3): k.box((0.1, 0.16, h), (x0 + s * (w / 2 + 0.03), y0 - d / 2 + 0.08 + (d - 0.16) * i / 2, z), paint=TIMBER)
def manor(k):
    """The guild's house: a storey of grey fieldstone under one of plaster and timber, two swept golden roofs set crosswise, a round
    lookout under a cone at the angle, an oriel over the blue-hung arch, a gallery at its east end."""
    st = k.st; k.house(9.0, 4.6, 0, 2.6, 5, at=(0.4, 0.6), nw=9, nd=5); k.house(4.4, 7.4, 0, 2.6, 5, at=(-2.6, -0.6), nw=5, nd=8); k.box((9.3, 4.9, 0.22), (0.4, 0.6, 2.5), paint=st.trim); k.box((4.7, 7.7, 0.22), (-2.6, -0.6, 2.5), paint=st.trim)
    halftimber(k, 8.8, 4.4, 2.7, 1.9, (0.4, 0.6), 7); halftimber(k, 4.3, 7.2, 2.7, 1.9, (-2.6, -0.6), 3); shingles(k, 8.8, 4.5, 4.55, 2.9, 0.4, 0.6); shingles(k, 7.4, 4.4, 4.55, 3.1, -2.6, -0.7, 90)
    k.prism([(-4.6, 4.55), (-0.6, 4.55), (-2.6, 7.4)], -4.36, -4.16, RAVPL); [k.tube([(-2.6 + s * 1.9, -4.42, 4.7), (-2.6, -4.42, 7.4)], 0.11, TIMBER, n=4) for s in (-1, 1)]; k.box((3.0, 0.14, 0.15), (-2.6, -4.42, 5.4), paint=TIMBER); k.box((0.15, 0.14, 2.6), (-2.6, -4.42, 4.6), paint=TIMBER)
    # (The lookout.)
    x, y = 0.6, -1.9; k.drum(1.55, 1.45, 0, 2.6, 5, n=12, at=(x, y)); k.ring(1.56, 2.55, 0.2, (x, y)); k.cyl(1.38, 1.38, 5.8, (x, y, 2.7), n=12, paint=RAVPL); [k.box((0.15, 0.15, 5.8), (x + c * 1.4, y + s * 1.4, 2.7), rot=(0, 0, math.degrees(math.atan2(s, c))), paint=TIMBER) for c, s in ring(12, 1)]; [k.ring(1.46, z, 0.17, (x, y), n=12, paint=TIMBER_D) for z in (2.75, 4.7, 6.5, 8.35)]
    for i in range(8): a = -90 + i * 45; q = k.mark(); k.window(0, -1.4, 7.0, 0.55, 0.9); k.group(q, rot=(0, 0, a + 90)); k.group(q, loc=(x, y, 0))
    k.lathe([(2.0, 6.55), (1.85, 6.75), (1.2, 7.7), (0.55, 8.9), (0.06, 10.0)], (x, y, 1.85), 12, RAVR.rows[0]); [k.lathe([(r + 0.09, z - 0.12), (r + 0.02, z + 0.06)], (x, y, 1.85), 12, RAVR.rows[1]) for r, z in ((1.72, 6.98), (1.35, 7.5), (1.02, 8.05), (0.74, 8.6))]; k.cyl(0.06, 0.04, 0.9, (x, y, 11.75), n=5, paint=IRON); k.fin([(x, y, 12.45), (x + 0.6, y, 12.35)], [0.36, 0.1], [0.04, 0.03], RAVBLUE, side=(0, 0, 1))
    # (The door under its blue cloth, the oriel over it.)
    k.round_door(-4.42, 1.35, 2.0, 0.12, x=-2.6, wood=True, deep=0.3); [k.fin([(-2.6 + s * 0.3, -4.75, 2.15), (-2.6 + s * 0.62, -4.72, 1.2), (-2.6 + s * 0.74, -4.7, 0.2)], [0.55, 0.36, 0.42], [0.12, 0.1, 0.12], RAVBLUE) for s in (-1, 1)]; [k.box((1.9, 0.35, 0.13 * (3 - i)), (-2.6, -4.75 - 0.3 * i, 0), paint=st.trim) for i in range(3)]
    k.lathe([(0.1, 2.4), (0.75, 2.95), (0.8, 4.2), (0.92, 4.25), (0.5, 4.8), (0.05, 5.4)], (-4.75, -2.4, 0), 9, RAVPL); k.lathe([(0.95, 4.2), (0.52, 4.85), (0.04, 5.5)], (-4.75, -2.4, 0), 9, RAVR.rows[1]); [k.box((0.1, 0.5, 0.7), (-5.5, -2.4, 3.3), paint=PANE)]
    # (The gallery.)
    k.box((1.7, 4.8, 0.18), (5.7, 0.6, 2.6), paint=PLANK); [k.cyl(0.15, 0.14, 2.6, (6.35, yy, 0), n=6, paint=TIMBER) for yy in (-1.6, 0.6, 2.8)]; [k.box((0.12, 0.12, 0.85), (6.45, yy, 2.75), paint=TIMBER) for yy in (-1.7, -0.6, 0.6, 1.8, 2.9)]; k.box((0.13, 4.8, 0.12), (6.45, 0.6, 3.55), paint=TIMBER_D); [k.box((1.6, 0.12, 0.12), (5.7, yy, 3.55), paint=TIMBER_D) for yy in (-1.75, 2.95)]
    [k.box((0.95, 0.95, 2.0), (3.0, 1.9, 6.2), paint=st.tones[0]), k.box((1.15, 1.15, 0.22), (3.0, 1.9, 8.15), paint=st.trim)]; [k.window(xx, -1.72, 0.9, 0.7, 0.95) for xx in (2.8, 4.2)]
def terrace(k, pts, h=1.0):
    """A long retaining wall of big tawny stones."""
    for x, y in pts: k.cyl(0.52, 0.48, h + 0.1, (x, y, 0), n=8, paint=k.st.tones[1]); k.cyl(0.6, 0.56, 0.2, (x, y, h + 0.06), n=8, paint=k.st.trim)
    for a, b in zip(pts, pts[1:]): k.wall(a, b, 0, h, 3, max(3, round(math.dist(a, b) / 0.75)), thick=0.6, top=k.st.trim)
def bed(k, x, y, turn, kind):
    def f():
        k.box((3.4, 1.0, 0.2), (0, 0, 0), paint=EARTH); [k.box((3.6, 0.12, 0.28), (0, s * 0.55, 0), paint=TIMBER) for s in (-1, 1)]
        for i in range(5):
            X = -1.35 + 0.68 * i
            if kind == 0: k.cyl(0.08, 0.07, 0.28, (X, 0, 0.18), n=6, paint=TUSK); k.lathe([(0.27, 0), (0.24, 0.12), (0.1, 0.22), (0.01, 0.24)], (X, 0, 0.42), 9, BHRED if i % 2 else PODSH)
            elif kind == 1: [k.fin([(X, 0, 0.18), (X + math.cos(a) * 0.24, math.sin(a) * 0.24, 0.52), (X + math.cos(a) * 0.42, math.sin(a) * 0.42, 0.4)], [0.12, 0.24, 0.02], [0.04, 0.04, 0.02], JLEAF2, side=(-math.sin(a), math.cos(a), 0)) for a in (j * math.tau / 5 + i for j in range(5))]
            else: k.ball(0.26, (X, 0, 0.32), paint=BUSH, sub=1, jitter=0.05); [k.ball(0.11, (X + math.cos(j * 2.1) * 0.16, math.sin(j * 2.1) * 0.16 - 0.04, 0.56), paint=RAVPUR, sub=1) for j in range(3)]
    at(k, f, x, y, turn)
def dummy(k, x, y, turn=0): at(k, lambda: (k.cyl(0.08, 0.08, 1.7, (0, 0, 0), n=6, paint=TIMBER), k.box((0.62, 0.36, 0.72), (0, 0, 0.75), paint=STRAW, taper=1.15, jitter=0.03), k.tube([(-0.7, 0, 1.32), (0.7, 0, 1.32)], 0.09, STRAW, n=6), k.ball(0.23, (0, 0, 1.78), paint=CANV, sub=1), k.ring(0.38, 1.0, 0.08, n=8, paint=TIMBER_D)), x, y, turn)
def target(k, x, y, turn=0): at(k, lambda: ([k.tube([(s * 0.5, 0.2, 0), (s * 0.18, 0, 1.7)], 0.07, TIMBER, n=5) for s in (-1, 1)], k.tube([(0, 0.8, 0), (0, 0, 1.6)], 0.07, TIMBER, n=5), [k.cyl(r, r, 0.12 + 0.03 * i, (0, -0.06, 1.15), rot=(90, 0, 0), n=14, paint=p) for i, (r, p) in enumerate(((0.62, STRAW), (0.42, BHRED), (0.24, CANV), (0.1, BHRED)))]), x, y, turn)
def watertower(k):
    [k.tube([(a * 1.05, b * 1.05, 0), (a * 0.6, b * 0.6, 3.0)], [0.15, 0.12], TIMBER, n=6) for a in (-1, 1) for b in (-1, 1)]; [k.box((1.7, 0.1, 0.12), (0, s * 0.86, 1.3), paint=TIMBER_D) for s in (-1, 1)]; [k.box((0.1, 1.7, 0.12), (s * 0.86, 0, 1.3), paint=TIMBER_D) for s in (-1, 1)]; k.box((2.0, 2.0, 0.15), (0, 0, 2.95), paint=PLANK)
    k.cyl(0.92, 0.86, 1.5, (0, 0, 3.1), n=14, paint=PLANK); [k.ring(0.94, z, 0.09, n=14, paint=IRON) for z in (3.3, 4.2)]
    for i in range(10): a0, a1 = i / 10 * math.tau, (i + 1) / 10 * math.tau; v = [(math.cos(a0) * 1.12, math.sin(a0) * 1.12, 4.55), (math.cos(a1) * 1.12, math.sin(a1) * 1.12, 4.55), (0, 0, 5.5), (0, 0, 4.5)]; k.mesh(v, [[0, 1, 2], [1, 0, 3], [0, 2, 3], [2, 1, 3]], BHRED if i % 2 else RAVPL)

def ravenholdt():
    """Ravenholdt Manor: the assassins' house in the hills, its terraced garden, the striped water tower, targets and straw men in the yard."""
    k = Town('lm_pl_ravenholdt', 1102, RAVST); at(k, lambda: manor(k), 2.6, 4.8, -6, 1.02)
    terrace(k, [(-11.0, 1.8), (-10.4, -2.0), (-7.4, -4.6)]); terrace(k, [(-6.2, -5.4), (-2.6, -7.6), (0.6, -7.8)]); [bed(k, x, y, t, kd) for x, y, t, kd in ((-8.0, -1.2, 30, 0), (-6.6, -2.9, 30, 1), (-4.2, -4.6, 24, 2), (-1.2, -5.8, 8, 0), (-7.4, 1.4, 30, 2))]
    at(k, lambda: watertower(k), -8.4, 6.2, 14); [dummy(k, x, y, t) for x, y, t in ((6.6, -3.4, 10), (8.2, -4.2, -20), (9.8, -3.2, 30))]; target(k, 7.0, -7.0, 160); target(k, 9.2, -6.6, 190)
    for x, y in ((-3.2, -2.6), (2.0, -4.2), (4.6, -7.6)): k.cyl(0.14, 0.1, 2.3, (x, y, 0), n=7, paint=IRON); k.cyl(0.22, 0.18, 0.2, (x, y, 0), n=7, paint=k.st.foot); k.box((0.34, 0.34, 0.42), (x, y, 2.3), paint=PANE, taper=1.15); k.hip(0.42, 0.42, 2.72, 0.24, DARK_R, at=(x, y), rows=1, over=0.08); [k.box((0.05, 0.05, 0.44), (x + a * 0.18, y + b * 0.18, 2.3), paint=IRON) for a in (-1, 1) for b in (-1, 1)]
    for i in range(16): t = i / 15; x, y = -0.6 + 3.2 * t + math.sin(t * 5) * 0.4, -1.4 - 8.6 * t; [k.cyl(0.42 * k.r.uniform(0.8, 1.1), 0.36, 0.08, (x + q * 0.62 + k.r.uniform(-0.1, 0.1), y, 0), n=6, paint=k.st.tones[(i + int(q)) % 3]) for q in (-1, 0, 1)]
    k.crates([(8.6, 1.0, 0.8, 8), (9.4, 1.4, 0.6, 36)]); k.barrel(8.4, 2.0); k.barrel(-6.4, 7.0); [leaftree(k, x, y, h, GOLDLEAF, i) for i, (x, y, h) in enumerate(((-11.2, 5.0, 4.4), (-4.8, 9.4, 4.8), (11.4, 6.4, 4.6)))]; [k.bush(x, y, s) for x, y, s in ((-3.0, 1.6, 0.6), (9.8, 4.0, 0.7), (-9.8, 3.6, 0.6), (3.2, -9.0, 0.6))]; return k


# ---- Blackhoof Village -----------------------------------------------------------------------------------------------------------
def lacing(k, prof, turn, n=8):
    """The seam where two hides are laced: a dark line down the cone with stitches across it."""
    q = k.mark(); pts = [(0, -r * 1.02, z) for r, z in prof]; k.tube(pts, 0.05, BHLACE, n=4)
    for i in range(n):
        t = (i + 0.5) / n * (len(prof) - 1); a = int(t); f = t - a; y = pts[a][1] + (pts[a + 1][1] - pts[a][1]) * f; z = pts[a][2] + (pts[a + 1][2] - pts[a][2]) * f; k.box((0.34, 0.09, 0.07), (0, y - 0.02, z), paint=BHLACE)
    k.group(q, rot=(0, 0, turn))
def mark_(k, r, z, turn, s=0.5, tilt=30):
    """The tribe's mark: a red ring with a bar through it."""
    q = k.mark(); k.tube([(math.cos(a) * s, 0, math.sin(a) * s) for a in (i / 12 * math.tau for i in range(13))], 0.07, BHRED, n=4, cap=False); k.box((s * 0.3, 0.08, s * 2.6), (0, 0, -s * 1.3), paint=BHRED); k.group(q, rot=(-tilt, 0, 0)); k.group(q, loc=(0, -r, z)); k.group(q, rot=(0, 0, turn))
def tepeeh(k, r=1.9, h=4.2, awns=2):
    """A tepee of tan hides laced up its seams, poles crossed out of its head, its skirt lifted on props."""
    prof = [(r, 0), (r * 0.72, h * 0.3), (r * 0.44, h * 0.62), (r * 0.17, h * 0.95)]; k.cone(prof, 9, BHHIDE, seams=False); [lacing(k, prof, a) for a in (50, 130, 210, 300)]; k.ring(r * 1.02, 0.02, 0.2, n=14, paint=BHDARK)
    [k.tube([(x, y, h * 0.86), (-x * 0.9 - y * 0.4, -y * 0.9 + x * 0.4, h * k.r.uniform(1.22, 1.4))], [0.07, 0.05], BEAM_L, n=4) for x, y in ring(8, r * 0.2)]
    k.prism([(-r * 0.3, 0), (r * 0.3, 0), (r * 0.2, h * 0.33), (0, h * 0.4), (-r * 0.2, h * 0.33)], -r * 1.02, -r * 0.45, VOID)
    for a in range(awns): t = (0, 120, 240)[a]; q = k.mark(); k.fin([(0, -r * 0.62, h * 0.46), (0, -r * 1.2, h * 0.36), (0, -r * 1.72, h * 0.31)], [r * 0.7, r * 1.1, r * 1.35], [0.09] * 3, BHHIDE, side=(1, 0, 0)); [k.tube([(s * r * 0.62, -r * 1.68, 0), (s * r * 0.62, -r * 1.68, h * 0.34)], 0.07, BEAM_L, n=5) for s in (-1, 1)]; k.box((r * 1.38, 0.09, 0.1), (0, -r * 1.7, h * 0.3), paint=BHLACE); k.group(q, rot=(0, 0, t))
    mark_(k, r * 0.66, h * 0.44, 90, 0.34, 24)
def bighut(k):
    """The chief's: a great tepee with a humped lodge laced to either side."""
    tepeeh(k, 2.4, 5.4, 1)
    for s in (-1, 1): at(k, lambda: humped(k, 3.0, 2.2, 1.7), s * 3.0, 0.5, 90 * s + 90 * s * 0.0)
def humped(k, L=5.0, w=2.6, h=1.9, skirt=True):
    """A long low lodge: hides sagging over a row of bent poles, propped open along one side."""
    n = 6; M = 9; g = []
    for i in range(n + 1): y = -L / 2 + L * i / n; H = h * (1 + 0.14 * math.cos(i * math.pi)) * (0.82 if i in (0, n) else 1); g += [(math.cos(a) * w / 2 * (1.05 - 0.1 * (i in (0, n))), y, max(0, math.sin(a)) ** 0.8 * H) for a in (math.pi * j / (M - 1) for j in range(M))]
    k.mesh(g, [[i * M + j, i * M + j + 1, i * M + M + j + 1, i * M + M + j] for i in range(n) for j in range(M - 1)] + [[n * M + j for j in range(M)], [j for j in range(M - 1, -1, -1)]], BHHIDE)
    for i in range(0, n + 1, 2): k.tube([(p[0] * 1.03, p[1], p[2] * 1.03) for p in g[i * M:i * M + M]], 0.075, BHLACE if i % 4 else BHDARK, n=4)
    k.prism([(-w * 0.24, 0), (w * 0.24, 0), (w * 0.18, h * 0.56), (0, h * 0.68), (-w * 0.18, h * 0.56)], -L / 2 - 0.05, -L / 2 + 0.4, VOID); [k.tusk(s * w * 0.32, -L / 2 - 0.12, h * 0.95, (-s * 0.24, 0), 0.12, 1) for s in (-1, 1)]
def tallhut(k, h=6.0, r=1.9):
    """A tower of hide in three laced tiers, open at its head, an awning to each side."""
    z = 0; R = r
    for t in range(3): H = h * (0.4, 0.33, 0.27)[t]; prof = [(R, z), (R * 0.82, z + H * 0.55), (R * 0.72, z + H)]; k.cone(prof, 9, BHHIDE if t != 1 else P('#80603f', '#9c7a54', 0.6, 0.4), seams=False); [lacing(k, prof, a + 30 * t, 4) for a in (45, 135, 225, 315)]; k.ring(R * 0.76, z + H - 0.1, 0.18, n=12, paint=BHDARK); z += H; R *= 0.8
    k.disc(R * 0.8, (0, 0, z + 0.09), n=10, paint=VOID); [k.tube([(x, y, z - 0.6), (x * 1.35, y * 1.35, z + 0.8)], [0.08, 0.05], BEAM_L, n=4) for x, y in ring(7, R * 0.88)]
    for a in range(4): q = k.mark(); k.fin([(0, -r * 0.7, h * 0.42), (0, -r * 1.3, h * 0.34), (0, -r * 1.75, h * 0.31)], [r * 0.6, r * 0.9, r * 1.05], [0.08] * 3, BHHIDE); [k.tube([(s * r * 0.48, -r * 1.72, 0), (s * r * 0.48, -r * 1.72, h * 0.33)], 0.07, BEAM_L, n=5) for s in (-1, 1)]; k.box((r * 1.08, 0.09, 0.1), (0, -r * 1.74, h * 0.3), paint=BHLACE); k.group(q, rot=(0, 0, 90 * a))
    k.prism([(-0.5, 0), (0.5, 0), (0.4, 1.5), (0, 1.75), (-0.4, 1.5)], -r * 1.03, -r * 0.5, VOID); mark_(k, r * 0.74, h * 0.52, 45, 0.34, 10)
def beakhut(k, h=6.4):
    """The one that leans: a curved horn of hide in ribbed tiers, its peak bent over like a beak."""
    n = 9; q = spline([(0, 0, 0), (0.1, 0.1, h * 0.3), (0.5, 0.2, h * 0.62), (1.5, 0.1, h * 0.96), (2.9, 0, h * 0.94), (3.7, 0, h * 0.72)], 4); N = len(q); R = lambda t: 1.75 * (1 - t) ** 0.62 + 0.05
    for i in range(N - 1): t0, t1 = i / (N - 1), (i + 1) / (N - 1); k.tube([q[i], q[i + 1]], [R(t0) * 1.06, R(t1) * 0.98], BHHIDE if i % 2 else P('#806142', '#9c7c58', 0.6, 0.4), n=n)
    for i in range(1, N - 2, 2): k.tube([(q[i].x + math.cos(a) * R(i / (N - 1)) * 1.07, q[i].y + math.sin(a) * R(i / (N - 1)) * 1.07, q[i].z - math.cos(a) * 0.12 * i / 2) for a in (j / 12 * math.tau for j in range(13))], 0.08, BHLACE, n=4, cap=False)
    k.prism([(-0.5, 0), (0.5, 0), (0.42, 1.4), (0, 1.7), (-0.42, 1.4)], -1.9, -1.1, VOID); [k.tusk(s * 0.8, -1.85, 2.0, (-s * 0.45, 0), 0.15, 2) for s in (-1, 1)]; [k.tube([(-0.2, s * 1.3, 0), (0.7, s * 0.7, h * 0.7)], 0.08, BEAM_L, n=5) for s in (-1, 1)]
def windbreak(k, x, y, turn=0, w=1.6, h=1.5, emblem=True):
    """A hide laced on a frame of two leaning posts, the tribe's mark daubed on it in red."""
    def f():
        [k.tube([(s * w / 2, 0, 0), (s * w * 0.56, 0.12, h * 1.18)], 0.08, BEAM_L, n=5) for s in (-1, 1)]; k.fin([(-w * 0.47, 0.03, h * 0.6), (0, 0, h * 0.55), (w * 0.47, 0.03, h * 0.6)], [h * 0.86, h * 0.76, h * 0.86], [0.07] * 3, BHHIDE, side=(0, 0, 1)); [k.tube([(s * w * 0.46, 0.02, h * z), (s * w * 0.56, 0.05, h * z)], 0.04, BHLACE, n=4) for s in (-1, 1) for z in (0.3, 0.6, 0.9)]
        if emblem: k.tube([(math.cos(a) * h * 0.2, -0.06, h * 0.56 + math.sin(a) * h * 0.2) for a in (i / 10 * math.tau for i in range(11))], 0.045, BHRED, n=4, cap=False); k.box((h * 0.09, 0.05, h * 0.6), (0, -0.05, h * 0.26), paint=BHRED)
    at(k, f, x, y, turn)
def sacks(k, spots): [k.ball(s, (x, y, s * 0.6), scale=(1, 0.8, 0.95), paint=SACK if i % 2 else BHHIDE, sub=1, jitter=0.03) for i, (x, y, s) in enumerate(spots)]

def blackhoof():
    """Blackhoof Village: the Grimtotem's hide huts in the marsh: the leaning tower, the tall one, two tepees, the long lodge, the chief's, and
    marked windbreaks all round them."""
    k = Town('lm_pl_blackhoof', 1103)
    at(k, lambda: beakhut(k), -9.0, 2.6, 10); at(k, lambda: bighut(k), -3.4, 9.2, -8, 0.95); at(k, lambda: humped(k, 5.4, 2.9, 2.1), 5.4, 6.4, 32); at(k, lambda: tepeeh(k), -1.6, 0.6, -18); at(k, lambda: tallhut(k), 4.0, -5.4, 14); at(k, lambda: tepeeh(k, 1.9, 4.3, 2), 9.6, -7.6, 34)
    for i, (x, y, t) in enumerate(((-12.0, -0.6, 70), (-11.8, 6.0, 110), (-7.6, 6.4, 20), (-6.4, -1.6, -12), (-8.2, -2.6, 24), (2.0, 5.2, 50), (2.2, 11.6, -30), (8.8, 9.0, -50), (9.8, 5.4, -80), (8.6, 2.2, 10), (6.4, 1.6, -14), (0.2, -3.6, -36), (-1.4, -6.0, -58), (1.4, -9.2, -20), (6.6, -9.8, 16), (12.4, -4.6, 74), (8.0, -3.4, -10), (12.6, 1.2, 96), (-4.2, -4.8, 8), (-9.6, 10.0, 150))): windbreak(k, x, y, t, 1.7, 1.55, i % 3 != 2)
    [k.torch(x, y) for x, y in ((-3.6, -1.8), (1.2, 2.0), (6.8, -7.0), (-6.4, 4.4))]; sacks(k, ((2.4, -1.6, 0.4), (2.9, -1.9, 0.34), (-6.6, 1.0, 0.4), (7.4, 4.0, 0.42), (7.9, 3.6, 0.32))); k.pots([(0.6, 3.6, 0.34), (1.1, 3.4, 0.26)]); k.fire(1.8, -0.4, 1.0)
    [deadtree(k, x, y, h, seed=i) for i, (x, y, h) in enumerate(((-12.2, 3.0, 4.8), (11.0, 8.6, 5.2), (-5.4, -8.4, 5.0), (4.8, -11.6, 4.4)))]
    for x, y, r in ((-7.0, -5.8, 1.7), (0.6, -7.6, 1.2)): k.flowpool(x, y, r * 1.3, r, x, P('#3c4a3a', '#4e5e48', 0.9, 0.2), EARTH)
    return k


# ---- The Hatchet Hills -----------------------------------------------------------------------------------------------------------
def amani(k, r=1.9, tall=1.0, burnt=False):
    if not burnt: trollhut(k, 0, 0, r, 0, tall=tall); return
    n = 14
    for i in range(n): a = (i + 0.5) / n * math.tau - math.pi / 2; k.box((r * 0.42, 0.24, r * 0.6 * k.r.uniform(0.3, 1.1)), (math.cos(a) * r * 0.96, math.sin(a) * r * 0.96, 0), rot=(k.r.uniform(-6, 6), 0, math.degrees(a) + 90), paint=CHARW) if i % 5 != 2 else None
    k.disc(r * 0.86, (0, 0, 0.05), n=14, paint=CHARW); [k.tube([(c * r, s * r, r * 0.4), (c * r * 0.2, s * r * 0.2, r * 1.5)], [0.1, 0.05], CHARW, n=5) for c, s in (ring(6, 1)[i] for i in (0, 1, 3, 4))]; [k.box((0.2, r * 1.6, 0.18), (q * 0.4, 0, 0.12), rot=(9 * q, 0, 50 * q), paint=CHARW) for q in (-1, 1)]; [k.tube(spline([(q * r * 0.5, -r * 1.22, 0), (q * r * 0.56, -r * 1.3, r * 0.4), (q * r * 0.36, -r * 1.34, r * 0.7)], 3), [0.2, 0.17, 0.02], TUSK, n=7) for q in (-1, 1)]
def amanitall(k, r=2.5):
    """The big ones: a deck on posts all round, one leaf roof over another, a spiked crown."""
    n = 14; k.cyl(r * 1.42, r * 1.42, 0.2, (0, 0, 0.75), n=n, paint=OLDWOOD); [k.cyl(0.15, 0.13, 1.35, (x, y, 0), n=6, paint=BHDARK) for x, y in ring(n, r * 1.38)]
    for i in range(n): a, b = ring(n, r * 1.38)[i], ring(n, r * 1.38)[(i + 1) % n]; k.tube([(*a, 1.25), (*b, 1.25)], 0.06, BHDARK, n=4) if i not in (n * 3 // 4, n * 3 // 4 - 1) else None
    m = k.mark(); trollhut(k, 0, 0, r * 0.98, 0, tall=0.95); trollhut_up = k.mark(); trollhut(k, 0, 0, r * 0.56, 0, tall=0.8); k.group(trollhut_up, loc=(0, 0, r * 1.2)); k.group(m, loc=(0, 0, 0.9)); [k.box((1.5, 0.4, 0.85 - 0.2 * i), (0, -r * 1.42 - 0.2 - 0.36 * i, 0), paint=OLDWOOD if i % 2 else BHDARK) for i in range(4)]
def trollruin(k, pts, h=1.7):
    """Their old wall: squared blocks on a stepped foot, a square pillar at each end, its top fallen."""
    r = k.r
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        L = math.dist((ax, ay), (bx, by)); t = math.degrees(math.atan2(by - ay, bx - ax)); mx, my = (ax + bx) / 2, (ay + by) / 2; k.box((L + 0.7, 1.15, 0.3), (mx, my, 0), rot=(0, 0, t), paint=HATSTD); k.box((L + 0.3, 0.85, 0.28), (mx, my, 0.3), rot=(0, 0, t), paint=HATST); n = max(2, round(L / 0.75))
        for i in range(n):
            f = (i + 0.5) / n
            for j in range(3):
                if r.random() < 0.3 * j and 0 < i: break
                k.box((L / n - 0.05, 0.6, h * 0.27), (ax + (bx - ax) * f, ay + (by - ay) * f, 0.56 + j * h * 0.275), rot=(0, r.uniform(-2, 2), t + r.uniform(-2, 2)), paint=HATST if (i + j) % 3 else HATSTD, bevel=0.04)
    for i, (x, y) in enumerate(pts): H = h * (1.5 if i % 2 == 0 else 0.95); k.box((0.95, 0.95, H), (x, y, 0), paint=HATST, taper=0.9, bevel=0.05); k.box((1.15, 1.15, 0.24), (x, y, H * 0.62), paint=HATSTD); k.box((0.5, 1.02, 0.4), (x, y, H * 0.72), paint=HATSTD); k.box((1.1, 1.0, 0.3), (x, y, H), rot=(4, 6, 0), paint=HATST) if i % 2 == 0 else None

def hatchet():
    """The Hatchet Hills: the Shadowpine trolls' village: three high huts on decks, three low ones, two burnt out, among the walls of a ruin."""
    k = Town('lm_pl_hatchethills', 1104)
    at(k, lambda: amani(k, 1.7), 6.6, 11.4, 10); at(k, lambda: amani(k, 1.6), 1.6, 11.0, -12); at(k, lambda: amani(k, 1.7), -8.6, 0.8, 24); at(k, lambda: amanitall(k, 2.3), 2.8, 4.4, 6); at(k, lambda: amanitall(k, 2.2), 9.6, -4.6, -20); at(k, lambda: amanitall(k, 2.2), -8.6, -6.6, 20); at(k, lambda: amani(k, 1.7, burnt=True), -2.8, -8.4, 10); at(k, lambda: amani(k, 1.5, burnt=True), 1.6, -9.6, -30)
    trollruin(k, [(8.2, 7.6), (11.0, 5.4), (12.0, 2.0)]); trollruin(k, [(-12.4, -2.6), (-12.8, 1.6)]); trollruin(k, [(-5.0, -2.8), (-1.2, -2.2)], 1.5)
    [spear(k, x, y, 2.5, i % 2 == 0, BHRED if i % 3 == 0 else None) for i, (x, y) in enumerate(((0.2, 0.4), (5.8, 0.0), (6.6, 0.6), (-5.6, 1.8), (-5.0, -5.6), (4.4, -6.4), (5.0, -7.0), (-0.6, 7.0)))]
    for x, y, s in ((-1.8, 1.6, 0.55), (-2.8, 2.2, 0.45), (6.4, -8.8, 0.5)): k.lathe([(s * 0.8, 0), (s, s * 0.5), (s * 0.72, s * 1.4), (s * 0.95, s * 1.9)], (x, y, 0), 10, BHDARK); k.cyl(s * 0.98, s * 0.98, 0.08, (x, y, s * 1.88), n=10, paint=BHHIDE); [k.ring(s * 0.99, s * z, 0.07, (x, y), n=10, paint=BHRED) for z in (0.5, 1.7)]
    [k.box((0.8, 0.16, 1.1), (x, y, 0), rot=(-8, 0, t), paint=HATST, taper=0.86, bevel=0.05) for x, y, t in ((-3.8, 5.4, 20), (4.6, -2.8, -12))]; [k.box((0.22, 2.0, 0.2), (x, y, 0.05), rot=(5, 0, t), paint=CHARW) for x, y, t in ((-0.6, -6.6, 40), (-0.2, -10.4, -20), (-4.8, -10.2, 70))]
    k.fire(0.4, -4.6, 1.2); [k.torch(x, y) for x, y in ((-1.0, 9.0), (6.4, -2.0))]; [k.skull(x, y, 0.05, 0.28, t) for x, y, t in ((1.6, -4.0, 30), (-0.4, -5.6, -40))]
    [leaftree(k, x, y, h, JLEAF, i, DEADW) for i, (x, y, h) in enumerate(((-6.4, 9.6, 5.2), (-10.4, 6.0, 4.8), (10.8, 9.6, 5.0)))]; return k


# ---- the ogres: the Barrier Hills, Bloodmaul Camp, Boulder'mok ---------------------------------------------------------------------
def shroomhut(k, r=2.3, tiers=1):
    """The Barrier Hills' hut: a dome of mossy hides, two banded tusks taller than it, purple mushrooms sprouting from its crown."""
    k.ogredome(0, 0, r, 0, 0, tiers); top = r * (1.45 if tiers == 1 else 2.15)
    for s in (-1, 1): k.tube(spline([(s * r * 0.62, 0.1, top * 0.72), (s * r * 0.98, 0.1, top * 1.05), (s * r * 0.9, 0, top * 1.5), (s * r * 0.5, 0, top * 1.95)], 3), [0.34, 0.33, 0.3, 0.26, 0.22, 0.17, 0.12, 0.07, 0.01], TUSK, n=7); [k.tube([(s * r * a, 0.08, top * z - 0.09), (s * r * a, 0.07, top * z + 0.1)], 0.36 - 0.05 * i, OGRED if i % 2 else TEAL, n=8) for i, (a, z) in enumerate(((0.93, 0.98), (0.98, 1.2)))]
    for i, (a, d, s) in enumerate(((0.6, 0.35, 0.5), (2.4, 0.42, 0.4), (4.0, 0.3, 0.44), (5.2, 0.55, 0.32), (1.6, 0.62, 0.3))): x, y = math.cos(a) * r * d, math.sin(a) * r * d; z = top * (0.98 - 0.32 * d); k.cyl(s * 0.3, s * 0.24, s * 1.0, (x, y, z), n=7, paint=STEMV); k.lathe([(s, 0), (s * 0.96, s * 0.2), (s * 0.55, s * 0.55), (s * 0.05, s * 0.66)], (x, y, z + s * 0.85), 12, CAPV)
    k.moss([(math.cos(a) * r * 0.8, math.sin(a) * r * 0.8, top * 0.72, 0.5) for a in (0.4, 2.0, 3.6, 5.0)])
def spikehut(k, r=2.9, tiers=2, n=7, h=3.4):
    """An ogre lord's: two tiers of banded hide in a ring of leaning steel blades and tusks."""
    k.ogredome(0, 0, r, 0, 4, tiers)
    for i in range(n): a = (i + 0.5) / n * math.tau - math.pi / 2; c, s = math.cos(a), math.sin(a); k.fin([(c * r * 1.12, s * r * 1.12, 0), (c * r * 1.42, s * r * 1.42, h * 0.55), (c * r * 1.22, s * r * 1.22, h * 1.15)], [0.75, 0.7, 0.03], [0.32, 0.26, 0.03], TUSK if i % 2 else DARKBLADE, side=(-s, c, 0), sharp=True); k.ring(0.42, h * 0.3, 0.16, (c * r * 1.27, s * r * 1.27), n=8, paint=OGRED)
def ogretower(k, h=5.6, hide=OGPALE, moss=False, blades=DARKBLADE):
    """The clan's watchtower: fat legs of hide and stone leaning together, a deck of thick boards painted red, a horned mast, skulls hung under it."""
    for s in (-1, 1):
        for b in (-1, 1):
            for i in range(5): t = i / 5 * math.tau; X, Y = s * 1.6 + math.cos(t) * 0.36, b * 1.3 + math.sin(t) * 0.36; k.tube([(X, Y, 0), (X * 0.78, Y * 0.8, h * 0.36), (X * 0.62, Y * 0.66, h * 0.7)], [0.3, 0.25, 0.22], hide if (i + s) % 2 else OGHIDE, n=6)
            [k.tube([(s * 1.6 * q, b * 1.3 * (q + 0.02), h * z_ - 0.08), (s * 1.6 * q, b * 1.3 * (q + 0.02), h * z_ + 0.08)], 0.66 - 0.1 * j, OGRED, n=9) for j, (q, z_) in enumerate(((0.9, 0.16), (0.72, 0.48)))]
    k.fire(0, 0.1, 0.9)
    z = h * 0.68; k.box((3.0, 2.8, 0.36), (0, 0, z), rot=(0, 3, 0), paint=MAULW); [k.box((3.2, 0.3, 0.7), (0, b * 1.42, z + 0.2), rot=(0, 3, 0), paint=MAULW) for b in (-1, 1)]; [k.box((0.3, 2.8, 0.7), (s * 1.55, 0, z + 0.2 - s * 0.08), paint=MAULW) for s in (-1, 1)]; [k.box((0.4, 0.4, 0.8), (x, -1.48, z + 0.16), paint=OGRED) for x in (-1.1, 0, 1.1)]
    k.fin([(-0.9, -1.62, z + 0.3), (0, -1.66, z - 0.3), (0.9, -1.62, z + 0.3)], [0.5, 1.3, 0.5], [0.07] * 3, OGRED, side=(0, 0, 1)); [k.fin([(s * 1.72, -0.9, z + 0.3), (s * 1.78, 0, z - 0.2), (s * 1.72, 0.9, z + 0.3)], [0.4, 1.1, 0.4], [0.07] * 3, OGRED, side=(0, 0, 1)) for s in (-1, 1)]; [k.tube([(s * 1.3, 1.1, z + 0.3), (s * 1.9, 1.2, z + h * 0.24), (s * 1.3, 1.1, z + h * 0.46)], [0.26, 0.2, 0.02], TUSK, n=7) for s in (-1, 1)]
    k.cyl(0.2, 0.15, h * 0.42, (0.3, 0.4, z + 0.2), n=6, paint=MAULW); k.skull(0.3, 0.12, z + h * 0.36, 0.4); k.fin([(0.3, 0.4, z + h * 0.4), (0.9, 0.4, z + h * 0.52), (1.3, 0.4, z + h * 0.62)], [0.6, 0.4, 0.02], [0.12, 0.1, 0.02], blades); k.fin([(0.3, 0.4, z + h * 0.4), (-0.3, 0.4, z + h * 0.52), (-0.7, 0.4, z + h * 0.62)], [0.6, 0.4, 0.02], [0.12, 0.1, 0.02], blades)
    k.tube([(0, -0.1, z), (0, -0.1, z - h * 0.16)], 0.05, IRON, n=4); k.skull(0, -0.3, z - h * 0.26, 0.34); k.tube([(0.4, -1.75, 0), (0.4, -1.55, z + 0.3)], 0.07, MAULW, n=5); k.tube([(-0.3, -1.75, 0), (-0.3, -1.55, z + 0.3)], 0.07, MAULW, n=5); [k.box((0.8, 0.09, 0.1), (0.05, -1.72 + 0.02 * i, 0.4 + 0.45 * i), paint=MAULW) for i in range(int(z / 0.45))]
    if moss: k.moss([(s * 1.2, 0.3, z + 0.6, 0.5) for s in (-1, 1)]); k.podshroom(1.1, 0.9, 0.4); k.group(k.mark())
def dolmen(k, w=2.0, h=2.2, paint=DOLM, n=2):
    """Two tan stones and a third across them."""
    for i in range(n): x = -w / 2 + w * i / (n - 1); k.box((0.62, 0.6, h), (x, 0, 0), rot=(0, (i % 2) * 4 - 2, 6 * i), paint=paint, taper=0.84, jitter=0.07, bevel=0.06)
    k.box((w + 1.0, 0.7, 0.46), (0, 0, h - 0.04), rot=(0, 3, 2), paint=paint, taper=0.94, jitter=0.07, bevel=0.06)
def skullpile(k, x, y, n=9, s=0.24):
    for i in range(n): a = i * 2.4; d = 0.16 * i ** 0.5 * 1.5; k.skull(x + math.cos(a) * d, y + math.sin(a) * d, max(0, 0.5 - d * 0.8), s, i * 50)
def ogrebanner(k, x, y, h=3.2, c=OGRED):
    k.cyl(0.1, 0.08, h, (x, y, 0), n=6, paint=MAULW); k.box((1.2, 0.1, 0.12), (x, y, h - 0.3), paint=MAULW); k.prism([(x - 0.5, h - 0.25), (x + 0.5, h - 0.25), (x + 0.46, h * 0.36), (x + 0.2, h * 0.44), (x, h * 0.28), (x - 0.24, h * 0.42), (x - 0.46, h * 0.34)], y - 0.12, y - 0.05, c); [k.prism([(x - 0.42 + q, h * 0.8 - 0.3 * i), (x - 0.1 + q, h * 0.76 - 0.3 * i), (x - 0.42 + q, h * 0.71 - 0.3 * i)], y - 0.16, y - 0.1, OGOR if c is OGRED else VOID) for i in range(3) for q in (0, 0.5)]; k.skull(x, y - 0.12, h - 0.1, 0.26)

def barrier():
    """The Barrier Hills: ogres dug in above Terokkar's marsh side: the lord's ring of spikes, four mushroom-grown huts, three towers."""
    k = Town('lm_pl_barrierhills', 1105); BR = P('#5c7a76', '#7c9a92', 0.5, 0.4, '#4c6864')
    at(k, lambda: spikehut(k, 2.6, 2, 9, 3.8), -7.4, -6.6, -16); at(k, lambda: shroomhut(k, 2.2), -9.4, 3.0, 24); at(k, lambda: shroomhut(k, 2.2), 4.4, 9.6, -6); at(k, lambda: shroomhut(k, 2.1), 6.6, 3.0, -30); at(k, lambda: shroomhut(k, 2.0), 1.2, -3.6, 8)
    at(k, lambda: ogretower(k, 6.0, OGPALE, True), -3.0, 1.2, 10); at(k, lambda: ogretower(k, 6.0, OGPALE, True), -1.8, 8.4, -8); at(k, lambda: ogretower(k, 6.0, OGPALE, True), 11.4, 7.6, -24)
    for x, y, r, h in ((-12.0, 8.0, 1.8, 2.6), (9.4, -4.6, 1.7, 2.2), (12.0, 0.6, 1.4, 2.0), (-5.6, 11.4, 1.5, 2.2)): k.crag(x, y, r, h, BR)
    [k.cage(x, y, 1.0, t) for x, y, t in ((5.2, -1.6, 12), (-5.4, 5.4, -20))]; [k.torch(x, y, 2.0) for x, y in ((-1.4, -7.4), (3.8, -6.8), (3.2, 5.4), (-6.8, 0.0))]; ogrebanner(k, 4.6, -8.2); ogrebanner(k, -2.0, -9.4); k.fire(4.6, -4.6, 1.3); skullpile(k, 7.4, -7.2); k.rib([(0.6, 2.6, 0), (1.2, 2.8, 0.9), (2.2, 2.6, 1.3)], 0.14, BONE); k.rib([(1.4, 1.8, 0), (2.0, 2.0, 0.8), (2.8, 1.8, 1.0)], 0.13, BONE)
    [k.podshroom(x, y, s) for x, y, s in ((-11.6, -1.4, 0.7), (-10.8, -0.8, 0.45), (9.2, 11.0, 0.7), (8.4, 0.2, 0.5))]; k.shroomtree(-12.0, -3.6, 4.6, 2.0); return k
def bloodmaul():
    """Bloodmaul Camp: a hut crowned with tall blades, the two-tiered one, three towers and a den, among dolmens of tan stone."""
    k = Town('lm_pl_bloodmaulcamp', 1106)
    def bladed(): k.ogredome(0, 0, 2.3, 0, 0); [k.fin([(math.cos(a) * 1.3, math.sin(a) * 1.3, 2.4), (math.cos(a) * 1.8, math.sin(a) * 1.8, 3.9), (math.cos(a) * 1.3, math.sin(a) * 1.3, 5.4)], [0.8, 0.7, 0.03], [0.24, 0.2, 0.03], STEELB if i % 2 else DARKBLADE, side=(-math.sin(a), math.cos(a), 0), sharp=True) for i, a in enumerate(j / 6 * math.tau + 0.5 for j in range(6))]
    at(k, bladed, -5.4, -2.6, 14); at(k, lambda: k.ogredome(0, 0, 2.5, 0, 4, 2), -5.0, 7.4, 10); at(k, lambda: ogretower(k, 5.8, OGPALE), 1.6, 10.0, -6); at(k, lambda: ogretower(k, 5.8), 6.0, 2.2, -20); at(k, lambda: ogretower(k, 5.4), -1.4, -8.6, 12); at(k, lambda: k.ogredome(0, 0, 1.4, 0, 3), 3.4, -10.2, -18)
    [at(k, lambda: dolmen(k, w, h, n=n), x, y, t) for x, y, t, w, h, n in ((-9.8, 2.4, 70, 2.0, 2.4, 2), (8.4, 8.0, -40, 2.2, 2.6, 2), (9.0, -3.8, 80, 3.2, 2.2, 3), (-8.4, -7.0, 30, 1.8, 2.0, 2))]; skullpile(k, 0.8, -1.2, 12, 0.26); skullpile(k, 4.4, -5.6); [k.cage(x, y, 1.05, t) for x, y, t in ((2.6, 5.4, 10), (-8.8, -2.0, -14))]
    [ogrebanner(k, x, y, 3.2, OGOR) for x, y in ((-2.0, -4.8), (3.6, -2.8), (-1.2, 4.6), (6.6, -8.0))]; k.fire(1.0, 1.6, 1.4); [k.torch(x, y, 2.0) for x, y in ((-2.6, 2.4), (5.6, -7.0))]; [Out.blade(k, x, y, h, 0.7, l) for x, y, h, l in ((-11.6, 6.4, 5.6, (1.4, 0.4)), (11.4, 4.0, 5.0, (-1.2, 0.6)), (7.8, 11.2, 5.4, (-1.0, 0.4)))]; return k
def bouldermok():
    """Boulder'mok: the Boulder'mok ogres' two towers and their hut in a ring of dolmens, bones and spears."""
    k = Town('lm_pl_bouldermok', 1107); at(k, lambda: ogretower(k, 6.2), 5.6, 4.6, -16); at(k, lambda: ogretower(k, 6.2), 0.2, -5.6, 8); at(k, lambda: k.ogredome(0, 0, 2.7, 0, 5), -5.4, 3.2, 20)
    [at(k, lambda: dolmen(k, w, h, n=n), x, y, t) for x, y, t, w, h, n in ((0.6, 8.4, 4, 2.6, 2.6, 2), (-8.4, -2.6, 66, 2.0, 2.2, 2), (8.4, -1.6, -70, 3.0, 2.4, 3))]; [k.cage(x, y, 1.05, t) for x, y, t in ((3.4, -1.0, 14), (-4.2, -4.6, -20))]
    for x, y, t in ((-1.2, 1.0, 20), (6.0, -5.2, -40)):
        def bones(): k.skull(0, -0.9, 0.05, 0.36); [k.rib([(s * 0.1, -0.4 + 0.32 * i, 0.3), (s * 0.5, -0.4 + 0.32 * i, 0.44), (s * 0.62, -0.4 + 0.32 * i, 0.02)], 0.07, BONE) for s in (-1, 1) for i in range(4)]; k.tube([(0, -0.6, 0.3), (0, 0.8, 0.22)], 0.09, BONE, n=5); [k.tube([(s * 0.2, 0.8, 0.12), (s * 0.4, 1.7, 0.08)], 0.08, BONE, n=5) for s in (-1, 1)]
        at(k, bones, x, y, t)
    [(k.cyl(0.42, 0.36, 0.46, (x, y, 0), n=8, paint=MAULW), k.cyl(0.46, 0.46, 0.09, (x, y, 0.46), n=8, paint=OGHIDE)) for x, y in ((1.4, 2.0), (2.6, 3.2), (0.4, 4.0))]; k.fire(1.6, 5.4, 1.1); [spear(k, x, y, 2.8, i % 2 == 1) for i, (x, y) in enumerate(((-2.8, 0.0), (-8.0, 5.6), (3.0, 6.8), (2.6, -7.0), (8.0, 1.2)))]; ogrebanner(k, -2.6, -7.0); ogrebanner(k, 3.0, -4.4); skullpile(k, -6.6, -0.6)
    [Out.blade(k, x, y, h, 0.7, l) for x, y, h, l in ((-9.4, 6.8, 5.4, (1.2, 0.2)), (9.6, 7.0, 5.8, (-1.4, 0)))]; return k


# ---- Mosswalker Village ----------------------------------------------------------------------------------------------------------
def leafcone(k, r, z, h, n=14, paint=ORLEAF, layers=2, tip=0.12):
    for j in range(layers):
        t = j / layers; q = r * (1 - t * 0.55); zz = z + h * t * 0.75; k.lathe([(q * 1.06, -0.14), (q, 0.0), (q * 0.58, h * 0.4), (r * tip if j == layers - 1 else q * 0.3, h * 0.62)], (0, 0, zz), n, paint if (j + n) % 2 == 0 else ORLEAF2, wob=lambda i, a, w: (a * (1.12 if i % 2 else 0.9), w - (0.24 if i % 2 and w < 0.05 else 0)))
def oraclehut(k, kind=1):
    """The oracles' hut: a skirt of broad leaves for its foot, an open storey of bent rails, a cone of leaves on it. 2 is the low one, all
    leaves in two tiers; 3 has a second small cone and a plank ramp."""
    if kind == 2:
        leafcone(k, 1.35, 0.55, 1.5, 12, ORLEAF, 1, 0.3); leafcone(k, 0.95, 1.35, 1.7, 12, ORLEAF2, 2)
        k.cyl(1.0, 0.95, 0.7, (0, 0, 0), n=10, paint=ORWOOD); [k.tube([(x, y, 0), (x * 0.9, y * 0.9, 1.0)], 0.08, ORWOOD, n=5) for x, y in ring(8, 1.2)]; k.prism([(-0.36, 0), (0.36, 0), (0.28, 0.85), (-0.28, 0.85)], -1.28, -0.6, VOID)
    else:
        k.lathe([(1.4, 0), (1.18, 0.5), (0.98, 1.1)], (0, 0, 0), 14, ORLEAF, wob=lambda i, a, z: (a * (1.08 if i % 2 else 0.93), z)); k.lathe([(1.5, 0.95), (1.36, 1.08), (1.3, 1.2)], (0, 0, 0), 14, ORLEAF2, wob=lambda i, a, z: (a * (1.1 if i % 2 else 0.95), z - (0.2 if i % 2 and z < 1 else 0))); k.cyl(1.2, 1.2, 0.13, (0, 0, 1.18), n=12, paint=ORWOOD)
        P_ = ring(8, 1.1); [k.tube([(x, y, 1.2), (x * 1.1, y * 1.1, 1.8), (x * 0.85, y * 0.85, 2.5)], 0.075, ORWOOD, n=5) for x, y in P_]; [k.tube([(*P_[i], 1.68), (*P_[(i + 1) % 8], 1.68)], 0.05, ORWOOD, n=4) for i in range(8) if i != 5]; leafcone(k, 1.5, 2.45, 1.5, 14, ORLEAF, 2); k.cyl(0.5, 0.4, 1.2, (0, 0, 1.25), n=8, paint=VOID)
        k.prism([(-0.36, 0), (0.36, 0), (0.28, 0.85), (-0.28, 0.85)], -1.42, -0.8, VOID)
        if kind == 3: leafcone(k, 0.72, 3.5, 1.1, 12, ORLEAF2, 1); k.box((0.75, 2.2, 0.1), (0.95, -1.75, 0.6), rot=(29, 0, 14), paint=ORWOOD); [k.box((0.75, 0.09, 0.07), (0.95 + 0.06 * i, -1.1 - 0.34 * i, 1.02 - 0.19 * i), rot=(29, 0, 14), paint=BHDARK) for i in range(5)]
    k.tube([(0, 0, 3.4 if kind == 1 else 2.6 if kind == 2 else 4.2), (0.12, 0, 3.95 if kind == 1 else 3.1 if kind == 2 else 4.8)], 0.06, ORWOOD, n=4)
def blaze(k, x, y, z, s=0.8): [k.lathe([(0.02, 0), (s * r, s * 0.35), (s * r * 0.75, s * 0.9), (0.01, s * h)], (x + a, y + b, z), 7, FIRE if i % 2 == 0 else FIRE_Y) for i, (a, b, r, h) in enumerate(((0, 0, 0.42, 1.9), (0.1, -0.2 * s, 0.26, 1.2), (-0.36 * s, 0.1, 0.24, 1.3), (0.34 * s, 0.16, 0.24, 1.1)))]
def oraclelamp(k, x, y, p=AQUA): k.cyl(0.1, 0.08, 1.4, (x, y, 0), n=6, paint=ORWOOD); [k.tube([(x, y, 1.3), (x + math.cos(a) * 0.3, y + math.sin(a) * 0.3, 1.6), (x + math.cos(a) * 0.16, y + math.sin(a) * 0.16, 2.0)], 0.05, ORWOOD, n=4) for a in (0.4, 2.5, 4.6)]; k.lathe([(0.02, 1.45), (0.19, 1.8), (0.02, 2.4)], (x, y, 0), 5, p)
def mosswalker():
    """Mosswalker Village: fifteen oracle huts of leaf and bent wood, sacked: fires in the thatch, pots and planks strewn, crystal lamps yet lit."""
    k = Town('lm_pl_mosswalker', 1108); hs = ((8.6, 10.6, 1, 10), (-8.4, 11.0, 1, -20), (2.0, -8.6, 1, 14), (6.0, -7.2, 1, -10), (-2.2, 7.6, 1, 6), (-12.2, 8.2, 1, -40), (-3.6, 11.6, 2, 0), (4.6, -12.0, 2, -10), (12.0, 3.0, 2, -60), (11.4, -5.8, 2, -40), (-3.4, 3.6, 2, 20), (-9.8, 3.0, 2, 40), (-5.4, -11.2, 3, 16), (-8.2, -5.2, 3, 34), (7.0, 3.2, 3, -20))
    [at(k, lambda: oraclehut(k, q), x, y, t, 1.1) for x, y, q, t in hs]
    for x, y, z, s in ((-8.4, 11.0, 3.2, 0.9), (6.0, -7.2, 3.2, 1.0), (-9.8, 3.0, 2.0, 0.8), (12.0, 3.0, 2.0, 0.9), (-2.2, 7.6, 3.4, 0.7)): blaze(k, x + 0.3, y - 0.5, z, s)
    for x, y, r in ((1.8, 0.8, 2.6), (-4.4, -4.6, 1.8), (8.4, -1.6, 1.6)): k.lathe([(r, 0), (r * 0.8, 0.05)], (x, y, 0), 14, ORMUD, wob=lambda i, a, z: (a * (0.82 + 0.3 * ((i * 0.618) % 1)), z))
    [oraclelamp(k, x, y) for x, y in ((-0.4, 3.4), (4.4, 0.2), (-5.6, -7.2), (8.8, 6.6), (0.4, -4.6), (-6.4, 6.4))]; oraclelamp(k, 1.8, 6.0, REDCR); k.cluster(-0.8, -1.4, 0, 1.0, AQUA, 6); k.cluster(9.4, -9.6, 0, 0.8, AQUA, 5)
    for x, y, t in ((3.2, 2.6, 0), (3.9, 2.0, 80), (-1.8, -6.6, 0), (-6.2, 0.6, 70), (9.4, 0.8, 0), (-0.8, 9.4, 84)): m = k.mark(); k.lathe([(0.3, 0), (0.42, 0.4), (0.28, 0.85), (0.34, 0.92)], (0, 0, 0), 9, CLAYPOT); k.ring(0.41, 0.42, 0.08, n=9, paint=CLAYD); k.group(m, rot=(t, 0, t)); k.group(m, loc=(x, y, 0.38 if t else 0))
    [k.box((0.26, 1.5, 0.08), (x, y, 0.06), rot=(4, 3, t), paint=ORWOOD) for x, y, t in ((1.0, -1.6, 30), (2.6, -0.4, -50), (-4.4, -2.6, 70), (-4.8, 5.6, 10), (7.6, -3.4, -20), (0.4, 1.8, 84))]; [k.rock(r, (x, y, 0), paint=MOSSF) for x, y, r in ((-12.4, -1.6, 1.0), (13.0, -1.0, 0.9), (0.6, 13.0, 1.0), (-1.6, -13.2, 0.8))]; [k.fin([(x, y, 0), (x + 0.4, y, 0.8), (x + 1.0, y, 0.7)], [0.3, 0.6, 0.02], [0.05] * 3, ORLEAF, side=(0, 1, 0)) for x, y in ((-10.8, -2.4), (10.0, 8.6), (4.0, 12.4), (-2.6, -9.4))]; return k


# ---- Pal'ea ----------------------------------------------------------------------------------------------------------------------
def shellhut(k, L=5.4, w=2.3, h=1.9):
    """A tuskarr hut: a long low shell of hide over whale ribs, its tail end finished in a great fish's fin."""
    N, M = 7, 9; W = (0.86, 1.0, 1.06, 1.02, 0.88, 0.66, 0.42, 0.2); g = [(math.cos(a) * w / 2 * W[i], -L / 2 + L * i / N, max(0, math.sin(a)) * h * W[i] ** 0.8) for i in range(N + 1) for a in (math.pi * j / (M - 1) for j in range(M))]
    k.mesh(g, [[i * M + j, i * M + j + 1, i * M + M + j + 1, i * M + M + j] for i in range(N) for j in range(M - 1)] + [[N * M + j for j in range(M)], [j for j in range(M - 1, -1, -1)]], PALHIDE)
    for i in range(N): k.tube([(p[0] * 1.05, p[1], p[2] * 1.05) for p in g[i * M:i * M + M]], 0.13 if i % 2 == 0 else 0.07, WHALE if i % 2 == 0 else TKBLUE, n=6)
    k.prism([(-0.5, 0), (0.5, 0), (0.44, 1.0), (0, 1.35), (-0.44, 1.0)], -L / 2 - 0.08, -L / 2 + 0.4, VOID); [k.rib([(s * 0.75, -L / 2 - 0.1, 0), (s * 1.15, -L / 2 - 0.4, 0.7), (s * 0.7, -L / 2 - 0.5, 1.7)], 0.17, WHALE) for s in (-1, 1)]
    y = L / 2; [k.fin([(0, y - 0.4, 0.4), (s * 0.4, y + 0.4, 0.9), (s * 1.3, y + 0.9, 1.7)], [0.4, 0.75, 0.05], [0.14, 0.12, 0.03], TKBLUE, side=(0, 1, 0.4)) for s in (-1, 1)]; k.fin([(0, -L * 0.4, h * 0.96), (0, 0, h * 1.25), (0, L * 0.32, h * 0.8)], [0.2, 0.5, 0.1], [0.1] * 3, TKBLUE, side=(0, 0, 1))
def ribwreck(k, seed=0):
    """What a hut comes to: ribs sprung every way over torn hide and rags of blue."""
    w = lambda i: math.sin(seed * 2.7 + i * 1.9)
    for i in range(6): y = -2.0 + 0.8 * i; s = 1 if i % 2 else -1; k.rib([(s * 1.1, y, 0), (s * (1.4 + 0.2 * w(i)), y + 0.3 * w(i + 3), 0.9), (s * 0.5 * w(i), y + 0.5 * w(i + 5), 1.5 + 0.4 * w(i + 1))], 0.15, WHALE); k.rib([(-s * 1.0, y + 0.2, 0.05), (-s * 1.6, y + 0.8 * w(i), 0.3), (-s * 2.2, y + 1.2 * w(i + 2), 0.12)], 0.12, WHALE) if i % 2 else None
    k.fin([(-1.0, -1.4, 0.1), (0, 0, 0.5), (0.8, 1.6, 0.08)], [1.4, 1.8, 0.7], [0.1] * 3, PALHIDE, side=(0.8, -0.5, 0.15)); k.fin([(0.9, -1.6, 1.1), (1.1, -1.9, 0.5), (1.2, -2.2, 0.05)], [0.5, 0.6, 0.3], [0.05] * 3, TKBLUE); k.fin([(-1.3, 1.0, 0.9), (-1.5, 1.2, 0.2)], [0.5, 0.3], [0.05] * 2, TKBLUE)
def canoe(k, over=False): m = k.mark(); rowboat(k); k.group(m, scale=1.0, rot=(170 if over else 0, 0, 0)); k.group(m, loc=(0, 0, 0.62 if over else 0))
def crabpot(k, x, y, s=0.45): k.lathe([(s, 0), (s * 1.1, s * 0.5), (s * 0.6, s * 1.1)], (x, y, 0), 9, STRAW); [k.ring(s * q, s * z, 0.06, (x, y), n=9, paint=BHDARK) for q, z in ((1.12, 0.45), (0.9, 0.8), (0.62, 1.08))]
def netrack(k, x, y, turn=0):
    def f(): [k.tube([(s * 1.0, 0, 0), (s * 0.9, 0.1, 1.9)], 0.08, LOGD, n=5) for s in (-1, 1)]; k.tube([(-1.1, 0.1, 1.8), (1.1, 0.1, 1.8)], 0.07, LOGD, n=5); [k.tube([(-0.9 + 0.3 * i, 0.08, 1.8), (-0.8 + 0.27 * i, -0.02, 0.5 + 0.2 * (i % 3))], 0.025, ROPE, n=3) for i in range(7)]; [k.tube([(-0.9, 0.06, z), (0, 0.0, z - 0.15), (0.9, 0.06, z)], 0.025, ROPE, n=3) for z in (0.8, 1.15, 1.5)]
    at(k, f, x, y, turn)
def palea():
    """Pal'ea: the walrus-folk's fishing village, half of it broken: four shell huts, five wrecks of ribs, nets, crab pots and boats on the grey shore."""
    k = Town('lm_pl_palea', 1109); [at(k, lambda: shellhut(k), x, y, t) for x, y, t in ((-9.6, 9.2, 30), (-2.8, 10.4, -14), (0.8, -0.8, 60), (9.6, -5.0, -40))]; [at(k, lambda: ribwreck(k, i), x, y, t) for i, (x, y, t) in enumerate(((-10.2, 2.6, 14), (-3.4, -5.8, -30), (6.0, 2.6, 80), (7.0, -11.0, 20), (4.4, 8.4, -60)))]
    k.flowpool(-9.0, -9.0, 4.4, 3.0, 2, WATER, GREYSAND); [k.floe(x, y, r) for x, y, r in ((-10.0, -9.4, 0.6), (-7.6, -10.0, 0.45), (-8.6, -7.8, 0.4))]; at(k, lambda: canoe(k), -5.6, -10.4, 30); at(k, lambda: canoe(k, True), 2.0, -8.6, -24); at(k, lambda: canoe(k, True), 11.0, 1.4, 70); [crabpot(k, x, y, s) for x, y, s in ((-3.0, 4.8, 0.5), (-2.2, 4.4, 0.4), (3.4, -5.0, 0.5), (11.4, -8.4, 0.45), (-6.2, -1.4, 0.45))]; [netrack(k, x, y, t) for x, y, t in ((-5.6, 3.4, 20), (2.4, 4.6, -30), (10.4, 6.4, 40), (-11.8, -3.0, 70))]
    [k.rib([(x, y, 0), (x + s * 0.5, y, 1.4), (x + s * 0.1, y, 2.6)], 0.17, WHALE) for x, y, s in ((-7.0, 6.2, 1), (-5.4, 6.4, -1), (12.0, -2.2, -1))]; k.fire(-0.6, 5.6, 1.0); [k.rock(r, (x, y, 0), paint=GREYSAND) for x, y, r in ((-12.4, 6.6, 0.8), (0.4, -12.2, 0.9), (12.2, 4.4, 0.8))]; return k


# ---- the arakkoa's veils -----------------------------------------------------------------------------------------------------------
def veiltree(k, h=7.0, r=1.0):
    """An arakkoa house: a great dead black trunk split by a violet light, thorn boughs clawing out of its head, a ragged crimson skirt round its foot."""
    k.lathe([(r * 1.9, -0.2), (r * 1.3, h * 0.1), (r, h * 0.28), (r * 0.9, h * 0.6), (r * 0.7, h * 0.86), (r * 0.3, h)], (0, 0, 0), 12, DEADW, wob=lambda i, a, w: (a * (1 + 0.15 * math.sin(i * 2.4)), w))
    k.fin([(0, -r * 1.02, h * 0.42), (0.08, -r * 1.04, h * 0.56), (0, -r * 0.9, h * 0.74)], [0.06, r * 0.62, 0.05], [0.2] * 3, PURPLE); k.fin([(0.1, r * 1.0, h * 0.46), (0, r * 1.02, h * 0.6), (0, r * 0.84, h * 0.74)], [0.05, r * 0.5, 0.05], [0.2] * 3, PURPLE)
    for i in range(6):
        a = i / 6 * math.tau + 0.4; c, s = math.cos(a), math.sin(a); L = r * (2.1 + 0.4 * (i % 3)); k.tube([(c * r * 0.5, s * r * 0.5, h * 0.78), (c * L * 0.6, s * L * 0.6, h * 0.98), (c * L, s * L, h * 0.94 + 0.5 * (i % 2)), (c * L * 1.02, s * L * 1.02, h * 1.14)], [r * 0.3, r * 0.2, r * 0.13, 0.02], DEADW, n=6); [k.tube([(c * L * q, s * L * q, h * 0.96), (c * L * (q + 0.1), s * L * (q + 0.1), h * 0.96 + 0.6)], [0.09, 0.01], BRIAR, n=4) for q in (0.5, 0.78)]
    k.lathe([(r * 1.5, 0), (r * 1.6, 0.8), (r * 1.45, 1.5)], (0, 0, 0), 11, STRAW); k.prism([(-0.42, 0), (0.42, 0), (0.4, 1.0), (0, 1.35), (-0.4, 1.0)], -r * 1.7, -r, VOID); k.ragroof(r * 2.3, 1.7, r * 1.5, (0, 0), 1, 5); [k.tube([(c * r * 2.0, s * r * 2.0, 0), (c * r * 2.2, s * r * 2.2, 1.75)], 0.07, TWIG, n=4) for c, s in ring(8, 1)]
def veilshack(k, r=2.1):
    """Their shack: walls of woven straw under one wide crimson ring of a roof, its spars run out into hooks with lamps on them."""
    k.lathe([(r * 0.72, 0), (r * 0.8, 0.8), (r * 0.72, 1.7)], (0, 0, 0), 12, STRAW); [k.ring(r * 0.81, z, 0.1, n=12, paint=TWIG) for z in (0.35, 0.85, 1.35)]; k.prism([(-0.42, 0), (0.42, 0), (0.38, 1.05), (0, 1.35), (-0.38, 1.05)], -r * 0.9, -r * 0.4, VOID); k.ragroof(r * 1.12, 1.75, r * 0.8, (0, 0), 2, 0)
    for i, (c, s) in enumerate(ring(7, 1)): k.tube([(c * r * 0.9, s * r * 0.9, 1.9), (c * r * 1.4, s * r * 1.4, 2.35), (c * r * 1.62, s * r * 1.62, 2.1), (c * r * 1.5, s * r * 1.5, 1.85)], [0.08, 0.07, 0.05, 0.02], TWIG, n=5); (k.ball(0.14, (c * r * 1.55, s * r * 1.55, 1.62), scale=(0.8, 0.8, 1.35), paint=PURPLE, sub=1) if i % 2 == 0 else None)
def veilhut(k, r=1.5): k.lathe([(r * 0.9, 0), (r, 0.7), (r * 0.86, 1.3)], (0, 0, 0), 11, STRAW); [k.ring(r * 1.0, z, 0.1, n=11, paint=BRIAR) for z in (0.3, 0.95)]; k.prism([(-0.38, 0), (0.38, 0), (0.34, 0.85), (0, 1.1), (-0.34, 0.85)], -r * 1.08, -r * 0.5, PURPLE); k.box((0.09, 0.12, 0.95), (0, -r * 1.09, 0), paint=BRIAR); k.ragroof(r * 1.3, 1.35, r * 0.9, (0, 0), 2, 3)
def veiltent(k, w=1.9):
    for y in (-0.9, 0.9): [k.tube([(s * w * 0.55, y, 0), (-s * w * 0.14, y, 1.95)], 0.07, TWIG, n=4) for s in (-1, 1)]
    k.tube([(0, -1.15, 1.6), (0, 1.15, 1.6)], 0.07, TWIG, n=4)
    for s in (-1, 1): k.fin([(0, 0, 1.68), (s * w * 0.3, 0, 0.95), (s * w * 0.56, 0, 0.12)], [2.0, 2.2, 1.9], [0.07] * 3, CRIMSON if s > 0 else CRIMD, side=(0, 1, 0)); [k.fin([(s * w * 0.55, y, 0.35), (s * w * 0.62, y, 0.02)], [0.4, 0.05], [0.05] * 2, CRIMD, side=(0, 1, 0)) for y in (-0.7, 0, 0.7)]
def scarecrow(k, x, y, turn=0): at(k, lambda: (k.tube([(0, 0, 0), (0.08, 0, 2.3)], 0.08, TWIG, n=5), k.tube([(-0.9, 0, 1.55), (0.1, 0, 1.75), (0.9, 0, 1.4)], 0.06, TWIG, n=5), k.fin([(0, -0.05, 1.7), (0, -0.08, 1.2), (0.05, -0.06, 0.6)], [0.8, 0.9, 0.3], [0.08] * 3, CRIMSON), [k.fin([(s * 0.8, 0, 1.5), (s * 0.95, 0, 0.9)], [0.4, 0.04], [0.05] * 2, CRIMD) for s in (-1, 1)], k.skull(0.08, -0.06, 2.2, 0.3), [k.tube([(0.08, 0, 2.4), (0.08 + s * 0.4, 0, 2.75)], [0.05, 0.01], TWIG, n=4) for s in (-1, 1)]), x, y, turn)
def lampost(k, x, y, h=2.4): k.tube([(x, y, 0), (x + 0.1, y, h * 0.7), (x + 0.5, y, h), (x + 0.85, y, h * 0.86)], [0.1, 0.08, 0.06, 0.03], TWIG, n=5); k.ball(0.17, (x + 0.85, y, h * 0.72), scale=(0.8, 0.8, 1.35), paint=PURPLE, sub=1)
def nest(k, x, y, r=0.9): [k.tube([(x + math.cos(a) * r, y + math.sin(a) * r, 0.1 + 0.13 * j), (x + math.cos(a + 0.45) * r * 1.1, y + math.sin(a + 0.45) * r * 1.1, 0.24 + 0.13 * j), (x + math.cos(a + 0.9) * r, y + math.sin(a + 0.9) * r, 0.12 + 0.13 * j)], 0.07, TWIG if j % 2 else BRIAR, n=4) for j in range(3) for a in (i / 7 * math.tau + j for i in range(7))]; k.disc(r * 0.95, (x, y, 0.14), n=11, paint=STRAW); [k.ball(0.24, (x + a, y + b, 0.34), scale=(0.85, 0.85, 1.2), paint=TUSK, sub=1) for a, b in ((-0.25, 0.1), (0.25, 0.15), (0, -0.25))]
def bundle(k, x, y, t=0): at(k, lambda: ([k.tube([(-0.8, 0.12 * a, 0.12 + 0.12 * b), (0.8, 0.1 * a, 0.12 + 0.12 * b)], 0.06, TWIG if (a + b) % 2 else BRIAR, n=4) for a in (-1, 0, 1) for b in (0, 1)], k.ring(0.24, 0, 0.1, n=8, paint=CRIMD)), x, y, t)

def vekh():
    """Veil Vekh: the arakkoa under one black tree house: two huts, four tents, a hooked shack, straw figures among the rocks."""
    k = Town('lm_pl_veilvekh', 1110); at(k, lambda: veiltree(k, 7.4, 1.1), 5.0, 2.4, -10); at(k, lambda: veilshack(k), 0.6, 8.6, 6); at(k, lambda: veilhut(k), -1.6, -6.2, 10); at(k, lambda: veilhut(k), 5.0, -4.6, -24); [at(k, lambda: veiltent(k), x, y, t) for x, y, t in ((-4.6, 10.4, 40), (-9.0, 4.2, 70), (-9.4, -0.6, 100), (2.0, -9.8, -20))]
    [scarecrow(k, x, y, t) for x, y, t in ((-4.0, 3.6, 10), (9.6, -2.6, -30), (-5.6, -3.4, 30))]; [lampost(k, x, y) for x, y in ((-2.4, 5.2), (1.4, -2.2), (-6.4, 1.6), (8.4, 6.8))]; nest(k, -1.4, 1.2, 1.0); nest(k, 8.8, -7.0, 0.8); [bundle(k, x, y, t) for x, y, t in ((3.4, 6.4, 30), (-7.4, -4.0, -20))]; [k.torch(x, y) for x, y in ((0.2, 3.6), (7.0, -1.2))]; [Out.blade(k, x, y, h, 0.6, l) for x, y, h, l in ((10.4, 8.4, 5.0, (-1, 0)), (-10.4, 8.4, 4.4, (1, 0.2)))]; k.cage(6.0, 8.6, 0.9, 20); return k
def lithic():
    """Veil Lithic: two black tree houses, three huts, a shack and a tent round a violet ring of runes, nests everywhere."""
    k = Town('lm_pl_veillithic', 1111); at(k, lambda: veiltree(k, 7.2, 1.05), -7.0, -5.6, 20); at(k, lambda: veiltree(k, 7.6, 1.1), 6.4, -7.4, -16); [at(k, lambda: veilhut(k), x, y, t) for x, y, t in ((8.0, 7.6, -30), (-7.4, 5.0, 30), (-2.4, -1.6, 14))]; at(k, lambda: veilshack(k), 0.8, 7.6, 0); at(k, lambda: veiltent(k), 2.4, -3.0, 40)
    k.runering(4.6, 1.6, 1.9, PURPLE); [k.cluster(x, y, 0, s, PURPLE, 5) for x, y, s in ((8.6, 1.8, 0.8), (-10.0, 0.6, 0.7), (-0.8, -9.4, 0.7))]; [nest(k, x, y, r) for x, y, r in ((-3.6, 8.8, 1.0), (10.4, -2.0, 0.9), (-1.6, -5.8, 0.8))]; [bundle(k, x, y, t) for x, y, t in ((1.2, 3.8, 20), (-5.2, 1.4, 70), (3.0, -9.8, -30))]; [k.cage(x, y, 0.95, t) for x, y, t in ((-10.0, 7.8, 20), (3.2, -6.2, -10))]; [lampost(k, x, y) for x, y in ((-4.0, 3.6), (0.2, -0.2), (7.4, 4.2), (-9.4, -2.0))]; scarecrow(k, 4.6, 10.0, -10); deadtree(k, -10.6, 10.4 - 0.6, 4.6, seed=2); return k
def reskk():
    """Veil Reskk: the arakkoa's houses up in two dead trees, a rope bridge slung between them, crimson awnings on poles below."""
    k = Town('lm_pl_veilreskk', 1112); T = ((-4.6, 5.4), (6.2, 2.0)); [k.aerie(x, y, 8.0, 1.0, 4.4, 5) for x, y in T]; at(k, lambda: veilhut(k, 1.7), -5.6, -3.6, 16); at(k, lambda: veiltent(k, 2.1), 0.8, -7.6, -10)
    a, b = Vector((-2.2, 4.7, 4.5)), Vector((3.9, 2.7, 4.5)); n = 14; side = (b - a).cross(Vector((0, 0, 1))).normalized() * 0.55
    for i in range(n + 1): t = i / n; c = a + (b - a) * t; z = -0.75 * math.sin(math.pi * t); k.box((0.34, 1.05, 0.08), (c.x, c.y, c.z + z), rot=(0, 0, math.degrees(math.atan2(b.y - a.y, b.x - a.x))), paint=TWIG if i % 2 else BRIAR); [k.tube([(c.x + s * side.x, c.y + s * side.y, c.z + z), (c.x + s * side.x, c.y + s * side.y, c.z + z + 0.7)], 0.025, ROPE, n=3) for s in (-1, 1)] if i % 2 == 0 else None
    for s in (-1, 1): k.tube([tuple(a + (b - a) * (i / 8) + side * s + Vector((0, 0, 0.7 - 0.75 * math.sin(math.pi * i / 8)))) for i in range(9)], 0.045, ROPE, n=4)
    for x, y, t, w in ((-8.6, 1.2, 20, 2.6), (2.0, -2.0, -14, 2.8), (9.2, -3.6, -30, 2.4), (0.4, 9.6, 8, 2.4)):
        def awning(): [k.tube([(sx * w / 2, sy * w * 0.36, 0), (sx * w * 0.54, sy * w * 0.4, 2.9 + 0.3 * sy)], 0.07, TWIG, n=5) for sx in (-1, 1) for sy in (-1, 1)]; k.fin([(-w * 0.62, 0, 2.7), (0, 0, 2.45), (w * 0.62, 0, 2.75)], [w * 0.8, w * 0.95, w * 0.8], [0.07] * 3, CRIMSON, side=(0, 1, 0.2)); [k.fin([(q * w * 0.4, -w * 0.42, 2.45), (q * w * 0.42, -w * 0.44, 1.8)], [0.4, 0.05], [0.05] * 2, CRIMD) for q in (-1, 0, 1)]; k.ball(0.15, (0, 0, 2.1), scale=(0.8, 0.8, 1.35), paint=PURPLE, sub=1)
        at(k, awning, x, y, t)
    for x, y in ((-1.8, 1.4), (5.0, -5.6)): k.cyl(0.1, 0.08, 4.4, (x, y, 0), n=6, paint=TWIG); k.longbanner(x, y - 0.1, 1.6, 4.1, 0.9)
    [lampost(k, x, y) for x, y in ((-3.4, -0.6), (3.6, -4.0), (8.6, 6.0))]; nest(k, -8.4, -6.4, 0.9); nest(k, 9.6, -7.0, 0.9); bundle(k, -1.6, -4.6, 30); k.cage(-2.0, -7.0, 0.95, 14); k.cluster(5.6, -1.4, 0, 0.7, PURPLE, 5); return k


# ---- Sketh'lon: the arakkoa of Shadowmoon, burnt out --------------------------------------------------------------------------------
BOWLW = P('#6e5a44', '#8c7458', 0.6, 0.4, '#5a4936'); PETR = P('#55604a', '#72805e', 0.55, 0.4, '#465040')
def bowlwreck(k, r=1.9, seed=0):
    """What's left of a shack: a round bowl of planks, its rim all broken points, the roof gone but for spars."""
    for i in range(16):
        a = (i + 0.5) / 16 * math.tau; c, s = math.cos(a), math.sin(a); h = 0.7 + 0.9 * abs(math.sin(i * 1.7 + seed)); 
        if abs(((a + math.pi / 2 + math.pi) % math.tau) - math.pi) < 0.25: continue
        k.fin([(c * r * 0.8, s * r * 0.8, 0), (c * r * 0.98, s * r * 0.98, h * 0.6), (c * r * 1.12, s * r * 1.12, h * 1.25)], [r * 0.36, r * 0.39, r * 0.17], [0.12, 0.12, 0.1], BOWLW if i % 3 else TWIG, side=(-s, c, 0))
    k.disc(r * 0.84, (0, 0, 0.06), n=14, paint=CHARW); [k.ring(r * 0.93, z, 0.09, n=14, paint=TWIG) for z in (0.4,)]; [k.tube([(c * r, s * r, 0.8), (c * r * 1.3, s * r * 1.3, 2.0), (c * r * 1.15, s * r * 1.15, 2.7)], [0.09, 0.07, 0.01], TWIG, n=4) for c, s in (ring(5, 1)[j] for j in (0, 1, 3))]; k.fin([(-0.5, 0.2, 0.3), (0.4, 0.4, 0.4), (1.0, 0.2, 0.12)], [0.9, 1.1, 0.4], [0.07] * 3, CRIMD, side=(0.2, 1, 0.1)); [k.box((0.16, 1.6, 0.12), (q * 0.4, -0.2, 0.25), rot=(12, 0, 50 * q + 10), paint=TWIG) for q in (-1, 1)]
def hutwreck(k, r=1.4, seed=0): bowlwreck(k, r, seed + 2.2); k.lathe([(r * 1.1, 0), (r * 0.7, 0.45), (r * 0.3, 0.7)], (r * 0.9, r * 0.5, 0.35), 12, CRIMSON, wob=lambda i, a, w: (a * (1.1 if i % 2 else 0.92), w - (0.2 if i % 2 and w < 0.1 else 0) + 0.1 * math.sin(i)))
def ballista(k, x, y, turn=0): at(k, lambda: ([k.tube([(s * 0.8, -0.6, 0), (0, 0.1, 1.0)], 0.12, BHDARK, n=5) for s in (-1, 1)], k.tube([(0, 1.5, 0), (0, 0, 1.0)], 0.14, BHDARK, n=5), k.box((0.3, 2.9, 0.24), (0, -0.3, 1.02), rot=(-8, 0, 0), paint=BHDARK), k.tube([(-1.5, -0.7, 1.4), (-0.8, -1.35, 1.38), (0, -1.5, 1.36), (0.8, -1.35, 1.38), (1.5, -0.7, 1.4)], [0.05, 0.13, 0.15, 0.13, 0.05], DARKBLADE, n=6), k.tube([(-1.5, -0.7, 1.4), (0, 0.6, 1.25), (1.5, -0.7, 1.4)], 0.03, ROPE, n=3), k.tube([(0, 0.6, 1.3), (0, -2.4, 1.62)], 0.05, TWIG, n=4), k.fin([(0, -2.3, 1.6), (0, -2.8, 1.67)], [0.3, 0.02], [0.08, 0.02], STEELB)), x, y, turn)
def skethcamp():
    """Sketh'lon Base Camp: the arakkoa's camp shot to pieces: five shacks and two huts broken to bowls of planks, one tent up, ballistae, dead green trees."""
    k = Town('lm_pl_skethcamp', 1113); [at(k, lambda: bowlwreck(k, 1.95, i), x, y, t) for i, (x, y, t) in enumerate(((-3.6, 9.6, 10), (8.0, 5.6, -40), (-10.2, -2.2, 60), (8.0, -4.4, -70), (0.8, -11.0, 20)))]; [at(k, lambda: hutwreck(k, 1.4, i), x, y, t) for i, (x, y, t) in enumerate(((3.6, 9.8, -10), (1.4, 0.6, 24)))]; at(k, lambda: veiltent(k, 2.0), -6.0, -6.6, 34)
    [deadtree(k, x, y, h, PETR, i, 0.34, 6) for i, (x, y, h) in enumerate(((-7.6, 5.4, 6.4), (5.0, -8.0, 6.0), (11.4, 0.8, 5.6)))]; ballista(k, -3.8, 2.6, 30); ballista(k, 4.4, -1.6, -50); [scarecrow(k, x, y, t) for x, y, t in ((-1.6, -5.6, 10), (4.6, 4.6, -20))]; nest(k, -2.0, 5.2, 0.9); nest(k, -9.6, 2.0, 0.8); [bundle(k, x, y, t) for x, y, t in ((-4.4, -2.0, 20), (5.6, 1.8, 70))]; lampost(k, -1.8, -1.6); lampost(k, 3.4, -5.8); return k
def skethwreck():
    """Sketh'lon Wreckage: three shacks and four huts of the arakkoa's, all broken, four tents pitched between them under the dead trees."""
    k = Town('lm_pl_skethwreck', 1114); [at(k, lambda: bowlwreck(k, 2.0, i + 4), x, y, t) for i, (x, y, t) in enumerate(((-9.4, 4.2, 30), (-4.0, -4.0, -10), (8.4, 7.0, -30)))]; [at(k, lambda: hutwreck(k, 1.4, i + 3), x, y, t) for i, (x, y, t) in enumerate(((-10.0, -5.6, 50), (1.0, 4.0, 0), (7.2, 0.8, -60), (11.6, 2.8, 80)))]; [at(k, lambda: veiltent(k, 2.0), x, y, t) for x, y, t in ((-4.4, 2.0, 16), (-8.4, -1.0, 70), (2.0, -4.2, -24), (4.6, -7.2, 40))]
    [deadtree(k, x, y, h, PETR, i + 5, 0.34, 6) for i, (x, y, h) in enumerate(((-4.6, 8.8, 6.6), (4.4, 9.4, 5.8), (9.8, -4.6, 6.2), (-3.4, -9.4, 5.6)))]; [scarecrow(k, x, y, t) for x, y, t in ((-1.0, -1.0, 0), (4.4, 6.2, 20))]; nest(k, -0.8, -7.4, 0.9); [bundle(k, x, y, t) for x, y, t in ((3.8, -0.4, 50), (-7.0, 7.4, -10), (7.4, -9.0, 20))]; ballista(k, 0.4, 9.0, -14); lampost(k, -6.2, -7.4); return k



# ---- Wyrmskull Village -------------------------------------------------------------------------------------------------------------
QUAYW = P('#6a5a4a', '#85735e', 0.65, 0.35, '#58493c'); COASTR = P('#5c6266', '#7c8488', 0.55, 0.4, '#4c5256')
def quay(k, x, y, L=6.0, w=1.8, turn=0):
    def f(): n = round(L / 0.36); [k.box((w, 0.32, 0.12), (k.r.uniform(-0.05, 0.05), -L / 2 + L * (i + 0.5) / n, 0.55), rot=(0, 0, k.r.uniform(-2, 2)), paint=QUAYW if i % 4 else VDARK) for i in range(n)]; [k.cyl(0.17, 0.14, 1.25, (s * w * 0.5, -L / 2 + 0.2 + (L - 0.4) * i / 3, -0.1), n=6, paint=VDARK) for s in (-1, 1) for i in range(4)]; k.box((w * 0.9, 1.2, 0.1), (0, -L / 2 - 0.5, 0.22), rot=(25, 0, 0), paint=QUAYW)
    at(k, f, x, y, turn)
def stonerun(k, pts, h=1.1):
    """A dry-stone wall of the vrykul's, boulders below, slabs above, stakes standing out of it."""
    for a, b in zip(pts, pts[1:]):
        n = max(2, round(math.dist(a, b) / 0.7))
        for i in range(n): t = (i + 0.5) / n; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; k.rock(0.5 + 0.08 * (i % 3), (x, y, 0), scale=(1, 0.9, 0.8), paint=COASTR); k.rock(0.38, (x + 0.1, y, h * 0.52), scale=(1.1, 0.9, 0.7), paint=COASTR); (k.tube([(x, y, 0.2), (x + 0.1, y - 0.35, h * 1.7)], [0.12, 0.02], VDARK, n=5) if i % 2 else None)
def wyrmskull():
    """Wyrmskull Village: the Dragonflayers' halls on the fjord: a great one and four lesser under red hides, two plank quays, a dry-stone wall, a wolf den, one fire."""
    k = Town('lm_pl_wyrmskull', 1115); [k.vhall(x, y, w, d, h, t) for x, y, w, d, h, t in ((8.0, 8.2, 3.8, 6.2, 2.3, 40), (-10.0, -3.4, 2.9, 4.4, 1.9, -60), (6.6, 0.0, 2.9, 4.4, 1.9, 60), (-5.0, 5.8, 2.9, 4.4, 1.9, -24), (3.4, -6.0, 2.8, 4.0, 1.9, 24))]
    quay(k, 12.4, 3.4, 5.4, 1.8, 90); quay(k, 9.8, -6.6, 5.4, 1.8, 72); stonerun(k, [(-12.4, -7.4), (-9.0, -9.6), (-5.4, -10.2)]); stonerun(k, [(0.8, -10.4), (4.6, -10.6), (7.6, -9.8)])
    # (The bridge, the den.)
    def bridge(): [k.box((1.9, 0.32, 0.12), (0, -2.0 + 0.36 * i, 0.4 + 0.75 * math.sin(math.pi * i / 11)), rot=(0, 0, 2 * (i % 3)), paint=VWOOD if i % 3 else VDARK) for i in range(12)]; [k.tube([(s * 0.95, -2.1 + 0.6 * i, 0.5 + 0.75 * math.sin(math.pi * i / 7)) for i in range(8)], 0.1, VDARK, n=5) for s in (-1, 1)]; [k.cyl(0.13, 0.11, 1.5 + (0.7 if i in (1, 2) else 0), (s * 0.95, -2.0 + 1.35 * i, 0), n=6, paint=VDARK) for s in (-1, 1) for i in range(4)]; [k.tube([(s * 0.95, -2.0 + 1.35 * i, (1.5, 2.2, 2.2, 1.5)[i]) for i in range(4)], 0.05, ROPE, n=4) for s in (-1, 1)]
    at(k, bridge, -11.4, 2.6, 60); k.crag(-1.2, 11.0, 2.6, 2.4, COASTR); k.prism([(-2.1, 0), (-0.3, 0), (-0.4, 1.2), (-1.2, 1.6), (-2.0, 1.1)], 8.3, 9.4, VOID); k.skull(-2.6, 8.0, 0.0, 0.3); k.rib([(0.2, 8.0, 0), (0.6, 7.8, 0.6), (1.2, 7.8, 0.7)], 0.08, BONE)
    k.fire(-0.6, -0.4, 1.6); k.ring(1.5, 0, 0.12, (-0.6, -0.4), n=12, paint=COASTR); [k.tube([(-0.6 + s * 1.3, -0.4, 0), (-0.6 + s * 1.1, -0.4, 2.3)], 0.1, VDARK, n=5) for s in (-1, 1)]; k.tube([(-1.9, -0.4, 2.2), (0.7, -0.4, 2.2)], 0.08, VDARK, n=5)
    for x, y in ((-3.6, 1.6), (3.0, 3.8), (-5.6, -5.6), (0.6, -4.0)): k.tube([(x, y, 0), (x, y, 2.4), (x + 0.6, y, 2.7)], [0.13, 0.1, 0.05], VDARK, n=5); k.lathe([(0.12, 0), (0.24, 0.2), (0.2, 0.5), (0.05, 0.62)], (x + 0.6, y, 2.0), 6, VGLOW)
    [k.barrel(x, y) for x, y in ((-2.4, 4.0), (5.2, 4.6), (0.8, -7.4))]; k.crates([(-7.4, 0.6, 0.8, 12), (10.4, 0.4, 0.7, 30)]); [k.rock(r, (x, y, 0), paint=COASTR) for x, y, r in ((12.6, 10.0, 1.1), (-12.6, 7.4, 1.0), (12.4, -9.4, 1.0), (-8.6, 9.6, 1.2))]; [redbanner(k, x, y) for x, y in ((3.6, 5.8), (-6.2, -1.0))]; return k
def redbanner(k, x, y, h=3.4): k.cyl(0.11, 0.09, h, (x, y, 0), n=6, paint=VDARK); k.box((1.1, 0.1, 0.12), (x, y, h - 0.2), paint=VDARK); k.prism([(x - 0.45, h - 0.15), (x + 0.45, h - 0.15), (x + 0.42, h * 0.34), (x + 0.12, h * 0.46), (x, h * 0.28), (x - 0.2, h * 0.44), (x - 0.42, h * 0.32)], y - 0.13, y - 0.06, VRED); k.prism([(x, h * 0.84), (x + 0.2, h * 0.72), (x, h * 0.56), (x - 0.2, h * 0.72)], y - 0.17, y - 0.1, BONE)


# ---- Mightstone Quarry -------------------------------------------------------------------------------------------------------------
DARKR = P('#4a464a', '#686468', 0.55, 0.4, '#3c383c'); ORCHIDE = P('#8e3418', '#b04c24', 0.75, 0.3)
def deckseg(k, x, y, z, w, d, turn=0):
    """A staging: boards on braced legs, a rail of spikes down one side."""
    def f():
        n = round(w / 0.4); [k.box((w / n - 0.04, d, 0.12), (-w / 2 + w / n * (i + 0.5), 0, z), paint=OLDWOOD if i % 3 else TIMBER_D) for i in range(n)]; [k.tube([(a * (w / 2 - 0.15), b * (d / 2 + 0.1), 0), (a * (w / 2 - 0.2), b * (d / 2 - 0.15), z + (0.9 if b > 0 else 0))], 0.13, TIMBER_D, n=5) for a in (-1, 1) for b in (-1, 1)]
        [k.tube([(-w / 2 + 0.15, b * (d / 2 - 0.05), 0.2), (w / 2 - 0.15, b * (d / 2 - 0.05), z - 0.1)], 0.08, TIMBER, n=4) for b in (-1, 1)]; k.tube([(-w / 2, d / 2 - 0.12, z + 0.7), (w / 2, d / 2 - 0.12, z + 0.7)], 0.07, TIMBER, n=4); [k.spike((q * w * 0.3, d / 2 - 0.1, z + 0.6), (0, 0.4, 1), 0.7, 0.09, FSTEEL) for q in (-1, 0, 1)]
    at(k, f, x, y, turn)
def ramp(k, a, b, w=1.2):
    """Boards from one height to another, cleats across."""
    A, B = Vector(a), Vector(b); L = (B - A).length; t = math.degrees(math.atan2(B.y - A.y, B.x - A.x)); e = math.degrees(math.asin((B.z - A.z) / L)); m = k.mark(); k.box((L + 0.2, w, 0.12), (0, 0, -0.06), paint=OLDWOOD); [k.box((0.1, w, 0.09), (-L / 2 + L * (i + 0.5) / round(L / 0.45), 0, 0.05), paint=TIMBER_D) for i in range(round(L / 0.45))]; k.group(m, rot=(0, -e, 0)); k.group(m, rot=(0, 0, t)); k.group(m, loc=tuple((A + B) / 2))
def crane(k, h=5.0):
    """The quarry's crane: a braced mast, a long iron-shod jib with a hook and a load of stone, a counterweight of spiked iron."""
    [k.tube([(a * 0.9, b * 0.9, 0), (a * 0.3, b * 0.3, h * 0.72)], 0.14, TIMBER_D, n=5) for a in (-1, 1) for b in (-1, 1)]; k.box((1.0, 1.0, 0.2), (0, 0, h * 0.7), paint=FIRON); k.tube([(1.7, 0, h * 0.62), (0, 0, h * 0.8), (-3.0, 0, h * 1.05)], [0.24, 0.24, 0.14], TIMBER, n=6); [k.tube([(-q, 0, h * (0.8 + 0.083 * q) - 0.02), (-q - 0.25, 0, h * (0.8 + 0.083 * (q + 0.25)))], 0.26 - 0.02 * q, FIRON, n=7) for q in (0.8, 1.9, 2.7)]; k.box((0.9, 0.8, 0.9), (1.8, 0, h * 0.5), paint=FIRON, bevel=0.06); [k.spike((1.8 + a * 0.4, b * 0.4, h * 0.5 + 0.8), (a * 0.5, b * 0.5, 0.8), 0.6, 0.1, FSTEEL) for a in (-1, 1) for b in (-1, 1)]
    k.tube([(-2.95, 0, h), (-2.95, 0, h * 0.42)], 0.05, IRON, n=4); k.rock(0.55, (-2.95, 0, h * 0.24), paint=DARKR); k.ring(0.5, h * 0.3, 0.08, (-2.95, 0), n=8, paint=IRON)
def wartower(k, h=8.0):
    """The Warsong's winter tower: iron plates lapped in a round shaft, belts of spikes, a flared crown of great curved ones, hides over its door."""
    k.lathe([(2.3, 0), (1.95, 0.6), (1.6, h * 0.3), (1.45, h * 0.56), (1.9, h * 0.7), (2.0, h * 0.8)], (0, 0, 0), 12, WARIRON.tones[0]); [(k.lathe([(r + 0.12, z), (r + 0.16, z + 0.12), (r + 0.02, z + 0.42)], (0, 0, 0), 12, FIRON)) for r, z in ((1.95, 0.7), (1.68, h * 0.25), (1.5, h * 0.48), (1.98, h * 0.71))]
    for i, (c, s) in enumerate(ring(9, 1)): k.fin([(c * 1.9, s * 1.9, h * 0.7), (c * 2.7, s * 2.7, h * 0.86), (c * 2.3, s * 2.3, h * 1.12)], [0.6, 0.5, 0.03], [0.4, 0.34, 0.03], FIRON if i % 2 else FSTEEL, side=(-s, c, 0)); k.spike((c * 1.6, s * 1.6, h * 0.5), (c, s, 0.4), 0.8, 0.12, FSTEEL)
    k.disc(1.9, (0, 0, h * 0.8 + 0.02), n=12, paint=VOID); k.prism([(-0.6, 0), (0.6, 0), (0.6, 1.7), (0, 2.2), (-0.6, 1.7)], -2.4, -1.5, EMBER); [k.box((0.1, 0.12, 1.9), (q * 0.25, -2.44, 0), paint=FIRON) for q in (-1, 0, 1)]; k.fin([(0, -1.6, 2.9), (0, -2.6, 2.5), (0, -3.3, 2.4)], [1.6, 2.0, 2.2], [0.08] * 3, ORCHIDE); [k.tube([(s * 1.0, -3.2, 0), (s * 1.0, -3.2, 2.45)], 0.09, TIMBER_D, n=5) for s in (-1, 1)]; [k.box((0.5, 0.12, 0.5), (c * 1.62, s * 1.62, h * 0.38), rot=(0, 0, math.degrees(math.atan2(s, c)) + 90), paint=EMBER) for c, s in (ring(4, 1)[j] for j in range(4))]
def sinkhole(k, x, y, r):
    """Where the nerubians broke up through the floor: a ring of heaved slabs, webs strung over the dark."""
    k.disc(r, (x, y, 0.05), n=13, paint=VOID); [k.rock(r * 0.36, (x + c * r * 1.1, y + s * r * 1.1, 0), scale=(1.1, 0.9, 0.55 + 0.3 * (i % 2)), paint=DARKR) for i, (c, s) in enumerate(ring(9, 1))]; [k.tube([(x + c * r, y + s * r, 0.34), (x, y, 0.16), (x - c * r * 0.9 + s * 0.4, y - s * r * 0.9, 0.34)], 0.045, WEB, n=3) for c, s in (ring(8, 1)[j] for j in range(4))]; [k.tube([(x + c * r * q, y + s * r * q, 0.14 + 0.2 * q) for c, s in (ring(8, 1)[j % 8] for j in range(9))], 0.035, WEB, n=3) for q in (0.4, 0.75)]
def egg(k, x, y, s=0.4): k.lathe([(s * 0.6, 0), (s, s * 0.6), (s * 0.75, s * 1.5), (s * 0.1, s * 2.0)], (x, y, 0), 9, WEB); [k.tube([(x, y, s * 1.2), (x + math.cos(a) * s * 1.6, y + math.sin(a) * s * 1.6, 0)], 0.04, WEB, n=3) for a in (0.5, 2.4, 4.5)]
def barrow(k, x, y, t=0): at(k, lambda: (k.box((0.8, 1.1, 0.4), (0, 0, 0.4), paint=OLDWOOD, taper=1.25), k.cyl(0.32, 0.32, 0.12, (0.06, -0.75, 0.32), rot=(0, 90, 0), n=10, paint=TIMBER_D), [k.tube([(s * 0.3, -0.7, 0.35), (s * 0.4, 1.3, 0.75)], 0.05, TIMBER_D, n=4) for s in (-1, 1)], k.rock(0.38, (0, 0, 0.7), paint=DARKR)), x, y, t)
def mightstone():
    """Mightstone Quarry: the Warsong's diggings overrun from below: six stagings joined by ramps, three spiked cranes, their iron tower, holes full of web."""
    k = Town('lm_pl_mightstone', 1116); at(k, lambda: wartower(k), -8.4, 6.6, -20); D = ((0.4, 9.6, 1.6, 3.4, 2.0, 0), (5.0, 7.4, 2.4, 3.2, 2.0, -40), (8.6, 2.6, 1.6, 3.0, 2.0, -80), (8.2, -4.2, 1.2, 3.2, 2.0, 80), (2.2, -9.0, 1.8, 3.4, 2.0, 0), (-7.6, -5.6, 1.4, 3.2, 2.0, 50)); [deckseg(k, *q) for q in D]
    ramp(k, (1.9, 9.2, 1.7), (3.9, 8.4, 2.5)); ramp(k, (6.2, 6.0, 2.5), (8.0, 4.2, 1.7)); ramp(k, (8.4, 1.2, 1.7), (8.3, -2.6, 1.3)); ramp(k, (-1.2, 9.6, 1.7), (-3.6, 9.4, 0.1)); ramp(k, (3.8, -9.0, 1.9), (6.4, -8.4, 0.1)); ramp(k, (0.6, -9.0, 1.9), (-1.8, -8.6, 0.1)); ramp(k, (-6.5, -4.2, 1.5), (-5.2, -2.6, 0.1))
    [at(k, lambda: crane(k), x, y, t) for x, y, t in ((1.2, 3.8, 20), (4.4, -4.2, 160), (-5.4, -9.6, -30))]; [sinkhole(k, x, y, r) for x, y, r in ((-3.6, 1.0, 1.5), (4.6, 1.2, 1.2), (-1.2, -4.6, 1.6), (-11.0, -1.4, 1.2))]; [egg(k, x, y, s) for x, y, s in ((-5.4, 2.4, 0.42), (-1.6, 2.2, 0.36), (0.8, -5.8, 0.42), (-2.8, -6.2, 0.34), (-9.4, -2.4, 0.4), (6.2, 0.4, 0.34))]
    for x, y, r, h in ((-12.0, 2.6, 1.7, 1.9), (11.4, 7.4, 1.9, 2.4), (11.8, -8.2, 1.7, 2.0), (-11.2, -9.4, 1.7, 1.7), (6.8, 11.4, 1.5, 2.0)): k.crag(x, y, r, h, DARKR)
    [barrow(k, x, y, t) for x, y, t in ((-0.8, 6.4, 30), (6.4, -6.4, -50), (-4.6, 5.0, 110))]
    for x, y, t in ((-6.0, 0.4, 20), (1.6, -1.6, -16)): at(k, lambda: ([k.tube([(-0.9 + 0.6 * i, 0.4, 0), (-0.9 + 0.6 * i, -0.45, 1.3)], [0.12, 0.02], TIMBER_D, n=5) for i in range(4)], k.tube([(-1.1, 0, 0.62), (1.1, 0, 0.62)], 0.1, FIRON, n=5)), x, y, t)
    k.redflag(-5.2, 8.8, 3.4); [k.torch(x, y, 2.0) for x, y in ((-6.0, 3.4), (3.0, 6.0), (0.2, -7.2))]; return k


# ---- Westwind Refugee Camp ---------------------------------------------------------------------------------------------------------
def smokehut(k, tall=True):
    """The taunka refugees' huts. The tall one is a cone of dark hide with a crown of teal plumes, a horn either side of its door; the low
    one humped, with a smoke-hole."""
    if tall:
        r, h = 2.0, 4.2; prof = [(r, 0), (r * 0.9, h * 0.24), (r * 0.6, h * 0.55), (r * 0.36, h * 0.8), (r * 0.42, h * 0.9)]; k.cone(prof, 11, SMOKEH, seams=True); [k.lathe([(r * a + 0.06, 0), (r * a - 0.05, 0.22)], (0, 0, h * z), 11, PALHIDE) for a, z in ((0.96, 0.1), (0.72, 0.42), (0.42, 0.74))]
        for i, (c, s) in enumerate(ring(9, 1)): k.fin([(c * 0.6, s * 0.6, h * 0.86), (c * 1.1, s * 1.1, h * 1.02), (c * 1.35, s * 1.35, h * 1.2)], [0.24, 0.42, 0.04], [0.08, 0.07, 0.03], TPLUME if i % 3 else TOTEMR, side=(-s, c, 0))
        k.disc(0.7, (0, 0, h * 0.89), n=11, paint=VOID)
    else:
        r, h = 1.9, 2.3; k.lathe([(r, 0), (r * 1.06, h * 0.3), (r * 0.86, h * 0.7), (r * 0.4, h * 0.95), (r * 0.26, h * 1.02), (r * 0.3, h * 1.24)], (0, 0, 0), 13, SMOKEH, wob=lambda i, a, z: (a * (1 + 0.05 * math.sin(i * 2.1)), z)); [k.lathe([(r * a + 0.07, 0), (r * a - 0.02, 0.2)], (0, 0, h * z), 13, PALHIDE) for a, z in ((1.03, 0.08), (0.98, 0.5))]; k.disc(r * 0.26, (0, 0, h * 1.23), n=10, paint=VOID); [k.tube([(c * r * 0.6, s * r * 0.6, h * 0.8), (-c * 0.3, -s * 0.3, h * 1.55)], 0.07, LOGD, n=4) for c, s in ring(5, 1)]
    k.prism([(-0.5, 0), (0.5, 0), (0.42, 1.25), (0, 1.55), (-0.42, 1.25)], -r * 1.07, -r * 0.6, VOID); [k.rib([(s * 0.75, -r * 1.05, 0), (s * 1.15, -r * 1.25, 1.0), (s * 0.7, -r * 1.25, 2.0)], 0.2, TUSK) for s in (-1, 1)]
def westwind():
    """Westwind Refugee Camp: the taunka's shelter in the snow: two tall smoke huts and two low ones inside a ring of carved posts and slung hides."""
    k = Town('lm_pl_westwind', 1117); [at(k, lambda: smokehut(k, q), x, y, t) for x, y, q, t in ((6.6, -5.0, True, -36), (1.6, 7.4, True, -4), (-6.6, -3.8, False, 40), (-3.8, 5.0, False, 16))]
    R = [(math.cos(math.radians(a)) * 11.4, math.sin(math.radians(a)) * 10.6) for a in range(-52, 240, 18)]; k.hidewall(R[:7], 1.7); k.hidewall(R[8:], 1.7)
    k.flowpool(6.4, 2.6, 2.4, 1.7, 3, WATER, DRIFT); [k.box((0.95, 0.3, 0.1), (6.4, 0.6 + 0.34 * i, 0.3 + 0.24 * math.sin(math.pi * i / 11)), paint=OLDWOOD if i % 3 else LOGD) for i in range(12)]; [k.tube([(6.4 + s * 0.48, 0.5, 0.3), (6.4 + s * 0.48, 2.6, 0.95), (6.4 + s * 0.48, 4.5, 0.3)], 0.06, LOGD, n=4) for s in (-1, 1)]
    k.fire(0.2, -0.4, 1.4); [k.rock(0.3, (0.2 + c * 1.5, -0.4 + s * 1.5, 0), paint=GREYSAND) for c, s in ring(9, 1)]; [k.biglog((x - 0.9, y, 0.28), (x + 0.9, y, 0.28), 0.26, snow=False) for x, y in ((0.2, 2.0), (-0.2, -3.0))]
    for x, y, t in ((-1.6, -6.6, 20), (9.0, -1.0, -70)):
        def sled(): [k.tube([(s * 0.42, 1.1, 0.12), (s * 0.42, -0.9, 0.1), (s * 0.42, -1.35, 0.5)], 0.07, LOGD, n=4) for s in (-1, 1)]; [k.box((1.0, 0.26, 0.08), (0, -0.7 + 0.36 * i, 0.26), paint=OLDWOOD) for i in range(5)]; k.ball(0.45, (0, 0.2, 0.55), scale=(1, 1.1, 0.7), paint=PALHIDE, sub=1); k.ring(0.45, 0.5, 0.06, (0, 0.2), n=8, paint=ROPE)
        at(k, sled, x, y, t)
    at(k, lambda: canoe(k), 8.8, 4.8, 30); [k.canopy(x, y, 1.9, 1.5, 1.9, CREAMH, t) for x, y, t in ((-8.4, 1.6, 20), (3.0, -8.4, -10))]; k.pots([(-7.8, 1.2, 0.34), (-8.6, 2.2, 0.28), (2.8, -8.0, 0.34), (-2.0, 1.8, 0.3)])
    [(k.lathe([(s * 0.7, 0), (s, s * 0.5), (s * 0.85, s)], (x, y, 0), 10, STRAW), k.ring(s * 0.9, s * 0.95, 0.07, (x, y), n=10, paint=TOTEMR)) for x, y, s in ((-1.8, 3.4, 0.4), (4.2, 5.4, 0.42), (-4.4, -5.8, 0.4))]
    for x, y in ((-3.4, -1.6), (3.2, 1.6), (2.6, -4.0)): k.cyl(0.13, 0.11, 2.0, (x, y, 0), n=6, paint=TOTEMW); k.box((0.34, 0.34, 0.42), (x, y, 2.0), paint=VGLOW); k.hip(0.44, 0.44, 2.42, 0.2, GREY_R, at=(x, y), rows=1, over=0.08)
    k.snowcap([(-9.4, -7.2, 0, 1.6), (9.8, 8.0, 0, 1.5), (-9.0, 7.6, 0, 1.4), (4.6, 10.4, 0, 1.2), (6.6, -5.0, 3.9, 0.01), (-1.0, 9.4, 0, 1.2)], 0.3); return k


# ---- two farms of Silverpine ---------------------------------------------------------------------------------------------------------
IVARR = Roof('#5d6a7c', '#4d596a', '#353e4c'); IVARW = P('#6b6a6c', '#86868a', 0.7, 0.35, '#59585c'); VALP = P('#766450', '#907c64', 0.65, 0.4, '#62523f'); VALR = Roof('#9a8050', '#846c42', '#544430'); VALW = P('#6c6c70', '#888a8e', 0.7, 0.35, '#5a5a60')
def ivar():
    """The Ivar Patch: a great barn shingled grey-blue, the farmhouse hip-roofed and half-timbered beside it, rows of pumpkins, a straw man, a rail fence."""
    k = Town('lm_pl_ivar', 1118, FIELD); at(k, lambda: k.barn(5.2, 6.0, IVARR, IVARW, 2.1, 3.2), -4.8, 4.0, 14)
    def house(): k.box((5.0, 3.9, 0.45), (0, 0, 0), paint=k.st.foot); halftimber(k, 4.8, 3.7, 0.45, 2.3, (0, 0), 4, IVARW); k.hip(4.8, 3.7, 2.75, 2.2, IVARR, rows=6, tip=0.22, over=0.5, curve=0.12); k.box((1.5, 0.9, 0.34), (0, 0, 4.78), paint=IVARR.ridge); k.round_door(-1.94, 0.9, 1.7, 0.45, x=0.6, deep=0.25); k.box((1.4, 0.7, 0.3), (0.6, -2.3, 0), paint=k.st.trim); k.box((0.8, 0.8, 2.6), (-1.5, 0.7, 3.0), paint=k.st.tones[0]); k.box((1.0, 1.0, 0.2), (-1.5, 0.7, 5.6), paint=k.st.trim)
    at(k, house, 4.4, 4.6, -10); k.field(-6.6, 6.4, -6.8, -1.0, 7, 'pumpkin', n=13); at(k, lambda: (k.tube([(0, 0, 0), (0, 0, 2.2)], 0.09, TIMBER, n=5), k.tube([(-0.9, 0, 1.6), (0.9, 0, 1.6)], 0.07, TIMBER, n=5), k.box((0.7, 0.34, 0.9), (0, 0, 0.9), paint=BHDARK, taper=1.1), k.ball(0.3, (0, 0, 2.15), scale=(1, 1, 0.85), paint=PUMPKIN, sub=1), k.lathe([(0.45, 0), (0.42, 0.06), (0.2, 0.12), (0.03, 0.5)], (0, 0, 2.36), 9, STRAW), [k.fin([(s * 0.7, 0, 1.65), (s * 0.95, 0, 1.2)], [0.36, 0.1], [0.1, 0.05], BHDARK) for s in (-1, 1)]), 0.4, -3.6, 0)
    k.fence([(-7.6, 0.0), (-7.7, -4.0), (-7.2, -7.6), (-3.0, -7.9)]); k.fence([(0.2, -8.0), (4.4, -7.9), (7.6, -7.4), (7.7, -3.4)]); k.fence([(7.6, 0.4), (7.6, 2.4)]); k.cart(0.2, 1.4, 60); k.barrel(1.6, 6.6); k.crates([(-0.8, 6.4, 0.8, 10)]); k.logs(8.0, 6.4, 3, 2.0, 0.22, 80); [k.bush(x, y, s) for x, y, s in ((-8.4, 2.0, 0.6), (1.8, 2.0, 0.5))]; return k
def valgan():
    """Valgan's Field: a farm left to the worgen: the tall house with its roof stove in, a bowed grey barn, ploughed rows gone bare, haystacks, a crooked fence."""
    k = Town('lm_pl_valgan', 1119, FIELD); at(k, lambda: k.barn(4.8, 5.8, IVARR, VALW, 1.9, 3.0, 2), 2.0, 7.0, -8)
    def house():
        k.box((5.0, 4.0, 0.4), (0, 0, 0), paint=k.st.foot); halftimber(k, 4.6, 3.6, 0.4, 2.2, (0, 0), 4, VALP, VOID); halftimber(k, 5.0, 4.0, 2.6, 1.9, (0, 0), 4, VALP, VOID); plankroof(k, 5.0, 4.0, 4.5, 2.5, VALR, 0.45, 0.3, VALP, 6)
        for x, y, w, d in ((1.2, -1.15, 1.5, 1.3), (-1.4, 1.2, 1.2, 1.1)): t = 51 if y < 0 else -51; k.box((w, d, 0.16), (x, y, 5.72), rot=(t, 0, 0), paint=VOID); [k.box((0.14, d * 1.2, 0.13), (x + a * w * 0.33, y, 5.78), rot=(t, 0, a * 6), paint=TIMBER_D) for a in (-1, 0, 1)]
        k.prism([(-0.5, 0.4), (0.5, 0.4), (0.5, 2.1), (-0.5, 2.1)], -1.98, -1.7, VOID); k.box((0.95, 0.1, 1.6), (0.75, -2.15, 0.4), rot=(0, 5, 30), paint=TIMBER); k.box((0.7, 0.7, 2.4), (-1.7, 0.4, 5.0), paint=k.st.tones[1]); [k.box((1.0, 0.09, 0.16), (x, -2.12, z), rot=(0, a, 0), paint=OLDWOOD) for x, z, a in ((1.45, 1.5, 12), (1.45, 1.75, -9))]
    at(k, house, -4.6, 2.6, 14)
    for i in range(6): y = -7.0 + 0.86 * i; k.tube([(-5.8, y, -0.12), (0.4, y + 0.1 * (i % 2), -0.04), (6.6, y, -0.12)], [0.36, 0.42, 0.36], EARTH, n=7); [k.tube([(x, y, 0.2), (x + 0.1, y, 0.62)], [0.05, 0.02], STRAW, n=4) for x in (-4.9 + i * 0.4 + 1.9 * j for j in range(6))]
    [k.haystack(x, y, s) for x, y, s in ((5.6, 2.2, 0.95), (7.0, 0.6, 0.8), (-1.0, 0.0, 0.8), (6.8, 5.4, 0.9), (-8.0, -0.6, 0.85))]; k.fence([(-7.4, -2.4), (-7.6, -5.6), (-6.6, -8.4), (-2.4, -8.6)], VALW); k.fence([(1.0, -8.4), (5.4, -8.6), (7.9, -7.6), (8.0, -3.6)], VALW); k.fence([(-8.0, 5.4), (-7.2, 7.8)], VALW); deadtree(k, -1.6, 5.0 + 4.4, 5.0, seed=1); k.cart(3.4, -0.4, 110); return k


# ---- Boha'mu Ruins -------------------------------------------------------------------------------------------------------------------
def bohamu():
    """Boha'mu Ruins: a drowned draenei outpost among giant mushrooms: the spired temple up its curved steps, two shell-roofed pods, a long wall in two lengths."""
    k = Town('lm_pl_bohamu', 1120, BOHST); st = k.st
    def pod(r=2.2):
        k.lathe([(r * 1.1, 0), (r * 1.12, 0.35), (r * 0.98, 0.5)], (0, 0, 0), 16, st.foot); k.lathe([(r * 0.98, 0.45), (r * 1.02, r * 0.45), (r * 0.9, r * 0.85), (r * 0.6, r * 1.15), (r * 0.16, r * 1.3)], (0, 0, 0), 16, PODSH); [k.fin([(c * r * 1.08, s * r * 1.08, 0.3), (c * r * 1.12, s * r * 1.12, r * 0.55), (c * r * 0.78, s * r * 0.78, r * 1.1), (c * r * 0.2, s * r * 0.2, r * 1.45)], [0.34, 0.36, 0.28, 0.1], [0.26, 0.26, 0.2, 0.1], st.trim, side=(-s, c, 0)) for c, s in ring(6, 1)]; k.lathe([(0.3, 0), (0.4, 0.2), (0.14, 0.6), (0.02, 1.2)], (0, 0, r * 1.3), 8, INLAY)
        k.prism([(-0.62, 0.3), (0.62, 0.3), (0.62, 1.3), (0, 1.9), (-0.62, 1.3)], -r * 1.12, -r * 0.6, VOID); k.prism([(-0.95, 0.3), (-0.66, 0.3), (-0.66, 1.35), (0, 1.98), (0.66, 1.35), (0.66, 0.3), (0.95, 0.3), (0.95, 1.5), (0, 2.45), (-0.95, 1.5)], -r * 1.18, -r * 0.7, st.trim); k.stair(0, -r * 1.2, 1.5, 2, 0.17, 0.32)
    at(k, pod, -5.8, 6.0, 30); at(k, lambda: pod(2.3), 5.8, 3.6, -34)
    def temple():
        k.lathe([(3.5, 0), (3.5, 0.4), (3.2, 0.42), (3.2, 0.8), (2.9, 0.84)], (0, 0, 0), 18, st.foot); [k.lathe([(r, 0), (r, 0.2)], (0, -0.6, 0.0 + 0.19 * i), 18, st.tones[i % 3]) for i, r in enumerate((4.4, 4.0, 3.6))]; k.drum(2.2, 2.0, 0.8, 3.0, 3, n=14); k.ring(2.2, 2.95, 0.24); k.lathe([(2.3, 3.1), (2.1, 3.7), (1.4, 4.4), (0.8, 5.0), (0.5, 6.2), (0.24, 8.0), (0.02, 9.8)], (0, 0, 0), 14, PODSH); [k.fin([(c * 2.35, s * 2.35, 0.8), (c * 2.5, s * 2.5, 2.8), (c * 1.7, s * 1.7, 4.5), (c * 0.6, s * 0.6, 6.4)], [0.4, 0.42, 0.34, 0.1], [0.36, 0.34, 0.24, 0.08], st.trim, side=(-s, c, 0)) for c, s in ring(7, 1)]
        k.lathe([(0.62, 5.6), (0.8, 5.8), (0.5, 6.1)], (0, 0, 0), 12, st.trim); k.prism([(-0.75, 0.85), (0.75, 0.85), (0.75, 2.2), (0, 2.9), (-0.75, 2.2)], -2.45, -1.6, VOID); k.lathe([(0.05, 0), (0.24, 0.3), (0.05, 0.8)], (0, -2.5, 3.2), 6, INLAY)
    at(k, temple, -0.6, -4.6, 8); k.dwall(-8.4, -5.6, 5.2, 2.4, 40, broken=1, posts=(1, 0)); k.dwall(8.2, -5.2, 5.6, 2.4, -34, broken=-1, posts=(0, 1)); k.dwall(10.0, 0.4, 3.2, 2.2, -78, broken=1, posts=(1, 0))
    for x, y in ((-3.6, 0.8), (3.0, 0.2), (-5.4, -8.6), (4.4, -8.4)): k.cyl(0.24, 0.16, 1.3, (x, y, 0), n=6, paint=st.trim); [k.fin([(x + math.cos(a) * 0.12, y + math.sin(a) * 0.12, 1.2), (x + math.cos(a) * 0.34, y + math.sin(a) * 0.34, 1.6), (x + math.cos(a) * 0.16, y + math.sin(a) * 0.16, 2.1)], [0.14, 0.14, 0.02], [0.07] * 3, st.foot) for a in (0.5, 2.6, 4.7)]; k.lathe([(0.02, 1.4), (0.18, 1.75), (0.02, 2.3)], (x, y, 0), 5, INLAY)
    k.shroomtree(-9.0, 0.6, 6.4, 2.6, tilt=(0, 6)); k.shroomtree(8.8, 8.0, 7.0, 2.8, CAPO, GILLO, STEMT, tilt=(0, -5)); k.shroomtree(0.8, 9.6, 5.4, 2.2, CAPB, GILLO); [k.podshroom(x, y, s) for x, y, s in ((-8.0, 2.4, 0.6), (7.2, 6.4, 0.5), (1.8, 7.8, 0.6), (-9.6, -2.4, 0.45))]
    [k.box((r * 1.3, r, 0.5), (x, y, 0), rot=(9, 6, 50 * x), paint=st.tones[1], jitter=0.06) for x, y, r in ((-4.2, -7.0, 0.8), (6.4, -1.4, 0.9), (2.2, 3.8, 0.7))]; return k


# ---- the Mag'har Grounds -------------------------------------------------------------------------------------------------------------
def claydome(k, r=2.6, porch=True):
    """The Mag'har's house of clay: a fat dome with a neck open at the top, whorls daubed on it in red, one round window, an awning on two posts."""
    h = r * 1.15; k.lathe([(r * 1.05, 0), (r * 1.08, h * 0.18), (r * 1.0, h * 0.48), (r * 0.78, h * 0.8), (r * 0.5, h), (r * 0.42, h * 1.06), (r * 0.44, h * 1.3), (r * 0.5, h * 1.34)], (0, 0, 0), 18, MHCLAY); k.ring(r * 0.5, h * 1.28, 0.16, n=14, paint=TIMBER_D); k.disc(r * 0.42, (0, 0, h * 1.38), n=14, paint=VOID); [k.ring(r * q, h * z, 0.13, n=18, paint=CLAYD) for q, z in ((1.09, 0.03), (0.47, 1.05))]
    for a in (62, 128, 232, 300):
        q = k.mark(); k.tube([(math.cos(t) * r * 0.05 * (1 + t), 0, math.sin(t) * r * 0.05 * (1 + t)) for t in (j * 0.55 for j in range(17))], 0.07, MHMARK, n=4); k.group(q, rot=(-24, 0, 0)); k.group(q, loc=(0, -r * 0.97, h * 0.55)); k.group(q, rot=(0, 0, a))
    q = k.mark(); k.cyl(r * 0.19, r * 0.19, 0.2, (0, 0, 0), rot=(90, 0, 0), n=12, paint=TIMBER_D); k.cyl(r * 0.14, r * 0.14, 0.24, (0, 0, 0), rot=(90, 0, 0), n=12, paint=VGLOW); k.group(q, rot=(-14, 0, 0)); k.group(q, loc=(0, -r * 1.02, h * 0.48)); k.group(q, rot=(0, 0, 38))
    k.prism([(-r * 0.25, 0), (r * 0.25, 0), (r * 0.25, h * 0.45), (0, h * 0.58), (-r * 0.25, h * 0.45)], -r * 1.12, -r * 0.6, VOID); [k.tube([(s * r * 0.27, -r * 1.12, 0), (s * r * 0.27, -r * 1.12, h * 0.48), (0, -r * 1.1, h * 0.62)], 0.1, TIMBER_D, n=5) for s in (-1, 1)]
    if porch: k.fin([(0, -r * 0.95, h * 0.72), (0, -r * 1.35, h * 0.62), (0, -r * 1.72, h * 0.58)], [r * 0.8, r * 0.95, r * 1.1], [0.09] * 3, REDHIDE2); [k.tube([(s * r * 0.5, -r * 1.7, 0), (s * r * 0.5, -r * 1.7, h * 0.66)], 0.1, TIMBER, n=6) for s in (-1, 1)]; [k.fin([(q * r * 0.36, -r * 1.73, h * 0.56), (q * r * 0.36, -r * 1.75, h * 0.42)], [0.3, 0.04], [0.05, 0.03], REDHIDE2) for q in (-1, 0, 1)]
def catapult(k, x, y, turn=0): at(k, lambda: (k.box((1.7, 2.7, 0.28), (0, 0, 0.5), paint=TIMBER), [k.cyl(0.55, 0.55, 0.2, (s * 0.98, y_, 0.55), rot=(0, 90, 0), n=12, paint=TIMBER_D) for s in (-1, 1) for y_ in (-0.85, 0.85)], [k.tube([(s * 0.65, 0.3, 0.7), (s * 0.5, -0.2, 2.0)], 0.12, TIMBER_D, n=5) for s in (-1, 1)], k.tube([(-0.75, -0.2, 1.95), (0.75, -0.2, 1.95)], 0.13, TIMBER_D, n=6), k.tube([(0, -0.9, 0.9), (0, 1.9, 1.9)], [0.14, 0.1], TIMBER, n=6), k.lathe([(0.1, 0), (0.42, 0.14), (0.48, 0.36)], (0, 1.95, 1.8), 9, IRON), [k.spike((s * 0.8, -1.35, 0.6), (s * 0.3, -1, 0.2), 0.7, 0.1, FSTEEL) for s in (-1, 0, 1)]), x, y, turn)
def shieldrack(k, x, y, turn=0):
    def f(): [k.cyl(0.1, 0.08, 1.5, (s * 1.0, 0, 0), n=6, paint=TIMBER) for s in (-1, 1)]; k.tube([(-1.2, 0, 1.2), (1.2, 0, 1.2)], 0.08, TIMBER, n=5); [(k.cyl(0.46, 0.4, 0.12, (q * 0.6, -0.1, 0.85), rot=(90, 0, 0), n=12, paint=REDHIDE2 if q < 0 else MHCLAY), k.cyl(0.15, 0.1, 0.2, (q * 0.6, -0.15, 0.85), rot=(90, 0, 0), n=8, paint=IRON)) for q in (-1, 1)]; [(k.tube([(q, 0.25, 0), (q * 1.05, 0, 2.5)], 0.045, TIMBER_D, n=4), k.fin([(q * 1.05, 0, 2.45), (q * 1.06, 0, 2.95)], [0.22, 0.02], [0.06, 0.02], FSTEEL)) for q in (-0.3, 0.1)]
    at(k, f, x, y, turn)
def maghar():
    """The Mag'har Grounds: two great painted clay domes and a small one round a bonfire, catapults drawn up, shields and spears racked, old red banners."""
    k = Town('lm_pl_magharground', 1121); at(k, lambda: claydome(k, 2.9), -1.0, 7.2, 8); at(k, lambda: claydome(k, 2.9), 2.0, -7.0, -14); at(k, lambda: claydome(k, 1.7, False), -6.4, 0.6, 50); k.bonfire(2.4, 0.4, 1.2) ; catapult(k, 7.6, 4.2, -40); catapult(k, 8.4, -1.8, -80); shieldrack(k, -3.8, -3.6, 24); shieldrack(k, 5.4, 7.8, -20); k.crates([(-5.0, 4.4, 0.85, 12), (-5.9, 4.0, 0.6, 40), (6.4, -5.0, 0.8, -10)])
    [ogrebanner(k, x, y, 3.4, MHMARK) for x, y in ((-3.2, 2.0), (5.0, -3.2), (4.2, 3.8))]; k.palisade([(-8.6, 6.0), (-8.8, 3.0)], 1.7, 0.42); k.palisade([(-8.0, -3.6), (-5.6, -6.8), (-2.4, -8.6)], 1.7, 0.42); k.palisade([(9.8, 7.0), (6.8, 9.8)], 1.7, 0.42); k.pots([(-0.6, -2.0, 0.36), (-1.2, -1.6, 0.28), (3.6, 5.6, 0.34)]); sacks(k, ((-4.6, 3.2, 0.36), (6.9, -4.2, 0.38))); [k.torch(x, y, 2.0) for x, y in ((-1.2, 3.0), (4.6, -9.0))]; [k.rock(r, (x, y, 0), paint=REDROCK) for x, y, r in ((-9.2, -1.0, 0.9), (9.8, 2.0, 0.8))]; return k


# ---- the trolls of Northrend: Drak'Agal, Jintha'kalar -----------------------------------------------------------------------------------
def slabhouse(k, st, r=2.6, snow=False, runes=RUNEV):
    """A Drakkari house: a great square slab of a roof on four fat splayed legs, scrolled finials squared off at its corners, open all round."""
    k.box((r * 2.3, r * 2.3, 0.3), (0, 0, 0), paint=st.foot); k.box((r * 2.0, r * 2.0, 0.26), (0, 0, 0.3), paint=st.tones[1])
    for a in (-1, 1):
        for b in (-1, 1):
            k.box((1.05, 1.05, 0.5), (a * r * 0.78, b * r * 0.78, 0.5), paint=st.trim); k.box((0.95, 0.95, 2.0), (a * r * 0.78, b * r * 0.78, 0.95), rot=(b * 6, -a * 6, 0), paint=st.tones[0], taper=0.82, bevel=0.05); k.box((0.5, 1.02, 0.6), (a * r * 0.78, b * r * 0.78, 1.5), rot=(b * 6, -a * 6, 0), paint=st.tones[2]); k.box((1.15, 1.15, 0.34), (a * r * 0.7, b * r * 0.7, 2.8), paint=st.trim)
            x, y, z = a * r * 1.06, b * r * 1.06, 3.4; k.box((0.55, 0.55, 1.1), (x, y, z), paint=st.trim); k.box((0.95, 0.55, 0.4), (x + a * 0.25, y, z + 1.0), paint=st.trim); k.box((0.36, 0.5, 0.5), (x + a * 0.55, y, z + 0.66), paint=st.trim)
    k.box((r * 2.3, r * 2.3, 0.6), (0, 0, 3.1), paint=st.tones[0], taper=0.96, bevel=0.06); k.box((r * 1.9, r * 1.9, 0.55), (0, 0, 3.7), paint=st.tones[1], taper=0.86); k.box((r * 1.2, r * 1.2, 0.5), (0, 0, 4.25), paint=st.foot, taper=0.8); n = 6; [k.box((0.34, 0.14, 0.34), (-r * 0.9 + r * 1.8 * i / (n - 1), s * r * 1.14, 3.22), paint=st.tones[2]) for i in range(n) for s in (-1, 1)]; [k.box((0.14, 0.34, 0.34), (s * r * 1.14, -r * 0.9 + r * 1.8 * i / (n - 1), 3.22), paint=st.tones[2]) for i in range(n) for s in (-1, 1)]
    k.box((1.1, 1.1, 0.7), (0, 0.2, 0.56), paint=st.trim); k.box((0.7, 0.1, 0.3), (0, -0.37, 0.72), paint=runes)
    if snow: k.snowcap([(0, 0, 4.7, r * 0.5), (r * 0.7, -r * 0.6, 3.95, r * 0.3), (-r * 0.6, r * 0.7, 3.95, r * 0.34)], 0.26)
def pillarset(k, st, w=3.2, hs=(3.6, 2.0, 1.2, 2.8), turn=0):
    """Four square pillars on one stepped foot, each snapped at its own height."""
    k.box((w + 1.6, w + 1.6, 0.3), (0, 0, 0), paint=st.foot); k.box((w + 1.0, w + 1.0, 0.28), (0, 0, 0.3), paint=st.tones[1])
    for i, h in enumerate(hs): x, y = (-1, 1, 1, -1)[i] * w / 2, (-1, -1, 1, 1)[i] * w / 2; k.box((1.0, 1.0, 0.3), (x, y, 0.56), paint=st.trim); k.box((0.76, 0.76, h), (x, y, 0.8), paint=st.tones[i % 3], taper=0.92, bevel=0.04); [k.box((0.86, 0.86, 0.16), (x, y, 0.8 + z), paint=st.trim) for z in [q for q in (0.9, 1.9, 2.9) if q < h - 0.3]]; k.box((0.6, 0.5, 0.36), (x + 0.05, y, 0.72 + h), rot=(9, 12, 20 * i), paint=st.tones[2])
def troot(k, pts, r=0.24): k.vine(pts, r, r * 0.4)
def redtree(k, x, y, h, seed=0): deadtree(k, x, y, h * 0.86, DEADW, seed, 0.26, 4); [k.ball(q, (x + math.cos(seed + i * 1.3) * d, y + math.sin(seed + i * 1.3) * d, h * z), scale=(1.2, 1.1, 0.55), paint=REDLEAF2, sub=2, jitter=0.16) for i, (d, z, q) in enumerate(((0.2, 0.96, 1.0), (1.2, 0.8, 0.85), (1.1, 0.86, 0.8), (1.3, 0.74, 0.8)))]
def trollflag(k, x, y, h=3.0): k.box((0.3, 0.3, h), (x, y, 0), paint=TIMBER_D); k.box((1.1, 0.16, 0.18), (x, y - 0.05, h - 0.2), paint=TIMBER_D); k.prism([(x - 0.42, h - 0.2), (x + 0.42, h - 0.2), (x + 0.36, h * 0.3), (x, h * 0.16), (x - 0.36, h * 0.3)], y - 0.2, y - 0.13, DRAKRED); [k.box((0.4 - 0.12 * i, 0.06, 0.1), (x, y - 0.22, h * (0.78 - 0.13 * i)), paint=BONE) for i in range(3)]
def drakagal():
    """Drak'Agal: a drowned troll city: terraces and corner steps, broken pillars standing in fours, the round calendar of stone, one house still roofed, red-leaved trees."""
    k = Town('lm_pl_drakagal', 1122, DRAKST); st = k.st
    k.lathe([(4.2, 0), (4.2, 0.24), (3.9, 0.26)], (0, -1.6, 0), 24, st.foot); k.lathe([(3.8, 0.2), (3.8, 0.34)], (0, -1.6, 0), 24, st.tones[0]); [k.lathe([(r + 0.1, 0.3), (r + 0.1, 0.42), (r - 0.1, 0.42), (r - 0.1, 0.3)], (0, -1.6, 0), 24, st.trim) for r in (3.5, 2.4, 1.2)]; [k.box((0.5, 0.3, 0.12), (c * 2.95, -1.6 + s * 2.95, 0.34), rot=(0, 0, math.degrees(math.atan2(s, c)) + 90), paint=st.joint if i % 2 else DRAKRED) for i, (c, s) in enumerate(ring(12, 1))]; [k.box((0.24, 0.8, 0.12), (c * 1.8, -1.6 + s * 1.8, 0.34), rot=(0, 0, math.degrees(math.atan2(s, c)) + 90), paint=st.tones[2]) for c, s in ring(8, 1)]; k.lathe([(0.7, 0.3), (0.6, 0.5)], (0, -1.6, 0), 10, st.joint); [k.ball(0.12, (s * 0.24, -1.8, 0.5), paint=RUNEV, sub=1) for s in (-1, 1)]
    at(k, lambda: slabhouse(k, st, 2.3), 7.4, 5.6, -14); [at(k, lambda: pillarset(k, st, 2.4, h), x, y, t) for x, y, t, h in ((-7.0, 5.6, 10, (3.4, 1.9, 1.0, 2.8)), (8.4, -5.0, -12, (1.4, 3.2, 2.6, 0.9)), (-7.6, -6.6, 18, (2.8, 0.9, 3.4, 2.0)))]
    for i in range(4): w = 4.4 - 0.62 * i; k.box((w, w, 0.3), (0.2 + 0.31 * i, 8.0 + 0.31 * i, 0.3 * i), paint=st.tones[i % 3] if i % 2 else st.foot)
    k.box((1.7, 1.7, 1.0), (1.5, 9.2, 1.2), paint=st.trim); at(k, lambda: k.tiki(0, 0, 0.7, 1.8), 1.5, 9.2, 0, 1, 2.2)
    for i, (x, y) in enumerate(((-3.6, 3.6), (-2.4, 4.4), (3.6, 2.6), (4.8, 1.4), (-5.4, -2.4), (5.2, -3.6), (-1.0, -7.4), (0.6, -7.8), (2.2, -7.2), (-4.4, 1.2))): k.box((k.r.uniform(1.0, 1.5), k.r.uniform(0.9, 1.3), 0.14), (x, y, 0), rot=(0, 0, k.r.uniform(-20, 20)), paint=st.tones[i % 3])
    [redtree(k, x, y, h, i) for i, (x, y, h) in enumerate(((-10.6, 0.2, 5.2), (11.0, 0.6, 5.0), (4.2, -9.4, 4.6)))]; [trollflag(k, x, y) for x, y in ((-3.8, 6.6), (4.4, 6.8), (-4.8, -5.0))]; troot(k, [(-9.6, -2.2, -0.1), (-8.2, -3.4, 0.9), (-6.4, -4.0, 0.6), (-5.2, -4.4, -0.1)]); troot(k, [(10.6, 2.4, -0.1), (9.6, 3.2, 1.4), (8.6, 4.0, 0.4)]); troot(k, [(2.8, 10.4, -0.1), (3.4, 9.0, 1.2), (3.6, 7.2, -0.1)])
    [k.flowpool(x, y, a, b, i, P('#4a5e5a', '#62786f', 0.9, 0.2), st.foot) for i, (x, y, a, b) in enumerate(((-3.4, -9.4, 2.4, 1.2), (4.6, 10.8, 1.8, 1.0)))]; return k
def jinthakalar():
    """Jintha'kalar: the ruined troll city in the snow: a round altar gripped by stone claws, the tall stepped tower, a slab house on its four legs, broken arches."""
    k = Town('lm_pl_jinthakalar', 1123, JST); st = k.st
    def altar():
        [k.lathe([(r, z), (r, z + 0.5)], (0, 0, 0), 16, st.foot if i % 2 else st.tones[0]) for i, (r, z) in enumerate(((3.4, 0), (2.9, 0.5), (2.4, 1.0)))]; k.ring(2.45, 1.45, 0.14, n=16); k.disc(2.1, (0, 0, 1.62), n=16, paint=st.joint); k.box((1.2, 0.8, 0.8), (0, 0.3, 1.5), paint=st.trim); [k.fin([(c * 3.6, s * 3.6, 0), (c * 3.8, s * 3.8, 1.8), (c * 3.1, s * 3.1, 3.3), (c * 2.2, s * 2.2, 3.8)], [0.8, 0.7, 0.5, 0.05], [0.7, 0.6, 0.4, 0.05], st.trim, side=(-s, c, 0)) for i, (c, s) in enumerate(ring(6, 1)) if i != 0 or abs(c) > 0.3]
        ramp_ = 6; [k.box((1.8, 0.5, 1.45 - 0.23 * i), (0, -2.6 - 0.46 * i, 0), paint=st.tones[i % 3]) for i in range(ramp_)]; [k.box((0.36, 2.9, 0.5), (s * 1.1, -3.9, 0.55), rot=(26, 0, 0), paint=st.trim) for s in (-1, 1)]
    at(k, altar, 6.2, 7.4, -20)
    def tower():
        z = 0
        for i, (w, h) in enumerate(((4.4, 0.6), (3.7, 2.6), (3.0, 2.4), (2.3, 2.0), (1.6, 1.2))): k.box((w, w, h), (0, 0, z), paint=st.foot if i == 0 else st.tones[i % 3], taper=1 if i == 0 else 0.86, bevel=0.05); (k.box((w * 0.98, w * 0.98, 0.3), (0, 0, z + h - 0.12), paint=st.trim), [k.box((0.36, 0.36, 0.5), (a * w * 0.42, b * w * 0.42, z + h + 0.1), paint=st.trim) for a in (-1, 1) for b in (-1, 1)], [k.box((0.4, 0.12, 0.7), (0, s * -w * 0.46, z + h * 0.34), rot=(-4 * s, 0, 0), paint=RUNEV) for s in (-1, 1)] if i > 1 else None) if i else None; z += h
        k.prism([(-0.5, 0.6), (0.5, 0.6), (0.4, 2.5), (-0.4, 2.5)], -1.95, -1.2, VOID); k.box((1.5, 0.5, 0.4), (0, -1.8, 2.5), paint=st.trim); [k.box((1.5, 0.4, 0.6 - 0.2 * i), (0, -2.35 - 0.36 * i, 0), paint=st.tones[i]) for i in range(3)]; k.snowcap([(1.5, -1.4, 3.2, 0.5), (-1.2, 1.2, 5.6, 0.5), (0, 0, 8.75, 0.6)], 0.3)
    at(k, tower, -7.4, 3.6, 20); at(k, lambda: slabhouse(k, st, 2.4, True), 3.6, -7.6, -10)
    for x, y, t, b in ((-1.4, 8.8, 0, 0), (-6.0, -5.4, 40, 1)):
        def arch(): [k.box((0.9, 0.9, 3.0 if not (b and s > 0) else 1.7), (s * 1.6, 0, 0), paint=st.tones[0], taper=0.9, bevel=0.05) for s in (-1, 1)]; [k.box((1.15, 1.15, 0.35), (s * 1.6, 0, 0), paint=st.foot) for s in (-1, 1)]; (k.box((4.4, 1.0, 0.7), (0, 0, 2.95), paint=st.trim, taper=0.96), [k.box((0.5, 0.6, 0.7), (s * 1.95, 0, 3.6), paint=st.trim) for s in (-1, 1)], k.snowcap([(0.4, 0, 3.65, 0.7)], 0.3)) if not b else k.box((2.4, 0.9, 0.6), (1.0, -0.9, 0), rot=(4, 14, 26), paint=st.trim)
        at(k, arch, x, y, t)
    trollw = ((-10.8, -2.0, 60, 3.2), (9.8, 0.4, 84, 3.6), (-1.2, -10.4, -10, 2.8)); [at(k, lambda: ([k.box((0.78, 0.7, 0.5 + 0.5 * ((i * 3 + int(L)) % 3)), (-L / 2 + 0.8 * i, 0, 0.26), paint=st.tones[i % 3]) for i in range(round(L / 0.8) + 1)], k.box((L + 1.2, 1.1, 0.28), (0, 0, 0), paint=st.foot)), x, y, t) for x, y, t, L in trollw]
    for i in range(13): t = i / 12; x, y = -3.4 + 4.6 * t, -4.6 + 9.2 * t; k.box((k.r.uniform(1.2, 1.7), 0.62, 0.12), (x + 0.4 * math.sin(i), y, 0), rot=(0, 0, k.r.uniform(-12, 12) - 20), paint=st.tones[i % 3])
    [deadtree(k, x, y, h, P('#4e5c66', '#6c7c88', 0.55, 0.35), i, 0.26, 5) for i, (x, y, h) in enumerate(((-10.6, 8.6, 5.4), (10.4, -4.4, 5.2), (-5.0, -10.0, 4.8)))]; k.snowcap([(-9.0, -5.6, 0, 1.5), (1.6, 3.4, 0, 1.2), (9.4, 11.0, 0, 1.3), (7.6, -10.6, 0, 1.4), (-3.6, 10.8, 0, 1.2), (6.4, 2.0, 0, 1.0)], 0.26); return k


# ---- Purgation Isle --------------------------------------------------------------------------------------------------------------------
def purgation():
    """Purgation Isle: an Alliance watch lost to its own dead: the fallen tower at the head of the isle, a garden still fenced and trellised, black burnt pines."""
    k = Town('lm_pl_purgation', 1124, GREY); st = k.st; k.crag(0.6, 5.4, 4.8, 0.7, ROCK); at(k, lambda: ruintower(k, 5.8), 0.6, 5.2, 0, 1.1, 0.35)
    def trellis(): [k.box((0.14, 0.14, 2.3), (s * 0.9, 0, 0), paint=TIMBER) for s in (-1, 1)]; [k.tube([(-0.9 + 0.36 * i, 0, 0.3), (-0.9 + 0.36 * (i + (1 if i < 5 else 0)), 0, 2.1)], 0.035, TIMBER_D, n=4) for i in range(6)]; [k.tube([(-0.9, 0, z), (0.9, 0, z)], 0.04, TIMBER_D, n=4) for z in (0.5, 1.0, 1.5, 2.0)]; k.vine([(-0.8, -0.05, 0), (-0.2, -0.08, 0.9), (0.4, -0.05, 1.6), (0.8, -0.06, 2.2)], 0.05, 0.02, every=9, spike=0.01, paint=WEEDS, n=4); [k.ball(0.16, (x, -0.1, z), scale=(1.3, 0.5, 1), paint=WEEDS, sub=1) for x, z in ((-0.4, 0.7), (0.1, 1.2), (0.5, 1.8))]
    def garch(): [k.box((0.18, 0.7, 2.3), (s * 0.8, 0, 0), paint=TIMBER) for s in (-1, 1)]; k.tube([(math.cos(a) * 0.82, 0, 2.3 + math.sin(a) * 0.75) for a in (math.pi * j / 8 for j in range(9))], 0.13, TIMBER, n=5); [k.ball(0.22, (math.cos(a) * 0.86, -0.05, 2.3 + math.sin(a) * 0.8), paint=WEEDS, sub=1, jitter=0.06) for a in (0.5, 1.2, 2.0, 2.7)]
    [at(k, trellis, x, y, t) for x, y, t in ((-6.4, -2.0, 80), (6.0, -4.2, -70), (-2.6, -7.0, 10))]; at(k, garch, 1.4, -2.2, 0); at(k, garch, 1.2, -8.2, 0); [bed(k, x, y, t, kd) for x, y, t, kd in ((-3.6, -3.4, 0, 1), (-3.4, -5.0, 0, 2), (4.0, -4.0, 0, 0), (3.8, -5.8, 0, 1))]
    k.fence([(-6.6, -4.0), (-6.4, -7.2), (-4.0, -8.4), (-0.4, -8.4)]); k.fence([(2.8, -8.4), (5.6, -8.0), (6.6, -6.0)]); k.fence([(-6.8, 0.2), (-6.4, 2.6)])
    for x, y in ((-0.2, -4.6), (2.8, -2.6)): k.cyl(0.13, 0.09, 2.2, (x, y, 0), n=7, paint=IRON); k.box((0.34, 0.34, 0.42), (x, y, 2.2), paint=PANE, taper=1.15); k.hip(0.42, 0.42, 2.62, 0.24, DARK_R, at=(x, y), rows=1, over=0.08)
    def pine(h, s): k.cyl(0.24, 0.05, h, (0, 0, 0), n=6, paint=CHARW); [k.tube([(0, 0, h * (0.35 + 0.1 * i)), (math.cos(s + i * 2.4) * (1.3 - 0.18 * i), math.sin(s + i * 2.4) * (1.3 - 0.18 * i), h * (0.32 + 0.1 * i))], [0.09, 0.02], CHARW, n=4) for i in range(6)]
    [at(k, lambda: pine(h, i), x, y) for i, (x, y, h) in enumerate(((-7.0, 5.6, 5.6), (7.4, 3.0, 5.2), (6.6, 8.6, 5.8), (-5.4, 9.2, 5.0), (8.2, -1.6, 4.6)))]; [k.grave(x, y, 0.9, i % 2, 8 * i) for i, (x, y) in enumerate(((-4.4, -0.6), (-3.0, -0.4)))]; [k.rock(r, (x, y, 0), paint=ROCK) for x, y, r in ((-6.8, -8.6, 0.8), (7.8, -7.6, 0.9), (5.0, 3.4, 0.7))]; return k


ALL = {'lm_pl_alcaz': alcaz, 'lm_pl_ravenholdt': ravenholdt, 'lm_pl_blackhoof': blackhoof, 'lm_pl_hatchethills': hatchet, 'lm_pl_barrierhills': barrier, 'lm_pl_bloodmaulcamp': bloodmaul, 'lm_pl_bouldermok': bouldermok,
       'lm_pl_mosswalker': mosswalker, 'lm_pl_palea': palea, 'lm_pl_veilvekh': vekh, 'lm_pl_veillithic': lithic, 'lm_pl_veilreskk': reskk, 'lm_pl_skethcamp': skethcamp, 'lm_pl_skethwreck': skethwreck,
       'lm_pl_wyrmskull': wyrmskull, 'lm_pl_mightstone': mightstone, 'lm_pl_westwind': westwind, 'lm_pl_ivar': ivar, 'lm_pl_valgan': valgan, 'lm_pl_bohamu': bohamu, 'lm_pl_magharground': maghar, 'lm_pl_drakagal': drakagal, 'lm_pl_jinthakalar': jinthakalar, 'lm_pl_purgation': purgation}
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
