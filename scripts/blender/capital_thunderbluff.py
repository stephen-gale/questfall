# Thunder Bluff's own (docs/capitals.md), each from its WoW picture: the great totem tower with its bull's head, the three rises'
# halls (the hunters' in humped sails of hide, the spirits' tepee over the pools' cave, the elders' lodge), the laced lodges and
# tents of the high rise, the wind totem's hide vanes.
#
#   python scripts/blender/capital_thunderbluff.py <out dir> [name ...]
from capitalkit import *
from lm_pact2 import Taur, TEALP, REDP, LOGT, BROWNHIDE, BARE, WHITEP, WHITEHIDE, BEAM_L, GREYPLANK, LASH, ring, BONE
TEAL = P('#4c8a80', '#6aa498', 0.72, 0.35, var='#5e8c7c'); HIDE = P('#a89a88', '#c0b2a0', 0.74, 0.3, var='#948674'); ORANGE = P('#94582c', '#ac703e', 0.72, 0.3, var='#7e4a28'); ROPES = P('#8c7448', '#a88e5e', 0.75, 0.3); DOORG = lit('#c88030', '#8a4a14', 0.25); CLIFF = P('#8c6444', '#a87c58', 0.66, 0.35, var='#7a5438'); POOL = lit('#60b0c0', '#307888', 0.35); GRASSY = Paint('#5a7a2c', top='#76943c', dark=0.7, blotch=0.4)
class Bluff(Cap, Taur):
    def __init__(self, n, seed): Cap.__init__(self, n, seed, dw.GREY)
    def rope(self, r, z, x=0, y=0, t=0.1): self.ring(r, z, t, (x, y), n=14, paint=ROPES)
    def goat(self, s, x, y, z, k=1.0): self.tube([(s * x, y, z), (s * (x + 0.8 * k), y - 0.1, z + 0.12 * k), (s * (x + 1.25 * k), y - 0.12, z + 0.75 * k)], [0.26 * k, 0.2 * k, 0.03], BARE, n=7)
    def way(self, y, w, h, z=0.0, paint=DOORG): self.prism([(-w / 2, z), (w / 2, z), (w * 0.42, z + h * 0.6), (0, z + h), (-w * 0.42, z + h * 0.6)], y - 0.12, y + 0.5, paint); [self.tube([(s * w * 0.56, y - 0.15, z), (s * w * 0.5, y - 0.15, z + h * 0.6), (s * 0.02, y - 0.15, z + h * 1.06)], 0.13, BARE, n=5) for s in (-1, 1)]
    def steps_(self, y, w=1.8, n=3): [self.box((w, 0.42, 0.17 * (n - i)), (0, y - i * 0.4, 0), paint=GREYPLANK if i % 2 else BEAM_L) for i in range(n)]
    def jars(self, spots):
        for i, (x, y, s) in enumerate(spots): c = (P('#a88428', '#c4a040'), TEAL, REDP)[i % 3]; self.cyl(0.36 * s, 0.4 * s, 0.6 * s, (x, y, 0), n=9, paint=c); self.cyl(0.44 * s, 0.42 * s, 0.12 * s, (x, y, 0.58 * s), n=9, paint=WHITEP)

def tower(n):
    """The totem tower: one vast trunk on a log deck, roped at its waist, scales of red, teal and white over it, a bull's head with great horns."""
    k = Bluff(n, 121); k.cyl(3.5, 3.6, 0.5, (0, 0, 0), n=14, paint=BROWNHIDE); k.cyl(3.55, 3.5, 0.12, (0, 0, 0.48), n=14, paint=GREYPLANK); k.cyl(2.35, 1.95, 4.4, (0, 0, 0.5), n=12, paint=LOGT, rings=3, jitter=0.03); [k.rope(2.08, 4.5 + 0.2 * i, t=0.13) for i in range(4)]
    k.cyl(1.98, 1.85, 5.6, (0, 0, 5.2), n=12, paint=WHITEP); R = 1.95
    for b, z in enumerate((5.35, 6.35, 7.35, 8.35)):
        for i in range(12): m = k.mark(); k.prism([(-0.44, 0.75), (-0.44, 0.35), (0, 0), (0.44, 0.35), (0.44, 0.75), (0, 1.0)], -R - 0.06 + b * 0.02, -R + 0.25, (REDP, TEAL, HIDE, REDP)[(i + b * 2) % 4]); k.group(m, rot=(0, 0, i * 30 + (b % 2) * 15)); k.group(m, loc=(0, 0, z))
    [k.cyl(2.06, 2.04, 0.22, (0, 0, z), n=12, paint=REDP) for z in (5.1, 9.45)]; k.cyl(1.95, 2.1, 0.5, (0, 0, 9.6), n=12, paint=LOGT)
    k.box((3.0, 2.9, 2.2), (0, 0, 10.0), paint=LOGT, taper=0.86); k.box((2.0, 1.4, 1.4), (0, -1.5, 9.8), paint=WHITEP, taper=0.85); k.box((2.1, 1.5, 0.22), (0, -1.5, 10.3), paint=REDP); [k.ball(0.17, (s * 0.5, -2.2, 10.05), paint=VOID, sub=1) for s in (-1, 1)]; [k.prism([(s * 0.35, 11.35), (s * 1.0, 11.6), (s * 1.0, 11.95), (s * 0.35, 11.75)], -1.55, -1.2, TEAL) for s in (-1, 1)]; k.box((3.05, 2.95, 0.25), (0, 0, 11.95), paint=REDP, taper=0.92); k.cyl(1.5, 0.3, 0.5, (0, 0, 12.2), n=8, paint=LOGT)
    for s in (-1, 1): k.tube([(s * 1.3, 0, 11.3), (s * 2.6, -0.1, 11.4), (s * 3.3, -0.2, 12.0), (s * 3.4, -0.3, 13.0)], [0.5, 0.42, 0.28, 0.04], BARE, n=8); [k.ring(q, 11.3, 0.05, (s * (1.6 + 0.4 * j), 0), n=6, paint=REDP) for j, q in ()]
    k.way(-2.25, 1.7, 2.5, 0.55); k.steps_(-3.7, 2.2, 3); [k.carvedpost(s * 1.45, -3.4, 1.9, 0.27, TEALP) for s in (-1, 1)]; [k.tube([(math.cos(a) * 3.4, math.sin(a) * 3.4, 0.4), (math.cos(a) * 1.95, math.sin(a) * 1.95, 3.6)], 0.17, BARE, n=5) for a in (0.2, 1.1, 2.04, 2.94, 3.6, 5.8)]; return k
def lodge(k, r, hide, top, log=True, h=1.0):
    """A low round lodge: laced hide walls between posts, a broad laced roof up to a peak."""
    k.cyl(r * 0.95, r * 0.98, 1.9 * h, (0, 0, 0), n=12, paint=hide); k.cone([(r * 1.2, 1.6 * h), (r * 0.85, 2.3 * h), (r * 0.4, 3.2 * h), (r * 0.14, 4.3 * h)], 10, top); k.loft(10, [(r * 1.21, 1.5 * h), (r * 1.21, 1.63 * h)], REDP); [k.tube([(x, y, 0), (x * 1.06, y * 1.06, 1.6 * h)], 0.14, BARE, n=5) for x, y in ring(10, r * 1.06)]; [k.tube([(x, y, 4.0 * h), (-x * 1.3, -y * 1.3, 5.3 * h)], 0.09, BEAM_L, n=5) for x, y in ring(5, r * 0.15)]
def tavern(n):
    """The lodge of rest, after Spiritual Healing: a hide hall under one great carved ridge log that ends in horns, drums and jars at its door."""
    k = Bluff(n, 122); W = 3.3
    for s in (-1, 1): k.mesh([(s * W, -2.0, 1.3), (s * W, 3.4, 1.3), (s * 0.1, 3.6, 3.5), (s * 0.1, -2.4, 4.2)], [[0, 1, 2, 3]], HIDE, thick=0.12) if False else k.mesh([(s * W, -2.0, 1.3), (s * W, 3.4, 1.3), (s * 0.1, 3.6, 3.5), (s * 0.1, -2.4, 4.2), (s * W, -2.0, 1.15), (s * W, 3.4, 1.15), (s * 0.1, 3.6, 3.35), (s * 0.1, -2.4, 4.05)], [[0, 1, 2, 3], [4, 5, 6, 7], [0, 3, 7, 4], [0, 1, 5, 4], [1, 2, 6, 5]], HIDE); [k.tube([(s * W * 1.02, y, 1.3), (s * 0.1, y, 4.2 - (y + 2.4) * 0.115)], 0.07, LASH, n=4) for y in (-1.9, -0.6, 0.8, 2.2)]; k.box((0.3, 5.2, 1.35), (s * W * 0.93, 0.7, 0), paint=HIDE); [k.carvedpost(s * W * 1.0, y, 1.5, 0.26) for y in (-2.0, 0.7, 3.3)]
    k.prism([(-W * 0.92, 0), (W * 0.92, 0), (W * 0.92, 1.2), (0, 3.9), (-W * 0.92, 1.2)], -1.9, -1.7, HIDE); k.box((W * 1.95, 0.24, 0.3), (0, -1.95, 1.25), paint=LOGT); k.tube([(0, -3.2, 4.65), (0, -2.2, 4.4), (0, 1.0, 3.95), (0, 4.0, 3.5)], [0.34, 0.4, 0.38, 0.32], LOGT, n=8); [k.cyl(0.44, 0.44, 0.14, (0, y, z), rot=(94, 0, 0), n=9, paint=REDP) for y, z in ((-2.6, 4.5), (-1.7, 4.35))]
    [k.goat(s, 0.2, -2.9, 4.5, 0.9) for s in (-1, 1)]; k.way(-2.0, 1.5, 2.3); k.jars([(-2.1, -2.6, 1), (-2.7, -3.0, 0.8), (2.2, -2.7, 1.05)]); k.cyl(0.5, 0.5, 0.5, (2.9, -3.1, 0), n=10, paint=LOGT); k.sign(1.3, -2.0, 2.0); return k
def market(n):
    """The trade lodge, after the bank: teal roof patches, a smoke lantern, hides and baskets on two stalls."""
    k = Bluff(n, 123); lodge(k, 2.7, BROWNHIDE, TEAL); k.way(-2.75, 1.4, 2.2); [k.goat(s, 1.0, -2.95, 1.9, 0.7) for s in (-1, 1)]
    for s, c in ((-1, REDP), (1, TEAL)): k.awning(s * 3.7, -1.3, 2.0, 1.9, 2.4, 1.4, [c, HIDE], 4, 0.25); k.box((1.8, 0.7, 0.8), (s * 3.7, -2.2, 0), paint=LOGT); k.box((2.0, 0.9, 0.1), (s * 3.7, -2.2, 0.8), paint=BARE); k.goods(s * 3.7, -2.2, 0.9, 1.6, 0.4, 5); [k.tube([(s * 3.7 + q * 0.95, -2.6, 0), (s * 3.7 + q * 0.95, -2.6, 2.0)], 0.08, BARE, n=5) for q in (-1, 1)]
    k.jars([(-1.8, -3.2, 0.9), (1.8, -3.2, 0.9)]); return k
def blacksmith(n):
    """The weapon-lodge: a teal hide peak on splayed log legs, open under, a forge ring and racks."""
    k = Bluff(n, 124); k.cone([(3.1, 1.9), (2.0, 2.6), (1.0, 3.9), (0.45, 5.2)], 8, TEAL); k.loft(8, [(3.12, 1.78), (3.12, 1.93)], REDP); [k.tube([(x * 1.12, y * 1.12, 0), (x * 0.9, y * 0.9, 2.1)], [0.28, 0.2], LOGT, n=6) for x, y in ring(8, 3.0) if y > -2.2]; [k.tube([(x, y, 4.8), (-x, -y, 6.2)], 0.1, BEAM_L, n=5) for x, y in ring(4, 0.5)]; k.cyl(1.9, 2.0, 1.5, (0, 1.2, 0), n=10, paint=BROWNHIDE)
    [k.rock(0.42, (math.cos(a) * 0.85 - 1.0, math.sin(a) * 0.85 - 1.5, 0.1), paint=dw.GREY.tones[1]) for a in (0, 1, 2, 3, 4, 5.2)]; k.flame(-1.0, -1.5, 0.15, 0.95); k.anvil(0.7, -1.9, 1.05, 8); k.rack(2.3, -1.8, -20); return k
def home_a(n): k = Bluff(n, 125); k.cone([(2.3, 0.1), (1.9, 1.9), (1.95, 2.1)], 9, HIDE); k.cone([(2.2, 2.0), (1.4, 2.6), (1.15, 4.2), (1.2, 4.35)], 9, HIDE); k.cone([(1.45, 4.25), (0.8, 4.9), (0.15, 6.0)], 9, HIDE); [k.loft(9, [(r, z), (r, z + 0.13)], REDP) for r, z in ((2.24, 1.92), (1.48, 4.18))]; k.way(-2.15, 1.3, 1.9); k.jars([(1.7, -2.2, 0.9)]); k.carvedpost(-1.6, -2.3, 1.6, 0.25, TEALP); return k
def home_b(n): k = Bluff(n, 126); lodge(k, 2.1, BROWNHIDE, ORANGE, h=0.95); k.way(-2.15, 1.25, 1.9); k.jars([(-1.7, -2.4, 0.9), (-2.2, -2.1, 0.7)]); return k
def hold(n):
    """Spirit Rise's tepee: tall white hides out of a skirt of logs, its poles crossed high like a crown, spirit posts before it."""
    k = Bluff(n, 127); k.cyl(3.6, 3.8, 0.5, (0, 0.3, 0), n=14, paint=BROWNHIDE); k.cone([(3.1, 0.5), (2.2, 1.9), (1.3, 3.7), (0.5, 5.8)], 10, HIDE, at=(0, 0.3)); [k.tube([(x, y + 0.3, 5.0), (x * 0.05, y * 0.05 + 0.3, 6.2), (-x * 1.9, -y * 1.9 + 0.3, 8.6)], [0.14, 0.13, 0.1], BEAM_L, n=5) for x, y in ring(9, 0.8)]; [k.tube([(math.cos(a) * 3.7, 0.3 + math.sin(a) * 3.7, 0), (math.cos(a) * 2.4, 0.3 + math.sin(a) * 2.4, 1.9)], 0.2, BARE, n=5) for a in (0.1, 0.9, 1.7, 2.5, 3.2)]
    k.way(-2.75, 1.6, 2.4, 0.45); k.steps_(-3.6, 2.0, 3); [k.pole(s * 3.3, -2.6, 3.4, 0.32, ((0.66, 0.6),)) for s in (-1, 1)]; k.jars([(-1.7, -3.7, 0.9), (1.7, -3.7, 0.9)]); return k
def hall(n):
    """The Pools of Vision: the mouth of the cave under Spirit Rise, a stone eye with blue light in it, a skull and feathers over it."""
    k = Bluff(n, 128); [k.rock(r, (x, y, z), scale=(1, 0.9, 1.1), paint=CLIFF) for x, y, z, r in ((-2.4, 0.6, 0.7, 1.7), (2.4, 0.6, 0.7, 1.7), (0, 1.5, 1.6, 2.4), (-1.4, 0.6, 2.8, 1.4), (1.4, 0.6, 2.8, 1.4), (0, 0.6, 3.6, 1.4))]; k.arch(-1.0, 0.5, 2.0, 2.8, 0.55, CLIFF, point=0.5); k.hole(-0.75, 2.0, 2.8, point=0.5, paint=VOID); k.disc(1.2, (0, -1.9, 0.06), n=12, paint=POOL); k.basin([(1.5, 0), (1.45, 0.25), (1.2, 0.22), (1.2, 0)], (0, -1.9, 0), 12, dw.GREY.tones[0]); k.skull(0, -1.15, 3.1, 0.5); [k.carvedpost(s * 1.9, -1.9, 1.7, 0.27, TEALP) for s in (-1, 1)]; [k.ball(0.8, (x, 0.9, z), scale=(1.4, 1.1, 0.35), paint=GRASSY, sub=2, jitter=0.1) for x, z in ((-1.4, 4.1), (1.2, 4.2), (0, 4.8))]; return k
def grove(n):
    """The Hall of Elders: a broad white lodge ringed by logs, a carved crescent and claws over its door."""
    k = Bluff(n, 129); lodge(k, 3.4, HIDE, HIDE, h=1.05); k.way(-3.4, 1.7, 2.5); k.tube([(math.cos(math.radians(a)) * 0.95, -3.7, 3.5 + math.sin(math.radians(a)) * 0.95) for a in range(150, 400, 30)], [0.04, 0.14, 0.2, 0.24, 0.24, 0.2, 0.14, 0.09, 0.04][:9], BARE, n=6); [k.pole(s * 4.2, -2.6, 3.6, 0.34, ((0.64, 0.7),)) for s in (-1, 1)]; k.jars([(-1.9, -4.2, 0.9), (1.9, -4.2, 0.9)]); return k
def barracks(n):
    """The Hunter's Hall: great humped sails of laced hide, the front one swept up to a horned peak, painted drums and targets before it."""
    k = Bluff(n, 130); W = 2.9
    for i, (y0, y1, h, b) in enumerate(((-1.9, 0.5, 6.2, 1.5), (0.5, 2.5, 4.3, 0.5), (2.5, 4.2, 3.2, 0.2))):
        N = 8; w = W * (1 - 0.1 * i)
        for s in (-1, 1): f = lambda t, y, H: (s * w * (1 - t ** 1.7) ** 0.8, y, H * t); A = [f(j / N, y0 - b * (j / N) ** 2 * 0.4, h) for j in range(N + 1)]; B = [f(j / N, y1, h * 0.84) for j in range(N + 1)]; k.mesh(A + B + [(x * 0.96, y + 0.02, z * 0.97) for x, y, z in A + B], [[j, j + 1, N + 2 + j, N + 1 + j] for j in range(N)] + [[2 * N + 2 + j, 2 * N + 3 + j, 3 * N + 4 + j, 3 * N + 3 + j] for j in range(N)], HIDE); k.tube(A, 0.13, BARE, n=5); k.tube([((a[0] + c[0]) / 2 * 1.02, (a[1] + c[1]) / 2, (a[2] + c[2]) / 2 + 0.03) for a, c in zip(A, B)], 0.06, LASH, n=4)
        k.prism([(-w * 0.93, 0), (w * 0.93, 0)] + [(q * w * 0.93 * (1 - t ** 1.7) ** 0.8, h * 0.93 * t) for q, ts in ((1, (0.3, 0.55, 0.8)), (0, (0.98,)), (-1, (0.8, 0.55, 0.3))) for t in ts], y0 + 0.12, y0 + 0.2, BROWNHIDE if i == 0 else HIDE)
    k.ball(0.24, (0, -2.55, 6.25), paint=BARE, sub=1); k.cyl(0.12, 0, 0.7, (0, -2.55, 6.35), n=6, paint=BARE); k.way(-1.85, 1.6, 2.4); k.box((3.4, 0.1, 0.25), (0, -1.82, 2.75), paint=REDP); k.skull(0, -2.0, 3.2, 0.5); [k.cyl(0.62, 0.62, 0.85, (s * x, y, 0), n=10, paint=c) for s, x, y, c in ((-1, 2.4, -2.7, ORANGE), (1, 2.4, -2.7, REDP), (1, 3.4, -2.3, ORANGE), (-1, 3.4, -2.3, REDP))]; [k.cyl(0.66, 0.66, 0.1, (s * x, y, 0.82), n=10, paint=WHITEP) for s in (-1, 1) for x, y in ((2.4, -2.7), (3.4, -2.3))]; k.rack(-3.6, -1.0, 40); return k
def mill(n):
    """A wind totem: a log mast on a hide drum, its vanes laced hide."""
    k = Bluff(n, 131); k.cone([(1.6, 0), (1.3, 1.5), (0.7, 2.6)], 8, HIDE); k.cyl(0.36, 0.26, 5.6, (0, 0, 0), n=8, paint=LOGT); [k.cyl(0.4, 0.4, 0.14, (0, 0, z), n=8, paint=REDP) for z in (3.2, 4.4)]; k.tube([(0, 0.4, 5.2), (0, -0.9, 5.2)], 0.2, BEAM_L, n=6); m = k.mark()
    for i in range(6): q = k.mark(); k.box((0.09, 0.1, 2.3), (0, 0, 0.1), paint=BARE); k.prism([(0.05, 0.6), (0.6, 0.95), (0.75, 2.1), (0.05, 2.25)], -0.05, 0.03, (HIDE, TEAL, REDP)[i % 3]); k.group(q, rot=(0, i * 60, 0))
    k.group(m, loc=(0, -0.85, 5.2)); return k
def totem(n): k = Bluff(n, 132); k.pole(0, 0, 4.9, 0.46, ((0.6, 0.95),), horns=True); return k
def bonfire(n): k = Bluff(n, 133); [k.rock(0.36, (math.cos(a) * 1.3, math.sin(a) * 1.3, 0), paint=dw.GREY.tones[i % 3]) for i, a in enumerate(j * 0.785 for j in range(8))]; [k.tube([(math.cos(a) * 0.9, math.sin(a) * 0.9, 0.1), (0, 0, 1.2)], 0.13, LOGT, n=5) for a in (0.3, 1.4, 2.5, 3.6, 4.7, 5.8)]; k.flame(0, 0, 0.3, 1.4); return k
def sign(n): k = Bluff(n, 134); [k.carvedpost(s * 0.75, 0, 1.6, 0.17, c) for s, c in ((-1, TEALP), (1, REDP))]; k.prism([(-0.62, 0.35), (0, 0.22), (0.62, 0.35), (0.55, 1.4), (0, 1.52), (-0.55, 1.4)], -0.08, 0.02, P('#6a2c1c', '#803a26')); k.star(0, -0.08, 0.9, 0.3, BARE, 5, 0.05); return k
main({f.__name__: f for f in (tower, tavern, market, blacksmith, home_a, home_b, hold, hall, grove, barracks, mill, totem, bonfire, sign)}, 'tb')
