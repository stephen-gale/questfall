# The rest of the zones' named sights that had only a stand-in (Steve 2026-12-23: every outdoor gap). Our own designs in
# the game's look; each piece's front toward -Y.
#
#   bulwark, longwall (Thoradin's), orchold (Hammerfall), zeppelin (Grom'gol), blackrock (its stronghold), seafort
#   (Tiragarde, Northwatch), ruinkeep (Durnholde), manor (Mistmantle, Cold Hearth), islekeep (Caer Darrow, Fenris),
#   magetown (Ambermill), monastery (the Scarlets'), moonbridge, elflodge (Stonetalon Peak), cursedtower (Althalaxx),
#   fallenhero (Ravencrest Monument), taurencamp (Red Cloud Mesa), hidehut (Kormek's), watchers (Tanaris), taurenwell
#   (Mulgore's), thornmaw (Razorfen), wailingcave, earthgate (Maraudon), dwarfkings (the Valley of Kings)
#
#   python scripts/blender/lm_sights.py <out dir> [names...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from propkit import Kit, Paint
from lm_census import (STONE, STONE_D, WOOD, WOOD_D, CHAR, CANVAS, RED, HIDE, HIDE_D, BONE, IRON, FIRE, IVY, MOSS, LAMP,
                       PLAGUE_SOFT, CRAG, SLATE, MOON, MOON_D, MOON_TRIM, RUNE, at, crenels, barrel, sack, fire)
from lm_famous import OUT, HOLE, BRASS, SNOW, arch, doorway, mesa, torch, tent, build

LOGP = Paint('#5e4028', top='#7e5a3a', dark=0.45, blotch=0.4)
ORCROOF = Paint('#7a2a1c', top='#a03c28', dark=0.45, blotch=0.3)
KEEPS = Paint('#75736e', top='#a09c92', dark=0.42, blotch=0.35, var='#646a58', freq=0.6)
KEEPD = Paint('#504e4c', top='#706c66', dark=0.5, blotch=0.35)
PLASTER = Paint('#a89c84', top='#c8bca0', dark=0.45, blotch=0.35, var='#8a8068')
BARK = Paint('#5a4a5a', top='#7a6878', dark=0.45, blotch=0.4, var='#4a3e52', freq=0.8)
LEAF = Paint('#6a3a9a', top='#a068cc', dark=0.5, blotch=0.4, var='#4e2e84', smooth=True)
PLUM = Paint('#4a2e5e', top='#74508e', dark=0.45, blotch=0.3)
WATER = Paint('#3a86a4', dark=1.0, blotch=0.2, glow=('#2a6a8a', 0.25))
TBLUE = Paint('#2f6a8a', top='#4a8aa8', dark=0.6, blotch=0.25); OCHRE = Paint('#c0702a', top='#d88a3a', dark=0.6, blotch=0.25)


def stakes(k, pts, h=2.2, r=0.17, paint=LOGP):
    """A run of sharpened stakes, one at each point, leaning a little by turns."""
    for i, (x, y) in enumerate(pts): k.cyl(r, 0.03, h * (0.9 + 0.2 * ((i * 7) % 5) / 5), (x, y, -0.1), rot=((i % 3 - 1) * 5, (i % 2 - 0.5) * 8, 0), n=5, paint=paint)


def rubble(k, n, x0, x1, y0, y1, paint, big=0.5):
    for _ in range(n): k.rock(0.25 + k.r.random() * big, (k.r.uniform(x0, x1), k.r.uniform(y0, y1), 0), scale=(1.2, 1, 0.7), paint=paint, rough=0.14)


def pool(k, x, y, a, b, paint=WATER, z=0.07, n=16):
    bm = k.disc(1.0, (0, 0, 0), n=n, paint=paint)
    for v in bm.verts: v.co.x = x + v.co.x * a; v.co.y = y + v.co.y * b; v.co.z = z


def gable(k, x, y, z, w, d, h, paint, rz=0):
    """A pitched roof `w` wide (its gables along X) and `d` deep, `h` high: two sloping slabs."""
    st = k.mark(); L = math.hypot(d / 2 + 0.35, h); a = math.degrees(math.atan2(h, d / 2 + 0.35))
    for s in (-1, 1):
        k.box((w + 0.5, L, 0.18), (0, 0, -0.09), paint=paint)
        k.transform(k.parts[-1][0], (0, s * (d / 4 + 0.17), h / 2), (-s * a, 0, 0))
    k.group(st, (x, y, z), (0, 0, rz))


def house(k, x, y, w, d, h, roof, rz=0, wall=PLASTER, door=True, rh=1.8):
    st = k.mark()
    k.box((w, d, h), (0, 0, 0), paint=wall); k.box((w + 0.12, d + 0.12, 0.45), (0, 0, 0), paint=STONE_D)
    for sx in (-1, 1):
        for sy in (-1, 1): k.box((0.2, 0.2, h), (sx * w / 2, sy * d / 2, 0), paint=WOOD_D)
        for i in range(3): k.box((0.14, d * (0.68 - i * 0.31), rh / 3), (sx * (w / 2 - 0.08), 0, h + i * rh / 3), paint=wall)
    for sy in (-1, 1): k.box((w, 0.16, 0.18), (0, sy * d / 2, h - 0.18), paint=WOOD_D)
    gable(k, 0, 0, h, w, d, rh, roof)
    if door: k.box((0.8, 0.14, 1.6), (0, -d / 2 - 0.05, 0), paint=WOOD_D)
    for s in (-1, 1): k.box((0.55, 0.12, 0.6), (s * w * 0.33, -d / 2 - 0.03, 1.1), paint=LAMP)
    k.group(st, (x, y, 0), (0, 0, rz))


def bulwark():
    """The Bulwark: a road barred by a double line of sharpened logs, a palisade gate standing ajar, two rough watch
    platforms with lanterns, sandbags and a cart of dead."""
    k = Kit('lm_bulwark', seed=1301)
    for i in range(22):
        x = -10.5 + i
        if abs(x) > 1.6: k.cyl(0.36, 0.05, 4.0 + (i * 5 % 4) * 0.3, (x, 1.2 + math.sin(i) * 0.12, 0), n=6, paint=LOGP)
    for s in (-1, 1):
        for z in (1.0, 2.6): k.box((8.6, 0.2, 0.28), (s * 6.2, 0.75, z), paint=WOOD_D)
        stakes(k, [(s * (2.6 + i * 1.0), -1.6 - (i % 2) * 0.4) for i in range(8)], 2.6, 0.15)
        for i in range(8): k.tube([(s * (2.6 + i), -1.2, 0.0), (s * (2.6 + i), -2.8, 1.7)], [0.15, 0.03], LOGP, n=5)
        for sx in (-1, 1):  # (platform)
            for sy in (0, 1): k.box((0.22, 0.22, 5.2), (s * 4.2 + sx * 1.2, 2.2 + sy * 2.2, 0), paint=WOOD_D)
        k.box((3.0, 3.0, 0.2), (s * 4.2, 3.3, 4.2), paint=WOOD)
        for sy in (1.85, 4.75): k.box((3.0, 0.12, 0.7), (s * 4.2, sy, 4.4), paint=WOOD)
        for sx in (-1, 1): k.box((0.18, 0.18, 2.4), (s * 4.2 + sx * 1.3, 3.3, 4.4), paint=WOOD_D)
        gable(k, s * 4.2, 3.3, 6.7, 2.8, 3.0, 1.1, HIDE_D)
        k.cyl(0.2, 0.2, 0.42, (s * 2.9, 1.7, 5.3), n=6, paint=LAMP)
        for i in range(5): sack(k, s * (2.4 + (i % 3) * 0.55), -0.5 + 0.1 * i, 0.42 * (i // 3))
        k.box((0.4, 0.4, 5.0), (s * 1.7, 1.0, 0), paint=WOOD_D)
    k.box((4.4, 0.4, 0.5), (0, 1.0, 4.8), paint=WOOD_D); k.plane((1.6, 2.2), (0, 0.76, 3.6), rot=(90, 0, 0), paint=Paint('#3a2a4a', top='#54406a', dark=0.5, blotch=0.35), sub=2, jitter=0.1)
    for i in range(3): k.box((0.45, 0.16, 3.2), (-1.3 + i * 0.46, 1.9 + i * 0.42, 0.1), rot=(0, 0, 42), paint=WOOD)  # (the gate, ajar)
    k.box((2.2, 1.2, 0.2), (8.2, -4.2, 0.7), rot=(0, 6, 15), paint=WOOD); k.cyl(0.6, 0.6, 0.14, (8.0, -4.9, 0.6), rot=(90, 0, 15), n=10, paint=WOOD_D); k.cyl(0.6, 0.6, 0.14, (8.6, -3.4, 0.6), rot=(90, 0, 15), n=10, paint=WOOD_D)
    for i in range(3): k.tube([(7.4 + i * 0.5, -4.6, 1.0), (7.6 + i * 0.5, -3.8, 1.15)], [0.2, 0.12], CANVAS, n=6)
    k.export(OUT)


def longwall():
    """Thoradin's Wall: a thick wall older than the roads, buttressed and weathered, one great breach tumbled through its
    middle, grass on its broad top, a stub of a tower at one end."""
    k = Kit('lm_long_wall', seed=1302)
    hs = [6.2, 6.4, 6.0, 5.4, 3.6, 1.4, 0.0, 0.0, 1.8, 4.4, 5.8, 6.3, 6.1]
    for i, h in enumerate(hs):
        x = -12 + i * 2.0
        if not h: continue
        k.box((2.05, 3.0, h), (x, 0.4, 0), paint=KEEPS, taper=0.96, jitter=0.07)
        if h > 5: k.box((2.1, 3.3, 0.4), (x, 0.4, h), paint=KEEPD); k.box((0.8, 0.5, 0.8), (x, -0.95, h + 0.4), paint=KEEPS, jitter=0.05); k.box((1.9, 1.6, 0.14), (x, 0.8, h + 0.38), paint=MOSS)
        if i % 3 == 0: k.box((1.0, 1.6, h * 0.8), (x, -1.5, 0), paint=KEEPD, taper=0.72)
    k.cyl(2.6, 2.4, 8.2, (12.2, 0.6, 0), n=10, paint=KEEPS, rings=2, jitter=0.08)
    for i in range(7): a = i / 10 * math.tau; k.box((1.4, 0.7, 0.7 + (i % 3) * 0.7), (12.2 + math.cos(a) * 2.0, 0.6 + math.sin(a) * 2.0, 8.1), rot=(0, 0, math.degrees(a) + 90), paint=KEEPS, jitter=0.1)
    for i in range(12): k.box((1.0 + k.r.random() * 0.8, 0.9, 0.8), (k.r.uniform(-2.6, 3.6), k.r.uniform(-3.2, 3.0), -0.15), rot=(k.r.random() * 30, k.r.random() * 30, k.r.random() * 90), paint=KEEPS, jitter=0.1)
    for x, z, l in ((-9.6, 5.8, 3.4), (-6.4, 5.0, 2.8), (8.4, 5.4, 3.6)): k.box((1.2, 0.2, l), (x, -1.2, z - l), paint=IVY, taper=1.4, jitter=0.15)
    k.export(OUT)


def burrow(k, x, y, r, h, spikes=8, z=0):
    """An orc hall: a squat drum of logs and hide under a spiked, tusked roof, its door a dark mouth with a tusk each side."""
    k.cyl(r, r * 0.92, h, (x, y, z), n=12, paint=LOGP, rings=2); k.cyl(r * 1.03, r * 1.03, 0.3, (x, y, z + h * 0.45), n=12, paint=IRON)
    k.cyl(r * 1.22, r * 0.3, h * 0.85, (x, y, z + h), n=12, paint=ORCROOF, rings=2); k.cyl(r * 0.3, 0.0, h * 0.55, (x, y, z + h * 1.85), n=8, paint=IRON)
    for i in range(spikes):
        a = i / spikes * math.tau + 0.2; c, q = math.cos(a), math.sin(a)
        k.tube([(x + c * r * 1.1, y + q * r * 1.1, z + h * 1.02), (x + c * r * 1.45, y + q * r * 1.45, z + h * 1.1), (x + c * r * 1.55, y + q * r * 1.55, z + h * 1.4)], [0.2, 0.14, 0.02], BONE, n=5)
    k.box((r * 0.7, 0.4, h * 0.72), (x, y - r * 0.93, z), paint=HOLE)
    for s in (-1, 1): k.tube([(x + s * r * 0.45, y - r * 0.95, z), (x + s * r * 0.55, y - r * 1.12, z + h * 0.45), (x + s * r * 0.12, y - r * 1.1, z + h * 0.95)], [0.24, 0.18, 0.03], BONE, n=6)


def orchold():
    """Hammerfall: a spiked great hall behind a palisade, a lookout tower, a war banner, a forge fire and racked axes."""
    k = Kit('lm_orc_hold', seed=1303)
    burrow(k, 0, 2.2, 3.4, 3.4, 9)
    burrow(k, -6.6, 0.6, 1.9, 2.3, 6)
    for i in range(15):
        a = math.radians(-28 + i * 16.9); k.cyl(0.33, 0.04, 3.4 + (i % 3) * 0.35, (math.cos(a) * 9.2, 1.0 + math.sin(a) * 7.0, 0), n=6, paint=LOGP)
        if i < 14: b = math.radians(-28 + (i + 0.5) * 16.9); k.cyl(0.3, 0.04, 3.0, (math.cos(b) * 9.2, 1.0 + math.sin(b) * 7.0, 0), n=6, paint=LOGP)
    for sx in (-1, 1):  # (the lookout)
        for sy in (-1, 1): k.tube([(6.4 + sx * 1.2, 0.4 + sy * 1.2, 0), (6.4 + sx * 0.8, 0.4 + sy * 0.8, 6.0)], 0.16, WOOD_D, n=5)
    k.cyl(1.7, 1.7, 0.25, (6.4, 0.4, 5.8), n=8, paint=WOOD); k.cyl(1.65, 1.75, 0.8, (6.4, 0.4, 6.0), n=8, paint=LOGP, cap=False); k.cyl(1.9, 0.1, 1.9, (6.4, 0.4, 7.9), n=8, paint=ORCROOF)
    for i in range(4): a = i * math.pi / 2 + 0.78; k.box((0.12, 0.12, 2.1), (6.4 + math.cos(a) * 1.5, 0.4 + math.sin(a) * 1.5, 5.9), paint=WOOD_D)
    for x in (-3.6, 3.4): k.cyl(0.11, 0.09, 5.4, (x, -2.6, 0), n=5, paint=WOOD_D); k.plane((1.1, 2.6), (x + 0.6, -2.62, 3.8), rot=(90, 0, 0), paint=RED, sub=2, jitter=0.07); k.cyl(0.14, 0.0, 0.6, (x, -2.6, 5.3), n=5, paint=BONE)
    fire(k, 0, -4.2, 0.9); k.box((2.2, 0.16, 0.16), (-6.4, -3.2, 1.5), paint=WOOD_D)
    for s in (-1, 1): k.box((0.14, 0.14, 1.7), (-6.4 + s * 1.0, -3.2, 0), paint=WOOD_D)
    for i in range(3): k.box((0.08, 0.08, 1.7), (-7.1 + i * 0.7, -3.4, 0), rot=(-7, 0, 0), paint=WOOD); k.box((0.62, 0.08, 0.5), (-7.0 + i * 0.7, -3.3, 1.3), paint=IRON, taper=0.6)
    k.export(OUT)


def zeppelin():
    """Grom'gol: a crooked timber tower of three landings, a goblin airship moored at its top with its patched red envelope,
    propeller and hanging hull; a small orc hall and palisade at its foot."""
    k = Kit('lm_zeppelin', seed=1304)
    T = (4.6, 1.6)
    for sx in (-1, 1):
        for sy in (-1, 1): k.tube([(T[0] + sx * 1.9, T[1] + sy * 1.9, 0), (T[0] + sx * 1.2, T[1] + sy * 1.2, 9.4)], 0.2, WOOD_D, n=5)
    for z, w in ((3.0, 4.2), (6.0, 3.7), (9.0, 3.6)):
        k.box((w, w, 0.22), (T[0], T[1], z), paint=WOOD)
        for s in (-1, 1): k.box((w, 0.1, 0.5), (T[0], T[1] + s * w / 2, z + 0.4), paint=WOOD_D)
    for z in (0, 3.0, 6.0):
        for s in (-1, 1): k.box((0.14, 0.14, 4.0), (T[0] + s * 1.7, T[1] - 1.6 + z * 0.04, z + 0.1), rot=(0, -s * 42, 0), paint=WOOD)
    k.cyl(2.7, 0.2, 2.0, (T[0], T[1], 11.0), n=8, paint=ORCROOF)
    for i in range(4): a = i * math.pi / 2 + 0.78; k.box((0.14, 0.14, 2.0), (T[0] + math.cos(a) * 2.1, T[1] + math.sin(a) * 2.1, 9.1), paint=WOOD_D)
    # (The airship, end on to the tower.)
    c = (-3.6, 1.6, 12.0); R = Paint('#a83a24', top='#d05a38', dark=0.55, blotch=0.35, var='#8a2e1e', smooth=True)
    k.ball(1.0, c, scale=(5.0, 2.2, 2.2), paint=R, sub=3)
    for x in (-2.6, 0, 2.6): k.tube([(c[0] + x, c[1] + math.cos(a) * 2.24 * math.sqrt(1 - (x / 5) ** 2), c[2] + math.sin(a) * 2.24 * math.sqrt(1 - (x / 5) ** 2)) for a in (i / 12 * math.tau for i in range(13))], 0.09, BRASS, n=4)
    for a in (0, 90, 180, 270): k.box((1.6, 0.1, 1.5), (c[0] - 4.6 + 0.0, c[1] + math.sin(math.radians(a)) * 1.0, c[2] + math.cos(math.radians(a)) * 1.0), rot=(a, 0, 0), paint=BRASS, taper=0.5) if a in (0, 180) else k.box((1.6, 1.5, 0.1), (c[0] - 4.6, c[1] + (1 if a == 90 else -1) * 1.5, c[2]), paint=BRASS)
    k.box((4.4, 1.5, 1.0), (c[0], c[1], c[2] - 4.2), paint=WOOD, taper=1.18); k.box((4.7, 1.9, 0.18), (c[0], c[1], c[2] - 3.2), paint=WOOD_D); k.box((1.5, 1.2, 0.9), (c[0] - 1.4, c[1], c[2] - 3.1), paint=WOOD)
    for x in (-1.9, 0, 1.9):
        for s in (-1, 1): k.tube([(c[0] + x, c[1] + s * 0.85, c[2] - 3.1), (c[0] + x * 1.1, c[1] + s * 1.1, c[2] - 1.5)], 0.05, HIDE_D, n=4)
    for i in range(3): st = k.mark(); k.box((0.08, 0.4, 1.3), (0, 0, 0), paint=IRON, taper=0.6); k.group(st, (c[0] - 2.7, c[1], c[2] - 3.7), (i * 120, 0, 0))
    k.box((2.6, 0.9, 0.12), (T[0] - 3.0, T[1], 8.95), paint=WOOD)
    burrow(k, -3.4, 1.0, 2.0, 2.4, 6)
    for i in range(8): k.cyl(0.28, 0.04, 2.7, (-9 + i * 0.62, -1.0 + i * 0.1, 0), n=6, paint=LOGP)
    for i in range(6): k.cyl(0.28, 0.04, 2.7, (7.8 + i * 0.6, -0.6, 0), n=6, paint=LOGP)
    for x, y in ((1.2, -1.6), (1.8, -1.0), (7.6, -1.8)): barrel(k, x, y)
    k.export(OUT)


def blackrock():
    """Blackrock Stronghold: a fort of black iron and black stone jammed into a crag, two horned towers, a portcullis lit
    from inside by its forges, chains, a red banner under a spiked battlement."""
    k = Kit('lm_blackrock_hold', seed=1305)
    B = Paint('#34302e', top='#56504c', dark=0.5, blotch=0.35, var='#2a2624', freq=0.7); R = Paint('#3e3630', top='#5c5046', dark=0.45, blotch=0.4, freq=0.5, refine=False)
    GLOW = Paint('#ff7a20', dark=1.0, glow=('#ff5a10', 0.7))
    for x, y, r, h in ((-8.4, 3.4, 3.0, 8.5), (-4, 5.2, 3.2, 11), (1, 5.6, 3.4, 12.5), (5.6, 4.8, 3.2, 10.5), (9, 3.0, 2.8, 7)): k.rock(r, (x, y, 0), scale=(1, 0.9, h / r / 1.1), paint=R, sub=2, rough=0.3, sink=0.4)
    k.box((9.0, 2.6, 5.6), (0, 1.6, 0), paint=B, bevel=0.1); k.box((9.4, 2.9, 0.5), (0, 1.6, 5.6), paint=IRON)
    for i in range(8): k.cyl(0.26, 0.0, 1.5, (-3.9 + i * 1.12, 0.5, 6.1), n=5, paint=IRON)
    k.box((3.0, 0.3, 3.6), (0, 0.2, 0), paint=GLOW); arch(k, 0, 0.0, 2.6, 1.5, 0.8, 0.7, IRON, n=7)
    for i in range(6): k.box((0.16, 0.2, 3.6), (-1.25 + i * 0.5, -0.1, 0), paint=IRON)
    for z in (0.9, 2.1): k.box((3.0, 0.22, 0.18), (0, -0.12, z), paint=IRON)
    for s in (-1, 1):
        k.box((2.8, 3.0, 8.2), (s * 5.0, 0.8, 0), paint=B, bevel=0.12, taper=0.86); k.box((3.1, 3.3, 0.6), (s * 5.0, 0.8, 8.0), paint=IRON)
        k.cyl(1.7, 0.2, 2.6, (s * 5.0, 0.8, 8.6), rot=(0, 0, 45), n=4, paint=ORCROOF); k.box((0.5, 0.2, 1.4), (s * 5.0, -0.62, 5.2), paint=GLOW)
        for q in (-1, 1): k.tube([(s * 5.0 + q * 1.3, 0.2, 8.4), (s * 5.0 + q * 2.5, -0.2, 9.0), (s * 5.0 + q * 2.6, -0.3, 10.8)], [0.4, 0.28, 0.03], IRON, n=6)
        k.plane((1.2, 3.0), (s * 5.0, -0.82, 3.2), rot=(90, 0, 0), paint=RED, sub=2, jitter=0.06)
        k.tube([(s * 3.6, -0.3, 6.0), (s * 2.6, -0.5, 4.9), (s * 1.5, -0.4, 4.6)], 0.09, IRON, n=4)
        k.cyl(0.7, 0.95, 0.8, (s * 3.0, -2.6, 0), n=8, paint=IRON); k.cyl(0.65, 0.0, 1.3, (s * 3.0, -2.6, 0.7), n=6, paint=FIRE)
        stakes(k, [(s * (6.8 + i * 0.8), -1.6 - (i % 2) * 0.5) for i in range(4)], 2.6, 0.2, IRON)
    k.export(OUT)


def seafort():
    """A sea fort (Tiragarde, Northwatch): a square white-stone keep with a blue-slated turret, a low bastion before it with
    three cannon through its wall, crates of shot, a flagpole."""
    k = Kit('lm_sea_fort', seed=1306)
    W = Paint('#a09a8c', top='#c8c2b2', dark=0.42, blotch=0.32, var='#868478', freq=0.6); ROOF = Paint('#2e4a6a', top='#4a6c90', dark=0.5, blotch=0.3); FLAG = Paint('#2a4a8a', top='#3a5aa0', dark=0.6, blotch=0.2)
    k.box((6.6, 5.4, 6.8), (0.8, 3.0, 0), paint=W, bevel=0.08, taper=0.95); k.box((6.8, 5.6, 0.4), (0.8, 3.0, 6.8), paint=KEEPD)
    crenels(k, -2.2, 3.8, 0.5, 7.2, W, step=1.0); crenels(k, -2.2, 3.8, 5.5, 7.2, W, step=1.0); crenels(k, 1.4, 4.6, -2.2, 7.2, W, step=1.0, along='y'); crenels(k, 1.4, 4.6, 3.8, 7.2, W, step=1.0, along='y')
    k.cyl(1.7, 1.55, 10.4, (4.4, 5.2, 0), n=11, paint=W, rings=3); k.cyl(1.95, 1.95, 0.4, (4.4, 5.2, 10.3), n=11, paint=KEEPD); k.cyl(2.1, 0.05, 3.4, (4.4, 5.2, 10.7), n=11, paint=ROOF, rings=2)
    k.box((1.7, 0.3, 2.6), (0.8, 0.22, 0), paint=WOOD_D); arch(k, 0.8, 0.2, 2.4, 0.85, 0.5, 0.4, KEEPD, n=7)
    for x in (-1.2, 2.8): k.box((0.45, 0.2, 1.3), (x, 0.3, 4.2), paint=HOLE)
    for i in range(9):  # (the bastion's bowed wall, gaps for the guns)
        a = math.radians(200 + i * 17.5); x, y = 0.8 + math.cos(a) * 8.0, 1.6 + math.sin(a) * 6.0; gun = i in (1, 4, 7)
        k.box((2.5, 0.9, 0.9 if gun else 1.9), (x, y, 0), rot=(0, 0, math.degrees(a) + 90), paint=W)
        if not gun: k.box((2.5, 1.1, 0.25), (x, y, 1.9), rot=(0, 0, math.degrees(a) + 90), paint=KEEPD)
        else:
            u, v = math.cos(a), math.sin(a); k.tube([(x - u * 1.6, y - v * 1.6, 1.15), (x + u * 0.8, y + v * 0.8, 1.35)], [0.34, 0.24], IRON, n=9); k.box((0.9, 1.4, 0.7), (x - u * 1.2, y - v * 1.2, 0.2), rot=(0, 0, math.degrees(a) + 90), paint=WOOD)
            for j in range(4): k.ball(0.2, (x - u * 2.6 + (j % 2) * 0.36, y - v * 2.0, 0.2 + (j // 3) * 0.28), paint=IRON)
    k.cyl(0.1, 0.07, 6.0, (-5.6, 2.2, 0), n=6, paint=WOOD_D); k.plane((2.0, 1.2), (-4.6, 2.2, 5.2), rot=(90, 0, 0), paint=FLAG, sub=2, jitter=0.08)
    for x, y in ((-3.4, -1.4), (-3.9, -0.8), (5.0, -0.6)): barrel(k, x, y)
    k.export(OUT)


def ruinkeep():
    """Durnholde: a hill keep long since sacked: a broad round tower gaping down one side, a gate between two stumps, walls
    broken off at every height, grass growing in, an orange rag still on a pole."""
    k = Kit('lm_ruin_keep', seed=1307)
    for i in range(12):
        a = i / 12 * math.tau; h = (9.5, 9.0, 8.2, 7.6, 8.6, 9.2, 8.0, 5.0, 2.6, 1.6, 4.2, 7.8)[i]
        k.box((2.1, 0.9, h), (1.6 + math.cos(a) * 3.4, 3.0 + math.sin(a) * 3.4, 0), rot=(0, 0, math.degrees(a) + 90), paint=KEEPS, jitter=0.07)
        if h > 7.5: k.box((0.9, 1.0, 0.8), (1.6 + math.cos(a) * 3.4, 3.0 + math.sin(a) * 3.4, h), rot=(0, 0, math.degrees(a) + 90), paint=KEEPD)
    k.cyl(3.0, 3.0, 0.3, (1.6, 3.0, 0), n=12, paint=KEEPD); k.cyl(3.0, 3.0, 0.22, (1.6, 3.4, 4.4), n=12, paint=WOOD_D)
    for i, h in enumerate((5.4, 5.0, 3.0, 1.2)): k.box((2.0, 1.2, h), (-3.6 - i * 1.9, 1.6 + i * 0.3, 0), paint=KEEPS, jitter=0.08)
    for i, h in enumerate((4.6, 2.4, 3.4, 1.0)): k.box((2.0, 1.2, h), (6.6 + i * 1.7, 1.2 - i * 0.4, 0), paint=KEEPS, jitter=0.08)
    for s, h in ((-1, 6.2), (1, 3.8)):
        k.cyl(1.25, 1.15, h, (-1.2 + s * 2.4, -2.6, 0), n=9, paint=KEEPS, jitter=0.06); k.cyl(1.35, 1.35, 0.5, (-1.2 + s * 2.4, -2.6, 0), n=9, paint=KEEPD)
        for i in range(4): a = i * 1.5 + s; k.box((0.7, 0.5, 0.6), (-1.2 + s * 2.4 + math.cos(a) * 0.9, -2.6 + math.sin(a) * 0.9, h - 0.05), rot=(0, 0, math.degrees(a) + 90), paint=KEEPS)
    for i in range(4): a = math.pi * (i + 0.5) / 9; k.box((0.9, 1.1, 0.5), (-1.2 - math.cos(a) * 1.35, -2.6, 3.2 + math.sin(a) * 1.35), rot=(0, -90 + math.degrees(a), 0), paint=KEEPD)
    k.cyl(0.09, 0.07, 3.2, (-3.6, -2.6, 6.2), n=5, paint=WOOD_D); k.plane((1.6, 1.0), (-2.8, -2.6, 8.7), rot=(90, 0, 0), paint=Paint('#b86a24', top='#d08a40', dark=0.5, blotch=0.35), sub=2, jitter=0.12)
    rubble(k, 14, -6, 7, -4.8, -0.4, KEEPS, 0.6)
    for x, y in ((3.4, -0.6), (-6.0, 0.4), (8.0, 0.0)): k.box((1.2, 0.22, 2.8), (x, y, 0), paint=IVY, taper=0.4, jitter=0.15)
    k.export(OUT)


def manor():
    """A haunted manor (Mistmantle's, Cold Hearth): two tall gabled wings joined by a hall, slates missing, windows lit a
    sick violet, a crooked chimney, a leaning iron fence and dead ivy."""
    k = Kit('lm_haunted_manor', seed=1308)
    WALL = Paint('#5e5650', top='#80766c', dark=0.42, blotch=0.4, var='#4a4648'); ROOF = Paint('#2c2a36', top='#46424f', dark=0.5, blotch=0.35); WIN = Paint('#c8a0ff', dark=1.0, glow=('#9a6ae8', 0.5))
    k.box((7.0, 4.0, 4.6), (0, 2.2, 0), paint=WALL); gable(k, 0, 2.2, 4.6, 7.0, 4.0, 2.6, ROOF)
    for s, h, rh in ((-1, 6.0, 3.6), (1, 5.2, 3.2)):
        k.box((3.6, 5.6, h), (s * 4.6, 1.4, 0), paint=WALL)
        gable(k, s * 4.6, 1.4, h, 5.6, 3.6, rh, ROOF, rz=90)
        for i in range(4): k.box((3.6 * (0.78 - i * 0.25), 0.16, rh / 4), (s * 4.6, -1.36, h + i * rh / 4), paint=WALL)
        for z in (1.2, 3.6):
            for q in (-1, 1): k.box((0.62, 0.12, 1.2), (s * 4.6 + q * 0.85, -1.45, z), paint=WIN if (q + z + s) % 2 > 0.5 else HOLE); k.box((0.82, 0.16, 0.14), (s * 4.6 + q * 0.85, -1.47, z - 0.14), paint=WOOD_D)
        k.box((0.5, 0.14, 0.8), (s * 4.6, -1.48, h + 0.7), paint=WIN)
        for x in (-1.8, 1.8): k.box((0.2, 0.2, h), (s * 4.6 + x, -1.4, 0), paint=WOOD_D)
    k.box((2.8, 1.6, 0.35), (0, -0.4, 0), paint=STONE_D); k.box((3.0, 1.9, 0.2), (0, -0.4, 3.0), rot=(8, 0, 0), paint=ROOF)
    for s in (-1, 1): k.box((0.2, 0.2, 2.8), (s * 1.2, -1.0, 0.3), paint=WOOD_D); k.box((0.6, 0.12, 1.0), (s * 1.9, 0.14, 3.3), paint=HOLE)
    k.box((1.2, 0.14, 2.3), (0, 0.14, 0.35), paint=HOLE); k.box((0.9, 0.9, 5.2), (2.2, 3.4, 4.4), rot=(0, 4, 0), paint=STONE_D); k.box((1.1, 1.1, 0.3), (2.56, 3.4, 9.5), paint=STONE)
    for i in range(18):
        x = -8.5 + i
        if abs(x) > 1.4: k.box((0.07, 0.07, 1.5), (x, -4.0, 0), rot=((i * 5 % 4 - 1.5) * 5, (i * 3 % 5 - 2) * 3, 0), paint=IRON)
    for s in (-1, 1): k.box((6.8, 0.06, 0.07), (s * 5.0, -4.0, 1.1), paint=IRON); k.box((0.6, 0.6, 1.9), (s * 1.5, -4.0, 0), paint=STONE_D); k.ball(0.34, (s * 1.5, -4.0, 2.1), paint=STONE)
    for x, l in ((-6.0, 4.4), (3.2, 3.2)): k.box((0.9, 0.2, l), (x, -1.5, 0), paint=IVY, taper=0.35, jitter=0.16)
    k.export(OUT)


def islekeep():
    """A keep on its own rock (Caer Darrow, Fenris): grey crags rising out of a ring of dark water, a tall keep with four
    corner turrets on top, an arched bridge down from the gate."""
    k = Kit('lm_isle_keep', seed=1309)
    ROOF = Paint('#34384a', top='#50566e', dark=0.5, blotch=0.3); R = Paint('#5a5852', top='#7a786e', dark=0.45, blotch=0.4, var='#4e5a44', freq=0.5, refine=False)
    pool(k, 0, 1.2, 9.4, 7.4, Paint('#2c5064', dark=1.0, blotch=0.2, glow=('#1c3a4c', 0.25)), n=22)
    for i in range(24): a = i / 24 * math.tau; k.rock(0.5 + (i % 3) * 0.18, (math.cos(a) * 9.4, 1.2 + math.sin(a) * 7.4, 0), scale=(1.3, 1, 0.7), paint=R) if not (4.3 < a < 5.1) else None
    for i in range(9): a = i / 9 * math.tau; k.rock(2.4, (math.cos(a) * 3.6, 2.4 + math.sin(a) * 2.9, 0), scale=(1, 1, 1.25 + (i % 3) * 0.12), paint=R, sub=2, rough=0.3, sink=0.4)
    k.cyl(4.4, 4.0, 3.1, (0, 2.4, 0), n=12, paint=R)
    Z = 3.0
    k.box((5.2, 4.4, 6.4), (0, 2.6, Z), paint=KEEPS, bevel=0.07); k.box((5.5, 4.7, 0.4), (0, 2.6, Z + 6.4), paint=KEEPD); crenels(k, -2.4, 2.4, 0.5, Z + 6.8, KEEPS, step=0.95)
    k.box((2.6, 2.4, 2.6), (0, 3.0, Z + 6.8), paint=KEEPS); k.cyl(2.1, 0.08, 3.2, (0, 3.0, Z + 9.4), rot=(0, 0, 45), n=4, paint=ROOF)
    for sx in (-1, 1):
        for sy, h in ((-1, 7.6), (1, 9.0)): k.cyl(0.95, 0.85, h, (sx * 2.7, 2.6 + sy * 2.2, Z), n=9, paint=KEEPS); k.cyl(1.2, 0.05, 2.4, (sx * 2.7, 2.6 + sy * 2.2, Z + h), n=9, paint=ROOF)
        k.box((0.4, 0.16, 1.2), (sx * 1.3, 0.36, Z + 3.6), paint=LAMP)
    k.box((1.5, 0.2, 2.0), (0, 0.36, Z), paint=WOOD_D); arch(k, 0, 0.3, Z + 1.9, 0.75, 0.4, 0.35, KEEPD, n=7)
    for i in range(9):  # (the bridge, down to the shore)
        t = i / 8; y = -0.2 - t * 6.6; z = (Z + 0.1) * (1 - t * 0.96) + math.sin(t * math.pi) * 0.7
        k.box((2.0, 0.95, 0.4), (0, y, z - 0.35), rot=(20 - (0.5 - t) * -22, 0, 0), paint=KEEPD)
        for s in (-1, 1): k.box((0.22, 0.9, 0.6), (s * 0.95, y, z), rot=(20 - (0.5 - t) * -22, 0, 0), paint=KEEPS)
    for y, h in ((-2.4, 2.4), (-4.8, 1.5)): k.box((1.6, 0.9, h), (0, y, 0), paint=KEEPD)
    k.export(OUT)


def magetown():
    """Ambermill: three plastered houses under violet roofs round a rune circle, an arcane crystal afloat over a plinth in
    its middle, a slim purple-capped tower behind."""
    k = Kit('lm_mage_town', seed=1310)
    ROOF = Paint('#4a3470', top='#6e54a0', dark=0.5, blotch=0.3); GOLD = BRASS
    house(k, -5.6, 1.4, 4.4, 3.6, 2.7, ROOF, rz=38); house(k, 5.8, 1.0, 4.4, 3.6, 2.7, ROOF, rz=-42); house(k, -0.8, 5.6, 5.0, 3.8, 3.0, ROOF)
    k.cyl(1.6, 1.3, 8.4, (4.0, 5.8, 0), n=10, paint=Paint('#9a94a0', top='#c0bac6', dark=0.42, blotch=0.3), rings=3); k.cyl(1.7, 1.7, 0.4, (4.0, 5.8, 8.3), n=10, paint=GOLD); k.cyl(1.95, 0.04, 3.8, (4.0, 5.8, 8.7), n=10, paint=ROOF, rings=2); k.ball(0.26, (4.0, 5.8, 12.6), paint=RUNE)
    for z in (3.0, 6.0): k.box((0.4, 0.2, 1.1), (4.0, 4.4 + z * 0.03, z), paint=LAMP)
    k.cyl(2.6, 2.6, 0.12, (0, 0.2, 0), n=20, paint=Paint('#7a7484', top='#9a94a4', dark=0.6, blotch=0.3))
    for r in (2.3, 1.5): k.tube([(math.cos(i / 20 * math.tau) * r, 0.2 + math.sin(i / 20 * math.tau) * r, 0.15) for i in range(21)], 0.06, RUNE, n=4)
    k.cyl(0.75, 0.5, 0.9, (0, 0.2, 0.1), n=8, paint=STONE); k.cyl(0.0, 0.5, 0.9, (0, 0.2, 1.7), n=6, paint=RUNE) if False else k.cyl(0.05, 0.5, 0.8, (0, 0.2, 1.6), n=6, paint=RUNE); k.cyl(0.5, 0.0, 1.3, (0, 0.2, 2.4), n=6, paint=RUNE)
    for i in range(5): a = i / 5 * math.tau + 0.3; k.box((0.4, 0.3, 1.3), (math.cos(a) * 3.0, 0.2 + math.sin(a) * 3.0, 0), rot=(0, 0, math.degrees(a)), paint=STONE, taper=0.7); k.ball(0.16, (math.cos(a) * 3.0, 0.2 + math.sin(a) * 3.0, 1.5), paint=RUNE)
    k.export(OUT)


def monastery():
    """The Scarlet Monastery: a cathedral front of pale stone, twin belfries under red spires, a rose window over a great
    door, scarlet banners, steps, and a cloister wing either side."""
    k = Kit('lm_scarlet_monastery', seed=1311)
    W = Paint('#94897c', top='#bcb0a0', dark=0.42, blotch=0.32, var='#7a7468', freq=0.6); ROOF = Paint('#7a2420', top='#a03a30', dark=0.5, blotch=0.32); GLASS = Paint('#ff9a50', dark=1.0, glow=('#ff6a28', 0.55))
    k.box((5.4, 4.0, 8.0), (0, 2.4, 0), paint=W)
    for i in range(5): k.box((5.4 * (0.8 - i * 0.19), 3.6, 0.7), (0, 2.4, 8.0 + i * 0.7), paint=W)
    gable(k, 0, 2.6, 8.0, 4.4, 5.4, 3.7, ROOF, rz=90)
    k.cyl(1.35, 1.35, 0.3, (0, 0.5, 6.4), rot=(90, 0, 0), n=16, paint=KEEPD); k.cyl(1.05, 1.05, 0.36, (0, 0.5, 6.4), rot=(90, 0, 0), n=16, paint=GLASS)
    for i in range(4): st = k.mark(); k.box((0.12, 0.1, 2.2), (0, 0, -1.1), paint=KEEPD); k.group(st, (0, 0.12, 6.4), (0, i * 45, 0))
    k.box((2.2, 0.24, 2.8), (0, 0.3, 0.5), paint=WOOD_D); k.cyl(1.1, 1.1, 0.24, (0, 0.42, 3.3), rot=(90, 0, 0), n=12, paint=WOOD_D); arch(k, 0, 0.1, 3.3, 1.15, 0.8, 0.45, KEEPD, n=9); k.box((0.1, 0.3, 3.8), (0, 0.25, 0.5), paint=HOLE)
    for i in range(4): k.box((4.4 - i * 0.4, 0.7, 0.5 - i * 0.125), (0, -0.4 - i * 0.65, 0), paint=KEEPD, bevel=0.02)
    for s in (-1, 1):
        k.box((2.5, 2.7, 10.6), (s * 3.9, 1.6, 0), paint=W, bevel=0.05, taper=0.95); k.box((2.7, 2.9, 0.35), (s * 3.9, 1.6, 6.4), paint=KEEPD); k.box((2.7, 2.9, 0.35), (s * 3.9, 1.6, 10.5), paint=KEEPD)
        k.cyl(1.8, 0.04, 4.6, (s * 3.9, 1.6, 10.85), rot=(0, 0, 45), n=4, paint=ROOF, rings=2); k.box((0.9, 0.2, 1.9), (s * 3.9, 0.26, 7.6), paint=HOLE); k.box((0.4, 0.2, 1.5), (s * 3.9, 0.24, 4.4), paint=GLASS)
        k.plane((1.3, 3.0), (s * 3.9, 0.12, 2.6), rot=(90, 0, 0), paint=RED, sub=2, jitter=0.04); k.cyl(0.32, 0.0, 1.1, (s * 3.9, 0.06, 2.3), n=5, paint=CANVAS)
        k.box((5.4, 3.0, 3.4), (s * 7.8, 2.6, 0), paint=W); gable(k, s * 7.8, 2.6, 3.4, 5.4, 3.0, 1.6, ROOF)
        for i in range(3): x = s * (5.9 + i * 1.7); k.box((0.9, 0.2, 1.7), (x, 1.06, 0), paint=HOLE); arch(k, x, 1.0, 1.7, 0.45, 0.3, 0.25, KEEPD, n=5)
        torch(k, s * 2.7, -2.6)
    k.export(OUT)


def moonbridge():
    """The elves' bridge over still water: a slender marble arch with carved rails, moon lanterns at its ends, lilies and a
    crescent gate at its crown."""
    k = Kit('lm_moon_bridge', seed=1312)
    POOL = Paint('#6aa8dc', dark=1.0, blotch=0.15, glow=('#3a78b8', 0.4)); LANT = Paint('#c8a0ff', dark=1.0, glow=('#a070ff', 0.6)); PAD = Paint('#2e6a4a', top='#4a8a60', dark=0.8, blotch=0.3)
    pool(k, 0, 0, 5.8, 4.6, POOL, n=20)
    for i in range(22):
        a = i / 22 * math.tau
        if abs(math.sin(a)) > 0.35: k.rock(0.5, (math.cos(a) * 5.9, math.sin(a) * 4.7, 0), scale=(1.3, 1, 0.6), paint=MOON_D)
    for i in range(15):
        t = i / 14 * 2 - 1; x = t * 7.4; z = 2.4 * (1 - t * t); a = math.degrees(math.atan(2 * 2.4 * t / 7.4))
        k.box((1.15, 2.4, 0.35), (x, 0, z), rot=(0, a, 0), paint=MOON)
        for s in (-1, 1):
            k.box((1.15, 0.2, 0.18), (x, s * 1.15, z + 1.15), rot=(0, a, 0), paint=MOON_TRIM)
            if i % 2 == 0: k.cyl(0.11, 0.09, 1.0, (x, s * 1.15, z + 0.25), n=6, paint=MOON)
    for s in (-1, 1):
        for q in (-1, 1): k.cyl(0.26, 0.2, 2.6, (s * 7.4, q * 1.35, 0), n=8, paint=MOON_D); k.ball(0.32, (s * 7.4, q * 1.35, 2.95), scale=(1, 1, 1.25), paint=LANT); k.cyl(0.4, 0.02, 0.5, (s * 7.4, q * 1.35, 3.25), n=8, paint=PLUM)
        k.cyl(0.2, 0.16, 3.2, (0, s * 1.35, 2.3), n=8, paint=MOON)
    k.tube([(0, -1.35, 5.4), (0, -0.7, 6.1), (0, 0, 6.35), (0, 0.7, 6.1), (0, 1.35, 5.4)], [0.16, 0.24, 0.3, 0.24, 0.16], PLUM, n=6)
    k.tube([(math.sin(a) * 0.6, 0, 7.3 - math.cos(a) * 0.6) for a in (math.radians(-130 + i * 26) for i in range(11))], [0.02, 0.07, 0.12, 0.15, 0.17, 0.18, 0.17, 0.15, 0.12, 0.07, 0.02], MOON, n=5)
    for x, y in ((-2.6, -2.6), (-1.4, -3.2), (2.4, -2.4), (3.2, 2.2), (-2.8, 2.6), (0.8, 3.0)): k.cyl(0.5, 0.5, 0.05, (x, y, 0.09), n=9, paint=PAD)
    for x, y in ((-2.6, -2.6), (2.4, -2.4), (0.8, 3.0)): k.ball(0.18, (x, y, 0.22), paint=LANT)
    k.export(OUT)


def elflodge():
    """The night elves' lodge (Stonetalon Peak): a hall of dark timber round a living trunk, two tiers of swept plum roofs,
    a carved bear's head over its door, a stair, lanterns, violet leaves over it all."""
    k = Kit('lm_elf_lodge', seed=1313)
    LANT = Paint('#c8a0ff', dark=1.0, glow=('#a070ff', 0.6)); TIMBER = Paint('#4e3a3c', top='#6e5454', dark=0.45, blotch=0.4)
    k.tube([(0.2, 2.2, 0), (0, 2.2, 5), (0.3, 2.3, 9.4), (0.0, 2.2, 12.4)], [1.7, 1.3, 1.0, 0.6], BARK, n=9)
    for i in range(5): a = i / 5 * math.tau + 0.3; k.tube([(0, 2.2, 9.6), (math.cos(a) * 1.8, 2.2 + math.sin(a) * 1.6, 11.2), (math.cos(a) * 3.2, 2.2 + math.sin(a) * 2.8, 12.2)], [0.5, 0.36, 0.15], BARK, n=6); k.ball(2.1, (math.cos(a) * 3.0, 2.2 + math.sin(a) * 2.6, 12.8), scale=(1.15, 1.1, 0.6), paint=LEAF, sub=2, jitter=0.45)
    k.ball(2.4, (0, 2.2, 14.0), scale=(1.2, 1.1, 0.6), paint=LEAF, sub=2, jitter=0.45)
    k.box((8.0, 5.2, 0.8), (0, 2.0, 0), paint=MOON_D, bevel=0.06); k.box((6.4, 3.8, 3.0), (0, 2.2, 0.8), paint=TIMBER)
    for x in (-3.5, -1.7, 1.7, 3.5): k.cyl(0.26, 0.22, 3.2, (x, -0.2, 0.8), n=8, paint=TIMBER); k.cyl(0.34, 0.34, 0.3, (x, -0.2, 0.8), n=8, paint=MOON)
    def swept(z, w, d, h):
        for s in (-1, 1): k.tube([(0, 2.0, z + h), (s * w * 0.35, 2.0, z + h * 0.6), (s * w * 0.75, 2.0, z + h * 0.12), (s * w, 2.0, z + h * 0.2), (s * w * 1.16, 2.0, z + h * 0.65)], [d, d * 0.98, d * 0.85, d * 0.5, 0.08], PLUM, n=6, flat=(1, 0.2))
    swept(3.9, 4.8, 3.3, 1.9); k.box((3.8, 2.6, 1.6), (0, 2.1, 5.2), paint=TIMBER); swept(6.6, 3.2, 2.2, 1.7)
    k.box((1.7, 0.2, 2.4), (0, 0.24, 0.8), paint=HOLE)
    k.ball(0.85, (0, -0.9, 4.7), scale=(1.0, 0.9, 0.9), paint=TIMBER, sub=2); k.box((0.6, 0.8, 0.5), (0, -1.7, 4.2), paint=TIMBER, taper=0.8)
    for s in (-1, 1): k.ball(0.28, (s * 0.6, -0.8, 5.4), paint=TIMBER); k.ball(0.1, (s * 0.3, -1.62, 4.95), paint=LANT); k.ball(0.28, (s * 4.4, -0.8, 3.1), scale=(1, 1, 1.3), paint=LANT); k.cyl(0.04, 0.04, 0.8, (s * 4.4, -0.8, 3.4), n=4, paint=MOON_TRIM); k.box((0.9, 0.12, 1.2), (s * 2.6, 0.24, 1.8), paint=LANT)
    for i in range(3): k.box((2.8 - i * 0.2, 0.6, 0.6 - i * 0.2), (0, -0.9 - i * 0.55, 0), paint=MOON, bevel=0.03)
    k.export(OUT)


def cursedtower():
    """The Tower of Althalaxx: a slim elven tower split down one side, black thorns of shadow growing through the marble, a
    violet fire burning in its broken crown, summoning stones at its foot."""
    k = Kit('lm_cursed_tower', seed=1314)
    SH = Paint('#b060ff', dark=1.0, glow=('#8030e0', 0.6)); TH = Paint('#2a1e34', top='#443052', dark=0.5, blotch=0.35)
    k.cyl(3.4, 3.2, 0.6, (0, 1.0, 0), n=12, paint=MOON_D); k.cyl(2.3, 1.9, 4.6, (0, 1.0, 0.6), n=11, paint=MOON, rings=2, jitter=0.05); k.cyl(2.3, 2.3, 0.4, (0, 1.0, 5.1), n=11, paint=MOON_TRIM); k.cyl(1.8, 1.6, 4.2, (0, 1.0, 5.5), n=11, paint=MOON, rings=2, jitter=0.06)
    for i in range(9):
        a = i / 9 * math.tau; h = (2.6, 2.0, 0.6, 0.3, 1.0, 2.2, 3.0, 2.8, 1.6)[i]; k.box((1.2, 0.4, h), (math.cos(a) * 1.5, 1.0 + math.sin(a) * 1.5, 9.5), rot=(0, 0, math.degrees(a) + 90), paint=MOON, taper=0.8, jitter=0.07)
    k.cyl(0.9, 0.0, 2.6, (0, 1.0, 9.5), n=7, paint=SH); k.ball(0.5, (0, 1.0, 12.6), paint=SH, sub=2)
    k.box((1.3, 0.3, 2.3), (0, -1.2, 0.6), paint=HOLE); arch(k, 0, -1.15, 2.8, 0.65, 0.4, 0.35, MOON_TRIM, n=7); k.tube([(0.9, -1.0, 3.6), (0.5, -0.95, 5.0), (0.95, -0.7, 6.4), (0.4, -0.6, 8.0), (0.7, -0.5, 9.6)], [0.05, 0.14, 0.1, 0.16, 0.2], SH, n=4)
    for i in range(7):
        a = i / 7 * math.tau + 0.5
        if 4.2 < a % math.tau < 5.2: continue
        k.tube([(math.cos(a) * 3.4, 1.0 + math.sin(a) * 3.2, -0.1), (math.cos(a) * 3.6, 1.0 + math.sin(a) * 3.4, 2.0), (math.cos(a + 0.35) * 2.6, 1.0 + math.sin(a + 0.35) * 2.6, 4.2), (math.cos(a + 0.7) * 2.1, 1.0 + math.sin(a + 0.7) * 2.1, 6.6)], [0.5, 0.4, 0.24, 0.03], TH, n=6)
    for i in range(3): x = -3.4 + i * 3.4; k.box((0.7, 0.45, 2.1), (x, -3.8 - (i == 1) * 0.8, 0), rot=(0, (i - 1) * 6, 0), paint=TH, taper=0.7); k.box((0.3, 0.06, 0.8), (x, -4.06 - (i == 1) * 0.8, 0.8), paint=SH)
    rubble(k, 9, -4.6, 4.6, -2.8, 0.2, MOON, 0.4)
    k.export(OUT)


def fallenhero():
    """Ravencrest Monument: a colossal elven warrior of blue-white stone broken at the thighs, the legs still on their
    plinth, the upper half lying before them, helm half in the ground, one arm holding a great glaive up."""
    k = Kit('lm_fallen_hero', seed=1315)
    k.box((6.4, 4.6, 1.2), (-4.4, 2.6, 0), paint=MOON_D, bevel=0.08); k.box((5.8, 4.0, 0.5), (-4.4, 2.6, 1.2), paint=MOON, bevel=0.05)
    for s, h in ((-1, 4.6), (1, 3.4)): k.box((1.5, 2.2, 0.8), (-4.4 + s * 1.2, 2.2, 1.7), paint=MOON); k.cyl(0.85, 0.7, h, (-4.4 + s * 1.2, 2.7, 1.7), n=9, paint=MOON, jitter=0.06); k.box((1.3, 1.2, 1.0), (-4.4 + s * 1.2, 2.3, 3.4), paint=MOON_TRIM, taper=0.8)
    # (Fallen: torso along X, shoulders, helm, crest.)
    k.tube([(0.2, -0.6, 1.0), (2.2, -0.9, 1.2), (4.2, -1.2, 1.35), (5.4, -1.4, 1.2)], [1.2, 1.35, 1.75, 1.2], MOON, n=9, flat=(1.15, 0.85)); k.tube([(1.6, -0.9, 1.2), (2.2, -0.95, 1.2)], [1.5, 1.5], MOON_TRIM, n=9, flat=(1.15, 0.88))
    for s in (-1, 1): k.ball(1.15, (4.6, -1.2 + s * 1.9, 1.3), scale=(1, 1, 0.85), paint=MOON_D, sub=2)
    k.ball(1.25, (7.2, -1.6, 0.85), scale=(1.1, 0.95, 1.05), paint=MOON, sub=2); k.box((0.9, 0.24, 1.0), (7.1, -2.82, 0.5), paint=HOLE); k.tube([(6.2, -1.5, 2.0), (7.4, -1.6, 2.7), (8.8, -1.8, 2.0), (9.4, -1.9, 0.8)], [0.2, 0.42, 0.34, 0.05], MOON_TRIM, n=5, flat=(0.4, 1.3))
    for s in (-1, 1): k.tube([(7.4, -1.6 + s * 1.1, 1.2), (8.0, -1.6 + s * 1.7, 1.7), (8.2, -1.6 + s * 2.6, 2.4)], [0.3, 0.2, 0.02], MOON, n=5)
    k.tube([(4.6, -3.0, 1.4), (4.2, -3.6, 3.4), (4.6, -3.4, 5.4)], [0.62, 0.56, 0.44], MOON, n=8); k.ball(0.6, (4.7, -3.4, 5.8), paint=MOON_D, sub=2)
    k.tube([(4.7 + math.cos(a) * 2.8, -3.4, 5.8 + math.sin(a) * 2.8) for a in (math.radians(-50 + i * 25) for i in range(12))], [0.03] + [0.18, 0.32, 0.38, 0.36, 0.3, 0.3, 0.36, 0.38, 0.32, 0.18] + [0.03], Paint('#8aa0c0', top='#d0dcec', dark=0.4, blotch=0.2), n=4, flat=(0.35, 1.5))
    rubble(k, 14, -3.0, 6.0, -4.2, 1.6, MOON_D, 0.6)
    for x, y in ((-6.6, 0.4), (1.6, -2.0)): k.box((1.2, 0.3, 1.8), (x, y, 0), paint=IVY, taper=0.4, jitter=0.18)
    k.export(OUT)


def taurencamp():
    """A tauren camp (Red Cloud Mesa, Taurajo, Aparaje): three painted tents round a drum and a fire, a great carved totem
    behind, hides stretched on frames, a sun-bleached skull over the way in."""
    k = Kit('lm_tauren_camp', seed=1316)
    tent(k, -5.2, 1.6, 0, 2.3, 4.6, TBLUE, 20); tent(k, 5.0, 1.8, 0, 2.3, 4.6, OCHRE, -20); tent(k, -1.0, 5.0, 0, 2.6, 5.4, RED)
    for i, p in enumerate((WOOD_D, OCHRE, WOOD_D, TBLUE, WOOD_D, RED)): k.cyl(0.62, 0.56, 1.1, (3.2, 5.0, i * 1.1), n=8, paint=p)
    for z in (1.2, 3.4, 5.6):
        k.cyl(0.24, 0.05, 0.6, (3.2, 4.5, z + 0.5), rot=(80, 0, 0), n=6, paint=BRASS)
        for s in (-1, 1): k.ball(0.13, (3.2 + s * 0.26, 4.42, z + 0.75), paint=CANVAS)
    for s in (-1, 1): k.box((2.0, 0.18, 0.8), (3.2 + s * 1.3, 5.0, 5.6), rot=(0, -s * 14, 0), paint=TBLUE, taper=0.8); k.tube([(3.2 + s * 0.4, 5.0, 6.8), (3.2 + s * 1.1, 5.0, 7.1), (3.2 + s * 1.2, 5.0, 7.8)], [0.2, 0.14, 0.02], BONE, n=5)
    fire(k, 0.0, -0.8, 1.0); k.cyl(0.8, 0.65, 0.9, (-2.4, -1.6, 0), n=10, paint=WOOD_D); k.cyl(0.84, 0.84, 0.1, (-2.4, -1.6, 0.88), n=10, paint=HIDE)
    for x, y, rz in ((7.4, -1.4, -30), (-7.6, -1.6, 30)):
        st = k.mark()
        for s in (-1, 1): k.cyl(0.08, 0.07, 2.4, (s * 1.0, 0, 0), n=5, paint=WOOD_D)
        for z in (0.4, 2.2): k.box((2.2, 0.1, 0.1), (0, 0, z), paint=WOOD_D)
        k.plane((1.6, 1.5), (0, -0.04, 1.35), rot=(90, 0, 0), paint=HIDE, sub=2, jitter=0.12); k.group(st, (x, y, 0), (0, 0, rz))
    for s in (-1, 1): k.tube([(s * 1.9, -5.0, 0), (s * 1.7, -5.0, 3.6)], 0.15, WOOD_D, n=5); k.box((0.4, 0.08, 1.3), (s * 1.3, -5.1, 2.3), paint=RED if s > 0 else TBLUE, taper=0.6)
    k.box((4.4, 0.24, 0.24), (0, -5.0, 3.5), paint=WOOD_D); k.ball(0.42, (0, -5.2, 3.7), scale=(0.8, 0.7, 1.2), paint=BONE, sub=2)
    for s in (-1, 1): k.tube([(s * 0.3, -5.2, 4.0), (s * 1.0, -5.2, 4.1), (s * 1.3, -5.2, 4.7)], [0.15, 0.1, 0.02], BONE, n=5)
    k.export(OUT)


def hidehut():
    """A lone hunter's hut (Kormek's, Tanner's): a low dome of hides over bent poles, meat smoking on a rack, pelts pegged
    out, a stool by a small fire."""
    k = Kit('lm_hide_hut', seed=1317)
    k.ball(2.6, (0, 1.6, 0.2), scale=(1.15, 1, 1.0), paint=HIDE, sub=2, jitter=0.12)
    for i in range(6): a = i / 6 * math.pi; k.tube([(math.cos(a) * 3.05 * math.cos(t), 1.6 + math.sin(a) * 2.7 * math.cos(t), 0.2 + 2.7 * math.sin(t)) for t in (j / 8 * math.pi for j in range(9))], 0.09, WOOD_D, n=4)
    k.box((1.3, 0.3, 1.8), (0, -1.05, 0), paint=HOLE)
    for s in (-1, 1): k.tube([(s * 0.8, -1.2, 0), (s * 0.7, -1.3, 1.6), (0, -1.3, 2.3)], [0.18, 0.14, 0.08], BONE, n=5)
    for s in (-1, 1): k.tube([(4.6 + s * 1.2, -0.6, 0), (4.6 + s * 1.1, -0.2, 2.3)], 0.09, WOOD_D, n=5); k.tube([(4.6 + s * 1.2, 0.2, 0), (4.6 + s * 1.1, -0.2, 2.3)], 0.09, WOOD_D, n=5)
    k.box((2.6, 0.1, 0.1), (4.6, -0.2, 2.2), paint=WOOD_D)
    for i in range(4): k.box((0.3, 0.12, 0.8), (3.8 + i * 0.52, -0.2, 1.35), paint=Paint('#8a3a2a', top='#a85a40', dark=0.5, blotch=0.4), taper=0.7)
    fire(k, 1.6, -2.8, 0.7); k.cyl(0.34, 0.3, 0.55, (0.2, -3.2, 0), n=7, paint=WOOD)
    st = k.mark()
    for s in (-1, 1): k.cyl(0.08, 0.07, 2.6, (s * 1.2, 0, 0), n=5, paint=WOOD_D)
    k.box((2.6, 0.1, 0.1), (0, 0, 2.4), paint=WOOD_D); k.box((2.6, 0.1, 0.1), (0, 0, 0.4), paint=WOOD_D); k.plane((1.9, 1.7), (0, -0.04, 1.4), rot=(90, 0, 0), paint=HIDE_D, sub=2, jitter=0.16); k.group(st, (-4.2, -1.0, 0), (0, 0, 32))
    for x, y in ((-2.4, -2.2), (3.0, 1.8)): sack(k, x, y)
    k.ball(0.36, (-0.2, -1.6, 2.7), scale=(0.8, 0.8, 1.1), paint=BONE, sub=2)
    k.export(OUT)


def watchers():
    """The Valley of the Watchers: three stone giants seated in a half ring, hands on their knees, sand to their shins, one
    with its head fallen at its feet, a sealed bronze door in the plinth between them."""
    k = Kit('lm_stone_watchers', seed=1318)
    ROCKS = Paint('#a88a5e', top='#d0b080', dark=0.4, blotch=0.35, var='#94784e', freq=0.7); ROCKD = Paint('#7e6440', top='#a08454', dark=0.5, blotch=0.35); SAND = Paint('#c4a46c', top='#d8bc84', dark=0.7, blotch=0.25, smooth=True)
    def giant(x, y, rz, head=True):
        st = k.mark()
        k.box((4.0, 3.0, 3.2), (0, 1.2, 0), paint=ROCKD, bevel=0.08); k.box((3.8, 0.9, 7.0), (0, 2.6, 0), paint=ROCKD, bevel=0.08)
        k.box((3.0, 1.8, 3.8), (0, 1.4, 3.0), paint=ROCKS, bevel=0.15, taper=1.18)
        for s in (-1, 1):
            k.box((1.2, 2.8, 1.2), (s * 0.95, -0.6, 2.6), paint=ROCKS, bevel=0.1); k.box((1.15, 1.2, 3.0), (s * 0.95, -1.6, 0), paint=ROCKS, bevel=0.1); k.box((1.2, 1.7, 0.6), (s * 0.95, -2.0, 0), paint=ROCKD)
            k.box((0.95, 1.1, 2.7), (s * 2.1, 1.2, 4.0), paint=ROCKS, bevel=0.1); k.box((0.85, 2.6, 0.85), (s * 1.75, -0.2, 3.7), paint=ROCKS, bevel=0.08)
        if head: k.box((1.5, 1.5, 1.8), (0, 1.2, 6.9), paint=ROCKS, bevel=0.18); k.box((1.9, 1.1, 0.8), (0, 1.3, 8.2), paint=ROCKD, taper=0.7, bevel=0.06); k.box((0.6, 0.3, 1.2), (0, 0.4, 6.2), paint=ROCKD, taper=0.8)
        for s in (-1, 1):
            if head: k.box((0.36, 0.14, 0.18), (s * 0.36, 0.42, 7.9), paint=HOLE)
        k.group(st, (x, y, 0), (0, 0, rz))
    giant(0, 3.6, 0); giant(-6.6, 1.4, 42); giant(6.6, 1.4, -42, head=False)
    k.box((1.5, 1.5, 1.8), (4.0, -3.0, -0.2), rot=(24, 50, 20), paint=ROCKS, bevel=0.18)
    k.cyl(1.2, 1.2, 0.2, (0, -0.3, 0.05), n=14, paint=BRASS)
    for x, y, r in ((-3.4, 0.4, 2.0), (3.6, 0.6, 2.2), (-8.6, -0.6, 1.8), (8.6, -0.4, 1.8), (0, 5.6, 2.6)): k.ball(r, (x, y, -0.1), scale=(1.4, 1, 0.3), paint=SAND, sub=2, jitter=0.1)
    k.export(OUT)


def taurenwell():
    """A tauren water well (Winterhoof's, Thunderhorn's, Wildmane's): a ring of river stones under a hide canopy on four
    carved posts, a bucket on a hoist, clay jars, feathered spears."""
    k = Kit('lm_tauren_well', seed=1319)
    k.cyl(1.7, 1.6, 0.4, (0, 0, 0), n=12, paint=STONE_D)
    for r, z, n in ((1.5, 0.3, 11), (1.45, 0.75, 11)):
        for i in range(n): a = (i + (z > 0.5) * 0.5) / n * math.tau; k.rock(0.42, (math.cos(a) * r, math.sin(a) * r, z - 0.1), scale=(1.1, 1.1, 0.8), paint=STONE)
    k.disc(1.15, (0, 0, 0.75), n=12, paint=WATER)
    for sx in (-1, 1):
        for sy in (-1, 1):
            k.cyl(0.24, 0.2, 4.0, (sx * 2.3, sy * 2.3, 0), n=7, paint=WOOD); k.cyl(0.3, 0.3, 0.4, (sx * 2.3, sy * 2.3, 1.6), n=7, paint=TBLUE); k.cyl(0.3, 0.3, 0.3, (sx * 2.3, sy * 2.3, 2.6), n=7, paint=RED); k.cyl(0.26, 0.0, 0.7, (sx * 2.3, sy * 2.3, 4.0), n=6, paint=BONE)
    k.cyl(3.9, 0.25, 1.9, (0, 0, 3.7), rot=(0, 0, 45), n=4, paint=HIDE, rings=2); k.cyl(3.45, 2.9, 0.34, (0, 0, 3.96), rot=(0, 0, 45), n=4, paint=OCHRE, cap=False)
    for i in range(3): a = i * 2.1; k.tube([(0, 0, 5.4), (math.cos(a) * 0.4, math.sin(a) * 0.4, 6.4)], 0.07, WOOD_D, n=4)
    k.box((0.05, 0.05, 2.2), (0, 0, 2.0), paint=HIDE_D); k.cyl(0.3, 0.38, 0.55, (0, 0, 1.5), n=8, paint=WOOD)
    for x, y, s in ((-3.2, -1.6, 0.5), (-3.7, -0.8, 0.4), (3.4, -1.4, 0.48)): k.ball(s, (x, y, s * 0.9), scale=(1, 1, 1.1), paint=OCHRE, sub=2); k.cyl(s * 0.45, s * 0.6, 0.25, (x, y, s * 1.8), n=8, paint=TBLUE)
    for x, y in ((3.8, 1.0), (-3.9, 1.4)): k.cyl(0.06, 0.05, 3.6, (x, y, 0), n=5, paint=WOOD_D); k.box((0.3, 0.06, 1.0), (x + 0.2, y, 2.4), rot=(0, 160, 0), paint=RED, taper=0.3)
    k.export(OUT)


def thornmaw():
    """The way into Razorfen: thorn trunks as thick as towers twisted together over a dark mouth in a root-bound mound,
    barbs down every one, quilboar totems and skulls before it."""
    k = Kit('lm_thorn_maw', seed=1320)
    TH = Paint('#5e4a34', top='#82684a', dark=0.45, blotch=0.4, var='#4a3e2a', freq=0.8); E = Paint('#7a5a3c', top='#96734e', dark=0.45, blotch=0.4, freq=0.5, refine=False)
    for x, y, r, h in ((-5, 3.8, 3.2, 4.6), (0, 4.6, 3.8, 6.4), (5, 3.8, 3.2, 4.8)): k.rock(r, (x, y, 0), scale=(1.2, 1, h / r / 1.1), paint=E, sub=2, sink=0.4)
    k.ball(2.2, (0, 1.6, 0.6), scale=(1.1, 0.7, 1.35), paint=HOLE, sub=2)
    def vine(pts, r0):
        n = len(pts); rad = [r0 * (1 - 0.86 * i / (n - 1)) for i in range(n)]; k.tube(pts, rad, TH, n=7)
        for i in range(1, n - 1):
            for q in (-1, 1): x, y, z = pts[i]; k.tube([(x, y, z), (x + q * rad[i] * 1.6, y - rad[i] * 1.2, z + rad[i] * 1.3), (x + q * rad[i] * 1.9, y - rad[i] * 1.4, z + rad[i] * 2.4)], [rad[i] * 0.5, rad[i] * 0.26, 0.02], BONE, n=4)
    for s in (-1, 1):
        vine([(s * 3.4, 0.4, -0.2), (s * 3.9, 0.0, 2.6), (s * 3.0, -0.2, 5.0), (s * 0.6, -0.2, 6.6), (-s * 2.2, 0.2, 7.4), (-s * 4.4, 0.6, 9.2)], 1.05)
        vine([(s * 6.6, 1.2, -0.2), (s * 7.4, 0.8, 3.0), (s * 6.4, 0.6, 6.0), (s * 7.4, 0.6, 8.6), (s * 9.0, 0.8, 10.4)], 0.95)
        vine([(s * 9.4, 0.2, -0.2), (s * 9.0, -0.6, 1.8), (s * 7.2, -1.0, 3.0), (s * 5.2, -0.8, 2.4), (s * 4.2, -0.8, 0.6)], 0.6)
        vine([(s * 4.6, 3.4, 3.6), (s * 3.4, 3.0, 7.0), (s * 4.6, 2.8, 9.8), (s * 2.6, 2.6, 12.0)], 0.8)
        k.cyl(0.14, 0.11, 3.0, (s * 3.0, -3.4, 0), n=6, paint=WOOD_D); k.ball(0.42, (s * 3.0, -3.5, 3.2), scale=(0.85, 1.1, 1), paint=BONE, sub=2)
        for q in (-1, 1): k.tube([(s * 3.0 + q * 0.2, -3.8, 3.0), (s * 3.0 + q * 0.5, -4.0, 3.1), (s * 3.0 + q * 0.5, -4.0, 3.5)], [0.1, 0.07, 0.01], BONE, n=4)
        k.box((0.5, 0.08, 1.2), (s * 3.0, -3.56, 1.5), paint=RED, taper=1.3)
    for i in range(8): k.cyl(0.12, 0.0, 0.9 + (i % 3) * 0.3, (-1.8 + i * 0.52, 0.2, 3.3 - abs(i - 3.5) * 0.3), rot=(185, 0, 0), n=5, paint=BONE)
    k.export(OUT)


def wailingcave():
    """The Wailing Caverns: a hill whose face has worn into a howling head, two hollow eyes and a gaping mouth to walk in
    by, green mist-light deep in it, a little oasis pool and ferns before it."""
    k = Kit('lm_wailing_cave', seed=1321)
    R = Paint('#8a6e4a', top='#ae8e60', dark=0.42, blotch=0.4, var='#6e6a40', freq=0.5, refine=False); G = Paint('#3aa070', dark=1.0, glow=('#208a50', 0.5))
    for x, y, r, h in ((-6.4, 3.6, 3.4, 6.2), (6.4, 3.6, 3.4, 6.0), (0, 5.0, 4.6, 10.0), (-3.6, 4.4, 3.4, 8.6), (3.6, 4.4, 3.4, 8.4)): k.rock(r, (x, y, 0), scale=(1.1, 0.95, h / r / 1.1), paint=R, sub=2, rough=0.24, sink=0.4)
    k.ball(4.0, (0, 2.6, 4.4), scale=(1.0, 0.6, 1.15), paint=R, sub=2, jitter=0.35)
    k.ball(1.9, (0, 0.8, 1.5), scale=(0.95, 0.5, 1.5), paint=HOLE, sub=2); k.ball(1.0, (0, 0.2, 1.2), scale=(0.9, 0.3, 1.3), paint=G, sub=2); k.ball(0.95, (0, 0.04, 1.1), scale=(0.6, 0.3, 0.9), paint=HOLE, sub=2)
    for s in (-1, 1):
        k.ball(0.85, (s * 1.6, 0.6, 5.9), scale=(1, 0.5, 1.25), paint=HOLE, sub=2); k.tube([(s * 0.5, 0.1, 6.5), (s * 1.6, -0.2, 7.3), (s * 2.9, 0.4, 6.5)], [0.3, 0.55, 0.3], R, n=6)
        k.tube([(s * 2.0, 0.2, 0), (s * 2.3, 0.0, 2.2), (s * 1.8, 0.0, 4.0)], [0.9, 0.7, 0.4], R, n=7)
        k.box((1.0, 0.24, 3.0), (s * 3.4, 0.4, 3.6), paint=IVY, taper=1.4, jitter=0.2)
    k.box((0.9, 0.8, 1.6), (0, -0.2, 4.4), paint=R, taper=0.5)
    for i in range(7): k.cyl(0.22, 0.0, 0.8 + (i % 2) * 0.5, (-1.2 + i * 0.4, 0.0, 4.2 - abs(i - 3) * 0.12), rot=(180, 0, 0), n=5, paint=R)
    pool(k, 3.4, -3.2, 2.4, 1.6, WATER)
    for i in range(10): a = i / 10 * math.tau; k.rock(0.35, (3.4 + math.cos(a) * 2.5, -3.2 + math.sin(a) * 1.7, 0), paint=STONE)
    for x, y in ((0.4, -3.6), (6.2, -2.6), (4.8, -5.0), (-3.6, -2.2)):
        for i in range(6): a = i / 6 * math.tau; k.tube([(x, y, 0), (x + math.cos(a) * 0.7, y + math.sin(a) * 0.7, 0.9), (x + math.cos(a) * 1.3, y + math.sin(a) * 1.3, 0.5)], [0.1, 0.14, 0.02], MOSS, n=4, flat=(1, 0.3))
    k.export(OUT)


def earthgate():
    """Maraudon: a cliff of grey-violet rock with a towering carved doorway, two stone centaurs rearing either side of it,
    crystal seams of orange and purple, roots hanging down."""
    k = Kit('lm_earth_gate', seed=1322)
    R = Paint('#6a6470', top='#8c8694', dark=0.45, blotch=0.4, var='#5c5a62', freq=0.5, refine=False); S = Paint('#8a8490', top='#b0aab6', dark=0.42, blotch=0.35)
    OR = Paint('#ff9a40', dark=1.0, glow=('#ff7a20', 0.55)); PU = Paint('#b070ff', dark=1.0, glow=('#8a40e8', 0.55))
    for x, y, r, h in ((-8, 3.2, 3.0, 7.5), (-4.4, 4.6, 3.4, 10.5), (0, 5.4, 3.8, 12.5), (4.4, 4.6, 3.4, 11), (8, 3.2, 3.0, 8)): k.rock(r, (x, y, 0), scale=(1.1, 0.95, h / r / 1.1), paint=R, sub=2, rough=0.26, sink=0.4)
    k.box((6.6, 2.4, 8.4), (0, 2.2, 0), paint=S, bevel=0.12, taper=0.92); doorway(k, 0, 0.85, 3.0, 4.4); arch(k, 0, 0.7, 4.4, 1.5, 0.7, 0.6, KEEPD, n=9); k.box((7.2, 2.8, 0.7), (0, 2.2, 8.2), paint=S, bevel=0.08)
    k.cyl(0.7, 0.7, 0.3, (0, 0.95, 7.2), rot=(90, 0, 0), n=10, paint=BRASS); k.ball(0.4, (0, 0.6, 7.2), paint=OR, sub=2)
    for s in (-1, 1):  # (a rearing centaur on a plinth)
        x = s * 5.0; k.box((2.4, 3.2, 1.2), (x, -0.4, 0), paint=KEEPD, bevel=0.06)
        k.tube([(x, 1.0, 2.4), (x, 0.2, 3.0), (x, -0.6, 3.8)], [0.75, 0.8, 0.7], S, n=8); k.tube([(x, -0.7, 3.9), (x, -0.8, 4.9), (x, -0.8, 5.8)], [0.6, 0.62, 0.7], S, n=8); k.ball(0.45, (x, -0.9, 6.7), scale=(0.9, 1, 1.2), paint=S, sub=2)
        for q in (-1, 1):
            k.tube([(x + q * 0.4, 1.0, 2.4), (x + q * 0.45, 1.3, 1.9), (x + q * 0.45, 0.9, 1.2)], [0.36, 0.24, 0.16], S, n=6); k.tube([(x + q * 0.35, -0.9, 3.6), (x + q * 0.4, -1.7, 3.9), (x + q * 0.4, -1.9, 3.1)], [0.32, 0.22, 0.15], S, n=6)
        k.tube([(x + s * 0.6, -0.8, 5.8), (x + s * 1.2, -1.1, 5.2), (x + s * 1.1, -1.6, 5.6)], [0.26, 0.2, 0.16], S, n=6); k.cyl(0.08, 0.08, 4.6, (x + s * 1.1, -1.65, 3.2), n=5, paint=KEEPD); k.cyl(0.22, 0.0, 0.8, (x + s * 1.1, -1.65, 7.8), n=4, paint=BRASS)
        k.tube([(x, 1.5, 2.6), (x, 2.2, 2.4), (x, 2.4, 1.4)], [0.24, 0.2, 0.04], S, n=5)
        for i in range(4): a = -0.5 + i * 0.35; k.cyl(0.32 - i * 0.04, 0.0, 1.9 - i * 0.25, (s * (7.6 + i * 0.6), -0.6 - (i % 2) * 0.6, 0), rot=(12, s * math.degrees(a), 0), n=5, paint=OR if s > 0 else PU)
        for i in range(3): k.tube([(s * (0.9 + i * 0.8), 0.7, 8.4), (s * (1.0 + i * 0.9), 0.5, 6.6), (s * (0.8 + i * 0.9), 0.5, 5.4 + i * 0.4)], [0.18, 0.12, 0.02], Paint('#4a3a2c', top='#6a543e', dark=0.5, blotch=0.4), n=5)
    k.export(OUT)


def dwarfkings():
    """The Valley of Kings: two dwarven kings of grey granite as tall as towers, hammers head-down before them, beards to
    their belts, either side of a paved way with braziers and a rune stone."""
    k = Kit('lm_dwarf_kings', seed=1323)
    ROCKS = Paint('#7c7a76', top='#a6a29a', dark=0.42, blotch=0.33, var='#6a6e5e', freq=0.7); ROCKD = Paint('#565450', top='#767268', dark=0.5, blotch=0.33)
    for s in (-1, 1):
        x = s * 4.8
        k.box((4.0, 3.8, 1.4), (x, 1.2, 0), paint=ROCKD, bevel=0.1); k.box((3.6, 3.4, 0.4), (x, 1.2, 1.4), paint=ROCKD, bevel=0.04)
        for q in (-1, 1): k.box((1.2, 1.7, 1.9), (x + q * 0.8, 1.0, 1.8), paint=ROCKS, bevel=0.12)
        k.box((3.1, 2.1, 3.0), (x, 1.3, 3.5), paint=ROCKS, bevel=0.2, taper=1.1); k.box((3.2, 2.2, 0.5), (x, 1.3, 4.0), paint=ROCKD)
        for q in (-1, 1): k.ball(0.95, (x + q * 1.8, 1.3, 6.2), scale=(1, 1, 0.85), paint=ROCKD, sub=2); k.tube([(x + q * 1.9, 1.2, 6.0), (x + q * 1.8, 0.2, 4.9), (x + q * 0.5, -0.5, 4.6)], [0.6, 0.55, 0.45], ROCKS, n=7)
        k.box((1.5, 1.4, 1.5), (x, 1.1, 6.5), paint=ROCKS, bevel=0.15); k.box((0.4, 0.4, 0.6), (x, 0.32, 7.0), paint=ROCKS, taper=0.7); k.box((1.6, 0.4, 0.25), (x, 0.4, 7.6), paint=ROCKS)
        for i in range(5): k.box((0.42, 0.5, 2.4 - abs(i - 2) * 0.55), (x - 0.84 + i * 0.42, 0.15, 4.5 + abs(i - 2) * 0.55), paint=ROCKD, bevel=0.05)
        k.cyl(1.0, 1.0, 0.5, (x, 1.1, 8.0), n=10, paint=ROCKD)
        for i in range(6): a = i / 6 * math.tau; k.box((0.4, 0.2, 0.8), (x + math.cos(a) * 0.9, 1.1 + math.sin(a) * 0.9, 8.3), rot=(0, 0, math.degrees(a) + 90), paint=ROCKD, taper=0.3)
        k.cyl(0.18, 0.18, 3.4, (x, -0.8, 1.9), n=7, paint=ROCKD); k.box((2.0, 1.1, 1.2), (x, -0.8, 1.2), paint=ROCKD, bevel=0.1); k.box((2.1, 1.15, 0.2), (x, -0.8, 1.7), paint=ROCKD)
        k.cyl(0.55, 0.8, 0.8, (s * 2.1, -2.8, 0), n=8, paint=IRON); k.cyl(0.5, 0.0, 1.2, (s * 2.1, -2.8, 0.7), n=6, paint=FIRE)
    for i in range(6): k.box((2.6, 1.5, 0.12), (0, -3.6 + i * 1.6, 0), paint=ROCKD, jitter=0.03)
    k.box((1.6, 0.6, 2.8), (0, 4.6, 0), paint=ROCKS, taper=0.85, bevel=0.08); k.box((0.5, 0.1, 1.2), (0, 4.28, 1.0), paint=RUNE)
    k.export(OUT)


PIECES = {'bulwark': bulwark, 'longwall': longwall, 'orchold': orchold, 'zeppelin': zeppelin, 'blackrock': blackrock, 'seafort': seafort,
          'ruinkeep': ruinkeep, 'manor': manor, 'islekeep': islekeep, 'magetown': magetown, 'monastery': monastery, 'moonbridge': moonbridge,
          'elflodge': elflodge, 'cursedtower': cursedtower, 'fallenhero': fallenhero, 'taurencamp': taurencamp, 'hidehut': hidehut,
          'watchers': watchers, 'taurenwell': taurenwell, 'thornmaw': thornmaw, 'wailingcave': wailingcave, 'earthgate': earthgate, 'dwarfkings': dwarfkings}
if __name__ == '__main__': build(PIECES)
