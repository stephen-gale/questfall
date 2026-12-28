# What stands by WoW's roads and has no name on any map (Steve, 2026-12-28: "Any other similar structures that would have been missed?" "Yes all"):
# signposts, graveyards and their Spirit Healer; and the lifts and mines the landmark census had passed over as repeats. docs/wayside.md.
#
#   python scripts/blender/lm_wayside.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_named5
from lm_named5 import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
DRAGR = Paint('#6a5e4e', top='#94866e', dark=0.5, blotch=0.35, var='#5a4f42'); DRAGL = Paint('#8a7c66', top='#a89a80', dark=0.55, blotch=0.3); DRAGH = P('#9a8c74', '#b4a68c', 0.55, 0.3, var='#867a64'); MAW = P('#2c2420', None, 0.8, 0.2); LIFTW = P('#4c3a2a', '#644e38', 0.62, 0.38, var='#3e2f22'); EYEY = Paint('#c8b060', dark=0.9)
CLIFFN = Paint('#5c5648', top='#7e7662', dark=0.48, blotch=0.4, var='#4c473c')
LOGY = P('#665630', '#7c6a3e', 0.62, 0.38, var='#564828'); LOGD = P('#4c4028', '#625436', 0.62, 0.35); RAILI = P('#4a4a4c', '#66666a', 0.7, 0.2)
MINER = Paint('#4a4c4c', top='#646868', dark=0.48, blotch=0.35, var='#5a5e60')
HHW = P('#6e5a44', '#8a7458', 0.62, 0.38, var='#5c4a38'); HHR = Roof('#565a66', '#484c58', '#5c4632'); HFRED = Paint('#543a32', top='#6e5046', dark=0.5, blotch=0.4, var='#483028')
THIDE = P('#8e6656', '#a47c6a', 0.62, 0.4, var='#7e5648'); THIDER = P('#7c3424', '#944434', 0.65, 0.3); THW = P('#4e3a2c', '#66503c', 0.62, 0.38, var='#403024'); TTUSK = P('#8a7e6e', '#a49884', 0.5, 0.3, var='#847a6a'); SANDP = Paint('#86603a', top='#9c7648', dark=0.6, blotch=0.3)
DRAE = Paint('#64545c', top='#86747a', dark=0.48, blotch=0.4, var='#54464e'); CRYO = Paint('#3aa89c', top='#7cc0b0', dark=0.75, glow=('#3aa8a0', 0.12), smooth=False); CRYP = Paint('#58a888', top='#b08cb8', dark=0.75, glow=('#50a070', 0.12), smooth=False)
FROSTR = Paint('#46566e', top='#8ea0b8', dark=0.45, blotch=0.35, var='#3a4860'); SNOWP = Paint('#a8b4c4', top='#c4d0de', dark=0.75)
FORW = P('#5c4030', '#765440', 0.62, 0.38, var='#4a3226'); FORD = P('#3c302a', '#52443c', 0.62, 0.35); FORHIDE = P('#5a4c42', '#706054', 0.65, 0.45, var='#4c4038'); BLUEL = Paint('#50c8e8', dark=1.0, glow=('#28a0c8', 0.4))
STUMPD = P('#3c342e', '#564a40', 0.55, 0.4, var='#302a26'); TENTC = P('#5e5236', '#72643f', 0.62, 0.4, var='#746640'); GLOWF = Paint('#ff9840', dark=1.0, glow=('#d86818', 0.4)); ULROCK = Paint('#3a4454', top='#566274', dark=0.5, blotch=0.35)
GRAVE = Stone('#585a5c', '#4e5052', '#626466', '#6e7072', '#3e4042', '#282a2a'); MOULD = Paint('#5c4c38', top='#6e5c44', dark=0.6, blotch=0.35); SIGNW = P('#5e452e', '#785a3e', 0.65, 0.35, var='#4e3926'); SIGNST = Stone('#84888e', '#777b82', '#90949a', '#9ea2a8', '#62666c', '#3e4248')

ROPE = P('#8a744e', '#a48c62', 0.65, 0.2)

def sheet2(k, V, F, paint):
    """A skin seen from both sides: its back is a face of its own."""
    n = len(V); k.mesh(V, F, paint); k.mesh([(x, y, z - 0.02) for x, y, z in V], [f[::-1] for f in F], paint)
def track(k, y0, y1, x=0.0, w=0.42):
    [k.box((w * 2 + 0.5, 0.2, 0.09), (x, y0 + (y1 - y0) * i / 7, 0.02), rot=(0, 0, (i * 37 % 7) - 3), paint=LOGD) for i in range(8)]; [k.box((0.08, abs(y1 - y0) + 0.3, 0.1), (x + s * w, (y0 + y1) / 2, 0.1), paint=RAILI) for s in (-1, 1)]
def orecart(k, x, y, turn=0):
    m = k.mark(); k.box((1.0, 1.4, 0.75), (0, 0, 0.35), paint=LOGD, taper=1.18); [k.box((1.22, 0.12, 0.8), (0, t, 0.34), paint=RAILI) for t in (-0.5, 0.5)]; [k.cyl(0.22, 0.22, 0.12, (s * 0.55 - 0.06, t, 0.22), rot=(0, 90, 0), n=8, paint=RAILI) for s in (-1, 1) for t in (-0.45, 0.45)]; [k.rock(0.3, (a, b, 1.1), paint=MINER, rough=0.25, sub=1) for a, b in ((-0.2, -0.3), (0.25, 0.05), (-0.1, 0.4))]; k.group(m, (x, y, 0), (0, 0, turn))
def chain(k, x, y, z0, z1): [k.box((0.13, 0.05, 0.2) if i % 2 else (0.05, 0.13, 0.2), (x, y, z0 + i * 0.22), paint=IRON) for i in range(int((z1 - z0) / 0.22))]

def dragonhead(k):
    """A dragon's head as big as a house, cut from the cliff itself: a long snout out over the drop, two horns swept up, a mane of plates running down into the rock."""
    for x, y, r, sx, sy, sz in ((0, 3.6, 2.6, 1.35, 0.9, 1.25), (-2.3, 3.0, 1.7, 1.0, 1.0, 1.3), (2.3, 3.0, 1.7, 1.0, 1.0, 1.2), (-3.6, 2.6, 1.2, 1.1, 1.0, 1.0), (3.7, 2.4, 1.2, 1.1, 1.0, 0.9)): k.rock(r, (x, y, r * sz * 0.55), scale=(sx, sy, sz), paint=CLIFFN, rough=0.22, sub=2)
    k.tube([(0, 3.6, 1.6), (0, 2.9, 3.8), (0, 1.9, 5.3)], [2.1, 1.7, 1.35], DRAGR, n=9)  # (its neck, out of the rock)
    k.ball(1.0, (0, 1.2, 5.75), scale=(1.45, 1.7, 1.15), paint=DRAGR, sub=2, jitter=0.05)
    k.tube([(0, 1.4, 5.9), (0, 0.2, 5.95), (0, -1.3, 5.75), (0, -2.6, 5.45), (0, -3.5, 5.2)], [1.35, 1.12, 0.82, 0.62, 0.3], DRAGR, n=8); k.fin([(0, 0.9, 6.75), (0, -1.0, 6.4), (0, -2.9, 5.9), (0, -3.6, 5.35)], [0.7, 0.6, 0.7, 0.25], [0.5, 0.35, 0.3, 0.2], DRAGL)  # (snout)
    k.tube([(0, 1.3, 4.7), (0, 0.0, 4.0), (0, -1.3, 3.45), (0, -2.1, 3.3)], [1.0, 0.72, 0.5, 0.2], DRAGR, n=7); k.ball(1.0, (0, 0.2, 4.75), scale=(0.95, 1.1, 0.75), paint=MAW, sub=2)
    for s in (-1, 1): [k.fin([(s * (0.6 - 0.13 * i), -0.2 - 0.6 * i, 4.2 - 0.22 * i), (s * (0.62 - 0.13 * i), -0.3 - 0.6 * i, 4.75 - 0.24 * i)], [0.26, 0.03], [0.22, 0.03], DRAGH) for i in range(4)]  # (its lower jaw, dropped open)
    for s in (-1, 1):
        [k.fin([(s * (0.78 - 0.16 * i), -0.7 - 0.7 * i, 5.25 - 0.12 * i), (s * (0.76 - 0.16 * i), -0.75 - 0.7 * i, 4.7 - 0.1 * i)], [0.32, 0.03], [0.26, 0.03], DRAGH) for i in range(4)]
        k.fin([(s * 1.3, 0.9, 6.35), (s * 1.0, -0.3, 6.6), (s * 0.75, -1.1, 6.3)], [0.5, 0.6, 0.2], [0.4, 0.4, 0.12], DRAGH); k.ball(0.24, (s * 1.12, -0.35, 6.12), paint=EYEY, sub=1)
        k.fin([(s * 1.0, 1.7, 6.5), (s * 1.35, 2.3, 8.0), (s * 1.3, 2.5, 9.4), (s * 1.1, 2.3, 10.6)], [0.85, 0.65, 0.4, 0.03], [0.7, 0.5, 0.32, 0.03], DRAGH)
        for i, (y, z, l) in enumerate(((1.6, 5.9, 1.5), (2.2, 4.9, 1.7), (2.8, 3.8, 1.6), (3.0, 2.7, 1.3))): k.fin([(s * (1.2 + 0.18 * i), y, z), (s * (1.8 + 0.25 * i), y + 0.5, z - 0.3), (s * (2.1 + 0.3 * i), y + 1.0, z - l * 0.9)], [1.1, 0.8, 0.05], [0.4, 0.3, 0.05], DRAGL if i % 2 else DRAGR)
        k.fin([(s * 0.35, -3.35, 5.25), (s * 0.5, -3.3, 5.6)], [0.3, 0.1], [0.3, 0.1], DRAGR)
    [k.fin([(0, 0.6 + 0.8 * i, 6.7 - 0.35 * i * i * 0.6), (0, 1.1 + 0.8 * i, 7.4 - 0.4 * i * i * 0.6)], [0.6, 0.03], [0.3, 0.03], DRAGR) for i in range(3)]
def landing(k, y=-3.0):
    """The boards you'd wait on, posts at its corners."""
    k.box((3.6, 2.8, 0.22), (0, y, 0), paint=LIFTW); [k.box((0.38, 2.9, 0.1), (-1.6 + 0.4 * i, y, 0.2), rot=(0, 0, (i * 31 % 5 - 2) * 0.5), paint=LIFTW if i % 3 else LOGD) for i in range(9)]
    for s in (-1, 1):
        for t in (-1.3, 1.3): k.box((0.26, 0.26, 1.2), (s * 1.8, y + t, 0), paint=LIFTW); k.cyl(0.16, 0.02, 0.24, (s * 1.8, y + t, 1.2), n=6, paint=IRON)
        k.tube([(s * 1.8, y - 1.3, 0.95), (s * 1.8, y, 0.8), (s * 1.8, y + 1.3, 0.95)], 0.05, ROPE, n=4)
def fjordlift():
    """Howling Fjord's lifts (Vengeance, Stonewall, Westwind, Midwall, Excavation): a dragon's head carved in the cliff, a cage hung on chains from its jaws."""
    k = Town('lm_pl_fjordlift', 1401, ARATH); dragonhead(k); landing(k); Y = -2.7
    k.box((2.0, 1.9, 0.18), (0, Y, 0.95), paint=LIFTW); k.box((2.1, 2.0, 0.2), (0, Y, 2.75), paint=LIFTW)
    for s in (-1, 1):
        for t in (-0.9, 0.9): k.box((0.2, 0.2, 2.0), (s * 0.95, Y + t, 0.9), paint=LOGD); chain(k, s * 0.42, Y + t * 0.5, 2.95, 5.2)
        k.box((0.1, 1.9, 0.14), (s * 0.98, Y, 1.75), paint=LIFTW); k.tube([(s * 0.95, Y - 0.85, 1.15), (s * 0.95, Y + 0.85, 2.65)], 0.06, LOGD, n=4)
    k.box((1.9, 0.1, 0.14), (0, Y + 0.95, 1.75), paint=LIFTW); return k
def ancientlift():
    """The Ancient Lift: the same head, a rope from its jaws out over the water, and a dragon-prowed boat slung from it."""
    k = Town('lm_pl_ancientlift', 1402, ARATH); dragonhead(k); landing(k, -2.4); Y = -3.4; Z = 1.55; N = 9
    B = lambda u: 1.0 * math.sin(math.pi * min(1, max(0, 0.04 + 0.92 * u))) ** 0.55; H = lambda u: 0.8 + 0.75 * abs(2 * u - 1) ** 2.4
    for s in (-1, 1):
        V = []; F = []
        for i in range(N + 1): u = i / N; x = -2.7 + 5.4 * u; b = B(u); V += [(x, Y, Z), (x, Y + s * b * 0.7, Z + 0.22), (x, Y + s * b, Z + H(u))]
        for i in range(N):
            for j in (0, 1): F.append([3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3])
        sheet2(k, V, F, LIFTW); k.tube([(-2.7 + 5.4 * i / N, Y + s * B(i / N), Z + H(i / N)) for i in range(N + 1)], 0.08, LOGD, n=5)
        k.tube([(s * 2.6, Y, Z + 1.4), (s * 3.2, Y, Z + 2.1), (s * 3.15, Y, Z + 2.8)], [0.26, 0.22, 0.2], LOGD, n=7); k.fin([(s * 3.05, Y, Z + 2.85), (s * 3.75, Y, Z + 2.6)], [0.4, 0.14], [0.42, 0.12], LOGD); k.fin([(s * 3.0, Y, Z + 3.0), (s * 2.6, Y, Z + 3.45)], [0.14, 0.02], [0.14, 0.02], DRAGH)
        k.tube([(s * 1.7, Y, Z + 1.0), (0, Y, 5.05)], 0.05, ROPE, n=4)
        for i in range(3): k.cyl(0.36, 0.36, 0.08, (-1.2 + 1.2 * i, Y + s * 1.03, Z + 0.72), rot=(90, 0, 0), n=10, paint=P('#7a3a2c', '#94503e') if (i + (s > 0)) % 2 else P('#4a5a6c', '#627286'))
    k.tube([(-7.0, Y - 0.9, 5.7), (0, Y, 5.05), (7.0, Y - 0.9, 5.7)], 0.07, ROPE, n=5)
    for s in (-1, 1): k.tube([(s * 7.0, Y - 0.9, 0), (s * 6.9, Y - 0.9, 5.9)], [0.26, 0.2], LIFTW, n=7); k.rock(0.7, (s * 6.9, Y - 0.6, 0.2), paint=CLIFFN, rough=0.25, sub=1)
    return k

def draenethyst():
    """Draenethyst Mine: a mouth in a knoll of dusky rock, great opal crystals standing out of it, the ogres' banner by the way in."""
    k = Town('lm_pl_draenethyst', 1403, ARATH); Y = 1.0
    arch = [(-3.4, 1.0, 1.5), (-2.9, 2.3, 1.3), (-1.8, 3.2, 1.25), (-0.4, 3.6, 1.25), (1.1, 3.45, 1.25), (2.3, 2.7, 1.3), (3.2, 1.5, 1.4), (3.9, 0.6, 1.2), (-4.2, 0.5, 1.2)]
    for x, z, r in arch: k.rock(r, (x, Y, z), scale=(1.0, 1.25, 0.95), paint=DRAE, rough=0.24, sub=2)
    for x, z, r in ((-1.8, 1.8, 1.9), (1.7, 1.8, 1.9), (0, 2.2, 2.0)): k.rock(r, (x, Y + 1.9, z), paint=DRAE, rough=0.2, sub=2)
    k.box((4.2, 0.4, 2.7), (0, Y + 0.4, 0), paint=VOID, taper=0.75)
    for i, (x, y, z, l, r, lx, ly) in enumerate(((-2.6, 0.6, 3.2, 3.0, 0.42, -0.35, 0), (-1.6, 0.9, 3.6, 3.7, 0.5, -0.12, 0.1), (-3.2, 0.4, 2.7, 1.9, 0.32, -0.7, 0), (-0.8, 0.8, 4.0, 2.1, 0.34, 0.15, 0), (2.4, 0.7, 3.0, 3.3, 0.46, 0.35, 0), (1.6, 0.8, 3.5, 2.2, 0.34, 0.05, 0), (3.2, 0.4, 2.4, 1.9, 0.3, 0.8, 0), (-5.0, -0.6, 0, 2.5, 0.4, -0.35, 0), (4.4, -1.0, 0, 2.2, 0.38, 0.3, -0.1), (5.0, -0.5, 0, 1.4, 0.3, 0.8, 0), (-4.4, -1.1, 0, 1.2, 0.26, 0.2, -0.3))):
        l *= 1.25; r *= 1.35; m = k.mark(); k.cyl(r * 0.8, r, l * 0.72, (0, 0, 0), n=6, paint=CRYO if i % 2 else CRYP); k.cyl(r, 0.02, l * 0.28, (0, 0, l * 0.72), n=6, paint=CRYO if i % 2 else CRYP); k.group(m, (x, y, z), (math.degrees(-ly), math.degrees(lx) * 0.8, i * 20))
    k.tube([(-2.2, -1.5, 0), (-2.2, -1.5, 3.0)], 0.1, THW, n=6); k.box((1.5, 0.12, 0.14), (-2.2, -1.55, 2.8), paint=THW); k.box((1.2, 0.06, 1.7), (-2.2, -1.62, 1.1), paint=THIDER); k.box((0.6, 0.08, 0.8), (-2.2, -1.65, 1.6), rot=(0, 45, 0), paint=THIDE)
    orecart(k, 2.4, -2.4, 24); [k.rock(0.4, (x, y, 0.1), paint=DRAE, rough=0.3, sub=1) for x, y in ((3.6, -2.0), (-3.4, -2.2), (1.2, -1.8))]; return k

def farshiremine():
    """Farshire Mine and Hollowstone Mine: a squat shed of yellow logs in the rock, its two walls splayed out like a funnel, a flat roof of boards, a railway out of its mouth."""
    k = Town('lm_pl_farshiremine', 1404, ARATH); Y = 0.8
    for x, y, z, r in ((-3.9, 2.2, 1.0, 1.9), (3.9, 2.2, 1.0, 1.8), (0, 3.2, 1.8, 2.6), (-2.0, 3.0, 2.4, 1.9), (2.2, 3.0, 2.2, 1.9), (-5.0, 0.8, 0.4, 1.1), (5.0, 0.9, 0.4, 1.0), (0.6, 3.4, 3.6, 1.5)): k.rock(r, (x, y, z), paint=MINER, rough=0.22, sub=2)
    for s in (-1, 1):
        m = k.mark(); [k.tube([(-1.75, 0, 0.2 + 0.4 * i), (1.75, 0, 0.2 + 0.4 * i)], 0.21, LOGY, n=6) for i in range(6)]; [k.box((0.3, 0.34, 2.5), (x, -0.12, 0), paint=LOGD) for x in (-1.7, 1.7)]; k.group(m, (s * 2.45, Y - 0.6, 0), (0, 0, -s * 24))
        k.box((0.36, 0.36, 2.5), (s * 0.95, Y + 0.2, 0), paint=LOGD)
    k.box((2.0, 0.3, 2.2), (0, Y + 0.6, 0), paint=VOID); k.box((0.9, 0.2, 0.7), (0, Y + 0.4, 0.8), paint=GLOWF)
    m = k.mark(); [k.box((0.62, 2.9 - 0.12 * abs(i - 5), 0.2), (-3.75 + 0.75 * i, 0, 0.012 * (i % 2)), rot=(4, (i * 29 % 5) - 2, 0), paint=LOGY if i % 3 else LOGD) for i in range(11)]; k.group(m, (0, Y - 0.35, 2.48)); k.tube([(-4.1, Y - 1.75, 2.42), (4.1, Y - 1.75, 2.42)], 0.17, LOGY, n=6)
    track(k, Y + 0.2, -4.4); orecart(k, 2.0, -2.9, 14); k.logs(-2.6, -2.7, 3, 2.0, 0.2, 12); k.lamp(-1.5, -1.6) if hasattr(k, 'lamp') else None; return k

def honormine():
    """Honor Hold Mine: a steep gabled shed of grey logs with a slate roof, crossed logs over its door, the light of the diggings inside, red rock either side and the beams of a hoist."""
    k = Town('lm_pl_honormine', 1405, ARATH); Y = 0.9
    for x, y, z, r in ((-3.4, 1.8, 0.9, 1.7), (3.5, 1.6, 1.0, 1.9), (0, 3.6, 1.6, 2.4), (4.5, 0.7, 0.4, 1.1), (-4.6, 1.2, 0.4, 1.1), (-1.9, 3.4, 2.2, 1.8), (2.0, 3.4, 2.4, 1.8)): k.rock(r, (x, y, z), paint=HFRED, rough=0.16, sub=2)
    for s in (-1, 1): [k.tube([(s * 1.95, Y - 1.5, 0.2 + 0.4 * i), (s * 1.95, Y + 1.8, 0.2 + 0.4 * i)], 0.21, HHW, n=6) for i in range(7)]; [k.tube([(s * 1.05, Y - 1.4, 0.2 + 0.4 * i), (s * 2.15, Y - 1.4, 0.2 + 0.4 * i)], 0.2, HHW, n=6) for i in range(7)]
    [k.box((3.9 - 0.75 * i, 0.3, 0.42), (0, Y - 1.4, 2.8 + 0.42 * i), paint=HHW if i % 2 else FORW) for i in range(5)]
    gabled(k, 2.1, 2.7, 2.6, -2.2, 1.9, HHR, (0, Y), 0, sag=0.05)
    k.box((2.1, 0.2, 2.6), (0, Y - 1.0, 0), paint=VOID); k.box((1.3, 0.1, 1.3), (0, Y - 1.15, 0.7), paint=GLOWF); [k.box((0.3, 0.12, 2.4), (x, Y - 1.25, 0), paint=FORW) for x in (-0.5, 0.5)]
    for s in (-1, 1): k.tube([(s * 1.2, Y - 2.0, 0), (s * 1.15, Y - 2.0, 2.7)], 0.24, HHW, n=7)
    k.tube([(-2.0, Y - 2.15, 2.6), (2.0, Y - 2.15, 2.85)], 0.24, HHW, n=7); k.tube([(-1.5, Y - 2.3, 3.0), (0, Y - 2.3, 2.5)], 0.15, HHW, n=6)
    [k.tube([(-3.6 - 0.35 * i, -1.2, 0.2), (-2.9 - 0.35 * i, 0.4, 5.4 - 0.5 * i)], 0.17, FORW, n=6) for i in range(2)]; k.box((1.6, 1.0, 0.7), (-3.7, -1.3, 0), paint=k.st.tones[1]); k.box((0.9, 1.1, 0.3), (-3.7, -1.3, 0.7), paint=FORW)
    track(k, Y - 1.6, -4.4, 0.4); orecart(k, 0.4, -2.9, 4); orecart(k, 2.6, -2.2, 70); return k

def thrallmine():
    """Thrallmar Mine: hides painted red stretched under a gable of lashed beams, a round spiked mouth, a tusk as tall as the roof at either side, a heap of sand before it."""
    k = Town('lm_pl_thrallmine', 1406, ARATH); Y = 0.9
    for x, y, z, r in ((-3.4, 2.6, 0.9, 1.8), (3.6, 2.4, 0.9, 1.7), (0, 3.6, 1.6, 2.5), (-1.8, 3.4, 2.6, 1.8), (1.8, 3.4, 2.4, 1.8)): k.rock(r, (x, y, z), paint=HFRED, rough=0.16, sub=2)
    k.prism([(-2.5, 0.2), (2.5, 0.2), (2.4, 2.9), (0, 5.0), (-2.4, 2.9)], Y - 0.3, Y + 2.2, THIDE)
    for s in (-1, 1): k.prism([(s * 2.45, 0.9), (s * 2.3, 2.7), (s * 1.0, 2.9), (s * 1.5, 1.9)][::s], Y - 0.36, Y - 0.29, THIDER)
    k.prism([(-1.2, 3.1), (1.2, 3.1), (0, 4.5)], Y - 0.36, Y - 0.29, THIDER)
    k.cyl(1.5, 1.5, 0.3, (0, Y - 0.25, 1.4), rot=(90, 0, 0), n=16, paint=THW); k.cyl(1.25, 1.25, 0.1, (0, Y - 0.52, 1.4), rot=(90, 0, 0), n=16, paint=VOID); k.box((2.4, 0.42, 1.2), (0, Y - 0.35, 0.2), paint=VOID); k.box((0.9, 0.08, 0.6), (0.2, Y - 0.6, 0.6), paint=GLOWF)
    for a in range(20, 170, 25): t = math.radians(a); k.fin([(math.cos(t) * 1.5, Y - 0.5, 1.4 + math.sin(t) * 1.5), (math.cos(t) * 1.05, Y - 0.62, 1.4 + math.sin(t) * 1.05)], [0.22, 0.02], [0.18, 0.02], TTUSK)
    for s in (-1, 1): k.tube([(s * 2.75, Y - 0.9, 2.95), (0, Y - 0.9, 5.15), (-s * 0.5, Y - 0.9, 5.6)], 0.2, THW, n=6); k.fin([(s * 2.9, Y - 1.0, 0), (s * 3.05, Y - 0.95, 2.2), (s * 2.95, Y - 0.8, 4.4), (s * 2.7, Y - 0.6, 5.9)], [1.0, 0.85, 0.5, 0.04], [1.0, 0.85, 0.5, 0.04], TTUSK); [k.cyl(0.52 - 0.02 * j, 0.52 - 0.02 * j, 0.14, (s * 3.03, Y - 0.95, 2.6 + 0.24 * j), n=9, paint=ROPE) for j in range(3)]
    k.tube([(-3.2, Y - 1.05, 2.9), (3.2, Y - 1.05, 2.9)], 0.22, THW, n=7); k.box((0.6, 0.8, 0.6), (0, Y - 0.9, 5.1), rot=(0, 30, 0), paint=TTUSK)
    k.ball(1.0, (0, -1.5, -0.1), scale=(3.7, 1.8, 0.45), paint=SANDP, sub=3, jitter=0.02); k.box((3.4, 1.2, 0.16), (0, Y - 1.0, 0.24), paint=THW)
    k.tube([(4.6, -1.0, 0), (4.6, -1.0, 3.2)], 0.09, THW, n=6); k.box((0.9, 0.06, 1.8), (4.6, -1.08, 1.2), paint=THIDER); k.box((1.1, 0.12, 0.12), (4.6, -1.05, 3.0), paint=THW); return k

def frozenmine():
    """The Frozen Mine: shards of blue-grey rock leaning together over a hole, snow in their folds and on a shelf before it, an ore cart left out."""
    k = Town('lm_pl_frozenmine', 1407, ARATH); Y = 1.2
    for x, y, h, r, lx, s in ((-2.7, 0.2, 5.4, 1.35, 6, 1), (0.9, 1.4, 6.2, 1.5, -4, 1), (-0.9, 1.9, 5.2, 1.3, 5, 1), (2.3, 0.9, 3.6, 1.2, -10, 1), (3.0, -0.6, 2.5, 1.0, 8, 1), (4.6, 0.2, 4.6, 1.35, 16, 1), (-3.9, 0.9, 3.0, 1.0, -8, 1), (1.9, -0.7, 1.6, 0.7, 0, 1), (-3.4, -0.5, 2.2, 0.8, -4, 1)):
        m = k.mark(); k.cyl(r, r * 1.02, h * 0.35, (0, 0, 0), n=6, paint=FROSTR); k.cyl(r * 1.02, r * 0.74, h * 0.45, (0, 0, h * 0.35), n=6, paint=FROSTR); k.mesh([(math.cos(j * math.pi / 3) * r * 0.74, math.sin(j * math.pi / 3) * r * 0.74, h * 0.8) for j in range(6)] + [(0.35 * r, 0.1, h), (-0.3 * r, -0.05, h * 0.93)], [[0, 1, 6], [1, 2, 7, 6], [2, 3, 7], [3, 4, 7], [4, 5, 6, 7], [5, 0, 6], [5, 4, 3, 2, 1, 0]], FROSTR); [k.rock(r * 0.3, (math.cos(a) * r * 0.75, math.sin(a) * r * 0.75, h * f), scale=(1, 1, 1.7), paint=SNOWP, rough=0.3, sub=1) for a, f in ((4.0, 0.72), (5.3, 0.42), (3.3, 0.35), (0.6, 0.78))]; k.group(m, (x, y, -0.1), (0, lx, x * 23 % 60))
    k.tube([(-2.2, Y - 0.6, 2.2), (-1.0, Y - 0.7, 3.1), (0.5, Y - 0.7, 3.2), (2.0, Y - 0.6, 2.4)], [0.8, 0.75, 0.75, 0.9], FROSTR, n=7); k.box((2.9, 0.4, 2.7), (-0.4, Y - 0.75, 0), paint=VOID, taper=0.6)
    k.ball(1.0, (0, -1.6, -0.08), scale=(4.4, 2.2, 0.36), paint=SNOWP, sub=3, jitter=0.02); orecart(k, -1.6, -1.3, 20); [k.rock(0.5, (x, y, 0.1), paint=FROSTR, rough=0.25, sub=1) for x, y in ((4.2, -1.6), (-4.4, -1.6), (2.4, -2.6))]; return k

def forlornmine():
    """The Forlorn Mine: the vrykul's: a low hall of dark timber let into the rock, hides over it, two stout carved posts hung with cold blue lanterns, a dragon's neck curving up at either end."""
    k = Town('lm_pl_forlornmine', 1408, ARATH); Y = 1.0
    for x, y, z, r in ((-3.2, 3.2, 1.4, 2.0), (3.2, 3.2, 1.4, 2.0), (0, 3.8, 2.0, 2.5)): k.rock(r, (x, y, z), paint=FROSTR, rough=0.22, sub=2)
    k.box((7.0, 2.6, 0.9), (0, Y + 0.4, 0), paint=FORD, taper=0.97); k.box((6.0, 2.2, 2.4), (0, Y + 0.5, 0.8), paint=FORD, taper=0.94)
    for i in range(5): k.box((1.45, 3.0, 0.24), (-2.6 + 1.3 * i, Y + 0.3, 3.1 + 0.32 * (1 - abs(i - 2) / 2)), rot=(-7, (i - 2) * 7, (i * 37 % 7) - 3), paint=FORHIDE)
    k.box((1.9, 0.3, 2.5), (0, Y - 0.78, 0.1), paint=VOID); [k.ball(0.11, (x, Y - 0.98, z), paint=BLUEL, sub=1) for x, z in ((-0.4, 1.2), (0.35, 1.5), (0.1, 0.9))]
    for s in (-1, 1):
        x = s * 1.5; k.box((0.7, 0.7, 4.0), (x, Y - 1.0, 0), paint=FORW, taper=0.9); [k.box((0.84, 0.84, 0.2), (x, Y - 1.0, z), paint=FORD) for z in (0.3, 2.6, 3.7)]; k.box((0.95, 0.95, 0.25), (x, Y - 1.0, 4.0), paint=FORW)
        k.box((0.3, 0.3, 0.5), (x, Y - 1.62, 2.55), paint=BLUEL); k.box((0.42, 0.42, 0.1), (x, Y - 1.62, 3.05), paint=IRON); k.box((0.42, 0.42, 0.1), (x, Y - 1.62, 2.46), paint=IRON); k.box((0.1, 0.5, 0.1), (x, Y - 1.5, 3.2), paint=IRON)
        X = s * 3.5; k.box((2.0, 1.8, 1.1), (X, Y - 0.6, 0), paint=FORD, taper=0.92); [k.cyl(0.13, 0.13, 0.06, (X + d, Y - 1.5, 0.75), rot=(90, 0, 0), n=7, paint=IRON) for d in (-0.6, 0, 0.6)]
        k.tube(spline([(X, Y - 0.6, 0.9), (X + s * 0.1, Y - 0.7, 2.6), (X + s * 0.45, Y - 0.8, 4.1), (X + s * 0.2, Y - 0.9, 5.1), (X - s * 0.4, Y - 1.0, 5.2)], 3), [0.62, 0.6, 0.57, 0.52, 0.5, 0.47, 0.44, 0.42, 0.4, 0.38, 0.36, 0.33, 0.3], FORW, n=8)
        k.fin([(X - s * 0.35, Y - 1.0, 5.2), (X - s * 1.15, Y - 1.05, 4.75)], [0.75, 0.2], [0.55, 0.16], FORW); k.fin([(X + s * 0.1, Y - 0.9, 5.4), (X + s * 0.75, Y - 0.8, 6.0)], [0.5, 0.03], [0.14, 0.03], FORD); [k.fin([(X + s * (0.4 + 0.12 * i), Y - 0.75, 4.6 - 0.8 * i), (X + s * (0.95 + 0.1 * i), Y - 0.7, 4.8 - 0.8 * i)], [0.45, 0.03], [0.12, 0.03], FORD) for i in range(3)]
        k.tube([(X, Y - 0.62, 2.1), (X, Y - 0.62, 2.3)], 0.72, ROPE, n=8); k.tube([(s * 1.0, -2.6, 0), (s * 1.0, -2.6, 0.9)], 0.13, FORD, n=6); k.ball(0.2, (s * 1.0, -2.6, 1.1), paint=BLUEL, sub=1)
    k.box((4.2, 0.4, 0.5), (0, Y - 0.95, 2.75), paint=FORW); [k.box((2.8, 0.5, 0.12), (0, -0.9 - 0.52 * i, 0.02), paint=FORW if i % 2 else FORD) for i in range(4)]; return k

def underlight():
    """Underlight Mines: a dead trunk twisted round itself with a mouth at its top, the gnolls' hide shelters either side of a fire, the diggings' hole in the rock behind."""
    k = Town('lm_pl_underlight', 1409, ARATH)
    for x, y, z, r in ((-3.4, 3.8, 1.0, 1.9), (3.2, 3.9, 1.1, 2.0), (0.9, 4.3, 1.8, 2.0), (-1.3, 4.4, 1.4, 1.9), (5.0, 3.0, 0.5, 1.2)): k.rock(r, (x, y, z), paint=ULROCK, rough=0.2, sub=2)
    k.box((1.7, 0.5, 1.9), (3.1, 2.1, 0), paint=ULROCK); k.box((1.2, 0.5, 1.5), (3.1, 1.95, 0), paint=VOID)
    k.tube(spline([(0, 1.6, 0), (0.15, 1.6, 1.6), (-0.15, 1.6, 3.4), (-0.4, 1.5, 5.0), (-0.5, 1.2, 6.0)], 3), [1.9, 1.6, 1.4, 1.3, 1.22, 1.15, 1.1, 1.08, 1.05, 1.0, 0.98, 0.95, 0.85], STUMPD, n=10)
    for j in range(4): k.tube([(math.cos(a) * (1.75 - 0.055 * i * 1.4), 1.6 + math.sin(a) * (1.75 - 0.055 * i * 1.4) - 0.02 * i, 0.1 + 0.44 * i) for i in range(12) for a in [j * math.pi / 2 + i * 0.24]], 0.2, STUMPD, n=5)
    k.ball(0.75, (-0.52, 0.5, 5.75), scale=(0.8, 0.4, 1.15), paint=VOID, sub=2); k.fin([(-0.55, 1.4, 6.0), (-0.75, 0.9, 7.1)], [1.5, 0.05], [1.0, 0.05], STUMPD)
    for j in range(6): a = j * math.tau / 6 + 0.3; k.fin([(math.cos(a) * 1.4, 1.6 + math.sin(a) * 1.4, 0.6), (math.cos(a) * 2.6, 1.6 + math.sin(a) * 2.3, 0.0)], [0.6, 0.15], [0.7, 0.1], STUMPD)
    for x, t in ((-3.2, 14), (3.1, -18)):
        m = k.mark(); [k.tube([(-1.4, y, 0), (-1.4, 0.0, 1.95)], 0.08, STUMPD, n=5) for y in (-0.8, 0.9)]; [k.tube([(1.4, y, 0), (1.4, 0.0, 1.95)], 0.08, STUMPD, n=5) for y in (-0.8, 0.9)]; k.tube([(-1.7, 0, 1.9), (1.7, 0, 1.9)], 0.09, STUMPD, n=5); sheet2(k, [(-1.45, 1.25, 0.02), (1.45, 1.25, 0.02), (1.4, 0.62, 0.95), (-1.4, 0.62, 0.85), (1.35, 0, 1.98), (-1.35, 0, 1.98), (1.5, -1.15, 0.75), (-1.5, -1.2, 0.62)], [[0, 1, 2, 3], [3, 2, 4, 5], [5, 4, 6, 7]], TENTC); k.group(m, (x, -0.7, 0), (0, 0, t))
    [k.rock(0.24, (math.cos(a) * 0.62, -2.4 + math.sin(a) * 0.62, 0.08), paint=ULROCK, rough=0.25, sub=1) for a in [i * math.tau / 8 for i in range(8)]]; [k.tube([(math.cos(a) * 0.5, -2.4 + math.sin(a) * 0.5, 0.05), (0, -2.4, 0.45)], 0.07, STUMPD, n=5) for a in (0.3, 2.4, 4.5)]; k.lathe([(0, 0.1), (0.3, 0.15), (0.34, 0.4), (0.15, 0.8), (0, 1.1)], (0, -2.4, 0), 7, GLOWF)
    for x, y in ((-4.5, 0.2), (4.6, -0.4)): k.tube([(x, y, 0), (x, y, 2.2)], 0.08, STUMPD, n=5); k.lathe([(0, 0), (0.16, 0.05), (0.18, 0.2), (0, 0.6)], (x, y, 2.2), 6, GLOWF)
    return k

# ---- by the road ----
def stone(k, x, y, kind, turn=0, lean=0):
    m = k.mark(); T = k.st.tones[kind % len(k.st.tones)]
    if kind % 3 == 0: k.prism([(-0.36, 0), (0.36, 0), (0.36, 0.72), (0.26, 0.95), (0, 1.05), (-0.26, 0.95), (-0.36, 0.72)], -0.1, 0.1, T)
    elif kind % 3 == 1: k.box((0.72, 0.2, 0.95), (0, 0, 0), paint=T, taper=0.94); k.box((0.8, 0.26, 0.1), (0, 0, 0.9), paint=k.st.trim)
    else: k.box((0.2, 0.18, 1.2), (0, 0, 0), paint=T); k.box((0.72, 0.17, 0.2), (0, 0, 0.68), paint=T)
    k.box((0.9, 0.36, 0.13), (0, 0, 0), paint=k.st.foot); k.group(m, (0, 0, -0.03), (lean, lean * 0.6, 0)); k.group(m, (x, y, 0), (0, 0, turn))
def mound(k, x, y, turn=0): k.ball(1.0, (x, y, -0.03), scale=(0.42, 0.8, 0.2), paint=MOULD, sub=2, jitter=0.02)
SPOTS = [(-3.0, -0.6, 10), (-1.75, 0.1, 5), (1.75, 0.1, -5), (3.0, -0.6, -10), (-2.6, -2.7, 7), (-0.95, -2.2, 2), (0.95, -2.2, -2), (2.6, -2.7, -7)]
def graveyard():
    """A graveyard as WoW has by every town: two bowed rows of dark headstones, a low stone wall curved round behind them, the ground where the Spirit Healer waits between."""
    k = Town('lm_graveyard', 1420, GRAVE); R = 4.7
    for i in range(13):
        a = math.radians(8 + 164 * i / 12); x, y = math.cos(a) * R, -0.8 + math.sin(a) * (R - 0.6); m = k.mark(); [k.box((1.12, 0.42, 0.27), (0.04 * (j - 1), 0, 0.27 * j), paint=k.st.tones[(i + j) % 3]) for j in range(3)]; k.box((1.3, 0.56, 0.14 + 0.03 * (i % 2)), (0, 0, 0.8), paint=k.st.trim); k.group(m, (x, y, 0), (0, 0, math.degrees(a) + 90))
    for s in (-1, 1): x, y = s * (R - 0.02), -0.8 - 0.35; k.box((0.75, 0.75, 1.35), (x, y, 0), paint=k.st.tones[1]); k.box((0.92, 0.92, 0.18), (x, y, 1.35), paint=k.st.trim); k.cyl(0.42, 0.04, 0.4, (x, y, 1.53), n=4, paint=k.st.tones[0])
    for i, (x, y, t) in enumerate(SPOTS): stone(k, x, y + 0.75, i, t, (i * 37 % 7) - 3); mound(k, x, y)
    k.cyl(1.25, 1.2, 0.12, (0, 1.6, 0), n=14, paint=k.st.trim); k.cyl(0.95, 0.95, 0.05, (0, 1.6, 0.12), n=14, paint=k.st.tones[2]); return k
def graveyard_wild():
    """The trappers' (Grizzly Hills), for the wild north: a fence of logs curved round heaps of earth, plain slabs leaning at their heads."""
    k = Town('lm_graveyard_wild', 1421, GRAVE); R = 4.7
    P_ = [(math.cos(math.radians(a)) * R, -0.8 + math.sin(math.radians(a)) * (R - 0.6)) for a in range(2, 179, 22)]
    for i, (x, y) in enumerate(P_): k.cyl(0.24, 0.2, 1.0, (x, y, 0), n=7, paint=SIGNW); k.cyl(0.21, 0.19, 0.05, (x, y, 1.0), n=7, paint=LOGY)
    for p, q in zip(P_, P_[1:]): [k.tube([(p[0], p[1], z), (q[0], q[1], z + 0.05)], 0.13, LOGY if z < 0.5 else SIGNW, n=6) for z in (0.3, 0.72)]
    for i, (x, y, t) in enumerate(SPOTS): k.box((0.5, 0.14, 0.95), (x, y + 0.75, -0.05), rot=((i * 37 % 13) - 6, (i * 29 % 13) - 6, t), paint=k.st.tones[i % 3], taper=0.8); mound(k, x, y)
    k.cyl(1.2, 1.15, 0.1, (0, 1.6, 0), n=9, paint=k.st.foot); k.logs(-3.4, -4.2, 3, 1.6, 0.16, 20); return k
SPIRIT = Paint('#c8e8ff', top='#f0faff', dark=0.75, smooth=True)
def healer():
    """The Spirit Healer: a hooded woman of pale light with no feet, her wings long loose ribbons that sweep out and down like feathers. Drawn see-through, and only to a ghost (src/ui/spiritHealer.ts), so all one paint."""
    k = Town('lm_spirit_healer', 1430, GRAVE); S = SPIRIT
    k.lathe([(0.02, 0.55), (0.16, 0.9), (0.34, 1.5), (0.4, 2.1), (0.3, 2.65), (0.24, 2.95), (0.36, 3.3), (0.3, 3.55), (0.12, 3.7)], (0, 0, 0), 12, S)
    k.ball(0.25, (0, -0.04, 3.95), scale=(0.88, 1, 1.12), paint=S, sub=2); k.lathe([(0.34, 3.58), (0.33, 3.9), (0.24, 4.2), (0.06, 4.42)], (0, 0.09, 0), 10, S)
    for s in (-1, 1):
        k.tube([(s * 0.34, 0, 3.4), (s * 0.55, -0.15, 2.95), (s * 0.36, -0.42, 2.6)], [0.12, 0.1, 0.07], S, n=6); k.fin([(s * 0.5, -0.12, 3.0), (s * 0.6, 0.02, 2.4), (s * 0.55, 0.1, 1.9)], [0.3, 0.26, 0.03], [0.08, 0.06, 0.02], S)
        k.fin([(s * 0.2, 0.2, 3.35), (s * 0.95, 0.35, 4.15), (s * 1.9, 0.4, 4.35), (s * 2.6, 0.38, 3.95)], [0.3, 0.42, 0.36, 0.2], [0.12, 0.14, 0.12, 0.08], S)
        for i in range(8): u = i / 7; x0 = 0.6 + 2.0 * u; z0 = 3.95 + 0.42 * math.sin(math.pi * min(1, 0.25 + u * 0.7)); L = 1.6 + 1.35 * u; w = 0.34 - 0.08 * u; k.fin([(s * x0, 0.38, z0), (s * (x0 + 0.25 + 0.45 * u), 0.42, z0 - L * 0.38), (s * (x0 + 0.42 + 1.1 * u), 0.4, z0 - L * 0.75), (s * (x0 + 0.5 + 1.75 * u), 0.3, z0 - L)], [w, w * 1.05, w * 0.7, 0.02], [0.05, 0.05, 0.04, 0.01], S)
        for j in range(2): k.fin([(s * (0.14 + 0.16 * j), 0.02, 1.7), (s * (0.24 + 0.3 * j), 0.1, 1.0), (s * (0.16 + 0.4 * j), 0.22, 0.35)], [0.22, 0.16, 0.02], [0.05, 0.04, 0.01], S)
    return k
def signpost():
    k = Kit('lm_signpost', 1440); k.box((0.24, 0.24, 2.55), (0, 0, 0), rot=(0, 2, 8), paint=SIGNW); k.cyl(0.2, 0.03, 0.22, (0.08, 0, 2.52), n=4, paint=SIGNW); [k.rock(0.24, (x, y, 0.05), paint=MINER, rough=0.25, sub=1) for x, y in ((0.26, 0.1), (-0.24, 0.14), (0.02, -0.28))]; return k
def signarm(n):
    """One arm, laid out along -y (the front) from the post: a post has up to four, each a model of its own height (1 the highest), turned to its own road."""
    k = Human(f'lm_signarm_{n}', 1440 + n, SIGNST); z = 2.46 - 0.44 * n; w = (n * 37 % 5 - 2) * 0.03
    k.prism([(-1.5 + w, z + 0.14), (-1.12 + w, z - 0.07), (0.24, z - 0.07), (0.3, z + 0.35), (-1.12 + w, z + 0.35)], -0.05, 0.05, SIGNW); k.box((0.1, 0.16, 0.1), (0, 0, z + 0.09), paint=IRON)
    for s in (-1, 1): [k.box((b, 0.02, 0.05), (x, s * 0.055, z + h), paint=LOGD) for x, h, b in ((-0.66, 0.2, 0.62), (-0.58, 0.07, 0.42))]
    k.group(0, rot=(0, 0, 90)); return k
def signstone():
    """The dwarves': a carved block of pale stone on a stepped foot, a deep lid; its arms are `signstonearm`."""
    k = Human('lm_signstone', 1442, SIGNST); T = SIGNST; k.box((1.15, 1.15, 0.2), (0, 0, 0), paint=T.foot); k.box((0.98, 0.98, 0.16), (0, 0, 0.2), paint=T.trim); k.box((0.78, 0.78, 0.8), (0, 0, 0.36), paint=T.tones[0]); k.box((1.0, 1.0, 0.16), (0, 0, 1.12), paint=T.trim); k.box((0.88, 0.88, 0.18), (0, 0, 1.28), paint=T.tones[2])
    for a in range(4): m = k.mark(); k.box((0.5, 0.06, 0.5), (0, -0.4, 0.5), paint=T.tones[1]); [k.box((0.09, 0.08, 0.62), (s * 0.32, -0.39, 0.45), paint=T.trim) for s in (-1, 1)]; [k.box((0.12, 0.05, 0.08), (x, -0.5, 1.16), paint=T.foot) for x in (-0.3, 0, 0.3)]; k.group(m, rot=(0, 0, 90 * a))
    return k
def signstonearm(): k = Human('lm_signstonearm', 1449, SIGNST); z = 0.6; k.prism([(-1.12, z + 0.17), (-0.9, z), (-0.36, z), (-0.36, z + 0.34), (-0.9, z + 0.34)], -0.12, 0.12, SIGNST.tones[2]); k.prism([(-0.95, z + 0.17), (-0.84, z + 0.08), (-0.45, z + 0.08), (-0.45, z + 0.26), (-0.84, z + 0.26)], -0.15, 0.15, SIGNST.trim); k.group(0, rot=(0, 0, 90)); return k

ALL = {f.__name__: f for f in (fjordlift, ancientlift, draenethyst, farshiremine, honormine, thrallmine, frozenmine, forlornmine, underlight, graveyard, graveyard_wild, healer, signpost, signstone, signstonearm)} | {f'signarm{n}': (lambda n=n: signarm(n)) for n in (1, 2, 3, 4)}
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
