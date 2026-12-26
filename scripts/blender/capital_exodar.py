# The Exodar's own (docs/capitals.md), each from its WoW picture: the Seat of the Naaru in its column of light, the Vault of Lights in
# gold with its hologram ring, the Crystal Hall, the Ring of Arms, the Anchorites' sanctum, the Traders' Tier's inn, stalls and forge,
# and the shell-backed pods the draenei live in.
#
#   python scripts/blender/capital_exodar.py <out dir> [name ...]
from capitalkit import *
ST = Stone('#6c5e94', '#5e5284', '#7a6ca4', '#8a7cb4', '#463c66', '#2a2242'); HULL = P('#5e5484', '#7a6e9e', 0.68, 0.25, var='#6a5478'); HULLD = P('#3a3258', '#4c4470', 0.7, 0.25); PALE = P('#7e7890', '#9a94aa', 0.75, 0.2); GOLDM = P('#a07a3a', '#c89c54', 0.7, 0.25, var='#8c682e'); BRZ = P('#6a4030', '#845442', 0.7, 0.25)
GLOWP = lit('#ff80c0', '#e04c98', 0.34); VIO = lit('#d070ff', '#a040e0', 0.34); WHITEL = lit('#f0d0ff', '#d8a0f8', 0.42); AMB = lit('#ffcc70', '#f0a030', 0.36); CR = Paint('#a064e8', top='#d8a8ff', dark=0.7, blotch=0.15, glow=('#7838c8', 0.16)); CRP = Paint('#c070e0', top='#f0c0ff', dark=0.7, blotch=0.15, glow=('#9048b8', 0.18)); CRG = Paint('#d8a058', top='#f8dca0', dark=0.7, blotch=0.15, glow=('#b07828', 0.16)); CLOTH = P('#4a3a90', '#6252ac', 0.8, 0.15); BLUEF = lit('#70b8ff', '#3880e0', 0.35)

def burst(k, x, y, n, h, r, paint=CR, spread=0.45, seed=0.0):
    """A burst of crystals out of the floor."""
    for i in range(n): a = seed + i * 2.4; q = 0 if i == 0 else 1; L = h * (1 if i == 0 else k.r.uniform(0.4, 0.78)); k.crystal((x + math.cos(a) * r * 1.1 * q, y + math.sin(a) * r * 1.1 * q, -0.15), (math.cos(a) * spread * q, math.sin(a) * spread * q, 1), L, r * (1 if i == 0 else 0.7), paint)
def ogee(k, y, w, h, x=0, z=0, light=GLOWP, frame=GOLDM, t=0.3, dark=True, tracery=True):
    """Their doorway: a pointed arch in a thick curled frame, a lit window of flowing tracery over the way in."""
    k.hole(y - 0.12, w, h, x, z, h * 0.22, light, 0.3); k.arch(y - 0.34, y + 0.1, w, h, t, frame, x, z, h * 0.22)
    if dark: k.hole(y - 0.2, w * 0.62, h * 0.6, x, z, h * 0.12, VOID, 0.3); k.arch(y - 0.28, y, w * 0.62, h * 0.6, t * 0.4, frame, x, z, h * 0.12)
    if tracery: [k.tube([(x + s * w * 0.02, y - 0.2, z + h * 0.66), (x + s * w * 0.26, y - 0.2, z + h * 0.72), (x + s * w * 0.1, y - 0.2, z + h * 0.92)], 0.05, frame, n=4) for s in (-1, 1)]
def shell(k, x, y, r, h, turn=0, hull=HULL, rim=GOLDM, light=GLOWP, plates=5, door=True, gems=2, gem=CR, squash=0.85):
    """A pod: a hull of overlapping plates curving up to a hooded crown, a band of light between them, an arched way in."""
    m = k.mark(); k.lathe([(r * 1.02, -0.1), (r * 1.08, h * 0.22), (r * 0.98, h * 0.5), (r * 0.7, h * 0.78), (r * 0.25, h * 0.96)], (0, 0, 0), 14, HULLD)
    for i in range(plates):
        a = math.radians(-90 + 360 / plates * (i + 0.5)); c, s = math.cos(a), math.sin(a); L = k.r.uniform(0.98, 1.08)
        P0 = [(c * r * 1.13, s * r * 1.13, -0.1), (c * r * 1.2, s * r * 1.2, h * 0.3), (c * r * 1.0, s * r * 1.0, h * 0.66), (c * r * 0.42, s * r * 0.42, h * L)]; k.fin(P0, [r * 1.0, r * 1.12, r * 0.8, r * 0.18], [0.3, 0.32, 0.28, 0.14], hull, side=(-s, c, 0)); k.fin([(px * 1.05, py * 1.05, pz) for px, py, pz in P0], [r * 0.2, r * 0.22, r * 0.18, r * 0.08], [0.3, 0.32, 0.26, 0.12], rim, side=(-s, c, 0))
        for q in (0.2, 0.42): k.box((r * 0.5, 0.1, 0.12), (c * r * 1.3, s * r * 1.3, h * q), rot=(0, 0, math.degrees(a) + 90), paint=light)
    if door:
        k.fin([(0, -r * 0.7, h * 1.02), (0, -r * 1.05, h * 0.92), (0, -r * 1.3, h * 0.66)], [r * 0.7, r * 1.15, r * 1.2], [0.2, 0.26, 0.2], hull); ogee(k, -r * 1.2, r * 1.0, h * 0.74, light=light, frame=rim, t=0.24)
        k.box((r * 1.5, 0.7, 0.16), (0, -r * 1.42, 0), paint=PALE)
    for i in range(gems): a = 0.9 + i * 2.1; k.crystal((math.cos(a) * r * 0.4, math.sin(a) * r * 0.4, h * 0.82), (math.cos(a) * 0.5, math.sin(a) * 0.4, 1), h * 0.42, r * 0.16, gem)
    k.at(m, x, y, 0, turn)
def slab(k, x, y, h, w, lean=0, paint=PALE):
    """Their pillars: a slanting blade of pale metal, cut on a slope at its head, a carved inlay down it."""
    s = 1 if lean >= 0 else -1; k.fin([(x, y, 0), (x + lean * 0.15, y, h * 0.4), (x + lean, y, h)], [w, w * 0.8, w * 1.15], [0.4, 0.34, 0.4], paint); k.fin([(x + lean * 0.02, y - 0.2, h * 0.08), (x + lean * 0.16, y - 0.2, h * 0.4), (x + lean * 0.8, y - 0.2, h * 0.9)], [w * 0.4, w * 0.34, w * 0.5], [0.12] * 3, GOLDM); k.box((w * 1.4, 0.75, 0.3), (x, y, 0), paint=HULLD)

def naaru(n):
    """O'ros in the column of light: a bronze-kerbed dais ringed with crystals, ribbons of light wound up from it."""
    k = Cap(n, 41, ST)
    for r, z, p in ((4.6, 0, HULLD), (4.2, 0.28, BRZ), (3.7, 0.56, HULLD)): k.cyl(r, r * 0.97, 0.3, (0, 0, z), n=24, paint=p)
    k.disc(3.4, (0, 0, 0.88), n=24, paint=lit('#8a48c8', '#6a30b0', 0.25)); k.basin([(3.3, 0.86), (3.3, 0.96), (3.05, 0.96), (3.05, 0.86)], (0, 0, 0), 24, VIO); k.basin([(1.9, 0.86), (1.9, 0.96), (1.7, 0.96), (1.7, 0.86)], (0, 0, 0), 20, WHITEL)
    for i in range(9):
        a = i / 9 * math.tau + 0.35; f = abs(math.cos((a + math.pi / 2) / 2)); L = 1.4 + 1.5 * (1 - f) + 0.4 * (i % 2); k.crystal((math.cos(a) * 3.0, math.sin(a) * 3.0, 0.7), (math.cos(a) * 0.16, math.sin(a) * 0.16, 1), L, 0.36, CRP if i % 2 else CR)
    # The naaru: a bright heart and its floating shards.
    k.ball(0.42, (0, 0, 3.6), scale=(0.8, 0.8, 1.3), paint=WHITEL, sub=2)
    for i in range(6): a = i / 6 * math.tau; c, s = math.cos(a), math.sin(a); k.fin([(c * 0.55, s * 0.55, 2.6), (c * 1.25, s * 1.25, 3.5), (c * 0.95, s * 0.95, 4.7)], [0.02, 0.5, 0.02], [0.02, 0.16, 0.02], WHITEL if i % 2 else VIO, side=(-s, c, 0)); k.fin([(c * 0.3, s * 0.3, 1.7), (c * 0.55, s * 0.55, 2.2), (c * 0.2, s * 0.2, 2.7)], [0.02, 0.26, 0.02], [0.02, 0.1, 0.02], WHITEL, side=(-s, c, 0))
    for j in range(5):
        a0 = j / 5 * math.tau; k.tube([(math.cos(a0 + t * 2.2) * (1.8 - 0.9 * math.sin(t * math.pi) + 0.6 * t), math.sin(a0 + t * 2.2) * (1.8 - 0.9 * math.sin(t * math.pi) + 0.6 * t), 0.9 + t * 7.6) for t in (i / 9 for i in range(10))], [0.07 + 0.05 * math.sin(i / 9 * math.pi) for i in range(10)], VIO if j % 2 else GLOWP, n=4, flat=(2.2, 0.5))
    for x in (-3.7, 3.7): k.box((0.9, 0.7, 0.55), (x * 1.12, -2.9, 0), rot=(0, 0, x * 6), paint=HULL); k.box((0.96, 0.76, 0.12), (x * 1.12, -2.9, 0.4), rot=(0, 0, x * 6), paint=GOLDM)
    return k
def church(n):
    """The Vault of Lights: a golden shell vault standing open on a hall of amber light, great amber crystals leaned about it."""
    k = Cap(n, 42, ST); G1, G2 = P('#8a6440', '#b48a58', 0.7, 0.25, var='#785432'), P('#6a4a34', '#8a664a', 0.7, 0.25)
    for i in range(7):
        a = math.radians(8 + 27.3 * i); c, s = math.cos(a), math.sin(a) * 0.8; k.fin([(c * 4.3, s * 3.6, -0.1), (c * 4.7, s * 3.9, 2.4), (c * 3.8, s * 3.1, 4.6), (c * 1.2, s * 0.9, 6.2)], [2.3, 2.5, 2.0, 0.6], [0.4, 0.42, 0.34, 0.2], G1 if i % 2 else G2, side=(-math.sin(a), math.cos(a), 0)); k.fin([(c * 4.6, s * 3.9, -0.1), (c * 5.0, s * 4.2, 2.4), (c * 4.05, s * 3.35, 4.7), (c * 1.3, s * 1.0, 6.45)], [0.34, 0.36, 0.3, 0.14], [0.4, 0.42, 0.34, 0.2], GOLDM, side=(-math.sin(a), math.cos(a), 0))
    k.hole(-0.5, 5.6, 5.0, paint=P('#5a3a2a', '#7a5236', 0.9), deep=0.4, point=1.2); k.arch(-1.0, -0.3, 5.6, 5.0, 0.6, GOLDM, point=1.2); k.arch(-1.12, -0.9, 5.9, 5.2, 0.24, AMB, point=1.25)
    ogee(k, -0.7, 2.0, 3.4, light=AMB); [ogee(k, -0.7, 1.0, 2.0, x=s * 1.95, light=AMB, t=0.16, dark=False) for s in (-1, 1)]; k.star(0, -0.7, 4.3, 0.42, AMB, 8, 0.1)
    for x, y, h, r, l in ((-4.6, -1.6, 3.6, 0.55, 0.3), (-3.8, -2.3, 2.2, 0.4, 0.5), (4.7, -1.5, 3.2, 0.5, -0.35), (4.0, -2.4, 1.8, 0.36, -0.4), (-5.4, -0.6, 2.4, 0.42, -0.3), (5.5, -0.5, 2.6, 0.42, 0.3)): k.crystal((x, y, -0.1), (l, 0.1, 1), h, r, CRG)
    k.box((4.4, 1.2, 0.2), (0, -1.4, 0), paint=G2); k.box((2.6, 0.7, 0.12), (0, -2.2, 0), paint=GOLDM); return k
def hologram(n):
    """The ring of light on the Vault's floor, a globe of light over its middle."""
    k = Cap(n, 43, ST); k.cyl(2.1, 2.05, 0.14, n=24, paint=HULLD)
    for r, w, s0, s1 in ((1.9, 0.14, 8, 172), (1.9, 0.14, 188, 352), (0.62, 0.14, 0, 360)):
        N = 18; pts = [math.radians(s0 + (s1 - s0) * i / N) for i in range(N + 1)]; [k.mesh([(math.cos(a) * r, math.sin(a) * r, 0.18), (math.cos(b) * r, math.sin(b) * r, 0.18), (math.cos(b) * (r - w), math.sin(b) * (r - w), 0.18), (math.cos(a) * (r - w), math.sin(a) * (r - w), 0.18)], [[0, 1, 2, 3]], GLOWP) for a, b in zip(pts, pts[1:])]
    for s in (-1, 1): k.box((1.1, 0.12, 0.05), (s * 1.25, 0, 0.15), paint=GLOWP)
    k.cyl(0.5, 0.36, 0.6, (0, 0, 0.14), n=10, paint=GOLDM); k.ball(0.42, (0, 0, 1.5), paint=VIO, sub=2); k.basin([(0.66, 1.48), (0.66, 1.54), (0.6, 1.54), (0.6, 1.48)], (0, 0, 0), 18, WHITEL); return k
def totems(n):
    """The Crystal Hall: a tall crystal bursting from the floor behind a draped, round-backed shrine, water poured from the wall."""
    k = Cap(n, 44, ST); burst(k, 0, 1.6, 6, 7.4, 0.95, CR, 0.38); shell(k, -3.6, 0.4, 1.7, 3.9, 14, gems=1); shell(k, 3.6, 0.4, 1.7, 3.6, -14, gems=1)
    k.cyl(2.3, 2.2, 0.3, (0, -1.0, 0), n=18, paint=HULLD); k.cyl(1.8, 1.8, 0.14, (0, -1.0, 0.3), n=18, paint=BRZ)
    for s in (-1, 1): slab(k, s * 1.6, -0.6, 3.6, 0.6, s * -0.35); 
    k.tube([(-1.9, -0.6, 3.7), (0, -0.7, 4.3), (1.9, -0.6, 3.7)], 0.16, GOLDM, n=6); k.fin([(-1.7, -0.62, 3.6), (0, -0.72, 3.1), (1.7, -0.62, 3.6)], [0.9, 1.1, 0.9], [0.08] * 3, CLOTH, side=(0, 0, 1)); k.prism([(-0.4, 3.9), (0.4, 3.9), (0.4, 2.3), (0, 1.9), (-0.4, 2.3)], -0.98, -0.92, CLOTH); k.star(0, -0.98, 3.1, 0.24, GOLDM, 6, 0.05)
    for i, p in enumerate((lit('#f08040', '#d05818', 0.3), BLUEF, lit('#80e0a0', '#40b868', 0.3), WHITEL)): a = math.radians(200 + i * 47); k.cyl(0.26, 0.2, 0.7, (math.cos(a) * 1.5, -1.0 + math.sin(a) * 1.5, 0.3), n=8, paint=PALE); k.ball(0.22, (math.cos(a) * 1.5, -1.0 + math.sin(a) * 1.5, 1.2), scale=(1, 1, 1.3), paint=p, sub=1)
    return k
def arch(n):
    """The way down into the ship: a pointed gate of pale metal, its fan of light carved with the prophet's sign."""
    k = Cap(n, 45, ST); k.box((7.4, 1.8, 0.4), (0, 0.4, 0), paint=HULLD); k.hole(0.1, 4.2, 6.0, paint=VIO, point=1.6, deep=0.6); k.arch(-0.5, 0.9, 4.2, 6.0, 0.8, PALE, point=1.6); k.arch(-0.68, -0.4, 4.6, 6.3, 0.28, GOLDM, point=1.65); k.box((4.4, 0.7, 0.4), (0, 0.0, 3.3), paint=PALE); k.hole(-0.05, 2.2, 3.1, paint=VOID, point=0.8, deep=0.5); k.arch(-0.3, 0.3, 2.2, 3.1, 0.3, GOLDM, point=0.8)
    k.box((0.2, 0.14, 1.7), (0, 0.0, 3.8), paint=HULLD); [k.tube([(s * 0.1, 0.0, 4.9), (s * 0.7, 0.0, 5.0), (s * 0.85, 0.0, 4.5), (s * 0.4, 0.0, 4.3)], 0.09, HULLD, n=5) for s in (-1, 1)]
    for s in (-1, 1): k.fin([(s * 3.0, -0.3, 0), (s * 3.7, -0.4, 2.4), (s * 3.3, -0.3, 4.6), (s * 2.6, -0.2, 6.2)], [1.0, 1.1, 0.8, 0.1], [0.8, 0.8, 0.6, 0.2], HULL); burst(k, s * 4.2, -0.6, 3, 2.4, 0.36, CRP, 0.4, s)
    return k
def barracks(n):
    """The Ring of Arms: a round sparring floor under leaning blades of pale metal, arms racked before a dark hull."""
    k = Cap(n, 46, ST); k.fin([(-4.6, 2.0, 0), (-3.6, 2.4, 3.0), (0, 2.6, 4.6), (3.6, 2.4, 3.0), (4.6, 2.0, 0)], [1.6, 2.0, 2.4, 2.0, 1.6], [0.5] * 5, HULL, side=(0, 1, 0)); k.box((8.2, 1.4, 3.2), (0, 2.6, 0), paint=HULLD, taper=0.92); k.arch(1.0, 1.7, 5.4, 4.0, 0.45, GOLDM, point=0.8); k.hole(1.3, 5.4, 4.0, paint=ST.tones[0], point=0.8, deep=0.4); ogee(k, 1.3, 1.6, 2.7)
    [k.arch(1.1, 1.4, 0.8, 1.5, 0.12, GOLDM, s * 1.9, 0.9, 0.3) for s in (-1, 1)]; [k.hole(1.2, 0.8, 1.5, s * 1.9, 0.9, 0.3, GLOWP) for s in (-1, 1)]
    k.cyl(2.5, 2.4, 0.22, (0, -1.5, 0), n=24, paint=HULLD); k.cyl(2.0, 2.0, 0.06, (0, -1.5, 0.22), n=24, paint=PALE); k.basin([(1.6, 0.27), (1.6, 0.32), (1.42, 0.32), (1.42, 0.27)], (0, -1.5, 0), 24, GLOWP)
    for s in (-1, 1): slab(k, s * 3.2, 0.2, 4.4, 0.85, s * 0.5); slab(k, s * 4.0, -1.0, 3.2, 0.7, s * 0.4); k.rack(s * 2.6, 0.8, s * -10) if s < 0 else k.crystal((3.0, 0.8, 0), (0.2, 0, 1), 1.6, 0.26, CRP)
    return k
def sanctum(n):
    """The Anchorites' sanctum: a high hooded shell, violet light behind its tracery, candles and a floating crystal before it."""
    k = Cap(n, 47, ST); shell(k, 0, 1.2, 3.1, 6.0, 0, plates=6, gems=3, light=VIO); [shell(k, s * 3.9, 1.2, 1.3, 3.0, s * -12, plates=4, gems=1, light=VIO, door=False) for s in (-1, 1)]
    for s in (-1, 1): k.lathe([(0.3, 0), (0.18, 0.5), (0.34, 1.0), (0.42, 1.1)], (s * 2.0, -3.0, 0), 8, GOLDM); k.crystal((s * 2.0, -3.0, 1.0), (0, 0, 1), 0.9, 0.17, GLOWP); [k.cyl(0.08, 0.07, 0.4 + 0.12 * j, (s * (2.6 + 0.24 * j), -2.4 - 0.15 * j, 0), n=6, paint=WHITEL) for j in range(3)]
    return k
def tavern(n):
    """The inn: a wide hall of lit arches in two tiers under a hull roof, a dark curved bar before it."""
    k = Cap(n, 48, ST); k.box((8.0, 3.4, 4.4), (0, 0.9, 0), paint=HULLD, taper=0.93)
    for x in (-2.7, 0, 2.7): ogee(k, -0.86, 1.45, 2.1, x=x, z=0.05, light=GLOWP, dark=x == 0, tracery=x != 0, t=0.2); ogee(k, -0.72, 1.2, 1.35, x=x, z=2.7, light=GLOWP, dark=False, t=0.16)
    k.box((8.5, 1.1, 0.26), (0, -0.9, 2.4), paint=BRZ); k.box((8.6, 4.0, 0.34), (0, 0.8, 4.35), paint=GOLDM); m = k.mark(); [k.fin([(-4.4 + 2.2 * i + 1.1, -1.3, 0), (-4.4 + 2.2 * i + 1.1, 0.0, 1.0), (-4.4 + 2.2 * i + 1.1, 1.6, 1.1), (-4.4 + 2.2 * i + 1.1, 2.9, 0.1)], [2.1, 2.1, 2.1, 2.1], [0.26] * 4, HULL if i % 2 else P('#54497a', '#6e6294')) for i in range(4)]; k.group(m, loc=(0, 0, 4.6))
    for s in (-1, 1): slab(k, s * 4.0, -1.5, 4.6, 0.7, s * 0.4); k.table(s * 2.8, -3.0, 0.95)
    k.crystal((2.2, 1.4, 5.2), (0.3, 0.2, 1), 1.8, 0.34, CR); k.crystal((1.5, 1.6, 5.2), (-0.2, 0.2, 1), 1.2, 0.26, CRP); return k
def market(n):
    """The Traders' Tier: a dark canopy frame slung with cloth over counters of crates and goods."""
    k = Cap(n, 49, ST); k.box((7.4, 4.0, 0.24), (0, 0, 0), paint=BRZ); k.box((7.0, 3.6, 0.08), (0, 0, 0.24), paint=HULLD)
    for x in (-3.3, 0, 3.3): slab(k, x, 1.5, 4.0, 0.55, 0); slab(k, x, -1.6, 3.1, 0.5, 0)
    k.box((7.6, 0.4, 0.35), (0, 1.5, 3.95), paint=GOLDM); k.box((7.6, 0.4, 0.3), (0, -1.6, 3.05), paint=GOLDM); [k.awning(x, 1.5, 3.2, 3.2, 4.1, 3.4, [CLOTH, P('#6a4a9c', '#8464b8')], 4, 0.3) for x in (-1.65, 1.65)]; [k.box((2.4, 0.7, 0.9), (x, -0.8, 0.3), paint=HULL) for x in (-1.65, 1.65)]; [k.box((2.6, 0.9, 0.12), (x, -0.8, 1.2), paint=GOLDM) for x in (-1.65, 1.65)]; k.goods(-1.65, -0.8, 1.3, 2.0, 0.4, 6); [k.crystal((1.65 + (i - 2) * 0.42, -0.8, 1.3), (0.1 * (i - 2), 0, 1), 0.4, 0.11, (CR, CRP, CRG)[i % 3]) for i in range(5)]
    [k.box((0.9, 0.75, 0.6), (x, y, z), rot=(0, 0, t), paint=HULL) for x, y, z, t in ((-3.0, 0.6, 0.3, 8), (-2.9, 0.6, 0.9, 20), (3.0, 0.7, 0.3, -10))]; k.box((6.8, 0.2, 2.4), (0, 1.7, 0.3), paint=HULLD); return k
def blacksmith(n):
    k = Cap(n, 50, ST); k.box((5.4, 1.2, 3.4), (0, 1.6, 0), paint=HULLD, taper=0.9); k.fin([(0, 2.4, 3.6), (0, 1.0, 4.4), (0, -0.8, 3.7)], [5.8, 5.6, 4.8], [0.3, 0.3, 0.2], HULL); [slab(k, s * 2.4, -0.7, 3.7, 0.55, 0) for s in (-1, 1)]; k.lathe([(1.2, 0), (0.95, 0.7), (1.2, 1.1), (0.95, 1.1), (0.8, 0.8)], (-0.9, 0.5, 0), 10, BRZ); k.flame(-0.9, 0.5, 0.9, 1.1, BLUEF, WHITEL); k.crystal((-0.9, 1.1, 1.0), (0, 0.1, 1), 2.0, 0.3, CRP); k.anvil(0.9, -0.6, 1.15, 8); k.rack(2.2, 0.6, -10); k.star(0, 0.98, 2.6, 0.4, GOLDM, 6); return k
def home_a(n): k = Cap(n, 51, ST); shell(k, 0, 0.3, 2.3, 4.4, plates=5, gems=2); return k
def home_b(n): k = Cap(n, 52, ST); shell(k, -0.9, 0.3, 2.0, 3.9, 6, plates=5, gems=2, gem=CRP); shell(k, 2.1, 0.7, 1.4, 2.7, -16, plates=4, gems=1, light=VIO); return k
def crystal(n): k = Cap(n, 53, ST); burst(k, 0, 0, 5, 3.3, 0.45, CR, 0.5); return k
def lamp(n): k = Cap(n, 54, ST); k.lathe([(0.42, 0), (0.24, 0.3), (0.14, 1.0), (0.2, 1.5), (0.4, 1.75), (0.3, 1.8)], (0, 0, 0), 8, GOLDM); k.crystal((0, 0, 1.65), (0, 0, 1), 0.95, 0.2, GLOWP); [k.fin([(s * 0.3, 0, 1.7), (s * 0.5, 0, 2.1), (s * 0.32, 0, 2.6)], [0.16, 0.16, 0.02], [0.08, 0.08, 0.02], GOLDM) for s in (-1, 1)]; return k
def crate(n): k = Cap(n, 55, ST); k.box((0.95, 0.75, 0.62), paint=HULL, taper=0.94); k.box((1.02, 0.82, 0.13), (0, 0, 0.46), paint=GOLDM); k.box((0.2, 0.86, 0.3), (0, 0, 0.12), paint=PALE); return k
if __name__ == '__main__': main({f.__name__: f for f in (naaru, church, hologram, totems, arch, barracks, sanctum, tavern, market, blacksmith, home_a, home_b, crystal, lamp, crate)}, 'ex')
