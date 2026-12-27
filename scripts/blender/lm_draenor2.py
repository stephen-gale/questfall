# The rest of Outland's landmarks from WoW's own pictures (Steve 2026-12-24, batch 6, the second half; the first and the kit are
# lm_draenor.py): the Black Temple, Hellfire's citadel and fel orc holds, the Legion's camps, thrones and pools, the fel reaver, the
# altar in Shadowmoon, the Mag'har, the blood elves' tower, the manaforges, Tempest Keep, the ethereals' domes and camps, the goblins'
# town and bridge, Kirin'Var, the Apexis crystals, Oshu'gun and Nagrand's stones, Shatter Point and the torn sky.
#
#   python scripts/blender/lm_draenor2.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_draenor
from lm_draenor import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
TEMPLE = Stone('#5e564c', '#50483f', '#6c6458', '#7c7464', '#3e3a34', '#2a2724'); BRONZE = P('#6e5434', '#8c6e48', 0.7, 0.3, var='#5c452a'); FELFIRE = Paint('#7ae01c', dark=1.0, glow=('#5cc010', 0.3)); FELF2 = Paint('#d0f870', dark=1.0, glow=('#a0e040', 0.3)); PANF = P('#1e2c28', '#2e423a', 0.7, 0.2)
FELROCK = Stone('#6a5440', '#5c4836', '#785f48', '#86694e', '#4a3a2e', '#2e241e'); FIRON = P('#36343e', '#4c4a56', 0.7, 0.25, var='#2c2a34'); FSTEEL = P('#8e8c98', '#b4b2be', 0.6, 0.2); FROOF = Roof('#5c3426', '#4c2a20', '#3a2620'); FSTAKE = P('#5a5660', '#767280', 0.65, 0.35, var='#4a4650')
FELIRON = P('#2a221e', '#40342c', 0.7, 0.3, var='#221c1a'); FELTRIM = P('#46601c', '#5e7c28', 0.8, 0.2); FELGEM = Paint('#a8d820', top='#d0f060', dark=0.8, glow=('#80b010', 0.25)); SHADOW = Paint('#5a4838', top='#4a5a3c', dark=0.55, blotch=0.35, var='#44443a'); FELPOOL = Paint('#5ca81c', dark=1.0, glow=('#48980c', 0.16)); SCORCH = Paint('#2c2e28', top='#3c4036', dark=0.7, blotch=0.4)
SHADEROCK = Paint('#36443c', top='#4c5e50', dark=0.55, blotch=0.4, var='#2e3a34'); HFROCK = Paint('#7e3422', top='#a04a30', dark=0.6, blotch=0.35, var='#6c2c1e'); VFIRE = Paint('#7a4ae8', dark=1.0, glow=('#6030d8', 0.32)); VF2 = Paint('#d0b0ff', dark=1.0, glow=('#a878f0', 0.3)); GREYSTONE = Stone('#5e6468', '#50565a', '#6c7276', '#7a8084', '#444a4e', '#303436')
CLAY = P('#8e6e50', '#a88664', 0.75, 0.3, var='#7c5e44'); CLAYD = P('#6e5038', '#866448', 0.7, 0.3); REDHIDE2 = P('#8a2e20', '#a84030', 0.75, 0.3, var='#742418'); BONEP = P('#b0a48c', '#ccc0a8', 0.65, 0.25)
BEWHITE = Stone('#b8ac9c', '#a89c8e', '#c6baaa', '#c89a40', '#8a7e74', '#6e645c'); BERED = P('#9c2218', '#c03426', 0.75, 0.25, var='#861c14'); BEGOLD = P('#b0802c', '#d4a444', 0.75, 0.2); REDGEM = Paint('#e8303c', dark=1.0, glow=('#c81830', 0.3)); BLUEDOME = P('#4c5a78', '#667694', 0.7, 0.25)
FORGE = P('#5c5474', '#7c7498', 0.6, 0.3, var='#4e4664'); FORGED = P('#38324a', '#504866', 0.65, 0.3); COPPER = P('#a4602c', '#c88044', 0.7, 0.25); ARCANE = Paint('#c04cd4', dark=1.0, glow=('#a830c0', 0.28)); ARC2 = Paint('#f0c0ff', dark=1.0, glow=('#d890f0', 0.35)); NETHER = Paint('#4a3a6a', top='#645288', dark=0.55, blotch=0.35, var='#3e305a')
CRYSV = Paint('#7a7ae0', top='#a8a8f4', dark=0.6, blotch=0.15, glow=('#5050c0', 0.14)); CRYSR = Paint('#d04848', top='#f08070', dark=0.6, blotch=0.15, glow=('#a82828', 0.14)); ETHM = P('#3a3242', '#544a5e', 0.7, 0.25, var='#30283a'); BUBBLE = Paint('#c85ad8', dark=1.0, glow=('#a838c0', 0.2))
GOBWALL = P('#a08a94', '#bca4ac', 0.78, 0.25, var='#907a86'); GOBDOME = P('#586478', '#74829a', 0.7, 0.3); GOBORANGE = P('#b8641c', '#d8842c', 0.75, 0.2); LIGHTY = Paint('#ffd880', dark=1.0, glow=('#f0b040', 0.35)); GOBWOOD = P('#8a5a2c', '#a8743c', 0.72, 0.3, var='#784c24')
KIRIN = Stone('#8a8298', '#7a7288', '#9a92a6', '#a8a0b2', '#665e74', '#4a4456'); KROOF = Roof('#5a5684', '#4c4872', '#3e3a5c'); REDCANOPY = P('#8a1420', '#ac2030', 0.7, 0.25, var='#741018'); APEX = Paint('#5cb894', top='#a8dcc4', dark=0.6, blotch=0.3, var='#8a90c0', glow=('#3c8870', 0.1)); APEXP = Paint('#a87ab0', top='#d8b0cc', dark=0.65, blotch=0.3, var='#74a8a0', glow=('#78508a', 0.1)); GREENT = P('#3c4a36', '#52624a', 0.7, 0.3)
OSHU = Paint('#b8a084', top='#dccab0', dark=0.6, blotch=0.35, var='#c8b498'); OSHUF = Paint('#7e5030', top='#a06c44', dark=0.6, blotch=0.35); DARKST = Paint('#46444a', top='#625e62', dark=0.55, blotch=0.35, var='#3a383e'); REDCR = Paint('#9c0a0e', top='#d8201c', dark=0.6, blotch=0.12, glow=('#a00808', 0.2)); SHATST = Stone('#6c6e84', '#5e6076', '#7a7c92', '#888aa0', '#505266', '#383a4a'); PALEROCK = Paint('#a07a68', top='#c89c84', dark=0.55, blotch=0.35, var='#7c4a38')
VOIDB = Paint('#141030', dark=1.0, blotch=0.1); VOIDL = Paint('#4a70f8', dark=1.0, glow=('#3050f0', 0.35)); TERRUNK = Paint('#565c4c', top='#727a64', dark=0.55, blotch=0.35, var='#4a5042', smooth=True)

class Legion(Out):
    def crag(self, x, y, r, h, paint=HFROCK):
        """A broken crag: fluted columns of rock leaned together, their heads snapped at different heights."""
        for i, (dx, dy, q, t) in enumerate(((0, 0, 0.82, 1.0), (-0.55, -0.2, 0.6, 0.66), (0.55, -0.12, 0.58, 0.78), (0.05, -0.6, 0.52, 0.46), (0.2, 0.55, 0.6, 0.7))):
            n = 7; w = [self.r.uniform(0.84, 1.14) for _ in range(n)]; tip = [self.r.uniform(-0.1, 0.1) for _ in range(n)]; H = h * t; R = r * q; lx, ly = self.r.uniform(-0.14, 0.14) * r, self.r.uniform(-0.1, 0.1) * r
            v = [(x + dx * r + math.cos(j / n * math.tau + i) * R * f * w[j] + lx * z, y + dy * r + math.sin(j / n * math.tau + i) * R * f * w[j] + ly * z, z * H + (tip[j] * H if z == 1 else 0) - 0.15) for f, z in ((1.12, 0), (0.98, 0.35), (0.8, 0.72), (0.5, 1)) for j in range(n)]
            self.mesh(v, [list(range(n))[::-1], list(range(3 * n, 4 * n))] + [[l * n + j, l * n + (j + 1) % n, l * n + n + (j + 1) % n, l * n + n + j] for l in range(3) for j in range(n)], paint)
    # ---- the fel orcs ----
    def horniron(self, pts, r=0.24, tip=True):
        """A strap of black iron, bolted, bowed over a wall, shod with a steel point."""
        q = spline(pts, 3); N = len(q); self.tube(q, [r * (1 - 0.35 * i / (N - 1)) for i in range(N)], FIRON, n=5)
        if tip: d = (q[-1] - q[-2]).normalized(); self.tube([q[-1] - d * 0.1, q[-1] + d * 0.18, q[-1] + d * r * 5], [r * 0.95, r * 0.95, 0.01], FSTEEL, n=6)
    def feltower(self, x, y, r, h, roof=True, tusks=5):
        """Their round tower: rough brown stone banded with iron, struts splayed out at the foot, a flared shingled cap ringed with steel spikes."""
        st = self.st; self.drum(r * 1.1, r, 0, h, max(3, round(h / 0.95)), n=10, at=(x, y), proud=0.14); self.ring(r * 1.08, h * 0.45, 0.24, (x, y), n=14, paint=FIRON); self.ring(r * 1.12, h - 0.24, 0.32, (x, y), n=14, paint=FIRON)
        for i in range(4): a = math.radians(-135 + 90 * i); c, s = math.cos(a), math.sin(a); self.tube([(x + c * r * 1.7, y + s * r * 1.7, 0), (x + c * r * 1.24, y + s * r * 1.24, h * 0.3), (x + c * r * 1.14, y + s * r * 1.14, h)], [0.28, 0.24, 0.2], FIRON, n=5); self.ball(0.2, (x + c * r * 1.3, y + s * r * 1.3, h * 0.28), paint=FSTEEL, sub=1); self.cyl(0.3, 0.16, 0.34, (x + c * r * 1.74, y + s * r * 1.74, 0), n=6, paint=FSTEEL)
        if roof:
            self.cyl(r * 0.92, r * 1.12, 0.8, (x, y, h), n=10, paint=FSTAKE); m = self.mark(); self.hip(r * 2.2, r * 2.2, h + 0.7, r * 0.95, FROOF, rows=4, tip=0.1, over=0.45, curve=0.15, n=8); self.group(m, loc=(x, y, 0)); self.spike((x, y, h + r * 1.4), (0, 0, 1), 0.8, 0.13, FSTEEL)
            for i in range(tusks): a = i / tusks * math.tau + 0.3; c, s = math.cos(a), math.sin(a); self.tube([(x + c * r * 1.25, y + s * r * 1.25, h + 0.72), (x + c * r * 1.6, y + s * r * 1.6, h + 1.15), (x + c * r * 1.95, y + s * r * 1.95, h + 2.1)], [0.16, 0.16, 0.01], FSTEEL, n=6)
        else: self.cyl(r * 0.95, r * 0.95, 0.1, (x, y, h), n=12, paint=OLDWOOD)
    def feldoor(self, x, y, w=1.5, h=2.4): self.prism([(x - w / 2, 0), (x + w / 2, 0), (x + w / 2, h * 0.7), (x, h), (x - w / 2, h * 0.7)], y - 0.12, y + 0.6, VOID); [self.horniron([(x + s * (w / 2 + 0.25), y - 0.25, 0), (x + s * (w / 2 + 0.3), y - 0.3, h * 0.6), (x + s * 0.15, y - 0.3, h * 1.12)], 0.2, False) for s in (-1, 1)]
    def spikeball(self, x, y, r=0.5):
        self.ball(r, (x, y, r * 0.8), paint=FIRON, sub=1)
        for i in range(9): c = 1 - 2 * (i + 0.5) / 9; q = math.sqrt(1 - c * c); a = i * 2.4; d = Vector((math.cos(a) * q, math.sin(a) * q, c)); self.tube([Vector((x, y, r * 0.8)) + d * r * 0.8, Vector((x, y, r * 0.8)) + d * r * 1.7], [r * 0.34, 0.01], FSTEEL, n=4)
    def felstakes(self, pts, h=1.9): 
        for a, b in zip(pts, pts[1:]):
            L = math.dist(a, b); n = max(1, round(L / 0.5))
            for i in range(n): t = (i + 0.5) / n; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; q = h * self.r.uniform(0.8, 1.15); self.tube([(x, y, -0.1), (x + self.r.uniform(-0.1, 0.1), y - 0.08, q * 0.75), (x, y - 0.14, q)], [0.25, 0.22, 0.02], FSTAKE, n=6)
            for z in (h * 0.4, h * 0.62): self.tube([(*a, z), (*b, z)], 0.08, FIRON, n=4)
    # ---- the Legion ----
    def brazier(self, x, y, s=1.0, z=0, fire=FELFIRE, core=FELF2, pan=PANF):
        """A great black pan of fel fire, its rim drawn up into points."""
        self.lathe([(0.62 * s, 0), (0.5 * s, 0.25 * s), (0.95 * s, 0.7 * s), (1.0 * s, 0.86 * s), (0.8 * s, 0.86 * s), (0.7 * s, 0.7 * s)], (x, y, z), 10, pan)
        for i in range(5): a = -math.pi / 2 + i / 5 * math.tau; c, q = math.cos(a), math.sin(a); self.fin([(x + c * 0.9 * s, y + q * 0.9 * s, z + 0.55 * s), (x + c * 1.06 * s, y + q * 1.06 * s, z + 0.95 * s), (x + c * 0.98 * s, y + q * 0.98 * s, z + 1.35 * s)], [0.62 * s, 0.4 * s, 0.02], [0.14 * s, 0.12 * s, 0.02], pan, side=(-q, c, 0))
        for i, (a, r, h) in enumerate(((0, 0.0, 1.9), (0.6, 0.42, 1.2), (2.7, 0.42, 1.35), (4.6, 0.42, 1.0))): self.cyl(0.44 * s if i == 0 else 0.3 * s, 0, h * s, (x + math.cos(a) * r * s, y + math.sin(a) * r * s, z + 0.72 * s), n=7, paint=fire)
        self.cyl(0.24 * s, 0, 1.1 * s, (x, y - 0.36 * s, z + 0.76 * s), n=6, paint=core)
    def obelisk(self, x, y, h=2.6):
        """A Legion transporter: a six-sided shaft with a green-lit head, standing in a rosette of black iron petals."""
        self.lathe([(0.5, 0.3), (0.42, h * 0.8), (0.02, h)], (x, y, 0), 6, FELIRON); [self.box((0.1, 0.1, 0.26), (x + math.cos(a) * 0.42, y + math.sin(a) * 0.42, h * (0.45 + 0.16 * (i % 2))), rot=(0, 0, math.degrees(a)), paint=FELGEM) for i, a in enumerate(j / 6 * math.tau + 0.5 for j in range(6))]; self.lathe([(0.9, 0), (0.7, 0.45), (0.5, 0.5)], (x, y, 0), 8, FELIRON)
        for i in range(8): a = i / 8 * math.tau; c, s = math.cos(a), math.sin(a); self.fin([(x + c * 0.7, y + s * 0.7, 0.1), (x + c * 1.15, y + s * 1.15, 0.35), (x + c * 1.25, y + s * 1.25, 0.85)], [0.5, 0.4, 0.03], [0.14, 0.12, 0.03], FELIRON if i % 2 else FELTRIM, side=(-s, c, 0))
    def felcrystal(self, x, y, h=3.4):
        """A fel crystal hung over a horned black hearth."""
        self.lathe([(1.5, 0), (1.3, 0.7), (0.8, 1.05), (0.55, 1.0)], (x, y, 0), 9, FELIRON); [self.ball(0.2, (x + math.cos(a) * 1.28, y + math.sin(a) * 1.28, 0.5), scale=(1, 1, 0.6), paint=FELGEM, sub=1) for a in (-2.2, -1.57, -0.9)]
        for i in range(6): a = i / 6 * math.tau; c, s = math.cos(a), math.sin(a); self.fin([(x + c * 1.4, y + s * 1.4, 0.1), (x + c * 1.75, y + s * 1.75, 0.7), (x + c * 1.35, y + s * 1.35, 1.5)], [0.6, 0.5, 0.03], [0.2, 0.18, 0.03], FELIRON, side=(-s, c, 0))
        for dx, dz, r, l, t in ((0, 1.35, 0.42, h - 1.2, 0), (0.36, 1.5, 0.26, h * 0.42, 14), (-0.34, 1.7, 0.24, h * 0.4, -16)): m = self.mark(); self.lathe([(0.02, 0), (r, l * 0.38), (r * 0.9, l * 0.66), (0.02, l)], (0, 0, 0), 6, FELGEM); self.group(m, rot=(0, t, 0)); self.group(m, loc=(x + dx, y, dz))
    def felkiln(self, x, y, s=1.0):
        """The Legion's horned kiln: a ribbed skirt, a lit barred belly, tall black horns drawn up round its top."""
        self.lathe([(1.5 * s, 0), (1.1 * s, 0.7 * s), (0.75 * s, 1.05 * s)], (x, y, 0), 12, FELIRON); self.lathe([(0.7 * s, 1.0 * s), (0.78 * s, 1.5 * s), (0.6 * s, 2.0 * s)], (x, y, 0), 12, FELGEM); self.lathe([(0.8 * s, 1.95 * s), (0.95 * s, 2.15 * s), (0.5 * s, 2.4 * s)], (x, y, 0), 12, FELIRON)
        for i in range(12): a = i / 12 * math.tau; c, q = math.cos(a), math.sin(a); self.tube([(x + c * 1.52 * s, y + q * 1.52 * s, 0.05), (x + c * 1.13 * s, y + q * 1.13 * s, 0.7 * s), (x + c * 0.8 * s, y + q * 0.8 * s, 1.1 * s), (x + c * 0.86 * s, y + q * 0.86 * s, 1.5 * s), (x + c * 0.7 * s, y + q * 0.7 * s, 2.0 * s)], 0.08 * s, FELTRIM if i % 2 else FELIRON, n=4)
        for i in range(6): a = i / 6 * math.tau + 0.26; c, q = math.cos(a), math.sin(a); self.fin([(x + c * 0.8 * s, y + q * 0.8 * s, 2.0 * s), (x + c * 1.3 * s, y + q * 1.3 * s, 2.5 * s), (x + c * 1.0 * s, y + q * 1.0 * s, 3.4 * s)], [0.4 * s, 0.36 * s, 0.03], [0.2 * s, 0.18 * s, 0.03], FELIRON, side=(-q, c, 0))
    def veins(self, lines, paint=FELPOOL, w=0.26):
        for pts in lines: q = spline(pts, 3); self.fin(q, [w * 0.5, w, w * 0.8, w * 0.3], [0.07] * 4, paint, side=(1, 0.01, 0) if abs(q[-1].y - q[0].y) > abs(q[-1].x - q[0].x) else (0.01, 1, 0), n=1)
    def flowpool(self, x, y, rx, ry, seed=0, paint=FELPOOL, rim=SCORCH, z=0.0):
        n = 24; w = [1 + 0.1 * math.sin(i / n * math.tau * 2 + seed) + 0.09 * math.sin(i / n * math.tau * 3 + seed * 2.3) + 0.04 * math.sin(i / n * math.tau * 5 + seed) for i in range(n)]
        for q, zz, p in ((1.16, 0.05, rim), (1.0, 0.09, paint)): v = [(x + math.cos(i / n * math.tau) * rx * w[i] * q, y + math.sin(i / n * math.tau) * ry * w[i] * q, z + h) for h in (-0.05, zz) for i in range(n)]; self.mesh(v, [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)], p)
    def runering(self, x, y, r, paint, spokes=8):
        for q, w in ((1.0, 0.16), (0.82, 0.08), (0.5, 0.1)): N = 36; [self.box((r * q * math.tau / N * 1.05, w, 0.05), (x + math.cos(a) * r * q, y + math.sin(a) * r * q, 0.02), rot=(0, 0, math.degrees(a) + 90), paint=paint) for a in ((i + 0.5) / N * math.tau for i in range(N))]
        for i in range(spokes): a = i / spokes * math.tau; self.box((0.09, r * 0.3, 0.05), (x + math.cos(a) * r * 0.66, y + math.sin(a) * r * 0.66, 0.02), rot=(0, 0, math.degrees(a) + 90 + (18 if i % 2 else -18)), paint=paint); self.box((0.12, r * 0.24, 0.05), (x + math.cos(a) * r * 1.12, y + math.sin(a) * r * 1.12, 0.02), rot=(0, 0, math.degrees(a) + 90), paint=paint)
    # ---- the blood elves, the ethereals ----
    def cluster(self, x, y, z, s, paint, n=7, spread=0.75, up=0.0):
        """A burst of long crystals out of one spot."""
        for i in range(n):
            a = i * 2.4; t = 0.0 if i == 0 else spread * (0.55 + 0.45 * ((i * 0.618) % 1)); L = s * (1.0 if i == 0 else 0.62 + 0.3 * ((i * 0.382) % 1)); d = Vector((math.cos(a) * math.sin(t), math.sin(a) * math.sin(t), math.cos(t) + up)).normalized(); p = Vector((x, y, z)) + Vector((d.x, d.y, 0)) * s * 0.1; r = s * (0.13 if i else 0.17)
            self.tube([p - d * 0.1, p + d * L * 0.78, p + d * L], [r * 0.7, r, 0.02], paint, n=6)
    def arcpipe(self, pts, r=0.5):
        """A manaforge's conduit: copper elbows, violet light held in the glass between them."""
        for a, b in zip(pts, pts[1:]): a, b = Vector(a), Vector(b); self.tube([a, b], r * 0.72, ARCANE, n=8); self.tube([a, b], r * 0.3, ARC2, n=5); [self.tube([a + (b - a) * t0, a + (b - a) * t1], r * 1.02, COPPER, n=9) for t0, t1 in ((0, 0.18), (0.82, 1.0))]
        for p in pts[1:-1]: self.ball(r * 1.08, p, paint=COPPER, sub=2)
    def ethframe(self, x, y, r, turn=0, w=0.22):
        """An ethereal arch: a hoop of dark metal in jointed lengths, a rod at each foot."""
        m = self.mark(); N = 11
        for i in range(N): a, b = math.radians(-14 + 208 * i / N + 1.5), math.radians(-14 + 208 * (i + 1) / N - 1.5); self.fin([(math.cos(a) * r, 0, r * 0.35 + math.sin(a) * r), (math.cos((a + b) / 2) * r * 1.01, 0, r * 0.35 + math.sin((a + b) / 2) * r * 1.01), (math.cos(b) * r, 0, r * 0.35 + math.sin(b) * r)], [w * 1.3] * 3, [w] * 3, ETHM, side=(0, 1, 0)); self.ball(w * 0.42, (math.cos(b) * r * 1.0, -w * 0.5, r * 0.35 + math.sin(b) * r), paint=ARCANE, sub=1) if i % 3 == 1 else None
        for s in (-1, 1): self.tube([(s * r * 1.05, 0, 0), (s * r * 1.12, 0, r * 0.9)], w * 0.5, ETHM, n=6); self.ball(w * 0.7, (s * r * 1.12, 0, r * 0.95), scale=(1, 1, 1.5), paint=ETHM, sub=1)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def ethcrate(self, x, y, s=0.9, turn=0, z=0):
        m = self.mark(); self.box((s * 0.9, s * 0.9, s * 0.9), (0, 0, 0.05), paint=ARCANE)
        for a in (-1, 1):
            for b in (-1, 1): self.box((s * 0.2, s * 0.2, s), (a * s * 0.42, b * s * 0.42, 0), paint=ETHM)
        for q in (0, s * 0.86): self.box((s * 1.04, s * 1.04, s * 0.16), (0, 0, q), paint=ETHM)
        for a in range(4): j = self.mark(); self.box((s * 0.5, 0.06, s * 0.14), (0, -s * 0.47, s * 0.43), paint=ETHM); self.group(j, rot=(0, 0, 90 * a))
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, z))
    def ethlamp(self, x, y, h=2.8, flip=1): self.tube(spline([(x, y, 0), (x, y, h * 0.7), (x + flip * 0.3, y, h), (x + flip * 0.9, y, h * 0.96)], 3), 0.09, ETHM, n=5); self.lathe([(0.12, 0.3), (0.36, 0.1), (0.3, -0.1), (0.1, -0.12)], (x + flip * 0.95, y, h * 0.86), 8, ETHM); self.ball(0.22, (x + flip * 0.95, y, h * 0.8), paint=ARCANE, sub=1)
    def elfbanner(self, x, y, h=2.8, paint=BERED):
        """The blood elves' banner: a long swallow-tailed cloth on a gilt crook."""
        self.cyl(0.09, 0.07, h, (x, y, 0), n=6, paint=BEGOLD); self.ball(0.15, (x, y, h), scale=(1, 1, 1.6), paint=BEGOLD, sub=1); self.tube([(x - 0.5, y - 0.08, h - 0.2), (x, y - 0.1, h - 0.08), (x + 0.5, y - 0.08, h - 0.2)], 0.06, BEGOLD, n=4); self.prism([(x - 0.4, h - 0.24), (x + 0.4, h - 0.24), (x + 0.36, h * 0.36), (x + 0.14, h * 0.22), (x, h * 0.36), (x - 0.14, h * 0.22), (x - 0.36, h * 0.36)], y - 0.16, y - 0.09, paint); self.ball(0.15, (x, y - 0.16, h * 0.66), scale=(1, 0.4, 1.5), paint=BEGOLD, sub=1)
    def floater(self, x, y, z, r, paint, h=1.4): n = 9; w = [self.r.uniform(0.8, 1.15) for _ in range(n)]; self.lathe([(0.02, -r * h), (r * 0.45, -r * h * 0.55), (r * 0.9, -r * 0.25), (r, 0), (r * 0.8, r * 0.16), (r * 0.02, r * 0.2)], (x, y, z), n, paint, wob=lambda i, a, q: (a * w[i], q))

def blacktemple():
    """The Black Temple: a great carved gate of bronze with a round window, horned black beams swept out over it, walls stepped up to
    each side, ruined towers clawing up behind, pans of fel fire all along its foot."""
    k = Legion('lm_dark_temple', 201, TEMPLE); st = k.st
    for s in (-1, 1):
        k.box((5.6, 3.6, 3.6), (s * 5.4, 4.0, 0), paint=st.tones[0]); k.box((6.0, 4.0, 0.5), (s * 5.4, 4.0, 3.4), paint=st.trim); k.box((6.4, 1.6, 0.9), (s * 5.6, 1.7, 0), paint=st.foot); k.box((3.4, 3.0, 2.0), (s * 9.6, 5.0, 0), paint=st.tones[1]); k.box((3.7, 3.3, 0.35), (s * 9.6, 5.0, 1.9), paint=st.trim)
        for x in (3.4, 5.4, 7.4):
            for j, (w, h) in enumerate(((1.6, 0.0), (1.1, 0.5), (0.6, 1.0))): k.prism([(s * x - w / 2, 1.1 + h), (s * x, 0.7 + h), (s * x + w / 2, 1.1 + h), (s * x + w / 2, 1.45 + h), (s * x, 1.05 + h), (s * x - w / 2, 1.45 + h)], 2.0 - 0.12, 2.3, st.trim if j % 2 else st.tones[2])
        # (Leaning plates like broken shells before the wall; the ruined towers behind, clawed at their heads.)
        k.fin([(s * 3.1, 1.8, 0.8), (s * 3.3, 1.7, 2.2), (s * 3.0, 2.0, 3.8), (s * 2.4, 2.4, 4.8)], [2.1, 2.2, 1.6, 0.4], [0.5, 0.5, 0.4, 0.2], st.tones[2]); k.box((2.6, 2.4, 6.0), (s * 6.4, 7.0, 0), paint=st.foot, taper=0.82)
        for i in range(5): a = math.radians(i * 72 + 20); k.fin([(s * 6.4 + math.cos(a) * 1.0, 7.0 + math.sin(a) * 1.0, 5.6), (s * 6.4 + math.cos(a) * 1.5, 7.0 + math.sin(a) * 1.5, 6.8), (s * 6.4 + math.cos(a) * 1.2, 7.0 + math.sin(a) * 1.2, 8.2 + 0.4 * (i % 2))], [0.9, 0.7, 0.05], [0.3, 0.26, 0.05], st.foot, side=(-math.sin(a), math.cos(a), 0))
        k.fin([(s * 10.2, 6.4, 1.6), (s * 9.6, 6.6, 4.6), (s * 7.6, 6.6, 7.0), (s * 5.2, 6.4, 8.4)], [1.1, 1.0, 0.8, 0.3], [0.9, 0.8, 0.6, 0.3], st.tones[1], side=(0, 1, 0))
        # (The gate's horns: three black beams a side, sweeping out and up.)
        for x0, z0, x1, z1, w in ((0.9, 5.6, 5.0, 5.2, 0.9), (0.7, 6.1, 3.4, 6.9, 0.7), (0.4, 6.4, 1.6, 8.1, 0.6)): k.fin([(s * x0, 1.5, z0), (s * (x0 + (x1 - x0) * 0.5), 1.2, z0 - 0.35 + (z1 - z0) * 0.35), (s * x1, 1.0, z1 + 0.5)], [w, w * 0.95, 0.05], [0.7, 0.6, 0.1], FIRON, side=(0, 0, 1)); k.fin([(s * x0, 1.12, z0 + 0.1), (s * (x0 + (x1 - x0) * 0.5), 0.86, z0 - 0.25 + (z1 - z0) * 0.35), (s * x1 * 0.94, 0.9, z1 + 0.4)], [w * 0.3, w * 0.3, 0.05], [0.3, 0.3, 0.1], st.trim, side=(0, 0, 1))
        k.box((0.8, 1.6, 5.2), (s * 2.0, 1.9, 0), paint=st.trim, taper=0.9)
    k.box((4.4, 2.6, 6.0), (0, 3.2, 0), paint=st.joint); k.prism([(-1.7, 0), (1.7, 0), (1.7, 3.6)] + [(math.cos(t) * 1.7, 3.6 + math.sin(t) * 1.8) for t in (math.pi * i / 10 for i in range(1, 10))] + [(-1.7, 3.6)], 1.5, 2.2, BRONZE); k.box((0.08, 0.1, 2.5), (0, 1.46, 0), paint=VOID)
    [k.box((0.2, 0.18, 2.5), (x, 1.46, 0), paint=GILD if i % 2 else BRONZE) for i, x in enumerate((-1.3, -0.9, -0.5, 0.5, 0.9, 1.3))]; k.tube([(math.cos(t) * 1.05, 1.42, 3.7 + math.sin(t) * 1.05) for t in (i / 16 * math.tau for i in range(17))], 0.17, GILD, n=6, cap=False); m = k.mark(); k.cyl(0.95, 0.95, 0.1, (0, 0, 0), n=16, paint=Paint('#4a7a3a', dark=1.0, glow=('#2c5a20', 0.2))); k.group(m, rot=(90, 0, 0)); k.group(m, loc=(0, 1.5, 3.7)); k.spike((0, 1.4, 6.4), (0, 0, 1), 2.2, 0.5, FIRON)
    k.box((4.8, 1.6, 0.5), (0, 0.9, 0), paint=st.foot); k.box((5.4, 1.0, 0.25), (0, -0.2, 0), paint=st.foot)
    for x, y, s, z in ((-3.6, 0.6, 1.25, 0.9), (4.4, 0.6, 1.2, 0.9), (-1.9, -1.4, 0.75, 0), (1.9, -1.4, 0.75, 0), (-6.6, -0.8, 0.8, 0), (7.0, -0.8, 0.75, 0)): k.brazier(x, y, s, z)
    for x, y, h, l in ((-0.9, -4.0, 1.9, 14), (1.2, -4.6, 1.3, -20)): m = k.mark(); k.cyl(0.24, 0.3, h, (0, 0, -0.2), n=8, paint=BRONZE); k.ball(0.36, (0, 0, h), paint=GILD, sub=1); k.group(m, rot=(0, l, 0)); k.group(m, loc=(x, y, 0))
    k.skull(-3.0, -4.4, 0, 0.36, 20); [k.box((0.5, 0.4, 0.3), (x, y, 0), rot=(8, 12, x * 30), paint=st.tones[1]) for x, y in ((3.4, -3.8), (-4.6, -3.2), (5.0, -2.8))]; return k

def citadel():
    """Hellfire Citadel: a wall of rough brown stone strapped in black iron, a drum of a gatehouse caged in steel ribs, spiked red-tiled
    towers along it and one tall keep over all, between two shoulders of red rock."""
    k = Legion('lm_hellfire_hold', 202, FELROCK); st = k.st
    for s in (-1, 1):
        k.wall(*(((2.4, 2.4), (11.0, 3.4)) if s > 0 else ((-11.0, 3.4), (-2.4, 2.4))), 0, 4.4, 5, 7, thick=1.4, top=FIRON, proud=0.14)
        k.feltower(s * 6.4, 1.6, 1.55, 4.2); k.feltower(s * 10.6, 3.6, 1.3, 5.2, tusks=4); [k.horniron([(s * x, 1.4, 0), (s * x, 1.5, 2.6), (s * (x + 0.1), 1.2, 4.6), (s * (x + 0.5), 0.6, 5.7)], 0.24) for x in (4.2, 8.6)]
        k.crag(s * 12.4, 1.6, 1.8, 4.2, HFROCK); k.crag(s * 12.9, 5.0, 2.2, 5.6, HFROCK)
    k.drum(3.6, 3.3, 0, 4.6, 5, n=14, at=(0, 1.6), proud=0.16); [k.ring(q, z, 0.3, (0, 1.6), n=20, paint=FIRON) for q, z in ((3.55, 1.6), (3.45, 3.2), (3.5, 4.5))]; k.cyl(3.2, 3.2, 0.1, (0, 1.6, 4.62), n=18, paint=OLDWOOD)
    for i in range(9): a = math.radians(-170 + 40 * i); c, s = math.cos(a), math.sin(a); k.tube([(c * 4.3, 1.6 + s * 4.3, 0), (c * 3.72, 1.6 + s * 3.72, 1.6), (c * 3.55, 1.6 + s * 3.55, 4.7)], [0.34, 0.28, 0.24], FIRON, n=5) if abs(a + math.pi / 2) > 0.3 else None
    for i in range(8): a = i / 8 * math.tau; c, s = math.cos(a), math.sin(a); k.tube(spline([(c * 2.5, 1.6 + s * 2.5, 4.6), (c * 2.4, 1.6 + s * 2.4, 5.8), (c * 1.5, 1.6 + s * 1.5, 6.9), (c * 0.3, 1.6 + s * 0.3, 7.2)], 3), 0.2, FSTEEL, n=6)
    k.ring(0.55, 7.0, 0.35, (0, 1.6), n=8, paint=FIRON); k.ring(2.45, 5.6, 0.2, (0, 1.6), n=16, paint=FIRON); k.feldoor(0, -2.0, 1.9, 3.2)
    for s in (-1, 1): m = k.mark(); k.cyl(0.6, 0.6, 0.2, (0, 0, 0), n=10, paint=FSTEEL); k.cyl(0.34, 0.3, 0.3, (0, 0, 0), n=8, paint=FIRON); k.group(m, rot=(90, 0, s * 38)); k.group(m, loc=(s * 2.2, -1.2, 3.9))
    k.feltower(0, 6.6, 2.0, 7.4); [k.horniron([(s * 2.4, 5.4, 4.0), (s * 3.2, 4.6, 6.6), (s * 3.0, 4.2, 8.6), (s * 2.4, 4.0, 9.8)], 0.26) for s in (-1, 1)]
    k.path([(0, -8.6), (0, -5.4), (0, -2.6)], 2.6); k.spikeball(-3.6, -5.0, 0.5); k.spikeball(3.8, -5.6, 0.55); k.spikeball(5.0, -4.2, 0.42); return k

def felhold():
    """Zeth'Gor: a fel orc town behind a fence of iron-grey stakes: a great squat hall under a spiked roof, low tents of hide, a rickety
    watchtower, a cart of war."""
    k = Legion('lm_zethgor', 203, FELROCK); k.felstakes([(-7.6, -1.4), (-5.6, -3.6), (-2.6, -4.4)]); k.felstakes([(2.4, -4.4), (5.4, -3.8), (7.6, -1.6)])
    m = k.mark(); k.house(5.6, 4.4, 0, 2.5, 3, nw=6, nd=5); k.box((6.0, 4.8, 0.3), (0, 0, 2.4), paint=FIRON); k.hip(6.2, 5.0, 2.7, 2.3, FROOF, rows=5, tip=0.3, over=0.5, curve=0.1); k.box((2.2, 1.8, 0.3), (0, 0, 4.9), paint=FIRON); k.feldoor(0, -2.3, 1.5, 2.2)
    for sx in (-1, 1):
        for sy in (-1, 1): k.horniron([(sx * 3.1, sy * 2.5, 0), (sx * 3.3, sy * 2.7, 2.4), (sx * 3.7, sy * 3.0, 4.0)], 0.26); k.spike((sx * 0.9, sy * 0.7, 5.1), (sx * 0.4, sy * 0.3, 1), 1.5, 0.17, FSTEEL)
    for x in (-1.5, 1.5): k.horniron([(x, -2.5, 2.6), (x, -2.9, 3.6), (x, -2.6, 4.6)], 0.2)
    k.group(m, loc=(0.6, 4.0, 0))
    def tent(x, y, r, t):
        m = k.mark(); n = 8; k.lathe([(r * 1.1, 0.1), (r * 0.94, 0.7), (r * 0.5, 1.3), (r * 0.14, 1.75)], (0, 0, 0), n, CLAYD, wob=lambda i, a, z: (a * (1.08 if i % 2 else 0.94), z + 0.12 * (i % 2))); [k.tube([(math.cos(a) * r * 1.25, math.sin(a) * r * 1.25, 0), (math.cos(a) * r * 0.55, math.sin(a) * r * 0.55, 1.35), (-math.cos(a) * r * 0.12, -math.sin(a) * r * 0.12, 2.2)], [0.13, 0.1, 0.02], FSTAKE, n=5) for a in (i / n * math.tau for i in range(n))]; k.prism([(-0.5, 0), (0.5, 0), (0, 1.2)], -r * 1.1, -r * 0.4, VOID); k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    tent(-4.9, 1.0, 1.5, 24); tent(5.2, 0.4, 1.5, -26); tent(-5.8, 4.6, 1.3, 30)
    for s in ((-1, -1), (1, -1), (-1, 1), (1, 1)): k.tube([(-2.9 + s[0] * 0.8, -1.4 + s[1] * 0.8, 0), (-2.9 + s[0] * 0.45, -1.4 + s[1] * 0.45, 3.6)], 0.12, OLDWOOD, n=5)
    for z in (1.2, 2.4): [k.box((1.5 - z * 0.12, 0.1, 0.14), (-2.9, -1.4 + q * (0.7 - z * 0.08), z), paint=OLDWOOD) for q in (-1, 1)]
    k.box((1.7, 1.7, 0.16), (-2.9, -1.4, 3.6), paint=OLDWOOD); m = k.mark(); k.hip(1.7, 1.7, 4.6, 0.7, FROOF, rows=2, over=0.2); k.group(m, loc=(-2.9, -1.4, 0)); [k.box((0.12, 0.12, 1.0), (-2.9 + a * 0.75, -1.4 + b * 0.75, 3.7), paint=OLDWOOD) for a in (-1, 1) for b in (-1, 1)]
    k.cart(3.2, -2.0, -30, lambda k: k.spike((0, 0.6, 0.8), (0, -0.7, 0.8), 1.8, 0.2, FSTEEL)); k.fire(0.2, -1.6, 0.9); k.skull(1.6, -3.2, 0, 0.32, -18); return k

def felpost():
    """The Broken Hill: a bastion of rough fieldstone under a strap of iron, its round tower capped in lapped red tile and long steel
    spikes, a smaller one behind, spiked irons strewn at its foot, a blue flag."""
    k = Legion('lm_fel_bastion', 204, FELROCK); k.feltower(3.0, 1.4, 1.9, 4.4, tusks=6); k.feltower(-3.8, 4.4, 1.35, 4.6, tusks=4)
    k.wall((-4.6, 1.0), (1.6, 0.6), 0, 2.8, 3, 6, thick=1.7, proud=0.16); k.wall((-5.0, 3.6), (-4.7, 1.0), 0, 2.8, 3, 3, thick=1.2, proud=0.14); k.box((6.4, 3.0, 0.14), (-1.6, 2.2, 2.75), rot=(0, 0, -3), paint=OLDWOOD)
    k.horniron([(3.0, -0.5, 3.4), (0.4, -0.5, 3.0), (-2.6, -0.3, 2.9), (-5.0, -0.2, 2.2), (-6.0, -0.3, 1.0)], 0.32, False); k.horniron([(-4.4, 0.0, 2.9), (-4.6, 0.2, 4.0), (-3.8, 1.2, 4.9)], 0.24); k.feldoor(-1.2, 0.0, 1.3, 2.0); k.drum(1.0, 0.2, 0, 1.3, 2, n=8, at=(-5.4, -0.4), proud=0.12)
    for x, y, r in ((-0.6, -3.2, 0.55), (0.9, -3.8, 0.6), (-4.6, -2.4, 0.5), (4.6, -2.6, 0.45), (2.6, -2.8, 0.36)): k.spikeball(x, y, r)
    for x, y, h, z in ((-6.2, -2.2, 3.2, 0), (0.6, 2.6, 3.0, 2.8)): k.cyl(0.1, 0.07, h, (x, y, z), n=6, paint=TIMBER); k.fin([(x + 0.08, y, z + h - 0.5), (x + 0.6, y - 0.12, z + h - 0.62), (x + 1.2, y + 0.05, z + h - 0.5)], [0.8, 0.75, 0.6], [0.05] * 3, P('#34406a', '#4a5888'), side=(0, 0, 1))
    k.crag(6.4, 3.6, 1.6, 2.6, HFROCK); k.crag(-6.8, 5.8, 1.5, 2.2, HFROCK); k.felstakes([(4.6, -0.8), (6.8, 0.8)], 1.7); return k

def forgecamp():
    """A Forge Camp: a fel cannon like a black iron claw rearing up, a horned kiln lit green within, a fel crystal hung over its hearth,
    transporter obelisks, plates of a machine waiting on the ground and the Legion's sign burning over them."""
    k = Legion('lm_legion_forge', 205); 
    # (The cannon: a squat hull on wheels, an arm jointed up and over to a hooked shell, three barrels behind.)
    k.lathe([(2.0, 0.3), (2.1, 1.0), (1.7, 2.0), (1.0, 2.5)], (3.6, 2.6, 0), 10, FELIRON); [k.ring(q, z, 0.16, (3.6, 2.6), n=12, paint=FELTRIM) for q, z in ((2.14, 0.9), (1.76, 1.9))]
    for a in (-150, -90, -30, 60, 120): t = math.radians(a); m = k.mark(); k.cyl(0.62, 0.62, 0.4, (0, 0, -0.2), n=10, paint=FIRON); k.cyl(0.26, 0.26, 0.5, (0, 0, -0.25), n=6, paint=FELTRIM); k.group(m, rot=(90, 0, a + 90)); k.group(m, loc=(3.6 + math.cos(t) * 2.1, 2.6 + math.sin(t) * 2.1, 0.6))
    k.tube([(2.9, 2.4, 2.1), (2.4, 2.2, 3.6)], [0.5, 0.42], FELIRON, n=8); k.ball(0.55, (2.4, 2.2, 3.7), paint=FELIRON, sub=2); k.tube([(2.4, 2.2, 3.7), (1.4, 1.8, 4.7)], [0.4, 0.34], FELIRON, n=8); k.ball(0.45, (1.4, 1.8, 4.7), paint=FELTRIM, sub=2)
    k.fin([(1.4, 1.8, 4.6), (0.7, 1.6, 4.4), (0.4, 1.4, 5.2), (0.9, 1.4, 6.6)], [1.4, 1.7, 1.3, 0.05], [0.4, 0.5, 0.3, 0.05], FELIRON, side=(0, 1, 0)); [k.tube(spline([(4.2 + 0.7 * i, 3.0, 2.0), (4.7 + 0.8 * i, 3.2, 3.2), (4.9 + 0.9 * i, 3.2, 4.4 - 0.5 * i)], 3), [0.44, 0.42, 0.4, 0.38, 0.38, 0.4, 0.46], FELIRON, n=8) for i in range(3)]
    k.felkiln(-4.4, 3.4, 1.25); k.felcrystal(-1.2, 4.8, 4.2); k.obelisk(-2.4, 0.8, 3.0); k.obelisk(6.2, -1.6, 2.4); k.veins([[(-2.6, 0.2, 0.02), (-3.2, -1.4, 0.02), (-2.8, -3.0, 0.02), (-3.6, -4.8, 0.02)], [(2.2, 0.4, 0.02), (2.8, -1.4, 0.02), (2.4, -3.0, 0.02), (3.2, -4.6, 0.02)]])
    k.runering(-0.2, -1.6, 1.5, FELPOOL, 6)
    # (The sign over it: two horned halves of a face in green fire, thin as smoke.)
    for s in (-1, 1): k.fin([(-0.2 + s * 0.25, -1.6, 2.2), (-0.2 + s * 0.75, -1.6, 3.2), (-0.2 + s * 1.3, -1.6, 3.7), (-0.2 + s * 1.2, -1.6, 4.6)], [0.3, 0.6, 0.4, 0.03], [0.08] * 4, FELFIRE, side=(1, 0, -0.5 * s))
    for x, y, t in ((-5.6, -2.8, 40), (-3.9, -3.9, 100), (-5.8, -4.4, -20)): m = k.mark(); k.fin([(0, -0.7, 0.05), (0, 0, 0.3), (0, 0.7, 0.9)], [1.3, 1.1, 0.1], [0.2, 0.22, 0.05], FELIRON); k.fin([(0, -0.72, 0.18), (0, 0, 0.44), (0, 0.66, 0.95)], [0.5, 0.4, 0.04], [0.14, 0.14, 0.04], FELTRIM); k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    return k

def legionhold():
    """Legion Hold, in Shadowmoon: the old orc wall and its spiked towers behind, obelisks before it, a ring of black petals smoking
    green, dead stalagmites."""
    k = Legion('lm_legion_hold', 206, Stone('#565a4a', '#4a4e40', '#626656', '#6e7260', '#3c4036', '#282a24')); k.wall((-5.4, 4.6), (5.4, 4.6), 0, 3.6, 4, 9, thick=1.2, top=FIRON, proud=0.12); k.feltower(-5.6, 4.4, 1.3, 4.4, tusks=4); k.feltower(1.2, 5.2, 1.4, 5.0, tusks=4); k.feltower(6.0, 4.4, 1.2, 4.2, tusks=4)
    k.box((4.6, 1.4, 0.4), (-2.4, 3.6, 3.0), paint=FIRON); [k.horniron([(x, 3.0, 0), (x, 3.0, 3.0)], 0.3, False) for x in (-4.4, -0.4)]; k.prism([(-3.6, 0), (-1.2, 0), (-1.2, 2.2), (-2.4, 2.8), (-3.6, 2.2)], 3.85, 4.2, VOID)
    k.obelisk(3.6, -1.6, 3.4); k.obelisk(-4.6, 0.8, 2.6); k.obelisk(5.8, 1.6, 2.6); k.felkiln(3.2, 2.0, 0.8); k.brazier(-0.8, -1.4, 0.9, 0, FELFIRE, FELF2, FELIRON); [k.fin([(-0.8 + math.cos(a) * 0.9, -1.4 + math.sin(a) * 0.9, 0.05), (-0.8 + math.cos(a) * 1.7, -1.4 + math.sin(a) * 1.7, 0.2), (-0.8 + math.cos(a) * 2.3, -1.4 + math.sin(a) * 2.3, 0.5)], [0.7, 0.55, 0.03], [0.12, 0.1, 0.03], FELTRIM, side=(-math.sin(a), math.cos(a), 0)) for a in (i / 10 * math.tau for i in range(10))]
    for x, y, h, r in ((-6.6, -1.0, 1.9, 0.5), (-6.0, -1.8, 1.3, 0.4), (-2.8, 1.8, 1.4, 0.36), (0.4, 2.2, 1.6, 0.4), (6.8, -0.4, 1.7, 0.46), (-3.4, -3.6, 0.9, 0.3)): k.crag(x, y, r, h, SHADEROCK)
    k.spikeball(1.4, -3.6, 0.45); return k

def felthrone():
    """The Throne of Kil'jaeden: a black winged throne on a stepped dais, green fire running to it down cracks in the scorched floor,
    a fel crystal and a horned kiln to either side, dark crags at its back."""
    k = Legion('lm_kiljaeden_seat', 207, Stone('#3a3e34', '#30342c', '#444840', '#545a4a', '#282c26', '#1a1c18')); st = k.st
    for x, y, r, h in ((-5.0, 5.4, 2.2, 5.6), (5.2, 5.4, 2.3, 5.0), (0, 7.0, 3.0, 6.6), (-7.4, 3.0, 1.5, 2.8), (7.6, 2.8, 1.5, 3.0)): k.crag(x, y, r, h, SHADEROCK)
    for i, (w, d) in enumerate(((6.0, 4.4), (4.8, 3.5), (3.6, 2.6))): k.box((w, d, 0.36), (0, 2.8 + 0.2 * i, 0.36 * i), paint=st.tones[i]); k.box((w + 0.12, d + 0.12, 0.09), (0, 2.8 + 0.2 * i, 0.36 * i + 0.27), paint=FELTRIM)
    k.box((1.9, 1.5, 0.9), (0, 3.2, 1.08), paint=FELIRON); k.prism([(-0.95, 1.9), (0.95, 1.9), (1.15, 4.0), (0.45, 4.7), (0, 5.4), (-0.45, 4.7), (-1.15, 4.0)], 3.8, 4.2, FELIRON); k.prism([(-0.45, 2.3), (0.45, 2.3), (0.55, 3.7), (0, 4.4), (-0.55, 3.7)], 3.72, 3.85, FELGEM); [k.box((0.4, 1.5, 0.7), (s * 0.95, 3.1, 1.9), paint=FELIRON) for s in (-1, 1)]; [k.ball(0.28, (s * 0.95, 2.4, 2.65), paint=FELGEM, sub=1) for s in (-1, 1)]
    for s in (-1, 1):
        # (Its wings: three long ribs, leather between.)
        root = (s * 1.0, 4.1, 3.2); tips = [(s * 2.0, 4.3, 6.4), (s * 3.9, 4.0, 6.0), (s * 4.6, 3.7, 4.2), (s * 3.8, 3.7, 2.4)]
        for t in tips: k.tube(spline([root, ((root[0] + t[0]) / 2, 4.2, (root[2] + t[2]) / 2 + 0.5), t], 3), [0.17, 0.16, 0.14, 0.12, 0.1, 0.07, 0.02], FELIRON, n=5)
        for a, b in zip(tips, tips[1:]): m = [(a[i] * 0.42 + b[i] * 0.42 + root[i] * 0.16) for i in range(3)]; v = [root, a, m, b]; k.mesh([(x, y - 0.05, z) for x, y, z in v] + [(x, y + 0.05, z) for x, y, z in v], [[0, 1, 2, 3], [7, 6, 5, 4]] + [[i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i] for i in range(4)], P('#4a3428', '#5e4636', 0.8, 0.3))
    k.felcrystal(-4.8, 0.6, 4.0); k.felkiln(4.8, 0.8, 1.15); k.obelisk(-5.4, -3.0, 2.4); k.obelisk(5.4, -2.8, 2.4); k.brazier(-2.2, 0.2, 0.6, 0, FELFIRE, FELF2, FELIRON); k.brazier(2.2, 0.2, 0.6, 0, FELFIRE, FELF2, FELIRON)
    k.veins([[(0, 0.4, 0.02), (0.1, -1.6, 0.02), (-0.1, -3.4, 0.02), (0.2, -5.4, 0.02)], [(0, -1.8, 0.02), (-1.6, -2.4, 0.02), (-3.0, -2.2, 0.02), (-4.6, -1.2, 0.02)], [(0, -1.8, 0.02), (1.6, -2.4, 0.02), (3.0, -2.2, 0.02), (4.6, -1.0, 0.02)]], w=0.4); return k

def aggonar():
    """The Pools of Aggonar: the pit lord's great dead skull, horned and tusked, his ribs behind him, green ichor run out of him in pools."""
    k = Legion('lm_aggonar_bones', 208); B = Paint('#5e6a4a', top='#8a9468', dark=0.5, blotch=0.4, var='#4e5a3e'); Y = 3.2
    k.ball(2.0, (0, Y, 1.5), scale=(1.15, 1.0, 0.95), paint=B, sub=2, jitter=0.1); k.ball(1.3, (0, Y - 1.3, 1.8), scale=(1.2, 1.0, 0.6), paint=B, sub=2, jitter=0.06); k.prism([(-1.2, 0.2), (1.2, 0.2), (1.3, 1.1), (0, 1.5), (-1.3, 1.1)], Y - 2.2, Y - 0.8, VOID)
    for s in (-1, 1):
        k.ball(0.42, (s * 0.72, Y - 2.2, 2.1), scale=(1.1, 0.6, 0.75), rot=(0, s * 20, 0), paint=FELPOOL, sub=1); k.fin([(s * 1.7, Y - 0.2, 2.2), (s * 3.1, Y - 0.4, 2.9), (s * 3.7, Y - 1.0, 4.3), (s * 2.9, Y - 1.6, 5.4)], [0.95, 0.85, 0.6, 0.03], [0.9, 0.8, 0.55, 0.03], TUSK, side=(0, 1, 0), sharp=True)
        for i in range(3): k.tube([(s * (0.35 + 0.42 * i), Y - 2.15, 1.35), (s * (0.38 + 0.44 * i), Y - 2.4, 0.95), (s * (0.36 + 0.42 * i), Y - 2.35, 0.45)], [0.17, 0.14, 0.01], TUSK, n=5)
        k.tube(spline([(s * 1.5, Y - 1.5, 0.3), (s * 2.0, Y - 2.6, 0.4), (s * 1.7, Y - 3.2, 1.4)], 3), [0.36, 0.35, 0.32, 0.27, 0.2, 0.11, 0.01], TUSK, n=7)
        for i in range(4): k.tube(spline([(s * 0.5, Y + 1.8 + i * 0.95, 0.9), (s * (2.6 - 0.2 * i), Y + 1.9 + i, 1.6), (s * (2.9 - 0.25 * i), Y + 1.8 + i, 3.0 - 0.3 * i), (s * 1.5, Y + 1.7 + i, 4.0 - 0.35 * i)], 3), [0.3 - 0.022 * j for j in range(10)], B, n=6)
    k.tube([(0, Y + 1.2, 1.0), (0, Y + 3.0, 1.0), (0, Y + 5.0, 0.5)], [0.6, 0.5, 0.3], B, n=8); k.flowpool(-0.4, -1.4, 2.0, 1.5, 1); k.flowpool(3.2, -3.4, 2.5, 1.3, 2); k.flowpool(-4.4, -3.2, 1.7, 1.0, 4); k.flowpool(1.2, -5.4, 1.2, 0.6, 5); k.veins([[(0.6, -2.4, 0.06), (1.4, -2.8, 0.06), (2.0, -3.2, 0.06)], [(-1.8, -2.2, 0.06), (-2.6, -2.7, 0.06), (-3.4, -3.0, 0.06)]], w=0.9)
    for x, y, h in ((-5.6, 0.2, 2.2), (5.8, -0.6, 2.0), (5.0, 2.4, 1.6), (-6.4, 3.2, 1.8)): k.vine([(x, y, -0.1), (x + 0.2, y, h * 0.5), (x - 0.2, y, h)], 0.24, 0.12, every=0.5, spike=0.4, paint=P('#38402c', '#4c563c'), n=6, tip=True)
    [k.ball(q, (x, y, 0.1), scale=(1, 1, 0.6), paint=FELPOOL, sub=1) for x, y, q in ((3.0, -3.0, 0.24), (-0.2, -1.2, 0.2), (-4.6, -3.0, 0.2), (3.8, -3.8, 0.17))]; return k

def felpits():
    """The Fel Pits: a field of burning green slag broken by islands of black crust, falls of it down the crags behind."""
    k = Legion('lm_fel_pits', 209); HOT = Paint('#a4f820', dark=1.0, blotch=0.3, glow=('#6cc810', 0.4)); k.flowpool(0, -0.4, 6.6, 4.7, 3, HOT)
    for x, y, a, b in ((-3.0, -1.6, 1.5, 0.7), (2.6, -2.8, 1.7, 0.7), (0.4, 0.8, 1.6, 0.7), (4.2, 0.6, 1.0, 0.6), (-4.4, 1.6, 0.9, 0.5), (-0.6, -3.6, 0.9, 0.45)): k.flowpool(x, y, a, b, x * 2, SCORCH, SCORCH, 0.12); k.rock(0.4, (x + 0.2, y + 0.1, 0.1), paint=SCORCH)
    for x, y, r, h in ((-5.6, 5.2, 2.0, 4.6), (-2.0, 5.8, 1.9, 3.4), (2.2, 5.9, 2.2, 5.2), (5.8, 4.8, 2.0, 4.0), (7.4, 1.4, 1.1, 1.9), (-7.4, 1.0, 1.1, 1.8)): k.crag(x, y, r, h, SHADEROCK)
    for x, z, y0 in ((-3.8, 3.4, 4.3), (0.2, 3.0, 4.5), (4.1, 3.4, 4.0)): k.fin([(x, y0 + 0.7, z), (x + 0.1, y0 - 0.2, z * 0.8), (x - 0.1, y0 - 0.5, z * 0.35), (x, y0 - 1.0, 0.1)], [0.4, 0.6, 0.7, 1.1], [0.2] * 4, HOT)
    [k.cyl(0.3 * s, 0, 1.5 * s, (x, y, 0.1), n=6, paint=FELFIRE) for x, y, s in ((-1.6, -0.6, 0.8), (4.8, -1.2, 0.9), (1.4, 2.4, 0.7), (-5.0, -0.4, 0.7), (1.0, -1.6, 0.5))]; return k

def reaver():
    """Expedition Point's fel reaver: the machine fallen on its face, a hull of black plates ridged along the back, one clawed arm flung
    out with spikes at the wrist, barrels, and the expedition's red crates piled about it."""
    k = Legion('lm_reaver_wreck', 210); H = P('#2c2826', '#4a443e', 0.6, 0.35, var='#242020')
    m = k.mark(); prof = [(-4.6, 0.9, 0.9), (-3.2, 1.7, 1.7), (-1.2, 2.2, 2.5), (1.0, 2.0, 2.3), (2.8, 1.5, 1.5), (4.0, 0.9, 0.8)]; n = 10; v = [(x, math.cos(t) * w, max(0, math.sin(t)) * h) for x, w, h in prof for t in (i / (n - 1) * math.pi for i in range(n))]
    k.mesh(v, [list(range(n)), [5 * n + i for i in range(n)][::-1]] + [[l * n + i, l * n + i + 1, l * n + n + i + 1, l * n + n + i] for l in range(5) for i in range(n - 1)] + [[l * n, l * n + n, l * n + 2 * n - 1, l * n + n - 1] for l in range(5)], H)
    for i, x in enumerate((-3.0, -1.9, -0.8, 0.3, 1.4, 2.4)): w = 2.35 - abs(x + 0.4) * 0.28; h = 2.7 - abs(x + 0.4) * 0.38; k.fin([(x, -w, 0), (x, -w * 0.72, h * 0.72), (x, 0, h * 1.04), (x, w * 0.72, h * 0.72), (x, w, 0)], [0.62] * 5, [0.26] * 5, FIRON if i % 2 else COILM, side=(1, 0, 0), n=3); k.spike((x, 0, h), (-0.35, 0, 1), 1.0 - 0.1 * abs(i - 2), 0.26, FSTEEL)
    for a, z, l in ((-0.5, 0.7, 2.4), (0.1, 1.3, 2.6), (0.7, 0.8, 2.2)): k.spike((-4.2, a, z), (-1, a * 0.7, 0.12), l, 0.42, H)
    [k.ball(0.3, (-4.3, q * 0.6, 0.9), paint=FELGEM, sub=1) for q in (-1, 1)]
    k.tube([(1.8, -1.2, 1.2), (3.6, -2.2, 0.9)], [0.95, 0.75], H, n=9); k.ball(0.85, (3.7, -2.3, 0.85), paint=FIRON, sub=2); k.tube([(3.7, -2.3, 0.85), (6.0, -3.2, 0.7)], [0.7, 0.85], H, n=9); [k.tube([(3.7 + 2.3 * t, -2.3 - 0.9 * t, 0.85), (3.95 + 2.3 * t, -2.4 - 0.9 * t, 0.84)], 0.95, FSTEEL if j % 2 else FIRON, n=9) for j, t in enumerate((0.3, 0.6, 0.88))]
    for a in (-0.55, 0.0, 0.55): k.spike((6.0, -3.2, 0.75), (1, -0.4 + a, 0.1 + 0.2 * (a == 0)), 1.6, 0.34, FSTEEL)
    k.tube([(1.6, 1.4, 1.0), (3.4, 2.8, 0.7), (4.6, 3.0, 0.4)], [0.8, 0.7, 0.8], H, n=9); [k.tube([(-1.8 + 0.7 * i, 1.0, 2.0), (-2.6 + 0.7 * i, 1.8, 2.7)], [0.26, 0.3], FIRON, n=8) for i in range(3)]; k.group(m, rot=(0, 0, 14)); k.group(m, loc=(-0.6, 1.0, 0))
    R = P('#7c3a28', '#9a5038', 0.75, 0.25)
    for x, y in ((-3.4, 5.0), (5.8, 2.6)):
        for z, n in ((0, 3), (0.8, 2), (1.6, 1)):
            for i in range(n): j = k.mark(); k.crate(x + (i - (n - 1) / 2) * 0.86, y, 0.8, k.r.uniform(-8, 8), R); k.group(j, loc=(0, 0, z))
    k.fire(-5.6, -2.6, 0.7); k.fire(6.6, 0.2, 0.6); [k.ball(0.36, (x, y, 0.18), scale=(1.3, 0.9, 0.55), paint=PLASTER, sub=1) for x, y in ((-5.0, 4.4), (-5.6, 4.7), (-5.2, 4.5))]; return k

def handguldan():
    """The Hand of Gul'dan: the black volcano, fluted in columns of rock, green fire at its crown and running down its sides."""
    k = Legion('lm_guldan_peak', 211)
    for x, y, r, h in ((0, 3.6, 4.2, 10.0), (-3.0, 3.0, 2.8, 6.6), (3.2, 3.2, 2.7, 6.0), (-5.6, 3.4, 2.2, 4.0), (5.8, 3.6, 2.2, 3.8), (-1.6, 0.6, 1.9, 3.8), (1.9, 0.6, 1.8, 3.2), (-7.6, 1.6, 1.3, 1.9), (7.8, 1.8, 1.4, 2.1), (-4.0, 0.0, 1.3, 1.9), (4.4, 0.2, 1.2, 1.6)):
        n = 11; w = [1 + (0.12 if i % 2 else -0.08) + k.r.uniform(-0.05, 0.05) for i in range(n)]; k.lathe([(r * 1.08, -0.2), (r * 0.98, h * 0.22), (r * 0.74, h * 0.5), (r * 0.48, h * 0.78), (r * 0.3, h * 0.96), (r * 0.16, h)], (x, y, 0), n, SHADEROCK, wob=lambda i, a, z, w=w: (a * w[i], z + (0.05 * h * (i % 2) if z > h * 0.7 else 0)))
    k.cyl(1.0, 0.9, 0.3, (0, 3.6, 9.7), n=10, paint=FELPOOL); [k.cyl(r, 0, h, (x, y, 9.9), n=7, paint=p) for x, y, r, h, p in ((0, 3.6, 0.66, 2.6, FELFIRE), (0.5, 3.4, 0.4, 1.7, FELFIRE), (-0.5, 3.7, 0.42, 1.9, FELFIRE), (0, 3.1, 0.3, 1.4, FELF2))]
    for pts in ([(0.3, 2.45, 9.4), (0.1, 1.5, 7.6), (0.5, 0.4, 5.2), (0.0, -0.9, 3.2), (0.3, -1.7, 1.2), (0.1, -2.4, 0.05)], [(-0.7, 2.6, 9.0), (-1.5, 1.6, 6.6), (-2.6, 0.7, 4.6), (-3.0, 0.1, 2.6), (-2.7, -0.7, 0.9), (-2.6, -1.4, 0.05)], [(0.9, 2.7, 8.8), (1.9, 1.7, 6.2), (3.2, 1.0, 4.4), (3.3, 0.4, 2.4), (3.0, -0.4, 0.8), (3.0, -1.2, 0.05)]): k.tube(spline(pts, 3), [0.24 + 0.012 * i for i in range(16)], FELPOOL, n=6)
    k.flowpool(0.1, -3.2, 2.0, 0.9, 2); k.flowpool(-3.0, -2.2, 1.2, 0.6, 4); k.flowpool(3.4, -2.0, 1.2, 0.6, 1); k.veins([[(0.2, -4.0, 0.03), (0.6, -5.4, 0.03), (0.0, -6.6, 0.03), (0.4, -8.0, 0.03)]], w=0.7); return k

def damnation():
    """The Altar of Damnation: a broken paved way between tall cracked blocks of blue-grey stone to an altar and a ring of violet runes,
    stone mourners to each side, violet fires on tall irons, stone benches set in rows before it."""
    k = Legion('lm_damned_altar', 212, GREYSTONE); st = k.st; G = P('#74765a', '#8e906e', 0.65, 0.3, var='#64664c')
    RUNEV = Paint('#7c6cff', dark=1.0, glow=('#4c38e0', 0.45)); [k.basin([(r + 0.09, 0.05), (r + 0.09, 0.1), (r - 0.09, 0.1), (r - 0.09, 0.05)], (0, 1.6, 0), 36, RUNEV) for r in (2.75, 3.35)]; [k.box((0.12, 0.5, 0.05), (math.cos(a) * 3.05, 1.6 + math.sin(a) * 3.05, 0.05), rot=(0, 0, math.degrees(a) + 60 * (i % 3 - 1)), paint=RUNEV) for i, a in enumerate(j / 18 * math.tau for j in range(18))]
    k.runering(0, 2.4, 2.1, VFIRE, 8); k.lathe([(0.7, 0), (0.5, 0.5), (0.9, 0.9), (0.75, 1.0)], (0, 2.4, 0), 8, PANF); [k.fin([(math.cos(a) * 0.7, 2.4 + math.sin(a) * 0.7, 0.8), (math.cos(a) * 1.0, 2.4 + math.sin(a) * 1.0, 1.3), (math.cos(a) * 0.7, 2.4 + math.sin(a) * 0.7, 1.9)], [0.4, 0.3, 0.03], [0.12, 0.1, 0.03], PANF, side=(-math.sin(a), math.cos(a), 0)) for a in (i / 7 * math.tau for i in range(7))]; k.cyl(0.42, 0, 1.3, (0, 2.4, 0.9), n=7, paint=FIRE)
    k.box((3.4, 2.2, 0.12), (0, -0.6, 0), paint=G); k.box((2.2, 1.0, 0.8), (0, -0.4, 0.1), paint=G); k.box((2.5, 1.25, 0.2), (0, -0.4, 0.86), paint=st.trim); k.box((1.3, 0.5, 0.2), (0, -0.4, 1.06), paint=BONEP); k.ball(0.17, (-0.8, -0.4, 1.2), paint=BONEP, sub=1)
    def block(x, y, w, h, t, l=0): m = k.mark(); k.box((w, w * 0.85, h * 0.92), (0, 0, -0.2), paint=st.tones[int(abs(x) * 3) % 3], taper=0.93, jitter=0.05); k.cyl(w * 0.66, 0.05, 0.36, (0, 0, h * 0.92 - 0.22), rot=(0, 0, 45), n=4, paint=st.trim); [k.box((0.05, 0.05, h * 0.5), (q * w * 0.2, -w * 0.43, h * 0.3), rot=(0, 24 * q, 0), paint=st.joint) for q in (-1, 1)]; k.group(m, rot=(l, 0, t)); k.group(m, loc=(x, y, 0))
    block(-4.4, 1.0, 1.9, 4.2, 8); block(4.4, 1.0, 1.9, 4.2, -8); block(-3.8, 4.8, 1.5, 3.6, 20); block(3.9, 4.8, 1.5, 3.4, -16); block(-6.4, 3.4, 1.8, 3.0, 30, 34); block(6.4, 3.2, 1.8, 3.0, -30, 34)
    for s in (-1, 1):
        # (A mourner in stone: a long gown, a bowed hooded head, arms held out.)
        x = s * 2.6; k.lathe([(0.55, 0), (0.46, 0.6), (0.34, 1.3), (0.42, 1.75), (0.16, 2.05)], (x, 0.4, 0), 9, G); k.ball(0.27, (x, 0.3, 2.22), scale=(0.9, 1, 1.15), paint=G, sub=2); [k.tube([(x + q * 0.34, 0.4, 1.8), (x + q * 0.3 - s * 0.35, 0.1, 1.5), (x - s * 0.85 + q * 0.12, -0.1, 1.55)], [0.14, 0.12, 0.09], G, n=6) for q in (-1, 1)]; k.box((1.0, 1.0, 0.25), (x, 0.4, -0.05), paint=st.foot)
        for y in (-0.9, -3.0, -5.0): X = s * (1.7 if y > -2 else 3.9); k.cyl(0.24, 0.12, 0.16, (X, y, 0), n=6, paint=IRON); k.cyl(0.07, 0.07, 1.3, (X, y, 0.1), n=5, paint=IRON); k.lathe([(0.1, 1.3), (0.36, 1.55), (0.3, 1.62)], (X, y, 0), 7, IRON); k.cyl(0.26, 0, 0.8, (X, y, 1.56), n=6, paint=VFIRE); k.cyl(0.13, 0, 0.45, (X, y - 0.14, 1.56), n=5, paint=VF2)
        for i, y in enumerate((-2.9, -4.2, -5.5)): m = k.mark(); k.box((2.0, 0.55, 0.17), (0, 0, 0.5), paint=G); [k.box((0.26, 0.5, 0.52), (q * 0.75, 0, 0), paint=st.tones[1]) for q in (-1, 1)]; k.group(m, rot=(9 if (i + s) == 1 else 0, 0, s * 5)); k.group(m, loc=(s * 2.2, y, 0))
    k.skull(-2.0, -2.9, 0.66, 0.2, 10); k.path([(0, -6.8), (0, -4.0), (0, -1.9)], 1.6); return k

def felforge():
    """The Deathforge: a rift in the black rock running with green fire, scaffolds of broken timber climbing out of it, a horned kiln and
    anvil at its lip."""
    k = Legion('lm_deathforge_rift', 213)
    for x, y, r, h in ((-5.2, 4.4, 2.3, 4.4), (-1.8, 6.2, 2.4, 5.4), (2.4, 6.2, 2.3, 4.6), (5.8, 4.2, 2.2, 3.8), (7.2, 0.8, 1.4, 2.0), (-7.0, 0.6, 1.4, 2.2)): k.crag(x, y, r, h, SHADEROCK)
    k.flowpool(0.2, 2.2, 3.0, 1.6, 3); k.veins([[(-0.6, 1.4, 0.05), (-1.2, -0.6, 0.05), (-0.4, -2.6, 0.05), (-1.2, -5.0, 0.05)], [(2.2, 1.6, 0.05), (3.6, 0.4, 0.05), (4.4, -1.6, 0.05), (5.6, -2.8, 0.05)]], w=0.9)
    for x, z in ((-0.4, 4.2), (3.9, 3.2)): k.fin([(x, 5.0, z), (x + 0.1, 4.1, z * 0.75), (x, 3.8, z * 0.3), (x, 3.2, 0.1)], [0.5, 0.7, 0.8, 1.2], [0.2] * 4, FELPOOL)
    def scaffold(x, y, h, t):
        m = k.mark(); P1 = OLDWOOD; [k.tube([(a * 0.9, b * 0.7, 0), (a * 0.75 + 0.1, b * 0.6, h * k.r.uniform(0.85, 1.12))], 0.13, P1, n=5) for a in (-1, 1) for b in (-1, 1)]
        for i in range(int(h / 1.3)): z = 1.1 + i * 1.3; k.box((2.2, 1.7, 0.13), (0.05, 0, z), rot=(k.r.uniform(-4, 4), k.r.uniform(-5, 5), 0), paint=P1); [k.tube([(-0.85 * q, -0.68, z - 1.0), (0.85 * q, -0.68, z)], 0.07, TIMBER_D, n=4) for q in ((-1) ** i,)]
        for i in range(int(h / 0.36)): k.box((0.62, 0.08, 0.08), (1.05, -0.8, 0.3 + i * 0.36), paint=TIMBER_D)
        [k.tube([(1.05 + q * 0.3, -0.8, 0), (1.05 + q * 0.3, -0.76, h)], 0.06, TIMBER_D, n=4) for q in (-1, 1)]; k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    scaffold(4.2, 2.4, 5.6, -12); scaffold(-4.0, 1.8, 4.0, 16); k.tube([(-3.2, 1.8, 3.4), (3.6, 2.4, 4.0)], 0.12, OLDWOOD, n=5); k.box((3.0, 0.9, 0.12), (-1.9, 1.9, 3.5), rot=(0, -5, 3), paint=OLDWOOD); k.tube([(0.9, 2.0, 3.7), (0.9, 2.0, 2.2)], 0.05, IRON, n=4); k.lathe([(0.3, 0), (0.5, 0.4), (0.45, 0.7)], (0.9, 2.0, 1.5), 8, IRON); k.cyl(0.42, 0.42, 0.06, (0.9, 2.0, 2.15), n=8, paint=FELPOOL)
    k.felkiln(-3.4, -1.8, 1.0); k.box((0.9, 0.6, 0.5), (1.6, -1.6, 0), paint=FIRON); k.box((1.5, 0.6, 0.35), (1.6, -1.6, 0.5), paint=FSTEEL, taper=0.9); k.spike((2.3, -1.6, 0.7), (1, 0, 0), 0.6, 0.2, FSTEEL); k.spikeball(3.0, -3.6, 0.45); k.crate(-5.6, -2.8, 0.8, 24); return k

def garadar():
    """Garadar: the Mag'har's round clay huts, a drum of a tower on each with red hides awned out on poles, behind a fence of stakes with
    round shields at the gate."""
    k = Legion('lm_garadar', 214)
    def hut(x, y, r, tower=False):
        k.lathe([(r * 1.04, 0), (r, r * 0.5), (r * 0.86, r * 0.92), (r * 0.5, r * 1.14)], (x, y, 0), 16, CLAY); k.ring(r * 1.03, r * 0.44, 0.17, (x, y), n=16, paint=TIMBER_D); k.prism([(x - r * 0.3, 0), (x + r * 0.3, 0), (x + r * 0.28, r * 0.6), (x, r * 0.78), (x - r * 0.28, r * 0.6)], y - r * 1.08, y - r * 0.6, VOID); [k.tusk(x + s * r * 0.42, y - r * 1.12, r * 0.95, (-s * r * 0.24, 0), 0.13, 1) for s in (-1, 1)]
        z = r * 1.05; k.cyl(r * 0.56, r * 0.48, r * 0.5, (x, y, z), n=12, paint=CLAYD); k.lathe([(r * 0.6, 0), (r * 0.4, r * 0.16), (r * 0.3, r * 0.2)], (x, y, z + r * 0.5), 12, CLAY)
        for i in range(5): a = -math.pi / 2 + i / 5 * math.tau; c, s = math.cos(a), math.sin(a); L = lambda q, w, h: (x + c * q - s * w, y + s * q + c * w, h); v = [L(r * 0.5, -r * 0.24, z + r * 0.42), L(r * 0.5, r * 0.24, z + r * 0.42), L(r * 1.1, r * 0.34, z + r * 0.22), L(r * 0.85, 0, z + r * 0.2), L(r * 1.1, -r * 0.34, z + r * 0.22)]; k.mesh(v + [(p[0], p[1], p[2] + 0.07) for p in v], [[0, 1, 2, 3, 4], [9, 8, 7, 6, 5]] + [[j, (j + 1) % 5, 5 + (j + 1) % 5, 5 + j] for j in range(5)], REDHIDE2 if i % 2 else P('#9a5030', '#b86a44')); [k.tube([L(r * 0.5, q * r * 0.24, z + r * 0.1), L(r * 1.16, q * r * 0.36, z + r * 0.28)], 0.06, POST, n=4) for q in (-1, 1)]
    def watch(x, y): k.lathe([(0.9, 0), (0.55, 0.7), (0.5, 2.6)], (x, y, 0), 9, TERRUNK); k.cyl(1.4, 1.5, 0.2, (x, y, 2.5), n=12, paint=OLDWOOD); m = k.mark(); hut(0, 0, 1.25); k.group(m, loc=(x, y, 2.6))
    hut(-3.6, 1.8, 2.1); hut(3.8, 3.2, 1.9); watch(0.4, 5.4); hut(6.2, -0.4, 1.3); k.palisade([(-6.8, -1.2), (-4.8, -3.0), (-2.0, -3.8)], 1.7, 0.42); k.palisade([(1.8, -3.8), (4.4, -3.2)], 1.7, 0.42)
    for s in (-1, 1): x = s * 1.6; k.cyl(0.2, 0.16, 2.9, (x, -3.9, 0), n=7, paint=TIMBER); m = k.mark(); k.cyl(0.68, 0.6, 0.16, (0, 0, 0), n=14, paint=REDHIDE2); k.cyl(0.25, 0.15, 0.28, (0, 0, 0), n=8, paint=GILD); k.tube([(math.cos(t) * 0.66, math.sin(t) * 0.66, 0.06) for t in (i / 14 * math.tau for i in range(15))], 0.07, POST, n=5, cap=False); k.group(m, rot=(90, 0, 0)); k.group(m, loc=(x, -4.05, 2.2))
    k.fire(0.2, -0.4, 1.0); k.pots([(-1.4, -1.0, 0.34), (-1.8, -0.4, 0.28)]); k.path([(0, -5.6), (0, -3.0), (0, -1.6)], 1.6); return k

def magharpost():
    """The Mag'har post in Hellfire: round halls of hide and stone strapped in iron under lapped roofs, a low arch between them, a caged
    wagon at the roadside."""
    k = Legion('lm_maghar_halls', 215, FELROCK)
    for s, r, y in ((-1, 2.7, 2.6), (1, 2.5, 3.0)):
        x = s * 4.1; k.drum(r * 1.02, r, 0, 1.5, 2, n=12, at=(x, y), proud=0.12); k.ring(r * 1.06, 1.42, 0.3, (x, y), n=16, paint=FIRON); k.cyl(r * 0.95, r * 0.95, 1.2, (x, y, 1.6), n=16, paint=OGPALE); m = k.mark(); k.hip(r * 2.1, r * 2.1, 2.7, r * 0.62, Roof('#5e4034', '#4e342c', '#3a2a28'), rows=4, tip=0.16, over=0.5, curve=-0.25, n=10); k.group(m, loc=(x, y, 0)); k.cyl(r * 0.24, r * 0.12, 0.3, (x, y, 2.6 + r * 0.58), n=8, paint=FIRON)
        for i in range(6): a = i / 6 * math.tau + 0.52; c, q = math.cos(a), math.sin(a); k.tube([(x + c * r * 1.2, y + q * r * 1.2, 0), (x + c * r * 1.06, y + q * r * 1.06, 1.5), (x + c * r * 1.0, y + q * r * 1.0, 2.8)], [0.26, 0.22, 0.2], FIRON, n=5); k.cyl(0.36, 0.0, 0.7, (x + c * r * 1.24, y + q * r * 1.24, 0), n=6, paint=FSTEEL); k.spike((x + c * r * 1.05, y + q * r * 1.05, 2.8), (c * 0.5, q * 0.5, 1), 1.3, 0.16, FSTEEL) if i % 2 else None
        k.spike((x, y, 2.7 + r * 0.55), (s * 0.1, 0, 1), 1.5, 0.2, FSTEEL)
    k.box((3.2, 1.2, 0.7), (0, 2.4, 2.4), paint=FELROCK.trim); k.prism([(-1.0, 0), (1.0, 0), (1.0, 1.7), (0, 2.4), (-1.0, 1.7)], 1.76, 2.6, VOID); [k.horniron([(s * 1.25, 1.7, 0), (s * 1.3, 1.6, 2.2), (s * 0.7, 1.4, 3.6)], 0.24) for s in (-1, 1)]; [k.torch(s * 1.6, 0.9, 1.7) for s in (-1, 1)]
    def cage(k): [k.tube([(q * 0.55, y, 0.7), (q * 0.55, y, 1.7)], 0.06, OLDWOOD, n=4) for q in (-1, 1) for y in (-0.9, -0.3, 0.3, 0.9)]; [k.tube(spline([(-0.55, y, 1.6), (0, y, 2.1), (0.55, y, 1.6)], 3), 0.06, OLDWOOD, n=4) for y in (-0.9, 0, 0.9)]
    k.cart(-3.4, -3.0, 68, cage); k.barrel(-1.3, -3.4, 0.36); k.crate(-0.8, -2.6, 0.66, 20); k.felstakes([(-7.2, 0.2), (-5.8, -0.8)], 1.3); k.felstakes([(5.6, -0.6), (7.0, 0.4)], 1.3); return k

def spikepost():
    """Shadowmoon Village: a round pavilion of red hides on lashed posts, a wall of bent bone plates and tusks round it, lanterns, a great
    spiked fire-pit, stakes behind."""
    k = Legion('lm_bone_village', 216); X, Y, r = -0.4, 2.2, 3.0
    k.cyl(r * 1.02, r, 0.34, (X, Y, 0), n=16, paint=OLDWOOD)
    for i in range(8): a = (i + 0.5) / 8 * math.tau; c, s = math.cos(a), math.sin(a); k.cyl(0.32, 0.26, 2.2, (X + c * r * 0.86, Y + s * r * 0.86, 0.2), n=8, paint=BONEP); [k.ring(0.32, z, 0.1, (X + c * r * 0.86, Y + s * r * 0.86), n=8, paint=LASH) for z in (0.7, 1.4, 2.0)]; k.spike((X + c * r * 1.16, Y + s * r * 1.16, 2.2), (c, s, 0.25), 0.8, 0.22, TUSK)
    n = 16; k.lathe([(r * 1.26, 2.1), (r * 0.98, 2.6), (r * 0.62, 3.5), (r * 0.4, 4.2)], (X, Y, 0), n, REDHIDE2, wob=lambda i, a, z: (a * (1.04 if i % 2 else 0.96), z - (0.14 if i % 2 and z < 2.2 else 0))); k.lathe([(r * 0.52, 4.15), (r * 0.36, 4.5), (r * 0.12, 4.9)], (X, Y, 0), n, HIDER); [k.tube([(X + math.cos(a) * r * 1.3, Y + math.sin(a) * r * 1.3, 2.12), (X + math.cos(a) * r * 1.0, Y + math.sin(a) * r * 1.0, 2.68), (X + math.cos(a) * r * 0.4, Y + math.sin(a) * r * 0.4, 4.3)], 0.09, TIMBER, n=5) for a in (i / 8 * math.tau for i in range(8))]; k.box((1.5, 0.8, 0.7), (X, Y, 0.34), paint=HIDE_D)
    for a, h in ((150, 2.8), (172, 2.5), (192, 2.0), (128, 2.9), (106, 2.7), (52, 2.6), (30, 2.4), (8, 2.0)): t = math.radians(a); c, s = math.cos(t), math.sin(t); k.fin([(X + c * 4.6, Y + s * 4.2, 0), (X + c * 5.0, Y + s * 4.6, h * 0.5), (X + c * 4.7, Y + s * 4.3, h)], [1.5, 1.7, 0.9], [0.22, 0.24, 0.12], BONEP, side=(-s, c, 0)); k.ball(0.26, (X + c * 4.9, Y + s * 4.5, h * 0.45), paint=TUSK, sub=1)
    for s in (-1, 1): [k.fin([(X + s * (2.0 + 0.8 * i), -1.5 - 0.1 * i, 0), (X + s * (2.3 + 0.8 * i), -1.6 - 0.1 * i, 0.8), (X + s * (2.2 + 0.8 * i), -1.6 - 0.1 * i, 1.8 - 0.2 * i)], [0.6, 0.55, 0.03], [0.2, 0.18, 0.03], TUSK, side=(1, 0, 0), sharp=True) for i in range(4)]; x = X + s * 1.5; k.cyl(0.08, 0.08, 1.1, (x, -2.2, 0), n=5, paint=TIMBER_D); k.box((0.42, 0.42, 0.5), (x, -2.2, 1.0), paint=LIGHTY); k.cyl(0.42, 0.05, 0.3, (x, -2.2, 1.5), n=4, paint=REDHIDE2, rot=(0, 0, 45))
    # (The fire-pit: a horned stone bowl, charred logs stood in it.)
    x, y = 4.6, -2.6; k.lathe([(1.5, 0), (1.35, 0.5), (1.0, 0.6), (0.9, 0.4)], (x, y, 0), 10, GREYSTONE.tones[1]); [k.fin([(x + math.cos(a) * 1.2, y + math.sin(a) * 1.2, 0.3), (x + math.cos(a) * 1.5, y + math.sin(a) * 1.5, 0.9), (x + math.cos(a) * 1.1, y + math.sin(a) * 1.1, 1.6)], [0.5, 0.4, 0.03], [0.2, 0.18, 0.03], FIRON, side=(-math.sin(a), math.cos(a), 0)) for a in (i / 8 * math.tau for i in range(8))]; [k.tube([(x + math.cos(a) * 0.7, y + math.sin(a) * 0.7, 0.3), (x + math.cos(a) * 0.15, y + math.sin(a) * 0.15, 2.0)], [0.2, 0.16], lm_wild.lm_fallen.CHAR, n=6) for a in (0.3, 1.5, 2.7, 3.9, 5.1)]; k.cyl(0.6, 0, 2.3, (x, y, 0.4), n=7, paint=FIRE); k.cyl(0.3, 0, 1.5, (x, y - 0.4, 0.4), n=6, paint=FIRE_Y)
    k.felstakes([(4.2, 5.4), (6.4, 3.4), (7.2, 1.2)], 2.0); k.felstakes([(-6.8, 1.0), (-6.4, -1.4)], 1.8); return k

def kilsorrow():
    """Kil'sorrow Fortress: a keep of blue-grey stone with swept green-brown roofs, a small tower at each corner and a taller one lit in
    the middle, black thorn-bristled mounds and violet banners before it, a plank watch-roof."""
    S = Stone('#5e6a6e', '#525e62', '#6c787a', '#7a8686', '#445054', '#30383c'); T = Roof('#544a26', '#463e20', '#6a7034'); k = Legion('lm_kilsorrow_keep', 217, S)
    k.house(6.2, 4.4, 0, 2.7, 4, at=(0, 3.4), nw=7, nd=5); k.box((6.5, 4.7, 0.3), (0, 3.4, 2.6), paint=S.trim); m = k.mark(); k.hip(5.6, 4.0, 2.9, 1.5, T, rows=4, tip=0.45, over=0.3, curve=0.3); k.box((2.4, 1.8, 1.0), (0, 0, 4.2), paint=LIGHTY); [k.box((0.18, 1.9, 1.0), (q, 0, 4.2), paint=TIMBER_D) for q in (-1.1, -0.55, 0, 0.55, 1.1)]; k.hip(3.0, 2.4, 5.2, 1.4, T, rows=3, tip=0.05, over=0.35, curve=0.35); k.group(m, loc=(0, 3.4, 0))
    def turret(x, y, r, h): k.drum(r * 1.15, r * 0.92, 0, h, 3, n=8, at=(x, y), proud=0.12); k.cyl(r * 0.8, r * 1.0, 0.6, (x, y, h), n=8, paint=TIMBER_D); [k.box((0.24, 0.12, 0.34), (x + math.cos(a) * r * 0.95, y + math.sin(a) * r * 0.95, h + 0.1), rot=(0, 0, math.degrees(a) + 90), paint=LIGHTY) for a in (i / 6 * math.tau + 0.52 for i in range(6))]; m = k.mark(); k.hip(r * 2.5, r * 2.5, h + 0.55, r * 0.95, T, rows=3, tip=0.05, over=0.35, curve=0.4, n=8); k.group(m, loc=(x, y, 0)); k.spike((x, y, h + 0.5 + r * 0.9), (0, 0, 1), 0.7, 0.08, IRON)
    for x, y in ((-3.6, 1.2), (3.6, 1.2), (-3.6, 5.6), (3.6, 5.6)): turret(x, y, 1.1, 2.7)
    k.box((1.6, 0.5, 2.3), (0, 1.1, 0), paint=TIMBER_D); k.prism([(-0.6, 0), (0.6, 0), (0.6, 1.4), (0, 2.0), (-0.6, 1.4)], 0.78, 1.2, VOID); k.steps(1.0, 3, 1.6)
    # (The thorn mounds: heaped black quills.)
    for x, y, s in ((-5.4, -1.8, 1.1), (4.6, -2.4, 1.0), (6.2, -0.6, 0.8)):
        k.ball(s, (x, y, 0.2), scale=(1.5, 1.0, 0.75), paint=P('#2a2826', '#403c38', 0.6, 0.4), sub=2, jitter=s * 0.14)
        for i in range(12): a = i * 2.4; q = 0.3 + 0.6 * ((i * 0.618) % 1); d = Vector((math.cos(a) * q, math.sin(a) * q, 0.8)); k.spike((x + d.x * s * 1.2, y + d.y * s * 0.8, 0.2 + s * 0.62 * (1 - q * 0.5)), d, 0.6 * s, 0.1, P('#38342e', '#504a42'))
    V = P('#4a2a78', '#643c9a', 0.8, 0.15); [k.banner(x, -1.4, 2.8, V, 0.8) for x in (-1.9, 1.9)]; k.palisade([(-3.6, -4.2), (-1.6, -4.6)], 1.2, 0.4); k.palisade([(1.6, -4.6), (3.6, -4.2)], 1.2, 0.4)
    m = k.mark(); [k.tube([(a * 1.2, b * 1.0, 0), (a * 0.85, b * 0.7, 2.6)], 0.17, TIMBER, n=6) for a in (-1, 1) for b in (-1, 1)]; k.box((2.2, 1.8, 0.16), (0, 0, 1.6), paint=OLDWOOD); k.hip(2.3, 2.0, 2.6, 1.0, T, rows=2, over=0.4, tip=0.06, curve=0.2); k.group(m, loc=(-6.4, 3.8, 0)); return k

def bloodtower(name, green=False, seed=218):
    """The blood elves' tower (Falcon Watch; Firewing Point in green light): a white shaft wound with gold, pinched and flared, a gilt
    collar, a red spire, round pavilions with red domes about its foot, runes, banners, floating orbs."""
    S = Stone('#8aa08c', '#7c927e', '#98ac98', '#c0a448', '#66786a', '#50605a') if green else BEWHITE; k = Legion(name, seed, S); st = k.st; X, Y, H = 0.2, 3.4, 9.0
    k.cyl(3.0, 2.7, 0.6, (X, Y, 0), n=20, paint=st.foot); k.cyl(2.4, 2.3, 0.5, (X, Y, 0.6), n=20, paint=st.tones[0]); k.lathe([(1.9, 1.0), (1.75, 1.9), (1.3, 2.7), (1.05, 4.2), (0.95, 5.6), (1.05, 6.6), (1.3, 7.2)], (X, Y, 0), 16, st.tones[2]); k.ring(2.0, 1.05, 0.26, (X, Y), n=20, paint=BEGOLD); k.lathe([(1.7, 1.75), (2.0, 1.95), (1.5, 2.3)], (X, Y, 0), 16, BERED); [k.ball(0.2, (X + math.cos(a) * 1.84, Y + math.sin(a) * 1.84, 1.5), scale=(1, 1, 1.4), paint=REDGEM, sub=1) for a in (-2.4, -1.9, -1.24, -0.75)]
    k.tube([(X + math.cos(t * 7 - 1.6) * (1.36 - 0.36 * min(1, t * 1.8) + 0.2 * max(0, t - 0.75)), Y + math.sin(t * 7 - 1.6) * (1.36 - 0.36 * min(1, t * 1.8) + 0.2 * max(0, t - 0.75)), 2.6 + 4.3 * t) for t in (i / 26 for i in range(27))], 0.13, BEGOLD, n=5)
    k.lathe([(1.25, 7.0), (1.75, 7.35), (1.8, 7.6), (1.35, 7.7)], (X, Y, 0), 16, BEGOLD); k.lathe([(1.2, 7.6), (1.15, 8.1), (0.8, 8.5), (0.36, 9.0)], (X, Y, 0), 14, BERED); k.lathe([(0.42, 8.95), (0.5, 9.15), (0.2, 9.4), (0.02, 11.2)], (X, Y, 0), 8, BEGOLD); k.ball(0.26, (X, Y - 0.42, 8.7), paint=REDGEM, sub=1)
    if green: [(k.tube(spline([(X + s * 1.0, Y, 6.0), (X + s * 1.8, Y, 6.4), (X + s * 1.9, Y, 7.0)], 3), 0.14, BEGOLD, n=5), k.lathe([(0.1, 6.6), (0.5, 7.1), (0.45, 7.6), (0.6, 7.7), (0.3, 8.1), (0.02, 8.7)], (X + s * 1.95, Y, 0), 9, BEGOLD), k.ball(0.2, (X + s * 1.95, Y - 0.45, 7.35), paint=REDGEM, sub=1)) for s in (-1, 1)]
    k.prism([(X - 0.5, 1.0), (X + 0.5, 1.0), (X + 0.5, 2.0), (X, 2.6), (X - 0.5, 2.0)], Y - 2.0, Y - 1.2, VOID); k.stair(X, Y - 2.2, 1.5, 5, 0.22, 0.34)
    def pavilion(x, y, r, dome, solid=False):
        k.cyl(r * 1.12, r * 1.06, 0.3, (x, y, 0), n=16, paint=st.foot)
        if solid: k.cyl(r * 0.96, r * 0.92, r * 0.85, (x, y, 0.3), n=16, paint=st.tones[2]); [k.ball(0.17, (x + math.cos(a) * r * 0.96, y + math.sin(a) * r * 0.96, r * 0.6), scale=(1, 1, 1.3), paint=REDGEM, sub=1) for a in (-2.6, -2.1, -1.05, -0.5)]; k.prism([(x - 0.4, 0.3), (x + 0.4, 0.3), (x + 0.4, 1.1), (x, 1.5), (x - 0.4, 1.1)], y - r * 1.02, y - r * 0.6, VOID)
        else: [k.lathe([(0.26, 0.3), (0.16, 0.5), (0.13, r * 0.7), (0.26, r * 0.92)], (x + math.cos(a) * r * 0.86, y + math.sin(a) * r * 0.86, 0), 8, st.tones[2]) for a in (i / 8 * math.tau + 0.39 for i in range(8))]; k.ball(0.36, (x, y, 0.8), scale=(0.8, 0.8, 1.6), paint=VFIRE if not green else REDGEM, sub=2)
        z = 0.3 + r * 0.85; k.ring(r * 1.08, z, 0.26, (x, y), n=20, paint=BEGOLD); k.lathe([(r * 1.04, z + 0.24), (r * 0.98, z + r * 0.3), (r * 0.66, z + r * 0.58), (r * 0.1, z + r * 0.72)], (x, y, 0), 16, dome); [k.tube([(x + math.cos(a) * r * 1.06, y + math.sin(a) * r * 1.06, z + 0.26), (x + math.cos(a) * r * 1.0, y + math.sin(a) * r * 1.0, z + r * 0.31), (x + math.cos(a) * r * 0.68, y + math.sin(a) * r * 0.68, z + r * 0.6), (x, y, z + r * 0.76)], 0.07, BEGOLD, n=4) for a in (i / 6 * math.tau + 0.2 for i in range(6))]
    pavilion(-4.6, 0.6, 1.7, BERED if not green else P('#5a3826', '#744c36', 0.7, 0.3), True); pavilion(4.8, 0.8, 1.6, BLUEDOME if not green else P('#5a3826', '#744c36', 0.7, 0.3), green)
    if green: k.runering(0.2, -2.6, 1.9, VFIRE, 6)
    else: k.cyl(1.5, 1.4, 0.2, (0.2, -2.4, 0), n=16, paint=st.foot); k.lathe([(0.5, 0.2), (0.3, 0.7), (0.7, 1.1), (0.6, 1.2)], (0.2, -2.4, 0), 10, BEGOLD); k.cyl(0.36, 0, 0.9, (0.2, -2.4, 1.1), n=7, paint=VFIRE)
    [k.elfbanner(s * 2.7 + 0.2, -3.6) for s in (-1, 1)]
    for x, y, z, r in ((-3.4, 4.6, 5.4, 0.62), (-4.4, 4.0, 4.0, 0.42), (3.4, 5.0, 4.6, 0.5)) if green else (): k.ball(r, (x, y, z), paint=st.tones[0], sub=2); k.tube([(x + math.cos(t) * r * 1.35, y, z + math.sin(t) * r * 1.35) for t in (i / 12 * math.tau * 0.8 for i in range(13))], 0.09, BEGOLD, n=5)
    for x, y in ((-2.4, -1.4), (2.9, -1.2)): k.lantern(x, y, 1.5, VFIRE if not green else REDGEM)
    return k

def manaforge():
    """A manaforge: folded violet-grey plates like a closing bud round a core of light that streams out of its crown, copper ribs between
    them, great hulled feet, a pointed door, and copper-elbowed conduits of light running off either side."""
    k = Legion('lm_nether_forge', 220); C = (0, 2.6)
    k.lathe([(3.6, 0), (3.2, 1.2), (2.2, 3.0), (1.8, 4.2)], (*C, 0), 12, FORGED); k.lathe([(1.3, 4.0), (1.5, 6.0), (0.9, 8.4)], (*C, 0), 12, COPPER); k.lathe([(0.75, 4.0), (0.6, 8.6), (0.42, 11.4)], (*C, 0), 10, ARCANE); k.lathe([(0.4, 8.0), (0.22, 12.0)], (*C, 0), 8, ARC2)
    for i in range(5): z = 4.6 + 0.75 * i; k.ring(1.72 - 0.12 * abs(i - 1.5), z, 0.24, C, n=14, paint=COPPER)
    for i in range(6): a = math.radians(-90 + 60 * i); c, s = math.cos(a), math.sin(a); L = lambda q, z: (c * q, C[1] + s * q, z); k.fin([L(1.7, 3.4), L(2.5, 5.0), L(2.2, 7.2), L(1.1, 9.4)], [1.5, 1.9, 1.35, 0.04], [0.5, 0.5, 0.4, 0.04], FORGE, side=(-s, c, 0)); k.fin([L(2.0, 3.6), L(2.82, 5.0), L(2.5, 7.0)], [0.26, 0.3, 0.05], [0.16] * 3, FORGED, side=(-s, c, 0)); k.ball(0.2, L(2.8, 5.0), scale=(1, 1, 1.5), paint=ARCANE, sub=1)
    for i in range(6): a = math.radians(-60 + 60 * i); c, s = math.cos(a), math.sin(a); L = lambda q, z: (c * q, C[1] + s * q, z); k.fin([L(4.6, -0.1), L(4.6, 1.5), L(3.3, 3.2), L(2.0, 4.6)], [2.5, 2.7, 2.0, 0.6], [1.2, 1.2, 0.8, 0.3], FORGE, side=(-s, c, 0)); k.fin([L(5.24, 0.1), L(5.24, 1.4), L(3.82, 3.2)], [0.9, 0.9, 0.5], [0.16] * 3, FORGED, side=(-s, c, 0)); k.fin([L(5.34, 0.5), L(5.34, 1.4), L(4.4, 2.5)], [0.2, 0.24, 0.1], [0.14] * 3, ARCANE, side=(-s, c, 0))
    F = C[1] - 4.2; k.prism([(-1.5, 0), (1.5, 0), (1.3, 1.8), (0.5, 3.0), (0, 4.4), (-0.5, 3.0), (-1.3, 1.8)], F, F + 2.0, FORGE); k.prism([(-1.0, 0), (1.0, 0), (0.85, 1.6), (0, 3.0), (-0.85, 1.6)], F - 0.12, F, FORGED); k.prism([(-0.6, 0), (0.6, 0), (0.6, 1.2), (0, 2.0), (-0.6, 1.2)], F - 0.24, F - 0.1, VOID); k.ball(0.22, (0, F - 0.16, 2.6), scale=(1, 0.5, 1.7), paint=ARCANE, sub=1)
    for s in (-1, 1): m = k.mark(); k.box((1.1, 0.3, 1.2), (s * 1.95, F + 0.5, 0), paint=REDGEM); k.box((0.26, 0.6, 1.5), (s * 1.95, F + 0.4, 0), paint=FORGED); k.arcpipe([(s * 4.4, 1.4, 1.3), (s * 7.2, 0.2, 1.4), (s * 8.4, -0.6, 1.4), (s * 8.8, -1.2, -0.3)], 0.62); k.arcpipe([(s * 4.4, 4.4, 1.3), (s * 7.4, 5.4, 1.5), (s * 8.4, 5.8, -0.3)], 0.5); k.elfbanner(s * 2.6, -3.4)
    [k.floater(x, y, z, r, NETHER) for x, y, z, r in ((-5.4, 6.2, 5.2, 0.8), (5.6, 6.0, 6.0, 0.7), (-4.4, 6.0, 7.0, 0.45))]; return k

def tempestkeep():
    """Tempest Keep: the great ship of the naaru, copper ribs folded up round a tall core over a banded violet hull of crystal, and three
    lesser crystal ships riding about it, one red."""
    k = Legion('lm_tempest_ship', 221); C = (0, 3.4); Z = 2.6
    k.lathe([(0.2, -2.4), (1.4, -1.5), (2.6, -0.4), (3.2, 0.4)], (*C, Z), 12, CRYSV); [k.tube([(C[0] + math.cos(a) * q, C[1] + math.sin(a) * q, Z - 0.3 - 0.3 * (i % 3)), (C[0] + math.cos(a) * q * 0.96, C[1] + math.sin(a) * q * 0.96, Z - 1.7 - 0.5 * (i % 2))], [0.36, 0.02], CRYSV, n=5) for i, (a, q) in enumerate((j / 11 * math.tau, 2.4 - 0.5 * (j % 2)) for j in range(11))]
    k.lathe([(3.3, 0.2), (3.7, 0.6), (3.7, 1.0), (3.3, 1.3), (2.4, 1.7), (1.6, 2.2)], (*C, Z), 20, FORGE); k.ring(3.78, Z + 0.7, 0.26, C, n=24, paint=ARCANE); k.ring(3.5, Z + 1.24, 0.2, C, n=24, paint=COPPER)
    for i in range(10): a = i / 10 * math.tau - math.pi / 2; c, s = math.cos(a), math.sin(a); L = lambda q, z: (C[0] + c * q, C[1] + s * q, Z + z); k.fin([L(3.5, -0.3), L(4.2, 0.6), L(4.0, 1.6), L(3.5, 2.4 if i % 2 else 2.0)], [0.6, 0.62, 0.4, 0.03], [0.4, 0.4, 0.26, 0.03], FORGE if i % 2 else BRONZE, side=(-s, c, 0))
    k.lathe([(1.4, 2.0), (1.0, 2.8), (0.9, 3.8)], (*C, Z), 10, COPPER); k.lathe([(0.95, 3.6), (1.1, 5.0), (0.9, 7.2), (0.5, 8.4), (0.02, 8.9)], (*C, Z), 10, CRYSV)
    for i in range(6): a = i / 6 * math.tau - math.pi / 2; c, s = math.cos(a), math.sin(a); L = lambda q, z: (C[0] + c * q, C[1] + s * q, Z + z); k.fin([L(1.1, 3.2), L(1.75, 4.6), L(1.6, 7.0), L(1.2, 9.2 if i % 2 else 8.4)], [0.8, 1.05, 0.9, 0.2], [0.34, 0.36, 0.3, 0.1], COPPER if i % 2 else BRONZE, side=(-s, c, 0)); k.fin([L(1.36, 3.6), L(1.98, 4.8), L(1.82, 6.8)], [0.2, 0.26, 0.12], [0.12] * 3, FORGE, side=(-s, c, 0))
    k.prism([(-0.7, Z + 1.0), (0.7, Z + 1.0), (0.6, Z + 2.2), (0, Z + 3.2), (-0.6, Z + 2.2)], C[1] - 4.2, C[1] - 2.4, FORGE); k.prism([(-0.36, Z + 1.1), (0.36, Z + 1.1), (0.36, Z + 1.9), (0, Z + 2.5), (-0.36, Z + 1.9)], C[1] - 4.3, C[1] - 4.1, ARCANE)
    def ship(x, y, z, s, cr): m = k.mark(); k.lathe([(0.15, -1.4), (0.8, -0.8), (1.1, -0.1)], (0, 0, 0), 9, cr); [k.tube([(math.cos(a) * 0.7, math.sin(a) * 0.7, -0.6), (math.cos(a) * 0.62, math.sin(a) * 0.62, -1.7)], [0.2, 0.02], cr, n=5) for a in (i / 7 * math.tau for i in range(7))]; k.lathe([(1.0, -0.15), (1.65, -0.04), (1.6, 0.1), (1.0, 0.14)], (0, 0, 0), 16, BRONZE); k.lathe([(1.05, 0.1), (1.0, 0.6), (0.75, 1.1), (0.5, 1.4)], (0, 0, 0), 12, FORGE); [k.tube([(math.cos(t) * q, math.sin(t) * q, zz) for t in (i / 10 * math.tau for i in range(11))], 0.07, FORGED, n=4) for q, zz in ((1.05, 0.45), (0.86, 0.95))]; k.ball(0.24, (0, -0.95, 0.75), paint=COPPER, sub=1); k.cluster(0, 0, 0.9, 2.5, cr, 7, 0.3); k.group(m, scale=s); k.group(m, loc=(x, y, z))
    ship(-6.6, 1.4, 2.6, 1.25, CRYSV); ship(6.8, 2.2, 3.4, 1.25, CRYSV); ship(-5.0, 7.2, 6.0, 1.0, CRYSR)
    # (The ground under it, and the bridge of light down to it.)
    k.crag(0.0, -3.6, 1.6, 0.9, NETHER); k.arcpipe([(0, C[1] - 4.2, Z + 0.4), (0, -2.2, 1.6), (0, -3.2, 0.7)], 0.45); [k.rock(r, (x, y, 0), paint=NETHER, sub=2) for x, y, r in ((-3.4, -2.4, 0.8), (3.8, -2.8, 0.9), (-6.4, -1.8, 0.6), (6.6, -1.4, 0.7))]; [k.floater(x, y, z, r, NETHER) for x, y, z, r in ((-3.4, -0.6, 1.6, 0.5), (3.6, -0.6, 1.9, 0.55), (4.4, 6.6, 6.6, 0.5))]; [k.cluster(x, y, 0, 1.0, CRYSV, 5) for x, y in ((-2.2, -4.2), (2.4, -4.6))]; return k

def dometree(k, x, y, h, s, leaf): k.tube(spline([(x, y, -0.1), (x + 0.2 * s, y, h * 0.5), (x - 0.1 * s, y, h)], 3), [0.24, 0.22, 0.2, 0.18, 0.16, 0.14, 0.12], TRUNK, n=7); [k.ball(q * abs(s), (x + a * s, y + b, h + c), scale=(1.3, 1.15, 0.6), paint=leaf, sub=2, jitter=q * 0.24) for a, b, c, q in ((-0.7, 0.1, 0.0, 0.95), (0.7, 0.3, 0.05, 0.9), (0, -0.4, 0.5, 0.85))]
VERD = Paint('#33562a', top='#55803a', dark=0.5, blotch=0.4, smooth=True); GRASS = Paint('#3e5c28', top='#5a7a36', dark=0.75, blotch=0.4)

def dome(name='lm_ecodome_garden', storm=False, seed=222):
    """An eco-dome: violet light over a round of living forest, held by jointed arms of dark metal reaching up from the rim to a lens over
    the crown, a black-ribbed gate with a red emblem. The Stormspire: the draenei's spire on a planted terrace within the ring of lamps."""
    k = Legion(name, seed, OCHRE); C = (0, 2.0); R = 6.6; k.cyl(R, R * 0.97, 0.4, (*C, 0), n=26, paint=NETHER); k.cyl(R * 0.95, R * 0.95, 0.08, (*C, 0.4), n=26, paint=GRASS)
    m = k.mark()
    if storm:
        k.cyl(3.4, 3.1, 1.2, (0, 3.2, 0), n=12, paint=OCHRE.tones[1]); k.ring(3.3, 1.1, 0.24, (0, 3.2), n=16); k.cyl(3.0, 3.0, 0.06, (0, 3.2, 1.32), n=16, paint=GRASS); k.dspire(0, 4.0, 8.6, 0.85, 1.3); k.stair(0, 0.2, 1.9, 5, 0.24, 0.34); [k.egghut(s * 4.2, 1.2, 1.35, -s * 24, 3) for s in (-1, 1)]; [k.crystal((s * 1.4, 2.6, 1.3), (s * 0.4, -0.2, 1), 1.3, 0.2) for s in (-1, 1)]
        for x, y, h, s in ((-2.2, 4.6, 1.8, 0.8), (2.2, 4.8, 2.0, -0.8), (-5.0, 3.8, 2.0, 0.9), (5.0, 4.0, 2.2, -0.9), (-2.6, -2.4, 1.5, 0.7), (4.0, -1.6, 1.6, -0.75)): dometree(k, x, y, h, s, VERD); 
    else:
        for x, y, h, s in ((-3.2, 3.6, 2.5, 1.1), (3.0, 4.0, 2.7, -1.1), (0, 5.8, 2.9, 1.1), (-4.4, 0.8, 1.9, 0.85), (4.4, 1.0, 2.0, -0.85), (1.2, 2.2, 1.6, 0.7)): dometree(k, x, y, h, s, VERD)
        [k.crystal((x, y, 0.4), (d, -0.2, 1), 1.6, 0.24) for x, y, d in ((-1.6, 3.0, -0.3), (-1.2, 3.1, 0.3), (2.2, 1.0, 0.4))]
    [k.bush(x, y, 0.42) for x, y in ((-2.0, -0.8), (2.6, -0.6), (-3.6, -1.6), (3.4, 2.4))]; k.path([(0, -4.0), (0.2, -1.4), (-0.2, 0.2)], 1.3); k.group(m, loc=(0, 0, 0.34))
    # (The arms: three, jointed, each to a round lens of light.)
    for a in ((205, 335, 90) if not storm else (150, 30, 215, 325)):
        t = math.radians(a); c, s = math.cos(t), math.sin(t); L = lambda q, z: (c * q, C[1] + s * q, z); H = 6.6 if not storm else 5.2; pts = [L(R * 1.02, 0), L(R * 1.12, H * 0.35), L(R * 0.95, H * 0.72), L(R * 0.62, H)]; q = spline(pts, 4); k.tube(q, [0.3 - 0.01 * i for i in range(len(q))], ETHM, n=6); [k.tube([q[i], q[i + 1]], 0.38, FORGED, n=7) for i in (1, 4, 7, 10)]
        e = q[-1]; d = (Vector((0, C[1], H * 0.4)) - e).normalized(); up = d.cross(Vector((0, 0, 1))).normalized(); v = up.cross(d); k.tube([e + d * 0.35 + (up * math.cos(w) + v * math.sin(w)) * 0.75 for w in (i / 14 * math.tau for i in range(15))], 0.2, ETHM, n=6, cap=False); k.ball(0.62, e + d * 0.35, scale=(1, 1, 1), paint=ARCANE, sub=2); k.cyl(0.62, 0.5, 0.5, L(R * 1.02, 0), n=8, paint=ETHM)
    # (What's seen of the dome: its ribs of light.)
    if not storm:
        for a in range(0, 180, 30): t = math.radians(a + 15); k.tube([(math.cos(t) * R * 0.93 * math.cos(p), C[1] + math.sin(t) * R * 0.93 * math.cos(p), 0.4 + 5.6 * math.sin(p)) for p in (i / 16 * math.pi for i in range(17))], 0.055, BUBBLE, n=4)
        for z in (1.6, 3.6, 5.0): q = R * 0.93 * math.sqrt(1 - ((z) / 5.6) ** 2); k.tube([(math.cos(p) * q, C[1] + math.sin(p) * q, 0.4 + z) for p in (i / 28 * math.tau for i in range(29))], 0.055, BUBBLE, n=4, cap=False)
    F = C[1] - R - 0.2
    for s in (-1, 1): k.tube([(s * 1.9, F - 0.5, 0), (s * 1.5, F, 1.8), (s * 0.7, F + 0.2, 3.0), (0, F + 0.2, 3.3)], [0.26, 0.24, 0.2, 0.17], ETHM, n=6); k.tube([(s * 1.2, F - 0.9, 0), (s * 1.0, F - 0.1, 1.6), (s * 0.3, F, 2.3)], [0.2, 0.18, 0.14], ETHM, n=6); k.tube([(s * 1.5, F, 1.8), (s * 0.3, F, 1.6)], 0.12, ETHM, n=5)
    k.prism([(0, 1.3), (0.45, 1.9), (0.3, 2.6), (0, 2.9), (-0.3, 2.6), (-0.45, 1.9)], F - 0.1, F + 0.1, REDGEM); k.path([(0, F - 2.4), (0, F - 0.4)], 1.6); return k

def ethcamp():
    """The ethereals' landings (Aeris, Bash'ir): a tunnel of jointed metal hoops with violet light run through it, lamps on bowed rods,
    caged crates of light."""
    k = Legion('lm_ethereal_landing', 224)
    for i in range(6): k.ethframe(0.2 * math.sin(i), -1.6 + 1.25 * i, 1.9 + (0.45 if i == 5 else 0), 4 * math.sin(i * 2))
    k.tube(spline([(0.0, -2.2, 0.25), (0.35, 0, 0.5), (-0.3, 2.4, 0.4), (0.2, 4.8, 0.5)], 4), 0.09, ARCANE, n=5); k.tube(spline([(0.2, -2.0, 0.6), (-0.4, 0.4, 0.3), (0.35, 2.6, 0.7), (0, 4.8, 0.4)], 4), 0.06, ARC2, n=4); k.runering(0, 1.6, 0.9, ARCANE, 6)
    k.ethframe(-5.0, 3.4, 1.5, 34); k.ethframe(5.0, 3.2, 1.5, -34); [k.ball(0.42, (x, 3.3, 1.5), paint=ARCANE, sub=2) for x in (-5.0, 5.0)]
    for x, y, s, t, z in ((-3.9, -1.0, 0.95, 10, 0), (-4.9, -0.7, 0.95, -6, 0), (-4.4, -0.85, 0.85, 14, 0.95), (4.0, -1.2, 0.95, -12, 0), (4.9, -0.4, 0.8, 24, 0), (3.6, -3.2, 0.75, 30, 0), (-2.8, -3.4, 0.75, -20, 0)): k.ethcrate(x, y, s, t, z)
    k.ethlamp(-2.8, -1.8, 2.9, -1); k.ethlamp(2.9, -2.2, 2.9, 1); k.ethlamp(-6.2, 1.4, 2.6, 1); k.ethlamp(6.2, 1.2, 2.6, -1); m = k.mark(); k.lathe([(0.02, 0), (0.4, 0.5), (0.02, 1.0)], (0, 0, 0), 6, ARC2); k.group(m, loc=(0, 4.6, 5.0)); return k

def goblintown():
    """Area 52: thick pink-grey plastered walls, their round towers capped in coiled copper, a gate of blue steel plates leaned together
    under lamps, blue domes and a rocket within."""
    k = Legion('lm_area_fifty', 225); C = (0, 2.4); R = 6.4; V = [(math.radians(a)) for a in (-68, -22, 24, 68, 112, 156, 202, 248)]; P0 = [(math.cos(a) * R, C[1] + math.sin(a) * R * 0.88) for a in V]
    for i, (p, q) in enumerate(zip(P0, P0[1:])):
        d = Vector((q[0] - p[0], q[1] - p[1], 0)); L = d.length; m = k.mark(); k.box((L, 0.9, 2.3), (0, 0, 0), paint=GOBWALL, taper=1.0); k.box((L, 1.15, 0.45), (0, 0, 0), paint=GOBWALL); k.box((L, 0.66, 0.24), (0, 0, 2.25), paint=GOBWALL); [k.box((0.05, 0.96, k.r.uniform(0.6, 1.1)), (k.r.uniform(-L / 2, L / 2) * 0.8, 0, k.r.uniform(0.4, 1.1)), rot=(0, k.r.uniform(-25, 25), 0), paint=P('#6e5c68', None)) for _ in range(2)]; k.group(m, rot=(0, 0, math.degrees(math.atan2(d.y, d.x)))); k.group(m, loc=((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, 0))
    for x, y in P0: k.lathe([(0.95, 0), (0.8, 0.5), (0.72, 2.9), (0.8, 3.0)], (x, y, 0), 10, GOBWALL); [k.ring(q, 2.95 + 0.2 * j, 0.22, (x, y), n=12, paint=COPPER) for j, q in enumerate((0.72, 0.6, 0.42))]; k.cyl(0.24, 0.05, 0.4, (x, y, 3.55), n=6, paint=GOBORANGE)
    F = P0[0][1] + 0.1
    for s in (-1, 1):
        k.fin([(s * 2.1, F, -0.1), (s * 1.6, F, 1.7), (s * 0.5, F, 3.4), (s * 0.1, F, 3.9)], [1.3, 1.25, 1.0, 0.7], [0.7, 0.7, 0.6, 0.5], GOBDOME); k.fin([(s * 2.1, F - 0.4, 0.2), (s * 1.62, F - 0.4, 1.7), (s * 0.56, F - 0.36, 3.3)], [0.4, 0.4, 0.3], [0.16] * 3, GOBORANGE); [k.ball(0.13, p, paint=COPPER, sub=1) for p in ((s * 1.5, F - 0.42, 0.5), (s * 2.5, F - 0.42, 0.7), (s * 1.0, F - 0.4, 2.0), (s * 1.75, F - 0.4, 2.3))]; k.cyl(0.18, 0.3, 0.35, (s * 1.3, F - 0.7, 2.5), rot=(120, 0, 0), n=8, paint=IRON); k.ball(0.24, (s * 1.3, F - 0.95, 2.3), paint=LIGHTY, sub=1)
    k.fin([(-1.3, F - 0.2, 2.2), (0, F - 0.35, 1.9), (1.3, F - 0.2, 2.2)], [0.7] * 3, [0.08] * 3, REDCLOTH, side=(0, 0, 1))
    for x, y, r in ((-2.8, 3.8, 1.7), (3.0, 4.2, 1.5)): k.cyl(r, r * 0.96, 0.7, (x, y, 0), n=14, paint=GOBWALL); k.lathe([(r * 1.16, 0.65), (r * 1.1, 0.9), (r * 0.9, 1.3), (r * 0.5, 1.7), (r * 0.14, 1.85)], (x, y, 0), 16, GOBDOME); k.ring(r * 0.32, 1.76, 0.2, (x, y), n=10, paint=COPPER); [k.tube([(x + math.cos(a) * r * 1.12, y + math.sin(a) * r * 1.12, 0.9), (x + math.cos(a) * r * 0.92, y + math.sin(a) * r * 0.92, 1.34), (x + math.cos(a) * r * 0.4, y + math.sin(a) * r * 0.4, 1.8)], 0.06, IRON, n=4) for a in (i / 6 * math.tau for i in range(6))]; k.ball(0.2, (x, y - r * 1.02, 0.6), paint=LIGHTY, sub=1)
    # (The rocket, on its fins; stalls under bright cloth.)
    k.lathe([(0.55, 0.9), (0.8, 1.6), (0.85, 3.6), (0.6, 4.8), (0.02, 6.0)], (0.2, 5.2, 0), 12, GOBDOME); [k.ring(q, z, 0.2, (0.2, 5.2), n=12, paint=GOBORANGE) for q, z in ((0.84, 1.7), (0.86, 3.5))]; [k.fin([(0.2 + c * 0.7, 5.2 + s * 0.7, 2.2), (0.2 + c * 1.3, 5.2 + s * 1.3, 1.2), (0.2 + c * 1.4, 5.2 + s * 1.4, 0)], [0.2, 0.26, 0.2], [0.7, 0.6, 0.4], GOBORANGE, side=(-s, c, 0)) for c, s in ((math.cos(a), math.sin(a)) for a in (i / 3 * math.tau - 1.57 for i in range(3)))]; k.ball(0.26, (0.2, 4.42, 3.0), scale=(1, 0.5, 1), paint=LIGHTY, sub=1)
    for x, y, p, t in ((-1.6, 0.6, P('#a08a2c', '#c0a83c'), 14), (1.6, 0.2, P('#34588a', '#4a74a8'), -12), (3.6, 1.4, REDCLOTH, -30)): m = k.mark(); k.fin([(-0.8, 0, 1.4), (0, 0, 1.6), (0.8, 0, 1.4)], [1.2] * 3, [0.07] * 3, p, side=(0, 1, -0.2)); [k.cyl(0.06, 0.06, 1.4, (a * 0.75, b * 0.5, 0), n=5, paint=TIMBER) for a in (-1, 1) for b in (-1, 1)]; k.box((1.3, 0.6, 0.6), (0, 0, 0), paint=GOBWOOD); k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    k.crate(3.6, -5.0, 0.7, 16); k.barrel(4.4, -4.6, 0.36); k.cart(-3.8, -5.0, 60); return k

def gyrobridge():
    """The Gyro-Plank Bridge: two orange-planked spans thrust out from rock on hulls of blue slate and copper gear, a sprung mat of steel
    between them, lamps standing up out of it."""
    k = Legion('lm_gyro_span', 226); T = 0.32
    for s in (-1, 1):
        k.crag(s * 8.2, 1.4, 2.0, 2.2, NETHER); k.crag(s * 8.8, -1.4, 1.6, 1.6, NETHER)
        for i in range(12): k.box((0.44, 2.5, 0.16), (s * (1.9 + 0.45 * i), 0, 1.5 - 0.02 * i), rot=(0, 0, k.r.uniform(-1.5, 1.5)), paint=GOBORANGE if i % 3 else GOBWOOD)
        for y in (-1.15, 1.15): k.box((5.6, 0.24, 0.34), (s * 4.5, y, 1.24), paint=GOBDOME); k.fin([(s * 7.4, y, 0.9), (s * 5.4, y, 0.35), (s * 3.2, y, 1.1)], [1.0, 0.9, 0.2], [0.3] * 3, GOBWOOD, side=(0, 0, 1)); [(k.cyl(0.16, 0.13, 1.0, (s * x, y, 1.4), n=7, paint=IRON), k.ball(0.2, (s * x, y, 2.45), paint=COPPER, sub=1)) for x in (2.0, 4.6, 7.0)]; k.tube([(s * 2.0, y, 2.2), (s * 3.3, y, 1.95), (s * 4.6, y, 2.2), (s * 5.8, y, 1.95), (s * 7.0, y, 2.2)], 0.06, ROPE, n=4)
        for j in range(3): k.fin([(s * 7.2, -1.3 + 0.1 * j, 0.7 - 0.3 * j), (s * 6.0, -1.32 + 0.1 * j, 0.1 - 0.05 * j), (s * 4.6, -1.3 + 0.1 * j, 0.6 - 0.2 * j)], [0.5, 0.5, 0.2], [0.1] * 3, GOBDOME, side=(0, 0, 1))
        m = k.mark(); k.cyl(0.8, 0.8, 0.3, (0, 0, 0), n=14, paint=COPPER); [k.box((0.3, 0.26, 0.28), (math.cos(a) * 0.86, math.sin(a) * 0.86, 0), rot=(0, 0, math.degrees(a)), paint=COPPER) for a in (i / 9 * math.tau for i in range(9))]; k.cyl(0.3, 0.3, 0.42, (0, 0, 0), n=8, paint=IRON); k.group(m, rot=(90, 0, 0)); k.group(m, loc=(s * 5.4, -1.36, 0.85)); m = k.mark(); k.cyl(0.24, 0.24, 1.6, (0, 0, 0), n=8, paint=COPPER); k.group(m, rot=(0, 90, 0)); k.group(m, loc=(s * 3.8 - 0.8, -1.5, 0.5))
    for i in range(9): x = -1.7 + 0.425 * i; k.box((0.36, 2.2, 0.1), (x, 0, 1.42 - 0.3 * math.cos(x / 1.8 * 1.3)), paint=IRON if i % 2 else GOBDOME)
    for y in (-1.1, 1.1): k.tube([(-2.0, y, 2.2), (-1.0, y, 1.75), (0, y, 1.62), (1.0, y, 1.75), (2.0, y, 2.2)], 0.07, ROPE, n=4); k.tube([(-2.0, y, 1.3), (-1.0, y * 1.02, 0.5), (0, y, 0.2), (1.0, y * 1.02, 0.5), (2.0, y, 1.3)], 0.05, IRON, n=4)
    for x in (-5.6, -2.8, 2.8, 5.6): k.lathe([(0.2, 1.55), (0.12, 1.7), (0.34, 2.0)], (x, 0.95, 0), 8, IRON); k.ball(0.27, (x, 0.95, 2.06), paint=LIGHTY, sub=1)
    k.flowpool(0, 0, 2.2, 2.0, 1, VOIDB, NETHER) ; [k.floater(x, y, z, r, NETHER) for x, y, z, r in ((-2.6, 3.4, 2.6, 0.7), (1.4, 4.0, 3.6, 0.55), (3.4, 3.2, 1.5, 0.45), (-0.8, -3.0, 0.9, 0.5))]; k.crate(-7.4, -0.2, 0.7, 12); k.barrel(7.6, 0.3, 0.4); return k

def kirinvar():
    """Kirin'Var: the mages' tower still whole, pale brick on a red-stained foot, a wide timbered head under a slate-violet hood, and
    round it the town burst into rubble, bits of it hanging in the air."""
    k = Legion('lm_kirinvar_tower', 227, KIRIN); st = k.st; X, Y = -2.4, 3.4; m = k.mark()
    k.drum(2.3, 2.0, 0, 1.1, 2, n=12, paints=[P('#6e3a3a', '#845048', 0.7, 0.35), st.tones[1]]); k.drum(1.9, 1.7, 1.1, 4.0, 4, n=12); k.ring(2.0, 1.0, 0.22, n=18); k.lathe([(1.7, 3.9), (2.3, 4.6), (2.35, 4.8)], (0, 0, 0), 8, TIMBER_D, turn=0.5); k.lathe([(2.2, 4.8), (2.3, 6.4)], (0, 0, 0), 8, P('#8e86a0', '#a69eb6', 0.8, 0.15), turn=0.5)
    for i in range(8): a = (i + 0.5) / 8 * math.tau; c, s = math.cos(a), math.sin(a); k.tube([(c * 2.24, s * 2.24, 4.75), (c * 2.36, s * 2.36, 6.45)], 0.13, TIMBER_D, n=4); q = k.mark(); k.box((0.8, 0.12, 0.8), (0, -2.12, 5.2), paint=TIMBER_D); k.box((0.6, 0.2, 0.6), (0, -2.12, 5.3), paint=PANE if i % 2 else VOID); k.group(q, rot=(0, 0, i * 45))
    k.ring(2.42, 6.35, 0.2, n=8, paint=TIMBER_D); k.hip(4.7, 4.7, 6.5, 2.7, KROOF, rows=6, tip=0.02, over=0.35, curve=0.25, n=8); k.round_door(-1.95, 0.9, 1.7); k.steps(-2.1, 3, 1.3); k.group(m, loc=(X, Y, 0))
    def ruin(x, y, w, h, t): m = k.mark(); k.wall((-w / 2, 0), (w / 2, 0), 0, h * 0.5, 2, 5, thick=0.5); k.wall((-w / 2, 0), (-w * 0.05, 0), h * 0.5, h, 2, 3, thick=0.5); k.wall((-w / 2, 0), (-w / 2, 1.8), 0, h * 0.72, 3, 3, thick=0.5); k.tube([(-w / 2, 0, h), (w * 0.45, -0.3, h * 0.42)], 0.13, TIMBER_D, n=5); k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    ruin(3.6, 3.8, 3.2, 2.4, -10); ruin(5.4, 0.2, 2.6, 1.8, 40); ruin(-5.8, -0.6, 2.4, 1.6, -34); [k.box((s, s * 0.7, s * 0.6), (x, y, -0.05), rot=(k.r.uniform(-20, 20), k.r.uniform(-20, 20), x * 50), paint=st.tones[int(abs(x * 2)) % 3]) for x, y, s in ((2.4, 1.2, 0.7), (3.4, 0.6, 0.5), (0.8, 0.6, 0.45), (-4.2, -2.2, 0.6), (4.2, -2.2, 0.55), (1.8, 5.4, 0.8))]
    for x, y, z, s in ((3.8, 3.0, 3.9, 0.9), (5.0, 2.0, 3.0, 0.6), (2.8, 2.2, 3.1, 0.5), (4.4, 4.2, 5.2, 0.55)): m = k.mark(); k.box((s * 1.6, s * 0.6, s), (0, 0, 0), paint=st.tones[int(s * 10) % 3]); k.box((s * 1.7, s * 0.7, s * 0.2), (0, 0, s), paint=st.trim); k.group(m, rot=(18, 24, x * 30)); k.group(m, loc=(x, y, z))
    k.fence([(-1.0, -3.6), (-3.2, -3.4)]); k.fence([(1.2, -3.6), (3.4, -3.2)]); k.lathe([(0.7, 0), (0.6, 0.3), (0.24, 0.5), (0.2, 1.3), (0.4, 1.5)], (0.2, -1.8, 0), 8, st.trim); k.ball(0.32, (0.2, -1.8, 1.75), paint=ARCANE, sub=2); k.flowpool(4.2, 2.0, 1.2, 0.8, 2, ARCANE, NETHER); return k

def minetent():
    """Trelleum Mine: a mouth in the violet rock shored with dark timber under one great crimson canopy, hemmed in gold, slung on gilt
    poles."""
    k = Legion('lm_nether_mine', 228)
    for x, y, r, h in ((-4.4, 4.0, 2.4, 5.0), (0.2, 6.0, 3.2, 6.4), (4.8, 4.2, 2.5, 5.4), (-6.8, 1.6, 1.6, 2.8), (7.0, 1.8, 1.6, 3.0)): k.crag(x, y, r, h, NETHER)
    k.prism([(-1.7, 0), (1.7, 0), (1.6, 2.4), (0, 3.0), (-1.6, 2.4)], 2.3, 4.6, VOID); [k.box((0.5, 0.6, 2.7), (s * 1.7, 2.1, 0), paint=TIMBER_D) for s in (-1, 1)]; k.box((4.4, 0.7, 0.5), (0, 2.1, 2.6), paint=TIMBER_D); [k.box((0.3, 2.4, 0.34), (s * 0.9, 1.2, 0), paint=TIMBER_D) for s in (-1, 1)]; k.cyl(3.1, 2.9, 0.08, (0, 0.2, 0), n=18, paint=Paint('#6e5a68', top='#8a7484', dark=0.85, blotch=0.4))
    # (The canopy: cloth over a ridge of rope, bellied between the poles, its hem of gold in points.)
    NX, NY = 8, 6; f = lambda i, j: Vector((-3.6 + 7.2 * i / NX, -1.9 + 4.0 * j / NY, 2.65 + 1.5 * math.sin(j / NY * math.pi * 0.72 + 0.25) * (0.75 + 0.25 * math.cos(i / NX * math.tau * 2)) - 0.42 * math.sin(i / NX * math.tau) ** 2 * (1 - j / NY) - (0.22 if j == 0 and i % 2 else 0)))
    v = [f(i, j) for j in range(NY + 1) for i in range(NX + 1)]; M = NX + 1; N = len(v); g = [[j * M + i, j * M + i + 1, j * M + M + i + 1, j * M + M + i] for j in range(NY) for i in range(NX)]; rim = [i for i in range(M)] + [j * M + NX for j in range(1, NY + 1)] + [NY * M + i for i in range(NX - 1, -1, -1)] + [j * M for j in range(NY - 1, 0, -1)]
    k.mesh([p + Vector((0, 0, 0.12)) for p in v] + v, g + [[N + q for q in reversed(h)] for h in g] + [[a, b, N + b, N + a] for a, b in zip(rim, rim[1:] + rim[:1])], REDCANOPY); k.tube([f(i, 0) for i in range(NX + 1)], 0.13, GILT, n=5); [k.tube([f(i, j) for j in range(NY + 1)], 0.12, GILT, n=5) for i in (0, NX)]
    for x, y, h in ((-3.5, -1.9, 2.75), (3.5, -1.9, 2.75), (0, -2.0, 2.7), (-3.6, 1.4, 3.6), (3.6, 1.4, 3.6)): k.cyl(0.19, 0.16, h, (x, y, 0), n=8, paint=GILT); [k.ring(0.23, z, 0.14, (x, y), n=8, paint=BRONZE) for z in (0.3, h * 0.5, h - 0.25)]
    k.fin([(1.4, -1.7, 2.7), (1.7, -1.75, 1.9), (2.6, -1.8, 1.6)], [1.4, 1.1, 0.4], [0.08] * 3, REDCANOPY); k.crate(-2.5, -0.4, 0.7, 14); k.cluster(2.4, -0.2, 0, 0.9, ARCANE, 5); k.cluster(-5.2, -1.2, 0, 1.1, ARCANE, 5); k.cart(5.2, -1.2, -24, lambda k: [k.ball(0.34, (a, b, 0.95), paint=ARCANE, sub=1) for a, b in ((-0.2, -0.4), (0.25, 0), (-0.1, 0.45))]); k.torch(-4.4, -2.0, 1.6); return k

def ogrila(name='lm_ogrila', camp=True, seed=229):
    """Ogri'la: great shards of rainbowed crystal, green running to rose, burst up out of the rock, the wise ogres' dark tents among them,
    a runed slab, their hooped banners. The Crystal Spine has the shards alone."""
    k = Legion(name, seed); mix = lambda x, y, s, n=7, sp=0.62: (k.cluster(x, y, -0.1, s, APEX, n, sp), k.cluster(x + 0.15 * s, y - 0.12 * s, -0.1, s * 0.62, APEXP, 5, 0.95))
    for x, y, s in ((-4.6, 4.6, 5.0), (0.2, 6.4, 4.6), (5.0, 4.8, 5.4)) if camp else ((-3.6, 3.4, 5.6), (4.0, 3.8, 6.2), (0.4, 5.8, 4.4), (0.6, -1.4, 3.0), (-5.6, -1.4, 2.4), (5.8, -1.0, 2.6), (-2.4, -4.0, 1.4), (3.4, -4.2, 1.6)): mix(x, y, s)
    if camp:
        def tent(x, y, w, t): m = k.mark(); [k.tube([(a * w, b * w * 0.7, 0), (a * w * 0.92, b * w * 0.62, 2.2)], 0.13, POST, n=5) for a in (-1, 1) for b in (-1, 1)]; N = 6; g = lambda i, j: Vector((-w * 1.2 + 2.4 * w * i / N, -w * 0.95 + 1.9 * w * j / N, 2.1 + 0.85 * math.sin(i / N * math.pi) * math.sin(j / N * math.pi) + (-0.3 if (i in (0, N) or j in (0, N)) and (i + j) % 2 else 0))); v = [g(i, j) for j in range(N + 1) for i in range(N + 1)]; M = N + 1; Q = len(v); fs = [[j * M + i, j * M + i + 1, j * M + M + i + 1, j * M + M + i] for j in range(N) for i in range(N)]; rim = list(range(M)) + [j * M + N for j in range(1, N + 1)] + [N * M + i for i in range(N - 1, -1, -1)] + [j * M for j in range(N - 1, 0, -1)]; k.mesh([p + Vector((0, 0, 0.1)) for p in v] + v, fs + [[Q + q for q in reversed(h)] for h in fs] + [[a, b, Q + b, Q + a] for a, b in zip(rim, rim[1:] + rim[:1])], GREENT); k.pots([(-w * 0.5, 0.2, 0.34), (w * 0.4, 0.3, 0.3)]); k.box((w * 0.8, 0.6, 0.5), (0, 0.6, 0), paint=OLDWOOD); k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
        tent(-4.8, 0.6, 1.5, 18); tent(4.9, 0.8, 1.5, -18); tent(0.2, 3.6, 1.3, 0); k.box((2.4, 1.4, 0.22), (0, 0.2, 0), paint=GREYSTONE.trim); [k.box((0.5, 0.5, 0.05), (x, 0.2, 0.22), paint=INLAY) for x in (-0.75, 0, 0.75)]
        for s in (-1, 1): x = s * 2.2; k.cyl(0.1, 0.08, 2.4, (x, -3.0, 0), n=6, paint=POST); k.prism([(x - 0.6, 2.2), (x + 0.6, 2.2), (x + 0.5, 0.8), (x, 0.55), (x - 0.5, 0.8)], -3.12, -3.02, GREENT); k.tube([(x + math.cos(t) * 0.28, -3.16, 1.6 + math.sin(t) * 0.28) for t in (math.radians(-60 + 30 * i) for i in range(11))], 0.05, APEXP, n=4); k.torch(s * 3.4, -3.4, 1.9)
        k.crystal((-5.8, -2.8, 0), (0.3, 0, 1), 2.0, 0.24, APEX); k.crystal((5.6, -3.0, 0), (0.6, -0.1, 1), 2.2, 0.26, APEX); k.crystal((2.8, -4.4, 0), (0.05, 0, 1), 1.6, 0.18, APEXP)
    for x, y, h, r, a in ((-7.0, 2.4, 4.6, 0.6, 1.2), (7.2, 2.6, 5.0, 0.62, -1.3), (-2.4, 6.8, 5.4, 0.62, 0.6)): k.blade(x, y, h, r, (a, 0.1))
    if not camp: k.ball(0.62, (0.4, -3.4, 0.4), scale=(1, 1, 0.95), paint=APEXP, sub=1); k.ball(0.36, (-0.4, -4.0, 0.2), paint=APEXP, sub=1)
    return k

def redcrystal():
    """Fallen Sky Ridge: one huge shard of blood-red crystal driven slantwise into the ground among red crags, splinters round it."""
    k = Legion('lm_fallen_shard', 231); m = k.mark(); n = 7; k.lathe([(1.5, -0.6), (1.75, 1.2), (1.55, 3.4), (0.75, 5.8), (0.03, 7.6)], (0, 0, 0), n, REDCR, wob=lambda i, a, z: (a * (1 + 0.14 * math.sin(i * 2.3)), z + 0.25 * math.sin(i * 1.7) * (0 < z < 6))); k.group(m, rot=(6, -13, 0)); k.group(m, loc=(0.4, 1.8, 0))
    for x, y, s, a, b in ((-2.6, 0.4, 2.2, -0.6, -0.3), (2.9, 1.2, 2.6, 0.7, -0.1), (3.6, 0.6, 1.6, 0.9, -0.4), (-1.2, -1.8, 1.2, -0.3, -0.5), (-5.0, -1.4, 1.5, -0.4, 0), (1.8, -2.6, 1.3, 0.5, -0.3), (4.6, -2.2, 0.9, 0.2, 0)): k.crystal((x, y, -0.15), (a, b, 1), s, s * 0.2, REDCR)
    for x, y, r, h in ((-4.4, 4.2, 1.9, 3.4), (4.8, 4.4, 2.0, 3.8), (0.6, 5.6, 2.0, 2.8), (-6.2, 1.8, 1.2, 1.7), (6.4, 1.8, 1.2, 1.9)): k.crag(x, y, r, h, HFROCK)
    [k.rock(r, (x, y, 0), paint=HFROCK, sub=2) for x, y, r in ((-1.8, 1.0, 0.7), (2.0, 0.2, 0.7), (0.4, -0.4, 0.6), (-3.4, -3.0, 0.5))]; return k

def oshugun():
    """Oshu'gun: the naaru's ship as the orcs know it, a mountain of pale cut crystal, facet on facet, footed in red-brown rock, a dark
    way in at its base."""
    k = Legion('lm_oshugun_peak', 232); n = 9; r = k.r; rows = ((6.6, 0.4), (6.3, 2.2), (5.2, 5.0), (3.4, 7.8), (1.3, 9.6), (0.1, 10.2)); v = []
    for l, (q, z) in enumerate(rows): v += [(math.cos((i + 0.5 * (l % 2)) / n * math.tau) * q * r.uniform(0.92, 1.08), 2.8 + math.sin((i + 0.5 * (l % 2)) / n * math.tau) * q * 0.86 * r.uniform(0.94, 1.06), z + r.uniform(-0.25, 0.25)) for i in range(n)]
    f = [list(range(n))[::-1], list(range(5 * n, 6 * n))]
    for l in range(5):
        for i in range(n): a, b, c, d = l * n + i, l * n + (i + 1) % n, l * n + n + i, l * n + n + (i + 1) % n; f += [[a, b, c], [b, d, c]] if l % 2 == 0 else [[a, d, c], [a, b, d]]
    k.mesh(v, f, OSHU)
    for i in range(20): a = i / 20 * math.tau; q = r.uniform(0.7, 1.2); k.rock(q, (math.cos(a) * 6.5, 2.8 + math.sin(a) * 5.6, 0), scale=(1.2, 1, 0.9), paint=OSHUF if i % 3 else OSHU, sub=1) if not (abs(math.cos(a)) < 0.3 and math.sin(a) < 0) else None
    k.prism([(-1.1, 0), (1.1, 0), (1.0, 1.6), (0.1, 2.5), (-0.9, 1.7)], -3.4, -1.0, VOID); [k.crystal((s * 1.5, -3.2, -0.1), (s * 0.12 - s * 0.3, 0, 1), 2.6, 0.45, OSHU) for s in (-1, 1)]
    for x, y, s in ((-4.6, -4.4, 1.5), (5.0, -4.2, 1.1), (3.2, -5.4, 0.7)): k.crystal((x, y, -0.2), (0.1, 0, 1), s * 1.5, s * 0.72, OSHU); [k.crystal((x + math.cos(a) * s * 0.55, y + math.sin(a) * s * 0.55, -0.1), (math.cos(a) * 0.6, math.sin(a) * 0.6, 1), s * 0.8, s * 0.36, OSHU) for a in (0.3, 1.8, 3.4, 4.9)]
    k.path([(0, -6.8), (0, -4.6), (0, -3.2)], 1.8); return k

def ancestors():
    """The Ancestral Grounds: tall dark standing stones, slant-topped, each scored with one long curling groove, low mounds, small biers
    of sticks with their offerings."""
    k = Legion('lm_ancestor_stones', 233)
    def stone(x, y, h, w, t):
        m = k.mark(); k.prism([(-w * 0.62, -0.3), (w * 0.62, -0.3), (w * 0.5, h * 0.55), (w * 0.34, h * 0.97), (-w * 0.05, h), (-w * 0.4, h * 0.66)], -w * 0.3, w * 0.3, DARKST); k.tube(spline([(-w * 0.3, -w * 0.31, h * 0.2), (w * 0.28, -w * 0.32, h * 0.34), (w * 0.1, -w * 0.32, h * 0.6), (w * 0.2, -w * 0.31, h * 0.86)], 4), 0.06, INK, n=4); k.tube(spline([(-w * 0.45, -w * 0.31, h * 0.42), (0, -w * 0.32, h * 0.52), (-w * 0.12, -w * 0.32, h * 0.76)], 4), 0.05, INK, n=4); k.group(m, rot=(k.r.uniform(-3, 3), k.r.uniform(-4, 4), t)); k.group(m, loc=(x, y, 0)); k.ball(w * 0.95, (x, y, -0.1), scale=(1.4, 1.2, 0.3), paint=TURF, sub=2)
    for a in ((-3.6, 0.8, 4.0, 1.7, 14), (2.6, 1.6, 4.6, 1.7, -10), (5.6, 3.6, 3.4, 1.4, -24), (-1.0, 5.0, 3.0, 1.2, 4), (-5.4, 4.4, 2.8, 1.2, 28), (2.2, 5.8, 2.6, 1.0, -16)): stone(*a)
    def bier(x, y, t): m = k.mark(); [k.tube([(a * 0.42, b * 0.3, 0), (a * 0.36, b * 0.26, 1.15)], 0.06, TWIG, n=4) for a in (-1, 1) for b in (-1, 1)]; [k.tube([(-0.52, q * 0.27, 1.05), (0.52, q * 0.27, 1.05)], 0.055, TWIG, n=4) for q in (-1, 1)]; k.lathe([(0.2, 0.35), (0.3, 0.55), (0.22, 0.7)], (0, 0, 0), 8, IRON); k.tube([(0, 0, 0.7), (0, 0, 1.05)], 0.03, TWIG, n=4); k.ball(0.13, (0, 0, 0.72), paint=PURPLE, sub=1); k.group(m, rot=(0, 0, t)); k.group(m, loc=(x, y, 0))
    for x, y, t in ((-5.0, -1.2, 20), (-4.0, -1.9, -10), (-2.9, -2.4, 30), (4.6, 0.0, -20), (5.6, -0.8, 10), (0.4, -0.2, 0), (1.0, 4.2, 15)): bier(x, y, t)
    k.path([(0, -5.2), (0.2, -2.4), (-0.6, 1.0), (0.4, 3.6)], 1.7); [k.ball(r, (x, y, -0.1), scale=(1.5, 1.1, 0.34), paint=TURF, sub=2) for x, y, r in ((3.4, -2.8, 1.1), (-5.8, 1.6, 1.0))]; [k.torch(s * 1.6, -3.4, 1.3) for s in (-1, 1)]; return k

def elements():
    """The Throne of the Elements: a rock of white cut stone out of the water, tall slabs crowned with trees, a blue-lit cleft between two
    of them hung with banded tusks, stones floating with trees on them, and a stone for each element before it."""
    k = Legion('lm_element_rock', 234); W = Paint('#7c8880', top='#aab4a8', dark=0.55, blotch=0.35, var='#6c7a72')
    k.flowpool(0, 1.6, 8.2, 6.0, 2, Paint('#3c7c90', top='#4c90a0', dark=1.0, blotch=0.15), W)
    for x, y, r, h in ((0, 5.0, 3.2, 5.6), (-3.4, 4.2, 2.3, 4.0), (3.6, 4.4, 2.3, 4.2), (0.2, 5.8, 1.6, 8.6)): k.crag(x, y, r, h, W)
    for s, h in ((-1, 5.0), (1, 5.4)): k.fin([(s * 1.7, 1.6, -0.2), (s * 1.75, 1.7, h * 0.5), (s * 1.5, 1.9, h)], [1.9, 1.8, 1.3], [1.3, 1.2, 0.9], W); [k.tube(spline([(s * 1.3, 0.8, z), (s * 0.7, 0.3, z - 0.3), (s * 0.2, 0.5, z + 0.5)], 3), [0.2, 0.2, 0.18, 0.15, 0.11, 0.07, 0.01], TUSK, n=6) for z in (2.0, 3.4)]; [k.ball(0.24, (s * 1.3, 0.85, z), paint=RAGRED, sub=1) for z in (2.0, 3.4)]
    k.prism([(-0.9, 0), (0.9, 0), (0.8, 3.0), (0, 4.0), (-0.8, 3.0)], 1.9, 2.2, VOID); k.fin([(0, 1.7, 0.1), (0.15, 1.75, 1.6), (-0.1, 1.8, 3.2)], [0.8, 0.5, 0.1], [0.08] * 3, BLUEFIRE)
    dt = lambda x, y, z, s: (lambda m: (dometree(k, 0, 0, 1.2, s, LEAFN), k.group(m, loc=(x, y, z))))(k.mark())
    for x, y, z, s in ((-3.4, 4.6, 3.8, 1.0), (3.6, 4.8, 4.0, -1.0), (0.6, 6.2, 8.2, 0.9)): dt(x, y, z, s)
    for x, y, z, r in ((-5.6, 3.2, 5.0, 0.9), (5.4, 3.4, 5.8, 0.95)): k.floater(x, y, z, r, W, 2.0); dt(x, y, z + 0.1, 0.7)
    # (Fire, water, earth and air, each on its own stone.)
    for x, y, p, c in ((-4.2, -2.4, FIRE, FIRE_Y), (-1.5, -3.6, BLUEFIRE, BLUEF2), (1.5, -3.6, None, None), (4.2, -2.4, BLUEF2, BLUEF2)):
        k.lathe([(1.0, -0.1), (0.8, 0.5), (0.74, 0.7)], (x, y, 0), 9, W); k.prism([(x - 0.5, 0.6), (x + 0.5, 0.6), (x + 0.36, 2.1), (x - 0.1, 2.5), (x - 0.42, 1.9)], y + 0.3, y + 0.65, DARKST)
        if p: k.cyl(0.34, 0, 1.15, (x, y - 0.1, 0.7), n=7, paint=p); k.cyl(0.17, 0, 0.7, (x, y - 0.32, 0.7), n=6, paint=c)
        else: k.rock(0.5, (x, y - 0.1, 0.7), paint=OSHUF, sub=1)
    return k

def shatterpoint():
    """Shatter Point: a keep on a red crag, its floor and stair whole, its walls broken off, and over it, in the air, the head of its
    tower with the battlements still on; veined pale spires of rock."""
    k = Legion('lm_shatter_keep', 235, SHATST); st = k.st; k.crag(0, 3.6, 4.6, 1.3, HFROCK)
    k.box((6.4, 5.4, 0.9), (0, 2.2, 0), paint=st.foot); k.box((6.0, 5.0, 0.06), (0, 2.2, 0.9), paint=st.tones[0]); [k.box((0.94, 0.94, 0.05), (-2.4 + 0.97 * i, 0.3 + 0.97 * j, 0.94), rot=(0, 0, k.r.uniform(-2, 2)), paint=st.tones[(i * 2 + j) % 3]) for i in range(6) for j in range(5)]
    m = k.mark(); k.drum(2.1, 1.9, 0, 3.0, 4, n=11); k.drum(1.9, 1.8, 3.0, 3.8, 1, n=11, arc=(40, 200), core=False); k.cyl(1.7, 1.7, 0.1, (0, 0, 3.0), n=12, paint=VOID); k.round_door(-2.0, 0.9, 1.6); k.group(m, loc=(0.6, 4.0, 0.9)); m = k.mark(); k.wall((-3.0, 4.6), (-3.0, 0.4), 0, 1.7, 2, 6, thick=0.5, top=st.trim); k.wall((3.0, 0.6), (3.0, 4.6), 0, 1.4, 2, 6, thick=0.5); [k.box((0.55, 0.55, 0.5), (-3.0, y, 1.8), paint=st.trim) for y in (0.8, 1.9, 3.0)]; k.group(m, loc=(0, 0, 0.9)); k.stair(0, -0.5, 2.8, 4, 0.22, 0.36)
    # (The head of the tower, hanging, torn along its foot, tipped a little.)
    m = k.mark(); k.drum(1.85, 1.95, 0, 1.4, 2, n=11); [k.box((0.6, 0.6, k.r.uniform(0.3, 0.9)), (math.cos(a) * 1.75, math.sin(a) * 1.75, -k.r.uniform(0.3, 0.8)), rot=(0, 0, math.degrees(a)), paint=st.tones[i % 3]) for i, a in enumerate(j / 9 * math.tau for j in range(9))]; k.ring(2.15, 1.35, 0.26, n=16); k.merlons(2.0, 1.6, 8, h=0.95, skip=(2,)); k.group(m, rot=(7, -8, 14)); k.group(m, loc=(0.4, 4.0, 6.4))
    for x, y, z, s in ((-1.8, 4.6, 5.4, 0.6), (2.6, 3.4, 5.6, 0.5), (2.2, 5.0, 8.8, 0.7), (-1.6, 3.4, 8.6, 0.45), (0.8, 2.6, 5.4, 0.4)): m = k.mark(); k.box((s * 1.5, s, s * 0.8), (0, 0, 0), paint=st.tones[int(s * 10) % 3]); k.group(m, rot=(k.r.uniform(-40, 40), k.r.uniform(-40, 40), 30)); k.group(m, loc=(x, y, z))
    for x, y, h, r, l in ((4.9, 0.6, 5.0, 0.95, -0.7), (5.2, -1.4, 2.0, 0.55, -0.2), (-5.0, 2.4, 3.2, 0.7, 0.4), (-5.4, -0.8, 1.5, 0.4, 0.1)): k.fin([(x, y, -0.2), (x + l * 0.2, y, h * 0.4), (x + l, y, h)], [r * 2, r * 1.9, 0.1], [r * 1.7, r * 1.5, 0.1], PALEROCK, sharp=True); k.tube([(x - r * 0.3, y - r * 0.78, 0), (x + r * 0.1 + l * 0.2, y - r * 0.72, h * 0.4), (x + l * 0.6, y - r * 0.36, h * 0.74)], 0.06, RAGRED, n=4)
    k.crate(-3.4, -2.4, 0.7, 14); k.crate(-4.2, -2.0, 0.6, -20); k.barrel(3.4, -2.6, 0.36); m = k.mark(); k.prism([(-1.0, 0), (1.0, 0), (0, 1.1)], -0.9, 0.9, P('#28449a', '#3a5cc0', 0.75, 0.2)); k.group(m, rot=(0, 0, 60)); k.group(m, loc=(-5.0, -2.8, 0)); return k

def voidrift():
    """The Void Ridge: a black hole hung in the air over a cracked shelf of red rock, blue lightning looping round it, stones drifting."""
    k = Legion('lm_void_ridge', 236); V = Paint('#2c2a78', dark=1.0, glow=('#1c1c80', 0.2)); Z = 3.6; C = (0, 1.4)
    k.ball(1.25, (*C, Z), scale=(1, 0.8, 1), paint=VOIDB, sub=3); 
    # (Torn rags of blue round the dark, then the lightning.)
    for i in range(16): a = i / 16 * math.tau; q = 1.9 + 0.5 * math.sin(i * 2.1); k.fin([(math.cos(a) * 1.05, C[1], Z + math.sin(a) * 1.05), (math.cos(a + 0.25) * 1.6, C[1] + 0.05, Z + math.sin(a + 0.25) * 1.6), (math.cos(a + 0.6) * q, C[1] + 0.1, Z + math.sin(a + 0.6) * q)], [0.7, 0.5, 0.02], [0.1, 0.08, 0.02], V, side=(-math.sin(a), 0, math.cos(a)))
    zig = lambda pts, r=0.07: k.tube([(x + k.r.uniform(-0.08, 0.08), y, z + k.r.uniform(-0.08, 0.08)) for x, y, z in pts], [r] * (len(pts) - 1) + [0.01], VOIDL, n=4)
    zig([(math.cos(t) * 2.1, C[1] - 0.5, Z + 0.5 + math.sin(t) * 1.7) for t in (math.radians(200 - 13 * i) for i in range(18))]); zig([(-2.6 + 0.4 * i, C[1] - 0.9 + 0.1 * math.sin(i), Z - 1.6 + 0.12 * math.sin(i * 1.3)) for i in range(14)]); zig([(math.cos(t) * 1.7, C[1] + 0.6 * math.sin(t) - 0.5, Z - 1.2 + 0.5 * math.sin(t)) for t in (math.radians(20 + 22 * i) for i in range(15))]); zig([(1.2 - 0.2 * i, C[1] - 0.8, Z + 1.0 - 0.35 * i) for i in range(9)], 0.05)
    k.flowpool(0, 1.0, 3.2, 2.0, 3, VOIDB, HFROCK); k.veins([[(0.4, -0.8, 0.05), (0.8, -2.2, 0.05), (0.2, -3.4, 0.05), (0.9, -5.0, 0.05)], [(-1.8, 0, 0.05), (-3.0, -1.0, 0.05), (-3.6, -2.4, 0.05), (-5.0, -3.0, 0.05)]], VOIDL, 0.22)
    for x, y, r, h in ((-4.4, 3.8, 1.6, 2.6), (4.6, 3.8, 1.7, 3.0), (-5.6, 1.0, 1.0, 1.3), (5.8, 0.8, 1.0, 1.4), (0.4, 5.4, 1.6, 1.8)): k.crag(x, y, r, h, HFROCK)
    [k.floater(x, y, z, r, HFROCK) for x, y, z, r in ((-2.8, 0.8, 2.0, 0.42), (2.9, 1.0, 2.4, 0.46), (3.2, 2.2, 5.0, 0.36), (-2.6, 2.6, 5.4, 0.5), (1.4, -0.6, 1.2, 0.26))]; return k

def ravenwood():
    """Raven's Wood: the great grey terokkar trees, trunks wrung like rope over spreading roots, their heads in flat dark shelves, a
    ragged hut slung in one, purple lamps."""
    k = Legion('lm_raven_trees', 237); LEAFG = Paint('#3e4a34', top='#5a6648', dark=0.5, blotch=0.4, smooth=True)
    def tree(x, y, h, r, s=1):
        N = 13; prof = ((0, 2.3), (0.07, 1.6), (0.2, 1.1), (0.45, 0.9), (0.75, 0.78), (1.0, 0.6)); v = [(x + math.cos(i / N * math.tau + z * 2.4) * r * q * (1 + 0.17 * (i % 2)), y + math.sin(i / N * math.tau + z * 2.4) * r * q * (1 + 0.17 * (i % 2)), z * h - 0.1) for z, q in prof for i in range(N)]; L = len(prof); k.mesh(v, [list(range(N))[::-1], list(range((L - 1) * N, L * N))] + [[l * N + i, l * N + (i + 1) % N, l * N + N + (i + 1) % N, l * N + N + i] for l in range(L - 1) for i in range(N)], TERRUNK)
        for i in range(6): a = i / 6 * math.tau + x; k.tube([(x + math.cos(a) * r * 1.3, y + math.sin(a) * r * 1.3, r * 0.7), (x + math.cos(a) * r * 2.3, y + math.sin(a) * r * 2.3, r * 0.28), (x + math.cos(a) * r * 3.2, y + math.sin(a) * r * 3.2, -0.12)], [r * 0.36, r * 0.25, 0.05], TERRUNK, n=6)
        for dz, a, q in ((-0.02, 0.4, 1.9), (0.04, 2.2, 1.8), (0.1, 3.9, 1.9), (0.16, 5.4, 1.5), (0.2, 1.3, 1.3)): X, Y = x + math.cos(a) * r * 1.7, y + math.sin(a) * r * 1.3 + r * 0.7; k.tube([(x, y, h * 0.9), (X, Y, h * (1 + dz))], [r * 0.3, r * 0.14], TERRUNK, n=5); k.ball(q * r, (X, Y, h * (1 + dz) + 0.2), scale=(1.35, 1.15, 0.36), paint=LEAFG, sub=2, jitter=r * 0.3)
    tree(-4.0, 2.4, 7.4, 1.15); tree(3.8, 3.6, 8.4, 1.25); tree(0.0, 6.6, 7.8, 1.0); tree(6.6, -0.6, 4.6, 0.62); tree(-6.8, -1.6, 4.4, 0.6)
    k.lathe([(1.1, 3.2), (1.3, 3.5), (1.25, 4.2)], (3.8, 2.4, 0), 11, BRIAR); k.ragroof(1.7, 4.3, 1.2, (3.8, 2.4), 2, 3); k.lantern(-1.4, -1.6, 1.7, PURPLE); k.lantern(1.8, -2.4, 1.7, PURPLE)
    for x, y, r in ((-1.4, 0.8, 0.7), (5.6, 1.6, 0.6), (-4.4, -3.4, 0.5)): k.rock(r, (x, y, 0), paint=ROCK, sub=2)
    k.tube([(1.0, -3.6, 0.3), (3.0, -4.0, 0.42), (4.8, -3.6, 0.24)], [0.42, 0.38, 0.28], TERRUNK, n=8); k.bush(-2.6, -2.8, 0.5); k.bush(4.8, -1.8, 0.5); return k

ALL = { 'blacktemple': blacktemple, 'citadel': citadel, 'felhold': felhold, 'felpost': felpost, 'forgecamp': forgecamp, 'legionhold': legionhold, 'felthrone': felthrone, 'aggonar': aggonar, 'felpits': felpits, 'reaver': reaver, 'handguldan': handguldan, 'damnation': damnation, 'felforge': felforge,
    'garadar': garadar, 'magharpost': magharpost, 'spikepost': spikepost, 'kilsorrow': kilsorrow, 'falconwatch': lambda: bloodtower('lm_falcon_tower'), 'firewing': lambda: bloodtower('lm_firewing_tower', True, 219), 'manaforge': manaforge, 'tempestkeep': tempestkeep, 'ecodome': dome, 'stormspire': lambda: dome('lm_storm_spire', True, 223),
    'ethcamp': ethcamp, 'goblintown': goblintown, 'gyrobridge': gyrobridge, 'kirinvar': kirinvar, 'minetent': minetent, 'ogrila': ogrila, 'crystalspine': lambda: ogrila('lm_crystal_spine', False, 230), 'redcrystal': redcrystal, 'oshugun': oshugun, 'ancestors': ancestors, 'elements': elements, 'shatterpoint': shatterpoint, 'voidrift': voidrift, 'ravenwood': ravenwood }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
