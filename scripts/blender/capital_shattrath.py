# Shattrath's own (docs/capitals.md), each from its WoW picture: the Terrace of Light, its great ribbed dome sending up a column of
# light; the Aldor's shrine under its two curved horns of stone; the Scryers' library in gold and crimson; the old draenei domes of
# the Lower City with aqua crystals growing out of them, the World's End, the stalls and tents of the refugees.
#
#   python scripts/blender/capital_shattrath.py <out dir> [name ...]
from capitalkit import *
ST = Stone('#6c6450', '#605846', '#786e58', '#847a62', '#544a34', '#38322a'); OLIVE = P('#565038', '#6e674a', 0.62, 0.35, var='#484634'); OLIVED = P('#4a4228', '#5e5434', 0.66, 0.3); RIB = P('#6a5f42', '#857858', 0.62, 0.3, var='#5c543c'); CARVE = P('#80683a', '#9a8048', 0.72, 0.2); SLATE = P('#50564e', '#666e62', 0.7, 0.3)
AQUA = Paint('#1c98a4', top='#58c8cc', dark=0.8, blotch=0.25, glow=('#107078', 0.2)); VIOLET = lit('#a060d0', '#6a30a0', 0.3); BLUEF = lit('#80d0ff', '#3088d8', 0.4); BEAM = lit('#c8d8a8', '#a0b888', 0.22); CRIM = P('#7a1c20', '#942c2a', 0.8, 0.15); GOLDY = P('#a87e2c', '#c89c40', 0.72, 0.2); LEAFY = Paint('#6c7a1c', top='#a0a838', dark=0.6, blotch=0.4, smooth=True)
RAGS = [P('#7a3422', '#94482e', 0.75, 0.3), P('#3c6a70', '#54868a', 0.75, 0.3), P('#7a8034', '#98a048', 0.75, 0.3), P('#6c4464', '#885a7e', 0.75, 0.3)]; CANVAS = P('#a08c60', '#bca878', 0.75, 0.25)

def gem(k, a, b, r, p): k.tube([a, tuple(a[i] + (b[i] - a[i]) * 0.65 for i in range(3)), b], [r * 0.8, r, 0.02], p, n=5)
def shard(k, x, y, z, s=1.0, n=4, lean=0.0, p=AQUA):
    """A tuft of the crystals that grow from every roof."""
    for i in range(n): a = i / n * math.tau + 0.5; q = 0 if i == 0 else 0.35 * s; h = s * (1.5 if i == 0 else k.r.uniform(0.7, 1.1)); gem(k, (x + math.cos(a) * q, y + math.sin(a) * q, z), (x + math.cos(a) * q * 2.2 + lean * h * 0.5, y + math.sin(a) * q * 2.2, z + h), 0.27 * s, p)
def shell(k, r, h, x=0, y=0, paint=None, ribs=7, layers=3, gems=True, point=1.0, open_=26):
    """An old draenei dome: a drawn-up shell, fat carved ribs folded over it in tiers, their feet spread."""
    paint = paint or OLIVE; f = lambda t: (r * (1 - t ** 2.2) ** 0.75 * (1 - 0.12 * t) + 0.03, h * t); prof = [(r * 1.04, 0)] + [f(t) for t in (0.08, 0.22, 0.38, 0.55, 0.7, 0.84, 0.95, 1)]; k.lathe(prof, (x, y, 0), 18, paint)
    for l in range(layers):
        t0, t1 = [(0.0, 0.62), (0.3, 0.84), (0.6, 1.0)][l]; m = ribs - l
        for j in range(m):
            a = -math.pi / 2 + (j + (0.5 if l % 2 == 0 else 0)) / m * math.tau
            if l == 0 and abs(math.degrees((a + math.pi / 2 + math.pi) % math.tau - math.pi)) < open_: continue
            pts = []; wid = []
            for i in range(6): t = t0 + (t1 - t0) * i / 5; q, z = f(t); q += 0.18 * r / 3 + 0.1; pts.append((x + math.cos(a) * q, y + math.sin(a) * q, z)); wid.append(r * (0.21, 0.24, 0.21, 0.16, 0.1, 0.03)[i])
            k.tube(pts, wid, RIB if (l + j) % 2 else paint, n=5)
    if gems: [shard(k, x + math.cos(a) * r * 0.72, y + math.sin(a) * r * 0.72, h * 0.62, r * 0.24, 3) for a in (-2.5, -0.64, 1.2)]
    k.fin([(x, y, h * 0.92), (x, y, h * 1.08), (x, y, h * 1.2 * point)], [r * 0.24, r * 0.17, 0.03], [r * 0.24, r * 0.16, 0.03], RIB)
def door(k, y, w, h, x=0, z=0.05, paint=VIOLET): k.hole(y - 0.05, w, h, x, z, h * 0.22, paint, 0.6); k.arch(y - 0.5, y + 0.4, w, h, w * 0.2, CARVE, x, z, h * 0.22); k.arch(y - 0.35, y + 0.6, w * 1.4, h * 1.12, w * 0.16, OLIVED, x, z, h * 0.22); k.prism([(x - w / 2, z + h * 0.72), (x + w / 2, z + h * 0.72), (x + w * 0.2, z + h * 0.6), (x, z + h * 0.55), (x - w * 0.2, z + h * 0.6)], y - 0.2, y - 0.1, P('#7a4a9a', '#9460b4', 0.8, 0.15))
def brazier(k, x, y, s=1.0): k.lathe([(0.2 * s, 0), (0.12 * s, 0.4 * s), (0.34 * s, 0.8 * s), (0.3 * s, 0.82 * s)], (x, y, 0), 7, CARVE); k.flame(x, y, 0.7 * s, 0.6 * s, BLUEF, lit('#d8f4ff', '#80c0f0', 0.4))

def terrace(n):
    """The Terrace of Light: the great dome of folded ribs on its round carved terrace, the naaru's light standing out of its crown."""
    k = Cap(n, 81, ST); k.lathe([(6.6, 0), (6.6, 0.25), (6.3, 0.3), (6.3, 0.55), (6.0, 0.6)], (0, 0, 0), 24, ST.trim); shell(k, 4.9, 7.2, 0, 0.4, ribs=9, gems=False, open_=22); door(k, -4.6, 2.1, 3.0, 0, 0.55, lit('#ffe8a8', '#e8b850', 0.35)); [k.box((2.6, 0.5, 0.56 - i * 0.18), (0, -6.2 - i * 0.45, 0), paint=ST.tones[2]) for i in range(3)]
    [shard(k, s * 3.4, -3.2, 2.1, 0.75, 4) for s in (-1, 1)]; [shard(k, s * 2.0, -2.9, 4.6, 0.55, 3) for s in (-1, 1)]; shard(k, 0, -1.2, 6.6, 0.6, 4)
    [k.tube([(math.cos(a) * 0.45, 0.4 + math.sin(a) * 0.45, 7.0), (math.cos(a) * 0.55, 0.4 + math.sin(a) * 0.55, 11.0), (math.cos(a) * 0.3, 0.4 + math.sin(a) * 0.3, 15.0)], [0.34, 0.26, 0.03], BEAM, n=5) for a in (0.3, 2.4, 4.5)]
    for a in range(24, 360, 26):
        if 245 < a < 295: continue
        A = math.radians(a); k.tube([(math.cos(A) * 6.2, math.sin(A) * 6.2, 0.3), (math.cos(A) * 6.4, math.sin(A) * 6.4, 1.0), (math.cos(A) * 5.9, math.sin(A) * 5.9, 1.5)], [0.3, 0.24, 0.08], RIB, n=5)
    return k
def church(n):
    """The Shrine of Unending Light on Aldor Rise: a dome between two vast curved horns of stone, light rising behind, crystals over its door."""
    k = Cap(n, 82, ST); shell(k, 3.2, 5.0, 0, 0.9, ribs=7, gems=False); door(k, -2.2, 1.6, 2.6, paint=VIOLET)
    for s in (-1, 1):
        k.fin([(s * 3.5, 0.6, 0), (s * 4.3, 0.6, 2.4), (s * 4.5, 0.6, 5.0), (s * 3.6, 0.6, 7.2), (s * 2.3, 0.6, 8.0)], [1.5, 1.4, 1.2, 0.8, 0.05], [1.1, 0.9, 0.8, 0.5, 0.05], RIB, side=(1, 0, 0)); [k.fin([(s * (4.6 - 0.1 * j), 0.6, 2.6 + j * 1.4), (s * (5.5 - 0.1 * j), 0.6, 3.5 + j * 1.4), (s * (5.4 - 0.2 * j), 0.6, 4.4 + j * 1.3)], [0.8, 0.5, 0.03], [0.5, 0.3, 0.03], OLIVE, side=(1, 0, 0)) for j in range(3)]
        shard(k, s * 1.9, -1.9, 2.3, 0.8, 3, s * 0.4); brazier(k, s * 2.7, -2.7, 1.1); k.tube([(s * 0.5, 1.6, 5.2), (s * 0.7, 1.6, 7.6), (s * 0.35, 1.6, 10)], [0.22, 0.16, 0.02], BEAM, n=5)
    k.box((2.4, 1.0, 0.2), (0, -3.0, 0), paint=ST.trim); return k
def sanctum(n):
    """The Seer's Library on the Scryer's Tier: a dome dressed by blood elves, black and gold banners, gold bowls of green, crimson carpet."""
    k = Cap(n, 83, ST); shell(k, 3.6, 5.2, 0, 0.9, ribs=7); door(k, -2.6, 1.6, 2.7, paint=lit('#c83848', '#901824', 0.3)); k.box((1.5, 2.2, 0.08), (0, -3.6, 0), paint=CRIM); [k.box((0.12, 2.2, 0.12), (s * 0.8, -3.6, 0), paint=GOLDY) for s in (-1, 1)]
    for s in (-1, 1): k.tube([(s * 3.9, -1.6, 0), (s * 3.9, -1.6, 4.8)], [0.26, 0.16], CARVE, n=8); k.lathe([(0.3, 4.6), (0.85, 5.0), (0.9, 5.2), (0.7, 5.22)], (s * 3.9, -1.6, 0), 10, GOLDY); [k.ball(0.42, (s * 3.9 + dx, -1.6, 5.4), paint=LEAFY, sub=1, jitter=0.12) for dx in (-0.3, 0.3)]; k.prism([(s * 3.9 - 0.42, 4.3), (s * 3.9 + 0.42, 4.3), (s * 3.9 + 0.42, 1.5), (s * 3.9, 1.0), (s * 3.9 - 0.42, 1.5)], -1.98, -1.9, BLACK); k.box((1.0, 0.14, 0.12), (s * 3.9, -1.95, 4.3), paint=GOLDY); k.star(s * 3.9, -1.99, 3.0, 0.3, CRIM, 6, 0.05)
    return k
def barracks(n):
    """The Lower City's hall of arms: a low shell with tusks of stone before it, racks and a straw man."""
    k = Cap(n, 84, ST); shell(k, 3.5, 3.9, 0, 1.0, ribs=7); door(k, -2.3, 1.7, 2.4, paint=lit('#e09040', '#b05a18', 0.3)); [k.fin([(s * 3.3, -1.5, 0), (s * 3.7, -1.9, 1.6), (s * 3.1, -2.3, 3.2)], [0.8, 0.6, 0.04], [0.6, 0.45, 0.04], RIB, side=(1, 0, 0)) for s in (-1, 1)]; k.rack(-2.0, -2.8, 12); k.rack(2.0, -2.8, -12); return k
def tavern(n):
    """The World's End: a tall shell with a lean chimney shell beside it, dark red pennants strung from pole to pole, stools and kegs."""
    k = Cap(n, 85, ST); shell(k, 3.3, 5.4, -0.4, 0.9, ribs=7); shell(k, 1.7, 3.3, 3.2, 0.6, ribs=5, layers=2, gems=False); door(k, -2.35, 1.6, 2.4, -0.4); shard(k, 3.2, 0.2, 2.6, 0.55, 3)
    for s in (-1, 1): k.tube([(s * 2.9 - 0.4, -2.8, 0), (s * 2.9 - 0.4, -2.8, 3.9)], [0.12, 0.08], TIMBER_D, n=6); k.box((0.7, 0.06, 1.0), (s * 2.9 - 0.4, -2.88, 2.8), paint=CRIM)
    k.tube([(-3.3, -2.8, 3.7), (-1.8, -2.8, 3.1), (-0.4, -2.8, 2.95), (1.0, -2.8, 3.1), (2.5, -2.8, 3.7)], 0.05, CRIM, n=4); [k.prism([(x - 0.24, z), (x + 0.24, z), (x, z - 0.6)], -2.83, -2.78, CRIM) for x, z in ((-2.4, 3.25), (-1.2, 3.0), (0.4, 3.0), (1.6, 3.3))]
    k.table(-2.9, -3.5, 0.95); k.table(2.2, -3.6, 0.95); k.keg(3.6, -2.0, 0.42); k.sign(1.5, -2.4, 2.4); return k
def market(n):
    """The Lower City market: three patched awnings on crooked poles before a small shell, counters and baskets."""
    k = Cap(n, 86, ST); shell(k, 2.5, 3.6, 0, 1.6, ribs=6)
    for i, x in enumerate((-2.9, 0, 2.9)): k.awning(x, -0.5, 2.6, 2.1 + 0.1 * (i % 2), 2.8, 1.9, [RAGS[i], RAGS[(i + 1) % 4]], 4, 0.24); [k.tube([(x + s * 1.15, -2.3, 0), (x + s * 1.2, -2.35, 2.2)], 0.07, TIMBER, n=5) for s in (-1, 1)]; k.box((2.1, 0.8, 0.9), (x, -1.6, 0), paint=TIMBER); k.box((2.3, 1.0, 0.1), (x, -1.6, 0.9), paint=RAGS[(i + 2) % 4]); k.goods(x, -1.6, 1.0, 1.9, 0.5, 6)
    k.crates([(-4.3, -1.0, 0.8, 10), (4.4, -1.1, 0.7, 35)]); return k
def blacksmith(n): k = Cap(n, 87, ST); shell(k, 2.6, 3.8, 0, 1.4, ribs=6); door(k, -1.05, 1.6, 2.1, paint=lit('#ff9038', '#d85a10', 0.4)); k.awning(0, -1.0, 4.4, 2.3, 3.0, 1.5, [RAGS[0], CANVAS], 6); [k.tube([(s * 2.1, -2.4, 0), (s * 2.1, -2.4, 2.3)], 0.09, TIMBER_D, n=6) for s in (-1, 1)]; k.lathe([(0.8, 0), (0.6, 0.6), (0.8, 0.9), (0.6, 0.9)], (-1.8, -1.5, 0), 9, ST.tones[1]); k.flame(-1.8, -1.5, 0.75, 0.7); k.anvil(0.4, -2.2, 1.05, 10); k.rack(2.3, -1.4, -14); return k
def home_a(n): k = Cap(n, 88, ST); shell(k, 2.5, 4.0, 0, 0.6, ribs=6); door(k, -1.75, 1.2, 1.95); k.box((1.2, 0.9, 0.06), (0, -2.5, 0), paint=RAGS[2]); k.pot(1.9, -1.9, 0.32, 0.5, CARVE, LEAFY); return k
def home_b(n): k = Cap(n, 89, ST); shell(k, 2.1, 3.2, -0.9, 0.7, ribs=6, gems=False); shell(k, 1.6, 4.3, 1.5, 0.9, ribs=5, layers=2, paint=SLATE, gems=False); door(k, -1.25, 1.1, 1.8, -0.9); shard(k, -0.9, 0.2, 3.0, 0.5, 4); k.awning(1.6, -0.6, 1.9, 1.8, 2.2, 1.1, [RAGS[1], RAGS[1]], 3); k.keg(1.5, -1.4, 0.36); return k
def tent(n): k = Cap(n, 90, ST); k.mesh([(-1.6, -1.2, 0), (0, -1.35, 2.1), (1.6, -1.2, 0), (-1.6, 1.4, 0), (0, 1.3, 1.9), (1.6, 1.4, 0)], [[0, 1, 4, 3], [1, 2, 5, 4], [3, 4, 5]], CANVAS); k.prism([(-0.6, 0), (0.6, 0), (0, 1.6)], -1.2, -1.1, VOID); [k.box((0.55, 0.06, 0.5), (s * 0.85, -0.3, 0.72), rot=(0, s * 52, 0), paint=RAGS[i]) for i, s in enumerate((-1, 1))]; k.tube([(0, -1.4, 0), (0, -1.4, 2.4)], 0.06, TIMBER, n=5); k.box((0.8, 1.2, 0.12), (1.9, -1.4, 0), paint=RAGS[3]); return k
def gatepost(n): k = Cap(n, 91, ST); k.lathe([(1.0, 0), (0.95, 0.4), (0.7, 0.7), (0.62, 3.0), (0.85, 3.4)], (0, 0, 0), 9, ST.tones[1]); [k.tube([(math.cos(a) * 0.9, math.sin(a) * 0.9, 0.2), (math.cos(a) * 0.95, math.sin(a) * 0.95, 2.2), (math.cos(a) * 0.5, math.sin(a) * 0.5, 4.2), (0, 0, 5.0)], [0.3, 0.26, 0.2, 0.05], RIB, n=5) for a in (0.785, 2.356, 3.927, 5.498)]; shard(k, 0, 0, 4.2, 0.7, 4); return k
def crystal(n): k = Cap(n, 92, ST); [k.ball(0.6, (x, y, 0.1), scale=(1.3, 1, 0.6), paint=SLATE, sub=1, jitter=0.15) for x, y in ((-0.5, 0.1), (0.5, 0))]; shard(k, 0, 0, 0.2, 1.25, 6); return k
def lamp(n): k = Cap(n, 93, ST); k.tube([(0, 0, 0), (0.05, 0, 1.2), (0.15, 0, 2.2), (0.0, 0, 2.8)], [0.24, 0.13, 0.12, 0.05], CARVE, n=6); gem(k, (0, -0.05, 2.2), (0, -0.05, 3.1), 0.24, AQUA); return k
main({f.__name__: f for f in (terrace, church, sanctum, barracks, tavern, market, blacksmith, home_a, home_b, tent, gatepost, crystal, lamp)}, 'sh')
