# The ordinary (green) weapons and shields of levels 11 to 60, each after one of World of Warcraft's own uncommon items, from its
# picture (named beside it; the census and a verdict each: gear_weapons/greens-brief.md on the models branch). They're the plain
# kind: steel, wood and leather. WoW's famous ones (weapons.py) are the blues'.
# weapons.py builds them with the rest, in the same frame: the grip at the origin, the weapon up +Z, an axe's blade out along
# +X, a bow's limbs along X, a shield's face toward -Y.
import math
from mathutils import Vector as V
from weaponkit import C, mix, smooth, arc, flip, move, both
from weapons_bosses import turn, two, held, shank, long, shaft, rod, crescent, around

B = {}
def weapon(fn): B[fn.__name__] = fn; return fn
def use(**shapes): globals().update(shapes) # (weapons.py's: limb, bow, grip, xbow, face, heater, lay)
def drum(w, at, r, half, col, axis='x', bands=(), metal='grey', sides=10, swell=1.12, end=None):
    """A hammer's head: a drum lying across the haft, fuller in the middle, hooped."""
    c = V(at); k = C(col); e = C(end or col) * 1.2
    def ring(d, q): return [c + (V((d, math.cos(a) * q, math.sin(a) * q)) if axis == 'x' else V((math.cos(a) * q, math.sin(a) * q, d))) for a in [2 * math.pi * (i + 0.5) / sides for i in range(sides)]]
    grain = [k * g for g in (1, 0.84, 1.1, 0.9, 1.06, 0.8, 1.12, 0.94, 1.02, 0.86)]
    w.loft([ring(-half, r * 0.86), ring(-half * 0.92, r), ring(0, r * swell), ring(half * 0.92, r), ring(half, r * 0.86)], [[e] * sides, grain, grain, [e] * sides])
    for d in bands: q = r * (1 + (swell - 1) * (1 - abs(d) / half)); w.band(at[2] if axis == 'x' else at[2] + d, q * 1.0, 0.05, metal, sides=sides, at=(at[0] + d, at[1]) if axis == 'x' else (at[0], at[1]), axis=axis, fat=1.1)
def pyramid(w, at, d, r, L, col='steel', tip='bright'): w.spike(at, d, L, r, col, tip, sides=4)

# ── One-handed swords ─────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def north_shortsword(w):  # the Northern Shortsword: a broad, short leaf of steel, a pale gold guard flared into a star, a blue-bound grip
    w.blade([(0.1, .075), (0.3, .08), (0.7, .105), (0.95, .09), (1.16, 0)], 'steel', 'bright', core='white', t=0.03, core_w=0.12, edge_w=0.34)
    star = [(0, -0.07), (0.05, 0.0), (0.21, 0.0), (0.12, 0.07), (0.1, 0.13), (0.055, 0.13), (0, 0.27)]
    w.plate(both(star), t=0.05, inset=0.03, col=(0xc8c0a0, 'm'), edge='palegold', eth=0.018); w.gem((0, -0.05, 0.08), 0.026, 'gemblue', None)
    held(w, 'blue', 'navy', 'palegold')

@weapon
def raider_scimitar(w):  # the Scimitar: a pale curved blade widening towards a long clipped point, a bone-pale knuckle of a guard
    b = smooth([(-0.05, 0.08, 1), (-0.07, 0.4), (-0.04, 0.75), (0.06, 1.05), (0.3, 1.38, 1), (0.22, 1.0), (0.13, 0.7), (0.07, 0.4), (0.055, 0.08, 1)], 4, closed=True)
    w.plate(b, t=0.028, inset=0.045, col=(0xc6c8cc, 'm'), edge='bright')
    w.box((0, 0, 0.05), (0.09, 0.06, 0.04), 'boneold', 'bone', bev=0.5); w.horn([(0.05, 0, 0.05), (0.13, 0, 0.03), (0.15, 0, -0.06)], 0.034, 'boneold', 'bone')
    held(w, 'leather', 'leatherdark', 'boneold')

@weapon
def jade_serpentblade(w):  # the Jade Serpentblade: a white falchion, its back curling out into a hook, a gold winged guard
    b = smooth([(-0.055, 0.1, 1), (-0.08, 0.5), (-0.12, 0.85), (-0.2, 1.08, 1), (-0.07, 1.06), (-0.06, 1.2), (0.02, 1.32, 1), (0.14, 1.12), (0.17, 0.85), (0.1, 0.5), (0.06, 0.1, 1)], 4, closed=True)
    w.plate(b, t=0.03, inset=0.05, col=(0xd6ded4, 'm'), edge='bright', cut=lambda x, z: x > 0.03 or z > 1.1)
    two(lambda s, f: w.horn([(0, 0, 0.07), (0.11 * s, 0, 0.05), (0.18 * s, 0, 0.11), (0.17 * s, 0, 0.19)], 0.04, 'gold', 'palegold'))
    w.box((0, 0, 0.07), (0.055, 0.055, 0.055), 'gold', 'palegold', bev=0.4); w.gem((0, -0.052, 0.07), 0.028, 'gemgreen', 'palegold'); held(w, 'green', 'moss', 'gold', size=0.065)

@weapon
def mithril_sabre(w):  # the Wicked Mithril Blade: one long clean sabre's curve in pale mithril, a small round guard
    b = smooth([(-0.045, 0.08, 1), (-0.08, 0.5), (-0.05, 0.95), (0.08, 1.3), (0.28, 1.54, 1), (0.15, 1.18), (0.07, 0.85), (0.04, 0.45), (0.05, 0.08, 1)], 4, closed=True)
    w.plate(b, t=0.028, inset=0.04, col=(0xb4c4d8, 'm'), edge='bright', cut=lambda x, z: x > -0.06 + 0.09 * z * z, dull='blued')
    w.band(0.05, 0.08, 0.04, 'blued', sides=12); w.band(0.09, 0.052, 0.04, 'steel', sides=10); held(w, 'dark', 'black', 'blued')

@weapon
def dimensional_blade(w):  # the Dimensional Blade: a shouldered steel blade with a pale channel, a scrolled gold guard round an open ring
    w.blade([(0.16, .06), (0.24, .13), (0.34, .085), (0.9, .1), (1.14, .085), (1.42, 0)], (0xaeb8b4, 'm'), 'bright', core=(0x6a8a84, 'm'), t=0.034, core_w=0.26, edge_w=0.28)
    ring = [(math.cos(a) * 0.055, 0, 0.1 + math.sin(a) * 0.055) for a in [2 * math.pi * k / 10 for k in range(11)]]; w.tube(ring, 0.022, 'gold', sides=6)
    w.ball((0, 0, 0.1), 0.03, 'g_teal', sides=8)
    def side(s, f):
        w.horn([(0.05 * s, 0, 0.09), (0.15 * s, 0, 0.06), (0.21 * s, 0, 0.12), (0.17 * s, 0, 0.18)], 0.034, 'gold', 'palegold'); w.horn([(0.1 * s, 0, 0.07), (0.15 * s, 0, 0.0), (0.12 * s, 0, -0.06)], 0.024, 'gold', 'palegold')
    two(side); held(w, 'crimson', 'leatherdark', 'gold'); w.gem((0, -0.045, -0.28), 0.022, 'gemgreen', None)

# ── One-handed axes ───────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def scalping_tomahawk(w):  # the Scalping Tomahawk: a chipped stone bow tie lashed to a stick in red hide
    w.haft(-0.32, 0.74, 0.036, 'wood'); f = C((0xa8bccc, 'c'))
    def side(s, m): w.plate(m([(0.02, 0.5), (0.16, 0.44), (0.33, 0.3), (0.37, 0.44), (0.42, 0.56), (0.35, 0.7), (0.31, 0.8), (0.15, 0.66), (0.02, 0.62)] if s > 0 else [(0.02, 0.5), (0.14, 0.45), (0.28, 0.33), (0.31, 0.5), (0.36, 0.6), (0.27, 0.77), (0.13, 0.67), (0.02, 0.62)]), t=0.045, inset=0.07, col=f, edge=f * 1.3)
    two(side)
    for z in (0.48, 0.56, 0.64): w.band(z, 0.052, 0.05, 'red' if z != 0.56 else 'leather', fat=1.2)
    w.tube([(-0.09, -0.05, 0.47), (0.0, -0.075, 0.56), (0.09, -0.05, 0.65)], 0.016, 'red', sides=5); w.tube([(0.09, -0.05, 0.47), (0.0, -0.08, 0.56), (-0.09, -0.05, 0.65)], 0.016, 'red', sides=5)
    w.wrap(-0.24, 0.22, 0.041, 'red', 'crimson', turns=7); w.band(-0.31, 0.04, 0.05, 'leather')

@weapon
def smiths_axe(w):  # Thun'grim's Axe: a deep, plain, rust-stained blade slung low from its socket, a pale wooden haft
    w.haft(-0.34, 0.84, 0.036, 'woodlight', taper=1.0)
    w.plate(smooth([(-0.05, 0.78, 1), (0.1, 0.8), (0.3, 0.9), (0.5, 1.0, 1), (0.47, 0.7), (0.42, 0.44, 1), (0.2, 0.46), (-0.05, 0.42, 1)], 3, closed=True), t=0.032, inset=0.07, col=(0xa49a9c, 'm'), edge='bright', cut=lambda x, z: x > 0.38, dull='rust', inner=(0xa8705c, 'm'), inner_w=0.03, sink=0.1)
    w.box((0.0, 0, 0.6), (0.06, 0.055, 0.19), 'grey', 'steel', bev=0.35); held(w, 'leather', 'leatherdark', 'woodlight', r=0.041)

@weapon
def glittering_axe(w):  # the Blue Glittering Axe: a bell of dark blue steel banded in violet-grey, a wide flaring edge below, a small one above
    w.haft(-0.32, 0.7, 0.036, 'grey', grain=False)
    w.plate(smooth([(0.03, 0.72, 1), (0.14, 0.72), (0.26, 0.8), (0.42, 0.96, 1), (0.46, 0.57), (0.42, 0.18, 1), (0.26, 0.36), (0.14, 0.42), (0.03, 0.42, 1)], 3, closed=True), t=0.04, inset=0.075, col=(0x3c4a78, 'm'), edge=(0xb4b4cc, 'm'), cut=lambda x, z: x > 0.36, dull='violetsteel')
    w.plate(smooth([(-0.03, 0.7, 1), (-0.14, 0.72), (-0.22, 0.8, 1), (-0.27, 0.57), (-0.22, 0.34, 1), (-0.14, 0.42), (-0.03, 0.44, 1)], 3, closed=True), t=0.04, inset=0.05, col='violetsteel', edge=(0xb4b4cc, 'm'), cut=lambda x, z: x < -0.18)
    for x in (0.12, 0.24): w.plate([(x, 0.41 - x * 0.22), (x + 0.035, 0.405 - x * 0.24), (x + 0.035, 0.735 + x * 0.24), (x, 0.73 + x * 0.22)], t=0.046, inset=0.01, col='violetsteel', edge='lilac')
    w.band(0.57, 0.055, 0.32, (0x3c4a78, 'm'), fat=1.1); w.band(0.72, 0.045, 0.05, 'violetsteel'); held(w, 'navy', 'black', 'violetsteel', r=0.041)

@weapon
def heavy_mithril_axe(w):  # the Heavy Mithril Axe: a black iron housing, a long pale crescent with drawn-out horns set below it
    w.haft(-0.32, 0.96, 0.036, 'steel', grain=False)
    w.plate([(-0.06, 0.34), (0.1, 0.32), (0.22, 0.44), (0.26, 0.6), (0.22, 0.78), (0.08, 0.84), (-0.06, 0.82)], t=0.06, inset=0.04, col='black', edge='grey', eth=0.02)
    w.plate(smooth([(0.2, 0.42, 1), (0.24, 0.24), (0.2, 0.02, 1), (0.42, 0.24), (0.48, 0.56), (0.44, 0.88), (0.2, 1.18, 1), (0.25, 0.94), (0.2, 0.76, 1)], 4, closed=True), t=0.034, inset=0.055, col=(0xc2ccd4, 'm'), edge='bright', cut=lambda x, z: x > 0.28)
    for z in (0.44, 0.6, 0.74): w.ball((0.1, -0.06, z), 0.022, 'steel', sides=6, rings=4)
    w.spike((0, 0, 0.94), (0, 0, 1), 0.1, 0.036, 'black', 'steel'); held(w, 'leatherdark', 'soot', 'black', r=0.041)

@weapon
def ebondrake_axe(w):  # the Axe of the Ebon Drake: three white claws curving out of a green scaled fist, a green ring at the foot
    w.haft(-0.3, 0.7, 0.038, 'wooddark'); g = C((0x3c6c34, 'm'))
    w.box((0.02, 0, 0.66), (0.13, 0.085, 0.16), g, g * 1.35, bev=0.9)
    w.band(0.66, 0.06, 0.05, g * 1.3, sides=8, at=(0.03, 0), axis='y', y=-0.075, fat=1.25); w.band(0.48, 0.055, 0.07, g * 0.8)
    for pts in ([(0.08, 0.74), (0.3, 0.86), (0.36, 1.12, 1), (0.44, 0.9), (0.36, 0.72), (0.1, 0.62)], [(0.1, 0.68), (0.34, 0.68), (0.56, 0.78, 1), (0.46, 0.56), (0.12, 0.56)], [(0.08, 0.62), (0.28, 0.5), (0.36, 0.2, 1), (0.16, 0.42), (0.05, 0.5)]):
        w.plate(smooth(pts, 4, closed=True), t=0.032, inset=0.04, col='white', edge='bright')
    w.horn([(-0.08, 0, 0.7), (-0.2, 0, 0.78), (-0.24, 0, 0.92)], 0.05, g, g * 1.4)
    w.wrap(-0.22, 0.12, 0.041, 'leather', turns=6); w.tube([(math.cos(a) * 0.07, 0, -0.36 + math.sin(a) * 0.07) for a in [2 * math.pi * k / 10 for k in range(11)]], 0.026, g * 1.2, sides=6)

# ── One-handed maces ──────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def ringed_blackjack(w):  # the Wicked Blackjack: a flared black cudgel, its head hooped in brass and set with pale blocks
    w.tube([(0, 0, -0.32), (0, 0, -0.2), (0, 0, 0.1), (0, 0, 0.4), (0, 0, 0.62)], [0.062, 0.036, 0.036, 0.05, 0.085], 'leatherdark')
    w.band(-0.31, 0.06, 0.05, 'brass'); w.band(0.34, 0.05, 0.05, 'brass'); w.haft(0.44, 0.86, 0.1, 'wooddark', taper=1.0)
    for z in (0.46, 0.65, 0.84): w.band(z, 0.108, 0.045, 'brass', sides=12, fat=1.2)
    around(6, lambda c, s, k: [w.box((c * 0.1, s * 0.1, z), (0.032, 0.04, 0.05), 'stonelight', 'white', bev=0.5, rot=math.atan2(s, c)) for z in (0.555, 0.745)])
    w.spike((0, 0, 0.84), (0, 0, 1), 0.1, 0.075, 'brass', 'palegold', sides=8)

@weapon
def stout_hammer(w):  # the Stout Battlehammer: a steel onion ribbed in copper, spiked on top, an ash haft
    w.haft(-0.32, 0.56, 0.036, 'ash', taper=1.0)
    w.ball((0, 0, 0.68), (0.17, 0.17, 0.2), 'stonelight', sides=12, rings=7, top=C('white'))
    around(4, lambda c, s, k: w.tube([(c * 0.05, s * 0.05, 0.49), (c * 0.15, s * 0.15, 0.57), (c * 0.176, s * 0.176, 0.68), (c * 0.14, s * 0.14, 0.8), (c * 0.04, s * 0.04, 0.88)], 0.022, 'copper', sides=5, flat=(-s, c, 0)))
    w.band(0.5, 0.055, 0.06, 'copper'); w.band(-0.31, 0.045, 0.06, 'copper'); w.spike((0, 0, 0.86), (0, 0, 1), 0.2, 0.045, 'copper', 'bright', sides=6)
    around(4, lambda c, s, k: pyramid(w, (c * 0.15, s * 0.15, 0.7), (c, s, 0.05), 0.045, 0.1, 'white'), math.pi / 4)
    w.wrap(-0.24, 0.06, 0.041, 'leather', turns=5)

@weapon
def blackrock_mace(w):  # the Blackrock Mace: a grey iron head of deep flanges, widening to its crown, a brass-ringed cap, a banded dark haft
    w.haft(-0.3, 0.54, 0.038, 'dark'); w.box((0, 0, -0.33), (0.06, 0.045, 0.045), 'grey', 'steel', bev=0.5)
    n = 8; ring = lambda z, q, d: [V((math.cos(math.pi * k / n) * q * (1 if k % 2 == 0 else d), math.sin(math.pi * k / n) * q * (1 if k % 2 == 0 else d), z)) for k in range(2 * n)]
    s = C('steel'); tones = [s * 1.15, s * 0.66]
    w.loft([ring(0.5, 0.08, 0.9), ring(0.56, 0.12, 0.8), ring(0.72, 0.155, 0.78), ring(0.84, 0.195, 0.78), ring(0.9, 0.11, 0.85)], [tones, tones, tones, tones])
    for z in (0.2, 0.32, 0.44): w.band(z, 0.042, 0.035, 'brass')
    w.band(0.9, 0.1, 0.05, 'brass', sides=12); w.ball((0, 0, 0.93), (0.07, 0.07, 0.04), 'steel', sides=8); w.wrap(-0.24, 0.12, 0.042, 'leatherdark', 'soot', turns=6)

@weapon
def sequoia_hammer(w):  # the Sequoia Hammer: a tall ribbed barrel of a head in bark-brown plates and grey studs, across a ringed haft
    w.haft(-0.32, 0.66, 0.038, 'wood')
    drum(w, (0, 0, 0.7), 0.135, 0.27, 'bark', bands=(-0.23, 0.0, 0.23), metal='grey', swell=1.05, end='woodlight')
    for x in (-0.115, 0.115): around(8, lambda c, s, k: w.ball((x, c * 0.14, 0.7 + s * 0.14), 0.027, 'steel', sides=6, rings=4))
    for z in (-0.3, 0.1, 0.2, 0.46): w.band(z, 0.044, 0.04, 'woodlight')
    w.wrap(-0.24, 0.05, 0.043, 'leather', 'leatherdark', turns=5)

@weapon
def volcanic_hammer(w):  # the Volcanic Hammer: a black-green iron block, a red chevron burnt in it, an open diamond for a pommel
    w.haft(-0.28, 0.86, 0.036, 'rust', grain=False)
    w.box((0, 0, 0.7), (0.23, 0.125, 0.15), (0x343a36, 'm'), (0x545c56, 'm'), bev=0.45); w.box((0, 0, 0.89), (0.08, 0.07, 0.04), 'redmetal', 'copper', bev=0.4)
    for y in (-0.127, 0.127): two(lambda s, f: w.plate(f([(0.0, 0.62), (0.12, 0.79), (0.2, 0.79), (0.2, 0.76), (0.14, 0.76), (0.0, 0.565)]), t=0.012, inset=0.01, col='gemred', edge='orange', y=y))
    for z in (0.02, 0.1, 0.3, 0.52): w.band(z, 0.041, 0.04, 'steel' if z < 0.2 else 'redmetal')
    w.wrap(-0.24, 0.0, 0.041, 'leatherdark', 'soot', turns=5)
    w.tube([(0, 0, -0.27), (0.075, 0, -0.35), (0, 0, -0.43), (-0.075, 0, -0.35), (0, 0, -0.27)], 0.022, 'dark', sides=5)

# ── Daggers ───────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def webfang(w):  # the Venom Web Fang: a brown-white fang hooked over at its tip, held in a green claw
    o = smooth([(-0.05, 0.06, 1), (-0.05, 0.3), (0.0, 0.5), (0.13, 0.63), (0.27, 0.62, 1), (0.19, 0.5), (0.12, 0.32), (0.07, 0.06, 1)], 4, closed=True)
    w.plate(o, t=0.034, inset=0.04, col=(0x9a7a6a, 'c'), edge=(0xf0ead8, 'c'), cut=lambda x, z: x < 0.0 or z > 0.4)
    two(lambda s, f: w.horn([(0.03 * s, 0, 0.0), (0.1 * s, 0, 0.05), (0.09 * s, -0.01, 0.17)], 0.034, 'green', 'g_fel'))
    w.horn([(0, -0.03, 0.02), (0, -0.07, 0.08), (0.01, -0.04, 0.19)], 0.026, 'green', 'g_fel'); w.ball((0, 0, 0.03), (0.06, 0.05, 0.045), 'green'); shank(w, 'moss', 'green', 'green')

@weapon
def hook_dagger(w):  # the Hook Dagger: a yellowed curved blade broadening to a clipped, hooked tip, cord round its neck
    o = smooth([(-0.045, 0.08, 1), (-0.05, 0.35), (0.0, 0.62), (0.16, 0.8, 1), (0.17, 0.62), (0.12, 0.42, 1), (0.08, 0.34), (0.055, 0.08, 1)], 4, closed=True)
    w.plate(o, t=0.024, inset=0.035, col=(0xb89c50, 'm'), edge='palegold')
    w.wrap(0.0, 0.12, 0.05, 'cord', 'tan', turns=3); shank(w, 'leather', 'leatherdark', 'boneold')

@weapon
def battle_knife(w):  # the Battle Knife: a copper-stained cleaver of a knife, its point swept up, a red-wound neck
    o = smooth([(-0.05, 0.06, 1), (-0.055, 0.4), (-0.03, 0.7), (0.09, 0.86, 1), (0.1, 0.62), (0.115, 0.36), (0.065, 0.06, 1)], 4, closed=True)
    w.plate(o, t=0.026, inset=0.045, col=(0xa86a44, 'm'), edge='bright', cut=lambda x, z: x > 0.05 or z > 0.7, dull='rust')
    w.box((0, 0, 0.04), (0.085, 0.045, 0.026), 'brass', 'palegold', bev=0.5); shank(w, 'red', 'crimson', 'brass')

@weapon
def cross_dagger(w):  # the Cross Dagger: a leaf of pale steel shouldered over a thin gold cross, its ends drawn to points
    w.blade([(0.08, .05), (0.24, .06), (0.42, .115), (0.52, .11), (0.8, 0)], (0xbcd0c4, 'm'), 'bright', core=(0x7c9a8c, 'm'), t=0.028, core_w=0.2, edge_w=0.3)
    two(lambda s, f: w.spike((0, 0, 0.05), (s, 0, 0.0), 0.2, 0.036, 'gold', 'palegold', sides=6)); w.box((0, 0, 0.05), (0.05, 0.045, 0.035), 'gold', 'palegold', bev=0.4); shank(w, 'oldgold', 'bronze', 'gold', size=0.05)

@weapon
def deadly_kris(w):  # the Deadly Kris: a spearpoint of white steel with a blue channel, a winged silver guard, a blue grip
    w.blade([(0.09, .06), (0.2, .08), (0.26, .065), (0.44, .095), (0.6, .075), (0.86, 0)], 'white', 'bright', core='gemblue', t=0.03, core_w=0.16, edge_w=0.32)
    two(lambda s, f: w.horn([(0, 0, 0.05), (0.09 * s, 0, 0.04), (0.16 * s, 0, 0.1), (0.13 * s, 0, 0.18)], 0.034, 'steel', 'bright')); w.box((0, 0, 0.05), (0.045, 0.045, 0.04), 'steel', 'bright', bev=0.4)
    shank(w, 'blue', 'navy', 'steel', size=0.05)

# ── Two-handed swords ─────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def merc_sword(w):  # the Merc Sword: a plain straight blade from a square steel shoulder, a stubby guard, a brown grip
    w.blade([(0.12, .13), (0.24, .13), (0.28, .095), (1.4, .085), (1.74, 0)], 'steel', 'bright', core='white', t=0.034, core_w=0.16)
    w.box((0, 0, 0.1), (0.17, 0.055, 0.045), 'grey', 'steel', bev=0.4); long(w, 'leather', 'leatherdark', 'grey')

@weapon
def espadon(w):  # the Espadon: a broad fullered blade, steel horns to its guard, a green grip
    w.blade([(0.12, .1), (0.3, .125), (0.9, .115), (1.5, .1), (1.86, 0)], 'steel', 'bright', core='grey', t=0.036, core_w=0.3)
    two(lambda s, f: w.horn([(0, 0, 0.08), (0.14 * s, 0, 0.06), (0.24 * s, 0, 0.12), (0.26 * s, 0, 0.22)], 0.048, 'steel', 'bright')); w.box((0, 0, 0.09), (0.07, 0.06, 0.055), 'brass', 'palegold', bev=0.4); long(w, 'teal', 'tealdark', 'steel')

@weapon
def long_falx(w):  # the Dacian Falx: a long slender blade, straight and then bowing up to its point, a two-hand oak grip
    o = smooth([(-0.06, 0.1, 1), (-0.08, 0.6), (-0.09, 1.1), (0.0, 1.55), (0.22, 1.9, 1), (0.1, 1.5), (0.03, 1.1), (0.05, 0.6), (0.06, 0.1, 1)], 4, closed=True)
    w.plate(o, t=0.03, inset=0.045, col='steel', edge='bright')
    w.band(0.07, 0.085, 0.045, 'brass', sides=12); w.band(0.12, 0.06, 0.05, 'steel', sides=10); long(w, 'woodlight', 'wood', 'brass')

@weapon
def moonsteel_broadsword(w):  # the Moonsteel Broadsword: a great wide white blade, a guard of two swept bone-pale arms, a brown grip
    w.blade([(0.16, .135), (0.5, .14), (1.4, .125), (1.62, .1), (1.88, 0)], 'white', 'bright', core='ice', t=0.036, core_w=0.12, edge_w=0.36)
    two(lambda s, f: w.plate(f(smooth([(0, 0.04, 1), (0.14, 0.03), (0.3, 0.1, 1), (0.32, 0.2, 1), (0.16, 0.16), (0, 0.2, 1)], 3)), t=0.052, inset=0.025, col='palegold', edge='white', eth=0.02))
    w.gem((0, -0.055, 0.11), 0.03, 'gemblue', 'gold'); long(w, 'wood', 'leather', 'palegold')

@weapon
def dark_zweihander(w):  # the Zweihander: a slab of grey steel, a spiked guard and pommel of dark green iron
    g = C((0x3c5a48, 'm')); w.blade([(0.16, .12), (0.34, .125), (1.5, .115), (1.92, 0)], (0x9ab0ac, 'm'), 'bright', core='grey', t=0.038, core_w=0.2)
    w.box((0, 0, 0.1), (0.12, 0.08, 0.085), g, g * 1.5, bev=0.35)
    two(lambda s, f: (w.spike((0.1 * s, 0, 0.1), (s, 0, -0.1), 0.18, 0.06, g, g * 1.6, sides=6), w.spike((0.07 * s, 0, 0.16), (0.7 * s, 0, 1), 0.14, 0.04, g, g * 1.6, sides=5)))
    w.wrap(-0.46, 0.03, 0.04, g * 0.8, 'soot', turns=9); w.ball((0, 0, -0.52), (0.085, 0.07, 0.085), g, sides=8, top=g * 1.5); w.spike((0, 0, -0.58), (0, 0, -1), 0.12, 0.045, g, g * 1.6)

# ── Two-handed axes ───────────────────────────────────────────────────────────────────────────────────────────────────
def poll(w, col, top, metal, a, b=None, low=-0.6): w.haft(low, top, 0.043, col); w.wrap(-0.44, -0.06, 0.047, a, b, turns=6); w.pommel(low - 0.03, 0.062, metal)
@weapon
def copper_battleaxe(w):  # the Copper Battle Axe: a tall single blade, copper by the socket and pale at its deep curved edge
    poll(w, 'woodlight', 1.4, 'copper', 'blue', 'navy')
    w.plate(smooth([(-0.05, 1.32, 1), (0.16, 1.34), (0.38, 1.46, 1), (0.52, 1.2), (0.54, 0.84, 1), (0.32, 0.92), (0.16, 0.98), (-0.05, 0.98, 1)], 3, closed=True), t=0.04, inset=0.09, col='copper', edge='bright', cut=lambda x, z: x > 0.36)
    for z in (0.94, 1.36): w.band(z, 0.052, 0.07, 'brass')
    for z in (-0.02, 0.34): w.band(z, 0.05, 0.05, 'brass')

@weapon
def bearded_axe(w):  # the Bearded Axe: a brass-gold blade, square above and torn into teeth all down its beard
    poll(w, 'cloth', 1.42, 'brass', 'green', 'moss'); k = (0xb8a070, 'm')
    w.plate([(-0.05, 1.4), (0.22, 1.38), (0.4, 1.44), (0.52, 1.52), (0.5, 1.3), (0.47, 1.12), (0.42, 1.06), (0.42, 0.94), (0.35, 0.94), (0.33, 0.82), (0.26, 0.86), (0.2, 0.74), (0.13, 0.98), (-0.05, 1.02)], t=0.038, inset=0.06, col=k, edge='bright', cut=lambda x, z: x > 0.3 or z < 0.95)
    w.box((0, 0, 1.21), (0.065, 0.06, 0.2), k, 'palegold', bev=0.4); w.spike((0, 0, 1.4), (0, 0, 1), 0.12, 0.05, 'brass', 'palegold', sides=6)

@weapon
def twin_battleaxe(w):  # the Battle Axe: a pair of matching steel half moons, a nick at each horn, on a pale steel haft
    poll(w, 'grey', 1.46, 'brass', 'blue', 'navy')
    def side(s, f): w.plate(f([(0.03, 1.08), (0.16, 1.05), (0.24, 0.96), (0.22, 0.86), (0.36, 0.78), (0.35, 0.88), (0.48, 0.92), (0.54, 1.18), (0.48, 1.44), (0.35, 1.48), (0.36, 1.58), (0.22, 1.5), (0.24, 1.4), (0.16, 1.31), (0.03, 1.28)]), t=0.04, inset=0.075, col=(0xc0c4c0, 'm'), edge='bright', cut=lambda x, z: abs(x) > 0.3)
    two(side); w.band(1.18, 0.058, 0.24, 'steel', fat=1.2)
    for z in (0.95, 1.4): w.band(z, 0.05, 0.05, 'brass')
    w.band(1.47, 0.045, 0.06, 'brass')

@weapon
def midnight_axe(w):  # the Midnight Axe: a black-bound haft, a dark head whose pale jagged blade spreads like a bat's wing
    poll(w, 'wooddark', 1.46, 'grey', 'leatherdark', 'soot')
    o = [(0.02, 1.36), (0.2, 1.4), (0.36, 1.56), (0.52, 1.66), (0.49, 1.42), (0.58, 1.22), (0.5, 1.02), (0.52, 0.74), (0.34, 0.92), (0.2, 1.02), (0.02, 1.02)]
    w.plate(o, t=0.036, inset=0.055, col=(0xc8c890, 'm'), edge='bright', cut=lambda x, z: x > 0.3)
    w.plate([(-0.08, 1.0), (0.08, 1.02), (0.16, 1.12), (0.27, 1.08), (0.19, 1.18), (0.28, 1.27), (0.16, 1.28), (0.08, 1.38), (-0.08, 1.4), (-0.11, 1.2)], t=0.056, inset=0.03, col='dark', edge='grey', eth=0.02)
    w.spike((0, 0, 1.44), (0, 0, 1), 0.22, 0.045, 'grey', 'bright', sides=6)
    for z in (0.3, 0.55, 0.8): w.band(z, 0.05, 0.05, 'grey')

@weapon
def silveredged_axe(w):  # the Silver-Edged Axe: a tall silver sheet marked with violet runes, its beard running out to a barbed point
    poll(w, 'wood', 1.5, 'steel', 'blue', 'navy')
    w.plate(smooth([(-0.08, 1.46, 1), (0.1, 1.42), (0.3, 1.52, 1), (0.34, 1.28), (0.44, 1.0), (0.66, 0.84, 1), (0.5, 0.72, 1), (0.52, 0.54, 1), (0.3, 0.6), (0.1, 0.78), (0.02, 0.98), (-0.08, 1.04, 1)], 3, closed=True), t=0.036, inset=0.05, col=(0xc4c8d4, 'm'), edge='bright')
    for x, z, r in ((0.14, 1.28, 0), (0.2, 1.08, 20), (0.28, 0.88, 35)):
        for y in (-0.034, 0.034): w.plate(move([(-0.05, -0.05), (-0.02, 0.0), (-0.05, 0.05), (0.02, 0.02), (0.05, 0.05), (0.03, 0.0), (0.05, -0.05), (0.0, -0.02)], x=x, z=z, rot=r), t=0.008, inset=0.008, col=(0x5c48a8, 'm'), edge='purple', y=y)
    for z in (1.06, 1.42): w.band(z, 0.055, 0.06, 'steel')
    w.band(-0.02, 0.05, 0.05, 'steel')

# ── Two-handed maces ──────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def gnoll_warclub(w):  # the Heavy Gnoll War Club: a pale club swelling to a hooped steel bulb, a short blue point
    w.tube([(0, 0, -0.6), (0, 0, 0.3), (0, 0, 0.95), (0, 0, 1.14)], [0.042, 0.046, 0.06, 0.1], 'ash')
    w.ball((0, 0, 1.24), (0.18, 0.18, 0.17), 'steel', sides=10, rings=6, top=C('bright'))
    for z, q in ((1.08, 0.09), (1.2, 0.18), (1.32, 0.155)): w.band(z, q, 0.055, 'brass', sides=12, fat=1.1)
    w.spike((0, 0, 1.36), (0, 0, 1), 0.2, 0.08, 'blued', 'bright', sides=6); w.wrap(-0.45, -0.05, 0.05, 'leather', turns=6); w.band(-0.6, 0.045, 0.08, 'brass')
    for z in (0.3, 0.62): w.band(z, 0.052, 0.05, 'brass')

@weapon
def solid_maul(w):  # the Solid Iron Maul: a red-brown drum studded and banded in black iron, a long dark haft in a copper cap
    w.haft(-0.6, 1.24, 0.044, 'wooddark', taper=1.0)
    drum(w, (0, 0, 1.24), 0.17, 0.33, (0x9a5a40, 'c'), bands=(-0.13, 0.13), metal='dark', swell=1.04)
    for x in (-0.24, 0.24): around(6, lambda c, s, k: w.ball((x, c * 0.17, 1.24 + s * 0.17), 0.03, 'brass', sides=6, rings=4))
    w.wrap(-0.45, 0.1, 0.048, 'leatherdark', 'soot', turns=8); w.band(-0.6, 0.048, 0.14, 'copper'); w.band(0.42, 0.048, 0.06, 'grey'); w.band(1.02, 0.05, 0.08, 'copper')

@weapon
def barons_baton(w):  # the Baron's Baton: a slim club, its white-steel head squared off and studded with pyramids between gold collars
    w.haft(-0.6, 1.0, 0.042, 'wood', taper=1.1)
    w.box((0, 0, 1.24), (0.12, 0.12, 0.16), 'steel', 'bright', bev=0.3)
    around(4, lambda c, s, k: [pyramid(w, (c * 0.115, s * 0.115, z), (c, s, 0), 0.085, 0.095, 'steel', 'white') for z in (1.16, 1.32)])
    for z, q in ((1.02, 0.075), (1.08, 0.115), (1.41, 0.115)): w.band(z, q, 0.055, 'gold', sides=10, fat=1.15)
    w.band(1.46, 0.08, 0.05, 'palegold', sides=10); w.wrap(-0.45, 0.0, 0.046, 'cloth', 'gold', turns=6); w.band(-0.6, 0.05, 0.1, 'gold')

@weapon
def rock_pulverizer(w):  # the Rock Pulverizer: a huge eight-sided block of grey stone in steel, a banded spike over it, a haft of rings
    w.haft(-0.6, 1.2, 0.044, 'dark', grain=False)
    drum(w, (0, 0, 1.24), 0.235, 0.36, (0x8a8078, 'c'), sides=8, swell=1.0, end='steel')
    for x in (-0.31, 0.31): w.band(1.24, 0.235, 0.09, 'steel', sides=8, at=(x, 0), axis='x', fat=1.07)
    w.spike((0, 0, 1.46), (0, 0, 1), 0.24, 0.07, 'grey', 'steel', sides=8); w.band(1.52, 0.055, 0.035, 'dark')
    for k in range(9): w.band(0.2 + 0.1 * k, 0.045, 0.05, 'steel' if k % 2 else 'grey', fat=1.3)
    w.wrap(-0.46, 0.08, 0.048, 'leather', 'leatherdark', turns=8); w.pommel(-0.63, 0.065, 'steel')

@weapon
def demon_smasher(w):  # the Demon Smasher: a red-brown iron head bound in brass, thorned round its face, a long point below
    w.haft(-0.5, 1.2, 0.043, 'crimson'); w.box((0, 0, 1.24), (0.17, 0.14, 0.25), (0x6e2c24, 'm'), (0x94503a, 'm'), bev=0.6)
    w.box((0, 0, 1.02), (0.12, 0.11, 0.04), 'brass', 'palegold', bev=0.4)
    for x, z in ((0.16, 1.38), (-0.16, 1.38), (0.16, 1.12), (-0.16, 1.12)): w.spike((x, 0, z), (1 if x > 0 else -1, 0, (z - 1.24) * 2.5), 0.15, 0.05, 'brass', 'palegold', sides=5)
    for x in (-0.09, 0.09): w.spike((x, 0, 1.47), (x * 5, 0, 1), 0.15, 0.045, 'brass', 'palegold', sides=5)
    for y in (-0.142, 0.142): w.plate(both([(0, 1.1), (0.07, 1.2), (0.05, 1.32), (0, 1.38)]), t=0.012, inset=0.015, col=(0x8a4a38, 'm'), edge='bronze', y=y)
    w.wrap(-0.4, -0.02, 0.047, 'leather', 'leatherdark', turns=6); w.band(0.98, 0.05, 0.09, 'brass'); w.box((0, 0, -0.5), (0.065, 0.065, 0.06), 'brass', 'palegold', bev=0.4); w.spike((0, 0, -0.55), (0, 0, -1), 0.22, 0.05, 'brass', 'bright', sides=6)

# ── Polearms ──────────────────────────────────────────────────────────────────────────────────────────────────────────
def pole(w, col, a, b, metal, top=1.55, foot=True):
    w.haft(-1.0, top, 0.034, col); w.wrap(-0.95, -0.6, 0.038, a, b, turns=6); w.band(-0.58, 0.036, 0.05, metal); w.wrap(-0.2, 0.22, 0.038, 'leather', turns=6)
    if foot: w.ball((0, 0, -1.02), (0.06, 0.06, 0.06), metal, sides=8); w.spike((0, 0, -1.04), (0, 0, -1), 0.1, 0.045, metal, 'bright', sides=6)
@weapon
def mire_spear(w):  # the Muckdweller Spear: a yellowed leaf from a swept bone collar, on a honey-coloured pole
    pole(w, 'ash', 'leatherdark', 'soot', 'boneold'); w.blade([(1.6, .05), (1.72, .075), (2.0, .06), (2.28, 0)], (0xd8c49a, 'm'), 'white', t=0.032, edge_w=0.36)
    two(lambda s, f: w.horn([(0, 0, 1.58), (0.1 * s, 0, 1.56), (0.17 * s, 0, 1.48)], 0.042, 'boneold', 'bone')); w.band(1.52, 0.042, 0.1, 'boneold')

@weapon
def minuteman_pike(w):  # the Minuteman Pike: a long thin steel needle over a flared collar, an ash pole
    pole(w, 'woodlight', 'navy', 'soot', 'steel'); w.tube([(0, 0, 1.55), (0, 0, 1.68), (0, 0, 2.42)], [0.04, 0.055, 0], ['steel', 'bright', 'bright'], sides=4)
    ring = lambda z, q: [V((math.cos(math.pi * k / 5) * q, math.sin(math.pi * k / 5) * q * 0.6, z)) for k in range(10)]
    w.loft([ring(1.5, 0.04), ring(1.53, 0.17), ring(1.58, 0.15), ring(1.66, 0.045)], [C('grey'), C('bright'), C('steel')])

@weapon
def nether_trident(w):  # the Nether Trident: three thin tines, the outer two bent square and barbed, all blue-grey steel
    pole(w, 'steel', 'dark', 'black', 'blued'); w.band(1.52, 0.045, 0.12, 'blued')
    w.blade([(1.6, .025), (2.0, .022), (2.06, .055), (2.36, 0)], 'blued', 'bright', t=0.026)
    def side(s, f): w.plate(f([(0.0, 1.6), (0.16, 1.56), (0.3, 1.74), (0.22, 2.0), (0.33, 1.98), (0.24, 2.26), (0.15, 2.02), (0.2, 1.74), (0.12, 1.66), (0.0, 1.7)]), t=0.026, inset=0.022, col='blued', edge='bright')
    two(side)

@weapon
def irontree_spear(w):  # the Irontree Spear: a grey-green iron fan of a head, a leaf in the middle and a barbed wing each side, a red pole
    g = (0x7c948c, 'm'); pole(w, 'redmetal', 'crimson', 'leatherdark', 'grey')
    w.plate(both(smooth([(0, 1.66, 1), (0.11, 1.74), (0.13, 1.98), (0.07, 2.2), (0, 2.42, 1)], 3)), t=0.034, inset=0.04, col=g, edge='bright', inner='tealdark', inner_w=0.02)
    def side(s, f): w.plate(f(smooth([(0.03, 1.62, 1), (0.15, 1.6), (0.24, 1.42), (0.36, 1.36, 1), (0.34, 1.56), (0.38, 1.76), (0.32, 2.02, 1), (0.25, 1.8), (0.14, 1.74), (0.03, 1.78, 1)], 3, closed=True)), t=0.034, inset=0.04, col=g, edge='bright', cut=lambda x, z: abs(x) > 0.2)
    two(side); w.ball((0, 0, 1.66), (0.07, 0.06, 0.08), 'grey', sides=8); w.wrap(1.38, 1.56, 0.042, 'green', 'moss', turns=3)
    around(3, lambda c, s, k: w.feather((c * 0.035, s * 0.035, 1.4), (c, s, -1.4), 0.2, 0.03, 'green', 'moss'), 0.5); w.band(-0.3, 0.036, 0.06, 'grey')

@weapon
def huntmasters_halberd(w):  # the Huntmaster's Halberd: a notched silver blade, red stones in a thorned collar, a second small blade at the foot
    pole(w, 'steel', 'teal', 'tealdark', 'steel', foot=False)
    w.blade([(1.62, .06), (1.74, .1), (1.8, .07), (1.92, .105), (1.98, .075), (2.1, .09), (2.52, 0)], 'steel', 'bright', core='grey', t=0.034, core_w=0.22)
    def side(s, f): w.horn([(0.03 * s, 0, 1.56), (0.17 * s, 0, 1.6), (0.24 * s, 0, 1.76)], 0.05, 'grey', 'bright'); w.horn([(0.04 * s, 0, 1.52), (0.15 * s, 0, 1.48), (0.19 * s, 0, 1.36)], 0.036, 'grey', 'bright')
    two(side); w.ball((0, 0, 1.56), (0.09, 0.075, 0.1), 'grey', sides=8, top=C('steel')); w.gem((0, -0.07, 1.56), 0.042, 'g_red', 'steel')
    w.blade([(-1.02, .03), (-1.12, .06), (-1.4, 0)], 'steel', 'bright', t=0.03); w.band(-0.99, 0.036, 0.07, 'grey')

# ── Staves ────────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def medicine_staff(w):  # the Medicine Staff: a yellow-green cane, wound halfway up, a hooked wooden claw at its head
    c = (0xc8c08c, 'c'); w.haft(-0.88, 1.2, 0.034, c, taper=1.05)
    for pts in ([(0, 0, 1.16), (0.08, 0, 1.26), (0.2, 0, 1.28), (0.27, 0, 1.17)], [(0, 0, 1.18), (-0.07, 0, 1.3), (-0.04, 0, 1.44)], [(0, 0, 1.1), (-0.1, 0, 1.12), (-0.17, 0, 1.04)]): w.horn(pts, 0.05, 'wood', 'woodlight')
    w.ball((0, 0, 1.18), 0.062, 'wood', sides=8)
    for z in (-0.86, 0.55, 0.7, 0.95): w.band(z, 0.038, 0.07, 'moss')
    w.wrap(-0.14, 0.24, 0.04, 'moss', 'leather', turns=6); w.wrap(0.56, 0.7, 0.04, 'green', 'moss', turns=3)

@weapon
def magician_staff(w):  # the Magician Staff: a white pole banded in violet and blue, a rose crystal at either end
    shaft(w, 'white', top=1.12, bands=(-0.72, -0.5, 0.5, 0.74, 1.0), metal='purple', a='blue', b='navy', foot=None)
    w.band(1.1, 0.045, 0.09, 'lilac'); w.crystal((0, 0, 1.12), (0, 0, 1), 0.38, 0.075, 'g_pink', 'g_white', sides=6); w.band(-0.85, 0.042, 0.08, 'lilac'); w.crystal((0, 0, -0.86), (0, 0, -1), 0.24, 0.055, 'g_pink', 'g_white', sides=6)

@weapon
def monks_staff(w):  # the Monk's Staff: a red lacquered pole, gold caps and knotted gold rings
    w.haft(-1.0, 1.4, 0.036, (0x8a2a1e, 'c'), taper=1.0)
    for z0, z1 in ((-1.02, -0.86), (1.26, 1.42)): w.haft(z0, z1, 0.047, 'gold', grain=False, taper=1.0); w.band(z0 + (z1 - z0) * 0.5, 0.05, 0.05, 'palegold')
    for z in (-0.55, -0.2, 0.42, 0.78): w.band(z, 0.044, 0.07, 'gold', fat=1.4); w.band(z + 0.07, 0.04, 0.035, 'palegold'); w.band(z - 0.07, 0.04, 0.035, 'palegold')
    w.wrap(-0.1, 0.32, 0.041, 'tan', 'leather', turns=6)

@weapon
def solstice_staff(w):  # the Solstice Staff: a steel pole sleeved in blue, a gold crescent moon standing on its head
    shaft(w, 'steel', top=1.16, bands=(-0.62, -0.28, 0.4, 0.72, 1.12), a='blue', b='navy', foot='gold')
    w.haft(0.42, 0.7, 0.04, 'blue', grain=False, taper=1.0)
    o = arc(0, 1.42, 0.24, 135, 405, 16) + arc(0.0, 1.5, 0.175, 395, 145, 14); w.plate(o, t=0.04, inset=0.028, col='gold', edge='palegold'); w.ball((0, 0, 1.18), 0.055, 'gold', sides=8)

@weapon
def magus_staff(w):  # the Magus Long Staff: a black pole breaking into prongs, a great blue-green crystal and small ones round it
    shaft(w, 'dark', top=1.1, bands=(-0.6, 0.42, 0.7, 1.04), metal='steel', a='tealdark', b='soot', foot='spike'); w.crystal((0, 0, 1.14), (0, 0, 1), 0.52, 0.105, 'g_teal', 'g_blue', sides=6, base=0.5)
    around(4, lambda c, s, k: (w.horn([(c * 0.02, s * 0.02, 1.04), (c * 0.15, s * 0.15, 1.12), (c * 0.19, s * 0.19, 1.24)], 0.03, 'dark', 'steel'), w.crystal((c * 0.19, s * 0.19, 1.2), (c * 0.25, s * 0.25, 1), 0.2, 0.038, 'g_green', 'g_teal')), 0.3)

# ── Wands ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def briar_wand(w):  # the Shadow Wand: a crooked red-brown twig, its thick end curled into a knot
    k = C((0x9a5030, 'c')); knot = smooth([(0.015, -0.17), (0.05, -0.2), (0.03, -0.25), (-0.04, -0.245), (-0.075, -0.17), (-0.035, -0.08), (0.0, 0.05), (0.03, 0.2), (-0.02, 0.36), (0.03, 0.5), (0.0, 0.66), (0.045, 0.78)], 2); n = len(knot)
    w.tube([(x, 0, z) for x, z in knot], [0.024 + 0.03 * min(1, i / 5) - max(0, i - 6) / (n - 7) * 0.05 for i in range(n)], [[k * q for q in (1.05, 0.72, 1.18, 0.78, 1.1, 0.7)]] * n, sides=6, blend=True)
def tipped(w, a, b, metal, col, stone, tip, r=0.055, L=0.26, rings=2):
    """The wands of most of WoW's levels: a bound handle, a thin rod, collars and one big faceted stone."""
    rod(w, a, b, metal, col, top=0.4); w.pommel(-0.24, 0.042, metal)
    for k in range(rings): w.band(0.42 + 0.05 * k, 0.034 + 0.008 * k, 0.035, metal, fat=1.35)
    w.haft(0.38, 0.44 + 0.05 * rings, 0.03, metal, grain=False, taper=1.0); w.crystal((0, 0, 0.4 + 0.05 * rings), (0, 0, 1), L, r, stone, tip, sides=6, base=0.75)
@weapon
def opaque_wand(w): tipped(w, 'leather', 'leatherdark', 'grey', 'tealdark', 'g_white', 'g_white')  # the Opaque Wand: green-black, a white arrowhead
@weapon
def dire_wand(w): tipped(w, 'violet', 'navy', 'brass', 'black', 'g_yellow', 'g_fire', r=0.05, L=0.22, rings=3)  # the Dire Wand: dark violet, an amber point
@weapon
def greatermystic_wand(w):  # the Greater Mystic Wand: white and gold, three collars, a broad amber stone
    tipped(w, 'cloth', 'boneold', 'gold', 'white', 'g_yellow', 'g_white', r=0.072, L=0.24, rings=3)
@weapon
def lunar_wand(w):  # the Lunar Wand: a pale green rod, a round moon in a ring of violet sparks
    rod(w, 'moss', 'leather', 'palegold', (0xc8d0a8, 'c'), top=0.4); w.pommel(-0.24, 0.042, 'palegold'); w.band(0.43, 0.045, 0.05, 'palegold', fat=1.4)
    w.ball((0, 0, 0.55), 0.105, (0xffe8c8, 'g'), sides=10, rings=7, top=C('g_white'))
    around(8, lambda c, s, k: w.spike((c * 0.1, 0, 0.55 + s * 0.1), (c, 0, s), 0.075 if k % 2 else 0.11, 0.016, 'g_violet', 'g_pink', sides=4))

# ── Bows: WoW gives most of its plain ones a few shapes in many woods ─────────────────────────────────────────────────
def ranger(w, wood, metal, light, a, b, half=0.86):
    """The rangers' bow (Farstrider's Forest, Thalassian Recruit's, Sentinel's Night): one smooth deep curve, a flared metal leaf at each tip, winged collars at the grip."""
    p = limb(half, 0.42, 0.0); k = C(wood); bow(w, p, [0.05, 0.052, 0.05, 0.046, 0.042, 0.037, 0.032, 0.026, 0.02], [k * (0.9 + 0.05 * i) for i in range(8)], at=-1)
    for s in (1, -1):
        x, y, z = p[-1]; w.horn([(x * s * 0.94, y - 0.03, 0), ((x + 0.05) * s, y + 0.05, 0), ((x + 0.02) * s, y + 0.2, 0)], 0.05, metal, light, squash=0.6); w.horn([(x * s, y, 0), ((x + 0.12) * s, y - 0.0, 0), ((x + 0.17) * s, y + 0.08, 0)], 0.036, metal, light, squash=0.6)
        w.horn([(0.11 * s, 0.01, 0), (0.17 * s, -0.045, 0), (0.29 * s, -0.035, 0)], 0.05, metal, light, squash=0.8); w.band(0, 0.055, 0.05, metal, at=(0.12 * s, 0), axis='x')
    grip(w, 0.045, a, b)
@weapon
def foresters_bow(w): ranger(w, (0x4e8a5a, 'c'), 'gold', 'palegold', 'leather', 'leatherdark')  # the Farstrider's Forest Bow
@weapon
def recruits_bow(w): ranger(w, (0xa8482e, 'c'), 'gold', 'palegold', 'wood', 'leatherdark')  # the Thalassian Recruit's Bow
@weapon
def broad_recurve(w):  # the Huntsman's Recurve Bow: broad flat pale limbs carved from one plank, bone nocks tied on, plain
    p = limb(0.98, 0.3, 0.1); k = C((0xd8c4b0, 'c')); bow(w, p, [0.05, 0.075, 0.085, 0.08, 0.07, 0.06, 0.05, 0.04, 0.026], [[k * q for q in (1.08, 0.84, 1.0, 0.78, 0.96, 0.88, 1.1)]] * 8, squash=0.42)
    for s in (1, -1):
        for i in (6, 7): w.band(0, 0.052 if i == 6 else 0.042, 0.035, 'cloth', at=(p[i][0] * s, 0), y=p[i][1], axis='x', fat=1.2)
        w.box((p[-1][0] * s, p[-1][1], 0), (0.03, 0.05, 0.03), 'boneold', 'bone', bev=0.4)
    grip(w, 0.052, 'tan', 'leather', half=0.11)
@weapon
def nightwatch_bow(w): ranger(w, (0x5e5050, 'c'), 'steel', 'bright', 'violet', 'navy', half=0.9)  # the Sentinel's Night Bow
@weapon
def silver_ranger_bow(w): ranger(w, (0xd8dce0, 'm'), 'steel', 'bright', 'teal', 'tealdark', half=0.94)  # the Silver Ranger's Shortbow

# ── Crossbows ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def boltshot(w, metal, light, bolt, stone):
    """The Pyrewood Rebel's and Gilneas Loyalist's Boltshot: a carved dark stock, a prow of metal fangs, short barbed limbs."""
    p = xbow(w, 'wood', metal, light, half=0.5, sweep=0.24, front=-0.95, thick=0.062, wood_edge='woodlight', bolt=bolt)
    for s in (1, -1):
        for y, L in ((-0.98, 0.26), (-0.86, 0.2), (-0.74, 0.16)): w.horn([(0.05 * s, y + 0.06, 0.03), (0.13 * s, y - 0.02, 0.06), (0.11 * s, y - L, 0.07)], 0.045, metal, light, squash=0.7)
        for i in (1, 2, 3): x, y, z = p[i]; w.spike((x * s, y - 0.02, z), (0.5 * s, -1, 0), 0.12, 0.034, metal, light, sides=4)
        w.horn([(0.03 * s, 0.24, -0.1), (0.06 * s, 0.33, -0.05), (0.03 * s, 0.36, 0.06)], 0.035, metal, light)
    w.box((0, -0.6, 0.0), (0.062, 0.05, 0.066), metal, light, bev=0.4); w.box((0, -0.28, 0.0), (0.06, 0.03, 0.064), metal, light, bev=0.4); w.crystal((0, -0.98, 0.09), (0, -1, 0), 0.26, 0.04, stone, stone)
@weapon
def xbow_loyalist(w): boltshot(w, 'grey', 'bright', 'gemblue', 'g_blue')  # the Gilneas Loyalist Boltshot
@weapon
def xbow_rebel(w): boltshot(w, 'brass', 'palegold', 'gemred', 'g_red')  # the Pyrewood Rebel Boltshot

# ── Shields ───────────────────────────────────────────────────────────────────────────────────────────────────────────
def studs(w, on, pts, r=0.024, col='bright'):
    for x, z in pts: w.ball((x, on(x, z) - 0.03, z), r, col, sides=6, rings=4)
@weapon
def planked_shield(w):  # the Ancient Defender: a bowed oblong of red planks in a broad riveted steel frame
    o = [(-0.4, 0.42), (0, 0.45), (0.4, 0.42), (0.43, 0), (0.4, -0.42), (0, -0.45), (-0.4, -0.42), (-0.43, 0)]; on = face(w, o, 'steel', 'wood', rim_w=0.2, depth=0.025, rim_edge='bright')
    for k in range(5): z = -0.248 + 0.124 * k; lay(w, [(-0.33, z - 0.063), (-0.16, z - 0.063), (0.0, z - 0.063), (0.16, z - 0.063), (0.33, z - 0.063), (0.33, z + 0.063), (0.16, z + 0.063), (0.0, z + 0.063), (-0.16, z + 0.063), (-0.33, z + 0.063)], on, C((0xb4562e, 'c')) * (0.86 + 0.1 * ((k * 3) % 4)), 'rust', inset=0.012, lift=0.022)
    studs(w, lambda x, z: -0.02, [(x, z) for x in (-0.3, -0.1, 0.1, 0.3) for z in (-0.385, 0.385)] + [(x, z) for x in (-0.375, 0.375) for z in (-0.36, -0.2, 0, 0.2, 0.36)])

@weapon
def eagle_shield(w):  # Furen's Favor: a tall coffin of a shield in red, a blue border, a gold eagle spread on white
    o = [(-0.2, 0.56), (0.2, 0.56), (0.4, 0.36), (0.38, -0.2), (0.22, -0.52), (0, -0.6), (-0.22, -0.52), (-0.38, -0.2), (-0.4, 0.36)]; on = face(w, o, (0xb84838, 'm'), (0x5a74c8, 'c'), rim_w=0.14, depth=0.09)
    s = lambda k: [(x * k, z * k) for x, z in o]; lay(w, s(0.72), on, (0xd4d8e4, 'c'), (0x8aa0e0, 'c'), t=0.014)
    wing = [(0.03, -0.02), (0.1, 0.06), (0.24, 0.08), (0.2, 0.15), (0.26, 0.2), (0.17, 0.23), (0.2, 0.32), (0.08, 0.22), (0.02, 0.14)]
    for m in (lambda q: q, turn): lay(w, m(wing), on, 'gold', 'palegold', t=0.03, inset=0.02, lift=0.012); lay(w, m([(0.02, -0.08), (0.12, -0.12), (0.2, -0.06), (0.17, -0.22), (0.08, -0.3), (0.02, -0.22)]), on, 'gold', 'palegold', t=0.028, inset=0.02, lift=0.012)
    lay(w, both([(0, -0.36), (0.05, -0.24), (0.06, -0.06), (0.05, 0.1), (0, 0.2)]), on, 'gold', 'palegold', t=0.045, inset=0.02, lift=0.012)

@weapon
def collection_shield(w):  # the Collection Plate: a plain tall kite of green-grey steel creased down the middle, in a blue frame
    o = [(-0.18, 0.56), (0, 0.6), (0.18, 0.56), (0.38, 0.36), (0.36, -0.28), (0.2, -0.5), (0, -0.62), (-0.2, -0.5), (-0.36, -0.28), (-0.38, 0.36)]; on = face(w, o, 'blue', (0x86a8a8, 'm'), rim_w=0.13, depth=0.13, rim_edge=(0x6c94e0, 'm'))
    lay(w, both([(0, -0.46), (0.012, -0.3), (0.016, 0.3), (0, 0.47)]), on, 'bright', 'white', t=0.016, inset=0.008)

@weapon
def jade_deflector(w):  # the Jade Deflector: a great green beetle's back, ribs running out over it, its lower edge torn
    o = smooth([(-0.32, 0.4), (0, 0.5), (0.32, 0.4), (0.44, 0.12), (0.42, -0.2), (0.3, -0.42, 1), (0.22, -0.36, 1), (0.12, -0.54, 1), (0, -0.42, 1), (-0.12, -0.54, 1), (-0.22, -0.36, 1), (-0.3, -0.42, 1), (-0.42, -0.2), (-0.44, 0.12)], 2, closed=True)
    g = C((0x5c8c34, 'c')); on = face(w, o, g * 0.8, g, rim_w=0.1, depth=0.2, rim_edge=(0xb0cc78, 'c'))
    for a, b in ((0, -0.38), (0.26, -0.26), (-0.26, -0.26), (0.36, 0.06), (-0.36, 0.06)): w.tube([(a * t, on(a * t, 0.38 + (b - 0.38) * t) - 0.01, 0.38 + (b - 0.38) * t) for t in (0.0, 0.3, 0.55, 0.8, 0.95)], [0.02, 0.026, 0.026, 0.02, 0.008], [g * 1.5, (0xd8e4a8, 'c'), (0xd8e4a8, 'c'), g * 1.5], sides=5)

@weapon
def salbac_shield(w):  # the Salbac Shield: a tapering door of orange wood in a gold frame, slatted, great silver studs down it, crossbars standing out behind
    o = [(-0.36, 0.5), (0.36, 0.5), (0.24, -0.5), (-0.24, -0.5)]
    for z in (0.22, -0.24): w.box((0, 0.0, z), (0.46 - (0.22 - z) * 0.18, 0.045, 0.08), (0xc8a878, 'c'), 'cord', bev=0.35)
    on = face(w, o, 'gold', (0x8a3a14, 'c'), rim_w=0.12, depth=0.06, rim_edge='palegold')
    for x0, x1 in ((-0.25, -0.16), (-0.045, 0.045), (0.16, 0.25)): lay(w, [(x0, 0.4), (x0 * 0.72, -0.42), (x1 * 0.72, -0.42), (x1, 0.4)], on, (0xd87a2c, 'c'), 'gold', t=0.03, inset=0.014)
    studs(w, on, [(0, 0.38), (0, 0.0), (0, -0.38)], r=0.052)

@weapon
def ebonhold_buckler(w):  # the Ebonhold Buckler: honey planks laid across in a dark steel frame waisted like an hourglass
    o = [(-0.36, 0.52), (0, 0.55), (0.36, 0.52), (0.38, 0.34), (0.26, 0.24), (0.27, 0.0), (0.38, -0.12), (0.34, -0.42), (0, -0.56), (-0.34, -0.42), (-0.38, -0.12), (-0.27, 0.0), (-0.26, 0.24), (-0.38, 0.34)]
    k = C((0xcc9650, 'c')); on = face(w, o, (0x5a6680, 'm'), k, rim_w=0.13, depth=0.04, rim_edge='steel')
    for z, h in ((0.27, 0.27), (0.13, 0.22), (-0.01, 0.23), (-0.15, 0.29), (-0.29, 0.28)): lay(w, [(-h, z - 0.012), (0, z - 0.012), (h, z - 0.012), (h, z + 0.012), (0, z + 0.012), (-h, z + 0.012)], on, 'leatherdark', 'wood', t=0.012, inset=0.006)
    studs(w, lambda x, z: -0.03, [(-0.32, 0.46), (0.32, 0.46), (-0.33, -0.2), (0.33, -0.2), (0, -0.5)], r=0.028)

@weapon
def overlords_shield(w):  # the Overlord's Shield: a white steel kite edged red, a clenched red fist on it
    o = [(-0.22, 0.52), (0.22, 0.52), (0.42, 0.28), (0.38, -0.2), (0, -0.62), (-0.38, -0.2), (-0.42, 0.28)]; on = face(w, o, 'steel', (0xb43c34, 'c'), rim_w=0.12, depth=0.09, rim_edge='bright')
    s = lambda k: [(x * k, z * k) for x, z in o]; lay(w, s(0.74), on, (0xdcdcd8, 'c'), 'cloud', t=0.014); r = C((0xb83a32, 'c')); D = lambda x, z: on(x, z) - 0.035
    w.box((0, D(0, -0.02), -0.02), (0.15, 0.05, 0.12), r, r * 1.3, bev=0.5); w.box((0.0, D(0, -0.2), -0.21), (0.1, 0.04, 0.09), r * 0.85, r * 1.1, bev=0.4)
    for k in range(4): w.ball((-0.115 + 0.076 * k, D(0, 0.12) - 0.01, 0.13), (0.044, 0.055, 0.075), r * (1.1 - 0.05 * k), sides=7, rings=5)
    w.ball((0.05, D(0, 0) - 0.05, 0.0), (0.12, 0.04, 0.045), r * 1.2, sides=7, rings=5)

@weapon
def bloodlust_buckler(w):  # the Bloodlust Buckler: a black round shield deeply notched above and below, red iron edges, a red boss, tan strokes sweeping round it
    o = [(0.1, 0.25), (0.13, 0.43), (0.32, 0.36), (0.43, 0.15), (0.44, -0.13), (0.33, -0.35), (0.13, -0.44), (0.1, -0.25), (-0.1, -0.25), (-0.13, -0.44), (-0.33, -0.35), (-0.44, -0.13), (-0.43, 0.15), (-0.32, 0.36), (-0.13, 0.43), (-0.1, 0.25)]
    on = face(w, o, (0xa83428, 'm'), (0x2c2624, 'c'), rim_w=0.13, depth=0.06, rim_edge=(0xd86a4c, 'm'))
    for m in (lambda q: q, turn):
        for a0, a1, q in ((14, 66, 0.3), (-66, -14, 0.3), (12, 60, 0.2), (-60, -12, 0.2)): lay(w, m(arc(0, 0, q, a0, a1, 6) + arc(0, 0, q + 0.035, a1, a0, 6)), on, (0xb49a74, 'c'), 'cord', t=0.014, inset=0.01, lift=0.016)
    for m in (lambda q: q, turn): lay(w, m([(0.16, -0.02), (0.33, -0.02), (0.33, 0.02), (0.16, 0.02)]), on, (0xb49a74, 'c'), 'cord', t=0.014, inset=0.01, lift=0.016)
    w.ball((0, -0.075, 0), (0.12, 0.075, 0.12), (0xb83a2c, 'm'), sides=12, rings=7, top=C((0xe07050, 'm'))); w.band(0, 0.115, 0.03, (0x7a2018, 'm'), sides=12, axis='y', y=-0.06, fat=1.15)
