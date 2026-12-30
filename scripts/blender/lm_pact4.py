# The Horde's towns made whole (Steve 2026-12-30: "Yes, after the gnomes"): the buildings WoW places in each that ours lacked, found by
# holding every town against WoW's own list (scripts/wow-maps/townbuildings.txt; docs/horde-towns.md, What was missing). Shapes after WoW's own
# buildings, colours after its pictures. Fronts toward -Y, in metres.
#
#   python scripts/blender/lm_pact4.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from lm_pact2 import *
from lm_pact import Clay, TAN, TAND, SWIRL, Iron, HOLD, HTRIM, HSTEEL, IRON_T, IRON
DECKB = P('#8a8478', '#a09a8c', 0.72, 0.35, var='#767066'); BOGROCK = Paint('#5a6458', top='#7c8874', dark=0.6, blotch=0.35); BOGSTONE = Stone('#6e7a68', '#5e6a5a', '#7c8874', '#8a9682', '#525c4e', '#3c443a'); BOGDAUB = P('#8a8a64', '#a2a27a', 0.75, 0.3, var='#767652')
SMOKED = P('#3a3230', '#50443e', 0.7, 0.3); COAL = Paint('#ff8a30', dark=1.0, glow=('#ff5010', 0.8)); BRONZE = P('#8a6a34', '#b08c4a', 0.6, 0.25); GLASSV = Paint('#7a5ac8', top='#b8a0f0', dark=0.75, glow=('#6040c0', 0.2)); MUD = P('#4e3a2a', '#60483a', 0.85, 0.4); PIGP = P('#c08a7a', '#d8a494', 0.75, 0.2)

# ---- the orcs ----
def smith(name, seed, tiles, rock, stone, post):
    """The orcs' smithy (Orcblacksmith): a round roof in two tiers on stout posts, out on an apron of rock with steps up to it, tusks at the
    eaves, and under it the forge, its anvil, a trough and racks of blades."""
    k = Pact(name, seed); r = 2.75; Z = 0.55
    k.loft(9, [(3.75, 0), (3.5, Z)], rock, at=(0, 0.2)); k.loft(9, [(3.45, Z), (3.4, Z + 0.06)], stone.tones[2], at=(0, 0.2))
    for i in range(11):
        a = math.radians(-90 + 360 * (i + 0.5) / 11)
        if i in (0, 10): continue
        k.rock(k.r.uniform(0.5, 0.72), (math.cos(a) * 3.55, 0.2 + math.sin(a) * 3.55, 0.12), scale=(1.1, 1.1, 0.85), paint=rock, rough=0.2, sub=2)
    [k.box((2.0 + 0.3 * i, 0.5, Z - 0.16 * i), (0, -3.35 - 0.42 * i, 0), paint=stone.tones[i % 3], jitter=0.04) for i in range(3)]
    for i in range(6):
        a = math.radians(-60 + 60 * i); c, s = math.cos(a), math.sin(a); x, y = c * r * 0.86, s * r * 0.86
        k.tube([(x, y, Z), (x * 0.99, y * 0.99, Z + 2.1)], [0.27, 0.21], post, n=7); k.cyl(0.36, 0.3, 0.32, (x, y, Z), n=7, paint=stone.trim); [k.cyl(0.3, 0.29, 0.13, (x, y, Z + z), n=7, paint=LASH) for z in (0.85, 1.5)]
    z = Z + 1.95; k.fur(12, r * 1.16, z + 0.1, h=0.26); k.tiled(12, r * 1.25, z, r * 0.68, z + 0.75, 3, paints=tiles)
    k.cyl(r * 0.66, r * 0.7, 0.62, (0, 0, z + 0.6), n=12, paint=SMOKED); [k.box((0.15, 0.15, 0.62), (x, y, z + 0.6), paint=post) for x, y in ring(12, r * 0.7)];
    k.tiled(12, r * 0.86, z + 1.15, r * 0.24, z + 1.95, 3, paints=tiles); k.cyl(0.62, 0.62, 0.3, (0, 0, z + 1.88), n=8, paint=post); k.tiled(8, 0.85, z + 2.15, 0.06, z + 2.6, 2, paints=tiles)
    for i in range(6): a = math.radians(-60 + 60 * i); c, s = math.cos(a), math.sin(a); k.tube([(c * r * 0.95, s * r * 0.95, z + 0.45), (c * r * 1.3, s * r * 1.3, z + 0.15), (c * r * 1.47, s * r * 1.47, z + 0.4), (c * r * 1.46, s * r * 1.46, z + 0.95)], [0.13, 0.17, 0.14, 0.01], TUSK, n=6); k.cyl(0.21, 0.2, 0.16, (c * r * 1.27, s * r * 1.27, z + 0.08), n=6, paint=BAND)
    # (the forge at the back, its hood up into the roof)
    k.drum(0.95, 0.9, Z, 0.8, 2, n=9, at=(0, 1.0), paints=stone.tones); k.cyl(0.72, 0.72, 0.1, (0, 1.0, Z + 0.76), n=9, paint=COAL); [k.rock(0.17, (math.cos(a) * 0.4, 1.0 + math.sin(a) * 0.4, Z + 0.8), paint=COAL if i % 2 else SMOKED) for i, a in enumerate((0.3, 1.4, 2.6, 3.8, 5.0))]; k.loft(6, [(1.0, Z + 1.55), (0.42, Z + 2.5)], IRON, at=(0, 1.0))
    k.cyl(0.36, 0.42, 0.45, (0.1, -0.75, Z), n=8, paint=BEAM); k.box((0.78, 0.36, 0.26), (0.1, -0.75, Z + 0.45), paint=HSTEEL); k.tube([(0.45, -0.75, Z + 0.62), (0.88, -0.75, Z + 0.66)], [0.13, 0.02], HSTEEL, n=5)
    k.box((1.1, 0.5, 0.45), (-1.45, -0.2, Z), rot=(0, 0, 70), paint=BEAM_L); k.box((0.92, 0.34, 0.05), (-1.45, -0.2, Z + 0.43), rot=(0, 0, 70), paint=P('#3c6a78', '#5c90a0', 0.6))
    m = k.mark(); [k.box((0.12, 0.12, 1.3), (x, 0, 0), paint=BEAM_L) for x in (-0.6, 0.6)]; [k.box((1.4, 0.1, 0.1), (0, 0, q), paint=BEAM_L) for q in (0.45, 1.1)]
    for i, x in enumerate((-0.4, -0.1, 0.2, 0.45)): k.box((0.1, 0.05, 1.0), (x, -0.12, 0.35), rot=(6, 0, 0), paint=HSTEEL); k.box((0.24, 0.08, 0.06), (x, -0.13, 0.55), rot=(6, 0, 0), paint=BRONZE)
    k.group(m, rot=(0, 0, -62)); k.group(m, loc=(1.75, 0.25, Z)); k.box((0.5, 0.5, 0.1), (3.1, -1.9, 0.62), paint=BEAM_L); k.torch(-2.1, -3.5, 1.7); k.torch(2.1, -3.5, 1.7); return k

def kennel():
    """The wolves' kennel (Orckennel): a long low den, its sagging red roof steep at the ridge and wide at the eaves, a great horn curling
    off either end, barred stalls down its side and bones about."""
    k = Pact('lm_pt_kennel', 802); W, D, h = 2.5, 6.4, 1.35
    k.box((W * 2 - 0.5, D - 0.3, h), (0, 0, 0), paint=SMOKED); st = RUBBLE
    for s in (-1, 1):
        for i in range(9): k.rock(0.44, (s * (W - 0.2), -D / 2 + 0.4 + 0.71 * i, 0.12), scale=(0.8, 1.1, 0.95), paint=st.tones[i % 3], rough=0.15, sub=2)
        [k.box((0.3, 0.3, h + 0.3), (s * (W - 0.12), y, 0), paint=BEAM) for y in (-D / 2, -D / 6, D / 6, D / 2)]
    def slope(z0, x0, z1, x1, rows, over):   # (planks of red tile, sagging in the middle)
        for s in (-1, 1):
            for a in range(rows):
                t0, t1 = a / rows, (a + 1) / rows; n = 9
                for j in range(n):
                    y = -D / 2 - over + (D + 2 * over) * (j + 0.5) / n; sag = 0.26 * (1 - (y / (D / 2 + over)) ** 2); X = x0 + (x1 - x0) * (t0 + t1) / 2; Q = z0 + (z1 - z0) * (t0 + t1) / 2 - sag; L = math.hypot(x1 - x0, z1 - z0) / rows * 1.25
                    k.box((L, (D + 2 * over) / n * 0.96, 0.1), (s * X, y, Q + 0.05 * (a % 2)), rot=(k.r.uniform(-2, 2), s * math.degrees(math.atan2(z0 - z1, x1 - x0)) * 1.0, k.r.uniform(-2, 2)), paint=BRIGHT_T[(a + j) % 3], jitter=0.015)
    slope(2.35, 1.1, 1.35, 3.1, 4, 0.5); slope(3.75, 0.05, 2.25, 1.25, 4, 0.35)
    v = [(-1.2, 1.2), (1.2, 1.2), (1.15, 2.1), (0.1, 3.4), (-0.1, 3.4), (-1.15, 2.1)]; [k.prism(v, y - 0.08, y + 0.08, DAUB_D) for y in (-D / 2 + 0.15, D / 2 - 0.15)]
    k.tube([(0, -D / 2 - 0.4, 3.85), (0, 0, 3.55), (0, D / 2 + 0.4, 3.85)], 0.17, BEAM, n=6)
    for s in (-1, 1): k.tube([(0, s * (D / 2 + 0.3), 3.85), (0, s * (D / 2 + 1.0), 4.0), (0, s * (D / 2 + 1.5), 4.5), (0, s * (D / 2 + 1.55), 5.1)], [0.3, 0.26, 0.17, 0.01], TUSK, n=8); k.cyl(0.35, 0.34, 0.2, (0, s * (D / 2 + 0.45), 3.86), rot=(90, 0, 0), n=8, paint=BAND)
    for s in (-1, 1):
        for y in (-D / 2 - 0.35, 0, D / 2 + 0.35): k.tube([(s * 1.2, y, 2.45), (s * 3.25, y, 1.25)], 0.11, BEAM, n=5); k.tube([(s * 3.0, y, 0), (s * 3.05, y, 1.45)], [0.16, 0.13], BEAM_L, n=6)
    F = -D / 2 - 0.02
    for s in (-1, 1): k.tube([(s * 1.05, F - 0.55, 0), (s * 1.0, F - 0.5, 2.0)], [0.3, 0.26], WHITEHIDE, n=7); k.cyl(0.3, 0, 0.7, (s * 1.0, F - 0.5, 2.0), n=7, paint=TUSK); [k.cyl(0.33, 0.33, 0.14, (s * 1.03, F - 0.53, z), n=7, paint=BAND) for z in (0.7, 1.4)]
    k.box((2.2, 0.3, 0.28), (0, F - 0.5, 1.75), paint=BEAM); k.skull(0, F - 0.72, 1.7, 0.34); k.prism([(-0.7, 0), (0.7, 0), (0.7, 1.55), (-0.7, 1.55)], F - 0.14, F + 0.2, VOID)
    for s in (-1, 1): [k.box((0.08, 0.1, 1.0), (s * 1.75 + x, F - 0.12, 0.2), paint=IRON) for x in (-0.36, -0.12, 0.12, 0.36)]; k.box((1.0, 0.08, 1.0), (s * 1.75, F - 0.02, 0.2), paint=VOID); k.box((1.1, 0.14, 0.12), (s * 1.75, F - 0.12, 1.2), paint=BEAM)
    k.cyl(0.42, 0.34, 0.26, (1.95, F - 1.0, 0), n=9, paint=BEAM_L); k.ball(0.3, (1.95, F - 1.0, 0.2), scale=(1, 1, 0.5), paint=P('#8a3428', '#a84838'), sub=1); [k.tube([(x, y, 0.08), (x + 0.45, y + 0.2, 0.1)], 0.06, TUSK, n=5) for x, y in ((-1.9, F - 0.9), (-1.5, F - 1.3), (0.9, F - 1.4))]; return k

def magetower():
    """The warlocks' tower of Outland (Orcmagetower_Expansion): six sides of pale stone under a wide red skirt of a roof, a banded shaft, and a
    high flaring cap spiked at every corner, a crown of iron thorns on its head."""
    k = Pact('lm_pt_magetower', 803); n = 6; st = RUBBLE
    k.loft(n, [(2.75, 0), (2.6, 0.45)], st.foot); k.drum(2.5, 2.3, 0.4, 1.75, 3, n=n * 2, paints=st.tones); k.loft(n, [(2.25, 0.4), (2.1, 2.2)], st.joint); [k.box((0.4, 0.4, 2.0), (x, y, 0.2), rot=(0, 0, 60 * i), paint=st.trim) for i, (x, y) in enumerate(ring(n, 2.5))]
    k.loft(n, [(2.1, 2.1), (2.1, 2.75)], BLACKC); k.lamps(n, 2.05, 2.2, w=1.1, h=0.4); [k.box((0.2, 0.2, 0.75), (x, y, 2.1), paint=BEAM) for x, y in ring(n * 2, 2.12)]
    k.fur(n, 3.55, 2.6, h=0.3); k.tiled(n, 3.95, 2.35, 1.55, 3.85, 5, paints=BRIGHT_T)
    for x, y in ring(n, 1.0): k.tube([(x * 1.5, y * 1.5, 3.95), (x * 4.05, y * 4.05, 2.4), (x * 4.45, y * 4.45, 2.55)], [0.14, 0.16, 0.1], BEAM, n=5); k.cyl(0.15, 0.0, 0.7, (x * 4.4, y * 4.4, 2.5), n=5, paint=TUSK)
    k.drum(1.5, 1.32, 3.7, 1.9, 4, n=n * 2, paints=st.tones); k.loft(n, [(1.35, 3.7), (1.25, 5.6)], st.joint)
    for z in (3.85, 5.35): k.loft(n, [(1.72, z), (1.72, z + 0.26)], st.trim)
    k.roundme(lambda i: (k.slit(0, -1.38, 4.45, 0.4, 0.5)), n)
    k.loft(n, [(1.2, 5.6), (1.2, 6.25)], BLACKC); k.lamps(n, 1.18, 5.75, w=0.7, h=0.36); [k.box((0.17, 0.17, 0.72), (x, y, 5.58), paint=BEAM) for x, y in ring(n, 1.4)]
    k.tiled(n, 2.3, 6.0, 1.35, 6.75, 2, paints=BRIGHT_T); k.tiled(n, 1.42, 6.68, 0.86, 8.05, 4, paints=BRIGHT_T); k.loft(n, [(0.9, 7.95), (1.12, 8.15), (1.12, 8.42), (0.9, 8.42)], st.trim)
    for x, y in ring(n, 1.0): k.tube([(x * 0.9, y * 0.9, 8.0), (x * 1.45, y * 1.45, 6.75), (x * 2.35, y * 2.35, 6.05), (x * 3.05, y * 3.05, 6.2)], [0.1, 0.13, 0.14, 0.01], BEAM, n=5); k.tube([(x * 1.0, y * 1.0, 8.3), (x * 1.22, y * 1.22, 8.95), (x * 1.0, y * 1.0, 9.7)], [0.14, 0.12, 0.01], TUSK, n=6)
    k.cyl(0.42, 0.42, 0.3, (0, 0, 8.4), n=8, paint=IRON); k.cyl(0.34, 0.34, 0.05, (0, 0, 8.7), n=8, paint=FELPOOL_)
    m = k.mark(); k.box((1.9, 1.6, 2.0), (0, 0, 0), paint=DAUB_D); k.pitched(1.0, 1.95, 0.95, -1.15, 1.2, Roof('#8a3220', '#762a1c', '#5a3a2a'), rows=3, over=0.4); k.prism([(-0.62, 0), (0.62, 0), (0.62, 1.2), (0.35, 1.7), (-0.35, 1.7), (-0.62, 1.2)], -0.9, 0.2, VOID); [k.box((0.24, 0.26, 2.05), (s * 0.9, -0.82, 0), paint=BEAM) for s in (-1, 1)]; k.group(m, loc=(0, -2.75, 0)); [k.horn(s * 1.35, -3.9, 1.85, 0.8, 0.3, 0.13) for s in (-1, 1)]
    for s in (-1, 1): k.torch(s * 1.75, -3.8, 1.7); k.prism([(s * 1.95 - 0.34, 2.05), (s * 1.95 + 0.34, 2.05), (s * 1.95 + 0.3, 0.8), (s * 1.95, 0.55), (s * 1.95 - 0.3, 0.8)], -2.42, -2.34, RED_B); k.emblem(s * 1.95, -2.45, 1.45, 0.4)
    return k
FELPOOL_ = Paint('#8cf040', dark=1.0, glow=('#60d018', 0.5))

def horned(k, w, z, rise, h, tiles=None, dormers=True):
    """The orcs' square roof: a wide eave, a hump to a point, a great horn out of each corner and a tusk from a slot in every side."""
    tiles = tiles or BRIGHT_T; k.loft(4, [(w * 0.96 / R2, z - 0.12), (w * 1.02 / R2, z + 0.06)], BEAM); k.tiled(4, w * 1.02 / R2, z, w * 0.55 / R2, z + rise * 0.5, 3, paints=tiles); k.tiled(4, w * 0.57 / R2, z + rise * 0.47, 0.1, z + rise, 3, paints=tiles)
    for sx in (-1, 1):
        for sy in (-1, 1): q = w * 0.4; k.cyl(0.36, 0.3, 0.3, (sx * q, sy * q, z + 0.18), n=7, paint=BAND); k.tube([(sx * q, sy * q, z + 0.25), (sx * q * 1.2, sy * q * 1.2, z + h * 0.45), (sx * q * 1.02, sy * q * 1.02, z + h)], [0.3, 0.24, 0.01], TUSK, n=8)
    if dormers: k.roundme(lambda i: (k.box((0.7, 0.3, 0.5), (0, -w * 0.4, z + 0.12), paint=VOID), k.tube([(0, -w * 0.36, z + 0.3), (0, -w * 0.5, z + 0.5), (0, -w * 0.52, z + 1.05)], [0.22, 0.17, 0.01], TUSK, n=6)), 4)
def twostorey():
    """Shadowmoon Village's inn (Orctwostory): two floors of daub drawn in as they rise from a stone foot, a wide roof with a horn at every corner."""
    k = Pact('lm_pt_twostorey', 804); k.batter(4.9, 4.5, 0, 0.85, 1, 5); k.loft(4, [(4.35 / R2, 0.8), (3.3 / R2, 4.1)], DAUB)
    for sx in (-1, 1):
        for sy in (-1, 1): k.tube([(sx * 2.2, sy * 2.2, 0.75), (sx * 1.66, sy * 1.66, 4.2)], [0.2, 0.17], BEAM, n=5)
    k.roundme(lambda i: (k.beam((-1.95, -1.98, 2.35), (1.95, -1.98, 2.35), 0.14), k.slit(-0.75, -1.8, 2.95, 0.55, 0.55), k.slit(0.75, -1.8, 2.95, 0.55, 0.55), [k.tube([(s * 1.75, -1.75, 3.6), (s * 2.25, -2.25, 3.55), (s * 2.35, -2.35, 4.0)], [0.17, 0.13, 0.01], TUSK, n=6) for s in (1,)]), 4)
    for i in (1, 2, 3):  # (posts, a cross-beam and a hung hide with a shield on the walls with no door)
        m = k.mark(); [k.tube([(x, -2.2, 0.85), (x * 0.87, -1.92, 2.3)], 0.1, BEAM, n=5) for x in (-1.15, 1.15)]; k.tube([(-1.95, -2.12, 1.05), (1.95, -2.12, 1.05)], 0.09, BEAM, n=5)
        h = k.mark(); k.prism([(-0.55, 0.95), (-0.2, 0.8), (0.05, 0.98), (0.35, 0.78), (0.6, 1.0), (0.6, 2.2), (-0.55, 2.2)], -0.04, 0.04, RED_B); k.tube([(-0.75, -0.06, 2.22), (0.8, -0.06, 2.22)], 0.07, BEAM, n=5); k.cyl(0.36, 0.36, 0.08, (0, -0.06, 1.6), rot=(90, 0, 0), n=10, paint=BEAM_L); k.cyl(0.12, 0.05, 0.12, (0, -0.13, 1.6), rot=(90, 0, 0), n=8, paint=TUSK); k.group(h, rot=(-8, 0, 0), loc=(0, -2.4, 0))
        k.group(m, rot=(0, 0, 90 * i))
    horned(k, 5.0, 4.15, 1.45, 2.0); k.slabdoor(-2.45, 1.3, 1.75, deep=0.8); m = k.mark(); k.awn(1.7, 1.2, 2.2, RED_B, 0.35, 0.15); k.group(m, loc=(0, -3.25, 0)); k.flagpole(2.35, -3.1, 3.0, w=0.8); k.goods([(-2.4, -2.9), (-3.0, -2.4), (2.9, -1.5)]); return k
def orchut():
    """Splintertree Post's hut (Orchut): one low floor on a broad stone foot, all roof above it, horns at the corners."""
    k = Pact('lm_pt_orchut', 805); k.batter(5.0, 4.5, 0, 0.75, 1, 5); k.loft(4, [(4.3 / R2, 0.7), (3.95 / R2, 2.0)], DAUB); k.roundme(lambda i: ([k.tube([(x, -2.12, 0.7), (x * 0.94, -1.98, 2.05)], 0.13, BEAM, n=5) for x in (-2.05, -0.95, 0.95, 2.05)], k.slit(-1.5, -2.06, 1.15, 0.5, 0.4), k.slit(1.5, -2.06, 1.15, 0.5, 0.4)), 4)
    horned(k, 5.1, 2.05, 2.6, 2.1); k.slabdoor(-2.5, 1.25, 1.6, deep=0.7); [k.torch(s * 1.5, -3.2, 1.6) for s in (-1, 1)]; k.goods([(2.8, -2.3), (3.2, -1.6)]); return k
def pig(k, x, y, t=0, s=1.0):
    m = k.mark(); k.ball(0.34, (0, 0, 0.42), scale=(0.85, 1.4, 0.85), paint=PIGP, sub=2); k.ball(0.23, (0, -0.52, 0.46), paint=PIGP, sub=2); k.cyl(0.1, 0.1, 0.14, (0, -0.72, 0.42), rot=(90, 0, 0), n=7, paint=PIGP); [k.cyl(0.07, 0.09, 0.22, (a * 0.17, b * 0.28, 0), n=5, paint=PIGP) for a in (-1, 1) for b in (-1, 1)]; [k.prism([(a * 0.08, 0.6), (a * 0.22, 0.58), (a * 0.18, 0.78)], -0.5, -0.44, PIGP) for a in (-1, 1)]; k.group(m, rot=(0, 0, t), scale=s); k.group(m, loc=(x, y, 0))
def pigfarm():
    """Shadowmoon Village's pig farm (Outlandorcpigfarm01): a low sty, its red roof cut open at the top with a tusk at each side, and a muddy pen of bone stakes."""
    k = Pact('lm_pt_pigfarm', 806); m = k.mark(); k.box((3.7, 3.4, 0.3), (0, 0, 0), paint=GREYPLANK)
    for sx in (-1, 1):
        for sy in (-1, 1): k.tube([(sx * 1.6, sy * 1.45, 0), (sx * 1.55, sy * 1.4, 1.6)], 0.2, BEAM_L, n=6)
    k.box((3.0, 0.2, 1.3), (0, 1.35, 0.2), paint=GREYPLANK); [k.box((0.2, 2.7, 0.75), (s * 1.5, 0, 0.2), paint=GREYPLANK) for s in (-1, 1)]; k.tiled(4, 4.7 / R2, 1.35, 1.5 / R2, 2.75, 5, paints=BRIGHT_T); k.loft(4, [(1.7 / R2, 2.7), (1.7 / R2, 2.95)], BEAM); k.box((1.25, 1.25, 0.05), (0, 0, 2.93), paint=VOID)
    k.roundme(lambda i: k.tube([(0, -1.0, 2.55), (0, -1.75, 2.7), (0, -1.95, 3.5)], [0.22, 0.17, 0.01], TUSK, n=7), 4); k.box((2.4, 1.6, 0.14), (0, -0.4, 0.28), paint=STRAWT[1]); k.group(m, loc=(-1.6, 0.8, 0))
    k.cyl(2.3, 2.45, 0.06, (1.6, -0.9, 0), n=14, paint=MUD, jitter=0.05); k.box((1.3, 0.5, 0.35), (2.6, 0.2, 0), rot=(0, 0, 60), paint=BEAM_L); k.box((1.1, 0.34, 0.05), (2.6, 0.2, 0.33), rot=(0, 0, 60), paint=STRAWT[0])
    P_ = [(-1.2, -2.6), (0.2, -3.1), (1.7, -3.2), (3.1, -2.6), (3.9, -1.2), (3.9, 0.4), (3.0, 1.6), (1.4, 2.0), (0.6, 1.8)]
    for a, b in zip(P_, P_[1:]):
        k.tusk(a[0], a[1], 1.25, (0, 0), 0.15, 1)
        if a != P_[0]: [k.tube([(*a, z), (*b, z)], 0.07, BEAM_L, n=5) for z in (0.4, 0.8)]
    k.tusk(*P_[-1], 1.25, (0, 0), 0.15, 1); pig(k, 1.2, -1.3, 40); pig(k, 2.3, -1.9, -70, 0.85); pig(k, -1.7, -0.3, 10, 1.05); return k
def boggreat():
    """Stonard's great hall (Swamporcgreathall): a stout six-sided tower with a lookout's cap at its shoulder, a tusked hall running off it, all moss-green."""
    k = Pact('lm_pt_boggreat', 807); m = k.mark(); k.drum(1.75, 1.45, 0, 3.6, 7, n=10, paints=BOGSTONE.tones); k.cyl(1.6, 1.35, 3.6, (0, 0, 0), n=10, paint=BOGSTONE.joint); k.loft(6, [(1.6, 3.55), (1.85, 3.85)], BOGSTONE.trim); k.storey(6, 1.45, 1.6, 3.8, 5.0, BOGDAUB, brace=False, over=0.1, post=0.16); k.lamps(6, 1.55, 4.2, w=0.6, h=0.42); k.tiled(6, 2.45, 4.8, 0.1, 6.1, 5, paints=DARK_T); [k.horn(x, y, 4.75, 0.9, 0.3, 0.13) for x, y in ring(6, 2.4)]; k.group(m, loc=(-2.2, 1.3, 0))
    r = 2.6
    for i in range(14):
        a = math.radians(-90 + 360 * (i + 0.5) / 14)
        if i in (0, 13): continue
        k.rock(0.6, (0.9 + math.cos(a) * r, math.sin(a) * r, 0.1), scale=(1.05, 1.05, 0.85), paint=BOGROCK, rough=0.12, sub=2)
    m = k.mark(); k.storey(8, r * 0.96, r, 0.7, 2.4, BOGDAUB, brace=False, over=0.35, post=0.2); k.lamps(8, r * 0.98, 1.3, w=0.7, h=0.45, sides=(1, 2, 6, 7)); k.fur(8, r * 1.08, 2.45); k.tiled(8, r * 1.32, 2.25, r * 0.42, 3.5, 4, paints=DARK_T); k.storey(8, 0.85, 0.95, 3.4, 4.0, BOGDAUB, brace=False, over=0.1, post=0.1); k.tiled(8, 1.5, 3.9, 0.08, 4.8, 3, paints=DARK_T); k.group(m, loc=(0.9, 0, 0))
    for i in (1, 2, 3, 5, 6, 7): a = math.radians(-90 + 45 * i + (12 if i < 4 else -12)); c, s = math.cos(a), math.sin(a); k.tube([(0.9 + c * 3.7, s * 3.7, 0), (0.9 + c * 3.95, s * 3.95, 1.2), (0.9 + c * 3.4, s * 3.4, 2.7), (0.9 + c * 2.3, s * 2.3, 3.5)], [0.33, 0.31, 0.23, 0.02], TUSK, n=7) if not (c < -0.6 and s > 0) else None; k.cyl(0.38, 0.37, 0.2, (0.9 + c * 3.8, s * 3.8, 0.5), n=7, paint=BAND) if not (c < -0.6 and s > 0) else None
    m = k.mark(); k.prism([(-1.2, 0), (1.2, 0), (1.2, 1.7), (0, 2.7), (-1.2, 1.7)], -0.9, 0.7, BOGDAUB); k.pitched(1.25, 1.7, 1.2, -1.25, 0.9, Roof('#605244', '#50443a', '#3e342a'), rows=3, over=0.35); k.prism([(-0.7, 0), (0.7, 0), (0.7, 0.95), (0.38, 1.5), (-0.38, 1.5), (-0.7, 0.95)], -0.96, 0.2, VOID); k.group(m, loc=(0.9, -2.7, 0))
    for s in (-1, 1): k.tube([(0.9 + s * 1.7, -3.7, 0), (0.9 + s * 1.9, -3.8, 1.4), (0.9 + s * 1.45, -3.7, 2.8), (0.9 + s * 0.6, -3.65, 3.8)], [0.32, 0.3, 0.2, 0.02], TUSK, n=7); k.prism([(0.9 + s * 1.0 - 0.27, 2.0), (0.9 + s * 1.0 + 0.27, 2.0), (0.9 + s * 1.0 + 0.24, 0.85), (0.9 + s * 1.0, 0.65), (0.9 + s * 1.0 - 0.24, 0.85)], -3.72, -3.64, RED_B)
    k.torch(3.7, -3.6, 1.6); k.torch(-1.9, -3.4, 1.6); return k

# ---- the tauren ----
def sheet(k, v, paint, th=0.07): n = len(v); k.mesh(v + [(x, y, z - th) for x, y, z in v], [list(range(n)), [n + i for i in reversed(range(n))]] + [[(i + 1) % n, i, n + i, n + (i + 1) % n] for i in range(n)], paint)
def vault(k, rings, paint=WHITEHIDE, rib=True, foot=BROWNHIDE, bow=0.72):
    """Hides over a row of bent poles: (y, half width, height, foot height) each; ribs at every one and lacing between."""
    N = 8; P_ = []
    for y, w, h, z0 in rings: P_.append([(w * math.copysign(abs(math.cos(math.pi * (1 - j / N))) ** bow, -math.cos(math.pi * j / N)) if j != N / 2 else 0.0, y, z0 + (h - z0) * math.sin(math.pi * j / N) ** 0.85) for j in range(N + 1)])
    M = N + 1; v = [p for q in P_ for p in q]; f = [[a * M + j, a * M + j + 1, a * M + M + j + 1, a * M + M + j] for a in range(len(rings) - 1) for j in range(N)]; K = len(v)
    k.mesh(v + [(x * 0.95, y, z - 0.09) for x, y, z in v], f + [[q + K for q in reversed(g)] for g in f], paint)
    for q in P_ if rib else (): k.tube([(x * 1.03, y, z + 0.04) for x, y, z in q], 0.11, BARE, n=5); k.box((0.36, 0.3, 0.26), (0, q[0][1], q[N // 2][2] - 0.02), paint=BARE); [k.tube([(q[j][0], q[j][1], q[j][2] - 0.02), (q[j][0] * 1.22, q[j][1], q[j][2] - 0.25)], [0.14, 0.05], BARE, n=5) for j in (0, N)]
    for a, b in zip(P_, P_[1:]): k.tube([tuple((p + q) / 2 + (0.03 if i == 2 else 0) for i, (p, q) in enumerate(zip(c, d))) for c, d in zip(a, b)], 0.045, LASH, n=4); k.tube([(a[N // 2][0], a[N // 2][1], a[N // 2][2] + 0.18), ((a[N // 2][0] + b[N // 2][0]) / 2, (a[N // 2][1] + b[N // 2][1]) / 2, (a[N // 2][2] + b[N // 2][2]) / 2 + 0.1), (b[N // 2][0], b[N // 2][1], b[N // 2][2] + 0.18)], 0.05, ROPEP, n=4)
    for s in (-1, 1): k.mesh([(s * r[1] * 0.96, r[0], z) for r in rings for z in (0, r[3] + 0.08)] + [(s * r[1] * 0.9, r[0], z) for r in rings for z in (0, r[3] + 0.08)], [[2 * a, 2 * a + 1, 2 * a + 3, 2 * a + 2] for a in range(len(rings) - 1)] + [[2 * a + 2 + 2 * len(rings), 2 * a + 3 + 2 * len(rings), 2 * a + 1 + 2 * len(rings), 2 * a + 2 * len(rings)] for a in range(len(rings) - 1)], foot)
    return P_
def hood(k, y, w, h, z0, out, horns=True):
    """The end of a hide tent: its front pole, the dark way in under it and a flap stretched out before."""
    q = [(-w * 0.96, 0), (w * 0.96, 0), (w * 0.96, z0), (w * 0.78, z0 + (h - z0) * 0.62), (w * 0.42, z0 + (h - z0) * 0.9), (0, h - 0.05), (-w * 0.42, z0 + (h - z0) * 0.9), (-w * 0.78, z0 + (h - z0) * 0.62), (-w * 0.96, z0)]
    k.prism(q, y + 0.12, y + 0.24, BROWNHIDE); d = w * 0.62; k.prism([(-d, 0), (d, 0), (d * 0.9, h * 0.5), (d * 0.5, h * 0.68), (-d * 0.5, h * 0.68), (-d * 0.9, h * 0.5)], y + 0.02, y + 0.2, VOID)
    v = [(-w * 0.95, y, z0 + 0.12), (-w * 0.5, y, z0 + (h - z0) * 0.88), (0, y, h + 0.03), (w * 0.5, y, z0 + (h - z0) * 0.88), (w * 0.95, y, z0 + 0.12), (-w * 1.02, y - out * 0.75, z0 + 0.42), (-w * 0.45, y - out * 0.95, z0 + (h - z0) * 0.72), (0, y - out * 1.12, h * 0.9), (w * 0.45, y - out * 0.95, z0 + (h - z0) * 0.72), (w * 1.02, y - out * 0.75, z0 + 0.42)]; f = [[j, j + 1, j + 6, j + 5] for j in range(4)]; k.mesh(v + [(a, b, c - 0.07) for a, b, c in v], f + [[a + 10 for a in reversed(g)] for g in f], WHITEHIDE)
    k.tube([v[5], v[6], v[7], v[8], v[9]], 0.05, LASH, n=4)
    for s in (-1, 1): k.tube([(s * w * 1.05, y - out * 0.78, 0), (s * w * 1.02, y - out * 0.75, z0 + 0.5)], [0.15, 0.1], BARE, n=6)
    if horns: [k.tube([(s * w * 0.35, y - 0.05, h * 0.98), (s * w * 0.75, y - 0.1, h * 1.04), (s * w * 0.95, y - 0.12, h * 1.32)], [0.17, 0.14, 0.01], BARE, n=7) for s in (-1, 1)]
def huta():
    """Bloodhoof's traveller's tent (Taurenhuta): a low vault of hides sinking to the ground behind, a second broad hide pitched over its mouth."""
    k = Taur('lm_pt_huta', 810); vault(k, ((-1.4, 1.7, 2.35, 0.75), (0.0, 1.6, 2.2, 0.65), (1.4, 1.3, 1.75, 0.45), (2.5, 0.85, 1.1, 0.2), (3.1, 0.35, 0.45, 0.05))); hood(k, -1.45, 1.7, 2.35, 0.75, 0.6, False)
    v = []; Y = (-3.0, -1.2, 0.35)   # (the great hide over the front, up on its own poles)
    for y, w, z in zip(Y, (2.35, 2.25, 2.0), (2.75, 2.95, 2.55)): v += [(-w, y, z - 1.05), (-w * 0.5, y, z - 0.38), (0, y, z), (w * 0.5, y, z - 0.38), (w, y, z - 1.05)]
    f = [[a * 5 + j, a * 5 + j + 1, a * 5 + 6 + j, a * 5 + 5 + j] for a in (0, 1) for j in range(4)]; k.mesh(v + [(x, y, z - 0.08) for x, y, z in v], f + [[q + 15 for q in reversed(g)] for g in f], WHITEHIDE); [k.tube([tuple(c + (0.04 if i == 2 else 0) for i, c in enumerate(v[a * 5 + j])) for a in range(3)], r, p, n=5) for j, r, p in ((0, 0.1, BARE), (2, 0.13, BARE), (4, 0.1, BARE), (1, 0.045, LASH), (3, 0.045, LASH))]
    [k.carvedpost(s * 2.3, y, 1.85, 0.2, TEALP if y < -2 else REDP) for s in (-1, 1) for y in (-2.9, -0.9)]; k.tube([(0, -2.95, 2.75), (0, -3.35, 2.8)], [0.13, 0.02], BARE, n=5); k.cyl(0.7, 0.75, 0.05, (0, -2.4, 0), n=12, paint=BROWNHIDE); k.pots([(1.6, -2.1, 0.28), (1.3, -1.7, 0.2)]); return k
def hutc():
    """Its fellow (Taurenhutc): four hoops of hide falling away from a horned mouth."""
    k = Taur('lm_pt_hutc', 811); vault(k, ((-1.7, 2.0, 2.55, 0.85), (-0.35, 1.9, 2.45, 0.75), (1.0, 1.65, 2.05, 0.55), (2.2, 1.2, 1.45, 0.3), (3.0, 0.6, 0.7, 0.08))); hood(k, -1.75, 2.0, 2.55, 0.85, 1.1); [k.carvedpost(s * 2.15, -1.6, 1.15, 0.22, TEALP) for s in (-1, 1)]; k.pots([(2.3, -2.6, 0.26)]); k.box((0.9, 1.1, 0.05), (0, -2.6, 0), paint=REDP); return k
def chicken():
    """The tall hooded tent of Bloodhoof and the Crossroads (Taurenchickenhut): hides wrapped up a leaning mast, its peak bent forward like a beak."""
    k = Taur('lm_pt_chicken', 812); n = 6; prof = ((0, 0.5, 1.9, 1.75), (0, 0.65, 1.75, 1.6), (0, 0.65, 1.5, 1.35), (0, 0.4, 1.25, 1.1), (0, -0.25, 0.95, 0.85)); Z = (0, 1.1, 2.6, 4.0, 5.1); v = []
    for (x, y, a, b), z in zip(prof, Z):
        for i in range(n): t = math.radians(-120 + 60 * i); v.append((x + math.cos(t) * a, y + math.sin(t) * b, z))
    f = [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(4) for i in range(n)]; k.mesh(v, f, WHITEHIDE); k.mesh([(x * 1.02, 0.5 + (y - 0.5) * 1.02, z) for x, y, z in v[:12]], f[:n], BROWNHIDE)
    # (the beak: the last hides carried up and over)
    a = v[-6:]; tip = (0, -3.0, 4.5); top = [(-0.6, -0.1, 5.95), (0.6, -0.1, 5.95), (0, -1.5, 6.4)]; k.mesh(a + top + [tip], [[5, 4, 6], [4, 3, 7, 6], [3, 2, 7], [0, 5, 6, 8], [2, 1, 8, 7], [6, 7, 8], [0, 8, 9], [8, 1, 9], [1, 0, 9]], WHITEHIDE)
    for l in (1, 2, 3, 4): k.tube([(x * 1.03, 0.4 + (y - 0.4) * 1.03, z) for x, y, z in v[l * n:l * n + n] + [v[l * n]]], 0.075, BARE, n=5)
    for i in range(n): k.tube([(x * 1.02, 0.4 + (y - 0.4) * 1.02, z) for x, y, z in (v[l * n + i] for l in range(5))], 0.05, LASH, n=4)
    k.tube([(0, 2.9, 0), (0, 2.35, 1.4), (0, 1.95, 2.9), (0, 1.55, 4.2), (0, 0.8, 5.4), (0, -0.9, 6.45)], 0.055, ROPEP, n=4); [k.box((0.4, 0.34, 0.34), (0, y, z), paint=BARE) for y, z in ((2.2, 1.2), (1.9, 2.6), (1.5, 4.0), (0.75, 5.2), (-1.4, 6.35))]; k.box((0.3, 0.3, 0.3), (0, 2.9, 0), paint=BARE)
    k.prism([(-0.7, 0), (0.7, 0), (0.62, 1.35), (0.3, 1.8), (-0.3, 1.8), (-0.62, 1.35)], -1.18, -0.6, VOID); k.tube([(-0.78, -1.2, 0), (-0.68, -1.2, 1.4), (-0.3, -1.18, 1.95), (0.3, -1.18, 1.95), (0.68, -1.2, 1.4), (0.78, -1.2, 0)], 0.09, BARE, n=5); k.prism([(-0.36, 2.75), (0.36, 2.75), (0.36, 3.5), (-0.36, 3.5)], -0.98, -0.5, REDP); k.prism([(-0.2, 2.85), (0.2, 2.85), (0, 3.4)], -1.02, -0.5, TEALP); return k
def ttepee():
    """The plain tepee of every tauren camp (Taurentepee): laced hides drawn in at the waist and pegged out in points, poles through the smoke hole."""
    k = Taur('lm_pt_ttepee', 813); n = 6; k.loft(n, [(2.2, 0), (1.95, 1.35)], BROWNHIDE); k.cone([(2.75, 1.05), (1.4, 2.35), (0.95, 3.4), (0.62, 4.5)], n)
    for i, (x, y) in enumerate(ring(n, 1.0)): k.tube([(x * 1.45, y * 1.45, 2.3), (x * 2.8, y * 2.8, 1.02), (x * 3.05, y * 3.05, 1.2)], [0.09, 0.13, 0.03], BARE, n=6); k.tube([(x * 2.25, y * 2.25, 0), (x * 2.35, y * 2.35, 1.25)], 0.1, BARE, n=5)
    [k.tube([(x, y, 4.2), (-x * 0.2 + y * 0.2, -y * 0.2, 4.9), (-x * 1.1, -y * 1.1, k.r.uniform(5.5, 6.1))], [0.09, 0.08, 0.07], BEAM_L, n=5) for x, y in ring(5, 0.5)]; k.loft(n, [(0.66, 4.4), (0.7, 4.55)], LASH); k.loft(n, [(2.78, 0.98), (2.8, 1.08)], REDP)
    w = 0.72; m = k.mark(); k.prism([(-w, 0), (w, 0), (w * 0.86, 1.4), (-w * 0.86, 1.4)], -2.02, -1.4, VOID); k.group(m); sheet(k, [(-1.0, -2.75, 1.55), (1.0, -2.75, 1.55), (1.2, -2.0, 1.35), (-1.2, -2.0, 1.35)], BROWNHIDE); [k.tube([(s * 1.05, -2.75, 0), (s * 1.0, -2.75, 1.65)], 0.09, BARE, n=5) for s in (-1, 1)]; k.tusk(1.6, -2.7, 1.1, (0.2, 0), 0.13, 1); return k
def hutbig():
    """Camp Mojache's great tent (Taurenhutbig): a tall drawn cone in the middle and a humped wing of hides falling away on either hand."""
    k = Taur('lm_pt_hutbig', 814)
    for s in (-1, 1): m = k.mark(); vault(k, ((0, 1.9, 2.9, 0.9), (1.3, 1.75, 2.5, 0.75), (2.5, 1.4, 1.95, 0.5), (3.5, 0.85, 1.2, 0.2), (4.1, 0.35, 0.5, 0.05))); k.group(m, rot=(0, 0, s * -90)); k.group(m, loc=(s * 0.7, 0.25, 0))
    k.loft(8, [(2.35, 0), (2.25, 1.4)], BROWNHIDE); k.cone([(2.6, 1.25), (1.7, 2.5), (0.95, 3.7), (0.55, 5.2)], 8); [k.tube([(x, y, 4.9), (-x * 0.2 + y * 0.2, -y * 0.2, 5.6), (-x * 1.2, -y * 1.2, k.r.uniform(6.2, 6.9))], [0.1, 0.09, 0.07], BEAM_L, n=5) for x, y in ring(6, 0.45)]; k.loft(8, [(0.58, 5.1), (0.62, 5.25)], LASH)
    k.prism([(-0.8, 0), (0.8, 0), (0.7, 1.7), (-0.7, 1.7)], -2.4, -1.5, VOID); sheet(k, [(-1.15, -3.0, 1.85), (1.15, -3.0, 1.85), (1.3, -2.1, 1.7), (-1.3, -2.1, 1.7)], BROWNHIDE); [k.carvedpost(s * 1.15, -3.0, 1.75, 0.22, TEALP) for s in (-1, 1)]; [k.tube([(s * 1.0, -2.6, 2.1), (s * 1.75, -2.7, 2.3), (s * 2.0, -2.75, 3.1)], [0.22, 0.17, 0.01], BARE, n=7) for s in (-1, 1)]; k.skull(0, -3.0, 1.95, 0.3); return k
def druidtent():
    """The great tent of the elders at Bloodhoof and Sun Rock (Taurendruidtent): one wide hide slung from tall poles on guy ropes, open at the crown."""
    k = Taur('lm_pt_druidtent', 815); n = 8; r = 3.05; k.loft(n, [(r * 0.78, 0), (r * 0.76, 1.7)], BROWNHIDE); k.cone([(r * 1.05, 1.65), (r * 0.74, 2.4), (r * 0.44, 3.1), (r * 0.27, 3.75)], n); k.loft(n, [(r * 0.25, 3.7), (r * 0.25, 3.74)], VOID); k.loft(n, [(r * 1.06, 1.57), (r * 1.07, 1.68)], REDP)
    for i, (x, y) in enumerate(ring(n, 1.0)):
        k.tube([(x * r * 0.98, y * r * 0.98, 0), (x * r * 1.04, y * r * 1.04, 1.75), (x * r * 1.14, y * r * 1.14, 3.1)], [0.2, 0.17, 0.12], LOGT, n=7); k.cyl(0.24, 0.23, 0.14, (x * r * 1.03, y * r * 1.03, 1.35), n=7, paint=TEALP if i % 2 else REDP); k.tube([(x * r * 1.12, y * r * 1.12, 2.8), (x * r * 1.3, y * r * 1.3, 0.1)], 0.035, ROPEP, n=4); k.cyl(0.13, 0.05, 0.3, (x * r * 1.3, y * r * 1.3, 0), n=5, paint=BARE); k.tube([(x * r * 0.3, y * r * 0.3, 3.35), (x * r * 0.24, y * r * 0.24, 4.25)], [0.14, 0.1], LOGT, n=6)
    for i in range(1, n): m = k.mark(); k.box((0.42, 0.06, 0.42), (0, -r * 0.735, 0.65), rot=(0, 45, 0), paint=TEALP if i % 2 else REDP); k.box((0.2, 0.08, 0.2), (0, -r * 0.74, 0.76), rot=(0, 45, 0), paint=WHITEP); k.group(m, rot=(0, 0, 45 * i))
    k.prism([(-0.95, 0), (0.95, 0), (0.85, 1.6), (-0.85, 1.6)], -r * 0.8, -r * 0.5, VOID); [k.carvedpost(s * 1.25, -r * 0.84, 1.75, 0.24, TEALP) for s in (-1, 1)]; k.box((2.8, 0.28, 0.24), (0, -r * 0.84, 1.75), paint=LOGT); k.skull(0, -r * 0.93, 1.8, 0.3); return k

# ---- the trolls ----
def trolmall():
    """Shadowprey's and Revantusk's lookout (Trollshoppingmall01): a round deck high on bowed legs under a pointed thatch, a plank way winding up to
    it, and a little thatched stall on the landing half way."""
    k = Trol('lm_pt_trolmall', 820); H = 3.6; X, Y = 1.2, 0.9
    for a in (0.75, 2.35, 3.95, 5.5): c, s = math.cos(a), math.sin(a); k.bound([(X + c * 1.75, Y + s * 1.75, 0), (X + c * 1.4, Y + s * 1.4, 1.6), (X + c * 1.55, Y + s * 1.55, 3.0), (X + c * 2.4, Y + s * 2.4, 4.4)], 0.18)
    k.cyl(1.95, 2.0, 0.18, (X, Y, H), n=12, paint=DECKB); [k.tube([(X + x, Y + y, H), (X + x, Y + y, H + 1.75)], 0.09, BOUND, n=5) for x, y in ring(6, 1.6)]; q = ring(12, 1.85); [k.tube([(X + a[0], Y + a[1], H + 0.7), (X + b[0], Y + b[1], H + 0.7)], 0.06, BOUND, n=4) for i, (a, b) in enumerate(zip(q, q[1:] + q[:1])) if i not in (8, 9)]; [k.box((0.36, 0.08, 0.6), (X + math.cos(t) * 1.92, Y + math.sin(t) * 1.92, H + 0.1), rot=(0, 0, math.degrees(t) + 90), paint=DECKB if i % 2 else BARE) for i, t in enumerate(j / 24 * math.tau for j in range(24)) if not 3.9 < t < 5.2]
    k.thatch(12, 2.65, H + 1.5, 1.45, H + 2.2, 3, at=(X, Y)); k.thatch(12, 1.55, H + 2.1, 0.08, H + 3.9, 5, at=(X, Y)); [k.tube([(X + c * 2.3, Y + s * 2.3, H + 1.75), (X + c * 2.85, Y + s * 2.85, H + 1.95)], [0.08, 0.05], BOUND, n=5) for c, s in ((math.cos(t), math.sin(t)) for t in (0.3, 1.6, 2.9, 4.2, 5.5))]; k.cyl(0.42, 0.42, 0.5, (X, Y + 0.2, H + 0.75), rot=(90, 0, 0), n=10, paint=REDP); k.cyl(0.44, 0.44, 0.06, (X, Y - 0.32, H + 0.75), rot=(90, 0, 0), n=10, paint=WHITEHIDE)
    # (the way up: from the front left, round behind, and in at the deck's front)
    way = [Vector(p) for p in spline([(-0.4, -3.7, 0.08), (-1.6, -2.9, 0.7), (-2.7, -1.6, 1.3), (-2.9, 0.1, 1.9), (-2.2, 1.7, 2.5), (-0.9, 2.5, 3.15), (0.1, 2.3, 3.62)], 4)]
    for a, b in zip(way, way[1:]):
        d = b - a; L = d.length; k.box((1.05, L * 0.94, 0.12), tuple((a + b) / 2), rot=(math.degrees(math.asin(d.z / L)), 0, math.degrees(math.atan2(d.y, d.x)) - 90), paint=DECKB if k.r.random() < 0.6 else BARE, jitter=0.02)
    for i in range(2, len(way), 4):
        p = way[i]; d = (way[min(i + 1, len(way) - 1)] - way[i - 1]).normalized(); s = Vector((-d.y, d.x, 0)); [k.bound([(p.x + q * s.x * 0.62, p.y + q * s.y * 0.62, 0), (p.x + q * s.x * 0.6, p.y + q * s.y * 0.6, p.z + 0.75)], 0.09, 0.7) for q in (-1, 1)]
    for q in (-1, 1): pts = []; [pts.append((p.x + q * (-(e.y)) * 0.6, p.y + q * e.x * 0.6, p.z + 0.7)) for p, e in ((way[i], (way[min(i + 1, len(way) - 1)] - way[max(i - 1, 0)]).normalized()) for i in range(1, len(way), 2))]; k.tube(pts, 0.05, ROPEP, n=4)
    m = k.mark(); k.cyl(1.0, 1.0, 0.16, (0, 0, 0.2), n=10, paint=DECKB); [k.bound([(x, y, 0), (x, y, 1.5)], 0.08, 0.5) for x, y in ring(5, 0.8)]; k.thatch(10, 1.35, 1.35, 0.06, 2.6, 4); k.box((1.0, 0.4, 0.55), (0, -0.7, 0.3), paint=BARE); k.pots([(0.25, -0.7, 0.18)]); k.group(m, loc=(1.3, -2.3, 0)); [k.tusk(-0.4 + s * 0.85, -3.8, 1.6, (s * 0.3, -0.2), 0.15, 1) for s in (-1, 1)]; return k
STEM = P('#9a8cb0', '#b8acc8', 0.75, 0.3, var='#7e7096'); CAP = P('#1a2148', '#293260', 0.7, 0.4, var='#151a3a'); RIBB = P('#222b58', '#343f72', 0.8, 0.25); GILL = P('#b8623c', '#d88858', 0.8, 0.3, var='#984c30'); SPOT = Paint('#ff9c58', dark=1.0, glow=('#e86a28', 0.4))
def zanghold():
    """Zabra'jin's perch (Zangar_Hordebase): a giant mushroom with a railed deck lashed round its stem, tusks and a bound ring of poles, rope ways off it."""
    k = Trol('lm_pt_zanghold', 821); Z = 3.0
    k.lathe([(1.6, 0), (1.05, 0.7), (0.82, 2.2), (0.8, 4.6), (1.0, 5.6), (1.5, 6.2)], (0, 0, 0), 14, STEM); k.ring(0.95, 4.9, 0.14, n=14, paint=STEM)
    k.lathe([(1.2, 6.25), (2.6, 6.0), (3.75, 5.75)], (0, 0, 0), 20, GILL, wob=lambda i, r, z: (r, z + (0.1 if i % 2 else -0.06))); k.lathe([(3.75, 5.72), (3.95, 5.95), (3.5, 6.6), (2.3, 7.25), (0.9, 7.55), (0.05, 7.6)], (0, 0, 0), 20, CAP); [k.tube([(math.cos(a) * r, math.sin(a) * r, z) for r, z in ((0.5, 7.56), (2.3, 7.24), (3.5, 6.6), (3.92, 6.0))], [0.05, 0.1, 0.12, 0.06], RIBB, n=4) for a in (i / 14 * math.tau for i in range(14))]
    [k.ball(q, (math.cos(a) * r, math.sin(a) * r, z), scale=(1, 1, 0.35), paint=SPOT, sub=2) for a, r, z, q in ((-0.5, 2.7, 5.92, 0.42), (-1.1, 3.2, 5.82, 0.36), (-1.9, 2.9, 5.88, 0.48), (-2.7, 3.1, 5.84, 0.4), (1.0, 2.9, 5.88, 0.45), (2.2, 2.8, 5.9, 0.4))]
    k.cyl(2.1, 2.15, 0.18, (0, 0, Z), n=12, paint=DECKB); q = ring(12, 2.05)
    for i, (x, y) in enumerate(q): k.tube([(x * 0.42, y * 0.42, Z - 1.5), (x * 0.96, y * 0.96, Z)], 0.11, BOUND, n=5) if i % 2 else None; k.tube([(x, y, Z), (x * 1.04, y * 1.04, Z + 0.95)], 0.08, BOUND, n=5)
    [k.tube([(*a, Z + z), (*b, Z + z)], 0.055, ROPEP, n=4) for z in (0.5, 0.9) for i, (a, b) in enumerate(zip(q, q[1:] + q[:1])) if i not in (8, 9)]
    for s in (-1, 1): k.bound([(s * 1.9, -1.0, Z), (s * 2.5, -1.1, Z + 1.0), (s * 1.9, -1.0, Z + 2.0), (s * 0.4, -0.95, Z + 2.5)], 0.12, 0.6); k.tusk(s * 1.6, -2.4, 1.9, (s * 0.35, -0.2), 0.2, 2)
    m = k.mark(); k.box((1.3, 0.9, 1.35), (0, 0, 0), paint=DECKB); k.thatch(8, 1.25, 1.2, 0.06, 2.3, 4); k.box((0.6, 0.1, 0.95), (0, -0.46, 0.1), paint=VOID); k.group(m, rot=(0, 0, -50)); k.group(m, loc=(-2.6, -1.4, 0))
    [k.box((0.62, 0.08, 0.08), (0.75, -2.75 + 0.6 * t / 9, Z * t / 9), paint=BOUND) for t in range(1, 10)]; [k.tube([(x, -2.8, 0), (x, -2.12, Z + 0.2)], 0.07, BOUND, n=5) for x in (0.42, 1.08)]
    [(k.lathe([(0.2, 0), (0.13, h * 0.8)], (x, y, 0), 8, STEM), k.lathe([(0.55, h * 0.75), (0.5, h * 0.95), (0.05, h * 1.15)], (x, y, 0), 10, CAP)) for x, y, h in ((2.3, 0.7, 1.0), (2.8, -0.2, 0.65), (-1.9, 1.7, 0.85))]; k.pots([(1.9, -1.9, 0.26)]); return k

# ---- the north's iron holds ----
def ironbarr():
    """Agmar's Hammer's and Conquest Hold's barracks (Nd_Winterorc_Barracks): a square court of black studded wall, flat-capped piers at its corners, and
    a great round tower standing up out of it under a red dome in a ring of steel fangs."""
    k = Iron('lm_pt_ironbarr', 830); W, D, H = 7.0, 6.0, 2.4
    for a, b in (((-W / 2, -D / 2), (W / 2, -D / 2)), ((W / 2, -D / 2), (W / 2, D / 2)), ((W / 2, D / 2), (-W / 2, D / 2)), ((-W / 2, D / 2), (-W / 2, -D / 2))): k.wall(a, b, 0, H, 3, 7, 0.6, True, HOLD.tones)
    k.box((W - 0.3, D - 0.3, H - 0.5), (0, 0, 0), paint=HOLD.joint); k.box((W - 0.4, D - 0.4, 0.1), (0, 0, H - 0.52), paint=HOLD.tones[2]); [k.box((W + 0.5, 0.75, 0.24), (0, s * D / 2, H), paint=HTRIM) for s in (-1, 1)]; [k.box((0.75, D + 0.5, 0.24), (s * W / 2, 0, H), paint=HTRIM) for s in (-1, 1)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * W / 2, sy * D / 2; k.box((1.35, 1.35, H + 0.85), (x, y, 0), paint=HTRIM, taper=0.84); k.box((1.5, 1.5, 0.3), (x, y, H + 0.8), paint=HOLD.trim); k.cyl(0.62, 0.62, 0.14, (x, y, H + 1.08), n=8, paint=BLACKC); k.cyl(0.42, 0.36, 0.1, (x, y, H + 1.18), n=7, paint=COAL); k.cyl(0.3, 0.02, 0.6, (x, y, H + 1.22), n=6, paint=FLAME_)
            [k.cyl(0.2, 0, 0.24, (x + sx * 0.6, y, z), rot=(0, 90 * sx, 0), n=4, paint=HSTEEL) for z in (0.7, 1.4, 2.1)]; [k.cyl(0.2, 0, 0.24, (x, y + sy * 0.6, z), rot=(-90 * sy, 0, 0), n=4, paint=HSTEEL) for z in (0.7, 1.4, 2.1)]
    k.drum(2.05, 1.8, H - 0.5, 2.6, 4, n=12, paints=HOLD.tones, at=(0, 0.3)); k.cyl(1.9, 1.7, 2.7, (0, 0.3, H - 0.5), n=12, paint=HOLD.joint); [k.box((0.34, 0.34, 3.0), (x, y + 0.3, H - 0.5), rot=(0, 0, 45 * i), paint=HTRIM) for i, (x, y) in enumerate(ring(8, 1.95))]
    Z = H + 2.1; k.loft(12, [(2.0, Z), (2.2, Z + 0.25)], HTRIM, at=(0, 0.3)); k.cyl(1.75, 1.75, 0.7, (0, 0.3, Z + 0.2), n=12, paint=BLACKC); k.cyl(1.78, 1.78, 0.36, (0, 0.3, Z + 0.34), n=12, paint=EMBER); [k.box((0.14, 0.14, 0.7), (x, y + 0.3, Z + 0.22), paint=HTRIM) for x, y in ring(16, 1.82)]
    k.loft(10, [(2.45, Z + 0.82), (2.55, Z + 1.05)], HTRIM, at=(0, 0.3)); k.tiled(10, 2.4, Z + 1.0, 1.55, Z + 1.65, 2, paints=IRON_T, ridge=False, at=(0, 0.3)); k.tiled(10, 1.6, Z + 1.6, 0.08, Z + 2.1, 3, paints=IRON_T, ridge=False, at=(0, 0.3)); m = k.mark()
    for i, (x, y) in enumerate(ring(10, 2.4)): k.blade_(x, y, Z + 0.95, 2.3 if i % 2 == 0 else 1.1, 0.45, 0.2 if i % 2 == 0 else 0.14)
    k.group(m, loc=(0, 0.3, 0))
    F = -D / 2 - 0.75; k.box((3.0, 1.5, H + 0.75), (0, -D / 2 - 0.1, 0), paint=HOLD.tones[0], taper=0.95); [k.box((0.5, 0.55, H + 1.2), (s * 1.5, F - 0.1, 0), paint=HTRIM, taper=0.85) for s in (-1, 1)]; [k.blade_(s * 1.45, F - 0.1, H + 1.1, 1.2, 0.2, 0.15, a=0 if s > 0 else math.pi) for s in (-1, 1)]; o = [(-0.85, 0), (0.85, 0), (0.85, 1.6), (0, 2.6), (-0.85, 1.6)]
    k.prism([(a * 1.26, b * 1.1) for a, b in o], F - 0.16, F + 0.3, HTRIM); k.prism(o, F - 0.22, F + 0.3, EMBER); k.prism([(a * 0.82, b * 0.9) for a, b in o], F - 0.26, F + 0.3, VOID); k.box((2.4, 0.5, 0.16), (0, F - 0.45, 0), paint=HTRIM)
    for s in (-1, 1): k.prism([(s * 2.45 - 0.5, H - 0.15), (s * 2.45 + 0.5, H - 0.15), (s * 2.45 + 0.45, 0.75), (s * 2.45, 0.35), (s * 2.45 - 0.45, 0.75)], -D / 2 - 0.44, -D / 2 - 0.36, ORB_); k.emblem(s * 2.45, -D / 2 - 0.47, 1.4, 0.55); k.tube([(s * 1.5, F - 0.1, 2.9), (s * 2.3, F + 0.1, 2.3), (s * 3.3, F + 0.35, 2.9)], 0.05, IRON, n=4)
    return k
FLAME_ = Paint('#ffb040', dark=1.0, glow=('#ff7a18', 0.9)); ORB_ = P('#a04a1e', '#b85c2a', 0.75, 0.3, var='#863a16')
def ironhovel():
    """Borgorok's and Warsong Hold's house (Nd_Winterorc_Hovel): square, black and squat, a wide skirt of red scales and a dome over it, steel tusks curving
    up from every corner."""
    k = Iron('lm_pt_ironhovel', 831); w = 4.3; k.batter(w * 1.04, w * 0.94, 0, 1.3, 2, 5, HOLD); [k.box((0.42, 0.42, 1.5), (sx * w * 0.49, sy * w * 0.49, 0), paint=HTRIM) for sx in (-1, 1) for sy in (-1, 1)]; k.roundme(lambda i: [k.box((0.75, 0.16, 0.3), (x, -w * 0.485, 0.75), paint=EMBER) for x in (-1.25, 1.25)], 4)
    k.loft(4, [(w * 1.22 / R2, 1.3), (w * 1.26 / R2, 1.55)], HTRIM); k.tiled(4, w * 1.18 / R2, 1.5, w * 0.8 / R2, 2.15, 2, paints=IRON_T, ridge=False); k.box((w * 0.74, w * 0.74, 0.6), (0, 0, 2.05), paint=BLACKC); k.box((w * 0.76, w * 0.5, 0.3), (0, 0, 2.2), paint=EMBER); k.box((w * 0.5, w * 0.76, 0.3), (0, 0, 2.2), paint=EMBER); k.roundme(lambda i: [k.box((0.14, 0.2, 0.55), (x * w, -w * 0.385, 2.08), paint=HTRIM) for x in (-0.3, -0.1, 0.1, 0.3)], 4)
    k.loft(4, [(w * 0.92 / R2, 2.6), (w * 0.96 / R2, 2.85)], HTRIM); k.tiled(4, w * 0.92 / R2, 2.8, w * 0.52 / R2, 3.5, 2, paints=IRON_T, ridge=False); k.tiled(4, w * 0.54 / R2, 3.45, 0.08, 3.85, 2, paints=IRON_T, ridge=False)
    for sx in (-1, 1):
        for sy in (-1, 1): k.blade_(sx * w * 0.62, sy * w * 0.62, 1.35, 1.7, 0.75, 0.24); k.blade_(sx * w * 0.44, sy * w * 0.44, 2.7, 2.1, 0.4, 0.23)
    k.roundme(lambda i: (k.blade_(0, -w * 0.45, 2.8, 1.0, 0.3, 0.16, a=-math.pi / 2), [k.blade_(x, -w * 0.32, 3.25, 0.7, 0.12, 0.12, a=-math.pi / 2) for x in (-0.6, 0.6)]), 4)
    k.box((1.9, 0.7, 1.75), (0, -w * 0.52, 0), paint=HTRIM, taper=0.92); k.prism([(-0.56, 0), (0.56, 0), (0.56, 1.0), (0, 1.55), (-0.56, 1.0)], -w * 0.52 - 0.4, -w * 0.4, VOID); [k.blade_(s * 0.95, -w * 0.52 - 0.25, 1.5, 0.95, 0.25, 0.14, a=0 if s > 0 else math.pi) for s in (-1, 1)]; [k.torch(s * 1.6, -w * 0.52 - 0.9, 1.5) for s in (-1, 1)]; return k

# ---- the Mag'har ----
def dome(k, x, y, r, h, windows=(), flaps=0, z=0):
    k.lathe([(r * 1.05, 0), (r * 1.04, 0.35), (r, 0.42), (r, h * 0.42), (r * 0.86, h * 0.7), (r * 0.62, h * 0.9), (r * 0.4, h)], (x, y, z), 18, TAN); k.lathe([(r * 0.42, h * 0.96), (r * 0.48, h * 1.03), (r * 0.44, h * 1.1), (r * 0.28, h * 1.11)], (x, y, z), 12, TAND); k.ring(r * 1.02, z + h * 0.36, 0.11, n=18, paint=TAND) if x == y == 0 else None
    m = k.mark(); k.ring(r * 0.25, h * 1.105, 0.05, n=10, paint=VOID)
    for a in windows: m2 = k.mark(); k.ball(r * 0.19, (0, -r * 0.94, h * 0.58), scale=(1, 0.45, 1), paint=VOID, sub=2); k.tube([(math.cos(t) * r * 0.2, -r * 1.0, h * 0.58 + math.sin(t) * r * 0.2) for t in (j / 10 * math.tau for j in range(11))], 0.065, TAND, n=4, cap=False); k.group(m2, rot=(0, 0, a))
    if flaps: k.redawn(r * 0.98, r * 1.55, h * 0.4, h * 0.3, flaps, 0.4, 45)
    k.group(m, loc=(x, y, z))
def claydoor(k, r, x=0, y=0, w=0.72, a=0): m = k.mark(); arc = [(-w, 0), (-w, w * 1.25), (-w * 0.62, w * 2.0), (0, w * 2.25), (w * 0.62, w * 2.0), (w, w * 1.25), (w, 0)]; k.prism([(p * 1.3, q * 1.13) for p, q in arc], -r - 0.45, -r + 0.6, TAN); k.prism(arc, -r - 0.51, -r + 0.3, VOID); k.tube([(p * 1.15, -r - 0.5, q * 1.06) for p, q in arc], 0.11, BEAM_L, n=5); k.group(m, rot=(0, 0, a)); k.group(m, loc=(x, y, 0))
def claymill():
    """Garadar's lumber mill (Ancorclumbermill): two clay domes joined, a tall clay chimney between them, a saw bench and stacked trunks before."""
    k = Clay('lm_pt_claymill', 840); m = k.mark(); dome(k, 0, 0, 1.75, 2.9, (-40, 50, 180)); k.swirl(1.75, 0.95, 0.4); k.group(m, loc=(-2.0, 0.4, 0)); m = k.mark(); dome(k, 0, 0, 1.55, 2.6, (40, 150)); claydoor(k, 1.5, w=0.6, a=15); k.group(m, loc=(1.8, 0.1, 0)); k.box((2.0, 1.4, 1.7), (0, 0.4, 0), paint=TAN); k.lathe([(0.75, 0), (0.62, 1.8), (0.42, 3.9), (0.5, 4.6), (0.46, 4.75), (0.3, 4.75)], (0, 1.3, 0), 10, TAND); k.lathe([(0.6, 2.2), (0.58, 2.5)], (0, 1.3, 0), 10, SWIRL)
    [k.tube([(x, y, z), (x + 0.1, y - 2.1, z)], 0.24, BEAM_L, n=8) for x, y, z in ((3.3, -1.7, 0.24), (3.8, -1.75, 0.24), (3.55, -1.7, 0.64))]; k.box((2.2, 0.9, 0.12), (-1.6, -2.7, 0.75), paint=GREYPLANK); [k.box((0.14, 0.14, 0.75), (-1.6 + a * 0.95, -2.7 + b * 0.35, 0), paint=BEAM_L) for a in (-1, 1) for b in (-1, 1)]; k.cyl(0.55, 0.55, 0.05, (-1.4, -2.68, 0.95), rot=(90, 0, 0), n=16, paint=HSTEEL); k.cyl(0.14, 0.14, 0.1, (-1.4, -2.66, 0.95), rot=(90, 0, 0), n=8, paint=IRON); k.tube([(-2.7, -2.4, 1.0), (-0.4, -2.4, 1.0)], 0.17, BEAM_L, n=7); k.awn(2.7, 1.7, 2.3, RED_B, 0.4, 0.25, at=(-1.6, -2.6)); return k
def clayfarm():
    """Their farm (Ancorcfarm): a tall silo of a dome with a little one budded from its foot, a red awning out over the baskets, vines and gourds in rows."""
    k = Clay('lm_pt_clayfarm', 841); m = k.mark(); dome(k, 0, 0, 1.95, 4.0, (-30, 35, 140, 220)); claydoor(k, 1.9, w=0.66); k.redawn(1.9, 3.0, 2.0, 1.75, 3, 0.42, 60); m2 = k.mark(); k.swirl(1.95, 1.0, 0.45); k.group(m2, rot=(0, 0, 62)); k.group(m, loc=(0.8, 0.9, 0)); m = k.mark(); dome(k, 0, 0, 1.05, 1.75, (60,)); claydoor(k, 1.0, w=0.42); k.group(m, loc=(-2.1, -0.5, 0))
    LEAF = P('#5a7a34', '#7a9c48', 0.75, 0.3); GOURD = P('#c07a2c', '#dc9a44', 0.8, 0.25)
    for j, x in enumerate((-3.3, -2.5, 2.9, 3.6)): y0 = -3.2 if x < 0 else -2.6; k.box((0.55, 2.0, 0.14), (x, y0 + 0.6 if x < 0 else y0 + 0.9, 0), paint=MUD, jitter=0.03); [(k.ball(0.24, (x + 0.05, y0 + 0.62 * i, 0.22), scale=(1, 1, 0.7), paint=LEAF, sub=1), k.ball(0.17, (x - 0.14, y0 + 0.62 * i - 0.12, 0.24), paint=GOURD, sub=2)) for i in range(3)]
    k.tube([(-0.9, -2.0, 0), (-0.9, -2.0, 1.1)], 0.07, BEAM_L, n=5); [k.cyl(0.3, 0.24, 0.34, (x, y, 0), n=9, paint=STRAWT[0]) for x, y in ((-0.7, -1.7), (2.6, -1.0))]; [k.ball(0.12, (x + a, y + b, 0.36), paint=GOURD, sub=1) for x, y in ((-0.7, -1.7), (2.6, -1.0)) for a, b in ((0.1, 0), (-0.1, 0.08), (0, -0.12))]; return k
def claysmall():
    """The small hut (Ancorchutsmall): a single smooth pot of clay, beam ends through its waist, no cloths."""
    k = Clay('lm_pt_claysmall', 842); r = 1.85; dome(k, 0, 0, r, 2.75, (55, 200, 300)); claydoor(k, r - 0.05, w=0.62); [k.tube([(math.cos(a) * r * 0.9, math.sin(a) * r * 0.9, 1.15), (math.cos(a) * r * 1.25, math.sin(a) * r * 1.25, 1.15)], 0.13, BEAM_L, n=6) for a in (i / 6 * math.tau for i in range(6)) if math.sin(a) > -0.9]; m = k.mark(); k.swirl(r, 0.72, 0.34); k.group(m, rot=(0, 0, 118)); m = k.mark(); k.swirl(r, 0.72, 0.34); k.group(m, rot=(0, 0, -62)); k.pots([(1.5, -1.9, 0.27), (1.95, -1.6, 0.2)]); return k

# ---- the Forsaken of Vengeance Landing ----
def gothhouse():
    """Their house (Nd_Forsaken_House): tall and narrow on a jutting timber floor, a roof as steep as a blade with crooked iron finials, a lean-to porch."""
    k = Dead('lm_pt_gothhouse', 850); k.st = GOTHST; W, D = 3.8, 3.4; k.house(W, D, 0, 1.7, 3, nw=6, nd=5, corners=False); k.box((W - 0.05, D - 0.05, 1.7), (0, 0, 0), paint=GOTHST.joint); [k.box((0.4, 0.4, 1.8), (sx * W / 2, sy * D / 2, 0), paint=GWOOD) for sx in (-1, 1) for sy in (-1, 1)]; k.box((W + 0.9, D + 0.8, 0.24), (0, 0, 1.7), paint=GWOOD); [k.beam((x, -D / 2 - 0.02, 1.1), (x, -D / 2 - 0.42, 1.7), 0.1, GWOOD) for x in (-1.8, -0.6, 0.6, 1.8)]
    k.box((W + 0.4, D + 0.3, 1.35), (0, 0, 1.9), paint=PURP_); F = -D / 2 - 0.17; [k.box((0.2, 0.14, 1.4), (x, F, 1.9), paint=GWOOD) for x in (-2.0, -1.0, 0, 1.0, 2.0)]; [k.gwin(s * 0.5, F + 0.02, 2.15, 0.42, 0.75) for s in (-1, 1)]; [k.box((1.25, 0.12, 0.13), (s * 1.5, F, 2.5), rot=(0, s * 42, 0), paint=GWOOD) for s in (-1, 1)]
    m = k.mark(); k.pitched(D / 2 + 0.15, 3.2, 3.0, -W / 2 - 0.45, W / 2 + 0.45, GOTH_R, rows=7, ends=PURP_, over=0.45, lift=0.35, sag=0.18); k.group(m, rot=(0, 0, 90)); [k.finial(s * 2.2, 0, 6.2, 1.5) for s in (-1, 1)]; k.tube([(-2.2, 0, 6.32), (-1.1, 0, 6.42), (0, 0, 6.12), (1.1, 0, 6.42), (2.2, 0, 6.32)], 0.1, GWOOD, n=5)
    m = k.mark(); k.box((1.15, 1.4, 1.2), (0, 0.4, 0), paint=GWOOD); k.gwin(0, -0.33, 0.25, 0.4, 0.75); k.pitched(0.62, 1.2, 1.05, -0.6, 1.3, GOTH_R, rows=3, ends=GWOOD, over=0.25, lift=0.2); k.finial(0, -0.75, 2.3, 0.7); k.group(m, loc=(0, -1.45, 3.25))
    k.prism([(-0.7, 0), (0.7, 0), (0.7, 1.15), (0, 1.62), (-0.7, 1.15)], -D / 2 - 0.4, -D / 2, GWOOD); k.prism([(-0.48, 0), (0.48, 0), (0.48, 1.05), (0, 1.42), (-0.48, 1.05)], -D / 2 - 0.46, -D / 2, VOID); k.lamp(1.15, -D / 2 - 0.55, 0.95, LANT, 1.2); k.lamp(-1.15, -D / 2 - 0.55, 0.95, LANT, 1.2); k.box((1.5, 0.4, 0.14), (0, -D / 2 - 0.65, 0), paint=GOTHST.trim); return k
PURP_ = P('#4a4256', '#5e566c', 0.75, 0.3, var='#3c3446')
def globe(k, x, y, z, h, r):
    """One of the apothecaries' glass globes, on a coiled brass neck."""
    k.cyl(0.13, 0.1, h, (x, y, z), n=7, paint=BRONZE); [k.cyl(0.24 - 0.02 * i, 0.24 - 0.02 * i, 0.08, (x, y, z + h * (0.3 + 0.17 * i)), n=9, paint=BRONZE) for i in range(4)]; k.ball(r, (x, y, z + h + r * 0.85), paint=GLASSV, sub=2); k.cyl(r * 0.5, r * 0.3, 0.1, (x, y, z + h - 0.02), n=8, paint=BRONZE)
def gothapoth():
    """The Royal Apothecary Society's (Nd_Forsaken_Apothecary): a round hall of slate under a great leaded dome with a pinnacle, glass globes on coiled necks
    round its shoulder, a tall gabled door and vats of green by it."""
    k = Dead('lm_pt_gothapoth', 851); k.st = GOTHST; r = 2.7; h = 2.9; k.drum(r, r * 0.98, 0, h, 5, n=14); k.cyl(r * 0.95, r * 0.94, h, (0, 0, 0), n=14, paint=GOTHST.joint)
    for i, (x, y) in enumerate(ring(8, r * 1.06)): k.box((0.42, 0.42, h + 0.1), (x, y, 0), rot=(0, 0, 22.5 + 45 * i), paint=GWOOD); k.box((0.55, 0.55, 0.35), (x, y, 0), rot=(0, 0, 22.5 + 45 * i), paint=GOTHST.foot); k.finial(x * 1.05, y * 1.05, h + 0.1, 0.8)
    for i in range(1, 8): m = k.mark(); k.gwin(0, -r * 0.965, 0.75, 0.4, 1.45); k.group(m, rot=(0, 0, 45 * i))
    k.cyl(r * 1.14, r * 1.14, 0.24, (0, 0, h), n=16, paint=GWOOD); k.lathe([(r * 1.05, h + 0.22), (r * 0.98, h + 0.8), (r * 0.78, h + 1.45), (r * 0.46, h + 1.95), (0.55, h + 2.1)], (0, 0, 0), 16, P('#46504a', '#5c6a62', 0.75, 0.35, var='#36403a')); [k.tube([(math.cos(a) * q, math.sin(a) * q, z) for q, z in ((r * 1.06, h + 0.24), (r * 1.0, h + 0.82), (r * 0.8, h + 1.49), (r * 0.47, h + 2.0))], 0.07, GWOOD, n=5) for a in (i / 8 * math.tau for i in range(8))]
    k.cyl(0.62, 0.62, 0.55, (0, 0, h + 2.0), n=8, paint=VIOW); [k.cyl(0.07, 0.07, 0.55, (x, y, h + 2.0), n=5, paint=GWOOD) for x, y in ring(8, 0.66)]; k.hip(1.5, 1.5, h + 2.5, 1.2, GOTH_R, rows=3, over=0.25, curve=0.4, n=8); k.finial(0, 0, h + 3.6, 0.9)
    for a, H, q in ((40, 1.2, 0.36), (68, 1.9, 0.48), (100, 1.0, 0.3), (150, 1.3, 0.34)): t = math.radians(a - 60); globe(k, math.cos(t) * r * 1.02, math.sin(t) * r * 1.02, h + 0.2, H * 0.75, q)
    m = k.mark(); k.box((2.1, 1.3, 2.7), (0, 0, 0), paint=GWOOD); k.pitched(1.05, 2.7, 1.7, -0.95, 1.6, GOTH_R, rows=4, ends=GOTHST.joint, over=0.35, lift=0.3); k.prism([(-0.62, 0), (0.62, 0), (0.62, 1.5), (0, 2.3), (-0.62, 1.5)], -0.72, -0.3, GOTHST.trim); k.prism([(-0.45, 0), (0.45, 0), (0.45, 1.4), (0, 2.05), (-0.45, 1.4)], -0.78, -0.3, VOID); k.gwin(0, -0.66, 2.7, 0.34, 0.7); k.finial(0, -0.95, 4.35, 0.8); k.group(m, loc=(0, -r - 0.05, 0))
    [k.lamp(s * 1.3, -r - 0.95, 1.4, LANT, 1.3) for s in (-1, 1)]; [k.beam((s * 1.3, -r - 0.95, 2.35), (s * 0.95, -r - 0.6, 2.35), 0.06, GWOOD) for s in (-1, 1)]
    for x, y, q in ((2.35, -2.75, 0.5), (3.15, -2.2, 0.38)): k.cyl(q, q * 0.9, q * 1.6, (x, y, 0), n=10, paint=GWOOD); [k.cyl(q * 1.04, q * 1.02, 0.09, (x, y, q * z), n=10, paint=IRON) for z in (0.3, 1.2)]; k.cyl(q * 0.82, q * 0.82, 0.05, (x, y, q * 1.6), n=10, paint=VAT)
    return k
def gothgaz():
    """Their pavilion (Nd_Forsaken_Gazebo): six black posts on stone feet holding up the bare bent ribs of a roof, thorned at every corner."""
    k = Dead('lm_pt_gothgaz', 852); r = 2.0; k.cyl(r * 1.15, r * 1.18, 0.16, (0, 0, 0), n=12, paint=GOTHST.tones[2])
    for x, y in ring(6, 1.0): k.box((0.55, 0.55, 0.6), (x * r, y * r, 0), rot=(0, 0, math.degrees(math.atan2(y, x))), paint=GOTHST.trim, taper=0.8); k.tube([(x * r, y * r, 0.5), (x * r, y * r, 2.3)], [0.17, 0.14], GWOOD, n=6); k.tube([(x * r * 0.96, y * r * 0.96, 2.3), (x * r * 1.32, y * r * 1.32, 2.25), (x * r * 1.5, y * r * 1.5, 2.5), (x * r * 1.52, y * r * 1.52, 3.05)], [0.14, 0.15, 0.11, 0.01], GWOOD, n=5); k.tube([(x * r * 1.25, y * r * 1.25, 2.28), (x * r * 0.9, y * r * 0.9, 3.0), (x * r * 0.5, y * r * 0.5, 3.75), (x * 0.12, y * 0.12, 4.15)], [0.12, 0.12, 0.11, 0.09], GWOOD, n=5); k.lamp(x * r * 1.32, y * r * 1.32, 1.5, LANT, 0.9)
    q = ring(6, r * 1.02); [k.beam((*a, 2.3), (*b, 2.3), 0.13, GWOOD) for a, b in zip(q, q[1:] + q[:1])]; q = ring(6, r * 0.7); [k.beam((*a, 3.38), (*b, 3.38), 0.08, GWOOD) for a, b in zip(q, q[1:] + q[:1])]; k.cyl(0.3, 0.12, 0.25, (0, 0, 4.1), n=6, paint=IRON); k.finial(0, 0, 4.3, 0.9)
    return k

ALL = {'orcsmith': lambda: smith('lm_pt_orcsmith', 800, BRIGHT_T, RUBBLE.tones[0], RUBBLE, BEAM_L), 'bogsmith': lambda: smith('lm_pt_bogsmith', 801, DARK_T, BOGROCK, BOGSTONE, BEAM_L), 'kennel': kennel, 'magetower': magetower, 'twostorey': twostorey, 'orchut': orchut, 'pigfarm': pigfarm, 'boggreat': boggreat,
    'huta': huta, 'hutc': hutc, 'chicken': chicken, 'ttepee': ttepee, 'hutbig': hutbig, 'druidtent': druidtent, 'trolmall': trolmall, 'zanghold': zanghold, 'ironbarr': ironbarr, 'ironhovel': ironhovel,
    'claymill': claymill, 'clayfarm': clayfarm, 'claysmall': claysmall, 'gothhouse': gothhouse, 'gothapoth': gothapoth, 'gothgaz': gothgaz}
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
