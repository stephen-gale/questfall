# The gear's weapons, shields, quivers and orbs, each after one of World of Warcraft's own, from its picture (our own
# names and models; docs/mechanics.md, Weapon looks; the census and a verdict each: gear_weapons/reference-brief.md on the
# models branch): a sword, axe, mace, dagger, two-handed sword, axe and mace, polearm, staff, wand, bow and crossbow for each
# class of gear (brackets 1-5), a shield for each, and the classes' own epics. Hand-slot frame, as Fantasy Weapons' models:
# the grip at the origin, the weapon up +Z (glTF +Y), its flat across X; an axe's blade out along +X; a bow's limbs along X
# curving back (+Y, glTF -Z) to the string; a shield's face toward -Y. A crossbow lies as KayKit's: the stock along Y, its
# point to -Y (glTF +Z), the limbs along X.
#
#   python scripts/blender/weapons.py <out dir> [name ...]
#
# Writes <out dir>/gw_<name>.glb (props, built into public/models/props by build-models' `gw` step) and, with RENDER=1,
# gw_<name>.png (TRANSPARENT=1 for no backdrop). The shapes: weaponkit.py.
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector as V, Matrix
from weaponkit import W, C, COL, mix, smooth, arc, flip, move, both

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = args[0]
ONLY = set(args[1:])
B = {}
def weapon(fn): B[fn.__name__] = fn; return fn
def rot(deg, axis='Y'): return Matrix.Rotation(math.radians(deg), 3, axis)

# ── One-handed swords ─────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def redmask_barb(w):  # Cruel Barb: a white scimitar broadening to a hooked, barbed tip, a grey cross and a red stone
    o = smooth([(-0.05, 0.08, 1), (-0.07, 0.35), (-0.08, 0.65), (-0.05, 0.9), (0.02, 1.02, 1), (-0.05, 1.1, 1), (0.1, 1.12), (0.28, 1.24), (0.42, 1.42, 1),
                (0.36, 1.12), (0.25, 0.85), (0.14, 0.55), (0.08, 0.3), (0.06, 0.08, 1)], 3, closed=True)
    w.plate(o, t=0.028, inset=0.05, col='white', edge='bright', inner=0 or None, cut=lambda x, z: x > 0.05 or z > 1)
    w.guard(0.06, 0.16, 'grey', h=0.045, sweep=0.03, tip='steel')
    w.gem((0, -0.055, 0.06), 0.028, 'gemred', 'steel')
    w.wrap(-0.24, 0.02, 0.034, 'leatherdark', turns=5); w.pommel(-0.28, 0.055, 'steel')

@weapon
def silversong(w):  # Mirah's Song: a white blade in waves, a stepped gold guard, a gold and red grip
    w.blade([(0.14, .1), (0.3, .115), (0.44, .085), (0.6, .115), (0.74, .08), (0.92, .105), (1.06, .065), (1.2, .06), (1.4, 0)], 'white', 'bright', t=0.03, edge_w=0.28,
            bend=lambda z: 0.035 * math.sin(z * 7), tip='ice')
    w.plate(both([(0, -0.02), (0.1, -0.02), (0.1, 0.05), (0.17, 0.05), (0.2, 0.2), (0.12, 0.13), (0.07, 0.13), (0, 0.22)]), t=0.05, inset=0.02, col='gold', edge='palegold', eth=0.02)
    w.gem((0, -0.05, 0.07), 0.028, 'gemblue', 'palegold')
    w.wrap(-0.22, -0.01, 0.034, 'red', 'crimson', turns=5); w.pommel(-0.27, 0.055, 'gold')

@weapon
def sandfang(w):  # Jang'thraze: a violet-steel blade flaring in steps at its base, a square sandstone guard, a red stone
    w.blade([(0.15, .06), (0.2, .16), (0.36, .15), (0.44, .1), (0.62, .1), (0.9, .115), (1.12, .1), (1.34, 0)], 'violetsteel', 'bright', core=(0x5a5490, 'm'), t=0.036, edge_w=0.25, core_w=0.38)
    w.box((0, 0, 0.09), (0.12, 0.075, 0.085), (0xc8b078, 'c'), 'palegold', bev=0.25)
    w.box((0, 0, 0.0), (0.075, 0.06, 0.03), 'brass')
    w.gem((0, -0.075, 0.095), 0.036, 'gemred', 'brass', sides=6)
    w.wrap(-0.24, -0.02, 0.034, 'grey', 'dark', turns=5); w.box((0, 0, -0.28), (0.05, 0.045, 0.045), (0xc8b078, 'c'), 'palegold', bev=0.4)

@weapon
def warchiefs_edge(w):  # Dal'Rend's Sacred Charge: a broad dark violet blade with saw-cut steps, a square gold block and a red stone, horns to its guard
    w.blade([(0.1, .1), (0.3, .11), (0.32, .14), (0.52, .12), (0.54, .15), (0.74, .125), (0.76, .15), (0.98, .13), (1.18, .1), (1.38, 0)], (0x565078, 'm'), (0xc0bedc, 'm'), core=(0x7a2430, 'm'), t=0.036, core_w=0.22)
    w.guard(0.07, 0.17, 'grey', h=0.055, sweep=-0.02)
    for s in (1, -1): w.horn([(0.14 * s, 0, 0.06), (0.24 * s, 0, 0.1), (0.25 * s, 0, 0.26)], 0.04, 'grey', 'bright')
    w.box((0, 0, 0.08), (0.1, 0.07, 0.075), (0xc8b078, 'c'), 'palegold', bev=0.3); w.gem((0, -0.07, 0.085), 0.034, 'gemred', 'brass', sides=6)
    w.wrap(-0.25, 0.01, 0.036, 'crimson', 'leatherdark', turns=6); w.spike((0, 0, -0.25), (0, 0, -1), 0.13, 0.05, 'grey', 'bright')

@weapon
def moonsong(w):  # Quel'Serrar: a wide pale violet blade cut off slanting, a violet runed panel, a horned bronze guard
    o = [(-0.08, 0.12), (-0.09, 0.5), (-0.12, 0.95), (-0.16, 1.22), (-0.06, 1.3), (0.05, 1.46), (0.21, 1.26), (0.14, 1.0), (0.1, 0.5), (0.08, 0.12)]
    w.plate(o, t=0.032, inset=0.045, col=(0xc4bce0, 'm'), edge='bright', inner=(0x8478c0, 'm'), inner_w=0.022, sink=0.25)
    for i, z in enumerate((0.36, 0.56, 0.76, 0.96)):
        for y in (-0.028, 0.028): w.plate(move([(0, -0.07), (0.025, 0), (0, 0.07), (-0.025, 0)] if i % 2 else [(-0.028, -0.05), (0.0, -0.02), (0.028, -0.05), (0.012, 0.03), (0, 0.06), (-0.012, 0.03)], z=z), t=0.006, inset=0.008, col='g_blue', edge='g_blue', y=y)
    for s in (1, -1):
        w.horn([(0, 0, 0.07), (0.12 * s, 0, 0.05), (0.21 * s, 0, 0.12), (0.2 * s, 0, 0.28)], 0.05, 'bronze', 'teal')
        w.horn([(0.1 * s, 0, 0.06), (0.17 * s, 0, 0.0), (0.18 * s, 0, -0.1)], 0.03, 'bronze', 'gold')
    w.gem((0, -0.045, 0.08), 0.036, 'gemblue', 'gold')
    w.wrap(-0.25, 0.03, 0.034, 'blue', 'navy', turns=6); w.pommel(-0.29, 0.055, 'bronze')

@weapon
def kingsbane(w):  # Thunderfury: two long blue-steel blades either side of a gap, a ball of lightning where they join
    for s in (1, -1):
        o = [(0.03, 0.32), (0.05, 0.62), (0.035, 1.0), (0.03, 1.5 if s > 0 else 1.38), (0.09, 1.2), (0.135, 0.8), (0.15, 0.42), (0.2, 0.3), (0.13, 0.17), (0.04, 0.17)]
        w.plate(o if s > 0 else flip(o), t=0.03, inset=0.028, col='blued', edge='bright', cut=lambda x, z: abs(x) > 0.07)
    w.plate(both([(0, 0.4), (0.014, 0.6), (0.01, 0.95), (0, 1.2)]), t=0.012, inset=0.006, col='g_blue', edge='g_white')
    w.ball((0, 0, 0.27), 0.085, 'g_white', sides=10, rings=6); w.band(0.27, 0.1, 0.03, 'gold', sides=10, axis='y')
    for a in (20, 95, 160, 215, 275, 330): w.spike((0.08 * math.cos(math.radians(a)), 0, 0.27 + 0.08 * math.sin(math.radians(a))), (math.cos(math.radians(a)), 0.2 * (-1) ** a, math.sin(math.radians(a))), 0.1, 0.014, 'g_ice', 'g_blue', sides=4)
    for s in (1, -1): w.plate((lambda o: o if s > 0 else flip(o))([(0, 0.02), (0.1, 0.03), (0.26, 0.12), (0.3, 0.26), (0.2, 0.17), (0.13, 0.15), (0, 0.14)]), t=0.045, inset=0.02, col='gold', edge='palegold')
    w.wrap(-0.26, 0.02, 0.036, 'blue', 'navy', turns=6); w.pommel(-0.3, 0.06, 'gold'); w.gem((0, -0.04, -0.3), 0.025, 'gemblue', None)

# ── Two-handed swords ─────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def ironbound_claymore(w):  # the early greatswords (Claymore): a broad plain blade, a grey round guard, a studded brown grip
    w.blade([(0.14, .1), (0.3, .12), (1.5, .1), (1.82, 0)], 'steel', 'bright', core='grey', t=0.036, core_w=0.2)
    w.band(0.1, 0.1, 0.07, 'grey', sides=10); w.guard(0.1, 0.21, 'grey', h=0.045, tip='steel')
    w.wrap(-0.46, 0.06, 0.038, 'leather', 'leatherdark', turns=9)
    for k in range(4): w.ball((0, -0.04, -0.38 + 0.12 * k), 0.013, 'steel', sides=6, rings=3)
    w.pommel(-0.51, 0.07, 'grey')

@weapon
def silverwrought_champion(w):  # Truesilver Champion: a long pale blade notched above a waisted base, a branching gold guard
    w.blade([(0.14, .06), (0.34, .055), (0.4, .15), (0.5, .115), (0.9, .11), (1.5, .1), (1.72, .07), (1.96, 0)], 'ice', 'bright', core='white', t=0.034, core_w=0.22, tip='white')
    for s in (1, -1):
        w.horn([(0, 0, 0.1), (0.14 * s, 0, 0.09), (0.24 * s, 0, 0.14), (0.33 * s, 0, 0.1)], 0.045, 'gold', 'palegold')
        w.horn([(0.13 * s, 0, 0.1), (0.19 * s, 0, 0.19), (0.17 * s, 0, 0.3)], 0.03, 'gold', 'palegold')
    w.box((0, 0, 0.1), (0.07, 0.06, 0.07), 'gold', 'palegold', bev=0.4); w.gem((0, -0.055, 0.11), 0.034, 'gemblue', 'palegold')
    w.wrap(-0.46, 0.03, 0.038, 'orange', 'rust', turns=9); w.pommel(-0.51, 0.065, 'gold')

@weapon
def sandlash(w):  # Sul'thraze: a huge steel blade, a gold spike laid up its base, a domed blue-steel guard, a studded grip
    w.blade([(0.16, .11), (0.24, .2), (0.34, .17), (0.95, .15), (1.4, .165), (1.56, .14), (1.84, 0)], 'steel', 'bright', core='grey', t=0.042, core_w=0.28)
    for y in (-0.03, 0.03): w.plate([(-0.06, 0.16), (0.06, 0.16), (0.035, 0.4), (0, 0.85), (-0.035, 0.4)], t=0.018, inset=0.02, col='gold', edge='palegold', y=y)
    w.ball((0, 0, 0.1), (0.15, 0.1, 0.1), 'blued', sides=10, rings=6); w.band(0.05, 0.12, 0.04, 'gold', sides=10); w.band(0.15, 0.13, 0.03, 'bright', sides=10)
    w.wrap(-0.46, 0.04, 0.04, 'leather', 'leatherdark', turns=7)
    for k in range(4): w.ball((0, -0.042, -0.38 + 0.12 * k), 0.015, 'palegold', sides=6, rings=3)
    w.ball((0, 0, -0.52), (0.075, 0.065, 0.07), 'blued', sides=8)

@weapon
def gravelords_runeblade(w):  # the Runeblade of Baron Rivendare: jagged steps of silver, dark red veins, a bat-winged guard
    w.blade([(0.16, .06), (0.3, .07), (0.34, .13), (0.62, .115), (0.64, .15), (0.96, .12), (0.98, .145), (1.32, .11), (1.36, .125), (1.6, .07), (1.98, 0)], 'steel', 'bright', core=(0x4a1a24, 'm'), t=0.036, edge_w=0.26, core_w=0.24)
    for k in range(5):
        for s in (1, -1):
            for y in (-0.026, 0.026): w.plate((lambda o: o if s > 0 else flip(o))([(0.004, 0.42 + k * 0.23), (0.035, 0.52 + k * 0.23), (0.014, 0.6 + k * 0.23), (0.004, 0.52 + k * 0.23)]), t=0.008, inset=0.005, col='redmetal', edge='gemred', y=y)
    for s in (1, -1):
        f = (lambda o: o) if s > 0 else flip
        w.plate(f([(0.02, 0.06), (0.16, 0.02), (0.24, -0.14), (0.27, 0.02), (0.4, -0.05), (0.37, 0.12), (0.49, 0.27), (0.35, 0.24), (0.31, 0.44), (0.2, 0.24), (0.08, 0.17), (0.02, 0.17)]), t=0.03, inset=0.022, col='black', edge='redmetal', inner='crimson', inner_w=0.012)
        w.horn([(0.03 * s, -0.01, 0.12), (0.22 * s, -0.02, 0.15), (0.48 * s, 0, 0.27)], 0.022, 'dark', 'steel')
    w.gem((0, -0.045, 0.11), 0.045, 'g_blue', 'steel'); w.wrap(-0.45, 0.05, 0.036, 'red', 'crimson', turns=9)
    w.plate(both([(0, -0.62), (0.07, -0.54), (0.05, -0.47), (0, -0.44)]), t=0.035, inset=0.02, col='blued', edge='bright')

@weapon
def dawnward(w):  # the Ashbringer: a broad pale blade ending in two claws round a disc of light, a hooked red-gold guard
    w.plate([(-0.12, 0.2), (-0.135, 0.8), (-0.14, 1.3), (-0.21, 1.42), (-0.17, 1.56), (-0.12, 1.56), (-0.145, 1.66), (-0.12, 1.8), (-0.02, 1.86), (0.03, 2.04), (0.19, 1.8), (0.25, 1.56), (0.19, 1.36), (0.13, 1.24), (0.135, 0.8), (0.12, 0.2)],
            t=0.036, inset=0.04, col=(0xc8c4a4, 'm'), edge='white', inner=(0x8e8c78, 'm'), inner_w=0.03, sink=0.3)
    w.ball((-0.1, 0, 1.67), (0.125, 0.045, 0.125), 'g_yellow', sides=12, rings=6, top=C('g_white')); w.band(1.67, 0.125, 0.05, 'gold', sides=14, at=(-0.1, 0), axis='y', fat=1.12)
    for k in range(5):
        for y in (-0.028, 0.028): w.plate(move([(-0.03, -0.04), (0.03, -0.01), (0.02, 0.04), (-0.02, 0.02)] if k % 2 else [(-0.025, 0.04), (0.0, -0.05), (0.03, 0.03), (0, 0.01)], z=0.42 + 0.19 * k), t=0.008, inset=0.008, col='g_yellow', edge='g_yellow', y=y)
    for s in (1, -1):
        f = (lambda o: o) if s > 0 else flip
        w.plate(f(smooth([(0, 0.04, 1), (0.16, 0.03), (0.3, 0.12), (0.33, 0.28), (0.24, 0.42, 1), (0.25, 0.27), (0.19, 0.18), (0.1, 0.2), (0, 0.22, 1)], 3)), t=0.05, inset=0.025, col='redmetal', edge='gold')
    w.gem((0, -0.05, 0.12), 0.045, 'g_yellow', 'gold'); w.wrap(-0.45, 0.04, 0.038, 'cloth', 'gold', turns=6)
    w.ball((0, 0, -0.52), (0.08, 0.06, 0.08), 'redmetal', sides=8); w.band(-0.52, 0.07, 0.04, 'gold', sides=10, axis='y', fat=1.3)

# ── One-handed axes ───────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def foremans_reaver(w):  # Smite's Reaver: a long cleaver along the haft in two brass clamps, its far end torn into spikes
    w.haft(-0.3, 0.92, 0.036, 'wood')
    w.plate([(0.03, 0.2), (0.24, 0.16), (0.3, 0.3), (0.33, 0.62), (0.44, 0.92), (0.32, 0.84), (0.36, 1.06), (0.22, 0.9), (0.2, 1.1), (0.1, 0.88), (0.03, 0.86)], t=0.03, inset=0.045, col=(0xc8c4b0, 'm'), edge='bright', cut=lambda x, z: x > 0.2 or z > 0.88)
    for z in (0.34, 0.68):
        w.plate([(-0.05, z - 0.08), (0.1, z - 0.07), (0.17, z), (0.1, z + 0.07), (-0.05, z + 0.08), (-0.12, z + 0.02), (-0.1, z - 0.04)], t=0.052, inset=0.02, col='brass', edge='palegold', eth=0.03)
        w.ball((0.06, -0.05, z), 0.018, 'palegold', sides=6, rings=3)
    w.wrap(-0.24, 0.0, 0.04, 'red', 'crimson', turns=5); w.pommel(-0.32, 0.05, 'brass')

@weapon
def crimson_hatchet(w):  # the Butcher's Cleaver: a great square kitchen blade, a hole through it, notched
    w.haft(-0.28, 0.42, 0.038, 'woodlight')
    o = smooth([(-0.05, 0.36, 1), (0.1, 0.33), (0.3, 0.26, 1), (0.345, 0.55), (0.36, 0.74), (0.33, 0.77, 1), (0.37, 0.8, 1), (0.42, 1.04, 1), (0.1, 1.02), (-0.07, 0.96, 1)], 3, closed=True)
    w.plate(o, t=0.026, inset=0.075, col='steel', edge='bright', cut=lambda x, z: x > 0.27, dull='grey')
    w.band(0.87, 0.035, 0.066, 'soot', sides=8, at=(0.06, 0), axis='y', fat=1.05)
    for z in (0.28, 0.4): w.band(z, 0.04, 0.05, 'brass')
    w.wrap(-0.22, 0.1, 0.04, 'leather', turns=6); w.pommel(-0.3, 0.045, 'brass')

@weapon
def bonecleaver(w):  # Ancient Hakkari Manslayer: a black jagged axe edged white, tufts of red fur, a skull on top
    w.haft(-0.3, 0.82, 0.036, 'bonedark')
    w.plate([(0.02, 0.44), (0.14, 0.4), (0.2, 0.28), (0.27, 0.36), (0.36, 0.26), (0.37, 0.4), (0.46, 0.42), (0.42, 0.55), (0.48, 0.66), (0.4, 0.72), (0.4, 0.86), (0.28, 0.78), (0.16, 0.8), (0.02, 0.74)], t=0.036, inset=0.05, col=(0x40343c, 'm'), edge='bright', inner=(0x5a1c24, 'm'), inner_w=0.02, cut=lambda x, z: x > 0.15)
    for k in range(5): w.feather((-0.02, 0.0, 0.48 + 0.06 * k), (-1, 0.15 * (-1) ** k, 0.25 - 0.18 * k), 0.17, 0.034, 'fur', 'crimson')
    w.skull((0, -0.01, 0.89), 0.13, 'bone', 'soot', jaw=False)
    w.wrap(-0.22, 0.14, 0.04, 'leather', 'leatherdark', turns=7); w.spike((0, 0, -0.3), (0, 0, -1), 0.1, 0.04, 'bone')

@weapon
def sunderer(w):  # Annihilator: one vast purple crescent, its edge torn into points, a violet-wound haft
    w.haft(-0.32, 1.0, 0.036, 'violet')
    w.plate([(0.0, 0.52), (0.1, 0.46), (0.2, 0.24), (0.27, 0.06), (0.32, 0.24), (0.42, 0.28), (0.41, 0.42), (0.5, 0.5), (0.45, 0.62), (0.52, 0.76), (0.43, 0.82), (0.44, 0.98), (0.34, 1.02), (0.28, 1.22), (0.2, 1.0), (0.12, 0.86), (0.0, 0.82)], t=0.034, inset=0.055, col='purple', edge='lilac', inner=(0x3c2464, 'm'), inner_w=0.03, cut=lambda x, z: x > 0.16)
    w.plate([(-0.02, 0.58), (-0.12, 0.6), (-0.24, 0.5), (-0.18, 0.68), (-0.26, 0.82), (-0.1, 0.76), (-0.02, 0.76)], t=0.03, inset=0.03, col='purple', edge='lilac')
    for z in (0.5, 0.84): w.band(z, 0.045, 0.06, 'steel')
    w.wrap(-0.28, 0.4, 0.042, 'violet', (0x34184e, 'c'), turns=11); w.spike((0, 0, 0.98), (0, 0, 1), 0.16, 0.042, 'purple', 'lilac'); w.pommel(-0.36, 0.05, 'steel')

@weapon
def deepwood_axe(w):  # the Axe of the Deep Woods: a chunky ridged steel head, a clawed blade, a notched back
    w.haft(-0.3, 0.9, 0.036, 'wooddark')
    w.plate([(0.06, 0.54), (0.16, 0.48), (0.22, 0.3), (0.34, 0.2), (0.34, 0.36), (0.42, 0.52), (0.41, 0.7), (0.45, 0.94), (0.34, 0.9), (0.2, 0.92), (0.06, 0.86)], t=0.036, inset=0.09, col='steel', edge='bright', cut=lambda x, z: x > 0.2)
    w.plate([(-0.04, 0.6), (-0.13, 0.56), (-0.2, 0.62), (-0.15, 0.7), (-0.24, 0.76), (-0.16, 0.83), (-0.2, 0.94), (-0.04, 0.84)], t=0.05, inset=0.02, col='grey', edge='steel')
    for k in range(5): w.band(0.53 + 0.09 * k, 0.062 + 0.014 * (2 - abs(k - 2)), 0.08, 'grey' if k % 2 else 'steel', fat=1.18)
    for k in range(3): w.feather((0, -0.03, 0.46), (0.5 * (k - 1), -0.25, -1), 0.17, 0.026, 'green', 'moss')
    w.wrap(-0.26, 0.16, 0.04, 'leather', 'leatherdark', turns=7); w.pommel(-0.33, 0.05, 'grey')

# ── Two-handed axes ───────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def corpsehewer(w):  # Corpsemaker: a blue-steel crescent edged white round an open eye, a back spike and a long top one
    w.haft(-0.6, 1.3, 0.042, 'bronze')
    o = smooth([(0.03, 1.2, 1), (0.2, 1.26), (0.38, 1.42), (0.46, 1.58, 1), (0.56, 1.25), (0.5, 0.95), (0.3, 0.74), (0.12, 0.66, 1), (0.2, 0.86), (0.14, 1.0), (0.03, 1.04, 1)], 4, closed=True)
    w.plate(o, t=0.036, inset=0.075, col='blued', edge='bright', cut=lambda x, z: x > 0.4 or z < 0.84 and x > 0.22 or z > 1.36, dull='dark')
    w.horn([(-0.03, 0, 1.14), (-0.2, 0, 1.18), (-0.36, 0, 1.32)], 0.055, 'blued', 'bright', squash=0.6)
    w.blade([(1.32, .045), (1.42, .075), (1.55, .05), (1.86, 0)], 'steel', 'bright', t=0.036)
    for z in (0.98, 1.12, 1.26): w.band(z, 0.052, 0.07, 'gold')
    w.wrap(-0.5, -0.2, 0.046, 'leather', turns=5); w.wrap(0.1, 0.4, 0.046, 'leather', turns=5); w.pommel(-0.64, 0.06, 'gold')

@weapon
def whirling_reaper(w):  # the Battle Axe: two steel fans, their edges sawn, a wooden haft through a brass eye
    w.haft(-0.6, 1.46, 0.044, 'woodlight')
    for s in (1, -1):
        o = [(0.04, 1.0), (0.14, 0.98), (0.3, 0.84), (0.46, 0.62), (0.47, 0.76), (0.56, 0.84), (0.52, 0.92), (0.61, 1.02), (0.55, 1.1), (0.62, 1.2), (0.54, 1.28), (0.57, 1.4), (0.47, 1.44), (0.46, 1.6), (0.3, 1.38), (0.14, 1.24), (0.04, 1.22)]
        w.plate(o if s > 0 else flip(o), t=0.042, inset=0.08, col='steel', edge='bright', cut=lambda x, z: abs(x) > 0.44)
        w.box((0.1 * s, 0, 1.11), (0.05, 0.055, 0.09), 'grey', 'steel', bev=0.5)
    w.ball((0, 0, 1.11), (0.09, 0.08, 0.15), 'grey', sides=8, top=C('steel'))
    for z in (0.95, 1.27): w.band(z, 0.05, 0.07, 'brass')
    w.wrap(-0.45, -0.1, 0.048, 'leather', turns=6); w.wrap(0.5, 0.8, 0.048, 'cord', 'leather', turns=5); w.pommel(-0.64, 0.06, 'brass'); w.ball((0, 0, 1.46), 0.052, 'brass', sides=8, rings=4)

@weapon
def bonesplitter_greataxe(w):  # the Whirlwind Axe: a round-shouldered steel head bound on in dark iron, a barbed lower horn
    w.haft(-0.6, 1.4, 0.044, 'wooddark')
    w.plate(smooth([(0.05, 0.98, 1), (0.16, 0.92), (0.22, 0.72), (0.2, 0.56, 1), (0.34, 0.66), (0.42, 0.62, 1), (0.52, 0.9), (0.5, 1.16), (0.4, 1.4), (0.24, 1.52, 1), (0.22, 1.38), (0.12, 1.3), (0.05, 1.3, 1)], 3, closed=True), t=0.04, inset=0.085, col='steel', edge='bright', cut=lambda x, z: x > 0.3 or z > 1.4)
    w.plate([(-0.04, 1.02), (-0.16, 0.98), (-0.28, 1.06), (-0.2, 1.14), (-0.3, 1.26), (-0.16, 1.26), (-0.04, 1.3)], t=0.055, inset=0.03, col='grey', edge='bright')
    for k in range(4): w.band(0.98 + 0.11 * k, 0.075, 0.1, 'dark' if k % 2 else 'grey', fat=1.2)
    w.wrap(-0.45, -0.1, 0.048, 'leather', turns=6); w.wrap(0.45, 0.8, 0.048, 'red', 'crimson', turns=6); w.spike((0, 0, 1.4), (0, 0, 1), 0.14, 0.055, 'grey', 'bright'); w.pommel(-0.64, 0.06, 'grey')

@weapon
def headsmans_cleaver(w):  # the Executioner's Cleaver: a slab of steel broken along its edge, gold-backed, spurs behind
    w.haft(-0.6, 1.5, 0.044, 'dark')
    w.plate([(0.0, 0.72), (0.3, 0.6), (0.38, 0.72), (0.48, 0.7), (0.47, 0.86), (0.55, 0.9), (0.5, 1.02), (0.57, 1.14), (0.52, 1.3), (0.62, 1.56), (0.4, 1.58), (0.0, 1.5)], t=0.036, inset=0.06, col=(0xa8a49c, 'm'), edge='bright', cut=lambda x, z: x > 0.3)
    w.plate([(-0.06, 0.68), (0.08, 0.66), (0.1, 1.1), (0.14, 1.48), (0.6, 1.58), (0.68, 1.7), (0.3, 1.68), (0.02, 1.62), (-0.08, 1.5)], t=0.056, inset=0.025, col='gold', edge='palegold')
    w.band(1.16, 0.045, 0.08, 'dark', sides=8, at=(0.3, 0), axis='y')
    for z in (0.82, 1.1, 1.38): w.spike((-0.06, 0, z), (-1, 0, 0.35), 0.17, 0.045, 'grey', 'bright')
    w.wrap(-0.45, -0.1, 0.048, 'leatherdark', 'soot', turns=6); w.wrap(0.3, 0.6, 0.048, 'leatherdark', 'soot', turns=5); w.spike((0, 0, -0.58), (0, 0, -1), 0.15, 0.055, 'gold', 'palegold')

@weapon
def runeglass_reaper(w):  # the Arcanite Reaper: two great blades sweeping forward like jaws from a pale skull
    w.haft(-0.6, 1.2, 0.044, 'blued')
    up = smooth([(0.05, 1.3, 1), (0.05, 1.5), (0.14, 1.72), (0.36, 1.86), (0.72, 1.92, 1), (0.62, 1.76), (0.68, 1.62, 1), (0.46, 1.54), (0.38, 1.4), (0.3, 1.24, 1)], 3, closed=True)
    w.plate(up, t=0.036, inset=0.055, col='steel', edge='bright', inner='blued', inner_w=0.02, cut=lambda x, z: x > 0.24 or z > 1.7)
    dn = smooth([(0.05, 1.1, 1), (0.04, 0.92), (0.1, 0.72), (0.3, 0.56), (0.7, 0.44, 1), (0.6, 0.62), (0.68, 0.76, 1), (0.46, 0.88), (0.38, 1.0), (0.3, 1.18, 1)], 3, closed=True)
    w.plate(dn, t=0.036, inset=0.055, col='steel', edge='bright', inner='blued', inner_w=0.02, cut=lambda x, z: x > 0.24 or z < 0.7)
    w.skull((0.16, 0, 1.23), 0.25, (0xc4d4e4, 'c'), 'g_ice', jaw=True, rot=rot(90, 'Z'))
    w.horn([(-0.02, 0, 1.2), (-0.18, 0, 1.24), (-0.3, 0, 1.42)], 0.06, 'blued', 'bright')
    for z in (0.62, 0.86): w.band(z, 0.05, 0.07, 'steel')
    for k in range(4): w.spike((0, 0, 0.1 + 0.13 * k), ((-1) ** k, 0, 0.35), 0.1, 0.024, 'blued', 'bright')
    w.wrap(-0.48, -0.05, 0.046, 'blue', 'navy', turns=7); w.spike((0, 0, -0.58), (0, 0, -1), 0.18, 0.05, 'blued', 'bright')

# ── One-handed maces ──────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def cooks_mallet(w):  # Cookie's Tenderizer: his great rolling pin, handles at both ends
    r = 0.115; tones = [C('woodlight') * k for k in (1.0, 0.9, 1.1, 0.96, 1.06, 0.88, 1.12, 0.94, 1.02, 0.9)]
    ring = lambda z, q: [V((math.cos(2 * math.pi * k / 10) * q, math.sin(2 * math.pi * k / 10) * q, z)) for k in range(10)]
    w.loft([ring(0.12, r * 0.8), ring(0.15, r), ring(0.45, r * 1.03), ring(0.72, r), ring(0.75, r * 0.8)], [[t * 0.8 for t in tones], tones, [t * 1.06 for t in tones], [t * 1.15 for t in tones]])
    for z0, z1 in ((-0.2, 0.12), (0.75, 0.95)):
        w.haft(z0, z1, 0.036, 'wood', taper=1); w.band((z0 if z0 < 0 else z1), 0.04, 0.06, 'wood', fat=1.35)
    w.band(0.13, 0.06, 0.04, 'grey', sides=10); w.band(0.74, 0.06, 0.04, 'grey', sides=10)

@weapon
def vigil_mace(w):  # the Hand of Righteousness: a white hammer in a gold cross-frame, a great blue stone at its heart
    w.haft(-0.3, 0.68, 0.036, 'white')
    for s in (1, -1): w.box((0.17 * s, 0, 0.8), (0.075, 0.1, 0.12), 'white', 'bright', bev=0.35); w.box((0.255 * s, 0, 0.8), (0.018, 0.115, 0.135), 'gold', 'palegold', bev=0.3)
    w.box((0, 0, 0.8), (0.11, 0.085, 0.095), 'gold', 'palegold', bev=0.3)
    w.plate(both([(0, 0.62), (0.05, 0.68), (0.06, 0.8), (0.05, 0.92), (0, 1.08)]), t=0.1, inset=0.03, col='gold', edge='palegold', eth=0.05)
    w.gem((0, -0.095, 0.8), 0.052, 'g_blue', 'palegold'); w.band(0.6, 0.045, 0.06, 'gold'); w.band(0.2, 0.04, 0.04, 'gold')
    w.wrap(-0.24, 0.1, 0.04, 'red', 'crimson', turns=6); w.pommel(-0.32, 0.055, 'gold')

@weapon
def troll_skullcrusher(w):  # the Hand of Antu'sul: a fluted red-wood club shod in studded iron, a red stone in its cheek
    w.tube([(0, 0, -0.3), (0, 0, 0.1), (0, 0, 0.42), (0, 0, 0.62)], [0.04, 0.045, 0.085, 0.11], [[C((0x8a4a30, 'c')) * k for k in (1, 0.74, 1.1, 0.74, 1, 0.74, 1.1, 0.74)]] * 3)
    ring = lambda z, q: [V((math.cos(2 * math.pi * (k + .5) / 8) * q, math.sin(2 * math.pi * (k + .5) / 8) * q * 0.9, z)) for k in range(8)]
    w.loft([ring(0.56, 0.125), ring(0.6, 0.14), ring(0.64, 0.135), ring(0.86, 0.165), ring(0.93, 0.12)], [C('dark'), C('steel'), C('grey') * 1.1, C('steel') * 1.15])
    for k in range(4):
        a = math.pi / 2 * k + math.pi / 4
        for z in (0.7, 0.82): w.spike((math.cos(a) * 0.13, math.sin(a) * 0.12, z), (math.cos(a), math.sin(a), 0.1), 0.085, 0.036, 'steel', 'bright', sides=4)
    w.gem((0, -0.135, 0.755), 0.04, 'g_red', 'brass')
    w.wrap(-0.26, 0.02, 0.046, 'leather', 'leatherdark', turns=5); w.band(-0.3, 0.045, 0.05, 'grey')

@weapon
def anvilbreaker(w):  # Ironfoe: a huge square dwarven block framed in steel, a burning rune on each face
    w.haft(-0.3, 0.66, 0.038, 'wooddark')
    w.box((0, 0, 0.8), (0.2, 0.13, 0.17), 'grey', 'steel', bev=0.2)
    for s in (1, -1): w.box((0.185 * s, 0, 0.8), (0.04, 0.145, 0.185), 'steel', 'bright', bev=0.35)
    w.box((0, 0, 0.63), (0.1, 0.09, 0.035), 'brass', 'palegold'); w.box((0, 0, 0.985), (0.07, 0.07, 0.03), 'brass', 'palegold')
    rune = [(-0.02, -0.11), (0.03, -0.03), (0.09, -0.06), (0.05, 0.02), (0.08, 0.1), (0.01, 0.05), (-0.06, 0.11), (-0.04, 0.02), (-0.1, -0.02), (-0.03, -0.03)]
    for y in (-0.132, 0.132): w.plate(move(rune, z=0.8), t=0.012, inset=0.014, col='g_yellow', edge='g_fire', y=y)
    for z in (0.12, 0.36): w.band(z, 0.042, 0.05, 'brass')
    w.wrap(-0.24, 0.08, 0.042, 'leather', turns=6); w.box((0, 0, -0.33), (0.055, 0.055, 0.045), 'brass', 'palegold', bev=0.4)

@weapon
def lightstone_hammer(w):  # the Aurastone Hammer: a carved teal stone in a gold cage, wings at its crown
    w.haft(-0.3, 0.66, 0.036, 'gold')
    w.box((0, 0, 0.8), (0.17, 0.115, 0.115), (0x4a9a98, 'c'), (0x9adcd0, 'c'), bev=0.45)
    for s in (1, -1): w.box((0.165 * s, 0, 0.8), (0.03, 0.125, 0.125), 'gold', 'palegold', bev=0.4)
    for y in (-0.112, 0.112): w.plate(both(move([(0, -0.07), (0.05, -0.05), (0.03, 0), (0.05, 0.05), (0, 0.07)], z=0.8)), t=0.012, inset=0.012, col='g_teal', edge='g_teal', y=y)
    w.box((0, 0, 0.93), (0.06, 0.06, 0.03), 'gold', 'palegold'); w.box((0, 0, 0.67), (0.07, 0.07, 0.03), 'gold', 'palegold')
    for s in (1, -1): w.horn([(0.03 * s, 0, 0.94), (0.12 * s, 0, 1.0), (0.14 * s, 0, 1.13)], 0.032, 'gold', 'palegold', squash=0.6)
    w.gem((0, -0.05, 0.97), 0.03, 'gemblue', 'palegold'); w.wrap(-0.24, 0.12, 0.04, 'teal', 'tealdark', turns=6); w.pommel(-0.33, 0.055, 'gold')

@weapon
def dawnmaul(w):  # the Ardent Custodian: a faceted gold hammer, square-faced and pointed above, blue stones set in it
    w.haft(-0.3, 0.66, 0.036, 'palegold')
    for s in (1, -1):
        r = lambda x, h, d: [V((x * s, -d, 0.8 - h)), V((x * s, d, 0.8 - h)), V((x * s, d, 0.8 + h * 0.55)), V((x * s, 0, 0.8 + h * 1.15)), V((x * s, -d, 0.8 + h * 0.55))]
        k = C('gold'); w.loft([r(0, 0.09, 0.085), r(0.1, 0.1, 0.095), r(0.21, 0.145, 0.135), r(0.25, 0.115, 0.105)], [[k * 0.7, k * 0.9, k * 1.3, k * 1.25, k], [k * 0.75, k, k * 1.4, k * 1.3, k * 1.1], [C('palegold')] * 5], cap0=False)
    w.gem((0.12, -0.105, 0.8), 0.04, 'g_blue', 'palegold'); w.gem((-0.12, -0.105, 0.8), 0.04, 'g_blue', 'palegold')
    w.plate(both([(0, 0.62), (0.055, 0.68), (0.055, 0.88), (0, 1.12)]), t=0.105, inset=0.03, col='gold', edge='palegold', eth=0.05)
    w.gem((0, -0.105, 0.83), 0.026, 'g_white', None); w.band(0.6, 0.044, 0.08, 'gold'); w.gem((0, -0.046, 0.5), 0.022, 'gemblue', 'gold')
    w.wrap(-0.24, 0.2, 0.04, 'cloth', 'gold', turns=6); w.pommel(-0.33, 0.055, 'gold')

@weapon
def thornclaw(w):  # the Bough of Deterioration's one-handed kin: a rotted branch splitting into claws round a green rot
    w.tube([(0, 0, -0.32), (0.02, 0, 0.0), (-0.02, 0, 0.3), (0.01, 0, 0.55), (0, 0, 0.72)], [0.036, 0.042, 0.045, 0.07, 0.1], [[C('bark') * k for k in (1, 0.7, 1.15, 0.8, 1.05, 0.72, 1.1)]] * 4, sides=7)
    for k in range(5):
        a = 2 * math.pi * k / 5 + 0.3; c, s = math.cos(a), math.sin(a)
        w.horn([(c * 0.06, s * 0.06, 0.66), (c * 0.17, s * 0.14, 0.8), (c * 0.13, s * 0.11, 0.98), (c * 0.03, s * 0.03, 1.1)], 0.045, 'bark', 'moss')
    w.ball((0, 0, 0.84), (0.085, 0.085, 0.11), 'g_fel', sides=8, rings=6)
    for k, (z, a) in enumerate(((0.2, 0.2), (0.36, 2.8), (0.5, 1.2), (0.6, 4.6))): w.spike((0.04 * math.cos(a), 0.04 * math.sin(a), z), (math.cos(a), math.sin(a), 0.6), 0.13, 0.024, 'bark', 'bone')
    for a in (0.4, 2.7): w.feather((0.05 * math.cos(a), -0.05, 0.6), (math.cos(a), -0.5, 0.1), 0.14, 0.04, 'moss', 'green')
    w.wrap(-0.24, 0.02, 0.046, 'red', 'crimson', turns=5)

# ── Two-handed maces ──────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def foremans_maul(w):  # Smite's Mighty Hammer: a great waisted boulder lashed on with cord
    w.haft(-0.6, 1.25, 0.048, 'wood')
    def rock(x, r, j): return [V((x, math.cos(2 * math.pi * k / 9) * r * (1 + 0.05 * math.sin(k * 2.1 + j)), 1.3 + math.sin(2 * math.pi * k / 9) * r * (1 + 0.06 * math.cos(k * 1.7 + j)))) for k in range(9)]
    s = C('palestone'); w.loft([rock(-0.33, 0.12, 1), rock(-0.29, 0.18, 1), rock(-0.17, 0.205, 2), rock(-0.05, 0.155, 3), rock(0.05, 0.155, 3), rock(0.17, 0.205, 4), rock(0.29, 0.18, 5), rock(0.33, 0.12, 5)], [s * 1.05, s * 0.95, s * 0.86, s * 0.6, s * 0.86, s * 0.95, s * 1.05])
    for x in (-0.03, 0.03): w.band(1.3, 0.15, 0.05, 'leather', sides=9, at=(x, 0), axis='x', fat=1.14)
    for s in (1, -1): w.tube([(0.05 * s, -0.02, 1.12), (0.0, -0.16, 1.3), (-0.05 * s, -0.02, 1.48)], 0.022, 'cord', sides=5); w.tube([(0.05 * s, 0.02, 1.12), (0.0, 0.16, 1.3), (-0.05 * s, 0.02, 1.48)], 0.022, 'cord', sides=5)
    w.wrap(0.85, 1.12, 0.056, 'cord', 'leather', turns=5); w.wrap(-0.45, -0.05, 0.052, 'leather', turns=6); w.wrap(0.25, 0.55, 0.052, 'leather', turns=5); w.band(-0.6, 0.05, 0.07, 'grey')

@weapon
def vigil_maul(w):  # Mograine's Might: a pale haft banded in gold, a prow of blue-white steel between four gold wings
    w.haft(-0.6, 1.1, 0.042, 'white')
    o = both([(0, 0.98), (0.12, 1.02), (0.2, 1.16), (0.17, 1.36), (0.08, 1.56), (0, 1.68)])
    w.plate(o, t=0.1, inset=0.1, col=(0x7a90c8, 'm'), edge='ice', eth=0.012)
    for s in (1, -1):
        f = (lambda q: q) if s > 0 else flip
        w.plate(f([(0.08, 0.98), (0.2, 0.98), (0.32, 1.12), (0.34, 1.34), (0.26, 1.6), (0.24, 1.38), (0.2, 1.22), (0.1, 1.12)]), t=0.05, inset=0.03, col='gold', edge='palegold')
        w.horn([(0, 0.05 * s, 1.0), (0, 0.17 * s, 1.14), (0, 0.17 * s, 1.36), (0, 0.1 * s, 1.52)], 0.05, 'gold', 'palegold')
    w.gem((0, -0.1, 1.24), 0.045, 'g_ice', 'gold')
    for z in (0.92, 0.78, 0.4): w.band(z, 0.05, 0.08, 'gold')
    w.wrap(-0.45, -0.05, 0.046, 'red', 'crimson', turns=7); w.box((0, 0, -0.64), (0.07, 0.07, 0.06), 'gold', 'palegold', bev=0.4)

@weapon
def earthshaker_maul(w):  # the Hammer of the Titans: a squared grey boulder on a haft wound thick with red bands
    w.haft(-0.6, 1.2, 0.046, 'wooddark')
    w.box((0, 0, 1.36), (0.34, 0.2, 0.2), 'stone', 'stonelight', bev=0.35)
    for s in (1, -1): w.box((0.31 * s, 0, 1.36), (0.06, 0.215, 0.215), 'stonedark', 'stone', bev=0.4)
    for x in (-0.1, 0.1): w.box((x, 0, 1.36), (0.035, 0.212, 0.212), 'red', (0xd85040, 'c'), bev=0.3)
    for y in (-0.2, 0.2): w.plate(move([(-0.06, -0.1), (0.0, -0.13), (0.06, -0.1), (0.03, 0), (0.06, 0.1), (0, 0.13), (-0.06, 0.1), (-0.03, 0)], z=1.36, s=0.62), t=0.012, inset=0.015, col='g_blue', edge='g_blue', y=y)
    w.wrap(0.78, 1.16, 0.072, 'red', 'crimson', turns=6); w.wrap(-0.45, -0.05, 0.05, 'red', 'crimson', turns=6); w.box((0, 0, -0.63), (0.075, 0.075, 0.06), 'stone', 'stonelight', bev=0.5)

@weapon
def emberhand_maul(w):  # Sulfuras: a red-hot block bristling with orange crystal spikes, a twisted molten haft
    tones = [C('emberred') * k for k in (1.1, 0.6, 1.3, 0.6, 1.1, 0.6)]
    pts = [(0, 0, -0.55 + 0.19 * i) for i in range(10)]; rings = []
    for i, p in enumerate(pts): rings.append([V(p) + V((math.cos(2 * math.pi * k / 6 + i * 0.7) * 0.05, math.sin(2 * math.pi * k / 6 + i * 0.7) * 0.05, 0)) for k in range(6)])
    w.loft(rings, [tones] * 9)
    w.tube([(0.052 * math.cos(i * 1.1), 0.052 * math.sin(i * 1.1), -0.45 + 0.095 * i) for i in range(17)], 0.014, 'g_fire', sides=4)
    w.box((0, 0, 1.34), (0.24, 0.18, 0.19), 'emberred', 'copper', bev=0.3)
    for y in (-0.182, 0.182): w.plate(move(smooth([(-0.14, -0.1, 1), (-0.02, -0.03), (0.0, -0.12), (0.08, -0.02), (0.15, -0.08, 1), (0.12, 0.08), (0.02, 0.05), (-0.03, 0.13), (-0.08, 0.03), (-0.15, 0.09, 1)], 2, closed=True), z=1.34), t=0.012, inset=0.014, col='g_fire', edge='g_red', y=y)
    P = ('orange', 'g_yellow')
    for at, d, L, r in (((0.2, 0, 1.34), (1, 0, 0), 0.3, 0.13), ((-0.2, 0, 1.34), (-1, 0, 0), 0.3, 0.13), ((0, 0, 1.5), (0, 0, 1), 0.32, 0.12), ((0.18, 0, 1.48), (1, 0, 1), 0.26, 0.08), ((-0.18, 0, 1.48), (-1, 0, 1), 0.26, 0.08),
                        ((0.18, 0, 1.2), (1, 0, -0.8), 0.2, 0.07), ((-0.18, 0, 1.2), (-1, 0, -0.8), 0.2, 0.07), ((0.08, -0.16, 1.44), (0.4, -1, 0.5), 0.2, 0.07), ((-0.08, 0.16, 1.44), (-0.4, 1, 0.5), 0.2, 0.07)):
        w.crystal(at, d, L, r, (0xf0a040, 'c'), (0xffe08a, 'c'), sides=4, base=0.8)
    for a in (0, 120, 240): w.crystal((0, 0, -0.56), (math.cos(math.radians(a)) * 0.9, math.sin(math.radians(a)) * 0.9, -0.6), 0.16, 0.045, (0xf0a040, 'c'), (0xffe08a, 'c'), sides=4)
    w.band(1.12, 0.07, 0.08, 'copper'); w.band(-0.5, 0.055, 0.07, 'copper')

@weapon
def ashfall(w):  # the Doomhammer: a great square block of black stone capped in studded iron, a wolf's brand, a spiked butt
    w.haft(-0.6, 1.16, 0.046, 'soot')
    w.box((0, 0, 1.34), (0.2, 0.17, 0.17), (0x4a4650, 'c'), (0x7a7684, 'c'), bev=0.2)
    for s in (1, -1):
        w.box((0.26 * s, 0, 1.34), (0.075, 0.2, 0.2), 'dark', 'steel', bev=0.4)
        w.box((0.345 * s, 0, 1.34), (0.02, 0.15, 0.15), 'grey', 'steel', bev=0.4)
        for z in (-0.12, 0, 0.12):
            for y in (-0.2, 0.2): w.ball((0.26 * s, y, 1.34 + z), 0.024, 'steel', sides=6, rings=4)
    for y in (-0.168, 0.168): w.plate(both(move([(0, -0.12), (0.04, -0.06), (0.05, 0.02), (0.11, 0.12), (0.03, 0.07), (0, 0.05)], z=1.34)), t=0.014, inset=0.014, col='g_fire', edge='g_red', y=y)
    w.box((0, 0, 1.13), (0.085, 0.085, 0.045), 'dark', 'steel', bev=0.4); w.box((0, 0, 1.53), (0.07, 0.07, 0.03), 'dark', 'steel', bev=0.4); w.spike((0, 0, 1.55), (0, 0, 1), 0.12, 0.05, 'grey', 'bright')
    w.wrap(-0.45, 0.35, 0.052, 'crimson', 'soot', turns=11); w.band(0.44, 0.052, 0.07, 'grey'); w.band(-0.52, 0.052, 0.07, 'grey')
    w.spike((0, 0, -0.56), (0, 0, -1), 0.2, 0.06, 'dark', 'bright', sides=6)

@weapon
def dawnforge(w):  # Verigan's Fist: a massive gold hammer, faceted, set with blue stones, wings swept back from it
    w.haft(-0.6, 1.16, 0.044, 'white')
    ring = lambda x, r: [V((x, math.cos(2 * math.pi * (k + .5) / 8) * r, 1.34 + math.sin(2 * math.pi * (k + .5) / 8) * r)) for k in range(8)]
    g, l, wh = C('gold'), C('palegold'), C('gold') * 1.12
    w.loft([ring(-0.38, 0.15), ring(-0.35, 0.21), ring(-0.27, 0.21), ring(-0.24, 0.165), ring(-0.1, 0.15), ring(0.1, 0.15), ring(0.24, 0.165), ring(0.27, 0.21), ring(0.35, 0.21), ring(0.38, 0.15)], [l, g, l, wh, wh * 0.9, wh, l, g, l])
    w.box((0, 0, 1.34), (0.085, 0.18, 0.19), 'gold', 'palegold', bev=0.35)
    w.gem((0, -0.185, 1.34), 0.075, 'g_yellow', 'palegold', sides=8)
    for s in (1, -1):
        w.gem((0.17 * s, -0.15, 1.34), 0.05, 'gemblue', 'palegold')
        f = (lambda q: q) if s > 0 else flip
        for y in (-0.09, 0.09): w.plate(f([(0.04, 1.48), (0.14, 1.5), (0.34, 1.62), (0.42, 1.8), (0.28, 1.72), (0.24, 1.84), (0.16, 1.7), (0.06, 1.62)]), t=0.02, inset=0.025, col='gold', edge='palegold', y=y)
    w.spike((0, 0, 1.5), (0, 0, 1), 0.28, 0.08, 'gold', 'palegold', sides=6)
    for z in (1.08, 0.92, 0.4): w.band(z, 0.052, 0.08, 'gold')
    w.wrap(-0.45, 0.0, 0.048, 'blue', 'navy', turns=7); w.pommel(-0.64, 0.075, 'gold')

@weapon
def moonbough(w):  # the Branch of Nordrassil: living wood that divides into antlers round an amber moon, leaves on it
    w.tube([(0, 0, -0.62), (0.03, 0, -0.2), (-0.03, 0, 0.3), (0.02, 0, 0.8), (0, 0, 1.18)], [0.04, 0.046, 0.05, 0.055, 0.085], [[C('bark') * k for k in (1.1, 0.75, 1.25, 0.85, 1.15, 0.75, 1.2)]] * 4, sides=7)
    w.tube([(0.06 * math.cos(i * 0.9), 0.06 * math.sin(i * 0.9), -0.1 + 0.1 * i) for i in range(12)], 0.018, 'moss', sides=5)
    for s in (1, -1):
        w.horn([(0.03 * s, 0, 1.1), (0.2 * s, 0, 1.24), (0.28 * s, 0, 1.5), (0.16 * s, 0, 1.8)], 0.06, 'bark', 'bone')
        w.horn([(0.22 * s, 0, 1.3), (0.37 * s, 0, 1.38), (0.46 * s, 0, 1.56)], 0.035, 'bark', 'bone'); w.horn([(0.27 * s, 0, 1.5), (0.38 * s, 0, 1.64), (0.36 * s, 0, 1.82)], 0.028, 'bark', 'bone')
        for d, z in (((s, -0.5, 0.2), 1.2), ((s, -0.4, -0.6), 1.12), ((s * 0.6, -0.5, 0.6), 1.55)): w.feather((0.16 * s, -0.03, z), d, 0.17, 0.045, 'green', 'moss')
    w.ball((0, 0, 1.42), 0.125, 'g_fire', sides=12, rings=8, top=C('g_yellow'))
    for a in (90, 210, 330): w.horn([(math.cos(math.radians(a)) * 0.06, math.sin(math.radians(a)) * 0.06, 1.16), (math.cos(math.radians(a)) * 0.15, math.sin(math.radians(a)) * 0.15, 1.34), (math.cos(math.radians(a)) * 0.07, math.sin(math.radians(a)) * 0.07, 1.56)], 0.034, 'bark', 'woodlight')
    w.wrap(-0.45, -0.1, 0.054, 'leather', 'leatherdark', turns=6)

# ── Daggers ───────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def thiefs_knife(w):  # the Thief's Blade: a broad little scimitar clipped at the tip, a leaf-shaped gold guard, a tan grip
    w.plate(smooth([(-0.04, 0.08, 1), (-0.06, 0.26), (-0.06, 0.46), (-0.1, 0.62, 1), (0.0, 0.64), (0.1, 0.72, 1), (0.12, 0.52), (0.09, 0.3), (0.05, 0.08, 1)], 4, closed=True), t=0.024, inset=0.034, col='steel', edge='bright', cut=lambda x, z: x > 0.03 or z > 0.55)
    w.plate(smooth([(0, 0.0), (0.09, 0.02), (0.14, -0.02, 1), (0.12, 0.08), (0.05, 0.09), (0, 0.13, 1), (-0.05, 0.09), (-0.12, 0.08), (-0.14, 0.0, 1), (-0.09, 0.02)], 2, closed=True), t=0.036, inset=0.018, col='gold', edge='palegold', eth=0.014)
    w.wrap(-0.17, 0.0, 0.028, 'tan', 'leather', turns=5); w.pommel(-0.2, 0.042, 'gold')

@weapon
def scarlet_kris(w):  # the Scarlet Kris: a teal blade in waves, red scrollwork down it, a curled teal guard
    w.blade([(0.07, .055), (0.14, .06), (0.2, .045), (0.28, .06), (0.36, .04), (0.45, .05), (0.52, .03), (0.6, .028), (0.7, 0)], 'teal', (0xb8ece0, 'm'), core='redmetal', t=0.024, edge_w=0.3, core_w=0.34, bend=lambda z: 0.03 * math.sin(z * 19))
    for s in (1, -1): w.horn([(0, 0, 0.05), (0.08 * s, 0, 0.035), (0.13 * s, 0, 0.09), (0.09 * s, 0, 0.15)], 0.03, 'teal', 'gold')
    w.gem((0, -0.028, 0.05), 0.02, 'gemred', 'gold'); w.wrap(-0.17, 0.03, 0.027, 'red', 'crimson', turns=5); w.pommel(-0.2, 0.038, 'teal')

@weapon
def crystalfang(w):  # the Fang of the Crystal Spider: a long curved fang, spider's legs for a guard, a bright stone
    w.plate(smooth([(-0.05, 0.08, 1), (-0.05, 0.3), (-0.02, 0.5), (0.1, 0.74, 1), (0.085, 0.5), (0.07, 0.3), (0.05, 0.08, 1)], 4, closed=True), t=0.028, inset=0.035, col=(0xd0966a, 'm'), edge=(0xffe4c0, 'm'), inner=(0x8a4a34, 'm'), inner_w=0.01)
    for s in (1, -1):
        for d, L in ((0.18, 0.15), (0.05, 0.12), (-0.09, 0.09)): w.horn([(0.02 * s, 0, 0.06), (0.09 * s, -0.01, 0.06 + d * 0.8), (0.15 * s, 0, 0.02 + d)], 0.017, 'redmetal', 'copper', sides=5)
    w.gem((0, -0.03, 0.06), 0.028, 'g_green', 'copper'); w.wrap(-0.17, 0.03, 0.028, 'violet', 'soot', turns=5); w.ball((0, 0, -0.205), (0.045, 0.04, 0.05), 'redmetal', sides=7)

@weapon
def emberedge(w):  # Alcor's Sunrazor: a pale blade in broad waves, four gold leaves for a guard, a ringed gold grip
    w.blade([(0.11, .055), (0.19, .068), (0.27, .046), (0.36, .064), (0.45, .042), (0.53, .055), (0.62, .035), (0.76, 0)], (0xf4e8c0, 'm'), 'white', core=(0xe8c878, 'm'), t=0.024, core_w=0.2, bend=lambda z: 0.018 * math.sin(z * 18), tip='bright')
    for s in (1, -1):
        f = (lambda o: o) if s > 0 else flip
        w.plate(f([(0, 0.03), (0.07, 0.0), (0.16, 0.03), (0.09, 0.07), (0, 0.1)]), t=0.026, inset=0.018, col='gold', edge='palegold'); w.plate(f([(0, 0.06), (0.06, 0.09), (0.085, 0.18), (0.03, 0.14), (0, 0.12)]), t=0.03, inset=0.015, col='gold', edge='palegold')
    for k in range(4): w.band(-0.14 + 0.045 * k, 0.027, 0.04, 'gold', fat=1.15)
    w.gem((0, -0.03, 0.06), 0.022, 'g_fire', 'palegold'); w.spike((0, 0, -0.16), (0, 0, -1), 0.09, 0.035, 'gold', 'palegold', sides=6)

@weapon
def cinderfang(w):  # Perdition's Blade: a blade of fire with thorns at its sides, a black star of a guard with a fiery eye
    w.plate(both([(0, 0.1), (0.07, 0.12), (0.075, 0.22), (0.14, 0.32), (0.07, 0.34), (0.065, 0.46), (0.1, 0.56), (0.045, 0.58), (0, 0.84)]), t=0.028, inset=0.034, col='g_fire', edge='g_red', inner='g_yellow', inner_w=0.012)
    for a in (0, 45, 135, 180, 225, 315): w.spike((math.cos(math.radians(a)) * 0.03, 0, 0.06 + math.sin(math.radians(a)) * 0.03), (math.cos(math.radians(a)), 0, math.sin(math.radians(a))), 0.12 if a % 90 == 0 else 0.1, 0.03, 'black', 'copper', squash=0.8)
    w.ball((0, 0, 0.06), (0.062, 0.045, 0.062), 'black', sides=8); w.gem((0, -0.036, 0.06), 0.03, 'g_fire', 'copper')
    w.wrap(-0.17, 0.0, 0.028, 'emberred', 'soot', turns=5); w.spike((0, 0, -0.17), (0, 0, -1), 0.08, 0.036, 'black', 'copper')

@weapon
def nightsting(w):  # the Core Hound Tooth: a great chipped grey tooth, fire in its cracks, on a red-wound grip
    w.plate(smooth([(-0.075, 0.06, 1), (-0.09, 0.28), (-0.07, 0.46), (-0.02, 0.5, 1), (-0.03, 0.58, 1), (0.08, 0.76), (0.2, 0.86, 1), (0.13, 0.6), (0.085, 0.35), (0.07, 0.06, 1)], 4, closed=True), t=0.036, inset=0.045, col=(0x6a6066, 'm'), edge=(0xe4dcd0, 'm'), inner=(0x3e2c32, 'm'), inner_w=0.012, cut=lambda x, z: x > 0.03 or z > 0.5)
    for o in ([(-0.02, 0.14), (0.02, 0.24), (-0.02, 0.33), (0.03, 0.46), (0.008, 0.33), (0.045, 0.24)], [(-0.05, 0.3), (-0.02, 0.42), (0.03, 0.58), (-0.0, 0.42)]):
        for y in (-0.024, 0.024): w.plate(o, t=0.012, inset=0.006, col='g_red', edge='g_red', y=y)
    w.band(0.06, 0.07, 0.06, 'dark'); w.guard(0.04, 0.1, 'dark', h=0.03, sweep=-0.02)
    for s in (1, -1): w.spike((0.09 * s, 0, 0.03), (s, 0, 0.5), 0.09, 0.024, 'dark', 'bright')
    w.wrap(-0.17, 0.02, 0.029, 'crimson', 'soot', turns=5); w.skull((0, -0.005, -0.215), 0.045, 'bone', 'soot', jaw=False)

# ── Polearms ──────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def tribal_spear(w):  # the Headhunter's Spear: a long ribbed iron leaf on an ash pole, green wound, feathers at the neck
    w.haft(-1.0, 1.6, 0.034, 'ash')
    w.blade([(1.6, .045), (1.66, .1), (1.74, .06), (1.86, .085), (2.3, 0)], 'steel', 'bright', t=0.034)
    w.wrap(1.4, 1.6, 0.04, 'green', 'moss', turns=4); w.wrap(-0.2, 0.25, 0.038, 'leather', turns=6)
    for k in range(4): w.feather((0.035 * (-1) ** k, -0.02, 1.42), ((-1) ** k * (0.35 + 0.2 * (k // 2)), -0.2, -1), 0.26, 0.032, 'red' if k % 2 else 'cloth', 'crimson' if k % 2 else 'red')
    w.spike((0, 0, -1.0), (0, 0, -1), 0.14, 0.036, 'grey', 'bright')

@weapon
def crimson_halberd(w):  # the Scarlet halberds: a great crescent sweeping up to a horn, a beaked wing behind, a short point, a red pennant
    w.haft(-1.0, 1.6, 0.036, 'wooddark')
    o = smooth([(0.03, 1.52, 1), (0.16, 1.58), (0.25, 1.74), (0.27, 2.0, 1), (0.46, 1.7), (0.5, 1.4), (0.42, 1.16), (0.26, 0.98, 1), (0.27, 1.18), (0.18, 1.32), (0.03, 1.36, 1)], 4, closed=True)
    w.plate(o, t=0.03, inset=0.06, col='steel', edge='bright', cut=lambda x, z: x > 0.25)
    w.plate([(-0.03, 1.38), (-0.18, 1.34), (-0.38, 1.16), (-0.32, 1.38), (-0.4, 1.56), (-0.14, 1.52), (-0.03, 1.5)], t=0.03, inset=0.03, col='steel', edge='bright')
    w.blade([(1.6, .04), (1.7, .06), (2.02, 0)], 'steel', 'bright', t=0.03)
    for z in (1.34, 1.54): w.band(z, 0.042, 0.07, 'gold')
    w.plate(smooth([(-0.02, 1.3, 1), (-0.2, 1.24), (-0.36, 1.28, 1), (-0.27, 1.14), (-0.34, 0.96, 1), (-0.18, 0.98), (-0.02, 0.9, 1)], 3, closed=True), t=0.01, inset=0.02, col='red', edge='crimson')
    for y in (-0.01, 0.01): w.plate(both(move([(0, -0.09), (0.05, -0.02), (0.02, 0.0), (0, 0.09)], z=1.12, x=0)) and [(x - 0.13, z) for x, z in both(move([(0, -0.09), (0.05, -0.02), (0.022, 0.02), (0, 0.09)], z=1.12))], t=0.004, inset=0.008, col='cloth', edge='cloth', y=y)
    w.wrap(-0.2, 0.25, 0.04, 'red', 'crimson', turns=6); w.spike((0, 0, -1.0), (0, 0, -1), 0.14, 0.038, 'gold', 'palegold')

@weapon
def frostbarb_spear(w):  # the Ice Barbed Spear: a broad ribbed head with two barbs hooked back, ice in its seams
    w.haft(-1.0, 1.55, 0.036, 'dark')
    big = lambda q: [(x * 1.25, 1.5 + (z - 1.5) * 1.15) for x, z in q]
    w.plate(big(both([(0, 1.52), (0.06, 1.56), (0.2, 1.42), (0.28, 1.52), (0.17, 1.64), (0.13, 1.8), (0.16, 1.92), (0.07, 2.1), (0, 2.36)])), t=0.038, inset=0.06, col='steel', edge='ice', inner='blued', inner_w=0.012)
    for y in (-0.024, 0.024): w.plate(big(both([(0, 1.62), (0.022, 1.8), (0, 2.14)])), t=0.012, inset=0.008, col='g_ice', edge='g_blue', y=y)
    for s in (1, -1): w.crystal((0.05 * s, 0, 1.44), (s, 0, -0.9), 0.17, 0.034, (0x9ad4f4, 'm'), 'g_ice')
    for z in (1.5, 1.38): w.band(z, 0.044, 0.07, 'blued')
    w.wrap(1.05, 1.32, 0.042, 'blue', 'navy', turns=4); w.wrap(-0.2, 0.25, 0.04, 'blue', 'navy', turns=6); w.crystal((0, 0, -0.96), (0, 0, -1), 0.22, 0.045, (0x9ad4f4, 'm'), 'g_ice')

@weapon
def smiting_halberd(w):  # the Halberd of Smiting: one great swept blade, fire-gold patterned with red, edged in steel
    w.haft(-1.0, 1.3, 0.038, 'wooddark')
    o = smooth([(-0.07, 1.18, 1), (-0.13, 1.44), (-0.07, 1.8), (0.14, 2.12), (0.5, 2.3, 1), (0.36, 2.08), (0.26, 1.88), (0.3, 1.78, 1), (0.21, 1.72), (0.17, 1.5), (0.22, 1.32, 1), (0.1, 1.26), (0.06, 1.16, 1)], 4, closed=True)
    big = lambda q: [(x * 1.28, 1.16 + (z - 1.16) * 1.22) for x, z in q]
    w.plate(big(o), t=0.036, inset=0.05, col='gold', edge='bright', inner=(0xb83418, 'm'), inner_w=0.022, cut=lambda x, z: x > 0.1 or z > 2.2, dull='brass')
    for y in (-0.024, 0.024):
        for q in ([(0.0, 1.42), (0.05, 1.56), (0.0, 1.66), (0.06, 1.8), (0.03, 1.66), (0.09, 1.54)], [(0.09, 1.84), (0.14, 1.98), (0.28, 2.1), (0.18, 1.96)]): w.plate(big(q), t=0.012, inset=0.008, col='g_yellow', edge='g_fire', y=y)
    for z in (1.16, 1.02): w.band(z, 0.046, 0.08, 'gold')
    w.horn([(-0.03, 0, 1.1), (-0.17, 0, 1.12), (-0.26, 0, 1.28)], 0.04, 'brass', 'bright')
    w.wrap(-0.2, 0.3, 0.042, 'green', 'leatherdark', turns=7); w.wrap(0.7, 0.95, 0.042, 'red', 'crimson', turns=4); w.spike((0, 0, -1.0), (0, 0, -1), 0.18, 0.042, 'gold', 'bright')

@weapon
def dunebarb(w):  # the Barb of the Sand Reaver: a silithid's leg for a shaft, claws round a ragged pale sting
    pts = [(0, 0, -1.0), (0.015, 0, -0.5), (-0.01, 0, 0.1), (0.01, 0, 0.7), (0, 0, 1.4)]
    w.tube(pts, [0.032, 0.04, 0.036, 0.042, 0.05], [[C((0x6a3468, 'c')) * k for k in (1.1, 0.75, 1.25, 0.8, 1.1, 0.7)]] * 4, sides=6)
    for z in (-0.5, 0.45, 0.85, 1.12): w.band(z, 0.044, 0.07, (0x8a4a7a, 'c'), sides=6, fat=1.4)
    for k, z in enumerate((0.55, 0.9, 1.15)): w.spike((0.03 * (-1) ** k, 0, z), ((-1) ** k, 0, 0.8), 0.14, 0.03, (0x8a4a7a, 'c'), 'bone')
    w.plate([(-0.05, 1.42), (-0.12, 1.52), (-0.08, 1.6), (-0.15, 1.72), (-0.07, 1.78), (-0.09, 1.92), (0.0, 2.02), (0.06, 2.3), (0.08, 1.98), (0.15, 1.88), (0.09, 1.78), (0.17, 1.64), (0.08, 1.56), (0.11, 1.47), (0.05, 1.42)], t=0.038, inset=0.045, col='bone', edge='cloth', inner='boneold', inner_w=0.012)
    for a in (0, 72, 144, 216, 288):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); w.horn([(c * 0.04, s * 0.04, 1.36), (c * 0.17, s * 0.15, 1.46), (c * 0.18, s * 0.16, 1.62), (c * 0.1, s * 0.09, 1.74)], 0.036, (0x6a3468, 'c'), 'bone')
    w.wrap(-0.2, 0.25, 0.042, 'tan', 'leather', turns=6); w.horn([(0, 0, -0.98), (0.02, 0, -1.12), (0.1, 0, -1.22)], 0.04, (0x8a4a7a, 'c'), 'bone')

# ── Staves ────────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def gnarled_staff(w):  # the starting staves (a Gnarled Staff): a twisted bough curling over at its head, a violet stone in the curl
    head = smooth([(-0.04, 1.08), (-0.1, 1.26), (-0.05, 1.44), (0.09, 1.52), (0.22, 1.44), (0.22, 1.29), (0.13, 1.24)], 3)
    path = [(0, 0, -0.88), (0.025, 0, -0.3), (-0.02, 0, 0.3), (0.02, 0, 0.85)] + [(x, 0, z) for x, z in head]
    rad = [0.032, 0.038, 0.038, 0.046] + [0.056 - 0.05 * (i / (len(head) - 1)) ** 1.5 for i in range(len(head))]
    w.tube(path, rad, [[C('wood') * k for k in (1.05, 0.72, 1.2, 0.8, 1.1, 0.74, 1.15)]] * len(path), sides=7, blend=True)
    w.horn([(-0.03, 0, 1.02), (0.09, 0, 1.06), (0.2, 0, 1.0), (0.24, 0, 0.9)], 0.036, 'wood', 'woodlight'); w.horn([(0.02, 0, 0.72), (-0.08, 0, 0.8), (-0.1, 0, 0.92)], 0.024, 'wood', 'woodlight')
    w.crystal((0.06, 0, 1.24), (0.1, 0, 1), 0.2, 0.042, 'g_violet', 'g_pink')
    w.tube([(0.047 * math.cos(i * 0.95), 0.047 * math.sin(i * 0.95), 0.3 + 0.075 * i) for i in range(9)], 0.012, 'moss', sides=4)
    w.wrap(-0.1, 0.18, 0.044, 'tan', 'leather', turns=4); w.band(-0.86, 0.034, 0.06, 'grey')

@weapon
def silverspire_staff(w):  # the Staff of Jordan: a white rod caged in gold bands, a red crystal burning in a gold claw
    w.haft(-0.85, 1.05, 0.034, 'white')
    for z in (-0.8, -0.2, 0.35, 0.8, 1.02): w.band(z, 0.036, 0.06, 'gold')
    for s in (1, -1):
        f = (lambda o: o) if s > 0 else flip
        w.plate(f([(0.02, 1.02), (0.1, 1.08), (0.15, 1.24), (0.1, 1.44), (0.085, 1.26), (0.05, 1.16), (0.02, 1.14)]), t=0.034, inset=0.018, col='gold', edge='palegold')
        w.horn([(0, 0.03 * s, 1.04), (0, 0.11 * s, 1.16), (0, 0.07 * s, 1.36)], 0.032, 'gold', 'palegold')
    w.crystal((0, 0, 1.1), (0, 0, 1), 0.5, 0.068, 'g_red', 'g_fire', sides=6)
    w.gem((0, -0.036, 0.94), 0.022, 'gemblue', 'gold'); w.wrap(-0.08, 0.25, 0.038, 'blue', 'navy', turns=5); w.spike((0, 0, -0.84), (0, 0, -1), 0.12, 0.034, 'gold', 'palegold')

@weapon
def glamour_rod(w):  # the Illusionary Rod: a grey rod wound in violet, a great green crystal in a silver claw, one at its foot
    w.haft(-0.8, 1.0, 0.032, 'grey')
    w.wrap(-0.15, 0.25, 0.038, 'violet', (0x34184e, 'c'), turns=6); w.wrap(0.55, 0.8, 0.038, 'violet', (0x34184e, 'c'), turns=4)
    for z in (0.3, 0.5, 0.85, 1.0, -0.2, -0.76): w.band(z, 0.036, 0.045, 'steel')
    for a in (0, 90, 180, 270):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); w.horn([(c * 0.03, s * 0.03, 1.0), (c * 0.12, s * 0.12, 1.1), (c * 0.11, s * 0.11, 1.28), (c * 0.13, s * 0.13, 1.38)], 0.03, 'grey', 'bright')
    w.crystal((0, 0, 1.04), (0, 0, 1), 0.52, 0.09, 'g_green', (0xd0ffc0, 'g'), sides=6); w.crystal((0, 0, -0.8), (0, 0, -1), 0.2, 0.042, 'g_green', (0xd0ffc0, 'g'))
    for x, z in ((0.17, 1.42), (-0.16, 1.5), (0.1, 1.62)): w.crystal((x, 0, z), (0.2 * x, 0, 1), 0.09, 0.018, 'g_green', 'g_green', sides=4)

@weapon
def scholars_charge(w):  # the Headmaster's Charge: a horned golden skull over a spine of ribs, violet cloth, green motes
    w.haft(-0.85, 1.0, 0.034, 'boneold')
    B1, B2 = (0xd8b878, 'c'), (0x9a7844, 'c')
    w.skull((0, -0.02, 1.2), 0.16, B1, 'g_green', fangs=True)
    for s in (1, -1):
        w.horn([(0.09 * s, 0.02, 1.28), (0.27 * s, 0.03, 1.36), (0.33 * s, 0.0, 1.16), (0.2 * s, -0.04, 1.05), (0.14 * s, -0.08, 1.14)], 0.062, B2, 'bone', sides=7)
        for k in range(4): w.horn([(0.02 * s, 0, 0.92 - 0.12 * k), (0.12 * s, 0, 0.92 - 0.12 * k), (0.15 * s, 0, 0.82 - 0.12 * k)], 0.022 - 0.002 * k, B1, 'bone', sides=5)
    for k in range(4): w.band(0.92 - 0.12 * k, 0.04, 0.06, B1, fat=1.35)
    w.wrap(-0.12, 0.35, 0.04, 'violet', (0x34184e, 'c'), turns=7)
    for s in (1, -1): w.feather((0.03 * s, -0.02, 0.5), (0.45 * s, -0.2, -1), 0.3, 0.036, 'violet', (0x34184e, 'c'))
    for x, z in ((0.2, 1.5), (-0.13, 1.56), (0.02, 1.48)): w.ball((x, 0, z), 0.024, 'g_green', sides=6, rings=4)
    w.horn([(0, 0, -0.84), (0.0, 0, -0.96), (0.06, 0, -1.06)], 0.04, B1, 'bone')

@weapon
def dominion_staff(w):  # the Staff of Dominance: a gold spear of a foot, a violet grip, a winged gold crown round an orb
    w.haft(-0.6, 1.0, 0.034, 'gold')
    w.blade([(-0.62, .05), (-0.72, .07), (-1.06, 0)][::-1], 'gold', 'palegold', t=0.034)
    w.wrap(-0.2, 0.4, 0.04, 'violet', (0x34184e, 'c'), turns=9)
    for z in (-0.6, -0.25, 0.45, 0.75, 0.98): w.band(z, 0.038, 0.06, 'gold')
    for s in (1, -1):
        f = (lambda o: o) if s > 0 else flip
        w.plate(f(smooth([(0.02, 0.98, 1), (0.16, 1.02), (0.25, 1.18, 1), (0.21, 1.2), (0.3, 1.38, 1), (0.21, 1.38), (0.18, 1.6, 1), (0.12, 1.4), (0.13, 1.22), (0.02, 1.12, 1)], 2, closed=True)), t=0.036, inset=0.022, col='gold', edge='palegold')
        w.horn([(0, 0.03 * s, 1.0), (0, 0.14 * s, 1.14), (0, 0.08 * s, 1.4)], 0.034, 'gold', 'palegold')
    w.ball((0, 0, 1.24), 0.095, 'g_violet', sides=10, rings=7, top=C('g_pink')); w.crystal((0, 0, 1.32), (0, 0, 1), 0.32, 0.045, 'g_fire', 'g_yellow', sides=5)

@weapon
def astralis(w):  # Atiesh: a long carved staff, a raven's head at its crown, blue stones and a red cord hung with charms
    w.haft(-0.9, 1.0, 0.034, (0x7a4a2c, 'c'))
    w.tube([(0, 0, 0.92), (0, 0, 1.02), (0, 0, 1.16), (0.01, 0, 1.32), (0.05, 0, 1.44)], [0.036, 0.055, 0.095, 0.085, 0.055], [[C((0x8a5432, 'c')) * k for k in (1.1, 0.7, 1.25, 0.75, 1.15, 0.7, 1.2, 0.75)]] * 4)
    w.horn([(0.04, 0, 1.44), (0.17, 0, 1.45), (0.29, 0, 1.36)], 0.06, 'dark', 'soot', sides=6, squash=0.75) # the beak
    for y in (-0.05, 0.05): w.gem((0.075, y, 1.45), 0.02, 'g_blue', 'gold', back=False) if y < 0 else w.ball((0.075, 0.05, 1.45), 0.022, 'g_blue', sides=6, rings=4)
    for k in range(3): w.feather((-0.02, 0, 1.38 - 0.06 * k), (-1, 0, 0.75 - 0.2 * k), 0.26 - 0.03 * k, 0.045, (0x4a2e22, 'c'), 'soot')
    w.gem((0, -0.09, 1.18), 0.036, 'g_blue', 'gold'); w.gem((0, -0.04, 0.84), 0.03, 'g_blue', 'gold')
    for z in (0.76, 0.94): w.band(z, 0.04, 0.05, 'gold')
    w.wrap(0.5, 0.74, 0.042, 'red', 'crimson', turns=5)
    for s, L in ((1, 0.42), (-1, 0.34)): w.tube([(0.03 * s, -0.03, 0.72), (0.12 * s, -0.04, 0.6), (0.11 * s, -0.04, 0.72 - L)], 0.011, 'red', sides=5); w.feather((0.11 * s, -0.04, 0.74 - L), (0.1 * s, 0, -1), 0.16, 0.03, 'red', 'navy'); w.ball((0.11 * s, -0.04, 0.74 - L), 0.022, 'gemblue', sides=6, rings=4)
    w.wrap(-0.15, 0.2, 0.04, 'leather', 'leatherdark', turns=5); w.spike((0, 0, -0.88), (0, 0, -1), 0.14, 0.036, 'gold', 'palegold')

@weapon
def lightbinder(w):  # Benediction: an open star of bronze-gold with red stones at its joints, a red light held in its middle
    w.haft(-0.85, 1.0, 0.034, 'bronze')
    pts = [(0, 1.62), (0.09, 1.44), (0.27, 1.32), (0.09, 1.2), (0, 0.98), (-0.09, 1.2), (-0.27, 1.32), (-0.09, 1.44)]
    for i in range(8):
        a, b = pts[i], pts[(i + 1) % 8]; dx, dz = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dz); n = (-dz / L * 0.026, dx / L * 0.026)
        w.plate([(a[0] + n[0], a[1] + n[1]), (b[0] + n[0], b[1] + n[1]), (b[0] - n[0], b[1] - n[1]), (a[0] - n[0], a[1] - n[1])], t=0.04, inset=0.016, col='gold', edge='palegold', eth=0.016)
    for x, z in ((0, 1.62), (0.27, 1.32), (-0.27, 1.32)): w.spike((x * 0.95, 0, 1.32 + (z - 1.32) * 0.95), (x, 0, z - 1.32), 0.16, 0.045, 'gold', 'palegold', sides=4)
    for x, z in ((0.09, 1.44), (-0.09, 1.44), (0.09, 1.2), (-0.09, 1.2)): w.gem((x, -0.032, z), 0.026, 'gemred', 'palegold')
    w.ball((0, 0, 1.32), 0.062, 'g_red', sides=10, rings=6, top=C('g_fire'))
    for a in (45, 135, 225, 315): w.spike((0, 0, 1.32), (math.cos(math.radians(a)), 0, math.sin(math.radians(a))), 0.11, 0.024, 'g_yellow', 'g_yellow', sides=4)
    for z in (0.95, 0.78, 0.35, -0.2, -0.8): w.band(z, 0.038, 0.06, 'gold')
    w.gem((0, -0.04, 0.865), 0.026, 'gemred', 'palegold'); w.wrap(-0.12, 0.28, 0.04, 'cloth', 'gold', turns=6); w.spike((0, 0, -0.84), (0, 0, -1), 0.16, 0.036, 'gold', 'palegold')

@weapon
def soulwick(w):  # Anathema: a four-pointed star of black iron blades round a green stone, another below and at the foot
    w.haft(-0.85, 0.95, 0.034, 'black')
    for d in ((0, 1, 0.42), (1, 0, 0.27), (-1, 0, 0.27), (0, -1, 0.24)):
        c, s, L = d; o = [(0.05, 0), (0.08, 0.1), (0.0, L), (-0.08, 0.1), (-0.05, 0)]
        w.plate([(x * s + z * c, 1.28 + z * s - x * c) for x, z in [(a, b + 0.05) for a, b in o]], t=0.03, inset=0.035, col='dark', edge='steel')
    for a in (45, 135, 225, 315): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); w.horn([(c * 0.05, 0, 1.28 + s * 0.05), (c * 0.17, 0, 1.28 + s * 0.17), (c * 0.2 + s * 0.05, 0, 1.28 + s * 0.27)], 0.032, 'dark', 'steel')
    w.gem((0, -0.02, 1.28), 0.068, 'g_green', 'dark', sides=8); w.gem((0, -0.035, 0.86), 0.034, 'g_green', 'steel')
    for s in (1, -1): w.horn([(0.03 * s, 0, 0.84), (0.13 * s, 0, 0.86), (0.15 * s, 0, 0.98)], 0.03, 'dark', 'steel')
    for z in (0.96, 0.76, 0.3, -0.18): w.band(z, 0.038, 0.05, 'grey')
    w.wrap(-0.14, 0.26, 0.04, 'green', 'soot', turns=6); w.crystal((0, 0, -0.84), (0, 0, -1), 0.17, 0.045, 'g_green', 'g_green')

@weapon
def stormroot(w):  # the Amberseal Keeper: a carved golden sun-disc on a jointed rod, red and green feathers spread below
    w.haft(-0.85, 1.1, 0.036, (0x9a7a44, 'c'))
    for z in (-0.5, 0.0, 0.45, 0.8, 1.02): w.band(z, 0.04, 0.07, 'gold')
    r = 0.19; ring = lambda y, q: [V((math.cos(2 * math.pi * k / 16) * q, y, 1.3 - math.sin(2 * math.pi * k / 16) * q)) for k in range(16)]
    for s in (-1, 1):
        rr = [ring(0, r), ring(0.045 * s, r * 0.94), ring(0.04 * s, r * 0.72), ring(0.022 * s, r * 0.68), ring(0.03 * s, r * 0.36), ring(0.055 * s, r * 0.3)]
        if s < 0: w.loft(rr, [C('gold'), C('palegold'), C('oldgold') * 0.7, C('gold'), C('palegold')], cap0=False)
        else: w.loft([list(reversed(q)) for q in rr], [C('gold'), C('palegold'), C('oldgold') * 0.7, C('gold'), C('palegold')], cap0=False)
    for k in range(8): a = 2 * math.pi * k / 8 + 0.39; w.ball((math.cos(a) * r * 0.53, -0.03, 1.3 + math.sin(a) * r * 0.53), 0.018, 'palegold', sides=6, rings=4)
    w.gem((0, -0.05, 1.3), 0.034, 'g_fire', None)
    for k, (d, col, tip) in enumerate((((1, -0.1, -0.5), 'red', 'orange'), ((-1, -0.1, -0.5), 'red', 'orange'), ((0.55, -0.25, -1), 'green', 'moss'), ((-0.55, -0.25, -1), 'green', 'moss'), ((0.8, 0.2, -0.75), 'red', 'crimson'), ((-0.8, 0.2, -0.75), 'red', 'crimson'))): w.feather((0.03 * (1 if d[0] > 0 else -1), 0, 1.06), d, 0.36 if col == 'red' else 0.26, 0.052, col, tip)
    w.wrap(-0.15, 0.2, 0.042, 'leather', 'leatherdark', turns=5); w.spike((0, 0, -0.84), (0, 0, -1), 0.13, 0.038, 'gold', 'palegold')

# ── Wands ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def starshard_wand(w):  # the Lesser Magic Wand: a crooked twig, its thick end curled into a knot
    knot = smooth([(0.02, -0.17), (0.045, -0.2), (0.02, -0.235), (-0.035, -0.225), (-0.06, -0.17), (-0.035, -0.1), (0.0, 0.04), (0.025, 0.2), (-0.015, 0.38), (0.035, 0.54), (0.01, 0.72)], 2); n = len(knot)
    w.tube([(x, 0, z) for x, z in knot], [0.02 + 0.03 * min(1, i / 5) - max(0, i - 6) / (n - 7) * 0.046 for i in range(n)], [[C((0xb0904e, 'c')) * k for k in (1.05, 0.72, 1.18, 0.78, 1.1, 0.7)]] * n, sides=6, blend=True)
    w.horn([(0.015, 0, 0.2), (0.07, 0, 0.25), (0.08, 0, 0.32)], 0.014, (0xb0904e, 'c'), 'cord', sides=5)

@weapon
def gravestone_rod(w):  # the Gravestone Scepter: a gold and brown handle, a great green crystal breaking from it
    w.wrap(-0.2, 0.12, 0.028, 'leather', 'leatherdark', turns=6); w.haft(0.1, 0.36, 0.026, 'wooddark')
    for z in (-0.2, 0.13, 0.24, 0.36): w.band(z, 0.03, 0.04, 'gold')
    for a in (0, 120, 240): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); w.horn([(c * 0.02, s * 0.02, 0.35), (c * 0.075, s * 0.075, 0.42), (c * 0.06, s * 0.06, 0.55)], 0.022, 'gold', 'palegold')
    w.crystal((0, 0, 0.37), (0.05, 0, 1), 0.38, 0.055, 'g_green', (0xd0ffc0, 'g'), sides=6); w.crystal((0.02, 0, 0.42), (0.6, 0, 1), 0.2, 0.028, 'g_green', 'g_green'); w.crystal((-0.02, 0, 0.42), (-0.5, 0, 1), 0.17, 0.024, 'g_green', 'g_green')

@weapon
def frostsnap_wand(w):  # Cold Snap: a pale handle, a barbed arrow of blue ice
    w.wrap(-0.2, 0.12, 0.028, 'tan', 'leather', turns=6); w.haft(0.1, 0.4, 0.024, 'ice'); w.band(-0.2, 0.03, 0.04, 'steel'); w.band(0.13, 0.03, 0.04, 'steel')
    w.plate(both([(0, 0.36), (0.04, 0.4), (0.12, 0.32), (0.1, 0.46), (0.17, 0.52), (0.08, 0.56), (0.06, 0.66), (0, 0.84)]), t=0.034, inset=0.03, col=(0x3c98e4, 'c'), edge=(0xa8e0ff, 'c'), inner='g_ice', inner_w=0.012)
    for a in (90, 270): s = math.sin(math.radians(a)); w.crystal((0, 0.02 * s, 0.42), (0, s, 1), 0.18, 0.028, (0x3c98e4, 'c'), (0xa8e0ff, 'c'))

@weapon
def ghastgrip_wand(w):  # Skul's Ghastly Touch: a white skull on a dark rod, cold light in its eyes, a claw of bone under it
    w.wrap(-0.2, 0.1, 0.028, 'leatherdark', 'soot', turns=6); w.tube([(0, 0, 0.08), (0, 0, 0.24), (0, 0, 0.42)], [0.024, 0.02, 0.03], 'boneold'); w.band(0.1, 0.03, 0.05, 'grey'); w.band(-0.2, 0.03, 0.04, 'grey'); w.band(0.4, 0.028, 0.05, 'grey')
    for a in (45, 135, 225, 315): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); w.horn([(c * 0.02, s * 0.02, 0.4), (c * 0.08, s * 0.08, 0.44), (c * 0.1, s * 0.1, 0.53)], 0.018, 'boneold', 'cloth', sides=5)
    w.skull((0, -0.01, 0.56), 0.105, (0xeadcd0, 'c'), 'g_teal')

@weapon
def cinderglass_wand(w):  # the Blazing Wand: a black iron rod ringed in steel, a violet-red crystal burning at its end
    w.wrap(-0.2, 0.1, 0.028, 'violet', 'soot', turns=6); w.haft(0.1, 0.46, 0.026, 'dark')
    for z in (-0.2, 0.12, 0.28, 0.46): w.band(z, 0.031, 0.05, 'steel' if z != 0.28 else 'gold')
    for a in (45, 135, 225, 315): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); w.horn([(c * 0.02, s * 0.02, 0.45), (c * 0.065, s * 0.065, 0.52), (c * 0.045, s * 0.045, 0.62)], 0.02, 'dark', 'steel', sides=5)
    w.crystal((0, 0, 0.46), (0, 0, 1), 0.36, 0.048, 'g_violet', 'g_fire', sides=6); w.crystal((0, 0, 0.6), (0, 0, 1), 0.26, 0.03, 'g_fire', 'g_yellow', sides=5); w.crystal((0, 0, -0.2), (0, 0, -1), 0.09, 0.024, 'g_violet', 'g_violet')

# ── Bows ──────────────────────────────────────────────────────────────────────────────────────────────────────────────
def limb(half, draw, recurve=0.0, x0=0.09, n=9):
    """A bow's right limb: points along +X, curving back (+Y) to where the string ties, its tip flicking forward."""
    out = []
    for i in range(n):
        t = i / (n - 1); out.append((x0 + (half - x0) * t, draw * t ** 1.7 - recurve * (math.sin(t * math.pi) * 0.45 + max(0, t - 0.72) * 3.2), 0))
    return out
def bow(w, pts, radii, cols, squash=0.7, sides=7, string='cord', at=-2, both_ways=True):
    for s in (1, -1):
        w.tube([(x * s, y, z) for x, y, z in pts], [q * 1.22 for q in radii], cols, sides=sides, squash=squash, flat=(0, 0, 1))
    x, y, z = pts[at]; w.tube([(-x, y, 0), (0, y, 0), (x, y, 0)], 0.007, string, sides=4)
def grip(w, r, a, b, half=0.1, turns=5):
    n = turns; pts = []; rad = []; cols = []; r *= 1.22
    for k in range(n): x0, x1 = -half + 2 * half * k / n, -half + 2 * half * (k + 1) / n; pts += [(x0, 0, 0), (x0 * 0.4 + x1 * 0.6, 0, 0)]; rad += [r * 0.92, r * 1.1]; cols += [C(b), C(a)]
    pts.append((half, 0, 0)); rad.append(r * 0.92); w.tube(pts, rad, cols, sides=8)

@weapon
def ash_shortbow(w):  # the starting bows: short red-brown limbs, a gold-wound grip
    p = limb(0.76, 0.27, 0.07); bow(w, p, [0.044, 0.046, 0.044, 0.041, 0.037, 0.032, 0.027, 0.021, 0.014], [mix((0x9a4a24, 'c'), 'ash', k / 7) for k in range(8)])
    for s in (1, -1): w.band(0, 0.05, 0.05, 'brass', at=(0.12 * s, 0), axis='x'); w.band(0, 0.028, 0.05, 'cord', at=(p[6][0] * s, 0), y=p[6][1], axis='x')
    grip(w, 0.05, 'gold', 'oldgold')

@weapon
def thornbough_longbow(w):  # the Huntsman's Recurve: broad honey-coloured limbs lashed in pale cord, tall and recurved
    p = limb(0.98, 0.34, 0.12); bow(w, p, [0.05, 0.056, 0.058, 0.054, 0.048, 0.042, 0.036, 0.028, 0.016], [[C('ash') * k for k in (1.1, 0.8, 1.0, 0.72, 0.95, 0.85, 1.15)]] * 8, squash=0.6)
    for s in (1, -1):
        for i in (2, 5):
            for d in (-0.028, 0.0, 0.028): w.band(0, 0.05 if i == 2 else 0.038, 0.03, 'cloth', at=((p[i][0] + d) * s, 0), y=p[i][1], axis='x', fat=1.16)
        w.feather((p[5][0] * s, p[5][1], -0.03), (0.2 * s, -0.3, -1), 0.2, 0.028, 'green', 'moss'); w.spike((p[-1][0] * s, p[-1][1], 0), (s, -0.5, 0), 0.08, 0.018, 'bone')
    grip(w, 0.056, 'green', 'moss', half=0.12)

@weapon
def venomspit_bow(w):  # Venomstrike: limbs wound in red with bare iron between, a green string, red cords flying
    p = limb(0.95, 0.33, 0.13); R, I = C('red'), C('grey')
    bow(w, p, [0.052, 0.056, 0.05, 0.05, 0.038, 0.04, 0.034, 0.024, 0.014], [R, R * 0.75, R, I, R, R * 0.75, I * 1.2, I * 1.4], squash=0.8, string='g_green')
    for s in (1, -1):
        for i in (1, 3, 5): w.band(0, 0.05 - 0.004 * i, 0.03, 'crimson', at=(p[i][0] * s, 0), y=p[i][1], axis='x', fat=1.5)
        w.horn([(p[3][0] * s, p[3][1], 0), ((p[3][0] + 0.02) * s, p[3][1] - 0.1, 0), ((p[3][0] + 0.12) * s, p[3][1] - 0.16, 0)], 0.026, 'grey', 'bright')
        w.feather((p[4][0] * s, p[4][1], 0), (0.3 * s, 0.4, -0.9), 0.24, 0.018, 'red', 'orange'); w.feather((p[4][0] * s, p[4][1], 0), (-0.2 * s, 0.5, -0.8), 0.18, 0.016, 'red', 'orange')
    grip(w, 0.054, 'leatherdark', 'soot')

@weapon
def bonewing_bow(w):  # the Ancient Bone Bow: jointed bones, a skeletal hand at each tip, a skull before the grip
    p = limb(0.95, 0.32, 0.08)
    bow(w, p, [0.05, 0.034, 0.03, 0.05, 0.03, 0.026, 0.04, 0.022, 0.02], [C('bone') * k for k in (1, 0.9, 1.08, 1, 0.9, 1.08, 1, 0.92)], squash=0.95, at=6, string='cord')
    for s in (1, -1):
        for i, r in ((3, 0.056), (6, 0.046)): w.ball((p[i][0] * s, p[i][1], 0), r, 'bone', sides=7)
        x, y, _ = p[-1]
        for z, d in ((-0.05, -0.3), (-0.015, -0.55), (0.02, -0.5), (0.05, -0.2)): w.horn([(x * s, y, z * 0.5), ((x + 0.08) * s, y + 0.0, z * 1.3), ((x + 0.13) * s, y + d * 0.25, z * 1.5)], 0.016, 'bone', 'cloth', sides=5)
        for k in range(3): w.horn([(p[1 + k][0] * s, p[1 + k][1], 0), ((p[1 + k][0] + 0.02) * s, p[1 + k][1] - 0.1, 0), ((p[1 + k][0] + 0.07) * s, p[1 + k][1] - 0.15, 0)], 0.018, 'boneold', 'bone', sides=5)
    grip(w, 0.05, 'leather', 'leatherdark'); w.skull((0, -0.09, 0.01), 0.085, 'bone', 'soot', jaw=False)

@weapon
def strikeshot_bow(w):  # Striker's Mark: a spine for limbs, its thorns outward, clawed tips, a yellow string of light
    p = limb(1.0, 0.36, 0.12, n=11); bow(w, p, [0.05, 0.05, 0.048, 0.046, 0.043, 0.04, 0.036, 0.032, 0.028, 0.022, 0.014], [C('bone') * (1.08 if k % 2 else 0.8) for k in range(10)], squash=0.9, string='g_yellow')
    for s in (1, -1):
        for i in range(1, 10):
            x, y, _ = p[i]; r = 0.058 - 0.0036 * i; w.ball((x * s, y, 0), (r * 0.62, r, r), 'bone', sides=7, rings=4)
            w.spike((x * s, y - r * 0.6, 0), (0.35 * s, -1, 0), 0.13 - 0.008 * i, 0.022, 'boneold', 'cloth', sides=4)
        x, y, _ = p[-1]
        for z in (-0.6, 0, 0.6): w.horn([(x * s, y, 0), ((x + 0.06) * s, y - 0.02, z * 0.07), ((x + 0.1) * s, y - 0.09, z * 0.08)], 0.018, 'boneold', 'cloth', sides=5)
    grip(w, 0.05, 'red', 'crimson'); w.skull((0, -0.085, 0.01), 0.08, 'bone', 'g_fire', jaw=False)

@weapon
def thunderstring(w):  # Rhok'delar: a bow of living wood, bark-ribbed, gold-leafed at its tips and grip, thorned
    p = limb(1.08, 0.38, 0.18); bow(w, p, [0.06, 0.068, 0.064, 0.058, 0.052, 0.044, 0.036, 0.028, 0.016], [[C((0xa07a6c, 'c')) * k for k in (1.15, 0.7, 1.25, 0.65, 1.1, 0.75, 1.2)]] * 8, squash=0.75, string='g_violet')
    for s in (1, -1):
        for i in (1, 6): w.band(0, 0.08 if i == 1 else 0.046, 0.05, 'gold' if i == 1 else 'purple', at=(p[i][0] * s, 0), y=p[i][1], axis='x')
        x, y, _ = p[-1]; w.horn([(x * s, y, 0), ((x + 0.09) * s, y - 0.03, 0), ((x + 0.12) * s, y - 0.17, 0), ((x + 0.03) * s, y - 0.22, 0)], 0.028, 'gold', 'palegold')
        for i, L in ((2, 0.2), (3, 0.17), (4, 0.14)): w.horn([(p[i][0] * s, p[i][1], 0), ((p[i][0] + 0.03) * s, p[i][1] - L * 0.6, 0), ((p[i][0] + 0.12) * s, p[i][1] - L, 0)], 0.03, (0xa07a6c, 'c'), 'bone', sides=5)
        w.feather((p[3][0] * s, p[3][1], 0), (0.4 * s, 0.3, -0.9), 0.2, 0.04, 'moss', 'green')
        w.ball((p[7][0] * s * 0.98, p[7][1] + 0.04, -0.04), 0.035, 'cloth', sides=7, rings=5)
    grip(w, 0.058, 'violet', (0x34184e, 'c'), half=0.12); w.ball((0, -0.066, 0), (0.035, 0.022, 0.035), 'g_violet', sides=8)

# ── Crossbows: the stock along Y, its point to -Y ─────────────────────────────────────────────────────────────────────
def xbow(w, wood, metal, light, half=0.5, sweep=0.26, front=-0.86, thick=0.05, wood_edge=None, string='cord', cols=None, bolt='steel'):
    """The stock, the rail and its bolt, the lock and the trigger, and limbs swept back to the string."""
    we = wood_edge or C(wood) * 1.3
    w.box((0, (front - 0.05) / 2 + 0.05, 0.0), (0.05, abs(front) / 2, 0.055), wood, we, bev=0.4)
    side = [(-0.02, 0.0), (0.1, 0.03), (0.28, 0.02), (0.3, -0.14), (0.17, -0.11), (0.08, -0.08), (0.02, -0.05)] # the butt, side on
    n = len(side); vs = [V((sx * 0.042, y, z)) for sx in (-1, 1) for y, z in side]
    w.add(vs, [(tuple(reversed(range(n))), C(wood)), (tuple(range(n, 2 * n)), C(wood))] + [((i, (i + 1) % n, (i + 1) % n + n, i + n), we) for i in range(n)])
    w.box((0, front / 2 + 0.02, 0.062), (0.022, abs(front) / 2 - 0.03, 0.012), metal, light)
    w.tube([(0, -0.12, 0.09), (0, front - 0.1, 0.09)], 0.011, 'woodlight', sides=5); w.spike((0, front - 0.08, 0.09), (0, -1, 0), 0.14, 0.034, bolt, 'bright', sides=4)
    w.box((0, -0.1, 0.075), (0.04, 0.05, 0.032), metal, light, bev=0.4); w.tube([(0, -0.02, -0.05), (0, -0.06, -0.13), (0, 0.02, -0.15)], [0.014, 0.012, 0.008], metal, sides=5)
    w.box((0, front + 0.1, 0.0), (0.075, 0.06, 0.07), metal, light, bev=0.4)
    pts = [(0.06, front + 0.1, 0.03), (half * 0.35, front + 0.06, 0.03), (half * 0.7, front + 0.1, 0.03), (half * 0.93, front + 0.1 + sweep * 0.55, 0.03), (half, front + 0.1 + sweep, 0.03)]
    for s in (1, -1): w.tube([(x * s, y, z) for x, y, z in pts], [thick, thick * 0.95, thick * 0.8, thick * 0.6, thick * 0.4], cols or [C(metal), C(light), C(metal), C(light)], sides=6, squash=0.6, flat=(0, 0, 1)); w.ball((half * s, front + 0.1 + sweep, 0.03), thick * 0.55, light, sides=6, rings=4)
    x, y, z = pts[-1]
    for s in (1, -1): w.tube([(x * s, y, z), (0, -0.14, 0.085)], 0.007, string, sides=4)
    return pts

@weapon
def xbow_hunting(w):  # the Light Crossbow: all honey-brown wood, bound in brass
    xbow(w, 'wood', 'woodlight', 'ash', half=0.46, cols=[C('ash'), C('woodlight'), C('ash'), C('woodlight')])
    for y in (-0.35, -0.6): w.box((0, y, 0), (0.058, 0.02, 0.06), 'brass', 'palegold')

@weapon
def xbow_vigil(w):  # the Heavy Crossbow: a silver-steel bow on a red-brown stock
    xbow(w, (0x9a4e24, 'c'), 'steel', 'bright', half=0.56, sweep=0.3, front=-0.92, thick=0.06)
    for y in (-0.3, -0.62): w.box((0, y, 0), (0.058, 0.024, 0.062), 'steel', 'bright')
    w.ball((0, -0.89, -0.0), (0.03, 0.07, 0.03), 'gemred', sides=7)

@weapon
def xbow_talon(w):  # Skystriker: limbs of bone, clawed at the ends, on an ash stock bound in cord
    p = xbow(w, 'ash', 'boneold', 'bone', half=0.56, sweep=0.28, front=-0.92, thick=0.055, bolt='bone')
    for s in (1, -1):
        for i in (1, 2, 3): x, y, z = p[i]; w.spike((x * s, y - 0.02, z), (0.3 * s, -1, 0.1), 0.13, 0.026, 'boneold', 'cloth', sides=5)
        x, y, z = p[-1]; w.horn([(x * s, y, z), ((x + 0.07) * s, y + 0.06, z), ((x + 0.03) * s, y + 0.17, z)], 0.026, 'boneold', 'cloth')
    for y in (-0.3, -0.36, -0.42): w.box((0, y, 0), (0.056, 0.022, 0.061), 'cord', 'cloth')

@weapon
def xbow_carver(w):  # the Carapace Spine Crossbow: knuckled limbs wound in leather, green chitin along the stock
    p = xbow(w, (0x5a6a34, 'c'), (0x6a5a2a, 'm'), 'brass', half=0.6, sweep=0.3, front=-0.95, thick=0.06, string='g_fel')
    for s in (1, -1):
        for i in (1, 2, 3): x, y, z = p[i]; w.ball((x * s, y, z), 0.062 - 0.008 * i, (0x8a5a34, 'c'), sides=7); w.spike((x * s, y - 0.03, z), (0.2 * s, -1, 0.5), 0.13, 0.026, (0x5a6a34, 'c'), 'g_fel', sides=5)
    for k in range(4): w.horn([(0, -0.2 - 0.17 * k, -0.05), (0, -0.24 - 0.17 * k, -0.12), (0, -0.34 - 0.17 * k, -0.14)], 0.034, (0x7a8a3c, 'c'), 'bone', sides=5)

@weapon
def xbow_ashen(w):  # Ashjre'thul: a dragon's jaws for a prow, red-black wings for limbs
    p = xbow(w, 'soot', (0x7a1c1c, 'm'), 'copper', half=0.62, sweep=0.32, front=-0.95, thick=0.055, string='g_fire', wood_edge='crimson')
    for s in (1, -1):
        for i in (1, 2, 3): x, y, z = p[i]; w.horn([(x * s, y, z), ((x + 0.05) * s, y - 0.1, z + 0.01), ((x + 0.15) * s, y - 0.17, z + 0.02)], 0.036, (0x7a1c1c, 'm'), 'copper')
        x, y, z = p[2]; w.horn([(x * s, y, z), ((x + 0.02) * s, y + 0.14, z), ((x - 0.06) * s, y + 0.26, z)], 0.03, 'black', 'copper')
        w.horn([(0.05 * s, -0.86, 0.07), (0.12 * s, -0.72, 0.13), (0.1 * s, -0.56, 0.2)], 0.036, 'black', 'copper'); w.ball((0.062 * s, -0.94, 0.05), 0.02, 'g_fire', sides=6, rings=4)
        for k in range(3): w.spike((0.045 * s, -1.0 - 0.045 * k + 0.05, 0.03), (0, -0.1, -1), 0.06, 0.012, 'bone', sides=4)
    w.box((0, -0.95, 0.045), (0.06, 0.12, 0.035), (0x7a1c1c, 'm'), 'copper', bev=0.6); w.box((0, -0.93, -0.055), (0.045, 0.1, 0.02), (0x7a1c1c, 'm'), 'copper', bev=0.6)

# ── Shields: the face toward -Y ───────────────────────────────────────────────────────────────────────────────────────
def face(w, o, rim, field, rim_w=0.13, depth=0.12, thick=0.05, bow_=0.0, rim_edge=None, step=0.02, back='wood', shade=None):
    """A shield's body: a raised rim round a domed field. Returns the depth of its face at (x, z), to lay a blazon on."""
    cx = sum(x for x, _ in o) / len(o); cz = sum(z for _, z in o) / len(o); R = max(math.hypot(x - cx, z - cz) for x, z in o); hw = max(abs(x) for x, _ in o)
    if sum(o[i - 1][0] * o[i][1] - o[i][0] * o[i - 1][1] for i in range(len(o))) < 0: o = list(reversed(o))
    curve = lambda x: bow_ * (x / hw) ** 2
    def ring(s, y): return [V((cx + (x - cx) * s, y + curve(cx + (x - cx) * s), cz + (z - cz) * s)) for x, z in o]
    top = lambda s: -depth * (1 - s * s) - step * 0
    r1 = 1 - rim_w; f = C(field); rc = C(rim); re = C(rim_edge) if rim_edge else rc * 1.35; hi, lo = max(z for _, z in o), min(z for _, z in o)
    seg = lambda k, s: k * (0.8 + 0.34 * ((s - lo) / (hi - lo)))
    zs = [z for _, z in o]; n = len(o); per = lambda k, s: [seg(k, cz + ((zs[i] + zs[(i + 1) % n]) / 2 - cz) * s) for i in range(n)]
    w.loft([ring(0.97, thick * 0.5), ring(1.0, 0), ring(0.985, top(1) - 0.035), ring(r1 + 0.03, top(r1) - 0.035), ring(r1, top(r1) - 0.012), ring(r1 * 0.99, top(r1)), ring(0.62, top(0.62)), ring(0.32, top(0.32))],
           [per(rc * 0.6, 1), per(rc * 0.8, 1), per(rc, 1), per(re, 0.9), [f * 0.5] * n, per(f, 0.8), per(f * 1.08, 0.5)], cap0=False, cap1=True)
    w.loft([ring(0.1, thick * 0.5 - depth * 0.4), ring(0.97, thick * 0.5)], [C(back)], cap0=True, cap1=False) # its back
    def on(x, z):
        s = 0.0 # how far out along its own spoke
        for i in range(n):
            (x1, z1), (x2, z2) = o[i], o[(i + 1) % n]; a, b, c, d = x1 - cx, z1 - cz, x2 - cx, z2 - cz; det = a * d - b * c
            if abs(det) < 1e-9: continue
            u, v = ((x - cx) * d - (z - cz) * c) / det, (a * (z - cz) - b * (x - cx)) / det
            if u >= -1e-6 and v >= -1e-6: s = u + v; break
        return -depth * (1 - min(1, s) ** 2) + curve(x)
    return on
def heater(hw=0.42, top=0.5, bottom=-0.56, dip=0.05): return smooth([(0, top - dip, 1), (hw * 0.55, top - dip * 0.4), (hw, top + 0.02, 1), (hw * 1.0, top - 0.4), (hw * 0.72, top - 0.76), (0, bottom, 1), (-hw * 0.72, top - 0.76), (-hw * 1.0, top - 0.4), (-hw, top + 0.02, 1), (-hw * 0.55, top - dip * 0.4)], 2, closed=True)
def lay(w, o, on, col, edge=None, t=0.016, inset=0.02, inner=None, lift=0.004): w.plate(o, t=t, inset=inset, col=col, edge=edge or col, inner=inner, inner_w=0.012, eth=0.006, on=lambda x, z: on(x, z) - lift, back=False)

@weapon
def redmask_buckler(w):  # the Worn Wooden Shield: planks in a riveted iron hoop
    o = arc(0, 0, 0.37, 0, 337.5, 15); on = face(w, o, 'grey', 'wood', rim_w=0.15, depth=0.06, rim_edge='steel')
    for k in range(-3, 4): x = k * 0.088; h = math.sqrt(max(0, 0.31 ** 2 - (abs(x) + 0.04) ** 2)); lay(w, [(x - 0.041, -h + 2 * h * i / 6) for i in range(6, -1, -1)] + [(x + 0.041, -h + 2 * h * i / 6) for i in range(7)], on, C('woodlight') * (0.8 + 0.12 * ((k * 5) % 3)), C('wooddark'), t=0.012, inset=0.008)
    for k in range(8): a = math.radians(45 * k + 22); w.ball((0.342 * math.cos(a), -0.05, 0.342 * math.sin(a)), 0.022, 'bright', sides=6, rings=4)
    w.ball((0, -0.075, 0), (0.09, 0.055, 0.09), 'grey', sides=10, rings=6, top=C('steel')); w.band(0, 0.09, 0.03, 'steel', sides=10, axis='y', y=-0.075, fat=1.16)

@weapon
def vigil_heater(w):  # the Aegis of the Scarlet Commander: white steel, notched at the shoulder, a great red flame on it
    o = [(-0.1, 0.44), (0.1, 0.5), (0.3, 0.58), (0.44, 0.5), (0.4, 0.38), (0.46, 0.2), (0.42, -0.08), (0.28, -0.36), (0, -0.6), (-0.28, -0.36), (-0.42, -0.08), (-0.46, 0.2), (-0.4, 0.4), (-0.3, 0.5)]
    on = face(w, o, 'grey', 'cloud', rim_edge='bright', depth=0.1)
    fl = smooth([(0, -0.34, 1), (0.13, -0.24), (0.2, -0.06), (0.15, 0.1), (0.21, 0.24, 1), (0.09, 0.14), (0.08, 0.28), (0.02, 0.42, 1), (-0.03, 0.24), (-0.09, 0.16), (-0.15, 0.3, 1), (-0.17, 0.1), (-0.21, -0.05), (-0.13, -0.24)], 2, closed=True)
    lay(w, fl, on, 'red', 'orange', t=0.02, inset=0.025); lay(w, move(fl, s=0.5, z=-0.09), on, 'orange', (0xffc040, 'c'), t=0.03, inset=0.015)
    for x, z in ((0.36, 0.42), (-0.36, 0.4), (0.3, -0.27), (-0.3, -0.27)): w.ball((x, -0.055, z), 0.026, 'gold', sides=6, rings=4)

@weapon
def highguard_heater(w):  # the City Guard heater of Stormwind: blue-steel rim, a pale field, a gold lion's head
    on = face(w, heater(), 'blued', 'white', rim_edge='ice', depth=0.1)
    mane = lambda r, n, d: [(r * math.cos(2 * math.pi * k / n + 0.13) * (1 if k % 2 else d), 0.05 + 1.12 * r * math.sin(2 * math.pi * k / n + 0.13) * (1 if k % 2 else d)) for k in range(n)]
    lay(w, mane(0.25, 24, 0.8), on, 'brass', 'gold', t=0.02, inset=0.02); lay(w, mane(0.185, 18, 0.8), on, 'gold', 'palegold', t=0.032, inset=0.02)
    lay(w, both([(0, -0.1), (0.05, -0.085), (0.06, -0.01), (0.1, 0.05), (0.1, 0.13), (0.125, 0.19), (0.06, 0.165), (0, 0.15)]), on, 'palegold', 'gold', t=0.046, inset=0.022)
    lay(w, both([(0, -0.03), (0.035, 0.0), (0.02, 0.05), (0.03, 0.12), (0, 0.13)]), on, 'gold', 'palegold', t=0.06, inset=0.012); lay(w, both([(0, -0.07), (0.035, -0.06), (0, -0.045)]), on, 'soot', t=0.05, inset=0.006)
    for s in (1, -1): lay(w, (lambda q: q if s > 0 else flip(q))([(0.032, 0.055), (0.075, 0.075), (0.07, 0.1), (0.035, 0.08)]), on, 'soot', t=0.05, inset=0.006)
    for x, z in ((0.36, 0.42), (-0.36, 0.42), (0.39, 0.12), (-0.39, 0.12), (0.26, -0.27), (-0.26, -0.27), (0, -0.48)): w.ball((x, -0.05, z), 0.022, 'bright', sides=6, rings=4)
    lay(w, both([(0, -0.38), (0.07, -0.28), (0, -0.2)]), on, 'gold', 'palegold')

@weapon
def skullfire_shield(w):  # the Skullflame Shield: a great skull with burning eyes in a cage of thorned bone and gold
    o = both([(0, -0.6), (0.2, -0.42), (0.38, -0.14), (0.42, 0.14), (0.4, 0.42), (0.2, 0.48), (0, 0.5)]); on = face(w, o, 'gold', (0x4a1410, 'c'), rim_edge='palegold', depth=0.06, rim_w=0.16)
    for s in (1, -1):
        w.horn([(0.12 * s, -0.05, 0.44), (0.17 * s, -0.09, 0.6), (0.11 * s, -0.06, 0.78)], 0.06, 'gold', 'palegold'); w.horn([(0.36 * s, -0.05, 0.38), (0.48 * s, -0.09, 0.5), (0.5 * s, -0.05, 0.7)], 0.06, 'gold', 'palegold')
        w.horn([(0.41 * s, -0.05, 0.1), (0.54 * s, -0.09, 0.12), (0.6 * s, -0.05, 0.24)], 0.05, 'gold', 'palegold'); w.horn([(0.32 * s, -0.05, -0.2), (0.44 * s, -0.08, -0.26), (0.5 * s, -0.05, -0.2)], 0.045, 'gold', 'palegold')
        lay(w, (lambda q: q if s > 0 else flip(q))(smooth([(0.08, -0.36, 1), (0.22, -0.26), (0.3, -0.02), (0.28, 0.14), (0.33, 0.34, 1), (0.22, 0.24), (0.2, 0.0), (0.1, -0.16)], 2, closed=True)), on, 'g_fire', 'g_red', inner='g_yellow', t=0.02)
    w.horn([(0, -0.05, 0.46), (0, -0.1, 0.62), (0, -0.05, 0.86)], 0.07, 'gold', 'palegold'); w.skull((0, -0.09, 0.1), 0.24, 'bone', 'g_fire', rot=Matrix.Diagonal((1, 0.6, 1)))

@weapon
def drillspike_disk(w):  # the Drillborer Disk: a wheel of steel plates over earth-red stone, a blue-steel eye in the middle
    o = arc(0, 0, 0.46, 0, 345, 23); on = face(w, o, 'steel', (0x7a4a34, 'c'), rim_w=0.12, depth=0.09, rim_edge='bright')
    for k in range(6):
        a0, a1 = 60 * k + 8, 60 * k + 52 - 14; q = arc(0, 0, 0.385, a0, a1, 4) + list(reversed(arc(0, 0, 0.2, a0 + 4, a1 - 4, 3))); lay(w, q, on, 'grey' if k % 2 else 'steel', 'bright', t=0.026, inset=0.022)
        a = math.radians(60 * k + 52); w.spike((0.41 * math.cos(a), -0.05, 0.41 * math.sin(a)), (math.cos(a) * 0.8, -1, math.sin(a) * 0.8), 0.14, 0.04, 'grey', 'bright', sides=5)
    w.band(0, 0.17, 0.07, 'steel', sides=16, axis='y', y=-0.1, fat=1.12); w.ball((0, -0.1, 0), (0.155, 0.08, 0.17), 'blued', sides=12, rings=7, top=C('ice'))
    w.tube([(0, -0.16, 0), (0, -0.22, 0), (0, -0.34, 0)], [0.07, 0.05, 0.0], [C('steel'), C('bright')], sides=8)

@weapon
def ashen_bulwark(w):  # the Immovable Object: a tall slab of dark iron, a bronze brute's face on it, spurs at its corners
    o = both([(0, -0.66), (0.2, -0.54), (0.36, -0.34), (0.44, -0.02), (0.42, 0.36), (0.48, 0.54), (0.26, 0.56), (0, 0.5)]); on = face(w, o, 'brass', (0x5a5468, 'm'), rim_edge='palegold', depth=0.1, rim_w=0.12)
    lay(w, both([(0, -0.34), (0.09, -0.3), (0.15, -0.14), (0.2, 0.04), (0.17, 0.2), (0.24, 0.36), (0.1, 0.28), (0, 0.3)]), on, 'bronze', 'gold', t=0.035, inset=0.04)
    w.box((0, -0.16, 0.13), (0.15, 0.03, 0.035), 'gold', 'palegold', bev=0.6); w.box((0, -0.165, 0.03), (0.035, 0.035, 0.07), 'gold', 'palegold', bev=0.6); w.box((0, -0.14, -0.14), (0.1, 0.03, 0.035), 'soot', 'soot')
    for s in (1, -1):
        w.ball((0.08 * s, -0.145, 0.07), (0.03, 0.02, 0.018), 'g_yellow', sides=6, rings=4)
        for x in (0.03, 0.075): w.spike((x * s, -0.17, -0.17), (0, -0.1, 1), 0.08, 0.017, 'bone', sides=4)
        w.horn([(0.43 * s, -0.04, 0.5), (0.54 * s, -0.08, 0.6), (0.52 * s, -0.05, 0.78)], 0.055, 'steel', 'bright'); w.horn([(0.42 * s, -0.04, 0.02), (0.53 * s, -0.08, 0.0), (0.57 * s, -0.05, 0.12)], 0.045, 'steel', 'bright')
    for x, z in ((0.33, -0.3), (-0.33, -0.3), (0.38, 0.28), (-0.38, 0.28)): w.ball((x, -0.055, z), 0.026, 'palegold', sides=6, rings=4)

@weapon
def sunward_aegis(w):  # the Aegis of Stormwind: a tall six-sided shield, violet-blue bordered in white steel, a sun on it
    o = both([(0, -0.64), (0.3, -0.5), (0.45, -0.1), (0.45, 0.32), (0.28, 0.56), (0, 0.64)]); on = face(w, o, 'white', (0x3a4a9c, 'c'), rim_edge='bright', depth=0.12, rim_w=0.13, bow_=0.05)
    q = both([(0, -0.44), (0.2, -0.33), (0.31, -0.06), (0.31, 0.24), (0.18, 0.42), (0, 0.46)]); lay(w, q, on, 'gold', 'palegold', t=0.014, inset=0.012, inner=(0x2c3a86, 'c'))
    for k in range(12): a = math.radians(30 * k); L = 0.26 if k % 2 == 0 else 0.19; c, s = math.cos(a), math.sin(a); lay(w, [(c * 0.1 - s * 0.035, 0.03 + s * 0.1 + c * 0.035), (c * 0.1 + s * 0.035, 0.03 + s * 0.1 - c * 0.035), (c * L, 0.03 + s * L)], on, 'gold', 'palegold', t=0.028, inset=0.012)
    w.ball((0, -0.13, 0.03), (0.115, 0.05, 0.115), 'g_yellow', sides=12, rings=6, top=C('g_white')); w.band(0.03, 0.115, 0.05, 'gold', sides=14, axis='y', y=-0.13, fat=1.14)
    for s in (1, -1): w.horn([(0.2 * s, -0.05, 0.56), (0.32 * s, -0.09, 0.68), (0.5 * s, -0.05, 0.72)], 0.05, 'gold', 'palegold', squash=0.7)
    w.spike((0, -0.05, 0.6), (0, 0, 1), 0.18, 0.06, 'gold', 'palegold', sides=6)

# ── Quivers (on the back: the mouth up) and what casters hold in their off hand ───────────────────────────────────────
def quiver(w, body, trim, flap, stripe=None, n=6):
    ring = lambda z, a, b: [V((math.cos(2 * math.pi * k / 10) * a, math.sin(2 * math.pi * k / 10) * b, z)) for k in range(10)]
    b, t = C(body), C(trim); tones = [b * k for k in (1.1, 0.95, 0.85, 0.95, 1.1, 1.15, 1.0, 0.85, 0.95, 1.1)]
    w.loft([ring(-0.34, 0.05, 0.04), ring(-0.31, 0.075, 0.06), ring(-0.24, 0.08, 0.065), ring(-0.22, 0.078, 0.062), ring(0.16, 0.1, 0.08), ring(0.18, 0.106, 0.086), ring(0.3, 0.118, 0.095), ring(0.32, 0.108, 0.086), ring(0.26, 0.095, 0.074)], [t * 0.8, t, t * 1.15, tones, t, C(flap), t * 1.2, C('soot')])
    if stripe:
        for s in (1, -1): w.tube([(0.02 * s, -0.069, -0.2), (0.05 * s, -0.076, 0.0), (0.02 * s, -0.09, 0.15)], 0.009, stripe, sides=4)
    for k in range(n):
        a = 2 * math.pi * k / n; x, y = math.cos(a) * 0.05, math.sin(a) * 0.04; h = 0.52 + 0.03 * (k % 3)
        w.tube([(x, y, 0.2), (x * 1.5, y * 1.5, h)], 0.007, 'woodlight', sides=4)
        w.plate([(x * 1.4 - 0.028, h - 0.1), (x * 1.4, h - 0.13), (x * 1.4 + 0.028, h - 0.1), (x * 1.5 + 0.028, h), (x * 1.5, h - 0.02), (x * 1.5 - 0.028, h)], t=0.006, inset=0.006, col='red' if k % 2 else 'cloth', edge='cloth' if k % 2 else 'red', y=y * 1.45)

@weapon
def quiver_light(w):  # the Light Quiver: brown leather, a zigzag of gold cord
    quiver(w, 'leather', 'tan', 'leatherdark', 'cord')
@weapon
def quiver_heavy(w):  # the Heavy Quiver: red leather, brown mouth, corded in gold, a blue stone
    quiver(w, 'red', 'leather', 'leather', 'gold'); w.gem((0, -0.092, 0.24), 0.022, 'gemblue', 'steel')
@weapon
def quiver_night(w):  # the Quiver of the Night Watch: dark hide shod in steel
    quiver(w, 'navy', 'grey', 'dark', 'steel'); w.gem((0, -0.092, 0.24), 0.022, 'g_blue', 'bright')
@weapon
def quiver_sinew(w):  # the Ancient Sinew Wrapped Lamina: bone plates bound in sinew
    quiver(w, 'leatherdark', 'bone', 'boneold', 'bone')
    for z in (-0.14, -0.02, 0.1):
        for s in (1, -1): w.horn([(0.05 * s, -0.06, z), (0.12 * s, -0.05, z + 0.02), (0.15 * s, 0.0, z + 0.07)], 0.018, 'bone', 'cloth', sides=5)
    w.skull((0, -0.105, 0.23), 0.045, 'bone', 'g_green', jaw=False)

def orb(w, glow, light, metal, edge):
    w.ball((0, 0, 0.12), 0.115, glow, sides=12, rings=8, top=C(light)); w.band(-0.03, 0.06, 0.05, metal, sides=8, fat=1.3)
    for a in (45, 135, 225, 315): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); w.horn([(c * 0.05, s * 0.05, -0.02), (c * 0.125, s * 0.125, 0.04), (c * 0.13, s * 0.13, 0.15), (c * 0.09, s * 0.09, 0.22)], 0.022, metal, edge, sides=5)
@weapon
def orb_moss(w):  # the Moss Agate orbs: sea-green stone on a gold foot
    orb(w, (0x209878, 'g'), (0x8af0c8, 'g'), 'brass', 'palegold')
@weapon
def orb_blue(w):  # the Orb of Power: deep blue held in silver
    orb(w, (0x1a48c0, 'g'), 'g_blue', 'steel', 'bright')
@weapon
def orb_violet(w):  # the Orb of the Darkmoon: violet, a star caught in it, clawed in gold
    orb(w, (0x7a18a0, 'g'), (0xd860f0, 'g'), 'gold', 'palegold')
    for a in range(0, 360, 60): w.spike((0, -0.09, 0.12), (math.cos(math.radians(a)), -0.45, math.sin(math.radians(a))), 0.085, 0.014, 'g_white', 'g_white', sides=4)
@weapon
def orb_ember(w):  # the Fire Ruby: a burning red orb in black claws
    orb(w, (0xc02818, 'g'), 'g_fire', 'black', 'copper')
@weapon
def orb_sun(w):  # the Fordring's Seal and its kin: a golden light winged in gold
    orb(w, (0xe09a20, 'g'), 'g_yellow', 'gold', 'palegold')
    for s in (1, -1): w.plate((lambda o: o if s > 0 else flip(o))([(0.08, -0.02), (0.18, 0.02), (0.25, 0.14), (0.27, 0.28), (0.19, 0.2), (0.15, 0.1), (0.09, 0.04)]), t=0.016, inset=0.014, col='gold', edge='palegold')

# ── The starting weapons (every class's first, plain and worn) ────────────────────────────────────────────────────────
@weapon
def worn_sword(w):  # the Worn Shortsword: a short straight blade, a star-ended guard
    w.blade([(0.08, .06), (0.16, .072), (0.7, .062), (0.92, 0)], (0xa09a92, 'm'), 'bright', core='grey', t=0.028, core_w=0.22)
    w.plate(both([(0, -0.01), (0.07, 0.02), (0.17, -0.01), (0.1, 0.07), (0, 0.13)]), t=0.034, inset=0.018, col='brass', edge='gold', eth=0.014)
    w.wrap(-0.2, 0.0, 0.031, 'leather', 'leatherdark', turns=5); w.pommel(-0.235, 0.044, 'brass')

@weapon
def worn_axe(w):  # the Worn Axe: a woodcutter's grey wedge on a stick
    w.haft(-0.26, 0.7, 0.032, 'wood')
    w.plate([(-0.07, 0.47), (0.06, 0.47), (0.2, 0.38), (0.3, 0.39), (0.32, 0.55), (0.29, 0.71), (0.17, 0.68), (0.05, 0.65), (-0.07, 0.65)], t=0.042, inset=0.05, col='grey', edge='steel', cut=lambda x, z: x > 0.24)
    w.wrap(-0.2, 0.02, 0.036, 'leather', turns=5)

@weapon
def worn_mace(w):  # the Worn Mace: four leaf-shaped iron flanges on a wooden handle, a point on top
    w.haft(-0.24, 0.5, 0.032, 'wood'); w.band(0.46, 0.038, 0.05, 'grey'); w.pommel(-0.27, 0.045, 'grey')
    w.tube([(0, 0, 0.46), (0, 0, 0.62), (0, 0, 0.8)], [0.04, 0.045, 0.02], 'grey')
    for k in range(6):
        a = math.pi / 3 * k; c, s = math.cos(a), math.sin(a); n = V((-s, c, 0)) * 0.012
        q = [(0.03, 0.5), (0.1, 0.55), (0.135, 0.64), (0.09, 0.74), (0.02, 0.8)]; vs = [V((c * x, s * x, z)) + n * (1 - i % 5 / 9) for i, (x, z) in enumerate(q)] + [V((c * x, s * x, z)) - n for x, z in q]
        w.add(vs, [((4, 3, 2, 1, 0), C('steel')), ((5, 6, 7, 8, 9), C('steel') * 0.85)] + [((i, i + 1, i + 6, i + 5), C('bright')) for i in range(4)])
    w.spike((0, 0, 0.78), (0, 0, 1), 0.1, 0.028, 'steel', 'bright')

@weapon
def worn_dagger(w):  # the Worn Dagger: a plain leaf blade, a blue-grey guard
    w.blade([(0.05, .034), (0.14, .046), (0.34, .042), (0.52, 0)], 'steel', 'bright', t=0.02); w.guard(0.04, 0.085, 'blued', h=0.025, sweep=0.03); w.wrap(-0.16, 0.02, 0.026, 'leather', 'leatherdark', turns=5); w.pommel(-0.185, 0.034, 'blued')

@weapon
def worn_greatsword(w):  # the Worn Greatsword: a long dull blade, a notched brass guard with a blue stone
    w.blade([(0.12, .075), (0.22, .095), (1.25, .08), (1.5, 0)], (0x9a9894, 'm'), 'steel', core='grey', t=0.032, core_w=0.24)
    for s in (1, -1): w.plate((lambda o: o if s > 0 else flip(o))([(0.02, 0.03), (0.1, 0.05), (0.13, -0.01), (0.19, 0.03), (0.25, -0.01), (0.24, 0.13), (0.27, 0.22), (0.18, 0.17), (0.13, 0.2), (0.02, 0.15)]), t=0.032, inset=0.018, col='brass', edge='gold')
    w.gem((0, -0.03, 0.09), 0.036, 'gemblue', 'brass'); w.wrap(-0.4, 0.04, 0.034, 'leather', 'leatherdark', turns=8); w.pommel(-0.44, 0.055, 'brass')

@weapon
def worn_battleaxe(w):  # the Worn Battleaxe: a small double bit of blue-grey steel, fur at its neck
    w.haft(-0.5, 1.16, 0.036, 'wood'); o = smooth([(0.03, 0.86, 1), (0.14, 0.84), (0.26, 0.66, 1), (0.37, 0.8), (0.37, 1.0), (0.26, 1.16, 1), (0.14, 0.98), (0.03, 0.97, 1)], 3, closed=True)
    for s in (1, -1): w.plate(o if s > 0 else flip(o), t=0.034, inset=0.06, col='blued', edge='steel', cut=lambda x, z: abs(x) > 0.24)
    w.band(0.91, 0.045, 0.16, 'grey'); w.wrap(-0.35, 0.0, 0.04, 'leather', 'leatherdark', turns=6); w.wrap(0.62, 0.8, 0.052, 'tan', 'cloth', turns=3); w.pommel(-0.53, 0.05, 'grey')

@weapon
def worn_club(w):  # the Large Club: a rough faceted lump of pale stone on a banded pole
    w.haft(-0.5, 0.95, 0.04, 'wood'); r = lambda z, q, j: [V((math.cos(2 * math.pi * k / 7 + j) * q, math.sin(2 * math.pi * k / 7 + j) * q, z)) for k in range(7)]
    s = C('stonelight'); w.loft([r(0.84, 0.07, 0), r(0.94, 0.15, 0.2), r(1.1, 0.19, 0), r(1.24, 0.16, 0.25), r(1.32, 0.07, 0)], [s * 0.75, s * 0.9, s, s * 1.12])
    for z in (0.62, 0.8): w.band(z, 0.045, 0.06, 'grey')
    w.wrap(-0.35, 0.0, 0.044, 'leather', 'leatherdark', turns=6); w.band(-0.5, 0.042, 0.06, 'grey')

@weapon
def worn_spear(w):  # the Short Spear: a long grey leaf, bronze down its middle, bound on in red
    w.haft(-0.85, 1.35, 0.03, 'wood'); w.blade([(1.35, .035), (1.42, .085), (1.48, .07), (1.56, .075), (1.95, 0)], 'steel', 'bright', core='bronze', t=0.03, core_w=0.3)
    w.wrap(1.2, 1.36, 0.035, 'red', 'crimson', turns=3); w.wrap(-0.2, 0.2, 0.034, 'leather', turns=5); w.band(-0.84, 0.03, 0.05, 'grey')

@weapon
def worn_shield(w):  # a militia's round shield: planks and an iron hoop, no boss
    o = arc(0, 0, 0.34, 0, 337.5, 15); on = face(w, o, 'leather', 'wooddark', rim_w=0.13, depth=0.05, rim_edge='tan')
    for k in range(-2, 3): x = k * 0.112; h = math.sqrt(max(0, 0.29 ** 2 - (abs(x) + 0.045) ** 2)); lay(w, [(x - 0.053, -h + 2 * h * i / 5) for i in range(5, -1, -1)] + [(x + 0.053, -h + 2 * h * i / 5) for i in range(6)], on, C('wood') * (0.95 + 0.14 * (k % 2)), C('wooddark'), t=0.012, inset=0.009)
    w.box((0, -0.055, 0), (0.29, 0.016, 0.035), 'grey', 'steel', bev=0.4)
    for x in (-0.22, 0, 0.22): w.ball((x, -0.074, 0), 0.018, 'bright', sides=6, rings=4)

@weapon
def worn_bow(w):  # the Worn Shortbow: a bent brown stave, brass at the grip, a green-dyed string
    p = limb(0.68, 0.24, 0.0); bow(w, p, [0.036, 0.038, 0.036, 0.034, 0.031, 0.027, 0.023, 0.018, 0.013], [mix((0x7a3e1c, 'c'), 'wood', k / 7) for k in range(8)], string='moss'); grip(w, 0.04, 'brass', 'oldgold', half=0.105, turns=4)


# ── The old world's bosses' own (weapons_bosses.py) ───────────────────────────────────────────────────────────────────
import weapons_bosses
weapons_bosses.use(limb=limb, bow=bow, grip=grip, xbow=xbow, face=face, heater=heater, lay=lay); B.update(weapons_bosses.B)
import weapons_far # (Outland's and Northrend's)
weapons_far.use(limb=limb, bow=bow, grip=grip, xbow=xbow, face=face, heater=heater, lay=lay); B.update(weapons_far.B)
import weapons_dread # (the Death Knight's)
B.update(weapons_dread.B)
import weapons_green # (the ordinary, green ones)
weapons_green.use(limb=limb, bow=bow, grip=grip, xbow=xbow, face=face, heater=heater, lay=lay); B.update(weapons_green.B)
import weapons_blue # (the rare, blue ones)
weapons_blue.use(limb=limb, bow=bow, grip=grip, face=face, lay=lay); B.update(weapons_blue.B)
import weapons_fists # (knuckles, claws and the like, in a frame of their own)
B.update(weapons_fists.B)
import weapons_guns # (rifles and hand cannons)
B.update(weapons_guns.B)

# ── Build ─────────────────────────────────────────────────────────────────────────────────────────────────────────────
os.makedirs(OUT, exist_ok=True)
for name, fn in B.items():
    if ONLY and name not in ONLY: continue
    bpy.ops.wm.read_factory_settings(use_empty=True)
    w = W(); fn(w); o = w.finish(name); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, f'gw_{name}.glb'), export_format='GLB', export_apply=True, export_yup=True, export_vertex_color='MATERIAL')
    print('EXPORTED', name, len(o.data.polygons))
    if os.environ.get('RENDER'):
        s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = 12; s.cycles.use_denoising = True; s.cycles.max_bounces = 2
        s.view_settings.view_transform = 'Standard'; s.render.film_transparent = bool(os.environ.get('TRANSPARENT'))
        s.world = bpy.data.worlds.new('W'); s.world.use_nodes = True; s.world.node_tree.nodes['Background'].inputs[0].default_value = (0.62, 0.66, 0.72, 1)
        sun = bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')); s.collection.objects.link(sun); sun.data.energy = 3.0; sun.rotation_euler = (math.radians(50), 0, math.radians(-30))
        cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); s.collection.objects.link(cam); s.camera = cam; cam.data.type = 'ORTHO'
        P = [v.co for v in o.data.vertices]; lo = V([min(p[i] for p in P) for i in range(3)]); hi = V([max(p[i] for p in P) for i in range(3)]); c = (lo + hi) / 2; d = hi - lo
        flat = d.z < d.x * 0.6 # (a bow or a crossbow lies along the ground: seen from above)
        gun = name in weapons_guns.B # (seen side on, its mouth a little toward you)
        cam.location = c + (V((-5, -1.4, 1.2)) if gun else V((0, -1.2, 5)) if flat else V((1.4, -5, 0.8))); cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
        wide, tall = (d.y, d.z + 0.15) if gun else (d.x, d.y if flat else d.z); cam.data.ortho_scale = max(wide, tall) * 1.08
        s.render.resolution_x, s.render.resolution_y = (420, int(420 * max(0.35, min(1, tall / wide + 0.1)))) if wide > tall else (int(420 * max(0.35, min(1, wide / tall + 0.1))), 420)
        s.render.filepath = os.path.join(OUT, f'gw_{name}.png'); bpy.ops.render.render(write_still=True)
