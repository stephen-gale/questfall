# What grows in Plaguelands: The Scarlet Enclave (homeScenery.ts), and Death's Breach, the Scourge's camp under Acherus
# (pactTowns.ts, `lm_pt_eb*`), from their WoW pictures (docs/environment.md, docs/horde-towns.md): Havenshire's tall dark
# spruces, round green trees and golden grass; the camp's blue-black tents, the great green banner on its stone dais, the runeforge's
# skull with its cold fire, blades and bones.
#
#   python scripts/blender/lm_breach.py <out dir> [name ...]
from lm_newlands import *
from lm_newlands import leaf
SPR1, SPR2 = leaf('#1c3226', '#4a7048', var='#26402e'), leaf('#223c22', '#587c40', var='#1c3020'); RND1, RND2 = leaf('#3a641e', '#84a83c', var='#2f5418'), leaf('#446c22', '#94b048', var='#375c1c')
TRUNKD = P('#4c3a2c', '#6e563e', 0.6, 0.35, var='#3e2f24'); GREYR = Paint('#5c6066', top='#8c9090', dark=0.55, blotch=0.32, var='#4c5056', smooth=True); WHEAT = P('#6c6628', '#b8a450', 0.6, 0.35, var='#7c7030'); GRN = P('#46641e', '#8ca444', 0.6, 0.35, var='#5c7024')
CLOTHB = P('#28485e', '#4c7896', 0.62, 0.3, var='#203c50'); CLOTHD = P('#1c3040', '#365670', 0.62, 0.3, var='#182a38'); SARD = P('#2c2a3c', '#4c4a64', 0.65, 0.32, var='#242232'); SARL = P('#4a4860', '#6e6c8a', 0.68, 0.28); BONED = P('#a8a490', '#dcd8c4', 0.66, 0.26, var='#949080')
STEEL = P('#6c8090', '#a8bcc8', 0.7, 0.22); GREENC = Paint('#1c5a38', top='#2f8a50', dark=0.7, blotch=0.25, glow=('#0c5028', 0.12)); GREENL = lit('#88f0a0', '#30b060', 0.4); COLD = lit('#8ce0ff', '#3098e8', 0.5, top='#d8f6ff'); DSTONE = P('#5c5c68', '#82828e', 0.62, 0.32, var='#50505c'); DIRE = P('#6e4a34', '#9c7050', 0.62, 0.32, var='#5c3c2a'); STRAPS = P('#3a2a24', '#58443a', 0.6, 0.3)

def spruce(n, seed, h, r, w, tiers, first):
    """Havenshire's: a long bare trunk, dead twigs under thin drooping skirts of needles, sky between them."""
    k = Quel(n, seed, ST); k.tube([(0, 0, -0.1), (0.1, 0, h * 0.4), (0, 0, h)], [r, r * 0.62, 0.03], TRUNKD, n=8); [k.tube([(math.cos(a) * r * 0.4, math.sin(a) * r * 0.4, r * 1.4), (math.cos(a) * r * 2, math.sin(a) * r * 2, -0.08)], [r * 0.5, 0.05], TRUNKD, n=5) for a in (0.4, 1.9, 3.2, 4.8)]
    for i in range(7): a = i * 2.4; z = h * (first - 0.14 + 0.022 * i); L = 0.9 + 0.12 * (i % 3); k.tube([(0, 0, z), (math.cos(a) * L * 0.6, math.sin(a) * L * 0.6, z + 0.05), (math.cos(a) * L, math.sin(a) * L, z - 0.25)], [0.07, 0.045, 0.01], TRUNKD, n=4)
    for j in range(tiers):
        t = j / tiers; z = h * (first + (0.96 - first) * t); R = w * (1 - 0.84 * t) * (1 + 0.16 * (j % 2)); H = h * (1 - first) / tiers * 1.25
        k.lathe([(R, z - 0.55), (R * 0.6, z + H * 0.12), (0.05, z + H * 0.85)], (0.14 * math.sin(j * 2.2), 0.14 * math.cos(j * 1.7), 0), 12, (SPR1, SPR2)[j % 2], wob=lambda i, q, v, z=z: (q * (1.22 if i % 2 else 0.66) * (1 + 0.12 * math.sin(i * 1.7 + z)), v - (0.5 if i % 2 and v < z else 0)), turn=j * 0.5)
    return k
def ft_haven_a(n): return spruce(n, 760, 11.2, 0.42, 2.0, 7, 0.34)
def ft_haven_b(n): return spruce(n, 761, 8.0, 0.32, 1.7, 6, 0.26)
def ft_haven_c(n):
    """The round green trees by the farms and in the town."""
    k = Quel(n, 762, ST); trunk(k, [(0, 0, -0.1), (0.12, 0, 1.3), (-0.05, 0, 2.9)], [0.5, 0.32, 0.26], TRUNKD, 5); A = ((1.35, 0.1, 3.9, 1.15), (-1.3, 0.35, 4.1, 1.2), (0.1, -1.15, 4.2, 1.1), (0.0, 1.15, 4.4, 1.1), (0.05, 0.05, 5.2, 1.45))
    [k.tube([(0, 0, 2.3), (x * 0.5, y * 0.5, 3.1), (x * 0.9, y * 0.9, z)], [0.2, 0.14, 0.04], TRUNKD, n=5) for x, y, z, r in A]; crown(k, A, (RND1, RND2), 0.78); return k
def frock_haven(n): return humps(n, 763, GREYR, ((0, 0, 1.5, 2.9), (1.4, 0.3, 1.0, 2.0), (-1.35, 0.3, 1.0, 1.5), (0.2, -1.05, 0.8, 1.0)))
def frock_havenlow(n): return humps(n, 764, GREYR, ((0, 0, 1.0, 1.05), (1.0, 0.3, 0.6, 0.65), (-0.8, 0.45, 0.55, 0.5)))
def fd_havengrass(n): return weed(n, 765, WHEAT, 0.72, 14)
def fd_havenweed(n): return weed(n, 766, GRN, 0.66, 13)
def fd_havenbloom(n): return weed(n, 767, GRN, 0.68, 9, flowers=(P('#c85a18', '#f09840'), P('#d8a020', '#f8d860')))

def fd_saronite(n):
    """The gargoyles' saronite arrows, stood in the ground where they fell ("Tonight We Dine In Havenshire")."""
    k = Quel(n, 768, ST)
    for x, y, a, l, h in ((0, 0, 0.3, 0.12, 1.15), (0.3, 0.12, 1.6, 0.3, 1.0), (-0.28, 0.16, 3.4, 0.34, 0.95), (0.08, -0.28, 4.9, 0.28, 1.05)):
        tx, ty = x + math.cos(a) * l, y + math.sin(a) * l; at = lambda t: (x + (tx - x) * t, y + (ty - y) * t, h * t)
        k.tube([at(-0.05), at(1)], 0.032, SARD, n=5); k.tube([at(0.0), at(0.2)], [0.085, 0.03], COLD, n=4)
        for q in range(3): b = a + q * math.tau / 3; k.tube([at(0.68), tuple(p + d for p, d in zip(at(0.8), (math.cos(b) * 0.1, math.sin(b) * 0.1, 0.03))), at(0.99)], [0.012, 0.04, 0.012], STEEL, n=4)
    k.ball(0.2, (0, 0, -0.06), scale=(2, 1.8, 0.6), paint=DSTONE, sub=1); return k

# ---- Death's Breach ----
def blade(k, a, b, w=0.2, paint=STEEL): k.tube([a, tuple((p + q) / 2 for p, q in zip(a, b)), b], [w * 0.7, w, 0.02], paint, n=4)
def skull(k, x, y, z, s=1.0, turn=0.0, eyes=COLD, paint=BONED, horns=False):
    m = k.mark(); k.ball(0.5, (0, 0, 0.55), scale=(0.92, 1, 0.9), paint=paint, sub=2); k.box((0.56, 0.5, 0.34), (0, -0.2, 0.0), paint=paint, taper=1.2); [k.ball(0.13, (q * 0.2, -0.43, 0.55), scale=(1.15, 0.6, 1), paint=eyes, sub=1) for q in (-1, 1)]; k.prism([(-0.06, 0.28), (0.06, 0.28), (0, 0.42)], -0.52, -0.4, VOIDP)
    [k.box((0.03, 0.05, 0.14), (-0.18 + 0.09 * i, -0.46, 0.06), paint=VOIDP) for i in range(5)]
    if horns: [k.tube(spline([(q * 0.38, 0, 0.8), (q * 0.85, 0.05, 1.0), (q * 1.0, -0.1, 1.6)], 3), [0.16, 0.11, 0.02], paint, n=6) for q in (-1, 1)]
    k.group(m, rot=(0, 0, turn), scale=s); k.group(m, loc=(x, y, z))
def emblem(k, x, y, z, s, paint=GREENL):
    """A skull painted on cloth: flat, its eyes and teeth dark."""
    k.ball(0.5 * s, (x, y, z + 0.5 * s), scale=(0.92, 0.12, 0.85), paint=paint, sub=2); k.box((0.5 * s, 0.1 * s, 0.32 * s), (x, y, z - 0.08 * s), paint=paint); [k.ball(0.14 * s, (x + q * 0.2 * s, y - 0.06 * s, z + 0.45 * s), scale=(1.1, 0.4, 0.9), paint=VOIDP, sub=1) for q in (-1, 1)]; [k.box((0.03 * s, 0.05 * s, 0.2 * s), (x + q * 0.1 * s, y - 0.06 * s, z - 0.06 * s), paint=VOIDP) for q in (-1, 0, 1)]
VOIDP = Paint('#0c0a10', dark=1.0)
def camptent(n, seed, r, h, tall=False):
    """A blue-black tent on crossed poles: steep panels hung from a peak, their hems torn, a slit of a door."""
    k = Quel(n, seed, ST); N = 8
    for i in range(N):
        a0, a1 = [(i + e) / N * math.tau + math.pi / 8 - math.pi / 2 for e in (0, 1)]; am = (a0 + a1) / 2
        if i == N - 1 and False: continue
        pts = [(r, 0.12), (r * 0.96, h * 0.34), (r * 0.52, h * 0.66), (0.16, h)]; v = [(math.cos(a) * q * (0.93 if a == am else 1), math.sin(a) * q * (0.93 if a == am else 1), z + (0.16 if a == am and z < 0.2 else 0)) for q, z in pts for a in (a0, am, a1)]
        f = [[j * 3 + e, j * 3 + e + 1, j * 3 + e + 4, j * 3 + e + 3] for j in range(3) for e in (0, 1)]; c0 = len(v); v += [(x * 0.95, y * 0.95, z - 0.03) for x, y, z in v]; f += [[c0 + q for q in reversed(g)] for g in f]; k.mesh(v, f, CLOTHB if i % 2 else CLOTHD)
        k.tube([(math.cos(a0) * r * 1.03, math.sin(a0) * r * 1.03, 0), (math.cos(a0) * r * 0.99, math.sin(a0) * r * 0.99, h * 0.34), (math.cos(a0) * r * 0.55, math.sin(a0) * r * 0.55, h * 0.67), (math.cos(a0 + math.pi) * 0.28, math.sin(a0 + math.pi) * 0.28, h * 1.12)], [0.1, 0.09, 0.07, 0.03], SARL if i % 2 else BONED, n=5)
    k.lathe([(r * 1.0, h * 0.33), (r * 1.05, h * 0.37), (r * 0.94, h * 0.41)], (0, 0, 0), N, STEEL, turn=-0.5)
    k.prism([(-0.55, 0), (0.55, 0), (0.4, h * 0.36), (0, h * 0.46), (-0.4, h * 0.36)], -r * 1.02, -r * 0.9, VOIDP); [k.prism([(q * 0.95, 0), (q * 0.5, 0.05), (q * 0.12, h * 0.46), (q * 0.42, h * 0.44)][::q], -r * 1.1, -r * 1.0, CLOTHB) for q in (-1, 1)]; skull(k, 0, -r * 0.97, h * 0.47, 0.5)
    if tall: [blade(k, (q * r * 0.95, -r * 0.5, h * 0.36), (q * r * 1.35, -r * 0.75, h * 0.72), 0.16) for q in (-1, 1)]; k.cyl(0.3, 0.05, 0.6, (0, 0, h * 0.97), n=6, paint=STEEL)
    return k
def ebtent(n): return camptent(n, 770, 2.05, 4.6, True)
def ebtent2(n): return camptent(n, 771, 1.75, 3.5)
def ebdais(n):
    """The dais: two rings of carved dark stone, steps up the front, and Death's own banner, green and torn, on a spine with a scythe for its yard."""
    k = Quel(n, 772, ST); k.lathe([(3.0, 0), (3.1, 0.1), (2.95, 0.42), (3.05, 0.55), (2.5, 0.56)], (0, 0.3, 0), 16, DSTONE); k.lathe([(2.35, 0.5), (2.4, 0.95), (2.5, 1.06), (0.05, 1.08)], (0, 0.3, 0), 16, SARL)
    for i in range(16):
        a = (i + 0.5) / 16 * math.tau
        if abs(a - math.pi * 1.5) > 0.5: m = k.mark(); k.box((0.72, 0.14, 0.26), (0, -2.98, 0.15), paint=SARD); k.ball(0.09, (0, -3.05, 0.28), paint=COLD if i % 4 == 0 else BONED, sub=1); k.group(m, rot=(0, 0, math.degrees(a) + 90)); k.group(m, loc=(0, 0.3, 0))
    [k.box((1.7, 0.5, 0.27 * (i + 1)), (0, -3.25 + 0.42 * i, 0), paint=DSTONE if i % 2 else SARL) for i in range(4)]
    Y = 0.9; k.tube([(0, Y, 0.9), (0.05, Y, 3.6), (0, Y, 7.0)], [0.26, 0.2, 0.14], BONED, n=8); [k.ball(0.27, (0, Y, z), scale=(1.2, 1, 0.55), paint=BONED, sub=1) for z in (1.5, 2.4, 3.3, 4.2, 5.1)]; k.lathe([(0.62, 0), (0.5, 0.3), (0.3, 0.55)], (0, Y, 1.05), 8, SARD)
    k.tube(spline([(-2.5, Y - 0.1, 5.5), (-1.5, Y - 0.1, 6.35), (0, Y - 0.1, 6.6), (1.5, Y - 0.1, 6.35), (2.5, Y - 0.1, 5.5)], 4), [0.02, 0.2, 0.3, 0.2, 0.02], STEEL, n=4); k.tube([(-1.7, Y - 0.2, 6.05), (1.7, Y - 0.2, 6.05)], 0.08, STRAPS, n=5)
    NX = 8; v = []; f = []
    for j, z in enumerate((6.05, 5.2, 4.2, 3.2, 2.35)):
        for i in range(NX + 1): x = -1.45 + 2.9 * i / NX; v.append((x * (1 + 0.03 * j), Y - 0.32 - 0.14 * math.sin(i * 1.4 + j * 0.8) * (0.3 + 0.2 * j), z - (0.34 * (i % 3) / 2 if j == 4 else 0) - (0.08 * math.sin(i / NX * math.pi) if j == 0 else 0)))
    M = NX + 1; f = [[j * M + i, j * M + i + 1, j * M + M + i + 1, j * M + M + i] for j in range(4) for i in range(NX)]; c0 = len(v); v += [(x, y + 0.05, z) for x, y, z in v]; f += [[c0 + q for q in reversed(g)] for g in f]; k.mesh(v, f, GREENC)
    emblem(k, 0, Y - 0.6, 4.35, 0.95); [k.tube([(q * 0.2, Y - 0.6, 4.3), (q * 0.75, Y - 0.6, 3.6)], [0.07, 0.03], GREENL, n=4) for q in (-1, 1)]; k.tube([(0, Y - 0.62, 4.35), (0, Y - 0.62, 3.0)], [0.08, 0.02], GREENL, n=4)
    for q in (-1, 1): [(k.tube([(q * x, Y - 0.12, z), (q * x, Y - 0.12, z - 0.6)], 0.025, STRAPS, n=3), k.ball(0.13, (q * x, Y - 0.12, z - 0.7), scale=(0.9, 0.9, 1.2), paint=BONED, sub=1)) for x, z in ((1.75, 6.1), (2.1, 5.8))]; brazier(k, q * 1.75, -1.35, 1.0, 0.8)
    return k
def brazier(k, x, y, z, s):
    """Cold blue fire in a bowl held by blades."""
    m = k.mark(); k.lathe([(0.3, 0), (0.14, 0.2), (0.12, 0.6), (0.5, 0.85), (0.56, 1.0), (0.46, 1.0), (0.4, 0.9)], (0, 0, 0), 10, SARD); k.cyl(0.44, 0.44, 0.03, (0, 0, 0.92), n=10, paint=COLD)
    for i in range(4): a = i / 4 * math.tau + 0.78; c, q = math.cos(a), math.sin(a); k.tube([(c * 0.3, q * 0.3, 0.5), (c * 0.72, q * 0.72, 0.85), (c * 0.72, q * 0.72, 1.35)], [0.07, 0.09, 0.01], STEEL, n=4)
    for i, (dx, dy, h) in enumerate(((0, 0, 0.95), (0.18, 0.08, 0.6), (-0.16, 0.1, 0.65), (0.02, -0.18, 0.55))): k.tube(spline([(dx, dy, 0.9), (dx * 1.3 + 0.05, dy, 0.9 + h * 0.5), (dx * 0.5, dy, 0.9 + h)], 2), [0.17, 0.13, 0.01], COLD, n=5)
    k.group(m, scale=s); k.group(m, loc=(x, y, z))
def ebfire(n):
    """What the camp stands round: a great shallow bowl of cold fire between two curved horns."""
    k = Quel(n, 773, ST); k.lathe([(1.5, 0), (1.52, 0.18), (1.25, 0.24)], (0, 0, 0), 14, DSTONE); k.lathe([(0.75, 0.2), (0.5, 0.45), (1.15, 0.95), (1.35, 1.25), (1.2, 1.27), (1.0, 1.08)], (0, 0, 0), 14, SARD); k.cyl(1.08, 1.08, 0.03, (0, 0, 1.1), n=14, paint=COLD)
    for q in (-1, 1): k.tube(spline([(q * 0.6, 0, 0.55), (q * 1.6, 0, 0.8), (q * 2.0, 0, 1.6), (q * 1.75, 0, 2.6)], 4), [0.24, 0.26, 0.18, 0.02], BONED, n=6)
    for i in range(7): a = i * 2.4; r = 0.0 if i == 0 else 0.5; h = 1.7 if i == 0 else 0.9 + 0.14 * (i % 3); x, y = math.cos(a) * r, math.sin(a) * r; k.tube(spline([(x, y, 1.05), (x * 1.2 + 0.08, y * 1.2, 1.05 + h * 0.5), (x * 0.5, y * 0.5, 1.05 + h)], 2), [0.3, 0.22, 0.01], COLD, n=6)
    [skull(k, math.cos(a) * 1.3, math.sin(a) * 1.3, 0.2, 0.42, math.degrees(a) + 90) for a in (-2.2, -0.95, 0.6, 2.4)]; return k
def ebforge(n):
    """A runeforge: a rust-brown skull the height of two men, its jaw a hearth of cold fire, chimneys behind, and the anvil."""
    k = Quel(n, 774, ST); k.lathe([(2.6, 0), (2.7, 0.2), (2.4, 0.34), (0.1, 0.36)], (0, 0.2, 0), 12, DSTONE); k.lathe([(1.7, 0.3), (1.45, 1.2), (1.55, 2.6), (1.2, 3.1)], (0, 0.5, 0), 10, SARD); k.prism([(-0.78, 0.55), (0.78, 0.55), (0.72, 2.1), (-0.72, 2.1)], -1.1, -0.8, COLD); [k.box((0.16, 0.3, 1.6), (q * 0.36, -1.2, 0.55), paint=SARD) for q in (-1, 0, 1)]
    for q in (-1, 1): k.box((0.46, 0.8, 1.9), (q * 1.05, -1.0, 0.4), paint=DIRE, taper=0.85)
    m = k.mark(); k.ball(1.35, (0, 0, 0.75), scale=(1.12, 0.95, 0.88), paint=DIRE, sub=3); k.box((2.3, 0.7, 0.36), (0, -0.85, 0.62), paint=DIRE, taper=0.9); [k.ball(0.34, (q * 0.52, -1.12, 0.5), scale=(1.1, 0.6, 0.7), paint=lit('#ff7a40', '#e03010', 0.55), sub=2) for q in (-1, 1)]; k.prism([(-0.14, 0), (0.14, 0), (0, 0.32)], -1.3, -1.0, VOIDP)
    [k.tube([(-0.7 + 0.28 * i, -1.12, 0.0), (-0.7 + 0.28 * i, -1.2, -0.42)], [0.13, 0.02], BONED, n=5) for i in range(6)]; k.group(m, loc=(0, 0.1, 2.35))
    k.tube([(math.cos(a) * 1.25, -0.95 + math.sin(a) * 0.72, 0.52) for a in [math.pi * (1 + i / 8) for i in range(9)]], 0.26, DIRE, n=6); [k.tube([(-0.9 + 0.36 * i, -1.45, 0.65), (-0.9 + 0.36 * i, -1.55, 1.05)], [0.12, 0.02], BONED, n=5) for i in range(6)]
    for q in (-1, 1): k.tube(spline([(q * 1.3, 0.2, 3.6), (q * 2.2, 0.1, 4.0), (q * 2.5, -0.5, 5.0)], 3), [0.36, 0.26, 0.02], BONED, n=7); k.tube([(q * 1.5, 1.1, 0.3), (q * 1.6, 1.2, 2.8), (q * 1.2, 1.1, 4.6)], [0.4, 0.34, 0.26], SARL, n=8); k.tube([(q * 2.35, -1.2, 0), (q * 2.35, -1.2, 2.0)], 0.07, SARD, n=5); blade(k, (q * 2.35, -1.25, 1.9), (q * 1.6, -1.35, 2.5), 0.17); blade(k, (q * 2.35, -1.25, 1.9), (q * 2.9, -1.35, 1.2), 0.14)
    k.box((0.5, 0.42, 0.4), (1.3, -2.35, 0.0), paint=SARD, taper=0.75); k.box((0.95, 0.4, 0.24), (1.3, -2.35, 0.4), paint=STEEL); return k
def ebstall(n):
    """A quartermaster's bench under a torn awning, runed blades laid out on it."""
    k = Quel(n, 775, ST); k.box((2.7, 1.0, 0.8), (0, -0.2, 0), paint=SARD); k.box((2.9, 1.2, 0.12), (0, -0.2, 0.8), paint=SARL); [k.tube(spline([(q * 1.45, y, 0), (q * 1.5, y, 1.5), (q * 1.4, y - 0.1, 2.6)], 3), [0.1, 0.08, 0.03], BONED, n=5) for q in (-1, 1) for y in (0.75, -1.0)]
    N = 8; rows = [(0.85, 2.5), (0.0, 2.6), (-0.8, 2.2), (-1.4, 1.85)]; v = [(-1.6 + 3.2 * i / N, y, z - 0.12 * math.sin(i / N * math.pi) - (0.22 * (i % 2) if j == 3 else 0)) for j, (y, z) in enumerate(rows) for i in range(N + 1)]; M = N + 1; f = [[j * M + i, j * M + i + 1, j * M + M + i + 1, j * M + M + i] for j in range(3) for i in range(N)]; c0 = len(v); v += [(x, y, z - 0.05) for x, y, z in v]; f += [[c0 + q for q in reversed(g)] for g in f]; k.mesh(v, f, CLOTHB)
    for i in range(3): x = -0.9 + 0.6 * i; k.box((0.13, 0.75, 0.05), (x, -0.25, 0.93), rot=(0, 0, 8), paint=STEEL); k.box((0.05, 0.5, 0.03), (x, -0.3, 0.98), rot=(0, 0, 8), paint=COLD); k.box((0.34, 0.08, 0.08), (x + 0.03, 0.1, 0.93), rot=(0, 0, 8), paint=SARL)
    skull(k, 1.0, -0.25, 0.9, 0.42); return k
def ebflag(n):
    k = Quel(n, 776, ST); k.tube([(0, 0, 0), (0.03, 0, 3.4)], [0.11, 0.07], SARD, n=6); k.tube(spline([(-0.85, -0.05, 2.7), (-0.4, -0.05, 3.15), (0.4, -0.05, 3.15), (0.85, -0.05, 2.7)], 3), [0.02, 0.1, 0.1, 0.02], STEEL, n=4); k.prism([(-0.42, 1.55), (-0.2, 1.25), (0, 1.5), (0.22, 1.2), (0.42, 1.5), (0.42, 3.02), (-0.42, 3.02)], -0.16, -0.1, CLOTHB)
    emblem(k, 0, -0.18, 2.15, 0.5); k.lathe([(0.34, 0), (0.26, 0.2), (0.12, 0.3)], (0, 0, 0), 7, DSTONE); return k
def ebrack(n):
    """Blades leant on a rack, points up."""
    k = Quel(n, 777, ST); [k.tube([(q * 0.9, 0.2, 0), (q * 0.9, 0.05, 1.25)], 0.08, SARD, n=5) for q in (-1, 1)]; k.tube([(-1.05, 0.05, 1.1), (1.05, 0.05, 1.1)], 0.07, SARD, n=5)
    for i, h in enumerate((1.9, 2.2, 1.8)): x = -0.6 + 0.6 * i; k.box((0.15, 0.06, h - 0.55), (x, -0.12, 0.5), rot=(-8, 0, 0), paint=STEEL, taper=0.7); k.box((0.05, 0.09, h * 0.42), (x, -0.14, 0.6), rot=(-8, 0, 0), paint=COLD); k.box((0.4, 0.1, 0.09), (x, -0.2, 0.45), paint=SARL); k.tube([(x, -0.2, 0.05), (x, -0.18, 0.48)], 0.045, STRAPS, n=5)
    return k
def ebribs(n):
    """Something's ribs, standing out of the ground."""
    k = Quel(n, 778, ST); k.tube(spline([(-1.5, 0, 0.12), (0, 0.05, 0.3), (1.5, 0, 0.1)], 4), [0.1, 0.2, 0.08], BONED, n=6)
    for i in range(4): x = -0.95 + 0.62 * i; H = 1.25 - 0.18 * abs(i - 1.4); [k.tube(spline([(x, 0, 0.25), (x + 0.05, q * 0.62, 0.6), (x + 0.1, q * 0.55, H), (x + 0.1, q * 0.22, H + 0.28)], 3), [0.11, 0.1, 0.07, 0.01], BONED, n=5) for q in (-1, 1)]
    skull(k, 1.85, -0.1, 0.0, 0.62, 70, eyes=VOIDP); return k
def ebtorch(n): k = Quel(n, 779, ST); brazier(k, 0, 0, 0, 1.25); return k
def ebcage(n):
    """An iron cage with nobody left in it."""
    k = Quel(n, 780, ST); k.cyl(0.72, 0.72, 0.12, (0, 0, 0), n=10, paint=SARD); [k.tube([(math.cos(a) * 0.65, math.sin(a) * 0.65, 0.1), (math.cos(a) * 0.68, math.sin(a) * 0.68, 1.4), (math.cos(a) * 0.1, math.sin(a) * 0.1, 1.95)], 0.045, STEEL, n=4) for a in [i / 9 * math.tau for i in range(9)]]; k.tube([(math.cos(a) * 0.7, math.sin(a) * 0.7, 0.85) for a in [i / 12 * math.tau for i in range(13)]], 0.05, STEEL, n=4); k.ball(0.14, (0, 0, 2.0), paint=SARL, sub=1); skull(k, 0.1, 0.0, 0.1, 0.45, 20, eyes=VOIDP); return k

if __name__ == '__main__':
    A = sys.argv[1:]; G = dict(grow=(ft_haven_a, ft_haven_b, ft_haven_c, frock_haven, frock_havenlow, fd_havengrass, fd_havenweed, fd_havenbloom, fd_saronite), town=(ebtent, ebtent2, ebdais, ebfire, ebforge, ebstall, ebflag, ebrack, ebribs, ebtorch, ebcage))
    for fs, pre in ((G['grow'], 'lm_'), (G['town'], 'lm_pt_')):
        for f in fs:
            if not A[1:] or f.__name__ in A[1:]: f(pre + f.__name__).export(A[0])
