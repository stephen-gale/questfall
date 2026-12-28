# The dungeons' kit, on propkit's: what their halls are furnished with (columns, tables, shelves, cages, statues, thorns,
# crystals...), each builder taking the paints it's made in, so every dungeon has its own of each. A model works out for
# itself what of it is solid (circles, from what stands between shin and head height) and keeps the lamps it was given;
# `finish` writes both beside the GLB, and scripts/dungeons.mjs gathers them into src/engine/dungeonModels.ts.
import sys, os, math, json, copy
sys.path.insert(0, os.path.dirname(__file__))
import bpy, bmesh
import numpy as np
from scipy import ndimage as nd
from mathutils import Vector
from propkit import Kit, Paint

MODELS = {}
def model(f):
    """Register a builder: `dg_<its name>`, called with its kit. A room's furniture already of that name (`reg`'s) isn't lost
    to it: it's kept as `<name>_bit`, which the rooms use (`madeOf` in dungeons.ts)."""
    if f.__name__ in MODELS: MODELS[f.__name__ + '_bit'] = MODELS.pop(f.__name__)
    MODELS[f.__name__] = f
    return f

def P(base, top=None, soft=False, **k):
    k.setdefault('dark', 0.55); k.setdefault('blotch', 0.28)
    p = Paint(base, top=top, **k); p.soft = soft; p.hex = base
    return p
def G(c, k=0.6, base=None):
    """A light of its own: fire, lava, runes. (Past about 1 it burns out to white in the game.)"""
    p = Paint(base or c, dark=1.0, blotch=0.0, glow=(c, k), refine=False); p.soft = True
    return p

def flat(p):
    """The same paint left uncut: for bars and boards by the dozen, too thin to show a gradient."""
    p = copy.copy(p); p.refine = False; return p

def shade(p, s, warm=0.0):
    """The same paint a touch darker or lighter."""
    c = [int(p.hex[i:i + 2], 16) for i in (1, 3, 5)]; return P('#%02x%02x%02x' % tuple(max(0, min(255, int(v * s + w))) for v, w in zip(c, (warm, 0, -warm))), dark=1, blotch=0.1, refine=False)

def tone(p, s, warm=0.0):
    """A moulding or a joint in the piece's own paint, darker or lighter; a light's or a shiny paint's stays as it is."""
    if getattr(p, 'glow', None) or not getattr(p, 'hex', None): return p
    q = shade(p, s, warm); q.soft = getattr(p, 'soft', False); return q

BLACK = P('#0c0a0a', dark=1.0, blotch=0)
IRON = P('#33302e', top='#5a5650', up=0.3, var='#4a3426'); STEEL = P('#626a72', top='#98a2ac', up=0.35); GOLD = P('#8a6420', top='#d8a83c', up=0.4); BRASS = P('#7a5a28', top='#b88c48', up=0.35, var='#58604a')
WOOD = P('#5a3e26', top='#7c5a38', blotch=0.35, var='#46301e'); WOOD_D = P('#36261c', top='#54402e', blotch=0.35, var='#2a1e18'); WOOD_L = P('#7e6040', top='#a28258', blotch=0.35)
BONE = P('#b8aa88', top='#e2d8ba', smooth=True, dark=0.6); STRAW = P('#7a5a1e', top='#a88030', blotch=0.5, freq=3, soft=True); ROPE = P('#8a7450', dark=0.7, soft=True); MEAT = P('#7a2a22', top='#a84a38', soft=True)
PAPER = P('#c8b890', top='#e4d8b4', dark=0.8, soft=True); WAX = P('#d8ccaa', dark=0.8); FIRE = G('#ff8a20', 0.9); FIRE2 = G('#ffc850', 0.9); LAVA = G('#ff4a08', 0.8); LAVA2 = G('#ff9a20', 0.8)
FEL = G('#58e020', 0.6); VIOLET = G('#9a48f0', 0.65); ARCANE = G('#4a90ff', 0.65); GHOST = G('#50e0a0', 0.6); FROST = G('#80d0ff', 0.55); MOON = G('#a0c8ff', 0.5)
RED = P('#7a1c1a', top='#a82c26', dark=0.6, blotch=0.15); WEB = P('#c4c4c0', dark=0.85, blotch=0.1, soft=True); BOOKS = ['#6a2420', '#24405a', '#3a5a2e', '#7a5a24', '#4a2a52', '#5a3a24']

class DKit(Kit):
    def __init__(self, name, seed=1):
        super().__init__('dg_' + name, seed); self.lights = []
    def u(self, a, b): return self.r.uniform(a, b)
    def lamp(self, x, y, reach=6, colour='#ffa04c'): self.lights.append([round(x, 1), round(-y, 1), reach, int(colour[1:], 16)])

    # ---- stone ----
    def col(self, x, y, h, r, p, d=None, n=8, cap=True, base=True, z=0, broken=False, band=None):
        """A column: a stepped foot, a fluted shaft that narrows as it climbs, and a capital that spreads to a square slab."""
        d = d or p; lt, dk = tone(d, 1.18), tone(p, 0.72)
        if base:
            self.box((r * 2.9, r * 2.9, r * 0.5), (x, y, z), paint=d); self.box((r * 2.55, r * 2.55, r * 0.3), (x, y, z + r * 0.5), paint=lt); self.cyl(r * 1.28, r * 1.12, r * 0.3, (x, y, z + r * 0.8), n=max(n, 10), paint=d)
        self.cyl(r, r * 0.86, h, (x, y, z), n=max(n, 8), paint=p, jitter=0.12 if broken else 0, rings=3)
        if not broken and h > 1.6 and r > 0.2:  # (flutes: dark grooves down it, drawn as strips on its face)
            for i in range(8):
                a = (i + 0.5) / 8 * math.tau; q = r * 0.955
                self.tube([(x + math.cos(a) * q, y + math.sin(a) * q, z + r * 1.4), (x + math.cos(a) * q * 0.88, y + math.sin(a) * q * 0.88, z + h - r * 0.75)], r * 0.1, dk, n=3, cap=False)
        if band:
            for t in (0.25, 0.7): self.cyl(r * 1.08, r * 1.08, r * 0.35, (x, y, z + h * t), n=max(n, 10), paint=band)
        if broken: self.rock(r * 1.0, (x, y, z + h - r * 0.4), paint=p, scale=(1, 1, 0.6)); self.rock(r * 0.9, (x + r * 2.2, y - r * 1.2, 0), paint=p)
        elif cap:
            self.cyl(r * 1.02, r * 1.02, r * 0.16, (x, y, z + h - r * 0.75), n=max(n, 10), paint=lt); self.cyl(r * 0.9, r * 1.38, r * 0.6, (x, y, z + h - r * 0.55), n=max(n, 10), paint=d)
            self.box((r * 2.8, r * 2.8, r * 0.42), (x, y, z + h), paint=d); self.box((r * 3.0, r * 3.0, r * 0.28), (x, y, z + h + r * 0.42), paint=lt)
    def fallen(self, x, y, L, r, p, rot=20, n=8):
        self.cyl(r, r * 0.9, L, (x, y, r * 0.8), rot=(0, 90, rot), n=n, paint=p, rings=3, jitter=0.05)
    def dais(self, w, d, h, x=0, y=0, p=None, n=1, round_=0, step=0.45, z=0):
        """A platform of `n` tiers (round with `round_` sides), each tread nosed with a paler lip, a dark line let into the top one."""
        lt, dk = tone(p, 1.16), tone(p, 0.66)
        for i in range(n):
            g = (n - 1 - i) * step * 2; q = h / n; lip = min(0.09, q * 0.35)
            if round_:
                R = (w + g) / 2; self.cyl(R, R, q, (x, y, z + i * q), n=round_, paint=p)
                self.cyl(R + 0.06, R + 0.06, lip, (x, y, z + (i + 1) * q - lip - 0.004), n=round_, paint=lt)
            else:
                self.box((w + g, d + g, q), (x, y, z + i * q), paint=p, bevel=0.04)
                for a in (-1, 1): self.box((w + g + 0.12, 0.1, lip), (x, y + a * ((d + g) / 2 + 0.01), z + (i + 1) * q - lip - 0.004), paint=lt); self.box((0.1, d + g - 0.08, lip), (x + a * ((w + g) / 2 + 0.01), y, z + (i + 1) * q - lip - 0.004), paint=lt)
        T = z + h + 0.006
        if round_ and w > 2.4: self.hoop((w / 2) * 0.88, 0.05, dk, x, y, T, n=max(16, round_))
        elif not round_ and w > 2.4 and d > 1.8:
            for a in (-1, 1): self.plane((w - 0.5, 0.09), (x, y + a * (d / 2 - 0.25), T), paint=dk); self.plane((0.09, d - 0.5), (x + a * (w / 2 - 0.25), y, T), paint=dk)
    def hoop(self, r, t, p, x=0, y=0, z=0, n=20):
        """A flat ring lying on the floor, `t` across to either side."""
        L = [(math.cos(i / n * math.tau), math.sin(i / n * math.tau)) for i in range(n)]
        self.sheet([(x + c * q, y + s * q, z) for c, s in L for q in (r - t, r + t)], [(i * 2, i * 2 + 1, (i + 1) % n * 2 + 1, (i + 1) % n * 2) for i in range(n)], p)
    def sheet(self, V, F, p):
        """A mesh of its own, from its corners and faces. (Faces given again the other way round, to be seen from behind, are a second sheet.)"""
        seen = set(); back = [f for f in F if frozenset(f) in seen or seen.add(frozenset(f))]
        if back: self.sheet(V, back, p); F = [f for f in F if f not in back]
        bm = bmesh.new(); vs = [bm.verts.new(v) for v in V]
        for f in F: bm.faces.new([vs[i] for i in f])
        return self._add(bm, p)
    def stairs(self, w, n, x, y, p, rise=0.25, run=0.45, rot=0):
        m = self.mark(); lt = tone(p, 1.16)
        for i in range(n): self.box((w, run, rise * (i + 1)), (0, i * run, 0), paint=p); self.box((w + 0.02, 0.08, 0.07), (0, i * run - run / 2, rise * (i + 1) - 0.072), paint=lt)
        self.group(m, (x, y, 0), (0, 0, rot))
    def arch(self, x, y, w, h, p, d=None, t=0.6, rot=0, n=7, pointed=False, z=0):
        """An arch of cut stones on two piers, every other stone standing proud, with a keystone."""
        m = self.mark(); d = d or p; s = h - w / 2 * (1.25 if pointed else 1); lt = tone(d, 1.14)
        for q in (-1, 1):
            self.box((t, t, s), (q * w / 2, 0, 0), paint=p); self.box((t * 1.45, t * 1.45, t * 0.4), (q * w / 2, 0, 0), paint=d); self.box((t * 1.25, t * 1.25, t * 0.25), (q * w / 2, 0, t * 0.4), paint=lt)
            self.box((t * 1.2, t * 1.2, t * 0.2), (q * w / 2, 0, s - t * 0.45), paint=lt); self.box((t * 1.4, t * 1.4, t * 0.32), (q * w / 2, 0, s - t * 0.25), paint=d)
        P_ = lambda a: (-math.cos(a) * w / 2, 0, s + math.sin(a) ** (0.8 if pointed else 1) * w / 2 * (1.25 if pointed else 1))
        self.tube([P_(i / n * math.pi) for i in range(n + 1)], t * 0.62, p, n=4, spin=math.pi / 4)
        k = max(5, int(w * 1.6)) | 1
        for i in range(k):
            if i % 2 or w < 1.2: continue
            a = (i + 0.5) / k * math.pi; X, _, Z = P_(a); A, B = P_(a - 0.02), P_(a + 0.02); g = math.degrees(math.atan2(B[2] - A[2], B[0] - A[0])); L = math.pi * w / 2 / k * 0.8; mid = i == k // 2
            j = self.mark(); self.box((L * (1.25 if mid else 1), t * (1.3 if mid else 1.1), t * (1.35 if mid else 1.08)), (0, 0, -t * (0.6 if mid else 0.54)), paint=lt if mid else d, taper=1.25 if mid else 1.08); self.group(j, (X, 0, Z), (0, -g, 0))
        self.group(m, (x, y, z), (0, 0, rot))
    def rubble(self, n, r0, r1, p, s=(0.2, 0.5), x=0, y=0):
        for _ in range(n):
            a = self.u(0, 6.28); d = self.u(r0, r1); self.rock(self.u(*s), (x + math.cos(a) * d, y + math.sin(a) * d, 0), paint=p)
    def urn(self, x, y, s, p, z=0):
        self.cyl(0.18 * s, 0.4 * s, 0.45 * s, (x, y, z), n=8, paint=p); self.cyl(0.4 * s, 0.17 * s, 0.4 * s, (x, y, z + 0.45 * s), n=8, paint=p); self.cyl(0.17 * s, 0.25 * s, 0.15 * s, (x, y, z + 0.85 * s), n=8, paint=p)
    def tomb(self, x, y, p, d, rot=0, open_=False, s=1.0, z=0, gem=None):
        m = self.mark(); self.box((1.5, 2.9, 0.18), (0, 0, 0), paint=d); self.box((1.34, 2.72, 0.12), (0, 0, 0.16), paint=tone(d, 1.15)); self.box((1.15, 2.5, 0.75), (0, 0, 0.25), paint=p, taper=1.05)
        for a in (-1, 1):  # (its corner posts, and panels let into its sides)
            for b in (-1, 1): self.box((0.2, 0.2, 0.75), (a * 0.56, b * 1.22, 0.25), paint=d)
            for b in (-0.55, 0.55): self.box((0.04, 0.8, 0.4), (a * 0.595, b, 0.42), paint=tone(p, 0.7))
            self.box((0.6, 0.04, 0.4), (0, a * 1.27, 0.42), paint=tone(p, 0.7))
        if open_: self.box((0.85, 2.1, 0.05), (0, 0, 0.99), paint=BLACK); self.box((1.3, 2.6, 0.22), (0.75, 0.1, 0.2), rot=(0, 55, 8), paint=d)
        else: self.box((1.35, 2.7, 0.22), (0, 0, 1.0), paint=d); self.box((0.75, 2.1, 0.2), (0, 0, 1.2), paint=p, taper=0.7)
        if gem: self.ball(0.14, (0, -0.6, 1.45), paint=gem)
        self.group(m, (x, y, z), (0, 0, rot), s)
    def grave(self, x, y, p, kind=0, rot=0, s=1.0):
        m = self.mark(); self.box((0.9, 0.35, 0.2), paint=p)
        if kind == 0: self.box((0.7, 0.18, 0.8), (0, 0, 0.2), paint=p); self.cyl(0.35, 0.35, 0.18, (0, 0.09, 1.0), rot=(90, 0, 0), n=10, paint=p)
        elif kind == 1: self.box((0.2, 0.18, 1.5), (0, 0, 0.2), paint=p); self.box((0.8, 0.18, 0.2), (0, 0, 1.15), paint=p)
        else: self.box((0.6, 0.4, 1.4), (0, 0, 0.2), paint=p, taper=0.65); self.cyl(0.28, 0, 0.35, (0, 0, 1.6), rot=(0, 0, 45), n=4, paint=p)
        self.group(m, (x, y, 0), (self.u(-5, 5), self.u(-5, 5), rot), s)
    def fountain(self, r, p, d, water, tiers=1, x=0, y=0):
        n = 16
        self.cyl(r * 1.12, r * 1.12, 0.16, (x, y, 0), n=n, paint=d); self.cyl(r * 1.09, r * 1.09, 0.13, (x, y, 0.575), n=n, paint=tone(p, 1.16))
        for i in range(8): a = (i + 0.5) / 8 * math.tau; self.box((0.22, 0.22, 0.72), (x + math.cos(a) * r * 1.03, y + math.sin(a) * r * 1.03, 0), rot=(0, 0, math.degrees(a)), paint=d)
        self.cyl(r, r * 1.04, 0.7, (x, y, 0), n=n, paint=p); self.disc(r * 0.88, (x, y, 0.72), n=n, paint=water); self.disc(r * 0.95, (x, y, 0.705), n=n, paint=d)
        z, q = 0.6, r * 0.5
        for t in range(tiers):
            self.cyl(q * 0.3, q * 0.24, 1.1, (x, y, z), n=8, paint=p); z += 1.1; self.cyl(q * 0.35, q, 0.35, (x, y, z), n=n, paint=p); self.disc(q * 0.86, (x, y, z + 0.37), n=n, paint=water)
            for i in range(5): a = i / 5 * 6.28; self.tube([(x + math.cos(a) * q * 0.9, y + math.sin(a) * q * 0.9, z + 0.36), (x + math.cos(a) * q * 1.12, y + math.sin(a) * q * 1.12, z), (x + math.cos(a) * q * 1.18, y + math.sin(a) * q * 1.18, 0.75 if t == 0 else z - 1)], 0.05, water, n=3)
            z += 0.3; q *= 0.6
        return z
    def statue(self, x, y, h, p, d=None, rot=0, robe=False, weapon='sword', plinth=0.8, hood=False, wide=1.0, beard=False, z=0, ears=False):
        """A standing figure, `h` tall, on a plinth."""
        m = self.mark(); d = d or p; s = h / 4.0; g = self.mark()
        if robe: self.cyl(0.75 * wide, 0.42 * wide, 2.2, (0, 0, 0), n=8, paint=p, rings=2)
        else:
            for q in (-1, 1): self.box((0.46 * wide, 0.5, 1.6), (q * 0.3 * wide, 0, 0), paint=p, taper=0.85); self.box((0.5 * wide, 0.75, 0.3), (q * 0.3 * wide, -0.1, 0), paint=p)
        self.box((1.0 * wide, 0.62, 1.3), (0, 0, 1.6), paint=p, taper=1.25); self.box((1.1 * wide, 0.7, 0.25), (0, 0, 1.6), paint=d); self.box((0.3, 0.1, 0.3), (0, -0.36, 1.58), paint=tone(d, 1.2))
        self.box((0.9 * wide, 0.12, 0.7), (0, -0.33, 2.05), paint=tone(p, 1.12), taper=1.2); self.box((1.25 * wide, 0.14, 2.6), (0, 0.42, 0.25), paint=tone(d, 0.85), taper=0.8); self.cyl(0.3, 0.24, 0.35, (0, 0, 2.85), n=8, paint=p)
        for q in (-1, 1): self.cyl(0.42 * wide, 0.34 * wide, 0.12, (q * 0.76 * wide, 0, 2.62), n=8, paint=tone(d, 1.2))
        if not robe:
            for q in (-1, 1): self.box((0.56 * wide, 0.6, 0.16), (q * 0.3 * wide, 0, 0.72), paint=d); self.box((0.5 * wide, 0.12, 0.6), (q * 0.27 * wide, -0.32, 1.05), paint=d, taper=1.1)
        for q in (-1, 1):
            self.ball(0.38 * wide, (q * 0.75 * wide, 0, 2.75), paint=d)
            self.tube([(q * 0.8 * wide, 0, 2.7), (q * 0.95 * wide, -0.15, 2.1), (q * 0.45 * wide, -0.55, 1.75)], [0.22 * wide, 0.19 * wide, 0.16 * wide], p, n=6)
        self.ball(0.38, (0, -0.05, 3.3), scale=(0.9, 0.95, 1.15), paint=p, sub=2)
        if hood: self.cyl(0.55, 0.1, 0.95, (0, 0.05, 2.95), n=8, paint=d)
        if beard: self.box((0.55, 0.3, 0.9), (0, -0.35, 2.3), paint=d, taper=1.2)
        if ears:
            for q in (-1, 1): self.tube([(q * 0.3, 0, 3.35), (q * 0.95, 0.15, 3.65)], [0.12, 0.01], p, n=4)
        if weapon == 'sword': self.box((0.24, 0.1, 1.9), (0, -0.62, 0.05), paint=d); self.box((0.8, 0.14, 0.14), (0, -0.62, 1.85), paint=d)
        elif weapon == 'hammer': self.cyl(0.08, 0.08, 1.8, (0, -0.65, 0.4), n=6, paint=d); self.box((1.0, 0.5, 0.5), (0, -0.65, 0), paint=d)
        elif weapon == 'staff': self.cyl(0.07, 0.07, 3.6, (0.75 * wide, -0.5, 0), n=6, paint=d); self.ball(0.25, (0.75 * wide, -0.5, 3.7), paint=d)
        self.group(g, (0, 0, plinth), (0, 0, 0), 1)
        if plinth:
            self.box((2.1, 1.9, plinth * 0.3), (0, 0, 0), paint=d); self.box((1.92, 1.72, plinth * 0.16), (0, 0, plinth * 0.3), paint=tone(d, 1.15)); self.box((1.6, 1.4, plinth), (0, 0, 0), paint=p); self.box((1.86, 1.66, plinth * 0.18), (0, 0, plinth * 0.82), paint=d); self.box((1.1, 0.05, plinth * 0.26), (0, -0.71, plinth * 0.5), paint=tone(p, 0.68))
        self.group(m, (x, y, z), (0, 0, rot), s)
    def throne(self, x, y, p, d, cush=RED, s=1.0, h=3.0, z=0, rot=0):
        """A great seat: panelled sides, scrolled arms on posts, a tall back that narrows to a crest between two finials."""
        m = self.mark(); lt = tone(d, 1.15); dk = tone(p, 0.7)
        self.box((1.75, 1.5, 0.16), (0, 0, 0), paint=d); self.box((1.5, 1.3, 0.62), (0, 0, 0.13), paint=p); self.box((1.0, 0.04, 0.36), (0, -0.66, 0.26), paint=dk); self.box((1.24, 1.04, 0.1), (0, -0.05, 0.72), paint=lt); self.box((1.1, 0.95, 0.14), (0, -0.05, 0.77), paint=cush)
        self.box((1.6, 0.35, h), (0, 0.6, 0), paint=p, taper=0.75); self.box((1.12, 0.08, h * 0.62), (0, 0.42, 0.86), paint=lt, taper=0.86); self.box((0.92, 0.1, h * 0.55), (0, 0.39, 0.92), paint=cush, taper=0.86)
        for a in (0.3, 0.62): self.ball(0.05, (0, 0.33, 0.92 + h * 0.55 * a), paint=lt)
        self.box((1.0, 0.42, 0.22), (0, 0.6, h * 0.98), paint=d); self.dia(0.42, 0, 0.36, h * 1.02 + 0.22, lt, 0.12); self.cyl(0.2, 0, 0.5, (0, 0.6, h + 0.3), n=4, paint=d)
        for q in (-1, 1):
            self.box((0.3, 1.2, 1.1), (q * 0.75, 0, 0), paint=d); self.box((0.05, 0.8, 0.6), (q * 0.91, 0, 0.3), paint=dk); self.box((0.36, 1.25, 0.14), (q * 0.75, -0.03, 1.1), paint=lt); self.cyl(0.17, 0.17, 0.38, (q * 0.94, -0.6, 1.17), rot=(0, -90 * q, 0), n=8, paint=d)
            self.box((0.2, 0.3, h * 0.92), (q * 0.7, 0.58, 0), paint=d); self.cyl(0.16, 0, 0.7, (q * 0.62, 0.6, h * 0.94), n=4, paint=d); self.ball(0.12, (q * 0.62, 0.6, h * 0.94), paint=lt)
        self.group(m, (x, y, z), (0, 0, rot), s)

    # ---- furniture ----
    def table(self, x, y, w, d, p=WOOD, rot=0, h=0.85, z=0):
        """A board of planks bound at its ends, on trestles with feet, pegged through a stretcher."""
        m = self.mark(); lt, dk = tone(p, 1.14), tone(p, 0.74); n = max(2, min(5, int(d / 0.32)))
        self.box((w - 0.1, d - 0.06, 0.08), (0, 0, h - 0.15), paint=dk)
        for i in range(n): self.box((w - 0.24, d / n - 0.025, 0.09), (0, -d / 2 + d * (i + 0.5) / n, h - 0.09), paint=p if i % 2 else lt)
        for a in (-1, 1):
            self.box((0.16, d + 0.04, 0.12), (a * (w / 2 - 0.08), 0, h - 0.115), paint=dk)
            X = a * (w / 2 - 0.3); self.box((0.2, d * 0.86, 0.1), (X, 0, 0), paint=dk); self.box((0.13, d * 0.34, h - 0.15), (X, 0, 0.05), paint=p); self.box((0.18, d * 0.7, 0.1), (X, 0, h - 0.25), paint=dk)
        if w > 1.6: self.box((w - 0.5, 0.1, 0.13), (0, 0, 0.3), paint=p); [self.box((0.07, 0.2, 0.1), (a * (w / 2 - 0.2), 0, 0.315), paint=lt) for a in (-1, 1)]
        self.group(m, (x, y, z), (0, 0, rot))
    def bench(self, x, y, w, p=WOOD, rot=0):
        m = self.mark(); self.box((w, 0.4, 0.09), (0, 0, 0.41), paint=p); self.box((w - 0.3, 0.07, 0.12), (0, 0, 0.26), paint=tone(p, 0.74))
        for a in (-1, 1): self.box((0.12, 0.36, 0.41), (a * (w / 2 - 0.2), 0, 0), paint=tone(p, 0.85), taper=0.8)
        self.group(m, (x, y, 0), (0, 0, rot))
    def chair(self, x, y, p=WOOD, rot=0, s=1.0):
        m = self.mark(); dk = tone(p, 0.76); self.box((0.58, 0.56, 0.09), (0, 0, 0.45), paint=p)
        for a in (-1, 1): self.box((0.08, 0.08, 0.45), (a * 0.23, -0.22, 0), paint=dk); self.box((0.09, 0.09, 1.25), (a * 0.23, 0.25, 0), paint=dk); self.box((0.05, 0.05, 0.75), (a * 0.08, 0.25, 0.45), paint=p)
        self.box((0.56, 0.08, 0.2), (0, 0.25, 1.05), paint=p); self.box((0.4, 0.05, 0.05), (0, -0.22, 0.18), paint=dk)
        self.group(m, (x, y, 0), (0, 0, rot), s)
    def bed(self, x, y, p=WOOD, cloth=RED, rot=0, two=False):
        m = self.mark()
        for z in ((0.35, 1.45) if two else (0.35,)):
            self.box((1.1, 2.2, 0.14), (0, 0, z), paint=p); self.box((0.98, 1.5, 0.2), (0, -0.28, z + 0.14), paint=cloth); self.box((0.8, 0.45, 0.2), (0, 0.8, z + 0.14), paint=PAPER)
        for a in (-1, 1):
            for b in (-1, 1): self.box((0.13, 0.13, 2.1 if two else 0.9), (a * 0.5, b * 1.05, 0), paint=p)
        self.group(m, (x, y, 0), (0, 0, rot))
    def shelf(self, x, y, w, h, p=WOOD_D, rot=0, rows=4, books=True, fill=0.85, z=0):
        m = self.mark(); p = flat(p); self.box((w, 0.12, h), (0, 0.28, 0), paint=p)
        for a in (-1, 1): self.box((0.14, 0.65, h), (a * w / 2, 0, 0), paint=p)
        self.box((w + 0.2, 0.7, 0.12), (0, 0, h), paint=p); self.box((w + 0.36, 0.82, 0.1), (0, 0, h + 0.12), paint=tone(p, 1.3)); self.box((w + 0.2, 0.72, 0.14), (0, 0, 0), paint=tone(p, 1.15))
        for i in range(rows):
            zz = 0.1 + i * (h - 0.1) / rows; self.box((w, 0.6, 0.08), (0, 0, zz), paint=p)
            if not books: continue
            q = -w / 2 + 0.12; hh = (h - 0.1) / rows
            while q < w / 2 - 0.3:
                b = self.u(0.25, 0.6)
                if q + b > w / 2 - 0.08: break
                if self.r.random() < fill: self.box((b * 0.94, 0.42, hh * self.u(0.55, 0.78)), (q + b / 2, -0.02, zz + 0.08), paint=P(self.r.choice(BOOKS), dark=0.75, blotch=0.4, freq=6, refine=False))
                q += b
        self.group(m, (x, y, z), (0, 0, rot))
    def barrel(self, x, y, p=WOOD, s=1.0, side=False, rot=0, z=0, band=IRON):
        m = self.mark(); self.cyl(0.36, 0.46, 0.5, (0, 0, 0), n=9, paint=p); self.cyl(0.46, 0.36, 0.5, (0, 0, 0.5), n=9, paint=p)
        for q in (0.2, 0.72): self.cyl(0.455, 0.455, 0.09, (0, 0, q), n=9, paint=band)
        if side: self.group(m, (0, 0.5, 0.45), (90, 0, 0))
        self.group(m, (x, y, z), (0, 0, rot), s)
    def crate(self, x, y, s=0.9, p=WOOD_L, rot=0, z=0, d=WOOD):
        m = self.mark(); self.box((s * 0.94,) * 3, (0, 0, s * 0.03), paint=p)
        for a in (-1, 1):
            for b in (-1, 1): self.box((s * 0.14, s * 0.14, s), (a * s * 0.45, b * s * 0.45, 0), paint=d)
            self.box((s, s * 0.12, s * 0.12), (0, a * s * 0.45, s * 0.9), paint=d); self.box((s * 0.12, s, s * 0.12), (a * s * 0.45, 0, s * 0.9), paint=d)
        self.group(m, (x, y, z), (0, 0, rot))
    def stack(self, x, y, p=WOOD_L):
        self.crate(x, y, 1.0, p, 8); self.crate(x + 1.05, y + 0.1, 0.9, p, -6); self.crate(x + 0.4, y, 0.8, p, 20, z=1.0)
    def chest(self, x, y, p=WOOD, m_=GOLD, rot=0, open_=False, s=1.0):
        m = self.mark(); self.box((1.2, 0.75, 0.5), paint=p)
        if open_: self.box((1.1, 0.65, 0.12), (0, 0, 0.45), paint=GOLD); self.box((1.2, 0.18, 0.7), (0, 0.42, 0.5), rot=(-15, 0, 0), paint=p)
        else: self.cyl(0.38, 0.38, 1.2, (-0.6, 0, 0.5), rot=(0, 90, 0), n=8, paint=p)
        for a in (-0.5, 0.5): self.box((0.12, 0.8, 0.54), (a, 0, 0), paint=m_)
        self.box((0.22, 0.1, 0.26), (0, -0.4, 0.34), paint=m_); self.group(m, (x, y, 0), (0, 0, rot), s)
    def rug(self, w, d, p, trim, x=0, y=0, z=0.02, rot=0):
        m = self.mark(); trim.soft = p.soft = True; self.box((w, d, 0.03), (0, 0, 0), paint=trim); self.box((w - 0.5, d - 0.5, 0.05), (0, 0, 0), paint=p); self.group(m, (x, y, z), (0, 0, rot))
    def banner(self, x, y, h, w, cloth, pole=WOOD_D, mark=None, rot=0, torn=False):
        """A cloth hung from a crossbar: hemmed down its sides, weighted with a bar, cut to tails; a spike on its pole."""
        m = self.mark(); self.cyl(0.2, 0.1, 0.12, (0, 0, 0), n=6, paint=pole); self.cyl(0.07, 0.06, h, (0, 0, 0), n=6, paint=pole); self.cyl(0.1, 0, 0.32, (0, 0, h), n=4, paint=GOLD); self.box((w + 0.3, 0.09, 0.09), (0, -0.08, h - 0.2), paint=pole)
        for a in (-1, 1): self.ball(0.08, (a * (w / 2 + 0.17), -0.08, h - 0.155), paint=GOLD)
        L = h * 0.62; hem = tone(cloth, 1.45, 14); self.box((w, 0.05, L), (0, -0.14, h - 0.2 - L), paint=cloth)
        for a in (-1, 1): self.box((w * 0.07, 0.065, L), (a * w * 0.43, -0.14, h - 0.2 - L), paint=hem)
        self.box((w, 0.07, 0.07), (0, -0.14, h - 0.34), paint=hem)
        for i in range(3): self.cyl(w / 6, 0.0, 0.4 + (0.4 * self.r.random() if torn else 0), (-w / 3 + i * w / 3, -0.14, h - 0.18 - L), rot=(180, 0, 0), n=4, paint=cloth)
        if mark: self.dia(w * 0.46, 0, -0.165, h - 0.2 - L * 0.42, hem, 0.05); self.dia(w * 0.36, 0, -0.19, h - 0.2 - L * 0.42, mark, 0.05)
        self.group(m, (x, y, 0), (0, 0, rot))
    def candles(self, x, y, h=1.7, p=IRON, n=3, fire=FIRE2, lamp=True, z=0):
        self.cyl(0.3, 0.08, 0.15, (x, y, z), n=6, paint=p); self.cyl(0.05, 0.05, h, (x, y, z), n=5, paint=p); self.cyl(0.08, 0.4, 0.12, (x, y, z + h), n=8, paint=p)
        for i in range(n): a = i / n * 6.28; X, Y = x + math.cos(a) * 0.26, y + math.sin(a) * 0.26; self.cyl(0.07, 0.06, 0.3, (X, Y, z + h + 0.1), n=5, paint=WAX); self.flame(X, Y, z + h + 0.38, 0.13, fire)
        if lamp: self.lamp(x, y, 4.5)
    def flame(self, x, y, z, s, p=FIRE, q=None):
        self.cyl(s * 0.55, s, s * 0.6, (x, y, z), n=6, paint=p); self.cyl(s, 0, s * 2.0, (x, y, z + s * 0.6), n=6, paint=p)
        if q: self.cyl(s * 0.6, 0, s * 2.4, (x + s * 0.5, y - s * 0.2, z + s * 0.2), n=5, paint=q)
    def brazier(self, x, y, p=IRON, h=1.0, r=0.55, fire=FIRE, fire2=FIRE2, reach=6, colour='#ff9038', legs=True, z=0):
        if legs:
            for i in range(3): a = i / 3 * 6.28 + 0.5; self.tube([(x + math.cos(a) * r, y + math.sin(a) * r, z), (x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5, z + h)], 0.07, p, n=4)
        else: self.cyl(r * 0.8, r * 0.4, h, (x, y, z), n=8, paint=p)
        self.cyl(r * 0.55, r, 0.35, (x, y, z + h - 0.05), n=10, paint=p); self.cyl(r * 1.1, r * 1.1, 0.07, (x, y, z + h + 0.25), n=10, paint=tone(p, 1.5)); self.cyl(r * 0.62, r * 0.62, 0.06, (x, y, z + h * 0.45), n=8, paint=tone(p, 1.3))
        for i in range(4): a = i / 4 * math.tau + 0.4; self.box((0.09, 0.09, 0.16), (x + math.cos(a) * r * 1.04, y + math.sin(a) * r * 1.04, z + h + 0.27), paint=p, taper=0.5)
        for i in range(5): a = i / 5 * math.tau; self.ball(r * 0.24, (x + math.cos(a) * r * 0.55, y + math.sin(a) * r * 0.55, z + h + 0.3), paint=BLACK if i % 2 else fire)
        self.flame(x, y, z + h + 0.18, r * 0.62, fire, fire2)
        if reach: self.lamp(x, y, reach, colour)
    def cage(self, x, y, w, d, h, p=IRON, rot=0, gap=0.42, roof=True, open_=False, z=0):
        m = self.mark(); p = flat(p)
        for zz in (0, h - 0.12): 
            for a in (-1, 1): self.box((w, 0.12, 0.12), (0, a * d / 2, zz), paint=p); self.box((0.12, d, 0.12), (a * w / 2, 0, zz), paint=p)
        n = max(2, int(w / gap))
        for i in range(n + 1):
            X = -w / 2 + w * i / n
            for b in (-1, 1):
                if open_ and b == -1 and abs(X) < w * 0.3: continue
                self.cyl(0.045, 0.045, h, (X, b * d / 2, 0), n=4, paint=p)
            if roof: self.box((0.07, d, 0.06), (X, 0, h - 0.06), paint=p)
        n = max(2, int(d / gap))
        for i in range(1, n):
            for b in (-1, 1): self.cyl(0.045, 0.045, h, (b * w / 2, -d / 2 + d * i / n, 0), n=4, paint=p)
        self.group(m, (x, y, z), (0, 0, rot))
    def chain(self, a, b, p=IRON, r=0.07, sag=0.0, n=6):
        a, b = Vector(a), Vector(b); self.tube([a.lerp(b, i / n) - Vector((0, 0, sag * math.sin(i / n * math.pi))) + Vector((0.05 * (i % 2), 0, 0)) for i in range(n + 1)], [r * (1 if i % 2 else 0.6) for i in range(n + 1)], p, n=4)
    def cauldron(self, x, y, s=1.0, brew=FEL, p=IRON, fire=True, z=0):
        self.cyl(0.55 * s, 0.85 * s, 0.6 * s, (x, y, z + 0.3 * s), n=10, paint=p); self.cyl(0.85 * s, 0.72 * s, 0.35 * s, (x, y, z + 0.9 * s), n=10, paint=p, cap=False); self.disc(0.76 * s, (x, y, z + 1.12 * s), n=10, paint=brew); self.cyl(0.8 * s, 0.84 * s, 0.1 * s, (x, y, z + 1.2 * s), n=10, paint=p, cap=False)
        for i in range(3): a = i / 3 * 6.28; self.cyl(0.1 * s, 0.08 * s, 0.5 * s, (x + math.cos(a) * 0.6 * s, y + math.sin(a) * 0.6 * s, z), n=5, paint=p)
        for i in range(3): self.ball(self.u(0.08, 0.16) * s, (x + self.u(-0.4, 0.4) * s, y + self.u(-0.4, 0.4) * s, z + 1.15 * s), paint=brew)
        if fire: self.flame(x, y, z + 0.02, 0.3 * s, FIRE)
    def rack(self, x, y, p=WOOD, m_=STEEL, rot=0, w=2.0, kind='mix'):
        m = self.mark()
        for a in (-1, 1): self.box((0.12, 0.6, 1.5), (a * w / 2, 0, 0), paint=p)
        for z in (0.45, 1.3): self.box((w, 0.12, 0.1), (0, 0, z), paint=p)
        n = int(w / 0.42)
        for i in range(n):
            X = -w / 2 + w * (i + 0.5) / n; self.cyl(0.035, 0.035, 1.7, (X, -0.25, 0.05), rot=(-10, 0, 0), n=4, paint=p)
            t = (i + self.r.randrange(3)) % 3
            if t == 0: self.box((0.16, 0.05, 0.9), (X, -0.05, 1.0), rot=(-10, 0, 0), paint=m_, taper=0.3)
            elif t == 1: self.box((0.42, 0.07, 0.4), (X + 0.08, 0.02, 1.45), rot=(-10, 0, 0), paint=m_)
            else: self.cyl(0.1, 0, 0.45, (X, 0.05, 1.7), n=4, paint=m_)
        self.group(m, (x, y, 0), (0, 0, rot))

    # ---- the dead ----
    def skull(self, x, y, z=0, s=1.0, p=BONE, rot=0, eyes=None, horns=False):
        m = self.mark(); e = eyes or BLACK; self.ball(0.3, (0, 0, 0.32), scale=(0.95, 1.1, 1), paint=p, sub=2); self.box((0.34, 0.3, 0.24), (0, -0.2, 0.02), paint=p, taper=1.15)
        for q in (-1, 1):
            self.ball(0.085, (q * 0.12, -0.28, 0.32), paint=e)
            if horns: self.tube([(q * 0.24, 0, 0.45), (q * 0.6, -0.05, 0.6), (q * 0.75, -0.3, 0.95)], [0.12, 0.09, 0.01], p, n=5)
        self.group(m, (x, y, z), (0, 0, rot), s)
    def bone(self, x, y, L=1.0, r=0.07, z=0.08, rot=None, p=BONE):
        a = math.radians(self.u(0, 360) if rot is None else rot); c, s = math.cos(a) * L / 2, math.sin(a) * L / 2
        self.tube([(x - c, y - s, z), (x - c * 0.8, y - s * 0.8, z), (x + c * 0.8, y + s * 0.8, z), (x + c, y + s, z)], [r * 1.7, r, r, r * 1.7], p, n=5)
    def bones(self, n, r, x=0, y=0, h=0.5, p=BONE, skulls=0.3):
        """A heap of them."""
        self.cyl(r, r * 0.35, h, (x, y, 0), n=10, paint=P('#6e6450', top='#a89c80', blotch=0.5, freq=3), jitter=0.2)
        for _ in range(n):
            d = self.r.random() ** 0.6 * r; a = self.u(0, 6.28); z = h * max(0, 1 - d / r) + 0.05
            if self.r.random() < skulls: self.skull(x + math.cos(a) * d, y + math.sin(a) * d, z, self.u(0.7, 1.1), p, rot=self.u(-60, 60))
            else: self.bone(x + math.cos(a) * d, y + math.sin(a) * d, self.u(0.6, 1.3), self.u(0.05, 0.09), z + 0.1, p=p)
    def ribs(self, x, y, L, h, p=BONE, n=6, rot=0, r=0.12):
        m = self.mark(); self.tube([(0, -L / 2, h * 0.95), (0, 0, h * 1.05), (0, L / 2, h * 0.8)], [r * 1.5, r * 1.8, r], p, n=6)
        for i in range(n):
            t = (i + 0.5) / n; Y = -L / 2 + L * t; w = h * 0.62 * (0.6 + 0.6 * math.sin(t * math.pi))
            for q in (-1, 1): self.tube([(0, Y, h * 0.98), (q * w * 0.8, Y - 0.1, h * 0.9), (q * w, Y - 0.15, h * 0.45), (q * w * 0.72, Y - 0.2, 0)], [r, r, r * 0.8, r * 0.3], p, n=5)
        self.group(m, (x, y, 0), (0, 0, rot))
    def pike(self, x, y, h=2.2, p=WOOD_D, skull=True, lean=0):
        m = self.mark(); self.cyl(0.08, 0.04, h, (0, 0, 0), n=5, paint=p)
        if skull: self.skull(0, 0, h - 0.35, 0.9)
        self.group(m, (x, y, 0), (lean, 0, self.u(-30, 30)))
    def web(self, a, b, c, n=4, p=WEB, r=0.03):
        """A web's threads between three points."""
        A, B, C = Vector(a), Vector(b), Vector(c); o = (A + B + C) / 3
        for q in (A, B, C, (A + B) / 2, (B + C) / 2, (A + C) / 2): self.tube([o, q], r, p, n=3)
        for i in range(1, n + 1):
            t = i / (n + 0.6); R = [o.lerp(q, t) for q in (A, (A + B) / 2, B, (B + C) / 2, C, (A + C) / 2)]; self.tube(R + [R[0]], r * 0.8, p, n=3)
    def cocoon(self, x, y, h=1.8, z=0, r=0.42, lean=0):
        m = self.mark(); W = P('#aeaca2', top='#dcdad0', smooth=True, blotch=0.3, freq=4); self.ball(1, (0, 0, h / 2), scale=(r, r, h / 2), paint=W, sub=2)
        for i in range(4): self.cyl(r * 0.9, r * 0.92, 0.06, (0, 0, h * (0.22 + i * 0.17)), rot=(self.u(-12, 12), self.u(-12, 12), 0), n=8, paint=WEB)
        self.group(m, (x, y, z), (lean, 0, self.u(0, 360)))
    def eggs(self, n, r, p, x=0, y=0, s=(0.35, 0.6), spots=None):
        for i in range(n): a = i / n * 6.28 + self.u(-0.3, 0.3); d = r * self.r.random() ** 0.5; q = self.u(*s); self.ball(q, (x + math.cos(a) * d, y + math.sin(a) * d, q * 0.9), scale=(0.8, 0.8, 1.15), rot=(self.u(-15, 15), self.u(-15, 15), 0), paint=p, sub=2)

    # ---- what grows, and what's in the rock ----
    def crystal(self, x, y, h, r, p, lean=0, rot=0, z=-0.1, n=6):
        m = self.mark(); self.cyl(r * 0.8, r, h * 0.68, (0, 0, 0), n=n, paint=p); self.cyl(r, 0, h * 0.32, (0, 0, h * 0.68), n=n, paint=p); self.group(m, (0, 0, 0), (lean, 0, 0)); self.group(m, (x, y, z), (0, 0, rot))
    def cluster(self, x, y, s, p, n=6, q=None):
        self.crystal(x, y, 2.2 * s, 0.34 * s, p)
        for i in range(n): a = i / n * 360 + self.u(-15, 15); d = 0.45 * s; self.crystal(x + math.sin(math.radians(a)) * d, y - math.cos(math.radians(a)) * d, self.u(0.8, 1.6) * s, self.u(0.14, 0.26) * s, (q or p) if i % 2 else p, lean=self.u(18, 42), rot=a)
    def thorn(self, pts, r, p, spikes=8, tip=0.25, sp=None):
        """A great bramble along a line, with its thorns."""
        V = [Vector(q) for q in pts]; n = len(V); L = []
        for i in range(n - 1):
            a, b, c, d = V[max(0, i - 1)], V[i], V[i + 1], V[min(n - 1, i + 2)]
            for j in range(3): t = j / 3; L.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
        L.append(V[-1]); N = len(L); R = [r * (1 - (1 - tip) * i / (N - 1)) for i in range(N)]
        self.tube(L, R, p, n=7)
        for i in range(spikes):
            t = (i + 0.7) / (spikes + 0.7) * (N - 1); k = int(t); q = L[k].lerp(L[min(N - 1, k + 1)], t - k); g = R[k]
            d = Vector((self.u(-1, 1), self.u(-1, 1), self.u(-0.1, 1))).normalized(); self.tube([q, q + d * g * 1.5 + Vector((0, 0, g * 0.2)), q + d * g * 2.9 + Vector((0, 0, g * 0.9))], [g * 0.42, g * 0.25, 0.005], sp or p, n=5)
    def shroom(self, x, y, h, r, cap, stem=None, spots=None):
        stem = stem or P('#b8b094', top='#d8d2b8', smooth=True); t = (self.u(-0.15, 0.15) * h, self.u(-0.15, 0.15) * h)
        self.tube([(x, y, 0), (x + t[0] * 0.4, y + t[1] * 0.4, h * 0.6), (x + t[0], y + t[1], h)], [r * 0.3, r * 0.2, r * 0.22], stem, n=7)
        self.cyl(r * 0.95, r, r * 0.12, (x + t[0], y + t[1], h - r * 0.1), n=10, paint=cap); self.ball(r, (x + t[0], y + t[1], h), scale=(1, 1, 0.55), paint=cap, sub=2)
        if spots:
            for i in range(4): a = self.u(0, 6.28); self.ball(r * 0.14, (x + t[0] + math.cos(a) * r * 0.6, y + t[1] + math.sin(a) * r * 0.6, h + r * 0.42), scale=(1, 1, 0.5), paint=spots)
    def fern(self, x, y, s, p, n=7):
        for i in range(n):
            a = i / n * 6.28 + self.u(-0.2, 0.2); c, d = math.cos(a), math.sin(a)
            self.tube([(x, y, 0.05), (x + c * 0.45 * s, y + d * 0.45 * s, 0.55 * s), (x + c * 0.95 * s, y + d * 0.95 * s, 0.4 * s)], [0.05 * s, 0.17 * s, 0.01], p, n=4, flat=(1.4, 0.25))
    def vines(self, n, r0, r1, z, p, x=0, y=0):
        for i in range(n):
            a = self.u(0, 6.28); d = self.u(r0, r1); X, Y = x + math.cos(a) * d, y + math.sin(a) * d; self.tube([(X, Y, z), (X * 1.06, Y * 1.06, z * 0.5), (X * 1.15, Y * 1.15, 0.05)], 0.06, p, n=4)
    def tree(self, h, r, p, n=5, lean=0, x=0, y=0, roots=5):
        self.tube([(x, y, 0), (x + lean * 0.3, y, h * 0.4), (x + lean, y, h * 0.75)], [r, r * 0.75, r * 0.5], p, n=8)
        for i in range(n): a = i / n * 6.28 + self.u(-0.3, 0.3); c, s = math.cos(a), math.sin(a); L = h * self.u(0.3, 0.5); self.tube([(x + lean, y, h * 0.7), (x + lean + c * L * 0.5, y + s * L * 0.5, h * 0.9), (x + lean + c * L, y + s * L, h * self.u(0.85, 1.1))], [r * 0.4, r * 0.22, 0.02], p, n=5)
        for i in range(roots): a = i / roots * 6.28; c, s = math.cos(a), math.sin(a); self.tube([(x + c * r * 0.6, y + s * r * 0.6, r * 0.9), (x + c * r * 1.6, y + s * r * 1.6, r * 0.25), (x + c * r * 2.6, y + s * r * 2.6, -0.05)], [r * 0.4, r * 0.25, 0.04], p, n=5)
    def pool(self, r, rim, water, x=0, y=0, n=14, stones=10, flat=1.0):
        self.disc(r, (x, y, 0.07), n=n, paint=water); 
        for i in range(stones): a = i / stones * 6.28; self.rock(self.u(0.45, 0.7) * min(1.3, r / 4 + 0.3), (x + math.cos(a) * r, y + math.sin(a) * r * flat, 0), paint=rim, scale=(1.2, 1, 0.6))

    # ---- machines ----
    def gear(self, x, y, z, r, t, p, rot=(0, 0, 0), teeth=10, hub=None):
        m = self.mark(); self.cyl(r * 0.85, r * 0.85, t, (0, 0, 0), n=16, paint=p); self.cyl(r * 0.3, r * 0.3, t * 1.5, (0, 0, -t * 0.25), n=8, paint=hub or p); self.cyl(r * 0.6, r * 0.6, t * 1.06, (0, 0, -t * 0.03), n=14, paint=hub or p)
        for i in range(teeth): a = i / teeth * 6.28; self.box((r * 0.26, r * 0.3, t), (math.cos(a) * r * 0.93, math.sin(a) * r * 0.93, 0), rot=(0, 0, math.degrees(a) + 90), paint=p, taper=0.92)
        self.group(m, (x, y, z), rot)
    def tank(self, x, y, h, r, p, glass, band=None, z=0):
        band = band or p; self.cyl(r * 1.15, r * 1.1, 0.4, (x, y, z), n=10, paint=band); self.cyl(r, r, h - 0.7, (x, y, z + 0.4), n=10, paint=glass); self.cyl(r * 1.12, r * 0.8, 0.35, (x, y, z + h - 0.35), n=10, paint=band)
        for i in range(4): a = i / 4 * 6.28 + 0.4; self.box((0.1, 0.1, h - 0.6), (x + math.cos(a) * r * 1.05, y + math.sin(a) * r * 1.05, z + 0.3), paint=band)
    def pipe(self, pts, r, p, joint=None):
        self.tube(pts, r, p, n=8)
        for q in pts: self.ball(r * 1.25, q, paint=joint or p)

    def dia(self, s, x, y, z, paint, t=0.12):
        """A square of side s stood on its corner, its middle at x, z."""
        self.box((s, t, s), (x - 0.354 * s, y, z - 0.354 * s), rot=(0, 45, 0), paint=paint)
    def ivy(self, p, y, n=7, x0=-1.6, x1=1.6, h=2.9):
        """Creeper hung down a wall whose face is at y."""
        for i in range(n): x = x0 + (x1 - x0) * (i + 0.5) / n; L = self.u(0.8, 2.2); self.box((self.u(0.35, 0.6), 0.14, L), (x, y, h - L), rot=(0, self.u(-6, 6), 0), paint=p, jitter=0.07)

    # ---- the pieces halls are built of (4 m to a cell) ----
    def wall(self, p, d=None, h=3.4, t=0.7, plinth=True, cornice=True):
        """A cell's length of wall, along X, its face toward -Y: dressed stones standing a little proud of it, no two rows alike."""
        d = d or p; self.box((4.02, t, h), (0, 0, 0), paint=p)
        if plinth: self.box((4.04, t + 0.3, 0.38), (0, 0, 0), paint=d); self.box((4.03, t + 0.18, 0.14), (0, 0, 0.36), paint=tone(d, 1.15))
        if cornice: self.box((4.05, t + 0.2, 0.14), (0, 0, h - 0.14), paint=tone(d, 0.8)); self.box((4.06, t + 0.35, 0.35), (0, 0, h), paint=d)
        if h > 2.2 and getattr(p, 'hex', None) and not getattr(p, 'glow', None):
            r = __import__('random').Random(self.name); rows = max(3, int((h - 0.7) / 0.62)); H = (h - 0.7) / rows
            for j in range(rows):
                q = -1.98 + (0.0 if j % 2 else -0.45)
                while q < 1.95:
                    L = r.uniform(0.75, 1.25); a, b = max(-1.98, q + 0.025), min(1.98, q + L - 0.025); q += L
                    if b - a < 0.2 or r.random() < 0.3: continue
                    self.box((b - a, 0.05, H - 0.05), ((a + b) / 2, -t / 2 - 0.015, 0.53 + j * H), paint=tone(p, r.choice((0.88, 0.95, 1.06, 1.13))))
    def low(self, p, d=None, h=0.8, t=0.6):
        self.box((4.02, t, h), (0, 0, 0), paint=p); self.box((4.04, t + 0.16, 0.16), (0, 0, 0), paint=d or p); self.box((4.06, t + 0.25, 0.2), (0, 0, h), paint=d or p); self.box((4.05, t + 0.12, 0.08), (0, 0, h - 0.08), paint=tone(d or p, 0.75))
    def floor(self, kind, p, q=None, w=0.24):
        """A cell's floor, drawn flat: `check`, `border` (a line round it), `diamond`, `slabs`, `plates`, `planks`, `plain`."""
        p.refine = False
        if q: q.refine = False
        def sheet(sx, sy, x, y, z, c, a=0): self.plane((sx, sy), (x, y, z), (0, 0, a), paint=c, sub=0)
        if kind == 'check':
            for i in (-1, 1):
                for j in (-1, 1): self.plane((2, 2), (i, j, 0), paint=p if i == j else q, sub=1)
        elif kind == 'planks':
            for i in range(6): c = P(['#6a4a2e', '#5c4028', '#70502f', '#523824'][i % 4], dark=1, blotch=0.12, refine=False) if not q else (p if i % 2 else q); sheet(3.98, 0.64, 0, -1.667 + i * 0.667, 0.005, c)
            sheet(4, 4, 0, 0, -0.01, BLACK)
        elif kind in ('flags', 'cobbles', 'slabs'):  # stones of all sizes, each its own shade, in joints of `q` (its cells are laid turned about: `flags` in dungeons.ts)
            sheet(4, 4, 0, 0, -0.012, q); big = dict(flags=2.3, cobbles=1.45, slabs=3.0)[kind]; R = [(-2.0, -2.0, 4.0, 4.0)]; done = []
            while R:
                x, y, sx, sy = R.pop()
                if max(sx, sy) <= big * self.u(0.8, 1.1): done.append((x, y, sx, sy)); continue
                t = self.u(0.38, 0.62)
                if sx >= sy: R += [(x, y, sx * t, sy), (x + sx * t, y, sx * (1 - t), sy)]
                else: R += [(x, y, sx, sy * t), (x, y + sy * t, sx, sy * (1 - t))]
            paints = [shade(p, s) for s in (0.86, 0.95, 1.0, 1.06, 1.14)]
            for x, y, sx, sy in done: g = 0.034 if big < 1.5 else 0.028; sheet(sx - g * 2, sy - g * 2, x + sx / 2, y + sy / 2, 0.004, self.r.choice(paints))
        elif kind == 'laid':  # stones on uneven ground (`blocks` places): their corners meet, so no sheet under them can show through; the joints lie on their edges
            for i in (-1, 1):
                for j in (-1, 1): sheet(2, 2, i, j, 0, shade(p, self.r.choice((0.86, 0.95, 1.0, 1.06, 1.14))))
            for t in (-1, 1): sheet(2, 0.06, t, 0, 0.012, q); sheet(0.06, 2, 0, t, 0.012, q); sheet(2, 0.06, t, -2, 0.012, q); sheet(0.06, 2, -2, t, 0.012, q)
        elif kind == 'strip': sheet(2.5, 4, 0, 0, 0.014, p); [sheet(0.16, 4, s * 1.1, 0, 0.02, q) for s in (-1, 1)]
        elif kind == 'plates':
            sheet(4, 4, 0, 0, -0.01, q)
            for i in (-1, 1):
                for j in (-1, 1):
                    sheet(1.92, 1.92, i, j, 0.012, p)
                    for a in (-1, 1):
                        for b in (-1, 1): sheet(0.13, 0.13, i + a * 0.8, j + b * 0.8, 0.02, q)
        else:
            self.plane((4, 4), (0, 0, 0), paint=p, sub=2)
            if kind == 'border':
                sheet(4, w, 0, 2 - w / 2, 0.012, q); sheet(4, w, 0, -2 + w / 2, 0.012, q); sheet(w, 4 - 2 * w, 2 - w / 2, 0, 0.012, q); sheet(w, 4 - 2 * w, -2 + w / 2, 0, 0.012, q)
            elif kind == 'diamond': sheet(1.5, 1.5, 0, 0, 0.012, q, 45); sheet(1.0, 1.0, 0, 0, 0.018, p, 45); sheet(0.5, 0.5, 0, 0, 0.022, q, 45)
            elif kind == 'runner': sheet(2.5, 4, 0, 0, 0.012, q); [sheet(0.14, 4, s * 1.05, 0, 0.018, w) for s in (-1, 1)]  # (a carpet or an inlay up the middle, `w` its edging's paint)
            elif kind == 'round': self.cyl(1.5, 1.5, 0.012, n=20, paint=q); self.cyl(1.2, 1.2, 0.018, n=20, paint=p); self.cyl(0.5, 0.5, 0.022, n=12, paint=q)
    def fissure(self, R, p, w=0.15, z=0.04, x=0, y=0):
        """One crooked crack in the ground with a fork or two, `R` to either end (a star of them reads as a starfish)."""
        ys = [self.u(-0.22, 0.22) * R for _ in range(7)]; pts = [(x + (-1 + i / 3) * R, y + ys[i], z) for i in range(7)]
        self.tube(pts, [w * q for q in (0.1, 0.6, 1, 0.85, 1, 0.55, 0.08)], p, n=4, flat=(1, 0.3))
        for i, s in ((2, 1), (4, -1)): a = pts[i]; self.tube([a, (a[0] + 0.2 * R, a[1] + s * 0.28 * R, z), (a[0] + 0.55 * R, a[1] + s * 0.42 * R, z)], [w * 0.7, w * 0.5, 0.02], p, n=4, flat=(1, 0.3))
    def heap(self, p, r=2.3, h=2.6, n=5, moss=None):
        """Rock enough to fill a cell and stand over it."""
        self.rock(r, (0, 0, 0), paint=p, scale=(1.05, 1.0, h / r * 0.75), rough=0.45, sink=0.1, sub=2)
        for i in range(n): a = i / n * 6.28 + self.u(-0.3, 0.3); q = r * self.u(0.35, 0.55); self.rock(q, (math.cos(a) * r * 0.85, math.sin(a) * r * 0.85, 0), paint=p, scale=(1, 1, self.u(0.8, 1.4)), rough=0.4)
    def lantern(self, x, y, z, p=IRON, fire=FIRE2, lamp=5):
        self.cyl(0.16, 0.16, 0.05, (x, y, z), n=6, paint=p); self.cyl(0.11, 0.11, 0.26, (x, y, z + 0.05), n=6, paint=fire); self.cyl(0.18, 0.03, 0.16, (x, y, z + 0.31), n=6, paint=p)
        if lamp: self.lamp(x, y, lamp)

    # ---- how it's written ----
    def solids(self, lo=0.3, hi=1.5, cell=0.25):
        """The circles that cover what stands between shin and head height (x, z in the game's frame, radius)."""
        pts = []; reach = 0.0
        for bm, paint, _ in self.parts:
            zs = [v.co.z for v in bm.verts]
            for v in bm.verts: reach = max(reach, math.hypot(v.co.x, v.co.y) if v.co.z < 3 else 0)
            if getattr(paint, 'soft', False) or max(zs) < 0.45 or min(zs) > hi: continue
            for f in bm.faces:
                vs = [v.co for v in f.verts]
                if max(v.z for v in vs) < lo or min(v.z for v in vs) > hi: continue
                for i in range(1, len(vs) - 1):
                    a, b, c = vs[0], vs[i], vs[i + 1]; n = max(1, int(max((b - a).length, (c - a).length, (c - b).length) / 0.2))
                    for s in range(n + 1):
                        for t in range(n + 1 - s):
                            q = a + (b - a) * (s / n) + (c - a) * (t / n)
                            if lo <= q.z <= hi: pts.append((q.x, -q.y))
        if not pts: return [], reach
        A = np.array(pts); o = A.min(0) - 1.5; S = np.ceil((A.max(0) + 1.5 - o) / cell).astype(int) + 1; g = np.zeros(S, bool); ij = ((A - o) / cell).astype(int); g[ij[:, 0], ij[:, 1]] = True
        g = nd.binary_closing(g, iterations=2); fill = nd.binary_fill_holes(g); l, n = nd.label(fill & ~g)
        for i in range(1, n + 1):
            if (l == i).sum() * cell * cell < 30: g |= l == i  # (a box's inside, not a courtyard)
        left = g.copy(); out = []
        yy, xx = np.mgrid[-14:15, -14:15]
        for r in (3.0, 2.2, 1.6, 1.1, 0.75, 0.5, 0.32):
            D = np.hypot(yy, xx) * cell <= r; area = D.sum()
            while len(out) < 40:
                inside = nd.convolve(g.astype(np.float32), D.astype(np.float32), mode='constant') / area; new = nd.convolve(left.astype(np.float32), D.astype(np.float32), mode='constant')
                s = np.where(inside >= (0.86 if r > 0.6 else 0.45), new, 0); i = np.unravel_index(np.argmax(s), s.shape)
                if s[i] < max(3, area * 0.35): break
                out.append([round(float(o[0] + (i[0] + 0.5) * cell), 2), round(float(o[1] + (i[1] + 0.5) * cell), 2), r])
                X, Y = np.ogrid[:g.shape[0], :g.shape[1]]; left &= np.hypot(X - i[0], Y - i[1]) * cell > r + 0.12
        return out, reach
    def finish(self, out_dir):
        # (`solid`: a long thing's own circles, [x, z, r], where one big one would stand out past its sides.)
        b, reach = self.solids(); b = getattr(self, 'solid', b); path = self.export(out_dir)
        json.dump(dict(r=round(reach, 1), b=b, l=self.lights), open(path[:-4] + '.json', 'w'))

def inlays():
    """Each hall's border let into the floor round its set pieces (`courtsOf` in dungeons.ts), 4 m of it and its corner, cut from the paints
    its own floor is laid in."""
    class Laid(Exception): pass
    class Look:  # (reads a floor's paints: the first thing it lays)
        def __init__(self): self.p = None
        def floor(self, kind, p, q=None, w=0.24): self.p, self.q = p, q; raise Laid
        def __getattr__(self, _): return lambda *a, **k: self
    for n in [n for n in MODELS if n.endswith('_floor')]:
        look = Look()
        try: MODELS[n](look)
        except Laid: pass
        except Exception: continue
        if not look.p or not getattr(look.p, 'hex', None): continue
        def lay(p, corner):
            band, line, mid = shade(p, 0.84), shade(p, 0.62), shade(p, 1.06)
            def f(k):
                L = 0.9 if corner else 4.0 - 0.9
                k.plane((L, 0.9), (0, 0, 0.022), paint=line); k.plane((L - (0.12 if corner else 0), 0.78), (0, 0, 0.028), paint=band)
                if corner: k.plane((0.5, 0.5), (0, 0, 0.034), (0, 0, 45), paint=mid); k.plane((0.24, 0.24), (0, 0, 0.04), (0, 0, 45), paint=line)
                else: k.plane((L, 0.2), (0, 0, 0.034), paint=mid)  # (a pale thread down the middle: quiet, so it frames and doesn't shout)
            return f
        MODELS[n[:-6] + '_inlay'] = lay(look.p, False); MODELS[n[:-6] + '_inlay_c'] = lay(look.p, True)

OFTEN = ('rock_', 'block', 'wall_', 'low', 'col', 'floor')  # what a view holds dozens of: its paint varies over bigger faces
def main(files):
    """python dungeonkit.py <out dir> [name or prefix ...]"""
    args = sys.argv[1:]; out = args[0]; want = args[1:]
    inlays()
    for n, f in MODELS.items():
        if want and not any(n == w or n.startswith(w + '_') for w in want): continue
        k = DKit(n, seed=sum(map(ord, n))); k.fine = 1.25 if any(f'_{w}' in n for w in OFTEN) else 0.6; f(k); k.finish(out)
if __name__ == '__main__':
    import importlib, glob
    sys.modules['dungeonkit'] = sys.modules['__main__']
    for f in sorted(glob.glob(os.path.dirname(os.path.abspath(__file__)) + '/dg_*.py')): importlib.import_module(os.path.basename(f)[:-3])
    main(None)
