# The places a second look found missing in Outland and Northrend (lm_named3.py says how, and has the old world's), each after WoW's
# picture of it (docs/landmark-census.md).
#
#   python scripts/blender/lm_named4.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_named3
from lm_named3 import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
MAUL = Stone('#8a7a84', '#7a6c78', '#988890', '#a6969c', '#645862', '#443a44'); MAULW = P('#6e3e2a', '#8e563c', 0.62, 0.35, var='#5a3020'); MAULR = P('#94241c', '#b03a2c', 0.75, 0.3); STEELB = P('#a8a4a8', '#cac6c8', 0.65, 0.25)
BEARW = P('#5e4c40', '#786456', 0.62, 0.35, var='#4e3e34'); BEARD = P('#42362e', '#56483e', 0.65, 0.3); BEARR = Roof('#646662', '#54564f', '#463a34'); BEARS = Stone('#7e8078', '#6e7069', '#8c8e84', '#9a9c90', '#585a52', '#3a3c36')
VORD = Paint('#645a52', top='#887c70', dark=0.5, blotch=0.4, var='#544a44'); VORDM = P('#4a6426', '#668434', 0.58, 0.45, var='#3c5420'); VORDIN = P('#3a2a1c', '#54402c', 0.6, 0.4, var='#6a2a20')
SPEARW = P('#564c42', '#70645a', 0.62, 0.4, var='#483e36'); SPEARD = P('#3a322e', '#4e443e', 0.65, 0.3); SPEARR = P('#5c2a2a', '#743a38', 0.65, 0.4, var='#4a2020'); SPEARF = P('#5a4a4a', '#746262', 0.6, 0.3)
IVTI = Stone('#66705e', '#586252', '#747e6a', '#848e78', '#485042', '#2e342a'); IVRK = Paint('#6a5c42', top='#6e7a3c', dark=0.5, blotch=0.4, var='#5a4e38'); PLANK = P('#8a6a48', '#a88660', 0.72, 0.35, var='#745638'); CANV = P('#c8b8a4', '#ded0be', 0.8, 0.15)
SCARLET = Stone('#c0c4bc', '#b0b4ae', '#ced2c8', '#dcdfd4', '#8e938c', '#5e635e'); SCARB = P('#94201a', '#b43028', 0.8, 0.2)
CRIMST = Stone('#d0ccc4', '#c0bcb6', '#dedad2', '#e8e4dc', '#9c9892', '#6c6864'); CRIMG = Paint('#8c2014', top='#b8402a', dark=0.85, glow=('#7a1c10', 0.12)); CRIMC = P('#8c1210', '#ac201a', 0.85, 0.15); CRIMGOLD = P('#c89430', '#e8b84c', 0.8, 0.15)
KULST = Stone('#8a9a84', '#7a8a76', '#98a890', '#a8b69c', '#5e6e5c', '#3a463a'); KULSK = Paint('#a8b496', top='#c8d0b0', dark=0.5, blotch=0.3, var='#8e9a7e'); KULRK = Paint('#34465e', top='#5c7690', dark=0.5, blotch=0.35, var='#2c3a50')
BRIDGE = Stone('#8a7480', '#7a6672', '#98828c', '#a8929a', '#5e4c58', '#3e323c'); BRGOLD = P('#a8743c', '#cc985a', 0.68, 0.3)
ZIMST = Stone('#76847c', '#68766f', '#84928a', '#94a298', '#505c56', '#343e3a')
NOZB = Paint('#b0a690', top='#ccc2aa', dark=0.55, blotch=0.25, var='#968c76'); NOZC = Paint('#6e6350', dark=0.8); NOZF = Paint('#3c8cff', dark=1.0, glow=('#2468e8', 0.34)); NOZL = Paint('#c8e8ff', dark=1.0, glow=('#80b8f0', 0.36))
FLESHG = Paint('#5ac83c', dark=1.0, glow=('#38a020', 0.24)); FLESHP = Stone('#4c6068', '#40525a', '#586e76', '#66808a', '#34444c', '#202c32'); FLESHF = P('#8c4a48', '#a86460', 0.6, 0.35)

def maultower():
    """Northmaul Tower: the ogres' watchtower: two fat leaning legs of piled stone under a deck of red-stained planks, a chain and a
    cage hung between them over a fire, great steel blades and a horned mast out of the top."""
    k = Town('lm_pl_maultower', 960, MAUL); st = k.st; Y = 0.6
    for s in (-1, 1):
        for b in (-1, 1):
            for i in range(8): t = i / 8; k.cyl(0.78 - 0.24 * t, 0.74 - 0.24 * t, 0.62, (s * (2.3 - 1.25 * t), Y + b * (1.2 - 0.5 * t), 0.58 * i), rot=(0, s * -13, 0), n=9, paint=st.tones[(i + b) % 3], jitter=0.05)
        k.tube([(s * 1.9, Y - 2.1, 0), (s * 1.75, Y - 1.9, 5.0)], [0.26, 0.22], MAULW, n=7); [k.box((0.62, 0.62, 0.25), (s * (1.88 - 0.03 * j), Y - 2.08 + 0.04 * j, z), paint=MAULR) for j, z in enumerate((0.9, 2.6, 4.0))]
    k.box((4.4, 3.9, 0.5), (0, Y, 4.6), rot=(0, 5, 0), paint=MAULW); [k.box((4.7, 0.4, 0.85), (0, Y + b * 1.95, 4.95), rot=(0, 5, 0), paint=MAULW) for b in (-1, 1)]; [k.box((0.4, 3.9, 0.85), (s * 2.3, Y, 4.95 - s * 0.2), paint=MAULW) for s in (-1, 1)]; [k.box((0.3, 0.5, 0.95), (x, Y - 2.0, 4.92 - x * 0.09), rot=(0, 5, 0), paint=MAULR) for x in (-1.6, 0.2, 1.7)]
    k.fin([(-1.3, Y - 2.2, 4.9), (0, Y - 2.25, 4.3), (1.3, Y - 2.2, 4.7)], [0.5, 1.3, 0.5], [0.08] * 3, MAULR, side=(0, 0, 1))
    for x, h, l in ((1.4, 2.1, 0.7), (1.9, 1.7, 1.0), (0.8, 2.3, 0.3)): k.fin([(x, Y + 1.0, 5.2), (x + l * 0.5, Y + 1.0, 5.2 + h * 0.6), (x + l, Y + 1.0, 5.2 + h)], [0.6, 0.55, 0.03], [0.16, 0.14, 0.03], STEELB)
    k.tube([(-1.4, Y - 0.4, 5.2), (-2.0, Y - 0.6, 6.6), (-2.9, Y - 0.7, 7.9)], [0.3, 0.22, 0.05], TUSK, n=7); k.tube([(0.9, Y - 0.8, 5.2), (1.0, Y - 0.8, 7.0)], [0.26, 0.24], MAULW, n=7); k.skull(1.0, Y - 1.0, 6.9, 0.42); k.tube([(1.0, Y - 0.8, 7.0), (-0.6, Y - 0.8, 6.1), (-2.7, Y - 0.7, 7.6)], 0.06, IRON, n=4); [k.fin([(-2.8 + 0.3 * i, Y - 0.7, 7.6 - 0.4 * i), (-2.9 + 0.3 * i, Y - 0.75, 7.0 - 0.4 * i)], [0.36, 0.05], [0.06, 0.04], MAULR) for i in range(3)]
    k.tube([(0, Y - 0.2, 4.6), (0, Y - 0.2, 3.3)], 0.06, IRON, n=4); [k.box((1.0, 0.8, 0.08), (0, Y - 0.2, z), paint=IRON) for z in (2.3, 3.25)]; [k.tube([(a, Y - 0.2 + b, 2.3), (a, Y - 0.2 + b, 3.3)], 0.045, IRON, n=4) for a in (-0.45, -0.15, 0.15, 0.45) for b in (-0.36, 0.36)]
    k.fire(0, Y - 0.6, 1.0); k.tube([(-3.7, -1.0, 0), (-3.7, -1.0, 2.6)], 0.13, IRON, n=5); k.box((1.5, 0.12, 0.14), (-3.7, -1.0, 2.4), paint=IRON); [k.fin([(-3.7 + s * 0.45, -1.05, 2.35), (-3.7 + s * 0.5, -1.1, 1.6)], [0.6, 0.45], [0.07, 0.05], MAULR) for s in (-1, 1)]
    [k.tube([(x, y, 0), (x + 0.15, y - 0.4, 1.0)], [0.16, 0.01], TUSK, n=5) for x, y in ((3.4, -1.2), (3.9, -0.7), (-2.8, -2.2))]; k.rock(0.6, (3.6, 1.8, 0), paint=st.tones[1]); return k

def bearpost():
    """Evergreen Trading Post: the trappers' tower of whole logs notched at the corners, a deck round its head on struts, a stone-shingled
    roof on posts, and on the ridge the carved head of a bear; stacked logs, a fire in a ring of stones, a low rail."""
    k = Town('lm_pl_bearpost', 961, BEARS); Y = 1.2; n = 13; r = 0.21
    for i in range(n):
        w = 1.42 - 0.02 * i; z = r + i * r * 1.86; o = 0.32 if i % 2 else 0.42
        for s in (-1, 1): k.tube([(-w - o, Y + s * w, z), (w + o, Y + s * w, z)], r, BEARW, n=7); k.tube([(s * w, Y - w - o, z + r * 0.9), (s * w, Y + w + o, z + r * 0.9)], r, BEARW, n=7)
        for s in (-1, 1): [k.cyl(r * 0.8, r * 0.8, 0.04, (q * (w + o) + (0 if q > 0 else -0.04), Y + s * w, z), rot=(0, 90, 0), n=7, paint=LOGEND) for q in (-1, 1)]
    k.box((2.5, 2.5, n * r * 1.86), (0, Y, 0), paint=BEARD); T = n * r * 1.86 + 0.2; k.box((0.95, 0.3, 1.6), (0, Y - 1.55, 0.05), paint=VOID); [k.box((0.2, 0.4, 1.8), (s * 0.58, Y - 1.6, 0), paint=BEARW) for s in (-1, 1)]; k.box((1.4, 0.4, 0.22), (0, Y - 1.6, 1.7), paint=BEARW); [k.box((1.3, 0.4, 0.16 * (3 - i)), (0, Y - 1.95 - 0.35 * i, 0), paint=BEARW) for i in range(3)]
    k.box((4.0, 4.0, 0.18), (0, Y, T), paint=BEARW); [k.tube([(a * 1.4, Y + b * 1.4, T - 1.0), (a * 1.95, Y + b * 1.95, T)], 0.12, BEARD, n=5) for a in (-1, 1) for b in (-1, 1)]
    for a in (-1, 1):
        for b in (-1, 1): k.tube([(a * 1.55, Y + b * 1.55, T), (a * 1.45, Y + b * 1.45, T + 1.7)], 0.17, BEARW, n=7)
    for i in range(4):
        m = k.mark(); [k.tube([(-1.9, -1.9, z), (1.9, -1.9, z)], 0.08, BEARW, n=5) for z in (0.35, 0.7)]; k.group(m, rot=(0, 0, 90 * i)); k.group(m, loc=(0, Y, T))
    m = k.mark(); k.pitched(1.65, T + 1.7, 1.7, -2.1, 2.1, BEARR, rows=5, over=0.45, sag=0.12, ends=BEARD); k.group(m, loc=(0, Y, 0)); [k.tube([(s * 2.2, y, T + 1.4), (0, y, T + 3.5), (-s * 0.35, y, T + 3.85)], 0.15, BEARW, n=6) for s in (-1, 1) for y in (Y - 2.2, Y + 2.2)]
    m = k.mark(); k.ball(0.52, (0, 0, 0), scale=(1, 1, 0.9), paint=BEARW, sub=2); k.ball(0.3, (0, -0.5, -0.12), scale=(0.9, 1.1, 0.75), paint=BEARW, sub=2); k.ball(0.1, (0, -0.82, 0), paint=VOID, sub=1); [k.ball(0.17, (s * 0.36, 0.02, 0.42), paint=BEARW, sub=1) for s in (-1, 1)]; [k.ball(0.07, (s * 0.2, -0.43, 0.14), paint=VOID, sub=1) for s in (-1, 1)]; k.group(m, scale=1.25); k.group(m, loc=(0, Y - 2.3, T + 4.0))
    k.logs(3.3, 0.2, 3, 2.6, 0.28, 62); k.logs(-3.4, 2.4, 3, 2.4, 0.26, 96); k.fire(-2.4, -2.0, 0.9); [k.tube([(x, y, 0.18), (x + dx, y + dy, 0.18)], 0.18, BEARW, n=6) for x, y, dx, dy in ((-3.9, -2.4, 0.5, -0.9), (-1.6, -3.2, 0.9, 0.4))]; k.fence([(1.4, -3.4), (3.4, -2.9), (4.6, -1.8)], BEARW, 0.6); k.crate(2.2, -1.2, 0.7, 14); return k

def vordheart():
    """Vordrassil's Heart: the end of a limb of the world tree that was felled, lying where it dropped: a hollow trunk thrice a man's
    height across, its broken rim standing up in tongues of wood, moss round the red dark inside, a root like a stair at its lip."""
    k = Town('lm_pl_vordheart', 962, BEARS); n = 24; Y = 0.0; C = 2.5
    def ring_(y, r, wob=0.0): return [(math.cos(i / n * math.tau) * r * (1 + wob * math.sin(i * 2.9)), y, C + math.sin(i / n * math.tau) * r * (1 + wob * math.sin(i * 2.9))) for i in range(n)]
    L = [ring_(0.2, 2.35, 0.03), ring_(-0.1, 3.0, 0.06), ring_(1.4, 2.95, 0.07), ring_(3.8, 2.7, 0.08), ring_(6.2, 2.3, 0.08), ring_(6.8, 1.2, 0.1)]; v = [p for q in L for p in q]
    k.mesh(v, [[j * n + i, j * n + (i + 1) % n, j * n + n + (i + 1) % n, j * n + n + i] for j in range(len(L) - 1) for i in range(n)] + [list(range((len(L) - 1) * n, len(L) * n))], VORD)
    for j, (r, y, p) in enumerate(((2.4, 0.15, VORDM), (1.75, 0.9, VORDIN), (1.2, 1.5, VORDIN))): k.mesh(ring_(y, r) + ring_(y + 0.7, r * 0.72), [[i, i + n, (i + 1) % n + n, (i + 1) % n] for i in range(n)], p)
    k.mesh(ring_(1.35, 1.3), [list(range(n))[::-1]], VOID)
    for i in range(15): a = math.radians(-20 + 220 * i / 14); h = 1.7 + 0.55 * math.sin(i * 2.4) + (0.8 if 4 < i < 11 else 0); c, s = math.cos(a), math.sin(a); k.fin([(c * 2.6, 0.5, C + s * 2.6), (c * (2.7 + h * 0.5), -0.1, C + s * (2.7 + h * 0.5)), (c * (2.4 + h), -0.6, C + s * (2.4 + h))], [1.5, 1.35, 0.55], [0.5, 0.4, 0.14], VORD, side=(-s, 0, c))
    for a in (30, 75, 120, 165, 250, 300): t = math.radians(a); k.ball(0.55, (math.cos(t) * 2.5, -0.1, C + math.sin(t) * 2.5), scale=(1.3, 0.6, 1.0), paint=VORDM, sub=2, jitter=0.16)
    for y in (2.4, 4.6): k.ball(1.2, (0.3, y, C + 2.5), scale=(1.3, 1.4, 0.35), paint=VORDM, sub=2, jitter=0.15)
    k.tube(spline([(2.6, 0.3, 1.8), (3.4, -0.9, 1.2), (2.8, -2.2, 0.7), (1.2, -3.0, 0.3), (0.4, -3.6, 0.0)], 3), [0.75, 0.72, 0.68, 0.62, 0.58, 0.54, 0.5, 0.44, 0.38, 0.3, 0.22, 0.14, 0.05], VORD, n=8)
    for x0, x1, y in ((-2.4, -4.4, 1.6), (2.4, 4.6, 3.0), (-2.2, -4.0, 4.6)): k.tube([(x0, y, 1.6), ((x0 + x1) / 2, y - 0.3, 1.1), (x1, y - 0.7, -0.1)], [0.6, 0.42, 0.1], VORD, n=7)
    for x, y, r in ((-3.4, -1.6, 0.9), (-2.3, -2.4, 0.6), (4.2, -1.8, 0.6)): k.rock(r, (x, y, 0), paint=Paint('#58688c', top='#7486a8', dark=0.55, blotch=0.3))
    k.bush(-4.4, 0.0, 0.5); return k

def speartower():
    """Ember Spear Tower: the vrykul's timber watchtower, planks between great corner posts on iron-shod feet, a pointed door, a gallery
    of jutting beams, and the steep gabled head with red tile cheeks and a stave crown."""
    k = Town('lm_pl_speartower', 963, SCORCHED); Y = 0.6; H = 4.6
    k.box((2.7, 2.5, H), (0, Y, 0.3), paint=SPEARW, taper=0.94); [k.box((0.05, 0.08, H - 0.1), (-1.1 + i * 0.31, Y - 1.27, 0.35), rot=(2, 0, 0), paint=SPEARD) for i in range(8)]
    for a in (-1, 1):
        for b in (-1, 1): k.box((0.85, 0.85, 0.75), (a * 1.45, Y + b * 1.35, 0), paint=SPEARF, taper=0.8); k.tube([(a * 1.45, Y + b * 1.35, 0.3), (a * 1.25, Y + b * 1.2, 2.8), (a * 1.35, Y + b * 1.25, H + 0.4)], [0.3, 0.25, 0.28], SPEARD, n=6)
    for z, w in ((2.0, 3.0), (3.5, 3.4)): [k.box((w + 0.5, 0.26, 0.34), (0, Y + b * 1.4, z), paint=SPEARD) for b in (-1, 1)]; [k.box((0.26, w + 0.3, 0.34), (a * 1.45, Y, z), paint=SPEARD) for a in (-1, 1)]
    F = Y - 1.42; k.prism([(-0.55, 0.1), (0.55, 0.1), (0.5, 1.1), (0, 1.75), (-0.5, 1.1)], F - 0.1, F + 0.4, VOID); [k.tube(spline([(s * 0.85, F - 0.25, 0), (s * 0.7, F - 0.25, 1.1), (s * -0.12, F - 0.25, 2.2)], 3), 0.17, SPEARD, n=5) for s in (-1, 1)]; [k.box((1.1, 0.35, 0.12 * (3 - i)), (0, F - 0.35 - 0.33 * i, 0), paint=SPEARD) for i in range(3)]
    k.box((4.3, 3.9, 0.22), (0, Y, H + 0.3), paint=SPEARW); [k.box((0.3, 0.85, 0.24), (-1.9 + i * 0.54, Y - 2.1, H + 0.42 + 0.1 * (i % 2)), rot=(-16, 0, (i - 3.5) * 3), paint=SPEARD if i % 2 else SPEARW) for i in range(8)]; [k.box((0.8, 0.3, 0.24), (s * 2.3, Y - 1.4 + i * 0.7, H + 0.46), rot=(0, s * -14, 0), paint=SPEARD) for s in (-1, 1) for i in range(5)]; [k.tube([(s * 1.3, Y - 1.3, H - 0.9), (s * 1.9, Y - 1.8, H + 0.35)], 0.14, SPEARD, n=5) for s in (-1, 1)]
    G = H + 0.5; k.prism([(-1.35, G), (1.35, G), (1.3, G + 1.1), (0, G + 2.6), (-1.3, G + 1.1)], Y - 1.15, Y + 1.3, SPEARW); k.prism([(-0.42, G + 0.1), (0.42, G + 0.1), (0.36, G + 0.9), (0, G + 1.4), (-0.36, G + 0.9)], Y - 1.24, Y - 1.1, VOID)
    for s in (-1, 1):
        [k.box((0.16, 0.62, 0.62), (s * (1.62 - 0.26 * j), Y - 0.95 + 0.6 * i, G + 0.35 + 0.42 * j), rot=(0, s * -(12 + 14 * j), 0), paint=SPEARR) for j in range(4) for i in range(4)]
        for i in range(6): t = i / 5; k.box((0.3, 0.28, 0.75), (s * (1.5 - 1.36 * t), Y - 1.4 - 0.012 * i, G + 0.7 + 1.62 * t), rot=(0, s * (-34 + 20 * t), 0), paint=SPEARW)
        k.tube([(s * 1.62, Y - 1.3, G - 0.1), (s * 1.58, Y - 1.3, G + 0.7)], 0.15, SPEARD, n=5)
    k.box((0.4, 0.44, 1.1), (0, Y - 1.45, G + 2.3), paint=SPEARD, taper=0.7); k.box((0.3, 2.6, 0.3), (0, Y, G + 2.5), paint=SPEARD); k.fire(2.6, -2.0, 0.6); [k.tube([(x, y, 0), (x * 1.06, y - 0.5, 1.4)], [0.15, 0.02], LOGEND, n=5) for x, y in ((-2.6, -1.8), (-3.2, -1.4), (3.4, -0.8))]; return k

def ivald():
    """Ivald's Ruin: the dig round a titan's pillar: a pit with plank decks on poles, awnings and ladders about a kneeling stone giant with
    the great carved bowl of its column standing over everything, timber cranes at the edge with hook and chain."""
    k = Town('lm_pl_ivald', 964, IVTI); st = k.st; Y = 1.2
    for i in range(16): a = math.radians(-40 + 260 * i / 15); q = 0.8 + 0.35 * ((i * 0.618) % 1); k.crag(math.cos(a) * 5.6, Y + math.sin(a) * 4.4, 1.35 * q, 1.7 * q, IVRK)
    k.mesh([(math.cos(i / 20 * math.tau) * 5.0, Y - 0.2 + math.sin(i / 20 * math.tau) * 3.9, 0.05) for i in range(20)], [list(range(20))], P('#3e3426', '#544734', 0.65, 0.35))
    k.box((2.3, 2.0, 1.0), (0.3, Y + 0.4, 0), paint=st.tones[0], taper=0.86); k.box((2.4, 2.1, 0.25), (0.3, Y + 0.4, 0.95), paint=st.trim); k.ball(1.0, (0.2, Y + 0.3, 1.9), scale=(1.1, 0.95, 0.95), paint=st.tones[1], sub=2, jitter=0.08); k.ball(0.55, (-0.1, Y - 0.55, 2.7), paint=st.tones[2], sub=2, jitter=0.05); [k.tube([(0.2 + s * 0.8, Y, 2.5), (0.2 + s * 1.35, Y - 0.5, 1.8), (0.2 + s * 0.8, Y - 1.0, 1.2)], [0.42, 0.34, 0.36], st.tones[2], n=8) for s in (-1, 1)]
    k.lathe([(0.75, 0), (0.6, 0.3), (0.52, 2.0), (0.5, 4.3), (0.66, 4.5)], (0.4, Y + 1.4, 1.0), 12, st.tones[1]); k.ring(0.85, 5.5, 0.3, (0.4, Y + 1.4)); k.lathe([(0.5, 5.8), (0.95, 6.3), (1.2, 7.3), (1.28, 7.8), (1.0, 7.75), (0.9, 7.2)], (0.4, Y + 1.4, 0), 14, st.tones[2]); [k.ring(q, z, 0.2, (0.4, Y + 1.4), n=14, paint=st.foot) for q, z in ((1.1, 6.65), (1.24, 7.3))]; [k.box((0.7, 0.6, 0.4), (0.4 + math.cos(a), Y + 1.4 + math.sin(a), 7.75), rot=(0, 0, math.degrees(a) + 90), paint=st.trim) for a in (0.6, 2.0, 3.6)]
    for x, y, w, d, z, t in ((-2.7, -0.7, 2.6, 1.8, 0.95, 8), (0.4, -1.5, 3.4, 1.5, 0.85, -4), (3.1, 0.0, 2.4, 2.2, 1.0, 14), (-2.6, 2.4, 1.8, 2.2, 1.5, -10), (3.0, 3.4, 1.8, 1.8, 2.3, 6)):
        m = k.mark(); [k.box((w / 6 * 0.95, d, 0.1), (-w / 2 + (i + 0.5) * w / 6, 0, z), rot=(0, 0, k.r.uniform(-2, 2)), paint=PLANK) for i in range(6)]; [k.tube([(a * w * 0.44, b * d * 0.44, 0), (a * w * 0.44, b * d * 0.44, z + 0.35)], 0.09, TIMBER, n=5) for a in (-1, 1) for b in (-1, 1)]; k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    for x, y, z in ((-2.9, -0.6, 1.0), (3.3, 0.2, 1.05), (3.0, 3.4, 2.35)): k.box((1.7, 1.3, 0.08), (x, y, z + 1.25), rot=(8, 0, 6), paint=CANV); [k.tube([(x + a * 0.75, y + b * 0.55, z), (x + a * 0.75, y + b * 0.55, z + 1.25 + b * 0.08)], 0.06, TIMBER, n=4) for a in (-1, 1) for b in (-1, 1)]
    for x, y, s in ((-4.7, 3.4, 1), (4.9, 1.8, -1)):
        m = k.mark(); [k.tube([(a * 0.8, b * 0.8, 0), (a * 0.4, b * 0.4, 3.0)], 0.14, BEARW, n=6) for a in (-1, 1) for b in (-1, 1)]; [k.box((1.5 - 0.35 * z, 1.5 - 0.35 * z, 0.16), (0, 0, z), paint=BEARW) for z in (0.8, 1.9, 2.95)]; k.tube([(-1.2, 0, 2.7), (2.4, 0, 4.0)], 0.17, BEARW, n=6); k.cyl(0.4, 0.4, 0.5, (-0.25, 0.25, 3.3), rot=(90, 0, 0), n=9, paint=IRON); k.tube([(2.3, 0, 4.0), (2.3, 0, 2.4)], 0.05, ROPE, n=4); k.tube([(2.3, 0, 2.4), (2.55, 0, 2.1), (2.3, 0, 1.85), (2.1, 0, 2.05)], 0.09, IRON, n=5); k.group(m, rot=(0, 0, -20 if s > 0 else 205)); k.group(m, loc=(x, y, 0.4))
    k.crate(-1.4, -3.4, 0.7, 14); k.barrel(-0.5, -3.6, 0.36); return k

def scarlettower():
    """Scarlet Tower: the Onslaught's fat round tower of white stone: a spreading foot, a band of tall slits, corbels under six great
    flared teeth, and a low round wall with square posts about it."""
    k = Town('lm_pl_scarlettower', 965, SCARLET); st = k.st; Y = 1.2
    for a0, a1 in ((-60, 238),): n = 22; [(k.box((0.55, 0.86, 1.05), (math.cos(math.radians(a)) * 3.9, Y + math.sin(math.radians(a)) * 3.9, 0), rot=(0, 0, a), paint=st.tones[i % 3]), k.box((0.72, 0.92, 0.18), (math.cos(math.radians(a)) * 3.9, Y + math.sin(math.radians(a)) * 3.9, 1.0), rot=(0, 0, a), paint=st.trim)) for i, a in enumerate(a0 + (a1 - a0) * (j + 0.5) / n for j in range(n))]
    for a in (-62, 240, 90, 20, 160): k.box((0.95, 0.95, 1.6), (math.cos(math.radians(a)) * 3.95, Y + math.sin(math.radians(a)) * 3.95, 0), rot=(0, 0, a), paint=st.tones[2], taper=0.86); k.box((1.0, 1.0, 0.22), (math.cos(math.radians(a)) * 3.95, Y + math.sin(math.radians(a)) * 3.95, 1.55), rot=(0, 0, a), paint=st.trim)
    k.drum(2.45, 2.2, 0, 1.3, 2, n=16, at=(0, Y)); k.ring(2.35, 1.25, 0.25, (0, Y)); k.drum(2.2, 1.8, 1.4, 5.4, 6, n=16, at=(0, Y)); k.ring(2.05, 3.5, 0.2, (0, Y)); k.ring(1.95, 4.0, 0.16, (0, Y), paint=st.foot); [k.box((0.2, 0.26, 0.95), (math.cos(a) * 1.93, Y + math.sin(a) * 1.93, 4.25), rot=(0, 0, math.degrees(a)), paint=VOID) for a in (i / 12 * math.tau + 0.26 for i in range(12))]
    k.corbels(1.95, 5.15, 20, (0, Y)); k.ring(2.15, 5.45, 0.3, (0, Y)); k.merlons(2.15, 5.75, 6, (0, Y), h=1.5, flare=1.3, thick=0.7, fill=0.72); k.cyl(1.7, 1.7, 0.1, (0, Y, 5.8), n=16, paint=st.foot)
    k.round_door(Y - 2.35, 1.0, 1.9); k.slabs(2.0, 7, (0, -2.6)); [k.box((0.9, 0.1, 1.9), (s * 1.3, Y - 2.05, 2.0), rot=(3, 0, s * 32), paint=SCARB) for s in (-1, 1)]; k.fence([(-4.6, -2.4), (-3.2, -3.2), (-1.8, -3.6)]); k.fence([(2.0, -3.6), (3.6, -3.0)]); return k

def crimson():
    """The Crimson Cathedral at Onslaught Harbor: three white towers drawn up to needle spires, the middle one tallest over a deep door,
    long red lancet windows, buttresses splayed like the sides of a tent, and a red carpet edged in gold down a wide fan of steps."""
    k = Town('lm_pl_crimson', 966, CRIMST); st = k.st; Y = 2.6
    lancet = lambda x, y, z, w, h, g=CRIMG: (k.prism([(x - w * 0.75, z - 0.1), (x + w * 0.75, z - 0.1), (x + w * 0.75, z + h * 0.62), (x, z + h * 1.15), (x - w * 0.75, z + h * 0.62)], y - 0.06, y + 0.2, st.foot), k.prism([(x - w * 0.5, z), (x + w * 0.5, z), (x + w * 0.5, z + h * 0.6), (x, z + h), (x - w * 0.5, z + h * 0.6)], y - 0.13, y, g))
    def needle(x, y, z, w, h): k.lathe([(w * 0.78, 0), (w * 0.5, h * 0.2), (w * 0.2, h * 0.62), (0.02, h)], (x, y, z), 8, st.tones[2]); k.ring(w * 0.85, z - 0.08, 0.16, (x, y), n=8); [k.lathe([(0.11, 0), (0.09, 0.35), (0.01, 0.95)], (x + a * w * 0.62, y + b * w * 0.62, z), 6, st.trim) for a in (-1, 1) for b in (-1, 1)]
    k.box((10.6, 4.4, 1.0), (0, Y, 0), paint=st.foot); k.box((9.2, 3.8, 2.9), (0, Y + 0.2, 1.0), paint=st.tones[0]); k.box((9.4, 4.0, 0.2), (0, Y + 0.2, 3.85), paint=st.trim); m = k.mark(); k.pitched(2.0, 4.0, 1.2, -4.5, 4.5, Roof('#c4c0b8', '#b2aea8', '#dcd8d0'), rows=4, over=0.2); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0, Y + 0.2, 0))
    for x, w, h, n in ((-3.1, 1.9, 5.6, 3.0), (3.1, 1.9, 5.6, 3.0), (0, 2.2, 7.3, 4.2)):
        F = Y - 1.9 - (0.5 if x == 0 else 0); k.box((w, w, h - 1.0), (x, F + w / 2, 1.0), paint=st.tones[1], taper=0.94); k.box((w + 0.12, w + 0.12, 0.2), (x, F + w / 2, 3.95 if x else 5.0), paint=st.trim); [k.fin([(x + s * w * 0.42, F - 0.05, h - 1.3), (x, F - 0.05, h - 0.1)], [0.34, 0.3], [0.3, 0.3], st.trim) for s in (-1, 1)]; needle(x, F + w / 2, h, w * 0.62, n)
        if x: lancet(x - 0.36, F, 1.5, 0.42, 1.9); lancet(x + 0.36, F, 1.5, 0.42, 1.9); lancet(x, F + 0.05, 4.35, 0.34, 0.75, VOID)
        else: [lancet(d, F + 0.02, 4.0, 0.32, 1.0) for d in (-0.42, 0, 0.42)]; lancet(0, F + 0.06, 5.9, 0.36, 0.8, VOID)
    for s in (-1, 1):
        for x, h in ((1.75, 4.6), (4.6, 3.9)): X = s * x; k.mesh([(X - 0.28, -0.4, 0), (X + 0.28, -0.4, 0), (X + 0.28, Y + 0.4, 0), (X - 0.28, Y + 0.4, 0), (X - 0.2, Y - 1.5, h), (X + 0.2, Y - 1.5, h), (X + 0.2, Y + 0.4, h), (X - 0.2, Y + 0.4, h)], [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], st.tones[2]); k.tube([(X, -0.45, 0.1), (X, Y - 1.55, h)], 0.16, st.trim, n=5); k.box((0.62, 0.62, 0.5), (X, Y - 1.3, h - 0.1), paint=st.trim); k.lathe([(0.34, 0), (0.18, 0.5), (0.02, 1.6)], (X, Y - 1.3, h + 0.4), 6, st.tones[2])
        k.mesh([(s * 5.2, Y - 1.4, 0), (s * 6.4, Y - 1.4, 0), (s * 6.4, Y + 1.8, 0), (s * 5.2, Y + 1.8, 0), (s * 4.5, Y - 1.4, 4.0), (s * 4.7, Y - 1.4, 4.0), (s * 4.7, Y + 1.8, 4.0), (s * 4.5, Y + 1.8, 4.0)], [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 6, 7]], st.tones[1])
    F = Y - 2.45; k.box((1.8, 0.7, 2.9), (0, F - 0.1, 1.0), paint=st.tones[2]); k.prism([(-1.15, 3.8), (1.15, 3.8), (0, 5.0)], F - 0.6, F + 0.3, st.trim); k.prism([(-0.5, 1.0), (0.5, 1.0), (0.5, 2.2), (0, 3.0), (-0.5, 2.2)], F - 0.52, F - 0.3, VOID); [k.box((0.25, 0.3, 2.1), (s * 0.68, F - 0.5, 1.0), paint=st.trim) for s in (-1, 1)]; k.ball(0.18, (0, F - 0.62, 4.15), scale=(1, 0.5, 1.3), paint=CRIMGOLD, sub=2)
    for i in range(6): r = 2.0 + i * 0.52; k.mesh([(math.cos(math.radians(a)) * r * 1.25, F - 0.2 + math.sin(math.radians(a)) * r, z) for z in (0, 1.0 - i / 6) for a in range(180, 361, 15)], [list(range(13, 26)), list(range(13))[::-1]] + [[j, (j + 1) % 13, (j + 1) % 13 + 13, j + 13] for j in range(13)], st.tones[i % 2])
    n = 6; [(k.box((1.0, 0.56, 0.06), (0, F - 0.42 - (1.62 + i * 0.52), 1.0 - (i + 0) / 6), paint=CRIMC), k.box((1.0, 0.07, 0.19), (0, F - 0.2 - (2.0 + i * 0.52) - 0.03, 1.0 - (i + 1) / 6), paint=CRIMC), [k.box((0.14, 0.58, 0.075), (s * 0.57, F - 0.42 - (1.62 + i * 0.52), 1.0 - i / 6), paint=CRIMGOLD) for s in (-1, 1)]) for i in range(n)]; k.box((1.0, 1.7, 0.05), (0, F - 1.2, 1.0), paint=CRIMC); return k

def kulgalar():
    """Kul'galar Keep: a vrykul fortress cut from the mountain: slab on slab of green-grey stone fluted like a curtain, three vast skulls
    in its brow, one black door between lamps with a stone stair, the peaks closing in behind."""
    k = Town('lm_pl_kulgalar', 967, KULST); st = k.st; Y = 3.2
    for x, y, r, h in ((-5.4, 4.6, 2.8, 6.4), (5.4, 4.6, 2.8, 6.0), (-7.0, 2.4, 2.0, 3.4), (7.0, 2.4, 2.0, 3.2), (0, 6.4, 3.2, 8.6)): k.crag(x, y, r, h, KULRK)
    for x, w, h, y in ((-4.2, 1.7, 4.6, 0.6), (-2.8, 1.8, 6.6, 0.2), (-1.45, 1.6, 7.6, 0.0), (0, 1.9, 5.4, -0.2), (1.45, 1.6, 7.4, 0.0), (2.8, 1.8, 6.2, 0.2), (4.2, 1.7, 4.4, 0.6)): k.fin([(x, Y + y, -0.1), (x * 1.0, Y + y - 0.1, h * 0.45), (x * 0.94, Y + y + 0.3, h * 0.9), (x * 0.92, Y + y + 0.45, h)], [w, w * 0.94, w * 0.84, w * 0.4], [2.6, 2.4, 1.9, 0.8], st.tones[int(abs(x * 2)) % 3], sharp=True)
    for i in range(9): x = -4.6 + i * 1.15; k.tube([(x, Y - 1.05 + 0.03 * x * x, 0), (x * 0.99, Y - 1.1 + 0.03 * x * x, 2.2), (x * 0.96, Y - 0.8 + 0.03 * x * x, 4.2 - 0.05 * x * x)], [0.24, 0.28, 0.14], st.trim, n=6) if abs(x) > 0.8 else None
    k.box((11.0, 1.0, 0.45), (0, Y - 1.2, 0), paint=st.trim)
    def skull(x, y, z, s, t):
        m = k.mark(); k.ball(0.95, (0, 0, 0.5), scale=(1, 1, 0.95), paint=KULSK, sub=3); k.box((1.05, 0.9, 0.75), (0, -0.42, -0.62), paint=KULSK, taper=1.1, bevel=0.12); [k.ball(0.3, (q * 0.38, -0.78, 0.3), scale=(1, 0.6, 0.95), paint=VOID, sub=2) for q in (-1, 1)]; k.prism([(-0.13, -0.18), (0.13, -0.18), (0, 0.16)], -1.02, -0.8, VOID); [k.box((0.15, 0.16, 0.34), (-0.4 + 0.2 * i, -0.85, -0.75), paint=KULSK) for i in range(5)]; [k.tube([(q * 0.72, -0.72, 0.62), (q * 0.35, -0.98, 0.72), (0.0, -0.95, 0.55)], 0.13, KULSK, n=5) for q in (-1, 1)]; k.group(m, scale=s, rot=(8, 0, t)); k.group(m, loc=(x, y, z))
    skull(0, Y - 1.1, 4.5, 1.2, 0); skull(-1.75, Y - 0.75, 4.55, 0.92, -14); skull(1.75, Y - 0.75, 4.55, 0.92, 14)
    F = Y - 1.75; k.box((1.8, 0.8, 2.3), (0, F + 0.2, 0.3), paint=st.tones[1], taper=0.9); k.prism([(-0.6, 0.35), (0.6, 0.35), (0.6, 1.5), (0, 2.2), (-0.6, 1.5)], F - 0.3, F, VOID); [k.tube([(s * 0.75, F - 0.35, 0.3), (s * 0.72, F - 0.35, 1.6), (0, F - 0.35, 2.55)], 0.13, IRON, n=5) for s in (-1, 1)]; [k.spike((x, F - 0.3, z), (x * 0.4, 0, 1), 0.6, 0.09, IRON) for x, z in ((-0.6, 2.0), (0, 2.5), (0.6, 2.0))]
    [k.box((1.6, 0.42, 0.35 - 0.08 * i), (0, F - 0.5 - 0.4 * i, 0), paint=st.trim) for i in range(4)]; [(k.box((0.34, 0.34, 1.3), (s * x, y, 0), paint=st.foot, taper=0.8), k.box((0.36, 0.36, 0.45), (s * x, y, 1.3), paint=GLASSW), k.cyl(0.32, 0.02, 0.35, (s * x, y, 1.75), n=4, paint=IRON)) for s in (-1, 1) for x, y in ((1.5, -0.6), (3.6, -1.0))]
    for x in (-5.2, -4.0): k.box((0.55, 0.55, 1.5), (x, -1.6, 0), paint=st.foot, taper=0.85); k.box((0.75, 0.75, 0.25), (x, -1.6, 1.45), paint=st.trim); k.spike((x, -1.6, 1.7), (0, 0, 1), 0.6, 0.14, IRON)
    k.tube([(-5.2, -1.6, 1.4), (-4.6, -1.6, 0.8), (-4.0, -1.6, 1.4)], 0.07, IRON, n=4); k.snowcap([(-5.2, 3.4, 5.0, 1.0), (5.3, 3.4, 4.6, 1.0), (-6.8, 1.4, 2.6, 0.9), (6.8, 1.4, 2.4, 0.9), (0, 5.0, 8.0, 0.9), (-4.6, -0.4, 0, 1.1), (4.8, -0.6, 0, 1.2)], 0.3); return k

def titanbridge():
    """A bridge of Wintergrasp: the titans' span, humped, of dull violet stone, three double gateways of short thick columns along it each
    under a bowed lintel edged with bronze, ice broken about its feet."""
    k = Town('lm_pl_titanbridge', 968, BRIDGE); st = k.st; N = 12; L = 13.0; hz = lambda t: 0.35 + 1.25 * math.sin(math.pi * t)
    # (It lies across the view, a little turned.)
    m = k.mark()
    for i in range(N):
        t0, t1 = i / N, (i + 1) / N; x0, x1 = -L / 2 + L * t0, -L / 2 + L * t1
        k.prism([(x0, 0.0 if hz(t0) < 0.9 else hz(t0) - 0.75), (x1, 0.0 if hz(t1) < 0.9 else hz(t1) - 0.75), (x1, hz(t1)), (x0, hz(t0))], -1.5, 1.5, st.tones[i % 3])
        for s in (-1, 1): k.tube([(x0, s * 1.55, hz(t0) + 0.32), (x1, s * 1.55, hz(t1) + 0.32)], 0.2, st.trim, n=6); k.tube([(x0, s * 1.68, hz(t0) - 0.2), (x1, s * 1.68, hz(t1) - 0.2)], 0.09, BRGOLD, n=5)
    for t in (0.26, 0.5, 0.74):
        x = -L / 2 + L * t; z = hz(t)
        for s in (-1, 1):
            k.box((0.95, 0.95, z + 0.1), (x, s * 1.6, 0), paint=st.tones[1], taper=0.9); k.box((1.05, 1.05, 0.25), (x, s * 1.6, z), paint=BRGOLD); k.lathe([(0.42, 0), (0.34, 0.3), (0.4, 1.0), (0.34, 1.6), (0.48, 1.8)], (x, s * 1.6, z + 0.25), 9, st.tones[2]); k.box((1.05, 1.05, 0.22), (x, s * 1.6, z + 2.0), paint=BRGOLD)
        a = [(-2.3, 0.0), (2.3, 0.0), (2.3, 0.4), (1.5, 0.75), (0.7, 1.05), (0, 1.12), (-0.7, 1.05), (-1.5, 0.75), (-2.3, 0.4)]
        q = k.mark(); k.prism([(-2.3, 0), (-1.0, 0), (-0.6, 0.3), (0, 0.42), (0, 1.12), (-0.7, 1.05), (-1.5, 0.75), (-2.3, 0.4)], -0.5, 0.5, st.tones[0]); k.prism([(2.3, 0.4), (1.5, 0.75), (0.7, 1.05), (0, 1.12), (0, 0.42), (0.6, 0.3), (1.0, 0), (2.3, 0)], -0.5, 0.5, st.tones[0]); [k.tube([(u, d, v + 0.04) for u, v in a[2:]], 0.13, BRGOLD, n=5) for d in (-0.5, 0.5)]; k.ball(0.28, (0, -0.52, 0.75), scale=(1, 0.4, 1), paint=BRGOLD, sub=2); k.group(q, rot=(0, 0, 90)); k.group(q, loc=(x, 0, z + 2.2))
    k.group(m, rot=(0, 0, 24)); k.group(m, loc=(0, 0.6, 0))
    for x, y, h, l in ((-3.8, -3.4, 1.8, 0.4), (-2.6, -2.9, 1.2, -0.3), (0.6, -2.2, 1.6, 0.3), (2.4, -1.8, 1.2, 0.5), (3.6, 4.2, 1.7, -0.4), (-1.4, 3.0, 1.4, 0.2)): k.shard(x, y, h, 0.42, (l, 0.1)); k.shard(x + 0.6, y + 0.3, h * 0.6, 0.32, (l * 1.4, 0))
    k.snowcap([(-5.6, -1.0, 0, 1.3), (5.6, 1.4, 0, 1.3), (0, -3.2, 0, 0.9)], 0.3); return k

def idolhead():
    """Zim'Abwa: the loa's shrine: a trolls' idol all head, crowned with a fan of stone feathers in three rows, heavy-lidded, hook-nosed,
    tusked, on a plinth between two torches, before it broken paving in long kerbs."""
    k = Town('lm_pl_idolhead', 969, ZIMST); st = k.st; Y = 1.4
    k.box((4.6, 3.0, 1.0), (0, Y, 0), paint=st.tones[0], taper=0.95); k.box((4.8, 3.2, 0.25), (0, Y, 0.95), paint=st.trim); k.box((2.7, 1.7, 5.0), (0, Y + 0.7, 1.1), paint=st.tones[1], taper=0.84); [k.box((0.8, 1.1, 0.9), (s * 1.1, Y + 0.6, 5.7), paint=st.tones[2]) for s in (-1, 1)]; k.box((1.0, 1.0, 0.6), (0, Y + 0.6, 5.9), paint=st.trim)
    k.box((2.0, 1.4, 2.2), (0, Y - 0.35, 1.2), paint=st.tones[2], taper=1.05, bevel=0.15); F = Y - 1.05
    for j, (r, n, l) in enumerate(((1.35, 11, 1.0), (1.75, 13, 1.15))):
        for i in range(n): a = math.radians(-8 + 196 * i / (n - 1)); c, s = math.cos(a), math.sin(a); m = k.mark(); k.box((0.34 + 0.06 * j, 0.4, l), (0, 0, 0), paint=st.tones[(i + j) % 3], taper=1.12); k.group(m, rot=(0, 90 - math.degrees(a), 0)); k.group(m, loc=(c * r * 0.86, Y - 0.35 + 0.42 * j, 3.15 + s * r * 0.86))
    k.box((2.3, 1.5, 0.4), (0, Y - 0.4, 3.1), paint=st.trim); [k.box((0.24, 0.16, 0.2), (-0.88 + 0.35 * i, F - 0.1, 3.2), paint=st.foot) for i in range(6)]
    for s in (-1, 1): k.box((0.62, 0.3, 0.2), (s * 0.5, F - 0.02, 2.85), rot=(0, s * -8, 0), paint=st.trim); k.box((0.48, 0.2, 0.2), (s * 0.5, F + 0.02, 2.62), paint=VOID); k.tube([(s * 0.55, F, 1.65), (s * 0.85, F - 0.6, 1.7), (s * 0.95, F - 0.85, 2.3)], [0.2, 0.17, 0.03], st.trim, n=6); k.cyl(0.34, 0.34, 0.24, (s * 1.12 - 0.12, Y - 0.35, 2.1), rot=(0, 90, 0), n=10, paint=st.trim); k.tube([(s * 2.0, -1.0, 0), (s * 2.0, -1.0, 2.3)], [0.12, 0.1], TIMBER_D, n=6); m = k.mark(); k.fire(0, 0, 0.5, False); k.group(m, loc=(s * 2.0, -1.0, 2.2)); k.lathe([(0.12, 2.0), (0.34, 2.35), (0.28, 2.35)], (s * 2.0, -1.0, 0), 8, IRON)
    k.fin([(0, F - 0.1, 2.9), (0, F - 0.55, 2.4), (0, F - 0.5, 1.95)], [0.3, 0.42, 0.5], [0.3, 0.45, 0.3], st.trim); k.box((1.1, 0.24, 0.24), (0, F - 0.02, 1.62), paint=VOID); k.box((1.3, 0.4, 0.22), (0, F - 0.05, 1.35), paint=st.trim)
    for x, y, L, t in ((-2.6, -2.6, 3.4, 10), (2.5, -3.0, 3.8, -14), (-4.4, -0.2, 2.6, 70), (4.4, 0.6, 2.4, 96)): m = k.mark(); [k.box((L / 3 * 0.96, 0.9, 0.36 + 0.05 * i), (-L / 3 + i * L / 3, 0, 0), rot=(0, k.r.uniform(-3, 3), k.r.uniform(-3, 3)), paint=st.tones[i]) for i in range(3)]; k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    return k

def nozronn():
    """The Bones of Nozronn: a giant's skull as big as a house lying on its jaw, tusks curling out past it, broken horns, and blue fire
    in its eyes and over the crown; ribs breaking the ground behind."""
    k = Town('lm_pl_nozronn', 970, BEARS); m = k.mark()
    k.ball(2.1, (0, 0.6, 2.05), scale=(1.12, 1.2, 0.86), paint=NOZB, sub=3, jitter=0.1); k.ball(1.5, (0, -0.75, 1.35), scale=(1.15, 0.85, 0.72), paint=NOZB, sub=3, jitter=0.08)   # the braincase, and the muzzle low before it
    k.prism([(-0.3, 1.15), (0.3, 1.15), (0.1, 1.75), (-0.1, 1.75)], -2.06, -1.6, VOID); k.tube([(0, -2.02, 1.15), (0, -1.95, 1.8)], [0.07, 0.05], NOZB, n=5)
    for x, y, z, w in ((-0.6, -1.0, 3.42, 0.9), (0.9, 0.3, 3.6, 0.7), (0.1, 1.2, 3.75, 1.0)): k.tube([(x - w / 2, y, z), (x - w / 6, y - 0.18, z + 0.02), (x + w / 5, y + 0.12, z + 0.03), (x + w / 2, y - 0.1, z)], 0.05, NOZC, n=4)   # cracks
    for s in (-1, 1):
        k.ball(0.62, (s * 0.92, -1.42, 2.2), scale=(1, 0.55, 0.86), paint=VOID, sub=2); k.ball(0.3, (s * 0.92, -1.76, 2.18), scale=(1, 0.6, 1), paint=NOZL, sub=2)
        k.tube([(s * 0.92 + math.cos(t / 10 * math.tau) * 0.72, -1.5 - 0.12 * math.sin(t / 10 * math.tau) + 0.2 * abs(math.cos(t / 10 * math.tau)), 2.2 + math.sin(t / 10 * math.tau) * 0.62) for t in range(11)], [0.2, 0.24, 0.27, 0.27, 0.24, 0.19, 0.17, 0.16, 0.16, 0.18, 0.2], NOZB, n=6)   # the socket's rim, heavy over the eye
        k.tube([(s * 1.45, -1.25, 1.75), (s * 1.95, -0.5, 1.6), (s * 2.1, 0.5, 1.9)], [0.3, 0.34, 0.26], NOZB, n=7)
        [k.lathe([(0.2, 0), (0.23, 0.3), (0.15, 0.62), (0.05, 0.75)], (s * (0.22 + 0.42 * i), -1.92 + 0.2 * i * i * 0.6, 0.18 + 0.05 * i), 6, NOZB) for i in range(3)]
        k.tube(spline([(s * 1.5, -0.8, 1.0), (s * 2.7, -1.3, 1.6), (s * 3.9, -2.0, 1.3), (s * 4.7, -2.8, 0.2)], 3), [0.6, 0.6, 0.56, 0.52, 0.47, 0.41, 0.34, 0.26, 0.16, 0.03], NOZB, n=9); k.tube([(s * 1.5, 0.4, 3.0), (s * 2.3, 0.5, 4.2), (s * (2.3 if s > 0 else 2.0), 0.4, 5.6 if s > 0 else 4.8)], [0.62, 0.55, 0.3], NOZB, n=9)
    for x, y, z, r, h in ((0.92, -1.75, 2.35, 0.34, 1.3), (-0.92, -1.75, 2.35, 0.26, 0.8), (1.25, -0.3, 3.3, 0.5, 1.5), (0.5, 0.5, 3.75, 0.55, 1.9), (-0.4, 0.2, 3.75, 0.36, 1.1)):   # cold fire (its tongues made as every fire's are, for living.ts)
        [k.lathe([(0.0, 0), (0.55 * r * q, 0.02), (r * q, 0.24 * h * q), (0.55 * r * q, 0.6 * h * q), (0.0, h * q)], (x + d * r, y + e * r, z), 7, NOZF) for d, e, q in ((0, 0, 1), (0.9, 0.2, 0.55), (-0.9, -0.3, 0.5))]
    k.group(m, rot=(0, 7, 14)); k.group(m, loc=(0, 0, -0.15))
    for i in range(4): y = 3.0 + 0.95 * i; h = 2.6 - 0.4 * i; [k.rib([(s * 0.4, y, 0.3), (s * 1.7, y + 0.1, h * 0.7), (s * 1.5, y + 0.2, h), (s * 0.7, y + 0.2, h * 1.12)], 0.26, NOZB) for s in (-1, 1)]
    for x, y, r in ((-2.8, -3.0, 0.4), (3.2, -3.4, 0.35), (-4.2, 1.0, 0.5)): k.rock(r, (x, y, 0), paint=NOZB)
    [k.bush(x, y, 0.55) for x, y in ((-3.6, 0.2), (3.9, 0.8), (1.0, -3.4))]; return k

def fleshwerks():
    """The Fleshwerks: the Lich King's vat, as wide as a village green: a drum of folded saronite plates like a crown standing on its
    points, clawed hooks all round the rim, and bubbling green in it with things afloat; chutes, hooks and carts below."""
    k = Town('lm_pl_fleshwerks', 971, FLESHP); st = k.st; Y = 1.4; R = 4.2; H = 2.7; n = 22
    v = []
    for z, q in ((0, 0.86), (H * 0.6, 0.95), (H, 1.0)): v += [(math.cos(i / (2 * n) * math.tau) * R * q * (1.0 if i % 2 else 0.88), Y + math.sin(i / (2 * n) * math.tau) * R * q * (1.0 if i % 2 else 0.88), z) for i in range(2 * n)]
    M = 2 * n; k.mesh(v, [[j * M + i, j * M + (i + 1) % M, j * M + M + (i + 1) % M, j * M + M + i] for j in (0, 1) for i in range(M)], st.tones[1])
    k.lathe([(R * 1.05, H - 0.1), (R * 1.1, H + 0.12), (R * 1.04, H + 0.3), (R * 0.86, H + 0.28), (R * 0.84, H - 0.25)], (0, Y, 0), 34, st.trim); k.cyl(R * 0.86, R * 0.86, 0.1, (0, Y, H - 0.1), n=30, paint=FLESHG)
    for i in range(18): a = i / 18 * math.tau; c, s = math.cos(a), math.sin(a); k.tube([(c * R * 1.05, Y + s * R * 1.05, H + 0.2), (c * R * 1.16, Y + s * R * 1.16, H + 0.75), (c * R * 0.94, Y + s * R * 0.94, H + 1.25)], [0.24, 0.18, 0.02], SARE, n=5)
    for x, y, r in ((-1.6, 0.6, 0.4), (0.9, -0.8, 0.5), (1.9, 1.5, 0.35), (-0.4, 2.0, 0.45), (-2.2, -0.9, 0.3), (0.3, 0.6, 0.3)): k.ball(r, (x, Y + y, H + 0.03), scale=(1, 1, 0.6), paint=FLESHF if r > 0.38 else FLESHG, sub=2, jitter=0.05)
    k.lathe([(0.9, 0), (0.6, 0.9), (0.75, 1.5), (0.3, 2.2), (0.02, 3.0)], (0.2, Y + 0.6, H - 0.2), 8, SARE); [k.fin([(0.2 + math.cos(a) * 0.5, Y + 0.6 + math.sin(a) * 0.5, H + 0.9), (0.2 + math.cos(a) * 1.2, Y + 0.6 + math.sin(a) * 1.2, H + 1.7), (0.2 + math.cos(a) * 0.9, Y + 0.6 + math.sin(a) * 0.9, H + 2.6)], [0.4, 0.3, 0.03], [0.2, 0.16, 0.03], st.trim, side=(-math.sin(a), math.cos(a), 0)) for a in (0.5, 1.7, 2.9, 4.2, 5.4)]
    n2 = 7; [k.box((1.4, 0.42, H * (n2 - i) / n2), (0, Y - R * 1.04 - i * 0.36, 0), paint=st.tones[i % 2]) for i in range(n2)]
    for s in (-1, 1): k.tube([(s * 2.6, Y - R * 0.9, H + 0.1), (s * 3.0, Y - R * 1.12, 1.6), (s * 3.0, Y - R * 1.15, 0)], 0.3, SARE, n=7); k.mesh([(s * 3.0 + math.cos(i / 9 * math.tau) * 0.9, Y - R * 1.3 + math.sin(i / 9 * math.tau) * 0.6, 0.06) for i in range(9)], [list(range(9))], FLESHG); k.tube([(s * 4.8, -1.6, 0), (s * 4.7, -1.6, 2.6), (s * 4.1, -1.7, 3.0), (s * 3.8, -1.75, 2.7)], [0.18, 0.15, 0.1, 0.05], SARE, n=6); k.tube([(s * 3.85, -1.75, 2.7), (s * 3.85, -1.75, 1.9)], 0.05, IRON, n=4); k.ball(0.4, (s * 3.85, -1.75, 1.5), scale=(0.7, 0.6, 1.3), paint=FLESHF, sub=2, jitter=0.08)
    return k

ALL = { 'maultower': maultower, 'bearpost': bearpost, 'vordheart': vordheart, 'speartower': speartower, 'ivald': ivald, 'scarlettower': scarlettower, 'crimson': crimson, 'kulgalar': kulgalar, 'titanbridge': titanbridge, 'idolhead': idolhead, 'nozronn': nozronn, 'fleshwerks': fleshwerks }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
