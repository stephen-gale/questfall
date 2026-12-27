# Eversong Woods' landmarks, each from its own WoW picture (docs/environment.md; the places: scripts/wow-maps/newlands/marks.txt):
# the Sunspire over its red-eyed pylons, Falthrien Academy and Duskwither Spire hung in the air on their dishes, the Shrine of
# Dath'Remar, the Ruins of Silvermoon, the three sanctums, Sunsail Anchorage's tower and quay, Saltheril's party, Fairbreeze
# Village, the Farstrider Retreat, Thuron's Livery, the runestones, the Scorched Grove and Living Wood, and the Amani's two villages.
#
#   python scripts/blender/lm_eversong.py <out dir> [name ...]
from quelkit import *
from lm_horde import TROLL
ST = Stone('#b8a486', '#ac9878', '#c6b294', '#d2bc9a', '#8e765e', '#6e5a48')
T = LIVE; R = RUIN
SCORCH = Paint('#1e1814', top='#3a2e26', dark=0.6, blotch=0.4, var='#2a201a', smooth=True); CHAR = P('#2a221e', '#3c322a', 0.7, 0.3); PALEBARK = Paint('#b8a284', top='#dcc8a8', dark=0.55, blotch=0.25, var='#a48e70', smooth=True); RUNE = lit('#5088ff', '#2858e8', 0.42); RUNESTONE = Paint('#2e2826', top='#4c423c', dark=0.6, blotch=0.35, var='#382f2b', smooth=True)
WATERG = Paint('#4c9c98', top='#64b4ac', dark=1.0, blotch=0); THATCH = Paint('#2e4a24', top='#547038', dark=0.5, blotch=0.4, var='#3c5a2a'); LOGR = P('#74402a', '#915438', 0.66, 0.35, var='#633422'); LOGD = P('#4c2c20', '#623a2a', 0.7, 0.3); IVORYT = Paint('#c0ac8c', top='#e6d8ba', dark=0.6, blotch=0.25)

def sunspire(n):
    """Sunstrider Isle's spire: a tall leaning trunk of a tower out of a round red-roofed hall, platforms hung about its head, steps up to it
    between four red-eyed pylons."""
    k = Quel(n, 301, ST); k.round(T, 0, 2.4, 3.1, 2.5, doors=(0,), clere=0.45, dome=0.3); k.lathe([(1.7, 3.6), (1.75, 4.1), (1.6, 4.2)], (0, 2.4, 0), 18, T.glass)
    rr = lambda z: 1.62 - 0.62 * min(1, (z - 4) / 4.6) + (0.5 * max(0, (z - 8.6) / 1.4)); k.lathe([(1.62, 4.1), (1.34, 5.4), (1.12, 7.0), (1.0, 8.6), (1.25, 9.4), (1.6, 10.0)], (0, 2.4, 0), 18, T.wall); k.curls(0, 2.4, 4.4, lambda z: rr(z) + 0.04, 5, 4.2, 1.6, wide=0.08)
    k.ring(1.72, 4.1, 0.2, (0, 2.4), n=18, paint=T.gold); k.lathe([(1.45, 9.5), (1.75, 9.85), (1.72, 10.05), (1.3, 10.1)], (0, 2.4, 0), 18, T.trim); k.lantern_top(T, 0, 2.4, 10.05, 1.25, 0.72)
    for a, z, r in ((205, 9.4, 0.72), (-28, 9.9, 0.62), (80, 9.0, 0.6)): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); k.dish(c * 2.4, 2.4 + s * 2.4, z, r, T, 0.8, rail=a != 205); k.tube([(c * 1.2, 2.4 + s * 1.2, z - 0.15), (c * 2.0, 2.4 + s * 2.0, z - 0.1)], 0.16, T.wall, n=6)
    k.lantern_top(T, 2.4 * math.cos(math.radians(205)), 2.4 + 2.4 * math.sin(math.radians(205)), 9.45, 0.62, 0.42); k.dish(4.4, 0.8, 6.0, 0.55, T, 0.9)
    k.flagged(5.6, 0, 1.6, FOOT, 26, 0.06); [k.box((6.4 - 0.5 * i, 0.5, 0.17 * (4 - i)), (0, -3.3 + 0.42 * (4 - i) * -1 + 1.7, 0), paint=ST.tones[i % 3]) for i in range(4)]
    for x, y in ((-4.6, -4.6), (4.6, -4.6), (-3.6, -7.2), (3.6, -7.2)): k.pylon(x, y, 0.95, 90 if x < 0 else -90)
    [k.clipped(x, y, i % 3, 0.8) for i, (x, y) in enumerate(((-4.6, 1.2), (4.9, 1.8), (-5.4, 3.0), (5.2, 3.8), (-2.6, -1.9), (2.6, -1.9)))]; k.crook(-2.3, -5.6, 1, 0); k.crook(2.3, -5.6, 1, 180); return k

STONEDR = P('#8c7c6a', '#a69480', 0.66, 0.25, var='#7e6e5e'); STONEDD = P('#5e5246', '#766858', 0.7, 0.25)

def dathremar(n):
    """The Shrine of Dath'Remar: a stone shaft in a crown of carved leaves, its hooded head set with red glass, on a wide paved round; a
    small plaque before it."""
    k = Quel(n, 302, ST); S, D = STONEDR, STONEDD; C = (0, 0.6)
    k.lathe([(6.0, 0), (5.9, 0.34), (5.6, 0.42)], (0, 0, 0), 14, S); k.basin([(5.2, 0.4), (5.2, 0.46), (4.9, 0.46), (4.9, 0.4)], (0, 0, 0), 28, D); k.basin([(2.9, 0.4), (2.9, 0.46), (2.7, 0.46), (2.7, 0.4)], (0, 0, 0), 24, D)
    for i in range(6):
        a = i / 6 * math.tau; m = k.mark(); k.tube(spline([(2.9, 0, 0.44), (3.5, 0.6, 0.44), (4.3, 0.5, 0.44), (4.4, -0.2, 0.44), (3.8, -0.4, 0.44)], 3), 0.075, D, n=4, flat=(1, 0.5)); k.group(m, rot=(0, 0, math.degrees(a))); k.disc(0.24, (math.cos(a + 0.5) * 3.9, math.sin(a + 0.5) * 3.9, 0.47), n=8, paint=GLASS)
    k.lathe([(1.9, 0.4), (1.7, 0.62), (1.2, 0.66)], (*C, 0), 16, S)
    for i in range(8): m = k.mark(); k.prism([(-0.5, 0), (0.5, 0), (0.62, 1.3), (0.3, 1.75), (0, 2.0), (-0.3, 1.75), (-0.62, 1.3)], -1.36, -0.8, D); k.prism([(-0.3, 0.25), (0.3, 0.25), (0.36, 1.2), (0, 1.7), (-0.36, 1.2)], -1.44, -1.3, S); k.at(m, *C, 0.6, i * 45)
    k.lathe([(1.0, 0.6), (0.92, 2.4), (0.72, 4.2), (0.78, 4.5)], (*C, 0), 14, S); k.curls(*C, 2.0, lambda z: 0.97 - 0.12 * (z - 2.2), 4, 2.4, 1.1, D, 0.07); k.lathe([(0.85, 4.35), (0.98, 4.55), (0.8, 4.7)], (*C, 0), 14, D)
    k.box((1.35, 1.35, 1.4), (C[0], C[1], 4.65), paint=S, taper=1.08, bevel=0.1)
    for a in (0, 90, 180, 270): m = k.mark(); k.prism([(-0.16, 0.2), (0, 0.05), (0.16, 0.2), (0.34, 0.7), (0.14, 0.85), (0, 1.15), (-0.14, 0.85), (-0.34, 0.7)], -0.82, -0.6, GLASS); [k.tube(spline([(q * 0.2, -0.76, 0.15), (q * 0.52, -0.78, 0.45), (q * 0.46, -0.78, 0.9), (q * 0.2, -0.78, 1.15)], 3), 0.055, D, n=4) for q in (-1, 1)]; k.at(m, *C, 4.75, a)
    k.prism([(-1.0, 0), (1.0, 0), (0.72, 0.5), (0, 0.72), (-0.72, 0.5)], C[1] - 0.95, C[1] + 0.95, D); k.group(len(k.parts) - 1, loc=(0, 0, 6.05)); k.box((0.34, 0.12, 0.4), (0, -1.6, 0.75), rot=(-20, 0, 0), paint=PARCH); k.box((0.5, 0.3, 0.35), (0, -1.55, 0.42), paint=S)
    [k.crook(s * 5.0, -2.6, 0.9, 0 if s < 0 else 180) for s in (-1, 1)]; [k.clipped(x, y, 0, 0.75) for x, y in ((-4.8, 3.2), (4.8, 3.2))]; return k

def falthrien(n):
    """Falthrien Academy: a hall of study hung over the water under a great scalloped ochre roof, a colonnaded floor below it, ramps winding
    down by lesser dishes and arches, a slim turret by its side."""
    k = Quel(n, 303, ST); C = (0.4, 1.6); X, Y = C
    k.lathe([(0.05, 0.3), (0.4, 0.9), (0.9, 1.25), (2.6, 1.75), (3.4, 2.2), (3.45, 2.5), (3.2, 2.55)], (X, Y, 0), 22, T.dome); k.lathe([(3.42, 2.3), (3.6, 2.45), (3.4, 2.66), (3.0, 2.62)], (X, Y, 0), 22, T.trim); k.disc(3.05, (X, Y, 2.64), n=22, paint=T.foot)
    k.lathe([(1.25, 2.6), (1.15, 4.6)], (X, Y, 0), 16, T.wall); k.hole(Y - 1.3, 0.9, 1.6, X, 2.65, 0.4, GLASS, 0.3); k.arch(Y - 1.42, Y - 1.1, 0.9, 1.6, 0.14, T.gold, X, 2.65, 0.4)
    for i in range(8): a = (i + 0.5) / 8 * math.tau; c, s = math.cos(a), math.sin(a); k.lathe([(0.26, 0), (0.15, 0.5), (0.12, 1.2), (0.24, 1.75)], (X + c * 2.8, Y + s * 2.8, 2.64), 7, T.wall); k.cyl(0.18, 0.18, 0.1, (X + c * 2.8, Y + s * 2.8, 3.2), n=7, paint=T.curl)
    k.lathe([(2.4, 4.3), (3.1, 4.45), (3.25, 4.7), (3.0, 4.78)], (X, Y, 0), 22, T.trim); k.lathe([(1.6, 4.7), (2.0, 5.3), (2.5, 5.7), (2.55, 6.1), (2.2, 6.15)], (X, Y, 0), 20, T.dome); k.lathe([(2.5, 5.95), (2.65, 6.08), (2.5, 6.24), (2.0, 6.2)], (X, Y, 0), 20, T.trim)
    k.lantern_top(T, X, Y, 6.15, 2.35, 1.05)
    # The turret, on its own dish and pier.
    k.lathe([(1.1, 0), (0.85, 0.5), (0.62, 1.4), (0.55, 3.2), (0.7, 3.6)], (-4.6, 2.6, 0), 12, T.wall); k.curls(-4.6, 2.6, 2.6, lambda z: 0.72 - 0.05 * z, 4, 0.6, 1.4, wide=0.07); k.dish(-4.6, 2.6, 4.0, 1.25, T, 0.4); [k.lathe([(0.12, 0), (0.08, 0.7), (0.13, 1.1)], (-4.6 + math.cos(a) * 0.72, 2.6 + math.sin(a) * 0.72, 4.05), 6, T.wall) for a in (0.5, 1.75, 3.0, 4.26, 5.5)]; k.lathe([(0.75, 5.1), (0.98, 5.3), (0.86, 6.1), (0.5, 7.0), (0.03, 7.5)], (-4.6, 2.6, 0), 10, T.trim); k.lathe([(1.0, 5.22), (1.04, 5.34), (0.9, 5.42)], (-4.6, 2.6, 0), 10, T.gold)
    # The way up: dishes, ramps and arches from the front round to the floor.
    k.dish(-3.6, -3.6, 1.0, 1.7, T, 0.5, rail=True); k.dish(2.9, -4.4, 0.7, 1.35, T, 0.45, rail=True)
    def ramp(pts, w=0.95): k.fin(pts, [w] * 3, [0.16] * 3, T.foot, side=(0.5, -0.8, 0)); [k.tube([(x + q * 0.42, y - q * 0.3, z + 0.1) for x, y, z in spline(pts, 3)], 0.07, T.trim, n=4) for q in (-1, 1)]
    ramp([(-2.6, -2.6, 1.1), (-1.6, -2.0, 1.7), (-1.0, -1.2, 2.6)]); ramp([(1.9, -3.7, 0.78), (0.0, -4.4, 0.75), (-2.2, -4.2, 1.05)]); ramp([(3.6, -5.6, 0.0), (3.4, -5.3, 0.3), (3.1, -4.9, 0.7)], 1.2)
    for x, y, z, t in ((-2.0, -2.3, 1.5, 40), (0.2, -4.4, 0.8, 8), (3.9, 0.2, 4.6, 80)): m = k.mark(); k.hoop((0, 0, 0.9), 0.95, 0.12, T.trim, 90, 0, 0, 180, 9); [k.lathe([(0.14, 0), (0.09, 0.9)], (q * 0.95, 0, 0), 6, T.wall) for q in (-1, 1)]; k.lathe([(0.1, 0), (0.16, 0.18), (0.02, 0.6)], (0, 0, 1.85), 6, T.gold); k.at(m, x, y, z, t)
    k.lathe([(0.02, 0), (0.24, 0.5), (0.02, 1.3)], (3.0, -4.6, 0.9), 6, GREENC); k.boulders([(5.4, 3.6, 0, 1.6, 1.9), (6.6, 2.2, 0, 1.1, 1.3), (-6.4, 3.8, 0, 1.0, 1.2), (4.2, 4.9, 0, 1.3, 2.4)], STONEB); k.disc(1.6, (X, Y, 0.09), n=16, paint=lit('#58c8d8', '#2888a0', 0.2)); k.basin([(1.75, 0), (1.72, 0.22), (1.55, 0.22), (1.5, 0)], (X, Y, 0), 16, FOOT); k.crook(5.0, -5.6, 1, 180); return k

def silvermoonruin(n):
    """The Ruins of Silvermoon: a great hall fallen dark, moss up its walls, the golden Huntress of the Sun on her broken mosaic, columns with
    snapped wings, a rent through the paving where the Scar runs."""
    k = Quel(n, 304, ST); k.round(R, -4.4, 3.4, 4.0, 3.2, turn=-8, doors=(0,), clere=0.7, dome=0.24); k.lathe([(1.6, 0), (1.8, 0.35), (1.2, 0.9), (0.4, 1.1)], (-4.4, 3.4, 5.0), 14, R.trim); k.hoop((-4.4, 3.4, 5.4), 2.1, 0.1, R.gold, 0, 0, 20, 250)
    for s in (-1, 1): k.fin([(-4.4 + s * 1.0, 3.4, 5.8), (-4.4 + s * 1.5, 3.4, 6.6), (-4.4 + s * 1.2, 3.4, 7.5)], [0.4, 0.5, 0.03], [0.2, 0.18, 0.02], R.trim)
    k.lathe([(2.4, 3.2), (2.9, 3.55), (2.9, 3.8), (2.4, 3.85)], (-0.4, 4.6, 0), 16, R.trim); k.lathe([(2.3, 0), (2.1, 3.3)], (-0.4, 4.8, 0), 16, R.wall)
    # Her statue, bow raised, on the cracked mosaic.
    G = P('#a8762a', '#d8a848', 0.6, 0.25, var='#94641f'); x, y = 4.6, -1.8; k.flagged(3.0, x, y, R.foot, 18, 0.08); k.basin([(2.6, 0.12), (2.6, 0.18), (2.3, 0.18), (2.3, 0.12)], (x, y, 0), 24, OCH); k.disc(2.2, (x, y, 0.15), n=20, paint=P('#8a3a26', '#a04c34', 0.8, 0.3)); [k.tube(spline([(x + math.cos(a) * 0.5, y + math.sin(a) * 0.5, 0.17), (x + math.cos(a + 0.5) * 1.2, y + math.sin(a + 0.5) * 1.2, 0.17), (x + math.cos(a + 0.2) * 2.0, y + math.sin(a + 0.2) * 2.0, 0.17)], 3), 0.09, OCH, n=4, flat=(1, 0.4)) for a in (i * 0.785 for i in range(8))]
    m = k.mark(); [k.tube([(q * 0.22 + 0.1 * (q > 0), q * -0.16, 0), (q * 0.22, q * -0.1, 0.75), (q * 0.14, 0, 1.5)], [0.15, 0.17, 0.21], G, n=8) for q in (-1, 1)]; [k.cyl(0.2, 0.2, 0.16, (q * 0.22, q * -0.12, 0.62), n=8, paint=OCH) for q in (-1, 1)]; k.lathe([(0.36, 1.35), (0.24, 1.7), (0.3, 2.1), (0.2, 2.35)], (0, 0, 0), 10, G); k.ball(0.2, (0, -0.02, 2.58), scale=(0.9, 1, 1.15), paint=G, sub=2); [k.fin([(q * 0.15, 0, 2.62), (q * 0.42, 0.06, 2.82)], [0.12, 0.02], [0.05, 0.02], G) for q in (-1, 1)]
    k.tube([(0.26, 0, 2.2), (0.62, -0.1, 2.6), (0.9, -0.15, 3.05)], [0.1, 0.085, 0.07], G, n=6); k.tube([(-0.26, 0, 2.2), (-0.62, 0.02, 2.4), (-0.12, -0.2, 2.62)], [0.1, 0.09, 0.07], G, n=6); [k.ball(0.18, (q * 0.3, 0, 2.2), scale=(1.2, 1, 0.8), paint=OCH, sub=1) for q in (-1, 1)]
    k.tube(spline([(0.35, -0.15, 4.0), (0.85, -0.15, 3.75), (0.98, -0.15, 3.05), (1.35, -0.15, 2.45), (1.2, -0.15, 1.95)], 3), [0.03, 0.06, 0.08, 0.06, 0.03], G, n=5); k.at(m, x, y, 0.12, -14, 1.25)
    for x0, y0, h, w in ((2.0, 3.6, 2.6, 1), (3.6, 4.2, 2.9, 0), (5.4, 4.0, 2.7, 1), (7.0, 3.0, 2.2, 0), (7.4, 1.2, 2.8, 1)):
        k.lathe([(0.55, 0), (0.46, 0.35), (0.36, 0.6), (0.32, h), (0.44, h + 0.2)], (x0, y0, 0), 10, R.wall); k.cyl(0.4, 0.4, 0.14, (x0, y0, h * 0.62), n=10, paint=R.trim); k.curls(x0, y0, h * 0.6, lambda z: 0.38, 2, 0.6, 1.0, R.curl, 0.06); k.wing(x0, y0, h + 0.15, 1.7 if w else 0.8, 1 if x0 > 4.5 else -1, R)
    k.rubble([(-0.6, -2.0, 0.4), (1.9, -3.8, 0.5), (0.0, 0.6, 0.45), (-1.4, -4.8, 0.35), (2.2, 0.8, 0.5), (3.4, 6.0, 0.6), (-8.4, 0.6, 0.5)], R)
    k.pylon(-3.8, -5.0, 0.8, -60, R); m = k.mark(); k.lathe([(0.46, 0), (0.34, 0.5), (0.32, 2.8)], (0, 0, 0), 9, R.wall); k.group(m, rot=(88, 0, 34)); k.group(m, loc=(-6.4, -3.4, 0.35)); k.creeper([(-7.8, 1.6, 0.4, 0.6, 1.3), (-1.4, 1.6, 0.3, 0.55, 1.2), (-5.4, -0.9, 0.2, 0.45, 0.8), (2.2, 4.2, 0.2, 0.4, 0.8), (6.6, 3.6, 0.2, 0.4, 0.9), (0.9, 6.4, 0.6, 0.8, 1.6), (-2.6, 6.8, 1.0, 0.9, 1.6)]); k.clipped(-7.2, -1.4, 2, 0.9, IVY); k.clipped(-1.4, -0.9, 0, 0.9); return k

def sanctum(n, seed, door, look=LIVE, bed='flowers', ruined=False):
    k = Quel(n, seed, ST); L = Look(look.wall, look.dome, look.vein, look.trim, look.gold, look.glass, look.curl, look.foot, look.ivy, door); k.sanctum(L, 0, 1.0, ruined=ruined); k.orrery(0, 1.0, 6.6, 0.82, L)
    return k, L
def bloodsanctum_north(n):
    """The North Sanctum: its door a curtain of green light, twisted roots, a crook lamp and a paved walk before it."""
    k, L = sanctum(n, 305, CYANP); [k.tube(spline([(x, y, 0), (x + s * 0.3, y, 1.0), (x + s * 0.2, y - 0.1, 1.9), (x + s * 0.8, y - 0.1, 2.3), (x + s * 1.0, y - 0.1, 1.8), (x + s * 0.7, y - 0.1, 1.6)], 3), [0.24, 0.2, 0.16, 0.12, 0.08, 0.02], PALEBARK, n=6) for x, y, s in ((5.0, -5.4, 1), (4.4, -5.0, -1), (5.6, -5.6, -1), (-5.6, -5.2, -1))]; k.crook(-4.4, -5.6, 1, 0); k.crook(6.6, -4.4, 1, 180); k.creeper([(-4.7, -2.4, 0.2, 0.5, 0.8), (4.8, -1.6, 0.2, 0.5, 0.8)], CYP); return k
def bloodsanctum_west(n):
    """The West Sanctum: violet light in its door, a floating dish at its shoulder, the tide's wrack about its steps."""
    k, L = sanctum(n, 306, VIOLETP); k.dish(5.6, 1.6, 3.4, 1.0, T, 0.6); k.dish(-5.4, 2.6, 4.6, 0.7, T, 0.7); k.fin([(4.2, 1.4, 3.6), (5.0, 1.5, 3.45)], [0.7, 0.7], [0.14] * 2, T.foot, side=(0, 1, 0)); k.rails([(-6.4, -4.0), (-5.0, -5.4), (-3.2, -6.0)]); k.clipped(4.8, -4.4, 1, 0.95); k.clipped(-4.9, -3.2, 0, 1.0); k.crook(2.9, -6.0, 1, 180); [k.lathe([(0.1, 0), (0.26, 0.3), (0.3, 0.7), (0.05, 1.2)], (x, y, 0), 6, lit('#b060ff', '#7038d0', 0.3)) for x, y in ((3.9, -5.0), (-3.0, -5.2))]; return k
def bloodsanctum_east(n):
    """The East Sanctum, fallen: no light in its door, moss on its brow, a dead tree and torches where the Dead Scar runs by it."""
    D = Look(P('#a89478', '#c4b090', 0.66, 0.28, var='#94826a'), REDD, GO, glass=R.glass, foot=P('#9a8a74', '#b2a28a', 0.66, 0.3)); k = Quel(n, 307, ST); k.sanctum(D, 0, 1.0, ruined=True)
    k.creeper([(-3.4, -1.6, 1.4, 0.55, 0.6), (3.5, -1.2, 1.5, 0.6, 0.5), (-2.6, -2.0, 4.5, 0.6, 0.4), (2.9, -1.6, 4.5, 0.5, 0.4), (-4.4, -2.6, 0.2, 0.6, 0.7), (4.6, -2.2, 0.2, 0.6, 0.7), (0.8, -4.2, 3.0, 0.3, 0.6)]);
    k.tree(-5.8, -1.0, 4.6, 20, PALEBARK, 7); [k.torch(x, y, 1.5) for x, y in ((-4.8, 1.0), (5.4, -0.6))]; k.boulders([(6.2, 2.6, 0, 1.2, 1.4), (-6.0, 3.0, 0, 1.0, 1.0)], STONEB); [k.skull(x, y, 0.05, 0.22, t) for x, y, t in ((3.6, -6.0, 30), (-3.0, -5.6, -40))]; [k.tube([(x, y, 0.1), (x + 0.4, y + 0.3, 0.16)], 0.05, BONE_, n=4) for x, y in ((1.6, -6.4), (-1.2, -6.2), (4.4, -5.4))]; return k
SHORE = Paint('#a88c5c', top='#c2a672', dark=0.85, blotch=0.3)
BONE_ = P('#cfc4a6', '#e4dabe')

def ship(k, x, y, s, turn, hull, sail, sunk=0.0, tilt=0):
    """A high elves' boat: a red hull swept up to a curled prow, one ribbed sail."""
    m = k.mark(); N = 9; v = []; f = []
    for i in range(N): t = i / (N - 1); X = -3.0 + 6.0 * t; w = 0.95 * math.sin(math.pi * (0.12 + 0.76 * t)) ; zt = 0.75 + 1.2 * (2 * t - 1) ** 4 + 0.3 * t; v += [(X, -w, zt), (X, -w * 0.72, 0.15), (X, 0, -0.25), (X, w * 0.72, 0.15), (X, w, zt), (X, w * 0.8, zt - 0.12), (X, -w * 0.8, zt - 0.12)]
    k.mesh(v, [[i * 7 + a, i * 7 + (a + 1) % 7, i * 7 + 7 + (a + 1) % 7, i * 7 + 7 + a] for i in range(N - 1) for a in range(7)] + [list(range(7))[::-1], list(range((N - 1) * 7, N * 7))], hull)
    k.tube(spline([(2.9, 0, 1.9), (3.6, 0, 2.6), (3.4, 0, 3.3), (2.9, 0, 3.1)], 3), [0.22, 0.18, 0.1, 0.03], T.gold, n=6); k.cyl(0.13, 0.08, 4.8, (0.2, 0, 0.4), n=7, paint=TIMBER); k.tube([(-2.6, 0, 1.6), (0.2, -0.05, 3.2), (2.2, 0, 5.0)], [0.05, 0.08, 0.05], TIMBER, n=5); pts = [(-2.5, 0.1, 1.7), (0.1, 0.35, 1.5), (0.3, 0.3, 3.2), (2.1, 0.05, 4.9)]
    k.mesh([(x, y + d, z) for d in (0, 0.05) for x, y, z in ((-2.5, 0, 1.65), (-1.1, 0.3, 1.35), (0.3, 0.1, 1.3), (1.2, 0.35, 2.7), (2.15, 0, 4.9), (0.2, 0.1, 3.25))], [[0, 1, 2, 5], [5, 2, 3, 4], [11, 8, 7, 6], [10, 9, 8, 11]], sail); [k.tube([(-2.5 + 4.65 * t, 0.05, 1.68 + 3.2 * t), (0.3 + 0.9 * t, 0.2, 1.3 + 1.4 * t)], 0.035, T.gold, n=4) for t in (0.2, 0.45, 0.7)]
    k.group(m, rot=(tilt, 0, turn), scale=s); k.group(m, loc=(x, y, -sunk))
def sunsail(n):
    """Sunsail Anchorage: the harbour tower, its stair winding round it to a domed lantern floor, a curling crane arm; the quay with its
    mooring stones, one red-hulled ship at rest and the Wretched's wreck, its green sail torn, sunk by it."""
    k = Quel(n, 308, ST); C = (0.6, 3.6); X, Y = C; SEA = P('#1e5a50', '#2c7466', 0.8, 0.25)
    k.lathe([(2.6, 0), (2.5, 0.4), (2.0, 0.9), (1.7, 3.6), (1.9, 3.9)], (X, Y, 0), 18, T.wall); k.lathe([(1.35, 3.8), (1.2, 6.2), (1.45, 6.5)], (X, Y, 0), 16, T.wall)
    st = [(X + math.cos(a) * 2.35 * (1 - 0.018 * i), Y + math.sin(a) * 2.35 * (1 - 0.018 * i), 0.5 + 0.44 * i) for i, a in enumerate(math.radians(-60 - 36 * i) for i in range(13))]
    [k.fin([a, b], [1.05, 1.05], [0.24, 0.24], T.foot, side=(a[0] - X, a[1] - Y, 0), n=1) for a, b in zip(st, st[1:])]
    k.tube([(X + (x - X) * 1.2, Y + (y - Y) * 1.2, z + 0.28) for x, y, z in st], 0.13, T.trim, n=5); [k.lathe([(0.09, 0), (0.13, 0.2), (0.02, 0.65)], (X + (x - X) * 1.2, Y + (y - Y) * 1.2, z + 0.36), 6, T.curl) for x, y, z in st[::2]]
    for i in range(6): a = i / 6 * math.tau + 0.3; k.lathe([(0.2, 0), (0.12, 1.0), (0.2, 1.7)], (X + math.cos(a) * 1.5, Y + math.sin(a) * 1.5, 6.3), 7, T.wall)
    k.lathe([(1.5, 6.1), (1.95, 6.35), (1.7, 6.5)], (X, Y, 0), 16, T.trim); k.shallow(T, X, Y, 7.95, 2.15, 0.62); k.ball(0.34, (X, Y, 7.0), paint=VIOLETP, sub=2); k.hole(Y - 2.2, 1.2, 2.2, X, 0.4, 0.6, T.door, 0.5); k.arch(Y - 2.5, Y - 1.9, 1.2, 2.2, 0.18, T.gold, X, 0.4, 0.6)
    k.tube(spline([(X - 1.5, Y - 0.4, 4.6), (X - 3.0, Y - 0.8, 4.9), (X - 4.0, Y - 1.0, 5.8), (X - 4.8, Y - 1.1, 5.7), (X - 4.7, Y - 1.1, 5.1)], 4), [0.34, 0.3, 0.24, 0.18, 0.05], T.trim, n=7, flat=(1.3, 0.8))
    k.pool(0, -6.0, 9.4, 3.9, WATERG, SHORE, 1.0)
    k.box((16.6, 1.7, 0.62), (0, -1.6, 0), paint=T.foot); k.box((16.8, 0.34, 0.2), (0, -2.35, 0.56), paint=T.trim)
    for x in (-6.4, 0.6, 7.0): k.lathe([(1.15, 0), (1.15, 0.6), (0.95, 0.8)], (x, -2.7, 0), 12, T.foot); k.lathe([(1.17, 0.5), (1.2, 0.62), (1.0, 0.72)], (x, -2.7, 0), 12, T.trim)
    for x in (-6.4, 7.0): k.lathe([(0.34, 0), (0.26, 0.7), (0.42, 0.85), (0.3, 1.1), (0.03, 1.3)], (x, -2.7, 0.78), 9, T.wall); k.cyl(0.32, 0.32, 0.18, (x, -2.7, 1.32), n=8, paint=LAMPB)
    ship(k, 4.4, -5.0, 0.92, 8, P('#8e2a20', '#a83c2c', 0.6, 0.25), P('#3c3a38', '#524e4a', 0.85, 0.2)); ship(k, -3.6, -6.2, 0.98, 196, P('#5c2a22', '#74382c', 0.6, 0.3), SEA, 0.55, 26); k.tube([(-1.4, -4.6, 0), (-0.3, -4.2, 2.6)], [0.17, 0.12], TIMBER, n=6); [k.crook(x, -1.4, 0.95, t) for x, t in ((-3.2, 0), (3.6, 180))]; k.crates([(5.4, -1.2, 0.7, 14), (6.1, -1.5, 0.5, 40)]); k.keg(-5.0, -1.3, 0.4); k.pylon(-5.6, 2.0, 0.8, 120); return k

def hutstilts(k, x, y, s, turn, thatch, legs=4):
    """A murloc's hut: a bulbous thatch pulled over a ball of sticks on crooked stilts."""
    m = k.mark(); W = P('#5a4630', '#74603f', 0.68, 0.35); [k.tube([(math.cos(a) * 0.85, math.sin(a) * 0.85, 0), (math.cos(a) * 0.6, math.sin(a) * 0.6, 0.7), (math.cos(a) * 0.72, math.sin(a) * 0.72, 1.3)], 0.1, W, n=5) for a in (i / legs * math.tau + 0.6 for i in range(legs))]; k.cyl(0.95, 0.9, 0.16, (0, 0, 1.2), n=9, paint=W); k.lathe([(0.7, 1.3), (0.82, 1.7), (0.7, 2.1)], (0, 0, 0), 9, P('#8a6c40', '#a4844e', 0.7, 0.35)); k.hole(-0.86, 0.6, 0.62, 0, 1.4, 0.05, VOID, 0.3)
    k.lathe([(1.08, 1.98), (1.12, 2.15), (0.95, 2.6), (0.6, 2.95), (0.2, 3.1), (0.03, 3.3)], (0, 0, 0), 11, thatch, wob=lambda i, r, z: (r * (1.0 + 0.07 * (i % 2)), z - 0.12 * (i % 2) * (z < 2.1))); k.tube([(0, 0, 3.1), (0.06, 0, 3.6)], [0.07, 0.02], W, n=4); k.at(m, x, y, 0, turn, s)
def murlochuts_golden(n):
    """The Golden Strand: the Grimscale's huts of straw, high on stilts over a tide pool, their catch drying on lines."""
    k = Quel(n, 309, ST); Y_ = Paint('#b07c1c', top='#e0b03c', dark=0.6, blotch=0.35, var='#9a6a16'); W = P('#5a4630', '#74603f', 0.68, 0.35); [hutstilts(k, *q, Y_) for q in ((-3.6, 1.6, 1.25, 10), (0.4, 3.2, 1.05, 0), (3.7, 1.4, 1.2, -14), (5.6, -2.0, 0.8, -40))]
    k.pool(0, -1.5, 3.7, 2.7, WATERG, SHORE, 2.0); k.box((3.0, 0.7, 0.12), (-1.5, 2.2, 1.24), rot=(0, 0, 20), paint=W); k.box((3.2, 0.7, 0.12), (2.0, 2.4, 1.2), rot=(0, 0, -28), paint=W); [k.tube([(x, y, 0), (x, y, 1.25)], 0.08, W, n=5) for x, y in ((-1.6, 1.8), (-1.2, 2.7), (2.0, 2.0), (2.3, 2.8))]
    k.tube([(-5.8, -1.4, 0), (-5.7, -1.4, 1.9)], 0.09, W, n=5); k.tube([(-3.4, -2.6, 0), (-3.5, -2.6, 1.9)], 0.09, W, n=5); k.tube([(-5.7, -1.4, 1.8), (-4.6, -2.0, 1.55), (-3.5, -2.6, 1.8)], 0.03, ROPEP, n=4); [k.ball(0.17, (-5.4 + i * 0.5, -1.56 - i * 0.28, 1.42 - 0.1 * (i in (1, 2))), scale=(0.35, 0.6, 1.4), paint=P('#7a9aa0', '#a4c0c0'), sub=1) for i in range(4)]
    k.fire(2.6, -3.6, 0.55); [k.ball(q, (x, y, 0.02), scale=(1, 1, 0.5), paint=P('#c08a70', '#dcae92', 0.7, 0.2), sub=1) for x, y, q in ((-1.8, -4.0, 0.3), (0.8, -4.6, 0.22), (4.4, -3.4, 0.26))]; k.boulders([(-6.0, 3.2, 0, 0.8, 0.8), (6.2, 3.4, 0, 0.9, 1.0)], STONEB); return k
ROPEP = P('#a08c64', '#baa67c', 0.75, 0.2)

def saltheril(n):
    """Saltheril's Haven, mid-party: his house, a round of paving set with tables and red standards, a great green crystal burning over a
    winding fountain at its middle."""
    k = Quel(n, 310, ST); k.round(T, -4.6, 2.6, 2.7, 2.3, turn=18, doors=(0,)); k.clipped(-6.6, -0.6, 1, 0.9); k.clipped(-2.4, -0.4, 1, 0.9); X, Y = 3.0, -0.6
    k.lathe([(4.3, 0), (4.25, 0.24), (4.0, 0.3)], (X, Y, 0), 24, T.foot); k.basin([(4.34, 0.1), (4.38, 0.26), (4.1, 0.34), (4.05, 0.2)], (X, Y, 0), 24, T.trim); k.lathe([(0.9, 0.3), (0.7, 0.8), (0.4, 1.1), (0.3, 1.3)], (X, Y, 0), 12, T.wall); k.tube([(X + math.cos(t * 1.1) * (0.34 + 0.1 * math.sin(t)), Y + math.sin(t * 1.1) * 0.36, 1.1 + 0.2 * t) for t in range(9)], [0.2 - 0.014 * t for t in range(9)], HEDGE, n=6)
    k.lathe([(0.03, 0), (0.55, 0.9), (0.72, 1.8), (0.46, 2.9), (0.03, 3.6)], (X, Y, 2.5), 7, GREENC); k.basin([(1.7, 0.3), (1.7, 0.62), (1.45, 0.62), (1.4, 0.3)], (X, Y, 0), 16, T.wall); k.disc(1.45, (X, Y, 0.5), n=16, paint=WATER_)
    for i in range(5): a = math.radians(-150 + i * 68); k.table(X + math.cos(a) * 2.9, Y + math.sin(a) * 2.9, 0.8, 3); k.goods(X + math.cos(a) * 2.9, Y + math.sin(a) * 2.9, 0.62, 0.6, 0.3, 3)
    for i in range(8): a = i / 8 * math.tau + 0.2; k.post(X + math.cos(a) * 4.5, Y + math.sin(a) * 4.5, 2.7, 0)
    k.awning(6.2, 4.4, 2.4, 2.1, 2.6, 1.4, [REDD, GO], 5, 0.24); k.box((2.4, 0.8, 0.9), (6.2, 3.4, 0), paint=OCH); k.goods(6.2, 3.4, 0.92, 2.0, 0.5, 7); [k.cyl(0.07, 0.07, 2.2, (6.2 + q * 1.1, 3.1, 0), n=5, paint=T.gold) for q in (-1, 1)]; k.crook(-1.6, -4.6, 1, 0); k.rails([(-7.4, -2.2), (-6.0, -3.4), (-4.4, -4.0)]); return k
WATER_ = Paint('#7cc8e8', dark=1.0, glow=('#4898c0', 0.25))

def fairbreeze(n):
    """Fairbreeze Village: the two-storey inn, its upper floor wider than its lower and a red dome over both, a round cottage by it, the
    dragonhawks' perch, bowed fences along a cobbled way."""
    k = Quel(n, 311, ST); X, Y = 2.2, 3.0; z = k.round(T, X, Y, 3.0, 2.3, dome=0, doors=(0,)); k.lathe([(2.7, z - 0.35), (4.3, z + 0.35), (4.5, z + 0.75), (3.6, z + 0.8)], (X, Y, 0), 24, T.wall); k.lathe([(4.42, z + 0.5), (4.62, z + 0.66), (4.5, z + 0.9), (3.2, z + 0.92)], (X, Y, 0), 24, T.trim); k.lathe([(3.35, z + 0.85), (3.3, z + 1.8)], (X, Y, 0), 24, T.wall)
    for i in range(10): q = k.mark(); k.hole(-3.36, 1.1, 0.82, 0, z + 0.92, 0.1, T.glass if i % 3 else VIOLETP, 0.3); k.arch(-3.46, -3.2, 1.1, 0.82, 0.13, T.trim, 0, z + 0.92, 0.1); k.at(q, X, Y, 0, i * 36)
    k.shallow(T, X, Y, z + 1.8, 3.9, 0.8); [k.ball(0.32, (X + q, Y - 3.7, z + 1.05), scale=(1.4, 0.8, 0.8), paint=CYP, sub=1, jitter=0.06) for q in (-1.9, 1.9)]
    k.round(T, -5.0, 1.6, 2.1, 1.9, turn=22, doors=(0,)); k.lathe([(0.75, 0), (0.7, 0.2), (0.4, 0.4), (0.34, 1.0), (0.6, 1.2), (0.5, 1.3)], (-1.6, -0.9, 0), 10, T.wall); k.ball(0.46, (-1.6, -0.9, 1.6), paint=ORB, sub=2); k.hoop((-1.6, -0.9, 1.6), 0.5, 0.06, T.gold, 90)
    k.rails([(-7.6, -3.2), (-5.4, -2.7), (-3.2, -2.5)]); k.rails([(3.6, -2.3), (5.6, -1.9), (7.2, -1.2)]); k.rails([(0.4, -6.4), (2.4, -6.6), (4.4, -6.3)]); k.crook(-2.6, -2.5, 1, 180); k.crook(3.1, -2.2, 1, 0); k.crook(4.9, -6.2, 1, 180)
    for x in (6.4, 7.8): k.cyl(0.12, 0.1, 1.3, (x, 0.2, 0), n=6, paint=TIMBER); 
    k.tube([(6.1, 0.2, 1.3), (8.1, 0.2, 1.3)], 0.1, T.trim, n=6); k.post(8.4, 1.4, 2.7); k.post(-1.6, 3.6, 2.7); k.bush(-7.4, 0.2, 0.6); k.creeper([(-2.4, 1.4, 0.2, 0.5, 0.8), (5.9, 1.4, 0.2, 0.5, 0.8), (-7.0, -1.4, 0.2, 0.45, 0.7)], CYP); return k

def curltree(k, x, y, s, turn=0, paint=None, n=6):
    """A dead tree of Eversong: a thick writhing trunk, every bough ended in a curl."""
    p = paint or SCORCH; m = k.mark(); k.tube(spline([(0, 0, -0.1), (0.2, 0, 0.9), (-0.05, 0.1, 1.8), (0.15, 0, 2.6)], 3), [0.66, 0.46, 0.36, 0.24], p, n=8); [k.tube([(0, 0, 0.35), (math.cos(a) * 0.75, math.sin(a) * 0.75, 0.0)], [0.3, 0.08], p, n=5) for a in (i * 1.25 for i in range(5))]
    for i in range(n):
        a = i / n * math.tau + k.r.uniform(-0.3, 0.3); z = k.r.uniform(1.4, 2.6); L = k.r.uniform(1.0, 1.7); c, d = math.cos(a), math.sin(a); R_ = 0.34 * L; e = (c * L, d * L, z + L * 0.55); pts = [(0.05, 0, z - 0.25), (c * L * 0.5, d * L * 0.5, z + L * 0.08), e] + [(e[0] + c * (math.sin(t) * R_), e[1] + d * (math.sin(t) * R_), e[2] + R_ * (1 - math.cos(t)) * (1 - 0.07 * j)) for j, t in enumerate((0.9, 1.8, 2.7, 3.6, 4.5, 5.2), 1)]
        k.tube(pts, [0.2, 0.15, 0.12, 0.11, 0.1, 0.085, 0.07, 0.05, 0.02], p, n=5)
    k.at(m, x, y, 0, turn, s)
def scorchedgrove(n):
    """The Scorched Grove: black trees curled in on themselves, thorn bushes of bare white sticks, cinders still red in burnt ground."""
    k = Quel(n, 312, ST); k.mesh([(math.cos(a) * r, math.sin(a) * r, 0.04) for a, r in ((i / 16 * math.tau, k.r.uniform(7.2, 9.4)) for i in range(16))], [list(range(16))], Paint('#241c16', top='#3a2a1e', dark=0.8, blotch=0.5)); [curltree(k, *q) for q in ((-4.4, 2.6, 1.6, 20), (3.8, 3.4, 1.45, 100), (-1.0, 5.6, 1.1, 40), (6.2, -1.0, 1.1, 170), (-6.6, -2.4, 1.0, 250))]
    W = P('#9a8a78', '#c0b09c', 0.6, 0.3); [[k.tube([(x, y, 0), (x + math.cos(a) * L * 0.5, y + math.sin(a) * L * 0.5, h * 0.6), (x + math.cos(a) * L, y + math.sin(a) * L, h)], [0.08, 0.05, 0.005], W, n=4) for a, L, h in ((i * 0.7, 0.5 + 0.9 * k.r.random(), s * k.r.uniform(1.4, 2.6)) for i in range(16))] for x, y, s in ((0.6, 1.4, 1.2), (-3.0, -2.8, 0.8), (4.6, -4.0, 0.75))]
    [k.fin([(x, y, 0.07), (x + 0.5, y + 0.7, 0.08), (x + 0.2, y + 1.6, 0.07)], [0.18, 0.26, 0.05], [0.06] * 3, lit('#f06a18', '#c03c08', 0.4), side=(1, 0, 0)) for x, y in ((-1.6, -1.6), (2.2, -2.0), (0.4, -5.0), (-5.0, 0.0), (5.0, 1.0))]; [k.tube([(x, y, 0), (x + 0.1, y, h)], [0.36, 0.2], CHAR, n=7) for x, y, h in ((1.8, 5.4, 0.7), (-2.6, 1.0, 0.5), (2.6, -5.4, 0.6))]; [k.flame(x, y, 0.05, 0.55) for x, y in ((-3.4, -4.8), (3.2, 0.2))]; k.boulders([(7.0, 3.2, 0, 1.0, 1.1), (-7.4, 1.6, 0, 0.8, 0.9)], P('#4c443c', '#665c50', 0.6, 0.3)); return k

def stone(k, x, y):
    """A runestone: a dark egg of rock, the high elves' sign burning blue on it."""
    k.lathe([(0.95, -0.1), (1.12, 0.6), (1.3, 1.5), (1.26, 2.6), (1.02, 3.8), (0.66, 4.7), (0.3, 5.1), (0.04, 5.2)], (x, y, 0), 14, RUNESTONE)
    F = y - 1.42
    def line(a, b, t=0.11): k.tube([(x + a[0], F + abs(a[1] - 2.3) * 0.13, a[1]), (x + b[0], F + abs(b[1] - 2.3) * 0.13, b[1])], t, RUNE, n=5)
    k.tube([(x + math.cos(i / 12 * math.tau) * 0.24, F + 0.2, 3.95 + math.sin(i / 12 * math.tau) * 0.26) for i in range(13)], 0.09, RUNE, n=5)
    for a, b in (((-0.62, 3.35), (0.62, 3.5)), ((0.0, 3.7), (-0.5, 2.5)), ((0.0, 3.7), (0.5, 2.5)), ((-0.5, 2.5), (0.5, 2.5)), ((0.0, 2.5), (0.0, 1.95)), ((-0.45, 1.95), (0.5, 1.95)), ((-0.36, 1.6), (0.42, 1.6))): line(a, b)
def runestone_shandor(n):
    """Runestone Shan'dor: the stone in the grass beside the Farstriders' timber gate, red pennants on its posts."""
    k = Quel(n, 313, ST); stone(k, -2.6, 1.6); W = P('#a47c50', '#c29a68', 0.62, 0.3, var='#946c44'); k.lathe([(1.7, 0), (1.6, 0.16), (1.3, 0.2)], (-2.6, 1.6, 0), 12, Paint('#6a6a38', top='#8c8a48', dark=0.8, blotch=0.4))
    for x in (1.6, 5.4): k.lathe([(0.62, 0), (0.6, 0.5), (0.46, 0.9), (0.42, 3.4), (0.5, 3.7)], (x, -0.6, 0), 10, W); k.lathe([(0.66, 0), (0.64, 0.5), (0.5, 0.56)], (x, -0.6, 0), 10, P('#5a5048', '#74685c')); k.lathe([(0.62, 3.6), (0.7, 3.8), (0.5, 4.0)], (x, -0.6, 0), 8, P('#5a5048', '#74685c')); k.ball(0.44, (x, -0.6, 4.25), scale=(1, 1, 0.85), paint=P('#6a4c36', '#84624a'), sub=2); k.prism([(x - 0.3, 3.2), (x + 0.3, 3.2), (x + 0.3, 1.9), (x, 1.5), (x - 0.3, 1.9)], -1.16, -1.1, REDD); k.star(x, -1.16, 2.6, 0.18, GO, 5, 0.04)
    for z in (2.7, 3.2): k.fin([(1.6, -0.6, z), (3.5, -0.6, z + 0.22), (5.4, -0.6, z)], [0.24] * 3, [0.2] * 3, W, side=(0, 0, 1))
    k.rails([(0.9, -0.9), (-0.6, -1.8), (-2.0, -3.2)]); k.rails([(6.0, -1.0), (6.7, -2.4), (6.9, -4.0)]); k.crook(1.2, -2.0, 1, 0); k.crook(5.9, -2.4, 1, 180); k.creeper([(-4.6, 0.4, 0.1, 0.4, 0.7), (-0.8, 2.8, 0.1, 0.5, 0.7)], CYP); return k
def runestone_falithas(n):
    """Runestone Falithas: the stone alone in a ring of grass at the turn of the paved road, the wards about it still lit."""
    k = Quel(n, 314, ST); k.basin([(6.8, 0), (6.8, 0.09), (4.3, 0.12), (4.2, 0)], (0, 0, 0), 30, FOOT); k.lathe([(4.2, 0), (3.6, 0.22), (2.0, 0.36)], (0, 0.4, 0), 18, Paint('#66682e', top='#8e8c3e', dark=0.8, blotch=0.4)); m = k.mark(); stone(k, 0, 0.5); k.at(m, 0, 0, 0.2, 0)
    for i in range(5): a = math.radians(-90 + 72 * i + 36); X, Y = math.cos(a) * 3.3, 0.3 + math.sin(a) * 3.1; k.lathe([(0.34, 0.1), (0.22, 0.4), (0.16, 1.1), (0.3, 1.25)], (X, Y, 0), 8, T.wall); k.lathe([(0.02, 0), (0.17, 0.3), (0.02, 0.8)], (X, Y, 1.4), 6, lit('#60a8ff', '#3070e0', 0.36))
    k.crook(-4.9, -4.0, 1, 0); k.crook(4.9, -4.0, 1, 180); [k.box((1.5, 0.35, 0.4), (x, y, 0), rot=(0, 0, t), paint=T.foot) for x, y, t in ((-5.6, 0.6, 84), (5.6, 0.6, 96))]; return k

def bigtree(k, x, y, s, turn, leaf, h=6.6):
    """One of the great pale trees: a buttressed, twisting trunk under a wide flat crown."""
    m = k.mark(); k.tube(spline([(0, 0, -0.1), (0.25, 0, h * 0.25), (-0.1, 0.1, h * 0.5), (0.2, 0, h * 0.8)], 3), [1.15, 0.72, 0.56, 0.5, 0.45], PALEBARK, n=10); [k.tube(spline([(0.05, 0, 1.6), (math.cos(a) * 0.95, math.sin(a) * 0.95, 0.55), (math.cos(a + 0.2) * 2.0, math.sin(a + 0.2) * 2.0, 0.0)], 3), [0.4, 0.34, 0.1], PALEBARK, n=6) for a in (0.2, 1.5, 2.7, 3.9, 5.2)]
    for i, (a, L) in enumerate(((0.3, 2.6), (1.8, 2.2), (3.0, 2.7), (4.3, 2.3), (5.4, 2.5))): c, d = math.cos(a), math.sin(a); k.tube(spline([(0.1, 0, h * 0.62), (c * L * 0.5, d * L * 0.5, h * 0.8), (c * L, d * L, h * 0.92)], 3), [0.36, 0.26, 0.1], PALEBARK, n=6); k.ball(1.55, (c * L * 0.95, d * L * 0.95, h * (0.98 + 0.03 * (i % 2))), scale=(1.15, 1.15, 0.52), paint=leaf, sub=2, jitter=0.16)
    k.ball(1.9, (0, 0, h * 1.08), scale=(1.2, 1.2, 0.5), paint=leaf, sub=2, jitter=0.18); [k.tube([(math.cos(a) * 2.4, math.sin(a) * 2.4, h * 0.95), (math.cos(a) * 2.5, math.sin(a) * 2.5, h * (0.95 - q))], [0.13, 0.03], leaf, n=5) for a, q in ((0.6, 0.3), (2.2, 0.24), (4.0, 0.34), (5.0, 0.2))]; k.at(m, x, y, 0, turn, s)
def livingwood(n):
    """The Living Wood: a ring of the oldest trees, roots knotted together over a mossy rise, a treant's face grown into the greatest."""
    k = Quel(n, 315, ST); G1 = Paint('#b06a10', top='#e8a424', dark=0.55, blotch=0.45, smooth=True); G2 = Paint('#8c1c1c', top='#d04a28', dark=0.55, blotch=0.45, smooth=True); bigtree(k, -1.0, 3.6, 1.2, 0, G1, 6.4); bigtree(k, -6.2, 0.4, 0.72, 60, G1, 6.0); bigtree(k, 5.4, 2.0, 0.78, 200, G1, 6.0)
    # The face.
    [k.ball(0.17, (-1.0 + q * 0.42, 2.72, 2.75), scale=(1.3, 0.7, 0.8), paint=lit('#ffe070', '#e0a020', 0.4), sub=1) for q in (-1, 1)]; [k.tube([(-1.0 + q * 0.75, 2.72, 3.25), (-1.0 + q * 0.4, 2.55, 3.02), (-1.0 + q * 0.12, 2.6, 2.86)], [0.06, 0.15, 0.08], PALEBARK, n=5) for q in (-1, 1)]; k.fin([(-1.0, 2.55, 2.9), (-1.0, 2.35, 2.45), (-1.0, 2.5, 2.2)], [0.2, 0.34, 0.2], [0.2, 0.26, 0.1], PALEBARK); k.box((0.86, 0.3, 0.22), (-1.0, 2.62, 1.7), paint=VOID)
    for x, y, r, h, p in ((2.4, -1.6, 0.95, 1.7, G2), (-3.6, -2.4, 0.85, 1.5, Paint('#a8780c', top='#f0c038', dark=0.55, blotch=0.4, smooth=True)), (4.6, -3.6, 0.7, 1.3, G2)): k.tube(spline([(x, y, -0.1), (x + 0.15, y, h * 0.5), (x, y, h)], 3), [0.3, 0.18, 0.15], PALEBARK, n=6); [k.tube([(x, y, h * 0.7), (x + math.cos(a) * r * 0.7, y + math.sin(a) * r * 0.7, h * 1.15)], [0.12, 0.05], PALEBARK, n=5) for a in (0.5, 2.6, 4.6)]; k.ball(r * 1.35, (x, y, h * 1.2 + r * 0.6), scale=(1.1, 1.1, 0.86), paint=p, sub=2, jitter=0.13)
    [k.tube(spline(q, 3), [0.3, 0.24, 0.18, 0.05], PALEBARK, n=6) for q in ([(-0.2, 2.2, 0.3), (0.8, 0.6, 0.45), (0.4, -1.2, 0.2), (1.2, -2.8, 0)], [(-1.8, 2.2, 0.3), (-2.8, 0.6, 0.5), (-2.0, -1.4, 0.15), (-2.6, -3.2, 0)])]; k.boulders([(3.0, 5.0, 0, 1.1, 1.0), (-5.0, 4.6, 0, 1.2, 1.1), (6.8, -0.8, 0, 0.7, 0.8)], STONEB); [k.ball(0.09, (x, y, z), paint=lit('#d8ff80', '#98d038', 0.45), sub=1) for x, y, z in ((0.8, -0.4, 1.3), (-2.2, 0.2, 1.8), (2.8, 0.8, 1.6), (-0.4, -2.2, 0.9))]; return k

def farstriders(n):
    """The Farstrider Retreat: a two-storey lodge, a great red window in a pointed ochre hood over its door, horned eaves, a ramp winding
    round from its balcony; butts and racks on the green."""
    k = Quel(n, 316, ST); X, Y = 0, 2.6; z = k.round(T, X, Y, 3.5, 2.5, dome=0, clere=0.01, doors=(0,)); k.lathe([(3.6, z - 0.2), (4.35, z + 0.05), (4.35, z + 0.3), (3.2, z + 0.32)], (X, Y, 0), 24, T.trim); Z = z + 0.3
    k.lathe([(2.35, Z), (2.3, Z + 2.2)], (X, Y, 0), 20, T.wall)
    for i in range(8): a = (i + 0.5) / 8 * math.tau; k.lathe([(0.24, 0), (0.17, 1.2), (0.26, 2.1)], (X + math.cos(a) * 3.35, Y + math.sin(a) * 3.35, Z), 7, T.wall); k.cyl(0.22, 0.22, 0.1, (X + math.cos(a) * 3.35, Y + math.sin(a) * 3.35, Z + 1.5), n=7, paint=T.curl)
    k.lathe([(3.1, Z + 1.95), (3.7, Z + 2.2), (3.8, Z + 2.5), (3.2, Z + 2.55)], (X, Y, 0), 8, T.wall, turn=0.5); k.lathe([(3.2, Z + 2.5), (3.75, Z + 2.6), (3.95, Z + 3.0), (3.0, Z + 2.9)], (X, Y, 0), 8, T.trim, turn=0.5); [k.fin([(X + math.cos(a) * 3.4, Y + math.sin(a) * 3.4, Z + 2.5), (X + math.cos(a) * 4.0, Y + math.sin(a) * 4.0, Z + 3.1), (X + math.cos(a) * 4.3, Y + math.sin(a) * 4.3, Z + 3.8)], [1.3, 0.9, 0.04], [0.34, 0.26, 0.03], T.trim, side=(-math.sin(a), math.cos(a), 0)) for a in (math.radians(q) for q in (-157, -23, 23, 157))]
    k.lathe([(3.0, Z + 2.8), (2.6, Z + 3.4), (1.6, Z + 3.9), (0.5, Z + 4.1), (0.03, Z + 4.15)], (X, Y, 0), 16, T.trim); [k.tube(spline([(X + math.cos(a) * 1.1, Y + math.sin(a) * 1.1, Z + 4.2), (X + math.cos(a) * 1.7, Y + math.sin(a) * 1.7, Z + 4.8), (X + math.cos(a) * 1.35, Y + math.sin(a) * 1.35, Z + 5.4), (X + math.cos(a) * 1.75, Y + math.sin(a) * 1.75, Z + 6.0)], 3), [0.1, 0.17, 0.14, 0.02], T.curl if i % 2 else T.trim, n=5) for i, a in enumerate((0.8, 2.35, 3.95, 5.5))]
    F = Y - 4.15; pts = lambda q: [(X - q, Z - 0.35), (X + q, Z - 0.35), (X + q * 1.12, Z + 1.5), (X + q * 0.7, Z + 2.9), (X, Z + 3.7 + (q - 1) * 0.6), (X - q * 0.7, Z + 2.9), (X - q * 1.12, Z + 1.5)]; k.prism(pts(1.25), F + 0.1, F + 1.6, T.trim); k.prism([(a, b + 0.3) for a, b in pts(0.86)], F - 0.02, F + 0.4, P('#6a3a1c', '#84502a')); k.prism([(X - 0.62, Z + 0.4), (X, Z + 0.05), (X + 0.62, Z + 0.4), (X + 0.66, Z + 1.7), (X, Z + 2.6), (X - 0.66, Z + 1.7)], F - 0.1, F + 0.1, GLASS); [k.tube(spline([(X + q * 0.05, F - 0.13, Z + 0.4), (X + q * 0.45, F - 0.13, Z + 0.8), (X + q * 0.15, F - 0.13, Z + 1.3), (X + q * 0.42, F - 0.13, Z + 1.8), (X + q * 0.1, F - 0.13, Z + 2.2)], 3), 0.06, T.curl, n=4) for q in (-1, 1)]
    rp = [(X + math.cos(a) * (4.1 + 0.32 * i), Y + math.sin(a) * (4.1 + 0.32 * i), Z - 0.1 - i * (Z - 0.1) / 6) for i, a in enumerate(math.radians(8 - 13 * i) for i in range(7))]; [k.fin([a, b], [1.0, 1.0], [0.2, 0.2], T.foot, side=(a[0] - X, a[1] - Y, 0), n=1) for a, b in zip(rp, rp[1:])]; k.tube([(X + (x - X) * 1.1, Y + (y - Y) * 1.1, q + 0.2) for x, y, q in rp], 0.12, T.trim, n=5)
    for x, y, t in ((-6.6, -1.4, 30), (-5.2, -3.4, 18)): m = k.mark(); [k.tube([(q * 0.6, 0.2, 0), (0, 0, 1.9)], 0.07, TIMBER, n=5) for q in (-1, 1)]; k.cyl(0.62, 0.62, 0.2, (0, 0.0, 1.15), rot=(90, 0, 0), n=16, paint=P('#c8b078', '#dcc690')); k.cyl(0.42, 0.42, 0.22, (0, -0.02, 1.15), rot=(90, 0, 0), n=16, paint=REDD); k.cyl(0.2, 0.2, 0.25, (0, -0.04, 1.15), rot=(90, 0, 0), n=12, paint=GO); k.tube([(0.1, -0.2, 1.2), (0.2, -0.95, 1.3)], 0.025, TIMBER, n=4); k.at(m, x, y, 0, t)
    k.rack(3.6, -4.2, -14); k.post(-2.4, -2.6, 2.6); k.post(2.4, -2.6, 2.6); k.crook(-1.6, -4.4, 1, 0); k.bush(-3.6, -1.8, 0.6); k.creeper([(4.0, -2.0, 0.2, 0.5, 0.8)], CYP); return k

def duskwither(n):
    """Duskwither Spire: a two-storey tower hung in the air on a spike, a pavilion of green crystals above it and a railed disc beside, their
    stairs of loose planks curling up; below, a round of paving among red-eyed pylons."""
    k = Quel(n, 317, ST); X, Y = 0.2, 1.8; Z = 3.0
    k.lathe([(0.02, -1.8), (0.16, -0.9), (0.3, -0.7), (1.5, 0.0), (1.9, 0.35), (1.6, 0.42)], (X, Y, Z), 16, T.dome); k.lathe([(1.88, 0.22), (2.05, 0.36), (1.9, 0.5), (1.3, 0.48)], (X, Y, Z), 16, T.trim)
    for i in range(8): a = (i + 0.5) / 8 * math.tau; k.lathe([(0.17, 0), (0.1, 0.5), (0.18, 1.1)], (X + math.cos(a) * 1.6, Y + math.sin(a) * 1.6, Z + 0.45), 6, T.wall)
    k.cyl(0.9, 0.9, 1.1, (X, Y, Z + 0.45), n=12, paint=T.wall); [k.lathe([(0.02, 0), (0.13, 0.24), (0.02, 0.6)], (X + math.cos(a) * 1.2, Y + math.sin(a) * 1.2, Z + 0.7), 5, GREENC) for a in (3.9, 5.5, 1.0)]
    k.lathe([(1.5, 1.45), (2.2, 1.75), (2.3, 2.0), (1.6, 2.05)], (X, Y, Z), 16, T.trim); k.cyl(1.45, 1.4, 1.2, (X, Y, Z + 2.0), n=16, paint=T.wall); [(m := k.mark(), k.hole(-1.52, 0.6, 0.72, 0, Z + 2.2, 0.1, T.glass, 0.3), k.arch(-1.6, -1.4, 0.6, 0.72, 0.09, T.trim, 0, Z + 2.2, 0.1), k.at(m, X, Y, 0, i * 45)) for i in range(8)]
    k.lantern_top(T, X, Y, Z + 2.0, 2.2, 1.0)
    k.dish(4.6, 2.6, 7.2, 1.2, T, 0.5); [k.lathe([(0.15, 0), (0.09, 0.7), (0.15, 1.2)], (4.6 + math.cos(a) * 0.85, 2.6 + math.sin(a) * 0.85, 7.25), 6, T.wall) for a in (0.8, 2.35, 3.93, 5.5)]; k.lantern_top(T, 4.6, 2.6, 7.2, 0.95, 0.85); k.lathe([(0.02, 0), (0.16, 0.3), (0.02, 0.8)], (4.6, 2.6, 7.4), 5, GREENC)
    k.dish(-4.2, 1.2, 3.4, 1.5, T, 0.35, rail=True)
    [k.box((0.95, 0.24, 0.1), (X + 1.9 + t * 2.0, Y - 0.6 + 0.5 * math.sin(t * 3), 5.2 + t * 2.0), rot=(0, 0, 80 - 30 * t), paint=T.trim) for t in (i / 8 for i in range(9))]; [k.box((0.95, 0.24, 0.1), (-2.7 + 0.9 * t, 1.3, 3.5 - 0.0 * t), rot=(0, 0, 90), paint=T.trim) for t in (0.0, 0.5, 1.0)]; [k.box((1.1, 0.26, 0.12), (-4.3 + math.sin(t * 2.4) * 1.0, -0.6 - 3.4 * t, 3.3 - 3.2 * t), rot=(0, 0, 25 * math.cos(t * 2.4)), paint=T.trim) for t in (i / 11 for i in range(12))]
    k.lathe([(3.4, 0), (3.35, 0.18), (3.2, 0.22)], (0.6, -4.2, 0), 12, T.foot); k.basin([(3.44, 0.06), (3.46, 0.2), (3.2, 0.26), (3.2, 0.1)], (0.6, -4.2, 0), 12, T.trim); [k.tube(spline(q, 3), 0.035, P('#8a765c', '#9c886c'), n=3) for q in ([(-1.8, -4.8, 0.23), (0.2, -4.0, 0.24), (2.8, -4.9, 0.23)], [(-0.4, -2.0, 0.23), (0.2, -4.0, 0.24), (0.8, -6.6, 0.23)], [(2.6, -2.4, 0.23), (1.6, -3.8, 0.24), (3.0, -5.8, 0.23)])]
    [k.pylon(x, y, 0.95, t) for x, y, t in ((5.6, -2.4, 215), (6.0, -5.6, 170), (-5.6, -5.8, 20))]; [k.clipped(x, y, q, 0.85) for x, y, q in ((3.6, -0.4, 0), (4.6, -0.6, 2), (-1.8, -0.8, 0), (-3.0, -7.0, 1), (4.4, -7.2, 0))]; return k

def livery(n):
    """Thuron's Livery: a round house among clipped trees, dragonhawks' and cocks' perches, a bridge of paving in between crook lamps."""
    k = Quel(n, 318, ST); k.round(T, 0, 2.2, 3.5, 2.7, clere=0.55, doors=(0,), dome=0.32); [k.clipped(*q) for q in ((-2.9, -1.9, 0, 1.0), (2.9, -1.9, 0, 1.0), (-3.9, -1.6, 1, 1.1), (3.9, -1.6, 2, 1.1), (-4.9, -0.8, 2, 1.0), (4.9, -0.8, 1, 1.0))]; k.rails([(-1.5, -2.6), (-1.7, -4.2)]); k.rails([(1.5, -2.6), (1.8, -4.2)]); k.crook(-1.4, -2.5, 1, 0); k.crook(1.4, -2.5, 1, 180)
    k.rails([(3.6, -4.0), (5.4, -4.6), (6.9, -3.4), (7.0, -1.6)]); [k.tube([(x, y, 0), (x, y, 1.2)], 0.09, TIMBER, n=5) for x, y in ((-6.8, -2.6), (-5.0, -3.8))]; k.tube([(-7.0, -2.5, 1.2), (-4.8, -3.95, 1.2)], 0.09, T.trim, n=6)
    for x, y, c in ((-6.3, -2.95, REDD), (-5.5, -3.5, P('#a86a1c', '#e0a030'))): k.ball(0.26, (x, y, 1.55), scale=(0.8, 1.3, 0.9), paint=c, sub=2); k.tube([(x, y - 0.22, 1.65), (x, y - 0.4, 2.0)], [0.12, 0.08], c, n=6); k.ball(0.13, (x, y - 0.42, 2.06), paint=c, sub=1); k.fin([(x, y - 0.36, 2.14), (x, y - 0.1, 2.36)], [0.05, 0.04], [0.2, 0.02], REDD); k.fin([(x, y + 0.25, 1.55), (x, y + 0.65, 1.4), (x, y + 1.0, 0.95)], [0.24, 0.28, 0.03], [0.07, 0.06, 0.02], c); k.cyl(0.05, 0.0, 0.16, (x, y - 0.52, 2.04), rot=(95, 0, 0), n=5, paint=GO)
    k.haystack(5.4, -2.8, 0.7); k.box((1.3, 0.5, 0.4), (4.6, -3.6, 0), rot=(0, 0, 20), paint=TIMBER); return k

def trollhut(k, x, y, r, turn, deck=False, tall=1.0):
    """An Amani hut: split logs in a ring under a heavy thatch of green boughs, spears bound through its crown, two tusks at the door."""
    m = k.mark(); h = r * 0.62 * tall; n = 16
    for i in range(n): a = (i + 0.5) / n * math.tau - math.pi / 2; k.box((r * 0.42, 0.24, h * k.r.uniform(0.95, 1.1)), (math.cos(a) * r * 0.96, math.sin(a) * r * 0.96, 0), rot=(0, 0, math.degrees(a) + 90), paint=LOGR if i % 3 else LOGD) if abs(((a + math.pi / 2 + math.pi) % math.tau) - math.pi) > 0.3 else None
    k.cyl(r * 0.86, r * 0.86, h, (0, 0, 0), n=14, paint=VOID); N = 22
    for j, (r0, r1, z0, z1) in enumerate(((1.34, 0.86, 0.72, 1.5), (0.98, 0.5, 1.28, 1.95), (0.58, 0.06, 1.75, 2.3))): k.lathe([(r * r0 * 0.9, h * z0 + 0.04), (r * r0, h * z0), (r * (r0 + r1) * 0.54, h * (z0 + z1) * 0.52), (r * r1, h * z1)], (0, 0, 0), N, THATCH, wob=lambda i, q, z: (q * (1 + 0.09 * (i % 2)), z - 0.17 * r / 2.5 * (i % 2) * (q > r * r0 * 0.95)))
    for i in range(6): a = i / 6 * math.tau + 0.3; c, s = math.cos(a), math.sin(a); k.tube([(c * r * 1.2, s * r * 1.2, h * 1.02), (c * r * 0.5, s * r * 0.5, h * 2.0), (-c * r * 0.05, -s * r * 0.05, h * 2.42)], 0.075, LOGD, n=5); k.fin([(c * r * 1.16, s * r * 1.16, h * 1.04), (c * r * 1.5, s * r * 1.5, h * 0.6)], [0.24, 0.02], [0.12, 0.02], IVORYT, side=(-s, c, 0))
    for q in (-1, 1): k.tube(spline([(q * r * 0.5, -r * 1.22, 0), (q * r * 0.56, -r * 1.3, h * 0.6), (q * r * 0.36, -r * 1.34, h * 1.15), (0, -r * 1.34, h * 1.42)], 3), [0.24 * r / 2.4, 0.22 * r / 2.4, 0.16 * r / 2.4, 0.03], IVORYT, n=8); [k.cyl(0.26 * r / 2.4, 0.26 * r / 2.4, 0.09, (q * r * 0.53, -r * 1.26, h * z), n=8, paint=ROPEP) for z in (0.32, 0.4)]
    if deck:
        k.cyl(r * 1.0, r * 1.02, 0.18, (0, 0, h * 2.0), n=16, paint=LOGR); [k.tube([(math.cos(a) * r * 0.98, math.sin(a) * r * 0.98, h * 2.0), (math.cos(a) * r, math.sin(a) * r, h * 2.0 + 0.7)], 0.05, LOGD, n=4) for a in (i / 12 * math.tau for i in range(12))]; k.basin([(r * 1.0, 0.55), (r * 1.03, 0.62), (r * 1.0, 0.69), (r * 0.97, 0.62)], (0, 0, h * 2.0), 16, LOGR)
        k.lathe([(r * 0.62, h * 2.1), (r * 0.7, h * 2.2), (r * 0.36, h * 2.9), (r * 0.3, h * 3.1)], (0, 0, 0), 14, THATCH, wob=lambda i, q, z: (q * (1 + 0.1 * (i % 2)), z)); [(k.lathe([(0.3, 0), (0.36, 0.5), (0.28, 1.1), (0.12, 1.4)], (q * r * 0.24, -0.1, h * 2.95), 8, P('#7a2a1c', '#98402a')), k.fin([(q * r * 0.24, -0.4, h * 2.95 + 0.9), (q * r * 0.24, -0.85, h * 2.95 + 0.55), (q * r * 0.24, -0.7, h * 2.95 + 0.3)], [0.2, 0.16, 0.02], [0.24, 0.2, 0.02], GO), k.ball(0.1, (q * r * 0.24, -0.38, h * 2.95 + 0.86), paint=lit('#60d0c0', '#309080', 0.3), sub=1), k.fin([(q * r * 0.24, 0.05, h * 2.95 + 1.3), (q * r * 0.34, 0.1, h * 2.95 + 2.0)], [0.36, 0.06], [0.12, 0.03], P('#a83c24', '#c85a30'))) for q in (-1, 1)]
    k.at(m, x, y, 0, turn)
def tikihead(k, x, y, s, turn=0, st=None):
    """The Amani's great stone head: a glowering brow, red eyes sunk under it, square teeth."""
    S = st or P('#59604c', '#767e62', 0.6, 0.35, var='#4c5342'); D = P('#363b30', '#454b3c', 0.7, 0.3); m = k.mark(); k.box((2.0, 1.9, 2.7), (0, 0.1, 0), paint=S, taper=0.9, bevel=0.2); k.box((2.3, 2.1, 0.5), (0, 0.05, 2.0), paint=S, taper=0.94, bevel=0.14); k.box((1.6, 1.7, 0.5), (0, 0.15, 2.55), paint=S, taper=0.8, bevel=0.12)
    for q in (-1, 1): k.box((0.72, 0.3, 0.34), (q * 0.48, -0.86, 1.62), rot=(0, q * 14, 0), paint=D); k.ball(0.12, (q * 0.48, -1.0, 1.78), scale=(1.4, 0.6, 0.7), paint=lit('#e03018', '#a81808', 0.35), sub=1); k.fin([(q * 0.95, -0.96, 2.32), (q * 0.5, -1.12, 2.1), (q * 0.1, -1.06, 1.9)], [0.26, 0.32, 0.2], [0.24] * 3, S, side=(0, 0, 1)); k.box((0.22, 0.5, 0.7), (q * 1.08, 0.1, 1.3), paint=S)
    k.prism([(-0.26, 1.1), (0.26, 1.1), (0.14, 1.85), (-0.14, 1.85)], -1.16, -0.7, S); k.box((1.5, 0.3, 0.72), (0, -0.86, 0.32), paint=D); [k.box((0.24, 0.2, 0.3), (-0.6 + 0.3 * i, -0.98, z), paint=S) for i in range(5) for z in (0.36, 0.7)]; [k.tube([(q * 0.62, -1.0, 2.68), (q * 0.3, -0.95, 2.85), (q * 0.1, -0.9, 2.65)], 0.06, D, n=4) for q in (-1, 1)]; k.moss([(0.5, 0, 2.95, 0.4), (-0.8, 0.3, 2.4, 0.34)]); k.at(m, x, y, 0, turn, s)
def zebwatha(n):
    """Zeb'Watha: the chief's great hut with its deck and two painted eagle totems aloft, a lesser hut and the stone head at its gate."""
    k = Quel(n, 319, TROLL); trollhut(k, -1.0, 2.4, 3.3, 6, deck=True); trollhut(k, 5.4, 0.2, 2.1, -28); tikihead(k, -5.6, -1.6, 1.05, 24); k.fire(1.4, -3.6, 0.8); [k.torch(x, y, 1.5) for x, y in ((3.6, -3.0), (-3.4, -3.0))]; k.pots([(2.6, -1.4, 0.4), (3.3, -1.0, 0.3), (-4.4, 1.0, 0.36)]); k.bush(-7.2, 0.0, 0.7); k.bush(7.4, -1.8, 0.6); k.logs(-2.6, -5.0, 2, 2.2, 0.24, 12); return k
def torwatha(n):
    """Tor'Watha: one long low hut behind a ring of tusks, a troll arch and broken wall of the old empire on the rise behind, a felled log by the
    way."""
    k = Quel(n, 320, TROLL); trollhut(k, 1.4, 0.6, 2.8, -10, tall=0.85); S = Stone('#6a7060', '#5e6456', '#787e6a', '#868c76', '#4a5044', '#363a30'); k.st = S
    for x in (-6.2, -3.0): k.drum(0.62, 0.55, 0, 2.7, 4, n=6, at=(x, 4.2), proud=0.08, paints=S.tones); k.box((1.5, 1.4, 0.4), (x, 4.2, 2.7), paint=S.trim)
    k.carved(5.0, 1.0, 0.8, -4.6, 4.2, 3.05); k.box((5.6, 1.3, 0.28), (-4.6, 4.2, 3.9), paint=S.trim); k.wall((-1.8, 5.2), (6.2, 5.2), 0, 1.7, 3, 6, thick=0.8); k.rubble([(6.8, 4.2, 0.5), (3.0, 4.4, 0.4)], Look(S.tones[0], None, None, foot=S.tones[1])); [k.tusk(x, y, 2.6, l, 0.24) for x, y, l in ((-2.2, -1.6, (0.7, 0)), (-3.6, 0.2, (0.8, 0.2)), (5.0, -1.8, (-0.7, 0)), (6.0, 0.2, (-0.8, 0.2)))]
    m = k.mark(); k.tube([(-1.9, 0, 0.36), (1.9, 0, 0.36)], [0.4, 0.34], LOGR, n=9); k.group(m, rot=(0, 0, 8)); k.group(m, loc=(-3.6, -4.2, 0)); k.fire(1.4, -4.4, 0.75); k.boulders([(-7.0, 1.8, 0, 1.2, 1.5), (7.2, 3.0, 0, 1.0, 1.4), (-0.6, 6.2, 0, 1.3, 1.6)], STONEB); k.pots([(4.0, -2.6, 0.36), (4.6, -2.2, 0.28)]); k.cage(-5.6, -1.8, 0.85, 16); return k

if __name__ == '__main__': run({f.__name__: f for f in (sunspire, dathremar, falthrien, silvermoonruin, bloodsanctum_north, bloodsanctum_west, bloodsanctum_east, sunsail, murlochuts_golden, saltheril, fairbreeze, scorchedgrove, runestone_shandor, runestone_falithas, livingwood, farstriders, duskwither, livery, zebwatha, torwatha)})
