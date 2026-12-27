# The places WoW names out in the zones that we had no landmark for, after lm_named.py (which says why): Kalimdor's, Outland's and
# Northrend's, each after WoW's picture of it (docs/landmark-census.md).
#
#   python scripts/blender/lm_named2.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_named, lm_towns2, lm_pact2
from lm_named import *
from lm_towns2 import gobdome, moongate, EVIOLET, EPALE, EBEAM, GREYBARK, PINKLIT, TEALLIT, SANDD, GOBST, GOBRED, OLDSTONE, WELL, GLOW

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
SWBASE = Stone('#5c6484', '#50587a', '#687090', '#767e9e', '#444a68', '#30344c'); SWWOOD = P('#6e4644', '#845654', 0.72, 0.3, var='#5e3a3a'); SWLEAF = P('#8a8c3c', '#a4a650', 0.75, 0.25, var='#747630')
TENTW = P('#c8bca0', '#dcd2b8', 0.8, 0.15); THATCHN = P('#8a6440', '#a47a50', 0.65, 0.35, var='#745232'); REDLEAF = Paint('#8a2c1c', top='#b0442a', dark=0.55, blotch=0.4, var='#a05a24'); WTRUNK = Paint('#a09a8e', top='#c0b8aa', dark=0.6, blotch=0.3)
APCRAG = Paint('#645e60', top='#7c5a34', dark=0.5, blotch=0.4, var='#584e50'); APFRAME = P('#4a4070', '#645a90', 0.65, 0.3); APORB = Paint('#20d0b0', dark=1.0, glow=('#10a890', 0.32)); APGLYPH = Paint('#a890f8', dark=1.0, glow=('#7860e0', 0.3))
BUNKG = Stone('#6c6c68', '#605f5c', '#787772', '#8a857a', '#4e4c48', '#343230'); BLAMP = Paint('#ffb020', dark=1.0, glow=('#e08808', 0.3)); GUNM = P('#3c3230', '#564844', 0.65, 0.3)
RATWALL = P('#b07c50', '#c89464', 0.76, 0.22, var='#9c6a42'); RATWOOD = P('#9a5a28', '#b87438', 0.75, 0.3, var='#844a20'); PURPC = P('#6a2c80', '#8440a0', 0.75, 0.25)
GATEW = P('#7c6a50', '#968266', 0.72, 0.3, var='#6a5a42'); GATET = P('#6a3a26', '#844c34', 0.72, 0.3, var='#582e1e'); TEALP = P('#2c7a78', '#40989a', 0.8, 0.2); THATR = P('#6e3828', '#8a4a36', 0.7, 0.35, var='#5a2c20')
BLUEAWN = P('#3a7aa0', '#5698be', 0.8, 0.2, var='#326c90'); MUDW = P('#5a4c40', '#72624f', 0.65, 0.35, var='#4c4036')
SWRK = Paint('#8c8688', top='#b4aeae', dark=0.5, blotch=0.35, var='#787074'); CARAP = P('#54382a', '#7a5640', 0.62, 0.3, var='#463024'); CARAPL = P('#84684e', '#a08468', 0.7, 0.2); HIVEP = Paint('#4a2e58', top='#6c4a7c', dark=0.55, blotch=0.4, var='#3a2248')
VRPINK = P('#a4826e', '#bc9c86', 0.76, 0.22, var='#8e6e5e'); VRWOOD = P('#8c6248', '#a87a5c', 0.72, 0.3); VRROCK = Stone('#90807c', '#82726e', '#9e8e88', '#ac9c94', '#6a5c58', '#484040'); VRNAVY = P('#242858', '#363c74', 0.8, 0.2)
HFGROUND = Paint('#8a3420', top='#a8482c', dark=0.6, blotch=0.4); BONEPAVE = Paint('#a89684', top='#c8b8a2', dark=0.6, blotch=0.3, var='#94826e')
ATAST = Stone('#5e5a44', '#524e3c', '#6a664e', '#78745a', '#444030', '#2c2a20'); ATAHORN = Paint('#7a5a38', top='#a07c50', dark=0.5, blotch=0.3)
TUSKG = Paint('#b0a45c', top='#dcd08c', dark=0.55, blotch=0.2); BOARH = P('#a8843c', '#c49c50', 0.65, 0.3, var='#7a5828')
NEEDLE = Stone('#3a4060', '#30364f', '#464c70', '#565e86', '#282c44', '#1a1c30'); BEAMV = Paint('#5a50f0', dark=1.0, glow=('#4838e8', 0.34)); BEAMW = Paint('#a8e4ff', dark=1.0, glow=('#70c0f8', 0.36))
LIFEST = Stone('#6e6a58', '#605c4c', '#7c7864', '#8c8872', '#4e4a3e', '#302e26'); LIFEGOLD = P('#b8842c', '#dca848', 0.72, 0.3); BRAMB = P('#2a201c', '#443630', 0.6, 0.35)

def leaftree(k, x, y, h, leaf=REDLEAF, bark=WTRUNK, r=1.3):
    k.tube([(x, y, -0.1), (x + 0.15 * h * 0.2, y, h * 0.4), (x, y, h * 0.75)], [h * 0.075, h * 0.05, h * 0.03], bark, n=7)
    for a, b, c, q in ((0, 0, 0.85, 1.0), (-0.6, 0.1, 0.68, 0.75), (0.65, -0.1, 0.7, 0.75), (0.05, -0.4, 0.62, 0.65)): k.ball(r * q, (x + a * r, y + b * r, h * c), scale=(1.1, 1.0, 0.75), paint=leaf, sub=2, jitter=0.16)

def silverwing():
    """The Silverwing outpost: the sentinels' long low lodge on a high stone terrace, a broad paved ramp down from its door, and over its
    roof a great round of curling horns with leaf-coloured wings of wood to each side."""
    k = Town('lm_pl_silverwing', 920, SWBASE); st = k.st; k.box((8.2, 4.6, 1.5), (0, 1.6, 0), paint=st.tones[0], taper=0.94); k.box((8.0, 4.5, 0.25), (0, 1.6, 1.45), paint=st.trim); k.box((8.5, 4.9, 0.35), (0, 1.6, 0), paint=st.foot)
    for s in (-1, 1): k.box((1.3, 1.3, 1.9), (s * 3.6, -0.3, 0), paint=st.tones[2], taper=0.88); k.box((1.4, 1.4, 0.2), (s * 3.6, -0.3, 1.85), paint=st.trim)
    k.mesh([(-1.4, -0.6, 0), (1.4, -0.6, 0), (1.7, -4.2, 0), (-1.7, -4.2, 0), (-1.4, -0.6, 1.66), (1.4, -0.6, 1.66), (1.7, -4.2, 0.08), (-1.7, -4.2, 0.08)], [[3, 2, 1, 0], [4, 5, 6, 7][::-1], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], st.tones[2]); [k.tube([(s * 1.5, -0.6, 1.72), (s * 1.8, -4.2, 0.16)], 0.17, st.trim, n=6) for s in (-1, 1)]
    k.box((5.8, 2.9, 1.5), (0, 1.8, 1.65), paint=SWWOOD); [k.box((0.3, 0.3, 1.6), (x, 0.3, 1.65), paint=EPALE) for x in (-2.8, -1.2, 1.2, 2.8)]; [k.box((0.9, 0.12, 0.6), (s * 2.0, 0.32, 2.1), paint=P('#d8c890', '#e8dca8', 0.95, 0.1)) for s in (-1, 1)]; k.prism([(-0.7, 1.65), (0.7, 1.65), (0.7, 2.7), (0, 3.4), (-0.7, 2.7)], 0.15, 0.6, P('#c89858', '#dcae6c', 0.95, 0.1)); k.tube([(-0.85, 0.12, 1.65), (-0.85, 0.12, 2.75), (0, 0.12, 3.6), (0.85, 0.12, 2.75), (0.85, 0.12, 1.65)], 0.15, EPALE, n=6)
    m = k.mark(); k.hip(6.6, 3.8, 3.1, 1.7, EVIOLET, rows=5, tip=0.35, over=0.45, curve=0.35); k.group(m, loc=(0, 1.8, 0)); [k.horn([(s * 2.6, 0.2, 3.4), (s * 3.6, -0.1, 3.1), (s * 4.3, -0.2, 3.7)], 0.17) for s in (-1, 1)]
    for s in (-1, 1):
        k.tube(spline([(s * 0.4, 1.7, 4.5), (s * 1.5, 1.7, 5.3), (s * 1.75, 1.7, 6.5), (s * 1.0, 1.7, 7.6), (s * 0.12, 1.7, 8.2)], 3), [0.3, 0.32, 0.32, 0.3, 0.3, 0.28, 0.27, 0.25, 0.24, 0.22, 0.2, 0.16, 0.1][:len(spline([(0, 0, 0)] * 5, 3))], SWWOOD, n=7); [k.spike((s * x, 1.7, z), (s, 0, 0.7), 0.6, 0.12, SWWOOD) for x, z in ((1.7, 5.8), (1.7, 6.7), (1.2, 7.4))]
        k.fin([(s * 0.35, 1.75, 4.9), (s * 1.2, 1.75, 5.7), (s * 1.3, 1.75, 6.5), (s * 0.5, 1.75, 7.5)], [0.5, 0.75, 0.75, 0.2], [0.12] * 4, SWLEAF)
        k.fin([(s * 1.8, 1.9, 4.4), (s * 2.9, 1.9, 5.4), (s * 3.2, 1.9, 6.4), (s * 2.6, 1.9, 7.1)], [1.0, 1.1, 0.8, 0.1], [0.12] * 4, SWLEAF); k.tube([(s * 2.2, 1.85, 4.3), (s * 3.45, 1.85, 5.4), (s * 3.6, 1.85, 6.5), (s * 2.6, 1.85, 7.2)], [0.18, 0.18, 0.14, 0.05], SWWOOD, n=6)
    k.fin([(0, 1.65, 4.8), (0, 1.6, 5.8), (0, 1.65, 6.9)], [0.35, 0.85, 0.1], [0.3, 0.35, 0.08], EPALE, sharp=True); k.ball(0.2, (0, 1.4, 6.0), paint=PINKLIT, sub=2); k.lantern(-2.4, -2.3); k.lantern(2.5, -2.2); k.bush(-3.6, -1.9, 0.55); k.bush(3.7, -1.8, 0.5); return k

def thalassian():
    """The Thalassian Base Camp: a white peaked tent among torches, thatched stores, a barrel and crate, under a pale tree in red leaf."""
    k = Town('lm_pl_thalassian', 921, OLDSTONE); X, Y = 0.8, 0.8; W, D, H = 1.7, 1.6, 2.6; N = 6
    for s in (-1, 1):
        v = []; g = lambda i, j: (X + s * W * (1 - i / N) ** 1.0 + s * 0.16 * math.sin(i / N * math.pi), Y - D + 2 * D * j / N, H * (i / N) - 0.12 * math.sin(j / N * math.pi) * (i / N))
        for t in (0, 0.09): v += [(a + s * t, b, c + t) for a, b, c in (g(i, j) for i in range(N + 1) for j in range(N + 1))]
        M = N + 1; K = M * M; f = [[i * M + j, i * M + j + 1, i * M + M + j + 1, i * M + M + j] for i in range(N) for j in range(N)]; k.mesh(v, f + [[K + q for q in reversed(z)] for z in f] + [[a, a + 1, K + a + 1, K + a] for a in list(range(N)) + [N * M + j for j in range(N)]], TENTW)
        k.fin([(X + s * W, Y - D - 0.05, 0), (X + s * 0.95, Y - D - 0.15, 1.1), (X + s * 0.25, Y - D - 0.05, 2.3)], [0.5, 0.45, 0.3], [0.08] * 3, TENTW)
    k.tube([(X, Y - D - 0.35, H + 0.05), (X, Y + D + 0.3, H + 0.05)], 0.08, TIMBER, n=5); [k.tube([(X, y, 0), (X, y, H + 0.3)], 0.09, TIMBER, n=5) for y in (Y - D, Y + D)]; k.prism([(X - 1.3, 0.02), (X + 1.3, 0.02), (X, 2.1)], Y + D - 0.3, Y + D - 0.2, P('#5a5044', '#6a5e50', 0.8, 0.2))
    for x, y, t in ((-2.9, -1.0, 12), (-2.6, 1.8, -8)): m = k.mark(); k.box((2.0, 1.4, 0.75), (0, 0, 0), paint=THATCHN); k.ball(1.05, (0, 0, 0.75), scale=(1.1, 0.78, 0.5), paint=THATCHN, sub=2, jitter=0.1); [k.tube([(-1.05 + 0.7 * i, -0.76, 0), (-1.05 + 0.7 * i, -0.72, 0.8), (-1.05 + 0.7 * i, 0, 1.32), (-1.05 + 0.7 * i, 0.72, 0.8)], 0.05, ROPE, n=4) for i in range(4)]; k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    k.barrel(-1.5, -2.1, 0.42); k.crate(-0.7, -2.6, 0.6, 20); k.elfbanner(3.1, -0.4, 2.9); [k.torch(x, y, 1.6) for x, y in ((-0.9, -0.6), (2.6, -1.4))] if hasattr(k, 'torch') else [k.lamp(x, y, 1.7) for x, y in ((-0.9, -0.6), (2.8, -1.6))]; leaftree(k, 3.0, 2.8, 5.4, r=1.7); k.fence([(-3.9, -2.4), (-2.6, -3.1), (-1.2, -3.3)]); return k

def arcanepinnacle():
    """The Arcane Pinnacle: a sheer purple-grey crag, a turquoise orb the height of three men set in a runed ring on its flat head, a red
    tree leaning over the edge and stairs cut up the rock."""
    k = Town('lm_pl_arcane', 922, NEXUS); n = 11; j = [k.r.uniform(0.88, 1.14) for _ in range(n)]; k.lathe([(3.6, -0.3), (3.3, 1.0), (2.9, 2.6), (2.7, 3.7), (2.5, 4.0), (0.1, 4.1)], (0, 0.8, 0), n, APCRAG, wob=lambda i, r, z: (r * j[i % n], z + (0.25 * (j[i % n] - 1) * 4 if z > 1 else 0))); Z = 4.0; Y = 1.2
    for x, y, r, h in ((-3.4, 1.4, 1.2, 2.4), (3.3, 0.2, 1.1, 1.8), (2.4, 3.0, 1.3, 3.0)): k.crag(x, y, r, h, APCRAG)
    k.ball(1.15, (0, Y, Z + 1.55), scale=(1, 0.5, 1), paint=APORB, sub=3); pts = [(math.cos(a) * 1.5, Y, Z + 1.55 + math.sin(a) * 1.5) for a in (math.radians(-60 + 300 * i / 18) for i in range(19))]; k.tube(pts, [0.12 + 0.24 * math.sin(math.pi * (i + 0.6) / 19.2) for i in range(19)], APFRAME, n=7); [k.ball(0.11, (math.cos(a) * 1.5, Y - 0.32, Z + 1.55 + math.sin(a) * 1.5), paint=APGLYPH, sub=1) for a in (math.radians(-20 + 28 * i) for i in range(9))]; k.cyl(1.0, 0.8, 0.35, (0, Y, Z), n=12, paint=APFRAME)
    m = k.mark(); leaftree(k, 0, 0, 3.6, r=1.0); k.group(m, loc=(1.9, 1.5, Z - 0.1)); m = k.mark(); leaftree(k, 0, 0, 2.2, r=0.6); k.group(m, loc=(-2.0, 0.9, Z - 0.2))
    for i in range(12): a = math.radians(-150 + i * 9.5); R = 3.5 - i * 0.035; k.box((0.95, 0.75, 0.25), (math.cos(a) * R, 0.8 + math.sin(a) * R, 0.33 * i), rot=(0, 0, math.degrees(a) + 90), paint=k.st.tones[i % 3])
    [k.cluster(x, y, 0, 0.7, CRYSV, 4) for x, y in ((-3.0, -2.6), (3.4, -2.2))]; return k

def baeldun():
    """Bael'dun Keep: the dwarves' bunker in the red dirt: battered plates with glowing slits, a plaited lintel over an iron door, two drum
    turrets and the muzzle of a great mortar on its back, a steam tank drawn up in front."""
    k = Town('lm_pl_baeldun', 923, BUNKG); st = k.st
    def bast(x, y, w, d, h, z=0): k.box((w, d, h), (x, y, z), paint=st.tones[0], taper=0.8); k.box((w * 0.86, d * 0.86, 0.3), (x, y, z + h - 0.02), paint=st.trim); k.box((w * 1.06, d * 1.06, 0.35), (x, y, z), paint=st.foot)
    bast(-2.6, 1.2, 3.6, 4.0, 4.0); bast(3.2, 1.4, 2.6, 3.6, 2.7); k.box((4.0, 3.0, 3.0), (0.9, 2.0, 0), paint=st.tones[1]); k.box((4.2, 3.2, 0.3), (0.9, 2.0, 3.0), paint=st.trim); k.knot(3.4, 0.9, 0.48, 2.45, 0.5); k.box((3.3, 2.2, 1.5), (0.6, 2.4, 3.2), paint=st.tones[2], taper=0.7)
    for z in (1.1, 2.75): k.box((1.7, 0.3, 0.5), (-2.6, -0.65 + z * 0.1, z), paint=BLAMP); k.box((2.0, 0.42, 0.16), (-2.6, -0.68 + z * 0.1, z + 0.48), paint=st.trim); k.box((2.0, 0.42, 0.14), (-2.6, -0.68 + z * 0.1, z - 0.12), paint=st.trim)
    for x, y, h, t in ((-1.0, -0.35, 3.9, 6), (2.3, -0.2, 2.9, -5), (4.3, -0.1, 2.8, 5)): k.box((0.72, 0.4, h), (x, y, 0), rot=(-7, 0, 0), paint=STEEL); [k.box((0.84, 0.5, 0.17), (x, y + 0.12 * z, z), rot=(-7, 0, 0), paint=IRON) for z in (0.5, h * 0.5, h * 0.88)]
    k.box((1.6, 0.3, 1.8), (0.7, 0.42, 0), paint=IRON); [k.box((0.13, 0.36, 1.7), (0.7 + q, 0.38, 0), paint=STEEL) for q in (-0.6, -0.2, 0.2, 0.6)]
    for x, y, z in ((-3.2, 2.3, 4.0), (-1.6, 2.7, 4.3), (3.2, 1.8, 2.8)): k.cyl(0.72, 0.64, 1.4, (x, y, z), n=10, paint=GUNM); k.cyl(0.745, 0.735, 0.4, (x, y, z + 0.3), n=10, paint=BLAMP); [k.box((0.3, 0.3, 1.4), (x + math.cos(a) * 0.74, y + math.sin(a) * 0.74, z), rot=(0, 0, math.degrees(a)), paint=st.trim) for a in (i / 9 * math.tau for i in range(9))]; k.lathe([(0.95, 0), (1.0, 0.35), (0.85, 0.45)], (x, y, z + 1.35), 12, st.trim); k.cyl(0.95, 0.9, 0.2, (x, y, z - 0.05), n=12, paint=st.foot)
    m = k.mark(); k.lathe([(0.6, 0), (0.7, 0.5), (0.6, 1.5), (0.72, 1.6), (0.72, 1.9)], (0, 0, 0), 12, GUNM); k.cyl(0.52, 0.52, 0.06, (0, 0, 1.88), n=12, paint=VOID); k.group(m, rot=(24, 14, 0)); k.group(m, loc=(0.9, 2.2, 4.4))
    q = k.mark(); k.box((2.2, 1.2, 0.35), (0, 0, 0.45), paint=IRON); k.tube([(-1.1, 0, 1.15), (0.9, 0, 1.15)], [0.62, 0.62], COPPER, n=12); [k.tube([(x, 0, 1.15), (x + 0.12, 0, 1.15)], 0.68, IRON, n=12) for x in (-0.9, 0, 0.75)]; k.tube([(0.9, 0, 1.3), (1.9, 0, 1.55)], [0.3, 0.34], STEEL, n=9); k.cyl(0.16, 0.22, 0.9, (-0.6, 0, 1.7), n=8, paint=STEEL); [k.cyl(0.5, 0.5, 0.2, (x, s * 0.75 + 0.1, 0.5), rot=(90, 0, 0), n=12, paint=TIMBER_D) for x in (-0.8, 0.7) for s in (-1, 1)]; k.group(q, rot=(0, 0, -28)); k.group(q, loc=(-3.2, -2.5, 0))
    m = k.mark(); k.awn(1.9, 1.4, 1.5, TANC); k.group(m, loc=(1.2, -1.6, 0)); k.keg(2.7, -1.9); k.keg(3.4, -1.7, 0.42); k.crate(1.0, -1.7, 0.6, 12); return k

def ratchet():
    """Ratchet: the goblins' port: a plank pier on fat orange posts, a patched clay dome with its round door, and behind, a loading crane on
    legs with a green-lidded hopper and purple awnings."""
    k = Town('lm_pl_ratchet', 924, SCORCHED); gobdome(k, -2.0, 2.0, 2.1, RATWALL, GOBST)
    X, Y = 2.3, 2.2
    for a in (-1, 1):
        for b in (-1, 1): k.tube([(X + a * 1.2, Y + b * 1.0, 0), (X + a * 0.6, Y + b * 0.5, 3.6)], 0.15, GOBST, n=5)
    [k.box((2.3 - z * 0.3, 0.14, 0.14), (X, Y - 1.0 + z * 0.13, z), paint=RATWOOD) for z in (0.9, 2.0, 3.1)]; k.box((1.9, 1.6, 0.9), (X, Y, 3.5), paint=GOBST); k.cyl(0.62, 0.62, 0.3, (X - 0.4, Y - 0.75, 3.95), rot=(90, 0, 0), n=12, paint=IRON); k.cyl(0.35, 0.35, 0.36, (X - 0.4, Y - 0.74, 3.95), rot=(90, 0, 0), n=10, paint=lm_towns2.BRASSG); k.tube([(X, Y, 4.4), (X + 0.25, Y, 5.4)], [0.35, 0.3], GOBST, n=8); k.lathe([(0.3, 0), (0.9, 0.7), (1.35, 1.0), (1.35, 1.12)], (X + 0.25, Y, 5.3), 8, GOBST); k.cyl(1.25, 1.1, 0.1, (X + 0.25, Y, 6.38), n=8, paint=P('#4a7a34', '#629a46', 0.8, 0.2))
    [k.fin([(X + s * 0.9, Y - 0.2, 4.0), (X + s * 1.7, Y - 0.3, 3.8), (X + s * 2.1, Y - 0.35, 3.3)], [1.0, 0.9, 0.7], [0.06] * 3, PURPC, side=(0, 1, 0)) for s in (-1, 1)]; k.tube([(X - 0.9, Y - 0.5, 4.2), (X - 2.2, Y - 1.6, 5.0)], 0.13, RATWOOD, n=5); k.tube([(X - 2.2, Y - 1.6, 5.0), (X - 2.2, Y - 1.6, 2.8)], 0.035, IRON, n=4); k.crate(X - 2.2, Y - 1.6, 0.6, 20)
    P0 = -0.6
    for i in range(9): k.box((2.1, 0.44, 0.14), (0.2, P0 - i * 0.47, 0.55 + 0.02 * (i % 2)), rot=(0, 0, k.r.uniform(-2, 2)), paint=RATWOOD if i % 2 else P('#b07038', '#c88848', 0.75, 0.3))
    [k.box((0.2, 4.2, 0.26), (0.2 + s * 0.85, P0 - 1.9, 0.3), paint=TIMBER) for s in (-1, 1)]; [(k.cyl(0.24, 0.22, 1.6, (0.2 + s * 1.2, P0 - y, -0.1), n=8, paint=RATWOOD), k.cyl(0.24, 0.12, 0.18, (0.2 + s * 1.2, P0 - y, 1.5), n=8, paint=RATWOOD), k.ring(0.27, 1.1, 0.14, (0.2 + s * 1.2, P0 - y), n=8, paint=ROPE)) for s in (-1, 1) for y in (0.1, 1.9, 3.8)]
    k.crate(0.6, -3.9, 0.55, 14); k.group(k.mark()); k.barrel(-2.0, -1.5, 0.4); k.barrel(-2.7, -1.1, 0.4); k.crate(-3.3, -1.8, 0.7, -12); return k

def frayisland():
    """Fray Island: the brawlers' sandy hump with two tall plank lookouts on splayed legs, a stockade hut and a fighting ring of stakes,
    palms leaning over it all."""
    k = Town('lm_pl_fray', 925, SCORCHED)
    def look(x, y, h, w=0.75):
        for a in (-1, 1):
            for b in (-1, 1): k.tube([(x + a * w * 1.35, y + b * w * 1.35, 0), (x + a * w * 0.8, y + b * w * 0.8, h)], 0.12, TIMBER, n=5)
        for i in range(3): z = h * (0.2 + 0.25 * i); u = w * (1.35 - 0.55 * z / h); v = w * (1.35 - 0.55 * (z / h + 0.25)); [k.tube([(x - s * u, y + f * u, z), (x + s * v, y + f * v, z + h * 0.24)], 0.07, OLDWOOD, n=4) for s in (-1, 1) for f in (-1, 1)]
        k.box((w * 2.5, w * 2.5, 0.16), (x, y, h), paint=OLDWOOD); [k.box((w * 2.5, 0.12, 0.6), (x, y + f * w * 1.2, h + 0.1), paint=OLDWOOD) for f in (-1, 1)]; [k.box((0.12, w * 2.5, 0.6), (x + f * w * 1.2, y, h + 0.1), paint=OLDWOOD) for f in (-1, 1)]; [k.box((0.12, 0.12, 1.5), (x + a * w * 1.1, y + b * w * 1.1, h), paint=TIMBER) for a in (-1, 1) for b in (-1, 1)]; k.hip(w * 2.9, w * 2.9, h + 1.45, 0.85, THATCH_D, at=(x, y), rows=3, over=0.2)
    look(2.5, 1.2, 4.8); look(-2.9, 2.2, 3.4, 0.65); m = k.mark(); k.cottage(2.8, 2.2, 1.6, THATCH_D, OLDWOOD, chimney=False); k.group(m, loc=(-0.3, 2.9, 0))
    for i in range(16):
        a = math.radians(i / 16 * 360); x, y = math.cos(a) * 2.2, -1.6 + math.sin(a) * 1.8
        if 250 < i / 16 * 360 < 290: continue
        k.cyl(0.13, 0.1, 0.8 + 0.2 * (i % 3), (x, y, 0), n=6, paint=TIMBER); 
    k.hoop(2.15, 0.6, 0.05, (0, -1.6), paint=ROPE); [k.box((0.08, 0.08, 1.8), (x, y, 0), paint=TIMBER_D) for x, y in ((-2.6, -2.6), (2.6, -2.6))]; [k.box((0.6, 0.06, 0.8), (x, y - 0.05, 0.95), paint=REDCLOTH) for x, y in ((-2.6, -2.6), (2.6, -2.6))]
    for x, y, h, l in ((-4.0, 0.2, 3.6, -0.8), (4.2, -0.6, 3.2, 0.8), (3.9, 3.0, 4.0, 0.5)):
        k.tube([(x, y, 0), (x + l * 0.3, y, h * 0.5), (x + l, y, h)], [0.24, 0.17, 0.13], P('#8a6c48', '#a4845c', 0.65, 0.35), n=7)
        for i in range(7): a = i / 7 * math.tau + x; k.fin([(x + l, y, h), (x + l + math.cos(a) * 0.9, y + math.sin(a) * 0.9, h + 0.3), (x + l + math.cos(a) * 1.7, y + math.sin(a) * 1.7, h - 0.5)], [0.25, 0.5, 0.06], [0.05] * 3, FERNL, side=(-math.sin(a), math.cos(a), 0))
    return k
THATCH_D = Roof('#7a6446', '#685438', '#54442e')

def greatgate():
    """The Great Gate: the tauren's wall across the pass: a tall barred gate of sharpened poles with a winged mask on it, two watch posts
    under hooped thatch crowned with carved eagles, torch poles, and log walling away to either side."""
    k = Town('lm_pl_greatgate', 926, SCORCHED)
    for i in range(9): x = -1.12 + i * 0.28; h = 3.6 - 0.09 * abs(i - 4) ** 1.4; k.cyl(0.13, 0.12, h, (x, 0, 0), n=7, paint=GATEW); k.cyl(0.13, 0.0, 0.42, (x, 0, h), n=7, paint=LOGEND)
    [k.box((2.6, 0.16, 0.2), (0, -0.14, z), paint=GATET) for z in (0.8, 2.6)]; k.ball(0.26, (0, -0.3, 2.35), scale=(1, 0.7, 1.4), paint=GATET, sub=2); k.fin([(0, -0.45, 2.3), (0, -0.62, 2.1), (0, -0.55, 1.9)], [0.16, 0.12, 0.03], [0.14] * 3, GOLD); [k.fin([(s * 0.2, -0.26, 2.4), (s * 0.7, -0.26, 2.7), (s * 1.15, -0.26, 2.5)], [0.42, 0.34, 0.06], [0.1] * 3, TEALP, side=(0, 0, 1)) for s in (-1, 1)]
    for s in (-1, 1):
        k.cyl(0.24, 0.2, 5.0, (s * 1.55, -0.1, 0), n=9, paint=GATEW); [k.ring(0.27, z, 0.14, (s * 1.55, -0.1), n=9, paint=GATET if i % 2 else TEALP) for i, z in enumerate((0.7, 1.9, 3.1, 4.3))]; k.lathe([(0.2, 0), (0.34, 0.25), (0.3, 0.3)], (s * 1.55, -0.1, 5.0), 8, IRON); k.ball(0.22, (s * 1.55, -0.1, 5.4), scale=(1, 1, 1.5), paint=GLASSW, sub=2)
        X = s * 3.2; Y = 0.2; k.box((1.9, 1.9, 0.8), (X, Y, 0), paint=GATET, taper=0.92); k.box((1.6, 1.6, 1.5), (X, Y, 0.8), paint=GATEW); k.prism([(X - 0.5, 0.95), (X + 0.5, 0.95), (X, 1.95)], Y - 0.9, Y - 0.7, TEALP); [k.cyl(0.17, 0.14, 2.3, (X + a * 0.85, Y + b * 0.85, 0.4), n=7, paint=GATET) for a in (-1, 1) for b in (-1, 1)]; k.box((2.1, 2.1, 0.2), (X, Y, 2.25), paint=GATEW); [k.cyl(0.12, 0.1, 1.2, (X + a * 0.7, Y + b * 0.7, 2.4), n=6, paint=GATET) for a in (-1, 1) for b in (-1, 1)]
        k.lathe([(1.5, 0), (1.45, 0.14), (0.95, 0.7), (0.98, 0.78), (0.6, 1.4), (0.62, 1.48), (0.3, 2.0)], (X, Y, 3.5), 12, THATR); [k.ring(r, z, 0.09, (X, Y), n=12, paint=GATEW) for r, z in ((1.48, 3.55), (0.98, 4.2), (0.63, 4.9))]
        k.cyl(0.36, 0.3, 1.0, (X, Y, 5.4), n=8, paint=GATEW); k.ball(0.36, (X, Y - 0.05, 6.5), scale=(1, 1, 0.9), paint=GATEW, sub=2); k.fin([(X, Y - 0.3, 6.5), (X, Y - 0.62, 6.42), (X, Y - 0.62, 6.2)], [0.2, 0.16, 0.03], [0.18] * 3, GOLD); [k.ball(0.07, (X + a * 0.15, Y - 0.34, 6.62), paint=TEALP, sub=1) for a in (-1, 1)]; [k.fin([(X + a * 0.2, Y, 6.35), (X + a * 0.75, Y, 6.75), (X + a * 1.25, Y, 6.6)], [0.6, 0.42, 0.08], [0.14] * 3, TEALP if i else GATET, side=(0, 0, 1)) for a in (-1, 1) for i in (0,)]; [k.fin([(X + a * 0.2, Y - 0.08, 6.12), (X + a * 0.65, Y - 0.08, 6.4), (X + a * 1.0, Y - 0.08, 6.25)], [0.26, 0.2, 0.04], [0.1] * 3, TEALP, side=(0, 0, 1)) for a in (-1, 1)]
        for i in range(5): k.tube([(s * 4.2, 0.35, 0.22 + 0.42 * i), (s * 7.0, 0.7, 0.22 + 0.42 * i)], 0.21, GATEW, n=7)
        for x, y in ((4.9, 0.12), (6.9, 0.4)): k.cyl(0.24, 0.22, 2.9, (s * x, y, 0), n=8, paint=GATET); k.cyl(0.28, 0.0, 0.6, (s * x, y, 2.9), n=8, paint=GATET)
    for q, z in ((0, 4.7), (1, 4.2)): k.tube([(-1.5, -0.1, z), (0, -0.1, z - 0.45), (1.5, -0.1, z)], 0.035, IRON, n=4); [k.ball(0.09, (x, -0.1, z - 0.42), scale=(1, 1, 1.8), paint=TEALP, sub=1) for x in (-0.5, 0.5)]
    k.cart(3.4, -2.4, 30) if False else None; return k

def mudsprocket():
    """Mudsprocket: a trader's pitch in the mud: a blue sheet slung high between crossed red poles over the counter, a stockade with great
    yellow tusks behind, a feather-topped barrel stall, a workbench and the goblins' dome and flue."""
    k = Town('lm_pl_mudsprocket', 927, SCORCHED); gobdome(k, 0.6, 2.9, 1.7, MUDW, GOBST); k.tube(spline([(1.2, 3.0, 2.2), (1.4, 3.0, 3.6), (2.0, 3.0, 4.6), (2.9, 3.0, 5.4)], 2), [0.4, 0.42, 0.46, 0.5, 0.56, 0.62, 0.7][:len(spline([(0, 0, 0)] * 4, 2))], GOBST, n=10)
    k.palisade([(-4.4, 0.6), (-2.6, 1.3), (0, 1.5)], 1.9); k.palisade([(0, 1.5), (2.6, 1.3), (4.4, 0.6)], 1.9); [k.tusk(x, y, h, (l, 0), 0.24) for x, y, h, l in ((-3.3, 1.5, 3.4, 0.8), (3.2, 1.5, 3.6, 0.9), (0.2, 1.8, 4.4, 0.2))]
    for s in (-1, 1): k.tube([(s * 1.5, -0.7, 0), (s * 1.6, -0.7, 2.2), (s * 2.3, -0.75, 3.3)], 0.13, GOBRED, n=6); k.tube([(s * 1.5, 0.7, 0), (s * 1.6, 0.7, 3.0)], 0.12, GOBRED, n=6)
    N = 8; v = []; g = lambda a, b: (a * 2.15, b * 0.95 - 0.1, 3.2 - 0.95 * (1 - a * a) * (0.6 + 0.4 * (b < 0)) - 0.28 * (1 - b) * (1 - a * a) + 0.1 * b); 
    for t in (0, 0.07): v += [(p[0], p[1], p[2] + t) for p in (g(i / N * 2 - 1, j / N * 2 - 1) for j in range(N + 1) for i in range(N + 1))]
    M = N + 1; K = M * M; f = [[j * M + i, j * M + i + 1, j * M + M + i + 1, j * M + M + i] for j in range(N) for i in range(N)]; k.mesh(v, f + [[K + q for q in reversed(z)] for z in f] + [[a, a + 1, K + a + 1, K + a] for a in range(N)] + [[N * M + a + 1, N * M + a, K + N * M + a, K + N * M + a + 1] for a in range(N)], BLUEAWN)
    k.tube([(-1.8, -0.75, 1.0), (1.8, -0.75, 1.0)], 0.12, GOBRED, n=6); k.box((3.0, 0.9, 0.14), (0, 0.1, 0.95), paint=OLDWOOD); [k.pots([(x, 0.0, 0.17)]) for x in ()]; m = k.mark(); [k.box((0.42, 0.42, 0.9), (x, 0, 0), paint=OLDWOOD) for x in (-0.8, 0.8)]; k.box((2.2, 0.7, 0.2), (0, 0, 0.75), paint=RATWOOD); k.ball(0.32, (0.1, 0, 1.2), scale=(1, 0.9, 1.1), paint=TENTW, sub=2); k.group(m, loc=(-3.2, -1.2, 0))
    k.cyl(0.55, 0.62, 1.7, (3.1, -0.9, 0), n=10, paint=MUDW); k.ring(0.66, 0.4, 0.12, (3.1, -0.9), n=10, paint=IRON); [k.fin([(3.1, -0.9, 1.65), (3.1 + math.cos(a) * 0.4, -0.9 + math.sin(a) * 0.4, 2.1), (3.1 + math.cos(a) * 0.7, -0.9 + math.sin(a) * 0.7, 1.9)], [0.2, 0.3, 0.05], [0.05] * 3, GOBRED, side=(-math.sin(a), math.cos(a), 0)) for a in (i / 7 * math.tau for i in range(7))]; k.fin([(3.7, -0.9, 1.7), (3.95, -0.95, 1.0), (4.0, -1.0, 0.1)], [0.6, 0.7, 0.8], [0.06] * 3, GOBRED, side=(0, 1, 0)); k.crate(1.6, -1.9, 0.5, 16); k.barrel(-1.6, -2.2, 0.36); k.lamp(2.1, -2.4, 1.6); return k

def swarmpillar():
    """The Swarming Pillar: a pale split spire of rock crusted purple with hive, jointed brown legs gripping its sides, five clawed horns
    reared from its head and a ring of insects round it."""
    k = Town('lm_pl_swarm', 928, SCORCHED)
    for x, y, r, h in ((0, 1.0, 2.7, 4.2), (-1.0, 0.8, 1.7, 6.0), (1.1, 1.1, 1.7, 6.4), (0.1, 1.8, 1.8, 6.9), (-2.4, 0.4, 1.3, 2.4), (2.5, 0.2, 1.3, 2.6), (0.4, -1.0, 1.4, 2.6)): k.crag(x, y, r, h, SWRK)
    for i in range(8): a = i / 8 * math.tau; k.rock(0.8, (math.cos(a) * 3.3, 0.7 + math.sin(a) * 2.9, 0), paint=SWRK, sub=2)
    [k.ball(r, p, scale=(1, 0.8, 1.2), paint=HIVEP, sub=2, jitter=0.16) for r, p in ((0.9, (-0.2, -0.2, 5.0)), (0.7, (1.4, -0.1, 3.8)), (0.6, (-1.5, -0.3, 3.4)), (0.8, (0.3, 0.8, 6.4)))]; [k.ball(1.1, (x, y, 0), scale=(1.5, 1, 0.18), paint=HIVEP, sub=2, jitter=0.12) for x, y in ((-3.4, -1.8), (3.0, -2.4), (0.2, -3.0))]
    for x, y, z, l, h in ((-1.1, 0.8, 5.6, -0.8, 2.4), (-0.4, 1.8, 6.4, -0.3, 2.7), (0.4, 0.7, 6.3, 0.15, 2.8), (1.3, 1.6, 6.2, 0.6, 2.5), (1.8, 0.7, 5.4, 1.0, 2.2)):
        k.tube(spline([(x, y, z), (x + l * 0.8, y, z + h * 0.35), (x + l, y, z + h * 0.7), (x + l * 0.5, y, z + h)], 2), [0.34, 0.31, 0.28, 0.24, 0.17, 0.1, 0.03][:len(spline([(0, 0, 0)] * 4, 2))], CARAPL, n=7); [k.ring(0.36 - 0.06 * i, z + h * (0.12 + 0.24 * i), 0.1, (x + l * (0.25 + 0.4 * i), y), n=7, paint=CARAP) for i in range(2)]
    for s, a, b in ((-1, -2.0, 0.3), (1, 1.9, -0.2), (-1, -1.0, -1.0), (1, 2.6, 0.8)): k.tube([(a, b, 3.4), (a + s * 1.0, b - 0.8, 3.1), (a + s * 1.5, b - 1.4, 2.2)], [0.5, 0.45, 0.38], CARAP, n=8); k.ball(0.45, (a + s * 1.5, b - 1.4, 2.1), paint=CARAPL, sub=2); k.tube([(a + s * 1.5, b - 1.4, 2.1), (a + s * 1.35, b - 1.9, 1.0), (a + s * 1.2, b - 2.0, 0)], [0.36, 0.3, 0.05], CARAP, n=7)
    for i in range(46): a = i / 46 * math.tau; q = 3.4 + k.r.uniform(-0.25, 0.25); k.ball(0.09, (math.cos(a) * q, 1.0 + math.sin(a) * q * 0.8, 6.5 + 0.7 * math.sin(a + 0.6) + k.r.uniform(-0.25, 0.25)), paint=CARAP, sub=0)
    return k

def valorsrest():
    """Valor's Rest: the Cenarion camp in the dunes: a pink hooped tent with a winged crest, a dark moon gate, and its well: a carved
    pillar on eight-sided stone under a skirted canopy, sail vanes turning on the pole above."""
    k = Town('lm_pl_valorsrest', 929, VRROCK); st = k.st; X, Y = 2.1, -0.7
    k.cyl(1.8, 1.7, 0.55, (X, Y, 0), n=8, paint=st.tones[1]); k.cyl(1.85, 1.85, 0.16, (X, Y, 0.5), n=8, paint=st.trim); [k.tube([(X + a * 0.55, Y + b * 0.55, 0.6), (X + a * 0.3, Y + b * 0.3, 2.0)], 0.14, VRWOOD, n=6) for a in (-1, 1) for b in (-1, 1)]; k.cyl(0.55, 0.5, 1.1, (X, Y, 1.9), n=9, paint=VRWOOD); k.cyl(0.3, 0.3, 0.8, (X, Y, 2.9), n=7, paint=VRWOOD); k.ball(0.38, (X, Y - 0.4, 2.45), scale=(1, 0.6, 1.1), paint=EPALE, sub=2); [k.ball(0.08, (X + s * 0.15, Y - 0.63, 2.55), paint=VOID, sub=1) for s in (-1, 1)]
    k.lathe([(1.45, -0.3), (1.4, -0.05), (0.85, 0.35), (0.25, 0.75)], (X, Y, 3.7), 12, VRPINK, wob=lambda i, r, z: (r * (1.06 if i % 2 else 0.97), z - (0.14 if i % 2 and z < 0 else 0))); k.tube([(X, Y, 3.4), (X + 0.05, Y, 6.0)], [0.14, 0.1], VRWOOD, n=6); k.box((2.3, 0.12, 0.14), (X, Y, 5.4), paint=VRWOOD); k.box((0.12, 1.2, 0.12), (X, Y, 5.65), paint=VRWOOD); [k.prism([(X + s * 0.35, 5.4), (X + s * 1.1, 5.4), (X + s * 1.2, 4.1), (X + s * 0.8, 4.3), (X + s * 0.45, 4.05)], Y - 0.04, Y + 0.04, HIDEBR) for s in (-1, 1)]
    A, B = -2.4, 1.4; k.lathe([(1.7, 0), (1.35, 1.2), (1.2, 1.4)], (A, B, 0), 10, VRPINK); k.lathe([(1.75, -0.25), (1.65, 0), (0.95, 0.8), (0.3, 2.0), (0.14, 2.5)], (A, B, 1.4), 12, VRPINK, wob=lambda i, r, z: (r * (1.05 if i % 2 else 0.97), z)); k.ring(1.5, 1.3, 0.12, (A, B), n=12, paint=VRWOOD); [k.tube([(A + math.cos(a) * 1.75, B + math.sin(a) * 1.75, 0), (A + math.cos(a) * 1.4, B + math.sin(a) * 1.4, 1.35)], 0.09, VRWOOD, n=5) for a in (i / 8 * math.tau for i in range(8))]; k.prism([(A - 0.45, 0), (A + 0.45, 0), (A + 0.3, 1.3), (A - 0.3, 1.3)], B - 1.75, B - 1.3, VOID)
    k.cyl(0.1, 0.08, 1.2, (A, B, 3.8), n=5, paint=VRWOOD); [[k.fin([(A + s * 0.1, B, 4.7 + 0.16 * i), (A + s * 0.7, B, 5.0 + 0.16 * i), (A + s * 1.2, B, 4.8 + 0.16 * i)], [0.16, 0.2, 0.1], [0.08] * 3, VRWOOD, side=(0, 0, 1)) for i in range(2)] for s in (-1, 1)]
    moongate(k, 0.5, 2.9, 2.4, P('#4a4a58', '#62626e', 0.7, 0.3), 1.6, MOONP); [(k.box((0.09, 0.09, 2.0), (x, y, 0), paint=VRWOOD), k.box((0.75, 0.07, 1.1), (x, y - 0.05, 0.8), paint=VRNAVY), k.ball(0.17, (x, y - 0.1, 1.45), scale=(1, 0.3, 1.2), paint=TENTW, sub=1)) for x, y in ((-0.6, 0.3), (3.8, 1.4))]; k.pots([(0.2, -2.0, 0.27), (0.75, -2.3, 0.22)]); k.barrel(-3.9, -0.3, 0.34); k.fire(-0.9, -1.6, 0.6) if hasattr(k, 'fire') else None; return k
HIDEBR = P('#4a2a20', '#623a2c', 0.7, 0.3); MOONP = Paint('#c8a8f0', dark=1.0, glow=('#8868c8', 0.25))

def pathofglory():
    """The Path of Glory: the road the orcs paved with draenei bones, skulls and ribs along its kerbs, wrecked siege engines on the red banks
    either side, burning."""
    k = Town('lm_pl_glory', 930, SCORCHED)
    for i in range(12):
        y = -5.2 + i * 0.95; [k.box((0.72, 0.8, 0.13 + 0.03 * ((i + j) % 2)), (-1.1 + 0.74 * j + 0.2 * math.sin(i), y, 0), rot=(0, 0, k.r.uniform(-14, 14)), paint=BONEPAVE) for j in range(4)]
        for s in (-1, 1): X = s * 1.75 + 0.2 * math.sin(i); (k.skull(X, y, 0.12, 0.3, k.r.uniform(-30, 30)) if (i + s) % 3 == 0 and hasattr(k, 'skull') else k.tube([(X, y - 0.45, 0.12), (X + 0.06 * s, y + 0.45, 0.14)], 0.1, BONEW, n=5)); i % 3 == 1 and k.rib([(X, y, 0), (X + s * 0.25, y, 0.8), (X - s * 0.35, y, 1.5)], 0.13, BONEW)
    for s in (-1, 1): [k.ball(r, (s * x, y, -0.25), scale=(1.1, 1.3, 0.55), paint=HFGROUND, sub=2, jitter=0.14) for x, y, r in ((4.0, -2.4, 1.8), (4.4, 1.2, 2.2), (3.8, 4.2, 1.7))]
    def engine(x, y, z, t, s=1.0):
        m = k.mark(); k.box((2.4, 1.3, 0.4), (0, 0, 0.45), paint=FIRON); [k.cyl(0.52, 0.52, 0.2, (a * 0.85, b * 0.8 + 0.1, 0.5), rot=(90, 0, 0), n=10, paint=TIMBER_D) for a, b in ((-1, -1), (1, -1), (-1, 1))]; k.tube([(-1.0, 0, 0.9), (0.6, 0, 1.4), (1.7, 0, 1.85)], [0.42, 0.36, 0.42], GUNM, n=10); [k.tube([(x, 0, 0.98 + 0.3 * (x + 0.8)), (x + 0.12, 0, 1.02 + 0.3 * (x + 0.8))], 0.46, FSTEEL, n=10) for x in (-0.6, 0.4)]; [k.spike((a * 1.0, -0.65, 0.65), (0.2 * a, -1, 0.5), 0.7, 0.12, FSTEEL) for a in (-1, 0, 1)]; k.group(m, scale=s, rot=(6, -8, t)); k.group(m, loc=(x, y, z))
    engine(-4.3, 1.2, 0.8, -20); engine(4.4, 1.6, 0.85, 200); engine(-3.9, 4.4, 0.55, 40, 0.8)
    for x, y, t in ((4.1, -2.2, 20), (-4.0, -2.0, -16)): [k.tube([(x - 0.9 + 0.45 * i, y, 0.6), (x - 0.7 + 0.45 * i + 0.3 * (i % 2), y - 0.35, 1.9 + 0.35 * (i % 3))], [0.13, 0.03], TIMBER_D if i % 2 else BONEW, n=5) for i in range(5)]; k.tube([(x - 1.2, y - 0.1, 1.1), (x + 1.2, y - 0.1, 1.15)], 0.1, TIMBER_D, n=5)
    k.brazier(-2.6, -3.9, 0.7, 0, EMBERF, GLASSW, FIRON); k.brazier(2.7, -0.2, 0.7, 0, EMBERF, GLASSW, FIRON); return k
EMBERF = Paint('#ff7020', dark=1.0, glow=('#e04808', 0.32))

def atamal():
    """Ata'mal Terrace: the draenei's temple court: a square raised floor behind balustrades with round shields at its corners, curved prongs
    leaning in over it, fan-laid paving round and a plank bridge up, green crystals in the cracks."""
    k = Town('lm_pl_atamal', 931, ATAST); st = k.st; k.box((6.6, 5.4, 1.0), (0, 1.6, 0), paint=st.tones[0]); k.box((6.9, 5.7, 0.3), (0, 1.6, 0), paint=st.foot); k.box((6.7, 5.5, 0.16), (0, 1.6, 0.96), paint=st.trim); [k.box((0.98, 0.98, 0.08), (-2.5 + 1.02 * i, -0.4 + 1.02 * j, 1.1), rot=(0, 0, 0), paint=st.tones[(i * 2 + j) % 3]) for i in range(6) for j in range(5)]
    for p, q in (((-3.3, -1.1), (-1.0, -1.1)), ((1.0, -1.1), (3.3, -1.1)), ((3.3, -1.1), (3.3, 4.3)), ((-3.3, 4.3), (-3.3, -1.1)), ((3.3, 4.3), (-3.3, 4.3))):
        L = math.dist(p, q); n = max(2, round(L / 0.62)); a = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])); k.box((L, 0.34, 0.18), ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, 1.75), rot=(0, 0, a), paint=st.trim); [k.box((0.34, 0.28, 0.72), (p[0] + (q[0] - p[0]) * (i + 0.5) / n, p[1] + (q[1] - p[1]) * (i + 0.5) / n, 1.08), rot=(0, 0, a), paint=st.tones[i % 3]) for i in range(n)]
    for x, y in ((-3.3, -1.1), (3.3, -1.1), (-3.3, 4.3), (3.3, 4.3)): k.cyl(0.62, 0.55, 2.1, (x, y, 0), n=8, paint=st.tones[2]); k.cyl(0.7, 0.62, 0.22, (x, y, 2.05), n=8, paint=st.trim); (y < 0) and (k.cyl(0.5, 0.5, 0.2, (x, y - 0.5, 1.35), rot=(90, 0, 0), n=14, paint=BRONZE), k.cyl(0.22, 0.22, 0.28, (x, y - 0.5, 1.35), rot=(90, 0, 0), n=10, paint=st.trim))
    for x, y, l, h in ((-2.5, 3.6, 1.1, 3.4), (2.5, 3.6, -1.1, 3.4), (-4.4, 0.6, 0.9, 3.0), (4.4, 0.6, -0.9, 3.0), (-2.6, -3.0, 0.8, 2.6), (2.6, -3.0, -0.8, 2.6)):
        z = 1.0 if abs(x) == 2.5 else 0; k.cyl(0.42, 0.34, 0.4, (x, y, z), n=8, paint=st.foot); k.tube(spline([(x, y, z + 0.2), (x + l * 0.15, y, z + h * 0.45), (x + l * 0.6, y, z + h * 0.8), (x + l * 1.2, y, z + h)], 2), [0.32, 0.31, 0.29, 0.25, 0.19, 0.12, 0.02][:len(spline([(0, 0, 0)] * 4, 2))], ATAHORN, n=8); k.ring(0.36, z + h * 0.3, 0.16, (x + l * 0.08, y), n=8, paint=BRONZE)
    for i in range(6): k.box((1.7, 0.42, 0.1), (0, -1.4 - i * 0.44, 0.92 - 0.16 * i), rot=(-20, 0, 0), paint=OLDWOOD if i % 2 else PLANK)
    [k.tube([(s * 0.85, -1.2, 1.05), (s * 0.85, -4.0, 0.08)], 0.1, TIMBER_D, n=5) for s in (-1, 1)]
    for r in (1, 2):
        for i in range(5 + 2 * r): a = math.radians(200 + 140 * (i + 0.5) / (5 + 2 * r)); R = 2.6 + 0.85 * r; k.box((1.15, 0.8, 0.1), (math.cos(a) * R, -0.6 + math.sin(a) * R * 0.86, 0), rot=(0, 0, math.degrees(a) + 90), paint=st.tones[(i + r) % 3]) if abs(math.cos(a) * R) > 1.0 else None
    [k.cluster(x, y, z, 0.7, JADEC, 6) for x, y, z in ((-3.9, -1.8, 0), (3.8, 2.7, 0), (1.9, 3.3, 1.1))]; return k
JADEC = Paint('#4a7a5c', top='#7cb08c', dark=0.6, blotch=0.2, glow=('#2c6a48', 0.12))

def oronok():
    """Oronok's Farm: rails lashed between great curved tusks pen in the old orc's boars, his hide awning slung on four more, a fire."""
    k = Town('lm_pl_oronok', 932, SCORCHED)
    def pen(pts):
        for a, b in zip(pts, pts[1:]): L = math.dist(a, b); n = max(2, round(L / 1.1)); [k.cyl(0.13, 0.12, 1.1, (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, 0), n=6, paint=PALEL) for i in range(1, n)]; k.tube([(*a, 0.62), (*b, 0.62)], 0.13, THATCHN, n=6)
        for x, y in pts: k.tube([(x, y, 0), (x + 0.05, y - 0.08, 0.75), (x + 0.28, y - 0.1, 1.6)], [0.27, 0.24, 0.02], TUSKG, n=8)
    pen([(-0.6, -3.4), (1.2, -3.5), (3.0, -3.2), (4.3, -2.2)]); pen([(-4.4, -2.0), (-4.6, -0.4), (-4.0, 1.2), (-3.0, 2.4)]); pen([(4.6, 0.4), (4.4, 1.8), (3.4, 2.9)])
    for a in (-1, 1): k.tube([(a * 1.3, 0.6, 0), (a * 1.55, 0.6, 1.4), (a * 1.0, 0.6, 2.7)], [0.3, 0.26, 0.03], TUSKG, n=8); k.tube([(a * 1.2, 2.7, 0), (a * 1.45, 2.7, 1.5), (a * 0.9, 2.7, 3.0)], [0.3, 0.26, 0.03], TUSKG, n=8)
    k.fin([(-1.45, 1.6, 2.0), (0, 1.6, 1.75), (1.45, 1.6, 2.0)], [2.6, 2.3, 2.6], [0.07] * 3, HIDER2, side=(0, 1, 0)); k.crate(0.5, 2.2, 0.6, 10); k.barrel(-0.5, 2.3, 0.36); k.pots([(1.0, 1.4, 0.24)])
    (k.fire(-0.4, -0.7, 0.9) if hasattr(k, 'fire') else None); k.torch(-1.6, -3.3, 1.7) if hasattr(k, 'torch') else k.lamp(-1.6, -3.3, 1.7)
    def boar(x, y, t):
        m = k.mark(); k.ball(0.5, (0, 0, 0.62), scale=(1.45, 0.8, 0.85), paint=BOARH, sub=2); k.ball(0.32, (0.75, 0, 0.62), scale=(1.3, 0.85, 0.9), paint=BOARH, sub=2); k.cyl(0.13, 0.12, 0.12, (1.12, 0, 0.55), rot=(0, 90, 0), n=8, paint=P('#8a5a48', '#a47060')); [k.cyl(0.1, 0.08, 0.35, (a * 0.42, b * 0.24, 0), n=6, paint=BOARH) for a in (-1, 1) for b in (-1, 1)]; [k.spike((1.0, b * 0.17, 0.52), (0.5, b * 0.4, 1), 0.28, 0.05, BONEW) for b in (-1, 1)]; [k.spike((-0.5 + 0.22 * i, 0, 1.0), (-0.3, 0, 1), 0.24, 0.08, TIMBER_D) for i in range(5)]; k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    boar(2.4, -1.4, 160); boar(-2.6, -1.4, 20); boar(2.9, 1.0, -30); return k
PALEL = P('#a89464', '#c0ac7c', 0.72, 0.3); HIDER2 = P('#8a3c20', '#a8502e', 0.75, 0.3, var='#74301a')

def surgeneedle():
    """A surge needle: the blue flight's great dark ring hung in the sky, runes round its rim, hooked claws beneath, a hub of white light in
    it pouring a violet beam down its long spike into a cracked, glowing pit."""
    k = Town('lm_pl_surge', 933, NEEDLE); st = k.st; Z = 7.0; Y = 0.8; tilt = k.mark()
    k.lathe([(1.7, 0.1), (1.75, -0.2), (2.6, -0.35), (3.1, 0.0), (3.2, 0.5), (2.7, 0.75), (1.9, 0.55), (1.7, 0.1)], (0, 0, 0), 20, st.tones[1]); k.lathe([(3.22, 0.1), (3.34, 0.2), (3.34, 0.42), (3.2, 0.5)], (0, 0, 0), 20, st.trim); [k.box((0.3, 0.12, 0.24), (math.cos(a) * 2.75, math.sin(a) * 2.75, -0.3), rot=(0, 0, math.degrees(a) + 90), paint=RUNEB) for a in (i / 14 * math.tau for i in range(14))]
    k.cyl(1.72, 1.72, 0.1, (0, 0, 0.02), n=20, paint=BEAMW); k.cyl(1.62, 1.62, 0.08, (0, 0, 0.14), n=20, paint=BEAMW); k.ball(0.95, (0, 0, 0.1), scale=(1, 1, 0.5), paint=BEAMV, sub=2); [k.box((0.3, 0.3, 0.05), (math.cos(a) * 2.3, math.sin(a) * 2.3, 0.66), rot=(0, 0, math.degrees(a) + 90), paint=RUNEB) for a in (i / 14 * math.tau for i in range(14))]
    for i in range(6): a = i / 6 * math.tau + 0.4; c, s = math.cos(a), math.sin(a); k.fin([(c * 2.9, s * 2.9, 0.5), (c * 3.5, s * 3.5, 0.9), (c * 3.7, s * 3.7, 1.5)], [0.5, 0.36, 0.04], [0.3, 0.25, 0.04], st.trim, side=(-s, c, 0)); k.tube([(c * 2.4, s * 2.4, -0.3), (c * 2.3, s * 2.3, -1.2), (c * 1.4, s * 1.4, -1.9), (c * 1.1, s * 1.1, -1.4)], [0.3, 0.28, 0.2, 0.04], st.tones[0], n=6)
    for i in range(3): a = i / 3 * math.tau - 0.6; c, s = math.cos(a), math.sin(a); k.fin([(c * 1.6, s * 1.6, -0.2), (c * 1.0, s * 1.0, -2.2), (c * 0.35, s * 0.35, -4.2)], [0.7, 0.5, 0.05], [0.24, 0.2, 0.04], st.tones[2], side=(-s, c, 0))
    k.group(tilt, loc=(0, Y, Z)); k.lathe([(0.55, 0.1), (0.28, 1.5), (0.24, 5.0), (0.5, 6.9)], (0, Y, 0), 10, BEAMV)
    k.cyl(1.3, 1.2, 0.12, (0, Y, 0), n=12, paint=BEAMV); 
    for i in range(9): a = i / 9 * math.tau + 0.2; R = 1.75 + 0.25 * (i % 2); k.rock(0.62 + 0.18 * (i % 3), (math.cos(a) * R, Y + math.sin(a) * R, 0), paint=ICEDK, sub=1); i % 2 == 0 and k.shard(math.cos(a) * (R + 0.7), Y + math.sin(a) * (R + 0.7), 1.3 + 0.3 * (i % 3), 0.24, (math.cos(a) * 0.4, math.sin(a) * 0.4))
    return k

def templeoflife():
    """The Temple of Life: a stepped round floor of titan paving, inlaid with a gold wheel, three fluted columns with scrolled heads and gilt
    feet still up, one lintel across two of them, a fallen drum and black brambles strangling what's left."""
    k = Town('lm_pl_templelife', 934, LIFEST); st = k.st; Y = 0.6; z = k.plinth(4.2, 3, 0.2, Y, st); [k.box((0.24, 1.9, 0.05), (math.cos(a) * 1.35, Y + math.sin(a) * 1.35, z), rot=(0, 0, math.degrees(a) + 90), paint=LIFEGOLD) for a in (i / 8 * math.tau for i in range(8))]; k.cyl(2.5, 2.5, 0.04, (0, Y, z), n=20, paint=st.foot); k.hoop(2.45, z + 0.04, 0.07, (0, Y), paint=LIFEGOLD); k.hoop(1.2, z + 0.05, 0.06, (0, Y), paint=LIFEGOLD); k.cyl(0.7, 0.7, 0.07, (0, Y, z), n=8, paint=LIFEGOLD)
    def col(x, y, h=3.9):
        k.box((1.1, 1.1, 0.28), (x, y, z), paint=LIFEGOLD); k.lathe([(0.55, 0.28), (0.5, 0.45), (0.46, h * 0.5), (0.4, h * 0.86)], (x, y, z), 12, st.tones[2], wob=lambda i, r, q: (r * (1.0 if i % 2 else 0.86), q)); k.box((1.05, 0.8, 0.2), (x, y, z + h * 0.86), paint=st.trim); [k.cyl(0.27, 0.27, 0.84, (x + s * 0.5, y + 0.42, z + h * 0.87), rot=(90, 0, 0), n=10, paint=st.trim) for s in (-1, 1)]; [k.cyl(0.12, 0.12, 0.9, (x + s * 0.5, y + 0.45, z + h * 0.87), rot=(90, 0, 0), n=8, paint=LIFEGOLD) for s in (-1, 1)]; k.box((1.3, 1.05, 0.24), (x, y, z + h * 0.94), paint=st.tones[0])
    col(-2.7, -0.9); col(-1.6, 3.2); col(1.4, 3.3); m = k.mark(); k.box((4.6, 1.1, 0.75), (0, 0, 0), paint=st.tones[1]); k.box((4.3, 1.2, 0.22), (0, 0, 0.75), paint=st.trim); k.box((4.4, 1.16, 0.14), (0, 0, 0.3), paint=LIFEGOLD); k.group(m, loc=(-0.1, 3.25, z + 3.9)); col(1.3, -1.7, 3.4)
    m = k.mark(); k.lathe([(0.6, 0), (0.55, 2.0), (0.62, 3.0)], (0, 0, 0), 12, st.tones[2], wob=lambda i, r, q: (r * (1.0 if i % 2 else 0.86), q)); k.group(m, rot=(0, 58, 24)); k.group(m, loc=(2.9, 1.6, 0.4))
    for x, y, h, l in ((2.6, -0.6, 3.6, 0.5), (3.4, 0.6, 2.8, -0.6), (3.6, -1.8, 1.8, 0.4)):
        p = spline([(x, y, 0), (x - l, y + 0.2, h * 0.35), (x + l * 0.6, y - 0.1, h * 0.7), (x - l * 0.5, y, h)], 3); k.tube(p, [0.24 * (1 - 0.8 * i / (len(p) - 1)) for i in range(len(p))], BRAMB, n=6); [k.tube([p[q], (p[q][0] + d * 0.7, p[q][1] - 0.2, p[q][2] + 0.45), (p[q][0] + d * 1.0, p[q][1] - 0.3, p[q][2] + 0.2)], [0.12, 0.07, 0.02], BRAMB, n=5) for q, d in ((3, 1), (5, -1), (7, 1))]
    k.snow([(-0.1, 3.25, z + 4.85, 0.9, 0.16), (-3.6, 2.2, 0.2, 0.8, 0.22), (3.4, 2.9, 0, 1.0, 0.3)]); return k

def cathedral():
    """The Cathedral of Darkness: the Lich King's church: tier on tier of ribbed saronite plates closing to a needle, a steep stair up to its
    cold blue door between two finned bastions, bladed walls reaching round."""
    k = Town('lm_pl_cathedral', 935, SAR); st = k.st; Y = 2.2
    for z0, z1, r0, r1, n in ((0, 1.9, 3.3, 3.1, 12), (1.9, 4.6, 2.6, 2.0, 10), (4.6, 6.9, 1.8, 1.2, 9), (6.9, 9.0, 1.05, 0.55, 8)):
        k.lathe([(r0, z0), (r0 * 0.92, z0 + (z1 - z0) * 0.6), (r1 * 1.12, z1 - 0.12), (r1 * 1.18, z1)], (0, Y, 0), n * 2, st.tones[1]); k.ring(r1 * 1.24, z1 - 0.1, 0.16, (0, Y), n=n * 2, paint=SARE)
        for i in range(n): a = i / n * math.tau + (0.5 / n * math.tau); c, s = math.cos(a), math.sin(a); k.fin([(c * r0 * 1.05, Y + s * r0 * 1.05, z0), (c * r0 * 1.16, Y + s * r0 * 1.16, z0 + (z1 - z0) * 0.55), (c * r1 * 1.2, Y + s * r1 * 1.2, z1), (c * r1 * 1.42, Y + s * r1 * 1.42, z1 + (z1 - z0) * 0.42)], [r0 * 0.24, r0 * 0.24, r0 * 0.18, 0.03], [r0 * 0.14, r0 * 0.14, r0 * 0.1, 0.03], st.trim if i % 2 else SARE, side=(-s, c, 0))
    k.fin([(0, Y, 8.8), (0, Y, 10.4), (0, Y, 12.6)], [1.0, 0.5, 0.03], [0.9, 0.4, 0.03], st.trim, sharp=True); [k.box((0.24, 0.12, 0.8), (math.cos(a) * 2.3, Y + math.sin(a) * 2.3, 2.9), rot=(0, 0, math.degrees(a) + 90), paint=SOULB) for a in (math.radians(q) for q in (-135, -45, -165, -15))]
    F = Y - 2.65; k.prism([(-0.85, 1.9), (0.85, 1.9), (0.85, 3.5), (0, 4.7), (-0.85, 3.5)], F - 0.2, F + 0.9, st.tones[0]); k.prism([(-0.5, 1.9), (0.5, 1.9), (0.5, 3.2), (0, 4.0), (-0.5, 3.2)], F - 0.28, F, SOULB); [k.fin([(s * 0.72, F - 0.3, 1.9), (s * 0.78, F - 0.32, 3.5), (0, F - 0.3, 4.9)], [0.3] * 3, [0.3] * 3, SARE) for s in (-1, 1)]
    n = 10; [k.box((1.9, 0.36, 1.9 * (n - i) / n), (0, F - 0.4 - i * 0.33, 0), paint=st.tones[i % 2]) for i in range(n)]
    for s in (-1, 1):
        k.box((1.5, 3.2, 2.0), (s * 1.9, -1.9, 0), paint=st.tones[1], taper=0.94); k.box((1.65, 3.3, 0.25), (s * 1.9, -1.9, 1.95), paint=st.trim); [k.fin([(s * 1.9 + u, -3.55, 0), (s * 1.9 + u, -3.8, 1.3), (s * 1.9 + u, -3.6, 2.5)], [0.32, 0.3, 0.05], [0.4, 0.34, 0.05], SARE) for u in (-0.5, 0, 0.5)]; k.brazier(s * 1.9, -3.0, 0.6, 2.1, SOULB, BEAMW, IRON)
        k.ironwall(*(((-6.6, 0.4), (-3.4, 1.0)) if s < 0 else ((3.4, 1.0), (6.6, 0.4))), 3.2); [k.blade(s * x, 0.6, 0, h, s * 0.8, 0.8) for x, h in ((6.8, 5.2), (5.0, 4.2))]
    return k

ALL = { 'silverwing': silverwing, 'thalassian': thalassian, 'arcane': arcanepinnacle, 'baeldun': baeldun, 'ratchet': ratchet, 'fray': frayisland, 'greatgate': greatgate, 'mudsprocket': mudsprocket, 'swarm': swarmpillar, 'valorsrest': valorsrest, 'glory': pathofglory,
    'atamal': atamal, 'oronok': oronok, 'surge': surgeneedle, 'templelife': templeoflife, 'cathedral': cathedral }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
