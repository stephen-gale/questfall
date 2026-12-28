# The bridges you walk over (src/engine/maps/bridges.ts; the census, with WoW's pictures of each: docs/bridges.md). One model for each kind and length,
# `lm_bridge_<kind>_<long>`: along Y, its two ends at y ± long / 2, its deck as high as `deckHeight` says from the kind's row in bridges.json, which the game
# lifts whoever's on it by: so change a deck there, never here. What stands over the deck is a model of its own (`_top`), as it turns to glass over you.
#
#   python scripts/blender/lm_bridges.py <out> [kind ...] && node scripts/landmarks.mjs <out>
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from quelkit import *
KINDS = json.load(open(os.path.join(os.path.dirname(__file__), '../../src/engine/maps/bridges.json')))

LAKE = Stone('#7e8288', '#6e737a', '#8e9092', '#9a9a96', '#666c76', '#4a4c50'); PALE_S = Stone('#7e7c76', '#716f6a', '#8b8880', '#918d84', '#63625f', '#474644')
PAVE = [P('#94785c', None, 0.95, 0.25, var='#80664e'), P('#836850', None, 0.95, 0.25, var='#94785c'), P('#a2866a', None, 0.95, 0.25, var='#8c705a')]; PAVEJ = P('#4c3c30', None, 0.95, 0.1)
PAVEP = [P('#746c60', None, 0.95, 0.25, var='#655e54'), P('#696156', None, 0.95, 0.25, var='#746c60'), P('#80776a', None, 0.95, 0.25, var='#6e665a')]
REDWOOD = P('#4c3024', '#5e3e2e', 0.85, 0.35, var='#3e261c'); REDWOOD_D = P('#36221a', '#463024', 0.8, 0.3); BLOND = P('#6e563e', '#84694c', 0.85, 0.35, var='#5e4833'); BLOND_D = P('#574330', '#6a543c', 0.8, 0.3); BLOND_L = P('#786046', '#8e7454', 0.85, 0.3, var='#68523a')
ELFWOOD = P('#46323e', '#5c4450', 0.8, 0.3, var='#382834'); ELFWOOD_L = P('#6c5060', '#826474', 0.8, 0.25); ELFBLUE = [P('#3c4c5c', None, 0.95, 0.35, var='#33414f'), P('#465666', None, 0.95, 0.35, var='#3c4c5c')]
ELFDECK = P('#54404a', '#64505a', 0.85, 0.3, var='#463440')
HEMP = P('#84724e', '#9c875e', 0.8, 0.25); JWOOD = P('#7a6040', '#92754e', 0.85, 0.35, var='#665034'); JWOOD_D = P('#54402a', '#6a5236', 0.8, 0.3); JSTONE = Stone('#7c7864', '#6f6b59', '#888470', '#8e8a76', '#646050', '#464336')
QSTONE = Stone('#7c776f', '#706c66', '#868277', '#8b867c', '#66635d', '#4e4b45'); QPAVE = [P('#736d61', None, 0.95, 0.2), P('#696358', None, 0.95, 0.2), P('#7c766a', None, 0.95, 0.2)]
ROOTY = Paint('#4c3c2c', top='#6a5a3c', dark=0.6, blotch=0.4, var='#4e5a2e'); MOSSR = Paint('#4e6430', top='#6c8040', dark=0.6, blotch=0.4, smooth=True); RSTONE = Stone('#8e9298', '#80858c', '#9ca0a2', '#a6a8a8', '#70757c', '#53565c'); LAMPC = lit('#58b8f0', '#2888d0', 0.42)
LOGS = P('#6a4a30', '#805c3e', 0.8, 0.35, var='#583c26'); LOGS_D = P('#4a3322', '#5c4230', 0.8, 0.3); LOGS_E = P('#b08c5c', '#c49e6c', 0.9, 0.2)
BOGPLANK = P('#645842', '#77694f', 0.85, 0.35, var='#534934'); BOGPLANK_D = P('#40392c', '#514938', 0.8, 0.3); LAMPO = lit('#f0b060', '#c07820', 0.42)
TIT = Stone('#6e6272', '#625866', '#7a6e7c', '#867a86', '#584e5e', '#3e3644'); TITPAVE = [P('#6c5a62', None, 0.95, 0.2), P('#5e4e56', None, 0.95, 0.2), P('#78666c', None, 0.95, 0.2)]; TITGOLD = P('#a07c42', '#c89c58', 0.8, 0.25, var='#80602e')
BANK = Paint('#76706a', top='#938c80', dark=0.6, blotch=0.35, var='#665f58'); BANKD = Paint('#5a565c', top='#77727a', dark=0.6, blotch=0.35, var='#4c484e')

# The dungeons' (2026-12-28): Coilfang's copper and olive plate and rust-red decks, the Amani's and Drakkari's grey stone, Blackrock's black iron, Naxxramas's rusted pipe.
CF_COPPER = P('#a04a22', '#c8683a', 0.75, 0.3, var='#7e3818'); CF_COPPER_D = P('#5e2a16', '#7a3a20', 0.75, 0.3); CF_OLIVE = [P('#3a4c30', None, 0.95, 0.3, var='#304028'), P('#445636', None, 0.95, 0.3, var='#3a4c30')]; SEAWEED = P('#2c4a3e', '#3e6452', 0.75, 0.3); BOSS = P('#d2622a', '#f08a4c', 0.8, 0.2)
CF_RUST = [P('#6e3826', None, 0.95, 0.35, var='#5c2e20'), P('#7c422c', None, 0.95, 0.35, var='#6a3624'), P('#64321f', None, 0.95, 0.35, var='#54291b')]; CF_RUST_L = P('#8e5236', '#aa6a48', 0.8, 0.3); CF_RUST_D = P('#42201a', '#582e22', 0.8, 0.3); LAMPT = lit('#58e8d8', '#209888', 0.42); BRONZE = P('#7a7038', '#a09a54', 0.8, 0.3, var='#646030')
AMANI = Stone('#74767a', '#66696e', '#82847f', '#8e9088', '#5c5f64', '#3e4044'); AMANIP = [P('#6a6c6e', None, 0.95, 0.3, var='#5c5f60'), P('#5e6164', None, 0.95, 0.3, var='#6a6c6e'), P('#787a76', None, 0.95, 0.3, var='#66685f')]
IRON = P('#34302e', '#524a44', 0.8, 0.25); IRON_D = P('#24201e', '#383230', 0.8, 0.25); PIPE = P('#5a5648', '#767060', 0.75, 0.4, var='#6e4c34'); PIPE_D = P('#3c3a34', '#545046', 0.75, 0.3); GRATE = P('#4c4a44', None, 0.95, 0.3, var='#5c4838')
SPIREW = [P('#7a4630', '#925a3e', 0.85, 0.35, var='#643826'), P('#6a3c2a', '#824e38', 0.85, 0.35)]; SPIREW_D = P('#4a2a20', '#60382a', 0.8, 0.3)
KRAULW = [P('#7c6c5c', '#978672', 0.85, 0.35, var='#665848'), P('#6e5f52', '#887866', 0.85, 0.35)]; KRAULP = P('#5a3c2a', '#755240', 0.8, 0.35, var='#482e20'); KRAULR = P('#7e2a20', '#9a3a2c', 0.8, 0.3); KRAULV = P('#7a68a8', '#9a88c8', 0.85, 0.2)
BOTD = [P('#5a4a9a', '#6e5eb0', 0.9, 0.2), P('#52438e', '#6656a6', 0.9, 0.2)]; BOTF = [P('#453a7c', '#54488e', 0.85, 0.3), P('#4c4086', '#5b4f98', 0.85, 0.3)]; BOTV = P('#8474c8', None, 0.95, 0.1); BOTK = P('#7c749a', '#9890b4', 0.85, 0.2); BOTL = P('#a8a0c2', '#bcb4d2', 0.95, 0.1); BOTS = P('#3a3068', '#463a78', 0.8, 0.2); BOTC = lit('#ff7ad0', '#d83ca8', 0.42)

class Bridge(Quel):
    def __init__(self, kind, long, seed, stone=LAKE, part=''):
        super().__init__(f'lm_bridge_{kind}_{long}{part}', seed, stone); K = KINDS[kind]; self.long, self.w, self.half = long, K['wide'], long / 2; self.K = K
    def z(self, t):
        """How high the deck is at y = t (as `deckHeight`)."""
        u = min(1, max(0, t / self.long + 0.5)); e = min(1, min(u, 1 - u) / self.K['ramp']); q = 4 * u * (1 - u); return self.K['rise'] * e * (2 - e) - self.K['sag'] * q * q
    def tilt(self, t): return math.degrees(math.atan2(self.z(t + 0.05) - self.z(t - 0.05), 0.1))
    def ts(self, a, b, step): n = max(1, round((b - a) / step)); return [a + (b - a) * i / n for i in range(n + 1)]
    def bar(self, a, b, x0, x1, lo, hi, paint, step=1.2):
        """Something square run along with the deck, from `lo` to `hi` over it."""
        T = self.ts(a, b, step); v = [p for t in T for p in ((x0, t, self.z(t) + lo), (x1, t, self.z(t) + lo), (x1, t, self.z(t) + hi), (x0, t, self.z(t) + hi))]; n = len(T)
        return self.mesh(v, [[0, 1, 2, 3], [4 * n - 4 + i for i in range(4)]] + [[4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j] for i in range(n - 1) for j in range(4)], paint)
    def rail(self, a, b, x, h, r, paint, step=1.2, n=6, sag=0.0): T = self.ts(a, b, step); self.tube([(x, t, self.z(t) + h - sag * 4 * (t - a) * (b - t) / (b - a) ** 2) for t in T], r, paint, n=n)
    def plank(self, t, wide, x0, x1, paint, h=0.1, up=0.0, skew=0.0, roll=0.0):
        """A board across the deck, its top `up` over it."""
        self.box((x1 - x0, wide, h), ((x0 + x1) / 2, t, self.z(t) - h + up), rot=(self.tilt(t), roll, skew), paint=paint)
    def boards(self, a, b, half, paints, wide=0.42, gap=0.05, ragged=0.12, lift=0.0, h=0.1):
        t = a
        while t < b - 0.05: w = min(wide * self.r.uniform(0.85, 1.15), b - t); e = self.r.uniform(-ragged, ragged); self.plank(t + w / 2, w, -half + e, half + e * 0.6, self.r.choice(paints), h, lift + self.r.uniform(-0.02, 0.012), self.r.uniform(-1, 1) * ragged * 8); t += w + gap
    def paving(self, half, tones, joint, a=None, b=None, course=0.8, across=5):
        """Long bricks laid across the deck, course by course."""
        a, b = -self.half if a is None else a, self.half if b is None else b; self.bar(a, b, -half, half, -0.3, -0.05, joint); T = self.ts(a, b, course); spots = []
        for i, (p, q) in enumerate(zip(T, T[1:])):
            j = -0.5 if i % 2 else 0.0
            while j < across:
                x0, x1 = -half + max(0, j) / across * 2 * half, -half + min(across, j + 1) / across * 2 * half; j += 1; e = -0.05
                spots.append(([Vector((x0, p, self.z(p) + e)), Vector((x1, p, self.z(p) + e)), Vector((x1, q, self.z(q) + e)), Vector((x0, q, self.z(q) + e))], Vector((0, 0, 1)), 0.05 * self.r.uniform(0.5, 1.15)))
        self._blocks(spots, tones)
    def arches(self, half, piers, thick=0.45, pier=0.8, shore=5.0, rows=3, foot=None):
        """The stonework under it: round-headed arches between its piers, solid at the banks, faced with blocks."""
        P_ = [-self.half + shore, *piers, self.half - shore]
        def under(t):
            for a, b in zip(P_, P_[1:]):
                p, q = a + pier * 0.5, b - pier * 0.5
                if p < t < q: u = (t - (p + q) / 2) / ((q - p) / 2); top = min(self.z(t), self.z((p + q) / 2)) - thick; return max(-0.7, -0.4 + (top + 0.4) * max(0, 1 - u * u) ** 0.5)
            return -0.7
        T = self.ts(-self.half, self.half, 0.5)
        for a, b in zip(T, T[1:]):
            m = (a + b) / 2; lo = under(m); self.mesh([(s * (half - 0.08), t, z) for t, zz in ((a, (lo, self.z(a) - 0.06)), (b, (lo, self.z(b) - 0.06))) for s in (-1, 1) for z in zz], [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]], self.st.joint)
        spots = []; T = self.ts(-self.half, self.half, 0.95)
        for s in (-1, 1):
            for a, b in zip(T, T[1:]):
                la, lb = under(a), under(b); ha, hb = self.z(a) - 0.04, self.z(b) - 0.04; n = max(1, min(rows, round((max(ha - la, hb - lb)) / 0.55)))
                for i in range(n):
                    q = [Vector((s * (half - 0.06), a, la + (ha - la) * i / n)), Vector((s * (half - 0.06), b, lb + (hb - lb) * i / n)), Vector((s * (half - 0.06), b, lb + (hb - lb) * (i + 1) / n)), Vector((s * (half - 0.06), a, la + (ha - la) * (i + 1) / n))]
                    spots.append((q if s > 0 else q[::-1], Vector((s, 0, 0)), 0.09))
        self._blocks(spots, self.st.tones)
        for t in piers:
            for s in (-1, 1): h = self.z(t) - 0.25; self.box((1.0, 1.0, h * 0.72 + 0.7), (s * half, t, -0.7), rot=(0, 0, 45), paint=foot or self.st.foot, taper=0.86); self.cyl(0.62, 0.05, 0.42, (s * half, t, h * 0.72), rot=(0, 0, 0), n=4, paint=self.st.trim)
    def parapet(self, a, b, s, h=0.85, thick=0.5, cap=True, x=None, length=1.15):
        """A low wall of blocks along one side, flat stones along its top."""
        x = (self.w + 0.24 if x is None else x) * s; T = self.ts(a, b, length); spots = []; self.bar(a, b, x - thick / 2, x + thick / 2, -0.35, h, self.st.joint)
        for i, (p, q) in enumerate(zip(T, T[1:])):
            for face in (-1, 1):
                X = x + face * thick / 2; v = [Vector((X, p, self.z(p) - 0.1)), Vector((X, q, self.z(q) - 0.1)), Vector((X, q, self.z(q) + h)), Vector((X, p, self.z(p) + h))]; spots.append((v if face > 0 else v[::-1], Vector((face, 0, 0)), 0.06))
            if cap: m = (p + q) / 2; self.box((thick + 0.26, (q - p) * 0.96, 0.2), (x, m, self.z(m) + h - 0.02 + self.r.uniform(-0.02, 0.03)), rot=(self.tilt(m), 0, 0), paint=self.r.choice([self.st.trim, *self.st.tones]))
        self._blocks(spots, self.st.tones)
    def pier_end(self, s, e, w=0.95, h=1.3, x=None, cap=0.35):
        """The square stone standing at a rail's end."""
        x = (self.w + 0.3 if x is None else x) * s; t = e * (self.half - w / 2); self.box((w, w, h + 0.4), (x, t, self.z(t) - 0.4), paint=self.st.tones[(e + s) % 3]); self.box((w + 0.22, w + 0.22, 0.2), (x, t, self.z(t) + h - 0.05), paint=self.st.trim)
        if cap: self.cyl(w * 0.66, 0.04, cap, (x, t, self.z(t) + h + 0.14), n=4, paint=self.st.trim, rot=(0, 0, 45))
    def banks(self, paint=BANK, r=0.62):
        """Boulders heaped against its ends on either side (the game stops you there: `layBridge`, world.ts)."""
        for s in (-1, 1):
            for e in (-1, 1):
                for i in range(5): t = self.half - 1.5 - 1.42 * i; q = r * self.r.uniform(0.95, 1.25) * (1.15 if i in (1, 2) else 0.95); self.rock(q, (s * (self.w + 1.05 + self.r.uniform(0, 0.18)), e * t, 0.05), scale=(0.95, 1.2, 0.82 + 0.25 * self.z(t)), paint=paint, rough=0.24, sub=2 if i in (1, 2) else 1)
                for i in range(3): self.rock(r * self.r.uniform(0.35, 0.6), (s * (self.w + 1.9 + self.r.uniform(-0.1, 0.4)), e * (self.half - 2.4 - 2.0 * i), 0.02), paint=paint)

def lakeshire(k):
    """Lakeshire's: a long low arch paved in tan brick between grey walls; two great many-sided bastions standing out of the lake on its sides, a crumbled lion on one;
    where it has fallen in, patched with dark red planks under long nailed beams."""
    W = k.w; H = k.half; k.paving(W, PAVE, PAVEJ, across=6); k.arches(W + 0.35, [-15, -7.5, 0, 7.5, 15], rows=3)
    # The bastions: one each side, and the walls broken where they join and where the planks are.
    gaps = {1: [(-5.6, -1.4), (-11.6, -6.6)], -1: [(3.4, 7.6), (9.0, 13.6)]}
    for s, gg in gaps.items():
        t = -H + 0.9
        for a, b in sorted(gg): k.parapet(t, a, s) if a - t > 0.5 else None; t = b
        k.parapet(t, H - 0.9, s)
        [k.pier_end(s, e, 1.15, 1.05, cap=0) for e in (-1, 1)]
    for s, t0 in ((1, -3.5), (-1, 5.5)):
        X, R = s * (W + 2.1), 2.75; top = k.z(t0); k.drum(R + 0.2, R, -0.8, top - 0.05, 5, n=16, at=(X, t0), proud=0.1); k.cyl(R - 0.06, R - 0.06, 0.12, (X, t0, top - 0.09), n=8, paint=k.st.tones[1])
        for i in range(8):   # its rim, open to the deck and broken here and there
            a = (i + 0.5) / 8 * math.tau; c = math.cos(a) * s
            if c < -0.6: continue
            h = 0.85 if i % 3 else 0.42; m = k.mark(); k.box((0.5, 2 * R * math.sin(math.pi / 8) * 0.98, h), (R * 0.94 - 0.2, 0, 0), paint=k.st.tones[i % 3]); k.box((0.72, 2 * R * math.sin(math.pi / 8) * 1.02, 0.2), (R * 0.94 - 0.2, 0, h - 0.02), paint=k.st.trim) if h > 0.5 else None; k.at(m, X, t0, top - 0.02, math.degrees(a))
        for i in range(9): k.box((k.r.uniform(0.35, 0.75), k.r.uniform(0.3, 0.55), k.r.uniform(0.4, 0.62)), (s * (W + 0.22 + k.r.uniform(-0.05, 0.4)), t0 - 2.1 + 4.2 * i / 8, k.z(t0) - 0.05), rot=(k.r.uniform(-10, 10), k.r.uniform(-10, 10), k.r.uniform(-40, 40)), paint=k.st.tones[i % 3])   # fallen stones where the wall was
    # The lion: a sitting beast of grey stone, its head half gone, on the first bastion.
    m = k.mark(); G = k.st.trim; k.box((1.1, 1.5, 0.45), (0, 0, 0), paint=k.st.foot); k.fin([(0, 0.45, 0.4), (0, 0.3, 1.0), (0, -0.1, 1.6), (0, -0.3, 1.95)], [0.42, 0.42, 0.36, 0.25], [0.5, 0.45, 0.36, 0.25], G); k.ball(0.36, (0, -0.42, 2.02), scale=(0.95, 1.05, 0.95), paint=G, sub=2, jitter=0.06); k.ball(0.2, (0, -0.76, 1.92), scale=(0.9, 1, 0.8), paint=G, sub=1); k.ball(0.5, (0, -0.2, 1.8), scale=(1, 0.72, 1), paint=k.st.tones[0], sub=2, jitter=0.1)
    for q in (-1, 1): k.tube([(q * 0.24, -0.4, 1.4), (q * 0.27, -0.55, 0.45)], [0.15, 0.12], G, n=6); k.ball(0.17, (q * 0.27, -0.66, 0.5), scale=(1, 1.4, 0.7), paint=G, sub=1); k.ball(0.3, (q * 0.36, 0.25, 0.65), scale=(0.7, 1.2, 1), paint=G, sub=1); k.cyl(0.1, 0.02, 0.18, (q * 0.22, -0.34, 2.3), n=5, paint=G)
    k.at(m, W + 3.1, -3.7, k.z(-3.5), 62, 0.95)
    # Planks: laid anyhow over the holes, their ends out past the broken edge, long beams nailed over them.
    for s, a, b, x0, x1 in ((1, -11.6, -6.6, 0.2, W + 0.95), (-1, 9.0, 13.6, -W * 0.75, W + 0.9)):
        t = a
        while t < b: w = k.r.uniform(0.42, 0.56); e0, e1 = k.r.uniform(-0.3, 0.3), k.r.uniform(-0.25, 0.25); xs = sorted((s * (x0 + e0), s * (x1 + e1))); k.plank(t + w / 2, w, *xs, k.r.choice([REDWOOD, REDWOOD, REDWOOD_D]), 0.12, 0.055 + k.r.uniform(-0.015, 0.02), k.r.uniform(-4, 4)); t += w + 0.03
        for u, d in ((s * (x0 + 0.9), 1.2), (s * (W - 0.25), -0.8)):
            p, q = Vector((u - d * 0.35, a - 0.5, k.z(a - 0.5) + 0.05)), Vector((u + d * 0.35, b + 0.5, k.z(b + 0.5) + 0.05)); m_ = (p + q) / 2; k.tube([p, (m_.x, m_.y, k.z(m_.y) + 0.1), q], 0.1, REDWOOD_D, n=4); [k.ball(0.07, p.lerp(q, f) + Vector((0, 0, 0.13)), paint=k.st.trim, sub=1) for f in (0.12, 0.37, 0.62, 0.87)]
        X = s * (W + 0.3)   # a rough rail where the wall's gone
        for t in (a + 0.1, (a + b) / 2, b - 0.1): k.box((0.26, 0.26, 1.35), (X, t, k.z(t) - 0.35), rot=(0, k.r.uniform(-5, 5), k.r.uniform(-20, 20)), paint=REDWOOD_D)
        k.tube([(X - 0.05 * s, a - 0.35, k.z(a) + 0.85), (X + 0.03, (a + b) / 2, k.z((a + b) / 2) + 0.72), (X, b + 0.4, k.z(b) + 0.9)], 0.1, REDWOOD, n=4)
        for t in (a + 0.6, b - 0.6): k.tube([(s * (W + 0.75), t, -0.7), (s * (W + 0.6), t, k.z(t) - 0.1)], 0.16, REDWOOD_D, n=6)
    k.banks(BANK, 0.7)

def stone(k):
    """The Alliance's stone road bridge (Theramore, Menethil Harbor, the Thondroril): the same brick between low pale walls, a square capped pier at each end and midway."""
    k.paving(k.w, PAVEP, PAVEJ, across=5); k.arches(k.w + 0.35, [-5.5, 5.5], rows=3)
    for s in (-1, 1):
        k.parapet(-k.half + 0.9, k.half - 0.9, s, 0.8)
        for t in (-5.5, 5.5): X = s * (k.w + 0.3); k.box((0.95, 0.95, 1.5), (X, t, k.z(t) - 0.4), paint=k.st.tones[1]); k.box((1.18, 1.18, 0.2), (X, t, k.z(t) + 1.05), paint=k.st.trim); k.cyl(0.62, 0.04, 0.34, (X, t, k.z(t) + 1.24), n=4, rot=(0, 0, 45), paint=k.st.trim)
        for e in (-1, 1): k.pier_end(s, e, 1.05, 1.15)
    k.banks(BANK, 0.68)

def frame(k, dark, piles, r=0.17, x=None):
    """Two beams under a deck of boards, and the piles they lie on."""
    x = x or k.w - 0.35
    for s in (-1, 1): k.bar(-k.half + 0.3, k.half - 0.3, s * x - 0.17, s * x + 0.17, -0.48, -0.1, dark)
    for t in piles:
        k.box((2 * x + 1.0, 0.32, 0.3), (0, t, k.z(t) - 0.74), paint=dark)
        for s in (-1, 1): k.tube([(s * (x + 0.22), t, -0.8), (s * x, t, k.z(t) - 0.5)], r, dark, n=7)
        if k.z(t) > 1.5: k.tube([(-x, t + 0.2, 0.1), (x, t + 0.2, k.z(t) - 0.6)], 0.08, dark, n=4)

def timber(k):
    """The Eastern Kingdoms' river bridge: a humped deck of boards between rows of thick posts, each cut to a point, two rails through them."""
    k.boards(-k.half, k.half, k.w + 0.12, [BLOND, BLOND, BLOND_D], 0.5, 0.05, 0.08); n = 9 if k.long > 28 else 7; T = k.ts(-k.half + 0.45, k.half - 0.45, (k.long - 0.9) / n); frame(k, BLOND_D, [t for i, t in enumerate(T) if 2 <= i <= n - 2 and i % 2 == (0 if n % 2 else 1)] or [0])
    for s in (-1, 1):
        X = s * (k.w + 0.2)
        for t in T: z = k.z(t) - 0.5; k.cyl(0.29, 0.25, 1.62, (X, t, z), n=8, paint=BLOND_L); k.cyl(0.33, 0.33, 0.14, (X, t, z + 1.5), n=8, paint=BLOND_D); k.cyl(0.29, 0.02, 0.4, (X, t, z + 1.63), n=8, paint=BLOND_L)
        for h, r in ((0.42, 0.1), (0.86, 0.12)): k.bar(T[0], T[-1], X - r * 0.7, X + r * 0.7, h - r, h + r, BLOND)
    k.banks(BANK, 0.6)

def elf(k):
    """The night elves' (Astranaar): a narrow steep hump, blue boards down its middle between dark violet ones, rails of carved posts leaning out, each drawn to a point."""
    k.boards(-k.half, k.half, k.w + 0.1, [ELFDECK], 0.6, 0.03, 0.02); k.boards(-k.half + 0.2, k.half - 0.2, k.w * 0.62, ELFBLUE, 0.6, 0.05, 0.02, 0.1, 0.12); T = k.ts(-k.half + 0.5, k.half - 0.5, 2.05); frame(k, ELFWOOD, [-7.5, 0, 7.5], 0.2)
    for s in (-1, 1):
        for q in (0.64, 1.0): k.bar(-k.half + 0.1, k.half - 0.1, s * k.w * q - 0.08, s * k.w * q + 0.08, -0.02, 0.09, ELFWOOD_L)
        X = s * (k.w + 0.16)
        for i, t in enumerate(T): z = k.z(t); big = i in (0, len(T) - 1); h = 1.75 if big else 1.2; k.fin([(X, t, z - 0.45), (X + s * 0.1, t, z + h * 0.45), (X + s * 0.32, t, z + h)], [0.3 if big else 0.22, 0.34 if big else 0.25, 0.03], [0.24 if big else 0.16, 0.24 if big else 0.16, 0.02], ELFWOOD); k.box((0.34, 0.34, 0.12), (X + s * 0.09, t, z + h * 0.42), paint=ELFWOOD_L)
        T2 = k.ts(T[0], T[-1], 0.7); k.tube([(X + s * 0.1, t, k.z(t) + 0.62) for t in T2], 0.11, ELFWOOD_L, n=6); k.tube([(X + s * 0.04, t, k.z(t) + 0.28 + 0.1 * math.sin(i * math.pi / 1.5)) for i, t in enumerate(T2)], 0.07, ELFWOOD, n=5)
    k.banks(BANKD, 0.62)

def rope(k):
    """The jungle's: pale blocks of old stone at either end, tall posts leaning back from it, boards hung between on ropes, sagging in the middle."""
    k.boards(-k.half + 4.6, k.half - 4.6, k.w, [JWOOD, JWOOD, JWOOD_D], 0.46, 0.13, 0.16)
    for e in (-1, 1):
        a, b = sorted((e * k.half, e * (k.half - 5.0))); T = k.ts(a, b, 0.8); k.paving(k.w + 0.1, k.st.tones, k.st.joint, a, b, 0.9, 4)
        for s in (-1, 1): k.bar(a, b, s * (k.w + 0.45) - 0.4, s * (k.w + 0.45) + 0.4, -2.6, 0.18, k.st.foot, 1.0)
        k.box((2 * k.w + 1.5, 0.9, k.z(e * (k.half - 5)) + 0.7), (0, e * (k.half - 5.1), -0.75), paint=k.st.tones[1]); k.bar(a, b, -k.w, k.w, -2.7, -0.28, k.st.joint)
        for s in (-1, 1):
            X = s * (k.w + 0.25)
            for j, (t, h) in enumerate(((k.half - 4.9, 3.1), (k.half - 0.7, 1.8))): t *= e; z = k.z(t); k.tube([(X, t, z - 0.8), (X + s * 0.12, t + e * 0.18, z + h * 0.55), (X + s * 0.3, t + e * 0.42, z + h)], [0.26, 0.22, 0.17], JWOOD_D, n=7); k.cyl(0.29, 0.29, 0.34, (X + s * 0.05, t + e * 0.05, z + 0.86), n=8, paint=HEMP); k.box((0.7, 0.7, 0.5), (X, t, z - 0.1), paint=k.st.trim) if j == 0 else None
            for h in (0.55, 1.0): k.tube([(X + s * 0.05, e * (k.half - 4.9), k.z(k.half - 4.9) + h), (X + s * 0.1, e * (k.half - 2.8), k.z(k.half - 2.8) + h * 0.8), (X + s * 0.05, e * (k.half - 0.7), k.z(k.half - 0.7) + h)], 0.06, HEMP, n=5)
            k.tube([(X + s * 0.3, e * (k.half - 4.5), k.z(k.half - 4.9) + 3.0), (X + s * 0.5, e * (k.half - 2.6), 1.2), (X + s * 0.6, e * (k.half - 1.2), 0.1)], 0.05, HEMP, n=4)
    A = k.half - 4.9
    for s in (-1, 1):
        X = s * (k.w + 0.12); k.rail(-A, A, X * 0.94, -0.12, 0.08, HEMP, 1.0, 5); k.rail(-A, A, X + s * 0.08, 1.05, 0.075, HEMP, 1.0, 5, 0.12); k.rail(-A, A, X + s * 0.05, 0.52, 0.055, HEMP, 1.0, 5, 0.08)
        T = k.ts(-A, A, 1.5); [k.tube([(X * 0.95, t, k.z(t) - 0.1), (X + s * 0.08, t, k.z(t) + 0.98)], 0.04, HEMP, n=4) for t in T[1:-1]]
    k.banks(BANK, 0.62)

def quel(k):
    """The high elves' (the Elrendar Crossing): one long shallow arch of pale stone, square posts and a rail along it, a crest of three carved scrolls in the middle of each side,
    a crook lamp burning blue at each corner."""
    k.paving(k.w, QPAVE, k.st.joint, across=4, course=1.0); k.arches(k.w + 0.3, [], 0.45, shore=5.5, rows=2)
    for s in (-1, 1):
        X = s * (k.w + 0.2); T = k.ts(-k.half + 0.5, k.half - 0.5, 2.6); k.bar(T[0], T[-1], X - 0.16, X + 0.16, 0.66, 0.86, k.st.trim); k.bar(T[0], T[-1], X - 0.1, X + 0.1, 0.24, 0.38, k.st.tones[1]); k.bar(-k.half, k.half, X - 0.24, X + 0.24, -0.12, 0.12, k.st.tones[0])
        for t in T: z = k.z(t); k.box((0.42, 0.42, 1.25), (X, t, z - 0.1), paint=k.st.tones[2], taper=0.86); k.box((0.52, 0.52, 0.14), (X, t, z + 1.1), paint=k.st.trim); k.cyl(0.3, 0.02, 0.28, (X, t, z + 1.22), n=4, rot=(0, 0, 45), paint=k.st.trim)
        for c, q in ((-2.6, 0.8), (0, 1.15), (2.6, 0.8)):   # the crest: a scrolled wave to each, curling in to the middle one
            z = k.z(c) + 0.75; k.fin([(X, c - 1.25 * q, z), (X, c - 0.6 * q, z + 0.52 * q), (X, c, z + 0.85 * q), (X, c + 0.6 * q, z + 0.52 * q), (X, c + 1.25 * q, z)], [0.2, 0.3, 0.38, 0.3, 0.2], [0.14, 0.18, 0.2, 0.18, 0.14], k.st.trim)
            for d in (-1, 1): k.tube([(X + s * 0.14, c + d * (0.62 + 0.3 * math.cos(a) * (1 - a / 9)) * q, z + 0.3 * q + 0.26 * math.sin(a) * (1 - a / 9) * q) for a in (i * 0.7 for i in range(9))], [0.08] * 8 + [0.03], k.st.foot, n=5)
        k.prism([(X - 0.18, k.z(0) - 1.0), (X + 0.18, k.z(0) - 1.0), (X + 0.18, k.z(0) - 0.1), (X - 0.18, k.z(0) - 0.1)], -0.6, 0.6, k.st.trim)
        for e in (-1, 1): k.crook(s * (k.w + 1.0), e * (k.half - 0.4), 1.15, 0 if s < 0 else 180, Look(k.st.trim, REDD, REDD, foot=k.st.foot))
    k.banks(BANK, 0.6)

def root(k):
    """The Draenei isles': a paved deck held in great twisted roots, moss on them, heaped rocks at the ends and a blue crystal burning on a stone at each corner."""
    k.paving(k.w, [P('#7c7468', None, 0.95, 0.3), P('#6e665c', None, 0.95, 0.3), P('#8a8174', None, 0.95, 0.3)], P('#4a4234', None, 0.95), across=4); k.bar(-k.half, k.half, -k.w - 0.1, k.w + 0.1, -0.6, -0.12, LOGS_D)
    for s in (-1, 1):
        X = s * (k.w + 0.26); T = k.ts(-k.half, k.half, 1.1)
        for ph, r, h, a in ((0, 0.34, 0.12, 0.2), (2.1, 0.27, 0.32, 0.24), (4.2, 0.2, 0.46, 0.26)): k.tube([(X + s * 0.1 + math.cos(i * 0.75 + ph) * a * 0.7, t, k.z(t) + h + math.sin(i * 0.75 + ph) * a) for i, t in enumerate(T)], [r * (0.55 + 0.45 * math.sin(math.pi * min(1, max(0.12, i / (len(T) - 1))) ** 0.8) + 0.1 * math.sin(i * 1.7)) for i in range(len(T))], ROOTY, n=7)
        for t in (-9, -4.4, 0.6, 5.2, 9.6): z = k.z(t); k.tube(spline([(X, t, z), (X + s * 0.35, t + 0.4, z - 0.5), (X + s * 0.15, t + 0.9, -0.1), (X + s * 0.6, t + 1.3, -0.8)], 3), [0.26, 0.2, 0.16, 0.14], ROOTY, n=6); k.ball(0.34, (X + s * 0.12, t - 0.6, z + 0.5), scale=(1.0, 1.7, 0.5), paint=MOSSR, sub=2, jitter=0.08)
        for e in (-1, 1): t = e * (k.half - 3.4); z = 0; x = s * (k.w + 1.35); k.box((0.7, 0.7, 1.5 + k.z(t)), (x, t, 0), paint=k.st.tones[0], taper=0.8); k.box((0.85, 0.85, 0.18), (x, t, 1.46 + k.z(t)), paint=k.st.trim); k.ball(0.3, (x, t, 1.95 + k.z(t)), scale=(0.8, 0.8, 1.35), paint=LAMPC, sub=1)
    k.banks(BANKD, 0.7)
def root_top(k):
    """The two round arches of old pale stone you go under, moss over them."""
    for e in (-1, 1):
        t = e * (k.half - 1.1); z = k.z(t); R = k.w + 0.75; n = 11
        for i in range(n):
            a = math.pi * (i + 0.5) / n; c, q = math.cos(a), math.sin(a); m = k.mark(); k.box((0.66, 0.78 + 0.1 * (i % 2), R * math.pi / n * 0.97), (0, 0, -R * math.pi / n / 2), paint=k.st.tones[i % 3]); k.group(m, rot=(0, 90 - math.degrees(a) - 90, 0)); k.group(m, loc=(c * R, t, z + 0.9 + q * R))
        for s in (-1, 1): k.box((0.85, 0.95, 1.5 + z), (s * R, t, -0.3), paint=k.st.foot)
        for a in (0.9, 1.5, 2.3): k.ball(0.4, (math.cos(a) * (R + 0.3), t, z + 0.9 + math.sin(a) * (R + 0.3)), scale=(1.4, 1.1, 0.5), paint=MOSSR, sub=2, jitter=0.1)
        k.tube(spline([(R + 0.4, t - 0.3, 0), (R + 0.35, t - 0.45, 1.6), (R * 0.8, t - 0.4, 3.0), (R * 0.2, t - 0.35, R + z + 1.2)], 3), [0.2, 0.17, 0.12, 0.03], ROOTY, n=6)

def log(k):
    """Northrend's: a deck of split logs, a whole trunk laid along each side for a rail and lashed to stub posts with rope."""
    t = -k.half + 0.2
    while t < k.half - 0.1: k.tube([(-k.w - 0.35 + k.r.uniform(-.1, .1), t, k.z(t) - 0.16), (k.w + 0.35 + k.r.uniform(-.1, .1), t, k.z(t) - 0.16)], 0.23, k.r.choice([LOGS, LOGS, LOGS_D]), n=7, flat=(1, 0.75)); t += 0.45
    T = k.ts(-k.half + 1.0, k.half - 1.0, 5.0); frame(k, LOGS_D, [-6, 0, 6], 0.24)
    for s in (-1, 1):
        X = s * (k.w + 0.24)
        for a, b in zip(T, T[1:]):
            q = [(X, t, k.z(t) + 0.52) for t in k.ts(a - 0.3, b + 0.3, 1.4)]; k.tube(q, [0.3 + 0.03 * (i % 2) for i in range(len(q))], LOGS, n=9); [k.cyl(0.24, 0.24, 0.03, (X, e, k.z(e) + 0.52), rot=(90, 0, 0), n=9, paint=LOGS_E) for e in (a - 0.31, b + 0.33)]
        for t in T: z = k.z(t); k.tube([(X + s * 0.32, t, z - 0.8), (X + s * 0.32, t, z + 1.25)], [0.22, 0.18], LOGS_D, n=7); k.cyl(0.18, 0.03, 0.2, (X + s * 0.32, t, z + 1.24), n=7, paint=LOGS_E); [k.tube([(X + math.cos(a) * 0.4 + s * 0.12, t + d, z + 0.52 + math.sin(a) * 0.38) for a in (i / 8 * math.tau for i in range(9))], 0.055, HEMP, n=4) for d in (-0.09, 0.04, 0.17)]
    k.banks(BANKD, 0.66)

def planks(k):
    """Zangarmarsh's: a low walk of grey boards on piles, plain posts and one rail, a lamp hung at each end and in the middle."""
    k.boards(-k.half, k.half, k.w + 0.1, [BOGPLANK, BOGPLANK, BOGPLANK_D], 0.44, 0.08, 0.18); frame(k, BOGPLANK_D, [-9, -4.5, 0, 4.5, 9]); T = k.ts(-k.half + 0.5, k.half - 0.5, 3.1)
    for s in (-1, 1):
        X = s * (k.w + 0.18); k.rail(T[0], T[-1], X, 0.82, 0.1, BOGPLANK, 1.0, 6); k.rail(T[0], T[-1], X, 0.42, 0.06, HEMP, 1.0, 5)
        for i, t in enumerate(T):
            z = k.z(t); tall = i in (0, len(T) - 1, (len(T) - 1) // 2 + (s > 0)); h = 2.3 if tall else 1.05; k.tube([(X, t, -0.8), (X + 0.03, t, z + h * 0.6), (X, t, z + h)], [0.19, 0.16, 0.13], BOGPLANK_D, n=7)
            if tall: k.tube([(X, t, z + h - 0.15), (X + s * 0.55, t, z + h - 0.05)], 0.07, BOGPLANK_D, n=5); k.tube([(X + s * 0.5, t, z + h - 0.05), (X + s * 0.5, t, z + h - 0.4)], 0.025, HEMP, n=4); k.lathe([(0.1, 0), (0.2, 0.08), (0.2, 0.36), (0.08, 0.46)], (X + s * 0.5, t, z + h - 0.86), 8, LAMPO); k.cyl(0.26, 0.05, 0.16, (X + s * 0.5, t, z + h - 0.46), n=8, paint=BOGPLANK_D); k.cyl(0.2, 0.2, 0.06, (X + s * 0.5, t, z + h - 0.9), n=8, paint=BOGPLANK_D)
    k.banks(BANKD, 0.6)

def titan(k):
    """The titans' over Wintergrasp's lakes: violet brick between low walls capped with bronze, each ending in a round boss."""
    k.paving(k.w, TITPAVE, k.st.joint, across=6, course=0.7); k.arches(k.w + 0.35, [-7, 0, 7], 0.5, 1.4, rows=2)
    for s in (-1, 1):
        X = s * (k.w + 0.26); k.parapet(-k.half + 0.6, k.half - 0.6, s, 0.6, 0.55, cap=False, length=1.6); k.bar(-k.half + 0.6, k.half - 0.6, X - 0.36, X + 0.36, 0.56, 0.76, TITGOLD); k.rail(-k.half + 0.6, k.half - 0.6, X, 0.78, 0.17, k.st.trim); k.rail(-k.half + 0.5, k.half - 0.5, X + s * 0.32, -0.2, 0.1, TITGOLD, n=5)
        for e in (-1, 1): t = e * (k.half - 0.6); k.cyl(0.62, 0.62, 0.9, (X - 0.45, t, k.z(t) + 0.55), rot=(0, 90, 0), n=14, paint=k.st.tones[2]); k.cyl(0.46, 0.46, 1.06, (X - 0.53, t, k.z(t) + 0.55), rot=(0, 90, 0), n=14, paint=TITGOLD)
        for t in (-7, 0, 7): z = k.z(t); k.box((1.25, 1.25, z + 1.4), (X + s * 0.25, t, -0.7), paint=k.st.tones[1]); k.box((1.42, 1.42, 0.26), (X + s * 0.25, t, z + 0.68), paint=TITGOLD); k.box((0.2, 0.7, 0.7), (X + s * 0.92, t, z - 0.35), paint=TITGOLD)
    k.banks(BANKD, 0.72)
def titan_top(k):
    """Three gateways over it: short fluted columns under bowed lintels edged with bronze."""
    for t in (-7, 0, 7):
        z = k.z(t) + 0.9; R = k.w + 0.51
        for s in (-1, 1):
            x = s * R; k.lathe([(0.52, 0), (0.44, 0.22), (0.4, 1.0), (0.44, 1.9), (0.54, 2.05)], (x, t, z), 12, k.st.tones[2], wob=lambda i, r, zz: (r * (1.0 if i % 2 else 0.88), zz)); k.box((1.3, 1.3, 0.26), (x, t, z + 2.05), paint=TITGOLD); k.box((1.2, 1.2, 0.6), (x, t, z + 2.3), paint=k.st.tones[0]); k.box((1.34, 1.34, 0.18), (x, t, z + 2.86), paint=TITGOLD)
        n = 12; o = lambda u, up: (u * (R + 0.95), z + 2.4 + up + (1.55 * math.cos(u * math.pi / 2 * 0.98) ** 0.8 if abs(u) < 0.999 else 0) + (0.34 * max(0, abs(u) - 0.82) / 0.18))
        for i in range(n): a, b = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; k.prism([o(a, 0.05), o(b, 0.05), o(b, 0.7), o(a, 0.7)], t - 0.48, t + 0.48, k.st.tones[i % 3])
        for d in (-0.5, 0.5):
            for up, r in ((0.74, 0.17), (0.06, 0.1)): k.tube([(o(-1 + 2 * i / n, up)[0], t + d, o(-1 + 2 * i / n, up)[1]) for i in range(n + 1)], r, TITGOLD, n=5)
        [k.fin([(0, t + d, z + 4.75), (0, t + d * 1.1, z + 4.2), (0, t + d, z + 3.65)], [0.12, 0.4, 0.04], [0.1, 0.16, 0.04], TITGOLD) for d in (-0.55, 0.55)]

def cheeks(k, paint, cap, h=0.75, thick=0.62):
    """A low kerb run out beside each end, where the ground under it stops you (`layBridge`, world.ts): the built ones' banks."""
    for s in (-1, 1):
        for e in (-1, 1): a, b = sorted((e * (k.half - 0.9), e * (k.half - 7.6))); x = s * (k.w + 0.98); k.box((thick, b - a, h + 0.9), (x, (a + b) / 2, -0.9), paint=paint); k.box((thick + 0.18, b - a + 0.16, 0.16), (x, (a + b) / 2, h - 0.04), paint=cap)

def plates(k, half, paints, seam, long, a=None, b=None):
    """A deck of metal plates, a raised rib between each two."""
    a, b = -k.half if a is None else a, k.half if b is None else b; k.bar(a, b, -half, half, -0.42, -0.07, seam); T = k.ts(a, b, long)
    for i, (p, q) in enumerate(zip(T, T[1:])):
        for s in (-1, 1): k.bar(p + 0.09, q - 0.09, min(0.05 * s, s * (half - 0.12)), max(0.05 * s, s * (half - 0.12)), -0.08, 0.0, paints[(i + (s > 0)) % len(paints)], 1.2)
    for t in T[1:-1]: k.box((2 * half, 0.2, 0.14), (0, t, k.z(t) - 0.1), rot=(k.tilt(t), 0, 0), paint=seam)

def gangway(k):
    """Coilfang's (the Slave Pens): olive plates in a frame of orange copper, a great copper pipe along each side, dark green stays bowed out from it to a rail, a glowing-orange boss at each end."""
    plates(k, k.w, CF_OLIVE, CF_COPPER_D, 1.9); T = k.ts(-k.half + 1.2, k.half - 1.2, 3.4)
    for s in (-1, 1):
        X = s * (k.w + 0.2); k.rail(-k.half + 0.1, k.half - 0.1, X, 0.02, 0.32, CF_COPPER, 1.3, 8); k.rail(T[0], T[-1], X + s * 0.42, 1.12, 0.13, SEAWEED, 1.3, 6)
        for t in T:
            z = k.z(t); k.tube([(X, t, z + 0.1), (X + s * 0.42, t, z + 0.45), (X + s * 0.52, t, z + 0.85), (X + s * 0.4, t, z + 1.24)], [0.17, 0.13, 0.12, 0.09], SEAWEED, n=6); k.cyl(0.4, 0.4, 0.4, (X, t - 0.2, z + 0.02), rot=(-90, 0, 0), n=9, paint=CF_COPPER_D)
        for e in (-1, 1): t = e * (k.half - 0.75); k.tube([(X, t, -0.5), (X + s * 0.1, t, 0.7), (X + s * 0.05, t - e * 0.15, 1.5), (X - s * 0.1, t - e * 0.6, 1.95)], [0.42, 0.36, 0.28, 0.1], CF_COPPER, n=8); k.ball(0.3, (X + s * 0.05, t + e * 0.3, 0.95), scale=(1, 0.5, 1), paint=BOSS, sub=2)
    for t in (-7, 0, 7): k.box((2 * k.w + 0.5, 0.7, 0.4), (0, t, k.z(t) - 0.8), paint=CF_COPPER_D); [k.tube([(s * k.w * 0.8, t, -0.8), (s * k.w * 0.8, t, k.z(t) - 0.5)], 0.32, CF_COPPER_D, n=8) for s in (-1, 1)]
    cheeks(k, CF_COPPER_D, CF_COPPER)

def coilfang(k, long=2.2, posts=4.4, eyes=False):
    """Serpentshrine Cavern's: heavy rust-red plates between low kerbs, short curled fins along them, a teal lamp at each corner."""
    plates(k, k.w, CF_RUST, CF_RUST_D, long); T = k.ts(-k.half + 1.0, k.half - 1.0, posts)
    for s in (-1, 1):
        X = s * (k.w + 0.22); k.bar(-k.half, k.half, X - 0.26, X + 0.26, -0.5, 0.36, CF_RUST_D); k.bar(-k.half, k.half, X - 0.32, X + 0.32, 0.34, 0.5, CF_RUST_L)
        for t in T[1:-1]: z = k.z(t); k.tube([(X, t, z + 0.4), (X + s * 0.16, t, z + 0.85), (X - s * 0.02, t, z + 1.22), (X - s * 0.24, t, z + 1.3)], [0.26, 0.2, 0.14, 0.04], BRONZE, n=6)
        for e in (-1, 1): t = e * (k.half - 0.7); k.lathe([(0.5, -0.4), (0.42, 0.5), (0.26, 0.8), (0.24, 1.1), (0.46, 1.3), (0.4, 1.4)], (X, t, 0), 9, BRONZE); k.lathe([(0.28, 0), (0.4, 0.25), (0.3, 0.6), (0.06, 0.8)], (X, t, 1.36), 9, LAMPT); k.cyl(0.36, 0.05, 0.3, (X, t, 2.08), n=9, paint=BRONZE)
    for t in ([-8, 0, 8] if k.long < 40 else [-36 + 9 * i for i in range(9)]):
        k.box((2 * k.w + 0.9, 0.9, 0.5), (0, t, k.z(t) - 0.86), paint=CF_RUST_D); [k.tube([(s * k.w * 0.85, t, -0.9), (s * k.w * 0.8, t, k.z(t) - 0.5)], 0.36, CF_RUST_D, n=8) for s in (-1, 1)]
    if eyes:   # the long pointed plates down its middle
        for t in [-32 + 16 * i for i in range(5)]:
            n = 8; o = [(1.5 * math.sin(math.pi * i / n), t - 5.2 + 10.4 * i / n) for i in range(n + 1)]
            for (x0, y0), (x1, y1) in zip(o, o[1:]): k.mesh([(-x0, y0, k.z(y0) + 0.03), (x0, y0, k.z(y0) + 0.03), (x1, y1, k.z(y1) + 0.03), (-x1, y1, k.z(y1) + 0.03)], [[0, 1, 2, 3]], BRONZE)
            [k.tube([(s * x, y, k.z(y) + 0.03) for x, y in o], 0.09, CF_RUST_L, n=4) for s in (-1, 1)]
    cheeks(k, CF_RUST_D, CF_RUST_L, 0.6)
def coilspan(k): coilfang(k, 3.0, 5.4, True)

def troll(k):
    """The forest and ice trolls' (Zul'Aman, Gundrak): a causeway of great grey flags between low broken walls, stepped posts with a carved face on them."""
    k.paving(k.w, AMANIP, k.st.joint, across=4, course=1.35); k.arches(k.w + 0.35, [-6, 6], 0.5, 1.3, rows=3); posts = (-10.6, -3.6, 3.6, 10.6)
    for s in (-1, 1):
        for i, (a, b) in enumerate(((-9.8, -4.4), (-2.8, 2.8), (4.4, 9.8))): low = (i + (s > 0)) % 3 == 1; k.parapet(a, b, s, 0.42 if low else 0.78, 0.6, cap=not low, length=1.5)
        X = s * (k.w + 0.3)
        for t in posts:
            z = k.z(t); k.box((1.15, 1.15, 1.5), (X, t, z - 0.45), paint=k.st.tones[1], taper=0.94); k.box((1.36, 1.36, 0.24), (X, t, z + 1.0), paint=k.st.trim); k.box((0.95, 0.95, 0.3), (X, t, z + 1.22), paint=k.st.tones[2]); k.box((0.6, 0.6, 0.26), (X, t, z + 1.5), paint=k.st.trim)
            for f in (-1, 1):   # (its face, on the side you see coming: brow, eyes and tusks)
                y = t + f * 0.58; k.box((0.8, 0.16, 0.16), (X, y, z + 0.66), paint=k.st.trim); [k.box((0.2, 0.08, 0.14), (X + u * 0.2, y, z + 0.5), paint=k.st.joint) for u in (-1, 1)]; k.box((0.5, 0.12, 0.12), (X, y, z + 0.16), paint=k.st.joint); [k.tube([(X + u * 0.26, y, z + 0.16), (X + u * 0.34, y + f * 0.1, z + 0.42)], [0.07, 0.02], k.st.trim, n=5) for u in (-1, 1)]
        for e in (-1, 1): k.pier_end(s, e, 1.2, 0.7, cap=0)
    k.banks(BANKD, 0.7)

def lattice(k):
    """The Dark Irons' (Blackrock Depths): an arch of black iron latticework you see the lava through, ribs curling up its sides into a rail."""
    W = k.w + 0.1; n = 12; step = k.long / n
    for s in (-1, 1): k.bar(-k.half, k.half, s * W - 0.16, s * W + 0.16, -0.36, 0.02, IRON); k.bar(-k.half, k.half, s * W * 0.5 - 0.09, s * W * 0.5 + 0.09, -0.3, -0.06, IRON_D)
    for i in range(n * 2):   # the lattice, both ways
        a = -k.half + step * (i - 0.0) / 2
        for f in (-1, 1):
            q = [(f * W * (2 * j / 6 - 1), a + step * j / 6 * 1.5) for j in range(7)]; q = [(x, t) for x, t in q if t <= k.half - 0.05]
            if len(q) > 1: k.tube([(x, t, k.z(t) - 0.07) for x, t in q], 0.1, IRON, n=4)
    for t in k.ts(-k.half + 0.2, k.half - 0.2, step): k.box((2 * W, 0.24, 0.24), (0, t, k.z(t) - 0.28), rot=(k.tilt(t), 0, 0), paint=IRON_D)
    T = k.ts(-k.half + 0.7, k.half - 0.7, 2.75)
    for s in (-1, 1):
        for h, r in ((0.6, 0.07), (1.15, 0.12)): k.rail(T[0], T[-1], s * (W + 0.2 + 0.14 * h), h, r, IRON, 1.3, 6)
        for t in T: z = k.z(t); k.tube([(s * W * 0.7, t, z - 0.75), (s * (W + 0.1), t, z - 0.4), (s * (W + 0.36), t, z + 0.3), (s * (W + 0.36), t, z + 1.1), (s * (W + 0.1), t, z + 1.5)], [0.1, 0.16, 0.16, 0.12, 0.04], IRON_D, n=5)
        for e in (-1, 1): t = e * (k.half - 0.45); k.box((0.8, 0.8, 1.7), (s * (W + 0.3), t, -0.4), paint=IRON_D, taper=0.85); k.box((0.95, 0.95, 0.2), (s * (W + 0.3), t, 1.24), paint=IRON); k.cyl(0.42, 0.02, 0.5, (s * (W + 0.3), t, 1.42), n=4, rot=(0, 0, 45), paint=IRON)
    cheeks(k, IRON_D, IRON)

def pipe(k):
    """Naxxramas's (the Construct Quarter): a great rusted pipe lying across the river of slime, a grating along its top, banded and riveted, its ends sunk in collars."""
    R = k.w + 0.42
    T = k.ts(-k.half, k.half, 1.6)
    n = 12; ring = [(math.cos(math.pi * i / n) * R, math.sin(math.pi * i / n) * 1.5) for i in range(n + 1)]; m = len(ring)
    v = [(x, t, k.z(t) - 1.62 + h) for t in T for x, h in ring]; k.mesh(v, [[j * m + i, (j + 1) * m + i, (j + 1) * m + i + 1, j * m + i + 1] for j in range(len(T) - 1) for i in range(m - 1)], PIPE)
    k.boards(-k.half, k.half, k.w - 0.05, [GRATE], 0.3, 0.1, 0.0, 0.0, 0.1)
    for s in (-1, 1): X = s * (k.w + 0.08); k.bar(-k.half, k.half, X - 0.13, X + 0.13, -0.5, 0.14, PIPE_D); k.rail(-k.half + 0.8, k.half - 0.8, X + s * 0.12, 0.98, 0.09, PIPE_D, 1.3, 6)
    for t in k.ts(-k.half + 1.0, k.half - 1.0, 3.75):
        z = k.z(t); b = [(math.cos(math.pi * i / n) * (R + 0.16), t, z - 1.66 + math.sin(math.pi * i / n) * 1.5) for i in range(n + 1)]
        for q in (b[:4], b[-4:]): k.tube(q, 0.24, PIPE_D, n=5)
        for s in (-1, 1): k.tube([(s * (k.w + 0.1), t, z - 0.2), (s * (k.w + 0.24), t, z + 1.02)], [0.16, 0.1], PIPE_D, n=6); [k.ball(0.1, (s * (R + 0.2) * math.cos(a), t, z - 1.62 + 1.6 * math.sin(a)), paint=GRATE, sub=1) for a in (0.35, 0.75)]
    cheeks(k, PIPE_D, PIPE, 0.65)

def spire(k):
    """Blackrock Spire's: red-brown planks hung on ropes over the drop between leaning posts, steep at each end."""
    k.boards(-k.half + 0.2, k.half - 0.2, k.w, SPIREW, 0.52, 0.16, 0.14); A = k.half - 1.2
    for s in (-1, 1):
        X = s * (k.w + 0.1); k.rail(-A, A, X * 0.9, -0.2, 0.09, HEMP, 1.0, 5); k.rail(-A, A, X + s * 0.1, 1.08, 0.085, HEMP, 1.0, 5, 0.18); k.rail(-A, A, X + s * 0.05, 0.55, 0.055, HEMP, 1.0, 5, 0.1); T = k.ts(-A, A, 1.7)
        [k.tube([(X * 0.92, t, k.z(t) - 0.15), (X + s * 0.1, t, k.z(t) + 1.0)], 0.045, HEMP, n=4) for t in T[1:-1]]
        for e in (-1, 1):
            t = e * (k.half - 0.9); k.tube([(X, t, -1.6), (X + s * 0.15, t + e * 0.1, 1.2), (X + s * 0.4, t + e * 0.35, 2.7)], [0.36, 0.3, 0.14], SPIREW_D, n=7); k.cyl(0.38, 0.38, 0.3, (X + s * 0.1, t + e * 0.05, 0.9), n=8, paint=HEMP)
    for e in (-1, 1): k.box((2 * k.w + 1.4, 0.7, 0.6), (0, e * (k.half - 0.9), -0.7), paint=SPIREW_D)
    cheeks(k, SPIREW_D, SPIREW[1], 0.55)

def kraul(k):
    """Razorfen Kraul's: grey planks sagging on thick ropes between two great logs at either end, leaning out, banded with rope and a violet stripe and daubed in red."""
    k.boards(-k.half + 0.2, k.half - 0.2, k.w, KRAULW, 0.62, 0.17, 0.14); A = k.half - 1.6
    for s in (-1, 1):
        X = s * (k.w + 0.12); k.rail(-A, A, X * 0.9, -0.2, 0.1, HEMP, 1.0, 5); k.rail(-A, A, X + s * 0.1, 1.05, 0.12, HEMP, 1.0, 6, 0.2); T = k.ts(-A, A, 1.9)
        [k.tube([(X * 0.92, t, k.z(t) - 0.15), (X + s * 0.1, t, k.z(t) + 0.95)], 0.05, HEMP, n=4) for t in T[1:-1]]
        for e in (-1, 1):
            t = e * (k.half - 1.3); at = lambda q: (X + s * (0.42 + 0.95 * q), t + e * 0.8 * q, k.z(t) - 1.2 + 4.9 * q); r = lambda q: 0.66 - 0.2 * q
            k.tube([at(0), at(0.35), at(0.7), at(1)], [r(0), r(0.35), r(0.7), r(1)], KRAULP, n=9)
            for a, b, paint, more in ((0.3, 0.38, HEMP, 0.1), (0.42, 0.55, KRAULR, 0.03), (0.6, 0.66, KRAULV, 0.06), (0.72, 0.78, HEMP, 0.08), (0.84, 0.89, KRAULV, 0.05)): k.tube([at(a), at(b)], [r(a) + more, r(b) + more], paint, n=9)
    for e in (-1, 1): k.box((2 * k.w + 1.6, 0.8, 0.6), (0, e * (k.half - 0.9), -0.7), paint=KRAULP)
    cheeks(k, KRAULP, KRAULW[0], 0.5)

def glasshouse(k):
    """The Botanica's: a violet deck with a paler chevron pointing the way every few metres, a broad pale kerb each side, a pink crystal burning on a stand at each corner."""
    k.bar(-k.half + 0.05, k.half - 0.05, -k.w, k.w, -0.3, -0.07, BOTS)
    T = k.ts(-k.half + 0.05, k.half - 0.05, 1.6); [k.bar(p + 0.03, q - 0.03, -k.w, k.w, -0.1, 0.0, BOTD[i % 2]) for i, (p, q) in enumerate(zip(T, T[1:]))]
    # (The hall's floor stops short of a bridge's ends: flags of its own beside them.)
    for e in (-1, 1):
        for s in (-1, 1): [k.box((1.94, 1.94, 0.12), (s * (k.w + 0.45 + 0.97 + 1.98 * i), e * (k.half - 0.98 - 1.98 * j), -0.08), paint=BOTF[(i + j) % 2]) for i in range(3) for j in range(4)]
    for t in k.ts(-k.half + 3, k.half - 3, 3.2):
        for s in (-1, 1):
            for j in range(4): x = s * (0.22 + 0.44 * j); y = t - 0.34 * j; k.box((0.46, 0.46, 0.05), (x, y, k.z(y) + 0.02), paint=BOTV)
    for s in (-1, 1):
        X = s * (k.w + 0.2); k.bar(-k.half + 0.1, k.half - 0.1, X - 0.34, X + 0.34, -0.7, 0.34, BOTK); k.bar(-k.half + 0.1, k.half - 0.1, X - 0.2, X + 0.2, 0.32, 0.46, BOTL)
        for t in k.ts(-k.half + 5, k.half - 5, 5.5): k.box((0.86, 0.5, 0.62), (X, t, k.z(t) - 0.05), paint=BOTK, taper=0.8)
        for e in (-1, 1):
            t = e * (k.half - 1); z = k.z(t); x = X + s * 0.25
            k.tube([(x, t, z - 0.8), (x, t, z + 0.7), (x, t, z + 1.35)], [0.5, 0.24, 0.42], BOTK, n=8); k.cyl(0.18, 0.34, 0.6, (x, t, z + 1.3), n=6, paint=BOTC); k.cyl(0.34, 0.02, 1.15, (x, t, z + 1.9), n=6, paint=BOTC)
    k.bar(-k.half + 0.4, k.half - 0.4, -k.w * 0.6, k.w * 0.6, -1.1, -0.3, BOTS); cheeks(k, BOTK, BOTL, 0.5)

LOOK = {'lakeshire': (lakeshire, LAKE), 'stone': (stone, PALE_S), 'timber': (timber, LAKE), 'elf': (elf, LAKE), 'rope': (rope, JSTONE), 'quel': (quel, QSTONE), 'root': (root, RSTONE), 'log': (log, LAKE), 'planks': (planks, LAKE), 'titan': (titan, TIT),
        'troll': (troll, AMANI), 'gangway': (gangway, LAKE), 'coilfang': (coilfang, LAKE), 'coilspan': (coilspan, LAKE), 'lattice': (lattice, LAKE), 'pipe': (pipe, LAKE), 'spire': (spire, LAKE), 'kraul': (kraul, LAKE), 'glasshouse': (glasshouse, LAKE)}
TOPS = {'root': root_top, 'titan': titan_top}
if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; out, want = args[0], args[1:]
    for i, (kind, (f, st)) in enumerate(LOOK.items()):
        if want and kind not in want: continue
        for L in KINDS[kind]['long']:
            k = Bridge(kind, L, 1200 + i, st); f(k); k.export(out)
            if kind in TOPS: k = Bridge(kind, L, 1230 + i, st, '_top'); TOPS[kind](k); k.export(out)
