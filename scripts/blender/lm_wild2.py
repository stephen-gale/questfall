# The rest of batch 5 (Steve 2026-12-24; the first half and the kit are lm_wild.py): Ariden's camp, Bal'lal, the gates of Ironforge,
# Nesingwary's camp, Jasperlode Mine, the Fungal Vale and Noxious Glade, Stagalbog, Beezil's Wreck, the Bloodsails' beach, Isildien,
# the yetis' caves, Maraudon, Thunder Bluff, Orgrimmar's gate and the Marris Stead, each from a WoW picture of the place.
#
#   python scripts/blender/lm_wild2.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_wild, lm_dwarven
from lm_wild import *
from lm_wild import dockpost, boat

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
TENT = P('#9c9c90', '#b4b4a6', 0.75, 0.25, var='#888a80'); TENTG = P('#6c747c', '#868e96', 0.75, 0.25, var='#5e666e'); CREAM = P('#c4b088', '#d8c6a0', 0.8, 0.25, var='#b09c74'); SWAMPT = P('#6a6a3a', '#828250', 0.7, 0.35, var='#58582e')
BLUEST = Stone('#6e7a82', '#5e6a72', '#7c8890', '#8c98a0', '#4c565e', '#363e44'); SANDW = Stone('#a48a5c', '#94794c', '#b49a6a', '#c0a878', '#7c643e', '#5a462a'); COAL = Paint('#46506a', top='#66728c', dark=0.55, blotch=0.4, var='#3a4258')
ALP = Paint('#7a8088', top='#b4bcc4', dark=0.55, blotch=0.35, var='#686e78'); DOORM = P('#4a4038', '#625648', 0.65, 0.3, var='#3c342e'); FUNGUS = Paint('#8a4a20', top='#b06a34', dark=0.6, blotch=0.35, var='#764018', smooth=True); FSTEM = P('#6a4a34', '#86634a', 0.65, 0.35); BLEACH = Paint('#8c8a84', top='#b0aea6', dark=0.6, blotch=0.2, smooth=True)
OLIVE = P('#5e5a3a', '#7a754e', 0.65, 0.3, var='#504c30'); OLIVE_D = P('#3c3a28', '#504e36', 0.7, 0.25); WARPAINT = P('#8a2018', '#a03024', 0.8, 0.2); JADE = Stone('#6a8a7c', '#5c7a6e', '#789a8a', '#8aac9a', '#4a6458', '#34463e')
CAVEROCK = Paint('#5c5650', top='#8a8276', dark=0.55, blotch=0.35, var='#4c4742'); BLUEROCK = Paint('#46587a', top='#7a8cac', dark=0.5, blotch=0.35, var='#3a4a6a'); GIANT = Stone('#6c7270', '#5e6462', '#7c8280', '#8c9290', '#4c5250', '#343836'); GIANTR = Paint('#6a706e', top='#8c9290', dark=0.55, blotch=0.35, var='#5c6260'); EYE = Paint('#e03a20', dark=1.0, glow=('#d02818', 0.3))
MESA = Paint('#9a6a44', top='#6e8040', dark=0.6, blotch=0.3, var='#8a5a38'); MESAR = P('#8a5c3a', '#a47048', 0.65, 0.35, var='#784e30'); GRASS = Paint('#5c7a36', top='#76944a', dark=0.8, blotch=0.35); TPALE = P('#c0a67c', '#d8c098', 0.8, 0.2, var='#ae946c'); TBLUE = P('#3a6a84', '#4c809a', 0.8, 0.15); TRED = P('#94402a', '#ac5238', 0.8, 0.15); RUST = P('#7a3e28', '#945038', 0.65, 0.35, var='#66321e')

def pavilion(k, x, y, w=2.6, d=2.8, h=2.5, c=TENT, turn=0, guys=True, flare=0.35, open_=0.55):
    """A ridge tent: two sheets sagging from the ridge and flaring at the foot, open in front, on guy ropes."""
    m = k.mark(); N = 5; v = []
    for s in (-1, 1):
        for o in (0, 0.08):
            for j in range(5):
                for i in range(N + 1): u = i / N; X = u * w / 2 + flare * u ** 3; v.append((s * (X + o * 0.4), -d / 2 + d * j / 4, h * (1 - u) ** 1.0 - 0.18 * h * math.sin(u * math.pi) * 0.7 + o + 0.09 * math.sin(j * math.pi * 1.0 + 1.57) * (1 - u)))
    q = 5 * (N + 1); f = []
    for b in range(2):
        for o in range(2): z = (b * 2 + o) * q; g = [[z + j * (N + 1) + i, z + j * (N + 1) + i + 1, z + j * (N + 1) + N + 2 + i, z + j * (N + 1) + N + 1 + i] for j in range(4) for i in range(N)]; f += [r if (o == 1) == (b == 1) else r[::-1] for r in g]
        z = b * 2 * q
        for j in (0, 4): f += [[z + j * (N + 1) + i, z + j * (N + 1) + i + 1, z + q + j * (N + 1) + i + 1, z + q + j * (N + 1) + i][::(1 if (j == 0) == (b == 0) else -1)] for i in range(N)]
    k.mesh(v, f, c); k.tube([(0, -d / 2 - 0.35, h + 0.02), (0, d / 2 + 0.2, h + 0.02)], 0.07, POST, n=6); k.prism([(-w * 0.46, 0), (0, h * 0.86), (w * 0.46, 0)], d / 2 - 0.2, d / 2 - 0.1, c); k.prism([(-w * 0.42, 0.02), (0, h * 0.8), (w * 0.42, 0.02)], d / 2 - 0.3, d / 2 - 0.21, VOID)
    for s in (-1, 1): k.prism([(s * w * 0.49, 0), (s * w * open_ * 0.42, 0), (s * 0.06, h * 0.82)] if s < 0 else [(s * w * open_ * 0.42, 0), (s * w * 0.49, 0), (s * 0.06, h * 0.82)], -d / 2 + 0.03, -d / 2 + 0.1, c)
    for s in (-1, 1) if guys else (): [(k.tube([(0, y0, h), (s * (w / 2 + 1.0), y0 * 1.15, 0.05)], 0.03, ROPE, n=4), k.cyl(0.05, 0.04, 0.3, (s * (w / 2 + 1.0), y0 * 1.15, 0), n=5, paint=POST)) for y0 in (-d / 2, d / 2)]
    k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
def awning(k, x, y, w, d, h, c, turn=0, peak=0.55):
    """A cream canopy: four posts, a shallow peaked cloth with a scalloped hem."""
    m = k.mark(); [k.cyl(0.08, 0.07, h, (sx * w * 0.46, sy * d * 0.46, 0), n=6, paint=POST) for sx in (-1, 1) for sy in (-1, 1)]; n = 16; ring = [(math.cos(a) * w * 0.5 * min(1.0, 1 / max(abs(math.cos(a)), abs(math.sin(a)))) , math.sin(a) * d * 0.5 * min(1.0 if False else 9, 1 / max(abs(math.cos(a)), abs(math.sin(a))))) for a in (i / n * math.tau for i in range(n))]
    ring = [(math.cos(a) / max(abs(math.cos(a)), abs(math.sin(a))) * w / 2, math.sin(a) / max(abs(math.cos(a)), abs(math.sin(a))) * d / 2) for a in (i / n * math.tau for i in range(n))]
    v = [(X * 1.02, Y * 1.02, h - 0.28 + 0.08 * (i % 2)) for i, (X, Y) in enumerate(ring)] + [(X, Y, h) for X, Y in ring] + [(X * 0.5, Y * 0.5, h + peak * 0.42) for X, Y in ring] + [(X * 0.06, Y * 0.06, h + peak) for X, Y in ring]; L = 4
    k.mesh(v, [list(range(n))[::-1], list(range(3 * n, 4 * n))] + [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(L - 1) for i in range(n)], c); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))

def ariden():
    k = Wild('lm_wayside_camp', 135); pavilion(k, -2.9, 2.2, 3.4, 3.2, 3.2, TENT, 16, flare=0.6); k.box((2.0, 1.4, 0.2), (-2.8, 2.6, 0.05), rot=(0, 0, 16), paint=PLANK); k.fire(-0.9, -1.8, 0.95)
    m = k.mark(); k.box((3.8, 2.0, 0.24), (0, 0, 1.15), paint=OLDWOOD)
    for s in (-1, 1): k.box((3.9, 0.14, 0.62), (0, s * 1.0, 1.3), paint=OLDWOOD); k.box((4.1, 0.2, 0.16), (0, s * 1.02, 1.86), paint=TIMBER_D); [k.box((0.16, 0.24, 0.8), (x, s * 1.04, 1.15), paint=TIMBER_D) for x in (-1.8, 0, 1.8)]
    k.box((0.14, 2.0, 0.62), (-1.9, 0, 1.3), paint=OLDWOOD)
    for x in (-1.25, 1.25):
        k.cyl(0.11, 0.11, 2.9, (x, -1.45, 0.85), rot=(-90, 0, 0), n=6, paint=TIMBER_D)
        for s in (-1, 1): Y = s * 1.3; k.cyl(0.86, 0.86, 0.2, (x, Y + 0.1, 0.86), rot=(90, 0, 0), n=16, paint=STEEL); k.cyl(0.72, 0.72, 0.24, (x, Y + 0.12, 0.86), rot=(90, 0, 0), n=16, paint=OLDWOOD); k.cyl(0.2, 0.2, 0.4, (x, Y + 0.2, 0.86), rot=(90, 0, 0), n=8, paint=IRON)
    [k.tube([(1.9, s * 0.5, 1.1), (4.0, s * 0.4, 0.55), (4.7, s * 0.36, 0.2)], 0.09, OLDWOOD, n=5) for s in (-1, 1)]; k.box((1.3, 1.2, 0.6), (-0.7, 0.1, 1.39), rot=(0, 0, 8), paint=HIDE_D); k.ball(0.55, (0.8, 0.1, 1.55), scale=(1.1, 0.9, 0.7), paint=HIDE_L, sub=2); k.group(m, rot=(0, 0, -24)); k.group(m, loc=(3.4, -0.4, 0))
    k.crate(-4.9, 0.1, 0.75, 20); k.barrel(0.1, 3.4); k.ball(0.5, (-0.4, 1.2, 0.3), scale=(1.3, 0.9, 0.7), paint=HIDE_L, sub=2); k.box((0.26, 0.26, 0.36), (-4.5, -0.6, 0.0), paint=PANE); k.box((0.32, 0.32, 0.08), (-4.5, -0.6, 0.36), paint=IRON); [k.rock(0.4, (x, y, 0), paint=ROCK) for x, y in ((5.6, 3.4), (-5.8, -2.6))]; return k

def ballal():
    """Bal'lal: a ring of carved blue-grey pillars capped like little houses, a skull-crowned arch, low walls of sand-coloured blocks, a fire."""
    k = Wild('lm_ballal_ring', 136, BLUEST); st = BLUEST
    def stele(x, y, h, turn, r=0.62):
        m = k.mark(); k.box((r * 2.3, r * 2.3, 0.4), (0, 0, 0), paint=st.foot); k.box((r * 2, r * 2, 0.28), (0, 0, 0.4), paint=st.trim); k.box((r * 1.75, r * 1.75, h - 1.6), (0, 0, 0.68), paint=st.tones[k.r.randrange(3)], taper=0.93)
        for a in range(4):
            q = k.mark(); k.box((r * 1.2, 0.12, h - 2.1), (0, -r * 0.87, 0.9), paint=st.foot)
            for i in range(3): z = 1.05 + (h - 2.3) * (i + 0.2) / 3; k.box((r * 0.85, 0.16, (h - 2.3) * 0.13), (0, -r * 0.88, z), paint=st.trim); k.box((r * 0.26, 0.16, (h - 2.3) * 0.2), (r * 0.3 * (1 if i % 2 else -1), -r * 0.88, z - 0.12), paint=st.trim)
            k.group(q, rot=(0, 0, 90 * a))
        k.box((r * 2.2, r * 2.2, 0.36), (0, 0, h - 0.95), paint=st.trim); [k.ball(0.13, (r * 1.1 * math.cos(a), r * 1.1 * math.sin(a), h - 0.77), paint=st.foot, sub=1) for a in (i * math.tau / 8 for i in range(8))]; k.box((r * 1.9, r * 1.9, 0.9), (0, 0, h - 0.6), paint=st.tones[1], taper=0.42); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
    def gatearch(x, y, turn, s=1.0):
        m = k.mark(); [k.box((0.8, 1.0, 2.6), (q * 1.25, 0, 0), paint=st.tones[0]) for q in (-1, 1)]; [k.box((1.0, 1.2, 0.4), (q * 1.25, 0, 0), paint=st.foot) for q in (-1, 1)]; [k.box((0.95, 1.14, 0.26), (q * 1.25, 0, 2.5), paint=st.trim) for q in (-1, 1)]
        for i in range(7): a = math.pi * (i + 0.5) / 7; q = k.mark(); k.box((0.62, 1.0, 0.72), (0, 0, 0.88), paint=st.tones[i % 3], taper=1.2); k.group(q, rot=(0, 90 - math.degrees(a), 0)); k.group(q, loc=(0, 0, 2.6))
        k.box((1.1, 1.1, 0.8), (0, 0, 4.1), paint=st.trim, taper=1.3); k.skull(0, -0.6, 4.1, 0.34); [k.tube([(q * 0.5, 0, 4.6), (q * 1.0, 0, 4.8), (q * 1.25, 0, 5.3)], [0.24, 0.18, 0.02], st.foot, n=6) for q in (-1, 1)]; k.group(m, rot=(0, 0, turn), scale=s); k.group(m, loc=(x, y, 0))
    def low(a0, a1, h=1.7):
        p = [(math.cos(math.radians(a)) * 5.4, math.sin(math.radians(a)) * 5.0) for a in (a0, a1)]; k.wall(p[0], p[1], 0, h, 4, 5, 0.6, paints=SANDW.tones, top=SANDW.trim)
    gatearch(0.4, 5.0, 0); gatearch(-4.5, 2.8, 58, 0.92)
    for a, h in ((205, 4.0), (128, 3.2), (52, 3.6), (18, 4.0), (-24, 4.6)): t = math.radians(a); stele(math.cos(t) * 5.4, math.sin(t) * 5.0, h, a + 90)
    low(200, 172, 1.5); low(122, 104, 1.3); low(76, 57); low(46, 23, 1.8); k.fire(0.2, -0.4, 1.1)
    for x, y, s, t in ((-2.6, -3.0, 0.9, 20), (2.2, -3.6, 1.1, -15), (-1.8, 2.2, 0.7, 40), (2.9, 1.6, 0.8, 10), (-4.6, -3.8, 0.7, 5)): k.box((s, s * 0.8, s * 0.55), (x, y, -0.08), rot=(8, -9, t), paint=st.tones[1])
    return k

def ironforge():
    """The gates of Ironforge: a mountain's flank, sheer and snowed, a door as tall as a keep set in it between buttresses, stairs up to it."""
    k = Wild('lm_ironforge_gate', 137, Stone('#80868e', '#707780', '#90969e', '#a4aab2', '#5c636c', '#434951')); st = k.st
    crag = lambda *a: lm_dwarven.Dwarf.crag(k, *a)
    for x, y, r, h, w in ((-7.8, 5.2, 4.0, 10.5, 0.5), (7.8, 5.4, 4.0, 11.5, 0.5), (0, 8.4, 5.2, 15.0, 0.55), (-10.2, 1.6, 2.4, 5.4, 0.6), (10.2, 1.8, 2.4, 6.0, 0.6), (-4.8, 8.6, 3.4, 13.0, 0.5), (5.0, 8.8, 3.4, 13.4, 0.5)): crag(x, y, r, h, ALP, w)
    k.box((8.2, 3.4, 9.8), (0, 4.6, 0), paint=st.joint)
    for s in (-1, 1): k.box((1.5, 2.2, 10.0), (s * 3.9, 2.8, 0), paint=st.tones[0], taper=0.9); k.box((1.9, 2.6, 1.0), (s * 3.9, 2.8, 0), paint=st.foot); k.box((1.75, 2.4, 0.5), (s * 3.75, 2.8, 5.4), paint=st.trim); k.box((1.9, 2.6, 0.8), (s * 3.6, 2.8, 9.6), paint=st.trim); [k.box((0.9, 0.2, 1.3), (s * 3.86, 1.72 + 0.05 * i, 1.6 + 1.9 * i + (0.5 if i > 1 else 0)), paint=st.foot) for i in range(4)]
    k.box((7.2, 2.2, 1.5), (0, 2.8, 9.3), paint=st.tones[2]); k.box((7.8, 2.5, 0.5), (0, 2.8, 10.6), paint=st.trim); k.box((2.2, 0.5, 1.9), (0, 1.55, 9.1), paint=st.foot); k.box((1.6, 0.5, 1.3), (0, 1.4, 9.4), paint=GILT)
    k.box((6.2, 0.5, 9.3), (0, 2.6, 0.9), paint=DOORM); k.box((0.18, 0.7, 8.4), (0, 2.55, 0.9), paint=VOID)
    for s in (-1, 1):
        for z, h in ((1.3, 1.7), (3.4, 2.4), (6.3, 2.6)): k.box((2.5, 0.2, h), (s * 1.55, 2.32, z), paint=IRON); k.box((2.15, 0.26, h - 0.36), (s * 1.55, 2.3, z + 0.18), paint=DOORM); [k.box((0.2, 0.24, h - 0.9), (s * 1.55 + q * 0.42, 2.2, z + 0.45), paint=IRON) for q in ((-1, 1) if h > 2 else ())]
        k.box((2.9, 0.3, 0.26), (s * 1.5, 2.28, 3.02), paint=GILT); k.box((2.9, 0.3, 0.26), (s * 1.5, 2.28, 5.92), paint=GILT)
    ring = lambda r, z, t, p: k.tube([(math.cos(a) * r, 2.0, z + math.sin(a) * r * 1.35) for a in (i / 14 * math.tau for i in range(15))], t, p, n=6, cap=False)
    ring(0.52, 4.3, 0.14, GILT); k.ball(0.42, (0, 2.05, 5.15), scale=(1, 0.6, 1.1), paint=GILT, sub=2)
    for i in range(6): k.box((6.4 + 0.5 * i, 0.62, 0.17 * (6 - i)), (0, 1.6 - 0.6 * i - 0.3, 0), paint=st.tones[i % 3])
    for s in (-1, 1): k.box((0.9, 3.4, 1.4), (s * 4.7, -0.4, 0), paint=st.tones[1]); k.box((1.1, 3.6, 0.24), (s * 4.7, -0.4, 1.4), paint=st.trim); k.cyl(0.34, 0.5, 0.5, (s * 4.7, -1.6, 1.62), n=8, paint=IRON); k.cyl(0.4, 0, 1.0, (s * 4.7, -1.6, 2.05), n=7, paint=FIRE)
    for x, y, r in ((-7.4, -1.6, 1.6), (7.6, -1.4, 1.7), (-5.6, -2.8, 0.9), (6.0, -3.0, 0.8)): k.ball(r, (x, y, -0.1), scale=(1.4, 1.0, 0.36), paint=SNOW, sub=2, jitter=r * 0.05)
    return k

def nesingwary():
    k = Wild('lm_nesingwary_camp', 138); wp = P('#d6d6d2', '#ecebe6', 0.85, 0.1)
    def stakes(pts):
        for a, b in zip(pts, pts[1:]):
            n = max(1, round(math.dist(a, b) / 0.46))
            for i in range(n): t = (i + 0.5) / n; h = k.r.uniform(1.1, 1.75); x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; k.cyl(0.23, 0.21, h, (x, y, 0), n=7, paint=OLDWOOD if i % 3 else POST); k.cyl(0.215, 0.0, 0.5, (x, y, h - 0.01), n=7, paint=wp)
            for p in (a, b): k.cyl(0.32, 0.29, 2.2, (*p, 0), n=8, paint=POST); k.cyl(0.36, 0.36, 0.2, (*p, 1.6), n=8, paint=ROPE); k.cyl(0.3, 0.1, 0.3, (*p, 2.2), n=8, paint=wp)
    stakes([(-1.6, -6.2), (-4.6, -5.2), (-6.8, -2.6)]); stakes([(-7.6, 0.4), (-6.6, 3.8), (-3.8, 6.2)]); stakes([(2.4, 6.6), (5.4, 5.2), (7.2, 2.4)])
    awning(k, -2.6, 3.0, 4.0, 3.2, 2.5, CREAM, 8); awning(k, 3.6, 2.6, 3.4, 2.8, 2.4, CREAM, -12); pavilion(k, -4.0, -1.8, 2.7, 2.7, 2.3, TENTG, 24); pavilion(k, 5.0, -1.8, 2.8, 3.8, 1.9, TENTG, -62)
    k.crate(-3.4, 3.2, 0.8, 12); k.crate(-2.4, 3.6, 0.7, -8); k.barrel(-1.6, 3.0); k.box((2.0, 0.9, 0.12), (3.6, 2.6, 0.75), rot=(0, 0, -12), paint=PLANK); [k.box((0.12, 0.7, 0.75), (3.6 + s * 0.8, 2.6 - s * 0.17, 0), rot=(0, 0, -12), paint=TIMBER) for s in (-1, 1)]; k.skull(3.4, 2.5, 0.87, 0.2)
    k.fire(0.2, -0.8, 1.0); [k.tube([(0.2 + s * 1.15, -0.8 + q, 0), (0.2 + s * 1.05, -0.8, 1.65)], 0.06, POST, n=5) for s in (-1, 1) for q in (-0.4, 0.4)]; k.tube([(-1.1, -0.8, 1.55), (1.5, -0.8, 1.55)], 0.05, POST, n=5); k.ball(0.42, (0.2, -0.8, 1.5), scale=(1.5, 0.8, 0.8), paint=P('#7a3a22', '#94502e'), sub=2)
    [k.cyl(0.08, 0.07, 2.0, (x, -4.0, 0), n=5, paint=POST) for x in (1.2, 3.8)]; k.tube([(1.0, -4.0, 1.85), (4.0, -4.0, 1.85)], 0.06, POST, n=5); [k.box((0.55, 0.08, 1.0 + 0.15 * (i % 2)), (1.7 + 0.75 * i, -4.05, 0.72), paint=(HIDE, HIDE_D, HIDE_L)[i]) for i in range(3)]
    k.crate(-5.3, -3.2, 0.6, 30); [k.bush(x, y, 0.6) for x, y in ((6.6, -4.2), (0.2, 5.6), (-5.8, 1.6))]; return k

def jasperlode():
    """Jasperlode's mouth: a log house front under a red-trimmed gable, blue rock heaped over and round it, rails running in."""
    k = Wild('lm_jasper_mine', 139)
    for x, y, r, h in ((-2.9, 3.4, 2.1, 3.2), (2.9, 3.6, 2.1, 3.4), (0, 4.4, 2.8, 4.4), (4.6, 1.8, 1.3, 1.9), (-4.4, 1.4, 1.1, 1.4), (3.6, 0.7, 0.8, 1.0)): k.crag(x, y, r, h, COAL)
    for s in (-1, 1):
        for i in range(7): k.cyl(0.2, 0.2, 1.35, (s * 1.35 if s > 0 else -2.7, 0.35, 0.2 + i * 0.4), rot=(0, 90, 0), n=7, paint=OLDWOOD if i % 2 else PLANK)
        k.box((0.4, 0.5, 3.1), (s * 2.7, 0.2, 0), paint=OLDWOOD); k.box((0.42, 0.7, 2.5), (s * 1.35, -0.2, 0), paint=PLANK); k.tube([(s * 1.3, -0.15, 1.9), (s * 0.7, -0.15, 2.5)], 0.12, PLANK, n=4); k.box((0.2, 2.6, 2.8), (s * 2.6, 1.5, 0), paint=OLDWOOD)
    k.box((4.0, 0.7, 0.42), (0, -0.2, 2.5), paint=PLANK)
    for i in range(5): z = 2.95 + i * 0.4; w = 2.7 * (1 - (z - 2.9) / 2.5); k.cyl(0.2, 0.2, w * 2, (-w, 0.3, z + 0.1), rot=(0, 90, 0), n=7, paint=OLDWOOD if i % 2 else PLANK)
    k.box((0.5, 0.3, 1.5), (0, 0.0, 3.1), paint=PLANK); k.box((2.4, 1.6, 2.5), (0, 0.9, 0), paint=VOID)
    for s in (-1, 1):
        m = k.mark(); k.prism([(0, 5.35), (s * 3.3, 2.75), (s * 3.3, 3.05), (0, 5.7)][::s], -0.35, 0.1, RUST); k.prism([(0, 5.25), (s * 3.1, 2.8), (s * 3.1, 3.0), (0, 5.55)][::s], 0.05, 2.4, OLDWOOD); [k.cyl(0.12, 0.12, 0.5, (s * 3.2 * t, -0.42, 5.55 - 2.62 * t), rot=(-90, 0, 0), n=6, paint=WARPAINT) for t in (0.1, 0.3, 0.5, 0.7, 0.9, 1.0)]
    for s in (-1, 1): k.tube([(s * 0.42, 1.0, 0.13), (s * 0.42, -3.0, 0.13), (s * 0.42 + 0.5, -4.6, 0.13)], 0.05, IRON, n=4)
    for i in range(8): k.box((1.3, 0.2, 0.08), (0 if i < 5 else 0.18 * (i - 4), -0.5 - i * 0.55, 0), rot=(0, 0, 0 if i < 5 else -14), paint=OLDWOOD)
    m = k.mark(); k.box((1.1, 1.5, 0.75), (0, 0, 0.4), paint=STEEL, taper=1.15); k.ball(0.55, (0, 0, 1.12), scale=(1, 1.25, 0.5), paint=COAL, sub=2, jitter=0.07); [k.cyl(0.22, 0.22, 0.1, (s * 0.52 - 0.05, q, 0.24), rot=(0, 90, 0), n=10, paint=IRON) for s in (-1, 1) for q in (-0.45, 0.45)]; k.group(m, loc=(0, -2.3, 0))
    k.crate(-2.4, -1.2, 0.7, 14); k.barrel(2.3, -1.2, 0.4); k.box((1.6, 0.5, 0.1), (3.2, -2.4, 0.4), rot=(0, 0, -20), paint=OLDWOOD); [k.box((0.12, 0.4, 0.4), (3.2 + s * 0.6, -2.4 - s * 0.2, 0), rot=(0, 0, -20), paint=TIMBER_D) for s in (-1, 1)]; k.torch(-1.9, -0.7, 1.9); [k.bush(x, y, 0.6) for x, y in ((-4.2, -1.6), (5.0, -0.6))]; return k

def fungi(name, seed, noxious=False):
    """Plaguewood's mushrooms: thick stems swollen into shelf after shelf under broad rust-coloured caps, on low mounds."""
    k = Wild(name, seed)
    def giant(x, y, h, r, lean=0.0, tiers=2):
        prof = [(0, r * 0.62), (h * 0.12, r * 0.42)]
        for i in range(tiers): z = h * (0.26 + 0.24 * i); prof += [(z, r * 0.36), (z + h * 0.05, r * 0.56), (z + h * 0.1, r * 0.54), (z + h * 0.13, r * 0.34)]
        prof += [(h * 0.84, r * 0.34), (h * 0.93, r * 0.5)]; k.tube([(x + lean * z / h, y, z) for z, _ in prof], [q for _, q in prof], FSTEM, n=12); X = x + lean
        k.cyl(r * 0.6, r * 1.25, r * 0.16, (X, y, h * 0.92), n=16, paint=P('#a08058', '#b89870')); k.cyl(r * 1.27, r * 1.18, r * 0.16, (X, y, h * 0.92 + r * 0.15), n=16, paint=FUNGUS, jitter=0.03); k.cyl(r * 1.18, r * 0.62, r * 0.24, (X, y, h * 0.92 + r * 0.31), n=16, paint=FUNGUS); k.cyl(r * 0.62, r * 0.08, r * 0.2, (X, y, h * 0.92 + r * 0.55), n=16, paint=FUNGUS)
        for i in range(tiers): z = h * (0.31 + 0.24 * i); k.cyl(r * 0.6, r * 0.52, h * 0.055, (x + lean * z / h, y, z), n=14, paint=FUNGUS)
        [k.tube([(X + math.cos(a) * r * 1.1, y + math.sin(a) * r * 1.1, h * 0.95), (X + math.cos(a) * r * 1.06, y + math.sin(a) * r * 1.06, h * 0.95 - 0.5 - 0.35 * (i % 2))], [0.05, 0.01], OLIVE_D, n=4) for i, a in enumerate(t * 0.9 for t in range(7))]
    giant(-3.4, 1.8, 5.2, 1.7, 0.2, 3); giant(2.7, 2.6, 6.4, 1.9, -0.2, 3)
    if not noxious: giant(0.1, -1.0, 3.3, 1.2, 0.0, 2)
    giant(4.9, -1.8, 2.4, 0.95, 0.15, 2); giant(-5.4, -2.2, 1.9, 0.8, -0.1, 1); giant(-0.6, 5.0, 3.6, 1.2, 0, 2)
    for x, y, h, r in ((-1.8, -3.2, 0.7, 0.42), (-1.2, -3.8, 0.45, 0.3), (2.6, -3.6, 0.8, 0.5), (3.2, -4.2, 0.5, 0.32), (-3.6, -4.2, 0.6, 0.4), (1.2, 0.8, 0.6, 0.36)): k.shroom(x, y, h, r, FUNGUS, FSTEM)
    if not noxious: [k.ball(r, (x, y, 0), scale=(1.0, 0.8, 1.3), paint=BLEACH, sub=2, jitter=0.05) for x, y, r in ((5.4, 1.4, 0.55), (5.9, 0.8, 0.4), (-2.0, -0.6, 0.4), (-2.4, -1.0, 0.3))]; return k
    # (The Scourge's cauldron on a stepped plinth of brick, bones and bleached growths heaped round, a ring of spikes behind.)
    st = SANDW; [k.box((w, w, 0.34), (0, -1.2, i * 0.34), paint=st.tones[i % 3]) for i, w in enumerate((3.8, 3.0, 2.2))]; k.cyl(0.75, 1.0, 0.5, (0, -1.2, 1.1), n=14, paint=IRON); k.cyl(1.0, 0.92, 0.6, (0, -1.2, 1.6), n=14, paint=IRON); k.ring(1.06, 2.12, 0.16, (0, -1.2), n=14, paint=STEEL); k.disc(0.88, (0, -1.2, 2.29), n=14, paint=GREENPOOL); [k.ball(q, (a, -1.2 + b, 2.3), paint=GREENPOOL, sub=1) for q, a, b in ((0.2, 0.3, -0.2), (0.14, -0.35, 0.1))]
    for i in range(7): a = math.radians(20 + i * 23); x, y = math.cos(a) * 4.4, 2.0 + math.sin(a) * 4.2; k.tusk(x, y, 3.3, (-math.cos(a) * 1.2, -math.sin(a) * 0.8), 0.3, 1)
    for x, y, s in ((-2.8, -2.4, 1), (2.9, -2.8, 1.1)): [k.ball(0.36 * s * (1 - 0.13 * i), (x + 0.4 * math.cos(i * 2.2), y + 0.3 * math.sin(i * 2.2), 0.25 + 0.14 * i), scale=(0.8, 0.8, 1.5), paint=BLEACH, sub=2) for i in range(4)]
    k.skull(1.9, -4.4, 0, 0.36, -20); k.skull(-3.2, -5.4, 0, 0.3, 24); return k

def stagalbog():
    k = Wild('lm_bog_camp', 142); pavilion(k, -3.8, 0.8, 2.7, 2.6, 2.1, SWAMPT, 38, flare=0.45); pavilion(k, -1.2, 3.8, 2.4, 2.4, 1.9, SWAMPT, 12, flare=0.45)
    m = k.mark(); [k.cyl(0.09, 0.08, h, (x, y, 0), n=6, paint=POST) for x, y, h in ((-1.5, -1.0, 1.7), (1.5, -1.0, 1.9), (-1.5, 1.1, 2.4), (1.5, 1.1, 2.6))]; k.plane((3.7, 2.7), (0, 0.05, 2.25), rot=(18, -4, 0), paint=P('#8a7a48', '#a4925c', 0.75, 0.3), sub=5, sag=0.28, jitter=0.03); k.box((3.4, 0.05, 0.12), (0, 0, 2.2), rot=(18, -4, 0), paint=LASH); k.crate(-0.6, 0.4, 0.7, 10); k.crate(0.3, 0.5, 0.6, -14); k.barrel(1.0, 0.3, 0.36); k.group(m, rot=(0, 0, -16)); k.group(m, loc=(2.4, 3.0, 0))
    k.cart(4.6, -0.6, 30, 'pumpkin' if False else None); k.fire(0.2, -1.6, 0.9); k.logs(-2.8, -3.2, 3, 2.0, 0.22, 24); k.barrel(-4.9, -1.4, 0.4); k.pots([(1.8, -2.8, 0.34)]); [k.bush(x, y, 0.55) for x, y in ((5.4, 2.6), (-5.6, 3.0), (3.4, -4.2))]; k.stump(-0.8, -4.6, 0.6, 0.5); return k

def beezil():
    """Beezil's Wreck: a goblin zeppelin nose down among snapped trees, its bag painted with a snarl, fins torn, bits of it still burning."""
    k = Wild('lm_zeppelin_wreck', 143); m = k.mark(); N = 13; n = 16; v = []; prof = lambda t: 2.5 * math.sqrt(max(0.0, 1 - (2 * t - 1) ** 2)) ** 0.85
    for i in range(N): t = i / (N - 1); X = (t - 0.5) * 9.4; r = max(0.12, prof(t)); v += [(X, math.cos(j / n * math.tau) * r * (1 - (0.14 if 6 < i < 10 and j in (3, 4, 5) else 0)), math.sin(j / n * math.tau) * r * (1 - (0.2 if 6 < i < 10 and j in (3, 4, 5) else 0))) for j in range(n)]
    k.mesh(v, [list(range(n)), list(range((N - 1) * n, N * n))[::-1]] + [[l * n + i, l * n + n + i, l * n + n + (i + 1) % n, l * n + (i + 1) % n] for l in range(N - 1) for i in range(n)], OLIVE)
    for t in (0.14, 0.3, 0.5, 0.7, 0.86): r = prof(t) * 1.02; k.tube([((t - 0.5) * 9.4, math.cos(a) * r, math.sin(a) * r) for a in (i / 18 * math.tau for i in range(19))], 0.1, OLIVE_D, n=5, cap=False)
    # (The shark's snarl on its nose, its eyes, the fins at its tail and the propeller's ring.)
    for s in (-1, 1):
        for i in range(6): t = 0.1 + 0.035 * i; r = prof(t); a = math.radians(-24 if s > 0 else 204); k.cyl(0.16, 0.0, 0.42, ((t - 0.5) * 9.4, math.cos(a) * r * 1.0, math.sin(a) * r), rot=(0, 0, 0), n=4, paint=CHALK)
        r = prof(0.17); a = math.radians(14 if s > 0 else 166); k.ball(0.26, ((0.17 - 0.5) * 9.4, math.cos(a) * r, math.sin(a) * r), paint=CHALK, sub=2); k.ball(0.13, ((0.15 - 0.5) * 9.4, math.cos(a) * r * 1.06, math.sin(a) * r), paint=WARPAINT, sub=1); r = prof(0.2); a = math.radians(-26 if s > 0 else 206); k.ball(0.5, ((0.2 - 0.5) * 9.4, math.cos(a) * r * 0.93, math.sin(a) * r * 0.93), scale=(2.1, 0.5, 0.5), paint=WARPAINT, sub=2)
    for a, L in ((90, 2.6), (0, 2.2), (180, 2.2)):
        q = k.mark(); k.prism([(2.6, 1.9), (4.7, 0.5), (5.7, L + 0.9), (4.5, L + 1.7)], -0.09, 0.09, OLIVE_D); k.prism([(3.7, 1.9), (4.6, 1.2), (5.2, L + 0.7), (4.5, L + 1.2)], -0.13, 0.13, WARPAINT); k.group(q, rot=(90 - a, 0, 0))
    k.tube([(5.1, math.cos(a) * 1.0, math.sin(a) * 1.0) for a in (i / 14 * math.tau for i in range(15))], 0.17, IRON, n=6, cap=False); [k.box((0.12, 1.8, 0.3), (5.1, 0, -0.15), rot=(a, 0, 0), paint=OLDWOOD) for a in (20, 110)]
    k.group(m, rot=(0, -20, 0)); k.group(m, rot=(0, 0, -16)); k.group(m, loc=(0.8, 2.2, 2.6))
    # (Her gondola, broken from its ropes.)
    m = k.mark(); boat(k, 0, 0, 5.0, 0, False); k.box((1.2, 1.1, 0.9), (1.2, 0, 0.5), paint=OLDWOOD); k.box((1.35, 1.25, 0.14), (1.2, 0, 1.4), paint=RUST); k.cyl(0.24, 0.2, 1.0, (0.0, 0, 0.6), n=8, paint=IRON); k.group(m, rot=(-22, 0, 24)); k.group(m, loc=(0.6, -2.8, 0.1)); [k.tube([(0.2 + i * 1.3, -2.4 + 0.3 * i, 1.0), (0.8 + i * 1.1, -0.2, 1.9)], 0.035, ROPE, n=4) for i in range(3)]
    k.cyl(1.05, 0.85, 1.0, (-6.6, 3.2, 0), n=10, paint=ROOT); m = k.mark(); k.cyl(0.85, 0.72, 4.6, (0, 0, 0), n=10, paint=ROOT); [k.cyl(0.26, 0, 0.9, (math.cos(a) * 0.5, math.sin(a) * 0.5, 4.5), n=4, paint=PLANK) for a in (0, 1.4, 2.6, 3.9, 5.2)]; k.disc(0.7, (0, 0, 4.61), n=10, paint=LOGEND); k.group(m, rot=(0, -24, 0)); k.group(m, loc=(-6.5, 3.2, 0.6))
    for x, y in ((-3.8, -3.0), (4.6, -3.6), (-1.6, -5.4), (6.4, 0.2)): k.fire(x, y, 0.6, False); [k.box((1.2, 0.18, 0.1), (x + 0.4 * i, y + 0.3, 0.05 + 0.1 * i), rot=(0, 12 * i, 40 * i + 20), paint=lm_fallen.CHAR) for i in (0, 1, 2)]
    for x, y, t in ((-5.2, -4.4, 20), (2.8, -5.8, -30), (6.8, -3.0, 60)): k.box((1.5, 0.7, 0.08), (x, y, 0.03), rot=(4, 6, t), paint=OLIVE if t > 0 else RUST)
    k.tree(7.4, 4.4, 4.8, 30); [k.rock(r, (x, y, 0), paint=CAVEROCK) for x, y, r in ((-6.4, -1.2, 0.9), (5.4, -5.2, 0.5))]; return k

def bloodsail():
    k = Wild('lm_bloodsail_beach', 144); k.bonfire(0.2, 0.2, 1.25); k.crate(-4.6, -2.8, 1.5, 14); k.crate(-3.0, -3.1, 1.15, -10); k.crate(-4.4, 2.0, 1.0, 20)
    for x, y, z in ((-5.4, 1.4, 0), (-5.8, 2.3, 0), (-5.6, 1.9, 0.95), (-3.4, 2.6, 0)): k.barrel(x, y, 0.5, z)
    boat(k, 4.6, -2.4, 4.4, 28, True, 10); boat(k, 5.4, 3.4, 3.6, -20, False, -14); [k.torch(x, y, 2.2) for x, y in ((3.0, 4.2), (-1.8, -4.6))]
    m = k.mark(); [k.cyl(0.1, 0.08, 2.4, (x, y, 0), n=6, paint=POST) for x in (-1.6, 1.6) for y in (-1.2, 1.2)]; k.plane((3.8, 3.0), (0, 0, 2.4), rot=(6, 0, 0), paint=REDSAIL, sub=5, sag=0.4, jitter=0.03); k.box((1.6, 0.8, 0.5), (0, 0.3, 0), paint=TIMBER); k.group(m, loc=(-0.6, 5.2, 0)); k.banner(2.6, 5.4, 3.8, REDSAIL); k.logs(1.6, -4.4, 2, 2.4, 0.26, -10); return k

def isildien():
    """Isildien: the elves' block houses, scroll-carved and flat-roofed, slumped into the ground among columns."""
    k = Wild('lm_isildien_ruin', 145, JADE); st = JADE
    def block(x, y, w, d, h, tilt, turn, storeys=1):
        m = k.mark(); k.box((w + 0.5, d + 0.5, 0.45), (0, 0, 0), paint=st.foot); z = 0.45
        for s in range(storeys):
            f = 1 - 0.22 * s; k.box((w * f, d * f, h), (0, 0, z), paint=st.tones[s % 3], taper=0.96)
            for a, L, D in ((0, w * f, d * f), (90, d * f, w * f), (180, w * f, d * f), (270, d * f, w * f)):
                q = k.mark(); n = max(2, round(L / 1.1)); [k.box((0.24, 0.24, h), (-L / 2 + L * i / n, -D / 2, z), paint=st.trim) for i in range(n + 1)]
                for i in range(n):
                    X = -L / 2 + L * (i + 0.5) / n; k.box((L / n * 0.62, 0.14, h * 0.62), (X, -D / 2, z + h * 0.16), paint=VOID if (i == n // 2 and a == 0) else st.foot)
                    if not (i == n // 2 and a == 0): k.box((L / n * 0.34, 0.2, h * 0.12), (X, -D / 2, z + h * 0.6), paint=st.trim); k.box((L / n * 0.14, 0.2, h * 0.4), (X, -D / 2, z + h * 0.24), paint=st.trim)
                k.group(q, rot=(0, 0, a))
            z += h; k.box((w * f + 0.5, d * f + 0.5, 0.26), (0, 0, z - 0.06), paint=st.trim); k.box((w * f + 0.2, d * f + 0.2, 0.3), (0, 0, z + 0.18), paint=st.tones[2]); k.box((w * f + 0.65, d * f + 0.65, 0.2), (0, 0, z + 0.46), paint=st.foot); z += 0.5
        k.group(m, rot=tilt); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, -0.25))
    block(-3.2, 3.6, 4.6, 3.6, 1.9, (0, 0, 0), 10, 2); block(4.2, 2.4, 3.4, 3.0, 2.0, (0, -11, 0), -16); block(5.2, -3.0, 2.2, 1.9, 1.5, (7, 13, 0), 20)
    for x, y, h, b in ((-5.8, -1.0, 3.4, False), (-2.6, -1.2, 2.3, True), (1.2, -0.6, 1.4, True), (0.6, 5.6, 3.2, True)): k.fluted(x, y, h, 0.42, broken=b)
    k.tube([(1.0, -2.6, 0.3), (1.7, -2.7, 1.6), (1.4, -2.7, 2.6), (0.6, -2.7, 2.9), (0.1, -2.6, 2.4), (0.5, -2.6, 2.0)], [0.4, 0.36, 0.34, 0.3, 0.26, 0.2], st.tones[0], n=8); k.cyl(0.7, 0.6, 0.35, (1.0, -2.6, 0), n=10, paint=st.foot)
    k.slabs(2.6, 9, (-1.4, -4.2)); [k.box((s, s * 0.8, s * 0.6), (x, y, -0.1), rot=(10, 8, t), paint=st.tones[1]) for x, y, s, t in ((2.8, -4.8, 0.9, 20), (-4.4, -3.4, 0.8, -30), (6.8, 0.2, 0.7, 50))]
    k.moss([(-3.6, 3.4, 5.1, 0.9), (4.4, 2.4, 2.75, 0.8), (-4.8, 2.0, 0.2, 0.6)]); [k.bush(x, y, 0.65) for x, y in ((-6.6, 1.4), (2.2, 5.0), (7.0, 4.4), (-0.4, 0.6))]; return k

def growless(name, rock, seed, snowy):
    k = Wild(name, seed)
    for x, y, r, h in ((-2.9, 3.0, 2.0, 3.1), (2.9, 3.0, 2.0, 3.0), (0, 4.4, 3.2, 4.6), (-5.0, 3.6, 1.6, 2.2), (5.0, 3.6, 1.7, 2.6)): lm_dwarven.Dwarf.crag(k, x, y, r, h, rock, 0.6 if snowy else 0.0)
    k.cave(0, 0.4, 1.7, 2.5, rock, 2.0, 0.95); k.boulders([(0.1, 1.5, 3.2, 1.6, 0.7), (-3.4, -0.4, 0.2, 1.1, 1.3), (3.5, -0.3, 0.2, 1.05, 1.35), (4.7, -1.3, 0, 0.6, 1.1), (-4.6, -1.4, 0, 0.55, 1.0)], rock)
    if snowy: k.snow([(-5.4, -0.2, 0.0, 1.5, 0.28), (5.8, 0.6, 0.0, 1.6, 0.28)])
    [k.tube([(x - 0.4, y, 0.1), (x + 0.4, y + 0.2, 0.12)], 0.07, BONE, n=5) for x, y in ((-1.4, -2.0), (1.6, -2.6))]; k.skull(0.9, -1.9, 0, 0.26, -20); return k

def grizzled():
    """The Grizzled Den: leaning slabs of blue rock with a great flat one laid across them, snow on its back."""
    k = Wild('lm_grizzled_den', 147)
    def slab(x, y, w, d, h, rot, tp=0.7): m = k.mark(); k.box((w, d, h), (0, 0, 0), paint=BLUEROCK, taper=tp, jitter=0.16, bevel=0.18); k.group(m, rot=rot); k.group(m, loc=(x, y, -0.3))
    slab(-3.4, 0.4, 2.7, 2.4, 3.3, (0, 7, 14)); slab(3.5, 0.2, 2.6, 2.5, 3.5, (-4, -8, -18)); slab(-5.2, 2.8, 2.4, 2.4, 5.4, (0, 10, 30), 0.35); slab(5.3, 3.0, 2.4, 2.2, 4.4, (0, -9, -10), 0.4); slab(1.6, 4.8, 3.4, 2.4, 5.8, (6, 4, 10), 0.4); slab(-2.0, 5.0, 3.2, 2.4, 6.4, (6, -6, -14), 0.35)
    m = k.mark(); k.box((8.6, 3.0, 1.25), (0, 0, 0), paint=BLUEROCK, taper=0.92, jitter=0.14, bevel=0.2); k.ball(2.0, (0, 0.25, 1.15), scale=(1.95, 0.68, 0.2), paint=SNOW, sub=3, jitter=0.05); [k.cyl(0.16, 0.0, 0.7 + 0.4 * (i % 3), (-2.6 + 0.65 * i, -1.3, 0.12), rot=(180, 0, 0), n=5, paint=SNOW) for i in range(9)]; k.group(m, rot=(0, 5, -3)); k.group(m, loc=(0.1, 1.1, 2.9))
    k.box((4.6, 1.6, 3.0), (0, 2.8, 0), paint=VOID); k.snow([(-3.4, 0.8, 3.0, 0.7, 0.4), (-6.0, -0.8, 0, 1.5, 0.3), (6.0, -0.9, 0, 1.4, 0.3), (0, 6.6, 0.2, 2.2, 0.4)]); [k.tube([(x - 0.4, y, 0.1), (x + 0.4, y + 0.2, 0.12)], 0.07, BONE, n=5) for x, y in ((-1.4, -2.0), (1.6, -2.6))]; k.skull(0.7, -2.2, 0, 0.28, -20); return k

def maraudon():
    """Maraudon: a stone giant hunched over his own doorway, hooded and red-eyed, fists on the ground either side of a stair."""
    k = Wild('lm_maraudon_giant', 148, GIANT); st = GIANT
    for x, y, r, h in ((-8.2, 4.6, 3.2, 7.2), (8.2, 4.8, 3.2, 6.6), (-4.6, 8.0, 3.6, 9.4), (4.8, 8.2, 3.6, 9.0), (-9.8, 0.4, 2.0, 3.4), (9.8, 0.4, 2.0, 3.2)): k.crag(x, y, r, h, GIANTR)
    k.ball(4.2, (0, 5.4, 4.6), scale=(1.12, 0.78, 1.12), paint=GIANTR, sub=3, jitter=0.12); k.ball(2.7, (0, 3.9, 7.6), scale=(1.1, 0.9, 0.85), paint=GIANTR, sub=3, jitter=0.09)
    for s in (-1, 1):
        k.ball(1.9, (s * 3.9, 3.6, 6.4), scale=(1.0, 1.0, 0.95), paint=GIANTR, sub=3, jitter=0.09); k.tube(spline([(s * 4.2, 3.4, 6.2), (s * 5.3, 2.2, 4.2), (s * 4.9, 0.6, 2.4), (s * 4.2, -0.6, 1.1)]), [1.35 - 0.02 * i for i in range(16)], GIANTR, n=10); [k.tube([(math.cos(a) * 1.42 + s * q[0], q[1] + math.sin(a) * 1.35, q[2] + math.sin(a) * 0.6) for a in (i / 12 * math.tau for i in range(13))], 0.2, st.foot, n=5, cap=False) for q in ((5.0, 1.6, 3.6), (4.9, 0.9, 2.7))]
        k.ball(1.35, (s * 4.0, -1.2, 0.8), scale=(1.1, 1.0, 0.8), paint=GIANTR, sub=2, jitter=0.07); [k.tube([(s * 4.0 + (i - 1.5) * 0.62, -1.7, 1.1), (s * 4.0 + (i - 1.5) * 0.66, -2.5, 0.9), (s * 4.0 + (i - 1.5) * 0.62, -2.6, 0.2)], [0.34, 0.34, 0.26], st.tones[i % 2], n=7) for i in range(4)]
    # (His head: a heavy hood of stone, a crest, a brow over two red eyes, a wide jaw.)
    m = k.mark(); k.ball(1.75, (0, 0, 0), scale=(1.0, 0.95, 1.0), paint=GIANTR, sub=3, jitter=0.05); k.prism([(-1.9, 0.1), (-1.5, 1.35), (0, 2.1), (1.5, 1.35), (1.9, 0.1), (1.2, 0.35), (0, 0.72), (-1.2, 0.35)], -1.7, -0.6, st.trim); k.prism([(-0.35, 0.5), (0.35, 0.5), (0.2, 2.5), (-0.2, 2.5)], -1.85, -0.8, st.foot); k.box((1.9, 0.9, 0.95), (0, -1.25, -1.3), paint=st.tones[1], taper=1.12); k.box((1.5, 0.3, 0.2), (0, -1.72, -0.75), paint=VOID); k.prism([(-0.26, -0.55), (0.26, -0.55), (0.16, 0.35), (-0.16, 0.35)], -1.95, -1.4, st.tones[2])
    for s in (-1, 1): k.ball(0.24, (s * 0.62, -1.62, 0.02), scale=(1.3, 0.6, 0.65), paint=EYE, sub=2)
    k.group(m, loc=(0, 1.7, 6.4))
    k.box((4.4, 1.0, 4.3), (0, 1.9, 0.9), paint=st.tones[0]); [k.box((0.7, 0.6, 4.2), (s * 1.75, 1.3, 0.9), paint=st.trim) for s in (-1, 1)]; k.box((4.6, 0.8, 0.6), (0, 1.35, 4.7), paint=st.foot); k.box((2.8, 0.4, 3.6), (0, 1.4, 0.95), paint=VOID); [k.box((1.25, 0.24, 3.4), (s * 0.68, 1.2, 0.95), paint=DOORM) for s in (-1, 1)]; [k.box((1.0, 0.3, 0.2), (s * 0.68, 1.16, z), paint=IRON) for s in (-1, 1) for z in (1.6, 2.6, 3.6)]
    for i in range(8): k.box((4.4, 0.6, 0.12 * (8 - i)), (0, 0.85 - i * 0.55, 0), paint=st.tones[i % 3])
    [k.box((0.55, 4.6, 0.5), (s * 2.45, -1.4, 0), paint=st.foot) for s in (-1, 1)]; return k

def ttent(k, x, y, z, r, h, band=TBLUE, turn=0):
    """A tauren's tent: hides flaring to a wide foot, a painted band, poles crossed at its top, a porch flap on two posts."""
    m = k.mark(); n = 14; prof = ((0, 1.0), (0.2, 0.78), (0.5, 0.5), (0.8, 0.27), (1.0, 0.13)); v = [(math.cos(i / n * math.tau) * r * q * (1 + 0.035 * (i % 2)), math.sin(i / n * math.tau) * r * q * (1 + 0.035 * (i % 2)), h * t) for t, q in prof for i in range(n)]
    k.mesh(v, [list(range(n))[::-1], list(range(4 * n, 5 * n))] + [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(4) for i in range(n)], TPALE); k.cyl(r * 0.72, r * 0.61, h * 0.12, (0, 0, h * 0.27), n=n, paint=band); k.cyl(r * 0.4, r * 0.32, h * 0.09, (0, 0, h * 0.68), n=n, paint=TRED)
    for i in range(6): a = i / 6 * math.tau + 0.3; k.tube([(math.cos(a) * r * 0.16, math.sin(a) * r * 0.16, h * 0.9), (-math.cos(a) * r * 0.2, -math.sin(a) * r * 0.2, h * 1.24)], 0.06, POST, n=5)
    k.prism([(-r * 0.3, 0), (0, h * 0.5), (r * 0.3, 0)], -r * 0.97, -r * 0.3, VOID); [k.tube([(s * r * 0.42, -r * 1.15, 0), (s * r * 0.3, -r * 1.05, h * 0.5)], 0.07, POST, n=5) for s in (-1, 1)]; k.plane((r * 0.85, r * 0.8), (0, -r * 0.78, h * 0.53), rot=(14, 0, 0), paint=band, sub=3, sag=0.08); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, z))
def thunderbluff():
    """Thunder Bluff: flat mesas joined by rope bridges, the great painted totem with its horned beast's head, tents, a wind totem."""
    k = Wild('lm_thunder_bluff', 149)
    def mesa(x, y, r, h, sq=1.0):
        n = 14; j = [k.r.uniform(0.92, 1.08) for _ in range(n)]; prof = ((-0.3, 1.08), (h * 0.12, 1.02), (h * 0.36, 0.95), (h * 0.4, 0.985), (h * 0.66, 0.93), (h * 0.7, 0.97), (h, 0.98)); L = len(prof)
        v = [(x + math.cos(i / n * math.tau) * r * q * j[i], y + math.sin(i / n * math.tau) * r * q * j[i] * sq, z) for z, q in prof for i in range(n)]; k.mesh(v, [list(range(n))[::-1], list(range((L - 1) * n, L * n))] + [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(L - 1) for i in range(n)], MESAR)
        v = [(x + math.cos(i / n * math.tau) * r * 1.0 * j[i] * q, y + math.sin(i / n * math.tau) * r * 1.0 * j[i] * sq * q, z) for z, q in ((h - 0.12, 1.0), (h + 0.22, 0.97)) for i in range(n)]; k.mesh(v, [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)], GRASS)
    mesa(-1.2, 3.0, 6.2, 4.6, 0.86); mesa(7.8, -1.4, 3.2, 3.2); mesa(-7.6, -3.0, 2.7, 2.5)
    # (The great totem.)
    X, Y, Z = 0.4, 5.2, 4.7; k.cyl(1.35, 1.15, 1.6, (X, Y, Z), n=8, paint=TPALE); k.ring(1.42, Z + 1.5, 0.3, (X, Y), n=8, paint=POST)
    for i in range(4):
        z = Z + 1.8 + i * 1.05; k.cyl(1.0, 1.0, 1.0, (X, Y, z), n=12, paint=TPALE); k.ring(1.1, z + 0.94, 0.16, (X, Y), n=12, paint=TRED if i % 2 else TBLUE)
        for a in range(6): t = a / 6 * math.tau - math.pi / 2; q = k.mark(); k.cyl(0.34, 0.34, 0.1, (0, -0.96, 0.46), rot=(90, 0, 0), n=6, paint=TBLUE if (a + i) % 2 else TRED); k.group(q, rot=(0, 0, math.degrees(t) + 90)); k.group(q, loc=(X, Y, z))
    z = Z + 6.0; k.cyl(1.35, 1.2, 0.3, (X, Y, z), n=10, paint=POST); k.box((1.7, 2.1, 1.3), (X, Y - 0.1, z + 0.3), paint=HIDE_D, taper=0.86); k.box((1.05, 1.3, 0.85), (X, Y - 1.5, z + 0.35), paint=HIDE_L, taper=0.9); k.box((1.12, 0.3, 0.2), (X, Y - 2.1, z + 0.4), paint=POST)
    for s in (-1, 1): k.ball(0.15, (X + s * 0.62, Y - 1.1, z + 1.12), paint=VOID, sub=1); k.tube(spline([(X + s * 0.75, Y - 0.2, z + 1.15), (X + s * 1.75, Y - 0.3, z + 1.1), (X + s * 2.35, Y - 0.6, z + 1.75), (X + s * 1.95, Y - 0.8, z + 2.6)]), [0.36 - 0.021 * i for i in range(16)], TUSK, n=8)
    ttent(k, -4.0, 1.6, 4.75, 1.65, 3.0, TBLUE, 12); ttent(k, -1.0, 0.0, 4.75, 1.35, 2.5, TRED, -6); ttent(k, 2.9, 2.2, 4.75, 1.5, 2.8, TBLUE, -20); ttent(k, 8.0, -1.2, 3.35, 1.55, 2.8, TRED, -14); ttent(k, -7.6, -2.9, 2.65, 1.3, 2.4, TBLUE, 16)
    # (The wind totem and its feathered blades.)
    k.cyl(0.3, 0.22, 3.6, (-4.7, 4.6, 4.7), n=8, paint=TPALE); [k.ring(0.36, 5.4 + i * 0.9, 0.16, (-4.7, 4.6), n=8, paint=(TRED, TBLUE)[i % 2]) for i in range(3)]; k.cyl(0.2, 0.2, 0.6, (-4.7, 4.7, 8.0), rot=(90, 0, 0), n=8, paint=POST)
    for i in range(4): m = k.mark(); k.prism([(-0.12, 0.15), (0.12, 0.15), (0.42, 1.0), (0.3, 1.75), (-0.3, 1.75), (-0.42, 1.0)], -0.05, 0.05, (HIDE_L, TRED)[i % 2]); k.group(m, rot=(0, 90 * i + 25, 0)); k.group(m, loc=(-4.7, 4.2, 8.0))
    def bridge(a, b, n=13):
        for i in range(n):
            t = i / (n - 1); p = [a[c] + (b[c] - a[c]) * t for c in range(3)]; p[2] -= 0.55 * math.sin(t * math.pi); ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); k.box((math.dist(a[:2], b[:2]) / n * 0.8, 1.05, 0.1), p, rot=(0, 0, ang), paint=PLANK)
        u = Vector((-(b[1] - a[1]), b[0] - a[0], 0)).normalized() * 0.52
        for s in (-1, 1): k.tube([(a[0] + (b[0] - a[0]) * t + u.x * s, a[1] + (b[1] - a[1]) * t + u.y * s, a[2] + (b[2] - a[2]) * t + 0.85 - 0.6 * math.sin(t * math.pi)) for t in (i / 8 for i in range(9))], 0.05, ROPE, n=4); [k.cyl(0.1, 0.08, 1.1, (p[0] + u.x * s, p[1] + u.y * s, p[2] - 0.1), n=5, paint=POST) for p in (a, b)]
    bridge((3.6, 0.2, 4.72), (5.7, -0.5, 3.4)); bridge((-5.6, 0.0, 4.72), (-6.6, -1.5, 2.72)); 
    [k.crag(x, y, r, h, REDROCK) for x, y, r, h in ((2.4, -4.2, 0.9, 1.0), (-3.6, -4.6, 0.7, 0.8))]; [k.torch(x, y, 1.6) for x, y in ()]
    # (The lift: a plank car in its frame at the mesa's foot.)
    for s in (-1, 1): k.tube([(1.0 + s * 0.8, -2.9, 0), (1.0 + s * 0.8, -2.8, 6.0)], 0.13, POST, n=6)
    k.box((2.2, 0.3, 0.3), (1.0, -2.8, 5.8), paint=POST); k.box((1.5, 1.3, 0.16), (1.0, -3.3, 1.5), paint=PLANK); [k.tube([(1.0 + s * 0.65, -3.3, 1.6), (1.0, -2.85, 5.8)], 0.03, ROPE, n=4) for s in (-1, 1)]; return k

def orgrimmar():
    """Orgrimmar's gate: a wall of iron-bound timber and stone between red cliffs, pagoda-roofed towers bristling with tusks, braziers."""
    k = Wild('lm_orgrimmar_gate', 150); ST = Stone('#7a5240', '#6a4636', '#8a5e4a', '#9a6e56', '#54382c', '#3a261e'); RR = Roof('#8a2a1c', '#742016', '#4a1c14')
    for x, y, r, h in ((-10.6, 3.6, 3.4, 9.5), (10.6, 3.6, 3.4, 10.0), (-9.0, 7.6, 3.6, 8.0), (9.0, 7.6, 3.6, 8.4), (-12.4, -0.4, 1.8, 4.0), (12.4, -0.4, 1.8, 4.4)): k.crag(x, y, r, h, REDROCK)
    for s in (-1, 1):
        k.wall((s * 2.3, 3.0), (s * 9.0, 3.0), 0, 4.4, 6, 8, 1.6, paints=ST.tones, top=ST.trim); [k.box((0.36, 0.5, 4.6), (s * (3.0 + 1.5 * i), 2.1, 0), paint=TIMBER_D) for i in range(5)]; k.box((7.0, 0.4, 0.4), (s * 5.6, 2.1, 3.3), paint=IRON); [k.spike((s * (3.7 + 1.5 * i), 2.2, 4.2), (0, -0.75, 1), 1.7, 0.24, BONE) for i in range(4)]
    def tower(x, w, z, tiers, turn=0):
        m = k.mark(); k.box((w, w, z), (0, 0, 0), paint=ST.tones[0], taper=0.9); [k.box((0.4, 0.4, z), (sx * w * 0.47, sy * w * 0.47, 0), paint=TIMBER_D, taper=0.95) for sx in (-1, 1) for sy in (-1, 1)]; h = z
        for i in range(tiers):
            q = w * (1.0 - 0.26 * i); k.box((q * 1.12, q * 1.12, 0.25), (0, 0, h - 0.1), paint=TIMBER_D); k.box((q * 0.8, q * 0.8, 1.2), (0, 0, h + 0.1), paint=ST.tones[1]); [k.box((q * 0.16, 0.16, 0.7), (a * q * 0.22, -q * 0.4, h + 0.3), paint=PANE) for a in (-1, 0, 1)]; k.hip(q * 1.55, q * 1.55, h + 1.15, 0.95, RR, rows=3, curve=0.35, tip=0.4); [k.tube([(sx * q * 0.72, sy * q * 0.72, h + 1.2), (sx * q * 0.95, sy * q * 0.95, h + 1.5), (sx * q * 1.0, sy * q * 1.0, h + 2.2)], [0.2, 0.15, 0.01], BONE, n=6) for sx in (-1, 1) for sy in (-1, 1)]; h += 1.85
        k.spike((0, 0, h), (0, 0, 1), 1.5, 0.18, IRON); k.group(m, loc=(x, 3.0, 0))
    tower(-7.2, 2.5, 5.0, 2); tower(7.2, 2.5, 5.0, 2)
    # (The gate itself: a third roof over a dark arch, great tusks to either side, the Horde's red cloth.)
    [k.box((1.2, 2.4, 6.0), (s * 2.3, 2.8, 0), paint=ST.tones[2], taper=0.92) for s in (-1, 1)]; k.box((5.8, 2.6, 1.3), (0, 2.8, 4.7), paint=TIMBER_D); k.box((3.4, 1.2, 4.7), (0, 3.4, 0), paint=VOID); k.box((6.0, 2.8, 0.3), (0, 2.8, 6.0), paint=IRON); m = k.mark(); k.box((3.6, 1.8, 1.1), (0, 0, 6.2), paint=ST.tones[1]); k.hip(6.6, 4.0, 7.2, 1.7, RR, rows=4, curve=0.4, tip=0.5); k.group(m, loc=(0, 2.8, 0)); [k.box((0.5, 0.2, 0.6), (a * 0.9, 1.86, 6.45), paint=PANE) for a in (-1, 0, 1)]; k.spike((0, 2.8, 8.8), (0, 0, 1), 1.8, 0.2, IRON)
    for s in (-1, 1):
        k.tube(spline([(s * 3.2, 1.4, 0), (s * 3.9, 0.9, 2.6), (s * 3.3, 0.7, 5.0), (s * 1.9, 0.7, 6.6)]), [0.55 - 0.033 * i for i in range(16)], TUSK, n=9); k.prism([(s * 2.3 - 0.45, 4.4), (s * 2.3 + 0.45, 4.4), (s * 2.3 + 0.45, 1.6), (s * 2.3, 1.1), (s * 2.3 - 0.45, 1.6)], 1.42, 1.5, RED); [k.box((0.3, 0.14, 3.6), (s * 1.45 - 0.6 * s * i, 2.72, 0), paint=IRON) for i in range(2)]
        k.cyl(0.55, 0.4, 1.4, (s * 4.6, -2.2, 0), n=8, paint=ST.foot); k.cyl(0.5, 0.85, 0.5, (s * 4.6, -2.2, 1.4), n=8, paint=IRON); k.cyl(0.62, 0, 1.5, (s * 4.6, -2.2, 1.85), n=7, paint=FIRE); k.cyl(0.3, 0, 0.9, (s * 4.6, -2.5, 1.85), n=6, paint=FIRE_Y); k.tusk(s * 6.8, -0.6, 2.8, (-s * 0.6, -0.4), 0.34, 2)
    return k

def marris():
    """The Marris Stead: a big grey boarded farmhouse, its long lean-to roof running down one side, boards sprung, the plague's cauldron before it."""
    k = Wild('lm_plague_stead', 151); W = P('#6e6a5a', '#86826e', 0.7, 0.35, var='#5c584a'); G = Roof('#5a5a4e', '#4c4c42', '#3c3a32')
    k.box((3.8, 3.4, 4.0), (1.6, 2.6, 0), paint=W); k.box((3.2, 3.4, 2.0), (-1.9, 2.6, 0), paint=W); k.prism([(-3.5, 2.0), (-0.3, 2.0), (-0.3, 3.6)], 0.95, 4.25, W); k.prism([(-0.3, 4.0), (3.5, 4.0), (1.6, 5.7)], 0.95, 4.25, W)
    for x, h in ((-3.5, 2.0), (-1.9, 2.6), (-0.3, 4.0), (1.6, 4.0), (3.5, 4.0)): k.box((0.24, 0.24, h), (x, 0.9, 0), paint=TIMBER_D)
    for z, x0, x1 in ((0.05, -3.5, 3.5), (2.0, -3.5, 3.5), (3.9, -0.3, 3.5)): k.box((x1 - x0, 0.22, 0.22), ((x0 + x1) / 2, 0.88, z), paint=TIMBER_D)
    [k.box((k.r.uniform(1.0, 1.5), 0.1, 0.2), (x, 0.83, z), rot=(0, k.r.uniform(-16, 16), 0), paint=OLDWOOD) for x, z in ((-2.6, 0.7), (-2.8, 1.3), (0.7, 2.7), (0.6, 3.2), (2.6, 2.9), (2.7, 1.2), (-1.2, 1.5))]; [k.box((0.8, 0.12, 0.85), (x, 0.86, z), paint=VOID) for x, z in ((0.7, 2.6), (2.6, 2.6), (-2.7, 0.75))]; k.box((1.0, 0.16, 1.8), (1.2, 0.84, 0), paint=TIMBER_D); k.box((0.75, 0.2, 1.6), (1.2, 0.82, 0), paint=VOID)
    m = k.mark(); k.pitched(2.3, 3.9, 1.9, -1.95, 1.95, G, rows=5, sag=0.15); k.group(m, loc=(1.6, 2.6, 0))
    for i in range(5): t = (i + 0.5) / 5; m = k.mark(); [k.box((0.9, 0.62, 0.1), (0, -1.9 + 0.63 * j, 0), rot=(0, 0, k.r.uniform(-3, 3)), paint=G.rows[(i + j) % 2]) for j in range(7) if (i, j) not in ((2, 3), (3, 1))]; k.group(m, rot=(0, -27, 0)); k.group(m, loc=(-4.0 + 3.8 * t, 2.62, 1.86 + 1.92 * t))
    k.cyl(1.15, 1.0, 0.3, (-1.8, -2.8, 0), n=12, paint=ROCK, jitter=0.06); k.cyl(0.62, 0.95, 0.5, (-1.8, -2.8, 0.3), n=14, paint=IRON); k.cyl(0.95, 0.85, 0.6, (-1.8, -2.8, 0.8), n=14, paint=IRON); k.ring(1.0, 1.32, 0.16, (-1.8, -2.8), n=14, paint=STEEL); k.disc(0.84, (-1.8, -2.8, 1.49), n=14, paint=GREENPOOL)
    k.fence([(-6.4, 0.4), (-4.4, 0.2)]); k.fence([(4.2, 0.2), (6.6, -0.4)]); k.tree(5.6, 3.6, 4.6, 0); k.tree(-6.2, 3.6, 4.0, 50); k.cart(3.4, -2.8, 20); return k

ALL = { 'ariden': ariden, 'ballal': ballal, 'ironforge': ironforge, 'nesingwary': nesingwary, 'jasperlode': jasperlode, 'fungal': lambda: fungi('lm_fungal_vale', 140), 'noxious': lambda: fungi('lm_noxious_glade', 141, True), 'stagalbog': stagalbog, 'beezil': beezil, 'bloodsail': bloodsail, 'isildien': isildien,
    'growless': lambda: growless('lm_yeti_cave', CAVEROCK, 146, True), 'growless_bare': lambda: growless('lm_yeti_cave_bare', CAVEROCK, 146, False), 'grizzled': grizzled, 'maraudon': maraudon, 'thunderbluff': thunderbluff, 'orgrimmar': orgrimmar, 'marris': marris }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
