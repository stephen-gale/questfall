"""WoW's docks and the ships that lie by them (Steve, 2026-12-28; docs/docks.md): piers you walk out on, each to the shape in src/engine/maps/bridges.json, and ships with no way aboard.
A pier runs along y with its shore end at +y (the game's `t` runs the other way); a ship lies along y, bows out to sea (-y), its waterline at z 0.
    python scripts/blender/lm_docks.py <out> [kind ...] && node scripts/landmarks.mjs <out>"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lm_bridges import *

PLANK = P('#4c3426', '#62452f', 0.85, 0.35, var='#3e2a1e'); PLANK_D = P('#36251b', '#483224', 0.8, 0.3); PALE = P('#75654a', '#8c7a5a', 0.9, 0.2); BOLL = P('#5a3c28', '#6c4a32', 0.8, 0.35, var='#48301f'); ROPE = P('#8c7850', '#a08c62', 0.8, 0.25)
GOBW = P('#7a5c34', '#8e6e40', 0.85, 0.35, var='#664c28'); GOBP = P('#74421f', '#8a5229', 0.8, 0.35, var='#703c1a'); BANDG = P('#3a3430', '#4c4640', 0.8, 0.2)
ELFG = P('#5c5458', '#70666a', 0.85, 0.35, var='#4c4549'); ELFG_D = P('#40383e', '#52484e', 0.8, 0.3); ELFR = P('#4a4450', '#605868', 0.8, 0.3, var='#3c3742')
CANE = P('#8a7444', '#a28a54', 0.85, 0.3, var='#74603a'); CANE_D = P('#5e4a2c', '#725c38', 0.8, 0.3); BONE = P('#b0a48a', '#c8bca0', 0.85, 0.25, var='#968a70'); HIDEO = P('#7e4824', '#965a30', 0.85, 0.35, var='#6a3a1c'); HIDEP = P('#94703f', '#a88250', 0.85, 0.3)
WHITE_S = Stone('#8e9090', '#80827f', '#9c9e9c', '#a6a8a4', '#70726f', '#525452')
CRATE = P('#6a5034', '#7e6242', 0.85, 0.35, var='#583f28'); LAMPY = lit('#f0b860', '#c08028', 0.5); LAMPB = lit('#78c8f8', '#3890d0', 0.45)

class Pier(Bridge):
    def z(self, t): u = min(1, max(0, 0.5 - t / self.long)); e = min(1, u / self.K['ramp']); return self.K['rise'] * e * (2 - e)
    def bollard(self, x, t, r=0.27, h=0.75, paint=BOLL, top=PALE):
        """A mooring post, its foot in the water, its sawn top pale."""
        z = self.z(t); self.cyl(r * 1.06, r, z + h + 0.9, (x, t, -0.9), n=9, paint=paint); self.cyl(r * 1.16, r * 1.16, 0.16, (x, t, z + h - 0.24), n=9, paint=ROPE); self.cyl(r * 1.08, r * 0.92, 0.12, (x, t, z + h), n=9, paint=top)
    def frame(self, paint, step=4.0, r=0.17):
        """What holds it up: a beam across at each pair of piles, one under either side, a low kerb along its edges and its end."""
        A, B = -self.half, self.half
        for s in (-1, 1): self.bar(A, B, s * self.w - 0.14, s * self.w + 0.14, -0.42, -0.08, paint); self.bar(A, B - 1.0, s * (self.w + 0.02) - 0.11, s * (self.w + 0.02) + 0.11, 0.0, 0.16, paint)
        self.box((2 * self.w + 0.2, 0.24, 0.2), (0, A + 0.12, self.z(A)), paint=paint)
        for t in self.ts(A + 1.0, B - 4.0, step):
            self.box((2 * self.w + 0.5, 0.26, 0.24), (0, t, self.z(t) - 0.62), paint=paint)
            for s in (-1, 1): self.cyl(r, r, self.z(t) + 0.5, (s * self.w * 0.7, t, -0.9), n=6, paint=paint)
    def rail_rocks(self, paint=BANK):
        for s in (-1, 1):
            for i in range(5): t = self.half - 1.5 - 1.42 * i; self.rock(0.55 * self.r.uniform(0.95, 1.25), (s * (self.w + 1.0 + self.r.uniform(0, 0.18)), t, 0.0), scale=(0.95, 1.2, 0.9), paint=paint, rough=0.24, sub=1)
    def crate(self, x, t, s=0.8, turn=8):
        z = self.z(t); self.box((s, s, s), (x, t, z), rot=(0, 0, turn), paint=CRATE); m = self.mark()
        for a in (-1, 1):
            for b in (-1, 1): self.box((0.1, 0.1, s + 0.03), (a * s / 2, b * s / 2, 0), paint=PLANK_D)
            self.box((s + 0.12, 0.1, 0.1), (0, a * s / 2, s - 0.06), paint=PLANK_D); self.box((0.1, s + 0.12, 0.1), (a * s / 2, 0, s - 0.06), paint=PLANK_D)
        self.group(m, (x, t, z), (0, 0, turn))
    def cask(self, x, t, r=0.36, h=0.85): z = self.z(t); self.lathe([(r * 0.82, 0), (r, h * 0.5), (r * 0.82, h), (0.01, h)], (x, t, z), 9, CRATE); [self.cyl(r * q, r * q, 0.07, (x, t, z + h * u), n=9, paint=BANDG) for u, q in ((0.2, 0.96), (0.74, 0.96))]
    def coil(self, x, t): [self.tube([(x + math.cos(a * math.tau / 10) * r, t + math.sin(a * math.tau / 10) * r, self.z(t) + zz) for a in range(11)], 0.06, ROPE, n=4) for r, zz in ((0.38, 0.06), (0.34, 0.17), (0.26, 0.24))]
    def rowboat(self, x, y, turn=0, paint=BOLL, inner=PLANK):
        m = self.mark(); hull(self, 3.6, 0.72, 0.5, 0.34, paint, inner, keel=-0.3, bow=0.42, rail=None)
        for t in (-0.7, 0.5): self.box((1.2, 0.3, 0.07), (0, t, 0.34), paint=inner)
        self.tube([(-0.9, 0.9, 0.62), (0.7, -0.7, 0.5)], 0.045, CANE, n=4); self.group(m, (x, y, 0), (0, 0, turn))

def hull(k, long, half, high, sheer, paint, inner, keel=-0.6, bow=0.5, stern=0.72, band=None, rail=None, n=12, blunt=0.8, deck=None):
    """A boat's hull along y, bows at -y: rounded sides from the keel to the rail, higher at either end by `sheer`, planked inside, `band` a stripe of paint under the rail."""
    def b(u):  # (how broad it is, 0 the bows to 1 the stern)
        return half * (min(1, (u / bow) ** 0.62) if u < bow else 1 - (1 - blunt) * ((u - bow) / (1 - bow)) ** 2)
    def top(u): q = 2 * u - 1; return high + sheer * abs(q) ** 2.2 * (1.0 if u < 0.5 else stern / 0.72)
    ROWS = [(0.0, 0.0), (0.42, 0.12), (0.78, 0.38), (0.95, 0.68), (1.0, 0.86), (1.0, 1.0)]
    Y = lambda u, f: (u - 0.5) * long + (1 - f) * long * 0.05 * (1 - u) * 2
    def ring(u, inset=0.0, f0=0): return [((b(u) * w - (inset if w else 0)) , Y(u, f), keel + (top(u) - keel) * f) for w, f in ROWS[f0:]]
    U = [0.012 + 0.988 * i / n for i in range(n + 1)]
    for s in (-1, 1):
        for lo, hi, p in ((0, 3, paint), (3, 4, band or paint), (4, 5, paint)):
            V = []; F = []
            for u in U: V += [(s * x, y, z) for x, y, z in ring(u)[lo:hi + 1]]
            m = hi - lo + 1
            for i in range(n):
                for j in range(m - 1): q = [i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1]; F.append(q if s > 0 else q[::-1])
            k.mesh(V, F, p)
        k.tube([(s * (b(u) + 0.02), Y(u, 1), top(u)) for u in U], (rail and 0.13) or 0.06, rail or inner, n=5)  # (the rail)
        V = []; F = []; d = deck if deck is not None else keel + (high - keel) * 0.45
        for u in U: x = max(0.01, b(u) - 0.1); V += [(s * x, Y(u, 0.9), top(u)), (s * x * 0.97, Y(u, 0.8), min(d, top(u)))]
        for i in range(n): q = [2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2]; F.append(q if s > 0 else q[::-1])
        k.mesh(V, F, inner)
    V = []; F = []
    for u in U: x = max(0.01, b(u) - 0.1) * 0.97; V += [(-x, Y(u, 0.8), d), (x, Y(u, 0.8), d)]
    for i in range(n): F.append([2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2])
    k.mesh(V, F, inner)
    k.tube([(0, Y(0.012, f), keel + (top(0) - keel) * f) for f in (0.02, 0.4, 0.75, 1.02)], b(0.012) + 0.03, rail or paint, n=6)  # (the stem)
    R = ring(1.0); k.mesh([(-x, y, z) for x, y, z in R] + [(x, y, z) for x, y, z in R], [[i, i + 6, i + 7, i + 1] for i in range(5)], paint); k.mesh([(-x, y - 0.12, z) for x, y, z in R] + [(x, y - 0.12, z) for x, y, z in R], [[i + 1, i + 7, i + 6, i] for i in range(5)], inner)  # (the stern)
    return b, top, Y

def dock(k):
    """The human and dwarven dock: dark red-brown boards, stout mooring posts with pale sawn tops in pairs along it, a rowing boat tied up."""
    k.boards(-k.half, k.half, k.w + 0.06, [PLANK, PLANK, PLANK_D], 0.5, 0.035, 0.07); k.frame(PLANK_D); X = k.w + 0.2
    for i, t in enumerate(k.ts(-k.half + 0.4, k.half - 1.0, 5.2)):
        for s in (-1, 1): k.bollard(s * X, t); (k.bollard(s * X, t + 0.62, 0.23, 0.5) if (i + (s > 0)) % 2 == 0 else None)
    k.crate(k.w - 0.7, -k.half + 1.0); k.crate(k.w - 1.6, -k.half + 0.9, 0.55, 24); k.cask(-k.w + 0.6, -k.half + 4.2); k.coil(-k.w + 0.7, -k.half + 1.4)
    k.rowboat(-k.w - 1.5, -k.half + 6.0, 7); k.tube([(-k.w - 0.2, -k.half + 5.0, k.z(0) + 0.4), (-k.w - 0.9, -k.half + 4.7, 0.6), (-k.w - 1.4, -k.half + 4.4, 0.62)], 0.035, ROPE, n=4); k.rail_rocks()

def wharf(k):
    """A harbour's: broader and longer, boards on heavy piles, lamps, cargo."""
    k.boards(-k.half, k.half, k.w + 0.06, [PLANK, BOLL, PLANK_D], 0.52, 0.035, 0.06); k.frame(PLANK_D, 4.4, 0.24); X = k.w + 0.24
    for i, t in enumerate(k.ts(-k.half + 0.45, k.half - 1.2, 4.8)):
        for s in (-1, 1): k.bollard(s * X, t, 0.32, 0.85); (k.bollard(s * X, t + 0.74, 0.26, 0.55) if (i + (s > 0)) % 3 == 0 else None)
    for s, t in ((1, 1.4), (-1, -k.half + 3.0), (1, k.half - 5)): lamp(k, s * (k.w - 0.1), t, -s)
    for x, t, q, a in ((k.w - 0.75, -k.half + 1.2, 0.95, 6), (k.w - 1.8, -k.half + 1.1, 0.7, 20), (k.w - 0.7, -k.half + 2.3, 0.7, -10), (-k.w + 0.7, -3.6, 0.85, 12)): k.crate(x, t, q, a)
    k.cask(-k.w + 0.6, -2.4); k.cask(-k.w + 1.3, -3.0); k.cask(k.w - 0.6, 5.2); k.coil(-k.w + 0.8, -k.half + 1.3); k.rail_rocks()
def lamp(k, x, t, s, paint=PLANK_D, light=LAMPY, h=2.7):
    z = k.z(t); k.cyl(0.13, 0.1, h, (x, t, z), n=6, paint=paint); k.box((0.75, 0.1, 0.1), (x + s * 0.3, t, z + h - 0.15), paint=paint); k.cyl(0.13, 0.17, 0.3, (x + s * 0.58, t, z + h - 0.6), n=6, paint=light); k.cyl(0.24, 0.03, 0.18, (x + s * 0.58, t, z + h - 0.31), n=6, paint=BANDG)

def goblin(k):
    """The goblins' (Ratchet, Booty Bay): yellow boards laid over a deep beam, great round orange posts at its corners banded with rope."""
    k.boards(-k.half, k.half, k.w + 0.04, [GOBW, GOBW, GOBP], 0.42, 0.03, 0.1); k.frame(GOBP, 4.6, 0.26); X = k.w + 0.3
    for s in (-1, 1): k.bar(-k.half, k.half - 5, s * (k.w + 0.08) - 0.1, s * (k.w + 0.08) + 0.1, -0.85, -0.12, GOBW)
    k.box((2 * k.w, 0.2, 0.75), (0, -k.half - 0.02, k.z(-k.half) - 0.85), paint=GOBW)
    for i, t in enumerate(k.ts(-k.half + 0.3, k.half - 1.2, 6.9)):
        for s in (-1, 1):
            r, h = (0.46, 1.5) if i == 0 else (0.36, 1.05); z = k.z(t); k.cyl(r, r * 0.92, z + h + 0.9, (s * X, t, -0.9), n=10, paint=GOBP); k.cyl(r * 0.92, r * 0.5, 0.16, (s * X, t, z + h), n=10, paint=GOBW)
            for q in (0.42, 0.62): k.cyl(r * 1.06, r * 1.06, 0.13, (s * X, t, z + h * q + 0.2), n=10, paint=CANE_D)
    k.crate(k.w - 0.7, -k.half + 1.2, 0.8, 14); k.crate(k.w - 0.7, -k.half + 2.4, 0.95, -4); k.cask(-k.w + 0.7, -k.half + 1.3); k.cask(-k.w + 0.6, 2.5); k.coil(0.8, -k.half + 1.4); lamp(k, -(k.w - 0.1), -6, 1, GOBP); lamp(k, k.w - 0.1, 6, -1, GOBP); k.rail_rocks()

def elfdock(k):
    """The night elves' (Auberdine, Valaar's Berth): weathered grey boards, low carved posts; over it, near its end, a gate of its own (`_top`)."""
    k.boards(-k.half, k.half, k.w + 0.06, [ELFG, ELFG, ELFG_D], 0.55, 0.03, 0.03); k.frame(ELFG_D, 4.6, 0.22); X = k.w + 0.2
    for i, t in enumerate(k.ts(-k.half + 0.5, k.half - 1.2, 4.2)):
        for s in (-1, 1): z = k.z(t); k.fin([(s * X, t, z - 1.6), (s * X, t, z + 0.35), (s * (X + 0.16), t, z + 0.85), (s * (X + 0.5), t, z + 1.1)], [0.22, 0.2, 0.15, 0.03], [0.22, 0.2, 0.15, 0.03], ELFR)
    for s, t in ((1, 5), (-1, -1)): z = k.z(t); x = s * (k.w - 0.1); k.tube([(x, t, z), (x, t, z + 2.1), (x - s * 0.3, t, z + 2.6), (x - s * 0.7, t, z + 2.5)], [0.12, 0.1, 0.08, 0.04], ELFR, n=6); k.ball(0.2, (x - s * 0.7, t, z + 2.2), scale=(0.8, 0.8, 1.2), paint=LAMPB, sub=1); k.cyl(0.2, 0.03, 0.2, (x - s * 0.7, t, z + 2.38), n=6, paint=ELFG_D)
    k.crate(k.w - 0.7, -k.half + 1.0, 0.75, 10); k.coil(-k.w + 0.7, -k.half + 1.2); k.rail_rocks(BANKD)
def elfdock_top(k):
    t0 = -k.half + 6.5; z = k.z(t0)
    for s in (-1, 1):
        for e in (-1, 1): k.tube([(s * (k.w + 0.5), t0 + e * 1.9, -0.8), (s * (k.w + 0.35), t0 + e * 1.8, z + 1.2), (s * (k.w - 0.05), t0 + e * 1.5, z + 3.2)], [0.42, 0.32, 0.28], ELFR, n=8)
        k.box((0.36, 4.6, 0.36), (s * (k.w - 0.1), t0, z + 3.1), paint=ELFR)
        for e in (-1, 1): k.tube([(s * (k.w - 0.1), t0 + e * 2.2, z + 3.3), (s * (k.w + 0.25), t0 + e * 2.7, z + 3.5), (s * (k.w + 0.3), t0 + e * 2.9, z + 3.95)], [0.26, 0.24, 0.3], ELFR, n=6)
    for e in (-1, 1): k.box((2 * k.w + 0.6, 0.32, 0.32), (0, t0 + e * 1.6, z + 3.3), paint=ELFR)
    n = 6  # (its roof: two slopes that sweep in, boards across them, a great ridge with turned-up ends)
    for s in (-1, 1):
        for i in range(n): a, b = i / n, (i + 1) / n; o = lambda q: (s * (k.w + 0.9) * (1 - q) ** 1.25, z + 3.35 + 2.3 * q ** 1.2); (x0, z0), (x1, z1) = o(a), o(b); k.prism([(x0, z0 + 0.06), (x1, z1 + 0.06), (x1, z1 + 0.24), (x0, z0 + 0.24)][::s], t0 - 2.5 + 0.06 * i, t0 + 2.5 - 0.06 * i, ELFG if i % 2 else ELFG_D)
    k.tube([(0, t0 - 3.3, z + 6.5), (0, t0 - 2.7, z + 5.95), (0, t0 - 1, z + 5.75), (0, t0 + 1, z + 5.75), (0, t0 + 2.7, z + 5.95), (0, t0 + 3.3, z + 6.5)], [0.34, 0.26, 0.24, 0.24, 0.26, 0.34], ELFR, n=7)

def bamboo(k):
    """The trolls': canes lashed side by side, short posts tipped with tusks, a dugout drawn up to it."""
    k.boards(-k.half, k.half, k.w + 0.06, [CANE, CANE, CANE_D], 0.3, 0.02, 0.16); X = k.w + 0.12
    for s in (-1, 1): k.rail(-k.half, k.half, s * k.w, 0.06, 0.12, CANE_D, 1.6, 6); k.rail(-k.half, k.half, s * k.w * 0.6, -0.26, 0.14, CANE_D, 1.6, 6)
    k.tube([(-k.w, -k.half + 0.1, k.z(-k.half) + 0.1), (k.w, -k.half + 0.1, k.z(-k.half) + 0.1)], 0.12, CANE_D, n=6)
    for i, t in enumerate(k.ts(-k.half + 0.4, k.half - 1.0, 4.4)):
        for s in (-1, 1): z = k.z(t); k.cyl(0.2, 0.17, z + 1.75, (s * X, t, -0.9), n=7, paint=CANE); [k.cyl(0.235, 0.235, 0.1, (s * X, t, z + q), n=7, paint=ROPE) for q in (0.2, 0.42)]; k.tube([(s * X, t, z + 0.75), (s * (X + 0.22), t, z + 1.1), (s * (X + 0.12), t, z + 1.55)], [0.13, 0.1, 0.02], BONE, n=5)
    k.cask(k.w - 0.55, -k.half + 1.0, 0.32, 0.7); k.crate(-k.w + 0.6, -k.half + 1.1, 0.65, 16); k.coil(0.5, -k.half + 1.4)
    m = k.mark(); hull(k, 5.0, 0.55, 0.42, 0.5, CANE_D, PLANK_D, keel=-0.25, bow=0.45, blunt=0.35); [k.box((0.9, 0.22, 0.07), (0, t, 0.3), paint=CANE) for t in (-0.9, 0.8)]; k.group(m, (k.w + 1.35, -k.half + 5.5, 0), (0, 0, -5)); k.rail_rocks()

def tuskarr(k):
    """The tuskarr's (Kamagua, Moa'ki): painted hides stretched over a frame of whalebone, ribs curving up either side of it."""
    for i, (a, b) in enumerate(zip(k.ts(-k.half, k.half, 3.5), k.ts(-k.half, k.half, 3.5)[1:])):
        k.bar(a + 0.08, b - 0.08, -k.w, k.w, -0.12, 0.0, HIDEO, 0.9)
        for x in (-0.55, 0.55): k.bar(a + 0.7, b - 0.7, x * k.w - 0.3, x * k.w + 0.3, -0.02, 0.012, HIDEP, 0.9)
        k.tube([(-k.w - 0.1, a, k.z(a) - 0.06), (k.w + 0.1, a, k.z(a) - 0.06)], 0.13, BONE, n=6)
    for s in (-1, 1):
        k.rail(-k.half, k.half, s * (k.w + 0.04), 0.0, 0.15, BONE, 1.4, 6); T = k.ts(-k.half + 0.5, k.half - 1.4, 5.0)
        for t in T: z = k.z(t); X = s * (k.w + 0.12); k.tube([(X * 0.7, t, -0.8), (X + s * 0.35, t, z * 0.4), (X + s * 0.5, t, z + 0.6), (X + s * 0.3, t, z + 1.45), (X - s * 0.25, t, z + 2.1)], [0.14, 0.19, 0.18, 0.13, 0.03], BONE, n=6); k.cyl(0.24, 0.24, 0.16, (X + s * 0.45, t, z + 0.3), n=6, paint=ROPE)
        k.rail(T[0], T[-1], s * (k.w + 0.55), 0.62, 0.05, ROPE, 1.2, 4)
    for s in (-1, 1): t = -k.half + 0.5; k.ball(0.17, (s * (k.w - 0.15), t, k.z(t) + 1.75), scale=(1, 1, 1.3), paint=LAMPY, sub=1)
    k.crate(k.w - 0.7, -k.half + 1.4, 0.65, 14); k.coil(-k.w + 0.8, -k.half + 1.5); k.rail_rocks()

def loch(k):
    """Loch Modan's: old boards between squat round posts of pale stone, two at its end."""
    k.boards(-k.half, k.half, k.w + 0.06, [BOGPLANK, PLANK, PLANK], 0.5, 0.04, 0.09); k.frame(PLANK_D)
    for i, t in enumerate(k.ts(-k.half + 0.6, k.half - 1.4, 9.6)):
        for s in (-1, 1): z = k.z(t); X = s * (k.w + 0.42); h = 1.35 if i == 0 else 0.95; k.drum(0.46, 0.42, -0.9, z + h - 0.3, 5, n=9, at=(X, t), proud=0.05); k.cyl(0.56, 0.56, 0.2, (X, t, z + h - 0.32), n=9, paint=k.st.trim); k.cyl(0.44, 0.3, 0.26, (X, t, z + h - 0.12), n=9, paint=k.st.tones[0])
    k.crate(k.w - 0.7, -k.half + 1.1, 0.7, 12); k.cask(-k.w + 0.6, -k.half + 1.3); k.rowboat(k.w + 1.5, -k.half + 5.6, -6); k.rail_rocks()

# ---- ships ----
def sail(k, c, wide, tall, belly, paint, taper=0.82, turn=0, yard=None, n=6):
    """A square sail filled from astern, hung from a yard, its foot a little ragged; both its faces drawn."""
    m = k.mark(); V = []; F = []; R = 5
    for j in range(R + 1):
        v = j / R; w = wide / 2 * (taper + (1 - taper) * (1 - v)); [V.append((w * (2 * i / n - 1), -belly * math.sin(math.pi * (0.12 + 0.8 * (1 - v))) * (1 - (2 * i / n - 1) ** 2 * 0.55), tall * v + (0.12 * math.sin(i * 2.4) if j == 0 else 0))) for i in range(n + 1)]
    for j in range(R):
        for i in range(n): a = j * (n + 1) + i; F += [[a, a + 1, a + n + 2, a + n + 1]]
    k.mesh(V, F, paint[0]); k.mesh([(x, y + 0.05, z) for x, y, z in V], [f[::-1] for f in F], paint[1])
    if yard: k.tube([(-wide * taper / 2 - 0.4, 0.05, tall + 0.08), (wide * taper / 2 + 0.4, 0.05, tall + 0.08)], 0.11, yard, n=5)
    k.group(m, c, (0, 0, turn))
def jib(k, a, b, c, paint, belly=0.5):
    """A three-cornered sail between a (its head), b (its tack) and c (its clew)."""
    A, B, D = map(Vector, (a, b, c)); N = 5; V = []; F = []
    for i in range(N + 1):
        for j in range(N + 1 - i): u, v = i / N, j / N; p = A * (1 - u - v) + B * u + D * v; q = 27 * u * v * (1 - u - v); V.append((p.x + belly * (q + 0.6 * v * (1 - v)), p.y, p.z))
    ix = lambda i, j: sum(N + 1 - q for q in range(i)) + j
    for i in range(N):
        for j in range(N - i):
            F.append([ix(i, j), ix(i + 1, j), ix(i, j + 1)])
            if j < N - i - 1: F.append([ix(i + 1, j), ix(i + 1, j + 1), ix(i, j + 1)])
    k.mesh(V, F, paint[0]); k.mesh([(x - 0.05, y, z) for x, y, z in V], [f[::-1] for f in F], paint[1])
def mast(k, y, h, z, r=0.24, paint=BOLL, top=True):
    k.cyl(r, r * 0.6, h, (0, y, z), n=8, paint=paint)
    if top: k.cyl(0.42, 0.62, 0.45, (0, y, z + h * 0.62), n=8, paint=PLANK)
def shrouds(k, y, h, half, z, paint=PLANK_D):
    for s in (-1, 1): [k.tube([(0, y, z + h), (s * half, y + d, z + 0.5)], 0.03, paint, n=3) for d in (-0.9, 0.2, 1.3)]

def galleon(k, wood, trim, band, sails, gold, cabin, flag=None):
    """The Alliance's transports and the pirates': a stout golden hull with a painted band under its rail, a raised stern with lit windows, a long bowsprit, square sails on two masts and a jib."""
    b, top, Y = hull(k, 20.0, 3.1, 2.5, 1.5, wood, PLANK, keel=-1.4, bow=0.42, stern=0.95, band=band, rail=trim, n=16, deck=1.75)
    k.box((4.9, 4.4, 1.7), (0, 7.4, 1.75), paint=cabin); k.box((5.3, 4.9, 0.2), (0, 7.4, 3.4), paint=PLANK); k.box((5.1, 0.3, 1.0), (0, 9.75, 3.4), paint=band); k.box((5.4, 0.36, 0.18), (0, 9.75, 4.4), paint=trim)
    for s in (-1, 1): k.box((0.22, 4.6, 0.75), (s * 2.6, 7.4, 3.5), paint=wood); k.box((0.3, 4.8, 0.16), (s * 2.6, 7.4, 4.22), paint=trim); k.box((0.2, 1.2, 0.5), (s * 2.95, 6.6, 1.35), paint=trim); k.cyl(0.2, 0.26, 0.5, (s * 2.5, 9.9, 4.7), n=6, paint=LAMPY); k.cyl(0.34, 0.03, 0.26, (s * 2.5, 9.9, 5.2), n=6, paint=gold)
    for x in (-1.6, 0, 1.6): k.box((0.95, 0.12, 0.9), (x, 9.98, 1.75), paint=gold); k.box((0.7, 0.14, 0.66), (x, 10.0, 1.87), paint=LAMPY)
    for x in (-1.5, 1.5): k.box((0.7, 0.1, 0.6), (x, 5.16, 2.3), paint=LAMPY)
    k.box((0.95, 0.1, 1.4), (0, 5.17, 1.75), paint=PLANK_D)
    for i in range(6): k.box((1.1, 0.34, 0.26 * (6 - i)), (1.7, 5.0 - i * 0.3, 1.75), paint=PLANK)
    k.tube([(0, -7.6, 3.3), (0, -10.4, 4.3), (0, -13.4, 5.1)], [0.26, 0.2, 0.1], trim, n=7); k.tube([(0, -8.9, 0.9), (0, -9.8, 2.3), (0, -10.5, 3.3), (0, -10.5, 4.3)], [0.22, 0.34, 0.3, 0.12], gold, n=7)
    for s in (-1, 1):
        for y in (-3.4, -0.8, 1.8): k.box((0.18, 0.7, 0.6), (s * 3.02, y, 0.95), paint=trim); k.box((0.2, 0.46, 0.38), (s * 3.05, y, 1.06), paint=PLANK_D)
        k.tube([(s * 2.35, -7.2, 1.9), (s * 2.5, -7.2, 0.5)], 0.07, BANDG, n=4); k.tube([(s * 2.5, -7.8, 0.9), (s * 2.55, -7.2, 0.35), (s * 2.5, -6.6, 0.9)], 0.1, BANDG, n=5)
    mast(k, -2.6, 11.0, 1.7, 0.3); mast(k, 3.8, 8.6, 1.7, 0.26)
    sail(k, (0, -2.95, 4.4), 7.4, 4.0, 1.3, sails, 0.84, yard=BOLL); sail(k, (0, -2.9, 8.8), 5.4, 2.5, 0.9, sails, 0.74, yard=BOLL); sail(k, (0, 3.45, 5.0), 5.6, 3.6, 1.1, sails, 0.8, yard=BOLL)
    jib(k, (0, -3.0, 10.4), (0, -12.6, 5.0), (0, -5.0, 4.2), sails, 0.9); shrouds(k, -2.6, 8.6, 2.95, 1.9); shrouds(k, 3.8, 6.8, 2.95, 1.9)
    k.tube([(0, -2.6, 12.7), (0, -12.9, 5.1)], 0.03, PLANK_D, n=3); k.tube([(0, 3.8, 10.2), (0, -2.6, 11.4)], 0.03, PLANK_D, n=3)
    k.box((1.9, 2.2, 0.35), (0, 0.6, 1.75), paint=PLANK_D); k.box((1.5, 1.8, 0.1), (0, 0.6, 2.08), paint=CRATE)
    for x, y in ((1.8, -0.4), (-1.7, 1.6), (-1.9, -4.6)): k.box((0.7, 0.7, 0.7), (x, y, 1.75), rot=(0, 0, 12 * x), paint=CRATE)
    if flag: [k.mesh([(0, y0, z0 + 0.9), (0.18, y0 + 0.7, z0 + 1.0), (0, y0 + 1.6, z0 + 0.8), (0, y0 + 1.6, z0 + 0.1), (0.18, y0 + 0.7, z0 + 0.2), (0, y0, z0 + 0.0)][::d], [[0, 1, 4, 5], [1, 2, 3, 4]], flag) for d in (1, -1) for y0, z0 in ((-2.6, 12.0), (3.8, 9.8))]
CREAMS = (P('#a89c84', '#bcb098', 0.9, 0.35, var='#94866e'), P('#8a7e68', None, 0.9, 0.35)); REDS = (P('#8a2e1c', '#a03c26', 0.85, 0.4, var='#5a1e14'), P('#6a2216', None, 0.85, 0.4)); SCARS = (P('#8c2420', '#a43430', 0.9, 0.3, var='#74191a'), P('#6e1a18', None, 0.9, 0.3)); VIOL = (P('#3a48a0', '#5262b8', 0.9, 0.35, var='#2e3a88'), P('#2e3a80', None, 0.9, 0.35))
GOLDW = P('#8a6430', '#a27a40', 0.85, 0.35, var='#72501f'); NAVY = P('#2e3664', '#3c4678', 0.85, 0.25); BRASS = P('#a8803c', '#c89c50', 0.8, 0.25)
def ship_human(k): galleon(k, GOLDW, BRASS, NAVY, CREAMS, BRASS, GOLDW, NAVY)
def ship_pirate(k): galleon(k, P('#5a2c1c', '#70391f', 0.85, 0.35, var='#46200f'), P('#8c5a2c', '#a47038', 0.8, 0.3), P('#2c2420', '#3a302a', 0.85, 0.25), REDS, BRASS, P('#5a2c1c', '#70391f', 0.85, 0.35), P('#221e1e', '#302a2a', 0.85, 0.2))
def ship_scarlet(k): galleon(k, P('#5c5450', '#706660', 0.85, 0.3, var='#4a4440'), P('#a89c8c', '#bcb0a0', 0.85, 0.2), P('#7c1e1c', '#942c28', 0.85, 0.25), SCARS, BRASS, P('#5c5450', '#706660', 0.85, 0.3), P('#8c2420', '#a43430', 0.9, 0.2))
def ship_elf(k):
    """The night elves': a long low hull of dark wood that sweeps up at either end, one leaning mast, one great blue sail like a leaf, a crescent on its prow."""
    H = P('#443848', '#564860', 0.85, 0.35, var='#362c3a'); T_ = P('#6e6484', '#8478a0', 0.8, 0.25); b, top, Y = hull(k, 21.0, 2.6, 1.7, 2.3, H, ELFG, keel=-1.2, bow=0.5, stern=0.85, band=T_, rail=T_, n=16, blunt=0.42, deck=1.15)
    k.tube([(0, -8.7, -0.4), (0, -9.7, 1.4), (0, -10.7, 3.6), (0, -11.2, 5.0), (0, -11.2, 6.0)], [0.34, 0.42, 0.42, 0.28, 0.14], H, n=8)
    k.tube([(0.9 * math.cos(math.radians(a)), -11.2, 6.75 + 0.9 * math.sin(math.radians(a))) for a in range(-230, 51, 28)], [0.04, 0.12, 0.17, 0.2, 0.21, 0.21, 0.2, 0.17, 0.12, 0.08, 0.04][:len(range(-230, 51, 28))], T_, n=6)
    k.tube([(0, 9.4, 1.2), (0, 10.4, 3.4), (0, 10.3, 5.0), (0, 9.6, 5.8)], [0.4, 0.34, 0.2, 0.05], H, n=7)
    k.tube([(0, 1.4, 1.1), (0, 0.2, 6.5), (0, -2.0, 12.4)], [0.3, 0.24, 0.1], ELFR, n=8); k.tube([(0, 1.0, 2.7), (0, 8.4, 3.4)], [0.16, 0.08], ELFR, n=6)
    jib(k, (0, -1.9, 12.1), (0, 0.9, 3.0), (0, 8.3, 3.7), VIOL, 1.9); jib(k, (0, -1.6, 10.6), (0, -10.0, 4.3), (0, -2.2, 3.0), VIOL, 1.1)
    k.box((2.6, 3.0, 1.5), (0, 6.4, 1.15), paint=ELFG_D)
    for s in (-1, 1):
        for i in range(4): q = i / 4; k.box((0.62, 3.6, 0.14), (s * (1.75 - q * 1.7), 6.4, 2.65 + q * 0.95), rot=(0, s * 26, 0), paint=T_ if i % 2 else ELFR)
        k.ball(0.22, (s * 1.7, -5.6, 3.0), scale=(1, 1, 1.3), paint=LAMPB, sub=1); k.cyl(0.07, 0.06, 1.7, (s * 1.7, -5.6, 1.15), n=5, paint=ELFR)
        [k.tube([(0, -1.4, 10.6), (s * 2.45, 1.6 + d, 1.8)], 0.03, ELFG_D, n=3) for d in (0, 1.1)]
        k.tube([(s * 2.35, -6.0, 1.3), (s * 2.62, -1, 0.75), (s * 2.5, 4, 0.9), (s * 1.9, 8, 1.7)], 0.09, T_, n=5)
    k.box((0.8, 0.8, 0.75), (0.9, -2.6, 1.15), rot=(0, 0, 18), paint=CRATE); k.box((0.6, 0.6, 0.6), (-1.0, 2.8, 1.15), rot=(0, 0, -12), paint=CRATE)
def ship_turtle(k):
    """The tuskarr's ferries, Walker of Waves and Green Island: a sea turtle as big as a house, a hall of driftwood and bone on its back hung with lanterns, a whale's tail over it, a fishing pole."""
    SH = Paint('#4a4426', top='#6c6434', dark=0.55, blotch=0.4, var='#3a3018'); SK = Paint('#46602a', top='#66803a', dark=0.6, blotch=0.4, smooth=True, var='#34501e'); ROOFB = P('#38485a', '#4c6074', 0.85, 0.35, var='#2c3a4a'); DW = P('#6a5a48', '#80705a', 0.85, 0.35, var='#564838')
    k.ball(1.0, (0, 0.6, -0.1), scale=(4.2, 6.2, 1.9), paint=SH, sub=3, jitter=0.03)
    for a in range(0, 360, 24): r = math.radians(a); k.rock(0.95, (math.cos(r) * 4.0, 0.6 + math.sin(r) * 5.9, 0.35), scale=(1.1, 1.1, 0.62), paint=SH, rough=0.2, sub=1)  # (the plates round its rim)
    k.tube([(0, -5.0, 0.1), (0, -6.6, 0.35), (0, -7.6, 0.75)], [1.15, 0.95, 0.95], SK, n=10); k.ball(1.12, (0, -8.4, 0.75), scale=(0.95, 1.25, 0.82), paint=SK, sub=3); k.fin([(0, -9.0, 0.95), (0, -9.7, 0.6), (0, -9.95, 0.15)], [0.7, 0.5, 0.12], [0.5, 0.4, 0.12], P('#8a7c4c', '#a09260'))
    for s in (-1, 1):
        k.ball(0.17, (s * 0.88, -8.9, 1.1), paint=P('#1c1a14', None, 0.9), sub=2)
        k.fin([(s * 3.2, -3.2, 0.1), (s * 5.4, -4.4, -0.05), (s * 6.7, -3.0, -0.3)], [1.0, 0.9, 0.2], [0.35, 0.24, 0.1], SK); k.fin([(s * 2.8, 4.6, 0.0), (s * 4.3, 6.4, -0.1), (s * 4.6, 7.6, -0.35)], [0.8, 0.7, 0.2], [0.3, 0.2, 0.1], SK)
    k.box((4.8, 7.0, 0.22), (0, 0.8, 1.78), paint=DW)
    for s in (-1, 1):  # (the hall: walls that sweep up at both ends, bone posts, lanterns under the eaves)
        for i in range(8): y = -2.5 + 0.95 * i; h = 1.5 + 0.055 * (i - 3.5) ** 2; k.box((0.18, 0.9, h), (s * 2.1, y, 1.95), rot=(0, 0, 0), paint=DW if i % 2 else PLANK)
        T = [-3.3 + 7.8 * i / 7 for i in range(8)]; k.tube([(s * 2.25, y, 3.5 + 0.075 * (y - 0.6) ** 2) for y in T], 0.17, BONE, n=6)
        for i in range(1, 7): y = T[i]; k.ball(0.17, (s * 2.55, y, 3.15 + 0.075 * (y - 0.6) ** 2), scale=(1, 1, 1.35), paint=LAMPY, sub=1)
        for y in (-3.3, 4.5): k.tube([(s * 2.2, y, 1.9), (s * 2.5, y, 3.6), (s * 2.2, y * 1.12, 5.0)], [0.22, 0.2, 0.05], BONE, n=6)
    for i in range(7):  # (hides over it)
        y0, y1 = -3.0 + 1.05 * i, -3.0 + 1.05 * (i + 1); zz = lambda y: 3.62 + 0.075 * (y - 0.6) ** 2
        for s in (-1, 1): v = [(s * 2.4, y0, zz(y0)), (s * 2.4, y1, zz(y1)), (0, y1, zz(y1) + 1.0), (0, y0, zz(y0) + 1.0)]; k.mesh(v if s > 0 else v[::-1], [[0, 1, 2, 3]], HIDEO if i % 2 else ROOFB); k.mesh([(x, y, z - 0.07) for x, y, z in (v[::-1] if s > 0 else v)], [[0, 1, 2, 3]], HIDEP)
    k.tube([(0, 3.8, 4.8), (0, 5.2, 5.6), (0, 6.0, 6.8)], [0.4, 0.34, 0.24], ROOFB, n=7)
    for s in (-1, 1): k.fin([(0, 6.0, 6.7), (s * 1.3, 6.4, 7.4), (s * 2.3, 5.7, 7.7)], [0.55, 0.55, 0.05], [0.16, 0.14, 0.04], ROOFB)
    k.tube([(1.8, -2.6, 4.2), (2.6, -5.2, 6.4), (3.2, -8.0, 7.4)], [0.13, 0.1, 0.05], DW, n=5); k.tube([(3.2, -8.0, 7.4), (3.2, -8.1, 2.4)], 0.025, ROPE, n=3); k.fin([(3.2, -8.1, 2.5), (3.2, -8.1, 2.1), (3.2, -8.1, 1.7)], [0.05, 0.2, 0.28], [0.05, 0.1, 0.03], HIDEO)
    for x, y in ((1.2, -1.9), (-1.2, -2.2)): k.box((0.6, 0.6, 0.6), (x, y, 1.95), rot=(0, 0, 14), paint=CRATE)

DOCK = {'dock': (dock, LAKE), 'wharf': (wharf, LAKE), 'goblin': (goblin, LAKE), 'elfdock': (elfdock, LAKE), 'bamboo': (bamboo, LAKE), 'tuskarr': (tuskarr, LAKE), 'loch': (loch, WHITE_S)}
SHIP = {'human': ship_human, 'pirate': ship_pirate, 'scarlet': ship_scarlet, 'elf': ship_elf, 'turtle': ship_turtle}
if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; out, want = args[0], args[1:]
    for i, (kind, (f, st)) in enumerate(DOCK.items()):
        if want and kind not in want: continue
        for L in KINDS[kind]['long']: k = Pier(kind, L, 1300 + i, st); f(k); k.export(out)
        if kind == 'elfdock': k = Pier(kind, L, 1330, st, '_top'); elfdock_top(k); k.export(out)
    for i, (kind, f) in enumerate(SHIP.items()):
        if not want or 'ship_' + kind in want: k = Quel('lm_ship_' + kind, 1350 + i, LAKE); f(k); k.export(out)
