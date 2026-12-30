# The rest of the towns' own landmarks (Steve 2026-12-27; lm_towns.py has the human, dwarven and neutral ones, and why): the Night
# Elves', the goblins', Outland's and Northrend's, after WoW's pictures (docs/landmark-census.md).
#
#   python scripts/blender/lm_towns2.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_towns, lm_elven, lm_pact
from lm_towns import *
from lm_elven import OLDSTONE, MARBLE, SLATE_R, GREEN_R, PALE as EPALE, BEAM as EBEAM, MOON, GLOW, WELL, CROWN, CROWN_G, BARK as EBARK

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
EVIOLET = Roof('#57406c', '#48355c', '#86694a'); ETEAL = Roof('#2f6a74', '#285a64', '#86764a'); EJADE = Roof('#4a7058', '#3e604c', '#86764a'); PINKLIT = Paint('#d890f8', dark=1.0, glow=('#a858d8', 0.3)); TEALLIT = Paint('#90f0f0', dark=1.0, glow=('#50c0c8', 0.28))
GREYBARK = Paint('#7c8478', top='#a2aa9a', dark=0.55, blotch=0.35, var='#6c7468'); PALEBARK = Paint('#8c7c84', top='#b8a8ac', dark=0.55, blotch=0.35, var='#7c6c74'); SANDD = P('#c0a070', '#d4b684', 0.78, 0.22, var='#ac8c60'); ICED = P('#98a4b8', '#b8c4d4', 0.78, 0.18, var='#8894a8'); PLUMD = P('#8c7888', '#a894a4', 0.75, 0.2, var='#7c6878')
GOBST = P('#5c7890', '#7894ac', 0.68, 0.25, var='#506a80'); GOBRED = P('#8c2c20', '#a83c2c', 0.75, 0.25); ROCKET = P('#8890a8', '#a8b0c4', 0.7, 0.2, var='#7a8298'); BOTTLE = P('#244c38', '#34684c', 0.75, 0.2); LABEL = P('#c8a030', '#e0bc48', 0.85, 0.12)
HOLD = Stone('#7a7280', '#6c6472', '#888090', '#969098', '#5c5462', '#403a46'); HWOOD = P('#5a4a4c', '#6e5c5c', 0.72, 0.3); HROOF = Roof('#5a5058', '#4c444c', '#3c363c'); ALLER = Stone('#a8b8a0', '#98a890', '#b8c6b0', '#c4cebc', '#788870', '#566250'); BONEP = P('#b8b49c', '#ccc8b0', 0.8, 0.12); WING = P('#94742a', '#b0903c', 0.85, 0.12)
SHELL = Stone('#6e5a4c', '#604e42', '#7c6858', '#8a7666', '#54443a', '#3c302a'); WILDH = Stone('#6c7466', '#606858', '#7a8272', '#8a9080', '#525a4c', '#3a4036'); SLATS = P('#6e6a3c', '#88844c', 0.7, 0.3); PATINA = P('#3c5c50', '#50766a', 0.68, 0.3)
NSTONE = Stone('#aca698', '#9c9688', '#bab4a6', '#c2bcae', '#847e74', '#5c584e'); NTIMB = P('#6a4428', '#7e5434', 0.72, 0.3, var='#5a3a22'); NSLATE = Roof('#5a646c', '#4a545c', '#3c444c'); ARGST = Stone('#6e7a80', '#626e74', '#7c888c', '#8c989c', '#525e64', '#3a4448')
VIOL = Stone('#807c98', '#74708c', '#8e8aa6', '#a09cb4', '#605c78', '#444058'); VROOF = Roof('#4a3070', '#3e2860', '#9a7c40'); SILVB = P('#c0ccd8', '#d8e0e8', 0.85, 0.1)

Town.batter, Town.loft = lm_pact.Pact.batter, lm_pact.Pact.loft

# ---- the Night Elves' ----
def treetower(name, tiles, bark, lit, seed, h=8.6, leaf=CROWN, spike=False):
    """The elves' tower in a living tree: a flared trunk, a many-windowed gallery built round it under a skirt of a roof, a smaller one
    above, a porch and curved ramp before it; the tree going on up in leaf (or, `spike`, to a bare horn)."""
    k = Town(name, seed, OLDSTONE); q0 = k.mark(); N = 18; prof = ((0, 3.2), (0.5, 2.5), (1.4, 2.05), (2.6, 1.8), (4.4, 1.5), (6.4, 1.2), (h, 0.95)); v = []
    for z, r in prof:
        for i in range(N): a = i / N * math.tau; f = 1 + (0.14 if z < 1.5 else 0.06) * math.sin(i * 2.8 + z * 0.12) * (1.5 if z == 0 else 1); v.append((math.cos(a) * r * f, math.sin(a) * r * f, z))
    L = len(prof); k.mesh(v, [list(range((L - 1) * N, L * N))] + [[l * N + i, l * N + (i + 1) % N, l * N + N + (i + 1) % N, l * N + N + i] for l in range(L - 1) for i in range(N)], bark)
    def ring(z, r, H, n, R):
        k.cyl(r * 0.98, r * 1.03, H, (0, 0, z), n=n, paint=EPALE, rot=(0, 0, 180 / n)); k.cyl(r * 1.13, r * 1.13, 0.18, (0, 0, z - 0.08), n=n, paint=EBEAM, rot=(0, 0, 180 / n))
        for i in range(n):
            q = k.mark(); d = r * math.cos(math.pi / n); w = 2 * r * math.sin(math.pi / n); k.box((w * 0.78, 0.14, H * 0.5), (0, -d - 0.04, z + H * 0.36), paint=lit); [k.box((0.07, 0.2, H * 0.5), (x * w, -d - 0.05, z + H * 0.36), paint=EBEAM) for x in (-0.18, 0.18)]; k.box((0.17, 0.2, H), (w / 2, -d + 0.02, z), paint=EBEAM); k.box((0.18, 0.95, 0.2), (0, -d + 0.15, z - 0.45), rot=(-38, 0, 0), paint=EBEAM); k.group(q, rot=(0, 0, 360 / n * i))
        k.hip(r * 2.05, r * 2.05, z + H, r * 0.66, R, rows=4, n=n, tip=0.45, over=0.55, curve=0.3)
        for i in range(0, n, 2):
            a = math.tau * (i + 0.5) / n; S = r * 1.02 + 0.5; k.horn([(math.cos(a) * S * 0.62, math.sin(a) * S * 0.62, z + H + r * 0.3), (math.cos(a) * S * 0.95, math.sin(a) * S * 0.95, z + H + 0.12), (math.cos(a) * (S + 0.4), math.sin(a) * (S + 0.4), z + H + 0.6)], 0.13)
    ring(2.7, 2.5, 1.35, 10, tiles); ring(6.0, 1.75, 1.05, 8, tiles)
    if spike: k.lathe([(0.98, 0), (0.7, 1.2), (0.35, 2.6), (0.02, 3.7)], (0, 0, h - 0.3), 10, bark); k.crown([(-1.6, 1.2, h + 0.3, 1.3), (1.7, 1.0, h + 0.1, 1.3), (0.2, 1.9, h + 0.9, 1.3)], leaf)
    else: k.crown([(-1.7, 1.2, h + 0.1, 1.7), (1.8, 1.0, h + 0.2, 1.7), (0, 2.0, h + 0.9, 1.8), (0, 0.1, h + 1.6, 1.5)], leaf)
    m = k.mark(); k.swoop(0.85, 1.9, 1.0, -1.2, 1.2, tiles, sag=0.25, rows=3, over=0.4, ends=None, r=0.12); k.group(m, rot=(12, 0, 0)); k.group(m, loc=(0, -3.0, 0.35))
    for s in (-1, 1): k.cyl(0.24, 0.19, 2.0, (s * 0.9, -3.7, 0), n=8, paint=OLDSTONE.tones[1]); k.box((0.56, 0.56, 0.24), (s * 0.9, -3.7, 0), paint=OLDSTONE.foot)
    k.box((1.3, 0.5, 2.0), (0, -2.0, 0.6), paint=EBEAM); k.box((0.9, 0.6, 1.75), (0, -2.03, 0.6), paint=VOID); [k.box((1.35, 0.42, 0.13), (0, -2.45 - i * 0.39, max(0.02, 0.62 - i * 0.11)), rot=(13, 0, 0), paint=EPALE if i % 2 else EBEAM) for i in range(6)]
    k.group(q0, loc=(0, 0.6, 0)); k.lantern(-2.7, -2.6, light=lit); k.lantern(2.4, -2.9, light=lit); k.bush(-3.2, -1.2, 0.5); k.bush(3.3, -1.0, 0.5); return k

def twohall(name, tiles, seed, wood=EPALE, lit=MOON, upper=True):
    """The elves' hall: planks on stone footings, one deep saddle-backed roof lapped over another, every beam-end swept up like a horn, and
    (`upper`) a small high storey with a roof of its own."""
    k = Town(name, seed, OLDSTONE); st = k.st; m0 = k.mark()
    for x in (-3.0, -1.0, 1.0, 3.0): k.box((0.8, 0.8, 0.8), (x, -0.9, 0), rot=(0, 0, k.r.uniform(-4, 4)), paint=st.tones[int(x + 3) % 3])
    k.box((7.4, 5.0, 0.22), (0, 0.8, 0.7), paint=EBEAM); [k.box((0.42, 1.25, 0.07), (-3.45 + i * 0.46, -1.1, 0.9), paint=EPALE if i % 2 else EBEAM) for i in range(16)]
    k.box((6.2, 3.2, 1.8), (0, 1.3, 0.9), paint=wood); [k.box((0.36, 0.12, 1.75), (-2.95 + i * 0.42, -0.33, 0.9), paint=wood if i % 2 else EBEAM) for i in range(15)]
    for x in (-3.0, -1.1, 1.1, 3.0): k.cyl(0.2, 0.16, 1.85, (x, -1.55, 0.9), n=7, paint=EBEAM); k.cyl(0.2, 0.17, 1.85, (x, -0.4, 0.9), n=7, paint=EBEAM)
    [k.window(x, -0.42, 1.4, 0.8, 0.75, frame=EBEAM, glass=lit) for x in (-2.05, 2.05)]; k.round_door(-0.44, 1.05, 1.6, 0.92, wood=False)
    m = k.mark(); k.swoop(2.35, 2.55, 1.05, -3.5, 3.5, tiles, sag=0.3, rows=4, over=0.5, ends=None, r=0.14); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0, 0.9, 0)); k.box((5.0, 2.2, 0.6), (0, 1.0, 2.85), paint=wood)
    m = k.mark(); k.swoop(1.5, 3.5, 1.75, -3.1, 3.1, tiles, sag=0.75, rows=6, over=0.55, r=0.19); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0, 1.0, 0))
    if upper:  # (The cross gable: a dormer whose ridge sweeps up into a horn over the door.)
        m = k.mark(); k.box((1.5, 1.4, 1.0), (0, 0, 2.7), paint=wood); k.swoop(0.8, 3.65, 1.0, -0.95, 1.4, tiles, sag=0.2, rows=3, over=0.4, ends=wood, r=0.15); k.window(0, -0.72, 2.95, 0.6, 0.55, frame=EBEAM, glass=lit); k.group(m, loc=(0, -0.75, 0))
    for i in range(4): k.box((1.4, 0.36, 0.2), (0, -1.9 - i * 0.32, 0.72 - i * 0.18), paint=EPALE if i % 2 else EBEAM)
    for s in (-1, 1): k.tube([(s * 3.5, -1.6, 1.55), (s * 2.0, -1.6, 1.45), (s * 0.8, -1.6, 1.55), (s * 0.8, -3.0, 0.75)], 0.07, EBEAM, n=5); k.ball(0.15, (s * 3.3, -1.8, 1.95), scale=(1, 1, 1.3), paint=GLOW, sub=1)
    k.lantern(1.9, -3.2); k.lantern(-2.7, -3.0); return k

def astranaar():
    """Astranaar: the carved crimson gate with the moon's orb over it, and behind it the inn's saddle roof."""
    k = twohall('lm_pt_astranaar', SLATE_R, 832, upper=False); k.group(0, loc=(0.5, 0.95, 0), scale=0.86); moongate(k, -0.9, -3.0, 3.6, RUSTW); k.menhir(3.1, -2.8, 1.4, 0.8, -10); k.crown([(-3.1, 2.8, 4.6, 1.3), (-2.6, 3.2, 5.6, 1.1)]); k.tube([(-3.2, 2.9, 0), (-3.0, 3.0, 2.5), (-2.8, 3.0, 4.6)], [0.4, 0.26, 0.16], EBARK, n=8); return k
RUSTW = P('#7a4a44', '#94605a', 0.7, 0.3, var='#683e3a')
def moongate(k, x, y, h, wood=EBEAM, w=2.0, orb=GLOW):
    """Two carved pillars on stone, a heavy yoke swept up at both ends, a crescent on it holding a lit orb."""
    m = k.mark()
    for s in (-1, 1): k.box((0.85, 0.85, 0.4), (s * w * 0.5, 0, 0), paint=OLDSTONE.tones[1]); k.cyl(0.36, 0.27, h, (s * w * 0.5, 0, 0.3), n=8, paint=wood); [k.ring(0.37 - 0.03 * i, 0.75 + i * h * 0.24, 0.13, (s * w * 0.5, 0), n=8, paint=EPALE) for i in range(4)]
    k.tube([(-w * 1.0, 0, h + 0.85), (-w * 0.85, 0, h + 0.4), (-w * 0.4, 0, h + 0.18), (w * 0.4, 0, h + 0.18), (w * 0.85, 0, h + 0.4), (w * 1.0, 0, h + 0.85)], [0.17, 0.25, 0.28, 0.28, 0.25, 0.17], wood, n=7); k.box((w * 1.1, 0.24, 0.3), (0, 0, h - 0.4), paint=EPALE)
    k.tube([(math.cos(t) * 0.62, 0, h + 1.05 + math.sin(t) * 0.62) for t in [math.radians(200 + 14 * i) for i in range(11)]], [0.08 + 0.12 * math.sin(math.pi * i / 10) for i in range(11)], wood, n=6); k.ball(0.32, (0, 0, h + 1.05), paint=orb, sub=2); k.group(m, loc=(x, y, 0))

def sanctuary():
    """The Emerald Sanctuary: a tall hide tent laced up its seams on two crossed poles, and beside it a low mossy elven lodge."""
    k = Town('lm_pt_sanctuary', 834, OLDSTONE); H = P('#a89c5c', '#c0b474', 0.78, 0.25, var='#948848'); X, Y = -1.7, 0.7; k.lathe([(2.4, 0), (2.3, 1.1), (2.75, 1.2), (1.5, 2.7), (0.75, 4.4), (0.45, 5.6)], (X, Y, 0), 9, H)
    for i in range(9): a = i / 9 * math.tau; k.tube([(X + math.cos(a) * r, Y + math.sin(a) * r, z) for r, z in ((2.42, 0.1), (2.36, 1.1), (2.8, 1.22), (1.55, 2.72), (0.8, 4.4), (0.5, 5.6))], 0.06, RUST, n=4)
    for s in (-1, 1): k.tube([(X - s * 0.3, Y, 5.2), (X + s * 0.55, Y - 0.1, 7.0)], [0.16, 0.13], EPALE, n=6)
    k.ring(0.52, 5.45, 0.2, (X, Y), n=9, paint=RUST); k.prism([(X - 0.55, 0), (X + 0.55, 0), (X, 1.75)], Y - 2.5, Y - 1.6, VOID); [k.tube([(X + s * 0.62, Y - 2.52, 0), (X, Y - 2.4, 1.9)], 0.1, RUST, n=5) for s in (-1, 1)]
    m = k.mark(); k.box((3.2, 2.4, 1.4), (0, 0, 0.2), paint=EPALE); k.box((3.5, 2.7, 0.25), (0, 0, 0), paint=OLDSTONE.foot); q = k.mark(); k.swoop(1.35, 1.5, 1.2, -1.8, 1.8, EJADE, sag=0.45, rows=5, over=0.5, r=0.15); k.group(q, rot=(0, 0, 90)); k.box((0.95, 0.2, 1.2), (0, -1.24, 0.15), paint=EBEAM); k.box((0.7, 0.26, 1.05), (0, -1.24, 0.15), paint=VOID); [k.window(x, -1.24, 0.7, 0.5, 0.5, frame=EBEAM, glass=TEALLIT) for x in (-1.05, 1.05)]
    k.group(m, rot=(0, 0, -10)); k.group(m, loc=(2.2, 1.0, 0)); k.lantern(0.6, -2.2); k.menhir(3.4, -1.6, 1.1, 0.7, 12); k.bush(-3.9, -1.6, 0.5); [k.rock(0.4, (x, y, 0), paint=ROCK) for x, y in ((1.2, -1.5), (0.5, -1.0))]; return k

def nijel():
    """Nijel's Point's old elven tower: a tall ribbed shaft of grey-green marble, tilting, niched at its head, broken pillars and a great
    fallen drum at its foot."""
    k = Town('lm_pt_nijeltower', 835, Stone('#7c8880', '#707c74', '#8a968c', '#98a498', '#5c6860', '#424c46')); st = k.st; m = k.mark(); k.lathe([(2.2, 0), (2.1, 0.7), (1.75, 0.8), (1.65, 1.5)], (0, 0, 0), 10, st.foot); k.drum(1.5, 1.2, 1.5, 6.8, 7, n=10, proud=0.05)
    for i in range(10): a = 36 * i; q = k.mark(); k.box((0.28, 0.34, 5.3), (0, -1.45, 1.5), rot=(-3.2, 0, 0), paint=st.trim); k.group(q, rot=(0, 0, a))
    k.cyl(1.35, 1.6, 0.4, (0, 0, 6.7), n=10, paint=st.trim); k.drum(1.4, 1.35, 7.1, 8.3, 1, n=10, proud=0.04)
    for i in range(10): q = k.mark(); k.prism([(-0.22, 7.25), (0.22, 7.25), (0.22, 7.9), (0, 8.15), (-0.22, 7.9)], -1.52, -1.2, VOID); k.group(q, rot=(0, 0, 36 * i + 18))
    k.cyl(1.6, 1.6, 0.26, (0, 0, 8.2), n=10, paint=st.trim); k.ball(1.4, (0, 0, 8.4), scale=(1, 1, 0.5), paint=st.tones[1], sub=2); k.round_door(-1.95, 0.95, 1.6, 0, wood=False); k.group(m, rot=(0, -3.5, 0)); k.group(m, loc=(0.4, 1.1, 0))
    for x, y, h, b in ((-3.2, 0.4, 3.0, False), (-3.4, -1.6, 2.1, True), (3.2, -1.2, 1.4, True)): k.fluted(x, y, h, 0.42, broken=b)
    m = k.mark(); k.cyl(0.55, 0.5, 1.9, (0, 0, 0), n=12, paint=st.tones[0]); k.group(m, rot=(88, 0, 58)); k.group(m, loc=(2.0, -3.0, 0.45)); k.slabs(1.5, 5, (0, -2.6)); k.bush(-2.2, -2.4, 0.5); k.bush(3.6, 1.0, 0.5); k.lantern(-1.6, -3.4); return k

def cenarion(name, st, seed, lit=GLASSW):
    """The Cenarion tower (Cenarion Hold, Cenarion Refuge): a square shaft of carved stone narrowing in banded stages, and at its head an
    open belvedere on posts under a roof whose great horned corners sweep up, lanterns hanging from them."""
    k = Town(name, seed, st); m0 = k.mark(); Z = 0
    for i, (w, w1, h) in enumerate(((3.9, 3.5, 1.5), (3.3, 2.9, 2.0), (2.7, 2.4, 1.8))):
        rows = 2 if i else 1; k.batter(w, w1, Z, Z + h, rows + (i > 0), 3, st); k.box((w1 + 0.4, w1 + 0.4, 0.26), (0, 0, Z + h - 0.06), paint=st.trim); [k.tube([(sx * w / 2, sy * w / 2, Z), (sx * w1 / 2, sy * w1 / 2, Z + h)], 0.17, st.foot, n=5) for sx in (-1, 1) for sy in (-1, 1)]; Z += h
        for a in range(4): q = k.mark(); k.box((w1 * 0.5, 0.16, 0.42), (0, -(w + w1) / 4 - 0.1, Z - h * 0.55), paint=st.foot); k.box((0.36, 0.22, 0.36), (0, -(w + w1) / 4 - 0.12, Z - h * 0.55 + 0.03), rot=(0, 45, 0), paint=EBEAM) if i else None; k.group(q, rot=(0, 0, 90 * a))
    k.box((3.4, 3.4, 0.2), (0, 0, Z + 0.1), paint=EBEAM); [k.cyl(0.18, 0.15, 1.5, (sx * 1.25, sy * 1.25, Z + 0.25), n=7, paint=EPALE) for sx in (-1, 1) for sy in (-1, 1)]; k.box((1.4, 1.4, 1.3), (0, 0, Z + 0.25), paint=EBEAM); [k.box((0.5 if a % 2 else 1.5, 1.5 if a % 2 else 0.5, 0.6), (0, 0, Z + 0.6), paint=lit) for a in range(2)]
    for a in range(4): q = k.mark(); k.box((2.5, 0.08, 0.1), (0, -1.55, Z + 0.75), paint=EBEAM); [k.box((0.1, 0.1, 0.5), (-1.2 + 0.6 * i, -1.55, Z + 0.3), paint=EPALE) for i in range(5)]; k.group(q, rot=(0, 0, 90 * a))
    T = Roof('#5c4a48', '#4e3e3e', '#7a5e4c')
    for z, w, r in ((Z + 1.7, 3.2, 0.8), (Z + 2.65, 1.7, 0.75)):
        k.hip(w, w, z, r, T, rows=3, tip=0.4, over=0.35, curve=0.3)
        for sx in (-1, 1):
            for sy in (-1, 1): e = w / 2; k.horn([(sx * e * 0.5, sy * e * 0.5, z + r * 0.75), (sx * (e + 0.3), sy * (e + 0.3), z + 0.12), (sx * (e + 0.75), sy * (e + 0.75), z + 0.35), (sx * (e + 0.85), sy * (e + 0.85), z + 1.0)], 0.17 if w > 2 else 0.13); (k.cyl(0.025, 0.025, 0.55, (sx * (e + 0.55), sy * (e + 0.55), z - 0.35), n=4, paint=IRON), k.box((0.26, 0.26, 0.36), (sx * (e + 0.55), sy * (e + 0.55), z - 0.7), paint=lit)) if w > 2 else None
    k.cyl(0.2, 0.05, 0.7, (0, 0, Z + 3.3), n=6, paint=EBEAM); k.round_door(-1.95, 1.0, 1.7, 0, wood=False); k.group(m0, loc=(0, 1.0, 0))
    for x, y, h in ((-3.0, -1.4, 1.9), (3.0, -1.5, 1.6), (-3.4, 1.4, 1.4), (3.4, 1.2, 2.0)):
        for i in range(3): s = 0.75 - 0.16 * i; k.box((s, s, h / 3 * 0.96), (x, y, h / 3 * i), rot=(0, 0, k.r.uniform(-14, 14)), paint=st.tones[i], bevel=0.08)
    k.cyl(0.8, 0.9, 0.35, (1.9, -2.7, 0), n=10, paint=st.tones[1]); k.cyl(0.68, 0.68, 0.05, (1.9, -2.7, 0.33), n=10, paint=WELL); k.lantern(-1.9, -2.9); return k

def colonnade():
    """Stonetalon Peak's old temple: a double row of carved marble drums under heavy lintels, a round of the same curving off behind."""
    k = Town('lm_pt_stonecolonnade', 838, Stone('#90a0a8', '#8494a0', '#9cacb0', '#acbabc', '#687a88', '#4c5a64')); st = k.st
    def col(x, y, h=2.3): k.lathe([(0.55, 0), (0.55, 0.25), (0.4, 0.35), (0.46, h * 0.45), (0.38, h * 0.8), (0.52, h * 0.88), (0.52, h)], (x, y, 0), 10, st.tones[int(abs(x * 3 + y)) % 3]); k.ring(0.5, h * 0.42, 0.2, (x, y), n=10, paint=st.foot)
    for x in (-2.9, -0.95, 0.95, 2.9): col(x, -1.6); col(x, 0.6)
    for y in (-1.6, 0.6): k.box((6.9, 0.8, 0.5), (0, y, 2.3), paint=st.tones[0]); k.box((7.2, 1.0, 0.22), (0, y, 2.78), paint=st.trim); [k.box((0.4, 0.86, 0.26), (-3.1 + i * 0.69, y, 2.42), paint=st.foot) for i in range(10)]
    for x in (-2.9, 2.9): k.box((0.7, 2.2, 0.45), (x, -0.5, 2.3), paint=st.tones[1])
    for a in (25, 60, 95, 130, 160): t = math.radians(a); col(math.cos(t) * 2.7, 1.4 + math.sin(t) * 2.3)
    for i in range(8): a = 18 + 18.5 * i; t = math.radians(a); k.box((0.75, 1.0, 0.45), (math.cos(t) * 2.7, 1.4 + math.sin(t) * 2.3, 2.3), rot=(0, 0, a), paint=st.tones[i % 3])
    k.slabs(2.0, 6, (0, -0.4)); k.lantern(-1.8, -3.0); k.lantern(2.2, -2.9); k.ball(0.4, (3.0, -1.6, 3.1), scale=(1.4, 1, 0.5), paint=IVYT, sub=2, jitter=0.15); return k

def thalanaar():
    """Thalanaar: a violet moon shrine, its little high roof horned at every corner over an open arch of light, a moonwell before it."""
    k = Town('lm_pt_thalanaar', 839, OLDSTONE); st = k.st; k.box((3.9, 3.3, 0.35), (0, 1.0, 0), paint=st.tones[1]); k.box((3.4, 2.8, 0.25), (0, 1.0, 0.33), paint=st.trim); W = RUSTW
    for sx in (-1, 1):
        for sy in (-1, 1): k.cyl(0.36, 0.28, 2.9, (sx * 1.2, 1.0 + sy * 0.9, 0.5), n=8, paint=W); k.ring(0.38, 1.6, 0.16, (sx * 1.2, 1.0 + sy * 0.9), n=8, paint=EPALE)
    k.box((2.2, 1.5, 2.6), (0, 1.1, 0.55), paint=W); k.prism([(-0.65, 0.55), (0.65, 0.55), (0.65, 2.1), (0, 2.9), (-0.65, 2.1)], 0.2, 0.6, Paint('#a8c0f0', dark=1.0, glow=('#7090d0', 0.28))); k.tube([(-0.75, 0.2, 0.55), (-0.75, 0.2, 2.15), (0, 0.2, 3.05), (0.75, 0.2, 2.15), (0.75, 0.2, 0.55)], 0.13, EPALE, n=6)
    for z, w, r in ((3.3, 3.3, 1.0), (4.4, 1.9, 1.1)):
        k.hip(w, w * 0.9, z, r, EVIOLET, at=(0, 1.0), rows=4, tip=0.35, over=0.4, curve=0.35); [k.horn([(sx * w * 0.3, 1.0 + sy * w * 0.27, z + r * 0.6), (sx * (w / 2 + 0.3), 1.0 + sy * (w * 0.45 + 0.3), z + 0.1), (sx * (w / 2 + 0.75), 1.0 + sy * (w * 0.45 + 0.7), z + 0.65)], 0.14) for sx in (-1, 1) for sy in (-1, 1)]
    k.tube([(0, 1.0, 5.2), (0, 1.0, 5.9)], [0.2, 0.12], W, n=7); k.ball(0.26, (0, 1.0, 6.1), paint=PINKLIT, sub=2)
    k.cyl(1.25, 1.35, 0.45, (1.4, -2.3, 0), n=12, paint=st.tones[0]); k.cyl(1.0, 1.0, 0.05, (1.4, -2.3, 0.43), n=12, paint=WELL); [k.rock(0.42, (1.4 + math.cos(a) * 1.55, -2.3 + math.sin(a) * 1.4, 0), paint=ROCK) for a in (0.3, 1.5, 3.6, 5.2)]; k.lantern(-1.8, -2.4); k.menhir(-3.0, -0.6, 1.3, 0.8, 18); k.bush(3.3, 0.6, 0.5); return k

# ---- the goblins' ----
def gobdome(k, x, y, r, wall, band, seams=True):
    """A goblin house: a plastered drum with a stepped skirt, a patched dome with a round hatch and a vent on top."""
    k.lathe([(r * 1.1, 0), (r * 1.06, r * 0.5), (r * 1.16, r * 0.56), (r * 1.16, r * 0.68), (r * 0.98, r * 0.72)], (x, y, 0), 16, wall); k.lathe([(r * 0.96, 0), (r * 0.9, r * 0.24), (r * 0.7, r * 0.5), (r * 0.4, r * 0.66), (r * 0.26, r * 0.7)], (x, y, r * 0.7), 16, wall); k.cyl(r * 0.3, r * 0.24, r * 0.12, (x, y, r * 1.38), n=10, paint=band)
    for i in range(8): a = (i + 0.5) / 8 * math.tau; k.tube([(x + math.cos(a) * r * q, y + math.sin(a) * r * q, r * z) for q, z in ((0.98, 0.72), (0.92, 0.95), (0.72, 1.21), (0.42, 1.37))], 0.055, band, n=4); k.box((0.3, 0.3, 0.16), (x + math.cos(a) * r * 1.12, y + math.sin(a) * r * 1.12, r * 0.67), rot=(0, 0, math.degrees(a)), paint=band)
    F = y - r * 1.06; k.prism([(x + math.cos(t) * 0.6, 0.9 + math.sin(t) * 0.6) for t in [math.pi * i / 8 for i in range(9)]] + [(x - 0.6, 0), (x + 0.6, 0)], F - 0.16, F + 0.5, band); k.prism([(x + math.cos(t) * 0.44, 0.9 + math.sin(t) * 0.44) for t in [math.pi * i / 8 for i in range(9)]] + [(x - 0.44, 0), (x + 0.44, 0)], F - 0.24, F + 0.4, VOID)
def goblin(name, seed, wall, band, sign, st=SCORCHED):
    k = Town(name, seed, st); gobdome(k, -0.7, 0.9, 2.5, wall, band); gobdome(k, 2.5, 1.7, 1.25, wall, band); sign(k); k.tube([(1.0, 3.2, 0), (1.05, 3.25, 2.6), (1.4, 3.2, 3.0)], 0.16, GOBST, n=7); k.barrel(-3.5, -1.3, 0.36); k.barrel(-3.2, -2.0, 0.36); k.crate(3.3, -1.0, 0.7, 14); k.crate(2.7, -1.7, 0.55, -20); return k
def wrench(k):
    """(Gadgetzan's: a giant spanner reared up through the roof on a timber frame, a red pennant behind it.)"""
    m = k.mark(); k.box((0.62, 0.34, 3.9), (0, 0, 0), paint=GOBST); k.box((0.3, 0.42, 3.0), (0, 0, 0.4), paint=P('#3e5466', '#506a7e', 0.7, 0.2)); k.prism([(math.cos(math.radians(a)) * r, 4.6 + math.sin(math.radians(a)) * r) for a, r in [(-90, 1.0), (-45, 1.05), (0, 1.0), (45, 1.1), (62, 1.15), (62, 0.5), (90, 0.3), (118, 0.5), (118, 1.15), (135, 1.1), (180, 1.0), (225, 1.05)]], -0.24, 0.24, GOBST); k.cyl(0.55, 0.55, 0.5, (0, 0.25, 0.1), rot=(90, 0, 0), n=8, paint=GOBST); k.cyl(0.24, 0.24, 0.56, (0, 0.28, 0.1), rot=(90, 0, 0), n=6, paint=VOID)
    k.group(m, rot=(0, 52, 0)); k.group(m, loc=(-1.9, 1.0, 3.6)); [k.tube([(-0.7 + x, 0.9 + y, 2.6), (-0.2 + x * 0.4, 0.95, 5.0)], 0.12, TIMBER, n=5) for x in (-0.9, 0.9) for y in (-0.6, 0.6)]
    k.cyl(0.07, 0.05, 2.2, (-2.0, 1.9, 2.4), n=5, paint=TIMBER_D); k.fin([(-2.0, 1.9, 4.4), (-2.7, 1.9, 4.2), (-3.3, 1.9, 4.45)], [0.8, 0.7, 0.1], [0.05] * 3, GOBRED, side=(0, 0, 1))
def fist(k):
    """(Everlook's: a sprung, jointed arm swinging a great boxy hammer over the dome.)"""
    k.cyl(0.5, 0.6, 0.5, (-0.7, 0.9, 3.4), n=10, paint=GOBST); p = [(-0.7, 0.9, 3.8), (-0.1, 0.9, 4.6), (0.3, 0.9, 5.4), (0.0, 0.9, 6.3)]; k.tube(p, [0.36, 0.34, 0.33, 0.36], COPPER, n=9); [k.ball(0.46, p[i], paint=GOBST, sub=2) for i in (1, 2)]; [k.ring(0.42, 0, 0.1, (0, 0), n=9, paint=IRON) for i in ()]
    m = k.mark(); k.box((2.3, 1.35, 1.35), (0, 0, 0), paint=P('#7a3c34', '#94524a', 0.7, 0.3, var='#68322c'), bevel=0.2); [k.box((0.26, 1.5, 1.5), (s * 0.75, 0, -0.07), paint=IRON) for s in (-1, 1)]; k.group(m, rot=(0, -24, 0)); k.group(m, loc=(0.0, 0.9, 6.2)); k.icicles((-2.9, -1.5, 1.6), (1.4, -1.9, 1.6), 9, 0.35); k.snow([(-0.7, 0.9, 3.1, 1.0, 0.3), (2.5, 1.7, 1.5, 0.7, 0.4), (-3.4, 0.2, 0, 0.6, 0.4), (3.6, 0.6, 0, 0.6, 0.4)])
def bottle(k):
    """(K3's: a bottle as big as the house stood in its roof, a bright label round it.)"""
    k.lathe([(0.75, 0), (0.78, 1.5), (0.7, 1.85), (0.34, 2.25), (0.32, 2.9), (0.4, 2.95), (0.4, 3.15), (0.02, 3.2)], (-0.7, 0.9, 3.2), 14, BOTTLE); k.lathe([(0.81, 0), (0.83, 1.0), (0.8, 1.02)], (-0.7, 0.9, 3.55), 14, LABEL); k.prism([(-0.7 - 0.3, 3.9), (-0.7 + 0.3, 3.9), (-0.7, 4.4)], 0.02, 0.12, GOBRED); k.lathe([(1.0, 0), (0.85, 0.24)], (-0.7, 0.9, 3.1), 12, GOBST); k.snow([(2.5, 1.7, 1.5, 0.7, 0.4), (-3.4, 0.4, 0, 0.6, 0.4), (3.6, 0.6, 0, 0.6, 0.4), (-0.7, 0.9, 6.35, 0.25, 0.4)]); k.icicles((-2.9, -1.5, 1.6), (1.4, -1.9, 1.6), 9, 0.3)
def rocket():
    """Area 52: the silver rocket on its fins on the pad, a gantry up its side, a goblin dome behind."""
    k = Town('lm_pt_rocket', 843, SCORCHED); X = -0.5; Y = 0.2; k.cyl(2.5, 2.6, 0.3, (X, Y, 0), n=16, paint=GOBST); k.cyl(2.1, 2.1, 0.08, (X, Y, 0.3), n=16, paint=IRON); k.lathe([(0.75, 0), (1.0, 0.4), (0.9, 0.7)], (X, Y, 0.45), 14, IRON)
    k.lathe([(0.95, 1.1), (1.2, 2.2), (1.22, 4.0), (1.05, 5.2), (0.72, 6.3), (0.3, 7.2), (0.05, 7.6)], (X, Y, 0), 16, ROCKET); [k.lathe([(r, 0), (r + 0.06, 0.1), (r, 0.24)], (X, Y, z), 16, p) for r, z, p in ((1.24, 2.1, BRASSG), (1.27, 3.9, BRASSG), (0.98, 5.4, IRON))]; k.cyl(0.05, 0.04, 0.9, (X, Y, 7.5), n=5, paint=IRON); k.ball(0.14, (X, Y, 8.45), paint=GLASSW, sub=1)
    for i in range(3): a = -math.pi / 2 + i * math.tau / 3 + 0.5; c, s = math.cos(a), math.sin(a); k.fin([(X + c * 1.0, Y + s * 1.0, 3.0), (X + c * 1.75, Y + s * 1.75, 1.8), (X + c * 2.0, Y + s * 2.0, 0.35)], [1.1, 1.0, 0.7], [0.2] * 3, ROCKET, side=(c, s, 0)); k.ball(0.32, (X + c * 2.0, Y + s * 2.0, 0.5), paint=GOBRED, sub=2)
    for z in (4.7,): k.cyl(0.42, 0.42, 0.16, (X, Y - 1.02, z), rot=(90, 0, 0), n=12, paint=BRASSG); k.cyl(0.3, 0.3, 0.22, (X, Y - 1.02, z), rot=(90, 0, 0), n=12, paint=GLASSW)
    k.box((0.7, 0.2, 1.2), (X, Y - 1.2, 2.45), paint=IRON); gobdome(k, 2.5, 1.9, 1.4, PLUMD, GOBST)
    for sx in (0, 1):
        for sy in (0, 1): k.tube([(1.1 + sx * 0.9, -1.3 + sy * 0.9, 0), (1.1 + sx * 0.9, -1.3 + sy * 0.9, 5.2)], 0.08, TIMBER, n=4)
    for i in range(5): z = 0.9 + i * 1.0; k.box((1.1, 1.1, 0.09), (1.55, -0.85, z), paint=OLDWOOD); k.tube([(1.1, -1.32, z), (2.0, -1.32, z + 1.0 if i < 4 else z + 0.2)], 0.05, TIMBER_D, n=4)
    k.box((1.0, 0.7, 0.09), (0.9, -0.7, 4.9), paint=OLDWOOD); k.crate(-3.4, -1.5, 0.7, 10); k.barrel(3.4, -1.7, 0.36); k.barrel(3.0, -2.3, 0.36); return k
BRASSG = P('#a87a2c', '#c8983e', 0.72, 0.25)

# ---- Outland's ----
def honorhold(name='lm_pt_honorhold', st=HOLD, tiles=HROOF, wood=HWOOD, seed=850):
    """Honor Hold's tower: a round shaft of violet-grey stone, flared at its foot, and leaning out over it a ring of timbered turrets each
    under a little gable, a pointed shingle roof in their midst."""
    k = Town(name, seed, st); Y = 0.7; m0 = k.mark(); k.drum(2.6, 2.15, 0, 1.1, 2, n=12, proud=0.14); k.ring(2.35, 1.05, 0.22, n=12); k.drum(2.0, 1.8, 1.25, 4.8, 5, n=12); k.ring(1.95, 4.6, 0.24, n=12); k.corbels(1.95, 4.3, 14, size=(0.4, 0.24, 0.4)); k.cyl(1.85, 2.3, 1.0, (0, 0, 4.8), n=12, paint=wood); k.cyl(2.25, 2.25, 1.3, (0, 0, 5.8), n=12, paint=st.tones[1])
    for i in range(6):
        m = k.mark(); k.mesh([(x * w, y, z) for z, w, f in ((5.0, 0.5, -2.0), (6.0, 0.66, -2.75), (7.2, 0.7, -2.85)) for x, y in ((-1, f), (1, f), (1, -1.3), (-1, -1.3))], [[0, 1, 2, 3], [8, 9, 10, 11]] + [[l * 4 + j, l * 4 + (j + 1) % 4, l * 4 + 4 + (j + 1) % 4, l * 4 + 4 + j] for l in (0, 1) for j in range(4)], st.tones[0]); [k.tube([(s * 0.5, -2.02, 5.0), (s * 0.66, -2.78, 6.0), (s * 0.7, -2.88, 7.2)], 0.1, wood, n=4) for s in (-1, 1)]; k.box((1.5, 0.2, 0.18), (0, -2.85, 6.0), paint=wood); k.box((0.5, 0.14, 0.7), (0, -2.84, 6.3), paint=VOID)
        k.pitched(0.72, 7.2, 0.9, -3.15, -0.9, tiles, rows=3, ends=wood, over=0.25); k.group(m, rot=(0, 0, 60 * i))
    k.hip(3.2, 3.2, 7.3, 2.3, tiles, rows=5, n=8, over=0.2, curve=0.12); k.cyl(0.06, 0.02, 0.8, (0, 0, 9.5), n=5, paint=IRON); k.round_door(-2.38, 1.1, 1.9, 0, wood=False); k.group(m0, loc=(0, Y, 0)); k.box((2.0, 0.9, 0.12), (0, -2.4, 0), paint=st.foot); k.torch(-1.5, -2.5, 1.5); k.torch(1.5, -2.5, 1.5); k.crates([(2.9, -1.9, 0.7, 12)]); return k

def allerian():
    """Allerian Stronghold: the high elves' ivory tower, wound with a golden vine, a gilt cup at its head with one golden wing standing out of
    it, inside a low round of pale battlemented wall."""
    k = Town('lm_pt_allerian', 851, ALLER); st = k.st; Y = 0.7; k.lathe([(1.9, 0), (1.6, 0.35), (1.35, 0.7), (1.15, 2.4), (0.98, 4.4), (0.95, 5.6), (1.2, 6.0)], (0, Y, 0), 16, BONEP); k.lathe([(1.2, 0), (1.45, 0.15), (1.45, 0.4), (1.1, 0.5)], (0, Y, 5.95), 16, WING); k.ball(0.8, (0, Y, 6.5), scale=(1, 1, 0.6), paint=BLUECLOTH, sub=2)
    for i in range(4): a = i * math.pi / 2 + math.pi / 4; k.fin([(math.cos(a) * 2.2, Y + math.sin(a) * 2.2, 0), (math.cos(a) * 1.6, Y + math.sin(a) * 1.6, 0.9), (math.cos(a) * 1.24, Y + math.sin(a) * 1.24, 2.2)], [0.5, 0.4, 0.1], [0.35, 0.3, 0.1], WING, side=(-math.sin(a), math.cos(a), 0))
    k.tube([(math.cos(t * 0.55) * (1.32 - 0.03 * t), Y + math.sin(t * 0.55) * (1.32 - 0.03 * t), 0.9 + t * 0.42) for t in range(12)], 0.07, WING, n=5)
    for i, (x, h, w) in enumerate(((0, 3.2, 0.75), (0.32, 2.4, 0.6), (0.6, 1.7, 0.5), (0.85, 1.05, 0.4))): k.fin([(x * 0.5, Y, 6.6), (x + 0.12, Y, 6.6 + h * 0.5), (x * 0.9 - 0.15, Y, 6.6 + h)], [w * 0.7, w, 0.04], [0.2, 0.16, 0.05], WING, side=(1, 0, 0))
    k.prism([(-0.5, 0), (0.5, 0), (0.5, 1.3), (0, 1.95), (-0.5, 1.3)], Y - 1.62, Y - 1.0, VOID); k.tube([(-0.6, Y - 1.62, 0), (-0.6, Y - 1.62, 1.35), (0, Y - 1.55, 2.1), (0.6, Y - 1.62, 1.35), (0.6, Y - 1.62, 0)], 0.11, WING, n=5)
    q = [(math.cos(math.radians(a)) * 3.5, Y + math.sin(math.radians(a)) * 3.2) for a in (-38, 5, 48, 90, 132, 175, 218)]; [k.wall(q[i], q[i + 1], 0, 1.25, 2, 3, thick=0.55, top=st.trim) for i in range(6)]
    for x, y in (q[0], q[3], q[6]): curtain_tower(k, x, y, 0.72, 2.3)
    return k

def telaar():
    """Telaar: the draenei's great shell of brown hull plates split at its crown round a tall turquoise crystal, smaller hulls budding at its
    sides."""
    k = Town('lm_pt_telaar', 852, SHELL); st = k.st; Y = 0.8; k.cyl(3.6, 3.8, 0.3, (0, Y - 0.2, 0), n=14, paint=st.foot); k.egghut(0, Y, 2.05, 0, 3)
    for s in (-1, 1): k.fin([(s * 1.9, Y + 0.3, 0.2), (s * 1.75, Y + 0.3, 2.6), (s * 1.05, Y + 0.3, 4.9), (s * 0.42, Y + 0.3, 7.2)], [1.5, 1.5, 1.05, 0.2], [0.5, 0.45, 0.36, 0.14], st.tones[1], side=(0, 1, 0)); k.fin([(s * 2.0, Y - 0.2, 0.2), (s * 1.85, Y - 0.2, 2.4), (s * 1.15, Y - 0.1, 4.6), (s * 0.6, Y, 6.2)], [0.4, 0.4, 0.3, 0.1], [0.5, 0.45, 0.36, 0.14], st.trim, side=(0, 1, 0))
    k.crystal((0, Y + 0.3, 3.4), (0, 0, 1), 3.4, 0.4); k.egghut(-2.75, Y - 1.4, 0.95, 30, 2); k.egghut(2.8, Y - 1.2, 0.9, -30, 2); k.crystal((2.0, -2.6, 0), (0.3, -0.1, 1), 1.1, 0.2); k.crystal((2.35, -2.5, 0), (0.7, 0.1, 1), 0.8, 0.16); k.crystal((-1.9, -2.7, 0), (-0.4, -0.1, 1), 0.9, 0.18); return k

def wildhammer():
    """Wildhammer Stronghold's war gate: two towering slatted leaves standing open between leaning horned posts, in a battered wall of rough
    dwarven courses with a squat drum bunker beside it."""
    k = Town('lm_pt_wildhammer', 853, WILDH); st = k.st; Y = 0.9
    for s in (-1, 1):
        for i, (w, z0, z1) in enumerate(((2.7, 0, 1.3), (2.45, 1.3, 2.4), (2.1, 2.4, 3.2))): k.house(w, 2.6 - 0.25 * i, z0, z1, 2, at=(s * (4.3 - w / 2), Y + 0.8), nw=3, nd=3, corners=False)
        k.box((2.2, 2.3, 0.24), (s * 3.2, Y + 0.8, 3.2), paint=st.trim); [k.box((0.55, 0.45, 0.45), (s * (2.45 + i * 0.75), Y - 0.1, 3.4), paint=st.tones[i]) for i in range(3)]
        m = k.mark(); k.box((1.5, 0.22, 4.0), (0, 0, 0.1), paint=PATINA); [k.box((0.2, 0.34, 3.8), (-0.55 + i * 0.37, -0.03, 0.2), paint=SLATS) for i in range(4)]; [k.box((1.62, 0.42, 0.24), (0, 0, z), paint=PATINA) for z in (0.25, 1.5, 2.75, 3.9)]; [k.horniron([(x, 0, 4.0), (x * 1.1, -0.05, 4.7), (x * 1.5, -0.1, 5.2)], 0.13) for x in (-0.7, 0.7)]; k.box((0.5, 0.1, 0.8), (0, -0.24, 1.3), paint=REDCLOTH); k.cyl(0.17, 0.17, 0.08, (0, -0.28, 1.8), rot=(90, 0, 0), n=8, paint=GOLD)
        k.group(m, rot=(-4, 0, s * 34)); k.group(m, loc=(s * 1.35, Y - 1.0, 0)); k.tube([(s * 1.95, Y - 0.4, 0), (s * 1.9, Y - 0.5, 4.6)], [0.26, 0.2], PATINA, n=6)
    k.lathe([(1.35, 0), (1.3, 0.35), (1.1, 0.4), (1.05, 0.8), (0.8, 0.85), (0.72, 1.15), (0.3, 1.3)], (-3.0, -2.4, 0), 14, PATINA); [k.box((0.75, 0.6, 0.08), (0.8 * (i % 3 - 1), -0.9 - 0.62 * (i // 3), 0), rot=(0, 0, k.r.uniform(-6, 6)), paint=st.foot) for i in range(9)]; k.torch(2.9, -1.6, 1.6); k.keg(3.4, -2.4, 0.42); return k

# ---- Northrend's ----
def northkeep(name, seed, snow=False):
    """The Alliance's northern keep (Valiance, Valgarde, Wintergarde): pale stone bound in heavy brown timber, an eight-sided tower under a
    blue-grey shingle cone, a gabled hall against it, and a tall open lookout over all."""
    k = Town(name, seed, NSTONE); st = k.st; m0 = k.mark(); X, Y = -1.6, 0.6
    k.drum(2.05, 1.85, 0, 3.6, 5, n=8, at=(X, Y)); k.ring(2.15, 0.0, 0.4, (X, Y), n=8, paint=st.foot)
    for i in range(8): m = k.mark(); k.box((0.26, 0.3, 4.9), (0, -2.02, 0), paint=NTIMB); k.box((0.2, 0.7, 0.2), (0, -2.2, 3.35), rot=(-38, 0, 0), paint=NTIMB); k.group(m, rot=(0, 0, 45 * i + 22.5)); k.group(m, loc=(X, Y, 0))
    k.cyl(2.3, 2.3, 0.24, (X, Y, 3.6), n=8, paint=NTIMB, rot=(0, 0, 0)); k.cyl(1.95, 1.95, 1.2, (X, Y, 3.8), n=8, paint=st.tones[2])
    for i in range(8): m = k.mark(); k.box((0.6, 0.16, 0.7), (0, -1.85, 4.05), paint=GLASSW if i in (0, 1, 7, 4) else VOID); k.box((0.08, 0.2, 0.7), (0, -1.86, 4.05), paint=NTIMB); k.group(m, rot=(0, 0, 45 * i)); k.group(m, loc=(X, Y, 0))
    k.hip(4.2, 4.2, 5.0, 2.3, NSLATE, at=(X, Y), rows=6, n=8, over=0.3, curve=0.08); k.cyl(0.07, 0.02, 0.8, (X, Y, 7.2), n=5, paint=IRON)
    # (The hall.)
    k.house(3.6, 3.0, 0, 2.5, 4, at=(2.0, 1.2), nw=5, nd=4, corners=False); [k.box((0.28, 0.28, 2.7), (x, -0.34, 0), paint=NTIMB) for x in (0.35, 1.9, 3.75)]; k.box((3.8, 0.28, 0.26), (2.0, -0.36, 2.35), paint=NTIMB); m = k.mark(); k.pitched(1.5, 2.6, 1.9, -1.95, 1.95, NSLATE, rows=5, ends=NTIMB, over=0.4, lift=0.2); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(2.0, 1.2, 0))
    m = k.mark(); k.box((1.3, 0.9, 1.0), (0, 0, 2.6), paint=WALLP); k.window(0, -0.46, 2.85, 0.6, 0.6, glass=GLASSW, frame=NTIMB); k.pitched(0.7, 3.55, 0.8, -0.7, 1.0, NSLATE, rows=3, ends=NTIMB, over=0.22); k.group(m, loc=(2.75, -0.2, 0)); k.round_door(-0.4, 0.95, 1.6, 0, x=1.1, wood=False); k.window(2.85, -0.36, 0.95, 0.6, 0.7, glass=GLASSW, frame=NTIMB)
    # (The lookout.)
    L = (1.0, 2.3); k.house(1.5, 1.5, 0, 5.0, 7, at=L, nw=2, nd=2, corners=False); [k.tube([(L[0] + sx * 0.8, L[1] + sy * 0.8, 0), (L[0] + sx * 0.7, L[1] + sy * 0.7, 7.4)], 0.13, NTIMB, n=4) for sx in (-1, 1) for sy in (-1, 1)]; k.box((2.2, 2.2, 0.2), (*L, 5.4), paint=NTIMB)
    for a in range(4): m = k.mark(); k.box((2.1, 0.1, 0.1), (0, -1.0, 6.0), paint=NTIMB); [k.box((0.1, 0.1, 0.5), (-0.8 + 0.53 * i, -1.0, 5.55), paint=NTIMB) for i in range(4)]; k.box((1.5, 0.12, 0.14), (0, -0.72, 7.2), paint=NTIMB); k.group(m, rot=(0, 0, 90 * a)); k.group(m, loc=(*L, 0))
    k.hip(1.9, 1.9, 7.4, 1.6, NSLATE, at=L, rows=4, over=0.35, curve=0.12); k.cyl(0.05, 0.02, 0.7, (*L, 8.9), n=5, paint=IRON); k.box((0.75, 0.08, 1.5), (X, Y - 2.2, 1.9), paint=BLUECLOTH); k.prism([(X - 0.24, 2.6), (X + 0.24, 2.6), (X, 3.1)], Y - 2.28, Y - 2.2, GOLD)
    k.crates([(-3.5, -2.0, 0.7, 12), (-2.8, -2.5, 0.55, -10)]); k.barrel(3.6, -1.4, 0.36)
    if snow: k.snow([(-3.6, 2.2, 0, 0.8, 0.4), (3.7, -0.5, 0, 0.5, 0.4), (2.4, -2.0, 0, 0.6, 0.22)]); k.snowcap([]) if False else None
    return k

def amberpine():
    """Amberpine Lodge: a half-timbered lodge under a swooping slate roof, its round-cornered lookout tower flaring to an open gallery beneath
    a pointed cap, a plank deck out before it."""
    k = Town('lm_pt_amberpine', 862, NSTONE); st = k.st; k.box((6.6, 3.9, 0.5), (0.3, 1.2, 0), paint=st.tones[0]); k.box((4.6, 3.0, 2.2), (1.1, 1.3, 0.4), paint=WALLP); F = -0.2
    for x in (-1.2, 0.0, 1.2, 2.3, 3.4): k.box((0.26, 0.28, 2.3), (x, F, 0.4), paint=NTIMB)
    k.box((4.9, 0.24, 0.2), (1.1, F, 2.12), paint=NTIMB); k.box((4.7, 0.26, 0.2), (1.1, F, 1.35), paint=NTIMB); m = k.mark(); k.pitched(1.55, 2.6, 2.3, -2.7, 2.7, NSLATE, rows=6, ends=NTIMB, over=0.65, lift=0.6, sag=0.35, bow=-0.25); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(1.1, 1.3, 0)); [k.window(x, F - 0.05, 1.55, 0.6, 0.6, glass=GLASSW, frame=NTIMB) for x in (1.75, 2.85)]; k.round_door(F - 0.06, 0.95, 1.35, 0.42, x=0.6, wood=False, deep=0.3); [k.box((1.2, 0.34, 0.42 - 0.13 * i), (0.6, F - 0.35 - 0.3 * i, 0), paint=st.tones[i]) for i in range(3)]
    X, Y = -2.1, 0.8; k.lathe([(1.35, 0), (1.25, 0.9), (1.05, 1.0), (0.95, 3.4), (1.15, 4.6)], (X, Y, 0), 8, WALLP); k.cyl(1.4, 1.3, 1.0, (X, Y, 0), n=8, paint=st.tones[1])
    for i in range(8): a = i / 8 * math.tau; k.tube([(X + math.cos(a) * r, Y + math.sin(a) * r, z) for r, z in ((1.42, 0), (1.12, 1.1), (1.0, 3.4), (1.25, 4.6), (1.4, 5.0))], 0.12, NTIMB, n=4); k.tube([(X + math.cos(a) * 1.3, Y + math.sin(a) * 1.3, 5.1), (X + math.cos(a) * 1.45, Y + math.sin(a) * 1.45, 6.4)], 0.09, NTIMB, n=4)
    for z, r in ((2.2, 1.1), (3.5, 1.08)): k.ring(r, z, 0.2, (X, Y), n=8, paint=NTIMB)
    k.cyl(1.6, 1.7, 0.2, (X, Y, 4.95), n=8, paint=NTIMB); k.cyl(1.62, 1.62, 0.12, (X, Y, 5.6), n=8, paint=NTIMB); k.cyl(1.5, 1.5, 0.08, (X, Y, 5.55), n=8, paint=OLDWOOD); k.ball(0.35, (X, Y, 5.4), scale=(1, 1, 1.2), paint=GLASSW, sub=1); k.hip(3.1, 3.1, 6.4, 1.5, NSLATE, at=(X, Y), rows=4, n=8, over=0.3, curve=0.25); k.cyl(0.08, 0.02, 0.8, (X, Y, 7.8), n=5, paint=IRON)
    for i in range(15): k.box((0.34, 1.7, 0.1), (-2.9 + i * 0.37, -2.6, 0.14), rot=(0, 0, k.r.uniform(-1, 1)), paint=REDPLANK if i % 2 else NTIMB)
    [k.box((0.14, 0.14, 0.7), (x, -3.45, 0), paint=NTIMB) for x in (-3.0, -1.7, 0.9, 2.4)]; k.logs(3.4, -1.9, 3, 1.3, 0.17, 10); return k

def argentstand():
    """The Argent Stand: a troll ziggurat the crusaders hold, stepped slab on slab to a spiked, flaring stone crown, faces glaring from its
    corners, a white and gold banner by the stair."""
    k = Town('lm_pt_argentstand', 863, ZULD); st = k.st; Y = 0.8; Z = 0
    for i, (w, h) in enumerate(((6.4, 0.7), (5.2, 0.9), (4.0, 0.9), (3.0, 0.8))): k.house(w, w, Z, Z + h - 0.16, 1, at=(0, Y), nw=max(3, round(w / 0.9)), nd=max(3, round(w / 0.9)), corners=False); k.box((w + 0.25, w + 0.25, 0.2), (0, Y, Z + h - 0.2), paint=st.trim); Z += h
    k.lathe([(1.15, 0), (1.0, 0.5), (0.9, 1.3), (1.15, 1.7), (1.0, 1.9)], (0, Y, Z - 0.05), 8, st.tones[0]); [k.ring(1.1, Z + z, 0.18, (0, Y), n=8) for z in (0.35, 1.05)]; T = Z + 1.7
    for i in range(8): m = k.mark(); k.prism([(-0.36, 0), (0.36, 0), (0.62, 1.5), (0.5, 1.9), (0, 1.65), (-0.5, 1.9), (-0.62, 1.5)], -0.18, 0.18, st.tones[i % 3]); k.box((0.3, 0.44, 0.7), (0, 0, 0.55), paint=st.foot); k.group(m, rot=(20, 0, 0)); k.group(m, loc=(0, -1.0, T)); k.group(m, rot=(0, 0, 45 * i)); k.group(m, loc=(0, Y, 0))
    k.cyl(1.0, 1.25, 0.4, (0, Y, T + 0.5), n=8, paint=VOID); k.cyl(0.8, 0.9, 0.1, (0, Y, T + 0.9), n=8, paint=GLASSW)
    for i in range(9): k.box((1.7, 0.36, 0.36 * (9 - i) * 0.26 * 1.1), (0, Y - 3.0 + 0.9 - i * 0.24 - 0.3, 0), paint=st.tones[i % 2])
    for s in (-1, 1): k.box((0.42, 2.6, 0.9), (s * 1.08, Y - 2.9, 0), paint=st.foot); k.box((1.1, 0.9, 1.3), (s * 2.9, -2.9, 0), paint=st.tones[1], taper=0.88); k.prism([(s * 2.9 - 0.5, 1.3), (s * 2.9 + 0.5, 1.3), (s * 2.9 + 0.75, 2.1), (s * 2.9 + 0.35, 2.8), (s * 2.9, 3.0), (s * 2.9 - 0.35, 2.8), (s * 2.9 - 0.75, 2.1)], -3.05, -2.65, st.tones[2]); [k.box((0.2, 0.12, 0.12), (s * 2.9 + q * 0.22, -3.1, 2.05), rot=(0, q * 18, 0), paint=GLASSW) for q in (-1, 1)]; k.box((0.5, 0.14, 0.2), (s * 2.9, -3.1, 1.55), paint=VOID)
    k.cyl(0.06, 0.05, 3.2, (1.75, -3.0, 0), n=5, paint=TIMBER_D); k.box((0.8, 0.07, 1.7), (1.75, -3.06, 1.35), paint=SILVB); k.cyl(0.24, 0.24, 0.08, (1.75, -3.08, 2.3), rot=(90, 0, 0), n=12, paint=GOLD); return k

def argentvanguard():
    """The Argent Vanguard's gate: a low wall bound in timber between two square towers topped with heavy posts and beams, the stair up through
    it flanked by stone piers hung with white and blue banners under a gold sun."""
    k = Town('lm_pt_argentgate', 864, ARGST); st = k.st; Y = 0.6; GT = P('#4c5a44', '#607058', 0.72, 0.3, var='#425040')
    for s in (-1, 1):
        k.house(1.9, 1.9, 0, 3.6, 5, at=(s * 3.2, Y), nw=3, nd=3, corners=False); [k.box((0.3, 0.3, 5.4), (s * 3.2 + sx * 0.92, Y + sy * 0.92, 0), paint=GT) for sx in (-1, 1) for sy in (-1, 1)]; [k.box((2.2, 0.26, 0.28), (s * 3.2, Y + q * 0.94, z), paint=GT) for q in (-1, 1) for z in (0.2, 3.5, 4.9)]; [k.box((0.26, 2.2, 0.28), (s * 3.2 + q * 0.94, Y, z), paint=GT) for q in (-1, 1) for z in (0.2, 3.5, 4.9)]
        for q in (-1, 1): k.box((0.18, 0.2, 1.5), (s * 3.2 + q * 0.42, Y - 0.98, 2.1), rot=(0, q * 36, 0), paint=GT)
        k.wall((s * 1.1, Y), (s * 2.3, Y), 0, 1.7, 3, 2, thick=0.7, top=GT); k.house(0.8, 0.9, 0, 2.6, 4, at=(s * 1.05, Y - 0.9), nw=2, nd=2, corners=False); k.box((1.0, 1.1, 0.3), (s * 1.05, Y - 0.9, 2.55), paint=st.trim)
        k.box((0.58, 0.07, 2.0), (s * 1.05, Y - 1.42, 0.45), paint=SILVB); k.box((0.18, 0.09, 1.9), (s * 1.05, Y - 1.43, 0.5), paint=BLUECLOTH); k.cyl(0.25, 0.25, 0.1, (s * 1.05, Y - 1.44, 1.75), rot=(90, 0, 0), n=12, paint=GOLD); k.box((1.5, 0.3, 0.24), (s * 2.6, Y - 2.9, 0.35), rot=(0, 0, s * 8), paint=GT); [k.box((0.2, 0.3, 0.6), (s * 2.6 + x, Y - 2.9, 0), paint=GT) for x in (-0.6, 0.6)]
    for i in range(7): k.box((1.4, 0.36, 0.17 * (7 - i)), (0, Y + 0.7 - i * 0.34, 0), paint=TIMBER_D if i % 2 else st.foot)
    k.box((1.5, 1.4, 1.19), (0, Y + 1.5, 0), paint=st.tones[1]); k.snow([(-3.9, -1.0, 0, 0.6, 0.35), (3.8, -1.2, 0, 0.6, 0.35), (-3.2, 0.6, 3.65, 0.6, 0.25), (3.2, 0.6, 3.65, 0.6, 0.25), (-1.7, 0.6, 1.8, 0.4, 0.2), (1.7, 0.6, 1.8, 0.4, 0.2)]); return k

def violetcitadel():
    """The Violet Citadel: a cluster of slender lilac shafts, lit lancets at their heads, the tallest in the middle, each under a tall violet
    spire banded with gold, a domed rotunda at their foot."""
    k = Town('lm_pt_violetcitadel', 865, VIOL); st = k.st; Y = 0.9
    def spire(x, y, r, h, roof=1.0):
        k.lathe([(r * 1.35, 0), (r * 1.1, h * 0.08), (r * 0.92, h * 0.45), (r * 0.86, h * 0.8), (r * 1.15, h * 0.87), (r * 1.15, h)], (x, y, 0), 10, st.tones[int(abs(x * 5 + h)) % 3])
        for i in range(5): m = k.mark(); k.box((r * 0.22, 0.12, h * 0.72), (0, -r * 0.98, h * 0.06), paint=st.trim); k.prism([(-r * 0.2, h * 0.885), (r * 0.2, h * 0.885), (r * 0.2, h * 0.94), (0, h * 0.975), (-r * 0.2, h * 0.94)], -r * 1.2, -r * 0.8, GLASSW); k.group(m, rot=(0, 0, 72 * i + 10)); k.group(m, loc=(x, y, 0))
        k.ring(r * 1.25, h - 0.08, 0.16, (x, y), n=10, paint=GOLD); k.lathe([(r * 1.3, 0), (r * 0.95, h * 0.05 + r * 0.5), (r * 0.45, r * 1.9 * roof), (0.02, r * 3.2 * roof)], (x, y, h + 0.05), 10, VROOF.rows[0]); k.ring(r * 0.8, h + r * 0.95, 0.09, (x, y), n=10, paint=GOLD)
    k.lathe([(3.0, 0), (2.9, 0.5), (2.5, 0.6), (2.4, 1.9), (2.65, 2.0), (2.65, 2.25)], (0, Y, 0), 18, st.tones[1]); k.ball(2.4, (0, Y, 2.2), scale=(1, 1, 0.5), paint=VROOF.rows[1], sub=3); k.ring(2.7, 2.1, 0.14, (0, Y), n=18, paint=GOLD)
    for i in range(10): m = k.mark(); k.prism([(-0.26, 0.8), (0.26, 0.8), (0.26, 1.4), (0, 1.75), (-0.26, 1.4)], -2.5, -2.2, GLASSW if i % 2 else VOID); k.group(m, rot=(0, 0, 36 * i + 18)); k.group(m, loc=(0, Y, 0))
    spire(0, Y + 0.7, 1.0, 7.0); spire(-1.5, Y + 0.4, 0.7, 5.2); spire(1.55, Y + 0.5, 0.7, 5.6); spire(-0.75, Y + 2.2, 0.55, 4.6); spire(0.95, Y + 2.2, 0.55, 4.3); spire(-3.1, Y - 0.6, 0.45, 3.2); spire(3.1, Y - 0.6, 0.45, 3.4); k.stretch(0, 1.3)
    k.prism([(-0.62, 0), (0.62, 0), (0.62, 1.4), (0, 2.2), (-0.62, 1.4)], Y - 2.75, Y - 2.2, st.trim); k.prism([(-0.42, 0), (0.42, 0), (0.42, 1.3), (0, 1.8), (-0.42, 1.3)], Y - 2.82, Y - 2.2, VOID); [k.box((2.0 - 0.0 * i, 0.4, 0.36 - 0.12 * i), (0, Y - 3.0 - 0.36 * i, 0), paint=st.tones[i]) for i in range(3)]; [k.cypress(s * 1.7, -2.6, 1.7) for s in (-1, 1)]; return k

ALL = { 'dolanaar': lambda: treetower('lm_pt_dolanaar', EVIOLET, EBARK, PINKLIT, 830), 'auberdine': lambda: twohall('lm_pt_auberdine', ETEAL, 831), 'astranaar': astranaar, 'nighthaven': lambda: twohall('lm_pt_nighthaven', EJADE, 833, wood=P('#5c5a50', '#6e6c60', 0.74, 0.3), lit=TEALLIT), 'sanctuary': sanctuary, 'nijeltower': nijel,
    'cenhold': lambda: cenarion('lm_pt_cenhold', Stone('#80707a', '#70626c', '#907e88', '#9e8c92', '#5e505a', '#42383e'), 836), 'cenrefuge': lambda: cenarion('lm_pt_cenrefuge', Stone('#5c6884', '#505c78', '#687494', '#7884a0', '#444e68', '#30384c'), 837, GLOW),
    'feathermoon': lambda: treetower('lm_pt_feathermoon', EJADE, GREYBARK, TEALLIT, 840, leaf=CROWN_G, spike=True), 'sylvanaar': lambda: treetower('lm_pt_sylvanaar', ETEAL, PALEBARK, TEALLIT, 841, leaf=Paint('#5c5434', top='#847a48', dark=0.6, blotch=0.4), spike=True), 'stonecolonnade': colonnade, 'thalanaar': thalanaar,
    'gadgetzan': lambda: goblin('lm_pt_gadgetzan', 842, SANDD, GOBST, wrench), 'everlook': lambda: goblin('lm_pt_everlook', 844, ICED, GOBST, fist), 'kthree': lambda: goblin('lm_pt_kthree', 845, ICED, GOBST, bottle), 'rocket': rocket,
    'honorhold': honorhold, 'allerian': allerian, 'telaar': telaar, 'wildhammer': wildhammer, 'northkeep': lambda: northkeep('lm_pt_northkeep', 860), 'northkeepsnow': lambda: northkeep('lm_pt_northkeepsnow', 861, True), 'amberpine': amberpine, 'argentstand': argentstand, 'argentgate': argentvanguard, 'violetcitadel': violetcitadel }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
