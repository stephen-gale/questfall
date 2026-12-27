# The places a second look found missing (Steve 2026-12-27: "What else could have slipped through your criterion?"): dungeons with no
# way in to be seen, places left out for a reason that WoW's picture of them doesn't bear out, and places marked with a general model.
# Each after WoW's picture (docs/landmark-census.md). The old world's here, Outland's and Northrend's in lm_named4.py.
#
#   python scripts/blender/lm_named3.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_named2
from lm_named2 import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
ARKK = Stone('#a8b09c', '#98a28e', '#b6bca8', '#c4c8b4', '#7c8672', '#525c4a'); ARKMOSS = P('#5a7a3c', '#7a9a50', 0.65, 0.4, var='#4c6a34')
HAKK = Stone('#4f4d30', '#434329', '#595739', '#636140', '#363622', '#212115'); HAKMOSS = P('#4c5a24', '#66762e', 0.55, 0.45, var='#3e4a1e')
FATHOM = Stone('#55545c', '#4a4950', '#605f68', '#6e6c74', '#3c3b42', '#242428')
SHEDW = P('#968e80', '#b0a898', 0.74, 0.35, var='#847c6e'); SHEDR = Roof('#8a6844', '#76583a', '#5a4230'); STAKEW = P('#8c7656', '#b89c74', 0.65, 0.35, var='#766248')
FARST = Stone('#8a9890', '#7c8a84', '#98a69c', '#a8b4a8', '#66746e', '#46524e'); FARP = Roof('#7a4c98', '#683f86', '#c89a3c'); FARGOLD = P('#c8963a', '#e6b858', 0.72, 0.25); FARV = P('#6a3c88', '#8650a4', 0.75, 0.25); FARWALL = P('#c8ac74', '#dcc48c', 0.85, 0.2)
DMAW = Stone('#8c7a62', '#7c6c56', '#9a886e', '#a8967c', '#665844', '#443a2e'); DMAWP = P('#5c4a34', '#7a6448', 0.6, 0.4, var='#4c3c2a'); DMAWI = P('#5a6470', '#7c8894', 0.65, 0.3)
SOUTHW = Stone('#a89a9c', '#988a8e', '#b6a8a6', '#c2b4b0', '#7c6e74', '#544a50'); SOUTHP = Roof('#5a4048', '#4a343c', '#7a5a50'); SOUTHV = P('#6a4a50', '#86626a', 0.7, 0.3)
IRONT = Paint('#8a6a4c', top='#b89a70', dark=0.5, blotch=0.45, var='#6e5238'); IRONSLIME = Paint('#3ce82c', dark=1.0, glow=('#28b81c', 0.26)); IRONSOIL = P('#4a4430', '#625a3e', 0.6, 0.35)
KODOR = Paint('#3c4468', top='#59628a', dark=0.55, blotch=0.35, var='#343b5c'); KODOG = P('#22283e', '#2c3450', 0.8, 0.2)
LARIS = Stone('#a4b0a0', '#94a292', '#b2bcac', '#c0c8b8', '#7a8878', '#525e52'); LARISM = P('#567a44', '#74985a', 0.62, 0.4)
DAISV = Stone('#4c4470', '#403a62', '#58507e', '#686090', '#34304e', '#201c34'); DAISI = P('#6a6874', '#8c8a96', 0.6, 0.3); GONG = P('#c87838', '#e49a54', 0.85, 0.2); GONGD = P('#5c2c14', '#74401e', 0.8, 0.2)
MAWHILL = Paint('#8a7040', top='#b0945a', dark=0.5, blotch=0.4, var='#74602f'); MAWWOOD = P('#7a6244', '#9a8060', 0.62, 0.35, var='#665036')
VENTW = P('#5e4c44', '#7a645a', 0.65, 0.35, var='#4e3e38'); VENTI = P('#4a4e5c', '#686e7e', 0.6, 0.3); VENTR = Roof('#6a4a38', '#5a3e30', '#4a3628'); SMOKE = P('#3a3230', '#544a46', 0.8, 0.3)
STRATW = P('#5a3c28', '#74503a', 0.6, 0.4, var='#48301f'); STRATST = Stone('#76685e', '#685a52', '#847468', '#928276', '#54483f', '#362e28'); EMBERW = Paint('#ff8a28', dark=1.0, glow=('#e85a10', 0.34))
RAVMB = Paint('#b8c4ae', top='#d6dec8', dark=0.6, blotch=0.3, var='#8aa882')

def ringof(k, n, r, at=(0, 0), a0=0.0): return [(at[0] + math.cos(a0 + i / n * math.tau) * r, at[1] + math.sin(a0 + i / n * math.tau) * r, math.degrees(a0 + i / n * math.tau)) for i in range(n)]

def annulus(k, r0, r1, z0, z1, at, paint, n=32):
    """A flat ring, square in section, open at its middle."""
    v = [(at[0] + math.cos(i / n * math.tau) * r, at[1] + math.sin(i / n * math.tau) * r, z) for r, z in ((r0, z0), (r1, z0), (r1, z1), (r0, z1)) for i in range(n)]
    k.mesh(v, [[j * n + i, j * n + (i + 1) % n, (j + 1) % 4 * n + (i + 1) % n, (j + 1) % 4 * n + i] for j in range(4) for i in range(n)], paint)

def drumtower(k, x, y, r, h, dome=True, n=12):
    """A round marble tower: pilasters, a deep moulded head, and a shallow carved dome."""
    st = k.st; k.drum(r, r * 0.94, 0, h, max(4, round(h / 0.7)), n=14, at=(x, y)); k.ring(r * 1.16, 0, 0.6, (x, y), paint=st.foot); k.ring(r * 1.1, h * 0.34, 0.22, (x, y))
    for a, b, t in ringof(k, n, r * 1.0, (x, y)): k.box((0.3, 0.42, h * 0.92), (a, b, 0.3), rot=(0, 0, t), paint=st.trim)
    k.ring(r * 1.14, h - 0.1, 0.3, (x, y), paint=st.foot); k.ring(r * 1.26, h + 0.2, 0.3, (x, y))
    if dome: k.lathe([(r * 1.1, 0), (r * 1.02, 0.4), (r * 0.72, 0.85), (r * 0.3, 1.1), (0.05, 1.18)], (x, y, h + 0.5), 16, st.tones[1])

def arkkoran():
    """The Temple of Arkkoran: a wide flight of pale stone up between two fluted porches, each under half of a broken pediment, to a
    domed round hall; a fat round tower at either side, a fallen arch and moss over all of it."""
    k = Town('lm_pl_arkkoran', 940, ARKK); st = k.st; Y = 4.0
    for s in (-1, 1): drumtower(k, s * 5.3, 1.6, 1.55, 4.3); k.wall((s * 1.8, Y + 0.6), (s * 5.0, 2.8), 0, 2.7, 4, 4, top=st.trim)
    k.drum(2.7, 2.6, 0, 4.6, 7, n=20, at=(0, Y)); k.ring(2.95, 4.5, 0.35, (0, Y), paint=st.foot); k.ring(3.2, 4.85, 0.35, (0, Y)); k.lathe([(2.9, 0), (2.8, 0.45), (2.1, 1.05), (1.1, 1.5), (0.1, 1.65)], (0, Y, 5.2), 22, st.tones[1])
    for i in range(7): t = i / 7 * math.tau + 0.4; k.tube([(math.cos(t) * r, Y + math.sin(t) * r, 5.24 + z) for r, z in ((2.85, 0.45), (2.12, 1.05), (1.1, 1.5))], 0.11, ARKMOSS if i % 3 == 0 else st.trim, n=5)
    F = Y - 2.75; k.box((2.7, 0.9, 3.6), (0, F + 0.2, 0), paint=st.tones[2]); k.prism([(-1.7, 3.6), (1.7, 3.6), (0, 4.5)], F - 0.4, F + 0.6, st.trim); k.round_door(F - 0.3, 1.0, 1.7, 1.6, wood=False)
    n = 11; [k.box((2.4, 0.5, 1.6 * (n - i) / n), (0, F - 0.4 - i * 0.44, 0), paint=st.tones[i % 3]) for i in range(n)]
    for s in (-1, 1):
        k.mesh([(s * 1.2, F, 0), (s * 1.6, F, 0), (s * 1.6, F - 5.3, 0), (s * 1.2, F - 5.3, 0), (s * 1.2, F, 2.0), (s * 1.6, F, 2.0), (s * 1.6, F - 5.3, 0.3), (s * 1.2, F - 5.3, 0.3)], [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], st.trim)
        for x, y in ((2.0, -0.9), (3.3, -0.9), (2.0, 0.6), (3.3, 0.6)): k.fluted(s * x, y, 2.5, 0.36)
        k.box((2.5, 2.7, 0.4), (s * 2.65, -0.15, 3.0), paint=st.foot); k.box((2.7, 2.9, 0.24), (s * 2.65, -0.15, 3.4), paint=st.trim)
        k.prism([(s * 4.1, 3.62), (s * 1.45, 3.62), (s * 1.3, 3.95), (s * 1.05, 4.75), (s * 1.3, 4.9)], -1.65, 1.35, st.tones[2]); k.tube([(s * 4.15, -1.66, 3.72), (s * 1.2, -1.66, 4.88)], 0.17, st.trim, n=5); k.ball(0.45, (s * 3.0, -0.6, 4.25), scale=(1.5, 1.2, 0.4), paint=ARKMOSS, sub=2, jitter=0.15)
    k.fluted(-1.9, -4.2, 1.7, 0.3); k.tube([(-1.9, -4.2, 2.1), (-1.5, -4.2, 2.75), (-0.7, -4.2, 3.0), (-0.1, -4.2, 2.6)], 0.27, ARKMOSS, n=6); k.fluted(0.9, -4.3, 1.4, 0.3, broken=True); [k.rock(r, (x, y, 0), paint=st.tones[2]) for x, y, r in ((2.6, -3.6, 0.5), (3.4, -4.2, 0.35), (2.0, -4.4, 0.3), (-3.4, -3.4, 0.4))]; return k

def hakkar():
    """The head of the Temple of Atal'Hakkar, all of it that stands clear of the swamp: a great carved lintel dipping at its middle on
    leaning stone legs, a square carved block standing over the end of it, stepped terraces and a kerbed stair, all hung with moss."""
    k = Town('lm_pl_hakkar', 941, HAKK); st = k.st
    for w, d, z, h in ((10.6, 6.2, 0, 0.7), (8.6, 4.8, 0.7, 0.6)): k.box((w, d, h), (0, 0.8, z), paint=st.tones[0], bevel=0.08); k.box((w + 0.25, d + 0.25, 0.2), (0, 0.8, z + h - 0.1), paint=st.trim); [k.box((0.5, 0.14, h * 0.5), (-w / 2 + 0.7 + i * (w - 1.4) / 9, 0.8 - d / 2 - 0.04, z + h * 0.2), paint=st.foot) for i in range(10)]
    k.drum(1.5, 1.45, 1.3, 2.7, 2, n=12, at=(-1.4, -0.3)); k.ring(1.62, 2.55, 0.25, (-1.4, -0.3))
    for x, y, a in ((-3.2, 0.9, 12), (-1.4, 0.3, -6), (2.9, 0.9, -12), (-2.6, 2.4, 10), (2.7, 2.4, -10)): k.box((1.0, 1.0, 3.3), (x, y, 1.2), rot=(0, a, 0), paint=st.tones[2], taper=0.86)
    N = 10; P0 = lambda i: (-5.0 + i, 4.35 + 0.012 * (i - 4.6) ** 2 * 1.8 + (0.12 if i in (0, N) else 0))
    for i in range(N): (x0, z0), (x1, z1) = P0(i), P0(i + 1); k.prism([(x0, z0 - 0.45), (x1 + 0.03, z1 - 0.45), (x1 + 0.03, z1 + 0.5), (x0, z0 + 0.5)], -0.45, 2.9, st.tones[i % 3]); k.prism([(x0 + 0.12, z0 - 0.12), (x1 - 0.12, z1 - 0.12), (x1 - 0.12, z1 + 0.2), (x0 + 0.12, z0 + 0.2)], -0.56, -0.4, st.foot)
    k.box((2.1, 2.2, 2.0), (-1.9, 1.1, 4.7), paint=st.tones[1], taper=1.06); k.box((2.4, 2.5, 0.25), (-1.9, 1.1, 6.7), paint=st.trim); k.box((1.5, 0.14, 1.2), (-1.9, -0.05, 5.1), paint=st.foot); [k.tube([(-1.9 + s * (0.3 - 0.05 * j) + s * math.cos(a) * (0.3 - 0.05 * j), -0.16, 5.75 + math.sin(a) * (0.42 - 0.06 * j)) for j, a in enumerate((-1.6, -0.6, 0.6, 1.6, 2.6, 3.6))], 0.07, st.trim, n=4) for s in (-1, 1)]; [k.tube([(-1.9 + x, 0.0, 5.2), (-1.9 + x, -0.05, 4.7 - 0.3 * (x == 0))], [0.12, 0.05], HAKMOSS, n=4) for x in (-0.7, 0, 0.6)]
    n = 8; [k.box((1.9, 0.42, 1.3 * (n - i) / n), (3.1, -1.75 - i * 0.4, 0), paint=st.tones[i % 2]) for i in range(n)]
    for s in (-1, 1): k.mesh([(3.1 + s * 1.0, -1.5, 0), (3.1 + s * 1.5, -1.5, 0), (3.1 + s * 1.5, -5.2, 0), (3.1 + s * 1.0, -5.2, 0), (3.1 + s * 1.0, -1.5, 2.0), (3.1 + s * 1.5, -1.5, 2.0), (3.1 + s * 1.5, -5.2, 0.35), (3.1 + s * 1.0, -5.2, 0.35)], [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], st.trim)
    for x, y, z, r in ((-4.2, 0.6, 5.1, 0.8), (3.8, 0.7, 5.2, 0.9), (0.9, 1.0, 4.9, 0.8), (-4.6, -1.4, 0.8, 0.7), (4.3, 2.4, 0.9, 0.8)): k.ball(r, (x, y, z), scale=(1.5, 1.2, 0.32), paint=HAKMOSS, sub=2, jitter=0.18)
    for i in range(13): x = -4.6 + i * 0.76; z = 4.0 + 0.02 * (x + 0.4) ** 2; k.tube([(x, -0.62, z), (x + 0.05, -0.66, z - k.r.uniform(0.4, 1.2))], [0.09, 0.02], HAKMOSS, n=4)
    k.rock(0.6, (-4.4, -3.2, 0), paint=st.tones[1]); k.rock(0.4, (-3.4, -3.8, 0), paint=st.tones[2]); return k

def blackfathom():
    """The way down to the Blackfathom Deeps: a square well of the Highborne's stone sunk among worn paving, and over it an open
    pavilion of three square storeys on carved posts, each smaller than the last, its top a square ring open to the sky."""
    k = Town('lm_pl_blackfathom', 942, FATHOM); st = k.st; Y = 0.6
    def frame(w, z, h, t, notch=False):
        for i in range(4): L = w - (2 * t if i % 2 else 0); m = k.mark(); k.box((L, t, h), (0, -w / 2 + t / 2, z), paint=st.tones[i % 3]); k.box((L + (-0.2 if i % 2 else 0.2), t + 0.2, 0.2), (0, -w / 2 + t / 2, z + h - 0.06), paint=st.trim); [k.ball(0.26, (-w / 2 + 0.6 + j * (w - 1.2) / 5, -w / 2 - 0.02, z + h * 0.48), scale=(1.2, 0.3, 0.9), paint=st.foot, sub=1) for j in range(6)]; notch and k.box((w * 0.52, 0.5, h - 0.02), (0, -w / 2 - 0.2, z), paint=st.tones[2]); notch and k.box((w * 0.55, 0.6, 0.2), (0, -w / 2 - 0.22, z + h - 0.1), paint=st.trim); k.group(m, rot=(0, 0, 90 * i)); k.group(m, loc=(0, Y, 0))
    frame(6.6, 0, 0.75, 0.9); k.box((4.9, 4.9, 0.06), (0, Y, 0.02), paint=VOID); [k.box((1.6, 0.4, 0.6 - 0.09 * i), (0, Y + 2.2 - i * 0.4, 0), paint=st.tones[i % 2]) for i in range(6)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            for z, h, q in ((0.7, 1.9, 2.05), (3.5, 1.4, 1.35)): k.box((0.85, 0.85, h), (sx * q, Y + sy * q, z), paint=st.tones[2], taper=0.84); k.box((1.05, 1.05, 0.22), (sx * q, Y + sy * q, z + h - 0.2), paint=st.trim); k.box((1.05, 1.05, 0.25), (sx * q, Y + sy * q, z), paint=st.foot)
    frame(5.2, 2.6, 0.95, 1.1, True); frame(3.8, 4.9, 0.85, 0.95)
    for i in range(46):
        a = k.r.uniform(0, math.tau); r = k.r.uniform(3.6, 5.6); x, y = round(math.cos(a) * r / 0.95) * 0.95, round(math.sin(a) * r / 0.95) * 0.95
        if max(abs(x), abs(y)) > 3.5: k.box((0.88, 0.88, 0.1 + k.r.uniform(0, 0.07)), (x, Y + y, 0), rot=(0, 0, k.r.uniform(-4, 4)), paint=st.tones[i % 3])
    for x, y, s in ((3.9, -2.6, 0.9), (-3.8, -2.9, 0.7), (4.4, 2.6, 0.8)): k.shard(x, y, 1.1 * s, 0.24 * s, (0.2, 0), MOONP); k.shard(x + 0.3, y + 0.1, 0.7 * s, 0.18 * s, (0.3, -0.1), MOONP)
    k.box((1.0, 0.9, 0.7), (-3.6, -3.6, 0), rot=(6, 4, 24), paint=st.tones[2]); return k

def shed(k, x, y, w, d, h, turn=0, broken=False):
    m = k.mark(); k.box((w, d, h), (0, 0, 0.3), paint=SHEDW); k.box((w + 0.12, d + 0.12, 0.3), (0, 0, 0), paint=k.st.foot)
    for i in range(round(w / 0.95) + 1): X = -w / 2 + i * w / round(w / 0.95); k.box((0.17, 0.12, h), (X, -d / 2 - 0.04, 0.3), paint=TIMBER)
    k.box((w + 0.1, 0.14, 0.18), (0, -d / 2 - 0.05, h * 0.55 + 0.3), paint=TIMBER); [k.window(q * w * 0.27, -d / 2 - 0.02, 1.0, 0.5, 0.5, glass=VOID) for q in (-1, 1)]; k.box((0.75, 0.16, 1.3), (0, -d / 2 - 0.03, 0.3), paint=VOID)
    q = k.mark(); k.pitched(d / 2, h + 0.3, d * 0.24, -w / 2, w / 2, SHEDR, rows=4, over=0.4, ends=SHEDW, sag=0.1); k.group(q, rot=(0, 0, 90))
    if broken: k.box((1.1, 0.9, 0.12), (w * 0.3, -0.5, h + 0.75), rot=(-22, 6, 10), paint=VOID); [k.box((0.12, 1.4, 0.1), (w * 0.3 + a, -0.5, h + 0.78), rot=(-24, 0, a * 30), paint=TIMBER) for a in (-0.4, 0.1, 0.45)]
    k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
def palisade(k, pts, h=1.5):
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        L = math.hypot(bx - ax, by - ay); n = max(2, round(L / 0.34))
        for i in range(n): t = i / n; q = h * k.r.uniform(0.86, 1.14); X, Y = ax + (bx - ax) * t, ay + (by - ay) * t; k.cyl(0.18, 0.16, q, (X, Y, 0), n=6, paint=STAKEW); k.cyl(0.16, 0.0, 0.4, (X, Y, q), n=6, paint=LOGEND)
        k.tube([(ax, ay, h * 0.6), (bx, by, h * 0.6)], 0.1, TIMBER, n=5)
def stilttower(k, x, y, h=4.4, turn=0):
    m = k.mark(); [k.tube([(a * 1.0, b * 1.0, 0), (a * 0.68, b * 0.68, h + 1.5)], [0.17, 0.13], TIMBER, n=6) for a in (-1, 1) for b in (-1, 1)]
    for i in range(4): q = k.mark(); k.tube([(-0.95, -0.95, 0.4), (0.78, -0.78, h * 0.62)], 0.08, TIMBER, n=4); k.box((1.7, 0.1, 0.5), (0, -0.82, h + 0.12), paint=SHEDW); k.group(q, rot=(0, 0, 90 * i))
    k.box((1.9, 1.9, 0.16), (0, 0, h), paint=OLDWOOD); k.hip(1.7, 1.7, h + 1.45, 0.75, SHEDR, rows=3, over=0.35); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))

def internment():
    """The Lordamere Internment Camp: grey plank barracks under brown shingles inside a palisade of sharpened stakes, the nearest with a
    hole in its roof, and tall watchtowers on stilts at the corners."""
    k = Town('lm_pl_internment', 943, GREY); shed(k, -3.0, 3.6, 4.6, 2.6, 2.7, 6); shed(k, 1.6, 4.1, 3.4, 2.2, 1.5, -4); shed(k, -0.9, 0.2, 5.0, 2.5, 1.6, -8, True)
    palisade(k, [(-6.2, -1.6), (-6.6, 2.4), (-5.8, 5.8), (0, 6.6), (4.8, 5.6), (5.4, 2.2)]); palisade(k, [(-6.2, -1.6), (-4.4, -3.0), (-2.4, -3.2)]); palisade(k, [(5.4, 0.2), (4.9, -2.2), (2.6, -3.1)])
    stilttower(k, 4.0, -0.7, 4.3, 12); stilttower(k, 5.0, 4.4, 3.4, -8); [k.cyl(0.22, 0.2, 2.6, (x, -3.25, 0), n=7, paint=STAKEW) for x in (-1.2, 1.2)]; k.tube([(-1.6, -3.25, 2.5), (1.6, -3.25, 2.5)], 0.15, STAKEW, n=6)
    k.crate(-4.6, -1.0, 0.8, 14); k.barrel(-3.7, -1.7, 0.42); k.barrel(2.4, -1.4, 0.4); k.fire(0.8, -1.7, 0.55); return k

def farstrider():
    """The Farstrider Lodge: the elves' hunting lodge on a rock ledge: a long low hall and a hooded hall across its end, under violet
    slates with golden beams swept far up at the gables, all on a violet deck carried by fat carved stone posts."""
    k = Town('lm_pl_farstrider', 944, FARST); st = k.st
    for x, y, r, h in ((-4.4, 3.6, 2.4, 3.0), (0, 4.6, 2.6, 3.6), (4.2, 4.0, 2.4, 3.2), (-6.0, 1.4, 1.5, 1.6), (6.0, 1.8, 1.5, 1.7)): k.crag(x, y, r, h, ALGRK)
    k.box((10.6, 3.6, 0.3), (0, 0.9, 1.45), paint=FARV); k.box((10.8, 3.8, 0.12), (0, 0.9, 1.75), paint=FARGOLD); k.box((4.4, 5.0, 0.32), (2.6, 0.0, 1.46), paint=FARV); k.box((4.6, 5.2, 0.12), (2.6, 0.0, 1.77), paint=FARGOLD)
    for x, y in ((-4.6, -0.6), (-1.9, -0.6), (1.0, -2.1), (4.2, -2.1)): k.lathe([(0.62, 0), (0.5, 0.3), (0.62, 0.8), (0.46, 1.15), (0.62, 1.45)], (x, y, 0), 10, st.tones[1]); k.ring(0.64, 0.72, 0.16, (x, y), n=10)
    k.box((6.2, 2.2, 1.5), (-2.2, 1.2, 1.85), paint=FARWALL); [k.lathe([(0.24, 0), (0.18, 0.2), (0.22, 0.8), (0.17, 1.1), (0.3, 1.5)], (x, -0.3, 1.85), 8, st.trim) for x in (-5.0, -3.6, -2.2, -0.8)]
    m = k.mark(); k.pitched(1.5, 3.3, 1.5, -3.6, 3.3, FARP, rows=5, sag=0.6, lift=0.5, bow=-0.3, over=0.5, ends=FARV); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(-2.0, 1.1, 0)); k.tube([(-6.9, 1.1, 6.0), (-6.2, 1.1, 5.0), (-4.6, 1.1, 4.5), (-1.0, 1.1, 4.5)], [0.1, 0.24, 0.2, 0.2], FARGOLD, n=6)
    k.box((3.0, 3.2, 1.6), (2.6, 0.7, 1.85), paint=FARWALL); [k.lathe([(0.28, 0), (0.2, 0.25), (0.26, 0.9), (0.2, 1.2), (0.36, 1.7)], (2.6 + s * 1.6, y, 1.85), 8, st.trim) for s in (-1, 1) for y in (-1.9, -0.2)]; k.box((0.9, 0.12, 1.3), (2.6, -0.95, 1.85), paint=VOID)
    for z, w, r, y0, y1 in ((3.6, 1.8, 2.5, -2.5, 2.6), (3.2, 2.1, 1.3, -3.0, -1.6)):
        m = k.mark(); k.pitched(w, z, r, y0, y1, FARP, rows=6, sag=0.7, lift=0.6, bow=-0.35, over=0.5); k.group(m, loc=(2.6, 0, 0))
        for s in (-1, 1): k.tube([(2.6 + s * (w + 1.1), y0 - 0.2, z + 0.5), (2.6 + s * (w + 0.4), y0 - 0.15, z + 0.05), (2.6 + s * w * 0.5, y0 - 0.15, z + r * 0.42), (2.6, y0 - 0.2, z + r + 0.35)], [0.14, 0.22, 0.2, 0.2], FARGOLD, n=6)
        k.tube([(2.6, y0 + 1.4, z + r - 0.15), (2.6, y0, z + r + 0.4), (2.6, y0 - 0.8, z + r + 1.5)], [0.2, 0.28, 0.14], FARGOLD, n=6)
    [k.box((1.3, 0.4, 1.7 - i * 0.21), (-1.2, -1.2 - i * 0.36, 0), paint=st.tones[i % 2]) for i in range(8)]
    k.lantern(-3.2, -2.6); k.elfbanner(5.6, -2.2, 2.8); k.bush(-5.4, -1.6, 0.6); k.bush(4.9, -3.0, 0.5); return k

def dragonmaw():
    """The Dragonmaw Gates: two tall doors of lashed logs strapped with iron, both standing open, between walls of rough stone toothed
    with timber and horns, the hill climbing at either side."""
    k = Town('lm_pl_dragonmaw', 945, DMAW); st = k.st
    for s in (-1, 1):
        k.wall((s * 2.2, 0.6), (s * 6.0, 1.4), 0, 3.4, 5, 5, thick=1.0, top=st.trim); [k.crag(s * x, y, r, h, MAWHILL) for x, y, r, h in ((6.4, 2.0, 2.0, 3.4), (4.6, 3.4, 2.2, 3.0), (7.4, 0.0, 1.4, 1.8))]
        for i in range(4): X = s * (2.7 + i * 1.0); k.box((0.75, 1.3, 0.6), (X, 0.7 + i * 0.2, 3.35), rot=(8, 0, 0), paint=st.tones[i % 3], taper=0.7); k.tube([(X, 0.1 + i * 0.2, 3.5), (X + s * 0.1, -0.5 + i * 0.2, 3.9), (X + s * 0.05, -0.6 + i * 0.2, 4.6)], [0.2, 0.15, 0.02], TUSKG, n=6)
        k.tube([(s * 1.95, 0.3, 0), (s * 1.95, 0.3, 4.5)], [0.36, 0.3], DMAWP, n=8); k.cyl(0.3, 0.0, 1.0, (s * 1.95, 0.3, 4.5), n=8, paint=DMAWI)
        m = k.mark(); n = 6
        for i in range(n): x = -(0.2 + i * 0.34); h = 4.1 + (0.35 if i in (0, n - 1) else 0) - 0.1 * i; k.cyl(0.18, 0.16, h, (x, 0, 0.12), n=7, paint=DMAWP); k.cyl(0.18, 0.0, 0.7 if i % 2 == 0 else 0.4, (x, 0, h + 0.1), n=7, paint=DMAWI if i % 2 == 0 else LOGEND)
        for z in (0.5, 1.5, 2.6, 3.6): k.box((2.2, 0.46, 0.22), (-1.05, 0, z), paint=DMAWI); [k.ball(0.09, (-0.25 - 0.4 * j, -0.24, z + 0.11), paint=st.trim, sub=1) for j in range(5)]
        k.group(m, rot=(0, 0, 38 if s > 0 else 142)); k.group(m, loc=(s * 1.95, 0.0, 0))
    k.fire(3.3, -1.7, 0.7); k.skull(-2.6, -2.2, 0, 0.36, 24); [k.tube([(x, -2.2, 0), (x + 0.2, -2.7, 1.2)], [0.13, 0.01], LOGEND, n=5) for x in (3.9, 4.4, 4.9, -4.0, -4.6)]; return k

def southwind():
    """Southwind Village: a night elf village the sand and the silithid had: a tall broken gate-tower still under its horned roof, a
    second with none, a hall's bow roof lying on the ground, drums of columns and cracked walls between."""
    k = Town('lm_pl_southwind', 946, SOUTHW); st = k.st
    def tower(x, y, h, roof, turn):
        m = k.mark(); k.box((2.8, 2.4, 1.1), (0, 0, 0), paint=st.tones[0], taper=0.9); k.box((3.0, 2.6, 0.3), (0, 0, 0.95), paint=st.trim); [k.box((0.7, 1.9, h), (s * 0.95, 0, 1.2), paint=st.tones[1 + (s > 0)], taper=0.86) for s in (-1, 1)]; k.box((1.3, 0.8, h * 0.94), (0, 0.4, 1.2), paint=SOUTHV); [k.box((2.3, 1.95, 0.16), (0, 0, 1.2 + h * t), paint=SOUTHV) for t in (0.33, 0.66)]
        if roof: k.box((2.5, 2.2, 0.35), (0, 0, 1.2 + h), paint=st.trim); k.hip(2.8, 2.5, 1.55 + h, 0.9, SOUTHP, rows=3, tip=0.5, over=0.5, curve=0.4); k.hip(1.5, 1.4, 2.45 + h, 0.8, SOUTHP, rows=3, tip=0.3, over=0.35, curve=0.4); [k.tube([(a * 1.7, b * 1.5, 1.7 + h), (a * 2.3, b * 2.0, 1.85 + h), (a * 2.5, b * 2.2, 2.5 + h)], [0.18, 0.15, 0.04], SOUTHV, n=5) for a in (-1, 1) for b in (-1, 1)]
        else: [k.box((0.7, 0.8, 0.5), (s * 0.85, 0.2 * s, 1.1 + h), rot=(8 * s, 10, 14), paint=st.tones[0]) for s in (-1, 1)]
        k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
    tower(3.3, 1.8, 3.6, True, -12); tower(-3.6, 3.0, 3.0, False, 16)
    m = k.mark(); k.pitched(1.5, 0.5, 1.5, -1.7, 1.7, SOUTHP, rows=5, sag=0.8, lift=0.6, bow=-0.3, over=0.4, ends=SOUTHV); [k.tube([(0, y * 0.8, 1.9), (0, y, 2.2), (0, y * 1.3, 3.0)], [0.16, 0.18, 0.05], SOUTHV, n=6) for y in (-1.7, 1.7)]; k.group(m, rot=(6, 9, 64)); k.group(m, loc=(-0.6, -0.9, 0))
    for x, y, h in ((-5.2, 0.4, 1.5), (0.6, 3.6, 2.2), (1.2, -3.0, 0.9), (5.6, -0.8, 1.7)): [k.lathe([(0.52 - 0.05 * i, 0), (0.46 - 0.05 * i, 0.32), (0.52 - 0.05 * i, 0.6)], (x + 0.05 * i, y, 0.6 * i), 9, st.tones[i % 3]) for i in range(max(1, round(h / 0.6)))]
    k.wall((-6.0, -1.6), (-3.4, -2.4), 0, 1.1, 2, 3, top=st.trim); k.wall((3.4, -2.4), (5.4, -3.2), 0, 0.8, 2, 3); [k.rock(r, (x, y, 0), paint=st.tones[1]) for x, y, r in ((-2.6, -3.4, 0.6), (2.6, -1.2, 0.5), (4.6, -1.6, 0.4), (-1.6, 3.8, 0.7), (0.4, 1.4, 0.4))]; k.tube([(-1.9, 4.4, 2.2), (-0.8, 4.4, 2.8), (0.5, 4.2, 2.4)], 0.3, st.trim, n=7); k.fluted(-1.9, 4.4, 1.9, 0.34, cap=False); return k

def ancient(k, x, y, s, turn, up=False):
    """One of the ironwood ancients: two stump legs, a barrel of bark, a beaked hollow-eyed face, long clawed arms, broken crowns."""
    m = k.mark()
    for q in (-1, 1): k.tube([(q * 0.95, 0, -0.1), (q * 0.85, -0.1, 0.9), (q * 0.45, 0, 1.9)], [0.62, 0.42, 0.5], IRONT, n=8); [k.tube([(q * 0.95, 0, 0.3), (q * 0.95 + math.cos(a) * 0.8, math.sin(a) * 0.8, 0)], [0.24, 0.05], IRONT, n=5) for a in (-2.6, -1.57, -0.5, 1.2)]
    k.lathe([(0.6, 1.5), (1.15, 2.2), (1.25, 2.9), (0.95, 3.6), (0.7, 3.9)], (0, 0.1, 0), 10, IRONT, wob=lambda i, a, z: (a * (1.12 if i % 2 else 0.92), z)); k.ball(0.8, (0, -0.55, 3.3), scale=(0.95, 0.9, 1.0), paint=IRONT, sub=2, jitter=0.12)
    k.fin([(0, -1.0, 3.35), (0, -1.65, 3.05), (0, -1.8, 2.6)], [0.42, 0.3, 0.05], [0.4, 0.3, 0.05], IRONT); [k.ball(0.15, (q * 0.34, -1.2, 3.5), paint=VOID, sub=1) for q in (-1, 1)]; k.box((0.6, 0.2, 0.2), (0, -1.22, 2.75), paint=VOID)
    for q in (-1, 1):
        hand = (q * 1.5, -0.5, 5.6) if up and q > 0 else (q * 2.7, -1.0, 2.2); el = (q * 2.0, 0, 4.2) if up and q > 0 else (q * 2.1, 0, 3.5)
        k.tube([(q * 0.9, 0.1, 3.4), el, hand], [0.5, 0.36, 0.42], IRONT, n=8); [k.tube([hand, (hand[0] + d * 0.5, hand[1] - 0.35, hand[2] + (0.75 if up and q > 0 else -0.6))], [0.2, 0.03], IRONT, n=5) for d in (-0.8, 0, 0.8)]; k.ball(0.62, (q * 1.0, 0.1, 3.75), paint=IRONT, sub=1, jitter=0.12)
    for a, r, h in ((-0.5, 0.26, 1.5), (0.45, 0.22, 1.9), (0.0, 0.3, 1.1), (-0.9, 0.16, 1.0)): k.tube([(a * 0.6, 0.2, 3.7), (a * 1.2, 0.3, 3.7 + h * 0.6), (a * 1.0, 0.1, 3.7 + h)], [r, r * 0.7, 0.03], IRONT, n=6)
    k.group(m, rot=(0, 0, turn), scale=s); k.group(m, loc=(x, y, 0))
def irontree():
    """Irontree Woods: three of the ironwood ancients rotted where they stood, clawing the air over a bright green pool."""
    k = Town('lm_pl_irontree', 947, OLDSTONE)
    k.mesh([(math.cos(i / 26 * math.tau) * (5.6 + 0.7 * math.sin(i * 1.7)), 0.4 + math.sin(i / 26 * math.tau) * (3.9 + 0.5 * math.sin(i * 2.3)), 0.24) for i in range(26)], [list(range(26))], IRONSLIME)
    for i in range(20): a = i / 20 * math.tau; k.ball(0.75, (math.cos(a) * (6.1 + 0.6 * math.sin(i * 2.2)), 0.4 + math.sin(a) * (4.4 + 0.4 * math.sin(i * 3.1)), 0), scale=(1.4, 1.1, 0.4), paint=IRONSOIL, sub=1, jitter=0.12, rot=(0, 0, math.degrees(a)))
    for x, y, r in ((-0.2, -1.4, 0.8), (0.2, 2.0, 1.0)): k.ball(r, (x, y, 0), scale=(1.3, 1.0, 0.55), paint=IRONSOIL, sub=2, jitter=0.12)
    ancient(k, -4.3, 0.4, 0.95, 20); ancient(k, 0, 3.4, 0.95, 0); ancient(k, 4.4, 0.4, 1.0, -22, True); [k.tube([(x, y, 0), (x + 0.2, y, 1.0), (x - 0.1, y, 1.9)], [0.3, 0.22, 0.03], IRONT, n=6) for x, y in ((-5.4, -2.2), (5.6, -2.6), (-1.8, 4.6))]; return k

def kodorock():
    """Kodo Rock: one great blue-black standing stone in the grass, taller than a house, its head cut with the tauren's signs."""
    k = Town('lm_pl_kodorock', 948, GREY); n = 9; L = [(1.75, 1.15, 0), (1.8, 1.15, 0.8), (1.6, 1.05, 1.9), (1.62, 1.0, 3.4), (1.5, 0.95, 5.0), (1.32, 0.85, 5.9), (0.95, 0.6, 6.35)]
    v = [(math.cos(i / n * math.tau + 0.3) * a * (1 + 0.06 * math.sin(i * 2.7 + j)), math.sin(i / n * math.tau + 0.3) * b, z + (0.14 * math.sin(i * 1.9) if j > 4 else 0)) for j, (a, b, z) in enumerate(L) for i in range(n)]; M = len(L); k.mesh(v, [[j * n + i, j * n + (i + 1) % n, j * n + n + (i + 1) % n, j * n + n + i] for j in range(M - 1) for i in range(n)] + [list(range((M - 1) * n, M * n))], KODOR)
    Yf = lambda z: -1.02 + 0.012 * z; k.tube([(-1.0 + dx, Yf(z), z) for dx, z in ((0, 5.5), (0.35, 5.75), (0.6, 5.4), (0.4, 5.0), (0.15, 4.7), (0.4, 4.4), (0.65, 4.6))], 0.07, KODOG, n=5); k.tube([(0.55 + dx, Yf(z), z) for dx, z in ((0, 5.6), (0.4, 5.2), (0, 4.8), (-0.4, 5.2), (0, 5.6))], 0.07, KODOG, n=5); k.tube([(0.55, Yf(4.8), 4.8), (0.75, Yf(4.4), 4.35)], 0.07, KODOG, n=5)
    k.ball(0.3, (-0.1, -1.0, 2.8), scale=(1, 0.5, 0.7), paint=KODOG, sub=1)
    for x, y, r in ((-2.4, -0.5, 0.6), (2.3, -0.9, 0.5), (1.7, 1.4, 0.7), (-1.6, 1.5, 0.5), (-3.0, 0.7, 0.35)): k.rock(r, (x, y, 0), paint=KODOR)
    return k

def lariss():
    """Lariss Pavilion: a round of marble columns on a high panelled drum, an open ring of lintel over their heads, a broad kerbed ramp of
    slabs up to it, ivy down its back."""
    k = Town('lm_pl_lariss', 949, LARIS); st = k.st; Y = 1.2; R = 3.6
    k.drum(R, R * 0.97, 0, 1.7, 1, n=24, at=(0, Y)); k.ring(R * 1.06, 0, 0.3, (0, Y), n=32, paint=st.foot); k.ring(R * 1.05, 1.55, 0.28, (0, Y), n=32); [k.box((0.2, 0.24, 1.3), (a, b, 0.3), rot=(0, 0, t), paint=st.trim) for a, b, t in ringof(k, 24, R * 1.0, (0, Y))]
    for a, b, t in ringof(k, 10, R * 0.82, (0, Y), 0.31): m = k.mark(); k.fluted(0, 0, 2.2, 0.27); k.group(m, loc=(a, b, 1.8))
    N = 30
    for i in range(N): a = (i + 0.5) / N * math.tau; q = i / N * 360 + 6; k.box((0.85, 0.82, 0.42), (math.cos(a) * R * 0.82, Y + math.sin(a) * R * 0.82, 4.5), rot=(0, 0, q), paint=st.tones[i % 3])
    annulus(k, R * 0.82 - 0.52, R * 0.82 + 0.55, 4.9, 5.12, (0, Y), st.trim)
    for i in range(6):
        y = Y - R * 0.86 - i * 0.62; z = 1.75 * (1 - i / 6); w = 2.5 + 0.34 * i
        for j in range(4): k.box((w / 4 * 0.97, 0.66, 0.16), (-w / 2 + (j + 0.5) * w / 4, y, z - 0.14), rot=(16, 0, 0), paint=st.tones[(i + j) % 3])
    k.mesh([(-1.2, Y - 3.0, 0), (1.2, Y - 3.0, 0), (2.2, Y - 6.8, 0), (-2.2, Y - 6.8, 0), (-1.2, Y - 3.0, 1.6), (1.2, Y - 3.0, 1.6)], [[0, 3, 2, 1], [4, 5, 2, 3], [0, 1, 5, 4], [1, 2, 5], [0, 4, 3]], st.foot); [k.tube([(s * 1.4, Y - 3.0, 1.75), (s * 2.35, Y - 6.8, 0.12)], 0.2, st.trim, n=6) for s in (-1, 1)]
    for a in (0.6, 1.4, 2.2, 2.9): k.ball(0.7, (math.cos(a) * R * 0.95, Y + math.sin(a) * R * 0.95, 1.9), scale=(1.2, 1.2, 0.6), paint=LARISM, sub=2, jitter=0.18); k.tube([(math.cos(a) * R * 0.9, Y + math.sin(a) * R * 0.9, 4.9), (math.cos(a) * R * 0.98, Y + math.sin(a) * R * 0.98, 3.4), (math.cos(a) * R, Y + math.sin(a) * R, 1.8)], [0.18, 0.13, 0.08], LARISM, n=5)
    k.bush(-3.8, -2.4, 0.6); k.bush(3.9, -2.2, 0.55); k.lantern(-2.7, -4.6); return k

def scarabdais():
    """The Scarab Dais: the bronze gong with the scarab on it, as big as a cart, hung in a broken ring of carved horned stone on a stepped
    violet platform with two great wings of masonry curling down from it."""
    k = Town('lm_pl_scarabdais', 950, DAISV); st = k.st; Y = 1.4
    k.box((4.4, 3.4, 1.8), (0, Y + 0.4, 0), paint=st.tones[0], taper=0.9); k.box((4.3, 3.3, 0.25), (0, Y + 0.4, 1.75), paint=st.trim); n = 8; [k.box((1.7, 0.4, 1.8 * (n - i) / n), (0, Y - 1.3 - i * 0.36, 0), paint=st.tones[i % 3]) for i in range(n)]; [k.tube([(s * 0.95, Y - 1.2, 1.95), (s * 0.95, Y - 4.2, 0.25)], 0.14, st.trim, n=5) for s in (-1, 1)]
    for s in (-1, 1): k.fin(spline([(s * 1.9, Y - 0.6, 2.0), (s * 2.5, Y - 1.3, 1.5), (s * 3.3, Y - 2.2, 0.7), (s * 4.6, Y - 3.0, 0.15)], 3), [1.8, 1.8, 1.75, 1.7, 1.65, 1.6, 1.5, 1.4, 1.2, 1.0], [1.0, 0.95, 0.9, 0.85, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3], st.tones[2], side=(0.3 * s, 1, 0)); k.box((1.6, 2.4, 0.7), (s * 3.3, Y + 0.4, 0), paint=st.tones[1], taper=0.85)
    C = 4.6; R = 1.95; F = Y + 0.4
    for s in (-1, 1):
        pts = [(s * math.sin(math.radians(a)) * R, F, C - math.cos(math.radians(a)) * R) for a in range(8, 150, 14)]; m = len(pts); k.fin(pts, [0.55 + 0.05 * i for i in range(m - 1)] + [0.7], [0.75] * m, DAISI); k.fin([pts[-1], (s * 1.35, F, C + 2.5), (s * 1.75, F, C + 3.3)], [0.8, 0.6, 0.04], [0.7, 0.5, 0.04], DAISI); k.tube(pts, 0.17, st.foot, n=5)
        for a, L in ((58, 1.0), (100, 1.3), (135, 0.9)): c, q = math.sin(math.radians(a)), -math.cos(math.radians(a)); k.spike((s * c * R * 1.1, F, C + q * R * 1.1), (s * c, 0, q + 0.4), L, 0.3, DAISI)
    k.box((1.5, 1.1, 1.1), (0, F, 1.9), paint=st.tones[2], taper=0.75)
    m = k.mark(); k.cyl(1.42, 1.42, 0.22, (0, 0, 0), n=26, paint=GONG); k.cyl(1.2, 1.12, 0.1, (0, 0, 0.2), n=26, paint=GONG); k.group(m, rot=(90, 0, 0)); k.group(m, loc=(0, F + 0.1, C))
    f = F - 0.26; k.ball(0.42, (0, f, C - 0.1), scale=(1, 0.24, 1.35), paint=GONGD, sub=2); k.ball(0.26, (0, f, C + 0.52), scale=(1.1, 0.3, 0.8), paint=GONGD, sub=1); [k.tube([(s * 0.3, f, C + z), (s * 0.75, f, C + z + d), (s * 0.85, f, C + z + d * 2.2)], [0.08, 0.07, 0.02], GONGD, n=4) for s in (-1, 1) for z, d in ((0.3, 0.2), (0.0, -0.06), (-0.3, -0.24))]; [k.tube([(s * 0.16, f, C + 0.65), (s * 0.4, f, C + 0.95), (s * 0.18, f, C + 1.08)], [0.08, 0.07, 0.02], GONGD, n=4) for s in (-1, 1)]
    k.ball(0.17, (0, Y - 1.4, 2.35), paint=GLOW, sub=2); return k

def timbermaw():
    """Timbermaw Hold's door: a hill with the look of a bear's head, tusks of pale stone at its lip, the tunnel black under them between
    carved faces of wood, crooked posts, and green lamps on poles."""
    k = Town('lm_pl_timbermaw', 951, OLDSTONE)
    for x, y, r, h in ((0, 4.6, 3.8, 7.2), (-2.9, 3.6, 2.6, 4.2), (2.9, 3.6, 2.6, 4.4), (-5.0, 2.6, 2.0, 2.4), (5.0, 2.8, 2.0, 2.6)): k.lathe([(r, 0), (r * 0.94, h * 0.3), (r * 0.66, h * 0.66), (r * 0.26, h * 0.94), (0.05, h)], (x, y, 0), 13, MAWHILL, wob=lambda i, a, z: (a * (1 + 0.08 * math.sin(i * 2.6 + z)), z))
    k.ball(1.9, (0, 1.9, 2.9), scale=(1.15, 1.0, 0.7), paint=MAWHILL, sub=2, jitter=0.1); k.prism([(-1.15, 0), (1.15, 0), (1.05, 1.9), (0.5, 2.5), (-0.5, 2.5), (-1.05, 1.9)], -0.1, 2.0, VOID); [k.ball(0.22, (s * 0.85, 0.35, 3.3), scale=(1.3, 0.8, 0.8), paint=VOID, sub=1) for s in (-1, 1)]
    for s in (-1, 1):
        k.tube([(s * 1.6, 0.3, 3.2), (s * 1.5, -0.15, 2.4), (s * 1.42, -0.2, 1.4)], [0.36, 0.28, 0.03], TUSKG, n=7); k.tube([(s * 0.75, 0.1, 2.75), (s * 0.7, -0.15, 2.2), (s * 0.66, -0.1, 1.7)], [0.2, 0.15, 0.02], TUSKG, n=6)
        k.tube([(s * 1.35, -0.3, 0), (s * 1.2, -0.3, 1.5), (s * 1.6, -0.35, 2.9)], [0.3, 0.26, 0.14], MAWWOOD, n=7)
        for x, y, h, t in ((2.5, -0.7, 1.7, -8), (3.6, 0.0, 1.4, -16)): m = k.mark(); k.cyl(0.5, 0.42, h, (0, 0, 0), n=9, paint=MAWWOOD); [k.box((0.26, 0.2, 0.17), (q * 0.2, -0.43, h * 0.7), rot=(0, q * 14, 0), paint=VOID) for q in (-1, 1)]; k.box((0.5, 0.2, 0.2), (0, -0.42, h * 0.32), paint=VOID); k.box((0.2, 0.26, 0.4), (0, -0.46, h * 0.46), paint=MAWWOOD); k.cyl(0.55, 0.5, 0.2, (0, 0, h), n=9, paint=LOGEND); k.group(m, rot=(0, 0, s * -t)); k.group(m, loc=(s * x, y, 0))
        k.tube([(s * 1.9, -2.1, 0), (s * 1.8, -2.1, 1.5), (s * 1.95, -2.15, 2.0)], [0.14, 0.11, 0.05], MAWWOOD, n=6); k.ball(0.3, (s * 1.95, -2.15, 2.2), paint=Paint('#6ae890', dark=1.0, glow=('#38b860', 0.3)), sub=2); [k.tube([(s * (4.3 + 0.5 * i), -0.6 - 0.3 * i, 0), (s * (4.5 + 0.55 * i), -0.7 - 0.3 * i, 2.2 - 0.4 * i)], [0.2, 0.08], MAWWOOD, n=6) for i in range(3)]
    [k.podshroom(x, y, 0.4, P('#b84828', '#d86a3c', 0.8, 0.2), TENTW) for x, y in ((3.0, -1.9), (-3.2, -2.0), (3.5, -2.3))]; return k

def ventureco():
    """The Venture Company's operations centre: a rig on braced timber legs, a plank house on its deck with a cog in the gable, an iron
    boiler and bent pipes down its side, a smoking stack, a chute off the front."""
    k = Town('lm_pl_ventureco', 952, GREY); Y = 1.0
    for a in (-1, 1):
        for b in (-1, 1): k.tube([(a * 3.0, Y + b * 2.4, 0), (a * 2.0, Y + b * 1.6, 3.4)], [0.28, 0.22], VENTW, n=6)
        k.tube([(a * 2.9, Y - 2.3, 0.3), (-a * 2.0, Y - 1.7, 3.2)], 0.13, VENTW, n=5)
    k.box((5.6, 4.4, 0.24), (0, Y, 1.4), paint=VENTW); k.box((5.0, 4.2, 0.28), (0, Y, 3.35), paint=VENTW); [k.box((0.6, 0.6, 0.6), (x, Y - 1.4, 1.64), rot=(0, 0, x * 20), paint=OLDWOOD) for x in (-1.6, -0.8, 1.5)]
    k.box((3.4, 2.8, 1.9), (-0.7, Y + 0.2, 3.6), paint=VENTW); [k.box((0.13, 0.1, 1.9), (-2.3 + i * 0.64, Y - 1.24, 3.6), paint=TIMBER_D) for i in range(6)]; k.box((2.2, 2.4, 2.3), (0.2, Y + 0.3, 5.4), paint=VENTW)
    m = k.mark(); k.pitched(1.6, 5.4, 0.9, -1.6, 1.7, VENTR, rows=3, over=0.3, ends=VENTW); k.group(m, loc=(-1.1, Y + 0.2, 0)); m = k.mark(); k.pitched(1.15, 7.6, 1.1, -1.4, 1.5, VENTR, rows=4, over=0.35, ends=VENTW); k.group(m, loc=(0.2, Y + 0.3, 0))
    m = k.mark(); k.cyl(0.62, 0.62, 0.2, (0, 0, 0), n=10, paint=VENTI); [k.box((0.24, 0.3, 0.2), (a, b, 0), rot=(0, 0, t), paint=VENTI) for a, b, t in ringof(k, 8, 0.7)]; k.cyl(0.2, 0.2, 0.3, (0, 0, 0), n=6, paint=GOLD); k.group(m, rot=(90, 0, 0)); k.group(m, loc=(0.2, Y - 0.88, 6.6))
    [k.box((0.55, 0.12, 0.6), (x, Y - 1.24, 4.2), paint=EMBERW) for x in (-1.7, 0.2)]; k.lathe([(0.75, 0), (0.85, 0.5), (0.85, 2.2), (0.6, 2.8), (0.3, 3.0)], (2.2, Y + 0.4, 3.6), 12, VENTI); [k.ring(0.9, z, 0.15, (2.2, Y + 0.4), n=12, paint=GOBST) for z in (4.1, 5.0, 5.8)]
    k.tube(spline([(2.5, Y + 0.2, 6.3), (3.2, Y + 0.1, 6.5), (3.7, Y, 5.6), (3.7, Y, 3.0), (3.9, Y, 0.9)], 3), 0.27, VENTI, n=8); k.lathe([(0.6, 0), (0.6, 1.3), (0.3, 1.6)], (3.9, Y, 0), 10, VENTI); k.tube([(-2.0, Y + 0.6, 5.6), (-2.0, Y + 0.6, 6.7), (-1.6, Y + 0.6, 6.9)], 0.16, VENTI, n=6)
    k.lathe([(0.42, 0), (0.36, 1.3), (0.62, 1.7), (0.6, 2.0)], (0.6, Y + 0.8, 8.0), 10, VENTI); [k.ball(r, (0.6 + d, Y + 0.8, 10.0 + z), paint=SMOKE, sub=2, jitter=0.14) for r, d, z in ((0.45, 0.1, 0.3), (0.65, 0.6, 1.0), (0.8, 1.5, 1.7))]
    k.box((1.3, 3.6, 0.14), (-2.4, Y - 3.0, 1.6), rot=(28, 0, 14), paint=VENTW); [k.box((0.12, 3.6, 0.4), (-2.4 + s * 0.62, Y - 3.0 - s * 0.14, 1.65), rot=(28, 0, 14), paint=VENTI) for s in (-1, 1)]; [k.box((0.7, 0.08, 0.1), (1.6, Y - 2.35, 0.4 + 0.4 * i), paint=TIMBER) for i in range(8)]
    k.logs(4.4, -2.0, 3, 2.4, 0.25, 70); k.stump(-4.6, -1.4, 0.6, 0.6); k.stump(-4.0, 3.0, 0.7, 0.7); return k

def roofires(k, z):
    for a, s in ((-0.5, 0.9), (0.45, 1.3)): m = k.mark(); k.fire(a, -0.3, s, False); k.group(m, loc=(0, 0, z + 0.55))

def stratgate():
    """Stratholme: burning still: the city's gate broken open in its wall, and over it the tall crooked houses leaning in, their timbers
    black, fire in every window and through the roofs; the plague fountain dry before it."""
    k = Town('lm_pl_stratholme', 953, STRATST); st = k.st
    def house(x, y, w, d, h, turn, lean, z0=0.0, blaze=True):
        m = k.mark(); k.box((w * 0.9, d * 0.9, h * 0.36), (0, 0, 0), paint=st.tones[1]); z = h * 0.36
        for j in range(2): q = 1.0 + 0.14 * j; H = h * 0.32; k.box((w * q, d * q, H), (0, -0.1 * j, z), paint=STRATW); [k.box((0.18, 0.14, H), (-w * q / 2 + i * w * q / 4, -d * q / 2 - 0.13 * j - 0.02, z), paint=TIMBER_D) for i in range(5)]; k.box((w * q + 0.2, d * q + 0.2, 0.18), (0, -0.1 * j, z - 0.05), paint=TIMBER_D); [k.box((w * 0.2, 0.12, H * 0.5), (s * w * 0.26, -d * q / 2 - 0.13 * j - 0.04, z + H * 0.25), paint=EMBERW) for s in (-1, 1)]; z += H
        q = k.mark(); k.pitched(d * 0.6, z, w * 0.42, -w * 0.62, w * 0.62, GREY_R, rows=4, over=0.3, sag=0.3, ends=STRATW); k.group(q, rot=(0, 0, 90)); roofires(k, z) if blaze else None; k.group(m, rot=(0, lean, turn)); k.group(m, loc=(x, y, z0))
    house(-3.9, 2.8, 2.6, 2.6, 5.4, 14, 5); house(3.9, 2.8, 2.7, 2.6, 5.8, -14, -5); house(0.1, 4.6, 3.0, 2.4, 6.0, 0, 0)
    for s in (-1, 1): k.wall((s * 1.5, 0.9), (s * 6.0, 0.3), 0, 2.4 if s < 0 else 2.9, 4, 6, thick=0.9, top=st.trim); k.box((1.1, 1.3, 3.5), (s * 1.75, 0.8, 0), paint=st.tones[2], taper=0.92); k.box((1.3, 1.5, 0.3), (s * 1.75, 0.8, 3.4 if s < 0 else 3.45), paint=st.trim); [k.box((0.5, 0.95, 0.5), (s * (2.8 + i * 1.1), 0.75 - 0.14 * i, 2.35 if s < 0 else 2.85), paint=st.tones[i % 3]) for i in range(3)]
    k.tube([(-1.5, 0.7, 3.4), (-0.9, 0.7, 4.1), (-0.2, 0.7, 4.3)], 0.36, st.trim, n=6); k.tube([(-1.1, -0.4, 0.2), (0.9, 0.2, 2.6)], 0.18, STRATW, n=5); k.tube([(1.7, -0.2, 0.15), (3.1, -1.3, 0.3)], 0.17, STRATW, n=5)
    k.lathe([(1.5, 0), (1.55, 0.4), (1.3, 0.45), (1.25, 0.2)], (0, -2.7, 0), 14, st.tones[2]); k.lathe([(0.35, 0.1), (0.25, 0.9), (0.8, 1.1), (0.72, 1.2), (0.18, 1.15), (0.14, 1.8), (0.02, 2.1)], (0, -2.7, 0), 10, st.trim)
    k.fire(-3.4, -1.0, 0.8); k.fire(4.6, -0.9, 0.7); [k.rock(r, (x, y, 0), paint=st.tones[1]) for x, y, r in ((-2.2, -1.2, 0.5), (2.7, -2.2, 0.4), (-4.7, -1.8, 0.45), (5.2, -2.0, 0.5))]; return k

def ravencrest():
    """The Ravencrest Monument: a night elf lord as tall as a tower once, his two marble legs still up on their round plinth, broken off at
    the thigh; the horned helm half sunk in the ground beside them, a hand and the blade of his glaive beyond."""
    k = Town('lm_pl_ravencrest', 954, ARKK); st = k.st; X, Y = -1.7, 2.0
    k.drum(2.7, 2.5, 0, 0.9, 1, n=16, at=(X, Y)); k.ring(2.8, 0.75, 0.25, (X, Y))
    for s, h, l in ((-1, 6.6, -0.5), (1, 7.3, 0.35)):
        x = X + s * 0.95; k.box((1.15, 2.1, 0.75), (x, Y - 0.4, 0.9), paint=RAVMB, taper=0.85, bevel=0.12); k.lathe([(0.62, 0), (0.56, 0.5), (0.86, 1.7), (0.62, 2.7), (0.72, 3.1)], (x, Y, 1.4), 10, RAVMB); k.tube([(x, Y, 4.3), (x + l * 0.5, Y - 0.2, 5.4), (x + l, Y - 0.1, h)], [0.7, 0.95, 1.0], RAVMB, n=9); k.fin([(x + l * 0.8, Y, h - 0.2), (x + l * 1.3, Y, h + 0.7)], [1.5, 0.1], [1.4, 0.1], RAVMB, sharp=True)
        k.fin([(x, Y - 0.72, 4.2), (x, Y - 0.86, 4.7), (x, Y - 0.6, 5.2)], [0.7, 0.8, 0.1], [0.3, 0.35, 0.1], st.trim, sharp=True); [k.ring(0.8 - 0.07 * i, 1.9 + 0.8 * i, 0.16, (x, Y), n=10) for i in range(2)]; k.tube([(x + 0.3, Y - 0.7, 1.5), (x - 0.2, Y - 0.85, 3.0), (x + 0.3, Y - 0.8, 4.6)], [0.14, 0.12, 0.05], ARKMOSS, n=5)
    m = k.mark(); k.ball(1.35, (0, 0, 0.9), scale=(0.95, 1.1, 1.05), paint=RAVMB, sub=2); k.fin([(0, -1.2, 1.9), (0, -1.5, 1.0), (0, -1.35, 0.3)], [0.5, 0.42, 0.2], [0.4, 0.4, 0.2], st.trim); [k.box((0.6, 0.3, 0.2), (s * 0.55, -1.28, 1.05), rot=(0, s * 12, 0), paint=VOID) for s in (-1, 1)]; k.fin([(0, -1.0, 1.8), (0, 0.1, 2.7), (0, 1.3, 2.5)], [0.3, 0.5, 0.1], [0.5, 0.7, 0.1], ARKMOSS)
    [k.fin([(s * 1.1, 0, 1.4), (s * 1.9, 0.3, 2.3), (s * 2.0, 0.6, 3.5)], [0.8, 0.6, 0.04], [0.35, 0.28, 0.04], RAVMB, sharp=True) for s in (-1, 1)]; k.group(m, rot=(16, -20, -24)); k.group(m, loc=(3.3, -0.6, -0.15))
    k.fin([(1.6, 4.4, 0), (2.6, 4.5, 2.6), (2.4, 4.5, 5.2), (3.6, 4.5, 6.9)], [1.5, 1.3, 1.0, 0.05], [0.3] * 3 + [0.05], RAVMB, sharp=True); k.box((1.3, 1.6, 0.5), (-3.9, -2.2, 0), rot=(4, -6, 30), paint=RAVMB, bevel=0.15); [k.tube([(-3.9 + dx, -2.9, 0.3), (-4.1 + dx * 1.1, -3.6, 0.45), (-4.1 + dx * 1.1, -4.0, 0.12)], [0.22, 0.2, 0.12], RAVMB, n=6) for dx in (-0.45, 0, 0.45)]
    [k.rock(r, (x, y, 0), paint=st.tones[1]) for x, y, r in ((0.6, -2.6, 0.6), (-1.0, -1.8, 0.4), (5.2, 1.6, 0.6), (4.8, -3.0, 0.45))]; k.bush(-4.6, 0.8, 0.5); return k

ALL = { 'arkkoran': arkkoran, 'hakkar': hakkar, 'blackfathom': blackfathom, 'internment': internment, 'farstrider': farstrider, 'dragonmaw': dragonmaw, 'southwind': southwind, 'irontree': irontree, 'kodorock': kodorock, 'lariss': lariss, 'scarabdais': scarabdais, 'timbermaw': timbermaw, 'ventureco': ventureco, 'stratholme': stratgate, 'ravencrest': ravencrest }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
