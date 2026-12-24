# Outland's and Northrend's bosses' own weapons and shields (src/engine/bossLootFar.ts), each after WoW's item of the name
# beside it, from its picture or its icon (the census and a verdict each: gear_weapons/boss-loot-far-brief.md on the models
# branch). weapons.py builds them with the rest, in the same frame as weapons_bosses.py's, on its shorthands.
import math
from mathutils import Vector as V
from weaponkit import C, mix, smooth, arc, flip, move, both
from weapons_bosses import (turn, two, around, P, held, shank, long, shaft, axe_haft, rod, crescent, runes, bough, claws, plates, studs, spearhead, cluster_wand)

B = {}
def weapon(fn): B[fn.__name__] = fn; return fn
def use(**shapes): globals().update(shapes) # (weapons.py's: limb, bow, grip, xbow, face, heater, lay)

# ── Shorthands ────────────────────────────────────────────────────────────────────────────────────────────────────────
def both_ys(fn, y): [fn(q) for q in (-y, y)]
def lit(w, o, col, y=0.03, edge=None, n=2, t=0.01): both_ys(lambda q: P(w, o, n, t=t, inset=0.01, col=col, edge=edge or col, y=q), y) # a lit or inlaid shape on both faces
def vein(w, pts, col, y=0.03, r=0.009): both_ys(lambda q: w.tube([(x, q, z) for x, z in smooth(pts, 3)], r, col, sides=4), y) # a line drawn on both faces
def orb(w, z, r, col, hot, x=0, y=0, tall=1.0): w.ball((x, y, z), (r, r, r * tall), col, sides=10, rings=7, top=C(hot))
def burst(w, c, n, r0, L, r, col, tip, tilt=0.0, off=0.0, sides=5): around(n, lambda a, b, k: w.spike((c[0] + a * r0, c[1], c[2] + b * r0), (a, tilt, b), L, r, col, tip, sides=sides), off) # spikes about a point, in the weapon's own plane
def rays(w, z, n, r0, L, r, col, tip, up=0.3, off=0.0): around(n, lambda a, b, k: w.spike((a * r0, b * r0, z), (a, b, up), L, r, col, tip), off) # spikes about the shaft
def ring_(w, z, R, r, cols, a0=0, a1=360, n=16, x=0): w.tube([(x + R * math.cos(math.radians(a0 + (a1 - a0) * k / n)), 0, z + R * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)], r, cols, sides=6)
def wing(w, at, s, n, L, col, tip, a0=80, a1=-10, wd=0.05, y=0.0): # a fan of feathers out to one side
    for k in range(n): a = math.radians(a0 + (a1 - a0) * k / max(1, n - 1)); w.feather((at[0] + 0.01 * k * s, at[1] + y - 0.006 * k, at[2] - 0.012 * k), (math.cos(a) * s, 0, math.sin(a)), L * (1 - 0.09 * k), wd, col, tip)
def quill(w, at, d, L, wd, col, tip): # a feather lying flat in a bow's own plane
    at, d = V(at), V(d).normalized(); u = V((-d.y, d.x, 0)); c, t = C(col), C(tip); rings = []
    for s, k in ((0, 0.3), (0.3, 0.95), (0.62, 1.0), (0.85, 0.65), (1, 0.03)): q = at + d * L * s; rings.append([q + V((0, 0, 0.01)), q + u * wd * k, q - V((0, 0, 0.01)), q - u * wd * k])
    w.loft(rings, [[mix(c, t, i / 3) * k for k in (1.12, 0.84, 0.84, 1.12)] for i in range(4)])
def spine_(w, on, x0, z0, x1, z1, r, col, tip): w.tube([(q[0], on(*q) - 0.012, q[1]) for q in [(x0 + (x1 - x0) * k / 5, z0 + (z1 - z0) * k / 5) for k in range(6)]], [r * 0.8, r, r, r * 0.8, r * 0.6, r * 0.3], [C(col), C(tip)] * 3, sides=5) # a rib down a shield's face
def one(w, *a, **k): held(w, *a, **k)
def hilt(w, z, half, col, tip, drop=0.0, r=0.036): two(lambda s, f: w.horn([(0.02 * s, 0, z), (half * 0.6 * s, 0, z + drop * 0.4), (half * s, 0, z + drop)], r, col, tip)) # a horned crossguard

# ── Hellfire Citadel's Ramparts, the Blood Furnace ───────────────────────────────────────────────────────────────────
@weapon
def hellreaver(w):  # Hellreaver: a flat-ended slab of dark steel veined with lava, on a long pole
    w.haft(-0.95, 0.9, 0.036, 'dark'); w.wrap(-0.26, 0.26, 0.041, 'leatherdark', 'soot', turns=7); w.pommel(-0.99, 0.055, 'dark')
    P(w, [(-0.07, 0.8, 1), (-0.1, 1.2), (-0.15, 1.7), (-0.21, 2.1, 1), (-0.02, 2.02, 1), (0.19, 2.16, 1), (0.15, 1.7), (0.1, 1.2), (0.07, 0.8, 1)], 3, t=0.04, inset=0.045, col='dark', edge=(0xb04a28, 'm'))
    lit(w, [(0, 1.0, 1), (-0.07, 1.4), (-0.11, 1.9, 1), (0.1, 1.94, 1), (0.06, 1.4)], 'emberred', 0.036); vein(w, [(0, 1.05), (-0.03, 1.2), (0.03, 1.36), (-0.04, 1.54), (0.04, 1.7), (-0.03, 1.9)], 'g_fire', 0.046); vein(w, [(0.03, 1.36), (0.07, 1.5), (0.09, 1.84)], 'g_red', 0.045)
    hilt(w, 0.8, 0.2, 'dark', 'rust', 0.1, 0.045)
@weapon
def feltooth(w):  # Feltooth Eviscerator: grey steel lined with fel green, notched at its root, a green stone in the cross
    P(w, [(-0.07, 0.08, 1), (-0.1, 0.2, 1), (-0.06, 0.24, 1), (-0.085, 0.36, 1), (-0.05, 0.4, 1), (-0.055, 0.66), (0.02, 0.9, 1), (0.075, 0.6), (0.075, 0.08, 1)], 2, t=0.032, inset=0.034, col='grey', edge='white'); vein(w, [(0.0, 0.14), (-0.01, 0.4), (0.01, 0.74)], 'g_green', 0.034)
    w.box((0, 0, 0.06), (0.13, 0.05, 0.045), 'grey', 'bright', bev=0.4); w.gem((0, -0.055, 0.07), 0.034, 'g_green', 'steel'); shank(w, 'leather', 'leatherdark', 'grey')
@weapon
def blood_knight_shield(w):  # Blood Knight Defender: a red-gold heater, a hawk's folded wing in relief on its field
    on = face(w, heater(0.4, 0.5, -0.56), 'emberred', 'bronze', rim_w=0.12, depth=0.13, rim_edge='gold')
    for r, (n, L, z0) in enumerate(((5, 0.5, 0.1), (5, 0.34, 0.2), (4, 0.2, 0.3))):
        for k in range(n):
            x = -0.2 + 0.4 * k / (n - 1); q = z0 - L * (1 - 0.35 * abs(k / (n - 1) - 0.35)); lay(w, smooth([(x + 0.05, z0 + 0.06), (x - 0.05, z0 + 0.06), (x * 0.8 - 0.045, (z0 + q) / 2), (x * 0.62, q, 1), (x * 0.8 + 0.045, (z0 + q) / 2)], 2, closed=True), on, C('tan') * (0.85 + 0.17 * r), 'palegold', t=0.024 + 0.012 * r, inset=0.014)
    lay(w, smooth([(-0.28, 0.24, 1), (-0.1, 0.4), (0.12, 0.42), (0.27, 0.3, 1), (0.16, 0.26), (0, 0.29), (-0.14, 0.25)], 3, closed=True), on, 'tan', 'palegold', t=0.062, inset=0.025); studs(w, [(x * s, z) for s in (1, -1) for x, z in ((0.36, 0.42), (0.38, 0.1), (0.3, -0.2))], 'palegold')
@weapon
def crystalfire_staff(w):  # Crystalfire Staff: blue steel, two tall fins about a bright white orb, a small one at the foot
    shaft(w, 'blued', 0.96, (-0.3, 0.34, 0.62, 0.92), 'steel', 'navy', 'soot', foot='spike')
    two(lambda s, f: P(w, f([(0.03, 0.9, 1), (0.16, 1.0), (0.2, 1.2), (0.12, 1.5), (0.03, 1.66, 1), (0.09, 1.36), (0.1, 1.16), (0.03, 1.04, 1)]), 3, t=0.05, inset=0.03, col='blued', edge='ice')); orb(w, 1.24, 0.085, 'g_blue', 'g_white'); w.crystal((0, 0, 1.3), (0, 0, 1), 0.26, 0.04, 'g_blue', 'g_white')
@weapon
def warsong_axe(w):  # Warsong Howling Axe: a broad pale half moon with two holes to sing through, green cloth at the haft
    axe_haft(w, 'bark', 1.24, a='moss', b='leather', metal='grey')
    P(w, [(0.04, 1.2, 1), (0.2, 1.16), (0.36, 1.42, 1), (0.6, 1.2), (0.66, 0.92), (0.54, 0.6), (0.3, 0.44, 1), (0.26, 0.62), (0.32, 0.76, 1), (0.2, 0.84), (0.24, 0.94, 1), (0.04, 0.94, 1)], 3, t=0.036, inset=0.05, col='steel', edge='white', cut=lambda x, z: x > 0.42)
    lit(w, [(q * math.cos(a) + 0.44, q * math.sin(a) + 1.02) for q, a in [(0.055, k * math.pi / 4) for k in range(8)]], 'soot', 0.034, 'bronze'); lit(w, [(0.045 * math.cos(k * math.pi / 4) + 0.46, 0.045 * math.sin(k * math.pi / 4) + 0.82) for k in range(8)], 'soot', 0.034, 'bronze')
    w.box((0, 0, 1.07), (0.075, 0.065, 0.15), 'bronze', 'gold', bev=0.3); w.spike((-0.06, 0, 1.07), (-1, 0, 0.2), 0.2, 0.05, 'steel', 'white'); w.wrap(0.72, 0.88, 0.05, 'moss', 'green', turns=3)
@weapon
def adamantine_repeater(w):  # Adamantine Repeater: bare grey machined steel, straight arms like blades
    p = xbow(w, 'dark', 'grey', 'steel', half=0.52, sweep=0.16, thick=0.042, wood_edge='grey')
    two(lambda s, f: w.box((0.3 * s, p[2][1] - 0.02, 0.03), (0.13, 0.03, 0.03), 'steel', 'bright', bev=0.4, rot=0.1 * s)); w.ball((0, -0.42, 0.03), (0.09, 0.17, 0.08), 'grey', sides=8, rings=6, top=C('steel'))
@weapon
def willbreaker(w):  # The Willbreaker: a plain leaf of steel wrapped in fire from the hilt up
    two(lambda s, f: P(w, f([(0.0, 0.1, 1), (0.12, 0.14), (0.09, 0.26), (0.17, 0.36, 1), (0.1, 0.44), (0.12, 0.56), (0.18, 0.7, 1), (0.1, 0.74), (0.12, 0.88), (0.15, 1.02, 1), (0.08, 1.04), (0.09, 1.2, 1), (0.0, 1.16, 1)]), 3, t=0.02, inset=0.03, col='g_fire', edge='g_yellow'))
    w.blade([(0.1, .06), (0.5, .075), (0.95, .07), (1.28, 0)], 'grey', 'white', core='dark', t=0.034); w.guard(0.07, 0.16, 'copper', tip='gold', sweep=0.05); one(w, 'leather', 'leatherdark', 'copper')
@weapon
def diamond_sledge(w):  # Diamond-Core Sledgemace: a star of white-blue plates open about a diamond
    axe_haft(w, 'dark', 0.62, low=-0.24, a='navy', b='soot', metal='steel', r=0.038); H = 0.84; w.crystal((0, 0, H - 0.13), (0, 0, 1), 0.28, 0.12, 'g_blue', 'g_white', sides=6)
    around(4, lambda c, s, k: (P(w, [(0.1, H - 0.1, 1), (0.26, H - 0.14, 1), (0.2, H), (0.3, H + 0.14, 1), (0.1, H + 0.08, 1)], 2, t=0.05, inset=0.03, col='steel', edge='white') if k == 0 else P(w, turn([(0.1, H - 0.1, 1), (0.26, H - 0.14, 1), (0.2, H), (0.3, H + 0.14, 1), (0.1, H + 0.08, 1)]), 2, t=0.05, inset=0.03, col='steel', edge='white') if k == 2 else w.box((0, s * 0.15, H), (0.08, 0.04, 0.12), 'steel', 'white', bev=0.6)))
    w.spike((0, 0, H + 0.12), (0, 0, 1), 0.18, 0.05, 'ice', 'white'); w.band(0.64, 0.06, 0.1, 'blued')
# ── The Slave Pens, the Underbog ─────────────────────────────────────────────────────────────────────────────────────
@weapon
def bleeding_hollow(w):  # Bleeding Hollow Warhammer: rough iron plates bolted crosswise, a spike on top, red cloth
    w.haft(-0.24, 0.66, 0.036, 'wooddark'); one(w, 'crimson', 'soot', 'dark'); H = 0.84
    P(w, both([(0, H - 0.2, 1), (0.1, H - 0.14, 1), (0.26, H - 0.24, 1), (0.21, H), (0.28, H + 0.16, 1), (0.11, H + 0.12, 1), (0, H + 0.34, 1)]), 1, t=0.055, inset=0.04, col='grey', edge='bright'); [w.box((0, s * 0.11, H), (0.06, 0.07, 0.16), 'dark', 'steel', bev=0.4) for s in (1, -1)]
    [w.spike((0, s * 0.15, H), (0, s, 0.2), 0.12, 0.045, 'dark', 'steel', sides=4) for s in (1, -1)]; w.wrap(0.52, 0.64, 0.045, 'red', 'crimson', turns=3)
@weapon
def phosphor_blade(w):  # Phosphorescent Blade: a clean straight sword with a curved gold guard and a red stone
    w.blade([(0.09, .058), (0.6, .054), (1.12, .048), (1.32, 0)], 'white', 'white', core='ice', t=0.03, core_w=0.2); w.guard(0.07, 0.21, 'gold', sweep=0.09, tip='palegold', h=0.038); w.gem((0, -0.04, 0.07), 0.03, 'gemred', 'palegold'); one(w, 'tan', 'leather', 'gold')
@weapon
def spore_reed(w):  # Calming Spore Reed: a gold-green reed gripping lumps of bright green
    cluster_wand(w, 'moss', 'oldgold', 'palegold', 'g_green', 'g_fel', 'g_fel'); [orb(w, z, r, 'g_green', 'g_fel', x, y) for x, y, z, r in ((0.12, 0.03, 0.72, .026), (-0.1, -0.03, 0.66, .02), (0.05, 0.05, 0.84, .017))]
@weapon
def coilfang_needler(w):  # Coilfang Needler: dark scaled green over the stock, a lens in it, steel-shod wooden arms
    p = xbow(w, 'moss', 'dark', 'steel', wood_edge='green', cols=[C('moss'), C('bark'), C('bark'), C('steel')], half=0.5, sweep=0.2)
    w.ball((0, -0.45, 0.05), (0.12, 0.22, 0.07), (0x2e4a22, 'm'), sides=9, rings=6, top=C('green')); w.ball((0, -0.45, 0.11), (0.05, 0.08, 0.03), 'g_green', sides=8); [w.ball((s * p[4][0], p[4][1], 0.03), 0.045, 'steel', sides=6, top=C('white')) for s in (1, -1)]
@weapon
def stalkers_fangs(w):  # The Stalker's Fangs: two hot red blades side by side from a black spider's hilt
    two(lambda s, f: P(w, f([(0.012, 0.12, 1), (0.02, 0.62), (0.05, 0.84, 1), (0.1, 0.6), (0.09, 0.3), (0.06, 0.12, 1)]), 3, t=0.028, inset=0.026, col='g_red', edge='g_fire'))
    w.ball((0, 0, 0.08), (0.07, 0.05, 0.06), 'black', sides=8, top=C('dark')); two(lambda s, f: [w.horn([(0.05 * s, 0, 0.08), (q * s, 0, 0.12 + u), (q * 1.05 * s, 0, u - 0.03)], 0.02, 'black', 'grey', sides=5) for q, u in ((0.19, 0.05), (0.16, -0.03))]); shank(w, 'soot', 'dark', 'black')
@weapon
def black_stalk(w):  # The Black Stalk: a twisted dark claw of a wand, a red spine of thorns up it
    bough(w, [(0, -0.22), (0.02, 0.0), (-0.02, 0.24), (0.02, 0.44), (0.1, 0.66), (0.04, 0.84)], (0.03, 0.022), 'bonedark'); w.wrap(-0.16, 0.06, 0.036, 'leatherdark', 'soot', turns=4)
    for k, (x, z) in enumerate(((0.03, 0.44), (0.07, 0.54), (0.1, 0.64), (0.09, 0.74), (0.05, 0.84))): w.spike((x, 0, z), (0.9, 0, 0.45), 0.18 - 0.018 * k, 0.03, 'redmetal', 'g_red'); w.spike((x, 0, z), (-1, 0, 0.5), 0.09, 0.022, 'crimson', 'red')
    two(lambda s, f: w.horn([(0, 0, 0.3), (0.1 * s, 0, 0.3), (0.14 * s, 0, 0.42)], 0.024, 'bonedark', 'bone'))
@weapon
def endbringer(w):  # Endbringer: a four-pointed star of violet and copper steel for a guard, a broad blade out of it
    w.blade([(0.2, .1), (0.5, .12), (1.2, .1), (1.68, 0)], 'violetsteel', 'ice', core='lilac', t=0.04, core_w=0.26)
    P(w, both([(0, -0.05, 1), (0.1, 0.04), (0.3, -0.02, 1), (0.18, 0.17), (0.26, 0.42, 1), (0.1, 0.3), (0, 0.4, 1)]), 2, t=0.06, inset=0.045, col=(0x7a5a8a, 'm'), edge='copper'); w.gem((0, -0.065, 0.15), 0.05, 'g_blue', 'copper'); long(w, 'navy', 'violet', 'copper')
@weapon
def stormshield(w):  # Stormshield of Renewal: a deep blue eye in a ring of dark hooked steel, silver line about it
    on = face(w, arc(0, 0, 0.42, 0, 345, 23), 'blued', 'navy', rim_w=0.2, depth=0.1, rim_edge='ice'); w.ball((0, -0.08, 0), (0.25, 0.09, 0.25), 'g_blue', sides=14, rings=7, top=C('blue')); w.band(0, 0.27, 0.05, 'steel', sides=18, axis='y', y=-0.09, fat=1.08)
    burst(w, (0, -0.05, 0), 12, 0.38, 0.16, 0.04, 'blued', 'ice', off=0.13)

# ── Auchindoun ───────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def warp_bow(w):  # Ethereal Warp-Bow: dim blue-violet limbs, motes of light where they join
    p = limb(0.95, 0.36, 0.07); bow(w, p, [0.05, 0.062, 0.058, 0.048, 0.056, 0.046, 0.034, 0.026, 0.014], [mix('violetsteel', 'navy', (k % 3) / 3) for k in range(8)], string='g_blue')
    for s in (1, -1): [orb(w, 0, r, 'g_blue', 'g_white', p[i][0] * s, p[i][1] - 0.03) for i, r in ((1, 0.045), (4, 0.055), (8, 0.035))]; w.feather((p[4][0] * s, p[4][1], 0), (0.7 * s, -0.7, 0), 0.22, 0.05, 'violetsteel', 'g_blue')
    grip(w, 0.05, 'violet', 'navy')
@weapon
def nexus_scepter(w):  # Grand Scepter of the Nexus-Kings: teal crescents about a violet light, one smaller at the foot
    shaft(w, 'teal', 0.96, (-0.24, 0.34, 0.9), 'tealdark', 'leather', 'leatherdark', foot=None)
    for z, d, k in ((0.98, 1, 1.0), (-0.88, -1, 0.6)):
        orb(w, z + 0.16 * d * k, 0.09 * k, 'g_violet', 'g_pink')
        for s in (1, -1):
            o = [(0.03, 0), (0.17 * k, 0.08 * k), (0.2 * k, 0.24 * k), (0.12 * k, 0.42 * k, 1), (0.13 * k, 0.24 * k), (0.03, 0.1 * k)]; o = [(x * s, z + q * d, *r) for x, q, *r in o]; P(w, o if s * d > 0 else list(reversed(o)), 3, t=0.05, inset=0.025, col='teal', edge=(0x8ae0d0, 'm'))
        w.crystal((0, 0, z + 0.2 * d * k), (0, 0, d), 0.3 * k, 0.045 * k, 'g_violet', 'g_pink')
@weapon
def warpstorm_blade(w):  # Warp-Storm Warblade: a blade that forks and flares wide at its end, violet light in the crook
    P(w, both([(0, 0.12, 1), (0.05, 0.12, 1), (0.05, 0.6), (0.09, 0.86), (0.24, 1.2, 1), (0.07, 1.14), (0, 1.08, 1)]), 3, t=0.034, inset=0.03, col='steel', edge='white'); w.crystal((0, 0, 1.0), (0, 0, 1), 0.34, 0.045, 'g_violet', 'g_pink'); lit(w, both([(0, 0.6, 1), (0.03, 0.8), (0, 1.04, 1)]), 'g_violet', 0.034)
    orb(w, 0.09, 0.06, 'g_teal', 'g_white'); hilt(w, 0.07, 0.18, 'teal', 'ice', 0.14); one(w, 'violet', 'navy', 'teal')
@weapon
def twinblade_mastery(w):  # Twinblade of Mastery: two curved blades that all but meet, a rune ring between, brass hilt
    two(lambda s, f: P(w, f([(0.02, 0.1, 1), (0.1, 0.2), (0.14, 0.42), (0.1, 0.64), (0.015, 0.84, 1), (0.06, 0.58), (0.07, 0.4), (0.02, 0.22, 1)]), 3, t=0.03, inset=0.022, col='steel', edge='white')); ring_(w, 0.36, 0.04, 0.01, 'g_blue', n=10)
    w.box((0, 0, 0.07), (0.075, 0.045, 0.04), 'brass', 'palegold', bev=0.5); shank(w, 'tan', 'leather', 'brass')
@weapon
def ironstaff(w):  # Ironstaff of Regeneration: a flat gold cross with rounded arms, a blue stone in its heart
    shaft(w, 'boneold', 0.98, (-0.24, 0.34, 0.66, 0.94), 'gold', 'crimson', 'leatherdark'); H = 1.22
    o = [(r * math.sin(a), H + r * math.cos(a)) for k in range(4) for a, r in ((k * math.pi / 2 - 0.36, 0.25), (k * math.pi / 2, 0.28), (k * math.pi / 2 + 0.36, 0.25), (k * math.pi / 2 + math.pi / 4, 0.15))]
    w.plate(list(reversed(o)), t=0.07, inset=0.045, col='oldgold', edge='palegold', inner='gold', inner_w=0.03); w.gem((0, -0.075, H), 0.075, 'gemblue', 'palegold')
@weapon
def harvester_souls(w):  # The Harvester of Souls: a violet crescent, a horned back, pink runes burning at the eye
    axe_haft(w, 'violet', 0.8, low=-0.26, a='navy', b='soot', metal='purple', r=0.036); H = 0.66; crescent(w, 0.05, H, 0.36, 'violetsteel', 'lilac', reach=0.42, neck=0.1, inner='violet')
    P(w, [(-0.04, H - 0.08, 1), (-0.04, H + 0.1, 1), (-0.12, H + 0.2), (-0.1, H + 0.38, 1), (-0.24, H + 0.2), (-0.2, H + 0.02, 1), (-0.3, H - 0.1, 1), (-0.14, H - 0.08)], 2, t=0.036, inset=0.03, col='violetsteel', edge='lilac'); w.ball((0, 0, H), (0.09, 0.055, 0.09), 'purple', sides=8); runes(w, (H - 0.05, H + 0.05), 'g_pink', y=0.06)
@weapon
def shaarde_lesser(w):  # Shaarde the Lesser: a jagged violet crystal of a blade, blue-black where it breaks from the hilt
    P(w, [(-0.06, 0.1, 1), (-0.13, 0.4, 1), (-0.1, 0.52, 1), (-0.2, 0.86, 1), (-0.04, 1.3, 1), (0.12, 1.02, 1), (0.13, 0.7, 1), (0.08, 0.6, 1), (0.1, 0.36, 1), (0.05, 0.1, 1)], 1, t=0.07, inset=0.075, col='g_violet', edge='lilac', eth=0.01)
    for x, z, a, L in ((0.06, 0.16, 0.7, 0.3), (-0.06, 0.16, -0.7, 0.26), (0.03, 0.12, 1.3, 0.2)): w.crystal((x, 0, z), (a, 0, 1), L, 0.05, 'blue', 'g_blue')
    w.ball((0, 0, 0.08), (0.09, 0.06, 0.06), 'navy', sides=7, top=C('blued')); one(w, 'navy', 'soot', 'blued')
# ── Old Hillsbrad, the Sethekk Halls, the Shadow Labyrinth ───────────────────────────────────────────────────────────
@weapon
def timeshifted_dagger(w):  # Time-Shifted Dagger: a broad black triangle edged in bright steel, a white stone set in it
    P(w, both([(0, 0.06, 1), (0.05, 0.08, 1), (0.15, 0.2, 1), (0.11, 0.42), (0, 0.84, 1)]), 2, t=0.032, inset=0.045, col='dark', edge='white', inner='black', inner_w=0.015); both_ys(lambda q: w.box((0, q, 0.26), (0.035, 0.012, 0.035), 'g_white', 'g_white'), 0.034); w.guard(0.05, 0.1, 'grey', h=0.03, tip='bright'); shank(w, 'soot', 'dark', 'bright')
@weapon
def reaver_infinites(w):  # Reaver of the Infinites: one white ring-moon of a blade whose horns nearly close, on a red-wound pole
    axe_haft(w, 'dark', 1.3, a='red', b='leatherdark', metal='grey'); H = 1.1
    out = arc(0.3, H, 0.4, -140, 150, 14); inn = arc(0.2, H + 0.01, 0.21, 145, -135, 12); w.plate(out + inn, t=0.036, inset=0.04, col='white', edge='white'); w.box((0.02, 0, H), (0.09, 0.06, 0.12), 'redmetal', 'bright', bev=0.3); w.spike((-0.05, 0, H), (-1, 0, 0), 0.16, 0.05, 'grey', 'white'); w.spike((0, 0, 1.3), (0, 0, 1), 0.2, 0.045, 'grey', 'white')
@weapon
def bloodskull(w):  # Bloodskull Destroyer: a red-hot fist of petals and thorns on a bound bone haft
    w.haft(-0.26, 0.66, 0.038, 'bonedark'); one(w, 'leather', 'leatherdark', 'rust'); w.wrap(0.3, 0.54, 0.044, 'tan', 'leather', turns=4); H = 0.86; orb(w, H, 0.15, 'g_red', 'g_fire')
    for off, z, u, L in ((0.0, H - 0.08, 0.2, 0.22), (0.5, H + 0.02, 0.7, 0.26), (0.0, H + 0.08, 1.6, 0.26)): around(6, lambda a, b, k: w.spike((a * 0.11, b * 0.11, z), (a, b, u), L, 0.075, 'emberred', 'g_fire', sides=4), off)
@weapon
def venom_axe(w):  # Amani Venom-Axe: two notched green-lit blades back to back, a spike above
    axe_haft(w, 'bark', 0.84, low=-0.26, a='green', b='leatherdark', metal='grey', r=0.036); H = 0.68
    two(lambda s, f: P(w, f([(0.03, H + 0.1, 1), (0.2, H + 0.14), (0.34, H + 0.32, 1), (0.36, H + 0.12), (0.31, H + 0.02, 1), (0.36, H - 0.08, 1), (0.28, H - 0.28, 1), (0.16, H - 0.12), (0.03, H - 0.1, 1)]), 2, t=0.032, inset=0.04, col=(0x6a8a6a, 'm'), edge='g_green', cut=lambda x, z: abs(x) > 0.24)); w.box((0, 0, H), (0.06, 0.055, 0.12), 'dark', 'steel', bev=0.3); w.spike((0, 0, H + 0.1), (0, 0, 1), 0.28, 0.045, 'grey', 'g_green')
@weapon
def crow_reaper(w):  # Crow Wing Reaper: a teal butterfly of two great curling blades with sharp points above and below
    axe_haft(w, 'tealdark', 1.2, a='navy', b='soot', metal='teal'); H = 1.08
    two(lambda s, f: P(w, f([(0.03, H + 0.1, 1), (0.14, H + 0.12), (0.12, H + 0.3, 1), (0.36, H + 0.46, 1), (0.56, H + 0.2), (0.55, H - 0.08), (0.36, H - 0.42, 1), (0.36, H - 0.2), (0.22, H - 0.14), (0.2, H - 0.28, 1), (0.1, H - 0.14), (0.03, H - 0.12, 1)]), 3, t=0.036, inset=0.045, col='teal', edge='white', inner='tealdark', inner_w=0.015, cut=lambda x, z: abs(x) > 0.4))
    w.ball((0, 0, H), (0.09, 0.07, 0.1), 'tealdark', sides=8, top=C('teal')); w.spike((0, 0, H + 0.1), (0, 0, 1), 0.3, 0.045, 'teal', 'white')
@weapon
def nightmace(w):  # Terokk's Nightmace: a blunt dark iron drum on a wooden haft, a pyramid at each end
    w.haft(-0.26, 0.92, 0.04, 'woodlight'); one(w, 'leather', 'leatherdark', 'grey'); H = 0.84
    for s in (1, -1): w.box((0.12 * s, 0, H), (0.1, 0.115, 0.115), (0x5a5a6e, 'm'), 'violetsteel', bev=0.3); w.spike((0.21 * s, 0, H), (s, 0, 0), 0.16, 0.135, 'dark', 'steel', sides=4)
    w.box((0, 0, H), (0.05, 0.13, 0.13), 'dark', 'steel', bev=0.2); w.band(0.98, 0.06, 0.06, 'violetsteel')
@weapon
def shadowstaff(w):  # Terokk's Shadowstaff: violet and green horns curling about a white-pink star
    shaft(w, 'violet', 0.94, (-0.24, 0.34, 0.66), 'moss', 'navy', 'soot'); H = 1.24; orb(w, H, 0.1, 'g_pink', 'g_white'); burst(w, (0, 0, H), 8, 0.06, 0.12, 0.02, 'g_pink', 'g_white', sides=4)
    two(lambda s, f: (w.horn([(0.02 * s, 0, 0.9), (0.2 * s, 0, 1.0), (0.27 * s, 0, 1.24), (0.14 * s, 0, 1.46), (0.02 * s, 0, 1.42)], 0.05, 'violet', 'g_green', n=5), w.horn([(0.2 * s, 0, 1.04), (0.34 * s, 0, 1.04), (0.38 * s, 0, 1.2)], 0.032, 'green', 'g_green'), w.horn([(0.24 * s, 0, 1.32), (0.36 * s, 0, 1.42), (0.33 * s, 0, 1.58)], 0.032, 'violet', 'lilac')))
@weapon
def talon_anzu(w):  # Talon of Anzu: a raven's great grey talon bound in blue cloth
    P(w, [(-0.06, 0.04, 1), (-0.07, 0.26), (0.0, 0.5), (0.2, 0.7), (0.4, 0.74, 1), (0.24, 0.56), (0.13, 0.36), (0.075, 0.04, 1)], 4, t=0.05, inset=0.055, col='grey', edge='white', eth=0.01); w.wrap(-0.02, 0.16, 0.078, 'blue', 'navy', turns=4); shank(w, 'blue', 'navy', 'grey')
@weapon
def horrid_dreams(w):  # Greatsword of Horrid Dreams: a long thin blade of violet fading to pink, dark thorns at the hilt
    w.blade([(0.12, .05), (0.5, .046), (1.1, .04), (1.62, 0)], 'g_violet', 'g_pink', core='purple', t=0.03, core_w=0.34); [w.horn([(0.03 * s, 0, 0.1), (q * s, 0, 0.1 + u * 0.4), (q * 1.1 * s, 0, 0.1 + u)], 0.03, 'crimson', 'purple') for s in (1, -1) for q, u in ((0.18, 0.16), (0.13, 0.32), (0.15, -0.1))]; w.ball((0, 0, 0.09), (0.07, 0.05, 0.07), 'crimson', sides=8, top=C('purple')); one(w, 'soot', 'crimson', 'purple')
@weapon
def silvermoon_shield(w):  # Silvermoon Crest Shield: a pointed silver shield, a pale phoenix on sky blue
    o = [(0, 0.54), (0.26, 0.44), (0.4, 0.2), (0.38, -0.16), (0.22, -0.44), (0, -0.58), (-0.22, -0.44), (-0.38, -0.16), (-0.4, 0.2), (-0.26, 0.44)]; on = face(w, o, 'steel', (0x3c86c0, 'm'), rim_w=0.34, depth=0.12, rim_edge='white')
    lay(w, smooth([(0, 0.32, 1), (0.05, 0.2), (0.03, 0.06), (0.1, 0.16), (0.17, 0.28, 1), (0.18, 0.06), (0.1, -0.1), (0.05, -0.16), (0.09, -0.3, 1), (0, -0.22), (-0.09, -0.3, 1), (-0.05, -0.16), (-0.1, -0.1), (-0.18, 0.06), (-0.17, 0.28, 1), (-0.1, 0.16), (-0.03, 0.06), (-0.05, 0.2)], 2, closed=True), on, 'stonelight', 'white', t=0.03, inset=0.016)
@weapon
def whispering_blade(w):  # Whispering Blade of Slaying: a white blade in waves, teal scrollwork curling round its foot
    w.blade([(0.08, .04), (0.24, .05), (0.4, .036), (0.56, .042), (0.7, .028), (0.86, 0)], 'white', 'white', core='ice', t=0.026, bend=lambda z: 0.03 * math.sin(z * 13)); two(lambda s, f: w.horn([(0.02 * s, 0, 0.05), (0.13 * s, 0, 0.04), (0.16 * s, 0, 0.16), (0.08 * s, 0, 0.2)], 0.026, 'tealdark', 'g_teal', n=5)); w.gem((0, -0.04, 0.06), 0.028, 'g_teal', 'teal'); shank(w, 'tealdark', 'soot', 'teal')
@weapon
def netherwing_wand(w):  # Wand of the Netherwing: blue-violet wings cupped about a blue star, a finned foot
    rod(w, 'navy', 'soot', 'blued', 'blued', 0.36); orb(w, 0.56, 0.075, 'g_blue', 'g_white'); around(4, lambda c, s, k: w.horn([(c * 0.03, s * 0.03, 0.36), (c * 0.15, s * 0.15, 0.44), (c * 0.17, s * 0.17, 0.6), (c * 0.08, s * 0.08, 0.72)], 0.035, 'blued', 'violetsteel', n=4), 0.0)
    two(lambda s, f: P(w, f([(0.02, -0.14, 1), (0.14, -0.2), (0.16, -0.34, 1), (0.07, -0.26), (0.02, -0.28, 1)]), 2, t=0.03, inset=0.016, col='blued', edge='violetsteel'))
@weapon
def nexus_torch(w):  # Nexus Torch: a violet cage of four hooked bars, pink fire standing in it
    rod(w, 'violet', 'soot', 'purple', 'purple', 0.34); w.crystal((0, 0, 0.38), (0, 0, 1), 0.46, 0.075, 'g_pink', 'g_violet', sides=6); around(4, lambda c, s, k: w.horn([(c * 0.03, s * 0.03, 0.34), (c * 0.13, s * 0.13, 0.42), (c * 0.12, s * 0.12, 0.58), (c * 0.16, s * 0.16, 0.7)], 0.03, 'purple', 'teal', n=4), 0.4); w.band(0.36, 0.06, 0.07, 'teal')
# ── The Shattered Halls, the Steamvault, the Black Morass ────────────────────────────────────────────────────────────
@weapon
def firemaul(w):  # Firemaul of Destruction: four bronze blocks bound in a cross, fire bursting from every side
    axe_haft(w, 'dark', 1.0, a='leatherdark', b='soot', metal='dark'); H = 1.22; w.box((0, 0, H), (0.16, 0.16, 0.16), 'bronze', 'gold', bev=0.25); both_ys(lambda q: w.box((0, q, H), (0.07, 0.02, 0.07), 'g_fire', 'g_yellow', bev=0.4, rot=(0, math.pi / 4, 0)), 0.165)
    [w.box((0.2 * s, 0, H + 0.2 * u), (0.1, 0.12, 0.1), 'emberred', 'copper', bev=0.4, rot=(0, math.pi / 4, 0)) for s in (1, -1) for u in (1, -1)]; [w.crystal((x * 0.14, 0, H + z * 0.14), (x, 0, z), 0.3, 0.085, 'g_fire', 'g_yellow', sides=5) for x, z in ((1, 0), (-1, 0), (0, 1))]
@weapon
def hawk_bow(w):  # Skyfire Hawk-Bow: a golden hawk with its wings thrown wide, its feathers swept back
    p = limb(0.95, 0.38, 0.1); bow(w, p, [0.05, 0.056, 0.054, 0.05, 0.045, 0.04, 0.034, 0.026, 0.014], ['gold', 'palegold'], string='g_yellow')
    for s in (1, -1): [quill(w, (p[i][0] * s, p[i][1], 0.012 * (i % 2)), ((0.7 + 0.05 * i) * s, -0.8 + 0.06 * i, 0), 0.2 + 0.02 * i, 0.05, 'gold', 'g_yellow') for i in (2, 3, 4, 5, 6, 7)]
    w.ball((0, -0.08, 0), (0.06, 0.09, 0.055), 'gold', sides=8, top=C('palegold')); w.spike((0, -0.15, 0), (0, -1, -0.3), 0.11, 0.035, 'copper', 'palegold'); grip(w, 0.045, 'red', 'crimson')
@weapon
def runesong(w):  # Runesong Dagger: a black blade between horns, blue lightning inside it
    P(w, both([(0, 0.08, 1), (0.06, 0.1, 1), (0.1, 0.3), (0.065, 0.52), (0.08, 0.64, 1), (0, 0.92, 1)]), 3, t=0.032, inset=0.034, col='navy', edge='blued'); vein(w, [(0, 0.12), (0.03, 0.26), (-0.03, 0.42), (0.02, 0.58), (0, 0.8)], 'g_blue', 0.034, 0.012)
    hilt(w, 0.07, 0.17, 'bonedark', 'bone', 0.13); w.ball((0, 0, 0.07), (0.06, 0.05, 0.05), 'blued', sides=8); w.gem((0, -0.045, 0.07), 0.022, 'g_blue', None); shank(w, 'navy', 'soot', 'blued')
@weapon
def wrathtide_bow(w):  # Wrathtide Longbow: a violet demon's face at the grip, horns for limbs, orange eyes
    p = limb(0.95, 0.4, 0.08); bow(w, p, [0.066, 0.07, 0.062, 0.054, 0.046, 0.04, 0.032, 0.024, 0.012], [(0x4a2a6a, 'c'), (0x6a3c8c, 'c')], string='orange')
    w.ball((0, -0.05, 0), (0.15, 0.09, 0.11), (0x5a2e80, 'c'), sides=10, rings=7, top=C('violet')); w.box((0, -0.12, 0.035), (0.1, 0.03, 0.02), 'violet', 'lilac', bev=0.6)
    for s in (1, -1): w.ball((0.055 * s, -0.125, 0.005), 0.022, 'g_fire', sides=6); w.spike((0.04 * s, -0.12, -0.05), (0.2 * s, -0.3, 1), 0.08, 0.018, 'bone', 'cloth'); w.horn([(0.1 * s, -0.05, 0.05), (0.2 * s, -0.12, 0.09), (0.22 * s, -0.24, 0.06)], 0.034, 'bonedark', 'bone'); [w.spike((p[i][0] * s, p[i][1] - 0.02, 0), (0.6 * s, -1, 0), 0.12, 0.028, 'violet', 'orange') for i in (3, 5, 7)]
@weapon
def serpentcrest(w):  # Serpentcrest Life-Staff: a long golden serpent rising to an antlered, teal-frilled head
    shaft(w, 'gold', 1.0, (-0.5, -0.24, 0.34, 0.6, 0.8), 'palegold', 'teal', 'tealdark', r=0.032); w.tube([(0, 0, 0.96), (0.05, 0, 1.12), (-0.03, 0, 1.28), (-0.1, 0, 1.36), (-0.22, 0, 1.33)], [0.04, 0.055, 0.06, 0.055, 0.02], 'gold', sides=8)
    [P(w, [(-0.04 + 0.02 * k, 1.12 + 0.05 * k, 1), (0.14 + 0.06 * k, 1.1 + 0.13 * k, 1), (0.0, 1.24 + 0.06 * k, 1)], 1, t=0.02, inset=0.02, col='teal', edge='g_teal', y=0.02 * (1 - k)) for k in range(3)]
    [w.horn([(-0.06, 0.03 * s, 1.38), (0.08, 0.07 * s, 1.52), (0.28, 0.08 * s, 1.56), (0.44, 0.06 * s, 1.68)], 0.028, 'moss', 'palegold', n=4) for s in (1, -1)]; [w.ball((-0.13, 0.05 * s, 1.37), 0.018, 'g_fel', sides=6) for s in (1, -1)]
@weapon
def bloodfire_staff(w):  # Bloodfire Greatstaff: a black hooked claw closing on a ball of fire, a red-hot neck
    shaft(w, 'dark', 0.9, (-0.24, 0.32), 'rust', 'leather', 'leatherdark'); w.haft(0.7, 1.0, 0.03, 'g_red', grain=False); [w.band(z, 0.04, 0.04, 'dark') for z in (0.7, 0.8, 0.9, 1.0)]; orb(w, 1.24, 0.09, 'g_fire', 'g_yellow')
    two(lambda s, f: (w.horn([(0.02 * s, 0, 0.98), (0.2 * s, 0, 1.06), (0.24 * s, 0, 1.28), (0.1 * s, 0, 1.46)], 0.045, 'dark', 'rust', n=5), w.spike((0.18 * s, 0, 1.08), (s, 0, -0.5), 0.13, 0.035, 'dark', 'copper'), w.spike((0.22 * s, 0, 1.26), (s, 0, 0.4), 0.12, 0.03, 'dark', 'copper')))
@weapon
def latros_sword(w):  # Latro's Shifting Sword: a broad violet-white blade that bends to one side, rune-scored
    P(w, [(-0.05, 0.12, 1), (-0.1, 0.3), (-0.08, 0.6), (-0.14, 0.9), (-0.06, 1.16), (0.12, 1.34, 1), (0.14, 1.1), (0.1, 0.86), (0.13, 0.6), (0.1, 0.36), (0.15, 0.24, 1), (0.05, 0.12, 1)], 4, t=0.032, inset=0.045, col=(0xa8a4d8, 'm'), edge='white', inner='violetsteel', inner_w=0.016)
    lit(w, [(0, 0.3, 1), (-0.035, 0.5), (0.01, 0.8), (-0.03, 1.0, 1), (0.045, 0.8), (0.02, 0.5)], 'g_violet', 0.032); w.box((0, 0, 0.08), (0.11, 0.045, 0.05), 'purple', 'lilac', bev=0.5); w.gem((0, -0.05, 0.08), 0.028, 'g_blue', 'gold'); one(w, 'navy', 'violet', 'violetsteel')
@weapon
def quantum_blade(w):  # Quantum Blade: rose-violet steel, a jagged arrow of a tip above a narrow barbed waist
    P(w, both([(0, 0.12, 1), (0.08, 0.12, 1), (0.1, 0.3, 1), (0.055, 0.36), (0.06, 0.8), (0.13, 0.98, 1), (0.08, 1.04), (0.09, 1.2), (0.24, 1.26, 1), (0.13, 1.44), (0, 1.86, 1)]), 2, t=0.04, inset=0.045, col=(0x8a5a86, 'm'), edge=(0xf0c8e8, 'm'), inner=(0x5a3460, 'm'), inner_w=0.016)
    hilt(w, 0.09, 0.22, (0x5a3460, 'm'), 'lilac', 0.12); hilt(w, 0.03, 0.15, (0x5a3460, 'm'), 'lilac', -0.09, 0.03); long(w, 'violet', 'soot', (0x8a5a86, 'm'))
@weapon
def twilight_bow(w):  # Melmorta's Twilight Longbow: smoky violet limbs, scrolled discs of lilac at the grip
    p = limb(0.98, 0.36, 0.03); bow(w, p, [0.04, 0.05, 0.062, 0.058, 0.05, 0.042, 0.034, 0.024, 0.012], [(0x5c5470, 'c'), (0x7c7290, 'c')], squash=0.55)
    for s in (1, -1): w.band(0, 0.1, 0.05, 'violetsteel', sides=12, at=(0.2 * s, 0), y=-0.03, axis='z'); orb(w, 0, 0.055, 'g_violet', 'g_pink', 0.2 * s, -0.03); P(w, [(0.5 * s, 0, 1), (0.6 * s, 0.03), (0.72 * s, 0, 1), (0.6 * s, -0.03)][::s], 2, t=0.06, inset=0.01, col='violetsteel', edge='lilac', y=p[5][1] - 0.02)
    grip(w, 0.045, 'violet', 'soot', half=0.08)

# ── The Mechanar, the Botanica, the Arcatraz ─────────────────────────────────────────────────────────────────────────
@weapon
def edge_cosmos(w):  # Edge of the Cosmos: a pearly pink scimitar broken into steps at the tip, teal claws at the hilt
    P(w, [(-0.05, 0.12, 1), (-0.07, 0.4), (-0.04, 0.66), (0.0, 0.84, 1), (0.05, 0.86), (0.1, 1.08, 1), (0.16, 1.06), (0.3, 1.34, 1), (0.33, 1.06), (0.28, 0.76), (0.17, 0.46), (0.08, 0.12, 1)], 3, t=0.03, inset=0.07, col=(0xd8a0c8, 'c'), edge='white', inner=(0x9a5a8a, 'c'), inner_w=0.02, cut=lambda x, z: x > 0.08)
    [w.horn([(0, 0, 0.06), (q * s, 0, 0.04 + u), (q * 1.1 * s, 0, 0.14 + u)], 0.032, 'teal', 'g_teal') for s in (1, -1) for q, u in ((0.16, 0.05), (0.13, -0.08))]; w.ball((0, 0, 0.06), 0.06, 'teal', sides=8); one(w, 'tealdark', 'soot', 'teal')
@weapon
def sun_eater(w):  # The Sun Eater: a red-hot bar of a blade caged in black iron, a wide spiked black guard
    P(w, both([(0, 0.12, 1), (0.09, 0.12, 1), (0.105, 1.02, 1), (0.06, 1.12, 1), (0, 1.12, 1)]), 1, t=0.03, inset=0.03, col='g_red', edge='g_fire'); [w.box((0.1 * s, 0, 0.62), (0.022, 0.034, 0.52), 'black', 'dark') for s in (1, -1)]; [w.box((0, 0, z), (0.12, 0.042, 0.02), 'black', 'grey') for z in (0.42, 0.74, 1.12)]; w.box((0, 0, 0.58), (0.02, 0.042, 0.18), 'black', 'grey')
    w.box((0, 0, 0.08), (0.24, 0.05, 0.045), 'black', 'grey', bev=0.3); [w.spike((x, 0, 0.1), (x * 1.5, 0, 0.5 if x else -1), 0.12, 0.03, 'black', 'grey') for x in (-0.22, -0.13, 0.13, 0.22)]; one(w, 'leatherdark', 'soot', 'dark')
@weapon
def hyper_scythe(w):  # Plasma Rat's Hyper-Scythe: a silver arrow of a blade with hooked wings, chased steel down the pole
    w.haft(-0.95, 1.1, 0.032, 'grey'); [w.band(z, 0.038, 0.06, 'steel') for z in (-0.9, -0.5, 0.4, 0.9)]; w.wrap(-0.24, 0.24, 0.037, 'leatherdark', 'soot', turns=7); H = 1.1
    P(w, both([(0, H - 0.04, 1), (0.05, H), (0.2, H - 0.1, 1), (0.13, H + 0.12), (0.1, H + 0.22, 1), (0.18, H + 0.2, 1), (0.12, H + 0.44), (0, H + 0.98, 1)]), 3, t=0.036, inset=0.04, col='steel', edge='white', inner='grey', inner_w=0.016); w.spike((0, 0, -0.95), (0, 0, -1), 0.26, 0.05, 'steel', 'white')
@weapon
def stellaris(w):  # Stellaris: a wide slim bow of a blade in scrolled grey-violet, three spikes on its edge, violet orbs
    axe_haft(w, 'dark', 0.78, low=-0.26, a='soot', b='dark', metal='dark', r=0.034); H = 0.66
    P(w, [(0.03, H + 0.05, 1), (0.1, H + 0.14), (0.1, H + 0.32), (0.02, H + 0.52, 1), (0.22, H + 0.4), (0.31, H + 0.16), (0.32, H - 0.12), (0.2, H - 0.36), (-0.02, H - 0.46, 1), (0.1, H - 0.28), (0.1, H - 0.12), (0.03, H - 0.05, 1)], 4, t=0.034, inset=0.04, col='violetsteel', edge='ice')
    [w.spike((x, 0, H + z), (1, 0, z * 1.6), 0.14, 0.026, 'steel', 'white') for x, z in ((0.27, 0.26), (0.31, 0.0), (0.26, -0.26))]; vein(w, [(0.14, H + 0.28), (0.24, H + 0.2), (0.19, H + 0.06), (0.26, H - 0.06), (0.18, H - 0.2)], 'g_blue', 0.032, 0.007); orb(w, H, 0.075, 'g_violet', 'g_pink'); orb(w, -0.3, 0.05, 'g_violet', 'g_pink')
@weapon
def warpstaff(w):  # Warpstaff of Arcanum: a wooden pole, a hooked violet-red bloom at each end, a light in each
    shaft(w, 'wood', 0.98, (-0.24, 0.32, 0.92), 'copper', 'violet', 'soot', foot=None)
    for z, d, k in ((1.0, 1, 1.0), (-0.86, -1, 0.65)): orb(w, z + 0.2 * d * k, 0.1 * k, 'g_violet', 'g_pink'); around(4, lambda c, s, j: w.horn([(c * 0.03, s * 0.03, z), (c * 0.2 * k, s * 0.2 * k, z + 0.06 * d * k), (c * 0.23 * k, s * 0.23 * k, z + 0.24 * d * k), (c * 0.1 * k, s * 0.1 * k, z + 0.38 * d * k)], 0.06 * k, (0x8a3a78, 'c'), 'copper', n=5), 0.0)
@weapon
def forlorn_visions(w):  # Greatsword of Forlorn Visions: a broad teal blade cut slant, gold-rimmed, two red eyes at its root
    P(w, [(-0.13, 0.18, 1), (-0.13, 1.2), (-0.12, 1.5, 1), (0.1, 1.76, 1), (0.14, 1.2), (0.14, 0.18, 1)], 2, t=0.036, inset=0.05, col=(0x4aa898, 'm'), edge='white'); P(w, both([(0, 0.14, 1), (0.15, 0.14, 1), (0.16, 0.42, 1), (0.08, 0.5), (0, 0.72, 1)]), 2, t=0.05, inset=0.03, col='moss', edge='gold')
    [w.gem((0, -0.055, z), 0.032, 'g_red', 'palegold') for z in (0.32, 0.46)]; P(w, both([(0, 0.0, 1), (0.12, 0.0), (0.26, -0.03, 1), (0.22, 0.14), (0.27, 0.26, 1), (0.13, 0.2), (0, 0.22, 1)]), 2, t=0.055, inset=0.03, col='green', edge='gold'); long(w, 'moss', 'leatherdark', 'gold')
@weapon
def warp_thorn(w):  # Warp Splinter's Thorn: a black-violet thorn, barbed, violet light in its cracks
    P(w, both([(0, 0.04, 1), (0.05, 0.08, 1), (0.13, 0.24, 1), (0.07, 0.3), (0.1, 0.44, 1), (0.045, 0.5), (0, 0.86, 1)]), 2, t=0.04, inset=0.04, col=(0x2e1e3c, 'c'), edge='purple', eth=0.008); vein(w, [(0, 0.12), (0.03, 0.26), (-0.02, 0.4), (0, 0.62)], 'g_violet', 0.042, 0.013)
    w.horn([(0, 0, 0.06), (0.1, 0, 0.0), (0.12, 0, -0.1)], 0.03, (0x2e1e3c, 'c'), 'lilac'); w.tube([(0, 0, 0.06), (-0.012, 0, -0.06), (0.012, 0, -0.18), (0, 0, -0.26)], [0.042, 0.032, 0.034, 0.018], (0x3a2648, 'c'), sides=6); orb(w, -0.27, 0.04, 'g_violet', 'g_pink')
@weapon
def sunbird_aegis(w):  # Aegis of the Sunbird: a four-pointed star of pale stone, blue wedges between, light at its heart
    o = [(r * math.sin(a), r * math.cos(a)) for k in range(4) for a, r in ((k * math.pi / 2, 0.58), (k * math.pi / 2 + math.pi / 4, 0.27))][::-1]; on = face(w, arc(0, 0, 0.36, 0, 330, 11), 'stonelight', 'blue', rim_w=0.1, depth=0.06, rim_edge='white'); w.plate(o, t=0.05, inset=0.07, col='palestone', edge='white', inner='tan', inner_w=0.02, y=-0.09)
    w.ball((0, -0.13, 0), (0.1, 0.05, 0.1), 'g_white', sides=10); [w.spike((0, -0.13, 0), (x, 0, z), 0.3, 0.03, 'g_white', 'cloud', sides=4) for x, z in ((1, 0), (-1, 0), (0, 1), (0, -1))]; [w.gem((x * 0.24, -0.09, z * 0.24), 0.04, 'gemblue', 'white', back=False) for x in (1, -1) for z in (1, -1)]
@weapon
def spineripper(w):  # Hungering Spineripper: a curved spine of red flesh and horn, a hooked bone edge along the inside
    q = smooth([(-0.04, 0.02), (-0.05, 0.24), (0.02, 0.48), (0.2, 0.66), (0.4, 0.7)], 3); w.tube([(x, 0, z) for x, z in q], [0.06 - 0.0035 * i for i in range(len(q))], [[C((0x9a4a3a, 'c')) * k for k in (1.1, 0.7, 1.2, 0.8, 1.0, 0.75)]] * len(q), sides=6)
    P(w, [(0.0, 0.1, 1), (0.02, 0.3), (0.12, 0.5), (0.3, 0.63, 1), (0.42, 0.62, 1), (0.24, 0.48), (0.12, 0.3), (0.08, 0.1, 1)], 3, t=0.026, inset=0.03, col='bone', edge='white'); [w.spike((q[i][0], 0, q[i][1]), (-0.7, 0, 0.9), 0.12, 0.036, 'fur', 'bone') for i in (2, 4, 6, 8, 10)]; shank(w, 'leather', 'crimson', 'bonedark')
@weapon
def control_rod(w):  # Nether Core's Control Rod: two curved gold-edged blades of green about a gap of white light
    rod(w, 'navy', 'soot', 'gold', 'tealdark', 0.34); two(lambda s, f: P(w, f([(0.015, 0.34, 1), (0.1, 0.4), (0.15, 0.56), (0.1, 0.76), (0.02, 0.92, 1), (0.06, 0.7), (0.05, 0.52), (0.015, 0.46, 1)]), 3, t=0.05, inset=0.022, col='tealdark', edge='gold')); orb(w, 0.6, 0.045, 'g_blue', 'g_white', tall=2.2); two(lambda s, f: w.horn([(0.03 * s, 0, 0.32), (0.12 * s, 0, 0.3), (0.16 * s, 0, 0.4)], 0.024, 'gold', 'palegold'))
@weapon
def emberhawk(w):  # Emberhawk Crossbow: a hawk's burning head for a prow, wings of flame-coloured feathers for its arms
    p = xbow(w, 'emberred', 'gold', 'palegold', wood_edge='orange', cols=['copper', 'gold'], half=0.5, sweep=0.22); y = p[0][1]
    w.ball((0, y - 0.04, 0.05), (0.12, 0.15, 0.09), 'orange', sides=9, rings=6, top=C('g_yellow')); w.spike((0, y - 0.15, 0.05), (0, -1, -0.45), 0.17, 0.055, 'gold', 'palegold'); [w.ball((0.07 * s, y - 0.1, 0.1), 0.02, 'g_white', sides=6) for s in (1, -1)]
    for s in (1, -1): [quill(w, (x * s, y + 0.02 + 0.05 * j, 0.02 + 0.01 * j), ((0.5 + 0.1 * j) * s, 0.9, 0.0), 0.32 - 0.02 * j, 0.055, 'orange', 'g_yellow') for j, x in enumerate((0.12, 0.21, 0.3, 0.39))]
@weapon
def infused_warmaul(w):  # Warmaul of Infused Light: a star of dark stone cracked open, teal light pouring through
    axe_haft(w, 'dark', 1.0, a='tealdark', b='soot', metal='grey'); H = 1.2; orb(w, H, 0.15, 'g_teal', 'g_white')
    [w.crystal((x * 0.08, y * 0.08, H + z * 0.08), (x, y, z), 0.34, 0.13, 'stonedark', 'stone', sides=4, base=0.7) for x, y, z in ((1, 0, 0.7), (-1, 0, 0.7), (1, 0, -0.6), (-1, 0, -0.6), (0, 1, 0), (0, -1, 0))]; [w.spike((0, 0, H), (x, 0, z), 0.34, 0.04, 'g_teal', 'g_white', sides=4) for x, z in ((1, 0.05), (-1, 0.05), (0, 1))]
@weapon
def sunforged_cleaver(w):  # Sun-Forged Cleaver: a heavy steel axe-head etched in black, a gold flame behind it, bolted collars
    axe_haft(w, 'grey', 0.86, low=-0.26, a='leatherdark', b='soot', metal='steel', r=0.038); H = 0.68; P(w, [(0.03, H + 0.12, 1), (0.16, H + 0.14), (0.3, H + 0.3, 1), (0.36, H + 0.02), (0.3, H - 0.32, 1), (0.18, H - 0.16), (0.03, H - 0.12, 1)], 3, t=0.04, inset=0.05, col='steel', edge='white', cut=lambda x, z: x > 0.24)
    lit(w, [(0.1, H + 0.06, 1), (0.2, H + 0.1, 1), (0.16, H), (0.2, H - 0.12, 1), (0.1, H - 0.06, 1)], 'soot', 0.04); P(w, [(-0.03, H + 0.12, 1), (-0.03, H - 0.12, 1), (-0.14, H - 0.2, 1), (-0.13, H - 0.04), (-0.26, H, 1), (-0.13, H + 0.08), (-0.18, H + 0.24, 1)], 2, t=0.034, inset=0.03, col='gold', edge='g_fire'); [w.band(z, 0.062, 0.09, 'steel', sides=8) for z in (H - 0.18, H, H + 0.18)]
@weapon
def jaded_dagger(w):  # Jaded Crystal Dagger: a green-white leaf like a tusk of jade, sharp green shards about its root
    P(w, [(-0.05, 0.08, 1), (-0.08, 0.28), (-0.04, 0.5), (0.12, 0.82, 1), (0.1, 0.52), (0.09, 0.28), (0.06, 0.08, 1)], 4, t=0.044, inset=0.045, col=(0xc8d890, 'c'), edge='g_fel', eth=0.008); [w.crystal((0.03 * s, 0, 0.06), (q * s, 0, 1), L, 0.034, 'g_green', 'g_fel') for s in (1, -1) for q, L in ((0.8, 0.24), (1.8, 0.17))]; shank(w, 'green', 'moss', 'moss')
@weapon
def priestess_mace(w):  # Battle-Mace of the High Priestess: a violet-grey shield-shaped head flanged four ways, small blue eyes
    w.haft(-0.26, 0.6, 0.034, 'tan'); one(w, 'tan', 'leather', 'violetsteel'); S = (0x6e6484, 'm'); H = 0.8
    P(w, both([(0, H - 0.2, 1), (0.12, H - 0.18), (0.25, H - 0.2, 1), (0.21, H - 0.05), (0.27, H + 0.12, 1), (0.16, H + 0.14), (0.12, H + 0.24, 1), (0, H + 0.2, 1)]), 2, t=0.06, inset=0.045, col=S, edge='lilac'); [w.box((0, s * 0.1, H), (0.05, 0.09, 0.17), S, 'lilac', bev=0.5) for s in (1, -1)]
    [w.spike((s * 0.1, y, H + 0.03), (0, 0, 1), 0.09, 0.026, 'g_blue', 'g_white', sides=4) for s in (1, -1) for y in (-0.055, 0.055)]; w.band(0.58, 0.05, 0.08, S)

# ── Karazhan ─────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def emerald_ripper(w):  # Emerald Ripper: a yellow-green saw-backed blade, a red-gold hilt with a curled guard
    P(w, [(-0.05, 0.1, 1), (-0.09, 0.2, 1), (-0.055, 0.24), (-0.085, 0.36, 1), (-0.045, 0.4), (-0.07, 0.52, 1), (-0.03, 0.56), (-0.045, 0.68, 1), (0.08, 0.92, 1), (0.1, 0.6), (0.09, 0.3), (0.06, 0.1, 1)], 2, t=0.03, inset=0.035, col=(0x6a9a3a, 'm'), edge='palegold'); lit(w, [(0.02, 0.18, 1), (0.05, 0.36), (0.05, 0.66, 1), (0.0, 0.4)], 'g_fel', 0.03)
    w.horn([(0, 0, 0.06), (-0.12, 0, 0.08), (-0.17, 0, 0.18)], 0.034, 'copper', 'palegold'); w.horn([(0, 0, 0.06), (0.12, 0, 0.04), (0.17, 0, -0.06), (0.1, 0, -0.1)], 0.034, 'copper', 'palegold', n=5); shank(w, 'red', 'crimson', 'gold')
@weapon
def steelhawk(w):  # Steelhawk Crossbow: a hawk of pale blue steel, long feathered wings hanging for its arms
    p = xbow(w, 'blued', 'steel', 'ice', wood_edge='ice', cols=['steel', 'ice'], half=0.5, sweep=0.24); y = p[0][1]
    w.ball((0, y - 0.04, 0.05), (0.095, 0.15, 0.08), 'steel', sides=9, rings=6, top=C('ice')); w.spike((0, y - 0.15, 0.05), (0, -1, -0.5), 0.17, 0.05, 'ice', 'white')
    for s in (1, -1): [quill(w, (x * s, y + 0.02 + 0.03 * j, 0.02 + 0.008 * (j % 2)), ((0.3 + 0.14 * j) * s, 0.95, 0.0), 0.44 - 0.02 * j, 0.055, 'steel' if j % 2 else (0x5a9ab0, 'm'), 'ice') for j, x in enumerate((0.13, 0.21, 0.29, 0.37, 0.45))]; w.gem((0, y + 0.2, 0.08), 0.03, 'g_blue', 'ice')
@weapon
def shard_virtuous(w):  # Shard of the Virtuous: a pale blue mace, three swept plates round a lit core, a glowing crown
    w.haft(-0.26, 0.6, 0.034, 'steel'); one(w, 'blue', 'navy', 'steel'); H = 0.78; orb(w, H, 0.1, 'g_blue', 'g_white')
    for k in range(4):
        a = k * math.pi / 2; c, s = math.cos(a), math.sin(a)
        w.horn([(c * 0.05, s * 0.05, H - 0.2), (c * 0.22, s * 0.22, H - 0.12), (c * 0.26, s * 0.26, H + 0.08), (c * 0.14, s * 0.14, H + 0.26)], 0.07, 'steel', 'ice', n=4); w.ball((c * 0.16, s * 0.16, H - 0.02), (0.06, 0.06, 0.09), 'blued', sides=6, top=C('ice'))
    w.crystal((0, 0, H + 0.08), (0, 0, 1), 0.24, 0.06, 'g_blue', 'g_white'); w.band(0.58, 0.05, 0.08, 'gold')
@weapon
def witchwand(w):  # Blue Diamond Witchwand: a red-gold rod, a blue diamond held at its end, wood dark below
    rod(w, 'leatherdark', 'soot', 'gold', 'copper', 0.4); w.ball((0, 0, 0.42), (0.055, 0.055, 0.07), 'gold', sides=8, top=C('palegold')); claws(w, 0.42, 4, 0.1, 0.18, 0.024, 'gold', 'palegold'); w.crystal((0, 0, 0.46), (0, 0, 1), 0.4, 0.09, 'g_blue', 'g_white', sides=6); w.crystal((0, 0, -0.2), (0, 0, -1), 0.13, 0.036, 'g_blue', 'g_white'); w.gem((0, -0.03, 0.24), 0.022, 'g_blue', 'gold')
@weapon
def legacy_axe(w):  # Legacy: two great open blue-violet crescents rimmed in gold, a violet haft pointed at the end
    axe_haft(w, 'violet', 1.12, a='navy', b='violet', metal='gold'); H = 1.06
    for s in (1, -1): crescent(w, 0.06, H, 0.46, 'blue', 'g_blue', reach=0.5, s=s, neck=0.06, inner='violetsteel', inset=0.05)
    [P(w, (lambda o: o if s > 0 else turn(o))([(0.05, H + 0.1, 1), (0.22, H + 0.3), (0.34, H + 0.32, 1), (0.2, H + 0.14), (0.16, H), (0.2, H - 0.14), (0.34, H - 0.32, 1), (0.22, H - 0.3), (0.05, H - 0.1, 1)]), 2, t=0.05, inset=0.018, col='gold', edge='palegold') for s in (1, -1)]; orb(w, H, 0.085, 'g_violet', 'g_pink'); w.spike((0, 0, H + 0.08), (0, 0, 1), 0.3, 0.04, 'violet', 'gold'); w.spike((0, 0, -0.64), (0, 0, -1), 0.2, 0.05, 'purple', 'lilac')
@weapon
def unrequited(w):  # Blade of the Unrequited: a wavy gold-flecked knife, a dark claw of a guard, a blue mist at its root
    P(w, [(-0.045, 0.1, 1), (-0.09, 0.22), (-0.05, 0.36), (-0.08, 0.5), (-0.03, 0.66), (0.09, 0.9, 1), (0.08, 0.64), (0.11, 0.48), (0.07, 0.32), (0.09, 0.2), (0.05, 0.1, 1)], 4, t=0.03, inset=0.045, col='steel', edge='white'); vein(w, [(0, 0.16), (-0.01, 0.4), (0.03, 0.72)], 'gold', 0.032, 0.012); hilt(w, 0.07, 0.16, 'dark', 'gold', 0.12); w.gem((0, -0.04, 0.07), 0.03, 'g_blue', 'gold'); shank(w, 'navy', 'soot', 'dark')
@weapon
def despair(w):  # Despair: a long black-red blade, waisted and barbed, violet light in a slot down its middle
    P(w, both([(0, 0.12, 1), (0.1, 0.14, 1), (0.13, 0.32), (0.08, 0.46), (0.09, 1.1), (0.17, 1.24, 1), (0.12, 1.34), (0.2, 1.46, 1), (0.1, 1.56), (0, 1.86, 1)]), 3, t=0.04, inset=0.045, col=(0x4a2a3c, 'm'), edge=(0xb88a9a, 'm')); lit(w, both([(0, 0.3, 1), (0.03, 0.44), (0.025, 1.1), (0, 1.34, 1)]), 'g_violet', 0.038)
    [w.feather((0.05 * s, 0, 0.06), (s, 0, u), 0.26, 0.05, 'black', 'crimson') for s in (1, -1) for u in (0.5, 0.05, -0.4)]; w.gem((0, -0.045, 0.2), 0.045, 'g_violet', 'crimson'); long(w, 'crimson', 'soot', 'dark')
@weapon
def flameshield(w):  # Dragonheart Flameshield: a dragon's folded wings in red leather and black bone, its head at the top
    o = both([(0, -0.6), (0.14, -0.44), (0.32, -0.5), (0.3, -0.3), (0.46, -0.16), (0.42, 0.12), (0.34, 0.32), (0.16, 0.42), (0, 0.44)]); on = face(w, o, 'soot', (0xa84a26, 'c'), rim_w=0.07, depth=0.13, rim_edge='rust')
    for s in (1, -1): [w.tube([(0.03 * s, on(0.03, 0.3) - 0.02, 0.32), (x * 0.6 * s, on(x * 0.6, (0.3 + z) / 2) - 0.025, (0.34 + z) / 2 + 0.03), (x * s, on(x * 0.95, z * 0.95) - 0.02, z)], [0.03, 0.022, 0.01], 'soot', sides=5) for x, z in ((0.41, 0.08), (0.42, -0.14), (0.28, -0.4), (0.1, -0.48))]; w.horn([(0.05 * s, -0.16, 0.46), (0.16 * s, -0.1, 0.56), (0.18 * s, -0.04, 0.7)], 0.032, 'bonedark', 'bone'); w.ball((0.045 * s, -0.25, 0.42), 0.018, 'g_fire', sides=6)
    w.ball((0, -0.16, 0.4), (0.1, 0.11, 0.09), 'rust', sides=8, top=C('copper')); w.ball((0, -0.27, 0.36), (0.06, 0.09, 0.045), 'rust', sides=7, top=C('copper')); w.gem((0, on(0, -0.1), -0.1), 0.06, 'g_fire', 'rust', back=False)
@weapon
def nightstaff(w):  # Nightstaff of the Everliving: a grey ribbed pole, a clutch of dark thorns at each end, blue at the tip
    shaft(w, 'grey', 1.0, (-0.5, -0.24, 0.32, 0.62, 0.8), 'dark', 'navy', 'soot', foot=None)
    for z, d, k in ((1.02, 1, 1.0), (-0.84, -1, 0.65)): [around(5, lambda c, s, j: w.horn([(c * 0.03, s * 0.03, z + u * d * k), (c * 0.14 * k, s * 0.14 * k, z + (u + 0.08) * d * k), (c * 0.15 * k, s * 0.15 * k, z + (u + 0.24) * d * k)], 0.034 * k, 'violetsteel', 'crimson'), u * 5) for u in (0.0, 0.14)]; w.crystal((0, 0, z + 0.2 * d * k), (0, 0, d), 0.28 * k, 0.05 * k, 'g_blue', 'g_white')
@weapon
def infinite_mysteries(w):  # Staff of Infinite Mysteries: violet-silver, a spread of wings and a tall crystal spear
    shaft(w, 'purple', 0.96, (-0.24, 0.34, 0.62, 0.8), 'violetsteel', 'navy', 'soot'); w.crystal((0, 0, 1.0), (0, 0, 1), 0.72, 0.06, 'g_violet', 'g_pink', sides=6)
    two(lambda s, f: (P(w, f([(0.02, 0.96, 1), (0.14, 1.0), (0.36, 0.94, 1), (0.28, 1.1), (0.34, 1.26, 1), (0.17, 1.2), (0.15, 1.42, 1), (0.05, 1.18), (0.02, 1.16, 1)]), 2, t=0.036, inset=0.03, col='violetsteel', edge='ice'), w.horn([(0.02 * s, 0, 0.9), (0.14 * s, 0, 0.84), (0.2 * s, 0, 0.72)], 0.03, 'violetsteel', 'lilac'))); w.gem((0, -0.05, 1.06), 0.05, 'g_violet', 'violetsteel')
@weapon
def tirisfal_wand(w):  # Tirisfal Wand of Ascendancy: one long rose-white crystal from a barbed dark head
    rod(w, 'leatherdark', 'soot', 'grey', 'crimson', 0.32); w.crystal((0, 0, 0.36), (0, 0, 1), 0.6, 0.075, 'g_pink', 'g_white', sides=6); claws(w, 0.32, 4, 0.12, 0.16, 0.03, 'crimson', 'steel'); around(4, lambda c, s, k: w.spike((c * 0.03, s * 0.03, 0.36), (c, s, -0.7), 0.13, 0.026, 'grey', 'white'), 0.0)
@weapon
def spiteblade(w):  # Spiteblade: a hooked red-hot blade in a gold and dark frame, the back lined with barbs
    P(w, [(-0.07, 0.14, 1), (-0.13, 0.3, 1), (-0.08, 0.36), (-0.13, 0.54, 1), (-0.07, 0.6), (-0.1, 0.8, 1), (-0.02, 0.9), (0.06, 1.08), (0.3, 1.24, 1), (0.22, 1.0), (0.2, 0.74), (0.11, 0.5), (0.13, 0.3), (0.08, 0.14, 1)], 3, t=0.036, inset=0.045, col='bronze', edge='palegold'); lit(w, [(-0.02, 0.22, 1), (-0.05, 0.5), (0.02, 0.8), (0.16, 1.02, 1), (0.12, 0.74), (0.05, 0.5), (0.04, 0.24, 1)], 'g_red', 0.036, 'g_fire', t=0.014)
    P(w, both([(0, 0.0, 1), (0.1, 0.02), (0.2, -0.05, 1), (0.18, 0.14), (0.08, 0.17), (0, 0.22, 1)]), 2, t=0.05, inset=0.025, col='bronze', edge='palegold'); orb(w, 0.09, 0.05, 'g_red', 'g_fire', y=-0.03); one(w, 'crimson', 'soot', 'gold')
@weapon
def fools_bane(w):  # Fool's Bane: a dark-red mace of four hooked prongs closed on a ball of ember
    w.haft(-0.24, 0.62, 0.036, 'crimson'); one(w, 'leatherdark', 'soot', 'copper'); orb(w, 0.86, 0.09, 'g_fire', 'g_yellow'); around(4, lambda c, s, k: w.horn([(c * 0.03, s * 0.03, 0.6), (c * 0.21, s * 0.21, 0.68), (c * 0.24, s * 0.24, 0.88), (c * 0.13, s * 0.13, 1.1)], 0.055, 'copper', 'g_fire', n=5), 0.0); w.spike((0, 0, 0.9), (0, 0, 1), 0.28, 0.05, 'copper', 'g_fire'); two(lambda s, f: w.spike((0.03 * s, 0, 0.5), (s, 0, -0.5), 0.14, 0.03, 'teal', 'ice'))
@weapon
def triptych(w):  # Triptych Shield of the Ancients: three great hooked lobes of rune-cut brown stone turning about a disc, rimmed in bronze
    on = face(w, arc(0, 0, 0.3, 0, 340, 17), 'bark', 'bark', rim_w=0.06, depth=0.05, rim_edge='bronze')
    for k in range(3):
        a = 90 + 120 * k; c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); o = arc(0.05 * c, 0.05 * s, 0.46, a - 62, a + 44, 9) + arc(0, 0, 0.2, a + 40, a - 50, 6); w.plate(o, t=0.045, inset=0.045, col='stonedark', edge='bronze', inner='bark', inner_w=0.022, y=-0.07); q = math.radians(a - 8); w.ball((0.34 * math.cos(q), -0.115, 0.34 * math.sin(q)), (0.045, 0.02, 0.045), 'bronze', sides=8, top=C('gold'))
    w.plate(arc(0, 0, 0.24, 0, 340, 17), t=0.045, inset=0.035, col='stonedark', edge='bronze', inner='bark', inner_w=0.02, y=-0.1); w.band(0, 0.12, 0.03, 'bronze', sides=14, axis='y', y=-0.14, fat=1.12); w.ball((0, -0.15, 0), (0.075, 0.035, 0.075), 'stonedark', sides=10, top=C('gold'))
@weapon
def lights_justice(w):  # Light's Justice: a ribbed golden barrel of a head, green stones at both ends
    w.haft(-0.24, 0.62, 0.036, 'gold'); one(w, 'tan', 'leather', 'gold'); [w.band(z, r, h, 'gold' if k % 2 else 'palegold', sides=10) for k, (z, r, h) in enumerate(((0.6, 0.08, 0.06), (0.68, 0.17, 0.09), (0.78, 0.2, 0.09), (0.88, 0.2, 0.09), (0.98, 0.17, 0.09), (1.06, 0.1, 0.06)))]
    around(4, lambda c, s, k: w.horn([(c * 0.12, s * 0.12, 0.6), (c * 0.25, s * 0.25, 0.74), (c * 0.25, s * 0.25, 0.94), (c * 0.13, s * 0.13, 1.08)], 0.045, 'gold', 'palegold', n=4), 0.0); orb(w, 1.1, 0.05, 'g_teal', 'g_green'); orb(w, -0.27, 0.045, 'g_teal', 'g_green')
@weapon
def malchazeen(w):  # Malchazeen: a long straight steel stiletto in a barbed blood-red hilt
    w.blade([(0.16, .06), (0.5, .05), (0.7, .034), (0.98, 0)], 'steel', 'white', core='redmetal', t=0.03, core_w=0.3); P(w, both([(0, 0.02, 1), (0.08, 0.05), (0.2, -0.05, 1), (0.13, 0.14), (0.17, 0.26, 1), (0.06, 0.2), (0, 0.4, 1)]), 2, t=0.045, inset=0.025, col='crimson', edge='red')
    two(lambda s, f: w.horn([(0.03 * s, 0, 0.12), (0.12 * s, 0, 0.24), (0.1 * s, 0, 0.38)], 0.024, 'soot', 'red')); w.gem((0, -0.045, 0.12), 0.028, 'g_red', 'soot'); shank(w, 'crimson', 'soot', 'redmetal')
@weapon
def mindblade(w):  # Nathrezim Mindblade: a swept copper-red blade that forks at its end, a small blue light at the root
    P(w, [(-0.04, 0.08, 1), (-0.09, 0.26), (-0.05, 0.48), (0.02, 0.66), (0.0, 0.88, 1), (0.1, 0.78), (0.2, 0.92, 1), (0.18, 0.66), (0.1, 0.46), (0.11, 0.26), (0.05, 0.08, 1)], 4, t=0.032, inset=0.036, col='copper', edge='steel', inner='red', inner_w=0.016); hilt(w, 0.07, 0.17, 'grey', 'bright', 0.1); orb(w, 0.08, 0.035, 'g_blue', 'g_white', y=-0.03); shank(w, 'crimson', 'soot', 'copper')
@weapon
def sunfury_bow(w):  # Sunfury Bow of the Phoenix: a phoenix of fire and gold with its wings for limbs
    p = limb(0.95, 0.38, 0.1); bow(w, p, [0.055, 0.06, 0.056, 0.05, 0.044, 0.04, 0.034, 0.026, 0.014], ['orange', 'gold'], string='g_fire')
    for s in (1, -1): [quill(w, (p[i][0] * s, p[i][1], 0.012 * (i % 2)), ((0.25 + 0.13 * i) * s, -0.95 + 0.11 * i, 0), 0.17 + 0.026 * i, 0.06, 'orange', 'g_yellow') for i in (1, 2, 3, 4, 5, 6, 7)]
    w.ball((0, -0.09, 0), (0.09, 0.11, 0.06), 'gold', sides=8, top=C('g_yellow')); w.spike((0, -0.18, 0), (0, -1, 0), 0.14, 0.04, 'gold', 'g_yellow'); w.gem((0, -0.1, 0.05), 0.05, 'g_fire', None); grip(w, 0.045, 'red', 'crimson')
@weapon
def gorehowl(w):  # Gorehowl: a great notched half-moon of pale steel, holes bored through it to scream, a skull on the haft
    axe_haft(w, 'bark', 1.3, a='leatherdark', b='soot', metal='grey'); H = 1.06
    P(w, [(0.04, H + 0.2, 1), (0.16, H + 0.22), (0.2, H + 0.4, 1), (0.42, H + 0.4), (0.58, H + 0.18), (0.62, H - 0.08), (0.56, H - 0.34), (0.36, H - 0.54, 1), (0.34, H - 0.34), (0.24, H - 0.24, 1), (0.2, H - 0.14), (0.04, H - 0.14, 1)], 3, t=0.036, inset=0.06, col='steel', edge='white', cut=lambda x, z: x > 0.36)
    [lit(w, [(r * math.cos(k * math.pi / 4) + x, r * math.sin(k * math.pi / 4) + H + z) for k in range(8)], 'soot', 0.034, 'grey') for x, z, r in ((0.38, 0.16, .05), (0.4, 0.0, .042), (0.36, -0.15, .034))]; [w.spike((-0.02, 0, H + z), (-1, 0, z), 0.15, 0.04, 'grey', 'white') for z in (0.12, -0.06)]; w.skull((0.03, -0.07, H + 0.03), 0.09, 'boneold', 'g_red'); w.wrap(0.7, 0.88, 0.05, 'red', 'crimson', turns=3)
@weapon
def naaru_hammer(w):  # Hammer of the Naaru: a broken lump of violet crystal clasped in a lavender steel wing
    axe_haft(w, 'violetsteel', 1.0, a='navy', b='violet', metal='lilac'); H = 1.18; [w.crystal((x * 0.06, y * 0.06, H + 0.05), (x, y, z), L, r, 'g_violet', 'lilac', sides=5, base=0.8) for x, y, z, L, r in ((0, 0, 1, 0.3, .16), (1, 0.2, 0.5, 0.36, .13), (-1, -0.2, 0.4, 0.34, .13), (0.2, 1, 0.3, 0.22, .11), (-0.2, -1, 0.3, 0.22, .11))]
    two(lambda s, f: P(w, f([(0.02, H - 0.2, 1), (0.16, H - 0.16), (0.34, H + 0.06, 1), (0.2, H - 0.02), (0.02, H - 0.04, 1)]), 3, t=0.13, inset=0.03, col='violetsteel', edge='ice'))
@weapon
def aldori_shield(w):  # Aldori Legacy Defender: a violet crystal roundel, silver prongs crossing it about a light
    on = face(w, arc(0, 0, 0.48, 0, 330, 12), 'violetsteel', (0x8a84c0, 'c'), rim_w=0.09, depth=0.08, rim_edge='lilac')
    two(lambda s, f: P(w, f([(0.04, 0.02, 1), (0.13, 0.12), (0.17, 0.3), (0.2, 0.62, 1), (0.31, 0.3), (0.27, 0.04), (0.16, -0.14), (0.05, -0.3, 1)]), 3, t=0.035, inset=0.035, col='steel', edge='white', y=-0.13)); P(w, both([(0, -0.1, 1), (0.05, -0.16), (0.035, -0.4), (0, -0.64, 1)]), 2, t=0.035, inset=0.03, col='steel', edge='white', y=-0.13); P(w, both([(0, 0.66, 1), (0.035, 0.4), (0.03, 0.1, 1), (0, 0.1, 1)]), 2, t=0.03, inset=0.025, col='steel', edge='white', y=-0.13); w.ball((0, -0.16, 0), (0.12, 0.05, 0.12), 'g_violet', sides=12, top=C('g_pink'))

# ── Gruul's Lair, Magtheridon's Lair ─────────────────────────────────────────────────────────────────────────────────
@weapon
def gronn_axe(w):  # Axe of the Gronn Lords: a boulder split to an edge, lashed to half a tree
    axe_haft(w, 'bark', 1.3, a='leather', b='leatherdark', metal='rust', r=0.05); H = 1.06; P(w, [(-0.12, H + 0.26, 1), (0.14, H + 0.34, 1), (0.44, H + 0.42, 1), (0.52, H + 0.2, 1), (0.48, H + 0.08, 1), (0.56, H - 0.1, 1), (0.44, H - 0.36, 1), (0.16, H - 0.24, 1), (-0.12, H - 0.18, 1), (-0.2, H + 0.04, 1)], 1, t=0.12, inset=0.08, col=(0x6a4a3a, 'c'), edge=(0x9a7a62, 'c'), eth=0.02)
    [w.spike((x, 0, H + z), (x, 0, z), 0.12, 0.05, 'stonedark', 'stone') for x, z in ((-0.16, 0.12), (-0.14, -0.1), (0.1, 0.3))]; [w.box((0.0, 0, H + q), (0.07, 0.135, 0.022), 'leather', 'tan') for q in (0.14, 0.02, -0.1)]
@weapon
def bloodmaw(w):  # Bloodmaw Magus-Blade: a bright forked spellblade with an arrow of a point, pale violet steel
    P(w, both([(0, 0.12, 1), (0.1, 0.13, 1), (0.13, 0.3, 1), (0.075, 0.38), (0.06, 0.8), (0.14, 0.92, 1), (0.08, 1.12), (0, 1.36, 1)]), 2, t=0.032, inset=0.036, col='lilac', edge='white', inner='steel', inner_w=0.016); hilt(w, 0.09, 0.2, 'violetsteel', 'white', 0.14); w.gem((0, -0.045, 0.16), 0.034, 'g_violet', 'steel'); one(w, 'violet', 'navy', 'violetsteel')
@weapon
def vindicator_aegis(w):  # Aegis of the Vindicator: a four-cornered silver frame, each quarter a great cut stone
    o = smooth([(-0.42, 0.46, 1), (0, 0.38), (0.42, 0.46, 1), (0.35, 0), (0.4, -0.46, 1), (0, -0.4), (-0.4, -0.46, 1), (-0.35, 0)], 3, closed=True)[::-1]; on = face(w, o, 'steel', 'violetsteel', rim_w=0.1, depth=0.1, rim_edge='white')
    for x, z, c, e in ((-0.17, 0.18, (0x3a9ac8, 'c'), 'ice'), (0.17, 0.18, 'lilac', 'white'), (-0.17, -0.18, (0x9a5a6a, 'c'), (0xd8a0b0, 'c')), (0.17, -0.18, (0xa87a96, 'c'), (0xe0c0d8, 'c'))): lay(w, [(x + a, z + b) for a, b in ((-0.12, 0.1), (0.1, 0.13), (0.13, -0.04), (0.02, -0.14), (-0.12, -0.09))], on, c, e, t=0.09, inset=0.05)
    lay(w, both([(0, 0.4), (0.025, 0.4), (0.025, -0.42), (0, -0.42)]), on, 'steel', 'white', t=0.05, inset=0.01); lay(w, [(-0.36, 0.025), (0.36, 0.025), (0.36, -0.025), (-0.36, -0.025)], on, 'steel', 'white', t=0.05, inset=0.01)

# ── Serpentshrine Cavern, Tempest Keep ───────────────────────────────────────────────────────────────────────────────
@weapon
def pulse_staff(w):  # Crystalheart Pulse-Staff: rose crystal at both ends of a violet pole, small shards about it
    shaft(w, 'purple', 0.96, (-0.24, 0.34, 0.6, 0.92), 'copper', 'violet', 'soot', foot=None); w.crystal((0, 0, 0.94), (0, 0, 1), 0.66, 0.1, 'g_pink', 'g_violet', sides=6); around(4, lambda c, s, k: w.crystal((c * 0.05, s * 0.05, 0.94), (c, s, 1.1), 0.3, 0.05, 'g_pink', 'g_violet', sides=5)); w.crystal((0, 0, -0.84), (0, 0, -1), 0.28, 0.06, 'g_pink', 'g_violet', sides=6)
@weapon
def eredar_wand(w):  # Eredar Wand of Obliteration: a fel-lit skull on a bent bone, a ring of teeth hung beneath
    w.tube([(0, 0, -0.22), (0.02, 0, 0), (-0.02, 0, 0.24), (0, 0, 0.42)], [0.03, 0.034, 0.03, 0.036], 'bone', sides=6); w.wrap(-0.14, 0.08, 0.04, 'moss', 'leatherdark', turns=4); w.skull((0, -0.02, 0.56), 0.13, 'g_teal', 'g_green'); ring_(w, 0.28, 0.12, 0.018, 'moss', n=14); [w.spike((0.12 * math.cos(a), 0, 0.28 + 0.12 * math.sin(a)), (math.cos(a), 0, math.sin(a)), 0.06, 0.018, 'bone', 'cloth') for a in (3.4, 3.9, 4.4, 5.0, 5.5, 6.0)]
    [w.horn([(0.09 * s, 0, 0.62), (0.18 * s, 0, 0.7), (0.15 * s, 0, 0.84)], 0.03, 'bonedark', 'bone') for s in (1, -1)]
@weapon
def glaive_pit(w):  # Glaive of the Pit: a long hooked violet-gold blade with barbs on its back, a smaller hook at the foot
    axe_haft(w, 'violet', 1.06, a='leatherdark', b='soot', metal='gold', low=-0.9)
    P(w, [(-0.05, 0.9, 1), (-0.2, 1.0, 1), (-0.1, 1.12), (-0.22, 1.3, 1), (-0.06, 1.34), (0.04, 1.6), (0.26, 1.88, 1), (0.24, 1.5), (0.16, 1.2), (0.18, 1.02, 1), (0.05, 0.9, 1)], 3, t=0.036, inset=0.05, col='violetsteel', edge='palegold', inner='violet', inner_w=0.016); w.gem((0, -0.045, 1.06), 0.04, 'g_violet', 'gold'); w.horn([(0, 0, -0.9), (0.03, 0, -1.02), (0.16, 0, -1.1)], 0.05, 'violetsteel', 'palegold')
@weapon
def mallet_tides(w):  # Mallet of the Tides: a green sea-dragon curled into a crescent about a blue light
    w.haft(-0.24, 0.6, 0.036, 'tealdark'); one(w, 'moss', 'leatherdark', 'gold'); [w.band(z, 0.05, 0.05, 'gold') for z in (0.3, 0.5)]; orb(w, 0.84, 0.1, 'g_blue', 'g_white')
    a = [math.radians(-110 + 290 * k / 9) for k in range(10)]; w.tube([(0.2 * math.cos(q), 0, 0.84 + 0.2 * math.sin(q)) for q in a], [0.035, 0.055, 0.07, 0.078, 0.08, 0.075, 0.066, 0.052, 0.034, 0.008], [C('green'), C('moss')] * 5, sides=7); [w.spike((0.25 * math.cos(q), 0, 0.84 + 0.25 * math.sin(q)), (math.cos(q + 0.4), 0, math.sin(q + 0.4)), 0.13, 0.036, 'gold', 'palegold') for q in a[1:9:2]]
@weapon
def fang_leviathan(w):  # Fang of the Leviathan: a broad blue crystal blade, waisted twice, an arrow point
    P(w, both([(0, 0.12, 1), (0.13, 0.12, 1), (0.08, 0.3), (0.12, 0.48, 1), (0.075, 0.58), (0.09, 0.86), (0.18, 0.98, 1), (0, 1.36, 1)]), 2, t=0.036, inset=0.045, col=(0x4a7ac8, 'c'), edge='g_blue', inner='blue', inner_w=0.016); runes(w, (0.4, 0.6, 0.8, 1.0), 'g_white', y=0.038, s=0.03); w.guard(0.08, 0.15, 'steel', tip='white'); one(w, 'leather', 'navy', 'steel')
@weapon
def world_breaker(w):  # World Breaker: a gold ball bristling with blunt pyramids, red at the seams
    axe_haft(w, 'redmetal', 0.96, a='leatherdark', b='soot', metal='gold'); H = 1.16; w.ball((0, 0, H), 0.2, 'bronze', sides=10, rings=7, top=C('gold')); G = 1.618
    for x, y, z in [(a, b * G, 0) for a in (1, -1) for b in (1, -1)] + [(0, a, b * G) for a in (1, -1) for b in (1, -1)] + [(b * G, 0, a) for a in (1, -1) for b in (1, -1)]: d = V((x, y, z)).normalized(); w.spike(tuple(d * 0.17 + V((0, 0, H))), tuple(d), 0.17, 0.09, 'gold', 'palegold', sides=4)
    w.band(0.94, 0.07, 0.06, 'g_red'); w.band(-0.52, 0.07, 0.08, 'gold')
def nether_rose(w, metal, m_edge, a): # (the violet crystal bloom two wands and a rod share in WoW)
    rod(w, a, 'soot', metal, metal, 0.36); w.crystal((0, 0, 0.38), (0, 0, 1), 0.44, 0.075, 'g_pink', 'g_violet', sides=6); around(5, lambda c, s, k: w.crystal((c * 0.04, s * 0.04, 0.38), (c, s, 1.5), 0.26, 0.045, 'g_violet', 'g_pink', sides=5)); two(lambda s, f: P(w, f([(0.02, 0.3, 1), (0.14, 0.38), (0.19, 0.56, 1), (0.1, 0.5), (0.17, 0.74, 1), (0.07, 0.6), (0.02, 0.42, 1)]), 3, t=0.034, inset=0.018, col=metal, edge=m_edge))
@weapon
def luminescent_rod(w):  # Luminescent Rod of the Naaru: violet crystal in teal steel petals, a teal claw at the foot
    nether_rose(w, 'teal', 'ice', 'tealdark'); w.crystal((0, 0, -0.22), (0, 0, -1), 0.14, 0.04, 'g_teal', 'g_white')
@weapon
def fang_vashj(w):  # Fang of Vashj: a golden wavy fang with a blue shadow in it, sea-green about the hilt
    P(w, [(-0.045, 0.1, 1), (-0.1, 0.24), (-0.05, 0.38), (-0.07, 0.54), (0.0, 0.74), (0.16, 0.92, 1), (0.12, 0.66), (0.13, 0.48), (0.08, 0.32), (0.1, 0.2), (0.05, 0.1, 1)], 4, t=0.032, inset=0.04, col='gold', edge='palegold', inner='moss', inner_w=0.012); vein(w, [(0, 0.16), (-0.01, 0.4), (0.05, 0.72)], 'g_blue', 0.034, 0.01); hilt(w, 0.07, 0.17, 'moss', 'g_teal', 0.13); shank(w, 'moss', 'leatherdark', 'gold')
@weapon
def lightfathom(w):  # Lightfathom Scepter: a shell-shaped cup of gold and teal holding a pearl of light
    w.haft(-0.24, 0.62, 0.034, 'tealdark'); one(w, 'red', 'crimson', 'teal'); [w.band(z, 0.045, 0.04, 'gold') for z in (0.26, 0.42, 0.58)]; orb(w, 0.86, 0.12, 'gold', 'g_yellow'); around(6, lambda c, s, k: w.horn([(c * 0.03, s * 0.03, 0.62), (c * 0.18, s * 0.18, 0.7), (c * 0.21, s * 0.21, 0.9), (c * 0.13, s * 0.13, 1.08)], 0.045, 'teal' if k % 2 else 'gold', 'g_teal', n=4), 0.0); w.spike((0, 0, -0.26), (0, 0, -1), 0.13, 0.05, 'teal', 'ice')
@weapon
def serpent_bow(w):  # Serpent Spine Longbow: a snake's own backbone, every rib a thorn
    p = limb(0.98, 0.36, 0.12); bow(w, p, [0.036, 0.044, 0.042, 0.038, 0.034, 0.03, 0.026, 0.02, 0.012], [C('boneold'), C('moss')], string='tan'); [w.spike((p[i][0] * s, p[i][1] - 0.02, 0), (0.4 * s, -1, 0), 0.13 - 0.006 * i, 0.026, 'boneold', 'bone') for s in (1, -1) for i in range(1, 9)]; [w.ball((p[i][0] * s, p[i][1], 0), 0.045 - 0.002 * i, 'moss', sides=6, top=C('boneold')) for s in (1, -1) for i in (1, 3, 5, 7)]; grip(w, 0.045, 'leather', 'leatherdark')
@weapon
def netherbane(w):  # Netherbane: a dark violet haft, a huge half-seen crescent of pink light
    axe_haft(w, 'violet', 0.82, low=-0.26, a='navy', b='soot', metal='purple', r=0.036); H = 0.66
    P(w, [(0.03, H + 0.06, 1), (0.12, H + 0.14), (0.1, H + 0.34, 1), (0.3, H + 0.38), (0.42, H + 0.12), (0.4, H - 0.16), (0.24, H - 0.38), (0.02, H - 0.44, 1), (0.12, H - 0.24), (0.1, H - 0.1), (0.03, H - 0.06, 1)], 4, t=0.034, inset=0.06, col=(0xc070d8, 'g'), edge='g_pink'); vein(w, [(0.14, H + 0.26), (0.26, H + 0.16), (0.28, H - 0.04), (0.18, H - 0.24)], 'g_violet', 0.036, 0.012); two(lambda s, f: w.horn([(-0.03, 0, H + 0.1 * s), (-0.14, 0, H + 0.16 * s), (-0.2, 0, H + 0.3 * s)], 0.04, 'purple', 'lilac')); w.ball((0, 0, H), (0.08, 0.055, 0.1), 'purple', sides=8)
@weapon
def ethereum_staff(w):  # Ethereum Life-Staff: a plain dark pole, a blue-lit winged knot at each end
    shaft(w, 'navy', 1.0, (-0.24, 0.34, 0.7), 'blued', 'soot', 'dark', foot=None)
    for z, d, k in ((1.04, 1, 1.0), (-0.84, -1, 0.75)): orb(w, z + 0.12 * d * k, 0.1 * k, 'g_blue', 'g_white'); two(lambda s, f: [w.spike((0.05 * s * k, 0, z + 0.12 * d * k), (s, 0, u * d), 0.24 * k, 0.04 * k, 'g_blue', 'blue') for u in (1.1, 0.1, -0.7)]); w.spike((0, 0, z + 0.18 * d * k), (0, 0, d), 0.26 * k, 0.05 * k, 'g_violet', 'g_blue')
@weapon
def heartrazor(w):  # Heartrazor: a broad red blade cut off slant like a razor, gold spine, black slots
    P(w, [(-0.07, 0.1, 1), (-0.1, 0.3, 1), (-0.07, 0.36), (-0.1, 0.7, 1), (0.08, 0.92, 1), (0.1, 0.5), (0.09, 0.1, 1)], 2, t=0.034, inset=0.04, col='red', edge='palegold', inner='crimson', inner_w=0.016); [lit(w, [(-0.03, z, 1), (0.0, z + 0.09, 1), (0.04, z + 0.07, 1), (0.02, z - 0.02, 1)], 'g_fire', 0.036) for z in (0.22, 0.4, 0.58)]; hilt(w, 0.07, 0.16, 'gold', 'palegold', 0.08); shank(w, 'crimson', 'soot', 'gold')
@weapon
def forgotten_star(w):  # Wand of the Forgotten Star: a cluster of lilac crystal in a pale steel hand
    nether_rose(w, 'violetsteel', 'white', 'violet'); [w.crystal((0.03 * s, 0, 0.44), (0.7 * s, 0, 1), 0.34, 0.05, 'g_violet', 'g_white', sides=5) for s in (1, -1)]
@weapon
def sun_king_rod(w):  # Rod of the Sun King: a golden arrowhead, hollow about a violet stone
    w.haft(-0.24, 0.6, 0.032, 'gold'); one(w, 'red', 'crimson', 'palegold'); H = 0.6
    two(lambda s, f: P(w, f([(0.012, H, 1), (0.16, H + 0.02, 1), (0.2, H + 0.14), (0.13, H + 0.36), (0.012, H + 0.62, 1), (0.04, H + 0.36), (0.1, H + 0.18), (0.012, H + 0.08, 1)]), 2, t=0.06, inset=0.028, col='gold', edge='palegold')); w.gem((0, -0.02, H + 0.2), 0.05, 'g_violet', 'gold', tall=1.4); w.spike((0, 0, -0.26), (0, 0, -1), 0.12, 0.04, 'gold', 'palegold')
@weapon
def nexus_key(w):  # The Nexus Key: a teal key of a staff, violet crystal through its bow, wings at the neck
    shaft(w, 'tealdark', 0.98, (-0.24, 0.34, 0.66, 0.9), 'teal', 'navy', 'soot', foot=None); w.crystal((0, 0, 0.98), (0, 0, 1), 0.6, 0.085, 'g_pink', 'g_violet', sides=6)
    two(lambda s, f: (P(w, f([(0.02, 0.92, 1), (0.16, 0.9), (0.3, 1.02, 1), (0.18, 1.04), (0.26, 1.22, 1), (0.14, 1.2), (0.17, 1.4, 1), (0.08, 1.22), (0.02, 1.1, 1)]), 3, t=0.04, inset=0.022, col='teal', edge=(0x8ae0d0, 'm')), w.horn([(0.02 * s, 0, 0.8), (0.14 * s, 0, 0.74), (0.18 * s, 0, 0.62)], 0.032, 'teal', 'ice'))); orb(w, -0.88, 0.06, 'g_teal', 'g_violet')
@weapon
def phoenix_twinblade(w):  # Twinblade of the Phoenix: a long black blade between two swept black wings, violet at its edges
    P(w, both([(0, 0.14, 1), (0.09, 0.16, 1), (0.06, 0.4), (0.07, 0.9), (0.12, 1.1, 1), (0.08, 1.24), (0.11, 1.44, 1), (0, 1.84, 1)]), 2, t=0.036, inset=0.04, col='dark', edge='violetsteel', inner='purple', inner_w=0.012)
    two(lambda s, f: P(w, f([(0.02, 0.04, 1), (0.14, 0.06), (0.24, 0.2), (0.22, 0.46, 1), (0.15, 0.3), (0.14, 0.4, 1), (0.08, 0.24), (0.02, 0.22, 1)]), 3, t=0.04, inset=0.026, col='dark', edge='lilac')); w.gem((0, -0.045, 0.14), 0.04, 'g_violet', 'gold'); long(w, 'violet', 'soot', 'dark')

# ── The Battle for Mount Hyjal ───────────────────────────────────────────────────────────────────────────────────────
def thornblade(w, pts, vines, edge, col): # (two daggers share it in WoW: a broad notched leaf with green eyes, vines about the hilt)
    P(w, pts, 3, t=0.034, inset=0.045, col=col, edge=edge, inner='bark', inner_w=0.014); [w.gem((x, -0.036, z), 0.022, 'g_green', None) for x, z in ((0.0, 0.24), (0.01, 0.4), (0.02, 0.56))]
    for s in (1, -1): w.horn([(0.02 * s, 0, 0.05), (0.14 * s, 0, 0.02), (0.19 * s, 0, 0.14), (0.13 * s, 0, 0.24)], 0.024, vines, 'g_fel', n=5); w.horn([(0.02 * s, 0, 0.02), (0.1 * s, 0, -0.06), (0.15 * s, 0, -0.02)], 0.018, vines, 'g_fel')
    w.ball((0, 0, 0.05), (0.06, 0.05, 0.05), vines, sides=7, top=C('g_green')); shank(w, vines, 'leatherdark', vines)
@weapon
def trackers_blade(w):  # Tracker's Blade: a broad pinkish leaf with a barb behind, green eyes and vines
    thornblade(w, [(-0.05, 0.08, 1), (-0.09, 0.3), (-0.16, 0.42, 1), (-0.07, 0.48), (-0.03, 0.66), (0.08, 0.92, 1), (0.13, 0.6), (0.1, 0.32), (0.05, 0.08, 1)], 'green', 'palestone', (0x8a6a5e, 'm'))
@weapon
def bastion_light(w):  # Bastion of Light: a many-pointed blue-black shield rimmed in white, squares along it, a cold light
    o = both([(0, 0.52, 1), (0.16, 0.44, 1), (0.34, 0.46, 1), (0.36, 0.22, 1), (0.44, 0.02, 1), (0.34, -0.2, 1), (0.3, -0.42, 1), (0.12, -0.42, 1), (0, -0.58, 1)]); on = face(w, [q[:2] for q in o], 'navy', 'blued', rim_w=0.16, depth=0.11, rim_edge='white'); w.ball((0, -0.12, 0), (0.17, 0.08, 0.17), 'g_blue', sides=12, top=C('g_white')); w.band(0, 0.19, 0.04, 'steel', sides=14, axis='y', y=-0.11)
    [w.box((x * s, on(x * 0.9, z * 0.9) - 0.02, z), (0.036, 0.02, 0.036), 'steel', 'white', bev=0.3, rot=(0, math.pi / 4, 0)) for s in (1, -1) for x, z in ((0.27, 0.34), (0.32, 0.03), (0.24, -0.3))]; [w.box((0, -0.12, z), (0.036, 0.02, 0.036), 'steel', 'white', bev=0.3, rot=(0, math.pi / 4, 0)) for z in (0.4, -0.42)]
@weapon
def blade_infamy(w):  # Blade of Infamy: a barbed blade of burnished bronze, teal stones clustered at its root
    P(w, [(-0.06, 0.12, 1), (-0.08, 0.4), (-0.18, 0.54, 1), (-0.08, 0.6), (-0.08, 0.86), (-0.17, 1.0, 1), (-0.05, 1.04), (0.04, 1.36, 1), (0.1, 1.0), (0.09, 0.5), (0.07, 0.12, 1)], 2, t=0.034, inset=0.04, col='copper', edge='palegold', inner='rust', inner_w=0.014); [w.gem((x, -0.05, z), r, 'g_teal', 'gold') for x, z, r in ((0, 0.18, .04), (-0.07, 0.1, .028), (0.07, 0.1, .028))]; hilt(w, 0.07, 0.19, 'bronze', 'palegold', 0.08); one(w, 'tealdark', 'soot', 'bronze')
@weapon
def pillar_ferocity(w):  # Pillar of Ferocity: a thorned green vine of a staff flowering in violet crystal
    bough(w, [(0, -0.9), (0.02, -0.5), (-0.01, 0), (0.02, 0.5), (-0.02, 0.86), (0, 1.0)], (0.03, 0.045), 'moss'); w.wrap(-0.24, 0.26, 0.044, 'leather', 'leatherdark', turns=6); [w.spike((0, 0, z), (s, 0, 0.5), 0.12, 0.028, 'green', 'g_fel') for z, s in ((-0.6, 1), (-0.4, -1), (0.4, 1), (0.56, -1), (0.7, 1))]
    w.crystal((0, 0, 1.0), (0, 0, 1), 0.42, 0.085, 'g_violet', 'g_pink', sides=6); around(5, lambda c, s, k: (w.horn([(c * 0.03, s * 0.03, 0.92), (c * 0.2, s * 0.2, 1.0), (c * 0.24, s * 0.24, 1.2)], 0.04, 'moss', 'g_fel'), w.crystal((c * 0.17, s * 0.17, 1.02), (c, s, 1.2), 0.17, 0.035, 'g_violet', 'g_pink', sides=5))); orb(w, -0.92, 0.05, 'g_violet', 'g_pink')
@weapon
def atonement(w):  # Hammer of Atonement: a lilac steel mace, its head a barrel of upright ribs
    w.haft(-0.24, 0.62, 0.034, 'violetsteel'); one(w, 'violet', 'navy', 'lilac'); H = 0.84; w.ball((0, 0, H), (0.13, 0.13, 0.2), 'violet', sides=8, top=C('purple')); around(8, lambda c, s, k: w.horn([(c * 0.05, s * 0.05, H - 0.22), (c * 0.19, s * 0.19, H - 0.1), (c * 0.2, s * 0.2, H + 0.08), (c * 0.07, s * 0.07, H + 0.22)], 0.038, 'lilac', 'white', n=4)); [w.band(z, r, 0.035, 'violetsteel', sides=10) for z, r in ((H - 0.08, .19), (H + 0.07, .19), (H - 0.23, .08), (H + 0.23, .07))]
@weapon
def hardened_heart(w):  # Kaz'rogal's Hardened Heart: two gold frames laid crooked over one another, a red cut stone in them
    o = both([(0, 0.52), (0.26, 0.46), (0.4, 0.3), (0.38, -0.16), (0.24, -0.42), (0, -0.56)]); on = face(w, o, 'bronze', 'crimson', rim_w=0.12, depth=0.08, rim_edge='gold'); sq = lambda r, a: [(r * math.sin(a + k * math.pi / 2), 1.12 * r * math.cos(a + k * math.pi / 2)) for k in range(4)][::-1]
    lay(w, sq(0.5, 0.35), on, 'bronze', 'palegold', t=0.05, inset=0.05, inner='bronze', lift=0.03); lay(w, sq(0.46, -0.3), on, 'oldgold', 'palegold', t=0.05, inset=0.05, inner='gold', lift=0.05); lay(w, both([(0, 0.3), (0.19, 0.2), (0.24, 0), (0.17, -0.2), (0, -0.32)]), on, 'red', 'copper', t=0.09, inset=0.1, lift=0.05)
@weapon
def boundless_agony(w):  # Boundless Agony: the same thorned blade, longer, its edge a sickly green
    thornblade(w, [(-0.05, 0.08, 1), (-0.08, 0.26), (-0.17, 0.36, 1), (-0.08, 0.44), (-0.12, 0.6, 1), (-0.03, 0.68), (0.12, 1.02, 1), (0.14, 0.66), (0.1, 0.34), (0.05, 0.08, 1)], 'moss', 'g_fel', 'dark')
@weapon
def antonidas_aegis(w):  # Antonidas' Aegis of Rapt Concentration: a gold kite of scrolls with a green stone and swept wings
    o = both([(0, 0.44), (0.14, 0.5), (0.36, 0.56), (0.3, 0.3), (0.42, 0.12), (0.34, -0.16), (0.22, -0.4), (0, -0.6)]); on = face(w, o, 'gold', 'moss', rim_w=0.14, depth=0.13, rim_edge='palegold'); w.gem((0, on(0, 0.02) - 0.03, 0.02), 0.12, 'g_green', 'palegold', back=False)
    for s in (1, -1): [lay(w, [(0.1 * s, a), (0.27 * s, b), (0.13 * s, a - 0.09)][::s], on, 'gold', 'palegold', t=0.035, inset=0.02) for a, b in ((0.3, 0.42), (0.16, 0.2), (-0.06, -0.12), (-0.18, -0.3))]
@weapon
def apostle_argus(w):  # Apostle of Argus: one long carved bar of blue stone alight along its length
    o = both([(0, -0.96, 1), (0.06, -0.9, 1), (0.05, -0.5), (0.034, -0.3, 1), (0.034, 0.3, 1), (0.055, 0.5), (0.075, 1.2, 1), (0.13, 1.26, 1), (0.1, 1.46, 1), (0, 1.62, 1)]); P(w, o, 1, t=0.065, inset=0.028, col=(0x4a5ac0, 'c'), edge='g_blue'); runes(w, (-0.8, -0.6, 0.5, 0.68, 0.86, 1.04, 1.36), 'g_blue', y=0.067, s=0.04); w.wrap(-0.22, 0.24, 0.068, 'navy', 'violet', turns=6)
@weapon
def bristleblitz(w):  # Bristleblitz Striker: a green demon's skull at the grip, horned black limbs
    p = limb(0.95, 0.34, 0.12); bow(w, p, [0.055, 0.062, 0.056, 0.048, 0.042, 0.036, 0.03, 0.022, 0.012], [C('moss'), C('bark')], string='g_green'); w.ball((0, -0.06, 0), (0.12, 0.1, 0.1), 'boneold', sides=9, rings=6, top=C('moss')); [w.ball((0.05 * s, -0.14, 0.03), 0.026, 'g_green', sides=6) for s in (1, -1)]; [w.spike((x, -0.14, -0.05), (x, -0.4, -1), 0.09, 0.02, 'bone', 'cloth') for x in (-0.06, -0.02, 0.02, 0.06)]
    [w.spike((p[i][0] * s, p[i][1], 0), (0.5 * s, -1, 0), 0.17 - 0.012 * i, 0.032, 'moss', 'boneold') for s in (1, -1) for i in (2, 4, 6)]
@weapon
def cataclysm_edge(w):  # Cataclysm's Edge: a bar of black steel, diamonds of fire let into it, a spearhead for a tip
    P(w, both([(0, 0.14, 1), (0.08, 0.14, 1), (0.085, 1.34, 1), (0.16, 1.4, 1), (0, 1.82, 1)]), 1, t=0.036, inset=0.03, col='dark', edge='steel'); lit(w, both([(0, 0.2, 1), (0.035, 0.24), (0.035, 1.4), (0, 1.56, 1)]), 'g_red', 0.034, 'g_fire', t=0.008); [lit(w, [(0, z + 0.11, 1), (0.06, z, 1), (0, z - 0.11, 1), (-0.06, z, 1)], 'g_fire', 0.04, 'g_yellow') for z in (0.36, 0.72, 1.08, 1.42)]; w.box((0, 0, 0.09), (0.19, 0.05, 0.045), 'steel', 'white', bev=0.4); long(w, 'crimson', 'soot', 'steel')
@weapon
def tempest_chaos(w):  # Tempest of Chaos: a dark red chopper with a square notched end, a red eye turning in its guard
    P(w, [(-0.06, 0.14, 1), (-0.11, 0.5), (-0.13, 0.9), (-0.22, 1.16, 1), (-0.06, 1.12, 1), (0.04, 1.24, 1), (0.16, 1.14, 1), (0.22, 1.2, 1), (0.2, 0.8), (0.14, 0.4), (0.08, 0.14, 1)], 2, t=0.034, inset=0.045, col='redmetal', edge='steel', inner='crimson', inner_w=0.016, cut=lambda x, z: x > 0.06); runes(w, (0.4, 0.58, 0.76, 0.94), 'g_red', y=0.036, s=0.04); ring_(w, 0.1, 0.1, 0.022, 'dark', n=14); orb(w, 0.1, 0.055, 'g_red', 'g_white'); hilt(w, 0.08, 0.22, 'dark', 'steel', 0.12); one(w, 'crimson', 'soot', 'dark')
# ── The Black Temple ─────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def halberd_desolation(w):  # Halberd of Desolation: a gold-hafted spear through two back-swept grey crescents, green about it
    axe_haft(w, 'gold', 1.1, a='leatherdark', b='soot', metal='oldgold', low=-0.9); H = 1.12
    two(lambda s, f: P(w, f([(0.03, H + 0.06, 1), (0.16, H + 0.12), (0.3, H + 0.36, 1), (0.42, H + 0.14), (0.4, H - 0.14), (0.22, H - 0.38, 1), (0.26, H - 0.14), (0.14, H - 0.06), (0.03, H - 0.06, 1)]), 3, t=0.034, inset=0.04, col='grey', edge='white')); w.blade([(H + 0.04, .05), (H + 0.2, .075), (H + 0.7, 0)], 'steel', 'g_fel', t=0.032); w.box((0, 0, H - 0.02), (0.07, 0.06, 0.12), 'gold', 'palegold', bev=0.5); w.gem((0, -0.07, H), 0.036, 'g_green', 'palegold')
@weapon
def rising_tide(w):  # Rising Tide: a square red axe-head, hooked at every corner, an eye carved in it
    axe_haft(w, 'crimson', 0.82, low=-0.26, a='leatherdark', b='soot', metal='redmetal', r=0.036); H = 0.68; P(w, [(-0.1, H + 0.1, 1), (-0.22, H + 0.24, 1), (0.02, H + 0.2), (0.24, H + 0.36, 1), (0.36, H + 0.26, 1), (0.31, H + 0.02), (0.38, H - 0.2, 1), (0.22, H - 0.34, 1), (0.02, H - 0.2), (-0.2, H - 0.22, 1), (-0.1, H - 0.08, 1)], 2, t=0.05, inset=0.05, col='redmetal', edge=(0xe08a80, 'm'), cut=lambda x, z: x > 0.26)
    lit(w, [(0.02, H, 1), (0.12, H + 0.09), (0.24, H, 1), (0.12, H - 0.09)], 'emberred', 0.05, 'red'); orb(w, H, 0.04, 'g_red', 'g_yellow', 0.13, -0.055); orb(w, H, 0.04, 'g_red', 'g_yellow', 0.13, 0.055)
@weapon
def maelstrom_fury(w):  # The Maelstrom's Fury: a broad flame-gold blade in jaws of blue stone, white fire where they meet
    P(w, [(-0.06, 0.12, 1), (-0.09, 0.36), (-0.04, 0.62), (0.1, 0.94, 1), (0.14, 0.6), (0.1, 0.3), (0.06, 0.12, 1)], 4, t=0.034, inset=0.045, col=(0xe8a040, 'm'), edge='g_yellow'); orb(w, 0.16, 0.055, 'g_yellow', 'g_white', y=-0.02); [w.spike((q * s, 0, 0.06), (0.5 * s, 0, 1), L, 0.045, 'blue', 'g_blue', sides=4) for s in (1, -1) for q, L in ((0.04, 0.26), (0.1, 0.17))]; w.box((0, 0, 0.05), (0.12, 0.05, 0.045), 'navy', 'blue', bev=0.4); shank(w, 'crimson', 'soot', 'navy')
@weapon
def legionkiller(w):  # Legionkiller: a riveted bronze engine of a crossbow with fel-green lenses
    p = xbow(w, 'bark', 'bronze', 'gold', wood_edge='bronze', cols=['bronze', 'oldgold'], half=0.5, sweep=0.12, thick=0.05); w.ball((0, -0.42, 0.05), (0.11, 0.16, 0.08), 'bronze', sides=8, rings=6, top=C('gold')); [w.ball((x, y, 0.1), 0.034, 'g_green', sides=7, top=C('g_fel')) for x, y in ((0, -0.42), (0.13, -0.62), (-0.13, -0.62))]; [w.box((p[4][0] * s, p[4][1], 0.0), (0.05, 0.05, 0.05), 'oldgold', 'palegold', bev=0.4) for s in (1, -1)]; [w.spike((0.2 * s, p[2][1] - 0.02, 0), (0.3 * s, -1, 0), 0.17, 0.036, 'gold', 'palegold') for s in (1, -1)]
@weapon
def brutalizer(w):  # The Brutalizer: a butcher's slab of copper on a hooked red handle, two hot eyes in it
    P(w, [(-0.1, 0.32, 1), (-0.12, 0.92, 1), (0.02, 0.98, 1), (0.05, 0.92, 1), (0.16, 1.02, 1), (0.34, 0.92, 1), (0.3, 0.6), (0.34, 0.34, 1), (0.12, 0.26, 1)], 1, t=0.044, inset=0.05, col='copper', edge='palestone', cut=lambda x, z: x > 0.2); [orb(w, z, 0.034, 'g_fire', 'g_yellow', 0.06, y) for z in (0.52, 0.7) for y in (-0.04, 0.04)]; w.haft(-0.1, 0.36, 0.036, 'rust'); w.horn([(0, 0, 0.32), (-0.13, 0, 0.26), (-0.17, 0, 0.1)], 0.036, 'emberred', 'orange'); w.horn([(0, 0, -0.1), (0.01, 0, -0.24), (0.13, 0, -0.28)], 0.036, 'emberred', 'orange'); w.wrap(-0.1, 0.12, 0.042, 'red', 'crimson', turns=4)
@weapon
def messenger_fate(w):  # Messenger of Fate: a gold spearpoint of a dagger, pierced and scrolled
    P(w, both([(0, 0.08, 1), (0.06, 0.1, 1), (0.17, 0.3, 1), (0.1, 0.44), (0, 0.98, 1)]), 2, t=0.034, inset=0.045, col='oldgold', edge='palegold'); lit(w, both([(0, 0.2, 1), (0.04, 0.3), (0.02, 0.4), (0, 0.56, 1)]), 'g_yellow', 0.034, 'gold'); two(lambda s, f: w.horn([(0.04 * s, 0, 0.12), (0.14 * s, 0, 0.1), (0.17 * s, 0, 0.0)], 0.03, 'oldgold', 'palegold')); shank(w, 'leather', 'moss', 'gold')
@weapon
def prismatic_wand(w):  # Wand of Prismatic Focus: a brass hand holding up one large blue-violet diamond
    rod(w, 'navy', 'soot', 'brass', 'brass', 0.38); w.crystal((0, 0, 0.42), (0, 0, 1), 0.36, 0.1, 'g_blue', 'g_violet', sides=6); around(4, lambda c, s, k: w.horn([(c * 0.03, s * 0.03, 0.34), (c * 0.13, s * 0.13, 0.42), (c * 0.1, s * 0.1, 0.56)], 0.026, 'brass', 'palegold'), 0.0); two(lambda s, f: w.feather((0.02 * s, 0, 0.34), (s, 0, 0.3), 0.18, 0.034, 'brass', 'palegold'))
@weapon
def torch_damned(w):  # Torch of the Damned: a grey spiked cage of a head, violet fire burning inside
    axe_haft(w, 'dark', 0.96, a='leatherdark', b='soot', metal='grey'); H = 1.18; orb(w, H, 0.13, 'g_violet', 'g_pink', tall=1.3); around(4, lambda c, s, k: [w.horn([(c * 0.05, s * 0.05, H + u - 0.12), (c * 0.24, s * 0.24, H + u - 0.06), (c * 0.24, s * 0.24, H + u + 0.12)], 0.06, 'grey', 'steel') for u in (-0.06, 0.12)], 0.0); w.crystal((0, 0, H + 0.12), (0, 0, 1), 0.24, 0.05, 'g_violet', 'g_pink'); w.band(0.94, 0.08, 0.08, 'grey')
@weapon
def blade_savagery(w):  # Blade of Savagery: a rusted red and teal blade between two long backward horns, a gold point
    P(w, both([(0, 0.12, 1), (0.08, 0.12, 1), (0.12, 0.36, 1), (0.06, 0.48), (0.07, 0.8), (0, 1.34, 1)]), 2, t=0.034, inset=0.035, col='redmetal', edge='palegold', inner='tealdark', inner_w=0.016); two(lambda s, f: P(w, f([(0.04, 0.3, 1), (0.12, 0.42), (0.26, 0.78, 1), (0.22, 0.46), (0.17, 0.22, 1), (0.05, 0.18, 1)]), 3, t=0.028, inset=0.02, col='tealdark', edge='g_teal')); hilt(w, 0.07, 0.18, 'rust', 'gold', -0.08); one(w, 'tealdark', 'soot', 'rust')
@weapon
def betrayer_bow(w):  # Black Bow of the Betrayer: black iron limbs like bat wings, a spired block, two fel eyes
    p = limb(1.0, 0.3, 0.05); bow(w, p, [0.05, 0.05, 0.044, 0.04, 0.036, 0.032, 0.026, 0.02, 0.01], ['dark', 'grey'], squash=0.6, string='moss'); w.box((0, -0.04, 0), (0.1, 0.09, 0.05), 'dark', 'grey', bev=0.4); [w.spike((x, -0.1, 0), (x, -1, 0), L, 0.026, 'dark', 'steel') for x, L in ((-0.07, 0.17), (0, 0.27), (0.07, 0.17))]; [w.ball((0.17 * s, -0.01, 0.03), 0.034, 'g_green', sides=7, top=C('g_fel')) for s in (1, -1)]; [w.spike((p[i][0] * s, p[i][1], 0), (0.2 * s, 1, 0), 0.12, 0.024, 'dark', 'grey') for s in (1, -1) for i in (3, 5)]
@weapon
def azzinoth_bulwark(w):  # Bulwark of Azzinoth: a plain tall oblong of violet-grey steel, small diamonds stamped down it
    o = [(-0.3, 0.6), (0.3, 0.6), (0.32, -0.6), (-0.32, -0.6)][::1]; on = face(w, o, 'violetsteel', (0x4e4a62, 'm'), rim_w=0.1, depth=0.07, rim_edge='steel'); [lay(w, [(x, z + 0.05), (x + 0.035, z), (x, z - 0.05), (x - 0.035, z)], on, 'dark', 'steel', t=0.02, inset=0.008) for x in (-0.17, 0, 0.17) for z in (0.4, 0.13, -0.14, -0.4)]
@weapon
def crystal_spire(w):  # Crystal Spire of Karabor: a black fan of spikes about a long blue spire
    w.haft(-0.24, 0.58, 0.034, 'dark'); one(w, 'navy', 'soot', 'blued'); H = 0.68; w.crystal((0, 0, H), (0, 0, 1), 0.56, 0.08, 'g_blue', 'g_white', sides=6); [w.horn([(0.03 * s, 0, H - 0.06), (0.16 * s * k, 0, H + u), (0.27 * s * k, 0, H + u + 0.17 * k)], 0.04, 'blued', 'g_blue') for s in (1, -1) for u, k in ((0.1, 0.8), (0.0, 1.0), (-0.12, 0.9))]; [w.horn([(0, 0.03 * s, H - 0.04), (0, 0.13 * s, H + 0.04), (0, 0.18 * s, H + 0.2)], 0.036, 'blued', 'g_blue') for s in (1, -1)]; w.ball((0, 0, H - 0.02), (0.09, 0.08, 0.09), 'dark', sides=8, top=C('blued'))
@weapon
def shard_azzinoth(w):  # Shard of Azzinoth: a curved shard of fel-green light, saw-toothed on its back
    P(w, [(-0.05, 0.06, 1), (-0.09, 0.2, 1), (-0.04, 0.24), (-0.07, 0.38, 1), (0.0, 0.42), (-0.01, 0.56, 1), (0.08, 0.6), (0.12, 0.74, 1), (0.36, 0.86, 1), (0.24, 0.6), (0.14, 0.36), (0.08, 0.06, 1)], 2, t=0.032, inset=0.05, col='g_green', edge='g_fel', inner='green', inner_w=0.014); w.ball((0, 0, 0.05), (0.08, 0.05, 0.045), 'moss', sides=7, top=C('green')); shank(w, 'moss', 'leatherdark', 'green')
@weapon
def zhardoom(w):  # Zhar'doom, Greatstaff of the Devourer: a horned devourer's head, green-eyed, a red tongue of flame
    shaft(w, 'bark', 0.98, (-0.24, 0.34, 0.7), 'rust', 'crimson', 'leatherdark'); w.ball((0, 0, 1.12), (0.13, 0.15, 0.15), 'crimson', sides=9, rings=7, top=C('redmetal')); w.ball((0, -0.16, 1.07), (0.08, 0.1, 0.055), 'redmetal', sides=7); w.ball((0, -0.13, 0.99), (0.06, 0.09, 0.03), 'crimson', sides=7)
    for s in (1, -1): w.ball((0.07 * s, -0.13, 1.16), 0.03, 'g_green', sides=6); w.horn([(0.08 * s, 0, 1.2), (0.26 * s, 0, 1.24), (0.3 * s, 0, 1.44), (0.17 * s, 0, 1.6)], 0.05, 'bonedark', 'bone', n=5); w.horn([(0.1 * s, 0, 1.08), (0.24 * s, 0, 1.02), (0.3 * s, 0, 1.12)], 0.036, 'bonedark', 'bone'); [w.spike((x * s, -0.22, 1.05), (0, 0, -1), 0.06, 0.013, 'bone', 'cloth') for x in (0.02, 0.05)]
    w.crystal((0, 0, 1.24), (0, 0, 1), 0.24, 0.05, 'g_green', 'g_fel')

# ── Zul'Aman, Sunwell Plateau ────────────────────────────────────────────────────────────────────────────────────────
@weapon
def heartless(w):  # Heartless: a broad teal-lit blade that ends in a curling wave, gold scales at its foot
    P(w, [(-0.07, 0.14, 1), (-0.1, 0.6), (-0.16, 0.92), (-0.08, 1.24), (0.16, 1.34, 1), (0.3, 1.2, 1), (0.14, 1.16), (0.16, 0.96), (0.13, 0.6), (0.1, 0.14, 1)], 4, t=0.034, inset=0.055, col=(0x3a9aa8, 'c'), edge='g_teal'); [P(w, [(-0.08, z, 1), (0.1, z, 1), (0.01, z + 0.17, 1)], 1, t=0.044 - 0.003 * k, inset=0.02, col='copper', edge='gold') for k, z in enumerate((0.12, 0.24, 0.36))]; hilt(w, 0.08, 0.17, 'gold', 'palegold', 0.06); one(w, 'red', 'crimson', 'gold')
@weapon
def amani_bow(w):  # Ancient Amani Longbow: a red troll's mask in the middle, jointed bone arms with claws for its limbs
    q = limb(0.92, 0.36, 0.1); bow(w, q, [0.044, 0.034, 0.05, 0.034, 0.03, 0.046, 0.03, 0.022, 0.014], [C('rust'), C('emberred')], string='tan')
    for s in (1, -1): [w.ball((q[i][0] * s, q[i][1], 0), 0.052, 'emberred', sides=6, top=C('rust')) for i in (2, 5)]; [w.spike((q[8][0] * s, q[8][1], 0), (a * s, b, 0), 0.15, 0.026, 'bone', 'cloth') for a, b in ((1, 0.2), (0.7, -0.6), (0.3, 1))]; [w.spike((q[i][0] * s, q[i][1], 0), (0.3 * s, -1, 0), 0.12, 0.026, 'bone', 'cloth') for i in (2, 5)]
    w.box((0, -0.05, 0), (0.1, 0.06, 0.11), 'red', 'copper', bev=0.6); [w.ball((0.045 * s, -0.12, 0.03), 0.022, 'g_yellow', sides=6) for s in (1, -1)]; [w.horn([(0.04 * s, -0.11, -0.05), (0.1 * s, -0.2, -0.05), (0.09 * s, -0.27, 0.0)], 0.02, 'bone', 'cloth') for s in (1, -1)]; [w.feather((x, -0.08, 0.08), (x * 4, -0.6, 1), 0.2, 0.034, 'green', 'gold') for x in (-0.06, 0, 0.06)]
@weapon
def twisted_visions(w):  # Blade of Twisted Visions: a fleshy red blade that ends in curling horns, studs down its side
    P(w, [(-0.08, 0.1, 1), (-0.1, 0.5), (-0.13, 0.86), (-0.02, 1.0), (0.14, 1.3, 1), (0.13, 1.04), (0.32, 1.06, 1), (0.2, 0.86), (0.36, 0.74, 1), (0.18, 0.66), (0.12, 0.4), (0.1, 0.1, 1)], 3, t=0.05, inset=0.06, col=(0xa83a48, 'c'), edge=(0xe8a8a0, 'c')); [orb(w, z, 0.02, 'bone', 'cloth', x, y) for x, z in ((-0.03, 0.3), (-0.04, 0.48), (-0.05, 0.66), (-0.03, 0.84)) for y in (-0.05, 0.05)]; hilt(w, 0.06, 0.16, 'crimson', 'bone', -0.06); one(w, 'crimson', 'soot', 'redmetal')
@weapon
def cleaver_unforgiving(w):  # Cleaver of the Unforgiving: a bronze-bound fist with a wedge of white stone on either side
    axe_haft(w, 'bark', 0.84, low=-0.26, a='tealdark', b='leatherdark', metal='bronze', r=0.036); H = 0.68; two(lambda s, f: P(w, f([(0.07, H + 0.1, 1), (0.22, H + 0.18), (0.32, H + 0.26, 1), (0.35, H + 0.02), (0.29, H - 0.26, 1), (0.2, H - 0.14), (0.07, H - 0.1, 1)]), 2, t=0.06, inset=0.07, col='palestone', edge='white', cut=lambda x, z: abs(x) > 0.22)); w.box((0, 0, H), (0.1, 0.085, 0.16), 'tealdark', 'gold', bev=0.25); [w.box((0, 0, H + q), (0.115, 0.1, 0.022), 'gold', 'palegold') for q in (-0.12, 0, 0.12)]
@weapon
def dark_blessing(w):  # Dark Blessing: a white-lit orb gripped by gold-veined blocks of pale stone set crosswise
    w.haft(-0.24, 0.62, 0.034, 'gold'); one(w, 'leatherdark', 'soot', 'gold'); H = 0.82; orb(w, H, 0.12, 'g_blue', 'g_white'); two(lambda s, f: P(w, f([(0.02, H - 0.2, 1), (0.14, H - 0.18, 1), (0.25, H - 0.04, 1), (0.24, H + 0.2, 1), (0.15, H + 0.18, 1), (0.13, H), (0.02, H - 0.12, 1)]), 1, t=0.07, inset=0.028, col='palestone', edge='gold')); [w.box((0, 0.12 * s, H), (0.05, 0.03, 0.15), 'gold', 'palegold', bev=0.5) for s in (1, -1)]
@weapon
def jinrohk(w):  # Jin'rohk, The Great Apocalypse: a vast white hooked blade scored with jagged light, teal cloth at its neck
    P(w, [(-0.08, 0.16, 1), (-0.12, 0.7), (-0.14, 1.2), (-0.06, 1.56), (0.16, 1.82), (0.42, 1.9, 1), (0.32, 1.66), (0.26, 1.4, 1), (0.3, 1.28, 1), (0.2, 1.1), (0.17, 0.6), (0.12, 0.16, 1)], 4, t=0.038, inset=0.07, col='steel', edge='g_white', cut=lambda x, z: x > 0.1); vein(w, [(0, 0.3), (-0.04, 0.5), (0.03, 0.72), (-0.04, 0.96), (0.03, 1.2), (0.02, 1.44), (0.16, 1.66)], 'g_teal', 0.04, 0.014); w.wrap(0.0, 0.16, 0.06, 'teal', 'tealdark', turns=3); hilt(w, 0.13, 0.2, 'bone', 'cloth', 0.1); long(w, 'leather', 'tealdark', 'bone')
@weapon
def dragonscale_blade(w):  # Dragonscale-Encrusted Longblade: grey steel overgrown with ruddy dragon hide, green breath
    P(w, [(-0.07, 0.12, 1), (-0.1, 0.44), (-0.04, 0.76), (-0.08, 1.0), (0.08, 1.38, 1), (0.13, 1.0), (0.1, 0.7), (0.12, 0.4), (0.08, 0.12, 1)], 4, t=0.034, inset=0.045, col='grey', edge='steel'); [P(w, [(-0.08 + 0.01 * (k % 2), z, 1), (0.07, z + 0.02, 1), (0.02, z + 0.15, 1), (-0.05, z + 0.12, 1)], 1, t=0.046, inset=0.02, col=(0x7a3e34, 'c'), edge='copper') for k, z in enumerate((0.12, 0.24, 0.36, 0.48))]; vein(w, [(0.04, 0.6), (0.0, 0.8), (0.05, 1.0), (0.06, 1.2)], 'g_green', 0.036, 0.012); hilt(w, 0.07, 0.18, (0x7a3e34, 'c'), 'g_green', 0.1); one(w, 'crimson', 'soot', 'grey')
def dragonfang(w, col, edge, metal, gem_, wrap_): # (two daggers of the Sunwell share a shape: a white slant blade in a scrolled gold sheath)
    P(w, [(-0.045, 0.3, 1), (-0.05, 0.62), (0.05, 0.94, 1), (0.13, 0.7), (0.11, 0.44), (0.09, 0.3, 1)], 3, t=0.028, inset=0.04, col=col, edge=edge); P(w, [(-0.06, 0.06, 1), (-0.09, 0.26), (-0.06, 0.46, 1), (0.0, 0.36), (0.06, 0.5, 1), (0.13, 0.36), (0.14, 0.2, 1), (0.07, 0.06, 1)], 3, t=0.04, inset=0.03, col=metal, edge='palegold'); w.gem((0.02, -0.045, 0.2), 0.036, gem_, 'palegold'); w.horn([(0, 0, 0.07), (0.12, 0, 0.05), (0.17, 0, -0.04)], 0.032, metal, 'palegold'); shank(w, wrap_, 'soot', metal)
@weapon
def fang_kalecgos(w):  # Fang of Kalecgos: white steel out of a sheath of gold and fire
    dragonfang(w, 'steel', 'white', 'copper', 'g_fire', 'crimson')
@weapon
def reign_misery(w):  # Reign of Misery: a sheaf of grey blades bound like ribs, violet mist between
    w.haft(-0.24, 0.6, 0.034, 'dark'); one(w, 'violet', 'soot', 'grey'); H = 0.8; orb(w, H, 0.07, 'g_violet', 'g_pink', tall=1.5); [P(w, [(x - 0.04, H - 0.2 + 0.05 * abs(k), 1), (x + 0.04, H - 0.2 + 0.05 * abs(k), 1), (x + 0.045, H + 0.12, 1), (x + 0.03 * k, H + 0.32 - 0.06 * abs(k), 1), (x - 0.045, H + 0.1, 1)], 1, t=0.05, inset=0.024, col='grey', edge='steel', y=y) for k, x, y in ((-1, -0.13, 0), (0, 0, -0.08), (0, 0, 0.08), (1, 0.13, 0))]; [w.box((0, 0, H + q), (0.2, 0.11, 0.022), 'dark', 'violetsteel') for q in (-0.12, 0.04)]
    [w.spike((0.18 * s, 0, H + q), (s, 0, 0.4), 0.1, 0.03, 'grey', 'white') for s in (1, -1) for q in (-0.12, 0.04)]
@weapon
def torrents_staff(w):  # Grand Magister's Staff of Torrents: blue-grey, a curved claw over a red-white stone, a light at the foot
    shaft(w, 'blued', 1.0, (-0.5, -0.24, 0.34, 0.66, 0.9), 'steel', 'navy', 'soot', foot=None); orb(w, 1.2, 0.09, 'g_blue', 'g_white'); w.horn([(0.0, 0, 0.98), (0.2, 0, 1.04), (0.24, 0, 1.28), (0.08, 0, 1.46), (-0.12, 0, 1.44)], 0.055, 'steel', 'white', n=5); w.horn([(0, 0, 0.98), (-0.16, 0, 1.04), (-0.19, 0, 1.2)], 0.045, 'steel', 'white'); w.horn([(0.2, 0, 1.12), (0.34, 0, 1.14), (0.38, 0, 1.3)], 0.034, 'redmetal', 'red'); orb(w, -0.88, 0.06, 'g_blue', 'g_white')
@weapon
def sword_breaker(w):  # Sword Breaker's Bulwark: a gold cross over red crystal panes, a blue spike at the top, a green stone
    o = [(-0.3, 0.46), (0.3, 0.46), (0.36, 0.1), (0.3, -0.5), (0, -0.56), (-0.3, -0.5), (-0.36, 0.1)]; on = face(w, o, 'gold', 'crimson', rim_w=0.12, depth=0.1, rim_edge='palegold'); [lay(w, [(x + a * 0.11, z + b * h) for a, b in ((-1, 0.8), (0, 1), (1, 0.8), (1, -0.8), (0, -1), (-1, -0.8))], on, 'red', 'copper', t=0.07, inset=0.05) for x, z, h in ((-0.16, 0.24, 0.13), (0.16, 0.24, 0.13), (-0.15, -0.2, 0.2), (0.15, -0.2, 0.2))]
    lay(w, both([(0, 0.44), (0.03, 0.44), (0.03, -0.54), (0, -0.54)]), on, 'gold', 'palegold', t=0.06, inset=0.012); lay(w, [(-0.34, 0.09), (0.34, 0.09), (0.34, 0.03), (-0.34, 0.03)], on, 'gold', 'palegold', t=0.06, inset=0.012); w.gem((0, on(0, 0.06) - 0.05, 0.06), 0.07, 'g_green', 'palegold', back=False); w.crystal((0, 0, 0.46), (0, 0, 1), 0.2, 0.05, 'blue', 'g_blue')
@weapon
def archons_gavel(w):  # Archon's Gavel: a flanged golden head about a yellow lens, teal in its hollows
    w.haft(-0.24, 0.6, 0.036, 'gold'); one(w, 'red', 'crimson', 'gold'); H = 0.82; around(4, lambda c, s, k: P(w, [(a, b, 1) for a, b in ((0.04, H - 0.2), (0.2, H - 0.18), (0.26, H - 0.02), (0.2, H + 0.06), (0.24, H + 0.2), (0.04, H + 0.16))] if k == 0 else turn([(a, b, 1) for a, b in ((0.04, H - 0.2), (0.2, H - 0.18), (0.26, H - 0.02), (0.2, H + 0.06), (0.24, H + 0.2), (0.04, H + 0.16))]), 1, t=0.05, inset=0.035, col='gold', edge='palegold', inner='tealdark') if k in (0, 2) else w.box((0, s * 0.12, H), (0.05, 0.08, 0.17), 'tealdark', 'gold', bev=0.4))
    w.ball((0, 0, H), (0.12, 0.13, 0.15), 'gold', sides=9); [orb(w, H, 0.07, 'g_yellow', 'g_white', y=0.14 * s) for s in (1, -1)]; w.spike((0, 0, H + 0.12), (0, 0, 1), 0.18, 0.06, 'gold', 'palegold')
@weapon
def quelthalas_bow(w):  # Golden Bow of Quel'Thalas: dark limbs breaking into tall golden wing-blades, a red-gold crest
    p = limb(0.95, 0.34, 0.12); bow(w, p, [0.05, 0.056, 0.05, 0.044, 0.04, 0.034, 0.03, 0.022, 0.012], ['bark', 'bronze'], string='g_yellow')
    for s in (1, -1): [w.horn([(p[i][0] * s, p[i][1], 0), ((p[i][0] + 0.09) * s, p[i][1] - 0.14, 0), ((p[i][0] + 0.02) * s, p[i][1] - L, 0)], 0.036, 'gold', 'palegold', n=4) for i, L in ((3, 0.24), (6, 0.36))]
    w.box((0, -0.05, 0), (0.08, 0.06, 0.08), 'redmetal', 'gold', bev=0.6); w.gem((0, -0.06, 0.09), 0.04, 'gemred', 'gold', back=False); [w.feather((0.05 * s, -0.08, 0), (0.7 * s, -1, 0), 0.2, 0.04, 'red', 'gold') for s in (1, -1)]
@weapon
def exsanguination(w):  # Shiv of Exsanguination: the same white blade, its gold sheath scrolled finer over a black grip
    dragonfang(w, 'palestone', 'white', 'gold', 'gemred', 'dark'); vein(w, [(-0.03, 0.14), (0.05, 0.22), (0.0, 0.32), (0.08, 0.38)], 'bark', 0.042, 0.009)
@weapon
def angelic_aegis(w):  # Aegis of Angelic Fortune: green and gold, a red-gold keep of spires rising from it
    o = both([(0, 0.5), (0.2, 0.42), (0.36, 0.44), (0.4, 0.06), (0.26, -0.34), (0, -0.56)]); on = face(w, o, 'gold', 'moss', rim_w=0.12, depth=0.12, rim_edge='palegold'); [lay(w, [(x - d, -0.3 + abs(x) * 0.6), (x - d, h), (x, h + 0.13), (x + d, h), (x + d, -0.3 + abs(x) * 0.6)][::-1], on, c, 'palegold', t=0.05 + 0.02 * (x == 0), inset=0.025) for x, d, h, c in ((-0.18, 0.06, 0.16, 'red'), (0.18, 0.06, 0.16, 'red'), (0, 0.085, 0.3, 'copper'))]
    w.gem((0, on(0, 0) - 0.08, 0.02), 0.075, 'g_green', 'palegold', back=False); [w.crystal((0.36 * s, -0.02, 0.4), (0.5 * s, 0, 1), 0.17, 0.04, 'blue', 'g_blue') for s in (1, -1)]
@weapon
def muramasa(w):  # Muramasa: a long grey sword widening to a forked end, a green eye near the point
    P(w, [(-0.05, 0.12, 1), (-0.05, 0.8), (-0.12, 1.0), (-0.24, 1.2, 1), (-0.04, 1.24), (0.16, 1.42, 1), (0.26, 1.16, 1), (0.14, 1.0), (0.07, 0.8), (0.06, 0.12, 1)], 3, t=0.032, inset=0.04, col='grey', edge='steel'); lit(w, [(-0.06, 1.1, 1), (0.03, 1.17), (0.12, 1.1, 1), (0.03, 1.03)], 'dark', 0.032, 'rust'); [orb(w, 1.1, 0.028, 'g_green', 'g_fel', 0.03, q) for q in (-0.036, 0.036)]; [w.spike((x, 0, z), (s, 0, 0.5), 0.1, 0.028, 'rust', 'boneold') for x, z, s in ((-0.05, 0.3, -1), (0.06, 0.44, 1), (-0.05, 0.6, -1))]; hilt(w, 0.07, 0.15, 'rust', 'boneold', 0.07); one(w, 'moss', 'leatherdark', 'rust')
@weapon
def apolyon(w):  # Apolyon, the Soul-Render: a dark blade that spreads into three burning yellow-green barbs
    P(w, both([(0, 0.14, 1), (0.08, 0.14, 1), (0.1, 0.8), (0.16, 1.1), (0.4, 1.3, 1), (0.24, 1.36), (0.34, 1.62, 1), (0.13, 1.5), (0, 1.86, 1)]), 3, t=0.038, inset=0.06, col='bark', edge='g_fel'); lit(w, both([(0, 0.3, 1), (0.03, 0.5), (0.04, 1.1), (0, 1.5, 1)]), 'g_yellow', 0.038, 'g_fel'); P(w, both([(0, 0.02, 1), (0.12, 0.04), (0.26, 0.0, 1), (0.22, 0.18, 1), (0.1, 0.18), (0, 0.3, 1)]), 2, t=0.055, inset=0.03, col='bronze', edge='gold'); orb(w, 0.13, 0.05, 'g_fel', 'g_yellow', y=-0.04); long(w, 'crimson', 'soot', 'bronze')
@weapon
def crux_apocalypse(w):  # Crux of the Apocalypse: a white fork of a dagger in a gold frame winged like a crown, green stones
    two(lambda s, f: P(w, f([(0.012, 0.36, 1), (0.03, 0.96, 1), (0.1, 0.7), (0.08, 0.36, 1)]), 2, t=0.026, inset=0.03, col='white', edge='white')); P(w, both([(0, 0.06, 1), (0.08, 0.08), (0.1, 0.2), (0.2, 0.28, 1), (0.13, 0.36), (0.17, 0.52, 1), (0.08, 0.46), (0, 0.6, 1)]), 2, t=0.042, inset=0.03, col='gold', edge='palegold'); [w.gem((0, -0.046, z), r, 'g_green', 'palegold') for z, r in ((0.22, .036), (0.4, .024))]; shank(w, 'soot', 'dark', 'gold'); w.gem((0, -0.03, -0.24), 0.02, 'g_green', 'gold')
@weapon
def sindorei_staff(w):  # Golden Staff of the Sin'dorei: a red haft, a golden spear-shaped frame with a green star inside
    shaft(w, 'red', 1.0, (-0.24, 0.34, 0.7, 0.94), 'gold', 'crimson', 'soot', foot='gold'); H = 1.0
    two(lambda s, f: P(w, f([(0.012, H - 0.04, 1), (0.13, H), (0.2, H + 0.18), (0.14, H + 0.42), (0.012, H + 0.72, 1), (0.05, H + 0.42), (0.1, H + 0.2), (0.012, H + 0.06, 1)]), 3, t=0.055, inset=0.03, col='orange', edge='gold')); orb(w, H + 0.2, 0.05, 'g_green', 'g_yellow'); orb(w, -0.95, 0.055, 'g_yellow', 'g_white')
@weapon
def sanctification(w):  # Hammer of Sanctification: a sheaf of ivory plates flaming red at the base, teal ribbons of water
    w.haft(-0.24, 0.62, 0.034, 'gold'); one(w, 'tealdark', 'soot', 'gold'); H = 0.82; w.box((0, 0, H), (0.12, 0.12, 0.16), 'red', 'gemred', bev=0.3); [w.box((x, 0, H + 0.02), (0.022, 0.14, 0.2), 'bone', 'white', bev=0.3) for x in (-0.17, -0.09, 0.0, 0.09, 0.17)]; [w.spike((x, y, H - 0.1), (x, y * 2, 1), 0.24, 0.034, 'g_fire', 'g_yellow') for x in (-0.12, 0.04, 0.13) for y in (-0.14, 0.14)]
    w.tube([(0.2 * math.cos(a), 0.17 * math.sin(a), H - 0.2 + 0.06 * a) for a in [k * 0.6 for k in range(12)]], [0.02] * 11 + [0.004], 'teal', sides=5)
@weapon
def sunflare(w):  # Sunflare: a tongue of living flame, a red stone in green leaves for its cross
    P(w, [(-0.045, 0.12, 1), (-0.09, 0.28), (-0.05, 0.44), (-0.08, 0.58), (0.02, 0.74), (0.18, 0.98, 1), (0.14, 0.7), (0.17, 0.56, 1), (0.1, 0.4), (0.13, 0.26, 1), (0.05, 0.12, 1)], 4, t=0.036, inset=0.05, col='g_red', edge='g_fire', inner='g_yellow', inner_w=0.014); w.ball((0, 0, 0.07), (0.07, 0.06, 0.065), 'red', sides=9, top=C('gemred')); [w.horn([(0.05 * s, 0, 0.06), (0.15 * s, 0, 0.02), (0.18 * s, 0, 0.13)], 0.03, 'green', 'gold') for s in (1, -1)]; shank(w, 'crimson', 'soot', 'gold')
@weapon
def monolithic_cleaver(w):  # Ingvar's Monolithic Cleaver: four square stone blades about a leather-bound post
    axe_haft(w, 'dark', 1.26, a='leatherdark', b='soot', metal='tealdark'); H = 1.04; two(lambda s, f: P(w, f([(0.03, H + 0.13, 1), (0.22, H + 0.13), (0.3, H + 0.34, 1), (0.52, H + 0.24, 1), (0.52, H - 0.22, 1), (0.3, H - 0.34, 1), (0.22, H - 0.12), (0.03, H - 0.12, 1)]), 1, t=0.06, inset=0.06, col='stonelight', edge='white', cut=lambda x, z: abs(x) > 0.4)); w.box((0, 0, H), (0.1, 0.09, 0.2), 'bark', 'copper', bev=0.3); [w.box((0.16 * s, 0, H), (0.03, 0.075, 0.13), 'bark', 'copper') for s in (1, -1)]; w.box((0, 0, H + 0.26), (0.06, 0.06, 0.08), 'stonelight', 'white', bev=0.4)
def twin_staff(w, wood, metal, hot, top, tilt=0.8): # (four staves share it in WoW: a thorned black knot of iron at each end, a light in it)
    shaft(w, wood, 1.0, (-0.24, 0.32), metal, 'leatherdark', 'soot', foot=None)
    for z, d, k in ((1.0, 1, 1.0), (-0.84, -1, 0.85)):
        w.band(z, 0.08 * k, 0.1, metal, sides=8); orb(w, z + 0.2 * d * k, 0.07 * k, hot, top); around(4, lambda c, s, j: w.horn([(c * 0.05, s * 0.05, z), (c * 0.15 * k, s * 0.15 * k, z + 0.1 * d * k), (c * 0.13 * k, s * 0.13 * k, z + 0.34 * d * k)], 0.055 * k, metal, wood, n=4)); around(4, lambda c, s, j: w.spike((c * 0.1 * k, s * 0.1 * k, z + 0.08 * d * k), (c, s, tilt * d), 0.13 * k, 0.034 * k, metal, 'grey'), 0.0)
@weapon
def feral_staff(w):  # Enraged Feral Staff: black iron, thorned knots at both ends, a green light in each
    twin_staff(w, 'dark', 'tealdark', 'g_green', 'g_teal')
@weapon
def sanlayn_wand(w):  # Wand of the San'layn: violet crystal faces in a black and green sheath, tapering to a lit point
    rod(w, 'dark', 'soot', 'moss', 'dark', 0.32); w.crystal((0, 0, 0.34), (0, 0, 1), 0.6, 0.1, (0x9a4ad0, 'c'), 'g_pink', sides=6, base=0.7); [w.box((0.075 * s, 0, 0.44), (0.02, 0.06, 0.13), 'dark', 'g_green', bev=0.4) for s in (1, -1)]; [w.gem((0, -0.1, z), 0.034, 'g_violet', None) for z in (0.5, 0.64)]; w.spike((0, 0, -0.22), (0, 0, -1), 0.15, 0.034, 'moss', 'g_fel')
def orc_shiv(w, blade, edge, bind, eye): # (two daggers share it in WoW: a broad saw-hooked knife of dull gold)
    P(w, [(-0.05, 0.08, 1), (-0.11, 0.2, 1), (-0.06, 0.28), (-0.13, 0.42, 1), (-0.06, 0.5), (-0.02, 0.68), (0.18, 0.86, 1), (0.15, 0.62), (0.12, 0.36), (0.07, 0.08, 1)], 3, t=0.034, inset=0.045, col=blade, edge=edge, inner=bind, inner_w=0.014); w.horn([(0, 0, 0.06), (0.12, 0, 0.08), (0.17, 0, 0.2)], 0.034, blade, edge); w.horn([(0, 0, 0.06), (-0.1, 0, 0.0), (-0.13, 0, -0.1)], 0.03, blade, edge); w.gem((0.01, -0.04, 0.2), 0.026, eye, edge); shank(w, bind, 'leatherdark', blade)
@weapon
def betrayal_dagger(w):  # Dagger of Betrayal: a hooked knife of dull gold on brown leather
    orc_shiv(w, 'oldgold', 'palegold', 'leather', 'gemred')
@weapon
def glacier_vileblade(w):  # Glacier Sharpened Vileblade: a dark leaf split down the middle, pale-lipped, a gold knob at its foot
    two(lambda s, f: P(w, f([(0.014, 0.1, 1), (0.09, 0.12), (0.14, 0.34), (0.1, 0.6), (0.014, 0.92, 1), (0.045, 0.6), (0.05, 0.36), (0.014, 0.2, 1)]), 3, t=0.034, inset=0.026, col='bark', edge='bone')); P(w, both([(0, 0.2, 1), (0.03, 0.36), (0.026, 0.6), (0, 0.8, 1)]), 2, t=0.012, inset=0.01, col='tealdark', edge='g_teal'); w.ball((0, 0, 0.08), (0.06, 0.06, 0.05), 'gold', sides=8, top=C('palegold')); [w.horn([(0.04 * s, 0, 0.08), (0.13 * s, 0, 0.06), (0.16 * s, 0, -0.04)], 0.03, 'tealdark', 'teal') for s in (1, -1)]; shank(w, 'tealdark', 'soot', 'gold')

# ── Utgarde Keep, the Nexus, Azjol-Nerub, Ahn'kahet ──────────────────────────────────────────────────────────────────
@weapon
def unrequited_mace(w):  # War Mace of Unrequited Love: blue ice bursting out of a grey rock
    w.haft(-0.24, 0.62, 0.036, 'dark'); one(w, 'navy', 'soot', 'grey'); H = 0.78; w.ball((0, 0, H - 0.04), (0.13, 0.12, 0.13), 'stonedark', sides=7, rings=5, top=C('stone')); [w.crystal((x * 0.05, y * 0.05, H), (x, y, z), L, r, (0x8ac0e0, 'c'), 'g_white', sides=5) for x, y, z, L, r in ((0.1, 0, 1, 0.4, .085), (0.8, 0.2, 1, 0.32, .07), (-0.7, -0.3, 1, 0.3, .07), (0.2, 0.9, 0.8, 0.24, .06), (-0.1, -0.9, 0.8, 0.24, .06))]; [w.spike((x * 0.08, y * 0.08, H - 0.06), (x, y, -0.1), 0.17, 0.05, 'stone', 'stonelight', sides=4) for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1))]
@weapon
def noble_bulwark(w):  # Bulwark of the Noble Protector: a squared blue-steel shield under a white stone lintel, a hawk's brow on it
    o = [(-0.34, 0.46), (0.34, 0.46), (0.38, 0.2), (0.3, -0.34), (0.14, -0.52), (-0.14, -0.52), (-0.3, -0.34), (-0.38, 0.2)]; on = face(w, o, 'grey', 'blued', rim_w=0.1, depth=0.1, rim_edge='steel'); lay(w, both([(0, 0.5), (0.4, 0.56), (0.42, 0.34), (0.3, 0.3), (0, 0.34)]), on, 'stonelight', 'white', t=0.07, inset=0.03); [w.box((0.24 * s, -0.06, 0.55), (0.06, 0.07, 0.05), 'leather', 'tan') for s in (1, -1)]
    lay(w, both([(0, 0.12), (0.12, 0.2), (0.28, 0.24), (0.24, 0.02), (0.1, -0.06), (0, -0.2)]), on, 'steel', 'ice', t=0.05, inset=0.03); lay(w, both([(0, -0.18), (0.17, -0.06), (0.15, -0.28), (0, -0.42)]), on, 'blued', 'steel', t=0.04, inset=0.025)
@weapon
def fallen_monarch(w):  # Rod of the Fallen Monarch: a rose-red crystal in a thorny gold-green cup, red motes
    rod(w, 'moss', 'soot', 'oldgold', 'moss', 0.32); w.crystal((0, 0, 0.36), (0.12, 0, 1), 0.56, 0.12, 'g_pink', 'g_red', sides=6); around(5, lambda c, s, k: w.horn([(c * 0.03, s * 0.03, 0.28), (c * 0.14, s * 0.14, 0.36), (c * 0.15, s * 0.15, 0.52)], 0.034, 'moss', 'gold')); [orb(w, z, r, 'g_red', 'g_pink', x) for x, z, r in ((0.2, 0.72, .024), (-0.14, 0.66, .02), (0.17, 0.52, .016))]
@weapon
def crypt_blade(w):  # Crypt Lord's Deft Blade: a brown hooked bone blade, a red ringed disc where it leaves the grip
    P(w, [(-0.06, 0.12, 1), (-0.1, 0.4), (-0.12, 0.7), (-0.02, 0.98), (0.2, 1.22, 1), (0.14, 0.94), (0.12, 0.7), (0.2, 0.56, 1), (0.13, 0.4), (0.09, 0.12, 1)], 4, t=0.036, inset=0.04, col=(0x8a6450, 'm'), edge='bone', inner='bark', inner_w=0.016); w.band(0.12, 0.09, 0.08, 'bonedark', sides=12, axis='y'); [w.ball((0, 0.045 * s, 0.12), (0.055, 0.02, 0.055), 'red', sides=8, top=C('gemred')) for s in (1, -1)]; w.horn([(0, 0, 0.1), (-0.14, 0, 0.08), (-0.17, 0, -0.02)], 0.034, 'bonedark', 'bone'); one(w, 'leather', 'leatherdark', 'bonedark')
@weapon
def cobweb_machete(w):  # Cobweb Machete: a short white-steel hatchet of a blade from a dark plated grip, blue inlay
    P(w, [(-0.05, 0.2, 1), (-0.055, 0.5, 1), (-0.13, 0.62, 1), (0.04, 0.84, 1), (0.17, 0.8, 1), (0.1, 0.5), (0.08, 0.2, 1)], 2, t=0.032, inset=0.04, col='steel', edge='white'); w.box((0.015, 0, 0.16), (0.085, 0.045, 0.12), 'bark', 'copper', bev=0.3); lit(w, [(-0.03, 0.12, 1), (0.0, 0.2, 1), (0.04, 0.17, 1), (0.05, 0.25, 1), (0.01, 0.23, 1)], 'g_blue', 0.048); w.spike((0.1, 0, 0.1), (1, 0, 0.3), 0.11, 0.034, 'steel', 'white'); shank(w, 'leather', 'soot', 'dark')
@weapon
def web_staff(w):  # Life-Staff of the Web Lair: black iron, crescents and spurs strung with pale web, a cobwebbed foot
    shaft(w, 'dark', 1.0, (-0.24, 0.34, 0.6, 0.9), 'grey', 'navy', 'soot', foot=None); H = 1.2; w.ball((0, 0, H - 0.1), (0.07, 0.06, 0.11), 'dark', sides=8, top=C('grey')); two(lambda s, f: (P(w, f([(0.04, H - 0.14, 1), (0.2, H - 0.12), (0.34, H + 0.08), (0.26, H + 0.36, 1), (0.22, H + 0.12), (0.13, H - 0.02), (0.04, H - 0.04, 1)]), 3, t=0.034, inset=0.03, col='grey', edge='ice'), w.horn([(0.03 * s, 0, H - 0.02), (0.1 * s, 0, H + 0.16), (0.04 * s, 0, H + 0.4)], 0.034, 'grey', 'ice'), [w.tube([(0.05 * s, 0, H + 0.02), (x * s, 0, H + z)], 0.007, 'g_white', sides=4) for x, z in ((0.27, 0.0), (0.27, 0.14), (0.25, 0.28))], vein(w, [(0.13 * s, H + 0.0), (0.12 * s, H + 0.09), (0.13 * s, H + 0.17)], 'g_white', 0.0, 0.006)))
    around(3, lambda c, s, k: w.horn([(0, 0, -0.82), (c * 0.14, s * 0.14, -0.88), (c * 0.08, s * 0.08, -1.06)], 0.034, 'grey', 'ice')); orb(w, -0.92, 0.05, 'g_blue', 'g_white')
@weapon
def ahnkahet_wand(w):  # Wand of Ahn'kahet: a plain steel spike of a wand, green stone claws round a white light
    rod(w, 'dark', 'soot', 'steel', 'grey', 0.4); orb(w, 0.54, 0.065, 'g_white', 'g_white'); w.spike((0, 0, 0.56), (0, 0, 1), 0.32, 0.05, 'steel', 'white'); around(4, lambda c, s, k: w.horn([(c * 0.03, s * 0.03, 0.36), (c * 0.13, s * 0.13, 0.46), (c * 0.1, s * 0.1, 0.64)], 0.036, 'moss', 'g_green'), 0.0)
@weapon
def sinister_claws(w):  # Staff of Sinister Claws: a dark red pole, black claws shut on a dark red crystal, smoke-violet
    shaft(w, 'crimson', 1.0, (-0.24, 0.34, 0.6, 0.86), 'purple', 'soot', 'dark'); w.crystal((0, 0, 1.0), (0, 0, 1), 0.5, 0.1, (0xa02038, 'c'), 'g_red', sides=6); around(5, lambda c, s, k: w.horn([(c * 0.03, s * 0.03, 0.96), (c * 0.2, s * 0.2, 1.06), (c * 0.21, s * 0.21, 1.26), (c * 0.08, s * 0.08, 1.44)], 0.05, 'dark', 'purple', n=5)); around(5, lambda c, s, k: w.spike((c * 0.17, s * 0.17, 1.1), (c, s, -0.2), 0.1, 0.03, 'dark', 'violet'))
@weapon
def titanium_bow(w):  # Titanium Compound Bow: pale steel limbs that end in hooked claws, a scroll under the grip
    p = limb(0.95, 0.36, 0.14); bow(w, p, [0.05, 0.056, 0.05, 0.046, 0.04, 0.036, 0.04, 0.034, 0.02], ['bronze', 'stonelight'], string='steel'); [w.horn([(p[i][0] * s, p[i][1], 0), ((p[i][0] + 0.05) * s, p[i][1] - 0.13, 0), ((p[i][0] + 0.17) * s, p[i][1] - 0.15, 0)], 0.036, 'stonelight', 'white') for s in (1, -1) for i in (4, 7)]; w.box((0, -0.03, 0), (0.09, 0.06, 0.05), 'bronze', 'gold', bev=0.5); w.gem((0, -0.02, 0.055), 0.026, 'gemred', 'gold', back=False); grip(w, 0.045, 'leather', 'soot')
# ── Drak'Tharon Keep, the Violet Hold ────────────────────────────────────────────────────────────────────────────────
@weapon
def skullbow(w):  # Amanitar Skullbow: a great beast's skull for a prow, rib arms
    p = xbow(w, 'bark', 'bonedark', 'bone', wood_edge='bonedark', cols=[C('bonedark'), C('boneold')], half=0.48, sweep=0.16); y = p[0][1]; w.ball((0, y + 0.06, 0.07), (0.11, 0.17, 0.09), 'boneold', sides=9, rings=6, top=C('bone')); w.ball((0, y - 0.12, 0.05), (0.075, 0.12, 0.055), 'boneold', sides=8, top=C('bone')); [w.ball((0.075 * s, y + 0.0, 0.1), 0.03, 'soot', sides=6) for s in (1, -1)]; [w.spike((x, y - q, 0.02), (x, -0.2, -1), 0.08, 0.018, 'bone', 'cloth') for x in (-0.055, 0.055) for q in (0.08, 0.14, 0.2)]
@weapon
def tharonja_aegis(w):  # Tharon'ja's Aegis: a long black shell of a shield ribbed in gold, a teal eye at its brow
    o = both([(0, 0.56), (0.18, 0.52), (0.34, 0.36), (0.32, 0.02), (0.36, -0.2), (0.22, -0.44), (0, -0.6)]); on = face(w, o, 'dark', 'black', rim_w=0.08, depth=0.16, rim_edge='gold'); [spine_(w, on, x, 0.2 - abs(x) * 0.4, x * 0.5, -0.5 + abs(x) * 0.5, 0.03, 'dark', 'gold') for x in (-0.27, -0.16, -0.05, 0.05, 0.16, 0.27)]; w.band(0.32, 0.11, 0.05, 'palegold', sides=14, axis='y', y=on(0, 0.32) - 0.02, fat=1.15); w.ball((0, on(0, 0.32) - 0.03, 0.32), (0.09, 0.04, 0.09), 'g_teal', sides=10, top=C('g_blue')); [w.gem((0.2 * s, on(0.2, 0.3) - 0.03, 0.3), 0.03, 'g_teal', 'gold', back=False) for s in (1, -1)]
@weapon
def mojo_crusher(w):  # Mojo Masked Crusher: a black pole crowned with a thick burst of blue ice shards
    axe_haft(w, 'dark', 0.98, a='soot', b='leatherdark', metal='grey'); H = 1.06; w.ball((0, 0, H), 0.12, 'navy', sides=8, top=C('blue'))
    for off, z, u, L in ((0.0, -0.06, -0.1, 0.26), (0.4, 0.0, 0.5, 0.32), (0.0, 0.05, 1.2, 0.34)): around(6, lambda a, b, k: w.crystal((a * 0.07, b * 0.07, H + z), (a, b, u), L, 0.075, (0x3a6ac0, 'c'), 'g_blue', sides=5), off)
    w.crystal((0, 0, H + 0.06), (0, 0, 1), 0.36, 0.08, (0x3a6ac0, 'c'), 'g_blue', sides=5)
@weapon
def stone_gavel(w):  # Summoner's Stone Gavel: a great block of grey crystal-stone in a bronze collar
    w.haft(-0.24, 0.6, 0.038, 'bronze'); one(w, 'leather', 'leatherdark', 'bronze'); H = 0.8; w.box((0.1, 0, H), (0.18, 0.15, 0.15), 'stone', 'palestone', bev=0.45); w.box((-0.1, 0, H), (0.07, 0.12, 0.12), 'bronze', 'gold', bev=0.4); w.box((-0.2, 0, H), (0.05, 0.08, 0.08), 'stone', 'palestone', bev=0.5); [w.box((-0.03, 0, H + q), (0.05, 0.165, 0.03), 'bronze', 'gold') for q in (-0.13, 0.13)]; w.band(0.6, 0.055, 0.09, 'bronze')
@weapon
def lich_blade(w):  # Cursed Lich Blade: a pale blue sword bent sharp back on itself like a broken wing
    P(w, [(-0.045, 0.12, 1), (-0.06, 0.5), (-0.1, 0.84), (-0.02, 1.0), (0.12, 1.1), (0.36, 1.34, 1), (0.3, 1.04), (0.16, 0.86), (0.09, 0.66), (0.07, 0.4), (0.06, 0.12, 1)], 3, t=0.03, inset=0.045, col=(0x9ac0dc, 'm'), edge='white', inner='steel', inner_w=0.014); vein(w, [(0, 0.16), (-0.01, 0.5)], 'g_blue', 0.032, 0.014); hilt(w, 0.07, 0.17, 'gold', 'palegold', 0.09); one(w, 'navy', 'soot', 'gold')
@weapon
def jailers_baton(w):  # Jailer's Baton: bright brass knots at both ends of a dark pole, a warm light in each
    twin_staff(w, 'bark', 'brass', 'g_yellow', 'g_white')
@weapon
def corroded_pike(w):  # Saliva Corroded Pike: a verdigris double hook about a slim spear, gold thorns
    axe_haft(w, 'bronze', 1.06, a='leatherdark', b='moss', metal='oldgold', low=-0.9); H = 1.12; w.blade([(H - 0.04, .04), (H + 0.16, .07), (H + 0.68, 0)], 'moss', 'palegold', t=0.034); two(lambda s, f: (P(w, f([(0.03, H + 0.1, 1), (0.16, H + 0.12), (0.26, H + 0.3, 1), (0.36, H + 0.06), (0.26, H - 0.2), (0.1, H - 0.36, 1), (0.17, H - 0.14), (0.12, H - 0.02), (0.03, H, 1)]), 3, t=0.034, inset=0.036, col='green', edge='gold'), w.horn([(0.02 * s, 0, H - 0.12), (0.12 * s, 0, H - 0.2), (0.14 * s, 0, H - 0.34)], 0.028, 'gold', 'palegold'))); w.gem((0, -0.045, H + 0.04), 0.036, 'gemgreen', 'gold')
@weapon
def riot_shield(w):  # Riot Shield: a tall slab of bound planks and iron straps, squared off
    o = [(-0.32, 0.58), (0.32, 0.58), (0.34, 0), (0.3, -0.58), (-0.3, -0.58), (-0.34, 0)]; on = face(w, o, 'grey', 'wood', rim_w=0.08, depth=0.08, rim_edge='steel'); [lay(w, [(x + 0.055, 0.5), (x + 0.055, -0.5), (x - 0.055, -0.5), (x - 0.055, 0.5)], on, C('wood') * k, 'woodlight', t=0.025, inset=0.012) for x, k in ((-0.2, 1.0), (-0.07, 0.8), (0.07, 1.05), (0.2, 0.85))]; [lay(w, [(0.32, z + 0.05), (0.32, z - 0.05), (-0.32, z - 0.05), (-0.32, z + 0.05)], on, 'grey', 'steel', t=0.05, inset=0.02) for z in (0.34, -0.34)]; lay(w, both([(0, 0.2), (0.16, 0.1), (0.14, -0.1), (0, -0.2)]), on, 'blued', 'steel', t=0.07, inset=0.04); [w.ball((x, on(x, z) - 0.05, z), 0.022, 'steel', sides=6) for x in (-0.24, 0, 0.24) for z in (0.34, -0.34)]
@weapon
def the_key(w):  # The Key: an axe like an old jailer's key, a bitted green-grey blade with a square hole
    axe_haft(w, 'dark', 0.84, low=-0.26, a='leatherdark', b='soot', metal='grey', r=0.036); H = 0.66; two(lambda s, f: P(w, f([(0.03, H + 0.12, 1), (0.14, H + 0.12, 1), (0.14, H + 0.24, 1), (0.3, H + 0.3, 1), (0.36, H + 0.04), (0.3, H - 0.24, 1), (0.14, H - 0.2, 1), (0.14, H - 0.08, 1), (0.03, H - 0.08, 1)]) if s > 0 else f([(0.03, H + 0.12, 1), (0.1, H + 0.2, 1), (0.2, H + 0.18, 1), (0.22, H - 0.12, 1), (0.1, H - 0.14, 1), (0.03, H - 0.08, 1)]), 1, t=0.044, inset=0.04, col=(0x6a8a78, 'm'), edge='palestone', cut=lambda x, z: x > 0.24)); lit(w, [(0.13, H + 0.07, 1), (0.21, H + 0.07, 1), (0.21, H - 0.03, 1), (0.13, H - 0.03, 1)], 'soot', 0.044, 'g_teal'); ring_(w, -0.36, 0.07, 0.022, 'grey', n=12)

# ── Gundrak, the Halls of Stone, the Halls of Lightning, the Oculus ──────────────────────────────────────────────────
@weapon
def wildstaff(w):  # Witch Doctor's Wildstaff: dark green iron knots, a white-green light at each end
    twin_staff(w, 'moss', 'dark', 'g_green', 'g_white', 1.6)
@weapon
def sseratus_wand(w):  # Wand of Sseratus: a horned white beast's skull on a red rod, a crest of violet quills
    rod(w, 'red', 'crimson', 'leather', 'rust', 0.42); w.ball((-0.03, 0, 0.54), (0.1, 0.08, 0.085), 'bone', sides=9, rings=6, top=C('white')); w.ball((-0.15, 0, 0.5), (0.09, 0.055, 0.045), 'bone', sides=7); [w.ball((-0.06, 0.07 * s, 0.56), 0.022, 'g_blue', sides=6) for s in (1, -1)]; [w.horn([(-0.17, 0.04 * s, 0.48), (-0.26, 0.05 * s, 0.5), (-0.28, 0.05 * s, 0.6)], 0.018, 'bone', 'cloth') for s in (1, -1)]; [w.feather((0.0 + 0.02 * k, 0, 0.6 - 0.02 * k), (-0.3 + 0.35 * k, 0, 1), 0.27, 0.05, 'violet', 'g_violet') for k in range(5)]; [w.feather((0.02 * s, 0, 0.34), (0.5 * s, 0, -1), 0.2, 0.034, 'red', 'copper') for s in (1, -1)]
@weapon
def drakkari_bow(w):  # Drakkari Hunting Bow: stepped blocks of grey-gold stone, notched like a temple stair
    p = limb(0.95, 0.38, 0.06); bow(w, p, [0.05, 0.054, 0.05, 0.05, 0.044, 0.044, 0.036, 0.034, 0.02], ['stone', 'oldgold'], squash=0.8, string='ice'); [w.box((p[i][0] * s, p[i][1] - 0.03, 0), (0.06, 0.06, 0.05), c, e, bev=0.2, rot=(0, 0, r * s)) for s in (1, -1) for i, c, e, r in ((2, 'stone', 'palestone', -0.1), (4, 'oldgold', 'palegold', 0.4), (6, 'stone', 'palestone', 0.7))]; [w.spike((p[i][0] * s, p[i][1] - 0.08, 0), (0.6 * s, -1, 0), 0.13, 0.034, 'oldgold', 'palegold') for s in (1, -1) for i in (4, 6)]; w.gem((0, -0.02, 0.05), 0.03, 'g_blue', 'gold', back=False); grip(w, 0.045, 'tealdark', 'soot')
@weapon
def fleshshaper(w):  # The Fleshshaper: a whole tusk, bronze-bound and tufted at the root, brown at the point
    q = smooth([(0, 0.06), (-0.03, 0.26), (0.02, 0.5), (0.16, 0.72), (0.28, 0.82)], 3); w.tube([(x, 0, z) for x, z in q], [0.075 * (1 - (i / (len(q) - 1)) ** 1.5) + 0.004 for i in range(len(q))], [C('bone') if i < len(q) * 0.66 else C('copper') for i in range(len(q))], sides=8); [w.band(z, 0.085, 0.03, 'gold', sides=9, at=(x, 0)) for z, x in ((0.08, 0), (0.2, -0.02))]; w.box((-0.01, 0, 0.14), (0.08, 0.075, 0.03), 'tealdark', 'teal', bev=0.4); [w.feather((0.05 * s, 0, 0.04), (s, 0, -0.5), 0.13, 0.034, 'fur', 'tan') for s in (1, -1)]; shank(w, 'leather', 'leatherdark', 'bronze')
@weapon
def hammer_grief(w):  # Hammer of Grief: a violet square block, a gold many-pointed star bursting from its face
    axe_haft(w, 'violetsteel', 0.98, a='violet', b='soot', metal='copper'); H = 1.16; w.box((-0.06, 0, H), (0.17, 0.17, 0.17), 'purple', 'violetsteel', bev=0.25); w.box((-0.26, 0, H), (0.05, 0.12, 0.12), 'purple', 'violetsteel', bev=0.4); w.ball((0.16, 0, H), (0.07, 0.13, 0.13), 'gold', sides=8, top=C('palegold')); [w.spike((0.15, 0.08 * math.cos(a), H + 0.08 * math.sin(a)), (0.35, math.cos(a), math.sin(a)), 0.2, 0.05, 'gold', 'palegold', sides=4) for a in [k * math.pi / 4 for k in range(8)]]; w.spike((0.2, 0, H), (1, 0, 0), 0.17, 0.07, 'gold', 'palegold', sides=4)
@weapon
def measuring_rod(w):  # Ancient Measuring Rod: a hollow brass tube, ringed, wider at its open end
    w.tube([(0, 0, -0.26), (0, 0, -0.1), (0, 0, 0.3), (0, 0, 0.62), (0, 0, 0.76)], [0.04, 0.042, 0.05, 0.072, 0.09], 'bronze', sides=12); [w.band(z, r, h, c, sides=12) for z, r, h, c in ((-0.24, 0.05, 0.04, 'copper'), (0.14, 0.056, 0.04, 'stonelight'), (0.3, 0.062, 0.05, 'copper'), (0.46, 0.07, 0.04, 'stonelight'), (0.6, 0.082, 0.05, 'copper'), (0.76, 0.1, 0.05, 'orange'))]; w.ball((0, 0, 0.785), (0.07, 0.07, 0.008), 'soot', sides=12); w.wrap(-0.18, 0.08, 0.05, 'leather', 'leatherdark', turns=5)
@weapon
def colossal_cleaver(w):  # Colossal Skull-Clad Cleaver: two vast plain half-moons on a stout lashed pole, a skull between
    axe_haft(w, 'wood', 1.24, a='red', b='leather', metal='grey', r=0.046); H = 1.02; [crescent(w, 0.05, H, 0.46, 'steel', 'white', reach=0.5, s=s, neck=0.13) for s in (1, -1)]; w.skull((0, -0.09, H + 0.02), 0.11, 'bone', 'soot'); w.wrap(H - 0.36, H - 0.18, 0.055, 'red', 'crimson', turns=4); w.spike((0, 0, 1.24), (0, 0, 1), 0.2, 0.05, 'grey', 'white')
@weapon
def lightning_staff(w):  # Lightning Giant Staff: near-black iron knots at both ends, blue lightning in each
    twin_staff(w, 'navy', 'blued', 'g_blue', 'g_white', 1.2)
@weapon
def belgaristrasz(w):  # Lifeblade of Belgaristrasz: the same hooked knife in red-gold, carved, on a crimson grip
    orc_shiv(w, 'copper', 'palegold', 'crimson', 'g_fire')
@weapon
def interrogator(w):  # The Interrogator: a dark iron cleaver of a sword with a flared, square-cut end
    P(w, [(-0.07, 0.12, 1), (-0.075, 0.86), (-0.13, 1.06), (-0.2, 1.18, 1), (0.02, 1.13), (0.24, 1.2, 1), (0.16, 1.04), (0.09, 0.86), (0.08, 0.12, 1)], 3, t=0.036, inset=0.035, col='dark', edge='steel', inner='black', inner_w=0.016); P(w, both([(0, 0.02, 1), (0.1, 0.03, 1), (0.2, 0.1, 1), (0.14, 0.18, 1), (0.05, 0.16), (0, 0.32, 1)]), 1, t=0.05, inset=0.022, col='violetsteel', edge='grey'); runes(w, (0.44, 0.58, 0.72), 'grey', y=0.04, s=0.03); one(w, 'leatherdark', 'soot', 'violetsteel')
@weapon
def cloud_waraxe(w):  # Cloudstrider's Waraxe: a tall flat fan of dark bronze panels, gold-ribbed, three lobes below
    axe_haft(w, 'bronze', 0.86, low=-0.26, a='leatherdark', b='soot', metal='oldgold', r=0.036); H = 0.66; P(w, [(0.03, H + 0.14, 1), (0.14, H + 0.2), (0.22, H + 0.38, 1), (0.38, H + 0.26, 1), (0.38, H - 0.26, 1), (0.22, H - 0.38, 1), (0.14, H - 0.2), (0.03, H - 0.12, 1)], 1, t=0.04, inset=0.04, col='dark', edge='palegold', cut=lambda x, z: x > 0.3); [lit(w, [(0.08, H + a, 1), (0.31, H + b, 1), (0.31, H + b - 0.024, 1), (0.08, H + a - 0.024, 1)], 'gold', 0.038, 'palegold') for a, b in ((0.1, 0.22), (0.012, 0.012), (-0.08, -0.2))]; [w.ball((-0.1, 0, H + z), (0.07, 0.034, 0.055), 'oldgold', sides=8, top=C('palegold')) for z in (0.11, 0, -0.11)]
@weapon
def leekas_shield(w):  # Leeka's Shield: a black round shell of long ribs under a gold brow, blue between
    o = both([(0, 0.5), (0.26, 0.44), (0.42, 0.24), (0.42, -0.06), (0.28, -0.36), (0, -0.54)]); on = face(w, o, 'dark', 'tealdark', rim_w=0.07, depth=0.16, rim_edge='grey'); [spine_(w, on, x, 0.24, x * 0.35, -0.46, 0.03, 'dark', 'steel') for x in (-0.36, -0.24, -0.12, 0, 0.12, 0.24, 0.36)]; P(w, both([(0, 0.46, 1), (0.16, 0.52), (0.4, 0.36, 1), (0.4, 0.12, 1), (0.24, 0.22), (0.1, 0.06, 1), (0, 0.16, 1)]), 2, t=0.05, inset=0.03, col='gold', edge='palegold', y=-0.17); [w.gem((0.2 * s, -0.215, 0.32), 0.034, 'g_blue', None, back=False) for s in (1, -1)]
@weapon
def dreadlords_blade(w):  # Dreadlord's Blade: a skull for a hilt between two great curving horns, a moss-gold blade, violet thorns
    P(w, [(-0.06, 0.24, 1), (-0.09, 0.9), (-0.14, 1.3), (0.02, 1.86, 1), (0.13, 1.4), (0.1, 0.9), (0.08, 0.24, 1)], 4, t=0.036, inset=0.045, col='moss', edge='palegold', inner='tealdark', inner_w=0.014); [w.horn([(0.04 * s, 0, 0.12), (0.24 * s, 0, 0.16), (0.3 * s, 0, 0.42), (0.14 * s, 0, 0.66)], 0.05, 'moss', 'gold', n=5) for s in (1, -1)]; [w.spike((0.27 * s, 0, z), (s, 0, 0.3), 0.12, 0.03, 'purple', 'g_violet') for s in (1, -1) for z in (0.24, 0.42)]; w.skull((0, -0.05, 0.17), 0.12, 'boneold', 'g_violet'); long(w, 'violet', 'soot', 'boneold')

# ── Utgarde Pinnacle, the Culling of Stratholme, the Trial, the Forge, the Pit, the Halls ────────────────────────────
@weapon
def lordaeron_crest(w):  # Royal Crest of Lordaeron: a tall orange-gold frame of eight sides, a black field, a long plain boss
    o = both([(0, 0.6), (0.2, 0.52), (0.34, 0.36), (0.32, 0), (0.34, -0.36), (0.2, -0.52), (0, -0.6)]); on = face(w, o, 'copper', 'black', rim_w=0.13, depth=0.1, rim_edge='orange'); lay(w, both([(0, 0.4), (0.1, 0.32), (0.13, 0.1), (0.08, -0.26), (0, -0.4)]), on, 'copper', 'gold', t=0.06, inset=0.03, inner='boneold'); [w.spike((0.31 * s, -0.03, z), (s, 0, z * 1.4), 0.12, 0.034, 'copper', 'orange') for s in (1, -1) for z in (0.4, 0.02, -0.4)]; [lay(w, [(0.24 * s, 0.24), (0.27 * s, 0), (0.24 * s, -0.24), (0.19 * s, 0)][::s], on, 'copper', 'orange', t=0.035, inset=0.02) for s in (1, -1)]
@weapon
def trophy_bow(w):  # Trophy Gatherer: dark teal wood, a long-jawed beast's skull at the grip, trophies hung on it
    p = limb(0.95, 0.38, 0.1); bow(w, p, [0.05, 0.05, 0.046, 0.042, 0.038, 0.034, 0.03, 0.022, 0.012], ['wood', 'bark'], string='tan'); w.ball((0, -0.06, 0.02), (0.075, 0.1, 0.07), 'boneold', sides=8, top=C('bone')); w.ball((0, -0.17, 0.0), (0.045, 0.1, 0.035), 'boneold', sides=7, top=C('bone')); [w.horn([(0.05 * s, -0.03, 0.05), (0.14 * s, 0.0, 0.1), (0.16 * s, -0.08, 0.15)], 0.024, 'bonedark', 'bone') for s in (1, -1)]; [w.feather((p[i][0] * s, p[i][1], 0), (0.1 * s, -1, 0), 0.18, 0.036, c, 'gold') for s in (1, -1) for i, c in ((3, 'red'), (5, 'teal'))]
@weapon
def spectral_kris(w):  # Spectral Kris: silver-violet in waves, a round boss at its root, a curled wire grip
    w.blade([(0.16, .05), (0.32, .06), (0.5, .042), (0.68, .046), (0.98, 0)], 'violetsteel', 'white', core='ice', t=0.03, bend=lambda z: 0.035 * math.sin(z * 12)); [w.horn([(0.03 * s, 0, 0.12), (0.15 * s, 0, 0.18), (0.12 * s, 0, 0.36)], 0.036, 'violetsteel', 'white') for s in (1, -1)]; w.band(0.1, 0.06, 0.07, 'steel', sides=12, axis='y'); [w.ball((0, 0.04 * s, 0.1), (0.045, 0.02, 0.045), 'violetsteel', sides=8, top=C('white')) for s in (1, -1)]; shank(w, 'violetsteel', 'navy', 'steel')
@weapon
def peacekeeper(w):  # Peacekeeper Blade: a white saw-edged blade with a violet back plate and teal pins
    P(w, [(-0.07, 0.14, 1), (-0.09, 0.9), (-0.02, 1.32, 1)] + [q for k in range(6) for q in ((0.1, 1.14 - 0.17 * k, 1), (0.15, 1.08 - 0.17 * k, 1))] + [(0.08, 0.14, 1)], 1, t=0.03, inset=0.03, col='steel', edge='white'); P(w, [(-0.1, 0.3, 1), (-0.13, 0.8), (-0.09, 1.06, 1), (-0.03, 0.8), (-0.03, 0.3, 1)], 2, t=0.042, inset=0.025, col='purple', edge='gold'); lit(w, [(0.0, 0.18, 1), (0.02, 0.5, 1), (0.05, 0.5, 1), (0.04, 0.18, 1)], 'g_teal', 0.03); w.box((0, 0, 0.09), (0.13, 0.055, 0.05), 'purple', 'gold', bev=0.4); one(w, 'red', 'crimson', 'violetsteel')
@weapon
def battlestar(w):  # Aledar's Battlestar: a bronze hammer-head like a coiled shell, a bolted round face, green inlay
    w.haft(-0.24, 0.8, 0.036, 'moss'); one(w, 'leather', 'leatherdark', 'bronze'); H = 0.82; w.ball((-0.03, 0, H + 0.02), (0.18, 0.13, 0.17), 'bronze', sides=10, rings=7, top=C('gold')); w.band(H - 0.03, 0.11, 0.1, 'gold', sides=10, at=(0.18, 0), axis='x'); w.band(H - 0.03, 0.09, 0.05, 'palegold', sides=10, at=(0.25, 0), axis='x'); P(w, [(-0.24, H - 0.04, 1), (-0.2, H + 0.18), (0.0, H + 0.27), (0.13, H + 0.2, 1), (0.0, H + 0.19), (-0.12, H + 0.13), (-0.15, H - 0.02, 1)], 3, t=0.06, inset=0.016, col='bone', edge='cloth'); vein(w, [(-0.1, H - 0.06), (-0.04, H + 0.06), (0.03, H - 0.04), (0.07, H + 0.08)], 'moss', 0.13, 0.014)
@weapon
def marrowstrike(w):  # Marrowstrike: a long hooked blade of violet and bone, barbed along the back, a hook at the foot
    axe_haft(w, 'dark', 1.06, a='violet', b='soot', metal='bone', low=-0.9)
    P(w, [(-0.05, 0.9, 1), (-0.24, 0.94, 1), (-0.12, 1.1), (-0.26, 1.26, 1), (-0.08, 1.32), (0.04, 1.58), (0.3, 1.86, 1), (0.26, 1.5), (0.17, 1.2), (0.2, 1.0, 1), (0.05, 0.9, 1)], 3, t=0.036, inset=0.05, col='purple', edge='bone', inner='violetsteel', inner_w=0.018); w.horn([(0, 0, 0.92), (0.14, 0, 0.88), (0.2, 0, 0.76)], 0.036, 'bonedark', 'bone'); w.horn([(0, 0, -0.9), (0.03, 0, -1.02), (0.16, 0, -1.1)], 0.05, 'purple', 'bone')
@weapon
def mouldering_tower(w):  # Tower of the Mouldering Corpse: a blue-black staff, an open oval of iron with a flame standing through it
    shaft(w, 'blued', 1.0, (-0.24, 0.34, 0.7), 'dark', 'navy', 'soot', foot=None); H = 1.24; two(lambda s, f: P(w, f([(0.012, H - 0.28, 1), (0.13, H - 0.18), (0.18, H + 0.02), (0.1, H + 0.26), (0.05, H + 0.24, 1), (0.1, H + 0.02), (0.07, H - 0.12), (0.012, H - 0.18, 1)]), 3, t=0.05, inset=0.024, col='dark', edge='orange')); w.crystal((0, 0, H - 0.12), (0, 0, 1), 0.56, 0.05, 'g_fire', 'g_yellow'); w.spike((0, 0, -0.84), (0, 0, -1), 0.3, 0.06, 'g_fire', 'g_yellow'); [w.horn([(0.04 * s, 0, -0.8), (0.12 * s, 0, -0.88), (0.08 * s, 0, -1.02)], 0.034, 'dark', 'rust') for s in (1, -1)]
@weapon
def heartshiver(w):  # Heartshiver: a straight ivory and blue-striped blade, a carved orange-gold hilt with a face in it
    w.blade([(0.16, .06), (0.6, .058), (0.8, .055), (0.96, 0)], 'bone', 'white', core='blue', t=0.032, core_w=0.4); [w.box((0, 0, z), (0.075, 0.04, 0.016), 'gold', 'palegold') for z in (0.3, 0.62)]; w.box((0, 0, 0.1), (0.11, 0.055, 0.075), 'orange', 'gold', bev=0.4); w.skull((0, -0.045, 0.1), 0.055, 'palegold', 'soot'); [w.horn([(0.09 * s, 0, 0.1), (0.17 * s, 0, 0.12), (0.18 * s, 0, 0.2)], 0.026, 'orange', 'gold') for s in (1, -1)]; shank(w, 'blue', 'navy', 'orange')
@weapon
def seethe(w):  # Seethe: a long saw of dark blue steel, a round toothed end with a blue light in it
    P(w, both([(0, 0.12, 1), (0.08, 0.12, 1)] + [q for k in range(5) for q in ((0.055, 0.24 + 0.15 * k, 1), (0.11, 0.31 + 0.15 * k, 1))] + [(0.05, 1.0, 1), (0, 1.0, 1)]), 1, t=0.034, inset=0.026, col='navy', edge=(0x5a8ad8, 'm')); H = 1.12; w.band(H, 0.12, 0.06, 'navy', sides=14, axis='y'); burst(w, (0, 0, H), 10, 0.13, 0.1, 0.034, 'navy', 'g_blue'); [w.ball((0, 0.034 * s, H), (0.075, 0.02, 0.075), 'g_blue', sides=10, top=C('g_white')) for s in (1, -1)]; [orb(w, z, 0.026, 'g_blue', 'g_white', 0, y) for z in (0.4, 0.7) for y in (-0.036, 0.036)]; hilt(w, 0.07, 0.19, 'navy', 'g_blue', 0.09); one(w, 'crimson', 'soot', 'blued')
@weapon
def lucky_sun(w):  # Lucky Old Sun: a teal glass globe in a gold band with its name on, a dark handle
    w.haft(-0.24, 0.64, 0.036, 'dark'); one(w, 'leatherdark', 'soot', 'gold'); w.ball((0, 0, 0.84), 0.2, (0x3ab8b0, 'c'), sides=14, rings=9, top=C('g_teal')); w.band(0.78, 0.17, 0.09, 'oldgold', sides=16, fat=1.22); [w.box((0.21 * math.cos(a), 0.21 * math.sin(a), 0.78), (0.012, 0.018, 0.024), 'g_teal', 'g_white', rot=(0, 0, a)) for a in [q + (k - 2) * 0.24 for q in (-math.pi / 2, math.pi / 2) for k in range(5)]]; w.band(0.65, 0.07, 0.08, 'oldgold', sides=12)
@weapon
def frigid_protector(w):  # Protector of Frigid Souls: a square of rusty iron with a horned beast's skull over crossed bones
    o = [(-0.38, 0.46), (0.38, 0.46), (0.34, 0), (0.38, -0.46), (0, -0.54), (-0.38, -0.46), (-0.34, 0)]; on = face(w, o, 'rust', 'dark', rim_w=0.1, depth=0.1, rim_edge='copper'); [lay(w, [(0.3 * s + 0.05, 0.36), (-0.24 * s + 0.05, -0.38), (-0.24 * s - 0.05, -0.36), (0.3 * s - 0.05, 0.38)], on, 'moss', 'boneold', t=0.045, inset=0.025, lift=0.01 * (s > 0)) for s in (1, -1)]; w.skull((0, on(0, 0.06) - 0.07, 0.06), 0.17, 'boneold', 'g_fire'); [w.horn([(0.12 * s, on(0.1, 0.1) - 0.07, 0.15), (0.27 * s, on(0.2, 0.2) - 0.08, 0.17), (0.3 * s, on(0.2, 0.2) - 0.07, 0.34)], 0.04, 'bonedark', 'bone') for s in (1, -1)]
def star_staff(w, wood, metal, m_edge, hot): # (two staves share it in WoW: a spiked wheel about a white star, a fork at the foot)
    shaft(w, wood, 1.0, (-0.24, 0.34, 0.62, 0.86), metal, 'navy', 'soot', foot=None); H = 1.22; ring_(w, H, 0.15, 0.028, metal, n=16); burst(w, (0, 0, H), 8, 0.15, 0.13, 0.034, metal, m_edge, off=0.39); orb(w, H, 0.09, hot, 'g_white'); [w.gem((0.15 * math.cos(a), -0.03, H + 0.15 * math.sin(a)), 0.02, hot, None) for a in (0.0, 1.57, 3.14, 4.71)]; [w.horn([(0.02 * s, 0, -0.84), (0.09 * s, 0, -0.92), (0.05 * s, 0, -1.06)], 0.03, metal, m_edge) for s in (1, -1)]
@weapon
def gargoyle_femur(w):  # Engraved Gargoyle Femur: a dark bone pole under a spiked wheel, a white star in it
    star_staff(w, 'bonedark', 'dark', 'ice', 'g_blue')
@weapon
def rimefang_claw(w):  # Rimefang's Claw: scrolled gold filigree about a segmented blade of amber light
    [w.box((0, 0, z), (0.05 - 0.004 * k, 0.03, 0.075), 'copper', 'gold', bev=0.5) for k, z in enumerate((0.24, 0.42, 0.6, 0.78, 0.96))]; [orb(w, z, 0.034, 'g_fire', 'g_yellow', 0, y, 1.5) for z in (0.24, 0.42, 0.6, 0.78) for y in (-0.03, 0.03)]; w.spike((0, 0, 1.0), (0, 0, 1), 0.34, 0.055, 'palestone', 'white', sides=4); [P(w, (lambda o: o if s > 0 else turn(o))([(0.045, z, 1), (0.13, z + 0.08, 1), (0.05, z + 0.13, 1)]), 1, t=0.024, inset=0.014, col='gold', edge='palegold') for s in (1, -1) for z in (0.26, 0.44, 0.62, 0.8)]
    [w.tube([(0.03 * s, 0, 0.08), (0.14 * s, 0, 0.0), (0.21 * s, 0, 0.1), (0.14 * s, 0, 0.19), (0.09 * s, 0, 0.11)], [0.03, 0.026, 0.022, 0.018, 0.012], 'gold', sides=6) for s in (1, -1)]; one(w, 'leather', 'leatherdark', 'gold')
@weapon
def surgeons_needle(w):  # Surgeon's Needle: a slim jointed white blade between ribs of gold and violet
    w.blade([(0.14, .04), (0.5, .036), (0.7, .046), (0.98, 0)], 'white', 'white', core='palestone', t=0.028); [P(w, both([(0, z, 1), (0.035, z + 0.01), (0.12 - 0.02 * k, z + 0.1, 1), (0.04, z + 0.1), (0, z + 0.15, 1)]), 1, t=0.036, inset=0.018, col='copper', edge='gold') for k, z in enumerate((0.12, 0.27, 0.42))]; [w.gem((0, -0.04, z), 0.02, 'g_violet', None) for z in (0.19, 0.34, 0.49)]; [w.horn([(0.03 * s, 0, 0.08), (0.15 * s, 0, 0.1), (0.13 * s, 0, 0.24)], 0.03, 'purple', 'gold') for s in (1, -1)]; shank(w, 'violet', 'soot', 'copper'); w.spike((0, 0, -0.25), (0, 0, -1), 0.08, 0.03, 'purple', 'gold')
@weapon
def citadel_door(w):  # Splintered Door of the Citadel: a blue-grey skull-faced slab, great horns and spikes of ice on it
    o = both([(0, 0.5), (0.3, 0.52), (0.4, 0.3), (0.36, -0.1), (0.24, -0.44), (0, -0.56)]); on = face(w, o, 'blued', 'stonedark', rim_w=0.1, depth=0.12, rim_edge='ice'); w.skull((0, on(0, 0) - 0.07, 0.0), 0.2, 'ice', 'g_blue'); [w.spike((x, -0.08, z), (x * 1.6, -0.7, z * 1.6), 0.3, 0.055, 'steel', 'white') for x, z in ((0.28, 0.3), (-0.28, 0.3), (0.26, -0.18), (-0.26, -0.18))]; w.spike((0, -0.1, 0.36), (0, -0.7, 0.8), 0.3, 0.055, 'steel', 'white')
@weapon
def orca_harpoon(w):  # Orca-Hunter's Harpoon: a brass whaling harpoon, geared and barbed, a crook at the foot
    axe_haft(w, 'bronze', 1.1, a='leatherdark', b='moss', metal='brass', low=-0.86); H = 1.08; [w.band(z, r, 0.1, 'brass' if k % 2 else 'moss', sides=8) for k, (z, r) in enumerate(((H - 0.2, .06), (H - 0.08, .085), (H + 0.04, .06), (H + 0.16, .08)))]; w.haft(H, H + 0.4, 0.028, 'grey'); P(w, both([(0, H + 0.34, 1), (0.14, H + 0.24, 1), (0.08, H + 0.5), (0, H + 0.74, 1)]), 2, t=0.036, inset=0.03, col='moss', edge='palegold'); [w.spike((0.06 * s, 0, H + 0.12), (s, 0, -0.7), 0.22, 0.036, 'brass', 'palegold') for s in (1, -1)]; w.tube([(0, 0, -0.86), (0, 0, -0.94), (0.06, 0, -1.0), (0.12, 0, -0.94), (0.09, 0, -0.88)], [0.03, 0.028, 0.024, 0.02, 0.01], 'brass', sides=6)
@weapon
def falrics_chopper(w):  # Falric's Wrist-Chopper: a scrolled bronze axe with a skull for its eye, blue at the seams
    axe_haft(w, 'bark', 0.82, low=-0.26, a='leather', b='leatherdark', metal='bronze', r=0.036); H = 0.66; P(w, [(0.03, H + 0.12, 1), (0.16, H + 0.16), (0.14, H + 0.32, 1), (0.34, H + 0.24, 1), (0.31, H + 0.1), (0.4, H, 1), (0.31, H - 0.1), (0.34, H - 0.26, 1), (0.14, H - 0.3, 1), (0.16, H - 0.14), (0.03, H - 0.1, 1)], 2, t=0.044, inset=0.045, col='copper', edge='g_blue', inner='bark', inner_w=0.014); [w.skull((0.15, y, H), 0.085, 'boneold', 'g_blue') for y in (-0.05,)]; w.horn([(-0.03, 0, H + 0.06), (-0.17, 0, H + 0.1), (-0.2, 0, H + 0.25)], 0.05, 'copper', 'g_blue'); w.horn([(-0.03, 0, H - 0.06), (-0.14, 0, H - 0.1), (-0.17, 0, H - 0.22)], 0.04, 'copper', 'g_blue')
@weapon
def soulsplinter(w):  # Soulsplinter: writhing violet-grey roots knotted about a pink soul
    rod(w, 'violetsteel', 'violet', 'purple', 'purple', 0.3); orb(w, 0.54, 0.1, 'g_pink', 'g_white'); [w.tube([(0.03 * math.cos(a), 0.03 * math.sin(a), 0.28)] + [((0.1 + 0.04 * (k % 2)) * math.cos(a + 0.5 * k), (0.1 + 0.04 * (k % 2)) * math.sin(a + 0.5 * k), 0.34 + 0.09 * k) for k in range(5)] + [(0.06 * math.cos(a + 2.6), 0.06 * math.sin(a + 2.6), 0.84)], [0.034, 0.036, 0.034, 0.03, 0.026, 0.02, 0.006], [C('violetsteel'), C('purple')] * 4, sides=6) for a in (0.2, 1.8, 3.3, 4.9)]
@weapon
def staff_restraint(w):  # Staff of Restraint: teal metal, a spiked wheel about a white star, a point at the foot
    star_staff(w, 'teal', 'tealdark', 'g_teal', 'g_teal')

# ── The Eye of Eternity, Ulduar ──────────────────────────────────────────────────────────────────
@weapon
def eternity_barricade(w):  # Barricade of Eternity: a red-gold wheel of a shield quartered by broad bars, a pink light at the hub
    on = face(w, arc(0, 0, 0.46, 0, 345, 24), 'copper', 'redmetal', rim_w=0.14, depth=0.07, rim_edge='gold')
    for k in range(4): a = math.radians(45 + 90 * k); c, s = math.cos(a), math.sin(a); P(w, [(c * r - s * q, s * r + c * q, 1) for r, q in ((0.1, 0.05), (0.1, -0.05), (0.42, -0.08), (0.56, 0), (0.42, 0.08))], 1, t=0.035, inset=0.03, col='gold', edge='palegold', y=-0.1)
    w.band(0, 0.14, 0.05, 'copper', sides=14, axis='y', y=-0.13); w.ball((0, -0.15, 0), (0.12, 0.05, 0.12), 'g_pink', sides=12, top=C('g_white')); [w.gem((0.34 * math.cos(k * math.pi / 2), -0.08, 0.34 * math.sin(k * math.pi / 2)), 0.034, 'g_pink', 'gold', back=False) for k in range(4)]
@weapon
def nexus_greatstaff(w):  # Greatstaff of the Nexus: black branching horns like a dragon's head about a blue light
    shaft(w, 'navy', 1.0, (-0.24, 0.34, 0.66, 0.9), 'dark', 'blued', 'soot', foot='spike'); orb(w, 1.2, 0.09, 'g_blue', 'g_white'); w.horn([(0, 0, 0.98), (0.2, 0, 1.02), (0.36, 0, 1.18), (0.56, 0, 1.2)], 0.06, 'dark', 'blued', n=5); w.horn([(0, 0, 0.98), (-0.17, 0, 1.06), (-0.2, 0, 1.28), (-0.06, 0, 1.5)], 0.055, 'dark', 'blued', n=5); w.horn([(-0.2, 0, 1.24), (-0.34, 0, 1.3), (-0.4, 0, 1.44)], 0.036, 'dark', 'g_blue'); w.horn([(0.2, 0, 1.03), (0.24, 0, 1.24), (0.16, 0, 1.44)], 0.045, 'dark', 'g_blue'); w.horn([(0.3, 0, 1.12), (0.34, 0, 0.98), (0.44, 0, 0.92)], 0.034, 'dark', 'blued')
@weapon
def hailstorm(w):  # Hailstorm: a black sword frozen over, ice jutting off both its edges
    w.blade([(0.1, .075), (0.7, .07), (1.1, .06), (1.36, 0)], 'dark', 'ice', core='blued', t=0.036); [w.crystal((0.06 * s, 0, z), (s, 0, 0.9), L, 0.036, (0x6ac0e0, 'c'), 'g_white', sides=4) for s in (1, -1) for z, L in ((0.18, 0.2), (0.32, 0.16), (0.46, 0.2), (0.62, 0.15), (0.78, 0.18), (0.94, 0.14), (1.08, 0.13))]; hilt(w, 0.08, 0.22, 'dark', 'steel', -0.1, 0.045); w.gem((0, -0.045, 0.08), 0.034, 'g_blue', 'steel'); one(w, 'soot', 'leatherdark', 'dark')
@weapon
def ice_spire(w):  # Ice Spire Scepter: a steel-blue mace head split by a blue-white spire of ice
    w.haft(-0.24, 0.58, 0.036, 'blued'); one(w, 'navy', 'soot', 'steel'); H = 0.72; around(4, lambda c, s, k: w.horn([(c * 0.03, s * 0.03, H - 0.14), (c * 0.2, s * 0.2, H - 0.06), (c * 0.18, s * 0.18, H + 0.16)], 0.06, 'steel', 'white')); w.crystal((0, 0, H - 0.04), (0, 0, 1), 0.52, 0.09, 'g_blue', 'g_white', sides=6); around(4, lambda c, s, k: w.crystal((c * 0.05, s * 0.05, H), (c, s, 1.5), 0.26, 0.05, 'g_blue', 'g_white', sides=5), 0.0); w.band(H - 0.16, 0.06, 0.08, 'steel')
@weapon
def firesoul(w):  # Firesoul: a pale broad leaf split by teal light, lit stones at its shoulders, red cloth below
    P(w, both([(0, 0.14, 1), (0.08, 0.16, 1), (0.15, 0.36, 1), (0.1, 0.6), (0.08, 0.95), (0, 1.34, 1)]), 3, t=0.034, inset=0.045, col='palestone', edge='white', inner='tan', inner_w=0.014); lit(w, both([(0, 0.2, 1), (0.025, 0.4), (0.02, 0.8), (0, 1.12, 1)]), 'g_teal', 0.034); [orb(w, 0.12, 0.05, 'g_teal', 'g_white', x) for x in (0.12, -0.12)]; w.box((0, 0, 0.09), (0.1, 0.05, 0.045), 'copper', 'gold', bev=0.5); one(w, 'red', 'crimson', 'copper')
@weapon
def ironsoul(w):  # Ironsoul: a green bronze maul like an anvil with hooked horns, amber rings on the pole
    axe_haft(w, 'bronze', 0.98, a='leather', b='leatherdark', metal='moss'); H = 1.14; two(lambda s, f: P(w, f([(0.0, H - 0.17, 1), (0.16, H - 0.12), (0.34, H - 0.26, 1), (0.37, H), (0.3, H + 0.26, 1), (0.22, H + 0.1), (0.1, H + 0.12), (0.0, H + 0.2, 1)]), 3, t=0.09, inset=0.05, col='moss', edge=(0xa0b088, 'm'))); w.box((0, 0, H), (0.1, 0.13, 0.15), 'bronze', 'gold', bev=0.4); [orb(w, H, 0.045, 'g_fire', 'g_yellow', y=0.13 * s) for s in (1, -1)]; w.spike((0, 0, H + 0.14), (0, 0, 1), 0.2, 0.06, 'moss', 'palegold'); [w.band(z, 0.06, 0.05, 'orange') for z in (0.7, 0.84)]
@weapon
def ivy_sprig(w):  # Petrified Ivy Sprig: a stone vine on a red handle, loops of white-green light round a green star
    rod(w, 'red', 'crimson', 'oldgold', 'stonedark', 0.34); w.crystal((0, 0, 0.44), (0, 0, 1), 0.24, 0.08, 'g_green', 'g_white', sides=6); [w.tube([(R * math.cos(q), R * math.sin(q) * math.cos(t) - 0.0, 0.56 + R * math.sin(q) * math.sin(t)) for q in [k * math.tau / 14 for k in range(15)]], 0.012, 'g_green', sides=5) for R, t in ((0.17, 0.5), (0.18, 1.57), (0.16, 2.6))]; [w.feather((0, 0, 0.32), (s, 0, 0.7), 0.17, 0.045, 'stone', 'green') for s in (1, -1)]
@weapon
def relentless_edge(w):  # Relentless Edge: a great grey spade of a blade, bronze arches inlaid in it, teal light on its lip
    axe_haft(w, 'dark', 1.0, a='leatherdark', b='soot', metal='bronze', low=-0.9); P(w, both([(0, 0.92, 1), (0.1, 0.94, 1), (0.22, 1.1), (0.2, 1.4), (0, 1.86, 1)]), 3, t=0.036, inset=0.06, col='grey', edge='steel'); P(w, both([(0, 0.88, 1), (0.08, 0.92), (0.13, 1.1), (0.09, 1.34), (0, 1.46, 1)]), 3, t=0.05, inset=0.028, col='bronze', edge='palegold', inner='dark', inner_w=0.016); vein(w, [(0.07, 1.16), (0.1, 1.36), (0.0, 1.66)], 'g_teal', 0.03, 0.01); vein(w, [(-0.07, 1.16), (-0.1, 1.36), (0.0, 1.66)], 'g_teal', 0.03, 0.01); w.gem((0, -0.055, 1.14), 0.045, 'g_teal', 'gold'); w.band(0.9, 0.06, 0.08, 'bronze')
def titan_ring(w, wood, metal, m_edge, stud, orb_, hot): # (two staves share it in WoW: an open ring set with stones about an orb, a tassel, a smaller orb below)
    shaft(w, wood, 0.98, (-0.24, 0.34, 0.6, 0.8), metal, 'leather', 'leatherdark', foot=None); H = 1.2; ring_(w, H, 0.21, 0.04, metal, a0=-70, a1=230, n=16); orb(w, H, 0.1, orb_, hot); [w.gem((0.21 * math.cos(a), -0.045, H + 0.21 * math.sin(a)), 0.034, stud, m_edge) for a in [math.radians(-50 + 52 * k) for k in range(6)]]; w.horn([(0.1, 0, H + 0.18), (0.26, 0, H + 0.26), (0.36, 0, H + 0.16)], 0.036, metal, m_edge); w.feather((0.24, 0, H - 0.1), (0.1, 0, -1), 0.26, 0.036, 'red', 'crimson'); orb(w, -0.9, 0.07, orb_, hot); w.horn([(0, 0, -0.8), (0.12, 0, -0.86), (0.1, 0, -1.0)], 0.03, metal, m_edge)
@weapon
def intensity(w):  # Intensity: a bronze ring of blue stones about a blue orb
    titan_ring(w, 'wood', 'bronze', 'gold', 'g_blue', 'g_blue', 'g_white')
@weapon
def worldcarver(w):  # Worldcarver: a bat-winged axe of dark steel and gold, blue lightning round it
    axe_haft(w, 'dark', 1.22, a='navy', b='soot', metal='gold'); H = 1.04; two(lambda s, f: P(w, f([(0.03, H + 0.12, 1), (0.14, H + 0.12), (0.18, H + 0.42, 1), (0.38, H + 0.34), (0.54, H + 0.1), (0.52, H - 0.32, 1), (0.4, H - 0.16), (0.3, H - 0.4, 1), (0.2, H - 0.16), (0.03, H - 0.12, 1)]), 2, t=0.04, inset=0.05, col='grey', edge='ice', inner='bark', inner_w=0.016, cut=lambda x, z: abs(x) > 0.4)); w.box((0, 0, H), (0.09, 0.08, 0.17), 'oldgold', 'palegold', bev=0.5); [w.gem((0, -0.085, H), 0.045, 'g_blue', 'gold')]; w.spike((0, 0, H + 0.14), (0, 0, 1), 0.3, 0.05, 'gold', 'g_blue'); [vein(w, [(0.14 * s, H + 0.06), (0.24 * s, H + 0.16), (0.3 * s, H + 0.06), (0.42 * s, H + 0.16)], 'g_blue', 0.042, 0.01) for s in (1, -1)]
@weapon
def razorscale_talon(w):  # Razorscale Talon: a broad golden blade like a folded leaf, a wide plain cross
    P(w, both([(0, 0.12, 1), (0.1, 0.14, 1), (0.13, 0.5), (0.18, 0.86, 1), (0, 1.3, 1)]), 2, t=0.04, inset=0.08, col='gold', edge='palegold', inner='oldgold', inner_w=0.016); w.guard(0.08, 0.24, 'gold', h=0.045, sweep=-0.05, tip='palegold'); w.gem((0, -0.045, 0.08), 0.034, 'g_yellow', 'palegold'); one(w, 'copper', 'leatherdark', 'gold')
@weapon
def golem_sticker(w):  # Golem-Shard Sticker: a slim steel spearpoint with an ember in its iron neck
    P(w, [(-0.03, 0.22, 1), (-0.085, 0.4, 1), (-0.05, 0.62), (0.03, 0.98, 1), (0.08, 0.6), (0.07, 0.36), (0.04, 0.22, 1)], 3, t=0.032, inset=0.04, col='steel', edge='white', inner='grey', inner_w=0.014); w.box((0, 0, 0.16), (0.055, 0.045, 0.09), 'bark', 'copper', bev=0.4); [orb(w, 0.12, 0.034, 'g_fire', 'g_red', y=0.04 * s) for s in (1, -1)]; vein(w, [(0.0, 0.18), (0.02, 0.24), (0, 0.3)], 'g_teal', 0.046, 0.012); shank(w, 'moss', 'leatherdark', 'dark')
def titan_disc(w, a0, a1, field, rim, m_edge, hot, n=7, twin=False): # (titans' shields: a broken ring of bronze, lit rivets, a lit boss)
    on = face(w, arc(0, 0, 0.36, 0, 340, 17), rim, field, rim_w=0.08, depth=0.07, rim_edge=m_edge); R = [(a0, a1)] if not twin else [(a0, a1), (a0 + 180, a1 + 180)]
    for b0, b1 in R: w.plate(arc(0, 0, 0.52, b0, b1, 16) + arc(0, 0, 0.32, b1, b0, 12), t=0.04, inset=0.03, col=rim, edge=m_edge, inner='bark', inner_w=0.018, y=-0.07); [w.ball((0.42 * math.cos(q), -0.115, 0.42 * math.sin(q)), 0.03, hot, sides=7) for q in [math.radians(b0 + (b1 - b0) * (k + 0.5) / n) for k in range(n)]]
    w.band(0, 0.13, 0.05, m_edge, sides=14, axis='y', y=-0.1); w.ball((0, -0.12, 0), (0.12, 0.05, 0.12), hot, sides=12, top=C('g_white'))
@weapon
def spellshield(w):  # Pulsing Spellshield: two broken halves of a dark bronze ring, teal rivets, a green light at the middle
    titan_disc(w, -65, 65, 'dark', 'bronze', 'gold', 'g_teal', 4, True)
@weapon
def twisted_visage(w):  # Twisted Visage: a red-brown ring set with red stones, a red orb in blue mist
    titan_ring(w, 'moss', 'copper', 'gold', 'gemred', 'g_red', 'g_blue')
@weapon
def nightblade(w):  # Rune-Etched Nightblade: gold, square-shouldered, a line of light down its middle, a stone-grey hilt
    P(w, both([(0, 0.16, 1), (0.11, 0.18, 1), (0.13, 0.7), (0.15, 0.96, 1), (0, 1.32, 1)]), 2, t=0.036, inset=0.05, col='gold', edge='palegold', inner='oldgold', inner_w=0.022); lit(w, both([(0, 0.2, 1), (0.02, 0.3), (0.018, 0.9), (0, 1.12, 1)]), 'g_yellow', 0.036); w.ball((0, 0, 0.1), (0.13, 0.06, 0.075), 'bonedark', sides=8, top=C('boneold')); [w.spike((0.1 * s, 0, 0.1), (s, 0, 0.8), 0.13, 0.036, 'bonedark', 'boneold') for s in (1, -1)]; one(w, 'leather', 'leatherdark', 'bonedark')
@weapon
def stormtip(w):  # Stormtip: violet-blue steel, a stone caught in the middle where the blade narrows, lightning on it
    P(w, both([(0, 0.08, 1), (0.05, 0.1, 1), (0.08, 0.3, 1), (0.035, 0.4), (0.035, 0.52), (0.09, 0.62, 1), (0, 0.98, 1)]), 2, t=0.034, inset=0.03, col='blued', edge='ice', inner='violetsteel', inner_w=0.012); w.gem((0, -0.04, 0.46), 0.05, 'g_violet', 'steel'); [w.horn([(0.03 * s, 0, 0.36), (0.12 * s, 0, 0.46), (0.05 * s, 0, 0.58)], 0.022, 'copper', 'gold') for s in (1, -1)]; hilt(w, 0.07, 0.15, 'violetsteel', 'g_blue', 0.08); shank(w, 'copper', 'leatherdark', 'violetsteel')
def claw_staff(w, wood, claw, tip, orb_, foot, lean=0.0): # (four staves share it in WoW: three hooked wooden claws open about a coloured orb in blue mist, a lamp at the foot)
    shaft(w, wood, 0.96, (-0.24, 0.34, 0.62, 0.86), 'bronze', 'leather', 'leatherdark', foot=None); H = 1.2; orb(w, H, 0.085, orb_, 'g_white'); [w.spike((0, 0, H + 0.05), (x, 0, 1), 0.3, 0.05, 'g_blue', 'g_white') for x in (0.0, 0.4)]; [w.horn([(0.03 * s, 0, 0.94), ((0.22 + lean) * s, 0, 1.0), ((0.26 + lean) * s, 0, 1.24), (0.12 * s, 0, 1.44)], 0.055, claw, tip, n=5) for s in (1, -1)]; [w.horn([(0, 0.03 * s, 0.94), (0, 0.17 * s, 1.02), (0, 0.19 * s, 1.22)], 0.045, claw, tip) for s in (1, -1)]; [w.horn([(0.1 * s, 0, 0.96), (0.26 * s, 0, 0.88), (0.36 * s, 0, 0.94)], 0.032, claw, tip) for s in (1, -1)]
    w.band(-0.82, 0.07, 0.08, 'bronze'); orb(w, -0.9, 0.055, foot, 'g_white')
@weapon
def rapture(w):  # Rapture: green-brown claws, a red orb
    claw_staff(w, 'moss', 'bark', 'gold', 'g_red', 'g_green')
@weapon
def algalon_bulwark(w):  # Bulwark of Algalon: a face of bronze in starlight, coils of blue flame for hair
    o = both([(0, 0.54), (0.2, 0.5), (0.36, 0.3), (0.36, -0.04), (0.24, -0.38), (0, -0.56)]); on = face(w, o, 'blued', 'navy', rim_w=0.08, depth=0.1, rim_edge='g_blue'); w.ball((0, -0.1, -0.04), (0.2, 0.1, 0.3), (0xb88a6a, 'c'), sides=12, rings=9, top=C((0xe0b490, 'c'))); [w.gem((0.08 * s, -0.19, 0.03), 0.03, 'g_blue', None, back=False) for s in (1, -1)]; w.spike((0, -0.18, 0.06), (0, -0.25, -1), 0.14, 0.03, (0xd0a080, 'c'), (0xe0b490, 'c')); w.box((0, -0.185, -0.17), (0.06, 0.012, 0.01), 'bark', 'bark'); [w.box((0.08 * s, -0.185, 0.085), (0.05, 0.015, 0.014), 'bark', 'copper', rot=(0, 0.25 * s, 0)) for s in (1, -1)]
    [w.tube([(0.2 * s, -0.1, 0.3), (0.32 * s, -0.09, 0.16), (0.3 * s, -0.09, -0.04), (0.2 * s, -0.12, 0.0), (0.22 * s, -0.13, 0.08)], [0.05, 0.055, 0.05, 0.035, 0.015], 'g_blue', sides=6) for s in (1, -1)]; [w.spike((x, -0.06, 0.42), (x * 1.2, 0, 1), 0.24, 0.05, 'g_blue', 'g_white') for x in (-0.24, -0.1, 0.04, 0.18)]
@weapon
def constellus(w):  # Constellus: a titan's maul in little, stepped bronze about a barrel of teal light
    w.haft(-0.24, 0.62, 0.036, 'bronze'); one(w, 'leather', 'leatherdark', 'gold'); H = 0.82; w.band(H, 0.12, 0.34, 'g_teal', sides=10, axis='x', fat=1.02); [w.band(H, r, 0.07, c, sides=8, at=(x, 0), axis='x', fat=1.15) for x, r, c in ((-0.2, .13, 'bronze'), (-0.12, .155, 'oldgold'), (0.12, .155, 'oldgold'), (0.2, .13, 'bronze'))]; w.box((0, 0, H), (0.07, 0.07, 0.19), 'moss', 'gold', bev=0.3); [w.box((0, 0.15 * s, H), (0.05, 0.02, 0.05), 'g_teal', 'g_white') for s in (1, -1)]
@weapon
def dreambinder(w):  # Dreambinder: darker claws, a blue orb in blue mist
    claw_staff(w, 'bark', 'dark', 'copper', 'g_blue', 'g_teal', 0.03)
@weapon
def withering_dreams(w):  # Spire of Withering Dreams: red-brown claws, a green orb
    claw_staff(w, 'bark', 'copper', 'orange', 'g_green', 'g_green')
@weapon
def sirens_cry(w):  # Siren's Cry: squared bronze plates like a stone mask, teal eyes on stalks at both ends
    p = limb(0.95, 0.34, 0.1); bow(w, p, [0.045, 0.05, 0.048, 0.044, 0.04, 0.034, 0.03, 0.024, 0.016], ['bronze', 'bark'], string='g_teal'); w.box((0, -0.06, 0), (0.09, 0.09, 0.05), 'bronze', 'gold', bev=0.5); w.gem((0, -0.06, 0.055), 0.05, 'g_teal', 'gold', back=False)
    for s in (1, -1): [w.box((p[i][0] * s, p[i][1] - 0.01, 0), (0.05, 0.055, 0.045), 'oldgold', 'palegold', bev=0.5, rot=(0, 0, 0.3 * s)) for i in (3, 6)]; w.ball((p[8][0] * s, p[8][1], 0), 0.05, 'bronze', sides=8, top=C('gold')); w.ball((p[8][0] * s, p[8][1], 0.03), 0.034, 'g_teal', sides=7); [w.spike((p[i][0] * s, p[i][1] - 0.04, 0), (0.3 * s, -1, 0), 0.12, 0.028, 'tealdark', 'g_teal') for i in (3, 6)]
def titan_mace(w, col, edge, rim, stone, hot): # (two maces share it in WoW: a squared plate of titan's bronze with horned corners, toothed rings about a green stone, teal light at its edges)
    w.haft(-0.24, 0.62, 0.036, 'dark'); one(w, 'purple', 'soot', 'bronze'); H = 0.84; P(w, both([(0, H - 0.2, 1), (0.13, H - 0.22, 1), (0.24, H - 0.15, 1), (0.2, H), (0.27, H + 0.2, 1), (0.13, H + 0.19), (0, H + 0.24, 1)]), 2, t=0.1, inset=0.04, col=col, edge=edge)
    for s in (1, -1): w.band(H, 0.12, 0.035, rim, sides=14, axis='y', y=0.11 * s, fat=1.12); [w.box((0.15 * math.cos(a), 0.11 * s, H + 0.15 * math.sin(a)), (0.018, 0.02, 0.012), 'bark', 'copper', rot=(0, -a, 0)) for a in [k * math.pi / 6 for k in range(12)]]; w.ball((0, 0.125 * s, H), (0.07, 0.035, 0.07), stone, sides=10, top=C(hot)); [w.ball((x, 0.1 * s, H + z), 0.02, 'g_teal', sides=6) for x, z in ((0.17, -0.12), (-0.17, -0.12))]
    [w.crystal((0.2 * s, 0, H + z), (s, 0, z * 2), 0.11, 0.03, 'g_teal', 'g_white') for s in (1, -1) for z in (-0.08, 0.1)]; w.band(0.62, 0.05, 0.08, rim)
@weapon
def stonerender(w):  # Stonerender: the titans' squared mace in dark, coppery bronze, a paler light
    titan_mace(w, 'bark', 'copper', 'bronze', 'tealdark', 'g_teal')
@weapon
def lifebinder(w):  # The Lifebinder: pale brown claws, an orange orb
    claw_staff(w, 'wood', 'leather', 'palegold', 'g_fire', 'g_green')
def sun_staff(w, wood, orb_, hot, foot): # (two staves share it in WoW: a toothed golden sun round an orb)
    shaft(w, wood, 0.98, (-0.24, 0.34, 0.62, 0.84), 'gold', 'leather', 'leatherdark', foot=None); H = 1.22; ring_(w, H, 0.17, 0.045, 'gold', n=16); [w.spike((0.2 * math.cos(a), 0, H + 0.2 * math.sin(a)), (math.cos(a), 0, math.sin(a)), 0.2 if k % 2 == 0 else 0.1, 0.05, 'oldgold', 'palegold', sides=4) for k, a in [(k, math.pi / 2 + k * math.pi / 4) for k in range(8)]]; orb(w, H, 0.12, orb_, hot); w.band(-0.84, 0.07, 0.08, 'gold'); orb(w, -0.92, 0.055, foot, 'g_white')
@weapon
def unraveling(w):  # Unraveling Reach: a golden toothed sun about a blazing blue orb
    sun_staff(w, 'blued', 'g_blue', 'g_white', 'g_blue')
@weapon
def vulmir(w):  # Vulmir, the Northern Tempest: a blue-grey hammer banded like a column, a red light in its socket
    w.haft(-0.24, 0.8, 0.036, 'blued'); one(w, 'navy', 'soot', 'steel'); H = 0.82; [w.band(H, r, h, c, sides=10, at=(x, 0), axis='x', fat=1.12) for x, r, h, c in ((0, .1, .3, 'blued'), (-0.13, .13, .05, 'steel'), (-0.2, .1, .08, 'blued'), (0.13, .13, .05, 'steel'), (0.21, .16, .1, 'blued'), (0.28, .13, .05, 'steel'))]; w.box((0, 0, H), (0.07, 0.11, 0.13), 'steel', 'ice', bev=0.4); [orb(w, H, 0.055, 'g_red', 'g_fire', y=0.11 * s) for s in (1, -1)]; [w.spike((-0.24, 0, H), (-1, 0, 0), 0.13, 0.055, 'steel', 'ice')]; w.crystal((0, 0, H + 0.12), (0, 0, 1), 0.14, 0.04, 'g_blue', 'g_white')
@weapon
def northern_barrier(w):  # Northern Barrier: a riveted dark ring, frost creeping out of the stone inside it
    titan_disc(w, 0, 345, 'stonedark', 'bronze', 'steel', 'g_blue', 12); [w.crystal((0.1 * math.cos(a), -0.1, 0.1 * math.sin(a)), (math.cos(a), -0.4, math.sin(a)), 0.2, 0.034, 'g_blue', 'g_white', sides=4) for a in (0.3, 1.2, 2.3, 3.5, 4.4, 5.5)]
@weapon
def endless_winter(w):  # Staff of Endless Winter: the golden sun again on green bronze, a rust-red orb
    sun_staff(w, 'moss', 'g_fire', 'g_white', 'g_green')
@weapon
def shadowbite(w):  # Shadowbite: a ragged dark blade, frayed along one edge, a red carved stone at its root
    P(w, [(-0.05, 0.1, 1), (-0.12, 0.24, 1), (-0.07, 0.28), (-0.13, 0.42, 1), (-0.07, 0.46), (-0.12, 0.6, 1), (-0.05, 0.64), (-0.08, 0.78, 1), (0.06, 0.96, 1), (0.1, 0.6), (0.08, 0.1, 1)], 1, t=0.032, inset=0.04, col='bonedark', edge='boneold', inner='bark', inner_w=0.014); w.box((0, 0, 0.09), (0.085, 0.055, 0.075), 'redmetal', 'red', bev=0.3); w.gem((0, -0.06, 0.09), 0.04, 'g_red', 'redmetal'); shank(w, 'crimson', 'soot', 'redmetal')
@weapon
def lotrafen(w):  # Lotrafen, Spear of the Damned: a brown spear, a bronze-inlaid leaf of a blade, a knob at the foot
    axe_haft(w, 'bark', 1.04, a='leather', b='leatherdark', metal='gold', low=-0.9); w.band(1.0, 0.06, 0.1, 'bronze'); P(w, both([(0, 1.02, 1), (0.08, 1.04, 1), (0.13, 1.2), (0.1, 1.44), (0, 1.86, 1)]), 3, t=0.036, inset=0.045, col='copper', edge='palestone'); P(w, both([(0, 0.98, 1), (0.06, 1.02), (0.07, 1.16), (0, 1.42, 1)]), 2, t=0.05, inset=0.024, col='bronze', edge='gold'); [w.spike((0.06 * s, 0, 1.02), (s, 0, -0.4), 0.13, 0.03, 'bronze', 'gold') for s in (1, -1)]
@weapon
def lost_souls(w):  # Scepter of Lost Souls: a gold skull-knob with three jointed arms, beams of light between their ends
    rod(w, 'dark', 'soot', 'gold', 'brass', 0.36); w.ball((0, 0, 0.5), (0.1, 0.1, 0.11), 'gold', sides=9, top=C('palegold')); [w.gem((0, -0.09, 0.5), 0.04, 'g_yellow', 'gold')]; T = [(0.2, 0, 0.66), (-0.2, 0, 0.66), (0.0, 0, 0.84)]; [w.tube([(0, 0, 0.5), (x * 0.7, 0, 0.44 + (z - 0.5) * 0.6), (x, 0, z)], [0.03, 0.03, 0.022], 'brass', sides=6) for x, _, z in T]; [orb(w, z, 0.034, 'g_yellow', 'g_white', x) for x, _, z in T]; [w.tube([T[a], T[b]], 0.009, 'g_yellow', sides=4) for a, b in ((0, 1), (1, 2), (2, 0))]
@weapon
def abaddon(w):  # Abaddon: gold, waisted like a key, its long square head lit, a blue stone low on the blade
    P(w, both([(0, 0.16, 1), (0.1, 0.18, 1), (0.12, 0.34, 1), (0.06, 0.44), (0.065, 1.0), (0.17, 1.24, 1), (0.16, 1.5, 1), (0, 1.84, 1)]), 2, t=0.04, inset=0.045, col='gold', edge='palegold', inner='copper', inner_w=0.018); lit(w, both([(0, 1.18, 1), (0.05, 1.34), (0, 1.64, 1)]), 'g_yellow', 0.04); w.gem((0, -0.045, 0.28), 0.05, 'blue', 'palegold'); w.guard(0.1, 0.24, 'gold', h=0.045, tip='ice', sweep=0.06); long(w, 'navy', 'soot', 'gold')
@weapon
def deliverance(w):  # Deliverance: a slab of carved bronze stone, teal runes and light at its corners
    p = xbow(w, 'bronze', 'bark', 'gold', wood_edge='oldgold', cols=['bronze', 'bark'], half=0.5, sweep=0.1, thick=0.06); w.box((0, -0.45, 0.04), (0.13, 0.15, 0.06), 'bronze', 'gold', bev=0.3); w.gem((0, -0.45, 0.105), 0.06, 'g_teal', 'gold', back=False); [(w.box((p[4][0] * s, p[4][1], 0), (0.06, 0.07, 0.05), 'bark', 'oldgold', bev=0.3), w.ball((p[4][0] * s, p[4][1], 0.05), 0.034, 'g_teal', sides=7)) for s in (1, -1)]; [w.spike((0.24 * s, p[2][1], 0), (0.2 * s, -1, 0), 0.15, 0.034, 'oldgold', 'palegold') for s in (1, -1)]
@weapon
def devotion(w):  # Devotion: a steel-feathered eagle's head bent over at the top, blue at the beak
    shaft(w, 'bark', 0.98, (-0.24, 0.34, 0.62, 0.8), 'copper', 'red', 'crimson', foot=None); q = [(0, 0.94), (-0.03, 1.12), (0.02, 1.3), (0.14, 1.38), (0.26, 1.34)]; w.tube([(x, 0, z) for x, z in q], [0.045, 0.065, 0.075, 0.07, 0.05], ['blued', 'steel'], sides=8); [w.feather((x, 0, z), (-0.8, 0, u), 0.2, 0.04, 'blued', 'ice') for (x, z), u in zip(q[:4], (0.2, 0.5, 0.9, 1.6))]; w.horn([(0.28, 0, 1.35), (0.4, 0, 1.32), (0.42, 0, 1.2)], 0.05, 'steel', 'g_blue'); [w.ball((0.2, 0.06 * s, 1.39), 0.022, 'g_blue', sides=6) for s in (1, -1)]; w.crystal((0, 0, -0.84), (0, 0, -1), 0.22, 0.05, 'steel', 'g_blue')
@weapon
def earthshaper(w):  # Earthshaper: a red-brown block with ring-cut faces, a yellow light at the centre, black prongs over it
    axe_haft(w, 'dark', 0.98, a='leather', b='soot', metal='gold'); H = 1.16; [(w.band(H, 0.17, 0.12, (0x7a4a3a, 'm'), sides=12, at=(0.17 * s, 0), axis='x', fat=1.1), w.band(H, 0.1, 0.05, 'copper', sides=12, at=(0.26 * s, 0), axis='x', fat=1.15), w.ball((0.28 * s, 0, H), (0.02, 0.06, 0.06), 'soot', sides=8)) for s in (1, -1)]; w.box((0, 0, H), (0.1, 0.12, 0.13), 'moss', 'gold', bev=0.4); [orb(w, H, 0.06, 'g_yellow', 'g_white', y=0.12 * s) for s in (1, -1)]; [w.horn([(0.05 * s, 0, H + 0.12), (0.16 * s, 0, H + 0.24), (0.06 * s, 0, H + 0.38)], 0.045, 'dark', 'g_yellow') for s in (1, -1)]
@weapon
def touch_madness(w):  # Touch of Madness: two plain grey half-moons cut with a teal line, a machine's joint between
    axe_haft(w, 'dark', 0.84, low=-0.26, a='tealdark', b='soot', metal='steel', r=0.036); H = 0.66; [crescent(w, 0.09, H, 0.32, 'grey', 'steel', reach=0.3, s=s, neck=0.12) for s in (1, -1)]; [vein(w, [(0.24 * s, H + 0.2), (0.28 * s, H), (0.24 * s, H - 0.2)], 'g_teal', 0.034, 0.009) for s in (1, -1)]; w.band(H, 0.085, 0.13, 'bark', sides=10, axis='y'); [w.ball((0, 0.07 * s, H), (0.05, 0.025, 0.05), 'g_teal', sides=8) for s in (1, -1)]; [w.box((0.08 * s, 0, H), (0.04, 0.05, 0.1), 'copper', 'gold', bev=0.4) for s in (1, -1)]; [w.tube([(0, 0.05, H + 0.1), (0.1 * s, 0.05, H + 0.24), (0.04 * s, 0.05, H + 0.32)], 0.012, 'tealdark', sides=5) for s in (1, -1)]
# ── The Trial of the Crusader ────────────────────────────────────────────────────────────────────────────────────────
@weapon
def unbroken_covenant(w):  # Blade of the Unbroken Covenant: a pale blue disc with a golden hand on it, a blade of squared steel links
    [P(w, both([(0, z, 1), (0.11, z + 0.02, 1), (0.13, z + 0.16, 1), (0.07, z + 0.22, 1), (0, z + 0.2, 1)]), 1, t=0.032, inset=0.03, col='steel', edge='palegold') for z in (0.28, 0.5, 0.72)]; P(w, both([(0, 0.94, 1), (0.11, 0.96, 1), (0.1, 1.1), (0, 1.36, 1)]), 2, t=0.032, inset=0.034, col='steel', edge='white'); w.haft(0.2, 1.0, 0.024, 'blued'); w.band(0.14, 0.12, 0.07, 'ice', sides=14, axis='y', fat=1.1); [w.ball((0, 0.04 * s, 0.14), (0.1, 0.012, 0.1), 'blue', sides=12) for s in (1, -1)]; [w.box((x, y, 0.17 - abs(x + 0.005)), (0.011, 0.012, 0.045), 'gold', 'palegold') for x in (-0.045, -0.015, 0.015, 0.045) for y in (-0.055, 0.055)]; [w.box((0, y, 0.1), (0.045, 0.012, 0.03), 'gold', 'palegold') for y in (-0.055, 0.055)]; one(w, 'navy', 'blue', 'gold')
@weapon
def tears_vanquished(w):  # Hellion Glaive: a flame-shaped trident of dull gold and bone
    axe_haft(w, 'bark', 1.04, a='leather', b='leatherdark', metal='copper', low=-0.9); H = 1.06; w.blade([(H, .05), (H + 0.2, .08), (H + 0.76, 0)], 'copper', 'palegold', t=0.036); [w.horn([(0.03 * s, 0, H + 0.04), (0.22 * s, 0, H + 0.08), (0.2 * s, 0, H + 0.32), (0.34 * s, 0, H + 0.52)], 0.06, 'copper', 'bone', n=5) for s in (1, -1)]; [w.horn([(0.03 * s, 0, H), (0.15 * s, 0, H - 0.08), (0.14 * s, 0, H - 0.24)], 0.04, 'rust', 'bone') for s in (1, -1)]; w.ball((0, 0, H + 0.03), (0.08, 0.07, 0.09), 'copper', sides=8, top=C('gold')); w.gem((0, -0.07, H + 0.04), 0.034, 'g_fire', 'gold')
@weapon
def orcish_deathblade(w):  # Orcish Deathblade: a long red blade fretted with black, a bone lip down its back
    P(w, [(-0.06, 0.1, 1), (-0.08, 0.4), (-0.12, 0.62, 1), (-0.05, 0.7), (-0.02, 1.0, 1), (0.09, 0.8), (0.1, 0.44), (0.06, 0.1, 1)], 3, t=0.032, inset=0.04, col='redmetal', edge='boneold', inner='crimson', inner_w=0.014); vein(w, [(0.0, 0.2), (0.03, 0.32), (-0.03, 0.44), (0.03, 0.56), (-0.01, 0.7)], 'soot', 0.032, 0.012); w.gem((0, -0.04, 0.07), 0.034, 'g_red', 'dark'); hilt(w, 0.05, 0.13, 'dark', 'boneold', 0.07); shank(w, 'crimson', 'soot', 'dark')
@weapon
def lionhead(w):  # Lionhead Slasher: a gold lion's head breathing out a blue rune-cut blade
    axe_haft(w, 'blue', 0.86, low=-0.26, a='navy', b='soot', metal='gold', r=0.036); H = 0.68; P(w, [(0.08, H + 0.1, 1), (0.2, H + 0.14), (0.34, H + 0.34, 1), (0.38, H), (0.34, H - 0.34, 1), (0.2, H - 0.16), (0.08, H - 0.1, 1)], 3, t=0.04, inset=0.05, col='blue', edge='ice', cut=lambda x, z: x > 0.26); [w.ball((0.27 + 0.02 * (k % 2), y, H + 0.18 - 0.09 * k), 0.013, 'gold', sides=5) for k in range(5) for y in (-0.042, 0.042)]; w.ball((0.0, 0, H), (0.11, 0.11, 0.14), 'gold', sides=10, rings=7, top=C('palegold')); w.ball((0.12, 0, H - 0.03), (0.08, 0.075, 0.07), 'palegold', sides=8); [w.ball((0.1, 0.075 * s, H + 0.05), 0.017, 'g_blue', sides=6) for s in (1, -1)]; [w.horn([(-0.03, 0.04 * math.sin(a), H + 0.09 * math.cos(a)), (-0.14, 0.06 * math.sin(a), H + 0.17 * math.cos(a)), (-0.23, 0.05 * math.sin(a), H + 0.15 * math.cos(a) - 0.04)], 0.04, 'gold', 'oldgold') for a in (0, 0.9, 1.9, 2.9, 4.0, 5.2)]
@weapon
def deathshead_bow(w):  # Death's Head Crossbow: brown iron, a skull with ember eyes, claws at the ends of its arms
    p = xbow(w, 'bark', 'bonedark', 'copper', wood_edge='leather', cols=['dark', 'bonedark'], half=0.5, sweep=0.2); y = p[0][1]; w.skull((0, y - 0.02, 0.1), 0.13, 'boneold', 'g_fire', rot=(-0.9, 0, 0)); [w.horn([(p[4][0] * s, p[4][1], 0), ((p[4][0] + 0.09) * s, p[4][1] - 0.1, 0), ((p[4][0] + 0.02) * s, p[4][1] - 0.2, 0)], 0.034, 'bonedark', 'copper') for s in (1, -1)]; [w.ball((0.2 * s, p[2][1], 0.04), 0.03, 'g_fire', sides=6) for s in (1, -1)]
@weapon
def justicebringer(w):  # Justicebringer: blue steel half-moons rimmed in light, a gold-sheathed neck, a burst of gold above
    axe_haft(w, 'blue', 1.2, a='navy', b='soot', metal='gold'); H = 1.02; [crescent(w, 0.07, H, 0.42, 'blued', 'g_white', reach=0.46, s=s, neck=0.1, inner='blue') for s in (1, -1)]; w.box((0, 0, H), (0.09, 0.08, 0.2), 'gold', 'palegold', bev=0.4); [w.box((0.1 * s, 0, H), (0.05, 0.055, 0.09), 'gold', 'palegold', bev=0.4) for s in (1, -1)]; [w.feather((0, 0, H + 0.16), (x, 0, 1), 0.36, 0.05, 'gold', 'g_yellow') for x in (-0.5, 0, 0.5)]; w.gem((0, -0.085, H), 0.045, 'g_blue', 'palegold')
@weapon
def bastion_purity(w):  # Bastion of Purity: a tall gold-orange shield of blue-studded scrolls, points left and right
    o = both([(0, 0.56), (0.18, 0.5), (0.3, 0.3), (0.28, 0.12), (0.46, 0.0), (0.28, -0.14), (0.26, -0.4), (0, -0.6)]); on = face(w, o, 'copper', 'blue', rim_w=0.1, depth=0.1, rim_edge='gold'); P(w, both([(0, 0.44, 1), (0.13, 0.34), (0.16, 0.0), (0.12, -0.32), (0, -0.46, 1)]), 2, t=0.03, inset=0.03, col='orange', edge='gold', inner='copper', inner_w=0.016, y=-0.12); [w.gem((0, -0.155, z), r, 'gemblue', 'palegold', back=False) for z, r in ((0.24, .036), (0, .06), (-0.24, .036))]; [w.gem((x * s, on(x, z) - 0.02, z), 0.026, 'gemblue', 'gold', back=False) for s in (1, -1) for x, z in ((0.2, 0.3), (0.33, 0.0), (0.2, -0.3))]; w.band(0, 0.1, 0.025, 'palegold', sides=14, axis='y', y=-0.155, fat=1.12)
@weapon
def icefall(w):  # Icefall Blade: a gold-hafted wing of a guard, violet stones, a blade of blue and gold
    P(w, [(-0.06, 0.1, 1), (-0.07, 0.5), (0.02, 0.94, 1), (0.1, 0.62), (0.08, 0.1, 1)], 3, t=0.032, inset=0.045, col='steel', edge='palegold', inner='blue', inner_w=0.018); P(w, both([(0, 0.02, 1), (0.08, 0.02), (0.17, 0.16), (0.14, 0.36, 1), (0.08, 0.2), (0, 0.26, 1)]), 2, t=0.045, inset=0.026, col='gold', edge='palegold'); [w.gem((x, -0.05, z), 0.02, 'gemblue' if x else 'g_violet', None) for x, z in ((-0.1, 0.16), (0, 0.13), (0.1, 0.16))]; shank(w, 'blue', 'navy', 'gold')
@weapon
def reckoning(w):  # Reckoning: a blade of two broad golden bars, a sun-face between them, pale light around it
    two(lambda s, f: P(w, f([(0.02, 0.4, 1), (0.02, 1.56, 1), (0.14, 1.74, 1), (0.16, 0.5, 1), (0.1, 0.36, 1)]), 1, t=0.034, inset=0.026, col='tan', edge='palegold')); [w.box((0, 0, z), (0.15, 0.04, 0.012), 'gold', 'palegold') for z in (0.6, 0.8, 1.0, 1.2, 1.4)]; lit(w, [(0.014, 0.4, 1), (0.014, 1.6, 1), (-0.014, 1.6, 1), (-0.014, 0.4, 1)], 'g_teal', 0.012, t=0.02); w.band(0.28, 0.13, 0.08, 'gold', sides=12, axis='y', fat=1.1); [w.ball((0, 0.045 * s, 0.28), (0.09, 0.025, 0.09), 'palegold', sides=10, top=C('gold')) for s in (1, -1)]; [w.gem((0, -0.07, 0.28), 0.034, 'g_blue', None)]; w.guard(0.1, 0.24, 'gold', tip='ice', h=0.045); long(w, 'blue', 'navy', 'gold')
@weapon
def enlightenment(w):  # Enlightenment: a ring of dark wood and iron, a lens of rose glass in it, spikes of cold steel
    shaft(w, 'bark', 0.98, (-0.24, 0.34, 0.6, 0.86), 'steel', 'blued', 'navy'); H = 1.22; ring_(w, H, 0.18, 0.055, ['bark', 'copper'] * 8 + ['bark'], n=16); [w.box((0.19 * math.cos(a), 0, H + 0.19 * math.sin(a)), (0.05, 0.07, 0.034), 'steel', 'white', bev=0.4, rot=(0, -a, 0)) for a in [k * math.pi / 3 + 0.52 for k in range(6)]]; w.band(H, 0.1, 0.06, 'steel', sides=12, axis='y'); [w.ball((0, 0.03 * s, H), (0.085, 0.034, 0.085), (0x9a5a6a, 'c'), sides=10, top=C('g_pink')) for s in (1, -1)]; [w.spike((0.2 * s, 0, H + q), (s, 0, u), 0.2, 0.045, 'steel', 'g_blue') for s in (1, -1) for q, u in ((0.12, 0.9), (-0.12, -0.5))]
@weapon
def archon_glaive(w):  # Archon Glaive: a long curved ivory and steel blade at either end of the pole, blue beads on cords
    w.haft(-0.86, 1.0, 0.034, 'bark'); w.wrap(-0.24, 0.26, 0.04, 'leather', 'leatherdark', turns=7); [w.band(z, 0.044, 0.07, 'gold') for z in (-0.82, -0.5, 0.5, 0.96)]
    for d, z, k in ((1, 0.94, 1.0), (-1, -0.8, 0.72)):
        o = [(-0.06, 0.0, 1), (-0.09, 0.26), (0.02, 0.54), (0.32, 0.78, 1), (0.23, 0.5), (0.12, 0.28), (0.07, 0.0, 1)]; o = [(x * k * d, z + q * k * d, *r) for x, q, *r in o]; P(w, o, 4, t=0.034, inset=0.045 * k, col='steel', edge='bone'); [(w.tube([(0.03, 0, z - 0.16 * d - 0.07 * j * d), (0.1, 0, z - 0.2 * d - 0.07 * j * d - 0.05)], 0.007, 'tan', sides=4), w.ball((0.1, 0, z - 0.2 * d - 0.07 * j * d - 0.07), 0.024, 'g_blue', sides=6)) for j in range(3)]
@weapon
def crusaders_glory(w):  # Crusader's Glory: a broad pale curved blade, gold knotwork and green stones along its back
    P(w, [(-0.08, 0.14, 1), (-0.11, 0.6), (-0.06, 1.0), (0.16, 1.34, 1), (0.22, 1.0), (0.18, 0.56), (0.1, 0.14, 1)], 4, t=0.032, inset=0.06, col='steel', edge='white'); P(w, [(-0.1, 0.16, 1), (-0.125, 0.6), (-0.07, 0.98, 1), (0.02, 0.8), (0.01, 0.5), (0.05, 0.16, 1)], 3, t=0.045, inset=0.024, col='tealdark', edge='gold'); [w.gem((-0.035, -0.05, z), 0.032, 'g_green', 'gold') for z in (0.28, 0.46, 0.64, 0.8)]; hilt(w, 0.08, 0.19, 'gold', 'palegold', 0.08); one(w, 'tealdark', 'soot', 'gold')
@weapon
def blackhorn_bludgeon(w):  # Blackhorn Bludgeon: a black-red lump of rock on a stick, long hot thorns all over it
    w.haft(-0.26, 0.66, 0.04, 'bark'); one(w, 'leather', 'leatherdark', 'dark'); H = 0.84; w.ball((0, 0, H), 0.17, 'crimson', sides=8, rings=6, top=C('redmetal')); G = 1.618
    for x, y, z in [(a, b * G, 0) for a in (1, -1) for b in (1, -1)] + [(0, a, b * G) for a in (1, -1) for b in (1, -1)] + [(b * G, 0, a) for a in (1, -1) for b in (1, -1)]: d = V((x, y, z)).normalized(); w.spike(tuple(d * 0.13 + V((0, 0, H))), tuple(d), 0.2, 0.045, 'dark', 'g_red')
    [orb(w, H + z, 0.04, 'g_red', 'g_fire', x, y) for x, y, z in ((0.08, -0.14, 0.05), (-0.07, -0.14, -0.06), (0.05, 0.14, -0.04), (-0.08, 0.13, 0.06))]

# ── Icecrown Citadel ─────────────────────────────────────────────────────────────────────────────────────────────────
def ice(w, at, d, L, r): w.crystal(at, d, L, r, (0x6ab4d8, 'c'), 'g_white', sides=5)
@weapon
def misery_end(w):  # Misery's End: a cut block of white light on a gold-ringed collar, a dark blue haft
    w.haft(-0.24, 0.78, 0.036, 'navy'); one(w, 'leatherdark', 'soot', 'gold'); H = 0.8; w.band(H, 0.1, 0.2, 'gold', sides=8, axis='x', at=(-0.06, 0)); [w.band(H, 0.125, 0.04, 'oldgold', sides=8, at=(x, 0), axis='x') for x in (-0.14, -0.05)]; w.band(H, 0.16, 0.16, 'steel', sides=8, at=(0.1, 0), axis='x', fat=1.12); w.band(H, 0.12, 0.08, 'g_white', sides=8, at=(0.21, 0), axis='x', fat=1.1); w.spike((-0.16, 0, H), (-1, 0, 0), 0.12, 0.08, 'gold', 'palegold', sides=6)
@weapon
def bone_splitter(w):  # Bone Warden's Splitter: a ragged fan of blued iron spikes, blue light at the root, lit along its edge
    axe_haft(w, 'blued', 0.84, low=-0.26, a='violet', b='soot', metal='steel', r=0.036); H = 0.66; P(w, [(0.03, H + 0.1, 1), (0.12, H + 0.16, 1), (0.16, H + 0.42, 1), (0.21, H + 0.2, 1), (0.36, H + 0.34, 1), (0.28, H + 0.1, 1), (0.42, H + 0.08, 1), (0.28, H - 0.05, 1), (0.4, H - 0.2, 1), (0.21, H - 0.15, 1), (0.2, H - 0.36, 1), (0.1, H - 0.14, 1), (0.03, H - 0.1, 1)], 1, t=0.044, inset=0.034, col='blued', edge='palegold'); [orb(w, H, 0.06, 'g_blue', 'g_white', 0.1, y) for y in (-0.04, 0.04)]; [w.horn([(-0.03, 0, H + 0.06 * s), (-0.16, 0, H + 0.12 * s), (-0.2, 0, H + 0.26 * s)], 0.045, 'blued', 'steel') for s in (1, -1)]
@weapon
def bryntroll(w):  # Bryntroll, the Bone Arbiter: a whole ribcage of bone for a blade, teal cold pouring through it
    axe_haft(w, 'gold', 1.24, a='tealdark', b='leatherdark', metal='oldgold'); H = 1.0; P(w, [(0.04, H + 0.22, 1), (0.3, H + 0.34), (0.44, H + 0.14), (0.44, H - 0.14), (0.3, H - 0.36), (0.04, H - 0.24, 1)], 3, t=0.014, inset=0.06, col='g_teal', edge='g_blue'); [w.horn([(0.02, y, H + z), (0.24, y * 2.4, H + z * 1.4 + 0.05), (0.52, y * 1.2, H + z * 1.7 - 0.06)], 0.045, 'bone', 'cloth', n=4) for z in (0.24, 0.12, 0.0, -0.12, -0.24) for y in (-0.02, 0.02)]; w.tube([(0, 0, H - 0.3), (-0.03, 0, H), (0, 0, H + 0.34)], [0.055, 0.075, 0.05], ['boneold', 'bone'] , sides=8); w.skull((0.0, -0.05, H + 0.38), 0.11, 'bone', 'g_teal'); [w.spike((-0.05, 0, H + z), (-1, 0, 0.3), 0.16, 0.04, 'boneold', 'bone') for z in (0.14, 0, -0.14)]
@weapon
def bonespike(w):  # Frozen Bonespike: a hooked bone claw banded in violet cloth, a clutch of blue ice at its root
    q = smooth([(0, 0.06), (-0.02, 0.3), (0.03, 0.56), (0.18, 0.74), (0.34, 0.72), (0.38, 0.58)], 3); w.tube([(x, 0, z) for x, z in q], [0.066 * (1 - i / len(q)) + 0.008 for i in range(len(q))], [C('boneold'), C('steel')] * 9, sides=7); [w.band(z, 0.074, 0.04, 'violet', sides=8, at=(x, 0)) for z, x in ((0.24, -0.017), (0.44, 0.0))]; [ice(w, (0.03 * s, 0, 0.08), (s, 0, 0.8), L, 0.04) for s, L in ((1, 0.22), (-1, 0.24))]; ice(w, (0, -0.04, 0.1), (0, -0.4, 1), 0.2, 0.036); shank(w, 'violet', 'navy', 'boneold')
@weapon
def zods_bow(w):  # Zod's Repeating Longbow: a helmed skull face with a blue-lit mouth, black iron limbs like tines
    p = limb(0.98, 0.34, 0.1); bow(w, p, [0.05, 0.054, 0.048, 0.044, 0.038, 0.034, 0.028, 0.02, 0.01], ['dark', 'grey'], string='g_blue'); w.skull((0, -0.06, 0.03), 0.13, 'grey', 'g_blue', rot=(-1.2, 0, 0)); [w.horn([(0.08 * s, -0.04, 0.03), (0.2 * s, -0.12, 0.05), (0.2 * s, -0.26, 0.03)], 0.04, 'bonedark', 'steel') for s in (1, -1)]; [w.spike((p[i][0] * s, p[i][1], 0), (0.5 * s, -1, 0), 0.17, 0.034, 'dark', 'steel') for s in (1, -1) for i in (4, 6)]
def frost_hook(w, col, edge, metal, m_edge, gem_): # (two daggers share it in WoW: a long-necked blade like a bent axe, a gilt claw at the hilt)
    P(w, [(-0.03, 0.1, 1), (-0.035, 0.42), (-0.16, 0.5, 1), (-0.1, 0.66), (0.02, 0.76), (0.12, 0.98, 1), (0.2, 0.72), (0.22, 0.56, 1), (0.07, 0.5), (0.035, 0.36), (0.035, 0.1, 1)], 3, t=0.03, inset=0.035, col=col, edge=edge); [w.horn([(0, 0, 0.06), (q * s, 0, 0.08 + u), (q * 0.7 * s, 0, 0.24 + u)], 0.032, metal, m_edge) for s in (1, -1) for q, u in ((0.15, 0.0), (0.1, 0.1))]; w.gem((0, -0.045, 0.08), 0.034, gem_, m_edge); shank(w, 'leather', 'tealdark', metal)
@weapon
def heartpierce(w):  # Heartpierce: bright blue ice on a gilt claw
    frost_hook(w, (0x4a9ad8, 'c'), 'g_blue', 'bronze', 'palegold', 'g_blue')
@weapon
def nibelung(w):  # Nibelung: violet-black, a winged ring of a head like a Val'kyr, a spray of dark feathers at the foot
    shaft(w, 'violet', 1.0, (-0.24, 0.34, 0.66, 0.9), 'violetsteel', 'navy', 'soot', foot=None); H = 1.2; ring_(w, H, 0.13, 0.036, 'violetsteel', n=14); orb(w, H, 0.075, 'g_blue', 'g_violet'); two(lambda s, f: [w.feather((0.12 * s, 0, H + 0.1 - 0.07 * k), (math.cos(a) * s, 0, math.sin(a)), 0.34 - 0.03 * k, 0.055, 'purple', 'violetsteel') for k, a in enumerate((1.2, 0.8, 0.4, 0.0, -0.5))]); w.spike((0, 0, H + 0.12), (0, 0, 1), 0.22, 0.05, 'violetsteel', 'g_blue'); [w.feather((0, 0, -0.8), (x, 0, -1), 0.22, 0.04, 'purple', 'violetsteel') for x in (-0.7, 0, 0.7)]
@weapon
def neverending_winter(w):  # Neverending Winter: a horned, gaunt blue face of ice and iron, one bright eye
    o = both([(0, 0.46), (0.2, 0.5), (0.38, 0.36), (0.32, 0), (0.22, -0.34), (0, -0.58)]); on = face(w, o, 'blued', 'navy', rim_w=0.08, depth=0.1, rim_edge='steel'); P(w, both([(0, 0.3, 1), (0.14, 0.34), (0.23, 0.16), (0.14, 0.02), (0.17, -0.16), (0.08, -0.4), (0, -0.46, 1)]), 2, t=0.06, inset=0.05, col='blued', edge='steel', y=-0.12); [w.box((0.1 * s, -0.19, 0.13), (0.07, 0.02, 0.02), 'steel', 'ice', bev=0.4, rot=(0, 0.35 * s, 0)) for s in (1, -1)]; [w.ball((0.09 * s, -0.19, 0.08), (0.036, 0.02, 0.022), 'g_blue', sides=7, top=C('g_white')) for s in (1, -1)]; [w.horn([(0.12 * s, -0.12, 0.34), (0.3 * s, -0.1, 0.46), (0.3 * s, -0.08, 0.7), (0.16 * s, -0.08, 0.78)], 0.055, 'bonedark', 'steel', n=5) for s in (1, -1)]; w.spike((0, -0.18, 0.1), (0, -0.2, -1), 0.17, 0.03, 'steel', 'ice'); w.box((0, -0.185, -0.22), (0.07, 0.014, 0.018), 'soot', 'soot')
@weapon
def midnight_sun(w):  # Midnight Sun: the same bent blade in pale green steel on dark iron
    frost_hook(w, (0xa8c4a0, 'm'), 'white', 'dark', 'steel', 'g_green')
@weapon
def ramaladni(w):  # Ramaladni's Blade of Culling: a great dark green butcher's axe, red-lined, a green light at its eye
    axe_haft(w, 'dark', 1.24, a='red', b='leatherdark', metal='grey'); H = 1.02; [P(w, (lambda o: o if s > 0 else turn(o))([(0.04, H + 0.16, 1), (0.18, H + 0.16), (0.3, H + 0.42, 1), (0.54, H + 0.24, 1), (0.56, H - 0.16), (0.4, H - 0.44, 1), (0.24, H - 0.2), (0.04, H - 0.14, 1)]), 2, t=0.04, inset=0.07, col=(0x2e5a44, 'm'), edge='bone', inner='redmetal', inner_w=0.02, cut=lambda x, z: abs(x) > 0.42) for s in (1, -1)]; w.box((0, 0, H), (0.08, 0.075, 0.16), 'redmetal', 'steel', bev=0.4); [orb(w, H, 0.065, 'g_green', 'g_fel', y=0.075 * s) for s in (1, -1)]
@weapon
def bloodvenom(w):  # Bloodvenom Blade: a slab of blue-black iron plates, a screaming face at its root
    P(w, [(-0.1, 0.14, 1), (-0.14, 0.5, 1), (-0.1, 0.6, 1), (-0.15, 0.96, 1), (-0.08, 1.2, 1), (0.04, 1.36, 1), (0.13, 1.14, 1), (0.1, 0.8, 1), (0.15, 0.62, 1), (0.11, 0.14, 1)], 1, t=0.04, inset=0.05, col='blued', edge='steel', inner='navy', inner_w=0.018); w.skull((0, -0.04, 0.3), 0.11, 'blued', 'g_blue'); lit(w, [(-0.05, 0.62, 1), (-0.02, 0.8, 1), (0.04, 0.76, 1), (0.02, 0.6, 1)], 'g_blue', 0.038); lit(w, [(-0.06, 0.94, 1), (0.0, 1.08, 1), (0.05, 0.98, 1)], 'g_blue', 0.038); hilt(w, 0.08, 0.2, 'blued', 'steel', -0.08, 0.05); one(w, 'navy', 'soot', 'blued')
def eye_staff(w, wood, metal, tip, orb_, hot): # (two staves share it in WoW: a toothed jaw of a crescent about an orb, one long horn above)
    shaft(w, wood, 0.98, (-0.24, 0.34, 0.64, 0.88), metal, 'leather', 'leatherdark', foot=None); H = 1.2; orb(w, H, 0.12, orb_, hot); a = [math.radians(-150 + 250 * k / 9) for k in range(10)]; w.tube([(0.18 * math.cos(q), 0, H + 0.18 * math.sin(q)) for q in a], [0.045, 0.055, 0.06, 0.062, 0.062, 0.06, 0.055, 0.045, 0.034, 0.01], metal, sides=7); [w.spike((0.22 * math.cos(q), 0, H + 0.22 * math.sin(q)), (math.cos(q), 0, math.sin(q)), 0.13, 0.036, metal, tip) for q in a[1:9]]; w.horn([(-0.12, 0, H - 0.1), (-0.24, 0, H + 0.08), (-0.18, 0, H + 0.4)], 0.05, metal, tip); [w.horn([(0, 0, -0.78), (0.1 * s, 0, -0.86), (0.05 * s, 0, -1.04)], 0.045, 'dark', tip) for s in (1, -1)]
@weapon
def maghari_staff(w):  # Mag'hari Chieftain's Staff: red-hot orb in a jaw of black and orange horn
    eye_staff(w, 'bark', 'rust', 'orange', 'g_fire', 'g_yellow')
@weapon
def rib_spreader(w):  # Rib Spreader: teal, a round-headed cleaver of a knife with a long hollow under its nose
    P(w, [(-0.045, 0.02, 1), (-0.1, 0.36), (-0.06, 0.6), (-0.1, 0.82), (0.06, 1.0), (0.24, 0.92), (0.24, 0.72, 1), (0.15, 0.76), (0.1, 0.62), (0.12, 0.36), (0.055, 0.02, 1)], 4, t=0.034, inset=0.045, col=(0x4a9aa0, 'm'), edge='g_teal', inner='tealdark', inner_w=0.014); [w.box((0, 0, z), (0.1, 0.045, 0.026), 'tealdark', 'teal', bev=0.4) for z in (0.05, 0.13, 0.21)]; shank(w, 'tealdark', 'soot', 'teal')
@weapon
def trauma(w):  # Trauma: a swollen red-violet gland of a mace, bone petals round it, green seams, small skulls at its neck
    w.haft(-0.24, 0.6, 0.036, 'bonedark'); one(w, 'crimson', 'soot', 'bonedark'); H = 0.84; w.ball((0, 0, H), (0.16, 0.16, 0.2), (0x7a2a48, 'c'), sides=9, rings=7, top=C((0xb04a5a, 'c'))); around(6, lambda c, s, k: w.spike((c * 0.1, s * 0.1, H - 0.14), (c, s, 0.8), 0.22, 0.05, 'bonedark', 'bone'), 0.0); around(6, lambda c, s, k: w.spike((c * 0.12, s * 0.12, H + 0.06), (c, s, 0.6), 0.17, 0.045, 'bonedark', 'bone'), 0.5); around(6, lambda c, s, k: w.tube([(c * 0.1, s * 0.1, H - 0.17), (c * 0.165, s * 0.165, H), (c * 0.1, s * 0.1, H + 0.17)], 0.014, 'g_green', sides=4), 0.52); [w.skull((0, 0.07 * s, H - 0.22), 0.055, 'boneold', 'g_yellow', rot=(0, 0, 0 if s < 0 else math.pi)) for s in (1, -1)]
@weapon
def impaling_spike(w):  # Corpse-Impaling Spike: a fan of blue ice blades on a dark blue rod
    rod(w, 'navy', 'soot', 'blued', 'blued', 0.4); orb(w, 0.44, 0.06, 'g_teal', 'g_white'); two(lambda s, f: P(w, f([(0.02, 0.42, 1), (0.1, 0.46), (0.2, 0.66), (0.13, 0.94, 1), (0.1, 0.66), (0.02, 0.54, 1)]), 3, t=0.03, inset=0.026, col=(0x4a9ac8, 'c'), edge='g_blue')); w.spike((0, 0, 0.46), (0, 0, 1), 0.52, 0.045, (0x4a9ac8, 'c'), 'g_white', sides=4); [w.spike((0.12 * s, 0, 0.5), (s, 0, 0.2), 0.11, 0.028, 'g_blue', 'g_white') for s in (1, -1)]; w.tube([(0, 0, -0.22), (0.05, 0, -0.32), (0.03, 0, -0.42)], [0.02, 0.014, 0.006], 'copper', sides=5)
@weapon
def gutbuster(w):  # Gutbuster: a dark iron ball of copper-tipped spikes, blue light in its cracks, a little skull below
    w.haft(-0.24, 0.62, 0.036, 'dark'); one(w, 'leather', 'leatherdark', 'copper'); H = 0.84; w.ball((0, 0, H), 0.18, 'dark', sides=9, rings=7, top=C('blued')); G = 1.618
    for x, y, z in [(a, b * G, 0) for a in (1, -1) for b in (1, -1)] + [(0, a, b * G) for a in (1, -1) for b in (1, -1)] + [(b * G, 0, a) for a in (1, -1) for b in (1, -1)]: d = V((x, y, z)).normalized(); w.spike(tuple(d * 0.15 + V((0, 0, H))), tuple(d), 0.13, 0.05, 'copper', 'palestone', sides=5)
    [w.ball((0.165 * math.cos(a) * math.cos(b), 0.165 * math.sin(a) * math.cos(b), H + 0.165 * math.sin(b)), 0.036, 'g_blue', sides=6) for a, b in ((-1.57, 0), (1.57, 0), (-1.0, 0.7), (-2.1, -0.7), (1.0, -0.7), (2.1, 0.7), (0, 0), (3.14, 0))]; w.skull((0, -0.05, 0.6), 0.07, 'gold', 'soot')
@weapon
def distant_land(w):  # Distant Land: the same toothed jaw in blue ice, a blue orb
    eye_staff(w, 'bark', 'blued', 'ice', 'g_blue', 'g_white')
def frost_fork(w, col, edge, mid, core, metal): # (two daggers share it in WoW: a hooded blue blade, forked, white horns out at its sides)
    P(w, both([(0, 0.62, 1), (0.03, 0.98, 1), (0.1, 0.8), (0.07, 0.56), (0.1, 0.36), (0.07, 0.1, 1), (0, 0.1, 1)]), 3, t=0.036, inset=0.032, col=col, edge=edge, inner=mid, inner_w=0.012); [w.horn([(0.05 * s, 0, 0.2), (0.17 * s, 0, 0.28), (0.24 * s, 0, 0.48)], 0.036, metal, 'white') for s in (1, -1)]; [w.horn([(0.04 * s, 0, 0.1), (0.14 * s, 0, 0.08), (0.19 * s, 0, -0.04)], 0.03, metal, 'white') for s in (1, -1)]; [orb(w, 0.3, 0.04, core, 'g_white', y=0.036 * s) for s in (1, -1)]; vein(w, [(0, 0.38), (0.0, 0.58)], core, 0.038, 0.014); shank(w, 'navy', 'soot', metal)
@weapon
def scalpel(w):  # Flesh-Carving Scalpel: deep blue, silver horns
    frost_fork(w, 'navy', 'g_blue', 'blue', 'g_blue', 'steel')
@weapon
def rigormortis(w):  # Rigormortis: two hooked grey blades one above the other on a black spine, a blue light in each
    P(w, [(-0.05, 0.14, 1), (-0.17, 0.3, 1), (-0.1, 0.42), (-0.05, 0.58), (0.07, 0.6), (0.13, 0.4), (0.2, 0.2, 1), (0.07, 0.14, 1)], 3, t=0.036, inset=0.04, col='grey', edge='palegold'); P(w, [(-0.05, 0.54, 1), (-0.19, 0.76, 1), (-0.08, 0.88), (-0.02, 1.08), (0.1, 1.36, 1), (0.12, 1.0), (0.17, 0.7, 1), (0.07, 0.54, 1)], 3, t=0.036, inset=0.04, col='grey', edge='palegold'); [orb(w, z, 0.055, 'g_blue', 'g_white', 0.01, y) for z in (0.36, 0.8) for y in (-0.025, 0.025)]; w.ball((0, 0, 0.09), (0.09, 0.055, 0.06), 'dark', sides=8, top=C('grey')); one(w, 'leatherdark', 'soot', 'grey')
def frost_spear(w, blade, edge, core, metal, sash): # (two polearms share it in WoW: a winged blade of frosted steel, a light in its root, a fork at the foot)
    axe_haft(w, 'dark', 1.02, a='navy', b='soot', metal=metal, low=-0.86); H = 1.02; P(w, both([(0, H - 0.06, 1), (0.09, H), (0.26, H - 0.06, 1), (0.2, H + 0.16), (0.27, H + 0.36, 1), (0.13, H + 0.34), (0.1, H + 0.56), (0, H + 0.84, 1)]), 2, t=0.036, inset=0.045, col=blade, edge=edge, inner='blued', inner_w=0.016); [orb(w, H + 0.14, 0.07, core, 'g_white', y=0.03 * s) for s in (1, -1)]; [w.spike((0.02 * s, 0, -0.84), (0.6 * s, 0, -1), 0.24, 0.04, metal, edge) for s in (1, -1)]; w.spike((0, 0, -0.86), (0, 0, -1), 0.26, 0.04, core, 'g_white')
    if sash: [w.feather((0.05 * s, 0, H - 0.08), (0.3 * s, 0, -1), 0.27, 0.036, sash, 'violet') for s in (1, -1)]
@weapon
def greatspear(w):  # Hersir's Greatspear: pale steel with a violet light, violet ribbons
    frost_spear(w, 'steel', 'white', 'g_violet', 'steel', 'purple')
@weapon
def soulbreaker(w):  # Soulbreaker: a crescent-shouldered blade of blue scales, fraying at the root, amber along its edge
    P(w, [(-0.06, 0.12, 1), (-0.18, 0.22, 1), (-0.12, 0.32), (-0.2, 0.42, 1), (-0.09, 0.5), (-0.07, 0.8), (0.02, 1.1), (0.24, 1.32, 1), (0.2, 1.06), (0.13, 0.8), (0.1, 0.5), (0.2, 0.26, 1), (0.08, 0.12, 1)], 3, t=0.036, inset=0.05, col='blued', edge='palegold', inner='violetsteel', inner_w=0.016); [w.gem((x, -0.04, z), 0.022, 'g_blue', None) for x, z in ((0, 0.4), (0.01, 0.56), (0.02, 0.72), (0.05, 0.88))]; w.ball((0, 0, 0.09), (0.08, 0.05, 0.05), 'dark', sides=8); one(w, 'navy', 'soot', 'blued')
def hag_wand(w, wood, skull_, hat, claw, eye): # (two wands share it in WoW: a skull in a crooked black hat, ice claws hanging under its jaw)
    rod(w, wood, 'soot', 'bronze', wood, 0.4); w.skull((0, -0.02, 0.56), 0.15, skull_, eye); w.horn([(-0.05, 0, 0.64), (0.03, 0, 0.8), (0.16, 0, 0.9), (0.28, 0, 0.86)], 0.085, 'dark', hat, n=5); w.band(0.66, 0.11, 0.04, hat, sides=10); [w.spike((x, -0.09, 0.45), (x * 3, -0.4, -1), 0.17, 0.028, claw, 'g_white') for x in (-0.07, -0.025, 0.025, 0.07)]; [w.spike((0.1 * s, 0, 0.62), (s, 0, 0.5), 0.15, 0.036, 'blued', hat) for s in (1, -1)]
@weapon
def ruby_claret(w):  # Wand of Ruby Claret: grey-brown bone, a dark red band
    hag_wand(w, 'bark', 'boneold', 'crimson', 'g_blue', 'soot')
@weapon
def oxheart(w):  # Oxheart: an ox's horned skull in blue and copper steel for a maul's head, spikes above
    axe_haft(w, 'blued', 0.98, a='leather', b='leatherdark', metal='steel'); H = 1.14; w.skull((0, -0.03, H), 0.2, 'steel', 'g_blue'); w.box((0, 0.06, H), (0.14, 0.1, 0.18), 'blued', 'ice', bev=0.5); [w.horn([(0.11 * s, 0, H + 0.08), (0.32 * s, 0, H + 0.1), (0.38 * s, 0, H + 0.34)], 0.065, 'copper', 'palegold', n=5) for s in (1, -1)]; [w.horn([(0.1 * s, 0, H - 0.06), (0.24 * s, 0, H - 0.1), (0.28 * s, 0, H + 0.02)], 0.045, 'blued', 'ice') for s in (1, -1)]; [w.spike((x, 0, H + 0.15), (x * 2, 0, 1), L, 0.045, 'blued', 'g_blue') for x, L in ((-0.08, 0.22), (0, 0.34), (0.08, 0.22))]
@weapon
def nightmare_ender(w):  # Nightmare Ender: the same hatted skull in orange horn, teal claws and a chain
    hag_wand(w, 'copper', 'tan', 'orange', 'g_teal', 'g_teal'); w.tube([(0.1, 0, 0.65), (0.14, 0, 0.45), (0.1, 0, 0.2)], 0.01, 'copper', sides=5); w.crystal((0.1, 0, 0.2), (0, 0, -1), 0.12, 0.026, 'g_teal', 'g_white')
def aether(w, wood, metal, edge, core, foot): # (two staves share it in WoW: one great hooked spearhead of scaled steel, a light in its bend)
    shaft(w, wood, 0.96, (-0.5, -0.24, 0.34, 0.6, 0.84), metal, 'navy', 'soot', foot=None); H = 1.0; P(w, [(-0.03, H - 0.06, 1), (-0.16, H + 0.12), (-0.12, H + 0.36), (0.08, H + 0.7, 1), (0.1, H + 0.42), (0.02, H + 0.26), (0.06, H + 0.1), (0.24, H + 0.04, 1), (0.12, H - 0.04), (0.04, H - 0.08, 1)], 4, t=0.05, inset=0.04, col=metal, edge=edge); orb(w, H + 0.15, 0.075, core, 'g_white', 0.12); [w.spike((-0.14, 0, H + z), (-1, 0, 0.5), 0.13, 0.03, metal, edge) for z in (0.1, 0.24, 0.38)]; w.spike((0, 0, -0.84), (0, 0, -1), 0.24, 0.055, metal, edge); orb(w, -0.82, 0.055, core, 'g_white')
@weapon
def aether_staff(w):  # Sister Svalna's Aether Staff: deep blue scales, gold at the edge, blue light
    aether(w, 'navy', 'blue', 'palegold', 'g_blue', 'g_blue')
@weapon
def blue_pavise(w):  # Lost Pavise of the Blue Flight: a slate slab, a swirl of pale ice turning about a lit boss
    o = both([(0, 0.54), (0.26, 0.5), (0.38, 0.28), (0.36, -0.2), (0.22, -0.48), (0, -0.56)]); on = face(w, o, 'blued', 'stonedark', rim_w=0.09, depth=0.09, rim_edge='steel'); [P(w, [(r * math.cos(a0 + t), r * math.sin(a0 + t), f) for r, t, f in ((0.08, 0.0, 1), (0.2, 0.3, 0), (0.34, 0.9, 0), (0.44, 1.5, 1), (0.28, 1.2, 0), (0.12, 1.0, 1))], 3, t=0.034, inset=0.03, col='ice', edge='white', y=-0.12) for a0 in (0.4, 2.5, 4.6)]; w.ball((0, -0.14, 0), (0.12, 0.06, 0.12), 'g_blue', sides=12, top=C('g_white'))
@weapon
def bloodsipper(w):  # Bloodsipper: the forked blue blade again in black and pale teal
    frost_fork(w, 'dark', 'g_teal', 'tealdark', 'g_teal', 'blued')
@weapon
def glacial_wall(w):  # Icecrown Glacial Wall: a brown-black slab roofed with spikes, a hanged skeleton's skull and ribs on it
    o = both([(0, 0.5), (0.26, 0.44), (0.38, 0.22), (0.36, -0.2), (0.24, -0.48), (0, -0.56)]); on = face(w, o, 'bark', 'dark', rim_w=0.1, depth=0.1, rim_edge='rust'); [w.spike((0.36 * math.cos(a), -0.02, 0.12 + 0.36 * math.sin(a)), (math.cos(a), 0, math.sin(a)), 0.2, 0.05, 'bonedark', 'copper') for a in [math.radians(20 + 28 * k) for k in range(6)]]; w.skull((0, -0.17, 0.17), 0.14, 'boneold', 'g_yellow'); w.tube([(0, -0.13, 0.0), (0, -0.14, -0.2), (0, -0.12, -0.42)], 0.026, 'boneold', sides=6); [w.horn([(0, -0.14, z), (0.14 * s, -0.17, z + 0.02), (L * s, -0.11, z - 0.08)], 0.024, 'boneold', 'bone') for s in (1, -1) for z, L in ((-0.06, 0.24), (-0.16, 0.22), (-0.26, 0.17))]
@weapon
def dying_light(w):  # Dying Light: the hooked spearhead in rust and red leather, an ember light
    aether(w, 'bark', 'rust', 'steel', 'g_fire', 'g_fire')
@weapon
def blade_agony(w):  # Bloodsurge, Kel'Thuzad's Blade of Agony: a broad dark blade outlined in burning rose, a face in its crosspiece
    P(w, [(-0.08, 0.16, 1), (-0.11, 0.6), (-0.15, 0.96, 1), (0.02, 1.36, 1), (0.15, 1.1), (0.12, 0.6), (0.09, 0.16, 1)], 3, t=0.036, inset=0.05, col='dark', edge=(0xf0709a, 'g'), inner='tealdark', inner_w=0.014); vein(w, [(0, 0.26), (0.02, 0.6), (0.0, 1.04)], 'g_pink', 0.038, 0.014); w.skull((0, -0.03, 0.12), 0.075, 'boneold', 'g_green'); hilt(w, 0.09, 0.21, 'moss', 'g_green', 0.12, 0.045); one(w, 'leather', 'moss', 'moss')
@weapon
def falinrush(w):  # Fal'inrush, Defender of Quel'thalas: a snarling grey-red dragon's head for a prow, embers in its throat
    p = xbow(w, 'crimson', 'bonedark', 'steel', wood_edge='redmetal', cols=['grey', 'redmetal'], half=0.5, sweep=0.22); y = p[0][1]; w.ball((0, y + 0.02, 0.07), (0.11, 0.14, 0.09), 'grey', sides=9, rings=6, top=C('stone')); w.ball((0, y - 0.13, 0.08), (0.075, 0.13, 0.04), 'grey', sides=8, top=C('stone')); w.ball((0, y - 0.11, 0.0), (0.06, 0.11, 0.028), 'grey', sides=8); w.ball((0, y - 0.1, 0.04), (0.05, 0.1, 0.024), 'g_fire', sides=7); [w.ball((0.07 * s, y - 0.04, 0.13), 0.022, 'g_red', sides=6) for s in (1, -1)]; [w.horn([(0.07 * s, y + 0.08, 0.13), (0.15 * s, y + 0.2, 0.17), (0.13 * s, y + 0.34, 0.15)], 0.036, 'bonedark', 'bone') for s in (1, -1)]; [quill(w, (x * s, y + 0.05, 0.0), (0.7 * s, 0.7, 0), 0.24, 0.05, 'redmetal', 'orange') for s in (1, -1) for x in (0.2, 0.32, 0.43)]
@weapon
def glorenzelg(w):  # Glorenzelg, High-Blade of the Silver Hand: a plain vast blade of silver, wound in dark blue bandage at the root
    P(w, both([(0, 0.14, 1), (0.13, 0.16, 1), (0.15, 0.4, 1), (0.12, 0.46), (0.125, 1.5), (0, 1.9, 1)]), 2, t=0.04, inset=0.05, col='steel', edge='white', inner='blued', inner_w=0.02); runes(w, (0.94, 1.12, 1.3, 1.46), 'g_teal', y=0.043, s=0.04); [w.box((0, 0, z), (0.136, 0.05, 0.036), 'navy', 'violet', bev=0.4, rot=(0, r, 0)) for z, r in ((0.5, 0.3), (0.6, -0.25), (0.7, 0.3))]; w.box((0, 0, 0.1), (0.27, 0.055, 0.05), 'steel', 'white', bev=0.3); [w.box((0.27 * s, 0, 0.12), (0.045, 0.06, 0.08), 'blued', 'steel', bev=0.4) for s in (1, -1)]; w.gem((0, -0.06, 0.1), 0.04, 'g_teal', 'steel'); long(w, 'navy', 'violet', 'steel')
@weapon
def havocs_call(w):  # Havoc's Call, Blade of Lordaeron Kings: two blades of unlike shape, one square, one all claws, blue in the seams
    axe_haft(w, 'purple', 0.82, low=-0.26, a='violet', b='navy', metal='blued', r=0.036); H = 0.66; P(w, [(0.03, H + 0.1, 1), (0.14, H + 0.12, 1), (0.2, H + 0.36, 1), (0.27, H + 0.18, 1), (0.4, H + 0.24, 1), (0.31, H + 0.04, 1), (0.44, H - 0.04, 1), (0.28, H - 0.13, 1), (0.34, H - 0.32, 1), (0.16, H - 0.2, 1), (0.03, H - 0.1, 1)], 1, t=0.04, inset=0.036, col='blued', edge='ice'); P(w, turn([(0.03, H + 0.1, 1), (0.12, H + 0.1, 1), (0.14, H + 0.22, 1), (0.28, H + 0.2, 1), (0.26, H - 0.12, 1), (0.12, H - 0.08, 1), (0.03, H - 0.08, 1)]), 1, t=0.04, inset=0.036, col='blued', edge='palegold'); [orb(w, H, 0.05, 'g_blue', 'g_white', y=0.05 * s) for s in (1, -1)]; vein(w, [(0.1, H + 0.06), (0.2, H + 0.02), (0.3, H + 0.02)], 'g_blue', 0.042, 0.011); w.ball((0, 0, -0.34), (0.06, 0.06, 0.06), 'g_blue', sides=8, top=C('blued')); w.spike((0, 0, H + 0.1), (0, 0, 1), 0.22, 0.036, 'blued', 'ice')
@weapon
def oathbinder(w):  # Oathbinder, Charge of the Ranger-General: the winged frost spear in dark steel and gold, green-blue light
    frost_spear(w, 'grey', 'palegold', 'g_teal', 'dark', None)
@weapon
def terenas_scepter(w):  # Royal Scepter of Terenas II: a splayed crown of long pale blades about a green-white light, gold skulls at its neck
    w.haft(-0.24, 0.58, 0.034, 'gold'); one(w, 'tealdark', 'soot', 'gold'); H = 0.7; orb(w, H + 0.06, 0.08, 'g_teal', 'g_white'); [w.horn([(0.03 * s, 0, H - 0.08), (0.18 * s, 0, H), (0.27 * s, 0, H + 0.26), (0.22 * s, 0, H + 0.48)], 0.06, 'steel', 'g_teal', n=5) for s in (1, -1)]; [w.horn([(0, 0.03 * s, H - 0.08), (0, 0.15 * s, H + 0.02), (0, 0.17 * s, H + 0.24)], 0.05, 'steel', 'g_teal') for s in (1, -1)]; w.spike((0, 0, H + 0.08), (0, 0, 1), 0.46, 0.045, 'ice', 'g_white', sides=4); [w.horn([(0.05 * s, 0, H - 0.1), (0.2 * s, 0, H - 0.16), (0.28 * s, 0, H - 0.06)], 0.036, 'gold', 'palegold') for s in (1, -1)]; [w.skull((0, 0.05 * s, H - 0.13), 0.06, 'gold', 'g_teal', rot=(0, 0, 0 if s < 0 else math.pi)) for s in (1, -1)]
@weapon
def archus(w):  # Archus, Greatstaff of Antonidas: a blue-black hunched dragon of a head, crowned with three tall spikes
    shaft(w, 'navy', 0.98, (-0.24, 0.34, 0.6, 0.84), 'blued', 'violet', 'soot'); H = 1.1; w.ball((0, 0, H), (0.13, 0.13, 0.15), 'blued', sides=9, rings=7, top=C('navy')); w.ball((0.13, 0, H - 0.04), (0.1, 0.075, 0.06), 'blued', sides=8); [w.ball((0.12, 0.08 * s, H + 0.04), 0.024, 'g_blue', sides=6) for s in (1, -1)]; w.horn([(0.2, 0, H - 0.04), (0.28, 0, H - 0.08), (0.26, 0, H - 0.18)], 0.034, 'blued', 'ice'); [w.horn([(x, y, H + 0.08), (x * 1.5 - 0.02, y * 1.6, H + 0.28), (x * 1.3 - 0.04, y * 1.3, H + L)], 0.05, 'blued', 'ice') for x, y, L in ((0.06, 0, 0.6), (-0.06, 0.07, 0.5), (-0.06, -0.07, 0.5))]; [w.horn([(-0.08, 0.05 * s, H), (-0.24, 0.09 * s, H + 0.02), (-0.24, 0.08 * s, H - 0.18)], 0.05, 'navy', 'g_blue') for s in (1, -1)]; w.ball((-0.0, -0.0, H - 0.16), (0.08, 0.08, 0.06), 'violetsteel', sides=8)
@weapon
def heavens_fall(w):  # Heaven's Fall, Kryss of a Thousand Lies: a fraying blue-violet back, one clean pale curved edge
    P(w, [(-0.05, 0.1, 1), (-0.14, 0.2, 1), (-0.08, 0.28), (-0.15, 0.4, 1), (-0.08, 0.46), (-0.12, 0.6, 1), (-0.03, 0.64), (0.02, 0.78, 1), (0.05, 0.3), (0.05, 0.1, 1)], 1, t=0.042, inset=0.035, col='violetsteel', edge='g_blue', inner='blued', inner_w=0.012); P(w, [(0.02, 0.24, 1), (0.03, 0.6), (0.08, 0.98, 1), (0.17, 0.74), (0.19, 0.46), (0.13, 0.2, 1), (0.09, 0.28, 1)], 3, t=0.03, inset=0.04, col='steel', edge='white'); [lit(w, [(x, z, 1), (x + 0.025, z + 0.05, 1), (x + 0.045, z, 1), (x + 0.02, z - 0.03, 1)], 'g_blue', 0.042) for x, z in ((-0.05, 0.2), (-0.05, 0.36), (-0.04, 0.52))]; hilt(w, 0.06, 0.13, 'violetsteel', 'g_blue', -0.06); shank(w, 'violet', 'soot', 'violetsteel')
@weapon
def soul_cleaver(w):  # Soul Cleaver: one great pale curved blade with a lip bitten out of it, a gold-scrolled neck, a red stone at the top, a dark scaled haft
    axe_haft(w, 'dark', 1.24, a='tealdark', b='purple', metal='gold'); H = 1.0; P(w, [(0.05, H + 0.2, 1), (0.2, H + 0.24), (0.52, H + 0.42, 1), (0.5, H + 0.2), (0.42, H + 0.12, 1), (0.52, H - 0.04), (0.42, H - 0.36), (0.14, H - 0.6, 1), (0.2, H - 0.34), (0.16, H - 0.14), (0.05, H - 0.08, 1)], 4, t=0.036, inset=0.06, col='steel', edge='white', cut=lambda x, z: x > 0.3)
    P(w, [(-0.08, H + 0.3, 1), (0.08, H + 0.3, 1), (0.2, H + 0.2), (0.26, H + 0.06), (0.14, H - 0.02), (0.08, H - 0.2, 1), (-0.08, H - 0.2, 1)], 2, t=0.06, inset=0.03, col='oldgold', edge='palegold', inner='bark', inner_w=0.016); w.gem((0, -0.075, H + 0.2), 0.05, 'g_red', 'gold'); w.spike((0, 0, H + 0.28), (0, 0, 1), 0.18, 0.06, 'gold', 'palegold'); [w.spike((-0.06, 0, H + 0.22 - 0.12 * k), (-1, 0, 0.5), 0.15, 0.04, 'tealdark', 'g_green') for k in range(4)]; w.wrap(0.5, 0.76, 0.052, 'tealdark', 'purple', turns=5)
@weapon
def pulse_baton(w):  # Pulse Baton: the titans' squared mace in bright bronze and gold
    titan_mace(w, 'bronze', 'gold', 'gold', 'gemgreen', 'g_green')
