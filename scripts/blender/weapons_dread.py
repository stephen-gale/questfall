# The Dread Knight's runeblades, each after WoW's from its picture (the table and a verdict each: mobs/tiers/dreadknight-brief.md
# on the models branch). weapons.py builds them with the rest, in the same frame (weapons_bosses.py).
from weaponkit import C, smooth, flip, both
from weapons_bosses import P, two, held, long

B = {}
def weapon(fn): B[fn.__name__] = fn; return fn
DEEP, VEIL = (0x262a4c, 'm'), (0x34406a, 'm')
RUNES = ([(-.05, -.05), (-.01, -.06), (.0, -.02), (.05, -.03), (.03, .01), (.045, .05), (.0, .025), (-.02, .06), (-.03, .01)],
         [(-.045, .02), (-.02, -.05), (.0, -.01), (.03, -.06), (.05, .0), (.025, .015), (.03, .055), (-.01, .03)],
         [(-.05, -.02), (.0, -.055), (.05, -.04), (.02, -.01), (.05, .04), (.0, .03), (-.04, .055), (-.02, .01)])
def written(w, zs, s=1.0, y=0.024, col='g_blue'):
    """Runes down a fuller, no two neighbours alike, on both faces."""
    for i, z in enumerate(zs):
        for d in (-y, y): w.plate([(a * s, b * s + z) for a, b in RUNES[i % 3]], t=0.012, inset=0.008 * s, col=col, edge='g_ice', y=d)

@weapon
def runed_soulblade(w):  # Runed Soulblade: a night-blue blade stepping in to its point, veins of red fire, red bat's wings, a blue eye
    half = [(0.0, 0.1, 1), (0.13, 0.12, 1), (0.215, 0.34, 1), (0.225, 0.52, 1), (0.165, 0.6, 1), (0.185, 0.9, 1), (0.19, 0.98, 1), (0.13, 1.06, 1), (0.145, 1.34, 1), (0.145, 1.42, 1), (0.095, 1.5, 1), (0.075, 1.78, 1), (0, 2.08, 1)]
    w.plate(both([q[:2] for q in half]), t=0.036, inset=0.038, col='steel', edge='bright', inner=DEEP, inner_w=0.012, sink=0.35)
    vein = lambda z, s: [(0, z - 0.14 * s), (0.055 * s, z - 0.02 * s), (0.105 * s, z + 0.15 * s), (0.045 * s, z + 0.08 * s), (0.03 * s, z + 0.2 * s), (0, z + 0.13 * s)]
    for z, s in ((0.44, 1.0), (0.68, 0.92), (0.92, 0.95), (1.14, 0.72)):
        for y in (-0.024, 0.024): w.plate(both(vein(z, s)), t=0.012, inset=0.016, col='gemred', edge='g_red', y=y)
    def wing(s, f):
        w.plate(f([(0.05, 0.06), (0.2, 0.01), (0.33, -0.1), (0.5, -0.12), (0.44, -0.03), (0.52, 0.08), (0.41, 0.09), (0.4, 0.2), (0.28, 0.14), (0.16, 0.2), (0.05, 0.17)]), t=0.012, inset=0.012, col='red', edge='crimson')
        for tip in ((0.52, -0.13), (0.54, 0.09), (0.41, 0.22)): w.horn([(0.05 * s, 0, 0.1), (0.2 * s, 0, 0.06 + tip[1] * 0.4), (tip[0] * s, 0, tip[1])], 0.036, 'steel', 'bright', sides=6)
    two(wing)
    w.ball((0, 0, 0.13), (0.12, 0.055, 0.12), 'grey', sides=10, rings=5); w.gem((0, -0.05, 0.14), 0.062, 'g_blue', 'white')
    for k in range(-2, 3):
        for y in (-0.05, 0.05): w.spike((0.036 * k, y, 0.225 - abs(k) * 0.012), (k * 0.12, 0, 1), 0.06, 0.016, 'bone', sides=4)
    long(w, 'red', 'crimson', 'steel'); w.band(0.03, 0.045, 0.05, 'bright'); w.spike((0, 0, -0.55), (0, 0, -1), 0.12, 0.035, 'steel', 'g_blue')

@weapon
def ebon_greatsword(w):  # Greatsword of the Ebon Blade: a slab of silver split at its point, a night-blue middle written with runes, a skull and copper spikes
    half = [(0.16, 0.12), (0.19, 0.42), (0.205, 1.1), (0.29, 1.22), (0.28, 1.46), (0.1, 2.08), (0.035, 1.88), (0, 1.86)]
    w.plate(both(half), t=0.036, inset=0.06, col='steel', edge='bright', inner=DEEP, inner_w=0.004, sink=0.4)
    for y in (-0.018, 0.018): w.plate(both([(0.125, 0.42), (0.135, 1.06), (0.19, 1.26), (0.18, 1.44), (0.05, 1.84), (0, 1.82)]), t=0.02, inset=0.014, col=DEEP, edge=VEIL, y=y)
    written(w, [0.62, 0.85, 1.08, 1.32, 1.56], 1.65, 0.034)
    w.plate(both([(0, 0.02), (0.13, 0.03), (0.25, 0.12), (0.2, 0.26), (0.22, 0.42), (0.11, 0.38), (0, 0.5)]), t=0.06, inset=0.03, col='blued', edge='steel')
    w.skull((0, -0.055, 0.25), 0.1, 'white', 'g_blue'); w.skull((0, 0.055, 0.25), 0.1, 'white', 'g_blue', rot=(0, 0, 180))
    def arm(s, f):
        w.horn([(0.1 * s, 0, 0.1), (0.2 * s, 0, 0.07), (0.3 * s, 0, 0.09)], 0.036, 'copper', 'copper'); w.plate(f([(0.26, 0.02), (0.31, 0.06), (0.5, 0.13), (0.31, 0.16), (0.24, 0.19), (0.29, 0.1)]), t=0.036, inset=0.03, col='bronze', edge='copper')
        for y in (-0.06, 0.06): w.horn([(0.06 * s, y, 0.33), (0.13 * s, y * 1.15, 0.36), (0.15 * s, y, 0.23)], 0.02, 'white', 'bright', sides=5)
    two(arm)
    long(w, 'navy', 'copper', 'copper'); w.gem((0, -0.066, 0.09), 0.034, 'copper', 'bronze'); w.plate(both([(0, -0.62), (0.075, -0.58), (0.055, -0.5), (0, -0.47)]), t=0.055, inset=0.025, col='bronze', edge='copper')

@weapon
def runed_soulsaber(w):  # Runed Soulsaber: a violet-grey saber sweeping up to a hook, a gilt spine curling along it from a great blue eye
    o = smooth([(0.07, 0.1, 1), (0.1, 0.24), (0.06, 0.4), (0.07, 0.52), (0.13, 0.6, 1), (0.33, 0.5, 1), (0.25, 0.7), (0.25, 0.92), (0.18, 1.13), (0.0, 1.28), (-0.36, 1.34, 1), (-0.2, 1.17), (-0.13, 1.0), (-0.12, 0.8), (-0.12, 0.5), (-0.13, 0.3), (-0.09, 0.1, 1)], 3, closed=True)
    w.plate(o, t=0.036, inset=0.07, col=(0x6e6e98, 'm'), edge=(0xb4b6d6, 'm'), inner=(0x565884, 'm'), inner_w=0.03, sink=0.3)
    for y in (-0.034, 0.034):
        w.horn([(0.0, y, 0.12), (-0.04, y, 0.3), (0.005, y, 0.5), (0.0, y, 0.68), (0.07, y, 0.78), (0.1, y, 0.7)], 0.052, (0x8c8268, 'm'), 'palegold', sides=6)
        w.horn([(0.05, y, 0.16), (0.03, y, 0.34), (0.05, y, 0.52)], 0.026, 'violetsteel', 'lilac', sides=5); w.horn([(-0.06, y, 0.16), (-0.08, y, 0.36), (-0.03, y, 0.6)], 0.026, 'violetsteel', 'lilac', sides=5)
        for a, b, c in (((0.17, 0.72), (0.2, 0.9), 0.012), ((0.17, 0.98), (0.07, 1.14), 0.012), ((-0.02, 1.19), (-0.2, 1.27), 0.01)): w.plate([a, ((a[0] + b[0]) / 2 + 0.018, (a[1] + b[1]) / 2 + 0.01), b, ((a[0] + b[0]) / 2 - 0.006, (a[1] + b[1]) / 2 - 0.01)], t=0.012, inset=0.006, col='g_blue', edge='g_ice', y=y * 0.75)
    w.ball((0, 0, 0.13), (0.12, 0.055, 0.14), (0x8c8c98, 'm'), sides=6, rings=5); w.gem((0, -0.045, 0.13), 0.072, 'g_blue', 'grey', tall=1.3)
    for s in (1, -1): w.plate((lambda o: o if s > 0 else flip(o))([(0, -0.05), (0.13, -0.07), (0.29, 0.0), (0.38, 0.13), (0.23, 0.075), (0.09, 0.07), (0, 0.06)]), t=0.07, inset=0.035, col=(0x7c7668, 'm'), edge='palegold')
    held(w, 'navy', 'soot', (0x8c8268, 'm'))

@weapon
def ramskull_runeblade(w):  # the first of Blizzard's own drawings of death knight runeblades: a ram's skull, thorns down both edges, runes to the point
    half = [(0.06, 0.12), (0.12, 0.28), (0.2, 0.24), (0.145, 0.38), (0.135, 0.46), (0.2, 0.44), (0.125, 0.58), (0.115, 0.66), (0.165, 0.66), (0.1, 0.8), (0.085, 1.0), (0.055, 1.2), (0, 1.44)]
    w.plate(both(half), t=0.034, inset=0.034, col='steel', edge='bright', inner=DEEP, inner_w=0.01, sink=0.35); written(w, [0.5, 0.65, 0.8, 0.94, 1.07], 0.82, 0.022)
    w.ball((0, 0, 0.26), (0.1, 0.085, 0.09), 'bone', sides=9, rings=6)
    for y in (-1, 1): # (the ram's long face, its nose at the grip)
        w.tube([(0, 0.05 * y, 0.28), (0, 0.075 * y, 0.17), (0, 0.06 * y, 0.05)], [0.075, 0.055, 0.032], ['bone', 'bone', 'boneold'], sides=8)
        for sx in (1, -1): w.ball((0.062 * sx, 0.075 * y, 0.235), (0.024, 0.02, 0.028), 'g_blue', sides=7, rings=4); w.spike((0.035 * sx, 0.075 * y, 0.29), (0.25 * sx, 0, 1), 0.13, 0.02, 'bone', sides=5)
    two(lambda s, f: w.horn([(0.05 * s, 0, 0.27), (0.13 * s, 0, 0.33), (0.23 * s, 0, 0.3), (0.26 * s, 0, 0.18), (0.2 * s, 0, 0.09), (0.13 * s, 0, 0.13), (0.17 * s, 0, 0.18), (0.3 * s, 0, 0.13), (0.4 * s, 0, 0.19)], 0.055, 'boneold', 'bone', sides=7))
    w.box((0, 0, 0.045), (0.09, 0.055, 0.035), 'blued', 'steel', bev=0.4); held(w, 'dark', 'soot', 'blued'); w.spike((0, 0, -0.31), (0, 0, -1), 0.07, 0.026, 'steel')
