# The capitals' building kit: every landmark script's people in one (dwarves', elves', the Horde's, Outland's), and what their cities
# share: arches, bowls of fire, shop goods, glowing windows. `main` builds a city's models, all or by name.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from human import *
import lm_dwarven as dw, lm_elven as el, lm_horde as ho, lm_draenor2 as dr
from lm_draenor import spline

FIRE = Paint('#ff8a1c', dark=1.0, glow=('#e8600c', 0.35)); FIREC = Paint('#ffd860', dark=1.0, glow=('#f8b030', 0.4)); COAL = Paint('#3a1c10', top='#8a3010', dark=0.9, blotch=0.4)
def P(base, top=None, dark=0.72, blotch=0.22, **k): return Paint(base, top=top, dark=dark, blotch=blotch, refine=False, **k)
V = P
BLACK = P('#26242a', '#3a363e', 0.75, 0.2); PARCH = P('#c8b88c', '#dccca0', 0.9, 0.1); FRUIT = [P('#a83420', '#c8482c'), P('#c88a24', '#e0a43c'), P('#5a7a2a', '#76983c'), P('#7a3a70', '#96508a')]; BREAD = P('#a8743a', '#c8924e')
def lit(c, g=None, s=0.32, top=None): return Paint(c, top=top, dark=1.0, glow=(g or c, s))

class Cap(dw.Dwarf, dr.Legion):
    def at(self, m, x=0, y=0, z=0, turn=0, scale=1.0):
        """Everything since mark `m`, scaled, turned and set down."""
        self.group(m, rot=(0, 0, turn), scale=scale); self.group(m, loc=(x, y, z))
    def arch(self, y0, y1, w, h, t, paint, x=0, z=0, point=0.0, n=10, legs=True):
        """An arch from y0 to y1: `w` and `h` clear beneath, `t` thick, its head round or drawn up to a `point`."""
        s = w / 2; hh = h - s - point; pts = lambda q: [(math.cos(math.pi * i / n) * (s + q), hh + math.sin(math.pi * i / n) * (s + q) + point * (1 - abs(math.cos(math.pi * i / n))) ** 2) for i in range(n + 1)]
        a, b = pts(0), pts(t); a = ([(s, 0)] if legs else []) + a + ([(-s, 0)] if legs else []); b = ([(s + t, 0)] if legs else []) + b + ([(-s - t, 0)] if legs else [])
        for i in range(len(a) - 1): self.prism([(x + p, z + q) for p, q in (a[i], b[i], b[i + 1], a[i + 1])], y0, y1, paint)
    def hole(self, y, w, h, x=0, z=0, point=0.0, paint=VOID, deep=0.4):
        """A dark (or lit) arched opening in a face at y."""
        s = w / 2; hh = h - s - point; self.prism([(x - s, z), (x + s, z)] + [(x + math.cos(math.pi * i / 10) * s, z + hh + math.sin(math.pi * i / 10) * s + point * (1 - abs(math.cos(math.pi * i / 10))) ** 2) for i in range(11)], y, y + deep, paint)
    def flame(self, x, y, z, s=1.0, a=None, b=None):
        for dx, dy, r, h in ((0, 0, 0.32, 1.0), (0.2, 0.06, 0.2, 0.7), (-0.2, 0.04, 0.2, 0.6), (0.02, 0.2, 0.2, 0.65)): self.cyl(r * s, 0, h * s, (x + dx * s, y + dy * s, z), n=6, paint=a or FIRE)
        self.cyl(0.17 * s, 0, 0.62 * s, (x, y - 0.22 * s, z), n=6, paint=b or FIREC)
    def rivets(self, pts, r=0.09, paint=None, flat=(1, 0.6, 1)):
        for p in pts: self.ball(r, p, scale=flat, paint=paint or dw.STEEL_L, sub=1)
    def basin(self, prof, at, n, paint, turn=0.0):
        """A kerb or the lip of a bowl: an outline that comes back to where it starts, open in the middle."""
        v = [(at[0] + math.cos((i + turn) / n * math.tau) * r, at[1] + math.sin((i + turn) / n * math.tau) * r, at[2] + z) for r, z in prof for i in range(n)]; L = len(prof)
        return self.mesh(v, [[l * n + i, l * n + (i + 1) % n, ((l + 1) % L) * n + (i + 1) % n, ((l + 1) % L) * n + i] for l in range(L) for i in range(n)], paint)
    def goods(self, x, y, z, w, d, n=8):
        """A counter's wares: heaps of fruit, loaves, bottles."""
        for i in range(n):
            X, Y = x + (i / max(1, n - 1) - 0.5) * w, y + self.r.uniform(-d, d) / 2; p = FRUIT[i % 4] if i % 3 else BREAD
            for j in range(3): self.ball(0.12, (X + self.r.uniform(-.1, .1), Y + self.r.uniform(-.1, .1), z + 0.1 + 0.05 * j), paint=p, sub=1)
    def awning(self, x, y, w, z0, z1, out, paints, n=6, drop=0.22):
        """A striped awning from a wall at y, its hem scalloped."""
        for i in range(n):
            a, b = x - w / 2 + w * i / n, x - w / 2 + w * (i + 1) / n; p = paints[i % len(paints)]
            self.mesh([(a, y, z1), (b, y, z1), (b, y - out, z0), (a, y - out, z0), (a, y, z1 - 0.07), (b, y, z1 - 0.07), (b, y - out, z0 - 0.07), (a, y - out, z0 - 0.07)], [[0, 1, 2, 3], [4, 5, 6, 7], [0, 3, 7, 4], [1, 2, 6, 5], [2, 3, 7, 6]], p)
            self.mesh([(a, y - out, z0), (b, y - out, z0), (b, y - out - 0.02, z0 - drop), ((a + b) / 2, y - out - 0.02, z0 - drop * 1.7), (a, y - out - 0.02, z0 - drop)], [[0, 1, 2, 3, 4]], p); self.mesh([(a, y - out + 0.02, z0), (b, y - out + 0.02, z0), (b, y - out, z0 - drop), ((a + b) / 2, y - out, z0 - drop * 1.7), (a, y - out, z0 - drop)], [[4, 3, 2, 1, 0]], p)
    def anvil(self, x, y, s=1.0, turn=0):
        m = self.mark(); self.box((0.7, 0.55, 0.5), paint=TIMBER_D); self.box((0.42, 0.34, 0.22), (0, 0, 0.5), paint=IRON); self.box((0.95, 0.42, 0.24), (0, 0, 0.7), paint=dw.STEEL); self.tube([(0.45, 0, 0.84), (0.85, 0, 0.86)], [0.13, 0.02], dw.STEEL, n=6); self.at(m, x, y, 0, turn, s)
    def rack(self, x, y, turn=0):
        """Swords and axes in a stand."""
        m = self.mark(); self.box((1.9, 0.16, 0.14), (0, 0.1, 1.05), paint=TIMBER); self.box((1.9, 0.4, 0.14), (0, 0, 0.12), paint=TIMBER_D); [self.box((0.14, 0.3, 1.2), (q * 0.95, 0.05, 0), paint=TIMBER_D) for q in (-1, 1)]
        for i in range(4):
            X = -0.65 + i * 0.43; self.box((0.09, 0.05, 1.35), (X, -0.05, 0.22), rot=(-8, 0, 0), paint=dw.STEEL_L if i % 2 else TIMBER); 
            if i % 2: self.box((0.34, 0.07, 0.07), (X, 0.05, 0.55), rot=(-8, 0, 0), paint=GOLD)
            else: self.box((0.42, 0.06, 0.34), (X, 0.12, 1.2), rot=(-8, 0, 0), paint=dw.STEEL)
        self.at(m, x, y, 0, turn)
    def sign(self, x, y, z, paint=GOLD, turn=0):
        """An inn's hanging sign, a tankard on it."""
        m = self.mark(); self.tube([(0, 0, 0.5), (0, -0.9, 0.5)], 0.05, IRON, n=5); self.box((0.1, 0.72, 0.62), (0, -0.55, -0.25), paint=TIMBER); self.box((0.16, 0.3, 0.34), (0, -0.55, -0.12), paint=paint); self.at(m, x, y, z, turn)
    def table(self, x, y, s=1.0, seats=3):
        self.cyl(0.55 * s, 0.55 * s, 0.09, (x, y, 0.72 * s), n=10, paint=TIMBER); self.cyl(0.12, 0.1, 0.72 * s, (x, y, 0), n=6, paint=TIMBER_D); self.cyl(0.08, 0.08, 0.16, (x + 0.15, y, 0.8 * s), n=6, paint=GOLD)
        for i in range(seats): a = i * math.tau / seats + 0.6; self.cyl(0.2, 0.18, 0.42, (x + math.cos(a) * 0.95 * s, y + math.sin(a) * 0.95 * s, 0), n=8, paint=TIMBER_D)
    def pot(self, x, y, r, h, paint, leaf=None, tall=1.0):
        self.lathe([(r * 0.6, 0), (r, h * 0.55), (r * 0.8, h * 0.9), (r * 0.95, h)], (x, y, 0), 10, paint)
        if leaf: [self.ball(r * self.r.uniform(0.6, 0.85), (x + self.r.uniform(-r, r) * 0.45, y + self.r.uniform(-r, r) * 0.45, h + r * 0.45 * tall * (1 + i * 0.5)), paint=leaf, sub=1, jitter=0.08) for i in range(3)]
    def star(self, x, y, z, r, paint, n=8, deep=0.12):
        """A sunburst on a face at y."""
        self.prism([(x + math.cos(i / (2 * n) * math.tau) * r * (1 if i % 2 == 0 else 0.55), z + math.sin(i / (2 * n) * math.tau) * r * (1 if i % 2 == 0 else 0.55)) for i in range(2 * n)], y - deep, y, paint)
    def dome(self, r, at, h, paint, n=16, rows=6, over=1.0, tip=0.0, ribs=0, rib=None):
        """A dome r across its half and h high (drawn up to a point by `tip`)."""
        prof = [(r * over * math.cos(math.pi / 2 * i / rows) + 0.02, h * math.sin(math.pi / 2 * i / rows) + tip * (i / rows) ** 4) for i in range(rows + 1)]; self.lathe(prof, at, n, paint)
        for j in range(ribs): a = j / ribs * math.tau - math.pi / 2; self.tube([(at[0] + math.cos(a) * (p + 0.05), at[1] + math.sin(a) * (p + 0.05), at[2] + q) for p, q in prof], 0.09 * max(1, r / 3), rib, n=5)

def main(models, code):
    """`models`: name -> a function returning its kit."""
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; out, want = args[0], args[1:]
    for n, f in models.items():
        if not want or n in want: f(f'lm_{code}_{n}').export(out)
