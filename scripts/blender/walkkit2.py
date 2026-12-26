# More builders for the walkthroughs' pieces (dg_walk2.py on), beside walkkit.py's: broken masonry, workshops, market and street, study and sickroom, gardens,
# war gear. Each takes the kit, then the paints its dungeon gives it. A piece's front is -y; one that stands by a wall has its back to +y.
from walkkit import *

# ---- stone, whole and broken ----
def mural(k, stone, dark, relief, w=2.4, h=3.4, bowls=True, sign='figures'):
    """A tall arched panel of carving, with a bowl of fire either side."""
    k.box((w + 1.1, 0.5, h + 0.5), (0, 0.45, 0), paint=stone, jitter=0.03); k.box((w + 1.4, 0.7, 0.3), (0, 0.4, 0), paint=dark); k.box((w + 1.4, 0.7, 0.28), (0, 0.4, h + 0.5), paint=dark)
    k.box((w * 0.86, 0.12, h * 0.62), (0, 0.18, 0.5), paint=relief); k.cyl(w * 0.43, w * 0.43, 0.12, (0, 0.24, 0.5 + h * 0.62), rot=(90, 0, 0), n=16, paint=relief)
    k.tube([(-w * 0.47, 0.14, 0.5), (-w * 0.47, 0.14, 0.5 + h * 0.6)] + [(-C(a) * w * 0.47, 0.14, 0.5 + h * 0.62 + S(a) * w * 0.47) for a in (0.4, 0.9, 1.57, 2.2, 2.7)] + [(w * 0.47, 0.14, 0.5 + h * 0.6), (w * 0.47, 0.14, 0.5)], 0.1, dark, n=5)
    lt = tone(relief, 1.25)
    if sign == 'figures': [(k.ball(0.2, (x, 0.13, z + 0.95), scale=(1, 0.4, 1.1), paint=lt, sub=2), k.ball(0.34, (x, 0.13, z + 0.45), scale=(0.9, 0.35, 1.4), paint=lt, sub=2), k.tube([(x + 0.1, 0.1, z + 0.7), (x + 0.45, 0.08, z + 0.95)], 0.08, lt, n=4)) for x, z in ((-0.5, 0.6), (0.42, 0.75), (0, 1.65))]
    else: [k.tube([(c * 0.24 + X, 0.12, s * 0.24 + Z) for c, s, i in ring(9)] + [(0.24 + X, 0.12, Z)], 0.05, lt, n=4) for X, Z in ((0, 2.6), (-0.45, 2.0), (0.45, 2.0), (0, 1.4), (-0.45, 0.95), (0.45, 0.95))]
    if bowls:
        for q in (-1, 1): k.cyl(0.18, 0.28, 0.8, (q * (w / 2 + 0.75), -0.2, 0), n=8, paint=dark); k.cyl(0.24, 0.42, 0.28, (q * (w / 2 + 0.75), -0.2, 0.8), n=9, paint=stone); blaze(k, q * (w / 2 + 0.75), -0.2, 1.05, 0.2, 0.55, FIRE, FIRE2, n=5)
        k.lamp(0, -0.8, 7, '#ffa040')
def ruinwall(k, p, d, w=5.0, h=2.8, window=True, n=9):
    """A length of wall broken off in steps, a window arch left standing in it."""
    for i in range(n):
        x = -w / 2 + w * (i + 0.5) / n; t = h * (1 - 0.72 * (i / (n - 1)) ** 1.3) * (1 if i % 3 else 0.86) + (0.3 * h if i == n - 1 else 0); k.box((w / n * 1.02, 0.6, t), (x, 0, 0), paint=p if i % 2 else tone(p, 1.08), jitter=0.05)
        if i % 2: k.box((w / n * 0.8, 0.66, 0.24), (x, 0, t * 0.5), paint=tone(p, 1.15), jitter=0.03)
    k.box((w * 1.02, 0.8, 0.3), paint=d)
    if window: k.arch(-w * 0.18, 0, 1.3, 2.3, d, t=0.34, n=5)
    k.rubble(9, 0.7, w * 0.45, p, (0.2, 0.45), 0.3, -0.7)
def downed(k, p, d=None, r=0.55, L=3.6):
    """A column down in drums beside its stump."""
    k.col(-L * 0.62, 0.4, 3.6, r, p, d, broken=True)
    for i in range(3): k.cyl(r, r * 0.96, L * 0.27, (-L * 0.28 + i * L * 0.34, -0.3 + 0.22 * i, r * 0.92), rot=(0, 90, k.u(4, 22)), n=10, paint=p, jitter=0.04)
    k.box((r * 2.6, r * 2.6, 0.35), (L * 0.75, 0.6, 0.2), rot=(24, 12, 30), paint=d or tone(p, 1.15)); k.rubble(8, 0.6, 2.2, p, (0.15, 0.4))
def mask(k, p, eyes, trim, h=3.0, teeth=BONE, feathers=None):
    """A great carved troll's face, leant against the wall."""
    w = h * 0.7; k.box((w, 0.5, h * 0.8), (0, 0.3, 0), paint=p, bevel=0.12, taper=1.15); k.box((w * 1.2, 0.6, h * 0.16), (0, 0.2, h * 0.56), paint=tone(p, 0.8)); k.box((w * 0.24, 0.6, h * 0.36), (0, 0.0, h * 0.26), paint=tone(p, 1.15), taper=0.7)
    for q in (-1, 1): k.ball(h * 0.09, (q * w * 0.27, 0.02, h * 0.48), scale=(1.2, 0.5, 0.8), paint=eyes, sub=2); k.tube([(q * w * 0.24, -0.05, h * 0.2), (q * w * 0.36, -0.4, h * 0.26), (q * w * 0.38, -0.5, h * 0.42)], [0.13, 0.1, 0.02], teeth, n=6); k.cyl(h * 0.09, h * 0.09, 0.12, (q * w * 0.66, 0.1, h * 0.42), rot=(90, 0, 0), n=10, paint=trim)
    k.box((w * 0.62, 0.3, h * 0.12), (0, -0.02, h * 0.06), paint=BLACK); [k.box((w * 0.1, 0.34, h * 0.08), (-w * 0.22 + i * w * 0.15, -0.04, h * 0.1), paint=teeth, taper=0.6) for i in range(4)]
    if feathers: [k.tube([(x * w * 0.4, 0.3, h * 0.78), (x * w * 0.65, 0.35, h * 1.05), (x * w * 0.8, 0.4, h * 1.22)], [0.12, 0.17, 0.02], feathers, n=4, flat=(1.3, 0.3)) for x in (-1, -0.55, 0, 0.55, 1)]
def snakepost(k, p, snake, eyes, h=3.8, fire=False):
    """A square pillar with a serpent wound up it."""
    k.box((1.5, 1.5, 0.4), paint=tone(p, 0.8)); k.box((0.95, 0.95, h), (0, 0, 0.4), paint=p, jitter=0.03); k.box((1.4, 1.4, 0.35), (0, 0, h + 0.3), paint=tone(p, 1.15)); T_ = [(C(t * 0.8) * 0.78, S(t * 0.8) * 0.78, 0.35 + t * 0.2) for t in range(16)]; k.tube(T_ + [(0.9, -0.75, h * 0.92), (0.4, -1.15, h * 0.98)], [0.07 + 0.17 * min(1, i / 5) for i in range(16)] + [0.24, 0.13], snake, n=7); k.ball(0.27, (0.3, -1.15, h * 0.99), scale=(1, 1.35, 0.7), paint=snake, sub=2); [k.ball(0.06, (0.3 + q * 0.17, -1.3, h * 1.02), paint=eyes) for q in (-1, 1)]
    if fire: blaze(k, 0, 0, h + 0.65, 0.3, 0.9, FIRE, FIRE2, 7); k.lamp(0, -0.8, 8)
def totem(k, wood, paints, h=4.2, wings=True):
    """Carved heads, one on another."""
    n = 3; q = h / n
    for i in range(n):
        p = paints[i % len(paints)]; z = i * q; s = 0.62 - i * 0.06; k.cyl(s, s * 0.94, q * 0.96, (0, 0, z), n=8, paint=wood, jitter=0.03); k.box((s * 1.7, 0.3, q * 0.16), (0, -s * 0.72, z + q * 0.66), paint=p); [k.ball(0.12, (a * s * 0.45, -s * 0.98, z + q * 0.56), paint=BONE, sub=2) for a in (-1, 1)]; k.box((s * 0.9, 0.3, q * 0.13), (0, -s * 0.86, z + q * 0.2), paint=BLACK)
        if i % 2 == 0: k.tube([(0, -s * 0.8, z + q * 0.48), (0, -s * 1.7, z + q * 0.4), (0, -s * 1.85, z + q * 0.24)], [0.2, 0.13, 0.02], p, n=5)
        else: [k.tube([(a * s * 0.6, -s * 0.7, z + q * 0.2), (a * s * 0.8, -s * 1.15, z + q * 0.45)], [0.09, 0.02], BONE, n=5) for a in (-1, 1)]
    if wings: [k.box((1.5, 0.14, 0.6), (a * 1.05, 0, h * 0.74), rot=(0, -a * 14, 0), paint=paints[0]) for a in (-1, 1)]; [k.box((1.0, 0.16, 0.2), (a * 1.1, 0, h * 0.8), rot=(0, -a * 14, 0), paint=paints[-1]) for a in (-1, 1)]
def bonewall(k, stone, w=3.4, h=2.6):
    """Shelves of skulls and long bones let into the wall."""
    k.box((w, 0.8, h), (0, 0.5, 0), paint=tone(stone, 0.5)); [k.box((0.3, 1.0, h + 0.15), (q * w / 2, 0.45, 0), paint=stone) for q in (-1, 1)]; [k.box((w, 1.0, 0.16), (0, 0.45, z), paint=stone) for z in (0, h * 0.33, h * 0.66, h)]
    for j in range(3):
        for i in range(6): x = -w / 2 + 0.42 + i * (w - 0.84) / 5; z = j * h * 0.33 + 0.16; k.skull(x, 0.05, z, 0.62, rot=k.u(-16, 16)) if (i + j) % 3 else [k.cyl(0.07, 0.07, 0.7, (x + d, 0.35, z + 0.08 + e), rot=(90, 0, 0), n=6, paint=BONE) for d, e in ((-0.1, 0), (0.1, 0), (0, 0.15))]
def pylon(k, stone, dark, glow, h=3.4): k.cyl(1.2, 1.0, 0.35, n=8, paint=dark); k.cyl(0.85, 0.6, 0.6, (0, 0, 0.35), n=8, paint=stone); [k.tube([(c * 0.9, s * 0.9, 0.3), (c * 1.05, s * 1.05, 1.2), (c * 0.6, s * 0.6, 1.9)], [0.18, 0.13, 0.04], stone, n=5) for c, s, i in ring(4, 0.78)]; k.crystal(0, 0, h * 0.75, 0.42, glow, z=1.0); k.lamp(0, -0.4, 8, '#80c0ff')
def gargoyle(k, p, eyes, d=None): k.box((1.2, 1.2, 1.1), paint=d or p); k.box((1.45, 1.45, 0.2), (0, 0, 1.1), paint=tone(p, 1.15)); k.ball(0.5, (0, 0.1, 1.7), scale=(0.9, 1.1, 1), paint=p, sub=2, jitter=0.04); k.ball(0.32, (0, -0.45, 2.25), paint=p, sub=2); [(k.tube([(q * 0.2, -0.4, 2.45), (q * 0.36, -0.3, 2.85)], [0.09, 0.01], p, n=5), k.ball(0.06, (q * 0.13, -0.74, 2.28), paint=eyes), k.tube([(q * 0.3, -0.25, 1.75), (q * 0.4, -0.6, 1.3)], [0.17, 0.12], p, n=5), k.sheet([(q * 0.2, 0.35, 2.1), (q * 1.2, 0.7, 2.9), (q * 1.0, 0.6, 1.9), (q * 0.7, 0.5, 1.35)], [(0, 1, 2, 3), (3, 2, 1, 0)], tone(p, 0.8))) for q in (-1, 1)]

# ---- workshop, forge and dig ----
def minecart(k, wood, load, rails=True, over=False):
    m = k.mark(); k.box((1.6, 1.1, 0.75), (0, 0, 0.45), paint=wood, taper=1.12); k.box((1.85, 1.3, 0.1), (0, 0, 1.18), paint=IRON); [k.cyl(0.26, 0.26, 0.12, (a * 0.5, b * 0.6 + 0.06, 0.28), rot=(90, 0, 0), n=10, paint=IRON) for a in (-1, 1) for b in (-1, 1)]; [k.box((0.1, 1.2, 0.72), (a * 0.5, 0, 0.47), paint=IRON) for a in (-1, 1)]
    if not over: [k.rock(k.u(0.28, 0.42), (k.u(-0.45, 0.45), k.u(-0.25, 0.25), 1.15), paint=load) for _ in range(6)]
    k.group(m, (0, 0, 0.12) if not over else (0, 0.2, 0.6), (0, 0, 0) if not over else (76, 0, 14))
    if over: [k.rock(k.u(0.2, 0.42), (k.u(-1.1, 1.1), k.u(-1.9, -0.7), 0), paint=load) for _ in range(9)]
    if rails: [k.box((4.6, 0.1, 0.12), (0, q * 0.55, 0.06), paint=IRON) for q in (-1, 1)]; [k.box((0.24, 1.7, 0.07), (-2 + i * 0.8, 0, 0), paint=wood) for i in range(6)]
def digtable(k, wood, clay, stone): k.table(0, 0, 2.8, 1.3, wood); k.box((1.2, 0.8, 0.03), (-0.4, 0, 0.87), rot=(0, 0, 6), paint=PAPER); k.urn(0.8, 0.2, 0.55, clay, z=0.86); k.urn(1.15, -0.2, 0.38, clay, z=0.86); k.box((0.5, 0.36, 0.1), (0.35, -0.35, 0.87), rot=(0, 0, 14), paint=stone); k.tube([(-1.1, 0.3, 0.92), (-0.7, 0.4, 0.92)], 0.04, WOOD_L, n=4); k.lantern(-1.15, -0.35, 0.87); k.crate(1.9, 0.3, 0.8); k.box((0.7, 0.5, 0.9), (-2.0, 0.3, 0), rot=(0, 0, 20), paint=stone, jitter=0.05); tools_ = [k.tube([(x, 0.75, 0), (x + 0.2, 0.62, 1.4)], 0.04, WOOD_L, n=4) for x in (0.3, 0.6)]
def winch(k, wood, stone): k.cyl(1.25, 1.15, 0.5, n=12, paint=stone, jitter=0.04); k.disc(0.95, (0, 0, 0.52), n=12, paint=BLACK); [k.tube([(q * 1.3, b * 0.6, 0), (q * 1.1, 0, 2.3)], 0.09, wood, n=5) for q in (-1, 1) for b in (-1, 1)]; k.cyl(0.18, 0.18, 2.5, (-1.25, 0, 2.2), rot=(0, 90, 0), n=8, paint=wood); k.cyl(0.26, 0.26, 0.8, (-0.4, 0, 2.2), rot=(0, 90, 0), n=8, paint=ROPE); k.tube([(0, -0.2, 2.2), (0, -0.2, 1.2)], 0.035, ROPE, n=4); k.cyl(0.24, 0.3, 0.42, (0, -0.2, 0.8), n=9, paint=wood); k.box((0.08, 0.5, 0.08), (1.35, -0.2, 2.17), paint=IRON)
def anvilset(k, metal, wood, hot=LAVA2): k.cyl(0.5, 0.46, 0.55, (-0.3, 0, 0), n=9, paint=wood); k.box((0.5, 0.45, 0.25), (-0.3, 0, 0.55), paint=metal); k.box((1.1, 0.46, 0.26), (-0.3, 0, 0.78), paint=metal, bevel=0.04); k.cyl(0.18, 0.02, 0.5, (0.25, 0, 0.91), rot=(0, 90, 0), n=7, paint=metal); k.box((0.7, 0.09, 0.05), (-0.3, 0, 1.05), rot=(0, 0, 20), paint=hot); k.barrel(1.1, 0.5, wood, 0.75); k.disc(0.3, (1.1, 0.5, 0.79), n=10, paint=P('#2a3a44', top='#4e6a78', smooth=True)); k.tube([(-0.9, -0.5, 0.05), (-0.2, -0.75, 0.07)], 0.045, WOOD_L, n=4); k.box((0.2, 0.34, 0.2), (-0.15, -0.77, 0), paint=metal); k.lamp(-0.3, -0.5, 4, '#ff9a40')
def grindstone(k, wood, stone): [k.box((0.14, 0.9, 0.14), (q * 0.42, 0, 0.75), paint=wood) for q in (-1, 1)]; [k.box((0.12, 0.12, 0.8), (q * 0.42, b * 0.38, 0), paint=wood) for q in (-1, 1) for b in (-1, 1)]; k.cyl(0.55, 0.55, 0.26, (-0.13, 0, 0.85), rot=(0, 90, 0), n=16, paint=stone); k.box((0.5, 0.06, 0.06), (0.68, 0, 0.83), paint=IRON); k.box((0.06, 0.06, 0.3), (0.9, 0, 0.6), paint=wood); k.bench(0, -1.0, 0.9, wood); k.box((0.1, 0.05, 1.1), (-1.0, 0.1, 0.06), rot=(0, 70, 30), paint=STEEL)
def bellows(k, wood, hide_, stone, fire=LAVA2): k.box((1.7, 1.4, 1.0), (-0.9, 0.2, 0), paint=stone, jitter=0.05); k.box((1.2, 0.9, 0.12), (-0.9, 0.1, 1.0), paint=fire); [k.box((0.24, 1.4, 0.3), (-0.9 + q * 0.74, 0.2, 1.0), paint=tone(stone, 1.15)) for q in (-1, 1)]; k.box((1.5, 0.95, 0.09), (0.95, 0.1, 0.55), paint=wood); k.box((1.35, 0.8, 0.42), (0.95, 0.1, 0.62), paint=hide_, taper=0.95); k.box((1.5, 0.95, 0.09), (0.95, 0.1, 1.02), rot=(0, -8, 0), paint=wood); k.cyl(0.12, 0.06, 0.5, (0.2, 0.1, 0.8), rot=(0, -90, 0), n=7, paint=IRON); k.tube([(1.7, 0.1, 1.2), (2.4, 0.1, 1.5)], 0.06, wood, n=5); [k.box((0.14, 0.7, 0.55), (x, 0.1, 0), paint=wood) for x in (0.5, 1.4)]; k.lamp(-0.9, -0.3, 7, '#ff8a30')
def moulds(k, stone, hot=LAVA2, cold=IRON):
    """Ingots cooling in a line under a runnel of melt."""
    k.box((4.4, 0.5, 0.75), (0, 0.8, 0), paint=stone, jitter=0.03); k.box((4.2, 0.24, 0.06), (0, 0.8, 0.75), paint=LAVA)
    for i in range(5): x = -1.7 + i * 0.85; k.box((0.68, 1.1, 0.34), (x, -0.1, 0), paint=stone); k.box((0.46, 0.85, 0.09), (x, -0.1, 0.33), paint=[LAVA2, hot, LAVA, tone(cold, 1.3), cold][i]); k.box((0.18, 0.5, 0.08), (x, 0.5, 0.6), rot=(30, 0, 0), paint=IRON if i > 2 else LAVA)
    k.lamp(-1, -0.4, 7, '#ff7a28')
def golem(k, metal, core, lying=False):
    """A war golem on its rack, or half built on the floor."""
    m = k.mark(); k.box((1.5, 0.9, 1.1), (0, 0, 1.5), paint=metal, bevel=0.12, taper=1.15); k.box((0.6, 0.55, 0.5), (0, -0.2, 2.6), paint=metal, bevel=0.08); k.box((0.4, 0.06, 0.08), (0, -0.49, 2.82), paint=core); k.cyl(0.24, 0.24, 0.1, (0, -0.42, 2.0), rot=(90, 0, 0), n=10, paint=core); k.box((1.0, 0.7, 0.4), (0, 0, 1.15), paint=tone(metal, 0.7))
    for q in (-1, 1): k.ball(0.42, (q * 1.05, 0, 2.4), paint=tone(metal, 1.2), sub=2); k.box((0.42, 0.42, 0.7), (q * 1.15, 0, 1.55), paint=tone(metal, 0.7)); (q > 0 or not lying) and k.box((0.62, 0.62, 0.75), (q * 1.2, -0.05, 0.8), paint=metal, bevel=0.07); k.box((0.48, 0.5, 0.75), (q * 0.42, 0, 0.45), paint=tone(metal, 0.7)); k.box((0.66, 0.85, 0.5), (q * 0.45, -0.08, 0), paint=metal, bevel=0.07)
    if lying: k.group(m, (0, 1.3, 0.62), (90, 0, 0)); k.box((0.62, 0.62, 0.75), (-1.9, -0.4, 0.1), rot=(80, 0, 30), paint=metal, bevel=0.07); k.gear(-1.8, 0.8, 0.1, 0.5, 0.14, BRASS); k.gear(1.9, -0.5, 0.05, 0.35, 0.12, BRASS)
    else: [k.box((0.24, 0.24, 3.4), (q * 1.85, 0.7, 0), paint=IRON) for q in (-1, 1)]; k.box((4.0, 0.24, 0.24), (0, 0.7, 3.3), paint=IRON); [k.chain((q * 1.2, 0.65, 3.3), (q * 1.05, 0, 2.7), r=0.05, n=4) for q in (-1, 1)]
    k.lamp(0, -0.8, 4, '#ff8a40')
def bar(k, wood, mug=BRASS, w=5.0, bottles=True):
    """A counter with its casks behind it and stools before."""
    k.box((w, 0.8, 1.05), (0, 0, 0), paint=wood); k.box((w + 0.3, 1.1, 0.14), (0, 0, 1.05), paint=tone(wood, 1.3)); [k.box((0.14, 0.86, 1.0), (-w / 2 + i * w / 4, 0, 0.02), paint=tone(wood, 0.7)) for i in range(5)]; [k.barrel(-w / 2 + 0.7 + i * (w - 1.4) / 3, 1.7, wood, 1.15, side=True, rot=90, z=0.35) for i in range(4)]; k.box((w, 0.3, 0.35), (0, 1.35, 0), paint=tone(wood, 0.7)); k.box((w, 0.3, 0.35), (0, 2.1, 0), paint=tone(wood, 0.7))
    [(k.cyl(0.1, 0.1, 0.24, (x, y, 1.19), n=8, paint=mug), k.disc(0.09, (x, y, 1.44), n=8, paint=PAPER)) for x, y in ((-1.9, -0.2), (-1.2, 0.1), (0.2, -0.3), (0.5, 0.0), (1.8, -0.1))]; [(k.cyl(0.28, 0.28, 0.1, (x, -1.1, 0.68), n=10, paint=wood), k.cyl(0.06, 0.16, 0.68, (x, -1.1, 0), n=6, paint=tone(wood, 0.7))) for x in (-1.8, -0.6, 0.7, 1.9)]
def drumkit(k, metal, skin, red): k.cyl(0.75, 0.75, 0.7, (0, -0.2, 0.75), rot=(90, 0, 0), n=16, paint=red); k.cyl(0.7, 0.7, 0.04, (0, -0.9, 0.75), rot=(90, 0, 0), n=16, paint=skin); [k.cyl(0.36, 0.34, 0.4, (x, y, z), n=12, paint=red) for x, y, z in ((-0.4, 0.1, 1.45), (0.4, 0.1, 1.45), (1.15, 0.4, 0.6), (-1.15, 0.5, 0.6))]; [k.disc(0.33, (x, y, z), n=12, paint=skin) for x, y, z in ((-0.4, 0.1, 1.86), (0.4, 0.1, 1.86), (1.15, 0.4, 1.01), (-1.15, 0.5, 1.01))]; [(k.cyl(0.03, 0.03, 1.9, (q * 1.5, -0.1, 0), n=4, paint=metal), k.cyl(0.5, 0.05, 0.08, (q * 1.5, -0.1, 1.9), rot=(q * 8, 10, 0), n=14, paint=BRASS)) for q in (-1, 1)]

# ---- street and market ----
def awning(k, wood, a, b, goods=None, w=3.2):
    """A market stall: a striped cloth on four poles over a laid-out table."""
    [k.box((0.13, 0.13, 2.2 + (0.5 if y > 0 else 0)), (q * w / 2, y, 0), paint=wood) for q in (-1, 1) for y in (-0.9, 0.9)]; n = 6
    for i in range(n): x = -w / 2 - 0.2 + (w + 0.4) * (i + 0.5) / n; k.box(((w + 0.4) / n, 2.3, 0.07), (x, 0, 2.42), rot=(13, 0, 0), paint=a if i % 2 else b); k.box(((w + 0.4) / n, 0.06, 0.32), (x, -1.13, 1.88), paint=a if i % 2 else b, taper=0.8)
    k.box((w * 0.92, 1.0, 0.12), (0, 0, 0.78), paint=wood); [k.box((0.14, 0.9, 0.78), (q * w * 0.4, 0, 0), paint=tone(wood, 0.75)) for q in (-1, 1)]; goods = goods or [P('#8a2a1c', top='#c04a30'), P('#8a7420', top='#c4a838'), P('#3e6a28', top='#6a9a44')]
    for i in range(3): x = -w * 0.3 + i * w * 0.3; k.box((w * 0.25, 0.8, 0.16), (x, 0, 0.9), rot=(8, 0, 0), paint=WOOD_L); [k.ball(0.11, (x + k.u(-0.28, 0.28), k.u(-0.28, 0.28), 1.12), paint=goods[i % len(goods)], sub=1) for _ in range(9)]
def housefront(k, stone, wood, plaster, fire=True, w=4.6, h=3.6):
    """What's left of a timbered house: a corner of its wall, its beams bare."""
    k.box((w, 0.6, 1.1), (0, 0.6, 0), paint=stone, jitter=0.05); k.box((0.6, 2.0, 0.9), (-w / 2 + 0.3, -0.4, 0), paint=stone, jitter=0.05); k.box((w * 0.62, 0.34, h * 0.6), (-w * 0.17, 0.6, 1.1), paint=plaster, jitter=0.05); [k.box((0.24, 0.46, z), (x, 0.6, 1.0), rot=(0, r, 0), paint=wood) for x, z, r in ((-w * 0.47, h * 0.85, 0), (-w * 0.16, h * 0.7, 0), (w * 0.14, h * 0.45, 0), (w * 0.4, h * 0.25, 8))]; k.box((w * 0.7, 0.46, 0.24), (-w * 0.14, 0.6, h * 0.68), rot=(0, 4, 0), paint=wood); k.tube([(-w * 0.45, 0.5, 1.2), (-w * 0.18, 0.4, h * 0.66)], 0.11, wood, n=4)
    k.box((0.9, 0.4, 0.95), (-w * 0.31, 0.55, 1.6), paint=BLACK); [k.box((0.07, 0.46, 0.95), (-w * 0.31 + q, 0.52, 1.6), paint=wood) for q in (-0.42, 0, 0.42)]; [k.tube([(k.u(-1.4, 2.0), k.u(-1.6, -0.3), 0.12), (k.u(-1.2, 2.2), k.u(-0.6, 0.6), k.u(0.4, 1.3))], 0.13, wood, n=4) for _ in range(5)]; k.rubble(10, 0.5, 2.2, stone, (0.2, 0.45), 0.4, -0.7)
    if fire: blaze(k, w * 0.2, 0.5, 1.0, 0.45, 1.3, FIRE, FIRE2, 8); blaze(k, -w * 0.3, 0.6, h * 0.8, 0.3, 0.9, FIRE, FIRE2, 6); k.lamp(0.6, -0.4, 9, '#ff8a30')
def beams(k, wood, fire=True):
    """Roof timbers come down and still burning."""
    [k.box((k.u(2.6, 4.0), 0.26, 0.26), (k.u(-0.4, 0.4), k.u(-0.7, 0.7), 0.15 + i * 0.2), rot=(0, k.u(-14, 14), i * 47), paint=wood) for i in range(5)]; k.disc(1.7, (0, 0, 0.02), n=11, paint=P('#3a322c', top='#4c423a', blotch=0.5)); k.rubble(6, 0.6, 1.7, P('#2a2420', top='#4a423c'), (0.15, 0.3))
    if fire: blaze(k, 0.3, 0, 0.4, 0.5, 1.4, FIRE, FIRE2, 9); blaze(k, -0.9, 0.4, 0.3, 0.26, 0.7, FIRE, FIRE2, 5); k.lamp(0, -0.4, 9, '#ff8a30')
def wagon(k, wood, cloth=None, over=False, load=None):
    m = k.mark(); k.box((2.8, 1.4, 0.16), (0, 0, 0.75), paint=wood); [k.box((2.8, 0.1, 0.5), (0, q * 0.68, 0.85), rot=(q * -8, 0, 0), paint=tone(wood, 1.1)) for q in (-1, 1)]; k.box((0.1, 1.4, 0.5), (1.38, 0, 0.85), paint=wood)
    for x in (-0.9, 0.9):
        for q in (-1, 1): k.tube([(x + c * 0.55, q * 0.86, 0.58 + s * 0.55) for c, s, i in ring(12)] + [(x + 0.55, q * 0.86, 0.58)], 0.07, tone(wood, 0.7), n=4); [k.tube([(x + c * 0.52, q * 0.86, 0.58 + s * 0.52), (x - c * 0.52, q * 0.86, 0.58 - s * 0.52)], 0.04, wood, n=4) for c, s, i in ring(6) if i < 3]
    [k.tube([(-1.4, q * 0.4, 0.75), (-2.7, q * 0.3, 0.3 if not over else 0.8)], 0.06, wood, n=5) for q in (-1, 1)]
    if cloth and not over: [k.tube([(x, -0.7, 1.2), (x, -0.6, 1.9), (x, 0, 2.25), (x, 0.6, 1.9), (x, 0.7, 1.2)], 0.05, wood, n=4) for x in (-1.1, 0, 1.1)]; k.sheet([(x, y, z) for x in (-1.3, 1.3) for y, z in ((-0.74, 1.2), (-0.62, 1.95), (0, 2.3), (0.62, 1.95), (0.74, 1.2))], [(i, i + 1, i + 6, i + 5) for i in range(4)] + [(i + 5, i + 6, i + 1, i) for i in range(4)], cloth)
    if load and not over: [k.crate(x, y, 0.62, WOOD_L, k.u(-10, 10), z=0.92) for x, y in ((-0.8, 0.1), (0.0, -0.2), (0.75, 0.15))]
    k.group(m, (0, 0.2 if over else 0, 1.0 if over else 0), (98, 0, 6) if over else (0, 0, 0))
    if over: k.crate(0.9, -1.4, 0.7, WOOD_L, 20); k.crate(-0.4, -1.7, 0.6, WOOD_L, 50); sacks(k, P('#8a7450', top='#b09868', soft=True), 3, -1.5, -1.1)
def signpost(k, wood, n=3): k.box((0.2, 0.2, 2.8), rot=(0, 4, 0), paint=wood); [k.box((1.2, 0.1, 0.3), (0.35 * (1 if i % 2 else -1), -0.12, 1.6 + i * 0.38), rot=(0, k.u(-8, 8), k.u(-14, 14)), paint=WOOD_L) for i in range(n)]; k.rubble(5, 0.25, 0.5, P('#5a5248', top='#857a6c'), (0.15, 0.25))

# ---- study, sickroom, chapel ----
def shelfdown(k, wood): m = k.mark(); k.shelf(0, 0, 2.6, 2.8, wood); k.group(m, (0, 0.6, 0.35), (76, 0, 8)); bookheap(k, 16, 0.3, -1.3, 1.2, candle=False)
def globe(k, wood, sea, land=None): [k.tube([(c * 0.55, s * 0.55, 0), (c * 0.2, s * 0.2, 0.5), (0, 0, 0.6)], 0.06, wood, n=5) for c, s, i in ring(3)]; k.cyl(0.62, 0.62, 0.09, (0, 0, 1.12), n=18, paint=wood); k.ball(0.55, (0, 0, 1.16), paint=sea, sub=3); [k.ball(0.2, (C(a) * 0.44, S(a) * 0.44, 1.16 + z), scale=(1.1, 1.1, 0.7), paint=land or BRASS, sub=2) for a, z in ((-1.8, 0.2), (-0.7, -0.05), (0.6, 0.25), (2.4, 0.1))]; k.tube([(0, 0.62, 1.16), (0, 0.45, 1.6), (0, 0, 1.8), (0, -0.45, 1.6), (0, -0.62, 1.16)], 0.045, BRASS, n=4)
def schooldesks(k, wood, fire=FIRE2): [(k.table(x, y, 1.1, 0.6, wood), k.bench(x, y - 0.7, 1.0, wood), k.box((0.3, 0.4, 0.03), (x - 0.2, y, 0.87), rot=(0, 0, k.u(-12, 12)), paint=PAPER), k.box((0.26, 0.34, 0.09), (x + 0.28, y, 0.87), rot=(0, 0, k.u(-20, 20)), paint=P(BOOKS[i % 6]))) for i, (x, y) in enumerate(((-0.85, 0.9), (0.85, 0.9), (-0.85, -0.9), (0.85, -0.9)))]; k.candles(1.9, 0.9, 1.3, n=2, fire=fire)
def lectern(k, wood, cloth): k.box((0.9, 0.7, 0.14), paint=wood); k.box((0.3, 0.3, 1.1), paint=wood, taper=0.8); k.box((0.95, 0.65, 0.08), (0, -0.05, 1.12), rot=(18, 0, 0), paint=tone(wood, 1.2)); k.box((0.36, 0.46, 0.07), (-0.19, -0.07, 1.2), rot=(18, 4, 0), paint=PAPER); k.box((0.36, 0.46, 0.07), (0.19, -0.07, 1.2), rot=(18, -4, 0), paint=PAPER); k.box((0.5, 0.04, 0.8), (0, -0.34, 0.35), paint=cloth)
def dissect(k, wood, skin, cloth): k.box((1.1, 2.5, 0.14), (0, 0, 0.8), paint=wood); [k.box((0.16, 0.16, 0.8), (a * 0.42, b * 1.0, 0), paint=wood) for a in (-1, 1) for b in (-1, 1)]; at(k, lambda q: corpse(q, cloth, skin), (0, 0.35, 0.92), 0, 0.95); blood(k, 0.9); k.table(1.4, 0.4, 0.8, 0.8, wood); [k.box((0.05, 0.4, 0.04), (1.15 + i * 0.14, 0.4, 0.87), paint=STEEL) for i in range(4)]; k.cyl(0.13, 0.13, 0.35, (1.65, 0.6, 0.86), n=8, paint=G('#90e050', 0.35)); k.cyl(0.26, 0.32, 0.34, (-0.95, -0.9, 0), n=9, paint=wood); k.lamp(0.6, -0.4, 5)
def bodies(k, cloths, skin, n=6): [corpse(k, cloths[i % len(cloths)], skin, C(i * 2.1) * 0.62, S(i * 2.1) * 0.62, i * 67, 1.0) if i < 3 else at(k, lambda q, i=i: corpse(q, cloths[i % len(cloths)], skin), (C(i * 1.7) * 0.35, S(i * 1.7) * 0.35, 0.24 * (i - 2)), i * 83) for i in range(n)]; blood(k, 1.3)
def coffins(k, wood, lid, n=3, dead=True):
    """Coffins stood against the wall, one of them open."""
    for i in range(n):
        x = (i - (n - 1) / 2) * 1.2; m = k.mark(); k.box((0.86, 0.5, 2.1), paint=wood, taper=0.85); k.box((0.98, 0.1, 2.2), (0, -0.28, 0), paint=lid, taper=0.85) if i != 1 else (k.box((0.68, 0.06, 1.85), (0, -0.25, 0.1), paint=BLACK, taper=0.85), dead and at(k, lambda q: remains(q), (0, -0.25, 1.0), 0, 0.85, 90)); k.group(m, (x, 0.3, 0), (-8, 0, 0))
    m = k.mark(); k.box((0.98, 0.1, 2.2), (0, 0, 0), paint=lid, taper=0.85); k.group(m, (0.3, -0.7, 0.1), (84, 0, 24))
def vats(k, metal, glass, n=2, thing=None): [k.tank((i - (n - 1) / 2) * 1.9, 0.2, 3.0, 0.72, metal, glass) for i in range(n)]; k.pipe([(-(n - 1) * 0.95, 0.6, 3.0), (-(n - 1) * 0.95, 1.0, 3.3), ((n - 1) * 0.95, 1.0, 3.3), ((n - 1) * 0.95, 0.6, 3.0)], 0.1, metal); [k.cyl(0.3, 0.3, 0.05, (x, -0.9, 0.02), n=8, paint=glass) for x in (-0.6, 0.7)]; k.box((0.8, 0.4, 1.0), (0, -0.7, 0), paint=metal); k.box((0.7, 0.3, 0.06), (0, -0.72, 1.0), rot=(14, 0, 0), paint=glass); k.lamp(0, -0.8, 6, '#90f050')
def altar(k, stone, cloth, trim, fire=FIRE2): k.box((3.0, 1.4, 0.25), paint=tone(stone, 0.8)); k.box((2.4, 1.0, 0.95), (0, 0, 0.25), paint=stone); k.box((2.7, 1.2, 0.16), (0, 0, 1.2), paint=tone(stone, 1.15)); k.box((0.95, 1.24, 0.04), (0, 0, 1.37), paint=cloth); k.box((0.95, 0.05, 0.75), (0, -0.62, 0.62), paint=cloth); k.dia(0.4, 0, -0.66, 1.0, trim, 0.04); [k.candles(q * 0.95, 0.1, 0.3, z=1.36, n=3, fire=fire, lamp=False, p=BRASS) for q in (-1, 1)]; k.cyl(0.16, 0.08, 0.3, (0, 0.1, 1.4), n=9, paint=GOLD); k.lamp(0, -0.6, 5)
def bell(k, wood, metal): [k.box((0.26, 0.26, 2.9), (q * 1.2, 0, 0), paint=wood) for q in (-1, 1)]; [k.box((0.3, 1.3, 0.24), (q * 1.2, 0, 0), paint=wood) for q in (-1, 1)]; k.box((3.0, 0.34, 0.3), (0, 0, 2.8), paint=wood); k.cyl(0.85, 0.5, 0.95, (0, 0, 1.35), n=14, paint=metal); k.cyl(0.95, 0.85, 0.16, (0, 0, 1.2), n=14, paint=tone(metal, 1.2)); k.ball(0.5, (0, 0, 2.28), scale=(1, 1, 0.6), paint=metal, sub=2); k.ball(0.16, (0, 0, 1.12), paint=IRON); k.tube([(0, 0, 1.1), (0.1, -0.2, 0.3)], 0.035, ROPE, n=4)

# ---- gardens ----
def leafy(k, bark, leaf, h=4.6, r=0.42, fruit=None):
    """A tree in leaf: a short crooked trunk, its crown in rounded masses."""
    k.tree(h * 0.8, r, bark, n=5, lean=0.2); [k.ball(h * (0.27 if i else 0.33), (0.2 + (C(i * 1.26) * h * 0.24 if i else 0), S(i * 1.26) * h * 0.24 if i else 0, h * (0.78 + 0.07 * (i % 3) if i else 1.0)), scale=(1, 1, 0.72), paint=leaf, sub=2, jitter=0.12) for i in range(6)]
    if fruit: [k.ball(0.13, (0.2 + C(i * 1.1) * h * 0.4, S(i * 1.1) * h * 0.4, h * 0.72 + 0.2 * (i % 3)), paint=fruit) for i in range(8)]
def planter(k, stone, leaf, bloom, w=2.6): k.box((w, 1.1, 0.7), paint=stone); k.box((w + 0.2, 1.3, 0.14), (0, 0, 0.68), paint=tone(stone, 1.15)); [k.ball(0.42, (-w * 0.36 + i * w * 0.24, k.u(-0.1, 0.1), 0.95), scale=(1, 0.9, 0.8), paint=leaf, sub=2, jitter=0.08) for i in range(4)]; [k.ball(0.09, (k.u(-w * 0.45, w * 0.45), k.u(-0.45, 0.45), k.u(1.15, 1.4)), paint=bloom) for _ in range(12)]
def bed_(k, stone, earth, leaf, bloom, r=1.6): k.cyl(r, r, 0.12, n=14, paint=earth); [k.rock(0.26, (c * r, s * r, 0), paint=stone, scale=(1.2, 1, 0.8)) for c, s, i in ring(14)]; [k.fern(C(i * 2.4) * r * 0.75 * (i / 7) ** 0.5, S(i * 2.4) * r * 0.75 * (i / 7) ** 0.5, 0.8, leaf, 5) for i in range(7)]; [k.ball(0.1, (C(i * 2.4) * r * 0.8 * (i / 12) ** 0.5, S(i * 2.4) * r * 0.8 * (i / 12) ** 0.5, k.u(0.5, 0.75)), paint=bloom) for i in range(12)]
def trellis(k, wood, leaf, bloom, w=3.0, h=2.6): [k.box((0.14, 0.14, h), (-w / 2 + i * w / 3, 0, 0), paint=wood) for i in range(4)]; [k.box((w + 0.3, 0.08, 0.1), (0, -0.05, z), paint=wood) for z in (0.5, 1.2, 1.9, h - 0.05)]; [k.ball(k.u(0.28, 0.45), (k.u(-w / 2, w / 2), -0.1, k.u(0.2, h)), scale=(1.1, 0.5, 0.9), paint=leaf, sub=1, jitter=0.08) for _ in range(12)]; [k.ball(0.1, (k.u(-w / 2, w / 2), -0.34, k.u(0.4, h)), paint=bloom) for _ in range(9)]
def deadtree(k, bark, h=4.4, webs=False): k.tree(h, 0.4, bark, n=8, lean=0.5); webs and [k.cocoon(0.5 + C(a) * 0.9, S(a) * 0.9, 1.3, z=h * 0.3, r=0.3) for a in (1.2, 4.2)]
def dryfountain(k, stone, dark, water, tiers=1, r=1.9): k.fountain(r, stone, dark, water, tiers); k.rubble(6, r * 0.9, r * 1.5, stone, (0.18, 0.36))
def stonebench(k, p, d): k.box((2.6, 0.8, 0.2), (0, 0, 0.5), paint=p, bevel=0.03); [k.box((0.34, 0.7, 0.5), (q * 0.9, 0, 0), paint=d) for q in (-1, 1)]; k.fern(1.6, 0.3, 0.6, P('#2e4a26', top='#54783e', soft=True)); k.rubble(3, 1.2, 1.6, p, (0.12, 0.22))

# ---- war camps ----
def tent(k, wood, cloth, w=3.2, h=2.6, L=3.0, trim=None):
    [k.tube([(-w / 2, y, 0), (0.12, y, h + 0.3)], 0.07, wood, n=5) for y in (-L / 2, L / 2)]; [k.tube([(w / 2, y, 0), (-0.12, y, h + 0.3)], 0.07, wood, n=5) for y in (-L / 2, L / 2)]; k.tube([(0, -L / 2 - 0.2, h + 0.05), (0, L / 2 + 0.2, h + 0.05)], 0.07, wood, n=5); inn = tone(cloth, 0.5)
    for q in (-1, 1): V = [(0, -L / 2, h), (0, L / 2, h), (q * w * 0.23, -L / 2, h * 0.47), (q * w * 0.23, L / 2, h * 0.47), (q * w / 2, -L / 2, 0.03), (q * w / 2, L / 2, 0.03)]; F_ = [(0, 1, 3, 2), (2, 3, 5, 4)]; k.sheet(V, F_ if q > 0 else [f[::-1] for f in F_], cloth); W = [(x - q * 0.05, y, max(0.02, z - 0.06)) for x, y, z in V]; k.sheet(W, [f[::-1] for f in F_] if q > 0 else F_, inn)
    k.sheet([(0, L / 2, h), (-w / 2, L / 2, 0), (w / 2, L / 2, 0)], [(0, 1, 2)], inn); k.sheet([(0, L / 2 + 0.05, h), (-w / 2, L / 2 + 0.05, 0), (w / 2, L / 2 + 0.05, 0)], [(2, 1, 0)], cloth); bedroll(k, trim or tone(cloth, 1.4), 0, 0.2, 0)
def tuskgate(k, wood, bone, skull=True, w=4.4, h=4.4):
    [k.tube([(q * w / 2, 0, -0.1), (q * w * 0.56, -0.1, h * 0.4), (q * w * 0.4, -0.2, h * 0.78), (q * w * 0.12, -0.25, h)], [0.42, 0.34, 0.22, 0.03], bone, n=8) for q in (-1, 1)]; [k.cyl(0.55, 0.45, 0.6, (q * w / 2, 0, 0), n=8, paint=wood) for q in (-1, 1)]; [k.cyl(0.4, 0.4, 0.16, (q * w * 0.545, -0.08, h * 0.3), n=9, paint=ROPE) for q in (-1, 1)]; skull and k.skull(0, -0.3, h * 0.8, 1.5, bone, horns=True); k.rubble(6, 0.3, 0.8, P('#4a4038', top='#6e6054'), (0.2, 0.4), -w / 2, -0.4)
def cookpot(k, wood, brew, s=1.0): campfire(k, 0, 0, 1.15); k.cauldron(0, 0, 1.15 * s, brew, fire=False, z=0.35); k.tube([(-0.2, 0, 1.2), (0.55, -0.1, 2.3)], 0.06, wood, n=5); block_ = k.cyl(0.4, 0.36, 0.5, (1.6, 0.3, 0), n=9, paint=wood); k.ball(0.2, (1.6, 0.3, 0.6), scale=(1.4, 1, 0.7), paint=MEAT); k.bone(1.3, -0.7, 0.8); sacks(k, P('#7a6444', top='#a08a60', soft=True), 3, -1.7, 0.3)
def armoury(k, wood, metal, shield, trim=GOLD):
    k.rack(-0.9, 0.3, wood, metal, w=2.2)
    for i in range(3): m = k.mark(); k.cyl(0.46, 0.46, 0.09, n=14, paint=shield); k.cyl(0.16, 0.06, 0.12, (0, 0, 0.08), n=9, paint=trim); k.hoop(0.45, 0.04, trim, z=0.09); k.group(m, (0.95 + i * 0.5, 0.1 - i * 0.12, 0.42), (68, 0, 8 * i))
    k.box((0.3, 0.3, 1.1), (2.6, 0.3, 0), paint=wood); k.ball(0.4, (2.6, 0.3, 1.45), scale=(1, 0.7, 1.05), paint=metal, sub=2); k.box((1.1, 0.12, 0.12), (2.6, 0.3, 1.6), paint=wood); k.ball(0.21, (2.6, 0.3, 2.05), paint=metal, sub=2)
def swords(k, metal, n=6, r=1.2): [(k.box((0.12, 0.03, 1.2), (C(i * 2.4) * r * (i / n) ** 0.5, S(i * 2.4) * r * (i / n) ** 0.5, 0.0), rot=(k.u(-16, 16), k.u(-16, 16), k.u(0, 180)), paint=metal)) for i in range(n)]; k.heap(P('#4a4038', top='#6e6054', blotch=0.4), 0.7, 0.35, 4); [at(k, lambda q: (q.box((0.12, 0.03, 1.0), paint=metal), q.box((0.42, 0.08, 0.07), (0, 0, 1.0), paint=BRASS), q.cyl(0.04, 0.04, 0.28, (0, 0, 1.05), n=5, paint=WOOD_D)), (c * r * 0.7, s * r * 0.7, 0.1), i * 50, 1, 12, 8) for c, s, i in ring(4)]
def portal(k, stone, glow, dark=None, r=1.7, col='#a060ff'): k.box((r * 2.6, 1.2, 0.4), paint=dark or tone(stone, 0.7)); m = k.mark(); k.disc(r * 0.86, (0, 0, 0), n=20, paint=glow, rot=(90, 0, 0)); k.disc(r * 0.86, (0, 0.03, 0), n=20, paint=glow, rot=(-90, 0, 0)); [k.box((r * 0.5, 0.55, 0.42), (c * r, 0, s * r - 0.2), rot=(0, 90 - math.degrees(math.atan2(s, c)), 0), paint=stone if i % 2 else tone(stone, 1.15), jitter=0.03) for c, s, i in ring(14)]; k.group(m, (0, 0, r + 0.35)); k.lamp(0, -1.0, 8, col)
def bonegate(k, bone, h=3.6, w=3.6): [k.tube([(q * w / 2 * (1 - 0.06 * i), i * 0.55 - 0.8, 0), (q * w * 0.56, i * 0.55 - 0.8, h * 0.45), (q * w * 0.3, i * 0.55 - 0.8, h * 0.85), (0, i * 0.55 - 0.8, h)], [0.2, 0.17, 0.12, 0.08], bone, n=6) for q in (-1, 1) for i in range(4)]; k.tube([(0, -1.2, h + 0.05), (0, 1.2, h + 0.05)], 0.2, bone, n=7); [k.ball(0.24, (0, -0.8 + i * 0.55, h + 0.12), paint=bone, sub=1) for i in range(4)]
