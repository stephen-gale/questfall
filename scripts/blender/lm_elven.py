# The night elves' landmarks, rebuilt from WoW's own pictures (Steve 2026-12-24, batch 2 after lm_human.py): the lodge round the
# great tree (Raynewood), the long hall (Starfall, Aldrassil), the sentinels' tower (Auberdine), the barrow den (Ban'ethil), the
# moonwell in its grove and its tainted twin, the dream portal (Twilight Grove), the marble ruins (Mathystra, Bashal'Aran), the
# domed temple (Eldarath), Eldara's tower, Dire Maul's gate, the Masters' Glaive, the high elves' lodge (Quel'Lithien) and the
# furbolgs' log dens (Thistlefur, Gnarlpine). On human.py's kit.
#
#   python scripts/blender/lm_elven.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from human import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
MARBLE = Stone('#8d9a94', '#7c8a86', '#9aa69c', '#a8b2a6', '#64746e', '#4e5a56')
OLDSTONE = Stone('#7e8488', '#6e757c', '#8c908e', '#989c98', '#59636c', '#40464c')
SLATE_R = Roof('#33527c', '#294468', '#8a6a4a')
VIOLET_R = Roof('#57406c', '#48355c', '#86694a')
GREEN_R = Roof('#3e6a5c', '#335a4e', '#8a7a5c')
PALE = P('#8c7054', '#9c8062', 0.75, 0.3, var='#7a6048'); BEAM = P('#86694a', '#9a7c58', 0.75, 0.25); BARK = Paint('#6a5444', top='#8c7258', dark=0.55, blotch=0.4, var='#584638')
MOON = P('#7a86d8', '#9aa6f0', 0.95, 0.1); GLOW = Paint('#7fd8f0', dark=1.0, glow=('#58b8d8', 0.3)); WELL = Paint('#8fe4f4', dark=1.0, glow=('#50c0dc', 0.3)); TAINT = Paint('#8fe83c', dark=1.0, glow=('#60c020', 0.3))
CROWN = Paint('#44305a', top='#6c4a80', dark=0.55, blotch=0.4, var='#5e3a5c'); CROWN_G = Paint('#2c4a2a', top='#5a7a3c', dark=0.55, blotch=0.4); IVYP = Paint('#3c5230', top='#5e7a40', dark=0.65, blotch=0.4)

class Elven(Human):
    def horn(self, pts, r=0.2, paint=BEAM):
        """A carved beam end, thick and swept up to a blunt tip."""
        self.tube(pts, [r * (1 + 0.12 * i) for i in range(len(pts))], paint, n=6)
    def swoop(self, half, z, rise, y0, y1, tiles, sag=0.9, rows=6, over=0.7, ends=PALE, r=0.2):
        """The elves' roof: a hollow-backed tent of slates dipping along its ridge, great beams swept up past its gables."""
        self.pitched(half, z, rise, y0, y1, tiles, rows=rows, sag=sag, lift=0.5, bow=-0.36, over=over, ends=ends); w = half + over; top = z + rise
        low = z - over * rise / w * 0.6
        for y, q in ((y0, -1), (y1, 1)):
            for s in (-1, 1): self.horn([(s * 0.05, y + q * 0.1, top + 0.05), (s * w * 0.5, y + q * 0.12, z + rise * 0.33), (s * w * 0.88, y + q * 0.14, low + 0.22), (s * (w + 0.45), y + q * 0.2, low + 0.35), (s * (w + 0.75), y + q * 0.25, low + 0.8)], r * 0.8)
            self.horn([(0, y - q * 0.9, top - 0.05), (0, y + q * 0.1, top + 0.18), (0, y + q * 0.6, top + 0.6), (0, y + q * 0.8, top + 1.15)], r * 1.15)
    def lantern(self, x, y, h=1.7, light=None):
        """A moonlight lantern hung from a curled post."""
        self.tube([(x, y, 0), (x + 0.05, y, h * 0.6), (x + 0.12, y, h), (x + 0.36, y, h + 0.22), (x + 0.6, y, h + 0.08)], [0.1, 0.08, 0.07, 0.06, 0.04], PALE, n=5); self.ball(0.17, (x + 0.6, y, h - 0.18), scale=(1, 1, 1.25), paint=light or GLOW, sub=1); self.cyl(0.19, 0.04, 0.16, (x + 0.6, y, h - 0.02), n=6, paint=BEAM)
    def crown(self, blobs, paint=CROWN):
        for x, y, z, r in blobs: self.ball(r, (x, y, z), scale=(1.15, 1.1, 0.7), paint=paint, sub=2, jitter=r * 0.3)
    def fluted(self, x, y, h, r=0.45, broken=False, turn=(0, 0, 0), cap=True):
        """A fluted marble column, whole under its scrolled cap, or snapped."""
        st = self.st; m = self.mark(); self.cyl(r * 1.35, r * 1.2, 0.3, (0, 0, 0), n=10, paint=st.trim)
        v = [];  N = 20
        for z, q in ((0.3, 1.0), (h * 0.5, 0.96), (h, 0.86)):
            for i in range(N): a = i / N * math.tau; rr = r * q * (1.0 if i % 2 else 0.86); v.append((math.cos(a) * rr, math.sin(a) * rr, z + (self.r.uniform(-0.35, 0.2) if broken and z == h else 0)))
        self.mesh(v, [list(range(N)), list(range(2 * N, 3 * N))] + [[l * N + i, l * N + (i + 1) % N, l * N + N + (i + 1) % N, l * N + N + i] for l in (0, 1) for i in range(N)], st.tones[0])
        if cap and not broken: self.cyl(r * 0.95, r * 1.35, 0.28, (0, 0, h), n=10, paint=st.trim); self.box((r * 3, r * 3, 0.22), (0, 0, h + 0.28), paint=st.tones[2])
        self.group(m, rot=turn); self.group(m, loc=(x, y, 0))
    def arcwall(self, r, a0, a1, h, at=(0, 0), thick=0.8, top=True, n=None):
        """A curving marble wall, panelled, under a heavy moulded cope."""
        n = n or max(3, round(math.radians(a1 - a0) * r / 1.1)); st = self.st; da = (a1 - a0) / n
        for i in range(n):
            a = a0 + (i + 0.5) * da; t = math.radians(a); L = math.radians(da) * r * 1.04; X, Y = at[0] + math.cos(t) * r, at[1] + math.sin(t) * r
            self.box((thick, L, h), (X, Y, 0), rot=(0, 0, a), paint=st.tones[i % 3]); self.box((thick * 1.18, L, 0.24), (X, Y, 0), rot=(0, 0, a), paint=st.foot)
            for s in (-1, 1): self.box((0.14, L * 0.62, h * 0.42), (X + math.cos(t) * s * thick * 0.5, Y + math.sin(t) * s * thick * 0.5, h * 0.28), rot=(0, 0, a), paint=st.foot)
            if top: self.box((thick * 1.3, L * 1.0, 0.3), (X, Y, h - 0.02), rot=(0, 0, a), paint=st.trim)
            if self.r.random() < 0.4: self.ball(0.42, (X, Y, h + 0.2), scale=(0.95, 1.5, 0.45), rot=(0, 0, a + self.r.uniform(-25, 25)), paint=IVYP, sub=2, jitter=0.16)
    def slabs(self, r, n, at=(0, 0), z=0.0, inner=0.0):
        """Paving in rings of worn slabs."""
        rings = max(1, round((r - inner) / 1.0)); st = self.st
        for j in range(rings):
            q = inner + (r - inner) * (j + 0.5) / rings; c = max(5, round(math.tau * q / 1.15))
            for i in range(c):
                if self.r.random() < 0.12: continue
                a = 360 * (i + 0.5 * (j % 2)) / c; t = math.radians(a); self.box(((r - inner) / rings * 0.93, math.tau * q / c * 0.93, 0.1 + self.r.random() * 0.06), (at[0] + math.cos(t) * q, at[1] + math.sin(t) * q, z), rot=(0, 0, a + self.r.uniform(-3, 3)), paint=st.tones[self.r.randrange(3)])
    def torii(self, x, y, h=3.2, w=1.5, turn=0, paint=PALE, beam=BEAM):
        """The moonwell's carved posts under a curved yoke, a second yoke above it."""
        m = self.mark()
        for s in (-1, 1): self.cyl(0.24, 0.17, h, (s * w * 0.32, 0, 0), n=7, paint=paint); self.ring(0.27, h * 0.32, 0.14, (s * w * 0.32, 0), n=7, paint=beam); self.ring(0.24, h * 0.7, 0.12, (s * w * 0.32, 0), n=7, paint=beam)
        for z, k in ((h * 0.86, 0.8), (h, 1.0)): self.tube([(-w * k * 1.05, 0, z + 0.55), (-w * k * 0.8, 0, z + 0.14), (0, 0, z), (w * k * 0.8, 0, z + 0.14), (w * k * 1.05, 0, z + 0.55)], [0.13, 0.17, 0.19, 0.17, 0.13], beam, n=6)
        self.box((w * 0.5, 0.16, 0.36), (0, 0, h * 0.89), paint=paint); self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def menhir(self, x, y, h, w=0.9, turn=0, spiral=True, S=None):
        """A rounded, carved standing stone."""
        m = self.mark(); S = S or Paint('#767e84', top='#a4a9a8', dark=0.65, blotch=0.3)
        self.prism([(-w * 0.6, -0.1), (w * 0.6, -0.1), (w * 0.52, h * 0.62), (w * 0.3, h * 0.92), (-w * 0.05, h), (-w * 0.42, h * 0.8), (-w * 0.6, h * 0.4)], -w * 0.27, w * 0.27, S)
        if spiral: self.tube([(math.cos(i * 0.75) * (0.06 + 0.032 * i) * w, -w * 0.29, h * 0.52 + math.sin(i * 0.75) * (0.06 + 0.032 * i) * w) for i in range(12)], 0.05 * w, P('#565e66', '#666e76'), n=4)
        self.group(m, rot=(self.r.uniform(-5, 5), self.r.uniform(-5, 5), turn)); self.group(m, loc=(x, y, 0))

def raynewood():
    k = Elven('lm_raynewood', 51, OLDSTONE)
    # The trunk: a skirt of roots run together, a broken jagged crown of wood behind the lodge, the tree itself going on up.
    N = 22; prof = ((0, 4.6), (0.6, 3.7), (1.5, 3.15), (2.6, 2.75), (4.2, 2.4), (6.2, 2.0), (9.0, 1.65), (12.4, 1.35)); v = []
    for z, r in prof:
        for i in range(N): a = i / N * math.tau; f = 1 + (0.13 if z < 2 else 0.06) * math.sin(i * 2.86 + z * 0.12) * (1.6 if z == 0 else 1); v.append((math.cos(a) * r * f, math.sin(a) * r * f, z))
    L = len(prof); k.mesh(v, [list(range((L - 1) * N, L * N))] + [[l * N + i, l * N + (i + 1) % N, l * N + N + (i + 1) % N, l * N + N + i] for l in range(L - 1) for i in range(N)], BARK)
    for a in (20, 75, 130, 170, 205, 330): t = math.radians(a); k.tube([(math.cos(t) * 3.0, math.sin(t) * 3.0, 1.3), (math.cos(t) * 4.6, math.sin(t) * 4.6, 0.5), (math.cos(t + 0.12) * 6.2, math.sin(t + 0.12) * 6.2, 0.15), (math.cos(t + 0.2) * 7.4, math.sin(t + 0.2) * 7.4, -0.15)], [0.75, 0.5, 0.3, 0.1], BARK, n=7)
    def ringhouse(z, r, h, n, tiles):
        """A many-sided gallery built round the trunk, windows all round, under a flared skirt of a roof with swept beam ends."""
        k.cyl(r * 0.98, r * 1.03, h, (0, 0, z), n=n, paint=PALE, rot=(0, 0, 180 / n)); k.cyl(r * 1.14, r * 1.14, 0.2, (0, 0, z - 0.1), n=n, paint=BEAM, rot=(0, 0, 180 / n)); k.cyl(r * 1.09, r * 1.09, 0.18, (0, 0, z + h * 0.24), n=n, paint=BEAM, rot=(0, 0, 180 / n))
        for i in range(n):
            q = k.mark(); d = r * math.cos(math.pi / n); w = 2 * r * math.sin(math.pi / n); k.window(0, -d - 0.05, z + h * 0.38, w * 0.62, h * 0.48, frame=BEAM, glass=MOON); k.box((0.2, 0.24, h), (w / 2, -d + 0.02, z), paint=BEAM); k.box((0.22, 1.3, 0.24), (0, -d + 0.2, z - 0.55), rot=(-38, 0, 0), paint=BEAM); k.group(q, rot=(0, 0, 360 / n * i))
        k.hip(r * 2.05, r * 2.05, z + h, r * 0.62, tiles, rows=5, n=n, tip=0.5, over=0.65, curve=0.3)
        for i in range(0, n, 2):
            a = math.tau * (i + 0.5) / n; R = r * 1.025 + 0.65; k.horn([(math.cos(a) * R * 0.62, math.sin(a) * R * 0.62, z + h + r * 0.3), (math.cos(a) * R * 0.95, math.sin(a) * R * 0.95, z + h + 0.16), (math.cos(a) * (R + 0.35), math.sin(a) * (R + 0.35), z + h + 0.3), (math.cos(a) * (R + 0.6), math.sin(a) * (R + 0.6), z + h + 0.75)], 0.17)
    ringhouse(2.7, 3.5, 1.7, 12, VIOLET_R); ringhouse(8.2, 2.35, 1.3, 9, VIOLET_R)
    for i in range(9): a = math.radians(20 + i * 18); k.mesh([(math.cos(a - .15) * 2.7, math.sin(a - .15) * 2.7, 5.6), (math.cos(a + .15) * 2.7, math.sin(a + .15) * 2.7, 5.6), (math.cos(a) * 2.2, math.sin(a) * 2.2, 5.6), (math.cos(a) * 2.6, math.sin(a) * 2.6, 6.6 + k.r.random() * 0.8)], [[0, 1, 2], [0, 1, 3], [1, 2, 3], [2, 0, 3]], BARK)
    # The porch: a leaning violet roof on stone posts over a railed ramp.
    m = k.mark(); k.swoop(1.25, 2.3, 1.35, -1.6, 1.7, VIOLET_R, sag=0.35, rows=4, over=0.5, ends=None, r=0.15); k.group(m, rot=(16, 0, 0)); k.group(m, loc=(0, -4.6, 0.55))
    for s in (-1, 1): k.cyl(0.3, 0.24, 2.4, (s * 1.25, -5.7, 0), n=8, paint=OLDSTONE.tones[1]); k.box((0.75, 0.75, 0.3), (s * 1.25, -5.7, 0), paint=OLDSTONE.foot); k.box((0.62, 0.62, 0.22), (s * 1.25, -5.7, 2.3), paint=OLDSTONE.trim)
    k.box((1.6, 0.5, 2.3), (0, -3.25, 0.9), paint=BEAM); k.box((1.1, 0.6, 2.0), (0, -3.28, 0.9), paint=VOID)
    for i in range(9): k.box((1.9, 0.5, 0.14), (0, -3.7 - i * 0.47, max(0.02, 0.95 - i * 0.12)), rot=(14, 0, k.r.uniform(-2, 2)), paint=PALE if i % 2 else BEAM)
    for s in (-1, 1): k.tube([(s * 1.0, -4.0, 1.75), (s * 1.0, -6.0, 1.25), (s * 1.0, -7.8, 0.75), (s * 1.2, -8.3, 0.95)], 0.09, BEAM, n=5); [k.box((0.13, 0.13, 0.85), (s * 1.0, y, z), paint=PALE) for y, z in ((-5.0, 0.6), (-6.4, 0.3), (-7.7, 0.0))]
    for x, y in ((-3.2, -6.6), (3.0, -6.9), (-6.2, -2.8)): k.lantern(x, y)
    k.crown([(-3.6, 3.8, 12.2, 2.9), (3.8, 3.6, 12.6, 2.9), (0, 5.4, 13.4, 3.2), (-0.2, 1.2, 14.6, 2.6), (-6.0, 1.4, 10.8, 1.9), (6.2, 1.2, 11.0, 1.9)])
    for x, y, z in ((-3.4, 3.4, 11.6), (3.6, 3.4, 11.8), (-5.4, 1.2, 10.4), (5.6, 1.0, 10.6)): k.tube([(x * 0.18, y * 0.18, 9.8), (x * 0.6, y * 0.6, 10.8), (x, y, z)], [0.55, 0.4, 0.2], BARK, n=6)
    k.stump(-5.6, -4.9, 0.9, 1.3); [k.bush(x, y, 0.6) for x, y in ((-4.6, -4.2), (4.9, -4.0), (5.8, -1.6), (-7.0, 0.6))]
    return k

def hall(name, tiles, seed=52):
    """The long hall: planks on great stone footings, its deep roof dipped along the ridge, a lower roof lapped beneath it, a deck."""
    k = Elven(name, seed, OLDSTONE); st = k.st
    for x in (-3.7, -1.25, 1.25, 3.7):
        for y in (-0.6, 3.6): 
            for i in range(2): k.box((1.0 - i * 0.12, 1.0 - i * 0.12, 0.52), (x, y, i * 0.5), rot=(0, 0, k.r.uniform(-4, 4)), paint=st.tones[(i + round(x)) % 3])
    k.box((9.2, 6.3, 0.22), (0, 1.0, 1.0), paint=BEAM)
    for i in range(19): k.box((0.44, 1.75, 0.08), (-4.35 + i * 0.483, -1.25, 1.2), paint=PALE if i % 2 else BEAM)
    k.box((7.8, 4.3, 2.0), (0, 1.75, 1.2), paint=PALE)
    for i in range(17): x = -3.8 + i * 0.475; k.box((0.4, 0.14, 1.95), (x, -0.42, 1.2), rot=(0, k.r.uniform(-1, 1), 0), paint=P('#7c6048', '#8a6c52', 0.75, 0.3) if i % 2 else PALE)
    for x in (-3.9, -1.35, 1.35, 3.9): k.cyl(0.25, 0.2, 2.1, (x, -0.55, 1.2), n=7, paint=BEAM); k.cyl(0.2, 0.17, 2.0, (x, -2.0, 1.2), n=7, paint=BEAM)
    for x in (-2.65, 2.65): k.window(x, -0.5, 1.85, 1.0, 0.85, frame=BEAM, glass=MOON)
    k.round_door(-0.52, 1.3, 1.85, 1.22, wood=False)
    # (Two roofs, one lapped under the other.)
    m = k.mark(); k.swoop(3.1, 3.0, 1.3, -4.7, 4.7, tiles, sag=0.35, rows=4, over=0.75, ends=None, r=0.18); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0, 1.2, 0))
    k.box((6.6, 3.0, 0.7), (0, 1.4, 3.3), paint=PALE)
    m = k.mark(); k.swoop(1.95, 4.35, 2.1, -4.3, 4.3, tiles, sag=0.9, rows=6, over=0.7, r=0.24); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0, 1.4, 0))
    for i in range(5): k.box((1.7, 0.4, 0.2), (0, -2.35 - i * 0.36, 1.0 - i * 0.2), paint=PALE if i % 2 else BEAM)
    for s in (-1, 1):
        k.tube([(s * 4.5, -2.0, 1.95), (s * 2.6, -2.0, 1.85), (s * 0.95, -2.0, 1.95), (s * 0.95, -3.9, 1.0)], 0.08, BEAM, n=5)
        for x in (3.4, 2.4, 1.6): k.box((0.12, 0.12, 0.72), (s * x, -2.0, 1.2), paint=PALE)
        k.cyl(0.03, 0.03, 0.5, (s * 4.3, -2.3, 2.45), n=4, paint=IRON); k.ball(0.17, (s * 4.3, -2.3, 2.35), scale=(1, 1, 1.3), paint=GLOW, sub=1)
    k.lantern(2.4, -5.0); k.lantern(-3.2, -4.6); [k.bush(x, y, 0.55) for x, y in ((-5.2, -1.6), (5.3, -1.0), (4.6, -3.6))]; k.menhir(-5.4, -3.6, 1.5, 0.9, 20)
    return k

def sentinel():
    """The sentinels' tower: four splayed trunks on stone, a railed watch deck, a tiered roof with every corner swept up, a bridge up."""
    k = Elven('lm_sentinel_post', 53, OLDSTONE); st = k.st
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.box((1.15, 1.15, 0.55), (sx * 1.85, sy * 1.85, 0), paint=st.tones[1]); k.tube([(sx * 1.85, sy * 1.85, 0.4), (sx * 1.6, sy * 1.6, 2.4), (sx * 1.5, sy * 1.5, 4.8), (sx * 1.55, sy * 1.55, 7.1)], [0.42, 0.34, 0.3, 0.26], BEAM, n=8)
            k.ring(0.46, 1.5, 0.16, (sx * 1.71, sy * 1.71), n=8, paint=PALE); k.lantern(sx * 2.7, -2.9) if sy < 0 else None
    for z, w in ((2.6, 3.7), (4.55, 3.5)):
        for q in (-1, 1): k.tube([(-w * 0.62, q * 1.58, z + 0.35), (-w * 0.48, q * 1.58, z), (w * 0.48, q * 1.58, z), (w * 0.62, q * 1.58, z + 0.35)], 0.17, BEAM, n=6); k.tube([(q * 1.58, -w * 0.62, z + 0.35), (q * 1.58, -w * 0.48, z), (q * 1.58, w * 0.48, z), (q * 1.58, w * 0.62, z + 0.35)], 0.17, BEAM, n=6)
    k.box((4.6, 4.6, 0.24), (0, 0, 4.75), paint=PALE)
    for i in range(9): k.box((0.46, 4.7, 0.08), (-2.05 + i * 0.512, 0, 4.98), paint=PALE if i % 2 else BEAM)
    for q in (-1, 1):
        for z in (5.4, 5.8): k.tube([(-2.25, q * 2.25, z + 0.15), (0, q * 2.25, z), (2.25, q * 2.25, z + 0.15)], 0.075, BEAM, n=5); k.tube([(q * 2.25, -2.25, z + 0.15), (q * 2.25, 0, z), (q * 2.25, 2.25, z + 0.15)], 0.075, BEAM, n=5)
        for t in (-1.1, 0, 1.1): k.box((0.14, 0.14, 1.0), (t, q * 2.25, 4.95), paint=PALE); k.box((0.14, 0.14, 1.0), (q * 2.25, t, 4.95), paint=PALE)
        for t in (-2.27, 2.27): k.box((0.24, 0.24, 1.25), (t, q * 2.27, 4.9), paint=BEAM)
    def tier(z, w, rise, tip):
        k.hip(w, w, z, rise, VIOLET_R, rows=4, tip=tip, over=0.55, curve=0.34); R = w / 2 + 0.55
        for sx in (-1, 1):
            for sy in (-1, 1): k.horn([(sx * R * (0.55 + tip * 0.3), sy * R * (0.55 + tip * 0.3), z + rise * 0.36), (sx * R * 0.97, sy * R * 0.97, z + 0.15), (sx * (R + 0.28), sy * (R + 0.28), z + 0.3), (sx * (R + 0.5), sy * (R + 0.5), z + 0.8)], 0.17)
    tier(7.0, 3.6, 1.1, 0.42); k.box((1.9, 1.9, 0.8), (0, 0, 7.9), paint=PALE); tier(8.6, 1.9, 1.5, 0.0); k.horn([(0, 0, 9.9), (0, 0, 10.5), (0.05, 0, 11.0)], 0.1)
    # (The stair, a spiral of planks from the front round one corner.)
    for i in range(18):
        a = math.radians(-90 + 0 - i * 13); R = 3.0; k.box((1.15, 0.6, 0.13), (math.cos(a) * R, math.sin(a) * R, 0.1 + i * 0.275), rot=(0, 0, math.degrees(a)), paint=PALE if i % 2 else BEAM); k.box((0.16, 0.16, 0.1 + i * 0.275), (math.cos(a) * R, math.sin(a) * R, 0), paint=PALE) if i % 3 == 0 and i else None
    k.tube([(math.cos(math.radians(-90 - i * 13)) * 3.6, math.sin(math.radians(-90 - i * 13)) * 3.6, 1.0 + i * 0.275) for i in range(18)], 0.07, BEAM, n=5)
    for i in range(0, 18, 3): a = math.radians(-90 - i * 13); k.box((0.11, 0.11, 0.9), (math.cos(a) * 3.6, math.sin(a) * 3.6, 0.12 + i * 0.275), paint=PALE)
    k.box((2.2, 0.16, 1.2), (0, -2.35, 5.5), paint=P('#3c2c6c', '#56409a')); k.tube([(-0.35, -2.46, 6.3), (-0.42, -2.46, 5.9), (0, -2.46, 5.7), (0.42, -2.46, 5.9), (0.35, -2.46, 6.3)], [0.03, 0.09, 0.12, 0.09, 0.03], P('#c8ccd8', '#e4e8f0'), n=5)
    [k.bush(x, y, 0.5) for x, y in ((3.4, 2.0), (-3.6, 3.0))]; return k

def barrow():
    """Ban'ethil's den: a stone doorway under a little blue-slated roof, set into a mound of earth and vast roots, a taller roof with
    swept red-brown eaves standing over it on stone piers."""
    k = Elven('lm_barrow_den', 54, OLDSTONE); st = k.st; T = Paint('#4c4030', top='#66704a', dark=0.65, blotch=0.4, var='#40502e')
    for x, y, r, s in ((0, 4.2, 3.7, (1.45, 1.0, 1.0)), (-4.0, 3.4, 2.5, (1.1, 1, 0.9)), (4.1, 3.4, 2.6, (1.1, 1, 0.9))): k.rock(r, (x, y, 0), scale=s, paint=T, sub=2, rough=0.22, sink=0.3)
    for pts, r in (([(-1.8, 5.5, 5.4), (-3.2, 3.8, 4.6), (-4.8, 1.8, 2.4), (-5.6, -0.2, 0.6), (-6.4, -1.8, -0.1)], 0.6), ([(1.6, 5.5, 5.4), (3.4, 3.8, 4.7), (5.0, 1.8, 2.5), (5.9, 0, 0.6), (6.9, -1.4, -0.1)], 0.62), ([(-0.6, 5.6, 5.4), (-1.9, 3.2, 4.6), (-3.0, 1.2, 2.8), (-3.6, -0.4, 0.8), (-4.0, -2.0, -0.1)], 0.42), ([(0.8, 5.6, 5.4), (2.0, 3.2, 4.6), (3.1, 1.2, 2.9), (3.8, -0.3, 0.8), (4.6, -1.8, -0.1)], 0.42)): k.tube(pts, [r, r, r * 0.85, r * 0.6, r * 0.15], BARK, n=8)
    # The doorway.
    k.box((3.6, 2.6, 2.7), (0, 0.9, 0), paint=st.joint)
    for s in (-1, 1):
        for i in range(5): k.box((0.95 if i % 2 else 0.78, 0.95, 0.6), (s * 1.25, -0.6, i * 0.6), rot=(0, 0, k.r.uniform(-2, 2)), paint=st.tones[i % 3])
    k.box((1.6, 0.5, 2.5), (0, -0.35, 0), paint=VOID); k.box((3.6, 1.0, 0.55), (0, -0.62, 2.6), paint=st.trim); k.tube([(-0.32, -1.16, 3.1), (-0.36, -1.16, 2.86), (0, -1.16, 2.7), (0.36, -1.16, 2.86), (0.32, -1.16, 3.1)], [0.03, 0.08, 0.1, 0.08, 0.03], P('#a8b4c8', '#c8d4e4'), n=5)
    m = k.mark(); k.swoop(1.9, 3.15, 0.95, -1.5, 1.6, SLATE_R, sag=0.05, rows=3, over=0.5, ends=st.tones[1], r=0.15); k.group(m, loc=(0, 0.1, 0))
    # The great roof over all.
    for s in (-1, 1):
        for y in (-0.3, 2.3): k.box((0.62, 0.62, 5.0), (s * 2.35, y, 0.0), paint=st.tones[2], taper=0.85); k.box((0.85, 0.85, 0.3), (s * 2.35, y, 4.9), paint=st.trim)
    RED = P('#8a4438', '#a85a44', 0.75, 0.25); m = k.mark(); k.pitched(2.7, 5.2, 2.0, -1.7, 2.2, SLATE_R, rows=5, sag=0.15, lift=0.4, bow=-0.36, over=1.0, ends=PALE)
    for y, q in ((-1.75, -1), (2.25, 1)):
        for s in (-1, 1): k.tube([(s * 0.02, y, 7.25), (s * 1.8, y, 6.1), (s * 3.2, y, 5.35), (s * 4.2, y + q * 0.1, 5.2), (s * 4.9, y + q * 0.15, 5.6)], [0.34, 0.36, 0.36, 0.3, 0.1], RED, n=6); k.tube([(s * 0.02, y + q * 0.1, 7.5), (s * 1.8, y + q * 0.1, 6.38), (s * 3.2, y + q * 0.1, 5.64), (s * 4.2, y + q * 0.2, 5.46), (s * 4.9, y + q * 0.25, 5.75)], 0.09, P('#b08a4c', '#caa45c'), n=4)
    k.tube([(0, -2.3, 7.75), (0, -1.0, 7.35), (0, 1.5, 7.35), (0, 2.8, 7.75)], [0.3, 0.26, 0.26, 0.3], RED, n=6); k.tube([(-0.9, -1.9, 7.95), (0, -1.9, 7.7), (0.9, -1.9, 7.95)], 0.17, RED, n=6); k.group(m, loc=(0, 0.6, 0))
    k.box((1.5, 0.2, 1.1), (0, -1.55, 5.75), paint=BEAM); k.tube([(math.cos(i / 12 * math.tau) * 0.34, -1.7, 6.3 + math.sin(i / 12 * math.tau) * 0.34) for i in range(13)], 0.06, SLATE_R.rows[0], n=4); k.tube([(-0.3, -1.7, 6.0), (0, -1.7, 6.7), (0.3, -1.7, 6.0)], 0.05, SLATE_R.rows[0], n=4)
    for i, (x, y) in enumerate(((0, -1.9), (0.4, -2.9), (-0.3, -3.9), (0.3, -4.9), (1.2, -2.3), (-1.0, -3.0))): k.cyl(0.55, 0.5, 0.14, (x, y, 0), n=7, paint=st.tones[i % 3], jitter=0.08)
    k.lantern(-2.4, -3.0); k.lantern(2.0, -3.6); k.menhir(-3.6, -3.4, 1.7, 1.0, 15); k.menhir(3.9, -2.8, 1.4, 0.9, -20)
    [k.bush(x, y, 0.55) for x, y in ((-2.6, -1.4), (2.8, -1.5), (5.2, -2.6))]; return k

def well(name, water, dead=False):
    """The moonwell of the groves: broad worn slabs stepped round a pool of light, carved stones at its lip, three yoked posts behind."""
    k = Elven(name, 55, Stone('#68705e', '#5a6252', '#767c66', '#80866e', '#4a5244', '#363c32') if dead else OLDSTONE); st = k.st
    S = Paint('#5e6654' if dead else '#767e84', top='#848a70' if dead else '#a8adac', dark=0.62, blotch=0.35)
    for r, z, h, n, j in ((4.5, 0, 0.42, 13, 0.3), (3.6, 0.38, 0.42, 11, 0.24)): k.cyl(r * 1.04, r, h, (0, 0, z), n=n, paint=S, jitter=j)
    for i in range(13):
        a = i / 13 * math.tau + 0.2; k.cyl(0.92, 0.72, 0.34 + k.r.random() * 0.14, (math.cos(a) * 3.05, math.sin(a) * 3.05, 0.78), n=8, paint=S, rot=(k.r.uniform(-3, 3), k.r.uniform(-3, 3), k.r.uniform(0, 90)), jitter=0.07)
    k.disc(2.75, (0, 0, 0.98), n=18, paint=water)
    for i in range(9): a = i * 2.4; r = 0.5 + 0.24 * i; k.cyl(0.11, 0.0, 0.5 + k.r.random() * 0.7, (math.cos(a) * r, math.sin(a) * r, 0.95), n=5, paint=water)
    for x, y, h, t in ((-3.1, -1.5, 2.2, 28), (3.1, -1.6, 2.5, -24), (-3.6, 1.3, 1.9, 60), (3.7, 1.2, 1.8, -60)): m = k.mark(); k.menhir(0, 0, h, 1.25, t, S=S); k.group(m, loc=(x, y, 0.5))
    if dead:
        for x, y, h, t in ((0, 3.9, 3.4, 0), (-3.3, 3.0, 2.8, 35)): k.torii(x, y, h, 1.4, t, P('#5a5a4c', '#6e6e5a'), P('#46463a', '#5a5a48'))
        k.tube([(3.6, 3.2, 0), (3.4, 3.1, 1.6), (4.4, 2.4, 2.2)], [0.3, 0.24, 0.1], P('#5a4a3a', '#6a5846'), n=6)
        for a in range(0, 360, 45): t = math.radians(a + 10); k.tube([(math.cos(t) * 5.0, math.sin(t) * 5.0, 0), (math.cos(t) * 4.7, math.sin(t) * 4.7, 0.9), (math.cos(t) * 4.0, math.sin(t) * 4.0, 1.5)], [0.2, 0.14, 0.02], P('#3c2e34', '#54404a'), n=5)
    else:
        for x, y, h, t in ((0, 4.1, 3.9, 0), (-3.5, 3.1, 3.2, 38), (3.5, 3.1, 3.2, -38)): k.torii(x, y, h, 1.5, t, P('#66747e', '#8494a0'), P('#46545e', '#64747e'))
        k.lantern(-4.8, -2.8); k.lantern(4.4, -3.2)
    for i in range(12): a = math.radians(-150 + i * 11); d = 5.3 + 0.55 * (i % 3); k.cyl(0.5, 0.44, 0.16, (math.cos(a) * d, math.sin(a) * d, 0), n=7, paint=S, jitter=0.1)
    [k.bush(x, y, 0.5) for x, y in ((-5.2, 0.6), (5.3, 0.4), (-1.9, 4.9), (2.0, 5.0))] if not dead else None
    return k

def dreamportal():
    """The portal to the Dream: an ancient oak whose roots part over a stone stage, the green gate turning in the arch between."""
    k = Elven('lm_dream_portal', 56, OLDSTONE); st = k.st; G = Paint('#3fd8a8', dark=1.0, glow=('#20b080', 0.3)); G2 = Paint('#90f8d0', dark=1.0, glow=('#50d0a0', 0.3))
    for i in range(3): k.box((6.0 - i * 0.9, 3.8 - i * 0.7, 0.36), (0, 0.4 + i * 0.1, i * 0.36), paint=st.tones[i], jitter=0.05)
    for i in range(4): k.box((2.2, 0.42, 1.08 - i * 0.27), (0, -1.5 - i * 0.4, 0), paint=st.tones[(i + 1) % 3])
    for s in (-1, 1):
        for i in range(4): k.box((0.95 - 0.06 * i, 0.9, 0.72), (s * 1.75, 0.6, 1.05 + i * 0.7), rot=(0, 0, k.r.uniform(-4, 4)), paint=st.tones[(i + (s > 0)) % 3])
        k.menhir(s * 2.9, -2.0, 2.2, 1.1, s * -16)
    k.box((4.6, 1.0, 0.6), (0, 0.6, 3.85), paint=st.trim)
    m = k.mark(); k.cyl(1.32, 1.32, 0.12, (0, 0.06, 0), rot=(90, 0, 0), n=18, paint=G)
    for q in range(3): k.tube([(math.cos(q * 2.09 + i * 0.42) * (0.16 + 0.1 * i), -0.1, math.sin(q * 2.09 + i * 0.42) * (0.16 + 0.1 * i)) for i in range(11)], [0.03 + 0.012 * i for i in range(11)], G2, n=5)
    k.group(m, rot=(-22, 0, 0)); k.group(m, loc=(0, -0.2, 2.45))
    # The oak behind and over it.
    o = k.mark()
    k.tube([(0, 4.6, 0), (0, 4.3, 3.5), (-0.3, 4.0, 7.0), (0.2, 4.2, 10.0)], [2.6, 2.0, 1.6, 1.1], BARK, n=14)
    for pts, r in (([(-0.6, 3.6, 5.8), (-1.8, 1.8, 5.2), (-3.2, 0.8, 3.4), (-4.2, 0.0, 1.2), (-5.4, -1.0, -0.1)], 0.7), ([(0.6, 3.6, 5.8), (1.8, 1.8, 5.2), (3.2, 0.8, 3.4), (4.3, 0.0, 1.2), (5.6, -0.8, -0.1)], 0.7), ([(-1.4, 4.4, 3.4), (-3.4, 3.8, 2.0), (-5.4, 3.0, 0.5), (-6.8, 2.6, -0.1)], 0.7), ([(1.4, 4.4, 3.4), (3.4, 3.8, 2.0), (5.4, 3.0, 0.5), (6.9, 2.4, -0.1)], 0.7)): k.tube(pts, [r * (1 - 0.2 * i) for i in range(len(pts))], BARK, n=8)
    for x, y, z in ((-4.0, 4.6, 10.6), (4.2, 4.8, 10.8), (0.4, 7.4, 11.0)): k.tube([(0, 4.2, 8.6), (x * 0.6, 4.2 + (y - 4.2) * 0.6, 9.6), (x, y, z)], [0.8, 0.5, 0.25], BARK, n=7)
    k.crown([(-4.2, 4.8, 11.4, 2.7), (4.3, 5.0, 11.6, 2.8), (0.3, 7.6, 12.0, 3.0), (0, 4.8, 13.2, 2.8), (-2.4, 2.8, 11.9, 1.8), (2.6, 2.9, 12.1, 1.8)], CROWN_G)
    k.group(o, loc=(0, 1.3, 0))
    for x, y, r in ((-1.2, -0.7, 0.35), (1.3, -0.8, 0.3), (-3.6, 0.6, 0.4), (3.4, 1.0, 0.4)): k.ball(r, (x, y, 1.1 if abs(x) < 2 else 0.2), scale=(1.4, 1.2, 0.5), paint=IVYP, sub=1, jitter=0.1)
    k.lantern(-4.6, -3.4, light=G2); k.lantern(4.2, -3.6, light=G2); [k.bush(x, y, 0.6) for x, y in ((-5.6, -0.6), (5.8, -0.4), (-2.2, -3.8))]; return k

def mathystra():
    """Mathystra's: broken rings of panelled marble wall, at two heights, round a sunken floor, fluted columns whole, snapped and fallen."""
    k = Elven('lm_marble_ruins', 57, MARBLE)
    k.slabs(4.4, 0, at=(0, 0.6)); k.st = MARBLE
    k.arcwall(5.6, 20, 76, 1.5, at=(0, 0.6)); k.arcwall(5.6, 108, 168, 1.5, at=(0, 0.6)); k.arcwall(7.6, 60, 122, 2.5, at=(0, 0.2)); k.arcwall(5.6, 196, 232, 1.2, at=(0, 0.6)); k.arcwall(5.6, 316, 344, 1.2, at=(0, 0.6))
    for x, y, h, b in ((-3.6, 5.2, 4.8, 0), (3.6, 5.2, 4.8, 0), (-1.3, 6.1, 4.8, 0), (1.3, 6.1, 3.0, 1), (-6.2, 1.8, 2.2, 1), (6.2, 2.2, 4.2, 0), (-5.0, -3.4, 1.6, 1), (5.3, -2.8, 2.6, 1)): k.fluted(x, y, h, 0.5, bool(b))
    m = k.mark(); k.box((3.4, 1.0, 0.55), (0, 0, 0), paint=MARBLE.trim); k.box((3.2, 0.8, 0.4), (0, 0, 0.55), paint=MARBLE.tones[2]); k.group(m, loc=(-2.45, 5.65, 5.3), rot=(0, 0, 21))
    k.fluted(-2.6, -4.6, 3.2, 0.5, True, (90, 0, 62)); k.fluted(4.2, -5.0, 2.2, 0.48, True, (90, 0, -35))
    for x, y, s in ((1.6, 2.2, 0.8), (-1.9, 1.4, 0.6), (2.6, -2.6, 0.7), (-3.2, -1.0, 0.55), (0.8, -4.4, 0.5)): k.box((s * 1.5, s, s * 0.8), (x, y, 0), rot=(k.r.uniform(-14, 14), k.r.uniform(-14, 14), k.r.uniform(0, 180)), paint=MARBLE.tones[k.r.randrange(3)])
    k.fluted(-0.5, 0.2, 1.5, 0.55, True); k.fluted(1.0, 0.9, 1.7, 0.5, True, (90, 0, 110))
    [k.bush(x, y, 0.5) for x, y in ((-4.4, 3.0), (4.6, 3.4), (-6.6, -1.2), (6.7, -0.6), (0, 5.4))]; return k

def dome(k, r, z, at, h, paint, ribs=10):
    """A shallow dome, ribbed."""
    st = k.st; k.ball(r, (*at, z), scale=(1, 1, h), paint=paint, sub=3)
    for i in range(ribs): a = i / ribs * math.tau; k.tube([(at[0] + math.cos(a) * r * 1.02 * math.cos(j / 6 * math.pi / 2), at[1] + math.sin(a) * r * 1.02 * math.cos(j / 6 * math.pi / 2), z + 0.06 + r * h * 1.02 * math.sin(j / 6 * math.pi / 2)) for j in range(7)], 0.12, st.trim, n=5)

def eldarath():
    """Eldarath's great temple: a round pale hall with tall blind arches all about, a shallow ribbed dome, a pillared porch at the
    head of a stair, low wings to either side, and drums of fallen columns before it."""
    S = Stone('#929c94', '#808c86', '#a0a898', '#aeb4a4', '#5e7874', '#48585a'); k = Elven('lm_eldarath_temple', 58, S); st = k.st; C = (0, 2.4); R = 4.6
    k.cyl(R + 0.8, R + 0.7, 0.35, (*C, 0), n=24, paint=st.foot); k.cyl(R + 0.4, R + 0.3, 0.4, (*C, 0.35), n=24, paint=st.tones[1])
    k.drum(R, R - 0.1, 0.7, 4.9, 5, n=18, at=C, proud=0.05)
    for i in range(12):
        a = i * 30 + 15; t = math.radians(a); q = k.mark(); k.box((0.62, 0.42, 4.2), (0, 0, 0.7), paint=st.trim); k.box((0.8, 0.55, 0.3), (0, 0, 4.6), paint=st.foot); k.group(q, rot=(0, 0, a + 90)); k.group(q, loc=(C[0] + math.cos(t) * (R + 0.12), C[1] + math.sin(t) * (R + 0.12), 0))
        b = a + 15
        if b % 360 == 270: continue
        t = math.radians(b); q = k.mark(); d = math.cos(math.radians(10)) * R + 0.06; k.round_door(-0.02, 0.95, 2.6, 1.3, wood=False, deep=0.3); k.group(q, rot=(0, 0, b + 90)); k.group(q, loc=(C[0] + math.cos(t) * d, C[1] + math.sin(t) * d, 0))
    k.ring(R + 0.5, 4.9, 0.32, C, n=24); k.ring(R + 0.25, 5.22, 0.42, C, n=24, paint=st.tones[0]); k.ring(R + 0.42, 5.64, 0.2, C, n=24)
    dome(k, R - 0.25, 5.8, C, 0.5, st.tones[1]); k.cyl(0.95, 0.7, 0.35, (*C, 5.8 + (R - 0.25) * 0.5 - 0.1), n=12, paint=st.trim)
    # The porch and its stair.
    k.box((3.7, 2.0, 0.7), (0, -2.9, 0), paint=st.tones[1]); k.box((2.6, 1.6, 3.0), (0, -2.0, 0.7), paint=st.tones[0]); k.round_door(-2.82, 1.4, 2.6, 0.7, wood=False)
    for x in (-1.55, 1.55): m = k.mark(); k.fluted(0, 0, 2.7, 0.32); k.group(m, loc=(x, -3.5, 0.7))
    k.box((4.1, 2.4, 0.5), (0, -2.7, 3.9), paint=st.trim); k.prism([(-2.2, 4.4), (2.2, 4.4), (0, 5.3)], -3.95, -1.6, st.tones[2]); k.box((1.0, 0.12, 0.3), (0, -3.98, 4.55), paint=st.foot); k.steps(-3.9, 4, 2.6, 0.175, 0.36)
    # The wings, low colonnades running off into ruin.
    for s in (-1, 1):
        k.box((3.4, 2.4, 0.35), (s * 6.7, 2.8, 0), paint=st.foot)
        for i, x in enumerate((5.6, 6.8, 8.0)): m = k.mark(); k.fluted(0, 0, 2.3 if s < 0 or i < 1 else (1.5, 0.9)[i - 1], 0.3, s > 0 and i > 0); k.group(m, loc=(s * x, 1.9, 0.35))
        k.box((3.0, 0.5, 2.4), (s * 6.6, 3.8, 0.35), paint=st.tones[2]) if s < 0 else k.box((1.6, 0.5, 1.5), (5.9, 3.8, 0.35), paint=st.tones[2])
        if s < 0: k.box((3.6, 2.7, 0.35), (-6.7, 2.8, 2.98), paint=st.trim); k.box((3.3, 2.3, 0.2), (-6.7, 2.8, 3.33), paint=st.tones[1])
    k.fluted(-4.9, -3.4, 2.6, 0.42, True); k.fluted(5.0, -3.0, 3.4, 0.42); k.fluted(3.9, -5.3, 2.6, 0.42, True, (90, 0, 58)); k.fluted(-3.0, -5.0, 1.0, 0.45, True)
    for x, y, s in ((-6.3, -1.8, 0.8), (6.8, -1.4, 0.7), (7.8, 0.4, 0.8)): k.box((s * 1.6, s, s * 0.8), (x, y, 0), rot=(k.r.uniform(-16, 16), k.r.uniform(-16, 16), k.r.uniform(0, 180)), paint=st.tones[k.r.randrange(3)])
    return k

def eldara():
    """The Tower of Eldara: a flared foot under a heavy band, one long tapering panelled shaft, a cage of ribs under a small dome."""
    k = Elven('lm_eldara_tower', 59, Stone('#9aa494', '#89958a', '#a8b09c', '#b8bea8', '#667a74', '#505c58')); st = k.st; n = 10
    for x, y, r in ((-3.4, 1.6, 1.7), (3.4, 1.2, 1.8), (2.0, 3.4, 1.6), (-2.0, 3.6, 1.6), (-3.8, -1.4, 1.0), (4.0, -1.2, 1.1)): k.rock(r, (x, y, 0), scale=(1.2, 1.1, 0.55), paint=ROCK, sub=2)
    k.cyl(3.1, 2.9, 0.5, (0, 0, 0), n=20, paint=st.foot); k.drum(2.55, 2.15, 0.5, 4.2, 5, n=n, proud=0.05); k.ring(2.5, 4.1, 0.35, n=20); k.ring(2.25, 4.45, 0.3, n=20, paint=st.foot)
    k.drum(1.95, 1.45, 4.7, 13.0, 10, n=n, proud=0.05)
    for i in range(8):
        a = math.radians(i * 45 + 22.5); c, s = math.cos(a), math.sin(a); k.tube([(c * 2.6, s * 2.6, 0.5), (c * 2.2, s * 2.2, 4.2)], [0.3, 0.22], st.trim, n=5); k.tube([(c * 2.0, s * 2.0, 4.7), (c * 1.5, s * 1.5, 13.0)], [0.26, 0.19], st.trim, n=5)
        for z, h in ((5.5, 2.4), (8.7, 2.1), (11.3, 1.2)): q = k.mark(); r = 1.95 - 0.5 * (z + h / 2 - 4.7) / 8.3; k.box((0.5, 0.2, h), (0, -r + 0.02, z), paint=VOID if i % 2 == 0 and z < 9 else st.foot); k.group(q, rot=(0, 0, i * 45))
    k.corbels(1.6, 12.6, 16); k.ring(1.9, 13.0, 0.35, n=20); k.ring(1.7, 13.35, 0.25, n=20, paint=st.foot); k.cyl(1.0, 0.95, 1.6, (0, 0, 13.5), n=10, paint=VOID)
    for i in range(8): a = math.radians(i * 45); k.box((0.4, 0.32, 1.6), (math.cos(a) * 1.3, math.sin(a) * 1.3, 13.5), rot=(0, 0, i * 45 + 90), paint=st.trim)
    k.ring(1.62, 15.1, 0.3, n=20); dome(k, 1.45, 15.4, (0, 0), 0.72, st.tones[1]); k.ball(0.22, (0, 0, 16.6), paint=st.trim, sub=1)
    k.round_door(-2.6, 1.2, 2.2, 0.75, wood=False); k.steps(-2.85, 4, 1.8, 0.19, 0.36)
    k.fluted(-4.6, -3.2, 1.6, 0.4, True); k.fluted(4.2, -3.8, 2.2, 0.4, True, (90, 0, 50)); return k

def diremaul():
    """Dire Maul's gate: two huge eight-sided pylons, each a banded stack of tall panels under a low cap, and between them, further
    in, the tall bare gate, two pairs of pillars under one flat beam; ivy over all of it."""
    k = Elven('lm_dire_gate', 60, MARBLE); st = k.st
    def panel(X, r0, r1, z, h, n=8):
        for i in range(n):
            a = 360 / n * i + 22.5 * 0; q = k.mark(); r = (r0 + r1) / 2 * math.cos(math.pi / n); w = 2 * r * math.tan(math.pi / n)
            k.box((w * 0.62, 0.24, h * 0.78), (0, -r - 0.02, z + h * 0.1), paint=st.foot); k.box((w * 0.4, 0.3, h * 0.6), (0, -r - 0.04, z + h * 0.18), paint=st.tones[i % 3]); k.group(q, rot=(0, 0, a)); k.group(q, loc=(X, 0.6, 0))
            t = math.radians(a + 180 / n - 90); k.tube([(X + math.cos(t) * r0 * 1.0, 0.6 + math.sin(t) * r0, z), (X + math.cos(t) * r1, 0.6 + math.sin(t) * r1, z + h)], 0.27, st.trim, n=6)
    for s in (-1, 1):
        X = s * 6.4; k.cyl(3.15, 3.0, 0.8, (X, 0.6, 0), n=8, paint=st.foot, rot=(0, 0, 22.5)); k.cyl(2.65, 2.5, 5.4, (X, 0.6, 0.8), n=8, paint=st.tones[1], rot=(0, 0, 22.5)); panel(X, 2.68, 2.53, 0.8, 5.4)
        k.cyl(2.95, 2.95, 0.42, (X, 0.6, 6.1), n=8, paint=st.trim, rot=(0, 0, 22.5)); k.cyl(2.35, 2.25, 2.2, (X, 0.6, 6.5), n=8, paint=st.tones[0], rot=(0, 0, 22.5)); panel(X, 2.38, 2.28, 6.5, 2.2)
        k.cyl(2.75, 2.75, 0.4, (X, 0.6, 8.7), n=8, paint=st.trim, rot=(0, 0, 22.5)); k.cyl(2.6, 0.7, 1.2, (X, 0.6, 9.1), n=8, paint=st.tones[2], rot=(0, 0, 22.5)); k.cyl(0.75, 0.6, 0.35, (X, 0.6, 10.2), n=8, paint=st.trim)
        for x, y, z, L in ((s * 1.5, -1.9, 8.9, 5.0), (-s * 0.9, -2.2, 6.3, 3.4), (s * 2.6, -0.9, 6.3, 4.2)): k.ball(0.75, (X + x, 0.6 + y, z), scale=(1.4, 0.9, 0.45), paint=IVYP, sub=2, jitter=0.2); k.tube([(X + x, 0.45 + y, z), (X + x * 1.12, 0.3 + y, z - L * 0.4), (X + x * 1.02, 0.25 + y, z - L)], [0.26, 0.2, 0.05], IVYP, n=5)
        for x in (1.9, 3.1): 
            m = k.mark(); k.box((1.05, 1.05, 0.6), (0, 0, 0), paint=st.foot); k.fluted(0, 0, 6.6, 0.42); k.group(m, loc=(s * x - (0.35 * s if x > 2 else 0), 4.0, 0))
        for i, h in enumerate((2.2, 1.3)): k.wall((s * (9.6 + i * 1.3) - 0.65, 0.9), (s * (9.6 + i * 1.3) + 0.65, 0.9), 0, h, max(2, round(h / 0.7)), 2, thick=0.9)
    k.box((8.2, 1.7, 0.75), (0, 4.0, 7.05), paint=st.tones[0]); k.box((8.6, 2.0, 0.35), (0, 4.0, 7.8), paint=st.trim); k.box((8.3, 1.85, 0.2), (0, 4.0, 6.98), paint=st.foot)
    k.ball(0.9, (2.4, 3.3, 8.1), scale=(1.6, 0.8, 0.4), paint=IVYP, sub=2, jitter=0.2); k.tube([(2.6, 3.0, 8.0), (2.7, 2.95, 6.4), (2.6, 2.95, 5.2)], [0.24, 0.18, 0.05], IVYP, n=5)
    for i in range(8):
        for j in range(4): k.box((1.05, 0.95, 0.12 + k.r.random() * 0.06), ((j - 1.5) * 1.12, 4.0 - i * 1.02, 0), rot=(0, 0, k.r.uniform(-4, 4)), paint=st.tones[(i * 2 + j) % 3]) if k.r.random() > 0.18 else None
    k.lantern(-2.9, -4.2); k.lantern(2.6, -4.2)
    for x, y, s in ((-3.4, -3.0, 0.7), (8.9, -2.6, 0.8), (-9.4, -1.8, 0.9)): k.box((s * 1.5, s, s * 0.8), (x, y, 0), rot=(k.r.uniform(-14, 14), k.r.uniform(-14, 14), k.r.uniform(0, 180)), paint=st.tones[k.r.randrange(3)])
    [k.bush(x, y, 0.65) for x, y in ((-3.6, -0.6), (3.6, -0.4), (-9.6, -0.4), (9.9, -0.2))]; return k

def glaive():
    """The Master's Glaive: a giant's sword, its blade driven down through the bleached skull of an Old God's beast, only its hilt
    standing: the long bowed guard, the lit blue panel in its orange frame, a second guard, the orange pommel. The beast's thick
    plated coils, mossed green along the back, loop out of the ground round it."""
    k = Elven('lm_masters_glaive', 61, OLDSTONE); H = Paint('#8d8474', top='#bdb29c', dark=0.55, blotch=0.4, var='#7c7262'); G = Paint('#3f5836', top='#5f7a48', dark=0.6, blotch=0.4); W = P('#7a684c', '#988460'); O = P('#a85a24', '#cc7a34'); BL = Paint('#5fd0e8', dark=1.0, glow=('#40a8d0', 0.3))
    def coil(p, q, h, r, n=8):
        (ax, ay), (bx, by) = p, q; d = Vector((bx - ax, by - ay, 0)); pts = [Vector((ax, ay, 0)) + d * (0.5 - 0.5 * math.cos(math.pi * i / n)) + Vector((0, 0, math.sin(math.pi * i / n) * h - 0.5 * (i in (0, n)))) for i in range(n + 1)]; mid = Vector(((ax + bx) / 2, (ay + by) / 2, -0.2))
        for i in range(n):
            a, b = pts[i], pts[i + 1]; c = b - a; k.tube([a - c * 0.04, a + c * 0.5, b + c * 0.02], [r * 1.0, r * 1.07, r * 0.93], H, n=10)
            m = (a + b) / 2; o = (m - mid).normalized(); k.tube([a + o * r * 0.62 - c * 0.02, m + o * r * 0.78, b + o * r * 0.6], [r * 0.55, r * 0.62, r * 0.52], G, n=7)
    coil((-8.0, 2.6), (-3.6, 3.2), 2.7, 0.95); coil((3.2, 4.4), (7.6, 2.2), 3.3, 1.1); coil((-7.2, -3.6), (-3.4, -1.6), 1.9, 0.8); coil((3.8, -1.4), (7.4, -3.6), 1.7, 0.75); coil((-2.4, 6.0), (1.6, 6.4), 2.0, 0.8)
    # (The skull: long, high-domed, a deep socket each side, cracked, the jaw sunk in the earth.)
    N = 14; rows = ((-3.7, 0.75, 0.7, 0.35), (-3.2, 1.15, 1.15, 0.55), (-2.0, 1.45, 1.6, 0.8), (-0.8, 1.75, 2.3, 1.0), (0.6, 2.2, 2.9, 1.1), (2.0, 2.15, 2.8, 1.0), (3.0, 1.4, 1.9, 0.9), (3.4, 0.6, 0.9, 0.8)); v = []
    for y, w, h, z in rows:
        for i in range(N): a = i / N * math.tau; v.append((math.cos(a) * w * (1 + 0.05 * math.sin(i * 2.3 + y)), y, z + math.sin(a) * h * (0.75 if math.sin(a) > 0 else 0.6) * (1 + 0.04 * math.sin(i * 3.1 + y * 2))))
    L = len(rows); k.mesh(v, [list(range(N))[::-1], list(range((L - 1) * N, L * N))] + [[l * N + i, l * N + (i + 1) % N, l * N + N + (i + 1) % N, l * N + N + i] for l in range(L - 1) for i in range(N)], H)
    for s in (-1, 1):
        k.ball(0.52, (s * 1.42, -1.35, 1.75), scale=(0.8, 1, 0.85), paint=VOID, sub=2); k.tube([(s * 0.95, -2.35, 1.95), (s * 1.35, -1.75, 2.45), (s * 1.75, -0.8, 2.4), (s * 2.0, 0.1, 1.9)], [0.12, 0.26, 0.3, 0.14], H, n=6)
        for i in range(4): k.cyl(0.13, 0.03, 0.5, (s * (0.35 + 0.22 * i), -3.72 + 0.3 * i, 0.5), rot=(180, 0, 0), n=5, paint=P('#cfc6ae', '#e6dec8'))
        k.tube([(s * 1.6, 1.6, 2.4), (s * 2.4, 2.4, 2.6), (s * 3.0, 3.4, 2.0)], [0.4, 0.3, 0.05], H, n=7)
    for x, y, r in ((-0.7, 0.9, 0.7), (0.9, 1.9, 0.8), (-1.4, 2.0, 0.6)): k.ball(r, (x, y, 2.95 - abs(x) * 0.35), scale=(1.2, 1.2, 0.35), paint=G, sub=2, jitter=0.15)
    m = k.mark(); k.prism([(-0.75, -2.0), (0.75, -2.0), (0.75, 0.3), (-0.75, 0.3)], -0.22, 0.22, P('#8c98a4', '#b4bec8'))
    k.tube([(-3.6, 0, -1.7), (-2.6, 0, -0.5), (-1.3, 0, 0.2), (0, 0, 0.42), (1.3, 0, 0.2), (2.6, 0, -0.5), (3.6, 0, -1.7)], [0.12, 0.34, 0.42, 0.46, 0.42, 0.34, 0.12], W, n=7)
    k.prism([(-0.78, 0.5), (0.78, 0.5), (0.66, 3.7), (-0.66, 3.7)], -0.34, 0.34, O); k.prism([(-0.5, 0.85), (0.5, 0.85), (0.42, 3.35), (-0.42, 3.35)], -0.44, 0.44, BL)
    k.tube([(-1.7, 0, 3.3), (-0.8, 0, 3.8), (0, 0, 3.95), (0.8, 0, 3.8), (1.7, 0, 3.3)], [0.08, 0.26, 0.3, 0.26, 0.08], W, n=6)
    k.prism([(-0.42, 4.05), (0.42, 4.05), (0.48, 5.4), (0.0, 5.95), (-0.48, 5.4)], -0.3, 0.3, O)
    for i in range(3): k.box((0.7, 0.72, 0.1), (0, 0, 4.3 + i * 0.4), rot=(0, 24 - 48 * (i % 2), 0), paint=P('#d8a04c', '#ecc070'))
    for x, L in ((-0.9, 1.1), (1.0, 0.8), (-2.2, 0.8)): k.tube([(x, -0.35, 0.2 - abs(x) * 0.2), (x * 1.05, -0.45, -0.4 - abs(x) * 0.2), (x, -0.42, -L)], [0.2, 0.14, 0.03], IVYP, n=5)
    k.group(m, rot=(6, -14, 12)); k.group(m, loc=(0.1, 0.4, 3.3))
    k.rock(0.8, (-4.6, 0.4, 0), paint=ROCK); k.rock(0.6, (4.4, -0.6, 0), paint=ROCK); return k

def bashal():
    """Bashal'Aran's: no ring left, only shafts, some still under a slab of their beam, others leaning or in drums on the ground."""
    k = Elven('lm_fallen_columns', 63, MARBLE); st = k.st
    for x, y, h in ((-4.6, 3.6, 4.6), (4.4, 3.8, 5.2), (1.6, 5.4, 4.2)): k.fluted(x, y, h, 0.55)
    for x, y, z, w, t in ((4.4, 3.8, 5.6, 2.6, 24), (-4.0, 3.7, 5.0, 3.6, -8)): k.box((w, 1.1, 0.7), (x, y, z), rot=(0, 5, t), paint=st.tones[2], jitter=0.08); k.box((w * 0.96, 1.25, 0.2), (x, y, z - 0.1), rot=(0, 5, t), paint=st.foot)
    k.fluted(-2.9, 3.8, 4.3, 0.5); k.fluted(-6.3, -0.4, 1.8, 0.55, True); k.fluted(6.0, -0.6, 2.4, 0.55, True); k.fluted(2.6, -3.8, 1.2, 0.55, True); k.fluted(-0.6, 5.6, 2.0, 0.55, True)
    m = k.mark(); k.fluted(0, 0, 5.2, 0.5, True, (0, -58, 0)); k.group(m, loc=(5.0, 0.9, 0.2), rot=(0, 0, 0)); 
    for x, y, t, L in ((-3.6, -3.6, 72, 2.6), (0.6, -5.2, -40, 1.7), (-1.0, 1.4, 20, 2.0)): k.fluted(x, y, L, 0.55, True, (90, 0, t))
    k.arcwall(4.6, 200, 238, 1.3, at=(0, 0.4)); k.arcwall(6.4, 62, 92, 1.6, at=(0, 0.2)); k.slabs(2.8, 0, at=(0, 0.6), inner=0.6)
    for x, y, s in ((3.2, -1.6, 0.9), (-2.4, 0.2, 0.7), (4.6, -4.4, 0.7), (-5.6, -3.2, 0.8)): k.box((s * 1.6, s, s * 0.9), (x, y, 0), rot=(k.r.uniform(-14, 14), k.r.uniform(-14, 14), k.r.uniform(0, 180)), paint=st.tones[k.r.randrange(3)])
    [k.bush(x, y, 0.5) for x, y in ((-5.4, 2.2), (5.8, 2.4), (2.4, 4.6), (-3.0, -5.0))]; return k

def quel():
    """The high elves' lodge (Quel'Lithien, Quel'Danil): a long steep hall with two vast horns sweeping up off its ridge, and before
    it a porch with a rippled eave, a pointed arch and squat stone piers; low walls running off to each side."""
    k = Elven('lm_quel_lodge', 64, Stone('#7f8578', '#6e7568', '#8d927f', '#9ba08a', '#59604f', '#434a40')); st = k.st; T = Roof('#5c6c58', '#4e5e4c', '#8a7a58'); W = P('#75694c', '#8a7d5c')
    k.box((7.0, 7.4, 0.5), (0, 1.8, 0), paint=st.foot); k.box((5.4, 6.4, 2.4), (0, 2.0, 0.5), paint=W)
    for s in (-1, 1):
        for y in (-1.1, 0.9, 2.9, 5.1): k.box((0.4, 0.4, 2.3), (s * 2.75, y, 0.5), paint=BEAM)
        k.box((3.6, 3.0, 2.3), (s * 4.7, 3.2, 0), paint=W); k.box((3.9, 3.3, 0.3), (s * 4.7, 3.2, 2.3), paint=T.rows[0]); k.box((3.7, 0.2, 0.3), (s * 4.7, 1.65, 0), paint=st.tones[1]); k.window(s * 4.9, 1.7, 0.95, 1.0, 0.8, frame=BEAM, glass=MOON)
    k.pitched(2.9, 3.9, 3.4, -1.6, 5.6, T, rows=8, sag=0.9, lift=0.9, bow=-0.36, over=1.1, ends=W)
    for y, q, H in ((-1.7, -1, 3.0), (5.7, 1, 2.2)):  # (The horns: the ridge itself swept on up, broad and square-ended.)
        for i, (a, b) in enumerate((((y - q * 1.6, 7.0), (y, 7.75)), ((y, 7.75), (y + q * 0.7, 7.75 + H * 0.5)), ((y + q * 0.7, 7.75 + H * 0.5), (y + q * 0.9, 7.75 + H)))): k.tube([(0, a[0], a[1]), (0, b[0], b[1])], [0.42 + 0.06 * i, 0.48 + 0.06 * i], BEAM, n=6)
        for s in (-1, 1): k.tube([(s * 0.1, y + q * 0.05, 7.5), (s * 1.5, y + q * 0.08, 5.5), (s * 3.0, y + q * 0.1, 4.1), (s * 4.2, y + q * 0.14, 3.3), (s * 4.9, y + q * 0.2, 3.5)], [0.3, 0.3, 0.3, 0.34, 0.3], BEAM, n=6)
    # The porch.
    for s in (-1, 1): k.cyl(0.62, 0.52, 2.3, (s * 1.95, -3.7, 0), n=9, paint=st.tones[0]); k.ring(0.68, 0.0, 0.35, (s * 1.95, -3.7), n=9, paint=st.foot); k.ring(0.66, 2.2, 0.28, (s * 1.95, -3.7), n=9)
    m = k.mark(); k.pitched(1.75, 2.5, 1.5, -4.4, -1.3, T, rows=5, sag=0.0, bow=0.5, over=0.85); 
    k.tube([(-2.9, -4.45, 2.35)] + [(x, -4.5, 2.35 + 1.75 * (1 - abs(x) / 2.9) ** 0.62 + 0.09 * math.sin(i * 2.4)) for i, x in enumerate([-2.5 + 0.5 * j for j in range(11)])] + [(2.9, -4.45, 2.35)], 0.23, P('#8f9478', '#aab08e'), n=6)
    k.prism([(-0.95, 0.5), (0.95, 0.5), (0.95, 2.1), (0.55, 2.9), (0, 3.35), (-0.55, 2.9), (-0.95, 2.1)], -1.35, -1.0, VOID); k.tube([(-1.05, -1.4, 0.5), (-1.05, -1.4, 2.1), (-0.6, -1.4, 3.0), (0, -1.4, 3.5), (0.6, -1.4, 3.0), (1.05, -1.4, 2.1), (1.05, -1.4, 0.5)], 0.15, BEAM, n=6)
    k.box((3.2, 2.6, 0.3), (0, -2.9, 0.1), paint=W); k.box((2.8, 1.0, 0.14), (0, -4.7, 0.06), rot=(6, 0, 0), paint=PALE)
    for s in (-1, 1): k.cyl(0.03, 0.03, 0.5, (s * 1.0, -4.3, 2.3), n=4, paint=IRON); k.ball(0.19, (s * 1.0, -4.3, 2.2), scale=(1, 1, 1.35), paint=GLOW, sub=1)
    k.lantern(-4.3, -3.4); k.lantern(3.8, -3.6); [k.bush(x, y, 0.55) for x, y in ((-3.6, -1.2), (3.7, -1.3), (6.8, 1.4))]; return k

def furbolg():
    """A furbolg den: giant hollow logs laid as halls, hide stretched at their mouths, a carved totem with a beaked face and spread
    arms, a ring-fire, pots and honey-coloured gourds."""
    k = Elven('lm_furbolg_logs', 65, OLDSTONE); LOG = Paint('#6a4a34', top='#8c6848', dark=0.6, blotch=0.35, var='#573c2a'); IN = P('#c09a62', '#d4b27c'); HIDE = Paint('#a08462', top='#bca07c', dark=0.65, blotch=0.35)
    def log(x, y, L, r, turn, flap=True):
        m = k.mark(); N = 16; v = []
        for yy, q in ((0, 1.0), (L * 0.5, 1.06), (L, 0.97)):
            for i in range(N): a = i / N * math.tau; f = q * (1 + 0.05 * math.sin(i * 2.7)); v.append((math.cos(a) * r * f, yy, r * 0.82 + math.sin(a) * r * f))
        for i in range(N): a = i / N * math.tau; v.append((math.cos(a) * r * 0.8, 0.02, r * 0.82 + math.sin(a) * r * 0.8))
        k.mesh(v, [list(range(2 * N, 3 * N))] + [[l * N + i, l * N + (i + 1) % N, l * N + N + (i + 1) % N, l * N + N + i] for l in (0, 1) for i in range(N)], LOG)
        k.mesh([v[i] for i in range(N)] + [v[3 * N + i] for i in range(N)] + [(math.cos(i / N * math.tau) * r * 0.78, 0.9, r * 0.82 + math.sin(i / N * math.tau) * r * 0.78) for i in range(N)], [[i, (i + 1) % N, N + (i + 1) % N, N + i] for i in range(N)] + [[N + i, N + (i + 1) % N, 2 * N + (i + 1) % N, 2 * N + i] for i in range(N)], IN)
        k.cyl(r * 0.79, r * 0.79, 0.06, (0, 0.95, r * 0.82), rot=(90, 0, 0), n=N, paint=VOID)
        for yy in (0.5, L * 0.55, L - 0.4): k.tube([(math.cos(a) * r * 1.1, yy, r * 0.82 + math.sin(a) * r * 1.1) for a in [math.pi * (-0.25 + 1.5 * j / 10) for j in range(11)]], 0.1, P('#b09870', '#c8b088'), n=5)
        if flap:  # (a hide awning propped before it)
            k.mesh([(-r * 1.15, 0.3, r * 1.75), (r * 1.15, 0.3, r * 1.75), (r * 1.3, -1.7, r * 1.35), (0, -1.9, r * 1.2), (-r * 1.3, -1.7, r * 1.35), (0, 0.3, r * 1.95)] + [(a, b, c - 0.1) for a, b, c in ((-r * 1.15, 0.3, r * 1.75), (r * 1.15, 0.3, r * 1.75), (r * 1.3, -1.7, r * 1.35), (0, -1.9, r * 1.2), (-r * 1.3, -1.7, r * 1.35), (0, 0.3, r * 1.95))], [[0, 4, 3, 5], [5, 3, 2, 1], [6, 11, 9, 10], [11, 7, 8, 9], [0, 6, 10, 4], [4, 10, 9, 3], [3, 9, 8, 2], [2, 8, 7, 1]], HIDE)
            for s in (-1, 1): k.tube([(s * r * 1.25, -1.6, 0), (s * r * 1.3, -1.7, r * 1.55)], 0.09, LOG, n=6)
        for i in range(3): k.ball(0.5, (k.r.uniform(-0.6, 0.6) * r, L * (0.3 + 0.25 * i), r * 1.78), scale=(1.3, 1.2, 0.4), paint=IVYP, sub=2, jitter=0.15)
        k.tube([(r * 0.7, L * 0.7, r * 1.3), (r * 1.4, L * 0.74, r * 1.7), (r * 1.6, L * 0.72, r * 2.2)], [0.3, 0.22, 0.12], LOG, n=6); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
    log(-2.9, 0.4, 5.0, 1.75, 24); log(3.2, 1.0, 4.6, 1.55, -30); log(0.2, 4.4, 3.4, 1.2, -4, False)
    # The totem.
    m = k.mark(); k.cyl(0.52, 0.44, 4.2, (0, 0, 0), n=9, paint=LOG)
    for z, c in ((0.5, IN), (1.75, P('#a04a34', '#bc6248')), (3.0, IN)):
        k.ring(0.6, z - 0.12, 0.14, n=9, paint=P('#573c2a', '#6a4a34')); k.box((0.95, 0.36, 0.28), (0, -0.4, z + 0.62), paint=c); k.prism([(-0.2, z + 0.62), (0.2, z + 0.62), (0, z + 0.12)], -0.95, -0.4, c)
        for s in (-1, 1): k.ball(0.13, (s * 0.24, -0.56, z + 0.5), paint=Paint('#f0d060', dark=1.0), sub=1)
    for s in (-1, 1): k.tube([(s * 0.3, 0, 3.0), (s * 1.3, 0, 3.4), (s * 2.0, 0, 3.15)], [0.24, 0.22, 0.08], LOG, n=6); [k.box((0.1, 0.06, 0.6), (s * (0.8 + 0.38 * i), 0, 2.6), rot=(0, s * -8, 0), paint=IN) for i in range(3)]; k.tube([(s * 0.25, 0, 4.1), (s * 0.45, 0, 4.7), (s * 0.35, 0, 5.1)], [0.17, 0.12, 0.02], LOG, n=5)
    k.group(m, loc=(0, 1.0, 0))
    for i in range(8): a = i / 8 * math.tau; k.rock(0.27, (math.cos(a) * 0.8, -3.4 + math.sin(a) * 0.8, 0.05), paint=ROCK)
    for a in (20, 140, 260): t = math.radians(a); k.tube([(math.cos(t) * 0.6, -3.4 + math.sin(t) * 0.6, 0.08), (0, -3.4, 0.55)], 0.1, LOG, n=5)
    k.cyl(0.36, 0.0, 0.95, (0, -3.4, 0.2), n=6, paint=Paint('#ff9a30', dark=1.0, glow=('#ff7a18', 0.3)))
    for x, y, r in ((-4.6, -2.6, 0.42), (-3.9, -3.1, 0.32), (4.7, -2.0, 0.42), (2.3, -3.4, 0.3)): k.cyl(r * 0.7, r, r * 1.1, (x, y, 0), n=9, paint=P('#9a5a34', '#b87848')); k.cyl(r, r * 0.65, r * 0.5, (x, y, r * 1.1), n=9, paint=P('#8a4c2c', '#a4663c'))
    for x, y in ((-1.9, -4.2), (1.5, -4.5), (5.3, -2.7)): k.ball(0.3, (x, y, 0.22), scale=(1.1, 1, 0.8), paint=P('#c89a34', '#e0b850'), sub=2)
    return k

ALL = { 'raynewood': raynewood, 'hall': lambda: hall('lm_elven_hall', Roof('#463c70', '#3a305e', '#8a6a4a')), 'hall_violet': lambda: hall('lm_elven_hall_violet', VIOLET_R, 62), 'sentinel': sentinel, 'barrow': barrow,
    'well': lambda: well('lm_grove_well', WELL), 'well_dead': lambda: well('lm_tainted_well', TAINT, True), 'dream': dreamportal, 'mathystra': mathystra, 'eldarath': eldarath, 'eldara': eldara, 'diremaul': diremaul,
    'glaive': glaive, 'bashal': bashal, 'quel': quel, 'furbolg': furbolg }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
