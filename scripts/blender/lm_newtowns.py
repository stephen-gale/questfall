# The towns of the lands round Silvermoon and of the draenei's isles, from their WoW pictures (docs/horde-towns.md): Falconwing Square's
# cream court, red windows and long red banners; Tranquillien, the same people's, blue-grey under olive-gold domes; Azure Watch, made of
# the Exodar's hull and navy cloth round a violet crystal; Blood Watch under its leaning hull tower and red crystal. And the blood
# elves' silk tents, for their scouts on the isles. Pieces of src/engine/pactTowns.ts's kits, `lm_pt_<id>`.
#
#   python scripts/blender/lm_newtowns.py <out dir> [name ...]
from lm_bloodmyst import *
from quelkit import *
OLIVE = Look(P('#7c8a90', '#a4b2b4', 0.64, 0.26, var='#6c7a82'), P('#6c5a24', '#94803a', 0.62, 0.3, var='#5a4a1e'), P('#a88e3c', '#c8ae58', 0.7, 0.2), trim=P('#7c6a30', '#a08c48', 0.64, 0.28), gold=P('#b0983c', '#d4bc60', 0.7, 0.2), glass=lit('#f0506c', '#c02848', 0.34), curl=P('#54606a', '#6e7a82'), foot=P('#66727c', '#808c96', 0.64, 0.28), ivy=IVY, door=VIOLETP)
BLUEDOOR = lit('#4058e8', '#2434b0', 0.36, top='#7088ff'); REDGL = lit('#f03040', '#b01424', 0.36); SILK = P('#9c1e1a', '#c83c2c', 0.66, 0.22, var='#821814'); ROSECR = Paint('#d84060', top='#ff98a8', dark=0.7, blotch=0.15, glow=('#c02040', 0.28))
VCR = lit('#b478ff', '#7c3ce0', 0.4, top='#e0bcff')

def swag(k, x, y, z, w, h, cloth=REDGL, gold=GO):
    """One of the tall red banners let into a tower."""
    k.prism([(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + h * 0.88), (x, z + h), (x - w / 2, z + h * 0.88)], y - 0.05, y + 0.12, gold); k.prism([(x - w * 0.38, z + 0.14), (x, z - 0.14 + 0.1), (x + w * 0.38, z + 0.14), (x + w * 0.38, z + h * 0.84), (x, z + h * 0.94), (x - w * 0.38, z + h * 0.84)], y - 0.12, y, cloth)
    for i in range(3): Z = z + h * (0.25 + 0.22 * i); [k.tube([(x - q * w * 0.34, y - 0.13, Z), (x, y - 0.13, Z + w * 0.5), (x + q * w * 0.0, y - 0.13, Z + w * 0.5)], 0.03, gold, n=4) for q in (-1, 1)]
def hedgebox(k, x, y, z, w): k.box((w, 0.5, 0.16), (x, y, z), paint=GO); k.box((w * 0.94, 0.42, 0.26), (x, y, z + 0.14), paint=HEDGE)
def eaves(k, x, y, z, r, h, T, n=8):
    """The flared ochre collar and cap over a tower."""
    k.lathe([(r * 1.02, z - 0.1), (r * 1.32, z + 0.22), (r * 1.34, z + 0.4), (r * 1.08, z + 0.5)], (x, y, 0), n, T.trim); k.lathe([(r * 1.1, z + 0.48), (r * 1.06, z + h * 0.55), (r * 1.2, z + h * 0.8), (r * 0.7, z + h * 0.95), (0.05, z + h)], (x, y, 0), n, T.dome); k.lathe([(r * 1.12, z + 0.44), (r * 1.17, z + 0.54), (r * 1.08, z + 0.62)], (x, y, 0), n, T.gold)
def swirldoor(k, y, w, h, T, door):
    """Their doorway: a way in under a pointed arch, the wall about it carved in great curls."""
    k.hole(y + 0.02, w, h, 0, 0.22, h * 0.34, door, 0.35); k.arch(y - 0.2, y + 0.2, w, h, 0.2, T.wall, 0, 0.22, h * 0.34); k.arch(y - 0.28, y - 0.18, w, h, 0.07, T.gold, 0, 0.22, h * 0.34)
    for q in (-1, 1):
        k.tube(spline([(q * w * 1.25, y - 0.06, 0.3), (q * w * 0.92, y - 0.12, h * 0.34), (q * w * 1.2, y - 0.1, h * 0.62), (q * w * 0.72, y - 0.12, h * 1.02), (q * 0.12, y - 0.1, h * 1.5)], 3), [0.2, 0.17, 0.15, 0.13, 0.05], T.foot, n=5); k.tube(spline([(q * w * 1.2, y - 0.1, h * 0.62), (q * w * 1.6, y - 0.08, h * 0.74), (q * w * 1.62, y - 0.08, h * 0.98), (q * w * 1.38, y - 0.08, h * 0.94)], 3), [0.14, 0.12, 0.09, 0.03], T.foot, n=5)
    k.ball(0.17, (0, y - 0.3, h * 1.36), scale=(1, 1, 1.5), paint=LAMPB, sub=2); k.box((w * 2.7, 1.1, 0.12), (0, y - 0.45, 0), paint=T.foot); k.box((w * 2.2, 0.7, 0.24), (0, y - 0.25, 0), paint=T.foot)

# ---- Falconwing Square ----
def fwinn(n):
    k = Quel(n, 901, None); T = LIVE; k.prism([(-3.0, 0), (3.0, 0), (2.8, 5.3), (-2.8, 5.3)], -1.6, 2.0, T.wall); k.box((6.4, 4.2, 0.3), (0, 0.2, 0), paint=T.foot); swirldoor(k, -1.68, 1.45, 2.3, T, BLUEDOOR)
    k.box((5.5, 0.5, 0.26), (0, -1.78, 3.42), paint=T.trim); k.tube([(-2.7, -2.05, 3.55), (2.7, -2.05, 3.55)], 0.05, T.gold, n=4)
    for q in (-1, 1): k.hole(-1.66, 1.15, 1.05, q * 1.2, 3.86, 0.2, REDGL, 0.3); k.arch(-1.86, -1.5, 1.15, 1.05, 0.14, T.wall, q * 1.2, 3.86, 0.2); hedgebox(k, q * 1.2, -2.0, 3.66, 1.5)
    k.star(0, -1.75, 4.45, 0.3, T.gold, 4, 0.08); k.lathe([(3.0, 5.2), (3.5, 5.5), (3.55, 5.72), (3.1, 5.82), (2.6, 6.5), (1.4, 7.0), (0.05, 7.15)], (0, 0.2, 0), 8, T.dome, turn=math.pi / 8); k.lathe([(3.52, 5.6), (3.62, 5.72), (3.2, 5.86)], (0, 0.2, 0), 8, T.gold, turn=math.pi / 8)
    for q in (-1, 1):
        X = q * 3.75; k.lathe([(1.45, 0), (1.42, 0.3), (1.24, 0.5), (1.12, 5.7), (1.2, 6.1)], (X, -0.5, 0), 14, T.wall); [k.lathe([(1.26, z), (1.32, z + 0.1), (1.22, z + 0.26)], (X, -0.5, 0), 14, T.trim) for z in (0.95, 5.6)]
        for a in (-40, 0, 40): m = k.mark(); swag(k, 0, -1.2, 1.7, 0.66, 3.5); k.at(m, X, -0.5, 0, a)
        eaves(k, X, -0.5, 6.0, 1.15, 2.3, T, 12); k.creeper([(X + q * 0.7, -1.8, 0.2, 0.4, 0.8)], HEDGE)
    k.crook(-2.35, -2.9, 1, 180); k.crook(2.35, -2.9, 1, 0); [k.clipped(q * 4.9, -2.3, 1, 0.75) for q in (-1, 1)]; return k
def fwspire(n):
    """The watchtower: a tall trunk wound with ochre scrolls, a lantern head under its red dome, one great wing."""
    k = Quel(n, 902, None); T = LIVE; R = lambda z: 2.0 - 0.095 * z; k.round(T, 0, 0, 2.3, 1.9, n=8, dome=0, clere=0.3); k.lathe([(1.95, 2.4), (1.75, 2.9), (1.55, 4.6), (1.42, 7.6), (1.75, 8.0), (1.8, 8.25), (1.4, 8.3)], (0, 0, 0), 14, T.wall); k.curls(0, 0, 5.0, lambda z: 1.79 - 0.05 * z, 5, 2.7, 0.9, T.trim, 0.13)
    k.prism([(-0.62, 7.5), (0.62, 7.5), (0.62, 4.1), (0, 3.5), (-0.62, 4.1)], -1.92, -1.8, REDD); k.star(0, -1.95, 5.7, 0.42, T.gold, 5, 0.06); k.box((1.6, 0.2, 0.18), (0, -1.86, 7.5), paint=T.gold); k.lathe([(1.76, 8.0), (1.92, 8.14), (1.76, 8.32)], (0, 0, 0), 14, T.trim)
    k.lantern_top(T, 0, 0, 8.3, 1.4, 0.95); k.lathe([(1.2, 10.1), (1.0, 10.7), (0.5, 11.2), (0.05, 11.7)], (0, 0, 0), 12, T.dome); k.cyl(0.09, 0.0, 1.0, (0, 0, 11.5), n=6, paint=T.gold); k.wing(-1.35, 0.1, 9.4, 3.4, -1, T); return k
def fwhouse(n):
    k = Quel(n, 903, None); T = LIVE; top = k.round(T, 0, 0, 2.15, 2.0, n=8, dome=0.36, clere=0.45); k.cyl(0.2, 0.12, 0.4, (0, 0, top - 0.05), n=8, paint=T.gold); k.creeper([(-2.2, -1.1, 0.15, 0.4, 0.8), (2.1, -1.3, 0.15, 0.35, 0.8)], HEDGE); return k
def fwhouse2(n):
    """The open pavilion over its shop, red-domed twice."""
    k = Quel(n, 904, None); T = LIVE; z = k.round(T, 0, 0, 2.1, 1.7, n=8, dome=0, clere=0.35); k.dish(0, 0, z + 0.1, 2.3, T, 0.05, True); k.lantern_top(T, 0, 0, z + 0.1, 1.45, 1.0); return k
def silkstall(n, T, cloth, seed):
    k = Quel(n, seed, None); k.box((2.7, 1.0, 0.75), (0, -0.2, 0), paint=T.wall); k.box((2.9, 1.2, 0.12), (0, -0.2, 0.75), paint=T.trim); [k.tube(spline([(q * 1.4, 0.75, 0), (q * 1.5, 0.75, 1.4), (q * 1.3, 0.7, 2.35), (q * 1.55, 0.6, 2.75)], 3), [0.1, 0.09, 0.08, 0.02], T.gold, n=6) for q in (-1, 1)]; [k.tube([(q * 1.4, -1.1, 0), (q * 1.4, -1.1, 1.95)], 0.07, T.gold, n=6) for q in (-1, 1)]
    N = 8; rows = [(0.75, 2.4), (0.0, 2.55), (-0.75, 2.2), (-1.35, 1.8)]; v = [(-1.55 + 3.1 * i / N, y, z - 0.1 * math.sin(i / N * math.pi)) for y, z in rows for i in range(N + 1)]; M = N + 1; f = [[j * M + i, j * M + i + 1, j * M + M + i + 1, j * M + M + i] for j in range(3) for i in range(N)]; B = len(v); k.mesh(v + [(x, y, z - 0.07) for x, y, z in v], f + [[B + q for q in reversed(g)] for g in f], cloth)
    for i in range(5): x = -1.24 + 0.62 * i; k.prism([(x - 0.3, 1.78), (x + 0.3, 1.78), (x, 1.42)], -1.42, -1.34, cloth if i % 2 else T.gold)
    for x, p in ((-0.95, '#c03890'), (-0.4, '#e0a828'), (0.2, '#4878c8'), (0.8, '#58a040')): k.ball(0.2, (x, -0.3, 0.98), scale=(1.1, 1, 0.8), paint=P(p, p, 0.65, 0.3), sub=1)
    k.pot(1.75, -0.9) if hasattr(k, 'pot') and False else k.lathe([(0.24, 0), (0.34, 0.3), (0.2, 0.6), (0.26, 0.7)], (1.85, 0.2, 0), 9, T.trim); return k
def fwstall(n): return silkstall(n, LIVE, SILK, 905)
def fwfount(n):
    """The dish fountain in its hedged round bed, clipped trees about it."""
    k = Quel(n, 906, None); T = LIVE; WAT = Paint('#5cb0d8', top='#a4dcf0', dark=1.0, blotch=0.15); k.lathe([(2.5, 0), (2.5, 0.22), (2.3, 0.26)], (0, 0, 0), 22, T.foot); k.disc(2.32, (0, 0, 0.29), n=22, paint=Paint('#5c7a2c', top='#84a040', dark=0.8, blotch=0.4)); k.basin([(1.35, 0.2), (1.35, 0.6), (1.15, 0.6), (1.1, 0.3)], (0, 0, 0), 18, T.wall); k.disc(1.18, (0, 0, 0.48), n=18, paint=WAT)
    for a in (0.5, 2.6, 4.7): k.tube(spline([(math.cos(a) * 0.5, math.sin(a) * 0.5, 0.4), (math.cos(a) * 0.2, math.sin(a) * 0.2, 1.0), (math.cos(a) * 0.36, math.sin(a) * 0.36, 1.7)], 3), [0.17, 0.11, 0.13], P('#54483e', '#74665a', 0.6, 0.35), n=6)
    k.lathe([(0.2, 1.55), (0.7, 1.72), (0.84, 1.88), (0.7, 1.9)], (0, 0, 0), 16, T.wall); k.disc(0.72, (0, 0, 1.87), n=16, paint=WAT); [k.tube(spline([(0, 0, 1.9), (math.cos(a) * 0.4, math.sin(a) * 0.4, 2.5), (math.cos(a) * 0.95, math.sin(a) * 0.95, 0.5)], 3), [0.05, 0.045, 0.04, 0.02], WAT, n=4) for a in (i * 1.05 for i in range(6))]
    [k.clipped(math.cos(a) * 1.9, math.sin(a) * 1.9, i % 3, 0.5) for i, a in enumerate((0.0, 1.05, 2.1, 3.14, 4.2, 5.2))]; return k
def courtwall(n, T, seed, cap=None):
    k = Quel(n, seed, None); k.prism([(-0.42, 0), (0.42, 0), (0.28, 0.5), (0.24, 1.7), (-0.24, 1.7), (-0.28, 0.5)], -2.0, 2.0, T.wall); k.group(0, rot=(0, 0, 90)); k.box((4.02, 0.66, 0.2), (0, 0, 1.66), paint=T.trim); k.box((4.02, 0.5, 0.1), (0, 0, 1.86), paint=T.gold)
    for q in (-1, 1): k.tube(spline([(q * 1.9, -0.36, 0.3), (q * 1.1, -0.34, 0.55), (q * 0.5, -0.31, 1.2), (q * 0.95, -0.29, 1.4), (q * 1.2, -0.3, 1.1)], 3), [0.09, 0.1, 0.09, 0.07, 0.02], cap or T.trim, n=4)
    k.prism([(1.62, 0), (2.38, 0), (2.28, 2.1), (1.72, 2.1)], -0.44, 0.44, T.foot); k.box((0.86, 0.98, 0.14), (2.0, 0, 2.08), paint=T.trim); k.box((0.66, 0.76, 0.1), (2.0, 0, 2.22), paint=T.gold); k.ball(0.26, (2.0, 0, 2.52), scale=(1, 1, 1.25), paint=T.trim, sub=1); k.star(2.0, -0.44, 1.45, 0.24, T.gold, 4, 0.08); return k
def fwwall(n): return courtwall(n, LIVE, 907)
def fwgate(n):
    """The square's way out: a horned ochre arch."""
    k = Quel(n, 908, None); T = LIVE
    for q in (-1, 1): k.fin([(q * 3.0, 0, -0.1), (q * 2.75, 0, 1.4), (q * 3.15, 0, 2.5), (q * 2.3, 0, 3.7), (q * 0.9, 0, 4.7), (0, 0, 4.95)], [1.0, 0.8, 0.9, 0.85, 0.7, 0.6], [1.2, 1.0, 1.0, 1.0, 0.95, 0.9], T.trim); k.fin([(q * 3.3, -0.1, 0.2), (q * 3.05, -0.1, 1.4), (q * 3.45, -0.1, 2.6), (q * 2.6, -0.1, 3.95), (q * 1.0, -0.1, 5.0)], [0.26] * 5, [1.3] * 5, T.gold); k.fin([(q * 0.35, 0, 4.9), (q * 0.7, 0, 5.7), (q * 0.4, 0, 6.5)], [0.6, 0.5, 0.03], [0.5, 0.4, 0.03], SILK); k.prism([(q * 3.45, 0), (q * 4.05, 0), (q * 4.05, 1.7), (q * 3.45, 1.7)][::q], -0.3, 0.3, T.wall)
    k.star(0, -0.55, 4.9, 0.4, T.gold, 4, 0.12); [k.crook(q * 2.2, -1.1, 1, 180 if q < 0 else 0) for q in (-1, 1)]; return k
def fwbanner(n): k = Quel(n, 909, None); k.post(0, 0, 3.1); return k
def fwlamp(n): k = Quel(n, 910, None); k.crook(0, 0, 1.2, -90); k.clipped(-0.75, 0.2, 1, 0.42); return k
def fwplanter(n):
    k = Quel(n, 911, None); T = LIVE; k.lathe([(0.5, 0), (0.34, 0.16), (0.3, 0.34), (0.82, 0.62), (0.78, 0.7)], (0, 0, 0), 12, T.trim); [k.tube(spline([(q * 0.5, 0, 0.1), (q * 1.0, 0, 0.3), (q * 1.05, 0, 0.9), (q * 0.8, 0, 1.0)], 3), [0.1, 0.09, 0.07, 0.02], T.gold, n=5) for q in (-1, 1)]
    for i in range(9): a = i * 2.4; q = 0.2 + 0.05 * i; k.ball(0.2, (math.cos(a) * q, math.sin(a) * q, 0.82 + 0.05 * (i % 3)), paint=(P('#b83078', '#e868a8'), P('#c83a24', '#f07848'), HEDGE, P('#d8a030', '#f8d868'))[i % 4], sub=1)
    return k
def fwbench(n):
    k = Quel(n, 912, None); T = LIVE; k.box((1.9, 0.6, 0.12), (0, 0, 0.42), paint=T.trim); k.box((1.8, 0.1, 0.5), (0, 0.28, 0.55), rot=(-10, 0, 0), paint=T.wall); [k.tube(spline([(q * 0.8, 0.2, 0), (q * 1.1, 0.2, 0.4), (q * 1.05, 0.25, 0.9), (q * 0.8, 0.28, 1.05), (q * 0.75, 0.28, 0.85)], 3), [0.08, 0.08, 0.07, 0.06, 0.02], T.gold, n=5) for q in (-1, 1)]; [k.box((0.14, 0.5, 0.42), (q * 0.7, 0, 0), paint=T.gold) for q in (-1, 1)]; return k
def fwtopiary(n): k = Quel(n, 913, None); k.lathe([(0.42, 0), (0.5, 0.34), (0.42, 0.4)], (0, 0, 0), 10, LIVE.trim); m = k.mark(); k.clipped(0, 0, 2, 0.85); k.group(m, loc=(0, 0, 0.2)); return k

# ---- Tranquillien ----
def trinn(n):
    """The inn: two round storeys, red-lit windows, broad olive-gold caps."""
    k = Quel(n, 921, None); T = OLIVE; z = k.round(T, 0, 0, 3.4, 2.5, n=8, dome=0, clere=0.4); k.dish(0, 0, z + 0.1, 3.7, T, 0.05); [k.tube([(math.cos(a) * 3.6, math.sin(a) * 3.6, z + 0.1), (math.cos(a) * 3.6, math.sin(a) * 3.6, z + 0.65)], 0.06, T.gold, n=5) for a in (i / 16 * math.tau for i in range(16))]; k.basin([(3.66, z + 0.62), (3.66, z + 0.74), (3.54, z + 0.74), (3.54, z + 0.62)], (0, 0, 0), 24, T.gold)
    k.lathe([(2.45, z), (2.3, z + 1.2), (2.4, z + 2.1)], (0, 0, 0), 16, T.wall)
    for a in (-60, 0, 60): m = k.mark(); k.hole(-2.38, 1.2, 0.85, 0, z + 0.7, 0.15, REDGL, 0.25); k.arch(-2.52, -2.25, 1.2, 0.85, 0.14, T.trim, 0, z + 0.7, 0.15); k.at(m, 0, 0, 0, a)
    k.shallow(T, 0, 0, z + 2.05, 3.0, 0.75); k.creeper([(-3.3, -1.6, 0.2, 0.55, 0.9), (3.2, -1.7, 0.2, 0.5, 0.9), (1.9, -2.6, z + 0.2, 0.3, 0.6)]); k.crook(-2.3, -4.0, 1, 180, T); k.crook(2.3, -4.0, 1, 0, T); return k
def trtower(n):
    k = Quel(n, 922, None); T = OLIVE; k.round(T, 0, 0, 2.3, 1.9, n=8, dome=0, clere=0.3); k.lathe([(1.95, 2.4), (1.7, 3.0), (1.45, 5.0), (1.4, 8.4), (1.7, 8.7), (1.4, 8.9)], (0, 0, 0), 14, T.wall); k.curls(0, 0, 5.2, lambda z: 1.75 - 0.045 * z, 5, 2.8, 0.7, T.trim, 0.12)
    for a, z in ((0, 4.2), (0, 6.6), (110, 5.2), (-110, 5.6)): m = k.mark(); k.hole(-1.5, 0.6, 0.9, 0, z, 0.25, REDGL, 0.25); k.arch(-1.72, -1.3, 0.6, 0.9, 0.12, T.trim, 0, z, 0.25); k.at(m, 0, 0, 0, a)
    k.shallow(T, 0, 0, 8.7, 2.0, 0.8); k.cyl(0.1, 0.0, 1.0, (0, 0, 9.6), n=6, paint=T.gold); k.wing(1.4, 0, 6.6, 3.8, 1, T); k.creeper([(-2.0, -1.4, 0.2, 0.5, 0.9), (1.5, -1.4, 2.5, 0.35, 0.8)]); return k
def trhouse(n): k = Quel(n, 923, None); T = OLIVE; k.round(T, 0, 0, 2.15, 2.0, n=8, dome=0.34, clere=0.42); k.creeper([(-2.2, -1.0, 0.2, 0.45, 0.9), (2.1, -1.2, 0.2, 0.4, 0.9), (1.2, -1.6, 2.4, 0.25, 0.7)]); return k
def trhouse2(n):
    """One the Scourge broke: half its dome fallen in, propped with a pole and canvas."""
    k = Quel(n, 924, None); T = OLIVE; z = k.round(T, 0, 0, 2.1, 1.8, n=8, dome=0, clere=0); C = P('#3c5a68', '#5c8090', 0.6, 0.3); k.lathe([(2.3, 0), (1.5, 0.85), (0.3, 1.25), (0.05, 1.7)], (0, 0, z), 8, C, wob=lambda i, q, w: (q * (1.05 if i % 2 else 0.94), w)); k.tube([(0, 0, z), (0, 0, z + 2.0)], 0.07, T.trim, n=6); k.rubble(((2.3, 1.2, 0.4), (-2.3, 0.9, 0.35), (2.5, -0.6, 0.3)), T); k.creeper([(-2.1, -1.0, 0.2, 0.4, 0.9)]); return k
def trstall(n): return silkstall(n, OLIVE, P('#3c5a78', '#5c84a4', 0.62, 0.28, var='#304a66'), 925)
def trrail(n): k = Quel(n, 926, None); W = P('#8c949a', '#c0c8cc', 0.62, 0.28); [(k.tube([(x, 0, 0), (x, 0, 1.0)], [0.15, 0.1], W, n=6), k.tube(spline([(x, 0, 0.95), (x + 0.05, 0, 1.25), (x + 0.24, 0, 1.3), (x + 0.24, 0, 1.12)], 2), [0.1, 0.08, 0.05, 0.02], W, n=5)) for x in (-2, 0, 2)]; [k.tube([(x0 + 2 * t, 0, z - 0.2 * math.sin(t * math.pi)) for t in (0, 0.25, 0.5, 0.75, 1)], 0.075, W, n=5) for x0 in (-2, 0) for z in (0.45, 0.9)]; return k
def trgate(n):
    """Two twisting horned posts at the road's end, runes lit down them, no lintel."""
    k = Quel(n, 927, None); T = OLIVE
    for q in (-1, 1): k.lathe([(0.85, 0), (0.8, 0.3), (0.6, 0.45)], (q * 3.1, 0, 0), 9, T.foot); k.fin(spline([(q * 3.1, 0, 0.3), (q * 2.85, 0, 1.6), (q * 3.35, 0, 2.9), (q * 2.7, 0, 4.0), (q * 3.3, 0, 5.2)], 3), [0.75, 0.7, 0.65, 0.5, 0.03], [0.7, 0.6, 0.55, 0.45, 0.03], T.trim); k.fin(spline([(q * 3.2, 0, 2.8), (q * 3.95, 0, 3.4), (q * 3.75, 0, 4.4)], 3), [0.4, 0.34, 0.02], [0.4, 0.3, 0.02], T.gold); [k.ball(0.15, (q * x, -0.38, z), scale=(1, 0.5, 1.5), paint=LAMPB, sub=1) for x, z in ((2.98, 1.2), (3.08, 2.0), (3.2, 2.8))]; k.tube([(q * 3.6, 0, 0), (q * 3.6, 0, 0.95)], 0.12, P('#8c949a', '#c0c8cc', 0.62, 0.28), n=6)
    return k
def trheart(n):
    """The square's round bed: an old bare tree among mushrooms and lamps."""
    k = Quel(n, 928, None); T = OLIVE; from lm_ghostlands import paletree, capshrooms; k.basin([(1.9, 0), (1.9, 0.4), (1.65, 0.4), (1.65, 0.1)], (0, 0, 0), 18, T.foot); k.disc(1.7, (0, 0, 0.26), n=18, paint=Paint('#2c4c4c', top='#44706c', dark=0.8, blotch=0.4)); paletree(k, 0, 0, 4.4, 20, 5); capshrooms(k, 0.95, -0.7, 0.45); k.crook(-1.1, -0.9, 0.85, 180, T); return k
def trbanner(n): k = Quel(n, 929, None); T = OLIVE; k.post(0, 0, 3.0, 0, T); return k
def trlamp(n): k = Quel(n, 930, None); k.crook(0, 0, 1.25, -90, GHOST); return k
def trbarrels(n):
    k = Quel(n, 931, None); W, H = P('#4c4048', '#6e6068', 0.6, 0.35), P('#7c8890', '#a0acb4')
    def cask(x, y, z, r, h, lie=0): m = k.mark(); k.lathe([(r * 0.8, 0), (r, h * 0.3), (r, h * 0.7), (r * 0.8, h)], (0, 0, 0), 10, W); k.cyl(r * 0.78, r * 0.78, 0.03, (0, 0, h), n=10, paint=P('#5c5058', '#7c6e76')); [k.cyl(r * 1.02, r * 1.02, 0.07, (0, 0, h * t), n=10, paint=H) for t in (0.2, 0.76)]; k.group(m, rot=(lie, 0, 0)); k.group(m, loc=(x, y, z))
    cask(-0.4, 0.2, 0, 0.42, 1.0); cask(0.5, 0.1, 0, 0.36, 0.85); cask(0.1, -0.5, 0.34, 0.34, 0.8, 90); return k

# ---- Azure Watch ----
def azinn(n):
    """The inn: the greatest pod they saved, its pink window barred like an eye."""
    k = Quel(n, 941, None); pod(k, 0, 0.6, 3.6, 6.4); pod(k, 4.35, 1.4, 1.5, 3.0, 26, HG); pod(k, -4.35, 1.4, 1.5, 3.0, -26, HG); [ctorch(k, q * 2.4, -3.9) for q in (-1, 1)] if 'ctorch' in globals() else None; return k
def azhull(n):
    """The gemcutters' hall: a leaning rib of the ship with crystal grown through it."""
    k = Quel(n, 942, None); pod(k, -0.6, 0.2, 2.5, 4.6, -12); [patch(k, [(-0.4, 0.5), (0.3, 0.9), (1.2, 0.7)], 20, 160, HW, 0.2, 6, at=(1.9, 0.8, z)) for z in (0.4, 1.7)]; crystals(k, 2.4, -0.2, 0.75, 10); [strut(k, [(2.6, y, 0), (2.75, y, 1.5), (1.9, y, 2.8), (0.3, y, 3.0)], 0.2) for y in (-0.9, 1.5)]; return k
def aztent(n): k = Quel(n, 943, None); shellhut(k, 0, 0, 1.25, 0, P('#26306c', '#44549c', 0.62, 0.28, var='#1e2658'), HG, STR); return k
def aztent2(n):
    """A hull plate on its side for walls, navy cloth for a roof."""
    k = Quel(n, 944, None); C = P('#26306c', '#44549c', 0.62, 0.28, var='#1e2658'); patch(k, [(-1.7, 1.9), (0, 2.05), (1.7, 1.7)], -10, 60, HG, 0.22, 7); patch(k, [(-1.7, 1.9), (0, 2.05), (1.7, 1.7)], 124, 190, HG, 0.22, 7); patch(k, [(-1.9, 2.0), (-0.6, 2.2), (0.8, 2.12), (1.9, 1.75)], 48, 134, C, 0.09, 10)
    [k.prism([(q * 0.9 - 0.2, 1.35), (q * 0.9 + 0.2, 1.35), (q * 0.9 + 0.2, 1.75), (q * 0.9 - 0.2, 1.75)], -2.02, -1.9, BRASS) for q in (-1, 1)]; k.prism([(math.cos(i / 12 * math.pi) * 1.55, math.sin(i / 12 * math.pi) * 1.5) for i in range(13)], -1.1, -0.9, VOID); [k.tube([(q * 1.25, -2.4, 0), (q * 1.15, -1.9, 1.75)], 0.09, STR, n=5) for q in (-1, 1)]; k.fin([(0, -1.75, 1.95), (0, -2.45, 1.72)], [2.3, 2.6], [0.07, 0.07], C); return k
def azstall(n, seed=945, cr=None):
    k = Quel(n, seed, None); C = P('#26306c', '#44549c', 0.62, 0.28, var='#1e2658'); [strut(k, [(q * 1.6, y, 0), (q * 1.45, y * 0.9, 1.3), (q * 1.5, y * 0.8, 2.3 - 0.25 * (y < 0))], 0.09) for q in (-1, 1) for y in (-1.0, 0.9)]; k.fin([(0, -1.35, 1.95), (0, -0.4, 2.35), (0, 1.0, 2.4)], [3.3, 3.5, 3.3], [0.08] * 3, C); k.box((2.7, 0.9, 0.14), (0, -0.3, 0.8), paint=HG); [k.box((0.2, 0.7, 0.8), (q * 1.1, -0.3, 0), paint=STR) for q in (-1, 1)]
    m = k.mark(); crystals(k, -0.75, -0.3, 0.2, 0, cr) if cr else crystals(k, -0.75, -0.3, 0.2); k.at(m, 0, 0, 0.9, 0); [k.box((0.36, 0.3, 0.22), (x, -0.3, 0.94), paint=p) for x, p in ((0.15, BRASS), (0.8, HW))]; k.box((0.8, 0.7, 0.6), (2.1, 0.5, 0), rot=(0, 0, 14), paint=P('#5c4438', '#7c6250', 0.62, 0.3)); return k
def cradle(k, light, s=1.0, look=None):
    """A crystal stood in great curved ribs of dark wood."""
    k.lathe([(1.5 * s, 0), (1.4 * s, 0.2), (0.9 * s, 0.34)], (0, 0, 0), 12, STR); k.crystal((0, 0, 0.2), (0.03, 0, 1), 2.9 * s, 0.46 * s, light)
    for i in range(4): a = i * math.pi / 2 + math.pi / 4; c, d = math.cos(a), math.sin(a); k.fin(spline([(c * 0.5 * s, d * 0.5 * s, 0.15), (c * 1.5 * s, d * 1.5 * s, 0.45 * s), (c * 1.62 * s, d * 1.62 * s, 1.2 * s), (c * 1.15 * s, d * 1.15 * s, 1.75 * s)], 3), [0.32 * s, 0.42 * s, 0.34 * s, 0.03], [0.32 * s, 0.4 * s, 0.3 * s, 0.03], look or P('#6c5c38', '#94804e', 0.62, 0.3), side=(-d, c, 0))
def azcrystal(n): k = Quel(n, 946, None); cradle(k, VCR); return k
def aztorch(n): k = Quel(n, 947, None); k.tube(spline([(0, 0, 0), (0.06, 0, 1.0), (-0.04, 0, 1.9)], 3), [0.14, 0.09, 0.1], STR, n=6); [k.tube(spline([(0, 0, 1.75), (q * 0.3, 0, 1.95), (q * 0.26, 0, 2.4)], 2), [0.09, 0.08, 0.01], STR, n=5) for q in (-1, 1)]; k.crystal((0, 0, 1.8), (0, 0, 1), 0.95, 0.17, VCR); return k
def azgems(n): k = Quel(n, 948, None); crystals(k, 0, 0.1, 0.36, 0, VCR); k.rock(0.35, (0.5, -0.3, 0), paint=SEAROCK, sub=1); return k
def azcrates(n): k = Quel(n, 949, None); [k.box(q, p, rot=(0, 0, t), paint=c) for q, p, t, c in (((0.8, 0.75, 0.65), (-0.45, 0.1, 0), 8, HG), ((0.65, 0.6, 0.5), (0.45, 0.2, 0), -14, STR), ((0.5, 0.5, 0.4), (-0.35, 0.1, 0.65), 22, BRASS))]; [k.box((0.84, 0.79, 0.07), (-0.45, 0.1, z), rot=(0, 0, 8), paint=BRASS) for z in (0.12, 0.5)]; k.crystal((0.4, -0.45, 0.0), (0.4, -0.1, 1), 0.6, 0.12, VCR); return k
def azscrap(n): k = Quel(n, 950, None); scrap(k, 0, 0.1, 1.0, 25, HW, 20, 130, 1.6); scrap(k, 0.8, -0.4, 0.6, 70, HG, 30, 140, 1.0); return k

# ---- Blood Watch ----
def bltower(n):
    """The vindicators' hall: a tall leaning shard of the hull, red crystal burst from its crown and flank, a gilt arch high over the door."""
    k = Quel(n, 961, None); k.lathe([(2.9, 0), (2.7, 0.5), (2.3, 2.4), (2.2, 4.0)], (0, 0, 0), 12, HM); k.lathe([(2.35, 3.7), (2.6, 4.1), (2.2, 4.6)], (0, 0, 0), 12, HW); m = k.mark(); k.lathe([(2.1, 4.2), (2.35, 5.6), (2.0, 7.6), (1.3, 9.2), (0.9, 9.6)], (0, 0, 0), 9, HMD, wob=lambda i, q, z: (q * (1.08 if i % 2 else 0.92), z)); k.group(m, rot=(0, 5, 0)); k.group(m, loc=(-0.25, 0.2, 0))
    k.hole(-2.62, 1.3, 2.2, 0, 0.2, 0.6, VOID, 0.35); k.arch(-2.95, -2.3, 1.3, 2.2, 0.24, HW, 0, 0.2, 0.6); [k.tube(spline([(q * 1.5, -2.6, 0), (q * 1.35, -2.75, 1.6), (q * 0.9, -2.7, 3.0), (q * 1.6, -2.3, 3.9)], 3), [0.2, 0.17, 0.14, 0.05], HW, n=6) for q in (-1, 1)]
    k.hole(-2.35, 1.0, 1.3, 0, 4.7, 0.5, REDGL, 0.3); k.arch(-2.62, -2.1, 1.0, 1.3, 0.2, BRASS, 0, 4.7, 0.5); k.arch(-2.55, -2.2, 1.5, 1.7, 0.12, BRASS, 0, 4.6, 0.6); k.box((2.6, 0.8, 0.18), (0, -2.5, 4.45), paint=HW)
    for x, y, z, l, h, r in ((0.4, 0.1, 9.0, (0.05, 0, 1), 4.4, 0.75), (1.3, 0, 8.6, (0.5, 0, 1), 3.0, 0.6), (-0.6, 0.1, 8.7, (-0.45, 0, 1), 3.2, 0.62), (0.3, -0.7, 8.6, (0.05, -0.4, 1), 2.4, 0.5), (1.9, -0.6, 5.6, (0.8, -0.3, 1), 2.2, 0.5), (-2.0, -0.3, 6.2, (-0.7, -0.2, 1), 1.8, 0.42), (2.3, -0.8, 3.9, (0.9, -0.3, 0.8), 1.3, 0.34)): k.crystal((x, y, z), l, h, r, CRR)
    pod(k, 2.7, 0.8, 1.4, 2.6, 30, HM, REDGL, way=False); return k
def blpods(n):
    """Three pale segments of the ship lying in a row, a camp kept in each."""
    k = Quel(n, 962, None)
    for x, r in ((-2.9, 1.75), (0, 2.0), (2.75, 1.5)): m = k.mark(); patch(k, [(-1.0, r * 0.94), (0.2, r), (1.3, r * 0.88)], -6, 186, HM, 0.24, 14); [sill(k, r * f, y, w=0.12, paint=HMD) for y, f in ((-1.0, 0.95), (1.3, 0.88))]; k.prism([(math.cos(i / 12 * math.pi) * r * 0.8, math.sin(i / 12 * math.pi) * r * 0.8) for i in range(13)], 0.4, 0.6, VOID); k.tube(spline([(-r * 0.7, -1.06, r * 0.5), (-r * 0.2, -1.1, r * 0.86), (r * 0.4, -1.08, r * 0.72)], 3), 0.06, HMD, n=4); k.at(m, x, 0, 0, 0)
    k.crystal((-1.45, -1.4, 0), (0.2, -0.1, 1), 0.9, 0.18, CRR); return k
def bltent(n): k = Quel(n, 963, None); shellhut(k, 0, 0, 1.25, 0, NAVY, HM, HMD); return k
def blpod(n): k = Quel(n, 964, None); pod(k, 0, 0.2, 2.0, 3.6, 0, HM, REDGL, HMD); k.crystal((2.0, -1.2, 0), (0.3, -0.2, 1), 1.5, 0.28, CRR); k.crystal((2.35, -0.8, 0), (0.6, 0, 1), 1.0, 0.2, CRR); return k
def blstall(n): return azstall(n, 965, REDC_)
def blcrystal(n): k = Quel(n, 966, None); cradle(k, REDC_); return k
def bltorch(n): k = Quel(n, 967, None); shieldpost(k, 0, 0, 2.3); return k
def blgems(n): k = Quel(n, 968, None); shards(k, 0, 0, 0.42); k.rock(0.35, (0.5, -0.4, 0), paint=MROCK, sub=1); return k
REDC_ = lit('#ff5040', '#d02418', 0.42, top='#ff9a80')

# ---- the blood elves' scouts ----
def qtent(n):
    """A silk tent: red and gold panels to a gilt spike."""
    k = Quel(n, 981, None); G = LIVE.gold; k.lathe([(1.9, 0), (1.75, 1.3), (2.05, 1.5), (1.2, 2.3), (0.3, 3.2), (0.05, 3.5)], (0, 0, 0), 8, SILK, turn=math.pi / 8, wob=lambda i, q, z: (q * (1.05 if i % 2 else 0.96), z)); k.lathe([(2.0, 1.4), (2.12, 1.5), (1.95, 1.62)], (0, 0, 0), 8, G, turn=math.pi / 8); k.prism([(-0.55, 0), (0.55, 0), (0.42, 1.1), (0, 1.35), (-0.42, 1.1)], -1.95, -1.5, VOID)
    [k.fin([(q * 0.75, -1.85, 0), (q * 0.6, -1.85, 0.7), (q * 0.15, -1.85, 1.35)], [0.35, 0.3, 0.1], [0.1] * 3, G) for q in (-1, 1)]; k.cyl(0.07, 0.0, 0.9, (0, 0, 3.4), n=6, paint=G); [k.fin([(q * 0.08, 0, 3.5), (q * 0.4, 0, 3.8), (q * 0.3, 0, 4.2)], [0.2, 0.16, 0.02], [0.06, 0.05, 0.02], G) for q in (-1, 1)]
    for i in range(8): a = i / 8 * math.tau + math.pi / 8; k.tube([(math.cos(a) * 2.05, math.sin(a) * 2.05, 1.5), (math.cos(a) * 1.22, math.sin(a) * 1.22, 2.33), (math.cos(a) * 0.3, math.sin(a) * 0.3, 3.24)], 0.05, G, n=4)
    return k
def qpavilion(n):
    """Their captain's pavilion, wide under one long ridge."""
    k = Quel(n, 982, None); G = LIVE.gold; pr = [(-2.9, 0), (2.9, 0), (2.7, 1.7), (3.1, 1.95), (1.3, 3.0), (0, 3.9), (-1.3, 3.0), (-3.1, 1.95), (-2.7, 1.7)]; k.prism(pr, -1.9, 2.0, SILK); [k.tube([(x, y, z) for x, z in pr[3:8]], 0.09, G, n=5) for y in (-1.95, 0, 2.05)]; k.hole(-1.93, 1.5, 1.9, 0, 0, 0.7, VOID, 0.25); k.arch(-2.1, -1.8, 1.5, 1.9, 0.14, G, 0, 0, 0.7); k.disc_face(0, -2.0, 2.85, 0.42, LIVE); [k.post(q * 2.2, -2.5, 2.7) for q in (-1, 1)]; [k.cyl(0.07, 0.0, 0.8, (0, y, 3.8), n=6, paint=G) for y in (-1.9, 2.0)]; return k

if __name__ == '__main__': run({f.__name__: f for f in (fwinn, fwspire, fwhouse, fwhouse2, fwstall, fwfount, fwwall, fwgate, fwbanner, fwlamp, fwplanter, fwbench, fwtopiary, trinn, trtower, trhouse, trhouse2, trstall, trrail, trgate, trheart, trbanner, trlamp, trbarrels,
    azinn, azhull, aztent, aztent2, azstall, azcrystal, aztorch, azgems, azcrates, azscrap, bltower, blpods, bltent, blpod, blstall, blcrystal, bltorch, blgems, qtent, qpavilion)}, 'lm_pt_')
