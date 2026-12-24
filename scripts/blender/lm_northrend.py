# Northrend's landmarks from WoW's own pictures (Steve 2026-12-24, batch 7; the kit is lm_draenor2.py's and all it stands on).
# Here: the peoples' places. The titans', dragons' and the Scourge's are in lm_northrend2.py.
#
#   python scripts/blender/lm_northrend.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_draenor
from lm_draenor2 import *

GREY_R = lm_draenor.lm_wild.lm_fallen.GREY_R; BARK = lm_draenor.lm_wild.lm_fallen.BARK

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
DRIFT = Paint('#b4c2d2', top='#d4deea', dark=0.8, blotch=0.12, smooth=True); NROCK = Paint('#4a4c58', top='#686c7a', dark=0.55, blotch=0.35, var='#3e404c'); FROSTY = Paint('#5cb4c8', top='#a4e0e8', dark=0.65, blotch=0.2, var='#78c8d8', glow=('#2c8098', 0.12)); WATER = Paint('#2e5a80', top='#3e7098', dark=1.0, blotch=0.15)
WARIRON = Stone('#34323a', '#2c2a32', '#3e3c46', '#4c4a56', '#24222a', '#18161c'); WARED = P('#7a1e14', '#9a3020', 0.7, 0.3, var='#641810'); EMBER = Paint('#ff7a20', dark=1.0, glow=('#f05a10', 0.32)); PIPEG = P('#b07c28', '#d0a044', 0.72, 0.25, var='#98681e'); PIPEW = P('#b8a888', '#d0c2a4', 0.75, 0.25); GNSTEEL = P('#4c5a60', '#6a7a80', 0.7, 0.25, var='#404c52'); TARMAC = Paint('#2c2c30', top='#3a3a3e', dark=0.85, blotch=0.3)
TOTEMW = P('#8a7250', '#a88e68', 0.72, 0.3, var='#786242'); TOTEMT = P('#2c7c78', '#409a92', 0.78, 0.2); TOTEMR = P('#8e3420', '#ac4a30', 0.78, 0.2); PELT = P('#4a3a2e', '#64503e', 0.65, 0.35, var='#3c2e24'); CREAMH = P('#a08c68', '#bca882', 0.78, 0.3, var='#8c7856')
TKHIDE = P('#9a5a2a', '#b87440', 0.72, 0.3, var='#864c22'); TKBLUE = P('#3c5a70', '#527488', 0.75, 0.25); WHALE = P('#a8906c', '#c4ac86', 0.65, 0.3, var='#947c5a'); DOCKW = P('#7e4a28', '#9c6238', 0.7, 0.3, var='#6c3e20')
VWOOD = P('#4c3626', '#664a34', 0.68, 0.35, var='#3e2c1e'); VDARK = P('#382820', '#4c382c', 0.68, 0.3); VRED = P('#7c2824', '#9a3a32', 0.72, 0.35, var='#68201e'); VTEAL = P('#2c4a58', '#40626e', 0.72, 0.35, var='#243e4a'); VSTONE = P('#5a4642', '#725a54', 0.7, 0.3); VGLOW = Paint('#ffc050', dark=1.0, glow=('#f09a28', 0.32)); VBLUE = Paint('#60c0f8', dark=1.0, glow=('#3890e8', 0.32))
UTG = Stone('#6a6660', '#5c5852', '#78746c', '#86827a', '#4a4640', '#2e2c28'); BONEG = P('#a09a88', '#bcb6a2', 0.62, 0.3)
LOGW = P('#7a5030', '#966842', 0.68, 0.35, var='#6a4428'); LOGEND = P('#b89060', '#d0ac7c', 0.78, 0.25); LOGD = P('#4a3020', '#62422e', 0.68, 0.3); MOSSF = P('#5c6030', '#787a42', 0.68, 0.4, var='#4a4c28'); GRIZR = Paint('#84694c', top='#a48a68', dark=0.5, blotch=0.4, var='#5c4230')
LEAFH = P('#4a7028', '#6a963a', 0.62, 0.4, var='#3c5c22'); GWOOD = P('#7a705c', '#968a74', 0.68, 0.3); AQUA = Paint('#4cc8d8', top='#a0f0f4', dark=0.7, blotch=0.12, glow=('#28a0b8', 0.26)); CLAYPOT = P('#a04c30', '#bc6444', 0.75, 0.25)
GOBG = P('#b8761c', '#d8962c', 0.75, 0.25, var='#a06414'); GOBS = P('#5a5e6c', '#787c8c', 0.65, 0.3, var='#4c505c'); PURPLEG = Paint('#8a40d8', top='#c890f8', dark=0.9, glow=('#7030c0', 0.3)); NIDA = Stone('#5e5058', '#52454c', '#6c5c64', '#8a5a48', '#443a40', '#2c262a')

class North(Legion):
    def snowcap(self, spots, k=0.34):
        """Drifts of snow lying on what's flat."""
        for x, y, z, r in spots: self.ball(r, (x, y, z), scale=(1.3, 1.1, k), paint=DRIFT, sub=2, jitter=r * 0.07)
    def floe(self, x, y, r, sides=6): self.lathe([(r, 0), (r * 0.94, 0.12)], (x, y, 0.06), sides, DRIFT, wob=lambda i, a, z: (a * (0.8 + 0.4 * ((i * 0.618) % 1)), z))
    def rib(self, pts, r=0.2, paint=WHALE, n=6): q = spline(pts, 3); N = len(q); self.tube(q, [max(0.015, r * (1 - (i / (N - 1)) ** 2.2)) for i in range(N)], paint, n=n)
    def bands(self, x, y, r, zs, paint=ROPE): [self.ring(r, z, 0.12, (x, y), n=10, paint=paint) for z in zs]
    # ---- the vrykul ----
    def prow(self, at, s=1.0, d=(0, -1), paint=VDARK):
        """A dragon's head on a long curved neck, carved from the ridge beam."""
        x, y, z = at; a = math.atan2(d[1], d[0]); c, q = math.cos(a), math.sin(a); L = lambda f, h, w=0: (x + (c * f - q * w) * s, y + (q * f + c * w) * s, z + h * s)
        self.fin([L(-0.6, -0.25), L(0.4, 0.05), L(1.1, 0.7), L(1.35, 1.3)], [0.34 * s, 0.34 * s, 0.3 * s, 0.28 * s], [0.4 * s, 0.38 * s, 0.34 * s, 0.3 * s], paint, side=(-q, c, 0))
        self.fin([L(1.2, 1.35), L(1.7, 1.5), L(2.2, 1.4), L(2.6, 1.62)], [0.36 * s, 0.32 * s, 0.24 * s, 0.05], [0.3 * s, 0.26 * s, 0.16 * s, 0.05], paint, side=(-q, c, 0)); self.fin([L(1.3, 1.2), L(1.75, 1.08), L(2.2, 1.0)], [0.28 * s, 0.22 * s, 0.05], [0.16 * s, 0.12 * s, 0.03], paint, side=(-q, c, 0))
        for w in (-1, 1): self.tube([L(1.3, 1.5, w * 0.12), L(1.0, 1.85, w * 0.22), L(0.75, 2.3, w * 0.2)], [0.1 * s, 0.08 * s, 0.01], paint, n=5)
        for f, h in ((0.55, 0.45), (0.95, 0.95)): self.tube([L(f, h - 0.1), L(f - 0.3, h + 0.35)], [0.12 * s, 0.01], paint, n=4)
    def vhall(self, x, y, w, d, h, turn=0, roof=VRED, glow=VGLOW, snow=False, prow=True, back=True):
        """A vrykul longhouse: splayed corner posts on stone feet, plank walls, a steep swaybacked roof under a great ragged hide, a dragon at its prow."""
        m = self.mark(); self.box((w * 0.86, d * 0.9, h), (0, 0, 0), paint=VWOOD, taper=1.06); [self.box((0.09, d * 0.91, h * 0.94), (-w * 0.43 + w * 0.86 * i / 7, 0, 0.03), paint=VDARK) for i in range(1, 7)]; self.box((w * 0.98, d * 0.98, 0.35), (0, 0, 0), paint=VSTONE)
        for a in (-1, 1):
            for b in (-1, 1): self.box((0.95, 0.95, 0.55), (a * w * 0.47, b * d * 0.47, 0), paint=VSTONE, taper=0.8); self.fin([(a * w * 0.48, b * d * 0.48, 0.3), (a * w * 0.42, b * d * 0.44, h * 0.6), (a * w * 0.5, b * d * 0.48, h + 0.15)], [0.6, 0.42, 0.6], [0.5, 0.4, 0.5], VDARK)
        R = w * 0.62; N = 7
        # (The roof: boards, sagging along the ridge and kicked up at its ends.)
        zr = lambda t: h + R * 1.1 + 0.5 * (2 * t - 1) ** 2 * 1.4; ze = lambda t: h - 0.1 + 0.25 * (2 * t - 1) ** 2
        for s in (-1, 1):
            for i in range(N): t0, t1 = i / N, (i + 0.94) / N; y0, y1 = -d * 0.62 + d * 1.24 * t0, -d * 0.62 + d * 1.24 * t1; q = 0.06 * (i % 2); v = [(s * R * (1 + q), y0, ze(t0) - q), (s * R * (1 + q), y1, ze(t1) - q), (0, y1, zr(t1)), (0, y0, zr(t0))]; self.mesh(v + [(a, b, c + 0.16) for a, b, c in v], [[0, 1, 2, 3], [7, 6, 5, 4]] + [[j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j] for j in range(4)], VWOOD if i % 2 else VDARK)
            # (The hide thrown over it, hem in tatters.)
            n = 8; g = [[(s * R * (0.02 + e * (0.82 + (0.16 if i % 2 and e == 1 else 0))), -d * 0.5 + d * i / n, zr(i / n) - (zr(i / n) - ze(i / n)) * e * (0.84 + (0.16 if i % 2 and e == 1 else 0)) + 0.26) for e in (0, 0.5, 1)] for i in range(n + 1)]; v = [p for r in g for p in r]; self.mesh(v + [(a, b, c - 0.09) for a, b, c in v], [[i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3] for i in range(n) for j in range(2)] + [[3 * (n + 1) + i * 3 + j + 3, 3 * (n + 1) + i * 3 + j + 4, 3 * (n + 1) + i * 3 + j + 1, 3 * (n + 1) + i * 3 + j] for i in range(n) for j in range(2)], roof)
        for e in (0, 1):
            if e and not back: continue
            Y = (-d * 0.5) if e == 0 else d * 0.5; self.prism([(-w * 0.44, h - 0.05), (w * 0.44, h - 0.05), (0, zr(0.5) - 0.35)], min(Y, Y + (0.2 if e == 0 else -0.2)), max(Y, Y + (0.2 if e == 0 else -0.2)), VWOOD); [self.fin([(s * R * 1.06, -d * 0.62 if e == 0 else d * 0.62, ze(0) - 0.1), (s * R * 0.4, -d * 0.63 if e == 0 else d * 0.63, zr(0) - R * 0.36), (-s * R * 0.16, -d * 0.63 if e == 0 else d * 0.63, zr(0) + 0.5)], [0.34, 0.3, 0.2], [0.2] * 3, VDARK) for s in (-1, 1)]
        F = -d * 0.45; self.prism([(-w * 0.17, 0.3), (w * 0.17, 0.3), (w * 0.2, h * 0.55), (0, h * 0.86), (-w * 0.2, h * 0.55)], F - 0.28, F + 0.1, VDARK); self.prism([(-w * 0.12, 0.3), (w * 0.12, 0.3), (w * 0.14, h * 0.52), (0, h * 0.74), (-w * 0.14, h * 0.52)], F - 0.34, F, glow); self.box((0.12, 0.1, h * 0.7), (0, F - 0.36, 0.3), paint=VDARK); self.box((w * 0.26, 0.1, 0.12), (0, F - 0.36, h * 0.42), paint=VDARK)
        self.ball(w * 0.075, (0, F - 0.12, h + R * 0.42), scale=(1, 0.4, 1.4), paint=glow, sub=1)
        if prow: self.prow((0, -d * 0.6, zr(0) + 0.05), max(0.75, w * 0.24))
        if snow: self.snowcap([(s * R * 0.42, yy, h + R * 0.72, w * 0.2) for s, yy in ((-1, -d * 0.22), (1, d * 0.12), (-1, d * 0.3))], 0.42)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def vtower(self, x, y, h, roof=VRED, glow=VGLOW, snow=False, turn=0):
        """Their watchtower: planks drawn in at the waist on stone feet, a wide platform, a hide-roofed loft with a dragon's head thrust out."""
        m = self.mark(); self.lathe([(1.5, 0), (1.35, 0.5)], (0, 0, 0), 4, VSTONE, turn=math.pi / 4); self.lathe([(1.35, 0.4), (1.02, h * 0.42), (1.05, h * 0.55), (1.3, h * 0.66)], (0, 0, 0), 4, VWOOD, turn=math.pi / 4)
        for a in range(4): t = math.pi / 4 + a * math.pi / 2; c, s = math.cos(t), math.sin(t); self.fin([(c * 1.5, s * 1.5, 0.3), (c * 1.12, s * 1.12, h * 0.44), (c * 1.42, s * 1.42, h * 0.68)], [0.4, 0.3, 0.4], [0.36, 0.3, 0.36], VDARK, side=(-s, c, 0))
        for z in (h * 0.24, h * 0.5): self.box((1.9, 1.9, 0.14), (0, 0, z), paint=VDARK)
        self.box((3.4, 3.0, 0.2), (0, 0, h * 0.66), paint=VWOOD); [self.box((0.14, 0.14, 0.55), (a * 1.55, b * 1.35, h * 0.66 + 0.2), paint=VDARK) for a in (-1, 0, 1) for b in (-1, 1)]; [self.box((3.3, 0.1, 0.1), (0, b * 1.35, h * 0.66 + 0.66), paint=VDARK) for b in (-1, 1)]; self.box((0.55, 0.12, 0.9), (0, -1.0, h * 0.2), paint=glow); self.box((0.1, 0.16, 0.9), (0, -1.02, h * 0.2), paint=VDARK)
        self.group(m, loc=(0, 0, 0)); j = self.mark(); self.vhall(0, 0, 2.0, 2.0, 0.9, 0, roof, glow, snow, True); self.group(j, loc=(0, 0, h * 0.68)); self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    # ---- the trappers, the taunka, the walrus-folk ----
    def logtower(self, x, y, h=5.2, w=1.5):
        """A trappers' tower: logs notched at the corners, an open loft on braces under a shingled roof."""
        n = round(h * 0.62 / 0.3); r = 0.17
        for i in range(n): z = r + i * 0.3; k = 1 - 0.1 * i / n; [(self.tube([(x - w * k - 0.3, y + s * w * k, z), (x + w * k + 0.3, y + s * w * k, z)], r, LOGW if i % 3 else LOGD, n=6) if i % 2 else self.tube([(x + s * w * k, y - w * k - 0.3, z), (x + s * w * k, y + w * k + 0.3, z)], r, LOGW, n=6)) for s in (-1, 1)]; [self.ball(r * 1.08, (x + s * w * k + (s * 0.3 if i % 2 else 0), y + b * w * k + (0 if i % 2 else b * 0.3), z), scale=(0.7, 0.7, 1), paint=LOGEND, sub=1) for s in (-1, 1) for b in (-1, 1)] if i % 2 == 0 else None
        self.box((w * 1.8, w * 1.8, h * 0.6), (x, y, 0), paint=LOGD); H = h * 0.62; self.box((w * 2.7, w * 2.7, 0.2), (x, y, H), paint=LOGW); self.prism([(x - 0.42, 0), (x + 0.42, 0), (x + 0.42, 1.2), (x, 1.5), (x - 0.42, 1.2)], y - w - 0.22, y - w * 0.7, VOID); self.box((0.6, 0.1, 0.6), (x, y - w * 0.98, H * 0.6), paint=VGLOW)
        for a in (-1, 1):
            for b in (-1, 1): self.tube([(x + a * w * 1.2, y + b * w * 1.2, H), (x + a * w * 1.1, y + b * w * 1.1, h)], 0.14, LOGW, n=6); self.tube([(x + a * w * 0.7, y + b * w * 1.15, H - 0.9), (x + a * w * 1.3, y + b * w * 1.15, H)], 0.1, LOGD, n=5)
        for b in (-1, 1): self.tube([(x - w * 1.25, y + b * w * 1.2, H + 0.6), (x + w * 1.25, y + b * w * 1.2, H + 0.6)], 0.1, LOGW, n=5)
        m = self.mark(); self.hip(w * 2.5, w * 2.5, h - 0.1, w * 1.0, GREY_R, rows=4, tip=0.12, over=0.35, curve=0.1); self.group(m, loc=(x, y, 0)); [self.tube([(x - s * 0.7, y, h + w * 0.72), (x + s * 0.4, y, h + w * 1.25)], 0.09, LOGW, n=5) for s in (-1, 1)]
    def logfence(self, pts, h=0.9):
        for a, b in zip(pts, pts[1:]): [self.tube([(*a, h * q), (*b, h * q)], 0.13, LOGW, n=6) for q in (0.35, 0.8)]
        for x, y in pts: self.cyl(0.21, 0.19, h * 1.25, (x, y, 0), n=7, paint=LOGW); self.cyl(0.19, 0.16, 0.06, (x, y, h * 1.25), n=7, paint=LOGEND)
    def logwall(self, pts, h=1.5, rope=True):
        """A palisade of sawn logs, their ends cut to points, lashed with pale rope."""
        for a, b in zip(pts, pts[1:]):
            L = math.dist(a, b); n = max(1, round(L / 0.46))
            for i in range(n): t = (i + 0.5) / n; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; q = h * self.r.uniform(0.82, 1.15); self.cyl(0.23, 0.22, q, (x, y, -0.05), n=6, paint=LOGW); self.cyl(0.22, 0.03, 0.26, (x, y, q - 0.05), n=6, paint=LOGEND)
            if rope: self.tube([(*a, h * 0.62), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 0.26, h * 0.56), (*b, h * 0.62)], 0.06, ROPE, n=4)
    def biglog(self, a, b, r, hollow=False, snow=True):
        a, b = Vector(a), Vector(b); self.tube([a, b], [r, r * 0.92], LOGW, n=12); d = (a - b).normalized()
        for q, p in ((0.98, LOGEND), (0.7, LOGW), (0.62, LOGEND), (0.3, LOGW)): self.tube([a + d * 0.02, a + d * (0.05 + 0.03 * (1 - q))], r * q, p, n=12)
        if hollow: self.tube([a + d * 0.05, a + d * 0.12], r * 0.62, VOID, n=12)
        if snow: self.snowcap([(*(a + (b - a) * t).xy, a.z + (b.z - a.z) * t + r * 0.86, r * 0.75) for t in (0.25, 0.55, 0.82)], 0.35)
    def totem(self, x, y, h=4.0, wings=True, s=1.0):
        """A taunka totem: a bull-browed face over a snouted one on a fat carved pole, painted feathers spread like wings."""
        self.cyl(0.5 * s, 0.46 * s, h, (x, y, 0), n=8, paint=TOTEMW)
        for z, p in ((h * 0.34, TOTEMT), (h * 0.7, TOTEMR)): self.cyl(0.6 * s, 0.56 * s, 0.16 * s, (x, y, z - 0.5 * s), n=8, paint=p); self.box((0.8 * s, 0.5 * s, 0.6 * s), (x, y - 0.36 * s, z - 0.2 * s), paint=TOTEMW, taper=0.8); self.box((0.95 * s, 0.4 * s, 0.17 * s), (x, y - 0.44 * s, z + 0.36 * s), paint=p); [self.ball(0.1 * s, (x + a * 0.22 * s, y - 0.62 * s, z + 0.2 * s), paint=INLAY, sub=1) for a in (-1, 1)]; self.box((0.4 * s, 0.24 * s, 0.24 * s), (x, y - 0.68 * s, z - 0.16 * s), paint=TOTEMW)
        for a in (-1, 1): self.rib([(x + a * 0.35 * s, y - 0.2 * s, h * 0.86), (x + a * 0.95 * s, y - 0.2 * s, h * 0.92), (x + a * 1.15 * s, y - 0.2 * s, h * 1.1)], 0.16 * s, TUSK)
        if wings:
            for a in (-1, 1):
                for i, p in enumerate((TOTEMT, TOTEMR, TOTEMW)): self.fin([(x + a * 0.4 * s, y + 0.1, h * 0.55 - 0.32 * i * s), (x + a * 1.1 * s, y + 0.12, h * 0.6 - 0.3 * i * s), (x + a * (1.9 - 0.3 * i) * s, y + 0.14, h * 0.52 - 0.3 * i * s)], [0.3 * s, 0.34 * s, 0.05], [0.1] * 3, p, side=(0, 0, 1))
        self.cyl(0.62 * s, 0.5 * s, 0.2 * s, (x, y, h), n=8, paint=TOTEMT)
    def hidewall(self, pts, h=1.7):
        """Hides stretched between fat pale posts."""
        for a, b in zip(pts, pts[1:]): L = math.dist(a, b); mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; self.fin([(*a, h * 0.5), (mx, my, h * 0.44), (*b, h * 0.5)], [h * 0.86, h * 0.72, h * 0.86], [0.1] * 3, CREAMH, side=(0, 0, 1))
        for x, y in pts: self.cyl(0.32, 0.27, h * 1.15, (x, y, 0), n=8, paint=TOTEMW); self.cyl(0.36, 0.34, 0.2, (x, y, h * 1.15), n=8, paint=LOGEND); self.ring(0.33, h * 0.9, 0.12, (x, y), n=8, paint=TOTEMR)
    def arcrow(self, cx, cy, r, a0, a1, n): return [(cx + math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r, cy + math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r) for i in range(n + 1)]

def warsong():
    """Warsong Hold: a black iron block of a fortress, plates riveted one over another, long spikes chained along its walls, a tall lit
    door between two horned buttresses, a red-roofed crown glowing over all, lesser red-capped watchtowers before it."""
    k = North('lm_warsong_keep', 301, WARIRON); st = k.st
    k.house(9.6, 6.0, 0, 5.6, 5, at=(0, 3.4), nw=7, nd=5); k.box((10.2, 6.5, 0.4), (0, 3.4, 5.4), paint=st.trim); k.box((10.0, 6.3, 0.5), (0, 3.4, 0), paint=st.trim); [k.box((0.5, 0.4, 5.4), (x, 0.3, 0), paint=st.trim, taper=0.8) for x in (-4.6, -2.6, 2.6, 4.6)]
    for i in range(6): x = -4.8 + i * 1.92; k.spike((x, 0.4, 5.6), (0.05 * (i - 2.5), -0.1, 1), 1.9, 0.22, FSTEEL)
    for i, y in enumerate((2.0, 4.2, 6.2)): [k.spike((s * 5.0, y, 5.6), (s * 0.15, 0, 1), 1.9, 0.22, FSTEEL) for s in (-1, 1)]
    [k.tube([(-4.8 + i * 1.92, 0.3, 6.3), (-3.84 + i * 1.92, 0.2, 5.9), (-2.88 + i * 1.92, 0.3, 6.3)], 0.07, FIRON, n=4) for i in range(5)]
    # (The door: tall, lit from within, a hood of horned plates over it.)
    k.box((3.4, 1.6, 6.4), (0, -0.2, 0), paint=st.tones[0], taper=0.9); k.prism([(-0.95, 0), (0.95, 0), (0.95, 3.6), (0, 4.6), (-0.95, 3.6)], -1.12, -0.9, FIRON); k.prism([(-0.7, 0), (0.7, 0), (0.7, 3.4), (0, 4.1), (-0.7, 3.4)], -1.2, -1.05, EMBER); [k.box((0.12, 0.12, 3.7), (x, -1.24, 0), paint=FIRON) for x in (-0.36, 0, 0.36)]; [k.box((1.5, 0.12, 0.14), (0, -1.24, z), paint=FIRON) for z in (1.1, 2.2, 3.3)]
    for s in (-1, 1): k.fin([(s * 1.7, -0.9, 0), (s * 1.75, -1.1, 3.2), (s * 1.9, -1.0, 6.0), (s * 2.6, -0.8, 7.8)], [0.7, 0.6, 0.5, 0.05], [0.8, 0.7, 0.5, 0.05], st.trim); k.fin([(s * 0.3, -1.1, 6.0), (s * 0.8, -1.3, 6.8), (s * 0.6, -1.1, 8.0)], [0.5, 0.5, 0.03], [0.3, 0.3, 0.03], FSTEEL); k.box((0.8, 0.1, 0.5), (s * 3.6, 0.3, 3.0), paint=EMBER); [k.box((0.1, 0.16, 0.5), (s * 3.6 + a, 0.3, 3.0), paint=FIRON) for a in (-0.25, 0, 0.25)]
    # (The crown: a lit loft under a flared red roof, great horns at its corners.)
    k.box((4.4, 3.4, 1.5), (0, 3.6, 5.8), paint=st.tones[1]); [k.box((0.7, 0.1, 0.7), (x, 1.88, 6.2), paint=EMBER) for x in (-1.3, 0, 1.3)]; m = k.mark(); k.hip(4.8, 3.8, 7.2, 1.3, Roof('#7a1e14', '#641810', '#3a1a16'), rows=3, tip=0.45, over=0.4, curve=0.3); k.group(m, loc=(0, 3.6, 0))
    for a in (-1, 1):
        for b in (-1, 1): k.fin([(a * 2.3, 3.6 + b * 1.8, 5.8), (a * 2.9, 3.6 + b * 2.1, 7.4), (a * 2.5, 3.6 + b * 1.9, 9.6)], [0.5, 0.5, 0.03], [0.5, 0.5, 0.03], FIRON); k.spike((a * 1.2, 3.6 + b * 0.8, 8.2), (a * 0.2, b * 0.1, 1), 1.6, 0.16, FSTEEL)
    def watch(x, y, h):
        k.lathe([(1.2, 0), (0.95, h * 0.5), (1.1, h)], (x, y, 0), 8, WARIRON.tones[0]); [k.ring(q, z, 0.2, (x, y), n=8, paint=FIRON) for q, z in ((1.05, h * 0.3), (1.02, h * 0.66))]; k.box((0.4, 0.1, 0.6), (x, y - 1.0, h * 0.42), paint=EMBER); m = k.mark(); k.hip(2.6, 2.6, h, 0.9, Roof('#7a1e14', '#641810', '#3a1a16'), rows=3, tip=0.2, over=0.25, curve=0.2, n=8); k.group(m, loc=(x, y, 0))
        for i in range(5): a = i / 5 * math.tau + 0.3; k.rib([(x + math.cos(a) * 1.1, y + math.sin(a) * 1.1, h * 0.92), (x + math.cos(a) * 1.7, y + math.sin(a) * 1.7, h + 0.5), (x + math.cos(a) * 1.5, y + math.sin(a) * 1.5, h + 1.7)], 0.2, FSTEEL)
    watch(-6.6, -1.8, 3.4); watch(6.8, -1.2, 3.0); k.tube([(-5.6, -1.6, 3.2), (-3.6, -0.8, 2.4), (-1.9, -0.6, 3.6)], 0.09, FIRON, n=4); k.tube([(5.8, -1.0, 2.8), (3.8, -0.6, 2.2), (1.9, -0.6, 3.6)], 0.09, FIRON, n=4); k.brazier(-2.4, -3.6, 0.6, 0, EMBER, FIRE_Y, FIRON); k.brazier(2.4, -3.6, 0.6, 0, EMBER, FIRE_Y, FIRON); k.path([(0, -5.6), (0, -3.4), (0, -1.4)], 2.0); k.spikeball(-4.2, -4.4, 0.5); return k

def airstrip():
    """Fizzcrank Airstrip: a cracked runway with its white dashes, a tall tank on four riveted legs of brass and cream, broken flying
    machines and scrap heaped along the edge, lamps on tall poles."""
    k = North('lm_fizzcrank_strip', 302)
    m = k.mark(); k.box((4.4, 15.0, 0.12), (0, 0, -0.02), paint=TARMAC); [k.box((0.26, 1.2, 0.05), (0, -6.4 + 2.1 * i, 0.1), paint=PIPEW) for i in range(7)]; [k.box((0.12, 14.6, 0.05), (s * 2.0, 0, 0.1), paint=PIPEW) for s in (-1, 1)]; k.group(m, rot=(0, 0, -28)); k.group(m, loc=(2.4, 0.2, 0))
    X, Y = -3.6, 3.0
    for a in (-1, 1):
        for b in (-1, 1): p = [(X + a * 1.9, Y + b * 1.6, 0), (X + a * 1.5, Y + b * 1.3, 2.4), (X + a * 1.2, Y + b * 1.0, 4.6)]; k.tube(p, 0.28, PIPEW, n=8); [k.tube([Vector(q) - Vector((a * -0.05, 0, 0.3)), Vector(q) + Vector((a * -0.05, 0, 0.35))], 0.4, PIPEG, n=8) for q in ((X + a * 1.62, Y + b * 1.4, 1.5), (X + a * 1.32, Y + b * 1.12, 3.6))]; k.cyl(0.5, 0.42, 0.24, (X + a * 1.9, Y + b * 1.6, 0), n=8, paint=PIPEG)
    [k.tube([(X - 1.55, Y + b * 1.35, 2.1), (X + 1.55, Y + b * 1.35, 2.1)], 0.14, PIPEW, n=6) for b in (-1, 1)]; k.lathe([(0.5, 3.9), (1.5, 4.4), (1.9, 5.2), (1.9, 6.0), (1.3, 6.7), (0.4, 7.0)], (X, Y, 0), 14, GNSTEEL); [k.ring(q, z, 0.26, (X, Y), n=16, paint=PIPEG) for q, z in ((1.95, 5.4), (1.42, 4.3), (1.36, 6.5))]; k.cyl(0.3, 0.3, 0.6, (X, Y, 6.9), n=8, paint=PIPEG); k.tube(spline([(X + 0.4, Y - 1.4, 4.8), (X + 1.2, Y - 2.4, 4.0), (X + 0.9, Y - 2.6, 1.0), (X + 0.9, Y - 2.6, 0.0)], 3), 0.2, PIPEG, n=7)
    def plane(x, y, t, tip, c):
        m = k.mark(); k.lathe([(0.12, -1.9), (0.5, -0.8), (0.62, 0.4), (0.5, 1.2), (0.3, 1.4)], (0, 0, 0), 9, c); k.group(m, rot=(90, 0, 0)); [k.box((2.2, 0.8, 0.1), (s * 1.3, -0.4, 0.05), rot=(0, s * -8, s * 6), paint=CREAMH if s > 0 else c) for s in (-1, 1)]; k.box((0.1, 0.6, 0.7), (0, 1.6, 0.1), paint=c); [k.box((1.5, 0.07, 0.2), (0, -1.5, -0.1), rot=(0, q, 0), paint=PIPEW) for q in (20, 110)]; k.cyl(0.36, 0.3, 0.4, (0, 0, 0.45), n=8, paint=PIPEG); k.group(m, rot=(tip, 14, t)); k.group(m, loc=(x, y, 0.55))
    plane(-3.2, -2.6, 40, 14, WARED); plane(5.6, 3.4, -50, -8, GNSTEEL); plane(-0.6, 6.4, 100, 24, GOBG)
    for x, y, s in ((-1.2, -0.8, 0.6), (-5.6, -0.6, 0.7), (4.8, -4.2, 0.6), (6.0, 0.4, 0.5)): k.rock(s, (x, y, 0), paint=PIPEG, sub=1); k.box((s, s * 0.8, 0.1), (x + 0.5, y - 0.3, 0.2), rot=(30, 20, x * 40), paint=GNSTEEL); m = k.mark(); k.cyl(s * 0.8, s * 0.8, 0.16, (0, 0, 0), n=10, paint=PIPEG); [k.box((0.2, 0.2, 0.16), (math.cos(a) * s * 0.85, math.sin(a) * s * 0.85, 0), paint=PIPEG) for a in (i / 7 * math.tau for i in range(7))]; k.group(m, rot=(66, 10, x * 30)); k.group(m, loc=(x - 0.6, y, 0.4))
    for x, y in ((-0.9, -5.0), (6.6, -2.4), (0.9, 4.4)): k.cyl(0.1, 0.07, 3.4, (x, y, 0), n=6, paint=TIMBER_D); k.box((0.8, 0.14, 0.12), (x + 0.3, y, 3.3), paint=TIMBER_D); k.ball(0.17, (x + 0.62, y, 3.18), paint=LIGHTY, sub=1)
    return k

def pumpstation():
    """Fizzcrank's pumping station: a planked deck edged in brass on slanted legs, a blue-steel boiler with a flared stack, tanks and
    bent pipes at its back, a jointed pipeline crawling away over yellow springs."""
    k = North('lm_pump_deck', 303); Z = 1.9; Y = 0.6; hx = [(-2.6, -1.2), (-1.0, -2.2), (2.0, -2.0), (3.0, -0.4), (2.2, 1.8), (-2.2, 2.0)]
    v = [(x, y + Y, z) for z in (Z - 0.2, Z) for x, y in hx]; n = 6; k.mesh(v, [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)], DOCKW); [k.box((0.05, 3.4, 0.04), (-1.9 + 0.55 * i, Y + 0.1, Z), paint=VDARK) for i in range(8)]
    for i in range(n): a, b = hx[i], hx[(i + 1) % n]; k.tube([(a[0], a[1] + Y, Z), (b[0], b[1] + Y, Z)], 0.16, PIPEG, n=6); k.tube([(a[0], a[1] + Y, Z), (a[0] * 1.2, a[1] * 1.2 + Y, 0)], 0.2, PIPEG if i % 2 else PIPEW, n=6); (k.tube([(a[0], a[1] + Y, Z), (a[0], a[1] + Y, Z + 0.8)], 0.1, PIPEG, n=5), k.tube([(a[0], a[1] + Y, Z + 0.75), (b[0], b[1] + Y, Z + 0.75)], 0.08, PIPEG, n=5)) if i != 0 else None
    k.lathe([(1.2, 0), (1.35, 0.8), (1.0, 1.8), (0.55, 2.4), (0.45, 3.0), (0.4, 4.0), (0.85, 4.8), (0.8, 5.0)], (1.0, 2.8, Z - 0.6), 12, GNSTEEL); [k.ring(q, Z - 0.6 + z, 0.22, (1.0, 2.8), n=14, paint=PIPEG) for q, z in ((1.38, 0.7), (0.62, 2.3), (0.86, 4.7))]
    k.tube(spline([(1.9, 2.6, 2.6), (2.7, 2.4, 2.4), (3.0, 2.2, 1.0), (3.0, 2.2, 0)], 3), 0.34, GNSTEEL, n=8); k.tube(spline([(1.5, 3.0, 3.6), (2.2, 3.0, 3.8), (2.4, 3.0, 4.8)], 3), 0.26, GNSTEEL, n=8); k.ring(0.32, 4.7, 0.2, (2.4, 3.0), n=10, paint=PIPEG)
    k.lathe([(0.5, 0), (0.55, 1.4), (0.3, 1.8), (0.12, 2.2)], (-0.8, 2.6, Z), 10, P('#3c5034', '#547048', 0.72, 0.25)); k.lathe([(0.3, 0), (0.9, 0.5), (0.9, 1.1), (0.35, 1.5), (0.2, 2.0)], (-2.2, 2.2, Z + 0.6), 10, GNSTEEL); k.ring(0.95, Z + 1.3, 0.2, (-2.2, 2.2), n=12, paint=PIPEG); k.cyl(0.24, 0.24, 2.4, (-2.2, 2.2, 0), n=8, paint=PIPEG)
    k.flowpool(-3.8, -2.8, 2.4, 1.3, 2, P('#8e7c24', '#a89438'), PIPEW); k.flowpool(3.8, -3.0, 1.7, 1.0, 5, P('#8e7c24', '#a89438'), PIPEW)
    for pts in ([(-2.0, 0.2, 1.4), (-3.4, -0.8, 0.5), (-4.6, -0.6, 0.6), (-5.8, -1.6, 0.4), (-6.4, -3.0, 0.3)], [(2.8, -0.6, 1.2), (4.2, -1.0, 0.5), (5.4, -0.6, 0.6), (6.4, -1.6, 0.3)]): k.tube(pts, 0.17, PIPEW, n=6); [(k.ball(0.27, p, paint=PIPEG, sub=1), k.box((0.12, 0.12, p[2]), (p[0], p[1], 0), paint=TIMBER_D)) for p in pts[1:]]
    k.barrel(0.4, 0.2, 0.36, Z); k.barrel(-1.4, 0.8, 0.36, Z); [k.rock(r, (x, y, 0), paint=PIPEW, sub=1) for x, y, r in ((-5.4, -4.2, 0.5), (5.2, -4.0, 0.45), (4.4, 2.6, 0.6))]; return k

def taunka():
    """A taunka village: pelt-roofed lodges behind walls of stretched hide on fat pale posts, tall bull-faced totems with painted wings,
    a trophy mammoth's tusks at the gate."""
    k = North('lm_taunka_lodges', 304)
    def lodge(x, y, r, h, t):
        m = k.mark(); k.cyl(r, r * 0.96, h, (0, 0, 0), n=10, paint=CREAMH); [k.cyl(0.24, 0.2, h * 1.1, (math.cos(a) * r, math.sin(a) * r, 0), n=6, paint=TOTEMW) for a in (i / 8 * math.tau + 0.39 for i in range(8))]
        k.lathe([(r * 1.35, h * 0.86), (r * 1.1, h * 1.16), (r * 0.7, h * 1.6), (r * 0.3, h * 1.9), (r * 0.1, h * 1.95)], (0, 0, 0), 16, PELT, wob=lambda i, a, z: (a * (1.05 if i % 2 else 0.95), z - (0.2 if i % 2 and z < h else 0))); k.lathe([(r * 0.62, h * 1.68), (r * 0.42, h * 1.9), (r * 0.2, h * 2.06)], (0, 0, 0), 12, TOTEMT)
        k.prism([(-r * 0.32, 0), (r * 0.32, 0), (r * 0.32, h * 0.66), (0, h * 0.84), (-r * 0.32, h * 0.66)], -r * 1.05, -r * 0.6, VOID); [k.rib([(s * r * 0.5, -r * 1.1, 0), (s * r * 0.75, -r * 1.35, h * 0.7), (s * r * 0.2, -r * 1.3, h * 1.45)], 0.24, TUSK) for s in (-1, 1)]; k.box((r * 0.66, 0.14, r * 0.5), (0, -r * 1.34, h * 0.98), paint=TOTEMR); k.ball(0.17, (0, -r * 1.42, h * 1.1), paint=INLAY, sub=1); k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    lodge(-0.4, 4.2, 2.5, 2.2, 0); lodge(5.4, 1.8, 1.7, 1.7, -24); lodge(-5.6, 2.0, 1.7, 1.7, 24)
    k.totem(-2.2, -2.4, 4.4); k.totem(2.2, -2.4, 4.4); k.totem(3.2, 5.8, 5.4, True, 1.05); k.totem(-4.0, 5.8, 5.0, True, 1.0); k.hidewall([(-7.4, -0.6), (-5.8, -2.2), (-3.6, -3.0)]); k.hidewall([(3.6, -3.0), (5.8, -2.2), (7.4, -0.6)])
    k.fire(0.2, 0.2, 1.1); k.pots([(-1.4, 0.4, 0.34), (1.6, 0.8, 0.3), (2.0, 0.4, 0.24)]); k.canopy(-3.4, -0.6, 1.7, 1.3, 1.7, CREAMH, 20); k.path([(0, -5.2), (0, -3.0), (0.1, -1.2)], 1.6); return k

def tuskarr():
    """A tuskarr shore: a great hall of hides bowed over whale ribs, two huge tusks curling over its back, lit from within; smaller
    shell-backed huts, a red-planked pier between ribs, nets on lashed frames, canoes, floes on the water."""
    k = North('lm_tuskarr_shore', 305)
    k.flowpool(0.4, -4.0, 7.2, 3.2, 1, WATER, DRIFT); [k.floe(x, y, r) for x, y, r in ((-4.2, -4.6, 0.6), (-5.2, -3.6, 0.45), (4.8, -5.0, 0.55), (3.6, -5.6, 0.4), (5.8, -4.0, 0.4), (-2.6, -5.6, 0.45))]
    def hall(x, y, s, t, tusks=True):
        m = k.mark(); N, M = 6, 9; g = [(math.cos(a) * 2.0 * w, -2.2 + 4.6 * i / N, max(0, math.sin(a)) * 2.7 * w ** 0.8) for i, w in enumerate((1.0, 1.08, 1.08, 1.0, 0.84, 0.6, 0.3)) for a in (math.pi * j / (M - 1) for j in range(M))]; k.mesh(g, [[i * M + j, i * M + j + 1, i * M + M + j + 1, i * M + M + j] for i in range(N) for j in range(M - 1)] + [[N * M + j for j in range(M)], [i * M for i in range(N + 1)] + [i * M + M - 1 for i in range(N, -1, -1)]], TKHIDE)
        for i, w in enumerate((1.03, 1.12, 1.12, 1.03, 0.86)): k.tube([(math.cos(a) * 2.04 * w, -2.25 + 0.92 * i, max(-0.1, math.sin(a)) * 2.76 * w ** 0.8) for a in (math.pi * j / 10 for j in range(11))], 0.2 if i % 2 == 0 else 0.13, WHALE if i % 2 == 0 else TKBLUE, n=6)
        k.prism([(math.cos(a) * 1.6, math.sin(a) * 2.2) for a in (math.pi * j / 9 for j in range(10))], -2.3, -2.2, VGLOW); k.prism([(-0.55, 0), (0.55, 0), (0.5, 1.2), (0, 1.6), (-0.5, 1.2)], -2.36, -2.28, LOGD); k.fin([(0, -2.6, 2.7), (0, -1.0, 3.2), (0, 1.0, 3.0), (0, 2.6, 1.6)], [0.6, 0.7, 0.6, 0.2], [0.2, 0.2, 0.2, 0.1], TKBLUE)
        for q in (-1, 1):
            k.rib([(q * 1.8, -2.4, 0), (q * 2.8, -3.0, 0.5), (q * 3.0, -3.3, 1.6)], 0.24, WHALE); [k.ball(0.12, (q * (0.8 + 0.5 * i), -2.5, 2.5 - 0.6 * i), paint=LIGHTY, sub=1) for i in range(2)]
            if tusks: k.rib([(q * 1.2, 1.4, 1.6), (q * 1.8, 2.2, 3.4), (q * 1.5, 2.4, 5.0), (q * 0.6, 2.0, 6.2)], 0.42, WHALE, 8); [k.tube([(q * 1.62 - 0.4, 2.2, z), (q * 1.62 + 0.4, 2.2, z)], 0.1, LASH, n=5) for z in (3.0, 3.3)]
        k.group(m, scale=s, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    hall(0.6, 3.6, 1.25, 0); hall(-5.4, 1.8, 0.75, 24, False); hall(6.0, 2.0, 0.72, -26, False)
    # (The pier.)
    [k.box((1.7, 0.36, 0.14), (0.2 + 0.02 * i, -0.4 - 0.4 * i, 0.5), rot=(0, 0, k.r.uniform(-2, 2)), paint=DOCKW) for i in range(14)]; [k.rib([(0.3 + s * 1.0, y, -0.1), (0.3 + s * 1.5, y, 0.9), (0.3 + s * 0.9, y - 0.1, 2.0)], 0.17, WHALE) for s in (-1, 1) for y in (-0.8, -2.4, -4.0, -5.4)]
    for x, y, t in ((-3.0, -1.4, 20), (4.0, -1.8, -20)):
        m = k.mark(); [k.tube([(s * 1.1, 0.3, 0), (0, 0, 2.5)], 0.08, POST, n=5) for s in (-1, 1)]; k.tube([(-1.1, 0.3, 0), (1.1, 0.3, 0.05)], 0.05, POST, n=4); k.ball(0.15, (0, 0, 2.5), paint=LASH, sub=1); [k.tube([(-1.0 + 0.4 * i, 0.27, 0.1), (-0.4 + 0.16 * i, 0.1, 1.5)], 0.025, ROPE, n=3) for i in range(6)]; [k.tube([(-0.95 + 0.2 * j, 0.25, 0.3 + 0.4 * j), (0.95 - 0.2 * j, 0.25, 0.3 + 0.4 * j)], 0.025, ROPE, n=3) for j in range(4)]; k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    for x, y, t in ((-1.9, -0.4, 70), (2.8, -3.6, 30)): m = k.mark(); k.fin([(0, -1.5, 0.5), (0, -0.8, 0.12), (0, 0.8, 0.12), (0, 1.5, 0.5)], [0.05, 0.75, 0.75, 0.05], [0.16, 0.26, 0.26, 0.16], WHALE); k.fin([(0, -1.1, 0.4), (0, 0, 0.27), (0, 1.1, 0.4)], [0.1, 0.5, 0.1], [0.05] * 3, LOGD); k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0.1))
    k.fire(2.6, 0.4, 0.7); k.snowcap([(-3.4, 4.8, 0, 1.3), (3.8, 5.4, 0, 1.5), (7.2, 0.0, 0, 0.9), (-7.2, 0.0, 0, 0.9)]); return k

def utgarde():
    """Utgarde Keep: a tower of grey rock and masonry with two horns at its head and a lit slit down its brow, shoulders stepped below,
    two great stone skulls leering either side of a skull-hooded gate, a long stair and little steep-roofed houses at its feet."""
    k = North('lm_utgarde_horns', 306, UTG); st = k.st; Y = 4.2
    k.house(7.4, 5.0, 0, 5.2, 5, at=(0, Y), nw=6, nd=4); k.box((7.8, 5.4, 0.36), (0, Y, 5.1), paint=st.trim); k.house(5.2, 3.8, 5.3, 8.6, 3, at=(0, Y + 0.2), nw=5, nd=4); k.box((5.6, 4.2, 0.34), (0, Y + 0.2, 8.5), paint=st.trim); k.house(3.8, 3.0, 8.8, 11.0, 2, at=(0, Y + 0.3), nw=4, nd=3)
    for s in (-1, 1):
        k.fin([(s * 1.6, Y + 0.2, 10.6), (s * 2.3, Y + 0.1, 12.0), (s * 2.1, Y, 14.0)], [1.3, 1.1, 0.05], [1.2, 1.0, 0.05], st.tones[2], sharp=True); k.crag(s * 4.0, Y + 1.0, 1.7, 7.4, NROCK); k.crag(s * 2.8, Y + 1.6, 1.4, 10.4, NROCK); k.box((1.5, 1.4, 1.1), (s * 3.0, Y - 1.4, 5.4), paint=st.tones[0]); m = k.mark(); k.hip(1.7, 1.6, 6.5, 0.8, GREY_R, rows=2, tip=0.05, over=0.2); k.group(m, loc=(s * 3.0, Y - 1.4, 0))
        [k.box((0.34, 0.1, 0.55), (s * x, Y - 1.75, 6.6), paint=VGLOW) for x in (0.8, 1.5)]; [k.box((0.3, 0.1, 0.5), (s * x, Y - 1.25, 9.4), paint=VGLOW) for x in (1.2,)]
        # (The skulls.)
        x, y, z = s * 4.1, 1.0, 0.3; k.ball(1.75, (x, y, z + 2.2), scale=(1, 0.95, 1.05), paint=st.tones[2], sub=2, jitter=0.06); k.box((1.9, 1.5, 1.4), (x, y - 0.6, z), paint=st.tones[2], taper=1.15); [k.ball(0.52, (x + q * 0.68, y - 1.38, z + 2.1), scale=(1, 0.6, 1.1), rot=(0, q * 14, 0), paint=VOID, sub=2) for q in (-1, 1)]; k.prism([(x - 0.2, z + 1.2), (x + 0.2, z + 1.2), (x, z + 1.75)], y - 1.65, y - 1.2, VOID); k.box((2.4, 0.5, 0.36), (x, y - 1.4, z + 2.75), rot=(0, 0, 0), paint=st.trim)
        [k.box((0.3, 0.26, 0.6), (x - 0.8 + 0.4 * i, y - 1.45, z + 0.45), paint=st.trim, taper=0.7) for i in range(5)]; k.box((2.1, 0.4, 0.4), (x, y - 1.3, z), paint=st.foot); k.rib([(x + s * 1.4, y, z + 3.0), (x + s * 2.4, y - 0.4, z + 3.6), (x + s * 2.5, y - 0.8, z + 4.8)], 0.5, BONEG, 7)
    k.prism([(-0.28, 6.0), (0.28, 6.0), (0.36, 9.8), (0, 10.8), (-0.36, 9.8)], Y - 1.95, Y - 1.2, VOID); k.box((0.2, 0.14, 4.0), (0, Y - 2.0, 6.4), paint=VGLOW); [k.fin([(s * 0.62, Y - 1.9, 5.6), (s * 0.8, Y - 2.0, 8.0), (s * 0.5, Y - 1.7, 11.2)], [0.5, 0.5, 0.2], [0.5, 0.5, 0.2], st.trim) for s in (-1, 1)]
    k.box((2.6, 1.8, 4.0), (0, 0.9, 0.4), paint=st.tones[0], taper=0.9); k.prism([(-0.75, 0.9), (0.75, 0.9), (0.75, 2.3), (0, 3.1), (-0.75, 2.3)], -0.1, 0.4, VOID); k.box((0.9, 0.1, 1.3), (0, -0.06, 0.9), paint=VGLOW); k.skull(0, -0.1, 3.4, 0.75, 0); k.stair(0, -1.4, 1.9, 6, 0.17, 0.38)
    for x, y, t in ((-4.6, -3.4, 24), (5.0, -3.0, -26), (2.6, -5.0, -10)): k.vhall(x, y, 1.7, 1.9, 0.9, t, VDARK, VGLOW, False, False)
    k.path([(0, -6.8), (0.2, -4.6), (0, -2.4)], 1.4); [k.crag(s * 7.0, 2.8, 1.5, 3.2, NROCK) for s in (-1, 1)]; return k

def skorn(name='lm_vrykul_skorn', snow=False, seed=307):
    """A vrykul village (Skorn, red-roofed on the green; Brunnhildar, blue-lit in the snow): dragon-prowed halls under ragged hides, a
    waisted watchtower with its head thrust out over the road, plank walls, racks and a ring of fire."""
    k = North(name, seed); roof, glow = (VTEAL, VBLUE) if snow else (VRED, VGLOW)
    k.vhall(-0.6, 4.6, 3.6, 3.8, 2.2, 0, roof, glow, snow); k.vtower(-5.2, 0.6, 5.4, roof, glow, snow, 16); k.vhall(5.0, 1.6, 2.8, 3.0, 1.7, -26, roof, glow, snow); k.vtower(4.6, 6.4, 4.4, roof, glow, snow, -10)
    def planks(pts):
        for a, b in zip(pts, pts[1:]): L = math.dist(a, b); n = max(1, round(L / 0.4)); [k.box((0.36, 0.2, 1.3 * k.r.uniform(0.8, 1.15)), (a[0] + (b[0] - a[0]) * (i + 0.5) / n, a[1] + (b[1] - a[1]) * (i + 0.5) / n, 0), rot=(0, k.r.uniform(-3, 3), math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))), paint=VWOOD if i % 3 else VDARK) for i in range(n)]; k.tube([(*a, 0.8), (*b, 0.8)], 0.08, VDARK, n=4)
    planks([(-7.6, -2.0), (-5.6, -3.4), (-3.0, -3.8)]); planks([(3.0, -3.8), (5.4, -3.2), (7.2, -1.6)])
    for s in (-1, 1): k.cyl(0.24, 0.2, 2.5, (s * 1.9, -3.8, 0), n=6, paint=VDARK); k.prow((s * 1.9, -3.9, 2.2), 0.55, (s * 0.9, -0.4)); k.box((0.3, 0.3, 0.4), (s * 1.9, -4.15, 1.4), paint=glow)
    if snow: k.brazier(0.2, -0.6, 0.8, 0, VBLUE, BLUEF2, FIRON); k.snowcap([(-2.6, 2.4, 0, 1.1), (2.4, 2.6, 0, 1.2), (-6.4, 3.4, 0, 1.4), (7.0, 0.0, 0, 1.0), (1.4, -2.6, 0, 0.8)])
    else: k.fire(0.2, -0.6, 1.1); k.barrel(3.2, -0.6, 0.4); k.crate(2.4, -0.2, 0.7, 20)
    k.tube([(-2.6, -1.2, 1.6), (-0.9, -1.8, 1.6)], 0.08, VDARK, n=5); [k.tube([(x, y - 0.3, 0), (x, y, 1.65)], 0.08, VDARK, n=5) for x, y in ((-2.6, -1.2), (-0.9, -1.8))]; [k.fin([(-2.3 + 0.42 * i, -1.3 - 0.15 * i, 1.55), (-2.3 + 0.42 * i, -1.36 - 0.15 * i, 0.7)], [0.36, 0.26], [0.06] * 2, PELT) for i in range(4)]; k.path([(0, -5.6), (0, -3.0), (-0.2, -1.8)], 1.6); return k

def wolvar():
    """The wolvar's dens: domes of mossy fur bound with branches and stitched with fangs, spikes bristling at their backs, a little snout
    of a doorway with a yellow light, rows of teeth stuck in the snow."""
    k = North('lm_wolvar_domes', 309)
    def den(x, y, r, t):
        m = k.mark(); k.lathe([(r * 1.06, 0), (r * 1.0, r * 0.4), (r * 0.76, r * 0.72), (r * 0.36, r * 0.94), (r * 0.06, r * 0.98)], (0, 0, 0), 18, MOSSF, wob=lambda i, a, z: (a * (1.05 if i % 2 else 0.96), z))
        for a in (20, 75, 130, 200, 250, 310): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); k.tube(spline([(c * r * 1.12, s * r * 1.12, 0), (c * r * 1.04, s * r * 1.04, r * 0.5), (c * r * 0.5, s * r * 0.5, r * 0.96), (-c * r * 0.14, -s * r * 0.14, r * 1.24)], 2), 0.09 * r ** 0.5, GWOOD, n=5)
        for z, q in ((r * 0.36, 1.06), (r * 0.7, 0.83)): k.tube([(math.cos(a) * r * q, math.sin(a) * r * q, z + 0.06 * math.sin(a * 5)) for a in (i / 20 * math.tau for i in range(21))], 0.06, GWOOD, n=4, cap=False)
        for i in range(10): a = math.radians(-60 - 24 * i) if i > 2 else math.radians(-30 + 24 * i); c, s = math.cos(a), math.sin(a); k.spike((c * r * 1.02, s * r * 1.02, r * 0.3), (c * 0.3, s * 0.3, -1), 0.34, 0.1, TUSK)
        for i in range(6): a = math.radians(30 + 26 * i); c, s = math.cos(a), math.sin(a); k.rib([(c * r * 0.95, s * r * 0.95, 0.2), (c * r * 1.35, s * r * 1.35, r * 0.4), (c * r * 1.6, s * r * 1.6, r * 0.85)], 0.17, TUSK)
        j = k.mark(); k.lathe([(0.75, -0.9), (0.72, 0), (0.5, 0.05)], (0, 0, 0), 10, MOSSF); k.cyl(0.5, 0.5, 0.05, (0, 0, 0.02), n=10, paint=LIGHTY); k.group(j, rot=(90, 0, 0)); k.group(j, loc=(0, -r * 1.3, 0.55)); [k.rib([(s * 0.6, -r * 1.35, 0), (s * 0.8, -r * 1.5, 0.9), (s * 0.15, -r * 1.45, 1.55)], 0.13, TUSK) for s in (-1, 1)]; k.box((0.9, 0.05, 0.08), (0, -r * 1.37, 0.52), paint=GWOOD); k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    den(-3.2, 2.2, 2.5, 18); den(3.8, 3.0, 2.0, -20); den(4.6, -1.8, 1.2, -40)
    for pts in ([(-6.0, -2.4), (-4.6, -3.4), (-2.8, -3.6)], [(1.4, -4.2), (3.2, -4.4)], [(0.2, 5.6), (1.0, 6.2)]):
        for a, b in zip(pts, pts[1:]): n = max(2, round(math.dist(a, b) / 0.42)); [k.rib([(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, -0.1), (a[0] + (b[0] - a[0]) * i / n + 0.1, a[1] + (b[1] - a[1]) * i / n - 0.1, 0.5), (a[0] + (b[0] - a[0]) * i / n + 0.35, a[1] + (b[1] - a[1]) * i / n - 0.3, 0.9 + 0.2 * (i % 2))], 0.15, TUSK) for i in range(n)]
    k.fire(0.2, -1.4, 0.9); k.skull(-1.6, -1.8, 0, 0.36, 24); k.pots([(1.4, -0.6, 0.3)]); return k

def grizzlemaw():
    """Grizzlemaw: the dead world tree's stump, a ring of splintered wood tall as cliffs, terraces of lamplit galleries across its
    broken heart, a gate between its roots and the fallen trunk jutting splintered to one side."""
    k = North('lm_grizzlemaw_stump', 310); n = 15; Y = 2.6
    for i in range(n):
        a = math.radians(-58 + 296 * i / (n - 1)); c, s = math.cos(a), math.sin(a); h = 5.4 + 2.6 * abs(math.sin(i * 1.9)) + (1.8 if s > 0.4 else 0); p = lambda q, z: (c * q, Y + s * q * 0.86, z)
        k.fin([p(7.0, -0.2), p(5.8, h * 0.3), p(5.2, h * 0.7), p(5.0, h)], [2.0, 1.6, 1.2, 0.25], [2.2, 1.4, 1.0, 0.2], GRIZR, side=(-s, c, 0), sharp=i % 2 == 0)
        if i % 3 == 1: k.tube([p(6.4, 0.7), p(8.0, 0.35), p(9.2, -0.2)], [0.7, 0.45, 0.06], GRIZR, n=6)
    # (The galleries, lit.)
    for j, (z, q) in enumerate(((1.6, 4.6), (3.2, 4.8), (4.8, 5.0))):
        N = 9; P2 = [(math.cos(a) * q, Y + math.sin(a) * q * 0.86, z) for a in (math.radians(24 + 132 * i / N) for i in range(N + 1))]
        for a, b in zip(P2, P2[1:]): m = k.mark(); L = math.dist(a, b); k.box((L * 1.08, 1.2, 0.2), (0, 0.1, 0), paint=LOGW); k.box((L * 1.05, 0.12, 0.12), (0, -0.45, 0.55), paint=LOGD); k.box((0.12, 0.12, 0.6), (0, -0.45, 0.1), paint=LOGD); k.ball(0.13, (0, -0.5, 0.82), paint=LIGHTY, sub=1); k.group(m, rot=(0, 0, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) + 180)); k.group(m, loc=((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z))
    k.cyl(4.8, 4.6, 0.1, (0, Y, 0), n=20, paint=EARTH); [k.biglog((s * 1.7, -2.4, 0), (s * 1.5, -2.2, 3.0), 0.36, False, False) for s in (-1, 1)]; k.biglog((-2.4, -2.4, 2.9), (2.4, -2.4, 2.9), 0.3, False, False); k.logwall([(-4.2, -3.4), (-2.2, -3.2)], 1.6); k.logwall([(2.2, -3.2), (4.2, -3.4)], 1.6); [k.torch(s * 1.8, -3.2, 1.8) for s in (-1, 1)]
    for i in range(6): a = i * 0.32 - 0.8; k.fin([(3.6, 5.0 + a, 1.6 + 0.25 * i), (6.0, 6.0 + a, 4.2 + 0.25 * i), (8.6, 6.4 + a, 6.2 + 0.35 * i), (11.0 + 0.4 * (i % 3), 6.8 + a, 7.4 + 0.5 * i)], [0.8, 0.8, 0.75, 0.05], [1.0, 0.9, 0.7, 0.05], GRIZR, side=(0, 1, 0))
    k.biglog((2.6, 1.4, 0.7), (4.0, 3.6, 0.7), 0.7, True, False); k.fire(-1.2, 1.6, 0.9); k.snowcap([(-4.6, 6.6, 6.2, 0.7), (0.4, 7.4, 8.0, 0.7), (-7.2, 1.0, 0, 1.2), (7.4, -0.6, 0, 1.1)]); k.path([(0, -6.8), (0, -4.0), (0, -1.0)], 1.7); return k

def silverbrook():
    """Silverbrook: the trappers' town, notched log towers with open lofts, a low lodge under furs, a beamed gate with two pans of fire
    bristling with sharpened stakes, log rails along the road."""
    k = North('lm_log_towers', 311); k.logtower(-4.8, 3.0, 6.0, 1.5); k.logtower(5.2, 4.6, 5.4, 1.35)
    m = k.mark(); [(k.tube([(-2.3, s * 1.6, 0.18 + 0.32 * i), (2.3, s * 1.6, 0.18 + 0.32 * i)], 0.18, LOGW if i % 2 else LOGD, n=6), k.tube([(s * 2.0, -1.9, 0.02 + 0.32 * i), (s * 2.0, 1.9, 0.02 + 0.32 * i)], 0.18, LOGW, n=6)) for s in (-1, 1) for i in range(6)]; k.box((3.9, 3.1, 1.9), (0, 0, 0), paint=LOGD); k.group(m, loc=(0, 0, 0)); j = k.mark(); k.pitched(1.7, 1.9, 1.5, -2.5, 2.5, GREY_R, rows=4, over=0.4, ends=LOGD); k.group(j, rot=(0, 0, 90)); k.prism([(-0.45, 0), (0.45, 0), (0.45, 1.3), (-0.45, 1.3)], -1.85, -1.4, VOID); [k.box((0.55, 0.1, 0.55), (s * 1.2, -1.8, 0.8), paint=VGLOW) for s in (-1, 1)]; k.fin([(-1.0, -1.2, 2.4), (-0.4, -1.5, 2.1), (0.2, -1.25, 2.4)], [1.2] * 3, [0.12] * 3, PELT, side=(0, 1, 1.0)); k.group(m, loc=(0.6, 5.4, 0))
    for s in (-1, 1):
        x = s * 1.8; k.cyl(0.36, 0.32, 2.7, (x, -2.6, 0), n=8, paint=LOGW); k.cyl(0.34, 0.6, 0.36, (x, -2.6, 2.9), n=8, paint=IRON); k.cyl(0.4, 0, 1.2, (x, -2.6, 3.15), n=7, paint=FIRE); k.cyl(0.2, 0, 0.8, (x, -2.85, 3.15), n=6, paint=FIRE_Y)
        for i in range(6): a = i / 6 * math.tau; k.spike((x + math.cos(a) * 0.5, -2.6 + math.sin(a) * 0.5, 0.3), (math.cos(a) * 0.7, math.sin(a) * 0.7, 0.7), 1.1, 0.13, TUSK)
        k.logfence([(s * 2.8, -3.0), (s * 4.6, -3.2), (s * 6.4, -2.6)]); k.stump(s * 3.6, -0.6, 0.45, 0.5)
    k.biglog((-2.5, -2.6, 2.75), (2.5, -2.6, 2.75), 0.26, False, False); k.logs(-2.4, 0.4, 3, 2.0, 0.24, 14); k.canopy(3.4, 0.8, 1.9, 1.5, 1.7, PELT, -14); k.fire(0.4, 0.6, 0.9); k.path([(0, -5.6), (0, -2.6), (0.4, 1.6), (0.6, 3.4)], 1.5); return k

def heartsblood():
    """Heart's Blood Shrine: a ring of sharpened logs lashed with rope round trodden earth, a huge forked stump at its back, two great
    logs laid together for a ramp up into it, faced stumps with tusks at the sides."""
    k = North('lm_log_ring', 312); Y = 1.4; R = 5.4; k.cyl(R * 0.97, R * 0.95, 0.1, (0, Y, 0), n=24, paint=EARTH); k.logwall(k.arcrow(0, Y, R, -62, 242, 15), 1.7)
    k.lathe([(1.9, 0), (1.2, 0.8), (1.0, 2.2), (1.25, 2.9)], (0, Y + 3.6, 0), 10, LOGW, wob=lambda i, a, z: (a * (1.14 if i % 2 else 0.92), z))
    for s, h in ((-1, 5.0), (1, 4.6)): k.tube([(s * 0.4, Y + 3.6, 2.4), (s * 1.1, Y + 3.5, 3.6), (s * 1.6, Y + 3.4, h)], [0.85, 0.72, 0.62], LOGW, n=9); k.cyl(0.62, 0.55, 0.1, (s * 1.6, Y + 3.4, h), n=9, paint=LOGEND); k.fin([(s * 0.4, Y + 2.5, 2.6), (s * 0.7, Y + 2.3, 2.0), (s * 0.6, Y + 2.5, 1.2)], [0.4, 0.3, 0.1], [0.2] * 3, MOSSF)
    k.biglog((0.2, Y + 2.0, 2.2), (0.1, Y + 3.2, 2.4), 0.46, False, False)
    # (The ramp.)
    for s in (-1, 1): k.tube([(s * 1.55, -5.6, 0.7), (s * 0.8, Y + 2.4, 3.0)], [0.55, 0.36], LOGW, n=9); k.ball(0.56, (s * 1.56, -5.65, 0.68), scale=(1, 0.5, 1), paint=LOGEND, sub=2); k.fin([(s * 1.5, -5.0, 0.2), (s * 1.9, -5.0, -0.1)], [0.7, 0.7], [0.5, 0.5], LOGW)
    for i in range(6): t = i / 5; y = -4.4 + (Y + 6.0) * t * 0.88; k.tube([(-1.75 + 0.7 * t, y, 1.42 + 2.0 * t * 0.92), (1.75 - 0.7 * t, y, 1.4 + 2.0 * t * 0.92)], 0.2, LOGW, n=7)
    for x, y in ((-4.2, -2.2), (4.2, -2.2), (-5.4, 2.4), (5.4, 2.4)): k.cyl(0.6, 0.5, 1.7, (x, y, 0), n=8, paint=LOGW); k.cyl(0.62, 0.6, 0.14, (x, y, 1.7), n=8, paint=LOGEND); [k.ball(0.12, (x + s * 0.2, y - 0.52, 1.25), scale=(1, 0.5, 1.3), paint=VOID, sub=1) for s in (-1, 1)]; k.box((0.4, 0.1, 0.2), (x, y - 0.54, 0.75), paint=VOID); [k.rib([(x + s * 0.4, y - 0.4, 0.4), (x + s * 0.8, y - 0.8, 0.5), (x + s * 0.7, y - 0.9, 1.1)], 0.14, TUSK) for s in (-1, 1)]; k.tube([(x + 0.4, y, 1.3), (x + 1.1, y - 0.1, 1.7)], [0.16, 0.12], LOGW, n=5)
    k.snowcap([(-6.4, -0.6, 0, 1.0), (6.4, -0.4, 0, 1.0), (-3.2, 6.6, 0, 1.2)]); return k

def ragefang():
    """Rage Fang Shrine: huge hollow logs lying in the snow for dens, their sawn ends ringed, scraps of pointed-log fence roped along
    a trodden path."""
    k = North('lm_hollow_logs', 313)
    k.biglog((3.4, -0.4, 1.1), (5.8, 2.6, 1.1), 1.1, True); k.biglog((-3.4, 1.6, 0.95), (-6.6, 2.6, 0.95), 0.95, True); k.biglog((-0.6, 4.8, 1.0), (-0.2, 7.0, 1.0), 1.0, True); k.biglog((2.4, 5.0, 0.7), (4.4, 6.2, 0.7), 0.7, True); k.biglog((-4.8, -1.6, 0.6), (-6.2, -0.6, 0.6), 0.6, True)
    for pts in (k.arcrow(4.6, -0.6, 2.8, 200, 270, 3), k.arcrow(4.6, -0.6, 3.0, 285, 330, 2), k.arcrow(-3.6, -1.4, 2.4, 230, 310, 3), [(-3.0, 4.4), (-4.6, 4.8)], [(1.0, 3.6), (2.6, 3.4)]): k.logwall(pts, 1.1)
    k.path([(0.6, -5.4), (-0.2, -2.6), (0.4, 0.4), (-0.4, 3.4)], 1.7); k.stump(-1.6, 0.4, 0.4, 0.5); k.fire(1.2, 1.4, 0.8); k.snowcap([(1.8, -3.6, 0, 1.0), (-1.8, -3.6, 0, 0.8), (-2.2, 3.0, 0, 0.9), (6.6, 4.4, 0, 1.2)], 0.24); k.skull(-2.4, -0.4, 0, 0.32, 20); return k

def gorloc():
    """The gorlocs' villages: huts of broad leaves hung from a crown of bent bleached branches, blue crystals, tall crystal lamps, red
    clay barrels, a great mossy root with a door at the back."""
    k = North('lm_gorloc_leaves', 314)
    def hut(x, y, r, t=0):
        m = k.mark()
        for j, (z, q) in enumerate(((0.75, 1.32), (1.3, 1.02), (1.85, 0.66))): n = 14; k.lathe([(r * q * 1.08, -0.4), (r * q * 0.72, 0.24), (r * q * 0.3, 0.62)], (0, 0, z * r ** 0.5), n, LEAFH, wob=lambda i, a, z: (a * (1.1 if i % 2 else 0.92), z - (0.16 if i % 2 and z < 0 else 0)))
        for i in range(8): a = i / 8 * math.tau; c, s = math.cos(a), math.sin(a); k.tube(spline([(c * r * 1.35, s * r * 1.35, 0), (c * r * 1.18, s * r * 1.18, 0.8), (c * r * 0.6, s * r * 0.6, 1.9 * r ** 0.5), (c * r * 0.12, s * r * 0.12, 2.3 * r ** 0.5), (c * r * 0.36, s * r * 0.36, 2.9 * r ** 0.5)], 2), 0.1, GWOOD, n=5)
        k.prism([(-0.4, 0), (0.4, 0), (0.3, 0.9), (-0.3, 0.9)], -r * 1.12, -r * 0.4, VOID); k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    hut(-3.6, 0.8, 1.7, 14); hut(3.8, 1.4, 1.8, -14); hut(4.6, -2.8, 1.1, -30); hut(-5.4, -2.6, 1.0, 30)
    for i in range(9): a = math.radians(-70 + 320 * i / 8); c, s = math.cos(a), math.sin(a); k.fin([(c * 3.6, 6.2 + s * 2.2, -0.1), (c * 2.0, 6.0 + s * 1.3, 1.7), (c * 1.4, 6.0 + s * 0.9, 5.0), (c * 1.8, 6.0 + s * 1.0, 6.8)], [1.5, 1.3, 1.1, 1.0], [1.2, 1.0, 0.9, 0.8], MOSSF if i % 2 else BARK, side=(-s, c, 0))
    k.prism([(-0.6, 0), (0.6, 0), (0.55, 2.0), (-0.55, 2.0)], 3.75, 4.6, GWOOD); k.box((0.8, 0.1, 1.7), (0, 3.7, 0), paint=LOGD); [k.ball(r, (x, y, z), scale=(1.4, 1.2, 0.5), paint=LEAFH, sub=2, jitter=0.24) for x, y, z, r in ((-1.8, 5.6, 7.0, 1.4), (1.9, 6.0, 7.2, 1.5), (0, 5.2, 7.6, 1.3))]
    for x, y, s in ((-1.6, -1.8, 1.3), (2.0, 3.2, 1.0), (-6.4, 1.8, 0.9), (6.6, 0.4, 1.0)): k.cluster(x, y, 0, s, AQUA, 5, 0.6)
    for x, y in ((-1.9, 2.8), (1.7, -1.0), (2.6, -4.2), (-3.0, -3.6)): k.cyl(0.1, 0.08, 1.5, (x, y, 0), n=6, paint=GWOOD); k.lathe([(0.1, 1.45), (0.26, 1.75), (0.2, 2.1)], (x, y, 0), 6, GWOOD); k.lathe([(0.02, 1.6), (0.17, 1.9), (0.02, 2.5)], (x, y, 0), 5, AQUA)
    for x, y, t in ((0.9, -3.6, 0), (0.1, -3.9, 30), (-0.9, -4.6, 74)): m = k.mark(); k.lathe([(0.36, 0), (0.46, 0.45), (0.36, 0.95)], (0, 0, 0), 8, CLAYPOT); [k.ring(0.45, z, 0.07, n=8, paint=CLAYD) for z in (0.24, 0.68)]; k.group(m, rot=(t if t > 60 else 0, 0, t)); k.group(m, loc=(x, y, 0.4 if t > 60 else 0))
    [k.vine([(x, 5.4, 6.8), (x + 0.2, 5.0, 5.2), (x, 4.8, 3.8)], 0.06, 0.03, every=9, spike=0.01, paint=LEAFH, n=4) for x in (-1.6, 1.4)]; return k

def siegeworks():
    """A Wintergrasp workshop: the goblins' shed of riveted steel lapped like armour on swollen brass feet, a brass gable, two fat bent
    stacks on its roof with a gear and a gun, a purple lens by the ramped door, red awnings and bombs outside."""
    k = North('lm_goblin_works', 315); Y = 2.2
    k.box((6.0, 5.0, 2.7), (0, Y, 0), paint=GOBS)
    for s in (-1, 1):
        k.ball(1.3, (s * 3.3, Y - 1.4, 0.5), scale=(1.25, 1.35, 0.85), paint=GOBG, sub=2); k.ball(1.2, (s * 3.3, Y + 1.6, 0.5), scale=(1.2, 1.3, 0.85), paint=GOBG, sub=2); [k.fin([(s * 3.9, Y - 2.5, 1.35 + 0.55 * i), (s * 4.0, Y, 1.35 + 0.55 * i), (s * 3.9, Y + 2.5, 1.35 + 0.55 * i)], [0.95 - 0.1 * i] * 3, [0.16] * 3, GOBS if i % 2 else FSTEEL, side=(-s * 0.8, 0, 0.75)) for i in range(4)]
    N = 7; g = [(math.cos(a) * 3.4, Y + y, 2.7 + max(0, math.sin(a)) * 1.7) for y in (-2.5, 2.6) for a in (math.pi * j / N for j in range(N + 1))]; M = N + 1; k.mesh(g, [[j, j + 1, M + j + 1, M + j] for j in range(N)] + [list(range(M)), list(range(M, 2 * M))[::-1], [0, M, 2 * M - 1, N]], GOBS); [k.tube([(math.cos(a) * 3.46, Y + y, 2.7 + math.sin(a) * 1.76) for a in (math.pi * j / 9 for j in range(10))], 0.12, FIRON, n=5) for y in (-1.0, 0.6, 2.2)]
    F = Y - 2.6; [k.fin([(s * 4.1, F, 2.9), (s * 3.0, F - 0.1, 2.95), (s * 1.4, F - 0.1, 3.6), (0, F - 0.1, 4.6)], [0.75, 0.75, 0.8, 0.85], [0.6] * 4, GOBG, side=(0, 0, 1)) for s in (-1, 1)]
    for s in (-1, 1): k.fin([(s * 1.55, F - 0.15, 0), (s * 1.35, F - 0.15, 1.5), (s * 1.2, F - 0.15, 2.9)], [0.6] * 3, [0.5] * 3, GOBG); [k.ball(0.09, (s * (1.5 - 0.1 * i), F - 0.42, 0.4 + 0.7 * i), paint=FSTEEL, sub=1) for i in range(4)]
    k.box((3.0, 0.5, 0.55), (0, F - 0.15, 2.7), paint=GOBG); k.box((2.3, 0.2, 2.7), (0, F + 0.05, 0), paint=VOID); k.box((2.3, 2.2, 0.12), (0, F - 1.1, 0.12), rot=(-7, 0, 0), paint=FIRON); [k.box((2.3, 0.08, 0.06), (0, F - 0.3 - 0.36 * i, 0.32 - 0.045 * i), paint=GOBS) for i in range(6)]
    def lens(x, z, r, p): m = k.mark(); k.cyl(r, r, 0.14, (0, 0, 0), n=14, paint=p); k.tube([(math.cos(t) * r, math.sin(t) * r, 0.06) for t in (i / 14 * math.tau for i in range(15))], r * 0.22, FSTEEL, n=6, cap=False); k.group(m, rot=(90, 0, 0)); k.group(m, loc=(x, F - 0.42, z))
    lens(2.25, 2.25, 0.5, PURPLEG); lens(0, 3.65, 0.36, VBLUE); k.box((0.9, 0.1, 1.2), (2.5, F, 0.2), paint=VOID); [k.box((0.18, 0.2, 1.3), (2.5 + s * 0.5, F - 0.05, 0.1), paint=GOBG) for s in (-1, 1)]; [k.box((1.0, 0.3, 0.14), (2.5, F - 0.25 - 0.28 * i, 0.3 - 0.13 * i), paint=GOBG) for i in range(3)]
    k.lathe([(0.6, 3.6), (0.55, 4.8), (0.75, 5.3), (1.25, 6.3), (1.15, 6.5), (0.9, 6.3)], (-0.7, Y + 0.6, 0), 11, GOBS); k.tube(spline([(1.2, Y + 0.4, 3.8), (1.2, Y + 0.4, 4.7), (1.5, Y + 0.3, 5.2), (1.6, Y + 0.3, 5.9)], 3), 0.45, P('#5e4038', '#7c5a4e', 0.7, 0.3), n=9); k.ring(0.56, 5.8, 0.3, (1.6, Y + 0.3), n=11, paint=FIRON); [k.ring(q, z, 0.2, (-0.7, Y + 0.6), n=12, paint=GOBG) for q, z in ((0.64, 4.2), (0.78, 5.2))]
    m = k.mark(); k.cyl(0.7, 0.7, 0.34, (0, 0, 0), n=10, paint=FSTEEL); [k.box((0.34, 0.3, 0.34), (math.cos(a) * 0.76, math.sin(a) * 0.76, 0), rot=(0, 0, math.degrees(a)), paint=FSTEEL) for a in (i / 7 * math.tau for i in range(7))]; k.cyl(0.24, 0.24, 0.5, (0, 0, 0), n=6, paint=GOBG); k.group(m, rot=(64, 0, 24)); k.group(m, loc=(-2.0, Y - 1.2, 4.2)); k.tube([(-2.2, Y + 0.4, 3.8), (-3.4, Y + 0.2, 5.1)], [0.5, 0.42], FIRON, n=6)
    for s, c in ((1, REDCLOTH), (-1, REDCLOTH)): x = s * 5.4; k.fin([(x - 0.9, F, 1.7), (x, F - 0.1, 1.45), (x + 0.9, F, 1.8)], [1.4] * 3, [0.07] * 3, c, side=(0, 1, -0.2)); [k.cyl(0.07, 0.07, 1.7, (x + a * 0.85, F + b * 0.55, 0), n=5, paint=TIMBER) for a in (-1, 1) for b in (-1, 1)]
    for x, y in ((4.4, -2.6), (4.9, -2.4), (4.7, -2.9), (-4.6, -2.5), (-4.1, -2.8)): k.ball(0.3, (x, y, 0.28), paint=P('#a01c18', '#c4322a', 0.8, 0.15), sub=2); k.tube([(x, y, 0.55), (x + 0.1, y, 0.75)], 0.05, ROPE, n=4)
    k.fire(-3.0, -3.6, 0.7); return k

def nidavelir():
    """Nidavelir: the iron dwarves' work under a black snow-streaked mountain: a tall ribbed iron tower, drum forges with blue light at
    their doors, a great broken blade of a bastion."""
    k = North('lm_nidavelir', 316, NIDA); st = k.st
    for x, y, r, h in ((-0.4, 6.0, 3.4, 7.4), (-3.8, 5.4, 2.4, 4.6), (3.0, 6.4, 2.5, 5.2), (-6.6, 3.6, 1.6, 2.6), (7.2, 4.4, 1.6, 2.4)): k.crag(x, y, r, h, NROCK)
    k.snowcap([(-0.6, 5.2, 6.6, 0.9), (-3.8, 4.6, 4.0, 0.8), (2.8, 5.6, 4.6, 0.8), (-2.0, 3.8, 2.6, 0.7), (1.6, 4.0, 3.0, 0.6)], 0.5)
    k.lathe([(1.5, 0), (1.2, 0.8), (1.1, 5.4), (1.35, 5.9), (1.4, 6.8), (1.2, 7.0)], (5.2, 3.0, 0), 12, st.tones[0]); [k.tube([(5.2 + math.cos(a) * 1.26, 3.0 + math.sin(a) * 1.26, 0.6), (5.2 + math.cos(a) * 1.16, 3.0 + math.sin(a) * 1.16, 5.6)], 0.13, st.trim, n=5) for a in (i / 10 * math.tau for i in range(10))]; [k.ring(q, z, 0.24, (5.2, 3.0), n=14) for q, z in ((1.25, 1.0), (1.2, 3.2), (1.42, 5.7), (1.46, 6.6))]; k.box((0.5, 0.1, 1.2), (5.2, 1.78, 3.6), paint=VBLUE)
    def drumforge(x, y, r, t):
        m = k.mark(); k.cyl(r * 1.05, r, 1.7, (0, 0, 0), n=12, paint=st.tones[1]); [k.box((0.4, 0.4, 1.9), (math.cos(a) * r, math.sin(a) * r, 0), rot=(0, 0, math.degrees(a)), paint=st.trim) for a in (i / 8 * math.tau + 0.39 for i in range(8))]; k.ring(r * 1.12, 1.6, 0.4, n=14); k.lathe([(r * 1.0, 2.0), (r * 0.7, 2.5), (r * 0.35, 2.7), (r * 0.35, 3.1)], (0, 0, 0), 12, st.foot); k.prism([(-0.55, 0), (0.55, 0), (0.55, 1.0), (0, 1.4), (-0.55, 1.0)], -r * 1.16, -r * 0.6, VBLUE); [k.box((0.24, 0.5, 1.6), (s * 0.72, -r * 1.05, 0), paint=st.trim) for s in (-1, 1)]; k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    drumforge(-4.8, 0.4, 1.7, 20); drumforge(1.4, 1.0, 1.5, -8)
    k.fin([(-1.8, 2.4, 0), (-1.8, 2.3, 2.6), (-1.9, 2.3, 5.2)], [1.9, 2.1, 1.5], [0.9, 0.9, 0.7], st.tones[0]); [k.fin([(-1.8, 1.85, z), (-1.8, 1.85, z + 0.3)], [2.2, 2.2], [0.24, 0.24], st.trim) for z in (0.8, 2.4, 4.0)]; k.box((0.4, 0.1, 0.9), (-1.8, 1.72, 3.0), paint=VBLUE)
    for x, y in ((-1.8, -1.8), (3.6, -1.6)): k.box((1.1, 0.7, 0.5), (x, y, 0), paint=st.foot); k.box((1.5, 0.6, 0.35), (x, y, 0.5), paint=FSTEEL, taper=0.92)
    k.brazier(0.2, -2.6, 0.7, 0, VBLUE, BLUEF2, FIRON); k.crate(5.0, -0.4, 0.8, 16); k.path([(0.2, -5.2), (0.0, -3.6), (0.8, -1.2)], 1.6); return k

ALL = { 'warsong': warsong, 'airstrip': airstrip, 'pumpstation': pumpstation, 'taunka': taunka, 'tuskarr': tuskarr, 'utgarde': utgarde, 'skorn': skorn, 'brunnhildar': lambda: skorn('lm_vrykul_snow', True, 308), 'wolvar': wolvar, 'grizzlemaw': grizzlemaw, 'silverbrook': silverbrook, 'heartsblood': heartsblood, 'ragefang': ragefang, 'gorloc': gorloc, 'siegeworks': siegeworks, 'nidavelir': nidavelir }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
