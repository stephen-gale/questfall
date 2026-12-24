# The trolls', orcs', ogres' and tauren's landmarks, rebuilt from WoW's own pictures (Steve 2026-12-24, batch 3): the trolls'
# stepped temples (the Altar of Zul), cobra-guarded terraces (Jintha'Alor), carved faces (Shaol'watha), Zul'Gurub's gate, their
# hide huts (Witherbark) and the ice trolls' (Frostmane), the orcs' camps (Render's, Angerfang), strongholds (Blackrock, Thunder
# Axe), Grom'gol, Kormek's hut, the ogres' mound (Mosh'Ogg), Camp Taurajo and the centaurs' yurts. On human.py's kit.
#
#   python scripts/blender/lm_horde.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from human import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
TROLL = Stone('#7a776a', '#6a685c', '#888476', '#969182', '#54524a', '#3c3b35')      # (mossed sandstone)
SAND = Stone('#a88a58', '#96794a', '#b69864', '#c4a670', '#7c6238', '#5a4628')
BASALT = Stone('#57504c', '#4a4440', '#645c56', '#72675e', '#3c3633', '#2a2624')
HIDE = P('#a88452', '#bc9862', 0.8, 0.25, var='#97733f'); HIDE_D = P('#8a5c34', '#a07040', 0.8, 0.25); HIDE_L = P('#c4ab80', '#d6c096', 0.8, 0.2, var='#b0946a'); GREYHIDE = P('#504c48', '#645e58', 0.78, 0.3)
TUSK = Paint('#c4b490', top='#e2d6b8', dark=0.65, blotch=0.25); BAND = P('#8a3a26', '#a24a30', 0.8, 0.2); POST = P('#5e4430', '#745640', 0.72, 0.3); LASH = P('#4a3626', '#5a4432')
RED = P('#8e2a20', '#a83a2a', 0.78, 0.2); FIRE = Paint('#ff9a30', dark=1.0, glow=('#ff7a18', 0.3)); FIRE_Y = Paint('#ffd060', dark=1.0, glow=('#ffb030', 0.3)); MOSS = Paint('#4c5c2c', top='#6e7e3c', dark=0.65, blotch=0.4); SNOW = Paint('#ccd6de', top='#eef3f6', dark=0.8, blotch=0.1, smooth=True)
BONE = P('#cfc4a6', '#e4dabe'); STEEL = P('#5a5e66', '#747a84', 0.75, 0.2); LITW = Paint('#ffb850', dark=1.0, glow=('#e08a20', 0.3))

class Horde(Human):
    def fire(self, x, y, s=1.0, logs=True):
        for i in range(7): a = i / 7 * math.tau; self.rock(0.24 * s, (x + math.cos(a) * 0.78 * s, y + math.sin(a) * 0.78 * s, 0.05), paint=ROCK)
        for a in (20, 95, 160, 235, 310) if logs else (): t = math.radians(a); self.tube([(x + math.cos(t) * 0.62 * s, y + math.sin(t) * 0.62 * s, 0), (x + math.cos(t) * 0.08 * s, y + math.sin(t) * 0.08 * s, 1.2 * s)], 0.085 * s, POST, n=5)
        self.cyl(0.42 * s, 0.0, 1.15 * s, (x, y, 0.15), n=7, paint=FIRE); self.cyl(0.24 * s, 0.0, 0.75 * s, (x + 0.06, y - 0.2 * s, 0.12), n=6, paint=FIRE_Y)
    def torch(self, x, y, h=1.7):
        self.tube([(x, y, 0), (x + 0.04, y, h)], 0.075, POST, n=5); self.cyl(0.14, 0.17, 0.2, (x + 0.04, y, h), n=6, paint=IRON); self.cyl(0.13, 0.0, 0.42, (x + 0.04, y, h + 0.16), n=5, paint=FIRE)
    def tusk(self, x, y, h, lean=(0, 0), r=0.26, bands=2):
        """A great tusk set upright and curving over toward `lean`, bound round its foot."""
        pts = [(x + lean[0] * (t ** 2), y + lean[1] * (t ** 2), h * (t - 0.12 * t * t * (1 if any(lean) else 0))) for t in (0, 0.25, 0.5, 0.75, 1.0)]; self.tube(pts, [r, r * 0.95, r * 0.78, r * 0.5, r * 0.06], TUSK, n=8)
        for i in range(bands): self.ring(r * 1.1, h * (0.05 + 0.13 * i), h * 0.05, (x + lean[0] * 0.01, y + lean[1] * 0.01), n=8, paint=BAND)
    def pots(self, spots):
        for x, y, r in spots: self.cyl(r * 0.65, r, r * 1.0, (x, y, 0), n=9, paint=P('#96603a', '#b0744a')); self.cyl(r, r * 0.6, r * 0.6, (x, y, r), n=9, paint=P('#845030', '#9a6440')); self.cyl(r * 0.68, r * 0.72, r * 0.2, (x, y, r * 1.6), n=9, paint=P('#845030', '#9a6440'))
    def palisade(self, pts, h=2.2, gap=0.42):
        """A wall of sharpened stakes along a line of points."""
        for a, b in zip(pts, pts[1:]):
            L = math.dist(a, b); n = max(1, round(L / gap))
            for i in range(n):
                t = (i + 0.5) / n; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; q = h * self.r.uniform(0.86, 1.08); m = self.mark(); self.cyl(0.22, 0.2, q, (0, 0, 0), n=6, paint=POST if i % 3 else P('#6c503a', '#846650', 0.72, 0.3)); self.cyl(0.2, 0.0, 0.5, (0, 0, q), n=6, paint=BONE if i % 2 else P('#a08a68', '#b89f7a')); self.group(m, rot=(self.r.uniform(-4, 4), self.r.uniform(-4, 4), 0)); self.group(m, loc=(x, y, 0))
            ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
            for z in (0.5, h * 0.72): self.box((L, 0.5, 0.13), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z), rot=(0, 0, ang), paint=LASH)
    def cage(self, x, y, s=1.0, turn=0):
        m = self.mark(); self.box((1.3 * s, 1.3 * s, 0.14), (0, 0, 0), paint=POST); self.box((1.4 * s, 1.4 * s, 0.14), (0, 0, 1.25 * s), paint=POST); self.box((1.0 * s, 1.0 * s, 1.1 * s), (0, 0, 0.14), paint=VOID)
        for i in range(4):
            for j in range(4): t = (-0.55 + j * 0.367) * s; self.box((0.12, 0.12, 1.15 * s), {0: (t, -0.57 * s, 0.1), 1: (t, 0.57 * s, 0.1), 2: (-0.57 * s, t, 0.1), 3: (0.57 * s, t, 0.1)}[i], paint=BONE if j % 2 else HIDE)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def banner(self, x, y, h=3.4, c=RED, w=0.95):
        self.cyl(0.09, 0.07, h, (x, y, 0), n=6, paint=POST); self.box((w + 0.3, 0.1, 0.1), (x, y - 0.06, h - 0.25), paint=POST); self.prism([(x - w / 2, h - 0.25), (x + w / 2, h - 0.25), (x + w / 2, h * 0.42), (x + w * 0.25, h * 0.34), (x, h * 0.42), (x - w * 0.25, h * 0.34), (x - w / 2, h * 0.42)], y - 0.16, y - 0.1, c); self.ball(0.24 * w, (x, y - 0.17, h * 0.7), scale=(1, 0.2, 1.1), paint=VOID, sub=1)
        for s in (-1, 1): self.tube([(x + s * (w / 2 + 0.1), y - 0.06, h - 0.2), (x + s * (w / 2 + 0.32), y - 0.06, h), (x + s * (w / 2 + 0.28), y - 0.06, h + 0.28)], [0.08, 0.06, 0.01], BONE, n=5)
    def skull(self, x, y, z, s=0.4, turn=0):
        m = self.mark(); self.ball(s, (0, 0, s * 0.7), scale=(0.9, 1, 0.85), paint=BONE, sub=2); self.box((s * 1.0, s * 0.8, s * 0.55), (0, -s * 0.55, 0), paint=BONE)
        for q in (-1, 1): self.ball(s * 0.26, (q * s * 0.36, -s * 0.86, s * 0.72), paint=VOID, sub=1); self.tube([(q * s * 0.42, -s * 0.9, s * 0.12), (q * s * 0.6, -s * 1.2, s * 0.2), (q * s * 0.58, -s * 1.25, s * 0.62)], [s * 0.13, s * 0.1, 0.01], BONE, n=5)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, z))
    def hut(self, x, y, r=2.2, turn=0, wall=HIDE, roof=HIDE_L, porch=True, crown=True, snow=False):
        """A round hide hut: panelled walls between posts, a wide laced dome of hides over them on lashed ribs, tusk posts, and a
        ribbed tunnel for a porch."""
        m = self.mark(); n = 10; h = r * 0.72; self.cyl(r, r * 0.97, h, (0, 0, 0), n=n * 2, paint=wall)
        N = 20; prof = ((r * 1.2, h * 0.86), (r * 1.12, h * 1.14), (r * 0.88, h * 1.46), (r * 0.52, h * 1.75), (r * 0.16, h * 1.9))
        v = [(math.cos(i / N * math.tau) * q * (1 + 0.03 * (i % 2)), math.sin(i / N * math.tau) * q * (1 + 0.03 * (i % 2)), z - (0.07 * (i % 2) if j == 0 else 0)) for j, (q, z) in enumerate(prof) for i in range(N)]
        self.mesh(v, [list(range(N))[::-1], list(range(4 * N, 5 * N))] + [[l * N + i, l * N + (i + 1) % N, l * N + N + (i + 1) % N, l * N + N + i] for l in range(4) for i in range(N)], roof)
        for i in range(n):
            a = math.tau * (i + 0.5) / n; c, s = math.cos(a), math.sin(a); self.tube([(c * q * 1.04, s * q * 1.04, z + 0.04) for q, z in prof], 0.07 * r / 2.2 + 0.02, LASH, n=4)
            if abs(math.degrees(a) - 270) > 30: self.tube([(c * r * 1.16, s * r * 1.16, 0), (c * r * 1.12, s * r * 1.12, h * 0.7), (c * r * 1.2, s * r * 1.2, h * 1.2)], [0.13 * r / 2, 0.11 * r / 2, 0.08 * r / 2], TUSK if i % 2 else POST, n=6)
        self.ring(r * 1.02, h * 0.42, 0.12, n=n * 2, paint=LASH); self.cyl(r * 0.24, r * 0.2, 0.2, (0, 0, h * 1.86), n=8, paint=LASH)
        if crown:
            for i in range(5): a = i / 5 * math.tau; self.tube([(math.cos(a) * r * 0.1, math.sin(a) * r * 0.1, h * 1.85), (math.cos(a) * r * 0.24, math.sin(a) * r * 0.24, h * 2.12), (math.cos(a) * r * 0.42, math.sin(a) * r * 0.42, h * 2.18)], [0.08, 0.07, 0.02], BONE, n=5)
        if snow: self.ball(r * 0.8, (0.1, 0.15, h * 1.36), scale=(1.12, 1.08, 0.62), paint=SNOW, sub=2, jitter=0.07)
        if porch:
            w = r * 0.42; ph = h * 1.0
            for i in range(3):
                y0 = -r * 0.9 - i * r * 0.26; k = 1 + 0.06 * i; self.tube([(-w * 1.15 * k, y0, 0), (-w * 1.2 * k, y0, ph * 0.55 * k), (-w * 0.65 * k, y0, ph * 0.96 * k), (0, y0, ph * 1.1 * k), (w * 0.65 * k, y0, ph * 0.96 * k), (w * 1.2 * k, y0, ph * 0.55 * k), (w * 1.15 * k, y0, 0)], 0.09, POST if i < 2 else TUSK, n=6)
            arc = [(-w * 1.12, 0), (-w * 1.16, ph * 0.55), (-w * 0.62, ph * 0.94), (0, ph * 1.07), (w * 0.62, ph * 0.94), (w * 1.16, ph * 0.55), (w * 1.12, 0)]; self.prism(arc, -r * 1.38, -r * 0.8, HIDE_D); self.prism([(a * 0.8, b * 0.88) for a, b in arc], -r * 1.41, -r * 1.0, VOID)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def canopy(self, x, y, w=3.4, d=2.4, h=2.6, c=GREYHIDE, turn=0):
        """A hide slung between four tusks (the Dragonmaw's shelters)."""
        m = self.mark()
        for sx in (-1, 1):
            for sy in (-1, 1): self.tusk(sx * w * 0.56, sy * d * 0.56, h * (1.25 if sy > 0 else 1.1), (-sx * 0.5, -sy * 0.3), 0.25, 2)
        N = 6; v = []
        for t in (0, 1):
            for j in range(N + 1):
                for i in range(N + 1): a, b = i / N * 2 - 1, j / N * 2 - 1; edge = 0.12 * math.sin(i * 2.6 + j) * (abs(a) > 0.9 or abs(b) > 0.9); v.append((a * w * (0.5 - 0.06 * (1 - b * b)), b * d * (0.5 - 0.06 * (1 - a * a)), h * 0.86 - 0.42 * (1 - a * a) * (1 - 0.3 * b * b) + 0.12 * b + edge - 0.08 * t))
        M = (N + 1); f = [[j * M + i, j * M + i + 1, j * M + M + i + 1, j * M + M + i] for j in range(N) for i in range(N)]; f += [[M * M + q for q in reversed(g)] for g in f]; rim = [i for i in range(N + 1)] + [j * M + N for j in range(1, M)] + [N * M + i for i in range(N - 1, -1, -1)] + [j * M for j in range(N - 1, 0, -1)]
        f += [[a, M * M + a, M * M + b, b] for a, b in zip(rim, rim[1:] + rim[:1])]; self.mesh(v, f, c)
        self.box((w * 0.55, d * 0.6, 0.06), (0, 0.1, 0.02), paint=HIDE_D); self.box((0.6, 0.45, 0.42), (w * 0.24, 0.4, 0), rot=(0, 0, 15), paint=OLDWOOD)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def tiki(self, x, y, r, h, turn=0, z=0):
        """A drum of stone carved as a tusked skull."""
        m = self.mark(); st = self.st; self.cyl(r * 1.08, r * 1.02, h * 0.1, (0, 0, 0), n=14, paint=st.foot); self.cyl(r, r * 0.97, h * 0.8, (0, 0, h * 0.1), n=14, paint=st.tones[0]); self.cyl(r * 1.08, r * 1.05, h * 0.13, (0, 0, h * 0.87), n=14, paint=st.trim); f = -r * 0.98
        self.box((r * 1.35, r * 0.36, h * 0.12), (0, f + r * 0.14, h * 0.66), paint=st.trim); self.prism([(-r * 0.16, h * 0.42), (r * 0.16, h * 0.42), (r * 0.08, h * 0.62), (-r * 0.08, h * 0.62)], f - r * 0.12, f + r * 0.3, st.foot)
        for s in (-1, 1):
            self.ball(r * 0.24, (s * r * 0.4, f + r * 0.12, h * 0.57), scale=(1.1, 0.7, 0.8), paint=VOID, sub=2); self.tube([(s * r * 0.42, f + r * 0.04, h * 0.2), (s * r * 0.62, f - r * 0.18, h * 0.26), (s * r * 0.64, f - r * 0.12, h * 0.46)], [r * 0.12, r * 0.1, 0.02], st.trim, n=6)
        self.box((r * 1.0, r * 0.3, h * 0.17), (0, f + r * 0.1, h * 0.2), paint=VOID)
        for i in range(5): self.box((r * 0.14, r * 0.12, h * 0.13), ((i - 2) * r * 0.19, f - r * 0.05, h * 0.23), paint=st.trim)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, z))
    def cobra(self, x, y, h=4.0, turn=0):
        """A stone cobra reared up, hood spread."""
        m = self.mark(); st = self.st; s = h / 4; self.cyl(0.95 * s, 0.8 * s, 0.4 * s, (0, 0, 0), n=10, paint=st.foot)
        self.tube([(0, 0.1 * s, 0.3 * s), (0, 0.25 * s, 1.2 * s), (0, 0.35 * s, 2.2 * s), (0, 0.15 * s, 3.1 * s), (0, -0.3 * s, 3.6 * s)], [0.62 * s, 0.52 * s, 0.5 * s, 0.46 * s, 0.4 * s], st.tones[0], n=10)
        self.prism([(-0.4 * s, 1.35 * s), (0.4 * s, 1.35 * s), (1.12 * s, 2.3 * s), (1.0 * s, 3.05 * s), (0.45 * s, 3.65 * s), (-0.45 * s, 3.65 * s), (-1.0 * s, 3.05 * s), (-1.12 * s, 2.3 * s)], 0.12 * s, 0.6 * s, st.tones[1])
        for i in range(5): self.box((0.8 * s, 0.16 * s, 0.2 * s), (0, -0.14 * s + 0.04 * i * s, (1.0 + 0.42 * i) * s), paint=st.trim)
        self.ball(0.5 * s, (0, -0.55 * s, 3.75 * s), scale=(0.95, 1.35, 0.68), paint=st.tones[2], sub=2); self.box((0.7 * s, 0.8 * s, 0.14 * s), (0, -0.85 * s, 3.42 * s), paint=st.foot)
        for q in (-1, 1): self.ball(0.12 * s, (q * 0.36 * s, -0.95 * s, 3.88 * s), paint=LITW, sub=1); self.cyl(0.06 * s, 0.0, 0.34 * s, (q * 0.2 * s, -1.12 * s, 3.45 * s), rot=(180, 0, 0), n=5, paint=BONE); self.tube([(q * 0.95 * s, 0.1 * s, 2.4 * s), (q * 0.8 * s, 0.02 * s, 3.0 * s), (q * 0.4 * s, 0, 3.5 * s)], 0.08 * s, st.trim, n=5)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def carved(self, w, d, h, x, y, z, n=None):
        """A carved block of temple wall: panels cut with squared scrolls under a plain cope."""
        st = self.st; self.box((w, d, h), (x, y, z), paint=st.tones[self.r.randrange(3)]); self.box((w + 0.22, d + 0.22, 0.22), (x, y, z + h - 0.06), paint=st.trim); n = n or max(1, round(w / 1.3)); p = w / n
        for i in range(n):
            X = x - w / 2 + p * (i + 0.5); f = y - d / 2; self.box((p * 0.84, 0.12, h * 0.68), (X, f - 0.02, z + h * 0.12), paint=st.foot); a = 1 if (i % 2) else -1
            self.box((p * 0.6, 0.18, h * 0.12), (X, f - 0.04, z + h * 0.6), paint=st.trim); self.box((p * 0.13, 0.22, h * 0.42), (X + a * p * 0.24, f - 0.04, z + h * 0.24), paint=st.trim); self.box((p * 0.38, 0.26, h * 0.12), (X + a * p * 0.1, f - 0.04, z + h * 0.2), paint=st.trim); self.box((p * 0.13, 0.3, h * 0.2), (X - a * p * 0.06, f - 0.04, z + h * 0.24), paint=st.trim)
    def moss(self, spots):
        for x, y, z, r in spots: self.ball(r, (x, y, z), scale=(1.4, 1.0, 0.35), paint=MOSS, sub=2, jitter=r * 0.22)

def altar(name, st, seed, desert=False):
    """The Altar of Zul: broad carved terraces, one great steep stair between ramped kerbs up to a gate-stone with upswept horns, two
    squat shrines and torches before it."""
    k = Horde(name, seed, st)
    for z, w, d, h in ((0, 13.4, 6.4, 1.5), (1.5, 11.0, 5.0, 1.3), (2.8, 7.4, 3.9, 1.2)): k.box((w, d, h), (0, 2.2 + (6.4 - d) / 2, z), paint=st.joint); [k.carved((w - 4.2) / 2, 0.5, h, s * (w + 4.2) / 4, 2.2 + (6.4 - d) / 2 - d / 2 + 0.1, z) for s in (-1, 1)]; k.box((w + 0.15, d + 0.1, 0.18), (0, 2.2 + (6.4 - d) / 2, z + h - 0.08), paint=st.trim)
    n = 15
    for i in range(n): k.box((3.3, 0.42, 0.27 * (n - i)), (0, 1.35 - (i + 0.5) * 0.36, 0), paint=st.tones[(i + (i // 3)) % 3])
    for s in (-1, 1):
        k.prism([(-4.3, 0), (1.9, 0), (1.9, 4.6), (1.3, 4.6), (-4.3, 0.55)], -0.3, 0.3, st.tones[1]); k.group(len(k.parts) - 1, rot=(0, 0, 90)); k.group(len(k.parts) - 1, loc=(s * 2.0, 0, 0))
        k.tube([(s * 2.0, -4.3, 0.62), (s * 2.0, 1.35, 4.68)], 0.24, st.foot, n=6); k.box((0.95, 0.95, 1.0), (s * 2.0, -4.6, 0), paint=st.trim)
        k.box((0.9, 1.2, 1.5), (s * 1.9, 2.4, 4.0), paint=st.tones[0]); k.tube([(s * 1.5, 2.2, 5.45), (s * 2.6, 2.1, 5.65), (s * 3.5, 1.9, 6.1), (s * 4.0, 1.75, 6.8)], [0.5, 0.52, 0.42, 0.1], st.foot, n=7)
        # (The squat shrines, a dark face cut in each.)
        x = s * 4.9; k.box((1.8, 1.6, 0.35), (x, -3.1, 0), paint=st.foot); k.box((1.45, 1.3, 1.7), (x, -3.1, 0.35), paint=st.tones[2], taper=0.86); k.cyl(0.82, 0.55, 0.45, (x, -3.1, 2.05), n=8, paint=st.trim); k.skull(x, -3.75, 0.7, 0.42)
        k.torch(s * 3.1, -4.6); k.torch(s * 3.4, -2.4, 1.5); k.pots([(s * 3.0, -1.5, 0.4)])
    k.box((3.4, 1.1, 0.7), (0, 2.4, 5.1), paint=st.foot); k.box((1.5, 0.3, 0.9), (0, 1.8, 5.0), paint=st.trim); k.box((2.6, 0.9, 1.15), (0, 3.4, 4.0), paint=VOID)
    if not desert: k.moss([(-5.4, 1.0, 1.5, 0.9), (4.6, 2.0, 2.85, 0.9), (-3.0, 2.8, 4.0, 0.7), (0.9, 2.4, 5.8, 0.7), (6.2, 0.2, 1.5, 0.6)]); [k.bush(x, y, 0.6) for x, y in ((-6.6, -1.6), (6.7, -1.4))]
    return k

def jintha(name='lm_troll_terrace', st=TROLL, seed=72):
    """Jintha'Alor's terraces: carved walls stepped back up a slope, two great cobras over the way in, a tusked stone face at its head."""
    k = Horde(name, seed, st)
    k.box((10.6, 4.6, 1.3), (0, 3.4, 0), paint=st.joint); k.box((7.4, 3.0, 1.2), (0, 4.0, 1.3), paint=st.joint)
    for s in (-1, 1): k.carved(3.9, 0.6, 1.3, s * 3.4, 1.15, 0); k.carved(2.6, 0.6, 1.2, s * 2.4, 2.55, 1.3); k.cobra(s * 3.3, -2.0, 4.3, s * -14); k.carved(2.8, 1.0, 1.1, s * 6.0, -0.6, 0); k.torch(s * 1.7, -3.2)
    for i in range(9): k.box((2.9, 0.44, 0.28 * (9 - i)), (0, 2.6 - i * 0.4, 0), paint=st.tones[i % 3])
    k.box((10.8, 4.4, 0.14), (0, 3.5, 1.28), paint=st.trim); k.box((7.6, 2.9, 0.14), (0, 4.1, 2.48), paint=st.trim); k.tiki(0, 4.2, 1.55, 3.4, 0, 2.55); k.pots([(-4.4, 1.9, 0.42), (4.7, 2.0, 0.36), (-1.9, 4.0, 0.3)])
    for x, y in ((0, -2.2), (0.5, -3.3), (-0.5, -4.2), (0.7, -5.0)): k.cyl(0.62, 0.58, 0.12, (x, y, 0), n=7, paint=st.tones[1], jitter=0.09)
    k.moss([(-4.6, 3.6, 1.42, 1.0), (4.4, 4.2, 1.42, 0.9), (2.9, 4.6, 2.6, 0.7), (-6.2, -0.6, 1.15, 0.6)]); [k.bush(x, y, 0.6) for x, y in ((-5.4, -2.4), (5.6, -2.6), (-6.0, 1.4))]; return k

def shaol(name='lm_troll_faces', st=TROLL, seed=73):
    """Shaol'watha: a tall drum carved as a tusked face, and opposite it ruined carved walls in steps, a round post at each end."""
    k = Horde(name, seed, st); k.tiki(3.4, 0.6, 2.0, 4.7, -14)
    for x, y, w, h, z in ((-4.6, -0.6, 2.8, 1.3, 0), (-3.6, 1.2, 3.2, 2.4, 0), (-2.4, 2.9, 3.4, 3.4, 0)): k.carved(w, 1.5, h, x, y, z)
    for x, y, h in ((-3.0, -0.8, 1.9), (-6.1, -0.7, 1.7), (-1.8, 1.0, 3.0), (-0.5, 2.8, 4.2), (-4.3, 3.0, 4.0)): k.cyl(0.5, 0.46, h, (x, y, 0), n=9, paint=st.tones[0]); k.ring(0.6, h - 0.1, 0.26, (x, y), n=9); k.ring(0.56, h * 0.45, 0.2, (x, y), n=9, paint=st.foot)
    k.carved(4.4, 0.9, 1.7, 2.8, 4.6, 0); k.carved(2.2, 0.9, 1.0, 5.6, 3.9, 0); k.box((1.6, 0.9, 0.7), (0.4, -2.6, 0), rot=(8, -10, 25), paint=st.tones[2]); k.cyl(0.48, 0.46, 1.7, (-1.2, -3.0, 0.42), rot=(90, 0, 65), n=9, paint=st.tones[1])
    for i in range(12): k.box((0.95, 0.8, 0.07 + i * 0.012), (k.r.uniform(-1.6, 1.8), k.r.uniform(-2.4, 2.6), 0), rot=(0, 0, k.r.uniform(-20, 20)), paint=st.tones[i % 3])
    k.pots([(-1.9, -0.6, 0.45), (1.0, 3.4, 0.4)]); k.torch(1.0, -1.4); k.moss([(-4.4, 1.2, 2.4, 0.8), (3.2, 1.0, 4.7, 1.0), (-2.2, 3.0, 3.4, 0.8), (2.6, 4.6, 1.75, 0.7)]); [k.bush(x, y, 0.6) for x, y in ((-5.8, 1.4), (5.7, 1.4), (4.6, -2.0))]; return k

def zulgurub():
    """Zul'Gurub's gate: a round-headed barred gate under a crowned stone, stepped round-ended walls climbing to it, two pairs of
    cobras along the road and thatch huts looking over the wall."""
    st = Stone('#94804e', '#836f40', '#a48e5a', '#b49c66', '#665630', '#483c22'); k = Horde('lm_zulgurub_gate', 74, st)
    for s in (-1, 1):
        k.cyl(1.15, 1.05, 5.0, (s * 2.5, 2.6, 0), n=12, paint=st.tones[0]); [k.ring(1.22, z, 0.3, (s * 2.5, 2.6), n=12) for z in (1.2, 2.9, 4.8)]; k.skull(s * 2.5, 1.6, 3.3, 0.5)
        for i, (x, h) in enumerate(((4.6, 3.7), (6.6, 2.8), (8.6, 2.0), (10.6, 1.2))): k.carved(2.2, 1.7, h, s * x, 2.5 - i * 0.25, 0); k.cyl(0.85, 0.8, h + 0.35, (s * (x + 1.1), 2.1 - i * 0.25, 0), n=10, paint=st.tones[1]); k.ring(0.95, h + 0.25, 0.22, (s * (x + 1.1), 2.1 - i * 0.25), n=10)
        k.cobra(s * 3.5, -1.8, 4.4, s * -16); k.cobra(s * 5.6, -4.6, 3.6, s * -20); k.torch(s * 1.9, 0.4, 1.9)
        x = s * 5.4; k.box((2.4, 1.9, 1.2), (x, 4.6, 3.0), paint=POST); k.box((0.8, 0.3, 0.8), (x, 3.6, 3.2), paint=VOID); k.hip(2.6, 2.2, 4.2, 1.5, THATCH_R, at=(x, 4.6), rows=4, over=0.45); k.box((2.0, 1.6, 3.0), (x, 4.6, 0), paint=st.joint)
    arc = [(math.cos(t) * 2.0, 3.6 + math.sin(t) * 2.0) for t in [math.pi * i / 10 for i in range(11)]]
    k.tube([(-2.0, 2.3, 2.8)] + [(a, 2.3, b) for a, b in arc[::-1]] + [(2.0, 2.3, 2.8)], 0.55, st.tones[2], n=7); k.prism([(-1.8, 0), (1.8, 0)] + [(a * 0.9, 3.6 + (b - 3.6) * 0.9) for a, b in arc], 2.7, 3.0, VOID)
    for i in range(7): x = -1.5 + i * 0.5; k.box((0.24, 0.2, 3.5 + 1.6 * math.sqrt(max(0, 1 - (x / 1.9) ** 2))), (x, 2.5, 0), paint=POST)
    for z in (1.0, 2.4, 3.8): k.box((3.6, 0.24, 0.26), (0, 2.4, z), paint=LASH)
    k.box((2.0, 1.2, 0.8), (0, 2.5, 5.95), paint=st.trim); k.tiki(0, 2.5, 0.95, 1.9, 0, 6.7)
    for i in range(11): k.cyl(0.62, 0.58, 0.12, (k.r.uniform(-1.3, 1.3), 1.4 - i * 0.7, 0), n=7, paint=st.tones[i % 3], jitter=0.09)
    k.moss([(-4.6, 2.4, 3.8, 0.9), (6.6, 2.2, 2.9, 0.8), (-8.6, 1.8, 2.1, 0.8), (2.5, 2.7, 5.2, 0.8)]); [k.bush(x, y, 0.7) for x, y in ((-7.6, -0.4), (7.4, -0.6), (-9.6, 0.4), (9.8, 0.2), (-1.2, -4.8))]; return k

def witherbark(name, wall, roof, seed):
    """Witherbark: two big hide huts lit from within, their ribbed porches to the fire, a fish rack and drums."""
    k = Horde(name, seed); k.hut(-3.1, 1.4, 2.3, 24, wall, roof); k.hut(3.4, 2.2, 2.0, -26, wall, roof); k.fire(0.2, -2.6, 1.0)
    m = k.mark()
    for x, y in ((-0.5, -0.4), (0.5, -0.4), (-0.5, 0.4), (0.5, 0.4)): k.tube([(x * 1.5, y * 1.5, 0), (x, y, 2.0)], 0.07, LASH, n=5)
    for i, z in enumerate((0.35, 0.95, 1.5)): k.cyl(0.95 - i * 0.16, 0.95 - i * 0.16, 0.1, (0, 0, z), n=8, paint=POST); k.ball(0.16, (0.2, -0.1, z + 0.18), scale=(2, 0.8, 0.7), paint=P('#7a8a90', '#96a6ac'), sub=1)
    k.group(m, loc=(-5.6, -1.9, 0))
    for x, y, r in ((4.6, -1.7, 0.55), (5.6, -1.0, 0.42)): k.cyl(r * 0.85, r, r * 1.7, (x, y, 0), n=10, paint=BAND); k.cyl(r * 1.02, r * 1.02, 0.1, (x, y, r * 1.7), n=10, paint=HIDE_L); [k.tube([(x + math.cos(a) * r * 0.9, y + math.sin(a) * r * 0.9, 0.05), (x + math.cos(a + .3) * r * 1.03, y + math.sin(a + .3) * r * 1.03, r * 1.65)], 0.03, BONE, n=4) for a in [i * math.tau / 7 for i in range(7)]]
    k.torch(-1.0, -1.0); k.torch(1.6, -0.4); k.pots([(-1.4, -3.4, 0.36), (2.2, -3.0, 0.42), (-0.9, 3.6, 0.4)]); m = k.mark(); k.skull(0, 0, 0, 0.45); k.group(m, loc=(0.4, 1.6, 2.1)); k.tube([(0.4, 1.7, 0), (0.4, 1.7, 2.2)], 0.12, POST, n=6); return k

def frostmane():
    """Frostmane Hold: a snow-capped hut on tusk posts, and a stair of lashed logs up to a deck under one vast stitched hide stretched
    in a hoop of tusk; war drum, cages, a trodden yard."""
    k = Horde('lm_frostmane', 77); k.hut(-3.7, 2.0, 2.2, 22, HIDE_L, HIDE, snow=True)
    # The hooped hide, a leaf of leather stood on its stalk, leaning over its deck.
    N = 14; rim = [(math.cos(t) * 2.0, math.sin(t) * 2.9) for t in [math.pi * (-0.5 + 2 * i / N) for i in range(N)]]; m = k.mark(); v = []
    for q, y in ((1.0, 0.0), (0.66, 0.42), (0.33, 0.62)): v += [(a * q, y, b * q + 3.0) for a, b in rim]
    v.append((0, 0.68, 3.0)); L = len(v) - 1; f = [[l * N + i, l * N + (i + 1) % N, l * N + N + (i + 1) % N, l * N + N + i] for l in (0, 1) for i in range(N)] + [[2 * N + i, 2 * N + (i + 1) % N, L] for i in range(N)]
    n = len(v); v += [(a, b + 0.14, c) for a, b, c in v]; f += [[n + q for q in reversed(g)] for g in f]; k.mesh(v, f, P('#94826a', '#aa977c', 0.8, 0.35, var='#806e58'))
    for i in range(N): a, b = rim[i], rim[(i + 1) % N]; k.tube([(a[0], 0, a[1] + 3.0), (b[0], 0, b[1] + 3.0)], 0.2 if i % 2 else 0.17, TUSK, n=7); k.tube([(a[0] * 1.0, -0.05, a[1] + 3.0), (a[0] * 1.04, 0.1, a[1] * 1.04 + 3.0)], 0.25, BAND, n=6)
    for s in (-1, 1): k.tube([(s * 0.15, 0.6, 0.6), (s * 0.5, 0.72, 2.2), (s * 0.2, 0.8, 3.6), (s * 0.5, 0.6, 5.0)], 0.05, LASH, n=4)
    k.group(m, rot=(16, 0, -28), scale=1.3); k.group(m, loc=(3.6, 3.4, 0.3))
    for i in range(7): k.box((2.6, 0.34, 0.16), (3.0 - i * 0.02, 2.6 - i * 0.36, 1.3), rot=(0, 0, -24), paint=TUSK if i % 2 else POST)
    for x, y in ((2.0, 3.0), (4.2, 2.2), (1.6, 0.9), (3.8, 0.0)): k.tube([(x, y, 0), (x, y, 1.5)], 0.17, TUSK, n=6)
    for i in range(6): k.tube([(1.55 - i * 0.17, 0.3 - i * 0.42, 1.2 - i * 0.21), (3.45 - i * 0.17, -0.55 - i * 0.42, 1.2 - i * 0.21)], 0.13, TUSK if i % 2 else POST, n=6)
    m = k.mark(); k.cyl(0.85, 0.85, 1.7, (0, 0.85, 0.95), rot=(90, 0, 0), n=14, paint=HIDE_D); [k.cyl(0.94, 0.94, 0.16, (0, y, 0.95), rot=(90, 0, 0), n=14, paint=TUSK) for y in (0.9, -0.7)]; [k.box((0.2, 1.8, 0.5), (s * 0.6, 0, 0), paint=POST) for s in (-1, 1)]; k.group(m, rot=(0, 0, 68)); k.group(m, loc=(5.6, -2.4, 0))
    k.cage(-0.7, -4.6, 1.0, 8); k.cage(1.6, -4.8, 0.85, -12); k.fire(-1.4, -1.4, 0.8, False); k.torch(-1.6, 0.9); k.cyl(3.4, 3.2, 0.05, (-0.4, -2.4, 0), n=16, paint=EARTH, jitter=0.2)
    for x, y, r in ((-5.6, -1.4, 1.2), (6.0, 1.2, 1.1), (0.2, 4.6, 1.5), (-5.8, 4.2, 1.2)): k.ball(r, (x, y, 0), scale=(1.4, 1.1, 0.35), paint=SNOW, sub=2, jitter=0.08)
    return k

def render():
    """Render's Camp: low laced hide domes, red skull banners, a cage, spears stacked round the fire."""
    k = Horde('lm_orc_camp', 78); H2 = P('#9c8250', '#b0965e', 0.8, 0.25, var='#84683a')
    for x, y, r, t in ((-4.2, 1.6, 1.9, 30), (4.2, 1.8, 1.9, -30), (0, 4.3, 2.1, 0)): k.hut(x, y, r, t, H2, HIDE, crown=True)
    k.fire(0, -1.4, 1.15); k.banner(-2.0, -0.2, 3.5); k.banner(2.1, -0.1, 3.5); k.cage(-5.6, -2.2, 1.0, 20); k.cage(5.7, -1.8, 0.9, -15)
    m = k.mark()
    for a in range(0, 360, 60): t = math.radians(a); k.tube([(math.cos(t) * 0.55, math.sin(t) * 0.55, 0), (-math.cos(t) * 0.16, -math.sin(t) * 0.16, 2.2)], 0.05, POST, n=5); k.cyl(0.11, 0.0, 0.4, (-math.cos(t) * 0.17, -math.sin(t) * 0.17, 2.15), n=4, paint=STEEL)
    k.group(m, loc=(3.1, -3.4, 0)); m = k.mark(); k.canopy(0, 0, 2.2, 1.8, 1.4, HIDE_D); k.group(m, loc=(-2.6, -4.2, 0)); k.palisade([(-7.2, -0.6), (-7.0, 2.8), (-5.0, 5.4)], 2.0); k.palisade([(5.0, 5.4), (7.0, 2.8), (7.2, -0.6)], 2.0)
    k.logs(1.6, 1.6, 2, 1.4, 0.16, 40); k.skull(1.2, -3.0, 0, 0.32, 20); return k

def angerfang():
    """Angerfang's shelters: dark hides slung between pairs of great tusks round one tall fire, a black war banner."""
    k = Horde('lm_tusk_camp', 79); k.canopy(-4.2, 0.2, 3.6, 2.6, 2.7, turn=22); k.canopy(4.3, 0.0, 3.8, 2.7, 2.8, turn=-22); k.canopy(0.2, 4.0, 3.6, 2.5, 2.7); k.fire(0, -1.6, 1.7)
    k.banner(2.6, 3.0, 4.6, P('#2c2a30', '#3e3c44'), 1.1); k.box((0.9, 0.55, 0.5), (-2.3, 2.6, 0), rot=(0, 0, 30), paint=OLDWOOD); k.logs(-2.6, -3.4, 2, 1.5, 0.17, 60); k.torch(2.4, -3.2); k.cage(5.6, -3.4, 0.9, 25)
    for i in range(3): k.tusk(-6.6 + i * 0.2, 2.8 + i * 1.2, 2.0, (0.6, 0), 0.2, 1); k.tusk(6.7 - i * 0.2, 2.6 + i * 1.2, 2.0, (-0.6, 0), 0.2, 1)
    k.skull(-1.6, -3.9, 0, 0.36, -20); return k

def lantern_top(k, x, y, z, r, tiles, light=True, tier=1.0):
    """The strongholds' tower heads: a flared cage of lit slits, a wide shingled skirt with spikes at its rim, a spike on top."""
    n = 8; k.cyl(r * 0.86, r * 1.14, r * 0.8, (x, y, z), n=n, paint=POST, rot=(0, 0, 22.5))
    for i in range(n):
        q = k.mark(); k.box((r * 0.34, 0.12, r * 0.42), (0, -r * 0.98, z + r * 0.2), rot=(-14, 0, 0), paint=LITW if light else HIDE_L); k.group(q, rot=(0, 0, 45 * i)); k.group(q, loc=(x, y, 0)); a = math.radians(45 * i + 22.5); k.tube([(x + math.cos(a) * r * 0.9, y + math.sin(a) * r * 0.9, z - 0.1), (x + math.cos(a) * r * 1.2, y + math.sin(a) * r * 1.2, z + r * 0.85)], 0.11, LASH, n=5)
        k.tube([(x + math.cos(a) * r * 1.55, y + math.sin(a) * r * 1.55, z + r * 0.74), (x + math.cos(a) * r * 1.85, y + math.sin(a) * r * 1.85, z + r * 0.95), (x + math.cos(a) * r * 1.9, y + math.sin(a) * r * 1.9, z + r * 1.3)], [0.13, 0.1, 0.01], BONE if i % 2 else STEEL, n=5)
    k.hip(r * 2.4, r * 2.4, z + r * 0.8, r * 0.95, tiles, at=(x, y), rows=3, n=n, tip=0.22, over=0.35, curve=0.25); k.cyl(r * 0.36, r * 0.3, 0.25, (x, y, z + r * 1.72), n=8, paint=LASH); k.tube([(x, y, z + r * 1.8), (x, y, z + r * 2.6)], [0.16, 0.01], STEEL, n=6)

def hold(name, st, tiles, seed, ring=True):
    """An orc stronghold (Blackrock's, Thunder Axe): battered walls of rough black stone, a lit lantern tower over each corner and a
    greater one over the hall, a door between iron-bound leaves at the head of a stair, two huge tusks arched before it."""
    k = Horde(name, seed, st); k.house(7.4, 5.4, 0, 3.6, 5, at=(0, 2.4), nw=7, nd=5); k.box((7.9, 5.9, 0.4), (0, 2.4, 3.5), paint=POST); k.house(4.6, 3.6, 3.9, 5.2, 2, at=(0, 2.6), nw=5, nd=4)
    k.hip(7.6, 5.6, 3.9, 1.6, tiles, at=(0, 2.4), rows=4, tip=0.45, over=0.4, curve=0.2)
    for sx, sy in ((-1, 0), (1, 0)): x, y = sx * 4.6, 0.6; k.drum(1.75, 1.45, 0, 4.0, 5, n=9, at=(x, y)); lantern_top(k, x, y, 4.0, 1.35, tiles)
    for sx in (-1, 1): k.drum(1.35, 1.15, 0, 3.6, 4, n=8, at=(sx * 4.2, 4.9))
    lantern_top(k, 0, 2.6, 5.3, 1.75, tiles)
    # The door.
    k.box((2.8, 0.7, 3.5), (0, -0.55, 0), paint=POST); k.box((1.5, 0.3, 2.3), (0, -0.85, 0.75), paint=VOID)
    for s in (-1, 1):
        k.box((0.7, 0.24, 3.2), (s * 1.25, -0.98, 0.5), rot=(0, s * -5, 0), paint=STEEL); [k.box((0.8, 0.32, 0.16), (s * 1.25, -1.0, z), rot=(0, s * -5, 0), paint=LASH) for z in (0.9, 1.9, 2.9)]; [k.cyl(0.08, 0.0, 0.24, (s * 1.25, -1.1, z), rot=(90, 0, 0), n=5, paint=BONE) for z in (1.4, 2.4, 3.3)]
        k.tube([(s * 2.6, -2.9, -0.1), (s * 2.75, -2.9, 1.2), (s * 2.2, -2.8, 2.5), (s * 1.1, -2.7, 3.4), (s * 0.1, -2.65, 3.7)], [0.52, 0.5, 0.42, 0.28, 0.06], TUSK, n=9); k.ring(0.6, 0.1, 0.4, (s * 2.62, -2.9), n=9, paint=BAND); k.torch(s * 3.3, -2.0, 1.9)
    k.prism([(-1.5, 2.95), (1.5, 2.95), (1.1, 3.6), (0, 3.95), (-1.1, 3.6)], -2.9, -1.0, HIDE); k.st = st; k.steps(-1.0, 5, 1.9, 0.16, 0.42, sides=False)
    k.fire(-1.4, -5.2, 0.95); k.banner(4.0, -2.9, 3.6)
    if ring:
        k.palisade([(-6.6, -2.8), (-8.0, 0.4), (-7.2, 4.2), (-5.4, 6.6)], 2.1); k.palisade([(6.6, -2.8), (8.0, 0.4), (7.2, 4.2), (5.4, 6.6)], 2.1)
        for s in (-1, 1): k.cyl(0.9, 0.7, 0.3, (s * 6.9, -4.2, 0), n=8, paint=st.foot); [k.tube([(s * 6.9 + a, -4.2 + b, 0.2), (s * 6.9 + a * 0.7, -4.2 + b * 0.7, 3.2)], 0.13, POST, n=5) for a in (-0.7, 0.7) for b in (-0.7, 0.7)]; k.box((1.7, 1.7, 0.18), (s * 6.9, -4.2, 3.1), paint=POST); [k.box((1.7, 0.08, 0.5), (s * 6.9, -4.2 + q * 0.82, 3.25), paint=HIDE_D) for q in (-1, 1)]; [k.box((0.1, 0.1, 1.2), (s * 6.9 + a, -4.2 + b, 3.2), paint=POST) for a in (-0.7, 0.7) for b in (-0.7, 0.7)]; k.hip(1.9, 1.9, 4.3, 0.95, tiles, at=(s * 6.9, -4.2), rows=3, over=0.3)
    else:
        for x, y, r, h in ((-8.6, 3.2, 3.0, 1.7), (8.6, 3.4, 3.2, 1.8), (-5.8, 6.4, 3.0, 2.0), (6.0, 6.6, 3.0, 2.0), (0, 7.6, 3.2, 2.2), (-8.0, -1.2, 1.7, 1.0), (7.9, -0.6, 1.5, 1.3)): k.rock(r, (x, y, 0), scale=(1.1, 0.9, h), paint=Paint('#4a3a34', top='#6e564a', dark=0.55, blotch=0.4), sub=2)
    return k

def gromgol():
    """Grom'gol: the flared airship tower, its deck crowned with four banded tusks, a palisade of bleached stakes, red-roofed
    watchtowers, a red-topped hut, and the airship riding at the deck."""
    k = Horde('lm_gromgol', 82, Stone('#7c7468', '#6e665a', '#8a8274', '#98907e', '#5a5348', '#403a32')); RT = Roof('#8a3a2c', '#762f24', '#6a5a48'); X, Y = 4.2, 1.6; IV = P('#b8a88c', '#cbbca0', 0.8, 0.2)
    k.cyl(2.9, 2.6, 1.5, (X, Y, 0), n=8, paint=IV, rot=(0, 0, 22.5)); k.hip(6.0, 6.0, 1.5, 1.1, RT, at=(X, Y), n=8, rows=3, tip=0.5, over=0.3); k.cyl(1.5, 2.5, 2.6, (X, Y, 2.4), n=8, paint=IV, rot=(0, 0, 22.5))
    for i in range(8): a = math.radians(45 * i + 22.5); c, s = math.cos(a), math.sin(a); k.tube([(X + c * 2.7, Y + s * 2.7, 0), (X + c * 2.5, Y + s * 2.5, 1.5)], 0.2, POST, n=6); k.tube([(X + c * 1.5, Y + s * 1.5, 2.4), (X + c * 2.55, Y + s * 2.55, 5.0)], 0.17, POST, n=6); q = k.mark(); k.box((0.3, 0.12, 1.1), (0, -1.95, 3.3), rot=(-21, 0, 0), paint=VOID); k.group(q, rot=(0, 0, 45 * i)); k.group(q, loc=(X, Y, 0))
    k.cyl(3.0, 3.0, 0.3, (X, Y, 4.95), n=8, paint=POST, rot=(0, 0, 22.5)); k.box((3.4, 1.8, 0.2), (X - 3.4, Y, 5.05), paint=OLDWOOD)
    for i in range(12): k.box((0.48, 5.4 - abs(i - 5.5) * 0.25, 0.08), (X - 2.65 + i * 0.482, Y, 5.24), paint=OLDWOOD if i % 2 else PLANK)
    for sx in (-1, 1):
        for sy in (-1, 1): m = k.mark(); k.tusk(0, 0, 2.4, (-sx * 0.5, -sy * 0.5), 0.38, 3); k.group(m, loc=(X + sx * 1.9, Y + sy * 1.9, 5.2))
    k.box((2.6, 0.1, 1.5), (X, Y - 2.62, 0.05), paint=HIDE_L); k.box((1.1, 0.24, 1.2), (X, Y - 2.6, 0), paint=VOID)
    # (The airship, nose to the deck.)
    m = k.mark(); BAG = P('#4a4a6c', '#5e5e84', 0.7, 0.25); k.ball(2.0, (0, 0, 3.1), scale=(2.2, 1, 1), paint=BAG, sub=3)
    for x in (-2.8, -1.0, 1.0, 2.8): q = 2.03 * math.sqrt(1 - (x / 4.4) ** 2); k.tube([(x, math.cos(t) * q, 3.1 + math.sin(t) * q) for t in [math.tau * i / 14 for i in range(15)]], 0.08, STEEL, n=4)
    k.cyl(0.5, 0.0, 1.3, (-4.2, 0, 3.1), rot=(0, -90, 0), n=8, paint=STEEL); k.prism([(-1.9, 0.75), (-1.5, 0.1), (1.6, 0.1), (2.3, 0.9)], -0.65, 0.65, OLDWOOD); k.box((4.3, 1.5, 0.14), (0.2, 0, 0.8), paint=POST); [k.tube([(x, y, 0.8), (x, y * 1.3, 1.5)], 0.05, LASH, n=4) for x in (-1.5, 0.2, 1.8) for y in (-0.6, 0.6)]
    k.prism([(3.0, 3.1), (4.9, 4.4), (4.9, 1.8)], -0.07, 0.07, RED)
    k.group(m, loc=(-4.6, 3.0, 5.4))
    for x, y in ((-7.4, -1.6), (-1.2, 5.2)):
        [k.tube([(x + a, y + b, 0), (x + a * 0.8, y + b * 0.8, 3.0)], 0.14, POST, n=5) for a in (-0.9, 0.9) for b in (-0.9, 0.9)]; k.box((2.1, 2.1, 0.2), (x, y, 2.9), paint=POST); k.box((1.5, 1.5, 1.1), (x, y, 3.1), paint=IV); k.box((0.7, 1.56, 0.6), (x, y, 3.3), paint=VOID); k.hip(2.1, 2.1, 4.2, 1.1, RT, at=(x, y), rows=3, over=0.3); k.tube([(x, y, 5.2), (x, y, 6.3)], 0.04, POST, n=4); k.prism([(x, 6.3), (x + 0.9, 6.05), (x, 5.75)], y - 0.03, y + 0.03, RED)
    k.hut(-3.4, 0.2, 1.7, 10, IV, RED); k.palisade([(-9.0, 1.2), (-8.8, -3.2), (-5.4, -4.4), (-3.2, -4.4)], 2.1); k.palisade([(-0.6, -4.4), (3.4, -4.6), (7.6, -3.4), (8.4, 1.4)], 2.1); k.fire(-0.8, -1.6, 0.9)
    for x in (-3.2, -0.6): k.tusk(x, -4.4, 3.4, (0.5 if x < -2 else -0.5, 0), 0.32, 3)
    return k

def kormek():
    """Kormek's hut: sloped hide walls on a stone foot, a wide shingled brim ringed with great upright tusks, a laced dome above, tusks
    along the fence and an ox-cart beside."""
    k = Horde('lm_tusk_hut', 83); G = P('#6c625a', '#827668', 0.75, 0.3); DR = Roof('#5a4640', '#4c3a36', '#463830')
    k.cyl(2.7, 2.2, 2.5, (0, 0.6, 0), n=6, paint=G, rot=(0, 0, 0)); k.cyl(2.85, 2.8, 0.4, (0, 0.6, 0), n=6, paint=BASALT.trim)
    for i in range(6): a = math.radians(60 * i); k.tube([(math.cos(a) * 2.75, 0.6 + math.sin(a) * 2.75, 0), (math.cos(a) * 2.25, 0.6 + math.sin(a) * 2.25, 2.5)], 0.2, POST, n=6); k.tusk(math.cos(a) * 2.2, 0.6 + math.sin(a) * 2.2, 2.4, (-math.cos(a) * 0.4, -math.sin(a) * 0.4), 0.36, 0); k.group(len(k.parts) - 1, loc=(0, 0, 2.5))
    k.hip(5.0, 5.0, 2.4, 0.9, DR, at=(0, 0.6), n=6, rows=3, tip=0.45, over=0.8, turn=30); k.ball(1.5, (0, 0.6, 3.0), scale=(1, 1, 1.05), paint=HIDE_D, sub=2); [k.tube([(math.cos(a) * 1.52, 0.6 + math.sin(a) * 1.52, 3.0), (math.cos(a) * 1.1, 0.6 + math.sin(a) * 1.1, 4.12), (0, 0.6, 4.6)], 0.07, LASH, n=4) for a in [i * math.tau / 6 for i in range(6)]]
    k.prism([(-1.15, 0), (1.15, 0), (0.95, 2.1), (-0.95, 2.1)], -1.95, -1.2, STEEL); k.prism([(-0.75, 0), (0.75, 0), (0.62, 1.7), (-0.62, 1.7)], -2.05, -1.4, VOID)
    for s in (-1, 1):
        for i in range(4): x = s * (2.9 + i * 0.95); k.tusk(x, -1.5 + i * 0.35, 1.5, (-s * 0.25, 0.1), 0.17, 1); k.box((0.95, 0.12, 0.12), (x + s * 0.4, -1.4 + i * 0.35, 0.65), rot=(0, 0, s * 20), paint=OLDWOOD)
        k.torch(s * 1.7, -2.4, 1.6)
    m = k.mark(); k.box((1.5, 2.2, 0.3), (0, 0, 0.75), paint=OLDWOOD); [k.cyl(0.62, 0.62, 0.2, (sx * 0.95 - 0.1 * (sx > 0), sy * 0.75, 0.62), rot=(0, 90, 0), n=12, paint=POST) for sx in (-1, 1) for sy in (-1, 1)]; [k.tusk(sx * 0.6, sy, 0.9, (0, 0.1), 0.13, 0) for sx in (-1, 1) for sy in (-0.8, 0.8)]; k.ball(0.55, (0, 0.2, 1.2), scale=(1.1, 1.5, 0.6), paint=HIDE, sub=2); k.group(m, rot=(0, 0, 70)); k.group(m, loc=(4.6, -3.0, 0)); k.fire(-3.0, -3.6, 0.8); return k

def ogre():
    """An ogre mound: huge leaning crags, between them a cave mouth of rough slabs, a mossed roof-slab daubed with a red sign, skins on
    spears, a cauldron and gnawed bones."""
    k = Horde('lm_ogre_mound', 84); R = Paint('#66645c', top='#8c8c76', dark=0.5, blotch=0.45, var='#54564c'); G = Paint('#5c6444', top='#7e8656', dark=0.5, blotch=0.45)
    k.rock(3.6, (0, 4.2, 0), scale=(1.5, 0.9, 0.85), paint=G, sub=2)
    for x, y, r, h, t in ((-3.7, 1.9, 1.55, 5.6, 8), (3.5, 2.1, 1.5, 5.0, -9), (-6.0, 1.0, 1.4, 3.0, 14), (5.9, 1.2, 1.5, 3.2, -12), (1.4, 5.8, 1.6, 4.6, -4)):
        n = 7; m = k.mark(); v = []
        for z, q in ((-0.3, 1.1), (h * 0.35, 1.0), (h * 0.7, 0.72), (h, 0.32)): v += [(math.cos(i / n * math.tau) * r * q * k.r.uniform(0.85, 1.15), math.sin(i / n * math.tau) * r * q * 0.8 * k.r.uniform(0.85, 1.15), z + k.r.uniform(-0.2, 0.2)) for i in range(n)]
        k.mesh(v, [list(range(n))[::-1], list(range(3 * n, 4 * n))] + [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(3) for i in range(n)], R); k.group(m, rot=(0, t, k.r.uniform(0, 60))); k.group(m, loc=(x, y, 0))
    k.moss([(-3.2, 1.6, 4.3, 0.7), (3.0, 1.8, 3.9, 0.7), (0, 3.4, 2.9, 1.1)])
    for s in (-1, 1): k.box((0.9, 1.7, 2.1), (s * 1.55, -0.1, 0), rot=(0, s * -7, s * 8), paint=R, taper=0.8, jitter=0.1); k.box((0.5, 0.4, 1.9), (s * 1.0, -0.7, 0), paint=POST); k.torch(s * 2.5, -1.4, 1.9)
    k.box((2.2, 1.5, 2.0), (0, 0.5, 0), paint=VOID); m = k.mark(); k.prism([(-2.5, 0), (2.5, 0), (2.3, 0.55), (0.6, 0.95), (-1.8, 0.7)], -1.3, 1.5, R); k.tube([(-0.9, -1.38, 0.3), (-0.3, -1.38, 0.62), (0.3, -1.38, 0.3), (0.9, -1.38, 0.55)], 0.1, RED, n=4); k.ball(0.2, (0, -1.36, 0.22), scale=(1, 0.3, 1), paint=RED, sub=1); k.group(m, rot=(-10, 3, 0)); k.group(m, loc=(0, 0.1, 2.0))
    for x, y, h in ((-2.4, 0.9, 5.0), (4.6, -0.6, 3.4)): k.tube([(x, y, 0), (x + 0.1, y, h)], 0.12, POST, n=6); k.prism([(x - 0.7, h - 0.2), (x + 0.8, h - 0.1), (x + 0.6, h - 1.0), (x + 0.25, h - 1.7), (x - 0.1, h - 1.2), (x - 0.5, h - 1.6)], y - 0.2, y - 0.12, HIDE_D); k.skull(x + 0.1, y - 0.1, h, 0.3)
    k.fire(0.4, -3.4, 1.0, False); k.cyl(0.55, 0.78, 0.75, (0.4, -3.4, 0.75), n=10, paint=IRON); k.disc(0.7, (0.4, -3.4, 1.46), n=10, paint=P('#7a5a2c', '#946e38')); [k.tube([(0.4 + a, -3.4 + b, 0), (0.4 + a * 0.2, -3.4 + b * 0.2, 2.4)], 0.08, POST, n=5) for a, b in ((-1.1, 0.3), (1.1, 0.3), (0, -1.0))]
    for x, y, a in ((-2.6, -3.0, 20), (-1.9, -3.7, 70), (3.0, -3.2, -30)): t = math.radians(a); k.tube([(x, y, 0.12), (x + math.cos(t) * 0.9, y + math.sin(t) * 0.9, 0.12)], 0.09, BONE, n=5); [k.ball(0.15, (x + math.cos(t) * q, y + math.sin(t) * q, 0.12), paint=BONE, sub=1) for q in (0, 0.9)]
    k.skull(-3.4, -2.2, 0, 0.42, 25); k.cage(4.6, -2.6, 1.05, -20); k.box((1.5, 0.8, 0.5), (2.4, -1.9, 0), rot=(0, 0, 15), paint=OLDWOOD); return k

def taurajo():
    """Camp Taurajo: great white hide tents laced up their seams, a carved bull's emblem lashed over each peak, a banded gate, drum and
    drying racks."""
    k = Horde('lm_taurajo', 85); W = P('#c8b48e', '#dcccaa', 0.8, 0.2, var='#b49c74'); TEAL = P('#3c7a78', '#4c908c')
    def tent(x, y, r, h, turn):
        m = k.mark(); n = 8; prof = ((r, 0), (r * 0.98, h * 0.26), (r * 1.12, h * 0.25), (r * 0.62, h * 0.52), (r * 0.26, h * 0.86), (r * 0.12, h)); v = [(math.cos(math.tau * (i + 0.5) / n) * q, math.sin(math.tau * (i + 0.5) / n) * q, z) for q, z in prof for i in range(n)]
        k.mesh(v, [list(range(n))[::-1], list(range(5 * n, 6 * n))] + [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(5) for i in range(n)], W)
        for i in range(n):
            a = math.tau * (i + 0.5) / n; c, s = math.cos(a), math.sin(a); k.tube([(c * r * 1.03, s * r * 1.03, 0), (c * r * 1.03, s * r * 1.03, h * 0.27)], 0.12, POST, n=5); k.tube([(c * q * 1.02, s * q * 1.02, z + 0.03) for q, z in prof[2:]], 0.055, LASH, n=4)
            for q in (0.3, 0.55, 0.8): rr = r * (1.12 - q * 0.86); zz = h * (0.25 + 0.61 * q); k.box((0.34, 0.1, 0.07), (c * rr, s * rr, zz), rot=(0, 0, math.degrees(a) + 90), paint=LASH)
            q = k.mark(); d = r * math.cos(math.pi / n); k.box((r * 0.52, 0.08, h * 0.05), (0, -d, h * 0.11), paint=TEAL if i % 2 else BAND); k.group(q, rot=(0, 0, 45 * i))
        k.prism([(-0.7, 0), (0.7, 0), (0.6, h * 0.24), (0, h * 0.32), (-0.6, h * 0.24)], -r * 1.05, -r * 0.8, VOID); k.box((0.5, 0.1, 1.2), (0.62, -r * 1.06, 0), rot=(0, 14, 0), paint=HIDE)
        k.prism([(-0.16, h * 0.95), (0.16, h * 0.95), (0.24, h + 1.1), (0, h + 1.5), (-0.24, h + 1.1)], -0.12, 0.12, POST)
        for s in (-1, 1): k.tube([(s * 0.12, 0, h + 0.75), (s * 0.7, 0, h + 0.7), (s * 1.0, 0, h + 1.05), (s * 0.95, 0, h + 1.45)], [0.18, 0.17, 0.11, 0.02], TUSK, n=6)
        k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
    tent(-3.9, 0.8, 2.4, 4.4, 28); tent(4.0, 1.0, 2.4, 4.4, -28); tent(0, 4.4, 2.5, 5.0, 0)
    for s in (-1, 1): k.cyl(0.34, 0.28, 3.0, (s * 1.7, -4.6, 0), n=8, paint=POST); [k.ring(0.38, z, 0.24, (s * 1.7, -4.6), n=8, paint=c) for z, c in ((0.5, BAND), (1.3, TEAL), (2.1, TUSK))]
    k.tube([(-2.7, -4.6, 3.3), (-1.6, -4.6, 3.0), (0, -4.6, 3.15), (1.6, -4.6, 3.0), (2.7, -4.6, 3.3)], [0.1, 0.2, 0.22, 0.2, 0.1], POST, n=6); k.skull(0, -4.75, 3.2, 0.42); [k.tube([(s * 0.3, -4.6, 3.6), (s * 0.95, -4.6, 3.75), (s * 1.1, -4.6, 4.2)], [0.14, 0.11, 0.01], TUSK, n=6) for s in (-1, 1)]
    k.fire(0.2, -0.9, 1.0); m = k.mark(); [k.tube([(s * 1.0, 0, 0), (s * 0.95, 0, 1.9)], 0.08, POST, n=5) for s in (-1, 1)]; k.tube([(-1.2, 0, 1.75), (1.2, 0, 1.75)], 0.07, POST, n=5); k.prism([(-0.75, 1.6), (0.75, 1.6), (0.6, 0.6), (0, 0.4), (-0.6, 0.6)], -0.05, 0.05, HIDE_D); k.group(m, rot=(0, 0, 20)); k.group(m, loc=(-5.4, -3.0, 0))
    k.cyl(0.75, 0.6, 0.9, (4.8, -3.0, 0), n=12, paint=BAND); k.cyl(0.8, 0.8, 0.12, (4.8, -3.0, 0.88), n=12, paint=HIDE_L); k.pots([(3.4, -3.4, 0.38), (-3.0, -3.6, 0.42), (1.9, 1.9, 0.4)]); return k

def yurts():
    """The centaurs' yurts (Magram, Gelkis): low dark leather rounds, each peaked with a crest of iron-shod spikes, a longer hall with a
    row of them, ragged banners."""
    k = Horde('lm_centaur_yurts', 86); D = P('#54463c', '#6a584a', 0.75, 0.35, var='#463a34'); T2 = P('#6e4a34', '#845c42', 0.75, 0.3)
    def yurt(x, y, r, turn, peaks=((0, 0, 1.0),), long=1.0):
        m = k.mark(); n = 9; h = r * 0.62; prof = ((r, 0), (r * 0.92, h), (r * 1.1, h * 0.96), (r * 0.6, h * 1.42), (r * 0.3, h * 1.7)); v = [(math.cos(math.tau * (i + 0.5) / n) * q * long, math.sin(math.tau * (i + 0.5) / n) * q, z) for q, z in prof for i in range(n)]
        k.mesh(v, [list(range(n))[::-1], list(range(4 * n, 5 * n))] + [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(4) for i in range(n)], D)
        for i in range(n): a = math.tau * (i + 0.5) / n; c, s = math.cos(a) * long, math.sin(a); k.tube([(c * r * 1.02, s * r * 1.02, 0), (c * r * 0.95, s * r * 0.95, h), (c * r * 1.18, s * r * 1.18, h * 1.0), (c * r * 1.3, s * r * 1.3, h * 1.22)], [0.1, 0.09, 0.08, 0.01], POST, n=5); k.tube([(c * q, s * q, z + 0.03) for q, z in prof[2:]], 0.06, T2, n=4)
        for px, py, q in peaks:
            k.cyl(r * 0.5 * q, 0.05, r * 0.95 * q, (px, py, h * 1.5), n=7, paint=D); [k.tube([(px + math.cos(a) * r * 0.4 * q, py + math.sin(a) * r * 0.4 * q, h * 1.45), (px + math.cos(a) * r * 0.5 * q, py + math.sin(a) * r * 0.5 * q, h * 2.1), (px + math.cos(a) * r * 0.44 * q, py + math.sin(a) * r * 0.44 * q, h * 2.6)], [0.09, 0.07, 0.01], STEEL, n=5) for a in [i * math.tau / 5 for i in range(5)]]
        k.prism([(-0.6, 0), (0.6, 0), (0.45, h * 0.86), (-0.45, h * 0.86)], -r * 1.02, -r * 0.7, VOID); k.prism([(-0.72, 0), (-0.5, 0), (-0.36, h * 0.95), (-0.58, h * 0.95)], -r * 1.08, -r * 0.94, T2); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
    yurt(-4.6, 0.6, 1.9, 30); yurt(4.9, 0.0, 1.7, -34); yurt(0.2, 4.0, 2.3, 0, ((-1.7, 0, 0.8), (0, 0, 1.05), (1.7, 0, 0.8)), 1.55)
    for x, y, h in ((-2.2, 1.4, 4.6), (3.4, 2.4, 4.8), (-5.8, -2.4, 3.6)): k.tube([(x, y, 0), (x + 0.05, y, h)], 0.08, POST, n=5); k.prism([(x + 0.05, h - 0.1), (x + 0.75, h - 0.2), (x + 0.62, h - 1.2), (x + 0.4, h - 2.3), (x + 0.25, h - 1.7), (x + 0.05, h - 2.0)], y - 0.03, y + 0.03, P('#a04a2c', '#b85e3a'))
    k.fire(0, -1.4, 1.05); k.skull(-2.6, -3.0, 0, 0.36, 20); k.pots([(2.6, -2.8, 0.4), (3.3, -2.2, 0.3)]); [k.tusk(s * 1.9, -4.4, 2.2, (-s * 0.5, 0), 0.22, 2) for s in (-1, 1)]; m = k.mark(); [k.tube([(s * 0.9, 0, 0), (s * 0.85, 0, 1.6)], 0.08, POST, n=5) for s in (-1, 1)]; k.tube([(-1.1, 0, 1.5), (1.1, 0, 1.5)], 0.07, POST, n=5); k.prism([(-0.7, 1.42), (0.7, 1.42), (0.55, 0.5), (-0.5, 0.45)], -0.05, 0.05, HIDE); k.group(m, rot=(0, 0, -30)); k.group(m, loc=(5.0, -3.2, 0)); return k

ALL = { 'altar': lambda: altar('lm_altar_zul', TROLL, 71), 'altar_sand': lambda: altar('lm_altar_sand', SAND, 71, True), 'jintha': jintha, 'shaol': shaol, 'zulgurub': zulgurub, 'witherbark': lambda: witherbark('lm_troll_huts', HIDE_D, P('#a07c48', '#b48e58', 0.8, 0.25, var='#8a683a'), 75),
    'frostmane': frostmane, 'render': render, 'angerfang': angerfang, 'hold': lambda: hold('lm_orc_stronghold', BASALT, Roof('#54423c', '#463632', '#3c302c'), 80), 'blackrock': lambda: hold('lm_blackrock_keep', Stone('#5c4640', '#4e3a36', '#6a5048', '#785a50', '#3c2c2a', '#281e1c'), Roof('#4a3630', '#3e2c28', '#32241f'), 81, False),
    'gromgol': gromgol, 'kormek': kormek, 'ogre': ogre, 'taurajo': taurajo, 'yurts': yurts }
for n, f in ALL.items():
    if not WANT or n in WANT: f().export(OUT)
