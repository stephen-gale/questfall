# What the walkthroughs' pieces (dg_walk*.py) are built of, over the dungeons' kit: camps, stores, workshops, sickrooms, kitchens, old bones, broken stone and
# growing things, each in the paints its dungeon gives it. A piece's front is -y; one that stands by a wall has its back to +y.
from dungeonkit import *
from dg_halls import reg, F
from dg_remade2 import blaze

C = math.cos; S = math.sin
def ring(n, off=0.0): return [(C(i / n * math.tau + off), S(i / n * math.tau + off), i) for i in range(n)]
def at(k, f, loc=(0, 0, 0), rot=0, s=1.0, tilt=0, roll=0): m = k.mark(); f(k); k.group(m, loc, (tilt, roll, rot), s)

# ---- rock ----
def spires(k, p, n=4, h=5.0, r=1.0, spread=1.3, lean=0.5):
    """Tall jagged fins, the tallest in the middle."""
    for i in range(n):
        a = i * 2.4; d = spread * (i / max(1, n - 1)) ** 0.6; q = h * (1 - 0.55 * i / n) * k.u(0.85, 1.1); x, y = C(a) * d, S(a) * d; w = r * (1 - 0.4 * i / n)
        k.tube([(x, y, -0.2), (x * 1.05 + k.u(-0.2, 0.2), y, q * 0.35), (x + lean * k.u(-0.6, 0.6), y, q * 0.72), (x + lean * k.u(-1, 1), y * 0.9, q)], [w, w * 0.78, w * 0.45, 0.03], p, n=6)
def cliff(k, p, d=None, h=4.2, w=2.5):
    """A cell's worth of cliff: slabs of it leaning together."""
    for x, y, q, r in ((-0.9, 0.3, 1.0, 1.4), (0.9, 0.1, 0.84, 1.45), (0.1, 0.9, 1.14, 1.5), (-1.5, -0.9, 0.42, 1.0), (1.4, -1.1, 0.34, 0.95), (0.1, -1.2, 0.26, 0.9)):
        k.cyl(r * w / 2.5, r * 0.5, h * q, (x, y, -0.1), rot=(k.u(-6, 6), k.u(-6, 6), k.u(0, 60)), n=6, paint=p if q > 0.5 or not d else d, rings=3, jitter=0.16)
def rounded(k, p, n=5, r=1.3, spread=1.5):
    """Boulders, worn round."""
    for i in range(n): a = i * 2.4; d = spread * (i / n) ** 0.5; q = r * (1 - 0.6 * i / n) * k.u(0.85, 1.1); k.ball(q, (C(a) * d, S(a) * d, q * 0.45), scale=(1.1, 0.95, 0.8), rot=(k.u(-20, 20), 0, k.u(0, 180)), paint=p, sub=2, jitter=q * 0.07)
def natarch(k, p, w=5.5, h=4.2, r=1.0, n=7):
    """A bridge of the living rock over the way."""
    V = [(-w / 2 * C(i / (n - 1) * math.pi), k.u(-0.25, 0.25), h * S(i / (n - 1) * math.pi) ** 0.75 - 0.2) for i in range(n)]
    k.tube(V, [r * (1.35 if i in (0, n - 1) else 1.0 - 0.32 * S(i / (n - 1) * math.pi)) * k.u(0.9, 1.12) for i in range(n)], p, n=8)
    for q in (-1, 1): k.rubble(4, 0.9, 1.5, p, (0.35, 0.7), q * w / 2, 0)
def fangs(k, p, n=6, h=1.6, r=0.35, spread=1.1):
    for i in range(n): a = i * 2.4; d = spread * (i / n) ** 0.55; q = h * (1 - 0.6 * i / n); k.cyl(r * (1 - 0.4 * i / n), 0.03, q, (C(a) * d, S(a) * d, -0.05), rot=(k.u(-5, 5), k.u(-5, 5), 0), n=8, paint=p, rings=3, jitter=0.05)
def fall(k, rock, melt, hot, w=1.6, h=4.6, pool=2.0):
    """Something pouring down a rock face into a pool: its back to the wall."""
    for x, q in ((-w * 0.95, 1.0), (w * 0.95, 0.9)): k.tube([(x, 1.0, -0.2), (x * 1.1, 1.0, h * 0.5 * q), (x * 0.9, 1.3, h * q)], [1.0, 0.8, 0.45], rock, n=7)
    k.box((w * 1.9, 0.8, h), (0, 1.5, 0), paint=rock, jitter=0.15, taper=0.85)
    k.tube([(0, 1.1, h - 0.1), (0.05, 0.75, h * 0.72), (-0.05, 0.6, h * 0.3), (0, 0.4, 0.1)], [w * 0.42, w * 0.36, w * 0.4, w * 0.55], melt, n=8, flat=(1, 0.3)); k.tube([(0.1, 0.95, h - 0.2), (0.16, 0.52, h * 0.7), (0.0, 0.36, 0.2)], [w * 0.12, w * 0.15, w * 0.1], hot, n=5, flat=(1, 0.3))
    k.disc(pool, (0, -0.7, 0.06), n=13, paint=melt); k.disc(pool * 0.5, (0.1, -0.5, 0.09), n=9, paint=hot)
    for c, s, i in ring(11): 
        if s < 0.75: k.rock(k.u(0.3, 0.55), (c * pool, -0.7 + s * pool, 0), paint=rock)
def pit(k, rock, melt, crust=None, r=2.0, lamp='#ff5a18'):
    """A pool with an uneven edge, crusted over in places."""
    k.disc(r, (0, 0, 0.05), n=12, paint=melt); k.disc(r * 0.7, (r * 0.75, r * 0.45, 0.055), n=10, paint=melt); k.disc(r * 0.55, (-r * 0.8, -r * 0.4, 0.052), n=9, paint=melt)
    for c, s, i in ring(12, 0.2): q = r * (1.05 + 0.45 * max(0, C(i / 12 * 6.28 + 0.2 - 0.55)) + 0.3 * max(0, C(i / 12 * 6.28 + 0.2 - 3.6))); k.rock(k.u(0.28, 0.6), (c * q, s * q, 0), paint=rock, scale=(1.2, 1, 0.6))
    if crust: [k.plane((k.u(0.5, 1.1), k.u(0.4, 0.8)), (k.u(-0.55, 0.55) * r, k.u(-0.5, 0.5) * r, 0.085 + i * 0.002), (0, 0, k.u(0, 90)), paint=crust, jitter=0.12) for i in range(6)]
    if lamp: k.lamp(0, 0, r * 2.6, lamp)

# ---- what's grown ----
def roots(k, p, L=6.0, h=3.0, r=0.6, n=3):
    """Great roots, arching out of the ground and back into it."""
    for i in range(n):
        y = (i - (n - 1) / 2) * 1.2; q = 1 - 0.25 * abs(i - (n - 1) / 2) * k.u(0.7, 1.3); x0 = -L / 2 * k.u(0.8, 1); x1 = L / 2 * k.u(0.75, 1)
        k.tube([(x0, y, -0.3), (x0 * 0.6, y + k.u(-0.5, 0.5), h * 0.75 * q), (0, y + k.u(-0.6, 0.6), h * q), (x1 * 0.65, y + k.u(-0.4, 0.4), h * 0.5 * q), (x1, y + k.u(-0.8, 0.8), -0.2)], [r * q, r * 0.85 * q, r * 0.75 * q, r * 0.55 * q, r * 0.2], p, n=8)
        k.tube([(x1 * 0.4, y, h * 0.65 * q), (x1 * 0.7, y - 0.9, h * 0.3), (x1 * 0.8, y - 1.3, -0.1)], [r * 0.35, r * 0.25, 0.04], p, n=6)
def caps(k, kinds, n=6, spread=1.2, h=1.6, r=0.7, stem=None, spots=None):
    for i in range(n): a = i * 2.4; d = spread * (i / n) ** 0.55; q = (1 - 0.65 * i / n) * k.u(0.85, 1.1); k.shroom(C(a) * d, S(a) * d, h * q, r * q, kinds[i % len(kinds)], stem, spots)
def reeds(k, p, n=14, r=0.9, h=1.7, tip=None):
    for i in range(n): a = i * 2.4; d = r * (i / n) ** 0.5; q = h * k.u(0.6, 1.1); x, y = C(a) * d, S(a) * d; e = (x + k.u(-0.3, 0.3), y + k.u(-0.3, 0.3), q); k.tube([(x, y, 0), e], [0.05, 0.02], p, n=3); (tip and i % 3 == 0 and k.cyl(0.07, 0.07, 0.35, (e[0], e[1], q - 0.1), n=5, paint=tip))
def nest(k, twig, eggs, r=1.1, n=5, spots=None):
    for c, s, i in ring(12): k.tube([(c * r, s * r, 0.12), (C(i * 0.52 + 0.7) * r * 1.05, S(i * 0.52 + 0.7) * r * 1.05, 0.38 + 0.1 * (i % 2))], [0.12, 0.05], twig, n=4)
    k.disc(r, (0, 0, 0.1), n=12, paint=twig); k.eggs(n, r * 0.6, eggs, s=(0.3, 0.45), spots=spots)

# ---- bones ----
def carcass(k, p, L=5.0, h=1.9, skull=1.5, horns=True, n=7):
    """The skeleton of something big, lying where it fell."""
    k.ribs(0.3, 0, L * 0.55, h, p, n, rot=90, r=0.12); k.tube([(L * 0.26, 0, h * 0.8), (L * 0.42, 0.2, h * 0.35), (L * 0.6, 0.7, 0.1)], [0.17, 0.11, 0.03], p, n=5); k.skull(-L * 0.48, -0.2, 0, skull, p, rot=-60, horns=horns)
    for x, y in ((-0.9, -1.3), (1.2, -1.2), (0.8, 1.2)): k.bone(x, y, 1.4, 0.1, p=p)
def corpse(k, cloth, skin, x=0, y=0, rot=0, s=1.0, boots=None):
    m = k.mark(); k.box((0.5, 0.75, 0.26), (0, 0, 0.02), paint=cloth, bevel=0.06); k.ball(0.17, (0, 0.55, 0.16), paint=skin, sub=2)
    for q in (-1, 1): k.tube([(q * 0.15, -0.35, 0.13), (q * 0.22, -0.8, 0.12), (q * 0.3 + 0.1, -1.15, 0.1)], [0.12, 0.1, 0.08], cloth, n=5); k.box((0.15, 0.28, 0.17), (q * 0.3 + 0.1, -1.25, 0), paint=boots or WOOD_D); k.tube([(q * 0.26, 0.28, 0.16), (q * 0.5, 0.05 + q * 0.2, 0.1), (q * 0.62, -0.2 + q * 0.4, 0.08)], [0.09, 0.08, 0.06], skin, n=5)
    k.group(m, (x, y, 0), (0, 0, rot), s)
def remains(k, p=BONE, x=0, y=0, rot=0, s=1.0):
    """A skeleton laid out on its back."""
    m = k.mark(); k.skull(0, 0.7, 0, 0.7, p); k.tube([(0, 0.5, 0.1), (0, -0.2, 0.1)], 0.05, p, n=4); [k.tube([(-0.24, 0.35 - i * 0.14, 0.05), (0, 0.38 - i * 0.14, 0.2), (0.24, 0.35 - i * 0.14, 0.05)], 0.03, p, n=3) for i in range(4)]
    for q in (-1, 1): k.bone(q * 0.42, 0.12, 0.7, 0.04, 0.05, 90 - q * 18, p); k.bone(q * 0.17, -0.62, 0.75, 0.05, 0.05, 90 + q * 8, p); k.bone(q * 0.22, -1.25, 0.65, 0.045, 0.05, 90, p)
    k.group(m, (x, y, 0), (0, 0, rot), s)

# ---- camps ----
def campfire(k, x=0, y=0, s=1.0, stone=None, fire=FIRE, fire2=FIRE2, lamp='#ff9038', reach=7, pot=None):
    m = k.mark(); [k.rock(0.24, (c * 0.75, d * 0.75, 0), paint=stone or P('#4a443e', top='#7a7268')) for c, d, i in ring(9)]; k.disc(0.62, (0, 0, 0.03), n=9, paint=BLACK)
    for c, d, i in ring(5): k.tube([(c * 0.55, d * 0.55, 0.06), (-c * 0.08, -d * 0.08, 0.5)], 0.075, WOOD_D, n=5)
    blaze(k, 0, 0, 0.1, 0.38, 0.95, fire, fire2, n=7)
    if pot:
        for c, d, i in ring(3): k.tube([(c * 0.9, d * 0.9, 0), (0, 0, 1.9)], 0.05, WOOD, n=4)
        k.chain((0, 0, 1.8), (0, 0, 1.3), r=0.04, n=3); k.cyl(0.24, 0.36, 0.35, (0, 0, 0.92), n=9, paint=IRON); k.disc(0.3, (0, 0, 1.25), n=9, paint=pot)
    k.group(m, (x, y, 0), (0, 0, 0), s)
    if reach: k.lamp(x, y, reach, lamp)
def spit(k, wood, meat=MEAT):
    """A beast on a spit over the coals."""
    campfire(k); 
    for q in (-1, 1): k.box((0.12, 0.12, 1.35), (q * 1.3, 0, 0), paint=wood); k.tube([(q * 1.3, -0.2, 1.55), (q * 1.3, 0, 1.3), (q * 1.3, 0.2, 1.55)], 0.05, wood, n=4)
    k.tube([(-1.6, 0, 1.4), (1.6, 0, 1.4)], 0.05, IRON, n=5); k.tube([(-0.7, 0, 1.4), (-0.4, 0, 1.4), (0.4, 0, 1.42), (0.75, 0, 1.4)], [0.12, 0.34, 0.36, 0.1], meat, n=8); [k.tube([(x, 0, 1.4), (x * 1.25, y, 1.05)], [0.1, 0.05], meat, n=5) for x in (-0.4, 0.45) for y in (-0.3, 0.3)]
def hide(k, wood, skin, w=2.0, h=1.9):
    """A skin stretched on a frame to dry."""
    for q in (-1, 1): k.tube([(q * w / 2, 0, 0), (q * w / 2 * 0.95, 0.12, h)], 0.07, wood, n=5)
    for z in (0.3, h - 0.1): k.tube([(-w * 0.58, 0.05, z), (w * 0.58, 0.05, z)], 0.06, wood, n=5)
    k.sheet([(-0.7 * w / 2, -0.02, h - 0.3), (0, 0.03, h - 0.2), (0.7 * w / 2, -0.02, h - 0.3), (0.5 * w / 2, 0.06, h * 0.55), (0.75 * w / 2, 0, 0.45), (0, 0.05, 0.55), (-0.75 * w / 2, 0, 0.45), (-0.5 * w / 2, 0.06, h * 0.55)], [(0, 1, 2, 3), (0, 3, 5, 7), (3, 4, 5), (7, 5, 6)], skin)
    k.sheet([(-0.7 * w / 2, -0.03, h - 0.3), (0, 0.02, h - 0.2), (0.7 * w / 2, -0.03, h - 0.3), (0.5 * w / 2, 0.05, h * 0.55), (0.75 * w / 2, -0.01, 0.45), (0, 0.04, 0.55), (-0.75 * w / 2, -0.01, 0.45), (-0.5 * w / 2, 0.05, h * 0.55)], [(3, 2, 1, 0), (7, 5, 3, 0), (5, 4, 3), (6, 5, 7)], skin)
    for x, z in ((-0.35, h - 0.3), (0.35, h - 0.3), (0.37, 0.45), (-0.37, 0.45)): k.tube([(x * w, -0.02, z), (x * w * 1.45, 0.04, z + (0.18 if z > 1 else -0.12))], 0.025, ROPE, n=3)
def drum(k, wood, skin, trim, r=0.75, h=1.1):
    k.cyl(r * 0.85, r, h * 0.5, (0, 0, 0.15), n=12, paint=wood); k.cyl(r, r * 0.92, h * 0.5, (0, 0, 0.15 + h * 0.5), n=12, paint=wood); k.cyl(r * 0.98, r * 0.98, 0.1, (0, 0, h + 0.1), n=12, paint=trim); k.disc(r * 0.9, (0, 0, h + 0.21), n=12, paint=skin); k.cyl(r * 0.95, r * 0.95, 0.14, (0, 0, 0.1), n=12, paint=trim)
    for c, s, i in ring(8): k.tube([(c * r * 0.92, s * r * 0.92, 0.25), (C(i * 0.785 + 0.39) * r, S(i * 0.785 + 0.39) * r, h * 0.62), (c * r * 0.97, s * r * 0.97, h + 0.1)], 0.03, ROPE, n=3)
    for q in (-1, 1): k.tube([(q * 0.2, -0.3, h + 0.25), (q * 0.6, 0.35, h + 0.32)], [0.04, 0.08], WOOD_L, n=5)
def gong(k, wood, metal, s=1.0):
    m = k.mark()
    for q in (-1, 1): k.box((0.24, 0.24, 2.9), (q * 1.35, 0, 0), paint=wood, taper=0.85); k.box((0.4, 1.2, 0.2), (q * 1.35, 0, 0), paint=wood)
    k.box((3.4, 0.3, 0.26), (0, 0, 2.75), paint=wood); [k.chain((q * 0.55, 0, 2.75), (q * 0.55, 0, 2.2), r=0.04, n=3) for q in (-1, 1)]; k.cyl(1.0, 1.0, 0.1, (0, 0.05, 1.45), rot=(90, 0, 0), n=20, paint=metal); k.cyl(1.05, 1.05, 0.06, (0, 0.03, 1.45), rot=(90, 0, 0), n=20, paint=tone(metal, 0.7)); k.cyl(0.32, 0.2, 0.12, (0, -0.04, 1.45), rot=(90, 0, 0), n=12, paint=tone(metal, 1.25)); k.group(m, (0, 0, 0), (0, 0, 0), s)
def bedroll(k, cloth, x=0, y=0, rot=0): m = k.mark(); k.box((0.9, 2.0, 0.12), paint=cloth, bevel=0.04); k.cyl(0.2, 0.2, 0.9, (-0.45, 0.85, 0.22), rot=(0, 90, 0), n=8, paint=tone(cloth, 1.3)); k.box((0.92, 0.5, 0.05), (0, 0.2, 0.12), paint=tone(cloth, 0.7)); k.group(m, (x, y, 0), (0, 0, rot))
def spikes(k, wood, w=3.4, n=7, h=1.7):
    """Sharpened stakes, lashed to a rail."""
    for i in range(n): x = -w / 2 + w * i / (n - 1); k.tube([(x, 0.45, 0), (x + k.u(-0.06, 0.06), -0.45, h * k.u(0.85, 1.08))], [0.13, 0.02], wood, n=5)
    k.tube([(-w / 2 - 0.2, 0.1, h * 0.42), (w / 2 + 0.2, 0.1, h * 0.42)], 0.09, tone(wood, 0.75), n=5); [k.cyl(0.14, 0.14, 0.14, (x, 0.08, h * 0.36), n=6, paint=ROPE) for x in (-w / 3, 0, w / 3)]
def fence(k, wood, w=3.8, n=5, h=1.2, broken=False):
    for i in range(n): x = -w / 2 + w * i / (n - 1); k.box((0.14, 0.14, h * k.u(0.85, 1.1)), (x, 0, 0), rot=(k.u(-5, 5), k.u(-5, 5), 0), paint=wood)
    for z in (0.35, 0.85): k.box((w * (0.62 if broken and z > 0.5 else 1.04), 0.08, 0.13), (-w * 0.2 if broken and z > 0.5 else 0, -0.1, z * h), rot=(0, k.u(-3, 3), 0), paint=tone(wood, 1.15))

# ---- stores and work ----
def sacks(k, cloth, n=5, x=0, y=0):
    for i in range(n): a = i * 2.2; d = 0.55 if i < n - 1 or n < 4 else 0; z = 0.0 if i < n - 1 or n < 4 else 0.5; k.ball(0.42, (x + C(a) * d, y + S(a) * d, z + 0.32), scale=(1.05, 0.85, 0.82), rot=(0, 0, k.u(0, 90)), paint=cloth, sub=2, jitter=0.03); k.cyl(0.08, 0.16, 0.16, (x + C(a) * d, y + S(a) * d, z + 0.62), n=6, paint=tone(cloth, 1.2))
def coils(k, x=0, y=0, r=0.45): [k.tube([(x + c * r, y + s * r, 0.08 + z * 0.13) for c, s, i in ring(10)] + [(x + r, y, 0.08 + z * 0.13)], 0.075, ROPE, n=5) for z in range(3)]
def planks(k, wood, L=3.2, n=9, x=0, y=0, rot=0):
    m = k.mark(); [k.box((0.2, 1.2, 0.18), (q * L * 0.33, 0, 0), paint=WOOD_D) for q in (-1, 1)]
    for i in range(n): r = i // 4; k.box((L * k.u(0.9, 1.0), 0.28, 0.1), (k.u(-0.1, 0.1), -0.45 + (i % 4) * 0.3, 0.18 + r * 0.11), rot=(0, 0, k.u(-2, 2)), paint=wood if i % 2 else tone(wood, 1.15))
    k.group(m, (x, y, 0), (0, 0, rot))
def logs(k, bark, cut, L=3.4, r=0.42, rows=3):
    z = r
    for j in range(rows):
        for i in range(rows - j): y = (i - (rows - j - 1) / 2) * r * 2.02; k.cyl(r, r * 0.95, L, (-L / 2, y, z), rot=(0, 90, 0), n=9, paint=bark, jitter=0.03); [k.cyl(r * 0.85, r * 0.85, 0.04, (q * L / 2 - (0.02 if q > 0 else 0.03), y, z), rot=(0, 90, 0), n=9, paint=cut) for q in (-1, 1)]
        z += r * 1.75
    for q in (-1, 1): k.box((0.2, 0.2, 1.1), (q * L * 0.3, rows * r * 1.05, 0), paint=WOOD_D); k.box((0.2, 0.2, 1.1), (q * L * 0.3, -rows * r * 1.05, 0), paint=WOOD_D)
def balls(k, p=IRON, r=0.24, n=3):
    z = r
    for lay in range(n):
        q = n - lay
        for i in range(q):
            for j in range(q): k.ball(r, ((i - (q - 1) / 2) * r * 2, (j - (q - 1) / 2) * r * 2, z), paint=p, sub=2)
        z += r * 1.45
    k.box((n * r * 2 + 0.2, n * r * 2 + 0.2, 0.08), paint=WOOD_D)
def wvat(k, wood, band, brew=None, r=1.35, h=3.0, tap=True, ladder=True):
    """A great staved vat, hooped with iron."""
    k.cyl(r * 1.06, r, h, (0, 0, 0.3), n=16, paint=wood, rings=2); [k.box((0.3, r * 2.0, 0.32), (x, 0, 0), paint=WOOD_D) for x in (-r * 0.6, 0, r * 0.6)]
    for z in (0.5, h * 0.55, h + 0.1): k.cyl(r * 1.09, r * 1.09, 0.16, (0, 0, z), n=16, paint=band)
    for c, s, i in ring(16): k.tube([(c * r * 1.045, s * r * 1.045, 0.35), (c * r * 1.0, s * r * 1.0, h + 0.28)], 0.03, tone(wood, 0.65), n=3)
    if brew: k.disc(r * 0.88, (0, 0, h + 0.31), n=14, paint=brew)
    else: k.cyl(r * 0.96, r * 0.8, 0.2, (0, 0, h + 0.28), n=16, paint=tone(wood, 1.15)); k.cyl(0.3, 0.3, 0.14, (0.3, 0.1, h + 0.45), n=8, paint=band)
    if tap: k.tube([(0.2, -r, 0.9), (0.2, -r - 0.4, 0.9), (0.2, -r - 0.45, 0.65)], 0.09, BRASS, n=6); k.box((0.34, 0.08, 0.08), (0.2, -r - 0.25, 1.0), paint=BRASS); k.cyl(0.28, 0.34, 0.42, (0.2, -r - 0.5, 0), n=8, paint=WOOD)
    if ladder: ladder_(k, r + 0.25, -0.4, h + 0.4, WOOD_L, 90, 8)
def ladder_(k, x, y, h, p=WOOD, rot=0, lean=8):
    m = k.mark(); [k.box((0.09, 0.09, h), (q * 0.28, 0, 0), paint=p) for q in (-1, 1)]; [k.box((0.56, 0.07, 0.07), (0, 0, 0.3 + i * 0.4), paint=p) for i in range(int((h - 0.3) / 0.4))]; k.group(m, (0, 0, 0), (-lean, 0, 0)); k.group(m, (x, y, 0), (0, 0, rot))
def wheelbarrow(k, wood, load=None):
    k.box((0.9, 1.2, 0.12), (0, 0, 0.45), paint=wood); [k.box((0.08, 1.2, 0.4), (q * 0.45, 0, 0.5), rot=(0, q * 14, 0), paint=wood) for q in (-1, 1)]; k.box((0.9, 0.08, 0.4), (0, 0.6, 0.5), rot=(-14, 0, 0), paint=wood); [k.tube([(q * 0.36, 0.9, 0.35), (q * 0.4, -1.4, 0.62)], 0.05, WOOD_D, n=5) for q in (-1, 1)]; k.cyl(0.36, 0.36, 0.12, (-0.06, 1.0, 0.36), rot=(0, 90, 0), n=12, paint=IRON); [k.box((0.08, 0.08, 0.45), (q * 0.36, -0.5, 0), paint=WOOD_D) for q in (-1, 1)]
    if load: [k.rock(0.26, (k.u(-0.3, 0.3), k.u(-0.4, 0.4), 0.55), paint=load) for _ in range(7)]
def tools(k, wood=WOOD_L, metal=STEEL):
    """Picks, a shovel and a hammer leant on a keg."""
    k.barrel(0, 0); 
    for i, (x, r) in enumerate(((-0.5, 14), (0.1, -3), (0.6, -16))):
        m = k.mark(); k.tube([(0, 0, 0), (0, 0, 1.5)], 0.045, wood, n=5)
        if i == 0: k.tube([(-0.5, 0, 1.3), (0, 0, 1.48), (0.5, 0, 1.3)], [0.02, 0.09, 0.02], metal, n=5)
        elif i == 1: k.box((0.32, 0.06, 0.42), (0, 0, 1.4), paint=metal, taper=0.7)
        else: k.box((0.5, 0.24, 0.24), (0, 0, 1.4), paint=metal)
        k.group(m, (x, -0.55, 0), (-12, r, 0))
def lampost(k, wood, h=2.7, fire=FIRE2, col='#ffb860'): k.box((0.2, 0.2, h), paint=wood, taper=0.85); k.box((0.45, 0.45, 0.2), paint=tone(wood, 0.7)); k.box((0.95, 0.12, 0.12), (0.35, 0, h - 0.2), paint=wood); k.tube([(0.1, 0, h - 0.7), (0.5, 0, h - 0.2)], 0.05, wood, n=4); k.lantern(0.7, 0, h - 0.75, fire=fire, lamp=0); k.lamp(0.6, -0.2, 6, col)
def spill(k, wood, cloth, n=3):
    """A cart's load gone over: broken boxes, a barrel on its side."""
    k.crate(-0.8, 0.2, 0.9, wood, 25); k.barrel(0.7, -0.3, side=True, rot=60); m = k.mark(); k.crate(0, 0, 0.8, wood); k.group(m, (0.5, 0.9, 0.12), (0, 24, 40)); sacks(k, cloth, 2, -0.6, -0.9); [k.box((0.7, 0.14, 0.06), (k.u(-1.4, 1.4), k.u(-1.4, 1.4), 0.02 + i * 0.01), rot=(0, 0, k.u(0, 180)), paint=wood) for i in range(5)]
def scaffold(k, wood, w=3.2, h=3.4, d=1.6):
    for a in (-1, 1):
        for b in (-1, 1): k.box((0.18, 0.18, h + 0.5), (a * w / 2, b * d / 2, 0), paint=wood)
        k.box((0.12, d, 0.12), (a * w / 2, 0, h * 0.5), paint=wood)
    for z in (h * 0.5, h): [k.box((w + 0.3, d / 4 - 0.04, 0.08), (0, -d / 2 + d * (i + 0.5) / 4, z), paint=wood if i % 2 else tone(wood, 1.15)) for i in range(4)]
    for b in (-1, 1): k.tube([(-w / 2, b * d / 2, 0.2), (w / 2, b * d / 2, h * 0.5)], 0.05, tone(wood, 0.8), n=4); k.tube([(w / 2, b * d / 2, h * 0.5), (-w / 2, b * d / 2, h)], 0.05, tone(wood, 0.8), n=4)
    ladder_(k, w * 0.2, -d / 2 - 0.35, h + 0.3, tone(wood, 1.2)); k.barrel(-w * 0.25, 0, s=0.8, z=h + 0.08)

# ---- rooms ----
def hearth(k, stone, dark, fire=FIRE, w=3.4, h=3.2, pot=None):
    """A great fireplace, its back to the wall."""
    for q in (-1, 1): k.box((0.7, 1.1, 2.0), (q * (w / 2 - 0.35), 0.1, 0), paint=stone); k.box((0.85, 1.25, 0.25), (q * (w / 2 - 0.35), 0.1, 0), paint=dark); k.box((0.85, 1.25, 0.2), (q * (w / 2 - 0.35), 0.1, 1.8), paint=dark)
    k.box((w, 0.4, h), (0, 0.5, 0), paint=stone); k.box((w - 1.3, 0.1, 1.9), (0, 0.27, 0.05), paint=BLACK); k.box((w + 0.3, 1.35, 0.35), (0, 0.05, 2.0), paint=dark); k.box((w * 0.82, 0.95, h - 2.3), (0, 0.25, 2.35), paint=stone, taper=0.75); k.box((w - 1.2, 0.8, 0.1), (0, -0.05, 0), paint=dark)
    [k.cyl(0.11, 0.1, 1.3, (-0.65, -0.1 + i * 0.2, 0.22 + (i % 2) * 0.16), rot=(0, 90, k.u(-8, 8)), n=6, paint=WOOD_D) for i in range(3)]; blaze(k, 0, 0.0, 0.28, 0.45, 1.1, fire, FIRE2, n=8); k.lamp(0, -0.6, 8, '#ff9a40')
    if pot: k.chain((0, -0.1, 1.95), (0, -0.1, 1.55), r=0.04, n=3); k.cyl(0.26, 0.4, 0.4, (0, -0.1, 1.15), n=9, paint=IRON); k.disc(0.33, (0, -0.1, 1.53), n=9, paint=pot)
def longtable(k, wood, w=5.4, cloth=None, mug=BRASS, fire=FIRE2, seats='bench', full=True):
    k.table(-w / 4, 0, w / 2, 1.4, wood); k.table(w / 4, 0, w / 2, 1.4, wood)
    if cloth: k.box((w * 0.98, 0.55, 0.03), (0, 0, 0.86), paint=cloth); [k.box((0.03, 0.55, 0.4), (q * w * 0.49, 0, 0.48), paint=cloth) for q in (-1, 1)]
    if seats == 'bench': [k.bench(x, y, w * 0.42, wood) for x in (-w / 4, w / 4) for y in (-1.15, 1.15)]
    else: [k.chair(x, y, wood, 0 if y > 0 else 180) for x in (-w * 0.36, -w * 0.12, w * 0.12, w * 0.36) for y in (-1.15, 1.15)]
    if full:
        for i in range(int(w * 1.6)): x = -w * 0.44 + i * 0.62; s = 1 if i % 2 else -1; k.cyl(0.17, 0.19, 0.04, (x, s * 0.42, 0.87), n=8, paint=mug); k.cyl(0.07, 0.09, 0.18, (x + 0.26, s * 0.38, 0.87), n=6, paint=mug)
        k.ball(0.24, (-w * 0.2, 0, 1.0), scale=(1.5, 1, 0.8), paint=MEAT); k.ball(0.2, (w * 0.28, 0, 0.98), scale=(1.6, 0.9, 0.7), paint=P('#a8783a', top='#d0a058')); 
        for x in (-w * 0.38, w * 0.08): k.candles(x, 0, 0.12, z=0.86, n=3, lamp=False, fire=fire)
def larder(k, wood):
    """Kitchen shelves: loaves, cheeses, jars, a ham hung at the side."""
    k.shelf(0, 0.2, 2.6, 2.6, wood, rows=4, books=False)
    for r in range(4):
        for i in range(5):
            x = -1.0 + i * 0.5; z = 0.18 + r * 0.625; t = (i * 3 + r * 5) % 4
            if t == 0: k.ball(0.17, (x, 0.15, z + 0.12), scale=(1.4, 0.9, 0.8), paint=P('#9a6a30', top='#c8944a'))
            elif t == 1: k.cyl(0.16, 0.17, 0.2, (x, 0.15, z), n=9, paint=P('#c8a040', top='#e4c468'))
            elif t == 2: k.cyl(0.11, 0.13, 0.28, (x, 0.15, z), n=7, paint=P('#6a4432', top='#94644a')); k.cyl(0.08, 0.06, 0.06, (x, 0.15, z + 0.28), n=6, paint=WOOD_L)
            else: k.ball(0.12, (x - 0.08, 0.15, z + 0.1), paint=P('#7a2a20', top='#b04838')); k.ball(0.12, (x + 0.12, 0.12, z + 0.1), paint=P('#5a7a2a', top='#8aa848'))
    [(k.tube([(x, -0.2, 2.7), (x, -0.2, 2.3)], 0.02, ROPE, n=3), k.ball(0.2, (x, -0.2, 2.05), scale=(0.8, 0.8, 1.4), paint=MEAT)) for x in (-0.8, 0.7)]
def block(k, wood):
    """A butcher's block, the cleaver in it."""
    k.cyl(0.62, 0.55, 0.8, n=10, paint=wood); k.disc(0.5, (0, 0, 0.81), n=10, paint=P('#8a4a34', top='#a86a4a', blotch=0.6, freq=4)); k.box((0.42, 0.04, 0.28), (0.12, 0, 0.86), rot=(0, -18, 0), paint=STEEL); k.tube([(-0.08, 0, 1.0), (-0.38, 0, 1.16)], 0.04, WOOD_D, n=5); k.ball(0.22, (0.1, 0.28, 0.92), scale=(1.4, 1, 0.6), paint=MEAT); k.cyl(0.3, 0.36, 0.4, (0.95, -0.2, 0), n=9, paint=wood); k.bone(-0.8, -0.4, 0.7); k.bone(-0.9, 0.1, 0.6)
def fourposter(k, wood, cloth, sheet=PAPER):
    k.box((2.2, 2.7, 0.35), (0, 0, 0.2), paint=wood); k.box((2.0, 2.4, 0.28), (0, 0, 0.5), paint=sheet, bevel=0.08); k.box((2.06, 1.6, 0.12), (0, -0.4, 0.72), paint=cloth); [k.box((0.8, 0.45, 0.2), (q * 0.45, 0.9, 0.74), paint=sheet, bevel=0.07) for q in (-1, 1)]; k.box((2.2, 0.14, 1.5), (0, 1.35, 0), paint=wood)
    for a in (-1, 1):
        for b in (-1, 1): k.box((0.17, 0.17, 2.7), (a * 1.08, b * 1.33, 0), paint=wood); k.ball(0.13, (a * 1.08, b * 1.33, 2.78), paint=GOLD)
        k.box((0.1, 2.7, 0.14), (a * 1.08, 0, 2.55), paint=wood); k.box((0.06, 0.55, 2.0), (a * 1.1, 1.0, 0.55), paint=cloth, jitter=0.03)
    [k.box((2.2, 0.1, 0.14), (0, b * 1.33, 2.55), paint=wood) for b in (-1, 1)]; k.box((2.25, 0.06, 0.4), (0, -1.36, 2.2), paint=cloth)
def wardrobe(k, wood, trim=BRASS):
    k.box((1.9, 0.85, 2.6), (0, 0.1, 0.12), paint=wood); k.box((2.1, 1.0, 0.16), paint=tone(wood, 0.7)); k.box((2.15, 1.05, 0.2), (0, 0.08, 2.7), paint=tone(wood, 1.2)); k.box((0.05, 0.06, 2.3), (0, -0.34, 0.25), paint=BLACK)
    for q in (-1, 1): k.box((0.62, 0.05, 0.95), (q * 0.48, -0.34, 0.35), paint=tone(wood, 1.2)); k.box((0.62, 0.05, 0.95), (q * 0.48, -0.34, 1.5), paint=tone(wood, 1.2)); k.ball(0.06, (q * 0.13, -0.38, 1.38), paint=trim)
def painting(k, wood, frame, a, b, w=1.7, h=1.3):
    """A picture on an easel of boards, as hung on the wall behind."""
    k.box((w + 0.3, 0.12, h + 0.3), (0, 0.55, 1.35), paint=frame); k.box((w, 0.14, h), (0, 0.53, 1.5), paint=a); k.box((w * 0.9, 0.15, h * 0.35), (0, 0.52, 1.55), paint=b); k.ball(0.22, (w * 0.12, 0.47, 1.5 + h * 0.55), scale=(1, 0.3, 1.3), paint=tone(b, 1.5)); k.box((1.5, 0.5, 0.85), (0, 0.4, 0), paint=wood); k.box((1.62, 0.6, 0.08), (0, 0.4, 0.85), paint=tone(wood, 1.2)); k.candles(-0.5, 0.35, 0.1, z=0.92, n=1, lamp=False); k.urn(0.5, 0.35, 0.4, BRASS, z=0.92)
def cobweb(k, post, w=3.0, h=2.8):
    """Webs strung across a corner, thick with dust."""
    for q in (-1, 1): k.box((0.18, 0.18, h * (1 if q < 0 else 0.7)), (q * w / 2, 0.5, 0), paint=post, taper=0.8)
    A = [(-w / 2, 0.45, h), (w / 2, 0.45, h * 0.68), (w * 0.35, -0.4, 0.05), (-w * 0.3, -0.6, 0.05)]; o = Vector((-0.1, 0.2, h * 0.5)); [k.tube([a, tuple(o)], 0.02, WEB, n=3) for a in A]
    for f in (0.3, 0.55, 0.8): q = [Vector(a).lerp(o, 1 - f) for a in A]; [k.tube([tuple(q[i]), tuple((q[i] + q[(i + 1) % 4]) / 2 * 0.94 + o * 0.06), tuple(q[(i + 1) % 4])], 0.018, WEB, n=3) for i in range(4)]
def bookheap(k, n=16, x=0, y=0, r=0.9, candle=True):
    for i in range(n): a = i * 2.4; d = r * (i / n) ** 0.6; z = 0.14 * (i % 3) * (1 - d / r); k.box((k.u(0.4, 0.6), k.u(0.3, 0.42), 0.13), (x + C(a) * d, y + S(a) * d, z), rot=(k.u(-6, 6), k.u(-6, 6), k.u(0, 180)), paint=P(k.r.choice(BOOKS), dark=0.75, blotch=0.4, freq=6, refine=False))
    for i in range(5): k.box((0.46, 0.34, 0.14), (x + r * 0.8, y + r * 0.5, i * 0.14), rot=(0, 0, k.u(-20, 20)), paint=P(BOOKS[i], dark=0.75, blotch=0.4, freq=6, refine=False))
    if candle: k.candles(x + r * 0.8, y + r * 0.5, 0.05, z=0.7, n=1, lamp=False)
def alchemy(k, wood, brews, w=3.0):
    """A workbench of flasks, a burner, a coil of glass."""
    k.table(0, 0.1, w, 1.2, wood); GL = P('#6a8a88', top='#a8c8c4', smooth=True)
    for i in range(7): x = -w * 0.42 + i * w * 0.14; b = brews[i % len(brews)]; y = 0.25 if i % 2 else -0.15; k.ball(0.15, (x, y, 1.0), paint=b, sub=2) if i % 3 else k.cyl(0.13, 0.08, 0.36, (x, y, 0.86), n=7, paint=b); k.cyl(0.05, 0.05, 0.18, (x, y, 1.12), n=5, paint=GL)
    k.tube([(-w * 0.2, 0.3, 1.3), (-w * 0.1, 0.35, 1.65), (w * 0.05, 0.35, 1.5), (w * 0.12, 0.35, 1.7), (w * 0.24, 0.3, 1.25)], 0.045, GL, n=5); k.candles(w * 0.42, 0.3, 0.05, z=0.86, n=1, lamp=False); k.box((0.5, 0.4, 0.05), (0.2, -0.3, 0.87), rot=(0, 0, 12), paint=PAPER); k.lamp(0, -0.3, 5, '#a8e0a0')
def stall(k, wood, straw=STRAW):
    """A horse's stall: boarded sides, hay in the rack, a trough."""
    for q in (-1, 1): [k.box((0.1, 2.6, 0.3), (q * 1.5, 0, 0.1 + i * 0.36), paint=wood if i % 2 else tone(wood, 1.15)) for i in range(4)]; k.box((0.22, 0.22, 2.4), (q * 1.5, -1.3, 0), paint=wood); k.box((0.22, 0.22, 2.8), (q * 1.5, 1.2, 0), paint=wood)
    k.box((3.2, 0.2, 0.2), (0, 1.2, 2.6), paint=wood); k.ball(1.0, (0, 0.2, 0.05), scale=(1.2, 1.0, 0.22), paint=straw, sub=2, jitter=0.1); k.box((2.2, 0.5, 0.45), (0, 1.0, 0.35), paint=tone(wood, 0.8)); k.ball(0.5, (0, 1.0, 0.8), scale=(1.8, 0.5, 0.45), paint=straw, sub=2, jitter=0.08)
def manger(k, wood, water): k.box((2.4, 0.8, 0.5), (0, 0, 0.2), paint=wood); k.box((2.1, 0.55, 0.06), (0, 0, 0.66), paint=water); [k.box((0.16, 0.95, 0.3), (q * 0.9, 0, 0), paint=tone(wood, 0.75)) for q in (-1, 1)]; k.cyl(0.24, 0.3, 0.42, (1.6, -0.4, 0), n=9, paint=WOOD)
def shackles(k, stone, dark):
    """Irons on the wall, and who was left in them."""
    k.box((3.0, 0.25, 2.8), (0, 0.6, 0), paint=stone); k.box((3.2, 0.35, 0.3), (0, 0.6, 2.7), paint=dark)
    for x in (-0.9, 0.9): [(k.cyl(0.12, 0.12, 0.1, (x + q * 0.35, 0.45, 2.1), rot=(90, 0, 0), n=8, paint=IRON), k.chain((x + q * 0.35, 0.36, 2.1), (x + q * 0.42, 0.3, 1.5), r=0.05, n=4)) for q in (-1, 1)]
    m = k.mark(); remains(k); k.group(m, (-0.9, -0.1, 0.1), (38, 0, 0), 0.95); k.cyl(0.2, 0.26, 0.34, (1.0, -0.2, 0), n=8, paint=WOOD_D); k.disc(0.7, (0.2, -0.4, 0.03), n=9, paint=P('#3a1614', top='#5a221e', blotch=0.4))
def gate(k, stone, dark, metal=IRON, w=2.6, h=3.3, inside=BLACK, plank=None):
    """A great door in its arch of stone, let into the wall."""
    k.box((w + 1.5, 0.6, h + 0.5), (0, 0.55, 0), paint=stone); k.arch(0, 0.25, w + 0.5, h + 0.2, stone, dark, t=0.5)
    if plank: k.box((w, 0.2, h - w / 2), (0, 0.18, 0), paint=plank); k.cyl(w / 2, w / 2, 0.2, (0, 0.28, h - w / 2), rot=(90, 0, 0), n=18, paint=plank); [k.box((0.05, 0.05, h - 0.7), (-w / 2 + w * i / 6, 0.07, 0.05), paint=tone(plank, 0.6)) for i in range(1, 6)]; [k.box((w * 0.94, 0.06, 0.2), (0, 0.06, z), paint=metal) for z in (0.4, h * 0.36, h * 0.64)]; [k.ball(0.055, (-w * 0.42 + i * w * 0.14, 0.02, z + 0.1), paint=tone(metal, 1.5)) for i in range(7) for z in (0.4, h * 0.36, h * 0.64)]; k.cyl(0.16, 0.16, 0.05, (w * 0.3, 0.03, h * 0.5), rot=(90, 0, 0), n=10, paint=metal)
    else: k.box((w, 0.1, h - w / 2), (0, 0.22, 0), paint=inside); k.cyl(w / 2, w / 2, 0.1, (0, 0.27, h - w / 2), rot=(90, 0, 0), n=18, paint=inside); [k.cyl(0.055, 0.055, h * (0.98 if abs(i) < 2 else 0.86), (i * w / 7.5, 0.08, 0.02), n=5, paint=metal) for i in range(-3, 4)]; [k.box((w * 0.96, 0.09, 0.1), (0, 0.08, z), paint=metal) for z in (0.5, h * 0.55)]
def armchair(k, wood, cloth): k.box((1.1, 1.0, 0.5), (0, 0, 0.1), paint=cloth, bevel=0.08); k.box((1.1, 0.3, 1.5), (0, 0.45, 0.1), paint=cloth, bevel=0.1); [k.box((0.24, 1.0, 0.8), (q * 0.55, 0, 0.1), paint=tone(cloth, 1.15), bevel=0.08) for q in (-1, 1)]; [k.box((0.12, 0.12, 0.12), (a * 0.5, b * 0.42, 0), paint=wood) for a in (-1, 1) for b in (-1, 1)]
def candelabra(k, metal, h=1.9, fire=FIRE2, col='#ffb860'):
    k.cyl(0.4, 0.15, 0.2, n=8, paint=metal); k.cyl(0.07, 0.06, h, n=6, paint=metal); k.ball(0.13, (0, 0, h * 0.5), paint=metal)
    for q, z in ((-0.6, h * 0.86), (-0.3, h * 0.97), (0, h * 1.05), (0.3, h * 0.97), (0.6, h * 0.86)):
        if q: k.tube([(0, 0, h * 0.72), (q * 0.8, 0, h * 0.7), (q, 0, z)], 0.04, metal, n=4)
        k.cyl(0.05, 0.11, 0.07, (q, 0, z), n=6, paint=metal); k.cyl(0.055, 0.05, 0.25, (q, 0, z + 0.06), n=5, paint=WAX); k.flame(q, 0, z + 0.3, 0.09, fire)
    k.lamp(0, 0, 6, col)
def gibbet(k, wood, metal=IRON, h=4.0):
    """A cage hung from a post, and what's left of who was in it."""
    k.box((0.3, 0.3, h), (0.9, 0.4, 0), paint=wood); k.box((1.1, 1.1, 0.25), (0.9, 0.4, 0), paint=tone(wood, 0.7)); k.box((2.0, 0.22, 0.24), (0.1, 0.4, h - 0.25), paint=wood); k.tube([(0.8, 0.4, h - 1.0), (0.1, 0.4, h - 0.2)], 0.08, wood, n=5); k.chain((-0.6, 0.4, h - 0.2), (-0.6, 0.4, h - 0.9), r=0.05, n=4)
    z0 = h - 2.6
    for c, s, i in ring(8): k.tube([(-0.6 + c * 0.4, 0.4 + s * 0.4, z0), (-0.6 + c * 0.45, 0.4 + s * 0.45, z0 + 0.9), (-0.6 + c * 0.1, 0.4 + s * 0.1, z0 + 1.7)], 0.035, metal, n=4)
    k.cyl(0.42, 0.42, 0.08, (-0.6, 0.4, z0), n=9, paint=metal); k.cyl(0.46, 0.46, 0.07, (-0.6, 0.4, z0 + 0.85), n=9, paint=metal, cap=False); k.skull(-0.6, 0.35, z0 + 0.75, 0.7); k.ball(0.2, (-0.6, 0.4, z0 + 0.5), scale=(1, 0.8, 1.3), paint=BONE)
def ballista(k, wood, metal=STEEL):
    [k.box((0.25, 2.8, 0.25), (q * 0.5, 0, 0.35), paint=wood) for q in (-1, 1)]; [k.cyl(0.42, 0.42, 0.16, (q * 0.85, y, 0.42), rot=(0, 90 * q, 0), n=12, paint=tone(wood, 0.7)) for q in (-1, 1) for y in (-0.9, 0.9)]; k.box((0.6, 0.6, 0.9), (0, -0.5, 0.5), paint=wood); m = k.mark(); k.box((0.4, 3.6, 0.28), (0, 0, 0), paint=wood); [k.tube([(0, -1.4, 0.15), (q * 1.1, -1.3, 0.2), (q * 1.9, -0.6, 0.2)], [0.14, 0.1, 0.05], metal, n=5) for q in (-1, 1)]; [k.tube([(q * 1.9, -0.6, 0.2), (0, 0.9, 0.3)], 0.025, ROPE, n=3) for q in (-1, 1)]; k.tube([(0, 1.0, 0.36), (0, -2.0, 0.36)], 0.06, WOOD_L, n=5); k.cyl(0.13, 0, 0.5, (0, -1.9, 0.36), rot=(90, 0, 0), n=4, paint=metal); k.group(m, (0, 0, 1.35), (-12, 0, 0))
def barricade(k, wood, extra=None):
    """What was to hand, thrown across the way."""
    m = k.mark(); k.table(0, 0, 2.4, 1.2, wood); k.group(m, (-0.4, 0.1, 0.55), (82, 4, 6)); m = k.mark(); k.chair(0, 0, wood); k.group(m, (1.2, -0.3, 0.3), (70, 20, 30)); k.barrel(1.6, 0.4); k.crate(-1.7, 0.3, 0.9, WOOD_L, 14); [k.box((2.2, 0.18, 0.08), (0.2, -0.45, 0.4 + i * 0.4), rot=(0, 12 - i * 18, 4), paint=tone(wood, 1.2)) for i in range(3)]
def rags(k, cloth, x=0, y=0, r=0.8): k.ball(r, (x, y, 0.02), scale=(1.1, 0.9, 0.2), paint=STRAW, sub=2, jitter=0.1); k.box((r * 1.2, r * 0.9, 0.12), (x, y, 0.12), rot=(3, -4, 24), paint=cloth, jitter=0.05)
def blood(k, r=1.0, n=5): B = P('#7a1a14', top='#982a20', blotch=0.3, soft=True); k.disc(r, (0, 0, 0.025), n=10, paint=B); [k.disc(r * k.u(0.15, 0.4), (C(i * 1.3) * r * 1.15, S(i * 1.3) * r * 1.15, 0.022), n=8, paint=B) for i in range(n)]
def wreck(k, stone, dark, n=3, h=2.0, r=0.5):
    """A run of broken columns, one lying where it fell."""
    k.col(-1.4, 0.4, h, r, stone, dark, broken=True); k.col(0.6, 0.8, h * 0.5, r, stone, dark, broken=True, base=True); m = k.mark(); k.col(0, 0, h * 1.6, r, stone, dark, base=False, cap=True); k.group(m, (1.9, -1.2, r * 0.9), (90, 0, 62)); k.rubble(7, 0.4, 2.2, stone, (0.18, 0.45))
def hand(k, p, d, s=1.0):
    """A great statue's hand, broken off and half sunk."""
    m = k.mark(); k.tube([(0, 0.9, -0.3), (0, 0.4, 0.5), (0, 0, 1.0)], [0.6, 0.65, 0.8], p, n=9); k.ball(0.95, (0, -0.1, 1.3), scale=(1.1, 0.5, 0.95), paint=p, sub=2)
    for i, (x, h) in enumerate(((-0.72, 1.25), (-0.25, 1.6), (0.22, 1.55), (0.68, 1.2))): k.tube([(x * 0.9, -0.1, 1.8), (x * 1.05, -0.25, 1.8 + h * 0.5), (x * 1.1, -0.75, 1.8 + h * 0.85)], [0.25, 0.22, 0.15], p, n=7)
    k.tube([(0.85, -0.1, 1.0), (1.35, -0.4, 1.5), (1.45, -0.8, 1.95)], [0.3, 0.25, 0.16], p, n=7); k.cyl(0.8, 0.75, 0.22, (0, 0.3, 0.42), rot=(20, 0, 0), n=12, paint=d); k.rubble(6, 1.2, 1.9, p, (0.2, 0.45)); k.group(m, (0, 0, 0), (0, 0, 0), s)

# ---- machines ----
def gauge(k, x, y, z, r=0.2, rim=BRASS): k.cyl(r, r, 0.12, (x, y, z), rot=(90, 0, 0), n=14, paint=rim); k.cyl(r * 0.8, r * 0.8, 0.13, (x, y - 0.01, z), rot=(90, 0, 0), n=14, paint=PAPER); k.box((0.03, 0.04, r * 0.7), (x, y - 0.13, z), rot=(0, 35, 0), paint=RED)
def boiler(k, metal, band, pipe, fire=FIRE, r=1.3, h=3.4):
    k.cyl(r, r, h * 0.72, (0, 0, 0.35), n=16, paint=metal); k.ball(r, (0, 0, 0.35 + h * 0.72), scale=(1, 1, 0.55), paint=metal, sub=3); k.cyl(r * 1.12, r * 1.12, 0.35, n=16, paint=band)
    for z in (0.9, h * 0.45, h * 0.72): k.cyl(r * 1.04, r * 1.04, 0.14, (0, 0, z), n=16, paint=band); [k.ball(0.05, (c * r * 1.06, s * r * 1.06, z + 0.07), paint=tone(band, 1.4)) for c, s, i in ring(12)]
    k.box((0.95, 0.2, 0.7), (0, -r, 0.5), paint=band); k.box((0.7, 0.22, 0.46), (0, -r - 0.01, 0.62), paint=fire); [k.box((0.06, 0.26, 0.46), (x, -r - 0.01, 0.62), paint=band) for x in (-0.18, 0, 0.18)]; gauge(k, -0.45, -r * 0.9, h * 0.6); gauge(k, 0.45, -r * 0.9, h * 0.6)
    k.pipe([(0, 0, h), (0, 0, h + 0.6), (r * 1.3, 0, h + 0.6), (r * 1.3, 0, 0.1)], 0.17, pipe); k.pipe([(-r * 0.95, 0, h * 0.4), (-r * 1.4, 0, h * 0.4), (-r * 1.4, 0, 0.1)], 0.13, pipe); k.lamp(0, -r - 0.8, 6, '#ff9040')
def console(k, metal, trim, lights, w=2.0):
    k.box((w, 0.8, 0.85), paint=metal, bevel=0.04); m = k.mark(); k.box((w + 0.1, 0.8, 0.12), paint=trim); [k.cyl(0.08, 0.07, 0.07, (-w * 0.38 + i * w * 0.15, -0.15 + 0.25 * (i % 2), 0.12), n=8, paint=lights[i % len(lights)]) for i in range(6)]; [k.tube([(w * 0.3 + q * 0.12, 0.1, 0.1), (w * 0.3 + q * 0.12, -0.05, 0.42)], 0.03, IRON, n=4) for q in (-1, 1)]; [k.ball(0.06, (w * 0.3 + q * 0.12, -0.05, 0.43), paint=RED) for q in (-1, 1)]; k.group(m, (0, 0, 0.9), (16, 0, 0)); k.box((w, 0.2, 1.7), (0, 0.45, 0), paint=metal); k.box((w * 0.6, 0.08, 0.6), (-w * 0.12, 0.33, 1.02), paint=lights[-1]); gauge(k, w * 0.33, 0.34, 1.35, 0.17)
def wallpipes(k, a, b, joint, w=3.6):
    """Pipes along a wall, a wheel to shut them."""
    k.box((w, 0.2, 2.9), (0, 0.65, 0), paint=tone(a, 0.55)); 
    for z, r, p in ((0.5, 0.22, a), (1.15, 0.14, b), (2.3, 0.18, a)): k.pipe([(-w / 2, 0.35, z), (-w * 0.12, 0.35, z), (w * 0.14, 0.35, z + 0.25), (w / 2, 0.35, z + 0.25)], r, p, joint)
    k.pipe([(-w * 0.32, 0.3, 0.5), (-w * 0.32, 0.3, 2.3)], 0.12, b, joint); k.tube([(c * 0.32 + w * 0.05, -0.05, 1.28 + s * 0.32) for c, s, i in ring(12)] + [(0.32 + w * 0.05, -0.05, 1.28)], 0.045, RED, n=5); k.tube([(w * 0.05, 0.35, 1.28), (w * 0.05, -0.05, 1.28)], 0.05, IRON, n=5); [k.tube([(w * 0.05 - c * 0.3, -0.05, 1.28 - s * 0.3), (w * 0.05 + c * 0.3, -0.05, 1.28 + s * 0.3)], 0.03, RED, n=4) for c, s, i in ring(4) if i < 2]; gauge(k, w * 0.36, 0.2, 1.8, 0.24)
