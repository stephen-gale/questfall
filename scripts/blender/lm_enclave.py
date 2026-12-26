# Plaguelands: The Scarlet Enclave (Steve 2026-12-26: "Do death knights start"), every place its own model, from its WoW picture: Acherus
# hanging over its scorched landing, Havenshire's mine, mill, stables and farms, Light's Point with its tower and beached fleet, and
# New Avalon: the wall, the forge, the tavern, the town hall, the Scarlet Hold, the orchard, the chapel, the crypt, the overlook and
# the harbour. The kit: human.py.
#
#   python scripts/blender/lm_enclave.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from human import *
ROCK = Paint('#5c6066', top='#8c9090', dark=0.55, blotch=0.32, var='#4c5056', smooth=True)  # (the grey rock of its hills, lm_breach.py's)

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
PALE = Stone('#c4c6c4', '#aeb3b6', '#d2d0c8', '#d8d6cc', '#8492a0', '#747a80')
TILES = Roof('#b0342a', '#8f2820', '#66201a'); TERRA = Roof('#b05a34', '#944626', '#6c3420')
WEATHER = P('#9a917f', '#aaa08c', 0.75, 0.32, var='#857c6c'); FENCE_W = P('#a8a294', '#bcb6a6', 0.75, 0.3)
LIT = Paint('#f0b040', dark=1.0, glow=('#e09828', 0.32)); FIRE = Paint('#ff9830', dark=1.0, glow=('#ff7818', 0.5))
BANNER = P('#a81c1a', '#c42c24'); BLACKC = P('#1e1a1e', '#2c262a', 0.85, 0.2); REDC = P('#c42a1c', '#dc3a24', 0.8, 0.2)
HULL = P('#8a4e22', '#a86630', 0.7, 0.35, var='#74401c'); HULL_D = P('#3a2a24', '#4a362c', 0.75, 0.3); DECK = P('#9a7448', '#b08a5a', 0.75, 0.3)
HAY = Paint('#a8842c', top='#d0a840', dark=0.65, blotch=0.35); APPLE = Paint('#c02430', top='#e04848', dark=0.8, blotch=0.1, smooth=True)
CROWN = Paint('#3f6a24', top='#74963a', dark=0.5, blotch=0.42, smooth=True); BARK = P('#5e4430', '#765a40', 0.7, 0.35); ROPE = P('#b09a6a', '#c4ae7c')
SAR = P('#3c3a52', '#54506e', 0.7, 0.35, var='#322f46'); SAR_L = P('#5c5a78', '#74729a', 0.7, 0.3); BONE = Paint('#b9bfb4', top='#d6dacc', dark=0.7, blotch=0.2, var='#a6aca4', smooth=True); BLADE = P('#7c94a4', '#a8c0cc', 0.7, 0.25)
VILE = Paint('#7ce860', dark=1.0, glow=('#40d030', 0.45)); RUNE = Paint('#70c8f0', dark=1.0, glow=('#38a0e8', 0.42)); CHAR = Paint('#3a3034', top='#4e4246', dark=0.7, blotch=0.4)

def V(*a): return Vector(a)
def ringpts(r, z, n, at=(0, 0), t=0.0): return [(at[0] + math.cos((i + t) / n * math.tau) * r, at[1] + math.sin((i + t) / n * math.tau) * r, z) for i in range(n + 1)]
def lathe(k, prof, at, n, paint, turn=0.0):
    """A shape turned on a wheel: (radius, height) from its foot up."""
    x, y, z = at; v = [(x + math.cos((i + turn) / n * math.tau) * r, y + math.sin((i + turn) / n * math.tau) * r, z + h) for r, h in prof for i in range(n)]
    k.mesh(v, [[j * n + i, j * n + (i + 1) % n, j * n + n + (i + 1) % n, j * n + n + i] for j in range(len(prof) - 1) for i in range(n)] + [list(range(n)), [(len(prof) - 1) * n + i for i in range(n)]], paint)
def crest(k, x, y, z, s=1.0):
    """The Crusade's red banner with its pale flame."""
    k.prism([(x - 0.45 * s, z), (x, z - 0.18 * s), (x + 0.45 * s, z), (x + 0.45 * s, z + 1.5 * s), (x - 0.45 * s, z + 1.5 * s)], y - 0.05, y + 0.05, BANNER); L = P('#e8d8a8', '#f4e8c0')
    k.prism([(x - 0.07 * s, z + 0.25 * s), (x + 0.07 * s, z + 0.25 * s), (x + 0.07 * s, z + 1.25 * s), (x - 0.07 * s, z + 1.25 * s)], y - 0.09, y - 0.03, L); k.prism([(x - 0.27 * s, z + 0.82 * s), (x + 0.27 * s, z + 0.82 * s), (x + 0.2 * s, z + 1.0 * s), (x - 0.2 * s, z + 1.0 * s)], y - 0.09, y - 0.03, L)
    k.tube([(x - 0.55 * s, y, z + 1.52 * s), (x + 0.55 * s, y, z + 1.52 * s)], 0.05 * s, TIMBER_D, n=5)
def bale(k, x, y, z=0, turn=0): k.box((1.0, 0.62, 0.55), (x, y, z), rot=(0, 0, turn), paint=HAY, jitter=0.04); [k.box((0.05, 0.65, 0.57), (x + math.cos(math.radians(turn)) * d, y + math.sin(math.radians(turn)) * d, z), rot=(0, 0, turn), paint=ROPE) for d in (-0.25, 0.25)]
def barrel(k, x, y, r=0.32, h=0.85): lathe(k, [(r * 0.82, 0), (r, h * 0.35), (r, h * 0.65), (r * 0.82, h)], (x, y, 0), 9, TIMBER); [k.cyl(r * 0.98, r * 0.98, 0.06, (x, y, z), n=9, paint=IRON) for z in (h * 0.2, h * 0.76)]
def crate(k, x, y, s=0.8, z=0, turn=0): k.box((s, s, s), (x, y, z), rot=(0, 0, turn), paint=PLANK); [k.box((s * 1.05, s * 1.05, s * 0.13), (x, y, z + q * s), rot=(0, 0, turn), paint=TIMBER) for q in (0, 0.88)]
def cannon(k, x, y, turn):
    """A ship's gun run ashore: a green-bronze ring for its cradle, its barrel out over the timber."""
    m = k.mark(); BR = P('#4c6a5c', '#6e9080', 0.7, 0.25); k.box((1.3, 2.0, 0.42), (0, 0.1, 0.35), paint=TIMBER_D)
    for q in (-1, 1): [k.cyl(0.42, 0.42, 0.16, (q * 0.74 - 0.08, y0, 0.42), rot=(0, 90, 0), n=9, paint=TIMBER) for y0 in (-0.55, 0.75)]; k.tube([(q * 0.42, math.cos(a) * 0.75 + 0.1, 0.85 + math.sin(a) * 0.75) for a in [math.pi * i / 6 for i in range(7)]], 0.13, BR, n=5)
    k.cyl(0.42, 0.3, 2.3, (0, 0.85, 1.05), rot=(80, 0, 0), n=10, paint=IRON); k.cyl(0.4, 0.4, 0.22, (0, -1.35, 1.44), rot=(80, 0, 0), n=10, paint=REDC); k.cyl(0.22, 0.22, 0.05, (0, -1.6, 1.485), rot=(80, 0, 0), n=10, paint=VOID); k._turned(m, (x, y), turn)

def ship(k, at, turn, s=1.0, oars=True):
    """One of the Scarlet fleet: a deep red-brown hull banded in lighter wales, an open ribbed prow, two masts of black and red striped sails."""
    m = k.mark(); N = 12; L = 12.0
    def sec(t):
        w = 1.75 * (math.sin(min(1, t * 1.25 + 0.1) * math.pi * 0.5) ** 0.8) * (1 - 0.35 * max(0, t - 0.72) / 0.28 * 0.8) if t < 0.99 else 1.25
        deck = 2.35 + 1.5 * (2 * t - 0.85) ** 2 * (0.75 if t < 0.42 else 0.8); keel = 0.05 + 1.35 * max(0, 0.16 - t) / 0.16; return w * max(0.06, min(1, t / 0.1) ** 0.6), deck, keel
    X = lambda t: -L / 2 + L * t
    for band, (a, b), p in ((0, (0.0, 0.42), HULL_D), (1, (0.42, 0.72), HULL), (2, (0.72, 1.0), HULL)):
        v = []; f = []
        for i in range(N + 1):
            t = i / N; w, d, kz = sec(t)
            for q in (-1, 1):
                for u in (a, b): e = 0.25 + 0.75 * min(1, u / 0.55) ** 0.6 + (0.05 if u > 0.7 else 0); v.append((X(t), q * w * e, kz + (d - kz) * u))
        for i in range(N):
            o, n_ = i * 4, i * 4 + 4; f += [[o, n_, n_ + 1, o + 1], [o + 2, o + 3, n_ + 3, n_ + 2]]
        f += [[0, 1, 3, 2], [N * 4, N * 4 + 2, N * 4 + 3, N * 4 + 1]]
        if band == 0: f += [[i * 4, i * 4 + 2, i * 4 + 6, i * 4 + 4] for i in range(N)]
        k.mesh(v, f, p)
    k.mesh([(X(i / N), q * sec(i / N)[0] * 0.97, sec(i / N)[1] - 0.45) for i in range(N + 1) for q in (-1, 1)], [[i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2] for i in range(N)], DECK)
    for q in (-1, 1):  # (wales, rail, gun ports, oars)
        for u, r, p in ((0.42, 0.1, P('#b87a3c', '#d09450')), (0.72, 0.09, P('#b87a3c', '#d09450')), (1.0, 0.13, P('#a86a30', '#c08444'))):
            k.tube([(X(i / N), q * sec(i / N)[0] * (1.05 if u > 0.4 else 0.95) * (0.25 + 0.75 * min(1, u / 0.55) ** 0.6 + (0.02 if u > 0.7 else 0)), sec(i / N)[2] + (sec(i / N)[1] - sec(i / N)[2]) * u) for i in range(N + 1)], r, p, n=5)
        for i in range(5): t = 0.3 + i * 0.12; w, d, kz = sec(t); k.box((0.5, 0.22, 0.42), (X(t), q * w * 1.03, kz + (d - kz) * 0.5), paint=P('#c89040', '#dca858')); k.box((0.34, 0.28, 0.28), (X(t), q * w * 1.03, kz + (d - kz) * 0.5 + 0.07), paint=VOID)
        if oars: [k.tube([(X(t), q * 1.5, 1.7), (X(t) + 0.5, q * 3.3, 0.12)], [0.07, 0.1], TIMBER, n=4) for t in (0.4, 0.58)]
        # (The stern cabin's ribs, and its lit panes.)
        for t in (0.8, 0.88, 0.96): w, d, kz = sec(t); k.tube([(X(t), q * w * 1.05, d), (X(t) + 0.1, q * w * 0.95, d + 0.85), (X(t) + 0.15, 0, d + 1.15)], 0.1, P('#b87a3c', '#d09450'), n=5)
    k.box((2.2, 2.4, 0.9), (X(0.89), 0, 3.0), paint=HULL); k.box((0.12, 1.9, 0.75), (X(1.0) + 0.02, 0, 2.7), paint=LIT); [k.box((0.18, 0.1, 0.85), (X(1.0) + 0.04, y, 2.65), paint=TIMBER_D) for y in (-0.95, -0.32, 0.32, 0.95)]
    k.tube([(X(0.05), 0, 3.0), (X(0) - 1.0, 0, 3.55), (X(0) - 2.4, 0, 3.95)], [0.2, 0.16, 0.06], P('#a86a30', '#c08444'), n=6)
    for q in (-1, 1): k.tube([(X(0.0), q * 0.1, 1.5), (X(0) - 1.3, q * 0.1, 3.2)], 0.09, P('#a86a30', '#c08444'), n=5)
    for x, H, W, z0 in ((X(0.3), 7.6, 3.5, 3.5), (X(0.62), 9.4, 4.4, 3.9)):
        k.tube([(x, 0, 1.4), (x + 0.12, 0, H)], [0.2, 0.09], TIMBER, n=7)
        for lo, hi, w0, w1 in ((z0, z0 + (H - z0) * 0.55, W, W * 0.74), (z0 + (H - z0) * 0.58, H - 0.5, W * 0.7, W * 0.42)):
            for z, w in ((lo, w0), (hi, w1)): k.tube([(x - 0.12, -w / 2 - 0.25, z), (x - 0.12, w / 2 + 0.25, z)], 0.08, P('#a86a30', '#c08444'), n=5)
            for j in range(7):  # (its stripes, bellied forward)
                g = []
                for r in range(5):
                    u = r / 4; w = w0 + (w1 - w0) * u; b = math.sin(u * math.pi) * 0.55
                    for c in (j / 7, (j + 1) / 7): g.append((x - 0.2 - b * math.sin(max(0.12, min(0.88, c)) * math.pi), (c - 0.5) * w, lo + (hi - lo) * u))
                p = REDC if j % 2 else BLACKC; k.mesh(g + [(a + 0.05, b, c) for a, b, c in g], [[r * 2, r * 2 + 1, r * 2 + 3, r * 2 + 2] for r in range(4)] + [[10 + r * 2, 12 + r * 2, 13 + r * 2, 11 + r * 2] for r in range(4)], p)
        for q in (-1, 1): k.tube([(x + 0.1, 0, H - 0.3), (x + 1.2, q * 1.6, 2.8)], 0.025, ROPE, n=3, cap=False); k.tube([(x + 0.1, 0, H - 0.3), (x - 0.3, q * 1.7, 2.6)], 0.025, ROPE, n=3, cap=False)
    k.tube([(X(0.3), 0, 7.4), (X(0) - 2.3, 0, 3.95)], 0.025, ROPE, n=3, cap=False); k.tube([(X(0.62), 0, 9.2), (X(0.3) + 0.1, 0, 7.4)], 0.025, ROPE, n=3, cap=False)
    k.group(m, scale=s); k._turned(m, at, turn)

def stilts(k, x, y, turn=0, h=2.3):
    """The beach's spindly lookout."""
    m = k.mark(); [k.tube([(q * 0.75, w * 0.75, 0), (q * 0.55, w * 0.55, h)], 0.1, WEATHER, n=5) for q in (-1, 1) for w in (-1, 1)]; k.box((1.6, 1.6, 0.14), (0, 0, h), paint=PLANK); [k.box((1.6, 0.09, 0.42), (0, q * 0.76, h + 0.14), paint=WEATHER) for q in (-1, 1)]; [k.box((0.09, 1.6, 0.42), (q * 0.76, 0, h + 0.14), paint=WEATHER) for q in (-1,)]
    for q in (-1, 1): k.tube([(-0.72, q * 0.72, 0.2), (0.6, q * 0.6, h - 0.3)], 0.06, WEATHER, n=4)
    for i in range(6): k.box((0.55, 0.07, 0.07), (0, -0.86 + i * 0.03, 0.3 + i * 0.36), paint=TIMBER)
    [k.tube([(q * 0.3, -0.9, 0), (q * 0.26, -0.66, h + 0.3)], 0.05, TIMBER, n=4) for q in (-1, 1)]; k._turned(m, (x, y), turn)

def acherus(name):
    """Acherus: a drum of violet brick plates in a cage of bone ribs, two spires on its crown, great blades hooked down round it, hung on
    its chains over a scorched landing with the runed circle its knights go up and down by."""
    k = Human(name, 71, GREY); C = (0, 3.0); Z = 3.4; n = 12
    lathe(k, [(1.4, 0), (3.4, 0.55), (5.4, 1.5), (6.6, 2.6), (6.9, 3.5), (6.2, 3.7), (4.6, 4.4), (2.9, 4.75), (2.5, 4.4), (0.4, 4.3)], (*C, Z), n, SAR, 0.5)
    for i in range(n):  # (brick plates between the ribs, in three rings)
        for r0, z0, r1, z1, rows in ((3.5, 0.5, 5.4, 1.45, 2), (5.5, 1.5, 6.62, 2.62, 2), (6.95, 2.62, 7.0, 3.4, 1), (6.2, 3.74, 4.7, 4.42, 2), (4.6, 4.45, 3.0, 4.8, 2)):
            for r in range(rows):
                for c in range(3):
                    a0, a1 = [(i + 0.5 + 0.12 + 0.76 * (c + e) / 3) / n * math.tau for e in (0.04, 0.96)]; u0, u1 = (r + 0.05) / rows, (r + 0.95) / rows; q = []
                    for u, a in ((u0, a0), (u0, a1), (u1, a1), (u1, a0)): R = r0 + (r1 - r0) * u; q.append((C[0] + math.cos(a) * R * 1.0, C[1] + math.sin(a) * R * 1.0, Z + z0 + (z1 - z0) * u))
                    d = V(math.cos((a0 + a1) / 2) * (z1 - z0), math.sin((a0 + a1) / 2) * (z1 - z0), (r0 - r1)); d.normalize(); d = d * 0.16; k.mesh([V(*p) + d for p in q] + [V(*p) - d * 0.3 for p in q], [[0, 1, 2, 3], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]], SAR_L if (i + r + c) % 3 else SAR)
        a = (i + 0.5) / n * math.tau; k.tube([(C[0] + math.cos(a) * R, C[1] + math.sin(a) * R, Z + h) for R, h in ((1.5, -0.1), (3.5, 0.45), (5.5, 1.4), (6.75, 2.5), (7.2, 3.3), (6.4, 3.95), (4.6, 4.65), (2.8, 5.05))], [0.16, 0.24, 0.3, 0.34, 0.36, 0.3, 0.24, 0.16], BONE, n=6)
        if i % 2: k.tube([(C[0] + math.cos(a) * R, C[1] + math.sin(a) * R, Z + h) for R, h in ((7.1, 3.3), (7.7, 3.6), (8.0, 4.4))], [0.26, 0.18, 0.02], BONE, n=5)
    k.tube(ringpts(2.7, Z + 4.95, 16, C), 0.28, BONE, n=6); k.cyl(2.45, 2.45, 0.05, (*C, Z + 4.42), n=16, paint=VILE); k.ball(0.75, (*C, Z + 4.75), scale=(1, 1, 0.7), paint=VILE, sub=2); [k.tube([(C[0] + math.cos(a) * 2.5, C[1] + math.sin(a) * 2.5, Z + 4.9), (C[0] + math.cos(a) * 1.3, C[1] + math.sin(a) * 1.3, Z + 5.5), (C[0] + math.cos(a) * 0.5, C[1] + math.sin(a) * 0.5, Z + 5.0)], [0.2, 0.14, 0.03], BONE, n=5) for a in [i * math.tau / 6 for i in range(6)]]
    k.cyl(1.35, 1.35, 0.06, (*C, Z - 0.05), n=14, paint=VILE); lathe(k, [(0.05, -1.2), (0.7, -0.5), (1.5, 0.05)], (*C, Z), 10, SAR)
    for q in (-1, 1):  # (the two spires on its crown, and the blades hooked down at the sides)
        k.box((1.2, 1.2, 2.4), (q * 3.3, C[1] + 3.3, Z + 3.7), paint=SAR, taper=0.75); k.hip(0.95, 0.95, Z + 6.0, 1.9, Roof('#4a4866', '#3c3a54', '#b9bfb4'), at=(q * 3.3, C[1] + 3.3), rows=3, over=0.12); [k.tube([(q * 3.3 + sx * 0.6, C[1] + 3.3 + sy * 0.6, Z + 3.8), (q * 3.3 + sx * 0.5, C[1] + 3.3 + sy * 0.5, Z + 6.2), (q * 3.3 + sx * 0.75, C[1] + 3.3 + sy * 0.75, Z + 7.0)], [0.14, 0.12, 0.02], BONE, n=4) for sx in (-1, 1) for sy in (-1, 1)]
        for ang, L in ((-38, 1.0), (8, 0.85)):
            a = math.radians(ang) if q > 0 else math.pi - math.radians(ang); d = V(math.cos(a), math.sin(a), 0); o = V(*C, Z); pts = [o + d * R + V(0, 0, h) for R, h in ((6.6, 3.0), (8.2, 3.7), (9.4, 2.4), (9.7, 0.2), (9.0, -2.4 * L))]; k.tube(pts, [0.5, 0.75, 0.8, 0.55, 0.03], BLADE, n=6, flat=(0.45, 1.0)); k.tube(pts[:3], [0.62, 0.72, 0.3], BONE, n=6)
    # A skull over the prow, its jaw open on the way down.
    m = k.mark(); k.ball(1.0, (0, 0, 0.5), scale=(1.0, 0.8, 0.95), paint=BONE, sub=2); k.box((1.1, 0.7, 0.7), (0, -0.35, -0.55), paint=BONE, taper=1.15)
    for q in (-1, 1): k.ball(0.27, (q * 0.4, -0.72, 0.42), scale=(1.1, 0.6, 0.85), paint=RUNE, sub=1); k.tube([(q * 0.75, 0, 1.0), (q * 1.5, 0.1, 1.5), (q * 1.7, -0.3, 2.5)], [0.3, 0.22, 0.02], BONE, n=6)
    k.prism([(-0.12, 0.0), (0.12, 0.0), (0, 0.3)], -0.86, -0.6, VOID); [k.box((0.14, 0.1, 0.3), (-0.42 + i * 0.21, -0.74, -0.62), paint=VOID if i % 2 else BONE) for i in range(5)]; k.group(m, loc=(0, C[1] - 7.1, Z + 3.1))
    # Its chains, the scorched ground, the runed circle.
    for x, y in ((-6.6, -3.0), (6.6, -3.0), (-7.4, 7.8), (7.4, 7.8)):
        a = V(x, y, 0.1); b = V(x * 0.62, C[1] + (y - C[1]) * 0.62, Z + 2.2)
        for i in range(9): p = a.lerp(b, (i + 0.5) / 9) - V(0, 0, 0.6 * math.sin((i + 0.5) / 9 * math.pi)); k.tube([(p.x + math.cos(t) * 0.24 * (1 if i % 2 else 0.35), p.y + math.sin(t) * 0.24 * (0.35 if i % 2 else 1), p.z + math.sin(t + 0.7) * 0.32) for t in [j / 7 * math.tau for j in range(8)]], 0.075, IRON, n=4)
        k.rock(0.8, (x, y, 0), scale=(1, 1, 0.8), paint=CHAR, sub=2); k.tube([(x, y, 0.2), (x * 1.04, y - 0.2, 1.5)], [0.3, 0.03], BLADE, n=5)
    st = k.st; [k.cyl(r, r - 0.12, 0.16, (0, -5.6, z), n=20, paint=p) for r, z, p in ((3.0, 0, SAR), (2.6, 0.14, SAR_L))]; k.tube(ringpts(2.2, 0.33, 22, (0, -5.6)), 0.07, RUNE, n=4); k.tube(ringpts(1.2, 0.33, 16, (0, -5.6)), 0.06, RUNE, n=4)
    for i in range(8): a = i / 8 * math.tau; m = k.mark(); k.box((0.09, 0.5, 0.05), (0, 0, 0.3), rot=(0, 0, 18 if i % 2 else -18), paint=RUNE); k.box((0.3, 0.09, 0.05), (0.05, 0.08, 0.3), rot=(0, 0, 40), paint=RUNE); k._turned(m, (math.cos(a) * 1.7, -5.6 + math.sin(a) * 1.7), math.degrees(a))
    for a in (35, 145, 215, 325): t = math.radians(a); x, y = math.cos(t) * 3.2, -5.6 + math.sin(t) * 3.2; k.tube([(x, y, 0), (x * 1.12, y, 1.0), (x * 0.95, y, 2.1)], [0.32, 0.24, 0.02], BLADE, n=5); k.ball(0.16, (x * 0.98, y, 0.9), paint=RUNE, sub=1)
    for x, y, r in ((-3.4, 1.0, 0.9), (3.2, 2.4, 1.1), (0.4, 5.4, 1.2), (-2.2, 5.0, 0.8)): k.rock(r, (x, y, 0), scale=(1.2, 1, 0.5), paint=CHAR, sub=2)
    return k

def mine(name):
    """Havenshire's: a plank shed under red shingles up on stout legs before the hole in the hill, tall lapped-board screens leaning about
    it, the rails, the pit props, the spoil."""
    k = Human(name, 72, GREY)
    for x, y, r, s in ((-3.6, 5.4, 3.0, (1.2, 0.9, 1.1)), (3.9, 5.6, 3.2, (1.2, 0.9, 1.15)), (0.2, 6.8, 3.2, (1.3, 0.9, 1.35)), (-6.4, 3.6, 1.9, (1, 1, 0.9)), (6.8, 3.8, 2.0, (1, 1, 0.9))): k.rock(r, (x, y, 0), scale=s, paint=ROCK, sub=2, rough=0.35)
    k.prism([(-1.4, 0), (1.4, 0), (1.25, 2.3), (0.6, 2.95), (-0.6, 2.95), (-1.25, 2.3)], 3.6, 4.6, VOID); [k.box((0.36, 0.5, 2.7), (q * 1.4, 3.6, 0), rot=(0, q * -4, 0), paint=TIMBER) for q in (-1, 1)]; k.box((3.6, 0.5, 0.42), (0, 3.55, 2.65), paint=TIMBER)
    m = k.mark(); H = 1.5; [k.box((0.36, 0.36, H + 0.1), (x, y, 0), paint=TIMBER_D) for x in (-1.45, 1.45) for y in (-1.8, 0, 1.8)]; k.box((3.7, 4.4, 0.2), (0, 0, H), paint=PLANK)
    for i in range(6): k.box((3.3, 4.0, 0.36), (0, 0, H + 0.2 + i * 0.36), rot=(0, 0, k.r.uniform(-0.8, 0.8)), paint=WEATHER if i % 2 else OLDWOOD)
    for q in (-1, 1): [k.box((0.3, 0.3, 2.3), (q * 1.66, y, H + 0.1), paint=TIMBER) for y in (-2.0, 2.0)]
    k.pitched(1.65, H + 2.35, 1.6, -2.5, 2.5, TILES, rows=5, ends=WEATHER, sag=0.18, over=0.4); k.window(0, -2.04, H + 0.95, 0.75, 0.8, glass=LIT); k.group(m, rot=(0, 0, 14)); k.group(m, loc=(-3.0, -0.4, 0))
    for x, y, a, h in ((-6.9, -0.4, 24, 2.3), (-5.6, 1.6, 10, 2.9), (4.4, 2.2, -10, 2.8), (6.8, 1.0, -26, 2.5)):  # (the screens)
        m = k.mark(); [k.box((2.1, 0.12, h / 7 * 1.08), (k.r.uniform(-0.05, 0.05), -0.08 if i % 2 else 0, i * h / 7), paint=P('#96623a', '#ae7a4c', 0.75, 0.3) if i % 2 else P('#80522e', '#98683e', 0.75, 0.3)) for i in range(7)]; [k.box((0.18, 0.2, h + 0.2), (q * 0.85, 0.16, 0), paint=TIMBER_D) for q in (-1, 1)]; k.group(m, rot=(-7, 0, 0)); k._turned(m, (x, y), a)
    pts = [(0.4, 3.4), (0.6, 0.4), (1.6, -2.4), (3.4, -4.8)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        L = math.hypot(bx - ax, by - ay); u = ((bx - ax) / L, (by - ay) / L); [k.tube([(ax - u[1] * q, ay + u[0] * q, 0.14), (bx - u[1] * q, by + u[0] * q, 0.14)], 0.06, IRON, n=4) for q in (-0.4, 0.4)]
        for i in range(int(L / 0.62)): t = (i + 0.5) * 0.62; k.box((1.25, 0.2, 0.09), (ax + u[0] * t, ay + u[1] * t, 0.03), rot=(0, 0, math.degrees(math.atan2(u[1], u[0])) - 90 + k.r.uniform(-4, 4)), paint=TIMBER_D)
    m = k.mark(); k.box((1.1, 1.5, 0.7), (0, 0, 0.42), paint=P('#5a4a40', '#6e5c50'), taper=1.25); [k.cyl(0.26, 0.26, 0.12, (q * 0.5 - 0.06, w, 0.28), rot=(0, 90, 0), n=8, paint=IRON) for q in (-1, 1) for w in (-0.45, 0.45)]; [k.rock(0.32, (k.r.uniform(-0.35, 0.35), k.r.uniform(-0.5, 0.5), 1.1), paint=P('#6c7484', '#98a4b4'), sub=1) for _ in range(5)]; k._turned(m, (1.35, -1.6), -22)
    k.box((0.22, 0.22, 2.6), (4.6, -1.6, 0), paint=TIMBER); k.box((0.18, 1.9, 0.18), (4.6, -2.2, 2.4), paint=TIMBER); k.tube([(4.6, -3.0, 2.4), (4.6, -3.0, 1.2)], 0.03, ROPE, n=4); lathe(k, [(0.2, 0), (0.3, 0.45)], (4.6, -3.0, 0.8), 8, TIMBER)
    for x, y in ((5.8, -3.4), (6.4, -2.8), (-6.2, -3.0)): crate(k, x, y, 0.75, 0, x * 7)
    barrel(k, -5.4, -3.6); barrel(k, -4.8, -3.9); [k.rock(k.r.uniform(0.3, 0.6), (k.r.uniform(4.2, 7.2), k.r.uniform(-5.6, -4.4), 0), paint=ROCK) for _ in range(5)]; k.cart(-1.6, -5.4, 58); return k

def mill(name):
    """Havenshire's mill: the open saw hall on whole trunks, its long red roof turned up at the ends and a bowed one over the saw, a tall
    little cupola, felled trunks lying as they were left."""
    k = Human(name, 73, GREY); T = P('#6a4634', '#825a44', 0.75, 0.35); BR = Paint('#4c5a48', top='#74806a', dark=0.6, blotch=0.4)
    for x in (-3.9, 3.9): k.cyl(1.0, 0.72, 3.6, (x, 2.6, 0), n=10, paint=T, jitter=0.1); [k.tube([(x + math.cos(a) * 0.7, 2.6 + math.sin(a) * 0.7, 0.6), (x + math.cos(a) * 1.6, 2.6 + math.sin(a) * 1.6, 0)], [0.34, 0.1], T, n=5) for a in (0.4, 2.2, 3.9, 5.4)]
    k.box((11.2, 0.6, 0.6), (0, 2.2, 3.4), paint=T); k.box((11.2, 0.6, 0.6), (0, 4.2, 3.4), paint=T)
    for i in range(5): k.box((9.0, 2.6, 0.42), (0, 3.2, 3.95 + i * 0.42), rot=(0, 0, k.r.uniform(-0.5, 0.5)), paint=WEATHER if i % 2 else OLDWOOD)
    for i in range(9): k.box((0.16, 2.72, 2.2), (-4.2 + i * 1.05, 3.2, 3.95), rot=(0, 24 if i % 2 else -24, 0), paint=TIMBER_D)
    m = k.mark(); k.pitched(1.6, 0, 1.1, -5.4, 5.4, TILES, rows=4, sag=0.35, lift=0.7, over=0.65, ends=OLDWOOD); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0, 3.2, 6.0))
    k.box((1.3, 1.3, 0.3), (1.8, 3.2, 6.9), paint=T); [k.box((0.2, 0.2, 1.4), (1.8 + sx * 0.5, 3.2 + sy * 0.5, 7.1), rot=(sy * 5, -sx * 5, 0), paint=T) for sx in (-1, 1) for sy in (-1, 1)]; k.hip(1.15, 1.15, 8.4, 0.8, TILES, at=(1.8, 3.2), rows=3, over=0.32)
    for x in (-2.6, -0.9, 0.9, 2.6): k.cyl(0.42, 0.34, 2.7, (x, -0.6, 0), n=8, paint=T, jitter=0.05); k.box((0.95, 0.95, 0.42), (x, -0.6, 0), paint=GREY.foot)
    k.box((6.4, 0.42, 0.42), (0, -0.6, 2.6), paint=T); m = k.mark(); k.pitched(1.5, 0, 0.8, -3.6, 3.6, TILES, rows=5, sag=-0.5, over=0.5); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0, 0.6, 2.95))
    k.box((5.6, 2.8, 0.25), (0, 0.7, 0), paint=GREY.foot); [k.box((0.6, 2.8, 0.1), (-2.5 + i * 0.63, 0.7, 0.25), paint=PLANK if i % 2 else WEATHER) for i in range(9)]
    k.box((3.4, 0.9, 0.6), (0, 0.6, 0.35), paint=T); k.cyl(0.85, 0.85, 0.07, (0.4, 0.6, 1.0), rot=(0, 90, 0), n=20, paint=P('#a4acb4', '#ccd2d8')); [k.box((0.08, 0.2, 0.16), (0.435, 0.6 + math.cos(a) * 0.88, 1.0 + math.sin(a) * 0.88 - 0.08), paint=IRON) for a in [i / 20 * math.tau for i in range(20)]]; k.cyl(0.3, 0.3, 2.6, (-1.7, 0.6, 1.2), rot=(0, 90, 0), n=9, paint=TIMBER)
    # Felled trunks, one with the saw still in it, the trimmings, stacks and a peasant's block.
    for x, y, r, L, a in ((3.4, -4.4, 0.62, 3.6, 28), (5.6, -2.6, 0.34, 2.8, 48), (-4.6, -4.6, 0.55, 3.8, -62)):
        m = k.mark(); k.cyl(r, r * 0.92, L, (0, L / 2, r), rot=(90, 0, 0), n=10, paint=BR, jitter=0.05); [k.cyl(r * 0.84, r * 0.84, 0.05, (0, q * L / 2 + 0.03, r), rot=(90, 0, 0), n=10, paint=LOGEND) for q in (-1, 1)]; k.tube([(0, L * 0.2, r * 1.8), (0.5, L * 0.25, r * 2.8)], [0.12, 0.03], BR, n=5); k._turned(m, (x, y), a)
    m = k.mark(); k.box((2.0, 0.05, 0.3), (0, 0, 1.05), paint=P('#a4acb4', '#ccd2d8')); [k.box((0.14, 0.12, 0.42), (q * 1.05, 0, 1.0), paint=TIMBER) for q in (-1, 1)]; k._turned(m, (3.1, -4.1), 28)
    k.logs(-6.8, 1.0, 3, 2.8, 0.3, 12); k.logs(7.2, 1.6, 2, 2.6, 0.3, -10); k.stump(-1.2, -4.9, 0.55, 0.6); k.tube([(-1.2, -4.9, 0.65), (-0.7, -5.2, 1.3)], 0.05, TIMBER, n=5); k.box((0.34, 0.08, 0.26), (-1.24, -4.88, 0.58), rot=(0, 30, 30), paint=IRON)
    for i in range(12): m = k.mark(); k.cyl(0.15, 0.15, 0.7, (0, 0.35, 0.15), rot=(90, 0, 0), n=5, paint=LOGEND if i % 3 else TIMBER); k._turned(m, (0.6 + (i % 4) * 0.32, -5.4 - (i // 4) * 0.12), k.r.uniform(-8, 8)); k.group(m, loc=(0, 0, (i // 4) * 0.27))
    k.cart(-6.6, -2.4, 74); return k

def stables(name):
    """Havenshire's stables: a wide paddock in a pale rail fence, two rails to jump, hay stacked in the middle and by the gate, and the
    open shed under a red roof swept up at the ends."""
    k = Human(name, 74, GREY); T = P('#6a4634', '#825a44', 0.75, 0.35); m = k.mark()
    for x in (-2.7, -0.9, 0.9, 2.7):
        for y in (-1.3, 1.3): k.box((0.34, 0.34, 2.5), (x, y, 0), paint=T)
    k.box((6.2, 0.3, 0.32), (0, -1.3, 2.3), paint=T); k.box((6.2, 0.3, 0.32), (0, 1.3, 2.3), paint=T); [k.box((5.6, 0.16, 0.42), (0, 1.35, 0.1 + i * 0.43), paint=WEATHER if i % 2 else OLDWOOD) for i in range(5)]
    for x in (-0.9, 0.9): [k.box((0.14, 2.3, 0.4), (x, 0.1, 0.1 + i * 0.42), paint=WEATHER if i % 2 else PLANK) for i in range(3)]
    for i in range(3): k.box((6.6, 2.9, 0.34), (0, 0, 2.6 + i * 0.34), rot=(0, 0, k.r.uniform(-0.5, 0.5)), paint=WEATHER if i % 2 else OLDWOOD)
    q = k.mark(); k.pitched(1.75, 0, 1.0, -4.0, 4.0, TILES, rows=4, sag=0.3, lift=0.6, over=0.55, ends=OLDWOOD); k.group(q, rot=(0, 0, 90)); k.group(q, loc=(0, 0, 3.55)); [k.box((1.5, 0.5, 0.42), (x, 0.9, 0.15), paint=TIMBER_D) for x in (-1.8, 0, 1.8)]; [k.ball(0.5, (x, 0.9, 0.6), scale=(1.4, 0.5, 0.45), paint=HAY, sub=1, jitter=0.08) for x in (-1.8, 0, 1.8)]
    k.group(m, loc=(0, 6.4, 0)); R = 8.6; arc = lambda a0, a1, n: [(math.cos(math.radians(a0 + (a1 - a0) * i / n)) * R, 0.6 + math.sin(math.radians(a0 + (a1 - a0) * i / n)) * R * 0.86) for i in range(n + 1)]
    k.fence(arc(115, 168, 3), FENCE_W); k.fence(arc(182, 250, 4), FENCE_W); k.fence(arc(290, 358, 4), FENCE_W); k.fence(arc(12, 65, 3), FENCE_W)
    for x, y, a in ((-3.6, 0.6, 12), (4.2, -0.6, -18)): m = k.mark(); k.fence([(-0.9, 0), (0.9, 0)], FENCE_W, 0.8); k._turned(m, (x, y), a)
    for x, y, z, a in ((-0.6, 0.2, 0, 8), (0.5, 0.35, 0, -12), (0, 1.0, 0, 90), (0.0, 0.4, 0.55, 30), (6.3, 4.4, 0, 20), (6.0, 5.2, 0, -30), (6.2, 4.8, 0.55, 80)): bale(k, x, y, z, a)
    k.cyl(0.95, 0.75, 0.9, (-5.6, 4.6, 0), n=10, paint=HAY, jitter=0.1); k.cyl(0.95, 0.05, 1.5, (-5.6, 4.6, 0.85), n=10, paint=HAY, jitter=0.08); k.box((2.0, 0.7, 0.5), (3.2, 2.9, 0.05), rot=(0, 0, -10), paint=TIMBER_D); k.box((1.8, 0.52, 0.05), (3.2, 2.9, 0.52), rot=(0, 0, -10), paint=P('#4a90a8', '#6ab0c0'))
    barrel(k, -3.8, 5.0); return k

def farms(name):
    """Havenshire's farms: the red barn, the little red-roofed house beyond, and in front one great ploughed field running aslant, thick
    with pumpkins."""
    k = Human(name, 75, FIELD); m = k.mark(); k.barn(4.4, 5.0, TILES, WEATHER, 1.8, 2.8); k.group(m, rot=(0, 0, 24)); k.group(m, loc=(-5.6, 5.4, 0)); m = k.mark(); k.cottage(3.6, 2.7, 1.7, TILES, PLASTER, rise=1.5, dormer=False); k.group(m, rot=(0, 0, -24)); k.group(m, loc=(5.8, 5.2, 0))
    m = k.mark(); k.field(-7.2, 7.2, -5.2, 4.6, 13, leaf=CROWN, n=0); k.group(m, rot=(0, 0, -9)); k.group(m, loc=(0, -1.9, 0)); 
    for cx, cy, n in ((-1.6, 0.4, 7), (1.6, -3.2, 8), (4.4, -1.4, 5), (-4.2, -3.6, 5), (-0.6, -5.8, 4)): [k.pumpkin(cx + k.r.gauss(0, 0.8), cy + k.r.gauss(0, 0.55), k.r.uniform(0.26, 0.46)) for _ in range(n)]
    m = k.mark(); k.box((0.14, 0.14, 2.2), (0, 0, 0), paint=TIMBER); k.box((1.7, 0.12, 0.12), (0, 0, 1.5), rot=(0, 6, 0), paint=TIMBER); k.box((0.6, 0.35, 0.85), (0, 0, 0.95), paint=P('#7a3a2c', '#94503c'), jitter=0.05); k.ball(0.3, (0, -0.02, 2.1), paint=HAY, sub=1); k.cyl(0.5, 0.42, 0.06, (0, 0, 2.28), n=9, paint=TIMBER_D); k.cyl(0.28, 0.1, 0.45, (0, 0, 2.32), n=8, paint=TIMBER_D); [k.ball(0.16, (q * 0.85, 0, 1.55), paint=HAY, sub=1, jitter=0.05) for q in (-1, 1)]; k._turned(m, (-1.2, -2.0), 14)
    k.fence([(-8.6, 1.0), (-8.9, -2.2), (-8.0, -5.0)], FENCE_W); k.fence([(-5.8, -7.8), (-2.4, -8.6)], FENCE_W); k.fence([(8.6, 2.0), (8.9, -1.2)], FENCE_W); k.fence([(8.2, -4.4), (6.2, -7.0)], FENCE_W); k.cart(-7.9, -6.6, 40); k.fence([(-1.6, 5.6), (2.6, 6.0)], FENCE_W); [bale(k, *b) for b in ((-2.5, 4.2, 0, 20), (-1.8, 4.9, 0, -30))]; k.bush(3.0, 5.0, 0.6); k.bush(8.4, 4.0, 0.55); return k

def lighttower(name):
    """Light's Point Tower: a fat white drum on a skirt wall, a red banner over its arched window, eight great flared teeth, and a long
    cobbled ramp between low kerbs."""
    k = Human(name, 76, PALE); st = k.st; C = (0, 1.8); m = k.mark()
    k.drum(3.3, 2.75, 0, 3.0, 4, n=13, proud=0.13); k.ring(2.95, 2.95, 0.24); k.drum(2.75, 2.35, 3.15, 5.6, 4, n=12); k.corbels(2.45, 5.35, 20); k.ring(2.6, 5.65, 0.24); k.drum(2.4, 2.3, 5.85, 7.1, 2, n=12); k.ring(2.5, 7.05, 0.2)
    for i in range(12): a = i * 30 + 15; x, y = math.cos(math.radians(a)), math.sin(math.radians(a)); k.box((0.22, 0.32, 0.9), (x * 2.38, y * 2.38, 6.05), rot=(0, 0, a), paint=VOID)
    k.drum(2.35, 2.9, 7.2, 7.9, 1, n=12, paints=[st.trim]); k.ring(2.35, 7.95, 0.08, paint=st.foot); k.merlons(2.95, 7.95, 8, h=1.35, flare=1.2, thick=0.7, turn=0.5); k.round_door(-3.2, 1.35, 2.3, 0.35, deep=0.5, portal=FIRE); crest(k, 0, -2.86, 3.5, 1.15)
    k.group(m, loc=(*C, 0)); 
    k.drum(5.1, 4.9, 0, 1.45, 3, n=20, at=C, arc=(-55, 235), core=False, proud=0.14)
    for i in range(24): a = -55 + 290 * (i + 0.5) / 24; t = math.radians(a); k.box((0.62, 1.0, 1.42), (C[0] + math.cos(t) * 4.75, C[1] + math.sin(t) * 4.75, 0), rot=(0, 0, a), paint=st.joint); k.box((0.95, 0.96, 0.24), (C[0] + math.cos(t) * 4.8, C[1] + math.sin(t) * 4.8, 1.4), rot=(0, 0, a), paint=st.tones[i % 3])
    for a in (-55, 235): t = math.radians(a); k.box((1.3, 1.3, 2.2), (C[0] + math.cos(t) * 4.85, C[1] + math.sin(t) * 4.85, 0), rot=(0, 0, a), paint=st.trim, taper=0.85)
    for i in range(10):
        for j in range(5): k.box((0.96, 0.72, 0.34 - i * 0.022 + 0.012 * (j % 2)), ((j - 2) * 1.02 + (0.14 if i % 2 else -0.14), -1.7 - i * 0.74, 0), rot=(0, 0, k.r.uniform(-5, 5)), paint=FIELD.tones[(i * 2 + j) % 3])
    for q in (-1, 1): k.mesh([(q * 2.75, -2.1, 0), (q * 3.35, -2.1, 0), (q * 3.9, -8.8, 0), (q * 3.3, -8.8, 0), (q * 2.75, -2.1, 1.45), (q * 3.35, -2.1, 1.45), (q * 3.9, -8.8, 0.3), (q * 3.3, -8.8, 0.3)], [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], st.tones[0]); [k.box((0.74, 0.12, 1.5 - i * 0.24), (q * (3.05 + 0.108 * (i + 0.5)), -2.6 - i * 1.3, 0), paint=st.joint) for i in range(5)]
    for a, r in ((20, 1.5), (150, 1.6), (95, 1.3)): t = math.radians(a); k.rock(r, (math.cos(t) * 6.3, C[1] + math.sin(t) * 6.0, 0), scale=(1.2, 1.2, 0.5), paint=ROCK, sub=2)
    for x, y in ((-4.8, -4.4), (5.0, -3.8), (-6.6, 0.8), (4.7, -6.2)): k.bush(x, y, 0.55)
    return k

def lightspoint(name):
    """Light's Point: the Scarlet fleet's flagship hauled up on the sand under her black and red sails, guns run ashore, lookouts on
    stilts, boats, stores and splintered planks."""
    k = Human(name, 77, GREY); ship(k, (-0.4, 5.4), 7, 1.12)
    k.box((1.3, 4.2, 0.12), (1.6, 1.2, 0.9), rot=(22, 0, -6), paint=PLANK); [k.box((1.3, 0.1, 0.08), (1.6 + 0.02 * i, 2.6 - i * 0.6, 1.62 - i * 0.24), rot=(22, 0, -6), paint=TIMBER_D) for i in range(6)]
    cannon(k, -6.6, -2.6, -14); cannon(k, 6.6, -3.0, 12); cannon(k, -3.4, -4.6, -4); stilts(k, -8.8, 0.8, 20); stilts(k, 9.0, 0.4, -24, 2.7)
    for x, y, a in ((3.6, -5.0, 64), (-6.4, -7.0, 100)):  # (the ship's boats)
        m = k.mark(); pts = [(-1.5, 0.05), (-1.1, 0.5), (0, 0.7), (1.0, 0.55), (1.5, 0.1)]; v = [(X, q * W * e, z) for X, W in pts for q, e, z in ((-1, 1, 0.62), (-1, 0.55, 0.08), (1, 0.55, 0.08), (1, 1, 0.62))]; k.mesh(v, [[i * 4 + j, i * 4 + j + 1, i * 4 + 5 + j, i * 4 + 4 + j] for i in range(4) for j in range(3)] + [[0, 1, 2, 3], [16, 17, 18, 19]], HULL); k.mesh([(X, q * W * 0.85, 0.4) for X, W in pts for q in (-1, 1)], [[i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2] for i in range(4)], DECK); [k.box((0.24, 1.15, 0.08), (X, 0, 0.5), paint=PLANK) for X in (-0.5, 0.5)]; k.tube([(-0.9, -0.8, 0.7), (1.3, 1.0, 0.72)], 0.05, TIMBER, n=4); k._turned(m, (x, y), a)
    for x, y, s in ((-1.0, -2.0, 0.9), (-0.1, -2.3, 0.7), (-0.8, -1.9, 0.6), (5.4, -0.4, 0.8), (4.6, -0.2, 0.65)): crate(k, x, y, s, 0.9 if s == 0.6 else 0, k.r.uniform(-20, 20))
    barrel(k, 0.7, -1.7); barrel(k, 1.0, -2.4); barrel(k, 6.2, -0.7); [k.box((k.r.uniform(1.4, 2.4), 0.24, 0.1), (k.r.uniform(-3.5, 8), k.r.uniform(-8.6, -6.2), 0.04), rot=(0, k.r.uniform(-6, 6), k.r.uniform(0, 180)), paint=WEATHER) for _ in range(8)]
    m = k.mark(); [k.ball(0.17, (0.2 * i + 0.1 * j, 0.17 * j, 0.15 + 0.27 * j), paint=IRON, sub=1) for j in range(3) for i in range(4 - j)]; k._turned(m, (-5.2, -4.2), 20); k.box((0.12, 0.12, 3.6), (3.4, -1.6, 0), paint=TIMBER); crest(k, 3.4, -1.75, 1.9, 1.1); return k

def crypt(name):
    """The Crypt of Remembrance: a pale stone tomb crowned with thorns of stone, steps down to its dark door, and before it the town's dead
    in crooked rows behind an iron rail."""
    k = Human(name, 78, Stone('#8c98a2', '#7a8792', '#a0aab0', '#b0b8ba', '#5c6874', '#4a545e')); st = k.st; m = k.mark()
    k.house(4.2, 3.4, 0, 2.6, 4, nw=5, nd=4); k.box((5.0, 4.0, 0.4), (0, 0, 0), paint=st.foot); k.prism([(-2.6, 2.5), (2.6, 2.5), (2.6, 2.9), (0, 4.5), (-2.6, 2.9)], -2.0, 1.9, st.trim); k.prism([(-1.6, 2.85), (1.6, 2.85), (0, 3.85)], -2.08, -1.9, st.foot); k.ball(0.32, (0, -2.1, 3.15), scale=(1, 0.5, 1.1), paint=st.trim, sub=1)
    k.round_door(-1.85, 1.3, 2.05, 0.1, wood=False, portal=P('#4a1a10', '#6a2414', 0.9)); 
    for q in (-1, 1):
        k.box((0.75, 0.9, 2.9), (q * 1.75, -1.9, 0), paint=st.trim, taper=0.85); [k.tube([(q * X, y, z), (q * (X + 0.45), y - 0.1, z + 0.9), (q * (X + 0.3), y, z + 2.1 * s)], [0.32 * s, 0.22 * s, 0.02], st.tones[0], n=5) for X, y, z, s in ((1.9, -1.9, 2.7, 1.0), (2.3, 0.0, 2.6, 0.8), (2.1, 1.6, 2.6, 0.9))]
        k.mesh([(q * 1.3, -2.2, 0), (q * 2.0, -2.2, 0), (q * 2.9, -4.2, 0), (q * 2.2, -4.4, 0), (q * 1.3, -2.2, 1.5), (q * 2.0, -2.2, 1.5), (q * 2.9, -4.2, 0.5), (q * 2.2, -4.4, 0.5)], [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], st.tones[1]); k.cyl(0.28, 0.2, 0.7, (q * 2.6, -4.3, 0.45), n=7, paint=st.trim); k.ball(0.2, (q * 2.6, -4.3, 1.25), paint=RUNE, sub=1)
    k.group(m, loc=(0, 4.4, 0)); [k.box((0.7, 0.62, 0.08), (k.r.uniform(-0.6, 0.6), -0.4 - i * 0.62, 0), rot=(0, 0, k.r.uniform(-14, 14)), paint=st.tones[i % 3]) for i in range(11)]
    for row, y in enumerate((-0.4, -2.6, -4.8)):
        for x in (-6.4, -4.9, -3.3, -2.0, 2.0, 3.4, 4.9, 6.4):
            if k.r.random() < 0.14: continue
            X, Y, a = x + k.r.uniform(-0.2, 0.2), y + k.r.uniform(-0.25, 0.25), k.r.uniform(-9, 9); s = k.r.uniform(0.8, 1.15); m = k.mark(); 
            if k.r.random() < 0.7: k.prism([(-0.34, 0), (0.34, 0), (0.34, 0.75), (0.2, 0.95), (-0.2, 0.95), (-0.34, 0.75)], -0.1, 0.1, k.r.choice(st.tones))
            else: k.box((0.2, 0.18, 1.2), (0, 0, 0), paint=st.trim); k.box((0.7, 0.18, 0.2), (0, 0, 0.72), paint=st.trim)
            k.group(m, rot=(k.r.uniform(-8, 8), k.r.uniform(-6, 6), a), scale=s); k.group(m, loc=(X, Y, 0)); k.ball(0.55, (X, Y - 0.75, 0.0), scale=(0.8, 1.2, 0.28), paint=EARTH, sub=1)
    def rail(a, b):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(2, round(L / 0.42)); t = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        for i in range(n + 1): x, y = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n; k.box((0.07, 0.07, 1.15 if i % 4 else 1.4), (x, y, 0), rot=(0, 0, t), paint=IRON); k.cyl(0.08, 0.0, 0.2, (x, y, 1.13 if i % 4 else 1.38), n=4, paint=IRON)
        for z in (0.25, 0.95): k.tube([(*a, z), (*b, z)], 0.04, IRON, n=4)
    rail((-7.4, -6.6), (-1.7, -7.2)); rail((1.7, -7.2), (7.4, -6.6)); rail((-7.9, 1.6), (-7.9, -5.2)); rail((7.9, 1.6), (7.9, -5.2)); [(k.box((0.6, 0.6, 1.7), (q * 1.4, -7.25, 0), paint=st.trim, taper=0.9), k.hip(0.6, 0.6, 1.7, 0.5, Roof('#7a8792', '#6a7682', '#5c6874'), at=(q * 1.4, -7.25), rows=3, over=0.12)) for q in (-1, 1)]
    for x, y, r in ((-4.6, 4.6, 1.3), (4.8, 4.8, 1.4), (-6.6, 3.4, 0.8)): k.rock(r, (x, y, 0), paint=ROCK, sub=2)
    k.pumpkin(2.4, 0.8, 0.4); k.pumpkin(3.0, 1.0, 0.3); return k

def fat_tower(k, x, y, r=2.1, h=4.6):
    k.drum(r * 1.14, r, 0, h * 0.55, 3, n=11, at=(x, y), proud=0.12); k.ring(r * 1.1, h * 0.54, 0.24, (x, y)); k.drum(r * 0.98, r * 0.94, h * 0.58, h * 0.8, 2, n=11, at=(x, y)); k.corbels(r * 1.02, h * 0.76, 16, (x, y)); k.drum(r, r * 1.16, h * 0.82, h, 1, n=11, at=(x, y), paints=[k.st.trim]); k.ring(r * 0.95, h - 0.05, 0.08, (x, y), paint=k.st.foot); k.merlons(r * 1.18, h, 8, (x, y), h=0.95, flare=1.14, thick=0.5, turn=0.5)
def battlement(k, a, b, h=2.7, th=1.0):
    L = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(2, round(L / 1.15)); t = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); k.wall(a, b, 0, h, 4, n, thick=th, top=k.st.trim, proud=0.12); u = V(b[0] - a[0], b[1] - a[1], 0); u.normalize(); o = V(u.y, -u.x, 0)
    for i in range(n):
        p = V(*a, 0).lerp(V(*b, 0), (i + 0.5) / n)
        if i % 2 == 0: q = p + o * (th * 0.42); k.box((L / n * 0.86, 0.36, 0.8), (q.x, q.y, h + 0.18), rot=(0, 0, t), paint=k.st.tones[i % 3])
def gate(name):
    """New Avalon's wall: two stretches of white battlement, each between a pair of fat towers, the road running in between."""
    k = Human(name, 79, PALE)
    for q in (-1, 1): fat_tower(k, q * 4.3, 0, 1.75, 4.8); fat_tower(k, q * 10.2, 0.9, 1.75, 4.5); battlement(k, (4.9, 0.1) if q > 0 else (-9.6, 0.8), (9.6, 0.8) if q > 0 else (-4.9, 0.1)); crest(k, q * 4.3, -2.05, 1.5, 0.95)
    for q in (-1, 1): m = k.mark(); [k.tube([(s * 1.0, 0, 0), (s * -0.25, 0, 1.7)], [0.12, 0.05], TIMBER, n=5) for s in (-1, 1)]; k.tube([(-1.4, 0, 0.75), (1.4, 0, 0.75)], 0.09, TIMBER_D, n=5); [k.tube([(x, -0.5, 0.35), (x, 0.4, 1.25)], [0.06, 0.02], TIMBER, n=4) for x in (-1.0, -0.4, 0.4, 1.0)]; k._turned(m, (q * 7.2, -3.4), q * 8)
    for x, y in ((-7.4, 1.9), (7.2, 2.0)): barrel(k, x, y); crate(k, x + 0.9, y + 0.1, 0.75, 0, 12)
    return k

def forge(name):
    """New Avalon's forge: a great beehive of ringed white stone with fire behind its grate, its flue kinked away to one side, and the
    smith's red-roofed house built on to it."""
    k = Human(name, 80, PALE); st = k.st; m = k.mark(); z = 0
    for r0, r1, h in ((3.0, 3.1, 0.55), (3.1, 2.95, 0.75), (2.95, 2.65, 0.7), (2.65, 2.2, 0.65), (2.2, 1.6, 0.6), (1.6, 1.0, 0.45)): k.drum(r0, r1, z, z + h * 0.94, 1, n=11, proud=0.16); k.ring(r1 + 0.05, z + h * 0.92, 0.1, paint=st.foot, n=22); z += h
    k.box((2.0, 0.6, 1.05), (0, -2.8, 0.85), paint=P('#8a4a2c', '#a4603c')); k.box((1.6, 0.66, 0.75), (0, -2.82, 1.0), paint=FIRE); [k.box((0.12, 0.76, 0.85), (-0.6 + i * 0.4, -2.82, 0.95), paint=IRON) for i in range(4)]
    k.tube([(0, 0, z - 0.3), (-0.5, 0.2, z + 0.7)], [0.95, 0.75], st.tones[0], n=10); k.tube([(-0.45, 0.2, z + 0.5), (-1.5, 0.5, z + 1.3)], [0.72, 0.7], st.tones[1], n=10); k.tube([(-1.4, 0.45, z + 1.0), (-1.55, 0.5, z + 2.5)], [0.68, 0.62], st.tones[2], n=10); k.cyl(0.85, 0.85, 0.3, (-1.55, 0.5, z + 2.45), n=10, paint=st.trim); k.cyl(0.55, 0.55, 0.05, (-1.55, 0.5, z + 2.74), n=10, paint=VOID)
    k.group(m, loc=(-3.0, 1.6, 0)); m = k.mark(); k.house(3.8, 3.8, 0, 2.6, 4, nw=4, nd=4); k.pitched(1.9, 2.6, 2.0, -2.3, 2.2, TILES, rows=5, ends=PLASTER, over=0.5, lift=0.25, sag=0.12)
    k.box((1.7, 0.5, 2.0), (0, -1.95, 0.75), paint=TIMBER); k.box((1.1, 0.56, 1.75), (0, -1.96, 0.75), paint=LIT); [k.box((0.5, 0.6, 2.3), (q * 0.95, -2.2, 0.6), paint=P('#96623a', '#ae7a4c')) for q in (-1, 1)]; k.steps(-2.2, 4, 1.3)
    k.box((1.5, 1.5, 4.9), (0.9, 1.0, 0.3), paint=st.joint); [k.box((1.56, 1.56, 0.44), (0.9, 1.0, 3.2 + i * 0.47), paint=st.tones[i % 3]) for i in range(4)]; k.box((1.9, 1.9, 0.28), (0.9, 1.0, 5.1), paint=st.trim); k.tube([(1.9, -0.6, 2.0), (2.5, -0.6, 2.1), (2.7, -0.6, 3.6)], [0.28, 0.28, 0.24], st.tones[1], n=8)
    k.group(m, loc=(2.5, 1.9, 0)); k.stump(0.2, -3.0, 0.42, 0.55); k.box((0.95, 0.34, 0.24), (0.2, -3.0, 0.6), paint=IRON, taper=1.15); k.cyl(0.14, 0.02, 0.45, (-0.3, -3.0, 0.78), rot=(0, -90, 0), n=6, paint=IRON)
    for x, y, a in ((-6.0, -2.6, 20), (-5.2, -3.2, -10)): m = k.mark(); [k.box((0.12, 0.12, 1.4), (q * 0.7, 0, 0), paint=TIMBER) for q in (-1, 1)]; k.box((1.6, 0.1, 0.1), (0, 0, 1.1), paint=TIMBER); [k.box((0.09, 0.04, 1.2), (-0.5 + i * 0.34, -0.12, 0.1), rot=(8, 0, 0), paint=P('#a4acb4', '#ccd2d8')) for i in range(4)]; k._turned(m, (x, y), a)
    [k.rock(0.3, (5.6 + k.r.uniform(-0.6, 0.6), -1.8 + k.r.uniform(-0.5, 0.5), 0), paint=P('#2a2628', '#3c383c'), sub=1) for _ in range(8)]; barrel(k, 1.6, -3.4); k.cart(5.2, -4.0, 60)
    battlement(k, (-7.6, 5.4), (7.0, 5.4), 2.9, 1.0); [k.box((0.9, 0.7, 0.07), (2.5 + k.r.uniform(-0.3, 0.3), -4.4 - i * 0.7, 0), rot=(0, 0, k.r.uniform(-10, 10)), paint=st.tones[i % 3]) for i in range(5)]; return k

def hall(name):
    """The town hall: a steep red roof turned up at the ends, a timber tower with the clock through the middle of it, a gabled porch at the
    head of a stair, all inside a low curved white wall."""
    k = Human(name, 81, PALE); st = k.st; m = k.mark(); k.house(6.8, 3.8, 0, 1.0, 2, nw=8, nd=4); k.box((6.6, 3.6, 2.0), (0, 0, 0.9), paint=P('#b8a898', '#c8b8a6')); [k.box((0.24, 0.24, 2.1), (x, y, 0.9), paint=TIMBER_D) for x in (-3.3, -2.2, 1.9, 3.3) for y in (-1.8, 1.8)]
    q = k.mark(); k.pitched(1.85, 2.9, 2.9, -4.1, 4.1, TILES, rows=7, ends=P('#b8a898', '#c8b8a6'), over=0.6, lift=0.3); k.group(q, rot=(0, 0, 90)); [k.window(x, -1.85, 1.35, 0.7, 1.0, glass=LIT) for x in (-2.75, 2.6)]
    # (the tower, crossed timbers in lozenges up its sides)
    X, Y = -1.1, -1.5; T2 = P('#5a4234', '#6e5444', 0.75, 0.3); k.box((1.9, 1.9, 7.4), (X, Y, 0), paint=P('#a89c94', '#bcb0a6')); [k.box((0.3, 0.3, 7.4), (X + sx * 0.9, Y + sy * 0.9, 0), paint=T2) for sx in (-1, 1) for sy in (-1, 1)]
    for s in range(4):
        q = k.mark()
        for z in (0.2, 1.95, 3.7, 5.45): k.box((1.95, 0.2, 0.24), (0, -0.98, z), paint=T2); [k.box((0.18, 0.2, 1.25), (sx * 0.42, -0.98, z + 0.35 + sz * 0.72), rot=(0, sx * 45 * (1 if sz else -1), 0), paint=T2) for sx in (-1, 1) for sz in (0, 1)] if s != 2 else None
        k.box((2.3, 0.2, 2.2), (0, -1.15, 7.3), paint=TIMBER_D); k.cyl(0.95, 0.95, 0.14, (0, -1.22, 8.4), rot=(90, 0, 0), n=18, paint=T2); k.cyl(0.8, 0.8, 0.2, (0, -1.22, 8.4), rot=(90, 0, 0), n=18, paint=P('#e4dcc4', '#f0ead8')); [k.box((0.07, 0.04, 0.18), (math.sin(h / 12 * math.tau) * 0.64, -1.45, 8.4 + math.cos(h / 12 * math.tau) * 0.64 - 0.09), rot=(0, h * 30, 0), paint=VOID) for h in range(12)]; k.box((0.08, 0.04, 0.58), (0, -1.47, 8.4), paint=VOID); k.box((0.42, 0.04, 0.09), (0.2, -1.47, 8.36), paint=VOID)
        k.group(q, rot=(0, 0, s * 90)); k.group(q, loc=(X, Y, 0))
    k.box((2.3, 2.3, 2.2), (X, Y, 7.3), paint=TIMBER_D); k.hip(2.5, 2.5, 9.5, 3.2, TILES, at=(X, Y), rows=6, over=0.55, curve=0.16); k.cyl(0.07, 0.02, 0.8, (X, Y, 12.6), n=5, paint=IRON)
    q = k.mark(); k.box((1.9, 1.8, 2.3), (0, 0, 0.6), paint=st.joint); k.pitched(0.95, 2.6, 1.7, -1.35, 1.0, TILES, rows=4, ends=P('#b8a898', '#c8b8a6'), over=0.4); k.round_door(-1.0, 1.05, 1.8, 0.85, wood=False, portal=LIT); k.window(0, -1.08, 3.1, 0.6, 0.55, glass=LIT); k.steps(-1.05, 6, 1.4); k.group(q, loc=(1.25, -2.4, 0)); k.group(m, loc=(0, 2.2, 0))
    C = (0, 1.0); [k.drum(7.6, 7.5, 0, 1.0, 2, n=n, at=C, arc=a, core=False, proud=0.13) for a, n in (((-62, 75), 16), ((105, 242), 16))]
    for a0 in (-62, 105):
        for i in range(17): a = a0 + 137 * (i + 0.5) / 17; t = math.radians(a); k.box((0.6, 0.98, 0.99), (C[0] + math.cos(t) * 7.28, C[1] + math.sin(t) * 7.28, 0), rot=(0, 0, a), paint=st.joint); k.box((0.7, 0.62, 0.5), (C[0] + math.cos(t) * 7.32, C[1] + math.sin(t) * 7.32, 0.98), rot=(0, 0, a), paint=st.tones[i % 3])
    for q in (-1, 1): k.box((0.95, 0.95, 1.3), (q * 3.4, -5.8, 0), paint=st.trim); k.hip(0.95, 0.95, 1.3, 0.8, Roof('#7c6a5c', '#6a5a4e', '#54463c'), at=(q * 3.4, -5.8), rows=2, over=0.14); k.bush(q * 4.6 + 0.3, -2.2, 0.6); k.cypress(q * 5.3, 4.2, 2.4)
    [k.box((0.85, 0.7, 0.07), ((j - 0.5) * 0.95 + 0.8, -6.0 - i * 0.7, 0), rot=(0, 0, k.r.uniform(-7, 7)), paint=st.tones[(i + j) % 3]) for i in range(4) for j in range(2)]; return k

def tavern(name):
    """The Scarlet Tavern: a long timbered house on boulders under one great red slope kicked up at the end, a lower roof out over its side,
    its white chimney, the well-house beside it and a cottage across the yard."""
    k = Human(name, 82, FIELD); m = k.mark(); W, D = 7.4, 4.2; WL = PLASTER; [k.rock(0.42, (-W / 2 + i * W / 13, y, 0), scale=(1.1, 1, 1), paint=P('#7c8068', '#9a9c84', 0.7, 0.3), sub=1) for i in range(14) for y in (-D / 2, D / 2) if not (y < 0 and 5 < i < 8)]; [k.rock(0.42, (x, -D / 2 + i * D / 7, 0), paint=P('#7c8068', '#9a9c84', 0.7, 0.3), sub=1) for i in range(1, 7) for x in (-W / 2, W / 2)]
    k.box((W, D, 2.7), (0, 0, 0.3), paint=WL)
    for y in (-D / 2, D / 2):
        [k.box((0.28, 0.26, 2.8), (-W / 2 + i * W / 6, y, 0.25), paint=TIMBER) for i in range(7)]; [k.box((W + 0.4, 0.3, 0.26), (0, y, z), paint=TIMBER) for z in (0.35, 1.45, 2.8)]; [k.box((0.18, 0.24, 1.6), (-W / 2 + (i + 0.5) * W / 6, y, 1.5), rot=(0, 40 if i % 2 else -40, 0), paint=TIMBER) for i in (0, 5)]
    for x in (-W / 2, W / 2): [k.box((0.26, 0.28, 2.8), (x, -D / 2 + i * D / 3, 0.25), paint=TIMBER) for i in range(4)]; [k.box((0.3, D + 0.3, 0.26), (x, 0, z), paint=TIMBER) for z in (0.35, 1.45, 2.8)]
    [k.window(x, -D / 2 - 0.04, 1.75, 0.95, 0.75, glass=LIT) for x in (-2.4, 1.9)]; k.window(W / 2 + 0.04, 0.3, 1.75, 0.95, 0.75, glass=LIT, out=1, side=True); k.box((1.3, 0.36, 1.75), (-0.3, -D / 2 - 0.02, 0.3), paint=TIMBER_D); k.box((0.95, 0.42, 1.55), (-0.3, -D / 2 - 0.03, 0.3), paint=VOID); k.box((1.9, 0.9, 0.24), (-0.3, -D / 2 - 0.5, 0), paint=PLANK)
    q = k.mark(); k.pitched(D / 2, 3.0, 1.75, -W / 2 - 0.4, W / 2 + 0.7, TILES, rows=6, ends=WL, sag=0.3, lift=0.75, over=0.7); k.group(q, rot=(0, 0, 90)); q = k.mark(); k.box((1.9, 3.0, 1.9), (0, 0, 0.2), paint=WL); [k.box((0.24, 0.24, 2.0), (sx * 0.95, sy * 1.5, 0.15), paint=TIMBER) for sx in (-1, 1) for sy in (-1, 1)]; k.pitched(0.95, 2.15, 0.9, -2.0, 2.0, TILES, rows=3, ends=WL, over=0.5, lift=0.2); k.group(q, loc=(-W / 2 - 0.9, 0.2, 0))
    k.box((1.3, 1.3, 5.3), (1.5, 1.1, 0.2), paint=PALE.joint); [k.box((1.36, 1.36, 0.42), (1.5, 1.1, 4.1 + i * 0.44), paint=PALE.tones[i % 3]) for i in range(3)]; k.box((1.6, 1.6, 0.26), (1.5, 1.1, 5.4), paint=PALE.trim); k.group(m, rot=(0, 0, 10)); k.group(m, loc=(1.6, 2.6, 0))
    m = k.mark(); lathe(k, [(0.85, 0), (0.85, 1.35)], (0, 0, 0), 12, P('#8a7a68', '#a09080')); [k.cyl(0.9, 0.9, 0.12, (0, 0, z), n=12, paint=TIMBER_D) for z in (0.25, 1.0)]; [k.box((0.16, 0.16, 0.9), (math.cos(a) * 0.7, math.sin(a) * 0.7, 1.3), paint=TIMBER) for a in (0.8, 2.4, 3.9, 5.5)]; k.hip(1.7, 1.7, 2.1, 0.9, TILES, rows=3, n=8, over=0.25); k.group(m, loc=(-5.8, -2.4, 0))
    m = k.mark(); k.box((0.18, 0.18, 2.6), (0, 0, 0), paint=TIMBER_D); k.box((1.2, 0.14, 0.14), (0.45, 0, 2.3), paint=TIMBER_D); k.box((0.85, 0.08, 0.7), (0.55, 0, 1.5), paint=REDC); k.box((0.4, 0.1, 0.3), (0.55, 0, 1.7), paint=BLACKC); k.group(m, loc=(2.6, -2.6, 0))
    [(k.box((1.6, 0.7, 0.12), (x, y, 0.7), rot=(0, 0, a), paint=PLANK), [k.cyl(0.09, 0.09, 0.7, (x + math.cos(math.radians(a)) * d, y + math.sin(math.radians(a)) * d, 0), n=5, paint=TIMBER) for d in (-0.6, 0.6)]) for x, y, a in ((-2.2, -3.2, 12), (5.4, -2.2, -24))]
    barrel(k, 0.9, -2.0); barrel(k, 1.5, -1.8); k.fence([(-7.6, -4.6), (-4.6, -6.2), (-1.4, -6.8)], FENCE_W); k.fence([(3.4, -6.6), (6.8, -4.8)], FENCE_W); k.bush(-6.6, 4.4, 0.8); k.bush(7.0, 0.6, 0.6); return k

def hold(name):
    """The Scarlet Hold: four white bastions under flaring red caps, a gabled front between the nearer two hung with the Crusade's banners, a
    long stair up to its barred gate."""
    k = Human(name, 83, PALE); st = k.st; m = k.mark(); F = -2.7
    k.house(4.6, 6.4, 0, 5.2, 7, nw=5, nd=6, corners=False); k.box((5.0, 6.8, 0.7), (0, 0, 0), paint=st.foot); k.pitched(2.3, 5.3, 2.3, F - 0.9, 3.6, TILES, rows=7, over=0.5, ends=st.trim)
    k.house(4.4, 1.0, 0, 5.2, 7, at=(0, F - 0.35), nw=6, nd=1, corners=False); k.prism([(-2.4, 5.1), (2.4, 5.1), (2.4, 5.4), (0, 7.1), (-2.4, 5.4)], F - 1.0, F - 0.3, st.trim); [k.box((0.28, 0.4, 0.34), (-1.95 + i * 0.488, F - 0.9, 4.75), paint=st.trim) for i in range(9)]
    k.round_door(F - 0.92, 1.5, 2.6, 1.35, wood=False, portal=P('#7a3a1c', '#a85428', 0.95)); [k.box((0.09, 0.14, 1.9), (-0.45 + i * 0.3, F - 1.02, 1.4), paint=IRON) for i in range(4)]; k.box((1.5, 0.14, 0.1), (0, F - 1.02, 2.6), paint=IRON); [(k.box((0.34, 0.3, 0.6), (x, F - 0.88, 3.5), paint=VOID), k.box((0.6, 0.36, 0.16), (x, F - 0.88, 4.12), paint=st.trim)) for x in (-1.6, 1.6)]
    k.steps(F - 0.95, 8, 1.8, 0.17, 0.42)
    for x, y, w, h in ((-3.6, -1.9, 2.9, 5.4), (3.6, -1.9, 2.9, 5.4), (-3.2, 2.9, 2.2, 7.0), (3.2, 2.9, 2.2, 7.0)):
        g = [(0, w * 0.62), (0.6, w * 0.57), (h * 0.55, w * 0.5), (h, w * 0.45)]
        for (z0, a), (z1, b) in zip(g, g[1:]):
            rows = max(1, round((z1 - z0) / 0.75))
            for r in range(rows):
                ra, rb = a + (b - a) * r / rows, a + (b - a) * (r + 1) / rows; za, zb = z0 + (z1 - z0) * r / rows, z0 + (z1 - z0) * (r + 1) / rows; sp = []
                for s in range(4):
                    ca = [(-ra, -ra), (ra, -ra), (ra, ra), (-ra, ra)]; cb = [(-rb, -rb), (rb, -rb), (rb, rb), (-rb, rb)]; o = V((0, 1, 0, -1)[s], (-1, 0, 1, 0)[s], 0); p0, p1, p2, p3 = V(x + ca[s][0], y + ca[s][1], za), V(x + ca[(s + 1) % 4][0], y + ca[(s + 1) % 4][1], za), V(x + cb[(s + 1) % 4][0], y + cb[(s + 1) % 4][1], zb), V(x + cb[s][0], y + cb[s][1], zb); n = 2 + r % 2
                    sp += [([p0.lerp(p1, j / n), p0.lerp(p1, (j + 1) / n), p3.lerp(p2, (j + 1) / n), p3.lerp(p2, j / n)], o, 0.07) for j in range(n)]
                k._blocks(sp, st.tones)
            k.box((2 * min(a, b), 2 * min(a, b), z1 - z0), (x, y, z0), paint=st.joint)
        [k.tube([(x + sx * w * f, y + sy * w * f, z) for z, f in ((0, 0.62), (0.6, 0.57), (h * 0.55, 0.5), (h, 0.45))], [0.26, 0.24, 0.2, 0.18], st.trim, n=5) for sx in (-1, 1) for sy in (-1, 1)]
        [k.box((0.24, 0.24, 0.9), (x + sx * w * 0.4, y + sy * w * 0.4, h), paint=TIMBER) for sx in (-1, 1) for sy in (-1, 1)]; k.box((w * 0.5, w * 0.5, 0.9), (x, y, h), paint=VOID); [k.tube([(x + sx * w * 0.45, y + sy * w * 0.45, h - 0.5), (x + sx * w * 0.68, y + sy * w * 0.68, h + 0.7)], 0.12, P('#b08a50', '#c8a468'), n=4) for sx in (-1, 1) for sy in (-1, 1)]; k.hip(w * 0.95, w * 0.95, h + 0.75, w * 0.62, TILES, at=(x, y), rows=5, over=0.6, curve=0.12)
        if y < 0: crest(k, x, y - w * 0.62, 1.9, 1.35); k.box((1.7, 0.3, 0.16), (x, y - w * 0.56, 4.1), paint=P('#b08a50', '#c8a468'))
    k.group(m, loc=(0, 2.6, 0)); m = k.mark(); k.box((1.0, 0.16, 1.5), (0, 0, 0.4), rot=(-20, 0, 0), paint=P('#96623a', '#ae7a4c')); [k.tube([(q * 0.55, 0.5, 0), (q * 0.4, -0.1, 1.9)], 0.07, TIMBER, n=4) for q in (-1, 1)]; k._turned(m, (-3.4, -4.6), 18); crate(k, 3.4, -4.4, 0.85); crate(k, 4.2, -4.0, 0.65, 0, 25); k.cart(-6.0, -3.4, 24)
    for x, y, r in ((-7.2, 2.0, 1.9), (7.4, 2.6, 2.1), (-6.6, 5.6, 1.5), (6.6, 6.2, 1.4)): k.rock(r, (x, y, 0), paint=ROCK, sub=2)
    [k.box((0.95, 0.7, 0.07), ((j - 0.5) * 1.05, -8.0 - i * 0.7, 0), rot=(0, 0, k.r.uniform(-7, 7)), paint=st.tones[(i + j) % 3]) for i in range(3) for j in range(2)]; return k

def orchard(name):
    """New Avalon's orchard: broad apple trees red with fruit over ploughed strips either side of the track, the red-roofed cottage and its
    well-house beyond, a stone trough, a white fence."""
    k = Human(name, 84, FIELD); m = k.mark(); k.cottage(3.8, 2.8, 1.8, TILES, PLASTER, rise=1.6, dormer=False); k.group(m, rot=(0, 0, -14)); k.group(m, loc=(1.4, 6.6, 0)); m = k.mark(); lathe(k, [(0.75, 0), (0.85, 0.5), (0.7, 0.9)], (0, 0, 0), 10, PALE.trim); [k.box((0.14, 0.14, 1.0), (math.cos(a) * 0.6, math.sin(a) * 0.6, 0.8), paint=TIMBER) for a in (0.8, 2.4, 3.9, 5.5)]; k.hip(1.5, 1.5, 1.75, 0.8, Roof('#8a6a94', '#745880', '#584264'), rows=3, n=8, over=0.2); k.group(m, loc=(-2.0, 5.2, 0))
    for q, a in ((-1, 10), (1, -12)): m = k.mark(); k.field(-3.4, 3.4, -4.6, 4.4, 9, leaf=CROWN, n=0); k.group(m, rot=(0, 0, a)); k.group(m, loc=(q * 5.1, -0.6, 0))
    def tree(x, y, s):
        k.tube([(x, y, 0), (x + 0.12, y, 0.8 * s), (x - 0.05, y + 0.1, 1.7 * s)], [0.42 * s, 0.28 * s, 0.26 * s], BARK, n=8); [k.tube([(x, y, 0.3), (x + math.cos(a) * 0.8 * s, y + math.sin(a) * 0.8 * s, 0)], [0.22 * s, 0.06], BARK, n=5) for a in (0.5, 2.0, 3.6, 5.2)]
        for i in range(4): a = i / 4 * math.tau + k.r.random(); k.tube([(x, y, 1.5 * s), (x + math.cos(a) * 0.9 * s, y + math.sin(a) * 0.9 * s, 2.3 * s)], [0.17 * s, 0.07 * s], BARK, n=5)
        for i in range(7): a = i / 6 * math.tau; R = 0 if i == 6 else 0.95 * s; c = V(x + math.cos(a) * R, y + math.sin(a) * R, (3.0 if i == 6 else 2.55 + 0.15 * (i % 2)) * s); k.ball((1.0 if i == 6 else 0.82) * s, c, scale=(1, 1, 0.78), paint=CROWN, sub=2, jitter=0.16); [k.ball(0.13, c + V(math.cos(b) * math.cos(e), math.sin(b) * math.cos(e), math.sin(e) * 0.78) * 0.86 * s, paint=APPLE, sub=1) for b, e in [(k.r.uniform(0, 6.28), k.r.uniform(-0.1, 1.2)) for _ in range(3)]]
    for x, y, s in ((-7.0, 2.2, 1.0), (-3.4, 2.8, 0.95), (-7.6, -2.2, 0.95), (-4.0, -2.0, 1.05), (3.6, 2.4, 1.0), (7.2, 2.6, 0.95), (4.2, -2.2, 0.95), (7.8, -1.8, 1.0)): tree(x, y, s)
    k.fence([(-8.8, -5.2), (-5.4, -6.4), (-2.2, -6.2)], FENCE_W); k.fence([(2.2, -6.4), (5.6, -6.2), (8.6, -4.8)], FENCE_W); k.box((1.6, 0.8, 0.8), (1.2, 3.2, 0), rot=(0, 0, 12), paint=PALE.tones[0]); k.box((1.9, 1.05, 0.16), (1.2, 3.2, 0.8), rot=(0, 0, 12), paint=PALE.trim)
    for x, y in ((-1.2, -4.2), (-1.7, -3.5), (1.5, -4.4)): lathe(k, [(0.26, 0), (0.38, 0.4)], (x, y, 0), 9, P('#a88850', '#c0a068')); [k.ball(0.13, (x + math.cos(a) * 0.17, y + math.sin(a) * 0.17, 0.44), paint=APPLE, sub=1) for a in (0, 1.6, 3.1, 4.7)]
    m = k.mark(); [k.tube([(q * 0.35, 0, 0), (q * 0.12, 0.9, 2.5)], 0.06, TIMBER, n=4) for q in (-1, 1)]; [k.box((0.62 - 0.07 * i, 0.07, 0.07), (0, 0.15 + i * 0.15, 0.4 + i * 0.42), paint=TIMBER) for i in range(5)]; k._turned(m, (-3.9, -3.7), 4); k.cart(0.4, -1.2, 8); return k

def chapel(name):
    """The Chapel of the Crimson Flame: a small white church, buttressed, terracotta roofs, a square tower at its door running up to a tiled
    cap and a needle of a spire; the graves of the faithful behind."""
    k = Human(name, 85, PALE); st = k.st; m = k.mark(); k.house(4.2, 5.4, 0, 2.7, 4, nw=4, nd=6); k.box((4.8, 6.0, 0.55), (0, 0, 0), paint=st.foot); k.pitched(2.1, 2.7, 2.3, -3.0, 3.0, TERRA, rows=6, ends=st.trim, over=0.75, lift=0.2)
    for q in (-1, 1): [k.box((0.5, 0.42, 2.3), (q * 2.3, y, 0), rot=(0, q * -7, 0), paint=st.trim, taper=0.75) for y in (-2.5, -0.8, 0.9, 2.5)]; [k.box((0.3, 0.9, 1.3), (q * 2.12, y, 1.0), paint=LIT) for y in (-1.65, 0.05, 1.7)]
    def lancet(x, y, z, w, h): k.prism([(x - w / 2 - 0.13, z - 0.1), (x + w / 2 + 0.13, z - 0.1), (x + w / 2 + 0.13, z + h * 0.7), (x, z + h + 0.2), (x - w / 2 - 0.13, z + h * 0.7)], y - 0.08, y + 0.1, TIMBER); k.prism([(x - w / 2, z), (x + w / 2, z), (x + w / 2, z + h * 0.68), (x, z + h), (x - w / 2, z + h * 0.68)], y - 0.14, y, LIT)
    [lancet(q * 1.55, -2.74, 1.1, 0.55, 1.15) for q in (-1, 1)]; X, Y = 0, -2.7; k.house(1.9, 1.9, 0, 6.4, 9, at=(X, Y), nw=2, nd=2, corners=False); [k.box((0.3, 0.3, 6.5), (X + sx * 0.95, Y + sy * 0.95, 0), paint=st.trim) for sx in (-1, 1) for sy in (-1, 1)]; k.box((2.3, 2.3, 0.26), (X, Y, 6.35), paint=st.trim); lancet(X, Y - 0.98, 4.6, 0.5, 1.2)
    crest(k, X, Y - 1.06, 3.0, 0.75); k.hip(2.0, 2.0, 6.6, 2.5, TERRA, at=(X, Y), rows=6, over=0.42, curve=0.14); k.cyl(0.18, 0.02, 3.0, (X, Y, 8.9), n=6, paint=P('#8c98a4', '#b0bac4')); k.ball(0.2, (X, Y, 9.1), paint=GOLD, sub=1)
    q = k.mark(); k.pitched(0.6, 2.35, 0.65, -0.7, 0.5, TERRA, rows=2, ends=TIMBER, over=0.25); [k.box((0.16, 0.16, 1.7), (s * 0.68, -0.55, 0.8), paint=TIMBER) for s in (-1, 1)]; k.round_door(0.0, 0.95, 1.6, 0.75, wood=False, portal=LIT); k.steps(-0.5, 5, 1.2); k.group(q, loc=(X, Y - 0.98, 0)); k.group(m, loc=(0, 2.8, 0))
    for x, y, a in ((-5.2, 2.6, 14), (-5.0, 5.0, -8), (5.0, 4.6, 6), (5.4, 2.2, -12)): m = k.mark(); k.box((1.1, 1.9, 0.24), (0, 0, 0), paint=st.trim); k.box((0.85, 1.6, 0.12), (0, 0, 0.22), paint=st.foot); k.box((0.8, 0.18, 1.0), (0, 1.05, 0), paint=st.tones[0]); k._turned(m, (x, y), a)
    for x, y in ((-2.7, -1.6), (2.7, -1.7)): k.cypress(x, y, 2.0)
    k.rock(1.6, (-6.4, -1.6, 0), paint=ROCK, sub=2); k.rock(1.2, (6.4, -0.6, 0), paint=ROCK, sub=2); [k.box((0.75, 0.62, 0.07), (k.r.uniform(-0.3, 0.3), -4.0 - i * 0.62, 0), rot=(0, 0, k.r.uniform(-12, 12)), paint=st.tones[i % 3]) for i in range(5)]; [(k.box((0.1, 0.1, 1.5), (q * 1.7, -4.4, 0), paint=IRON), k.ball(0.2, (q * 1.7, -4.4, 1.62), paint=FIRE, sub=1)) for q in (-1, 1)]; return k

def overlook(name):
    """The Scarlet Overlook: an oval vineyard in close green rows inside its cart track, a red-roofed cottage at the head of it, the cliff's
    pale shoulders behind and a spyglass turned to the sea."""
    k = Human(name, 86, FIELD); LV = Paint('#4a7a24', top='#86aa3c', dark=0.55, blotch=0.4, smooth=True)
    for i in range(9):
        x = -4.4 + i * 1.1; h = 4.6 * math.sqrt(max(0.05, 1 - (x / 5.4) ** 2)); K = 6; v = [(x + q * 0.44 + k.r.uniform(-0.04, 0.04), -1.8 - h + 2 * h * j / K, 0.02 if q else 0.22) for j in range(K + 1) for q in (-1, 0, 1)]; k.mesh(v, [[j * 3 + q, j * 3 + 1 + q, j * 3 + 4 + q, j * 3 + 3 + q] for j in range(K) for q in (0, 1)], EARTH)
        for j in range(int(2 * h / 1.05)): y = -1.8 - h + 0.6 + j * 1.05; k.box((0.08, 0.08, 1.0), (x, y, 0), paint=TIMBER); k.ball(0.4, (x, y, 0.62), scale=(0.85, 1.0, 1.05), paint=LV, sub=1, jitter=0.1); (j % 2) or k.ball(0.13, (x + 0.3, y - 0.1, 0.6), paint=P('#7a2a5c', '#a04080'), sub=1)
    m = k.mark(); k.cottage(3.6, 2.7, 1.8, TILES, PLASTER, rise=1.6); k.group(m, rot=(0, 0, 18)); k.group(m, loc=(-3.2, 5.8, 0)); 
    for x, y, r, s in ((-7.6, 5.6, 2.3, (1.2, 1, 0.9)), (-8.2, 2.0, 1.7, (1, 1.2, 0.8)), (3.0, 7.4, 1.8, (1.4, 0.8, 0.6)), (6.8, 6.2, 1.6, (1.1, 1, 0.6))): k.rock(r, (x, y, 0), scale=s, paint=Paint('#8c887e', top='#b4b0a2', dark=0.6, blotch=0.3), sub=2, rough=0.22)
    m = k.mark(); [k.tube([(math.cos(a) * 0.6, math.sin(a) * 0.6, 0), (0, 0, 1.3)], 0.06, TIMBER, n=4) for a in (0.5, 2.6, 4.7)]; k.tube([(0.5, -0.6, 1.1), (-0.5, 0.6, 1.6)], [0.09, 0.15], GOLD, n=8); k._turned(m, (4.6, 5.0), 0); k.fence([(6.2, 3.6), (6.9, 0.4), (6.4, -3.6)], FENCE_W); k.fence([(-6.6, -1.0), (-6.2, -4.6)], FENCE_W); k.box((0.12, 0.12, 3.4), (2.4, 5.2, 0), paint=TIMBER); crest(k, 2.4, 5.05, 1.7, 1.05); barrel(k, -0.6, 4.6); k.cart(1.0, -7.8, 80); return k

def harbor(name):
    """King's Harbor: the white lighthouse, its iron gallery, the great yellow leaded lantern bulging under a red cap; a long jetty on
    piles, and one of the fleet moored at the end of it."""
    k = Human(name, 87, PALE); st = k.st; m = k.mark(); RK = Paint('#8c887e', top='#b4b0a2', dark=0.6, blotch=0.3)
    for x, y, r in ((0, 0.4, 3.2), (-2.4, -0.8, 1.8), (2.2, -0.6, 1.8), (-1.4, 2.2, 2.0)): k.rock(r, (x, y, 0), scale=(1.15, 1.1, 0.3), paint=RK, sub=2, rough=0.2, sink=0.5)
    k.drum(2.1, 1.5, 0.2, 5.0, 7, n=8); [k.tube([(math.cos((i) * math.tau / 8) * r, math.sin((i) * math.tau / 8) * r, z) for r, z in ((2.2, 0.2), (1.58, 5.0))], 0.13, st.trim, n=4) for i in range(8)]; k.cyl(2.2, 2.35, 0.24, (0, 0, 5.0), n=8, paint=IRON); [k.box((0.09, 0.09, 0.75), (math.cos(a) * 2.2, math.sin(a) * 2.2, 5.2), paint=IRON) for a in [i / 16 * math.tau for i in range(16)]]; k.tube(ringpts(2.2, 5.95, 16), 0.06, IRON, n=4)
    k.drum(1.4, 1.25, 5.2, 6.9, 3, n=8); k.box((0.8, 0.3, 1.2), (0, -1.36, 5.3), paint=TIMBER_D); k.corbels(1.35, 6.75, 8, size=(0.4, 0.3, 0.3)); lathe(k, [(1.1, 6.95), (1.55, 7.5), (1.75, 8.3), (1.5, 8.95)], (0, 0, 0), 8, LIT)
    for i in range(8): a = i / 8 * math.tau; k.tube([(math.cos(a) * r, math.sin(a) * r, z) for r, z in ((1.14, 6.95), (1.6, 7.5), (1.8, 8.3), (1.55, 8.95))], 0.09, P('#c8b890', '#dccca4'), n=4); b = a + math.tau / 16; k.tube([(math.cos(b) * r * 0.95, math.sin(b) * r * 0.95, z) for r, z in ((1.14, 6.95), (1.6, 7.5), (1.8, 8.3), (1.55, 8.95))], 0.045, TIMBER_D, n=4)
    [k.tube(ringpts(r, z, 8), 0.05, TIMBER_D, n=4) for r, z in ((1.6, 7.5), (1.74, 7.9), (1.79, 8.3))]; k.hip(3.0, 3.0, 8.9, 1.1, TILES, rows=4, n=8, over=0.28, curve=-0.15, tip=0.05, turn=0); k.cyl(0.1, 0.02, 0.6, (0, 0, 9.95), n=5, paint=IRON); k.round_door(-1.95, 0.95, 1.7, 0.75, deep=0.4); k.group(m, loc=(-5.2, 0.6, 0))
    m = k.mark()  # (the jetty)
    for i in range(22): k.box((2.3, 0.5, 0.13), (k.r.uniform(-0.06, 0.06), -5.6 + i * 0.52, 0.85), rot=(0, k.r.uniform(-1.5, 1.5), k.r.uniform(-2, 2)), paint=WEATHER if i % 3 else OLDWOOD)
    for i in range(5): [k.cyl(0.17, 0.15, 1.5 if i % 2 else 1.75, (q * 1.1, -5.0 + i * 2.5, 0), n=7, paint=TIMBER_D) for q in (-1, 1)]; k.box((2.4, 0.2, 0.2), (0, -5.0 + i * 2.5, 0.65), paint=TIMBER_D)
    k.box((2.2, 1.6, 0.12), (0, -6.5, 0.42), rot=(28, 0, 0), paint=WEATHER); k._turned(m, (3.0, 0.0), 0); ship(k, (3.6, 8.0), 176, 0.92, oars=False)
    crate(k, 2.4, -1.0, 0.7, 0.97, 10); barrel(k, 5.6, -5.0); barrel(k, 6.2, -5.4); crate(k, 0.4, -5.6, 0.85, 0, 14); k.tube(ringpts(0.45, 0.1, 10, (0.2, -4.2)), 0.1, ROPE, n=5); k.tube(ringpts(0.38, 0.26, 10, (0.2, -4.2)), 0.1, ROPE, n=5); k.box((0.14, 0.14, 2.2), (5.2, -3.4, 0), paint=TIMBER); k.ball(0.2, (5.2, -3.4, 2.3), paint=LIT, sub=1); return k

ALL = dict(acherus=acherus, havenmine=mine, havenmill=mill, havenstables=stables, havenfarms=farms, lighttower=lighttower, lightspoint=lightspoint, remembrancecrypt=crypt, avalongate=gate, avalonforge=forge, avalonhall=hall, scarlettavern=tavern, scarlethold=hold, avalonorchard=orchard, crimsonchapel=chapel, scarletoverlook=overlook, kingsharbor=harbor)
if __name__ == '__main__':
    for n, f in ALL.items():
        if not ARGS[1:] or n in ARGS[1:]: f('lm_' + n).export(ARGS[0])
