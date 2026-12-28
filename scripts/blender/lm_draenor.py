# Outland's landmarks, rebuilt from WoW's own pictures (Steve 2026-12-24, batch 6, the first half): the draenei's broken walls, the
# Twin Spire, Telhamat, Telredor, the Tomb of Lights, Auchindoun, Halaa, Shattrath, the arakkoa's veils and Terokk's Rest, the
# Broken's hide huts, Zangarmarsh's naga shrines, Coilfang, its pumps and mushrooms, the ogres' domes, Gruul's Lair, the rock blades
# and the two rings. On lm_wild.py's kit; lm_draenor2.py has the rest.
#
#   python scripts/blender/lm_draenor.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_wild
from lm_wild import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
OCHRE = Stone('#805a34', '#6e4c2c', '#8e663e', '#9c744a', '#543a24', '#3a2818'); HIDEHULL = [P('#6c543c', '#8a7050', 0.55, 0.4, var='#5c4632'), P('#5e4a36', '#7a624a', 0.55, 0.4, var='#503e2c'), P('#786046', '#967c5c', 0.55, 0.4, var='#665038')]; TELST = Stone('#6e5a46', '#604e3e', '#7a6650', '#8a745c', '#4a3c30', '#322820'); HIDELIP = P('#94795a', '#b09472', 0.62, 0.3, var='#80674a'); HIDECUT = P('#3a2c20', '#4a3a2c', 0.8, 0.2); INLAY = P('#54506c', '#666280', 0.8, 0.2, var='#484460'); RAGRED = P('#8a2418', '#a83424', 0.75, 0.25)
TURQ = Paint('#2c9c98', top='#64d0c4', dark=0.8, glow=('#1c8c8c', 0.2)); PAVE = P('#8a6a4a', '#a0805c', 0.75, 0.3, var='#765838'); VIOLETS = P('#6a5a98', '#8876b4', 0.7, 0.2, var='#5a4c86'); GILD = P('#a88444', '#c8a45c', 0.75, 0.15)
TOMB = Stone('#444a54', '#3a4048', '#50565e', '#5e666e', '#2e343c', '#22262c'); TOMBF = P('#6a6e72', '#82868a', 0.75, 0.3, var='#5a5e64'); BLUEFIRE = Paint('#3a7ae8', dark=1.0, glow=('#2a62e0', 0.35)); BLUEF2 = Paint('#a8d4ff', dark=1.0, glow=('#6aa8f0', 0.35))
PALEBONE = Stone('#9a958a', '#868278', '#aaa598', '#b8b2a4', '#6a6660', '#4c4844'); SLATEV = P('#4c4c5a', '#60606e', 0.75, 0.25)
MESA = Paint('#74582c', top='#66762c', dark=0.5, blotch=0.35, var='#644a26'); TURF = Paint('#66762c', top='#7e8c38', dark=0.75, blotch=0.4, var='#7a6a3a'); TRUNK = Paint('#46402e', top='#5e583e', dark=0.55, blotch=0.4, var='#3a3626', smooth=True); LEAFT = Paint('#2c4a30', top='#46683e', dark=0.5, blotch=0.4, smooth=True); LEAFN = Paint('#5c6a22', top='#8a9434', dark=0.5, blotch=0.4, smooth=True)
CRIMSON = P('#641c26', '#7e2a34', 0.7, 0.3, var='#521620'); CRIMD = P('#40141c', '#541e28', 0.8, 0.2); PURPLE = Paint('#9a3ae0', dark=1.0, glow=('#8a28d8', 0.35)); RUNE = Paint('#7ad81c', dark=1.0, glow=('#58b80c', 0.22)); STRAW = P('#8a8248', '#a49c5c', 0.7, 0.3)
HIDER = P('#6e3022', '#8a4230', 0.65, 0.4, var='#5a261c'); NAGA = Stone('#94706c', '#82625e', '#a47e78', '#b48e86', '#6c5250', '#4a3836'); SCALE = Roof('#6e6038', '#5e522e', '#a8806e'); CORAL = P('#a47a74', '#c0968c', 0.75, 0.2)
COILM = P('#28382c', '#3e5440', 0.65, 0.3, var='#202e26'); COILK = P('#22262a', '#363c42', 0.7, 0.25); COILB = Paint('#3a86d8', dark=1.0, glow=('#2468c8', 0.3)); MESHB = Paint('#4a7af0', dark=1.0, glow=('#2c58e0', 0.35)); CYAN = Paint('#3cd0c0', dark=1.0, glow=('#20a8a0', 0.3))
CAPV = Paint('#4c4678', top='#6e689c', dark=0.65, blotch=0.35, var='#403a68', smooth=True); CAPB = Paint('#3e5480', top='#5f78a2', dark=0.65, blotch=0.3, smooth=True); CAPR = Paint('#7a2c40', top='#a04458', dark=0.65, blotch=0.3, smooth=True); CAPD = Paint('#322e40', top='#4a4458', dark=0.65, blotch=0.3, smooth=True); SPOT = P('#8e8ab8', '#a8a4cc', 0.9, 0.1); STEMV = Paint('#565070', top='#726c8c', dark=0.6, blotch=0.35, smooth=True)
GILLO = Paint('#d8641c', dark=1.0, glow=('#c84c0c', 0.3)); GILLB = Paint('#3c80e0', dark=1.0, glow=('#2060d0', 0.3)); GILLD = P('#5c4630', '#6e563c', 0.9, 0.2); CAPT = Paint('#77694e', top='#9a8a68', dark=0.6, blotch=0.4, var='#645842', smooth=True); STEMT = Paint('#5e5240', top='#7a6c54', dark=0.6, blotch=0.4, smooth=True)
PODNET = Paint('#38201c', top='#50302a', dark=0.7, blotch=0.35, smooth=True); BLISTER = Paint('#e8861c', dark=1.0, glow=('#d8640c', 0.35)); BLUEROCK = Paint('#4a5670', top='#6c7a94', dark=0.55, blotch=0.35, var='#3e4a62')
OGHIDE = P('#6e6a68', '#8c8784', 0.6, 0.4, var='#5a5654'); OGPALE = P('#a8a29c', '#c4beb6', 0.65, 0.35, var='#928c86'); FUR = P('#a8a198', '#c2bab0', 0.75, 0.15); OGRED = P('#a83c18', '#c4521c', 0.8, 0.2); OGOR = P('#d07c28', '#e0923a', 0.85, 0.15); TEAL = P('#2a5e60', '#387476', 0.85, 0.15)
THORNROCK = Paint('#5c4034', top='#806050', dark=0.5, blotch=0.35, var='#4c342a'); DARKBLADE = Paint('#46302a', top='#64483e', dark=0.5, blotch=0.35, var='#3a2824')

class Out(Wild):
    def lathe(self, prof, at, n, paint, wob=None, turn=0.0):
        """A round thing from its outline, (radius, height) from the foot up; `wob(i, r, z)` shapes its rim."""
        v = [];  L = len(prof)
        for r, z in prof:
            for i in range(n): a = (i + turn) / n * math.tau; q = wob(i, r, z) if wob else (r, z); v.append((at[0] + math.cos(a) * q[0], at[1] + math.sin(a) * q[0], at[2] + q[1]))
        return self.mesh(v, [list(range(n))[::-1], list(range((L - 1) * n, L * n))] + [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(L - 1) for i in range(n)], paint)
    def fin(self, pts, wid, th, paint, side=(1, 0, 0), sharp=False, n=4):
        """A long blade along a line, `wid` across toward `side` and `th` thick at each point (a diamond's section if `sharp`)."""
        q = spline(pts, n); N = len(q); g = lambda a, t: a[min(len(a) - 1, int(t * (len(a) - 1)))] + (a[min(len(a) - 1, int(t * (len(a) - 1)) + 1)] - a[min(len(a) - 1, int(t * (len(a) - 1)))]) * (t * (len(a) - 1) % 1); v = []
        for i, p in enumerate(q):
            t = i / (N - 1); d = (q[min(N - 1, i + 1)] - q[max(0, i - 1)]).normalized(); s = Vector(side); s = (s - d * s.dot(d)).normalized(); u = d.cross(s); w, h = max(0.008, g(wid, t) / 2), max(0.006, g(th, t) / 2)
            v += [p - s * w, p + u * h, p + s * w, p - u * h] if sharp else [p - s * w - u * h, p + s * w - u * h, p + s * w + u * h, p - s * w + u * h]
        self.mesh(v, [[3, 2, 1, 0], [(N - 1) * 4 + a for a in range(4)]] + [[i * 4 + a, i * 4 + (a + 1) % 4, i * 4 + 4 + (a + 1) % 4, i * 4 + 4 + a] for i in range(N - 1) for a in range(4)], paint)
    # ---- the draenei ----
    def dpost(self, x, y, h, turn=0, w=0.8, lean=0):
        """An end-post of their walls: squared, its head cut on a slant, a long violet inlay down its faces."""
        st = self.st; m = self.mark(); self.box((w * 1.35, w * 1.35, 0.35), (0, 0, 0), paint=st.foot); self.prism([(-w / 2, 0.2), (w / 2, 0.2), (w * 0.42, h * 0.9), (-w * 0.1, h), (-w * 0.44, h * 0.8)], -w / 2, w / 2, st.trim)
        self.prism([(-w * 0.2, h * 0.16), (w * 0.2, h * 0.16), (w * 0.2, h * 0.72), (0, h * 0.8), (-w * 0.2, h * 0.66)], -w / 2 - 0.06, w / 2 + 0.06, INLAY); self.box((w * 1.14, w * 1.14, 0.16), (0, 0, h * 0.5), paint=st.tones[1])
        self.group(m, rot=(lean, 0, turn)); self.group(m, loc=(x, y, 0))
    def dwall(self, x, y, L, h, turn=0, broken=0, posts=(1, 1), lean=0):
        """A length of the draenei's wall: a carved face of arrowheads and angled bands over a low curb; `broken` 1 or -1 snaps it off
        jagged toward that end."""
        st = self.st; m = self.mark(); a = L / 2; self.box((L + 0.3, 1.0, 0.32), (0, 0, 0), paint=st.foot)
        top = [(a, h), (-a, h)] if not broken else [(broken * q * a, h * z) for q, z in ((1, 0.28), (0.72, 0.36), (0.5, 0.66), (0.2, 0.6), (-0.05, 0.94), (-0.35, 0.86), (-0.6, 1.0), (-1, 1.0))]
        top = top if (top[0][0] > 0) else top[::-1]; self.prism([(-a, 0.2), (a, 0.2)] + top, -0.27, 0.27, st.tones[0])
        cap = lambda X: h if not broken else h * (0.3 + 0.62 * max(0, min(1, 0.55 - broken * X / a * 0.75)))
        n = max(1, round(L / 1.5)); w = L / n
        for i in range(n):
            X = -a + w * (i + 0.5); H = cap(X + broken * w * 0.3) - 0.1
            if H < 0.8: continue
            for s in (-1, 1):
                Y = s * 0.27; A, B = min(Y, Y + s * 0.09), max(Y, Y + s * 0.09)
                self.prism([(X - w * 0.42, 0.5), (X, 0.5 + H * 0.3), (X + w * 0.42, 0.5), (X + w * 0.42, 0.72), (X, 0.72 + H * 0.36), (X - w * 0.42, 0.72)], A, B, st.trim)  # (an arrowhead,)
                if H > 1.4: self.prism([(X, H * 0.62), (X + w * 0.17, H * 0.76), (X, H * 0.92), (X - w * 0.17, H * 0.76)], A, B, INLAY); [self.prism([(X + q * w * 0.44, H * 0.98), (X + q * w * 0.44, H * 0.6), (X + q * w * 0.3, H * 0.72), (X + q * w * 0.3, H * 0.98)], A, B, st.tones[2]) for q in (-1, 1)]  # (a lozenge and its angled bands.)
        if not broken: self.box((L, 0.74, 0.22), (0, 0, h - 0.04), paint=st.trim); self.box((L, 0.62, 0.14), (0, 0, h * 0.02 + 0.32), paint=st.tones[1])
        for s, p in zip((-1, 1), posts):
            if p: self.dpost(s * (a + 0.2), 0, h * (1.22 if p == 1 else p), 0 if s > 0 else 180)
        self.group(m, rot=(lean, 0, turn)); self.group(m, loc=(x, y, 0))
    def shard(self, x, y, h, w, lean=(0.5, 0), turn=0, cloth=False):
        """A piece of one of their domes, still standing: a broad curved plate bowed over, a rib up its middle."""
        st = self.st; m = self.mark(); X, Y = lean; pts = [(0, 0, -0.1), (-X * 0.12, -Y * 0.12, h * 0.38), (X * 0.2, Y * 0.2, h * 0.75), (X, Y, h)]
        self.fin(pts, [w * 1.0, w * 1.08, w * 0.8, w * 0.22], [0.42, 0.36, 0.3, 0.16], st.tones[0], side=(0, 1, 0) if abs(X) > abs(Y) else (1, 0, 0)); self.fin(pts, [w * 0.24, w * 0.22, w * 0.2, w * 0.1], [0.66, 0.58, 0.46, 0.24], st.trim, side=(0, 1, 0) if abs(X) > abs(Y) else (1, 0, 0))
        q = spline(pts, 4)
        for t in (0.3, 0.62): p = q[int(t * (len(q) - 1))]; self.box((0.62 if abs(X) > abs(Y) else w * 0.98, w * 0.98 if abs(X) > abs(Y) else 0.62, 0.2), p, paint=st.trim)
        if cloth: self.fin([(X * 0.5, -w * 0.1 + Y, h * 0.8), (X * 0.5 + 0.7, -w * 0.4, h * 0.5), (X * 0.5 + 1.2, -w * 0.8, 0.1)], [0.7, 1.1, 1.3], [0.07, 0.07, 0.07], RAGRED, side=(0.4, 1, 0)); self.tube([(X * 0.8 - 0.6, -0.3, h * 0.72), (X * 0.8 + 1.5, -0.6, h * 0.86)], 0.07, st.foot, n=5)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def dspire(self, x, y, h, r, z=0):
        """Their spire: a splayed foot, a long faceted shaft bound twice, a spearhead."""
        st = self.st; at = (x, y, z); self.lathe([(r * 1.9, 0), (r * 1.75, h * 0.05), (r * 1.2, h * 0.13), (r * 0.98, h * 0.2)], at, 6, st.foot); self.lathe([(r * 0.98, h * 0.2), (r * 0.8, h * 0.36), (r * 0.72, h * 0.56)], at, 6, st.tones[0])
        for a, b in ((0.18, 1.1), (0.4, 0.9), (0.56, 0.84)): self.lathe([(r * b, h * a), (r * b * 1.08, h * a + 0.12), (r * b, h * a + 0.3)], at, 6, st.trim)
        self.lathe([(r * 0.68, h * 0.58), (r * 0.5, h * 0.7), (r * 0.46, h * 0.76)], at, 6, st.tones[1]); self.lathe([(r * 0.46, h * 0.76), (r * 0.7, h * 0.82), (r * 0.62, h * 0.88), (0.02, h)], at, 6, st.tones[2])
        for i in range(6): a = (i + 0.5) / 6 * 360; q = self.mark(); self.box((r * 0.34, 0.12, h * 0.26), (0, -r * 0.8, h * 0.25), rot=(-2.5, 0, 0), paint=INLAY); self.group(q, rot=(0, 0, a + 90)); self.group(q, loc=at)
        for i in range(3): a = i / 3 * math.tau - math.pi / 2; self.fin([(x + math.cos(a) * r * 2.3, y + math.sin(a) * r * 2.3, z - 0.1), (x + math.cos(a) * r * 1.6, y + math.sin(a) * r * 1.6, z + h * 0.12), (x + math.cos(a) * r * 1.0, y + math.sin(a) * r * 1.0, z + h * 0.3)], [r * 0.6, r * 0.5, r * 0.2], [0.4, 0.4, 0.2], st.trim, side=(-math.sin(a), math.cos(a), 0))
    def crystal(self, at, way, L, r, paint=TURQ): at, way = Vector(at), Vector(way).normalized(); self.tube([at, at + way * L * 0.72, at + way * L], [r * 0.8, r, 0.02], paint, n=5)
    def egghut(self, x, y, r=1.7, turn=0, gems=3):
        """A draenei's house in the wild: a hull of overlapping brown plates like half a shell, turquoise crystal bursting out at the crown."""
        st = self.st; m = self.mark(); h = r * 1.45; self.lathe([(r * 1.02, -0.1), (r * 1.08, h * 0.25), (r * 0.94, h * 0.55), (r * 0.62, h * 0.82), (r * 0.2, h * 0.96)], (0, 0, 0), 8, HIDEHULL[1])
        for i in range(5):
            a = math.radians(-90 + 36 + 72 * i); c, s = math.cos(a), math.sin(a); self.fin([(c * r * 1.14, s * r * 1.14, -0.1), (c * r * 1.2, s * r * 1.2, h * 0.32), (c * r * 0.95, s * r * 0.95, h * 0.72), (c * r * 0.36, s * r * 0.36, h * (1.04 + 0.05 * (i % 2)))], [r * 0.95, r * 1.1, r * 0.8, r * 0.22], [0.3, 0.3, 0.26, 0.14], HIDEHULL[i % 3], side=(-s, c, 0))
            # (Each plate carved as WoW's are: a pale worn lip down both edges, and bands cut across it, dark under light.)
            mid = spline([(c * r * 1.14, s * r * 1.14, -0.1), (c * r * 1.2, s * r * 1.2, h * 0.32), (c * r * 0.95, s * r * 0.95, h * 0.72), (c * r * 0.36, s * r * 0.36, h * (1.04 + 0.05 * (i % 2)))], 6); M = len(mid) - 1
            up = lambda t, w, o: tuple(Vector(mid[round(t * M)]) + Vector((c * o - s * w, s * o + c * w, o * t)))
            W = lambda t: r * (0.475 + 0.09 * math.sin(min(1, t * 1.5) * math.pi) - 0.35 * t ** 3)
            for e in (-1, 1): self.tube([up(t, e * W(t) * 0.97, 0.14) for t in (0.05, 0.22, 0.4, 0.6, 0.78, 0.95)], [r * 0.07, r * 0.07, r * 0.065, r * 0.06, r * 0.05, r * 0.03], HIDELIP, n=5)
            for t in (0.28, 0.5, 0.72): [self.tube([up(t + g + d, x * W(t) * 0.95, 0.15) for x, g in ((-1, 0.11), (-0.5, 0.0), (0, -0.05), (0.5, 0.0), (1, 0.11))], r * q, p, n=4) for d, q, p in ((0.055, 0.05, HIDELIP), (0, 0.045, HIDECUT))]
        self.prism([(-r * 0.36, 0), (r * 0.36, 0), (r * 0.42, h * 0.36), (0, h * 0.56), (-r * 0.42, h * 0.36)], -r * 1.2, -r * 0.6, VOID)
        for s in (-1, 1): self.fin([(s * r * 0.52, -r * 1.2, 0), (s * r * 0.54, -r * 1.24, h * 0.36), (0, -r * 1.16, h * 0.64)], [0.3, 0.32, 0.2], [0.4, 0.4, 0.3], st.trim)
        for i in range(gems): a = 0.6 + i * 2.2; self.crystal((math.cos(a) * r * 0.25, math.sin(a) * r * 0.25, h * 0.78), (math.cos(a) * 0.45, math.sin(a) * 0.35, 1), r * (0.95 - 0.13 * i), r * 0.17)
        self.crystal((r * 0.95, -r * 0.5, h * 0.3), (0.7, -0.4, 0.8), r * 0.5, r * 0.12); self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def stair(self, x, y, w, n, rise=0.2, run=0.36, z=0):
        for i in range(n): self.box((w, run + 0.05, z + rise * (n - i)), (x, y - run * (i + 0.5), 0), paint=self.st.tones[i % 2])
        for s in (-1, 1): self.fin([(x + s * (w / 2 + 0.2), y + 0.1, z + rise * n + 0.25), (x + s * (w / 2 + 0.2), y - run * n * 0.5, z + rise * n * 0.5 + 0.3), (x + s * (w / 2 + 0.2), y - run * n - 0.2, 0.2)], [0.42] * 3, [0.6] * 3, self.st.trim)
    def shroomtree(self, x, y, h, r, cap=CAPV, gill=GILLO, stem=STEMV, spots=8, tilt=(0, 0), thin=1.0):
        """One of the marsh's great mushrooms: a stem flared at its foot and under its cap, a wide thin cap turned down at its rim,
        lit gills raying out beneath, pale spots over the top."""
        q = r * 0.2 * thin; self.lathe([(q * 2.1, -0.1), (q * 1.4, h * 0.07), (q * 1.02, h * 0.22), (q * 0.86, h * 0.5), (q * 1.0, h * 0.76), (q * 1.6, h * 0.9), (q * 2.3, h * 0.98)], (x, y, 0), 14, stem); m = self.mark(); n = 24
        under = [(q * 2.0, -r * 0.12), (r * 0.6, 0.0), (r * 0.95, r * 0.03)]; self.lathe(under, (0, 0, 0), n, gill); wave = lambda i, a, z: (a * (1 + 0.025 * math.sin(i * 1.9)), z + 0.02 * r * math.sin(i * 0.9)); self.lathe([(r * 0.93, r * 0.02), (r * 1.0, -r * 0.03), (r * 1.02, r * 0.05), (r * 0.88, r * 0.17), (r * 0.62, r * 0.28), (r * 0.32, r * 0.35), (r * 0.08, r * 0.37)], (0, 0, 0), n, cap, wob=wave)
        for i in range(16): a = i / 16 * math.tau; self.tube([(math.cos(a) * q * 2.0, math.sin(a) * q * 2.0, -r * 0.13), (math.cos(a) * r * 0.6, math.sin(a) * r * 0.6, -r * 0.012), (math.cos(a) * r * 0.95, math.sin(a) * r * 0.95, r * 0.015)], [r * 0.018, r * 0.024, r * 0.016], stem, n=4)
        for i in range(spots): a = i * 2.4; d = 0.25 + 0.6 * ((i * 0.618) % 1); z = 0.355 - 0.02 * d - 0.24 * d ** 2.6; self.ball(r * (0.05 + 0.03 * (i % 3)), (math.cos(a) * r * d, math.sin(a) * r * d, r * z), scale=(1.2, 1.2, 0.3), paint=SPOT, sub=1)
        self.group(m, rot=(tilt[0], tilt[1], 0)); self.group(m, loc=(x, y, h))
    def podshroom(self, x, y, s=0.6, cap=CAPV, gill=GILLO):
        """The small ones: a fat round cap with two lit slits like eyes."""
        self.cyl(s * 0.4, s * 0.28, s * 0.9, (x, y, 0), n=8, paint=STEMV); self.ball(s, (x, y, s * 1.15), scale=(1, 1, 0.72), paint=cap, sub=2)
        for q in (-1, 1): self.ball(s * 0.3, (x + q * s * 0.38, y - s * 0.78, s * 0.98), scale=(1.1, 0.5, 0.62), rot=(0, q * 18, 0), paint=gill, sub=1)
    # ---- the ogres ----
    def blade(self, x, y, h, r, lean=(0, 0), paint=THORNROCK, bumps=2):
        """One of the Blade's Edge's rock spikes, a thorn as tall as a tree, smaller ones out of its foot."""
        a, b = lean; m = math.hypot(a, b) or 1; side = (-b / m, a / m, 0) if (a or b) else (1, 0, 0); self.fin([(x, y, -0.3), (x + a * 0.12, y + b * 0.12, h * 0.3), (x + a * 0.45, y + b * 0.45, h * 0.66), (x + a, y + b, h)], [r * 2.0, r * 1.7, r * 0.9, 0.02], [r * 1.7, r * 1.35, r * 0.7, 0.02], paint, side=side, sharp=True)
        for i in range(bumps): t = i * 2.5 + x; q = 0.36 + 0.12 * (i % 2); c, s = math.cos(t), math.sin(t); self.fin([(x + c * r * 0.6, y + s * r * 0.6, -0.2), (x + c * r * 1.2, y + s * r * 1.2, h * q * 0.55), (x + c * r * 2.0, y + s * r * 2.0, h * q)], [r * 1.0, r * 0.7, 0.02], [r * 0.9, r * 0.55, 0.02], paint, side=(-s, c, 0), sharp=True)
    def ogredome(self, x, y, r=2.2, turn=0, tusks=4, tiers=1):
        """The Bladespire's hut: hides heaped in folds, a band painted red and orange with teal diamonds, white fur along every hem, a
        ring of tusks standing out of its crown."""
        m = self.mark(); n = 26; fold = lambda i, a, z: (a * (1 + 0.05 * math.sin(i * 2.1) + 0.03 * math.sin(i * 0.9)), z + 0.05 * math.sin(i * 1.7)); z = 0.0; R = r
        for t in range(tiers):
            h = R * 0.46; self.lathe([(R * 0.98, z), (R * 1.02, z + h * 0.4), (R * 0.96, z + h)], (0, 0, 0), n, OGPALE, wob=fold); self.lathe([(R * 1.04, z + h * 0.42), (R * 1.1, z + h * 0.5), (R * 1.0, z + h * 0.72)], (0, 0, 0), n, OGHIDE, wob=fold)
            b0, b1 = z + h * 0.95, z + h * 1.75; self.lathe([(R * 1.0, b0), (R * 1.1, b0 + 0.04), (R * 0.94, b1), (R * 0.8, b1)], (0, 0, 0), 18, OGRED)
            for i in range(18):
                a = (i + 0.5) / 18 * 360; q = self.mark(); f = -R * 1.02 * math.cos(math.pi / 18); H = b1 - b0; w = R * 0.32
                self.prism([(-w / 2, 0.05), (0, H * 0.42), (w / 2, 0.05), (w / 2, H * 0.3), (0, H * 0.7), (-w / 2, H * 0.3)], f - 0.02, f + 0.1, OGOR); self.prism([(0, H * 0.72), (w * 0.22, H * 0.86), (0, H * 1.0), (-w * 0.22, H * 0.86)], f + 0.02, f + 0.14, TEAL); self.group(q, rot=(-9, 0, 0)); self.group(q, rot=(0, 0, a + 90)); self.group(q, loc=(0, 0, b0))
            for zz, q in ((b0, 1.12), (b1, 0.96)):
                self.lathe([(R * q * 0.92, zz + 0.1), (R * q * 1.05, zz - 0.02), (R * q * 1.03, zz + 0.16), (R * q * 0.9, zz + 0.24)], (0, 0, 0), 28, FUR, wob=lambda i, a, w, q=q: (a * (1 + 0.03 * (i % 2)), w - (0.16 if i % 2 and w < zz + 0.05 else 0)))
            top = R * 0.62; self.lathe([(R * 0.95, b1 + 0.1), (R * 0.88, b1 + top * 0.35), (R * 0.62, b1 + top * 0.78), (R * 0.2, b1 + top)], (0, 0, 0), n, OGHIDE, wob=fold); [self.lathe([(R * c, b1 + top * d - 0.05), (R * (c + 0.05), b1 + top * d), (R * (c - 0.07), b1 + top * d + 0.14)], (0, 0, 0), n, OGPALE, wob=fold) for c, d in ((0.86, 0.38), (0.64, 0.72))]
            if t == tiers - 1:
                for i in range(tusks): a = (i + 0.5) / tusks * math.tau; c, s = math.cos(a), math.sin(a); self.tube(spline([(c * R * 0.72, s * R * 0.72, b1 + top * 0.4), (c * R * 0.86, s * R * 0.86, b1 + top * 0.4 + R * 0.4), (c * R * 0.62, s * R * 0.62, b1 + top * 0.4 + R * 0.95)], 3), [0.13 * R, 0.13 * R, 0.12 * R, 0.1 * R, 0.07 * R, 0.04 * R, 0.01], TUSK, n=7); self.ring(R * 0.17, b1 + top * 0.45, 0.16, (c * R * 0.74, s * R * 0.74), n=8, paint=FUR)
            z = b1 + top * 0.55; R *= 0.55
        h = r * 0.46; self.prism([(-r * 0.34, 0), (r * 0.34, 0), (r * 0.36, h * 1.2), (0, h * 1.55), (-r * 0.36, h * 1.2)], -r * 1.12, -r * 0.5, VOID)
        for s in (-1, 1): self.tube(spline([(s * r * 0.44, -r * 1.12, 0), (s * r * 0.5, -r * 1.2, h * 1.0), (s * r * 0.06, -r * 1.18, h * 1.8)], 3), [0.12 * r, 0.12 * r, 0.11 * r, 0.1 * r, 0.08 * r, 0.05 * r, 0.02], TUSK, n=7)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def ogrepost(self, x, y, h=3.4, turn=0):
        """Their gatepost: a square tower of white fur hung with red cloth, spiked at the head, a horned board atop."""
        m = self.mark(); self.box((1.0, 1.0, h * 0.72), (0, 0, 0), paint=OGPALE, taper=0.78, jitter=0.05); self.box((0.5, 1.1, h * 0.6), (0, 0, 0.1), paint=OGHIDE, taper=0.8); self.prism([(-0.36, h * 0.7), (0.36, h * 0.7), (0.36, h * 0.36), (0, h * 0.24), (-0.36, h * 0.36)], -0.56, -0.44, OGRED); self.prism([(0, h * 0.62), (0.18, h * 0.52), (0, h * 0.42), (-0.18, h * 0.52)], -0.6, -0.5, OGOR)
        self.box((1.4, 1.4, 0.26), (0, 0, h * 0.72), paint=FUR); [self.tube([(s * 0.55, q * 0.55, h * 0.74), (s * 0.85, q * 0.85, h * 0.8), (s * 0.95, q * 0.95, h * 0.95)], [0.12, 0.09, 0.01], TUSK, n=5) for s in (-1, 1) for q in (-1, 1)]; self.cyl(0.14, 0.11, h * 0.34, (0, 0, h * 0.74), n=6, paint=POST); self.box((0.8, 0.14, 0.24), (0, 0, h), rot=(0, 12, 0), paint=TIMBER_D); self.skull(0, -0.1, h * 0.98, 0.22)
        self.box((2.0, 0.24, 0.3), (0.6, -0.72, h * 0.3), rot=(0, -28, 0), paint=TIMBER); self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    # ---- the arakkoa ----
    def ragroof(self, r, z, h, at=(0, 0), layers=2, gems=5):
        """A round roof of crimson rags in layers, their hems torn, purple lamps hung below."""
        for l in range(layers):
            q = 1 - 0.36 * l; self.lathe([(r * q * 0.9, -0.12), (r * q, -0.02), (r * q * 0.62, h * 0.4), (r * q * 0.22, h * 0.72)], (*at, z + h * 0.42 * l), 22, CRIMSON if l % 2 == 0 else CRIMD, wob=lambda i, a, w: (a * (1.06 if i % 2 else 0.95) if w < 0.1 else a, w - (0.42 if i % 2 else 0.05) * (w < 0.0) - 0.16 * (i % 3 == 0) * (w < 0.0)))
        for i in range(8): a = i / 8 * math.tau; self.tube([(at[0] + math.cos(a) * r * 1.02, at[1] + math.sin(a) * r * 1.02, z + 0.1), (at[0] + math.cos(a) * r * 0.55, at[1] + math.sin(a) * r * 0.55, z + h * 0.5), (at[0], at[1], z + h * (1.0 + 0.1 * layers))], 0.055, TWIG, n=4)
        for i in range(gems): a = -math.pi / 2 + (i - (gems - 1) / 2) * 0.55; X, Y = at[0] + math.cos(a) * r * 1.0, at[1] + math.sin(a) * r * 1.0; self.tube([(X, Y, z), (X, Y, z - 0.55)], 0.025, TWIG, n=4); self.ball(0.14, (X, Y, z - 0.66), scale=(0.8, 0.8, 1.3), paint=PURPLE, sub=1)
    def aerie(self, x, y, h, r, z, lamps=5):
        """A tree the arakkoa live in: a vast trunk, a hoop of woven twigs slung round it, and over that their ragged house."""
        self.lathe([(r * 2.0, -0.2), (r * 1.35, h * 0.08), (r * 1.05, h * 0.2), (r * 0.92, h * 0.5), (r * 0.8, h * 0.8), (r * 0.62, h)], (x, y, 0), 13, TRUNK, wob=lambda i, a, w: (a * (1 + 0.16 * math.sin(i * 2.4) * (1.4 if w < h * 0.12 else 0.5)), w))
        for i in range(5): a = i / 5 * math.tau + x; self.tube([(x + math.cos(a) * r * 1.2, y + math.sin(a) * r * 1.2, 0.8), (x + math.cos(a) * r * 2.0, y + math.sin(a) * r * 2.0, 0.25), (x + math.cos(a) * r * 2.7, y + math.sin(a) * r * 2.7, -0.15)], [r * 0.34, r * 0.24, 0.05], TRUNK, n=6)
        R = r * 2.35
        for j, q in enumerate((1.0, 1.08, 0.92)):
            for i in range(9): a = (i + j * 0.33) / 9 * math.tau; b = a + 0.85; self.tube([(x + math.cos(a) * R * q, y + math.sin(a) * R * q, z + 0.1 * j), (x + math.cos((a + b) / 2) * R * q * 1.05, y + math.sin((a + b) / 2) * R * q * 1.05, z + 0.14 - 0.1 * j), (x + math.cos(b) * R * q, y + math.sin(b) * R * q, z + 0.08)], 0.07, TWIG if i % 2 else BRIAR, n=4)
        for i in range(12): a = i / 12 * math.tau; self.tube([(x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8, z - 0.5), (x + math.cos(a) * R * 1.05, y + math.sin(a) * R * 1.05, z + 0.05)], 0.06, BRIAR, n=4)
        self.lathe([(r * 1.5, z), (r * 1.62, z + 0.5), (r * 1.5, z + 1.15)], (x, y, 0), 12, STRAW); self.prism([(x + a, z + 0.08 + b) for a, b in ((-0.32, 0), (0.32, 0), (0.32, 0.7), (0, 0.95), (-0.32, 0.7))], y - r * 1.72, y - r, VOID)
        self.ragroof(R * 0.92, z + 1.25, r * 1.5, (x, y), 2, lamps)
    def longbanner(self, x, y, z0, z1, w=0.8): self.prism([(x - w / 2, z1), (x + w / 2, z1), (x + w * 0.46, z0 + 0.3), (x + w * 0.2, z0), (x, z0 + 0.35), (x - w * 0.24, z0 - 0.1), (x - w * 0.48, z0 + 0.25)], y - 0.05, y + 0.05, CRIMSON); [self.prism([(x, zz), (x + w * 0.24, zz + 0.3), (x + w * 0.08, zz + 0.34), (x, zz + 0.62), (x - w * 0.08, zz + 0.34), (x - w * 0.24, zz + 0.3)], y - 0.08, y, OGRED) for zz in (z0 + (z1 - z0) * q for q in (0.3, 0.6))]; self.box((w * 1.3, 0.12, 0.12), (x, y, z1), paint=TWIG)

def ruin():
    """The draenei's broken towns (Sha'naar, Tuurem, Farahlon): lengths of carved ochre wall snapped off along the road, shards of domes."""
    k = Out('lm_draenei_broken', 161, OCHRE)
    k.dwall(-4.7, -1.8, 3.6, 2.5, 24, broken=1, posts=(1, 0)); k.dwall(4.9, -2.4, 3.2, 2.2, -20, broken=-1, posts=(0, 1)); k.dwall(-1.2, 5.0, 3.6, 2.7, 6, broken=1, posts=(1, 0)); k.dwall(5.2, 3.0, 2.8, 2.4, -58, broken=1, posts=(1, 0))
    k.shard(-4.8, 2.8, 5.2, 2.2, (1.7, 0), 10, cloth=True); k.shard(-2.9, 3.4, 3.4, 1.5, (-0.8, 0), -14); k.shard(1.9, 2.6, 4.6, 2.0, (1.3, 0), -30); k.shard(3.4, 5.2, 5.8, 2.3, (-1.6, 0), 8, cloth=True); k.shard(-6.6, 0.8, 2.4, 1.3, (-0.7, 0), 40)
    k.path([(0.2, -6.4), (0.4, -3.0), (-0.4, 0.4), (0.2, 3.6)], 2.6)
    for x, y, s, t in ((1.9, -3.8, 0.7, 20), (-2.2, -4.6, 0.55, 50), (3.0, -0.4, 0.6, 70), (-1.8, 0.9, 0.5, 10)): k.box((s * 1.6, s, s * 0.6), (x, y, -0.05), rot=(k.r.uniform(-14, 14), k.r.uniform(-14, 14), t), paint=k.st.tones[int(x) % 3])
    k.fin([(2.2, -5.4, 0.15), (3.2, -5.6, 0.32), (4.4, -5.5, 0.1)], [0.7, 1.0, 0.3], [0.25, 0.3, 0.15], k.st.tones[2], side=(0, 1, 0.2)); return k

def twinspire():
    """The Twin Spire Ruins: a round court walled with carved parapets, stairs up to it, one long spire at the back of it, one snapped."""
    k = Out('lm_twin_spire', 162, OCHRE); k.cyl(6.4, 6.2, 0.9, (0, 0.8, 0), n=20, paint=k.st.foot); k.cyl(6.0, 6.0, 0.08, (0, 0.8, 0.88), n=20, paint=PAVE)
    for i in range(10):
        a = -90 + 36 * i
        if i == 0: continue
        t = math.radians(a); m = k.mark(); k.dwall(0, 0, 2.7, 1.5, a + 90, broken=(1 if i in (3, 7) else 0), posts=(1.35, 0)); k.group(m, loc=(math.cos(t) * 5.8, 0.8 + math.sin(t) * 5.8, 0.75))
    k.stair(0, -5.2, 2.6, 4, 0.22, 0.36); k.dpost(-1.75, -5.0, 2.7); k.dpost(1.75, -5.0, 2.7, 180)
    k.dspire(-1.6, 3.4, 10.4, 1.05, 0.85); m = k.mark(); k.lathe([(2.0, 0), (1.8, 0.5), (1.2, 1.3), (1.0, 2.6), (0.7, 3.2)], (0, 0, 0), 6, k.st.tones[1]); k.lathe([(1.1, 1.9), (1.2, 2.05), (1.1, 2.2)], (0, 0, 0), 6, k.st.trim); k.group(m, loc=(2.8, 2.6, 0.85))
    m = k.mark(); k.lathe([(0.9, 0), (0.75, 2.2), (0.55, 3.6), (0.8, 4.0), (0.02, 5.4)], (0, 0, 0), 6, k.st.tones[2]); k.group(m, rot=(0, 86, -28)); k.group(m, loc=(2.0, -0.6, 1.5))
    k.podshroom(-3.2, -0.4, 0.6); k.podshroom(-2.4, -1.3, 0.4); k.podshroom(4.4, -1.6, 0.45, CAPB); return k

def telhamat():
    """The Temple of Telhamat: a long carved wall with a great stair through it, the shell houses with crystal at their crowns, a second
    wall and stair above, the spire at the head of it all."""
    k = Out('lm_telhamat', 163, TELST)
    for s in (-1, 1): k.dwall(s * 4.5, -3.4, 4.4, 2.1, 0, posts=(1, 1)); k.dwall(s * 3.5, 1.9, 2.9, 1.5, 0, posts=(1, 1)); k.egghut(s * 4.9, -0.5, 1.5, -s * 24); k.dwall(s * 7.4, -1.6, 2.6, 1.9, s * 80, posts=(0, 1) if s > 0 else (1, 0))
    k.box((11.4, 5.0, 1.0), (0, 4.4, 0), paint=k.st.foot); k.box((11.0, 4.6, 0.06), (0, 4.4, 1.0), paint=PAVE); k.path([(0, -5.4), (0, -2.0), (0, 0.4)], 2.8); k.stair(0, 1.9, 2.8, 5, 0.2, 0.36)
    for s in (-1, 1): m = k.mark(); k.dwall(0, 0, 3.6, 1.0, 0, posts=(1.5, 1.5)); k.group(m, loc=(s * 3.7, 2.2, 0.9))
    k.dspire(0, 5.4, 10.0, 1.05, 1.0); [k.egghut(s * 3.9, 5.0, 1.3, -s * 14) for s in (-1, 1)]
    for s in (-1, 1): k.crystal((s * 1.9, 4.4, 1.0), (s * 0.35, -0.1, 1), 1.9, 0.26); k.crystal((s * 2.4, 4.3, 1.0), (s * 0.8, -0.2, 1), 1.1, 0.18)
    k.fin([(2.4, -1.9, 0.3), (2.7, -1.6, 1.0), (2.6, -1.5, 1.7)], [1.1, 1.0, 0.5], [0.06, 0.06, 0.06], VIOLETS, side=(1, 0.6, 0)); return k

def telredor():
    """Telredor: a village on a giant mushroom's cap: violet ribbed domes run out like sea-shells round a dark round floor, gilt at
    every edge, fans of scalloped roof over the doors."""
    k = Out('lm_telredor', 164, OCHRE); k.lathe([(4.2, -0.1), (2.9, 0.5), (2.3, 1.2), (3.0, 1.9), (4.6, 2.5)], (0, 0.8, 0), 22, STEMV); k.lathe([(4.4, 2.35), (6.4, 2.7)], (0, 0.8, 0), 28, GILLO)
    # (The cap's flat top: a ring of boards round its rim, a floor in the middle, a pool of light at its heart.)
    k.lathe([(6.6, 2.6), (7.3, 3.2), (6.9, 3.5), (6.2, 3.55)], (0, 0.8, 0), 28, CAPB); k.cyl(6.3, 6.2, 0.36, (0, 0.8, 3.3), n=28, paint=CAPB); [k.box((0.62, 1.0, 0.12), (math.cos(i / 40 * math.tau) * 6.0, 0.8 + math.sin(i / 40 * math.tau) * 6.0, 3.62), rot=(0, 0, i / 40 * 360 + 90), paint=PAVE) for i in range(40)]
    k.cyl(2.3, 2.3, 0.14, (0, 0.2, 3.62), n=16, paint=OCHRE.foot); k.cyl(0.8, 0.8, 0.06, (0, 0.2, 3.76), n=16, paint=INLAY); [k.box((0.12, 1.4, 0.06), (math.cos(a) * 1.5, 0.2 + math.sin(a) * 1.5, 3.76), rot=(0, 0, math.degrees(a) + 90), paint=OCHRE.trim) for a in (i / 12 * math.tau for i in range(12))]
    def shellhall(x, y, r, turn, n=3):
        # (Domes in a row, each lapped by the next and smaller, a fan of a roof over the door.)
        m = k.mark(); Y = 0
        for i in range(n):
            q = r * (1 - 0.2 * i); k.lathe([(q, 0), (q * 1.02, q * 0.4), (q * 0.86, q * 0.85), (q * 0.5, q * 1.18), (q * 0.1, q * 1.3)], (0, Y, 0), 14, VIOLETS)
            for a in (0.35, 0.75, 1.15): k.ring(q * math.cos(a) * 1.05 + q * 0.03, q * 1.3 * math.sin(a), 0.12, (0, Y), n=16, paint=GILD)
            Y += q * 0.95
        fan = [(0, 0)] + [(math.cos(math.radians(200 + 14 * i)) * r * (1.5 if i % 2 == 0 else 1.36), math.sin(math.radians(200 + 14 * i)) * r * (1.5 if i % 2 == 0 else 1.36)) for i in range(11)]
        k.mesh([(px, py - r * 0.55, r * 0.95 - 0.28 * math.hypot(px, py)) for px, py in fan] + [(px, py - r * 0.55, r * 0.82 - 0.28 * math.hypot(px, py)) for px, py in fan], [list(range(11 + 1)), list(range(12, 24))[::-1]] + [[i, (i + 1) % 12, 12 + (i + 1) % 12, 12 + i] for i in range(12)], VIOLETS)
        for i in range(0, 11, 2): px, py = fan[1 + i]; k.tube([(0, -r * 0.55, r * 0.98), (px, py - r * 0.55, r * 0.98 - 0.28 * math.hypot(px, py))], 0.07, GILD, n=4)
        for s in (-1, 1): k.tube([(s * r * 0.85, -r * 1.5, 0), (s * r * 0.9, -r * 1.5, r * 0.6)], 0.1, GILD, n=5)
        k.prism([(-r * 0.4, 0), (r * 0.4, 0), (r * 0.4, r * 0.5), (0, r * 0.8), (-r * 0.4, r * 0.5)], -r * 1.06, -r * 0.5, VOID); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 3.6))
    shellhall(-3.3, 2.6, 1.7, 50); shellhall(3.4, 2.4, 1.65, -48); shellhall(0.0, 4.4, 1.8, 0, 2); shellhall(-4.0, -1.8, 1.0, 60, 2)
    # (The lift: a lit star over a round of ground.)
    k.cyl(1.2, 1.1, 0.3, (4.6, -7.0, 0), n=14, paint=OCHRE.foot); k.cyl(0.95, 0.95, 0.06, (4.6, -7.0, 0.3), n=14, paint=GILLO); [k.tube([(4.6 + math.cos(a) * 1.05, -7.0 + math.sin(a) * 1.05, 0.2), (4.6 + math.cos(a) * 1.15, -7.0 + math.sin(a) * 1.15, 1.5), (4.6 + math.cos(a) * 0.7, -7.0 + math.sin(a) * 0.7, 2.2)], [0.13, 0.11, 0.04], GILD, n=5) for a in (i / 3 * math.tau + 0.5 for i in range(3))]
    k.podshroom(-5.4, -6.4, 0.7); k.podshroom(-4.2, -7.0, 0.45, CAPB); return k

def tomb():
    """The Tomb of Lights: a round floor of dark flags, two great curved plates of wall leaning over it, slabs like teeth between them,
    iron braziers of blue flame."""
    k = Out('lm_light_tomb', 165, TOMB); k.cyl(4.7, 4.4, 0.5, (0, 1.2, 0), n=9, paint=TOMB.foot); k.cyl(4.2, 4.2, 0.08, (0, 1.2, 0.5), n=9, paint=TOMBF)
    for i in range(9): a = (i) / 9 * math.tau; k.box((0.06, 3.2, 0.05), (math.cos(a) * 2.5, 1.2 + math.sin(a) * 2.5, 0.57), rot=(0, 0, math.degrees(a) + 90), paint=TOMB.joint)
    k.cyl(1.0, 1.0, 0.1, (0, 1.2, 0.55), n=9, paint=TOMB.trim)
    for a, h, w in ((128, 6.2, 2.1), (152, 5.6, 1.9), (18, 4.2, 2.0), (-6, 3.6, 1.8)):
        t = math.radians(a); c, s = math.cos(t), math.sin(t); L = lambda q, z: (c * q, 1.2 + s * q, z); k.fin([L(4.6, 0), L(4.9, h * 0.4), L(4.5, h * 0.78), L(3.9, h)], [w * 1.1, w * 1.05, w * 0.9, w * 0.62], [0.7, 0.62, 0.55, 0.45], TOMB.tones[a % 3], side=(-s, c, 0))
        for q in (-1, 1): d = Vector((-s, c, 0)) * w * 0.42 * q; k.fin([Vector(L(4.4, 0.3)) + d, Vector(L(4.62, h * 0.4)) + d, Vector(L(4.22, h * 0.76)) + d, Vector(L(3.7, h * 0.98)) + d * 0.6], [0.24] * 4, [0.62] * 4, TOMB.trim, side=(-s, c, 0))
    for a, h in ((60, 2.7), (84, 3.1), (100, 2.4), (178, 2.9), (204, 2.2), (-32, 2.4), (-54, 1.8)): t = math.radians(a); c, s = math.cos(t), math.sin(t); k.fin([(c * 4.4, 1.2 + s * 4.4, 0), (c * 4.55, 1.2 + s * 4.55, h * 0.7), (c * 4.4, 1.2 + s * 4.4, h)], [0.75, 0.7, 0.12], [0.4, 0.36, 0.2], TOMB.tones[int(h * 10) % 3], side=(-s, c, 0))
    k.box((3.0, 1.0, 0.25), (0, -3.7, 0), paint=TOMB.tones[1])
    for x, y, lit in ((-3.4, -4.0, True), (3.4, -4.0, True), (0, 4.4, True), (-6.4, -0.6, False)):
        z = 0.5 if y > 2 else 0; k.cyl(0.62, 0.3, 0.5, (x, y, z), n=6, paint=TOMB.joint); k.cyl(0.42, 0.85, 0.45, (x, y, z + 0.5), n=6, paint=TOMB.joint); [k.fin([(x + math.cos(a) * 0.7, y + math.sin(a) * 0.7, z + 0.7), (x + math.cos(a) * 1.0, y + math.sin(a) * 1.0, z + 1.0), (x + math.cos(a) * 0.86, y + math.sin(a) * 0.86, z + 1.45)], [0.34, 0.3, 0.05], [0.14, 0.12, 0.05], TOMB.joint, side=(-math.sin(a), math.cos(a), 0)) for a in (i / 6 * math.tau for i in range(6))]
        if lit: k.cyl(0.6, 0, 1.7, (x, y, z + 0.9), n=7, paint=BLUEFIRE); k.cyl(0.3, 0, 1.0, (x, y - 0.32, z + 0.9), n=6, paint=BLUEF2)
    for i in range(4): k.tube([(5.6, 3.0 + i * 0.5, 0), (6.4, 3.2 + i * 0.5, 1.6), (6.0, 3.4 + i * 0.5, 2.7)], 0.07, TOMB.joint, n=4)
    for i in range(3): k.tube([(5.8 + 0.3 * i, 2.8, 0.7 * i + 0.6), (6.0 + 0.2 * i, 4.8, 0.7 * i + 0.8)], 0.07, TOMB.joint, n=4)
    return k

def auchindoun():
    """Auchindoun: the great tomb's ring wall blown open, pale and ribbed, a blind round arch in every bay, buttresses like bent blades
    standing far over it, the bars of its dome hanging torn."""
    k = Out('lm_auchindoun_ring', 166, PALEBONE); st = k.st; R = 9.2; C = 1.4
    def bay(a, h, broken=0):
        t = math.radians(a); m = k.mark(); w = 3.2; k.prism([(-w / 2, 0), (w / 2, 0)] + ([(w / 2, h), (-w / 2, h)] if not broken else [(broken * w / 2, h * 0.35), (broken * w * 0.2, h * 0.6), (0, h * 0.56), (-broken * w * 0.2, h * 0.9), (-broken * w / 2, h)][::broken]), -0.45, 0.45, st.tones[0])
        k.prism([(-0.8, 0.3), (0.8, 0.3)] + [(math.cos(q) * 0.8, h * 0.5 + math.sin(q) * 0.8) for q in (math.pi * i / 8 for i in range(9))], -0.52, 0.52, SLATEV) if not broken else None
        for s in (-1, 1):
            if not broken: k.tube([(s * 0.95, -0.5, 0), (s * 0.95, -0.5, h * 0.5)] + [(s * math.cos(q) * 0.95, -0.5, h * 0.5 + math.sin(q) * 0.95) for q in (0.5, 1.0, 1.57)], 0.13, st.trim, n=5)
            if not broken or s == -broken: [k.box((0.2, 1.06, h * 0.96), (s * (w / 2 - 0.14 - 0.3 * j), 0, 0), paint=st.trim if j % 2 == 0 else st.foot) for j in range(2)]
        if not broken: k.box((w + 0.1, 1.2, 0.34), (0, 0, h - 0.1), paint=st.trim); k.prism([(-0.4, h * 0.5), (0.4, h * 0.5), (0, h * 0.72)], -0.6, -0.5, st.trim); k.ball(0.34, (0, -0.52, h * 0.62), scale=(1, 0.4, 1), paint=st.tones[2], sub=1)
        k.box((w + 0.2, 1.4, 0.4), (0, 0, 0), paint=st.foot); k.group(m, rot=(0, 0, a + 90)); k.group(m, loc=(math.cos(t) * R, C + math.sin(t) * R, 0))
    for a, h, b in ((-128, 3.6, 0), (-148, 3.7, 0), (-168, 3.4, 1), (-52, 3.6, 0), (-32, 3.4, 0), (-12, 3.2, -1), (28, 3.8, 1), (48, 3.9, 0), (68, 4.0, 0), (88, 4.0, 0), (108, 4.0, 0), (128, 3.8, 0), (148, 3.4, -1)): bay(a, h, b)
    def butt(a, h, over):
        # (Splayed at the foot in two toes, then one long bent blade rising in over the ring.)
        t = math.radians(a); c, s = math.cos(t), math.sin(t); L = lambda q, z: (c * q, C + s * q, z); k.fin([L(R + 1.5, -0.1), L(R + 0.9, h * 0.25), L(R + 0.35, h * 0.6), L(R - over, h)], [1.7, 1.5, 1.15, 0.2], [0.9, 0.85, 0.7, 0.15], st.tones[2], side=(-s, c, 0)); k.fin([L(R + 1.95, -0.1), L(R + 1.36, h * 0.25), L(R + 0.72, h * 0.6), L(R - over + 0.1, h * 0.99)], [0.5, 0.45, 0.36, 0.1], [0.3, 0.3, 0.26, 0.1], SLATEV, side=(-s, c, 0))
        for q in (-1, 1): d = Vector((-s, c, 0)) * q; k.fin([Vector(L(R + 2.4, -0.1)) + d * 1.3, Vector(L(R + 1.5, h * 0.14)) + d * 0.7, Vector(L(R + 0.9, h * 0.34)) + d * 0.3], [0.7, 0.6, 0.2], [0.5, 0.45, 0.2], st.trim, side=(-s, c, 0))
    butt(-138, 8.4, 0.7); butt(-42, 9.6, 1.2); butt(58, 10.0, 1.6); butt(118, 10.6, 1.8); butt(-172, 6.0, -0.4); butt(8, 7.0, 0.6)
    for i in range(4): k.tube(spline([(3.2 + i * 0.8, 9.6 - i * 0.7, 4.0), (2.4 + i * 0.9, 8.8 - i * 0.7, 5.8), (1.0 + i, 7.6 - i * 0.6, 6.6 - 0.3 * i)], 3), 0.1, IRON, n=5)
    for z, q in ((4.9, 0), (5.8, 0.5), (6.5, 1.1)): k.tube([(2.8 - q, 9.2 - q, z), (5.4 - q, 7.0 - q, z - 0.1)], 0.09, IRON, n=5)
    for x, y, r in ((0.4, -8.4, 1.0), (2.6, -8.0, 0.7), (-2.0, -7.6, 0.8), (-6.6, 1.2, 0.9), (4.0, 3.4, 1.1), (-2.8, 4.0, 0.8), (6.4, 0.4, 0.6)): k.box((r * 1.5, r, r * 0.8), (x, y, -0.1), rot=(k.r.uniform(-20, 20), k.r.uniform(-20, 20), x * 40), paint=st.tones[int(abs(x)) % 3], jitter=0.08)
    k.cyl(2.4, 2.0, 0.5, (0, 2.0, 0), n=10, paint=st.foot); k.cyl(1.7, 1.7, 0.08, (0, 2.0, 0.5), n=10, paint=SLATEV); k.path([(0, -7.4), (0, -4.0), (0, -0.4)], 2.2); return k

def halaa():
    """Halaa: a grassy tableland with cliffs all round, brown shell houses with crystal at their crowns, bent trees, rope bridges off it."""
    k = Out('lm_halaa_mesa', 167, OCHRE); n = 22; w = [k.r.uniform(0.92, 1.08) for _ in range(n)]; f = lambda i, a, z: (a * w[i], z)
    k.lathe([(8.9, -0.2), (8.5, 0.8), (8.2, 1.7), (7.8, 2.0)], (0, 0.8, 0), n, MESA, wob=f); k.lathe([(7.9, 1.86), (7.7, 2.12), (7.0, 2.2)], (0, 0.8, 0), n, TURF, wob=f); m = k.mark()
    k.egghut(-3.6, 3.4, 1.9, 22, 4); k.egghut(3.4, 4.0, 1.8, -20, 4); k.egghut(-1.2, -2.0, 1.6, 8, 4); k.path([(3.2, -5.0), (2.4, -1.4), (0.2, 1.4), (0.2, 5.6)], 1.3)
    def tree(x, y, h, s): k.tube([(x, y, -0.1), (x + 0.3 * s, y, h * 0.5), (x - 0.2 * s, y, h)], [0.26, 0.2, 0.12], TRUNK, n=7); [k.ball(q, (x + a * s, y + b, h + c), scale=(1.3, 1.1, 0.55), paint=LEAFN, sub=2, jitter=q * 0.22) for a, b, c, q in ((-0.7, 0, 0.1, 0.95), (0.7, 0.3, -0.1, 0.85), (0, -0.4, 0.55, 0.8))]
    tree(-6.0, 0.8, 2.4, 1); tree(5.9, 0.6, 2.6, -1); tree(0.4, 6.2, 2.6, 1); tree(5.2, -3.2, 2.1, 1); k.cyl(0.14, 0.1, 2.4, (1.9, 1.0, 0), n=6, paint=TIMBER_D); k.ball(0.22, (1.9, 1.0, 2.5), paint=PURPLE, sub=1); [k.ball(0.36, (x, y, 0.3), paint=PLASTER, sub=2) for x, y in ((-3.6, -1.4), (-3.9, -2.2))]
    k.group(m, loc=(0, 0, 2.12))
    def bridge(p, q):
        p, q = Vector(p), Vector(q); d = q - p; L = d.length; d.normalize(); s = Vector((-d.y, d.x, 0)).normalized(); N = round(L / 0.42)
        for i in range(N): t = (i + 0.5) / N; c = p + (q - p) * t - Vector((0, 0, 0.45 * math.sin(t * math.pi))); k.box((1.3, 0.34, 0.1), c, rot=(0, 0, math.degrees(math.atan2(d.y, d.x)) + 90 + k.r.uniform(-4, 4)), paint=OLDWOOD)
        for e in (-1, 1):
            k.tube([p + s * e * 0.7 + (q - p) * t + Vector((0, 0, 0.75 - 0.6 * math.sin(t * math.pi))) for t in (0, 0.25, 0.5, 0.75, 1)], 0.05, ROPE, n=4)
            for r in (p, q): k.cyl(0.17, 0.12, 1.3, r + s * e * 0.75 - Vector((0, 0, 0.15)), n=7, paint=TIMBER); k.ball(0.2, r + s * e * 0.75 + Vector((0, 0, 1.2)), paint=TIMBER_D, sub=1)
    for a in (-62, 196): t = math.radians(a); c, s = math.cos(t), math.sin(t); bridge((c * 7.2, 0.8 + s * 7.2, 2.25), (c * 11.0, 0.8 + s * 11.0, 1.2)); k.crag(c * 11.4, 0.8 + s * 11.4, 1.0, 1.2, MESA)
    return k

def shattrath():
    """Shattrath: the Terrace of Light's great ribbed dome over a pillared drum, a beam of light standing out of it, a ring of the
    draenei's carved walls before it, one stretch breached, the Scryers' and Aldor's rises to each side."""
    S = Stone('#9a8464', '#887454', '#aa9472', '#bca480', '#6c5a42', '#4a3c2c'); k = Out('lm_shattrath_city', 168, S); LIGHT = Paint('#c8e4f4', dark=1.0, glow=('#8cc0e0', 0.3)); C = (0, 4.0)
    k.cyl(7.0, 6.7, 0.7, (*C, 0), n=24, paint=S.foot); k.cyl(6.2, 6.0, 0.5, (*C, 0.7), n=24, paint=S.tones[0]); k.cyl(4.4, 4.3, 2.8, (*C, 1.2), n=20, paint=S.joint)
    for i in range(14): a = (i + 0.5) / 14 * math.tau; x, y = math.cos(a) * 5.0, C[1] + math.sin(a) * 5.0; k.cyl(0.46, 0.36, 0.4, (x, y, 1.2), n=8, paint=S.trim); k.cyl(0.32, 0.27, 2.2, (x, y, 1.5), n=8, paint=S.tones[2]); k.cyl(0.3, 0.52, 0.36, (x, y, 3.6), n=8, paint=S.trim)
    k.ring(5.6, 3.95, 0.5, C, n=28); k.ring(5.3, 4.4, 0.24, C, n=28, paint=INLAY); prof = [(5.1 * math.cos(q), 4.6 + 4.0 * math.sin(q)) for q in (0, 0.25, 0.5, 0.75, 1.0, 1.2)]; k.lathe(prof, (*C, 0), 28, S.tones[1])
    for i in range(14): a = i / 14 * math.tau; k.tube([(C[0] + math.cos(a) * r * 1.02, C[1] + math.sin(a) * r * 1.02, z + 0.04) for r, z in prof], 0.17, S.trim if i % 2 else INLAY, n=5)
    k.ring(2.0, 8.2, 0.5, C, n=16); k.cyl(1.5, 1.5, 0.1, (*C, 8.7), n=16, paint=LIGHT); k.cyl(0.7, 0.5, 3.0, (*C, 8.7), n=12, paint=LIGHT); [k.fin([(math.cos(a) * 1.9, C[1] + math.sin(a) * 1.9, 8.4), (math.cos(a) * 2.3, C[1] + math.sin(a) * 2.3, 9.6), (math.cos(a) * 1.3, C[1] + math.sin(a) * 1.3, 11.0)], [0.6, 0.5, 0.05], [0.3, 0.3, 0.05], S.trim, side=(-math.sin(a), math.cos(a), 0)) for a in (i / 6 * math.tau for i in range(6))]
    k.stair(0, -2.8, 3.2, 5, 0.24, 0.38); k.prism([(-1.0, 1.2), (1.0, 1.2), (1.0, 2.9), (0, 3.7), (-1.0, 2.9)], C[1] - 4.7, C[1] - 3.8, VOID)
    for s in (-1, 1):
        k.dwall(s * 5.2, -6.0, 4.6, 2.2, -s * 14, posts=(1, 1)); k.dwall(s * 10.0, -3.8, 4.2, 2.2, -s * 42, broken=(1 if s > 0 else 0), posts=(1, 1) if s < 0 else (1, 0)); x = s * 10.2
        k.cyl(2.7, 2.3, 2.6, (x, 3.4, 0), n=12, paint=S.foot, jitter=0.08); k.ring(2.45, 2.55, 0.26, (x, 3.4), n=16)
        if s < 0: k.st = OCHRE; m = k.mark(); k.egghut(0, 0, 1.45, 14, 0); k.dspire(0.9, 1.3, 4.6, 0.4); k.group(m, loc=(x, 3.4, 2.7)); k.st = S
        else: k.cyl(1.5, 1.4, 2.0, (x, 3.4, 2.7), n=10, paint=P('#c4b69a', '#d8ccb2', 0.8, 0.15)); k.ring(1.7, 4.6, 0.24, (x, 3.4), n=14, paint=GILD); k.lathe([(1.6, 4.8), (1.5, 5.4), (0.9, 6.1), (0.25, 6.7), (0.02, 8.0)], (x, 3.4, 0), 14, REDCLOTH); k.prism([(x - 0.4, 2.7), (x + 0.4, 2.7), (x + 0.4, 3.7), (x, 4.2), (x - 0.4, 3.7)], 1.85, 2.4, VOID)
    k.path([(0, -8.4), (0, -5.0)], 2.8); return k

def veil():
    """The arakkoa's veils: ragged crimson houses slung high round the great trees, hoops of twigs, long banners, purple lamps."""
    k = Out('lm_arakkoa_veil', 169); k.aerie(-3.6, 2.8, 9.2, 1.25, 3.6); k.aerie(3.9, 3.6, 10.0, 1.35, 4.6)
    for x, y, z, r in ((-4.6, 4.4, 9.0, 2.0), (-2.4, 3.8, 9.7, 1.7), (3.2, 5.0, 10.0, 2.1), (5.4, 4.8, 9.6, 1.8)): k.ball(r, (x, y, z), scale=(1.25, 1.1, 0.42), paint=LEAFT, sub=2, jitter=r * 0.26)
    k.longbanner(4.0, 1.0, 0.9, 4.3, 0.95); k.longbanner(-3.7, 0.5, 0.7, 3.3, 0.8)
    for x, y, r, t in ((-6.0, -2.4, 1.3, 0), (0.6, 1.2, 1.15, 0), (6.0, -1.8, 1.4, 0)):
        k.lathe([(r * 0.72, 0.3), (r * 0.8, 0.9), (r * 0.72, 1.5)], (x, y, 0), 11, STRAW); [k.tube([(x + math.cos(a) * r * 0.95, y + math.sin(a) * r * 0.95, 0), (x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8, 1.6)], 0.08, TWIG, n=5) for a in (i / 7 * math.tau + 0.2 for i in range(7))]; k.cyl(r * 0.95, r * 0.95, 0.14, (x, y, 0.22), n=12, paint=BRIAR); k.prism([(x - 0.3, 0.36), (x + 0.3, 0.36), (x + 0.3, 1.1), (x, 1.35), (x - 0.3, 1.1)], y - r * 0.86, y - r * 0.4, VOID); k.ragroof(r * 1.25, 1.75, r * 0.95, (x, y), 2, 3)
    for i in range(16): a = i / 16 * math.tau; k.box((0.09, 0.42, 0.05), (0.4 + math.cos(a) * 1.35, -3.0 + math.sin(a) * 1.35, 0.01), rot=(0, 0, math.degrees(a)), paint=PURPLE)
    for i in range(5): a = i / 5 * math.tau + math.pi / 2; b = a + math.tau * 2 / 5; p, q = Vector((0.4 + math.cos(a) * 1.25, -3.0 + math.sin(a) * 1.25, 0.03)), Vector((0.4 + math.cos(b) * 1.25, -3.0 + math.sin(b) * 1.25, 0.03)); k.tube([p, q], 0.04, PURPLE, n=4)
    k.lantern(-2.6, -4.4, 1.7, PURPLE); k.lantern(3.4, -4.4, 1.7, PURPLE); return k

def terokk():
    """Terokk's Rest: a circle of green runes burning on the turf, a purple gem at each point of it, a leaf-crowned banner behind, and
    tall poles with crimson streamers."""
    k = Out('lm_terokk_circle', 170); C = (0, 0)
    for r, w, n, gap in ((3.6, 0.2, 40, 9), (3.2, 0.1, 40, 0), (2.2, 0.12, 30, 0)):
        for i in range(n):
            if gap and i % gap == 0: continue
            a = (i + 0.5) / n * math.tau; k.box((r * math.tau / n * 1.04, w, 0.05), (math.cos(a) * r, math.sin(a) * r, 0.02), rot=(0, 0, math.degrees(a) + 90), paint=RUNE)
    for i in range(14):
        a = i / 14 * math.tau; m = k.mark(); [k.box((0.08, 0.5, 0.05), (q, 0, 0.02), rot=(0, 0, t), paint=RUNE) for q, t in (((-0.16, 0), (0.12, 40)) if i % 2 else ((0, 90), (0.18, 0)))]; k.group(m, rot=(0, 0, math.degrees(a) + 90)); k.group(m, loc=(math.cos(a) * 2.7, math.sin(a) * 2.7, 0))
    for i in range(4): a = i / 4 * math.tau; b = a + math.pi / 2; k.tube([(math.cos(a) * 2.1, math.sin(a) * 2.1, 0.04), (math.cos(b) * 2.1, math.sin(b) * 2.1, 0.04)], 0.05, RUNE, n=4)
    for i in range(3): k.tube([(-0.5 + 0.5 * i, 0.5, 0.04), (-0.3 + 0.3 * i, -0.1, 0.04), (-0.6 + 0.6 * i, -0.6, 0.04)], 0.05, RUNE, n=4)
    for i in range(5):
        a = math.pi / 2 + i / 5 * math.tau; x, y = math.cos(a) * 4.4, math.sin(a) * 4.4; k.tube([(math.cos(a) * 3.6, math.sin(a) * 3.6, 0.04), (x, y, 0.04)], 0.09, RUNE, n=4); k.lathe([(0.02, 0.5), (0.34, 0.95), (0.3, 1.25), (0.02, 1.7)], (x, y, 0), 6, PURPLE); [k.tube([(x + math.cos(t) * 0.5, y + math.sin(t) * 0.5, 0), (x + math.cos(t) * 0.42, y + math.sin(t) * 0.42, 0.9)], [0.09, 0.02], TWIG, n=4) for t in (0.4, 2.5, 4.6)]
    k.cyl(0.14, 0.1, 6.4, (0, 5.4, 0), n=7, paint=TIMBER_D); k.longbanner(0, 5.2, 1.6, 5.3, 1.25); [k.fin([(0, 5.4, 6.0), (math.cos(a) * 0.5, 5.4 + math.sin(a) * 0.4, 6.5), (math.cos(a) * 1.0, 5.4 + math.sin(a) * 0.8, 6.2 + 0.5 * (i % 2))], [0.2, 0.4, 0.04], [0.08, 0.08, 0.04], LEAFT, side=(-math.sin(a), math.cos(a), 0)) for i, a in enumerate(j / 8 * math.tau for j in range(8))]
    for s, y in ((-1, 2.4), (1, 1.4), (-1, -4.0), (1, -4.6)):
        x = s * 5.6; k.cyl(0.17, 0.13, 6.0 if y > 0 else 4.0, (x, y, 0), n=7, paint=STRAW); h = 5.8 if y > 0 else 3.8; [k.ring(0.2, z, 0.14, (x, y), n=7, paint=CRIMD) for z in (1.0, h - 0.4)]; k.fin([(x, y - 0.1, h), (x - s * 0.2, y - 0.3, h * 0.62), (x - s * 0.8, y - 0.2, h * 0.34), (x - s * 1.7, y - 0.4, h * 0.16)], [0.3, 0.4, 0.36, 0.12], [0.05] * 4, CRIMSON, side=(0.4, 1, 0))
    for x, y, r in ((-5.0, 5.0, 1.0), (4.6, 4.8, 1.2)): k.rock(r, (x, y, 0), paint=ROCK, sub=2)
    return k

def brokenhuts():
    """The Broken's hamlets (Umbrafen, Feralfen, Daggerfen): tall cones of red-brown hide, their tips curled over, ragged hems, a ramp of
    slats up to each door between two white-toed posts."""
    k = Out('lm_broken_hamlet', 171)
    def hut(x, y, r, h, turn, s=1):
        m = k.mark(); n = 18; tip = [(0, 0.2, 0.0), (0, 0.15, h * 0.35), (0.05 * s, 0.05, h * 0.65), (0.1 * s, 0, h * 0.86), (0.6 * s, -0.1, h * 1.04), (1.5 * s, -0.2, h * 1.0), (1.85 * s, -0.25, h * 0.8)]; R = [r, r * 0.84, r * 0.58, r * 0.42, r * 0.33, r * 0.2, 0.03]; v = []
        for (cx, cy, cz), q, t in zip(tip, R, (0, 0, 0, 0.1, 0.9, 1.75, 2.4)):
            for i in range(n): a = i / n * math.tau; w = q * (1 + 0.07 * math.sin(i * 2.6) + 0.04 * math.sin(i * 1.1)); X = math.cos(a) * w; v.append((cx + X * math.cos(t), cy + math.sin(a) * w, cz - X * math.sin(t) * s + (0.45 + 0.28 * (i % 2) if cz == 0 else 0)))
        k.mesh(v, [list(range(n))[::-1], list(range(6 * n, 7 * n))] + [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(6) for i in range(n)], HIDER)
        for z, q, p in ((h * 0.3, 0.92, HIDER), (h * 0.55, 0.72, P('#5a2a20', '#743828', 0.6, 0.35))): k.lathe([(r * q * 0.9, z), (r * q * 1.06, z - 0.05), (r * q * 0.82, z + h * 0.16)], (0, 0.1, 0), n, p, wob=lambda i, a, w, z=z: (a, w - (0.3 * (i % 2) + 0.18 * (i % 3 == 0) if w < z else 0)))
        k.cyl(r * 0.8, r * 0.78, 0.6, (0, 0.2, 0), n=10, paint=TIMBER_D); k.prism([(-0.5, 0.5), (0.5, 0.5), (0.46, 1.6), (0, 2.0), (-0.46, 1.6)], -r * 0.98, 0, VOID)
        for i in range(7): k.box((1.15 - 0.03 * i, 0.26, 0.1), (0, -r * 0.84 - 0.3 * i, 0.58 - 0.09 * i), rot=(16, k.r.uniform(-4, 4), 0), paint=OLDWOOD)
        for q in (-1, 1): k.tube([(q * 0.52, -r * 0.7, 2.0), (q * 0.7, -r * 1.2, 0.9), (q * 0.85, -r * 1.75, 0.2)], [0.13, 0.22, 0.28], TIMBER, n=7); k.tube([(q * 0.84, -r * 1.7, 0.22), (q * 0.9, -r * 1.98, 0.06)], [0.3, 0.1], TUSK, n=7); [k.ring(0.3, 0.45 + 0.2 * j, 0.09, (q * 0.76, -r * 1.42 + 0.16 * j), n=8, paint=LASH) for j in range(2)]
        k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
    hut(-3.8, 1.4, 1.9, 5.2, 18, -1); hut(3.6, 0.4, 2.0, 5.8, -20, 1); hut(0.4, 4.8, 1.8, 5.0, 4, 1); k.fire(-0.3, -2.6, 0.9); k.shroomtree(-6.4, 4.4, 5.2, 2.4, tilt=(-15, 0)); k.podshroom(6.4, 3.2, 0.7); k.podshroom(-6.2, -2.4, 0.55); k.podshroom(-5.5, -3.2, 0.36, CAPB)
    k.crate(1.7, -2.0, 0.6, 24); k.pots([(-2.2, -2.2, 0.34), (2.6, -3.0, 0.3)]); [k.tube([(1.0 + 0.2 * i, -4.6, 0.1), (2.0 + 0.2 * i, -4.4, 0.5), (3.0 + 0.2 * i, -4.6, 0.15)], 0.06, TIMBER_D, n=4) for i in range(3)]; k.spike((-3.0, -4.4, 0), (0.1, 0, 1), 1.8, 0.34, TIMBER_D); return k

def nagashrines():
    """Zangarmarsh's naga shrines: little stone kiosks on four thick legs under swept, scaled roofs with a sea-shell wound on top; one
    great stepped shrine with a lit blue window; a purple banner on a gold hook."""
    k = Out('lm_naga_shrines', 172, NAGA); st = k.st
    def whelk(z, s):
        for i, (q, h) in enumerate(((1.0, 0.0), (0.76, 0.5), (0.52, 0.95), (0.3, 1.32))): k.ball(q * s, ((0.12 * (i % 2) - 0.06) * s, 0, z + h * s), scale=(1.0, 1.0, 0.46), rot=(9 if i % 2 else -9, 8, 0), paint=CORAL, sub=2)
        k.cyl(0.18 * s, 0.0, 0.5 * s, (0, 0, z + 1.5 * s), n=7, paint=CORAL)
    def roof(w, z, rise, tip=0.24):
        k.hip(w, w, z, rise, SCALE, rows=3, tip=tip, over=0.4, curve=0.42); W = w / 2 + 0.4
        for a in range(4): m = k.mark(); k.fin([(-W * 1.06, -W * 1.06, z + 0.3), (-W * 0.5, -W, z + 0.02), (0, -W * 0.98, z - 0.04), (W * 0.5, -W, z + 0.02), (W * 1.06, -W * 1.06, z + 0.3)], [0.36] * 5, [0.24] * 5, st.trim, side=(0, 0, 1)); k.group(m, rot=(0, 0, 90 * a))
    def kiosk(x, y, w, h, turn):
        m = k.mark()
        for a in (-1, 1):
            for b in (-1, 1):
                for i in range(4): k.box((w * 0.27, w * 0.27, h / 4 * 0.97), (a * w * (0.42 - 0.02 * i), b * w * (0.42 - 0.02 * i), h / 4 * i), paint=st.tones[(i + a + b) % 3])
        k.box((w * 1.12, w * 1.12, 0.26), (0, 0, h - 0.06), paint=st.trim); roof(w * 1.1, h + 0.16, w * 0.5); whelk(h + 0.16 + w * 0.42, w * 0.52); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
    kiosk(-4.6, -0.6, 1.7, 1.7, 14); kiosk(5.0, 0.4, 1.7, 1.7, -16); kiosk(4.4, 5.2, 1.4, 1.5, 8)
    m = k.mark(); k.house(5.4, 4.4, 0, 0.8, 1, nw=6, nd=5, corners=False); k.mesh([(-3.2, -2.7, 0), (3.2, -2.7, 0), (3.2, 2.7, 0), (-3.2, 2.7, 0), (-1.9, -1.5, 1.5), (1.9, -1.5, 1.5), (1.9, 1.5, 1.5), (-1.9, 1.5, 1.5)], [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], st.tones[1])
    for i in range(6): k.box((1.7, 0.42, 1.5 - 0.25 * i), (0, -1.5 - 0.36 * (i + 0.5), 0), paint=st.tones[i % 2])
    for s in (-1, 1):
        k.fin([(s * 1.1, -1.4, 1.75), (s * 1.1, -2.7, 0.95), (s * 1.1, -3.9, 0.2)], [0.42] * 3, [0.5] * 3, st.trim)
        for b in (-1, 1): [k.box((0.62, 0.62, 0.5), (s * 1.3, b * 1.0, 1.5 + 0.52 * i), paint=st.tones[(i + s) % 3]) for i in range(4)]
    k.box((2.2, 1.6, 2.0), (0, 0.3, 1.5), paint=VOID); k.box((3.4, 2.8, 0.3), (0, 0, 3.55), paint=st.trim); m2 = k.mark(); roof(3.3, 3.8, 1.0, 0.45); k.box((1.5, 1.5, 1.3), (0, 0, 4.6), paint=st.tones[2]); [k.box((0.36, 1.62, 0.9), (q, 0, 4.8), paint=COILB) for q in (-0.36, 0.36)]; k.box((1.9, 1.9, 0.24), (0, 0, 5.9), paint=st.trim); roof(1.7, 6.1, 0.7, 0.3); whelk(6.65, 0.7); k.group(m, loc=(0, 2.6, 0))
    k.tube([(2.2, -3.6, 0), (2.2, -3.6, 3.2), (2.6, -3.6, 3.7), (3.3, -3.6, 3.5)], [0.11, 0.1, 0.09, 0.04], GILD, n=6); k.box((1.3, 0.12, 0.14), (2.8, -3.6, 3.1), paint=GILD); k.prism([(2.3, 3.1), (3.3, 3.1), (3.3, 1.4), (2.8, 0.9), (2.3, 1.4)], -3.66, -3.56, P('#5a3a8a', '#7450a8', 0.8, 0.15)); k.prism([(2.8, 1.5), (3.05, 2.1), (2.8, 2.7), (2.55, 2.1)], -3.7, -3.6, GILD)
    k.podshroom(-2.4, -3.8, 0.55); k.podshroom(-6.4, 3.0, 0.7, CAPB); k.lantern(-1.8, -2.4, 1.5, CYAN); return k

def pipe(k, pts, r=0.5, collars=1.0):
    """One of Coilfang's black pipes, in straight lengths with a collar at every joint."""
    for a, b in zip(pts, pts[1:]):
        a, b = Vector(a), Vector(b); L = (b - a).length; n = max(1, round(L / collars)); k.tube([a, b], r, COILK, n=9); [k.tube([a + (b - a) * ((i + 0.38) / n), a + (b - a) * ((i + 0.62) / n)], r * 1.12, COILM, n=9) for i in range(n)]
    for p in pts[1:-1]: k.ball(r * 1.16, p, paint=COILM, sub=2)

def coilfang():
    """Coilfang Reservoir: black-green iron claws round a towering cone of blue light, great pipes crawling out of the water to it."""
    k = Out('lm_coilfang_intake', 173); C = (0, 1.8); k.cyl(4.2, 4.0, 0.5, (*C, 0), n=18, paint=COILK); k.ring(4.1, 0.4, 0.34, C, n=18, paint=COILM); k.cyl(3.5, 3.5, 0.08, (*C, 0.5), n=18, paint=MESHB)
    H = 10.5; rad = lambda t: 2.6 * (1 - t) ** 1.25 + 0.04
    for s in (-1, 1):
        for i in range(9): a0 = i / 9 * math.tau; k.tube([(math.cos(a0 + s * t * 3.0) * rad(t), C[1] + math.sin(a0 + s * t * 3.0) * rad(t), 0.5 + H * t) for t in (j / 14 for j in range(15))], [0.07 - 0.0035 * j for j in range(15)], MESHB, n=4)
    k.lathe([(rad(t) * 0.86, 0.5 + H * t) for t in (0, 0.2, 0.4, 0.6, 0.8, 0.95)], (*C, 0), 12, COILB)
    for i in range(5):
        a = -90 + 72 * i; t = math.radians(a); c, s = math.cos(t), math.sin(t); L = lambda q, z: (c * q, C[1] + s * q, z); h = 5.2 if i else 4.4; sd = (-s, c, 0)
        k.fin([L(4.4, 0), L(4.5, h * 0.4), L(3.9, h * 0.76), L(2.9, h)], [2.0, 1.8, 1.2, 0.3], [1.3, 1.2, 0.9, 0.3], COILM, side=sd); k.fin([L(5.0, 0.4), L(5.12, h * 0.4), L(4.35, h * 0.76)], [0.6, 0.6, 0.3], [0.3] * 3, COILK, side=sd)
        for q in (-1, 1): d = Vector(sd) * q; k.fin([Vector(L(4.7, h * 0.35)) + d * 0.8, Vector(L(4.9, h * 0.55)) + d * 1.5, Vector(L(4.5, h * 0.8)) + d * 1.7], [0.7, 0.55, 0.05], [0.3, 0.25, 0.05], COILM, side=sd)
        k.ball(0.42, L(5.05, h * 0.62), scale=(0.8, 0.8, 1.5), paint=COILB, sub=2); k.ball(0.18, L(5.3, h * 0.24), paint=CYAN, sub=1)
    pipe(k, [(-3.6, -0.6, 0.8), (-6.2, -2.0, 1.7), (-7.6, -3.6, 1.6), (-8.2, -4.6, -0.3)], 0.6); pipe(k, [(3.6, -0.6, 0.8), (6.0, -2.4, 1.8), (7.4, -4.0, 1.5), (7.8, -5.0, -0.3)], 0.6); pipe(k, [(4.0, 3.6, 0.8), (6.8, 4.2, 1.7), (8.0, 4.6, -0.3)], 0.5); pipe(k, [(-4.0, 3.6, 0.8), (-6.8, 4.6, 1.7), (-8.0, 5.0, -0.3)], 0.5); return k

def coilpump():
    """A pump: a tall boiler of dark green metal with a blue eye, a caged collar at its head, paddles stuck out at its shoulders, black
    pipes for legs."""
    k = Out('lm_naga_pump', 174); C = (0, 1.4)
    k.lathe([(1.0, 1.5), (1.7, 2.2), (1.5, 3.0), (1.75, 3.9), (1.5, 4.8), (1.15, 5.4)], (*C, 0), 10, COILM); k.lathe([(0.3, 0.9), (0.9, 1.4), (1.05, 1.7)], (*C, 0), 10, COILK); [k.ring(q, z, 0.2, C, n=12, paint=COILK) for q, z in ((1.75, 2.15), (1.72, 3.9), (1.3, 5.2))]
    k.ball(0.62, (0, C[1] - 1.42, 4.2), scale=(0.72, 0.4, 1.2), paint=COILB, sub=2); k.tube([(math.cos(t) * 0.62, C[1] - 1.58, 4.2 + math.sin(t) * 0.92) for t in (i / 12 * math.tau for i in range(13))], 0.12, COILM, n=5, cap=False)
    for s in (-1, 1): k.tube(spline([(s * 0.2, C[1] - 1.62, 2.7), (s * 0.7, C[1] - 1.6, 2.9), (s * 0.75, C[1] - 1.6, 3.35), (s * 0.35, C[1] - 1.66, 3.3)], 3), 0.07, STEEL, n=4)
    # (Its head: a short neck, a cage of bars, a stepped cap.)
    k.cyl(0.8, 0.8, 1.5, (*C, 5.3), n=10, paint=COILK); k.ring(1.35, 6.5, 0.4, C, n=10, paint=COILM); k.cyl(1.0, 0.9, 0.5, (*C, 6.9), n=10, paint=COILK); k.cyl(0.62, 0.5, 0.45, (*C, 7.4), n=8, paint=COILM); [k.fin([(math.cos(a) * 1.15, C[1] + math.sin(a) * 1.15, 5.1), (math.cos(a) * 1.75, C[1] + math.sin(a) * 1.75, 5.7), (math.cos(a) * 1.35, C[1] + math.sin(a) * 1.35, 6.7)], [0.34] * 3, [0.24] * 3, COILM, side=(-math.sin(a), math.cos(a), 0)) for a in (i / 6 * math.tau + 0.26 for i in range(6))]
    for s in (-1, 1): k.tube([(s * 1.2, C[1], 4.4), (s * 2.5, C[1] - 0.1, 6.0)], [0.16, 0.12], COILK, n=6); m = k.mark(); k.prism([(-0.34, 0), (0.34, 0), (0.5, 0.9), (0.3, 1.25), (-0.3, 1.25), (-0.5, 0.9)], -0.08, 0.08, COILM); k.group(m, rot=(0, s * 38, 0)); k.group(m, loc=(s * 2.4, C[1] - 0.1, 5.8)); k.fin([(s * 1.4, C[1] - 0.6, 3.4), (s * 2.2, C[1] - 0.8, 4.0), (s * 2.3, C[1] - 0.8, 4.9)], [0.9, 0.7, 0.05], [0.25, 0.2, 0.05], COILM, side=(0, 0.3, 1))
    for a, r in ((-128, 4.9), (-62, 5.0), (-168, 5.4), (-14, 5.2), (52, 4.6), (128, 4.6)): t = math.radians(a); c, s = math.cos(t), math.sin(t); L = lambda q, z: (c * q, C[1] + s * q, z); pipe(k, [L(1.0, 2.0), L(r * 0.52, 2.9 if abs(a) > 100 else 2.6), L(r * 0.86, 1.9), L(r, -0.3)], 0.36, 0.8)
    for x, y in ((-0.7, 0.0), (0.7, 0.1), (0, -0.1)): k.ball(0.2, (x, y, 1.9), paint=CYAN, sub=1)
    k.podshroom(3.2, -4.0, 0.5, CAPB); return k

def sporeggar():
    """Sporeggar: huts of living mushroom, stone-round and red-capped with a green round door, tall blue-gilled ones over them, dark
    little ones thick on the ground."""
    k = Out('lm_sporeggar_huts', 175); GREEN = P('#2c5a44', '#3e7458', 0.75, 0.2)
    def hut(x, y, r, turn):
        m = k.mark(); k.lathe([(r * 0.9, 0), (r * 1.05, r * 0.5), (r * 0.95, r * 1.1), (r * 0.8, r * 1.4)], (0, 0, 0), 16, Paint('#5c6078', top='#7c8096', dark=0.6, blotch=0.35, smooth=True)); k.lathe([(r * 0.8, r * 1.32), (r * 1.4, r * 1.12), (r * 1.46, r * 1.26), (r * 1.2, r * 1.62), (r * 0.7, r * 1.95), (r * 0.12, r * 2.08)], (0, 0, 0), 20, CAPR); [k.ball(r * 0.13, (math.cos(a) * r * 1.0, math.sin(a) * r * 1.0, r * 1.78), scale=(1.1, 1.1, 0.4), paint=SPOT, sub=1) for a in (0.4, 1.7, 3.2, 4.4, 5.3)]
        k.prism([(math.cos(t) * r * 0.5, r * 0.52 + math.sin(t) * r * 0.52) for t in (i / 14 * math.tau for i in range(14))], -r * 1.1, -r * 0.5, VOID)
        for q in (0.56, 0.72): k.tube([(math.cos(t) * r * q, -r * (1.14 - 0.1 * (q > 0.6)), r * 0.52 + math.sin(t) * r * q) for t in (math.radians(-40 + 26 * i) for i in range(11))], r * 0.08, GREEN, n=6)
        k.tube([(0, 0, r * 2.0), (0.08, 0, r * 2.4)], 0.07, STEMV, n=5); k.ball(r * 0.26, (0.08, 0, r * 2.5), scale=(1, 1, 0.8), paint=CYAN, sub=2); [k.ball(r * 0.17, (s * r * 0.9, -r * 1.05, r * 0.98), scale=(1, 0.6, 1), paint=CYAN, sub=1) for s in (-1, 1)]; k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
    hut(-3.6, 1.8, 1.7, 18); hut(3.6, 2.2, 1.7, -18); hut(0.1, 4.6, 1.4, 0); k.shroomtree(-6.6, 4.8, 6.4, 2.6, CAPV, GILLB, spots=9, tilt=(-17, 0)); k.shroomtree(6.4, 5.8, 7.2, 2.8, CAPB, GILLB, spots=7, tilt=(-17, 0)); k.shroomtree(1.0, 7.2, 5.0, 2.0, CAPV, GILLO)
    for i in range(15): a = math.radians(190 + 160 * i / 14); q = 5.0 + 0.8 * (i % 3); s = 0.3 + 0.14 * ((i * 7) % 4) / 2; x, y = math.cos(a) * q, 0.4 + math.sin(a) * q; k.shroom(x, y, s * 2.2, s * 1.35, CAPD if i % 4 else CAPR, STEMV)
    k.podshroom(-1.7, -2.4, 0.62, CAPR); k.podshroom(2.0, -1.8, 0.5, CAPR); k.cyl(1.0, 0.8, 0.06, (0.2, -0.4, 0), n=12, paint=INLAY); return k

def greatshrooms(name='lm_marsh_giants', dead=False, seed=176):
    """The marsh's giants: caps as wide as houses on flared stems, gills lit orange and blue from within; in the Dead Mire, dried to
    tan and grey, one cap fallen on its edge."""
    k = Out(name, seed); A, B, S, G, H = (CAPT, CAPT, STEMT, GILLD, GILLD) if dead else (CAPV, CAPB, STEMV, GILLO, GILLB); n = 0 if dead else 9
    k.shroomtree(-3.6, 3.4, 7.6, 4.0, A, G, S, n, (-17, 4)); k.shroomtree(4.4, 3.2, 6.0, 3.3, B, H, S, n, (-18, -5)); k.shroomtree(0.6, 6.6, 8.8, 3.2, A, G if dead else H, S, n, (-14, 0)); k.shroomtree(5.6, -2.2, 3.0, 1.8, A, G, S, n - 3 if n else 0, (-20, 0)); k.shroomtree(-6.4, -1.6, 2.6, 1.5, B, G, S, n - 3 if n else 0, (-20, 0))
    if dead:
        m = k.mark(); k.shroomtree(0, 0, 0.6, 2.2, CAPT, GILLD, STEMT, 0); k.group(m, rot=(-68, 0, 8)); k.group(m, loc=(0.4, -2.2, 1.3)); k.tube([(-2.4, -3.0, 0.3), (0.2, -3.6, 0.34), (2.4, -3.2, 0.2)], [0.5, 0.42, 0.34], STEMT, n=9)
        for x, y, h in ((2.8, 0.2, 1.4), (-1.4, 0.4, 1.0)): k.lathe([(0.8, 0), (0.5, h * 0.5), (0.42, h)], (x, y, 0), 9, STEMT, wob=lambda i, a, z, h=h: (a, z + (0.3 * (i % 2) if z == h else 0)))
    else:
        for x, y, s, c, g in ((-0.6, -1.0, 0.95, CAPV, GILLO), (1.6, -2.6, 0.6, CAPB, GILLO), (-3.2, -3.0, 0.7, CAPB, CYAN), (3.2, -4.0, 0.42, CAPV, GILLO), (-4.4, -4.2, 0.4, CAPV, CYAN), (0.4, -4.6, 0.36, CAPB, GILLB)): k.podshroom(x, y, s, c, g)
    return k

def spawnglen():
    """The Spawning Glen: round pods on thin stalks, dark netting drawn tight over blisters of orange light."""
    k = Out('lm_spawn_pods', 177)
    def pod(x, y, h, r, lean=0.0):
        if h > r: k.tube([(x - lean, y, -0.1), (x - lean * 0.4, y, h * 0.4), (x, y, h - r * 0.6)], [r * 0.34, r * 0.13, r * 0.2], PODNET, n=7); [k.tube([(x - lean, y, 0.25), (x - lean + math.cos(a) * r * 0.6, y + math.sin(a) * r * 0.6, -0.05)], [r * 0.14, 0.03], PODNET, n=5) for a in (0.5, 2.6, 4.6)]
        z = max(h, r * 0.75); k.ball(r * 0.97, (x, y, z), paint=BLISTER, sub=2 if r > 0.95 else 1); f = (1 + math.sqrt(5)) / 2; ico = [Vector(v).normalized() for v in ((-1, f, 0), (1, f, 0), (-1, -f, 0), (1, -f, 0), (0, -1, f), (0, 1, f), (0, -1, -f), (0, 1, -f), (f, 0, -1), (f, 0, 1), (-f, 0, -1), (-f, 0, 1))]; C = Vector((x, y, z))
        tri = [(a, b, c) for a in range(12) for b in range(a) for c in range(b) if all((ico[p] - ico[q]).length < 1.1 for p, q in ((a, b), (b, c), (a, c)))]; mid = [((ico[a] + ico[b] + ico[c]) / 3).normalized() for a, b, c in tri]
        for i, p in enumerate(mid):  # (the net: a ball's twelve five-sided windows)
            for j in range(i):
                if len(set(tri[i]) & set(tri[j])) == 2: q = mid[j]; k.tube([C + p * r * 0.98, C + (p + q).normalized() * r * 1.0, C + q * r * 0.98], [r * 0.16, r * 0.1, r * 0.16], PODNET, n=3)
    for x, y, h, r, l in ((-3.8, 2.2, 3.9, 1.5, 0.3), (3.4, 2.8, 4.6, 1.6, -0.3), (0.2, 4.8, 3.4, 1.3, 0.2), (-5.4, -1.2, 1.4, 1.35, 0.2), (5.6, -0.8, 2.4, 1.15, -0.2), (-1.4, -1.0, 1.9, 0.9, 0.1), (2.0, -2.2, 1.3, 0.75, 0), (-3.2, -3.8, 0.3, 0.7, 0), (4.4, -4.0, 0.3, 0.6, 0), (0.4, -4.4, 0.2, 0.5, 0), (-6.2, 4.6, 2.4, 1.0, 0.1), (6.2, 4.6, 1.8, 1.0, 0)): pod(x, y, h, r, l)
    return k

def shroomcave():
    """Funggor Cavern: a mouth of blue-grey boulders lit green within, one great blue mushroom leaning over the way in."""
    k = Out('lm_funggor_cave', 178)
    for x, y, r, h in ((-3.4, 4.0, 2.6, 4.6), (3.4, 4.2, 2.7, 5.4), (0, 6.0, 3.4, 5.0), (6.2, 3.0, 1.9, 3.4), (-6.4, 4.0, 2.0, 3.2)): k.crag(x, y, r, h, BLUEROCK)
    k.cave(0.2, 1.6, 1.9, 2.6, BLUEROCK, 2.4, 0.9); k.prism([(-1.3, 0), (1.7, 0), (1.6, 1.3), (0.2, 2.0), (-1.2, 1.3)], 1.9, 2.0, Paint('#1c5a48', dark=1.0, glow=('#125040', 0.25))); k.boulders([(0.2, 1.6, 3.4, 1.8, 0.5), (2.7, 1.0, 0.4, 1.2, 1.7), (-2.6, 1.0, 0.2, 1.0, 1.2), (2.0, -1.6, 0.1, 0.8, 1.4), (-1.4, -1.2, 0, 0.5, 0.8), (4.2, -1.0, 0, 0.9, 0.9)], BLUEROCK)
    k.shroomtree(-4.4, 0.2, 6.2, 3.3, CAPB, GILLO, STEMV, 5, (-20, 6), 1.2); [k.podshroom(x, y, s, c) for x, y, s, c in ((-5.6, -3.0, 0.75, CAPB), (-4.4, -3.6, 0.5, CAPB), (-5.2, -4.0, 0.34, CAPV), (4.4, -3.2, 0.45, CAPV), (5.4, 0.4, 0.5, CAPB))]; k.shroomtree(6.4, 5.6, 6.6, 2.2, CAPV, GILLB); return k

def ogrehall():
    """The Bladespire's hold: domes of heaped hide banded in red and orange, tusks standing out of them, fur-clad gateposts, the Blade's
    Edge's thorns of rock all round."""
    k = Out('lm_bladespire_hold', 179); k.ogredome(0, 3.6, 3.0, 0, 5, 2); k.ogredome(-5.2, 0.6, 1.9, 30); k.ogredome(5.3, 0.8, 1.9, -30); k.ogrepost(-2.6, -3.8, 3.4, 8); k.ogrepost(2.6, -3.8, 3.4, -8); k.fire(0, -1.6, 1.1)
    for x, y, h, r, a, b in ((-8.2, 3.4, 5.2, 0.6, 1.4, -0.4), (8.2, 3.6, 5.8, 0.65, -1.5, -0.4), (-4.4, 6.6, 6.2, 0.7, 0.8, 0.2), (4.6, 6.8, 5.6, 0.65, -1.0, 0.2), (-7.4, -3.0, 2.6, 0.45, -0.6, -0.3), (7.4, -3.2, 2.8, 0.45, 0.7, -0.2)): k.blade(x, y, h, r, (a, b))
    k.skull(4.4, -2.0, 0, 0.36, -20); [k.tube([(x, y, 0.1), (x + 0.6, y + 0.2, 0.16)], 0.07, BONE, n=5) for x, y in ((-1.4, -2.8), (1.4, -0.4))]; return k

def warmaul():
    """The ogres' camps of grassier places (Ango'rosh, Warmaul Hill): the same domes, without the thorns, among boulders."""
    k = Out('lm_ogre_domes', 180); k.ogredome(-3.6, 2.8, 2.5, 18, 4); k.ogredome(3.8, 3.2, 2.3, -18, 4); k.ogredome(0.2, 6.2, 1.7, 0, 3); k.ogrepost(0.4, 1.4, 3.0, 0); k.fire(0.2, -1.8, 1.2); [k.rock(r, (x, y, 0), scale=(1, 1, q), paint=ROCK, sub=2) for x, y, r, q in ((-6.4, -0.8, 1.1, 1.1), (6.6, -0.6, 1.2, 1.2), (6.2, -2.4, 0.7, 0.9), (-6.6, 5.4, 1.2, 1.3))]
    k.cage(-4.6, -2.6, 0.95, 20); k.skull(2.6, -3.4, 0, 0.36, -14); k.tusk(4.8, -2.4, 1.9, (-0.6, 0), 0.22, 1); return k

def gruul():
    """Gruul's Lair: a pale rock mouth at the end of a gully of leaning thorns, each as tall as a tree, the ogres' domes under them."""
    k = Out('lm_gruul_maw', 181); PR = Paint('#8a7e74', top='#aca094', dark=0.55, blotch=0.35, var='#786c62')
    for x, y, r, h in ((-2.6, 7.4, 2.2, 4.4), (2.8, 7.6, 2.4, 5.0)): k.crag(x, y, r, h, THORNROCK)
    k.cave(0, 5.4, 1.7, 2.7, PR, 2.6, 0.85); k.boulders([(0, 5.6, 3.6, 1.7, 0.5), (1.9, 5.2, 3.2, 1.2, 1.1), (-2.2, 4.8, 0.3, 0.9, 1.2)], PR); k.ogredome(-4.8, 1.0, 2.1, 32); k.ogredome(5.0, 0.6, 2.2, -32); k.ogrepost(-1.6, 2.8, 3.0); k.ogrepost(2.6, 2.8, 2.6)
    for x, y, h, r, a, b in ((-7.6, 3.6, 7.4, 0.8, 2.8, 0.4), (7.8, 3.6, 8.0, 0.85, -3.0, 0.4), (-5.0, 5.4, 8.4, 0.85, 1.6, 0.6), (5.2, 5.6, 7.6, 0.8, -1.8, 0.6), (-8.6, -0.8, 4.8, 0.6, 1.7, -0.6), (8.6, -1.2, 5.2, 0.6, -1.6, -0.6), (-5.4, -3.6, 3.2, 0.45, 1.3, -0.4), (5.6, -4.0, 3.0, 0.45, -1.2, -0.4), (-2.2, -4.8, 1.9, 0.35, 0.7, -0.2)): k.blade(x, y, h, r, (a, b))
    k.skull(1.4, -2.6, 0, 0.5, -24); k.fire(-0.8, -1.0, 0.9); return k

def bladespires():
    """The Blade's Edge itself: dark thorns of rock in clumps, leaning every way out of heaped stone, one straight one far over the rest."""
    k = Out('lm_blade_thorns', 182)
    for x, y, h, r, a, b, n in ((0.2, 2.6, 9.4, 1.0, 0.3, 0.2, 3), (-3.6, 3.0, 6.8, 0.85, -2.0, 0.6, 3), (3.9, 3.4, 6.4, 0.85, 2.2, 0.6, 3), (-6.2, 0.2, 4.4, 0.6, -1.8, -0.4, 2), (6.4, 0.4, 4.8, 0.65, 1.8, -0.4, 2), (-2.0, 5.6, 6.6, 0.75, -0.8, 1.0, 1), (2.4, 5.8, 7.0, 0.75, 1.0, 1.0, 1), (-2.4, -1.6, 2.6, 0.45, -0.9, -0.6, 2), (2.8, -2.0, 3.0, 0.5, 1.1, -0.6, 2), (-5.0, -3.4, 1.9, 0.36, -0.7, -0.2, 1), (5.2, -3.8, 1.7, 0.36, 0.6, -0.2, 1)): k.blade(x, y, h, r, (a, b), DARKBLADE, n)
    k.boulders([(-1.9, 1.6, 0.2, 1.3, 0.9), (2.0, 1.8, 0.2, 1.4, 0.8), (-4.8, 1.8, 0.1, 1.2, 0.8), (5.0, 2.0, 0.1, 1.2, 0.8), (0.2, 0.6, 0, 0.9, 0.7), (-0.8, -3.6, 0, 0.5, 0.7), (3.8, -0.6, 0, 0.6, 0.7)], DARKBLADE); return k

def bloodring():
    """The Ring of Blood: a trampled ring fenced in bowed planks between sharpened stakes, crossed scarecrows of black feathers, a pyre
    in a crown of tusks."""
    k = Out('lm_blood_fence', 183); DIRT = Paint('#5e4a34', top='#76604a', dark=0.8, blotch=0.4); STAIN = P('#5a1c16', '#6a241c', 0.9, 0.2); BLACKF = P('#1e1a1c', '#322c2e', 0.6, 0.3); C = (0, 1.0); R = 5.6; k.cyl(R * 0.97, R * 0.9, 0.08, (*C, 0), n=22, paint=DIRT, jitter=0.02)
    for i in range(20):
        a, b = math.radians(-62 + 304 / 20 * i), math.radians(-62 + 304 / 20 * (i + 1)); p, q = Vector((math.cos(a) * R, C[1] + math.sin(a) * R, 0)), Vector((math.cos(b) * R, C[1] + math.sin(b) * R, 0)); o = Vector((math.cos(a), math.sin(a), 0)); h = 1.9 + 0.35 * (i % 3) / 2
        k.tube([p - Vector((0, 0, 0.1)), p + o * 0.12 + Vector((0, 0, h * 0.8)), p + o * 0.2 + Vector((0, 0, h))], [0.17, 0.14, 0.02], TIMBER, n=6); k.ring(0.19, 1.0, 0.16, (p.x + o.x * 0.08, p.y + o.y * 0.08), n=7, paint=LASH)
        [k.fin([p + Vector((0, 0, z + k.r.uniform(-0.06, 0.06))), (p + q) / 2 + o * 0.1 + Vector((0, 0, z - 0.05)), q + Vector((0, 0, z + k.r.uniform(-0.06, 0.06)))], [0.36] * 3, [0.1] * 3, OLDWOOD if (i + j) % 3 else PLANK, side=(0, 0, 1)) for j, z in enumerate((0.45, 0.9, 1.35))]
    def crow(x, y, h, turn):
        m = k.mark(); k.cyl(0.13, 0.11, h, (0, 0.1, 0), n=6, paint=P('#4a5058', '#5e646c'))
        for s in (-1, 1):
            for e in (-1, 1):
                for j in range(4): t = 0.35 + j * 0.28; X, Z = s * t * 0.95, h * 0.72 + e * t * 0.85; k.fin([(X * 0.4, 0, h * 0.72 + (Z - h * 0.72) * 0.4), (X, -0.08, Z), (X + s * (0.3 + 0.06 * j), -0.05, Z + e * 0.2 - 0.16)], [0.36, 0.46, 0.04], [0.14, 0.12, 0.04], BLACKF, side=(e * 0.7, 0, -s * 0.7))
        k.ball(0.42, (0, -0.05, h * 0.72), scale=(1, 0.5, 1.2), paint=BLACKF, sub=1, jitter=0.08); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
    crow(-3.6, -5.2, 2.9, 14); crow(3.6, -5.2, 2.9, -14); crow(-5.6, 5.6, 3.2, 20); crow(5.8, 5.4, 3.2, -20); X, Y = 0, 1.2
    k.fire(X, Y, 1.5); [k.tube(spline([(X + math.cos(a) * 1.5, Y + math.sin(a) * 1.5, 0), (X + math.cos(a) * 2.0, Y + math.sin(a) * 2.0, 0.8), (X + math.cos(a) * 1.8, Y + math.sin(a) * 1.8, 1.8)], 3), [0.22, 0.21, 0.19, 0.16, 0.12, 0.07, 0.01], TUSK, n=6) for a in (math.radians(20 + 36 * i) for i in range(10)) if math.sin(a) > -0.75]
    for x, y, r in ((-2.8, -1.0, 0.6), (2.6, -0.6, 0.45), (3.0, 3.6, 0.5), (-1.0, -2.8, 0.4)): k.cyl(r, r * 0.8, 0.05, (x, y, 0.06), n=9, paint=STAIN, jitter=0.06)
    k.skull(-3.2, 2.6, 0.05, 0.32, 30); k.skull(2.0, -2.2, 0.05, 0.28, -20); return k

def trials():
    """The Ring of Trials: two round towers of rough fieldstone with tusks at their heads, a great open gable of timber between them hung
    with orange hides and red curtains, plank fences run out to each side."""
    F = Stone('#6e6a68', '#5e5a5a', '#7e7a76', '#8a8580', '#4c4848', '#343030'); k = Out('lm_trial_ring', 184, F); X, Y = 4.3, 2.6
    for s in (-1, 1):
        k.drum(2.0, 1.6, 0, 3.4, 5, n=10, at=(s * X, Y), proud=0.2); k.drum(1.75, 2.0, 3.4, 4.7, 2, n=10, at=(s * X, Y), proud=0.18); k.ring(2.1, 3.3, 0.24, (s * X, Y), n=14, paint=TIMBER_D); k.cyl(1.8, 1.8, 0.1, (s * X, Y, 4.62), n=12, paint=OLDWOOD)
        for a in (-100, -20, 60, 140): t = math.radians(a + (0 if s > 0 else 40)); k.tube(spline([(s * X + math.cos(t) * 1.8, Y + math.sin(t) * 1.8, 4.0), (s * X + math.cos(t) * 2.4, Y + math.sin(t) * 2.4, 4.7), (s * X + math.cos(t) * 2.1, Y + math.sin(t) * 2.1, 5.9)], 3), [0.26, 0.25, 0.22, 0.18, 0.13, 0.07, 0.01], TUSK, n=7)
        k.tube([(s * 3.0, Y - 1.9, 0), (s * 2.7, Y - 1.9, 4.4)], [0.26, 0.2], TIMBER, n=7); k.tube([(s * 4.6, Y - 2.0, 4.1), (0, Y - 2.0, 6.6)], 0.22, TIMBER, n=7); k.tube([(s * 4.6, Y + 1.2, 4.1), (0, Y + 1.2, 6.6)], 0.2, TIMBER, n=7); [k.tube([(s * q, Y - 2.1, 6.6 - q * 0.54), (s * q, Y + 1.3, 6.6 - q * 0.54)], 0.12, TIMBER_D, n=5) for q in (1.2, 2.4, 3.6)]
        k.fin([(s * 2.4, Y - 2.1, 3.5), (s * 2.1, Y - 2.2, 2.4), (s * 2.5, Y - 2.15, 1.0)], [1.1, 0.7, 0.8], [0.1] * 3, RAGRED); k.banner(s * 6.6, -1.4, 3.4, REDCLOTH, 0.8)
        for j, (a, b) in enumerate((((s * 6.4, 1.8), (s * 7.6, -0.4)), ((s * 7.6, -0.4), (s * 6.4, -3.0)), ((s * 6.4, -3.0), (s * 3.8, -4.4)))):
            p, q = Vector((*a, 0)), Vector((*b, 0)); n = round((q - p).length / 0.42); [k.box((0.38, 0.14, k.r.uniform(1.0, 1.5)), p + (q - p) * ((i + 0.5) / n), rot=(k.r.uniform(-4, 4), k.r.uniform(-5, 5), math.degrees(math.atan2(q.y - p.y, q.x - p.x))), paint=OLDWOOD if i % 3 else PLANK) for i in range(n)]; k.tube([p + Vector((0, 0, 0.8)), q + Vector((0, 0, 0.8))], 0.08, TIMBER_D, n=5)
    # (The hides slung under the gable, sagging, and the wall behind with its door.)
    for y, z, w, p in ((Y - 1.7, 4.9, 4.6, OGOR), (Y - 0.2, 4.5, 4.8, OGRED)):
        N = 8; v = []
        for s in (0, 0.08): v += [((i / N - 0.5) * w, y + d, z - 1.0 * math.sin(i / N * math.pi) * q - 0.3 * (1 - q) + s) for d, q in ((-0.5, 0.75), (0.5, 0.5), (1.4, 0.3)) for i in range(N + 1)]
        M = N + 1; f = [[r * M + i, r * M + i + 1, r * M + M + i + 1, r * M + M + i] for r in range(2) for i in range(N)]; f += [[3 * M + q for q in reversed(g)] for g in f]; rim = list(range(M)) + [M + N, 2 * M + N] + [2 * M + i for i in range(N - 1, -1, -1)] + [M]; k.mesh(v, f + [[b, a, 3 * M + a, 3 * M + b] for a, b in zip(rim, rim[1:] + rim[:1])], p)
    k.box((5.4, 0.7, 3.0), (0, Y + 0.8, 0), paint=P('#7a6248', '#927858', 0.75, 0.3)); k.box((5.6, 0.9, 0.24), (0, Y + 0.8, 2.9), paint=TIMBER_D); k.box((1.5, 0.3, 2.1), (0, Y + 0.38, 0), paint=VOID); [k.box((0.26, 0.4, 2.4), (s * 0.9, Y + 0.36, 0), paint=TIMBER) for s in (-1, 1)]; k.tusk(-0.9, Y - 0.1, 1.6, (0.5, 0), 0.17, 1); k.tusk(0.9, Y - 0.1, 1.6, (-0.5, 0), 0.17, 1)
    k.cyl(0.09, 0.07, 2.0, (0, Y - 2.0, 6.5), n=6, paint=TIMBER_D); k.prism([(0.08, 8.3), (0.95, 8.25), (0.85, 7.6), (0.08, 7.55)], Y - 2.03, Y - 1.97, INK); k.cyl(3.4, 3.2, 0.07, (0, -2.0, 0), n=18, paint=Paint('#8a7048', top='#a48858', dark=0.85, blotch=0.4)); return k

ALL = { 'ruin': ruin, 'twinspire': twinspire, 'telhamat': telhamat, 'telredor': telredor, 'tomb': tomb, 'auchindoun': auchindoun, 'halaa': halaa, 'shattrath': shattrath, 'veil': veil, 'terokk': terokk, 'brokenhuts': brokenhuts, 'nagashrines': nagashrines,
    'coilfang': coilfang, 'coilpump': coilpump, 'sporeggar': sporeggar, 'greatshrooms': greatshrooms, 'deadshrooms': lambda: greatshrooms('lm_mire_giants', True, 185), 'spawnglen': spawnglen, 'shroomcave': shroomcave, 'ogrehall': ogrehall, 'warmaul': warmaul,
    'gruul': gruul, 'bladespires': bladespires, 'bloodring': bloodring, 'trials': trials }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
