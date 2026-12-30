# The goblins' towns, their planked, plastered and thatched buildings (docs/goblin-towns.md): Booty Bay's on its piles, Ratchet's tavern, the
# thatched hut and the laboratory with its great horn, and the smaller places made of them (Ratchet, Mudsprocket, Steamwheedle Port,
# Cosmowrench, the Mirage Raceway's hut). The clay ones: lm_goblin.py.
#
#   python scripts/blender/lm_goblin2.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_goblin
from lm_goblin import *

BAYPLASTER = P('#ccb894', '#e4d4b2', 0.66, 0.25, var='#b49c78'); BAYPLASTER_D = P('#a89270', '#c0aa86', 0.7, 0.25); BAYTILE_R = Roof('#b85a2a', '#a04a22', '#7c3418'); BAYROOF_R = Roof('#b04a1e', '#983c18', '#74300f'); GBOARD = P('#948874', '#b0a48c', 0.68, 0.35, var='#8a7e6a', freq=2.2); GBOARD_D = P('#766a58', '#8e826e', 0.7, 0.3)
HULLPLANK = P('#9a5420', '#bc7030', 0.65, 0.35, var='#7c4018', freq=2.2); HULLTRIM = P('#5a3a88', '#7650a8', 0.72, 0.2); REDPOLE = P('#b04018', '#cc5828', 0.7, 0.25); SHARKHIDE = P('#2e6a9c', '#5a98c4', 0.7, 0.15); SHARKBELLY = P('#a0c0d0', '#c4dce6', 0.8, 0.1); PANE_R = Paint('#d8461c', dark=1.0, glow=('#e04a18', 0.3)); PANE_Y = Paint('#ffc860', dark=1.0, glow=('#f0a040', 0.32)); PANE_G = Paint('#a8f070', dark=1.0, glow=('#80d050', 0.35))
SANDROCK = Paint('#a87c4c', top='#c89c64', dark=0.6, blotch=0.35, var='#946a40'); GTHATCH_LEAF = [P('#587438', '#869e50', 0.58, 0.35, var='#465e30'), P('#647e40', '#94a85a', 0.58, 0.35, var='#506a36'), P('#4c6834', '#74904a', 0.58, 0.35, var='#3e5630')]
GYPLANK = P('#b08a34', '#d0aa4c', 0.68, 0.35, var='#94702a', freq=2.0); GSTONE_RIB = P('#74707c', '#949098', 0.62, 0.3, var='#625e6c'); GIVORY_TUSK = P('#c8a858', '#e4cc84', 0.62, 0.2); GTEAL_FLOAT = Paint('#3aa89c', top='#60d0c0', dark=0.8); GRED_FLOAT = Paint('#c04038', top='#e06858', dark=0.8); GLABSKIN = P('#5e7078', '#7e929a', 0.62, 0.3, var='#4e5e66'); GLABDARK = P('#38444c', '#505e66', 0.7, 0.25)

class Bay(Gob):
    def boards(self, p, q, z0, z1, n, paints=(GBOARD, GBOARD_D), lean=0.0, th=0.14):
        """A wall of lapped planks laid along, from p to q (its face to the right of the way it runs), `lean` out toward its head."""
        p, q = Vector((*p, 0)), Vector((*q, 0)); d = (q - p).normalized(); o = Vector((d.y, -d.x, 0)); L = (q - p).length; h = (z1 - z0) / n
        for i in range(n):
            t = (i + 0.5) / n; c = (p + q) / 2 + o * (lean * t); self.box((L + 0.1 + self.r.uniform(-0.05, 0.1), th, h * 1.06), (c.x, c.y, z0 + h * i), rot=(math.degrees(math.atan(0.05)), self.r.uniform(-0.5, 0.5), math.degrees(math.atan2(d.y, d.x))), paint=paints[1 if self.r.random() < 0.3 else 0])
    def bossed_window(self, x, y, z, w=0.6, h=0.5, glass=PANE_R, turn=0, sill=True):
        """A little leaded window in a fat orange frame, a boss at each corner."""
        m = self.mark(); self.box((w, 0.1, h), (0, 0, 0), paint=glass); [self.box((w + 0.26, 0.2, 0.13), (0, -0.04, zz), paint=GPOST_TIMBER) for zz in (-0.12, h - 0.01)]; [self.box((0.13, 0.2, h + 0.1), (s * (w / 2 + 0.05), -0.04, -0.05), paint=GPOST_TIMBER) for s in (-1, 1)]; self.box((0.05, 0.14, h), (0, -0.03, 0), paint=GPLANK_D); self.box((w, 0.14, 0.05), (0, -0.03, h * 0.5), paint=GPLANK_D); [self.box((0.17, 0.26, 0.17), (s * (w / 2 + 0.06), -0.05, zz), paint=GPLANK_D) for s in (-1, 1) for zz in (-0.14, h - 0.03)]
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, z))
    def plankdoor(self, x, y, w=1.0, h=1.75, z=0.0, frame=GPOST_TIMBER):
        self.box((w, 0.3, h), (x, y, z), paint=DARKIN); [self.box((0.2, 0.44, h + 0.12), (x + s * (w / 2 + 0.07), y - 0.02, z), rot=(0, s * -2, 0), paint=frame) for s in (-1, 1)]; self.box((w + 0.65, 0.5, 0.22), (x, y - 0.03, z + h), rot=(0, 1.5, 0), paint=frame); self.box((0.18, 0.1, h * 0.95), (x - w / 2 + 0.12, y - 0.24, z), rot=(0, 0, 35), paint=GPLANK_D)
    def tilerows(self, x0, x1, y0, z0, y1, z1, rows, tiles=BAYTILE_R, lift=0.0):
        """A lean-to of round pantiles from its eaves (y0, z0) up to (y1, z1)."""
        n = max(4, round((x1 - x0) / 0.36)); self.mesh([(x0, y0, z0 - 0.12), (x1, y0, z0 - 0.12), (x1, y1, z1 - 0.1), (x0, y1, z1 - 0.1), (x0, y0, z0 - 0.02), (x1, y0, z0 - 0.02), (x1, y1, z1), (x0, y1, z1)], [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], tiles.ridge)
        a = math.degrees(math.atan2(z1 - z0, y1 - y0)); L = math.hypot(z1 - z0, y1 - y0) / rows
        for j in range(rows):
            for i in range(n):
                if self.r.random() < 0.02: continue
                x = x0 + (i + 0.5) * (x1 - x0) / n; t = (j + 0.5) / rows; y, z = y0 + (y1 - y0) * t, z0 + (z1 - z0) * t; m = self.mark(); w = (x1 - x0) / n * 0.53
                self.mesh([(-w, -L * 0.56, 0), (-w * 0.55, -L * 0.56, w * 0.7), (w * 0.55, -L * 0.56, w * 0.7), (w, -L * 0.56, 0), (-w, L * 0.56, -0.05), (-w * 0.5, L * 0.56, w * 0.5), (w * 0.5, L * 0.56, w * 0.5), (w, L * 0.56, -0.05)], [[0, 1, 2, 3], [1, 0, 4, 5], [2, 1, 5, 6], [3, 2, 6, 7]], self.r.choice([tiles.rows[0], tiles.rows[0], tiles.rows[1], tiles.ridge])); self.group(m, rot=(a, 0, 0)); self.group(m, loc=(x, y, z + 0.02 + j * 0.012))
    def eaves(self, x0, x1, y, z, n):
        """The plaster cornice under the tiles, with its pairs of scrolls."""
        self.box((x1 - x0, 0.3, 0.18), ((x0 + x1) / 2, y, z), paint=BAYPLASTER_D); [(self.cyl(0.13, 0.13, 0.12, (x0 + (x1 - x0) * (i + 0.5) / n + s * 0.16, y - 0.06, z - 0.06), rot=(90, 0, 0), n=8, paint=BAYPLASTER), self.cyl(0.05, 0.05, 0.15, (x0 + (x1 - x0) * (i + 0.5) / n + s * 0.16, y - 0.07, z - 0.06), rot=(90, 0, 0), n=6, paint=BAYPLASTER_D)) for i in range(n) for s in (-1, 1)]
    def barebrick(self, x, y, z, s=0.5, turn=0):
        """Where the plaster's gone from the brick."""
        m = self.mark(); [self.box((s * 0.42, 0.08, s * 0.2), (s * (u * 0.46 + (0.2 if r % 2 else 0)), 0, s * 0.24 * r), paint=GBRICK) for r, us in enumerate(((-1, 0), (-1, 0, 1), (-1, 0), (0,))) for u in us]; self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, z))
    def redawning(self, x, y, z, w=1.9, d=1.1, c=CLOTH_R, drop=0.35):
        """The sagging red cloth over a doorway on two raking posts."""
        N = 6; v = [((a / N - 0.5) * w + x, y - d * t, z - drop * t - (0.28 * math.sin(math.pi * a / N)) * (0.35 + 0.65 * t) + e) for e in (0, 0.05) for t in (0, 0.5, 1) for a in range(N + 1)]; f = [[l * 7 + a, l * 7 + a + 1, l * 7 + 8 + a, l * 7 + 7 + a] for l in range(2) for a in range(N)]; f += [[21 + q for q in reversed(z_)] for z_ in f] + [[14 + a, 15 + a, 36 + a, 35 + a] for a in range(N)]; self.mesh(v, f, c); [self.tube([(x + s * w * 0.52, y - d * 1.02, 0), (x + s * w * 0.5, y - d, z - drop + 0.12)], 0.07, GPLANK_D, n=5) for s in (-1, 1)]; self.tube([v[14 + a] for a in range(N + 1)], 0.04, CLOTH_Y, n=4)
    def deck(self, x0, x1, y0, y1, z, along='x', rails=()):
        """Their boarding on roped piles."""
        n = max(2, round((y1 - y0) / 0.42)) if along == 'x' else max(2, round((x1 - x0) / 0.42))
        for i in range(n):
            if along == 'x': self.box((x1 - x0 + self.r.uniform(-0.12, 0.16), (y1 - y0) / n * 0.93, 0.13), ((x0 + x1) / 2, y0 + (i + 0.5) * (y1 - y0) / n, z - 0.13 + self.r.uniform(-0.02, 0.02)), rot=(0, 0, self.r.uniform(-0.8, 0.8)), paint=GPLANK if self.r.random() < 0.65 else HULLPLANK)
            else: self.box(((x1 - x0) / n * 0.93, y1 - y0 + self.r.uniform(-0.12, 0.16), 0.13), (x0 + (i + 0.5) * (x1 - x0) / n, (y0 + y1) / 2, z - 0.13 + self.r.uniform(-0.02, 0.02)), rot=(0, 0, self.r.uniform(-0.8, 0.8)), paint=GPLANK if self.r.random() < 0.65 else HULLPLANK)
    def swayroof(self, w, d, z, rise, at=(0, 0), prow=1.0, sag=0.5, over=0.45, rows=6, tiles=BAYROOF_R, n=9):
        """Booty Bay's shaggy red gable (its ridge front to back), swayed in the middle, its ends reared up, a fat rolled edge."""
        x, y = at; H = w / 2 + over; D = d / 2 + over
        def pt(s, t, u, off=0.0): e = abs(u); return Vector((x + s * H * (1 - t) * (1 + 0.05 * e), y + u * D * (1 + 0.14 * t * (1 if u > 0 else 0.6)), z - 0.18 + (rise + 0.18) * (max(0.0, t) ** 0.85) + (prow * (e ** 2.2) * (0.35 + 0.65 * t) if u > 0 else prow * 0.55 * (e ** 2.2) * (0.35 + 0.65 * t)) - sag * (1 - e * e) * t + off))
        for s in (-1, 1):
            for j in range(rows):
                c = 7
                for i in range(c + j % 2):
                    u0, u1 = max(-1, (i - 0.5 * (j % 2)) / c * 2 - 1), min(1, (i + 1 - 0.5 * (j % 2)) / c * 2 - 1); t0, t1 = j / rows, min(1.0, (j + 1.25) / rows); a = self.r.uniform(-0.04, 0.03); q = [pt(s, t0 - 0.02 + a * 0.4, u0, 0.1), pt(s, t0 - 0.02 + a * 0.4, u1, 0.1), pt(s, t1, u1, 0.03), pt(s, t1, u0, 0.03)]; w_ = [p - Vector((0, 0, 0.13)) for p in q]
                    f = [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]]; self.mesh(q + w_, f if s < 0 else [z_[::-1] for z_ in f], self.r.choice([tiles.rows[0], tiles.rows[1], tiles.rows[0], tiles.ridge]))
            for u in (-1, 1): self.tube([pt(s, t, u, 0.02) for t in (0, 0.25, 0.5, 0.75, 1)], 0.13, GPLANK, n=6)
            self.tube([pt(s, 0, u, -0.02) for u in (-1, -0.5, 0, 0.5, 1)], 0.12, GPLANK, n=6)
        self.tube([pt(0, 1, u, 0.1) for u in (-1.04, -0.6, -0.2, 0.2, 0.6, 1.04)], 0.15, tiles.ridge, n=6); return pt
    def gable(self, pt, w, z, u, paint=GBOARD, inset=0.86):
        """The boarded end wall up under a swayed roof."""
        y = pt(0, 0, u * inset).y; top = pt(0, 1, u * inset).z - 0.2; low = z - 0.1; n = 5
        for i in range(n): a, b = i / n, (i + 1) / n; q = lambda t: w / 2 * (1 - t) + 0.04; self.prism([(pt(0, 0, 0).x - q(a), low + (top - low) * a), (pt(0, 0, 0).x + q(a), low + (top - low) * a), (pt(0, 0, 0).x + q(b), low + (top - low) * b), (pt(0, 0, 0).x - q(b), low + (top - low) * b)], y - 0.09, y + 0.09, paint if i % 2 else GBOARD_D)
    def shark(self, x, y, z, L=2.0, turn=0):
        """The blue shark, strung up by its tail."""
        m = self.mark(); self.lathe([(0.02, 0), (0.1, 0.1 * L), (0.21, 0.32 * L), (0.24, 0.5 * L), (0.18, 0.7 * L), (0.08, 0.9 * L), (0.05, L)], (0, 0, 0), 10, SHARKHIDE); self.lathe([(0.02, 0.02), (0.1, 0.11 * L), (0.2, 0.32 * L), (0.22, 0.5 * L), (0.15, 0.68 * L), (0.02, 0.8 * L)], (0, -0.045, 0), 10, SHARKBELLY)
        self.fin([(0, 0.18, 0.5 * L), (0, 0.42, 0.6 * L), (0, 0.55, 0.7 * L)], [0.45, 0.28, 0.05], [0.05] * 3, SHARKHIDE, side=(0, 0, 1)); [self.fin([(s * 0.16, 0, 0.42 * L), (s * 0.42, 0, 0.5 * L), (s * 0.62, 0, 0.62 * L)], [0.36, 0.24, 0.04], [0.05] * 3, SHARKHIDE, side=(0, 0, 1)) for s in (-1, 1)]; [self.fin([(0, 0, 0.94 * L), (0, s * 0.2, 1.05 * L), (0, s * 0.42, (1.17 if s > 0 else 1.12) * L)], [0.2, 0.17, 0.04], [0.05] * 3, SHARKHIDE, side=(0, 0, 1)) for s in (-1, 1)]; [self.ball(0.035, (s * 0.15, -0.09, 0.2 * L), paint=DARKIN, sub=1) for s in (-1, 1)]; self.box((0.17, 0.06, 0.04), (0, -0.2, 0.19 * L), paint=CLOTH_R)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, z))
    def ship(self, x, y, z, L=3.6, w=2.0, turn=0, tilt=0):
        """The front half of a ship: planked sides drawn in to a stem, purple along the rail, its deck and a stub of bowsprit; its bow toward -Y."""
        m = self.mark(); S = 7; secs = []
        for i in range(S):
            t = i / (S - 1); ww = w / 2 * (1 - (1 - t) ** 2.4) + 0.06; k = 0.55 * (1 - t) ** 2; h = 1.45 + 0.42 * (1 - t) ** 2; secs.append([(-ww, h), (-ww * 0.98, h * 0.62), (-ww * 0.72, 0.28 + k * 0.6), (-0.05, k), (0.05, k), (ww * 0.72, 0.28 + k * 0.6), (ww * 0.98, h * 0.62), (ww, h)])
        Y = lambda i: -L / 2 + L * i / (S - 1); v = [(a, Y(i), b) for i in range(S) for a, b in secs[i]]; f = [[i * 8 + j, i * 8 + 8 + j, i * 8 + 9 + j, i * 8 + 1 + j] for i in range(S - 1) for j in range(7)] + [list(range(8)), [(S - 1) * 8 + j for j in range(8)][::-1]]; self.mesh(v, [q[::-1] for q in f], HULLPLANK)
        for s in (-1, 1):
            for frac, r, p in ((0.0, 0.1, GPLANK_D), (0.62, 0.07, GPLANK_D), (0.3, 0.06, GPLANK_D)): self.tube([(s * (abs(secs[i][0][0]) + (0.03 if frac < 0.5 else 0.02)) * (1 if frac < 0.4 else 0.99), Y(i), secs[i][0][1] * (1 - 0.38 * frac / 0.62)) for i in range(S)], r, p, n=5)
            self.mesh([(s * (abs(secs[i][0][0]) + 0.05), Y(i), secs[i][0][1] * q) for q in (0.97, 0.84) for i in range(S)], [[i, i + 1, S + i + 1, S + i][::s] for i in range(S - 1)], HULLTRIM)
        self.mesh([(s * (abs(secs[i][0][0]) - 0.05), Y(i), 1.36 + 0.36 * (1 - i / (S - 1)) ** 2) for i in range(S) for s in (-1, 1)], [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(S - 1)], GPLANK); self.tube([(0, -L / 2 + 0.7, 1.75), (0, -L / 2 - 0.4, 2.2), (0, -L / 2 - 1.1, 2.55)], [0.12, 0.1, 0.06], GPLANK_D, n=6); self.tube([(0, -L / 2 + 0.05, 1.85), (0, -L / 2 - 0.05, 1.0), (0, -L / 2 + 0.2, 0.45)], [0.1, 0.11, 0.08], GPLANK_D, n=5)
        self.group(m, rot=(tilt, 0, 0)); self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, z))
    # ---- the thatched hut and the laboratory, placed anywhere ----
    def thatchhut(self, at=(0.0, 0.0), r=2.5, turn=0, lit=PANE_G):
        """The goblins' hut (Goblinhut): eight sides of yellow plank between grey stone piers, a shaggy green thatch in lapped leaves with a cap on it,
        tusks stuck out through it hung with glass floats, a jointed copper ring for a door and a purple carpet out of it."""
        m0 = self.mark(); H = r * 0.98; w = 2 * r * math.tan(math.pi / 8); self.loft(8, [(r * 1.06, 0), (r * 1.04, 0.4), (r * 0.98, 0.5)], GSTONE_RIB, turn=0.5)
        def face(i):
            if i: [self.box((w * 0.98 / 5 * 0.94, 0.16, H - 0.35), ((j - 2) * w * 0.98 / 5, -r * 0.95, 0.4), paint=GYPLANK) for j in range(5)]; self.prism([(-0.28, 0.95), (0.28, 0.95), (0.28, 1.4), (0, 1.75), (-0.28, 1.4)], -r * 0.95 - 0.17, -r * 0.9, GPLANK_D); self.prism([(-0.18, 1.03), (0.18, 1.03), (0.18, 1.37), (0, 1.6), (-0.18, 1.37)], -r * 0.95 - 0.22, -r * 0.9, lit); self.box((w, 0.24, 0.14), (0, -r * 0.95, 0.5), paint=GPLANK_D)
        self.around(8, (0, 0), face)
        def pier(i): self.box((0.55, 0.75, H * 0.5), (0, -r * 1.05, 0), paint=GSTONE_RIB, taper=0.86, bevel=0.06); self.box((0.44, 0.55, H * 0.62), (0, -r * 1.02, H * 0.46), paint=GSTONE_RIB, taper=1.12, bevel=0.05)
        self.around(8, (0, 0), pier, 22.5); self.loft(8, [(r * 0.98, H * 0.9), (r * 1.0, H + 0.05)], GPLANK_D, turn=0.5)
        # (The thatch: rows of long hanging leaves, each lapping the one below.)
        def leafrow(z0, r0, z1, r1, n, paint, off):
            self.lathe([(r0 * 0.94, z0), (r1, z1), (r1 * 0.7, z1), (r0 * 0.6, z0)], (0, 0, 0), 16, GTHATCH_LEAF[2])
            for i in range(n):
                a = (i + off + self.r.uniform(-0.15, 0.15)) / n * math.tau; hw = math.tau / n * 0.62; q = lambda t, s, e=0.0: (math.cos(a + s * hw) * (r0 + (r1 - r0) * t + e), math.sin(a + s * hw) * (r0 + (r1 - r0) * t + e), z0 + (z1 - z0) * t + 0.07 + e * 0.5); d = self.r.uniform(-0.1, 0.12)
                v = [q(1, -0.8), q(1, 0.8), q(0.45, 1.0, 0.06), q(0.06, 0.75, 0.05), q(-0.16 - d, 0.0, 0.0), q(0.06, -0.75, 0.05), q(0.45, -1.0, 0.06)]; self.mesh(v + [(x, y, z - 0.1) for x, y, z in v], [[0, 1, 2, 3, 4, 5, 6][::-1], [7, 8, 9, 10, 11, 12, 13]] + [[j, (j + 1) % 7, 7 + (j + 1) % 7, 7 + j] for j in range(7)], paint)
        for j, (z0, r0, z1, r1, n) in enumerate(((H - 0.12, r * 1.36, H + 0.5, r * 1.0, 16), (H + 0.3, r * 1.08, H + 0.95, r * 0.7, 13), (H + 0.72, r * 0.8, H + 1.4, r * 0.46, 11))): leafrow(z0, r0, z1, r1, n, GTHATCH_LEAF[j], 0.5 * (j % 2))
        self.cyl(r * 0.42, r * 0.4, 0.75, (0, 0, H + 1.3), n=10, paint=GYPLANK); self.around(8, (0, 0), lambda i: self.box((0.1, 0.1, 0.72), (0, -r * 0.42, H + 1.3), paint=GPLANK_D)); leafrow(H + 1.92, r * 0.68, H + 2.5, r * 0.26, 10, GTHATCH_LEAF[1], 0.3); self.cyl(r * 0.27, r * 0.22, 0.42, (0, 0, H + 2.45), n=8, paint=GCOPPER_D); self.cyl(r * 0.16, r * 0.16, 0.05, (0, 0, H + 2.86), n=8, paint=DARKIN)
        for a, L, fl in ((38, 1.0, GRED_FLOAT), (-40, 1.05, GTEAL_FLOAT), (112, 0.95, GTEAL_FLOAT), (-118, 0.9, GRED_FLOAT), (165, 0.8, None)):
            m = self.mark(); self.tube(spline([(0, -r * 0.95, H + 0.4), (0, -r * 1.45, H + 0.75), (0, -r * 1.75, H + 1.35), (0, -r * 1.72, H + 1.4 + 0.95 * L)], 2), [0.17, 0.17, 0.15, 0.13, 0.1, 0.07, 0.02][:len(spline([(0, 0, 0)] * 4, 2))], GIVORY_TUSK, n=7); self.tube([(0, -r * 1.36, H + 0.68), (0, -r * 1.46, H + 0.77)], 0.21, GROPE, n=7)
            if fl: self.tube([(0, -r * 1.62, H + 0.95), (0, -r * 1.64, H + 0.1)], 0.025, GROPE, n=3); self.ball(0.24, (0, -r * 1.64, H - 0.12), scale=(1, 1, 1.15), paint=fl, sub=2); [self.ring(0.25, H - 0.16 + q, 0.04, (0, -r * 1.64), n=8, paint=GROPE) for q in (0,)]
            self.group(m, rot=(0, 0, a))
        C = r * 1.1 + 0.55; self.copperdoor(-C, 0, 1.08, deep=1.1); m = self.mark(); self.box((1.1, 2.0, 0.05), (0, -r * 1.1 - 1.0, 0), paint=CLOTH_P); [self.box((0.12, 2.0, 0.065), (s * 0.55, -r * 1.1 - 1.0, 0), paint=CLOTH_Y) for s in (-1, 1)]; self.box((1.22, 0.14, 0.065), (0, -r * 1.1 - 2.0, 0), paint=CLOTH_Y); [self.box((0.1, 0.14, 0.05), (-0.5 + 0.2 * i, -r * 1.1 - 2.12, 0), paint=CLOTH_Y) for i in range(6)]
        self.group(m0, rot=(0, 0, turn)); self.group(m0, loc=(*at, 0))
    def copperdoor(self, y, z, s=1.0, x=0.0, deep=0.7):
        """The eight-sided ring of beaten copper plates they come and go by."""
        q = lambda r: [(x + math.sin((i + 0.5) / 8 * math.tau) * r * 0.86, z + s * 1.0 + math.cos((i + 0.5) / 8 * math.tau) * r * 1.02) for i in range(8)][::-1]; O, I = q(s * 1.22), q(s * 0.86); n = 8
        for i in range(n):
            j = (i + 1) % n; a, b, c, d = O[i], O[j], I[j], I[i]; mid = ((a[0] + b[0] + c[0] + d[0]) / 4, (a[1] + b[1] + c[1] + d[1]) / 4); v = [(p[0], yy, max(0.0, p[1])) for yy in (y - 0.25, y + deep) for p in (a, b, c, d)] + [(mid[0], y - 0.42, max(0.1, mid[1]))]; self.mesh(v, [[0, 1, 8], [1, 2, 8], [2, 3, 8], [3, 0, 8], [7, 6, 5, 4], [0, 4, 5, 1], [2, 6, 7, 3], [1, 5, 6, 2], [3, 7, 4, 0]], GCOPPER if i % 2 else GCOPPER_D)
            self.ball(0.07, (a[0] * 0.95 + d[0] * 0.05, y - 0.27, max(0.08, a[1] * 0.92 + d[1] * 0.08)), paint=GBRASS)
        self.prism([(p[0], max(0.0, p[1])) for p in I], y - 0.05, y + deep, DARKIN)
    def horn_big(self, at, tip, s=1.0, turn=0):
        """The laboratory's horn: a crooked grey stem patterned in teeth, opening in a wide copper bell with green in its throat."""
        x, y, z = at; tx, ty, tz = tip; q = spline([(x, y, z), (x, y, z + (tz - z) * 0.55), (x + (tx - x) * 0.45, y + (ty - y) * 0.45, tz - 0.1), (tx, ty, tz)], 3); n = len(q); R = [s * (0.3 + 0.16 * (i / (n - 1))) for i in range(n)]; self.tube(q, R, GLABSKIN, n=10)
        for i in range(1, n - 1, 2): self.tube([q[i], Vector(q[i]).lerp(Vector(q[i + 1]), 0.3)], R[i] * 1.12, GCOPPER if i % 4 == 1 else GLABDARK, n=10)
        d = (Vector(q[-1]) - Vector(q[-2])).normalized(); m = self.mark(); self.lathe([(0.42 * s, 0), (0.55 * s, 0.5 * s), (0.92 * s, 1.05 * s), (1.45 * s, 1.45 * s), (1.5 * s, 1.55 * s), (0.9 * s, 1.2 * s), (0.5 * s, 0.7 * s), (0.02, 0.65 * s)], (0, 0, 0), 16, GLABSKIN); N = 12
        for i in range(N): a0, a1, am = i / N * math.tau, (i + 1) / N * math.tau, (i + 0.5) / N * math.tau; g = lambda a, r, zz: (math.cos(a) * r, math.sin(a) * r, zz); self.mesh([g(a0, 1.5 * s, 1.44 * s), g(a1, 1.5 * s, 1.44 * s), g(am, 0.98 * s, 1.04 * s), g(a0, 1.5 * s, 1.46 * s), g(a1, 1.5 * s, 1.46 * s), g(am, 0.98 * s, 1.08 * s)], [[2, 1, 0], [3, 4, 5]], GCOPPER)
        self.hoop(1.5 * s, 1.52 * s, 0.1 * s, n=16, paint=GCOPPER); self.cyl(0.62 * s, 0.7 * s, 0.05, (0, 0, 0.98 * s), n=12, paint=PANE_G)
        rx = math.degrees(math.acos(max(-1, min(1, d.z)))); rz = math.degrees(math.atan2(d.y, d.x)) + 90; self.group(m, rot=(rx, 0, 0)); self.group(m, rot=(0, 0, rz)); self.group(m, loc=tuple(q[-1]))
    def lab(self, at=(0.0, 0.0), s=1.0, turn=0):
        """The laboratory (Goblinlab): a tall yellow-boarded front raked back between stone ribs, a copper-ringed door on a tunnel with plank steps, a
        domed grey body behind, purple sails on spars at its sides, and the horn cranked over its front."""
        m0 = self.mark(); F = -1.0; H = 4.2; w = lambda t: 1.75 - 0.75 * t
        self.lathe([(2.35, 0), (2.4, 0.9), (2.3, 1.9), (1.85, 2.9), (1.1, 3.6), (0.4, 3.85)], (0, 1.2, 0), 16, GLABSKIN); [self.ring(r + 0.05, z, 0.16, (0, 1.2), n=16, paint=GLABDARK) for r, z in ((2.42, 0.8), (2.33, 1.75))]; self.around(12, (0, 1.2), lambda i: self.prism([(-0.55, 1.0), (0.55, 1.0), (0, 1.7)], -2.45, -2.25, GLABDARK), 15, ((0, 60),))
        n = 8
        for i in range(n): t0, t1 = i / n, (i + 0.94) / n; f = lambda t: F + 0.75 * t; self.mesh([(-w(t0), f(t0), H * t0 + 0.02), (w(t0), f(t0), H * t0 + 0.02), (w(t1), f(t1), H * t1), (-w(t1), f(t1), H * t1), (-w(t0), f(t0) + 0.5, H * t0 + 0.02), (w(t0), f(t0) + 0.5, H * t0 + 0.02), (w(t1), f(t1) + 0.5, H * t1), (-w(t1), f(t1) + 0.5, H * t1)], [[0, 1, 2, 3], [1, 5, 6, 2], [4, 0, 3, 7], [3, 2, 6, 7], [5, 4, 7, 6], [4, 5, 1, 0]], GYPLANK)
        for q in (-1, 1):
            self.tube([(q * 1.95, F - 0.25, 0), (q * 1.75, F - 0.05, 1.4), (q * 1.4, F + 0.35, 2.9), (q * 1.05, F + 0.75, 4.35)], [0.42, 0.34, 0.28, 0.2], GSTONE_RIB, n=7); self.tube([(q * 2.25, 1.0, 0), (q * 2.35, 1.0, 1.6), (q * 1.5, 1.1, 3.2)], [0.34, 0.3, 0.2], GSTONE_RIB, n=6)
            # (A sail on a yellow spar.)
            self.tube([(q * 1.6, 0.4, 2.2), (q * 2.6, 0.2, 2.75), (q * 3.25, 0.05, 3.6)], [0.12, 0.1, 0.04], GIVORY_TUSK, n=6); self.tube([(q * 1.9, 0.6, 1.0), (q * 2.7, 0.4, 1.1), (q * 3.2, 0.2, 1.5)], [0.11, 0.09, 0.04], GIVORY_TUSK, n=6); N = 5; g = lambda a, b: Vector((q * 1.75, 0.45, 2.25)).lerp(Vector((q * 3.2, 0.06, 3.5)), a).lerp(Vector((q * 2.0, 0.6, 1.02)).lerp(Vector((q * 3.15, 0.21, 1.46)), a), b) + Vector((-q * 0.22 * math.sin(b * math.pi) * a, -0.3 * math.sin(b * math.pi) * (0.4 + 0.6 * a), 0)); v = [g(i / N, j / N) for j in range(N + 1) for i in range(N + 1)]; f_ = [[j * 6 + i, j * 6 + i + 1, j * 6 + 7 + i, j * 6 + 6 + i] for j in range(N) for i in range(N)]; self.mesh(v + [p + Vector((0, 0.05, 0)) for p in v], f_ + [[36 + e for e in reversed(z)] for z in f_], CLOTH_P); self.tube([g(1, j / N) for j in range(N + 1)], 0.05, CLOTH_Y, n=4)
        [self.box((2 * w(z / H) + 0.1, 0.16, 0.16), (0, F + 0.75 * z / H - 0.07, z), rot=(-10, 0, 0), paint=GPLANK_D) for z in (2.35, 4.1)]; self.prism([(-0.42, 2.7), (0.42, 2.7), (0.3, 3.75), (-0.3, 3.75)], F + 0.35, F + 0.75, GPLANK_D); self.prism([(-0.28, 2.82), (0.28, 2.82), (0.2, 3.6), (-0.2, 3.6)], F + 0.28, F + 0.75, PANE_G)
        self.loft(8, [(1.25, 0), (1.15, 0.3)], GSTONE_RIB, (0, F - 0.35), 0.5); self.copperdoor(F - 0.75, 0.42, 0.95, deep=0.95)
        for i in range(4): self.box((1.6, 0.42, 0.12), (0, F - 1.1 - i * 0.36, 0.42 - 0.12 * (i + 1) + 0.02), paint=GYPLANK if i % 2 else GPLANK); [self.box((0.12, 1.5, 0.12), (q * 0.7, F - 1.6, 0.05), rot=(18, 0, 0), paint=GPLANK_D) for q in ((-1, 1) if not i else ())]
        self.horn_big((0, 0.9, 3.5), (0.15, -0.9, 5.9), 0.92); self.group(m0, rot=(0, 0, turn), scale=s); self.group(m0, loc=(*at, 0))
    def keel(self, at=(0.0, 0.0), turn=0):
        """Ratchet's Broken Keel Tavern (Ratchet_Inn): orange-washed plaster, a low tiled front and behind it a stepped, blocky tower with tall corner piers, a red
        awning on posts over its door and a starred sign on chains."""
        m0 = self.mark(); W = P('#c4844c', '#dca068', 0.68, 0.25, var='#ac7040'); WD = P('#a06838', '#b87c48', 0.7, 0.25)
        self.box((5.2, 2.5, 1.95), (0, -0.2, 0), paint=W, taper=0.97); self.box((5.4, 2.7, 0.3), (0, -0.2, 0), paint=WD); self.tilerows(-2.75, 2.75, -1.75, 1.95, -0.1, 2.75, 4)
        self.box((3.3, 2.5, 3.4), (0.35, 1.1, 0), paint=W, taper=0.94); self.box((3.5, 2.7, 0.22), (0.35, 1.1, 3.35), paint=WD); self.box((2.2, 1.9, 1.2), (0.35, 1.2, 3.55), paint=W, taper=0.94); self.box((2.4, 2.1, 0.2), (0.35, 1.2, 4.7), paint=WD)
        for a in (-1, 1):
            for b in (-1, 1): self.box((0.62, 0.62, 4.1), (0.35 + a * 1.5, 1.1 + b * 1.1, 0), paint=W, taper=0.86); self.box((0.68, 0.68, 0.16), (0.35 + a * 1.5, 1.1 + b * 1.1, 4.02), paint=WD); self.box((0.44, 0.44, 0.34), (0.35 + a * 1.5, 1.1 + b * 1.1, 4.16), paint=W, taper=0.6); self.box((0.36, 0.36, 0.55), (0.35 + a * 0.95, 1.2 + b * 0.8, 4.85), paint=W, taper=0.8)
        self.bossed_window(0.35, 0.02, 4.0, 0.55, 0.45, PANE_Y); [self.bossed_window(x, -0.12, 2.85, 0.42, 0.35, PANE_Y) for x in (-0.45, 1.15)]; self.archway(-1.5, 1.05, 1.6, SAND_C, x=0.0); self.redawning(0, -1.6, 2.05, 2.0, 1.1); [self.torch_on(s * 1.35, -1.5, 1.35) for s in (-1, 1)]; [self.bossed_window(s * 2.0, -1.45, 0.75, 0.5, 0.45, PANE_Y) for s in (-1, 1)]; self.barebrick(-1.45, -1.46, 0.35, 0.42); self.barebrick(1.35, -0.18, 2.95, 0.4)
        self.box((0.1, 1.1, 0.1), (2.45, -1.9, 2.35), paint=GPLANK_D); [self.tube([(2.45, y, 2.35), (2.45, y, 2.0)], 0.022, GSTEEL_D, n=3) for y in (-2.3, -1.85)]; self.box((0.09, 0.72, 0.6), (2.45, -2.08, 1.4), paint=GPLANK); q = [(math.cos(math.pi / 2 + i * math.pi / 5) * (0.22 if i % 2 == 0 else 0.1), 1.7 + math.sin(math.pi / 2 + i * math.pi / 5) * (0.22 if i % 2 == 0 else 0.1)) for i in range(10)]; m = self.mark(); self.prism(q, -0.09, 0.09, CLOTH_Y); self.group(m, rot=(0, 0, 90)); self.group(m, loc=(2.45, -2.08, 0))
        self.group(m0, rot=(0, 0, turn)); self.group(m0, loc=(*at, 0))
    def house1(self, at=(0.0, 0.0), turn=0, s=1.0):
        """Booty Bay's two-storey house (Bootybay_House1): boards splaying out as they rise, an open corner balcony on leaning posts, a wide low humped roof."""
        m0 = self.mark(); W = 3.9; D = 3.4; H = 3.7
        for a, b in (((-W / 2, -D / 2), (W / 2, -D / 2)), ((W / 2, -D / 2), (W / 2, D / 2)), ((W / 2, D / 2), (-W / 2, D / 2)), ((-W / 2, D / 2), (-W / 2, -D / 2))): self.boards(a, b, 0.1, 1.95, 6, lean=-0.12)
        self.box((W - 0.2, D - 0.2, 1.9), (0, 0, 0), paint=GBOARD_D); self.box((W + 0.3, D + 0.3, 0.2), (0, 0, 1.9), paint=GPLANK)
        # (Upstairs, set back at the front's right for the balcony.)
        for a, b in (((-W / 2, -D / 2), (-0.2, -D / 2)), ((-0.2, -0.35), (W / 2, -0.35)), ((-0.2, -D / 2), (-0.2, -0.35)), ((W / 2, -0.35), (W / 2, D / 2)), ((W / 2, D / 2), (-W / 2, D / 2)), ((-W / 2, D / 2), (-W / 2, -D / 2))): self.boards(a, b, 2.08, H, 5, lean=0.22)
        self.box((W - 0.3, D / 2 + 0.2, 1.6), (0, D / 4 - 0.15, 2.05), paint=GBOARD_D); self.box((W / 2 - 0.35, D / 2, 1.6), (-W / 4 - 0.05, -D / 4 + 0.1, 2.05), paint=GBOARD_D)
        [self.box((0.24, 0.24, 1.75), (x, y, 2.05), rot=(rx, ry, 0), paint=GPOST_TIMBER) for x, y, rx, ry in ((W / 2 - 0.05, -D / 2, 7, 8), (0.75, -D / 2, 7, -6))]; self.box((W / 2 + 0.2, 0.14, 0.14), (W / 4 - 0.05, -D / 2 - 0.05, 2.62), paint=GPLANK); [self.box((0.1, 0.1, 0.55), (0.1 + 0.35 * i, -D / 2 - 0.04, 2.08), paint=GPLANK_D) for i in range(6)]; self.plankdoor(0.95, -0.42, 0.75, 1.3, 2.08); self.barrel(1.55, -1.0, 0.24, 2.1) if False else None
        self.plankdoor(-0.85, -D / 2 - 0.02, 1.0, 1.6); self.bossed_window(0.95, -D / 2 - 0.12, 0.85, 0.75, 0.5); self.box((1.25, 0.42, 0.1), (0.95, -D / 2 - 0.32, 1.5), rot=(-24, 0, 0), paint=BAYROOF_R.rows[0]); self.box((1.15, 0.3, 0.1), (0.95, -D / 2 - 0.26, 0.6), paint=GPLANK); self.bossed_window(-1.15, -D / 2 - 0.26, 2.65, 0.65, 0.5)
        [self.bossed_window(q * (W / 2 + 0.16), 0.6, 2.65, 0.6, 0.48, turn=q * 90) for q in (-1, 1)]; [self.box((0.26, 0.26, H - 0.1), (a * (W / 2), b * (D / 2), 0), rot=(b * -3, a * 3, 0), paint=GPOST_TIMBER) for a in (-1, 1) for b in (-1, 1) if not (a > 0 and b < 0)]
        # (The roof: humped along, hipped at the ends, in shaggy lapped courses with a fat orange roll round its edge.)
        A, B = W / 2 + 0.75, D / 2 + 0.75; R = BAYROOF_R; zz = lambda x, y: H + 0.95 - 0.62 * abs(y / B) ** 1.5 - 0.55 * abs(x / A) ** 2.2; nx, ny = 8, 6
        for j in range(ny):
            for i in range(nx):
                x0, x1, y0, y1 = -A + 2 * A * i / nx, -A + 2 * A * (i + 1) / nx, -B + 2 * B * j / ny, -B + 2 * B * (j + 1) / ny; o = 0.07 + self.r.uniform(-0.02, 0.05); f = 1 if y0 + y1 < 0 else -1; lo, hi = (y0, y1) if f > 0 else (y1, y0); v = [(x0, lo, zz(x0, lo) + o + 0.07), (x1, lo, zz(x1, lo) + o + 0.07), (x1, hi, zz(x1, hi) + o - 0.04), (x0, hi, zz(x0, hi) + o - 0.04)]; v += [(a, b, c - 0.2) for a, b, c in v]; q = [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]]; self.mesh(v, q if f > 0 else [e[::-1] for e in q], self.r.choice([R.rows[0], R.rows[1], R.rows[0], R.ridge]))
        for sx in (-1, 1): self.tube([(sx * A, -B + 2 * B * i / 6, zz(A, -B + 2 * B * i / 6)) for i in range(7)], 0.13, GPLANK, n=6)
        for sy in (-1, 1): self.tube([(-A + 2 * A * i / 6, sy * B, zz(-A + 2 * A * i / 6, B)) for i in range(7)], 0.13, GPLANK, n=6)
        self.group(m0, rot=(0, 0, turn), scale=s); self.group(m0, loc=(*at, 0))
    def house2(self, at=(0.0, 0.0), turn=0, s=1.0):
        """Its one-storey house (Bootybay_House2): boards under a swayed red gable reared into a prow at the back."""
        m0 = self.mark(); W = 3.8; D = 3.7; H = 2.05
        for a, b in (((-W / 2, -D / 2), (W / 2, -D / 2)), ((W / 2, -D / 2), (W / 2, D / 2)), ((W / 2, D / 2), (-W / 2, D / 2)), ((-W / 2, D / 2), (-W / 2, -D / 2))): self.boards(a, b, 0.1, H, 6, lean=0.18)
        self.box((W - 0.2, D - 0.2, H), (0, 0, 0), paint=GBOARD_D); pt = self.swayroof(W + 0.35, D + 0.2, H, 1.25, prow=1.15, sag=0.35); self.gable(pt, W + 0.2, H, -1); self.gable(pt, W + 0.2, H, 1, inset=0.8); [self.box((0.28, 0.28, H + 0.1), (a * (W / 2 + 0.06), b * (D / 2 + 0.06), 0), rot=(b * -4, a * 4, 0), paint=GPOST_TIMBER) for a in (-1, 1) for b in (-1, 1)]
        F = -D / 2 - 0.08; self.plankdoor(-0.75, F, 1.05, 1.6); self.bossed_window(0.95, F - 0.12, 0.8, 0.75, 0.5); self.box((1.25, 0.45, 0.1), (0.95, F - 0.3, 1.47), rot=(-24, 0, 0), paint=BAYROOF_R.rows[1]); self.box((1.15, 0.3, 0.1), (0.95, F - 0.24, 0.55), paint=GPLANK); self.bossed_window(0, F - 0.2, 2.35, 0.45, 0.4, PANE_Y); [self.bossed_window(q * (W / 2 + 0.17), 0.3, 0.95, 0.65, 0.5, turn=q * 90) for q in (-1, 1)]
        self.group(m0, rot=(0, 0, turn), scale=s); self.group(m0, loc=(*at, 0))

def port():
    """The Old Port Authority: a long plastered hall under two tiers of round red tiles, a battered bell-tower through its middle on great buttresses, its door
    between them under a red awning."""
    k = Bay('lm_pt_bbport', 1301, SCORCHED); W = 7.8; Y = 0.9
    k.box((W, 3.7, 1.75), (0, Y, 0), paint=BAYPLASTER, taper=0.985); k.box((W + 0.16, 3.86, 0.3), (0, Y, 0), paint=BAYPLASTER_D); F = Y - 1.85; k.eaves(-W / 2 - 0.05, W / 2 + 0.05, F - 0.05, 1.68, 9); k.tilerows(-W / 2 - 0.2, W / 2 + 0.2, F - 0.4, 1.86, F + 0.95, 2.55, 4)
    k.box((W - 0.5, 2.3, 1.25), (0, Y + 0.45, 2.1), paint=BAYPLASTER); k.eaves(-W / 2 + 0.2, W / 2 - 0.2, F + 0.98, 3.14, 7); k.tilerows(-W / 2 + 0.05, W / 2 - 0.05, F + 0.7, 3.3, Y + 0.6, 4.15, 4); m = k.mark(); k.tilerows(-W / 2 + 0.05, W / 2 - 0.05, -1.55, 3.3, -0.2, 4.15, 4); k.group(m, rot=(0, 0, 180)); k.group(m, loc=(0, Y + 0.45, 0)); k.tube([(-W / 2, Y + 0.62, 4.2), (W / 2, Y + 0.62, 4.2)], 0.14, BAYTILE_R.ridge, n=6)
    m = k.mark(); k.tilerows(-W / 2 - 0.2, W / 2 + 0.2, -0.4, 1.86, 0.35, 2.3, 2); k.group(m, rot=(0, 0, 180)); k.group(m, loc=(0, Y + 1.85, 0))
    # (The tower: battered, a belt, an open cupola of arches under a tiled cap.)
    ty = Y - 0.35; k.loft(4, [(2.5 / R2, 0), (2.1 / R2, 3.2), (1.75 / R2, 5.2)], BAYPLASTER, (0, ty)); k.box((2.05, 2.05, 0.2), (0, ty, 5.15), paint=BAYPLASTER_D); k.hip(1.9, 1.9, 5.33, 0.34, BAYTILE_R, at=(0, ty), rows=2, tip=0.7, over=0.22); [k.box((0.36, 0.36, 1.0), (a * 0.55, ty + b * 0.55, 5.6), paint=BAYPLASTER) for a in (-1, 1) for b in (-1, 1)]; k.box((0.9, 0.9, 1.0), (0, ty, 5.6), paint=DARKIN); k.box((1.6, 1.6, 0.2), (0, ty, 6.55), paint=BAYPLASTER_D); k.hip(1.5, 1.5, 6.72, 1.0, BAYTILE_R, at=(0, ty), rows=4, over=0.28, curve=0.3); k.cyl(0.07, 0.02, 0.6, (0, ty, 7.65), n=5, paint=GPLANK_D); k.ball(0.09, (0, ty, 7.95), paint=GBRASS)
    k.around(4, (0, ty), lambda i: (k.prism([(-0.26, 5.68), (0.26, 5.68), (0.26, 6.2), (0, 6.42), (-0.26, 6.2)], -0.8, -0.5, DARKIN), k.bossed_window(0, -0.98, 4.35, 0.34, 0.42, PANE_Y) if i % 2 == 0 else None)); k.lathe([(0.2, 0), (0.17, 0.1), (0.12, 0.3), (0.03, 0.36)], (0, ty - 0.46, 5.85), 8, GBRASS)
    # (The buttresses, swept out at the foot either side of the door.)
    for s in (-1, 1):
        v = [(s * (0.72 + a), y, z) for a in (0, 0.72) for y, z in ((F - 0.95, 0), (F - 0.62, 1.3), (F - 0.1, 2.7), (F + 0.35, 3.9), (F + 0.9, 3.9), (F + 0.9, 0))]; q = [[0, 1, 2, 3, 4, 5], [11, 10, 9, 8, 7, 6]] + [[i, 6 + i, 6 + (i + 1) % 6, (i + 1) % 6] for i in range(6)]; k.mesh(v, q if s < 0 else [e[::-1] for e in q], BAYPLASTER); k.box((0.9, 0.62, 0.2), (s * 1.08, F + 0.55, 3.86), paint=BAYPLASTER_D)
    k.box((1.5, 0.5, 2.9), (0, F - 0.25, 0), paint=BAYPLASTER); k.archway(F - 0.5, 1.05, 1.65, SAND_C, t=0.18); k.redawning(0, F - 0.72, 2.12, 1.9, 1.05); [k.torch_on(s * 0.42, F - 0.56, 2.5) for s in (-1, 1)]; [k.torch_on(s * 2.0, F - 0.1, 1.15) for s in (-1, 1)]
    k.barebrick(-0.2, F - 0.51, 2.62, 0.4); k.barebrick(-3.1, F - 0.02, 0.4, 0.5); k.barebrick(2.85, F - 0.02, 0.9, 0.46); k.barebrick(3.2, F + 0.99, 2.5, 0.42); [k.bossed_window(s * 2.6, F + 0.98, 2.4, 0.5, 0.42, PANE_Y) for s in (-1, 1)]
    for q in (-1, 1): k.bossed_window(q * 3.96, Y, 0.85, 0.6, 0.5, PANE_Y, turn=q * 90); k.barebrick(q * 3.93, Y + 1.0, 0.4, 0.48, turn=q * 90); k.bossed_window(q * 3.7, Y + 0.5, 2.4, 0.5, 0.42, PANE_Y, turn=q * 90)
    m = k.mark(); [k.bossed_window(x, 0, 0.85, 0.6, 0.5, PANE_Y) for x in (-2.4, 2.4)]; k.barebrick(0.5, 0.03, 0.5, 0.5); k.group(m, rot=(0, 0, 180)); k.group(m, loc=(0, Y + 1.88, 0))
    # (Its sign, and what's stacked along the front.)
    k.box((0.1, 0.9, 0.1), (-1.75, F - 0.45, 1.62), paint=GPLANK_D); [k.tube([(-1.75, y, 1.62), (-1.75, y, 1.42)], 0.02, GSTEEL_D, n=3) for y in (F - 0.75, F - 0.35)]; k.box((0.09, 0.62, 0.42), (-1.75, F - 0.55, 1.0), paint=GPLANK); k.box((0.12, 0.3, 0.2), (-1.75, F - 0.55, 1.1), paint=GBRASS)
    k.crate(-3.5, F - 0.55, 0.85, 4); k.crate(-2.65, F - 0.5, 0.62, -8); m = k.mark(); k.crate(0, 0, 0.55, 12); k.group(m, loc=(-3.45, F - 0.5, 0.86)); k.barrel(2.5, F - 0.55, 0.36); k.barrel(3.2, F - 0.5, 0.4); k.roped(3.9, F - 0.9, 1.25, 0.26, (0.1, 0.05)); return k

def sailor():
    """The Salty Sailor Tavern: a boarded house up on piles under a red roof reared like a wave, a ship's bow run out through its front, the red mast with its
    crow's nest beside it and the blue shark hung off the yard."""
    k = Bay('lm_pt_bbsailor', 1302, SCORCHED); X = 0.75; Y = 1.45; W = 4.5; D = 3.3
    for a, b in (((-W / 2, -D / 2), (W / 2, -D / 2)), ((W / 2, -D / 2), (W / 2, D / 2)), ((W / 2, D / 2), (-W / 2, D / 2)), ((-W / 2, D / 2), (-W / 2, -D / 2))): k.boards((a[0] + X, a[1] + Y), (b[0] + X, b[1] + Y), 0.1, 2.05, 6, lean=-0.08); k.boards((a[0] * 1.05 + X, a[1] * 1.05 + Y), (b[0] * 1.05 + X, b[1] * 1.05 + Y), 2.25, 4.0, 5, lean=0.16)
    k.box((W - 0.2, D - 0.2, 4.0), (X, Y, 0), paint=GBOARD_D); k.box((W + 0.6, D + 0.6, 0.2), (X, Y, 2.05), paint=GPLANK); m = k.mark(); pt = k.swayroof(D + 0.35, W + 0.25, 4.0, 1.45, prow=1.35, sag=0.5, over=0.55, rows=6); k.gable(pt, D + 0.2, 4.0, 1, inset=0.82); k.gable(pt, D + 0.2, 4.0, -1, inset=0.82); k.group(m, rot=(0, 0, -90)); k.group(m, loc=(X, Y, 0)); F = Y - D / 2
    # (A balcony on roped piles along its front.)
    k.deck(X + 0.2, X + W / 2 + 0.35, F - 1.05, F - 0.05, 2.3); [k.roped(x, F - 0.95, h, 0.2, (l, -0.05), bands=(0.3, 0.6)) for x, h, l in ((X + 0.6, 3.0, 0.08), (X + 2.45, 4.3, -0.1))]; k.roped(X + 2.62, Y + 1.9, 4.1, 0.2); k.roped(X - 2.5, Y + 1.9, 4.0, 0.2); k.tube([(X + 0.6, F - 1.0, 2.95), (X + 1.5, F - 1.03, 2.86), (X + 2.4, F - 1.0, 2.98)], 0.045, GROPE, n=4); k.tube([(X + 0.6, F - 1.0, 2.65), (X + 1.5, F - 1.03, 2.56), (X + 2.4, F - 1.0, 2.68)], 0.045, GROPE, n=4)
    [k.bossed_window(X + x, F - 0.28, 2.72, 0.55, 0.5) for x in (0.6, 1.7)]; k.bossed_window(X + 1.55, F - 0.08, 0.85, 0.6, 0.5); [k.bossed_window(X + q * (W / 2 + 0.3), Y + 0.4, 2.75, 0.55, 0.5, turn=q * 90) for q in (-1, 1)]; k.plankdoor(X + 0.35, F - 0.02, 1.0, 1.65); k.torch_on(X + 1.0, F - 0.1, 1.45)
    k.ship(X - 1.3, F - 1.25, 1.8, 4.3, 2.25, -10, -5); [k.roped(x, y, 1.95, 0.19, (l, 0), bands=(0.5,)) for x, y, l in ((X - 2.2, F - 1.5, 0.3), (X - 0.75, F - 1.6, -0.2))]
    # (The mast.)
    mx, my = -3.0, -0.6; k.tube([(mx, my, 0), (mx, my, 6.6)], [0.2, 0.13], REDPOLE, n=8); [k.ring(0.24, z, 0.14, (mx, my), n=8, paint=GROPE) for z in (0.9, 2.3, 4.0)]; k.lathe([(0.2, 0), (0.44, 0.2), (0.5, 0.62), (0.42, 0.62), (0.3, 0.2)], (mx, my, 5.6), 10, REDPOLE); k.ring(0.52, 6.1, 0.07, (mx, my), n=10, paint=GPLANK_D); k.tube([(mx, my, 6.6), (mx, my, 7.2)], 0.05, GPLANK_D, n=5); k.prism([(mx, 7.15), (mx + 0.75, 6.98), (mx, 6.78)], my - 0.03, my + 0.03, CLOTH_R)
    k.tube([(mx - 0.7, my - 0.35, 3.95), (mx + 1.5, my + 0.4, 4.75)], [0.09, 0.07], GPLANK_D, n=6); k.tube([(mx - 0.55, my - 0.3, 4.0), (mx - 0.55, my - 0.3, 3.55)], 0.03, GROPE, n=3); k.shark(mx - 0.55, my - 0.3, 1.35, 1.95, 25)
    for e in ((X - 1.75, F - 2.7, 3.6), (X - 0.4, F - 1.2, 3.35), (X - 1.6, Y + 0.4, 4.4)): k.tube([(mx, my, 5.5), e], 0.03, GROPE, n=3)
    for i in range(4): a, b = Vector((mx, my, 5.5)), Vector((X - 1.75, F - 2.7, 3.6)); c = Vector((X - 0.4, F - 1.2, 3.35)); t = 0.4 + 0.15 * i; k.tube([a.lerp(b, t), a.lerp(c, t)], 0.022, GROPE, n=3)
    k.barrel(X + 2.1, F - 1.55, 0.36); k.barrel(X + 2.75, F - 1.2, 0.34); k.crate(-3.3, -1.75, 0.6, 14); return k

def warehouse():
    """The warehouse (Bootybay_Warehouse; the bank): a plastered house on a rough sand foot, its walls pinched in at the waist and flaring to a low humped tiled
    roof, pilasters, dark little windows and beam ends high up."""
    k = Bay('lm_pt_bbware', 1303, SCORCHED); Y = 0.7; prof = [(3.1, 2.45, 0.0), (2.75, 2.1, 0.55), (2.5, 1.85, 1.5), (2.75, 2.05, 2.9)]; v = [(sx * w, Y + sy * d, z) for w, d, z in prof for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; f = [[i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j] for i in range(3) for j in range(4)]; k.mesh(v, f + [[3, 2, 1, 0], [12, 13, 14, 15]], BAYPLASTER)
    for x, y, r in ((-3.0, -1.5, 0.9), (-1.9, -1.75, 0.6), (3.0, -1.4, 0.85), (2.1, -1.75, 0.55), (-3.2, 0.7, 1.0), (3.2, 0.9, 1.0), (-2.6, 2.7, 1.0), (0, 3.0, 1.0), (2.6, 2.8, 1.0)): k.rock(r, (x, y, 0), scale=(1.1, 0.9, 0.75), paint=SANDROCK, sub=2)
    zz = lambda x, y: 3.95 - 0.5 * (x / 3.1) ** 2 - 0.55 * abs((y - Y) / 2.4) ** 1.6; n, r_ = 16, 6
    k.mesh([(x, y, zz(x, y) - 0.12) for y in (Y - 2.35, Y - 1.2, Y, Y + 1.2, Y + 2.35) for x in (-3.05, -1.5, 0, 1.5, 3.05)] + [(x, y, 2.86) for y in (Y - 2.2, Y + 2.2) for x in (-2.9, 2.9)], [[j * 5 + i, j * 5 + i + 1, j * 5 + 6 + i, j * 5 + 5 + i] for j in range(4) for i in range(4)], BAYTILE_R.ridge)
    k.mesh([(x, y, zz(x, y) - 0.14) for y in (Y - 2.12, Y + 2.12) for x in (-2.8, -1.4, 0, 1.4, 2.8)] + [(x, y, 2.86) for y in (Y - 2.12, Y + 2.12) for x in (-2.8, 2.8)] + [(x, Y, zz(x, Y) - 0.14) for x in (-2.8, 2.8)], [[10, 11, 4, 3, 2, 1, 0], [13, 12, 5, 6, 7, 8, 9], [12, 10, 0, 14, 5], [11, 13, 9, 15, 4]], BAYPLASTER)  # (its gables, up under the tiles)
    for j in range(r_ * 2):
        for i in range(n):
            x = -3.1 + 6.2 * (i + 0.5) / n; y = Y - 2.4 + 4.8 * (j + 0.5) / (r_ * 2); L = 0.24; w = 0.2; e = 0.02; sl = math.degrees(math.atan2(zz(x, y + e) - zz(x, y - e), 2 * e)); tl = -math.degrees(math.atan2(zz(x + e, y) - zz(x - e, y), 2 * e)); m = k.mark(); k.mesh([(-w, -L, 0), (-w * 0.55, -L, 0.13), (w * 0.55, -L, 0.13), (w, -L, 0), (-w, L, 0), (-w * 0.5, L, 0.1), (w * 0.5, L, 0.1), (w, L, 0)], [[0, 1, 2, 3], [1, 0, 4, 5], [2, 1, 5, 6], [3, 2, 6, 7], [7, 6, 5, 4]], k.r.choice([BAYTILE_R.rows[0], BAYTILE_R.rows[0], BAYTILE_R.rows[1]])); k.group(m, rot=(sl, tl, 0)); k.group(m, loc=(x, y, zz(x, y) - 0.03))
    F = lambda z: Y - (1.85 + (0.2 * (z - 1.5) / 1.4 if z > 1.5 else 0.25 * (1.5 - z) / 0.95)); k.eaves(-2.85, 2.85, F(2.8) - 0.12, 2.72, 7)
    for x in (-2.35, -0.95, 0.95, 2.35): k.tube([(x * 1.08, F(0.6) - 0.02, 0.5), (x, F(1.5) - 0.04, 1.5), (x * 1.08, F(2.7) - 0.04, 2.75)], [0.26, 0.2, 0.24], BAYPLASTER_D, n=4)
    k.archway(F(0.8) - 0.18, 1.15, 1.65, SAND_C); k.box((1.9, 0.9, 0.14), (0, F(0.5) - 0.75, 0), paint=BAYPLASTER_D); [k.bossed_window(x, F(1.6) - 0.1, 1.45, 0.42, 0.55, PANE_Y) for x in (-1.65, 1.65)]
    for x, z in ((-2.0, 2.4), (-0.6, 2.42), (0.65, 2.4), (2.05, 2.42)): k.tube([(x, F(z) + 0.2, z - 0.05), (x, F(z) - 0.42, z + 0.02)], 0.15, GPOST_TIMBER, n=8); k.tube([(x, F(z) - 0.2, z), (x, F(z) - 0.3, z + 0.01)], 0.18, GROPE, n=8)
    k.box((0.95, 0.1, 0.6), (0, F(2.0) - 0.16, 1.92), paint=GPLANK); [k.box((0.13, 0.14, 0.68), (s * 0.48, F(2.0) - 0.18, 1.88), paint=GSTEEL) for s in (-1, 1)]; k.box((0.46, 0.08, 0.24), (0, F(2.0) - 0.24, 2.04), paint=GBRASS); k.box((0.46, 0.1, 0.1), (0, F(2.0) - 0.24, 2.28), paint=GBRASS)
    B = lambda z: 2 * Y - F(z); m = k.mark(); [k.tube([(x * 1.08, F(0.6) - 0.02, 0.5), (x, F(1.5) - 0.04, 1.5), (x * 1.08, F(2.7) - 0.04, 2.75)], [0.26, 0.2, 0.24], BAYPLASTER_D, n=4) for x in (-2.35, 0, 2.35)]; k.eaves(-2.85, 2.85, F(2.8) - 0.12, 2.72, 7); [k.bossed_window(x, F(1.6) - 0.1, 1.5, 0.5, 0.55, PANE_Y) for x in (-1.2, 1.2)]; k.barebrick(0.55, F(0.7) - 0.04, 0.75, 0.5); k.barebrick(-1.9, F(2.3) - 0.04, 2.15, 0.36); k.group(m, loc=(0, -Y, 0)); k.group(m, rot=(0, 0, 180)); k.group(m, loc=(0, Y, 0))
    [k.bossed_window(s * 2.68, Y, 1.5, 0.5, 0.55, PANE_Y, turn=s * 90) for s in (-1, 1)]; [k.barebrick(s * 2.62, Y - 1.1, 1.9, 0.4, turn=s * 90) for s in (-1, 1)]
    k.barebrick(1.9, F(0.7) - 0.02, 0.65, 0.42); k.crate(-1.5, F(0) - 0.85, 0.8, 8); k.crate(-2.2, F(0) - 1.0, 0.6, -10); k.barrel(1.5, F(0) - 0.85, 0.38); k.barrel(2.15, F(0) - 1.05, 0.34); return k

def bayhouse(n): k = Bay(f'lm_pt_bbhouse{n}', 1303 + n, SCORCHED); (k.house1 if n == 1 else k.house2)((0, 0.2)); (k.barrel(1.95, -2.1, 0.34), k.crate(-2.1, -2.05, 0.55, 10)) if n == 1 else (k.barrel(-2.15, -2.1, 0.34), k.crate(1.95, -2.35, 0.6, -14)); k.roped(2.5, -1.4, 1.0, 0.2) if n == 1 else k.roped(2.6, -1.3, 1.1, 0.2); return k
def baystall():
    """The market: a boarded pitch between roped piles, two small red tiled hoods over it."""
    k = Bay('lm_pt_bbstall', 1306, SCORCHED); k.deck(-1.9, 1.9, -1.1, 1.1, 0.24); [k.roped(x, y, h, 0.18, (l, 0), bands=(0.35, 0.8)) for x, y, h, l in ((-1.8, -1.0, 2.4, -0.1), (1.8, -1.0, 2.35, 0.12), (-1.8, 1.05, 2.9, -0.05), (1.8, 1.05, 2.9, 0.05))]; m = k.mark(); pt = k.swayroof(2.4, 3.6, 2.45, 0.75, prow=0.45, sag=0.3, over=0.35, rows=4); k.group(m, rot=(0, 0, 90)); k.redawning(0, -1.1, 2.35, 3.2, 0.5, drop=0.3) if False else None
    [k.box((0.5, 0.55, 0.78), (x, -0.6, 0.24), paint=GPLANK_D) for x in (-1.1, 1.1)]; [k.box((3.1, 0.24, 0.09), (0, -0.85 + 0.27 * i, 1.0), paint=GPLANK if i % 2 else HULLPLANK) for i in range(3)]; [k.fin([(x, -0.6, 1.14), (x + 0.3, -0.62, 1.2), (x + 0.62, -0.6, 1.15)], [0.12, 0.24, 0.05], [0.12] * 3, SHARKHIDE if i % 2 else SHARKBELLY, side=(0, 1, 0)) for i, x in enumerate((-1.2, -0.45))]; k.pots([(0.6, -0.55, 0.14)]); k.box((0.4, 0.3, 0.22), (1.15, -0.6, 1.09), rot=(0, 0, 12), paint=GBRASS); k.crate(-1.1, 0.6, 0.66, 8); k.barrel(0.9, 0.6, 0.34); k.barrel(2.4, 0.3, 0.34); return k
def sharkrack():
    """What stands on Booty Bay's front: the gibbet with the day's shark on it, roped piles, crates."""
    k = Bay('lm_pt_bbshark', 1307, SCORCHED); k.deck(-1.3, 1.3, -0.75, 0.75, 0.22, 'y'); k.roped(-1.0, 0.2, 3.6, 0.2, (0.1, 0), bands=(0.25, 0.6)); k.tube([(-1.1, 0.2, 3.25), (0.2, 0.15, 3.5), (0.95, 0.1, 3.4)], [0.12, 0.11, 0.08], GPLANK_D, n=6); k.tube([(-0.95, 0.2, 2.4), (-0.25, 0.18, 3.35)], 0.08, GPLANK_D, n=5); k.tube([(0.65, 0.1, 3.4), (0.65, 0.1, 3.0)], 0.03, GROPE, n=3); k.shark(0.65, 0.1, 0.65, 2.05, -20); k.crate(-0.4, 0.75, 0.6, 12); k.barrel(-1.35, -0.75, 0.34); k.roped(1.35, 0.75, 1.1, 0.22, (0.08, 0)); return k
def pile():
    k = Bay('lm_pt_bbpile', 1308, SCORCHED); k.roped(0, 0, 1.9, 0.26, (0.08, 0.0), bands=(0.35, 0.78)); k.tube([(0.1, -0.2, 1.55), (0.45, -0.35, 1.75), (0.62, -0.4, 1.7)], 0.05, GPLANK_D, n=5); k.box((0.24, 0.24, 0.3), (0.6, -0.4, 1.2), paint=GSPOT); k.box((0.32, 0.32, 0.06), (0.6, -0.4, 1.15), paint=GSTEEL_D); k.cyl(0.24, 0.04, 0.18, (0.6, -0.4, 1.5), n=4, rot=(0, 0, 45), paint=GSTEEL_D); return k
def baygoods():
    k = Bay('lm_pt_bbgoods', 1309, SCORCHED); k.crate(-0.45, 0.2, 0.9, 5); k.crate(0.5, 0.35, 0.72, -10); m = k.mark(); k.crate(0, 0, 0.55, 20); k.group(m, loc=(-0.4, 0.25, 0.92)); k.barrel(0.3, -0.5, 0.34); k.barrel(0.95, -0.35, 0.34); m = k.mark(); [k.tube([(math.cos(a) * 0.3, math.sin(a) * 0.3, 0.06 + 0.09 * j) for a in [i / 10 * math.tau for i in range(11)]], 0.06, GROPE, n=4) for j in range(3)]; k.group(m, loc=(-0.7, -0.6, 0)); return k

# ---- the smaller places ----
def ratchet():
    """Ratchet: its laboratory and the Broken Keel Tavern on the shelf above, the thatched hut and a boarded house below them, a water tower between, tents and
    casks on the sand, and the end of its pier on roped piles."""
    k = Bay('lm_pl_ratchet', 924, SCORCHED); k.lab((-3.9, 3.9), 0.98, 10); k.keel((3.3, 4.2), -8); k.thatchhut((-4.9, -2.1), 1.75, 24); k.house2((4.9, -1.5), -22, 0.86); k.awning(1.0, -0.4, 1.8, 1.5, 1.95, CLOTH_R, 12); k.crate(0.9, 0.0, 0.6, 14); k.oil(-1.4, 0.9, 0.34); k.oil(-1.0, 0.2, 0.34, lie=40)
    k.deck(-0.85, 1.0, -6.4, -2.5, 0.42); [k.box((0.2, 3.9, 0.22), (x, -4.45, 0.08), paint=GPLANK_D) for x in (-0.7, 0.85)]; [k.roped(x, y, 1.45, 0.24, (l, 0), bands=(0.45, 0.8)) for y in (-2.7, -4.4, -6.2) for x, l in ((-1.05, -0.05), (1.2, 0.05))]; [k.box((1.8, 0.4, 0.1), (0.08, -2.35 + 0.3 * i, 0.22 - 0.1 * i), paint=GPLANK) for i in range(2)]; k.crate(0.5, -5.9, 0.55, 14); k.barrel(-0.45, -5.6, 0.3); k.barrel(-2.0, -2.9, 0.36); k.crate(2.3, -3.2, 0.7, -12); return k
def mudsprocket():
    """Mudsprocket: the thatched hut and the laboratory inside a stockade of raking, sharpened logs, a red tent, the tanks that never stop, and drums in the mud."""
    k = Bay('lm_pl_mudsprocket', 927, SCORCHED); k.thatchhut((-3.3, 1.4), 2.0, 14); k.lab((3.0, 2.4), 0.98, -12); L = P('#7a5836', '#96704a', 0.6, 0.35, var='#644628')
    for i in range(44):
        a = math.radians(-62 + 304 * i / 43); x, y = math.cos(a) * 7.0, 0.3 + math.sin(a) * 6.2; h = 1.75 + 0.55 * ((i * 7) % 5) / 4
        l = 0.12 + 0.05 * (i % 3); k.tube([(x, y, 0), (x + math.cos(a) * l * h * 0.6, y + math.sin(a) * l * h * 0.6, h * 0.8), (x + math.cos(a) * l * h * 0.8, y + math.sin(a) * l * h * 0.8, h + 0.35)], [0.27, 0.24, 0.02], L, n=6); k.tube([(x + math.cos(a) * l * h * 0.38, y + math.sin(a) * l * h * 0.38, h * 0.5), (x + math.cos(a) * l * h * 0.43, y + math.sin(a) * l * h * 0.43, h * 0.57)], 0.28, GROPE, n=6) if i % 3 == 0 else None
    k.awning(-0.2, -1.9, 2.1, 1.7, 2.05, CLOTH_R, -8); k.box((1.3, 0.6, 0.7), (-0.2, -1.7, 0), paint=GPLANK); k.box((0.4, 0.3, 0.24), (0.05, -1.7, 0.7), paint=GSTEEL); m = k.mark(); [k.lathe([(0.34, 0), (0.36, 0.1), (0.36, 1.3), (0.26, 1.5), (0.08, 1.56)], (x, 0, 0), 12, GTANK_G) for x in (-0.38, 0.38)]; k.tube([(-0.38, 0, 1.5), (-0.36, 0, 1.85), (0.36, 0, 1.85), (0.38, 0, 1.5)], 0.08, GCOPPER, n=6); [k.ring(0.38, z, 0.07, (x, 0), n=12, paint=GBRASS) for x in (-0.38, 0.38) for z in (0.25, 1.05)]; k.group(m, loc=(4.6, -2.2, 0)); k.oil(-4.6, -2.0, 0.34); k.oil(-4.0, -2.6, 0.34, lie=35); k.crate(2.0, -3.0, 0.6, 18); k.torch(-2.4, -5.0, 1.6); k.torch(2.6, -5.0, 1.6); return k
def steamwheedle():
    """Steamwheedle Port: a clay dome and two fringed huts by the water, a stretch of their thick wall, tents and casks."""
    k = Bay('lm_pl_steamwheedle', 1310, SCORCHED); m = k.mark(); k.dome_a(SAND_C, 2.5, (0, 0)); k.group(m, loc=(-0.6, 2.3, 0)); k.hut_c(SAND_C, 1.5, (-4.3, -0.4), 25); k.hut_c(SAND_C, 1.5, (3.9, 0.3), -25)
    for x, y, a in ((-5.2, 3.0, 62), (4.2, 3.9, -52)): m = k.mark(); k.box((3.6, 0.75, 1.7), (0, 0, 0), paint=SAND_C.wall, taper=0.9, bevel=0.12); [(k.lathe([(0.55, 0), (0.42, 1.4), (0.36, 2.0)], (s * 1.9, 0, 0), 9, SAND_C.wall), k.ring(0.4, 1.95, 0.14, (s * 1.9, 0), n=9, paint=GROPE), k.cyl(0.4, 0.04, 0.45, (s * 1.9, 0, 2.08), n=9, paint=GCOPPER)) for s in (-1, 1)]; k.group(m, rot=(0, 0, a)); k.group(m, loc=(x, y, 0))
    k.awning(0.6, -2.6, 2.0, 1.6, 2.0, CLOTH_B, 6); k.crate(0.4, -2.3, 0.65, 10); k.barrel(1.1, -2.4, 0.34); k.awning(-2.3, -3.0, 1.5, 1.3, 1.8, CLOTH_R, -14); k.crate(2.8, -2.7, 0.6, 18); k.oil(-1.0, -3.4, 0.32, lie=30); return k
def cosmowrench():
    """Cosmowrench: one steel-brimmed hut in a curve of pink clay wall, its plated gate in front, stitched tents and scrap by it."""
    k = Bay('lm_cosmowrench', 607, SCORCHED); M = NETH_C; k.hut_c(M, 2.3, (0, 2.0)); R = 6.6; C = (0, 0.4)
    for i in range(14):
        a = math.radians(-58 + 296 * (i + 0.5) / 14); m = k.mark(); k.box((0.75, 2.55, 1.75), (0, 0, 0), paint=M.wall, taper=0.88, bevel=0.12); k.box((1.05, 2.4, 0.35), (0, 0, 0), paint=M.foot, taper=0.8)
        if i % 3 == 0: k.lathe([(0.62, 0), (0.48, 1.4), (0.4, 2.2)], (0, 1.2, 0), 9, M.wall); k.ring(0.43, 2.1, 0.16, (0, 1.2), n=9, paint=GCOPPER); k.lathe([(0.44, 0), (0.36, 0.2), (0.12, 0.45), (0.02, 0.62)], (0, 1.2, 2.26), 9, GCOPPER)
        k.group(m, rot=(0, 0, math.degrees(a))); k.group(m, loc=(C[0] + math.cos(a) * R, C[1] + math.sin(a) * R * 0.95, 0))
    for s in (-1, 1):
        k.lathe([(0.8, 0), (0.66, 1.8), (0.52, 3.0), (0.2, 3.3)], (s * 2.35, -5.0, 0), 10, M.wall); m = k.mark(); out = [(-0.6, 0), (0.35, 0), (0.5, 0.5), (0.3, 0.85), (0.52, 1.4), (0.3, 1.9), (0.5, 2.4), (0.25, 2.9), (-0.6, 2.9)]; k.prism([(-s * a, b) for a, b in out][::s], -0.1, 0.1, M.cap); [k.box((0.66, 0.3, 0.6), (s * 0.1, 0, z), paint=GCOPPER) for z in (0.3, 1.2, 2.05)]; k.group(m, rot=(0, s * -15, 0)); k.group(m, loc=(s * 1.6, -5.5, 0.1))
    k.tube([(-3.3, -5.0, 3.3), (0, -5.0, 3.22), (3.35, -5.0, 3.36)], [0.22, 0.28, 0.22], GPOST_TIMBER, n=8); [k.tube([(x - 0.1, -5.0, 3.28), (x + 0.1, -5.0, 3.28)], 0.33, GROPE, n=8) for x in (-2.35, 2.35)]
    k.awning(-3.7, -0.9, 2.0, 1.7, 2.0, CLOTH_PINK, 18, GCOPPER); k.crate(-3.7, -0.6, 0.65, 10); k.awning(3.8, -0.7, 1.8, 1.5, 1.9, CLOTH_O, -16); k.oil(3.6, -0.4, 0.34); k.oil(2.9, 0.9, 0.34, GTANK_G); k.oil(-2.5, -2.6, 0.34, lie=40); k.cog(2.6, -2.7, 0.5, 0.5, 0.14, face=20); k.crate(-4.4, 1.4, 0.7, -12); return k
def raceway():
    """The Mirage Raceway (lm_wild.py), with the goblins' thatched hut for their side of it."""
    import lm_wild
    on = lm_wild.racetrack(); k = Bay('lm_raceway', 1311, SCORCHED); k.thatchhut((0, 0), 1.55, 0); k.oil(1.9, -1.5, 0.3); k.cog(-1.7, -1.6, 0.36, 0.36, 0.11, face=-20); k.group(0, rot=(0, 0, 8)); k.group(0, loc=(-6.3, 3.9, 0)); k.parts = on.parts + k.parts; k.lumps |= on.lumps; return k

ALL = {'bbport': port, 'bbsailor': sailor, 'bbware': warehouse, 'bbhouse1': lambda: bayhouse(1), 'bbhouse2': lambda: bayhouse(2), 'bbstall': baystall, 'bbshark': sharkrack, 'bbpile': pile, 'bbgoods': baygoods,
    'ratchet': ratchet, 'mudsprocket': mudsprocket, 'steamwheedle': steamwheedle, 'cosmowrench': cosmowrench, 'raceway': raceway}
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT); print('made', n, flush=True)
