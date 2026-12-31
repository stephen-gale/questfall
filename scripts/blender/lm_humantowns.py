# The Human towns whole (Steve 2026-12-30, of the goblin towns: "How were these missed, and what else could be missing still?"):
# every building WoW puts in Goldshire, Lakeshire, Darkshire, Sentinel Hill, Southshore, Menethil, Theramore, Nethergarde, Light's Hope,
# Honor Hold, Allerian and the Alliance's camps, in place of the shared medieval houses. WoW builds them all from a handful of shapes
# (inn, smithy, farm, two-storey house, stable, lumber mill, barracks, mage tower) in five dresses: a `Sty` here. The census, town by
# town with the pictures: docs/human-towns.md. Each stands within 4.6 m of its middle, its front toward -Y.
#
#   python scripts/blender/lm_humantowns.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_towns, lm_towns2
from lm_towns2 import *
from lm_towns import BLUECLOTH, foothold, townhall, citadel
from propkit import Paint
sin, cos, rad, pi, tau = math.sin, math.cos, math.radians, math.pi, math.tau

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = (ARGS[0], ARGS[1:]) if ARGS else ('', [])

# ---- paints ----
HBLUE = Roof('#2c5cb4', '#234a96', '#183468'); HRED = Roof('#8a2a24', '#70201c', '#4c1612'); HGREY = Roof('#5c6468', '#4e565a', '#363c42'); HTAN = Roof('#7a6a52', '#685a44', '#463c2e'); HVIOL = Roof('#74604e', '#625042', '#443830')
GOLDTHATCH = Roof('#9a7220', '#845e18', '#6a4a12'); DKTIMBER = P('#4c3020', '#5e3e2a', 0.72, 0.3, var='#40281a'); GREYTIMBER = P('#5a5c5a', '#6c6e6a', 0.7, 0.32, var='#4c4e4e'); TANTIMBER = P('#6e5a42', '#846e52', 0.72, 0.32, var='#5e4c38'); VIOLTIMBER = P('#4e4048', '#62525a', 0.72, 0.3, var='#42363e')
GREYPLANK = P('#7c8082', '#8e9294', 0.72, 0.3, var='#6a6e72'); TANPLANK = P('#8c7a62', '#a08c70', 0.72, 0.32, var='#7a6a54'); VIOLPLANK = P('#7a6c78', '#8c7e88', 0.72, 0.3, var='#6a5c68')
GLASSD = Paint('#e8f4c8', dark=1.0, glow=('#a8c090', 0.28)); GLASSP = Paint('#f0dca0', dark=1.0, glow=('#c8a858', 0.25))
BUTTR = P('#a89c84', '#bcb096', 0.74, 0.25, var='#968a74'); BUTTR_D = P('#7a6e5c', '#8a7e6a', 0.72, 0.3); ENDGRAIN = P('#b8a884', '#ccbc98', 0.85, 0.15)
METAL_F = P('#5c6674', '#7a8494', 0.6, 0.3, var='#4e5866'); METAL_G = P('#585c60', '#70747a', 0.6, 0.3, var='#4a4e54'); METAL_V = P('#6c6070', '#867a8a', 0.62, 0.3, var='#5c5060'); REDBAND = P('#5e2620', '#7a342c', 0.7, 0.25); BROWNBAND = P('#5a3c2a', '#745038', 0.7, 0.25); STUD_M = P('#8a8478', '#a8a294', 0.8, 0.1)
EMBER_G = Paint('#ff9a30', dark=1.0, glow=('#f07018', 0.55)); SOOT = P('#1e1a1a', '#2a2624', 0.85, 0.1); CHARW = P('#2e2624', '#40342e', 0.7, 0.35, var='#221c1c'); HAYGOLD = P('#a88430', '#c8a244', 0.6, 0.3, var='#94722a'); TENTCLOTH = P('#b09468', '#ccb084', 0.66, 0.16, var='#a08658'); TENTCLOTH_D = P('#6e5636', '#80663f', 0.7, 0.2); STITCHROPE = P('#4c3520', '#5a4028', 0.8, 0.2); REDAWNCLOTH = P('#98241c', '#b83428', 0.78, 0.15); SACKCLOTH = P('#9a8460', '#b49c74', 0.62, 0.25); WAGONRED = P('#7a4a26', '#94603a', 0.7, 0.3); IRONB = P('#3a3c42', '#565a62', 0.65, 0.25)
TBRICK = [P('#74706a', None, 0.85, 0.25), P('#66625c', None, 0.85, 0.25), P('#827e76', None, 0.85, 0.25)]; VBRICK = [P('#7c7284', None, 0.85, 0.25), P('#6c6274', None, 0.85, 0.25), P('#8a8092', None, 0.85, 0.25)]; TANBRICK = [P('#8a7e6a', None, 0.85, 0.25), P('#7a6e5c', None, 0.85, 0.25), P('#988c78', None, 0.85, 0.25)]
IVORYSTONE = P('#c4bca4', '#d8d0b8', 0.8, 0.15); TEALGLAZE = P('#1e5c78', '#2c7490', 0.8, 0.15); ELFGOLD = P('#a07c2c', '#c09a40', 0.8, 0.15); ELFDOME = Roof('#28508c', '#204274', '#a07c2c'); CRYSTALB = Paint('#80e0ff', dark=1.0, glow=('#38a8e0', 0.5)); WATERB = Paint('#5fa8d8', dark=1.0, glow=('#2c78b0', 0.12))
FOUNTB = Stone('#5a78a4', '#4c6a94', '#6a88b2', '#7e9ac0', '#40587c', '#30425e'); MONUM = Stone('#8a8294', '#7a7284', '#9a92a2', '#a49cac', '#645c70', '#463e50'); NETHST = Stone('#867c86', '#766d78', '#968c94', '#a49aa0', '#665d66', '#48424a'); CAPST = Stone('#a89a86', '#988a78', '#b8aa94', '#c0b29a', '#82766a', '#5a5048')

class Sty:
    """One of WoW's five dresses for the same Human buildings: its tiles, walls, timbers, glass and chimney."""
    def __init__(self, roof, wall, wood, dark, glass, brick, stone, boards=False, thatch=None, metal=METAL_F, band=REDBAND, bush=BUSH):
        self.roof, self.wall, self.wood, self.dark, self.glass, self.brick, self.stone, self.boards, self.thatch, self.metal, self.band, self.bush = roof, wall, wood, dark, glass, brick, stone, boards, thatch or roof, metal, band, bush
ELW = Sty(HBLUE, WALLP, TIMBER, TIMBER_D, GLASSW, BRICKP, GREY)                                                     # Elwynn, the Wetlands, Theramore
RED = Sty(HRED, PLASTER, DKTIMBER, TIMBER_D, GLASSW, BRICKP, GREY)                                                  # Redridge
DUSK = Sty(HGREY, GREYPLANK, GREYTIMBER, IRONB, GLASSD, TBRICK, SLAB, True, metal=METAL_G, band=IRONB)              # Duskwood
WEST = Sty(HTAN, TANPLANK, TANTIMBER, TIMBER_D, GLASSP, TANBRICK, FIELD, True, GOLDTHATCH, METAL_G, BROWNBAND)      # Westfall, Southshore
VIO = Sty(HVIOL, VIOLPLANK, VIOLTIMBER, VIOLTIMBER, GLASSP, VBRICK, NETHST, True, metal=METAL_V, band=BROWNBAND, bush=None)    # Nethergarde, Honor Hold

# ---- the shared parts ----
class HTown(Town):
    def __init__(self, name, seed, S): super().__init__('lm_pt_' + name, seed, S.stone if isinstance(S, Sty) else S); self.S = S if isinstance(S, Sty) else ELW; self.barge = self.S.wood
    def pitched(self, half, z, rise, y0, y1, tiles, rows=5, n=None, **kw):
        """As the kit's, but gold thatch is laid in narrow combed bundles, not tiles."""
        if tiles is GOLDTHATCH: rows, n = min(rows, 4), max(5, round((y1 - y0) / 0.27))
        super().pitched(half, z, rise, y0, y1, tiles, rows=rows, n=n, **kw)
    def at(self, start, x=0, y=0, z=0, turn=0):
        """What's been made since `start`, turned and set down."""
        if turn: self.group(start, rot=(0, 0, turn))
        self.group(start, loc=(x, y, z))
    def across(self, half, z, rise, x0, x1, y, tiles, **kw):
        """A pitched roof with its ridge from side to side, over walls `half` either side of y."""
        m = self.mark(); self.pitched(half, z, rise, x0, x1, tiles, **kw); self.group(m, rot=(0, 0, -90)); self.group(m, loc=(0, y, 0))
    def frame(self, w, d, h, x=0, y=0, z=0, n=4, nd=3, brace=True, sill=True):
        """A timbered block: plaster (or upright boards) between posts, rails and braces, on all four sides."""
        S = self.S; self.box((w, d, h), (x, y, z), paint=S.wall if not S.boards else S.dark)
        for a, (L, D, c) in enumerate(((w, d, n), (d, w, nd), (w, d, n), (d, w, nd))):
            m = self.mark(); F = -D / 2
            if S.boards:
                b = max(3, round(L / 0.42)); [self.box((L / b * 0.93, 0.09, h - 0.04 - self.r.random() * 0.05), ((i + 0.5) * L / b - L / 2, F - 0.03, z + 0.02), rot=(0, self.r.uniform(-1, 1), 0), paint=S.wall) for i in range(b)]
            for i in range(c): self.box((0.24, 0.24, h + 0.04), ((i / (c - 1) - 0.5) * (L - 0.1), F - 0.05, z), rot=(0, self.r.uniform(-1.2, 1.2), 0), paint=S.wood)
            self.box((L + 0.22, 0.27, 0.22), (0, F - 0.05, z + h - 0.18), paint=S.wood)
            if sill: self.box((L + 0.18, 0.26, 0.18), (0, F - 0.05, z), paint=S.dark)
            if brace and L > 2: [self.box((0.15, 0.2, h * 0.62), (s * (L / 2 - L / (c - 1) * 0.42), F - 0.03, z + h * 0.3), rot=(0, -s * 32, 0), paint=S.wood) for s in (-1, 1)]
            self.group(m, rot=(0, 0, 90 * a)); self.group(m, loc=(x, y, 0))
    def footing(self, w, d, h=0.55, x=0, y=0, flare=0.4):
        """WoW's battered footing: big blocks leaning in, a capstone course over."""
        st = self.st; self.box((w + flare, d + flare, h), (x, y, 0), paint=st.joint, taper=(w + 0.1) / (w + flare))
        for a, (L, D) in enumerate(((w, d), (d, w), (w, d), (d, w))):
            m = self.mark(); n = max(3, round(L / 0.85)); [self.box(((L + flare) / n * 0.95, 0.3, h * self.r.uniform(0.86, 1.0)), (((i + 0.5) / n - 0.5) * (L + flare * 0.9), -(D + flare) / 2 + 0.06, 0), rot=(-9, 0, self.r.uniform(-2, 2)), paint=st.tones[(i + a) % 3], bevel=0.035) for i in range(n)]
            self.group(m, rot=(0, 0, 90 * a)); self.group(m, loc=(x, y, 0))
    def stack(self, x, y, z0, z1, w=0.85, d=0.75, bend=0.0, step=0.3, brick=None):
        """A brick chimney, broad at its foot, narrowing at a shoulder, a slab and two pots at its head."""
        br = brick or self.S.brick; n = max(3, round((z1 - z0) / step)); h = (z1 - z0) / n
        for i in range(n):
            t = i / n; f = 1.3 - 0.35 * min(1, t * 2.2); X = x + bend * sin(t * pi); W, D = w * f, d * f; off = 0.5 if i % 2 else 0.36
            for s, L in ((-1, off), (1, 1 - off)): self.box((W * L * 0.97, D * self.r.uniform(0.97, 1.03), h * 0.97), (X + s * (W / 2 - W * L / 2), y, z0 + i * h), paint=br[self.r.randrange(3)])
        self.box((w * 1.14, d * 1.18, 0.17), (x, y, z1), paint=self.st.foot); [self.cyl(0.15, 0.12, 0.28, (x + s * w * 0.27, y, z1 + 0.16), n=7, paint=br[1]) for s in (-1, 1)]
    def buttress(self, x, y, h, out=0.5, w=0.55, side=-1, studs=True):
        """The inn's great splayed corner post, spreading at its foot, diamonds let into it."""
        N = 6; pts = [(x + side * out * (1 - i / N) ** 2, h * i / N) for i in range(N + 1)]
        for (a, za), (b, zb) in zip(pts, pts[1:]): self.mesh([(p + q * w / 2 * f, y + e, z) for p, z, f in ((a, za, 1.15 - za / h * 0.35), (b, zb, 1.15 - zb / h * 0.35)) for q, e in ((-1, -w * 0.45), (1, -w * 0.45), (1, w * 0.45), (-1, w * 0.45))], [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], self.S.wood if self.S.boards else BUTTR)
        if studs:
            for i in range(1, N): a, z = pts[i]; self.box((0.17, 0.07, 0.17), (a, y - w * 0.47, z - 0.12), rot=(0, 45, 0), paint=self.S.dark)
    def door(self, x, y, z, w=0.9, h=1.65, wood=None, open_=False):
        """A plank door in a heavy frame, strapped in iron (or standing `open_`, dark within)."""
        S = self.S; self.box((w + 0.36, 0.26, h + 0.18), (x, y - 0.02, z), paint=S.wood)
        self.box((w, 0.3, h), (x, y - 0.03, z), paint=VOID if open_ else (wood or S.dark))
        if open_: self.box((w * 0.9, 0.09, h * 0.96), (x - w * 0.72, y - 0.42, z), rot=(0, 0, 62), paint=wood or S.dark)
        else: [self.box((w * 0.86, 0.34, 0.08), (x, y - 0.03, z + h * q), paint=IRON) for q in (0.22, 0.74)]; [self.box((0.03, 0.33, h), (x + q * w / 6, y - 0.03, z), paint=VOID) for q in (-1, 1)]; self.ball(0.06, (x + w * 0.33, y - 0.22, z + h * 0.5), paint=GOLD, sub=1)
    def shutters(self, x, y, z, w=0.75, h=0.7):
        """A lattice window between open shutters, each with its cut moon."""
        S = self.S; self.box((w + 0.3, 0.2, h + 0.26), (x, y, z - 0.13), paint=S.wood); self.box((w, 0.28, h), (x, y, z), paint=S.glass)
        for i in range(3): [self.box((0.045, 0.32, h * 1.02), (x + (i - 1) * w * 0.3, y, z), rot=(0, q * 24, 0), paint=S.dark) for q in (-1, 1)]
        for s in (-1, 1): self.box((w * 0.46, 0.1, h + 0.1), (x + s * (w * 0.78), y - 0.16, z - 0.05), rot=(0, 0, s * 20), paint=S.wood); self.ball(0.08, (x + s * w * 0.78, y - 0.22, z + h * 0.55), scale=(1, 0.5, 1.3), paint=S.dark, sub=1)
        self.box((w + 0.7, 0.36, 0.12), (x, y - 0.06, z - 0.18), paint=S.wood)
    def lantern(self, x, y, z, s=1.0, light=None): self.box((0.2 * s, 0.2 * s, 0.26 * s), (x, y, z), paint=light or GLASSW); self.cyl(0.19 * s, 0.03 * s, 0.17 * s, (x, y, z + 0.26 * s), n=4, rot=(0, 0, 45), paint=IRON); self.box((0.26 * s, 0.26 * s, 0.05), (x, y, z - 0.04), paint=IRON); [self.box((0.035 * s, 0.035 * s, 0.26 * s), (x + a * 0.1 * s, y + b * 0.1 * s, z), paint=IRON) for a in (-1, 1) for b in (-1, 1)]
    def flowers(self, x, y, z, w=0.8, col=None):
        self.box((w, 0.26, 0.22), (x, y, z), paint=self.S.wood); [self.ball(0.14, (x + (i / 3 - 0.5) * w * 0.8, y, z + 0.26), paint=BUSH, sub=1, jitter=0.03) for i in range(4)]; [self.ball(0.065, (x + (i / 5 - 0.5) * w * 0.85, y - 0.08 + 0.1 * (i % 2), z + 0.39), paint=col or REDCLOTH, sub=1) for i in range(6)]
    def sack(self, x, y, z=0, s=0.32): self.lathe([(s * 0.75, 0), (s, s * 0.45), (s * 0.85, s * 1.1), (s * 0.3, s * 1.45), (s * 0.42, s * 1.7)], (x, y, z), 9, SACKCLOTH); self.cyl(s * 0.36, s * 0.36, 0.05, (x, y, z + s * 1.42), n=8, paint=STITCHROPE)
    def cratex(self, x, y, s=0.7, turn=0, z=0):
        """A plank crate, its edges battened and a cross on each face."""
        m = self.mark(); self.box((s * 0.94, s * 0.94, s * 0.94), (0, 0, 0.02), paint=PLANK)
        for a in range(4): q = self.mark(); [self.box((0.12, 0.12, s + 0.02), (e * (s / 2 - 0.035), -s / 2 + 0.035, 0), paint=TIMBER) for e in (-1, 1)]; [self.box((s, 0.1, 0.1), (0, -s / 2 + 0.02, h), paint=TIMBER) for h in (0, s - 0.1)]; self.box((0.09, 0.07, s * 1.15), (-s * 0.37, -s / 2 + 0.01, 0.06), rot=(0, 45, 0), paint=TIMBER); self.group(q, rot=(0, 0, 90 * a))
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, z))
    def lionhead(self, x, y, z, s=0.4, paint=None):
        """The Alliance's gold lion, facing -Y: a ragged mane, a brow, muzzle and eyes, a small crown."""
        G = paint or GOLD; pts = [(cos(tau * i / 16) * s * (1.0 if i % 2 else 0.74), sin(tau * i / 16) * s * (1.1 if i % 2 else 0.82)) for i in range(16)]
        self.prism([(x + a, z + b) for a, b in pts], y - 0.05, y + 0.03, G); self.prism([(x - s * 0.42, z + s * 0.4), (x + s * 0.42, z + s * 0.4), (x + s * 0.3, z - s * 0.5), (x, z - s * 0.72), (x - s * 0.3, z - s * 0.5)], y - 0.1, y, P('#e0ba58', '#f0d078', 0.9, 0.08))
        [self.box((s * 0.18, 0.05, s * 0.1), (x + q * s * 0.2, y - 0.11, z + s * 0.08), rot=(0, q * 18, 0), paint=BLUECLOTH) for q in (-1, 1)]; self.box((s * 0.2, 0.05, s * 0.14), (x, y - 0.11, z - s * 0.3), paint=BLUECLOTH); self.box((s * 0.36, 0.05, s * 0.05), (x, y - 0.11, z - s * 0.48), paint=BLUECLOTH)
        self.prism([(x - s * 0.36, z + s * 1.0), (x + s * 0.36, z + s * 1.0), (x + s * 0.44, z + s * 1.4), (x + s * 0.18, z + s * 1.18), (x, z + s * 1.5), (x - s * 0.18, z + s * 1.18), (x - s * 0.44, z + s * 1.4)], y - 0.05, y + 0.03, G)
    def banner(self, x, y, z, w=0.85, h=1.7, cloth=None, lion=True, rod=True):
        """A long banner hung from a rod, gold-edged, cut to three points."""
        c = cloth or BLUECLOTH; out = [(-w / 2, h), (w / 2, h), (w / 2, h * 0.16), (w * 0.27, h * 0.02), (w * 0.14, h * 0.15), (0, 0), (-w * 0.14, h * 0.15), (-w * 0.27, h * 0.02), (-w / 2, h * 0.16)]
        self.prism([(x + a * 1.12, z + b * 1.03 - h * 0.03) for a, b in out], y - 0.03, y + 0.03, GOLD); self.prism([(x + a * 0.96, z + b * 0.985 + h * 0.01) for a, b in out], y - 0.07, y + 0.0, c)
        if lion: self.lionhead(x, y - 0.08, z + h * 0.52, w * 0.33)
        if rod: self.cyl(0.05, 0.05, w * 1.35, (x - w * 0.675, y, z + h + 0.02), rot=(0, 90, 0), n=6, paint=TIMBER_D); [self.ball(0.08, (x + q * w * 0.68, y, z + h + 0.02), paint=GOLD, sub=1) for q in (-1, 1)]

# ---- the shared buildings, in each dress ----
def inn(name, S, seed):
    """The Human inn: one long roof sagging like a saddle, sweeping up at the right into a tall bell-cast gable that comes forward, its
    pale beam-end at the peak; splayed corner posts let with diamonds, an arched window over a shuttered lattice one, a gabled timber
    porch, a brick chimney up its left end, a signboard, lamps."""
    k = HTown(name, seed, S); y = 0.95; W, D, H = 7.4, 3.3, 2.7; F = y - D / 2; X = 1.75; G = F - 1.0
    k.footing(W, D, 0.4, 0, y, 0.3); k.frame(W, D, H - 0.5, 0, y, 0.1, n=6, nd=3); k.box((W + 0.3, 0.42, 0.34), (0, F - 0.1, 1.42), paint=S.wood)
    k.across(D / 2, H, 2.35, -W / 2 - 0.4, W / 2 + 0.4, y, S.roof, rows=7, sag=1.0, lift=0.35, over=0.55, ends=S.wall)
    # (The tall gable, forward at the right.)
    gw = 3.3; k.footing(gw, 1.6, 0.4, X, G + 0.7, 0.3); k.frame(gw, 1.7, 2.75, X, G + 0.85, 0.1, n=4, nd=2, brace=False); k.box((gw + 0.2, 0.4, 0.34), (X, G - 0.05, 1.5), paint=S.wood)
    m = k.mark(); k.pitched(gw / 2, 3.0, 2.75, -0.55, 3.3, S.roof, rows=8, bow=-0.22, sag=0.12, lift=0.2, over=0.62, ends=S.wall); k.at(m, X, G)
    g = G - 0.33 + 0.02; k.box((gw + 0.1, 0.24, 0.24), (X, g, 3.02), paint=S.wood); [k.box((0.2, 0.2, 1.35), (X + s * 0.78, g, 3.1), rot=(0, -s * 14, 0), paint=S.wood) for s in (-1, 1)]; k.box((1.3, 0.22, 0.2), (X, g, 4.28), paint=S.wood); k.window(X, g, 4.55, 0.4, 0.34, S.wood, S.glass)
    k.bigwindow(X, G - 0.12, 2.0, 1.05, 1.5, S.glass, S.wood); k.shutters(X, G - 0.02, 0.62, 0.95, 0.72); k.box((0.42, 1.1, 0.5), (X, G - 0.6, 5.45), rot=(8, 0, 0), paint=ENDGRAIN, bevel=0.05); [k.cyl(r, r, 0.03, (X, G - 1.13, 5.62), rot=(98, 0, 0), n=10, paint=BUTTR_D if i % 2 == 0 else ENDGRAIN) for i, r in enumerate((0.17, 0.11, 0.05))]
    k.buttress(X + gw / 2 + 0.12, G - 0.02, 3.1, 0.6, 0.6, 1); k.buttress(X - gw / 2 - 0.02, G - 0.02, 2.9, 0.12, 0.42, -1); k.buttress(-W / 2 + 0.05, F - 0.12, 2.6, 0.45, 0.52, -1); k.buttress(-W / 2 + 0.05, y + D / 2, 2.6, 0.45, 0.52, -1, False); k.buttress(W / 2 - 0.05, y + D / 2, 2.6, 0.45, 0.52, 1, False)
    k.stack(-W / 2 + 0.2, y - 0.1, 0, 5.35, 0.95, 1.05)
    [k.box((0.36, 0.7, 0.36), (x, F - 0.25, 2.35), rot=(20, 0, 0), paint=ENDGRAIN, bevel=0.04) for x in (-2.75, -0.55)]; k.window(-0.35, F - 0.06, 1.95, 0.55, 0.5, S.wood, S.glass); k.window(-2.7, F - 0.06, 0.75, 0.55, 0.5, S.wood, S.glass)
    # (The porch.)
    x = -1.35; k.box((1.9, 1.7, 0.2), (x, F - 0.85, 0), paint=k.st.trim); k.door(x, F - 0.08, 0.2, 0.85, 1.45, open_=True)
    for s in (-1, 1): [k.box((0.2, 0.2, 1.5), (x + s * 0.88, F - dy, 0.18), paint=S.wood) for dy in (0.35, 1.6)]; k.box((0.12, 1.3, 0.6), (x + s * 0.88, F - 0.97, 0.18), paint=S.wall if S.boards else S.wood); k.box((0.18, 1.45, 0.14), (x + s * 0.88, F - 0.97, 0.76), paint=S.wood); k.box((0.13, 0.13, 0.7), (x + s * 0.68, F - 1.62, 1.1), rot=(0, s * 42, 0), paint=S.wood)
    k.box((2.0, 0.2, 0.18), (x, F - 1.6, 1.62), paint=S.wood); m = k.mark(); k.pitched(0.95, 1.7, 0.8, -1.95, 0.2, S.roof, rows=3, over=0.3, ends=S.wood, bow=0.2); k.at(m, x, F); k.box((1.5, 0.4, 0.12), (x, F - 1.95, 0), paint=k.st.foot)
    k.lantern(x + 1.15, F - 1.75, 1.35, 1.0); k.box((0.09, 0.09, 1.35), (x + 1.15, F - 1.75, 0), paint=IRON)
    # (The sign, barrels, a bush.)
    k.box((0.12, 0.12, 2.3), (-3.75, -2.0, 0), paint=S.wood); k.box((1.0, 0.1, 0.1), (-3.3, -2.0, 2.1), paint=S.wood); k.box((0.7, 0.09, 0.62), (-3.2, -2.0, 1.4), paint=S.wood); k.lionhead(-3.2, -2.05, 1.68, 0.2); [k.tube([(-3.2 + s * 0.25, -2.0, 2.1), (-3.2 + s * 0.25, -2.0, 2.0)], 0.02, IRON, n=4) for s in (-1, 1)]
    [k.cask(3.05 + i * 0.52, -1.95, 0.0 + 0.0, 0.27, 0.62, lie=True) for i in range(2)]; k.cask(3.31, -1.95, 0.46, 0.27, 0.62, lie=True)
    if S.bush: k.ball(0.45, (0.55, G - 0.35, 0.3), scale=(1.1, 0.8, 0.8), paint=S.bush, sub=2, jitter=0.1)
    return k

def smithy(name, S, seed):
    """The blacksmith's: a great pot-bellied forge of riveted plate bound in bands, a fat crooked chimney elbowed out of its front over a
    glowing grate, and against it the smith's gabled shop with its open bay, anvil, bellows and racks."""
    k = HTown(name, seed, S); X, Y = -1.55, 0.55; prof = [(1.95, 0), (2.02, 0.5), (1.95, 1.4), (1.72, 2.3), (1.3, 3.0), (0.85, 3.5), (0.6, 3.75)]
    k.lathe([(2.25, 0), (2.2, 0.3), (2.05, 0.42)], (X, Y, 0), 14, k.st.tones[0]); k.lathe(prof, (X, Y, 0.1), 14, S.metal)
    def r_at(z): return next(a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) for a, b in zip(prof, prof[1:]) if a[1] <= z <= b[1])
    for i in range(7):   # the riveted ribs
        a = rad(-90 + i * 360 / 7 + 26); k.tube([(X + cos(a) * (r + 0.03), Y + sin(a) * (r + 0.03), z + 0.1) for r, z in prof[:-1]], [0.15, 0.15, 0.14, 0.13, 0.11, 0.09], S.band, n=4)
        for z in (0.35, 0.95, 1.55, 2.15, 2.7): r = r_at(z) + 0.15; k.ball(0.07, (X + cos(a) * r, Y + sin(a) * r, z + 0.1), paint=STUD_M, sub=1)
    for z, h in ((1.0, 0.16), (2.25, 0.14)): k.ring(r_at(z) + 0.06, z + 0.1, h, (X, Y), n=14, paint=S.band)
    F = Y - 2.0; k.box((1.35, 0.35, 0.62), (X - 0.1, F + 0.02, 0.55), paint=S.band); k.box((1.1, 0.42, 0.4), (X - 0.1, F + 0.02, 0.66), paint=EMBER_G); [k.box((0.08, 0.5, 0.42), (X - 0.1 + i * 0.22, F + 0.02, 0.65), paint=IRON) for i in (-2, -1, 0, 1, 2)]; [k.ball(0.055, (X - 0.1 + a * 0.6, F - 0.18, 0.61 + b * 0.48), paint=STUD_M, sub=1) for a in (-1, 1) for b in (0, 1)]
    # (The chimney: out of its brow, an elbow, up.)
    P0 = [(X + 0.15, Y - 1.1, 2.15), (X + 0.15, Y - 1.75, 2.3), (X + 0.18, Y - 1.95, 2.75), (X + 0.1, Y - 1.8, 3.6), (X + 0.0, Y - 1.72, 4.7)]; k.tube(P0, [0.5, 0.5, 0.5, 0.47, 0.44], S.metal, n=10)
    for i, r in ((1, 0.58), (3, 0.53)): k.tube([Vector(P0[i]) - (Vector(P0[i + 1]) - Vector(P0[i - 1])).normalized() * 0.08, Vector(P0[i]) + (Vector(P0[i + 1]) - Vector(P0[i - 1])).normalized() * 0.08], r, S.band, n=10)
    k.cyl(0.66, 0.66, 0.34, (X, Y - 1.72, 4.6), n=10, paint=S.band); k.cyl(0.42, 0.42, 0.05, (X, Y - 1.72, 4.92), n=10, paint=SOOT); [k.ball(0.06, (X + cos(a) * 0.68, Y - 1.72 + sin(a) * 0.68, 4.77), paint=STUD_M, sub=1) for a in (tau * i / 8 for i in range(8))]
    k.lathe([(0.66, 3.8), (0.62, 3.95), (0.2, 4.1), (0.02, 4.12)], (X, Y, 0), 12, S.band)
    # (The shop.)
    cx, cy, w, d, h = 1.75, 0.9, 3.4, 3.2, 1.75; f = cy - d / 2; k.footing(w, d, 0.4, cx, cy, 0.35); k.frame(w, d, h - 0.3, cx, cy, 0.1, n=3, nd=3)
    k.box((1.75, 0.5, 1.42), (cx - 0.4, f - 0.02, 0.35), paint=VOID); k.box((2.0, 0.34, 0.22), (cx - 0.4, f - 0.12, 1.65), paint=S.wood); k.box((2.0, 0.4, 0.3), (cx - 0.4, f - 0.1, 0.1), paint=k.st.trim)
    k.across(d / 2, h, 1.75, cx - w / 2 - 0.45, cx + w / 2 + 0.4, cy, S.roof, rows=5, sag=0.25, lift=0.35, over=0.6, ends=S.wall, bow=-0.08)
    m = k.mark(); k.box((1.0, 0.9, 0.75), (0, 0, 0), paint=S.wall); k.window(0, -0.46, 0.14, 0.5, 0.42, S.wood, S.glass); k.pitched(0.5, 0.68, 0.6, -0.72, 0.9, S.roof, rows=2, over=0.24, ends=S.wall); k.at(m, cx + 0.45, f + 0.6, h + 0.45)
    # (An awning over the bay, the anvil on its stump, a rack of blades, a trough.)
    [k.box((0.16, 0.16, 1.55), (x, f - 1.35, 0), paint=S.wood) for x in (cx - 1.35, cx + 0.55)]; k.box((2.15, 1.55, 0.09), (cx - 0.4, f - 0.72, 1.5), rot=(15, 0, 0), paint=S.wood); [k.box((0.38, 1.6, 0.1), (cx - 1.28 + i * 0.44, f - 0.74, 1.58 + 0.03 * (i % 2)), rot=(15, 0, 0), paint=S.roof.rows[i % 2]) for i in range(5)]
    k.stump(cx - 0.75, f - 1.85, 0.27, 0.42); ax, ay = cx - 0.75, f - 1.85; k.box((0.3, 0.24, 0.2), (ax, ay, 0.42), paint=IRONB, taper=0.7); k.box((0.62, 0.26, 0.16), (ax, ay, 0.6), paint=IRONB); k.cyl(0.11, 0.01, 0.36, (ax + 0.3, ay, 0.69), rot=(0, 90, 0), n=6, paint=IRONB); k.box((0.07, 0.42, 0.07), (ax - 0.06, ay, 0.79), rot=(0, 0, 25), paint=TIMBER); k.box((0.17, 0.14, 0.13), (ax - 0.15, ay - 0.18, 0.77), rot=(0, 0, 25), paint=IRONB)
    k.box((1.0, 0.45, 0.42), (cx + 1.25, f - 0.6, 0), paint=S.wood); k.box((0.84, 0.32, 0.05), (cx + 1.25, f - 0.6, 0.4), paint=WATERB)
    [k.box((0.07, 0.05, 0.85), (cx + 1.15 + i * 0.2, f - 0.2, 0.75), rot=(4, 0, 0), paint=STUD_M) for i in range(3)]; [k.box((0.2, 0.07, 0.06), (cx + 1.15 + i * 0.2, f - 0.2, 0.86), paint=GOLD) for i in range(3)]; k.box((0.8, 0.1, 0.1), (cx + 1.35, f - 0.14, 1.3), paint=S.wood)
    k.logs(-0.1, -2.35, 2, 0.8, 0.13, 80); k.cratex(-3.35, -1.55, 0.6, 14); return k

def farm(name, S, seed, side=1, dress='flowers'):
    """The farmhouse: low walls on a battered footing under one huge sagging roof, an eyebrow dormer over the door, a stout shouldered
    chimney at its end."""
    k = HTown(name, seed, S); T = S.thatch; W, D, H = 4.9, 3.3, 1.55; y = 0.35; F = y - D / 2; Z = 0.45; tz = Z + H
    k.footing(W, D, Z + 0.1, 0, y, 0.55); k.frame(W, D, H - 0.32, 0, y, Z, n=5, nd=3); k.buttress(-W / 2, F - 0.02, tz, 0.3, 0.42, -1); k.buttress(W / 2, F - 0.02, tz, 0.3, 0.42, 1)
    th = T is GOLDTHATCH; k.across(D / 2, tz - 0.05, 2.15, -W / 2 - 0.6, W / 2 + 0.6, y, T, rows=5 if th else 7, sag=0.4, lift=0.35, over=0.72, ends=S.wall, bow=0.25 if th else -0.06)
    if th: [k.tube([(x, y - 0.5, tz + 1.55 - 0.4 * (1 - (x / 3.1) ** 2)), (x + 0.62, y - 0.5, tz + 1.55 - 0.4 * (1 - ((x + 0.62) / 3.1) ** 2))], 0.055, STITCHROPE, n=4) for x in (-2.48, -1.86, -1.24, -0.62, 0, 0.62, 1.24, 1.86)]; [k.tube([(x, y - 0.42, tz + 1.62 - 0.4 * (1 - (x / 3.1) ** 2)), (x + 0.3, y - 0.62, tz + 1.4 - 0.4 * (1 - (x / 3.1) ** 2))], 0.04, STITCHROPE, n=4) for x in (-2.3, -1.5, -0.7, 0.1, 0.9, 1.7)]
    m = k.mark(); k.box((1.25, 1.2, 0.8), (0, 0, 0), paint=S.wall); k.bigwindow(0, -0.6, 0.08, 0.62, 0.66, S.glass, S.wood); k.pitched(0.62, 0.62, 0.55, -0.85, 1.35, T, rows=3, over=0.3, ends=S.wall, bow=0.5); k.at(m, -side * 0.0, F + 0.35, tz + 0.42)
    k.door(0, F - 0.07, Z, 0.85, 1.32); [k.box((1.35 + 0.25 * i, 0.36, Z - 0.15 * i), (0, F - 0.4 - 0.32 * i, 0), paint=k.st.tones[i % 3], bevel=0.03) for i in range(3)]; k.window(-1.55, F - 0.08, Z + 0.55, 0.62, 0.58, S.wood, S.glass); k.window(1.55, F - 0.08, Z + 0.55, 0.62, 0.58, S.wood, S.glass)
    k.stack(side * (W / 2 + 0.32), y + 0.3, 0, 4.75, 0.85, 0.95); m = k.mark(); k.window(0, 0, 0, 0.5, 0.5, S.wood, S.glass, side=True); k.at(m, -side * (W / 2 + 0.04), y, Z + 0.6)
    if dress == 'flowers': k.flowers(-1.55, F - 0.35, Z + 0.12); k.flowers(1.55, F - 0.35, Z + 0.12, col=GOLD); k.barrel(-side * 2.55, F - 0.35, 0.3); k.bush(side * 2.5, F - 0.45, 0.35)
    if dress == 'wood': k.logs(-side * 1.75, F - 0.85, 3, 0.9, 0.13, 90); k.stump(side * 1.9, F - 0.8, 0.27, 0.4); k.box((0.07, 0.07, 0.75), (side * 1.9, F - 0.8, 0.4), rot=(0, 24, 0), paint=TIMBER); k.box((0.3, 0.06, 0.2), (side * 1.86, F - 0.8, 0.42), rot=(0, 24, 0), paint=IRONB)
    if dress == 'hay': [k.box((0.75, 0.48, 0.42), (-side * 2.0 + dx, F - 0.75 + dy, z), rot=(0, 0, t), paint=HAYGOLD, bevel=0.05) for dx, dy, z, t in ((0, 0, 0, 8), (0.75 * side, 0.05, 0, -6), (0.35 * side, 0, 0.42, 14))]; k.barrel(side * 2.0, F - 0.6, 0.32); k.sack(side * 1.45, F - 0.75)
    if dress == 'pumpkins': [k.pumpkin(-side * 1.9 + dx, F - 0.8 + dy, r) for dx, dy, r in ((0, 0, 0.27), (0.6 * side, -0.1, 0.22), (0.25 * side, 0.35, 0.2))]; k.barrel(side * 1.9, F - 0.55, 0.32); k.lantern(side * 1.0, F - 0.3, Z + 1.1, 0.9, S.glass)
    if dress == 'crates': k.cratex(-side * 2.1, F - 0.7, 0.6, 12); k.cratex(-side * 1.45, F - 0.85, 0.45, -14); k.sack(side * 1.7, F - 0.65); k.sack(side * 2.15, F - 0.5)
    return k

def twostory(name, S, seed, side=1, dress='crates'):
    """The two-storey house: a stone-footed lower floor, a jettied timbered one leaning out over it on brackets, two swooping roofs that
    cross, turned up at their ends, and a brick chimney out of the crossing."""
    k = HTown(name, seed, S); T = S.thatch; W, D = 4.5, 3.2; y = 0.45; F = y - D / 2; Z = 0.4; H1, H2 = 1.6, 1.3; gx = -side * 1.15; G = F - 0.75
    k.footing(W, D, Z + 0.1, 0, y, 0.5); k.frame(W, D, H1, 0, y, Z, n=4, nd=3, brace=False); k.footing(2.1, 1.0, Z + 0.1, gx, G + 0.45, 0.3); k.frame(2.1, 1.2, H1, gx, G + 0.6, Z, n=3, nd=2, brace=False)
    U = Z + H1; k.frame(W + 0.45, D + 0.4, H2 - 0.32, 0, y, U, n=5, nd=3); k.frame(2.45, 1.35, H2 - 0.2, gx, G + 0.45, U, n=3, nd=2, brace=False)
    [k.box((0.18, 0.55, 0.18), (x, (G if abs(x - gx) < 1.1 else F) - 0.12, U - 0.42), rot=(-40, 0, 0), paint=S.wood) for x in (gx - 0.95, gx + 0.95, side * 0.55, side * 2.05)]
    top = U + H2; k.across((D + 0.4) / 2, top, 1.5, -W / 2 - 0.75, W / 2 + 0.75, y, T, rows=6, sag=0.55, lift=0.6, over=0.55, ends=S.wall, bow=-0.12)
    m = k.mark(); k.pitched(1.22, top, 1.5, -0.65, 2.6, T, rows=5, sag=0.2, lift=0.45, over=0.5, ends=S.wall, bow=-0.12); k.at(m, gx, G - 0.2); k.box((1.5, 0.2, 0.16), (gx, G - 0.52, top + 0.35), paint=S.wood); k.box((0.18, 0.22, 0.75), (gx, G - 0.52, top + 0.4), paint=S.wood)
    k.window(gx, G - 0.24, U + 0.45, 0.95, 0.62, S.wood, S.glass); k.shutters(gx, G - 0.06, Z + 0.5, 0.75, 0.62); k.window(side * 1.35, F - 0.26, U + 0.42, 0.7, 0.6, S.wood, S.glass); k.window(side * 1.95, F - 0.06, Z + 0.55, 0.5, 0.55, S.wood, S.glass)
    k.door(side * 0.75, F - 0.07, Z, 0.8, 1.32); [k.box((1.25 + 0.2 * i, 0.34, Z - 0.13 * i), (side * 0.75, F - 0.35 - 0.3 * i, 0), paint=k.st.tones[i % 3], bevel=0.03) for i in range(3)]; k.lantern(side * 0.75 + 0.7, F - 0.35, 1.45, 0.9, S.glass)
    k.stack(side * 0.55, y + 0.5, top - 0.2, top + 2.05, 0.72, 0.72); m = k.mark(); k.window(0, 0, 0, 0.6, 0.55, S.wood, S.glass, side=True); k.at(m, side * (W / 2 + 0.25), y, U + 0.42)
    if dress == 'crates': k.cratex(side * 2.35, F - 0.75, 0.6, 14); k.barrel(side * 1.75, F - 0.95, 0.28)
    if dress == 'flowers': k.flowers(gx, G - 0.45, U + 0.12, 1.0); k.bush(side * 2.3, F - 0.5, 0.35); k.barrel(side * 1.7, F - 0.7, 0.28)
    if dress == 'sacks': k.sack(side * 1.75, F - 0.7); k.sack(side * 2.15, F - 0.55); k.barrel(side * 2.55, F - 0.35, 0.28)
    return k

def stable(name, S, seed):
    """The stable: a long roof bowed like an upturned boat over a boarded loft with one wide window, open stalls beneath on stout posts, and
    a lean-to at its side for the feed."""
    k = HTown(name, seed, S); T = S.thatch; W, D = 3.9, 4.2; x = -0.75; y = 0.5; F = y - D / 2; H = 1.95
    k.box((W + 0.4, D + 0.3, 0.14), (x, y, 0), paint=EARTH); [k.box((0.36, 0.36, H), (x + a * W / 2, y + b * D / 2, 0.1), paint=S.wood) for a in (-1, 0, 1) for b in (-1, 1)]; [k.box((0.62, 0.62, 0.45), (x + a * W / 2, y + b * D / 2, 0), paint=k.st.trim, taper=0.85) for a in (-1, 0, 1) for b in (-1, 1)]
    k.box((W, 0.16, H), (x, y + D / 2 - 0.05, 0.1), paint=S.wall); [k.box((0.14, D, 0.95), (x + a * W / 2, y, 0.12), paint=S.wall) for a in (-1, 0, 1)]; [k.box((0.24, D + 0.2, 0.14), (x + a * W / 2, y, 1.05), paint=S.wood) for a in (-1, 0, 1)]; k.box((W - 0.3, D - 0.6, 1.3), (x, y + 0.45, 0.12), paint=VOID)
    k.box((W + 0.45, 0.34, 0.3), (x, F, H - 0.05), paint=S.wood); k.box((W + 0.45, 0.34, 0.3), (x, y + D / 2, H - 0.05), paint=S.wood); [k.box((0.18, 0.2, 0.75), (x + c * W / 2 + s * 0.3, F, H - 0.72), rot=(0, s * 42, 0), paint=S.wood) for c in (-1, 0, 1) for s in (-1, 1) if abs(c + s) < 2]
    m = k.mark(); k.pitched(W / 2, H + 0.15, 1.85, -D / 2 - 0.6, D / 2 + 0.45, T, rows=7, bow=0.7, sag=-0.3, lift=0.0, over=0.45, ends=S.wall); k.at(m, x, y)
    g = F - 0.28; k.box((1.8, 0.2, 0.18), (x, g, H + 1.28), paint=S.wood); [k.box((0.16, 0.2, 1.1), (x + s * 0.95, g, H + 0.2), paint=S.wood) for s in (-1, 1)]; k.window(x, g, H + 0.48, 1.25, 0.6, S.wood, S.glass)
    for s in (-1, 1):   # half doors, and straw behind
        k.box((W / 2 - 0.45, 0.12, 0.85), (x + s * W / 4, F - 0.02, 0.14), paint=S.wood); [k.box((W / 2 - 0.4, 0.18, 0.1), (x + s * W / 4, F - 0.03, z), paint=S.dark) for z in (0.24, 0.8)]; k.box((0.1, 0.17, W / 2 - 0.6), (x + s * W / 4 - 0.5, F - 0.03, 0.3), rot=(0, 62, 0), paint=S.dark); k.box((1.2, 0.6, 0.35), (x + s * W / 4, F + 0.35, 0.8), paint=HAYGOLD, taper=0.7, jitter=0.06)
    # (The lean-to.)
    lx = x + W / 2 + 1.0; [k.box((0.24, 0.24, 1.5), (lx + 0.85, yy, 0.1), paint=S.wood) for yy in (y - 1.2, y + 1.2)]; [k.box((0.48, 0.48, 0.35), (lx + 0.85, yy, 0), paint=k.st.trim) for yy in (y - 1.2, y + 1.2)]; m = k.mark(); k.box((2.3, 3.0, 0.1), (0, 0, 0), paint=S.dark)
    for r in range(4): [k.box((0.62, 0.55, 0.09), (-0.88 + r * 0.56, -1.3 + i * 0.52, 0.1 + 0.05 * (3 - r) * 0.5 + 0.03 * (i % 2)), paint=T.rows[(i + r) % 2]) for i in range(6)]
    k.group(m, rot=(0, 17, 0)); k.group(m, loc=(lx, y, 1.72)); k.box((0.2, 2.8, 0.18), (lx + 0.85, y, 1.5), paint=S.wood)
    [k.box((0.8, 0.5, 0.42), (lx + dx, y + dy, z), rot=(0, 0, t), paint=HAYGOLD, bevel=0.05) for dx, dy, z, t in ((-0.1, 0.6, 0.02, 4), (-0.05, 0.05, 0.02, -5), (-0.1, 0.35, 0.44, 8))]
    k.box((1.3, 0.5, 0.42), (lx - 0.1, F - 0.5, 0), paint=S.wood); k.box((1.1, 0.34, 0.05), (lx - 0.1, F - 0.5, 0.4), paint=WATERB); k.barrel(x - W / 2 - 0.45, F + 0.1, 0.3); k.tube([(x - 0.95, F - 0.65, 0.05), (x - 0.75, F - 0.25, 1.3)], 0.035, TIMBER, n=5); [k.tube([(x - 0.95 + q * 0.1, F - 0.65, 0.05), (x - 0.99 + q * 0.12, F - 0.76, -0.02 + 0.03)], 0.02, IRON, n=4) for q in (-1, 0, 1)]
    return k

def lumbermill(name, S, seed):
    """The lumber mill: a hog-backed roof with a little bell-turret astride it and a great eyebrow window in its brow, over an open floor
    walled knee-high in stone, where a toothed blade stands in its bench; logs stacked and a stump by."""
    k = HTown(name, seed, S); W, D, H = 6.4, 3.8, 2.0; y = 0.85; F = y - D / 2; T = S.roof
    k.box((W + 0.1, D + 0.1, 0.35), (0, y, 0), paint=S.wood); k.wall((-W / 2, F), (-1.0, F), 0, 0.85, 2, 3, thick=0.45, top=k.st.trim); k.wall((1.0, F), (W / 2, F), 0, 0.85, 2, 3, thick=0.45, top=k.st.trim); k.wall((W / 2, F), (W / 2, y + D / 2), 0, 0.85, 2, 4, thick=0.45, top=k.st.trim); k.wall((-W / 2, y + D / 2), (-W / 2, F), 0, 0.85, 2, 4, thick=0.45, top=k.st.trim)
    k.box((W, 0.2, H), (0, y + D / 2 - 0.05, 0.1), paint=S.wall); k.box((W - 0.5, 1.4, H - 0.45), (0, y + 1.1, 0.35), paint=VOID)
    for a in (-1, -0.32, 0.32, 1): k.box((0.42, 0.42, H + 0.1), (a * W / 2, F, 0), paint=S.wood); k.box((0.42, 0.42, H + 0.1), (a * W / 2, y + D / 2, 0), paint=S.wood); [k.box((0.17, 0.2, 0.7), (a * W / 2 + s * 0.34, F, H - 0.68), rot=(0, s * 42, 0), paint=S.wood) for s in (-1, 1) if abs(a) < 1 or s * a < 0]
    k.box((W + 0.6, 0.34, 0.3), (0, F, H), paint=S.wood); k.box((W + 0.6, 0.34, 0.3), (0, y + D / 2, H), paint=S.wood)
    k.across(D / 2, H + 0.15, 1.95, -W / 2 - 0.45, W / 2 + 0.45, y, T, rows=8, bow=0.65, sag=-0.15, over=0.5, ends=S.wall); [k.window(0, 0, 0, 0.1, 0.1) for _ in ()]
    m = k.mark(); k.box((1.9, 1.3, 1.2), (0, 0.2, 0), paint=S.wall); k.bigwindow(0, -0.5, 0.16, 1.25, 1.15, S.glass, S.wood); k.pitched(0.98, 0.72, 0.95, -0.8, 1.5, T, rows=5, over=0.22, bow=0.95, ends=S.wall); k.at(m, 1.55, F + 0.45, H + 0.42)
    # (The bell-turret.)
    m = k.mark(); k.box((0.95, 0.8, 0.3), (0, 0, 0), paint=S.wood); [k.box((0.15, 0.15, 1.05), (a * 0.36, b * 0.3, 0.25), rot=(b * 5, -a * 5, 0), paint=S.wood) for a in (-1, 1) for b in (-1, 1)]; k.lathe([(0.24, 0), (0.17, 0.14), (0.12, 0.3), (0.03, 0.36)], (0, 0, 0.7), 10, GOLD); k.hip(0.95, 0.85, 1.3, 0.55, T, rows=2, over=0.2, curve=0.1); k.at(m, -1.1, y, H + 2.0)
    # (The saw in its bench, a log on it, planks and logs.)
    k.box((1.7, 0.75, 0.6), (0, F - 0.35, 0.05), paint=S.wood); k.box((1.85, 0.85, 0.1), (0, F - 0.35, 0.62), paint=PLANK); m = k.mark(); k.prism([(cos(tau * i / 24) * (0.52 if i % 2 else 0.43), sin(tau * i / 24) * (0.52 if i % 2 else 0.43)) for i in range(24)], -0.035, 0.035, STUD_M); k.cyl(0.12, 0.12, 0.12, (0, 0.06, 0), rot=(90, 0, 0), n=8, paint=IRONB); k.at(m, 0.1, F - 0.4, 0.78); m = k.mark(); k.cyl(0.2, 0.2, 1.1, (0, 0, 0), rot=(0, 90, 0), n=9, paint=TIMBER); k.at(m, -1.15, F - 0.2, 0.92)
    k.logs(-2.7, F - 1.05, 3, 1.5, 0.21, 82); [k.box((1.6, 0.26, 0.08), (2.6, F - 0.75 - (i % 3) * 0.29, 0.02 + (i // 3) * 0.1), rot=(0, 0, k.r.uniform(-3, 3)), paint=PLANK if i % 2 else S.wall) for i in range(9)]; k.stump(1.35, F - 1.55, 0.26, 0.36); return k

def burnt(name, S, seed, side=1):
    """What's left of a farmhouse: its footing and scorched wall-ends, the shouldered chimney still up, rafters fallen across the floor."""
    k = HTown(name, seed, S); W, D = 4.7, 3.2; y = 0.3; F = y - D / 2; k.footing(W, D, 0.5, 0, y, 0.5); k.box((W - 0.3, D - 0.3, 0.1), (0, y, 0.46), paint=CHARW)
    def ends(x0, x1, yy, turn, hs):
        m = k.mark(); n = len(hs); L = x1 - x0
        for i, h in enumerate(hs):
            if h: k.box((L / n * 0.94, 0.16, h), (x0 + (i + 0.5) * L / n, 0, 0.45), rot=(k.r.uniform(-3, 3), k.r.uniform(-3, 3), 0), paint=S.wall if h > 0.5 else CHARW); k.box((L / n * 0.9, 0.18, 0.2), (x0 + (i + 0.5) * L / n, 0, 0.42 + h), rot=(0, k.r.uniform(-25, 25), 0), paint=CHARW)
        k.at(m, 0 if turn == 0 else yy, yy if turn == 0 else y, 0, turn)
    ends(-W / 2, W / 2, F, 0, (1.3, 1.1, 0.8, 0, 0, 0, 0.5, 0.9, 1.2)); ends(-W / 2, W / 2, y + D / 2, 0, (1.4, 1.6, 1.3, 0.9, 1.0, 0.6, 0.3, 0.8, 1.1)); ends(-D / 2, D / 2, -W / 2, 90, (1.2, 1.5, 1.7, 1.2, 1.3)); ends(-D / 2, D / 2, W / 2, 90, (1.0, 0.6, 0.3, 0.9, 1.1))
    [k.box((0.26, 0.26, h), (x, yy, 0.4), rot=(k.r.uniform(-4, 4), k.r.uniform(-4, 4), 0), paint=CHARW) for x, yy, h in ((-W / 2, F, 1.7), (W / 2, F, 1.4), (-W / 2, y + D / 2, 2.2), (W / 2, y + D / 2, 1.5), (-0.62, F, 1.5), (0.62, F, 1.1))]; k.box((1.6, 0.22, 0.2), (0.0, F, 1.62), rot=(0, 9, 0), paint=CHARW)
    k.stack(side * (W / 2 + 0.25), y + 0.35, 0, 4.4, 0.9, 1.0); [k.tube([a, b], [0.14, 0.1], CHARW, n=5) for a, b in (((-2.2, y + 1.4, 2.2), (0.9, y - 0.9, 0.55)), ((1.4, y + 1.5, 1.6), (0.3, y - 0.9, 0.5)), ((-0.4, y + 1.5, 1.9), (-1.7, y - 1.0, 0.5)), ((-2.3, y + 1.5, 2.4), (-0.2, y + 1.5, 2.2)))]
    for i in range(12): k.box((k.r.uniform(0.2, 0.5), 0.2, 0.14), (k.r.uniform(-2, 2), y + k.r.uniform(-1.2, 1.2), 0.5), rot=(k.r.uniform(-20, 20), k.r.uniform(-20, 20), k.r.uniform(0, 180)), paint=k.st.tones[i % 3] if i % 2 else CHARW)
    [k.box((1.3, 0.32, 0.36 - 0.13 * i), (0, F - 0.4 - 0.3 * i, 0), paint=k.st.tones[i]) for i in range(2)]; [k.rock(r, (x, yy, 0), paint=k.st.tones[0]) for x, yy, r in ((-1.7, F - 0.7, 0.28), (-2.2, F - 0.5, 0.2), (1.9, F - 0.6, 0.25))]; return k

def shed(name, S, seed):
    """The boarded shed by the mill and the farms: grey planks between raking posts, a shingle roof with a hole stove in it, a barred door;
    the outhouse beside it with its cut moon."""
    k = HTown(name, seed, S); W, D, H = 3.6, 2.6, 1.6; x = -0.7; y = 0.4; F = y - D / 2; k.box((W + 0.3, D + 0.3, 0.16), (x, y, 0), paint=S.wood); k.frame(W, D, H - 0.2, x, y, 0.1, n=5, nd=3)
    m = k.mark(); k.across(D / 2, H + 0.05, 1.15, x - W / 2 - 0.35, x + W / 2 + 0.35, y, S.roof, rows=5, sag=0.15, over=0.45, ends=S.wall); hx = x + 0.7
    k.box((0.95, 0.62, 0.1), (hx, y - 0.72, H + 0.62), rot=(41, 0, 6), paint=SOOT); [k.box((0.11, 0.75, 0.1), (hx + dx, y - 0.75, H + 0.62), rot=(41, 0, t), paint=S.wood) for dx, t in ((-0.3, 4), (0.05, -3), (0.35, 8))]
    k.door(x - 0.9, F - 0.07, 0.12, 0.8, 1.3); k.window(x + 0.9, F - 0.06, 0.75, 0.55, 0.45, S.wood, SOOT); k.box((0.75, 0.1, 0.13), (x + 0.9, F - 0.24, 0.9), rot=(0, 14, 0), paint=S.wall)
    ox, oy = 2.35, 0.1; m = k.mark(); k.box((1.15, 1.15, 0.12), (0, 0, 0), paint=S.wood); k.frame(0.95, 0.95, 1.75, 0, 0, 0.1, n=2, nd=2, brace=False); k.box((0.62, 0.1, 1.4), (0, -0.55, 0.18), paint=S.wood); k.ball(0.12, (0, -0.6, 1.25), scale=(0.8, 0.4, 1.2), paint=SOOT, sub=1); k.hip(1.0, 1.0, 1.85, 0.55, S.roof, rows=2, over=0.22); k.at(m, ox, oy, 0, -8)
    k.cart(1.1, -1.75, 78, lambda q: [q.box((0.7, 0.5, 0.35), (0, dy, 0.72), paint=HAYGOLD, jitter=0.05) for dy in (-0.5, 0.2)]); k.barrel(-2.75, F - 0.35, 0.3); return k

def longhouse(name, S, seed):
    """The militia's lock-up: a long low house of bleached boards up on blocks, its shingles stove in at two places, a barred door up a plank."""
    k = HTown(name, seed, S); W, D, H = 5.4, 2.8, 1.75; y = 0.35; F = y - D / 2; Z = 0.3; [k.box((0.5, 0.5, Z + 0.05), (x, y + s * 1.15, 0), paint=k.st.trim) for x in (-2.3, 0, 2.3) for s in (-1, 1)]; k.box((W + 0.1, D + 0.1, 0.16), (0, y, Z - 0.08), paint=S.wood)
    n = 13; [k.box((W / n * 0.97, 0.12, H), (-W / 2 + (i + 0.5) * W / n, y + s * D / 2, Z), rot=(0, k.r.uniform(-1.5, 1.5), 0), paint=S.wall if i % 3 else S.wood) for i in range(n) for s in (-1, 1)]; [k.box((0.12, D / 7 * 0.97, H), (s * W / 2, y - D / 2 + (i + 0.5) * D / 7, Z), paint=S.wall if i % 3 else S.wood) for i in range(7) for s in (-1, 1)]
    [k.box((0.24, 0.24, H + 0.1), (x, y + s * D / 2, Z), paint=S.wood) for x in (-W / 2, 0, W / 2) for s in (-1, 1)]; [k.box((W + 0.2, 0.18, 0.16), (0, y + s * (D / 2 + 0.05), z), paint=S.wood) for s in (-1, 1) for z in (Z + 0.1, Z + H - 0.12)]
    k.across(D / 2, Z + H + 0.02, 1.2, -W / 2 - 0.35, W / 2 + 0.35, y, S.roof, rows=5, sag=0.1, over=0.45, ends=S.wall)
    for hx, hw in ((-0.9, 1.2), (1.9, 1.0)): m = k.mark(); k.box((hw, 0.8, 0.12), (0, 0, 0), paint=SOOT); [k.box((0.12, 0.95 + 0.15 * (i % 2), 0.13), (-hw / 2 + 0.1 + i * (hw - 0.2) / 3, -0.02, 0.03), rot=(0, 0, k.r.uniform(-9, 9)), paint=S.wood) for i in range(4)]; [k.box((0.34, 0.3, 0.1), (k.r.uniform(-hw / 2, hw / 2), q * 0.5, 0.05), rot=(0, 0, k.r.uniform(-30, 30)), paint=S.roof.rows[0]) for q in (-1, 1) for _ in range(2)]; k.group(m, rot=(37, 0, 0)); k.group(m, loc=(hx, y - 0.72, Z + H + 0.68))
    k.door(-1.7, F - 0.08, Z, 0.85, 1.35); k.box((1.0, 0.1, 0.12), (-1.7, F - 0.26, Z + 0.62), paint=IRON); k.box((0.95, 1.15, 0.08), (-1.7, F - 0.62, 0.1), rot=(16, 0, 0), paint=S.wood)
    for x in (0.4, 1.5): k.box((0.62, 0.1, 0.42), (x, F - 0.04, Z + 0.85), paint=VOID); [k.box((0.05, 0.14, 0.44), (x + q * 0.17, F - 0.06, Z + 0.84), paint=IRON) for q in (-1, 0, 1)]; k.box((0.8, 0.16, 0.1), (x, F - 0.07, Z + 0.76), paint=S.wood)
    k.lantern(-0.95, F - 0.28, Z + 1.05, 1.0); k.cratex(2.3, F - 0.5, 0.55, 12); k.barrel(0.95, F - 0.45, 0.28); return k

def landing(name, S, seed):
    """The gryphons' landing: a round deck high on splayed timber legs, straw strewn over it, a railed stair curling up its side."""
    k = HTown(name, seed, S); H = 3.3; [k.tube([(cos(a) * 1.9, sin(a) * 1.9, 0), (cos(a) * 1.35, sin(a) * 1.35, H * 0.6), (cos(a) * 1.25, sin(a) * 1.25, H)], [0.22, 0.17, 0.15], S.wood, n=5) for a in (tau * (i + 0.5) / 7 for i in range(7))]; [k.rock(0.3, (cos(a) * 1.95, sin(a) * 1.95, 0), paint=k.st.trim) for a in (tau * (i + 0.5) / 7 for i in range(7))]
    k.ring(1.45, 1.3, 0.14, n=10, paint=S.wood); k.cyl(1.75, 1.8, 0.24, (0, 0, H), n=12, paint=S.wood); [k.box((3.4 * max(0.3, (1 - (x / 1.75) ** 2) ** 0.5), 0.36, 0.08), (0, x, H + 0.23), paint=S.wall) for x in (-1.5, -1.12, -0.75, -0.37, 0, 0.37, 0.75, 1.12, 1.5)]; k.lathe([(1.15, H + 0.3), (0.8, H + 0.46), (0.2, H + 0.4)], (0, 0, 0), 12, HAYGOLD, wob=lambda i, a, z: (a * (0.9 + 0.2 * ((i * 0.618) % 1)), z))
    N = 13; P = []
    for i in range(N): t = i / (N - 1); a = rad(-75 + 255 * t); z = 0.2 + (H - 0.05) * t; k.box((1.0, 0.62, 0.1), (cos(a) * 2.35, sin(a) * 2.35, z), rot=(0, 0, math.degrees(a)), paint=S.wall); P.append((cos(a) * 2.8, sin(a) * 2.8, z)); (k.box((0.11, 0.11, 0.85), (cos(a) * 2.8, sin(a) * 2.8, z), paint=S.wood) if i % 2 == 0 else None); (k.box((0.16, 0.16, z), (cos(a) * 2.6, sin(a) * 2.6, 0), paint=S.wood) if i % 4 == 0 and i else None)
    k.tube([(x, y, z + 0.8) for x, y, z in P], 0.06, S.wood, n=4); k.tube([(x, y, z) for x, y, z in P], 0.09, S.wood, n=4); k.lantern(0.55, -1.75, H - 0.45, 1.0); k.banner(-0.35, -1.86, H - 1.45, 0.7, 1.35); k.cratex(-1.0, -2.6, 0.55, 14); return k

def oubliette(name, S, seed):
    """The keep's oubliette: a great square slab over the pit, its eight-sided mouth barred."""
    k = HTown(name, seed, S); k.box((2.7, 2.7, 0.34), (0, 0, 0), paint=k.st.foot, taper=0.94, bevel=0.05); [k.box((0.85, 0.85, 0.1), (a * 0.88, b * 0.88, 0.32), paint=k.st.tones[(a + b) % 3], bevel=0.03) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]; k.cyl(0.78, 0.78, 0.14, (0, 0, 0.32), n=8, rot=(0, 0, 22.5), paint=k.st.trim); k.cyl(0.62, 0.62, 0.15, (0, 0, 0.32), n=8, rot=(0, 0, 22.5), paint=VOID); [k.box((0.07, 1.25, 0.06), (x, 0, 0.47), paint=IRON) for x in (-0.36, -0.12, 0.12, 0.36)]; [k.box((1.25, 0.08, 0.05), (0, y, 0.5), paint=IRON) for y in (-0.3, 0.3)]; k.box((0.2, 0.12, 0.14), (0, -0.62, 0.48), paint=IRON)
    k.tube([(0.62, -0.9, 0.44), (0.95, -1.0, 0.45), (1.05, -1.35, 0.2), (0.95, -1.5, 0.03)], 0.045, IRON, n=5); return k

def elfhouse(name, seed, st=IVORYSTONE):
    """The High Elves' round house: ivory walls between swelling piers wound with a blue wave, a blue crystal in every panel, a pointed way
    in up a ramp, a gilt eave, and a low dome of blue ribbed in gold."""
    k = HTown(name, seed, ALLER); Y = 0.5; R = 2.35; k.lathe([(2.75, 0), (2.7, 0.3), (2.5, 0.42)], (0, Y, 0), 20, st); k.lathe([(R, 0.4), (R * 0.97, 1.2), (R, 2.1)], (0, Y, 0), 20, st)
    for i in range(8):
        a = -90 + 22.5 + i * 45; m = k.mark(); k.mesh([(q * w, -r, z) for z, r, w in ((0.35, 2.85, 0.42), (0.9, 2.62, 0.3), (1.6, 2.5, 0.26), (2.15, 2.72, 0.42)) for q in (-1, 1)] + [(q * w, -2.1, z) for z, r, w in ((0.35, 2.85, 0.42), (0.9, 2.62, 0.3), (1.6, 2.5, 0.26), (2.15, 2.72, 0.42)) for q in (-1, 1)],
            [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(3)] + [[2 * j + q, 2 * j + 2 + q, 2 * j + 10 + q, 2 * j + 8 + q] for j in range(3) for q in (0, 1)] + [[0, 1, 9, 8], [6, 7, 15, 14]], st)
        k.tube([(sin(t * 1.5) * 0.15, -(2.85 - 0.42 * (z - 0.35) if z < 0.9 else 2.62 - 0.17 * (z - 0.9) if z < 1.6 else 2.5 + 0.4 * (z - 1.6)) - 0.01, z) for t, z in ((i * 0.7, 0.5 + i * 0.27) for i in range(6))], [0.05, 0.09, 0.1, 0.09, 0.07, 0.03], TEALGLAZE, n=5); k.box((0.95, 0.3, 0.14), (0, -2.62, 2.1), paint=ELFGOLD); k.group(m, rot=(0, 0, a + 90)); k.group(m, loc=(0, Y, 0))
        if i != 7: m = k.mark(); k.prism([(0, 0.75), (0.26, 1.2), (0, 1.85), (-0.26, 1.2)], -R - 0.07, -R + 0.1, ELFGOLD); k.prism([(0, 0.87), (0.17, 1.2), (0, 1.7), (-0.17, 1.2)], -R - 0.14, -R + 0.1, CRYSTALB); [k.tube([(q * 0.34, -R - 0.05, 0.7), (q * 0.5, -R - 0.05, 1.25), (q * 0.24, -R - 0.05, 1.95)], 0.04, TEALGLAZE, n=4) for q in (-1, 1)]; k.group(m, rot=(0, 0, a + 22.5 + 90)); k.group(m, loc=(0, Y, 0))
    f = Y - R; k.prism([(-0.62, 0.4), (0.62, 0.4), (0.62, 1.25), (0.38, 1.72), (0, 2.0), (-0.38, 1.72), (-0.62, 1.25)], f - 0.12, f + 0.3, VOID); k.tube([(-0.68, f - 0.14, 0.4), (-0.7, f - 0.16, 1.25), (-0.42, f - 0.16, 1.78), (0, f - 0.14, 2.12), (0.42, f - 0.16, 1.78), (0.7, f - 0.16, 1.25), (0.68, f - 0.14, 0.4)], 0.09, ELFGOLD, n=6); k.mesh([(-0.75, f, 0.42), (0.75, f, 0.42), (0.95, f - 1.35, 0.0), (-0.95, f - 1.35, 0.0), (-0.75, f, 0), (0.75, f, 0)], [[0, 1, 2, 3], [0, 3, 4], [1, 5, 2], [4, 5, 1, 0]], st)
    k.lathe([(2.7, 2.2), (2.95, 2.28), (2.95, 2.45), (2.6, 2.5)], (0, Y, 0), 24, ELFGOLD); k.lathe([(2.5, 2.45), (2.5, 2.75), (2.75, 2.85), (2.7, 3.0)], (0, Y, 0), 24, st); [k.box((0.34, 0.1, 0.17), (cos(t) * 2.52, Y + sin(t) * 2.52, 2.52), rot=(0, 0, math.degrees(t) + 90), paint=CRYSTALB) for t in (tau * i / 12 for i in range(12))]
    dome = [(2.8, 2.98), (2.62, 3.35), (2.15, 3.8), (1.4, 4.15), (0.6, 4.32), (0.05, 4.36)]; k.lathe(dome, (0, Y, 0), 24, TEALBLUE)
    for i in range(8): a = tau * i / 8; k.tube([(cos(a + 0.12 * j) * (r + 0.02), Y + sin(a + 0.12 * j) * (r + 0.02), z + 0.03) for j, (r, z) in enumerate(dome)], [0.09, 0.08, 0.08, 0.07, 0.06, 0.03], ELFGOLD, n=5)
    k.lathe([(0.35, 4.3), (0.22, 4.5), (0.3, 4.65), (0.02, 5.1)], (0, Y, 0), 10, ELFGOLD); [(k.tube([(s * 1.55, -2.55, 0), (s * 1.6, -2.55, 0.9), (s * 1.45, -2.55, 1.25), (s * 1.3, -2.55, 1.15)], [0.07, 0.05, 0.04, 0.03], ELFGOLD, n=6), k.ball(0.14, (s * 1.3, -2.55, 0.98), scale=(1, 1, 1.3), paint=CRYSTALB, sub=1)) for s in (-1, 1)]; return k
TEALBLUE = P('#24508a', '#34669e', 0.78, 0.18, var='#1c4276')

def refugegate(name, seed):
    """Refuge Pointe's old mine: a mouth in the hillside held by great squared timbers lashed with chain, a plank stockade to either hand and
    the Alliance's banners on its posts."""
    k = HTown(name, seed, WEST); W = GREYW; RK = Paint('#5c6058', top='#7c8274', dark=0.5, blotch=0.4, var='#4e5a40')
    [k.crag(x, y, r, h, RK) for x, y, r, h in ((-2.7, 2.0, 1.9, 3.7), (2.8, 2.1, 1.9, 3.3), (0, 2.8, 2.6, 4.7), (-1.2, 1.9, 1.5, 4.2), (1.4, 2.0, 1.5, 4.0))]; k.prism([(-1.15, 0), (1.15, 0), (1.05, 2.0), (0.6, 2.35), (-0.6, 2.35), (-1.05, 2.0)], -0.25, 1.4, VOID)
    for s in (-1, 1): k.box((0.55, 0.55, 3.9), (s * 1.75, -0.75, 0), rot=(0, s * 3, 0), paint=W); k.box((0.42, 0.42, 2.5), (s * 1.28, -0.45, 0), rot=(0, -s * 4, 0), paint=W); k.box((0.4, 0.4, 1.9), (s * 0.85, -0.55, 2.75), rot=(0, -s * 14, 0), paint=W); k.box((0.7, 0.7, 0.3), (s * 1.74, -0.75, 0), paint=k.st.trim); k.tube([(s * 1.5, -1.05, 3.1), (s * 1.9, -1.1, 2.75), (s * 2.0, -0.4, 3.0)], 0.05, IRON, n=5)
    k.box((4.4, 0.5, 0.5), (0, -0.75, 2.55), rot=(0, 1.5, 0), paint=W); k.box((3.6, 0.44, 0.44), (0, -0.55, 4.15), rot=(0, -2, 0), paint=W); k.box((2.5, 0.35, 0.35), (0, -0.5, 2.32), paint=W)
    for s in (-1, 1): [k.box((0.33, 0.17, 1.35 + 0.35 * ((i * 7) % 3) / 2), (s * (2.25 + i * 0.36), -0.75 - i * 0.12, 0), rot=(k.r.uniform(-4, 4), k.r.uniform(-4, 4), 0), paint=W) for i in range(5)]; k.box((1.9, 0.14, 0.17), (s * 3.0, -0.88, 0.75), rot=(0, 0, -s * 18), paint=W); k.banner(s * 1.78, -1.12, 1.55, 0.85, 1.75)
    [k.box((2.0 - 0.2 * i, 0.5, 0.12), (0, -0.7 - 0.45 * i, 0), rot=(0, 0, k.r.uniform(-3, 3)), paint=k.st.tones[i % 3]) for i in range(4)]; k.torch(-1.05, -1.6, 1.5); k.torch(1.05, -1.6, 1.5); [k.bush(x, -1.55, 0.32) for x in (-2.7, 2.6)]; k.cratex(3.5, -1.75, 0.6, 12); return k
GREYW = P('#5e5a4e', '#726e60', 0.7, 0.35, var='#4e4a40')
GREYWOOD = GREYW

def gypsywagon(name, S, seed):
    """The travelling merchant's wagon: a round-shouldered plank house on wheels with carved gables, a red awning propped out over its
    counter, wares set round."""
    k = HTown(name, seed, S); W, D = 3.0, 1.55; y = 0.65; F = y - D / 2; k.box((W, D, 0.16), (0, y, 0.55), paint=TIMBER_D); k.box((W, D, 0.75), (0, y, 0.7), paint=WAGONRED); k.box((W + 0.16, D + 0.2, 0.6), (0, y, 1.42), paint=WAGONRED); k.box((W + 0.24, D + 0.28, 0.13), (0, y, 1.38), paint=TIMBER_D)
    k.box((1.95, 0.24, 0.62), (0.15, F - 0.05, 1.33), paint=VOID); [k.box((0.15, 0.2, 1.4), (x, F - 0.05, 0.62), paint=TIMBER_D) for x in (-1.42, -0.88, 1.18, 1.42)]; k.box((2.2, 0.55, 0.1), (0.15, F - 0.25, 1.24), paint=PLANK); k.lattice(-1.15, F - 0.1, 1.5) if False else None
    k.across(D / 2 + 0.08, 2.0, 0.72, -W / 2 - 0.35, W / 2 + 0.35, y, Roof('#6a4a2c', '#583c24', '#3c2818'), rows=4, over=0.25, bow=0.45, ends=WAGONRED); [k.box((0.24, 0.24, 0.3), (s * (W / 2 + 0.32), y, 2.6), rot=(0, 45, 0), paint=GOLD) for s in (-1, 1)]
    for sx in (-1, 1):
        for sy in (-1, 1): m = k.mark(); k.cyl(0.46, 0.46, 0.12, (0, 0.06, 0), rot=(90, 0, 0), n=12, paint=TIMBER_D); k.cyl(0.35, 0.35, 0.14, (0, 0.07, 0), rot=(90, 0, 0), n=12, paint=WAGONRED); [k.box((0.07, 0.18, 0.86), (0, 0, -0.43), rot=(0, 0, 0), paint=TIMBER_D) for _ in (0,)]; k.box((0.86, 0.18, 0.07), (0, 0, -0.035), paint=TIMBER_D); k.cyl(0.11, 0.11, 0.22, (0, 0.11, 0), rot=(90, 0, 0), n=7, paint=GOLD); k.group(m, loc=(sx * 1.0, y + sy * (D / 2 + 0.05), 0.46))
    # (The awning.)
    N = 6; aw = lambda i, t: (-1.05 + i * 2.4 / N, F - 0.08 - 1.35 * t, 2.02 - 0.42 * t - 0.12 * sin(pi * t) + (0.0 if t < 1 else -0.0)); k.mesh([aw(i, t / 3) for i in range(N + 1) for t in range(4)] + [Vector(aw(i, t / 3)) + Vector((0, 0, 0.05)) for i in range(N + 1) for t in range(4)], [[i * 4 + t, i * 4 + 4 + t, i * 4 + 5 + t, i * 4 + 1 + t] for i in range(N) for t in range(3)] + [[28 + i * 4 + t, 28 + i * 4 + 1 + t, 28 + i * 4 + 5 + t, 28 + i * 4 + 4 + t] for i in range(N) for t in range(3)], REDAWNCLOTH)
    [k.prism([(-1.05 + i * 0.4, 1.6), (-0.65 + i * 0.4, 1.6), (-0.65 + i * 0.4, 1.46), (-0.85 + i * 0.4, 1.3), (-1.05 + i * 0.4, 1.46)], F - 1.46, F - 1.41, REDAWNCLOTH if i % 2 else GOLD) for i in range(6)]; [k.tube([(x, F - 1.4, 0), (x, F - 1.4, 1.62)], 0.05, TIMBER, n=5) for x in (-1.02, 1.32)]
    # (Its wares: jars, a rolled cloth, a lamp, crates, sacks, the shafts.)
    [k.lathe([(0.09, 0), (0.14, 0.13), (0.07, 0.24), (0.09, 0.3)], (x, F - 0.3, 1.34), 8, c) for x, c in ((-0.5, BLUECLOTH), (-0.2, GOLD), (0.9, REDCLOTH))]; k.cyl(0.09, 0.09, 0.6, (0.1, F - 0.28, 1.43), rot=(0, 90, 0), n=8, paint=BLUECLOTH); k.lantern(-1.3, F - 0.22, 1.55, 0.8); [k.box((0.08, 1.2, 0.08), (W / 2 + 0.55, y + s * 0.35, 0.45), rot=(0, 0, 90), paint=TIMBER_D) for s in (-1, 1)]
    k.cratex(-1.75, F - 0.45, 0.52, 12); k.sack(1.85, F - 0.5); k.sack(2.2, F - 0.2, 0, 0.28); k.barrel(-2.05, F + 0.25, 0.27); return k

def pavilion(name, seed, cloth=None, dress='wares'):
    """The Alliance's field pavilion: a canvas square on four raking posts and a mid pole, its seams laced crosswise, over a trestle."""
    k = HTown(name, seed, ELW); c = cloth or TENTCLOTH; R = 1.7; H = 1.95; N = 8
    def p(u, v): e = max(abs(u), abs(v)); return (u * R, v * R, H + 0.85 * (1 - e) ** 1.25 - 0.24 * (1 - max(0, abs(abs(u) - abs(v)))) * 0 - 0.22 * e * (1 - min(abs(u), abs(v)) / max(e, 1e-3)))
    g = [p(-1 + 2 * i / N, -1 + 2 * j / N) for i in range(N + 1) for j in range(N + 1)]; f = [[i * (N + 1) + j, (i + 1) * (N + 1) + j, (i + 1) * (N + 1) + j + 1, i * (N + 1) + j + 1] for i in range(N) for j in range(N)]; n = len(g); k.mesh(g + [(a, b, z - 0.05) for a, b, z in g], f + [[n + q for q in reversed(t)] for t in f], c)
    for s in (-1, 1):   # the lacing
        for i in range(-7, 8): t = i / 8; a = p(t, s * t); k.tube([(a[0] - 0.09, a[1] + 0.09 * s, a[2] + 0.04), (a[0] + 0.09, a[1] - 0.09 * s, a[2] + 0.05)], 0.028, STITCHROPE, n=4); b = p(t, s * abs(t)) 
    [k.tube([(a * R * 1.2, b * R * 1.2, 0), (a * R * 0.98, b * R * 0.98, H + 0.42)], [0.08, 0.05], TIMBER, n=6) for a in (-1, 1) for b in (-1, 1)]; k.tube([(0, 0, 0), (0, 0, H + 1.2)], [0.08, 0.06], TIMBER, n=6); k.ball(0.11, (0, 0, H + 1.22), paint=GOLD, sub=1)
    for a in range(4): m = k.mark(); N2 = 8; [k.prism([(-R + 2 * R * i / N2, H - 0.2 - 0.22 * (1 - abs(2 * i / N2 - 1)) * 0 - 0.05), (-R + 2 * R * (i + 1) / N2, H - 0.25), (-R + 2 * R * (i + 0.5) / N2, H - 0.5)], -R - 0.02, -R + 0.02, TENTCLOTH_D if i % 2 else c) for i in range(N2)]; k.group(m, rot=(0, 0, 90 * a))
    if dress == 'wares': k.box((2.0, 0.75, 0.1), (0, -0.55, 0.78), paint=PLANK); [k.box((0.1, 0.6, 0.78), (s * 0.8, -0.55, 0), paint=TIMBER) for s in (-1, 1)]; [k.box((0.34, 0.26, 0.2), (x, -0.55, 0.88), rot=(0, 0, t), paint=q) for x, t, q in ((-0.65, 9, TIMBER), (-0.2, -12, SACKCLOTH), (0.7, 5, BLUECLOTH))]; k.lantern(0.3, -0.55, 0.92, 0.9); k.cratex(-1.0, 0.8, 0.62, 10); k.cratex(0.95, 0.9, 0.55, -8); k.sack(0.35, 0.85); k.barrel(-0.2, 1.05, 0.3)
    if dress == 'arms': k.box((1.8, 0.5, 0.1), (0, 0.6, 0.95), paint=TIMBER); [k.box((0.1, 0.4, 1.0), (s * 0.8, 0.6, 0), paint=TIMBER) for s in (-1, 1)]; [(k.box((0.08, 0.05, 1.05), (x, 0.38, 0.25), rot=(-10, 0, 0), paint=STUD_M), k.box((0.26, 0.07, 0.07), (x, 0.34, 0.95), rot=(-10, 0, 0), paint=GOLD)) for x in (-0.6, -0.25, 0.1)]; k.cratex(-1.0, -0.7, 0.62, 10); k.cratex(1.0, -0.6, 0.7, -6); k.barrel(0.45, -0.95, 0.3); k.lantern(-1.0, -0.7, 0.68, 0.9)
    return k

def ridgetent(name, seed, long=False, cloth=None):
    """The Alliance's soldiers' tent: tan canvas slung between two forked poles, dipping between them and spread wide at its hem, laced up
    its seams, a flap tied back on the dark inside."""
    k = HTown(name, seed, ELW); c = cloth or TENTCLOTH; L = 4.3 if long else 3.5; W = 1.75; H = 2.35; N = 8; M = 6
    def p(i, j, off=0.0): t = i / N; s = j / M; u = abs(s) ; y = (t - 0.5) * L; dip = 0.55 * sin(pi * t); h = H - dip; w = W * (1 + 0.16 * cos(tau * t)); X = (w + off) * (u ** 0.82) * (1 if s >= 0 else -1); return (X, y * (1 + 0.06 * u), max(0.0, (h + off) * (1 - u ** 1.25)) + (0.05 * sin(i * 2.6) if 0 < u < 1 else 0))
    g = [p(i, j) for i in range(N + 1) for j in range(-M, M + 1)]; R = 2 * M + 1; f = [[i * R + j, i * R + j + 1, i * R + R + j + 1, i * R + R + j] for i in range(N) for j in range(2 * M)]; g2 = [p(i, j, -0.06) for i in range(N + 1) for j in range(-M, M + 1)]; n = len(g); k.mesh(g + g2, f + [[n + q for q in reversed(t)] for t in f], c)
    for t in ((0.33, 0.7) if not long else (0.25, 0.5, 0.75)):   # laced seams
        for j in range(-M + 1, M): a, b = Vector(p(t * N, j)), Vector(p(t * N, j + 0.5)); m_ = (a + b) / 2; k.tube([m_ + Vector((0, -0.12, 0.03)), m_ + Vector((0, 0.12, 0.05))], 0.03, STITCHROPE, n=4)
    front = [(p(0, j)[0], p(0, j)[2]) for j in range(-M, M + 1)]; k.prism([(a * 0.97, max(0.0, b - 0.06)) for a, b in front], -L / 2 + 0.55, -L / 2 + 0.6, SOOT); k.prism([(a * 0.98, max(0.0, b - 0.04)) for a, b in front], L / 2 - 0.08, L / 2 - 0.02, c)
    for s in (-1, 1): k.mesh([(0.05 * s, -L / 2 - 0.0, H - 0.25), (s * 1.0, -L / 2 - 0.02, 0.95), (s * W * 1.08, -L / 2 - 0.0, 0.0), (s * 0.95, -L / 2 - 0.2, 0.0), (s * 0.72, -L / 2 - 0.12, 0.9), (0.02 * s, -L / 2 + 0.06, H - 0.25), (s * 1.0, -L / 2 + 0.06, 0.95), (s * W * 1.08, -L / 2 + 0.08, 0.0), (s * 0.95, -L / 2 - 0.1, 0.0), (s * 0.72, -L / 2 - 0.02, 0.9)], [[0, 1, 4], [1, 2, 3, 4], [5, 9, 6], [6, 9, 8, 7]], c); k.tube([(s * 0.85, -L / 2 - 0.13, 0.95), (s * 1.12, -L / 2 - 0.02, 0.9)], 0.035, STITCHROPE, n=4)
    for y in (-L / 2 + 0.02, L / 2 - 0.02): k.tube([(0, y, 0), (0, y, H + 0.3)], [0.08, 0.06], TIMBER, n=6)
    [(k.tube([(s * 1.4, y, 0.75 if abs(y) < 1 else 0.6), (s * 2.35, y * 1.05, 0.02)], 0.022, STITCHROPE, n=4), k.box((0.09, 0.09, 0.34), (s * 2.35, y * 1.05, 0), rot=(0, s * 20, 0), paint=TIMBER)) for s in (-1, 1) for y in (-L * 0.33, 0.1, L * 0.36)]
    k.cratex(1.6, -L / 2 - 0.55, 0.5, 10); k.sack(-1.55, -L / 2 - 0.45); k.box((0.9, 0.45, 0.1), (0, -L / 2 - 0.35, 0), paint=SACKCLOTH) if long else k.barrel(-1.95, -L / 2 - 0.2, 0.26); return k

# ---- walls, gates and towers ----
def merlon_row(k, x0, x1, y, z, n, h=0.5, w=0.5): [k.box(((x1 - x0) / n * 0.58, w, h * k.r.uniform(0.93, 1.05)), (x0 + (i + 0.5) * (x1 - x0) / n, y, z), paint=k.st.tones[i % 3], taper=0.92, bevel=0.03) for i in range(n)]
def flatpost(k, x, y, r, h, n=10, merl=5):
    """Theramore's wall-tower: a stout round post on a flared foot, a belt round it, and a flat flared head with worn teeth."""
    st = k.st; k.drum(r * 1.22, r * 1.12, 0, h * 0.24, 1, n=n, at=(x, y)); k.ring(r * 1.16, h * 0.24, 0.12, (x, y), n=n, paint=st.trim); k.drum(r, r * 0.94, h * 0.26, h * 0.72, max(2, round(h * 0.46 / 0.7)), n=n, at=(x, y)); k.cyl(r * 0.96, r * 1.24, h * 0.12, (x, y, h * 0.72), n=n, paint=st.trim); k.drum(r * 1.2, r * 1.24, h * 0.84, h, 1, n=n, at=(x, y)); k.cyl(r * 1.08, r * 1.08, 0.08, (x, y, h - 0.03), n=n, paint=st.tones[2])
    for i in range(merl): a = tau * (i + 0.3) / merl; k.box((r * 0.42, r * 0.8, h * 0.055 + 0.1), (x + cos(a) * r * 1.02, y + sin(a) * r * 1.02, h), rot=(0, 0, math.degrees(a)), paint=st.trim, bevel=0.03)
def pier(k, x, y, w, h):
    """Nethergarde's and Menethil's pier: a square shaft on a battered foot, under a slab far wider than itself."""
    st = k.st; k.box((w * 1.35, w * 1.35, h * 0.3), (x, y, 0), paint=st.foot, taper=0.86, bevel=0.04); k.house(w * 0.98, w * 0.98, h * 0.3, h * 0.66, max(1, round(h * 0.36 / 0.55)), at=(x, y), nw=2, nd=2, corners=False); k.box((w * 0.92, w * 0.92, h * 0.1), (x, y, h * 0.64), paint=st.tones[1]); k.box((w * 1.12, w * 1.12, h * 0.09), (x, y, h * 0.72), paint=st.trim, taper=1.08); k.box((w * 1.0, w * 1.0, h * 0.07), (x, y, h * 0.8), paint=st.tones[0]); k.box((w * 1.42, w * 1.42, h * 0.1), (x, y, h * 0.86), paint=st.tones[2], bevel=0.05); k.box((w * 1.52, w * 1.52, h * 0.05), (x, y, h * 0.95), paint=st.trim, bevel=0.03)
def wall_thera(name, seed, st):
    """Theramore's wall: two courses of blue-grey footing under white blocks, a boarded walk with a kerb of low merlons, a round post."""
    k = HTown(name, seed, st); k.box((3.96, 1.05, 0.62), (0, 0, 0), paint=k.st.foot, taper=0.98); k.wall((-1.98, 0), (1.98, 0), 0.55, 2.05, 3, 5, thick=0.82); k.box((3.96, 1.02, 0.16), (0, 0, 2.02), paint=k.st.trim); [k.box((0.36, 0.72, 0.08), (-1.78 + i * 0.4, 0, 2.17), rot=(0, 0, k.r.uniform(-2, 2)), paint=PLANK if i % 2 else TIMBER) for i in range(8)]; [merlon_row(k, -2, 1.3, s * 0.44, 2.17, 4, 0.36, 0.2) for s in (-1, 1)]; flatpost(k, 1.95, 0, 0.6, 3.05, 10, 4); return k
def gate_thera(name, seed, st):
    """Theramore's gate: two round towers and a stone bridge on a round arch between them, a raised portcullis, the city's lion each side."""
    k = HTown(name, seed, st); [flatpost(k, s * 3.25, 0, 0.92, 5.0, 12, 6) for s in (-1, 1)]; R = 2.42; z0 = 2.0
    for i in range(11): t = pi * (i + 0.5) / 11; m = k.mark(); k.box((0.66, 1.25, 0.5), (0, 0, R - 0.05), paint=k.st.trim if i % 2 else k.st.tones[0], bevel=0.04); k.group(m, rot=(0, math.degrees(pi / 2 - t), 0)); k.group(m, loc=(0, 0, z0 - 0.45))
    k.box((5.2, 1.1, 0.42), (0, 0, 4.3), paint=k.st.tones[1]); k.box((5.3, 1.3, 0.14), (0, 0, 4.7), paint=k.st.trim); [merlon_row(k, -2.4, 2.4, s * 0.55, 4.83, 6, 0.42, 0.24) for s in (-1, 1)]; [k.box((0.09, 0.1, 0.95 + 0.0), (x, 0, 3.0 + 0.55 * (1 - (x / 2.3) ** 2)), paint=IRON) for x in (-1.6, -1.07, -0.53, 0, 0.53, 1.07, 1.6)]; k.box((3.6, 0.12, 0.1), (0, 0, 3.55), paint=IRON)
    [k.banner(s * 3.25, -1.12, 1.7, 0.8, 1.7) for s in (-1, 1)]; k.lionhead(0, -0.66, 4.42, 0.3); return k
def watch_thera(name, seed, st):
    """Theramore's cannon tower: a tall drum on a splayed foot, teeth round its head, a cannon run out between them."""
    k = HTown(name, seed, st); watchtower(k, (0, 0), 0.86) ; k.stretch(0, 1.18); return k
def wall_slab(name, seed, st, broken=0, cap=None, mend=False):
    """A wall of heavy blocks, sloped along its top, and a slab-headed pier; `broken` bites pieces out of it, `mend` props it with timber."""
    k = HTown(name, seed, st); k.box((3.96, 1.0, 0.5), (0, 0, 0), paint=k.st.foot, taper=0.97, bevel=0.03)
    if not broken: k.wall((-1.98, 0), (1.98, 0), 0.45, 2.0, 3, 5, thick=0.78); k.prism([(-0.58, 0), (0.58, 0), (0.4, 0.28), (-0.4, 0.28)], -1.98, 1.98, cap or k.st.trim); k.group(len(k.parts) - 1, rot=(0, 0, 90)); k.group(len(k.parts) - 1, loc=(0, 0, 1.98)); [k.box((0.74, 1.02, 0.1), (-1.6 + i * 0.79, 0, 2.22), rot=(0, 0, 0), paint=cap or k.st.tones[i % 3]) for i in range(5)]
    else:
        hs = (2.05, 1.5, 0.95, 1.45, 2.0) if broken == 1 else (1.0, 0.6, 1.3, 1.65, 1.1)
        for i, h in enumerate(hs): k.wall((-1.98 + i * 0.792, 0), (-1.98 + (i + 1) * 0.792, 0), 0.45, h, max(1, round((h - 0.45) / 0.5)), 1, thick=0.78); [k.box((0.4, 0.34, 0.22), (-1.6 + i * 0.79 + dx, dy, h - 0.03), rot=(k.r.uniform(-9, 9), k.r.uniform(-9, 9), k.r.uniform(-20, 20)), paint=k.st.tones[(i + 1) % 3], bevel=0.03) for dx, dy in ((-0.18, 0.14), (0.16, -0.12))]
        [k.box((0.42 * q, 0.34, 0.28), (x, y, 0), rot=(k.r.uniform(-12, 12), 6, t), paint=k.st.tones[i % 3], bevel=0.04) for i, (x, y, t, q) in enumerate(((-0.6, -0.8, 20, 1), (0.1, -0.85, -35, 0.8), (0.5, 0.75, 12, 1.1), (-1.2, 0.7, 48, 0.8)))]
        if mend: [k.box((0.17, 0.17, 2.0), (x, -0.62, 0), rot=(-9, 0, 0), paint=VIOLTIMBER) for x in (-1.1, 0.4)]; [k.box((2.2, 0.12, 0.2), (-0.35, -0.52, z), rot=(0, t, 0), paint=VIOLTIMBER) for z, t in ((0.95, 3), (1.45, -2))]
    if broken < 2: pier(k, 1.9, 0, 0.92, 3.0)
    else: pier_low = k.box((1.05, 1.05, 1.5), (1.9, 0, 0), paint=k.st.tones[0], taper=0.9, bevel=0.05); k.box((0.8, 0.7, 0.3), (1.85, 0.05, 1.45), rot=(6, -8, 12), paint=k.st.trim, bevel=0.05); k.ball(0.32, (0.4, -0.45, 0.35), scale=(1.4, 0.6, 0.8), paint=BUSH, sub=2, jitter=0.1)
    return k
def gate_arch(name, seed, st, banners=True, broken=False, tall=1.0):
    """The open arch Menethil, Nethergarde and Honor Hold are entered by: two blocks of wall, and springing from them a bare ring of stones
    you see the sky over."""
    k = HTown(name, seed, st); R = 2.5; h = 2.35 * tall
    for s in (-1, 1):
        k.box((1.5, 1.25, 0.5), (s * 3.25, 0, 0), paint=k.st.foot, bevel=0.04); k.house(1.3, 1.05, 0.45, h, 3, at=(s * 3.25, 0), nw=2, nd=2, corners=False); k.box((1.6, 1.3, 0.2), (s * 3.25, 0, h), paint=k.st.trim, bevel=0.03); k.box((1.3, 1.05, 0.2), (s * 3.25, 0, h + 0.2), paint=k.st.tones[2], bevel=0.05)
        if banners: k.banner(s * 3.25, -0.7, 0.75, 0.72, 1.45)
    n = 13
    for i in range(n):
        if broken and i in (5, 6): continue
        t = pi * (i + 0.5) / n; m = k.mark(); q = 1.0 if i % 2 else 0.86; k.box((0.62, 1.02 * q, 0.46), (0, 0, R - 0.02), paint=k.st.trim if i % 2 else k.st.tones[0], bevel=0.05); k.box((0.3, 0.7, 0.12), (0, 0, R + 0.42), paint=k.st.foot) if i % 2 else None; k.group(m, rot=(0, math.degrees(pi / 2 - t), 0)); k.group(m, loc=(0, 0, h - 0.35))
    k.lantern(0, 0, h + 1.35, 1.2) if not broken else None; (k.tube([(0, 0, h + R - 0.4), (0, 0, h + 1.7)], 0.025, IRON, n=4) if not broken else None); return k
def postruin(name, seed, st):
    """One of Allerian Stronghold's fallen posts: the same round tower, belted, its flared head half torn away round a hollow, blocks at its foot."""
    k = HTown(name, seed, st); st = k.st; k.drum(1.18, 1.08, 0, 1.15, 2, n=10); k.ring(1.12, 1.12, 0.14, n=10, paint=st.trim); k.drum(0.9, 0.84, 1.24, 2.2, 2, n=10); k.ring(0.96, 2.12, 0.16, n=10, paint=st.trim); k.drum(0.86, 0.88, 2.26, 2.75, 1, n=10); k.ring(0.98, 2.68, 0.15, n=10, paint=st.tones[1]); k.cyl(0.6, 0.6, 0.06, (0, 0, 2.8), n=10, paint=VOID)
    for i, h in enumerate((1.0, 1.05, 0.85, 0.55, 0.2, 0.0, 0.0, 0.3, 0.7, 0.95)):
        a = tau * i / 10 + 0.6
        for j in range(math.ceil(h / 0.36)): k.box((0.3, 0.6, min(0.35, h - j * 0.36)), (cos(a) * (0.84 + 0.05 * j), sin(a) * (0.84 + 0.05 * j), 2.8 + j * 0.36), rot=(k.r.uniform(-3, 3), 0, math.degrees(a)), paint=st.tones[(i + j) % 3], bevel=0.04)
    [k.box((0.34, 0.7, 0.2), (cos(a) * 0.98, sin(a) * 0.98, 3.84), rot=(0, 0, math.degrees(a)), paint=st.trim, bevel=0.04) for a in (0.6, 0.6 + tau / 10)]; k.box((0.8, 0.26, 0.2), (0.1, -0.35, 2.85), rot=(12, 28, 35), paint=st.trim, bevel=0.04)
    for i, (x, y, t) in enumerate(((-1.35, -0.75, 20), (-0.7, -1.4, -30), (0.35, -1.45, 12), (1.4, -0.7, 50))): k.box((0.5, 0.4, 0.3), (x, y, 0), rot=(k.r.uniform(-12, 12), 8, t), paint=st.tones[i % 3], bevel=0.05)
    k.ball(0.3, (0.7, -0.75, 1.15), scale=(1.4, 0.7, 0.7), paint=BUSH, sub=2, jitter=0.1); return k
def watch_pier(name, seed, st, roof):
    """Nethergarde's corner: a tall slab-headed pier and, on it, a shingled look-out."""
    k = HTown(name, seed, st); pier(k, 0, 0, 1.75, 4.6); lookout(k, 0, 0, 1.0, 4.5, roof, 1.15); return k

# ---- what stands about ----
def lamppost(name, seed, S, kind):
    """Each country's lamp: Elwynn's a post with an arm and a hanging lantern, Redridge's Stormwind's iron one on a stone foot, Duskwood's a
    gnarled one with a pale light, Westfall's a leaning pole."""
    k = HTown(name, seed, S)
    if kind == 'iron': k.box((0.6, 0.6, 0.5), (0, 0, 0), paint=GREY.trim, taper=0.85); k.box((0.7, 0.7, 0.1), (0, 0, 0.5), paint=GREY.foot); k.cyl(0.1, 0.07, 1.7, (0, 0, 0.6), n=8, paint=IRONB); [k.ring(0.13, z, 0.07, n=8, paint=GOLD) for z in (0.95, 2.1)]; [k.tube([(0, 0, 2.1), (s * 0.22, 0, 2.15), (s * 0.24, 0, 2.32)], 0.03, IRONB, n=4) for s in (-1, 1)]; k.lantern(0, 0, 2.32, 1.75)
    else:
        h = {'elw': 2.6, 'dusk': 2.7, 'west': 2.35}[kind]; w = S.wood; lean = 5 if kind == 'west' else 0; m = k.mark(); k.box((0.2, 0.2, h), (0, 0, 0), paint=w, taper=0.82); k.box((0.36, 0.36, 0.3), (0, 0, 0), paint=S.dark, taper=0.8); k.box((0.95, 0.14, 0.14), (0.3, 0, h - 0.35), paint=w); k.box((0.1, 0.12, 0.62), (0.32, 0, h - 0.82), rot=(0, 40, 0), paint=w); k.cyl(0.16, 0.0, 0.22, (0, 0, h - 0.02), n=4, rot=(0, 0, 45), paint=S.dark); k.tube([(0.66, 0, h - 0.33), (0.66, 0, h - 0.55)], 0.022, IRON, n=4); k.lantern(0.66, 0, h - 0.98, 1.3, S.glass if kind == 'dusk' else GLASSW); k.group(m, rot=(0, lean, 0))
        [k.rock(0.13, (cos(a) * 0.25, sin(a) * 0.25, 0), paint=k.st.tones[0]) for a in (0.6, 2.4, 4.4)]
    return k
def fence(name, seed, S, kind):
    """A length of each country's fence, set down by itself as WoW's broken runs are: Elwynn's rails, Westfall's, Duskwood's iron."""
    k = HTown(name, seed, S)
    if kind == 'iron':
        for x in (-1.25, 1.25): k.box((0.42, 0.42, 1.35), (x, 0, 0), paint=k.st.trim, taper=0.92); k.box((0.56, 0.56, 0.14), (x, 0, 1.33), paint=k.st.foot); k.cyl(0.24, 0.0, 0.32, (x, 0, 1.47), n=4, rot=(0, 0, 45), paint=k.st.tones[1])
        [k.box((2.1, 0.08, 0.08), (0, 0, z), paint=IRONB) for z in (0.25, 0.95)]
        for i in range(8): x = -0.95 + i * 0.27; k.box((0.06, 0.06, 1.12), (x, 0, 0.08), paint=IRONB); k.cyl(0.075, 0.0, 0.2, (x, 0, 1.18), n=4, paint=IRONB)
    else:
        w = PLANK if kind == 'elw' else S.wood; h = 1.0
        for x in (-1.3, 0, 1.3): k.box((0.2, 0.2, h + k.r.uniform(-0.03, 0.08)), (x, 0, 0), rot=(k.r.uniform(-4, 4), k.r.uniform(-4, 4), 0), paint=w); k.cyl(0.14, 0.0, 0.16, (x, 0, h + 0.0), n=4, rot=(0, 0, 45), paint=w)
        for a, b in ((-1.45, 0.05), (-0.05, 1.45)): [k.tube([(a, -0.02, z + k.r.uniform(-0.04, 0.04)), ((a + b) / 2, -0.03, z - 0.05), (b, -0.02, z + k.r.uniform(-0.04, 0.04))], 0.075, w, n=5) for z in (0.4, 0.78)]
        (k.ball(0.26, (0.65, 0.2, 0.15), scale=(1.4, 0.8, 0.9), paint=BUSH, sub=2, jitter=0.08) if kind == 'elw' else k.sack(0.7, -0.35, 0, 0.26))
    return k
def well(name, seed, S):
    """The village well: a round of field stones, a windlass between two posts under a little pitched roof, the bucket on its kerb."""
    k = HTown(name, seed, S); k.drum(0.98, 0.9, 0, 0.72, 2, n=11, proud=0.06); k.ring(1.0, 0.7, 0.14, n=11, paint=k.st.trim); k.cyl(0.72, 0.72, 0.04, (0, 0, 0.83), n=14, paint=SOOT); k.cyl(0.7, 0.7, 0.03, (0, 0, 0.6), n=14, paint=WATERB); [k.box((0.17, 0.17, 2.1), (s * 0.92, 0, 0), paint=S.wood) for s in (-1, 1)]; k.cyl(0.11, 0.11, 1.7, (-0.85, 0, 1.5), rot=(0, 90, 0), n=8, paint=S.wood); k.cyl(0.16, 0.16, 0.5, (-0.25, 0, 1.5), rot=(0, 90, 0), n=8, paint=STITCHROPE)
    k.tube([(1.0, 0, 1.5), (1.22, 0, 1.5), (1.22, 0, 1.2), (1.4, 0, 1.2)], 0.035, IRON, n=5); k.across(0.55, 2.02, 0.55, -1.25, 1.25, 0, S.thatch, rows=3, over=0.3, sag=0.08); k.tube([(0.0, 0, 1.4), (0.0, 0, 1.05)], 0.02, STITCHROPE, n=4); k.lathe([(0.14, 0), (0.2, 0.28)], (0.0, 0, 0.78), 9, TIMBER); k.lathe([(0.15, 0), (0.21, 0.3)], (0.75, -1.05, 0), 9, TIMBER); k.ring(0.2, 0.2, 0.05, (0.75, -1.05), n=9, paint=IRON); return k
def fountain(name, seed, st, water=None):
    """The square's fountain (Darkshire's, Theramore's): an eight-sided basin, two bowls one above the other on a turned stem, a lion's urn
    at its head and the water spilling down."""
    k = HTown(name, seed, st); s8 = k.st; w = water or WATERB; k.cyl(2.05, 1.95, 0.2, (0, 0, 0), n=8, paint=s8.foot, rot=(0, 0, 22.5)); k.cyl(1.72, 1.8, 0.55, (0, 0, 0.18), n=8, paint=s8.tones[0], rot=(0, 0, 22.5)); k.cyl(1.92, 1.92, 0.14, (0, 0, 0.7), n=8, paint=s8.trim, rot=(0, 0, 22.5)); k.cyl(1.6, 1.6, 0.03, (0, 0, 0.83), n=16, paint=w)
    [k.box((0.3, 0.3, 0.82), (cos(a) * 1.8, sin(a) * 1.8, 0), rot=(0, 0, math.degrees(a)), paint=s8.trim) for a in (tau * (i + 0.5) / 8 for i in range(8))]; k.lathe([(0.42, 0.8), (0.3, 1.0), (0.24, 1.35), (0.34, 1.5)], (0, 0, 0), 10, s8.tones[1]); k.lathe([(0.3, 1.45), (0.95, 1.65), (1.05, 1.82), (0.95, 1.86)], (0, 0, 0), 14, s8.tones[2]); k.cyl(0.9, 0.9, 0.03, (0, 0, 1.87), n=14, paint=w); k.lathe([(0.24, 1.84), (0.17, 2.1), (0.14, 2.4), (0.24, 2.5)], (0, 0, 0), 9, s8.tones[1]); k.lathe([(0.2, 2.45), (0.55, 2.58), (0.62, 2.72), (0.55, 2.75)], (0, 0, 0), 12, s8.trim); k.cyl(0.52, 0.52, 0.03, (0, 0, 2.76), n=12, paint=w); k.lathe([(0.12, 2.74), (0.2, 2.95), (0.12, 3.15), (0.16, 3.22), (0.02, 3.45)], (0, 0, 0), 9, s8.tones[2])
    for R, z0, z1, n in ((1.03, 1.82, 0.85, 8), (0.6, 2.72, 1.85, 6)): [k.tube([(cos(a) * R, sin(a) * R, z0), (cos(a) * (R + 0.13), sin(a) * (R + 0.13), z0 - 0.15), (cos(a) * (R + 0.17), sin(a) * (R + 0.17), z1)], [0.05, 0.055, 0.075], w, n=5) for a in (tau * (i + 0.25) / n for i in range(n))]
    return k
def flagpole(name, seed, S, cloth=None):
    """The Alliance's standard: a tall pole on a stone foot, the gold lion on blue hung from its yard, a gilt spearhead."""
    k = HTown(name, seed, S); k.box((0.75, 0.75, 0.3), (0, 0, 0), paint=k.st.trim, taper=0.9); k.box((0.5, 0.5, 0.2), (0, 0, 0.28), paint=k.st.foot); k.cyl(0.09, 0.06, 4.0, (0, 0, 0.4), n=8, paint=S.wood); [k.ring(0.115, z, 0.08, n=8, paint=GOLD) for z in (0.7, 2.1, 3.7)]; k.lathe([(0.02, 0), (0.12, 0.12), (0.02, 0.5)], (0, 0, 4.38), 4, GOLD); k.banner(0, -0.1, 2.05, 0.95, 1.85, cloth); return k
def ballista(name, seed, S):
    """The Alliance's ballista: a stout wheeled carriage, its two bow-arms bent back on their cord, a great iron-headed bolt laid ready."""
    k = HTown(name, seed, S); w = S.wood; k.box((0.5, 2.0, 0.24), (0, 0.1, 0.55), paint=w); k.box((0.95, 0.24, 0.2), (0, -0.55, 0.45), paint=w); k.box((0.95, 0.24, 0.2), (0, 0.75, 0.45), paint=w)
    for s in (-1, 1):
        for y, r in ((-0.55, 0.42), (0.75, 0.34)): k.cyl(r, r, 0.14, (s * 0.52 - 0.07, y, r), rot=(0, 90, 0), n=12, paint=S.dark); k.cyl(r * 0.72, r * 0.72, 0.17, (s * 0.52 - 0.085, y, r), rot=(0, 90, 0), n=12, paint=w); k.cyl(0.1, 0.1, 0.24, (s * 0.52 - 0.12, y, r), rot=(0, 90, 0), n=7, paint=IRONB)
        k.tube([(s * 0.12, -0.6, 1.02), (s * 0.62, -0.78, 1.1), (s * 1.12, -0.6, 1.12), (s * 1.42, -0.2, 1.1)], [0.14, 0.13, 0.1, 0.06], w, n=6); k.box((0.18, 0.24, 0.3), (s * 0.35, -0.72, 0.92), paint=IRONB); k.tube([(s * 1.4, -0.2, 1.1), (0, 0.55, 1.06)], 0.02, STITCHROPE, n=4); k.box((0.09, 1.7, 0.16), (s * 0.17, 0.0, 0.88), rot=(6, 0, 0), paint=w)
    k.box((0.34, 0.4, 0.4), (0, -0.5, 0.75), paint=S.dark); m = k.mark(); k.cyl(0.055, 0.055, 1.8, (0, 0.65, 1.02), rot=(90, 0, 0), n=7, paint=PLANK); k.cyl(0.15, 0.0, 0.48, (0, -1.13, 1.02), rot=(90, 0, 0), n=4, paint=STUD_M); [k.box((0.02, 0.3, 0.16), (0, 0.5, 1.0), rot=(0, 90 * i, 0), paint=REDCLOTH) for i in range(2)]; k.group(m, rot=(0, 0, 0))
    k.cyl(0.13, 0.13, 0.6, (-0.3, 1.05, 0.95), rot=(0, 90, 0), n=8, paint=S.dark); [k.tube([(s * 0.34, 1.05, 0.95), (s * 0.34, 1.3, 1.15)], 0.03, IRON, n=4) for s in (-1, 1)]; [k.tube([(1.05 + i * 0.13, -0.3, 0.06 + 0.1 * (i % 2)), (1.0 + i * 0.13, 1.1, 0.06 + 0.1 * (i % 2))], 0.05, PLANK, n=6) for i in range(3)]; return k
def cannon(name, seed, S):
    """A ship's cannon on a wheeled carriage, brass-hooped, a pile of shot and an open keg of powder by."""
    k = HTown(name, seed, S); w = S.wood; m = k.mark(); [k.prism([(-0.75, 0.25), (0.6, 0.25), (0.6, 0.85), (0.1, 0.8), (-0.2, 0.55), (-0.75, 0.5)], s * 0.32 - 0.06, s * 0.32 + 0.06, w) for s in (-1, 1)]; k.group(m, rot=(0, 0, -90)); [k.box((0.72, 0.16, 0.16), (0, y, 0.2), paint=w) for y in (-0.42, 0.5)]
    [(k.cyl(0.23, 0.23, 0.14, (s * 0.45 - 0.07, y, 0.23), rot=(0, 90, 0), n=10, paint=S.dark), k.cyl(0.07, 0.07, 0.2, (s * 0.45 - 0.1, y, 0.23), rot=(0, 90, 0), n=6, paint=IRON)) for s in (-1, 1) for y in (-0.42, 0.5)]
    m = k.mark(); k.lathe([(0.04, -0.12), (0.12, -0.04), (0.3, 0.05), (0.3, 0.5), (0.25, 0.9), (0.21, 1.5), (0.27, 1.62), (0.27, 1.75), (0.17, 1.76)], (0, 0, 0), 12, IRONB); [k.ring(r, z, 0.07, n=12, paint=GOLD) for r, z in ((0.315, 0.1), (0.3, 0.55), (0.255, 1.05))]; k.cyl(0.16, 0.16, 0.02, (0, 0, 1.76), n=10, paint=SOOT); k.group(m, rot=(83, 0, 0)); k.group(m, loc=(0, 0.72, 0.78))
    [k.ball(0.17, (1.05 + x, 0.2 + y, z), paint=IRONB, sub=2) for x, y, z in ((0, 0, 0.16), (0.33, 0, 0.16), (0.16, 0.29, 0.16), (0, -0.33, 0.16), (0.33, -0.33, 0.16), (0.16, -0.12, 0.42), (0.16, 0.14, 0.42), (0.16, 0.01, 0.66))]; k.barrel(-1.0, 0.45, 0.28); return k
def haystack(name, seed, S, bales=False):
    """A round haystack with its pole and a fork stuck in it (or cut `bales`, corded)."""
    k = HTown(name, seed, S)
    if not bales: k.lathe([(1.15, 0), (1.25, 0.35), (1.1, 0.95), (0.72, 1.5), (0.22, 1.9)], (0, 0, 0), 14, HAYGOLD); [k.lathe([(r, z), (r + 0.09, z + 0.03), (r - 0.05, z + 0.22)], (0, 0, 0), 14, HAYGOLD) for r, z in ((1.24, 0.3), (1.1, 0.85), (0.75, 1.38))]; k.cyl(0.06, 0.05, 0.8, (0, 0, 1.7), n=6, paint=TIMBER); k.tube([(1.45, -0.55, 0.0), (0.65, -0.35, 1.45)], 0.04, TIMBER, n=5); [k.tube([(1.2 + k.r.uniform(-0.2, 0.3), -0.7 + i * 0.3, 0.03), (1.5 + k.r.uniform(-0.1, 0.2), -0.6 + i * 0.3, 0.05)], 0.05, HAYGOLD, n=4) for i in range(4)]
    else:
        for x, y, z, t in ((-0.55, 0.1, 0, 6), (0.5, 0.05, 0, -5), (0, 0.1, 0.55, 12), (1.0, -0.75, 0, 40)): m = k.mark(); k.box((1.0, 0.62, 0.54), (0, 0, 0), paint=HAYGOLD, bevel=0.06, jitter=0.03); [k.box((0.05, 0.65, 0.57), (q * 0.26, 0, -0.01), paint=STITCHROPE) for q in (-1, 1)]; k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, z))
    return k
def training(name, seed, S):
    """The guards' practice ground: a straw man on a post in a dented helm and a shield, and a ringed target stuck with arrows."""
    k = HTown(name, seed, S); x = -0.75; k.box((0.17, 0.17, 1.75), (x, 0, 0), paint=S.wood); [k.box((0.8, 0.12, 0.12), (x, 0, 0), rot=(0, 0, a), paint=S.wood) for a in (0, 90)]; k.lathe([(0.2, 0.7), (0.31, 0.95), (0.33, 1.3), (0.2, 1.5)], (x, 0, 0), 9, HAYGOLD); k.cyl(0.1, 0.1, 1.15, (x - 0.575, 0, 1.33), rot=(0, 90, 0), n=7, paint=SACKCLOTH); [k.ring(0.33, z, 0.06, (x, 0), n=9, paint=STITCHROPE) for z in (0.9, 1.25)]; k.ball(0.21, (x, 0, 1.72), paint=SACKCLOTH, sub=2); k.lathe([(0.24, 1.72), (0.22, 1.88), (0.08, 2.0)], (x, 0, 0), 9, STUD_M); k.box((0.4, 0.07, 0.5), (x + 0.42, -0.18, 1.05), paint=BLUECLOTH); k.lionhead(x + 0.42, -0.22, 1.28, 0.13); k.box((0.06, 0.04, 0.75), (x - 0.5, -0.15, 1.1), rot=(-20, 30, 0), paint=PLANK)
    X = 0.85; [k.tube([(X + s * 0.42, 0.25, 0), (X + s * 0.2, 0.05, 1.75)], 0.055, S.wood, n=5) for s in (-1, 1)]; k.tube([(X, 0.75, 0), (X, 0.05, 1.7)], 0.055, S.wood, n=5); m = k.mark(); [k.cyl(r, r, 0.16 + 0.03 * i, (0, 0, 0), rot=(90, 0, 0), n=18, paint=c) for i, (r, c) in enumerate(((0.6, HAYGOLD), (0.48, REDCLOTH), (0.34, IVORYSTONE), (0.2, REDCLOTH), (0.08, GOLD)))]; [(k.tube([(a, -0.2, b), (a * 1.1, -0.72, b + 0.05)], 0.02, PLANK, n=4), k.box((0.02, 0.16, 0.1), (a * 1.1, -0.72, b), paint=IVORYSTONE)) for a, b in ((0.12, 0.05), (-0.25, 0.18), (0.3, -0.22))]; k.group(m, rot=(-8, 0, 0)); k.group(m, loc=(X, -0.02, 1.1)); return k
def armsrack(name, seed, S):
    """The barracks' rack of swords, axes and spears, and beside it a suit of mail on its stand."""
    k = HTown(name, seed, S); x = -0.45; [k.box((0.13, 0.5, 1.15), (x + s * 0.8, 0, 0), rot=(0, 0, 0), paint=S.wood, taper=0.8) for s in (-1, 1)]; [k.box((1.75, 0.13, 0.13), (x, 0, z), paint=S.wood) for z in (0.4, 1.05)]
    for i in range(3): X = x - 0.58 + i * 0.27; k.box((0.09, 0.05, 1.0), (X, -0.16, 0.18), rot=(-7, 0, 0), paint=STUD_M); k.box((0.25, 0.08, 0.07), (X, -0.27, 1.12), paint=GOLD); k.box((0.06, 0.06, 0.25), (X, -0.29, 1.18), rot=(-7, 0, 0), paint=TIMBER_D)
    for i in range(2): X = x + 0.3 + i * 0.32; k.tube([(X, -0.2, 0.05), (X, 0.0, 1.85)], 0.035, TIMBER, n=5); (k.lathe([(0.02, 0), (0.09, 0.1), (0.01, 0.42)], (X, 0.0, 1.82), 4, STUD_M) if i else k.prism([(X - 0.04, 1.35), (X + 0.3, 1.25), (X + 0.38, 1.55), (X + 0.3, 1.85), (X - 0.04, 1.72)], -0.06, 0.0, STUD_M))
    X = 1.15; k.box((0.6, 0.5, 0.1), (X, 0, 0), paint=S.wood); k.box((0.12, 0.12, 1.5), (X, 0, 0.05), paint=S.wood); k.lathe([(0.24, 0.62), (0.27, 0.85), (0.35, 1.2), (0.2, 1.42)], (X, 0, 0), 10, METAL_F); k.box((0.36, 0.05, 0.62), (X, -0.33, 0.62), rot=(-4, 0, 0), paint=BLUECLOTH); k.lionhead(X, -0.36, 1.0, 0.12); [k.ball(0.19, (X + s * 0.36, 0, 1.33), scale=(1, 1, 0.75), paint=METAL_F, sub=2) for s in (-1, 1)]; k.lathe([(0.17, 1.46), (0.19, 1.62), (0.16, 1.78), (0.03, 1.88)], (X, 0, 0), 9, METAL_F); k.box((0.22, 0.06, 0.05), (X, -0.17, 1.62), paint=SOOT); return k
def stores(name, seed, S, kind=0):
    """Crates, casks and sacks as WoW stacks them by every Human door."""
    k = HTown(name, seed, S)
    if kind == 0: k.cratex(-0.55, 0.1, 0.8, 8); k.cratex(-0.5, 0.05, 0.6, -14, 0.8); k.cratex(0.35, 0.25, 0.65, -10); k.barrel(0.95, -0.35, 0.33); k.sack(0.3, -0.5); k.sack(-0.25, -0.65, 0, 0.27)
    else:
        for i in range(3): k.cask(-0.62 + i * 0.6, 0.45, 0.3, 0.3, 0.85, lie=True)
        for i in range(2): k.cask(-0.32 + i * 0.6, 0.45, 0.82, 0.3, 0.85, lie=True)
        k.cask(-0.02, 0.45, 1.34, 0.3, 0.85, lie=True); [k.box((0.14, 0.6, 0.2), (s * 1.0, 0, 0), rot=(0, s * 20, 0), paint=S.wood) for s in (-1, 1)]; k.sack(1.0, -0.65); k.barrel(-0.95, -0.75, 0.28)
    return k
def waggon(name, seed, S, load='hay'):
    """The farmer's wagon: four spoked wheels, raked slatted sides, a tongue at its front."""
    k = HTown(name, seed, S); w = S.wood; k.box((1.1, 2.4, 0.14), (0, 0.2, 0.72), paint=S.wall if S.boards else PLANK)
    for s in (-1, 1):
        for z in (0.95, 1.2): k.box((0.08, 2.5, 0.18), (s * (0.6 + (z - 0.86) * 0.28), 0.2, z), rot=(0, s * 14, 0), paint=S.wall if S.boards else PLANK)
        [k.box((0.12, 0.12, 0.72), (s * 0.63, y, 0.74), rot=(0, s * 14, 0), paint=w) for y in (-0.95, 0.2, 1.35)]
        for y, r in ((-0.6, 0.44), (1.0, 0.52)): m = k.mark(); [k.tube([(0, cos(tau * i / 14) * r, sin(tau * i / 14) * r), (0, cos(tau * (i + 1) / 14) * r, sin(tau * (i + 1) / 14) * r)], 0.075, S.dark, n=4) for i in range(14)]; [k.box((0.08, 0.08, 2 * r), (0, 0, -r), rot=(0, 0, 0), paint=w) for _ in (0,)]; k.box((0.08, 2 * r, 0.08), (0, 0, -0.04), paint=w); k.cyl(0.11, 0.11, 0.24, (-0.12, 0, 0), rot=(0, 90, 0), n=7, paint=IRONB); k.group(m, loc=(s * 0.78, y, r))
    k.box((1.2, 0.1, 0.5), (0, 1.42, 0.8), rot=(-8, 0, 0), paint=w); k.box((0.13, 1.5, 0.13), (0, -1.7, 0.42), rot=(12, 0, 0), paint=w); k.box((0.8, 0.12, 0.12), (0, -2.35, 0.3), paint=w)
    if load == 'hay': k.ball(0.75, (0, 0.2, 1.15), scale=(0.9, 1.5, 0.75), paint=HAYGOLD, sub=2, jitter=0.12)
    elif load == 'casks': [k.cask(x, y, 0.86, 0.27, 0.6, tap=False) for x, y in ((-0.28, -0.5), (0.28, -0.45), (-0.28, 0.2), (0.28, 0.25), (0, 0.85))]
    elif load == 'planks': [k.box((0.24, 2.6, 0.08), (-0.38 + (i % 4) * 0.25, 0.1, 0.87 + (i // 4) * 0.1), rot=(0, 0, k.r.uniform(-2, 2)), paint=PLANK) for i in range(8)]
    elif load: k.box((1.4, 2.5, 0.62), (0, 0.2, 1.15), paint=TENTCLOTH, taper=0.72, bevel=0.12); [k.tube([(-0.74, y, 1.15), (-0.5, y, 1.8), (0.5, y, 1.8), (0.74, y, 1.15)], 0.035, STITCHROPE, n=4) for y in (-0.6, 0.2, 1.0)]
    return k
def monument(name, seed):
    """The block in the middle of Honor Hold: one great dressed stone, broad at its foot and cut with names, in a ring of low railing."""
    k = HTown(name, seed, MONUM); k.box((2.1, 2.1, 0.22), (0, 0, 0), paint=k.st.foot, bevel=0.05); k.box((1.75, 1.75, 1.75), (0, 0, 0.2), paint=k.st.tones[0], taper=0.76, bevel=0.1); k.box((1.36, 1.36, 0.12), (0, 0, 1.93), paint=k.st.trim, bevel=0.05)
    for a in range(4): m = k.mark(); k.box((1.05, 0.06, 1.0), (0, -0.79, 0.55), rot=(-6.5, 0, 0), paint=k.st.tones[2]); [k.box((0.8 - 0.12 * (i % 3), 0.05, 0.05), (0, -0.81 + i * 0.016, 0.7 + i * 0.15), rot=(-6.5, 0, 0), paint=k.st.joint) for i in range(5)]; k.group(m, rot=(0, 0, 90 * a))
    n = 10
    for i in range(n):
        a = tau * i / n; b = tau * (i + 1) / n; k.box((0.13, 0.13, 0.62), (cos(a) * 1.95, sin(a) * 1.95, 0), rot=(0, 0, math.degrees(a)), paint=VIOLTIMBER)
        if i != 7: [k.tube([(cos(a) * 1.95, sin(a) * 1.95, z), (cos(b) * 1.95, sin(b) * 1.95, z)], 0.045, VIOLTIMBER, n=4) for z in (0.28, 0.5)]
    k.lionhead(0, -0.68, 1.55, 0.2); return k
def graves(name, seed, st):
    """The Alliance's war graves: upright slabs cut with a cross or a lion, mounded earth, a wreath and a candle."""
    k = HTown(name, seed, st)
    for i, (x, y, h, t) in enumerate(((-0.8, 0.25, 0.85, 5), (0.05, 0.4, 1.0, -3), (0.85, 0.2, 0.75, 8))):
        m = k.mark(); k.box((0.62, 0.3, 0.14), (0, 0, 0), paint=k.st.foot); k.prism([(-0.26, 0), (0.26, 0), (0.26, h * 0.72), (0.14, h * 0.94), (0, h), (-0.14, h * 0.94), (-0.26, h * 0.72)], -0.09, 0.09, k.st.tones[i]); (k.lionhead(0, -0.1, h * 0.62, 0.13, k.st.trim) if i == 1 else [k.box((a, 0.06, b), (0, -0.1, z), paint=k.st.joint) for a, b, z in ((0.07, 0.38, h * 0.4), (0.24, 0.07, h * 0.62))]); k.ball(0.42, (0, -0.65, 0.0), scale=(0.75, 1.35, 0.36), paint=EARTH, sub=2, jitter=0.04); k.group(m, rot=(k.r.uniform(-4, 4), 0, t)); k.group(m, loc=(x, y, 0))
    k.tube([(0.05 + cos(tau * i / 10) * 0.15, 0.24, 0.45 + sin(tau * i / 10) * 0.15) for i in range(11)], 0.045, BUSH, n=5); k.cyl(0.05, 0.05, 0.14, (-0.35, -0.25, 0), n=6, paint=IVORYSTONE); k.ball(0.05, (-0.35, -0.25, 0.19), scale=(0.8, 0.8, 1.6), paint=EMBER_G, sub=1); return k
def torchpost(name, seed): k = HTown(name, seed, ELW); k.tube([(0, 0, 0), (0.03, 0, 1.0), (0, 0, 1.75)], [0.075, 0.065, 0.07], TIMBER, n=6); k.lathe([(0.09, 1.65), (0.2, 1.88), (0.23, 1.95)], (0, 0, 0), 8, IRONB); [k.box((0.04, 0.04, 0.34), (cos(a) * 0.19, sin(a) * 0.19, 1.8), paint=IRONB) for a in (0.4, 2.0, 3.5, 5.1)]; k.ball(0.17, (0, 0, 2.08), scale=(1, 1, 1.7), paint=EMBER_G, sub=1); [k.rock(0.12, (cos(a) * 0.2, sin(a) * 0.2, 0), paint=ROCK) for a in (0.3, 2.2, 4.4)]; return k
def campfire(name, seed):
    """The camp's cauldron: black iron on a tripod over a ringed fire, a log to sit on."""
    k = HTown(name, seed, ELW); [k.rock(0.17, (cos(a) * 0.62, sin(a) * 0.62, 0), paint=ROCK) for a in (tau * i / 9 for i in range(9))]; [k.tube([(cos(a) * 0.45, sin(a) * 0.45, 0.06), (0, 0, 0.28)], 0.075, CHARW, n=5) for a in (0.2, 1.5, 2.8, 4.0, 5.2)]; k.ball(0.26, (0, 0, 0.26), scale=(1, 1, 1.0), paint=EMBER_G, sub=1); [k.tube([(cos(a) * 0.95, sin(a) * 0.95, 0), (0, 0, 1.95)], 0.05, TIMBER, n=5) for a in (0.5, 2.6, 4.7)]; k.tube([(0, 0, 1.9), (0, 0, 1.2)], 0.025, IRON, n=4); k.lathe([(0.1, 0.55), (0.36, 0.65), (0.45, 0.88), (0.38, 1.1), (0.43, 1.15)], (0, 0, 0), 12, IRONB); k.cyl(0.36, 0.36, 0.03, (0, 0, 1.09), n=12, paint=P('#6a7a34', '#8a9a48', 0.9, 0.1)); m = k.mark(); k.cyl(0.2, 0.19, 1.3, (-0.65, 0, 0.2), rot=(0, 90, 0), n=8, paint=TIMBER); k.group(m, rot=(0, 0, 12)); k.group(m, loc=(0.1, 1.25, 0)); return k

ALL = {
    'huinn': lambda: inn('huinn', ELW, 902), 'huinnr': lambda: inn('huinnr', RED, 903), 'huinnd': lambda: inn('huinnd', DUSK, 904), 'huinnw': lambda: inn('huinnw', WEST, 905), 'huinnv': lambda: inn('huinnv', VIO, 906),
    'husmith': lambda: smithy('husmith', ELW, 907), 'husmithd': lambda: smithy('husmithd', DUSK, 908), 'husmithv': lambda: smithy('husmithv', VIO, 909),
    'hufarm': lambda: farm('hufarm', ELW, 910), 'hufarmr': lambda: farm('hufarmr', RED, 911), 'hufarmr2': lambda: farm('hufarmr2', RED, 912, -1, 'wood'), 'hufarmd': lambda: farm('hufarmd', DUSK, 913, 1, 'pumpkins'), 'hufarmd2': lambda: farm('hufarmd2', DUSK, 914, -1, 'wood'), 'hufarmw': lambda: farm('hufarmw', WEST, 915, 1, 'hay'), 'hufarmw2': lambda: farm('hufarmw2', WEST, 916, -1, 'crates'),
    'hutwo': lambda: twostory('hutwo', ELW, 917, 1, 'flowers'), 'hutwor': lambda: twostory('hutwor', RED, 918), 'hutwod': lambda: twostory('hutwod', DUSK, 919, -1), 'hutwow': lambda: twostory('hutwow', WEST, 920, 1, 'sacks'),
    'huprison': lambda: longhouse('huprison', WEST, 960), 'hulanding': lambda: landing('hulanding', VIO, 961), 'huoubliette': lambda: oubliette('huoubliette', VIO, 962), 'hustabled': lambda: stable('hustabled', DUSK, 963),
    'hustable': lambda: stable('hustable', ELW, 921), 'hustabler': lambda: stable('hustabler', RED, 922), 'hustablew': lambda: stable('hustablew', WEST, 923), 'hustablev': lambda: stable('hustablev', VIO, 924),
    'humill': lambda: lumbermill('humill', ELW, 925), 'humillw': lambda: lumbermill('humillw', WEST, 926), 'hubarv': lambda: foothold('lm_pt_hubarv', NETHST, HVIOL, VIOLTIMBER, 927, HWOOD, False), 'hubarhh': lambda: foothold('lm_pt_hubarhh', HOLD, HROOF, HWOOD, 928, HWOOD, False),
    'hutowerb': lambda: honorhold('lm_pt_hutowerb', WHITE, HBLUE, TIMBER, 929), 'hutowerv': lambda: honorhold('lm_pt_hutowerv', NETHST, HVIOL, VIOLTIMBER, 930), 'huburntd': lambda: burnt('huburntd', DUSK, 931), 'huburntw': lambda: burnt('huburntw', WEST, 932, -1), 'hushed': lambda: shed('hushed', WEST, 933), 'huelf': lambda: elfhouse('huelf', 934), 'hurefuge': lambda: refugegate('hurefuge', 935),
    'huallhall': lambda: townhall('lm_pt_huallhall', HBLUE, WALLP, 936), 'huwagon': lambda: gypsywagon('huwagon', ELW, 937), 'hupav': lambda: pavilion('hupav', 938), 'hupavarm': lambda: pavilion('hupavarm', 939, None, 'arms'), 'hutent': lambda: ridgetent('hutent', 940), 'hutentl': lambda: ridgetent('hutentl', 941, True),
    'huwall': lambda: wall_thera('huwall', 942, WHITE), 'hugate': lambda: gate_thera('hugate', 943, WHITE), 'huwatch': lambda: watch_thera('huwatch', 944, WHITE), 'huwallm': lambda: wall_slab('huwallm', 945, GREY, cap=BUTTR), 'hugatem': lambda: gate_arch('hugatem', 946, GREY), 'huwatchm': lambda: watch_pier('huwatchm', 955, GREY, HBLUE),
    'huwallv': lambda: wall_slab('huwallv', 947, NETHST), 'hugatev': lambda: gate_arch('hugatev', 948, NETHST), 'huwatchv': lambda: watch_pier('huwatchv', 949, NETHST, HVIOL), 'huwallh': lambda: wall_slab('huwallh', 950, HOLD, 1, mend=True), 'hugateh': lambda: gate_arch('hugateh', 951, HOLD), 'huwatchh': lambda: watch_pier('huwatchh', 956, HOLD, HROOF),
    'huwatchda': lambda: postruin('huwatchda', 957, ALLER), 'huwalla': lambda: wall_slab('huwalla', 952, ALLER, 2), 'hugatea': lambda: gate_arch('hugatea', 953, ALLER, True, True, 0.8), 'huwatcha': lambda: watch_thera('huwatcha', 954, ALLER),
    'hulampe': lambda: lamppost('hulampe', 960, ELW, 'elw'), 'hulampr': lambda: lamppost('hulampr', 961, RED, 'iron'), 'hulampd': lambda: lamppost('hulampd', 962, DUSK, 'dusk'), 'hulampw': lambda: lamppost('hulampw', 963, WEST, 'west'), 'hulampv': lambda: lamppost('hulampv', 964, VIO, 'dusk'),
    'hufencee': lambda: fence('hufencee', 965, ELW, 'elw'), 'hufenced': lambda: fence('hufenced', 966, DUSK, 'iron'), 'hufencew': lambda: fence('hufencew', 967, WEST, 'west'), 'huwell': lambda: well('huwell', 968, ELW), 'huwellw': lambda: well('huwellw', 969, WEST), 'hufount': lambda: fountain('hufount', 970, FOUNTB), 'hufountw': lambda: fountain('hufountw', 971, WHITE),
    'huflag': lambda: flagpole('huflag', 972, ELW), 'huballista': lambda: ballista('huballista', 973, WEST), 'hucannon': lambda: cannon('hucannon', 974, ELW), 'huhay': lambda: haystack('huhay', 975, WEST), 'hubales': lambda: haystack('hubales', 976, WEST, True), 'hutrain': lambda: training('hutrain', 977, ELW), 'huarms': lambda: armsrack('huarms', 978, ELW),
    'hustores': lambda: stores('hustores', 979, ELW), 'hucasks': lambda: stores('hucasks', 980, ELW, 1), 'huwaggon': lambda: waggon('huwaggon', 981, WEST), 'huwaggonc': lambda: waggon('huwaggonc', 982, ELW, 'casks'), 'huwaggont': lambda: waggon('huwaggont', 983, WEST, 'tarp'), 'humonument': lambda: monument('humonument', 984), 'hugraves': lambda: graves('hugraves', 985, GREY), 'hugravesv': lambda: graves('hugravesv', 986, HOLD),
    'hutorch': lambda: torchpost('hutorch', 987), 'hucauldron': lambda: campfire('hucauldron', 988),
}
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
