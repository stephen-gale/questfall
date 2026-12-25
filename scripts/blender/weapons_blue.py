# The rare (blue) weapons and shields of levels 11 to 60 that aren't in weapons.py: each after one of World of Warcraft's own rare
# items, from its picture (named beside it; the census and a verdict each: gear_weapons/greens-brief.md on the models branch).
# None is a boss's own (weapons_bosses.py has those). Built by weapons.py, in the same frame as the rest.
import math
from mathutils import Vector as V
from weaponkit import C, mix, smooth, arc, flip, both
from weapons_bosses import turn, two, held, shank, long, shaft, rod, around
from weapons_green import drum, pyramid

B = {}
def weapon(fn): B[fn.__name__] = fn; return fn
def use(**shapes): globals().update(shapes) # (weapons.py's: limb, bow, grip, face, lay)
def cut(w, pts, n=4, **k): w.plate(smooth(pts, n, closed=True), **k)

# ── One-handed swords ─────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def blackwater_cutlass(w):  # Blackwater Cutlass: a broad pale sabre sweeping up to its point, a pale knuckled guard, a black grip
    cut(w, [(-0.045, 0.06, 1), (-0.06, 0.35), (-0.03, 0.7), (0.08, 1.02), (0.32, 1.34, 1), (0.25, 0.98), (0.17, 0.68), (0.09, 0.36), (0.06, 0.06, 1)], t=0.03, inset=0.045, col=(0xc4d2cc, 'm'), edge='white', cut=lambda x, z: x > -0.02 + 0.1 * z * z)
    w.box((0, 0, 0.04), (0.075, 0.06, 0.04), 'boneold', 'bone', bev=0.5); two(lambda s, f: w.ball((0.09 * s, 0, 0.05), 0.045, 'boneold', sides=7, rings=5, top=C('bone')))
    held(w, 'dark', 'black', 'boneold')

@weapon
def phantom_blade(w):  # Phantom Blade: a slim ice-white curve, its root split into long prongs like flame
    cut(w, [(-0.03, 0.1, 1), (-0.05, 0.5), (-0.02, 0.9), (0.08, 1.2), (0.26, 1.46, 1), (0.15, 1.08), (0.08, 0.75), (0.06, 0.45), (0.045, 0.1, 1)], t=0.028, inset=0.034, col='ice', edge='white')
    w.plate(smooth([(-0.012, 0.16, 1), (-0.01, 0.6), (0.06, 1.08, 1), (0.03, 0.6), (0.02, 0.16, 1)], 3, closed=True), t=0.034, inset=0.01, col='g_ice', edge='g_white')
    for s, L, x in ((1, 0.62, 0.17), (-1, 0.46, 0.16)): w.horn([(0.03 * s, 0, 0.08), (x * 0.8 * s, 0, 0.18), (x * s, 0, 0.36), ((x - 0.05) * s, 0, L)], 0.034, 'ice', 'white', squash=0.6)
    w.horn([(0.05, 0, 0.1), (0.1, 0, 0.26), (0.09, 0, 0.46)], 0.026, 'ice', 'white', squash=0.6)
    w.band(0.06, 0.055, 0.06, 'blued'); held(w, 'navy', 'soot', 'blued')

@weapon
def frostguard(w):  # Frostguard: a broad white blade, both its edges bitten into teeth, a channel of blue light down it
    o = [(-0.06, 0.12), (-0.13, 0.26), (-0.08, 0.36), (-0.14, 0.52), (-0.08, 0.6), (-0.13, 0.78), (-0.06, 0.86), (-0.08, 1.02), (0.02, 1.16), (0.24, 1.42), (0.21, 1.2), (0.25, 1.08), (0.17, 1.0), (0.21, 0.82), (0.13, 0.74), (0.18, 0.56), (0.1, 0.48), (0.15, 0.3), (0.06, 0.12)]
    w.plate(o, t=0.034, inset=0.035, col=(0xccd6d8, 'm'), edge='white')
    w.plate(smooth([(-0.03, 0.14, 1), (-0.05, 0.5), (-0.02, 0.86), (0.12, 1.2, 1), (0.11, 0.86), (0.05, 0.5), (0.035, 0.14, 1)], 3, closed=True), t=0.044, inset=0.02, col='g_blue', edge='g_ice')
    for z, x in ((0.34, 0.0), (0.58, 0.005), (0.82, 0.03)):
        for y in (-0.026, 0.026): w.plate([(x - 0.03, z - 0.06), (x, z - 0.02), (x + 0.03, z - 0.06), (x + 0.012, z + 0.03), (x + 0.02, z + 0.08), (x - 0.012, z + 0.03)], t=0.007, inset=0.007, col='g_white', edge='g_white', y=y)
    w.box((0, 0, 0.08), (0.09, 0.06, 0.05), 'steel', 'white', bev=0.4); w.ball((0, 0, 0.1), 0.055, 'g_blue', sides=9); two(lambda s, f: w.spike((0.06 * s, 0, 0.06), (s, 0, -0.4), 0.12, 0.034, 'steel', 'white', sides=4))
    held(w, 'blue', 'navy', 'steel')

@weapon
def dark_iron_reaver(w):  # Dark Iron Reaver: a broad dark violet slab, squared off slanting, its back stepped, runes smouldering down it
    k = (0x4a2c5c, 'm'); o = [(-0.08, 0.12), (-0.15, 0.2), (-0.13, 0.5), (-0.17, 0.56), (-0.15, 0.9), (-0.19, 0.98), (-0.12, 1.2), (0.12, 1.34), (0.19, 1.1), (0.15, 0.7), (0.13, 0.3), (0.08, 0.12)]
    w.plate(o, t=0.04, inset=0.05, col=k, edge=(0x8a5a9c, 'm'), cut=lambda x, z: x > 0.05)
    for z in (0.3, 0.52, 0.74, 0.96):
        for y in (-0.036, 0.036): w.plate([(-0.07, z - 0.05), (0.0, z - 0.09), (0.08, z - 0.02), (0.03, z), (0.08, z + 0.06), (0.0, z + 0.03), (-0.05, z + 0.08), (-0.03, z)], t=0.014, inset=0.012, col=(0xe04cb0, 'g'), edge=(0xc02c8c, 'g'), y=y)
    w.box((0, 0, 0.08), (0.13, 0.065, 0.05), 'dark', 'violetsteel', bev=0.35); two(lambda s, f: w.spike((0.1 * s, 0, 0.08), (s, 0, 0.5), 0.11, 0.038, 'dark', 'violetsteel', sides=4)); held(w, 'violet', 'soot', 'dark')

# ── One-handed axes ───────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def grizzles_skinner(w):  # Grizzle's Skinner: a pole of dark wood, a long pale saw of a blade slung along it from green riveted straps
    w.haft(-0.45, 1.2, 0.05, 'wooddark', taper=1.0); w.band(-0.44, 0.055, 0.07, 'boneold'); w.band(1.18, 0.054, 0.06, 'moss'); w.wrap(-0.2, 0.16, 0.054, 'leather', turns=5)
    w.plate([(0.06, 0.34), (0.06, 1.16), (0.3, 1.18), (0.36, 1.24), (0.33, 1.02), (0.24, 0.98), (0.3, 0.8), (0.21, 0.74), (0.27, 0.56), (0.18, 0.5), (0.22, 0.3), (0.12, 0.28)], t=0.034, inset=0.05, col=(0xb8a8b8, 'm'), edge='white', cut=lambda x, z: x > 0.15)
    for z in (0.42, 0.76, 1.08):
        w.box((0.03, 0, z), (0.105, 0.068, 0.07), (0x4e7058, 'm'), 'green', bev=0.25)
        for x in (-0.03, 0.09): w.ball((x, -0.068, z), 0.02, 'steel', sides=6, rings=4); w.ball((x, 0.068, z), 0.02, 'steel', sides=6, rings=4)

@weapon
def wraith_scythe(w):  # Wraith Scythe: a dark mottled cleaver of a blade, flared from a narrow neck, on a short bound haft
    w.haft(-0.4, 0.86, 0.042, 'wooddark'); w.wrap(-0.2, 0.18, 0.047, 'moss', 'leatherdark', turns=6); w.ball((0, 0, -0.42), 0.062, 'dark', sides=7); w.wrap(0.56, 0.84, 0.05, 'dark', 'soot', turns=4)
    cut(w, [(0.0, 0.62, 1), (0.14, 0.56), (0.28, 0.34), (0.46, 0.2, 1), (0.52, 0.52), (0.5, 0.86), (0.38, 1.12, 1), (0.26, 0.96), (0.12, 0.86), (0.0, 0.84, 1)], t=0.036, inset=0.06, col=(0x56625a, 'm'), edge=(0xa4aea0, 'm'), inner=(0x39403a, 'm'), inner_w=0.03, cut=lambda x, z: x > 0.4)
    w.box((0.02, 0, 0.73), (0.075, 0.06, 0.13), 'dark', 'grey', bev=0.4); w.spike((0, 0, 0.86), (0, 0, 1), 0.12, 0.045, 'dark', 'grey')

@weapon
def tooth_eranikus(w):  # Tooth of Eranikus: a dragon's green knuckle on a short haft, three great white talons curling from it
    w.haft(-0.42, 0.8, 0.04, 'wood'); w.wrap(-0.2, 0.16, 0.045, 'leather', turns=5); w.pommel(-0.45, 0.06, 'moss'); g = C((0x4e8040, 'c')); w.band(0.66, 0.05, 0.08, g)
    w.ball((0.0, 0, 0.88), (0.12, 0.09, 0.13), g, sides=9, rings=6, top=C((0x86b060, 'c'))); w.ball((0.1, 0, 0.84), (0.09, 0.075, 0.08), g * 0.85, sides=8, rings=5)
    for pts, r in (([(0.12, 0, 0.92), (0.32, 0, 0.94), (0.44, 0, 0.8), (0.46, 0, 0.56)], 0.07), ([(0.1, 0, 0.8), (0.26, 0, 0.76), (0.32, 0, 0.6), (0.3, 0, 0.38)], 0.062), ([(0.0, 0, 0.98), (0.0, 0, 1.12), (0.07, 0, 1.28), (0.2, 0, 1.42)], 0.066)): w.horn(pts, r, (0xd8dce4, 'm'), 'white', squash=0.62, sides=6)
    for x, z in ((-0.1, 0.96), (-0.12, 0.84)): w.spike((x * 0.8, 0, z), (-1, 0, 0.5), 0.1, 0.035, g, 'moss')

@weapon
def dawns_edge(w):  # Dawn's Edge: a golden haft and collar, a long bearded blade of gold drawn out to a steel edge
    w.haft(-0.5, 0.95, 0.042, 'oldgold', grain=False); w.wrap(-0.2, 0.18, 0.047, 'leather', 'leatherdark', turns=6); w.pommel(-0.53, 0.062, 'gold')
    cut(w, [(0.0, 0.92, 1), (0.16, 0.98), (0.36, 1.0), (0.54, 1.14, 1), (0.6, 0.86), (0.56, 0.52), (0.42, 0.2, 1), (0.36, 0.44), (0.22, 0.6), (0.0, 0.66, 1)], t=0.036, inset=0.1, col='gold', edge=(0xd4d8d4, 'm'), inner='oldgold', inner_w=0.03, cut=lambda x, z: x > 0.4)
    w.box((0.02, 0, 0.8), (0.08, 0.066, 0.15), 'gold', 'palegold', bev=0.35)
    for z in (0.6, 0.98): w.band(z, 0.052, 0.06, 'palegold', fat=1.35)
    w.horn([(-0.04, 0, 0.82), (-0.16, 0, 0.86), (-0.22, 0, 0.98)], 0.05, 'gold', 'palegold'); w.spike((0, 0, 0.98), (0, 0, 1), 0.14, 0.045, 'gold', 'palegold')

# ── One-handed maces ──────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def barons_scepter(w):  # Baron's Scepter: a dark smooth rod, a grey stone drum between two flared red collars
    w.haft(-0.3, 0.6, 0.036, (0x4a2a34, 'c'), grain=False, taper=1.0); w.pommel(-0.3, 0.062, 'grey'); w.band(-0.02, 0.05, 0.05, 'grey'); w.wrap(-0.22, -0.02, 0.04, (0x6a3a44, 'c'), 'leatherdark', turns=4)
    w.haft(0.56, 1.02, 0.12, (0x9a94a0, 'm'), sides=8, grain=False, taper=1.0)
    for z, q in ((0.62, 0.15), (0.92, 0.17)): w.band(z, q, 0.12, (0xc8381e, 'm'), fat=1.22); w.band(z + 0.07, q * 0.98, 0.03, 'orange', fat=1.12)
    w.ball((0, 0, 1.03), (0.13, 0.13, 0.07), (0xb8b0bc, 'm'), sides=8, rings=4)

@weapon
def cold_forged(w):  # the Cold Forged Hammer: a blue steel haft, a great white block with its corners cut, a dark stud in its side
    w.haft(-0.34, 0.86, 0.04, 'blued', grain=False, taper=1.0); w.wrap(-0.2, 0.06, 0.045, 'dark', 'navy', turns=5); w.pommel(-0.36, 0.065, 'steel')
    for z in (0.1, 0.42, 0.68): w.band(z, 0.046, 0.06, 'steel', fat=1.35)
    o = [(-0.27, 0.72), (-0.16, 0.66), (0.24, 0.66), (0.34, 0.76), (0.34, 1.0), (0.24, 1.1), (-0.16, 1.1), (-0.27, 1.04)]
    w.plate(o, t=0.26, inset=0.05, col=(0xc6ccda, 'm'), edge='white', eth=0.16)
    for y, d in ((-0.22, -1), (0.22, 1)): pyramid(w, (0.04, y, 0.88), (0, d, 0), 0.13, 0.1, 'blued', 'ice')
    pyramid(w, (-0.27, 0, 0.88), (-1, 0, 0), 0.14, 0.11, 'steel', 'bright')

@weapon
def cruel_hand(w):  # The Cruel Hand of Timmy: a beast's long stone skull set across a violet haft, two dark fangs hanging from it
    w.haft(-0.32, 0.72, 0.042, (0x4a3a5c, 'c')); w.wrap(-0.2, 0.06, 0.046, 'leatherdark', 'soot', turns=5); w.pommel(-0.35, 0.065, 'tan'); w.band(0.5, 0.058, 0.12, 'tan', fat=1.3); k = C((0x8a989e, 'c'))
    w.ball((-0.04, 0, 0.88), (0.18, 0.15, 0.19), k, sides=10, rings=7, top=k * 1.25); w.box((0.18, 0, 0.84), (0.17, 0.105, 0.12), k * 0.92, k * 1.2, bev=0.45); w.box((0.3, 0, 0.8), (0.06, 0.09, 0.09), k * 0.8, k * 1.1, bev=0.5)
    for y in (-1, 1):
        w.ball((0.09, 0.115 * y, 0.94), (0.05, 0.035, 0.045), 'soot', sides=7, rings=4); w.horn([(0.0, 0.13 * y, 1.0), (0.09, 0.14 * y, 1.02), (0.17, 0.11 * y, 0.97)], 0.03, k * 1.15, k)
        w.horn([(0.3, 0.07 * y, 0.76), (0.34, 0.08 * y, 0.62), (0.29, 0.08 * y, 0.48)], 0.034, 'violet', 'dark'); [w.spike((x, 0.09 * y, 0.74), (0, 0, -1), 0.08, 0.022, k * 1.2, 'bone', sides=4) for x in (0.1, 0.17, 0.24)]
    w.ball((0.365, 0, 0.84), (0.015, 0.04, 0.035), 'soot', sides=6, rings=4)

@weapon
def bludstone(w):  # the Bludstone Hammer: a haft of grey-green stone, a great cut bloodstone point above and below it, stone claws round the upper
    st = (0x5c6c64, 'c'); w.haft(-0.36, 0.78, 0.045, st); w.band(-0.36, 0.055, 0.1, st); w.wrap(-0.18, 0.1, 0.05, 'dark', 'grey', turns=4)
    w.box((0, 0, 0.8), (0.12, 0.11, 0.12), st, 'grey', bev=0.45); w.ball((0, -0.1, 0.8), 0.05, 'g_red', sides=8)
    w.tube([(0.08, 0, 0.8), (0.2, 0, 0.8), (0.34, 0, 0.8), (0.62, 0, 0.8)], [0.1, 0.15, 0.13, 0.0], [C((0x6a1018, 'c')), C((0x9c1420, 'g')), C((0x6a1018, 'c'))], sides=6)
    w.tube([(-0.08, 0, 0.8), (-0.18, 0, 0.8), (-0.32, 0, 0.8), (-0.4, 0, 0.8)], [0.1, 0.15, 0.17, 0.1], [C((0x6a1018, 'c')), C((0x9c1420, 'g')), C((0x6a1018, 'c'))], sides=6)
    for a in range(4): c, s = math.cos(a * math.pi / 2 + 0.785), math.sin(a * math.pi / 2 + 0.785); w.horn([(0.06, c * 0.1, 0.8 + s * 0.1), (0.2, c * 0.2, 0.8 + s * 0.2), (0.4, c * 0.2, 0.8 + s * 0.2)], 0.042, st, 'steel')

@weapon
def serenity(w):  # Serenity: a round golden head set with little studs, on a plain brown haft
    w.haft(-0.34, 0.72, 0.042, 'wood', taper=1.0); w.wrap(-0.2, 0.06, 0.046, 'leather', turns=5); w.pommel(-0.36, 0.06, 'gold'); k = C((0xd8b45c, 'm'))
    w.band(0.62, 0.055, 0.1, 'oldgold', fat=1.35); w.tube([(0, 0, 0.66), (0, 0, 0.74), (0, 0, 0.9), (0, 0, 1.06), (0, 0, 1.12)], [0.09, 0.17, 0.2, 0.17, 0.09], [k * 0.8, k, k * 1.12, k * 1.2], sides=10)
    for z in (0.73, 1.07): w.band(z, 0.155, 0.035, 'palegold', sides=10, fat=1.15)
    around(5, lambda c, s, i: (w.spike((c * 0.18, s * 0.18, 0.96), (c, s, 0.1), 0.07, 0.034, 'bright', 'white', sides=6), w.spike((c * 0.18, s * 0.18, 0.84), (c, s, -0.1), 0.07, 0.034, 'bright', 'white', sides=6)), 0.3); w.ball((0, 0, 1.12), (0.08, 0.08, 0.05), 'palegold', sides=9)

# ── Daggers ───────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def toxic_revenger(w):  # Toxic Revenger: a plain broad white leaf with a barb at its root, a black hooked guard
    w.blade([(0.08, .05), (0.14, .12), (0.24, .075), (0.42, .07), (0.76, 0)], (0xc2c6d2, 'm'), 'white', core='steel', t=0.028, core_w=0.14)
    two(lambda s, f: w.horn([(0.02 * s, 0, 0.05), (0.11 * s, 0, 0.03), (0.16 * s, 0, -0.05)], 0.034, 'dark', 'grey')); w.band(0.05, 0.05, 0.05, 'dark'); shank(w, 'moss', 'soot', 'dark')

@weapon
def shadowmancer_claw(w):  # Claw of the Shadowmancer: a slim pale hook of a blade, a rose-pink claw for its hilt
    cut(w, [(-0.035, 0.08, 1), (-0.04, 0.3), (0.02, 0.52), (0.18, 0.74, 1), (0.09, 0.46), (0.05, 0.28), (0.035, 0.08, 1)], t=0.026, inset=0.026, col=(0xb4b8b0, 'm'), edge='white')
    p = (0xb83c78, 'c'); w.band(0.05, 0.05, 0.07, p, fat=1.3); w.horn([(0.04, 0, 0.05), (0.13, 0, 0.09), (0.16, 0, 0.22)], 0.034, p, 'g_pink'); w.horn([(-0.04, 0, 0.05), (-0.11, 0, 0.03), (-0.12, 0, -0.08)], 0.032, p, 'g_pink'); shank(w, p, 'violet', p)

@weapon
def frightalon(w):  # Frightalon: a black talon curling over from a ribbed blue-violet cuff
    w.haft(0.0, 0.18, 0.058, 'violet', grain=False, taper=1.12)
    for z in (0.03, 0.08, 0.13, 0.18): w.band(z, 0.06, 0.03, 'purple' if z < 0.1 else 'violet', fat=1.18)
    pts = smooth([(0.0, 0.16), (0.02, 0.34), (0.13, 0.48), (0.28, 0.48), (0.38, 0.32)], 3); n = len(pts); w.tube([(x, 0, z) for x, z in pts], [0.075 * (1 - (i / (n - 1)) ** 2.2) + 0.002 for i in range(n)], [mix((0x3a4246, 'c'), (0x90a0a2, 'c'), abs(i / n - 0.55)) for i in range(n)], sides=8, squash=0.72, blend=True)
    shank(w, 'leatherdark', 'soot', 'redmetal')

@weapon
def heartseeker(w):  # Heartseeker: one long tapering spike of pale steel, waisted at its root, dark green-black wings for a guard
    w.blade([(0.08, .06), (0.16, .1), (0.24, .06), (0.44, .055), (0.96, 0)], (0xd4ccb4, 'm'), 'white', core=(0xa8a090, 'm'), t=0.032, core_w=0.16)
    two(lambda s, f: (w.horn([(0.02 * s, 0, 0.05), (0.13 * s, 0, 0.09), (0.21 * s, 0, 0.2)], 0.04, 'tealdark', 'steel'), w.horn([(0.03 * s, 0, 0.03), (0.12 * s, 0, 0.0), (0.18 * s, 0, -0.07)], 0.032, 'tealdark', 'steel')))
    w.ball((0, 0, 0.05), (0.06, 0.05, 0.05), 'dark', sides=8); w.gem((0, -0.045, 0.05), 0.024, 'g_red', None); shank(w, 'crimson', 'soot', 'tealdark')

# ── Two-handed swords ─────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def archaic_defender(w):  # Archaic Defender: a long slim blade with the least curve to it, a red-brown grip nearly half as long, a small dark guard
    cut(w, [(-0.045, 0.12, 1), (-0.06, 0.7), (-0.03, 1.3), (0.06, 1.75), (0.18, 2.02, 1), (0.13, 1.7), (0.05, 1.2), (0.025, 0.7), (0.04, 0.12, 1)], t=0.03, inset=0.034, col=(0xa8a29c, 'm'), edge='bright')
    w.box((0, 0, 0.09), (0.1, 0.06, 0.03), 'dark', 'grey', bev=0.4); w.haft(-0.6, 0.08, 0.038, (0x7a3422, 'c'), taper=1.0)
    for z in (-0.6, -0.34, -0.08, 0.04): w.band(z, 0.043, 0.05, 'grey')

@weapon
def witchfury(w):  # Witchfury: a long straight blade paling from violet to white, a small dark winged guard
    w.blade([(0.12, .06), (0.2, .13), (0.3, .085), (1.2, .08), (1.94, 0)], (0xb49cd8, 'm'), 'white', core='lilac', t=0.036, core_w=0.2)
    two(lambda s, f: w.horn([(0.02 * s, 0, 0.08), (0.16 * s, 0, 0.06), (0.25 * s, 0, 0.14)], 0.042, 'violet', 'lilac')); w.ball((0, 0, 0.08), (0.07, 0.055, 0.065), 'violet', sides=8); w.gem((0, -0.05, 0.08), 0.03, 'g_violet', None); long(w, 'dark', 'violet', 'violetsteel')

@weapon
def blade_hanna(w):  # the Blade of Hanna: a long single-edged blade with an even curve, a small round black guard, a long hilt wound in lozenges
    cut(w, [(-0.045, 0.1, 1), (-0.075, 0.6), (-0.06, 1.15), (0.02, 1.62), (0.2, 1.98, 1), (0.13, 1.55), (0.05, 1.1), (0.02, 0.6), (0.045, 0.1, 1)], t=0.03, inset=0.036, col=(0xb8bcc2, 'm'), edge='white', cut=lambda x, z: x > -0.02 + 0.035 * z * z)
    w.band(0.07, 0.1, 0.035, 'dark', sides=14); w.band(0.1, 0.05, 0.05, 'gold'); w.haft(-0.56, 0.06, 0.04, 'soot', taper=1.0)
    for i in range(9): z = -0.5 + 0.062 * i; [w.box((0, y, z), (0.022, 0.012, 0.024), 'tan', 'cord', bev=0.6) for y in (-0.038, 0.038)]; w.band(z + 0.031, 0.041, 0.016, (0x4a3426, 'c'), fat=1.1)
    w.band(-0.57, 0.045, 0.06, 'gold')

# ── Two-handed axes ───────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def rockslicer(w):  # Rockslicer: one broad grey sweep of a blade hung from the haft's end, notched like feathers along its back
    w.haft(-0.62, 1.28, 0.046, (0x5e3c34, 'c')); w.pommel(-0.65, 0.07, 'steel'); w.wrap(-0.42, 0.1, 0.05, 'leather', 'leatherdark', turns=7); w.band(0.7, 0.056, 0.08, 'grey'); w.wrap(0.8, 1.22, 0.052, 'leatherdark', turns=6)
    cut(w, [(0.02, 0.8, 1), (0.16, 0.72), (0.4, 0.66), (0.58, 0.72, 1), (0.66, 1.0), (0.64, 1.32), (0.52, 1.62, 1), (0.4, 1.38), (0.2, 1.28), (0.02, 1.26, 1)], t=0.036, inset=0.09, col=(0x9ca4aa, 'm'), edge='bright', cut=lambda x, z: x > 0.45)
    for k in range(5): z = 0.84 + 0.1 * k; w.spike((-0.02, 0, z), (-0.7, 0, 1), 0.17, 0.045, 'grey', 'steel', sides=4)
    w.spike((0, 0, 1.28), (0, 0, 1), 0.12, 0.05, 'steel', 'bright')

@weapon
def taskmaster_axe(w):  # the Taskmaster Axe: a square-cut double blade washed with green, on a jointed bamboo pole
    w.haft(-0.75, 1.1, 0.042, (0xa88a50, 'c'), taper=1.0)
    for z in (-0.74, -0.45, 0.18, 0.55, 0.84): w.band(z, 0.05, 0.05, 'moss', fat=1.25)
    w.spike((0, 0, -0.75), (0, 0, -1), 0.18, 0.05, 'steel', 'bright'); w.wrap(-0.3, 0.05, 0.046, 'leather', turns=5); w.haft(0.86, 1.46, 0.07, 'steel', grain=False, taper=1.0)
    two(lambda s, f: w.plate(f([(0.05, 0.98), (0.2, 0.98), (0.44, 0.78), (0.47, 1.16), (0.44, 1.54), (0.2, 1.34), (0.05, 1.34)]), t=0.04, inset=0.09, col=(0x86b070, 'm'), edge='bright', cut=lambda x, z: abs(x) > 0.28))
    for z in (0.92, 1.42): w.band(z, 0.075, 0.07, 'grey')
    w.ball((0, 0, 1.5), 0.07, 'gold', sides=8, top=C('palegold'))

# ── Two-handed maces ──────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def foe_reaper(w):  # the Foe Reaper: two bulging cream sacks for a head, bound at the waist, a haft wound in green
    w.haft(-0.7, 1.1, 0.048, (0x8a5030, 'c'), taper=1.0); w.pommel(-0.74, 0.085, 'gold'); w.wrap(-0.1, 0.72, 0.054, 'moss', 'gold', turns=9)
    for z in (-0.6, -0.12, 0.76): w.band(z, 0.058, 0.07, 'gold')
    k = (0xe2d4b4, 'c'); drum(w, (0, 0, 1.12), 0.2, 0.17, 'leather', bands=(-0.1, 0.1), metal='moss', swell=1.0)
    for s in (1, -1): w.ball((0.27 * s, 0, 1.12), (0.17, 0.27, 0.27), k, sides=10, rings=7, top=C('cloth'))

@weapon
def enchanted_battlehammer(w):  # the Enchanted Battlehammer: a slim white pole, a neat hammer of white steel trimmed in gold
    w.haft(-0.7, 1.24, 0.038, (0xc8ccd0, 'm'), grain=False, taper=1.0); w.wrap(-0.36, 0.06, 0.043, 'crimson', 'leatherdark', turns=7); w.pommel(-0.73, 0.07, 'gold')
    for z in (0.12, 0.6, 0.94): w.band(z, 0.045, 0.06, 'gold', fat=1.35)
    w.box((0, 0, 1.18), (0.13, 0.13, 0.14), 'white', 'bright', bev=0.3)
    for s in (1, -1): w.box((0.15 * s, 0, 1.18), (0.04, 0.12, 0.13), 'gold', 'palegold', bev=0.3); w.box((0.26 * s, 0, 1.18), (0.09, 0.16, 0.165), 'white', 'bright', bev=0.35)
    w.gem((0, -0.13, 1.18), 0.05, 'gemblue', 'gold'); w.spike((0, 0, 1.31), (0, 0, 1), 0.12, 0.05, 'gold', 'palegold')

@weapon
def malowns_slam(w):  # Malown's Slam: a tall slab half red stone, half gold, a great horn driven out of its face
    w.haft(-0.7, 1.16, 0.052, (0x5a2e22, 'c')); w.wrap(-0.4, 0.1, 0.056, 'leatherdark', 'soot', turns=7); w.pommel(-0.75, 0.1, 'steel'); w.band(-0.62, 0.06, 0.08, 'steel')
    w.box((-0.12, 0, 1.12), (0.16, 0.2, 0.34), (0x74382c, 'c'), 'rust', bev=0.18); w.box((0.13, 0, 1.12), (0.11, 0.215, 0.36), 'brass', 'palegold', bev=0.18)
    for z in (0.88, 1.36): w.box((0.0, 0, z), (0.26, 0.225, 0.035), 'oldgold', 'gold', bev=0.3)
    w.horn([(0.2, 0, 1.12), (0.38, 0, 1.12), (0.54, 0, 1.2), (0.64, 0, 1.36)], 0.09, 'gold', 'bone'); [w.spike((0.23, y, z), (1, y * 2, 0), 0.12, 0.045, 'gold', 'palegold') for y in (-0.12, 0.12) for z in (0.96, 1.28)]

@weapon
def pulverizer(w):  # the Dark Iron Pulverizer: a great oblong of blue-black iron, a plain dull boss on its sides, on a haft of black links
    w.haft(-0.7, 1.0, 0.048, 'dark', grain=False, taper=1.0); w.pommel(-0.74, 0.08, 'blued'); w.wrap(-0.36, 0.08, 0.053, 'navy', 'soot', turns=6)
    for k in range(6): w.band(0.2 + 0.12 * k, 0.05, 0.06, 'blued' if k % 2 else 'dark', fat=1.3)
    b = (0x343048, 'm'); w.box((0, 0, 1.12), (0.36, 0.19, 0.2), b, 'blued', bev=0.2)
    for s in (1, -1): w.box((0.33 * s, 0, 1.12), (0.07, 0.215, 0.225), 'dark', 'steel', bev=0.3)
    for y in (-0.196, 0.196): w.plate([(-0.14, 1.12), (0, 1.0), (0.14, 1.12), (0, 1.24)], t=0.02, inset=0.022, col='dark', edge='violetsteel', y=y); w.plate([(-0.05, 1.12), (0, 1.07), (0.05, 1.12), (0, 1.17)], t=0.036, inset=0.02, col=b, edge='steel', y=y)

# ── Polearms ──────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def gargoyles_bite(w):  # Gargoyle's Bite: a thin black pole, a needle of ice-blue steel rising from a winged collar
    w.haft(-1.0, 1.3, 0.032, 'dark', grain=False); w.wrap(-0.2, 0.3, 0.037, 'navy', 'soot', turns=8); [w.band(z, 0.037, 0.05, 'blued') for z in (-0.98, -0.5, 0.7, 1.24)]
    w.blade([(1.3, .035), (1.38, .06), (1.6, .05), (2.24, 0)], 'ice', 'white', core='g_ice', t=0.034, core_w=0.2)
    two(lambda s, f: w.plate(f([(0.0, 1.26), (0.1, 1.22), (0.27, 1.36), (0.2, 1.36), (0.18, 1.5), (0.1, 1.38), (0.0, 1.38)]), t=0.03, inset=0.026, col='blued', edge='ice'))

@weapon
def diabolic_skiver(w):  # the Diabolic Skiver: a steel-shod pole, a crescent for a guard, one long curved glaive blade
    w.haft(-1.0, 1.24, 0.032, (0x8a9aa8, 'm'), grain=False); w.wrap(-0.62, -0.36, 0.037, 'orange', 'rust', turns=5); w.wrap(-0.14, 0.24, 0.037, 'leather', turns=6); w.pommel(-1.0, 0.055, 'steel'); [w.band(z, 0.037, 0.05, 'ice') for z in (-0.86, -0.28, 0.5, 1.12)]
    cut(w, [(-0.04, 1.26, 1), (-0.09, 1.5), (-0.06, 1.8), (0.06, 2.06), (0.25, 2.24, 1), (0.21, 2.0), (0.14, 1.75), (0.1, 1.5), (0.05, 1.26, 1)], t=0.032, inset=0.045, col=(0xb4bec4, 'm'), edge='white')
    w.plate(smooth([(-0.26, 1.32, 1), (-0.14, 1.2), (0, 1.17), (0.14, 1.2), (0.26, 1.32, 1), (0.13, 1.27), (0, 1.26), (-0.13, 1.27)], 3, closed=True), t=0.04, inset=0.02, col='steel', edge='ice')

@weapon
def needler(w):  # The Needler: a copper-red pole, a flared copper socket, a long pale leaf drawn out to a needle
    k = (0xa85a3a, 'm'); w.haft(-1.0, 1.24, 0.034, k, grain=False, taper=1.0); w.wrap(-0.2, 0.24, 0.038, 'leather', 'leatherdark', turns=6); w.pommel(-1.0, 0.05, 'ice'); [w.band(z, 0.038, 0.05, 'ice' if z < 0 else 'copper') for z in (-0.84, -0.7, 0.5, 0.86)]
    w.tube([(0, 0, 1.14), (0, 0, 1.24), (0, 0, 1.34), (0, 0, 1.42)], [0.04, 0.1, 0.085, 0.05], [C('copper'), C(k), C('copper') * 1.2], sides=8); two(lambda s, f: w.spike((0.06 * s, 0, 1.26), (s, 0, 0.9), 0.15, 0.036, 'copper', 'palegold'))
    w.blade([(1.36, .055), (1.52, .105), (1.76, .08), (2.28, 0)], (0xd8d8dc, 'm'), 'white', core='steel', t=0.036, core_w=0.12)

# ── Staves and wands ──────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def staff_westfall(w):  # the Staff of Westfall: a pole of pale gold, straight and plain, ringed and knopped along its length
    k = (0xd0c478, 'm'); w.haft(-1.0, 1.42, 0.034, k, grain=False, taper=1.0); w.wrap(-0.14, 0.26, 0.039, (0x8a8a40, 'c'), 'moss', turns=6)
    for z in (-0.66, -0.24, 0.36, 0.66, 1.1): w.band(z, 0.042, 0.06, 'palegold', fat=1.45); w.band(z + 0.06, 0.039, 0.03, k, fat=1.3)
    for z, d in ((-1.0, -1), (1.42, 1)): w.haft(z - 0.1, z + 0.1, 0.048, 'palegold', grain=False, taper=1.0); w.spike((0, 0, z + 0.09 * d), (0, 0, d), 0.1, 0.05, 'palegold', 'white', sides=8)

@weapon
def crescent_staff(w):  # the Crescent Staff: a slim violet pole, an open crescent moon at its head
    k = (0x7a6a9a, 'c'); shaft(w, k, top=1.2, bands=(-0.6, 0.36, 0.62, 0.88, 1.18), metal='violetsteel', a='violet', b='navy', foot='violetsteel', r=0.031)
    w.plate(arc(0, 1.4, 0.2, 128, 412, 18) + arc(0.0, 1.45, 0.138, 398, 142, 14), t=0.05, inset=0.022, col='violetsteel', edge='white'); w.ball((0, 0, 1.2), 0.052, 'violetsteel', sides=8, top=C('lilac'))

@weapon
def duskwood_staff(w):  # the Black Duskwood Staff: near-black wood, a blood-red spearhead of stone gripped in black prongs, another at the foot
    k = (0x2c1e20, 'c'); w.haft(-0.88, 1.12, 0.036, k); w.wrap(-0.14, 0.24, 0.042, 'crimson', 'soot', turns=6); [w.band(z, 0.041, 0.05, 'redmetal') for z in (-0.84, -0.4, 0.42, 0.74, 1.06)]
    w.crystal((0, 0, 1.2), (0, 0, 1), 0.44, 0.09, (0x9c1c18, 'g'), (0xe06048, 'g'), sides=6, base=0.7); w.crystal((0, 0, -0.88), (0, 0, -1), 0.2, 0.05, (0x9c1c18, 'g'), (0xe06048, 'g'), sides=6)
    around(4, lambda c, s, i: w.horn([(c * 0.03, s * 0.03, 1.08), (c * 0.13, s * 0.13, 1.16), (c * 0.13, s * 0.13, 1.3), (c * 0.06, s * 0.06, 1.42)], 0.03, k, 'redmetal'), 0.4)

def ringed(w, metal, light, fire, tip, col, a, b, studs):
    """Soulkeeper and Hale Magefire: a broad iron hoop crowning the staff, a fire burning up out of it."""
    shaft(w, col, top=1.12, bands=(-0.6, 0.4, 0.72, 1.06), metal=metal, a=a, b=b, foot='spike', r=0.034); n = 14; R = 0.24
    around(4, lambda c, s, k: w.horn([(c * 0.02, s * 0.02, 1.06), (c * 0.12, s * 0.12, 1.1), (c * R, s * R, 1.24)], 0.034, metal, light), 0.4)
    ring = lambda q, z: [V((math.cos(2 * math.pi * i / n) * q, math.sin(2 * math.pi * i / n) * q, z)) for i in range(n)]; m, l = C(metal), C(light)
    w.loft([ring(R - 0.035, 1.22), ring(R, 1.2), ring(R + 0.02, 1.23), ring(R + 0.02, 1.35), ring(R, 1.38), ring(R - 0.035, 1.36), ring(R - 0.035, 1.22)], [l, l, m, l, l, m * 0.7], cap0=False, cap1=False)
    around(studs or 6, lambda c, s, k: w.spike((c * (R + 0.015), s * (R + 0.015), 1.29), (c, s, 0), 0.06, 0.034, light, light, sides=4), 0.2)
    w.ball((0, 0, 1.3), (0.17, 0.17, 0.1), tip, sides=9, rings=6); w.crystal((0, 0, 1.3), (0, 0, 1), 0.44, 0.09, fire, tip, sides=5)
    around(5, lambda c, s, k: w.crystal((c * 0.09, s * 0.09, 1.3), (c * 0.35, s * 0.35, 1), 0.3 - 0.05 * (k % 2), 0.055, fire, tip, sides=5), 0.3)
@weapon
def soulkeeper(w): ringed(w, (0x5a3428, 'm'), 'rust', 'g_ice', 'g_white', (0x4a4650, 'c'), 'violet', 'soot', 8)  # Soulkeeper: a studded rust-dark hoop round a cold white light
@weapon
def hale_magefire(w): ringed(w, 'steel', 'bright', 'g_green', 'g_yellow', (0x4c3c44, 'c'), 'violet', 'soot', 0)  # the Staff of Hale Magefire: a clean steel ring, yellow-green fire in it

@weapon
def banshee_finger(w):  # Banshee Finger: a long white claw curving from a scrolled silver hilt
    rod(w, (0x5a2c24, 'c'), 'leatherdark', 'steel', 'steel', top=0.24); w.pommel(-0.24, 0.045, 'steel')
    cut(w, [(-0.03, 0.26, 1), (-0.045, 0.46), (0.0, 0.66), (0.14, 0.9, 1), (0.08, 0.64), (0.05, 0.46), (0.04, 0.26, 1)], t=0.034, inset=0.03, col='cloud', edge='g_white')
    w.ball((0, 0, 0.26), (0.06, 0.05, 0.05), 'steel', sides=8); w.tube([(x, 0, z) for x, z in smooth([(0.03, 0.26), (0.12, 0.2), (0.21, 0.27), (0.21, 0.4), (0.13, 0.44), (0.1, 0.37), (0.15, 0.34)], 3)], 0.022, 'bright', sides=6); w.tube([(x, 0, z) for x, z in smooth([(-0.03, 0.27), (-0.11, 0.22), (-0.16, 0.3), (-0.11, 0.37), (-0.07, 0.32)], 3)], 0.02, 'steel', sides=6)

@weapon
def wand_allistarj(w):  # the Wand of Allistarj: a red lacquered rod ringed in gold, a gold spike at its foot, a horned orange skull on top
    k = (0xb02c30, 'm'); w.haft(-0.2, 0.46, 0.028, k, grain=False, taper=1.0)
    for z in (-0.2, 0.14, 0.44): w.band(z, 0.034, 0.05, 'gold', fat=1.35); w.band(z + 0.035, 0.031, 0.02, 'palegold')
    w.spike((0, 0, -0.2), (0, 0, -1), 0.15, 0.042, 'gold', 'palegold', sides=6); w.skull((0, -0.01, 0.6), 0.105, (0xd87a34, 'c'), 'g_red', fangs=True)
    two(lambda s, f: w.horn([(0.07 * s, 0, 0.64), (0.16 * s, 0, 0.67), (0.21 * s, 0, 0.76)], 0.032, (0xc05a3c, 'c'), 'tan')); w.horn([(0, 0.02, 0.69), (0, 0.03, 0.78), (0, 0.0, 0.85)], 0.026, (0xc05a3c, 'c'), 'tan')

# ── Bows ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def searing_bow(w):  # the Bow of Searing Arrows: a long shallow red bow, its middle bound in grey-white cloth, bone claws at the tips, two dark blades below the grip
    r = C((0xb03038, 'c')); p = limb(0.95, 0.24, 0.1); bow(w, p, [0.05, 0.052, 0.052, 0.05, 0.046, 0.042, 0.036, 0.03, 0.022], [r * q for q in (0.8, 1.0, 0.9, 1.06, 0.94, 1.0, 1.1, 1.2)], squash=0.85)
    for s in (1, -1):
        for i in (1, 2, 5): w.band(0, 0.056 if i < 5 else 0.046, 0.075, 'cloud' if i != 2 else 'cloth', at=(p[i][0] * s, 0), y=p[i][1], axis='x', fat=1.16)
        x, y, _ = p[-1]; w.horn([(x * s, y, 0), ((x + 0.09) * s, y - 0.02, 0), ((x + 0.17) * s, y + 0.05, 0)], 0.03, 'boneold', 'bone')
        w.horn([(0.16 * s, p[1][1], 0), (0.15 * s, p[1][1] - 0.16, 0), (0.24 * s, p[1][1] - 0.36, 0)], 0.045, 'violetsteel', 'steel', squash=0.4)
    grip(w, 0.055, 'leather', 'leatherdark')

# ── Shields ───────────────────────────────────────────────────────────────────────────────────────────────────────────
def studded(w, on, n, q, r, col): around(n, lambda c, s, k: w.ball((c * q, on(c * q, s * q) - 0.025, s * q), r, col, sides=6, rings=4), math.pi / n)
@weapon
def arctic_buckler(w):  # the Arctic Buckler: eight-sided, a broad gold rim, a ring of dark steel-blue, a gold boss
    o = [(math.cos(a) * 0.48, math.sin(a) * 0.48) for a in [math.pi * (k + 0.5) / 4 for k in range(8)]]; on = face(w, o, (0xb8963c, 'm'), (0x34465a, 'm'), rim_w=0.32, depth=0.1, rim_edge='gold')
    lay(w, arc(0, 0, 0.31, 0, 345, 23), on, 'tealdark', 'steel', t=0.02, inset=0.02); lay(w, arc(0, 0, 0.24, 0, 345, 23), on, (0x3a3f6a, 'm'), 'blued', t=0.03, inset=0.03)
    w.ball((0, on(0, 0) - 0.03, 0), (0.15, 0.09, 0.15), 'gold', sides=14, rings=7, top=C('palegold')); w.band(0, 0.15, 0.035, 'palegold', sides=16, axis='y', y=on(0, 0) - 0.03, fat=1.1); studded(w, lambda x, z: -0.04, 8, 0.4, 0.028, 'palegold')

@weapon
def goldplated_buckler(w):  # the Gold-Plated Buckler: a round of gold, a violet-blue band within it, a pointed gold boss
    on = face(w, arc(0, 0, 0.46, 0, 345, 23), 'gold', 'oldgold', rim_w=0.18, depth=0.12, rim_edge='palegold'); lay(w, arc(0, 0, 0.35, 0, 345, 23), on, (0x4648a0, 'm'), 'gold', t=0.024, inset=0.03)
    lay(w, smooth([(0, 0.24, 1), (0.1, 0.1), (0.16, 0), (0.1, -0.1), (0, -0.24, 1), (-0.1, -0.1), (-0.16, 0), (-0.1, 0.1)], 2, closed=True), on, 'gold', 'palegold', t=0.05, inset=0.04); w.spike((0, on(0, 0) - 0.03, 0), (0, -1, 0), 0.14, 0.09, 'gold', 'palegold', sides=8)

@weapon
def argent_defender(w):  # the Argent Defender: a tall heater of flame red paling to orange, white flames and a sun drawn on it, a dark steel rim
    o = [(-0.2, 0.56), (0, 0.5), (0.2, 0.56), (0.38, 0.5), (0.4, -0.04), (0.28, -0.36), (0, -0.64), (-0.28, -0.36), (-0.4, -0.04), (-0.38, 0.5)]; on = face(w, o, (0x5a5a80, 'm'), (0xd03c22, 'c'), rim_w=0.12, depth=0.09, rim_edge='ice')
    lay(w, arc(0, 0.16, 0.24, 0, 340, 17), on, (0xf08a2c, 'c'), (0xf8c060, 'c'), t=0.012, inset=0.05); W = (0xf0e6dc, 'c')
    for m in (lambda q: q, turn):
        lay(w, m(smooth([(0.02, -0.5, 1), (0.16, -0.3), (0.12, -0.12), (0.24, 0.0), (0.26, 0.2, 1), (0.2, 0.04), (0.08, -0.06), (0.1, -0.26)], 2, closed=True)), on, W, W, t=0.014, inset=0.01, lift=0.014)
        lay(w, m(arc(0, 0.16, 0.225, -50, 78, 9) + arc(0, 0.16, 0.19, 78, -50, 9)), on, W, W, t=0.012, inset=0.008, lift=0.014)
    lay(w, both([(0, -0.3), (0.05, -0.14), (0.03, 0.0), (0, 0.12)]), on, W, W, t=0.014, inset=0.012, lift=0.014)

@weapon
def crest_retribution(w):  # the Crest of Retribution: four broad studded bars of grey iron crossed over a square, a ridge at the middle
    k = (0x7c8482, 'm'); on = face(w, [(-0.27, 0.27), (0.27, 0.27), (0.27, -0.27), (-0.27, -0.27)], 'grey', 'dark', rim_w=0.08, depth=0.04)
    for a in range(4):
        t = math.pi * (a / 2 + 0.25); c, s = math.cos(t), math.sin(t); R = lambda u, v: (u * c - v * s, u * s + v * c)
        w.plate([R(0.02, -0.09), R(0.52, -0.11), R(0.6, 0.0), R(0.52, 0.11), R(0.02, 0.09)], t=0.07, inset=0.03, col=k, edge='steel', eth=0.03, y=-0.07)
        for u in (0.27, 0.46): x, z = R(u, 0); pyramid(w, (x, -0.13, z), (0, -1, 0), 0.055, 0.045, 'steel', 'bright')
    pyramid(w, (0, -0.08, 0), (0, -1, 0), 0.16, 0.15, k, 'bright')
