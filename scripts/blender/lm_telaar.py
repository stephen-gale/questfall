# Telaar built whole (Steve 2026-12-30: "Blood elf or draenai?"): the Draenei's huts of split brown shell round turquoise crystal, the smith
# with its twisted spire, their hooded parasols, violet lamps and clawed fountain, in place of the houses every town shared. The pictures
# and what's counted: docs/alliance-towns.md. The great hull with its standing crystal is lm_towns2.py's `telaar`. Each fronts toward -Y.
#
#   python scripts/blender/lm_telaar.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_elftowns
from lm_elftowns import *
from lm_draenor import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
HULLP = [P('#6e5644', '#8c705a', 0.62, 0.28, var='#5e4838'), P('#7a604c', '#9a7e64', 0.62, 0.28, var='#6a5240')]; HULLT = P('#927654', '#b0926c', 0.75, 0.2); HULLD = P('#4a3a30', '#5c4a3e', 0.7, 0.2); SAILC = P('#5c6078', '#7c8098', 0.75, 0.2, var='#50546a'); SAILV = P('#4c3c74', '#645090', 0.78, 0.18); GILTC = P('#a88848', '#c8a860', 0.8, 0.18)
CYAN = Paint('#48c8c0', top='#a0f4ec', dark=0.85, glow=('#30a8a0', 0.25)); AMETH = Paint('#a058e8', top='#d8a8ff', dark=0.85, glow=('#7830c8', 0.3))

class Shell(Elf):
    def gem(self, x, y, z, h, r, lean=(0, 0), paint=None):
        """One long six-sided crystal."""
        m = self.mark(); self.lathe([(r * 0.55, 0), (r, h * 0.3), (r * 0.8, h * 0.72), (0.01, h)], (0, 0, 0), 6, paint or CYAN); self.group(m, rot=(lean[0], lean[1], self.r.uniform(0, 60))); self.group(m, loc=(x, y, z))
    def shard(self, x, y, R, H, a0, a1, peak=0.5, tip=0.3, paint=None, bands=3, th=0.16, sq=(1, 1), low=0.55):
        """A leaf of shell standing on an arc of a round, from a0 to a1 (degrees, -90 the front): swelling, then drawn in to a point `peak` of the
        way along it, its growth lines raised across it and a pale lip up its edges."""
        U, T = 7, 6; g = {}
        def pt(u, t, o=0.0):
            a = math.radians(a0 + (a1 - a0) * u); top = H * (low + (1 - low) * max(0, 1 - abs(u - peak) / max(peak, 1 - peak)) ** 0.8); z = top * t; f = z / H; r = R * (1.0 + 0.16 * math.sin(min(1, f * 2.2) * math.pi) * 0.7 - (1 - tip) * f ** 1.9) + o
            return Vector((x + math.cos(a) * r * sq[0], y + math.sin(a) * r * sq[1], z))
        out = [[pt(u / U, t / T) for t in range(T + 1)] for u in range(U + 1)]; inn = [[pt(u / U, t / T, -th) for t in range(T + 1)] for u in range(U + 1)]; v = [p for c in out for p in c] + [p for c in inn for p in c]; n = (U + 1) * (T + 1); i = lambda u, t: u * (T + 1) + t; f = []
        for u in range(U):
            for t in range(T): f += [[i(u, t), i(u + 1, t), i(u + 1, t + 1), i(u, t + 1)], [n + i(u, t), n + i(u, t + 1), n + i(u + 1, t + 1), n + i(u + 1, t)]]
            f += [[i(u, T), i(u + 1, T), n + i(u + 1, T), n + i(u, T)], [i(u, 0), n + i(u, 0), n + i(u + 1, 0), i(u + 1, 0)]]
        for t in range(T): f += [[i(0, t), i(0, t + 1), n + i(0, t + 1), n + i(0, t)], [i(U, t), n + i(U, t), n + i(U, t + 1), i(U, t + 1)]]
        self.mesh(v, f, paint or HULLP[self.r.randrange(2)])
        self.tube([pt(0, t / T, 0.02) for t in range(T + 1)] + [pt(u / U, 1, 0.0) for u in range(1, U)] + [pt(1, t / T, 0.02) for t in range(T, -1, -1)], 0.09, HULLT, n=4)
        for b in range(bands): q = 0.22 + 0.62 * (b + 0.5) / bands; self.tube([pt(0.08 + 0.84 * u / U, q - 0.13 * math.sin(math.pi * u / U), 0.02) for u in range(U + 1)], [0.03] + [0.075] * (U - 1) + [0.03], HULLD if b % 2 else HULLT, n=4)
    def doorway(self, y, w=1.1, h=1.7, x=0, turn=0):
        """Their way in: a pointed six-sided mouth in a heavy lip, a violet hatch drawn half across, a ribbed ramp down."""
        m = self.mark(); O = [(-w * 0.5, 0), (w * 0.5, 0), (w * 0.62, h * 0.5), (w * 0.3, h), (-w * 0.3, h), (-w * 0.62, h * 0.5)]; self.prism([(a * 1.32, b * 1.14) for a, b in O], -0.1, 0.5, HULLT); self.prism(O, -0.2, 0.3, VOID); self.prism([(-w * 0.5, 0.02), (-w * 0.05, 0.02), (-w * 0.12, h * 0.96), (-w * 0.3, h * 0.96), (-w * 0.6, h * 0.5)], -0.24, -0.18, SAILV)
        self.mesh([(-w * 0.55, -0.1, 0.22), (w * 0.55, -0.1, 0.22), (w * 0.75, -1.15, 0.02), (-w * 0.75, -1.15, 0.02), (-w * 0.75, -1.15, -0.05), (w * 0.75, -1.15, -0.05), (w * 0.55, 0.1, -0.05), (-w * 0.55, 0.1, -0.05)], [[0, 1, 2, 3], [3, 2, 5, 4], [0, 3, 4, 7], [1, 6, 5, 2]], HULLD); [self.box((w * (1.15 + 0.12 * i), 0.09, 0.07), (0, -0.3 - 0.26 * i, 0.17 - 0.05 * i), paint=HULLT) for i in range(4)]
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))

def telhut(n):
    """The tall hut: three great leaves of shell closing over one another behind, a little round budded at the front with the door in it, crystal
    standing out of the seams."""
    k = Shell(n, 1201, SHELL); X, Y = 0.5, 0.9; k.cyl(2.75, 2.9, 0.16, (0.1, 0.5, 0), n=14, paint=HULLD)
    k.shard(X, Y, 2.0, 4.9, -20, 110, 0.55, 0.3, HULLP[0], 4); k.shard(X, Y, 2.05, 4.3, 90, 215, 0.4, 0.32, HULLP[1], 4); k.shard(X, Y, 1.95, 3.5, 200, 345, 0.62, 0.42, HULLP[0], 3); k.ball(1.75, (X, Y, 0.5), scale=(1, 1, 1.35), paint=HULLD, sub=2)
    P0 = (-1.0, -1.05); k.shard(*P0, 1.15, 2.2, -65, 60, 0.6, 0.35, HULLP[1], 2, 0.12); k.shard(*P0, 1.15, 2.3, 120, 245, 0.4, 0.35, HULLP[0], 2, 0.12); k.ball(0.98, (*P0, 0.35), scale=(1, 1, 1.35), paint=HULLD, sub=2)
    k.doorway(-2.0, 0.95, 1.45, -1.0); [k.gem(*q) for q in ((X + 0.25, Y - 0.1, 2.6, 2.1, 0.3, (10, 8)), (X - 0.45, Y + 0.1, 2.5, 1.7, 0.24, (5, -18)), (-1.05, -1.0, 1.4, 1.15, 0.2, (4, 4)), (-0.75, -1.05, 1.35, 0.85, 0.15, (-5, 22)), (2.5, -0.8, 0, 0.8, 0.16, (15, 20)), (2.75, -0.55, 0, 0.5, 0.12, (0, 35)))]; return k
def telhutb(n):
    """The low hut: a split shell with the door at its foot, and long spindles of the same lying out to either side and behind, tipped with crystal."""
    k = Shell(n, 1202, SHELL); Y = 0.55; k.cyl(2.3, 2.5, 0.16, (0, 0.5, 0), n=14, paint=HULLD); k.shard(0, Y, 1.6, 3.9, -72, 70, 0.62, 0.36, HULLP[0], 3); k.shard(0, Y, 1.6, 4.1, 110, 252, 0.38, 0.36, HULLP[1], 3); k.shard(0, Y, 1.5, 2.9, 60, 120, 0.5, 0.45, HULLP[0], 2); k.ball(1.42, (0, Y, 0.45), scale=(1, 1, 1.5), paint=HULLD, sub=2); k.doorway(-1.15, 1.0, 1.6)
    for a, L in ((205, 2.9), (-25, 2.9), (90, 2.3)):  # (the spindles)
        m = k.mark(); k.lathe([(0.75, 0), (1.0, L * 0.22), (0.92, L * 0.45), (0.5, L * 0.8), (0.06, L)], (0, 0, 0), 9, HULLP[0]); [k.tube([(math.cos(t) * r * 1.02, math.sin(t) * r * 1.02, z) for t in [math.tau * i / 9 for i in range(10)]], 0.06, HULLT if q else HULLD, n=4) for q, (r, z) in enumerate(((1.0, L * 0.25), (0.8, L * 0.55)))]; k.group(m, rot=(0, 90, 0)); k.group(m, scale=1.0, rot=(0, 8, 0)); k.group(m, rot=(0, 0, a)); t = math.radians(a); k.group(m, loc=(math.cos(t) * 0.9, Y + math.sin(t) * 0.9, 0.62)); X1, Y1 = math.cos(t) * 2.0, Y + math.sin(t) * 2.0; k.gem(X1, Y1, 1.25, 1.1, 0.2, (0, 14 if X1 > 0 else -14)); k.gem(X1 * 0.85, Y1 * 0.85 + 0.2, 1.3, 0.75, 0.15, (10, -10))
    [k.gem(x, Y + y, 2.3, h, r, l) for x, y, h, r, l in ((-0.3, 0, 1.9, 0.26, (4, -8)), (0.32, 0.1, 2.1, 0.28, (0, 9)))]; return k
def telsmith(n):
    """The smith: a flared foot of shell with a forge in its mouth, a stem of cupped rings twisting up out of it to a great open bud, and a broken arch
    reaching over the anvil's yard."""
    k = Shell(n, 1203, SHELL); X, Y = 1.35, 0.9; k.cyl(3.3, 3.5, 0.18, (0, 0.2, 0), n=16, paint=HULLD); k.slabs(2.9, 6, at=(-0.6, -0.6), z=0.14, inner=0.8)
    k.lathe([(2.0, 0), (1.75, 0.6), (1.15, 1.6), (0.8, 2.6), (0.72, 3.1)], (X, Y, 0), 10, HULLP[0]); [k.tube([(X + math.cos(math.radians(a)) * r, Y + math.sin(math.radians(a)) * r, z) for r, z in ((2.35, 0.05), (1.8, 0.7), (1.2, 1.65), (0.84, 2.7))], [0.26, 0.2, 0.15, 0.1], HULLT, n=5) for a in range(18, 378, 60)]
    for i in range(4): r = 0.8 + 0.09 * i; z = 2.8 + 0.72 * i; x = X + 0.12 * math.sin(i * 1.4); m = k.mark(); k.shard(0, 0, r, 1.35, 0, 230, 0.7, 1.35, HULLP[i % 2], 1, 0.1, low=0.45); k.group(m, rot=(6 * math.cos(i * 1.7), 7 * math.sin(i * 1.7), 95 * i)); k.group(m, loc=(x, Y, z)); k.lathe([(0.62, 0), (0.66, 0.8)], (x, Y, z), 9, HULLD)
    m = k.mark(); k.shard(0, 0, 1.0, 2.4, 20, 300, 0.35, 0.55, HULLP[0], 3, 0.12, low=0.5); k.gem(0, 0, 0.2, 1.5, 0.28); k.group(m, loc=(X, Y, 5.5))
    k.fin([(-2.9, 0.4, 0), (-2.85, 0.5, 1.9), (-1.9, 0.7, 3.25), (-0.3, 0.9, 3.55), (0.7, 0.9, 3.0)], [1.3, 1.0, 0.8, 0.65, 0.5], [0.55, 0.42, 0.32, 0.26, 0.2], HULLP[1], side=(0, 1, 0)); k.fin([(-3.1, 0.35, 0), (-3.05, 0.45, 1.95), (-2.0, 0.65, 3.42), (-0.3, 0.85, 3.72)], [0.4, 0.34, 0.28, 0.1], [0.4, 0.3, 0.24, 0.1], HULLT, side=(0, 1, 0)); k.gem(-2.35, 0.55, 2.6, 1.2, 0.2, (0, -25))
    m = k.mark(); k.prism([(-0.55, 0.2), (0.55, 0.2), (0.7, 0.9), (0.35, 1.5), (-0.35, 1.5), (-0.7, 0.9)], -0.2, 0.3, HULLT); k.prism([(-0.4, 0.25), (0.4, 0.25), (0.5, 0.9), (0.24, 1.32), (-0.24, 1.32), (-0.5, 0.9)], -0.28, 0.1, VOID); k.box((0.85, 0.12, 0.35), (0, -0.28, 0.3), paint=Paint('#ff9a30', dark=1.0, glow=('#e06010', 0.35))); k.group(m, rot=(0, 0, -30)); k.group(m, loc=(0.35, -0.75, 0))
    k.box((0.42, 0.42, 0.45), (-0.9, -1.1, 0.15), paint=HULLD); k.box((0.85, 0.32, 0.2), (-0.9, -1.1, 0.6), paint=STEELW); k.cyl(0.14, 0.02, 0.4, (-0.48, -1.1, 0.7), rot=(0, 90, 0), n=6, paint=STEELW); k.tube([(-1.0, -1.2, 0.84), (-0.55, -1.45, 0.9)], 0.035, EBEAM, n=4); k.box((0.3, 0.16, 0.16), (-1.05, -1.17, 0.8), rot=(0, 0, 60), paint=STEELW); drcrate(k, -1.8, -1.7, 0.6, 20); return k
def drcrate(k, x, y, s, turn=0, z=0, open=False):
    """Their crate: sides leaning out, cut corners, gilt straps, a violet lozenge."""
    m = k.mark(); k.mesh([(a * s * q, b * s * q, h) for h, q in ((0, 0.42), (s * 0.8, 0.56), (s * 0.95, 0.48)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [[3, 2, 1, 0], [8, 9, 10, 11]] + [[4 * j + i, 4 * j + (i + 1) % 4, 4 * j + 4 + (i + 1) % 4, 4 * j + 4 + i] for j in (0, 1) for i in range(4)], SAILC); [k.tube([(a * s * 0.43, b * s * 0.43, 0), (a * s * 0.57, b * s * 0.57, s * 0.8), (a * s * 0.49, b * s * 0.49, s * 0.96)], 0.05, GILTC, n=4) for a in (-1, 1) for b in (-1, 1)]; k.box((s * 0.24, 0.06, s * 0.24), (0, -s * 0.52, s * 0.3), rot=(0, 45, 0), paint=AMETH); k.box((s * 0.6, s * 0.6, 0.05), (0, 0, s * 0.94), paint=GILTC); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, z))
def hood(k, R, H, back=0.9):
    """A parasol: three ribs curving up out of the ground and over, blue-grey cloth stretched between them, scalloped at the hem."""
    rib = lambda a, o=0.0: [Vector((math.cos(a) * r * R, back + math.sin(a) * r * R * 0.6 - f * 1.5 * R * 0.7, z * H + o)) for r, z, f in ((1.0, 0, 0), (1.08, 0.38, 0.05), (0.92, 0.72, 0.35), (0.62, 0.95, 0.85), (0.36, 1.02, 1.35))]
    A = [math.radians(a) for a in (10, 50, 90, 130, 170)]; g = [rib(a) for a in A]; [g[i].__setitem__(j, g[i][j] + Vector((0, 0.04, -0.12))) for i in (1, 3) for j in range(1, 5)]; v = [p for c in g for p in c]; k.sheet(v, [[5 * i + j, 5 * i + 5 + j, 5 * i + 6 + j, 5 * i + 1 + j] for i in range(4) for j in range(4)], SAILC)
    for i in (0, 2, 4): q = g[i]; k.tube([p + Vector((0, 0, 0.04)) for p in q] + [q[-1] + Vector((0, -0.45, 0.22))], [0.12, 0.11, 0.1, 0.08, 0.06, 0.02], HULLT, n=5)
    k.tube([c[4] for c in g], 0.05, GILTC, n=4); k.tube([c[2] + Vector((0, 0.03, 0.05)) for c in g], 0.045, SAILV, n=4)
def telstall(n):
    """The market parasol: the hood over a gilt-edged table of gems, flasks and cloth, crates behind."""
    k = Shell(n, 1204, SHELL); hood(k, 1.7, 3.0); k.box((2.4, 0.85, 0.14), (0, -0.55, 0.78), paint=HULLT); k.box((2.5, 0.95, 0.07), (0, -0.55, 0.92), paint=GILTC); [k.mesh([(x + a * w, -0.55 + b * 0.3, z) for z, w in ((0, 0.28), (0.45, 0.12), (0.8, 0.26)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [[3, 2, 1, 0], [8, 9, 10, 11]] + [[4 * j + i, 4 * j + (i + 1) % 4, 4 * j + 4 + (i + 1) % 4, 4 * j + 4 + i] for j in (0, 1) for i in range(4)], HULLP[0]) for x in (-0.8, 0.8)]
    k.sheet([(-0.45, -1.04, 1.0), (0.45, -1.04, 1.0), (0.45, -1.08, 0.35), (0, -1.08, 0.18), (-0.45, -1.08, 0.35)], [[0, 1, 2, 3, 4]], SAILV); k.sheet([(-0.45, -1.04, 1.0), (0.45, -1.04, 1.0), (0.45, -0.1, 1.0), (-0.45, -0.1, 1.0)], [[0, 1, 2, 3]], SAILV)
    [k.gem(x, y, 1.0, h, 0.07, l, p) for x, y, h, l, p in ((-0.15, -0.5, 0.4, (0, -12), CYAN), (0.02, -0.45, 0.5, (0, 0), AMETH), (0.18, -0.55, 0.36, (0, 14), CYAN))]; [k.lathe([(0.1, 0), (0.13, 0.12), (0.04, 0.25), (0.06, 0.34)], (x, -0.5 + 0.2 * (i % 2), 0.98), 7, p) for i, (x, p) in enumerate(((-0.95, SAILV), (-0.72, GILTC), (-1.0, GILTC)))]; [k.cyl(0.09, 0.09, 0.5, (0.65, -0.35 - 0.2 * i, 1.08), rot=(0, 90, 0), n=7, paint=p) for i, p in enumerate((SAILV, CLOTHR, SAILC))]
    drcrate(k, -0.75, 0.55, 0.65, 10); drcrate(k, 0.7, 0.6, 0.55, -14); return k
def teltent(n): 
    """The small hut of cloth: a deep hood closed behind, a mat and lamp within."""
    k = Shell(n, 1205, SHELL); hood(k, 2.0, 3.1, 1.0); k.cyl(1.75, 1.75, 0.08, (0, 0, 0), n=14, paint=SAILV); k.ring(1.6, 0.06, 0.05, n=14, paint=GILTC); k.disc(1.45, (0, 0, 0.12), n=14, paint=SAILC); k.box((0.8, 1.5, 0.25), (-0.6, 0.3, 0.08), rot=(0, 0, 12), paint=SAILV); k.box((0.7, 0.4, 0.14), (-0.75, 0.85, 0.32), rot=(0, 0, 12), paint=GILTC); drcrate(k, 0.85, 0.55, 0.6, -20); k.gem(0.8, 0.5, 0.58, 0.5, 0.1, (0, 0), AMETH); return k
def telfount(n):
    """The fountain: a basin between six bent claws of shell, water about a great standing crystal."""
    k = Shell(n, 1206, SHELL); k.cyl(2.3, 2.2, 0.18, (0, 0, 0), n=14, paint=HULLD); k.lathe([(1.35, 0.15), (1.7, 0.4), (1.75, 0.72), (1.5, 0.74)], (0, 0, 0), 14, HULLP[0]); k.disc(1.48, (0, 0, 0.77), n=14, paint=WELL); k.ring(1.76, 0.5, 0.12, n=14, paint=HULLT)
    for i in range(6): a = i / 6 * math.tau + 0.5236; c, s = math.cos(a), math.sin(a); k.fin([(c * 2.15, s * 2.15, 0), (c * 1.95, s * 1.95, 0.7), (c * 2.05, s * 2.05, 1.45), (c * 1.6, s * 1.6, 2.25)], [0.5, 0.42, 0.34, 0.06], [0.42, 0.34, 0.26, 0.05], HULLT if i % 2 else HULLP[1], side=(-s, c, 0)); k.gem(c * 1.82, s * 1.82, 0.72, 0.5, 0.1, (0, 0), AMETH)
    k.lathe([(0.55, 0.7), (0.4, 1.0), (0.62, 1.25)], (0, 0, 0), 8, HULLT); k.gem(0, 0, 1.2, 2.3, 0.42); [k.gem(math.cos(a) * 0.35, math.sin(a) * 0.35, 1.05, 0.95, 0.15, (-20 * math.sin(a), 20 * math.cos(a))) for a in (0.3, 1.8, 3.3, 4.9)]; return k
def tellamp(n):
    """The lamp: a finned foot, a stem, and a violet crystal held in three claws."""
    k = Shell(n, 1207, SHELL); k.cyl(0.13, 0.1, 1.55, (0, 0, 0), n=7, paint=HULLP[0]); [k.fin([(math.cos(a) * 0.46, math.sin(a) * 0.46, 0), (math.cos(a) * 0.25, math.sin(a) * 0.25, 0.5), (math.cos(a) * 0.1, math.sin(a) * 0.1, 0.85)], [0.14, 0.12, 0.05], [0.3, 0.2, 0.08], HULLT, side=(-math.sin(a), math.cos(a), 0)) for a in (0.5, 2.6, 4.7)]; k.ring(0.19, 1.05, 0.12, n=8, paint=GILTC); k.gem(0, 0, 1.5, 0.95, 0.2, (0, 0), AMETH); [k.tube([(math.cos(a) * 0.1, math.sin(a) * 0.1, 1.4), (math.cos(a) * 0.32, math.sin(a) * 0.32, 1.65), (math.cos(a) * 0.24, math.sin(a) * 0.24, 2.1)], [0.07, 0.055, 0.015], HULLT, n=5) for a in (0.5, 2.6, 4.7)]; return k
def telbanner(n):
    """Their banner: a bent mast, a long violet cloth forked at its foot with a gilt mark, a crystal at its tip."""
    k = Shell(n, 1208, SHELL); k.cyl(0.4, 0.3, 0.25, (0, 0, 0), n=8, paint=HULLD); k.tube([(0, 0, 0), (0.04, 0, 1.8), (-0.05, 0, 3.4), (0.15, 0, 3.9)], [0.12, 0.1, 0.08, 0.05], HULLT, n=6); k.tube([(-0.6, 0, 3.25), (0, 0, 3.4), (0.6, 0, 3.25)], 0.055, GILTC, n=5); k.gem(0.17, 0, 3.8, 0.6, 0.13, (0, 0), AMETH); S = [(-0.5, 3.24), (0.5, 3.24), (0.44, 1.5), (0.2, 1.75), (0, 1.25), (-0.2, 1.75), (-0.44, 1.5)]; k.sheet([(x, -0.1 - 0.05 * (z < 2), z) for x, z in S], [list(range(7))], SAILV); [k.tube([(s * 0.5, -0.12, 3.24), (s * 0.44, -0.17, 1.5)], 0.03, GILTC, n=4) for s in (-1, 1)]
    k.prism([(0, 2.95), (0.22, 2.55), (0, 2.15), (-0.22, 2.55)], -0.17, -0.12, GILTC); k.prism([(0, 2.78), (0.12, 2.55), (0, 2.32), (-0.12, 2.55)], -0.2, -0.16, SAILV); [k.tube([(s * 0.12, -0.15, 2.2), (s * 0.3, -0.16, 2.45), (s * 0.26, -0.16, 2.85)], [0.04, 0.035, 0.01], GILTC, n=4) for s in (-1, 1)]; return k
def telcrates(n): k = Shell(n, 1209, SHELL); drcrate(k, -0.4, 0.1, 0.9, 10); drcrate(k, 0.6, 0.35, 0.7, -15); drcrate(k, -0.35, 0.1, 0.55, 35, 0.88); drcrate(k, 0.5, -0.55, 0.5, 25); return k
def telgems(n): k = Shell(n, 1210, SHELL); k.rock(0.55, (0, 0.1, 0), scale=(1.2, 1, 0.5), paint=HULLD); [k.gem(x, y, 0, h, r, l, AMETH) for x, y, h, r, l in ((0, 0.1, 1.5, 0.22, (0, 4)), (0.35, 0, 1.0, 0.16, (8, 22)), (-0.35, 0.05, 1.1, 0.17, (4, -20)), (0.1, -0.3, 0.7, 0.13, (24, 6)), (-0.2, 0.4, 0.75, 0.13, (-18, -8)))]; return k
def teltable(n):
    """A low stone table with a bench bowed either side, a jug and bowls on it."""
    k = Shell(n, 1211, SHELL); k.lathe([(0.62, 0), (0.5, 0.35), (0.75, 0.55), (0.78, 0.65)], (0, 0, 0), 10, HULLP[0]); k.ring(0.8, 0.56, 0.08, n=10, paint=GILTC); [k.box((1.5, 0.36, 0.12), (0, s * 1.15, 0.34), paint=HULLT) for s in (-1, 1)]; [k.box((0.2, 0.3, 0.36), (x, s * 1.15, 0), paint=HULLD) for s in (-1, 1) for x in (-0.55, 0.55)]; k.lathe([(0.12, 0), (0.17, 0.15), (0.07, 0.32), (0.1, 0.4)], (0.1, 0.1, 0.66), 8, SAILV); [k.lathe([(0.07, 0), (0.14, 0.1)], (x, y, 0.66), 8, GILTC) for x, y in ((-0.35, -0.2), (0.4, -0.25), (-0.2, 0.42))]; return k
def telbrazier(n):
    """An eight-sided brazier, violet flame over the coals."""
    k = Shell(n, 1212, SHELL); k.lathe([(0.42, 0), (0.5, 0.15), (0.55, 0.6), (0.4, 0.75)], (0, 0, 0), 8, HULLP[1]); k.ring(0.57, 0.3, 0.1, n=8, paint=GILTC); k.disc(0.36, (0, 0, 0.77), n=8, paint=AMETH); [k.tube([(x, y, 0.72), (x * 0.8, y * 0.8, 0.72 + h * 0.5), (x * 0.2, y * 0.2, 0.72 + h)], [0.14, 0.1, 0.01], AMETH, n=5) for x, y, h in ((0, 0, 0.75), (0.15, 0.08, 0.5), (-0.14, 0.05, 0.55), (0, -0.16, 0.45))]; return k
ALL = {f.__name__: f for f in (telhut, telhutb, telsmith, telstall, teltent, telfount, tellamp, telbanner, telcrates, telgems, teltable, telbrazier)}
if __name__ == '__main__': lm_elftowns.WANT, lm_elftowns.OUT = WANT, OUT; main(ALL)
