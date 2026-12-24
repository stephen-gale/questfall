# The wild places and camps, rebuilt from WoW's own pictures (Steve 2026-12-24, batch 5): the quilboars' thorns (the Barrens,
# Razorfen), harpies' hanging nests, the raptors' woven den, a silithid hive, the Twilight camp, Golakka's geyser, Jerod's Landing,
# Kurzen's camp, a pirate ship at its dock, the Shimmering Flats' race, Jaedenar, Dreadmist Peak and Jadefire Run's red columns.
# On human.py's kit, with the hordes', elves' and haunted places' own pieces; lm_wild2.py has the rest.
#
#   python scripts/blender/lm_wild.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from human import *
import lm_horde, lm_elven, lm_fallen
from lm_horde import HIDE, HIDE_D, HIDE_L, GREYHIDE, TUSK, BAND, POST, LASH, RED, FIRE, FIRE_Y, BONE, MOSS, SNOW, STEEL
from mathutils import Vector

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
VINE = Paint('#4a4630', top='#6e6a48', dark=0.55, blotch=0.4, var='#3e3a2a', smooth=True); THORN = P('#1f1c1a', '#38322c'); STICK = P('#6a5038', '#866848', 0.62, 0.35, var='#553e2a'); STICK_D = P('#4c3826', '#604a32', 0.6, 0.3)
REDROCK = Paint('#74422c', top='#94603e', dark=0.6, blotch=0.35, var='#643824'); EGG = P('#c8b898', '#e0d4b6', 0.8, 0.2); EGG_R = P('#7a2c24', '#96403a'); TWIG = P('#211a18', '#352a26', 0.7, 0.3); BRIAR = P('#3e322c', '#54463c', 0.7, 0.3); HEART = Paint('#8a1a14', dark=1.0, glow=('#c02a1c', 0.22))
HUSK = Paint('#8a5a34', top='#b07a48', dark=0.5, blotch=0.3, var='#744628', smooth=True); JOINT = P('#5e3820', '#7a4c2c'); RESIN = Paint('#3c1e38', top='#562a4c', dark=0.6, blotch=0.4, smooth=True); POD = Paint('#8a5430', top='#a87444', dark=0.6, blotch=0.15, smooth=True); PODP = Paint('#643050', top='#80486a', dark=0.6, blotch=0.2, smooth=True); CRUST = Paint('#6a5228', top='#8a7038', dark=0.65, blotch=0.45, smooth=True)
IVORY = Paint('#c0b4a4', top='#e2dace', dark=0.65, blotch=0.2); REDHIDE = P('#8a2a1c', '#a83c28', 0.75, 0.3, var='#742016'); WINDSTONE = P('#5e2420', '#7e3830', 0.6, 0.3, var='#4a1a1a'); SOIL = Paint('#6a4c34', top='#86644a', dark=0.7, blotch=0.35)
MINERAL = Paint('#66746a', top='#8c9a8a', dark=0.5, blotch=0.4, var='#566458', smooth=True); POOL = Paint('#5a8a70', top='#689a7e', dark=1.0, blotch=0.1); REDPLANK = P('#6e3624', '#8a4a30', 0.75, 0.3, var='#5a2a1c'); ROPE = P('#a08c64', '#baa67c', 0.75, 0.2)
MOSS_R = Roof('#5c5e48', '#4c4e3a', '#3c3e2e'); BLACKSAIL = P('#26222a', '#383240', 0.85, 0.15); REDSAIL = P('#b42a1c', '#cc3c28', 0.85, 0.12); HULL = P('#4a3220', '#5e422c', 0.65, 0.35, var='#3c281a'); HULL_D = P('#26242c', '#35323c', 0.7, 0.2); GILT = P('#a87a34', '#c69646', 0.72, 0.25)
CHALK = P('#d8d4c8', '#ece8dc', 0.85, 0.08); INK = P('#1c1c20', '#2a2a30'); GOBGREEN = Roof('#3c7a54', '#316646', '#a08040'); ORANGE = P('#b86420', '#d88030', 0.75, 0.2)
DEEPRED = Stone('#6a3024', '#5a281e', '#7a3c2c', '#8a4a36', '#4a2018', '#381812'); GREENPOOL = Paint('#4c9a1c', dark=1.0, glow=('#3c9a10', 0.16)); SHROOM = Paint('#7c7430', top='#a89c48', dark=0.6, blotch=0.3, smooth=True); STEMP = P('#b0a888', '#c8c0a0')
BARROW = Stone('#6e7a70', '#606c64', '#7c887c', '#8a9688', '#505c54', '#3a4440'); ROOT = Paint('#4c4230', top='#6a6040', dark=0.55, blotch=0.4, var='#3e3828', smooth=True); HILL = Paint('#3e4c28', top='#5a6c38', dark=0.6, blotch=0.4, smooth=True)

def spline(pts, n=5):
    """The points of a smooth line through `pts`."""
    p = [Vector(q) for q in pts]; p = [p[0] * 2 - p[1]] + p + [p[-1] * 2 - p[-2]]; o = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n): t = i / n; o.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return o + [p[-2]]

class Wild(lm_horde.Horde, lm_elven.Elven, lm_fallen.Fallen):
    def spike(self, at, way, L, r, paint=THORN):
        at, way = Vector(at), Vector(way).normalized(); self.tube([at - way * r * 0.5, at + way * L * 0.5, at + way * L], [r, r * 0.5, 0.01], paint, n=6)
    def vine(self, pts, r0, r1=None, every=1.5, spike=0.8, paint=VINE, n=8, tip=False):
        """A thorn vine as thick as a trunk, black spikes standing out of it all along."""
        q = spline(pts); r1 = r0 if r1 is None else r1; N = len(q); R = [r0 + (r1 - r0) * i / (N - 1) for i in range(N)]; self.tube(q, R, paint, n=n); run = every * 0.6; side = 1
        for i in range(1, N - 1):
            d = q[i] - q[i - 1]; run += d.length
            if run < every: continue
            run = 0; d.normalize(); out = d.cross(Vector((0, 1, 0))); out = out if out.length > 0.2 else d.cross(Vector((1, 0, 0))); out.normalize(); side = -side
            w = (out * (1 if out.z > 0 or abs(out.z) < 0.35 and side > 0 else -1) + Vector((0, -0.5 * (side > 0), 0)) + d * 0.35).normalized(); self.spike(q[i] + w * R[i] * 0.8, w, spike * self.r.uniform(0.8, 1.2), R[i] * 0.42)
        if tip: self.spike(q[-1], q[-1] - q[-3], spike * 1.5, R[-1] * 0.9)
    def curl(self, x, y, h, r, s=1, turns=1.35, big=1.1):
        """A shoot curled over at its head like a fern's."""
        pts = [(x, y, 0), (x - s * 0.25, y, h * 0.35), (x, y, h * 0.7)]; cx, cz = x + s * big, h * 0.78
        for i in range(1, 11): a = math.pi - i / 10 * turns * math.tau * 0.98; q = big * (1 - 0.066 * i); pts.append((cx + s * math.cos(a) * q, y - 0.03 * i, cz + math.sin(a) * q))
        self.vine(pts, r, r * 0.34, every=1.5, spike=0.55)
    def nestmound(self, x, y, r, eggs=0, paint=STICK):
        for z, q in ((0.05, 1.0), (0.24, 1.04), (0.42, 0.9)):
            for i in range(9): a = (i + z * 3) / 9 * math.tau; b = a + 1.0; self.tube([(x + math.cos(a) * r * q, y + math.sin(a) * r * q, z), (x + math.cos(b) * r * q, y + math.sin(b) * r * q, z + 0.14)], [0.12, 0.07], paint, n=5)
        self.cyl(r * 0.95, r * 0.7, 0.3, (x, y, 0), n=10, paint=STICK_D)
        for i in range(eggs): a = i * 2.4 + 0.4; self.ball(0.26, (x + math.cos(a) * r * 0.42, y + math.sin(a) * r * 0.42, 0.48), scale=(0.85, 0.85, 1.2), paint=EGG, sub=2)
    def boulders(self, spots, paint):
        for x, y, z, r, k in spots: self.rock(r, (x, y, z), scale=(1, 1, k), paint=paint, sub=2, rough=0.35)
    def cave(self, x, y, w, h, paint, deep=1.6, ring=0.6):
        """A dark way in ringed with boulders."""
        arc = [(-w, 0), (-w * 0.95, h * 0.55), (-w * 0.55, h * 0.92), (0, h), (w * 0.55, h * 0.92), (w * 0.95, h * 0.55), (w, 0)]; m = self.mark(); self.prism(arc, 0, deep, VOID); self.group(m, loc=(x, y, 0))
        for i in range(9): t = i / 8 * math.pi; self.rock(ring * self.r.uniform(0.85, 1.25), (x - math.cos(t) * (w + ring * 0.45), y + 0.1, math.sin(t) * (h + ring * 0.3)), scale=(1, 0.9, 0.95), paint=paint, sub=1, rough=0.35)
    def crate(self, x, y, s=0.8, turn=0, wood=OLDWOOD):
        m = self.mark(); self.box((s, s, s), (0, 0, 0), paint=wood)
        for q in (-1, 1):
            for z in (0, s * 0.86): self.box((s * 1.06, 0.1, s * 0.14), (0, q * s * 0.5, z), paint=TIMBER_D); self.box((0.1, s * 1.06, s * 0.14), (q * s * 0.5, 0, z), paint=TIMBER_D)
            self.box((0.1 * s, 0.1, s), (q * s * 0.47, -s * 0.5, 0), paint=TIMBER_D)
        self.box((0.1 * s, 0.08, s * 1.15), (-s * 0.4, -s * 0.51, 0.06), rot=(0, 43, 0), paint=TIMBER_D); self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def barrel(self, x, y, s=0.45, z=0): self.cyl(s * 0.8, s, s * 0.95, (x, y, z), n=10, paint=TIMBER); self.cyl(s, s * 0.8, s * 0.95, (x, y, z + s * 0.95), n=10, paint=TIMBER); [self.cyl(s * 0.98, s * 0.98, 0.09, (x, y, z + q * s), n=10, paint=IRON) for q in (0.4, 1.4)]; self.disc(s * 0.7, (x, y, z + s * 1.91), n=10, paint=PLANK)
    def shroom(self, x, y, h, r, cap=SHROOM, stem=STEMP, tiers=0, lean=0.0):
        self.tube([(x, y, 0), (x + lean * 0.4, y, h * 0.5), (x + lean, y, h)], [r * 0.34, r * 0.24, r * 0.26], stem, n=9)
        for i in range(tiers): z = h * (0.34 + 0.24 * i); self.cyl(r * 0.5, r * 0.34, h * 0.12, (x + lean * z / h, y, z), n=12, paint=cap)
        m = self.mark(); self.cyl(r * 0.95, r, h * 0.07 + 0.05, (0, 0, -0.05), n=14, paint=stem); self.cyl(r, r * 0.8, r * 0.2, (0, 0, h * 0.07), n=14, paint=cap); self.cyl(r * 0.8, r * 0.3, r * 0.2, (0, 0, h * 0.07 + r * 0.2), n=14, paint=cap); self.group(m, loc=(x + lean, y, h * 0.96))
    def bonfire(self, x, y, s=1.0):
        """A tall pyre of leaning trunks."""
        self.cyl(1.25 * s, 0.9 * s, 0.28, (x, y, 0), n=11, paint=P('#2a221e', '#3a302a'), jitter=0.08)
        for i in range(9): a = i / 9 * math.tau; q = self.r.uniform(2.3, 3.2) * s; self.tube([(x + math.cos(a) * 0.95 * s, y + math.sin(a) * 0.95 * s, 0), (x - math.cos(a) * 0.1 * s, y - math.sin(a) * 0.1 * s, q)], [0.13 * s, 0.08 * s], lm_fallen.CHAR if i % 2 else TIMBER_D, n=6)
        for a, r, h in ((0.3, 0.55, 2.5), (2.4, 0.42, 1.9), (4.4, 0.42, 2.1)): self.cyl(r * s, 0, h * s, (x + math.cos(a) * 0.25 * s, y + math.sin(a) * 0.25 * s, 0.2), n=7, paint=FIRE)
        self.cyl(0.34 * s, 0, 1.5 * s, (x, y - 0.42 * s, 0.2), n=6, paint=FIRE_Y)

def quilhut(k, x, y, r=1.7, turn=0):
    """A quilboar's hut: mud walls under a wide thatch, thorns bent over it."""
    m = k.mark(); k.cyl(r, r * 0.94, 1.5, (0, 0, 0), n=12, paint=P('#7a5a3a', '#90704a', 0.7, 0.35)); k.box((1.0, 0.5, 1.2), (0, -r * 0.88, 0), paint=VOID)
    for z, a, b, h in ((1.25, 1.36, 1.05, 0.5), (1.65, 1.12, 0.7, 0.55), (2.1, 0.76, 0.16, 0.7)): k.cyl(r * a, r * b, h, (0, 0, z), n=14, paint=P('#8a7030', '#a48a44', 0.7, 0.4, var='#74602a'), jitter=0.06)
    for a in (200, 250, 290, 340, 60, 120): t = math.radians(a); k.vine([(math.cos(t) * r * 1.35, math.sin(t) * r * 1.35, 0), (math.cos(t) * r * 1.5, math.sin(t) * r * 1.5, 1.2), (math.cos(t) * r * 0.95, math.sin(t) * r * 0.95, 2.4)], 0.17, 0.09, every=0.9, spike=0.32, n=6, tip=True)
    k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))

def brambles():
    k = Wild('lm_quilboar_thorns', 121)
    k.vine([(-6.6, 1.0, -0.2), (-6.2, 1.2, 2.6), (-3.6, 1.6, 4.7), (-0.8, 1.7, 3.6), (0.2, 1.4, -0.2)], 0.66, 0.5, every=1.4, spike=0.9)
    k.vine([(-5.2, 3.6, -0.2), (-3.4, 3.7, 2.2), (-0.2, 3.9, 2.9), (2.2, 3.6, -0.2)], 0.46, 0.4, every=1.3, spike=0.7)
    k.curl(3.6, 2.9, 5.0, 0.62, 1, big=1.3); k.vine([(-5.0, -3.2, -0.2), (-4.2, -3.1, 1.9), (-2.9, -2.9, 3.9)], 0.72, 0.5, every=1.3, spike=0.9, tip=True); k.spike((-6.0, -2.0, 0), (-0.1, 0, 1), 1.7, 0.3)
    k.vine([(1.4, -5.0, -0.1), (3.0, -4.8, 1.1), (4.8, -4.4, 0.9), (5.8, -3.8, -0.1)], 0.34, 0.26, every=1.0, spike=0.55); k.curl(6.5, 0.2, 2.6, 0.36, -1, big=0.75)
    quilhut(k, 2.6, -0.6, 1.6, 12); k.fire(-1.0, -3.0, 0.8); k.pots([(4.7, -2.0, 0.34), (0.4, -1.6, 0.3)]); return k

def razorfen():
    """Razorfen Kraul's mouth: a tunnel of woven thorn between two red slopes, great vines arched and curled above."""
    k = Wild('lm_razorfen', 122)
    for x, y, r, h in ((-7.4, 4.0, 3.2, 6.2), (-8.2, -0.4, 2.3, 3.6), (7.6, 4.0, 3.1, 7.2), (8.4, -0.2, 2.2, 4.2), (0.2, 7.2, 3.6, 5.2), (-4.2, 6.8, 2.6, 5.4), (4.4, 6.9, 2.6, 6.0)): k.crag(x, y, r, h, REDROCK)
    k.prism([(math.cos(t) * 2.35, 1.6 + math.sin(t) * 2.3) for t in (i / 14 * math.tau for i in range(14))], 1.6, 4.8, VOID)
    for j in range(5):
        y = -0.6 + j * 0.75; q = 2.75 + 0.12 * (j % 2) - j * 0.07
        k.vine([(math.cos(a) * q, y + 0.35 * math.sin(a * 2 + j), 1.55 + math.sin(a) * q) for a in (math.radians(-50 + 28 * i + j * 7) for i in range(11))], 0.36, 0.3, every=1.5, spike=0.55 if j == 0 else 0.4, n=7)
    for a0 in (0.4, 1.3, 2.2): k.tube(spline([(math.cos(a0) * 2.7, -0.7, 1.55 + math.sin(a0) * 2.7), (math.cos(a0 + 0.5) * 2.85, 0.9, 1.55 + math.sin(a0 + 0.5) * 2.85), (math.cos(a0 + 0.2) * 2.7, 2.8, 1.55 + math.sin(a0 + 0.2) * 2.7)]), 0.2, VINE, n=6)
    k.vine([(-6.0, 1.6, 0), (-5.4, 1.9, 4.6), (-1.6, 2.4, 7.0), (2.6, 2.2, 6.3), (4.9, 2.2, 4.4), (6.0, 2.8, 1.0)], 0.7, 0.55, every=1.7, spike=1.1)
    k.vine([(4.0, -3.4, 0.0), (5.6, -2.8, 0.8), (7.6, -2.0, 1.4), (9.6, 0.2, 1.2)], 0.95, 1.0, every=1.7, spike=1.2)
    k.curl(-6.9, 0.9, 7.8, 0.6, 1, big=1.35); k.vine([(6.4, 1.0, 0.0), (6.6, 1.0, 4.6), (5.2, 0.8, 8.0)], 0.66, 0.44, every=1.4, spike=1.0, tip=True); k.vine([(-9.4, -2.6, 0), (-8.0, -3.4, 2.0), (-6.2, -3.6, 2.3), (-4.8, -3.4, 0)], 0.42, 0.34, every=1.2, spike=0.7)
    for s in (-1, 1): k.torch(s * 3.6, -2.2, 1.9)
    k.skull(-3.3, -3.9, 0, 0.45, 20); return k

def roost(name, rock, seed):
    """A harpies' roost: a broken ring of overhanging rock, black nests of twigs hung from its lip, each with a red heart in it."""
    k = Wild(name, seed)
    for x, y, r, h in ((-5.0, 1.6, 2.0, 5.4), (5.0, 1.4, 1.9, 5.8), (-2.6, 4.6, 2.1, 4.6), (2.6, 4.7, 2.2, 4.4)): k.crag(x, y, r, h, rock)
    k.boulders([(-3.9, 1.2, 4.9, 1.7, 0.62), (-1.6, 2.3, 5.7, 1.7, 0.55), (1.2, 2.5, 5.9, 1.8, 0.52), (3.7, 1.4, 5.5, 1.7, 0.62)], rock)
    def nest(x, y, top, s):
        # (A drop of matted twigs, wound round and round, roots gripping the rock above, the red heart deep in a hole in its face.)
        z = top - 1.9 * s; prof = ((-1.15, 0.1), (-0.8, 0.42), (-0.3, 0.68), (0.15, 0.66), (0.6, 0.42), (1.0, 0.2), (1.5, 0.12)); w = lambda h: next(a[1] + (b[1] - a[1]) * (h - a[0]) / (b[0] - a[0]) for a, b in zip(prof, prof[1:]) if a[0] <= h <= b[0]) * s
        k.tube([(x, y, z + h * s) for h, _ in prof], [r * s * 0.93 for _, r in prof], TWIG, n=10)
        for i in range(15):
            h = -1.0 + i * 0.145; a = i * 2.1; r = w(h)
            if abs(h) < 0.32: k.tube([(x + math.cos(t) * r * 1.05, y + math.sin(t) * r * 1.05, z + h * s + 0.05 * math.sin(3 * t)) for t in (math.radians(-55 + 36.25 * q) for q in range(9))], 0.075 * s, TWIG if i % 2 else BRIAR, n=5)
            else: k.tube([(x + math.cos(a + q * 0.8) * r * 1.05, y + math.sin(a + q * 0.8) * r * 1.05, z + (h + 0.05 * (q % 2) + 0.02 * q) * s) for q in range(8)], [0.08 * s] * 7 + [0.02], TWIG if i % 2 else BRIAR, n=5)
        k.ball(0.33 * s, (x, y - 0.44 * s, z), scale=(0.85, 0.75, 1.05), paint=HEART, sub=2); q = [(x + math.cos(t) * 0.36 * s, y - 0.6 * s + abs(math.cos(t)) * 0.12 * s, z + math.sin(t) * 0.42 * s) for t in (i / 8 * math.tau for i in range(9))]; k.tube(q, 0.09 * s, BRIAR, n=5, cap=False)
        for i in range(6): a = i * 1.05; k.tube([(x + math.cos(a) * 0.12 * s, y + math.sin(a) * 0.12 * s, z + 1.2 * s), (x + math.cos(a) * 0.4 * s, y + math.sin(a) * 0.3 * s, z + 1.65 * s), (x + math.cos(a) * 0.7 * s, y + math.sin(a) * 0.5 * s + 0.2, z + 2.0 * s)], [0.08 * s, 0.07 * s, 0.03], TWIG, n=4)
        for i in range(4): a = i * 1.6 + 0.4; k.tube([(x + math.cos(a) * 0.2 * s, y + math.sin(a) * 0.2 * s, z - 0.9 * s), (x + math.cos(a) * 0.3 * s, y + math.sin(a) * 0.3 * s, z - 1.35 * s), (x + math.cos(a) * 0.16 * s, y + math.sin(a) * 0.16 * s, z - (1.6 + 0.15 * i) * s)], [0.06 * s, 0.045 * s, 0.01], TWIG, n=4)
    nest(-4.1, -0.7, 5.0, 1.2); nest(-1.5, 0.4, 5.3, 0.9); nest(1.4, 0.5, 5.5, 1.0); nest(4.2, -0.6, 5.3, 1.15); k.nestmound(0.4, -3.4, 1.15, 3); k.nestmound(-3.6, -4.2, 0.85, 2)
    for x, y, r, q in ((3.9, -3.7, 0.95, 1.5), (5.2, -3.0, 0.6, 1.2), (-6.0, -2.4, 0.7, 1.3)): k.rock(r, (x, y, 0), scale=(1, 1, q), paint=rock, sub=2)
    for x, y in ((2.4, -4.8), (2.0, -4.4), (-1.6, -5.0)): k.ball(0.26, (x, y, 0.2), scale=(1.2, 0.85, 0.85), paint=EGG, sub=2)
    k.skull(-1.9, -2.2, 0, 0.3, 30); return k

def raptornest():
    """The Raptor Grounds: a tall den of woven boughs under a crown of stakes, feathers hung on it, and low nests about."""
    k = Wild('lm_raptor_den', 124); prof = ((0, 2.7), (0.8, 2.55), (1.6, 2.1), (2.4, 1.55), (3.2, 1.12), (3.9, 1.0), (4.4, 1.12)); m = k.mark()
    for (z, r), (z1, r1) in zip(prof, prof[1:]): k.cyl(r * 0.9, r1 * 0.9, z1 - z, (0, 0, z), n=12, paint=STICK_D)
    z = 0.12
    while z < 4.4:
        r = next(a[1] + (b[1] - a[1]) * (z - a[0]) / (b[0] - a[0]) for a, b in zip(prof, prof[1:]) if a[0] <= z <= b[0]); n = 5; a0 = k.r.uniform(0, 6)
        for i in range(n):
            a, w = a0 + i / n * math.tau, math.tau / n * 1.25; pts = [(math.cos(a + w * t) * r * (1.0 + 0.03 * i), math.sin(a + w * t) * r * (1.0 + 0.03 * i), z + (0.16 if i % 2 else -0.1) * (t - 0.5) * 2) for t in (0, 0.25, 0.5, 0.75, 1)]
            if z < 1.5 and any(abs(p[0]) < 0.75 and p[1] < 0 for p in pts): continue
            k.tube(pts, [0.12, 0.15, 0.15, 0.13, 0.08], STICK if (i + int(z * 5)) % 3 else HIDE_D, n=6)
        z += 0.27
    for i in range(12): a = i / 12 * math.tau; q = k.r.uniform(0.7, 1.25); k.tube([(math.cos(a) * 0.95, math.sin(a) * 0.95, 4.0), (math.cos(a) * 1.4, math.sin(a) * 1.4, 4.3 + q)], [0.13, 0.03], STICK, n=5)
    for s in (-1, 1): k.tube(spline([(s * 1.25, -2.8, -0.1), (s * 1.1, -2.9, 0.9), (s * 0.55, -2.65, 1.65), (-s * 0.3, -2.4, 2.1)], 3), 0.19, STICK, n=6); k.tusk(s * 1.75, -3.0, 1.0, (-s * 0.2, -0.3), 0.2, 1)
    k.prism([(-1.1, 0), (-0.95, 0.9), (0, 1.6), (0.95, 0.9), (1.1, 0)], -2.68, -1.9, VOID)
    for a, zz in ((215, 2.6), (250, 3.1), (292, 3.1), (328, 2.6), (270, 2.35)):
        t = math.radians(a); r = 2.05 - (zz - 1.7) * 0.62; x, y = math.cos(t) * r * 1.1, math.sin(t) * r * 1.1
        for q, p in ((0.0, CHALK), (0.72, INK)): j = k.mark(); k.prism([(-0.2, 0), (0.2, 0), (0.16, -0.3), (0, -0.55)] if q else [(-0.05, 0.1), (0.05, 0.1), (0.2, -0.3), (0.2, -0.75), (-0.2, -0.75), (-0.2, -0.3)], -0.04, 0.04, p); k.group(j, rot=(-22, 0, a - 270)); k.group(j, loc=(x, y - 0.2 * q, zz - q))
    k.group(m, loc=(-1.8, 1.6, 0)); k.nestmound(3.9, 1.8, 1.7, 0); k.nestmound(2.2, -3.6, 1.25, 4); k.nestmound(-4.7, -3.0, 0.95, 2)
    for i in range(14): a = i * 0.45; k.tube([(3.9 + math.cos(a) * 1.1, 1.8 + math.sin(a) * 1.1, 0.3), (3.9 + math.cos(a) * 1.5, 1.8 + math.sin(a) * 1.5, 1.2 + 0.3 * (i % 3))], [0.1, 0.03], STICK, n=5)
    for x, y in ((-0.4, -2.6), (-0.8, -3.0), (0.0, -3.1)): k.ball(0.27, (x, y, 0.22), paint=EGG_R, sub=2)
    for x, y in ((5.4, -1.2), (-6.0, 0.2)): k.bush(x, y, 0.6)
    return k

def claw(k, pts, r0, r1, n=6, tip=1.2):
    """A silithid's jointed claw: barrels of husk, one to the next, to a hooked point."""
    q = spline(pts, 8); L = len(q) - 1; at = lambda t: q[min(L, max(0, round(t * L)))]
    for i in range(n):
        a, b = i / n, (i + 1) / n; r = r0 + (r1 - r0) * (a + b) / 2; pp = [at(a + (b - a) * t) for t in (0.02, 0.18, 0.5, 0.82, 0.98)]; k.tube(pp, [r * 0.62, r * 0.95, r, r * 0.9, r * 0.6], HUSK, n=9)
        if i: k.ball(r * 0.72, at(a), paint=JOINT, sub=1)
    if tip: d = (q[-1] - q[-3]).normalized(); k.tube([q[-1] - d * r1 * 0.5, q[-1] + d * tip * 0.55, q[-1] + d * tip], [r1 * 0.75, r1 * 0.5, 0.01], HUSK, n=8)

def resin(k, x, y, r, face=True):
    k.ball(r, (x, y, 0), scale=(1.25, 1.0, 0.42), paint=RESIN, sub=3, jitter=r * 0.035); k.ball(r * 0.95, (x, y + r * 0.22, r * 0.1), scale=(1.2, 0.86, 0.44), paint=CRUST, sub=3, jitter=r * 0.03)
    for row, (z, q, n, s) in enumerate(((0.07, 1.03, 7, 0.17), (0.2, 0.93, 6, 0.15), (0.31, 0.79, 5, 0.12))):
        for i in range(n if face else 0): a = math.radians(200 + (140) * (i + 0.5) / n); k.ball(r * s, (x + math.cos(a) * r * 1.25 * q, y + math.sin(a) * r * q, r * z), scale=(1.5, 0.8, 0.85), rot=(0, 0, math.degrees(a) + 90), paint=POD if row == 1 else PODP, sub=2)

def hive():
    k = Wild('lm_silithid_hive', 125)
    claw(k, [(-4.9, 1.4, -0.2), (-4.6, 1.5, 3.4), (-1.6, 1.7, 5.6), (0.6, 1.8, 5.7)], 0.66, 0.56, 4, 0); claw(k, [(5.6, 1.4, -0.2), (5.2, 1.5, 3.4), (2.6, 1.7, 5.5), (0.6, 1.8, 5.7)], 0.66, 0.56, 4, 0)
    for x, y, s, h in ((-7.0, -0.8, 1, 4.0), (7.0, -1.2, -1, 3.8), (-3.2, -3.0, 1, 3.5), (3.0, -2.6, -1, 3.2)): claw(k, [(x, y, -0.2), (x - s * 0.5, y, h * 0.4), (x - s * 0.1, y - 0.1, h * 0.8), (x + s * 0.8, y - 0.2, h)], 0.4, 0.22, 5, 0.9)
    resin(k, -4.6, -5.0, 1.9); resin(k, 4.8, -4.8, 1.6); resin(k, 0.4, 4.0, 2.9); resin(k, 6.0, 4.6, 1.5, False)
    for x, y, h, r in ((-4.6, 5.0, 5.6, 1.4), (3.7, 5.6, 6.6, 1.5)):
        for i, (q, w) in enumerate(((0, 1.0), (0.22, 0.74), (0.44, 0.52), (0.66, 0.34))): k.cyl(r * w, r * w * 0.62, h * 0.27, (x + 0.12 * i, y, h * q), n=10, paint=HUSK, jitter=0.05); k.ring(r * w * 1.05, h * q, 0.18, (x + 0.12 * i, y), n=10, paint=JOINT)
        k.spike((x + 0.4, y, h * 0.88), (0.25, 0, 1), h * 0.3, 0.2, HUSK)
    return k

def twilight():
    """The Twilight's Hammer camp: red hides strung between great white ribs, torches on them, wind stones behind."""
    k = Wild('lm_twilight_tents', 126)
    def rib(x, y, h, turn, w=0.95):
        # (Broad and flat, bowed out from the camp and curling in over it at the head.)
        N = 9; mid = [(-(0.5 * math.sin(t * math.pi * 0.8) - 1.75 * max(0, t - 0.35) ** 1.7) , h * (t - 0.1 * t ** 4)) for t in (i / (N - 1) for i in range(N))]; th = [0.42 - 0.3 * (i / (N - 1)) ** 2 for i in range(N)]; v = []
        for i, ((d, z), q) in enumerate(zip(mid, th)): ww = w * (0.5 - 0.17 * (i / (N - 1)) ** 2); v += [(-ww, -d - q / 2, z), (ww, -d - q / 2, z), (ww, -d + q / 2, z), (-ww, -d + q / 2, z)]
        m = k.mark(); k.mesh(v, [[3, 2, 1, 0], [(N - 1) * 4 + a for a in range(4)]] + [[i * 4 + a, i * 4 + (a + 1) % 4, i * 4 + 4 + (a + 1) % 4, i * 4 + 4 + a] for i in range(N - 1) for a in range(4)], IVORY); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
    def bay(pts, h):
        for i, (x, y, t) in enumerate(pts): rib(x, y, h * (1 - 0.05 * (i % 2)), t)
        for (x0, y0, t0), (x1, y1, t1) in zip(pts, pts[1:]):
            N = 6; rows = ((0.55, 0.2), (0.78, 0.0), (0.97, -0.75)); v = []
            for s in (0, 0.1):
                for z, off in rows:
                    for i in range(N + 1): t = i / N; a = math.radians(t0 + (t1 - t0) * t); sag = 0.42 * math.sin(t * math.pi) * (1 if z > 0.7 else -0.5) + 0.07 * (i % 2); d = off + s; v.append((x0 + (x1 - x0) * t - math.sin(a) * d, y0 + (y1 - y0) * t + math.cos(a) * d, h * z - sag))
            M = N + 1; f = [[r * M + i, r * M + i + 1, r * M + M + i + 1, r * M + M + i] for r in range(2) for i in range(N)]; f += [[3 * M + q for q in reversed(g)] for g in f]; rim = list(range(M)) + [M + N, 2 * M + N] + [2 * M + i for i in range(N - 1, -1, -1)] + [M]
            k.mesh(v, f + [[b, a, 3 * M + a, 3 * M + b] for a, b in zip(rim, rim[1:] + rim[:1])], REDHIDE)
    bay([(-5.8, -0.4, -62), (-4.7, 2.2, -38), (-2.4, 3.8, -14), (0.5, 4.2, 4), (3.2, 3.4, 24)], 3.6); bay([(5.0, -2.2, 72), (5.9, 0.2, 84), (5.6, 2.4, 70)], 2.9)
    for x, y, h, r, l in ((-3.6, 6.2, 4.8, 0.9, 6), (1.0, 6.5, 6.0, 1.05, -3), (4.6, 5.8, 4.2, 0.85, -8)):
        m = k.mark(); k.cyl(r * 0.8, r, h * 0.7, (0, 0, -0.2), n=6, paint=WINDSTONE); k.cyl(r, 0.0, h * 0.34, (0, 0, h * 0.7 - 0.2), n=6, paint=WINDSTONE); k.group(m, rot=(0, l, 0)); k.group(m, loc=(x, y, 0)); k.rock(r * 0.8, (x + r, y - 0.3, 0), paint=WINDSTONE)
    k.fire(-0.6, -0.9, 0.95)
    for x, y in ((-3.2, -2.4), (2.6, -2.9)): k.torch(x, y, 2.2)
    for x, y, t in ((-2.6, 1.5, 20), (1.5, 1.8, -12)): k.box((1.9, 0.9, 0.14), (x, y, 0.02), rot=(0, 0, t), paint=REDHIDE); k.box((0.5, 0.8, 0.26), (x - 0.7, y, 0.02), rot=(0, 0, t), paint=HIDE_L)
    k.crate(3.5, 0.6, 0.8, 14); k.crate(3.0, -0.4, 0.6, -20); return k

def geyser(name, paint, pool, seed, snowy=False):
    """Golakka: a tall fluted cone of grey mineral with a pool brimming in its head, a long spill down one side, pools at its foot."""
    k = Wild(name, seed); n = 26; prof = ((0, 3.5), (0.7, 3.05), (1.6, 2.65), (2.6, 2.3), (3.5, 2.05), (4.0, 1.98), (4.15, 1.75), (3.85, 1.55))
    lobe = lambda i, z: 1 + 0.12 * math.sin(i * math.tau / n * 6 + 0.6) * (1 - z / 6) + 0.05 * math.sin(i * math.tau / n * 3) + (0.85 * max(0, math.cos(i * math.tau / n - math.radians(205))) ** 5) * (1 - z / 4.4) ** 1.0
    v = [(1.0 + math.cos(i / n * math.tau) * r * lobe(i, z), 1.4 + math.sin(i / n * math.tau) * r * lobe(i, z), z + (0.22 * math.sin(i * math.tau / n * 2 + 1) if z > 3.9 else 0)) for z, r in prof for i in range(n)]; L = len(prof)
    k.mesh(v, [list(range(n))[::-1]] + [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(L - 1) for i in range(n)] + [list(range((L - 1) * n, L * n))], paint); k.cyl(1.62, 1.62, 0.1, (1.0, 1.4, 3.86), n=20, paint=pool)
    for x, y, r in ((-4.9, -2.9, 1.7), (3.4, -4.6, 1.55), (-1.4, -5.6, 1.1)):
        k.cyl(r * 1.25, r * 1.02, 0.3, (x, y, 0), n=18, paint=paint, jitter=0.05); k.cyl(r * 0.94, r * 0.94, 0.06, (x, y, 0.29), n=18, paint=pool)
        for i in range(5): a = i * 1.27 + x; k.rock(r * 0.24, (x + math.cos(a) * r * 1.15, y + math.sin(a) * r * 1.15, 0.05), paint=paint)
    k.crag(5.6, 3.0, 1.1, 1.5, paint); k.crag(-5.4, 3.2, 1.3, 1.7, paint); k.cyl(0.42, 0.42, 0.06, (-5.4, 3.35, 1.72), n=10, paint=pool)
    if snowy: k.snow([(5.6, 3.2, 1.35, 0.6, 0.35), (3.6, 4.4, 0.1, 1.2, 0.3), (-3.6, 4.6, 0.1, 1.2, 0.3)])
    return k

def dockpost(k, x, y, h, r=0.36): k.cyl(r, r * 0.95, h, (x, y, 0), n=10, paint=REDPLANK); k.cyl(r * 1.12, r * 1.12, 0.3, (x, y, h - 0.42), n=10, paint=ROPE); k.cyl(r * 1.05, r * 0.95, 0.16, (x, y, h), n=10, paint=PLANK)
def dock(k, x, y, w, d, z=0.5, turn=0, posts=1.3):
    m = k.mark(); n = round(d / 0.42)
    for i in range(n): q = k.r.uniform(-0.15, 0.15); k.box((w + 0.2, d / n * 0.92, 0.16), (q, -d / 2 + (i + 0.5) * d / n, z), paint=REDPLANK)
    for s in (-1, 1): k.box((0.24, d, 0.26), (s * w * 0.36, 0, z - 0.25), paint=TIMBER_D); [dockpost(k, s * (w / 2 + 0.1), q * d / 2, posts + z) for q in (-0.92, 0.92)]
    k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
def boat(k, x, y, L=3.0, turn=0, oars=True, tilt=0):
    m = k.mark(); N = 9; W = L * 0.2; v = []; prof = lambda t: max(0.02, (1 - abs(2 * t - 1) ** 2.4))
    for i in range(N): t = i / (N - 1); w = W * prof(t); X = (t - 0.5) * L; s = 0.24 * abs(2 * t - 1) ** 2; v += [(X, -w, 0.62 + s), (X, -w * 0.6, 0.05 + s * 0.5), (X, w * 0.6, 0.05 + s * 0.5), (X, w, 0.62 + s), (X, w * 0.84, 0.62 + s), (X, w * 0.5, 0.22 + s * 0.5), (X, -w * 0.5, 0.22 + s * 0.5), (X, -w * 0.84, 0.62 + s)]
    k.mesh(v, [[i * 8 + a, i * 8 + (a + 1) % 8, i * 8 + 8 + (a + 1) % 8, i * 8 + 8 + a] for i in range(N - 1) for a in range(8)], HULL)
    for q in (-0.2, 0.18): k.box((0.28, W * 1.75, 0.08), (q * L, 0, 0.46), paint=PLANK)
    if oars: k.tube([(-0.2, -W * 1.4, 0.7), (0.5, W * 1.5, 0.74)], 0.045, PLANK, n=5)
    k.group(m, rot=(tilt, 0, turn)); k.group(m, loc=(x, y, 0))

def landing():
    """Jerod's Landing: a blue-roofed cottage, a dock of red boards on roped posts with a slate-roofed shed on it, a rowing boat."""
    k = Wild('lm_river_dock', 128); k.put(lambda: k.cottage(5.0, 3.4, 2.0, BLUE_R, rise=2.0), 2.2, 3.6, -8); dock(k, -1.6, -2.4, 6.4, 5.0, 0.5, -8)
    m = k.mark(); k.box((2.3, 1.7, 1.5), (0, 0, 0.66), paint=PLASTER)
    for x in (-1.1, 1.1): k.box((0.18, 1.84, 1.6), (x, 0, 0.6), paint=TIMBER); k.tube([(x, -0.9, 0.7), (0, -0.9, 2.0)], 0.08, TIMBER, n=4)
    k.box((2.44, 1.84, 0.18), (0, 0, 0.6), paint=TIMBER); k.box((1.1, 0.2, 0.8), (0, -0.86, 1.1), paint=VOID); k.pitched(1.15, 2.05, 0.85, -1.45, 1.45, DARK_R, rows=3); k.group(len(k.parts) - 1 if False else m, rot=(0, 0, 82)); k.group(m, loc=(0.2, -2.2, 0))
    boat(k, -5.6, 2.6, 3.2, 20); k.barrel(-3.6, -0.9, 0.42, 0.66); k.barrel(-2.7, -0.7, 0.36, 0.66); k.crate(4.9, -0.2, 0.75, 20); k.tube([(-4.6, -4.2, 1.6), (-4.7, -4.2, 3.4), (-4.0, -4.3, 3.9)], [0.14, 0.12, 0.1], OLDWOOD, n=6); k.box((0.3, 0.3, 0.42), (-4.0, -4.3, 3.4), paint=PANE)
    k.fence([(3.4, -1.6), (5.4, -2.0), (7.2, -1.2)]); k.fence([(-3.6, 5.0), (-1.4, 5.4)]); [k.bush(x, y, 0.6) for x, y in ((6.6, 1.2), (-2.6, 3.2), (6.0, 6.0))]; return k

def kurzen():
    """Kurzen's compound: a long shingled barrack, an open shelter, a bone-barred cage and stumps left from the clearing."""
    k = Wild('lm_kurzen_camp', 129); k.put(lambda: k.cottage(6.4, 3.2, 1.6, MOSS_R, wall=P('#7c8488', '#949c9e', 0.75, 0.3), dormer=False, chimney=False, rise=1.7), 2.8, 3.0, -6)
    m = k.mark()
    for x in (-1.9, 0, 1.9):
        for y in (-1.3, 1.3): k.cyl(0.17, 0.15, 2.1, (x, y, 0), n=6, paint=TIMBER)
    k.box((4.4, 3.0, 0.2), (0, 0, 2.0), paint=TIMBER_D); k.pitched(1.7, 2.15, 1.2, -2.35, 2.35, MOSS_R, rows=4); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(-4.4, 3.2, 0)); k.crate(-4.0, 3.0, 0.8, 8); k.crate(-5.0, 3.5, 0.7, -14); k.barrel(-4.3, 4.3)
    k.cyl(1.5, 1.3, 1.5, (-1.6, -1.4, 0), n=14, paint=VOID); k.cyl(1.62, 1.55, 0.16, (-1.6, -1.4, 0), n=14, paint=POST); k.cyl(1.45, 1.4, 0.14, (-1.6, -1.4, 1.5), n=14, paint=POST)
    for i in range(14): a = i / 14 * math.tau; k.tube([(-1.6 + math.cos(a) * 1.56, -1.4 + math.sin(a) * 1.56, 0), (-1.6 + math.cos(a) * 1.72, -1.4 + math.sin(a) * 1.72, 0.8), (-1.6 + math.cos(a) * 1.42, -1.4 + math.sin(a) * 1.42, 1.85)], [0.1, 0.09, 0.05], STICK, n=5)
    k.stump(-5.8, -1.8, 1.1, 0.8); k.stump(5.6, -3.0, 0.7, 0.6); k.fire(2.4, -2.6, 0.9); k.logs(4.6, -0.6, 3, 2.4, 0.26, 12); k.palisade([(-7.4, 0.8), (-6.9, 3.4), (-6.4, 5.6)], 2.2, 0.5); k.palisade([(6.8, 1.0), (7.4, -1.4)], 2.2, 0.5); k.bush(-3.4, -4.2, 0.6); k.bush(6.8, 4.8, 0.7); return k

def piratelanding():
    """A Southsea ship tied up at its dock: dark hull with gilded wales, black-and-red striped sails, a gangplank, an awning and fire ashore."""
    k = Wild('lm_pirate_ship', 130); Y = 3.4; N = 13; L = 12.6
    wid = lambda t: 1.75 * max(0.03, math.sin(min(1, 0.32 + t * 1.9 if t < 0.36 else 1) * math.pi / 2)) * (1 if t < 0.55 else max(0.03, 1 - ((t - 0.55) / 0.45) ** 2.2)); top = lambda t: 2.0 + 1.0 * abs(t - 0.45) ** 1.6 * 2.6
    v = []
    for i in range(N): t = i / (N - 1); X = (t - 0.5) * L; w = wid(t); h = top(t); v += [(X + (0.9 if i == N - 1 else 0), Y - w, h), (X + (0.4 if i == N - 1 else 0), Y - w * 1.06, h * 0.55), (X, Y - w * 0.7, -0.1), (X, Y + w * 0.7, -0.1), (X + (0.4 if i == N - 1 else 0), Y + w * 1.06, h * 0.55), (X + (0.9 if i == N - 1 else 0), Y + w, h)]
    f = [[i * 6 + a, i * 6 + 6 + a, i * 6 + 7 + a, i * 6 + 1 + a][::-1] for i in range(N - 1) for a in range(5)]; k.mesh(v, f + [[0, 1, 2, 3, 4, 5], [(N - 1) * 6 + a for a in range(6)][::-1]], HULL)
    d = [(p[0], p[1] + (0.2 if p[1] < Y else -0.2), p[2] - 0.45) for i in range(N) for p in (v[i * 6], v[i * 6 + 5])]; k.mesh(d, [[i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1] for i in range(N - 1)], PLANK)
    for q, z0, p, r in ((0, 1.0, GILT, 0.13), (0, 0.74, GILT, 0.1), (0, 0.3, HULL_D, 0.2)):
        for s in (-1, 1): k.tube([((i / (N - 1) - 0.5) * L + (0.9 * z0 if i == N - 1 else 0), Y + s * wid(i / (N - 1)) * (1.03 if z0 > 0.4 else 0.92), top(i / (N - 1)) * z0) for i in range(N)], r, p, n=5)
    for i in range(5): X = -3.0 + i * 1.5; k.box((0.55, 0.2, 0.5), (X, Y - 1.86, 1.12), paint=GILT); k.box((0.4, 0.24, 0.36), (X, Y - 1.88, 1.19), paint=VOID); k.cyl(0.13, 0.11, 0.5, (X, Y - 1.8, 1.36), rot=(90, 0, 0), n=8, paint=IRON)
    k.box((2.7, 2.9, 1.25), (-4.9, Y, 2.2), paint=HULL); k.box((2.95, 3.1, 0.16), (-4.9, Y, 3.42), paint=GILT); [k.box((0.55, 0.16, 0.6), (-5.6 + 0.75 * i, Y - 1.45, 2.5), paint=PANE) for i in range(3)]; [k.cyl(0.07, 0.07, 0.6, (-6.2 + 0.65 * i, Y - 1.45, 3.55), n=5, paint=TIMBER) for i in range(5)]; k.box((2.9, 0.14, 0.12), (-4.9, Y - 1.45, 4.1), paint=GILT)
    k.tube([(5.8, Y, 2.9), (8.2, Y - 0.1, 4.1)], [0.17, 0.08], TIMBER, n=6)
    def sail(x, z0, z1, w0, w1, n=7):
        M = 6
        for i in range(n):
            vv = []
            for s in (0, 0.09):
                for j in range(M + 1):
                    t = j / M; w = w0 + (w1 - w0) * t; b = -1.1 * math.sin(math.pi * (0.15 + 0.8 * (1 - t)))
                    for e in (0, 1): u = (i + e) / n - 0.5; vv.append((x + u * w + 0.25 * t, Y + 0.05 + b * (1 - (2 * u) ** 2 * 0.55) + s, z0 + (z1 - z0) * t + (0.3 * (2 * u) ** 2 if j == 0 else 0)))
            q = 2 * (M + 1); g = [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(M)]; k.mesh(vv, g + [[q + a for a in reversed(h)] for h in g] + [[2 * j + 2, q + 2 * j + 2, q + 2 * j, 2 * j] for j in range(M)] + [[2 * j + 1, q + 2 * j + 1, q + 2 * j + 3, 2 * j + 3] for j in range(M)] + [[0, q, q + 1, 1], [2 * M, 2 * M + 1, q + 2 * M + 1, q + 2 * M]], REDSAIL if i % 2 else BLACKSAIL)
        k.tube([(x - w1 / 2 - 0.3, Y, z1 + 0.05), (x + w1 / 2 + 0.6, Y, z1 + 0.25)], 0.11, TIMBER, n=6); k.tube([(x - w0 / 2 - 0.3, Y - 0.1, z0 + 0.3), (x + w0 / 2 + 0.3, Y - 0.1, z0 + 0.3)], 0.1, TIMBER, n=6)
    for x, h in ((-1.9, 9.4), (2.9, 8.6)): k.cyl(0.2, 0.11, h - 1.4, (x, Y + 0.15, 1.4), n=8, paint=TIMBER); sail(x, 3.5, h - 1.0, 4.0, 2.7); k.prism([(x + 0.1, h), (x + 1.2, h - 0.25), (x + 0.1, h - 0.55)], Y, Y + 0.06, BLACKSAIL)
    for a, b in (((-1.9, 9.0), (-5.6, 3.6)), ((2.9, 8.2), (-1.9, 5.0)), ((2.9, 8.2), (7.8, 4.0))): k.tube([(a[0], Y, a[1]), (b[0], Y, b[1])], 0.035, ROPE, n=4)
    dock(k, 2.0, -0.6, 7.2, 1.9, 0.5, 0, 0.7); k.tube([(0.2, -0.4, 0.7), (-0.8, Y - 1.7, 2.1)], 0.42, REDPLANK, n=4, flat=(1.0, 0.16))
    m = k.mark(); [k.cyl(0.09, 0.08, 2.0 + 0.3 * (y > 0), (x, y, 0), n=6, paint=OLDWOOD) for x in (-1.4, 1.4) for y in (-1, 1)]; k.plane((3.3, 2.6), (0, 0, 2.2), rot=(8, 0, 0), paint=P('#b89a8c', '#ccb0a0', 0.8, 0.25), sub=5, sag=0.35, jitter=0.03); k.group(m, loc=(-4.6, -2.7, 0)); k.crate(-4.9, -2.4, 0.75, 10); k.barrel(-3.9, -2.2); k.barrel(-3.6, -3.1, 0.38)
    k.fire(-1.0, -4.4, 1.0); k.barrel(4.6, -0.5, 0.4, 0.66); k.crate(4.2, -3.2, 0.9, 20); k.crate(5.2, -2.9, 0.65, -10); return k

def racetrack():
    """The Mirage Raceway: a chequered banner over the line, rows of barrels for kerbs, the goblins' pit and the gnomes' at its sides."""
    k = Wild('lm_raceway', 131)
    for x in (-2.7, 2.7): k.cyl(0.2, 0.17, 5.4, (x, -0.4, 0), n=8, paint=P('#8a4030', '#a45040', 0.75, 0.25)); k.cyl(0.26, 0.26, 0.2, (x, -0.4, 5.3), n=8, paint=GILT)
    for i in range(9):
        for j in range(4): X = -2.4 + (i + 0.5) * 4.8 / 9; k.box((4.8 / 9, 0.08, 0.42), (X, -0.4 + 0.16 * math.sin((i + 0.5) / 9 * math.pi), 3.55 + j * 0.42 - 0.35 * math.sin((i + 0.5) / 9 * math.pi)), paint=INK if (i + j) % 2 else CHALK)
    for s in (-1, 1):
        for i in range(13): k.cyl(0.27, 0.27, 0.62, (s * (3.4 + 0.02 * i) - 0.0, -7.6 + i * 0.66, 0.27), rot=(90, 0, 0), n=8, paint=GILT if i % 2 else TIMBER)
    # (The goblins': a crooked timber shop under a green pagoda roof, its stack smoking.)
    m = k.mark(); k.box((2.6, 2.3, 1.9), (0, 0, 0), paint=OLDWOOD, taper=0.94); [k.box((0.2, 0.2, 2.1), (sx * 1.3, sy * 1.15, 0), paint=TIMBER_D) for sx in (-1, 1) for sy in (-1, 1)]; k.box((1.1, 0.2, 1.4), (0, -1.15, 0), paint=VOID); k.hip(3.4, 3.0, 1.9, 1.1, GOBGREEN, rows=3, curve=0.3, tip=0.3); k.cyl(0.75, 0.7, 0.6, (0, 0, 2.7), n=8, paint=OLDWOOD); k.hip(2.0, 2.0, 3.2, 1.0, GOBGREEN, rows=3, curve=0.3, tip=0.2); k.cyl(0.17, 0.15, 1.8, (1.0, 0.8, 2.2), n=7, paint=IRON); k.group(m, loc=(-6.2, 3.8, 0), rot=(0, 0, 8))
    # (The gnomes': a riveted dome ringed in orange, a round door, bent smokestacks.)
    m = k.mark(); k.cyl(1.75, 1.7, 1.3, (0, 0, 0), n=16, paint=STEEL); k.ring(1.86, 1.2, 0.26, n=16, paint=ORANGE); k.ring(1.86, 0.0, 0.22, n=16, paint=ORANGE); k.ball(1.66, (0, 0, 1.35), scale=(1, 1, 0.72), paint=ORANGE, sub=2); k.cyl(0.6, 0.5, 0.5, (0, 0, 2.4), n=10, paint=STEEL); k.cyl(0.62, 0.62, 0.3, (0, -1.6, 0.85), rot=(90, 0, 0), n=14, paint=ORANGE); k.cyl(0.46, 0.46, 0.36, (0, -1.6, 0.85), rot=(90, 0, 0), n=14, paint=PANE)
    for x, h in ((-1.0, 1.9), (0.9, 2.5)): k.tube([(x, 0.6, 1.8), (x, 0.7, 1.8 + h * 0.7), (x + 0.5, 0.7, 1.8 + h)], [0.2, 0.18, 0.24], IRON, n=8)
    k.group(m, loc=(6.0, 3.9, 0))
    m = k.mark(); [k.box((3.6, 0.7, 0.45 * (i + 1)), (0, 0.72 * i, 0), paint=OLDWOOD if i % 2 else PLANK) for i in range(4)]; [k.cyl(0.08, 0.08, 3.4, (s * 1.8, 2.5, 0), n=5, paint=TIMBER) for s in (-1, 1)]; k.plane((4.0, 1.6), (0, 2.0, 3.3), rot=(10, 0, 0), paint=GOBGREEN.rows[0], sub=4, sag=0.2); k.group(m, loc=(0, 4.4, 0))
    # (A rocket car each: the goblins' red, the gnomes' blue.)
    for x, c, t in ((-1.3, REDSAIL, 0), (1.3, P('#2f5aa8', '#4470c0'), 0)):
        m = k.mark(); k.tube([(0, -1.35, 0.55), (0, -0.7, 0.58), (0, 0.6, 0.62), (0, 1.1, 0.62)], [0.06, 0.34, 0.4, 0.3], c, n=9); k.cyl(0.26, 0.36, 0.4, (0, 1.05, 0.62), rot=(-90, 0, 0), n=9, paint=IRON); k.box((0.42, 0.5, 0.3), (0, 0.15, 0.86), paint=VOID)
        for sx in (-1, 1): [k.cyl(q, q, 0.18, (sx * 0.5 - (0.18 if sx < 0 else 0), yy, q), rot=(0, 90, 0), n=10, paint=INK) for yy, q in ((-0.7, 0.26), (0.7, 0.36))]
        k.group(m, loc=(x, -2.6, 0))
    return k

def jaedenar():
    """Shadow Hold: a barrow's stone door under a mossed mound of roots, a ring of old stones round a pool gone green, mushrooms."""
    k = Wild('lm_jaedenar', 132, BARROW)
    for x, y, r, h in ((0.6, 5.8, 3.7, 5.2), (-4.2, 5.2, 2.8, 3.8), (5.2, 5.0, 2.7, 3.6)): k.crag(x, y, r, h, HILL)
    for p, r in (([(-1.6, 1.6, 0), (-2.0, 2.4, 2.4), (-0.6, 3.6, 4.6), (1.6, 5.4, 5.3)], 0.62), ([(3.2, 1.8, 0), (3.2, 2.6, 2.6), (2.0, 4.0, 4.7), (0.0, 5.6, 5.5)], 0.6), ([(-4.8, 1.8, 0), (-4.4, 3.0, 2.2), (-2.8, 4.4, 3.8), (-1.0, 5.6, 5.0)], 0.5), ([(6.6, 2.0, 0), (6.0, 3.2, 2.2), (4.6, 4.4, 3.6)], 0.46), ([(5.0, 1.4, 0), (4.2, 2.4, 1.6), (3.0, 3.0, 3.2)], 0.36)): k.tube(spline(p), [r - 0.3 * r * i / (len(spline(p)) - 1) for i in range(len(spline(p)))], ROOT, n=8)
    m = k.mark(); k.box((2.9, 2.0, 2.7), (0, 0, 0), paint=k.st.tones[0], taper=0.95); [k.box((0.55, 0.5, 2.8), (s * 1.3, -1.0, 0), paint=k.st.trim) for s in (-1, 1)]; k.box((3.3, 0.7, 0.45), (0, -1.0, 2.7), paint=k.st.foot); k.box((1.5, 0.3, 2.1), (0, -1.0, 0), paint=TIMBER_D); k.box((0.95, 0.34, 1.6), (0, -1.03, 0), paint=P('#5c2024', '#742c30')); k.pitched(1.9, 3.1, 1.0, -1.5, 1.2, lm_elven.GREEN_R, rows=3, sag=0.2); k.group(m, loc=(0.8, 2.6, 0))
    X, Y = -1.0, -3.6; k.cyl(2.5, 2.35, 0.55, (X, Y, 0), n=18, paint=k.st.foot, jitter=0.05); k.cyl(1.95, 1.95, 0.08, (X, Y, 0.54), n=18, paint=GREENPOOL)
    for i in range(9): a = i / 9 * math.tau; q = 1.35 if i in (2, 5, 8) else 0.45; m = k.mark(); k.box((0.95, 0.5, q), (0, 0, 0), paint=k.st.tones[i % 3], taper=0.8, jitter=0.03); (q > 1 and [k.cyl(0.26, 0.26, 0.12, (0, s * 0.24 + (0.06 if s < 0 else -0.06) , 0.8), rot=(90, 0, 0), n=10, paint=k.st.trim) for s in (-1, 1)]); k.group(m, rot=(0, 0, math.degrees(a) + 90)); k.group(m, loc=(X + math.cos(a) * 2.2, Y + math.sin(a) * 2.2, 0.3))
    for x, y, h, r in ((2.2, -4.4, 0.8, 0.6), (2.9, -3.7, 1.1, 0.8), (2.4, -5.3, 0.5, 0.45), (-4.4, -3.2, 0.7, 0.55), (-4.0, -4.6, 0.5, 0.4), (5.4, -0.6, 0.9, 0.65)): k.shroom(x, y, h, r)
    k.tree(-7.0, -0.6, 4.6, 0); k.tree(7.4, -2.8, 4.2, 40); k.moss([(-6.0, 1.6, 0.05, 0.9)]); return k

def dreadmist():
    """Dreadmist Peak: a red hill with a cave framed in boulders, stakes and heads along its crown, a great bonfire before it."""
    k = Wild('lm_dreadmist', 133)
    for x, y, r, h in ((0, 5.0, 4.4, 5.8), (-5.4, 4.0, 3.0, 4.4), (5.4, 4.0, 2.9, 4.8), (-2.6, 7.0, 2.6, 5.0)): k.crag(x, y, r, h, REDROCK)
    k.cave(0, 0.2, 1.7, 2.9, REDROCK, 2.2, 0.8); k.boulders([(0.2, 1.4, 4.0, 1.4, 0.8), (-2.2, 1.3, 3.0, 1.2, 0.8), (2.4, 1.3, 3.1, 1.2, 0.85)], REDROCK)
    for x, y, z in ((-2.2, 4.4, 5.2), (-0.9, 4.0, 5.5), (2.6, 4.4, 5.0)): k.tube([(x, y, z - 0.4), (x + 0.1, y, z + 1.5)], [0.09, 0.05], POST, n=5); k.skull(x + 0.1, y, z + 1.2, 0.24)
    for x in (0.4, 1.9): k.cyl(0.08, 0.07, 1.9, (x, 3.8, 5.0), n=5, paint=POST)
    k.plane((1.6, 0.8), (1.15, 3.8, 6.5), rot=(80, 0, 0), paint=REDHIDE, sub=3, sag=0.15); k.bonfire(3.9, -4.0, 1.15); k.fire(-3.4, -4.4, 0.8)
    k.put(lambda: k.canopy(0, 0, 3.0, 2.3, 2.3, REDHIDE), -5.6, -1.6, 20); k.put(lambda: k.canopy(0, 0, 2.6, 2.1, 2.2, REDHIDE), 6.6, -0.8, -24); k.skull(-1.6, -3.0, 0, 0.36, 25)
    for x, y, s in ((-2.9, -0.6, 0.8), (2.9, -0.5, 0.75)): k.rock(s, (x, y, 0), paint=REDROCK, sub=2)
    return k

def jadefire():
    """Jadefire Run: dark red fluted columns still holding two lintels, more of them broken off among fallen drums and carved footings."""
    k = Wild('lm_jadefire_ruin', 134, DEEPRED); st = DEEPRED
    def lintel(x, y, w, turn=0):
        m = k.mark(); k.box((w, 0.9, 0.42), (0, 0, 3.75), paint=st.tones[0]); k.box((w + 0.25, 1.05, 0.34), (0, 0, 4.15), paint=st.trim); [k.box((0.34, 1.0, 0.24), (-w / 2 + (i + 0.5) * w / 7, 0, 3.84), paint=st.foot) for i in range(7)]; [k.box((0.5, 1.15, 0.5), (s * w / 2, 0, 4.22), rot=(0, s * -12, 0), paint=st.tones[1]) for s in (-1, 1)]; [k.fluted(s * w * 0.4, 0, 3.7, 0.46) for s in (-1, 1)]; k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, 0))
    lintel(-2.9, 2.2, 3.9, 10); lintel(2.6, 2.4, 3.9, -10)
    for x, y, h in ((-5.6, -0.8, 1.5), (-1.2, -2.0, 1.2), (3.9, -1.4, 1.7), (6.0, 1.4, 1.3), (0.0, 4.8, 2.4)): k.fluted(x, y, h, 0.48, broken=True)
    for x, y, w, t in ((-3.9, -1.6, 3.0, 8), (2.4, -2.6, 2.6, -12), (0, 5.4, 4.0, 0)):
        m = k.mark(); k.box((w, 0.95, 0.35), (0, 0, 0), paint=st.foot); k.box((w * 0.94, 0.8, 0.5), (0, 0, 0.35), paint=st.tones[0]); k.box((w, 0.95, 0.2), (0, 0, 0.85), paint=st.trim); [k.ball(0.16, (-w / 2 + (i + 0.5) * w / 6, -0.4, 0.6), paint=st.tones[2], sub=1) for i in range(6)]; k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    m = k.mark(); k.fluted(0, 0, 2.4, 0.48, broken=True); k.group(m, rot=(0, 82, -25)); k.group(m, loc=(-3.8, -4.6, 0.48)); [k.rock(r, (x, y, 0), paint=ROCK) for x, y, r in ((0.6, -4.2, 0.4), (4.9, -3.4, 0.5), (-6.4, 1.4, 0.45))]
    k.moss([(-2.9, 2.2, 4.5, 0.55), (5.0, -3.6, 0.3, 0.5), (0.4, 5.4, 1.05, 0.6)]); [k.bush(x, y, 0.55) for x, y in ((-6.0, 3.4), (6.0, 4.2), (1.0, 0.4))]; return k

ALL = { 'brambles': brambles, 'razorfen': razorfen, 'roost': lambda: roost('lm_harpy_roost', REDROCK, 123), 'roost_grey': lambda: roost('lm_harpy_roost_grey', Paint('#6e6a62', top='#96907f', dark=0.6, blotch=0.35, var='#5e5a54'), 123), 'raptornest': raptornest, 'hive': hive, 'twilight': twilight,
    'geyser': lambda: geyser('lm_geyser', MINERAL, POOL, 127), 'geyser_ice': lambda: geyser('lm_geyser_ice', Paint('#6c7a88', top='#a0b0bc', dark=0.55, blotch=0.35, smooth=True), Paint('#6ab0c4', top='#80c4d4', dark=1.0, blotch=0.1), 127, True), 'landing': landing, 'kurzen': kurzen, 'pirates': piratelanding, 'raceway': racetrack, 'jaedenar': jaedenar, 'dreadmist': dreadmist, 'jadefire': jadefire }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
