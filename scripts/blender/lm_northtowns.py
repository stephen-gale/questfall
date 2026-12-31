# The Alliance's and the Argent Crusade's towns in Northrend whole (Steve 2026-12-30; why: lm_humantowns.py): every building WoW puts in
# Valiance Keep, Valgarde, Wintergarde Keep, Amberpine Lodge, the Argent Stand, the Argent Vanguard, the Nesingwary Base Camp and
# Valiance Landing Camp. All one country's work: cream boulders for a footing, brown timber, steep swooping roofs of blue-grey slate
# with the posts standing up through them; each may lie under snow. The census: docs/human-towns.md. Front toward -Y.
#
#   python scripts/blender/lm_northtowns.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_humantowns
from lm_humantowns import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = (ARGS[0], ARGS[1:]) if ARGS else ('', [])
NBLUE = Roof('#4c5c6e', '#3e4c5c', '#5a3e28'); CREAMST = Stone('#a8a08e', '#98907e', '#b6ae9c', '#beb6a4', '#8c8474', '#5a5448'); NPLASTER = P('#b8ae9a', '#cac0aa', 0.8, 0.14); NPLANK = P('#5a3c26', '#6c4a30', 0.7, 0.3, var='#4a301e'); GLASSN = Paint('#ffb848', dark=1.0, glow=('#e08a20', 0.3))
SNOWC = Paint('#dfe8f2', top='#f8fbff', dark=0.8, blotch=0.1, smooth=True); ARGCLOTH = P('#c8ccd4', '#e2e6ec', 0.85, 0.08); ARGBLACK = P('#24242c', '#34343e', 0.85, 0.08); ARGSUN = Paint('#fff0b0', dark=1.0, glow=('#e0b850', 0.35)); CANVASN = P('#8c7c62', '#a89678', 0.66, 0.16, var='#7c6e56'); LOGWOOD = P('#5a4230', '#70543e', 0.66, 0.32, var='#4a3626'); LOGCUT = P('#a88c64', '#bc9e74', 0.85, 0.12); BONEW_ = P('#b8b098', '#ccc4ac', 0.8, 0.12)
NOR = Sty(NBLUE, NPLASTER, NTIMB, NPLANK, GLASSN, [CREAMST.tones[0], CREAMST.tones[1], CREAMST.tones[2]], CREAMST, bush=None)

class NTown(HTown):
    def __init__(self, name, seed, snow=False): super().__init__(name, seed, NOR); self.white = snow
    def hip(self, w, d, z, rise, tiles, at=(0, 0), curve=0.0, tip=0.0, over=0.3, n=4, **kw):
        """A cap; under snow, a ragged blanket follows its upper slopes."""
        super().hip(w, d, z, rise, tiles, at=at, curve=curve, tip=tip, over=over, n=n, **kw)
        if not self.white: return
        ps = [(-1, -1), (1, -1), (1, 1), (-1, 1)] if n == 4 else [(cos(tau * (i + 0.5) / n), sin(tau * (i + 0.5) / n)) for i in range(n)]; W, D = w / 2 + over, d / 2 + over; q = 3 if n == 4 else 2; T = (0, 0.5, 1.0)
        def pt(i, u, t, off): a, b = ps[i % n], ps[(i + 1) % n]; s = tip + (1 - tip) * (1 - t); return (at[0] + (a[0] * (1 - u) + b[0] * u) * W * s, at[1] + (a[1] * (1 - u) + b[1] * u) * D * s, z + rise * (t - curve * sin(t * pi) * 0.5) + off)
        for i in range(n):
            V = []
            for c in range(q + 1):
                lo = 0.4 + (0.0 if c in (0, q) else 0.13 * ((i * 3 + c * 5) % 3 - 0.6))
                for e, t in ((0.02, lo - 0.03), (0.25, lo), (0.27, lo + (0.98 - lo) * 0.5), (0.24, 0.98)): V.append(pt(i, c / q, t, e))
            self.mesh(V, [[c * 4 + j, c * 4 + 4 + j, c * 4 + 5 + j, c * 4 + 1 + j] for c in range(q) for j in range(3)], SNOWC)
    def boulders(self, w, d, h=0.5, x=0, y=0, r=0.0):
        """The country's footing: long rounded cream boulders bedded two deep."""
        for a, (L, D) in enumerate(((w, d), (d, w), (w, d), (d, w))):
            m = self.mark(); n = max(2, round(L / 1.15))
            for i in range(n): self.box((L / n * 1.03, 0.55, h * self.r.uniform(0.85, 1.08)), (((i + 0.5) / n - 0.5) * L, -D / 2 - 0.02, 0), rot=(-7, 0, self.r.uniform(-3, 3)), paint=self.st.tones[(i + a) % 3], bevel=0.12)
            self.group(m, rot=(0, 0, 90 * a)); self.group(m, loc=(x, y, 0))
        self.box((w, d, h * 0.9), (x, y, 0), paint=self.st.joint)
    def slate(self, half, z, rise, y0, y1, **kw):
        """The swooping slate roof, along y; under snow, a drift lies along its ridge and down its lee."""
        o = dict(rows=7, bow=-0.24, sag=0.3, lift=0.55, over=0.6, ends=NTIMB); o.update(kw); snow = o.pop('only', False)
        if not snow: self.pitched(half, z, rise, y0, y1, NBLUE, **o)
        if self.white:
            w = half + o['over']; L = y1 - y0; b = o['bow']; N = 10; T = (0.45, 0.6, 0.75, 0.9, 1.0)
            for s in (-1, 1):
                def pt(t, u, e): c = 4 * u * (1 - u); q = o['over'] * rise / w * 0.6; return (s * w * (1 - t), y0 + L * u, z - q + (rise + q) * t ** (1 / (1 + b)) - o['sag'] * c * (0.4 + 0.6 * t) + o['lift'] * (1 - c) * 0.5 + e)
                V = []
                for i in range(N + 1):
                    u = 0.02 + 0.96 * i / N; lo = T[0] + 0.16 * sin(i * 2.3 + s) - (0.12 if i % 3 == 0 else 0)
                    for j, t in enumerate(T): V.append(pt(lo + (1 - lo) * j / 4, u, 0.17 + 0.11 * sin(pi * min(1, (j + 0.4) / 4))))
                self.mesh(V, [[i * 5 + j, i * 5 + 5 + j, i * 5 + 6 + j, i * 5 + 1 + j] for i in range(N) for j in range(4)], SNOWC)
    def slatex(self, half, z, rise, x0, x1, y, **kw): m = self.mark(); self.slate(half, z, rise, x0, x1, **kw); self.group(m, rot=(0, 0, -90)); self.group(m, loc=(0, y, 0))
    def drifts(self, spots):
        if self.white: [self.ball(r, (x, y, z), scale=(1.5, 1.1, k), paint=SNOWC, sub=2, jitter=r * 0.06) for x, y, z, r, k in spots]
    def rake(self, x, y, z, h, tx=0.0, ty=0.0, w=0.3): self.box((w, w, h), (x, y, z), rot=(ty, tx, 0), paint=NTIMB, taper=0.86, bevel=0.03)
    def gothwin(self, x, y, z, w=0.6, h=1.0, frame=NTIMB):
        """A pointed window, leaded, in a carved frame."""
        s = w / 2; p = lambda f, dz: [(x - s * f, z - dz), (x + s * f, z - dz), (x + s * f, z + h * 0.58), (x, z + h + dz * 1.4), (x - s * f, z + h * 0.58)]
        self.prism(p(1.42, 0.1), y - 0.08, y + 0.15, frame); self.prism(p(1.0, 0), y - 0.13, y + 0.1, NOR.glass); self.box((0.05, 0.06, h * 0.9), (x, y - 0.14, z), paint=NPLANK); self.box((w, 0.06, 0.05), (x, y - 0.14, z + h * 0.42), paint=NPLANK)
    def dormer(self, x, y, z, turn=0, s=1.0):
        """The country's narrow pointed dormer, leaning out of the slates."""
        m = self.mark(); self.box((0.72 * s, 1.0 * s, 0.75 * s), (0, 0.1, 0), paint=NPLASTER); self.gothwin(0, -0.44 * s, 0.1 * s, 0.4 * s, 0.75 * s); self.pitched(0.36 * s, 0.6 * s, 0.75 * s, -0.68 * s, 1.0 * s, NBLUE, rows=3, bow=-0.2, over=0.22, ends=NTIMB); self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, z))

# ---- the houses ----
def ninn(name, seed, snow=False):
    """The northern inn: a long hall under one steep swayed roof turned up to a horn at its gable, great posts standing up through the
    slates, raking struts down its side, a rounded open porch under a skirt of slate, a carved beam reaching out with the hanging mug sign."""
    k = NTown(name, seed, snow); W, D, H = 6.6, 3.4, 1.9; y = 1.0; F = y - D / 2; Z = 0.45; k.boulders(W + 0.1, D + 0.1, 0.5, 0, y); k.frame(W, D, H, 0, y, Z, n=6, nd=3); top = Z + H
    k.slatex(D / 2, top + 0.32, 2.55, -W / 2 - 0.7, W / 2 + 0.6, y, rows=8, sag=0.55, lift=0.9)
    for x in (-1.9, 0.15, 2.0): k.rake(x, y - 0.35, top + 1.4, 2.25, tx=-6, ty=8, w=0.26); k.box((0.4, 0.4, 0.14), (x - 0.02, y - 0.42, top + 1.9), paint=NPLANK)
    for x in (-2.75, 0.9, 2.45): k.tube([(x, F - 0.95, 0.1), (x, F - 0.5, 1.2), (x, F - 0.35, top + 0.05)], [0.19, 0.16, 0.14], NTIMB, n=5); k.rock(0.3, (x, F - 0.98, 0), paint=CREAMST.trim)
    [k.dormer(x, F + 0.25, top + 0.35, 0) for x in (0.85, 2.3)]; k.window(1.6, F - 0.08, Z + 0.6, 0.85, 0.7, NTIMB, GLASSN); k.window(2.85, F - 0.08, Z + 0.6, 0.45, 0.7, NTIMB, GLASSN)
    # (The round porch.)
    X, Y, R = -1.5, F - 0.35, 1.35; k.lathe([(R + 0.3, 0), (R + 0.28, 0.35), (R + 0.05, 0.5)], (X, Y, 0), 12, CREAMST.tones[2]); [k.rock(0.3, (X + cos(a) * (R + 0.2), Y + sin(a) * (R + 0.2), 0), paint=CREAMST.tones[i % 3]) for i, a in enumerate(rad(t) for t in (-165, -135, -105, -45, -15))]
    for i, t in enumerate((-180, -144, -108, -72, -36, 0)):
        a = rad(t); k.box((0.2, 0.2, 1.6), (X + cos(a) * R, Y + sin(a) * R, 0.48), rot=(0, 0, t), paint=NTIMB)
        if i in (0, 1, 3, 4): b = rad(t + 36); M = ((cos(a) + cos(b)) / 2 * R, (sin(a) + sin(b)) / 2 * R); k.box((0.1, R * 0.62, 0.62), (X + M[0], Y + M[1], 0.5), rot=(0, 0, t + 18), paint=NPLANK); k.box((0.18, R * 0.66, 0.1), (X + M[0], Y + M[1], 1.1), rot=(0, 0, t + 18), paint=NTIMB)
    k.prism([(X - 0.45, Z), (X + 0.45, Z), (X + 0.45, 1.75), (X, 2.1), (X - 0.45, 1.75)], F - 0.1, F + 0.2, VOID); m = k.mark(); k.hip(2.7, 2.7, 0, 1.45, NBLUE, rows=4, n=10, tip=0.06, over=0.45, curve=0.25); k.group(m, loc=(X, Y, 2.0)); [k.box((0.95, 0.34, 0.36 - 0.13 * i), (X, Y - R - 0.3 - 0.3 * i, 0), paint=CREAMST.tones[i]) for i in range(2)]
    k.stack(1.5, y + 1.35, 1.8, 5.5, 0.75, 0.75)
    # (The beam and its sign.)
    gx = -W / 2 - 0.55; tz = top + 0.1 + 2.7 + 0.1; k.tube([(gx + 1.0, y, tz - 0.35), (gx + 0.2, y - 0.25, tz + 0.05), (gx - 0.35, y - 1.6, tz + 0.2)], [0.24, 0.22, 0.17], NTIMB, n=5); [k.tube([(gx - 0.28 + 0.0, y - 1.45 + s * 0.24, tz + 0.1), (gx - 0.28, y - 1.45 + s * 0.24, tz - 0.4)], 0.025, IRON, n=4) for s in (-1, 1)]
    m = k.mark(); k.prism([(-0.5, 0.75), (0.5, 0.75), (0.45, 0.2), (0, -0.2), (-0.45, 0.2)], -0.07, 0.07, NPLASTER); k.prism([(-0.42, 0.68), (0.42, 0.68), (0.38, 0.23), (0, -0.1), (-0.38, 0.23)], -0.1, 0.1, NPLANK); k.box((0.34, 0.26, 0.36), (-0.04, 0, 0.18), paint=GOLD); k.box((0.38, 0.28, 0.1), (-0.04, 0, 0.5), paint=IVORYSTONE, bevel=0.03); k.box((0.12, 0.24, 0.22), (0.2, 0, 0.24), paint=GOLD); k.group(m, loc=(gx - 0.28, y - 1.45, tz - 1.15)); 
    k.flowers(1.6, F - 0.35, 0.35, 1.0); k.cask(3.3, F - 0.6, 0, 0.3, 0.65, tap=False); k.cratex(3.4, F - 1.25, 0.5, 14); k.lantern(X + 0.85, F - 0.3, 1.45, 1.1); k.drifts([(-3.4, y + 1.6, 0, 0.7, 0.4), (3.5, y + 0.5, 0, 0.6, 0.4), (0.4, F - 1.1, 0, 0.5, 0.25)]); return k

def nhouse1(name, seed, snow=False):
    """The low northern house: half-timbered walls between great raking corner struts, a long swayed roof with a pair of pointed dormers, a
    tapering stone stack at its end."""
    k = NTown(name, seed, snow); W, D, H = 4.6, 3.0, 1.55; y = 0.45; F = y - D / 2; Z = 0.4; top = Z + H; k.boulders(W + 0.1, D + 0.1, 0.45, 0, y); k.frame(W, D, H, 0, y, Z, n=5, nd=3); k.slatex(D / 2, top + 0.22, 2.0, -W / 2 - 0.6, W / 2 + 0.6, y, sag=0.35, lift=0.5)
    for sx in (-1, 1):
        for sy in (-1, 1): k.tube([(sx * (W / 2 + 0.45), y + sy * (D / 2 + 0.5), 0.05), (sx * (W / 2 + 0.2), y + sy * (D / 2 + 0.28), top * 0.6), (sx * (W / 2 + 0.05), y + sy * (D / 2 + 0.1), top + 0.1)], [0.2, 0.17, 0.15], NTIMB, n=5); k.rock(0.27, (sx * (W / 2 + 0.48), y + sy * (D / 2 + 0.52), 0), paint=CREAMST.trim)
    [k.dormer(x, F + 0.25, top + 0.25) for x in (-0.95, 0.95)]; k.door(0, F - 0.07, Z, 0.85, 1.25); [k.box((1.2, 0.34, Z - 0.14 * i), (0, F - 0.4 - 0.3 * i, 0), paint=CREAMST.tones[i], bevel=0.05) for i in range(3)]; [k.window(x, F - 0.08, Z + 0.5, 0.7, 0.55, NTIMB, GLASSN) for x in (-1.35, 1.35)]
    k.stack(-W / 2 - 0.15, y + 0.35, 0, 4.6, 0.8, 0.95); k.lantern(0.75, F - 0.3, 1.35, 1.0); k.logs(1.75, F - 0.85, 3, 0.85, 0.13, 90); k.barrel(-1.7, F - 0.65, 0.3); k.drifts([(-2.4, F - 0.3, 0, 0.5, 0.35), (2.7, y, 0, 0.6, 0.4)]); return k

def nhouse2(name, seed, snow=False):
    """The tall northern house: two steep gables of unequal height side by side, sweeping up to points, a little eight-sided oriel under its
    own cap between them, a stack at the end wall."""
    k = NTown(name, seed, snow); y = 0.5; Z = 0.45; k.boulders(4.9, 3.1, 0.5, 0, y); F = y - 1.5; k.frame(4.8, 3.0, 1.55, 0, y, Z, n=5, nd=3, brace=False); top = Z + 1.55
    for x, w, r, z, f in ((-1.15, 2.4, 2.9, top + 0.45, -0.45), (1.3, 2.0, 2.0, top + 0.15, -0.1)):
        k.box((w, 3.0 - f, z - top + 0.1), (x, y + f / 2, top - 0.05), paint=NPLASTER); G = F + f; m = k.mark(); k.slate(w / 2, z, r, -0.55, 3.0 - f + 0.45, over=0.42, sag=0.2, lift=0.7, ends=NPLASTER); k.at(m, x, G); [k.tube([(x + s * w / 2, G - 0.03, top - 0.1), (x + s * w / 2, G - 0.03, z + 0.1)], 0.14, NTIMB, n=4) for s in (-1, 1)]; k.box((w + 0.2, 0.22, 0.2), (x, G - 0.05, z - 0.05), paint=NTIMB); k.gothwin(x, G - 0.22, z + 0.2, 0.55, 0.95); k.box((0.17, 0.2, 0.6), (x, G - 0.26, z + r * 0.62), paint=NTIMB)
        [k.box((0.15, 0.5, 0.16), (x + s * w * 0.42, G - 0.05, top - 0.35), rot=(-38, 0, 0), paint=NTIMB) for s in (-1, 1)] if f < -0.2 else None
    X = 0.35; k.lathe([(0.35, 1.45), (0.62, 1.8), (0.62, 2.7)], (X, F - 0.35, 0), 8, NPLASTER); [k.box((0.27, 0.1, 0.55), (X + sin(rad(t)) * 0.6, F - 0.35 - cos(rad(t)) * 0.6, 2.0), rot=(0, 0, t), paint=GLASSN) for t in (-45, 0, 45)]; k.ring(0.68, 1.75, 0.12, (X, F - 0.35), n=8, paint=NTIMB); k.ring(0.68, 2.62, 0.12, (X, F - 0.35), n=8, paint=NTIMB); m = k.mark(); k.hip(1.25, 1.25, 2.72, 1.15, NBLUE, rows=3, n=8, over=0.22, curve=0.15); k.at(m, X, F - 0.35)
    k.prism([(X - 0.45, Z), (X + 0.45, Z), (X + 0.45, 1.3), (X, 1.65), (X - 0.45, 1.3)], F - 0.14, F + 0.2, NTIMB); k.prism([(X - 0.32, Z), (X + 0.32, Z), (X + 0.32, 1.25), (X, 1.5), (X - 0.32, 1.25)], F - 0.19, F + 0.2, NPLANK); [k.box((1.1, 0.34, Z - 0.14 * i), (X, F - 0.4 - 0.3 * i, 0), paint=CREAMST.tones[i], bevel=0.05) for i in range(3)]
    k.window(-1.3, F - 0.08, Z + 0.5, 0.95, 0.6, NTIMB, GLASSN); k.window(1.75, F - 0.08, Z + 0.5, 0.6, 0.6, NTIMB, GLASSN); k.stack(2.6, y + 0.4, 0, 4.75, 0.72, 0.85); k.flowers(-1.3, F - 0.38, Z + 0.1, 0.9); k.barrel(2.2, F - 0.7, 0.28); k.drifts([(-2.6, y + 0.3, 0, 0.55, 0.4), (2.5, y - 1.0, 0, 0.45, 0.3)]); return k

def nhouse3(name, seed, snow=False):
    """The steep northern cottage: one gable end-on, its ridge climbing to a horn at the front, a hooded bay beneath, a broad stack against
    its flank, steps up the side."""
    k = NTown(name, seed, snow); y = 0.35; Z = 0.45; W, D = 3.5, 3.7; F = y - D / 2; k.boulders(W + 0.1, D + 0.1, 0.5, 0, y); k.frame(W, D, 1.5, 0, y, Z, n=3, nd=4); top = Z + 1.5
    m = k.mark(); k.pitched(W / 2, top + 0.05, 2.75, -0.75, D + 0.4, NBLUE, rows=8, bow=-0.26, sag=0.5, lift=1.0, over=0.6, ends=NPLASTER); k.at(m, 0, F)
    if snow: m = k.mark(); k.slate(W / 2, top + 0.05, 2.75, -0.75, D + 0.4, only=True, sag=0.5, lift=1.0, over=0.6, bow=-0.26); k.at(m, 0, F)
    k.box((W, 0.24, 0.22), (0, F - 0.42, top + 0.12), paint=NTIMB); k.gothwin(0, F - 0.42, top + 0.65, 0.62, 1.15); [k.box((0.16, 0.2, 1.5), (s * 0.72, F - 0.42, top + 0.3), rot=(0, -s * 17, 0), paint=NTIMB) for s in (-1, 1)]; k.tube([(0, F - 0.5, top + 2.9), (0, F - 1.05, top + 3.45)], [0.16, 0.1], NTIMB, n=5)
    k.box((1.7, 0.6, 1.0), (0.45, F - 0.25, Z + 0.3), paint=NPLASTER); k.window(0.45, F - 0.56, Z + 0.55, 1.15, 0.55, NTIMB, GLASSN); m = k.mark(); [k.box((0.4, 0.85, 0.1), (-0.78 + i * 0.4, 0, 0.03 * (i % 2)), paint=NBLUE.rows[i % 2]) for i in range(5)]; k.group(m, rot=(26, 0, 0)); k.group(m, loc=(0.45, F - 0.4, Z + 1.32)); k.door(-1.12, F - 0.06, Z, 0.72, 1.25); [k.box((0.95, 0.34, Z - 0.14 * i), (-1.12, F - 0.35 - 0.3 * i, 0), paint=CREAMST.tones[i], bevel=0.05) for i in range(3)]
    k.stack(W / 2 + 0.3, y + 0.5, 0, 4.9, 0.8, 0.95); m = k.mark(); k.dormer(0, 0, 0, -90, 0.9); k.at(m, -W / 2 + 0.35, y + 0.3, top + 0.5); k.cratex(1.6, F - 0.95, 0.55, 16); k.lantern(-0.55, F - 0.25, 1.4, 1.0); k.drifts([(2.2, F - 0.1, 0, 0.45, 0.35), (-2.1, y + 1.0, 0, 0.5, 0.35)]); return k

def nkeep(name, seed, snow=False):
    """The northern barracks: a battlemented court of pale stone with a square timbered tower capped in slate at every corner, and one tall
    waisted look-out over all, open at its head under a spired cap; blue banners down its front, a pointed gate up steps."""
    k = NTown(name, seed, snow); Y = 0.75; k.box((6.4, 5.6, 0.5), (0, Y, 0), paint=CREAMST.foot, taper=0.97, bevel=0.06); k.house(5.6, 4.8, 0.3, 2.7, 4, at=(0, Y), nw=8, nd=6, corners=False); F = Y - 2.4
    for a, (L, D) in enumerate(((5.6, 4.8), (4.8, 5.6), (5.6, 4.8), (4.8, 5.6))): m = k.mark(); k.box((L, 0.3, 0.2), (0, -D / 2 - 0.05, 2.5), paint=NTIMB); [k.box((0.55, 0.42, 0.5), ((i - 2.5) * 0.72, -D / 2 + 0.15, 2.7), paint=CREAMST.tones[i % 3], taper=0.92, bevel=0.03) for i in range(6)]; k.group(m, rot=(0, 0, 90 * a)); k.group(m, loc=(0, Y, 0))
    def tower(x, y, w, h, cap):
        q = k.mark(); k.box((w * 1.25, w * 1.25, 0.6), (0, 0, 0), paint=CREAMST.trim, taper=0.9, bevel=0.06); k.house(w, w, 0.5, h, max(3, round(h / 0.7)), at=(0, 0), nw=2, nd=2, corners=False)
        for a in range(4): m = k.mark(); [k.box((0.2, 0.2, h - 0.35), (s * w / 2, -w / 2 - 0.02, 0.5), paint=NTIMB) for s in (-1, 1)]; [k.box((w + 0.3, 0.2, 0.17), (0, -w / 2 - 0.05, z), paint=NTIMB) for z in (h * 0.55, h - 0.1)]; [k.box((0.13, 0.17, h * 0.33), (s * w * 0.25, -w / 2 - 0.04, h * 0.6), rot=(0, s * 30, 0), paint=NTIMB) for s in (-1, 1)]; [k.box((0.16, 0.16, 0.6), (s * w / 2 * 1.1, -w / 2 * 1.1, h + 0.1), paint=NTIMB) for s in (-1, 1)]; k.box((w * 0.8, 0.1, 0.42), (0, -w / 2 * 0.86, h + 0.15), paint=VOID); k.group(m, rot=(0, 0, 90 * a))
        k.box((w * 1.26, w * 1.26, 0.14), (0, 0, h), paint=NPLANK); k.box((w * 1.26, w * 1.26, 0.12), (0, 0, h + 0.65), paint=NTIMB); k.hip(w * 1.2, w * 1.2, h + 0.75, cap, NBLUE, rows=4, over=0.25, curve=0.16); k.group(q, loc=(x, y, 0))
    for sx in (-1, 1):
        for sy in (-1, 1): tower(sx * 2.7, Y + sy * 2.3, 1.5, 3.6 if sy < 0 else 3.9, 1.4)
    lx, ly = -0.9, Y + 1.0; k.mesh([(lx + sx * w, ly + sy * w, z) for z, w in ((2.4, 0.95), (4.2, 0.68), (5.9, 0.66), (6.7, 0.85)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [[4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j] for i in range(3) for j in range(4)] + [[12, 13, 14, 15]], NPLASTER)
    for a in range(4): m = k.mark(); [k.tube([(s * w, -w, z) for z, w in ((2.4, 0.97), (4.2, 0.7), (5.9, 0.68), (6.7, 0.88), (7.6, 0.85))], 0.13, NTIMB, n=4) for s in (-1, 1)]; [k.box((2 * w + 0.2, 0.18, 0.16), (0, -w, z), paint=NTIMB) for z, w in ((3.6, 0.78), (5.0, 0.67), (6.65, 0.95), (7.0, 0.93))]; k.tube([(-0.7, -0.75, 3.7), (0.62, -0.69, 5.0)], 0.08, NTIMB, n=4); k.group(m, rot=(0, 0, 90 * a)); k.group(m, loc=(lx, ly, 0))
    m = k.mark(); k.hip(1.9, 1.9, 7.6, 1.35, NBLUE, rows=4, over=0.42, curve=0.3); k.lathe([(0.1, 8.9), (0.17, 9.05), (0.06, 9.25), (0.02, 9.9)], (0, 0, 0), 7, IRONB); k.at(m, lx, ly); k.ball(0.25, (lx, ly, 6.95), paint=GLASSN, sub=1)
    k.box((5.0, 4.2, 0.12), (0, Y, 2.96), paint=NPLANK); k.box((1.5, 1.3, 0.1), (0.95, Y - 0.35, 3.07), paint=VOID); [k.box((1.7, 0.14, 0.14), (0.95, Y - 0.35 + q * 0.7, 3.07), paint=NTIMB) for q in (-1, 1)]; [k.box((0.14, 1.5, 0.14), (0.95 + q * 0.8, Y - 0.35, 3.07), paint=NTIMB) for q in (-1, 1)]; k.cratex(1.5, Y + 1.0, 0.5, 15, 3.07); k.barrel(-1.5, Y - 0.6, 0.25, 3.07)
    k.prism([(-0.85, 0.3), (0.85, 0.3), (0.85, 1.65), (0, 2.45), (-0.85, 1.65)], F - 0.22, F + 0.1, NTIMB); k.prism([(-0.6, 0.3), (0.6, 0.3), (0.6, 1.5), (0, 2.1), (-0.6, 1.5)], F - 0.28, F + 0.1, VOID); [k.box((0.07, 0.08, 1.35), (x, F - 0.3, 0.75), paint=IRON) for x in (-0.4, -0.13, 0.13, 0.4)]; [k.box((2.0 + 0.3 * i, 0.4, 0.33 - 0.11 * i), (0, F - 0.4 - 0.36 * i, 0), paint=CREAMST.tones[i]) for i in range(3)]; [k.banner(s * 1.55, F - 0.2, 0.75, 0.75, 1.65) for s in (-1, 1)]; k.torch(-1.05, F - 0.85, 1.4); k.torch(1.05, F - 0.85, 1.4)
    k.drifts([(-3.4, Y + 0.2, 0, 0.6, 0.4), (3.4, Y - 0.2, 0, 0.6, 0.4), (1.9, F - 0.8, 0, 0.5, 0.25)]); return k

def ntower(name, seed, snow=False):
    """The northern watchtower: eight sides of pale stone between raking brown posts, a railed gallery open all round under a tall slate cone,
    the Alliance's banner on its face."""
    k = NTown(name, seed, snow); n = 8; T = 22.5; k.cyl(2.0, 1.75, 0.9, (0, 0, 0), n=n, rot=(0, 0, T), paint=CREAMST.trim); k.drum(1.6, 1.42, 0.8, 4.3, 5, n=n); k.ring(1.65, 0.85, 0.16, n=n, paint=NTIMB)
    for i in range(n): m = k.mark(); k.tube([(0, -1.72, 0.8), (0, -1.56, 3.9), (0, -1.75, 4.5), (0, -1.72, 5.5)], [0.15, 0.13, 0.13, 0.11], NTIMB, n=4); k.box((0.14, 0.6, 0.14), (0, -1.5, 3.85), rot=(-42, 0, 0), paint=NTIMB); k.group(m, rot=(0, 0, 45 * i + 22.5)); m = k.mark(); k.box((1.25, 0.14, 0.14), (0, -1.5, 3.2), paint=NTIMB); k.box((1.4, 0.12, 0.12), (0, -1.66, 5.0), paint=NTIMB); [k.box((0.1, 0.1, 0.45), (x, -1.66, 4.6), paint=NTIMB) for x in (-0.3, 0.3)]; k.group(m, rot=(0, 0, 45 * i))
    k.cyl(1.85, 1.85, 0.18, (0, 0, 4.42), n=n, paint=NPLANK); k.cyl(1.05, 1.05, 0.95, (0, 0, 4.55), n=n, paint=VOID); k.cyl(1.85, 1.85, 0.12, (0, 0, 5.45), n=n, paint=NTIMB); k.hip(3.5, 3.5, 5.52, 2.0, NBLUE, rows=6, n=n, over=0.35, curve=0.08); k.cyl(0.06, 0.02, 0.6, (0, 0, 7.45), n=5, paint=IRON); k.banner(0, -1.62, 1.55, 0.85, 1.7); 
    k.drifts([(1.6, -0.9, 0, 0.6, 0.35), (-1.5, 0.9, 0, 0.6, 0.4)])
    return k

def nstable(name, seed, snow=False):
    """The northern stable: a long swayed roof on square raking posts, three open bays bedded with straw behind a rail."""
    k = NTown(name, seed, snow); W, D, H = 5.0, 2.7, 1.75; y = 0.4; F = y - D / 2; k.box((W + 0.4, D + 0.4, 0.1), (0, y, 0), paint=EARTH)
    for i in range(4):
        x = (i / 3 - 0.5) * W
        for s in (-1, 1): k.box((0.62, 0.62, 0.4), (x, y + s * D / 2, 0), paint=CREAMST.tones[i % 3], bevel=0.08); k.box((0.3, 0.3, H), (x, y + s * D / 2, 0.2), rot=(s * 3, 0, 0), paint=NTIMB); [k.box((0.15, 0.17, 0.7), (x + q * 0.3, y + s * D / 2, H - 0.45), rot=(0, q * 42, 0), paint=NTIMB) for q in (-1, 1) if 0 <= i + q <= 3]
        k.box((0.12, D - 0.2, 1.0), (x, y, 0.15), paint=NPLANK)
    k.box((W, 0.14, H), (0, y + D / 2 - 0.05, 0.1), paint=NPLANK); [k.box((W + 0.5, 0.28, 0.24), (0, y + s * D / 2, H + 0.1), paint=NTIMB) for s in (-1, 1)]; k.slatex(D / 2, H + 0.46, 1.35, -W / 2 - 0.5, W / 2 + 0.5, y, rows=5, sag=0.35, lift=0.4, bow=-0.1)
    for i in range(3): x = (i - 1) * W / 3; [k.box((W / 3 - 0.3, 0.12, 0.13), (x, F, z), paint=NTIMB) for z in (0.5, 0.95)] if i != 1 else None; k.ball(0.55, (x, y + 0.2, 0.15), scale=(1.1, 1.3, 0.45), paint=HAYGOLD, sub=2, jitter=0.07); k.box((0.95, 0.34, 0.4), (x, y + D / 2 - 0.4, 0.75), paint=NTIMB)
    [k.box((0.8, 0.5, 0.42), (2.0 + dx, F - 0.7, z), rot=(0, 0, t), paint=HAYGOLD, bevel=0.05) for dx, z, t in ((0, 0, 6), (-0.75, 0, -4), (-0.35, 0.42, 10))]; k.box((1.2, 0.48, 0.42), (-1.5, F - 0.6, 0), paint=NTIMB); k.box((1.0, 0.32, 0.05), (-1.5, F - 0.6, 0.4), paint=WATERB); k.lantern(-0.55, F - 0.22, 1.25, 1.0); k.drifts([(-2.8, y, 0, 0.5, 0.35), (2.9, y + 0.8, 0, 0.5, 0.35)]); return k

def nframe(name, seed, snow=False, ruin=False):
    """A house half raised, its footing laid and its great rafters up, with ladder, scaffold and new planks; or (`ruin`) half shot away: the
    frame askew, slates hanging, the floor stove in and smouldering."""
    k = NTown(name, seed, snow); W, D = 3.5, 3.4; y = 0.4; F = y - D / 2; Z = 0.45; k.boulders(W + 0.1, D + 0.1, 0.5, 0, y); k.box((W - 0.2, D - 0.2, 0.1), (0, y, 0.44), paint=NPLANK); w = NTIMB if not ruin else CHARW
    for i in range(4):
        Y = F + i * D / 3; h = (2.9 + 0.5 * (1 - i / 3)); lean = 0 if not ruin else k.r.uniform(-9, 9)
        if ruin and i == 1: continue
        m = k.mark(); [k.box((0.22, 0.22, 1.5), (s * W / 2, 0, Z), paint=NTIMB) for s in (-1, 1)]; [k.tube([(s * (W / 2 + 0.35), 0, 1.6), (s * W * 0.27, 0, 2.6), (0, 0, 1.75 + h)] if not (ruin and s > 0 and i > 1) else [(s * (W / 2 + 0.35), 0, 1.6), (s * W * 0.32, 0, 2.5)], 0.13, w if i % 2 else NTIMB, n=4) for s in (-1, 1)]; k.box((W + 0.3, 0.2, 0.2), (0, 0, 1.85), paint=NTIMB); k.box((W * 0.55, 0.16, 0.16), (0, 0, 3.0), paint=w) if not ruin or i < 1 else None; k.group(m, rot=(0, lean * 0.6, lean)); k.group(m, loc=(0, Y, 0))
    [k.box((0.2, D + 0.2, 0.2), (s * W / 2, y, 1.85), paint=NTIMB) for s in (-1, 1)]; k.tube([(0, F - 0.55, 5.35), (0, y, 4.95), (0, y + D / 2, 4.75)] if not ruin else [(0, F - 0.55, 5.3), (0.1, F + 0.9, 4.75)], 0.14, NTIMB, n=5)
    k.box((W - 0.1, 0.14, 1.35), (0, y + D / 2 - 0.05, Z), paint=NPLASTER); [k.box((0.16, 0.18, 1.35), (x, y + D / 2 - 0.12, Z), rot=(0, t, 0), paint=NTIMB) for x, t in ((-0.7, 24), (0.7, -24))]
    if not ruin:
        [k.box((0.14, D * 0.9, 0.1), (-(W / 2 + 0.2) + j * 0.38, y, 1.95 + j * 0.72), rot=(0, -62, 0), paint=PLANK) for j in range(3)]; k.box((1.1, D * 0.55, 0.1), (0.9, y + 0.6, 1.96), paint=PLANK)
        for x in (-1.9, -0.7): k.tube([(x, F - 0.85, 0), (x, F - 0.75, 3.1)], 0.055, PLANK, n=5)
        k.box((1.7, 0.6, 0.08), (-1.3, F - 0.7, 1.7), paint=PLANK); k.tube([(-1.9, F - 0.86, 0.3), (-0.7, F - 0.86, 1.6)], 0.045, PLANK, n=4); [k.tube([(1.0 + s * 0.2, F - 0.9, 0), (1.0 + s * 0.2, F - 0.1, 2.2)], 0.045, PLANK, n=4) for s in (-1, 1)]; [k.box((0.42, 0.06, 0.05), (1.0, F - 0.9 + 0.8 * i / 7, 0.05 + 2.15 * i / 7), paint=PLANK) for i in range(1, 7)]
        [k.box((1.5, 0.22, 0.09), (2.0, F - 0.8 + (i % 3) * 0.24, 0.02 + (i // 3) * 0.1), rot=(0, 0, k.r.uniform(-3, 3)), paint=PLANK) for i in range(8)]; [k.box((0.3, 0.2, 0.16), (-2.3 + (i % 2) * 0.32, F + 0.1 + (i % 3) * 0.05, (i // 2) * 0.17), paint=CREAMST.tones[i % 3]) for i in range(6)]
    else:
        m = k.mark(); [k.box((0.55, 0.62, 0.1), (-1.55 + r * 0.42, F + 0.2 + j * 0.55, 2.0 + r * 0.78 + 0.03 * (j % 2)), rot=(0, -60, k.r.uniform(-5, 5)), paint=NBLUE.rows[(r + j) % 2]) for r in range(3) for j in range(4 - r)]
        [k.tube([a, b], [0.13, 0.09], CHARW, n=5) for a, b in (((-0.2, F - 0.9, 0.05), (0.7, y, 1.9)), ((1.9, F - 0.3, 0.05), (0.4, y + 0.6, 1.4)), ((-1.2, y, 0.5), (0.8, y + 1.0, 2.4)))]; [k.box((0.55, 0.42, 0.09), (k.r.uniform(-1.8, 2.2), F - 0.6 + k.r.uniform(-0.4, 0.4), 0.03), rot=(k.r.uniform(-14, 14), k.r.uniform(-14, 14), k.r.uniform(0, 180)), paint=NBLUE.rows[i % 2]) for i in range(8)]; k.ball(0.3, (0.4, y, 0.6), scale=(1.2, 1, 0.9), paint=EMBER_G, sub=1); k.rock(0.4, (0.9, y - 0.4, 0.45), paint=CHARW)
    k.drifts([(-2.2, y + 0.5, 0, 0.5, 0.35), (2.2, y + 1.0, 0, 0.5, 0.35), (0.4, y + 0.6, 0.5, 0.5, 0.2)]); return k

# ---- tents, stalls ----
def logtent(name, seed, snow=False):
    """The soldiers' northern tent: canvas thrown over a frame of crossed logs, the side walls laid up in logs, its end boarded with a dark
    way in, long poles crossing over the peak."""
    k = NTown(name, seed, snow); W, D = 1.65, 3.2; y = 0.2; H = 2.6; B = 0.75; F = y - D / 2
    for s in (-1, 1): [k.cyl(0.16, 0.15, D, (s * W, y + D / 2, 0.16 + i * 0.28), rot=(90, 0, 0), n=7, paint=LOGWOOD) for i in range(3)]; [k.cyl(0.13, 0.13, 0.02, (s * W, F - 0.01, 0.16 + i * 0.28), rot=(90, 0, 0), n=7, paint=LOGCUT) for i in range(3)]
    N = 7
    def p(u, t, o=0.0): s = 1 if t >= 0 else -1; a = abs(t); return (s * (W + 0.35) * a, F - 0.25 + (D + 0.5) * u, H - 0.38 * sin(pi * u) + o - (H - B) * a ** 0.93)
    V = [p(i / N, j / 4) for i in range(N + 1) for j in range(-4, 5)]; V2 = [p(i / N, j / 4, -0.07) for i in range(N + 1) for j in range(-4, 5)]; f = [[i * 9 + j, i * 9 + j + 1, i * 9 + 10 + j, i * 9 + 9 + j] for i in range(N) for j in range(8)]; n = len(V); k.mesh(V + V2, f + [[n + q for q in reversed(t)] for t in f], CANVASN)
    [k.tube([(p(u, t)[0], p(u, t)[1], p(u, t)[2] + 0.02) for t in (-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1)], 0.035, STITCHROPE, n=4) for u in (2 / 7, 5 / 7)]
    for yy in (F - 0.2, y + D / 2 + 0.15): [k.tube([(s * (W + 0.45), yy, 0), (-s * 0.35, yy + 0.06 * s, H + 0.55)], [0.1, 0.07], LOGWOOD, n=6) for s in (-1, 1)]; k.tube([(-0.25, yy, H + 0.12), (0.25, yy, H + 0.12)], 0.11, STITCHROPE, n=6)
    for yy in (F + 0.02, y + D / 2 - 0.05): [k.box((0.345, 0.12, 0.35 + (H - 0.65) * (1 - abs(x) / 1.75) + 0.25), (x, yy, 0.05), paint=LOGWOOD) for x in (-1.45, -1.13, -0.8, 0.8, 1.13, 1.45)]
    k.box((1.35, 0.1, 1.7), (0, F + 0.06, 0.05), paint=SOOT); k.box((1.6, 0.17, 0.17), (0, F - 0.03, 1.72), paint=LOGWOOD); [k.box((0.55, 0.06, 1.55), (s * 0.42, F - 0.06, 0.12), rot=(0, 0, -s * 20), paint=CANVASN) for s in (-1,)]
    [(k.tube([(s * (W + 0.25), yy, B + 0.1), (s * (W + 0.95), yy, 0.02)], 0.022, STITCHROPE, n=4), k.box((0.09, 0.09, 0.32), (s * (W + 0.95), yy, 0), rot=(0, s * 20, 0), paint=LOGWOOD)) for s in (-1, 1) for yy in (y - 0.9, y + 0.1, y + 1.1)]
    k.cratex(1.55, F - 0.6, 0.55, 10); k.barrel(-1.5, F - 0.55, 0.27); (k.ball(0.8, (0, y + 0.3, H - 0.3), scale=(0.75, 1.9, 0.25), paint=SNOWC, sub=2, jitter=0.05) if snow else None); k.drifts([(-2.3, y, 0, 0.45, 0.35), (2.2, y + 1.0, 0, 0.4, 0.3)]); return k
def atent(name, seed, snow=False, cloth=None, argent=False):
    """The ranks' small tent: a plain wedge of canvas on two crossed poles, guyed out behind, a bedroll within."""
    k = NTown(name, seed, snow); L = 2.9; y = 0.1; H = 2.15; W = 1.25; F = y - L / 2; c = cloth or CANVASN; N = 6
    def p(u, t, o=0.0): a = abs(t); return ((1 if t >= 0 else -1) * W * a ** 0.95, F + L * u, max(0.0, (H - 0.18 * sin(pi * u)) * (1 - a) + o))
    V = [p(i / N, j / 4) for i in range(N + 1) for j in range(-4, 5)]; V2 = [p(i / N, j / 4, -0.06) for i in range(N + 1) for j in range(-4, 5)]; f = [[i * 9 + j, i * 9 + j + 1, i * 9 + 10 + j, i * 9 + 9 + j] for i in range(N) for j in range(8)]; n = len(V); k.mesh(V + V2, f + [[n + q for q in reversed(t)] for t in f], c)
    k.prism([(-W * 0.9, 0), (W * 0.9, 0), (0, H - 0.15)], F + 0.35, F + 0.4, SOOT); k.prism([(-W * 0.98, 0), (W * 0.98, 0), (0, H - 0.05)], y + L / 2 - 0.1, y + L / 2 - 0.04, c); [k.prism([(s * 0.5, 0), (s * W * 1.0, 0), (s * 0.02, H - 0.08), (s * 0.3, 0.9)], F + 0.05, F + 0.1, c) for s in (-1, 1)]; [k.tube([(s * (0.3 + j * 0.24), F + 0.0, 1.55 - j * 0.42), (s * (0.42 + j * 0.24), F + 0.0, 1.6 - j * 0.42)], 0.03, STITCHROPE, n=4) for s in (-1, 1) for j in range(3)]
    for yy in (F + 0.02, y + L / 2 - 0.02): [k.tube([(s * W * 1.02, yy, 0), (-s * 0.2, yy, H + 0.42)], [0.07, 0.05], LOGWOOD, n=5) for s in (-1, 1)]
    [(k.tube([(0.0, y + L / 2, H), (s * 0.7, y + L / 2 + 0.95, 0.02)], 0.022, STITCHROPE, n=4), k.box((0.08, 0.08, 0.32), (s * 0.7, y + L / 2 + 0.95, 0), rot=(20, 0, 0), paint=LOGWOOD)) for s in (-1, 1)]; k.box((0.6, 0.9, 0.1), (0, F + 0.0, 0.0), paint=SACKCLOTH); k.cyl(0.15, 0.15, 0.6, (-0.3, F + 0.3, 0.16), rot=(0, 90, 0), n=8, paint=REDCLOTH if not argent else ARGBLACK); k.sack(1.35, F - 0.15, 0, 0.27)
    if argent: k.box((0.09, 0.09, 2.2), (-1.6, F - 0.1, 0), paint=LOGWOOD); argbanner(k, -1.6, F - 0.17, 0.75, 0.5, 1.3)
    if snow: k.ball(0.62, (0, y + 0.3, H - 0.2), scale=(0.6, 1.9, 0.28), paint=SNOWC, sub=2, jitter=0.04); k.drifts([(-1.6, y + 0.4, 0, 0.4, 0.35), (1.7, y + 0.9, 0, 0.4, 0.35)])
    return k
def argbanner(k, x, y, z, w=0.8, h=1.9):
    """The Argent Crusade's banner: a white field edged in black, the black cross-star and the golden sun at its heart."""
    out = [(-w / 2, h), (w / 2, h), (w / 2, h * 0.12), (0, 0), (-w / 2, h * 0.12)]; k.prism([(x + a * 1.14, z + b * 1.03 - h * 0.025) for a, b in out], y - 0.03, y + 0.03, ARGBLACK); k.prism([(x + a * 0.94, z + b * 0.98 + h * 0.012) for a, b in out], y - 0.07, y, ARGCLOTH); c = z + h * 0.6; r = w * 0.5
    k.prism([(x, c + r * 0.98), (x + r * 0.14, c + r * 0.16), (x + r * 0.84, c), (x + r * 0.14, c - r * 0.16), (x, c - r * 1.9), (x - r * 0.14, c - r * 0.16), (x - r * 0.84, c), (x - r * 0.14, c + r * 0.16)], y - 0.1, y, ARGBLACK); k.cyl(r * 0.42, r * 0.42, 0.13, (x, y, c), rot=(90, 0, 0), n=16, paint=ARGSUN); k.cyl(0.05, 0.05, w * 1.35, (x - w * 0.675, y, z + h + 0.02), rot=(0, 90, 0), n=6, paint=NTIMB)
def argflag(name, seed, snow=True):
    k = NTown(name, seed, snow); k.box((0.7, 0.7, 0.3), (0, 0, 0), paint=ARGST.trim, taper=0.88); k.cyl(0.09, 0.07, 3.7, (0, 0, 0.25), n=8, paint=NTIMB); argbanner(k, 0, -0.12, 1.55, 0.95, 2.1); k.cyl(0.24, 0.24, 0.1, (0, 0.05, 4.1), rot=(90, 0, 0), n=14, paint=GOLD); k.cyl(0.13, 0.13, 0.14, (0, 0.07, 4.1), rot=(90, 0, 0), n=12, paint=ARGSUN); [k.tube([(cos(a) * 0.22, 0, 4.1 + sin(a) * 0.22), (cos(a) * 0.38, 0, 4.1 + sin(a) * 0.38)], [0.05, 0.01], GOLD, n=4) for a in (tau * i / 8 for i in range(8))]; k.drifts([(0.3, 0.3, 0, 0.35, 0.3)]); return k

# ---- walls and gates ----
def railtower(k, x, y, w, h):
    """The northern wall's square tower: pale stone between corner posts, a braced panel of plaster at its head and an open rail above."""
    q = k.mark(); k.box((w * 1.34, w * 1.34, 0.45), (0, 0, 0), paint=CREAMST.foot, taper=0.93, bevel=0.07); k.box((w * 1.2, w * 1.2, 0.35), (0, 0, 0.42), paint=CREAMST.trim, taper=0.93, bevel=0.05); k.house(w * 0.96, w * 0.96, 0.7, h * 0.72, max(2, round(h * 0.6 / 0.6)), at=(0, 0), nw=2, nd=2, corners=False); k.box((w * 0.96, w * 0.96, h * 0.2), (0, 0, h * 0.7), paint=NPLASTER)
    for a in range(4): m = k.mark(); k.tube([(-w / 2, -w / 2, 0.6), (-w / 2, -w / 2, h * 0.7), (-w * 0.56, -w * 0.56, h * 0.88), (-w * 0.56, -w * 0.56, h + 0.55)], 0.12, NTIMB, n=4); [k.box((w * 1.12, 0.16, 0.16), (0, -w / 2 - 0.03, z), paint=NTIMB) for z in (h * 0.68, h * 0.88)]; [k.box((0.11, 0.13, h * 0.2), (s * w * 0.22, -w / 2 - 0.02, h * 0.7), rot=(0, s * 34, 0), paint=NTIMB) for s in (-1, 1)]; k.box((w * 1.25, 0.12, 0.13), (0, -w * 0.56, h + 0.35), paint=NTIMB); k.group(m, rot=(0, 0, 90 * a))
    k.box((w * 1.16, w * 1.16, 0.12), (0, 0, h * 0.92), paint=NPLANK); (k.ball(w * 0.45, (0, 0, h * 0.95), scale=(1, 1, 0.25), paint=SNOWC, sub=2) if k.white else None); k.group(q, loc=(x, y, 0))
def nwall(name, seed, snow=False, tower=True, low=False):
    """The northern curtain wall: boulders at its foot in two steps, pale blocks, a braced timber rail along it, teeth above."""
    k = NTown(name, seed, snow); h = 1.75 if not low else 1.35; [k.box((0.98, 1.15, 0.42), (-1.5 + i, 0, 0), rot=(0, 0, k.r.uniform(-2, 2)), paint=CREAMST.tones[i % 3], bevel=0.09) for i in range(4)]; [k.box((1.3, 0.95, 0.3), (-1.33 + i * 1.33, 0, 0.38), paint=CREAMST.trim, bevel=0.06) for i in range(3)]; k.wall((-1.99, 0), (1.99, 0), 0.62, h, 2, 5, thick=0.62)
    for s in (-1, 1): k.box((3.98, 0.15, 0.17), (0, s * 0.38, h - 0.1), paint=NTIMB); [(k.box((0.17, 0.17, h - 0.65), (x, s * 0.38, 0.62), paint=NTIMB), [k.box((0.11, 0.12, 0.6), (x + q * 0.24, s * 0.38, h - 0.62), rot=(0, q * 45, 0), paint=NTIMB) for q in (-1, 1)]) for x in (-1.2, 0.35)]
    k.box((3.98, 0.8, 0.12), (0, 0, h), paint=CREAMST.trim); merlon_row(k, -2, 2 if not tower else 1.3, 0, h + 0.1, 5, 0.42, 0.55)
    if tower: railtower(k, 1.95, 0, 0.98, 2.9 if not low else 2.3)
    if snow: [k.ball(0.42, (x, 0, h + 0.1), scale=(1.5, 0.75, 0.32), paint=SNOWC, sub=2, jitter=0.03) for x in (-1.6, -0.5, 0.55)]; [k.ball(0.4, (x, s * 0.6, 0), scale=(1.7, 0.7, 0.5), paint=SNOWC, sub=2, jitter=0.04) for x, s in ((-1.3, -1), (0.6, -1), (-0.4, 1), (1.4, 1))]
    return k
def ngate(name, seed, snow=False, argent=False):
    """The northern gate: two square timber-bound towers and a planked bridge between them, iron teeth of the portcullis hanging under it."""
    k = NTown(name, seed, snow); [railtower(k, s * 3.25, 0, 1.35, 4.6) for s in (-1, 1)]
    if not argent: k.box((5.3, 1.0, 0.9), (0, 0, 3.35), paint=NPLANK); [k.box((5.3, 0.14, 0.16), (0, s * 0.52, z), paint=NTIMB) for s in (-1, 1) for z in (3.35, 4.1)]; [k.box((0.14, 0.14, 0.8), (x, s * 0.52, 3.4), paint=NTIMB) for s in (-1, 1) for x in (-1.8, -0.9, 0, 0.9, 1.8)]; merlon_row(k, -2.4, 2.4, 0, 4.25, 6, 0.42, 0.7); [k.cyl(0.11, 0.0, 0.42, (x, 0, 3.36), rot=(180, 0, 0), n=4, paint=IRONB) for x in (-2.0, -1.33, -0.67, 0, 0.67, 1.33, 2.0)]; k.box((4.6, 0.12, 0.12), (0, 0, 3.3), paint=IRONB); [k.box((0.2, 0.3, 0.95), (s * 2.35, 0, 2.55), rot=(0, s * 42, 0), paint=NTIMB) for s in (-1, 1)]; [k.banner(s * 3.25, -0.86, 1.2, 0.85, 1.75) for s in (-1, 1)]
    else: [(k.house(0.75, 0.75, 0, 2.5, 3, at=(s * 2.3 + s * 0.22, -0.55), nw=1, nd=1, corners=False), k.box((0.95, 0.95, 0.22), (s * 2.52, -0.55, 2.45), paint=CREAMST.trim, bevel=0.04), argbanner(k, s * 2.52, -1.02, 0.45, 0.62, 1.75)) for s in (-1, 1)]
    if snow: [k.ball(0.45, (x, s * 0.5 - 0.1, 0), scale=(1.4, 0.8, 0.5), paint=SNOWC, sub=2, jitter=0.04) for x, s in ((-4.1, -1), (4.0, -1), (-3.2, 1), (3.3, 1))]; k.ball(0.8, (0, 0, 4.3), scale=(2.4, 0.5, 0.2), paint=SNOWC, sub=2) if not argent else None
    return k
def guardtower(name, seed, snow=True):
    """The Vanguard's watch: four tall raking legs braced across, a boarded box at their head under a square slate cap."""
    k = NTown(name, seed, snow); H = 4.6
    for sx in (-1, 1):
        for sy in (-1, 1): k.tube([(sx * 1.35, sy * 1.35, 0), (sx * 0.85, sy * 0.85, H), (sx * 0.85, sy * 0.85, H + 1.35)], [0.17, 0.13, 0.11], NTIMB, n=5); k.rock(0.27, (sx * 1.37, sy * 1.37, 0), paint=CREAMST.trim)
    g = lambda z: 1.35 - 0.5 * z / H
    for a in range(4): m = k.mark(); [k.box((2 * g(z) + 0.1, 0.13, 0.14), (0, -g(z), z), paint=NTIMB) for z in (1.3, 2.9)]; k.tube([(-g(0.2), -g(0.2), 0.2), (g(1.3), -g(1.3), 1.3)], 0.065, NTIMB, n=4); k.tube([(g(1.4), -g(1.4), 1.4), (-g(2.9), -g(2.9), 2.9)], 0.065, NTIMB, n=4); k.tube([(-g(3.0), -g(3.0), 3.0), (g(H), -g(H), H)], 0.065, NTIMB, n=4); [k.box((0.36, 0.09, 0.72), (-0.76 + i * 0.38, -0.95, H + 0.05), paint=NPLANK) for i in range(5)]; k.box((2.1, 0.17, 0.13), (0, -0.97, H + 0.76), paint=NTIMB); k.group(m, rot=(0, 0, 90 * a))
    k.box((2.1, 2.1, 0.14), (0, 0, H - 0.05), paint=NTIMB); k.box((2.05, 2.05, 0.12), (0, 0, H + 1.3), paint=NTIMB); k.hip(2.0, 2.0, H + 1.4, 1.25, NBLUE, rows=4, over=0.3, curve=0.1); [k.box((0.36, 0.05, 0.05), (1.45 - 0.0, 0, 0.35 + i * 0.45), paint=PLANK) for i in range(0)]; [k.tube([(s * 0.2, -1.55, 0), (s * 0.2, -1.02, H)], 0.045, PLANK, n=4) for s in (-1, 1)]; [k.box((0.42, 0.06, 0.05), (0, -1.55 + 0.53 * i / 12, H * i / 12), paint=PLANK) for i in range(1, 12)]; k.ball(0.2, (0, 0, H + 0.6), paint=GLASSN, sub=1)
    if snow: k.drifts([(1.4, -1.2, 0, 0.45, 0.35), (-1.3, 1.3, 0, 0.5, 0.35)])
    return k

# ---- what stands about ----
def nlamp(name, seed, snow=False):
    """The northern lamp: a stout squared post, a carved bracket and a hooded lantern swinging under it."""
    k = NTown(name, seed, snow); k.box((0.34, 0.34, 2.6), (0, 0, 0), paint=NTIMB, taper=0.7, bevel=0.03); k.box((0.3, 0.3, 0.3), (0, 0, 2.52), rot=(0, 0, 0), paint=NPLANK, taper=0.4); [k.rock(0.2, (cos(a) * 0.25, sin(a) * 0.25, 0), paint=CREAMST.tones[i % 3]) for i, a in enumerate((0.4, 1.9, 3.3, 4.8))]; k.prism([(0.1, 2.35), (0.95, 2.5), (1.0, 2.35), (0.55, 2.15), (0.12, 1.75)], -0.08, 0.08, NTIMB); k.tube([(0.82, 0, 2.38), (0.82, 0, 2.1)], 0.022, IRON, n=4); k.lantern(0.82, 0, 1.68, 1.35, GLASSN); k.ring(0.2, 1.1, 0.08, n=6, paint=IRONB); (k.ball(0.2, (0.45, 0, 2.52), scale=(2.4, 0.8, 0.35), paint=SNOWC, sub=1) if snow else None); k.drifts([(0.1, 0.25, 0, 0.35, 0.35)]); return k
def nfence(name, seed, snow=False):
    """The northern fence: leaning squared posts with pointed heads, two adzed rails lashed across."""
    k = NTown(name, seed, snow)
    for x, t in ((-1.35, 5), (0.05, -4), (1.35, 3)): k.box((0.26, 0.24, 1.05), (x, 0, 0), rot=(0, t, 0), paint=NTIMB, taper=0.85); k.cyl(0.17, 0.0, 0.2, (x + 0.09 * t / 5, 0, 1.03), n=4, rot=(0, t, 45), paint=NPLANK); k.ring(0.19, 0.68, 0.09, (x + 0.05 * t / 5, 0), n=6, paint=STITCHROPE)
    [k.tube([(-1.6, -0.13, z + 0.04), (-0.1, -0.15, z - 0.05), (1.6, -0.13, z + 0.05)], [0.09, 0.1, 0.08], NTIMB, n=5) for z in (0.4, 0.78)]; k.rock(0.22, (0.7, 0.15, 0), paint=CREAMST.tones[0]); k.drifts([(-0.7, 0.1, 0, 0.4, 0.4), (0.9, -0.1, 0, 0.35, 0.3)]); return k
def barrier(name, seed, snow=False):
    """The northern barricade: logs stacked between squared stakes, a row of sharpened trunks thrust out through them."""
    k = NTown(name, seed, snow)
    for z, r in ((0.2, 0.2), (0.62, 0.19), (0.99, 0.17)): k.cyl(r, r * 0.92, 3.1, (-1.55, 0.05, z), rot=(0, 90, 0), n=8, paint=LOGWOOD); [k.cyl(r * 0.8, r * 0.8, 0.02, (x, 0.05, z), rot=(0, 90, 0), n=8, paint=LOGCUT) for x in (-1.57, 1.55)]
    for x in (-0.95, 0.95): [k.box((0.24, 0.2, 1.3), (x, 0.05 + s * 0.28, 0), paint=NTIMB) for s in (-1, 1)]; k.cyl(0.19, 0.0, 0.24, (x, -0.23, 1.28), n=4, rot=(0, 0, 45), paint=NTIMB); k.cyl(0.19, 0.0, 0.24, (x, 0.33, 1.28), n=4, rot=(0, 0, 45), paint=NTIMB); k.tube([(x - 0.16, -0.36, 0.95), (x + 0.16, -0.36, 0.95)], 0.05, STITCHROPE, n=5)
    for x in (-1.35, -0.45, 0.45, 1.35): m = k.mark(); k.cyl(0.15, 0.14, 1.0, (0, 0.55, 0.42), rot=(80, 0, 0), n=7, paint=LOGWOOD); k.cyl(0.15, 0.0, 0.45, (0, 0.55 - 0.985, 0.42 + 0.174), rot=(80, 0, 0), n=7, paint=LOGCUT); k.group(m, loc=(x, 0, 0))
    if snow: k.ball(0.45, (0, 0.05, 1.14), scale=(3.0, 0.45, 0.25), paint=SNOWC, sub=2, jitter=0.03)
    k.drifts([(-1.3, 0.4, 0, 0.45, 0.35), (1.2, 0.45, 0, 0.4, 0.3)]); return k
def crane(name, seed, snow=False):
    """The dock crane: a mast on a capstan with its bars, a long braced jib, a net of crates swung from its hook."""
    k = NTown(name, seed, snow); k.box((1.1, 1.1, 0.3), (-0.6, 0.2, 0), paint=NTIMB, bevel=0.04); k.cyl(0.42, 0.34, 0.75, (-0.6, 0.2, 0.28), n=9, paint=NPLANK); [k.ring(0.42, z, 0.07, (-0.6, 0.2), n=9, paint=IRONB) for z in (0.35, 0.92)]; [k.tube([(-0.6 + cos(a) * 0.3, 0.2 + sin(a) * 0.3, 0.72), (-0.6 + cos(a) * 0.95, 0.2 + sin(a) * 0.95, 0.76)], 0.05, PLANK, n=5) for a in (0.3, 1.35, 2.4, 3.45, 4.5, 5.5)]; k.box((0.3, 0.3, 3.3), (-0.6, 0.2, 0.9), paint=NTIMB, taper=0.75); k.tube([(-1.55, 0.35, 3.85), (-0.6, 0.2, 4.05), (1.6, -0.3, 4.45)], [0.16, 0.15, 0.1], NTIMB, n=5); k.tube([(-0.6, 0.2, 2.7), (0.45, -0.03, 4.2)], 0.075, NTIMB, n=5); k.box((0.5, 0.45, 0.5), (-1.45, 0.33, 3.35), paint=CREAMST.foot)
    k.tube([(1.5, -0.28, 4.4), (1.5, -0.28, 1.75)], 0.03, STITCHROPE, n=4); k.tube([(-0.6, 0.0, 1.0), (-0.6, 0.0, 3.9), (1.4, -0.28, 4.5)], 0.025, STITCHROPE, n=4); [k.tube([(1.5, -0.28, 1.8), (1.5 + a * 0.32, -0.28 + b * 0.32, 1.35)], 0.022, STITCHROPE, n=4) for a in (-1, 1) for b in (-1, 1)]; k.cratex(1.5, -0.28, 0.68, 12, 0.66); k.cratex(0.7, 0.85, 0.6, -10); k.drifts([(-1.2, 0.6, 0, 0.4, 0.3)]); return k
def tarpbox(name, seed, snow=False):
    """Stores under a roped tarpaulin, a chest of arms open beside them, a keg."""
    k = NTown(name, seed, snow); k.box((1.6, 1.05, 0.8), (-0.35, 0.15, 0), paint=CANVASN, taper=0.84, bevel=0.12, jitter=0.05); k.box((0.85, 0.75, 0.45), (-0.55, 0.15, 0.72), paint=CANVASN, taper=0.8, bevel=0.1, jitter=0.04); [k.tube([(-0.35 + x, -0.42, 0.02), (-0.35 + x * 0.9, -0.36, 0.78), (-0.35 + x * 0.9, 0.66, 0.78), (-0.35 + x, 0.72, 0.02)], 0.03, STITCHROPE, n=4) for x in (-0.5, 0.5)]
    m = k.mark(); k.box((0.95, 0.5, 0.36), (0, 0, 0), paint=PLANK); [k.box((0.08, 0.53, 0.4), (s * 0.44, 0, 0), paint=NTIMB) for s in (-1, 1)]; k.box((0.8, 0.36, 0.03), (0, 0, 0.35), paint=HAYGOLD); [k.box((0.75, 0.05, 0.05), (0, -0.1 + i * 0.1, 0.38), rot=(0, 0, 5 * i - 5), paint=STUD_M) for i in range(3)]; k.box((0.95, 0.08, 0.5), (0, 0.32, 0.25), rot=(-22, 0, 0), paint=PLANK); k.group(m, rot=(0, 0, -14)); k.group(m, loc=(0.95, -0.55, 0)); k.barrel(1.0, 0.45, 0.28); k.drifts([(-1.2, 0.5, 0, 0.4, 0.4)]); return k
def coffins(name, seed, snow=False):
    """The war's dead: plank coffins laid ready, one with its lid off, and rough wooden crosses over new mounds."""
    k = NTown(name, seed, snow); O = [(-0.24, -0.95), (0.24, -0.95), (0.4, 0.45), (0.22, 0.95), (-0.22, 0.95), (-0.4, 0.45)]
    def box_(x, y, z, t, open_=False):
        m = k.mark(); n = 6; k.mesh([(a, b, 0) for a, b in O] + [(a, b, 0.4) for a, b in O], [list(range(6)), list(range(6, 12))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)], NPLANK)
        if open_: k.mesh([(a * 0.8, b * 0.9, 0.41) for a, b in O], [list(range(6))], SOOT)
        else: k.mesh([(a * 1.08, b * 1.04, 0.4) for a, b in O] + [(a * 1.0, b * 0.98, 0.5) for a, b in O], [list(range(6)), list(range(6, 12))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)], NTIMB); k.box((0.08, 0.9, 0.05), (0, 0.05, 0.5), paint=IRONB); k.box((0.4, 0.08, 0.05), (0, 0.4, 0.5), paint=IRONB)
        k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, z))
    box_(-1.0, 0.05, 0, 8); box_(-0.95, 0.05, 0.52, -6); box_(0.05, -0.1, 0, -10, True)
    for x, y in ((0.95, 0.5), (1.55, 0.1)): k.ball(0.42, (x, y - 0.6, 0), scale=(0.75, 1.3, 0.4), paint=EARTH if not snow else SNOWC, sub=2, jitter=0.04); k.box((0.13, 0.11, 1.15), (x, y, 0), rot=(3, 4, 0), paint=PLANK); k.box((0.62, 0.11, 0.12), (x + 0.05, y, 0.75), rot=(0, 5, 0), paint=PLANK); k.tube([(x - 0.06, y - 0.08, 0.72), (x + 0.16, y - 0.08, 0.9)], 0.03, STITCHROPE, n=4)
    k.drifts([(-1.6, 0.6, 0, 0.4, 0.35)]); return k
def firebowl(name, seed, snow=True):
    """The northern torch: three squared stakes lashed to hold an iron basket of fire."""
    k = NTown(name, seed, snow); [k.tube([(cos(a) * 0.42, sin(a) * 0.42, 0), (cos(a) * 0.12, sin(a) * 0.12, 1.25), (cos(a) * 0.22, sin(a) * 0.22, 1.7)], [0.08, 0.065, 0.05], NTIMB, n=5) for a in (0.5, 2.6, 4.7)]; k.ring(0.17, 1.1, 0.13, n=7, paint=STITCHROPE); k.lathe([(0.12, 1.4), (0.27, 1.58), (0.3, 1.72)], (0, 0, 0), 9, IRONB); k.ball(0.22, (0, 0, 1.88), scale=(1, 1, 1.6), paint=EMBER_G, sub=1); k.drifts([(0.2, 0.2, 0, 0.3, 0.3)]); return k
def trophies(name, seed):
    """Hemet Nesingwary's camp: great horned skulls and a rack of tusks set out on hides, a hunter's rifle on its rest."""
    k = NTown(name, seed); k.lathe([(1.35, 0.02), (1.3, 0.06)], (0, 0, 0), 11, HIDEB, wob=lambda i, a, z: (a * (0.8 + 0.25 * ((i * 0.618) % 1)), z))
    def skull(x, y, s, t): m = k.mark(); k.ball(0.34, (0, 0, 0.32), scale=(0.9, 1.2, 0.85), paint=BONEW_, sub=2); k.box((0.36, 0.6, 0.28), (0, -0.5, 0.1), paint=BONEW_, taper=0.75, bevel=0.05); [k.ball(0.09, (q * 0.19, -0.28, 0.4), paint=SOOT, sub=1) for q in (-1, 1)]; [k.ball(0.05, (q * 0.07, -0.8, 0.28), paint=SOOT, sub=1) for q in (-1, 1)]; [k.tube([(q * 0.24, 0.05, 0.45), (q * 0.65, 0.1, 0.5), (q * 0.9, -0.15, 0.75), (q * 0.92, -0.4, 1.05)], [0.13, 0.11, 0.07, 0.015], HORNB, n=6) for q in (-1, 1)]; k.group(m, scale=s, rot=(0, 0, t)); k.group(m, loc=(x, y, 0.02))
    skull(-0.45, -0.3, 1.0, 14); skull(0.65, 0.35, 0.75, -20); k.tube([(-1.1, 0.75, 0), (-0.95, 0.6, 1.4)], 0.05, TIMBER, n=5); k.tube([(-0.2, 0.75, 0), (-0.35, 0.6, 1.4)], 0.05, TIMBER, n=5); k.box((1.1, 0.08, 0.08), (-0.65, 0.62, 1.25), paint=TIMBER); [k.tube([(-1.0 + i * 0.24, 0.5, 1.2), (-0.98 + i * 0.24, 0.35, 0.75), (-0.92 + i * 0.24, 0.42, 0.35)], [0.07, 0.055, 0.01], IVORYSTONE, n=5) for i in range(4)]
    k.tube([(0.2, 0.95, 0.05), (0.75, 0.75, 1.15)], 0.045, IRONB, n=6); k.box((0.12, 0.09, 0.5), (0.22, 0.95, 0.0), rot=(0, 25, 0), paint=TIMBER); k.sack(1.15, -0.55, 0, 0.27); return k
HIDEB = P('#7a5638', '#8e6644', 0.72, 0.3, var='#684830'); HORNB = P('#5c4c3a', '#80705a', 0.7, 0.2)
def wreck(name, seed):
    """The ship's bow flung up in Sholazar's jungle, in whose lee Nesingwary camps: the split planking, ribs bare, a stump of bowsprit, vines."""
    k = NTown(name, seed); y0 = 1.9; N = 9; M = 6; V = []; HULLW = NPLANK; tilt = 14
    m = k.mark()
    def s_(i, j): u = i / N; t = j / M; w = 1.75 * (u ** 0.6) * (0.35 + 0.65 * sin(t * pi / 2) ** 0.8); return (w, -3.0 + 4.6 * u - 0.55 * t * (1 - u), 0.1 + 2.9 * t + 0.85 * (1 - u) ** 2 * t)
    for s in (-1, 1):
        for j in range(M):
            e = N - (j * 5 + (2 if s > 0 else 0)) % 4
            pts = [s_(i, j + 0.04) for i in range(e + 1)]; pt2 = [s_(i, j + 0.93) for i in range(e + 1)]; q = [(s * (a + 0.05 * (j % 2)), b, c) for a, b, c in pts] + [(s * (a + 0.05 * (j % 2)), b, c) for a, b, c in pt2] + [(s * (a - 0.12), b, c) for a, b, c in pts] + [(s * (a - 0.12), b, c) for a, b, c in pt2]; n = e + 1
            if (s > 0 and j == 3): continue
            k.mesh(q, [[i, i + 1, n + i + 1, n + i] for i in range(e)] + [[2 * n + i, 3 * n + i, 3 * n + i + 1, 2 * n + i + 1] for i in range(e)] + [[n + i, n + i + 1, 3 * n + i + 1, 3 * n + i] for i in range(e)], NTIMB if j in (2, 5) else HULLW)
        for i in (3, 5, 7, 9): k.tube([(s * max(0.02, s_(i, j)[0] - 0.16), s_(i, j)[1], s_(i, j)[2]) for j in range(M + 1)] + [(s * (s_(i, M)[0] - 0.1), s_(i, M)[1], s_(i, M)[2] + 0.4)], 0.1, NTIMB, n=5)
    k.tube([(0, 1.4, 0.05), (0, -2.6, 0.1), (0, -3.3, 1.5), (0, -3.75, 3.95)], [0.2, 0.2, 0.18, 0.15], NTIMB, n=6); k.tube([(0, -2.9, 3.5), (0, -4.6, 4.5)], [0.17, 0.1], NTIMB, n=6); [k.box((2 * s_(i, 5)[0] - 0.2, 0.4, 0.09), (0, s_(i, 5)[1], s_(i, 5)[2] - 0.2), rot=(k.r.uniform(-5, 5), k.r.uniform(-6, 6), 0), paint=PLANK) for i in (3, 4, 5, 7)]
    k.tube([(0.1, 0.0, 2.2), (0.25, 0.3, 4.3), (0.55, 0.5, 5.6)], [0.17, 0.13, 0.08], NTIMB, n=6); k.tube([(-0.8, 0.3, 4.6), (1.4, 0.5, 4.95)], 0.07, NTIMB, n=5); k.mesh([(-0.7, 0.32, 4.6), (1.2, 0.5, 4.9), (1.0, 0.2, 3.7), (0.45, 0.3, 4.0), (0.1, 0.15, 3.3), (-0.4, 0.3, 3.9)], [[0, 1, 2, 3], [0, 3, 4, 5]], CANVASN)
    k.group(m, rot=(-tilt, 9, 22)); k.group(m, loc=(0.3, 1.0, 0.1)); [k.ball(r, (x, y, 0.1), scale=(1.2, 1, 0.7), paint=BUSH, sub=2, jitter=0.12) for x, y, r in ((-1.9, 0.2, 0.55), (2.1, 1.1, 0.6), (0.9, 2.4, 0.6))]; [k.rock(r, (x, y, 0), paint=ROCK) for x, y, r in ((-1.6, -1.1, 0.4), (1.6, -0.4, 0.45))]; k.cratex(-0.7, -2.4, 0.6, 20); k.barrel(0.2, -2.7, 0.3); return k

# ---- what was still short (Steve 2026-12-30: "Fix where short") ----
REDDECK = (P('#8c3e24', '#a4502e', 0.7, 0.24, var='#7a341e'), P('#6c3420', '#80422a', 0.7, 0.24, var='#5c2a1a'))
def nhall(name, seed, snow=False, deck=False):
    """The northern town hall: a long hall under one steep swayed roof, crossed beams through its ridge, a row of pointed dormers and great
    raking props down each side, a capped round bay at its back; at its head a square waisted tower, plaster between brown posts, its bell
    hung open under a spired cap, and a hooded porch over the stair at its foot. (`deck`: Amberpine's, side on, a red plank deck before it.)"""
    k = NTown(name, seed, snow); k0 = k.mark(); W, D, H, Z = 3.3, 4.4, 1.35, 0.42; y = 1.35; F = y - D / 2; top = Z + H; k.boulders(W + 0.25, D + 0.2, 0.46, 0, y); k.frame(W, D, H, 0, y, Z, n=4, nd=6)
    for s in (-1, 1): k.box((0.2, D + 0.3, 0.3), (s * (W / 2 + 0.05), y, top - 0.12), paint=NTIMB); k.box((0.14, D, 0.13), (s * (W / 2 + 0.05), y, Z + 0.62), paint=NTIMB)
    m = k.mark(); k.slate(W / 2, top + 0.18, 2.75, -0.35, D + 0.45, rows=9, sag=0.4, lift=0.35, ends=NPLASTER, over=0.55); k.at(m, 0, F)
    m = k.mark(); [k.box((0.15, 0.2, 2.5), (0, 0, -0.1), rot=(0, s * 24, 0), paint=NTIMB) for s in (-1, 1)]; k.box((1.9, 0.2, 0.18), (0, 0, 0.15), paint=NTIMB); k.gothwin(0, 0.02, 0.42, 0.55, 0.95); k.group(m, rot=(0, 0, 180)); k.group(m, loc=(0, y + D / 2 + 0.12, top + 0.2))
    for s in (-1, 1):
        for i in range(3): k.dormer(s * 1.42, y - 0.75 + i * 0.95, top + 0.3, 90 * s, 0.92)
        for q in (-1.05, 1.95): k.box((0.32, 0.36, 2.9), (s * 2.55, y + q, -0.05), rot=(0, -s * 30, 0), paint=NTIMB, bevel=0.04); k.rock(0.27, (s * 2.6, y + q, 0), paint=CREAMST.trim)
        k.tube([(-s * 0.35, y - 0.55, top + 2.3), (s * 0.42, y - 0.55, top + 3.75)], [0.17, 0.15], NTIMB, n=4)
    # (The round bay at its back.)
    X, Y = 1.35, y + D / 2 + 0.35; [k.tube([(X + cos(rad(t)) * 0.95, Y + sin(rad(t)) * 0.95, 0), (X + cos(rad(t)) * 0.78, Y + sin(rad(t)) * 0.78, 1.0)], 0.13, NTIMB, n=4) for t in (-20, 40, 100, 160)]; k.lathe([(0.8, 0.75), (0.86, 1.0), (0.8, 1.95)], (X, Y, 0), 8, NPLASTER); k.ring(0.9, 0.85, 0.16, (X, Y), n=8, paint=NTIMB); k.ring(0.88, 1.85, 0.15, (X, Y), n=8, paint=NTIMB); [k.box((0.34, 0.1, 0.6), (X - sin(rad(t)) * 0.76, Y + cos(rad(t)) * 0.76, 1.12), rot=(0, 0, t), paint=GLASSN) for t in (-67.5, -22.5, 22.5)]
    m = k.mark(); k.hip(1.75, 1.75, 1.95, 1.35, NBLUE, rows=4, n=8, over=0.28, curve=0.25); k.lathe([(0.07, 3.25), (0.13, 3.35), (0.02, 3.85)], (0, 0, 0), 6, CREAMST.trim); k.at(m, X, Y)
    # (The tower.)
    ty = F - 0.35; ws = ((0.3, 1.02), (1.9, 0.92), (3.6, 0.74), (4.9, 0.78)); k.boulders(2.25, 2.25, 0.5, 0, ty); k.mesh([(sx * w, ty + sy * w, z) for z, w in ws for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [[4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j] for i in range(3) for j in range(4)] + [[12, 13, 14, 15]], NPLASTER)
    for a in range(4):
        m = k.mark(); k.tube([(-1.08, -1.08, 0.2), (-0.97, -0.97, 1.9), (-0.78, -0.78, 3.6), (-0.82, -0.82, 4.9)], [0.21, 0.19, 0.17, 0.17], NTIMB, n=4)
        for z, w, h in ((1.8, 0.95, 0.2), (2.3, 0.89, 0.15), (4.75, 0.8, 0.2)): k.box((2 * w, 0.17, h), (0, -w, z), paint=NTIMB)
        [k.tube([(s * 0.12, -0.86, 2.45), (s * 0.62, -0.77, 3.75)], 0.085, NTIMB, n=4) for s in (-1, 1)]; [k.tube([(s * 0.72, -0.8, 4.05), (s * 0.3, -0.92, 4.75)], 0.08, NTIMB, n=4) for s in (-1, 1)]; [k.box((0.1, 0.12, 0.4), (x, -0.93, 1.95), paint=NTIMB) for x in (-0.5, -0.17, 0.17, 0.5)]
        k.box((2.55, 0.2, 0.2), (0.12, -0.98, 4.95), paint=NTIMB); k.box((2.3, 0.22, 0.24), (0, -1.05, 5.12), paint=NTIMB); k.tube([(-0.98, -0.98, 5.1), (-1.1, -1.1, 6.35)], 0.13, NTIMB, n=4); k.box((2.3, 0.16, 0.17), (0, -1.08, 6.22), paint=NTIMB); k.group(m, rot=(0, 0, 90 * a)); k.group(m, loc=(0, ty, 0))
    k.box((2.1, 2.1, 0.12), (0, ty, 5.12), paint=NPLANK); k.lathe([(0.46, 5.4), (0.42, 5.5), (0.3, 5.75), (0.26, 6.05), (0.1, 6.15)], (0, ty, 0), 10, IRONB); k.ring(0.48, 5.36, 0.09, (0, ty), n=10, paint=REDDECK[1]); k.box((2.1, 0.14, 0.14), (0, ty, 6.15), paint=NTIMB); m = k.mark(); k.hip(2.35, 2.35, 6.38, 1.6, NBLUE, rows=5, n=8, over=0.55, curve=0.3); k.lathe([(0.12, 7.85), (0.2, 8.0), (0.08, 8.2), (0.02, 8.75)], (0, 0, 0), 7, CREAMST.trim); k.at(m, 0, ty)
    # (The porch: a pointed timber hood on carved posts, slates on its back.)
    q = k.mark(); [k.tube([(s * 0.72, -1.05, 0.35), (s * 0.8, -1.05, 1.15), (0, -1.05, 2.25)], [0.15, 0.17, 0.13], NTIMB, n=5) for s in (-1, 1)]; k.pitched(0.78, 1.25, 1.1, -1.15, 0.0, NBLUE, rows=5, bow=0.16, over=0.3, sag=0.05, lift=0.15); [k.box((0.13, 1.0, 0.85), (s * 0.72, -0.5, 0.35), paint=NPLANK) for s in (-1, 1)]; [k.box((0.16, 1.1, 0.13), (s * 0.73, -0.52, 0.8), paint=NTIMB) for s in (-1, 1)]
    k.prism([(-0.5, 0.42), (0.5, 0.42), (0.5, 1.35), (0, 1.8), (-0.5, 1.35)], -0.14, 0.1, NTIMB); k.prism([(-0.38, 0.42), (0.38, 0.42), (0.38, 1.3), (0, 1.63), (-0.38, 1.3)], -0.2, 0.1, NPLANK); k.ball(0.05, (0.2, -0.23, 0.95), paint=GOLD, sub=1); [k.box((1.15, 0.3, 0.42 - 0.1 * i), (0, -1.0 - 0.27 * i, 0), paint=(OLDWOOD, NPLANK)[i % 2]) for i in range(4)]; k.lantern(0.95, -0.95, 1.2, 0.9)
    k.group(q, loc=(0, -1.0, 0)); k.group(q, rot=(0, 0, 90 if deck else 0)); k.group(q, loc=(0, ty, 0))
    if not deck: k.cratex(-1.75, F + 0.3, 0.5, 14); k.cask(2.0, F - 0.35, 0, 0.28, 0.6, tap=False); k.cask(1.5, F - 0.7, 0, 0.26, 0.55, tap=False); k.drifts([(-2.3, y + 1.0, 0, 0.6, 0.4), (2.4, y - 0.2, 0, 0.6, 0.4), (1.5, F - 1.3, 0, 0.45, 0.25), (-1.35, ty - 0.6, 0, 0.5, 0.35)]); return k
    k.group(k0, rot=(0, 0, -90)); k.group(k0, loc=(-0.5, 1.35, 0))
    for i in range(17): k.box((0.4, 1.75, 0.1), (-3.2 + i * 0.4, -2.75, 0.34), rot=(0, 0, k.r.uniform(-1, 1)), paint=REDDECK[i % 2])
    [k.box((0.16, 0.16, 0.95 if yy < -3 else 0.4), (x, yy, 0), paint=NTIMB) for x in (-3.2, -1.1, 1.1, 3.2) for yy in (-3.5, -2.0)]; [k.box((2.1, 0.06, 0.08), (x, -3.5, 0.75), rot=(0, 3 * (i - 1), 0), paint=NTIMB) for i, x in enumerate((-2.15, 0, 2.15))]; k.cask(2.6, -2.3, 0.44, 0.24, 0.5, tap=False); k.cratex(-2.7, -2.4, 0.45, 12, 0.44)
    return k

CRYPTST = Stone('#8c9296', '#7c8286', '#9aa0a2', '#a4aaac', '#6c7276', '#44484c'); CRYPTIN = P('#54585c', '#62686c', 0.7, 0.2); CARVED = P('#6a7074', '#7c8286', 0.7, 0.2); CSLATE = Roof('#46545c', '#38444c', '#8c9296')
def ncrypt(name, seed, snow=False):
    """Wintergarde's crypt: a small steep mausoleum of grey carved stone on a paved slab, heavy coped gables over banded piers, a tall
    four-sided spike at each corner, a pointed way down into the dark; one front corner has fallen, its beam ends snapped, its spike,
    coping and a carved bracket lying in the snow."""
    k = NTown(name, seed, snow); C = CRYPTST; k.st = C; y = 0.35; W, D = 1.62, 1.75; Z = 0.4
    k.box((4.5, 4.9, 0.3), (0, y - 0.1, 0), paint=C.foot, bevel=0.05); [k.box((0.62, 0.5, 0.42), (-1.98 + i * 0.66, y + s * 2.35 - 0.1, 0), rot=(0, 0, k.r.uniform(-2, 2)), paint=C.tones[i % 3], bevel=0.05) for s in (-1, 1) for i in range(7)]; [k.box((0.5, 0.62, 0.42), (s * 2.05, y - 1.95 + i * 0.64, 0), rot=(0, 0, k.r.uniform(-2, 2)), paint=C.tones[(i + 1) % 3], bevel=0.05) for s in (-1, 1) for i in range(7)]
    [k.box((0.7, 0.62, 0.1), (-1.4 + i * 0.7 + (j % 2) * 0.08, y - 1.8 + j * 0.62, 0.29), paint=(CRYPTIN, C.tones[1], CARVED)[(i * 2 + j) % 3], bevel=0.02) for i in range(5) for j in range(3)]
    # (The chamber, its pointed way in and pointed panels round it.)
    k.house(2.7, 2.3, Z - 0.1, 2.5, 4, at=(0, y + 0.75), nw=4, nd=4, corners=False); F = y - 0.4
    ar = lambda w, h, z=Z: [(-w, z), (w, z), (w, z + h * 0.5), (w * 0.62, z + h * 0.8), (0, z + h), (-w * 0.62, z + h * 0.8), (-w, z + h * 0.5)]
    k.prism(ar(0.95, 2.0), F - 0.2, F + 0.1, C.trim); k.prism(ar(0.78, 1.78), F - 0.26, F + 0.1, CARVED); k.prism(ar(0.6, 1.55), F - 0.31, F + 0.1, VOID); [k.box((1.1 - 0.05 * i, 0.12, 0.07), (0, F - 0.36, Z + 0.02 + 0.09 * i), paint=C.tones[i % 3]) for i in range(1)]
    for a in (-90, 90, 180):
        for o in ((-0.55, 0.55) if a != 180 else (-0.62, 0, 0.62)): m = k.mark(); k.prism([(x + o, z) for x, z in ar(0.33, 1.6, Z + 0.2)], -0.1, 0.06, C.trim); k.prism([(x + o, z) for x, z in ar(0.22, 1.35, Z + 0.3)], -0.14, 0.06, CRYPTIN); k.group(m, rot=(0, 0, a)); k.group(m, loc=(0 if a == 180 else (1.36 if a == 90 else -1.36), y + 0.75 + (1.16 if a == 180 else 0), 0))
    # (The piers.)
    def pier(x, yy, h, whole=True):
        q = k.mark(); k.box((0.86, 0.86, 0.22), (0, 0, 0), paint=C.trim, bevel=0.04); k.box((0.72, 0.72, 0.5), (0, 0, 0.2), paint=C.tones[1], taper=0.96, bevel=0.03); [k.box((0.8, 0.8, 0.12), (0, 0, z), paint=C.trim, bevel=0.03) for z in (0.68, 0.86)]
        for a in range(4): m = k.mark(); k.prism([(-0.2, 0.3), (0.2, 0.3), (0.2, 0.5), (0, 0.64), (-0.2, 0.5)], -0.39, -0.3, CARVED); [k.box((0.1, 0.08, 0.1), (o, -0.38, 0.79), paint=CARVED) for o in (-0.24, 0, 0.24)]; k.group(m, rot=(0, 0, 90 * a))
        k.box((0.56, 0.56, h - 0.9), (0, 0, 0.94), paint=C.tones[2], taper=0.9, bevel=0.05); [k.box((0.62, 0.62, 0.05), (0, 0, z), paint=C.joint) for z in (1.4,) if z < h]
        if whole: [k.box((0.62 + 0.16 * i, 0.62 + 0.16 * i, 0.15), (0, 0, h - 0.1 + 0.14 * i), paint=(C.trim, C.tones[0], C.trim)[i], bevel=0.03) for i in range(3)]
        else: k.rock(0.3, (0.04, 0.02, h - 0.12), paint=C.tones[0]); k.rock(0.18, (-0.18, 0.1, h), paint=C.trim)
        k.group(q, loc=(x, yy, Z - 0.02))
    def spike(x, yy, z, h=1.5, lie=None):
        q = k.mark(); k.box((0.62, 0.62, 0.16), (0, 0, 0), paint=C.trim, bevel=0.03); k.box((0.46, 0.46, h), (0, 0, 0.14), paint=C.tones[2], taper=0.03); 
        for a in range(4): m = k.mark(); k.prism([(-0.15, 0.1), (0.15, 0.1), (0.0, h * 0.72)], -0.05, 0.03, CARVED); k.group(m, rot=(-math.degrees(math.atan2(0.225, h)), 0, 0)); k.group(m, loc=(0, -0.225, 0.14)); k.group(m, rot=(0, 0, 90 * a))
        if lie: k.group(q, rot=lie)
        k.group(q, loc=(x, yy, z))
    B, T = y + D + 0.25, Z + 2.15
    for x, yy, ok in ((-W, y - D, 1), (W, y - D, 0), (-W, B, 1), (W, B, 1)): pier(x, yy, 1.95 if ok else 1.05, bool(ok))
    # (Beams along its sides and the coped gables; the front one snapped at the right.)
    for s in (-1, 1): L0 = y - D - 0.3 if s < 0 else y - 0.55; [k.box((w, B + 0.3 - L0, h), (s * (W + 0.02), (L0 + B + 0.3) / 2, z), paint=p, bevel=0.03) for w, h, z, p in ((0.55, 0.24, T, C.tones[0]), (0.75, 0.2, T + 0.22, C.trim))]
    k.box((2 * W + 0.4, 0.5, 0.42), (0, B, T), paint=C.tones[1], bevel=0.03); k.box((1.9, 0.5, 0.24), (-0.85, y - D, T), paint=C.tones[0], bevel=0.03); k.box((1.5, 0.62, 0.2), (-1.05, y - D, T + 0.22), paint=C.trim, bevel=0.03); k.rock(0.2, (0.12, y - D, T + 0.12), paint=C.tones[2])
    RZ = T + 0.35; R = 1.85; m = k.mark(); k.pitched(W + 0.1, RZ, R, y - D - 0.1, B + 0.1, CSLATE, rows=8, over=0.1, ends=None); k.prism([(-W, RZ), (W, RZ), (0, RZ + R)], B - 0.1, B + 0.14, C.tones[0]); k.prism([(-W, RZ), (0.45, RZ), (0.62, RZ + R * 0.55), (0, RZ + R)], y - D + 0.25, y - D + 0.45, CARVED)
    ang = math.degrees(math.atan2(R, W + 0.15)); LL = math.hypot(R, W + 0.15)
    for yy, full in ((y - D - 0.05, False), (B + 0.08, True)):
        for s in (-1, 1):
            L = LL + 0.35 if s < 0 or full else LL * 0.52
            for w, h, off, p in ((0.62, 0.26, 0.0, C.tones[2]), (0.8, 0.17, 0.24, C.trim)): m = k.mark(); k.box((L, w, h), (-s * L / 2, 0, off), paint=p, bevel=0.03); [k.box((0.03, w + 0.03, h + 0.02), (-s * L * t, 0, off - 0.01), paint=C.joint) for t in (0.33, 0.66)]; k.group(m, rot=(0, -s * ang, 0)); k.group(m, loc=(0, yy, RZ + R + 0.0))
    [k.box((0.5, 0.84, 0.42), (0, yy, RZ + R - 0.02), paint=C.trim, taper=0.7, bevel=0.05) for yy in (y - D - 0.05, B + 0.08)]
    spike(-W - 0.05, y - D, T + 0.42, 1.75); [spike(s * (W + 0.05), B, T + 0.42, 1.55) for s in (-1, 1)]
    k.box((0.2, 1.0, 0.24), (1.1, y - D + 0.6, T + 0.1), rot=(0, 24, 12), paint=C.tones[1], bevel=0.04); k.box((0.95, 0.3, 0.26), (1.2, y - D + 0.55, T - 0.35), rot=(0, 20, 14), paint=C.tones[0], bevel=0.04)
    m = k.mark(); k.slate(W - 0.05, RZ, R, 0.45, 2 * D, only=True, over=0.05, sag=0, lift=0, bow=0); k.at(m, 0, y - D)
    # (What fell.)
    spike(2.5, y - 1.95, 0.1, 1.55, lie=(24, 30, 20)); k.box((1.7, 0.5, 0.34), (2.75, y - 1.05, 0.02), rot=(6, -8, 24), paint=C.tones[2], bevel=0.04); k.box((1.5, 0.62, 0.14), (2.72, y - 1.05, 0.34), rot=(6, -8, 24), paint=C.trim, bevel=0.03); k.rock(0.3, (2.05, y - 2.75, 0), paint=C.tones[0]); k.rock(0.2, (2.9, y - 0.4, 0), paint=C.tones[1])
    m = k.mark(); n = 9; pts = [(math.cos(rad(t)) * 0.75, math.sin(rad(t)) * 0.75) for t in [180 - 90 * i / n for i in range(n + 1)]]; k.prism([(-1.0, 0.95), (-1.0, 0)] + [(x, z) for x, z in pts] + [(0, 0.95)], -0.14, 0.14, C.trim); k.group(m, rot=(-80, 0, 0)); k.group(m, rot=(0, 0, 40)); k.group(m, loc=(-0.75, y - 3.05, 0.12))
    k.drifts([(-2.5, y + 0.9, 0, 0.6, 0.4), (2.4, y + 1.6, 0, 0.6, 0.4), (-2.3, y - 1.9, 0, 0.4, 0.3)])
    if snow: [k.ball(0.32, (x, yy, z), scale=(1.5, 0.9, 0.3), paint=SNOWC, sub=2, jitter=0.03) for x, yy, z in ((-1.5, y - D + 0.9, T + 0.45), (-1.6, y + 0.6, T + 0.45), (1.6, y + 0.9, T + 0.45), (-0.4, y - 2.2, Z))]
    return k

def nbroken(name, seed, snow=False, end=False):
    """The northern wall where the Scourge broke it: the courses torn down in steps to a hollow, its rail snapped, the blocks lying at its
    foot. (`end`: the stump of a wall's square end, its panels stove in, one post left standing.)"""
    k = NTown(name, seed, snow); C = CREAMST
    if end:
        [k.box((1.0, 1.15, 0.42), (-0.78 + i, 0, 0), rot=(0, 0, k.r.uniform(-3, 3)), paint=C.tones[i % 3], bevel=0.09) for i in range(4)]; [k.box((1.3, 0.95, 0.3), (-0.61 + i * 1.33, 0, 0.38), paint=C.trim, bevel=0.06) for i in range(3)]
        for i, h in enumerate((2.5, 2.35, 1.95, 1.5, 1.05, 0.95, 0.95, 1.25)): n = round((h - 0.65) / 0.3); [k.box((0.47, 0.7, 0.29), (-1.0 + i * 0.47 + (j % 2) * 0.05, 0, 0.66 + j * 0.3), rot=(0, 0, k.r.uniform(-2, 2)), paint=C.tones[(i + j) % 3], bevel=0.035) for j in range(n)]
        for s in (-1, 1): k.box((0.17, 0.17, 2.75), (-1.24, s * 0.4, 0.55), paint=NTIMB); k.box((0.15, 0.15, 1.35), (0.35, s * 0.42, 0.6), rot=(0, 4, 0), paint=NTIMB); k.box((1.35, 0.13, 0.15), (-0.6, s * 0.42, 2.0), rot=(0, 5, 0), paint=NTIMB); k.box((0.12, 0.12, 1.1), (-0.65, s * 0.42, 0.85), rot=(0, 38, 0), paint=NTIMB); k.prism([(-0.55, 1.05), (-0.25, 1.05), (-0.25, 1.25), (0.05, 1.25), (0.05, 1.65), (-0.4, 1.65), (-0.4, 1.4), (-0.55, 1.4)], s * 0.36 - 0.03, s * 0.36 + 0.03, VOID)
        k.box((1.05, 0.13, 0.14), (-0.8, 0, 3.05), rot=(0, -8, 0), paint=NTIMB); k.box((0.13, 0.95, 0.14), (-1.24, 0, 3.1), paint=NTIMB); R = ((1.5, -0.95), (1.75, 0.95), (0.75, -0.95), (0.9, 0.95), (2.3, -0.85))
    else:
        [k.box((0.98, 1.15, 0.42), (-1.5 + i, 0, 0), rot=(0, 0, k.r.uniform(-3, 3)), paint=C.tones[i % 3], bevel=0.09) for i in range(4)]; [k.box((1.3, 0.95, 0.3), (-1.33 + i * 1.33, 0, 0.38), paint=C.trim, bevel=0.06) for i in range(3)]
        for i, h in enumerate((1.75, 1.75, 1.5, 1.05, 0.95, 1.2, 1.5, 1.75)): n = max(1, round((h - 0.62) / 0.28)); [k.box((0.49, 0.62, 0.275), (-1.74 + i * 0.497 + (j % 2) * 0.06 * (1 if 0 < i < 7 else 0), 0, 0.64 + j * 0.28), rot=(0, 0, k.r.uniform(-2, 2)), paint=C.tones[(i * 2 + j) % 3], bevel=0.035) for j in range(n)]
        k.box((0.95, 0.8, 0.12), (-1.5, 0, 1.75), paint=C.trim); [k.box((0.36, 0.55, 0.42), (x, 0, z), rot=(0, t, 0), paint=C.tones[1], bevel=0.04) for x, z, t in ((-1.75, 1.85, 0), (1.75, 1.75, 0), (-1.1, 1.84, 5))]
        for s in (-1, 1): k.box((1.1, 0.14, 0.16), (-1.45, s * 0.38, 1.6), paint=NTIMB); k.box((0.6, 0.14, 0.16), (1.68, s * 0.38, 1.6), paint=NTIMB); [k.box((0.16, 0.16, h), (x, s * 0.38, 0.6), rot=(0, t, 0), paint=NTIMB) for x, h, t in ((-1.2, 1.1, 0), (1.45, 1.1, 0), (0.3, 0.55, 12))]; k.box((0.11, 0.12, 0.6), (-1.42, s * 0.38, 1.1), rot=(0, -45, 0), paint=NTIMB)
        k.box((1.3, 0.14, 0.15), (0.15, -0.85, 0.12), rot=(0, 10, 18), paint=NTIMB); R = ((-0.4, -0.95), (0.5, 0.9), (1.0, -0.8), (-0.15, 0.95), (-0.95, 0.85), (0.15, -1.2))
    if end: k.group(0, loc=(-0.72, 0, 0)); R = tuple((x - 0.72, yy) for x, yy in R)
    for i, (x, yy) in enumerate(R): k.box((0.46, 0.4, 0.28), (x, yy, 0.02), rot=(k.r.uniform(-14, 14), k.r.uniform(-14, 14), k.r.uniform(0, 90)), paint=C.tones[i % 3], bevel=0.05); k.rock(0.13, (x + 0.3, yy + 0.18, 0), paint=C.trim)
    if snow: [k.ball(0.4, (x, yy, z), scale=(1.5, 0.7, q), paint=SNOWC, sub=2, jitter=0.04) for x, yy, z, q in (((-1.6, -0.6, 0, 0.5), (1.2, 0.6, 0, 0.5), (1.0, 0, 0.95, 0.3)) if end else ((-1.3, -0.65, 0, 0.5), (1.3, 0.65, 0, 0.5), (0.0, 0, 1.18, 0.32), (1.6, -0.6, 0, 0.4)))]
    return k


S_ = lambda f, n, i: {n: lambda: f(n, i), n + 's': lambda: f(n + 's', i, True)}
ALL = { 'nhalls': lambda: nhall('nhalls', 1061, True), 'amberpine': lambda: nhall('amberpine', 862, deck=True), 'nhcrypts': lambda: ncrypt('nhcrypts', 1062, True), 'nhwallds': lambda: nbroken('nhwallds', 1063, True), 'nhwalles': lambda: nbroken('nhwalles', 1064, True, end=True), **S_(ninn, 'nhinn', 1001), **S_(nhouse1, 'nhouse1', 1002), **S_(nhouse2, 'nhouse2', 1003), **S_(nhouse3, 'nhouse3', 1004), **S_(nkeep, 'nhkeep', 1005), **S_(ntower, 'nhtower', 1006), **S_(nstable, 'nhstable', 1007), 'nhframe': lambda: nframe('nhframe', 1008), 'nhruins': lambda: nframe('nhruins', 1009, True, True), 'nhruin': lambda: nframe('nhruin', 1009, False, True),
    **S_(logtent, 'nhtent', 1010), **S_(atent, 'nhatent', 1011), 'agtent': lambda: atent('agtent', 1012, False, ARGCANVAS, True), 'agtents': lambda: atent('agtents', 1012, True, ARGCANVAS, True), 'agflag': lambda: argflag('agflag', 1013, False), 'agflags': lambda: argflag('agflags', 1013), **S_(nwall, 'nhwall', 1014), 'nhwallb': lambda: nwall('nhwallb', 1030, False, False), 'nhwallbs': lambda: nwall('nhwallbs', 1030, True, False), 'agwallb': lambda: nwall('agwallb', 1031, True, False, True), 'agwall': lambda: nwall('agwall', 1015, True, True, True), **S_(ngate, 'nhgate', 1016), 'aggate': lambda: ngate('aggate', 1017, True, True), 'agwatch': lambda: guardtower('agwatch', 1018),
    **S_(nlamp, 'nhlamp', 1019), **S_(nfence, 'nhfence', 1020), **S_(barrier, 'nhbarrier', 1021), 'nhcrane': lambda: crane('nhcrane', 1022), **S_(tarpbox, 'nhtarp', 1023), **S_(coffins, 'nhcoffins', 1024), **S_(firebowl, 'nhfire', 1025), 'nhtrophies': lambda: trophies('nhtrophies', 1026), 'nhwreck': lambda: wreck('nhwreck', 1027),
    'nhpav': lambda: pavilion('nhpav', 1028, CANVASN), 'nhpavarm': lambda: pavilion('nhpavarm', 1029, CANVASN, 'arms') }
ARGCANVAS = P('#a8a496', '#c4c0b2', 0.68, 0.14, var='#989486')
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
