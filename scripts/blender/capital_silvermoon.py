# Silvermoon's own (docs/capitals.md), each from its WoW picture: Sunfury Spire between its winged crowns, the Court of the Sun's
# fountain, the green crystals that hang over the streets, Farstriders' Square behind its two gold columns, the Blood Knights' hall,
# the Bazaar, the Wayfarer's Rest, a Murder Row hide-out, the Shepherd's Gate and the cream and red houses.
#
#   python scripts/blender/capital_silvermoon.py <out dir> [name ...]
from capitalkit import *
ST = Stone('#bca486', '#b0987a', '#c8b092', '#d4bc9a', '#8e765e', '#6e5a48'); DARK = Stone('#6a5e80', '#5e5274', '#766a8c', '#867a9a', '#484060', '#302a44')
CREAM = P('#c4ac8c', '#d8c0a0', 0.75, 0.15, var='#b89e7c'); OCH = P('#a8682c', '#c8883c', 0.72, 0.2, var='#945a26'); GO = P('#c08c30', '#e0b04c', 0.75, 0.15); RED = P('#641a20', '#7c2628', 0.8, 0.15, var='#561620'); GLASS = Paint('#c02030', dark=1.0, blotch=0.4, glow=('#901420', 0.25)); GREENC = Paint('#60d83c', top='#b0f470', dark=0.85, blotch=0.2, glow=('#38a81c', 0.25)); BLUEL = lit('#60d0ff', '#2898e0', 0.38); WATER = Paint('#7cc8e8', dark=1.0, glow=('#4898c0', 0.25)); INN = lit('#3868d8', '#2048b0', 0.3)
HEDGE = Paint('#3c5a24', top='#64843a', dark=0.6, blotch=0.4, smooth=True); CYP = Paint('#a87418', top='#dca838', dark=0.55, blotch=0.35, smooth=True); CLOTH = P('#5c1838', '#74244a', 0.8, 0.15)

def crest(k, x, y, z, s=1.0, gem=GLASS):
    """The winged crown over everything of theirs: two blades swept up round a gem."""
    for q in (-1, 1): k.fin([(x + q * 0.1 * s, y, z), (x + q * 0.62 * s, y, z + 0.5 * s), (x + q * 0.72 * s, y, z + 1.15 * s), (x + q * 0.3 * s, y, z + 2.0 * s)], [0.3 * s, 0.42 * s, 0.36 * s, 0.02], [0.22 * s, 0.2 * s, 0.16 * s, 0.02], GO, side=(1, 0, 0)); k.fin([(x + q * 0.3 * s, y, z + 0.1 * s), (x + q * 1.0 * s, y, z + 0.5 * s), (x + q * 1.15 * s, y, z + 1.1 * s)], [0.22 * s, 0.26 * s, 0.02], [0.16 * s, 0.14 * s, 0.02], OCH, side=(1, 0, 0))
    k.lathe([(0.02, 0), (0.24 * s, 0.4 * s), (0.02, 1.0 * s)], (x, y - 0.08, z + 0.25 * s), 6, gem)
def redwin(k, x, y, z, w=0.6, h=1.4, paint=None, t=0.12): k.hole(y - 0.08, w, h, x, z, h * 0.2, paint or GLASS, 0.2); k.arch(y - 0.2, y, w, h, t, GO, x, z, h * 0.2); k.box((w + 0.35, 0.3, 0.12), (x, y - 0.08, z - 0.1), paint=OCH); k.box((0.05, 0.1, h * 0.8), (x, y - 0.13, z), paint=OCH)
def cornice(k, w, d, z, x=0, y=0, h=0.3): k.box((w + 0.3, d + 0.3, h), (x, y, z), paint=OCH, taper=1.06); k.box((w + 0.62, d + 0.62, 0.14), (x, y, z + h), paint=GO); k.box((w + 0.1, d + 0.1, 0.1), (x, y, z + h + 0.14), paint=RED)
def tower(k, x, y, r, h, crown=True, wins=6, s=1.0, cap='dish'):
    """A round cream tower, drawn in at its waist, red windows up it, a dish of ochre at its head and a winged crown or red roof."""
    k.lathe([(r * 1.25, 0), (r * 1.2, 0.3), (r * 1.0, 0.7), (r * 0.9, h * 0.5), (r * 1.0, h)], (x, y, 0), 16, CREAM); k.lathe([(r * 1.3, 0), (r * 1.26, 0.35), (r * 1.1, 0.45)], (x, y, 0), 16, OCH); k.ring(r * 0.96, h * 0.52, 0.2, (x, y), n=18, paint=GO)
    k.lathe([(r * 1.0, h - 0.15), (r * 1.4, h + 0.35), (r * 1.46, h + 0.55), (r * 1.2, h + 0.6)], (x, y, 0), 16, OCH); k.lathe([(r * 1.47, h + 0.42), (r * 1.5, h + 0.58), (r * 1.3, h + 0.62)], (x, y, 0), 16, GO)
    for i in range(wins): a = 360 / wins * i; m = k.mark(); redwin(k, 0, -r * 0.98, h * 0.6, r * 0.42, h * 0.24); k.at(m, x, y, 0, a)
    if cap == 'dome': k.dome(r * 1.1, (x, y, h + 0.6), r * 1.1, RED, 14, 5, tip=r * 0.7); k.lathe([(0.12, 0), (0.18, 0.2), (0.02, 0.8)], (x, y, h + 0.6 + r * 1.75), 6, GO)
    elif crown: k.cyl(r * 0.9, r * 0.7, 0.5, (x, y, h + 0.6), n=14, paint=CREAM); crest(k, x, y, h + 1.0, s)
def gate(k, y, w, h, x=0, z=0, paint=None, t=0.45): k.hole(y - 0.1, w, h, x, z, h * 0.18, paint or INN, 0.3); k.arch(y - 0.5, y + 0.1, w, h, t, OCH, x, z, h * 0.18); k.arch(y - 0.62, y - 0.4, w, h, t * 0.35, GO, x, z, h * 0.18)
def flagr(k, x, y, z0, z1, w=0.8): k.box((w + 0.3, 0.16, 0.14), (x, y, z1), paint=GO); k.prism([(x - w / 2, z1), (x + w / 2, z1), (x + w / 2, z0 + 0.4), (x, z0), (x - w / 2, z0 + 0.4)], y - 0.08, y - 0.02, RED); k.star(x, y - 0.08, z1 - (z1 - z0) * 0.4, w * 0.27, GO, 6, 0.05)
def cypress(k, x, y, h=2.6): k.cyl(0.09, 0.08, 0.4, (x, y, 0), n=5, paint=CREAM); k.ball(0.5, (x, y, 0.35 + h * 0.5), scale=(0.75, 0.75, h), paint=CYP, sub=2, jitter=0.05)
def house(k, w, d, h, x=0, y=0, upper=None, wins=(-1, 1), door=True, st=CREAM):
    k.box((w + 0.4, d + 0.4, 0.35), (x, y, 0), paint=OCH); k.box((w, d, h), (x, y, 0.2), paint=st, taper=0.96); cornice(k, w * 0.97, d * 0.97, h + 0.1, x, y); F = y - d / 2
    if door: gate(k, F, 1.2, 2.2, x, 0.1, t=0.28)
    for s in wins: redwin(k, x + s * w * 0.32, F + 0.03, 1.1, 0.62, 1.35)
    for sx in (-1, 1): k.box((0.4, 0.4, h), (x + sx * w * 0.48, F + 0.1, 0.2), paint=OCH, taper=0.85)
    if upper: uw, ud, uh = upper; k.box((uw, ud, uh), (x, y + 0.2, h + 0.55), paint=st, taper=0.95); cornice(k, uw * 0.95, ud * 0.95, h + 0.5 + uh, x, y + 0.2, 0.22); [redwin(k, x + q * uw * 0.27, y + 0.2 - ud / 2 + 0.06, h + 0.75, 0.5, uh * 0.72) for q in (-1, 1)]

def sanctum(n):
    """Sunfury Spire: the great tower in its wings between two lesser, a red carpeted ramp up to doors held by golden figures."""
    k = Cap(n, 61, ST); k.box((11.6, 4.6, 3.6), (0, 1.0, 0), paint=CREAM, taper=0.95); cornice(k, 11.1, 4.4, 3.5, 0, 1.0); tower(k, 0, 1.6, 2.1, 6.0, s=1.8, wins=8); tower(k, -4.7, 0.6, 1.35, 4.8, s=1.0); tower(k, 4.7, 0.6, 1.35, 4.8, s=1.0)
    gate(k, -1.35, 1.9, 3.1, 0, 0.6, t=0.5); [redwin(k, s * 2.55, -1.24, 1.3, 0.7, 1.7) for s in (-1, 1)]
    for i in range(4): k.box((3.4, 0.5, 0.62 - i * 0.15), (0, -1.75 - i * 0.44, 0), paint=ST.trim)
    k.mesh([(-0.7, -1.5, 0.68), (0.7, -1.5, 0.68), (0.7, -3.6, 0.06), (-0.7, -3.6, 0.06)], [[0, 1, 2, 3]], RED)
    for s in (-1, 1):
        k.lathe([(0.42, 0.5), (0.3, 1.2), (0.2, 1.9), (0.3, 2.3), (0.12, 2.6)], (s * 1.6, -1.8, 0), 8, GO); k.ball(0.2, (s * 1.6, -1.8, 2.8), paint=GO, sub=1); [k.tube([(s * 1.6 + q * 0.25, -1.8, 2.3), (s * 1.6 + q * 0.42, -1.85, 2.8), (s * 1.6 + q * 0.2, -1.8, 3.4)], [0.09, 0.08, 0.05], GO, n=5) for q in (-1, 1)]; flagr(k, s * 3.5, -1.3, 1.1, 3.3); cypress(k, s * 6.2, -1.2, 2.6); cypress(k, s * 3.0, -2.2, 2.0)
    return k
def fountain(n):
    """The Court of the Sun's fountain: a carved spire in a wide basin, water falling through three dishes."""
    k = Cap(n, 62, ST); k.basin([(3.3, 0), (3.35, 0.5), (3.0, 0.6), (2.85, 0.2), (2.85, 0)], (0, 0, 0), 20, ST.trim); k.basin([(3.38, 0.44), (3.42, 0.58), (3.05, 0.64), (3.0, 0.5)], (0, 0, 0), 20, OCH); k.disc(2.9, (0, 0, 0.34), n=20, paint=WATER); k.lathe([(1.0, 0), (0.7, 0.8), (0.45, 1.4), (0.35, 2.6), (0.5, 3.2), (0.25, 4.2), (0.1, 5.0)], (0, 0, 0), 10, ST.tones[2])
    for z, r in ((1.2, 1.6), (2.4, 1.15), (3.5, 0.72)): k.lathe([(0.35, z - 0.35), (r, z), (r * 1.04, z + 0.14), (r * 0.86, z + 0.12)], (0, 0, 0), 14, OCH); k.disc(r * 0.88, (0, 0, z + 0.13), n=14, paint=WATER); [k.tube([(math.cos(a) * r, math.sin(a) * r, z + 0.1), (math.cos(a) * r * 1.12, math.sin(a) * r * 1.12, z - 0.45), (math.cos(a) * r * 1.16, math.sin(a) * r * 1.16, z - 1.1 if z > 2 else 0.35)], [0.05, 0.08, 0.1], WATER, n=4) for a in (i * math.tau / 8 + z for i in range(8))]
    k.lathe([(0.02, 0), (0.28, 0.4), (0.02, 1.1)], (0, 0, 4.9), 6, BLUEL); [k.pot(math.cos(a) * 3.9, math.sin(a) * 3.9, 0.36, 0.5, OCH, HEDGE) for a in (0.785, 2.356, 3.927, 5.498)]; return k
def barracks(n):
    """Farstriders' Square: two vast gold-chased columns under spreading dishes, a red phoenix over the door between golden watchers."""
    k = Cap(n, 63, ST); k.box((9.0, 3.4, 4.6), (0, 1.5, 0), paint=CREAM, taper=0.96); cornice(k, 8.8, 3.3, 4.5, 0, 1.5); [redwin(k, s * 3.6, -0.18, 2.4, 0.6, 1.4) for s in (-1, 1)]; [redwin(k, s * 3.6, -0.16, 0.5, 0.6, 1.4) for s in (-1, 1)]; k.box((3.6, 1.6, 1.6), (0, 0.9, 4.9), paint=CREAM, taper=0.9); cornice(k, 3.3, 1.5, 6.4, 0, 0.9)
    for s in (-1, 1):
        x = s * 1.95; k.lathe([(1.05, 0), (1.0, 0.5), (0.86, 0.8), (0.74, 2.6), (0.7, 4.2), (0.85, 4.6)], (x, -0.7, 0), 14, CREAM); k.lathe([(1.1, 0), (1.05, 0.42), (0.92, 0.52)], (x, -0.7, 0), 14, OCH); k.lathe([(0.9, 0.95), (0.84, 2.2), (0.78, 2.25)], (x, -0.7, 0), 14, GO)
        for i in range(6): a = i / 6 * math.tau; q = k.mark(); k.prism([(-0.38, 0), (0.38, 0), (0, 1.1)], -0.82, -0.7, GO); k.at(q, x, -0.7, 2.15, math.degrees(a))
        k.lathe([(0.8, 4.5), (1.45, 5.3), (1.6, 5.7), (1.3, 5.75)], (x, -0.7, 0), 10, OCH); k.lathe([(1.62, 5.55), (1.66, 5.75), (1.4, 5.8)], (x, -0.7, 0), 10, GO); k.lathe([(0.26, 0.3), (0.18, 1.0), (0.13, 1.5), (0.2, 1.8), (0.08, 2.0)], (s * 0.86, -1.0, 0), 7, GO); k.ball(0.14, (s * 0.86, -1.0, 2.15), paint=GO, sub=1)
        k.pot(s * 3.4, -1.6, 0.4, 0.55, OCH, HEDGE, 1.4); k.tube([(s * 4.4, -1.2, 0), (s * 4.4, -1.2, 2.2)], 0.09, CREAM, n=6); k.ball(0.26, (s * 4.4, -1.2, 2.4), scale=(1.3, 1.3, 0.7), paint=BLUEL, sub=1)
    k.hole(-0.45, 1.2, 2.7, 0, 0.1, 0.5, INN, 0.5); k.arch(-0.7, -0.3, 1.2, 2.7, 0.22, GO, 0, 0.1, 0.5); k.prism([(-0.5, 4.5), (0, 4.8), (0.5, 4.5), (0.2, 3.4), (0, 3.0), (-0.2, 3.4)], -0.55, -0.35, RED); crest(k, 0, -0.55, 3.6, 0.62); k.box((2.6, 1.2, 0.18), (0, -1.5, 0), paint=RED)
    return k
def church(n):
    """The Blood Knights' hall: a round hall under a red dome, red glass all round, the winged gem over its door."""
    k = Cap(n, 64, ST); tower(k, 0, 1.0, 3.1, 4.4, crown=False, wins=10, cap='dome'); [tower(k, s * 4.0, 0.4, 0.95, 3.8, s=0.8, wins=4) for s in (-1, 1)]; gate(k, -2.5, 1.6, 2.8, 0, 0.3, paint=GLASS, t=0.42); k.box((3.2, 1.0, 0.3), (0, -2.9, 0), paint=ST.trim); k.box((1.4, 1.6, 0.06), (0, -3.2, 0.3), paint=RED); crest(k, 0, -2.75, 3.4, 0.75, lit('#ffe070', '#f0b030', 0.35)); flagr(k, -2.1, -2.3, 1.1, 3.4); flagr(k, 2.1, -2.3, 1.1, 3.4); cypress(k, -5.4, -0.6, 2.2); cypress(k, 5.4, -0.6, 2.2); return k
def den(n):
    """Murder Row: a violet-shadowed front, drapes slung over its door, a tankard sign, crates in the dark."""
    global RED, OCH; keep = RED, OCH; RED, OCH = CLOTH, P('#6e4a3a', '#866050', 0.72, 0.2); k = Cap(n, 65, DARK); D = P('#5e5276', '#746890', 0.72, 0.2); house(k, 6.4, 3.6, 3.4, upper=(4.2, 2.6, 1.6), st=D, wins=()); [redwin(k, s * 2.1, -1.78, 1.3, 0.95, 1.5, paint=lit('#a02060', '#701040', 0.25)) for s in (-1, 1)]; k.awning(0, -1.9, 3.2, 2.7, 3.2, 1.6, [CLOTH, P('#44204a', '#5a2c60')], 5, 0.3); [k.cyl(0.09, 0.08, 2.75, (s * 1.55, -3.4, 0), n=6, paint=OCH) for s in (-1, 1)]; k.sign(2.9, -1.8, 2.6); k.crates([(-2.6, -2.6, 0.8, 12), (-2.4, -3.3, 0.55, 40)]); k.keg(2.7, -2.7, 0.42); RED, OCH = keep; return k
def market(n):
    """The Bazaar: a bowed two-storey front hung with red, its awning over counters, a blue crystal in the crown over its roof."""
    k = Cap(n, 66, ST); k.lathe([(3.9, 0), (3.8, 0.4), (3.6, 2.8)], (0, 1.2, 0), 18, CREAM); k.lathe([(3.65, 2.7), (4.0, 2.9), (4.05, 3.2), (3.6, 3.25)], (0, 1.2, 0), 18, OCH); k.lathe([(3.4, 3.2), (3.3, 4.9)], (0, 1.2, 0), 18, CREAM); k.lathe([(3.35, 4.8), (3.85, 5.1), (3.9, 5.4), (3.2, 5.42)], (0, 1.2, 0), 18, OCH); k.lathe([(3.92, 5.28), (3.96, 5.44), (3.6, 5.5)], (0, 1.2, 0), 18, GO)
    for a in (-52, -26, 0, 26, 52): m = k.mark(); redwin(k, 0, -3.32, 3.5, 0.62, 1.1); k.at(m, 0, 1.2, 0, a)
    gate(k, -2.5, 1.4, 2.3, 0, 0.1, t=0.3)
    for s in (-1, 1): k.awning(s * 2.3, -1.5, 2.3, 2.1, 2.7, 1.5, [RED, GO], 5, 0.26); k.box((2.0, 0.7, 0.95), (s * 2.3, -2.5, 0), paint=OCH); k.box((2.2, 0.9, 0.1), (s * 2.3, -2.5, 0.95), paint=GO); k.goods(s * 2.3, -2.5, 1.02, 1.8, 0.4, 6); flagr(k, s * 3.3, -1.2, 2.6, 4.9, 0.7)
    [k.fin([(s * 0.5, 0.6, 5.5), (s * 1.0, 0.6, 6.3), (s * 0.7, 0.6, 7.4)], [0.4, 0.4, 0.03], [0.24, 0.22, 0.03], GO) for s in (-1, 1)]; k.lathe([(0.02, 0), (0.4, 0.6), (0.02, 1.7)], (0, 0.6, 5.7), 6, lit('#7088ff', '#4058e8', 0.3)); return k
def tavern(n):
    """The Wayfarer's Rest: a long front with two great arches of blue light, a balcony of red glass and planters over them."""
    k = Cap(n, 67, ST); house(k, 8.4, 3.8, 3.4, upper=(6.4, 2.8, 1.8), door=False, wins=()); [gate(k, -1.9, 1.9, 2.5, s * 1.7, 0.1, t=0.4) for s in (-1, 1)]; [redwin(k, s * 3.6, -1.86, 1.2, 0.5, 1.3) for s in (-1, 1)]; k.lathe([(0.9, 3.3), (1.7, 3.9), (1.8, 4.2), (1.5, 4.2)], (0, -1.5, 0), 14, OCH); [k.bush(x, -2.0, 0.4) for x in ()]; [k.ball(0.36, (x, -1.9 - 0.2 * (x == 0), 4.35), paint=HEDGE, sub=1, jitter=0.08) for x in (-0.9, 0, 0.9)]; k.sign(0, -2.0, 2.6); k.table(-3.2, -3.0, 0.95); k.table(3.2, -3.0, 0.95); crest(k, 0, 0.0, 6.0, 0.8); k.cyl(0.3, 0.3, 0.3, (0, 0, 5.9), n=8, paint=OCH); return k
def blacksmith(n):
    k = Cap(n, 68, ST); house(k, 5.4, 1.8, 3.2, 0, 1.2, door=False, wins=(-1, 1)); k.awning(0, 0.3, 5.0, 2.6, 3.1, 2.4, [RED, OCH], 8, 0.26); [k.cyl(0.12, 0.1, 2.6, (s * 2.35, -2.0, 0), n=6, paint=GO) for s in (-1, 1)]; k.lathe([(1.0, 0), (0.8, 0.6), (1.0, 1.0), (0.8, 1.0), (0.7, 0.7)], (-1.1, -0.6, 0), 10, OCH); k.flame(-1.1, -0.6, 0.85, 0.9); k.anvil(0.7, -1.0, 1.1, 8); k.rack(2.0, -0.2, -6); k.star(0, 0.26, 2.2, 0.4, GO, 6); return k
def home_a(n): k = Cap(n, 69, ST); house(k, 5.0, 3.6, 2.9, upper=(3.4, 2.6, 1.5)); cypress(k, -3.1, -1.4, 2.0); cypress(k, 3.1, -1.4, 2.0); k.box((0.3, 0.3, 0.5), (0, 0.2, 5.3), paint=GO); return k
def home_b(n): k = Cap(n, 70, ST); tower(k, 0, 0.4, 2.0, 3.6, crown=False, wins=6, cap='dome'); gate(k, -1.9, 1.1, 2.1, 0, 0.1, t=0.26); k.box((2.0, 0.8, 0.18), (0, -2.3, 0), paint=ST.trim); k.pot(2.3, -1.4, 0.36, 0.5, OCH, HEDGE); k.pot(-2.3, -1.4, 0.36, 0.5, OCH, HEDGE); return k
def gate_(n):
    """The Shepherd's Gate from within: twin red-domed towers and the arch between, low as the city sees it."""
    k = Cap(n, 71, ST); [tower(k, s * 4.6, 0.6, 1.2, 3.0, crown=False, wins=4, cap='dome') for s in (-1, 1)]; k.arch(-0.2, 0.9, 6.0, 4.1, 0.55, CREAM, point=0.7); k.arch(-0.36, -0.1, 6.0, 4.1, 0.24, GO, point=0.7); crest(k, 0, 0.3, 4.5, 0.7); return k
def statue(n):
    """A golden phoenix on a pillar."""
    k = Cap(n, 72, ST); k.box((1.3, 1.3, 0.35), paint=OCH); k.lathe([(0.55, 0.3), (0.42, 1.6), (0.6, 1.9), (0.5, 2.0)], (0, 0, 0), 10, CREAM); k.ball(0.34, (0, 0, 2.5), scale=(0.8, 0.9, 1.3), paint=GO, sub=2); k.ball(0.18, (0, -0.2, 3.02), paint=GO, sub=1); k.cyl(0.07, 0, 0.22, (0, -0.36, 3.0), rot=(100, 0, 0), n=5, paint=OCH)
    for s in (-1, 1): [k.fin([(s * 0.2, 0, 2.6), (s * (0.75 + 0.15 * j), 0.05, 2.7 + 0.35 * j), (s * (0.9 + 0.1 * j), 0.1, 3.3 + 0.45 * j)], [0.3, 0.34, 0.03], [0.1, 0.08, 0.02], GO if j % 2 else RED) for j in range(3)]
    return k
def garden(k, leaves, tall):
    k.basin([(1.7, 0), (1.72, 0.4), (1.4, 0.46), (1.4, 0)], (0, 0, 0), 12, ST.trim); k.basin([(1.75, 0.32), (1.78, 0.44), (1.42, 0.5), (1.42, 0.38)], (0, 0, 0), 12, OCH); k.disc(1.42, (0, 0, 0.36), n=12, paint=HEDGE); BARK = P('#a08c70', '#b8a488', 0.7, 0.25)
    k.tube([(0, 0, 0.3), (0.1, 0.05, tall * 0.4), (-0.05, 0, tall * 0.75)], [0.3, 0.2, 0.14], BARK, n=7); [k.tube([(0.05, 0, tall * 0.5), (math.cos(a) * 0.8, math.sin(a) * 0.7, tall * 0.85)], [0.13, 0.05], BARK, n=5) for a in (0.5, 2.6, 4.4)]
    for x, y, z, r in ((0, 0, 1.1, 1.15), (0.95, 0.1, 0.9, 0.8), (-0.95, 0.1, 0.92, 0.82), (0.1, 0.8, 0.95, 0.8), (0.1, -0.75, 0.84, 0.78), (0.4, 0.1, 1.28, 0.7)): k.ball(r, (x, y, tall * z), scale=(1.1, 1.05, 0.68), paint=leaves, sub=2, jitter=0.09)
    [k.ball(0.3, (math.cos(a) * 1.05, math.sin(a) * 1.05, 0.55), paint=CYP if i % 2 else Paint('#6a1a24', top='#a03038', dark=0.6, blotch=0.4, smooth=True), sub=1, jitter=0.06) for i, a in enumerate(j * 1.05 for j in range(6))]; return k
def tree_a(n):
    """A golden tree of Eversong in a round bed."""
    return garden(Cap(n, 75, ST), Paint('#a8640c', top='#d08c1c', dark=0.6, blotch=0.45, smooth=True), 3.4)
def tree_b(n):
    """A crimson one."""
    return garden(Cap(n, 76, ST), Paint('#7a1c1e', top='#b03c30', dark=0.6, blotch=0.45, smooth=True), 2.8)
def crystal(n):
    """One of the green crystals that float over the streets, above its dish."""
    k = Cap(n, 73, ST); k.lathe([(0.75, 0), (0.6, 0.35), (0.3, 0.6), (0.24, 1.1), (0.6, 1.4), (0.66, 1.5), (0.4, 1.5)], (0, 0, 0), 10, CREAM); k.lathe([(0.67, 1.4), (0.7, 1.52), (0.5, 1.54)], (0, 0, 0), 10, GO); k.lathe([(0.02, 0), (0.42, 0.55), (0.5, 1.2), (0.3, 1.9), (0.02, 2.3)], (0, 0, 2.0), 6, GREENC); return k
def planter(n):
    """A curbed bed: clipped hedge, a gold cypress and a crimson one, a blue street lamp."""
    k = Cap(n, 74, ST); k.box((2.6, 1.3, 0.34), paint=ST.trim, bevel=0.06); k.box((2.72, 1.42, 0.12), (0, 0, 0.3), paint=OCH); k.box((2.3, 1.0, 0.45), (0, 0, 0.36), paint=HEDGE, bevel=0.12); k.ball(0.42, (-0.7, 0, 1.6), scale=(0.85, 0.85, 2.3), paint=CYP, sub=2, jitter=0.04); k.ball(0.55, (0.72, 0.1, 1.35), scale=(1.1, 1, 0.9), paint=Paint('#6a1a24', top='#a03038', dark=0.6, blotch=0.4, smooth=True), sub=2, jitter=0.1); k.tube([(0.1, -0.35, 0.4), (0.1, -0.35, 2.2)], [0.1, 0.06], CREAM, n=6); k.ball(0.22, (0.1, -0.35, 2.35), scale=(1.4, 1.4, 0.7), paint=BLUEL, sub=1); k.cyl(0.36, 0.05, 0.16, (0.1, -0.35, 2.48), n=8, paint=GO); return k
if __name__ == '__main__': main({**{f.__name__: f for f in (sanctum, fountain, barracks, church, den, market, tavern, blacksmith, home_a, home_b, statue, crystal, planter, tree_a, tree_b)}, 'gate': gate_}, 'sm')
