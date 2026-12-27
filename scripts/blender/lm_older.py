# The older landmarks' last look (Steve 2026-12-27: "I need you to get multiple images of each and review your output"): places that
# had stood on a shared model their WoW picture plainly isn't, each now after its own (docs/landmark-census.md, the older ones).
#
#   python scripts/blender/lm_older.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_named5
from lm_named5 import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
POOLG = P('#2c5e54', '#3c7a6c', 0.9, 0.15); POOLB = P('#34506c', '#4a6c8c', 0.9, 0.15); POOLD = P('#1e3044', '#2a4058', 0.9, 0.15); ICEHOLE = P('#1c3c6c', '#2c5890', 0.9, 0.15)
MUDDY = Paint('#4c4430', top='#62583e', dark=0.85, blotch=0.3, smooth=True); SANDY = Paint('#8c6a42', top='#a88458', dark=0.85, blotch=0.3, smooth=True); TURFY = Paint('#4c5c28', top='#627434', dark=0.85, blotch=0.35, smooth=True); DIRTY = Paint('#4e443a', top='#62564a', dark=0.85, blotch=0.35, smooth=True)
TRUNKF = Paint('#5a5240', top='#766c54', dark=0.55, blotch=0.4, var='#4a4434', smooth=True); LEAFF = [P('#3c4c28', '#566838', 0.5, 0.45, var='#303e20'), P('#46562c', '#627440', 0.5, 0.45, var='#384824')]; LEAFW = [P('#4a5636', '#647048', 0.5, 0.45, var='#3c482c'), P('#566240', '#707c54', 0.5, 0.45, var='#465234')]
PALMT = P('#6a5238', '#88704e', 0.6, 0.4, var='#584430'); PALML = [P('#3c6424', '#5a8a34', 0.5, 0.35, var='#30541c'), P('#4a742a', '#6a9a3c', 0.5, 0.35, var='#3c6422')]
STAKEDW = P('#2c2a2c', '#4c4a4c', 0.5, 0.35, var='#222022'); SACKC = P('#8a7450', '#a89068', 0.62, 0.35, var='#76623e'); BANNERK = P('#1c1e2c', '#2c3044', 0.7, 0.25); TENTC = P('#b89c70', '#d4ba8e', 0.68, 0.25, var='#a48a60'); TENTH = P('#7c5c3a', '#9c7a52', 0.62, 0.4, var='#6a4c2e'); ROPEL = P('#8a7450', '#a08c64')
SCARSTONE = Stone('#5c4c68', '#50425c', '#685876', '#786886', '#3e3448', '#282030'); NECB = P('#7a5030', '#a4744a', 0.55, 0.4, var='#66402a'); NECG = P('#3c4438', '#525c4c', 0.6, 0.35, var='#30382e'); BONEP = P('#a8a690', '#c8c6b0', 0.62, 0.25, var='#96947e'); BLOODY = Paint('#3c1c18', top='#542822', dark=0.85, blotch=0.35, smooth=True)
DGREY = Stone('#54585c', '#4a4e52', '#606468', '#70747a', '#3c4044', '#24282c'); BLUEST = Stone('#66707c', '#5a6470', '#727c88', '#848e9a', '#48505a', '#2e343c'); WHITEST = Stone('#8e8a94', '#807c88', '#9c98a0', '#aeaab2', '#6a6672', '#46424e')
CRAGB = Paint('#4c5c74', top='#7484a0', dark=0.5, blotch=0.35, var='#40506a'); CRAGG = Paint('#5c605c', top='#7c827a', dark=0.5, blotch=0.35, var='#4e524e'); CRAGS = Paint('#5c6674', top='#c8d4e0', dark=0.5, blotch=0.3, var='#4e5866'); SNOWP = Paint('#c8d4e4', top='#eaf2fa', dark=0.85, blotch=0.1, smooth=True); ICETEAL = Paint('#3cb4b8', top='#90e8e4', dark=0.7, blotch=0.15, glow=('#1c8088', 0.16)); ICEFLOOR = Paint('#6c94b4', top='#88b0cc', dark=0.9, blotch=0.15, smooth=True); CAVEB = Paint('#3c6cb8', dark=1.0, glow=('#24489c', 0.3))
FLAMEC = Paint('#3c9cff', dark=1.0, glow=('#1c70e0', 0.42)); FLAMEL = Paint('#a8e4ff', dark=1.0, glow=('#70c0f0', 0.4)); IRONB = P('#2a323e', '#444e5e', 0.6, 0.3, var='#20262e')
PURPW = P('#54344c', '#704a64', 0.62, 0.35, var='#442a3e'); PURPD = P('#38243a', '#4c344c', 0.65, 0.3); LANTB = Paint('#a8d8ff', dark=1.0, glow=('#60a0e8', 0.4))
ORCR = Roof('#7a2c1c', '#682416', '#4a2a1c'); ORCP = P('#b0a088', '#c8b8a0', 0.72, 0.25); SPIKEI = P('#6c6c74', '#a0a0a8', 0.6, 0.25)

def flat_tree(k, x, y, h, r, bark=TRUNKF, leaf=LEAFF, lean=0.4, seed=0, drape=False):
    """A broad old marsh tree: a short thick trunk on spread roots, boughs held wide and leaf lying on them in flat shelves; `drape`
    hangs it down in curtains like a willow's."""
    top = (x + lean, y, h * 0.62); k.tube(spline([(x, y, -0.1), (x + lean * 0.2, y, h * 0.3), top], 3), [h * 0.11, h * 0.085, h * 0.075, h * 0.07, h * 0.07, h * 0.07, h * 0.08], bark, n=8)
    for i in range(5): a = i / 5 * math.tau + seed; k.tube([(x + math.cos(a) * h * 0.06, y + math.sin(a) * h * 0.06, h * 0.13), (x + math.cos(a) * h * 0.17, y + math.sin(a) * h * 0.17, h * 0.03), (x + math.cos(a) * h * 0.28, y + math.sin(a) * h * 0.28, -0.08)], [h * 0.06, h * 0.045, 0.03], bark, n=5)
    for i in range(6):
        a = i / 6 * math.tau + seed * 1.7; q = r * (0.55 + 0.12 * (i % 2)); z = h * (0.8 + 0.07 * ((i * 2) % 3)); c, s = math.cos(a), math.sin(a)
        k.tube([top, (top[0] + c * q * 0.55, y + s * q * 0.55, z - h * 0.1), (top[0] + c * q, y + s * q, z)], [h * 0.05, h * 0.035, h * 0.02], bark, n=5)
        k.ball(r * 0.52, (top[0] + c * q, y + s * q, z + h * 0.04), scale=(1.15, 1.0, 0.34), rot=(0, 0, math.degrees(a)), paint=leaf[i % 2], sub=2, jitter=r * 0.07)
        if drape:
            for j in range(4): b = a + (j - 1.5) * 0.3; R = q + r * 0.42; X, Y2 = top[0] + math.cos(b) * R, y + math.sin(b) * R; k.fin([(X, Y2, z + h * 0.04), (X + math.cos(b) * 0.2, Y2 + math.sin(b) * 0.2, z - h * 0.16), (X, Y2, z - h * (0.3 + 0.08 * (j % 2)))], [r * 0.3, r * 0.3, r * 0.06], [0.14, 0.12, 0.03], leaf[(i + j) % 2], side=(-math.sin(b), math.cos(b), 0), n=2)
    k.ball(r * 0.62, (top[0], y, h * 0.98), scale=(1.2, 1.15, 0.34), paint=leaf[1], sub=2, jitter=r * 0.07)

def palm(k, x, y, h, lean=0.6, seed=0.0, s=1.0):
    top = (x + lean, y - 0.1, h); k.tube(spline([(x, y, -0.1), (x + lean * 0.25, y, h * 0.5), top], 3), [0.36 * s, 0.27 * s, 0.24 * s, 0.22 * s, 0.2 * s, 0.2 * s, 0.24 * s], PALMT, n=7); k.ball(0.32 * s, (top[0], top[1], h + 0.05), paint=PALMT, sub=1)
    for i in range(9): a = i / 9 * math.tau + seed; c, q = math.cos(a), math.sin(a); L = (1.9 + 0.35 * (i % 2)) * s; up = 0.55 + 0.3 * (i % 2); k.fin([(top[0], top[1], h + 0.1), (top[0] + c * L * 0.45, top[1] + q * L * 0.45, h + up * s), (top[0] + c * L, top[1] + q * L, h + (up - 0.75) * s), (top[0] + c * L * 1.2, top[1] + q * L * 1.2, h - 0.75 * s)], [0.2 * s, 0.75 * s, 0.6 * s, 0.05], [0.05, 0.16 * s, 0.12 * s, 0.03], PALML[i % 2], side=(-q, c, 0), sharp=True, n=3)

def reeds(k, spots, paint=None):
    for x, y, h in spots: [k.tube([(x + math.cos(i * 2.4) * 0.09 * i, y + math.sin(i * 2.4) * 0.09 * i, 0), (x + math.cos(i * 2.4) * 0.14 * i, y + math.sin(i * 2.4) * 0.14 * i, h * (0.75 + 0.1 * (i * 5 % 4)))], [0.05, 0.02], paint or LEAFF[1], n=4) for i in range(6)]

def ridgetent(k, x, y, w, d, h, turn, cloth, pole=OLDWOOD, open_=True):
    """A plain ridge tent, its sides bellying, open at the front (-Y)."""
    m = k.mark(); N = 5
    for s in (-1, 1):
        g = [(s * w / 2 * (1 - j / N) ** 1.15 * (1 + 0.04 * (i % 2)), -d / 2 + d * i / 4, h * (j / N) * (1 - 0.05 * math.sin(i / 4 * math.pi))) for i in range(5) for j in range(N + 1)]; f = [[i * 6 + j, (i + 1) * 6 + j, (i + 1) * 6 + j + 1, i * 6 + j + 1] for i in range(4) for j in range(N)]
        k.mesh(g, f if s > 0 else [q[::-1] for q in f], cloth); k.mesh([(a - s * 0.06, b, c - 0.05) for a, b, c in g], [q[::-1] for q in f] if s > 0 else f, cloth)
    k.prism([(-w * 0.48, 0), (w * 0.48, 0), (0, h * 0.95)], d / 2 - 0.12, d / 2 - 0.04, cloth); k.prism([(-w * 0.3, 0), (w * 0.3, 0), (0, h * 0.8)], d / 2 - 0.2, d / 2 - 0.14, VOID) if open_ else None
    for e in (-1, 1): [k.tube([(s * w * 0.5, e * d / 2, -0.02), (0, e * d / 2, h), (-s * w * 0.06, e * d / 2, h * 1.14)], 0.07, pole, n=5) for s in (-1, 1)]
    k.tube([(0, -d / 2 - 0.15, h), (0, d / 2 + 0.15, h)], 0.07, pole, n=5); [k.tube([(s * w * 0.3, e * d * 0.4, h * 0.4), (s * w * 0.78, e * d * 0.5, 0)], 0.03, ROPEL, n=3) for s in (-1, 1) for e in (-1, 1)]
    k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))

def talramas():
    """Talramas: a Scourge necropolis brought down on the snow: the great slab lying canted and cracked across, bronze brow bands over
    ribbed green panels, its purple brick foundation burst and strewn, on ground stained dark red."""
    k = Town('lm_od_talramas', 1000, SCARSTONE); st = k.st; k.flowpool(0.4, -0.6, 7.4, 5.2, 4, BLOODY, SNOWP)
    def part(w, d, tiers, at, rot, half=0):
        m = k.mark(); z = 0; k.house(w, d, -0.6, 1.0, 3, nw=round(w / 0.9), nd=round(d / 0.9), corners=False); z = 1.0
        for t in range(tiers):
            W, D = w * (0.92 - 0.24 * t), d * (0.92 - 0.24 * t); k.box((W, D, 1.35), (0, 0, z), paint=NECG); k.box((W * 0.7, D * 1.01, 0.9), (0, 0, z + 0.2), paint=VOID)
            for s in (-1, 1): [k.tube([(x, s * (D / 2 + 0.03), z), (x + 0.12, s * (D / 2 + 0.16), z + 0.7), (x, s * (D / 2 + 0.02), z + 1.35)], [0.12, 0.09, 0.12], BONEP, n=5) for x in ((i + 0.5) / 6 * W - W / 2 for i in range(6))]; [k.tube([(s * (W / 2 + 0.03), y, z), (s * (W / 2 + 0.16), y, z + 0.7), (s * (W / 2 + 0.02), y, z + 1.35)], [0.12, 0.09, 0.12], BONEP, n=5) for y in ((i + 0.5) / 4 * D - D / 2 for i in range(4))]
            z += 1.3; k.box((W * 1.06, D * 1.08, 0.75), (0, 0, z), paint=NECB, taper=0.82); k.box((W * 1.1, D * 1.12, 0.16), (0, 0, z - 0.06), paint=BONEP); z += 0.72
        for sx in (-1, 1):
            for sy in (-1, 1): k.tube(spline([(sx * w * 0.36, sy * d * 0.36, z - 0.7), (sx * w * 0.42, sy * d * 0.42, z + 0.4), (sx * w * 0.36, sy * d * 0.38, z + 1.5)], 3), [0.36, 0.34, 0.32, 0.28, 0.2, 0.12, 0.03], NECG, n=6)
        k.ball(0.6, (0, -d * 0.3, z + 0.2), scale=(1, 0.9, 1), paint=BONEP, sub=2); [k.ball(0.17, (s * 0.24, -d * 0.3 - 0.5, z + 0.25), paint=VOID, sub=1) for s in (-1, 1)]; k.group(m, rot=rot); k.group(m, loc=at)
    part(6.4, 5.0, 2, (-1.4, 1.8, -0.4), (9, -13, 16)); part(4.2, 4.0, 1, (4.2, 0.6, -0.3), (-12, 16, -22))
    m = k.mark(); k.house(3.4, 2.0, 0, 1.0, 2, nw=4, nd=3, corners=False); k.box((3.6, 2.2, 0.5), (0, 0, 1.0), paint=NECB, taper=0.85); k.group(m, rot=(16, -10, -28)); k.group(m, loc=(-4.6, -2.8, -0.3))
    for i in range(26): a = i * 2.4; q = 1.2 + 0.34 * i ** 0.85; k.box((0.55 + 0.2 * (i % 3), 0.42, 0.12), (1.6 + math.cos(a) * q * 0.62, -3.2 + math.sin(a) * q * 0.36, 0.08 + 0.05 * (i % 4)), rot=(i * 17 % 30 - 15, i * 29 % 34 - 17, i * 47 % 180), paint=st.tones[i % 3])
    return k

def deathsstand():
    """Death's Stand: two hide tents by the shore, one hung open like a lean-to, a small fire, three leaning stones of an old ruin and a
    trodden black track through the snow."""
    k = Town('lm_od_deathsstand', 1001, DGREY); k.flowpool(0.4, -1.6, 5.4, 3.2, 3, DIRTY, SNOWP)
    ridgetent(k, 2.0, 1.4, 2.8, 3.0, 2.5, -12, TENTH); m = k.mark(); k.fin([(0, 0, 0.1), (0, 0.5, 1.2), (0, 1.1, 2.2)], [2.8, 2.7, 2.6], [0.07] * 3, TENTC, n=2); [k.tube([(s * 1.4, 1.15, 0), (s * 1.42, 1.1, 2.4)], 0.08, OLDWOOD, n=5) for s in (-1, 1)]; [k.tube([(s * 1.4, -0.1, 0), (s * 1.42, 1.3, 2.6)], 0.07, OLDWOOD, n=5) for s in (-1, 1)]; k.group(m, rot=(0, 0, 34)); k.group(m, loc=(-3.4, -0.8, 0))
    for x, y, h, r, t in ((-1.6, 4.2, 5.4, 0.95, 6), (0.2, 4.6, 4.2, 0.8, -7), (5.4, 1.0, 3.8, 0.85, 9)): m = k.mark(); k.lathe([(r, -0.3), (r * 0.95, h * 0.4), (r * 0.72, h * 0.8), (r * 0.36, h)], (0, 0, 0), 5, CRAGG, wob=lambda i, a, z: (a * (0.9 + 0.2 * ((i * 0.618) % 1)), z + 0.2 * math.sin(i * 2.1) * (z > 0))); [k.box((r * 2.0, r * 2.0, 0.2), (0, 0, h * q), rot=(4, -3, 0), paint=k.st.trim) for q in (0.34, 0.62)]; k.group(m, rot=(t * 0.4, t, 20)); k.group(m, loc=(x, y, 0))
    k.fire(-0.4, -1.4, 0.9); k.crate(3.9, -0.8, 0.6, 20); k.barrel(4.4, -1.6, 0.34); k.skull(-1.8, -2.8, 0.05, 0.24, 30); [k.ball(0.26, (x, y, 0.1), scale=(1.5, 1, 0.5), rot=(0, 0, t), paint=TENTH, sub=1) for x, y, t in ((-1.6, -0.6, 20), (0.8, -0.6, -30))]
    k.snowcap([(-5.4, 1.6, 0, 1.2), (4.4, 3.8, 0, 1.3), (-3.6, 3.6, 0, 1.1)]); return k

def helmsbed():
    """Helm's Bed Lake: a sheet of blue ice, a ragged hole of black-blue water in the middle with floes adrift in it, teal ice standing
    round the shore."""
    k = Town('lm_od_helmsbed', 1002, DGREY); Y = 0.6
    k.flowpool(0, Y, 7.0, 5.2, 3, ICEFLOOR, SNOWP); k.flowpool(0.2, Y + 0.2, 3.7, 2.4, 8, ICEHOLE, P('#a8c8dc', '#c8e0ee', 0.9, 0.1), 0.05); [k.floe(x, y, r) for x, y, r in ((-1.4, Y + 0.9, 0.45), (1.6, Y - 0.6, 0.55), (0.6, Y + 1.3, 0.35), (-0.9, Y - 0.8, 0.3))]
    for x, y, s in ((-5.4, Y + 1.6, 1.3), (-4.8, Y - 2.4, 0.9), (5.4, Y - 1.4, 1.2), (4.6, Y + 2.8, 1.5), (-1.6, Y + 4.3, 1.0), (1.8, Y - 3.8, 0.7)): [k.tube([(x + dx * s, y + dy * s, -0.1), (x + (dx * 1.7 + 0.1) * s, y + dy * 1.7 * s, h * s * 0.7), (x + dx * 2.0 * s, y + dy * 2.0 * s, h * s)], [0.3 * s, 0.34 * s, 0.03], ICETEAL, n=5) for dx, dy, h in ((0, 0, 1.5), (0.35, 0.1, 1.0), (-0.32, 0.15, 0.9), (0.05, -0.3, 0.7))]
    for pts in ([(-3.6, Y + 0.6), (-4.6, Y + 0.2), (-5.4, Y + 0.5)], [(3.7, Y + 0.9), (4.6, Y + 1.2), (5.2, Y + 0.8), (6.0, Y + 1.0)], [(0.6, Y - 2.4), (0.2, Y - 3.2), (0.7, Y - 4.0)], [(-1.6, Y + 2.5), (-2.4, Y + 3.4)]): k.tube([(x, y, 0.1) for x, y in pts], 0.05, SNOWP, n=4)
    k.snowcap([(-6.6, Y - 0.6, 0, 1.2), (6.8, Y + 0.6, 0, 1.2), (-3.2, Y + 4.4, 0, 1.2), (3.4, Y + 4.8, 0, 1.3), (-3.4, Y - 4.4, 0, 0.9), (4.2, Y - 3.8, 0, 0.9)]); return k

def crystalvein():
    """Crystalvein Mine: a cave mouth between blue-grey boulders, glowing blue within, vines hung over it from a great root, the
    miners' boxes, barrow and lamp-posts outside."""
    k = Town('lm_od_crystalvein', 1003, DGREY); Y = 2.0
    for x, y, r, h in ((-3.0, Y + 1.0, 2.3, 3.6), (3.0, Y + 1.0, 2.3, 3.8), (0, Y + 2.6, 3.2, 5.2), (-5.4, Y + 0.2, 1.6, 2.0), (5.2, Y + 0.2, 1.6, 2.2)): k.crag(x, y, r, h, CRAGB)
    k.prism([(-1.35, 0), (1.35, 0), (1.3, 1.5), (0.5, 2.3), (-0.6, 2.2), (-1.25, 1.4)], Y - 1.35, Y + 0.6, CAVEB); [k.crag(x, Y - 0.9, 0.75, h, CRAGB) for x, h in ((-1.8, 2.3), (1.8, 2.5))]; k.ball(1.1, (0, Y - 0.7, 2.75), scale=(1.9, 0.9, 0.6), paint=CRAGB, sub=2, jitter=0.16); [k.tube([(x, y, 0), (x + d * 0.7, y - 0.1, h * 0.7), (x + d, y - 0.1, h)], [0.16, 0.18, 0.02], ICETEAL if i % 2 else P('#7a6cc4', '#a89ce4', 0.7, 0.2), n=5) for i, (x, y, d, h) in enumerate(((-1.2, Y - 1.7, -0.3, 1.1), (1.3, Y - 1.7, 0.3, 1.3), (-0.7, Y - 1.6, 0.1, 0.7), (3.0, Y - 1.4, 0.3, 0.9)))]
    k.tube(spline([(-6.0, Y + 1.4, 3.6), (-3.0, Y + 0.6, 4.4), (0.4, Y + 0.4, 4.2), (3.4, Y + 0.8, 4.9), (6.0, Y + 1.8, 4.0)], 3), 0.26, TRUNKF, n=6); [k.tube([(x, Y + 0.3, z), (x + 0.15, Y - 0.3, z - L * 0.5), (x - 0.05, Y - 0.4, z - L)], [0.09, 0.07, 0.03], LEAFF[i % 2], n=4) for i, (x, z, L) in enumerate(((-2.4, 4.4, 2.2), (-1.4, 4.2, 1.3), (1.4, 4.3, 1.5), (2.4, 4.5, 2.4), (-3.6, 4.1, 1.8)))]; [k.ball(q, (x, y, z), scale=(1.4, 1, 0.5), paint=LEAFF[i % 2], sub=2, jitter=0.12) for i, (x, y, z, q) in enumerate(((-3.0, Y + 0.8, 3.8, 0.9), (2.8, Y + 0.9, 4.2, 1.0), (0.2, Y + 2.0, 5.2, 1.3)))]
    palm(k, 5.6, Y + 1.6, 4.6, -0.7, 0.3); k.crate(-3.2, -1.6, 0.75, 14); k.crate(-3.9, -0.8, 0.6, -20); k.crate(4.0, -1.4, 0.7, 30); k.barrel(3.2, -2.2, 0.36); k.cart(1.6, -2.6, 64); k.logs(-1.8, -3.0, 2, 2.0, 0.2, 14)
    [(k.box((0.2, 0.2, 1.5), (x, -0.9, 0), paint=TIMBER), k.box((0.34, 0.34, 0.3), (x, -0.9, 1.5), paint=LANTY)) for x in (-2.2, 2.4)]; return k

def golbolar():
    """Gol'Bolar Quarry: a cut in the snowy mountain floored in bare earth, tall ladders of boards leant all along the rock face, log
    revetments holding the banks, a line of track with a barrow and cut stone."""
    k = Town('lm_od_golbolar', 1004, DGREY); Y = 0.4; k.flowpool(0, Y - 0.6, 7.2, 4.6, 5, DIRTY, SNOWP)
    for i, (x, h) in enumerate(((-6.6, 4.2), (-4.4, 5.4), (-2.0, 5.0), (0.4, 5.8), (2.8, 5.2), (5.0, 5.6), (6.9, 4.2))): k.crag(x, Y + 4.4 + 0.5 * math.sin(i * 2), 1.8, h, CRAGS); k.ball(1.2, (x, Y + 4.6, h * 0.94), scale=(1.2, 1, 0.45), paint=SNOWP, sub=2, jitter=0.1)
    for i, (x, h, t) in enumerate(((-5.4, 3.4, 4), (-4.2, 3.8, -3), (-3.0, 3.6, 3), (-0.9, 3.0, -4), (0.4, 4.2, 2), (1.6, 3.9, -2), (3.6, 4.3, 4), (4.9, 3.8, -3))):
        m = k.mark(); [k.box((0.13, 0.12, h), (s * 0.44, 0, 0), paint=TIMBER) for s in (-1, 1)]; [k.box((1.05, 0.1, 0.24), (0, -0.09, 0.2 + j * 0.36), rot=(0, (j * 37 + i * 11) % 7 - 3, 0), paint=OLDWOOD) for j in range(int((h - 0.2) / 0.36))]; k.group(m, rot=(-14, t, 0)); k.group(m, loc=(x, Y + 2.0 - 0.1 * (i % 3), 0))
    for x, y, t, n in ((-5.0, Y - 3.0, 20, 5), (4.8, Y - 3.0, -24, 5)): m = k.mark(); [k.tube([(-1.3, 0, 0.16 + 0.3 * j), (1.3, 0, 0.16 + 0.3 * j)], 0.17, TIMBER, n=7) for j in range(n - 1)]; [k.box((0.24, 0.3, 1.5), (s * 1.35, -0.05, 0), paint=OLDWOOD) for s in (-1, 1)]; k.group(m, rot=(-6, 0, t)); k.group(m, loc=(x, y, 0))
    [k.box((9.0, 0.09, 0.1), (0, Y + 0.9 + s * 0.36, 0.14), rot=(0, 0, 0), paint=IRON) for s in (-1, 1)]; [k.box((0.2, 1.1, 0.08), (-4.3 + i * 0.66, Y + 0.9, 0.08), paint=TIMBER) for i in range(14)]
    m = k.mark(); k.box((1.3, 0.8, 0.6), (0, 0, 0.45), paint=IRON, taper=1.15); [k.cyl(0.2, 0.2, 0.08, (a * 0.42, b * 0.4, 0.3), rot=(90, 0, 0), n=8, paint=TIMBER) for a in (-1, 1) for b in (-1, 1)]; [k.rock(0.3, (x, y, 1.0), paint=CRAGG, sub=1) for x, y in ((-0.3, 0), (0.25, 0.1), (0, -0.1))]; k.group(m, loc=(1.4, Y + 0.9, 0))
    for x, y, s, t in ((-1.8, -1.6, 0.8, 12), (-0.9, -2.2, 0.7, -20), (-1.6, -2.6, 0.6, 40), (2.6, -1.8, 0.9, 25)): k.box((s * 1.3, s, s * 0.7), (x, y, 0), rot=(0, 0, t), paint=k.st.tones[1], bevel=0.05)
    k.logs(3.4, -0.6, 3, 1.8, 0.18, 10); k.barrel(-3.4, -0.6, 0.34); k.snowcap([(-6.8, Y - 1.2, 0, 1.2), (6.9, Y - 0.8, 0, 1.2), (0, -4.4, 0, 1.0)]); return k

def fentree(name, seed, pool=True, two=True, log=False):
    """The Wetlands: broad flat-headed trees over still green water, reeds round it; or by the marsh, with a great hollow log."""
    def f():
        k = Town(name, seed, DGREY)
        if pool: k.flowpool(-0.6, -1.4, 5.0, 2.7, seed, POOLG, MUDDY); reeds(k, ((-5.4, -2.4, 1.2), (-4.4, 0.8, 1.4), (3.6, -3.0, 1.1), (4.4, -0.8, 1.3), (-1.8, -4.4, 1.0), (1.4, 1.2, 1.2)))
        flat_tree(k, 0.8, 3.0, 7.4, 4.2, seed=0.3); flat_tree(k, -5.0, 3.6, 5.2, 2.7, lean=-0.4, seed=1.4) if two else None
        if log: m = k.mark(); k.tube([(0, -2.2, 0), (0, 0, 0.1), (0, 2.6, 0)], [1.05, 0.95, 0.9], TRUNKF, n=11); k.cyl(0.74, 0.74, 0.04, (0, -2.2, 0), rot=(90, 0, 0), n=11, paint=VOID); k.cyl(1.08, 1.06, 0.14, (0, -2.14, 0), rot=(90, 0, 0), n=11, paint=BEARD); k.cyl(0.8, 0.8, 0.05, (0, -2.25, 0), rot=(90, 0, 0), n=11, paint=VOID); k.ball(0.9, (0.2, 0.8, 0.85), scale=(0.9, 1.6, 0.3), paint=LEAFF[1], sub=2, jitter=0.08); k.group(m, rot=(0, 0, 38)); k.group(m, loc=(3.8, -1.2, 0.75))
        k.boulders([(5.6, 2.4, 0, 1.0, 0.8), (-3.0, 4.8, 0, 1.0, 0.8), (6.2, 0.8, 0, 0.6, 0.5)], CRAGG); return k
    return f

def bulwark():
    """The Bulwark: bundles of great black sharpened stakes driven slantwise across the road between sandbags, the Forsaken's dark
    banners and torches among them, two canvas tents and a fire behind."""
    k = Town('lm_od_bulwark', 1008, DGREY)
    for x, y, t in ((-5.8, -1.4, -16), (-2.9, -2.4, -6), (2.9, -2.4, 6), (5.8, -1.4, 16)):
        m = k.mark(); [k.tube([(dx, 0.5, -0.1), (dx * 1.25 + 0.05, -0.5, 0.95), (dx * 1.5 + 0.1, -1.6 - 0.2 * (i % 2), 1.9 + 0.3 * (i % 3))], [0.26, 0.24, 0.02], STAKEDW, n=6) for i, dx in enumerate((-0.8, -0.35, 0.1, 0.5, 0.95))]
        for j in range(3): [k.ball(0.36, (-0.9 + (i + 0.5 * (j % 2)) * 0.62, 0.15, 0.17 + 0.27 * j), scale=(1.05, 0.75, 0.52), paint=SACKC, sub=2, jitter=0.02) for i in range(4 - j)]
        k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    for s in (-1, 1): x = s * 1.5; k.tube([(x, -2.4, 0), (x, -2.4, 3.6)], 0.09, STAKEDW, n=6); k.box((1.2, 0.1, 0.1), (x, -2.4, 3.3), paint=STAKEDW); k.prism([(x - 0.5, 3.3), (x + 0.5, 3.3), (x + 0.48, 1.7), (x + 0.22, 1.35), (x, 1.65), (x - 0.24, 1.3), (x - 0.48, 1.7)], -2.5, -2.44, BANNERK); k.ball(0.2, (x, -2.53, 2.6), scale=(1, 0.3, 1.1), paint=BONEP, sub=1); k.box((0.18, 0.05, 0.16), (x, -2.55, 2.3), paint=BONEP)
    for x, y in ((-4.4, -2.4), (4.4, -2.4), (-1.0, 0.6)): k.tube([(x, y, 0), (x, y, 1.7)], 0.07, OLDWOOD, n=5); k.lathe([(0.1, 0), (0.17, 0.14), (0.04, 0.6)], (x, y, 1.7), 6, FIRE)
    ridgetent(k, -3.4, 2.8, 3.4, 4.0, 2.3, 24, TENTC); ridgetent(k, 3.6, 3.0, 3.4, 4.0, 2.3, -28, TENTC); k.fire(0.2, 1.6, 1.0); k.crate(-0.9, 3.6, 0.7, 12); k.crate(0.0, 4.0, 0.6, -14); k.barrel(0.8, 3.7, 0.36); return k

def nightcamp_():
    """Brightwood Grove: a hide tent pitched under two great dark oaks, its lantern-coloured skins lit from within, fire, bedrolls and
    a rough fence of poles."""
    k = Town('lm_od_brightwood', 1009, DGREY); DARKT = Paint('#34302c', top='#4a443c', dark=0.55, blotch=0.4, var='#2a2622', smooth=True); LD = [P('#1c2c24', '#2c4236', 0.5, 0.45, var='#16241e'), P('#24362a', '#364e3e', 0.5, 0.45, var='#1c2c22')]
    flat_tree(k, -4.4, 4.2, 8.4, 4.0, DARKT, LD, 0.3, 0.2); flat_tree(k, 5.0, 4.6, 7.6, 3.6, DARKT, LD, -0.4, 1.1)
    m = k.mark(); k.lathe([(1.9, 0), (1.7, 0.9), (1.0, 1.9), (0.3, 2.5)], (0, 0, 0), 9, TENTH, wob=lambda i, a, z: (a * (1.06 if i % 2 else 0.95), z)); [k.tube([(math.cos(a) * 1.98, math.sin(a) * 1.98, 0), (math.cos(a) * 1.78, math.sin(a) * 1.78, 0.95), (math.cos(a) * 1.05, math.sin(a) * 1.05, 2.0), (-math.cos(a) * 0.12, -math.sin(a) * 0.12, 2.95)], 0.06, OLDWOOD, n=4) for a in (i / 9 * math.tau + 0.05 for i in range(9))]; k.prism([(-0.5, 0), (0.5, 0), (0.42, 1.1), (0, 1.5), (-0.42, 1.1)], -1.92, -1.5, LANTY); k.group(m, loc=(0.4, 2.4, 0))
    k.fire(-0.4, -1.4, 1.1); k.fire(3.4, 0.0, 0.7)
    for x, y, t in ((-2.2, -1.6, 70), (0.8, -3.0, 10), (1.5, -1.2, -50)): k.tube([(x - math.cos(math.radians(t)) * 0.8, y - math.sin(math.radians(t)) * 0.8, 0.14), (x + math.cos(math.radians(t)) * 0.8, y + math.sin(math.radians(t)) * 0.8, 0.14)], [0.24, 0.2], TENTH, n=7, flat=(1.3, 0.6))
    k.fence([(-5.4, -0.4), (-4.2, -1.8), (-2.8, -2.8)]); k.logs(4.0, -1.8, 2, 2.4, 0.24, -24); k.crate(2.6, 1.6, 0.6, 16); return k

def ironbeard():
    """Ironbeard's Tomb: a small vault of carved blue-grey stone sunk under a grassy bank, an arch on clustered pillars, great willows
    trailing over it, broken plinths and leaning headstones down the slope."""
    k = Town('lm_od_ironbeard', 1010, BLUEST); st = k.st; Y = 2.0
    k.ball(3.4, (0.2, Y + 2.9, 0), scale=(1.3, 0.8, 0.78), paint=TURFY, sub=3, jitter=0.1); k.house(3.8, 2.4, 0, 2.6, 4, at=(0, Y + 0.4), nw=5, nd=3); k.box((4.3, 2.8, 0.34), (0, Y + 0.4, 2.55), paint=st.trim)
    k.prism([(-2.2, 2.85), (2.2, 2.85), (1.4, 3.5), (0.5, 4.0), (-0.5, 4.0), (-1.4, 3.5)], Y - 1.0, Y + 0.6, st.tones[2]); k.prism([(-2.35, 2.8), (-2.2, 2.8), (-0.5, 4.15), (0.5, 4.15), (2.2, 2.8), (2.35, 2.8), (0.6, 4.35), (-0.6, 4.35)], Y - 1.1, Y - 0.8, st.trim)
    k.prism([(math.cos(a) * 0.95, 1.35 + math.sin(a) * 0.9) for a in (math.pi * i / 10 for i in range(11))] + [(-0.95, 0), (0.95, 0)], Y - 0.95, Y - 0.78, VOID)
    for i in range(11): a = math.pi * i / 10; k.box((0.34, 0.34, 0.3), (math.cos(a) * 1.08, Y - 1.0, 1.35 + math.sin(a) * 1.04 - 0.15), rot=(0, 90 - math.degrees(a), 0), paint=st.trim)
    for s in (-1, 1):
        for d in (0, 0.36): x = s * (1.35 + d); k.cyl(0.17, 0.15, 2.1, (x, Y - 1.05, 0.3), n=8, paint=st.tones[2]); k.box((0.42, 0.42, 0.32), (x, Y - 1.05, 0), paint=st.foot); k.box((0.4, 0.4, 0.2), (x, Y - 1.05, 2.35), paint=st.trim)
        k.fin([(s * 2.6, Y - 0.6, 0), (s * 3.0, Y - 0.5, 1.4), (s * 2.7, Y - 0.4, 2.8)], [0.7, 0.6, 0.05], [0.4, 0.3, 0.05], st.tones[1], side=(1, 0, 0))
    [k.box((2.6 + 0.4 * i, 0.4, 0.13 * (3 - i)), (0, Y - 1.3 - 0.36 * i, 0), paint=st.foot) for i in range(3)]
    flat_tree(k, -4.6, Y + 1.6, 7.0, 3.0, leaf=LEAFW, lean=0.4, seed=0.5, drape=True); flat_tree(k, 4.8, Y + 2.0, 7.6, 3.2, leaf=LEAFW, lean=-0.4, seed=1.9, drape=True)
    for x, y, s, t in ((-2.6, -2.4, 0.8, 16), (3.4, -2.0, 0.9, -22), (1.8, -3.8, 0.7, 34)): k.box((s, s, 0.7 * s), (x, y, 0), rot=(4, -3, t), paint=st.tones[1], taper=0.92); k.box((s * 1.2, s * 1.2, 0.2), (x, y, 0.66 * s), rot=(4, -3, t), paint=st.trim)
    for x, y, t in ((-4.4, -1.6, 10), (-0.9, -3.4, -12), (4.9, -0.8, -8)): k.prism([(x - 0.4, 0), (x + 0.4, 0), (x + 0.42, 0.7), (x, 1.15), (x - 0.42, 0.7)], y - 0.1, y + 0.1, st.tones[0]); k.box((0.4, 0.06, 0.09), (x, y - 0.13, 0.6), paint=st.trim)
    return k

def stillwater():
    """A forest pond, black and quite still, reeds and red autumn weed on its bank, a fallen trunk across one end."""
    k = Town('lm_od_stillwater', 1011, DGREY); k.flowpool(0, 0.4, 6.2, 4.4, 2, POOLD, MUDDY); RW = P('#7a4428', '#9c6038', 0.55, 0.4)
    reeds(k, ((-5.6, -1.6, 1.5), (-4.6, -2.8, 1.2), (4.8, -2.4, 1.4), (5.9, 0.0, 1.3), (-6.2, 1.4, 1.2), (2.0, 4.8, 1.2))); reeds(k, ((-3.0, -4.2, 0.8), (-1.4, -4.5, 0.7), (2.4, -4.4, 0.9), (3.4, -3.8, 0.7)), RW)
    k.tube([(-5.8, 3.8, 0.4), (-2.0, 3.0, 0.42), (1.6, 2.2, 0.2)], [0.42, 0.36, 0.22], TRUNKF, n=8); [k.tube([(x, y, 0.4), (x + 0.5, y - 0.3, 1.2), (x + 0.6, y - 0.5, 1.7)], [0.14, 0.08, 0.02], TRUNKF, n=5) for x, y in ((-1.4, 2.8), (0.2, 2.5))]; [k.cyl(0.42, 0.42, 0.03, (x, y, 0.1), n=9, paint=LEAFF[1]) for x, y in ((2.6, -0.8), (3.2, -0.2), (-2.6, -1.2), (-3.2, 0.2), (1.8, -1.8))]; k.boulders([(5.0, 3.4, 0, 0.9, 0.7), (-6.4, -0.2, 0, 0.6, 0.5), (0.4, -4.3, 0, 0.5, 0.35)], CRAGG); return k

def elflake():
    """One of the Night Elves' lakes: open dark water with a stout landing of purplish boards run out over it on squared posts, small blue
    lanterns hung from crooked arms, wisps on the water."""
    k = Town('lm_od_elflake', 1012, DGREY); k.flowpool(0, 1.4, 7.0, 4.6, 6, POOLB, TURFY)
    [k.box((1.9, 0.42, 0.13), (0, -4.0 + i * 0.45, 0.82), rot=(0, 0, (i * 7 % 5) - 2), paint=PURPW if i % 4 else PURPD) for i in range(13)]; [k.box((0.42, 1.7, 0.13), (-1.7 + i * 0.44, 2.3, 0.84), rot=(0, 0, (i * 5 % 5) - 2), paint=PURPW) for i in range(9)]; [k.box((0.16, 6.4, 0.2), (s * 0.7, -1.2, 0.62), paint=PURPD) for s in (-1, 1)]
    for x, y in ((-1.05, -3.6), (1.05, -3.6), (-1.05, -1.0), (1.05, -1.0), (-1.9, 1.5), (1.9, 1.5), (-1.9, 3.1), (1.9, 3.1)): k.box((0.34, 0.34, 1.35), (x, y, -0.05), paint=PURPD); k.box((0.4, 0.4, 0.12), (x, y, 1.28), paint=PURPW, taper=0.7)
    for x, y, s in ((-1.05, -1.0, -1), (1.9, 3.1, 1), (-1.9, 3.1, -1)): k.tube(spline([(x, y, 1.3), (x, y, 2.3), (x + s * 0.4, y, 2.7), (x + s * 0.7, y, 2.45)], 3), 0.06, PURPD, n=5); k.ball(0.18, (x + s * 0.7, y, 2.1), scale=(1, 1, 1.2), paint=LANTB, sub=1); k.cyl(0.2, 0.03, 0.18, (x + s * 0.7, y, 2.28), n=6, paint=PURPD)
    [k.ball(0.12, (x, y, z), paint=LANTB, sub=1) for x, y, z in ((-4.2, 1.0, 1.0), (4.0, 2.6, 1.4), (3.2, -0.4, 0.8), (-3.0, 4.0, 1.2))]; [k.cyl(0.44, 0.44, 0.03, (x, y, 0.1), n=9, paint=LEAFF[0]) for x, y in ((-4.0, -0.4), (-4.6, 0.3), (4.6, 0.8), (3.8, 1.2))]
    reeds(k, ((-6.0, -1.0, 1.4), (-3.0, -2.8, 1.1), (3.2, -2.7, 1.2), (6.2, -0.6, 1.4))); k.boulders([(6.4, 3.8, 0, 1.2, 0.9), (-6.6, 3.6, 0, 1.1, 0.8), (5.0, 5.2, 0, 1.2, 1.0)], CRAGB); return k

def brokenfront():
    """The Broken Front: the ground where the Alliance and the Horde fell before the gate: a siege tank gutted and leaning in a crater,
    burst wagons, a catapult's arm, shields, swords and both sides' torn colours standing in frozen slush."""
    k = Town('lm_od_brokenfront', 1013, DGREY); k.flowpool(0, 0, 7.0, 4.8, 4, DIRTY, SNOWP); BLU, RD = P('#24407c', '#3c5c9c', 0.7, 0.3), P('#742018', '#983024', 0.7, 0.3); STL = P('#5c646e', '#8a929c', 0.6, 0.3)
    m = k.mark(); k.box((3.4, 2.4, 0.9), (0, 0, 0.5), paint=IRONB, taper=0.94); [k.box((3.7, 0.6, 0.9), (0, s * 1.25, 0.1), paint=STAKEDW) for s in (-1, 1)]; [k.cyl(0.4, 0.4, 0.12, (-1.3 + 0.87 * i, s * 1.58, 0.5), rot=(90, 0, 0), n=10, paint=STL) for i in range(4) for s in (-1, 1)]; k.drum(0.95, 0.85, 1.4, 2.2, 2, n=10); k.tube([(0.5, 0, 1.9), (2.4, 0, 2.2)], [0.26, 0.22], STAKEDW, n=8); [k.box((0.9, 0.7, 0.08), (x, y, 1.5), rot=(a, b, 0), paint=STL) for x, y, a, b in ((-1.1, 0.7, 30, 20), (-1.2, -0.6, -24, 34))]; k.group(m, rot=(10, -9, 28)); k.group(m, loc=(-2.4, 1.8, -0.1))
    m = k.mark(); [k.tube([(s * 0.8, -1.6, 0.4), (s * 0.7, 1.6, 0.5)], 0.17, OLDWOOD, n=6) for s in (-1, 1)]; [k.tube([(-1.1, y, 0.5), (1.1, y, 0.5)], 0.13, OLDWOOD, n=6) for y in (-1.3, 0, 1.3)]; k.tube([(0, 0.6, 0.5), (0.3, -0.6, 1.9), (0.9, -1.6, 2.5)], [0.18, 0.15, 0.1], OLDWOOD, n=6); k.cyl(0.62, 0.62, 0.16, (1.2, 1.2, 0), rot=(12, 4, 0), n=12, paint=TIMBER); k.cyl(0.62, 0.62, 0.16, (-1.0, -1.2, 0.5), rot=(0, 86, 0), n=12, paint=TIMBER); k.group(m, rot=(0, 7, -34)); k.group(m, loc=(3.6, 1.6, 0))
    for x, y, h, t, c in ((-5.2, -0.8, 3.2, 12, BLU), (0.8, 3.8, 3.6, -8, RD), (5.6, -1.2, 3.0, -14, RD), (-0.8, -1.4, 2.8, 9, BLU)): m = k.mark(); k.tube([(0, 0, 0), (0, 0, h)], 0.07, OLDWOOD, n=5); k.prism([(0.05, h - 0.1), (1.2, h - 0.2), (1.05, h - 0.75), (1.25, h - 1.0), (0.8, h - 1.2), (0.6, h - 0.95), (0.05, h - 1.25)], -0.03, 0.03, c); k.group(m, rot=(6, t, t * 2)); k.group(m, loc=(x, y, 0))
    for i in range(13): a = i * 2.4; q = 1.4 + 0.36 * i; x, y = math.cos(a) * q, -1.4 + math.sin(a) * q * 0.5; (k.tube([(x, y, -0.05), (x + 0.12, y + 0.1, 1.05)], [0.05, 0.07], STL, n=4), k.box((0.36, 0.08, 0.07), (x + 0.09, y + 0.07, 0.8), rot=(0, 6, i * 40), paint=IRON)) if i % 3 == 0 else k.cyl(0.42, 0.36, 0.1, (x, y, 0.08), rot=(i * 23 % 40 - 20, i * 31 % 30, 0), n=10, paint=(BLU, RD)[i % 2]) if i % 3 == 1 else k.skull(x, y, 0.02, 0.22, i * 50)
    k.snowcap([(-6.4, 2.6, 0, 1.2), (6.4, 3.4, 0, 1.2), (2.2, -4.0, 0, 1.0)]); k.boulders([(5.4, 4.4, 0, 1.0, 0.8), (-5.8, 3.8, 0, 1.0, 0.9)], CRAGS); return k

def deathsrise():
    """Death's Rise: a flagged terrace on the sea cliff: a great dish of black iron, winged and horned with dragons' necks, burning in the
    middle, two banded obelisks at its edge, tall torches and a low broken parapet."""
    k = Town('lm_od_deathsrise', 1014, DGREY); st = k.st; Y = 0.6
    k.cyl(6.6, 6.4, 0.3, (0, Y, 0), n=20, paint=st.foot); [k.box((1.15, 1.15, 0.1), (x, Y + y, 0.27), rot=(0, 0, 0), paint=st.tones[(ix * 7 + iy * 3) % 3]) for ix in range(-4, 5) for iy in range(-4, 5) for x, y in ((ix * 1.24, iy * 1.24),) if math.hypot(x, y) < 5.6]
    k.lathe([(1.5, 0), (1.0, 0.5), (1.3, 0.9), (2.3, 1.5), (2.2, 1.7), (1.6, 1.4)], (0, Y, 0.35), 12, IRONB); [k.lathe([(0.0, 0), (q, 0.1 * h), (q * 0.7, 0.5 * h), (0.0, h)], (x, Y + y, 1.6), 7, p) for x, y, q, h, p in ((0, 0, 0.7, 2.2, FIRE), (0.6, 0.2, 0.4, 1.3, FIRE), (-0.6, -0.1, 0.4, 1.4, FIRE), (0.1, -0.5, 0.3, 1.0, FIRE_Y))]
    for i in range(12): a = i / 12 * math.tau; c, s = math.cos(a), math.sin(a); k.fin([(c * 1.9, Y + s * 1.9, 0.4), (c * 2.9, Y + s * 2.9, 0.9), (c * 3.4, Y + s * 3.4, 0.5)], [0.7, 0.9, 0.3], [0.12, 0.12, 0.05], IRONB, side=(-s, c, 0))
    for a in (20, 160, 270): t = math.radians(a); c, s = math.cos(t), math.sin(t); k.tube(spline([(c * 2.0, Y + s * 2.0, 1.2), (c * 2.7, Y + s * 2.7, 2.1), (c * 2.3, Y + s * 2.3, 3.0), (c * 2.9, Y + s * 2.9, 3.4)], 3), [0.3, 0.28, 0.26, 0.24, 0.22, 0.2, 0.2, 0.2, 0.2, 0.14], IRONB, n=6); k.fin([(c * 2.6, Y + s * 2.6, 3.4), (c * 3.5, Y + s * 3.5, 3.2)], [0.36, 0.1], [0.34, 0.1], IRONB, side=(-s, c, 0)); k.fin([(c * 2.6, Y + s * 2.6, 3.5), (c * 2.2, Y + s * 2.2, 4.1)], [0.24, 0.02], [0.12, 0.02], IRONB, side=(-s, c, 0))
    for x in (-3.0, 3.0): y = Y + 5.4; k.box((1.9, 1.9, 2.4), (x, y, 0), paint=st.tones[1], taper=0.88); k.box((1.5, 1.5, 2.4), (x, y, 2.4), paint=st.tones[0], taper=0.86); k.box((1.6, 1.6, 0.5), (x, y, 4.6), paint=st.trim, taper=0.7); k.box((1.0, 1.0, 3.6), (x, y, 5.0), paint=st.tones[2], taper=0.6); [k.box((1.9 - 0.36 * (z > 3), 1.9 - 0.36 * (z > 3), 0.16), (x, y, z), paint=st.trim) for z in (2.3, 3.4)]
    for x, y in ((-5.4, Y + 1.6), (5.4, Y + 1.6), (-4.4, Y - 3.4), (4.4, Y - 3.4)): k.tube([(x, y, 0.2), (x, y, 2.6)], 0.09, IRONB, n=6); k.lathe([(0.12, 0), (0.34, 0.3), (0.3, 0.4)], (x, y, 2.5), 7, IRONB); k.lathe([(0.16, 0), (0.2, 0.2), (0.02, 0.8)], (x, y, 2.8), 6, FIRE)
    for i in range(9): a = math.radians(-20 + i * 27.5); k.box((1.6, 0.5, 0.9 if i % 3 else 0.5), (math.cos(a) * 6.3, Y + math.sin(a) * 6.0, 0.1), rot=(0, 0, math.degrees(a) + 90), paint=st.tones[i % 3]) if abs(i - 4) > 1 else None
    k.snowcap([(-5.8, -2.4, 0.05, 1.0), (5.8, -2.6, 0.05, 1.0)]); return k

def conflagration():
    """The Conflagration: cold blue fire roaring up between the ribs of a black iron wall and rolling out over cracked ice."""
    k = Town('lm_od_conflagration', 1015, DGREY); Y = 0.8; k.flowpool(0, Y - 1.4, 5.6, 3.4, 5, P('#4c9ccc', '#7cc4e4', 0.9, 0.2), ICEFLOOR)
    for i in range(13):
        a = math.radians(4 + i * 14.3); c, s = math.cos(a), math.sin(a); R = 5.6; h = 6.2 - 1.4 * abs(i - 6) / 6 - 0.5 * (i % 2); k.fin([(c * R, Y + s * R * 0.72, -0.1), (c * (R + 0.2), Y + s * (R + 0.2) * 0.72, h * 0.5), (c * (R - 0.4), Y + s * (R - 0.4) * 0.72, h)], [1.35, 1.0, 0.1], [0.5, 0.5, 0.1], IRONB, side=(-s, c, 0), sharp=True)
        if i % 2 == 0 and i != 6: r = R - 0.9; [k.fin([(c * r + dx, Y + s * r * 0.72, 0), (c * r * 0.98 + dx * 1.3, Y + s * r * 0.71, H * 0.45), (c * r * 1.03 + dx * 0.6, Y + s * r * 0.74, H)], [0.5 * w, 0.62 * w, 0.03], [0.4 * w, 0.42 * w, 0.03], p, side=(1, 0, 0), sharp=True) for dx, H, w, p in ((0, 4.2 - 0.3 * abs(i - 6) / 2, 1.0, FLAMEC), (0.42, 2.4, 0.7, FLAMEL), (-0.4, 1.9, 0.6, FLAMEC))]
    k.prism([(-1.0, 0), (1.0, 0), (1.0, 3.0), (0, 4.2), (-1.0, 3.0)], Y + 3.3, Y + 3.5, FLAMEC); [k.fin([(s * 1.2, Y + 3.2, 0), (s * 1.3, Y + 3.1, 2.8), (0, Y + 3.2, 4.8)], [0.4, 0.4, 0.2], [0.4, 0.4, 0.2], IRONB) for s in (-1, 1)]
    for x, y, h, w in ((-1.6, Y - 0.4, 1.7, 0.8), (1.8, Y + 0.2, 2.0, 0.9), (0.2, Y - 1.8, 1.2, 0.7), (-3.2, Y - 1.6, 1.3, 0.7), (3.4, Y - 1.8, 1.2, 0.6), (0, Y + 1.6, 2.4, 1.0)): k.lathe([(0.0, 0), (0.42 * w, 0.12 * h), (0.3 * w, 0.5 * h), (0.0, h)], (x, y, 0.05), 6, FLAMEC); k.lathe([(0.0, 0), (0.22 * w, 0.1 * h), (0.0, 0.62 * h)], (x + 0.12, y - 0.24 * w, 0.1), 6, FLAMEL)
    [k.cluster(x, y, 0, s, ICETEAL, 4, 0.5) for x, y, s in ((-5.0, -2.2, 0.7), (5.2, -2.0, 0.8))]; return k

def oasis(name='lm_od_oasis', seed=1016):
    """An oasis of the Barrens: a broad green pool under tall palms, turf and ferns round it, one great red-brown boulder with grass on
    its back."""
    k = Town(name, seed, DGREY); BR = Paint('#80553a', top='#a87c56', dark=0.55, blotch=0.35, var='#6c4630')
    k.flowpool(0.4, 0.2, 5.9, 3.7, 4, POOLG, TURFY); k.flowpool(0.4, 0.2, 5.6, 3.4, 4, POOLG, SANDY, 0.02)
    k.ball(1.9, (-4.4, -2.2, 0.1), scale=(1.3, 1, 0.75), paint=BR, sub=2, jitter=0.16); k.ball(1.35, (-4.4, -2.1, 0.9), scale=(1.35, 1.05, 0.5), paint=TURFY, sub=2, jitter=0.06); k.boulders([(5.8, 3.2, 0, 1.4, 1.1), (3.6, 4.8, 0, 0.9, 0.7)], BR)
    for i, (x, y, h, l) in enumerate(((-5.6, 1.4, 4.8, -0.5), (-3.4, 4.0, 5.8, 0.6), (0.4, 4.6, 6.4, -0.6), (4.6, 3.6, 5.6, 0.7), (6.6, 0.8, 4.6, 0.4), (4.8, -3.4, 3.8, 0.8), (-6.8, -0.8, 3.6, -0.4))): palm(k, x, y, h, l, i * 0.7, 1.1 if h > 5 else 0.95)
    for x, y, s in ((-2.6, -3.6, 0.8), (2.6, -3.8, 0.9), (6.0, -1.4, 0.8), (-6.2, 3.0, 0.9), (2.2, 4.4, 0.8)): [k.fin([(x, y, 0), (x + math.cos(a) * 0.6 * s, y + math.sin(a) * 0.6 * s, 0.7 * s), (x + math.cos(a) * 1.15 * s, y + math.sin(a) * 1.15 * s, 0.25 * s)], [0.12, 0.34 * s, 0.03], [0.05, 0.08, 0.02], PALML[i % 2], side=(-math.sin(a), math.cos(a), 0), n=3) for i, a in enumerate(j / 6 * math.tau + x for j in range(6))]
    reeds(k, ((-1.4, -3.6, 1.0), (3.9, -2.4, 1.0), (-4.0, 2.4, 1.1))); return k

def orcfarm():
    """Grol'dom Farm: a squat orc house of plaster and dark beams on a rubble foot, its red-tiled roof standing with iron spikes, and
    round pig pens fenced in tusk-like stakes over churned mud."""
    k = Town('lm_od_orcfarm', 1017, BLUEST); st = k.st; X, Y = 2.4, 2.4
    k.house(4.4, 3.6, 0, 1.2, 3, at=(X, Y), nw=5, nd=4); k.box((4.0, 3.2, 1.7), (X, Y, 1.2), paint=ORCP); [k.box((0.24, 0.24, 1.75), (X + a * 1.98, Y + b * 1.58, 1.2), paint=TIMBER) for a in (-1, 0, 1) for b in (-1, 1)]; [k.box((4.3, 0.2, 0.24), (X, Y + b * 1.62, z), paint=TIMBER) for b in (-1, 1) for z in (1.15, 2.75)]; [k.box((0.2, 3.5, 0.24), (X + a * 2.02, Y, z), paint=TIMBER) for a in (-1, 1) for z in (1.15, 2.75)]
    k.box((1.1, 0.2, 1.9), (X - 0.9, Y - 1.78, 0), paint=VOID); [k.box((0.22, 0.3, 2.0), (X - 0.9 + s * 0.64, Y - 1.82, 0), paint=TIMBER) for s in (-1, 1)]; k.box((1.7, 0.34, 0.26), (X - 0.9, Y - 1.82, 1.95), paint=TIMBER); k.box((0.7, 0.1, 0.6), (X + 1.0, Y - 1.64, 1.7), paint=VOID); [k.box((0.08, 0.14, 0.6), (X + 1.0 + d, Y - 1.68, 1.7), paint=TIMBER) for d in (-0.2, 0, 0.2)]
    k.hip(5.0, 4.2, 2.95, 1.3, ORCR, at=(X, Y), rows=4, curve=0.2, tip=0.25, over=0.35); k.box((1.7, 1.5, 0.3), (X, Y, 4.0), paint=TIMBER, taper=0.6); [k.tube([(X + a * 2.5, Y + b * 2.1, 3.0), (X + a * 2.7, Y + b * 2.3, 3.8), (X + a * 2.5, Y + b * 2.1, 4.5)], [0.2, 0.17, 0.02], SPIKEI, n=6) for a in (-1, 1) for b in (-1, 1)]; [k.tube([(X + d, Y - 2.2, 3.1), (X + d, Y - 2.35, 3.7), (X + d, Y - 2.2, 4.2)], [0.15, 0.12, 0.02], SPIKEI, n=6) for d in (-0.9, 0.9)]
    def pen(x, y, rx, ry, a0=-60, a1=235):
        sheet(k, [(x + math.cos(i / 16 * math.tau) * rx * 0.95, y + math.sin(i / 16 * math.tau) * ry * 0.95) for i in range(16)], 0.07, DIRTY); n = 17; ps = [(x + math.cos(t) * rx, y + math.sin(t) * ry) for t in (math.radians(a0 + (a1 - a0) * i / (n - 1)) for i in range(n))]
        for i, p in enumerate(ps): u = ((p[0] - x) / rx, (p[1] - y) / ry); k.tube([(p[0], p[1], -0.05), (p[0] + u[0] * 0.1, p[1] + u[1] * 0.1, 0.5), (p[0] - u[0] * 0.05, p[1] - u[1] * 0.05, 1.15 if i % 2 else 0.85)], [0.12, 0.11, 0.02], BONEP if i % 4 == 1 else OLDWOOD, n=5)
        [k.tube([(p[0], p[1], z), (q[0], q[1], z)], 0.05, OLDWOOD, n=4) for p, q in zip(ps, ps[1:]) for z in (0.3, 0.6)]
    pen(-3.4, 1.8, 2.7, 2.1); pen(-2.6, -2.8, 2.5, 1.5, -20, 290); k.box((1.6, 0.5, 0.36), (-3.4, 2.6, 0.02), rot=(0, 0, 12), paint=TIMBER); k.box((1.35, 0.3, 0.1), (-3.4, 2.6, 0.32), rot=(0, 0, 12), paint=SANDY)
    k.barrel(4.2, -0.6, 0.38); k.crate(3.2, -0.9, 0.65, 14); k.pots([(5.2, -0.4, 0.34), (0.6, 0.2, 0.3)]); [k.ball(0.32, (x, y, 0.24), scale=(1, 1, 0.8), paint=P('#a86c28', '#c88a3c', 0.7, 0.3), sub=2) for x, y in ((1.0, -3.0), (1.7, -2.6), (1.6, -3.4))]; k.boulders([(5.8, 4.2, 0, 1.0, 0.8)], Paint('#80553a', top='#a87c56', dark=0.55, blotch=0.35)); return k

def expedition():
    """The Expedition Armory: what's left of the Alliance's first camp: squat square towers of pale stone flared at the brow, one burst to
    a jagged shell, low curtain walls tumbled between them, a wrecked engine and black timbers in the red dust."""
    k = Town('lm_od_expedition', 1018, WHITEST); st = k.st
    def tower(x, y, w, h, t, broken=False):
        m = k.mark(); R = max(3, round(h / 0.6)); k.box((w * 1.2, w * 1.2, 0.5), (0, 0, 0), paint=st.foot, taper=0.95); k.house(w, w, 0.4, h, R, nw=3, nd=3)
        if not broken: k.box((w * 1.06, w * 1.06, 0.6), (0, 0, h), paint=st.tones[1], taper=1.22); k.box((w * 1.36, w * 1.36, 0.4), (0, 0, h + 0.6), paint=st.trim); k.box((w * 1.0, w * 1.0, 0.1), (0, 0, h + 0.96), paint=VOID); [k.box((0.18, 0.1, 0.6), (a, -w / 2 - 0.12, h * 0.55), paint=VOID) for a in (-w * 0.22, w * 0.22)]
        else: [k.box((w * 0.34, w * 0.34, q), (a * w * 0.33, b * w * 0.33, h - 0.1), rot=(a * 3, b * 4, 0), paint=st.tones[(i) % 3], taper=0.9) for i, (a, b, q) in enumerate(((-1, 1, 1.9), (0, 1, 1.2), (1, 1, 0.6), (-1, 0, 1.0), (-1, -1, 0.4)))]
        k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    tower(3.4, 1.8, 2.5, 3.0, -8); tower(6.2, 3.2, 1.9, 2.2, -14); tower(-0.4, 4.4, 2.0, 2.4, 6); tower(-4.6, 3.0, 2.4, 3.0, 14, True)
    for p, q, z in (((-3.4, 3.3), (-1.4, 4.2), 1.3), ((0.7, 4.0), (2.1, 2.6), 1.1), ((-6.6, 0.6), (-5.4, 1.9), 1.0), ((4.7, 2.2), (5.3, 2.7), 1.4)): k.wall(p, q, 0, z, 3, 3, thick=0.6)
    for i in range(15): a = i * 2.4; q = 0.6 + 0.5 * i ** 0.8; k.box((0.6, 0.45, 0.4), (-2.6 + math.cos(a) * q, 0.2 + math.sin(a) * q * 0.7, 0), rot=(i * 13 % 24 - 12, i * 17 % 20 - 10, i * 41), paint=st.tones[i % 3])
    m = k.mark(); k.box((1.7, 1.1, 0.5), (0, 0, 0.4), paint=STAKEDW); [k.cyl(0.45, 0.45, 0.14, (a * 0.7, b * 0.65, 0.42), rot=(90, 0, 0), n=10, paint=TIMBER_D) for a in (-1, 1) for b in (-1, 1)]; k.tube([(-0.6, 0, 0.8), (0.4, 0, 1.6), (1.4, 0, 1.9)], 0.13, STAKEDW, n=6); k.group(m, rot=(8, 10, 34)); k.group(m, loc=(1.4, -1.8, 0)); [k.tube([(x, y, -0.05), (x + d, y - 0.2, h)], [0.13, 0.02], STAKEDW, n=5) for x, y, d, h in ((-4.6, -2.0, 0.5, 1.7), (-4.0, -2.3, 0.3, 1.3), (4.6, -1.4, -0.4, 1.6), (5.2, -1.2, 0.3, 1.2))]
    return k

def amberstill():
    """Amberstill Ranch: the dwarves' long low stone house, its windows lit, and round a trodden yard the rams' split-rail paddock with
    troughs and hay in the snow."""
    k = Town('lm_od_amberstill', 1019, BLUEST); st = k.st; X, Y = 0.6, 3.6; SLATE = Roof('#5c6878', '#505c6c', '#6c7888'); k.flowpool(-0.2, -1.2, 6.2, 3.7, 3, DIRTY, SNOWP)
    k.house(7.4, 3.2, 0, 1.9, 3, at=(X, Y), nw=8, nd=3); k.box((7.9, 3.7, 0.26), (X, Y, 1.86), paint=st.trim); k.hip(7.7, 3.5, 2.1, 1.0, SLATE, at=(X, Y), rows=3, over=0.3); k.box((5.6, 1.5, 0.16), (X, Y + 0.1, 3.0), paint=SNOWP, taper=0.8); [k.box((0.5, 0.36, 2.2), (X + x, Y - 1.72, 0), paint=st.tones[2], taper=0.86) for x in (-3.6, -1.1, 1.1, 3.6)]
    k.prism([(X - 0.55, 0), (X + 0.55, 0), (X + 0.55, 1.2), (X + 0.3, 1.55), (X - 0.3, 1.55), (X - 0.55, 1.2)], Y - 1.8, Y - 1.5, TIMBER_D); [k.box((0.2, 0.4, 1.6), (X + a * 0.68, Y - 1.76, 0), paint=st.trim) for a in (-1, 1)]; k.box((1.7, 0.44, 0.24), (X, Y - 1.78, 1.56), paint=st.trim)
    for x in (-2.8, -1.95, 1.95, 2.8): k.box((0.56, 0.12, 0.62), (X + x, Y - 1.68, 0.85), paint=st.trim); k.box((0.42, 0.14, 0.48), (X + x, Y - 1.71, 0.92), paint=LANTY)
    k.house(0.9, 0.9, 1.8, 3.9, 3, at=(X + 2.4, Y + 0.6), nw=2, nd=2, corners=False); k.box((1.15, 1.15, 0.22), (X + 2.4, Y + 0.6, 3.86), paint=st.trim)
    R = [(math.cos(math.radians(a)) * 6.4 - 0.2, math.sin(math.radians(a)) * 3.9 - 1.0) for a in range(-64, 25, 11)]; L = [(-0.4 - (x + 0.2), y) for x, y in R]
    for run in (R, L):
        for x, y in run: k.tube([(x, y, -0.05), (x, y, 1.05)], 0.12, OLDWOOD, n=6); k.ball(0.14, (x, y, 1.06), scale=(1, 1, 0.5), paint=SNOWP, sub=1)
        [k.tube([(*p, z), (*q, z + 0.04)], 0.07, OLDWOOD, n=5) for p, q in zip(run, run[1:]) for z in (0.42, 0.82)]
    for x, y, t in ((-3.4, -1.0, 24), (3.2, 0.2, -16)): m = k.mark(); k.box((1.7, 0.62, 0.42), (0, 0, 0.12), paint=TIMBER, taper=1.12); k.box((1.55, 0.5, 0.06), (0, 0, 0.5), paint=P('#a88c4c', '#c4a864', 0.7, 0.35)); [k.box((0.14, 0.7, 0.2), (a * 0.6, 0, 0), paint=OLDWOOD) for a in (-1, 1)]; k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    for x, y, z in ((-4.4, 1.0, 0), (-3.6, 1.3, 0), (-4.0, 1.15, 0.62)): k.box((0.9, 0.62, 0.6), (x, y, z), rot=(0, 0, 12), paint=P('#a88c4c', '#c4a864', 0.6, 0.45), bevel=0.06)
    k.barrel(4.6, 2.0, 0.36); k.snowcap([(-5.6, 3.4, 0, 1.4), (6.2, 3.8, 0, 1.3), (-6.8, -2.6, 0, 1.0), (6.6, -2.8, 0, 1.0)]); return k

def frostsaber():
    """Frostsaber Rock: one vast slab of dark rock thrust up out of the snow aslant, its overhang fringed with icicles like a jaw, snow
    along its back, the cats' bones in the hollow beneath."""
    k = Town('lm_od_frostsaber', 1020, DGREY); RK = Paint('#4c4858', top='#6a667a', dark=0.45, blotch=0.4, var='#403c4c'); m = k.mark()
    path = spline([(-6.6, 1.6, -0.6), (-3.4, 1.4, 1.5), (0.4, 1.1, 3.6), (3.4, 0.7, 5.2), (5.0, 0.4, 5.6)], 3); n = len(path)
    k.tube(path, [1.9 - 0.2 * abs(i / (n - 1) - 0.45) * 4 + 0.12 * (i % 2) for i in range(n - 1)] + [0.9], RK, n=9, flat=(1.5, 0.8))
    k.crag(-0.8, 2.6, 2.2, 2.7, RK); k.crag(1.8, 3.0, 2.0, 3.2, RK); k.crag(-3.6, 2.6, 1.9, 1.5, RK); k.crag(3.6, 3.2, 1.4, 1.7, RK)
    [k.fin([(path[i][0] - 0.3, path[i][1], path[i][2] + 1.12), (path[i + 1][0] + 0.3, path[i + 1][1], path[i + 1][2] + 1.12)], [2.3, 2.2], [0.5, 0.5], SNOWP, side=(0, 1, 0), n=1) for i in range(1, n - 3)]
    for i in range(12): t = i / 11; x, y = 1.0 + 4.6 * t, -0.9 + 0.3 * math.sin(i * 2) + 0.5 * t; z = 3.0 + 2.1 * t; L = 0.9 + 0.55 * ((i * 5) % 3); k.tube([(x, y, z), (x + 0.04, y - 0.05, z - L * 0.5), (x, y, z - L)], [0.24, 0.15, 0.02], P('#a8bcdc', '#d4e2f4', 0.7, 0.15), n=5)
    for i, (x, y, z, L) in enumerate(((5.0, -0.5, 5.2, 1.5), (5.3, 0.2, 5.2, 1.1), (5.1, 0.9, 5.0, 1.5))): k.tube([(x, y, z), (x, y, z - L)], [0.24, 0.02], P('#a8bcdc', '#d4e2f4', 0.7, 0.15), n=5)
    [k.tube([(-2.6 + i * 1.15, 0.5 - 0.1 * i, 0.4 + 0.5 * i), (-1.9 + i * 1.15, -0.2, 1.0 + 0.62 * i), (-1.0 + i * 1.15, -0.2, 1.6 + 0.62 * i)], [0.2, 0.26, 0.1], P('#383444', '#4c4858', 0.5, 0.35), n=5) for i in range(4)]
    [k.tube([(x, y, 0.08), (x + 0.5, y + 0.2, 0.3), (x + 1.0, y + 0.1, 0.08)], [0.07, 0.06, 0.05], BONEP, n=5) for x, y in ((2.0, -1.4), (3.2, -0.8), (1.4, -2.2))]; k.skull(3.0, -1.9, 0.06, 0.28, 24)
    k.boulders([(5.6, -1.8, 0, 0.8, 0.7), (-5.2, -1.0, 0, 0.9, 0.6)], RK); k.snowcap([(-5.4, 0.4, 0, 1.7), (-2.6, -0.8, 0, 1.1), (4.6, 1.6, 0, 1.3), (6.2, 2.6, 0, 1.2), (0.2, -3.0, 0, 0.8)]); return k

DEADB = P('#54503e', '#726c54', 0.5, 0.45, var='#444032'); DEADT = Roof('#605a48', '#524c3c', '#3c382c'); DEADPL = P('#7e8068', '#96987e', 0.6, 0.5, var='#6a6c56')
def deadtown(name, seed, tower):
    """A town the plague emptied: tall timbered houses rotted grey-green, roofs stripped to their rafters, boards sprung from the walls,
    either side of a cobbled street, with a green lamp; at Corin's Crossing the town hall's clock tower at the end."""
    def f():
        k = Town(name, seed, Stone('#6c6a5c', '#605e52', '#78766a', '#86846e', '#4c4a40', '#302e28')); st = k.st
        sheet(k, [(-1.4, 5.0), (1.5, 5.0), (1.9, 1.0), (1.4, -2.0), (2.0, -5.0), (-1.6, -5.0), (-1.9, -1.6), (-1.5, 1.4)], 0.05, st.foot); [k.box((0.56, 0.44, 0.1), ((c - 2 + 0.5 * (r % 2)) * 0.68 + 0.12 * math.sin(r * 1.1), -4.6 + r * 0.6, 0.03), rot=(0, 0, (r * 31 + c * 17) % 24 - 12), paint=st.tones[(r + c * 2) % 3]) for r in range(16) for c in range(5) if (r * 5 + c * 3) % 7]
        def house(x, y, t, w, d, lean, hole):
            m = k.mark(); k.house(w, d, 0, 0.7, 1, nw=5, nd=4); k.box((w * 0.94, d * 0.94, 1.9), (0, 0, 0.7), paint=DEADPL); k.box((w * 1.06, d * 1.06, 1.8), (0, 0, 2.6), paint=DEADPL)
            for z, e in ((0.65, 0.94), (2.5, 1.07), (4.3, 1.08)): [k.box((w * e + 0.1, 0.2, 0.24), (0, s * d * e / 2, z), paint=DEADB) for s in (-1, 1)]; [k.box((0.2, d * e + 0.1, 0.24), (s * w * e / 2, 0, z), paint=DEADB) for s in (-1, 1)]
            for s in (-1, 1): [k.box((0.18, 0.16, 1.9), (q * w * 0.46, s * d * 0.475, 0.7), rot=(0, (i % 3 - 1) * 3, 0), paint=DEADB) for i, q in enumerate((-1, -0.4, 0.4, 1))]; [k.box((0.18, 0.16, 1.8), (q * w * 0.52, s * d * 0.535, 2.6), rot=(0, (i % 3 - 1) * 5, 0), paint=DEADB) for i, q in enumerate((-1, -0.35, 0.35, 1))]
            for i in range(9): k.box((w * 0.3, 0.08, 0.2), (((i * 5) % 7 - 3) * w * 0.13, -d * (0.5 if i % 2 else 0.55), 1.1 + (i % 2) * 1.8 + 0.26 * (i % 5)), rot=(0, (i * 23) % 30 - 15, 0), paint=DEADB)
            k.box((0.95, 0.14, 1.6), (-w * 0.16, -d * 0.475, 0.1), paint=VOID); [k.box((0.62, 0.14, 0.8), (q * w, -d * 0.535, 3.1), paint=VOID) for q in (-0.22, 0.2)]; [k.box((0.14, 0.6, 0.8), (s * w * 0.535, 0, 3.1), paint=VOID) for s in (-1, 1)]
            Z, H = 4.4, 1.9
            for i in range(8): y0 = -d * 0.6 + i * d * 1.2 / 7; [k.tube([(s * w * 0.62, y0, Z - 0.1), (0, y0, Z + H + 0.1 * (i % 2))], 0.09, DEADB, n=4) for s in (-1, 1)]
            k.tube([(0, -d * 0.62, Z + H), (0, 0, Z + H - 0.16), (0, d * 0.62, Z + H)], 0.12, DEADB, n=5)
            for s in (-1, 1):
                for r in range(5):
                    for c in range(6):
                        if (r * 7 + c * 3 + (s > 0) * 2) % hole == 0 or (r > 2 and c > 3 and s > 0): continue
                        u = (r + 0.5) / 5; k.box((w * 0.62 / 5 * 1.28, d * 1.24 / 6 * 1.06, 0.1), (s * w * 0.64 * (1 - u), -d * 0.62 + (c + 0.5) * d * 1.24 / 6, Z + H * u + 0.02), rot=((c * 13 + r * 7) % 9 - 4, s * math.degrees(math.atan2(H, w * 0.64)), 0), paint=DEADT.rows[(r + c) % 2])
            for e in (-1, 1): k.prism([(-w * 0.52, Z), (w * 0.52, Z), (0.2, Z + H - 0.3), (-0.2, Z + H - 0.3)], e * d * 0.5 - 0.06, e * d * 0.5 + 0.06, DEADPL)
            k.group(m, rot=(lean, lean * 0.6, t)); k.group(m, loc=(x, y, 0))
        house(-4.6, 1.2, 38, 3.5, 3.5, 2, 5); house(4.7, 0.6, -36, 3.3, 3.3, -2, 4)
        if tower:
            X, Y = 0.2, 5.4; k.house(2.4, 2.4, 0, 5.2, 8, at=(X, Y), nw=3, nd=3); k.box((3.0, 3.0, 0.3), (X, Y, 5.2), paint=DEADB); k.box((2.7, 2.7, 1.5), (X, Y, 5.5), paint=DEADPL); [k.box((0.2, 0.2, 1.5), (X + a * 1.32, Y + b * 1.32, 5.5), paint=DEADB) for a in (-1, 1) for b in (-1, 1)]; k.box((1.1, 0.16, 1.0), (X, Y - 1.36, 5.75), paint=VOID); k.hip(3.3, 3.3, 7.0, 1.7, DEADT, at=(X, Y), rows=4, curve=0.2, over=0.25); k.box((1.0, 0.2, 1.7), (X, Y - 1.24, 0), paint=VOID)
        else: house(0.3, 5.6, 4, 3.4, 2.8, 1, 5)
        k.tube([(2.3, -2.2, 0), (2.3, -2.2, 2.2), (2.2, -2.4, 2.5)], 0.08, IRONB, n=6); k.box((0.34, 0.34, 0.46), (2.2, -2.5, 2.0), paint=Paint('#8cff9c', dark=1.0, glow=('#38b050', 0.4))); k.box((0.46, 0.46, 0.1), (2.2, -2.5, 2.45), paint=IRONB); k.cart(-2.8, -3.2, 40); deadtree(k, 6.6, -2.2, 3.4, DEADB); k.barrel(3.6, -3.0, 0.36); k.logs(-5.4, -2.4, 2, 1.8, 0.16, -30); return k
    return f

DRAKK = Stone('#5c6a68', '#50605e', '#687674', '#7a8682', '#404a48', '#262e2c'); ARGB = P('#c8ccd8', '#e2e6ee', 0.72, 0.2); ARGT = P('#9c6e3e', '#bc8c56', 0.6, 0.3, var='#885e34')
def lightsbreach():
    """Light's Breach: the Argent Crusade's row of tan tents drawn up under a carved Drakkari wall, stakes and a rail before it, torches,
    and the Crusade's white pennant."""
    k = Town('lm_od_lightsbreach', 1021, DRAKK); st = k.st; Y = 5.2; k.wall((-7.2, Y), (7.2, Y), 0, 3.4, 5, 14, thick=1.1); k.box((14.8, 1.5, 0.4), (0, Y, 3.4), paint=st.trim); k.house(4.2, 1.8, 0, 4.9, 7, at=(0, Y), nw=5, nd=2); k.box((4.9, 2.3, 0.5), (0, Y, 4.9), paint=st.trim); k.box((3.6, 1.9, 0.45), (0, Y, 5.4), paint=st.tones[1]); k.box((1.9, 0.3, 2.9), (0, Y - 0.9, 0), paint=P('#5c3a34', '#745048', 0.6, 0.4)); [k.box((0.42, 0.5, 3.3), (s * 1.2, Y - 0.9, 0), paint=st.trim) for s in (-1, 1)]; k.box((3.1, 0.5, 0.45), (0, Y - 0.9, 3.0), paint=st.trim)
    for x in (-5.4, -3.4, 3.4, 5.4): [k.box((1.3 - 0.4 * j, 0.16, 0.16), (x, Y - 0.6, 1.4 + 0.42 * j), paint=st.trim) for j in range(3)]; [k.box((0.16, 0.16, 0.95), (x + s * 0.6, Y - 0.6, 1.4), paint=st.trim) for s in (-1, 1)]
    for x, y, t, w in ((-5.2, 2.2, 14, 2.6), (-2.2, 2.7, 4, 2.4), (2.4, 2.7, -6, 2.4), (5.3, 2.0, -18, 2.6)): ridgetent(k, x, y, w, 2.8, 1.9, t, ARGT)
    k.tube([(0.2, 0.2, 0), (0.2, 0.2, 4.0)], 0.09, OLDWOOD, n=6); k.box((1.3, 0.1, 0.1), (0.2, 0.2, 3.7), paint=OLDWOOD); k.prism([(-0.32, 3.7), (0.72, 3.7), (0.7, 1.5), (0.45, 1.1), (0.2, 1.5), (-0.05, 1.1), (-0.3, 1.5)], 0.08, 0.14, ARGB); k.ball(0.26, (0.2, 0.06, 2.8), scale=(1, 0.2, 1), paint=P('#c8a040', '#e4c468', 0.7, 0.2), sub=2)
    for x, y in ((-3.6, -0.6), (3.8, -0.6)): k.tube([(x, y, 0), (x, y, 1.6)], 0.07, OLDWOOD, n=5); k.lathe([(0.1, 0), (0.18, 0.14), (0.04, 0.6)], (x, y, 1.6), 6, FIRE)
    k.fence([(-6.6, -1.4), (-5.2, -2.0), (-3.8, -2.4)]); k.fence([(6.6, -1.4), (5.2, -2.0), (3.8, -2.4)]); [k.tube([(x, y, -0.05), (x + 0.1, y - 0.35, 1.15)], [0.1, 0.02], OLDWOOD, n=5) for x, y in ((-2.8, -2.4), (-2.1, -2.6), (2.1, -2.6), (2.8, -2.4))]; k.crate(-0.9, 1.6, 0.6, 12); k.crate(1.4, 1.4, 0.7, -16); k.barrel(-1.7, 1.2, 0.34); return k

def aeriepeak():
    """Aerie Peak: a mountain crag the Wildhammers carved into a great gryphon, its hooked beak and brow over folded wings, talons on a
    ledge with their stone doors and stair at its foot, lamps lit, nests on the shoulders."""
    k = Town('lm_od_aeriepeak', 1022, DGREY); RK = Paint('#746c5c', top='#968c78', dark=0.42, blotch=0.4, var='#645c4e'); FT = Paint('#80786a', top='#a49a86', dark=0.5, blotch=0.35, var='#706858'); BR = Paint('#7c5638', top='#9a7450', dark=0.5, blotch=0.4, var='#6a482e'); st = k.st; Y = 2.6
    for x, y, r, h in ((-4.6, Y + 0.4, 2.4, 2.8), (4.6, Y + 0.4, 2.4, 3.0), (-2.4, Y + 1.8, 2.6, 3.2), (2.6, Y + 1.8, 2.6, 3.4), (6.4, Y - 0.8, 1.5, 1.6), (-6.4, Y - 0.8, 1.5, 1.7)): k.crag(x, y, r, h, BR)
    k.lathe([(2.7, 0), (2.5, 1.6), (2.1, 3.0), (1.75, 4.2), (1.5, 5.0)], (0, Y + 0.8, 0), 10, RK, wob=lambda i, a, z: (a * (1.0 + 0.07 * math.sin(i * 2.4 + z)), z))
    for s in (-1, 1):
        for j in range(5): k.fin([(s * (1.0 + 0.24 * j), Y - 0.9 + 0.36 * j, 4.6 - 0.2 * j), (s * (1.9 + 0.22 * j), Y - 1.1 + 0.4 * j, 3.2 - 0.12 * j), (s * (1.5 + 0.3 * j), Y - 1.2 + 0.45 * j, 1.5 + 0.1 * j)], [0.9, 1.15, 0.25], [0.35, 0.4, 0.12], FT if j % 2 else RK, side=(s * 0.55, 0.85, 0), n=3)
    [k.fin([(x, Y - 1.35 + 0.1 * abs(x), z + 0.7), (x, Y - 1.62 + 0.1 * abs(x), z)], [0.75, 0.3], [0.2, 0.1], FT if (i % 2) else RK, side=(1, 0, 0), n=2) for i, (x, z) in enumerate((x + (0.4 if r % 2 else 0), 2.0 + r * 0.62) for r in range(4) for x in (-0.8, 0.0, 0.8))]
    H = 5.5; k.ball(1.75, (0, Y + 0.2, H), scale=(1.0, 1.15, 0.95), paint=RK, sub=2, jitter=0.07); k.tube(spline([(0, Y - 1.1, H + 0.35), (0, Y - 2.5, H + 0.35), (0, Y - 3.3, H - 0.4), (0, Y - 3.25, H - 1.35)], 3), [1.05, 1.0, 0.95, 0.88, 0.8, 0.72, 0.6, 0.42, 0.24, 0.05], FT, n=8); k.tube([(0, Y - 1.2, H - 0.7), (0, Y - 2.4, H - 0.8), (0, Y - 2.8, H - 0.95)], [0.7, 0.42, 0.06], FT, n=7)
    for s in (-1, 1): k.fin([(s * 0.35, Y - 1.95, H + 0.75), (s * 1.0, Y - 1.35, H + 1.15), (s * 1.5, Y + 0.3, H + 1.2), (s * 1.55, Y + 1.5, H + 1.25)], [0.3, 0.6, 0.55, 0.05], [0.4, 0.5, 0.4, 0.05], RK, side=(0, 0, 1), n=3); k.ball(0.3, (s * 1.12, Y - 1.2, H + 0.45), scale=(0.7, 1.1, 0.8), paint=VOID, sub=2); [k.fin([(s * (1.2 - 0.1 * j), Y + 0.4 + 0.4 * j, H + 0.9 - 0.7 * j), (s * (1.75 + 0.04 * j), Y + 1.1 + 0.3 * j, H - 0.2 - 0.7 * j)], [0.8, 0.1], [0.3, 0.08], FT, side=(0, 0.5, 0.86), n=2) for j in range(3)]
    k.box((5.4, 1.9, 0.5), (0, Y - 1.9, 1.35), paint=st.trim); k.house(5.0, 1.7, 0, 1.35, 2, at=(0, Y - 1.9), nw=6, nd=2)
    for s in (-1, 1): [k.tube([(s * 1.15 + d, Y - 1.4, 2.5), (s * 1.15 + d * 1.5, Y - 2.4, 2.2), (s * 1.15 + d * 1.6, Y - 2.95, 1.6)], [0.36, 0.28, 0.05], FT, n=6) for d in (-0.45, 0, 0.45)]; k.box((0.6, 0.6, 2.5), (s * 2.3, Y - 2.9, 0), paint=st.tones[1], taper=0.9); k.box((0.84, 0.84, 0.24), (s * 2.3, Y - 2.9, 2.5), paint=st.trim); k.box((0.36, 0.36, 0.42), (s * 2.3, Y - 2.9, 2.74), paint=LANTY); k.box((0.56, 0.56, 0.14), (s * 2.3, Y - 2.9, 3.16), paint=st.trim)
    k.prism([(-0.6, 0), (0.6, 0), (0.6, 0.85), (0.3, 1.2), (-0.3, 1.2), (-0.6, 0.85)], Y - 2.86, Y - 2.6, VOID); [k.box((2.6 - 0.1 * i, 0.42, 0.16 * (3 - i)), (0, Y - 3.1 - 0.4 * i, 0), paint=st.foot) for i in range(3)]
    for x, y, z in ((-4.4, Y - 0.6, 2.7), (4.6, Y - 0.6, 2.9)): [k.tube([(x + math.cos(a) * 0.85, y + math.sin(a) * 0.7, z + 0.1 * j), (x + math.cos(a + 0.7) * 0.9, y + math.sin(a + 0.7) * 0.75, z + 0.1 * j + 0.08), (x + math.cos(a + 1.4) * 0.82, y + math.sin(a + 1.4) * 0.7, z + 0.12 * j)], 0.09, OLDWOOD, n=4) for j in range(3) for a in (i / 5 * math.tau + j for i in range(5))]; [k.ball(0.24, (x + d, y - 0.05, z + 0.24), scale=(0.8, 0.8, 1.1), paint=ARGB, sub=2) for d in (-0.26, 0.24)]
    k.boulders([(-4.6, -2.4, 0, 0.8, 0.6), (5.0, -2.2, 0, 0.9, 0.7)], BR); return k

ALL = {'talramas': talramas, 'deathsstand': deathsstand, 'helmsbed': helmsbed, 'crystalvein': crystalvein, 'golbolar': golbolar, 'fenpool': fentree('lm_od_fenpool', 1005), 'fentree': fentree('lm_od_fentree', 1006, two=False), 'fenlog': fentree('lm_od_fenlog', 1007, pool=False, log=True), 'bulwark': bulwark, 'brightwood': nightcamp_, 'ironbeard': ironbeard, 'stillwater': stillwater, 'elflake': elflake, 'brokenfront': brokenfront, 'deathsrise': deathsrise, 'conflagration': conflagration, 'oasis': oasis, 'orcfarm': orcfarm, 'expedition': expedition, 'amberstill': amberstill, 'frostsaber': frostsaber, 'corins': deadtown('lm_od_corins', 1023, True), 'terrordale': deadtown('lm_od_terrordale', 1024, False), 'lightsbreach': lightsbreach, 'aeriepeak': aeriepeak}
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
