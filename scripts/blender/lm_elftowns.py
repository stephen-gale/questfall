# The Night Elves' towns built whole (Steve 2026-12-30: "Night elf structures for example?"): every house, hall, stall, lamp and
# moonwell of Dolanaar, Auberdine, Astranaar, Nighthaven, the Emerald Sanctuary, Talrendis Point, Nijel's Point, Cenarion Hold and
# Refuge, Sylvanaar, Stonetalon Peak, Thalanaar and Feathermoon, in place of the houses every town shared. What each has, counted from
# WoW's own placements, and the pictures: docs/alliance-towns.md. Two coats, as WoW's: Kalidar's violet slates over warm wood, and
# (`d`) Darkshore's teal over grey. Their own landmarks are lm_towns2.py's. Each fronts toward -Y.
#
#   python scripts/blender/lm_elftowns.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_towns2
from lm_towns2 import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
class Coat:
    def __init__(self, tiles, ribs, wood, beam, lit, stone): self.tiles, self.ribs, self.wood, self.beam, self.lit, self.stone = tiles, ribs, wood, beam, lit, stone
EWOOD_D = P('#6e6656', '#847a66', 0.75, 0.3, var='#5e584c'); EWOOD_DB = P('#5a5448', '#6e6656', 0.72, 0.3); EWOOD_V = P('#8a5e4c', '#a0705a', 0.75, 0.3, var='#784f42'); CARVED = Stone('#a09a86', '#948e7c', '#aca692', '#b8b29e', '#7a7464', '#565246')
RIBWOOD_V = [P('#4c3a60', '#5e4a74', 0.75, 0.25), P('#403054', '#524066', 0.75, 0.25)]; RIBWOOD_D = [P('#345458', '#466a6c', 0.75, 0.25), P('#2c494e', '#3c5e62', 0.75, 0.25)]
V = Coat(EVIOLET, RIBWOOD_V, EWOOD_V, EBEAM, PINKLIT, CARVED)
SLATED = Roof('#41676c', '#385a60', '#6e6656')
D = Coat(SLATED, RIBWOOD_D, EWOOD_D, EWOOD_DB, TEALLIT, OLDSTONE)
CLOTHV = P('#4c3c6c', '#66548a', 0.75, 0.2, var='#403260'); CLOTHD = P('#4a4650', '#625c66', 0.75, 0.22, var='#403c46'); CLOTHT = P('#a8a08a', '#c0b8a0', 0.78, 0.18); SILVERC = P('#8c92a4', '#aab2c0', 0.85, 0.12); BRONZEC = P('#a06a30', '#c08a44', 0.78, 0.2); CLAYP = P('#7a3e34', '#985444', 0.7, 0.25, var='#6a342c'); HAYG = P('#b8942c', '#d4b444', 0.75, 0.3); CLOTHR = P('#8c2c2c', '#a83c38', 0.8, 0.15)
RUNEST = Paint('#80867c', top='#a8ac9c', dark=0.6, blotch=0.35, var='#70786c'); CARVE = P('#4c544c', '#586058'); PLUMST = HOLD; WINGV = P('#5c2c94', '#8848c8', 0.8, 0.15); STEELW = P('#8c90a4', '#b4b8c8', 0.75, 0.15)

class Elf(Town):
    beam = EBEAM
    def horn(self, pts, r=0.2, paint=None): super().horn(pts, r, paint or self.beam)
    def sheet(self, verts, faces, paint):
        """Cloth, or anything else seen from both sides."""
        bm = self.mesh(verts, faces, paint); bm.normal_update(); back = bm.copy()
        for v in back.verts: v.co -= v.normal * 0.015
        bmesh.ops.reverse_faces(back, faces=back.faces[:]); self._add(back, paint)
    def facing(self, bm, d):
        """A skin with an edge to it, turned to face `d`."""
        d = Vector(d); [f.normal_update() for f in bm.faces]; bmesh.ops.reverse_faces(bm, faces=[f for f in bm.faces if f.normal.dot(d) < 0])
    def ribbed(self, half, z, rise, y0, y1, C, rows=7, sag=0.5, over=0.45, ends=None, r=0.15, tip=0.75, bow=-0.34, seg=8):
        """A roof of long curved boards lapped like a shell's ribs, hollow in the side and dipping along the ridge, its ridge and eaves
        swept up at both ends."""
        w = half + over; L = y1 - y0; low = z - over * rise / w * 0.6; H = z + rise - low
        def pt(s, t, u, off=0.0): c = 4 * u * (1 - u); return Vector((s * w * (1 - t) * (1 + 0.1 * (1 - c) * (1 - t)), y0 + L * u, low + H * t ** (1 / (1 + bow)) - sag * c * (0.35 + 0.65 * t) + sag * 0.5 * (1 - c) + off))
        for s in (-1, 1):
            for i in range(rows):
                t0, t1 = max(0, i / rows - 0.03), (i + 1) / rows; v = []
                for j in range(seg + 1): u = j / seg; v += [pt(s, t0, u, 0.0), pt(s, t0, u, 0.15), pt(s, t1, u, 0.05)]
                f = [q for j in range(seg) for q in ([3 * j, 3 * j + 1, 3 * j + 4, 3 * j + 3], [3 * j + 1, 3 * j + 2, 3 * j + 5, 3 * j + 4])]; self.facing(self.mesh(v, f, C.ribs[i % 2]), (s, 0, 0.7))
            v = [pt(s, t, j / seg, -0.05) for j in range(seg + 1) for t in (0, 0.5, 1)]; f = [[3 * j + a, 3 * j + 3 + a, 3 * j + 4 + a, 3 * j + 1 + a] for j in range(seg) for a in (0, 1)]; self.facing(self.mesh(v, f, TIMBER_D), (-s * 0.5, 0, -1))
        top = [pt(1, 1, j / seg, 0.1) for j in range(seg + 1)]; self.tube([(0, y0 - 0.8, top[0].z + tip), (0, y0 - 0.45, top[0].z + tip * 0.4)] + [(0, p.y, p.z) for p in top] + [(0, y1 + 0.45, top[-1].z + tip * 0.4), (0, y1 + 0.8, top[-1].z + tip)], [r * 1.5, r * 1.3] + [r] * (seg + 1) + [r * 1.3, r * 1.5], C.beam, n=5)
        for u, q in ((0, -1), (1, 1)):
            for s in (-1, 1): self.tube([pt(s, t / 4, u, 0.04) + Vector((0, q * 0.06, 0)) for t in range(5)][::-1] + [pt(s, 0, u, 0.12) + Vector((s * 0.4, q * 0.2, 0.18))], [r * 0.75] * 5 + [r], C.beam, n=5)
            if ends: Y = y0 + 0.35 if q < 0 else y1 - 0.35; P2 = [pt(-1, t / 6, 0.05, -0.1) for t in range(7)] + [pt(1, t / 6, 0.05, -0.1) for t in range(5, -1, -1)]; self.prism([(p.x * 0.88, p.z - 0.1) for p in P2], Y - 0.06, Y + 0.06, ends)
    def across(self, m, x=0, y=0, z=0): self.group(m, rot=(0, 0, 90)); self.group(m, loc=(x, y, z))
    def planks(self, x0, x1, y, z, h, C, w=0.42):
        n = max(2, round((x1 - x0) / w)); s = (x1 - x0) / n
        for i in range(n): self.box((s * 0.92, 0.12, h * self.r.uniform(0.97, 1.0)), (x0 + s * (i + 0.5), y, z), rot=(0, self.r.uniform(-0.8, 0.8), 0), paint=C.wood if i % 2 else C.beam)
    def boulders(self, spots, S=None):
        """Carved pale footings: rounded stones the house stands on."""
        for x, y, r, h in spots: self.ball(r, (x, y, h * 0.4), scale=(1, 0.95, h / r * 0.72), paint=S or self.st.tones[int(abs(x * 7 + y * 3)) % 3], sub=2, jitter=r * 0.16)
    def roundwindow(self, x, y, z, r, C):
        self.cyl(r * 1.28, r * 1.28, 0.14, (x, y + 0.04, z), rot=(90, 0, 0), n=12, paint=C.beam); self.cyl(r, r, 0.2, (x, y + 0.02, z), rot=(90, 0, 0), n=12, paint=C.lit); [self.box((0.06, 0.06, r * 2), (x + d * r, y - 0.2, z - r), paint=C.beam) for d in (-0.33, 0.33)]; self.box((r * 2, 0.06, 0.06), (x, y - 0.2, z), paint=C.beam)
    def ramp(self, x, y0, y1, z, w, C, n=7):
        """A bowed wooden way up to a door, its rails curling over at the foot."""
        for i in range(n): t = i / (n - 1); self.box((w, abs(y1 - y0) / n * 1.05, 0.12), (x, y0 + (y1 - y0) * (i + 0.5) / n, max(0.02, z * math.cos(t * 1.5) - 0.06)), rot=(12, 0, 0), paint=C.wood if i % 2 else C.beam)
        for s in (-1, 1): self.tube([(x + s * w * 0.52, y0, z + 0.65), (x + s * w * 0.52, (y0 + y1) / 2, z * 0.7 + 0.62), (x + s * w * 0.52, y1, 0.55), (x + s * w * 0.6, y1 - 0.3, 0.62)], [0.07, 0.07, 0.08, 0.05], C.beam, n=5); [self.box((0.13, 0.13, h), (x + s * w * 0.52, y0 + (y1 - y0) * t, 0), paint=C.wood) for t, h in ((0.45, z * 0.7 + 0.6), (0.98, 0.6))]
    def globe(self, x, y, z, light=GLOW, s=1.0): self.ball(0.17 * s, (x, y, z), scale=(1, 1, 1.2), paint=light, sub=1); self.cyl(0.2 * s, 0.05, 0.16 * s, (x, y, z + 0.13 * s), n=6, paint=EBEAM); self.cyl(0.08 * s, 0.12 * s, 0.08, (x, y, z - 0.25 * s), n=6, paint=EBEAM)

def coats(f): return {f.__name__: lambda n: f(n, V), f.__name__ + 'd': lambda n: f(n, D)}

def nehouse(n, C):
    """The small house: a soft-shouldered roof of curved boards humped over a crossing pair of low wings, stub horns on every ridge, on carved
    pale stones, a round terrace of the same curling off one side."""
    k = Elf(n, 1101, C.stone); st = k.st; k.box((3.9, 3.4, 1.4), (0, 0.2, 0.35), paint=C.wood); k.planks(-1.9, 1.9, -1.6, 0.35, 1.5, C); k.box((4.3, 3.9, 0.3), (0, 0.2, 0.15), paint=C.beam)
    k.boulders([(-2.2, -1.5, 0.75, 1.1), (2.2, -1.5, 0.75, 1.1), (-2.2, 1.9, 0.8, 1.2), (2.1, 2.0, 0.8, 1.2), (-2.5, 0.2, 0.6, 0.8), (-1.1, -1.85, 0.45, 0.6), (1.1, -1.85, 0.45, 0.6)])
    k.arcwall(1.35, -70, 100, 0.75, at=(2.5, 0.35), thick=0.4, n=5); k.cyl(1.25, 1.25, 0.3, (2.5, 0.35, 0), n=12, paint=st.foot)
    m = k.mark(); k.ribbed(1.35, 1.9, 1.1, -2.7, 2.7, C, rows=5, sag=0.25, over=0.55, ends=C.wood, tip=0.35, r=0.16); k.across(m, 0, 0.35)
    k.ribbed(1.75, 2.0, 1.75, -2.5, 2.5, C, rows=8, sag=0.35, over=0.6, ends=C.wood, tip=0.4, r=0.19)
    k.round_door(-1.75, 1.0, 1.55, 0.35, wood=False); k.roundwindow(0, -2.22, 2.75, 0.34, C); [k.roundwindow(x, -1.72, 1.35, 0.26, C) for x in (-1.3, 1.3)]; k.ramp(0, -1.9, -3.1, 0.4, 1.1, C, n=4)
    for s in (-1, 1): k.globe(s * 0.95, -2.3, 1.75, C.lit)
    k.bush(-2.7, -1.0, 0.4); return k

def necross(n, C):
    """The two-storey house: two tall ribbed roofs crossed at one height, their ridges running out into long upswept prows, a high
    plank gable to the front, a railed ramp and a stone terrace."""
    k = Elf(n, 1102, C.stone); st = k.st; Z = 0.7
    for a in range(12): t = math.radians(a * 30 + 8); k.box((1.6, 0.9, Z * k.r.uniform(0.9, 1.0)), (math.cos(t) * 2.75, 0.5 + math.sin(t) * 2.55, 0), rot=(0, 0, a * 30 + 98), paint=st.tones[a % 3], bevel=0.08)
    k.cyl(3.0, 3.0, Z - 0.02, (0, 0.5, 0), n=12, paint=st.trim); k.box((4.3, 2.7, 2.35), (0, 0.6, Z), paint=C.wood); k.box((2.3, 4.6, 2.4), (0, 0.6, Z), paint=C.wood); k.planks(-1.3, 1.3, -1.74, Z, 3.2, C, 0.4)
    for z in (Z + 1.55, Z + 2.9): k.box((2.9, 0.2, 0.2), (0, -1.78, z), paint=C.beam)
    for x in (-1.4, 1.4): k.cyl(0.22, 0.18, 3.2, (x, -1.8, Z), n=7, paint=C.beam); k.ring(0.26, Z + 1.5, 0.16, (x, -1.8), n=7, paint=EPALE)
    m = k.mark(); k.ribbed(1.7, 3.1, 2.0, -3.1, 3.1, C, rows=8, sag=0.75, over=0.6, ends=C.wood, tip=0.95, r=0.18); k.across(m, 0, 0.6); m = k.mark(); k.ribbed(1.35, 3.2, 2.0, -2.75, 2.85, C, rows=8, sag=0.6, over=0.55, ends=C.wood, tip=0.85, r=0.18); k.group(m, loc=(0, 0.4, 0))
    k.round_door(-1.85, 1.05, 1.65, Z, wood=False); k.roundwindow(0, -1.88, Z + 2.25, 0.4, C); k.ramp(0, -2.0, -3.9, Z, 1.25, C, n=6)
    for s in (-1, 1): k.window(s * 2.05, 0.6, Z + 1.0, 0.7, 0.8, frame=C.beam, glass=C.lit, side=True); k.boulders([(s * 2.5, -1.7, 0.6, 1.0)]); k.globe(s * 1.4, -2.15, Z + 1.9, C.lit); k.tube([(s * 1.4, -1.9, Z + 2.3), (s * 1.4, -2.15, Z + 2.25)], 0.05, C.beam, n=4)
    return k

def neinn(n, C):
    """The inn: a broad low roof sweeping all round, a second raised over one half with its own great prows and lit gable, a third over the porch
    wing, on stone piers above a railed deck."""
    k = Elf(n, 1103, C.stone); k.beam = C.beam; st = k.st; Z = 0.8
    for x in (-3.4, -1.7, 1.7, 3.4):
        for y in (-1.3, 3.0): k.box((0.85, 0.85, Z), (x, y, 0), rot=(0, 0, k.r.uniform(-5, 5)), paint=st.tones[k.r.randrange(3)], bevel=0.08)
    k.box((8.0, 5.6, 0.2), (0, 0.8, Z - 0.05), paint=C.beam); [k.box((0.46, 1.3, 0.07), (-3.75 + i * 0.5, -1.35, Z + 0.15), paint=C.wood if i % 2 else C.beam) for i in range(16)]
    k.box((6.6, 3.4, 1.5), (0, 1.2, Z), paint=C.wood); k.planks(-3.3, 3.3, -0.54, Z, 1.8, C, 0.6)
    for x in (-3.5, -1.9, 1.0, 3.5): k.cyl(0.2, 0.16, 1.75, (x, -1.75, Z), n=7, paint=C.beam); k.ring(0.23, Z + 0.95, 0.12, (x, -1.75), n=7, paint=EPALE)
    [k.window(x, -0.62, Z + 0.6, 0.8, 0.7, frame=C.beam, glass=C.lit) for x in (0.6, 2.4)]; k.round_door(-0.64, 1.15, 1.55, Z + 0.02, wood=False)
    m = k.mark(); k.swoop(2.55, Z + 1.75, 1.35, -3.7, 3.7, C.tiles, sag=0.4, rows=4, over=0.55, ends=C.wood, r=0.17); k.across(m, 0, 0.9)
    m = k.mark(); k.box((3.4, 2.2, 0.8), (0, 0, 0), paint=C.wood); [k.roundwindow(x, -1.14, 0.62, 0.28, C) for x in (-1.0, 0, 1.0)]; q = k.mark(); k.swoop(1.35, 1.2, 1.35, -2.1, 2.1, C.tiles, sag=0.55, rows=4, over=0.5, ends=C.wood, r=0.17); k.across(q); k.group(m, loc=(-1.0, 1.1, Z + 2.1))
    m = k.mark(); k.swoop(1.05, Z + 1.75, 1.2, -1.7, 1.3, C.tiles, sag=0.2, rows=3, over=0.45, ends=C.wood, r=0.15); k.roundwindow(0, -1.95, Z + 2.2, 0.27, C); k.group(m, loc=(0, -1.0, 0)); [k.cyl(0.19, 0.16, 1.75, (s * 1.0, -2.45, Z - 0.1), n=7, paint=C.beam) for s in (-1, 1)]; [k.box((0.6, 0.6, Z), (s * 1.0, -2.45, 0), paint=st.trim) for s in (-1, 1)]
    k.ramp(0, -2.3, -4.1, Z, 1.4, C, n=6)
    for s in (-1, 1): k.tube([(s * 3.8, -1.95, Z + 0.75), (s * 2.5, -1.95, Z + 0.65), (s * 1.1, -1.95, Z + 0.75)], 0.07, C.beam, n=5); [k.box((0.1, 0.1, 0.65), (s * x, -1.95, Z + 0.05), paint=C.wood) for x in (1.8, 2.5, 3.2, 3.8)]; k.globe(s * 1.0, -2.85, Z + 1.35, C.lit); k.tube([(s * 1.0, -2.5, Z + 1.75), (s * 1.0, -2.85, Z + 1.7)], 0.05, C.beam, n=4)
    k.bush(-3.9, -1.9, 0.5); k.bush(3.9, -1.7, 0.45); return k

def neoutpost(n, C):
    """The outpost: a long base of leaning stone piers, a low slate roof on it, and four great curled horns of stone standing up out of the roof."""
    k = Elf(n, 1104, PLUMST); k.beam = EWOOD_DB; st = k.st; k.prism([(-3.5, 0), (3.5, 0), (3.0, 1.9), (-3.0, 1.9)], -1.5, 2.4, st.tones[1])
    for y, q in ((-1.5, -1), (2.4, 1)):
        for i in range(7):
            x = -3.15 + i * 1.05
            if q < 0 and abs(x) < 0.6: continue
            k.mesh([(x - 0.3, y + q * 0.55, 0), (x + 0.3, y + q * 0.55, 0), (x + 0.3, y, 0), (x - 0.3, y, 0), (x - 0.24, y + q * 0.12, 1.75), (x + 0.24, y + q * 0.12, 1.75), (x + 0.24, y - q * 0.2, 1.75), (x - 0.24, y - q * 0.2, 1.75)], [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], st.tones[i % 3])
    k.box((6.7, 4.6, 0.3), (0, 0.45, 1.8), paint=st.trim); k.box((5.6, 3.0, 0.5), (0, 0.45, 2.0), paint=C.wood); [k.box((0.7, 0.1, 0.32), (x, -1.08, 2.12), paint=C.lit) for x in (-2.1, -1.2, 1.2, 2.1)]
    m = k.mark(); k.swoop(1.75, 2.75, 1.25, -3.0, 3.0, HROOF, sag=0.5, rows=5, over=0.55, ends=C.wood, r=0.16); k.across(m, 0, 0.45)
    def horn(x, y, s, h, r=0.52):  # (a stone crescent, banded)
        pts = [(x + s * (math.sin(t * 2.9) * 1.35 - 0.35 * t), y, 1.7 + h * math.sin(t * 1.75) / math.sin(1.75)) for t in [i / 7 for i in range(8)]]; R = [r * (1.05 - 0.75 * (i / 7) ** 1.5) for i in range(8)]; k.tube(pts, R, st.tones[2], n=7, flat=(1, 0.75)); [k.tube([Vector(pts[i]).lerp(Vector(pts[i + 1]), 0.35), Vector(pts[i]).lerp(Vector(pts[i + 1]), 0.6)], R[i] * 1.14, st.foot, n=7, flat=(1, 0.8)) for i in (2, 4)]
    horn(-2.35, -0.75, -1, 3.4); horn(-1.6, 1.9, -1, 4.2); horn(1.6, 1.9, 1, 4.2); horn(2.35, -0.75, 1, 3.4)
    k.round_door(-1.95, 1.1, 1.6, 0, wood=False); k.box((1.7, 0.6, 0.14), (0, -2.3, 0), paint=st.trim); k.globe(-0.95, -2.25, 1.5, C.lit); k.globe(0.95, -2.25, 1.5, C.lit)
    k.bush(3.6, -1.9, 0.4); return k

def negaz(n, C):
    """The gazebo: four thick banded posts under a heavy hollow roof, a little second roof pinched over it, every corner horned."""
    k = Elf(n, 1105, OLDSTONE); W = P('#5e4640', '#785a50', 0.72, 0.3, var='#523c38'); R = Roof('#5a4844', '#4c3c3a', '#6e5648')
    k.cyl(2.0, 1.9, 0.18, (0, 0, 0), n=10, paint=k.st.foot); k.slabs(1.85, 5, z=0.12)
    for sx in (-1, 1):
        for sy in (-1, 1): k.tube([(sx * 1.45, sy * 1.45, 0.1), (sx * 1.3, sy * 1.3, 1.5), (sx * 1.35, sy * 1.35, 2.4), (sx * 1.15, sy * 1.15, 2.75)], [0.3, 0.25, 0.27, 0.22], W, n=8); [k.ring(0.32, z, 0.13, (sx * q, sy * q), n=8, paint=EBEAM) for z, q in ((0.3, 1.43), (1.45, 1.3), (2.1, 1.33))]
    for a in range(4): m = k.mark(); k.tube([(-1.35, -1.33, 2.2), (-0.7, -1.33, 2.5), (0, -1.33, 2.62), (0.7, -1.33, 2.5), (1.35, -1.33, 2.2)], 0.12, W, n=5); k.group(m, rot=(0, 0, 90 * a))
    for z, w, r in ((2.6, 3.2, 1.2), (4.0, 1.3, 0.75)):
        k.hip(w, w, z, r, R, rows=4 if w > 2 else 2, tip=0.32, over=0.42, curve=0.42); e = w / 2 + 0.42
        for sx in (-1, 1):
            for sy in (-1, 1): k.horn([(sx * e * 0.35, sy * e * 0.35, z + r * 0.88), (sx * e * 0.6, sy * e * 0.6, z + r * 0.35), (sx * e, sy * e, z + 0.12), (sx * (e + 0.3), sy * (e + 0.3), z + 0.4), (sx * (e + 0.35), sy * (e + 0.35), z + 0.8)], 0.13 if w > 2 else 0.1, W)
    k.tube([(0, 0, 2.6), (0, 0, 2.1)], 0.03, IRON, n=4); k.globe(0, 0, 1.95, GLOW, 1.3); return k

def tent(n, r, h, seed):
    """The elves' field tent: a tall bell of dark cloth, flared at the skirt, laced and silver-hemmed, one flap thrown out from the door."""
    k = Elf(n, seed); C = CLOTHV; prof = [(r * 1.32, 0), (r * 1.02, h * 0.24), (r * 0.94, h * 0.62), (r * 0.5, h * 0.84), (0.05, h)]; N = 10; k.lathe(prof, (0, 0, 0), N, C)
    for i in range(N): a = i / N * math.tau; k.tube([(math.cos(a) * (q + 0.03), math.sin(a) * (q + 0.03), z) for q, z in prof], 0.035, SILVERC, n=4)
    for q, z, t in ((r * 1.33, 0.03, 0.12), (r * 0.97, h * 0.6, 0.16), (r * 1.05, h * 0.23, 0.08)): k.ring(q, z, t, n=N, paint=SILVERC)
    for i in range(N): a = (i + 0.5) / N * math.tau; q = r * 0.95; m = k.mark(); k.prism([(-r * 0.2, 0), (r * 0.2, 0), (0, -h * 0.13)], -0.05, 0.03, SILVERC); k.group(m, rot=(0, 0, math.degrees(a) + 90)); k.group(m, loc=(math.cos(a) * q, math.sin(a) * q, h * 0.6))
    k.tube([(0, 0, h - 0.1), (0, 0, h + 0.35)], 0.05, EBEAM, n=5); k.tube([(math.cos(t) * 0.26, 0, h + 0.62 + math.sin(t) * 0.26) for t in [math.radians(130 + 28 * i) for i in range(11)]], [0.02 + 0.06 * math.sin(math.pi * i / 10) for i in range(11)], SILVERC, n=5)
    F = -r * 1.0; k.prism([(-r * 0.36, 0), (r * 0.36, 0), (r * 0.2, h * 0.38), (0, h * 0.5), (-r * 0.2, h * 0.38)], F * 1.27, F * 0.7, VOID); m = k.mark()
    for s in (-1, 1): k.sheet([(s * r * 0.36, F * 1.28, 0.02), (s * r * 0.95, F * 1.6, 0.05), (s * r * 0.5, F * 1.22, h * 0.36), (0, F * 1.0, h * 0.52)], [[0, 1, 2, 3]], C); k.tube([(s * r * 0.36, F * 1.29, 0), (s * r * 0.21, F * 1.27, h * 0.38), (0, F * 1.02, h * 0.52)], 0.05, SILVERC, n=4); k.tube([(s * r * 0.95, F * 1.6, 0.0), (s * r * 0.5, F * 1.22, h * 0.36)], 0.045, SILVERC, n=4); k.box((0.09, 0.09, 0.3), (s * r * 1.0, F * 1.64, 0), rot=(20, 0, 0), paint=EBEAM)
    for a in (40, 90, 140, 200, 340): t = math.radians(a); k.tube([(math.cos(t) * r * 1.0, math.sin(t) * r * 1.0, h * 0.58), (math.cos(t) * r * 1.75, math.sin(t) * r * 1.75, 0)], 0.022, P('#8a8068', '#a09478'), n=3); k.box((0.08, 0.08, 0.28), (math.cos(t) * r * 1.75, math.sin(t) * r * 1.75, -0.02), paint=EBEAM)
    k.globe(r * 0.8, F * 1.5, 0.35, GLOW, 1.1); return k
def netent(n): return tent(n, 1.25, 4.2, 1106)
def netentw(n): return tent(n, 1.75, 4.0, 1107)
def taltent(n):
    """Talrendis Point's tent: pale canvas over a bent ridge, tied back at the mouth, a bedroll and a lantern within."""
    k = Elf(n, 1108); C = P('#c8bea4', '#e0d8c0', 0.9, 0.16, var='#b8ae96'); L = 1.7
    def sec(y, w, h): return [(-w, y, 0), (-w * 0.9, y, h * 0.42), (-w * 0.52, y, h * 0.8), (0, y, h), (w * 0.52, y, h * 0.8), (w * 0.9, y, h * 0.42), (w, y, 0)]
    S = [sec(-L, 1.35, 2.1), sec(-0.5, 1.3, 2.0), sec(0.7, 1.25, 1.9), sec(L, 1.1, 1.6), sec(L + 0.5, 0.6, 0.6)]; v = [p for s in S for p in s]; f = [[7 * j + i, 7 * j + i + 1, 7 * j + i + 8, 7 * j + i + 7] for j in range(4) for i in range(6)]; k.sheet(v, f, C); k.sheet(S[-1], [list(range(7))], C)
    for s in S[:4]: k.tube([(x * 1.02, y, z * 1.02) for x, y, z in s], 0.045, EBEAM, n=4)
    for s in (-1, 1): k.sheet([(s * 1.33, -L, 0.02), (s * 0.7, -L - 0.12, 0.05), (s * 0.75, -L - 0.08, 1.3), (s * 0.7, -L, 1.68), (s * 1.2, -L, 0.88)], [[0, 1, 2, 3, 4]], C); k.ring(0.1, 1.0, 0.07, (s * 0.8, -L - 0.1), n=6, paint=CLOTHR); [k.tube([(s * w * 0.9, y, 1.0), (s * (w + 0.7), y, 0)], 0.022, P('#8a8068', '#a09478'), n=3) for y, w in ((-L, 1.35), (0.7, 1.25))]
    k.tube([(0, -L - 0.4, 2.12), (0, L + 0.1, 1.68)], 0.06, EBEAM, n=5); k.box((0.75, 1.6, 0.14), (0.45, 0.3, 0), paint=CLOTHV); k.cyl(0.17, 0.17, 0.7, (0.1, 1.0, 0.25), rot=(0, 90, 0), n=8, paint=SILVERC); k.globe(-0.6, -0.7, 0.32); k.box((1.6, 0.8, 0.03), (0, -L - 0.35, 0), paint=CLOTHR); k.box((1.5, 0.12, 0.05), (0, -L - 0.6, 0), paint=HAYG)
    return k

def well(n, ornate, seed):
    """The moonwell: a ring of grey boulders heaped round lit water, stepping stones up one side (and, `ornate`, the carved gates of posts and yokes about it)."""
    k = Elf(n, seed); R = 1.75
    for i in range(13): a = i / 13 * math.tau + 0.1; q = k.r.uniform(0.5, 0.75); k.rock(q, (math.cos(a) * (R + 0.25), math.sin(a) * (R + 0.25), 0), scale=(1.1, 1.0, k.r.uniform(0.75, 1.15)), paint=RUNEST, rough=0.25)
    for i in range(9): a = i / 9 * math.tau; k.rock(k.r.uniform(0.3, 0.42), (math.cos(a) * (R + 0.85), math.sin(a) * (R + 0.85), 0), paint=RUNEST)
    k.cyl(R + 0.2, R + 0.1, 0.42, (0, 0, 0), n=16, paint=RUNEST); k.cyl(R, R, 0.05, (0, 0, 0.42), n=18, paint=WELL)
    for x, y, r in ((0.5, -2.75, 0.45), (-0.25, -2.5, 0.4)): k.cyl(r, r * 0.9, 0.22, (x, y, 0), n=8, paint=OLDSTONE.trim)
    for x, y, h in ((-1.9, -1.2, 1.35), (2.0, 0.6, 1.1)): k.menhir(x, y, h, 0.7, turn=20 if x < 0 else -30, S=RUNEST)
    if ornate: k.torii(-0.7, 2.2, 3.1, 1.7, 15, paint=RUSTW, beam=RUSTW); k.torii(2.1, -0.9, 2.3, 1.1, -65, paint=RUSTW, beam=RUSTW); k.torii(-2.35, 0.7, 2.0, 1.0, 70, paint=RUSTW, beam=RUSTW)
    k.bush(-1.6, -2.1, 0.35); k.bush(1.9, 1.9, 0.4); return k
def newell(n): return well(n, True, 1109)
def newellp(n): return well(n, False, 1110)
def nemoongate(n): k = Elf(n, 1111, OLDSTONE); moongate(k, 0, 0, 3.7, RUSTW, w=2.3); return k

def nestall(n, C=None):
    """The awning by the road: pale bent posts on stone feet, a dark cloth stretched between them hemmed in stripes, bronze bosses, a moon ring at the peak; a
    counter of bows, bread and moonberry wine under it."""
    k = Elf(n, 1112, OLDSTONE); W = P('#b09468', '#c8ac7e', 0.75, 0.25, var='#9c8258')
    for sx in (-1, 1):
        for y in (-1.25, 1.1): k.cyl(0.24, 0.2, 0.4, (sx * 1.75, y, 0), n=8, paint=k.st.trim); k.tube([(sx * 1.75, y, 0.3), (sx * 1.7, y, 1.6), (sx * 1.55, y, 2.3), (sx * 0.9, y, 2.85), (0, y, 3.05)], [0.15, 0.12, 0.12, 0.12, 0.13], W, n=6); k.ball(0.15, (sx * 1.6, y - 0.12 * (1 if y < 0 else -1), 2.25), scale=(1, 0.5, 1), paint=BRONZEC, sub=1)
    sec = [(-2.0, 1.95), (-1.62, 2.3), (-0.95, 2.82), (0, 3.02), (0.95, 2.82), (1.62, 2.3), (2.0, 1.95)]; ys = [-1.55, -0.7, 0.3, 1.4]; sag = [0, 0.16, 0.16, 0]
    v = [(x, y, z + 0.06 - g) for y, g in zip(ys, sag) for x, z in sec]; f = [[7 * j + i, 7 * j + i + 1, 7 * j + i + 8, 7 * j + i + 7] for j in range(3) for i in range(6)]; k.sheet(v, f, CLOTHD)
    for y in (-1.55, 1.4): k.tube([(x, y, z + 0.06) for x, z in sec], 0.06, CLOTHR, n=4); 
    for sx in (-1, 1):
        for i, p in enumerate((CLOTHR, SILVERC, CLOTHR)): k.tube([(sx * (1.95 - i * 0.16), -1.5, 2.06 + i * 0.13), (sx * (1.95 - i * 0.16), 1.35, 2.06 + i * 0.13)], 0.055, p, n=4)
        k.sheet([(sx * 1.35, -1.5, 2.55), (sx * 1.62, -1.5, 2.25), (sx * 1.66, -1.48, 1.15), (sx * 1.3, -1.48, 1.25)], [[0, 1, 2, 3]], CLOTHR); k.box((0.36, 0.05, 0.1), (sx * 1.48, -1.5, 1.35), paint=HAYG)
    k.ball(0.17, (0, -1.4, 3.05), scale=(1, 0.5, 1), paint=BRONZEC, sub=1); k.tube([(0, -1.35, 3.05), (0, -1.35, 3.4)], 0.05, W, n=5); k.tube([(math.cos(t) * 0.24, -1.35, 3.62 + math.sin(t) * 0.24) for t in [math.radians(110 + 32 * i) for i in range(11)]], 0.05, BRONZEC, n=5); k.globe(1.35, -1.35, 1.0, GLOW, 1.0)
    k.box((2.7, 0.8, 0.12), (0, -0.55, 0.82), paint=EBEAM); [k.box((0.2, 0.6, 0.82), (s * 1.1, -0.55, 0), paint=EPALE) for s in (-1, 1)]; k.sheet([(-0.6, -0.97, 0.96), (0.6, -0.97, 0.96), (0.6, -1.0, 0.25), (0, -1.0, 0.08), (-0.6, -1.0, 0.25)], [[0, 4, 3, 2, 1]], CLOTHV); k.sheet([(-0.6, -0.96, 0.96), (0.6, -0.96, 0.96), (0.6, -0.15, 0.96), (-0.6, -0.15, 0.96)], [[0, 1, 2, 3]], CLOTHV)
    for x, h, p in ((-1.0, 0.42, BOTTLE), (-0.8, 0.36, CLAYP), (-0.95, 0.3, CLAYP)): k.lathe([(0.09, 0), (0.12, h * 0.4), (0.05, h * 0.75), (0.06, h)], (x, -0.4 - h * 0.6, 0.94), 7, p)
    for i in range(4): k.ball(0.12, (0.05 + 0.2 * (i % 2), -0.45 - 0.2 * (i // 2), 1.04), scale=(1.4, 1, 0.8), paint=BRONZEC, sub=1)
    k.lathe([(0.25, 0), (0.3, 0.16)], (0.95, -0.55, 0.94), 9, EPALE); [k.ball(0.09, (0.95 + math.cos(a) * 0.13, -0.55 + math.sin(a) * 0.13, 1.12), paint=WINGV, sub=1) for a in (0, 1.3, 2.6, 3.9, 5.2)]
    crate(k, -1.2, 0.75, 0.7, 10); crate(k, -0.45, 0.85, 0.55, -8); k.box((1.3, 0.1, 1.3), (0.9, 1.0, 0.2), paint=EBEAM); [k.tube([(0.5 + i * 0.4, 0.9, 0.3), (0.35 + i * 0.4, 0.88, 0.85), (0.5 + i * 0.4, 0.9, 1.4)], 0.04, EPALE, n=4) for i in range(3)]; return k

def crate(k, x, y, s, turn=0, z=0):
    """An elven crate: dark boards, pale bowed corner straps, a moon on its side."""
    m = k.mark(); k.box((s * 1.35, s, s * 0.75), (0, 0, 0), paint=EWOOD_V); k.box((s * 1.42, s * 1.06, 0.07), (0, 0, s * 0.75), paint=EBEAM); [k.box((0.1, s * 1.08, s * 0.76), (q * s * 0.52, 0, 0), paint=EPALE) for q in (-1, 1)]; k.cyl(s * 0.17, s * 0.17, 0.05, (0, -s * 0.5, s * 0.38), rot=(90, 0, 0), n=9, paint=SILVERC); k.group(m, rot=(0, 0, turn)); k.group(m, loc=(x, y, z))
def pot(k, x, y, h, p=CLAYP, z=0):
    k.lathe([(h * 0.2, 0), (h * 0.34, h * 0.3), (h * 0.36, h * 0.55), (h * 0.2, h * 0.8), (h * 0.18, h * 0.88), (h * 0.27, h)], (x, y, z), 10, p); k.disc(h * 0.19, (x, y, z + h * 1.01), n=10, paint=VOID); [k.ring(h * q, z + h * t, h * 0.05, (x, y), n=10, paint=BRONZEC) for q, t in ((0.365, 0.4), (0.375, 0.52))]
def nepots(n): k = Elf(n, 1113); pot(k, -0.45, 0.1, 1.25); pot(k, 0.35, 0.25, 0.95, P('#5a5078', '#746a94', 0.7, 0.25)); pot(k, 0.1, -0.45, 0.7); k.bush(0.75, -0.2, 0.2); return k
def necrates(n):
    k = Elf(n, 1114); crate(k, -0.35, 0.1, 0.85, 8); crate(k, -0.3, 0.1, 0.6, -12, 0.7); crate(k, 0.75, -0.25, 0.6, 30)
    k.lathe([(0.3, 0), (0.4, 0.45), (0.3, 0.95)], (0.65, 0.55, 0), 10, EWOOD_V); [k.ring(q, z, 0.09, (0.65, 0.55), n=10, paint=EPALE) for q, z in ((0.35, 0.12), (0.41, 0.42), (0.35, 0.74))]; k.disc(0.27, (0.65, 0.55, 0.955), n=10, paint=EBEAM); return k
def nelamp(n, light=GLOW):
    """The lantern post: carved wood curling over like a fern's tip, a globe of moonlight hung in it, and a ring of stones at its foot."""
    k = Elf(n, 1115); k.tube([(0, 0, 0), (0.04, 0, 0.7), (-0.02, 0, 1.4), (0.08, 0, 1.95), (0.36, 0, 2.2), (0.62, 0, 2.05), (0.6, 0, 1.85)], [0.15, 0.11, 0.1, 0.09, 0.08, 0.06, 0.03], EWOOD_V, n=6); [k.ring(0.15 - 0.015 * i, 0.35 + 0.5 * i, 0.09, (0.02, 0), n=7, paint=EPALE) for i in range(3)]; k.tube([(0.06, 0, 1.3), (0.3, 0, 1.55), (0.32, 0, 1.75)], [0.05, 0.04, 0.02], EWOOD_V, n=4); k.globe(0.6, 0, 1.6, light, 1.25)
    for i in range(5): a = i / 5 * math.tau; k.rock(0.16, (math.cos(a) * 0.24, math.sin(a) * 0.24, 0), paint=RUNEST)
    return k
def felamp(n): return nelamp(n, Paint('#c8f070', dark=1.0, glow=('#90c030', 0.3)))
def nestonelamp(n):
    """The low stone lantern: a pillar, an open lit house on it under a peaked hood."""
    k = Elf(n, 1116, CARVED); st = k.st; k.box((0.62, 0.62, 0.18), (0, 0, 0), paint=st.foot); k.cyl(0.2, 0.16, 0.6, (0, 0, 0.16), n=8, paint=st.tones[0]); k.box((0.55, 0.55, 0.12), (0, 0, 0.74), paint=st.trim); k.box((0.3, 0.3, 0.34), (0, 0, 0.86), paint=GLOW); [k.box((0.1, 0.1, 0.36), (x * 0.19, y * 0.19, 0.86), paint=st.tones[1]) for x in (-1, 1) for y in (-1, 1)]; k.cyl(0.52, 0.12, 0.3, (0, 0, 1.2), n=4, rot=(0, 0, 45), paint=st.tones[2]); [k.tube([(x * 0.2, y * 0.2, 1.36), (x * 0.36, y * 0.36, 1.22), (x * 0.45, y * 0.45, 1.34)], 0.05, st.trim, n=4) for x in (-1, 1) for y in (-1, 1)]; k.ball(0.11, (0, 0, 1.58), paint=st.trim, sub=1); return k
def nebench(n):
    """A garden bench: a bowed seat and back of pale wood between curled ends on stone feet."""
    k = Elf(n, 1117, CARVED); [k.box((1.9, 0.15, 0.08), (0, -0.2 + i * 0.18, 0.45), paint=EWOOD_V if i % 2 else EBEAM) for i in range(3)]; [k.tube([(-0.95, 0.28, z), (0, 0.36, z + 0.12), (0.95, 0.28, z)], 0.05, EBEAM, n=5) for z in (0.72, 0.92)]
    for s in (-1, 1): k.box((0.3, 0.6, 0.45), (s * 0.75, 0, 0), paint=k.st.trim, taper=0.85); k.tube([(s * 0.95, 0.32, 0.4), (s * 1.0, 0.36, 1.0), (s * 1.05, 0.2, 1.2), (s * 1.05, 0.02, 1.08), (s * 1.02, 0.08, 0.95)], [0.09, 0.08, 0.07, 0.06, 0.03], EBEAM, n=5); k.tube([(s * 0.98, 0.3, 0.72), (s * 1.0, -0.25, 0.75), (s * 1.0, -0.35, 0.45)], 0.06, EBEAM, n=5)
    k.lathe([(0.12, 0), (0.17, 0.12), (0.08, 0.26)], (0.55, 0, 0.53), 8, CLAYP); return k
def nefount(n):
    """The elves' bird-bath of a fountain: a fluted foot, a broad leaf-edged bowl of lit water, a moon rising from it."""
    k = Elf(n, 1118, CARVED); st = k.st; k.cyl(1.0, 0.95, 0.2, (0, 0, 0), n=10, paint=st.foot); k.lathe([(0.55, 0.18), (0.36, 0.4), (0.26, 0.9), (0.38, 1.05)], (0, 0, 0), 10, st.tones[0]); k.lathe([(0.36, 1.0), (0.85, 1.25), (0.98, 1.45), (0.86, 1.46)], (0, 0, 0), 14, st.trim); k.disc(0.8, (0, 0, 1.475), n=14, paint=WELL)
    for i in range(7): a = i / 7 * math.tau; k.tube([(math.cos(a) * 0.5, math.sin(a) * 0.5, 1.1), (math.cos(a) * 0.95, math.sin(a) * 0.95, 1.3), (math.cos(a) * 1.08, math.sin(a) * 1.08, 1.62)], [0.1, 0.09, 0.02], st.tones[1], n=5)
    k.tube([(0, 0, 1.4), (0, 0, 1.8)], 0.08, st.trim, n=6); k.tube([(math.cos(t) * 0.26, 0, 2.05 + math.sin(t) * 0.26) for t in [math.radians(135 + 27 * i) for i in range(11)]], [0.02 + 0.07 * math.sin(math.pi * i / 10) for i in range(11)], SILVERC, n=5); return k
def nerune(n):
    """Carved rune stones: a broad humped one, a tall leaning one, a small round one, their spirals cut deep."""
    k = Elf(n, 1119); k.menhir(-0.5, 0.15, 1.15, 1.25, 8, S=RUNEST); k.menhir(0.6, 0.3, 1.9, 0.75, -14, S=RUNEST); k.menhir(0.35, -0.6, 0.7, 0.65, 20, S=RUNEST); k.bush(-1.1, -0.2, 0.25); return k
def netotem(n):
    """The warning post: a carved owl over a banded shaft on a flared foot."""
    k = Elf(n, 1120); W = RUSTW; k.lathe([(0.52, 0), (0.42, 0.25), (0.38, 0.5), (0.4, 0.95), (0.44, 1.05), (0.3, 1.12), (0.27, 1.5), (0.33, 1.9), (0.31, 2.25), (0.15, 2.45)], (0, 0, 0), 9, W); [k.ring(q, z, 0.1, n=9, paint=EPALE) for q, z in ((0.46, 0.3), (0.45, 0.93), (0.31, 1.3))]
    for s in (-1, 1): k.cyl(0.13, 0.13, 0.08, (s * 0.14, -0.27, 2.0), rot=(90, 0, 0), n=8, paint=EPALE); k.cyl(0.06, 0.06, 0.1, (s * 0.14, -0.3, 2.0), rot=(90, 0, 0), n=6, paint=GLOW); k.tube([(s * 0.14, -0.1, 2.25), (s * 0.27, -0.12, 2.45), (s * 0.32, -0.05, 2.7)], [0.1, 0.07, 0.01], W, n=5); k.tube([(s * 0.36, 0, 1.75), (s * 0.55, 0.02, 1.4), (s * 0.45, 0, 1.15)], [0.08, 0.1, 0.02], EPALE, n=5, flat=(0.5, 1.2))
    k.cyl(0.07, 0.01, 0.2, (0, -0.32, 1.88), rot=(120, 0, 0), n=5, paint=BRONZEC); return k
def neroost(n):
    """A hippogryph's roost: a scalloped stone trough of straw, a feather or two, an egg."""
    k = Elf(n, 1121, Stone('#7a5e5c', '#6c5250', '#886a66', '#987a74', '#5a4442', '#403230')); st = k.st; N = 9
    k.lathe([(0.95, 0), (1.2, 0.35), (1.3, 0.55), (1.12, 0.56), (1.0, 0.35)], (0, 0, 0), N * 2, st.tones[0]); [k.box((0.24, 0.5, 0.72), (math.cos(a) * 1.17, math.sin(a) * 1.17, 0), rot=(0, -12, math.degrees(a)), paint=st.trim, taper=0.8) for a in (i / N * math.tau for i in range(N))]; k.ball(1.02, (0, 0, 0.42), scale=(1, 1, 0.22), paint=HAYG, sub=2, jitter=0.1)
    for i in range(18): a = k.r.random() * math.tau; q = k.r.uniform(0.6, 1.1); k.tube([(math.cos(a) * q, math.sin(a) * q, 0.55), (math.cos(a + 0.5) * (q + 0.25), math.sin(a + 0.5) * (q + 0.25), k.r.uniform(0.5, 0.8))], [0.035, 0.012], HAYG, n=3)
    k.ball(0.2, (0.25, -0.2, 0.72), scale=(1, 1, 1.3), paint=P('#7ca0a0', '#a4c4c0', 0.8, 0.3), sub=2); [k.sheet([(x, y, 0.68), (x + 0.1, y + 0.2, 0.74), (x + 0.32, y + 0.42, 0.95), (x + 0.12, y + 0.4, 0.8)], [[0, 1, 2, 3]], ETEAL.rows[0]) for x, y in ((-0.6, 0), (-0.2, 0.3))]; return k
def wheel(k, x, y, r, turn=0):
    m = k.mark(); k.cyl(r, r, 0.1, (-0.05, 0, r), rot=(0, 90, 0), n=14, paint=EBEAM); k.cyl(r * 0.82, r * 0.82, 0.12, (-0.06, 0, r), rot=(0, 90, 0), n=14, paint=VOID); [k.box((0.14, 0.08, r * 1.7), (0, 0, 0), paint=EPALE) if 0 else k.tube([(0, -math.cos(a) * r * 0.86, r - math.sin(a) * r * 0.86), (0, math.cos(a) * r * 0.86, r + math.sin(a) * r * 0.86)], 0.06, EPALE, n=4) for a in (0, math.pi / 3, 2 * math.pi / 3)]; k.cyl(0.13, 0.1, 0.24, (-0.12, 0, r), rot=(0, 90, 0), n=8, paint=BRONZEC); k.group(m, loc=(x, y, 0))
def necart(n):
    """The elves' cart: a boat-like body of curved boards on two moon-hubbed wheels, a cloth hood hooped over it, curled shafts."""
    k = Elf(n, 1122); [k.sheet([(s * 0.55, -0.95, 0.62), (s * 0.55, 0.95, 0.62), (s * 0.8, 1.15, 1.2), (s * 0.8, -1.1, 1.2)], [[0, 1, 2, 3]], EWOOD_V) for s in (-1, 1)]; k.box((1.15, 2.0, 0.12), (0, 0, 0.56), paint=EBEAM); [k.prism([(-0.55, 0.62), (0.55, 0.62), (0.8, 1.2), (-0.8, 1.2)], y - 0.05, y + 0.05, EWOOD_V) for y in (-0.98, 1.05)]
    [k.tube([(s * 0.82, -1.35, 1.38), (s * 0.82, -0.9, 1.22), (s * 0.82, 0.9, 1.22), (s * 0.82, 1.4, 1.45)], 0.07, EBEAM, n=5) for s in (-1, 1)]; wheel(k, -0.95, 0.1, 0.55); wheel(k, 0.95, 0.1, 0.55)
    A = [(math.cos(t) * 0.78, 1.2 + math.sin(t) * 0.85) for t in [math.pi * i / 8 for i in range(9)]]; v = [(x, y, z) for y in (-0.35, 1.05) for x, z in A]; f = [[i, i + 1, i + 10, i + 9] for i in range(8)]; k.sheet(v, f, CLOTHV); [k.tube([(x * 1.02, y, z * 1.005) for x, z in A], 0.05, SILVERC, n=4) for y in (-0.35, 0.35, 1.05)]
    [k.tube([(s * 0.5, -0.9, 0.6), (s * 0.5, -1.7, 0.5), (s * 0.42, -2.3, 0.2), (s * 0.42, -2.5, 0.1)], [0.07, 0.06, 0.05, 0.03], EBEAM, n=5) for s in (-1, 1)]; crate(k, -0.2, -0.6, 0.5, 15, 0.65); pot(k, 0.42, -0.65, 0.6, z=0.65); k.globe(0.8, -1.4, 1.2, GLOW, 0.9); return k
def nerail(n):
    """Their road's rail: round-headed posts with two bowed rails slung between them."""
    k = Elf(n, 1123); W = P('#a08c6c', '#b8a280', 0.75, 0.28, var='#8e7a5e')
    for x in (-1.7, 0, 1.7): k.cyl(0.18, 0.16, 1.05, (x, 0, 0), n=8, paint=W); k.ring(0.2, 0.75, 0.12, (x, 0), n=8, paint=EBEAM); k.ball(0.19, (x, 0, 1.08), scale=(1, 1, 0.8), paint=EWOOD_V, sub=1)
    [k.tube([(x, 0, z), (x + 0.85, 0, z - 0.14), (x + 1.7, 0, z)], 0.07, W, n=5, flat=(0.6, 1.3)) for x in (-1.7, 0) for z in (0.5, 0.85)]; return k
def neglaive(n):
    """A glaive thrower: a low bronze-wheeled carriage between two violet wings swept back and up, a three-bladed glaive in its throat."""
    k = Elf(n, 1124); k.prism([(-0.4, 0.4), (0.4, 0.4), (0.55, 0.8), (0.3, 1.0), (-0.3, 1.0), (-0.55, 0.8)], -1.5, 1.4, BRONZEC); k.tube([(0, -1.4, 0.75), (0, -2.0, 0.7), (0, -2.3, 0.95)], [0.32, 0.22, 0.05], STEELW, n=6); [wheel(k, s * 0.75, y, r) for s in (-1, 1) for y, r in ((-0.9, 0.42), (0.9, 0.5))]
    for s in (-1, 1):
        sp = [[Vector((s * 0.4, -0.95 + 0.5 * i, 0.95)), Vector((s * (1.75 - 0.2 * i), 0.0 + 0.6 * i, 1.2 + 0.17 * i)), Vector((s * (2.35 - 0.42 * i), 1.3 + 0.55 * i, 1.75 + 0.32 * i))] for i in range(4)]; [k.tube(q, [0.09, 0.07, 0.015], SILVERC, n=4) for q in sp]
        for i in range(3):  # (the violet skin slung from spar to spar)
            u, w = sp[i], sp[i + 1]; dip = Vector((0, 0, -0.1)); k.sheet([u[0], u[1], u[2], (u[2] + w[2]) / 2 + Vector((-s * 0.2, -0.35, -0.12)), w[2], w[1], w[0], (u[1] + w[1]) / 2 + dip], [[0, 1, 7], [1, 2, 3, 7], [3, 4, 5, 7], [5, 6, 7], [6, 0, 7]], WINGV)
        k.ball(0.14, (s * 0.35, -1.55, 1.0), paint=PINKLIT, sub=1)
    k.cyl(0.28, 0.28, 0.12, (0, -0.4, 1.12), n=10, paint=BRONZEC); [k.sheet([(math.cos(a) * 0.2, -0.4 + math.sin(a) * 0.2, 1.3), (math.cos(a + 0.35) * 0.65, -0.4 + math.sin(a + 0.35) * 0.65, 1.32), (math.cos(a + 1.0) * 1.05, -0.4 + math.sin(a + 1.0) * 1.05, 1.3), (math.cos(a + 0.8) * 0.35, -0.4 + math.sin(a + 0.8) * 0.35, 1.3)], [[0, 1, 2, 3]], STEELW) for a in (0, 2.094, 4.189)]; return k
def netarget(n):
    """An archer's target: a coiled straw butt on a tripod, arrows in it, a quiver by."""
    k = Elf(n, 1125); m = k.mark(); [k.cyl(r, r, 0.14 + 0.02 * i, (0, 0.07 + 0.01 * i, 0), rot=(90, 0, 0), n=16, paint=p) for i, (r, p) in enumerate(((0.8, HAYG), (0.62, CLOTHR), (0.46, CLOTHT), (0.3, CLOTHR), (0.14, HAYG)))]; [k.tube([(x, -0.1, z), (x * 1.1, -0.65, z + 0.05)], 0.02, EPALE, n=3) for x, z in ((0.1, 0.05), (-0.2, 0.25), (0.35, -0.2))]; k.group(m, rot=(-10, 0, 0)); k.group(m, loc=(0, 0, 1.25))
    [k.tube([(s * 0.3, 0.2, 1.95), (s * 0.7, -0.05, 0)], 0.06, EBEAM, n=5) for s in (-1, 1)]; k.tube([(0, 0.2, 1.95), (0, 0.95, 0)], 0.06, EBEAM, n=5); k.cyl(0.14, 0.17, 0.6, (0.95, -0.2, 0), rot=(0, 10, 0), n=7, paint=EWOOD_V); [k.tube([(0.98 + d, -0.2, 0.4), (1.04 + d, -0.2, 0.85)], 0.018, EPALE, n=3) for d in (-0.05, 0, 0.05)]; return k
def neruin(n):
    """What's left of the old elves' hall: fluted columns, one broken, one fallen, on a cracked step."""
    k = Elf(n, 1126, Stone('#8c988e', '#808c84', '#9aa49a', '#a8b2a6', '#66746c', '#4c5850')); k.box((3.8, 1.8, 0.3), (0, 0.3, 0), paint=k.st.tones[1], bevel=0.05); k.box((3.4, 1.4, 0.25), (-0.1, 0.35, 0.28), paint=k.st.trim, bevel=0.05); m = k.mark(); k.fluted(-1.2, 0.4, 2.7, 0.36); k.fluted(0.1, 0.4, 2.7, 0.36); k.box((2.4, 0.9, 0.4), (-0.6, 0.4, 3.2), paint=k.st.tones[0], bevel=0.05); k.box((2.6, 1.05, 0.16), (-0.6, 0.4, 3.58), paint=k.st.trim); k.fluted(1.3, 0.4, 1.2, 0.36, broken=True); k.group(m, loc=(0, 0, 0.5)); m = k.mark(); k.fluted(0, 0, 1.6, 0.34, broken=True, cap=False); k.group(m, rot=(88, 0, 70)); k.group(m, loc=(1.6, -1.0, 0.36)); k.bush(-1.9, -0.6, 0.35); k.ball(0.35, (-1.5, 0.3, 4.2), scale=(1.4, 1, 0.5), paint=IVYT, sub=2, jitter=0.12); return k
# Cenarion Hold's ring: violet-grey ruined walls carved in curls, and pillars of stacked rounded stones.
def pile(k, x, y, h, w=0.95):
    z = 0; i = 0
    while z < h: q = (0.62 + 0.14 * (i % 2)) * (h / 4) ** 0.4; s = w * (1.12 - 0.42 * z / h); k.box((s, s, q), (x, y, z), rot=(0, 0, k.r.uniform(-10, 10)), paint=k.st.tones[i % 3], bevel=0.16); z += q * 0.94; i += 1
def siwall(n):
    k = Elf(n, 1127, PLUMST); st = k.st; k.prism([(-2.0, 0), (2.0, 0), (2.0, 1.25), (1.2, 1.7), (0.5, 1.5), (-0.2, 1.95), (-1.0, 1.6), (-1.5, 1.8), (-2.0, 1.3)], -0.3, 0.3, st.tones[0]); k.box((4.02, 0.85, 0.35), (0, 0, 0), paint=st.foot)
    for x, s in ((-1.1, 1), (0.9, -1)): k.tube([(x + s * math.cos(i * 0.7) * (0.06 + 0.045 * i), -0.33, 0.95 + math.sin(i * 0.7) * (0.06 + 0.04 * i)) for i in range(11)], 0.05, st.trim, n=4)
    k.box((4.0, 0.7, 0.14), (0, 0, 0.42), paint=st.trim); k.rock(0.35, (0.4, -0.6, 0), paint=st.tones[1]); pile(k, -1.95, 0, 2.3, 0.75); return k
def sigate(n): k = Elf(n, 1128, PLUMST); [pile(k, s * 2.7, 0, 4.6, 1.2) for s in (-1, 1)]; [k.box((1.7, 0.7, 1.5), (s * 3.6, 0, 0), paint=k.st.tones[1], bevel=0.12) for s in (-1, 1)]; [k.globe(s * 2.7, -0.75, 1.9, GLASSW, 1.3) for s in (-1, 1)]; return k
def silamp(n):
    """The firefly lamp of Silithus: a tapering dark pylon, a caged amber light at its head."""
    k = Elf(n, 1129, PLUMST); k.box((0.6, 0.6, 0.2), (0, 0, 0), paint=k.st.foot); k.box((0.42, 0.42, 1.1), (0, 0, 0.18), paint=k.st.tones[0], taper=0.65); [k.ring(0.27 - 0.03 * i, 0.4 + 0.4 * i, 0.08, n=4, paint=EBEAM) for i in range(2)]; k.ball(0.2, (0, 0, 1.45), paint=GLASSW, sub=1); [k.tube([(x * 0.14, y * 0.14, 1.25), (x * 0.24, y * 0.24, 1.48), (x * 0.1, y * 0.1, 1.75), (0, 0, 1.85)], 0.035, EBEAM, n=4) for x in (-1, 1) for y in (-1, 1)]; return k

ALL = {**coats(nehouse), **coats(necross), **coats(neinn), **{f.__name__: (lambda n, f=f, C=C: f(n, C)) for f, C in ((neoutpost, V), (negaz, V))}, **{f.__name__: f for f in (netent, netentw, taltent, newell, newellp, nemoongate, nestall, nepots, necrates, nelamp, felamp, nestonelamp, nebench, nefount, nerune, netotem, neroost, necart, nerail, neglaive, netarget, neruin, siwall, sigate, silamp)}}
def main(all):
    for n in WANT or all: all[n](f'lm_pt_{n}').export(OUT)
if __name__ == '__main__': main(ALL)
