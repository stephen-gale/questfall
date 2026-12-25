# The Blood Pact's towns (Steve 2026-12-25: "Do a review of horde buildings and settlements. Do a census and use visual
# references"): each people's own houses, halls, watchtowers, walls and gates, after WoW's pictures (docs/horde-towns.md
# names each one's). Orcs, their iron holds in the north, the Mag'har's clay, ogres and the scouts' camps here; the tauren,
# trolls and Forsaken in lm_pact2.py. Fronts toward -Y, in metres; a wall is 4 m long, along x.
#
#   python scripts/blender/lm_pact.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from lm_draenor2 import *
from lm_orgrimar import *
import lm_draenor2, lm_orgrimar

RED_B = P('#701c13', '#86281b', 0.78, 0.2, var='#5f160e'); BLACKC = P('#1e1a1c', '#2a2426')
BRIGHT_T = [P('#8a3220', None, 0.88, 0.3, var='#742818'), P('#9a3c28', None, 0.88, 0.3, var='#803020'), P('#762a1c', None, 0.88, 0.3, var='#8a3422')]
DARK_T = [P('#54483a', None, 0.88, 0.34, var='#463c30'), P('#605244', None, 0.88, 0.34, var='#50443a'), P('#4a4036', None, 0.88, 0.34, var='#584c3e')]
RUBBLE = Stone('#96897c', '#897c70', '#a3968a', '#b0a498', '#7a6e64', '#5e544c'); RUSTSLAB = P('#6e3e2c', '#844c36', 0.75, 0.3, var='#5c3224')
GREYPLANK = P('#7c7064', '#94887a', 0.72, 0.35, var='#685e54'); PALELOG = P('#a08c6c', '#b8a484', 0.72, 0.3, var='#8c785a'); WHITEHIDE = P('#b8ac96', '#ccc0aa', 0.82, 0.2, var='#a89b84')
BLUEBOULD = Paint('#566270', top='#7c8a98', dark=0.62, blotch=0.35, var='#626a74')
R2 = math.sqrt(2)

class Pact(Legion, Orc):
    boulders = Orc.boulders
    def emblem(self, x, y, z, s=1.0, paint=BLACKC):
        """The Blood Pact's crossed tusks on a round shield, painted on a cloth at y."""
        self.prism([(x + math.cos(i / 10 * math.tau) * 0.3 * s, z + math.sin(i / 10 * math.tau) * 0.3 * s) for i in range(10)], y - 0.03, y + 0.02, paint)
        for q in (-1, 1): self.prism([(x + q * 0.2 * s, z - 0.5 * s), (x + q * 0.52 * s, z - 0.12 * s), (x + q * 0.5 * s, z + 0.5 * s), (x + q * 0.34 * s, z)], y - 0.03, y + 0.02, paint)
    def flagpole(self, x, y, h=3.6, c=RED_B, w=1.0, mark=BLACKC):
        self.cyl(0.1, 0.08, h, (x, y, 0), n=6, paint=BEAM_L); self.cyl(0.13, 0.0, 0.5, (x, y, h), n=5, paint=TUSK); self.box((w + 0.36, 0.12, 0.12), (x, y - 0.1, h - 0.3), paint=BEAM_L)
        self.prism([(x - w / 2, h - 0.25), (x + w / 2, h - 0.25), (x + w * 0.46, h * 0.4), (x + w * 0.22, h * 0.32), (x, h * 0.4), (x - w * 0.2, h * 0.3), (x - w * 0.46, h * 0.42)], y - 0.22, y - 0.15, c); self.emblem(x, y - 0.24, h * 0.7, 0.62 * w, mark)
    def batter(self, w0, w1, z0, z1, rows, cols, st=RUBBLE, at=(0, 0)):
        """A square stone tower stage, narrowing: big rough blocks bulging out of all four faces."""
        self.loft(4, [(w0 / R2, z0), (w1 / R2, z1)], st.joint, at); spots = []
        for s in range(4):
            a = s * math.pi / 2; c, q = math.cos(a), math.sin(a); f = lambda u, t: (lambda h: Vector((at[0] + c * u * h * 2 + q * h, at[1] + q * u * h * 2 - c * h, z0 + (z1 - z0) * t)))((w0 + (w1 - w0) * t) / 2)
            for i in range(rows):
                n = cols + (i % 2); e = [0] + [(j + self.r.uniform(-0.18, 0.18)) / n for j in range(1, n)] + [1]
                for j in range(n): spots.append(([f(e[j] - 0.5, i / rows), f(e[j + 1] - 0.5, i / rows), f(e[j + 1] - 0.5, (i + 1) / rows), f(e[j] - 0.5, (i + 1) / rows)], Vector((q, -c, (w0 - w1) / 2 / (z1 - z0))).normalized(), self.r.uniform(0.1, 0.2)))
        self._blocks(spots, st.tones)
    def slabroof(self, w0, w1, z0, z1, paint=RUSTSLAB): self.loft(4, [(w0 / R2, z0), (w0 * 1.02 / R2, z0 + 0.16), (w1 / R2, z1)], paint)
    def corners(self, w, z, h, out=0.4, r=0.2, band=True): [self.horn(sx * w / 2, sy * w / 2, z, h, out, r, band=band) for sx in (-1, 1) for sy in (-1, 1)]
    def slit(self, x, y, z, w=0.6, h=0.45): self.box((w, 0.2, h), (x, y, z), paint=LAMP); self.box((w + 0.26, 0.26, 0.13), (x, y, z - 0.1), paint=BEAM); self.box((w + 0.26, 0.26, 0.13), (x, y, z + h), paint=BEAM); [self.box((0.1, 0.27, h), (x + t * w, y, z), paint=BEAM) for t in (-0.5, 0, 0.5)]
    def roundme(self, f, n, at=(0, 0), off=0.0):
        """The same thing `n` times round a middle (made at its front)."""
        for i in range(n): m = self.mark(); f(i); self.group(m, rot=(0, 0, off + 360 * i / n)); self.group(m, loc=(*at, 0))
    def goods(self, spots):
        for i, (x, y) in enumerate(spots): (self.crate(x, y, 0.62, 18 * i) if i % 3 == 0 else self.barrel(x, y, 0.34) if i % 3 == 1 else self.pots([(x, y, 0.32)]))
    def awn(self, w, d, h, c=RED_B, drop=0.7, sag=0.35, at=(0, 0), turn=0, posts=BEAM_L, tips=TUSK):
        """A ragged hide slung on four poles, higher at the back."""
        m = self.mark(); N = 8; v = []; g = lambda a, b: Vector((a * w / 2 * (1 - 0.05 * (1 - b * b)), b * d / 2 * (1 - 0.06 * (1 - a * a)), h - drop * (1 - b) / 2 - sag * (1 - a * a) * (1 - 0.4 * b * b)))
        for t in (0, 0.07):
            for j in range(N + 1):
                for i in range(N + 1): p = g(i / N * 2 - 1, j / N * 2 - 1); v.append(p + Vector((0, -0.12 * (j == 0) * (i % 2), t - 0.16 * (j == 0) * (i % 2))))
        M = N + 1; K = M * M; f = [[j * M + i, j * M + i + 1, j * M + M + i + 1, j * M + M + i] for j in range(N) for i in range(N)]; f += [[K + q for q in reversed(z)] for z in f]
        rim = [i for i in range(M)] + [j * M + N for j in range(1, M)] + [N * M + i for i in range(N - 1, -1, -1)] + [j * M for j in range(N - 1, 0, -1)]; f += [[a, K + a, K + b, b] for a, b in zip(rim, rim[1:] + rim[:1])]; self.mesh(v, f, c)
        for a in (-1, 1):
            for b in (-1, 1): p = g(a, b); self.tube([(p.x * 1.06, p.y * 1.08, 0), (p.x, p.y, p.z + 0.35)], [0.11, 0.09], posts, n=6); self.cyl(0.11, 0.0, 0.32, (p.x, p.y, p.z + 0.35), n=5, paint=tips); self.tube([(p.x, p.y, p.z), (p.x * 1.22, p.y * 1.3, 0.02)], 0.03, LASH, n=4)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(*at, 0))

# ---- the orcs' towns: Razor Hill, the Crossroads, Splintertree ----
def inn():
    """The inn: three battered storeys of pale rough stone, each under a rusty slab with tusks at its corners, and on top four
    great horns with the Pact's red banners slung between them."""
    k = Pact('lm_pt_inn', 700); k.batter(6.4, 5.8, 0, 2.2, 2, 4); k.slabroof(6.7, 4.6, 2.15, 2.75); k.corners(5.9, 2.4, 1.25, 0.3, 0.2)
    k.batter(4.5, 3.3, 2.6, 4.7, 3, 3); k.loft(4, [(3.3 / R2, 4.7), (3.8 / R2, 5.2)], RUBBLE.trim); k.slabroof(4.3, 3.0, 5.2, 5.55); k.corners(3.7, 5.2, 1.5, 0.75, 0.24)
    k.batter(2.9, 2.5, 5.5, 6.3, 1, 3); k.fur(4, 2.95 / R2, 6.5, h=0.3); k.box((2.9, 2.9, 0.25), (0, 0, 6.3), paint=BEAM); k.box((2.2, 2.2, 1.7), (0, 0, 6.5), paint=BLACKC)
    def cloth(i): m = k.mark(); N = 6; v = [((a / N - 0.5) * (2.5 + 0.8 * (1 - t)) , -1.28 - 0.42 * (1 - t) - 0.1 * math.sin(a / N * math.pi), 6.35 + 2.0 * t - (0.22 * math.sin(a / N * math.pi) if t == 1 else 0) - (0.3 * (a % 2) if t == 0 else 0) + (0.4 if t == 0 and a in (0, N) else 0)) for t in (0, 0.5, 1) for a in range(N + 1)]; f = [[l * 7 + a, l * 7 + a + 1, l * 7 + 8 + a, l * 7 + 7 + a] for l in range(2) for a in range(N)]; k.mesh(v, f, RED_B); m2 = k.mark(); k.emblem(0, 0, 0, 1.15); k.group(m2, rot=(-12, 0, 0)); k.group(m2, loc=(0, -1.72, 7.35))
    k.roundme(cloth, 4); [k.tube([(sx * 1.3, sy * 1.3, 6.4), (sx * 1.62, sy * 1.62, 8.0), (sx * 1.55, sy * 1.55, 9.3), (sx * 1.15, sy * 1.15, 10.5)], [0.24, 0.24, 0.17, 0.02], TUSK, n=7) for sx in (-1, 1) for sy in (-1, 1)]
    k.roundme(lambda i: (k.slit(0, -2.2, 3.3, 0.55, 0.62), [k.slit(s * 0.5, -1.92, 4.72, 0.6, 0.3) for s in (-1, 1)]), 4)
    k.slabdoor(-3.12, 1.35, 1.75); [k.prism([(s * 1.7 - 0.36, 2.0), (s * 1.7 + 0.36, 2.0), (s * 1.7 + 0.33, 0.8), (s * 1.7, 0.55), (s * 1.7 - 0.33, 0.8)], -3.5, -3.4, RED_B) for s in (-1, 1)]; [k.emblem(s * 1.7, -3.52, 1.45, 0.42) for s in (-1, 1)]; [k.torch(s * 2.7, -4.0, 1.5) for s in (-1, 1)]; k.goods([(3.9, -1.5), (4.0, -0.6)]); return k

def warhall():
    """The barracks: an eight-sided daub hall under red tiles, a smaller flaring storey on its crown, two stone pillars at the
    door and a leaning, studded timber frame at either side."""
    k = Pact('lm_pt_warhall', 701); r = 4.1; k.loft(8, [(r * 1.02, 0), (r, 0.7)], SLAB); k.storey(8, r * 0.97, r * 1.0, 0.6, 2.9, DAUB, brace=False, over=0.1); k.fur(8, r * 1.05, 3.0); k.tiled(8, r * 1.18, 2.8, 1.5, 4.5, 4, paints=BRIGHT_T)
    k.storey(8, 1.35, 1.9, 4.3, 5.6, DAUB, over=0.35, brace=False, post=0.15); k.lamps(8, 1.65, 4.75, w=0.6, h=0.45); k.tiled(8, 2.6, 5.5, 0.35, 6.5, 3, paints=BRIGHT_T); [k.horn(x, y, 5.45, 1.1, 0.3, 0.14) for x, y in ring(8, 2.5)[::2]]; k.cap(0, 0, 6.45, 0.3)
    for s in (-1, 1): k.cyl(0.62, 0.52, 3.7, (s * 1.85, -3.95, 0), n=8, paint=RUBBLE.tones[0], rings=4, jitter=0.1); k.cyl(0.6, 0.5, 0.25, (s * 1.85, -3.95, 3.65), n=8, paint=RUBBLE.trim)
    k.box((3.2, 0.5, 0.7), (0, -3.9, 2.35), paint=BEAM); [k.stud(x, -4.15, 2.7, 0.18) for x in (-0.9, 0, 0.9)]; k.prism([(-1.1, 0), (1.1, 0), (1.1, 2.4), (-1.1, 2.4)], -4.0, -3.2, VOID); k.prism([(-0.55, 0.4), (0.55, 0.4), (0.4, 1.0), (0, 1.3), (-0.4, 1.0)], -4.05, -3.9, EMBER)
    [k.prism([(s * 0.95 - 0.2, 2.35), (s * 0.95 + 0.2, 2.35), (s * 0.95 + 0.18, 0.9), (s * 0.95, 0.7), (s * 0.95 - 0.18, 0.9)], -4.16, -4.08, RED_B) for s in (-1, 1)]
    for s in (-1, 1):
        for y in (-1.5, 1.5):
            m = k.mark(); k.box((0.5, 1.1, 4.4), (0, 0, 0), paint=BEAM, taper=0.92); [k.cyl(0.2, 0.0, 0.24, (s * 0.24, 0, 0.8 + 0.9 * i), rot=(0, 90 * s, 0), n=4, paint=STEEL) for i in range(4)]; k.group(m, rot=(0, -s * 14, 0)); k.group(m, loc=(s * 5.0, y, 0)); k.horn(s * 3.95, y, 4.2, 0.9, 0.3, 0.16, a=0 if s > 0 else math.pi)
        k.beam((s * 4.55, -2.4, 2.0), (s * 4.55, 2.4, 2.0), 0.18); k.beam((s * 4.2, -2.4, 3.4), (s * 4.2, 2.4, 3.4), 0.18)
    k.lamps(8, r * 1.0, 1.4, w=0.8, h=0.5, sides=(1, 7, 3, 5)); return k

def burrow(name='lm_pt_burrow', seed=702, top=RED_B, rock=RUBBLE.tones[0], post=WHITEHIDE, mound=BEAM):
    """The burrow: a low ring of boulders dug into a mound, dark timbers leaning on it, bound posts like tusks and a red hide over the top."""
    k = Pact(name, seed); k.cyl(3.0, 2.2, 0.8, (0, 0, 0), n=14, paint=mound, jitter=0.1); k.cyl(1.9, 1.7, 1.7, (0, 0, 0), n=12, paint=VOID)
    for i in range(12):
        a = math.radians(-90 + 30 * (i + 0.5)); k.rock(0.66, (math.cos(a) * 1.95, math.sin(a) * 1.95, 0.75), scale=(1, 1, 0.8), paint=rock, rough=0.16, sub=2) if i not in (0, 11) else None
        if i not in (0, 11): m = k.mark(); k.box((0.75, 2.0, 0.16), (0, 0, 0), paint=BEAM_L if i % 2 else BEAM, jitter=0.04); k.group(m, rot=(32, 0, math.degrees(a) + 90)); k.group(m, loc=(math.cos(a) * 2.5, math.sin(a) * 2.5, 0.55))
    k.lathe([(1.95, 1.45), (1.7, 1.85), (1.1, 2.25), (0.3, 2.45)], (0, 0, 0), 14, top, wob=lambda i, r, z: (r * (1.05 if i % 2 else 0.97), z - (0.12 * (i % 2) if z < 1.5 else 0)))
    for i in range(6):
        a = math.radians(-90 + 60 * (i + 0.5)); c, s = math.cos(a), math.sin(a); k.tube([(c * 2.35, s * 2.35, 0.3), (c * 2.1, s * 2.1, 1.5), (c * 1.75, s * 1.75, 2.6)], [0.36, 0.31, 0.24], post, n=8); k.cyl(0.25, 0.0, 0.5, (c * 1.75, s * 1.75, 2.55), n=7, paint=TUSK); [k.cyl(0.38 - 0.04 * j, 0.37 - 0.04 * j, 0.14, (c * (2.28 - 0.17 * j), s * (2.28 - 0.17 * j), 0.75 + 0.6 * j), n=8, paint=LASH) for j in range(3)]
    k.slabdoor(-2.3, 1.15, 1.35, deep=0.8); return k

def tuskhall(name, seed, tiles, stone, post, hide):
    """Kargath's and Stonard's hall: blue boulders under daub, a low roof, great tusks standing round it and bent in over the
    eaves, a gabled porch between two more."""
    k = Pact(name, seed); r = 3.7
    for z, q, n in ((0.0, 1.0, 17), (0.75, 0.96, 16)):
        for i in range(n):
            a = -90 + 360 * (i + 0.5) / n
            if abs((a + 270) % 360 - 180) < 14: continue
            a = math.radians(a); k.rock(0.72, (math.cos(a) * r * q, math.sin(a) * r * q, z), scale=(1.05, 1.05, 0.72), paint=stone, rough=0.12, sub=2)
    k.storey(8, r * 0.93, r * 1.0, 1.3, 2.8, DAUB, brace=False, over=0.45, post=0.2); k.lamps(8, r * 0.98, 1.8, w=0.7, h=0.5, sides=(1, 2, 6, 7)); k.fur(8, r * 1.04, 2.85); k.tiled(8, r * 1.24, 2.65, r * 0.2, 4.7, 5, paints=tiles); k.cyl(0.9, 0.7, 0.35, (0, 0, 4.6), n=8, paint=BEAM_L)
    for i in range(6): a = i / 6 * math.tau; k.tube([(math.cos(a) * 0.3, math.sin(a) * 0.3, 4.6), (math.cos(a) * 1.1, math.sin(a) * 1.1, 5.15)], [0.13, 0.1], BEAM_L, n=5)
    for i in range(7):
        a = math.radians(-90 + 360 / 8 * (i + 1)); c, s = math.cos(a), math.sin(a); k.tube([(c * 4.9, s * 4.9, 0), (c * 5.15, s * 5.15, 1.4), (c * 4.75, s * 4.75, 3.1), (c * 3.6, s * 3.6, 4.4), (c * 2.7, s * 2.7, 4.75)], [0.4, 0.38, 0.32, 0.2, 0.03], TUSK, n=8); [k.cyl(0.46, 0.45, 0.2, (c * (4.95 + 0.12 * j), s * (4.95 + 0.12 * j), 0.45 + 0.7 * j), n=8, paint=BAND) for j in range(2)]
    m = k.mark(); k.prism([(-1.3, 0), (1.3, 0), (1.3, 1.9), (0, 2.9), (-1.3, 1.9)], -1.0, 0.6, DAUB_D); k.pitched(1.35, 1.9, 1.25, -1.35, 0.8, Roof(*post), rows=3, over=0.35); k.prism([(-0.75, 0), (0.75, 0), (0.75, 1.0), (0.4, 1.6), (-0.4, 1.6), (-0.75, 1.0)], -1.06, 0.2, VOID); k.group(m, loc=(0, -3.75, 0))
    for s in (-1, 1): k.tube([(s * 1.9, -4.9, 0), (s * 2.1, -5.0, 1.5), (s * 1.7, -4.9, 3.0), (s * 0.75, -4.8, 4.2)], [0.36, 0.34, 0.24, 0.02], TUSK, n=8); k.prism([(s * 1.05 - 0.3, 2.2), (s * 1.05 + 0.3, 2.2), (s * 1.05 + 0.28, 0.9), (s * 1.05, 0.7), (s * 1.05 - 0.28, 0.9)], -4.92, -4.84, hide); k.torch(s * 2.9, -4.9, 1.5)
    return k

def watch(name='lm_pt_watch', seed=705, roof=GREYPLANK, wall=WHITEHIDE, stain=RED_B, flag=True):
    """The orcs' watchtower: a cabin of stained hides under a wide plank gable, up on splayed trunks skirted with broken planks."""
    k = Pact(name, seed); H = 3.5
    for sx in (-1, 1):
        for sy in (-1, 1): k.tube([(sx * 1.75, sy * 1.6, 0), (sx * 1.1, sy * 1.0, H)], [0.3, 0.24], BEAM_L, n=7); [k.cyl(0.36, 0.35, 0.18, (sx * (1.75 - 0.65 * t), sy * (1.6 - 0.6 * t), t * H), n=7, paint=LASH) for t in (0.18, 0.6)]
    for z, w in ((1.7, 1.75), (H - 0.35, 2.05)):
        def skirt(i):
            n = 5
            for j in range(n): m = k.mark(); k.box((w * 2 / n * 0.95, 0.12, k.r.uniform(0.75, 1.1)), (0, 0, -0.5), paint=roof if j % 2 else BEAM_L, jitter=0.03); k.group(m, rot=(-52, k.r.uniform(-7, 7), 0)); k.group(m, loc=((j + 0.5) / n * 2 * w - w, -w * 0.92, z))
        k.roundme(skirt, 4)
    k.box((3.4, 3.1, 0.2), (0, 0, H), paint=BEAM_L); k.loft(4, [(2.3 / R2, H + 0.15), (2.9 / R2, H + 1.6)], wall)
    k.roundme(lambda i: (k.prism([(-1.35, H + 1.62), (1.35, H + 1.62), (1.3, H + 1.25), (0.8, H + 0.85), (0.5, H + 1.2), (0.05, H + 0.7), (-0.4, H + 1.15), (-0.9, H + 0.8), (-1.3, H + 1.2)], -1.45, -1.2, stain), k.beam((1.2, -1.2, H + 0.1), (1.55, -1.55, H + 1.8), 0.12)), 4)
    k.prism([(-0.4, H + 0.2), (0.4, H + 0.2), (0.4, H + 1.2), (-0.4, H + 1.2)], -1.5, -1.0, VOID); z = H + 1.65
    for s in (-1, 1):   # (its roof: long planks up either side to a ridge from front to back)
        for j in range(6): m = k.mark(); k.box((2.35, 0.74, 0.12), (0, 0, 0), paint=roof if j % 3 else BEAM_L, jitter=0.02); k.group(m, rot=(0, s * 27, k.r.uniform(-3, 3))); k.group(m, loc=(s * 1.0, -1.95 + 0.78 * j, z + 0.42 + k.r.uniform(-0.03, 0.05)))
    k.prism([(-1.4, z), (1.4, z), (0, z + 0.75)], -1.6, 1.6, wall); k.tube([(0, -2.5, z + 1.0), (0, 2.5, z + 1.0)], 0.15, BEAM, n=6); [k.tube([(s * 2.35, y, z - 0.15), (-s * 0.35, y, z + 1.25)], 0.12, BEAM, n=5) for s in (-1, 1) for y in (-2.1, 2.1)]
    k.tube([(0.7, -2.5, 0), (0.7, -1.7, H + 0.2)], 0.07, BEAM_L, n=4); k.tube([(1.25, -2.5, 0), (1.25, -1.7, H + 0.2)], 0.07, BEAM_L, n=4); [k.box((0.7, 0.08, 0.08), (0.97, -2.5 + 0.8 * t / 8, H * t / 8), paint=BEAM_L) for t in range(1, 8)]
    if flag: k.cyl(0.07, 0.05, 1.9, (0, 0, z + 1.0), n=5, paint=BEAM); k.prism([(0.05, z + 2.8), (0.95, z + 2.6), (0.55, z + 2.3), (0.9, z + 2.0), (0.05, z + 1.9)], -0.03, 0.03, RED_B)
    return k

def stakes(name='lm_pt_stakes', seed=706, log=PALELOG, tip=TUSK, h=2.1):
    """Four metres of palisade: fat pale logs sharpened white, bound with rope."""
    k = Pact(name, seed)
    for i in range(9):
        q = h * k.r.uniform(0.84, 1.12); m = k.mark(); k.cyl(0.25, 0.23, q, (0, 0, 0), n=7, paint=log if i % 3 else P('#86725a', '#9e8a6e', 0.72, 0.3)); k.cyl(0.23, 0.0, 0.55, (0, 0, q), n=7, paint=tip); k.group(m, rot=(k.r.uniform(-4, 4), k.r.uniform(-4, 4), 0)); k.group(m, loc=(-1.78 + 0.445 * i, k.r.uniform(-0.05, 0.05), 0))
    for z in (0.55, h * 0.72): k.box((4.0, 0.56, 0.13), (0, 0, z), paint=LASH)
    return k

def gate(name='lm_pt_gate', seed=707, log=PALELOG, tip=TUSK, c=RED_B, beam=BEAM_L):
    """The palisade's gate: thick bundles of logs either side of the way in, a lashed beam and a plank awning over it, banners."""
    k = Pact(name, seed)
    for s in (-1, 1):
        for x, y, h in ((2.65, 0, 3.5), (3.15, 0.2, 2.9), (3.0, -0.35, 2.6), (3.6, 0, 2.4), (3.95, 0.05, 2.1)): k.cyl(0.3, 0.27, h, (s * x, y, 0), n=7, paint=log); k.cyl(0.27, 0.0, 0.6, (s * x, y, h), n=7, paint=tip)
        for z in (0.8, 1.9): k.box((1.7, 0.95, 0.16), (s * 3.15, 0, z), paint=LASH)
        k.prism([(s * 3.15 - 0.42, 2.7), (s * 3.15 + 0.42, 2.7), (s * 3.15 + 0.38, 1.0), (s * 3.15, 0.7), (s * 3.15 - 0.38, 1.0)], -0.85, -0.76, c); k.emblem(s * 3.15, -0.87, 1.8, 0.5); k.tusk(s * 2.35, -0.7, 1.5, (-s * 0.1, -0.5), 0.16, 1)
    k.tube([(-3.3, 0, 3.25), (3.3, 0, 3.25)], 0.19, beam, n=6)
    for i in range(7): m = k.mark(); k.box((0.72, 1.5, 0.1), (0, 0, 0), paint=GREYPLANK if i % 2 else beam, jitter=0.03); k.group(m, rot=(-16, k.r.uniform(-4, 4), k.r.uniform(-4, 4))); k.group(m, loc=(-2.16 + 0.72 * i, -0.3, 3.42))
    k.skull(0, -0.75, 3.5, 0.34); return k

def stall(name='lm_pt_stall', seed=708, c=RED_B, posts=BEAM_L, tips=TUSK):
    """The orcs' trader: a red hide slung on poles over a plank counter, wares, sacks and a rack of blades."""
    k = Pact(name, seed); k.awn(4.6, 3.2, 2.9, c, 0.55, 0.4, posts=posts, tips=tips); k.box((3.0, 0.7, 0.85), (0, -0.8, 0), paint=posts); k.box((3.3, 0.95, 0.12), (0, -0.8, 0.85), paint=GREYPLANK); k.goods([(-1.7, 0.7), (-1.0, 0.9), (1.8, 0.6), (1.2, 1.0), (2.7, -0.9)])
    k.ball(0.22, (-0.9, -0.8, 1.12), paint=GOLD, sub=2); k.box((0.5, 0.4, 0.28), (0.1, -0.8, 0.97), rot=(0, 0, 15), paint=HIDE_D); [k.cyl(0.13, 0.1, 0.4, (0.75 + 0.3 * i, -0.8, 0.97), n=7, paint=P(q, None, 0.85, 0.2)) for i, q in enumerate(('#3c6670', '#8e3a26', '#7a7a3a'))]
    for i in range(3): x = -0.6 + 0.6 * i; k.beam((x, 1.2, 0.2), (x + 0.06, 1.45, 2.0), 0.05, BEAM); k.prism([(x - 0.24, 1.4), (x + 0.32, 1.3), (x + 0.3, 2.0), (x - 0.2, 1.85)], 1.3, 1.37, STEEL)
    k.flagpole(-2.9, -1.3, 3.0, c, 0.8); return k

def zeptower():
    """The zeppelin tower of Grom'gol: a squat drum of studded timbers between four great tusks, decked at the head, a stair winding up."""
    k = Pact('lm_pt_zeptower', 709); r = 2.3; k.boulders(2.6, 12, 0.7, 22); k.storey(8, r * 1.15, r * 0.95, 0.4, 4.4, BEAM_L, brace=True, over=0.2); k.storey(8, r * 0.95, r * 1.25, 4.4, 5.6, DAUB_D, brace=False, over=0.2); k.lamps(8, r * 1.1, 4.8, w=0.7, h=0.45); k.loft(8, [(r * 1.65, 5.6), (r * 1.7, 5.9)], GREYPLANK); k.box((1.9, 3.0, 0.2), (0, -3.9, 5.65), paint=GREYPLANK); k.beam((0.7, -3.6, 5.6), (0.4, -2.0, 3.8), 0.13); k.beam((-0.7, -3.6, 5.6), (-0.4, -2.0, 3.8), 0.13)
    for i in range(4): a = math.radians(45 + 90 * i); c, s = math.cos(a), math.sin(a); k.tube([(c * 3.6, s * 3.6, 0), (c * 4.0, s * 4.0, 2.4), (c * 3.9, s * 3.9, 5.2), (c * 3.0, s * 3.0, 8.2)], [0.5, 0.46, 0.34, 0.03], TUSK, n=8); [k.cyl(0.54, 0.53, 0.24, (c * (3.65 + 0.12 * j), s * (3.65 + 0.12 * j), 0.5 + 0.9 * j), n=8, paint=BAND) for j in range(3)]; k.beam((c * 3.8, s * 3.8, 3.4), (c * 2.2, s * 2.2, 3.9), 0.13)
    k.cyl(1.2, 1.4, 1.2, (0, 0.6, 5.85), n=8, paint=DAUB); k.tiled(8, 2.0, 6.9, 0.2, 7.8, 3, at=(0, 0.6), paints=BRIGHT_T); k.slabdoor(-r * 1.1, 1.2, 1.7); [k.prism([(s * 1.55 - 0.35, 5.6), (s * 1.55 + 0.35, 5.6), (s * 1.55 + 0.3, 3.4), (s * 1.55, 3.1), (s * 1.55 - 0.3, 3.4)], -3.6, -3.52, RED_B) for s in (-1, 1)]; return k

def bivouac():
    """A scouts' shelter, as Valormok's: a red hide propped over bedrolls, a rack of spears, a small fire."""
    k = Pact('lm_pt_bivouac', 710); k.awn(4.0, 3.0, 2.4, RED_B, 1.0, 0.45, at=(0, 0.5)); [k.box((0.75, 1.9, 0.16), (x, 0.6, 0.02), rot=(0, 0, t), paint=q) for x, t, q in ((-1.0, 6, HIDE_D), (0.1, -4, HIDE_L), (1.1, 3, HIDE_D))]; [k.cyl(0.17, 0.17, 0.75, (x - 0.37, 1.5, 0.28), rot=(0, 90, 0), n=8, paint=RED) for x in (-1.0, 0.1, 1.1)]
    k.fire(0.2, -2.3, 0.75); k.beam((-2.4, -1.4, 1.2), (-1.2, -1.9, 1.2), 0.07); [k.tube([(-2.4 + 0.4 * i, -1.65 - 0.16 * i, 0), (-2.3 + 0.4 * i, -1.35 - 0.16 * i, 2.3)], 0.05, BEAM_L, n=5) for i in range(4)]; [k.cyl(0.11, 0.0, 0.45, (-2.3 + 0.4 * i, -1.35 - 0.16 * i, 2.25), n=4, paint=STEEL) for i in range(4)]; k.goods([(2.4, -1.0), (2.5, 0.0)]); return k

def warcart():
    """The orcs' supply cart, spiked wheels and a red hide over its load."""
    k = Pact('lm_pt_warcart', 711); k.cart(0, 0, 90, lambda q: (q.box((1.0, 1.6, 0.6), (0, 0, 0.7), paint=HIDE_D), q.ball(0.62, (0, 0, 1.3), scale=(0.9, 1.4, 0.6), paint=RED_B, sub=2, jitter=0.05))); k.crate(1.9, -0.6, 0.6, 20); return k
def banner():
    k = Pact('lm_pt_banner', 712); k.flagpole(0, 0, 3.8); k.boulders(0.3, 5, 0.24); return k

# ---- the iron holds: Warsong Hold, Conquest Hold, Agmar's Hammer ----
HOLD = Stone('#3e424c', '#363a44', '#484c56', '#565a64', '#2e313a', '#22242a'); HTRIM = P('#5c5a66', '#767482', 0.65, 0.25, var='#4e4c58'); HSTEEL = P('#6c6a78', '#9a98a6', 0.55, 0.2)
IRON_T = [P('#6e1f18', None, 0.88, 0.32, var='#58180f'), P('#80281e', None, 0.88, 0.32, var='#681d15'), P('#5c1a14', None, 0.88, 0.32, var='#702219')]
class Iron(Pact):
    def blade_(self, x, y, z, h, out=0.6, r=0.24, a=None): a = math.atan2(y, x) if a is None else a; c, s = math.cos(a), math.sin(a); self.tube([(x, y, z), (x + c * out, y + s * out, z + h * 0.4), (x + c * out * 0.8, y + s * out * 0.8, z + h)], [r, r * 0.85, 0.01], HSTEEL, n=5)
    def cloths(self, w, y, z, h, n=3):
        for i in range(n): x = (i + 0.5) / n * w - w / 2; q = w / n * 0.46; self.prism([(x - q, z), (x + q, z), (x + q * 0.8, z - h * 0.6), (x + q * 0.2, z - h), (x - q * 0.7, z - h * 0.7)], y - 0.06, y, RED_B)
    def spikecap(self, w, z, h=2.0, n=1):
        """The holds' crown: a slab eave, a red scaled dome of a roof, embers behind bars and steel fangs curving up round it."""
        self.loft(4, [(w * 1.18 / R2, z), (w * 1.24 / R2, z + 0.34)], HTRIM); self.tiled(4, w * 1.16 / R2, z + 0.3, w * 0.62 / R2, z + 1.05, 3, paints=IRON_T, ridge=False); self.tiled(4, w * 0.64 / R2, z + 0.98, 0.15, z + 1.4, 2, paints=IRON_T, ridge=False)
        for sx in (-1, 1):
            for sy in (-1, 1): self.blade_(sx * w * 0.58, sy * w * 0.58, z + 0.2, h, w * 0.14, w * 0.085)
        self.roundme(lambda i: self.blade_(0, -w * 0.56, z + 0.25, h * 0.45, w * 0.1, w * 0.06, a=-math.pi / 2), 4)
def irontower(name='lm_pt_irontower', seed=720, w=2.7, H=4.0):
    """Conquest Hold's watchtower: black stone narrowing up to an ember-lit head hung with red cloths, under a red crown of steel fangs."""
    k = Iron(name, seed); k.batter(w * 1.18, w, 0, H, 4, 3, HOLD); [k.box((0.42, 0.42, H + 0.1), (sx * w * 0.53, sy * w * 0.53, 0), rot=(-sy * 1.8, sx * 1.8, 0), paint=HTRIM) for sx in (-1, 1) for sy in (-1, 1)]
    k.loft(4, [(w * 1.1 / R2, H), (w * 1.14 / R2, H + 0.3)], HTRIM); k.box((w * 0.92, w * 0.92, 1.0), (0, 0, H + 0.2), paint=BLACKC); k.box((w * 0.94, w * 0.6, 0.45), (0, 0, H + 0.5), paint=EMBER); k.box((w * 0.6, w * 0.94, 0.45), (0, 0, H + 0.5), paint=EMBER)
    k.roundme(lambda i: ([k.box((0.14, 0.2, 0.8), (x * w, -w * 0.47, H + 0.3), paint=HTRIM) for x in (-0.3, -0.1, 0.1, 0.3)], k.blade_(0.6, -w * 0.57, H * 0.62, 0.8, 0.5, 0.14, a=-math.pi / 2), k.blade_(-0.6, -w * 0.57, H * 0.62, 0.8, 0.5, 0.14, a=-math.pi / 2)), 4)
    k.spikecap(w, H + 1.2, 2.1); k.cloths(w * 1.1, -w * 0.63, H + 1.3, 1.3); k.prism([(-0.78, 0), (0.78, 0), (0.78, 1.5), (0, 2.25), (-0.78, 1.5)], -w * 0.7, -w * 0.4, HTRIM); k.prism([(-0.55, 0), (0.55, 0), (0.55, 1.4), (0, 2.0), (-0.55, 1.4)], -w * 0.73, -w * 0.4, VOID); return k
def ironhold():
    """The hold itself: a broad black keep between corner piers, a tall pointed gate lit like a forge, and the red fanged crown on its roof."""
    k = Iron('lm_pt_ironhold', 721); W, D, H = 7.4, 5.6, 3.6; k.wall((-W / 2, -D / 2), (W / 2, -D / 2), 0, H, 4, 8, 0.6, True, HOLD.tones); m = k.mark(); k.box((W, D, H), (0, 0, 0), paint=HOLD.joint)
    for s in (-1, 1): k.wall((s * W / 2, -D / 2), (s * W / 2, D / 2), 0, H, 4, 6, 0.6, True, HOLD.tones)
    k.wall((-W / 2, D / 2), (W / 2, D / 2), 0, H, 4, 8, 0.6, True, HOLD.tones); k.box((W + 0.9, D + 0.9, 0.35), (0, 0, H), paint=HTRIM); k.box((W - 0.5, D - 0.5, 0.12), (0, 0, H + 0.35), paint=HOLD.tones[1])
    for sx in (-1, 1):
        for sy in (-1, 1): k.box((1.25, 1.25, H + 0.9), (sx * W / 2, sy * D / 2, 0), paint=HTRIM, taper=0.86); k.box((1.35, 1.35, 0.25), (sx * W / 2, sy * D / 2, H + 0.85), paint=HOLD.trim); k.blade_(sx * W / 2, sy * D / 2, H + 1.0, 1.9, 0.12, 0.2); [k.blade_(sx * (W / 2 + 0.55), sy * D / 2, z, 0.7, 0.45, 0.13, a=0 if sx > 0 else math.pi) for z in (1.4, 2.7)]
    k.box((2.9, 2.5, H + 1.0), (0, -D / 2 - 0.2, 0), paint=HOLD.tones[0], taper=0.94); [k.box((0.5, 0.6, H + 1.5), (s * 1.45, -D / 2 - 1.35, 0), paint=HTRIM, taper=0.85) for s in (-1, 1)]; [k.blade_(s * 1.4, -D / 2 - 1.35, H + 1.4, 1.5, 0.2, 0.16, a=0 if s > 0 else math.pi) for s in (-1, 1)]
    F = -D / 2 - 1.5; o = [(-0.95, 0), (0.95, 0), (0.95, 1.9), (0, 3.3), (-0.95, 1.9)]; k.prism([(a * 1.28, b * 1.12) for a, b in o], F - 0.08, F + 0.3, HTRIM); k.prism(o, F - 0.14, F + 0.3, EMBER); k.prism([(a * 0.82, b * 0.9) for a, b in o], F - 0.18, F + 0.3, VOID); k.prism([(-0.36, 3.05), (0.36, 3.05), (0.32, 2.1), (0, 1.8), (-0.32, 2.1)], F - 0.26, F - 0.2, RED_B); k.emblem(0, F - 0.28, 2.62, 0.4)
    m = k.mark(); k.box((3.4, 3.0, 0.9), (0, 0, 0), paint=BLACKC); k.box((3.45, 2.2, 0.5), (0, 0, 0.2), paint=EMBER); k.box((2.4, 3.05, 0.5), (0, 0, 0.2), paint=EMBER); k.roundme(lambda i: [k.box((0.16, 0.24, 0.9), (x, -1.65 if i % 2 == 0 else -1.75, 0), paint=HTRIM) for x in (-1.2, -0.6, 0, 0.6, 1.2)], 4); k.group(m, loc=(0, 0.5, H + 0.4)); m = k.mark(); k.spikecap(3.7, H + 1.3, 2.6); k.group(m, loc=(0, 0.5, 0))
    for s in (-1, 1): k.slit(s * 2.6, -D / 2 - 0.42, 1.7, 0.9, 0.6); k.prism([(s * 2.6 - 0.8, H), (s * 2.6 + 0.8, H), (s * 2.6 + 0.5, H - 0.55), (s * 2.6, H - 0.8), (s * 2.6 - 0.5, H - 0.55)], -D / 2 - 0.5, -D / 2 - 0.42, RED_B); k.torch(s * 2.2, F - 0.5, 1.6)
    return k
def ironhut():
    """Conquest Hold's small round house: a red scaled cap low over embers, steel fangs all round its rim."""
    k = Iron('lm_pt_ironhut', 722); r = 2.3; k.drum(r, r * 0.92, 0, 1.5, 2, n=12, paints=HOLD.tones); k.cyl(r * 0.8, r * 0.8, 0.5, (0, 0, 1.45), n=8, paint=EMBER); [k.box((0.2, 0.2, 0.6), (x, y, 1.4), paint=HTRIM) for x, y in ring(10, r * 0.86)]; k.loft(8, [(r * 1.24, 1.95), (r * 1.3, 2.2)], HTRIM); k.tiled(8, r * 1.2, 2.15, r * 0.5, 3.0, 3, paints=IRON_T, ridge=False); k.tiled(8, r * 0.52, 2.95, 0.15, 3.4, 2, paints=IRON_T, ridge=False)
    for x, y in ring(8, r * 1.24): k.blade_(x, y, 2.05, 1.35, 0.4, 0.17)
    k.box((1.7, 0.6, 1.95), (0, -r * 0.95, 0), paint=HTRIM); k.prism([(-0.5, 0), (0.5, 0), (0.5, 1.2), (0, 1.75), (-0.5, 1.2)], -r * 0.95 - 0.34, -r * 0.5, VOID); [k.blade_(s * 1.0, -r - 0.1, 0.3, 1.6, 0.25, 0.14, a=0 if s > 0 else math.pi) for s in (-1, 1)]; return k
def ironwall():
    """Four metres of the holds' wall: black stone between iron piers, studs along it, steel spikes on its coping."""
    k = Iron('lm_pt_ironwall', 723); k.wall((-2, 0), (2, 0), 0, 1.9, 3, 5, 0.6, True, HOLD.tones); k.box((4.0, 0.95, 0.28), (0, 0, 1.9), paint=HTRIM); k.box((0.7, 1.1, 2.3), (-2, 0, 0), paint=HTRIM, taper=0.9); k.box((0.7, 1.1, 2.3), (2, 0, 0), paint=HTRIM, taper=0.9); [k.cyl(0.13, 0.0, 1.1, (x, 0, 2.15), n=5, paint=HSTEEL) for x in (-0.8, 0.8)]
    for q in (-1, 1): [k.blade_(x, q * 0.45, 1.75, 0.5, 0.4, 0.12, a=q * math.pi / 2) for x in (-1.2, 0, 1.2)]; [k.cyl(0.18, 0, 0.2, (x, q * 0.52, z), rot=(-90 * q, 0, 0), n=4, paint=HSTEEL) for x in (-2, 2) for z in (0.8, 1.5)]
    return k
def irongate():
    """Their gate: two square studded piers and a peaked iron arch between, fanged, a shield hung in it."""
    k = Iron('lm_pt_irongate', 724)
    for s in (-1, 1): k.box((1.5, 1.6, 3.2), (s * 3.15, 0, 0), paint=HOLD.tones[0], taper=0.9); k.box((1.75, 1.85, 0.35), (s * 3.15, 0, 3.2), paint=HTRIM); [k.cyl(0.2, 0, 0.22, (s * 3.15, -0.78, z), rot=(90, 0, 0), n=4, paint=HSTEEL) for z in (0.9, 1.7, 2.5)]; k.blade_(s * 3.15, 0, 3.5, 1.3, 0.2, 0.18, a=0 if s > 0 else math.pi); k.tube([(s * 2.6, -0.1, 3.0), (s * 1.6, -0.1, 4.0), (0, -0.1, 5.0)], [0.36, 0.32, 0.26], HTRIM, n=5); k.tube([(s * 1.3, 0, 4.2), (s * 1.9, 0, 5.2), (s * 1.5, 0, 6.2)], [0.24, 0.2, 0.01], HSTEEL, n=5); k.prism([(s * 3.15 - 0.4, 3.1), (s * 3.15 + 0.4, 3.1), (s * 3.15 + 0.36, 1.5), (s * 3.15, 1.2), (s * 3.15 - 0.36, 1.5)], -1.02, -0.92, RED_B); k.emblem(s * 3.15, -1.04, 2.3, 0.45)
    k.tube([(0, -0.1, 5.0), (0, -0.1, 4.2)], 0.05, IRON, n=4); k.prism([(-0.55, 4.3), (0.55, 4.3), (0.5, 3.8), (0, 3.45), (-0.5, 3.8)], -0.2, -0.02, RED_B); return k
def ironstall(): return stall('lm_pt_ironstall', 725, P('#8a4a2c', '#a05c38', 0.75, 0.35, var='#6e3420'), BEAM_L, HSTEEL)

# ---- the Mag'har's clay towns: Garadar, Thunderlord Stronghold, Stonebreaker Hold ----
TAN = P('#b08c64', '#c6a27a', 0.78, 0.25, var='#9c7a54'); TAND = P('#84664a', '#9a7a5a', 0.72, 0.3); SWIRL = P('#7a2a1c', '#8c3424', 0.85, 0.15)
class Clay(Pact):
    def swirl(self, r, z, s):
        """A red spiral painted on a wall at the front of a round of radius r (made flat, then laid on it)."""
        pts = [(math.cos(t) * s * (1 - t / 9.5), math.sin(t) * s * (1 - t / 9.5)) for t in [i * 0.55 for i in range(15)]]; self.tube([(x, -r * math.cos(min(1.2, abs(x) / r)) - 0.03, z + y) for x, y in pts], [0.11 * s / 0.6 * (1 - i / 22) for i in range(15)], SWIRL, n=4)
    def redawn(self, r0, r1, z0, z1, n=5, gap=0.18, off=0):
        """Red cloths stretched out on beams all round."""
        for i in range(n):
            a0, a1 = math.radians(off - 90 + 360 * (i + gap / 2) / n), math.radians(off - 90 + 360 * (i + 1 - gap / 2) / n); N = 4; v = []
            for t, (r, z) in enumerate(((r0, z0), (r1, z1))):
                for j in range(N + 1): a = a0 + (a1 - a0) * j / N; q = 0.93 if t and 0 < j < N else 1; v.append((math.cos(a) * r * q, math.sin(a) * r * q, z - (0.16 * math.sin(j / N * math.pi) if t else 0)))
            f = [[j, j + 1, N + 2 + j, N + 1 + j] for j in range(N)]; self.mesh(v + [(x, y, z + 0.06) for x, y, z in v], f + [[q + 2 * N + 2 for q in reversed(g)] for g in f], RED_B)
            for a in (a0, a1): self.tube([(math.cos(a) * r0 * 0.9, math.sin(a) * r0 * 0.9, z0 - 0.12), (math.cos(a) * r1 * 1.08, math.sin(a) * r1 * 1.08, z1 + 0.1)], 0.09, BEAM_L, n=5)
def clayhall():
    """Garadar's hall: a great ring of clay open to the sky on a round of painted walls, four beams run out through it, red cloths
    slung between them, a wide low arch for a door."""
    k = Clay('lm_pt_clayhall', 730); r = 3.7; k.lathe([(r, 0), (r * 0.98, 2.1)], (0, 0, 0), 20, TAN); k.lathe([(r * 1.04, 0), (r * 1.02, 0.35)], (0, 0, 0), 20, TAND)
    v = [(r * 1.12, 2.7), (r * 1.2, 3.15), (r * 1.12, 3.6), (r * 0.94, 4.0), (r * 0.76, 4.1), (r * 0.66, 3.75), (r * 0.62, 3.1)]; n = 24; L = len(v); k.mesh([(math.cos(i / n * math.tau) * q, math.sin(i / n * math.tau) * q, z) for q, z in v for i in range(n)], [[l * n + i, l * n + (i + 1) % n, l * n + n + (i + 1) % n, l * n + n + i] for l in range(L - 1) for i in range(n)], TAN)
    k.lathe([(r * 0.98, 2.1), (r * 1.12, 2.72)], (0, 0, 0), 24, TAND); k.ring(r * 1.19, 2.95, 0.22, n=24, paint=TAND); k.ring(r * 0.64, 3.0, 0.1, n=20, paint=VOID); [k.tube([(math.cos(a) * r * 0.76, math.sin(a) * r * 0.76, 4.12), (math.cos(a + math.tau / 12) * r * 0.76, math.sin(a + math.tau / 12) * r * 0.76, 4.12)], 0.17, GREYPLANK, n=4) for a in (i / 12 * math.tau for i in range(12))]
    for i in range(14): a = (i + 0.5) / 14 * math.tau; k.tube([(math.cos(a) * r * 1.13, math.sin(a) * r * 1.13, 3.62), (math.cos(a) * r * 0.97, math.sin(a) * r * 0.97, 4.0)], [0.2, 0.03], TAND, n=4)
    for i in range(4): a = math.radians(45 + 90 * i); c, s = math.cos(a), math.sin(a); m = k.mark(); k.box((r * 0.95, 0.62, 0.55), (r * 1.0, 0, 2.35), paint=GREYPLANK); k.group(m, rot=(0, 0, 45 + 90 * i)); k.tube([(c * r * 1.24, s * r * 1.24, 0), (c * r * 1.24, s * r * 1.24, 2.5)], 0.17, BEAM_L, n=6)
    k.beam((-r * 0.66, 0, 3.3), (r * 0.66, 0, 3.3), 0.18, GREYPLANK); k.beam((0, -r * 0.66, 3.35), (0, r * 0.66, 3.35), 0.18, GREYPLANK)
    for i in range(4):
        N = 6; b0 = math.radians(-135 + 90 * i); v = []
        for t, (q, z) in enumerate(((r * 1.12, 2.75), (r * 1.42, 1.95))):
            for j in range(N + 1): a = b0 + math.pi / 2 * (0.08 + 0.84 * j / N); g = q * (1 - 0.1 * math.sin(j / N * math.pi)) if t else q; v.append((math.cos(a) * g, math.sin(a) * g, z + (0.14 * (j % 2) - 0.1 * math.sin(j / N * math.pi) + (0.45 if i == 0 and 1 < j < 5 else 0) if t else 0)))
        f = [[j, j + 1, N + 2 + j, N + 1 + j] for j in range(N)]; k.mesh(v + [(x, y, z + 0.07) for x, y, z in v], f + [[q + 2 * N + 2 for q in reversed(g)] for g in f], RED_B)
    m = k.mark(); arc = [(-1.35, 0)] + [(math.cos(math.pi - i / 8 * math.pi) * 1.35, 0.75 + math.sin(i / 8 * math.pi) * 1.1) for i in range(9)] + [(1.35, 0)]; k.prism([(a * 1.25, b * 1.17) for a, b in arc], -1.0, 1.0, TAN); k.prism(arc, -1.05, 0.9, VOID); k.tube([(a * 1.13, -1.06, b * 1.08) for a, b in arc], 0.17, GREYPLANK, n=4); k.group(m, loc=(0, -r - 0.05, 0))
    for a in (35, 145, 215, 325): m = k.mark(); k.swirl(r, 1.3, 0.55); k.group(m, rot=(0, 0, a - 270 if a > 180 else a + 90))
    [k.flagpole(s * 2.3, -r - 1.3, 2.5, SWIRL, 0.8, TUSK) for s in (-1, 1)]; k.goods([(4.6, -1.6), (4.9, -0.8), (-4.7, -1.4)]); return k
def clayhut(name='lm_pt_clayhut', seed=731, r=2.6):
    """The clay dome: smooth tan walls painted with red spirals, dark round windows, a lip at the crown with red flaps, a stake door."""
    k = Clay(name, seed); k.lathe([(r * 1.05, 0), (r * 1.04, r * 0.16), (r, r * 0.2), (r * 1.0, r * 0.5), (r * 0.88, r * 0.82), (r * 0.66, r * 1.04), (r * 0.42, r * 1.14)], (0, 0, 0), 20, TAN); k.ring(r * 1.03, r * 0.42, 0.14, n=20, paint=TAND); k.lathe([(r * 0.44, r * 1.1), (r * 0.5, r * 1.18), (r * 0.46, r * 1.3), (r * 0.3, r * 1.32)], (0, 0, 0), 14, TAND); k.ring(r * 0.26, r * 1.31, 0.05, n=10, paint=VOID)
    for i in range(3): a = 360 * i / 3 + 60; m = k.mark(); k.swirl(r * 0.99, r * 0.62, r * 0.2); k.group(m, rot=(0, 0, a + 32)); m = k.mark(); k.ball(r * 0.16, (0, -r * 0.93, r * 0.66), scale=(1, 0.5, 1), paint=VOID, sub=2); k.tube([(math.cos(t) * r * 0.17, -r * 0.99, r * 0.66 + math.sin(t) * r * 0.17) for t in (j / 10 * math.tau for j in range(11))], 0.06, TAND, n=4, cap=False); k.group(m, rot=(0, 0, a))
    k.redawn(r * 0.44, r * 0.95, r * 1.24, r * 1.12, 4, 0.45, 45); m = k.mark(); arc = [(-0.72, 0), (-0.72, 0.9), (-0.45, 1.45), (0, 1.62), (0.45, 1.45), (0.72, 0.9), (0.72, 0)]; k.prism([(a * 1.3, b * 1.14) for a, b in arc], -0.5, 0.6, TAN); k.prism(arc, -0.56, 0.3, VOID); k.tube([(a * 1.15, -0.55, b * 1.07) for a, b in arc], 0.12, BEAM_L, n=5); k.group(m, loc=(0, -r * 1.0, 0)); [k.tusk(s * 1.25, -r - 0.7, 1.5, (s * 0.35, 0), 0.14, 1) for s in (-1, 1)]; return k
def claywatch():
    """Their watchtower: a clay pot of a cabin on a great bare trunk, plank decks round it, red cloths out on poles from its rim."""
    k = Clay('lm_pt_claywatch', 732); k.lathe([(1.2, 0), (0.72, 0.8), (0.62, 2.0), (0.72, 3.2)], (0, 0, 0), 9, BEAM_L); [k.tube([(math.cos(a) * 0.9, math.sin(a) * 0.9, 0.6), (math.cos(a) * 1.7, math.sin(a) * 1.7, 0)], [0.24, 0.05], BEAM_L, n=5) for a in (0.4, 1.9, 3.3, 4.9)]
    for z, w in ((2.1, 1.75), (3.1, 2.2)): k.roundme(lambda i: (k.box((w * 1.35, 0.5, 0.17), (0.2, -w * 0.86, z), rot=(0, 3, 0), paint=GREYPLANK), k.beam((0, -w * 0.8, z), (0, -0.5, z - 0.8), 0.09)), 5, off=k.r.uniform(0, 40))
    k.cyl(2.0, 2.0, 0.16, (0, 0, 3.1), n=10, paint=GREYPLANK); m = k.mark(); k.lathe([(1.45, 0), (1.5, 0.5), (1.36, 1.1), (0.95, 1.55), (0.62, 1.7)], (0, 0, 0), 16, TAN); k.lathe([(0.64, 1.65), (0.74, 1.76), (0.66, 1.95), (0.4, 2.0)], (0, 0, 0), 12, TAND); k.ring(1.5, 0.35, 0.12, n=16, paint=TAND); k.prism([(-0.36, 0.05), (0.36, 0.05), (0.36, 0.85), (0, 1.1), (-0.36, 0.85)], -1.55, -1.0, VOID); k.redawn(0.85, 2.15, 1.5, 1.55, 4, 0.3, 45); k.group(m, loc=(0, 0, 3.25))
    k.tube([(0.5, -2.9, 0), (0.5, -1.8, 3.2)], 0.06, BEAM_L, n=4); k.tube([(1.0, -2.9, 0), (1.0, -1.8, 3.2)], 0.06, BEAM_L, n=4); [k.box((0.6, 0.07, 0.07), (0.75, -2.9 + 1.1 * t / 8, 3.2 * t / 8), paint=BEAM_L) for t in range(1, 8)]; return k
def claypavilion():
    """Shadowmoon Village's: an open round of red hides on lashed posts, bone plates leaning about it."""
    k = Clay('lm_pt_pavilion', 733); r = 3.0; k.cyl(r * 1.04, r, 0.25, (0, 0, 0), n=16, paint=GREYPLANK); k.box((2.0, 0.8, 0.8), (0, 0.6, 0.25), paint=BEAM_L); k.box((1.0, 0.42, 0.28), (0.9, -0.9, 0.75), paint=IRON, taper=1.1); k.cyl(0.4, 0.36, 0.5, (0.9, -0.9, 0.25), n=8, paint=BEAM); k.goods([(-1.5, 0.8), (-1.6, -0.1)])
    for i in range(8):
        a = (i + 0.5) / 8 * math.tau; c, s = math.cos(a), math.sin(a); k.tube([(c * r * 0.95, s * r * 0.95, 0.1), (c * r * 0.9, s * r * 0.9, 2.5)], [0.26, 0.2], BONEP, n=7); [k.cyl(0.29, 0.29, 0.1, (c * r * 0.94, s * r * 0.94, z), n=7, paint=LASH) for z in (0.8, 1.5, 2.1)]; k.tube([(c * r * 1.3, s * r * 1.3, 2.2), (c * r * 0.5, s * r * 0.5, 3.8)], 0.1, BEAM_L, n=5); k.tube([(c * r * 1.2, s * r * 1.2, 2.3), (c * r * 1.5, s * r * 1.5, 2.6), (c * r * 1.55, s * r * 1.55, 3.3)], [0.17, 0.13, 0.01], TUSK, n=6)
    k.lathe([(r * 1.3, 2.1), (r * 1.0, 2.6), (r * 0.62, 3.4), (r * 0.36, 4.1)], (0, 0, 0), 16, RED_B, wob=lambda i, a, z: (a * (1.04 if i % 2 else 0.97), z - (0.2 if i % 2 and z < 2.2 else 0))); k.lathe([(r * 0.5, 4.0), (r * 0.34, 4.4), (r * 0.1, 4.8)], (0, 0, 0), 12, SWIRL); return k

# ---- Brackenwall's ogres, Hammerfall, Flame Crest, Frostwolf ----
def ogremound():
    """The ogres' den: a round mouth between carved boulders heaped with earth, a great horned skull over it."""
    k = Pact('lm_pt_ogremound', 740); G = Paint('#6a655a', top='#8a8474', dark=0.55, blotch=0.4, var='#5a5448'); k.ball(3.5, (0, 1.2, 0.2), scale=(1.1, 0.85, 0.95), paint=Paint('#54502f', top='#6c6a3e', dark=0.6, blotch=0.4, smooth=True), sub=3, jitter=0.12); k.cave(0, -2.1, 1.5, 2.6, G, 1.6, 0.85); [k.rock(r, (x, y, z), scale=(1, 1, h), paint=G, sub=2, rough=0.3) for x, y, z, r, h in ((-3.4, -1.0, 0, 1.3, 1.1), (3.4, -0.9, 0, 1.2, 1.2), (-2.9, 1.4, 1.2, 1.1, 0.9), (2.9, 1.5, 1.3, 1.0, 0.9), (0.4, 3.6, 0.4, 1.4, 0.9))]
    k.skull(0, -2.9, 3.1, 0.75); [k.tube([(s * 0.6, -2.9, 3.7), (s * 1.7, -3.0, 4.0), (s * 2.1, -3.0, 5.0)], [0.26, 0.2, 0.02], TUSK, n=7) for s in (-1, 1)]; [k.tusk(s * 2.6, -3.2, 2.7, (-s * 0.7, 0), 0.28, 2) for s in (-1, 1)]; [k.torch(s * 3.4, -3.4, 1.7) for s in (-1, 1)]; return k
def ogrewatch():
    """Brackenwall's tower: four thick rope-bound logs, a railed deck and a wide straw cap on beams."""
    k = Pact('lm_pt_ogrewatch', 741); H = 3.0; OW = P('#7a3e24', '#92502e', 0.72, 0.35, var='#66321c')
    for sx in (-1, 1):
        for sy in (-1, 1): k.tube([(sx * 1.45, sy * 1.45, 0), (sx * 1.15, sy * 1.15, H + 1.7)], [0.36, 0.28], OW, n=8); [k.cyl(0.42, 0.41, 0.22, (sx * (1.45 - 0.1 * z), sy * (1.45 - 0.1 * z), z), n=8, paint=LASH) for z in (0.5, 1.5, 2.5)]
    k.roundme(lambda i: (k.tube([(-2.0, -1.35, 1.0), (2.0, -1.35, 1.0)], 0.16, OW, n=6), k.tube([(-2.2, -1.3, H - 0.1), (2.2, -1.3, H - 0.1)], 0.2, OW, n=6), k.tube([(-1.8, -1.6, H + 0.75), (1.8, -1.6, H + 0.75)], 0.12, OW, n=6), [k.box((0.3, 0.16, 0.9), (x, -1.6, H), rot=(0, x * 9, 0), paint=OW) for x in (-1.1, -0.4, 0.4, 1.1)]), 4); k.box((3.5, 3.5, 0.18), (0, 0, H), paint=OW)
    k.tiled(8, 2.6, H + 1.6, 0.35, H + 2.9, 3, paints=lm_orgrimar.STRAW); [k.tube([(x * 0.2, y * 0.2, H + 2.85), (x * 1.12, y * 1.12, H + 1.72)], 0.13, OW, n=5) for x, y in ring(8, 2.6)]; [k.horn(x, y, H + 1.7, 0.9, 0.5, 0.14, band=False) for x, y in ring(8, 2.7)[::2]]; k.cyl(0.4, 0.05, 0.6, (0, 0, H + 2.8), n=7, paint=OW); return k
CAMPWOOD = P('#8a7e70', '#a0948a', 0.72, 0.35, var='#766a5e'); CAMP_R = Roof('#7c7062', '#6a6056', '#544a42')
def barrack():
    """Hammerfall's: the old camp's long plank barracks, its shingles holed, a porch at one end."""
    k = Pact('lm_pt_barrack', 742); W, D, h = 3.6, 8.0, 2.1; m = k.mark(); k.box((W + 0.2, D + 0.2, 0.4), (0, 0, 0), paint=FIELD.foot); k.box((W, D, h), (0, 0, 0.1), paint=CAMPWOOD)
    for s in (-1, 1):
        for i in range(11): k.box((0.12, D / 11 * 0.92, h - 0.15), (s * (W / 2 + 0.03), -D / 2 + D * (i + 0.5) / 11, 0.2), rot=(k.r.uniform(-1, 1), 0, 0), paint=CAMPWOOD if i % 2 else GREYPLANK)
    k.pitched(W / 2, h, 1.5, -D / 2 - 0.3, D / 2 + 0.3, CAMP_R, rows=5, ends=CAMPWOOD, sag=0.14); [k.box((1.0, 0.9, 0.12), (s * 1.0, y, h + 0.72), rot=(0, s * 37, 6), paint=VOID) for s, y in ((-1, -1.6), (-1, 2.2), (1, 0.6))]; k.group(m, rot=(0, 0, 90))
    k.box((1.5, 0.3, 1.9), (0, -W / 2 - 0.05, 0.1), paint=TIMBER_D); k.box((1.05, 0.36, 1.65), (0, -W / 2 - 0.08, 0.1), paint=VOID); [k.window(x, -W / 2 - 0.08, 1.0, 0.7, 0.55, glass=VOID) for x in (-3.0, -1.7, 1.7, 3.0)]; [k.box((1.6, 0.4, 0.14 * (3 - i)), (0, -W / 2 - 0.35 - 0.35 * i, 0), paint=CAMPWOOD) for i in range(3)]; k.flagpole(1.35, -W / 2 - 0.9, 3.2, w=0.85); k.awn(2.6, 1.8, 2.0, RED_B, 0.5, 0.2, at=(-2.8, -W / 2 - 1.1)); return k
def campinn():
    """Hammerfall's inn: the keepers' two-storey plank house, a lean-to roof all round between its floors."""
    k = Pact('lm_pt_campinn', 743); W, D = 5.2, 4.4; k.box((W + 0.2, D + 0.2, 0.5), (0, 0, 0), paint=FIELD.foot); k.box((W, D, 2.3), (0, 0, 0.2), paint=CAMPWOOD); k.hip(W, D, 2.3, 1.2, CAMP_R, rows=3, tip=0.62, over=0.75); k.box((W * 0.78, D * 0.76, 2.0), (0, 0, 3.0), paint=CAMPWOOD)
    for sx in (-1, 1):
        for sy in (-1, 1): k.box((0.28, 0.28, 2.3), (sx * W / 2, sy * D / 2, 0.2), paint=TIMBER_D); k.box((0.24, 0.24, 2.0), (sx * W * 0.39, sy * D * 0.38, 3.0), paint=TIMBER_D)
    m = k.mark(); k.pitched(D * 0.38, 4.95, 1.3, -W * 0.39 - 0.4, W * 0.39 + 0.4, CAMP_R, rows=4, ends=CAMPWOOD, sag=0.1, over=0.45); k.group(m, rot=(0, 0, 90)); [k.window(x, -D * 0.38 - 0.03, 3.6, 0.62, 0.7) for x in (-1.35, -0.45, 0.45, 1.35)]; [k.window(x, -D / 2 - 0.03, 1.0, 0.7, 0.7) for x in (-1.75, 1.75)]
    k.box((1.5, 0.3, 1.95), (0, -D / 2 - 0.04, 0.1), paint=TIMBER_D); k.box((1.05, 0.36, 1.7), (0, -D / 2 - 0.06, 0.1), paint=VOID); [k.box((1.7, 0.4, 0.14 * (3 - i)), (0, -D / 2 - 0.35 - 0.35 * i, 0), paint=CAMPWOOD) for i in range(3)]; [k.flagpole(s * 2.6, -D / 2 - 1.0, 3.0, w=0.85) for s in (-1, 1)]; k.goods([(3.2, 0.2), (3.3, 1.0)]); return k
def campwatch():
    """The old camp's guard tower: a plank box on braced posts under a shingled cap, taken over with a red banner."""
    k = Pact('lm_pt_campwatch', 744); H = 3.4
    for sx in (-1, 1):
        for sy in (-1, 1): k.tube([(sx * 1.4, sy * 1.4, 0), (sx * 1.05, sy * 1.05, H + 1.6)], [0.18, 0.15], CAMPWOOD, n=5)
    k.roundme(lambda i: (k.beam((-1.35, -1.38, 0.3), (1.15, -1.18, 2.8), 0.09, CAMPWOOD), k.beam((1.35, -1.38, 0.3), (-1.15, -1.18, 2.8), 0.09, CAMPWOOD), k.box((2.5, 0.14, 0.85), (0, -1.2, H), paint=CAMPWOOD)), 4); k.box((2.6, 2.6, 0.18), (0, 0, H - 0.1), paint=TIMBER_D); k.hip(2.4, 2.4, H + 1.6, 1.1, CAMP_R, rows=3, over=0.45); k.prism([(-0.45, H + 0.7), (0.45, H + 0.7), (0.4, H - 1.1), (0, H - 1.4), (-0.4, H - 1.1)], -1.38, -1.3, RED_B); k.emblem(0, -1.4, H - 0.2, 0.55); return k
def cragden():
    """Flame Crest: a cave in a grey crag, a red hide awned out of its mouth on two great tusks."""
    k = Pact('lm_pt_cragden', 745); G = Paint('#56504e', top='#7a7270', dark=0.55, blotch=0.4, var='#464040'); [k.crag(x, y, r, h, G) for x, y, r, h in ((-2.4, 1.6, 2.0, 5.2), (2.5, 1.7, 2.0, 4.4), (0.2, 2.4, 2.2, 6.4))]; k.cave(0, -0.4, 1.35, 2.4, G, 1.4, 0.8); [k.rock(1.1, (s * 3.3, -0.9, 0), paint=G, sub=2, rough=0.3) for s in (-1, 1)]
    N = 6; v = []; [v.append(((i / N - 0.5) * (3.4 + 0.9 * t), -0.9 - 2.4 * t, 3.4 - 0.55 * t - 0.3 * math.sin(i / N * math.pi) * t - (0.18 * (i % 2) if t == 1 else 0) + d)) for d in (0, 0.07) for t in (0, 0.5, 1) for i in range(N + 1)]; M = N + 1; f = [[l * M + i, l * M + i + 1, l * M + M + i + 1, l * M + M + i] for l in range(2) for i in range(N)]; k.mesh(v, f + [[q + 3 * M for q in reversed(g)] for g in f], RED_B)
    for s in (-1, 1): k.tusk(s * 2.35, -3.3, 3.5, (-s * 0.3, 0.2), 0.3, 3); k.torch(s * 3.0, -3.0, 1.6)
    k.flagpole(3.6, -2.2, 3.4); k.goods([(-3.4, -2.2), (-3.6, -1.4)]); return k
def frosthut():
    """Frostwolf Village's hut: a dome of patched hides roped down to stakes, snow on its crown, a wolf's skull over the way in."""
    k = Pact('lm_pt_frosthut', 746); k.hut(0, 0, 2.7, 0, P('#7a5a40', '#927052', 0.75, 0.3), P('#94704e', '#ac8862', 0.75, 0.35, var='#7c5c40'), True, True, True); k.skull(0, -3.55, 2.15, 0.36)
    for i in range(6): a = math.radians(30 + 60 * i); c, s = math.cos(a), math.sin(a); k.tube([(c * 2.6, s * 2.6, 2.2), (c * 3.9, s * 3.9, 0.1)], 0.045, LASH, n=4) if abs(math.degrees(a) - 270) > 20 else None; k.cyl(0.11, 0.06, 0.6, (c * 3.9, s * 3.9, 0), n=5, paint=BEAM_L) if abs(math.degrees(a) - 270) > 20 else None
    return k
def frostkeep():
    """Frostwolf Keep: a dark hall of heavy timbers on boulders, ribbed over with tusks, its steep roof under snow, banners of blue-grey."""
    k = Pact('lm_pt_frostkeep', 747); W, D = 5.0, 6.4; DW = P('#4a3c34', '#5e4e44', 0.72, 0.3, var='#3c302a'); [k.rock(0.85, (x, y, 0), paint=BLUEBOULD, sub=2, rough=0.15) for x, y in [(s * (W / 2 + 0.1), -D / 2 + 1.2 * i) for s in (-1, 1) for i in range(6)] + [(-1.9, -D / 2), (1.9, -D / 2), (-1.4, D / 2), (0, D / 2), (1.4, D / 2)]]; k.box((W, D, 2.4), (0, 0, 0.2), paint=DW); T = Roof('#4c4240', '#403836', '#322a28'); k.pitched(W / 2, 2.5, 2.9, -D / 2 - 0.6, D / 2 + 0.4, T, rows=7, ends=DW, over=0.7)
    for y in (-D / 2 - 0.7, -0.9, 1.4):
        for s in (-1, 1): k.tube([(s * 3.7, y, 0), (s * 3.9, y, 1.6), (s * 3.0, y, 3.6), (s * 1.3, y, 5.4), (s * 0.15, y, 6.4)], [0.36, 0.34, 0.3, 0.22, 0.05], TUSK, n=7); [k.cyl(0.42, 0.41, 0.2, (s * (3.73 + 0.06 * j), y, 0.4 + 0.6 * j), n=8, paint=LASH) for j in range(2)]
    k.tube([(0.05, -3.2, 5.5), (-0.1, -1.0, 5.58), (0.08, 1.4, 5.55), (0, 3.4, 5.5)], [0.3, 0.42, 0.38, 0.3], SNOW, n=7); [k.box((1.5, 1.1, 0.16), (s * 1.15, y, 4.25), rot=(0, s * 42, 8 * s), paint=SNOW, jitter=0.12) for s, y in ((-1, 0.2), (1, 2.6), (-1, 2.9), (1, -2.0))]; F = -D / 2 - 0.02; k.prism([(-1.05, 0), (1.05, 0), (1.05, 1.7), (0, 2.8), (-1.05, 1.7)], F - 0.5, F + 0.2, SLAB); k.prism([(-0.75, 0), (0.75, 0), (0.75, 1.5), (0, 2.4), (-0.75, 1.5)], F - 0.56, F + 0.2, VOID); k.skull(0, F - 0.5, 3.1, 0.5); WB = P('#46586c', '#5a6e84', 0.8, 0.2); [k.prism([(s * 1.75 - 0.4, 3.0), (s * 1.75 + 0.4, 3.0), (s * 1.75 + 0.36, 1.1), (s * 1.75, 0.8), (s * 1.75 - 0.36, 1.1)], F - 0.3, F - 0.22, WB) for s in (-1, 1)]; [k.torch(s * 1.9, F - 1.3, 1.6) for s in (-1, 1)]; return k

ALL = { 'inn': inn, 'warhall': warhall, 'burrow': burrow, 'tuskhall': lambda: tuskhall('lm_pt_tuskhall', 703, BRIGHT_T, BLUEBOULD, ('#8a3220', '#762a1c', '#5a3a2a'), RED_B), 'boghall': lambda: tuskhall('lm_pt_boghall', 704, DARK_T, Paint('#5a6458', top='#7c8874', dark=0.6, blotch=0.35), ('#605244', '#50443a', '#3e342a'), RED_B),
    'watch': watch, 'stakes': stakes, 'gate': gate, 'stall': stall, 'zeptower': zeptower, 'bivouac': bivouac, 'warcart': warcart, 'banner': banner, 'irontower': irontower, 'ironhold': ironhold, 'ironhut': ironhut, 'ironwall': ironwall, 'irongate': irongate, 'ironstall': ironstall,
    'clayhall': clayhall, 'clayhut': clayhut, 'claywatch': claywatch, 'pavilion': claypavilion, 'ogremound': ogremound, 'ogrewatch': ogrewatch, 'barrack': barrack, 'campinn': campinn, 'campwatch': campwatch, 'cragden': cragden, 'frosthut': frosthut, 'frostkeep': frostkeep }
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
