# Orgrimmar's buildings, each after WoW's own pictures (the census: docs/orgrimar.md): the orcs' six-sided huts, walls flaring out
# over grey boulders, heavy lashed timbers at the corners, white fur under wide red-tiled roofs, tusks and studs; the bank under
# its Sky Tower; the Hall of the Brave; Grommash Hold between its towers; the trolls' thatched lodges on stilts; the dens in the
# Cleft of Shadow; the gate. On lm_horde.py's kit. In metres, the front toward -Y.
#
#   python scripts/blender/lm_orgrimar.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from lm_horde import *

DAUB = P('#b08a5a', '#c49c68', 0.8, 0.22, var='#a07a4c'); DAUB_D = P('#96734a', '#a88356', 0.8, 0.22, var='#866440')
BOULDER = Paint('#5c6068', top='#84888e', dark=0.62, blotch=0.35, var='#6c6a6c'); SLAB = P('#74767c', '#8e9096', 0.75, 0.3, var='#62646c')
BEAM = P('#4e3422', '#664630', 0.75, 0.3, var='#5c402a'); BEAM_L = P('#6e4c30', '#865e3c', 0.75, 0.3); FUR = P('#c8c0ae', '#e0dacb', 0.85, 0.2)
RED_T = [P('#5d2e24', None, 0.88, 0.34, var='#4c231b'), P('#6b392c', None, 0.88, 0.34, var='#572d23'), P('#4f261f', None, 0.88, 0.34, var='#603127')]
DUSK_T = [P('#3c2c44', None, 0.9, 0.3, var='#30243a'), P('#4a3650', None, 0.9, 0.3, var='#3a2a42')]
STRAW = [P('#957434', None, 0.85, 0.36, var='#7c5f28'), P('#a8853e', None, 0.85, 0.36, var='#8e6f32'), P('#826328', None, 0.85, 0.36, var='#987638')]
CAPWOOD = P('#7c7266', '#948a7c', 0.75, 0.3, var='#6a6156'); WHITEWOOD = P('#a89a80', '#bcae94', 0.78, 0.3, var='#8e8068'); PALEROCK = Stone('#8a8276', '#7a7268', '#989084', '#a49c90', '#5e5a56', '#4a4642')
LAMP = Paint('#ffb850', dark=1.0, glow=('#e8901c', 0.35)); VIOLET = Paint('#a070ff', dark=1.0, glow=('#7a48ff', 0.45)); VIOLET_L = Paint('#d0b0ff', dark=1.0, glow=('#a878ff', 0.45)); EMBER = Paint('#ff7a28', dark=1.0, glow=('#ff5a10', 0.4))
WATER = Paint('#2c7c86', top='#3a96a0', dark=0.95, blotch=0.3, freq=0.5, glow=('#154a54', 0.15)); PAVED = P('#a8886a', '#b89878', 0.9, 0.25, var='#94765a')

def ring(n, r, turn=0.0, sx=1.0, sy=1.0):
    """An n-sided ring with a flat side to the front."""
    return [(math.cos(math.radians(-90 + turn + 360 * (i + 0.5) / n)) * r * sx, math.sin(math.radians(-90 + turn + 360 * (i + 0.5) / n)) * r * sy) for i in range(n)]
def mix(a, b, t): return tuple(p + (q - p) * t for p, q in zip(a, b))

class Orc(Horde):
    def beam(self, a, b, w=0.22, paint=BEAM, w2=None): self.tube([a, b], [w, w2 or w], paint, n=4, spin=math.pi / 4)
    def loft(self, n, prof, paint, at=(0, 0), turn=0.0, sx=1.0, sy=1.0):
        """Many-sided walls through (radius, height) rings."""
        v = [(at[0] + x, at[1] + y, z) for r, z in prof for x, y in ring(n, r, turn, sx, sy)]; L = len(prof)
        self.mesh(v, [list(range(n))[::-1], list(range((L - 1) * n, L * n))] + [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(L - 1) for i in range(n)], paint)
    def tiled(self, n, r0, z0, r1, z1, rows=4, at=(0, 0), turn=0.0, paints=RED_T, sx=1.0, sy=1.0, size=0.95, under=True, ridge=True):
        """A many-sided roof in rows of thick lapped tiles, ragged along the eaves, a timber down each hip."""
        if under: self.loft(n, [(r0 * 0.98, z0 - 0.02), (r1, z1 - 0.08)], BEAM, at, turn, sx, sy)
        bms = [bmesh.new() for _ in paints]
        for k in range(rows):
            a, b = k / rows, (k + 1) / rows; lo = [(x + at[0], y + at[1], z0 + (z1 - z0) * a) for x, y in ring(n, r0 + (r1 - r0) * a, turn, sx, sy)]; hi = [(x + at[0], y + at[1], z0 + (z1 - z0) * min(1, b + 0.05)) for x, y in ring(n, r0 + (r1 - r0) * min(1, b + 0.05), turn, sx, sy)]
            for i in range(n):
                p, q, s, t = lo[i], lo[(i + 1) % n], hi[(i + 1) % n], hi[i]; m = max(2, round(math.dist(p, q) / size)); m0 = m
                for j in range(m0):
                    u, w = j / m0, (j + 1) / m0; A, B, C, D = mix(p, q, u), mix(p, q, w), mix(t, s, w), mix(t, s, u); d = self.r.uniform(0.1, 0.19); down = self.r.uniform(0.0, 0.16); e = (0, 0, d)
                    out = Vector(((A[0] + B[0]) / 2 - at[0], (A[1] + B[1]) / 2 - at[1], 0)); out = out.normalized() * down if out.length else out
                    A, B = (A[0] + out.x, A[1] + out.y, A[2] - down * 0.6), (B[0] + out.x, B[1] + out.y, B[2] - down * 0.6); bm = self.r.choice(bms)
                    v = [bm.verts.new(c) for c in (A, B, C, D)] + [bm.verts.new((c[0], c[1], c[2] + d)) for c in (A, B)]
                    for f in ((4, 5, 2, 3), (0, 1, 5, 4), (0, 4, 3), (1, 2, 5)): bm.faces.new([v[i2] for i2 in f])
        for bm, p in zip(bms, paints): self._add(bm, p)
        if ridge:
            for (x0, y0), (x1, y1) in zip(ring(n, r0 * 1.03, turn, sx, sy), ring(n, r1, turn, sx, sy)): self.tube([(at[0] + x0, at[1] + y0, z0 + 0.12), (at[0] + x1, at[1] + y1, z1 + 0.14)], [0.17, 0.13], BEAM, n=5)
    def fur(self, n, r, z, at=(0, 0), turn=0.0, h=0.3, sx=1.0, sy=1.0):
        """White fur hanging ragged under the eaves."""
        P2 = ring(n, r, turn, sx, sy); v = []; f = []
        for i in range(n):
            a, b = P2[i], P2[(i + 1) % n]; m = max(4, round(math.dist(a, b) / 0.42)); s = len(v)
            for j in range(m + 1): x, y = mix(a, b, j / m); v += [(at[0] + x, at[1] + y, z), (at[0] + x * 1.02, at[1] + y * 1.02, z - h * (self.r.uniform(0.75, 1.2) if j % 2 else 0.4))]
            f += [[s + 2 * j, s + 2 * j + 2, s + 2 * j + 3, s + 2 * j + 1] for j in range(m)]
        self.mesh(v, f, FUR); self.mesh([(x * 0.985, y * 0.985, z) for x, y, z in v], [q[::-1] for q in f], FUR)
    def stud(self, x, y, z, s=0.2, rot=0): self.cyl(s, 0.0, s * 1.1, (x, y, z), rot=(90, 0, rot), n=4, paint=STEEL)
    def horn(self, x, y, z, h, out=0.3, r=0.2, a=None, band=True):
        """A tusk standing up off a corner, curving outward and in again."""
        a = math.atan2(y, x) if a is None else a; c, s = math.cos(a), math.sin(a); self.tube([(x, y, z), (x + c * out, y + s * out, z + h * 0.35), (x + c * out * 1.1, y + s * out * 1.1, z + h * 0.7), (x + c * out * 0.5, y + s * out * 0.5, z + h)], [r, r * 0.9, r * 0.6, 0.02], TUSK, n=6)
        if band: self.cyl(r * 1.2, r * 1.15, r * 0.9, (x, y, z), n=6, paint=BAND)
    def cap(self, x, y, z, s=0.3): self.cyl(s * 0.75, s, s * 0.7, (x, y, z), n=5, paint=SLAB); self.cyl(s, 0.0, s * 1.5, (x, y, z + s * 0.7), n=5, paint=SLAB)
    def boulders(self, r, n, s=0.8, gap=None, at=(0, 0), sx=1.0, sy=1.0, h=0.9):
        """A footing of great grey boulders round a wall, open between `gap` (degrees from the front, either side)."""
        for i in range(n):
            a = -90 + 360 * (i + 0.5) / n; off = abs((a + 90 + 180) % 360 - 180)
            if gap and off < gap: continue
            self.rock(s * self.r.uniform(0.9, 1.15), (at[0] + math.cos(math.radians(a)) * r * sx, at[1] + math.sin(math.radians(a)) * r * sy, 0), scale=(1.05, 1.05, h), paint=BOULDER, rough=0.16, sink=0.1, sub=2)
    def slabdoor(self, y, w=1.5, h=1.9, x=0.0, deep=0.7):
        """An orcs' doorway: two leaning grey slabs and a third across them, dark within, lit a little."""
        self.prism([(x - w / 2 - 0.1, 0), (x + w / 2 + 0.1, 0), (x + w / 2 - 0.1, h + 0.1), (x - w / 2 + 0.1, h + 0.1)], y - 0.1, y + deep, VOID)
        for s in (-1, 1): self.prism([(x + s * w / 2, -0.05), (x + s * (w / 2 + 0.62), -0.05), (x + s * (w / 2 + 0.42), h + 0.05), (x + s * (w / 2 - 0.12), h + 0.05)], y - 0.42, y + 0.45, SLAB)
        self.prism([(x - w / 2 - 0.72, h), (x + w / 2 + 0.72, h), (x + w / 2 + 0.5, h + 0.5), (x - w / 2 - 0.5, h + 0.55)], y - 0.5, y + 0.45, BOULDER)
    def ribdoor(self, y, w=2.0, h=3.2, z=0.0, lit=True):
        """The great halls' pointed door, ribbed with timbers."""
        o = [(-w / 2, 0), (w / 2, 0), (w / 2, h * 0.55), (w * 0.3, h * 0.84), (0, h), (-w * 0.3, h * 0.84), (-w / 2, h * 0.55)]; self.prism([(a, z + b) for a, b in o], y - 0.05, y + 0.6, VOID)
        for k in (1.0, 1.2): self.tube([(a * k, y - 0.12 - (k - 1), z + b * (1 + (k - 1) * 0.55)) for a, b in [o[0], o[6], o[5], o[4], o[3], o[2], o[1]]], 0.17, BEAM_L if k > 1 else BEAM, n=5)
        if lit: self.prism([(a * 0.42, z + b * 0.55) for a, b in o], y - 0.08, y, EMBER)
    def lamps(self, n, r, z, at=(0, 0), turn=0.0, w=0.75, h=0.42, sides=None, sx=1.0, sy=1.0, paint=LAMP):
        """Lit windows behind slats, one in the middle of each side."""
        for i in range(n):
            if sides and i not in sides: continue
            a = math.radians(-90 + turn + 360 * i / n); d = r * math.cos(math.pi / n); m = self.mark(); self.box((w, 0.16, h), (0, 0, 0), paint=paint); self.box((w + 0.24, 0.2, 0.12), (0, -0.02, -0.1), paint=BEAM); self.box((w + 0.24, 0.2, 0.12), (0, -0.02, h), paint=BEAM)
            for t in (-0.5, -0.17, 0.17, 0.5): self.box((0.09, 0.2, h), (t * w, -0.03, 0), paint=BEAM)
            self.group(m, rot=(0, 0, math.degrees(a) + 90)); self.group(m, loc=(at[0] + math.cos(a) * d * sx, at[1] + math.sin(a) * d * sy, z))
    def storey(self, n, r0, r1, z0, z1, daub=DAUB, at=(0, 0), turn=0.0, brace=True, post=0.24, over=0.5, sx=1.0, sy=1.0):
        """A flaring daub storey between lashed corner timbers, their stone-shod heads standing out past the eaves."""
        self.loft(n, [(r0, z0), (r1, z1)], daub, at, turn, sx, sy); lo, hi = ring(n, r0 * 1.02, turn, sx, sy), ring(n, r1 * 1.02, turn, sx, sy); add = lambda p, z: (p[0] + at[0], p[1] + at[1], z)
        for i in range(n):
            a, b, c, d = lo[i], lo[(i + 1) % n], hi[(i + 1) % n], hi[i]; h = z1 - z0; ov = over / h; tip = tuple(q + (q - p) * ov for p, q in zip(add(a, z0), add(d, z1))); self.tube([add(a, z0), tip], [post, post * 1.05], BEAM, n=6)
            for t in (0.3, 0.72): p = mix(add(a, z0), add(d, z1), t); self.cyl(post * 1.25, post * 1.25, 0.16, (p[0], p[1], p[2]), n=6, paint=LASH)
            for t, w in ((0.03, 0.13), (0.97, 0.13)): self.beam(mix(add(a, z0), add(d, z1), t), mix(add(b, z0), add(c, z1), t), w, BEAM)
            if brace: e, f = mix(add(a, z0), add(d, z1), 0.1), mix(add(b, z0), add(c, z1), 0.9); mid = mix(e, f, 0.5); self.tube([e, (mid[0] * 1.01, mid[1] * 1.01, mid[2] - 0.12 * h), f], 0.09, BEAM_L, n=4)
    def hidesign(self, x, y, c=RED, turn=0, s=1.0):
        """A shop's board: a hide laced in a frame between two pointed posts."""
        m = self.mark()
        for q in (-1, 1): self.cyl(0.13, 0.11, 2.0, (q * 0.75, 0, 0), n=6, paint=BEAM_L); self.cyl(0.14, 0.0, 0.42, (q * 0.75, 0, 2.0), n=6, paint=TUSK)
        self.beam((-0.8, 0, 1.75), (0.8, 0, 1.75), 0.07); self.beam((-0.8, 0, 0.5), (0.8, 0, 0.5), 0.07); self.prism([(-0.6, 0.62), (0, 0.55), (0.6, 0.62), (0.56, 1.1), (0.6, 1.64), (0, 1.58), (-0.6, 1.64), (-0.56, 1.1)], -0.05, 0.03, HIDE_L); self.prism([(-0.36, 0.8), (0.36, 0.8), (0.36, 1.42), (-0.36, 1.42)], -0.09, -0.04, c); self.group(m, rot=(0, 0, turn), scale=s); self.group(m, loc=(x, y, 0))
    def lantern(self, x, y, h=2.2, paint=LAMP):
        """A lantern hung under a tripod of poles."""
        for i in range(3): a = math.radians(-90 + 120 * i); self.tube([(x + math.cos(a) * 0.62, y + math.sin(a) * 0.62, 0), (x - math.cos(a) * 0.08, y - math.sin(a) * 0.08, h)], [0.085, 0.06], BEAM, n=5)
        self.cyl(0.24, 0.3, 0.1, (x, y, h * 0.4), n=6, paint=IRON); self.cyl(0.2, 0.25, 0.42, (x, y, h * 0.4 + 0.1), n=6, paint=paint); self.cyl(0.36, 0.06, 0.3, (x, y, h * 0.4 + 0.5), n=6, paint=IRON)

# ---- the huts, shops and inn ----
def hut(name, seed, r=2.7, two=False, sign=None):
    """An orc hut (the General Store's kind): daub walls leaning out as they rise, a slab door, fur under a lashed log, a lit storey
    leaning out further over it, and a low red roof hardly past the wall. `two` (the Valley of Spirits'): plain walls under a low
    roof, a smaller lit storey above, great capped posts slanting out through both."""
    k = Orc(name, seed)
    if two:
        k.loft(6, [(r * 1.02, 0), (r * 1.0, 0.35)], SLAB); k.storey(6, r * 0.94, r * 1.02, 0.3, 2.6, brace=False, post=0.3, over=0.0); k.fur(6, r * 1.06, 2.75); k.slabdoor(-r * 0.86, 1.3, 1.75); k.tiled(6, r * 1.2, 2.6, r * 0.7, 3.35, 3, size=1.2)
        k.storey(6, r * 0.64, r * 0.78, 3.25, 4.55, DAUB_D, brace=False, post=0.18, over=0.0); k.lamps(6, r * 0.75, 3.7, w=1.05, h=0.5); k.fur(6, r * 0.82, 4.65, h=0.22); k.tiled(6, r * 0.98, 4.5, r * 0.16, 5.25, 3, size=1.2)
        for i, ((x, y), (u, v)) in enumerate(zip(ring(6, r * 0.7), ring(6, r * 1.14))):
            k.tube([(x, y, 3.3), (u, v, 6.0 - 0.35 * (i % 2))], [0.24, 0.26], BEAM_L, n=6); d = Vector((u - x, v - y, 2.6)).normalized(); q = 6.0 - 0.35 * (i % 2); k.tube([(u, v, q), (u + d.x * 0.7, v + d.y * 0.7, q + d.z * 0.7)], [0.33, 0.3], CAPWOOD, n=5)
        for x, y in ring(6, r * 1.18): k.cap(x, y, 2.45, 0.26)
        return k
    k.loft(6, [(r * 0.86, 0), (r * 0.82, 0.3)], SLAB); k.storey(6, r * 0.72, r * 0.96, 0.25, 2.5, brace=False, post=0.26, over=0.0); k.fur(6, r * 1.02, 2.5, h=0.45); k.slabdoor(-r * 0.76, 1.3, 1.7)
    lo = ring(6, r * 1.02); [k.tube([(*a, 2.62), (*b, 2.62)], 0.2, BEAM_L, n=6) for a, b in zip(lo, lo[1:] + lo[:1])]; [k.cyl(0.27, 0.27, 0.42, (x, y, 2.4), n=6, paint=LASH) for x, y in lo]
    k.storey(6, r * 0.98, r * 1.14, 2.7, 4.1, brace=False, post=0.28, over=0.0); k.lamps(6, r * 1.1, 3.1, w=1.2, h=0.55); k.fur(6, r * 1.17, 4.2, h=0.2); k.tiled(6, r * 1.27, 4.1, r * 0.25, 5.1, 4, size=1.15); k.cap(0, 0, 5.05, 0.3)
    for i, (x, y) in enumerate(ring(6, r * 1.2)): k.tube([(x * 0.94, y * 0.94, 3.3), (x * 1.1, y * 1.1, 4.45)], [0.24, 0.32], SLAB, n=5); (k.horn(x * 0.72, y * 0.72, 4.5, 1.6, 0.12, 0.2) if i % 2 == 0 else None)
    if sign: k.hidesign(r * 0.98, -r * 1.35, sign, -14, 0.85)
    return k
def boulderhall(k, r, n, z=2.1, h=2.7, gap=24):
    """The great round halls' lower half: a wall of smooth grey boulders taller than an orc, parted at the front, and a daub storey
    leaning out over them between studded timbers, lit through."""
    k.cyl(r * 0.8, r * 0.8, z + 0.3, (0, 0.25, 0), n=16, paint=VOID); m = max(9, round(r * 2.9))
    for i in range(m):
        a = -90 + 360 * (i + 0.5) / m; off = abs((a + 90 + 180) % 360 - 180); c, q = math.cos(math.radians(a)), math.sin(math.radians(a))
        if off < gap: continue
        k.rock(1.12 * k.r.uniform(0.95, 1.1), (c * r * 0.86, q * r * 0.86, 0), scale=(1.05, 1.05, 1.25), paint=BOULDER, rough=0.1, sink=0.1, sub=2); k.rock(0.95 * k.r.uniform(0.95, 1.1), (c * r * 0.88, q * r * 0.88, 1.15), scale=(1.15, 1.1, 0.95), paint=BOULDER, rough=0.1, sink=0.1, sub=2)
    k.box((r * 0.75, 0.3, 0.75), (0, -r * 0.72, 1.25), paint=LAMP); k.storey(n, r * 0.94, r * 1.12, z, z + h, over=0.15, post=0.27); k.fur(n, r * 1.15, z + h + 0.05)
    for (x, y), (u, v) in zip(ring(n, r * 0.97), ring(n, r * 1.17)): a = math.degrees(math.atan2(y, x)) + 90; [k.stud(x + (u - x) * t, y + (v - y) * t, z + h * t, 0.17, a) for t in (0.2, 0.5, 0.8)]
def inn():
    k = Orc('lm_org_inn', 420); r = 4.0; boulderhall(k, r, 8); k.tiled(8, r * 1.24, 4.7, r * 0.62, 5.5, 3, size=1.15)
    k.storey(8, r * 0.56, r * 0.68, 5.35, 6.7, DAUB_D, brace=False, over=0.0); k.lamps(8, r * 0.63, 5.8, w=0.95, h=0.5); k.tiled(8, r * 0.82, 6.6, r * 0.14, 7.5, 3, size=1.1); k.cap(0, 0, 7.4, 0.42)
    for i, (x, y) in enumerate(ring(8, r * 1.2)): k.box((0.62, 0.62, 0.5), (x, y, 4.5), rot=(0, 0, math.degrees(math.atan2(y, x))), paint=CAPWOOD); (k.horn(x * 0.72, y * 0.72, 5.1, 1.7, 0.15, 0.22) if i % 2 == 0 else None)
    k.hidesign(3.5, -4.9, P('#c88a30', '#dca040'), -12); k.lantern(-3.2, -4.9); [k.cyl(0.36, 0.36, 0.85, (x, y, 0), n=9, paint=BEAM_L) for x, y in ((-2.1, -4.5), (-1.7, -5.1))]; return k
def auction():
    """The auction house: the bank's kind, wider and lower, its front open between the boulders."""
    k = Orc('lm_org_auction', 421); r = 4.1; boulderhall(k, r, 10, 2.0, 2.4, 28); k.tiled(10, r * 1.24, 4.3, r * 0.5, 5.2, 4, size=1.15)
    k.tiled(10, r * 0.6, 5.15, r * 0.1, 5.75, 2); k.cap(0, 0, 5.7, 0.4); r = 3.7
    for i, (x, y) in enumerate(ring(10, 4.95)): k.box((0.6, 0.6, 0.5), (x, y, 4.1), rot=(0, 0, math.degrees(math.atan2(y, x))), paint=CAPWOOD); (k.horn(x * 0.7, y * 0.7, 4.7, 1.5, 0.15, 0.2) if i % 2 == 0 else None)
    k.box((2.6, 0.7, 0.95), (0, -r * 0.92, 0), paint=BEAM_L); k.box((2.8, 0.9, 0.12), (0, -r * 0.92, 0.95), paint=HIDE); [k.box((0.5, 0.5, 0.45), (x, -r * 0.92 - 0.02, 1.07), rot=(0, 0, 14 * x), paint=p) for x, p in ((-0.8, HIDE_D), (0.75, RED))]; k.ball(0.22, (0, -r * 0.95, 1.25), paint=GOLD, sub=2)
    for s, c in ((-1, RED), (1, P('#c88a30', '#dca040'))): k.hidesign(s * 3.0, -5.3, c, s * -14)
    [k.box((0.8, 0.8, 0.7), (x, y, 0), rot=(0, 0, a), paint=BEAM_L) for x, y, a in ((-1.9, -4.9, 10), (1.8, -4.7, -20), (1.7, -5.5, 30))]; return k
def smithy():
    """An open forge under a tiled roof on lashed posts: the fire in its stone hearth, a hood over it, anvil, trough and arms."""
    k = Orc('lm_org_smithy', 422); r = 3.5; k.loft(6, [(r * 0.98, 0), (r * 0.96, 0.14)], SLAB)
    for x, y in ring(6, r * 0.92): k.tube([(x, y, 0), (x * 1.05, y * 1.05, 2.8)], 0.25, BEAM, n=6); k.cyl(0.33, 0.33, 0.2, (x, y, 1.0), n=6, paint=LASH); k.rock(0.42, (x, y, 0), paint=BOULDER)
    k.fur(6, r * 1.06, 2.95); k.tiled(6, r * 1.34, 2.75, r * 0.4, 4.0, 4); k.cyl(1.15, 0.75, 1.9, (0, 1.2, 3.2), n=7, paint=SLAB); k.cyl(0.85, 0.85, 0.25, (0, 1.2, 5.05), n=7, paint=BOULDER); k.cyl(0.5, 0.5, 0.1, (0, 1.2, 5.28), n=7, paint=EMBER)
    k.boulders(1.15, 7, 0.55, at=(0, 1.2), h=0.9); k.cyl(1.0, 0.9, 0.95, (0, 1.2, 0), n=8, paint=BOULDER); k.cyl(0.78, 0.6, 0.18, (0, 1.2, 0.95), n=8, paint=EMBER); k.cyl(0.4, 0.0, 0.8, (0, 1.2, 1.05), n=6, paint=FIRE)
    k.cyl(0.42, 0.36, 0.55, (0.5, -1.6, 0.14), n=8, paint=BEAM); k.box((1.0, 0.42, 0.28), (0.5, -1.6, 0.72), paint=IRON, taper=1.1); k.cyl(0.17, 0.02, 0.5, (1.0, -1.6, 0.86), rot=(0, 90, 0), n=6, paint=IRON)
    k.box((1.5, 0.7, 0.55), (-1.7, -0.9, 0.14), rot=(0, 0, 20), paint=BEAM_L); k.box((1.3, 0.5, 0.05), (-1.7, -0.9, 0.66), rot=(0, 0, 20), paint=WATER)
    for i, x in enumerate((2.0, 2.4, 2.8)): k.beam((x, 0.6, 0.1), (x + 0.1, 1.2, 2.1), 0.05, BEAM_L); k.prism([(x - 0.3, 1.5), (x + 0.4, 1.35), (x + 0.4, 2.15), (x - 0.3, 1.95)], 0.9, 0.98, STEEL)
    for i, (x, y) in enumerate(ring(6, r * 1.36)): k.horn(x, y, 2.75, 1.3, 0.35, 0.18)
    k.hidesign(-2.9, -4.4, STEEL, 12); return k

# ---- the bank under the Sky Tower ----
def skytower():
    k = Orc('lm_org_skytower', 430); r = 4.7; k.cyl(r * 0.84, r * 0.84, 2.6, (0, 0, 0), n=18, paint=VOID); k.boulders(r * 0.9, 15, 1.5, 13, h=1.1)
    k.storey(12, r * 1.0, r * 1.14, 2.4, 4.6); k.fur(12, r * 1.16, 4.65); k.lamps(12, r * 1.07, 3.1, w=1.0, h=0.6, sides=(1, 2, 3, 9, 10, 11)); k.tiled(12, r * 1.4, 4.45, r * 0.6, 6.0, 4)
    for i, (x, y) in enumerate(ring(12, r * 1.42)): k.cap(x, y, 4.4, 0.32) if i % 2 else k.horn(x, y, 4.45, 1.5, 0.35, 0.2)
    def stage(z, r0, r1, h, plat):   # (a drum of daub and timbers, then a decked platform bristling with tusks)
        k.storey(8, r0, r1, z, z + h, DAUB, over=0.0, brace=True, post=0.22); k.lamps(8, (r0 + r1) / 2, z + h * 0.45, w=0.8, h=0.6); k.tiled(8, plat * 1.08, z + h - 0.25, r1 * 0.8, z + h + 0.55, 2, size=0.9)
        k.loft(8, [(plat * 0.92, z + h + 0.35), (plat * 0.96, z + h + 0.62)], BEAM_L)
        for i, (x, y) in enumerate(ring(8, plat * 0.95)): k.horn(x, y, z + h + 0.5, 1.35, 0.3, 0.17)
    stage(5.8, 2.5, 2.7, 3.0, 3.7); stage(9.3, 2.0, 2.15, 2.6, 3.1); stage(12.4, 1.5, 1.65, 2.0, 2.6); k.tiled(8, 1.6, 15.0, 0.25, 16.4, 3); k.cap(0, 0, 16.3, 0.45)
    # (The arms the wyverns come in to, out over the valley.)
    for s in (-1, 1): k.beam((s * 2.2, 0.2, 9.25), (s * 5.0, -0.4, 9.7), 0.2); k.beam((s * 2.2, -0.2, 7.4), (s * 4.0, -0.4, 9.4), 0.14); k.box((2.2, 1.9, 0.16), (s * 4.2, -0.4, 9.62), rot=(0, -s * 7, 0), paint=BEAM_L); k.prism([(s * 4.9, 9.6), (s * 5.05, 9.6), (s * 5.05, 7.6), (s * 4.9, 7.9)], -1.0, 0.3, RED)
    k.slabdoor(-r * 0.92, 2.0, 2.1); k.lantern(-3.6, -5.6); k.hidesign(3.7, -5.5, GOLD, -12); return k

# ---- the Valley of Honor ----
def halls(k, x, z, h, r=0.75):
    k.cyl(r * 1.15, r * 0.95, h, (x, 0, z), n=9, paint=SLAB, rings=4, jitter=0.12)
def brave():
    """The Hall of the Brave: grey pillars, a great studded frame leaning out, the ribbed door up its steps, a roofed storey over all."""
    k = Orc('lm_org_brave', 440); k.st = PALEROCK; k.boulders(5.4, 15, 1.1, 24, sy=0.72, h=0.9); k.loft(8, [(5.4, 0), (5.1, 1.2)], SLAB, sy=0.72); k.steps(-3.4, 6, 3.0, 0.2, 0.36)
    k.prism([(-4.2, 1.1), (4.2, 1.1), (4.8, 5.2), (-4.8, 5.2)], -2.1, 3.2, DAUB_D); k.ribdoor(-2.2, 2.3, 3.4, 1.15)
    for s in (-1, 1):
        k.cyl(0.95, 0.8, 5.9, (s * 2.35, -2.9, 0), n=9, paint=SLAB, rings=4, jitter=0.15); k.cyl(1.0, 1.05, 0.5, (s * 2.35, -2.9, 5.8), n=9, paint=BOULDER)
        m = k.mark(); k.box((1.35, 1.3, 6.4), (0, 0, 0), paint=BEAM, taper=0.9); [k.stud(0, -0.66, 1.6 + 1.3 * i, 0.26) for i in range(4)]; k.group(m, rot=(0, s * 7, 0)); k.group(m, loc=(s * 4.4, -2.3, 0.6)); k.horn(s * 5.2, -2.4, 6.8, 2.4, 0.45, 0.32, a=0 if s > 0 else math.pi)
        k.prism([(s * 3.05, 4.9), (s * 3.75, 4.9), (s * 3.7, 2.3), (s * 3.4, 1.9), (s * 3.1, 2.3)], -2.95, -2.85, RED); k.torch(s * 2.0, -5.7, 1.5)
    k.box((10.4, 1.3, 1.1), (0, -2.3, 5.0), paint=BEAM); [k.stud(x, -2.98, 5.55, 0.26) for x in (-3.6, -1.2, 1.2, 3.6)]; k.fur(8, 4.9, 5.05, sy=0.7, h=0.35)
    k.tiled(8, 5.6, 5.9, 3.0, 7.0, 3, at=(0, 0.6), sy=0.72); k.storey(8, 2.7, 3.1, 6.7, 8.5, DAUB, at=(0, 0.6), sy=0.8, brace=False); k.lamps(8, 2.9, 7.2, at=(0, 0.6), w=1.0, h=0.55, sy=0.8, paint=EMBER); k.tiled(8, 4.1, 8.4, 0.8, 9.9, 3, at=(0, 0.6), sy=0.8)
    for x, y in ring(8, 4.1, sy=0.8): k.horn(x, y + 0.6, 8.4, 1.7, 0.35, 0.2)
    k.skull(0, -3.2, 5.3, 0.62); return k
HUNTRED = P('#64170f', '#7a2217', 0.75, 0.28, var='#52110b'); HIDEBLACK = P('#1e1a1c', '#2a2426')
def hunters():
    """The Hunter's Hall: open all round between fat studded stone pillars, a low roof of dark red hides laced over beams that run out
    into great steel arrowheads, and over it tall steel-tipped posts, black-marked red hides hung between them, chained down."""
    k = Orc('lm_org_hunters', 441); k.loft(8, [(4.7, 0), (4.5, 0.2)], P('#6a4a38', '#7c5844', 0.85, 0.25, var='#5a3e30')); k.loft(8, [(2.6, 0.2), (2.6, 2.9)], VOID); PIL = P('#6a5a54', '#82706a', 0.72, 0.3, var='#5a4c48')
    for x, y in ring(8, 3.9):
        k.cyl(0.85, 0.62, 2.9, (x, y, 0.1), n=8, paint=PIL, rings=3, jitter=0.12); a = math.degrees(math.atan2(y, x)) + 90; q = math.hypot(x, y); [k.stud(x * (q + 0.72 - 0.1 * i) / q, y * (q + 0.72 - 0.1 * i) / q, 0.8 + 0.75 * i, 0.2, a) for i in range(3)]
    R = lambda r: ring(8, r); lo, mid, hi = R(5.3), R(3.6), R(1.7); v = [(x, y, 3.0) for x, y in lo] + [(x, y, 3.75) for x, y in mid] + [(x, y, 4.35) for x, y in hi]; f = [[l * 8 + i, l * 8 + (i + 1) % 8, l * 8 + 8 + (i + 1) % 8, l * 8 + 8 + i] for l in range(2) for i in range(8)] + [list(range(16, 24))]
    k.mesh(v, f, HUNTRED); k.mesh([(x, y, z - 0.08) for x, y, z in v], [q[::-1] for q in f], BEAM)
    for i in range(8):
        a, b = lo[i], lo[(i + 1) % 8]; c, d = mid[i], mid[(i + 1) % 8]; e, g = hi[i], hi[(i + 1) % 8]; pt = lambda p, q, t, z: (*mix(p, q, t), z + 0.04)
        k.beam((*a, 3.0), (*b, 3.0), 0.24, BEAM); [k.stud(*mix(a, b, t), 3.0, 0.15, -90 + 45 * (i + 1) + 90) for t in (0.3, 0.7)]
        k.tube([pt(c, d, 0, 3.75), pt(c, d, 0.3, 3.66), pt(c, d, 0.65, 3.84), pt(c, d, 1, 3.75)], 0.05, HIDEBLACK, n=4); k.tube([pt(a, b, 0.5, 3.05), pt(c, d, 0.42, 3.72)], 0.05, HIDEBLACK, n=4); k.tube([pt(c, d, 0.6, 3.78), pt(e, g, 0.5, 4.35)], 0.05, HIDEBLACK, n=4)
        x, y = a; k.tube([(x * 0.32, y * 0.32, 4.5), (x * 0.68, y * 0.68, 3.95), (x * 1.08, y * 1.08, 3.12)], [0.2, 0.24, 0.26], BEAM, n=6)
        if i % 2 == 0: m = k.mark(); k.cyl(0.48, 0.0, 1.5, (0, 0, 0), n=4, paint=STEEL); k.cyl(0.5, 0.42, 0.3, (0, 0, -0.28), n=6, paint=IRON); k.group(m, rot=(0, 104, math.degrees(math.atan2(y, x)))); k.group(m, loc=(x * 1.1, y * 1.1, 3.1))
    posts = [(-3.3, 0.5, 6.2), (-1.35, -1.6, 7.6), (1.35, -1.6, 7.6), (3.3, 0.5, 6.2)]
    for x, y, h in posts: k.tube([(x, y, 3.4), (x, y, h)], [0.26, 0.2], P('#5c5250', '#756a66', 0.7, 0.3), n=6); k.cyl(0.22, 0.0, 1.0, (x, y, h), n=6, paint=STEEL)
    for (x0, y0, h0), (x1, y1, h1) in zip(posts, posts[1:]):
        n = 6; w = [(*mix((x0, y0), (x1, y1), 0.04 + 0.92 * t / n), (h0 + (h1 - h0) * t / n) * (1 - u) + 4.15 * u - 0.42 * math.sin(t / n * math.pi) * (1 - u) - (0.18 * (t % 2) if u == 1 else 0)) for u in (0, 0.5, 1) for t in range(n + 1)]; g = [[l * 7 + t, l * 7 + 7 + t, l * 7 + 8 + t, l * 7 + 1 + t] for l in range(2) for t in range(n)]
        k.mesh(w, g, HUNTRED); k.mesh([(x, y + 0.05, z) for x, y, z in w], [q[::-1] for q in g], HUNTRED); m = k.mark(); s = 0.85
        [k.tube([(q * 0.12, 0, -0.75), (q * 0.14, 0, -0.1), (q * 0.55, 0, 0.12), (q * 0.6, 0, 0.55), (q * 0.22, 0, 0.8), (0, 0, 0.72)], 0.1, HIDEBLACK, n=4) for q in (-1, 1)]; [k.cyl(0.12, 0.0, 0.4, (q * 0.55, 0, 0.6), rot=(0, q * 40, 0), n=4, paint=HIDEBLACK) for q in (-1, 1)]; k.ball(0.16, (0, 0, 0.35), scale=(1, 0.4, 1), paint=HIDEBLACK, sub=1)
        k.group(m, scale=s, rot=(0, 0, math.degrees(math.atan2(y1 - y0, x1 - x0)))); k.group(m, loc=((x0 + x1) / 2, (y0 + y1) / 2 - 0.12, (h0 + h1) / 2 * 0.52 + 2.0))
    for (x, y, h), e in zip((posts[0], posts[1], posts[2], posts[3]), (R(5.3)[6], R(5.3)[7], R(5.3)[0], R(5.3)[1])): [k.ball(0.11, (x + (e[0] - x) * t / 12, y + (e[1] - y) * t / 12, h - 0.3 + (3.2 - h) * t / 12 - 0.5 * math.sin(t / 12 * math.pi)), scale=(1.2, 0.7, 1), paint=IRON, sub=1) for t in range(13)]
    k.prism([(-1.0, 0.2), (1.0, 0.2), (0.9, 2.6), (-0.9, 2.6)], -2.5, -2.38, VOID)
    for s in (-1, 1): k.cyl(0.62, 0.62, 0.2, (s * 4.0, -4.7, 1.15), rot=(80, 0, 0), n=12, paint=HIDE_L); k.cyl(0.38, 0.38, 0.22, (s * 4.0, -4.72, 1.15), rot=(80, 0, 0), n=12, paint=RED); k.cyl(0.15, 0.15, 0.24, (s * 4.0, -4.74, 1.15), rot=(80, 0, 0), n=8, paint=GOLD); k.beam((s * 4.0 - 0.5, -4.4, 0), (s * 4.0, -4.6, 1.5), 0.06); k.beam((s * 4.0 + 0.5, -4.4, 0), (s * 4.0, -4.6, 1.5), 0.06)
    return k

# ---- the Valley of Wisdom ----
def tower(k, x, y, s=1.0, flag=True):
    """One of Grommash Hold's round towers: pale battered stone, a flaring timber head, tusks."""
    m = k.mark(); k.st = PALEROCK; k.drum(2.3, 1.75, 0, 4.6, 7, 12); k.loft(8, [(1.8, 4.5), (2.75, 6.6)], DAUB_D)
    for a, b in zip(ring(8, 1.85), ring(8, 2.8)): k.tube([(*a, 4.5), (b[0] * 1.06, b[1] * 1.06, 6.9)], 0.18, BEAM, n=5)
    k.fur(8, 2.85, 6.65); k.lamps(8, 2.35, 5.4, w=0.7, h=0.5); k.tiled(8, 3.3, 6.5, 0.6, 7.7, 3); [k.horn(*p, 6.6, 1.5, 0.35, 0.2) for p in ring(8, 3.2)[::2]]; k.cap(0, 0, 7.6, 0.35)
    if flag: k.prism([(-0.45, 4.3), (0.45, 4.3), (0.45, 1.8), (0, 1.4), (-0.45, 1.8)], -2.42, -2.3, RED)
    k.group(m, scale=s); k.group(m, loc=(x, y, 0))
def grommash():
    k = Orc('lm_org_grommash', 450); k.boulders(5.2, 18, 1.5, 20, at=(0, 1.6), sy=0.8, h=1.3); k.loft(12, [(5.2, 0), (4.8, 4.2)], BOULDER, at=(0, 1.6), sy=0.8); k.fur(12, 5.1, 4.4, at=(0, 1.6), sy=0.8, h=0.4); k.tiled(12, 5.9, 4.2, 2.9, 5.9, 4, at=(0, 1.6), sy=0.8)
    k.storey(8, 2.7, 3.2, 5.6, 7.6, DAUB, at=(0, 1.6)); k.lamps(8, 2.95, 6.2, at=(0, 1.6), w=1.0, h=0.6); k.tiled(8, 4.2, 7.5, 0.7, 9.2, 4, at=(0, 1.6)); [k.horn(x, y + 1.6, 7.6, 1.7, 0.4, 0.22) for x, y in ring(8, 4.1)]; k.cap(0, 1.6, 9.1, 0.5)
    # The gatehouse: a square of studded timbers, a hide over the lintel, steps, great banded tusks either side.
    k.steps(-3.7, 5, 3.6, 0.2, 0.36); k.box((4.4, 1.6, 1.0), (0, -2.9, 0), paint=SLAB); k.ribdoor(-3.0, 2.2, 3.0, 1.0)
    for s in (-1, 1):
        m = k.mark(); k.box((1.25, 1.5, 5.6), (0, 0, 0), paint=BEAM_L, taper=0.92); [k.stud(0, -0.75, 1.3 + 1.15 * i, 0.25) for i in range(4)]; k.group(m, rot=(0, s * 3, 0)); k.group(m, loc=(s * 2.2, -3.0, 0))
        k.tube([(s * 3.7, -4.4, 0), (s * 3.9, -4.6, 1.8), (s * 3.5, -4.5, 3.8), (s * 2.5, -4.2, 5.6), (s * 1.4, -3.9, 6.6)], [0.55, 0.52, 0.42, 0.26, 0.03], TUSK, n=8); [k.cyl(0.6 - 0.05 * i, 0.58 - 0.05 * i, 0.24, (s * (3.72 + 0.08 * i), -4.42 - 0.07 * i, 0.3 + 0.75 * i), n=8, paint=BAND) for i in range(2)]; k.lantern(s * 2.6, -6.0)
        tower(k, s * 6.3, -1.0)
    k.box((5.6, 1.5, 1.05), (0, -3.0, 4.9), paint=BEAM_L); [k.stud(x, -3.78, 5.4, 0.25) for x in (-1.9, -0.65, 0.65, 1.9)]; k.mesh([(-1.9, -3.9, 5.7), (1.9, -3.9, 5.7), (1.6, -4.0, 4.4), (0.8, -3.95, 3.9), (0, -4.0, 4.25), (-0.8, -3.95, 3.9), (-1.6, -4.0, 4.4)], [[0, 1, 2, 3, 4, 5, 6]], HIDE_D); k.mesh([(-1.9, -3.86, 5.7), (1.9, -3.86, 5.7), (1.6, -3.96, 4.4), (0.8, -3.91, 3.9), (0, -3.96, 4.25), (-0.8, -3.91, 3.9), (-1.6, -3.96, 4.4)], [[6, 5, 4, 3, 2, 1, 0]], HIDE_D); k.skull(0, -3.9, 5.7, 0.55); return k
def mannoroth():
    """Mannoroth's armour and horned skull hung on a dead tree, for all to see."""
    k = Orc('lm_org_mannoroth', 451); D = P('#3a3438', '#5a5054', 0.7, 0.3, var='#2e2a30'); k.boulders(1.7, 9, 0.7, h=0.8); k.cyl(1.5, 1.2, 0.8, (0, 0, 0), n=9, paint=BOULDER); k.tube([(0, 0.2, 0.5), (0.1, 0.25, 2.6), (-0.1, 0.2, 5.0)], [0.6, 0.45, 0.3], OLDWOOD, n=7)
    for s in (-1, 1): k.tube([(0, 0.2, 2.9), (s * 1.1, 0.2, 3.8), (s * 2.0, 0.1, 4.0), (s * 2.6, 0.0, 4.9)], [0.3, 0.24, 0.17, 0.04], OLDWOOD, n=6)
    k.loft(8, [(0.75, 1.5), (1.25, 2.4), (1.6, 3.4), (1.2, 4.1)], D, sy=0.7); k.prism([(-0.5, 1.7), (0.5, 1.7), (0.85, 3.5), (-0.85, 3.5)], -1.2, -0.9, P('#4c4246', '#6a5e60', 0.72, 0.25)); [k.beam((-1.15, -1.0, 2.2 + 0.55 * i), (1.15, -1.0, 2.2 + 0.55 * i), 0.09, BAND) for i in range(3)]
    for s in (-1, 1):
        k.ball(0.95, (s * 1.75, 0, 3.9), scale=(1, 0.95, 0.7), paint=D, sub=2); [k.horn(s * (1.4 + 0.5 * i), -0.15 + 0.1 * i, 4.35 - 0.15 * i, 1.3, 0.35, 0.2, a=0 if s > 0 else math.pi, band=False) for i in range(3)]
        k.tube([(s * 0.36, -0.35, 5.1), (s * 1.3, -0.4, 5.6), (s * 1.75, -0.5, 6.5), (s * 1.4, -0.6, 7.3)], [0.24, 0.22, 0.15, 0.02], P('#4a4238', '#6a5e4e'), n=6)
    k.skull(0, -0.3, 4.5, 0.62); [k.cap(s * 1.9, -1.7, 0, 0.3) for s in (-1, 1)]; return k
def longtent():
    """The tauren's lodge: a tall painted tent of hides on crossed poles, a carved totem and a drum before it."""
    k = Orc('lm_org_tauren', 452); n = 10; r = 3.6; C = P('#b48c5a', '#c89e6a', 0.85, 0.22, var='#a07a4a'); prof = [(r, 0), (r * 0.82, 1.5), (r * 0.5, 3.3), (r * 0.2, 5.2), (0.35, 5.8)]; k.loft(n, prof, C); k.loft(n, [(r * 0.845, 1.35), (r * 0.76, 2.0)], P('#7e3424', '#94402c', 0.85, 0.2)); k.loft(n, [(r * 0.55, 3.05), (r * 0.485, 3.5)], P('#3c6670', '#4a7c86', 0.85, 0.2))
    for i in range(n): a = math.radians(360 * i / n); c, s = math.cos(a), math.sin(a); k.tube([(c * r * 1.05, s * r * 1.05, 0), (c * r * 0.52, s * r * 0.52, 3.3), (0, 0, 5.8), (-c * 0.9, -s * 0.9, 7.4 + 0.3 * (i % 3))], [0.12, 0.1, 0.09, 0.05], BEAM_L, n=5)
    k.prism([(-0.85, 0), (0.85, 0), (0.3, 2.5), (-0.3, 2.5)], -r * 0.99, -r * 0.6, VOID)
    for s in (-1, 1): k.mesh([(s * 0.85, -r * 1.0, 0), (s * 1.7, -r * 1.12, 0), (s * 0.9, -r * 0.86, 1.9), (s * 0.3, -r * 0.74, 2.6)], [[0, 1, 2, 3]], HIDE_D); k.mesh([(s * 0.85, -r * 0.99, 0), (s * 1.7, -r * 1.11, 0), (s * 0.9, -r * 0.85, 1.9), (s * 0.3, -r * 0.73, 2.6)], [[3, 2, 1, 0]], HIDE_D)
    k.beam((-1.5, -r * 1.02, 2.7), (1.5, -r * 1.02, 2.7), 0.12); [k.tube([(s * 1.5, -r * 1.02, 2.7), (s * 2.0, -r * 1.05, 3.0), (s * 2.0, -r * 1.05, 3.6)], [0.16, 0.12, 0.02], TUSK, n=6) for s in (-1, 1)]
    x, y = 3.3, -3.4; k.cyl(0.55, 0.5, 4.2, (x, y, 0), n=8, paint=BEAM_L)
    for i, c in enumerate(('#8e3a26', '#c08a34', '#3c6670')): z = 0.7 + 1.15 * i; k.box((1.15, 0.95, 0.85), (x, y - 0.12, z), paint=P(c, None, 0.85, 0.2)); [k.ball(0.13, (x + s * 0.26, y - 0.62, z + 0.52), paint=FUR, sub=1) for s in (-1, 1)]; k.box((0.3, 0.3, 0.3), (x, y - 0.68, z + 0.15), paint=TUSK)
    for s in (-1, 1): k.prism([(x + s * 0.4, 3.6), (x + s * 2.0, 4.3), (x + s * 1.8, 3.5), (x + s * 0.4, 3.1)], y - 0.1, y + 0.1, P('#a8482c', '#c05a38')); k.tube([(x + s * 0.3, y, 4.2), (x + s * 0.8, y, 4.5), (x + s * 0.75, y, 5.1)], [0.15, 0.12, 0.02], TUSK, n=6)
    k.cyl(0.62, 0.55, 0.8, (-3.0, -3.6, 0), n=10, paint=BEAM_L); k.cyl(0.64, 0.64, 0.08, (-3.0, -3.6, 0.8), n=10, paint=HIDE_L); return k

# ---- the Valley of Spirits ----
def lodge(name, seed, wide, purple=False):
    """A trolls' lodge: a raised deck on stilts, pale plank walls, a thatch swooping up to crossed, bound poles at either end, a little
    peaked loft on the ridge, tusks and steps before it."""
    k = Orc(name, seed); w, d, z = wide, 3.0, 0.9; k.box((w * 2 + 1.0, d * 2 + 1.2, 0.18), (0, 0, z - 0.18), paint=BEAM_L)
    for x in (-w, 0, w):
        for y in (-d - 0.2, d + 0.2): k.cyl(0.24, 0.2, z, (x, y, 0), n=6, paint=BEAM)
    k.prism([(-w + 0.3, z), (w - 0.3, z), (w - 0.1, z + 2.0), (-w + 0.1, z + 2.0)], -d + 0.7, d - 0.4, WHITEWOOD); [k.box((0.12, 0.1, 2.0), (-w + 0.5 + i * (2 * w - 1) / 9, -d + 0.66, z), paint=OLDWOOD) for i in range(10)]; k.prism([(-0.75, z), (0.75, z), (0.6, z + 1.9), (-0.6, z + 1.9)], -d + 0.55, -d + 0.8, VOID); k.box((0.5, 0.1, 0.8), (0, -d + 0.52, z + 0.3), paint=VIOLET if purple else LAMP)
    # (The thatch: rows from the eaves up to a ridge that sweeps up toward its ends.)
    m = 12; rows = 6; ridge = lambda u: 3.3 + 1.5 * abs(u) ** 2.2; bms = [bmesh.new() for _ in STRAW]
    for s in (-1, 1):
        for i in range(m):
            u0, u1 = -1 + 2 * i / m, -1 + 2 * (i + 1) / m
            for j in range(rows):
                t0, t1 = j / rows, min(1, (j + 1) / rows + 0.06); g = lambda u, t, up=0.0: (u * (w + 0.9) * (1 + 0.06 * t), s * (d + 0.75) * (1 - t) ** 0.85, z + 1.45 + (ridge(u) - 1.45 + 0.0) * t ** 1.25 + 0.35 * abs(u) ** 2 * (1 - t) + up); b = k.r.choice(bms); dd = k.r.uniform(0.0, 0.16)
                A, B, C, D = g(u0, t0, -dd), g(u1, t0, -dd), g(u1, t1), g(u0, t1); th = 0.16; v = [b.verts.new(p) for p in (A, B, C, D)] + [b.verts.new((p[0], p[1], p[2] + th)) for p in (A, B)]
                for f in ((4, 5, 2, 3), (0, 1, 5, 4), (0, 4, 3), (1, 2, 5), (3, 2, 1, 0)): b.faces.new([v[q] for q in (f if s < 0 else f[::-1])])
    for b, p in zip(bms, STRAW): k._add(b, p)
    for s in (-1, 1):
        X = s * (w + 0.85); k.mesh([(X, -d, z + 1.7), (X, d, z + 1.7), (X * 1.05, 0, z + 4.7)], [[0, 1, 2]], WHITEWOOD); k.mesh([(X * 1.002, -d, z + 1.7), (X * 1.002, d, z + 1.7), (X * 1.052, 0, z + 4.7)], [[2, 1, 0]], WHITEWOOD)
        for q in (-1, 1): k.tube([(X, q * (d + 0.9), 0), (X * 1.03, q * d * 0.4, z + 3.4), (X * 1.08, -q * 0.75, z + 6.0)], [0.24, 0.2, 0.13], BEAM, n=6); [k.cyl(0.29 - 0.02 * i, 0.29 - 0.02 * i, 0.22, (X * 1.02, q * (d * 0.75 - 0.75 * i), z + 1.7 + 0.95 * i), n=6, paint=BAND) for i in range(3)]; k.cyl(0.17, 0.0, 0.45, (X * 1.08, -q * 0.75, z + 6.0), n=5, paint=TUSK)
        k.tusk(s * (w * 0.62), -d - 2.0, 2.7, (-s * 0.7, 0), 0.26, 2)
    k.loft(8, [(1.25, z + 3.2), (1.3, z + 4.3)], WHITEWOOD); k.lamps(8, 1.3, z + 3.6, w=0.55, h=0.4, paint=VIOLET if purple else LAMP); k.tiled(8, 1.95, z + 4.1, 0.1, z + 5.7, 4, paints=STRAW, size=0.6, ridge=False); k.cyl(0.14, 0.02, 0.7, (0, 0, z + 5.6), n=6, paint=BAND)
    [k.box((1.7, 0.4, 0.16), (0, -d - 0.75 - 0.4 * i, z - 0.3 - 0.27 * i), paint=BEAM_L) for i in range(3)]
    if purple:
        for s in (-1, 1): k.cyl(0.2, 0.36, 0.9, (s * 1.7, -d - 1.6, 0), n=7, paint=BEAM); k.cyl(0.36, 0.0, 0.8, (s * 1.7, -d - 1.6, 0.9), n=6, paint=VIOLET)
    else:
        k.box((1.0, 0.3, 1.5), (w * 0.6, -d - 0.35, z), paint=BEAM_L); k.ball(0.5, (w * 0.6, -d - 0.6, z + 1.1), scale=(1, 0.5, 1.3), paint=P('#8e3a26', '#a84a30'), sub=1); [k.ball(0.11, (w * 0.6 + s * 0.2, -d - 0.85, z + 1.35), paint=FUR, sub=1) for s in (-1, 1)]
    return k
def pool():
    """The Valley of Spirits' pool, great flat stones across it."""
    k = Orc('lm_org_pool', 460); k.fine = 99; n = 22; r = lambda i: 4.6 * (1 + 0.1 * math.sin(i * 1.7) + 0.06 * math.sin(i * 3.1)); pts = [(math.cos(math.tau * i / n) * r(i) * 1.12, math.sin(math.tau * i / n) * r(i) * 0.85) for i in range(n)]
    k.mesh([(0, 0, 0.12)] + [(x, y, 0.12) for x, y in pts], [[0, i + 1, (i + 1) % n + 1] for i in range(n)], WATER)
    for i, (x, y) in enumerate(pts): k.rock(k.r.uniform(0.35, 0.75), (x * 1.04, y * 1.04, 0), scale=(1, 1, 0.55), paint=BOULDER if i % 3 else P('#8a5a40', '#a46e50', 0.7, 0.3), rough=0.2)
    for x, y, s in ((-2.9, -1.2, 0.95), (-1.1, -0.5, 1.15), (0.9, 0.2, 1.05), (2.7, 0.8, 0.9)): k.cyl(s, s * 0.93, 0.34, (x, y, 0), n=10, paint=P('#6e8478', '#8ca496', 0.8, 0.3))
    return k

# ---- the Cleft of Shadow ----
def den(name, seed, enclave=False):
    """A den's gate in the Cleft of Shadow: a steep tower of dark hide between four leaning pillars, each ending in a tusk, an arch at its
    foot lit violet, and before it a ragged hide slung between two great timbers. `enclave` (the warlocks'): taller, more tusks,
    a beast's skull, crystals and cold fire; the rogues': shorter, a rack of blades."""
    k = Orc(name, seed); PIL = Paint('#8c8494', top='#b0a6b6', dark=0.62, blotch=0.25); CL = P('#4a4258', '#62586e', 0.8, 0.25, var='#3c354a'); DK = P('#2c2440', '#3c3254', 0.8, 0.3, var='#221b34'); TK = Paint('#b0a4b4', top='#d6cad6', dark=0.62, blotch=0.2); WB = P('#54305c', '#6a4074'); H = 6.2 if enclave else 4.9
    k.prism([(-1.95, 0), (1.95, 0), (1.15, H), (-1.15, H)], -0.5, 1.9, DK)
    w, h = 1.3, 2.5; o = [(-w, 0), (w, 0), (w, h * 0.55), (w * 0.72, h * 0.86), (0, h), (-w * 0.72, h * 0.86), (-w, h * 0.55)]; k.prism(o, -0.56, 0.3, VIOLET); k.prism([(a * 0.82, b * 0.84) for a, b in o], -0.62, 0.2, VOID); k.prism([(a * 0.6, b * 0.3) for a, b in o], -0.66, 0.2, VIOLET)
    k.tube([(a * 1.13, -0.62, b * 1.07) for a, b in [o[1], o[2], o[3], o[4], o[5], o[6], o[0]]], 0.2, BEAM, n=6); [k.beam((-1.6 + 0.2 * j, -0.7, z), (1.6 - 0.2 * j, -0.7, z), 0.14, BEAM) for j, z in enumerate((3.1, H - 0.2))]
    for s in (-1, 1):
        for y, q in ((-0.5, 1.0), (1.9, 0.92)):
            top = (s * 1.35, y * 0.8, H + 0.1); k.tube([(s * 2.35, y, 0), (s * 1.9, y * 0.92, H * 0.5), top], [0.72 * q, 0.6 * q, 0.46 * q], PIL, n=8); [k.cyl(0.66 * q - 0.05 * i, 0.64 * q - 0.05 * i, 0.16, (s * (2.02 - 0.12 * i), y * 0.93, H * 0.36 + 0.42 * i), n=8, paint=WB) for i in range(3)]
            k.tube([top, (s * 1.5, y * 0.8, H + 1.1), (s * 1.35, y * 0.7, H + 2.0), (s * 0.95, y * 0.6, H + (3.1 if enclave else 2.9) * q)], [0.42 * q, 0.36 * q, 0.22 * q, 0.02], TK, n=7)
        k.tube([(s * 3.0, -2.7, 0), (s * 2.75, -2.5, 3.9)], [0.25, 0.2], BEAM_L, n=6); k.skull(s * 2.8, -2.8, 2.7, 0.2); [k.cyl(0.16, 0.16, 0.3, (s * 1.7, -2.72, z), n=6, paint=p) for z, p in ((3.0, RED), (2.75, FUR))]
        if enclave or s > 0: k.cyl(0.14, 0.32, 1.1, (s * 2.0, -3.1, 0), n=6, paint=IRON); k.cyl(0.32, 0.0, 0.75, (s * 2.0, -3.1, 1.1), n=6, paint=VIOLET); k.cyl(0.17, 0.0, 0.45, (s * 2.0, -3.2, 1.1), n=5, paint=VIOLET_L)
    n = 10; sag = lambda i: 0.75 * (1 - (2 * i / n - 1) ** 2); v = [(-2.95 + 5.9 * i / n, y, z - sag(i) - (0.35 * (i % 2) if j == 2 else 0)) for j, (y, z) in enumerate(((-0.6, 3.9), (-2.5, 4.05), (-2.72, 3.25))) for i in range(n + 1)]; f = [[j * (n + 1) + i + 1, j * (n + 1) + i, (j + 1) * (n + 1) + i, (j + 1) * (n + 1) + i + 1] for j in range(2) for i in range(n)]; k.mesh(v, f, CL); k.mesh([(a, b + 0.04, c - 0.05) for a, b, c in v], [q[::-1] for q in f], CL)
    if enclave:
        k.tube([(3.4, 0.6, 0), (3.75, 0.5, 2.0), (3.5, 0.5, 3.8), (2.9, 0.4, 5.2)], [0.5, 0.46, 0.3, 0.02], TK, n=8); k.cyl(0.54, 0.52, 0.2, (3.6, 0.55, 1.0), n=8, paint=WB); k.skull(-3.5, -0.9, 0.1, 0.95); [k.cyl(0.24 * q, 0.0, 1.1 * q, (x, -2.6, 0), rot=(0, a, 0), n=5, paint=VIOLET) for x, q, a in ((3.6, 1.0, 14), (4.0, 0.7, -18), (3.4, 0.6, -12))]
    else:
        k.box((1.0, 0.6, 0.7), (3.4, -1.4, 0), rot=(0, 0, 20), paint=BEAM); k.beam((-3.7, -1.5, 0), (-3.7, -1.5, 1.5), 0.07); k.beam((-2.7, -1.5, 0), (-2.7, -1.5, 1.5), 0.07); k.beam((-3.8, -1.5, 1.2), (-2.6, -1.5, 1.2), 0.07); [k.prism([(x, 0.35), (x + 0.1, 0.45), (x + 0.05, 1.4)], -1.66, -1.58, STEEL) for x in (-3.5, -3.25, -3.0)]
    return k
def chasm():
    """Ragefire's way down: a rent in the rock, the fire far below lighting its lips, chained off with tusks."""
    k = Orc('lm_org_chasm', 472); k.fine = 99; n = 16; pts = [(math.cos(math.tau * i / n) * 2.3 * (1 + 0.14 * math.sin(i * 2.3)), math.sin(math.tau * i / n) * 1.6 * (1 + 0.14 * math.sin(i * 2.3))) for i in range(n)]
    k.mesh([(0, 0, 0.05)] + [(x, y, 0.05) for x, y in pts], [[0, i + 1, (i + 1) % n + 1] for i in range(n)], Paint('#c83c0c', dark=1.0, blotch=0.5, freq=0.9, glow=('#a82c04', 0.35))); k.mesh([(0, 0, 0.09)] + [(x * 0.62, y * 0.6, 0.09) for x, y in pts], [[0, i + 1, (i + 1) % n + 1] for i in range(n)], Paint('#ffb040', dark=1.0, blotch=0.4, glow=('#f07810', 0.4)))
    for i, (x, y) in enumerate(pts): k.rock(k.r.uniform(0.4, 0.75), (x * 1.13, y * 1.15, 0), scale=(1, 1, 0.9), paint=P('#4a3236', '#6e4a48', 0.6, 0.3), rough=0.3)
    for i in range(6): a = math.tau * (i + 0.5) / 6; k.tusk(math.cos(a) * 3.3, math.sin(a) * 2.6, 1.9, (-math.cos(a) * 0.6, -math.sin(a) * 0.6), 0.17, 1)
    return k

# ---- the gate and what stands about ----
def gate():
    """The front gate seen from inside: a wall of pale planks between two round towers of bound timbers, a ribbed door, red banners."""
    k = Orc('lm_org_gate', 480); W2 = 6.0; PL = [WHITEWOOD, P('#978a72', '#ab9d84', 0.78, 0.3), P('#b4a68a', '#c6b89c', 0.78, 0.3)]; x = -W2
    while x < W2:
        w = k.r.uniform(0.5, 0.75)
        if abs(x + w / 2) > 1.7: k.box((w * 0.97, 0.5, 4.4 * k.r.uniform(0.95, 1.06)), (x + w / 2, 0, 0), paint=k.r.choice(PL)); k.cyl(0.26, 0.0, 0.7, (x + w / 2, 0, 4.4), n=5, paint=STEEL) if k.r.random() < 0.4 else None
        else: k.box((w * 0.97, 0.5, 1.1), (x + w / 2, 0, 3.4), paint=k.r.choice(PL))
        x += w
    for z in (1.0, 3.3): [k.beam((s * 1.7, y, z), (s * W2, y, z), 0.17) for s in (-1, 1) for y in (-0.35, 0.35)]
    for turn in (0, 180): m = k.mark(); k.ribdoor(-0.32, 2.5, 3.2, lit=False); k.group(m, rot=(0, 0, turn))
    for s in (-1, 1):
        X = s * 6.7; k.cyl(1.3, 1.3, 5.2, (X, 0, 0), n=10, paint=BEAM); [k.cyl(0.3, 0.27, 5.6 * k.r.uniform(0.96, 1.04), (X + math.cos(a) * 1.35, math.sin(a) * 1.35, 0), n=6, paint=BEAM_L if i % 2 else P('#7a5a3a', '#94704a', 0.75, 0.3)) for i, a in enumerate([math.tau * q / 14 for q in range(14)])]
        for z in (0.9, 2.6, 4.3): k.cyl(1.72, 1.72, 0.24, (X, 0, z), n=14, paint=LASH)
        k.loft(8, [(1.6, 5.2), (2.3, 6.5)], DAUB_D, at=(X, 0)); k.lamps(8, 2.0, 5.6, at=(X, 0), w=0.7, h=0.45, paint=EMBER); k.fur(8, 2.35, 6.55, at=(X, 0)); k.tiled(8, 2.9, 6.4, 0.5, 7.5, 3, at=(X, 0)); [k.horn(X + a, b, 6.5, 1.3, 0.3, 0.18, a=math.atan2(b, a)) for a, b in ring(8, 2.8)[::2]]; k.cap(X, 0, 7.4, 0.35)
        for q in (-1, 1): k.prism([(X - 0.7, 4.9), (X + 0.7, 4.9), (X + 0.7, 2.0), (X, 1.5), (X - 0.7, 2.0)], q * 1.78 - 0.05, q * 1.78 + 0.05, RED); k.ball(0.42, (X, q * 1.84, 3.5), scale=(1, 0.12, 1.3), paint=VOID, sub=1)
    return k
def watch():
    """A stone watch-house: a tall square tower of bulging pale blocks on a cobbled foot, a slit in each face, a lit row under the eaves,
    a low red roof and four tusks bound upright on it: OR_Valley_of_Spirits_2."""
    k = Orc('lm_org_watch', 481); WALL = P('#7a7c80', '#94969a', 0.7, 0.3, var='#696b70'); R2 = math.sqrt(2)
    k.loft(4, [(1.75 * R2, 0), (1.55 * R2, 0.45)], BOULDER); k.loft(4, [(1.35 * R2, 0.4), (1.45 * R2, 1.1), (1.34 * R2, 1.8), (1.44 * R2, 2.5), (1.33 * R2, 3.2), (1.42 * R2, 3.9), (1.5 * R2, 4.7)], WALL)
    k.lamps(4, 1.52 * R2, 4.0, w=1.35, h=0.42); [k.group(m, rot=(0, 0, 90 * i)) for i in range(4) for m in [k.mark()] if not (k.box((0.4, 0.12, 0.62), (0.1, -1.46, 2.3), paint=BEAM), k.box((0.26, 0.14, 0.46), (0.1, -1.48, 2.38), paint=LAMP), k.tube([(-1.35, -1.35, 3.4), (-1.7, -1.7, 3.5)], 0.17, BEAM_L, n=6), k.cap(-1.75, -1.75, 3.42, 0.2))[0]]
    k.fur(4, 1.62 * R2, 4.85, h=0.25); k.tiled(4, 2.05 * R2, 4.7, 0.3, 5.6, 4, size=1.1)
    for x, y in ring(4, 1.25 * R2): k.tube([(x, y, 4.9), (x * 1.08, y * 1.08, 5.9), (x * 0.92, y * 0.92, 6.9)], [0.3, 0.23, 0.02], TUSK, n=7); k.cyl(0.33, 0.29, 0.4, (x, y, 5.0), n=7, paint=LASH)
    return k
def lantern():
    k = Orc('lm_org_lantern', 482); k.lantern(0, 0, 2.3); return k
def coldlamp():
    k = Orc('lm_org_coldfire', 483); k.cyl(0.12, 0.3, 1.2, (0, 0, 0), n=6, paint=IRON); k.cyl(0.32, 0.0, 0.8, (0, 0, 1.2), n=6, paint=VIOLET); k.cyl(0.17, 0.0, 0.5, (0.02, -0.12, 1.2), n=5, paint=VIOLET_L); [k.tube([(math.cos(a) * 0.28, math.sin(a) * 0.28, 1.1), (math.cos(a) * 0.5, math.sin(a) * 0.5, 1.5), (math.cos(a) * 0.38, math.sin(a) * 0.38, 2.0)], [0.08, 0.06, 0.01], BONE, n=5) for a in (0.5, 2.6, 4.7)]; return k
def bonfire():
    k = Orc('lm_org_bonfire', 484); k.boulders(1.25, 9, 0.38, h=0.8)
    for i in range(7): a = math.tau * i / 7; k.tube([(math.cos(a) * 1.05, math.sin(a) * 1.05, 0), (-math.cos(a) * 0.12, -math.sin(a) * 0.12, 2.3)], [0.15, 0.1], BEAM, n=5)
    k.cyl(0.8, 0.0, 2.1, (0, 0, 0.2), n=8, paint=FIRE); k.cyl(0.45, 0.0, 1.5, (0.05, -0.35, 0.2), n=7, paint=FIRE_Y); return k
def banner():
    k = Orc('lm_org_banner', 485); k.banner(0, 0, 4.4, RED, 1.15); k.boulders(0.35, 4, 0.28); return k
def tuskgate():
    """Two giant banded tusks over a path, a hide slung between them: the ways between the valleys."""
    k = Orc('lm_org_tusks', 486)
    for s in (-1, 1): k.tube([(s * 3.1, 0, 0), (s * 3.45, 0, 2.0), (s * 3.0, 0, 4.0), (s * 1.7, 0, 5.5), (s * 0.5, 0, 6.0)], [0.5, 0.48, 0.36, 0.2, 0.03], TUSK, n=8); [k.cyl(0.56 - 0.04 * i, 0.55 - 0.04 * i, 0.26, (s * (3.12 + 0.1 * i), 0, 0.4 + 0.8 * i), n=8, paint=BAND) for i in range(3)]; k.boulders(0.55, 5, 0.42, at=(s * 3.1, 0))
    return k
def sign():
    k = Orc('lm_org_sign', 487); k.hidesign(0, 0); return k
def spikes():
    """A length of the orcs' fence: posts and tusks lashed to a rail."""
    k = Orc('lm_org_spikes', 488); k.beam((-1.6, 0, 0.8), (1.6, 0, 0.75), 0.11); [k.cyl(0.13, 0.1, 1.3, (x, 0, 0), rot=(0, k.r.uniform(-5, 5), 0), n=5, paint=BEAM) for x in (-1.5, 0.05, 1.5)]; [k.tusk(x, -0.1, 1.9, (0, -0.5), 0.15, 0) for x in (-0.8, 0.8)]; return k
def ring_():
    """The Valley of Honor's fighting ring: trodden sand in a round of low stones and tusks, open to the front."""
    k = Orc('lm_org_ring', 489); k.fine = 99; k.disc(4.2, (0, 0, 0.05), 24, P('#b08050', None, 0.95, 0.3, var='#9a6c40'))
    for i in range(18):
        a = math.radians(-90 + 20 * (i + 0.5)); 
        if i in (0, 17, 8, 9): continue
        k.rock(0.55, (math.cos(a) * 4.4, math.sin(a) * 4.4, 0), scale=(1.1, 1.1, 0.85), paint=BOULDER, rough=0.15)
        if i % 3 == 1: k.tusk(math.cos(a) * 4.9, math.sin(a) * 4.9, 2.0, (math.cos(a) * 0.5, math.sin(a) * 0.5), 0.18, 1)
    return k

ALL = { 'hut_a': lambda: hut('lm_org_hut_a', 410), 'hut_b': lambda: hut('lm_org_hut_b', 411, 2.8, True), 'hut_c': lambda: hut('lm_org_hut_c', 412, 2.9, False, P('#4a7a3a', '#5c9048')), 'inn': inn, 'auction': auction, 'smithy': smithy, 'skytower': skytower, 'brave': brave, 'hunters': hunters,
    'grommash': grommash, 'mannoroth': mannoroth, 'tauren': longtent, 'lodge_mage': lambda: lodge('lm_org_lodge_mage', 461, 3.6, True), 'lodge_spirit': lambda: lodge('lm_org_lodge_spirit', 462, 3.1), 'pool': pool, 'den': lambda: den('lm_org_den', 470), 'enclave': lambda: den('lm_org_enclave', 471, True), 'chasm': chasm,
    'gate': gate, 'watch': watch, 'lantern': lantern, 'coldfire': coldlamp, 'bonfire': bonfire, 'banner': banner, 'tusks': tuskgate, 'sign': sign, 'spikes': spikes, 'ring': ring_ }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
