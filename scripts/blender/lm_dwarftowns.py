# The dwarves' towns built whole (Steve 2026-12-30): the sod-roofed stone hovels, forge, stable, bunkers, fences and lamps of Kharanos,
# Thelsamar, Aerie Peak and Wildhammer Stronghold, and the Thorium Brotherhood's camp at Thorium Point, in place of the houses every town
# shared. What each has in WoW, and the pictures: docs/alliance-towns.md. One set of builds in three coats: `s` under snow (Dun Morogh),
# `g` under turf (Loch Modan, the Hinterlands), `w` dark green stone (Shadowmoon). Their inns are lm_towns.py's. Each fronts toward -Y.
#
#   python scripts/blender/lm_dwarftowns.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_elftowns
from lm_elftowns import *
from lm_dwarven import SNOW, STEEL, STEEL_L, LIT, BRASS

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
TURF = Paint('#4c6a28', top='#7a983c', dark=0.7, blotch=0.4, var='#5e7030', smooth=True); TURF_W = Paint('#34443a', top='#50645a', dark=0.7, blotch=0.35, var='#3c4a34', smooth=True)
KHARST = Stone('#8c94a0', '#7e8694', '#9aa2ac', '#a6aeb8', '#646c7a', '#48505c'); LOCHST = Stone('#a49c8a', '#968e7c', '#aea692', '#b8ae9a', '#847c6e', '#5c564c'); SHADST = Stone('#4c5e50', '#425446', '#586a5a', '#66786a', '#384a3e', '#26342a')
class Land:
    def __init__(self, stone, top, cloth, tree): self.stone, self.top, self.cloth, self.tree = stone, top, cloth, tree
BLUEC = P('#2c4a8c', '#3c60a8', 0.8, 0.15); REDC = P('#9c2820', '#bc3a2c', 0.8, 0.15); GOLDC = P('#c8982c', '#e0b848', 0.8, 0.15); BEIGE = P('#b8a884', '#d0c29e', 0.85, 0.18, var='#a89874'); STRIPE = P('#b04a20', '#cc6430', 0.8, 0.2); TARP = P('#9c6a48', '#b48058', 0.8, 0.26, var='#8a5a3c'); DARKI = P('#38302e', '#4c4240', 0.68, 0.3, var='#2e2826')
S = Land(KHARST, SNOW, BLUEC, True); G = Land(LOCHST, TURF, REDC, True); W = Land(SHADST, TURF_W, REDC, False)

SEAM = P('#74442a', '#8c5636', 0.8, 0.2); FIR = Paint('#2c5434', top='#4a7a44', dark=0.65, blotch=0.35, smooth=False)

class Hold(Elf):
    def mound(self, x, y, w, d, h, top, flat=0.55, front=None):
        """A hill of turf or snow heaped over a roof: a rounded block, cut off sheer at `front`."""
        bm = self.ball(1, (x, y, 0), scale=(w / 2, d / 2, h), paint=top, sub=3, jitter=0.1)
        for v in bm.verts:
            a, b, c = (v.co.x - x) / (w / 2), (v.co.y - y) / (d / 2), v.co.z / h; q = max(1e-3, max(abs(a), abs(b))); r = math.hypot(a, b); k = (r / q) ** 0.6 if r > 0.05 else 1; v.co.x = x + a * k * w / 2; v.co.y = y + b * k * d / 2; v.co.z = h * (max(0, c) ** flat if c > 0 else 0) - (0.05 if c <= 0 else 0)
            if front is not None and v.co.y < front: v.co.y = front + self.r.uniform(-0.05, 0.05)
        return bm
    def pier(self, x, y, h, w=0.75, z=0):
        """A squat battered pillar of two or three great stones."""
        n = max(2, round(h / 0.75))
        for i in range(n): self.box((w * (1.08 - 0.05 * i), w * (1.08 - 0.05 * i), h / n * 1.01), (x, y, z + h / n * i), rot=(0, 0, self.r.uniform(-2, 2)), paint=self.st.tones[(i + int(x * 3)) % 3], bevel=0.06)
    def cornice(self, w, d, x, y, z, h=0.42, over=None):
        """The dwarves' roof slab: a band of knotwork under a thick pale stone lid, canted at its edge."""
        self.box((w, d, h), (x, y, z), paint=self.st.foot); m = self.mark(); self.knot(w * 0.98, 0, -d / 2 - 0.02, z, h); self.group(m, loc=(x, y, 0))
        for s in (-1, 1): m = self.mark(); self.knot(d * 0.98, 0, -w / 2 - 0.02, z, h); self.group(m, rot=(0, 0, 90 * s)); self.group(m, loc=(x, y, 0))
        n = max(2, round(w / 1.5)); q = (w + 0.5) / n
        for i in range(n): self.box((q - 0.03, d + 0.5, 0.26), (x + q * (i - (n - 1) / 2), y, z + h + self.r.uniform(0, 0.035)), rot=(self.r.uniform(-0.6, 0.6), 0, 0), paint=self.st.trim, bevel=0.06)
        if over is not None:  # (the hill's turf spilling over the back of it, and tufts caught along its front)
            m = self.mark(); self.mound(0, d * 0.36, w * 0.98, d * 0.78, 0.3, over, flat=0.4); [self.ball(self.r.uniform(0.16, 0.3), (w * t, self.r.uniform(-0.42, -0.05) * d, 0.02), scale=(1.6, 1, 0.4), paint=over, sub=2, jitter=0.04) for t in (-0.4, 0.12, 0.38)]; self.group(m, loc=(x, y, z + h + 0.24))
    def lit(self, x, y, z, w=0.6, h=0.42):
        self.box((w + 0.22, 0.12, h + 0.22), (x, y, z - 0.11), paint=TIMBER_D); self.box((w, 0.2, h), (x, y, z), paint=LIT); self.box((0.07, 0.26, h), (x, y, z), paint=TIMBER_D)
    def steps(self, x, y, z, n=4, w=1.3, turn=0):
        m = self.mark(); [self.box((w, 0.34, z * (n - i) / n), (0, -0.32 * (i + 0.5), 0), paint=self.st.tones[i % 3]) for i in range(n)]; [self.prism([(0, 0), (-0.32 * n - 0.15, 0), (-0.32 * n - 0.15, 0.22), (0, z + 0.22)], s * (w / 2) + (0 if s > 0 else -0.2), s * (w / 2) + (0.2 if s > 0 else 0), self.st.trim) for s in ()]
        for s in (-1, 1): X = s * (w / 2 + 0.12); self.mesh([(X + a * 0.13, y0, z0) for a in (-1, 1) for y0, z0 in ((0.05, 0), (-0.32 * n - 0.15, 0), (-0.32 * n - 0.15, 0.25), (0.05, z + 0.25))], [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]], self.st.trim)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def door(self, x, y, z, w=0.85, h=1.3):
        self.box((w + 0.3, 0.14, h + 0.16), (x, y, z), paint=self.st.trim); [self.box((w / 3 * 0.94, 0.24, h), (x + (i - 1) * w / 3, y, z), paint=PLANK if i % 2 else TIMBER) for i in range(3)]; [self.box((w, 0.3, 0.09), (x, y, z + h * t), paint=IRON) for t in (0.2, 0.72)]; self.ball(0.06, (x + w * 0.32, y - 0.17, z + h * 0.48), paint=BRASS, sub=1)
    def fir(self, x, y, z, h, L):
        self.cyl(0.07, 0.05, h * 0.3, (x, y, z), n=5, paint=TIMBER_D); [self.cyl(h * (0.32 - 0.075 * i), 0.02, h * 0.42, (x, y, z + h * (0.18 + 0.21 * i)), n=7, paint=FIR if L.top is not SNOW or i % 2 == 0 else SNOW) for i in range(3)]
    def hammer(self, x, y, z, s, paint=GOLDC):
        """The dwarves' hammer mark on a cloth."""
        self.box((s * 0.7, 0.05, s * 0.32), (x, y, z + s * 0.25), paint=paint); self.box((s * 0.14, 0.05, s * 0.8), (x, y, z - s * 0.5), paint=paint); self.box((s * 0.26, 0.055, s * 0.1), (x, y, z - s * 0.55), paint=paint)
    def hang(self, x, y, z, L, w=0.55, h=1.15):
        """A small banner flat on a wall."""
        self.prism([(x - w / 2, z), (x + w / 2, z), (x + w / 2, z - h), (x, z - h * 1.18), (x - w / 2, z - h)], y - 0.04, y, L.cloth); self.box((w + 0.16, 0.1, 0.08), (x, y - 0.02, z), paint=BRASS); self.box((w, 0.06, 0.07), (x, y - 0.03, z - h * 0.93), paint=GOLDC); self.hammer(x, y - 0.07, z - h * 0.42, w * 0.85)
def lands(f, which): c = dict(s=S, g=G, w=W); return {f.__name__ + q: (lambda n, L=c[q]: f(n, L)) for q in which}

def dwhovel(n, L):
    """The hovel: a stone front of thick piers under a knotted slab, a door up steps to one side of its deep porch, lit windows, the hill's own
    turf (or snow) heaped over all behind."""
    k = Hold(n, 1301, L.stone); st = k.st; F = -1.2
    k.mound(0, 0.95, 5.6, 4.6, 2.75, L.top, front=-0.75); k.prism([(-2.3, 0), (2.3, 0), (2.15, 1.85), (-2.15, 1.85)], F + 0.45, 1.0, st.tones[0]); k.box((4.8, 1.5, 0.5), (0, F, 0), paint=st.foot, bevel=0.06)
    for x in (-2.0, 0.35, 2.0): k.pier(x, F - 0.25, 1.4, 0.68, 0.45)
    k.box((1.75, 0.2, 0.55), (1.18, F - 0.3, 0.45), paint=st.tones[1]); k.door(-0.95, F + 0.4, 0.5); k.lit(1.2, F + 0.38, 1.05, 0.75, 0.45); k.cornice(4.5, 1.7, 0, F + 0.05, 1.82, 0.36, L.top)
    k.box((2.6, 1.2, 0.3), (0.1, 0.05, 2.35), paint=st.tones[2], bevel=0.08); k.mound(0.1, 0.4, 3.1, 1.6, 2.95, L.top)
    k.steps(-0.95, F - 0.75, 0.5, 3, 1.05); k.lit(-2.27, 0, 0, 0.01, 0.01) if 0 else None
    for s in (-1, 1): k.prism([(s * 2.3, 0), (s * 3.0, 0), (s * 2.6, 0.9), (s * 2.25, 1.5)], -0.9, -0.45, st.tones[1])
    if L.tree: k.fir(1.6, 1.6, 2.2, 1.35, L); k.fir(-1.9, 1.9, 1.95, 1.0, L)
    k.cyl(0.24, 0.2, 0.7, (-1.1, 1.1, 2.55), n=8, paint=st.tones[1]); k.ring(0.28, 3.2, 0.14, (-1.1, 1.1), n=8, paint=st.trim); k.disc(0.17, (-1.1, 1.1, 3.35), n=8, paint=VOID)
    k.keg(2.75, F - 0.35, 0.28); k.keg(3.05, F + 0.25, 0.24); return k

def dwhouse(n, L):
    """The two-storey: a bigger hovel, its porch raised on a stone storey with cellar doors, stair at the side, a banner, the roof lifted at the back to a second
    slab with windows of its own under the mound."""
    k = Hold(n, 1302, L.stone); st = k.st; F = -1.45; Z = 0.95
    k.mound(0, 1.15, 6.6, 5.0, 3.5, L.top, front=-0.85); k.prism([(-2.75, 0), (2.75, 0), (2.5, 2.75), (-2.5, 2.75)], F + 0.5, 1.4, st.tones[0]); k.box((5.6, 1.9, Z), (0, F, 0), paint=st.tones[1], bevel=0.06); k.box((5.75, 2.05, 0.16), (0, F, Z - 0.12), paint=st.trim)
    for i in range(6): k.box((0.86, 0.1, 0.36), (-2.2 + i * 0.88, F - 0.95, 0.12 + 0.4 * (i % 2)), paint=st.tones[2 if i % 2 else 0])
    for x in (-2.35, -0.65, 2.35): k.pier(x, F - 0.45, 1.75, 0.72, Z)
    k.box((2.35, 0.22, 0.5), (0.85, F - 0.6, Z), paint=st.tones[2]); k.door(-1.5, F + 0.45, Z, 0.9, 1.4); k.lit(0.35, F + 0.42, Z + 0.7, 0.7, 0.5); k.lit(1.45, F + 0.42, Z + 0.7, 0.7, 0.5); k.cornice(5.3, 2.05, 0, F + 0.1, Z + 1.72, 0.42, L.top)
    k.box((3.7, 1.8, 0.95), (0.4, 0.55, Z + 2.1), paint=st.tones[2], taper=0.94); k.lit(-0.5, -0.32, Z + 2.55, 0.6, 0.32); k.lit(1.3, -0.32, Z + 2.55, 0.6, 0.32); k.box((4.2, 2.3, 0.28), (0.4, 0.55, Z + 3.0), paint=st.trim, bevel=0.08); m = k.mark(); k.mound(0.4, 0.65, 3.7, 1.9, 0.55, L.top); k.group(m, loc=(0, 0, Z + 3.2))
    k.steps(-1.5, F - 0.95, Z, 4, 1.15); k.hang(-0.65, F - 0.84, Z + 1.55, L)
    for s in (-1, 1): k.prism([(s * 2.75, 0), (s * 3.5, 0), (s * 3.0, 1.3), (s * 2.6, 2.2)], -1.0, -0.5, st.tones[1])
    k.box((0.8, 0.8, 1.5), (-2.0, 1.4, 2.8), paint=st.tones[0], taper=0.85); k.box((0.85, 0.85, 0.2), (-2.0, 1.4, 4.2), paint=st.trim); k.box((0.4, 0.4, 0.06), (-2.0, 1.4, 4.38), paint=VOID)
    if L.tree: k.fir(2.5, 1.9, 2.4, 1.6, L)
    k.crates([(3.3, F - 0.5, 0.6, 10)]); k.keg(2.7, F - 1.35, 0.28); return k

def dwsmith(n, L):
    """The smith's: a round stone hall under a skirt of snow, a great open drum of a chimney on it glowing down its throat, a second flue leaning at its
    side, a pillared porch with the anvil in it."""
    k = Hold(n, 1303, L.stone); st = k.st; Y = 0.75; k.lathe([(2.75, 0), (2.7, 0.9), (2.55, 1.6)], (0, Y, 0), 12, st.tones[0]); [k.box((1.25, 0.22, 0.6), (math.cos(a) * 2.72, Y + math.sin(a) * 2.72, 0.1 + 0.62 * (i % 2)), rot=(0, 0, math.degrees(a) + 90), paint=st.tones[i % 3]) for i, a in enumerate(math.tau * i / 12 for i in range(12))]
    k.lathe([(2.95, 1.45), (3.0, 1.75), (2.5, 2.3), (1.85, 2.9), (1.5, 3.3)], (0, Y, 0), 14, L.top); k.lathe([(1.5, 2.7), (1.42, 3.6), (1.3, 4.6), (1.42, 5.2), (1.5, 5.25), (1.5, 5.5), (1.2, 5.5), (1.1, 5.2)], (0, Y, 0), 12, st.tones[1]); [k.ring(q, z, 0.2, (0, Y), n=12, paint=st.foot) for q, z in ((1.46, 3.65), (1.36, 4.5))]; k.disc(1.12, (0, Y, 5.2), n=12, paint=VOID); k.disc(0.72, (0, Y, 5.22), n=9, paint=Paint('#e8641c', dark=1.0, glow=('#c84808', 0.35))); [k.rock(0.3, (math.cos(a) * 0.62, Y + math.sin(a) * 0.62, 5.16), paint=DARKI) for a in (0.3, 1.5, 2.6, 3.9, 5.2)]
    for i in range(6): a = math.tau * (i + 0.5) / 6; k.box((0.5, 0.16, 0.8), (math.cos(a) * 1.42, Y + math.sin(a) * 1.42, 3.72), rot=(0, 0, math.degrees(a) + 90), paint=st.tones[2])
    k.lathe([(0.75, 1.2), (0.55, 2.6), (0.42, 4.4), (0.45, 4.7), (0.66, 5.1), (0.66, 5.3), (0.4, 5.3)], (1.75, Y + 0.6, 0), 9, st.tones[2]); k.ring(0.5, 4.0, 0.16, (1.75, Y + 0.6), n=9, paint=IRON); k.disc(0.42, (1.75, Y + 0.6, 5.33), n=9, paint=VOID)
    for x in (-1.45, 1.45): k.pier(x, -2.9, 1.75, 0.66)
    k.box((3.7, 2.5, 0.16), (0, -2.0, 0), paint=st.foot); k.cornice(3.6, 2.2, 0, -2.0, 1.74, 0.36); m = k.mark(); k.mound(0, 0, 3.0, 1.7, 0.4, L.top); k.group(m, loc=(0, -1.8, 2.3)); k.round_door(-1.96, 1.25, 1.6, 0.1, wood=False); k.hang(-0.98, -2.0, 1.5, L, 0.45, 0.8)
    k.stump(0.75, -2.7, 0.24, 0.4); k.box((0.62, 0.26, 0.2), (0.75, -2.7, 0.42), paint=STEEL); k.cyl(0.11, 0.02, 0.3, (1.05, -2.7, 0.52), rot=(0, 90, 0), n=6, paint=STEEL); k.lathe([(0.24, 0), (0.3, 0.5)], (-0.9, -2.75, 0.14), 9, OLDWOOD); k.disc(0.27, (-0.9, -2.75, 0.62), n=9, paint=WELL); k.lit(-2.35, -0.9, 0.7, 0.5, 0.4); k.lit(2.35, -0.9, 0.7, 0.5, 0.4); return k

def dwstable(n, L):
    """The stable: eight stout piers on a low stone ring, rails between, under one broad low eight-sided lid; a square porch."""
    k = Hold(n, 1304, L.stone); st = k.st; Y = 0.6; k.lathe([(3.05, 0), (2.95, 0.65)], (0, Y, 0), 8, st.tones[0], turn=0.5); k.cyl(2.65, 2.65, 0.05, (0, Y, 0.64), n=8, rot=(0, 0, 22.5), paint=HAYG)
    for i in range(8):
        a = math.tau * (i + 0.5) / 8; k.pier(math.cos(a) * 2.7, Y + math.sin(a) * 2.7, 1.5, 0.55, 0.6); b = math.tau * (i + 1.5) / 8
        if i != 5: [k.tube([(math.cos(a) * 2.7, Y + math.sin(a) * 2.7, z), (math.cos(b) * 2.7, Y + math.sin(b) * 2.7, z)], 0.07, OLDWOOD, n=4) for z in (0.95, 1.35)]
    k.lathe([(3.05, 2.05), (3.1, 2.4), (3.3, 2.45), (3.3, 2.72)], (0, Y, 0), 8, st.trim, turn=0.5); k.lathe([(3.15, 2.7), (2.3, 3.2), (0.9, 3.5), (0.05, 3.55)], (0, Y, 0), 8, st.tones[1], turn=0.5); [k.tube([(math.cos(a) * r, Y + math.sin(a) * r, z) for r, z in ((3.2, 2.74), (2.32, 3.24), (0.9, 3.54))], 0.1, st.trim, n=4) for a in (math.tau * (i + 0.5) / 8 for i in range(8))]; k.cyl(0.5, 0.4, 0.2, (0, Y, 3.48), n=8, paint=st.foot)
    for x in (-0.95, 0.95): k.pier(x, -2.95, 1.75, 0.55)
    k.cornice(2.5, 1.25, 0, -2.75, 1.7, 0.34, L.top); k.box((2.4, 1.6, 0.3), (0, -2.5, 0), paint=st.foot); k.box((1.4, 0.4, 0.4), (1.2, 0.3, 0.65), paint=OLDWOOD); k.box((1.2, 0.24, 0.05), (1.2, 0.3, 1.04), paint=HAYG); k.ball(0.55, (-1.2, 1.4, 0.8), scale=(1.2, 1, 0.7), paint=HAYG, sub=2, jitter=0.08); k.globe(-0.95, -3.45, 1.3, LIT, 1.2); k.globe(0.95, -3.45, 1.3, LIT, 1.2); return k

def dwtower(n, L):
    """The bunker: a squat round mound of stone stepping in, gun slits all round under its flat round lid, a pillared way in at the front."""
    k = Hold(n, 1305, L.stone); st = k.st; Y = 0.7; k.lathe([(3.1, 0), (3.05, 0.35), (2.75, 0.4), (2.35, 1.75), (2.45, 1.8), (2.45, 2.0), (1.95, 2.05), (1.85, 2.3)], (0, Y, 0), 14, st.tones[0]); [k.tube([(math.cos(a) * r, Y + math.sin(a) * r, z) for r, z in ((2.8, 0.4), (2.4, 1.75))], 0.07, st.foot, n=4) for a in (math.tau * i / 14 for i in range(14))]
    k.cyl(1.55, 1.55, 0.5, (0, Y, 2.2), n=12, paint=VOID); [k.box((0.34, 0.5, 0.5), (math.cos(a) * 1.62, Y + math.sin(a) * 1.62, 2.22), rot=(0, 0, math.degrees(a) + 90), paint=st.trim) for a in (math.tau * i / 10 for i in range(10))]; k.lathe([(2.0, 2.68), (2.15, 2.75), (2.1, 2.98), (1.5, 3.1), (1.45, 3.3), (0.8, 3.42), (0.05, 3.5)], (0, Y, 0), 14, st.trim); [k.box((0.62, 0.1, 0.09), (math.cos(a) * 2.13, Y + math.sin(a) * 2.13, 2.8), rot=(0, q, math.degrees(a) + 90), paint=st.foot) for i in range(14) for a in (math.tau * (i + 0.5) / 14,) for q in (-20, 20)]; [k.ball(0.42, (math.cos(a) * 2.2, Y + math.sin(a) * 2.2, 1.95), scale=(1, 1, 0.35), paint=L.top, sub=2, jitter=0.05) for a in (0.5, 1.3, 2.4, 2.9)]; m = k.mark(); k.mound(0.1, 0, 2.3, 2.2, 0.32, L.top); k.group(m, loc=(0, Y, 3.2))
    for x in (-0.9, 0.9): k.pier(x, -2.85, 1.45, 0.52)
    k.cornice(2.3, 1.5, 0, -2.5, 1.4, 0.32, L.top); k.box((2.3, 1.7, 0.14), (0, -2.45, 0), paint=st.foot); k.round_door(-2.15, 1.05, 1.35, 0.08, wood=False); k.globe(0, -3.05, 1.18, LIT, 1.1)
    for a in (-35, 215): t = math.radians(a); m = k.mark(); k.cyl(0.16, 0.13, 0.9, (0, 0, 0), rot=(90, 0, 0), n=9, paint=IRON); k.cyl(0.17, 0.17, 0.1, (0, -0.85, 0), rot=(90, 0, 0), n=9, paint=BRASS); k.group(m, rot=(0, 0, a + 90)); k.group(m, loc=(math.cos(t) * 1.6, Y + math.sin(t) * 1.6, 2.45))
    return k

def dwkeep(n, L):
    """Wildhammer Keep: a gate of tan stone under a knotted lintel between curved flanks of blue-black plate, iron buttresses strapped over them and a mortar's
    muzzle standing up from the middle."""
    k = Hold(n, 1306, L.stone); st = k.st; k.mound(0, 1.9, 8.4, 4.2, 3.7, L.top, front=0.2); IR = P('#4a5468', '#66728a', 0.68, 0.22, var='#3e4658'); IRL = P('#7c88a0', '#a0acc0', 0.75, 0.15)
    for s in (-1, 1):
        k.lathe([(1.6, 0), (1.55, 1.5), (1.62, 1.55), (1.6, 1.75), (1.45, 1.8), (1.3, 3.2), (1.38, 3.25), (1.35, 3.5), (0.9, 3.7)], (s * 2.7, 0.6, 0), 14, IR)
        for a in (-150, -90, -30) if s < 0 else (-30, -90, -150): t = math.radians(a); m = k.mark(); k.box((0.5, 0.12, 0.26), (0, 0, 0), paint=LIT); k.box((0.62, 0.08, 0.38), (0, 0.03, -0.06), paint=DARKI); k.group(m, rot=(0, 0, a + 90)); k.group(m, loc=(s * 2.7 + math.cos(t) * 1.44, 0.6 + math.sin(t) * 1.44, 2.35)); m = k.mark(); k.box((0.55, 0.12, 0.26), (0, 0, 0), paint=LIT); k.box((0.67, 0.08, 0.38), (0, 0.03, -0.06), paint=DARKI); k.group(m, rot=(0, 0, a + 90)); k.group(m, loc=(s * 2.7 + math.cos(t) * 1.6, 0.6 + math.sin(t) * 1.6, 0.85))
        for x, h in ((1.35, 4.5), (3.9, 3.9)): m = k.mark(); k.box((0.72, 0.5, h), (0, 0, 0), paint=IR); [k.box((0.14, 0.62, h * 0.98), (q * 0.3, 0, 0), paint=IRL) for q in (-1, 1)]; [k.box((0.86, 0.64, 0.24), (0, 0, z * h), paint=IRL) for z in (0.08, 0.5, 0.9)]; [k.ball(0.06, (q * 0.3, -0.34, z * h + 0.12), paint=DARKI, sub=1) for q in (-1, 1) for z in (0.08, 0.5, 0.9)]; k.group(m, rot=(-9, -s * 5, 0)); k.group(m, loc=(s * x, -1.15 if x < 2 else -0.7, 0))
        k.box((0.8, 1.5, 0.6), (s * 1.75, -2.4, 0), paint=st.tones[2], bevel=0.05); k.box((0.95, 0.8, 0.26), (s * 1.75, -2.6, 0.6), paint=IR); k.box((0.5, 0.45, 0.07), (s * 1.75, -2.6, 0.85), paint=LIT)
    k.box((2.3, 1.6, 2.6), (0, -0.6, 0), paint=st.tones[0]); k.cornice(3.3, 1.7, 0, -0.75, 2.55, 0.42); k.prism([(-0.95, 0), (0.95, 0), (0.95, 1.4), (0.6, 1.95), (-0.6, 1.95), (-0.95, 1.4)], -1.62, -0.9, IR); k.prism([(-0.72, 0), (0.72, 0), (0.72, 1.15), (0.5, 1.3), (-0.5, 1.3), (-0.72, 1.15)], -1.7, -1.42, VOID); [k.box((0.2, 0.1, 0.3), (-0.45 + 0.3 * i, -1.66, 1.45), paint=IRL) for i in range(4)]
    k.lathe([(1.1, 3.0), (0.95, 3.6), (0.85, 3.7)], (0, 0, 0), 12, IR); m = k.mark(); k.cyl(0.55, 0.48, 1.4, (0, 0, 0), n=12, paint=DARKI); k.ring(0.6, 1.2, 0.24, n=12, paint=DARKI); k.ring(0.58, 0.35, 0.14, n=12, paint=IRL); k.disc(0.4, (0, 0, 1.45), n=12, paint=VOID); k.group(m, rot=(18, 6, 0)); k.group(m, loc=(0, 0, 3.6))
    for i in range(9): k.box((0.72, 0.52, 0.08), (0.76 * (i % 3 - 1), -2.0 - 0.56 * (i // 3), 0), rot=(0, 0, k.r.uniform(-5, 5)), paint=st.foot)
    if L.tree: k.fir(-3.1, 2.6, 2.9, 1.5, L); k.fir(3.3, 2.3, 2.7, 1.2, L)
    return k

def dwlamp(n, L):
    """The lamp-post: a squat stepped stone, tapering, a flame in the open head of it."""
    k = Hold(n, 1307, L.stone); st = k.st
    for i, (w, h) in enumerate(((0.72, 0.3), (0.58, 0.32), (0.46, 0.3))): k.box((w, w, h), (0, 0, sum((0.3, 0.32, 0.3)[:i])), rot=(0, 0, k.r.uniform(-4, 4)), paint=st.tones[i], bevel=0.05)
    k.box((0.3, 0.3, 0.32), (0, 0, 0.92), paint=LIT); [k.box((0.11, 0.11, 0.36), (x * 0.17, y * 0.17, 0.92), paint=st.trim) for x in (-1, 1) for y in (-1, 1)]; k.cyl(0.42, 0.1, 0.24, (0, 0, 1.26), n=4, rot=(0, 0, 45), paint=st.trim); k.box((0.16, 0.16, 0.12), (0, 0, 1.46), paint=st.foot)
    if L.top is SNOW: k.ball(0.26, (0, 0, 1.38), scale=(1, 1, 0.4), paint=SNOW, sub=2)
    return k
def dwfence(n, L):
    """The stone fence: a short run of low blocks with a stout capped post at its end."""
    k = Hold(n, 1308, L.stone); st = k.st; x = -0.75
    while x < 1.15: w = k.r.uniform(0.6, 0.95); w = min(w, 1.2 - x); k.box((w * 0.97, 0.46, k.r.uniform(0.5, 0.62)), (x + w / 2, 0, 0), rot=(0, 0, k.r.uniform(-2, 2)), paint=st.tones[k.r.randrange(3)], bevel=0.06); x += w
    k.box((1.95, 0.56, 0.14), (0.25, 0, 0.56), paint=st.trim); k.box((0.62, 0.62, 0.85), (-0.9, 0, 0), paint=st.tones[1], bevel=0.05); k.mesh([(-0.9 + a * q, b * q, z) for q, z in ((0.33, 0.85), (0.44, 1.02), (0.36, 1.12)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [[3, 2, 1, 0], [8, 9, 10, 11]] + [[4 * j + i, 4 * j + (i + 1) % 4, 4 * j + 4 + (i + 1) % 4, 4 * j + 4 + i] for j in (0, 1) for i in range(4)], st.trim)
    if L.top is SNOW: k.ball(0.5, (0.4, 0, 0.7), scale=(1.2, 0.5, 0.2), paint=SNOW, sub=2); k.ball(0.32, (-0.9, 0, 1.12), scale=(1, 1, 0.35), paint=SNOW, sub=2)
    return k
def whwall(n):
    """Wildhammer's wall: rough great courses stepping up, broken along the top, a spur of buttress behind."""
    k = Hold(n, 1310, WILDH); st = k.st
    for r in range(4):
        x = -2.0 - (0.4 if r % 2 else 0)
        while x < 2.0:
            w = k.r.uniform(0.75, 1.15); a, b = max(-2, x), min(2, x + w); x += w
            if b - a < 0.12 or (r == 3 and -0.9 < a < 0.9): continue
            k.box((b - a - 0.02, 0.95 - 0.1 * r, 0.62), ((a + b) / 2, k.r.uniform(-0.04, 0.04), 0.6 * r), paint=st.tones[k.r.randrange(3)], bevel=0.05)
    k.box((4.0, 1.15, 0.28), (0, 0, 0), paint=st.foot); k.box((0.7, 1.35, 1.5), (0.6, 0, 0), paint=st.tones[1], taper=0.8); return k
def whtower(n):
    """A tower of the great wall: battered courses off a flared foot, its head broken away, an arched window lit over a balcony, a red banner under it."""
    k = Hold(n, 1312, WILDH); st = k.st; k.house(3.5, 3.5, 0, 0.55, 1, nw=4, nd=4, corners=False); k.box((3.7, 3.7, 0.2), (0, 0, 0.5), paint=st.trim)
    for i, (w, z0, z1) in enumerate(((3.1, 0.7, 2.3), (2.9, 2.3, 3.9), (2.7, 3.9, 5.1))): k.house(w, w, z0, z1, 2, nw=3, nd=3, corners=False)
    k.box((3.05, 3.05, 0.2), (0, 0, 5.1), paint=st.trim); k.box((2.3, 2.3, 0.05), (0, 0, 5.3), paint=st.foot)
    for x, y, h in ((-1.15, -1.15, 1.1), (-0.4, -1.2, 0.45), (-1.2, -0.35, 0.85), (-1.15, 0.45, 0.5), (1.15, 1.15, 0.95), (0.4, 1.2, 0.6), (1.2, -1.15, 0.4)): k.box((0.72, 0.62, h), (x, y, 5.28), rot=(0, 0, k.r.uniform(-5, 5)), paint=st.tones[k.r.randrange(3)], bevel=0.05)
    k.prism([(-0.55, 0), (0.55, 0), (0.55, 0.9), (0.38, 1.25), (0, 1.42), (-0.38, 1.25), (-0.55, 0.9)], -1.52, -1.3, st.trim); m = k.mark(); k.prism([(-0.36, 0), (0.36, 0), (0.36, 0.85), (0.22, 1.1), (0, 1.2), (-0.22, 1.1), (-0.36, 0.85)], -1.58, -1.3, LIT); k.box((0.07, 0.3, 1.15), (0, -1.45, 0), paint=TIMBER_D); k.group(0, loc=(0, 0, 0)); k.group(m - 1, loc=(0, 0, 2.75))
    k.box((1.7, 0.7, 0.2), (0, -1.75, 2.55), paint=st.trim); [k.box((0.24, 0.5, 0.35), (x, -1.62, 2.22), paint=st.tones[0], taper=0.8) for x in (-0.55, 0.55)]; [k.box((0.2, 0.2, 0.5), (x, -2.0, 2.75), paint=st.tones[1]) for x in (-0.72, 0, 0.72)]; k.box((1.7, 0.18, 0.12), (0, -2.0, 3.2), paint=st.trim)
    k.hang(0, -1.68, 2.1, W, 0.8, 1.3); k.door(0.0, -1.62, 0.0, 0.01, 0.01) if 0 else None; [k.rock(0.3, (x, y, 0), paint=st.tones[1]) for x, y in ((2.1, -1.4), (2.3, -0.9), (-2.1, 1.0))]; return k
def whinn(n):
    """Wildhammer Stronghold's inn: Kharanos's build in the valley's dark green stone."""
    import lm_towns; return lm_towns.slabinn('lm_pt_whinn', SHADST, TURF_W, 1313, cloth=REDC)
def whgate(n):
    """Its war gate: two tall slatted leaves of green-gold between horned iron posts, swung wide."""
    k = Hold(n, 1311, WILDH); st = k.st
    for s in (-1, 1):
        k.house(1.5, 1.5, 0, 2.9, 4, at=(s * 3.45, 0.1), nw=2, nd=2, corners=False); k.box((1.7, 1.7, 0.24), (s * 3.45, 0.1, 2.9), paint=st.trim); m = k.mark(); k.box((1.35, 0.2, 3.7), (0, 0, 0.1), paint=PATINA); [k.box((0.19, 0.32, 3.5), (-0.48 + i * 0.32, -0.02, 0.2), paint=SLATS) for i in range(4)]; [k.box((1.45, 0.4, 0.22), (0, 0, z), paint=PATINA) for z in (0.25, 1.35, 2.5, 3.6)]; [k.tube([(x, 0, 3.7), (x * 1.1, -0.05, 4.3), (x * 1.5, -0.1, 4.8)], [0.13, 0.1, 0.02], P('#a8a48c', '#c4c0a8'), n=6) for x in (-0.6, 0.6)]; k.hang(0, -0.24, 2.1, W, 0.5, 0.8); k.group(m, rot=(0, 0, s * 38)); k.group(m, loc=(s * 2.45, -0.95, 0)); k.tube([(s * 2.7, -0.2, 0), (s * 2.65, -0.25, 4.3)], [0.24, 0.18], PATINA, n=6)
    return k
def dwbanner(n, L):
    """The standard: a square of cloth with the hammer, hung square on a stone-headed post."""
    k = Hold(n, 1312, L.stone); st = k.st; k.box((0.55, 0.55, 0.3), (0, 0, 0), paint=st.foot, bevel=0.04); k.cyl(0.12, 0.1, 3.4, (0, 0, 0.2), n=7, paint=TIMBER); k.lathe([(0.12, 0), (0.24, 0.12), (0.2, 0.3)], (0, 0, 1.2), 6, st.trim); k.box((0.5, 0.36, 0.26), (0, 0, 3.4), paint=st.trim, bevel=0.05); k.box((0.36, 0.28, 0.16), (0, 0, 3.66), paint=st.tones[1], bevel=0.04); k.tube([(-0.75, 0, 3.3), (0.75, 0, 3.3)], 0.07, TIMBER, n=5); [k.box((0.14, 0.2, 0.2), (s * 0.75, 0, 3.2), paint=st.trim) for s in (-1, 1)]
    k.sheet([(-0.6, -0.12, 3.24), (0.6, -0.12, 3.24), (0.58, -0.17, 2.4), (0.62, -0.13, 1.65), (0, -0.16, 1.55), (-0.62, -0.13, 1.65), (-0.58, -0.17, 2.4)], [[0, 1, 2, 6], [6, 2, 3, 4, 5]], L.cloth); k.hammer(0, -0.21, 2.45, 0.85); [k.tube([(s * 0.59, -0.15, 3.24), (s * 0.57, -0.19, 2.4), (s * 0.61, -0.16, 1.66)], 0.03, GOLDC, n=4) for s in (-1, 1)]; k.tube([(-0.6, -0.17, 1.7), (0, -0.19, 1.6), (0.6, -0.17, 1.7)], 0.03, GOLDC, n=4); return k
def dwfire(n, L):
    """The town's great brazier: an eight-sided stone bowl on a stepped, knot-bound plinth, logs burning in it, four low seats of stone about."""
    k = Hold(n, 1313, L.stone); st = k.st; k.cyl(1.75, 1.7, 0.22, (0, 0, 0), n=8, rot=(0, 0, 22.5), paint=st.foot); k.cyl(1.25, 1.2, 0.25, (0, 0, 0.2), n=8, rot=(0, 0, 22.5), paint=st.tones[1]); k.lathe([(0.7, 0.42), (0.62, 0.75), (0.85, 1.0), (1.12, 1.45), (1.12, 1.6), (0.92, 1.6), (0.8, 1.4)], (0, 0, 0), 8, st.tones[0], turn=0.5); k.cyl(1.17, 1.17, 0.14, (0, 0, 1.36), n=8, rot=(0, 0, 22.5), paint=st.trim); k.disc(0.85, (0, 0, 1.56), n=8, paint=Paint('#ff8020', dark=1.0, glow=('#d85010', 0.4)))
    for i in range(8): m = k.mark(); k.box((0.4, 0.08, 0.26), (0, -1.0, 0.98), rot=(-24, 0, 0), paint=st.foot); k.group(m, rot=(0, 0, 45 * i))
    F = Paint('#ffb040', top='#ffe080', dark=1.0, glow=('#e07818', 0.45)); [k.tube([(x, y, 1.5), (x * 0.9, y * 0.9, 1.5 + h * 0.55), (x * 0.3, y * 0.3, 1.5 + h)], [0.26, 0.18, 0.01], F, n=6) for x, y, h in ((0, 0, 1.3), (0.32, 0.15, 0.85), (-0.3, 0.2, 0.95), (0.05, -0.35, 0.75))]; [k.tube([(math.cos(a) * 0.75, math.sin(a) * 0.75, 1.55), (-math.cos(a) * 0.2, -math.sin(a) * 0.2, 1.85)], 0.09, TIMBER_D, n=5) for a in (0.4, 2.3, 4.2)]
    return k
def dwstall(n, L=None):
    """The trader's stand: a cart with a counter let down, posts and a shingled roof of orange and gold, a red swag, kegs, loaves and tools."""
    k = Hold(n, 1314, LOCHST); k.box((2.7, 1.3, 0.16), (0, 0, 0.55), paint=OLDWOOD); [k.box((0.2, 1.36, 0.42), (x, 0, 0.7), paint=TIMBER) for x in (-1.28, 1.28)]; [k.box((0.42, 0.08, 0.42), (-1.0 + 0.4 * i, -0.63, 0.68), paint=PLANK if i % 2 else OLDWOOD) for i in range(6)]; k.box((2.8, 0.55, 0.1), (0, -0.85, 1.08), paint=PLANK); [k.tube([(x, -1.05, 1.08), (x, -0.62, 0.7)], 0.05, TIMBER, n=4) for x in (-1.1, 1.1)]
    for x in (-1.35, 1.35):
        for y in (-0.6, 0.6): k.box((0.15, 0.15, 1.95), (x, y, 0.55), paint=TIMBER)
        k.cyl(0.55, 0.55, 0.14, (x - 0.07 + (0.12 if x > 0 else -0.12), 0.05, 0.55), rot=(0, 90, 0), n=14, paint=TIMBER_D); k.cyl(0.42, 0.42, 0.17, (x - 0.085 + (0.12 if x > 0 else -0.12), 0.05, 0.55), rot=(0, 90, 0), n=14, paint=OLDWOOD); k.cyl(0.13, 0.13, 0.26, (x - 0.13 + (0.12 if x > 0 else -0.12), 0.05, 0.55), rot=(0, 90, 0), n=8, paint=IRON)
    m = k.mark(); k.pitched(0.85, 2.35, 0.75, -1.65, 1.65, Roof('#b8682c', '#c8842c', '#7a4a24'), rows=3, sag=0.12, lift=0.2, over=0.3, ends=OLDWOOD); k.group(m, rot=(0, 0, 90)); D = [(-1.4, 2.35), (-0.7, 2.02), (0, 2.3), (0.7, 2.02), (1.4, 2.35)]; k.sheet([(x, -0.75, z + 0.1) for x, z in D] + [(x, -0.78, z - 0.28) for x, z in D], [[i, i + 1, i + 6, i + 5] for i in range(4)], REDC); [k.ball(0.09, (x, -0.8, 2.3), paint=GOLDC, sub=1) for x in (-1.4, 0, 1.4)]
    k.globe(1.55, -0.8, 1.95, LIT, 1.0); [k.cask(x, y, 0.72, 0.24, 0.55, tap=False) for x, y in ((-0.85, 0.25), (-0.3, 0.3))]; [k.ball(0.15, (x, -0.85, 1.22), scale=(1.4, 0.9, 0.7), paint=P('#b87a3c', '#d09a58'), sub=1) for x in (-0.9, -0.55)]; [k.lathe([(0.09, 0), (0.09, 0.2)], (x, -0.88, 1.18), 7, TIMBER) for x in (0.0, 0.22)]; [k.ball(0.085, (x, -0.88, 1.39), scale=(1, 1, 0.5), paint=CREAMW, sub=1) for x in (0.0, 0.22)]; k.box((0.4, 0.14, 0.14), (0.75, -0.85, 1.18), paint=STEEL); k.tube([(0.75, -0.85, 1.2), (1.1, -1.0, 1.22)], 0.035, TIMBER, n=4); k.keg(1.85, 0.5, 0.28); k.crates([(0.75, 0.1, 0.55, 8)]); k.group(k.mark() - 2, loc=(0, 0, 0.6)); return k
def dwtent(n):
    """The settlers' tent: weather-stained canvas over a ridge between crossed poles, its flaps tied open."""
    k = Hold(n, 1315); L = 1.75; H = 2.1; prof = [(-1.5, 0), (-0.85, H * 0.5), (0, H), (0.85, H * 0.5), (1.5, 0)]; ys = (-L, -0.6, 0.6, L); v = [(x * (1 - 0.05 * (i % 3 > 0)), y, z - (0.1 if i % 3 else 0)) for i, y in enumerate(ys) for x, z in prof]; k.sheet(v, [[5 * j + i, 5 * j + i + 1, 5 * j + i + 6, 5 * j + i + 5] for j in range(3) for i in range(4)], BEIGE); k.sheet([(x, L, z) for x, z in prof], [[0, 1, 2, 3, 4]], BEIGE)
    for y in (-L - 0.05, L + 0.05): [k.tube([(s * 1.6, y, 0), (-s * 0.35, y, H + 0.55)], 0.08, TIMBER_D, n=5) for s in (-1, 1)]; k.cyl(0.13, 0.13, 0.16, (0, y - 0.08, H + 0.06), rot=(90, 0, 0), n=6, paint=BRASS) if 0 else None
    k.tube([(0, -L - 0.3, H + 0.06), (0, L + 0.3, H + 0.06)], 0.07, TIMBER_D, n=5); [k.sheet([(s * 1.48, -L, 0.02), (s * 0.55, -L - 0.25, 0.05), (s * 0.5, -L - 0.12, 1.0), (s * 0.3, -L, H * 0.78), (s * 0.85, -L, H * 0.5)], [[0, 1, 2, 3, 4]], BEIGE) for s in (-1, 1)]; [k.box((0.55, 0.03, 0.4), (s * 0.95, y, 0.55 + 0.2 * q), rot=(0, s * 58, 0), paint=TARP) for s, y, q in ((1, 0.3, 1),)] if 0 else None
    for y in (-0.6, 0.6): k.tube([(x * 1.0, y, z - 0.05) for x, z in prof], 0.04, TIMBER, n=4)
    [k.tube([(s * 1.42, y, 0.1), (s * 2.05, y * 1.05, 0)], 0.025, OLDWOOD, n=3) for s in (-1, 1) for y in (-1.5, 1.5)]; k.box((0.8, 1.7, 0.12), (0.5, 0.4, 0), paint=TIMBER); k.box((0.7, 1.5, 0.12), (0.5, 0.4, 0.1), paint=REDC); k.crates([(-0.75, 0.9, 0.55, 12)]); k.keg(-0.75, 0.05, 0.22); return k
def dwkegs(n): k = Hold(n, 1316); k.cask(-0.55, 0.3, 0.42, 0.42, 1.0, turn=0, lie=True); k.cask(0.35, 0.3, 0.42, 0.42, 1.0, turn=0, lie=True); k.cask(-0.1, 0.3, 1.14, 0.42, 1.0, turn=0, lie=True); k.group(0, loc=(0, 0.45, 0)); [k.box((1.95, 0.14, 0.16), (-0.1, y, 0), paint=TIMBER_D) for y in (0.05, 0.6)]; k.cask(0.95, -0.4, 0, 0.32, 0.8, tap=False); return k
def dwrack(n):
    """The gun rack: long muskets stood in a stout frame, a powder horn hung on it, a keg of shot."""
    k = Hold(n, 1317); [k.box((0.16, 0.5, 0.14), (x, 0, 0), paint=TIMBER_D) for x in (-0.8, 0.8)]; [k.box((0.14, 0.14, 1.35), (x, 0.05, 0), paint=TIMBER) for x in (-0.8, 0.8)]; [k.box((1.8, 0.14, 0.12), (0, 0.05, z), paint=TIMBER) for z in (0.35, 1.05)]; k.box((1.7, 0.4, 0.08), (0, -0.05, 0.12), paint=OLDWOOD)
    for i in range(4): x = -0.52 + 0.35 * i; m = k.mark(); k.prism([(-0.07, 0), (0.1, 0), (0.05, 0.42), (-0.04, 0.42)], -0.04, 0.04, PLANK); k.cyl(0.04, 0.035, 1.15, (0, 0, 0.4), n=6, paint=STEEL); k.box((0.1, 0.1, 0.12), (0.02, 0, 0.42), paint=BRASS); k.ring(0.05, 1.4, 0.05, n=6, paint=BRASS); k.group(m, rot=(-9, 0, 0)); k.group(m, loc=(x, -0.14, 0.2))
    k.keg(1.2, -0.1, 0.24); k.tube([(-0.78, -0.08, 1.0), (-0.72, -0.12, 0.8), (-0.6, -0.12, 0.7)], [0.03, 0.07, 0.08], CREAMW, n=5); return k
def dwcannon(n):
    """A great dark cannon on its two-wheeled carriage, shot piled by."""
    k = Hold(n, 1318); m = k.mark(); k.lathe([(0.12, -0.2), (0.36, 0), (0.4, 0.5), (0.32, 0.9), (0.26, 2.0), (0.34, 2.05), (0.34, 2.25), (0.2, 2.25)], (0, 0, 0), 12, IRON); [k.ring(q, z, 0.1, n=12, paint=BRASS) for q, z in ((0.41, 0.45), (0.31, 1.15), (0.29, 1.7))]; k.disc(0.2, (0, 0, 2.26), n=10, paint=VOID); k.group(m, rot=(66, 0, 0)); k.group(m, loc=(0, 0.75, 0.75))
    for s in (-1, 1): k.box((0.16, 2.1, 0.34), (s * 0.42, 0.45, 0.42), rot=(-12, 0, 0), paint=TIMBER); k.cyl(0.58, 0.58, 0.14, (s * 0.62 - 0.07, 0.05, 0.58), rot=(0, 90, 0), n=14, paint=TIMBER_D); k.cyl(0.44, 0.44, 0.17, (s * 0.62 - 0.085, 0.05, 0.58), rot=(0, 90, 0), n=14, paint=OLDWOOD); k.cyl(0.14, 0.14, 0.24, (s * 0.62 - 0.12, 0.05, 0.58), rot=(0, 90, 0), n=8, paint=BRASS)
    k.box((0.9, 0.2, 0.2), (0, 0.05, 0.5), paint=TIMBER_D); [k.ball(0.15, (1.15 + x, 0.5 + y, 0.14 + z), paint=IRON, sub=2) for x, y, z in ((0, 0, 0), (0.29, 0, 0), (0.14, 0.26, 0), (0.14, 0.1, 0.24))]; return k
def dwgyro(n):
    """A gyrocopter: a barrel of brass and plank with a seat in it, twin rotors, skids, a tail of ribs and cloth, a bomb slung under."""
    k = Hold(n, 1319); m = k.mark(); k.lathe([(0.2, -0.95), (0.5, -0.7), (0.62, 0), (0.5, 0.6), (0.2, 1.4), (0.08, 2.1)], (0, 0, 0), 11, PLANK); [k.ring(q, z, 0.12, n=11, paint=BRASS) for q, z in ((0.54, -0.68), (0.64, -0.05), (0.54, 0.5), (0.3, 1.1))]; k.group(m, rot=(-90, 0, 0)); k.group(m, loc=(0, 0, 0.95)); k.ball(0.32, (0, -0.95, 0.95), scale=(1, 0.7, 1), paint=BRASS, sub=2); k.cyl(0.36, 0.33, 0.12, (0, 0.05, 1.5), n=10, paint=BRASS); k.disc(0.28, (0, 0.05, 1.64), n=10, paint=VOID); k.box((0.5, 0.12, 0.55), (0, 0.38, 1.4), rot=(-12, 0, 0), paint=REDC)
    k.tube([(0, 0.6, 1.3), (0, 0.55, 2.6)], 0.07, STEEL, n=6); [(k.box((3.6, 0.24, 0.05), (0, 0.55, z), rot=(0, 0, a), paint=OLDWOOD), k.cyl(0.14, 0.14, 0.14, (0, 0.55, z - 0.04), n=8, paint=BRASS)) for z, a in ((2.25, 25), (2.55, -50))]; [k.sheet([(0, 1.5, 0.95), (s * 0.75, 1.95, 1.0), (s * 0.7, 2.5, 1.0), (0, 2.3, 0.95)], [[0, 1, 2, 3]], REDC) for s in (-1, 1)]; k.sheet([(0, 1.6, 0.95), (0, 2.1, 1.7), (0, 2.6, 1.7), (0, 2.35, 0.95)], [[0, 1, 2, 3]], REDC)
    for s in (-1, 1): k.tube([(s * 0.6, -1.15, 0.3), (s * 0.62, -0.9, 0.08), (s * 0.62, 0.9, 0.08), (s * 0.6, 1.1, 0.2)], 0.06, STEEL, n=5); [k.tube([(s * 0.4, y, 0.65), (s * 0.62, y, 0.1)], 0.045, STEEL, n=4) for y in (-0.5, 0.5)]; k.tube([(s * 0.5, 0.2, 1.1), (s * 0.75, 0.3, 1.3), (s * 0.78, 0.6, 1.6)], 0.08, BRASS, n=6)
    return k
def dwbarrow(n): k = Hold(n, 1320); k.mesh([(-0.35, -0.5, 0.35), (0.35, -0.5, 0.35), (0.35, 0.5, 0.35), (-0.35, 0.5, 0.35), (-0.52, -0.75, 0.75), (0.52, -0.75, 0.75), (0.52, 0.6, 0.75), (-0.52, 0.6, 0.75)], [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], OLDWOOD); [k.tube([(s * 0.38, -0.95, 0.3), (s * 0.4, 0.5, 0.42), (s * 0.42, 1.25, 0.6)], 0.05, TIMBER, n=5) for s in (-1, 1)]; [k.box((0.1, 0.1, 0.4), (s * 0.35, 0.55, 0), paint=TIMBER) for s in (-1, 1)]; k.cyl(0.28, 0.28, 0.1, (-0.05, -0.95, 0.28), rot=(0, 90, 0), n=10, paint=TIMBER_D); [k.rock(0.2, (x, y, 0.68), paint=ROCK) for x, y in ((-0.2, -0.35), (0.18, -0.2), (-0.1, 0.1), (0.2, 0.25), (0, -0.1))]; k.tube([(0.9, 0.2, 0), (0.55, 0.3, 1.15)], 0.045, TIMBER, n=5); k.box((0.34, 0.06, 0.4), (0.95, 0.18, -0.05), rot=(0, -17, 0), paint=STEEL); return k

# ---- Thorium Point ----
def titent(n, kind=0):
    """The Brotherhood's awning: a great orange-tan sheet hauled up at its middle and out to raked poles, patched and laced, work going on beneath."""
    k = Hold(n, 1330 + kind); R = 2.35; C4 = [(-R, -1.9), (R, -1.9), (R, 1.9), (-R, 1.9)]; mid = [(0, -1.75), (R * 0.92, 0), (0, 1.75), (-R * 0.92, 0)]; v = [(0, 0, 3.05)] + [(x, y, 2.45) for x, y in C4] + [(x, y, 2.05) for x, y in mid] + [(x * 0.5, y * 0.5, 2.62) for x, y in C4] + [(x * 0.5, y * 0.5, 2.5) for x, y in mid]; f = []
    for i in range(4): j = (i + 3) % 4; f += [[1 + i, 5 + i, 13 + i, 9 + i], [1 + i, 9 + i, 13 + j, 5 + j], [0, 9 + i, 13 + i], [0, 13 + j, 9 + i]]
    k.sheet(v, f, TARP); [k.tube([(x * 1.18, y * 1.18, 0), (x * 0.99, y * 0.99, 2.75)], [0.09, 0.07], TIMBER, n=5) for x, y in C4]; [k.tube([(x * 0.99, y * 0.99, 2.5), (x * 1.45, y * 1.4, 0)], 0.025, OLDWOOD, n=3) for x, y in C4]
    for i in range(4): a, b, c = Vector(v[1 + i]), Vector(v[5 + i]), Vector(v[1 + (i + 1) % 4]); k.tube([a, b, c], 0.045, SEAM, n=4); k.tube([Vector(v[0]) + Vector((0, 0, 0.03)), Vector(v[9 + i]) + Vector((0, 0, 0.03)), a + Vector((0, 0, 0.03))], 0.04, SEAM, n=4)
    k.tube([(0, 0, 0), (0, 0, 3.3)], 0.08, TIMBER, n=6); k.box((0.75, 0.6, 0.03), (0.95, -0.55, 2.62), rot=(7, 10, 12), paint=SEAM)
    if kind == 0: bench(k, 0.9, 0.55, 0); k.crates([(-1.3, 0.8, 0.7, 8), (-1.25, 0.75, 0.0, 0)][:1]); k.keg(-1.4, -0.2, 0.3); stove(k, -0.55, 0.9, 0.75)
    elif kind == 1: k.box((0.8, 1.7, 0.2), (1.2, 0.5, 0), paint=TIMBER); k.box((0.72, 1.55, 0.14), (1.2, 0.5, 0.18), paint=REDC); k.box((0.8, 1.7, 0.2), (-1.2, 0.5, 0), paint=TIMBER); k.box((0.72, 1.55, 0.14), (-1.2, 0.5, 0.18), paint=BEIGE); k.crates([(0.5, 1.2, 0.5, 10)]); k.keg(-0.45, 1.2, 0.25); darklamp(k, 0.35, -0.5, 0.0)
    else:  # (the trader's)
        k.box((3.2, 0.7, 0.14), (0, -1.1, 0.8), paint=DARKI); [k.prism([(x - 0.35, 0), (x + 0.35, 0), (x + 0.15, 0.8), (x - 0.15, 0.8)], -1.35, -0.85, DARKI) for x in (-1.15, 1.15)]; [k.box((0.36, 0.17, 0.13), (-1.3 + 0.2 * (i % 3) + 0.1 * (i // 3), -1.1, 0.94 + 0.13 * (i // 3)), rot=(0, 0, 90), paint=STEEL_L) for i in range(5)]; k.box((0.5, 0.16, 0.2), (0.0, -1.1, 1.0), paint=STEEL); k.tube([(0, -1.1, 1.08), (0.45, -1.0, 1.0)], 0.04, TIMBER, n=4); [k.tube([(0.8 + 0.22 * i, -1.35, 0.97), (0.85 + 0.22 * i, -0.8, 0.97)], [0.07, 0.02], STEEL_L, n=4, flat=(1, 0.3)) for i in range(3)]; k.crates([(-1.2, 0.6, 0.7, 10), (0.9, 0.8, 0.8, -8)]); k.keg(0.1, 0.9, 0.3)
    return k
def titent2(n): return titent(n, 1)
def tistall(n): return titent(n, 2)
def bench(k, x, y, turn):
    m = k.mark(); k.box((1.7, 0.7, 0.16), (0, 0, 0.72), paint=OLDWOOD); [k.prism([(q - 0.3, 0), (q + 0.3, 0), (q + 0.14, 0.72), (q - 0.14, 0.72)], -0.25, 0.25, DARKI) for q in (-0.55, 0.55)]; k.box((0.3, 0.3, 0.2), (0.6, 0, 0.88), paint=STEEL); k.box((0.09, 0.42, 0.22), (0.6, -0.12, 1.02), paint=STEEL_L); k.tube([(-0.6, -0.15, 0.93), (-0.1, 0.1, 0.93)], 0.04, TIMBER, n=4); k.box((0.22, 0.12, 0.12), (-0.62, -0.16, 0.88), rot=(0, 0, 25), paint=STEEL); k.box((0.4, 0.25, 0.08), (0.05, -0.15, 0.88), rot=(0, 0, -12), paint=BRASS); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
def stove(k, x, y, s=1.0):
    m = k.mark(); k.lathe([(0.3, 0.15), (0.5, 0.4), (0.52, 0.75), (0.34, 1.05), (0.2, 1.12)], (0, 0, 0), 10, DARKI); [k.box((0.1, 0.1, 0.25), (a * 0.28, b * 0.28, 0), paint=IRON) for a in (-1, 1) for b in (-1, 1)]; k.cyl(0.13, 0.12, 1.3, (0, 0.05, 1.05), n=8, paint=IRON); k.cyl(0.24, 0.05, 0.18, (0, 0.05, 2.35), n=8, paint=DARKI); k.box((0.4, 0.12, 0.3), (0, -0.48, 0.42), paint=BRASS); k.box((0.28, 0.16, 0.18), (0, -0.48, 0.48), paint=Paint('#ff8828', dark=1.0, glow=('#d85810', 0.4))); k.ring(0.54, 0.72, 0.07, n=10, paint=BRASS); k.group(m, scale=s); k.group(m, loc=(x, y, 0))
def darklamp(k, x, y, z=0):
    m = k.mark(); k.lathe([(0.34, 0), (0.24, 0.22), (0.13, 0.3), (0.2, 1.15), (0.26, 1.3)], (0, 0, 0), 6, DARKI); k.cyl(0.2, 0.2, 0.36, (0, 0, 1.3), n=6, paint=Paint('#ffa840', dark=1.0, glow=('#e07818', 0.4))); [k.box((0.05, 0.05, 0.4), (math.cos(a) * 0.23, math.sin(a) * 0.23, 1.28), paint=IRON) for a in (math.tau * i / 6 for i in range(6))]; k.cyl(0.36, 0.08, 0.26, (0, 0, 1.66), n=6, paint=DARKI); k.ring(0.06, 1.9, 0.12, n=6, paint=BRASS); k.group(m, loc=(x, y, z))
def tilamp(n): k = Hold(n, 1333); darklamp(k, 0, 0); return k
def tibench(n): k = Hold(n, 1334); bench(k, 0, 0, 0); k.logs(0.0, 0.95, 2, 1.2, 0.16, 90) if 0 else k.keg(1.2, 0.1, 0.26); return k
def tistove(n): k = Hold(n, 1335); stove(k, 0, 0, 1.0); [k.tube([(0.7 + 0.12 * (i % 2), -0.5 + 0.0 * i, 0.1 + 0.16 * (i // 2)), (0.72 + 0.12 * (i % 2), 0.45, 0.1 + 0.16 * (i // 2))], 0.08, TIMBER, n=6) for i in range(4)]; return k
def tiwood(n): k = Hold(n, 1336); [k.box((0.32, 2.0, 0.13), (x, 0, z), rot=(0, 0, a), paint=p) for x, z, a, p in ((-0.55, 0, 4, OLDWOOD), (-0.15, 0, -2, PLANK), (0.25, 0, 3, OLDWOOD), (0.62, 0, -5, PLANK), (-0.35, 0.14, -8, PLANK), (0.1, 0.14, 5, OLDWOOD), (0.45, 0.14, 12, PLANK), (-0.05, 0.28, -20, OLDWOOD))]; k.tube([(-0.85, -0.6, 0), (0.0, -0.72, 0.5), (0.85, -0.6, 0)], 0.04, IRON, n=4); return k
def tibanner(n):
    """The Brotherhood's standard: a dark iron mast, a long ember cloth with an anvil on it."""
    k = Hold(n, 1337); k.cyl(0.34, 0.26, 0.26, (0, 0, 0), n=6, paint=DARKI); k.cyl(0.1, 0.08, 3.6, (0, 0, 0.2), n=6, paint=DARKI); k.cyl(0.16, 0.02, 0.4, (0, 0, 3.8), n=6, paint=BRASS); k.box((1.3, 0.12, 0.12), (0, 0, 3.4), paint=DARKI); k.sheet([(-0.5, -0.1, 3.38), (0.5, -0.1, 3.38), (0.5, -0.16, 1.6), (0, -0.18, 1.25), (-0.5, -0.16, 1.6)], [[0, 1, 2, 3, 4]], STRIPE); k.box((0.56, 0.05, 0.14), (0, -0.19, 2.62), paint=DARKI); k.box((0.2, 0.05, 0.3), (0, -0.19, 2.34), paint=DARKI); k.box((0.42, 0.05, 0.12), (0, -0.19, 2.24), paint=DARKI); [k.tube([(s * 0.5, -0.12, 3.38), (s * 0.5, -0.18, 1.6), (0, -0.2, 1.25)], 0.03, BRASS, n=4) for s in (-1, 1)]; return k
def ticrane(n):
    """The Dark Iron crane: a riveted iron stump, a turntable on it, a long humped jib with a counterweight behind and a crate on the chain."""
    k = Hold(n, 1338); k.loft(4, [(1.9, 0), (1.75, 0.5), (1.35, 1.6), (1.0, 2.7), (1.1, 3.1)], DARKI); k.box((2.9, 2.9, 0.35), (0, 0, 0), paint=IRON)
    for a in range(4): m = k.mark(); [k.tube([(s * q * 0.7, -q * 0.7 - 0.03, z) for q, z in ((1.88, 0.05), (1.75, 0.55), (1.35, 1.65), (1.0, 2.75))], 0.09, RUST, n=4) for s in (-1, 1)]; k.box((1.5, 0.14, 0.95), (0, -1.2, 0.6), rot=(-14, 0, 0), paint=IRON); k.box((0.95, 0.12, 0.85), (0, -0.92, 1.72), rot=(-13, 0, 0), paint=IRON); [k.ball(0.07, (x, -1.25 + z * 0.24, 0.78 + z * 1.4), paint=RUST, sub=1) for x in (-0.42, 0.42) for z in (0, 0.4)]; k.group(m, rot=(0, 0, 90 * a))
    m = k.mark(); k.cyl(1.35, 1.45, 0.3, (0, 0, 3.0), n=12, paint=RUST); k.cyl(1.0, 1.0, 0.3, (0, 0, 3.3), n=12, paint=IRON); [k.prism([(-0.75, 3.5), (0.75, 3.5), (0.4, 4.9), (-0.4, 4.9)], y - 0.09, y + 0.09, DARKI) for y in (-0.45, 0.45)]; k.cyl(0.32, 0.32, 1.3, (0, 0.65, 4.55), rot=(90, 0, 0), n=10, paint=BRASS)
    k.fin([(-2.4, 0, 4.0), (-0.9, 0, 4.5), (0.6, 0, 5.1), (2.2, 0, 5.9), (3.6, 0, 6.0), (4.2, 0, 5.75)], [0.6, 0.62, 0.58, 0.45, 0.32, 0.25], [0.95, 0.85, 0.75, 0.55, 0.4, 0.3], DARKI, side=(0, 1, 0)); [k.box((0.14, 0.75, 0.95), (x, 0, z - 0.45), rot=(0, -22, 0), paint=RUST) for x, z in ((-0.3, 4.75), (0.9, 5.2), (1.9, 5.72))]; k.box((1.1, 1.3, 1.0), (-2.4, 0, 3.3), paint=IRON, taper=0.85); [k.box((1.16, 1.36, 0.1), (-2.4, 0, z), paint=RUST) for z in (3.45, 4.05)]; k.tube([(4.1, 0, 5.7), (4.1, 0, 2.3)], 0.045, IRON, n=4); [k.tube([(4.1, 0, 2.3), (4.1 + a * 0.4, b * 0.4, 1.75)], 0.03, IRON, n=4) for a in (-1, 1) for b in (-1, 1)]; k.box((0.9, 0.9, 0.75), (4.1, 0, 1.0), paint=OLDWOOD); k.box((0.96, 0.96, 0.1), (4.1, 0, 1.65), paint=TIMBER); [k.box((0.9, 0.2, 0.06), (4.1, y, 1.75), paint=OLDWOOD) for y in (-0.3, 0, 0.3)]; k.group(m, scale=0.92, rot=(0, 0, 24)); return k
ALL = {**lands(dwhovel, 'sgw'), **lands(dwhouse, 'g'), **lands(dwsmith, 'sg'), **lands(dwstable, 'w'), **lands(dwtower, 'gw'), **lands(dwkeep, 'gw'), **lands(dwlamp, 'sgw'), **lands(dwfence, 'sg'), **lands(dwbanner, 'sgw'), **lands(dwfire, 'sgw'),
    **{f.__name__: f for f in (whwall, whgate, whtower, whinn, dwstall, dwtent, dwkegs, dwrack, dwcannon, dwgyro, dwbarrow, titent, titent2, tistall, tilamp, tibench, tistove, tiwood, tibanner, ticrane)}}
if __name__ == '__main__': lm_elftowns.WANT, lm_elftowns.OUT = WANT, OUT; main(ALL)
