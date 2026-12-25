# The Blood Pact's towns, the rest (docs/horde-towns.md): the tauren's hide tents and totems, the trolls' thatch and tusks, and
# the Forsaken's, both the old rotting houses of Tirisfal and the gothic ones they built in the north.
#
#   python scripts/blender/lm_pact2.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from lm_pact import *
from lm_fallen import PALE, GREY_R, GRAVE
TEALP = P('#2f8078', '#3f968c', 0.85, 0.2); REDP = P('#8a2a20', '#a23a2c', 0.85, 0.2); LOGT = P('#7c5c40', '#94714f', 0.72, 0.3, var='#694c34'); BROWNHIDE = P('#6a4a34', '#805c42', 0.72, 0.35, var='#573c2a'); BARE = P('#a8906c', '#c0a884', 0.75, 0.25, var='#94805e'); WHITEP = P('#d8d0bc', None, 0.9, 0.15)
STRAWT = [P('#a87c30', None, 0.85, 0.36, var='#8e6626'), P('#ba8e3c', None, 0.85, 0.36, var='#9e762e'), P('#966c28', None, 0.85, 0.36, var='#ac8234')]; THATCH = Roof('#ac8032', '#946a28', '#7a5620'); BOUND = P('#5c2e22', '#743c2c', 0.72, 0.3, var='#4a241a'); GREYB = P('#8a8478', '#a09a8c', 0.72, 0.35, var='#767066'); PATCH = P('#a87838', '#c08e48', 0.75, 0.4, var='#8a5c2a')

class Taur(Pact):
    def cone(self, prof, n, paint=WHITEHIDE, at=(0, 0), seams=True, turn=0.0, z=0):
        """Hides stretched over poles through (radius, height) rings, laced down every seam."""
        q = [(r, h + z) for r, h in prof]; self.loft(n, q, paint, at, turn)
        for i in range(n) if seams else (): self.tube([(at[0] + x, at[1] + y, h) for (x, y), h in ((ring(n, r * 1.015, turn)[i], h) for r, h in q)], 0.055, LASH, n=4)
    def carvedpost(self, x, y, h=1.7, r=0.3, band=REDP):
        self.cyl(r, r * 0.92, h, (x, y, 0), n=8, paint=LOGT); [self.cyl(r * 1.07, r * 1.05, 0.12, (x, y, z * h), n=8, paint=band) for z in (0.25, 0.7)]; self.cyl(r * 1.12, 0.05, r * 1.1, (x, y, h), n=8, paint=BARE)
    def pole(self, x, y, h=5.0, r=0.42, wings=(), horns=False, beak=True):
        """A painted totem pole: bands of teal and red honeycomb round a trunk, carved wings, a beak or a bull's horns at its head."""
        m = self.mark(); self.cyl(r * 1.1, r * 0.94, h, (0, 0, 0), n=8, paint=LOGT, rings=3, jitter=0.02)
        for i, z in enumerate((0.1, 0.24, 0.42, 0.6, 0.78, 0.94)): self.cyl(r * 1.16, r * 1.14, 0.12, (0, 0, h * z), n=8, paint=REDP)
        for b, z in enumerate((0.27, 0.45)):
            for i in range(8): a = math.radians(-90 + 45 * i); m2 = self.mark(); self.prism([(-r * 0.3, 0.1), (0, 0), (r * 0.3, 0.1), (r * 0.3, h * 0.1), (0, h * 0.125), (-r * 0.3, h * 0.1)], -r * 1.07, -r * 0.9, TEALP if (i + b) % 2 else WHITEP); self.group(m2, rot=(0, 0, math.degrees(a) + 90)); self.group(m2, loc=(0, 0, h * z))
        for z, w in wings:
            for s in (-1, 1): self.prism([(s * r * 0.8, h * z), (s * (r + w), h * z + 0.18), (s * (r + w), h * z + 0.62), (s * r * 0.8, h * z + 0.75)], -0.12, 0.12, LOGT); [self.prism([(s * (r + w * t), h * z + 0.12), (s * (r + w * (t + 0.2)), h * z + 0.16), (s * (r + w * (t + 0.2)), h * z + 0.64), (s * (r + w * t), h * z + 0.68)], -0.17, 0.17, q) for t, q in ((0.12, REDP), (0.45, TEALP), (0.78, REDP))]
        z = h * 0.82; self.box((r * 1.5, r * 0.5, h * 0.09), (0, -r * 0.95, z), paint=WHITEP); [self.ball(r * 0.2, (s * r * 0.42, -r * 1.22, z + h * 0.05), paint=VOID, sub=1) for s in (-1, 1)]
        if beak: self.prism([(-r * 0.34, z), (r * 0.34, z), (0, z - h * 0.09)], -r * 1.9, -r * 0.9, TEALP)
        if horns: self.box((r * 2.6, r * 2.0, 0.5), (0, 0, h), paint=LOGT); self.box((r * 2.64, r * 2.04, 0.12), (0, 0, h + 0.3), paint=REDP); [self.tube([(s * r * 1.2, 0, h + 0.25), (s * r * 2.6, -0.05, h + 0.2), (s * r * 3.4, -0.1, h + 0.85)], [r * 0.5, r * 0.36, 0.03], BARE, n=7) for s in (-1, 1)]
        else: self.cyl(r * 1.1, 0.1, 0.4, (0, 0, h), n=8, paint=LOGT)
        self.group(m, loc=(x, y, 0))
def tepee():
    """Bloodhoof's great tepee: tall laced hides on long crossed poles, out of a bowl of logs, a plank way up to it between posts."""
    k = Taur('lm_pt_tepee', 760); k.cyl(3.5, 3.9, 0.7, (0, 0, 0), n=16, paint=BROWNHIDE); k.cyl(3.7, 3.6, 0.1, (0, 0, 0.68), n=16, paint=GREYPLANK)
    for j in range(3): [k.tube([(math.cos(a) * (3.62 + 0.13 * j), math.sin(a) * (3.62 + 0.13 * j), 0.18 + 0.24 * j), (math.cos(a + 0.5) * (3.62 + 0.13 * j), math.sin(a + 0.5) * (3.62 + 0.13 * j), 0.14 + 0.24 * j)], 0.15, LOGT if j % 2 else BEAM_L, n=5) for a in (i / 13 * math.tau + j * 0.2 for i in range(13)) if abs((math.degrees(a + 0.25) + 90 + 180) % 360 - 180) > 16]
    k.cone([(2.9, 0.7), (2.0, 1.9), (1.25, 3.5), (0.5, 5.4)], 10); [k.tube([(x, y, 5.0), (x * 0.1 - y * 0.25, y * 0.1 + x * 0.25, 6.0), (-x * 0.9 - y * 0.5, -y * 0.9 + x * 0.5, k.r.uniform(7.0, 7.9))], [0.12, 0.11, 0.09], BEAM_L, n=5) for x, y in ring(10, 0.62)]
    for i in (1, 4, 6, 9): a = math.radians(-90 + 36 * i); k.tube([(math.cos(a) * 3.7, math.sin(a) * 3.7, 0.7), (math.cos(a) * 2.6, math.sin(a) * 2.6, 1.7), (math.cos(a) * 1.7, math.sin(a) * 1.7, 2.9)], [0.3, 0.2, 0.05], BROWNHIDE, n=6)
    m = k.mark(); k.prism([(-0.7, 0.7), (0.7, 0.7), (0.32, 2.6), (-0.32, 2.6)], -2.9, -1.4, VOID); k.tube([(-0.85, -2.95, 0.7), (-0.3, -2.0, 2.9)], 0.1, BARE, n=5); k.tube([(0.85, -2.95, 0.7), (0.3, -2.0, 2.9)], 0.1, BARE, n=5); k.group(m)
    [k.box((1.7, 0.42, 0.7 - 0.17 * i), (0, -3.75 - 0.4 * i, 0), paint=GREYPLANK if i % 2 else BEAM_L) for i in range(4)]; [k.carvedpost(s * 1.25, -4.0, 1.5, 0.27) for s in (-1, 1)]; return k
def roundtent():
    """The tauren's broad tent: a ring of carved stumps hung with brown hide under a wide laced white roof, a little capped lantern on
    top, great horns at the way in."""
    k = Taur('lm_pt_roundtent', 761); r = 3.4; k.cyl(r * 0.94, r * 0.96, 1.8, (0, 0, 0), n=16, paint=BROWNHIDE); k.cone([(r * 1.2, 1.55), (r * 0.8, 2.25), (r * 0.42, 3.1), (0.75, 3.75)], 10); k.loft(10, [(r * 1.2, 1.45), (r * 1.2, 1.58)], LASH)
    for x, y in ring(10, r * 1.08): k.carvedpost(x, y, 1.5, 0.26)
    [k.tube([(sx * 0.42, sy * 0.42, 3.6), (sx * 0.46, sy * 0.46, 4.5)], 0.1, BEAM_L, n=5) for sx in (-1, 1) for sy in (-1, 1)]; k.cyl(0.95, 0.12, 0.8, (0, 0, 4.4), n=8, paint=BROWNHIDE); k.cyl(1.0, 0.95, 0.1, (0, 0, 4.36), n=8, paint=BEAM_L); k.prism([(-0.85, 0), (0.85, 0), (0.7, 1.75), (-0.7, 1.75)], -r * 1.06, -r * 0.7, VOID); k.box((2.3, 0.35, 0.3), (0, -r * 1.12, 1.75), paint=LOGT)
    for s in (-1, 1): k.tube([(s * 1.15, -r * 1.08, 1.9), (s * 2.0, -r * 1.2, 2.2), (s * 2.3, -r * 1.24, 3.2)], [0.28, 0.22, 0.03], BARE, n=7); k.carvedpost(s * 1.2, -r * 1.1, 1.9, 0.27, TEALP)
    k.skull(0, -r * 1.2, 1.95, 0.32); return k
def tlodge():
    """Camp Mojache's longhouse: three humps of laced hide between crossed planks, a horned totem pole before the door and tusks at its foot."""
    k = Taur('lm_pt_tlodge', 762); W = 2.4
    for i, (y0, y1, h) in enumerate(((-2.4, 0.0, 3.5), (0.0, 2.2, 3.0), (2.2, 4.2, 2.6))):
        for s in (-1, 1): N = 5; pts = [(s * W * (1 - t) ** 0.72 * (0.94 ** i), 1.0 + (h - 1.0) * t) for t in (j / N for j in range(N + 1))]; v = [(x, y, z) for y in (y0, y1) for x, z in pts]; f = [[j, j + 1, N + 2 + j, N + 1 + j] for j in range(N)]; k.mesh(v + [(x * 0.96, y, z - 0.08) for x, y, z in v], f + [[q + 2 * N + 2 for q in reversed(g)] for g in f], WHITEHIDE); [k.tube([(x * 1.02, y, z + 0.03) for x, z in pts], 0.05, LASH, n=4) for y in ((y0 + y1) / 2,)]
        for y in (y0, y1): [k.tube([(s * W * 1.12, y, 0.6), (s * W * 0.72, y, h * 0.72), (-s * 0.5, y, h + 0.75)], [0.2, 0.18, 0.14], BARE, n=4) for s in (-1, 1)]
        [k.box((0.16, y1 - y0, 1.25), (s * W * 0.94, (y0 + y1) / 2, 0), paint=BROWNHIDE) for s in (-1, 1)]; [k.carvedpost(s * W * 1.08, y1 - 0.1, 1.15, 0.28) for s in (-1, 1)]
    k.prism([(-W * 0.92, 0), (W * 0.92, 0), (W * 0.9, 1.0), (0.9, 2.7), (0, 3.3), (-0.9, 2.7), (-W * 0.9, 1.0)], -2.3, -2.1, BROWNHIDE); k.prism([(-W * 0.92, 0), (W * 0.92, 0), (W * 0.86, 1.0), (0, 2.5), (-W * 0.86, 1.0)], 4.0, 4.15, BROWNHIDE); k.prism([(-1.2, 0), (1.2, 0), (1.05, 1.9), (-1.05, 1.9)], -2.4, -2.0, VOID); k.pole(0, -3.0, 5.0, 0.5, ((0.5, 1.0),), True); k.tube([(-1.9, -2.6, 1.95), (-0.8, -3.2, 1.75), (0.8, -3.2, 1.75), (1.9, -2.6, 1.95)], 0.15, ROPEP, n=6)
    for s in (-1, 1): k.carvedpost(s * 1.35, -2.85, 1.8, 0.34, TEALP); k.tube([(s * 1.4, -3.1, 1.1), (s * 1.8, -3.9, 0.7), (s * 1.75, -4.6, 0.9)], [0.3, 0.24, 0.03], BARE, n=7)
    return k
ROPEP = P('#7a6440', '#92794e', 0.75, 0.3)
def belltent():
    """The Crossroads' white tents: a tall laced bell on a stump of logs, its skirt pegged out on short posts."""
    k = Taur('lm_pt_belltent', 763); k.cyl(1.35, 1.3, 1.5, (0, 0, 0), n=12, paint=BEAM_L); k.cone([(2.35, 1.0), (1.3, 1.95)], 8); k.cone([(1.32, 1.9), (1.36, 2.15), (1.05, 3.3), (0.45, 4.2)], 8); k.loft(8, [(2.36, 0.92), (2.38, 1.03)], REDP); k.cyl(0.6, 0.12, 0.7, (0, 0, 4.1), n=7, paint=LOGT)
    [k.tube([(x, y, 0), (x * 0.97, y * 0.97, 1.05)], 0.11, BARE, n=5) for x, y in ring(8, 2.3)]; k.prism([(-0.6, 0), (0.6, 0), (0.5, 1.45), (-0.5, 1.45)], -1.5, -0.9, VOID); k.prism([(-0.75, 1.0), (0.75, 1.0), (0.42, 2.0), (-0.42, 2.0)], -2.24, -1.26, BROWNHIDE); return k
def poletall(): k = Taur('lm_pt_totem', 764); k.pole(0, 0, 4.6, 0.42, ((0.62, 0.9),)); [k.rock(0.3, (math.cos(a) * 0.62, math.sin(a) * 0.62, 0), paint=ROCK) for a in (0.3, 1.8, 3.2, 4.7)]; return k
def wingtotem():
    """Bloodhoof's eagle: a carved bird on a post in a ring of stones, its feathered wings thrown up wide."""
    k = Taur('lm_pt_eagle', 765); k.drum(0.95, 0.9, 0, 0.4, 1, n=9, paints=RUBBLE.tones); k.cyl(0.28, 0.22, 2.0, (0, 0, 0), n=8, paint=LOGT); [k.cyl(0.32, 0.31, 0.1, (0, 0, z), n=8, paint=REDP) for z in (0.7, 1.3)]; k.ball(0.36, (0, -0.05, 2.35), scale=(1, 1.1, 1), paint=WHITEHIDE, sub=2); k.prism([(-0.14, 2.38), (0.14, 2.38), (0, 2.12)], -0.75, -0.3, GOLD)
    for s in (-1, 1): k.tube([(s * 0.2, 0, 1.75), (s * 1.1, 0.05, 2.3), (s * 2.1, 0.1, 2.9)], [0.16, 0.13, 0.06], LOGT, n=5); [k.prism([(s * (0.35 + 0.27 * i), 1.8 + 0.17 * i), (s * (0.62 + 0.27 * i), 1.95 + 0.17 * i), (s * (0.72 + 0.3 * i), 1.12 + 0.13 * i), (s * (0.46 + 0.3 * i), 0.98 + 0.13 * i)], -0.05, 0.05, BROWNHIDE if i % 2 else P('#8a5c3c', '#a0704a', 0.72, 0.3)) for i in range(6)]
    return k
def hidefence():
    """Four metres of the tauren's fence: brown hides sagging between carved posts."""
    k = Taur('lm_pt_hidefence', 766); [k.carvedpost(x, 0, 1.75, 0.3) for x in (-2, 0, 2)]
    for x0 in (-2, 0):
        N = 6; v = [(x0 + 2 * i / N, y, z - 0.32 * math.sin(i / N * math.pi) * (1 if t else 0.2)) for y in (-0.06, 0.06) for t, z in ((0, 0.3), (1, 1.6)) for i in range(N + 1)]; M = N + 1; f = [[i, i + 1, M + i + 1, M + i] for i in range(N)]; k.mesh(v, f + [[q + 2 * M for q in reversed(g)] for g in f] + [[M + i, M + i + 1, 3 * M + i + 1, 3 * M + i] for i in range(N)], BROWNHIDE)
    return k
def tgate():
    k = Taur('lm_pt_tgate', 767); [k.pole(s * 3.2, 0, 3.9, 0.44, ((0.66, 0.7),)) for s in (-1, 1)]; k.tube([(-3.9, 0, 4.2), (3.9, 0, 4.2)], 0.2, BARE, n=6); [k.tube([(s * 3.8, 0, 4.2), (s * 4.6, 0, 4.4), (s * 4.8, 0, 5.1)], [0.2, 0.16, 0.02], BARE, n=6) for s in (-1, 1)]; k.skull(0, -0.1, 4.2, 0.45); [k.tube([(s * 0.35, 0, 4.7), (s * 1.0, 0, 4.9), (s * 1.2, 0, 5.4)], [0.13, 0.1, 0.01], BONE, n=5) for s in (-1, 1)]; [k.carvedpost(s * 3.95, 0, 1.7, 0.28) for s in (-1, 1)]; return k
def tstall():
    k = stall('lm_pt_tstall', 768, WHITEHIDE, BEAM_L, BARE); return k
def drums():
    """The tauren's gathering ring: a fire between hide drums."""
    k = Taur('lm_pt_drums', 769); k.fire(0, 0, 1.15)
    for a, s in ((200, 1.0), (250, 0.8), (320, 0.9), (20, 0.8), (110, 1.0)): t = math.radians(a); x, y = math.cos(t) * 1.9, math.sin(t) * 1.9; k.cyl(0.4 * s, 0.5 * s, 0.7 * s, (x, y, 0), n=10, paint=REDP if a % 20 else LOGT); k.cyl(0.52 * s, 0.5 * s, 0.1, (x, y, 0.7 * s), n=10, paint=WHITEHIDE)
    return k

# ---- the trolls: Sen'jin, Revantusk, Shadowprey, Zabra'jin ----
class Trol(Pact):
    def thatch(self, n, r0, z0, r1, z1, rows=3, at=(0, 0)): self.tiled(n, r0, z0, r1, z1, rows, at=at, paints=STRAWT, ridge=False, size=0.7)
    def bound(self, pts, r=0.2, every=0.8):
        """A dark pole bound round with red-brown cord."""
        q = [Vector(p) for p in spline(pts, 3)]; self.tube(q, r, BOUND, n=7); run = 0
        for a, b in zip(q, q[1:]):
            run += (b - a).length
            if run > every: run = 0; d = (b - a).normalized(); self.tube([b - d * 0.09, b + d * 0.09], r * 1.22, ROPEP, n=7)
    def tuskarch(self, y, w, h, r=0.24): [self.tube([(s * w * 1.0, y, 0), (s * w * 1.1, y, h * 0.4), (s * w * 0.72, y, h * 0.78), (s * 0.03, y, h)], [r, r * 0.95, r * 0.7, 0.04], TUSK, n=7) for s in (-1, 1)]
def trolhall():
    """Sen'jin's longhouse: a humped golden thatch whose front runs up to a point between two bound poles, grey boards in it, a tusk arch
    at the door, masks, and a thatched lookout riding on its back."""
    k = Trol('lm_pt_trolhall', 770); W, h = 2.3, 1.5; y0, y1 = -2.9, 3.6
    for i in range(16): [k.box((0.1, 0.36, h), (s * W, y0 + 0.4 + 0.4 * i, 0), rot=(0, 0, k.r.uniform(-6, 6)), paint=GREYB if i % 2 else BARE) for s in (-1, 1)]
    k.pitched(W, h, 2.7, y0, y1, THATCH, rows=7, bow=0.5, over=0.4, ends=GREYB, sag=0.25, lift=0.3)
    for y in (y0 - 0.12, y1 + 0.1): [k.bound([(s * (W + 0.35), y, 0), (s * (W + 0.55), y, 1.6), (s * 1.35, y, 3.3), (s * 0.1, y, 4.55), (-s * 0.6, y, 5.1)], 0.19) for s in (-1, 1)]
    F = y0 - 0.02; [k.box((2 * W * (1 - 0.13 * i), 0.1, 0.4), (0, F, 1.5 + 0.44 * i), rot=(0, k.r.uniform(-1.5, 1.5), 0), paint=GREYB if i % 2 else BARE) for i in range(5)]; k.box((W * 2, 0.12, 1.5), (0, F, 0), paint=BARE); k.prism([(-0.75, 0), (0.75, 0), (0.7, 1.7), (-0.7, 1.7)], F - 0.14, F + 0.4, VOID); k.tuskarch(F - 0.55, 1.35, 3.0)
    [k.box((1.7, 0.36, 0.13 * (2 - i)), (0, F - 0.35 - 0.36 * i, 0), paint=GREYB) for i in range(2)]; [k.mask(s * 1.35, F - 0.12, 1.9, 0.42) for s in (-1, 1)]; m = k.mark(); [k.bound([(x, y, 0), (x * 1.1, y * 1.1, 1.3)], 0.11, 0.5) for x, y in ring(6, 1.2)]; k.cyl(1.4, 1.4, 0.14, (0, 0, 0), n=10, paint=GREYB); k.thatch(10, 2.1, 1.05, 1.15, 1.75, 2); k.thatch(10, 1.25, 1.65, 0.1, 3.0, 3); k.group(m, loc=(0, 1.0, 3.6)); return k
def _mask(self, x, y, z, s=0.5, turn=0):
    """A carved face: a long painted board, white-ringed eyes, tusks."""
    m = self.mark(); self.prism([(-0.5 * s, 0), (0, -0.55 * s), (0.5 * s, 0), (0.6 * s, 0.9 * s), (0, 1.35 * s), (-0.6 * s, 0.9 * s)], -0.08, 0.02, LOGT); self.prism([(-0.13 * s, 0.1 * s), (0.13 * s, 0.1 * s), (0.08 * s, 0.75 * s), (-0.08 * s, 0.75 * s)], -0.2, -0.05, TEALP)
    for q in (-1, 1): self.ball(0.18 * s, (q * 0.28 * s, -0.09, 0.62 * s), scale=(1.1, 0.4, 0.8), paint=WHITEP, sub=1); self.ball(0.09 * s, (q * 0.28 * s, -0.15, 0.62 * s), scale=(1, 0.5, 1), paint=VOID, sub=1); self.tube([(q * 0.26 * s, -0.08, 0), (q * 0.5 * s, -0.2, 0.05 * s), (q * 0.52 * s, -0.2, 0.36 * s)], [0.08 * s, 0.07 * s, 0.01], TUSK, n=5)
    self.box((0.9 * s, 0.06, 0.12 * s), (0, -0.1, 0.92 * s), paint=REDP); self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, z))
Trol.mask = _mask
def trolwatch():
    """Their lookout: a round deck high on four bound legs bowed outward, a drum on it, a pointed thatch over all."""
    k = Trol('lm_pt_trolwatch', 771); H = 3.3
    for sx in (-1, 1):
        for sy in (-1, 1): k.bound([(sx * 1.25, sy * 1.25, 0), (sx * 0.95, sy * 0.95, 1.4), (sx * 1.05, sy * 1.05, 2.6), (sx * 1.7, sy * 1.7, 3.9)], 0.17)
    k.cyl(1.75, 1.8, 0.16, (0, 0, H), n=10, paint=GREYB); [k.tube([(x, y, H), (x, y, H + 1.9)], 0.09, BOUND, n=5) for x, y in ring(6, 1.35)]; [k.tube([(*a, H + 0.75), (*b, H + 0.75)], 0.07, BOUND, n=4) for a, b in zip(ring(6, 1.35), ring(6, 1.35)[1:] + ring(6, 1.35)[:1])]; k.cyl(0.42, 0.42, 0.5, (0, -0.35, H + 0.75), rot=(90, 0, 0), n=10, paint=REDP); k.cyl(0.44, 0.44, 0.06, (0, -0.86, H + 0.75), rot=(90, 0, 0), n=10, paint=WHITEHIDE)
    k.thatch(10, 2.3, H + 1.6, 1.25, H + 2.3, 2); k.thatch(10, 1.35, H + 2.2, 0.08, H + 3.7, 4); k.tube([(0.9, -1.8, 0), (0.55, -1.3, H + 0.1)], 0.06, BOUND, n=4); k.tube([(1.35, -1.8, 0), (1.0, -1.3, H + 0.1)], 0.06, BOUND, n=4); [k.box((0.55, 0.07, 0.07), (1.12 - 0.35 * t / 8, -1.8 + 0.5 * t / 8, H * t / 8), paint=BOUND) for t in range(1, 8)]; return k
def trolhut():
    """An open hut on a low deck: a shaggy pointed thatch on six posts, hammock, pots and fish inside."""
    k = Trol('lm_pt_trolhut', 772); k.cyl(2.5, 2.5, 0.3, (0, 0, 0), n=12, paint=GREYB); [k.bound([(x, y, 0), (x, y, 2.1)], 0.14, 0.6) for x, y in ring(6, 2.1)]; k.thatch(12, 3.1, 1.75, 1.9, 2.55, 3); k.thatch(12, 2.0, 2.45, 0.08, 4.3, 4); k.box((1.4, 0.6, 0.6), (0, 0.8, 0.3), paint=BARE); k.pots([(-1.1, 0.3, 0.3), (1.2, 0.4, 0.34)]); k.box((1.5, 0.5, 0.16), (0, -2.75, 0), paint=GREYB); [k.tusk(s * 1.1, -2.6, 1.7, (s * 0.4, -0.2), 0.16, 1) for s in (-1, 1)]; k.mask(0, -2.75, 2.2, 0.45); return k
def patchtent():
    """Sen'jin's hide dome: patched golden skins drawn over a hump, a bound arch for a door with stones stepped up to it, a tusk above."""
    k = Trol('lm_pt_patchtent', 773); n = 14; k.lathe([(2.45, 0), (2.6, 0.8), (2.3, 1.7), (1.6, 2.5), (0.7, 2.95), (0.1, 3.05)], (0, 0.5, 0), n, PATCH, wob=lambda i, r, z: (r * (1 + 0.04 * math.sin(i * 2.3)), z)); [k.tube([(math.cos(a) * r, 0.5 + math.sin(a) * r, z) for r, z in ((2.62, 0.1), (2.68, 0.8), (2.38, 1.72), (1.66, 2.54), (0.72, 3.0))], 0.08, BOUND, n=5) for a in (i / 7 * math.tau + 0.3 for i in range(7))]
    [k.ball(0.55, (math.cos(a) * 2.1, 0.5 + math.sin(a) * 2.1, 1.75), scale=(1, 1, 0.55), rot=(0, 40, math.degrees(a)), paint=P('#7e5428', '#94663a', 0.8, 0.3), sub=1) for a in (0.9, 2.4, 3.9, 5.6)]; k.bound([(-1.15, -2.3, 0), (-1.3, -2.35, 1.1), (-0.75, -2.35, 2.1), (0.3, -2.35, 2.75)], 0.17, 0.6); k.bound([(1.15, -2.3, 0), (1.3, -2.35, 1.1), (0.75, -2.35, 2.1), (-0.3, -2.35, 2.75)], 0.17, 0.6)
    k.prism([(-1.1, 0), (1.1, 0), (1.15, 1.0), (0.65, 2.0), (0, 2.45), (-0.65, 2.0), (-1.15, 1.0)], -2.25, -1.0, P('#8a5e2c', '#a07038', 0.75, 0.3)); k.prism([(-0.75, 0), (0.75, 0), (0.78, 1.0), (0, 1.9), (-0.78, 1.0)], -2.32, -1.2, VOID); [k.rock(0.36, (x, -2.7 - 0.25 * (abs(x) < 0.4), 0), scale=(1.2, 1, 0.5), paint=ROCK) for x in (-0.55, 0, 0.55)]; k.tube([(-0.9, -2.5, 2.45), (0, -2.65, 2.75), (0.9, -2.5, 2.45)], [0.02, 0.2, 0.02], TUSK, n=6); return k
def tuskfence():
    """Four metres of the trolls' fence: tall tusks lashed to two rails."""
    k = Trol('lm_pt_tuskfence', 774); [k.bound([(-2, 0, z), (2, 0, z)], 0.09, 0.9) for z in (0.55, 1.05)]; [k.tusk(x, -0.08, k.r.uniform(1.6, 2.2) if i % 2 == 0 else 1.3, (0.12 * (i % 3 - 1), -0.35), 0.17, 1) for i, x in enumerate((-1.95, -1.3, -0.65, 0, 0.65, 1.3, 1.95))]; return k
def trolgate():
    k = Trol('lm_pt_trolgate', 775); [k.bound([(s * 3.2, 0, 0), (s * 3.5, 0, 1.8), (s * 2.4, 0, 3.7), (s * 0.3, 0, 5.0), (-s * 0.6, 0, 5.4)], 0.24) for s in (-1, 1)]; [k.tusk(s * 3.6, -0.3, 2.9, (-s * 0.5, 0), 0.26, 2) for s in (-1, 1)]; k.skull(0, -0.3, 4.4, 0.45); k.tube([(-1.7, 0, 4.1), (1.7, 0, 4.1)], 0.1, BOUND, n=5); [k.mask(s * 1.0, -0.1, 3.35, 0.42) for s in (-1, 1)]; [k.torch(s * 2.75, -0.5, 1.6) for s in (-1, 1)]; return k
def maskpost(): k = Trol('lm_pt_maskpost', 776); k.cyl(0.36, 0.3, 2.5, (0, 0, 0), n=8, paint=LOGT); [k.mask(0, -0.36, z, 0.66) for z in (0.55, 1.6)]; k.cyl(0.46, 0.05, 0.5, (0, 0, 2.5), n=8, paint=STRAWT[1]); [k.tusk(s * 0.5, 0, 1.2, (s * 0.2, 0), 0.11, 1) for s in (-1, 1)]; return k
def cauldron():
    """Sen'jin's stew pot: a black iron cauldron on a fire, a skull on a stake beside it."""
    k = Trol('lm_pt_cauldron', 777); k.fire(0, 0, 0.9, False); k.lathe([(0.5, 0.55), (0.95, 0.8), (1.02, 1.25), (0.82, 1.62), (0.95, 1.75), (0.8, 1.75), (0.7, 1.55)], (0, 0, 0), 12, IRON); k.disc(0.74, (0, 0, 1.6), n=10, paint=P('#5a7a2c', '#6e9238')); [k.tube([(math.cos(a) * 0.72, math.sin(a) * 0.72, 0.75), (math.cos(a) * 0.95, math.sin(a) * 0.95, 0)], [0.12, 0.07], IRON, n=5) for a in (0.5, 2.6, 4.7)]; k.tube([(1.7, -0.5, 0), (1.7, -0.5, 1.7)], 0.08, BARE, n=5); k.skull(1.7, -0.5, 1.6, 0.26); k.pots([(-1.6, -0.5, 0.3), (-1.7, 0.3, 0.26)]); return k
def trolstall(): return stall('lm_pt_trolstall', 778, BROWNHIDE, BOUND, TUSK)

# ---- the Forsaken: Brill, Tarren Mill, the Sepulcher; the Bulwark; Vengeance Landing and New Agamand ----
SHING = Roof('#66685e', '#585a52', '#42443e'); ROTWOOD = P('#7e7a70', '#949084', 0.72, 0.38, var='#6a665e'); LAMPG = Paint('#90d878', dark=1.0, glow=('#58b048', 0.35)); MARBLE = Stone('#727c86', '#666f7a', '#7e8892', '#88929c', '#58626c', '#40484f')
PURP = P('#34264a', '#46345e', 0.8, 0.2, var='#2a1e3c'); GOTHST = Stone('#4a4a62', '#424258', '#54546e', '#5e5e76', '#383848', '#26262e'); GWOOD = P('#3a302e', '#50443e', 0.7, 0.3, var='#2e2624'); GOTH_R = Roof('#46504a', '#3c4640', '#2c3430'); VIOW = Paint('#a878f8', dark=1.0, glow=('#8050f0', 0.35)); LANT = Paint('#ffd070', dark=1.0, glow=('#e09c30', 0.35)); VAT = Paint('#78f028', dark=1.0, glow=('#50d010', 0.35))
from lm_fallen import Fallen
class Dead(Pact):
    def dskull(self, x, y, z, s=0.36): self.ball(s, (x, y, z + s * 0.9), scale=(0.9, 0.95, 0.95), paint=BONE, sub=2); self.box((s * 0.9, s * 0.9, s * 0.5), (x, y - s * 0.25, z), paint=BONE); [self.ball(s * 0.27, (x + q * s * 0.36, y - s * 0.82, z + s * 0.85), paint=VOID, sub=1) for q in (-1, 1)]
    def lamp(self, x, y, z, paint=LANT, s=1.0): self.tube([(x, y, z + 0.75 * s), (x, y, z + 0.4 * s)], 0.025, IRON, n=4); self.cyl(0.13 * s, 0.17 * s, 0.32 * s, (x, y, z), n=6, paint=paint); self.cyl(0.22 * s, 0.04, 0.18 * s, (x, y, z + 0.32 * s), n=6, paint=IRON)
    def gwin(self, x, y, z, w=0.4, h=1.5): self.prism([(x - w * 0.75, z - 0.12), (x + w * 0.75, z - 0.12), (x + w * 0.75, z + h * 0.85), (x, z + h * 1.2), (x - w * 0.75, z + h * 0.85)], y - 0.08, y + 0.2, GWOOD); self.prism([(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + h * 0.8), (x, z + h), (x - w / 2, z + h * 0.8)], y - 0.13, y + 0.2, VIOW); self.box((0.05, 0.1, h * 0.95), (x, y - 0.14, z), paint=GWOOD); [self.box((w, 0.1, 0.05), (x, y - 0.14, z + h * t), paint=GWOOD) for t in (0.3, 0.6)]
    def finial(self, x, y, z, h=0.9): self.cyl(0.08, 0.05, h * 0.5, (x, y, z), n=5, paint=IRON); self.ball(0.11, (x, y, z + h * 0.5), paint=IRON, sub=1); self.cyl(0.07, 0.0, h * 0.5, (x, y, z + h * 0.5), n=5, paint=IRON)
def brillhall():
    """Brill's town hall: rotten boards under long sagging shingles, a braced timber clock tower at its shoulder, a gabled stone porch."""
    k = Dead('lm_pt_brillhall', 780); k.st = MARBLE; m = k.mark(); k.cottage(7.0, 4.0, 2.3, SHING, ROTWOOD, MARBLE, 2.5, False, False, sag=0.3); k.group(m, loc=(0, 0.6, 0)); X, Y = -2.0, -1.5; k.box((1.95, 1.95, 5.6), (X, Y, 0), paint=ROTWOOD)
    for sx in (-1, 1):
        for sy in (-1, 1): k.box((0.3, 0.3, 5.7), (X + sx * 0.95, Y + sy * 0.95, 0), paint=GWOOD)
    for z in (0.3, 1.9, 3.5, 5.1): k.box((2.25, 2.25, 0.2), (X, Y, z), paint=GWOOD)
    for z in (0.5, 2.1, 3.7): [k.box((0.13, 0.12, 1.95), (X + 0.7 * s, Y - 1.0, z - 0.25), rot=(0, -s * 45, 0), paint=GWOOD) for s in (-1, 1)]
    k.box((2.5, 2.5, 1.5), (X, Y, 5.5), paint=ROTWOOD); [k.box((0.28, 0.28, 1.6), (X + sx * 1.2, Y + sy * 1.2, 5.45), paint=GWOOD) for sx in (-1, 1) for sy in (-1, 1)]; k.cyl(0.66, 0.66, 0.1, (X, Y - 1.24, 6.25), rot=(90, 0, 0), n=16, paint=GWOOD); k.cyl(0.54, 0.54, 0.14, (X, Y - 1.24, 6.25), rot=(90, 0, 0), n=16, paint=PALE); k.box((0.07, 0.06, 0.44), (X, Y - 1.4, 6.25), paint=VOID); k.box((0.34, 0.06, 0.07), (X + 0.16, Y - 1.4, 6.22), paint=VOID)
    m = k.mark(); k.hip(2.5, 2.5, 7.0, 1.5, SHING, rows=4, over=0.5, curve=0.2); k.group(m, loc=(X, Y, 0)); m = k.mark(); k.box((2.3, 1.9, 2.1), (0, 0, 0), paint=ROTWOOD); k.pitched(1.15, 2.1, 1.5, -1.3, 1.6, SHING, rows=4, ends=ROTWOOD, over=0.35); k.round_door(-1.0, 1.1, 1.95, wood=False); k.window(0, -1.02, 2.45, 0.5, 0.45); k.steps(-1.1, 2, 1.7, 0.15, 0.32, sides=False); k.group(m, loc=(0.9, -2.2, 0)); [k.box((0.36, 0.36, 1.3), (0.9 + s * 1.15, -3.6, 0), paint=MARBLE.trim) for s in (-1, 1)]; [k.lamp(0.9 + s * 1.15, -3.6, 1.35, LAMPG, 1.3) for s in (-1, 1)]; [k.cyl(0.04, 0, 0.4, (-3.3 + 0.44 * i, 0.6, 4.85), n=4, paint=IRON) for i in range(16)]; return k
def brillhouse():
    """A Tirisfal house: leaning boards, a holed and sagging shingle roof with half its eaves gone, one dim green lamp."""
    k = Dead('lm_pt_brillhouse', 781); k.st = MARBLE; k.cottage(4.6, 3.4, 2.1, SHING, ROTWOOD, MARBLE, 2.0, True, True, sag=0.42); [k.box((w, d, 0.1), (x, y, z), rot=(a, 0, 8), paint=VOID) for x, y, z, w, d, a in ((-1.5, -1.0, 3.25, 0.8, 0.6, 46), (1.6, 0.9, 3.35, 0.7, 0.7, -46))]; [k.box((0.9, 0.1, 0.16), (x, -1.78, z), rot=(0, a, 0), paint=GWOOD) for x, z, a in ((-1.5, 1.2, 14), (1.5, 1.35, -10))]; k.tube([(0.95, -1.8, 1.9), (0.95, -2.2, 2.05)], 0.05, IRON, n=4); k.lamp(0.95, -2.2, 1.25, LAMPG, 1.2); return k
def brillchapel():
    """Tarren Mill's church: a pale plank bell tower with a tall patched spire, its nave falling in behind."""
    k = Fallen('lm_pt_brillchapel', 782, MARBLE); k.belfry(2.3, 5.0, ROTWOOD, SHING, (3.4, 4.2)); return k
def crypt():
    """The Sepulcher's tombs: a pale stone mausoleum, pillars and a carved pediment, its iron door ajar, graves beside it."""
    k = Fallen('lm_pt_crypt', 783, MARBLE); [k.box((4.6 - 0.5 * i, 5.2 - 0.5 * i, 0.24), (0, 0.4, 0.24 * i), paint=MARBLE.tones[i % 3]) for i in range(3)]; k.house(3.0, 3.6, 0.7, 2.9, 3, at=(0, 0.6), nw=4, nd=5); k.box((2.9, 3.5, 2.2), (0, 0.6, 0.7), paint=MARBLE.joint); k.box((3.7, 4.6, 0.3), (0, 0.4, 2.9), paint=MARBLE.trim); m = k.mark(); k.prism([(-1.95, 3.2), (1.95, 3.2), (0, 4.3)], -2.0, 2.7, MARBLE.trim); k.prism([(-1.3, 3.32), (1.3, 3.32), (0, 4.02)], -2.06, -1.9, MARBLE.foot); k.group(m)
    for s in (-1, 1): [k.cyl(0.24, 0.2, 2.2, (s * x, -1.7, 0.7), n=8, paint=MARBLE.trim) for x in (0.85, 1.55)]; k.cyl(0.14, 0.18, 0.5, (s * 1.75, -1.9, 3.2), n=5, paint=MARBLE.trim); k.cyl(0.2, 0, 0.5, (s * 1.75, -1.9, 3.7), n=5, paint=MARBLE.trim)
    k.box((1.2, 0.3, 1.75), (0, -1.3, 0.7), paint=MARBLE.foot); k.box((0.85, 0.36, 1.55), (0, -1.32, 0.7), paint=VOID); k.cyl(0.24, 0, 0.7, (0, -1.9, 4.2), n=5, paint=MARBLE.trim); k.graves([(-2.9, -1.4), (-3.1, 0.2), (2.9, -1.2), (3.1, 0.6), (-2.9, 1.7)]); return k
def cartstall():
    """Brill's trader: a cart under an orange awning, red cloth hung in its side, goods laid out before it."""
    OR = P('#a85a20', '#c07030', 0.78, 0.3, var='#8e4818'); k = Dead('lm_pt_cartstall', 784); k.box((3.4, 1.7, 0.18), (0, 0.4, 0.75), paint=BEAM_L); [k.cyl(0.62, 0.62, 0.14, (x, y, 0.62), rot=(90, 0, 0), n=12, paint=BEAM) for x in (-1.2, 1.2) for y in (-0.5, 1.4)]; [k.cyl(0.16, 0.16, 0.22, (x, y, 0.62), rot=(90, 0, 0), n=6, paint=IRON) for x in (-1.2, 1.2) for y in (-0.46, 1.44)]
    [k.box((0.13, 0.13, 1.9), (sx * 1.6, 0.4 + sy * 0.8, 0.9), paint=BEAM_L) for sx in (-1, 1) for sy in (-1, 1)]; N = 8; v = [(x * 2.1, y, 2.75 + 0.35 * (1 - (j / N * 2 - 1) ** 2) + d) for d in (0, 0.09) for x in (-1, 1) for j, y in ((j, -0.95 + 2.7 * j / N) for j in range(N + 1))]; M = N + 1; f = [[j, j + 1, M + j + 1, M + j] for j in range(N)]; k.mesh(v, f + [[q + 2 * M for q in reversed(g)] for g in f] + [[0, M, 3 * M, 2 * M]], OR); [k.tube([(-2.1, y, 2.88 + 0.35 * (1 - (j / 6 * 2 - 1) ** 2)), (2.1, y, 2.88 + 0.35 * (1 - (j / 6 * 2 - 1) ** 2))], 0.05, BEAM_L, n=4) for j, y in ((j, -0.95 + 2.7 * j / 6) for j in range(7))]
    k.prism([(-1.5, 2.6), (1.5, 2.6), (1.4, 1.9), (0.7, 1.6), (0, 1.85), (-0.7, 1.6), (-1.4, 1.9)], -0.44, -0.38, RED_B); k.box((3.0, 0.75, 0.8), (0, -1.5, 0), paint=BEAM_L); k.box((3.2, 0.95, 0.1), (0, -1.5, 0.8), paint=GREYPLANK); k.goods([(2.4, -1.0), (-2.4, -1.2), (2.5, 0.0)]); [k.cyl(0.14, 0.1, 0.42, (x, -1.5, 0.9), n=7, paint=p) for x, p in ((-0.9, P('#5a8a3a', None, 0.85)), (-0.5, PURP), (0.9, RED_B))]; k.ball(0.2, (0.2, -1.5, 1.05), paint=GRAVE, sub=2); k.lamp(-1.9, -0.95, 2.0, LAMPG); return k
def gibbet():
    """The Sepulcher's bat post: a stout carved trunk with a skull-bracketed arm, iron rings and chains hung from it."""
    k = Dead('lm_pt_gibbet', 785); k.lathe([(0.95, 0), (0.6, 0.5), (0.42, 1.1), (0.36, 4.2)], (0, 0, 0), 8, GWOOD); k.box((3.0, 0.4, 0.42), (0.7, 0, 4.0), paint=GWOOD); [k.dskull(x, -0.3, z, 0.25) for x, z in ((0, 3.2), (0, 1.9))]; k.box((0.9, 0.14, 0.14), (0.5, 0, 3.5), rot=(0, -45, 0), paint=GWOOD)
    k.tube([(1.9, 0, 4.0), (1.9, 0, 2.9)], 0.05, IRON, n=4); k.tube([(1.9 + math.cos(a) * 0.62, math.sin(a) * 0.62, 2.9) for a in (i / 10 * math.tau for i in range(11))], 0.08, IRON, n=5, cap=False)
    for a in (0.4, 2.5, 4.6): X, Y = 1.9 + math.cos(a) * 0.62, math.sin(a) * 0.62; k.tube([(1.9, 0, 3.4), (X, Y, 2.9)], 0.035, IRON, n=4); k.tube([(X, Y, 2.9), (X, Y, 2.0)], 0.035, IRON, n=4); k.tube([(X + math.cos(b) * 0.2, Y, 1.8 + math.sin(b) * 0.2) for b in (i / 8 * math.tau for i in range(9))], 0.05, IRON, n=4, cap=False)
    k.lamp(-0.55, 0, 3.0, LAMPG, 1.3); k.beam((-0.7, 0, 3.8), (0, 0, 3.8), 0.08, GWOOD); return k
def ridgetent():
    """The Bulwark's canvas tent: a long patched ridge, laced and roped down to pegs."""
    CAN = P('#8c7c62', '#a49274', 0.8, 0.3, var='#766850'); k = Dead('lm_pt_ridgetent', 786); w, L, h = 1.75, 2.6, 2.5; N = 6; v = []
    for d in (0, -0.09):
        for j in range(N + 1):
            y = -L + 2 * L * j / N; H = h - 0.32 * math.sin(j / N * math.pi)
            for x, z in ((-w * 1.12, 0.05), (-w * 0.95, 0.75), (-0.95, H * 0.66), (0, H), (0.95, H * 0.66), (w * 0.95, 0.75), (w * 1.12, 0.05)): v.append((x * (1 + d * 0.5), y, max(0, z + d)))
    f = [[j * 7 + i, j * 7 + i + 1, j * 7 + 8 + i, j * 7 + 7 + i] for j in range(N) for i in range(6)]; k.mesh(v, f + [[q + 7 * (N + 1) for q in reversed(g)] for g in f], CAN); k.prism([(-w * 1.05, 0.05), (w * 1.05, 0.05), (w * 0.9, 0.75), (0.92, h * 0.64), (0, h * 0.97), (-0.92, h * 0.64), (-w * 0.9, 0.75)], L - 0.15, L - 0.08, CAN); k.prism([(-w * 0.9, 0.0), (w * 0.9, 0.0), (0, h * 0.76)], -L + 0.55, L - 0.3, VOID)
    for s in (-1, 1): k.prism([(s * w * 1.1, 0.04), (s * w * 0.35, 0.04), (0.02 * s, h * 0.94), (s * 0.95, h * 0.64)], -L - 0.03, -L + 0.05, CAN); k.tube([(s * 0.95, -L, h * 0.66), (s * 2.6, -L - 0.7, 0)], 0.03, LASH, n=4); k.tube([(s * 0.95, L, h * 0.66), (s * 2.6, L + 0.4, 0)], 0.03, LASH, n=4)
    [k.tube([(0, y, 0), (0, y, h + 0.35)], 0.09, GWOOD, n=5) for y in (-L + 0.05, L - 0.05)]; k.goods([(2.1, -2.3), (2.3, -1.6)])
    k.tube([(0, -L - 0.3, h + 0.03), (0, 0, h - 0.27), (0, L + 0.3, h + 0.03)], 0.07, GWOOD, n=5)
    for y in (-1.75, -0.6, 0.6, 1.75): H = h - 0.32 * math.sin((y + L) / (2 * L) * math.pi); k.tube([(x, y, z + 0.03) for x, z in ((-w * 1.12, 0.05), (-w * 0.95, 0.75), (-0.95, H * 0.66), (0, H), (0.95, H * 0.66), (w * 0.95, 0.75), (w * 1.12, 0.05))], 0.05, LASH, n=4)
    for s, y0, y1 in ((-1, -0.5, 0.5), (1, 0.7, 1.65)): k.mesh([(s * 1.0, y0, h * 0.63), (s * 1.0, y1, h * 0.61), (s * 0.12, y1, h * 0.93), (s * 0.12, y0, h * 0.95)][::s], [[0, 1, 2, 3]], PURP)
    return k
def spikebar():
    """The Bulwark's barricade: great blue-grey thorns of wood and iron lashed out of banks of earth, crates behind."""
    SP = P('#5a646e', '#76828c', 0.6, 0.3, var='#4a525c'); k = Dead('lm_pt_spikebar', 787); k.tube([(-2, 0, 0.42), (2, 0, 0.42)], 0.2, BEAM, n=6)
    for i in range(8): x = -1.8 + 0.51 * i; L = k.r.uniform(2.1, 3.0) if i % 2 else k.r.uniform(1.4, 1.9); a = k.r.uniform(-0.35, 0.35); k.tube([(x, 0.35, -0.1), (x + a * 0.4, -0.25, L * 0.5), (x + a, -0.95, L)], [0.24, 0.19, 0.01], SP, n=6); k.ring(0.24, 0.35, 0.1, (x + 0.02, 0.1), n=6, paint=LASH)
    [k.tube([(x, -0.3, -0.1), (x + 0.1, 0.35, 0.9), (x, 0.8, 1.5)], [0.2, 0.15, 0.01], SP, n=5) for x in (-1.3, 0.1, 1.4)]; return k
def dbanner(name='lm_pt_dbanner', seed=788): k = Dead(name, seed); k.cyl(0.1, 0.07, 3.5, (0, 0, 0), n=6, paint=GWOOD); k.box((1.35, 0.12, 0.12), (0, -0.1, 3.2), paint=GWOOD); k.prism([(-0.5, 3.25), (0.5, 3.25), (0.48, 1.4), (0.2, 1.1), (0, 1.45), (-0.25, 1.0), (-0.48, 1.35)], -0.2, -0.13, PURP); m = k.mark(); k.ball(0.24, (0, -0.2, 2.55), scale=(0.9, 0.3, 1), paint=BONE, sub=2); k.box((0.24, 0.1, 0.14), (0, -0.21, 2.24), paint=BONE); [k.ball(0.07, (s * 0.09, -0.29, 2.55), paint=VOID, sub=1) for s in (-1, 1)]; k.group(m); [k.finial(s * 0.68, -0.1, 3.25, 0.4) for s in (-1, 1)]; k.finial(0, 0, 3.5, 0.6); return k
def bargate():
    """The Bulwark's gate: scrap timbers and thorns heaped either side of the road, a crooked beam over it, purple banners."""
    k = Dead('lm_pt_bargate', 789); SP = P('#5a646e', '#76828c', 0.6, 0.3, var='#4a525c')
    for s in (-1, 1):
        [k.box((0.34, 0.34, h), (s * x, y, 0), rot=(a, s * b, 0), paint=GWOOD if i % 2 else ROTWOOD) for i, (x, y, h, a, b) in enumerate(((2.7, 0, 4.2, 0, -4), (3.2, 0.2, 3.0, 5, 6), (3.7, 0, 2.4, -4, 10), (3.1, -0.35, 2.0, 8, -8)))]; [k.box((1.7, 0.16, 0.3), (s * 3.25, -0.3, z), rot=(0, s * t, 0), paint=ROTWOOD) for z, t in ((0.6, 8), (1.3, -12), (1.95, 6))]; [k.tube([(s * x, 0.1, 0), (s * (x + 0.1), -0.7, 1.0), (s * (x + 0.25), -1.5, L)], [0.24, 0.18, 0.01], SP, n=6) for x, L in ((2.8, 1.5), (3.4, 2.1), (4.0, 1.6))]; k.torch(s * 2.35, -0.7, 1.7)
        k.prism([(s * 3.2 - 0.42, 2.9), (s * 3.2 + 0.42, 2.9), (s * 3.2 + 0.4, 1.3), (s * 3.2, 1.0), (s * 3.2 - 0.4, 1.3)], -0.6, -0.52, PURP); k.dskull(s * 3.2, -0.6, 2.0, 0.2)
    k.box((6.4, 0.34, 0.4), (0, 0, 3.75), rot=(0, 2.5, 0), paint=GWOOD); k.dskull(0, -0.25, 3.5, 0.4); [k.tube([(x, 0, 4.1), (x + 0.1, -0.1, 4.9)], [0.12, 0.01], SP, n=5) for x in (-2.0, -1.0, 1.0, 2.0)]; return k
def gothinn():
    """The Forsaken's inn at Vengeance Landing: violet-lit walls of slate-blue stone between buttressed black timbers, a deep hipped roof
    hung with lanterns and, astride it, a bell gable with a skull at its peak."""
    k = Dead('lm_pt_gothinn', 790); k.st = GOTHST; W, D, h = 6.0, 4.6, 3.1; k.house(W, D, 0, h, 5, nw=9, nd=7, corners=False); k.box((W - 0.05, D - 0.05, h), (0, 0, 0), paint=GOTHST.joint)
    for x in (-3.0, -1.55, 1.55, 3.0): k.box((0.7, 0.7, 0.5), (x, -D / 2 - 0.2, 0), paint=GOTHST.foot); k.box((0.42, 0.46, h), (x, -D / 2 - 0.2, 0.3), rot=(-3, 0, 0), paint=GWOOD, taper=0.9); k.box((0.4, 0.9, 0.36), (x, -D / 2 - 0.35, h - 0.25), paint=GWOOD); k.lamp(x + (0.35 if x > 0 else -0.35), -D / 2 - 0.75, h - 1.05, LANT, 1.15)
    [k.box((0.5, 0.5, h), (s * W / 2, D / 2, 0.1), paint=GWOOD) for s in (-1, 1)]; k.box((W + 1.0, D + 1.0, 0.25), (0, 0, h), paint=GWOOD); k.hip(W + 0.4, D + 0.4, h + 0.2, 1.9, GOTH_R, rows=5, tip=0.42, over=0.55, curve=0.3); k.box((W * 0.46, D * 0.4, 0.14), (0, 0, h + 2.05), paint=GWOOD); [k.cyl(0.05, 0, 0.55, (-1.5 + 0.27 * i, -1.0, h + 2.15), n=4, paint=IRON) for i in range(12) if abs(-1.5 + 0.27 * i) > 0.7]; [k.finial(s * 1.6, -1.0, h + 2.1, 1.2) for s in (-1, 1)]
    k.box((1.7, 1.5, 1.6), (0, -0.4, h + 1.5), paint=GWOOD); m = k.mark(); k.pitched(0.85, h + 3.0, 1.35, -1.6, 0.8, GOTH_R, rows=4, ends=GOTHST.joint, over=0.45, lift=0.3); k.group(m); k.prism([(-0.42, h + 1.9), (0.42, h + 1.9), (0.42, h + 2.8), (0, h + 3.4), (-0.42, h + 2.8)], -1.42, -1.1, EMBER); k.cyl(0.32, 0.14, 0.5, (0, -1.5, h + 2.15), n=8, paint=GOLD); k.finial(0, -1.5, h + 4.3, 0.7); k.dskull(0, -1.5, h + 4.75, 0.24)
    F = -D / 2 - 0.06; [k.gwin(s * 2.28, F, 0.7, 0.44, 1.7) for s in (-1, 1)]
    for s in (-1, 1): m = k.mark(); k.gwin(0, 0, 0, 0.36, 0.6); k.box((0.9, 0.8, 0.8), (0, 0.45, -0.1), paint=GWOOD); k.pitched(0.42, 0.7, 0.5, -0.2, 0.9, GOTH_R, rows=2, over=0.15); k.group(m, loc=(s * 1.9, -D / 2 - 0.05, h + 0.5))
    m = k.mark(); k.box((1.7, 1.3, 2.3), (0, 0, 0), paint=GWOOD); k.prism([(-0.6, 0), (0.6, 0), (0.6, 1.4), (0, 2.1), (-0.6, 1.4)], -0.74, -0.4, GOTHST.trim); k.prism([(-0.42, 0), (0.42, 0), (0.42, 1.3), (0, 1.85), (-0.42, 1.3)], -0.8, -0.4, VOID); k.hip(1.7, 1.3, 2.3, 1.1, GOTH_R, rows=3, over=0.3, curve=0.25); k.group(m, loc=(0, F - 0.55, 0)); k.dskull(0, F - 0.25, h - 0.35, 0.34); return k
def gothround():
    """New Agamand's round-ended house: a drum of slate stone under a heavy curved roof with a turret cap, a violet window over the door."""
    k = Dead('lm_pt_gothround', 791); k.st = GOTHST; r = 2.5; k.drum(r, r * 0.97, 0, 2.3, 4, n=14); k.cyl(r * 0.95, r * 0.93, 2.3, (0, 0, 0), n=14, paint=GOTHST.joint); [k.box((0.34, 0.34, 2.5), (x, y, 0), rot=(0, 0, 45), paint=GWOOD) for x, y in ring(8, r * 1.06)]; k.hip(r * 2.1, r * 2.1, 2.3, 2.0, GOTH_R, rows=5, tip=0.2, over=0.5, curve=-0.2, n=10); k.cyl(0.62, 0.62, 0.6, (0, 0, 4.1), n=8, paint=RUSTSLAB); k.hip(1.7, 1.7, 4.65, 1.0, GOTH_R, rows=2, over=0.2, curve=0.2, n=8); k.finial(0, 0, 5.6, 0.9)
    m = k.mark(); k.box((1.9, 1.3, 2.4), (0, 0, 0), paint=GWOOD); k.pitched(0.95, 2.4, 1.3, -0.95, 1.4, GOTH_R, rows=4, ends=GOTHST.joint, over=0.35, lift=0.25); k.prism([(-0.56, 0), (0.56, 0), (0.56, 1.4), (0, 2.1), (-0.56, 1.4)], -0.72, -0.3, GOTHST.trim); k.prism([(-0.4, 0), (0.4, 0), (0.4, 1.3), (0, 1.85), (-0.4, 1.3)], -0.78, -0.3, VIOW); k.prism([(-0.4, 0), (0.4, 0), (0.4, 0.95), (-0.4, 0.95)], -0.82, -0.3, VOID); k.gwin(0, -0.68, 2.45, 0.3, 0.55); k.group(m, loc=(0, -r - 0.05, 0)); [k.lamp(s * 1.15, -r - 0.9, 1.5, LANT, 1.2) for s in (-1, 1)]; [k.beam((s * 1.15, -r - 0.9, 2.3), (s * 0.8, -r - 0.6, 2.3), 0.06, GWOOD) for s in (-1, 1)]; return k
def gothpost():
    """Their watchpost: a square plinth of slate and black timber, an open belfry of turned posts on it under a swept pointed cap."""
    k = Dead('lm_pt_gothpost', 792); k.st = GOTHST; k.batter(2.5, 2.1, 0, 3.0, 4, 3, GOTHST); [k.box((0.36, 0.36, 3.3), (sx * 1.12, sy * 1.12, 0), rot=(-sy * 3, sx * 3, 0), paint=GWOOD) for sx in (-1, 1) for sy in (-1, 1)]; k.box((2.9, 2.9, 0.26), (0, 0, 3.0), paint=GWOOD); k.roundme(lambda i: [k.tube([(x, -1.3, 3.2), (x, -1.3, 3.75)], 0.05, IRON, n=4) for x in (-1.2, -0.7, -0.2, 0.3, 0.8)], 4)
    [k.cyl(0.13, 0.13, 1.5, (x, y, 3.2), n=6, paint=GWOOD) for x, y in ring(6, 0.95)]; k.lamp(0, 0, 3.8, VIOW, 1.6); k.cyl(1.2, 1.25, 0.16, (0, 0, 4.7), n=8, paint=GWOOD); k.hip(2.4, 2.4, 4.8, 1.7, GOTH_R, rows=4, over=0.45, curve=0.45, n=8); k.finial(0, 0, 6.4, 1.0); k.prism([(-0.4, 0), (0.4, 0), (0.4, 1.2), (0, 1.7), (-0.4, 1.2)], -1.42, -1.0, VOID); k.gwin(0, -1.22, 2.0, 0.24, 0.6); return k
def gothtower():
    """Vengeance Landing's tower: a slender slate stack caged in black beams, two decks slung on chains and a violet lantern room in its spire."""
    k = Dead('lm_pt_gothtower', 793); k.batter(3.0, 2.0, 0, 5.6, 7, 3, GOTHST)
    for sx in (-1, 1):
        for sy in (-1, 1): k.box((0.4, 0.4, 5.8), (sx * 1.9, sy * 1.9, 0), rot=(sy * 6, -sx * 6, 0), paint=GWOOD); k.lamp(sx * 1.95, sy * 1.95, 3.7, LANT, 1.2)
    for z, w in ((2.6, 3.9), (4.7, 3.5)): k.roundme(lambda i: (k.box((w, 0.75, 0.2), (0, -w / 2 + 0.2, z), paint=GWOOD), [k.cyl(0.05, 0, 0.5, (x * w, -w / 2 - 0.1, z + 0.2), n=4, paint=IRON) for x in (-0.45, -0.22, 0, 0.22, 0.45)]), 4)
    k.roundme(lambda i: k.beam((-1.5, -1.75, 0.6), (1.5, -1.75, 2.5), 0.1, GWOOD), 4); k.box((2.3, 2.3, 0.3), (0, 0, 5.6), paint=GWOOD); k.box((1.7, 1.7, 1.3), (0, 0, 5.8), paint=GWOOD); k.roundme(lambda i: (k.gwin(0, -0.87, 6.0, 0.8, 0.95), k.prism([(-1.05, 6.9), (1.05, 6.9), (0, 7.9)], -1.05, -0.7, GWOOD)), 4); k.hip(1.8, 1.8, 7.1, 2.0, GOTH_R, rows=4, over=0.1, curve=0.3); k.finial(0, 0, 9.0, 1.1); k.prism([(-0.5, 0), (0.5, 0), (0.5, 1.4), (0, 2.0), (-0.5, 1.4)], -1.75, -1.0, VOID); return k
def gothwall():
    """Four metres of New Agamand's wall: low slate courses, black capping, iron spikes and a squat pier."""
    k = Dead('lm_pt_gothwall', 794); k.st = GOTHST; k.wall((-2, 0), (2, 0), 0, 1.15, 3, 6, 0.55, True, GOTHST.tones); k.box((4, 0.8, 0.2), (0, 0, 1.15), paint=GWOOD); [k.box((0.75, 0.95, 1.7), (x, 0, 0), paint=GOTHST.tones[1], taper=0.92) for x in (-2, 2)]; [k.box((0.95, 1.1, 0.2), (x, 0, 1.7), paint=GWOOD) for x in (-2, 2)]; [k.cyl(0.05, 0, 0.75, (-1.4 + 0.35 * i, 0, 1.33), n=4, paint=IRON) for i in range(9)]; return k
def gothgate():
    k = Dead('lm_pt_gothgate', 795); [(k.box((1.2, 1.3, 2.8), (s * 3.1, 0, 0), paint=GOTHST.tones[0], taper=0.9), k.box((1.45, 1.55, 0.25), (s * 3.1, 0, 2.8), paint=GWOOD), k.finial(s * 3.1, 0, 3.0, 1.0), k.lamp(s * 3.1, -0.85, 1.9, LANT, 1.4)) for s in (-1, 1)]; [k.tube([(s * 2.6, 0, 2.7), (s * 1.9, 0, 3.9), (0, 0, 4.7)], [0.14, 0.12, 0.12], IRON, n=5) for s in (-1, 1)]; [k.tube([(s * 2.6, 0, 2.3), (s * 1.5, 0, 3.3), (0, 0, 4.0)], 0.08, IRON, n=5) for s in (-1, 1)]; [k.tube([(x, 0, z0), (x, 0, z1)], 0.05, IRON, n=4) for x, z0, z1 in ((-1.3, 3.45, 4.2), (1.3, 3.45, 4.2), (-0.65, 3.75, 4.5), (0.65, 3.75, 4.5))]; k.finial(0, 0, 4.7, 1.0); k.dskull(0, -0.1, 3.9, 0.3); return k
def vatwagon():
    """A plague wagon: a great banded vat slopping green, on a cart of black iron wheels."""
    k = Dead('lm_pt_vatwagon', 796); k.box((2.4, 1.5, 0.2), (0, 0, 0.6), paint=GWOOD); [k.cyl(0.55, 0.55, 0.16, (x, y, 0.55), rot=(90, 0, 0), n=10, paint=IRON) for x in (-0.8, 0.8) for y in (-0.75, 0.92)]; k.cyl(0.62, 0.8, 1.2, (0, 0, 0.8), n=10, paint=RUSTSLAB); [k.cyl(r, r, 0.12, (0, 0, z), n=10, paint=IRON) for r, z in ((0.69, 1.0), (0.79, 1.65))]; k.cyl(0.7, 0.7, 0.08, (0, 0, 1.95), n=10, paint=VAT); [k.ball(q, (x, y, z), paint=VAT, sub=1) for x, y, z, q in ((0.3, -0.75, 1.75, 0.16), (0.36, -0.82, 1.35, 0.11), (1.6, -0.6, 0.02, 0.3), (0.2, 0.1, 2.0, 0.22))]; k.disc(0.85, (0.9, -1.2, 0.05), n=9, paint=VAT); k.box((1.6, 0.14, 0.14), (-1.9, 0, 0.65), rot=(0, 6, 0), paint=GWOOD); k.barrel(1.9, 0.5, 0.34); return k
def gothstall():
    k = stall('lm_pt_gothstall', 797, PURP, GWOOD, IRON); return k

ALL = { 'tepee': tepee, 'roundtent': roundtent, 'tlodge': tlodge, 'belltent': belltent, 'totem': poletall, 'eagle': wingtotem, 'hidefence': hidefence, 'tgate': tgate, 'tstall': tstall, 'drums': drums,
    'trolhall': trolhall, 'trolwatch': trolwatch, 'trolhut': trolhut, 'patchtent': patchtent, 'tuskfence': tuskfence, 'trolgate': trolgate, 'maskpost': maskpost, 'cauldron': cauldron, 'trolstall': trolstall,
    'brillhall': brillhall, 'brillhouse': brillhouse, 'brillchapel': brillchapel, 'crypt': crypt, 'cartstall': cartstall, 'gibbet': gibbet, 'ridgetent': ridgetent, 'spikebar': spikebar, 'dbanner': dbanner, 'bargate': bargate,
    'gothinn': gothinn, 'gothround': gothround, 'gothpost': gothpost, 'gothtower': gothtower, 'gothwall': gothwall, 'gothgate': gothgate, 'vatwagon': vatwagon, 'gothstall': gothstall }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
