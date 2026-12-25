# The haunted, ruined and forsaken landmarks of the human kingdoms, rebuilt from WoW's own pictures (Steve 2026-12-24, batch 4):
# Agamand's and Jansen's windmills, Manor Mistmantle, Cold Hearth, Tranquil Gardens' chapel, Raven Hill's cemetery and town,
# Deathknell, the Shady Rest, the Rotting Orchard, Ambermill, Alterac's ruins, Shadowfang, Karazhan, the Greymane and Thoradin's
# Walls, the Scourge's necropolis and Plaguewood's arch, the dig sites and the binding circles. On human.py's kit.
#
#   python scripts/blender/lm_fallen.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from human import *
from lm_human import curtain_tower, lookout, bastion, curtain, rubble

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
MOSSED = Roof('#5a5e4c', '#4c5040', '#3a3e32'); GREY_R = Roof('#5e5e62', '#4e4e54', '#3c3c42'); VIOLET_R = Roof('#4a4660', '#3e3a52', '#302d42'); TAN = Stone('#8c8578', '#7c766a', '#9a9284', '#a8a092', '#66625a', '#4a4842')
PALE = P('#8e9088', '#a2a49a', 0.75, 0.35, var='#7a7e78'); BARK = P('#4a4038', '#5c5046', 0.7, 0.3); CHAR = P('#2e2622', '#3e342e', 0.7, 0.35, var='#241e1c'); SNOW = Paint('#ccd6de', top='#eef3f6', dark=0.8, blotch=0.1, smooth=True)
GRAVE = P('#7c8288', '#969ca0', 0.7, 0.35, var='#6a7076'); BRICK = Stone('#8e3e2a', '#7a3424', '#a04a34', '#8c8578', '#66625a', '#4a2a22'); SAIL = P('#b8ae98', '#ccc2ac', 0.8, 0.25); WARM_GLOW = Paint('#ffb040', dark=1.0, glow=('#e08a18', 0.3)); BONE = Paint('#c8bc9c', top='#e4dac0', dark=0.65, blotch=0.2)
SLIME = Paint('#7ae030', dark=1.0, glow=('#58c020', 0.3)); SCOURGE = Stone('#3c4460', '#333a54', '#48506c', '#566080', '#2a3044', '#1e2230'); GREENST = Stone('#5e8474', '#527666', '#6a9080', '#7ca08e', '#466458', '#34493f')

class Fallen(Human):
    def tree(self, x, y, h=4.0, turn=0, paint=BARK, n=6):
        """A bare, reaching tree."""
        m = self.mark(); self.tube([(0, 0, -0.1), (0.1, 0, h * 0.25), (-0.08, 0.06, h * 0.5), (0.05, 0, h * 0.72)], [0.09 * h, 0.06 * h, 0.05 * h, 0.032 * h], paint, n=7)
        for i in range(n):
            a = i / n * math.tau + self.r.uniform(-0.3, 0.3); z = h * self.r.uniform(0.38, 0.7); L = h * self.r.uniform(0.28, 0.42); c, s = math.cos(a), math.sin(a)
            self.tube([(0, 0, z), (c * L * 0.5, s * L * 0.5, z + L * 0.35), (c * L * 0.75, s * L * 0.75, z + L * 0.95)], [0.032 * h, 0.022 * h, 0.004], paint, n=5); self.tube([(c * L * 0.45, s * L * 0.45, z + L * 0.3), (c * L * 0.95 - s * L * 0.2, s * L * 0.95 + c * L * 0.2, z + L * 0.55)], [0.018 * h, 0.003], paint, n=4)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def grave(self, x, y, s=1.0, kind=0, turn=0):
        m = self.mark(); lean = self.r.uniform(-9, 9)
        if kind == 1: self.box((0.16, 0.16, 1.1), (0, 0, 0), paint=GRAVE); self.box((0.66, 0.15, 0.17), (0, 0, 0.66), paint=GRAVE)
        elif kind == 2: self.box((0.7, 0.5, 0.35), (0, 0, 0), paint=GRAVE); self.box((0.45, 0.32, 0.9), (0, 0, 0.35), paint=GRAVE, taper=0.7); self.cyl(0.24, 0.0, 0.3, (0, 0, 1.25), n=4, paint=GRAVE)
        else: self.prism([(-0.33, -0.1), (0.33, -0.1), (0.33, 0.55), (0.2, 0.8), (0, 0.9), (-0.2, 0.8), (-0.33, 0.55)], -0.09, 0.09, GRAVE); self.box((0.82, 0.32, 0.13), (0, 0, 0), paint=self.st.foot)
        self.group(m, rot=(self.r.uniform(-7, 7), lean, turn), scale=s); self.group(m, loc=(x, y, 0))
    def graves(self, spots, turn=0):
        for i, (x, y) in enumerate(spots): self.grave(x + self.r.uniform(-0.15, 0.15), y + self.r.uniform(-0.15, 0.15), self.r.uniform(0.95, 1.25), (0, 0, 1, 0, 2)[i % 5], turn + self.r.uniform(-10, 10))
    def low_wall(self, pts, h=0.7):
        for (ax, ay), (bx, by) in zip(pts, pts[1:]): L = math.hypot(bx - ax, by - ay); self.wall((ax, ay), (bx, by), 0, h, 2, max(2, round(L / 0.8)), thick=0.45, top=self.st.foot)
    def path(self, pts, w=1.6):
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            L = math.hypot(bx - ax, by - ay); n = max(2, round(L / 0.62)); a = math.atan2(by - ay, bx - ax)
            for i in range(n):
                for j in range(3): t = (i + 0.5) / n; o = (j - 1) * w / 3 + self.r.uniform(-0.08, 0.08); self.box((0.56, w / 3 * 0.9, 0.06 + self.r.random() * 0.05), (ax + (bx - ax) * t - math.sin(a) * o, ay + (by - ay) * t + math.cos(a) * o, 0), rot=(0, 0, math.degrees(a) + self.r.uniform(-6, 6)), paint=self.st.tones[(i + j) % 3])
    def windmill(self, x, y, h=4.6, r=1.35, wood=OLDWOOD, tiles=GREY_R, turn=0, spin=20, torn=0, sail=SAIL):
        """WoW's farm windmill: a stone foot, a tapering tower of upright planks, a little shingled cap, a slatted wheel ringed twice."""
        m = self.mark(); n = 8; self.drum(r * 1.2, r * 1.12, 0, 0.8, 2, n=n)
        self.cyl(r * 1.02, r * 0.66, h - 0.8, (0, 0, 0.8), n=n, paint=wood, rot=(0, 0, 22.5))
        for i in range(n):
            a = math.tau * i / n + math.pi / 8; c, s = math.cos(a), math.sin(a); self.tube([(c * r * 1.04, s * r * 1.04, 0.75), (c * r * 0.68, s * r * 0.68, h)], 0.1, TIMBER_D, n=4)
        for z in (0.45, 0.8): R = r * (1.06 - 0.38 * z); self.cyl(R, R * 0.98, 0.16, (0, 0, h * z), n=n, paint=TIMBER_D, rot=(0, 0, 22.5))
        self.box((0.95, 0.35, 1.5), (0, -r * 0.98, 0.2), paint=TIMBER_D); self.box((0.7, 0.4, 1.3), (0, -r * 0.98, 0.2), paint=VOID); self.window(0, -r * 0.82, h * 0.52, 0.42, 0.5, glass=WARM_GLOW)
        self.hip(r * 1.7, r * 1.7, h, r * 1.05, tiles, n=n, rows=3, over=0.25, tip=0.06); q = self.mark(); R = h * 0.42
        for i in range(4 if not torn else 4):
            t = self.mark(); L = R * (1.0 if i != torn - 1 else 0.55); self.box((0.13, 0.13, L), (0, 0, 0), paint=TIMBER_D)
            if i != torn - 1:
                for j in range(5): self.box((R * (0.24 + 0.05 * j), 0.05, R * 0.115), (R * 0.06, -0.08, R * 0.32 + j * R * 0.136), rot=(0, self.r.uniform(-3, 3), 0), paint=sail) if not (torn and self.r.random() < 0.25) else None
            self.group(t, rot=(0, spin + 90 * i, 0))
        for rr in (R * 0.55, ): self.tube([(math.cos(a) * rr, -0.12, math.sin(a) * rr) for a in [i / 12 * math.tau for i in range(13)]], 0.05, TIMBER_D, n=4)
        self.cyl(0.24, 0.2, 0.4, (0, 0.1, 0), rot=(90, 0, 0), n=8, paint=IRON); self.group(q, rot=(-6, 0, 0)); self.group(q, loc=(0, -r * 0.72 - 0.42, h * 0.86)); self.box((0.2, 0.9, 0.2), (0, -r * 0.62, h * 0.85), paint=TIMBER_D); self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def cresting(self, w, z, y=0): [self.cyl(0.05, 0.0, 0.42, (-w / 2 + w * i / 9, y, z), n=4, paint=IRON) for i in range(10)]
    def put(self, f, x, y, turn=0, s=1.0): m = self.mark(); f(); self.group(m, rot=(0, 0, turn), scale=s); self.group(m, loc=(x, y, 0))
    def belfry(self, w=2.5, h=5.4, wood=PALE, tiles=GREY_R, nave=(3.4, 4.6)):
        """The plank chapel: a square bell tower bound in timber over the door, a tall shingled spire, the nave behind."""
        W, D = nave; Y = w / 2 + D / 2 - 0.2; self.house(W + 0.2, D + 0.2, 0, 0.5, 1, at=(0, Y), nw=5, nd=6, corners=False); self.box((W, D, 2.3), (0, Y, 0.1), paint=wood)
        for y in (Y - D / 6, Y + D / 6, Y + D / 2): [self.box((0.24, 0.24, 2.3), (s * W / 2, y, 0.1), paint=TIMBER_D) for s in (-1, 1)]
        for s in (-1, 1): [self.window(s * W / 2, y, 0.9, 0.5, 0.9, side=True, out=s, glass=WARM_GLOW) for y in (Y - 1.4, Y + 0.1)]
        self.pitched(W / 2, 2.35, 1.7, Y - D / 2, Y + D / 2 + 0.3, tiles, rows=5, ends=wood, sag=0.1, over=0.4)
        self.house(w + 0.15, w + 0.15, 0, 0.6, 1, nw=4, nd=4, corners=False); self.box((w, w, h), (0, 0, 0.1), paint=wood, taper=0.94); F = -w / 2
        for sx in (-1, 0, 1):
            for a in range(4): m = self.mark(); self.box((0.22 if sx else 0.14, 0.22, h), (sx * w * 0.47, F * 0.98, 0.15), rot=(-0.6, 0, 0), paint=TIMBER_D) if sx or a else None; self.group(m, rot=(0, 0, 90 * a))
        for z in (h * 0.42, h * 0.7, h): self.box((w * 1.04, w * 1.04, 0.2), (0, 0, z), paint=TIMBER_D)
        for a in range(4):
            m = self.mark(); [self.prism([(x - 0.26, h * 0.76), (x + 0.26, h * 0.76), (x + 0.26, h * 0.86), (x, h * 0.94), (x - 0.26, h * 0.86)], F - 0.03, F + 0.2, VOID) for x in (-0.55, 0.55)]; self.group(m, rot=(0, 0, 90 * a))
        self.hip(w, w, h + 0.2, h * 0.42, tiles, rows=5, over=0.5, curve=0.2); self.cyl(0.09, 0.0, 1.5, (0, 0, h * 1.42 + 0.1), n=5, paint=IRON)
        self.prism([(-0.75, 0), (0.75, 0), (0.75, 1.5), (0, 2.35), (-0.75, 1.5)], F - 0.12, F + 0.2, TIMBER_D); self.prism([(-0.52, 0.1), (0.52, 0.1), (0.52, 1.42), (0, 2.0), (-0.52, 1.42)], F - 0.18, F + 0.1, VOID); self.box((1.8, 0.7, 0.18), (0, F - 0.35, 0), paint=self.st.trim)
    def crag(self, x, y, r, h, paint, snow=0.0):
        n = 9; j = [self.r.uniform(0.86, 1.16) for _ in range(n)]; prof = ((-0.3, 1.2), (h * 0.22, 1.1), (h * 0.5, 0.98), (h * 0.76, 0.8), (h * 0.93, 0.52), (h, 0.2)); L = len(prof)
        v = [(x + math.cos((i + 0.3 * (l % 2)) / n * math.tau) * r * q * j[i], y + 0.1 * z + math.sin((i + 0.3 * (l % 2)) / n * math.tau) * r * q * j[i], z) for l, (z, q) in enumerate(prof) for i in range(n)]
        self.mesh(v, [list(range(n))[::-1], list(range((L - 1) * n, L * n))] + [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(L - 1) for i in range(n)], paint)
    def snow(self, spots):
        for x, y, z, r, k in spots: self.ball(r, (x, y, z), scale=(1.5, 1.1, k), paint=SNOW, sub=2, jitter=r * 0.06)
    def haystack(self, x, y, s=1.0, paint=P('#a07c34', '#b89244', 0.75, 0.3)): self.cyl(0.85 * s, 0.6 * s, 0.9 * s, (x, y, 0), n=9, paint=paint, jitter=0.07); self.cyl(0.8 * s, 0.12, 0.85 * s, (x, y, 0.85 * s), n=9, paint=paint, jitter=0.05)

def agamand(name, wood, tiles, wall, seed, sail=SAIL):
    """Agamand's mills: windmills in a ring at a trodden yard, the long low house with its iron cresting."""
    k = Fallen(name, seed, FIELD); k.windmill(-4.6, 1.2, 4.4, 1.3, wood, tiles, 14, 24, 1, sail); k.windmill(-0.6, 4.2, 5.2, 1.45, wood, tiles, 0, 50, 0, sail)
    k.put(lambda: (k.cottage(4.4, 3.0, 2.0, tiles, wall, sag=0.28, dormer=False, glass=PANE), k.cresting(3.8, 3.75)), 4.5, 1.6, -22);
    k.cart(2.2, -4.2, 40); k.fence([(-7.6, -1.8), (-6.2, -4.6), (-3.6, -6.0)]); k.fence([(7.4, -1.4), (6.4, -4.0)]); k.haystack(-3.6, -4.0, 0.8); k.stump(6.2, -2.0, 0.4, 0.5); return k

def mistmantle():
    """Manor Mistmantle: a lone, warped farmhouse, its shingles slipping, iron along its ridge, light in its door; rail pen, bare tree."""
    k = Fallen('lm_mistmantle', 102, FIELD); k.put(lambda: (k.cottage(6.2, 4.2, 2.3, GREY_R, PALE, rise=2.3, sag=0.42, glass=PANE), k.cresting(5.4, 4.85), k.box((0.86, 0.1, 1.5), (0, -2.32, 0.1), paint=WARM_GLOW), [k.box((0.1, 0.16, 1.1), (x, -2.2, 0.5), rot=(0, k.r.uniform(-6, 6), 0), paint=TIMBER_D) for x in (-2.7, -2.4, -1.2, 1.3, 2.6)]), 2.0, 2.4, -10)
    k.tree(-2.9, -0.4, 5.6); k.tree(6.6, 4.6, 4.4, 40); k.fence([(-7.6, 3.6), (-7.8, 0.6), (-6.4, -2.0)]); k.fence([(-4.8, -2.6), (-2.2, -2.8)]); k.fence([(-7.0, 4.6), (-3.8, 5.4)]); k.rock(0.8, (5.6, -2.4, 0), paint=ROCK); k.rock(0.5, (6.4, -1.8, 0), paint=ROCK)
    for i in range(3): k.box((3.6, 0.45, 0.16), (-5.2, 0.6 + i * 1.1, 0), rot=(0, 0, 3), paint=EARTH)
    k.path([(1.7, -0.9), (1.2, -3.0), (0.2, -5.4)], 1.4); k.put(lambda: (k.box((0.9, 0.9, 0.7), (0, 0, 0), paint=TIMBER), k.box((1.0, 1.0, 0.1), (0, 0, 0.7), rot=(0, 8, 0), paint=TIMBER_D)), 5.8, -0.4, 20); k.bush(-0.8, 1.6, 0.6); k.bush(5.6, 0.8, 0.5); return k

def coldhearth():
    """Cold Hearth Manor: a tottering cottage by a fallen windmill, its sail in the grass, a wide field of furrows, hayricks."""
    k = Fallen('lm_coldhearth', 103, FIELD); k.put(lambda: (k.cottage(4.8, 3.4, 2.1, GREY_R, PLASTER, sag=0.36, rise=1.9, dormer=False), k.cresting(4.2, 4.2)), -1.8, 3.4, 14)
    x, y = -5.8, 3.0; k.drum(1.4, 1.3, 0, 0.7, 2, n=8, at=(x, y)); k.cyl(1.15, 0.85, 4.2, (x, y, 0.7), n=8, paint=PALE); [k.cyl(1.17 - z * 0.075, 1.15 - z * 0.075, 0.12, (x, y, 0.7 + z), n=8, paint=TIMBER_D) for z in (1.0, 2.2, 3.4)]; k.hip(2.2, 2.2, 4.9, 1.6, GREY_R, at=(x, y), n=8, rows=4, over=0.35, tip=0.06)
    m = k.mark(); k.box((0.22, 0.2, 4.4), (0, 0, 0), paint=TIMBER_D); [k.box((0.9, 0.08, 0.36), (0.2, 0, 1.4 + i * 0.5), paint=PALE) for i in range(5)]; k.group(m, rot=(0, -52, 0)); k.group(m, loc=(-5.0, 0.5, 0.05))
    k.field(1.0, 8.0, -3.4, 4.2, 8, 'dead', leaf=Paint('#6e6a34', top='#96904a', dark=0.55), n=6); k.fence([(0.6, 1.2), (0.7, -1.6)]); k.haystack(-1.2, -4.4, 0.95); k.haystack(1.2, -5.0, 0.85); k.put(lambda: (k.box((2.2, 1.2, 0.9), (0, 0, 0), paint=OLDWOOD), k.box((2.4, 1.4, 0.12), (0, 0, 0.9), paint=TIMBER_D)), -4.8, -3.0, 18); k.tree(-8.2, -0.6, 4.4); return k

def tranquil():
    """Tranquil Gardens: the pale plank chapel under its spire, stones leaning in rows, bare trees about a lantern, wall and rail."""
    k = Fallen('lm_tranquil_chapel', 104, COLD); k.put(lambda: k.belfry(), 1.6, 1.2, -8)
    k.graves([(-5.6, 0.6), (-4.2, 0.9), (-2.8, 0.7), (-5.9, -1.4), (-4.4, -1.2), (-3.0, -1.5), (-5.0, 2.8), (-3.4, 3.0), (-1.7, 2.6), (4.8, -1.0), (6.1, -0.8), (5.4, 1.0), (6.8, 1.4), (4.6, -2.8), (6.0, -2.6)]); k.tree(-6.8, 3.8, 5.0); k.tree(7.4, 4.0, 4.6, 70); k.tree(-7.4, -2.6, 3.8, 20)
    k.low_wall([(-7.6, -4.0), (-4.6, -4.9), (-1.6, -5.2)]); k.fence([(2.8, -5.2), (5.6, -4.8), (7.6, -3.6)]); k.path([(1.4, -0.4), (0.8, -3.0), (0.6, -6.2)], 1.5); k.box((0.18, 0.18, 1.9), (-1.2, -4.2, 0), paint=TIMBER_D); k.box((0.7, 0.14, 0.14), (-0.95, -4.2, 1.75), paint=TIMBER_D); k.box((0.3, 0.3, 0.42), (-0.72, -4.2, 1.28), paint=WARM_GLOW); k.box((0.4, 0.4, 0.1), (-0.72, -4.2, 1.7), paint=IRON); return k

def ravenhill():
    """Raven Hill's cemetery: a cobbled road between crowded stones, a hearse in its lantern light, the crypt's low platform behind."""
    k = Fallen('lm_raven_cemetery', 105, COLD); k.path([(0, 5.0), (0.6, 0), (1.4, -4.5), (0.8, -10.0)], 2.4)
    k.house(6.4, 4.6, 0, 1.0, 2, at=(0, 7.6), nw=7, nd=5); k.box((6.8, 5.0, 0.2), (0, 7.6, 1.0), paint=k.st.trim); [k.cyl(0.36, 0.3, 2.4, (x, y, 1.2), n=8, paint=k.st.tones[2]) for x in (-2.4, 2.4) for y in (6.0, 9.2)]; k.box((2.6, 1.3, 0.9), (0, 7.8, 1.2), paint=k.st.tones[0]); k.box((2.9, 1.5, 0.22), (0, 7.8, 2.1), paint=k.st.trim); [k.box((1.0, 1.0, 0.3), (x, y, 3.6), paint=k.st.trim) for x in (-2.4, 2.4) for y in (6.0, 9.2)]; k.steps(5.3, 4, 2.4, 0.25, 0.4)
    k.graves([(x + (0.6 if j % 2 else 0), y) for j, y in enumerate((-7.4, -5.2, -3.0, -0.8, 1.4, 3.6)) for x in (-9.0, -7.2, -5.4, -3.6, 3.8, 5.6, 7.4, 9.0) if math.hypot(x, y) < 11 and not (3 < x < 7 and -4 < y < 0)])
    m = k.mark(); k.box((1.3, 2.6, 1.0), (0, 0, 0.75), paint=TIMBER_D); k.box((1.5, 2.8, 0.14), (0, 0, 1.75), paint=TIMBER); k.box((1.1, 2.2, 0.16), (0, 0, 1.89), paint=TIMBER_D); [k.window(s * 0.65, y, 1.05, 0.5, 0.45, side=True, out=s, glass=WARM_GLOW) for s in (-1, 1) for y in (-0.6, 0.6)]; [k.cyl(0.55, 0.55, 0.14, (s * 0.82 + 0.07, y, 0.55), rot=(0, 90, 0) , n=12, paint=TIMBER) for s in (-1, 1) for y in (-0.8, 0.8)]; [k.tube([(s * 0.35, -1.3, 0.8), (s * 0.35, -2.7, 0.15)], 0.07, TIMBER, n=5) for s in (-1, 1)]; k.group(m, rot=(0, 0, -28)); k.group(m, loc=(5.0, -2.2, 0))
    k.low_wall([(-9.6, -7.0), (-6.4, -9.4), (-2.6, -10.4)]); k.low_wall([(4.0, -10.2), (7.2, -9.0), (9.8, -6.6)]); k.tree(-10.0, 5.4, 5.6); k.tree(9.4, 5.6, 5.4, 60); k.tree(5.0, 9.6, 4.6, 30); k.tree(-5.6, 9.6, 4.8, 110)
    for x, y in ((-8.4, 1.9), (8.8, 2.0), (-2.6, -5.8)): k.cyl(0.42, 0.42, 0.18, (x, y, 0), n=8, paint=k.st.foot); k.cyl(0.24, 0.18, 1.1, (x, y, 0.18), n=8, paint=k.st.trim); k.cyl(0.2, 0.44, 0.45, (x, y, 1.28), n=8, paint=k.st.trim)
    return k

def deathknell():
    """Deathknell: the dark chapel and its spire, slumped cottages over the way, the iron gate and railings before them."""
    k = Fallen('lm_deathknell', 106, COLD); W = P('#6e6468', '#82777a', 0.75, 0.35, var='#5e5458'); k.put(lambda: k.belfry(2.9, 6.0, W, GREY_R, (4.0, 5.4)), -5.0, 2.6, 16)
    k.put(lambda: k.cottage(4.2, 3.1, 2.0, GREY_R, W, sag=0.4, dormer=False), 4.6, 6.0, -24); k.put(lambda: k.cottage(4.4, 3.2, 2.1, GREY_R, W, sag=0.36), 7.4, 0.8, -52); k.path([(0.6, 7.6), (0.8, 2.0), (0.2, -3.0), (0, -9.4)], 2.0)
    for s in (-1, 1): k.box((0.4, 0.4, 3.4), (s * 1.7, -6.2, 0), paint=TIMBER_D); k.cyl(0.14, 0.0, 0.7, (s * 1.7, -6.2, 3.4), n=5, paint=IRON)
    k.tube([(math.cos(t) * 1.7, -6.2, 2.7 + math.sin(t) * 0.9) for t in [math.pi * i / 8 for i in range(9)]], 0.09, IRON, n=5); k.tube([(-1.7, -6.2, 2.7), (1.7, -6.2, 2.7)], 0.08, IRON, n=5); [k.tube([(-1.4 + i * 0.4, -6.2, 2.7), (-1.4 + i * 0.4, -6.2, 2.7 + math.sqrt(max(0, 2.89 - (-1.4 + i * 0.4) ** 2)) * 0.53)], 0.05, IRON, n=4) for i in range(8)]
    for s in (-1, 1):
        pts = [(s * 1.9, -6.2), (s * 5.0, -5.8), (s * 8.4, -4.0)]
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            [k.tube([(ax, ay, z), (bx, by, z)], 0.06, IRON, n=4) for z in (0.35, 1.15)]; n = 7
            for i in range(n + 1): t = i / n; k.cyl(0.055, 0.0, 1.5, (ax + (bx - ax) * t, ay + (by - ay) * t, 0), n=4, paint=IRON) if i % n else k.box((0.24, 0.24, 1.5), (bx, by, 0), paint=TIMBER_D) if i else None
    k.graves([(-9.2, -1.8), (-7.8, -2.2), (-6.2, -2.0), (-8.6, -0.2), (-4.6, -2.6), (3.4, -2.6), (4.8, -3.0)]); k.tree(-9.6, 4.6, 5.6); k.tree(9.6, 5.0, 5.2, 50); k.tree(1.8, 9.8, 5.0, 10); k.box((0.16, 0.16, 2.2), (2.0, -1.2, 0), paint=IRON); k.box((0.32, 0.32, 0.45), (2.0, -1.2, 2.2), paint=SLIME); k.cyl(0.32, 0.0, 0.3, (2.0, -1.2, 2.65), n=4, paint=IRON); return k

def ravenvillage():
    """Raven Hill: grey houses rotting where they lean, the great boarded barn-fronted inn, a cobbled way."""
    k = Fallen('lm_raven_hill', 107, COLD); k.put(lambda: (k.barn(5.0, 5.0, GREY_R, PALE, 2.2, 2.9), k.window(-1.6, -2.55, 0.9, 0.6, 0.7), k.window(1.6, -2.55, 0.9, 0.6, 0.7)), 3.8, 3.0, -14); k.put(lambda: k.cottage(4.4, 3.2, 2.0, GREY_R, PALE, sag=0.42, dormer=False), -1.4, 5.8, 4); k.put(lambda: k.cottage(4.0, 3.0, 1.9, MOSSED, PALE, sag=0.4), -5.8, 2.2, 26)
    k.path([(-6.4, -1.6), (-2.0, -2.2), (2.6, -1.8), (7.0, -2.8)], 2.0); k.tree(0.4, 0.8, 5.0); k.tree(-8.2, -0.6, 4.4, 50); k.fence([(-7.4, -4.2), (-4.2, -5.4)]); k.fence([(3.0, -5.6), (6.6, -5.0)]); k.cart(-0.6, -4.4, 24); k.stump(6.9, -0.4, 0.4, 0.6); k.bush(-3.4, 0.4, 0.5); k.bush(1.2, 3.8, 0.6); return k

def shadyrest():
    """Shady Rest Inn: an inn burnt to its floor, charred corner frames standing at odd heights, the red brick chimney whole, and its
    stone sign-pillar by the road with the lamp still lit."""
    k = Fallen('lm_shady_rest', 108, FIELD); k.house(8.4, 5.8, 0, 0.55, 1, at=(0.4, 2.0), nw=9, nd=6, corners=False); k.box((8.1, 5.5, 0.12), (0.4, 2.0, 0.5), paint=CHAR)
    for i in range(12): k.box((0.62, 5.2, 0.08 + 0.03 * (i % 2)), (-3.2 + i * 0.66, 2.0, 0.58), paint=CHAR if i % 3 else TIMBER_D)
    for x, y, h, d in ((-3.4, -0.6, 3.1, 1), (4.2, -0.6, 3.0, -1), (-3.4, 4.6, 2.2, 1), (4.2, 4.6, 3.3, -1), (0.4, 4.6, 1.7, 1)):
        k.box((0.5, 0.5, h), (x, y, 0.5), paint=CHAR); k.box((0.46, 0.46, h * 0.7), (x + d * 1.7, y, 0.5), paint=CHAR); k.box((2.6, 0.5, 0.42), (x + d * 0.8, y, 0.5 + h * 0.62), rot=(0, d * 3, 0), paint=TIMBER_D)
        if h > 2.8: k.box((1.9, 0.5, 0.4), (x + d * 0.5, y, 0.5 + h), rot=(0, -d * 4, 0), paint=OLDWOOD); k.box((0.4, 0.4, h * 0.45), (x + d * 1.3, y, 0.5 + h * 0.62), paint=CHAR)
    k.st = BRICK; k.house(1.7, 1.2, 0.5, 4.6, 9, at=(1.6, 3.4), nw=4, nd=3, corners=False); k.box((2.4, 1.6, 0.9), (1.6, 3.3, 0.5), paint=BRICK.tones[1]); k.box((1.1, 0.3, 0.75), (1.6, 2.5, 0.62), paint=VOID); k.box((1.9, 1.4, 0.2), (1.6, 3.4, 4.6), paint=BRICK.trim); k.st = FIELD
    k.drum(0.95, 0.72, 0, 1.9, 5, n=8, at=(-4.2, -4.6)); k.hip(1.8, 1.8, 1.9, 0.9, BROWN_R, at=(-4.2, -4.6), n=8, rows=3, over=0.25, tip=0.08); k.box((1.5, 0.16, 0.16), (-5.4, -4.6, 1.5), paint=TIMBER_D); k.box((0.75, 0.12, 0.72), (-5.7, -4.6, 0.72), paint=IRON); k.box((0.55, 0.2, 0.5), (-5.7, -4.6, 0.83), paint=WARM_GLOW)
    k.tube([(2.6, -2.2, 0.15), (6.2, -3.4, 0.2)], 0.24, CHAR, n=6); k.tube([(-1.6, -2.2, 0.15), (0.6, -3.0, 0.15)], 0.2, CHAR, n=6); k.fence([(-8.0, 0.4), (-7.2, 3.4)]); k.tree(6.8, 1.0, 5.6, 0, CHAR); k.tree(-6.6, 5.4, 4.8, 60, CHAR); k.path([(-1.6, -3.8), (-3.0, -6.8)], 1.8); k.steps(-0.9, 2, 1.8, 0.27, 0.4, sides=False); return k

def orchard():
    """The Rotting Orchard: the long tumbledown house swept low at one side, its cottage, rails, and the dead trees in their rows."""
    k = Fallen('lm_rotten_farm', 109, FIELD); k.put(lambda: (k.cottage(6.0, 3.8, 2.7, MOSSED, PALE, rise=2.1, sag=0.45), k.put(lambda: k.cottage(3.0, 3.0, 1.7, MOSSED, PALE, rise=1.3, sag=0.3, chimney=False, dormer=False), -3.8, 0.1)), -0.4, 5.0, 4); k.put(lambda: k.cottage(3.4, 2.8, 1.8, MOSSED, PALE, sag=0.35, dormer=False), 6.6, 3.4, -28)
    for j, y in enumerate((0.8, -2.2, -5.0)):
        for i, x in enumerate((-7.4, -4.4, 3.8, 6.8) if j else (-7.6, 3.6)): k.tree(x + k.r.uniform(-0.3, 0.3), y, k.r.uniform(2.6, 3.4), k.r.uniform(0, 90), n=4)
    k.path([(-0.4, 2.6), (-0.2, -2.0), (0.2, -7.4)], 1.5); k.fence([(-8.8, -5.6), (-5.6, -7.6), (-2.0, -8.2)]); k.fence([(2.2, -8.2), (5.8, -7.4), (8.8, -5.4)]); k.cart(-2.2, -3.6, 80); return k

def ambermill():
    """Ambermill: the wizards' farming town under its violet haze: slate-violet cottages, two pale-sailed windmills, white rails."""
    k = Fallen('lm_ambermill', 110, GREY); G = P('#b8b0c0', '#ccc4d2', 0.8, 0.15); GS = P('#c8a84e', '#dcc06a', 0.8, 0.2)
    k.windmill(4.4, 4.6, 5.0, 1.4, PALE, VIOLET_R, -6, 38, 0, GS); k.windmill(7.2, 1.0, 4.2, 1.25, PALE, VIOLET_R, -16, 12, 0, GS); k.put(lambda: k.cottage(4.6, 3.2, 2.1, VIOLET_R, G, sag=0.1), -0.6, 5.8, 0); k.put(lambda: k.cottage(4.2, 3.1, 2.0, VIOLET_R, G, sag=0.1), -5.6, 2.4, 30)
    k.path([(-0.4, 3.0), (0.2, -1.0), (0, -7.4)], 2.0); W = P('#c8c4ba', '#dcd8ce'); k.fence([(-7.8, -2.2), (-5.4, -5.2), (-1.8, -6.6)], paint=W); k.fence([(1.8, -6.6), (5.2, -5.4), (7.8, -2.6)], paint=W); k.field(2.0, 6.4, -4.2, -0.6, 4, 'dead', leaf=Paint('#5a6a3a', top='#7c8a4a', dark=0.55), n=5)
    k.cart(-4.6, -2.0, 30); k.haystack(-6.8, -0.8, 0.7); k.cypress(-3.0, 3.4, 2.2); return k

def alterac():
    """Alterac's ruins: a keep's shell under one last shingled lookout, round towers broken off, walls in teeth, fallen beams, all in snow."""
    k = Fallen('lm_alterac_ruins', 111, TAN); k.house(4.4, 4.0, 0, 3.6, 5, at=(0.6, 4.2), nw=5, nd=5); k.box((4.8, 4.4, 0.3), (0.6, 4.2, 3.55), paint=k.st.trim); lookout(k, 0.6, 4.2, 2.6, 3.8, GREY_R, 2.0); k.round_door(2.1, 1.5, 2.3, 0, 0.6, wood=False)
    def stump(x, y, r, h, cut):
        k.drum(r * 1.1, r, 0, h, max(2, round(h / 0.6)), n=10, at=(x, y)); k.disc(r * 0.86, (x, y, h + 0.02), n=14, paint=k.st.foot)
        for i in range(10):
            if i not in cut: a = (i + 0.5) / 10 * math.tau; k.box((r * 0.4, r * 0.58, k.r.uniform(0.3, 1.5)), (x + math.cos(a) * r * 0.84, y + math.sin(a) * r * 0.84, h), rot=(0, 0, math.degrees(a)), paint=k.st.tones[i % 3])
    stump(-4.8, 0.2, 1.9, 2.6, (6, 7, 8, 9)); stump(5.6, 1.0, 1.7, 3.4, (5, 6, 7)); stump(-6.0, 5.2, 1.3, 4.6, (7, 8)); curtain(k, [(-5.6, 2.0), (-6.0, 4.0)], 2.4, True); curtain(k, [(-4.6, 5.8), (-1.6, 6.0)], 2.6, True); curtain(k, [(2.8, 5.8), (5.6, 2.8)], 2.4, True); curtain(k, [(-3.0, -1.0), (-1.4, -2.2)], 1.8, True); curtain(k, [(4.4, -0.6), (3.0, -2.4)], 1.7, True)
    for x, y, a, L in ((-1.6, -3.2, 24, 3.2), (1.8, -1.0, -50, 2.8), (3.8, -4.4, 70, 2.4)): k.box((L, 0.28, 0.28), (x, y, 0.12), rot=(4, -6, a), paint=TIMBER_D)
    m = k.mark(); k.box((2.4, 0.16, 2.0), (0, 0, 0), paint=TIMBER_D); [k.box((0.5, 0.24, 2.0), (-0.9 + i * 0.6, 0, 0), paint=OLDWOOD) for i in range(4)]; k.group(m, rot=(-58, 0, 30)); k.group(m, loc=(2.0, -3.6, 0)); rubble(k, 16, -6.0, 6.0, -5.0, 1.0); k.tree(7.6, 4.8, 5.4); k.tree(-7.6, -2.6, 4.6, 40)
    k.snow([(-7.0, 1.4, 0, 1.4, 0.35), (7.0, -1.8, 0, 1.5, 0.35), (-2.0, 1.4, 0, 1.3, 0.3), (-0.6, -5.6, 0, 1.5, 0.22), (-4.6, 0.4, 2.55, 1.0, 0.35), (5.4, 1.2, 3.35, 0.9, 0.35), (1.4, 5.4, 3.7, 1.2, 0.4), (3.4, 7.4, 0, 1.6, 0.45), (-3.4, 7.4, 0, 1.6, 0.45)]); return k

def shadowfang():
    """Shadowfang Keep: on its spur of rock, the great square tower, long halls under flat mossed roofs, round towers falling sheer to
    the foot, a timber gallery, a stone bridge out to the road."""
    k = Fallen('lm_shadowfang', 112, COLD); st = k.st; RK = Paint('#565c62', top='#7c8488', dark=0.5, blotch=0.4, var='#4a5056')
    for x, y, r, h in ((-5.6, 3.6, 4.0, 2.6), (0.4, 4.4, 5.0, 3.0), (5.6, 3.4, 3.8, 2.5), (0, 0.4, 4.2, 2.2), (-3.4, 7.4, 3.0, 3.4), (3.6, 7.4, 3.0, 3.2)): k.crag(x, y - 0.1 * h, r, h, RK)
    B = 2.0; k.house(8.6, 4.6, B, B + 3.2, 4, at=(0.2, 2.4), nw=8, nd=4); m = k.mark(); k.pitched(2.5, 0, 1.0, -4.6, 4.6, MOSSED, rows=4, over=0.4, ends=st.tones[0]); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0.2, 2.4, B + 3.2))
    k.house(4.4, 4.0, B, B + 2.6, 4, at=(-6.6, 5.0), nw=5, nd=4); m = k.mark(); k.pitched(2.1, 0, 1.0, -2.4, 2.4, MOSSED, rows=4, over=0.4, ends=st.tones[0]); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(-6.6, 5.0, B + 2.6))
    X, Y = 0.8, 6.4; k.house(3.6, 3.6, B, 10.6, 10, at=(X, Y), nw=3, nd=3); k.house(4.4, 4.4, 10.6, 11.7, 2, at=(X, Y), nw=5, nd=5); [k.box((0.3, 0.3, 0.6), (X - 1.95 + i * 0.65, Y - 2.0, 10.1), paint=st.trim) for i in range(7)]; [k.box((0.75, 0.5, 0.75), (X + sx, Y + sy, 11.7), paint=st.tones[1]) for sx, sy in [(q, s) for q in (-1.85, -0.62, 0.62, 1.85) for s in (-1.95, 1.95)] + [(s, q) for q in (-0.62, 0.62) for s in (-1.95, 1.95)]]; [k.box((0.36, 0.2, 0.95), (X + q, Y - 1.86, z), paint=LITW) for q in (-0.8, 0.8) for z in (8.4,)]
    for x, y, h, sk in ((-3.6, -0.6, 6.6, (3,)), (4.8, -0.2, 6.0, (5,)), (7.4, 4.4, 5.6, ())): k.drum(1.45, 1.2, 0, h, 7, n=8, at=(x, y)); k.corbels(1.28, h - 0.3, 10, (x, y), size=(0.24, 0.24, 0.32)); k.drum(1.38, 1.42, h, h + 0.7, 1, n=9, at=(x, y)); k.merlons(1.44, h + 0.7, 7, (x, y), h=0.6, flare=1.05, thick=0.36, skip=sk); k.box((0.3, 0.2, 0.8), (x, y - 1.32, h - 1.6), paint=LITW)
    for i in range(6): k.window(-2.0 + i * 0.95 + (0.4 if i > 2 else 0), 0.06, B + 1.7, 0.42, 0.75, glass=LITW if i in (1, 4) else VOID)
    k.round_door(0.0, 1.6, 2.3, B - 0.1, 0.6, wood=False); [k.box((0.1, 0.14, 1.9), (0.1 + i * 0.33, -0.12, B), paint=IRON) for i in range(4)]
    # (The bridge and its stair down to the road.)
    for i in range(7): k.box((2.3, 0.9, 0.35 + max(0.0, B - 0.35 - i * 0.33)), (0.6, -0.7 - i * 0.86, 0), paint=st.tones[i % 3])
    for s in (-1, 1): [k.box((0.34, 0.82, 0.65), (0.6 + s * 1.2, -0.7 - i * 0.86, 0.3 + max(0.0, B - 0.35 - i * 0.33)), paint=st.trim if i % 2 else st.tones[1]) for i in range(7)]; k.box((0.7, 0.7, 1.6), (0.6 + s * 1.3, -6.6, 0), paint=st.trim); k.box((0.34, 0.34, 0.4), (0.6 + s * 1.3, -6.6, 1.6), paint=WARM_GLOW)
    for x in (-6.4, -5.2, -4.4): k.box((0.2, 0.2, 2.4), (x - 0.6, 2.6, B), paint=TIMBER_D)
    k.box((3.4, 1.0, 0.2), (-6.0, 2.7, B + 1.3), paint=TIMBER); k.tree(-7.8, -2.4, 5.0); k.tree(8.4, -2.6, 4.6, 40); k.tree(-9.4, 1.6, 5.6, 90); return k

def karazhan():
    """Karazhan: a leaning mass of near-black stone, bands of pilasters with pointed hoods between, ledges jutting, narrow barred lights of
    sick green, the crown broken into fingers of wall, the arched door at the head of its stair."""
    S = Stone('#4a5054', '#3f4549', '#555c60', '#666d70', '#33383c', '#24282b'); k = Fallen('lm_karazhan', 113, S); GL = Paint('#50d070', dark=1.0, glow=('#30a850', 0.3)); n = 8; C = (0, 1.4)
    def tier(r0, r1, z0, h, lights=()):
        k.drum(r0, r1, z0, z0 + h, max(2, round(h / 0.75)), n=16, at=C); k.cyl(r1 * 1.16, r1 * 1.22, 0.42, (*C, z0 + h - 0.05), n=n, rot=(0, 0, 22.5), paint=S.trim); k.cyl(r1 * 1.1, r1 * 1.14, 0.3, (*C, z0 + h - 0.35), n=n, rot=(0, 0, 22.5), paint=S.foot)
        for i in range(n):
            m = k.mark(); R = (r0 + r1) / 2; k.box((0.42, 0.55, h - 0.2), (0, -r0 * 1.0, z0), rot=(-math.degrees(math.atan2(r0 - r1, h)), 0, 0), paint=S.trim); k.box((0.62, 0.7, 0.4), (0, -r0 * 1.02, z0), paint=S.foot); k.group(m, rot=(0, 0, 45 * i + 22.5)); k.group(m, loc=(*C, 0))
            m = k.mark(); w = R * 0.24; k.prism([(-w * 1.5, z0 + h * 0.6), (0, z0 + h * 0.86), (w * 1.5, z0 + h * 0.6), (w * 1.1, z0 + h * 0.58), (0, z0 + h * 0.76), (-w * 1.1, z0 + h * 0.58)], -R * 1.02 - 0.16, -R * 0.9, S.trim)
            if i in lights: k.prism([(-w * 0.5, z0 + h * 0.2), (w * 0.5, z0 + h * 0.2), (w * 0.5, z0 + h * 0.52), (0, z0 + h * 0.66), (-w * 0.5, z0 + h * 0.52)], -R * 1.02 - 0.07, -R * 0.9, GL); [k.box((0.07, 0.1, h * 0.42), (q * w * 0.22, -R * 1.02 - 0.1, z0 + h * 0.18), paint=IRON) for q in (-1, 1)]
            k.group(m, rot=(0, 0, 45 * i)); k.group(m, loc=(*C, 0))
    tier(4.7, 4.1, 0, 4.0, (1, 7)); tier(3.5, 3.1, 4.2, 3.4, (0, 2, 6)); tier(2.7, 2.4, 7.8, 3.4, (1, 7)); tier(2.15, 2.2, 11.4, 2.2, (0,))
    for i in range(n):
        a = math.radians(45 * i + 22.5); h = (2.8, 1.5, 3.4, 0.9, 2.2, 3.8, 1.2, 2.6)[i]; k.box((0.95, 1.3, h), (C[0] + math.cos(a) * 2.2, C[1] + math.sin(a) * 2.2, 13.9), rot=(0, 0, 45 * i + 22.5), paint=S.tones[i % 3], taper=0.7); k.cyl(0.26, 0.0, 1.0, (C[0] + math.cos(a) * 2.2, C[1] + math.sin(a) * 2.2, 13.85 + h), n=4, paint=S.trim)
    for s in (-1, 1): k.drum(1.35, 1.1, 0, 4.8, 7, n=9, at=(s * 5.2, 0.2)); k.ring(1.3, 4.75, 0.35, (s * 5.2, 0.2), n=9); k.cyl(1.2, 0.0, 2.8, (s * 5.2, 0.2, 5.1), n=8, paint=P('#3a3e48', '#4c515c')); curtain(k, [(s * 6.2, -0.4), (s * 8.6, -2.0)], 2.4, s > 0)
    k.box((3.4, 1.8, 3.8), (0, -3.2, 0), paint=S.tones[1]); k.prism([(-2.0, 3.6), (2.0, 3.6), (0, 5.6)], -4.2, -2.2, S.trim); k.round_door(-4.12, 1.7, 2.7, 0.7, wood=False, portal=VOID); k.steps(-4.2, 4, 2.3, 0.18, 0.4); m = k.mark(); k.prism([(0, 0.7), (0.45, 0), (0, -0.7), (-0.45, 0)], -0.1, 0.1, P('#6a4438', '#805648')); k.group(m, loc=(0, -4.24, 4.4))
    rubble(k, 12, -7.0, 7.0, -7.0, -3.4); k.tree(-7.6, -4.4, 4.8); k.tree(7.8, 3.6, 5.2, 50); k.tree(-7.8, 4.4, 5.0, 20); return k

def greatwall(name, seed, stone, gate=True, broken=False, half=11.4):
    """The Greymane's and Thoradin's walls: pilasters battered from the foot, a belt of pointed niches over a beaded course, an arched
    door of planks, the parapet standing here and torn away there."""
    k = Fallen(name, seed, stone); st = k.st; H = 5.0; W = 3.2; Y = 1.0
    def span(x0, x1, h, niche=True):
        n = max(2, round((x1 - x0) / 1.0)); k.wall((x0, Y - 1.4), (x1, Y - 1.4), 0, h, round(h / 0.62), n, thick=0.5); k.box((x1 - x0, 2.6, h), ((x0 + x1) / 2, Y, 0), paint=st.joint); k.wall((x1, Y + 1.3), (x0, Y + 1.3), 0, h, 6, n, thick=0.3, both=False)
        k.box((x1 - x0, 3.4, 0.6), ((x0 + x1) / 2, Y, 0), paint=st.foot); k.box((x1 - x0 + 0.05, 3.15, 0.14), ((x0 + x1) / 2, Y - 0.02, h - 0.02), paint=st.tones[0])
        if h > 4.6 and niche:
            for z in (3.05, 4.55): k.box((x1 - x0 + 0.1, 0.5, 0.2), ((x0 + x1) / 2, Y - 1.72, z), paint=st.trim)
            m = max(2, round((x1 - x0) / 0.85))
            for i in range(m): x = x0 + (x1 - x0) * (i + 0.5) / m; k.prism([(x - 0.28, 3.3), (x + 0.28, 3.3), (x + 0.28, 3.95), (x, 4.42), (x - 0.28, 3.95)], Y - 1.78, Y - 1.6, st.foot); k.ball(0.11, (x, Y - 2.0, 3.15), paint=st.trim, sub=1)
    def pier(x, h, w=1.1): k.box((w, 1.0, h), (x, Y - 1.95, 0), rot=(-3.2, 0, 0), paint=st.tones[2], taper=0.84); k.box((w * 1.25, 1.2, 0.7), (x, Y - 2.05, 0), paint=st.trim); k.box((w * 1.15, 0.9, 0.3), (x, Y - 1.72, h - 0.1), paint=st.trim)
    def teeth(x0, x1, z):
        n = max(1, round((x1 - x0) / 1.1)); [k.box((0.62, 0.55, 0.62), (x0 + (x1 - x0) * (i + 0.5) / n, Y - 1.35, z), paint=st.tones[i % 3]) for i in range(n)]
    if gate:
        span(-W, W, 6.4); k.box((2 * W + 0.2, 3.1, 0.3), (0, Y, 6.35), paint=st.trim); teeth(-W + 0.4, W - 0.4, 6.6); [pier(s * 2.1, 5.0, 1.0) for s in (-1, 1)]; k.round_door(Y - 1.78, 2.3, 3.0, 0, wood=False)
        for i in range(6): k.box((0.34, 0.14, 2.1 + 0.6 * math.sin((i + 0.5) / 6 * math.pi)), (-0.93 + i * 0.37, Y - 1.98, 0), paint=TIMBER if i % 2 else TIMBER_D)
        [k.box((2.2, 0.1, 0.2), (0, Y - 2.08, z), paint=IRON) for z in (0.6, 1.7)]
        for s, h in ((-1, 8.0), (1, 6.9)): k.house(1.9, 3.0, 0, h, round(h / 0.7), at=(s * (W + 0.7), Y), nw=2, nd=3, corners=False); k.mesh([(s * (W + 0.7) + a * 0.95, Y + b * 1.5, z) for a, b, z in ((-1, -1, h), (1, -1, h), (1, 1, h), (-1, 1, h), (-1, -1, h + (1.5 if s < 0 else 0.3)), (1, -1, h + (0.2 if s < 0 else 1.2)), (1, 1, h + 0.1), (-1, 1, h + 0.7))], [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], st.tones[1]); pier(s * (W + 0.7), 5.4, 1.5)
        spans = [(-half, -W - 1.6, 5.2), (W + 1.6, half, 5.2)]
    else: spans = [(-half, -3.4, 5.2), (3.6, half, 5.2)]
    for x0, x1, h in spans:
        s = 1 if x0 > 0 else -1; far = x1 if s > 0 else x0; near = x0 if s > 0 else x1; mid = near + (far - near) * (0.62 if broken else 0.8); a, b = sorted((near, mid)); span(a, b, h); teeth(a, b - 0.6 if s > 0 else b, h + 0.02) if not broken else teeth(a + 0.6, b - 1.2, h + 0.02); pier(near + s * 0.5, 4.9); pier(mid - s * 0.4, 4.4)
        for i in range(3): u = mid + (far - mid) * i / 3; v = mid + (far - mid) * (i + 1) / 3; a, b = sorted((u, v)); span(a, b, (3.6, 2.4, 1.2)[i] * (1 if not broken else 0.85), False)
    if not gate: rubble(k, 22, -3.4, 3.6, -1.6, 3.0); k.box((2.2, 1.2, 1.0), (-2.2, 0.9, -0.1), rot=(8, -14, 20), paint=st.tones[0]); k.box((1.8, 1.1, 0.9), (2.4, 0.2, -0.1), rot=(-10, 12, -24), paint=st.tones[2]); k.path([(0, 3.0), (0.2, -2.0), (0, -6.4)], 2.2)
    else: k.path([(0, -1.2), (0.2, -6.4)], 2.2)
    rubble(k, 12, -half + 1, half - 1, -4.6, -2.2); MO = Paint('#4c5c30', top='#6c7c3e', dark=0.6, blotch=0.4, smooth=True)
    for i in range(6): k.ball(0.5, ((-1) ** i * k.r.uniform(5.2, 7.4), Y + k.r.uniform(-0.6, 0.8), 5.25), scale=(1.4, 1.0, 0.3), paint=MO, sub=2, jitter=0.05)
    k.fence([(1.9, -5.6), (3.4, -4.6)]); return k

def necropolis():
    """A Scourge necropolis: the great stepped slab of blue-black stone hung in the air, spikes and skulls along its brow, slime pouring from
    it, four chains down to a lit crystal in its plinth."""
    k = Fallen('lm_necropolis_float', 114, SCOURGE); st = k.st; Z = 5.4; C = 0.6
    for i, (w, d, h, z) in enumerate(((3.0, 2.8, 0.8, Z - 1.3), (5.0, 4.6, 0.9, Z - 0.5), (8.6, 7.2, 1.7, Z + 0.4), (7.2, 5.8, 1.1, Z + 2.1), (5.2, 4.0, 1.1, Z + 3.2), (3.2, 2.4, 1.1, Z + 4.3))): k.house(w, d, z, z + h, max(1, round(h / 0.55)), at=(0, C), nw=round(w / 0.9), nd=round(d / 0.9), corners=False); k.box((w + 0.3, d + 0.3, 0.2), (0, C, z + h - 0.06), paint=st.trim)
    for sx in (-1, 1):
        for sy in (-1, 1): X, Y = sx * 4.2, C + sy * 3.5; k.box((1.5, 1.5, 3.0), (X, Y, Z - 0.9), paint=st.tones[1], taper=1.0); k.box((1.1, 1.1, 0.7), (X, Y, Z - 1.5), paint=st.foot, taper=1.35); k.box((1.8, 1.8, 0.24), (X, Y, Z + 2.1), paint=st.trim); k.tube([(X, Y, Z + 2.2), (X + sx * 0.5, Y + sy * 0.3, Z + 3.2), (X + sx * 0.6, Y + sy * 0.4, Z + 4.6)], [0.34, 0.24, 0.02], P('#8088a0', '#9aa2b8'), n=6)
    for x, y, z, h in ((-2.4, C - 1.6, Z + 4.2, 1.8), (2.4, C - 1.6, Z + 4.2, 1.8), (-1.2, C, Z + 5.3, 2.4), (1.2, C, Z + 5.3, 2.4), (0, C + 0.8, Z + 5.3, 3.2)): k.cyl(0.34, 0.0, h, (x, y, z), n=5, paint=P('#8088a0', '#9aa2b8'))
    F = C - 3.0; k.ball(0.95, (0, F, Z + 2.7), scale=(1, 0.95, 1.05), paint=BONE, sub=2); k.box((1.1, 0.8, 0.55), (0, F - 0.3, Z + 1.65), paint=BONE); [k.ball(0.27, (s * 0.38, F - 0.8, Z + 2.7), paint=VOID, sub=1) for s in (-1, 1)]; k.box((0.16, 0.2, 0.3), (0, F - 0.92, Z + 2.25), paint=VOID)
    for s in (-1, 1): X = s * 2.0; k.box((0.9, 0.5, 0.6), (X, C - 3.7, Z + 1.1), paint=VOID); k.tube([(X, C - 3.75, Z + 1.35), (X, C - 4.15, Z + 0.9), (X, C - 4.25, Z - 1.6), (X + 0.05, C - 4.25, Z - 3.6)], [0.3, 0.32, 0.22, 0.03], SLIME, n=6)
    k.house(2.6, 2.6, 0, 0.8, 2, at=(0, C), nw=3, nd=3); k.cyl(0.95, 0.95, 1.6, (0, C, 0.8), n=4, paint=SLIME, rot=(0, 0, 45)); k.cyl(1.25, 0.0, 1.3, (0, C, 2.4), n=4, paint=st.trim, rot=(0, 0, 45)); k.tube([(0, C, 3.7), (0.12, C, 4.0), (-0.1, C, 4.2)], [0.1, 0.07, 0.05], Paint('#d070f0', dark=1.0, glow=('#9030c0', 0.3)), n=5)
    for sx in (-1, 1):
        for sy in (-1, 1):
            a, b = Vector((sx * 4.2, C + sy * 3.5, Z - 1.4)), Vector((sx * 0.7, C + sy * 0.7, 2.5)); n = 11
            for i in range(n): t = (i + 0.5) / n; p = a.lerp(b, t); p.z -= math.sin(t * math.pi) * 0.9; k.box((0.42, 0.13, 0.26) if i % 2 else (0.42, 0.26, 0.13), p, rot=(0, 28 * sx, math.degrees(math.atan2(sy * 2.8, sx * 3.5))), paint=IRON)
    for i in range(7): a = math.radians(200 + i * 26); k.tube([(math.cos(a) * 4.4, C + math.sin(a) * 4.4, -0.1), (math.cos(a) * 4.5, C + math.sin(a) * 4.5, 0.8), (math.cos(a) * 4.0, C + math.sin(a) * 4.0, 1.7)], [0.24, 0.18, 0.01], BONE, n=5) if i != 3 else None
    k.disc(2.6, (0, C - 0.2, 0.06), n=14, paint=P('#3a4a2a', '#46582e')); return k

def plaguearch():
    """Plaguewood's arch: a city gate of old gold stone, one shoulder broken high, a door-shaped arch, roots and rot climbing it, the
    Scourge's black banners from skull-topped poles, plague lamps."""
    k = Fallen('lm_plague_arch', 115, Stone('#8a7c50', '#7a6d46', '#988a5c', '#a8996a', '#5f5538', '#443c28')); st = k.st
    for s in (-1, 1): k.house(3.0, 2.8, 0, 5.4, 6, at=(s * 3.3, 0.8), nw=3, nd=3); k.box((3.5, 3.3, 0.7), (s * 3.3, 0.8, 0), paint=st.foot); k.box((3.4, 3.2, 0.35), (s * 3.3, 0.8, 5.3), paint=st.trim); k.box((3.0, 2.8, 0.9 if s < 0 else 1.9), (s * 3.3, 0.8, 5.6), paint=st.tones[0 if s < 0 else 1], taper=1.05); k.box((3.5, 3.2, 0.3), (s * 3.3, 0.8, 6.4 if s < 0 else 7.4), paint=st.trim)
    k.house(4.0, 2.4, 3.4, 5.6, 3, at=(0, 0.8), nw=4, nd=3, corners=False); k.box((4.2, 2.7, 0.3), (0, 0.8, 5.5), paint=st.trim); [k.box((0.5, 0.3, 0.6), (-1.5 + i * 0.75, -0.5, 4.6), paint=st.trim) for i in range(5)]
    arc = [(math.cos(t) * 1.45, 2.2 + math.sin(t) * 1.6) for t in [math.pi * i / 10 for i in range(11)]]
    for (ax, az), (bx, bz) in zip(arc, arc[1:]): x, z = (ax + bx) / 2, (az + bz) / 2; m = k.mark(); k.box((0.62, 2.7, 0.56), (0, 0, -0.28), paint=st.trim); k.group(m, rot=(0, 90 - math.degrees(math.atan2(bz - az, bx - ax)) + 90, 0)); k.group(m, loc=(x * 1.12, 0.75, 2.2 + (z - 2.2) * 1.12))
    [k.box((0.55, 2.8, 2.3), (s * 1.62, 0.75, 0), paint=st.trim) for s in (-1, 1)]
    ROOT = P('#6a3a24', '#80492e', 0.65, 0.3)
    for s in (-1, 1):
        k.tube([(s * 5.4, -1.6, 0), (s * 4.6, -0.95, 0.8), (s * 4.9, -0.75, 2.4), (s * 4.1, -0.75, 3.8), (s * 4.4, -0.75, 5.2)], [0.34, 0.26, 0.2, 0.14, 0.03], ROOT, n=6); k.tube([(s * 2.2, -1.9, 0), (s * 2.5, -0.9, 0.9), (s * 2.1, -0.72, 2.6), (s * 2.7, -0.75, 4.2)], [0.26, 0.2, 0.14, 0.02], ROOT, n=6)
        k.box((0.14, 0.14, 5.6), (s * 3.5, -1.3, 0), paint=TIMBER_D); k.box((1.6, 0.14, 0.14), (s * 3.5, -1.3, 4.2), paint=TIMBER_D); k.prism([(s * 3.5 - 0.7, 4.2), (s * 3.5 + 0.7, 4.2), (s * 3.5 + 0.7, 2.0), (s * 3.5 + 0.25, 2.35), (s * 3.5, 1.8), (s * 3.5 - 0.3, 2.3), (s * 3.5 - 0.7, 1.9)][::-1], -1.42, -1.34, P('#23232f', '#30303f', 0.8, 0.25)); k.ball(0.28, (s * 3.5, -1.48, 3.3), scale=(1, 0.3, 1.1), paint=BONE, sub=1); k.ball(0.36, (s * 3.5, -1.35, 4.75), paint=BONE, sub=2); k.box((0.36, 0.3, 0.2), (s * 3.5, -1.45, 4.4), paint=BONE); [k.ball(0.1, (s * 3.5 + q * 0.14, -1.66, 4.78), paint=VOID, sub=1) for q in (-1, 1)]; [k.tube([(s * 3.5, -1.3, 4.5), (s * 3.5 + q * 0.7, -1.3, 4.8), (s * 3.5 + q * 0.85, -1.3, 5.5)], [0.1, 0.08, 0.01], BONE, n=4) for q in (-1, 1)]
        k.box((0.12, 0.12, 1.4), (s * 1.8, -1.9, 0), paint=IRON); k.ball(0.24, (s * 1.8, -1.9, 1.6), paint=SLIME, sub=2); k.wall((s * 5.0, 0.8), (s * 8.4, 1.6), 0, 2.4 if s > 0 else 1.7, 4, 4, thick=1.2, top=st.trim)
    k.path([(0, 2.6), (0, -5.6)], 2.4); rubble(k, 12, -7, 7, -3.6, -1.8)
    for x, y, h in ((-6.2, -2.8, 1.8), (6.6, -2.2, 2.4), (5.4, -3.8, 1.2), (-7.2, 3.6, 2.8)): k.cyl(0.28 * h ** 0.5, 0.2 * h ** 0.5, h, (x, y, 0), n=8, paint=P('#a89a80', '#beb094')); k.cyl(0.6 * h ** 0.6, 0.15, 0.55 * h ** 0.5, (x, y, h - 0.1), n=10, paint=P('#9a5a2a', '#b87238', 0.7, 0.35)); k.cyl(0.42 * h ** 0.6, 0.6 * h ** 0.6, 0.14, (x, y, h - 0.22), n=10, paint=P('#c8a878', '#d8ba8c'))
    return k

def ironband():
    """Ironband's excavation: two fluted columns of sea-green stone under a wide arched lintel, carved blocks half out of the earth, the
    diggers' ladders and scaffolds up their spoil."""
    k = Fallen('lm_ironband_dig', 116, GREENST); st = k.st; SOIL = Paint('#7a6240', top='#8e8a4c', dark=0.55, blotch=0.4, var='#6a5436'); RW = P('#8a4c2a', '#a4603a', 0.75, 0.3)
    def col(x, y, h, r=0.72, cap=True):
        k.cyl(r * 1.25, r * 1.1, 0.4, (x, y, 0), n=12, paint=st.trim); k.cyl(r, r * 0.84, h - 0.4, (x, y, 0.4), n=12, paint=st.tones[0])
        for i in range(12): a = i / 12 * math.tau; k.tube([(x + math.cos(a) * r * 1.0, y + math.sin(a) * r * 1.0, 0.4), (x + math.cos(a) * r * 0.85, y + math.sin(a) * r * 0.85, h)], 0.1, st.trim if i % 2 else st.tones[2], n=4)
        k.cyl(r * 1.08, r * 1.08, 0.2, (x, y, h * 0.42), n=12, paint=st.trim)
        if cap: k.cyl(r * 0.9, r * 1.35, 0.5, (x, y, h), n=12, paint=st.trim); k.box((r * 3.0, r * 3.0, 0.5), (x, y, h + 0.5), paint=st.tones[2]); k.box((r * 3.3, r * 3.3, 0.18), (x, y, h + 1.0), paint=st.trim)
    col(-2.3, 0.2, 4.6); col(2.3, 0.2, 4.6); a = [(math.cos(t) * 1.75, 4.2 + math.sin(t) * 0.95) for t in [math.pi * i / 10 for i in range(11)]]; k.prism([(1.9, 4.2), (1.9, 5.7), (-1.9, 5.7), (-1.9, 4.2)] + a[::-1], -0.3, 0.7, st.tones[1]); [k.box((0.2, 1.2, 0.4), (-1.6 + i * 0.53, 0.2, 5.25), paint=st.trim) for i in range(7)]; k.box((4.2, 1.3, 0.2), (0, 0.2, 5.7), paint=st.trim)
    for x, y, r, h in ((-6.4, 4.0, 2.7, 2.6), (-2.6, 6.2, 3.0, 3.2), (2.6, 6.4, 3.0, 2.8), (6.6, 3.8, 2.8, 3.0)): k.crag(x, y, r, h, SOIL)
    for x, y, w, h, t in ((-6.8, 1.0, 1.4, 2.8, 8), (-5.0, 2.6, 1.6, 3.4, -4), (0, 4.4, 1.8, 3.2, 0), (5.2, 3.0, 1.5, 3.4, 10), (7.4, 1.0, 1.3, 2.4, -12), (-7.4, -2.0, 1.0, 0.8, 20)): k.put(lambda: (k.box((w, 0.9, h), (0, 0, -0.1), paint=st.tones[k.r.randrange(3)]), k.box((w * 1.08, 1.0, 0.22), (0, 0, h - 0.3), paint=st.trim), k.box((w * 0.55, 0.1, 0.5), (0, -0.48, h * 0.5), paint=st.foot), k.box((w * 0.28, 0.14, 0.24), (0, -0.5, h * 0.5 + 0.13), paint=st.trim)), x, y, t)
    col(1.0, 3.0, 2.0, 0.55, False); k.put(lambda: k.cyl(0.62, 0.62, 2.4, (0, 0, 0), n=12, paint=st.tones[2]), 0, 0); m = k.mark(); k.cyl(0.6, 0.55, 2.6, (0, 0, 0), rot=(0, 90, 24), n=12, paint=st.tones[2]); k.group(m, loc=(-6.0, -3.6, 0.5))
    for x, y, t in ((-3.6, 3.2, 14), (4.0, 2.4, -12), (-6.0, 2.2, 6)): m = k.mark(); [k.box((0.18, 0.18, 3.0), (s * 0.55, 0, 0), paint=RW) for s in (-1, 1)]; [k.box((1.5, 0.16, 0.24), (0, -0.05, 0.4 + i * 0.6), rot=(0, k.r.uniform(-7, 7), 0), paint=RW) for i in range(5)]; k.group(m, rot=(-14, 0, t)); k.group(m, loc=(x, y, 0))
    k.cart(4.6, -3.4, 60); k.put(lambda: (k.box((0.9, 0.9, 0.8), (0, 0, 0), paint=TIMBER), k.box((1.0, 1.0, 0.1), (0, 0, 0.8), paint=TIMBER_D)), -4.4, -2.0, 14); k.fence([(2.6, -5.6), (5.4, -5.4)]); return k

def whelgar():
    """Whelgar's excavation: tan foundations coming out of the turf, a dig's plank walk on trestles, red scaffold towers against the cliff, a
    raptor's bones laid bare."""
    k = Fallen('lm_whelgar_dig', 117, Stone('#b08c5c', '#9c7a4e', '#c09c6a', '#ccaa7a', '#80633e', '#5c4830')); st = k.st; RW = P('#8a4430', '#a2553c', 0.75, 0.3); RK = Paint('#7c7262', top='#94907a', dark=0.5, blotch=0.4, var='#6c6454'); SOIL = Paint('#6e5a40', top='#7e6a4a', dark=0.7, blotch=0.35)
    for x, y, r, h in ((-6.0, 4.8, 3.0, 4.4), (-1.8, 6.4, 3.4, 5.8), (2.8, 6.2, 3.3, 5.0), (6.6, 4.4, 2.8, 3.8)): k.crag(x, y, r, h, RK)
    for x, y, h in ((-4.8, 2.0, 3.6), (-1.0, 2.9, 5.0), (3.4, 2.8, 4.2)):
        for sx in (-1, 1):
            for sy in (-1, 1): k.box((0.15, 0.15, h), (x + sx * 0.7, y + sy * 0.6, 0), paint=RW)
        for i in range(int(h / 0.95)): z = 0.6 + i * 0.95; k.box((1.7, 1.4, 0.1), (x, y, z), paint=RW if i % 2 else PLANK); k.box((0.1, 0.12, 1.5), (x, y - 0.66, z - 0.35), rot=(0, 52 * (-1) ** i, 0), paint=RW)
    for x, y, w, d, h in ((-3.4, -2.2, 3.2, 0.7, 0.6), (-4.7, -1.2, 0.7, 2.4, 0.9), (-2.0, -1.0, 0.7, 1.8, 0.5), (2.6, -2.6, 2.4, 0.7, 0.7), (3.6, -1.6, 0.7, 2.2, 0.5), (1.4, -3.4, 0.9, 0.9, 1.1)): k.box((w, d, h), (x, y, 0), paint=st.tones[k.r.randrange(3)]); k.box((w * 0.8, d * 1.1, 0.14), (x, y, h), paint=st.trim)
    k.cyl(0.55, 0.5, 1.2, (-0.6, -3.0, 0), n=10, paint=st.tones[2]); k.cyl(0.66, 0.66, 0.2, (-0.6, -3.0, 1.2), n=10, paint=st.trim)
    for i in range(9): k.box((0.62, 1.1, 0.1), (-1.6 + i * 0.66, 0.4 + i * 0.06, 1.15), rot=(0, 0, k.r.uniform(-5, 5)), paint=PLANK if i % 2 else RW)
    for x in (-1.6, 1.0, 3.6): [k.box((0.14, 0.14, 1.2), (x, 0.4 + s * 0.45, 0), paint=TIMBER_D) for s in (-1, 1)]
    # (The raptor.)
    m = k.mark(); sp = [(-2.2, 0, 0.5), (-1.2, 0, 0.9), (-0.2, 0, 1.3), (0.8, 0, 1.4), (1.4, 0, 1.9), (1.7, 0, 2.3)]; k.tube(sp, [0.04, 0.1, 0.13, 0.13, 0.1, 0.1], BONE, n=6); [k.tube([(x, 0, 1.35), (x + 0.05, s * 0.42, 1.0), (x + 0.12, s * 0.2, 0.62)], [0.06, 0.055, 0.02], BONE, n=4) for x in (0, 0.25, 0.5, 0.75) for s in (-1, 1)]; k.mesh([(1.5, -0.24, 2.2), (1.5, 0.24, 2.2), (1.6, 0.2, 2.65), (1.6, -0.2, 2.65), (2.6, -0.1, 2.1), (2.6, 0.1, 2.1), (2.55, 0.08, 2.35), (2.55, -0.08, 2.35)], [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], BONE); k.box((0.95, 0.24, 0.1), (2.0, 0, 1.92), rot=(0, 14, 0), paint=BONE)
    for s in (-1, 1): k.tube([(-0.2, s * 0.2, 1.25), (0.2, s * 0.35, 0.75), (-0.2, s * 0.35, 0.35), (0.15, s * 0.38, 0.05)], [0.1, 0.08, 0.06, 0.05], BONE, n=5); k.tube([(1.0, s * 0.2, 1.3), (1.25, s * 0.28, 0.9), (1.5, s * 0.25, 1.0)], [0.05, 0.04, 0.02], BONE, n=4)
    k.group(m, rot=(0, 0, 196), scale=1.25); k.group(m, loc=(-3.6, -5.0, 0)); k.put(lambda: (k.box((0.9, 0.9, 0.8), (0, 0, 0), paint=TIMBER), k.box((1.0, 1.0, 0.1), (0, 0, 0.8), paint=TIMBER_D)), 5.6, -2.0, 14); k.cart(5.4, -4.6, 50); k.haystack(6.8, 0.6, 0.6, SOIL); return k

def binding():
    """Arathi's circles of binding: leaning grey trilithons in a ring, moss thick on their lintels, small outliers, shards of green crystal."""
    k = Fallen('lm_binding_circle', 118, GREY); S = Paint('#7a7c7c', top='#9a9c98', dark=0.55, blotch=0.4, var='#6a6c6e'); MO = Paint('#5e6e2c', top='#86943c', dark=0.6, blotch=0.4, smooth=True); CR = Paint('#40d8b0', dark=1.0, glow=('#20a080', 0.3));
    for i, (a, h, lean, lint) in enumerate(((78, 3.9, 0, True), (142, 3.5, 5, True), (205, 3.2, -9, False), (22, 3.4, 4, True), (-38, 3.4, 12, False))):
        R = 4.3; m = k.mark()
        for s in (-1, 1) if lint else (-0.4,): k.box((0.95, 0.8, h), (s * 0.95, 0, -0.1), rot=(0, -s * 3 + k.r.uniform(-2, 2), 0), paint=S, taper=0.74, jitter=0.1); k.box((1.15, 1.0, 0.4), (s * 0.95, 0, -0.1), paint=S, jitter=0.1)
        if lint: k.box((3.1, 0.95, 0.6), (0, 0, h - 0.15), rot=(0, k.r.uniform(-3, 3), 0), paint=S, jitter=0.09); k.ball(0.6, (0.1, 0, h + 0.42), scale=(2.3, 0.85, 0.32), paint=MO, sub=2, jitter=0.05)
        else: k.ball(0.45, (-0.35, 0, h - 0.18), scale=(1.1, 0.9, 0.4), paint=MO, sub=2, jitter=0.04)
        k.group(m, rot=(lean, 0, a - 90)); k.group(m, loc=(math.cos(math.radians(a)) * R, math.sin(math.radians(a)) * R, 0))
    for x, y, h, t in ((-6.4, 1.8, 1.4, 16), (6.6, -1.4, 1.6, -12), (2.0, -5.8, 1.8, 14), (-3.4, -5.6, 1.0, -8), (0.2, 6.6, 1.5, 6)): k.box((0.62, 0.5, h), (x, y, -0.1), rot=(5, t, 20), paint=S, taper=0.66, jitter=0.07)
    for x, y in ((-6.2, 3.4), (5.6, 2.8), (-1.6, -5.6), (6.2, 0.2)):
        for i in range(4): k.cyl(0.16, 0.0, k.r.uniform(0.5, 0.95), (x + k.r.uniform(-0.25, 0.25), y + k.r.uniform(-0.25, 0.25), -0.05), rot=(k.r.uniform(-30, 30), k.r.uniform(-30, 30), 0), n=5, paint=CR)
    k.rock(0.4, (0.2, 0.3, 0), paint=ROCK); return k

LITW = Paint('#e8b048', dark=1.0, glow=('#c88420', 0.3)); FIELD = Stone('#7a6a5c', '#695c52', '#8a7a6a', '#a09a90', '#5c544c', '#40382f')
ALL = { 'agamand': lambda: agamand('lm_agamand_mill', P('#6e6660', '#827a72', 0.75, 0.35, var='#5e5650'), GREY_R, PALE, 100), 'jansen': lambda: agamand('lm_jansen_mill', OLDWOOD, THATCH_R, PLASTER, 101),
    'mistmantle': mistmantle, 'coldhearth': coldhearth, 'tranquil': tranquil, 'ravenhill': ravenhill, 'deathknell': deathknell, 'ravenvillage': ravenvillage, 'shadyrest': shadyrest, 'orchard': orchard, 'ambermill': ambermill, 'alterac': alterac,
    'shadowfang': shadowfang, 'karazhan': karazhan, 'greymane': lambda: greatwall('lm_greymane_gate', 119, TAN, True), 'thoradin': lambda: greatwall('lm_thoradin_wall', 120, Stone('#807e78', '#716f6a', '#8e8c86', '#9c9a92', '#5e5c58', '#44433f'), False, True),
    'necropolis': necropolis, 'plaguearch': plaguearch, 'ironband': ironband, 'whelgar': whelgar, 'binding': binding }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
