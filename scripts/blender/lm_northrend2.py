# The rest of Northrend's landmarks from WoW's own pictures (Steve 2026-12-24, batch 7): the dragons' shrines, the Scourge's works, the
# titans' halls, Zul'Drak's towers and the Crystalsong. The peoples' places are in lm_northrend.py, whose kit this stands on.
#
#   python scripts/blender/lm_northrend2.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_northrend
from lm_northrend import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
VICE = Paint('#7a80b0', top='#b0b8dc', dark=0.55, blotch=0.3, var='#6a70a2'); ICEL = Paint('#8cb8d8', top='#c8e0f0', dark=0.7, blotch=0.15, glow=('#4c88b8', 0.1)); ICEDK = Paint('#3a6e90', top='#6aa0bc', dark=0.6, blotch=0.3, var='#326280'); RUNEB = Paint('#58b0f8', dark=1.0, glow=('#3488e8', 0.32)); RUNEV = Paint('#a878f0', dark=1.0, glow=('#8048e0', 0.3))
NEXUS = Stone('#4c5a8c', '#424e7c', '#58669a', '#7c8cc0', '#38426a', '#242c4c'); WYRM = Stone('#8a9a98', '#7a8a8a', '#9aaaa6', '#aebab4', '#64726f', '#404a4a'); WGOLD = P('#a8842c', '#ccaa4c', 0.72, 0.25, var='#947224'); SAR = Stone('#26343a', '#202c32', '#2e3e46', '#3e5058', '#1a2428', '#101618'); SARE = P('#4a5e66', '#6a8088', 0.65, 0.25); SOULB = Paint('#48c0e8', dark=1.0, glow=('#28a0d8', 0.32)); NAXX = Stone('#3a3a34', '#32322c', '#44443c', '#56564a', '#2a2a26', '#1a1a18'); NAXG = Paint('#7ad838', dark=1.0, glow=('#58c020', 0.32))
BONEW = P('#a8a690', '#c8c6b0', 0.62, 0.25, var='#96947e'); SHADEF = P('#2c5030', '#40703e', 0.55, 0.4, var='#24442a'); IVYT = P('#4a4a30', '#62623e', 0.6, 0.4); RUBYL = P('#7a2418', '#a83c22', 0.6, 0.35, var='#a06a20'); RUBYG = P('#2e4228', '#42583a', 0.6, 0.35); OBSID = Paint('#26262c', top='#3a3a42', dark=0.5, blotch=0.4, var='#1e1e24'); MAGMA = Paint('#e85a18', top='#ffa040', dark=0.7, blotch=0.4, glow=('#d84808', 0.28)); BSAND = Paint('#a8945c', top='#bca86e', dark=0.85, blotch=0.2, smooth=True); BRONZE = P('#96702c', '#bc9444', 0.7, 0.25, var='#805e22')
TITAN = Stone('#68685f', '#5c5c54', '#76766c', '#8a887a', '#4a4a44', '#2e2e2a'); TDARK = Stone('#46484c', '#3c3e42', '#525458', '#66686a', '#303234', '#1c1e20'); TGOLD = P('#8a6830', '#b08a48', 0.66, 0.35, var='#745626'); TDOME = P('#4e463c', '#6a5e4e', 0.66, 0.35, var='#443c34'); TBRONZE = Roof('#7a5a34', '#6a4c2a', '#8a6a3e'); TITB = Paint('#68c8f0', dark=1.0, glow=('#38a8e0', 0.32)); TITG = Paint('#8ce890', dark=1.0, glow=('#50c860', 0.28))
ZULD = Stone('#7a7480', '#6c6672', '#88828e', '#96909a', '#5a5460', '#3a3640'); ZROOF = Roof('#5a5460', '#4c4652', '#3e3a44'); DEADSN = Paint('#c0c6d0', top='#dce2ea', dark=0.82, blotch=0.1, smooth=True); PILL = Paint('#6e6a62', top='#8c887e', dark=0.5, blotch=0.3, var='#605c54'); PILLB = Paint('#6e5038', top='#8e6c4e', dark=0.5, blotch=0.3, var='#60442e'); MOSSY = P('#4a6a24', '#668c34', 0.65, 0.4, var='#3e5a1e')
CTREE = Paint('#8c84c0', top='#c4bce8', dark=0.72, blotch=0.15, glow=('#6c60b0', 0.12)); CLEAF = Paint('#a89cd8', top='#dcd4f8', dark=0.72, blotch=0.2, glow=('#7c6cc8', 0.16), var='#9488cc'); CGLOW = Paint('#c8d8f8', dark=1.0, glow=('#90a8f0', 0.28)); OLIVEF = P('#5c5c28', '#7c7a38', 0.58, 0.4, var='#4c4e22'); BARKB = P('#5a4030', '#765642', 0.62, 0.35, var='#4c3426'); SILV = Stone('#9088a0', '#827a94', '#9e96ae', '#b0a8bc', '#6a627a', '#464056'); SROOF = Paint('#5a6488', top='#7480a4', dark=0.65, blotch=0.2); SGOLD = P('#a8883c', '#ccac5c', 0.75, 0.2); SBLUE = P('#24408c', '#3658ac', 0.75, 0.2); SRED = P('#8c1c24', '#ac3038', 0.75, 0.2)
CANVASB = P('#767ca4', '#9298bc', 0.72, 0.25, var='#686e96'); CROCK = Paint('#8a8478', top='#a8a294', dark=0.55, blotch=0.3, var='#7c766a')

class North2(North):
    def icicles(self, a, b, n, h=1.0, paint=ICEL):
        for i in range(n): t = (i + 0.5) / n; p = [a[j] + (b[j] - a[j]) * t for j in range(3)]; q = h * self.r.uniform(0.5, 1.2); self.lathe([(0.02, -q), (0.09 + 0.05 * q, 0.05)], tuple(p), 5, paint)
    def shard(self, x, y, h, r, lean=(0, 0), paint=ICEL, n=6):
        """One tall split shard of ice or crystal."""
        self.fin([(x, y, -0.1), (x + lean[0] * 0.5, y + lean[1] * 0.5, h * 0.6), (x + lean[0], y + lean[1], h)], [r * 1.9, r * 1.6, 0.04], [r * 1.5, r * 1.2, 0.04], paint, sharp=True)
    def spine(self, pts, r=0.5, ribs=(2, 9), rib=2.2, spikes=True, paint=BONEW):
        """A dead dragon's back: knuckled bones, spines along the top, ribs curving down to the ground."""
        q = spline(pts, 5); N = len(q)
        for i in range(0, N, 2):
            t = i / (N - 1); s = r * (0.35 + 0.75 * math.sin(math.pi * min(1, 0.18 + t * 0.7))); self.ball(s, q[i], scale=(1.15, 1.15, 0.9), paint=paint, sub=1)
            if spikes: self.spike((q[i][0], q[i][1], q[i][2] + s * 0.4), (0, 0.15, 1), s * 1.9, s * 0.42, paint)
        for i in range(0, N, 2):
            if not ribs[0] * 2 <= i < ribs[1] * 2 or i >= N - 1: continue
            a, b = Vector(q[i]), Vector(q[min(N - 1, i + 1)]); d = (b - a); d.z = 0; d.normalize(); w = Vector((-d.y, d.x, 0)); L = rib * (0.6 + 0.4 * math.sin(math.pi * (i / 2 - ribs[0]) / max(1, ribs[1] - ribs[0])))
            for s in (-1, 1): self.rib([a, a + w * s * L * 0.7 + Vector((0, 0, 0.1)), a + w * s * L + Vector((0, 0, -a.z * 0.5)), a + w * s * L * 0.8 + Vector((0, 0, -a.z))], r * 0.36, paint, 5)
    def dskull(self, x, y, z, s, t=0, horns=4, paint=BONEW):
        """A dragon's skull, long-snouted, jaw on the ground, horns swept back; at t 0 it looks at us."""
        m = self.mark(); self.ball(0.8, (0, 0.1, 0.95), scale=(1.05, 1.1, 0.8), paint=paint, sub=2); self.fin([(0, 0, 0.95), (0, -1.2, 0.8), (0, -2.3, 0.62)], [1.2, 0.85, 0.55], [0.8, 0.55, 0.4], paint, side=(1, 0, 0)); self.fin([(0, 0.2, 0.25), (0, -1.1, 0.16), (0, -2.1, 0.16)], [1.0, 0.7, 0.4], [0.26, 0.22, 0.18], paint, side=(1, 0, 0))
        for a in (-1, 1):
            self.ball(0.27, (a * 0.5, -0.45, 1.05), scale=(0.7, 1.1, 0.8), paint=VOID, sub=1); self.ball(0.1, (a * 0.15, -2.3, 0.74), paint=VOID, sub=1); [self.spike((a * 0.3, -2.1 + 0.42 * i, 0.55), (0, 0, -1), 0.34, 0.08, paint) for i in range(4)]
            for i in range(horns // 2): self.rib([(a * (0.5 + 0.1 * i), 0.4, 1.3 - 0.45 * i), (a * (1.0 + 0.35 * i), 1.2, 1.8 - 0.5 * i), (a * (1.1 + 0.6 * i), 2.3, 2.5 - 0.7 * i)], 0.26 - 0.05 * i, paint, 6)
        self.group(m, scale=s, rot=(0, 0, t)); self.group(m, loc=(x, y, z))
    def cliffs(self, r, y, a0, a1, n, h, paint, rr=2.0):
        for i in range(n): a = math.radians(a0 + (a1 - a0) * i / (n - 1)); q = 0.8 + 0.4 * ((i * 0.618) % 1); self.crag(math.cos(a) * r, y + math.sin(a) * r * 0.86, rr * q, h * (0.55 + 0.55 * max(0, math.sin(a))) * q, paint)
    def rays(self, x, y, z0, z1, r, paint=RUNEB): self.lathe([(r * 1.4, z0), (r * 0.7, z0 + (z1 - z0) * 0.3), (r * 0.55, z0 + (z1 - z0) * 0.7), (0.02, z1)], (x, y, 0), 8, paint)
    # ---- saronite ----
    def ribspire(self, x, y, r, h, paint=None, fins=6, eye=True, tilt=(0, 0)):
        """A saronite tower: a ribbed flask of black iron, plates curling out up its length, a blade for a head."""
        st = SAR; X = lambda z: (x + tilt[0] * z / h, y + tilt[1] * z / h); q = [(1.15, 0), (0.9, 0.12), (0.78, 0.36), (0.86, 0.5), (0.62, 0.66)]
        for (a, b), (c, d) in zip(q, q[1:]): self.tube([(*X(b * h), b * h), (*X(d * h), d * h)], [r * a, r * c], st.tones[1], n=8)
        for z, a in ((0.12, 0.98), (0.36, 0.86), (0.5, 0.95)): self.ring(r * a, z * h, 0.2 * r + 0.08, X(z * h), n=8, paint=SARE)
        for i in range(fins): t = i / fins * math.tau + math.pi / fins; c, s = math.cos(t), math.sin(t); self.fin([(X(0.48 * h)[0] + c * r * 0.7, X(0.48 * h)[1] + s * r * 0.7, h * 0.46), (X(0.6 * h)[0] + c * r * 1.15, X(0.6 * h)[1] + s * r * 1.15, h * 0.64), (X(0.8 * h)[0] + c * r * 0.8, X(0.8 * h)[1] + s * r * 0.8, h * 0.86)], [r * 0.5, r * 0.42, 0.03], [r * 0.22, r * 0.2, 0.03], st.trim, side=(-s, c, 0))
        self.fin([(*X(0.64 * h), h * 0.64), (*X(0.82 * h), h * 0.82), (*X(h), h)], [r * 1.1, r * 0.5, 0.03], [r * 0.9, r * 0.4, 0.03], st.tones[0], sharp=True)
        if eye: self.box((r * 0.34, 0.12, h * 0.1), (x, y - r * 0.86, h * 0.24), paint=SOULB)
    def blade(self, x, y, z, h, lean, w=0.7, paint=None): self.fin([(x, y, z), (x + lean * 0.25, y, z + h * 0.45), (x + lean, y - 0.1, z + h)], [w, w * 0.85, 0.03], [w * 0.55, w * 0.4, 0.03], paint or SAR.trim, sharp=True)
    def ironwall(self, a, b, h=2.2):
        """The Lich King's wall between towers: a ribbed iron face, a lipped walk, leaning spines."""
        L = math.dist(a, b); m = self.mark(); self.box((L, 0.9, h), (0, 0, 0), paint=SAR.tones[1], taper=0.96); self.box((L, 1.3, 0.3), (0, 0, h), paint=SAR.trim); self.box((L, 1.2, 0.35), (0, 0, 0), paint=SAR.foot); n = max(2, round(L / 0.9))
        for i in range(n): u = -L / 2 + L * (i + 0.5) / n; self.fin([(u, -0.5, 0.2), (u, -0.75, h * 0.6), (u, -0.6, h + 0.2)], [0.3, 0.26, 0.3], [0.3, 0.24, 0.3], SARE if i % 2 else SAR.trim); self.spike((u, -0.45, h + 0.25), (0.1, -0.12, 1), 0.9 if i % 2 else 1.4, 0.13, SARE)
        self.group(m, rot=(0, 0, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))); self.group(m, loc=((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0))
    def irongate(self, y, w, h, glow=SOULB):
        """A pointed iron door between two bladed shoulders."""
        self.prism([(-w * 0.95, 0), (w * 0.95, 0), (w * 0.8, h * 0.8), (0, h * 1.3), (-w * 0.8, h * 0.8)], y, y + 1.6, SAR.tones[0]); self.prism([(-w * 0.5, 0), (w * 0.5, 0), (w * 0.5, h * 0.62), (0, h), (-w * 0.5, h * 0.62)], y - 0.1, y + 0.3, VOID)
        for i in range(-3, 4): self.box((0.11, 0.14, h * (0.9 - 0.12 * abs(i))), (i * w * 0.14, y - 0.16, 0), paint=SARE)
        for s in (-1, 1): self.fin([(s * w * 0.62, y - 0.3, 0), (s * w * 0.66, y - 0.35, h * 0.62), (0, y - 0.3, h * 1.14)], [w * 0.22] * 3, [0.4] * 3, SAR.trim); self.fin([(s * w * 0.95, y - 0.1, 0), (s * w * 1.02, y - 0.2, h * 0.8), (s * w * 1.35, y - 0.2, h * 1.5)], [w * 0.34, w * 0.3, 0.03], [0.7, 0.6, 0.03], SARE)
        self.ball(w * 0.12, (0, y - 0.4, h * 1.14), paint=glow, sub=1)
    def hoop(self, r, z, w=0.08, at=(0, 0), n=24, paint=None): self.tube([(at[0] + math.cos(a) * r, at[1] + math.sin(a) * r, z) for a in (i / n * math.tau for i in range(n + 1))], w, paint or TGOLD, n=5, cap=False)
    # ---- the titans ----
    def tcol(self, x, y, z, h, r=0.34, st=TITAN): self.cyl(r * 0.92, r * 0.8, h, (x, y, z), n=8, paint=st.tones[2]); self.box((r * 2.4, r * 2.4, h * 0.09), (x, y, z), paint=TGOLD); self.box((r * 2.5, r * 2.5, h * 0.12), (x, y, z + h * 0.9), paint=TGOLD); self.cyl(r * 1.05, r * 1.05, h * 0.05, (x, y, z + h * 0.5), n=8, paint=TGOLD)
    def rotunda(self, x, y, r, z0, z1, n=8, dome=True, st=TITAN, glow=TITB, drum=True, d=0.55):
        """A titan round hall: gold-banded drum, columns, lit doorways between, a shallow bronze dome."""
        h = z1 - z0; self.lathe([(r * 1.12, z0), (r * 1.12, z0 + h * 0.08), (r * 0.86, z0 + h * 0.1), (r * 0.86, z1 - h * 0.1), (r * 1.1, z1 - h * 0.06), (r * 1.14, z1)], (x, y, 0), 16, st.tones[0]); self.ring(r * 1.12, z1 - h * 0.1, 0.13, (x, y), n=16, paint=TGOLD); self.ring(r * 1.11, z0 + h * 0.06, 0.12, (x, y), n=16, paint=TGOLD)
        for i in range(n): a = -math.pi / 2 + (i + 0.5) / n * math.tau; self.tcol(x + math.cos(a) * r * 0.98, y + math.sin(a) * r * 0.98, z0 + h * 0.06, h * 0.84, min(0.34, r * 0.13), st)
        for i in range(n):
            a = -math.pi / 2 + i / n * math.tau
            if math.sin(a) > 0.3: continue
            m = self.mark(); w = r * (0.2 if i == 0 else 0.13); self.prism([(-w * 1.35, 0), (w * 1.35, 0), (w * 1.35, h * 0.46), (0, h * 0.7), (-w * 1.35, h * 0.46)], -0.04, 0.3, st.trim); self.prism([(-w, 0), (w, 0), (w, h * 0.42), (0, h * 0.6), (-w, h * 0.42)], -0.1, 0.3, glow if i else VOID); self.group(m, rot=(0, 0, math.degrees(a) + 90)); self.group(m, loc=(x + math.cos(a) * r * 0.88, y + math.sin(a) * r * 0.88, z0 + h * 0.1))
        if dome: self.lathe([(r * 1.04, 0), (r * 0.98, r * d * 0.45), (r * 0.7, r * d * 0.82), (r * 0.3, r * d), (r * 0.12, r * d * 1.02), (r * 0.1, r * d * 1.3), (0.02, r * d * 1.34)], (x, y, z1), 16, TDOME); [self.fin([(x + math.cos(a) * r * 1.02, y + math.sin(a) * r * 1.02, z1 + 0.05), (x + math.cos(a) * r * 0.72, y + math.sin(a) * r * 0.72, z1 + r * d * 0.84), (x + math.cos(a) * r * 0.2, y + math.sin(a) * r * 0.2, z1 + r * d * 1.04)], [0.18] * 3, [0.14] * 3, TGOLD, side=(-math.sin(a), math.cos(a), 0)) for a in (i / 8 * math.tau + 0.39 for i in range(8))]
    def plinth(self, r, steps=3, rise=0.26, y=0, st=TITAN):
        for i in range(steps): self.cyl(r - 0.55 * i, r - 0.55 * i - 0.05, rise, (0, y, rise * i), n=20, paint=st.foot if i % 2 else st.tones[1])
        self.hoop(r - 0.55 * (steps - 1) - 0.05, rise * steps - 0.02, 0.07, (0, y)); return rise * steps
    def tlamp(self, x, y, h=1.5, glow=TITB, st=TITAN): self.box((0.6, 0.6, h * 0.3), (x, y, 0), paint=st.foot); self.cyl(0.18, 0.14, h * 0.7, (x, y, h * 0.3), n=6, paint=st.tones[2]); self.box((0.5, 0.5, 0.14), (x, y, h), paint=TGOLD); self.ball(0.26, (x, y, h + 0.36), paint=glow, sub=1)
    # ---- Zul'Drak ----
    def pagoda(self, x, y, r, h, tiers=3, st=ZULD):
        """A troll tower in rings, each ring lipped and toothed, narrower than the last."""
        for i in range(tiers):
            q = r * (1 - 0.2 * i); z = h * i / tiers; H = h / tiers; self.lathe([(q, z), (q * 0.86, z + H * 0.16), (q * 0.82, z + H * 0.72), (q * 1.02, z + H * 0.84), (q * 1.02, z + H)], (x, y, 0), 10, st.tones[i % 3]); [self.box((q * 0.3, q * 0.26, H * 0.2), (x + math.cos(a) * q * 0.96, y + math.sin(a) * q * 0.96, z + H * 0.98), rot=(0, 0, math.degrees(a) + 90), paint=st.trim) for a in (j / 8 * math.tau for j in range(8))]; self.box((q * 0.34, 0.1, H * 0.4), (x, y - q * 0.84, z + H * 0.24), paint=VOID)
        q = r * (1 - 0.2 * tiers); self.lathe([(q * 1.15, h), (q * 0.7, h + q * 0.7), (0.05, h + q * 1.3)], (x, y, 0), 10, st.foot)
    def redflag(self, x, y, h=3.0, z=0): self.cyl(0.07, 0.05, h, (x, y, z), n=5, paint=TIMBER_D); self.fin([(x, y - 0.03, z + h * 0.96), (x + 0.4, y - 0.05, z + h * 0.7), (x + 0.2, y - 0.05, z + h * 0.3)], [0.5, 0.6, 0.3], [0.05] * 3, REDCLOTH)

def icearch(name='lm_coldarra_arch', seed=320, ruin=True):
    """Coldarra: a canyon of frosted violet rock, a natural arch across it hung with icicles, ice standing in splinters below, a
    broken Highborne tower behind."""
    k = North2(name, seed)
    for s in (-1, 1): [k.crag(s * x, y, r, h, VICE) for x, y, r, h in ((4.0, 1.2, 1.9, 5.4), (4.8, 3.6, 1.8, 6.6), (5.4, -0.8, 1.2, 3.0), (3.0, 4.6, 1.6, 4.8 if ruin else 7.4))]; k.snowcap([(s * 4.0, 1.0, 5.0, 0.8), (s * 5.3, -0.9, 2.8, 0.55), (s * 3.9, -1.0, 0, 0.9)], 0.45)
    k.tube(spline([(-4.6, 1.4, 3.4), (-3.0, 1.2, 5.0), (0.2, 1.2, 5.7), (3.0, 1.2, 5.1), (4.6, 1.4, 3.4)], 4), [1.5, 1.35, 1.1, 0.95, 0.85, 0.8, 0.8, 0.8, 0.8, 0.85, 0.95, 1.1, 1.3, 1.4, 1.5, 1.6, 1.6][:len(spline([(-4.6, 1.4, 3.4), (-3.0, 1.2, 5.0), (0.2, 1.2, 5.7), (3.0, 1.2, 5.1), (4.6, 1.4, 3.4)], 4))], VICE, n=8)
    k.icicles((-3.4, 0.9, 4.3), (0, 0.7, 5.0), 9, 1.4); k.icicles((0, 0.7, 5.0), (3.4, 0.9, 4.3), 9, 1.4); k.icicles((-4.6, 0.0, 3.0), (-3.6, -0.1, 3.4), 4, 1.0); k.icicles((3.6, -0.1, 3.4), (4.6, 0.0, 3.0), 4, 1.0); k.snowcap([(-1.6, 1.2, 6.0, 0.7), (0.4, 1.2, 6.3, 0.8), (2.2, 1.2, 5.9, 0.6)], 0.4)
    if ruin: k.lathe([(1.5, 0), (1.2, 0.6), (1.1, 5.0), (1.5, 5.6), (1.45, 6.6)], (0.2, 5.4, 0), 10, NEXUS.tones[2], wob=lambda i, a, z: (a, z - (1.4 if i in (6, 7, 8) and z > 5 else 0))); [k.ring(q, z, 0.22, (0.2, 5.4), n=10, paint=WGOLD) for q, z in ((1.2, 0.8), (1.16, 4.6))]; k.prism([(-0.2, 1.0), (0.6, 1.0), (0.6, 2.2), (0.2, 2.8), (-0.2, 2.2)], 4.15, 4.6, RUNEV)
    else: k.cluster(0.2, 5.2, 0, 3.2, FROSTY, 9, 0.6)
    [k.shard(x, y, h, r, (l, 0.1)) for x, y, h, r, l in ((-2.6, -1.4, 2.2, 0.3, -0.5), (-2.0, -1.0, 1.5, 0.24, 0.3), (2.8, -1.6, 1.9, 0.28, 0.5), (2.2, -1.1, 1.2, 0.2, -0.2), (-5.2, -2.6, 1.6, 0.26, -0.4), (5.0, -2.8, 1.4, 0.24, 0.4))]; k.flowpool(0, -1.6, 1.7, 2.6, 3, Paint('#6a94b8', top='#90b4d0', dark=0.9, blotch=0.15), DRIFT); return k

def nexus():
    """The Nexus: a deep-blue keep of the blue dragons split by the arcane, standing over a pit of light; platforms and rune rings
    float about a column of it, ice crowding its feet."""
    k = North2('lm_nexus_column', 321, NEXUS); st = k.st; Y = 1.6
    k.cyl(4.4, 4.0, 0.6, (0, Y, 0), n=16, paint=st.foot); k.ring(4.2, 0.6, 0.3, (0, Y), n=18); k.lathe([(2.6, 0.6), (2.0, 1.2), (1.8, 2.8), (2.3, 3.3)], (0, Y, 0), 12, st.tones[0]); [k.tcol(math.cos(a) * 2.2, Y + math.sin(a) * 2.2, 0.6, 2.7, 0.3, NEXUS) for a in (i / 8 * math.tau + 0.39 for i in range(8))]; k.prism([(-0.6, 0.6), (0.6, 0.6), (0.6, 1.8), (0, 2.5), (-0.6, 1.8)], Y - 2.3, Y - 1.6, RUNEB); k.rays(0, Y, 3.2, 12.6, 0.85, RUNEB)
    for z, r, t, w in ((4.8, 3.0, 8, 0.34), (7.0, 2.4, -10, 0.3), (9.2, 1.8, 12, 0.26)):
        m = k.mark(); k.tube([(math.cos(a) * r, math.sin(a) * r, 0) for a in (i / 20 * math.tau for i in range(21))], w, st.trim, n=6, cap=False)
        for i in range(6): a = i / 6 * math.tau; k.fin([(math.cos(a) * r, math.sin(a) * r, -0.7), (math.cos(a) * (r + 0.2), math.sin(a) * (r + 0.2), 0), (math.cos(a) * r, math.sin(a) * r, 0.9)], [0.1, 0.6, 0.04], [0.1, 0.36, 0.04], st.tones[1]); k.ball(0.17, (math.cos(a) * (r + 0.35), math.sin(a) * (r + 0.35), 0), paint=RUNEV, sub=1)
        k.group(m, rot=(t, t / 2, z * 20)); k.group(m, loc=(0, Y, z))
    for s in (-1, 1): k.floater(s * 4.2, Y + 0.6, 5.4 + s * 0.6, 1.2, VICE); k.cluster(s * 4.2, Y + 0.6, 5.6 + s * 0.6, 1.0, FROSTY, 4, 0.4); [k.shard(s * x, y, h, r, (s * l, 0.2)) for x, y, h, r, l in ((4.8, 0.0, 4.2, 0.6, 1.0), (5.6, 2.4, 5.4, 0.7, 1.2), (4.0, 5.2, 5.6, 0.7, 0.8), (5.6, -1.8, 2.4, 0.42, 0.7), (3.6, -2.4, 1.6, 0.3, 0.5))]
    k.stair(0, -3.0, 2.0, 4, 0.15, 0.4); k.snowcap([(-3.2, -2.6, 0, 1.0), (3.0, -3.4, 0, 1.1), (6.8, 0.4, 0, 1.0), (-6.8, 0.6, 0, 1.0)]); return k

def enkilah():
    """En'kilah: a curved wall of pale stone between horned towers, pointed blue arches along it, a ribbed necropolis ring hung on
    great claws in the air above."""
    ST = Stone('#6c7a7c', '#606c6e', '#7a888a', '#8c9a98', '#505c5e', '#30383a'); k = North2('lm_enkilah_wall', 322, ST); st = k.st; P2 = k.arcrow(0, -4.4, 8.4, 24, 156, 5)
    for a, b in zip(P2, P2[1:]):
        L = math.dist(a, b); m = k.mark(); k.box((L, 0.9, 2.8), (0, 0, 0), paint=st.tones[0]); k.box((L, 1.2, 0.3), (0, 0, 2.7), paint=st.trim); [k.fin([(u, 0, 2.9), (u, -0.1, 3.7)], [0.5, 0.05], [0.4, 0.05], st.trim) for u in (-L * 0.32, 0, L * 0.32)]; k.prism([(-0.75, 0), (0.75, 0), (0.7, 1.3), (0, 2.2), (-0.7, 1.3)], 0.4, 0.62, VBLUE if abs(a[0] + b[0]) > 1 else VOID); [k.fin([(s * 0.85, 0.52, 0), (s * 0.8, 0.55, 1.4), (0, 0.55, 2.45)], [0.24] * 3, [0.3] * 3, st.trim) for s in (-1, 1)]; k.group(m, rot=(0, 0, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))); k.group(m, loc=((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0))
    for x, y in P2: k.lathe([(0.95, 0), (0.62, 0.7), (0.52, 3.2), (0.95, 4.0), (0.8, 4.3)], (x, y, 0), 8, st.tones[2]); [k.rib([(x + s * 0.5, y - 0.1, 3.9), (x + s * 1.25, y - 0.3, 4.6), (x + s * 0.95, y - 0.4, 5.9)], 0.3, st.trim, 6) for s in (-1, 1)]; k.ball(0.24, (x, y - 0.75, 3.7), paint=NAXG, sub=1)
    m = k.mark(); R = 4.0
    for z, r in ((0, R), (1.0, R * 0.8), (-1.0, R * 0.62)): k.tube([(math.cos(a) * r, math.sin(a) * r * 0.8, z) for a in (i / 20 * math.tau for i in range(21))], 0.34 if z == 0 else 0.22, NAXX.tones[2], n=6, cap=False)
    for i in range(10): a = i / 10 * math.tau; c, s = math.cos(a), math.sin(a) * 0.8; k.tube([(c * R * 0.62, s * R * 0.62, -1.0), (c * R, s * R, 0), (c * R * 0.8, s * R * 0.8, 1.0), (c * 0.5, s * 0.5, 1.8)], 0.17, NAXX.trim, n=5); (k.rib([(c * R, s * R, 0.6), (c * R * 1.34, s * R * 1.34, -0.4), (c * R * 1.2, s * R * 1.2, -2.0), (c * R * 0.86, s * R * 0.86, -2.8)], 0.5, NAXX.trim, 6) if i % 2 == 0 else None)
    k.lathe([(0.1, -1.6), (1.6, -0.7), (2.0, 0.4), (0.6, 1.4)], (0, 0, 0), 8, NAXX.tones[0]); k.ball(0.7, (0, 0, -1.4), paint=NAXG, sub=1); k.group(m, rot=(-8, 0, 0)); k.group(m, loc=(0, 3.4, 9.2)); [k.shard(x, y, h, 0.3, (l, 0), OBSID) for x, y, h, l in ((-5.2, -2.8, 1.6, -0.3), (-4.4, -3.4, 1.0, 0.2), (4.8, -3.0, 1.5, 0.3), (5.6, -2.4, 1.0, -0.1))]; k.path([(0, -6.0), (0, -1.0), (0, 3.0)], 1.8); return k

def wyrmrest():
    """Wyrmrest Temple: tier on tier of pale columned rings narrowing skyward to a broad open crown, a gold-edged arch lit at the
    foot, broken arches and ice round its steps."""
    k = North2('lm_wyrmrest_tower', 323, WYRM); st = k.st; Y = 2.2
    for i, r in enumerate((5.2, 4.6, 4.1)): k.cyl(r, r - 0.08, 0.36, (0, Y, 0.36 * i), n=20, paint=st.foot if i % 2 else st.tones[1])
    z = 1.05
    for i, (r, h) in enumerate(((3.1, 2.7), (2.55, 2.4), (2.05, 2.1), (1.65, 1.9))):
        k.lathe([(r * 0.8, z), (r * 0.76, z + h * 0.86), (r * 1.08, z + h * 0.92), (r * 1.1, z + h)], (0, Y, 0), 16, st.tones[i % 3]); n = 10 if i < 2 else 8
        for j in range(n):
            a = -math.pi / 2 + (j + 0.5) / n * math.tau; c, s = math.cos(a), math.sin(a); k.cyl(0.2, 0.17, h * 0.88, (c * r * 0.98, Y + s * r * 0.98, z), n=6, paint=st.trim); b = a + math.pi / n; c2, s2 = math.cos(b), math.sin(b); (k.box((0.4, 0.12, h * 0.42), (c2 * r * 0.79, Y + s2 * r * 0.79, z + h * 0.2), rot=(0, 0, math.degrees(b) + 90), paint=RUNEB if j % 3 == 0 else VOID) if s2 < 0.3 and i else None)
            if i % 2 == 0: k.fin([(c * r * 1.05, Y + s * r * 1.05, z + h), (c * r * 1.24, Y + s * r * 1.24, z + h + 0.5), (c * r * 1.16, Y + s * r * 1.16, z + h + 1.1)], [0.36, 0.3, 0.03], [0.24, 0.2, 0.03], st.trim, side=(-s, c, 0))
        k.ring(r * 1.1, z + h, 0.22, (0, Y), n=18, paint=WGOLD if i % 2 else st.trim); k.icicles((-r * 0.8, Y - r * 0.76, z + h - 0.05), (r * 0.8, Y - r * 0.76, z + h - 0.05), 7, 0.6); z += h
    k.lathe([(1.5, 0), (2.5, 0.7), (2.6, 1.0), (2.2, 1.05)], (0, Y, z), 14, st.tones[2]); k.ring(2.6, z + 0.95, 0.24, (0, Y), n=16, paint=WGOLD); [k.fin([(math.cos(a) * 2.5, Y + math.sin(a) * 2.5, z + 0.9), (math.cos(a) * 3.0, Y + math.sin(a) * 3.0, z + 1.8), (math.cos(a) * 2.5, Y + math.sin(a) * 2.5, z + 3.0)], [0.6, 0.5, 0.03], [0.4, 0.3, 0.03], st.trim, side=(-math.sin(a), math.cos(a), 0)) for a in (i / 8 * math.tau + 0.39 for i in range(8))]; k.ball(0.55, (0, Y, z + 1.6), paint=RUNEB, sub=2)
    F = Y - 3.2; k.box((2.8, 1.2, 3.0), (0, F + 0.4, 1.0), paint=st.tones[1]); k.prism([(-0.8, 1.05), (0.8, 1.05), (0.8, 2.5), (0, 3.4), (-0.8, 2.5)], F - 0.3, F, LIGHTY); k.prism([(-0.5, 1.05), (0.5, 1.05), (0.5, 2.3), (0, 2.9), (-0.5, 2.3)], F - 0.36, F, VOID); [k.fin([(s * 0.95, F - 0.32, 1.05), (s * 0.95, F - 0.32, 2.6), (0, F - 0.32, 3.7)], [0.26] * 3, [0.3] * 3, WGOLD) for s in (-1, 1)]; k.stair(0, F - 1.6, 2.6, 6, 0.17, 0.42)
    for s in (-1, 1): k.cyl(0.42, 0.36, 2.6, (s * 5.2, -2.4, 0), n=8, paint=st.tones[2]); k.fin([(s * 5.2, -2.4, 2.4), (s * 4.6, -2.4, 3.5), (s * 3.6, -2.5, 3.9)], [0.7, 0.6, 0.5], [0.6] * 3, st.trim); [k.shard(s * x, y, h, 0.34, (s * 0.4, 0.1)) for x, y, h in ((6.4, 0.4, 2.2), (6.8, -1.0, 1.4), (4.4, -3.6, 1.1))]
    k.snowcap([(-3.6, Y - 2.6, 0.7, 0.8), (3.7, Y - 2.4, 0.7, 0.8), (-6.6, 3.0, 0, 1.3), (6.6, 3.2, 0, 1.3), (-2.4, -4.4, 0, 0.9)]); return k

def galakrond():
    """Galakrond's Rest: the biggest dragon that ever was, dead on his belly in a hollow of dark earth and ice, back arched like a row
    of boulders, horns fanned from the skull, the forearms' bones sprawled, a squat tower of rock behind and tents small beside him."""
    k = North2('lm_galakrond_bones', 324); k.flowpool(0, 0.6, 8.0, 5.0, 4, Paint('#46505a', top='#5e6a74', dark=0.8, blotch=0.4), DRIFT)
    k.spine([(-8.0, -1.0, 0.4), (-6.6, 1.6, 1.8), (-3.4, 2.8, 3.0), (0.4, 2.4, 3.0), (3.4, 1.0, 2.2), (4.6, -0.8, 1.6)], 0.95, (3, 9), 2.5); k.dskull(4.4, -1.6, 0.1, 1.45, 8, 4)
    for i in range(7): a = math.radians(-10 + 28 * i); k.rib([(4.6 + math.cos(a) * 0.8, 0.2 + math.sin(a) * 0.3, 2.0), (4.6 + math.cos(a) * 2.4, 1.2, 2.6 + math.sin(a) * 1.8), (4.6 + math.cos(a) * 3.8, 2.4, 2.4 + math.sin(a) * 3.6)], 0.3, BONEW, 6)
    for pts in ([(1.6, 0.6, 2.0), (0.8, -2.0, 1.7), (1.8, -4.2, 0.3)], [(-5.6, 0.8, 1.6), (-5.4, -2.0, 1.4), (-3.6, -3.4, 0.3)]): k.tube(spline(pts, 3), 0.34, BONEW, n=7); [k.ball(0.55, p, paint=BONEW, sub=1) for p in pts]; [k.rib([pts[2], (pts[2][0] + q, pts[2][1] - 0.8, 0.5), (pts[2][0] + q * 1.6, pts[2][1] - 1.7, 0.0)], 0.2, BONEW) for q in (-0.7, 0, 0.7)]
    k.lathe([(3.0, 0), (2.2, 2.0), (2.4, 3.4), (1.9, 4.8), (1.4, 5.0)], (-5.0, 7.0, 0), 9, ICEDK, wob=lambda i, a, z: (a * (1 + 0.14 * math.sin(i * 2.1)), z)); k.snowcap([(-5.0, 7.0, 5.0, 1.2), (6.8, 5.0, 0, 1.6), (-8.0, -3.6, 0, 1.2), (7.6, -3.0, 0, 1.0), (0.4, 6.6, 0, 1.8)])
    for x, y, t in ((-1.6, -4.6, 10), (7.4, 1.2, -40)): k.canopy(x, y, 1.6, 1.2, 1.4, PELT, t)
    k.fire(-0.4, -2.4, 0.7); return k

def sindragosa():
    """Sindragosa's Fall: a pit torn in the glacier, walls of splintered ice, cracks running from it, slabs thrown about; at the bottom
    a dragon's bones in blue light."""
    k = North2('lm_sindragosa_pit', 325); k.flowpool(0, 0.6, 5.0, 4.0, 2, Paint('#2c5c8c', top='#4484b4', dark=0.8, blotch=0.35, glow=('#2868a8', 0.14)), ICEL)
    for i in range(22):
        a = math.radians(-50 + 280 * i / 21); c, s = math.cos(a), math.sin(a); h = (1.5 + 1.6 * max(0, s)) * (0.75 + 0.5 * ((i * 0.618) % 1)); w = 1.0 + 0.12 * math.sin(i * 1.7); k.fin([(c * 5.6 * w, 0.6 + s * 4.6 * w, -0.1), (c * 5.4 * w, 0.6 + s * 4.4 * w, h * 0.6), (c * 5.9 * w, 0.6 + s * 4.9 * w, h)], [1.0, 0.9, 0.4], [0.9, 0.7, 0.2], ICEDK if i % 3 else ICEL, side=(-s, c, 0), sharp=i % 2 == 0)
        if i % 3 == 0: k.snowcap([(c * 6.8, 0.6 + s * 5.6, 0, 1.0)], 0.5)
    k.spine([(-3.4, 1.8, 0.4), (-1.6, 2.4, 1.4), (0.8, 1.6, 1.5), (1.6, 0.2, 1.0)], 0.5, (2, 6), 1.6, True, ICEL); k.dskull(1.8, -0.8, 0.1, 0.85, 14, 4, ICEL); [k.fin([(s * 1.4, 2.0, 1.2), (s * 2.6, 2.6, 3.0), (s * 3.9, 1.6, 0.8)], [0.3, 0.26, 0.04], [0.2] * 3, ICEL) for s in (-1, 1)]; k.rays(0, 1.8, 0.1, 4.4, 0.4, RUNEB)
    for x, y, r, t in ((-5.6, -4.0, 0.9, 20), (5.0, -4.4, 1.1, -30), (2.0, -5.6, 0.6, 40), (-2.0, -5.0, 0.5, 70), (7.6, -1.8, 0.8, 0), (-7.6, -1.0, 0.8, 50)): k.box((r * 1.7, r, r * 0.7), (x, y, -0.05), rot=(k.r.uniform(-12, 12), k.r.uniform(-14, 14), t), paint=ICEDK, taper=0.75); k.box((r * 1.2, r * 0.7, 0.1), (x, y, r * 0.62), rot=(0, 0, t), paint=DRIFT)
    k.veins([[(-3.4, -2.8, 0.06), (-4.6, -4.0, 0.06), (-4.4, -5.6, 0.06)], [(3.4, -2.8, 0.06), (4.4, -3.4, 0.06), (6.4, -3.6, 0.06)], [(0.4, -3.6, 0.06), (0.8, -4.8, 0.06), (0.2, -6.4, 0.06)]], ICEDK, 0.3); return k

def naxxramas():
    """Naxxramas over Dragonblight: a black pyramid hung point down in the air, its lip banded in carved stone, great tusks at the
    corners, skull faces, spires and a green light on top, green slime falling from the cracked keel."""
    k = North2('lm_naxx_pyramid', 326, NAXX); st = k.st; m = k.mark()
    k.lathe([(0.2, -4.6), (1.3, -3.7), (1.6, -3.2), (3.0, -2.2), (3.4, -1.7), (4.9, -0.7), (5.2, -0.3)], (0, 0, 0), 8, st.tones[1], turn=math.pi / 8); [k.lathe([(r, z), (r + 0.18, z + 0.1), (r + 0.1, z + 0.34)], (0, 0, 0), 8, st.trim, turn=math.pi / 8) for r, z in ((1.6, -3.3), (3.4, -1.85))]
    k.lathe([(5.2, -0.35), (5.7, 0), (5.7, 0.8), (5.3, 1.0), (4.6, 1.05)], (0, 0, 0), 8, st.tones[0], turn=math.pi / 8); k.lathe([(5.75, 0.25), (5.85, 0.4), (5.75, 0.55)], (0, 0, 0), 8, st.trim, turn=math.pi / 8)
    for i in range(8):
        a = math.pi / 8 + i / 8 * math.tau; c, s = math.cos(a), math.sin(a); k.rib([(c * 5.4, s * 5.4, 0.2), (c * 6.8, s * 6.8, 0.7), (c * 7.2, s * 7.2, 2.0), (c * 6.5, s * 6.5, 3.4)], 0.55, st.trim, 7); b = a + math.pi / 8; c, s = math.cos(b), math.sin(b)
        if s < 0.4: q = k.mark(); k.ball(0.62, (0, 0, 0.35), scale=(1, 0.55, 1.05), paint=BONEG, sub=2); [k.ball(0.18, (u * 0.24, -0.32, 0.42), scale=(1, 0.5, 1.2), paint=NAXG, sub=1) for u in (-1, 1)]; k.box((0.62, 0.3, 0.3), (0, -0.16, -0.36), paint=BONEG); k.group(q, rot=(0, 0, math.degrees(b) + 90)); k.group(q, loc=(c * 5.45, s * 5.45, 0))
    k.lathe([(3.9, 1.0), (3.5, 1.5), (2.4, 1.7), (2.2, 2.6), (1.3, 2.8), (1.1, 3.9), (0.3, 4.4)], (0, 0, 0), 8, st.tones[2], turn=math.pi / 8)
    for i in range(4): a = math.pi / 4 + i / 4 * math.tau; x, y = math.cos(a) * 3.4, math.sin(a) * 3.4; k.lathe([(0.8, 0.9), (0.55, 1.4), (0.5, 3.0), (0.75, 3.4), (0.3, 4.0), (0.03, 5.6)], (x, y, 0), 6, st.tones[0]); k.box((0.3, 0.1, 0.8), (x, y - 0.52, 2.0), paint=NAXG)
    k.box((0.8, 0.2, 0.7), (0, -2.15, 1.8), paint=NAXG); k.group(m, loc=(0, 1.2, 6.4)); k.lathe([(0.7, 0), (0.24, 0.8), (0.3, 1.9)], (0, 1.2, 0), 8, NAXG); k.flowpool(0, 1.0, 2.8, 2.0, 3, Paint('#5c9a2c', top='#7cc038', dark=0.8, blotch=0.3, glow=('#4c9a18', 0.2)), SCORCH)
    [k.rock(r, (x, y, 0), paint=st.tones[1], sub=1) for x, y, r in ((-3.2, -1.2, 0.8), (3.0, -1.8, 0.7), (-2.2, 3.8, 0.7), (4.2, 2.6, 0.9))]; [k.shard(x, y, h, 0.3, (l, 0), OBSID) for x, y, h, l in ((-4.6, 0.6, 1.6, -0.3), (4.8, 0.0, 1.3, 0.3))]; return k

def nerub():
    """The nerubians' halls showing through the snow: a dark spired gate of curved mandibles, webs slung between its hooks, blue light
    in its throat, egg sacs at the foot."""
    NB = Stone('#4a4858', '#40404e', '#565466', '#6c6a80', '#343240', '#1e1c28'); k = North2('lm_nerubian_spires', 327, NB); st = k.st; WEB = P('#a4a8b8', '#c4c8d4', 0.8, 0.15)
    k.lathe([(2.6, 0), (2.2, 1.0), (1.5, 2.6), (1.0, 3.4), (0.05, 5.8)], (0, 2.0, 0), 8, st.tones[0]); [k.ring(q, z, 0.26, (0, 2.0), n=8) for q, z in ((2.3, 0.9), (1.6, 2.4), (1.1, 3.3))]; k.prism([(-0.8, 0), (0.8, 0), (0.95, 1.1), (0, 2.3), (-0.95, 1.1)], -0.5, 0.6, st.foot); k.prism([(-0.6, 0), (0.6, 0), (0.7, 1.1), (0, 1.95), (-0.7, 1.1)], -0.58, 0, VBLUE)
    for s in (-1, 1): k.rib([(s * 1.4, -0.4, 0), (s * 2.6, -1.4, 1.2), (s * 2.3, -2.0, 2.8), (s * 0.6, -1.6, 3.8)], 0.42, st.trim, 7); k.rib([(s * 2.4, 1.4, 0), (s * 4.2, 0.6, 1.8), (s * 4.0, -0.2, 4.0), (s * 2.6, 0.0, 5.4)], 0.5, st.trim, 7); k.rib([(s * 2.0, 3.4, 0), (s * 3.8, 3.4, 2.2), (s * 3.2, 3.0, 4.8), (s * 1.6, 2.6, 6.2)], 0.45, st.tones[2], 7); [k.tube([(s * 3.9, 0.0, z), (s * 2.6, -0.4, z - 0.6), (s * 1.6, 0.6, z - 0.2)], 0.05, WEB, n=3) for z in (3.8, 3.2, 2.5)]; [k.tube([(s * (3.6 - 0.8 * i), -0.2, 3.6 - 0.1 * i), (s * (3.4 - 0.8 * i), -0.3, 2.0)], 0.04, WEB, n=3) for i in range(3)]
    for x, y, r in ((-2.4, -2.4, 0.42), (-3.0, -1.9, 0.34), (2.8, -2.6, 0.4), (3.5, -2.0, 0.3), (-1.9, -3.0, 0.28)): k.ball(r, (x, y, r * 0.9), scale=(0.9, 0.9, 1.3), paint=WEB, sub=2)
    k.snowcap([(-4.6, 2.4, 0, 0.9), (4.6, 2.6, 0, 0.9), (0.2, 5.0, 0, 1.1)]); return k

def shrinefloor(k, floor, rock, h=3.2, y=1.0, r=7.2, a0=8, a1=172, n=9): k.cliffs(r, y, a0, a1, n, h, rock, 1.7); k.flowpool(0, y - 0.4, 6.0, 4.6, 6, floor, SCORCH if rock is OBSID else DRIFT)
def emerald():
    """The Emerald Dragonshrine: great leaning trees shaggy with ivy round a blue pool in the snow, white dragon bones lying across it,
    orange flowers in the grass."""
    k = North2('lm_emerald_shrine', 328); k.flowpool(0, 0.4, 7.4, 5.4, 6, P('#3e5e2c', '#567c3a', 0.75, 0.35), DRIFT); k.flowpool(0.4, -0.6, 3.4, 2.0, 2, WATER, MOSSY, 0.05)
    for x, y, h, l in ((-4.2, 3.0, 6.4, 0.8), (0.2, 5.0, 7.2, -0.2), (4.6, 3.0, 6.2, -0.9)):
        k.tube(spline([(x, y, -0.1), (x + l * 0.3, y, h * 0.35), (x + l, y - 0.2, h * 0.72)], 3), [1.0, 0.86, 0.76, 0.66, 0.58, 0.5, 0.45], IVYT, n=9); [k.tube([(x, y, 0.8), (x + math.cos(a) * 1.4, y + math.sin(a) * 1.3, 0.25), (x + math.cos(a) * 2.1, y + math.sin(a) * 1.9, -0.1)], [0.5, 0.3, 0.05], IVYT, n=6) for a in (i / 5 * math.tau + 0.5 for i in range(5))]
        for i, (dx, dy, dz, r) in enumerate(((0, 0, 0.9, 1.0), (-0.21, -0.1, 0.78, 0.8), (0.22, -0.08, 0.8, 0.82), (0.05, -0.22, 0.74, 0.7), (0, 0.2, 0.82, 0.8))): k.ball(1.75 * r, (x + l + dx * h, y + dy * h, dz * h), scale=(1.15, 1.1, 0.72), paint=SHADEF, sub=2, jitter=0.28); (k.vine([(x + l + dx * h * 1.3, y + dy * h - 0.7, dz * h - 0.5), (x + l + dx * h * 1.35, y + dy * h - 0.9, dz * h - 1.6), (x + l + dx * h * 1.3, y + dy * h - 0.85, dz * h - 2.4)], 0.13, 0.04, every=9, spike=0.01, paint=SHADEF, n=4) if i else None)
    k.spine([(-4.6, -1.4, 0.2), (-3.0, -0.2, 0.8), (-0.8, 0.6, 1.2), (1.6, 0.6, 1.0), (3.2, -0.6, 0.6)], 0.36, (2, 7), 1.4); k.dskull(3.6, -1.6, 0.05, 0.72, 20, 4)
    for x, y in ((-3.4, -3.0), (-2.6, -3.4), (1.6, -3.4), (5.0, -0.8), (-5.6, 0.2), (2.4, -3.0)): k.tube([(x, y, 0), (x, y, 0.4)], 0.05, MOSSY, n=4); k.lathe([(0.05, 0.3), (0.3, 0.52), (0.1, 0.5)], (x, y, 0), 6, ORANGE)
    return k

def greattree():
    """The Great Tree of the Crystalsong: one huge brown-trunked tree, roots like walls, an olive crown wide as a hall, orange saplings
    and grey broken towers at its feet."""
    k = North2('lm_crystalsong_oak', 329); T = Stone('#6e6a74', '#625e68', '#7c7882', '#8c8892', '#504c56', '#302e36'); k.tube(spline([(0, 2.4, -0.1), (0.2, 2.4, 2.4), (-0.2, 2.4, 5.4), (0, 2.2, 7.4)], 3), [2.1, 1.8, 1.55, 1.4, 1.3, 1.25, 1.25, 1.3, 1.4, 1.5], BARKB, n=12)
    for i in range(8): a = i / 8 * math.tau + 0.2; c, s = math.cos(a), math.sin(a); k.fin([(c * 1.3, 2.4 + s * 1.3, 2.2), (c * 2.5, 2.4 + s * 2.4, 0.8), (c * 4.0, 2.4 + s * 3.6, 0.0)], [0.6, 0.7, 0.2], [1.2, 1.0, 0.2], BARKB, side=(-s, c, 0)); k.tube([(c * 0.8, 2.4 + s * 0.8, 6.0), (c * 2.4, 2.4 + s * 2.2, 7.6), (c * 4.0, 2.4 + s * 3.6, 8.4)], [0.7, 0.45, 0.2], BARKB, n=6); k.ball(2.3, (c * 3.9, 2.4 + s * 3.4, 8.7 + 0.5 * math.sin(i * 2)), scale=(1.15, 1.1, 0.66), paint=OLIVEF, sub=2, jitter=0.34)
    k.ball(3.6, (0, 2.6, 10.2), scale=(1.2, 1.1, 0.62), paint=OLIVEF, sub=3, jitter=0.3); [k.vine([(x, y, 7.6), (x, y - 0.2, 6.6), (x, y - 0.1, 5.8)], 0.12, 0.04, every=9, spike=0.01, paint=OLIVEF, n=4) for x, y in ((-3.6, -0.6), (-1.6, -1.0), (1.8, -1.0), (3.8, -0.4))]
    for x, y, h in ((-6.0, 0.6, 3.4), (5.8, -0.4, 2.6)): k.lathe([(1.1, 0), (0.85, 0.5), (0.8, h * 0.8), (1.0, h * 0.86), (0.96, h)], (x, y, 0), 10, T.tones[0], wob=lambda i, a, z, h=h: (a, z - (0.9 if i in (6, 7, 8) and z > h * 0.7 else 0))); k.ring(0.9, 0.6, 0.18, (x, y), n=10, paint=T.trim); k.prism([(x - 0.3, 0.4), (x + 0.3, 0.4), (x + 0.3, 1.2), (x, 1.6), (x - 0.3, 1.2)], y - 0.95, y - 0.5, VOID); [k.box((0.6, 0.5, 0.4), (x + a, y - 1.2 - b, 0), rot=(0, 0, a * 50), paint=T.tones[1]) for a, b in ((0.7, 0.2), (-0.6, 0.6))]
    for x, y in ((-3.6, -3.2), (3.0, -3.6), (7.0, 2.4), (-7.4, 3.2)): k.tube([(x, y, 0), (x + 0.1, y, 1.1)], 0.12, BARKB, n=5); [k.ball(r, (x + a, y, z), scale=(1.1, 1, 0.8), paint=P('#a86020', '#cc8434', 0.65, 0.35), sub=2, jitter=0.14) for a, z, r in ((0.1, 1.7, 0.75), (-0.45, 1.35, 0.5), (0.6, 1.4, 0.5))]
    return k

def ruby():
    """The Ruby Dragonshrine: one huge round tree, dark green shot with red and gold, in a pool ringed by dark cliffs, golden fires
    burning in the grass, bones about its roots."""
    k = North2('lm_ruby_tree', 330); k.cliffs(7.4, 1.2, 10, 170, 9, 3.4, NROCK, 1.7); k.flowpool(0, 0.4, 6.4, 4.8, 6, P('#5c4a24', '#786432', 0.75, 0.35), DRIFT); k.flowpool(0, 0.6, 4.2, 2.8, 2, P('#4c2c34', '#6a424a', 0.9, 0.2), RUBYL, 0.05)
    k.tube(spline([(0, 1.6, -0.1), (0.1, 1.6, 2.4), (0, 1.5, 5.6)], 3), [1.3, 1.05, 0.9, 0.85, 0.85, 0.9, 1.0], BARKB, n=10); [k.tube([(math.cos(a) * 0.7, 1.6 + math.sin(a) * 0.7, 1.1), (math.cos(a) * 1.7, 1.6 + math.sin(a) * 1.6, 0.4), (math.cos(a) * 2.8, 1.6 + math.sin(a) * 2.4, -0.1)], [0.6, 0.4, 0.06], BARKB, n=6) for a in (i / 7 * math.tau for i in range(7))]
    for i in range(9): a = i * 2.4; q = 2.4 * (i / 9) ** 0.5 + 0.4; k.ball(1.75, (math.cos(a) * q * 1.15, 1.6 + math.sin(a) * q, 5.9 + 0.9 * (1 - q / 3)), scale=(1.1, 1.05, 0.85), paint=RUBYL if i in (1, 4, 6, 8) else RUBYG, sub=2, jitter=0.26)
    k.ball(1.9, (0, 1.6, 7.3), scale=(1.2, 1.1, 0.7), paint=RUBYL, sub=2, jitter=0.26)
    for x, y, s in ((-4.0, -1.8, 0.9), (3.8, -2.2, 0.8), (-2.0, -3.4, 0.6), (5.0, 0.4, 0.7), (1.8, -3.6, 0.6)): [k.lathe([(0.24 * s, 0), (0.3 * s, 0.3 * s), (0.02, h * s)], (x + a * s, y + b * s, 0), 6, p) for a, b, h, p in ((0, 0, 1.5, FIRE), (0.32, 0.1, 1.0, FIRE_Y), (-0.3, 0.06, 0.9, FIRE_Y))]
    k.spine([(-4.8, 0.2, 0.1), (-3.6, -0.6, 0.6), (-1.6, -1.6, 0.8), (0.4, -2.0, 0.4)], 0.28, (1, 6), 1.0); k.dskull(1.2, -2.6, 0.05, 0.5, 30, 2); k.snowcap([(-6.6, -2.2, 0, 1.0), (6.8, -2.0, 0, 1.0), (0, 7.0, 2.4, 1.0)]); return k

def azure():
    """The Azure Dragonshrine: a beam of arcane light standing out of a cracked rift, broken rune rings tilting about it, stones hung
    in the air, dragon ribs in the snow."""
    k = North2('lm_azure_rift', 331, NEXUS); k.flowpool(0, 0.6, 4.6, 3.4, 5, Paint('#3c3c74', top='#5858a0', dark=0.8, blotch=0.35), DRIFT); k.flowpool(0, 0.6, 1.7, 1.3, 2, RUNEV, NEXUS.foot, 0.05); k.rays(0, 0.6, 0, 9.6, 0.75, RUNEB)
    for r, z, t, a0, a1 in ((3.4, 1.0, 12, 200, 420), (2.8, 2.6, -14, 20, 250), (2.2, 4.4, 10, 120, 380)):
        m = k.mark(); N = 14; k.fin([(math.cos(math.radians(a0 + (a1 - a0) * i / N)) * r, math.sin(math.radians(a0 + (a1 - a0) * i / N)) * r, 0) for i in range(N + 1)], [0.5] * (N + 1), [0.24] * (N + 1), NEXUS.trim, side=(0, 0, 1)); [k.box((0.24, 0.24, 0.28), (math.cos(math.radians(q)) * r * 1.05, math.sin(math.radians(q)) * r * 1.05, -0.14), rot=(0, 0, q), paint=RUNEV) for q in range(a0 + 15, a1, 45)]; k.group(m, rot=(t, t * 0.6, 0)); k.group(m, loc=(0, 0.6, z))
    k.veins([[(0, -0.6, 0.06), (-0.8, -2.0, 0.06), (-0.4, -3.8, 0.06)], [(1.2, 0, 0.06), (3.0, -1.2, 0.06), (5.2, -1.4, 0.06)], [(-1.4, 0.4, 0.06), (-3.4, 0.0, 0.06), (-5.4, -1.0, 0.06)], [(0.8, 1.8, 0.06), (2.6, 3.4, 0.06), (3.4, 5.2, 0.06)]], RUNEV, 0.26)
    for x, y, z, r in ((-3.8, 2.4, 4.4, 0.8), (3.8, 2.0, 5.4, 0.7), (-2.4, 3.6, 6.8, 0.55), (2.6, 3.0, 2.8, 0.5)): k.floater(x, y, z, r, VICE)
    for i in range(5): [k.rib([(-4.6 + 0.9 * i, -2.8 + s * 0.3, 0), (-4.6 + 0.9 * i, -2.8 + s * 1.2, 0.8), (-4.6 + 0.9 * i, -2.8 + s * 0.7, 1.9 - 0.15 * i)], 0.16, BONEW) for s in (-1, 1)]
    k.dskull(4.2, -3.4, 0, 0.6, -20, 4); [k.shard(x, y, h, 0.36, (l, 0.1), VICE) for x, y, h, l in ((-6.0, 1.2, 2.4, -0.5), (6.0, 1.4, 2.8, 0.6), (5.0, 3.8, 2.0, 0.4), (-4.8, 4.4, 2.6, -0.4))]; return k

def obsidian():
    """The Obsidian Dragonshrine: black burnt cliffs round a lake of lava, a carved black head at its shore, charred trunks and small
    fires."""
    k = North2('lm_obsidian_lake', 332); k.cliffs(6.6, 0.8, 4, 176, 10, 3.8, OBSID, 1.6); k.flowpool(0, 0.2, 6.2, 4.6, 6, SCORCH, OBSID); k.flowpool(0, 0.6, 3.6, 2.2, 3, MAGMA, OBSID, 0.05); [k.cyl(r, r * 0.9, 0.24, (x, y, 0), n=7, paint=OBSID) for x, y, r in ((-0.8, 0.4, 0.5), (0.9, 0.9, 0.6))]
    k.box((2.0, 1.4, 1.0), (0, 3.6, 0), paint=OBSID, taper=0.85); k.ball(1.05, (0, 3.4, 1.8), scale=(1, 0.9, 1.05), paint=OBSID, sub=2); k.fin([(0, 3.0, 1.7), (0, 2.1, 1.4), (0, 1.7, 1.1)], [1.1, 0.8, 0.5], [0.8, 0.6, 0.4], OBSID); [(k.ball(0.17, (s * 0.42, 2.56, 1.95), paint=MAGMA, sub=1), k.rib([(s * 0.6, 3.4, 2.4), (s * 1.4, 3.6, 2.9), (s * 1.5, 3.5, 4.0)], 0.3, OBSID, 6)) for s in (-1, 1)]
    for x, y, h in ((-4.6, -1.6, 4.6), (4.8, -1.2, 5.0), (-5.6, 0.8, 3.8), (3.6, -3.2, 3.2), (-2.6, -3.6, 2.4)): k.tube([(x, y, -0.1), (x + 0.1, y, h * 0.6), (x - 0.1, y, h)], [0.3, 0.2, 0.03], OBSID, n=6); [k.tube([(x, y, h * q), (x + s * 0.7, y - 0.2, h * q + 0.4)], [0.1, 0.02], OBSID, n=4) for q, s in ((0.45, 1), (0.6, -1), (0.72, 1))]
    for x, y in ((-3.6, -2.6), (1.4, -3.4), (5.2, 0.6), (-4.4, 1.6)): k.fire(x, y, 0.6)
    k.veins([[(-2.6, -0.8, 0.06), (-3.6, -2.0, 0.06), (-3.2, -3.8, 0.06)], [(2.6, -0.6, 0.06), (3.6, -1.8, 0.06), (5.0, -2.4, 0.06)]], MAGMA, 0.24); return k

def bronze():
    """The Bronze Dragonshrine: a bowl of pale sand under dark cliffs, a dragon's bones curled in it, a tall hourglass of bronze and blue
    glass standing at its heart, sand drifting through."""
    k = North2('lm_bronze_hourglass', 333); k.cliffs(6.8, 0.8, 0, 180, 10, 3.4, NROCK, 1.6); k.flowpool(0, 0.2, 6.6, 5.0, 6, BSAND, NROCK); GLASS = Paint('#4c9cb8', top='#80c4d8', dark=0.8, blotch=0.1, glow=('#3080a0', 0.14)); X, Y = 0, 1.6
    [k.cyl(r, r * 0.94, 0.22, (X, Y, 0.2 * i), n=12, paint=BRONZE) for i, r in enumerate((1.8, 1.5))]; k.lathe([(1.0, 0.4), (1.15, 1.2), (0.9, 2.1), (0.2, 2.9), (0.9, 3.7), (1.15, 4.6), (1.0, 5.4)], (X, Y, 0), 12, GLASS); k.lathe([(1.2, 0.42), (0.9, 1.1), (0.1, 1.9)], (X, Y - 0.02, 0), 10, BSAND); [k.cyl(r, r * 0.9, 0.24, (X, Y, 5.35 + 0.22 * i), n=12, paint=BRONZE) for i, r in enumerate((1.45, 1.1))]; k.ring(0.34, 2.9, 0.2, (X, Y), n=10, paint=BRONZE)
    for i in range(4): a = i / 4 * math.tau + math.pi / 4; c, s = math.cos(a), math.sin(a); k.tube(spline([(X + c * 1.4, Y + s * 1.4, 0.4), (X + c * 1.55, Y + s * 1.55, 1.8), (X + c * 1.0, Y + s * 1.0, 2.9), (X + c * 1.55, Y + s * 1.55, 4.0), (X + c * 1.3, Y + s * 1.3, 5.4)], 3), 0.14, BRONZE, n=6)
    k.fin([(X, Y, 5.6), (X + 0.4, Y, 6.4), (X - 0.1, Y, 7.4)], [0.5, 0.4, 0.03], [0.4, 0.3, 0.03], BRONZE)
    k.spine([(4.6, 2.2, 0.2), (4.4, 0.0, 0.8), (3.0, -1.8, 0.9), (0.8, -2.6, 0.7), (-1.0, -2.6, 0.4)], 0.36, (1, 7), 1.2); k.dskull(-2.2, -3.0, 0.05, 0.7, -50, 4); k.spine([(-5.0, 1.8, 0.2), (-4.4, 0.4, 0.5), (-3.6, -0.8, 0.2)], 0.24, (0, 4), 0.8)
    m = k.mark(); k.lathe([(0.5, 0), (0.3, 0.3), (0.55, 0.7), (0.6, 0.9)], (0, 0, 0), 9, BRONZE); k.lathe([(0.52, 0.86), (0.1, 1.06)], (0, 0, 0), 9, BSAND); k.group(m, loc=(1.8, -4.0, 0)); return k

def angrathar():
    """Angrathar, the Wrathgate: a huge pointed gate of ribbed saronite between shoulders of swept blades, wide icy stairs, iron
    fences and fires before it."""
    k = North2('lm_angrathar', 334, SAR); k.irongate(2.6, 3.0, 6.4)
    for s in (-1, 1):
        k.ironwall((s * 3.4, 4.0), (s * 9.0, 3.2), 3.4) if s > 0 else k.ironwall((-9.0, 3.2), (-3.4, 4.0), 3.4); k.ribspire(s * 5.0, 3.0, 1.35, 9.4); k.ribspire(s * 9.0, 2.8, 1.0, 6.4); [k.blade(s * (2.2 + 0.7 * i), 2.6, 6.2 - 0.4 * i, 4.2 - 0.8 * i, s * (0.8 + 0.5 * i), 0.9) for i in range(3)]; k.crag(s * 7.4, 6.0, 2.4, 6.0, ICEDK); k.brazier(s * 3.4, -1.4, 0.9, 0, SOULB, BLUEF2, FIRON)
        for i in range(5): x = s * (4.4 + 0.75 * i); k.spike((x, -2.6 + 0.12 * i, 0), (s * 0.12, -0.15, 1), 1.7, 0.16, SARE)
        k.tube([(s * 4.2, -2.6, 0.8), (s * 7.6, -2.1, 0.8)], 0.08, SARE, n=4)
    k.fin([(0, 2.7, 7.6), (0, 2.5, 9.4), (0, 2.4, 11.8)], [1.5, 1.1, 0.04], [0.9, 0.7, 0.04], SAR.trim, sharp=True); [k.box((5.6 - 0.24 * i, 0.5, 0.2 * (i + 1)), (0, -1.8 + 0.5 * i, 0), paint=SAR.tones[2]) for i in range(7)]; k.snowcap([(-5.6, -0.4, 0, 1.2), (5.8, -0.2, 0, 1.3), (-7.4, 5.4, 5.0, 1.0), (7.6, 5.4, 5.0, 1.0), (-1.6, -4.0, 0, 0.9)]); return k

def ancientlift():
    """The Ancient Lift: a landing of dark timber on crooked posts, a great spoked wheel over its beam, dragon heads at its corners, a
    boat-shaped gondola slung from the cable."""
    k = North2('lm_vrykul_lift', 335)
    [k.box((3.6, 0.42, 0.18), (0, 0.4 + 0.46 * i, 1.0), paint=VDARK if i % 3 else VWOOD) for i in range(9)]; [k.box((3.2, 0.5, 0.16), (0, -0.1 - 0.5 * i, 0.86 - 0.2 * i), rot=(-8, 0, 0), paint=VWOOD) for i in range(5)]
    for a in (-1, 1):
        for b in (0.6, 4.2): k.fin([(a * 2.0, b, 0), (a * 1.85, b, 2.4), (a * 2.1, b + 0.1, 5.0)], [0.6, 0.46, 0.4], [0.5, 0.4, 0.36], VDARK); k.tube([(a * 1.9, b, 3.4), (a * 0.7, b, 4.8)], 0.15, VDARK, n=5)
        k.tube([(a * 2.0, -0.2, 4.9), (a * 2.0, 5.0, 4.9)], 0.24, VWOOD, n=6); k.prow((a * 2.1, 0.0, 1.0), 0.85, (a * 0.5, -0.85)); k.prow((a * 2.2, 4.8, 1.0), 0.75, (a * 0.8, 0.6))
    for b in (0.6, 4.2): k.tube([(-2.4, b, 4.95), (2.4, b, 4.95)], 0.24, VDARK, n=6)
    for i in range(8): k.box((4.2, 0.3, 0.12), (0, 0.4 + 0.6 * i, 5.1), paint=VDARK)
    m = k.mark(); k.tube([(math.cos(a) * 1.35, math.sin(a) * 1.35, 0) for a in (i / 18 * math.tau for i in range(19))], 0.2, IRON, n=6, cap=False); [k.tube([(0, 0, 0), (math.cos(a) * 1.3, math.sin(a) * 1.3, 0)], 0.12, VDARK, n=5) for a in (i / 6 * math.tau for i in range(6))]; k.cyl(0.32, 0.32, 0.5, (0, 0, -0.25), n=8, paint=IRON); k.group(m, rot=(0, 90, 0)); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0, 2.4, 6.5)); [k.fin([(s * 0.9, 2.4, 5.1), (s * 0.3, 2.4, 6.5)], [0.4, 0.4], [0.7, 0.7], VDARK) for s in (-1, 1)]
    # (The gondola and its cable.)
    x, y = 6.0, -0.6; k.tube([(1.2, 2.4, 7.0), (6.0, -0.6, 6.0), (9.0, -2.4, 6.2)], 0.09, ROPE, n=4); k.fin([(x - 2.6, y, 1.9), (x - 1.6, y, 0.7), (x, y, 0.4), (x + 1.6, y, 0.7), (x + 2.6, y, 1.9)], [0.3, 1.0, 1.1, 1.0, 0.3], [0.3, 1.5, 1.8, 1.5, 0.3], VDARK, side=(0, 0, 1)); k.box((3.4, 1.3, 0.12), (x, y, 1.0), paint=VWOOD); [k.fin([(x + s * 1.3, y, 0.9), (x + s * 1.7, y, 2.8), (x + s * 0.5, y, 4.8)], [0.3] * 3, [0.26] * 3, VDARK) for s in (-1, 1)]; k.tube([(x - 0.7, y, 4.8), (x + 0.7, y, 4.8)], 0.18, VDARK, n=5); k.tube([(x, y, 4.8), (x, y, 6.0)], 0.07, ROPE, n=4); [k.prow((x + s * 2.2, y, 1.4), 0.7, (s, 0)) for s in (-1, 1)]
    for i, (px, h) in enumerate(((-5.4, 4.2), (-4.4, 5.0), (-3.6, 3.6))): k.fin([(px, 1.6 - i, 0), (px + 0.1, 1.6 - i, h * 0.6), (px + 0.7, 1.5 - i, h)], [0.5, 0.4, 0.05], [0.4, 0.34, 0.05], VDARK)
    k.path([(0, -6.0), (0, -4.0), (0, -2.2)], 1.6); return k

def gundrak():
    """Gundrak: a broad stepped hill of violet-grey stone, ring towers thick upon every step, a lit gate up the stair, a violet crystal
    over all, a stone beast wading in the round pool before it."""
    k = North2('lm_gundrak_pagodas', 336, ZULD); st = k.st; Y = 3.4
    for i, (w, d, h) in enumerate(((13.0, 8.4, 1.3), (9.6, 6.4, 1.4), (6.4, 4.6, 1.5), (3.8, 3.0, 1.4))): z = sum((1.3, 1.4, 1.5, 1.4)[:i]); k.box((w, d, h), (0, Y + 0.3 * i, z), paint=st.tones[i % 3], taper=0.95); k.box((w * 0.98, d * 0.98, 0.24), (0, Y + 0.3 * i, z + h - 0.12), paint=st.trim); [k.box((0.7, 0.2, 0.6), (-w * 0.42 + w * 0.84 * j / 6, Y + 0.3 * i - d * 0.49, z + h * 0.3), paint=st.foot) for j in range(7) if j != 3]
    for x, y, z, r, h, t in ((-5.6, 0.4, 0, 1.1, 4.4, 3), (5.6, 0.4, 0, 1.1, 4.4, 3), (-4.0, 2.0, 1.3, 0.85, 4.2, 3), (4.0, 2.0, 1.3, 0.85, 4.2, 3), (-2.6, 3.0, 2.7, 0.75, 4.0, 3), (2.6, 3.0, 2.7, 0.75, 4.0, 3), (-5.2, 5.6, 1.3, 1.0, 5.4, 3), (5.2, 5.6, 1.3, 1.0, 5.4, 3)): m = k.mark(); k.pagoda(x, y, r, h, t); k.group(m, loc=(0, 0, z))
    m = k.mark(); k.pagoda(0, 4.6, 1.5, 3.4, 2); k.group(m, loc=(0, 0, 5.6)); k.lathe([(0.02, 9.8), (0.6, 10.8), (0.5, 11.4), (0.02, 12.6)], (0, 4.6, 0), 6, RUNEV)
    k.stair(0, -0.6, 2.4, 10, 0.27, 0.36); [k.box((0.6, 4.0, 0.7), (s * 1.55, 1.2, 0.6), rot=(33, 0, 0), paint=st.trim) for s in (-1, 1)]; k.prism([(-0.8, 2.7), (0.8, 2.7), (0.7, 4.2), (-0.7, 4.2)], 1.35, 1.7, VOID); k.box((1.0, 0.1, 1.0), (0, 1.32, 2.8), paint=RUNEV); k.box((2.2, 0.5, 0.5), (0, 1.4, 4.2), paint=st.trim)
    k.cyl(2.5, 2.4, 0.4, (0, -4.4, 0), n=18, paint=st.trim); k.cyl(2.1, 2.1, 0.08, (0, -4.4, 0.38), n=18, paint=WATER); k.ball(0.9, (0, -4.2, 1.5), scale=(0.85, 1.25, 0.85), paint=st.tones[2], sub=2); k.ball(0.56, (0, -5.3, 1.6), scale=(1, 1.1, 1), paint=st.tones[2], sub=2); [(k.cyl(0.24, 0.2, 1.0, (s * 0.45, y, 0.3), n=6, paint=st.tones[2]), k.rib([(s * 0.35, -5.6, 1.4), (s * 0.7, -6.2, 1.3), (s * 0.5, -6.6, 2.0)], 0.16, TUSK)) for s in (-1, 1) for y in (-3.6, -4.9)]; k.lathe([(0.16, 0), (0.02, 0.8)], (0, -5.8, 1.9), 6, TUSK)
    for s in (-1, 1): k.torch(s * 1.9, -1.4, 1.8); k.redflag(s * 3.4, -2.6, 3.4); k.redflag(s * 3.0, 2.0, 2.6, 2.7)
    k.snowcap([(-6.6, -2.4, 0, 1.2), (6.6, -2.4, 0, 1.2), (-3.0, 1.0, 1.3, 0.5), (3.2, 1.0, 1.3, 0.5)]); return k

def trollspire():
    """An altar of Zul'Drak: one tall square tower drawn in as it climbs, battlemented and lit violet within, red cloth down its face,
    roots of thorn at the foot, beasts of stone on the broken paving."""
    k = North2('lm_loa_spire', 337, ZULD); st = k.st; Y = 2.6
    for i, (w, h) in enumerate(((6.6, 0.6), (5.6, 0.6))): k.box((w, w * 0.94, h), (0, Y, 0.6 * i), paint=st.foot if i else st.tones[1])
    z = 1.2
    for i, (w, h) in enumerate(((3.9, 3.0), (3.2, 2.6), (2.6, 2.2))):
        k.box((w, w, h), (0, Y, z), paint=st.tones[i % 3], taper=0.86); [k.box((0.5, 0.5, h), (a * w * 0.45, Y + b * w * 0.45, z), rot=(b * 3, -a * 3, 0), paint=st.trim) for a in (-1, 1) for b in (-1, 1)]; k.box((w * 1.02, w * 1.02, 0.34), (0, Y, z + h - 0.1), paint=st.trim); [k.box((0.36, 0.36, 0.42), (a * w * 0.42, Y - w * 0.46, z + h + 0.2), paint=st.tones[2]) for a in (-1, -0.33, 0.33, 1)]; (k.box((0.4, 0.12, 0.9), (0, Y - w * 0.47, z + h * 0.34), paint=RUNEV) if i else None); z += h + 0.2
    k.lathe([(1.7, z), (1.0, z + 0.7), (0.7, z + 1.4), (0.05, z + 2.4)], (0, Y, 0), 4, st.foot, turn=math.pi / 4)
    k.prism([(-0.7, 1.2), (0.7, 1.2), (0.55, 3.0), (-0.55, 3.0)], Y - 2.15, Y - 1.4, VOID); k.box((0.8, 0.1, 1.3), (0, Y - 2.1, 1.2), paint=RUNEV); k.box((1.9, 0.6, 0.5), (0, Y - 2.0, 3.0), paint=st.trim); [k.fin([(s * 1.35, Y - 2.0, 4.0), (s * 1.4, Y - 2.15, 2.8), (s * 1.4, Y - 2.1, 1.7)], [0.6, 0.62, 0.36], [0.06] * 3, REDCLOTH) for s in (-1, 1)]; k.stair(0, Y - 4.6, 2.2, 6, 0.2, 0.36)
    for pts in ([(-3.4, -1.0, -0.1), (-3.0, 0.6, 1.2), (-2.2, 1.4, 2.6), (-2.6, 2.4, 3.8)], [(3.8, -0.6, -0.1), (3.2, 0.8, 1.0), (2.4, 1.6, 2.0)], [(-5.4, 1.4, -0.1), (-4.4, 0.4, 0.8), (-3.0, -0.8, 0.2)]): k.vine(pts, 0.26, 0.08)
    for s in (-1, 1): x, y = s * 4.2, -2.0; k.box((1.3, 1.7, 0.6), (x, y, 0), paint=st.trim); k.ball(0.62, (x, y + 0.2, 1.15), scale=(0.8, 1.2, 0.9), paint=st.tones[2], sub=2); k.ball(0.42, (x, y - 0.55, 1.6), paint=st.tones[2], sub=2); k.lathe([(0.12, 0), (0.02, 0.4)], (x, y - 0.95, 1.6), 5, TUSK); [k.fin([(x + a * 0.25, y - 0.4, 1.9), (x + a * 0.4, y - 0.2, 2.4)], [0.2, 0.03], [0.12, 0.03], st.tones[2]) for a in (-1, 1)]; k.torch(s * 2.0, -2.8, 1.8)
    [k.box((k.r.uniform(0.7, 1.2), k.r.uniform(0.6, 1.0), 0.12), (x, y, 0), rot=(0, 0, x * 40), paint=st.tones[i % 3]) for i, (x, y) in enumerate(((0.2, -3.4), (-1.0, -3.8), (1.2, -4.4), (-0.2, -5.0), (2.6, -4.2), (-2.6, -4.6)))]; k.snowcap([(-5.0, 3.6, 0, 1.0), (5.0, 3.4, 0, 1.0)]); return k

def anguish():
    """The Amphitheater of Anguish: a sunk ring of rosy-grey stone, seats in steps, thick banded pillars and gateways standing all round
    it, red cloth hung from the rim."""
    ST = Stone('#7c6c6a', '#6e605e', '#8a7a76', '#9a8a84', '#5a4e4c', '#3a3230'); k = North2('lm_anguish_ring', 338, ST); st = k.st; Y = 1.2; k.cyl(5.4, 5.4, 0.1, (0, Y, 0), n=24, paint=EARTH)
    for i, (r, h) in enumerate(((5.8, 0.6), (6.6, 1.2), (7.4, 1.8))): [k.box((r * 0.36, 0.86, h + 0.03 * (j % 2)), (math.cos(a) * r, Y + math.sin(a) * r, 0), rot=(0, 0, math.degrees(a) + 90), paint=st.tones[(i + j) % 3]) for j, a in enumerate(math.radians(-58 + 296 * j / 16) for j in range(17))]
    def pil(x, y, h, z=0): k.box((1.0, 1.0, 0.5), (x, y, z), paint=st.trim); k.cyl(0.4, 0.36, h, (x, y, z + 0.4), n=8, paint=st.tones[2]); [k.cyl(0.52, 0.52, 0.24, (x, y, z + 0.4 + h * q), n=8, paint=st.trim) for q in (0.3, 0.66)]; k.lathe([(0.5, 0), (0.62, 0.2), (0.5, 0.5), (0.2, 0.8)], (x, y, z + 0.3 + h), 8, st.tones[0])
    for j in range(9): a = math.radians(-52 + 284 * j / 8); x, y = math.cos(a) * 8.0, Y + math.sin(a) * 8.0; pil(x, y, 3.2 if j % 2 else 4.6)
    for a in (62, 118): p, q = [(math.cos(math.radians(a + d)) * 8.0, Y + math.sin(math.radians(a + d)) * 8.0) for d in (-9, 9)]; pil(*p, 4.6); pil(*q, 4.6); k.box((math.dist(p, q) + 1.4, 1.0, 0.6), ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, 4.9), rot=(0, 0, a + 90), paint=st.trim)
    for s in (-1, 1): pil(s * 2.3, Y - 6.2, 3.4); k.torch(s * 1.3, Y - 6.6, 1.9)
    k.box((5.8, 0.9, 0.5), (0, Y - 6.2, 4.2), paint=st.trim); k.skull(0, Y - 6.5, 4.6, 0.6, 0)
    for a in (-20, 20, 60, 90, 120, 160, 200): t = math.radians(a); m = k.mark(); k.fin([(0, 0, 1.75), (0, -0.1, 1.1), (0, -0.06, 0.5)], [0.8, 0.8, 0.3], [0.06] * 3, REDCLOTH); k.group(m, rot=(0, 0, a - 90)); k.group(m, loc=(math.cos(t) * 6.9, Y + math.sin(t) * 6.9, 0))
    k.skull(-1.8, 0.4, 0, 0.3, 30); [k.spike((x, y, 0), (0.1, 0, 1), 1.0, 0.1, IRON) for x, y in ((2.4, 2.6), (2.8, 2.2))]; k.snowcap([(-7.6, -3.4, 0, 0.9), (7.6, -3.4, 0, 0.9)]); return k

def argent():
    """The Argent Tournament: the big blue pavilion held by curved timber legs, blue and gold banners at its rim, a timbered watchtower,
    long slate-roofed stables, a fenced list with jousting posts, a wagon in the snow."""
    k = North2('lm_argent_pavilion', 339); X, Y, R = -2.8, 2.8, 3.4; n = 10
    k.cyl(R * 1.02, R, 0.4, (X, Y, 0), n=n, paint=TIMBER_D); k.lathe([(R * 0.9, 0.4), (R * 0.86, 2.0)], (X, Y, 0), n, CANVASB); k.lathe([(R * 1.12, 1.9), (R * 0.72, 3.0), (R * 0.46, 3.4), (R * 0.46, 3.8)], (X, Y, 0), n, CANVASB); k.lathe([(R * 0.58, 3.7), (R * 0.3, 4.7), (0.12, 6.0)], (X, Y, 0), n, CANVASB); [k.ring(q, z, 0.2, (X, Y), n=n, paint=WGOLD) for q, z in ((R * 1.12, 1.95), (R * 0.58, 3.75))]
    for i in range(n): a = -math.pi / 2 + (i + 0.5) / n * math.tau; c, s = math.cos(a), math.sin(a); k.fin([(X + c * R * 1.32, Y + s * R * 1.32, 0), (X + c * R * 1.16, Y + s * R * 1.16, 1.5), (X + c * R * 0.66, Y + s * R * 0.66, 3.3)], [0.44, 0.36, 0.26], [0.4, 0.34, 0.24], TIMBER, side=(-s, c, 0)); (k.fin([(X + c * R * 1.2, Y + s * R * 1.2, 3.3), (X + c * R * 1.22, Y + s * R * 1.22, 1.9)], [0.5, 0.5], [0.06] * 2, SBLUE, side=(-s, c, 0)), k.cyl(0.06, 0.05, 2.2, (X + c * R * 1.18, Y + s * R * 1.18, 1.4), n=4, paint=WGOLD)) if i % 2 else None
    k.prism([(X - 0.7, 0.4), (X + 0.7, 0.4), (X + 0.5, 1.7), (X, 2.0), (X - 0.5, 1.7)], Y - R * 0.94, Y - R * 0.6, VOID); k.box((0.9, 0.1, 0.9), (X, Y - R * 0.9, 0.5), paint=LIGHTY); [k.box((1.8, 0.4, 0.14), (X, Y - R * 1.05 - 0.36 * i, 0.3 - 0.14 * i), paint=TIMBER) for i in range(3)]; k.cyl(0.07, 0.04, 1.6, (X, Y, 5.8), n=5, paint=WGOLD); k.fin([(X, Y, 7.1), (X + 0.8, Y, 7.2), (X + 1.6, Y, 6.9)], [0.6, 0.4, 0.05], [0.05] * 3, SBLUE, side=(0, 0, 1))
    # (The tower.)
    x, y = 4.4, 6.0; k.house(2.3, 2.3, 0, 3.8, 5, at=(x, y), nw=3, nd=3); [k.box((0.24, 0.24, 6.0), (x + a * 1.1, y + b * 1.1, 0), paint=TIMBER_D) for a in (-1, 1) for b in (-1, 1)]; k.box((3.0, 3.0, 0.24), (x, y, 3.8), paint=TIMBER_D); [k.box((3.0, 0.12, 0.6), (x, y + b * 1.44, 4.0), paint=TIMBER) for b in (-1, 1)]; m = k.mark(); k.hip(2.7, 2.7, 5.9, 2.0, GREY_R, rows=5, tip=0.1, over=0.4, curve=0.12); k.group(m, loc=(x, y, 0))
    # (The stables and the list.)
    for j, (sx, sy, t) in enumerate(((6.4, 1.6, -16),)): m = k.mark(); k.box((2.0, 4.6, 1.2), (0, 0, 0), paint=k.st.tones[0]); [k.box((0.18, 0.18, 1.7), (a * 1.0, -2.2 + 1.1 * i, 0), paint=TIMBER) for a in (-1, 1) for i in range(5)]; k.pitched(1.3, 1.7, 1.1, -2.6, 2.6, GREY_R, rows=4, over=0.3, ends=TIMBER_D); [k.box((0.1, 0.7, 0.8), (-1.02, -1.6 + 1.1 * i, 0.1), paint=VOID) for i in range(4)]; k.group(m, rot=(0, 0, t)); k.group(m, loc=(sx, sy, 0))
    k.logfence([(-1.2, -3.0), (1.0, -2.6), (3.2, -3.0), (4.2, -4.6), (3.0, -6.2), (0.4, -6.6), (-1.6, -5.4)], 0.7); k.cyl(2.4, 2.4, 0.06, (1.2, -4.6, 0), n=16, paint=EARTH); [(k.cyl(0.12, 0.1, 1.4, (x, y, 0), n=6, paint=TIMBER), k.box((1.0, 0.1, 0.6), (x, y - 0.06, 1.0), paint=p), k.ball(0.22, (x, y, 1.7), paint=ROPE, sub=1)) for x, y, p in ((0.4, -4.2, SBLUE), (2.2, -4.8, SRED))]; [k.elfbanner(x, y, 2.6, p) for x, y, p in ((-5.8, -2.0, SBLUE), (5.2, -2.4, WGOLD))]
    k.crate(-5.6, -3.6, 0.9, 20); k.snowcap([(-7.2, 0.4, 0, 1.2), (1.0, 6.8, 0, 1.4), (7.6, -1.4, 0, 1.0), (-2.6, -4.2, 0, 0.7), (4.4, 5.9, 7.2, 0.5)]); return k

def pillar(name, seed, crys, brown=False):
    """One of Sholazar's pillars: a tall flat-topped rock, fluted like a tree, tufted green, crystals glowing on its sides, a titan's
    bronze lantern hanging over it in a swirl of its light."""
    def f():
        k = North2(name, seed); p = PILLB if brown else PILL; k.lathe([(3.0, 0), (2.2, 1.0), (1.8, 3.0), (1.75, 5.4), (2.1, 6.8), (2.0, 7.2), (0.1, 7.3)], (0, 1.4, 0), 18, p, wob=lambda i, a, z: (a * (1.08 if i % 2 else 0.9) * (1 + 0.1 * math.sin(i * 0.9 + z)), z)); [k.crag(x, y, r, h, p) for x, y, r, h in ((-2.4, 0.8, 1.0, 2.2), (2.6, 1.6, 1.1, 2.8), (1.4, -0.6, 0.7, 1.3))]
        [k.ball(r, (math.cos(a) * q, 1.4 + math.sin(a) * q, z), scale=(1.4, 1.3, 0.4), paint=MOSSY, sub=2, jitter=0.18) for a, q, z, r in ((0, 0, 7.3, 1.2), (1, 1.2, 7.2, 0.8), (3, 1.3, 7.2, 0.8), (4.8, 1.3, 7.15, 0.8), (4.4, 1.9, 4.2, 0.4), (5.4, 2.0, 2.6, 0.45), (3.6, 2.1, 3.4, 0.4))]; [k.vine([(math.cos(a) * 1.9, 1.4 + math.sin(a) * 1.9, 7.1), (math.cos(a) * 2.15, 1.4 + math.sin(a) * 2.15, 6.1), (math.cos(a) * 1.95, 1.4 + math.sin(a) * 1.95, 5.2)], 0.12, 0.04, every=9, spike=0.01, paint=MOSSY, n=4) for a in (3.6, 4.3, 5.0, 5.7)]
        for a, z, s in ((4.2, 2.2, 0.9), (5.2, 4.0, 0.8), (3.6, 5.0, 0.7), (4.8, 5.8, 0.6), (5.8, 1.6, 0.8)): m = k.mark(); [k.lathe([(0.12 * s, 0), (0.17 * s, 0.5 * s), (0.02, 0.95 * s)], (d, 0, 0), 5, crys) for d in (0,)]; k.lathe([(0.1 * s, 0), (0.12 * s, 0.3 * s), (0.02, 0.6 * s)], (0.2 * s, 0, 0), 5, crys); k.group(m, rot=(58, 0, 0)); k.group(m, rot=(0, 0, math.degrees(a) + 90)); k.group(m, loc=(math.cos(a) * 1.75, 1.4 + math.sin(a) * 1.75, z))
        for x, y, s in ((-2.8, -1.4, 1.0), (2.8, -1.6, 1.1), (-3.6, 2.6, 0.9)): k.cluster(x, y, 0, s, crys, 4, 0.5)
        Z = 9.6; k.lathe([(0.02, -0.9), (0.4, -0.5), (0.26, -0.1), (0.62, 0.2), (0.5, 0.6), (0.12, 0.9), (0.02, 1.5)], (0, 1.4, Z), 8, TGOLD); k.ball(0.42, (0, 1.4, Z + 0.15), paint=crys, sub=1)
        for t in (22, -26): m = k.mark(); k.tube([(math.cos(a) * 1.35, math.sin(a) * 1.35, 0) for a in (i / 18 * math.tau for i in range(19))], 0.06, crys, n=4, cap=False); k.group(m, rot=(t, t * 0.6, 0)); k.group(m, loc=(0, 1.4, Z + 0.1))
        k.flowpool(0.2, -2.2, 3.0, 1.2, 4, WATER, MOSSY); return k
    return f

def lifeblood():
    """The Lifeblood Pillar: jagged twin peaks of brown rock split by a cleft of glowing red crystal, red splinters in the grass."""
    k = North2('lm_lifeblood_cleft', 344); RC = Paint('#c82838', top='#f06070', dark=0.8, blotch=0.2, glow=('#c01828', 0.28))
    for x, y, r, h in ((-2.6, 2.4, 2.3, 7.4), (2.7, 2.8, 2.2, 6.6), (-4.6, 1.2, 1.5, 4.0), (4.6, 1.6, 1.4, 3.6), (-1.4, 4.4, 1.7, 5.4), (1.6, 4.8, 1.7, 5.8), (-5.8, 3.4, 1.2, 2.4)): k.crag(x, y, r, h, PILLB)
    for x, y, h, r, l in ((0, 2.4, 5.0, 0.55, 0.1), (-0.6, 1.8, 3.6, 0.42, -0.3), (0.7, 1.9, 3.9, 0.42, 0.35), (0.1, 1.0, 2.4, 0.34, 0), (-0.9, 0.8, 1.7, 0.28, -0.3), (1.0, 0.7, 1.8, 0.28, 0.4)): k.shard(x, y, h, r, (l, -0.1), RC)
    [k.cluster(x, y, z, s, RC, 5, 0.6) for x, y, z, s in ((-2.6, -1.6, 0, 1.0), (2.8, -1.8, 0, 0.9), (-4.4, -0.8, 0, 0.7), (5.4, -0.4, 0, 0.8), (0.3, -2.8, 0, 0.6))]; k.flowpool(0, -0.4, 2.2, 1.4, 3, Paint('#7a3034', top='#9a4448', dark=0.8, blotch=0.3), MOSSY); [k.ball(r, (x, y, z), scale=(1.4, 1.2, 0.4), paint=MOSSY, sub=2, jitter=0.14) for x, y, z, r in ((-4.6, 1.0, 3.6, 0.7), (4.6, 1.4, 3.3, 0.6), (-3.4, -0.4, 0.1, 0.9), (3.6, 0.0, 0.1, 0.8))]; return k

def makerdome():
    """The Makers' halls: a round titan hall of grey stone on gold-edged steps, fluted columns capped in gold, a bronze dome, a small
    columned porch with a gold pediment, runed lamps."""
    k = North2('lm_maker_rotunda', 345, TITAN); st = k.st; Y = 2.0; z = k.plinth(5.6, 3, 0.26, Y); m = k.mark(); k.rotunda(0, 0, 3.6, z, z + 3.6, 10, True, TITAN, TITB); k.group(m, loc=(0, Y, 0)); F = Y - 4.2
    [k.tcol(s * x, F, z, 2.9, 0.3) for s in (-1, 1) for x in (0.95, 1.75)]; k.box((4.6, 1.6, 0.4), (0, F + 0.3, z + 2.9), paint=TGOLD); k.prism([(-2.5, z + 3.3), (2.5, z + 3.3), (0, z + 4.5)], F - 0.4, F + 1.0, st.trim); k.prism([(-1.9, z + 3.45), (1.9, z + 3.45), (0, z + 4.25)], F - 0.5, F - 0.3, TGOLD); k.ball(0.26, (0, F - 0.52, z + 3.75), paint=TITB, sub=1); k.box((2.6, 1.2, z), (0, F, 0), paint=st.tones[1]); k.stair(0, F - 1.2, 3.0, 4, 0.19, 0.4)
    [k.tlamp(s * x, y, 1.5) for s in (-1, 1) for x, y in ((3.0, -3.6), (6.2, -0.4))]; m = k.mark(); k.runering(0, 0, 1.4, TITB, 6); k.group(m, loc=(0, -5.2, 0.02)); [k.box((0.9, 0.7, 0.4), (x, y, 0), rot=(0, 0, t), paint=st.tones[2]) for x, y, t in ((-5.4, -2.6, 20), (5.4, -3.0, 50), (-6.4, 4.0, 10))]; return k

def wgfortress():
    """Wintergrasp Fortress: a wall of rose-grey stone with round bronze-domed towers at its corners, gold-lipped arches, and the
    keep's own tower stepping up behind."""
    ST = Stone('#6e6064', '#625458', '#7c6e72', '#8e8084', '#504448', '#322a2e'); k = North2('lm_winter_fortress', 346, ST); st = k.st
    k.box((9.0, 1.1, 2.5), (0, 0, 0), paint=st.tones[0]); k.box((9.2, 1.4, 0.24), (0, 0, 2.46), paint=st.trim); k.box((9.22, 1.42, 0.1), (0, 0, 2.38), paint=TGOLD); [k.box((0.6, 0.3, 0.5), (-4.2 + 1.2 * i, -0.5, 2.7), paint=st.trim) for i in range(8)]; [k.box((0.5, 0.2, 2.2), (x, -0.62, 0.1), paint=st.trim) for x in (-3.3, -2.1, 2.1, 3.3)]
    for s in (-1, 1): k.rotunda(s * 5.4, -0.4, 1.7, 0, 3.0, 8, True, ST, VBLUE); k.rotunda(s * 5.4, 5.2, 1.5, 0, 2.6, 6, True, ST, VBLUE); k.box((1.0, 4.4, 2.2), (s * 5.4, 2.4, 0), paint=st.tones[1]); k.box((1.3, 4.4, 0.24), (s * 5.4, 2.4, 2.1), paint=TGOLD); k.rotunda(s * 1.9, -0.5, 0.9, 0, 3.6, 6, True, ST, VBLUE)
    k.prism([(-0.95, 0), (0.95, 0), (0.95, 1.7), (0, 2.5), (-0.95, 1.7)], -0.75, -0.3, VOID); [k.box((0.12, 0.12, 2.0), (x, -0.8, 0), paint=TGOLD) for x in (-0.6, -0.2, 0.2, 0.6)]; k.box((2.6, 0.5, 0.5), (0, -0.7, 2.7), paint=TGOLD)
    k.box((5.6, 4.0, 3.2), (0, 4.6, 0), paint=st.tones[1]); k.box((5.9, 4.3, 0.26), (0, 4.6, 3.18), paint=st.trim); k.box((5.92, 4.32, 0.1), (0, 4.6, 3.1), paint=TGOLD); [k.tcol(-2.4 + 1.2 * i, 2.5, 0.2, 2.9, 0.26, ST) for i in range(5)]; k.rotunda(0, 4.8, 2.0, 3.4, 6.2, 8, False, ST, VBLUE); k.rotunda(0, 4.8, 1.4, 6.2, 8.6, 8, True, ST, VBLUE)
    [k.elfbanner(s * 2.9, -1.8, 3.0, SBLUE) for s in (-1, 1)]; k.snowcap([(-3.4, -2.8, 0, 1.0), (3.8, -3.0, 0, 1.1), (-7.4, 1.8, 0, 1.0), (7.4, 1.6, 0, 1.0), (-2.0, 3.4, 3.4, 0.5)]); return k

def titanring():
    """The temples of the Storm Peaks and Wintergrasp's: an open ring of columns on a stone drum, a gold-leafed cornice all round, runes
    lit in the floor, a watcher's head above the way in."""
    k = North2('lm_titan_colonnade', 347, TITAN); st = k.st; Y = 1.4; z = k.plinth(5.8, 3, 0.36, Y); R = 4.3; N = 12
    for i in range(N): a = -math.pi / 2 + (i + 0.5) / N * math.tau; k.tcol(math.cos(a) * R, Y + math.sin(a) * R, z, 3.4, 0.38)
    # (The cornice: open to the sky, so a ring of blocks, not a lathe, which would cap it.)
    ring = [(math.cos(i / 24 * math.tau), math.sin(i / 24 * math.tau)) for i in range(24)]; prof = [(R - 0.6, 3.4), (R + 0.6, 3.4), (R + 0.75, 3.9), (R + 0.6, 4.4), (R - 0.5, 4.4)]; k.mesh([(c * q, Y + s * q, z + h) for c, s in ring for q, h in prof], [[i * 5 + j, ((i + 1) % 24) * 5 + j, ((i + 1) % 24) * 5 + (j + 1) % 5, i * 5 + (j + 1) % 5] for i in range(24) for j in range(5)], st.tones[2]); [k.hoop(R + q, z + h, 0.07, (0, Y)) for q, h in ((0.74, 3.86), (0.6, 4.4), (-0.52, 4.4))]
    for i in range(24): a = i / 24 * math.tau; c, s = math.cos(a), math.sin(a); k.fin([(c * (R + 0.7), Y + s * (R + 0.7), z + 3.9), (c * (R + 0.8), Y + s * (R + 0.8), z + 4.2)], [0.34, 0.05], [0.1, 0.05], TGOLD, side=(-s, c, 0))
    k.lathe([(1.5, z), (1.3, z + 0.3), (0.4, z + 0.5), (0.35, z + 1.4)], (0, Y, 0), 12, st.trim); k.ball(0.62, (0, Y, z + 1.9), paint=TITB, sub=2); m = k.mark(); k.runering(0, 0, 2.7, TITB, 8); k.group(m, loc=(0, Y, z + 0.02))
    k.box((2.4, 1.0, 1.7), (0, Y - R - 0.3, z + 4.0), paint=st.trim); k.ball(0.62, (0, Y - R - 0.8, z + 4.9), scale=(0.9, 0.7, 1.2), paint=st.tones[2], sub=2); [k.ball(0.1, (s * 0.22, Y - R - 1.2, z + 5.05), paint=TITB, sub=1) for s in (-1, 1)]; k.box((0.9, 0.4, 0.6), (0, Y - R - 1.0, z + 4.15), paint=TGOLD, taper=1.2); k.stair(0, Y - 7.0, 3.0, 4, 0.27, 0.42); [k.tlamp(s * 2.4, Y - 6.6, 1.5) for s in (-1, 1)]; k.snowcap([(-6.2, -1.6, 0, 1.0), (6.2, -1.4, 0, 1.0), (-2.4, Y + 2.4, z, 0.6)]); return k

def ulduar():
    """Ulduar: the titans' city, dark stone and gold in tier over tier, square blocks and round domed towers rising to one great dome,
    green-lit windows everywhere, a long stair up to its bronze doors."""
    k = North2('lm_ulduar_city', 348, TDARK); st = k.st
    for w, d, y, z, h in ((17.0, 8.0, 4.6, 0, 1.6), (13.0, 6.4, 5.2, 1.6, 1.8), (9.0, 5.0, 5.8, 3.4, 1.8)): k.box((w, d, h), (0, y, z), paint=st.tones[1], taper=0.97); k.box((w * 1.01, d * 1.01, 0.22), (0, y, z + h - 0.18), paint=st.trim); k.box((w * 1.015, d * 1.015, 0.09), (0, y, z + h - 0.28), paint=TGOLD); n = round(w / 1.3); [k.box((0.34, 0.12, h * 0.5), (-w * 0.45 + w * 0.9 * i / n, y - d * 0.495, z + h * 0.2), paint=TITG if i % 2 else st.foot) for i in range(n + 1) if abs(-w * 0.45 + w * 0.9 * i / n) > 1.4]
    for s in (-1, 1): k.rotunda(s * 7.6, 0.8, 1.5, 0, 3.6, 6, True, TDARK, TITG); k.rotunda(s * 5.2, 2.6, 1.2, 1.6, 6.0, 6, True, TDARK, TITG); k.rotunda(s * 3.4, 4.2, 1.1, 3.4, 8.2, 6, True, TDARK, TITG); m = k.mark(); k.house(1.7, 1.7, 0, 5.4, 4, at=(0, 0), nw=2, nd=2); k.box((2.0, 2.0, 0.3), (0, 0, 5.3), paint=TGOLD); k.hip(1.9, 1.9, 5.6, 1.1, TBRONZE, rows=2, tip=0.1, over=0.15); k.box((0.4, 0.1, 1.4), (0, -0.9, 2.8), paint=TITG); k.group(m, loc=(s * 6.8, 6.2, 1.6))
    k.rotunda(0, 5.8, 2.6, 5.2, 8.6, 10, True, TDARK, TITG, d=0.7); k.fin([(0, 5.8, 10.4), (0, 5.8, 12.4)], [0.4, 0.04], [0.4, 0.04], TGOLD)
    F = 1.7; k.box((4.0, 2.2, 4.4), (0, F, 0), paint=st.tones[0], taper=0.95); k.box((4.2, 2.4, 0.34), (0, F, 4.2), paint=TGOLD); k.prism([(-2.0, 4.5), (2.0, 4.5), (0, 5.7)], F - 1.1, F + 1.0, st.trim); k.prism([(-1.0, 1.4), (1.0, 1.4), (1.0, 3.2), (0.6, 3.8), (-0.6, 3.8), (-1.0, 3.2)], F - 1.2, F - 0.8, BRONZE); k.box((0.08, 0.1, 2.3), (0, F - 1.24, 1.4), paint=VOID); [k.ball(0.2, (s * 0.5, F - 1.24, 2.6), paint=TITG, sub=1) for s in (-1, 1)]; [k.tcol(s * 1.5, F - 1.2, 1.3, 2.9, 0.3, TDARK) for s in (-1, 1)]; k.stair(0, -3.2, 3.6, 8, 0.17, 0.44)
    for s in (-1, 1): k.tlamp(s * 2.6, -3.6, 2.0, TITG, TDARK); k.box((1.2, 1.2, 1.0), (s * 4.0, -1.8, 0), paint=st.trim); k.ball(0.6, (s * 4.0, -1.8, 2.0), scale=(0.9, 0.8, 1.6), paint=st.tones[2], sub=2); k.ball(0.32, (s * 4.0, -1.9, 3.1), paint=st.tones[2], sub=2)
    k.snowcap([(-9.0, 5.0, 0, 1.5), (9.2, 5.2, 0, 1.5), (-5.4, -2.6, 0, 1.0), (5.8, -2.8, 0, 1.0), (-4.2, 1.6, 1.6, 0.6), (4.0, 1.7, 1.6, 0.6)]); return k

def makerengine():
    """The Engine of the Makers: a carved polygon of stone round a shaft that drops into blue light, great metal hooks leaning over it,
    a slow gyre of rings hung above."""
    k = North2('lm_engine_shaft', 349, TITAN); st = k.st; Y = 1.0; n = 8; R = 4.2
    for i in range(n): a = -math.pi / 2 + i / n * math.tau; m = k.mark(); W = R * 2 * math.tan(math.pi / n); k.box((W * 1.16, 1.5 + 0.03 * (i % 2), 1.2), (0, 0, 0), paint=st.tones[i % 2]); k.box((W * 1.2, 1.7 + 0.04 * (i % 2), 0.26 + 0.03 * (i % 2)), (0, 0, 1.2), paint=st.trim); k.box((W * 0.7, 0.12, 0.6), (0, -0.76, 0.36), paint=TGOLD); k.box((W * 0.4, 0.14, 0.3), (0, -0.8, 0.5), paint=TITB); k.group(m, rot=(0, 0, math.degrees(a) + 90)); k.group(m, loc=(math.cos(a) * R, Y + math.sin(a) * R, 0))
    k.cyl(R * 0.92, R * 0.92, 0.3, (0, Y, 0), n=16, paint=VOID); k.cyl(R * 0.62, R * 0.62, 0.36, (0, Y, 0), n=16, paint=TITB); k.rays(0, Y, 0.3, 4.6, 0.6, TITB)
    for i in range(4): a = math.pi / 4 + i / 4 * math.tau; c, s = math.cos(a), math.sin(a); k.fin([(c * (R + 0.8), Y + s * (R + 0.8), 0), (c * (R + 1.2), Y + s * (R + 1.2), 2.6), (c * (R + 0.2), Y + s * (R + 0.2), 5.0), (c * (R - 1.6), Y + s * (R - 1.6), 5.8), (c * (R - 2.6), Y + s * (R - 2.6), 4.8)], [0.8, 0.8, 0.7, 0.5, 0.06], [0.8, 0.8, 0.7, 0.5, 0.06], FSTEEL, side=(-s, c, 0)); [k.ring(0.6, z, 0.16, (c * (R + q), Y + s * (R + q)), n=8, paint=TGOLD) for z, q in ((0.6, 0.88), (2.4, 1.16))]
    for r, t in ((2.5, 24), (1.9, -36), (1.3, 62)): m = k.mark(); k.tube([(math.cos(a) * r, math.sin(a) * r, 0) for a in (i / 18 * math.tau for i in range(19))], 0.17, TGOLD if r != 1.9 else FSTEEL, n=6, cap=False); k.group(m, rot=(t, t * 0.5, 0)); k.group(m, loc=(0, Y, 4.6))
    k.ball(0.55, (0, Y, 4.6), paint=TITB, sub=2); k.snowcap([(-5.8, -2.6, 0, 1.0), (5.8, -2.4, 0, 1.0)]); return k

def niffelem():
    """Dun Niffelem: the frost giants' town of leaning ice: teal shards tall as towers, an arch of ice for a gate, chains between them,
    a giant's stone seat, broad steps of snow."""
    k = North2('lm_niffelem_shards', 350); I2 = FROSTY
    for x, y, h, r, l in ((-5.4, 2.4, 7.4, 1.1, 1.6), (5.6, 2.0, 7.0, 1.1, -1.4), (-3.4, 5.4, 9.0, 1.2, 0.9), (3.0, 5.8, 8.4, 1.2, -1.0), (0, 7.2, 6.4, 1.2, 0.3), (-7.4, 0.2, 4.2, 0.8, 0.8), (7.4, -0.2, 4.0, 0.8, -0.8), (-6.4, 4.6, 5.4, 0.9, 0.4), (6.6, 4.4, 5.6, 0.9, -0.5)): k.shard(x, y, h, r, (l, -0.4), I2 if h > 5 else ICEL)
    for s in (-1, 1): k.fin([(s * 2.7, -1.8, -0.1), (s * 2.8, -1.8, 2.6), (s * 1.6, -1.8, 4.6), (s * -0.3, -1.8, 5.6)], [1.4, 1.2, 0.9, 0.2], [1.2, 1.0, 0.8, 0.2], I2, sharp=True); k.shard(s * 3.6, -2.0, 3.0, 0.6, (s * 0.6, 0), ICEL); [k.tube([(s * 2.9, -1.8, 3.6), (s * 3.8, -0.4, 2.8), (s * 4.7, 1.8, 4.6)], 0.14, IRON, n=5)]; k.tube([(s * 2.4, 5.2, 6.0), (s * 1.0, 5.0, 5.0), (0, 5.2, 5.4)], 0.14, IRON, n=5)
    k.icicles((-1.9, -1.9, 4.2), (-0.2, -1.9, 5.2), 5, 0.9); k.icicles((0.2, -1.9, 5.2), (1.9, -1.9, 4.2), 5, 0.9); [k.box((6.0 - 0.5 * i, 1.0, 0.26 * (i + 1)), (0, 1.0 + 0.9 * i, 0), paint=DRIFT) for i in range(4)]
    k.box((2.2, 1.6, 1.2), (0, 4.8, 1.0), paint=NROCK); k.box((2.4, 0.6, 3.0), (0, 5.6, 1.0), paint=NROCK, taper=0.8); [k.box((0.5, 1.6, 0.9), (s * 1.2, 4.7, 2.0), paint=NROCK) for s in (-1, 1)]; [k.cluster(x, y, 0, s, ICEL, 4, 0.5) for x, y, s in ((-1.8, -3.8, 0.7), (4.8, -3.2, 0.9), (-5.0, -3.0, 1.0))]; k.snowcap([(-3.2, 1.6, 0, 1.0), (3.4, 1.8, 0, 1.0), (6.0, -1.8, 0, 0.9)]); return k

def icebattle():
    """Thunderfall: giants and iron warriors caught by the frost in mid-blow, blue ice to the eyes."""
    k = North2('lm_frozen_war', 351)
    def giant(x, y, s, t, arm=60):
        m = k.mark(); k.ball(0.9, (0, 0, 2.7), scale=(1.25, 0.85, 1.0), paint=ICEDK, sub=2); k.ball(0.62, (0, 0.05, 1.75), scale=(1.1, 0.85, 0.8), paint=ICEDK, sub=2); k.ball(0.42, (0, -0.4, 3.6), paint=ICEL, sub=2); k.lathe([(0.36, 0), (0.24, -0.4), (0.03, -0.9)], (0, -0.62, 3.5), 6, ICEL); [k.box((0.13, 0.06, 0.07), (q * 0.16, -0.8, 3.64), paint=RUNEB) for q in (-1, 1)]
        for q in (-1, 1): k.tube([(q * 0.4, 0, 1.6), (q * 0.6, -0.3 * q, 0.8), (q * 0.6, 0.1 - 0.3 * q, 0)], [0.44, 0.36, 0.4], ICEDK, n=7); k.box((0.6, 0.9, 0.26), (q * 0.6, -0.15 - 0.3 * q, 0), paint=ICEDK)
        k.tube([(1.0, 0, 3.1), (1.7, -0.4, 3.6), (1.6, -0.9, 4.6)], [0.4, 0.34, 0.36], ICEDK, n=7); k.ball(0.4, (1.6, -0.95, 4.7), paint=ICEL, sub=1); k.tube([(1.6, 0.2, 4.4), (1.6, -2.0, 5.4)], 0.13, NROCK, n=5); k.box((0.8, 0.7, 1.2), (1.6, -2.1, 4.8), paint=NROCK); k.tube([(-1.0, 0, 3.1), (-1.7, -0.5, 2.4), (-1.5, -1.3, 2.0)], [0.4, 0.34, 0.36], ICEDK, n=7); k.icicles((-1.6, -0.5, 2.2), (-1.2, -0.2, 2.6), 3, 0.7, ICEL); k.group(m, scale=s, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    def dwarf(x, y, t):
        m = k.mark(); k.ball(0.42, (0, 0, 0.85), scale=(1.1, 0.85, 1), paint=GNSTEEL, sub=1); k.ball(0.25, (0, -0.05, 1.42), paint=ICEL, sub=1); [k.cyl(0.17, 0.15, 0.6, (q * 0.2, 0, 0), n=6, paint=GNSTEEL) for q in (-1, 1)]; [k.tube([(q * 0.42, 0, 1.05), (q * 0.6, -0.45, 1.1)], 0.13, GNSTEEL, n=5) for q in (-1, 1)]; k.tube([(0.6, -0.4, 0.6), (0.6, -0.6, 1.9)], 0.06, NROCK, n=4); k.box((0.5, 0.16, 0.36), (0.6, -0.62, 1.8), paint=FSTEEL); k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    giant(-3.4, 2.2, 1.25, 30); giant(3.8, 1.6, 1.15, -40); giant(0.6, 4.8, 1.0, 10)
    for x, y, t in ((-1.4, -0.4, -150), (0.4, 0.4, 170), (1.6, -1.0, 130), (-2.8, -1.6, -170), (3.2, -1.8, 150), (-0.4, -2.2, 190)): dwarf(x, y, t)
    [k.shard(x, y, h, 0.4, (l, 0.1)) for x, y, h, l in ((-6.0, 3.0, 2.6, -0.6), (-5.4, 0.2, 1.6, -0.3), (6.2, 2.8, 2.8, 0.6), (5.8, -0.4, 1.5, 0.4), (-2.0, 5.6, 2.2, -0.3))]; k.snowcap([(-4.4, -2.4, 0, 0.9), (4.8, -2.6, 0, 0.9), (0.6, -3.8, 0, 0.8), (0, 2.4, 0, 1.0)]); return k

def citadel():
    """Icecrown Citadel: a crown of black iron, blade behind blade climbing to a central spire, ribbed walls sweeping out to lesser
    blades, a barred gate glowing cold, ice at its feet."""
    k = North2('lm_icecrown_crown', 352, SAR); st = k.st; Y = 3.6
    k.lathe([(4.6, 0), (3.9, 1.6), (3.0, 4.4), (2.0, 6.4), (1.3, 7.4)], (0, Y, 0), 10, st.tones[1])
    for i in range(10): a = i / 10 * math.tau + math.pi / 10; c, s = math.cos(a), math.sin(a); k.fin([(c * 4.6, Y + s * 4.6, 0), (c * 3.6, Y + s * 3.6, 3.0), (c * 2.2, Y + s * 2.2, 6.4)], [0.8, 0.6, 0.3], [0.7, 0.6, 0.4], st.trim if i % 2 else SARE, side=(-s, c, 0))
    for r, z in ((4.1, 1.5), (3.2, 4.0), (2.2, 6.2)): k.ring(r, z, 0.34, (0, Y), n=10, paint=SARE)
    k.fin([(0, Y - 0.2, 6.6), (0, Y - 0.2, 10.0), (0, Y, 14.6)], [2.2, 1.5, 0.04], [1.5, 1.0, 0.04], st.tones[0], sharp=True)
    for s in (-1, 1): [k.blade(s * x, Y - y, z, h, s * l, w) for x, y, z, h, l, w in ((1.7, 0.2, 5.6, 6.0, 0.7, 1.2), (2.9, 0.4, 3.8, 5.6, 1.1, 1.1), (4.0, 0.2, 2.0, 5.0, 1.5, 1.1))]; k.ironwall((3.6, 1.2), (8.6, 0.2), 2.6) if s > 0 else k.ironwall((-8.6, 0.2), (-3.6, 1.2), 2.6); k.ribspire(s * 8.6, 0.4, 1.0, 6.2, tilt=(s * 1.2, 0)); k.ribspire(s * 6.0, 0.8, 0.9, 5.0, tilt=(s * 0.7, 0)); k.crag(s * 6.6, 5.6, 2.0, 5.0, ICEDK); k.brazier(s * 2.6, -3.4, 0.8, 0, SOULB, BLUEF2, FIRON)
    k.irongate(-1.8, 1.8, 3.8); k.prism([(-0.4, 5.0), (0.4, 5.0), (0.3, 7.4), (0, 8.2), (-0.3, 7.4)], Y - 2.7, Y - 2.0, SOULB); [k.box((3.6 - 0.2 * i, 0.44, 0.14 * (i + 1)), (0, -4.0 + 0.44 * i, 0), paint=st.tones[2]) for i in range(5)]; k.snowcap([(-4.6, -2.4, 0, 1.1), (4.8, -2.2, 0, 1.2), (-6.8, 5.0, 4.0, 0.9), (6.8, 5.0, 4.0, 0.9)]); [k.shard(x, y, h, 0.4, (l, 0)) for x, y, h, l in ((-5.8, -1.8, 1.8, -0.4), (6.2, -1.6, 1.6, 0.4))]; return k

def saronite():
    """Icecrown's gates (Aldur'thar, Corp'rethar, Mord'rethar): a long ribbed iron wall bristling with thin spines, a taller gate tower
    astride it with a cold flame in its head."""
    k = North2('lm_saronite_wall', 353, SAR); Y = 1.6; k.irongate(Y - 1.2, 2.0, 4.0); k.lathe([(2.2, 3.8), (1.7, 4.8), (1.6, 6.4), (2.1, 7.0), (1.4, 7.4)], (0, Y + 0.2, 0), 8, SAR.tones[0]); [k.ring(q, z, 0.26, (0, Y + 0.2), n=8, paint=SARE) for q, z in ((1.8, 4.8), (2.1, 7.0))]; k.lathe([(0.8, 7.2), (0.95, 7.9), (0.4, 9.0), (0.02, 10.2)], (0, Y + 0.2, 0), 7, SOULB); [k.rib([(math.cos(a) * 1.9, Y + 0.2 + math.sin(a) * 1.9, 6.8), (math.cos(a) * 2.7, Y + 0.2 + math.sin(a) * 2.7, 8.0), (math.cos(a) * 1.7, Y + 0.2 + math.sin(a) * 1.7, 10.2)], 0.36, SARE, 6) for a in (i / 6 * math.tau + 0.5 for i in range(6))]; k.box((0.5, 0.1, 1.0), (0, Y - 1.45, 5.2), paint=SOULB)
    for s in (-1, 1): (k.ironwall((2.2, Y), (6.4, Y - 0.4), 3.0), k.ironwall((6.4, Y - 0.4), (10.2, Y - 1.8), 3.0)) if s > 0 else (k.ironwall((-6.4, Y - 0.4), (-2.2, Y), 3.0), k.ironwall((-10.2, Y - 1.8), (-6.4, Y - 0.4), 3.0)); k.ribspire(s * 6.4, Y - 0.4, 1.1, 7.2); k.ribspire(s * 10.2, Y - 1.8, 1.0, 6.2); k.brazier(s * 2.8, -2.8, 0.8, 0, SOULB, BLUEF2, FIRON)
    k.snowcap([(-5.0, -2.0, 0, 1.0), (5.2, -2.0, 0, 1.0), (0, 4.6, 0, 1.4)]); k.skull(-4.4, -3.2, 0, 0.36, 20); return k

def shadowvault():
    """The Shadow Vault: one tall black spire, rows of fins stacked up its length, walls of fins standing round its yard, a railed
    bridge up to its door."""
    k = North2('lm_shadow_vault', 354, SAR); st = k.st; Y = 2.8; q = [(2.6, 0), (2.1, 1.4), (1.8, 3.0), (1.5, 4.8), (1.2, 6.6), (0.9, 8.2)]
    k.lathe(q, (0, Y, 0), 8, st.tones[1])
    for i, (r, z) in enumerate(q[1:]):
        k.ring(r * 1.04, z, 0.28, (0, Y), n=8, paint=SARE)
        for j in range(8): a = j / 8 * math.tau + (i % 2) * math.pi / 8; c, s = math.cos(a), math.sin(a); k.fin([(c * r * 0.95, Y + s * r * 0.95, z - 0.2), (c * (r + 0.7), Y + s * (r + 0.7), z + 0.5), (c * (r + 0.5), Y + s * (r + 0.5), z + 1.5)], [0.6, 0.5, 0.03], [0.24, 0.2, 0.03], st.trim, side=(-s, c, 0))
    k.fin([(0, Y, 8.0), (0, Y, 9.8), (0, Y, 12.2)], [1.6, 1.0, 0.03], [1.2, 0.7, 0.03], st.tones[0], sharp=True); k.prism([(-0.7, 0.8), (0.7, 0.8), (0.7, 2.2), (0, 3.0), (-0.7, 2.2)], Y - 2.7, Y - 1.6, VOID); k.prism([(-0.45, 0.8), (0.45, 0.8), (0.45, 2.0), (0, 2.6), (-0.45, 2.0)], Y - 2.76, Y - 2.4, SOULB); [k.box((0.36, 0.1, 0.9), (0, Y - r * 0.98, z), paint=SOULB) for r, z in ((1.65, 3.7), (1.35, 5.5))]
    [k.box((1.9, 0.5, 0.2), (0, -3.6 + 0.5 * i, 0.08 + 0.12 * i), paint=st.tones[2]) for i in range(8)]; [k.tube([(s * 0.95, -3.7, 0.8), (s * 0.95, -0.1, 1.6)], 0.1, SARE, n=5) for s in (-1, 1)]; [k.spike((s * 0.95, -3.6 + 0.9 * i, 0.2 + 0.2 * i), (s * 0.15, 0, 1), 1.0, 0.12, SARE) for s in (-1, 1) for i in range(4)]
    for i in range(13): a = math.radians(-34 + 248 * i / 12); c, s = math.cos(a), math.sin(a); k.fin([(c * 5.6, Y + s * 4.8, 0), (c * 6.0, Y + s * 5.2, 1.5), (c * 5.5, Y + s * 4.7, 3.0 + 0.7 * (i % 2))], [1.2, 0.9, 0.05], [0.4, 0.34, 0.04], st.trim if i % 2 else st.tones[2], side=(-s, c, 0))
    k.snowcap([(-4.0, -2.4, 0, 1.0), (4.2, -2.2, 0, 1.0), (-7.0, 1.6, 0, 0.9), (7.0, 1.8, 0, 0.9)]); [k.brazier(s * 2.6, -1.4, 0.7, 0, SOULB, BLUEF2, FIRON) for s in (-1, 1)]; return k

def ctree(k, x, y, h, r, big=False):
    k.tube(spline([(x, y, -0.1), (x + 0.1 * h * (0.4 if big else 1) * (1 if x < 0 else -1), y, h * 0.36), (x, y, h * 0.66)], 3), [r * 1.3, r * 1.05, r * 0.88, r * 0.76, r * 0.66, r * 0.56, r * 0.46], CTREE, n=8)
    for i in range(7 if big else 4):
        a = i * 2.4 + x; c, s = math.cos(a), math.sin(a); L = h * (0.4 if big else 0.32); z = h * (0.46 + 0.05 * (i % 4)); p = [(x, y, z), (x + c * L * 0.6, y + s * L * 0.6, z + h * 0.16), (x + c * L, y + s * L, z + h * 0.24)]; k.tube(p, [r * 0.46, r * 0.3, 0.05], CTREE, n=5)
        for q in p[1:]: k.cluster(q[0], q[1], q[2] - h * 0.05, h * (0.2 if big else 0.26), CLEAF, 4 if big else 3, 0.9)
    k.cluster(x, y, h * 0.6, h * (0.34 if big else 0.36), CLEAF, 7 if big else 5, 0.8)
def crystalgrove():
    """The Unbound Thicket: a great tree turned to glowing crystal over a grove of smaller lilac ones, splinters of it in the grass."""
    k = North2('lm_crystal_grove', 355); ctree(k, 0, 2.2, 9.0, 0.8, True); [k.fin([(math.cos(a) * 0.7, 2.2 + math.sin(a) * 0.7, 1.2), (math.cos(a) * 1.7, 2.2 + math.sin(a) * 1.6, 0.4), (math.cos(a) * 2.7, 2.2 + math.sin(a) * 2.4, -0.1)], [0.6, 0.5, 0.05], [0.5, 0.4, 0.05], CTREE, side=(-math.sin(a), math.cos(a), 0)) for a in (i / 6 * math.tau + 0.4 for i in range(6))]
    for x, y, h in ((-4.6, 0.8, 4.2), (4.8, 0.6, 4.6), (-3.6, 5.2, 4.8), (4.0, 5.6, 4.4), (-6.4, 3.4, 3.8), (6.6, 3.2, 3.8)): ctree(k, x, y, h, 0.32)
    [k.cluster(x, y, 0, s, CGLOW, 4, 0.5) for x, y, s in ((-2.4, -1.4, 0.8), (2.2, -1.8, 0.9), (0.2, -2.8, 0.6), (-5.4, -1.6, 0.6), (5.6, -1.6, 0.7))]; return k
def azurefront():
    """The Azure Front: rune-cut slabs floating over the crystal wood, blue crystals fixed on them, lilac trees round about."""
    k = North2('lm_azure_front', 356, NEXUS)
    for x, y, z, r in ((0, 2.2, 1.6, 2.4), (-4.0, 0.6, 3.0, 1.5), (4.2, 1.2, 2.4, 1.6), (0.6, 5.4, 4.2, 1.5)): k.floater(x, y, z, r, VICE, 0.7); k.cyl(r * 0.9, r * 0.9, 0.24, (x, y, z + r * 0.12), n=8, paint=NEXUS.trim); m = k.mark(); k.runering(0, 0, r * 0.66, RUNEV, 6); k.group(m, loc=(x, y, z + r * 0.12 + 0.24)); k.lathe([(0.3, 0), (0.16, 0.4), (0.3, 0.7)], (x, y, z + r * 0.12 + 0.2), 6, WGOLD); k.lathe([(0.02, 0.8), (0.36 * r ** 0.5, 1.5), (0.02, 2.7)], (x, y, z + r * 0.12), 6, RUNEB)
    for x, y, h in ((-5.8, 3.6, 4.4), (6.2, 4.0, 4.4), (-3.4, 6.2, 5.0)): ctree(k, x, y, h, 0.32)
    k.flowpool(0, 1.8, 3.4, 2.4, 3, Paint('#5a58a0', top='#7a78c4', dark=0.8, blotch=0.3, glow=('#4c48a0', 0.12)), VICE); return k

def silverspire(name, seed, cloth):
    """An elven tower of the Crystalsong: pale lilac stone, round and fluted, a gold-ribbed dome, a balcony, long banners (blue for
    Windrunner's, red for the Sunreavers')."""
    def f():
        k = North2(name, seed, SILV); st = k.st; X, Y = 0, 2.0; k.cyl(2.7, 2.6, 0.4, (X, Y, 0), n=16, paint=st.foot); k.lathe([(2.0, 0.4), (1.55, 1.0), (1.3, 4.4), (1.9, 5.2), (1.95, 5.5)], (X, Y, 0), 16, st.tones[0]); [k.fin([(X + math.cos(a) * 1.98, Y + math.sin(a) * 1.98, 0.4), (X + math.cos(a) * 1.5, Y + math.sin(a) * 1.5, 1.6), (X + math.cos(a) * 1.36, Y + math.sin(a) * 1.36, 4.4), (X + math.cos(a) * 1.96, Y + math.sin(a) * 1.96, 5.3)], [0.26] * 4, [0.2] * 4, st.trim, side=(-math.sin(a), math.cos(a), 0)) for a in (i / 10 * math.tau for i in range(10))]; [k.ring(q, z, 0.2, (X, Y), n=16, paint=SGOLD) for q, z in ((1.62, 1.1), (1.98, 5.4))]
        k.lathe([(1.3, 5.5), (1.25, 6.9), (1.65, 7.1)], (X, Y, 0), 12, st.tones[2]); [k.prism([(X + x - 0.2, 5.8), (X + x + 0.2, 5.8), (X + x + 0.2, 6.4), (X + x, 6.7), (X + x - 0.2, 6.4)], Y - 1.3 + abs(x) * 0.3, Y - 0.8, LIGHTY) for x in (-0.62, 0, 0.62)]; k.lathe([(1.75, 7.0), (1.7, 7.6), (1.2, 8.3), (0.5, 8.8), (0.2, 9.2), (0.05, 10.6)], (X, Y, 0), 12, SROOF); [k.tube([(X + math.cos(a) * 1.76, Y + math.sin(a) * 1.76, 7.1), (X + math.cos(a) * 1.24, Y + math.sin(a) * 1.24, 8.3), (X + math.cos(a) * 0.24, Y + math.sin(a) * 0.24, 9.2)], 0.09, SGOLD, n=5) for a in (i / 8 * math.tau for i in range(8))]
        k.prism([(-0.6, 0.4), (0.6, 0.4), (0.6, 1.9), (0, 2.7), (-0.6, 1.9)], Y - 2.1, Y - 1.4, VOID); [k.fin([(s * 0.75, Y - 2.1, 0.4), (s * 0.75, Y - 2.1, 2.0), (0, Y - 2.1, 3.0)], [0.22] * 3, [0.3] * 3, SGOLD) for s in (-1, 1)]; k.fin([(0, Y - 2.0, 5.2), (0, Y - 1.7, 4.0), (0, Y - 1.75, 3.2)], [0.9, 0.86, 0.3], [0.06] * 3, cloth); [k.box((2.0 - 0.0 * i, 0.36, 0.13 * (3 - i)), (0, Y - 2.75 - 0.36 * i, 0), paint=st.trim) for i in range(3)]; [k.elfbanner(s * 2.4, -1.6, 3.2, cloth) for s in (-1, 1)]
        for s in (-1, 1): k.canopy(s * 3.9, 0.8, 1.7, 1.4, 1.7, cloth, s * -16); k.cluster(s * 4.0, 3.6, 0, 1.0, CLEAF, 5, 0.6)
        return k
    return f

def wgwatch():
    """A tower of Wintergrasp: a two-storey round titan tower, dark stone lipped in gold, a columned gallery above an arched one, a red
    banner down its face, ramps at its foot."""
    ST = Stone('#5a5058', '#4e464c', '#685c64', '#7a6e74', '#40383e', '#282226'); k = North2('lm_winter_tower', 359, ST); st = k.st; Y = 1.8; k.cyl(3.8, 3.6, 0.5, (0, Y, 0), n=16, paint=st.foot); k.hoop(3.65, 0.5, 0.08, (0, Y)); k.rotunda(0, Y, 2.8, 0.5, 4.2, 8, False, ST, VBLUE); k.cyl(3.3, 3.2, 0.3, (0, Y, 4.2), n=16, paint=st.trim); k.rotunda(0, Y, 2.0, 4.5, 7.4, 8, False, ST, VBLUE); k.cyl(2.6, 2.5, 0.3, (0, Y, 7.4), n=16, paint=st.tones[2]); k.hoop(2.55, 7.5, 0.08, (0, Y))
    [k.box((0.5, 0.4, 0.6), (math.cos(a) * 2.35, Y + math.sin(a) * 2.35, 7.7), rot=(0, 0, math.degrees(a) + 90), paint=st.trim) for a in (i / 10 * math.tau for i in range(10))]; k.brazier(0, Y, 1.0, 7.6, FIRE, FIRE_Y, IRON); k.fin([(0, Y - 3.35, 4.3), (0, Y - 3.4, 3.2), (0, Y - 3.35, 2.4)], [0.9, 0.9, 0.36], [0.06] * 3, REDCLOTH); k.box((2.0, 2.6, 0.2), (0, Y - 4.6, 0.12), rot=(9, 0, 0), paint=st.tones[2])
    for s in (-1, 1): k.box((0.7, 3.4, 1.0), (s * 3.9, Y - 0.6, 0), rot=(0, 0, s * 12), paint=st.tones[1]); k.box((0.8, 3.5, 0.2), (s * 3.9, Y - 0.6, 0.95), rot=(0, 0, s * 12), paint=st.trim); k.rock(0.6, (s * 4.8, -2.0, 0), paint=st.tones[0], sub=1)
    k.snowcap([(-4.4, 3.6, 0, 1.0), (4.6, 3.4, 0, 1.0), (-2.4, -3.0, 0, 0.8)]); return k

def giantrocks():
    """Giants' Run and the Boulder Hills: tall pale leaning stones like broken teeth, round grey boulders in heaps, a burnt stump."""
    k = North2('lm_giant_stones', 360)
    for x, y, h, r, l in ((-3.0, 1.6, 4.6, 1.1, 0.5), (-1.8, 2.6, 2.4, 0.7, 0.3), (4.0, 3.2, 3.6, 1.0, -0.6), (0.6, 5.6, 5.2, 1.2, 0.3), (-6.4, 3.4, 2.8, 0.8, -0.3), (6.4, 0.2, 2.2, 0.7, 0.4)): k.shard(x, y, h, r, (l, 0.1), CROCK)
    for x, y, r in ((2.4, 0.4, 1.2), (3.6, -0.6, 0.8), (2.0, -0.9, 0.6), (2.8, 0.2, 0.7), (-4.4, -1.8, 1.0), (-5.4, -1.0, 0.7), (-3.4, -2.2, 0.55), (5.8, 3.8, 1.0), (-0.4, 2.2, 0.8)): k.ball(r, (x, y, r * 0.62), scale=(1.1, 1, 0.9), paint=NROCK, sub=2, jitter=r * 0.12)
    k.ball(0.8, (2.6, -0.2, 1.9), paint=NROCK, sub=2, jitter=0.1); k.stump(-0.8, -2.0, 0.6, 1.0); k.stump(5.0, -2.6, 0.45, 0.6); [k.flowpool(x, y, 0.7, 1.1, i, EARTH, MOSSY) for i, (x, y) in enumerate(((0.4, -0.4), (-1.6, 0.4), (0.2, -3.8), (-2.2, -3.6)))]; return k

GW, GY, GN, GB = Paint('#b8d0f0', top='#e8f4ff', dark=0.9, blotch=0.1, glow=('#88a8e0', 0.26)), Paint('#e8b838', top='#ffe080', dark=0.9, blotch=0.1, glow=('#d89818', 0.28)), Paint('#58c848', top='#a0f090', dark=0.9, blotch=0.1, glow=('#38a828', 0.28)), Paint('#4898e8', top='#98c8ff', dark=0.9, blotch=0.1, glow=('#2878d8', 0.28))
ALL2 = { 'icearch': icearch, 'crystalvice': lambda: icearch('lm_crystal_vice', 361, False), 'nexus': nexus, 'enkilah': enkilah, 'wyrmrest': wyrmrest, 'galakrond': galakrond, 'sindragosa': sindragosa, 'naxxramas': naxxramas, 'nerub': nerub, 'emerald': emerald, 'greattree': greattree, 'ruby': ruby, 'azure': azure, 'obsidian': obsidian, 'bronze': bronze, 'angrathar': angrathar, 'ancientlift': ancientlift,
    'gundrak': gundrak, 'trollspire': trollspire, 'anguish': anguish, 'argent': argent, 'glimmer': pillar('lm_glimmer_rock', 340, GW), 'sun': pillar('lm_sun_rock', 341, GY), 'moss': pillar('lm_moss_rock', 342, GN), 'sky': pillar('lm_sky_rock', 343, GB, True), 'lifeblood': lifeblood, 'makerdome': makerdome, 'wgfortress': wgfortress, 'titanring': titanring, 'ulduar': ulduar, 'makerengine': makerengine,
    'niffelem': niffelem, 'icebattle': icebattle, 'citadel': citadel, 'saronite': saronite, 'shadowvault': shadowvault, 'crystalgrove': crystalgrove, 'azurefront': azurefront, 'silverblue': silverspire('lm_windrunner_spire', 357, SBLUE), 'silverred': silverspire('lm_sunreaver_spire', 358, SRED), 'wgwatch': wgwatch, 'giantrocks': giantrocks }
if __name__ == '__main__':
    for n, f in ALL2.items():
        if not WANT or n in WANT: f().export(OUT)
