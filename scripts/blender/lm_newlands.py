# What grows and lies in the country round Silvermoon and on the draenei's isles (homeScenery.ts), from the pictures of each WoW zone
# (docs/environment.md): Eversong's great cream trunks under gold, its red and rose trees and tan boulders; the Ghostlands' bone-pale
# dead trees, teal weed and blue rock; the Dead Scar's char and bones; Azuremyst's towering blue firs, rose trees, tall teal weed and
# violet crystal; Bloodmyst's firs with the crimson in them, gold weed and red crystal in its dark cradle.
#
#   python scripts/blender/lm_newlands.py <out dir> [name ...]
from quelkit import *
from lm_eversong import PALEBARK, curltree
from lm_ghostlands import paletree, webs, capshrooms, ASH, BLUEROCK, LEAFG
from lm_azuremyst import pinktree, boughs, crystals, orchid, FIR, FIRL, PINKL, SEAROCK, STR, HW, HG, scrap
ST = Stone('#b8a486', '#ac9878', '#c6b294', '#d2bc9a', '#8e765e', '#6e5a48')
def leaf(a, b, **k): return Paint(a, top=b, dark=0.55, blotch=0.42, smooth=True, **k)
GOLD1, GOLD2 = leaf('#a8761a', '#ecc040', var='#c08a20'), leaf('#b88420', '#f4d050', var='#a07018')
RED1, RED2 = leaf('#8c2c14', '#dc5c28', var='#a83c1c'), leaf('#a04a14', '#f08c30', var='#8c3414'); ROSE = leaf('#8a1c48', '#d44c80', var='#a42c5c')
TAN = Paint('#8c7a62', top='#c4b090', dark=0.55, blotch=0.3, var='#7c6c58', smooth=True); BLADE = P('#5c7424', '#a8ac3c', 0.6, 0.35, var='#8c8a30'); TEAL = P('#1c5450', '#48989c', 0.55, 0.35, var='#285c6c'); LUSH = P('#1c5a48', '#58a878', 0.55, 0.35, var='#20605c'); AMBER = P('#a86014', '#eca830', 0.6, 0.35, var='#c47820')
CHARB = P('#1c1614', '#40342c', 0.6, 0.4); SCARR = Paint('#2e2620', top='#54463a', dark=0.55, blotch=0.4, var='#241c18', smooth=True); BONEP = P('#a09478', '#d8d0b4', 0.65, 0.3); MAROON = Paint('#3a2430', top='#6a4450', dark=0.55, blotch=0.35, var='#30202c', smooth=True)
CRIMSON = leaf('#4a1020', '#9c2c38', var='#5c1828'); REDC = lit('#ff4838', '#d02018', 0.42, top='#ff8a70'); MAG = P('#a02c80', '#e868b8', 0.7, 0.3); BLUEF = P('#3c58c0', '#88a0f0', 0.7, 0.3)

def crown(k, spots, paints, flat=0.62): [k.ball(r, (x, y, z), scale=(1.1, 1.05, flat), paint=paints[i % len(paints)], sub=2, jitter=r * 0.2) for i, (x, y, z, r) in enumerate(spots)]
def trunk(k, pts, r, paint=PALEBARK, roots=5):
    k.tube(spline(pts, 3), r, paint, n=9)
    for i in range(roots): a = i / roots * math.tau + 0.4; c, s = math.cos(a), math.sin(a); k.tube(spline([(c * r[0] * 0.3, s * r[0] * 0.3, r[0] * 1.5), (c * r[0] * 1.15, s * r[0] * 1.15, r[0] * 0.5), (c * r[0] * 2.0, s * r[0] * 2.0, -0.12)], 2), [r[0] * 0.5, r[0] * 0.34, 0.06], paint, n=6)

def ft_ever_a(n):
    """Eversong's great tree: a smooth pale trunk swelling to its roots, a few bare arms, gold in broad separate clouds."""
    k = Quel(n, 701, ST); trunk(k, [(0, 0, -0.1), (0.15, 0, 1.8), (-0.15, 0.1, 3.8), (0.1, 0.1, 5.4)], [0.85, 0.52, 0.42, 0.34])
    A = ((2.3, 0.3, 5.6, 1.5), (-2.2, 0.5, 6.1, 1.55), (0.5, -1.8, 6.4, 1.4), (-0.4, 1.9, 6.7, 1.4), (0.2, 0.1, 7.4, 1.9)); [k.tube(spline([(0, 0.05, 3.6 + 0.3 * i), (x * 0.5, y * 0.5, z - 1.2), (x * 0.9, y * 0.9, z - 0.3)], 2), [0.25, 0.17, 0.05], PALEBARK, n=6) for i, (x, y, z, r) in enumerate(A)]
    crown(k, A, (GOLD1, GOLD2)); return k
def ft_ever_b(n):
    """A younger one, leaning, forked low."""
    k = Quel(n, 702, ST); trunk(k, [(0, 0, -0.1), (-0.3, 0, 1.2), (0.1, 0, 2.6)], [0.56, 0.36, 0.3], roots=4); A = ((1.5, 0.2, 4.6, 1.3), (-1.3, 0.3, 4.9, 1.35), (0.2, -0.4, 5.7, 1.4)); [k.tube(spline([(0.1, 0, 2.4), (x * 0.4, y * 0.5, 3.4), (x * 0.9, y, z - 0.3)], 2), [0.24, 0.17, 0.05], PALEBARK, n=6) for x, y, z, r in A]; crown(k, A, (GOLD2, GOLD1)); return k
def low(n, seed, paints):
    k = Quel(n, seed, ST); trunk(k, [(0, 0, -0.1), (0.2, 0, 0.8), (0, 0, 1.6)], [0.34, 0.22, 0.18], roots=4); A = ((0.95, 0.1, 2.5, 0.85), (-0.9, 0.25, 2.7, 0.9), (0.1, -0.7, 2.9, 0.8), (0.05, 0.3, 3.4, 0.95)); [k.tube([(0, 0, 1.4), (x * 0.5, y * 0.5, 2.0), (x * 0.9, y * 0.9, z)], [0.14, 0.1, 0.03], PALEBARK, n=5) for x, y, z, r in A]; crown(k, A, paints, 0.75); return k
def ft_everred(n): return low(n, 703, (RED1, RED2))
def ft_everrose(n): return low(n, 704, (ROSE, RED1))
def ft_everfir(n):
    """The dark firs of the Amani's country and the lake's east shore."""
    k = Quel(n, 705, ST); D = leaf('#1e3420', '#4c6c34', var='#2a4424'); k.tube([(0, 0, -0.1), (0.08, 0, 4), (0, 0, 8.2)], [0.42, 0.28, 0.04], P('#4c3828', '#6c523a', 0.6, 0.35), n=8)
    for j in range(6): z = 1.7 + j * 1.05; R = 2.1 * (1 - j / 7.2); k.lathe([(R, z - 0.4), (R * 0.6, z + 0.45), (0.05, z + 1.75)], (0, 0, 0), 14, D, wob=lambda i, q, w, z=z: (q * (1.12 if i % 2 else 0.84), w - (0.32 if i % 2 and w < z else 0)), turn=j * 0.5)
    return k
def humps(n, seed, paint, spots, top=None):
    k = Quel(n, seed, ST)
    for x, y, r, h in spots: k.lathe([(r * 1.12, -0.3), (r * 1.05, h * 0.35), (r * 0.86, h * 0.72), (r * 0.5, h * 0.94), (0.02, h)], (x, y, 0), 11, paint, wob=lambda i, q, z, r=r: (q * (1 + 0.09 * math.sin(i * 2.1 + r * 9) + 0.05 * math.sin(i * 3.7 + z)), z))
    return k
def frock_ever(n): return humps(n, 706, TAN, ((0, 0, 1.25, 4.6), (1.25, 0.35, 0.95, 3.2), (-1.15, 0.2, 0.9, 3.7), (0.3, -0.95, 0.75, 1.9)))   # (Tall smooth thumbs of tan rock.)
def frock_everlow(n): return humps(n, 707, TAN, ((0, 0, 1.05, 1.15), (1.1, 0.3, 0.65, 0.75), (-0.8, 0.5, 0.6, 0.6)))
def weed(n, seed, paint, h=0.9, m=8, wide=0.055, lean=0.5, flowers=None):
    k = Quel(n, seed, ST)
    for i in range(m):
        a = i * 2.399; c, s = math.cos(a), math.sin(a); R = 0.12 + 0.07 * (i % 4); H = h * (0.75 + 0.11 * (i % 4)); v = [(c * q - s * w, s * q + c * w, z) for q, z, t in ((R, 0, 0.7), (R + lean * 0.3, H * 0.6, 1), (R + lean * 0.75, H * 0.95, 0.75)) for w in (-t * wide, t * wide)] + [(c * (R + lean), s * (R + lean), H * 0.8)]
        f = [[0, 1, 3, 2], [2, 3, 5, 4], [4, 5, 6]]; k.mesh(v + [(x + c * 0.02, y + s * 0.02, z - 0.01) for x, y, z in v], f + [[q + 7 for q in reversed(g)] for g in f], paint)
        if flowers and i % 2: k.ball(0.11, (c * (R + 0.1), s * (R + 0.1), H * 1.06), scale=(1, 1, 0.8), paint=flowers[i // 2 % len(flowers)], sub=1)
    return k
def fd_evergrass(n): return weed(n, 708, BLADE, 0.62, 13)
def fd_everbloom(n): return weed(n, 709, BLADE, 0.7, 9, flowers=(P('#c02838', '#f06858'), P('#d8a020', '#f8d860')))
def fd_everpetals(n):
    """Leaves come down under the trees."""
    k = Quel(n, 710, ST)
    for i in range(22): a = i * 2.399; q = 1.25 * math.sqrt((i + 0.5) / 22); X, Y = math.cos(a) * q, math.sin(a) * q; u = a * 1.7; k.mesh([(X + math.cos(u) * 0.13, Y + math.sin(u) * 0.13, 0.05), (X - math.sin(u) * 0.06, Y + math.cos(u) * 0.06, 0.09), (X - math.cos(u) * 0.13, Y - math.sin(u) * 0.13, 0.04), (X + math.sin(u) * 0.06, Y - math.cos(u) * 0.06, 0.05)], [[0, 1, 2, 3]], (GOLD2, RED2, GOLD1)[i % 3])
    return k
def everlamp(n): k = Quel(n, 711, ST); k.crook(0, 0, 1.15, -90); return k
def ghostlamp(n): k = Quel(n, 712, ST); k.crook(0, 0, 1.15, -90, GHOST); return k
def rail(n, seed, T): k = Quel(n, seed, ST); k.rails([(-1.95, 0), (0, 0), (1.95, 0)], T, 0.8); return k
def everrail(n): return rail(n, 713, LIVE)

# ---- the Dead Scar ----
def ft_scar(n):
    """A tree the Scourge walked past: a burnt spike and broken arms."""
    k = Quel(n, 720, ST); k.tube(spline([(0, 0, -0.1), (0.2, 0, 1.6), (-0.15, 0.1, 3.2), (0.1, 0, 4.8)], 3), [0.55, 0.36, 0.26, 0.05], CHARB, n=8)
    for a, z, L in ((0.3, 2.0, 1.3), (2.5, 2.7, 1.5), (4.4, 3.3, 1.1), (1.5, 3.8, 0.8)): c, s = math.cos(a), math.sin(a); k.tube([(0, 0, z), (c * L * 0.5, s * L * 0.5, z + 0.45), (c * L, s * L, z + 0.35), (c * L * 1.2, s * L * 1.2, z + 0.9)], [0.19, 0.13, 0.08, 0.01], CHARB, n=5)
    [k.tube([(math.cos(a) * 0.2, math.sin(a) * 0.2, 0.5), (math.cos(a) * 1.0, math.sin(a) * 1.0, -0.05)], [0.24, 0.04], CHARB, n=5) for a in (0.7, 2.6, 4.7)]; return k
def frock_scar(n): return humps(n, 721, SCARR, ((0, 0, 1.1, 2.6), (1.0, 0.4, 0.8, 1.7), (-1.0, 0.1, 0.75, 1.2)))
def fd_scarbones(n):
    """Ribs and skulls trodden into the ash."""
    k = Quel(n, 722, ST); k.rock(0.7, (0, 0, -0.15), scale=(1.5, 1.2, 0.35), paint=SCARR, sub=1)
    for i in range(4): x = -0.5 + 0.3 * i; [k.tube([(x, 0, 0.1), (x + 0.04, q * 0.38, 0.42), (x + 0.08, q * 0.24, 0.78 - 0.06 * i)], [0.055, 0.045, 0.012], BONEP, n=5) for q in (-1, 1)]
    k.ball(0.2, (0.95, -0.25, 0.2), scale=(1.1, 0.9, 0.95), paint=BONEP, sub=2); [k.ball(0.055, (1.1, -0.25 + q * 0.09, 0.22), paint=VOID, sub=1) for q in (-1, 1)]; k.tube([(-0.9, -0.5, 0.08), (-0.35, -0.8, 0.1)], 0.055, BONEP, n=5); return k
def fd_scarspike(n): k = Quel(n, 723, ST); [k.tube([(x, y, -0.1), (x + l, y, h)], [0.1, 0.01], CHARB, n=5) for x, y, l, h in ((0, 0, 0.15, 1.1), (0.25, 0.15, 0.4, 0.75), (-0.2, 0.1, -0.35, 0.85), (0.05, -0.25, 0, 0.6))]; k.rock(0.32, (0.4, -0.3, 0), paint=SCARR, sub=1); return k

# ---- the Ghostlands ----
def ft_ghost_a(n): k = Quel(n, 730, ST); paletree(k, 0, 0, 7.4, 0, 7); return k
def ft_ghost_b(n): k = Quel(n, 731, ST); paletree(k, 0, 0, 5.2, 40, 5, web=True); return k
def ft_ghost_c(n):
    """One still in leaf: black-green, hanging, on a grey trunk."""
    k = Quel(n, 732, ST); trunk(k, [(0, 0, -0.1), (0.3, 0, 1.6), (0, 0.1, 3.4), (0.3, 0, 4.6)], [0.7, 0.44, 0.36, 0.28], ASH); A = ((2.0, 0.2, 4.7, 1.4), (-1.8, 0.4, 5.2, 1.5), (0.3, -1.4, 5.6, 1.3), (0.2, 0.4, 6.3, 1.7)); [k.tube(spline([(0.1, 0, 3.0), (x * 0.5, y * 0.5, z - 0.9), (x * 0.9, y * 0.9, z - 0.2)], 2), [0.24, 0.16, 0.05], ASH, n=6) for x, y, z, r in A]; crown(k, A, (LEAFG, leaf('#1e3a34', '#46685a')), 0.55); return k
def frock_ghost(n):
    """Slabs of blue slate, split and leaning."""
    k = Quel(n, 733, ST); [k.cyl(r, r * 0.42, h, (x, y, -0.2), rot=(0, t, 0), n=6, paint=BLUEROCK, rings=3, jitter=0.16) for x, y, r, h, t in ((0, 0, 1.25, 4.9, 6), (1.15, 0.45, 0.95, 3.3, 14), (-1.05, 0.25, 1.0, 3.8, -5), (0.3, -0.95, 0.75, 1.7, 10))]; return k
def frock_ghostlow(n): return humps(n, 734, BLUEROCK, ((0, 0, 1.0, 1.15), (1.0, 0.3, 0.6, 0.7), (-0.8, 0.5, 0.55, 0.55)))
def fd_ghostfern(n): return weed(n, 735, TEAL, 0.85, 13, 0.06, 0.6)
def fd_ghostbloom(n): return weed(n, 736, TEAL, 0.75, 8, flowers=(P('#7c40a8', '#b880e0'), P('#5060c0', '#90a0f0')))
def fd_ghostcaps(n): k = Quel(n, 737, ST); capshrooms(k, 0, 0, 0.95); return k
def fd_curlweed(n):
    """The Ghostlands' grey weed, every stem wound up like a fern's."""
    k = Quel(n, 738, ST)
    for i in range(5): a = i * 1.26 + 0.3; c, s = math.cos(a), math.sin(a); H = 0.7 + 0.16 * (i % 3); k.tube(spline([(c * 0.1, s * 0.1, 0), (c * 0.2, s * 0.2, H * 0.6), (c * 0.42, s * 0.42, H), (c * 0.62, s * 0.62, H * 0.84), (c * 0.52, s * 0.52, H * 0.68), (c * 0.44, s * 0.44, H * 0.78)], 1), [0.055, 0.045, 0.035, 0.012], ASH, n=4)
    return k

# ---- the isles ----
def fir(n, seed, h, r, w, leaf_, tiers, first=0.26):
    k = Quel(n, seed, ST); k.tube([(0, 0, -0.1), (0.1, 0, h * 0.4), (0, 0, h)], [r, r * 0.66, 0.03], FIR, n=9); [k.tube([(math.cos(a) * r * 0.5, math.sin(a) * r * 0.5, r * 1.4), (math.cos(a) * r * 1.9, math.sin(a) * r * 1.9, -0.08)], [r * 0.5, 0.05], FIR, n=5) for a in (0.4, 1.9, 3.2, 4.8)]
    for i in range(4): a = i * 2.4; z = h * (first - 0.06 + 0.02 * i); k.tube([(0, 0, z), (math.cos(a) * 0.9, math.sin(a) * 0.9, z - 0.05), (math.cos(a) * 1.5, math.sin(a) * 1.5, z - 0.35)], [0.09, 0.06, 0.01], FIR, n=5)
    for j in range(tiers):
        t = j / tiers; z = h * (first + (0.97 - first) * t); R = w * (1 - 0.86 * t) * (1 + 0.1 * (j % 2)); H = h * (1 - first) / tiers * 1.6
        k.lathe([(R, z - 0.5), (R * 0.66, z + H * 0.24), (0.05, z + H)], (0.12 * math.sin(j * 2.2), 0.12 * math.cos(j * 1.7), 0), 14, leaf_[j % len(leaf_)], wob=lambda i, q, v, z=z: (q * (1.16 if i % 2 else 0.78) * (1 + 0.1 * math.sin(i * 1.7 + z)), v - (0.45 if i % 2 and v < z else 0)), turn=j * 0.45)
    return k
FIRM = leaf('#222f58', '#4c60a0', var='#1c284c')
def ft_azurefir_a(n): return fir(n, 740, 10.6, 0.52, 2.3, (FIRL, FIRM), 8, 0.27)
def ft_azurefir_b(n): return fir(n, 741, 7.2, 0.36, 1.75, (FIRM, FIRL), 6, 0.2)
def ft_azurepink(n): k = Quel(n, 742, ST); pinktree(k, 0, 0, 1.35); return k
def ft_bloodfir(n): return fir(n, 743, 9.6, 0.5, 2.2, (CRIMSON, leaf('#5c1828', '#b43c40')), 7, 0.24)
def ft_bloodbare(n):
    """A fir the crystals have finished: the trunk and its dead spikes, gone maroon."""
    k = Quel(n, 744, ST); B = P('#30222c', '#54404a', 0.6, 0.35); k.tube([(0, 0, -0.1), (0.15, 0, 4), (0, 0, 8.4)], [0.5, 0.3, 0.03], B, n=8)
    for i in range(13): a = i * 2.4; z = 2.0 + i * 0.45; L = 1.9 * (1 - i / 17) * (1 if i % 2 else 0.7); k.tube([(0, 0, z), (math.cos(a) * L * 0.6, math.sin(a) * L * 0.6, z - 0.08), (math.cos(a) * L, math.sin(a) * L, z - 0.5)], [0.1, 0.065, 0.01], B, n=5)
    return k
def frock_azure(n): return humps(n, 745, SEAROCK, ((0, 0.1, 1.55, 3.2), (1.5, 0.1, 1.05, 2.3), (-1.5, 0.3, 1.0, 1.7), (-0.5, -1.0, 0.8, 1.0), (0.9, -0.9, 0.55, 0.7)))
def frock_azurelow(n): return humps(n, 746, SEAROCK, ((0, 0, 1.05, 1.1), (1.05, 0.3, 0.65, 0.75), (-0.85, 0.5, 0.55, 0.55)))
def frock_blood(n):
    """Maroon crags drawn up into claws."""
    k = Quel(n, 747, ST); [k.tube([(x, y, -0.3), (x + l * 0.15, y, h * 0.45), (x + l * 0.55, y, h * 0.8), (x + l, y, h)], [r, r * 0.8, r * 0.45, 0.04], MAROON, n=7, flat=(1, 0.85)) for x, y, l, h, r in ((0, 0, 0.8, 4.8, 1.25), (1.1, 0.5, 0.9, 3.2, 0.9), (-1.0, 0.3, -0.5, 3.4, 0.95), (0.2, -0.9, 0.4, 1.6, 0.7))]; return k
def frock_bloodlow(n): return humps(n, 748, MAROON, ((0, 0, 1.05, 1.1), (1.05, 0.3, 0.65, 0.75), (-0.85, 0.5, 0.55, 0.55)))
def fd_azuregrass(n): return weed(n, 749, LUSH, 1.05, 14, 0.055, 0.45)
def fd_bloodgrass(n): return weed(n, 750, AMBER, 0.85, 14, 0.055, 0.5)
def fd_ammenbloom(n): return weed(n, 751, LUSH, 0.85, 10, flowers=(MAG, BLUEF, MAG))
def fd_azurecrystal(n):
    k = Quel(n, 752, ST); crystals(k, 0, 0, 0.42); [k.rock(0.3, (x, y, 0), paint=SEAROCK, sub=1, rough=0.3) for x, y in ((0.5, 0.35), (-0.55, 0.2), (0.1, -0.5))]; return k
def fd_bloodcrystal(n):
    """One of the ship's red crystals, stood in the dark claws it was carried in."""
    k = Quel(n, 753, ST); crystals(k, 0, 0, 0.46, paint=REDC); [k.tube(spline([(math.cos(a) * 0.2, math.sin(a) * 0.2, 0.05), (math.cos(a) * 0.85, math.sin(a) * 0.85, 0.12), (math.cos(a) * 0.95, math.sin(a) * 0.95, 0.75), (math.cos(a) * 0.7, math.sin(a) * 0.7, 1.05)], 2), [0.13, 0.15, 0.1, 0.02], STR, n=5) for a in (0.6, 2.7, 4.8)]; return k
SCRAPV = P('#565a78', '#7c7f9e', 0.6, 0.22, var='#4a4c68')
def fd_azurescrap(n): k = Quel(n, 754, ST); scrap(k, 0, 0.2, 0.9, 20, SCRAPV, 20, 120, 1.5); scrap(k, 0.9, -0.5, 0.5, 80, HG, 30, 130, 0.9); return k
def fd_azureorchid(n): k = Quel(n, 755, ST); orchid(k, 0, 0, 0.9); orchid(k, 0.45, 0.2, 0.65, P('#d060a0', '#f8b0d8', 0.8, 0.2)); return k

if __name__ == '__main__': run({f.__name__: f for f in (ft_ever_a, ft_ever_b, ft_everred, ft_everrose, ft_everfir, frock_ever, frock_everlow, fd_evergrass, fd_everbloom, fd_everpetals, everlamp, ghostlamp, everrail, ft_scar, frock_scar, fd_scarbones, fd_scarspike,
    ft_ghost_a, ft_ghost_b, ft_ghost_c, frock_ghost, frock_ghostlow, fd_ghostfern, fd_ghostbloom, fd_ghostcaps, fd_curlweed, ft_azurefir_a, ft_azurefir_b, ft_azurepink, ft_bloodfir, ft_bloodbare, frock_azure, frock_azurelow, frock_blood, frock_bloodlow, fd_azuregrass, fd_bloodgrass, fd_ammenbloom,
    fd_azurecrystal, fd_bloodcrystal, fd_azurescrap, fd_azureorchid)})
