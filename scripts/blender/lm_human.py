# The Alliance's landmarks out in the zones, rebuilt from WoW's own pictures (Steve 2026-12-24: "There must be many more like the
# abbey that hasn't received the appropriate attention to detail"): the watchtower (Ridgepoint), the mage towers (Azora blue,
# Ilgalar and Althalaxx red), the keeps (Stonewatch, Tiragarde, Fenris), the Scarlet gate (Hearthglen), the mine house (Fargodeep,
# Jangolode), Westfall's lighthouse, the sawmill (Eastvale) and the Stone of Remembrance. The kit: human.py. Which zone has which
# roof: ZONE_DRESS in src/engine/landmarks.ts.
#
#   python scripts/blender/lm_human.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from human import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]

def watchtower(k, at=(0, 0), s=1.0, door=True, banner=None):
    """Ridgepoint's: a fat pale drum narrowing to a dark-slitted belt, then a flared crown of eight huge teeth."""
    m = k.mark(); st = k.st
    k.drum(3.0, 2.72, 0, 1.15, 2, n=12, paints=[st.foot, st.foot, st.tones[0]], proud=0.13)
    k.ring(2.9, 1.1, 0.2); k.drum(2.68, 2.28, 1.25, 4.6, 6, n=13)
    k.ring(2.42, 4.55, 0.22); k.corbels(2.45, 4.32, 18); k.ring(2.56, 4.95, 0.2); k.drum(2.36, 2.3, 4.75, 6.15, 2, n=12)
    for i in range(12):
        a = i * 30 + 15; x, y = math.cos(math.radians(a)), math.sin(math.radians(a))
        k.box((0.24, 0.32, 0.85), (x * 2.36, y * 2.36, 5.2), rot=(0, 0, a), paint=VOID); k.box((0.2, 0.5, 0.16), (x * 2.4, y * 2.4, 6.05), rot=(0, 0, a), paint=st.trim)
    k.drum(2.36, 2.75, 6.15, 6.75, 1, n=12, paints=[st.trim]); k.ring(2.8, 6.72, 0.22); k.ring(2.3, 6.9, 0.06, paint=st.foot)
    k.merlons(2.82, 6.9, 8, h=1.25, flare=1.17, thick=0.62, turn=0.5)
    if door: k.round_door(-2.86, 1.3, 2.3, 0.1, deep=0.4)
    if banner:
        for a in (-30, 30, 180): 
            q = k.mark(); k.box((0.85, 0.08, 1.9), (0, -2.62, 2.4), paint=banner); k.box((0.18, 0.1, 1.0), (0, -2.65, 2.9), paint=st.trim); k.box((0.55, 0.1, 0.18), (0, -2.65, 3.45), paint=st.trim); k.group(q, rot=(0, 0, a))
    k.group(m, loc=(*at, 0), scale=s) if s == 1 else (k.group(m, scale=s), k.group(m, loc=(*at, 0)))

def tower():
    k = Human('lm_watchtower', 21); watchtower(k)
    # The fieldstone wall round it with its pale posts, the cobbled way in, and the knoll's shoulders.
    st, k.st = k.st, FIELD
    k.drum(4.9, 4.8, 0, 1.0, 3, n=22, arc=(-52, 232), core=False, proud=0.13); 
    for a in range(-52, 232, 12):
        t = math.radians(a + 6); k.box((0.55, 1.06, 1.02), (math.cos(t) * 4.62, math.sin(t) * 4.62, 0), rot=(0, 0, a + 6), paint=FIELD.joint); k.box((0.75, 1.1, 0.18), (math.cos(t) * 4.68, math.sin(t) * 4.68, 0.98), rot=(0, 0, a + 6), paint=FIELD.tones[a % 3])
    k.st = st
    for a in (-52, 5, 62, 118, 175, 232):
        t = math.radians(a); k.box((0.75, 0.75, 1.55), (math.cos(t) * 4.72, math.sin(t) * 4.72, 0), rot=(0, 0, a), paint=st.trim, taper=0.88); k.box((0.85, 0.85, 0.22), (math.cos(t) * 4.72, math.sin(t) * 4.72, 1.5), rot=(0, 0, a), paint=st.tones[0])
    for i in range(7):
        for j in range(5): k.box((0.86, 0.72, 0.12 + k.r.random() * 0.06), ((j - 2) * 0.93 + (0.3 if i % 2 else 0), -3.4 - i * 0.78, 0), rot=(0, 0, k.r.uniform(-6, 6)), paint=FIELD.tones[(i + j) % 3])
    for q in (-1, 1):
        for i in range(4): k.box((0.55, 0.95, 0.95 - i * 0.17), (q * 2.75, -4.4 - i * 0.98, 0), paint=st.tones[i % 3])
    for a, r in ((20, 1.6), (150, 1.7), (95, 1.3), (200, 1.2), (-20, 1.1)):
        t = math.radians(a); k.rock(r, (math.cos(t) * 5.9, math.sin(t) * 5.9, 0), scale=(1.2, 1.2, 0.55), paint=ROCK, sub=2)
    for x, y in ((-4.2, -5.6), (4.4, -5.4), (6.6, 0.5), (-6.4, 1.2)): k.bush(x, y, 0.6)
    return k

def magetower(name, roof, stone, portal=None):
    k = Human(name, 22, stone); st = k.st
    k.drum(3.35, 3.05, 0, 1.6, 2, n=12, paints=[st.foot, st.tones[0], st.foot], proud=0.16); k.ring(3.2, 1.55, 0.24)
    k.drum(2.7, 2.6, 1.75, 5.1, 6, n=12)
    for a in range(0, 360, 45):
        q = k.mark(); k.box((0.6, 0.5, 1.5), (0, -3.15, 0), paint=st.trim, taper=0.75); k.group(q, rot=(0, 0, a + 22.5))
    # The timber gallery leaning out over the shaft: a beam ring, crossed braces, a second ring.
    k.ring(2.95, 4.95, 0.3, paint=TIMBER_D); k.corbels(2.95, 4.7, 20, size=(0.5, 0.22, 0.3), paint=TIMBER)
    k.cyl(2.75, 3.3, 1.4, (0, 0, 5.2), n=16, paint=P('#8e7a5e', '#a08a6a'))
    for i in range(16):
        a = i * 22.5; q = k.mark(); k.box((0.24, 0.3, 1.5), (0, -2.98, 5.15), rot=(21, 0, 0), paint=TIMBER_D)
        for s in (-1, 1): k.box((0.17, 0.2, 1.25), (0.55 - s * 0.35, -3.0, 5.25), rot=(21, s * 36, 0), paint=TIMBER)
        k.group(q, rot=(0, 0, a))
    k.ring(3.5, 6.5, 0.28, paint=TIMBER_D, n=16)
    # The upper storey: four stone bays leaning out on the diagonals, leaded windows two by two between them.
    k.cyl(3.0, 3.1, 2.5, (0, 0, 6.6), n=16, paint=PLASTER)
    for a in (0, 90, 180, 270):
        q = k.mark(); k.box((2.7, 0.8, 2.5), (0, -2.75, 6.65), paint=PLASTER)
        for x in (-1.3, 0, 1.3): k.box((0.26, 0.2, 2.5), (x, -3.2, 6.65), paint=TIMBER)
        for z in (6.65, 8.95): k.box((2.8, 0.24, 0.24), (0, -3.2, z), paint=TIMBER)
        for x in (-0.65, 0.65): k.window(x, -3.2, 7.3, 0.72, 1.15)
        k.group(q, rot=(0, 0, a))
        q = k.mark()
        k.mesh([(x * w, y, z) for z, w, f in ((6.2, 0.85, -3.1), (9.05, 1.12, -4.15)) for x, y in ((-1, f), (1, f), (1, -1.8), (-1, -1.8))], [[0, 1, 2, 3], [4, 5, 6, 7]] + [[i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i] for i in range(4)], st.tones[1])
        for s in (-1, 1):
            for i in range(6):
                t = i / 6; w = 0.85 + 0.27 * t; k.box((0.34 + 0.1 * (i % 2), 0.4, 0.46), (s * w, -3.1 - 1.05 * t, 6.2 + 2.85 * t), rot=(18, 0, 0), paint=st.trim)
        k.box((1.95, 0.5, 0.3), (0, -3.0, 5.95), paint=TIMBER_D)
        for x in (-0.6, 0, 0.6): k.box((0.2, 0.9, 0.24), (x, -2.85, 5.65), rot=(20, 0, 0), paint=TIMBER)
        k.box((2.5, 0.3, 0.2), (0, -4.15, 9.0), paint=TIMBER); k.group(q, rot=(0, 0, a + 45))
    # The roofs: a tall pyramid in the middle, each bay's own cap swept up against it.
    k.ring(3.7, 9.0, 0.16, paint=TIMBER_D, n=16)
    k.hip(5.6, 5.6, 9.1, 3.5, roof, rows=7, curve=0.12)
    for a in (45, 135, 225, 315):
        q = k.mark(); k.hip(2.3, 3.0, 9.1, 1.7, roof, at=(0, -3.0), rows=4, curve=0.15); k.group(q, rot=(0, 0, a))
    k.cyl(0.1, 0.03, 0.9, (0, 0, 12.5), n=6, paint=GOLD)
    # The stone porch, its steps and pointed posts, and the clipped trees at the foot.
    k.box((2.5, 1.3, 2.9), (0, -3.35, 0), paint=st.joint)
    for s in (-1, 1):
        for i in range(5): k.box((0.62 if i % 2 else 0.5, 1.4, 0.56), (s * 1.08, -3.4, i * 0.58), paint=st.tones[i % 3])
    k.prism([(-1.45, 2.85), (1.45, 2.85), (1.0, 3.5), (-1.0, 3.5)], -4.15, -2.6, st.trim)
    k.round_door(-4.05, 1.3, 2.0, 0.68, wood=False, portal=portal); k.steps(-4.1, 4, 1.8, sides=False)
    for x, y in ((-1.75, -4.4), (1.75, -4.4), (-1.75, -5.7), (1.75, -5.7)):
        k.cyl(0.38, 0.32, 1.1, (x, y, 0), n=6, paint=st.foot); k.ring(0.4, 0.45, 0.14, (x, y), n=6, paint=TIMBER_D); k.cyl(0.4, 0.04, 0.6, (x, y, 1.1), n=6, paint=st.trim)
    for a in (20, 48, 72, 108, 160, 200): t = math.radians(a - 90 + (0 if a < 100 else 80)); k.cypress(math.cos(t) * 4.0, math.sin(t) * 4.0, 1.9 + k.r.random() * 0.5)
    return k

def curtain_tower(k, x, y, r=1.35, h=4.6, broken=()):
    """The keeps' round wall towers: a wide foot, a waist, a corbelled head."""
    k.drum(r * 1.12, r, 0, h * 0.56, 4, n=9, at=(x, y)); k.ring(r * 1.13, h * 0.54, 0.18, (x, y), n=18); k.drum(r * 0.94, r * 1.0, h * 0.58, h * 0.78, 1, n=9, at=(x, y))
    k.corbels(r * 1.1, h * 0.73, 12, (x, y), size=(0.24, 0.24, 0.3)); k.drum(r * 1.16, r * 1.2, h * 0.78, h, 1, n=9, at=(x, y)); k.merlons(r * 1.24, h, 7, (x, y), h=0.62, flare=1.06, thick=0.36, skip=broken)

def lookout(k, x, y, w, z, tiles, rise=1.5):
    """A square lookout under a pointed shingle roof, on posts."""
    k.box((w * 0.98, w * 0.98, 0.25), (x, y, z), paint=TIMBER_D)
    for sx in (-1, 1):
        for sy in (-1, 1): k.box((0.2, 0.2, 0.95), (x + sx * w * 0.42, y + sy * w * 0.42, z + 0.2), paint=TIMBER)
    k.box((w * 0.6, w * 0.6, 0.95), (x, y, z + 0.2), paint=VOID); k.hip(w, w, z + 1.15, rise, tiles, at=(x, y), rows=4, over=0.45, curve=0.1)

def bastion(k, x, y, w, d, h, r=1.0):
    """A tall corner bastion: battered walls bellied like a shield, timbers and long quoins down its edges."""
    a, b, c = w / 2 * 1.12, w / 2 * 1.2, w / 2 * 0.86; e, f, g = d / 2 * 1.08, d / 2 * 1.16, d / 2 * 0.9
    lv = [(0, a * 1.06, e * 1.06), (0.7, a, e), (h * 0.45, b, f), (h * 0.8, a, e), (h, c, g)]
    v = [(x + sx * W, y + sy * D, z) for z, W, D in lv for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    k.mesh(v, [[0, 1, 2, 3], [16, 17, 18, 19]] + [[l * 4 + i, l * 4 + (i + 1) % 4, l * 4 + 4 + (i + 1) % 4, l * 4 + 4 + i] for l in range(4) for i in range(4)], k.st.joint)
    for l in range(4):
        z0, W0, D0 = lv[l]; z1, W1, D1 = lv[l + 1]; rows = max(1, round((z1 - z0) / 0.8)); 
        for s in range(4):
            sp = []
            for i in range(rows):
                q = []
                for t in (i / rows, (i + 1) / rows):
                    W, D, z = W0 + (W1 - W0) * t, D0 + (D1 - D0) * t, z0 + (z1 - z0) * t; c4 = [(-W, -D), (W, -D), (W, D), (-W, D)]; q.append((Vector((x + c4[s][0], y + c4[s][1], z)), Vector((x + c4[(s + 1) % 4][0], y + c4[(s + 1) % 4][1], z))))
                n = 2 if i % 2 == 0 else 3; out = Vector(((0, 1, 0, -1)[s], (-1, 0, 1, 0)[s], 0))
                for j in range(n): sp.append(([q[0][0].lerp(q[0][1], j / n), q[0][0].lerp(q[0][1], (j + 1) / n), q[1][0].lerp(q[1][1], (j + 1) / n), q[1][0].lerp(q[1][1], j / n)], out, 0.07))
            k._blocks(sp, k.st.tones)
    for sx in (-1, 1):
        for sy in (-1, 1): k.tube([(x + sx * W, y + sy * D, z) for z, W, D in lv], [0.24, 0.22, 0.2, 0.2, 0.18], k.st.trim, n=5)
    k.box((2 * c + 0.4, 2 * g + 0.4, 0.3), (x, y, h - 0.05), paint=k.st.trim)

def keep(k, clock=True, tiles=SHINGLE, y=2.2, flag=None):
    """WoW's human keep: a gabled front with a round door up a stair, a bellied bastion to its left, a low one to its right, and
    behind it the clock tower (or lookouts alone) under pointed shingles."""
    m = k.mark(); st = k.st; F = -2.4
    k.house(4.4, 4.8, 0, 4.6, 6, nw=5, nd=5, corners=False); k.box((4.9, 5.2, 0.5), (0, 0, 0), paint=st.foot)
    # (The gabled front: a hollow-sided point, corbels stepping up beneath it.)
    k.prism([(-2.5, 4.3), (2.5, 4.3), (2.5, 4.75), (1.35, 5.5), (0, 7.1), (-1.35, 5.5), (-2.5, 4.75)], F - 0.28, F + 0.5, st.trim)
    k.prism([(-1.7, 4.65), (1.7, 4.65), (0.95, 5.25), (0, 6.3), (-0.95, 5.25)], F - 0.36, F, st.foot)
    for i in range(9): k.box((0.26, 0.34, 0.36), (-2.1 + i * 0.525, F - 0.2, 3.98), paint=st.trim)
    k.pitched(2.3, 4.6, 2.6, F + 0.2, 2.6, tiles, rows=6, bow=0, over=0.4)
    k.round_door(F - 0.12, 1.5, 2.5, 0.85, wood=False, portal=None if clock else P('#c05a24', '#e07a30', 0.95))
    for i in range(4): k.box((0.09, 0.14, 1.9), (-0.45 + i * 0.3, F - 0.22, 0.9), paint=IRON)
    for x in (-1.75, 1.75): k.box((0.36, 0.3, 0.75), (x, F - 0.05, 2.75), paint=VOID); k.box((0.6, 0.36, 0.16), (x, F - 0.05, 3.5), paint=st.trim)
    k.steps(F - 0.15, 5, 1.9)
    bastion(k, -3.35, -1.0, 2.5, 2.7, 6.4); lookout(k, -3.35, -1.0, 2.2, 6.6, tiles)
    bastion(k, 3.35, -0.8, 2.5, 2.7, 3.7 if clock else 5.6)
    if clock: k.merlons(1.35, 3.9, 7, (3.35, -0.8), h=0.5, flare=1.05, thick=0.35)
    else: lookout(k, 3.35, -0.8, 2.2, 5.8, tiles, 1.3)
    lookout(k, 2.6, 2.4, 1.9, 6.2, tiles, 1.3); k.house(2.0, 2.0, 0, 6.2, 7, at=(2.6, 2.4), nw=3, nd=3)
    if clock:  # (the clock tower, a face on each side)
        X, Y = -0.6, 1.4; k.house(2.3, 2.3, 4, 8.0, 5, at=(X, Y), nw=3, nd=3); k.box((2.7, 2.7, 0.3), (X, Y, 7.9), paint=TIMBER_D); k.box((2.5, 2.5, 1.9), (X, Y, 8.2), paint=TIMBER)
        q = k.mark()
        for a in (0, 90, 180, 270):
            t = k.mark(); k.cyl(0.86, 0.86, 0.14, (0, -1.22, 9.15), rot=(90, 0, 0), n=16, paint=TIMBER_D); k.cyl(0.72, 0.72, 0.2, (0, -1.22, 9.15), rot=(90, 0, 0), n=16, paint=P('#8fa09a', '#a8b8b0'))
            for h in range(12): k.box((0.07, 0.04, 0.16), (math.sin(h / 12 * math.tau) * 0.58, -1.44, 9.15 + math.cos(h / 12 * math.tau) * 0.58 - 0.08), rot=(0, h * 30, 0), paint=VOID)
            k.box((0.07, 0.04, 0.55), (0, -1.46, 9.15), paint=VOID); k.box((0.42, 0.04, 0.08), (0.2, -1.46, 9.11), paint=VOID); k.group(t, rot=(0, 0, a))
        k.group(q, loc=(X, Y, 0)); k.hip(2.6, 2.6, 10.1, 3.4, tiles, at=(X, Y), rows=6, over=0.6, curve=0.14); k.cyl(0.07, 0.02, 0.9, (X, Y, 13.4), n=5, paint=IRON)
    else: k.house(2.2, 2.2, 4, 7.0, 4, at=(-1.2, 2.0), nw=3, nd=3); lookout(k, -1.2, 2.0, 2.4, 7.0, tiles, 1.6)
    k.group(m, loc=(0, y, 0))

def curtain(k, pts, h=2.6, broken=False):
    """The keep's walls from tower to tower, with a walk of teeth."""
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        L = math.hypot(bx - ax, by - ay); n = max(2, round(L / 0.95)); hh = h * (0.72 if broken else 1); k.wall((ax, ay), (bx, by), 0, hh, 4, n, thick=0.8, top=k.st.trim); a = math.degrees(math.atan2(by - ay, bx - ax))
        for i in range(n):
            if i % 2 == 0 and not (broken and k.r.random() < 0.45):
                for s in (-1,): t = (i + 0.5) / n; k.box((0.72, 0.42, 0.62), (ax + (bx - ax) * t, ay + (by - ay) * t, hh + 0.18), rot=(0, 0, a), paint=k.st.tones[i % 3])

def rubble(k, n, x0, x1, y0, y1):
    for _ in range(n): s = k.r.uniform(0.25, 0.55); k.box((s * 1.4, s, s), (k.r.uniform(x0, x1), k.r.uniform(y0, y1), -0.05), rot=(k.r.uniform(-20, 20), k.r.uniform(-20, 20), k.r.uniform(0, 180)), paint=k.st.tones[k.r.randrange(3)])

def lakekeep():
    k = Human('lm_stonewatch', 23); keep(k, True, y=1.6)
    for x, y, r, h in ((-7.3, -3.0, 1.35, 4.6), (7.3, -3.4, 1.35, 4.6), (6.9, 5.6, 1.3, 4.6), (-6.9, 5.8, 1.3, 4.6)): curtain_tower(k, x, y, r, h, broken=(1,))
    curtain(k, [(-7.3, -1.8), (-6.95, 4.8)]); curtain(k, [(7.25, -2.2), (6.95, 4.6)]); curtain(k, [(-5.8, 6.0), (5.8, 5.9)]); curtain(k, [(-6.2, -3.4), (-3.4, -4.6)]); curtain(k, [(6.2, -3.8), (3.4, -4.6)], broken=True)
    k.cypress(-2.2, -3.2, 2.2); k.cypress(4.9, -2.0, 2.0); return k
def seafort():
    k = Human('lm_tiragarde', 24, Stone('#c4b4aa', '#ab9f9a', '#d2c2b4', '#d8cabc', '#8a8a92', '#6e6462')); keep(k, True, y=2.6)
    curtain_tower(k, -5.4, -5.2, 1.75, 6.0); curtain_tower(k, 5.4, -5.2, 1.75, 6.0, broken=(2, 3))
    curtain(k, [(-6.8, -4.2), (-8.4, 0.6)], broken=True); curtain(k, [(6.8, -4.2), (8.4, 0.6)]); curtain_tower(k, -8.4, 1.9, 1.1, 3.6, broken=(0, 1, 4)); curtain_tower(k, 8.4, 1.9, 1.1, 3.6)
    curtain(k, [(-8.2, 2.9), (-6.6, 6.4), (6.6, 6.4), (8.2, 2.9)], h=2.2, broken=True); rubble(k, 9, -9, -6.6, -4, 0)
    for x, y in ((-1.6, -4.6), (1.7, -5.0)): k.box((1.1, 0.9, 0.8), (x, y, 0), rot=(0, 0, 14 * x), paint=TIMBER)
    return k
def islekeep(name='lm_fenris_keep', stone=COLD):
    k = Human(name, 25, stone); keep(k, False, y=1.6)
    curtain_tower(k, 7.2, -2.6, 1.45, 4.8); curtain_tower(k, 7.0, 5.4, 1.3, 4.6, broken=(1, 2)); curtain_tower(k, -7.0, 5.4, 1.3, 4.6)
    curtain(k, [(7.15, -1.3), (6.95, 4.3)]); curtain(k, [(5.8, 5.8), (-5.8, 5.8)]); curtain(k, [(-6.95, 4.3), (-7.1, -1.6)], broken=True); rubble(k, 8, -8, -6, -4.4, -1.6)
    for x, y in ((-4.4, -4.4), (4.9, -4.2), (0, -7.4)): k.rock(0.8, (x, y, 0), paint=ROCK)
    return k

def hearthglen():
    k = Human('lm_hearthglen', 26); st = k.st; watchtower(k, (-5.0, 1.6), 0.86, banner=REDCLOTH)
    # The gatehouse: two pairs of round towers, the timbered bridge over the road, the great doors standing open, red banners.
    for x in (-1.9, 4.9):
        curtain_tower(k, x, -3.4, 1.35, 5.2); k.hip(2.3, 2.3, 5.2, 0.9, RED_R, at=(x, -3.4), rows=3, n=8, over=0)
        k.box((0.8, 0.09, 1.9), (x, -4.93, 1.3), paint=REDCLOTH); k.box((0.16, 0.12, 1.1), (x, -4.95, 1.7), paint=st.trim); k.box((0.5, 0.12, 0.16), (x, -4.95, 2.3), paint=st.trim)
    k.wall((-0.7, -3.3), (3.7, -3.3), 3.1, 3.9, 1, 5, thick=1.5, top=st.trim)
    for i in range(6): k.box((0.42, 1.9, 0.12), (-0.5 + i * 0.8, -3.3, 4.12), paint=TIMBER)
    k.merlons(0, 0, 0)
    for i in range(4): k.box((0.62, 0.4, 0.6), (-0.1 + i * 1.07, -4.0, 4.1), paint=st.tones[i % 3])
    for i in range(7):
        t = math.pi * (i + 0.5) / 7; k.box((0.8, 1.5, 0.45), (1.5 + math.cos(t) * 1.95, -3.3, 1.5 + math.sin(t) * 1.75), rot=(0, 90 - math.degrees(t), 0), paint=st.trim if i % 2 else st.foot)
    for s in (-1, 1): k.box((1.5, 0.16, 2.8), (1.5 + s * 1.95, -4.7, 0), rot=(0, 0, s * 68), paint=TIMBER); k.box((1.5, 0.22, 0.2), (1.5 + s * 1.95, -4.7, 1.9), rot=(0, 0, s * 68), paint=IRON)
    curtain(k, [(6.1, -3.2), (8.0, -1.4), (8.0, 4.4)]); curtain_tower(k, 8.0, 5.4, 1.1, 3.8)
    # The red-roofed hall within.
    m = k.mark(); k.house(3.6, 4.6, 0, 3.0, 4, nw=4, nd=5); k.pitched(1.8, 3.0, 2.0, -2.5, 2.5, RED_R, ends=PLASTER, rows=5); k.round_door(-2.4, 1.2, 2.1)
    for x in (-1.2, 1.2): k.window(x, -2.42, 1.3, 0.5, 0.9)
    k.group(m, rot=(0, 0, 14)); k.group(m, loc=(3.0, 3.4, 0)); return k

def minehead(name, tiles, snow=False):
    """The mine house: a plank house with a dipped, swept-up roof, run into a grey crag, its mouth at the gable, a lean-to on stilts."""
    k = Human(name, 27, GREY)
    for x, y, r, s in ((0, 3.4, 3.3, (1.25, 1.0, 1.05)), (-3.6, 2.4, 2.1, (1, 1, 0.9)), (3.7, 2.6, 2.3, (1, 1, 0.95)), (-1.6, 4.6, 2.4, (1, 1, 1.1)), (2.6, 0.6, 1.0, (1, 1, 0.8)), (-2.8, 0.2, 1.0, (1, 1, 0.8))): k.rock(r, (x, y, 0), scale=s, paint=ROCK, sub=2, rough=0.4)
    m = k.mark(); W = 1.9
    for s in (-1, 1):  # (its sides, planks lapped a little out of true)
        for i in range(7): k.box((0.16, 4.6, 0.44), (s * W, 0.1, i * 0.42), rot=(k.r.uniform(-1.6, 1.6), 0, 0), paint=OLDWOOD if i % 3 else PLANK)
        for y in (-2.2, 0, 2.2): k.box((0.4, 0.34, 3.0), (s * W, y, 0), paint=TIMBER)
    for s in (-1, 1):
        k.box((0.5, 0.5, 3.0), (s * 1.55, -2.3, 0), rot=(0, s * -3, 0), paint=TIMBER); k.box((0.34, 0.4, 1.3), (s * 1.05, -2.35, 1.9), rot=(0, s * -48, 0), paint=TIMBER_D)
    k.box((3.9, 0.5, 0.42), (0, -2.35, 2.75), paint=TIMBER)
    for i in range(5): w = 1.75 - i * 0.36; k.box((2 * w, 0.16, 0.4), (0, -2.2, 3.1 + i * 0.38), rot=(0, k.r.uniform(-2, 2), 0), paint=OLDWOOD if i % 2 else PLANK)
    k.box((0.3, 0.3, 1.9), (0, -2.38, 3.0), paint=TIMBER)
    k.box((2.6, 0.5, 2.7), (0, -1.2, 0), paint=VOID); k.pitched(W, 2.95, 2.1, -3.0, 2.8, tiles, rows=6, sag=0.55, lift=0.5, over=0.55)
    for i in range(4):
        for j in range(4): k.box((0.72, 0.68, 0.1), ((j - 1.5) * 0.76, -2.7 - i * 0.72, 0), rot=(0, 0, k.r.uniform(-9, 9)), paint=GREY.tones[(i + j) % 3])
    for s in (-1, 1): k.tube([(s * 0.42, -5.4, 0.14), (s * 0.42, -1.4, 0.14)], 0.06, IRON, n=4)
    for i in range(6): k.box((1.3, 0.2, 0.1), (0, -5.2 + i * 0.7, 0.04), paint=TIMBER_D)
    k.group(m, loc=(0.4, 0, 0))
    # The store on stilts beside it, with its own little roof, and the tool chest under shingles.
    m = k.mark()
    for x in (-1, 1):
        for y in (-0.9, 0.9): k.box((0.26, 0.26, 1.2), (x, y, 0), paint=TIMBER_D)
    k.box((2.4, 2.2, 0.16), (0, 0, 1.15), paint=PLANK)
    for i in range(4): k.box((2.2, 2.0, 0.36), (0, 0, 1.3 + i * 0.36), rot=(0, k.r.uniform(-1.5, 1.5), 0), paint=OLDWOOD if i % 2 else PLANK)
    k.window(0, -1.02, 1.75, 0.6, 0.6, glass=VOID); k.pitched(1.1, 2.7, 1.0, -1.3, 1.3, tiles, rows=4, ends=OLDWOOD, over=0.35); k.group(m, loc=(-3.6, -1.6, 0), rot=(0, 0, 0))
    m = k.mark(); k.box((1.7, 0.9, 0.75), (0, 0, 0.08), paint=TIMBER_D); k.hip(1.8, 1.0, 0.85, 0.4, BROWN_R, rows=2, over=0.12); k.group(m, rot=(0, 0, -16)); k.group(m, loc=(3.6, -3.2, 0))
    k.bush(4.4, -1.4, 0.55); k.bush(-5.2, -0.2, 0.6); return k

def lighthouse():
    k = Human('lm_westfall_light', 28, Stone('#a09a8c', '#8e8a80', '#b0a898', '#b6ae9e', '#7c8088', '#5c5850')); st = k.st
    for x, y, r in ((0.5, 1.4, 3.6), (-3.6, -0.6, 2.4), (3.8, 0, 2.6), (-2.2, 3.6, 2.2), (3.4, 3.4, 2.0), (-4.8, 1.6, 1.4)): k.rock(r, (x, y, 0), scale=(1.15, 1.05, 0.26), paint=Paint('#8e8672', top='#b4a88a', dark=0.7, blotch=0.35), sub=2, rough=0.2, sink=0.5)
    m = k.mark(); k.drum(2.2, 1.85, 0, 3.0, 4, n=11); k.ring(2.0, 2.9, 0.24); k.drum(1.8, 1.55, 3.05, 5.6, 4, n=10)
    for a in (0, 120, 240): q = k.mark(); k.window(0, -1.74, 3.8, 0.45, 0.8, frame=st.trim); k.group(q, rot=(0, 0, a - 20))
    for a in range(0, 360, 60): q = k.mark(); k.box((0.3, 0.4, 2.9), (0, -1.95, 0.1), rot=(6, 0, 0), paint=st.trim); k.group(q, rot=(0, 0, a + 30))
    k.drum(1.55, 2.0, 5.55, 6.1, 1, n=10, paints=[st.trim]); k.cyl(2.45, 2.45, 0.2, (0, 0, 6.1), n=12, paint=TIMBER); k.corbels(2.05, 5.75, 12, size=(0.7, 0.2, 0.34), paint=TIMBER_D)
    for i in range(12): a = math.radians(i * 30); k.box((0.12, 0.12, 0.8), (math.cos(a) * 2.32, math.sin(a) * 2.32, 6.3), paint=TIMBER)
    for z in (6.62, 7.02): k.tube([(math.cos(i / 12 * math.tau) * 2.32, math.sin(i / 12 * math.tau) * 2.32, z) for i in range(13)], 0.06, TIMBER, n=4)
    k.drum(1.4, 1.3, 6.3, 8.0, 3, n=9); k.window(0, -1.36, 6.7, 0.5, 0.8, frame=TIMBER); k.ring(1.5, 7.95, 0.24); k.drum(1.1, 0.95, 8.15, 8.9, 1, n=8)
    k.ring(1.3, 8.85, 0.18, paint=TIMBER_D, n=8); lit = Paint('#e8b840', dark=1.0, glow=('#d89020', 0.3)); k.cyl(0.92, 1.02, 1.5, (0, 0, 9.0), n=8, paint=lit)
    for i in range(8): a = math.radians(i * 45); k.box((0.13, 0.13, 1.55), (math.cos(a) * 1.0, math.sin(a) * 1.0, 9.0), rot=(0, 0, i * 45), paint=TIMBER_D)
    for z in (9.45, 9.95): k.tube([(math.cos(i / 8 * math.tau) * 1.0, math.sin(i / 8 * math.tau) * 1.0, z) for i in range(9)], 0.045, TIMBER_D, n=4)
    k.hip(2.2, 2.2, 10.5, 0.8, SHINGLE, rows=3, n=8, over=0.2); k.cyl(0.1, 0.03, 0.6, (0, 0, 11.3), n=5, paint=IRON); k.group(m, loc=(0, 1.4, 0.25))
    # The keeper's round cottage at its foot, its shingles in two lapped skirts.
    m = k.mark(); k.cyl(1.75, 1.75, 1.7, (0, 0, 0), n=8, paint=P('#8a8478', '#9a9486'))
    for i in range(8):
        a = math.radians(i * 45); k.box((0.24, 0.24, 1.75), (math.cos(a) * 1.75, math.sin(a) * 1.75, 0), rot=(0, 0, i * 45), paint=TIMBER)
        q = k.mark(); k.window(0, -1.66, 0.6, 0.75, 0.75, glass=P('#8fc0c4', '#b0dcdc')) if i != 0 else k.box((0.8, 0.2, 1.5), (0, -1.66, 0), paint=TIMBER_D); k.group(q, rot=(0, 0, i * 45 + 22.5 if i else 22.5))
    k.hip(3.5, 3.5, 1.7, 1.2, SHINGLE, rows=3, n=8, tip=0.45, over=0.4); k.hip(1.7, 1.7, 2.85, 0.9, SHINGLE, rows=3, n=8, over=0.1); k.group(m, rot=(0, 0, 22.5)); k.group(m, loc=(1.4, -1.5, 0.15))
    # The landing: planks on roped posts, and two old boats' ribs on the sand.
    m = k.mark()
    for i in range(6): k.box((1.7, 0.5, 0.12), (0, -i * 0.54, 0.45), rot=(0, 0, k.r.uniform(-3, 3)), paint=TIMBER if i % 2 else PLANK)
    for x in (-0.85, 0.85):
        for y in (0, -1.4, -2.8): k.cyl(0.17, 0.15, 1.15, (x, y, 0), n=7, paint=TIMBER_D); k.cyl(0.2, 0.2, 0.14, (x, y, 0.85), n=7, paint=LOGEND)
    k.group(m, rot=(0, 0, 40)); k.group(m, loc=(4.2, -2.8, 0)); return k

def sawmill(name, tiles, wood=OLDWOOD):
    """Eastvale's: a long open saw hall on trunks for posts, its roof bowed up at the ends, a lower roof out over the saw floor, a
    little cupola, logs and vast stumps about it."""
    k = Human(name, 29, GREY); T = P('#5c4632', '#6e543c', 0.75, 0.35)
    k.box((8.4, 4.4, 0.35), (0, 1.6, 0), paint=GREY.joint)
    for x in (-3.7, 0, 3.7):
        for y in (-0.4, 3.6): k.cyl(0.46, 0.36, 3.4, (x, y, 0), n=8, paint=T, jitter=0.06); k.box((1.0, 1.0, 0.5), (x, y, 0), paint=GREY.foot)
    for i in range(6): k.box((7.4, 0.16, 0.5), (0, 3.6, 0.4 + i * 0.5), rot=(0, k.r.uniform(-1, 1), 0), paint=wood if i % 2 else PLANK)
    for s in (-1, 1):
        for i in range(6): k.box((0.16, 3.8, 0.5), (s * 3.75, 1.6, 0.4 + i * 0.5), paint=wood if i % 2 else PLANK)
    # (The loft: planked, timbered, wider than the hall below.)
    for i in range(4): k.box((9.0, 4.9, 0.42), (0, 1.6, 3.3 + i * 0.4), rot=(0, 0, k.r.uniform(-0.6, 0.6)), paint=wood if i % 2 else PLANK)
    for x in (-4.5, -2.25, 0, 2.25, 4.5): k.box((0.28, 5.1, 1.75), (x, 1.6, 3.25), paint=T)
    for x in (-3.4, -1.1, 1.1, 3.4): k.box((0.2, 5.04, 2.3), (x, 1.6, 3.2), rot=(0, 44 if x < 0 else -44, 0), paint=TIMBER)
    m = k.mark(); k.pitched(2.75, 0, 1.15, -5.2, 5.2, tiles, rows=6, sag=0.5, lift=0.45, over=0.5, ends=wood); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0, 1.6, 4.95))
    # (The cupola.)
    k.box((1.5, 1.5, 0.3), (1.9, 1.6, 5.9), paint=T)
    for sx in (-1, 1):
        for sy in (-1, 1): k.box((0.2, 0.2, 1.3), (1.9 + sx * 0.55, 1.6 + sy * 0.55, 6.1), rot=(sy * 4, -sx * 4, 0), paint=TIMBER)
    k.hip(1.3, 1.3, 7.3, 0.75, tiles, at=(1.9, 1.6), rows=3, over=0.3)
    # The saw floor in front, planked on stone, under the lower roof: the great blade, a log on the carriage.
    m = k.mark(); k.box((5.0, 3.2, 0.3), (0, 0, 0), paint=GREY.foot)
    for i in range(9): k.box((0.52, 3.3, 0.1), (-2.2 + i * 0.55, 0, 0.29), rot=(0, 0, k.r.uniform(-1.5, 1.5)), paint=PLANK if i % 2 else wood)
    for x in (-2.2, 2.2): k.cyl(0.36, 0.28, 2.5, (x, -1.3, 0.2), n=8, paint=T, jitter=0.05); k.box((0.24, 1.0, 0.24), (x, -0.9, 2.2), rot=(28, 0, 0), paint=TIMBER)
    k.box((4.9, 0.3, 0.3), (0, -1.3, 2.6), paint=T)
    k.cyl(0.85, 0.85, 0.07, (0.1, 0.2, 1.05), rot=(0, 90, 0), n=20, paint=P('#a4acb4', '#ccd2d8')); 
    for i in range(20): a = i / 20 * math.tau; k.box((0.08, 0.2, 0.16), (0.135, 0.2 + math.cos(a) * 0.88, 1.05 + math.sin(a) * 0.88 - 0.08), paint=IRON)
    k.box((2.6, 0.8, 0.55), (0, 0.2, 0.35), paint=T); k.cyl(0.3, 0.3, 2.6, (-1.0, 1.4, 1.2), rot=(90, 0, 0), n=9, paint=TIMBER); k.cyl(0.25, 0.25, 0.05, (-1.0, -1.18, 1.2), rot=(90, 0, 0), n=9, paint=LOGEND)
    q = k.mark(); k.pitched(1.55, 0, 0.75, -2.9, 2.9, tiles, rows=4, sag=-0.35, over=0.45); k.group(q, rot=(0, 0, 90)); k.group(q, rot=(12, 0, 0)); k.group(q, loc=(0, 0.1, 2.75)); k.group(m, loc=(-0.6, -2.4, 0))
    k.logs(5.6, -3.4, 3, 3.0, 0.3, 62); k.logs(-6.4, 0.6, 2, 3.0, 0.32, 8); k.stump(-6.9, -3.6, 0.85, 0.75); k.stump(3.6, -6.4, 0.7, 0.55); k.stump(7.0, 1.0, 0.6, 0.5)
    k.cart(-3.8, -5.9, 62); k.cyl(0.45, 0.42, 3.2, (1.2, -5.6, 0.42), rot=(90, 0, 105), n=9, paint=TIMBER, jitter=0.05); k.cyl(0.36, 0.36, 0.06, (1.24, -5.61, 0.42), rot=(90, 0, 105), n=9, paint=LOGEND)
    return k

def remembrance():
    """The Stone of Remembrance: a broad carved slab among five leaning blades of rock."""
    k = Human('lm_remembrance', 30, GREY); S = Paint('#8e959f', top='#c0c4c8', dark=0.7, blotch=0.3, var='#a39c8e'); C = P('#6c747e', '#7c848c')
    k.prism([(-1.65, -0.1), (1.65, -0.1), (1.35, 3.0), (1.0, 3.35), (0, 3.55), (-1.0, 3.35), (-1.35, 3.0)], -0.45, 0.5, S)
    k.prism([(-1.3, 0.55), (1.3, 0.55), (1.12, 2.85), (0, 3.15), (-1.12, 2.85)], -0.52, -0.3, S)
    for i in range(7): k.box((2.1 - 0.05 * i - (0.5 if i == 0 else 0), 0.06, 0.08), (0, -0.53, 0.72 + i * 0.17), paint=C)
    k.prism([(-0.16, 2.0), (0.16, 2.0), (0.1, 2.5), (0.42, 2.5), (0.36, 2.78), (-0.36, 2.78), (-0.42, 2.5), (-0.1, 2.5)], -0.58, -0.4, C)
    for s in (-1, 1): k.tube([(s * 0.95, -0.52, 2.75), (s * 0.72, -0.52, 2.35), (s * 0.55, -0.52, 2.05), (s * 0.3, -0.52, 1.95)], [0.03, 0.09, 0.08, 0.03], C, n=5); k.tube([(s * 0.95, -0.52, 2.3), (s * 0.75, -0.52, 2.1), (s * 0.6, -0.52, 1.98)], [0.03, 0.07, 0.04], C, n=5)
    # (The blades: base, how tall, how wide, the way its point leans.)
    for x, y, h, w, lean, turn in ((-5.4, -0.6, 4.6, 1.1, 0.5, 20), (-2.6, 2.9, 5.8, 1.9, -0.9, -15), (-2.9, -3.2, 3.4, 1.7, 0.9, 25), (3.4, 2.8, 4.2, 1.9, 0.7, 10), (5.2, -0.8, 6.6, 1.25, -0.15, -12), (5.9, 2.6, 2.2, 0.9, 0.4, 40), (-5.6, 3.0, 2.4, 1.0, -0.4, 0)):
        m = k.mark(); a, d = w / 2, w * 0.27; k.mesh([(-a, -d, -0.2), (a, -d, -0.2), (a * 1.05, d, -0.2), (-a, d, -0.2), (-a * 0.95, -d * 1.1, h * 0.5), (a * 0.98, -d * 1.1, h * 0.55), (a, d, h * 0.55), (-a, d, h * 0.5), (lean * a - a * 0.3, -d * 0.5, h), (lean * a + a * 0.3, -d * 0.3, h * 0.93), (lean * a + a * 0.25, d * 0.5, h * 0.94), (lean * a - a * 0.25, d * 0.5, h * 0.98)],
            [[0, 1, 2, 3], [8, 9, 10, 11]] + [[l + i, l + (i + 1) % 4, l + 4 + (i + 1) % 4, l + 4 + i] for l in (0, 4) for i in range(4)], S)
        k.group(m, rot=(k.r.uniform(-3, 3), k.r.uniform(-3, 3), turn)); k.group(m, loc=(x, y, 0))
    for x, y in ((-1.9, 0.6), (2.0, 0.4), (3.1, 1.6), (-3.2, 1.7), (4.3, -1.6), (-1.7, -3.4)): k.bush(x, y, 0.5)
    for x, y, r in ((1.6, -2.4, 0.4), (-4.5, 1.0, 0.5), (2.4, 4.0, 0.7)): k.rock(r, (x, y, 0), paint=ROCK)
    return k

FIELD_ST = FIELD
GREYSH = Roof('#68645a', '#59564d', '#45423a')  # (old shingles, silvered)
def farm(name, barn_r, house_r, wood=OLDWOOD, wall=PLASTER, crop='pumpkin', leaf=BUSH, glass=PANE, seed=31):
    """Brackwell's (blue), Furlbrow's (weathered shingle and thatch), Yorgen's (all grey, its crop dead on the stalk): the great
    round-shouldered barn, the cottage beside it, and the ploughed field in front inside its broken fence."""
    k = Human(name, seed, FIELD_ST); m = k.mark(); k.barn(tiles=barn_r, wood=wood); k.group(m, rot=(0, 0, 16)); k.group(m, loc=(-4.2, 3.6, 0))
    m = k.mark(); k.cottage(4.0, 3.0, 1.9, house_r, wall, glass=glass); k.group(m, rot=(0, 0, -10)); k.group(m, loc=(4.0, 4.2, 0))
    k.field(-6.4, 6.4, -6.2, -0.6, 7, crop, leaf=leaf, n=13)
    k.fence([(-7.4, -0.2), (-7.4, -3.4)]); k.fence([(-7.2, -5.0), (-5.6, -6.9), (-2.4, -7.2)]); k.fence([(7.4, 1.6), (7.5, -1.6), (7.3, -4.4)]); k.fence([(0.2, 0.6), (3.4, 0.9)])
    k.cart(6.9, -6.2, -52); k.bush(-0.4, 4.6, 0.6); k.bush(6.9, 2.6, 0.5); return k

def saldean():
    """Westfall's great farmhouse: grey planks on boulders, a long thatched roof thick at its edges, one side swept down nearly to
    the ground, a capstone at its point; the well, the privy, haystacks and a broken fence."""
    k = Human('lm_thatch_farm', 32, FIELD_ST); m = k.mark(); D = 5.6; F = -D / 2; TH = THATCH_R
    out = [(-5.6, 0), (3.4, 0), (3.4, 2.7), (0.9, 5.0), (0.2, 5.1), (-5.6, 1.6)]
    k.prism(out, F + 0.1, D / 2 - 0.1, OLDWOOD)
    for i in range(19):  # (its front, plank by plank, up under the roof)
        x = -5.4 + i * 0.48; top = 5.0 - (x - 0.9) * 0.92 if x > 0.9 else 5.0 + (x - 0.5) * 0.58; k.box((0.44, 0.16, max(0.6, top - 0.15)), (x, F, 0), rot=(0, k.r.uniform(-0.8, 0.8), 0), paint=OLDWOOD if i % 3 else PLANK)
    for x, h in ((-5.5, 1.5), (-3.7, 2.6), (-1.7, 3.7), (0.55, 5.0), (3.3, 2.7)): k.box((0.32, 0.36, h), (x, F - 0.05, 0), paint=TIMBER_D)
    k.box((9.1, 0.4, 0.3), (-1.1, F - 0.06, 1.55), paint=TIMBER_D); k.box((5.6, 0.38, 0.26), (0.5, F - 0.06, 2.75), paint=TIMBER_D)
    for x in (-0.7, 1.9): k.window(x, F - 0.05, 1.95 if x < 0 else 1.9, 0.75, 0.6, glass=P('#4a5058', '#6a747c'), frame=TIMBER_D)
    k.box((1.3, 0.36, 1.5), (1.9, F - 0.04, 0.1), paint=TIMBER_D); k.box((1.0, 0.42, 1.35), (1.9, F - 0.05, 0.1), paint=VOID); k.box((1.7, 1.0, 0.18), (1.9, F - 0.6, 0), paint=PLANK)
    for i in range(12): k.rock(0.36, (-5.3 + i * 0.78, F - 0.15, 0), paint=ROCK) if abs(-5.3 + i * 0.78 - 1.9) > 0.7 else None
    # (The thatch: bundles lapped down each slope, a thick rolled edge at the gables.)
    def slope(a, b, rows):
        A, B = Vector((a[0], 0, a[1])), Vector((b[0], 0, b[1])); d = B - A; L = d.length; ang = -math.degrees(math.atan2(d.z, d.x)); up = Vector((-d.z, 0, d.x)).normalized(); up = up if up.z > 0 else -up
        for i in range(rows):
            for j in range(18):
                c = A + d * ((i + 0.5 + k.r.uniform(-0.12, 0.12)) / rows) + up * (0.06 + 0.02 * (rows - i)); y = F - 0.55 + (D + 1.1) * (j + 0.5) / 18; k.box((L / rows * 1.4, (D + 1.1) / 18 * 1.04, 0.34), (c.x, y, c.z + k.r.uniform(-0.05, 0.08)), rot=(0, ang + (5 if B.x > A.x else -5), k.r.uniform(-4, 4)), paint=TH.rows[k.r.randrange(2)])
        for y in (F - 0.6, -F + 0.6): k.tube([A + up * 0.15 + Vector((0, y, 0)), A + d * 0.5 + up * 0.2 + Vector((0, y, 0)), B + up * 0.3 + Vector((0, y, 0))], [0.3, 0.34, 0.36], TH.ridge, n=7)
    slope((-6.3, 1.15), (0.45, 5.05), 7); slope((4.0, 2.05), (0.75, 5.05), 5)
    k.box((0.95, D + 1.5, 0.42), (0.55, 0, 5.05), paint=TH.ridge); k.box((0.9, 0.9, 0.95), (0.55, F - 0.45, 4.75), paint=FIELD.trim, taper=0.8)
    k.group(m, loc=(0.6, 2.6, 0))
    # The well, the privy, the stacks, the ploughed strip.
    k.cyl(0.75, 0.7, 0.75, (-3.0, -3.4, 0), n=10, paint=FIELD.trim); k.cyl(0.55, 0.55, 0.05, (-3.0, -3.4, 0.73), n=10, paint=VOID)
    for s in (-1, 1): k.box((0.18, 0.18, 2.0), (-3.0 + s * 0.7, -3.4, 0), paint=TIMBER)
    m = k.mark(); k.pitched(0.45, 0, 0.45, -1.0, 1.0, BROWN_R, rows=2, over=0.2); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(-3.0, -3.4, 1.95)); k.tube([(-3.7, -3.4, 1.5), (-2.3, -3.4, 1.5)], 0.08, TIMBER_D, n=5)
    k.box((1.1, 1.1, 2.0), (-7.3, -1.2, 0), paint=OLDWOOD); k.box((0.7, 0.1, 1.5), (-7.3, -1.78, 0.1), paint=TIMBER_D); k.box((1.5, 1.6, 0.16), (-7.3, -1.2, 2.05), rot=(12, 0, 0), paint=TIMBER_D)
    H = Paint('#96691a', top='#b8862a', dark=0.65, blotch=0.35)
    for x, y, s in ((6.3, 0.6, 1.0), (7.1, -1.4, 0.8), (5.9, -3.2, 0.9)): k.cyl(0.85 * s, 0.55 * s, 1.0 * s, (x, y, 0), n=9, paint=H, jitter=0.08); k.cyl(0.8 * s, 0.1, 0.95 * s, (x, y, 0.95 * s), n=9, paint=H, jitter=0.06)
    k.field(-1.2, 4.6, -6.6, -2.9, 5, leaf=H, n=5); k.fence([(-7.4, -4.0), (-5.6, -5.8), (-3.4, -6.4)]); k.fence([(6.2, -5.4), (7.6, -3.6)]); return k

def village(name, tiles, wall, glass=PANE, ruined=False):
    """A little market place (Moonbrook's thatch, Pyrewood's and Strahnbrad's shingles): cottages with stone chimneys round a tiered
    fountain, a rail fence before them."""
    k = Human(name, 33, FIELD_ST); st = GREY
    for x, y, a, w in ((-5.4, 2.6, 34, 4.2), (0.2, 5.4, 0, 4.6), (5.6, 2.4, -36, 4.0)): m = k.mark(); k.cottage(w, 3.1, 2.0, tiles, wall, stone=GREY, glass=glass, dormer=x == 0.2, sag=0.3 if ruined else 0.15); k.group(m, rot=(0, 0, a)); k.group(m, loc=(x, y, 0))
    k.cyl(1.9, 1.9, 0.12, (0, -1.0, 0), n=12, paint=st.foot)
    for r, z, h in ((1.45, 0.1, 0.6), (0.8, 1.25, 0.28)): k.cyl(r * 0.92, r, h, (0, -1.0, z), n=12, paint=st.trim); k.cyl(r * 0.84, r * 0.84, 0.04, (0, -1.0, z + h), n=12, paint=P('#3a4a50' if ruined else '#4a90a8', '#6ab0c0' if not ruined else '#4a5c60'))
    k.cyl(0.3, 0.22, 1.2, (0, -1.0, 0.6), n=8, paint=st.trim); k.cyl(0.24, 0.16, 0.7, (0, -1.0, 1.5), n=8, paint=st.trim); k.ball(0.26, (0, -1.0, 2.75), paint=st.trim, sub=1); k.cyl(0.34, 0.16, 0.6, (0, -1.0, 2.05), n=7, paint=st.trim)
    k.fence([(-7.8, -2.4), (-3.4, -4.6)]); k.fence([(3.4, -4.6), (7.8, -2.6)]); k.cart(4.2, -2.0, 70); k.box((0.95, 0.95, 1.9), (-8.3, -0.6, 0), paint=OLDWOOD); k.box((1.3, 1.4, 0.15), (-8.3, -0.6, 1.9), rot=(10, 0, 0), paint=TIMBER_D)
    for x, y in ((-2.6, 3.8), (3.0, 4.2)): k.bush(x, y, 0.5)
    return k

def dalaran():
    """Dalaran's crater under its violet dome, as WoW has it: a solid bubble of violet light, runes burning round its foot, and the
    ruined outer town before it."""
    k = Human('lm_dalaran_dome', 34, GREY); D = Paint('#5a48b8', top='#8a70e0', dark=0.85, blotch=0.35, freq=0.5, smooth=True, glow=('#4030a0', 0.22)); C = (0, 1.6)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=16, radius=6.6); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.2], context='VERTS')
    for v in bm.verts: v.co.z *= 0.98; v.co.x += C[0]; v.co.y += C[1]
    bm.free()  # (the dome itself is only light: `LIGHT`, living.ts; under it the crater, and what's left of the city's spires)
    k.lathe([(6.2, 0.02), (5.2, 0.5), (4.2, 0.62), (3.4, 0.3), (0.02, 0.16)], (*C, 0), 22, Paint('#4a4060', top='#6a5c84', dark=0.7, blotch=0.4, smooth=True))
    for x, y, h, r, t in ((-1.2, 2.6, 3.6, 0.62, 5), (1.5, 2.0, 2.7, 0.55, -7), (0.2, 0.2, 1.7, 0.6, 4), (-2.6, 0.6, 1.3, 0.5, -9), (2.9, 3.4, 1.9, 0.5, 8)): m = k.mark(); k.drum(r, r * 0.88, 0, h, max(3, round(h / 0.5)), n=9); k.lathe([(r * 0.92, 0), (r * 1.2, 0.2), (r * 1.2, 0.36), (r * 0.6, 0.42)], (0, 0, h), 9, GREY.trim); k.group(m, rot=(t * 0.6, t, 0)); k.group(m, loc=(x, y, 0.1))
    R = Paint('#d060e8', dark=1.0, glow=('#c040e0', 0.3))
    for r, w in ((6.9, 0.09), (7.35, 0.07)): k.tube([(C[0] + math.cos(i / 40 * math.tau) * r, C[1] + math.sin(i / 40 * math.tau) * r, 0.06) for i in range(41)], w, R, n=4)
    for i in range(16):
        a = i / 16 * math.tau; m = k.mark()
        if i % 4 == 0: k.tube([(math.cos(j / 10 * math.tau) * 0.6, math.sin(j / 10 * math.tau) * 0.6, 0.07) for j in range(11)], 0.06, R, n=4); k.box((0.9, 0.08, 0.06), (0, 0, 0.04), paint=R)
        else: k.box((0.1, 0.42, 0.06), (0, 0, 0.04), rot=(0, 0, 20), paint=R); k.box((0.34, 0.1, 0.06), (0.05, 0.1, 0.04), rot=(0, 0, 40), paint=R)
        k.group(m, rot=(0, 0, math.degrees(a))); k.group(m, loc=(C[0] + math.cos(a) * 7.12, C[1] + math.sin(a) * 7.12, 0))
    W = P('#8a5cc8', '#b890f0', 0.9)
    for i in range(14): a = i / 14 * math.tau; k.ball(0.09, (C[0] + math.cos(a) * 2.6, C[1] + math.sin(a) * 2.6, 6.1), paint=R, sub=0)
    # (The broken houses: stubs of grey wall at a corner, a fallen beam or two, a stump of chimney.)
    for x, y, a, s in ((-6.6, -4.8, 20, 1.0), (-2.7, -7.2, -8, 0.9), (3.0, -7.2, 12, 1.0), (6.8, -4.6, -24, 1.0)):
        m = k.mark(); k.box((3.0, 2.4, 0.18), (0, 0, 0), paint=GREY.foot); k.wall((-1.5, 1.1), (1.5, 1.1), 0.1, 1.9, 3, 4, thick=0.4); k.wall((-1.5, -1.1), (-1.5, 1.1), 0.1, 1.2, 2, 3, thick=0.4); k.wall((1.5, 1.1), (1.5, 0.1), 0.1, 0.8, 1, 2, thick=0.4)
        k.box((0.8, 0.7, 2.7), (1.0, 1.0, 0), paint=GREY.tones[1], taper=0.9); k.box((0.2, 2.8, 0.2), (0.2, -0.1, 0.9), rot=(-30, 0, 14), paint=TIMBER_D); k.box((0.2, 2.2, 0.2), (-0.7, -0.4, 0.2), rot=(6, 0, 60), paint=TIMBER_D)
        for i in range(5): z = k.r.uniform(0.2, 0.45); k.box((z * 1.3, z, z), (k.r.uniform(-1.6, 1.6), k.r.uniform(-1.5, 0.6), 0.1), rot=(k.r.uniform(-25, 25), 0, k.r.uniform(0, 180)), paint=GREY.tones[i % 3])
        k.group(m, rot=(0, 0, a), scale=s); k.group(m, loc=(x, y, 0))
    return k

ALL = {
    'watchtower': tower, 'stonewatch': lakekeep, 'tiragarde': seafort, 'fenris': islekeep, 'hearthglen': hearthglen, 'light': lighthouse, 'stones': remembrance,
    'azora': lambda: magetower('lm_azora', BLUE_R, GREY), 'ilgalar': lambda: magetower('lm_ilgalar', RED_R, GREY, Paint('#a040e0', dark=1.0, glow=('#8030c0', 0.3))),
    'mine': lambda: minehead('lm_mine_house', RED_R), 'mine_brown': lambda: minehead('lm_mine_house_brown', BROWN_R),
    'saw': lambda: sawmill('lm_sawmill', BLUE_R), 'saw_red': lambda: sawmill('lm_sawmill_red', RED_R), 'saw_brown': lambda: sawmill('lm_sawmill_brown', BROWN_R),
    'farm': lambda: farm('lm_pumpkin_farm', BLUE_R, BLUE_R), 'farm_old': lambda: farm('lm_old_farm', GREYSH, THATCH_R, leaf=EARTH), 'farm_grey': lambda: farm('lm_grey_farm', GREYSH, BROWN_R, wall=OLDWOOD, crop='dead', leaf=Paint('#6e6a34', top='#96904a', dark=0.7), glass=VOID),
    'farm_red': lambda: farm('lm_red_farm', RED_R, RED_R), 'stromgarde': lambda: islekeep('lm_stromgarde', GREY),
    'saldean': saldean, 'village': lambda: village('lm_moonbrook', THATCH_R, OLDWOOD), 'village_grey': lambda: village('lm_pyrewood', DARK_R, PLASTER, ruined=True), 'dalaran': dalaran,
}
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
