# The dwarves' and gnomes' landmarks, rebuilt from WoW's own pictures (Steve 2026-12-24, batch 3): the keep in the cliff behind its
# war gate (Dun Garok, Angor Fortress, Thorium Point's gate), the tunnel gate in the snow (Coldridge Pass, the North Gate), the
# gnomes' domed surface tower (Gnomeregan) and the stone lodge under the drifts (Misty Pine Refuge). On human.py's kit.
#
#   python scripts/blender/lm_dwarven.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from human import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
DWARF = Stone('#8a847a', '#7a746a', '#98928a', '#a8a298', '#645f58', '#48443f'); ASH = Stone('#7a6a5e', '#6b5c52', '#87766a', '#978676', '#574a42', '#3c332e'); FROST = Stone('#8a92a0', '#7a8290', '#98a0ac', '#a8b0ba', '#636b7a', '#484f5c')
STEEL = P('#4c5562', '#677282', 0.7, 0.2); STEEL_L = P('#6a7584', '#8894a2', 0.72, 0.2); LIT = Paint('#ffb838', dark=1.0, glow=('#e08a18', 0.3)); SNOW = Paint('#ccd6de', top='#eef3f6', dark=0.8, blotch=0.1, smooth=True)
BRASS = P('#a87a2c', '#c8983e', 0.72, 0.25, var='#94692a'); PLATE = P('#6c7a84', '#8896a0', 0.7, 0.25, var='#5e6a74'); CREAM = P('#a89c80', '#beb296', 0.78, 0.2); NAVY = P('#2c3a6c', '#3c4c86', 0.8, 0.15)

class Dwarf(Human):
    def knot(self, w, x, y, z, h=0.42, axis=0):
        """A band of plaited knotwork along a wall face at y."""
        self.box((w, 0.2, h), (x, y, z), paint=self.st.foot); n = max(3, round(w / 0.55)); p = w / n
        for i in range(n):
            for s in (-1, 1): self.box((p * 0.98, 0.1 + 0.05 * (s > 0), h * 0.24), (x - w / 2 + p * (i + 0.5), y - 0.12, z + h * 0.38), rot=(0, s * 24, 0), paint=self.st.trim)
    def rtower(self, x, y, z0, h, r, n=8, up=2):
        """A round tower grown out of the rock: a tapering shaft, slit windows leaning under a flared, knot-banded head."""
        st = self.st; self.cyl(r * 1.12, r * 0.92, h, (x, y, z0), n=n, paint=st.tones[0], rot=(0, 0, 180 / n)); z = z0 + h
        self.cyl(r * 0.95, r * 1.08, h * 0.0 + 1.35, (x, y, z), n=n, paint=st.tones[2], rot=(0, 0, 180 / n)); self.cyl(r * 1.2, r * 1.2, 0.5, (x, y, z + 1.3), n=n, paint=st.trim, rot=(0, 0, 180 / n)); self.cyl(r * 1.08, r * 1.0, 0.18, (x, y, z + 1.8), n=n, paint=st.foot, rot=(0, 0, 180 / n))
        for i in range(n):
            q = self.mark(); d = r * math.cos(math.pi / n) * 1.0; w = 2 * r * math.tan(math.pi / n)
            for s in (-0.24, 0.24): self.box((w * 0.32, 0.14, 1.0), (s * w, -d - 0.05, z + 0.12), rot=(-7, 0, 0), paint=STEEL); self.box((w * 0.17, 0.2, 0.76), (s * w, -d - 0.07, z + 0.22), rot=(-7, 0, 0), paint=LIT)
            for s in (-1, 1): self.box((w * 0.5, 0.08, 0.1), (s * w * 0.22, -r * 1.2 * math.cos(math.pi / n) - 0.03, z + 1.48), rot=(0, s * 26, 0), paint=st.foot)
            self.group(q, rot=(0, 0, 360 / n * i)); self.group(q, loc=(x, y, 0))
    def crag(self, x, y, r, h, paint, snow=0.0):
        """A shoulder of the mountain: a broad broken-sided spur, sheer to the front, its top lying back; `snow` is how far down it's white."""
        n = 9; j = [self.r.uniform(0.86, 1.16) for _ in range(n)]; prof = ((-0.3, 1.2), (h * 0.22, 1.1), (h * 0.5, 0.98), (h * 0.76, 0.8), (h * 0.93, 0.52), (h, 0.2)); L = len(prof)
        lean = self.r.uniform(-0.5, 0.5); v = [(x + lean * z / h + math.cos((i + 0.3 * (l % 2)) / n * math.tau) * r * q * j[i], y + 0.1 * z + math.sin((i + 0.3 * (l % 2)) / n * math.tau) * r * q * j[i], z + (self.r.uniform(-0.05, 0.05) * h if 0 < l < L - 1 else 0)) for l, (z, q) in enumerate(prof) for i in range(n)]
        self.mesh(v, [list(range(n))[::-1], list(range((L - 1) * n, L * n))] + [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(L - 1) for i in range(n)], paint)
        if snow:
            k = 3; w = [(a, b, c) for a, b, c in v[k * n:]]; cx = x + lean; cy = y + 0.1 * h
            low = [(cx + (a - cx) * 1.05, cy + (b - cy) * 1.05, c - (snow * h * (0.35 if i % 2 else 0.1))) for i, (a, b, c) in enumerate(w[:n])]; up = [(cx + (a - cx) * 1.07, cy + (b - cy) * 1.07, c + 0.16) for a, b, c in w]
            u = low + up; m = 4; self.mesh(u, [list(range(n))[::-1], list(range((m - 1) * n, m * n))] + [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(m - 1) for i in range(n)], SNOW)
    def snow(self, spots):
        for x, y, z, r, k in spots: self.ball(r, (x, y, z), scale=(1.5, 1.1, k), paint=SNOW, sub=2, jitter=r * 0.06)
    def crates(self, spots):
        for x, y, s, t in spots: self.box((s, s, s * 0.9), (x, y, 0), rot=(0, 0, t), paint=OLDWOOD); self.box((s * 1.06, s * 1.06, 0.1), (x, y, s * 0.8), rot=(0, 0, t), paint=TIMBER)
    def keg(self, x, y, s=0.5): self.cyl(s * 0.8, s, s * 0.9, (x, y, 0), n=10, paint=TIMBER); self.cyl(s, s * 0.8, s * 0.9, (x, y, s * 0.9), n=10, paint=TIMBER); [self.cyl(s * 0.98, s * 0.98, 0.09, (x, y, z), n=10, paint=IRON) for z in (s * 0.4, s * 1.3)]

def keep(name, st, rock, seed, snow=False):
    """Dun Garok's front: a war gate of slanted steel piers and knotted stone with a mortar over it, lit slit-windowed round towers
    standing out of the cliff at every height behind."""
    k = Dwarf(name, seed, st); RK = Paint(rock[0], top=rock[1], dark=0.5, blotch=0.4, var=rock[2])
    for x, y, r, h in ((-7.0, 2.6, 2.3, 4.6), (-4.6, 4.8, 3.2, 7.2), (-1.2, 6.0, 3.7, 9.6), (2.8, 5.8, 3.6, 8.4), (5.8, 4.4, 3.0, 6.4), (7.6, 2.2, 2.0, 3.8), (0, 3.6, 3.4, 4.6)): k.crag(x, y, r, h, RK, 0.3 if snow else 0)
    k.rtower(-4.7, 2.2, 0, 4.6, 1.25); k.rtower(-1.9, 3.4, 0, 6.6, 1.35); k.rtower(1.9, 3.6, 0, 5.6, 1.45); k.rtower(4.9, 2.4, 0, 3.6, 1.35)
    # The gate.
    k.prism([(-3.3, 0), (3.3, 0), (3.0, 3.0), (-3.0, 3.0)], -1.6, 1.6, st.tones[1]); k.knot(6.3, 0, -1.62, 2.7, 0.5); k.box((6.4, 3.4, 0.2), (0, 0, 3.15), paint=st.trim)
    k.prism([(-1.55, 0), (1.55, 0), (1.55, 1.9), (1.0, 2.55), (-1.0, 2.55), (-1.55, 1.9)], -2.0, -1.4, STEEL); k.prism([(-1.1, 0), (1.1, 0), (1.1, 1.55), (0.8, 1.7), (-0.8, 1.7), (-1.1, 1.55)], -2.06, -1.2, VOID)
    for i in range(4): k.box((0.32, 0.14, 0.42), (-0.78 + i * 0.52, -2.06, 1.88), paint=STEEL_L)
    for s in (-1, 1):
        for x, h, w in ((2.75, 4.4, 1.0),): m = k.mark(); k.box((w, 0.55, h), (0, 0, 0), paint=STEEL); [k.box((w * 0.2, 0.2, h * 0.94), (q * w * 0.42, -0.3, h * 0.03), paint=STEEL_L) for q in (-1, 1)]; [k.box((w * 1.05, 0.22, 0.26), (0, -0.32, z * h), paint=STEEL_L) for z in (0.12, 0.5, 0.86)]; [k.ball(0.09, (q * w * 0.42, -0.44, z * h + 0.13), paint=IRON, sub=1) for q in (-1, 1) for z in (0.12, 0.5, 0.86)]; k.group(m, rot=(-14, s * -7, 0)); k.group(m, loc=(s * x, -2.35, 0))
        m = k.mark(); k.box((0.55, 0.4, 2.0), (0, 0, 0), paint=STEEL); k.box((0.66, 0.46, 0.2), (0, 0, 0.4), paint=STEEL_L); k.box((0.66, 0.46, 0.2), (0, 0, 1.4), paint=STEEL_L); k.group(m, rot=(-12, s * 8, 0)); k.group(m, loc=(s * 1.15, -0.6, 3.2))
        k.box((1.0, 1.5, 0.75), (s * 2.6, -3.6, 0), paint=st.tones[2]); k.box((0.85, 0.9, 0.3), (s * 2.6, -3.8, 0.75), paint=STEEL); k.box((0.5, 0.55, 0.08), (s * 2.6, -3.8, 1.04), paint=LIT); k.torch(s * 4.0, -2.4) if hasattr(k, 'torch') else None
        k.box((1.7, 2.6, 1.6), (s * 4.4, -0.2, 0), paint=st.tones[0]); k.box((1.8, 2.7, 0.24), (s * 4.4, -0.2, 1.6), paint=st.trim); k.box((0.8, 0.2, 0.4), (s * 4.4, -1.52, 0.8), paint=LIT)
    k.cyl(1.0, 0.85, 0.7, (0, -0.4, 3.2), n=12, paint=STEEL); m = k.mark(); k.cyl(0.62, 0.55, 1.5, (0, 0, 0), n=12, paint=IRON); k.ring(0.72, 1.35, 0.26, n=12, paint=STEEL_L); k.disc(0.46, (0, 0, 1.63), n=12, paint=VOID); k.group(m, rot=(20, 0, 0)); k.group(m, loc=(0, -0.3, 3.7))
    for i in range(6):
        for j in range(3): k.box((0.86, 0.72, 0.09 + k.r.random() * 0.05), ((j - 1) * 0.9, -2.7 - i * 0.76, 0), rot=(0, 0, k.r.uniform(-4, 4)), paint=st.tones[(i + 2 * j) % 3])
    k.crates([(4.6, -3.0, 0.8, 12), (5.4, -2.5, 0.65, -14)]); k.keg(-4.4, -3.2, 0.5); k.keg(-5.2, -2.6, 0.5)
    if snow: k.snow([(-6.6, -1.6, 0, 1.4, 0.3), (6.8, -1.4, 0, 1.4, 0.3)])
    return k

def tunnel():
    """Coldridge's gate: two square knot-topped piers hung with hammer shields, a pointed arch of plaited stone between them, snow deep
    on its head, the mountain behind; a round bunker, and the wreck of a wagon and an axle in the drift before it."""
    k = Dwarf('lm_coldridge_gate', 92, Stone('#90948f', '#80847f', '#9ea29a', '#b0b2a6', '#686c6a', '#4a4e50')); st = k.st; RK = Paint('#6c6a66', top='#928e86', dark=0.5, blotch=0.4)
    for x, y, r, h in ((-7.2, 3.4, 2.2, 4.4), (-4.4, 4.8, 3.3, 7.0), (-0.6, 5.8, 3.7, 9.0), (3.4, 5.4, 3.4, 7.4), (6.4, 4.2, 2.8, 5.2)): k.crag(x, y, r, h, RK, 0.4)
    k.box((5.6, 2.0, 4.0), (-1.0, 1.2, 0), paint=st.tones[0]); k.knot(3.0, -1.0, 0.18, 3.4, 0.45); k.box((5.8, 2.2, 0.26), (-1.0, 1.2, 3.95), paint=st.trim)
    for s in (-1, 1): X = -1.0 + s * 2.5; k.box((1.6, 2.5, 4.4), (X, 0.8, 0), paint=st.tones[2], taper=0.94); k.box((1.95, 2.8, 0.5), (X, 0.8, 0), paint=st.foot); k.box((1.85, 2.7, 0.55), (X, 0.8, 4.3), paint=st.trim); k.knot(1.5, X, -0.52, 4.36, 0.4); k.cyl(0.55, 0.55, 0.14, (X, -0.48, 2.75), rot=(90, 0, 0), n=14, paint=P('#8a2c22', '#a43c2e')); k.cyl(0.4, 0.4, 0.2, (X, -0.5, 2.75), rot=(90, 0, 0), n=14, paint=IRON); k.box((0.12, 0.14, 0.6), (X, -0.72, 2.42), paint=GOLD); k.box((0.42, 0.16, 0.2), (X, -0.72, 2.9), paint=GOLD); k.snow([(X, 0.8, 4.85, 0.95, 0.4)])
    arch = [(math.cos(t) * 1.25, 1.7 + math.sin(t) * 1.7) for t in [math.pi * i / 10 for i in range(11)]]; k.prism([(-1.0 + a, b) for a, b in [(-1.25, 0), (1.25, 0)] + arch], 0.12, 1.0, VOID)
    for i in range(10):
        a, b = arch[i], arch[i + 1]; x, z = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; k.box((0.42, 0.44, 0.62), (-1.0 + x * 1.13, 0.05, 1.7 + (z - 1.7) * 1.1 - 0.3), rot=(0, 90 - math.degrees(math.atan2(z - 1.7, x)), 0), paint=STEEL if i % 2 else st.trim)
    for s in (-1, 1): [k.box((0.42, 0.44, 0.82), (-1.0 + s * 1.42, 0.05, z), paint=STEEL if z else st.trim) for z in (0, 0.85)]
    k.snow([(-1.0, 1.2, 4.25, 1.6, 0.35)])
    # The bunker.
    X, Y = 5.6, 0.0; k.cyl(2.5, 2.1, 1.4, (X, Y, 0), n=16, paint=st.tones[1]); k.cyl(1.95, 1.95, 0.45, (X, Y, 1.4), n=16, paint=VOID); [k.box((0.3, 0.3, 0.45), (X + math.cos(a) * 1.95, Y + math.sin(a) * 1.95, 1.4), rot=(0, 0, math.degrees(a)), paint=st.trim) for a in [i * math.tau / 10 for i in range(10)]]; k.cyl(2.3, 2.3, 0.4, (X, Y, 1.85), n=16, paint=st.trim); k.snow([(X, Y, 2.2, 1.5, 0.3)])
    for i in range(8): k.box((0.9, 0.6, 0.1), (-1.0 + k.r.uniform(-0.9, 0.9), -0.5 - i * 0.6, 0), rot=(0, 0, k.r.uniform(-8, 8)), paint=st.tones[i % 3])
    m = k.mark(); k.box((1.5, 2.6, 0.14), (0, 0, 0.35), paint=OLDWOOD); k.cyl(0.6, 0.6, 0.14, (0.95, 0.6, 0.55), rot=(0, 90, 0), n=12, paint=TIMBER); k.cyl(0.6, 0.6, 0.14, (-1.4, -1.6, 0.05), n=12, paint=TIMBER); k.group(m, rot=(0, -12, 35)); k.group(m, loc=(2.6, -4.0, 0)); m = k.mark(); [k.box((0.16, 0.16, 1.7), (x, 0, 0), rot=(10 * (1 if x > 0 else -1), 0, 0), paint=TIMBER) for x in (-0.8, 0, 0.8)]; k.box((2.1, 0.2, 0.2), (0, 0, 1.3), paint=TIMBER); k.group(m, rot=(0, 0, -20)); k.group(m, loc=(-3.4, -3.8, 0))
    k.keg(0.8, -2.4); k.keg(1.6, -2.0); k.keg(1.3, -2.9, 0.42); k.crates([(3.1, -1.8, 0.75, 20), (-4.6, -1.6, 0.8, -8), (-5.4, -1.0, 0.6, 14)])
    for s in (-1, 1):
        for i in range(3): X = -1.0 + s * (1.7 + i * 0.5); k.box((0.5, 0.42, 0.75), (X, -1.7 - i * 1.15, 0), paint=st.tones[i]); k.box((0.62, 0.54, 0.16), (X, -1.7 - i * 1.15, 0.72), paint=st.trim)
    k.snow([(-6.6, -2.4, 0, 1.6, 0.3), (6.6, -3.4, 0, 1.4, 0.28), (-1.6, -6.0, 0, 1.2, 0.2)]); return k

def gnome():
    """The gnomes' tower over Gnomeregan: a skirt of bolted brass, a waisted shaft of steel plates between brass ribs, a great riveted
    dome with a glowing lozenge of amber glass, half-buried cogs at its sides, a round-arched door and the cogwheel standard."""
    k = Dwarf('lm_gnome_tower', 93, DWARF); C = (0, 1.0)
    def lathe(prof, paint, n=20):
        v = [(C[0] + math.cos(i / n * math.tau) * r, C[1] + math.sin(i / n * math.tau) * r, z) for r, z in prof for i in range(n)]; L = len(prof); return k.mesh(v, [list(range(n))[::-1], list(range((L - 1) * n, L * n))] + [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(L - 1) for i in range(n)], paint)
    lathe(((4.3, 0), (4.2, 0.9), (3.5, 1.7), (2.7, 2.1)), BRASS); lathe(((2.55, 1.7), (2.15, 3.2), (2.05, 4.4), (2.5, 5.4)), PLATE); lathe(((2.5, 5.0), (3.35, 5.7), (3.55, 6.4), (3.5, 6.9)), CREAM); lathe(((3.52, 6.8), (3.4, 7.7), (2.8, 8.6), (1.8, 9.2), (0.7, 9.45)), PLATE); lathe(((3.68, 6.75), (3.68, 7.05)), BRASS); k.cyl(0.6, 0.4, 0.4, (*C, 9.4), n=10, paint=BRASS)
    for i in range(10):
        a = math.tau * (i + 0.5) / 10; c, s = math.cos(a), math.sin(a); f = lambda r, z: (C[0] + c * r, C[1] + s * r, z)
        k.tube([f(2.75, 1.9), f(2.25, 3.2), f(2.15, 4.4), f(2.55, 5.3)], 0.17, BRASS, n=5); k.ball(0.11, f(3.62, 6.1), paint=IRON, sub=1); k.ball(0.13, f(4.0, 1.25), paint=IRON, sub=1); k.tube([f(3.56, 7.0), f(3.45, 7.7), f(2.85, 8.6), f(1.85, 9.22)], 0.08, STEEL, n=4)
    for t in (270, 30, 150):
        m = k.mark(); k.prism([(0, -1.0), (0.72, 0), (0, 1.0), (-0.72, 0)], -0.16, 0.2, BRASS); k.prism([(0, -0.72), (0.5, 0), (0, 0.72), (-0.5, 0)], -0.24, 0.2, LIT); k.box((0.08, 0.1, 1.4), (0, -0.24, -0.7), paint=BRASS); k.box((0.95, 0.1, 0.08), (0, -0.24, -0.04), paint=BRASS); k.group(m, loc=(0, -3.55, 6.9)); k.group(m, rot=(0, 0, t - 270)); k.group(m, loc=(*C, 0))
    def cog(x, y, z, r, turn, tilt=0, paint=STEEL):
        m = k.mark(); k.cyl(r, r, 0.35, (0, 0.17, 0), rot=(90, 0, 0), n=20, paint=paint); k.cyl(r * 0.5, r * 0.5, 0.5, (0, 0.25, 0), rot=(90, 0, 0), n=12, paint=BRASS); k.cyl(r * 0.2, r * 0.2, 0.58, (0, 0.29, 0), rot=(90, 0, 0), n=8, paint=IRON)
        for i in range(10): q = k.mark(); k.box((r * 0.3, 0.34, r * 0.32), (0, 0, r * 0.94), paint=paint); k.group(q, rot=(0, i * 36, 0))
        k.group(m, rot=(tilt, 0, turn)); k.group(m, loc=(x, y, z))
    cog(-4.6, 2.2, 1.1, 1.9, -20); cog(4.6, 2.2, 1.1, 1.9, 20); cog(4.6, -2.8, 0.55, 0.9, 30, -55, P('#6a7058', '#848a6c')); cog(5.6, -2.0, 0.6, 0.8, -10, -60, P('#6a7058', '#848a6c'))
    for s in (-1, 1): k.box((3.2, 1.5, 0.8), (s * 5.2, 0.8, 0), rot=(0, 0, s * 12), paint=BRASS); [k.ball(0.1, (s * x, 0.1, 0.5), paint=IRON, sub=1) for x in (4.4, 5.4, 6.4)]
    # The door.
    arc = [(math.cos(t) * 1.0, 1.35 + math.sin(t) * 1.35) for t in [math.pi * i / 10 for i in range(11)]]; k.prism([(-1.0, 0), (1.0, 0)] + arc, -3.75, -1.5, CREAM); k.prism([(-0.8, 0), (0.8, 0)] + [(a * 0.8, 1.3 + (b - 1.35) * 0.85) for a, b in arc], -3.82, -2.4, VOID); k.tube([(-1.05, -3.78, 0), (-1.05, -3.78, 1.35)] + [(a * 1.05, -3.78, b) for a, b in arc[::-1]] + [(1.05, -3.78, 0)], 0.2, CREAM, n=6)
    for i in range(4): k.box((1.7, 0.42, 0.1), (0, -3.95 - i * 0.45, 0), rot=(0, 0, k.r.uniform(-2, 2)), paint=OLDWOOD if i % 2 else PLANK)
    x, y = 2.3, -4.2; k.cyl(0.09, 0.07, 3.0, (x, y, 0), n=6, paint=STEEL); k.cyl(0.62, 0.62, 0.14, (x, y - 0.06, 2.6), rot=(90, 0, 0), n=14, paint=BRASS); k.cyl(0.47, 0.47, 0.2, (x, y - 0.06, 2.6), rot=(90, 0, 0), n=14, paint=NAVY); k.box((0.12, 0.1, 0.6), (x, y - 0.26, 2.3), rot=(0, 30, 0), paint=BRASS); k.box((0.12, 0.13, 0.6), (x, y - 0.26, 2.3), rot=(0, -30, 0), paint=BRASS); k.ball(0.13, (x, y, 3.35), paint=GOLD, sub=1)
    k.crates([(-3.6, -3.4, 0.7, 14), (-4.3, -2.9, 0.55, -20)]); k.tube([(-2.4, -3.6, 0.1), (-1.9, -4.1, 0.1)], 0.07, STEEL, n=5)
    k.snow([(-6.4, -0.8, 0, 1.5, 0.3), (6.6, -0.4, 0, 1.4, 0.3), (0, 5.4, 0, 2.2, 0.5), (-4.6, 4.2, 0, 1.8, 0.45), (4.8, 4.2, 0, 1.8, 0.45)]); return k

def lodge():
    """Misty Pine Refuge: a dwarven stone lodge set into the bank, stout tapering pillars, a plaited band under a stepped roof, a drift
    lying over all of it, steps down to a trestle set with candles."""
    k = Dwarf('lm_dwarf_lodge', 94, Stone('#868a8c', '#767a7e', '#94989a', '#a6aaa8', '#606468', '#44484c')); st = k.st
    k.crag(0, 3.4, 4.6, 3.6, Paint('#6c6a66', top='#928e86', dark=0.5, blotch=0.4), 0.8); k.box((7.0, 4.8, 0.8), (0, 0.8, 0), paint=st.foot); k.house(5.4, 3.6, 0.8, 3.2, 3, at=(0, 1.2), nw=5, nd=3)
    for s in (-1, 1): [k.cyl(0.5, 0.4, 1.9, (s * x, -1.05, 1.1), n=8, paint=st.tones[2]) for x in (1.65, 2.9)]; [k.box((1.1, 1.1, 0.35), (s * x, -1.05, 0.78), paint=st.trim) for x in (1.65, 2.9)]; [k.box((1.0, 1.0, 0.3), (s * x, -1.05, 2.9), paint=st.trim) for x in (1.65, 2.9)]
    k.box((7.0, 4.9, 0.55), (0, 0.8, 3.15), paint=st.tones[1]); k.knot(6.9, 0, -1.68, 3.2, 0.5); k.box((7.2, 5.1, 0.2), (0, 0.8, 3.7), paint=st.trim); k.box((5.6, 4.0, 0.6), (0, 0.9, 3.9), paint=st.tones[0], taper=0.85); k.box((3.8, 2.8, 0.5), (0, 1.0, 4.5), paint=st.tones[2], taper=0.8)
    k.box((2.2, 0.4, 2.1), (0, -0.65, 0.8), paint=STEEL); k.box((1.2, 0.5, 1.75), (0, -0.68, 0.8), paint=VOID); [k.box((0.34, 0.12, 0.24), (s * 0.8, -0.9, 2.35), paint=LIT) for s in (-1, 1)]; k.box((0.5, 0.5, 0.35), (0, -0.7, 0.85), paint=LIT)
    for i in range(4): k.box((2.6, 0.5, 0.8 - i * 0.2), (0, -1.85 - i * 0.42, 0), paint=st.tones[i % 3])
    k.box((0.7, 0.7, 2.2), (2.0, 2.0, 4.2), paint=st.tones[1]); k.box((0.9, 0.9, 0.25), (2.0, 2.0, 6.3), paint=st.trim)
    k.snow([(-0.2, 1.7, 3.95, 2.25, 0.62), (-2.0, 1.2, 3.8, 1.2, 0.55), (-5.2, 0.8, 0, 1.8, 0.45), (5.3, 1.2, 0, 1.8, 0.45), (-3.6, -3.6, 0, 1.1, 0.2)])
    m = k.mark(); k.box((2.4, 0.9, 0.12), (0, 0, 0.62), paint=PLANK); [k.box((0.14, 0.7, 0.62), (x, 0, 0), paint=TIMBER) for x in (-0.9, 0.9)]; [(k.cyl(0.06, 0.06, 0.2 + 0.05 * (i % 3), (-0.9 + i * 0.36, 0.15 * (-1) ** i, 0.74), n=6, paint=P('#e4dcc4', '#f4eeda')), k.cyl(0.045, 0.0, 0.13, (-0.9 + i * 0.36, 0.15 * (-1) ** i, 0.95 + 0.05 * (i % 3)), n=5, paint=LIT)) for i in range(6)]; k.group(m, rot=(0, 0, -14)); k.group(m, loc=(3.4, -3.4, 0))
    k.keg(-2.6, -2.6, 0.48); k.keg(-3.5, -2.2, 0.48); k.logs(-5.0, -2.6, 3, 1.6, 0.2, 20); [k.rock(0.35, (x, y, 0), paint=ROCK) for x, y in ((1.7, -5.0), (0.9, -4.4), (-1.4, -4.6))]; return k

ALL = { 'keep': lambda: keep('lm_dun_garok', DWARF, ('#6e6a56', '#8e8a6c', '#5e5c48'), 90), 'keep_ash': lambda: keep('lm_angor_fortress', ASH, ('#7e4c34', '#a06844', '#6a3e2c'), 91), 'keep_snow': lambda: keep('lm_dun_snow', FROST, ('#666c78', '#8890a0', '#565c68'), 95, True),
    'tunnel': tunnel, 'gnome': gnome, 'lodge': lodge }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
