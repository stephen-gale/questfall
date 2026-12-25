# The Undercity's own (docs/capitals.md), each from its WoW picture: the Trade Quarter's great column with its counters held in arms
# of bone, the Temple of the Damned behind its giant skull, the War Quarter's fall of slime, the Apothecary's tanks, the Rogues'
# house of skull arches under crimson drapes, the Royal Quarter's dais, the inn, the shops, crook lamps and skulls.
#
#   python scripts/blender/capital_undercity.py <out dir> [name ...]
from capitalkit import *
from lm_pact2 import Dead, GOTHST, GOTH_R, GWOOD, IRON, ring
BN = P('#74727e', '#8e8c98', 0.66, 0.3, var='#7c7a86'); BNT = P('#a89c80', '#c0b496', 0.68, 0.3); STN = P('#54566c', '#686a80', 0.68, 0.3, var='#4a4c62'); STD = P('#383a4c', '#4a4c60', 0.68, 0.3); VIOLET = P('#443058', '#58406e', 0.72, 0.25); RIBV = P('#6c5a86', '#84709e', 0.72, 0.25); RUST = P('#4e3428', '#644436', 0.68, 0.35); MAG = P('#74183c', '#902850', 0.72, 0.3); TEALC = P('#246a68', '#348480', 0.75, 0.25)
SLIME = Paint('#50c018', top='#80e838', dark=0.9, blotch=0.2, glow=('#38a010', 0.3)); EMB = lit('#f09838', '#a85812', 0.32); LAN = lit('#f0c060', '#b87820', 0.4); BLUEG = lit('#6888d8', '#3048a0', 0.3); TANK = P('#38464c', '#4a5a60', 0.66, 0.3)
class Down(Cap, Dead):
    def __init__(self, n, seed): Cap.__init__(self, n, seed, GOTHST)
    def bskull(self, x, y, z, s=1.0, paint=None, turn=0, eyes=VOID):
        """A great skull: brow, sockets, nose, a row of teeth."""
        p = paint or BN; m = self.mark(); self.ball(0.55, (0, 0, 0.75), scale=(0.95, 1.1, 0.95), paint=p, sub=2); self.box((0.66, 0.6, 0.36), (0, -0.3, 0.12), paint=p, taper=1.15); self.box((0.86, 0.2, 0.13), (0, -0.52, 0.82), paint=p)
        [self.ball(0.17, (q * 0.23, -0.53, 0.68), scale=(1, 0.6, 1), paint=eyes, sub=1) for q in (-1, 1)]; self.prism([(-0.08, 0.38), (0.08, 0.38), (0, 0.56)], -0.65, -0.5, VOID); [self.box((0.1, 0.1, 0.18), (-0.22 + 0.11 * i, -0.6, 0.08), paint=BNT) for i in range(5)]; self.at(m, x, y, z, turn, s)
    def bone(self, pts, r, paint=None): self.tube(pts, [r * (1 - 0.8 * i / (len(pts) - 1)) + 0.02 for i in range(len(pts))], paint or BN, n=7)
    def crook(self, x, y, h, s=1, paint=None): self.bone([(x, y, 0), (x - s * 0.1, y, h * 0.5), (x, y, h * 0.85), (x + s * 0.4, y, h), (x + s * 0.8, y, h * 0.92), (x + s * 0.75, y, h * 0.78)], 0.24, paint)
    def lant(self, x, y, z, s=1.0): self.lamp(x, y, z, LAN, s * 1.5)
    def gate(self, y, w, h, x=0, z=0, paint=EMB, rim=None): self.hole(y - 0.05, w, h, x, z, h * 0.25, paint, 0.5); self.arch(y - 0.4, y + 0.2, w, h, 0.32, rim or BN, x, z, h * 0.25); self.arch(y - 0.25, y + 0.3, w + 0.64, h + 0.36, 0.2, STD, x, z, h * 0.25)
    def panel(self, x, y, z, w=1.0, h=2.6): self.prism([(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + h * 0.72), (x, z + h), (x - w / 2, z + h * 0.72)], y - 0.1, y, VIOLET); [self.tube([(x + s * w * 0.5, y - 0.12, z), (x + s * w * 0.5, y - 0.12, z + h * 0.7), (x, y - 0.12, z + h)], 0.07, RIBV, n=4) for s in (-1, 1)]; [self.tube([(x + s * w * 0.18, y - 0.12, z), (x + s * w * 0.18, y - 0.12, z + h * 0.6), (x, y - 0.12, z + h * 0.82)], 0.045, RIBV, n=4) for s in (-1, 1)]
    def drape(self, x0, x1, y, z, sag, d, paint): N = 7; v = [(x0 + (x1 - x0) * i / N, y - t * d, z - sag * math.sin(math.pi * i / N) - t * 0.7) for t in (0, 1) for i in range(N + 1)]; self.mesh(v + [(a, b + 0.03, c - 0.05) for a, b, c in v], [[i, i + 1, N + 2 + i, N + 1 + i] for i in range(N)] + [[2 * N + 2 + i, 2 * N + 3 + i, 3 * N + 4 + i, 3 * N + 3 + i] for i in range(N)], paint)

def bank(n):
    """The Trade Quarter's column: a gothic pier ribbed in violet, great arms of bone round it, a counter on each side under a slate canopy."""
    k = Down(n, 141); k.lathe([(4.6, 0), (4.6, 0.3), (4.2, 0.36)], (0, 0, 0), 16, STN); k.box((4.4, 4.4, 2.4), (0, 0, 0.3), paint=STN, taper=0.95); k.box((3.0, 3.0, 8.4), (0, 0, 2.4), paint=STD, taper=0.94)
    for t in range(4):
        m = k.mark(); k.panel(0, -1.48, 4.2, 2.0, 5.6); k.box((3.4, 1.4, 0.3), (0, -2.5, 2.7), rot=(16, 0, 0), paint=TANK); k.box((3.6, 0.2, 0.34), (0, -3.2, 2.4), paint=RUST); k.hole(-2.25, 1.9, 1.8, 0, 0.5, 0.2, EMB, 0.2); k.box((2.4, 0.7, 0.95), (0, -2.6, 0.36), paint=GWOOD); k.box((2.6, 0.85, 0.12), (0, -2.6, 1.3), paint=RUST); k.lant(1.35, -2.95, 1.8, 0.9); k.lant(-1.35, -2.95, 1.8, 0.9); k.bskull(0, -3.3, 2.5, 0.55); k.box((0.5, 0.5, 8.6), (1.5, -1.5, 2.4), paint=RUST, taper=0.9)
        k.tube([(2.3, -2.3, 0.3), (2.9, -2.9, 1.8), (2.4, -2.4, 3.8), (1.5, -1.5, 5.0)], [0.5, 0.46, 0.4, 0.2], BN, n=7); [k.tube([(2.75, -2.75, 1.6), (2.75 + dx, -2.75 + dy, 2.6), (2.75 + dx * 1.3, -2.75 + dy * 1.3, 3.2)], [0.18, 0.13, 0.03], BN, n=5) for dx, dy in ((0.7, 0.1), (0.5, -0.5), (-0.1, -0.7))]; k.group(m, rot=(0, 0, t * 90))
    k.box((3.4, 3.4, 0.5), (0, 0, 10.6), paint=RUST); return k
def sanctum(n):
    """The Temple of the Damned: a violet hall between vast horns, a green-lit stair up its front, a giant's skull fallen at one side, lanterns."""
    k = Down(n, 142); k.box((8.0, 3.4, 3.2), (0, 1.4, 0), paint=STN, taper=0.94); k.box((8.2, 3.6, 0.35), (0, 1.4, 3.1), paint=RUST); k.box((4.6, 3.0, 2.2), (0, 1.5, 3.4), paint=VIOLET, taper=0.85); [k.panel(s * 2.9, -0.32, 0.4, 1.4, 2.5) for s in (-1, 1)]; k.gate(-0.3, 1.9, 3.0, 0, 0.6, SLIME); [k.box((2.4, 0.5, 0.6 - 0.15 * i), (0, -0.9 - 0.46 * i, 0), paint=STD) for i in range(4)]
    k.gate(0.05, 1.5, 1.9, 0, 3.5, SLIME); k.ball(0.62, (0, 0.6, 6.2), paint=SLIME, sub=2); [k.tube([(math.cos(a) * 0.5, 0.6 + math.sin(a) * 0.5, 5.5), (math.cos(a) * 0.85, 0.6 + math.sin(a) * 0.85, 6.2), (math.cos(a) * 0.2, 0.6 + math.sin(a) * 0.2, 7.2)], [0.13, 0.12, 0.03], BN, n=5) for a in (0.5, 2.1, 3.7, 5.2)]
    for s in (-1, 1): k.bone([(s * 4.0, 0.2, 0.2), (s * 5.2, -0.4, 1.8), (s * 5.4, -0.4, 3.8), (s * 4.4, 0, 5.8)], 0.7); k.lant(s * 1.6, -0.9, 2.3, 1.2)
    k.bskull(-3.4, -1.7, 0, 1.9, turn=-18); k.bskull(2.2, -1.2, 0.0, 0.7); k.bskull(0, -0.6, 3.3, 0.7); return k
def barracks(n):
    """The War Quarter: a tower with a skull at its head pouring slime down its face, horns sweeping out, two arched bones hung with lanterns."""
    k = Down(n, 143); k.box((5.2, 3.4, 3.4), (0, 1.4, 0), paint=STN, taper=0.92); k.box((3.4, 2.6, 5.4), (0, 1.5, 3.2), paint=VIOLET, taper=0.8); k.box((5.0, 3.4, 0.35), (0, 1.4, 3.3), paint=RUST); k.box((3.2, 2.6, 0.4), (0, 1.5, 8.4), paint=RUST); k.bskull(0, 0.3, 7.0, 1.7, eyes=SLIME)
    k.prism([(-0.6, 0.2), (0.6, 0.2), (0.45, 7.3), (-0.45, 7.3)], -0.62, -0.3, SLIME); [k.box((0.3, 0.5, 6.6), (s * 0.85, -0.3, 0.2), paint=RUST) for s in (-1, 1)]; k.disc(1.9, (0, -1.4, 0.07), n=14, paint=SLIME); k.basin([(2.2, 0), (2.15, 0.35), (1.9, 0.32), (1.9, 0)], (0, -1.4, 0), 14, STN)
    for s in (-1, 1): k.bone([(s * 1.6, 0.6, 3.2), (s * 3.4, 0.2, 3.0), (s * 4.7, -0.1, 4.0), (s * 5.1, -0.2, 6.2)], 0.62); k.tube([(s * 2.6, -1.7, 0), (s * 3.3, -1.8, 1.3), (s * 3.0, -1.9, 2.8), (s * 2.0, -2.0, 3.7)], [0.24, 0.21, 0.18, 0.08], BNT, n=6); k.lant(s * 2.0, -2.0, 2.8, 1.3); k.gate(-0.28, 0.9, 1.9, s * 1.9, 0.1, EMB); k.rack(s * 4.1, -1.0, -s * 15)
    return k
def hall(n):
    """The Apothecarium: a stone vault with an ember-lit mouth, iron tanks slung before it on chains, pipes over its back, a green vat at each side."""
    k = Down(n, 144); k.box((7.4, 3.6, 3.4), (0, 1.4, 0), paint=STN, taper=0.95); k.box((7.6, 3.8, 0.35), (0, 1.4, 3.3), paint=RUST); k.tube([(-3.2, 1.4, 3.4), (-1.6, 1.4, 4.4), (0, 1.4, 4.8), (1.6, 1.4, 4.4), (3.2, 1.4, 3.4)], [1.4, 1.5, 1.5, 1.5, 1.4], STD, n=10); k.gate(-0.4, 2.4, 2.8, 0, 0.05, EMB); k.bskull(0, -0.8, 2.75, 0.6); [k.panel(s * 2.7, -0.38, 0.5, 1.2, 2.3) for s in (-1, 1)]
    for x, z, r in ((-2.7, 4.8, 0.62), (2.7, 4.9, 0.62), (-1.2, 5.6, 0.45), (1.3, 5.5, 0.45)): k.ball(r, (x, -0.1, z), scale=(1, 1, 1.15), paint=TANK, sub=2); k.ring(r * 1.02, z, 0.06, (x, -0.1), n=12, paint=RUST); k.tube([(x, -0.1, z + r), (x * 0.9, 0.8, z + r + 0.5), (x * 0.7, 1.6, 5.4)], 0.1, RUST, n=5); k.tube([(x, -0.1, z - r), (x, -0.4, 3.5)], 0.06, IRON, n=4)
    for s in (-1, 1): k.lathe([(1.0, 0), (0.95, 1.0), (1.1, 1.25), (0.9, 1.25), (0.85, 1.0)], (s * 2.9, -1.4, 0), 12, TANK); k.disc(0.9, (s * 2.9, -1.4, 1.14), n=12, paint=SLIME); [k.ball(q, (s * 2.9 + a, -1.4 + b, 1.18), paint=SLIME, sub=1) for a, b, q in ((0.2, 0.2, 0.24), (-0.35, -0.1, 0.18))]; k.lant(s * 1.7, -0.9, 2.2, 1.1)
    return k
def den(n):
    """The Rogues' Quarter: a squat eight-sided house, bone arches with skulls at their crowns, crimson drapes slung from its peak, hooks of bone."""
    k = Down(n, 145); k.loft(8, [(3.4, 0), (3.2, 3.0)], VIOLET, (0, 1.0), 22.5); k.loft(8, [(3.7, 2.9), (3.8, 3.3), (2.2, 4.4), (1.2, 4.9)], RUST, (0, 1.0), 22.5); k.loft(8, [(1.0, 4.8), (0.9, 6.0), (1.2, 6.2), (0.1, 7.2)], STD, (0, 1.0), 22.5); m = k.mark(); k.gate(0, 1.5, 2.4, 0, 0, EMB); k.bskull(0, -0.45, 2.3, 0.6); k.at(m, 0, -2.0, 0)
    for a in (-45, 45): m = k.mark(); k.gate(-3.0, 1.2, 2.1, 0, 0, EMB); k.bskull(0, -3.4, 2.0, 0.55); k.at(m, 0, 1.0, 0, a)
    for s in (-1, 1): k.crook(s * 3.9, -0.8, 4.6, -s); k.lant(s * 3.1, -0.8, 2.9, 1.2); k.drape(s * 0.4, s * 4.1, -0.7, 5.8, 1.3, 1.3, MAG); [k.prism([(s * 1.3 - 0.3, 3.7), (s * 1.3 + 0.3, 3.7), (s * 1.3 + 0.3, 4.4), (s * 1.3, 5.0), (s * 1.3 - 0.3, 4.4)], -1.5, -0.6, BN), k.prism([(s * 1.3 - 0.16, 3.85), (s * 1.3 + 0.16, 3.85), (s * 1.3 + 0.16, 4.3), (s * 1.3, 4.7), (s * 1.3 - 0.16, 4.3)], -1.56, -0.7, SLIME)]
    return k
def throne(n):
    """The Royal Quarter: a round dais in three steps, four piers holding a ring of rust-red stone over it, lanterns about a horned skull, her seat."""
    k = Down(n, 146); [k.cyl(3.4 - 0.5 * i, 3.45 - 0.5 * i, 0.22, (0, 0, 0.22 * i), n=16, paint=(STN, STD, STN)[i]) for i in range(3)]
    for sx in (-1, 1):
        for sy in (-1, 1): x, y = sx * 2.75, sy * 2.1; k.box((1.0, 1.0, 0.6), (x, y, 0), paint=STD); k.box((0.62, 0.62, 4.4), (x, y, 0.5), paint=STN, taper=0.92); k.box((1.1, 1.1, 0.4), (x, y, 4.7), paint=RUST); k.crook(x + sx * 0.5, y, 4.0, sx, BNT) if sy < 0 else None
    for t in range(4): m = k.mark(); L = 6.2 if t % 2 == 0 else 5.0; k.box((L, 0.7, 0.55), (0, -2.1 if t % 2 == 0 else -2.75, 5.0), paint=RUST); k.group(m, rot=(0, 0, t * 90))
    k.box((1.5, 0.9, 0.7), (0, 0.6, 0.6), paint=STD); k.box((1.6, 0.3, 2.8), (0, 1.1, 0.6), paint=VIOLET, taper=0.8); k.panel(0, 0.94, 1.2, 1.0, 2.0); [k.bone([(s * 0.7, 1.1, 2.6), (s * 1.2, 1.0, 3.2), (s * 1.0, 0.9, 4.2)], 0.18) for s in (-1, 1)]; [k.box((0.25, 0.8, 0.5), (s * 0.7, 0.5, 1.25), paint=RUST) for s in (-1, 1)]
    k.bskull(0, -2.6, 4.7, 0.8, BNT); [k.bone([(s * 0.3, -2.6, 5.4), (s * 1.0, -2.7, 5.5), (s * 1.3, -2.8, 6.2)], 0.14, BNT) for s in (-1, 1)]; [k.lant(x, -2.6, 3.9, 1.2) for x in (-1.2, 0, 1.2)]; return k
def tavern(n):
    """The inn: a wide ember-lit vault under a curl of bone, its black sign hung from a bracket, tables."""
    k = Down(n, 147); k.box((6.2, 3.4, 3.6), (0, 1.2, 0), paint=STN, taper=0.94); k.box((6.4, 3.6, 0.35), (0, 1.2, 3.5), paint=RUST); k.hip(5.6, 3.0, 3.8, 1.5, GOTH_R, at=(0, 1.2), rows=4, tip=0.4, over=0.4, curve=0.2); k.arch(-0.8, 0, 3.2, 2.7, 0.45, RUST); k.hole(-0.5, 3.2, 2.7, paint=EMB); k.arch(-0.6, -0.45, 1.5, 2.0, 0.2, BN); k.hole(-0.56, 1.5, 2.0, paint=VOID); [k.crook(s * 2.6, -0.9, 4.4, s) for s in (-1, 1)]; [k.lant(s * 3.3, -0.9, 2.6, 1.2) for s in (-1, 1)]; k.bskull(0, -0.9, 2.9, 0.7)
    k.tube([(1.2, -0.6, 4.2), (1.2, -2.0, 4.3)], 0.07, IRON, n=5); k.box((0.12, 1.0, 1.0), (1.2, -1.45, 3.1), paint=GWOOD); k.box((0.18, 0.4, 0.45), (1.2, -1.45, 3.35), paint=BNT); k.table(-3.0, -2.2, 0.95); k.table(3.0, -2.2, 0.95); return k
def shop(k, w=5.0): k.box((w, 2.6, 2.9), (0, 1.3, 0), paint=STN, taper=0.95); k.box((w + 0.2, 2.8, 0.3), (0, 1.3, 2.85), paint=RUST); k.hip(w - 0.3, 2.4, 3.1, 1.3, GOTH_R, at=(0, 1.3), rows=3, tip=0.3, over=0.35, curve=0.2)
def market(n):
    """The Trade Quarter's stalls: two awnings of teal and violet in patches, their poles crooks of bone, counters of odds and ends."""
    k = Down(n, 148); shop(k, 6.0); k.gate(0, 1.2, 2.1, 0, 0, EMB)
    for s, a, b in ((-1, TEALC, VIOLET), (1, MAG, VIOLET)): k.awning(s * 2.3, -0.05, 2.7, 2.1, 2.7, 1.8, [a, b], 4, 0.3); [k.bone([(s * 2.3 + q * 1.3, -1.8, 0), (s * 2.3 + q * 1.4, -1.9, 1.2), (s * 2.3 + q * 1.25, -1.8, 2.5)], 0.13) for q in (-1, 1)]; k.box((2.2, 0.75, 0.9), (s * 2.3, -1.2, 0), paint=GWOOD); k.box((2.4, 0.95, 0.12), (s * 2.3, -1.2, 0.9), paint=RUST); k.goods(s * 2.3, -1.2, 1.02, 1.9, 0.4, 5); k.lant(s * 2.3, -1.9, 1.5, 0.8)
    k.bskull(0, -0.5, 2.1, 0.45); return k
def blacksmith(n): k = Down(n, 149); shop(k, 4.6); k.hole(-0.06, 2.6, 2.2, 0, 0, 0.3, EMB, 0.2); k.arch(-0.35, 0.05, 2.6, 2.2, 0.3, RUST, point=0.3); k.box((0.8, 0.8, 5.4), (1.9, 1.9, 0), paint=STD, taper=0.8); k.box((1.5, 1.0, 0.85), (-1.4, -1.0, 0), paint=STD); k.flame(-1.4, -1.0, 0.8, 0.8); k.anvil(0.4, -1.4, 1.05, 8); k.rack(2.1, -0.9, -16); k.bskull(0, -0.5, 2.3, 0.5); return k
def home_a(n): k = Down(n, 150); shop(k, 4.4); k.gate(0, 1.2, 2.1, 0, 0, EMB); [k.gwin(s * 1.5, -0.05, 0.9, 0.44, 1.1) for s in (-1, 1)]; [k.crook(s * 2.5, -0.5, 3.4, s) for s in (-1, 1)]; k.lant(1.0, -0.8, 1.7, 1.0); return k
def home_b(n): k = Down(n, 151); k.loft(8, [(2.3, 0), (2.15, 2.9)], STN, (0, 1.2), 22.5); k.loft(8, [(2.5, 2.8), (2.55, 3.1), (1.5, 4.3), (0.7, 5.0), (0.05, 6.4)], TANK, (0, 1.2), 22.5); k.gate(-0.95, 1.1, 2.0, 0, 0, EMB); k.bskull(0, -1.4, 1.95, 0.45); k.lant(-1.4, -1.3, 1.7, 1.0); k.bone([(-1.9, -0.2, 0), (-2.6, -0.6, 1.4), (-2.1, -0.5, 3.0)], 0.26); return k
def vats(n): k = Down(n, 152); [(k.lathe([(r, 0), (r * 0.95, h), (r * 1.1, h + 0.2), (r * 0.92, h + 0.2), (r * 0.88, h)], (x, y, 0), 12, TANK), k.disc(r * 0.92, (x, y, h + 0.1), n=12, paint=SLIME), k.ring(r * 1.0, h * 0.5, 0.06, (x, y), n=12, paint=RUST), k.ball(r * 0.22, (x + 0.15, y, h + 0.12), paint=SLIME, sub=1)) for x, y, r, h in ((-0.9, 0, 0.95, 1.2), (1.0, 0.3, 0.75, 0.9), (0.4, -1.1, 0.5, 0.6))]; k.tube([(-0.9, 0.9, 0.6), (0.2, 1.2, 1.2), (1.0, 0.9, 0.7)], 0.1, RUST, n=6); return k
def lamp(n): k = Down(n, 153); k.lathe([(0.36, 0), (0.24, 0.3), (0.15, 0.4)], (0, 0, 0), 7, STD); k.crook(0, 0, 3.4, 1); k.lant(0.75, 0, 1.8, 1.1); k.bskull(0, -0.18, 1.5, 0.24); return k
def skull(n): k = Down(n, 154); k.bskull(0, 0.2, 0, 1.6, turn=-14); [k.bone([(x, 0.6, 0), (x * 1.2, 0.3, 0.9), (x * 0.9, -0.1, 1.5)], 0.14) for x in (-1.5, 1.4)]; return k
main({f.__name__: f for f in (bank, sanctum, barracks, hall, den, throne, tavern, market, blacksmith, home_a, home_b, vats, lamp, skull)}, 'uc')
