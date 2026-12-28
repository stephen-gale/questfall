# The old world's bosses' own weapons and shields (src/engine/bossLoot.ts), each after WoW's item of the name beside it,
# from its picture or its icon (the census and a verdict each: gear_weapons/boss-loot-brief.md on the models branch).
# weapons.py builds them with the rest, in the same frame: the grip at the origin, the weapon up +Z, an axe's blade out along
# +X, a bow's limbs along X, a shield's face toward -Y.
import math
from mathutils import Vector as V
from weaponkit import C, mix, smooth, arc, flip, move, both

B = {}
def weapon(fn): B[fn.__name__] = fn; return fn
def use(**shapes): globals().update(shapes) # (weapons.py's: limb, bow, grip, xbow, face, heater, lay)

# ── Shorthands ────────────────────────────────────────────────────────────────────────────────────────────────────────
def turn(o): return [(-q[0], *q[1:]) for q in reversed(o)] # (flip, for outlines with their corners marked)
def two(fn):
    """fn(side, outline -> outline on that side), for each side."""
    for s in (1, -1): fn(s, (lambda o: o) if s > 0 else turn)
def around(n, fn, off=0.0):
    for k in range(n): a = 2 * math.pi * k / n + off; fn(math.cos(a), math.sin(a), k)
def P(w, o, n=3, **k): w.plate(smooth(o, n, closed=True), **k)
def held(w, a, b=None, pom='steel', r=0.034, turns=5, size=0.055): w.wrap(-0.24, 0.02, r, a, b, turns=turns); w.pommel(-0.28, size, pom) # a one-hander's grip
def shank(w, a, b=None, pom='steel', size=0.042): w.wrap(-0.17, 0.02, 0.028, a, b, turns=5); w.pommel(-0.2, size, pom) # a dagger's
def long(w, a, b=None, pom='steel', size=0.068): w.wrap(-0.46, 0.05, 0.038, a, b, turns=9); w.pommel(-0.51, size, pom) # a two-hander's
def shaft(w, col, top=1.0, bands=(), metal='gold', a='leather', b=None, r=0.034, foot='spike', low=-0.85, grip_=(-0.14, 0.24)):
    """A staff's pole: banded, wound where it's held, shod."""
    w.haft(low, top, r, col); w.wrap(grip_[0], grip_[1], r * 1.16, a, b, turns=6)
    for z in bands: w.band(z, r * 1.08, 0.06, metal)
    if foot == 'spike': w.spike((0, 0, low), (0, 0, -1), 0.14, r * 1.05, metal, sides=6)
    elif foot: w.band(low, r, 0.07, foot)
def axe_haft(w, col, top, low=-0.6, metal='grey', a='leather', b=None, r=0.043): w.haft(low, top, r, col); w.wrap(low + 0.13, low + 0.5, r * 1.1, a, b, turns=6); w.pommel(low - 0.04, r * 1.4, metal)
def rod(w, a, b, metal, col, top=0.36): # a wand's handle
    w.wrap(-0.2, 0.12, 0.028, a, b, turns=6); w.haft(0.1, top, 0.025, col)
    for z in (-0.2, 0.13, top): w.band(z, 0.03, 0.04, metal)
def crescent(w, x0, z, r, col, edge, reach=0.5, inner=None, s=1, t=0.036, inset=0.06, horn=1.0, neck=0.1):
    """An axe's half moon, its middle at height z: r half its height, reach how far out."""
    o = smooth([(x0, z + neck, 1), (x0 + reach * 0.35, z + neck * 1.3), (x0 + reach * 0.55, z + r * 0.62), (x0 + reach * 0.62, z + r * horn, 1), (x0 + reach * 0.92, z + r * 0.5), (x0 + reach, z), (x0 + reach * 0.92, z - r * 0.5),
                (x0 + reach * 0.62, z - r, 1), (x0 + reach * 0.55, z - r * 0.62), (x0 + reach * 0.35, z - neck * 1.3), (x0, z - neck, 1)], 3, closed=True)
    w.plate(o if s > 0 else flip(o), t=t, inset=inset, col=col, edge=edge, inner=inner, inner_w=0.02, cut=lambda x, q: abs(x) > x0 + reach * 0.5)
def runes(w, zs, col, y=0.026, s=1.0, x=0.0):
    for i, z in enumerate(zs):
        o = [(-0.026, -0.05), (0.0, -0.02), (0.026, -0.05), (0.012, 0.03), (0, 0.06), (-0.012, 0.03)] if i % 2 else [(0, -0.06), (0.024, 0), (0, 0.06), (-0.024, 0)]
        for d in (-y, y): w.plate(move(o, x=x, z=z, s=s), t=0.007, inset=0.007 * s, col=col, edge=col, y=d)
def bough(w, pts, r, col, n=3, ks=(1.05, 0.72, 1.2, 0.8, 1.1, 0.74, 1.15)):
    """A crooked length of wood through (x, z) points, thinning by r's two ends."""
    q = smooth(pts, n); m = len(q); w.tube([(x, 0, z) for x, z in q], [r[0] + (r[1] - r[0]) * i / (m - 1) for i in range(m)], [[C(col) * k for k in ks]] * m, sides=7, blend=True)
def claws(w, z, n, out, up, r, col, tip, base=0.03, off=0.4, turn=0.6):
    around(n, lambda c, s, k: w.horn([(c * base, s * base, z), (c * out, s * out, z + up * 0.4), (c * out * turn, s * out * turn, z + up)], r, col, tip, sides=5), off)
def plates(w, on, r0, r1, n, cols, edge='bright', gap=8, off=0, t=0.022):
    for k in range(n):
        a0, a1 = 360 * k / n + off + gap / 2, 360 * (k + 1) / n + off - gap / 2
        lay(w, arc(0, 0, r1, a0, a1, 4) + list(reversed(arc(0, 0, r0, a0 + 2, a1 - 2, 3))), on, cols[k % len(cols)], edge, t=t, inset=0.018)
def studs(w, spots, col='bright', r=0.022, y=-0.05):
    for x, z in spots: w.ball((x, y, z), r, col, sides=6, rings=4)

SCALE = (0xc8b078, 'c')

# ── Ragefire Chasm, the Wailing Caverns ───────────────────────────────────────────────────────────────────────────────
@weapon
def cursed_felblade(w):  # Cursed Felblade: a black-backed scimitar, hooked and toothed behind, a square gold collar
    P(w, [(-0.05, 0.1, 1), (-0.07, 0.36), (-0.14, 0.4, 1), (-0.07, 0.5), (-0.08, 0.64), (-0.15, 0.7, 1), (-0.04, 0.8), (0.06, 0.98), (0.26, 1.12), (0.5, 1.08, 1), (0.44, 1.0), (0.46, 0.9, 1), (0.28, 0.92), (0.14, 0.72), (0.08, 0.4), (0.06, 0.1, 1)], t=0.03, inset=0.045, col='dark', edge='white', cut=lambda x, z: x > 0.05 and z < 1.0 or z > 1.05)
    w.box((0, 0, 0.07), (0.1, 0.06, 0.055), 'gold', 'palegold', bev=0.35); w.box((0, 0, 0.0), (0.06, 0.05, 0.03), 'gold', 'palegold', bev=0.4); two(lambda s, f: w.spike((0.08 * s, 0, 0.08), (s, 0, 0.8), 0.09, 0.03, 'gold', 'palegold'))
    held(w, 'red', 'crimson', 'gold')
@weapon
def stinging_viper(w):  # Stinging Viper: a purple cobra reared to strike, its ribbed hood spread for the head
    w.tube([(0, 0, -0.26), (0.015, 0, 0.0), (-0.015, 0, 0.3), (0, 0, 0.52)], [0.034, 0.036, 0.042, 0.06], [[C('purple') * k for k in (0.8, 0.6, 0.9, 0.7)]] * 3); w.wrap(-0.24, 0.0, 0.04, 'dark', 'soot', turns=5); w.band(-0.27, 0.036, 0.06, 'steel')
    P(w, both([(0, 0.4), (0.07, 0.48), (0.2, 0.72), (0.23, 0.9), (0.14, 1.02), (0, 1.04)]), t=0.05, inset=0.07, col='purple', edge='lilac', eth=0.012)
    for k in range(5): w.box((0, -0.055, 0.52 + 0.085 * k), (0.045 + 0.018 * k, 0.012, 0.028), 'lilac', 'lilac', bev=0.6)
    w.ball((0, -0.1, 1.0), (0.1, 0.13, 0.065), 'purple', sides=9, rings=6, top=C('lilac'))
    two(lambda s, f: (w.ball((0.06 * s, -0.17, 1.03), 0.02, 'g_yellow', sides=6, rings=4), w.spike((0.04 * s, -0.2, 0.97), (0, -0.3, -1), 0.1, 0.014, 'bone', sides=4)))
@weapon
def living_root(w):  # Living Root: one red-brown root, kinked along its length, curled back on itself at the top
    bough(w, [(0.05, -0.95), (-0.03, -0.6), (0.02, -0.2), (-0.01, 0.2), (0.03, 0.5), (-0.05, 0.8), (-0.04, 1.1), (0.04, 1.32), (0.2, 1.4), (0.3, 1.26), (0.26, 1.1), (0.16, 1.1), (0.15, 1.19)], (0.022, 0.05), (0x9a5638, 'c'))
    for z, d, x in ((-0.45, 1, -0.02), (0.46, -1, 0.02), (0.82, 1, -0.05), (1.12, -1, -0.04)): w.horn([(x, 0, z), (x + 0.07 * d, 0, z + 0.05), (x + 0.09 * d, 0, z + 0.14)], 0.024, (0x9a5638, 'c'), 'tan', sides=5)
    w.ball((0.17, 0, 1.24), 0.045, 'g_pink', sides=8, top=C('g_violet')); w.feather((0.3, 0, 1.26), (0.7, -0.2, -0.5), 0.15, 0.035, 'moss', 'green')
@weapon
def kreshs_back(w):  # Kresh's Back: a turtle's shell, tan plates like cut stones, green in the seams
    o = arc(0, 0, 0.42, 22, 337, 7, rz=0.46); on = face(w, o, 'moss', 'green', rim_w=0.08, depth=0.17, rim_edge='bone', back='boneold'); T = (0xb08a56, 'c')
    lay(w, arc(0, 0, 0.17, 0, 300, 5), on, C(T) * 1.1, 'tan', t=0.05, inset=0.045)
    for k in range(6):
        a = 60 * k; lay(w, arc(0, 0, 0.385, a + 3, a + 57, 2, rz=0.42) + list(reversed(arc(0, 0, 0.19, a + 5, a + 55, 1))), on, C(T) * (0.8 if k % 2 else 1.0), 'tan' if k % 2 else SCALE, t=0.05, inset=0.04)

# ── The Deadmines ─────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def emberstone_staff(w):  # Emberstone Staff: a thin dark red pole, a red crystal lance in a silver claw, a smaller one at the foot
    shaft(w, (0x7a2c24, 'c'), 1.0, (-0.2, 0.32, 0.66, 0.98), 'gold', 'leatherdark', 'soot', r=0.03, foot=None); claws(w, 0.98, 4, 0.1, 0.24, 0.028, 'steel', 'bright')
    w.crystal((0, 0, 0.98), (0, 0, 1), 0.52, 0.085, 'g_red', 'g_fire', sides=6); two(lambda s, f: w.crystal((0.04 * s, 0, 1.02), (0.6 * s, 0, 1), 0.22, 0.032, 'g_red', 'g_fire')); w.band(-0.84, 0.034, 0.08, 'steel'); w.crystal((0, 0, -0.86), (0, 0, -1), 0.22, 0.045, 'g_red', 'g_fire')
@weapon
def buzzer_blade(w):  # Buzzer Blade: a gnome's saw for a guard, a leaf of bright steel, a violet grip
    w.blade([(0.1, .045), (0.2, .062), (0.5, .055), (0.62, .066), (0.8, 0)], 'steel', 'white', core='grey', t=0.026, core_w=0.18)
    w.plate([(q * math.cos(math.radians(a)), 0.05 + q * math.sin(math.radians(a))) for k in range(8) for a, q in ((45 * k + 90, 0.17 if k % 2 == 0 else 0.11), (45 * k + 105, 0.06))], t=0.026, inset=0.02, col='grey', edge='bright')
    w.band(0.05, 0.045, 0.06, 'steel', sides=10, axis='y'); shank(w, 'violet', 'navy', 'steel')
@weapon
def impaling_harpoon(w):  # Impaling Harpoon: a plain long pole, a blue-black barbed whaling head bound on with wire
    w.haft(-1.0, 1.5, 0.033, 'woodlight'); w.haft(1.46, 1.72, 0.022, 'dark'); w.wrap(1.36, 1.54, 0.04, 'steel', 'dark', turns=5); w.wrap(-0.2, 0.2, 0.038, 'leather', turns=6)
    w.plate(both([(0, 1.7), (0.05, 1.78), (0.15, 1.7), (0.09, 1.96), (0, 2.3)]), t=0.04, inset=0.04, col='blued', edge='ice'); two(lambda s, f: w.horn([(0.01 * s, 0, 1.68), (0.09 * s, 0, 1.63), (0.12 * s, 0, 1.52)], 0.022, 'blued', 'bright'))
    w.band(-0.99, 0.035, 0.06, 'dark'); w.tube([(0.04, 0, 1.4), (0.12, 0, 1.24), (0.05, 0, 1.08), (0.04, 0, 0.94)], 0.011, 'cord', sides=5)

# ── Shadowfang Keep ───────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def meteor_shard(w):  # Meteor Shard: a blade cut like a fir tree, three pairs of barbs to its point
    w.plate(both([(0, 0.06), (0.05, 0.08), (0.05, 0.16), (0.15, 0.14), (0.08, 0.3), (0.13, 0.3), (0.065, 0.46), (0.105, 0.47), (0.045, 0.63), (0, 0.86)]), t=0.03, inset=0.032, col=(0xb0aa92, 'm'), edge='white', inner=(0x7a7462, 'm'), inner_w=0.012)
    w.band(0.05, 0.05, 0.06, 'dark'); shank(w, (0x6a3a3a, 'c'), 'leatherdark', 'grey')
@weapon
def odos_ley_staff(w):  # Odo's Ley Staff: an open three-cornered frame of pale metal, violet light running round it
    shaft(w, 'violetsteel', 0.94, (-0.2, 0.3, 0.62, 0.92), 'gold', 'violet', 'navy')
    A = [(0, 0.98), (0.3, 1.5), (-0.3, 1.5)]
    for i in range(3):
        a, b = A[i], A[(i + 1) % 3]; w.tube([(a[0], 0, a[1]), (b[0], 0, b[1])], 0.036, 'violetsteel', sides=6); w.tube([(a[0] * 0.72, 0, 1.33 + (a[1] - 1.33) * 0.72), (b[0] * 0.72, 0, 1.33 + (b[1] - 1.33) * 0.72)], 0.014, 'g_violet', sides=5)
        m = V(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2)); w.box(m, (0.05, 0.05, 0.05), 'violet', 'lilac', bev=0.6)
    for x, z in A: w.ball((x, 0, z), 0.062, 'gold', sides=7, rings=5, top=C('palegold'))
@weapon
def arced_war_axe(w):  # Arced War Axe: a plain steel arc on a heavy brass socket, a red grip
    axe_haft(w, 'wooddark', 1.24, a='red', b='crimson', metal='brass'); crescent(w, 0.06, 1.05, 0.44, 'steel', 'bright', reach=0.46, neck=0.12)
    w.box((0.02, 0, 1.05), (0.1, 0.075, 0.13), 'brass', 'palegold', bev=0.4); w.box((-0.12, 0, 1.05), (0.06, 0.055, 0.07), 'brass', 'palegold', bev=0.4)
    for z in (0.86, 1.24): w.band(z, 0.05, 0.07, 'brass')
    w.spike((0, 0, 1.24), (0, 0, 1), 0.12, 0.045, 'brass', 'palegold')

# ── Blackfathom Deeps ─────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def strike_hydra(w):  # Strike of the Hydra: a long green-steel blade with a slanted point, a gold cross with paired spurs
    w.plate([(-0.075, 0.12), (-0.085, 1.2), (-0.09, 1.66), (0.05, 1.92), (0.15, 1.98), (0.1, 1.6), (0.085, 0.9), (0.075, 0.12)], t=0.036, inset=0.04, col=(0x5a9a6a, 'm'), edge='bright', inner=(0x2e6a48, 'm'), inner_w=0.014)
    w.guard(0.09, 0.2, 'gold', h=0.036, sweep=0.03, tip='palegold'); w.guard(0.02, 0.13, 'gold', h=0.028, sweep=-0.04); w.gem((0, -0.045, 0.09), 0.032, 'gemgreen', 'palegold'); long(w, 'moss', 'leatherdark', 'gold')
@weapon
def rod_sleepwalker(w):  # Rod of the Sleepwalker: a bent black branch bound in pale cord, a sea-green stone held at its end
    bough(w, [(-0.06, -0.95), (-0.03, -0.75), (0.02, -0.4), (0, 0.1), (0.01, 0.6), (0.0, 1.05)], (0.024, 0.04), 'wooddark')
    for z in (-0.3, 0.3, 0.62): w.wrap(z, z + 0.1, 0.046, 'cord', 'moss', turns=3)
    w.wrap(-0.12, 0.2, 0.042, 'leather', turns=5); claws(w, 1.0, 4, 0.12, 0.3, 0.03, 'wooddark', 'bark'); w.ball((0, 0, 1.2), (0.085, 0.085, 0.1), 'g_teal', sides=9, rings=6, top=C('g_white'))
@weapon
def bite_serrakis(w):  # Bite of Serra'kis: a thresher's fang, white and red-rooted, lashed into leather
    P(w, [(-0.06, 0.05, 1), (-0.055, 0.3), (0.0, 0.55), (0.17, 0.78, 1), (0.13, 0.5), (0.085, 0.28), (0.07, 0.05, 1)], 4, t=0.04, inset=0.05, col='cloth', edge='white', eth=0.006)
    P(w, [(-0.045, 0.08, 1), (-0.03, 0.28), (0.02, 0.44, 1), (0.02, 0.26), (0.05, 0.08, 1)], t=0.046, inset=0.03, col='red', edge='crimson'); w.wrap(0.0, 0.13, 0.066, 'tan', 'leather', turns=3); shank(w, 'boneold', 'leather', 'bone')
@weapon
def fallenroot_bow(w):  # Fallenroot Longbow: smooth limbs of golden root, orange cord at the ends
    p = limb(0.95, 0.34, 0.05); bow(w, p, [0.046, 0.052, 0.054, 0.05, 0.045, 0.038, 0.032, 0.026, 0.02], [mix((0xb88a2c, 'c'), (0x8a5a1c, 'c'), (k % 3) / 3) for k in range(8)], squash=0.8)
    for s in (1, -1):
        for d in (-0.045, -0.015, 0.015, 0.045): w.band(0, 0.038, 0.03, 'orange', at=((p[7][0] + d) * s, 0), y=p[7][1] + d * 0.7, axis='x', fat=1.2)
        w.horn([(p[3][0] * s, p[3][1], 0), ((p[3][0] + 0.05) * s, p[3][1] - 0.08, 0), ((p[3][0] + 0.13) * s, p[3][1] - 0.09, 0)], 0.022, (0xb88a2c, 'c'), 'ash')
    grip(w, 0.05, 'leather', 'leatherdark')

# ── The Stockade, the Scarlet Monastery's graveyard ───────────────────────────────────────────────────────────────────
@weapon
def prison_shank(w):  # Prison Shank: a scrap of pale iron ground to a hook, rag round the end he holds
    P(w, [(-0.045, -0.02, 1), (-0.06, 0.18), (-0.02, 0.4), (0.1, 0.56), (0.26, 0.62, 1), (0.17, 0.46), (0.09, 0.28), (0.05, -0.02, 1)], 4, t=0.024, inset=0.03, col=(0xa89a98, 'm'), edge='white', inner=(0x5a4a4a, 'm'), inner_w=0.008)
    P(w, [(-0.05, 0.0, 1), (-0.05, -0.12), (-0.02, -0.26, 1), (0.05, -0.24, 1), (0.045, -0.1), (0.05, 0.0, 1)], t=0.034, inset=0.02, col=(0x6a7050, 'c'), edge='boneold'); w.wrap(-0.02, 0.05, 0.05, 'tan', 'leather', turns=2); studs(w, [(-0.005, -0.09), (0.01, -0.18)], 'steel', 0.016, -0.034)
@weapon
def kams_stick(w):  # Kam's Walking Stick: a brown crook curled tight, a blue gleam in the curl
    bough(w, [(0.0, -0.95), (0.02, -0.4), (-0.02, 0.2), (0.02, 0.8), (-0.04, 1.08), (0.0, 1.3), (0.15, 1.38), (0.27, 1.28), (0.24, 1.14), (0.14, 1.13)], (0.024, 0.05), (0x7a5a2c, 'c')); w.ball((0.12, 0, 1.23), 0.05, 'g_ice', sides=8, top=C('g_blue'))
    w.horn([(-0.03, 0, 1.06), (-0.13, 0, 1.12), (-0.14, 0, 1.24), (-0.07, 0, 1.27)], 0.03, (0x7a5a2c, 'c'), 'tan'); w.band(0.9, 0.05, 0.07, 'brass'); w.wrap(-0.12, 0.2, 0.044, 'leather', turns=5); w.band(-0.93, 0.03, 0.08, 'brass')
@weapon
def morbid_dawn(w):  # Morbid Dawn: a pale blue blade stepped to its point, talons for a guard, a round moonstone
    w.blade([(0.16, .1), (0.4, .12), (0.44, .09), (0.9, .11), (0.94, .08), (1.4, .085), (1.9, 0)], 'ice', 'bright', core=(0x7a9ac8, 'm'), t=0.036, core_w=0.2)
    two(lambda s, f: (w.horn([(0.03 * s, 0, 0.06), (0.17 * s, 0, 0.02), (0.29 * s, 0, 0.12), (0.26 * s, 0, 0.3)], 0.045, 'blued', 'ice'), w.horn([(0.05 * s, 0, 0.03), (0.16 * s, 0, -0.08), (0.27 * s, 0, -0.07)], 0.03, 'blued', 'ice')))
    w.ball((0, 0, 0.1), (0.1, 0.07, 0.1), 'blued', sides=10); w.gem((0, -0.06, 0.1), 0.05, 'g_ice', 'steel'); long(w, 'navy', 'soot', 'blued')
@weapon
def necrotic_wand(w):  # Necrotic Wand: a jagged lump of green glass in three rings of brass
    rod(w, 'moss', 'soot', 'brass', 'brass', 0.36); w.band(0.28, 0.036, 0.05, 'brass'); w.band(0.4, 0.05, 0.06, 'brass'); two(lambda s, f: w.horn([(0.03 * s, 0, 0.38), (0.1 * s, 0, 0.44), (0.12 * s, 0, 0.55)], 0.022, 'brass', 'palegold'))
    w.crystal((0, 0, 0.4), (0.1, 0, 1), 0.4, 0.085, 'g_green', (0xc8ffb0, 'g'), sides=5); w.crystal((0.02, 0.02, 0.42), (0.7, 0.2, 1), 0.24, 0.04, 'g_green', 'g_fel'); w.crystal((-0.02, -0.02, 0.42), (-0.6, -0.2, 1), 0.27, 0.042, 'g_green', 'g_fel')

# ── Gnomeregan ────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def left_arm(w):  # Thermaplugg's Left Arm: a piston for a haft, a riveted drum, a broad violet-steel fan
    axe_haft(w, 'steel', 0.6, metal='brass', a='leatherdark', r=0.05); w.haft(0.55, 1.0, 0.034, 'bright'); w.band(0.58, 0.066, 0.1, 'brass'); w.band(0.96, 0.06, 0.08, 'brass')
    w.tube([(0, 0, 0.98), (0, 0, 1.36)], 0.1, 'grey', sides=10); w.band(1.0, 0.1, 0.05, 'brass', sides=10); w.band(1.34, 0.1, 0.05, 'brass', sides=10); w.ball((0, 0, 1.38), 0.07, 'g_blue', sides=8)
    P(w, [(0.08, 1.06, 1), (0.3, 0.98), (0.5, 0.78, 1), (0.6, 0.98), (0.6, 1.3), (0.5, 1.6, 1), (0.3, 1.36), (0.08, 1.28, 1)], t=0.036, inset=0.07, col='violetsteel', edge='ice', cut=lambda x, z: x > 0.42)
    w.box((-0.15, 0, 1.17), (0.06, 0.045, 0.08), 'steel', 'bright', bev=0.4); [w.spike((-0.2, 0, z), (-1, 0, 0), 0.12, 0.034, 'steel', 'bright') for z in (1.1, 1.24)]; w.tube([(0.05, -0.05, 0.5), (0.13, -0.06, 0.74), (0.09, -0.07, 1.02)], 0.018, 'copper', sides=6)
@weapon
def central_core(w):  # Thermaplugg's Central Core: steel plates and copper vents round a lens
    on = face(w, arc(0, 0, 0.45, 0, 345, 23), 'blued', 'dark', rim_w=0.1, depth=0.08, rim_edge='ice'); plates(w, on, 0.21, 0.39, 8, ['white', 'copper', 'grey', 'steel'])
    w.band(0, 0.17, 0.07, 'steel', sides=16, axis='y', y=-0.09, fat=1.12); w.ball((0, -0.09, 0), (0.15, 0.07, 0.15), 'g_blue', sides=12, rings=6, top=C('g_white')); studs(w, [(0.4 * math.cos(k * math.pi / 4 + 0.4), 0.4 * math.sin(k * math.pi / 4 + 0.4)) for k in range(8)], 'brass')
@weapon
def hydrocane(w):  # Hydrocane: a rod of blue ice, a storm of crystal and lightning at its head
    shaft(w, 'blued', 0.9, (-0.2, 0.32, 0.7, 0.88), 'steel', 'navy', 'soot', foot='steel'); w.plate([(-0.05, 0.86), (-0.2, 1.02), (-0.12, 1.04), (-0.24, 1.26), (-0.13, 1.24), (-0.16, 1.46), (-0.07, 1.42), (0.02, 1.84), (0.08, 1.46), (0.17, 1.52), (0.13, 1.28), (0.23, 1.3), (0.12, 1.06), (0.19, 1.04), (0.05, 0.86)], t=0.06, inset=0.05, col=(0x7a86e0, 'g'), edge='g_ice', inner='g_white', inner_w=0.016, eth=0.006)
    for x, y, L, r in ((0.2, -0.6, 0.4, .05), (-0.2, 0.6, 0.42, .05), (-0.3, -0.5, 0.28, .04), (0.3, 0.5, 0.28, .04)): w.crystal((0, 0, 0.9), (x, y, 1), L, r, 'g_blue', 'g_ice')
@weapon
def electro_leg(w):  # Electrocutioner Leg: a machine's shin, its steel cup for a hilt, a square rod of a blade
    w.blade([(0.24, .06), (0.9, .055), (1.0, .075), (1.32, 0)], 'steel', 'bright', core='grey', t=0.045, core_w=0.3); w.box((0, 0, 0.24), (0.075, 0.06, 0.05), 'brass', 'palegold', bev=0.3)
    w.tube([(0, 0, -0.02), (0, 0, 0.0), (0, 0, 0.1), (0, 0, 0.2), (0, 0, 0.25)], [0.15, 0.17, 0.15, 0.09, 0.06], [C('brass'), C('grey'), C('steel'), C('bright')], sides=12); [w.spike((0.06 * s, 0, 0.42 + 0.2 * k), (s, 0, 0.6), 0.09, 0.018, 'g_blue', 'g_white', sides=4) for k in range(3) for s in (1, -1)]
    held(w, 'copper', 'rust', 'brass')
@weapon
def crowd_pummeler(w):  # Manual Crowd Pummeler: one casting of pale steel, all corners, on a grey pole
    axe_haft(w, 'grey', 0.98, a='leatherdark', metal='steel', r=0.045); w.band(0.92, 0.07, 0.12, 'steel'); S = 'white'
    w.box((0, 0, 1.18), (0.15, 0.13, 0.16), S, 'bright', bev=0.4); around(4, lambda c, s, k: w.tube([(c * 0.1, s * 0.1, 1.16), (c * 0.22, s * 0.2, 1.14 + 0.02 * k), (c * 0.33, s * 0.3, 1.02)], [0.13, 0.1, 0.0], [C(S), C('bright')], sides=4), 0.0)
    around(4, lambda c, s, k: w.spike((c * 0.09, s * 0.08, 1.26), (c, s, 1.1), 0.26, 0.085, S, 'bright', sides=4), 0.78); w.spike((0, 0, 1.3), (0, 0, 1), 0.2, 0.09, S, 'bright', sides=4)

# ── Razorfen Kraul ────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def nightstalker_bow(w):  # Nightstalker Bow: rust-red fur bound over bare wood, claws at the tips
    p = limb(0.86, 0.33, 0.1); bow(w, p, [0.04, 0.042, 0.044, 0.046, 0.05, 0.05, 0.044, 0.034, 0.018], 'wooddark', squash=0.85, string='moss')
    for s in (1, -1):
        for i in (4, 5, 6): [w.feather((p[i][0] * s, p[i][1], 0), (0.25 * s, d, q), 0.13, 0.034, 'fur', 'orange') for d, q in ((-1, 0.1), (0.7, 0.5), (-0.2, 1), (0.1, -1))]
        for i in (3, 6): w.band(0, 0.054, 0.05, 'orange', at=(p[i][0] * s, 0), y=p[i][1], axis='x')
        x, y, _ = p[-1]; w.horn([(x * s, y, 0), ((x + 0.07) * s, y - 0.01, 0), ((x + 0.1) * s, y - 0.1, 0)], 0.022, 'boneold', 'bone')
    grip(w, 0.05, 'boneold', 'bonedark')
def boar_wheel(w, rim, edge, wood, stone, metal):
    """A round of planks and stone slabs in a heavy hoop, a graven face on its boss (Heart of Agamaggan, Olaf's shield)."""
    on = face(w, arc(0, 0, 0.46, 0, 345, 23), rim, 'soot', rim_w=0.13, depth=0.08, rim_edge=edge); plates(w, on, 0.2, 0.385, 8, [wood, stone, C(wood) * 0.8, C(stone) * 1.12], edge='cloth', gap=6)
    w.ball((0, -0.09, 0), (0.18, 0.07, 0.19), metal, sides=12, rings=6); w.band(0, 0.18, 0.04, edge, sides=14, axis='y', y=-0.09, fat=1.1); return on
@weapon
def heart_agamaggan(w):  # Heart of Agamaggan: planks and pale stone, a boar's tusked mask in the middle
    boar_wheel(w, 'boneold', 'bone', (0x9a5a30, 'c'), 'palestone', 'oldgold'); w.box((0, -0.17, -0.03), (0.055, 0.04, 0.04), 'bronze', 'gold', bev=0.5); w.box((0, -0.165, 0.09), (0.1, 0.025, 0.025), 'bronze', 'gold', bev=0.6)
    two(lambda s, f: (w.horn([(0.06 * s, -0.16, -0.08), (0.14 * s, -0.21, -0.06), (0.15 * s, -0.2, 0.08)], 0.026, 'bone', 'cloth'), w.ball((0.055 * s, -0.17, 0.045), 0.02, 'g_fire', sides=6, rings=4))); around(6, lambda c, s, k: w.spike((0.44 * c, -0.03, 0.44 * s), (c, -0.35, s), 0.16, 0.028, 'boneold', 'cloth'), 0.52)
@weapon
def swinetusk_shank(w):  # Swinetusk Shank: a boar's tusk, red at the root
    n = 9; pts = [(0.0 + 0.2 * (i / n) ** 2.2, 0, 0.02 + 0.7 * i / n - 0.03 * (i / n) ** 3) for i in range(n + 1)]
    w.tube(pts, [0.062 * (1 - (i / n) ** 1.8) + 0.001 for i in range(n + 1)], [mix((0xb03a2c, 'c'), 'cloth', min(1, i / 3)) for i in range(n + 1)], sides=8, squash=0.7, blend=True); w.wrap(-0.02, 0.09, 0.062, 'leather', 'leatherdark', turns=2); shank(w, 'leatherdark', 'soot', 'boneold')
@weapon
def prophet_spine(w):  # Death Prophet Spine: a pole knobbed like a backbone, a ram's curl, black arrowheads hung from it
    w.haft(-0.9, 0.9, 0.03, 'boneold'); [w.ball((0, 0, z), (0.05, 0.05, 0.034), 'bone', sides=7, rings=4) for z in (-0.6, -0.45, -0.3, 0.36, 0.5, 0.64, 0.78)]; w.wrap(-0.14, 0.24, 0.04, 'red', 'crimson', turns=6)
    bough(w, [(0, 0.86), (-0.08, 1.04), (-0.04, 1.24), (0.12, 1.34), (0.27, 1.24), (0.26, 1.08), (0.14, 1.03), (0.08, 1.12), (0.13, 1.19)], (0.045, 0.026), (0xb0935a, 'c')); w.wrap(0.82, 0.94, 0.05, 'crimson', 'red', turns=3)
    for x, z in ((0.27, 1.06), (0.17, 1.0)): w.tube([(x, 0, z), (x, 0, z - 0.12)], 0.008, 'red', sides=4); w.plate(move([(0, -0.16), (0.055, -0.03), (0, 0.0), (-0.055, -0.03)], x, z - 0.12), t=0.02, inset=0.02, col='dark', edge='steel')

# ── The Scarlet Monastery's library and armoury ───────────────────────────────────────────────────────────────────────
@weapon
def hypnotic_blade(w):  # Hypnotic Blade: a thin bronze sickle, a spiral of fire turning at its hilt
    P(w, [(-0.045, 0.16, 1), (-0.03, 0.4), (0.06, 0.66), (0.28, 0.9, 1), (0.15, 0.62), (0.08, 0.38), (0.05, 0.16, 1)], 4, t=0.026, inset=0.032, col='copper', edge='palegold')
    w.band(0.08, 0.085, 0.05, 'bronze', sides=12, axis='y'); w.ball((0, 0, 0.08), (0.08, 0.036, 0.08), 'g_fire', sides=10); [w.tube([(r * math.cos(a), y, 0.08 + r * math.sin(a)) for a, r in [(k * 0.9, 0.006 + 0.0075 * k) for k in range(9)]], 0.008, 'g_yellow', sides=4) for y in (-0.036, 0.036)]
    w.horn([(-0.08, 0, 0.1), (-0.17, 0, 0.16), (-0.2, 0, 0.3)], 0.024, 'copper', 'palegold'); shank(w, 'violet', 'soot', 'copper')
@weapon
def ravager(w):  # Ravage: Herod's: a slab of black steel wide as a door, red fire cut through it, hooked at both ends
    axe_haft(w, 'redmetal', 0.8, low=-0.7, a='leatherdark', b='soot', metal='dark', r=0.046); [w.band(z, 0.055, 0.08, 'dark') for z in (0.5, 0.78)]
    o = [(0.06, 0.72), (0.2, 0.64), (0.44, 0.5), (0.4, 0.78), (0.33, 1.0), (0.33, 1.5), (0.5, 1.86), (0.12, 1.78), (-0.08, 1.86), (-0.42, 1.92), (-0.25, 1.6), (-0.2, 1.1), (-0.32, 0.86), (-0.22, 0.8), (-0.06, 0.74)]
    w.plate(o, t=0.04, inset=0.075, col='black', edge='bright'); fl = [(0.0, 0.86), (0.08, 0.96), (0.05, 1.08), (0.16, 1.14), (0.08, 1.24), (0.17, 1.42), (0.06, 1.42), (0.08, 1.64), (-0.03, 1.44), (-0.08, 1.52), (-0.07, 1.3), (-0.11, 1.16), (-0.02, 1.08), (-0.06, 0.96)]
    for y in (-0.041, 0.041): w.plate(fl, t=0.012, inset=0.014, col='g_red', edge='red', y=y)

# ── Razorfen Downs, Uldaman, Zul'Farrak ───────────────────────────────────────────────────────────────────────────────
@weapon
def coldrage_dagger(w):  # Coldrage Dagger: a white blade with a blue heart, broad wings of gold at the hilt
    w.blade([(0.12, .045), (0.18, .075), (0.34, .055), (0.56, .05), (0.8, 0)], 'ice', 'white', core='g_ice', t=0.026, core_w=0.16)
    two(lambda s, f: w.plate(f([(0, 0.03), (0.08, 0.02), (0.18, 0.1), (0.15, 0.16), (0.2, 0.24), (0.09, 0.15), (0, 0.14)]), t=0.034, inset=0.018, col='gold', edge='palegold')); w.gem((0, -0.034, 0.08), 0.03, 'g_blue', 'palegold'); shank(w, 'navy', 'soot', 'gold')
def step_blade(w, col, dark, edge, guard, g_edge, gem=None):
    """The trolls' and quilboars' great stepped blades: a square block for a guard (inv_sword_45's shape)."""
    P(w, [(-0.08, 0.14, 1), (-0.1, 0.5, 1), (-0.15, 0.56, 1), (-0.15, 0.95), (-0.11, 1.02, 1), (-0.11, 1.3, 1), (-0.02, 1.46), (0.24, 1.6, 1), (0.19, 1.3), (0.16, 1.04, 1), (0.22, 0.98, 1), (0.2, 0.6, 1), (0.13, 0.54, 1), (0.1, 0.14, 1)], 1, t=0.038, inset=0.045, col=col, edge=edge, inner=dark, inner_w=0.018)
    w.box((0, 0, 0.09), (0.13, 0.08, 0.09), guard, g_edge, bev=0.2); w.box((0, -0.075, 0.09), (0.05, 0.02, 0.04), 'soot' if not gem else gem, g_edge, bev=0.3); w.box((0, 0, -0.02), (0.075, 0.06, 0.03), guard, g_edge)
@weapon
def xcaliboar(w):  # X'caliboar: a boar-chief's stepped bronze slab, tusks bolted to its block
    step_blade(w, 'brass', 'oldgold', 'palegold', SCALE, 'palegold'); two(lambda s, f: w.horn([(0.1 * s, 0, 0.06), (0.24 * s, 0, 0.02), (0.33 * s, 0, 0.12), (0.3 * s, 0, 0.28)], 0.05, 'bone', 'cloth')); w.wrap(-0.44, -0.04, 0.04, 'leather', 'leatherdark', turns=7); w.box((0, 0, -0.49), (0.06, 0.055, 0.055), SCALE, 'palegold', bev=0.4)
@weapon
def plaguerot_sprig(w):  # Plaguerot Sprig: a twig run through an eye, still wet
    bough(w, [(0.03, -0.22), (0.0, -0.05), (0.02, 0.15), (-0.01, 0.34), (0.0, 0.5), (0.05, 0.86)], (0.032, 0.008), 'bark'); w.ball((0.01, 0, 0.58), 0.12, 'cloud', sides=12, rings=8); w.ball((0.01, -0.082, 0.59), (0.06, 0.05, 0.06), 'g_blue', sides=10, rings=5); w.ball((0.01, -0.125, 0.59), (0.026, 0.018, 0.03), 'soot', sides=8, rings=4)
    for a in range(5): c, s = math.cos(a * 1.3 + 2.9), -0.4 + 0.2 * a; w.tube([(0.01 + 0.1 * c, 0.05 * (-1) ** a, 0.52), (0.01 + 0.07 * c, 0.03, 0.44), (0.01 + 0.06 * c, 0.02, 0.3 + 0.03 * a)], [0.014, 0.012, 0.006], 'red', sides=5)
    w.horn([(0.01, 0, 0.12), (0.08, 0, 0.18), (0.09, 0, 0.27)], 0.014, 'bark', 'moss', sides=5)
@weapon
def stoneslayer(w):  # Stoneslayer: a long flake of grey flint, chipped to an edge, set in stone
    o = [(-0.09, 0.14), (-0.12, 0.4), (-0.1, 0.62), (-0.14, 0.86), (-0.11, 1.1), (-0.13, 1.4), (-0.08, 1.66), (0.02, 1.92), (0.09, 1.74), (0.1, 1.5), (0.14, 1.26), (0.11, 1.0), (0.14, 0.72), (0.1, 0.5), (0.11, 0.3), (0.09, 0.14)]
    w.plate(o, t=0.046, inset=0.055, col='stonedark', edge='stonelight'); [w.plate(move([(-0.05, -0.1), (0.02, -0.07), (0.06, 0.04), (0, 0.11), (-0.04, 0.04)], x=0.015 * (-1) ** k, z=0.44 + 0.26 * k), t=0.012, inset=0.03, col='stone', edge='stonedark', y=y) for k in range(5) for y in (-0.045, 0.045)]
    w.box((0, 0, 0.1), (0.14, 0.085, 0.05), 'stonedark', 'stonelight', bev=0.4); w.box((0, 0, 0.0), (0.1, 0.075, 0.045), 'bark', 'stone', bev=0.4); long(w, 'leatherdark', 'soot', 'stonedark')
@weapon
def galgann_hammer(w):  # Galgann's Firehammer: a white steel block graven all over, a fire behind the graving
    w.haft(-0.3, 0.66, 0.036, 'wooddark'); w.box((0, 0, 0.8), (0.23, 0.13, 0.14), 'white', 'bright', bev=0.16); [w.box((x, 0, 0.8), (0.018, 0.138, 0.148), 'grey', 'steel') for x in (-0.13, 0.13)]
    for y in (-0.132, 0.132):
        for x in (-0.19, 0.0, 0.19): w.plate(move([(-0.03, -0.09), (0.03, -0.06), (0.0, -0.01), (0.03, 0.05), (-0.01, 0.09), (-0.03, 0.03), (-0.005, -0.02)], x, 0.8), t=0.01, inset=0.009, col='g_fire', edge='g_red', y=y)
    w.box((0, 0, 0.64), (0.07, 0.07, 0.04), 'blued', 'steel', bev=0.4); held(w, 'leather', 'leatherdark', 'steel')
@weapon
def baelog_bow(w):  # Baelog's Shortbow: a red-bronze bow, round gold bosses either side of the hand
    p = limb(0.72, 0.28, 0.14); bow(w, p, [0.046, 0.05, 0.05, 0.047, 0.043, 0.038, 0.031, 0.024, 0.016], [mix((0x9a4a24, 'c'), (0x6a2030, 'c'), k / 7) for k in range(8)], string='g_yellow')
    for s in (1, -1): [w.band(0, r, 0.026, 'gold', at=((0.12 + 0.03 * k) * s, 0), axis='x', sides=10, fat=1.2) for k, r in enumerate((0.085, 0.075, 0.06))]; w.band(0, 0.03, 0.05, 'gold', at=(p[7][0] * s, 0), y=p[7][1], axis='x')
    grip(w, 0.05, 'gold', 'oldgold')
@weapon
def olaf_shield(w):  # Olaf's All Purpose Shield: oak and iron slabs, a bearded dwarf cast on its boss
    boar_wheel(w, 'steel', 'bright', 'woodlight', 'grey', 'bronze'); studs(w, [(0.42 * math.cos(k * math.pi / 4), 0.42 * math.sin(k * math.pi / 4)) for k in range(8)], 'gold', 0.026)
    w.plate(both([(0, -0.15), (0.06, -0.1), (0.1, -0.02), (0.07, 0.02), (0, 0.0)]), t=0.03, inset=0.02, col='gold', edge='palegold', y=-0.15, back=False); w.box((0, -0.18, 0.035), (0.025, 0.03, 0.035), 'bronze', 'gold', bev=0.5); w.box((0, -0.16, 0.1), (0.1, 0.03, 0.035), 'gold', 'palegold', bev=0.5); two(lambda s, f: (w.ball((0.05 * s, -0.16, 0.05), 0.017, 'soot', sides=6, rings=4), w.horn([(0.09 * s, -0.14, 0.11), (0.17 * s, -0.17, 0.13), (0.18 * s, -0.15, 0.23)], 0.024, 'bone', 'cloth')))
def knob_cane(w, pole, dark, ball, top, metal, glow=None):
    """A crooked cane, its round knob bound on with crossed cords (inv_staff_10 and 11's shape)."""
    bough(w, [(-0.05, -0.95), (-0.01, -0.5), (0.02, 0.0), (0.0, 0.6), (0, 1.1)], (0.026, 0.042), pole); w.wrap(-0.12, 0.2, 0.042, dark, 'soot', turns=5); w.band(-0.92, 0.03, 0.08, metal); w.band(0.72, 0.045, 0.05, metal)
    w.ball((0, 0, 1.28), 0.115, ball, sides=12, rings=8, top=C(top)); w.band(1.17, 0.07, 0.06, metal, sides=10)
    around(4, lambda c, s, k: w.tube([(c * 0.05, s * 0.05, 0.84), (c * 0.04 - s * 0.055, s * 0.04 + c * 0.055, 1.0), (c * 0.085, s * 0.085, 1.18)], 0.016, metal, sides=5)); return w
@weapon
def stonekeeper_spire(w):  # Stone Keeper Spire: a white stone rod, a violet moon of a knob under crossed silver
    knob_cane(w, 'stonelight', 'navy', 'g_violet', 'g_ice', 'steel'); around(4, lambda c, s, k: w.crystal((c * 0.04, s * 0.04, 0.84), (c, s, 1.3), 0.16, 0.024, 'g_ice', 'g_white'), 0.8)
@weapon
def vexing_cane(w):  # Zum'rah's Vexing Cane: red wood bent twice, a pale ball bound on with hide, charms hanging
    knob_cane(w, (0x9a4e2c, 'c'), 'leather', (0xe8d8a8, 'c'), 'cloud', 'tan'); [w.feather((0.05 * s, 0, 0.98), (0.35 * s, -0.2, -1), 0.24, 0.032, 'red', 'orange') for s in (1, -1)]; w.skull((0, -0.075, 0.96), 0.05, 'bone', 'soot', jaw=False)
@weapon
def sangthraze(w):  # Sang'thraze the Deflector: Jang'thraze's twin: a carved stone-grey slab flaring to a notched end, a square block of gold
    o = [(-0.09, 0.16), (-0.11, 0.5), (-0.15, 0.56), (-0.14, 0.82), (-0.18, 1.12), (-0.1, 1.24), (-0.06, 1.16), (0.02, 1.28), (0.08, 1.16), (0.2, 1.3), (0.2, 1.02), (0.15, 0.84), (0.16, 0.58), (0.11, 0.52), (0.09, 0.16)]
    w.plate(o, t=0.036, inset=0.04, col=(0xa89880, 'm'), edge='white', inner=(0x6a5a48, 'm'), inner_w=0.012); w.box((0, 0, 0.09), (0.13, 0.085, 0.09), 'gold', 'palegold', bev=0.25); w.box((0, -0.08, 0.09), (0.045, 0.02, 0.035), 'soot', 'oldgold', bev=0.3); two(lambda s, f: w.spike((0.1 * s, 0, 0.12), (s, 0, 0.9), 0.12, 0.034, 'oldgold', 'palegold'))
    w.box((0, 0, 0.0), (0.075, 0.06, 0.03), 'brass'); w.wrap(-0.24, -0.02, 0.034, 'tan', 'leather', turns=5); w.box((0, 0, -0.28), (0.05, 0.045, 0.045), 'gold', 'palegold', bev=0.4)
@weapon
def gahzrilla_fang(w):  # Gahz'rilla Fang: a hydra's tooth, broad at the root, blood run down it
    P(w, [(-0.1, 0.06, 1), (-0.095, 0.26), (-0.05, 0.48), (0.04, 0.66), (0.17, 0.78, 1), (0.13, 0.5), (0.115, 0.26), (0.11, 0.06, 1)], 4, t=0.06, inset=0.045, col='cloth', edge='white', eth=0.01)
    [P(w, [(-0.085, 0.08, 1), (-0.07, 0.24), (-0.045, 0.3, 1), (-0.03, 0.2), (-0.005, 0.28), (0.02, 0.52, 1), (0.035, 0.28), (0.06, 0.2), (0.08, 0.34, 1), (0.095, 0.08, 1)], 2, t=0.014, inset=0.014, col='red', edge='crimson', y=y) for y in (-0.05, 0.05)]
    w.band(0.05, 0.1, 0.06, 'tealdark', sides=10); shank(w, 'teal', 'tealdark', 'boneold')

# ── Maraudon, the Sunken Temple ───────────────────────────────────────────────────────────────────────────────────────
@weapon
def theradras_scepter(w):  # Princess Theradras' Scepter: a block of dark stone crusted with spikes, bound on in violet
    axe_haft(w, 'stonedark', 0.98, a='violet', b='soot', metal='stonedark', r=0.046); w.box((-0.06, 0, 1.2), (0.22, 0.16, 0.17), 'stonedark', 'stonelight', bev=0.25); w.box((0.2, 0, 1.2), (0.08, 0.13, 0.14), 'grey', 'stonelight', bev=0.4)
    for x, y, z, d in ((0.26, 0, 1.2, (1, 0, 0)), (0.24, -0.08, 1.28, (0.8, -0.5, 0.6)), (0.24, 0.08, 1.12, (0.8, 0.5, -0.6)), (0.24, 0.07, 1.29, (0.7, 0.5, 0.8)), (0.24, -0.07, 1.1, (0.7, -0.5, -0.8)), (0.06, 0, 1.37, (0.3, 0, 1)), (-0.1, 0, 1.37, (-0.3, 0, 1))): w.spike((x, y, z), d, 0.17, 0.05, 'grey', 'bright', sides=4)
    w.wrap(0.8, 1.04, 0.07, 'violet', (0x34184e, 'c'), turns=4); w.crystal((-0.28, 0, 1.2), (-1, 0, 0.1), 0.14, 0.07, 'g_violet', 'g_pink')
@weapon
def eternal_darkness(w):  # Blade of Eternal Darkness: a sickle of green-gold, darkness down its middle
    P(w, [(-0.04, 0.08, 1), (-0.07, 0.3), (-0.02, 0.56), (0.12, 0.74), (0.32, 0.78, 1), (0.22, 0.62), (0.13, 0.44), (0.08, 0.26), (0.055, 0.08, 1)], 4, t=0.028, inset=0.036, col=(0x8a8a3a, 'm'), edge='palegold', inner='soot', inner_w=0.012)
    two(lambda s, f: w.horn([(0.02 * s, 0, 0.05), (0.1 * s, 0, 0.04), (0.14 * s, 0, 0.13 if s > 0 else -0.05)], 0.028, 'oldgold', 'palegold')); w.gem((0, -0.03, 0.06), 0.026, 'g_violet', 'gold'); shank(w, 'green', 'soot', 'oldgold')
@weapon
def focal_sword(w):  # Inventor's Focal Sword: a long white blade with light down it, a gold crescent guard, a blue lens
    w.blade([(0.16, .085), (0.3, .075), (1.1, .065), (1.44, 0)], 'white', 'bright', core='g_yellow', t=0.03, core_w=0.14)
    two(lambda s, f: P(w, f([(0, 0.02, 1), (0.1, 0.03), (0.22, -0.02), (0.29, -0.14, 1), (0.27, 0.04), (0.2, 0.13), (0.1, 0.17), (0.05, 0.27, 1), (0, 0.26, 1)]), t=0.04, inset=0.02, col='gold', edge='palegold')); w.gem((0, -0.042, 0.12), 0.036, 'g_blue', 'palegold'); held(w, 'orange', 'rust', 'gold')
@weapon
def gatorbite_axe(w):  # Gatorbite Axe: a hooked crescent with round bites out of its inner side, a steel drum ringed in gold
    axe_haft(w, 'wood', 1.3, metal='steel'); o = [(0.06, 1.16, 1), (0.2, 1.16, 1), (0.21, 1.27), (0.31, 1.28, 1), (0.29, 1.4), (0.36, 1.46, 1), (0.28, 1.6), (0.14, 1.68, 1), (0.38, 1.66), (0.56, 1.42), (0.62, 1.05), (0.54, 0.7), (0.36, 0.44), (0.12, 0.38, 1), (0.28, 0.52), (0.34, 0.66, 1), (0.27, 0.72), (0.31, 0.84, 1), (0.21, 0.85), (0.2, 0.95, 1), (0.06, 0.95, 1)]
    P(w, o, 2, t=0.036, inset=0.05, col='steel', edge='bright', cut=lambda x, z: x > 0.42 or z > 1.6 or z < 0.5, dull='grey'); w.tube([(0, 0, 0.88), (0, 0, 1.24)], 0.09, 'grey', sides=10); [w.band(z, 0.09, 0.05, 'gold', sides=10) for z in (0.88, 1.24)]; w.spike((-0.06, 0, 1.06), (-1, 0, 0), 0.2, 0.07, 'steel', 'bright'); w.ball((0, 0, 1.3), 0.06, 'gold', sides=8)
@weapon
def noxious_shooter(w):  # Noxious Shooter: a gold gun of a wand, spines of green poison-glass out of its mouth
    rod(w, (0x4a5a20, 'c'), 'soot', 'gold', 'oldgold', 0.32); w.tube([(0, 0, 0.3), (0, 0, 0.4), (0, 0, 0.5)], [0.03, 0.055, 0.075], ['oldgold', 'gold'], sides=8); w.band(0.5, 0.07, 0.05, 'palegold'); claws(w, 0.32, 3, 0.12, -0.12, 0.02, 'gold', 'palegold')
    w.crystal((0, 0, 0.48), (0, 0, 1), 0.36, 0.05, 'g_fel', 'g_yellow', sides=5); around(5, lambda c, s, k: w.crystal((c * 0.02, s * 0.02, 0.48), (c * 0.6, s * 0.6, 1), 0.2 + 0.03 * (k % 3), 0.026, 'g_green', 'g_fel'))
@weapon
def dragons_call(w):  # Dragon's Call: a straight sword of green dragon-steel, wings for a guard, emeralds in it
    w.blade([(0.14, .075), (0.28, .09), (1.16, .08), (1.46, 0)], (0x7aa890, 'm'), 'bright', core=(0x5a9c80, 'm'), t=0.034, core_w=0.3); runes(w, (0.44, 0.64, 0.84, 1.04), 'g_green', y=0.024)
    two(lambda s, f: w.plate(f([(0, 0.02), (0.08, 0.0), (0.12, -0.08), (0.17, 0.0), (0.26, -0.02), (0.24, 0.08), (0.32, 0.2), (0.2, 0.15), (0.1, 0.16), (0, 0.18)]), t=0.034, inset=0.02, col=(0x2e6a3c, 'm'), edge='palegold')); w.gem((0, -0.04, 0.09), 0.036, 'g_green', 'gold'); held(w, 'green', 'soot', 'gold')
@weapon
def spire_hakkar(w):  # Spire of Hakkar: a gold four-lobed sun with a blue stone, on a bone-white rod
    shaft(w, 'bone', 1.0, (-0.2, 0.32, 0.7, 0.96), 'gold', 'crimson', 'soot'); o = [(q * math.cos(math.radians(a)), 1.26 + q * math.sin(math.radians(a))) for k in range(4) for a, q in ((90 * k - 18, 0.27), (90 * k + 18, 0.27), (90 * k + 45, 0.13))]
    w.plate(o, t=0.06, inset=0.03, col='gold', edge='palegold', inner='oldgold', inner_w=0.022, eth=0.03); w.gem((0, -0.055, 1.26), 0.068, 'g_blue', 'palegold'); w.spike((0, 0, 1.5), (0, 0, 1), 0.14, 0.05, 'gold', 'palegold', sides=4); two(lambda s, f: w.feather((0.05 * s, 0, 1.0), (0.4 * s, -0.2, -1), 0.28, 0.034, 'red', 'crimson'))
@weapon
def dire_nail(w):  # Dire Nail: one dark claw bound in blue cloth
    P(w, [(-0.085, 0.06, 1), (-0.09, 0.26), (-0.03, 0.48), (0.12, 0.64), (0.36, 0.68, 1), (0.22, 0.52), (0.12, 0.32), (0.085, 0.06, 1)], 4, t=0.055, inset=0.06, col='dark', edge='steel', eth=0.008); w.wrap(-0.01, 0.15, 0.084, (0x4a5490, 'c'), 'navy', turns=3); w.feather((0.05, 0, 0.02), (1, -0.2, -0.9), 0.16, 0.035, (0x4a5490, 'c'), 'navy'); shank(w, 'navy', 'soot', 'dark')
# ── Blackrock Depths ──────────────────────────────────────────────────────────────────────────────────────────────────
def saw_glaive(w, col, edge, metal, m_edge, a, b, cuts=None, top=2.2):
    """A long broad blade cleft at its end, on a chased metal sleeve (inv_weapon_halberd_04's shape)."""
    w.haft(-0.9, 0.95, 0.036, 'wooddark'); w.wrap(-0.3, 0.3, 0.041, a, b, turns=8); w.tube([(0, 0, 0.72), (0, 0, 0.86), (0, 0, 1.0), (0, 0, 1.16)], [0.05, 0.075, 0.07, 0.1], [metal, m_edge, metal], sides=8); w.band(0.72, 0.055, 0.06, m_edge); w.pommel(-0.93, 0.06, metal)
    k = (top - 1.1); q = lambda pts: [(x, 1.1 + z * k, *r) for x, z, *r in pts]
    P(w, q([(-0.08, 0.0, 1), (-0.09, 0.35), (-0.12, 0.7), (-0.17, 0.96, 1), (0.0, 0.88), (0.06, 0.82, 1), (0.14, 0.92), (0.36, 1.0, 1), (0.28, 0.7), (0.17, 0.4), (0.12, 0.0, 1)]), 3, t=0.034, inset=0.045, col=col, edge=edge)
    P(w, [(-0.1, 1.08, 1), (-0.08, 1.24), (0.0, 1.42, 1), (0.05, 1.24), (0.13, 1.08, 1)], t=0.05, inset=0.03, col=metal, edge=m_edge)
    if cuts: runes(w, [1.1 + k * u for u in (0.38, 0.52, 0.66, 0.8)], cuts, y=0.035, s=1.5, x=0.04)
@weapon
def smoldering_claw(w):  # Smoldering Claw: a cleft white blade on a sleeve of chased gold
    saw_glaive(w, 'steel', 'white', 'gold', 'palegold', 'leather', 'leatherdark')
@weapon
def dreadforge(w):  # Dreadforge Retaliator: a dark blue axe scrawled with cold blue script, a claw behind, grey wood
    w.haft(-0.6, 1.2, 0.045, (0x6a5a54, 'c')); [w.band(z, 0.052, 0.06, 'dark') for z in (0.66, 0.3)]; w.wrap(-0.42, -0.05, 0.05, 'red', 'crimson', turns=5); w.pommel(-0.64, 0.06, 'dark'); w.box((0, 0, 1.05), (0.085, 0.07, 0.2), 'dark', 'blued', bev=0.4)
    o = smooth([(0.06, 1.2, 1), (0.24, 1.32), (0.5, 1.46, 1), (0.56, 1.2), (0.6, 0.9), (0.56, 0.58, 1), (0.34, 0.76), (0.06, 0.9, 1)], 3, closed=True); w.plate(o, t=0.036, inset=0.055, col=(0x2e3a56, 'm'), edge='blued', cut=lambda x, z: x > 0.48)
    for y in (-0.036, 0.036):
        for q in ([(0.16, 1.0), (0.28, 1.1), (0.26, 1.24), (0.33, 1.12), (0.46, 1.2), (0.36, 1.06), (0.28, 1.02)], [(0.18, 0.94), (0.32, 0.98), (0.44, 0.86), (0.46, 0.72), (0.38, 0.86), (0.3, 0.9)], [(0.4, 1.0), (0.5, 1.08), (0.52, 0.94)]): w.plate(q, t=0.01, inset=0.01, col='g_blue', edge='g_teal', y=y)
    [w.horn([(-0.06, 0, z), (-0.2, 0, z + 0.02 * d), (-0.27, 0, z + 0.14 * d)], 0.034, 'dark', 'steel') for z, d in ((1.16, 1), (0.98, -1))]; w.spike((0, 0, 1.24), (0, 0, 1), 0.2, 0.05, 'dark', 'steel')
@weapon
def houndmaster_bow(w):  # Houndmaster's Bow: a red horn bow bent back on itself, blue steel in its notches, steel tips
    p = [(0.05, 0.0, 0), (0.16, -0.04, 0), (0.3, -0.06, 0), (0.42, 0.02, 0), (0.5, 0.13, 0), (0.6, 0.2, 0), (0.71, 0.22, 0), (0.8, 0.28, 0), (0.86, 0.38, 0)]; bow(w, p, [0.046, 0.05, 0.058, 0.056, 0.05, 0.044, 0.04, 0.032, 0.018], [mix((0x9a1c1a, 'c'), (0xd04a28, 'c'), (k % 2) * 0.7) for k in range(8)], string='tan')
    for s in (1, -1):
        for i in (3, 5, 7): w.horn([(p[i][0] * s, p[i][1] - 0.01, 0), ((p[i][0] + 0.06) * s, p[i][1] - 0.07, 0), ((p[i][0] + 0.13) * s, p[i][1] - 0.05, 0)], 0.032, (0xb02a20, 'c'), 'orange'); w.band(0, 0.058 - 0.003 * i, 0.03, 'blued', at=((p[i][0] - 0.05) * s, 0), y=(p[i][1] + p[i - 1][1]) / 2, axis='x')
        w.horn([(p[8][0] * s, p[8][1], 0), ((p[8][0] + 0.03) * s, p[8][1] + 0.07, 0), ((p[8][0] + 0.1) * s, p[8][1] + 0.08, 0)], 0.022, 'steel', 'bright')
    grip(w, 0.05, 'leatherdark', 'soot')
@weapon
def kindling_stave(w):  # Kindling Stave: a violet-grey pipe in heavy collars, alight inside
    w.haft(-0.85, 1.42, 0.036, (0x6a5a78, 'm')); [(w.band(z, 0.046, 0.12, (0x8a7a9a, 'm')), w.band(z + 0.07, 0.05, 0.03, 'ice'), w.band(z - 0.07, 0.05, 0.03, 'ice')) for z in (-0.72, 0.5, 0.92, 1.3)]; w.wrap(-0.2, 0.3, 0.042, 'violet', 'soot', turns=7)
    w.tube([(0, 0, 1.38), (0, 0, 1.44), (0, 0, 1.52)], [0.056, 0.066, 0.05], 'ice', sides=9); w.ball((0, 0, 1.52), (0.044, 0.044, 0.05), 'g_fire', sides=8, top=C('g_yellow')); [w.box((0.04 * c, 0.04 * s, 1.11), (0.014, 0.014, 0.07), 'g_red', 'g_fire') for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1))]
@weapon
def flarethorn(w):  # Flarethorn: a gold leaf of a dagger, barbed at the shoulders, a hot white core
    w.plate(both([(0, 0.04), (0.06, 0.08), (0.12, 0.2), (0.19, 0.2), (0.12, 0.34), (0.1, 0.48), (0.145, 0.5), (0.07, 0.64), (0, 0.9)]), t=0.034, inset=0.035, col='gold', edge='palegold', inner='g_white', inner_w=0.014); w.wrap(0.0, 0.1, 0.05, 'gold', 'oldgold', turns=2); shank(w, 'orange', 'rust', 'palegold')
def spearhead(w, z, L, wd, col, edge, metal, m_edge, barb=0.0): # a long leaf from a socket, spurs at its foot
    w.tube([(0, 0, z - 0.16), (0, 0, z)], [0.042, 0.052], metal, sides=8); w.band(z - 0.16, 0.044, 0.05, m_edge); w.blade([(z, wd * 0.5), (z + L * 0.14, wd), (z + L * 0.3, wd * 0.72), (z + L * 0.6, wd * 0.62), (z + L, 0)], col, edge, core=metal, t=0.034, core_w=0.2)
    if barb: two(lambda s, f: w.horn([(0.03 * s, 0, z - 0.02), (barb * s, 0, z + 0.03), (barb * 1.1 * s, 0, z + 0.17)], 0.026, metal, m_edge))
@weapon
def chillpike(w):  # Chillpike: a grey shaft, a long narrow leaf of cold white steel edged in gold
    w.haft(-1.0, 1.5, 0.032, 'grey'); [w.band(z, 0.038, 0.05, 'ice') for z in (-0.9, -0.3, 0.3, 0.8, 1.2)]; w.wrap(-0.24, 0.24, 0.037, 'navy', 'soot', turns=7); spearhead(w, 1.56, 0.78, 0.085, 'ice', 'white', 'steel', 'gold', 0.1); w.spike((0, 0, -1.0), (0, 0, -1), 0.16, 0.036, 'steel', 'bright')

# ── Blackrock Spire's lower half ──────────────────────────────────────────────────────────────────────────────────────
@weapon
def bashguuder(w):  # Bashguuder: an ogre's mace: a square of pale steel, a spike from every face
    w.tube([(0, 0, -0.28), (0, 0, 0.2), (0, 0, 0.7)], [0.03, 0.036, 0.055], [[C((0x6a4a44, 'c')) * k for k in (1.1, 0.8, 1.2, 0.85)]] * 2, sides=8); held(w, 'leather', 'leatherdark', 'grey', r=0.038); w.band(0.62, 0.06, 0.07, 'steel'); H = 0.84
    w.box((0, 0, H), (0.15, 0.13, 0.14), 'ice', 'white', bev=0.35)
    for d in ((1, 0, 0), (-1, 0, 0), (0, -1, 0), (0, 1, 0), (0, 0, 1)): w.spike((d[0] * 0.13, d[1] * 0.11, H + d[2] * 0.12), d, 0.16, 0.085, 'steel', 'white', sides=4)
    for x in (1, -1):
        for z in (1, -1): w.spike((x * 0.11, -0.05, H + z * 0.1), (x, -0.5, z), 0.13, 0.05, 'steel', 'white', sides=4)
@weapon
def trindlehaven(w):  # Trindlehaven Staff: red and grey stone blocks laid spiral, four steel fins at the head
    w.haft(-0.85, 1.1, 0.03, 'stonedark')
    for i in range(34):
        a = i * 1.1; w.box((0.03 * math.cos(a), 0.03 * math.sin(a), -0.8 + i * 0.056), (0.038, 0.034, 0.03), 'red' if i % 2 else 'stone', 'stonelight' if i % 2 == 0 else None, bev=0.4, rot=(0, 0, a))
    w.tube([(0, 0, 1.05), (0, 0, 1.2), (0, 0, 1.4)], [0.045, 0.1, 0.085], ['stone', 'grey'], sides=6); w.ball((0, 0, 1.44), 0.075, 'g_red', sides=8); around(4, lambda c, s, k: w.spike((c * 0.08, s * 0.08, 1.3), (c, s, 0.9), 0.24, 0.055, 'steel', 'bright', sides=4)); around(4, lambda c, s, k: w.spike((c * 0.07, s * 0.07, 1.18), (c, s, -0.5), 0.13, 0.04, 'steel', 'bright', sides=4), 0.78)
def machete(w, col, edge, a, b, metal, L=1.25, inlay=None):
    """A great chopper's blade, narrow at the hilt and broad at its square end (inv_sword_48's shape)."""
    P(w, [(-0.055, 0.1, 1), (-0.1, 0.4 * L), (-0.17, 0.72 * L), (-0.22, 0.98 * L, 1), (-0.02, 0.97 * L), (0.14, 1.04 * L, 1), (0.19, 0.78 * L), (0.16, 0.48 * L), (0.16, 0.3 * L), (0.09, 0.2 * L, 1), (0.05, 0.1, 1)], 3, t=0.03, inset=0.05, col=col, edge=edge)
    if inlay: [P(w, [(-0.03, 0.3 * L, 1), (-0.06, 0.45 * L), (0.04, 0.52 * L), (-0.05, 0.62 * L), (0.03, 0.74 * L), (-0.08, 0.86 * L, 1), (0.08, 0.78 * L), (0.0, 0.64 * L), (0.09, 0.52 * L), (0.0, 0.43 * L)], 2, t=0.01, inset=0.01, col=inlay, edge=inlay, y=y) for y in (-0.028, 0.028)]
    w.box((0, 0, 0.08), (0.06, 0.04, 0.045), metal, 'bright', bev=0.3); held(w, a, b, metal)
@weapon
def relentless_scythe(w):  # Relentless Scythe: a broad steel chopper, a red grip
    machete(w, 'steel', 'white', 'red', 'violet', 'steel')

# ── Dire Maul ─────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def fiendish_machete(w):  # Fiendish Machete: a long cream-edged chopper, vines inlaid in green steel
    machete(w, (0x5a6a5c, 'm'), (0xeee6c0, 'm'), 'leather', 'leatherdark', 'oldgold', L=1.4, inlay=(0xb8b488, 'm'))
@weapon
def satyrs_bow(w):  # Satyr's Bow: a golden bow like a pair of horns, ridged and curling at the ends
    p = limb(0.84, 0.32, 0.2); bow(w, p, [0.04, 0.052, 0.058, 0.056, 0.05, 0.042, 0.034, 0.026, 0.02], [mix((0xb8902c, 'c'), (0x7a5414, 'c'), k % 2) for k in range(8)], squash=0.9)
    for s in (1, -1): x, y, _ = p[-1]; w.horn([(x * s, y, 0), ((x + 0.08) * s, y + 0.02, 0), ((x + 0.12) * s, y - 0.06, 0), ((x + 0.07) * s, y - 0.12, 0)], 0.024, (0xb8902c, 'c'), 'palegold'); w.band(0, 0.055, 0.08, 'orange', at=(p[2][0] * s, 0), y=p[2][1], axis='x')
    grip(w, 0.05, 'fur', 'leatherdark')
def cluster_wand(w, a, metal, m_edge, g1, g2, deep=None):
    """The icon's shard-and-prongs wand in its colours (inv_wand_07 and its kin)."""
    rod(w, a, 'soot', metal, metal, 0.34); w.tube([(0, 0, 0.32), (0, 0, 0.42), (0, 0, 0.48)], [0.032, 0.056, 0.05], [metal, m_edge], sides=7); claws(w, 0.42, 4, 0.13, 0.2, 0.022, metal, m_edge, turn=0.8)
    w.crystal((0, 0, 0.44), (0.05, 0, 1), 0.36, 0.066, g1, g2, sides=5); [w.crystal((0, 0, 0.46), (x, y, 1), L, r, deep or g1, g2) for x, y, L, r in ((0.55, 0.2, 0.24, .036), (-0.5, -0.25, 0.27, .038), (0.1, -0.6, 0.2, .034))]
@weapon
def lethtendris_wand(w):  # Lethtendris's Wand: pink-red shards in green-gold prongs
    cluster_wand(w, 'moss', 'oldgold', 'palegold', 'g_red', 'g_pink', 'g_pink')
@weapon
def stoneshatter(w):  # Stoneshatter: a crossbow of old bone, gold at the joints
    pts = xbow(w, 'bonedark', 'boneold', 'bone'); [w.ball((s * x, y, z), 0.045, 'boneold', sides=7, top=C('cloth')) for s in (1, -1) for x, y, z in (pts[2], pts[4])]
@weapon
def stoneflower(w):  # Stoneflower Staff: a crooked red-brown bough, its end opened like a bud round a stone
    bough(w, [(0.04, -0.95), (-0.03, -0.55), (0.04, -0.1), (-0.03, 0.35), (0.04, 0.72), (0.0, 1.05), (0.03, 1.2)], (0.02, 0.06), (0xa06444, 'c')); w.wrap(-0.12, 0.2, 0.046, 'leather', turns=5); around(5, lambda c, s, k: w.tube([(0.03 + c * 0.03, s * 0.03, 1.14), (0.03 + c * 0.12, s * 0.12, 1.26), (0.03 + c * 0.1, s * 0.1, 1.4), (0.03 + c * 0.04, s * 0.04, 1.46)], [0.035, 0.045, 0.03, 0], (0xa06444, 'c'), sides=5)); w.ball((0.03, 0, 1.3), 0.075, 'g_blue', sides=8)
    [w.tube([(0.02, -0.05, 1.12), (0.04, -0.07, 1.0), (0.0, -0.05, 0.9)], 0.012, 'gold', sides=4)]
@weapon
def petrified_bark(w):  # Petrified Bark Shield: slabs of bark turned to stone, pieced together, moss between
    o = [(-0.12, 0.5), (-0.36, 0.36), (-0.42, 0.04), (-0.34, -0.3), (-0.08, -0.5), (0.2, -0.44), (0.4, -0.18), (0.38, 0.2), (0.2, 0.46)]; on = face(w, o, 'moss', 'moss', rim_w=0.05, depth=0.12, rim_edge='bone', back='bark'); T = (0xa07a4e, 'c')
    for i, q in enumerate(([(-0.1, 0.44), (-0.31, 0.32), (-0.16, 0.08), (0.02, 0.18)], [(-0.07, 0.45), (0.05, 0.2), (0.24, 0.16), (0.17, 0.42)], [(-0.33, 0.27), (-0.37, 0.03), (-0.31, -0.24), (-0.13, -0.1), (-0.18, 0.05)], [(0.27, 0.15), (0.12, -0.02), (0.2, -0.2), (0.35, -0.15), (0.34, 0.14)], [(-0.12, 0.05), (0.03, 0.15), (0.22, 0.12), (0.08, -0.03), (0.15, -0.2), (-0.09, -0.12)], [(-0.29, -0.28), (-0.1, -0.15), (0.0, -0.18), (-0.05, -0.44)], [(0.03, -0.2), (0.18, -0.23), (0.33, -0.19), (0.17, -0.39), (-0.01, -0.44)])): lay(w, q, on, C(T) * (0.82 + 0.09 * (i * 3 % 4)), SCALE, t=0.05, inset=0.032)
@weapon
def new_moon(w):  # Blade of the New Moon: a slim silver blade in waves, a black moon of a guard
    w.blade([(0.1, .05), (0.2, .045), (0.6, .035), (0.86, 0)], 'white', 'bright', core='steel', t=0.026, core_w=0.16, bend=lambda z: 0.03 * math.sin((z - 0.1) * 14))
    two(lambda s, f: P(w, f([(0, 0.02, 1), (0.08, 0.02), (0.17, 0.12), (0.17, 0.26, 1), (0.12, 0.16), (0.05, 0.1), (0, 0.12, 1)]), t=0.034, inset=0.018, col=(0x50584e, 'm'), edge='steel')); two(lambda s, f: w.spike((0.08 * s, 0, 0.05), (0.8 * s, 0, -0.9), 0.1, 0.02, (0x50584e, 'm'), 'steel')); shank(w, 'soot', 'dark', 'steel')
@weapon
def barbarous_blade(w):  # Barbarous Blade: an ogre's red-orange hook of a sword, toothed in its bend, a clawed guard
    P(w, [(-0.08, 0.12, 1), (-0.13, 0.5), (-0.1, 0.9), (0.02, 1.3), (0.26, 1.62), (0.54, 1.76, 1), (0.42, 1.5), (0.36, 1.24, 1), (0.26, 1.2, 1), (0.28, 1.02, 1), (0.17, 0.94), (0.2, 0.74, 1), (0.12, 0.62), (0.1, 0.12, 1)], 3, t=0.04, inset=0.05, col=(0xa83a1c, 'm'), edge=(0xffb050, 'm'), inner='emberred', inner_w=0.014, cut=lambda x, z: z > 1.4 or x < -0.05)
    two(lambda s, f: (w.horn([(0.04 * s, 0, 0.08), (0.19 * s, 0, 0.04), (0.28 * s, 0, 0.14), (0.24 * s, 0, 0.27)], 0.05, (0xa83a1c, 'm'), (0xffb050, 'm')), w.horn([(0.05 * s, 0, 0.05), (0.14 * s, 0, -0.06), (0.24 * s, 0, -0.06)], 0.034, (0xa83a1c, 'm'), (0xffb050, 'm')))); w.ball((0, 0, 0.08), 0.085, 'emberred', sides=8); long(w, 'leatherdark', 'soot', 'copper')
@weapon
def mana_wand(w):  # Mana Channeling Wand: blue shards in gold prongs, a violet grip
    cluster_wand(w, 'violet', 'gold', 'palegold', 'g_blue', 'g_ice', (0x6a70ff, 'g'))
@weapon
def monstrous_glaive(w):  # Monstrous Glaive: a plain steel pole, one long blade swept back, a flanged collar
    w.haft(-1.0, 1.32, 0.033, (0x8a7a5c, 'm')); [w.band(z, 0.04, 0.05, 'steel') for z in (-0.9, -0.3, 0.32, 0.9)]; w.wrap(-0.26, 0.28, 0.039, 'navy', 'soot', turns=8); two(lambda s, f: w.spike((0.03 * s, 0, 1.36), (s, 0, 0.35), 0.14, 0.04, 'steel', 'bright')); w.ball((0, 0, 1.36), 0.065, 'steel', sides=8)
    P(w, [(-0.05, 1.4, 1), (-0.07, 1.7), (-0.02, 2.0), (0.2, 2.36, 1), (0.17, 2.0), (0.15, 1.72), (0.1, 1.52), (0.05, 1.4, 1)], 4, t=0.03, inset=0.035, col='steel', edge='white'); w.ball((0, 0, -1.02), 0.05, 'steel', sides=7); w.spike((0, 0, -1.04), (0, 0, -1), 0.12, 0.035, 'steel', 'bright')
def skull_axe(w, blade, edge, bone, eye, glow, haft='wood', wrap_='cloth', shard=False, reach=0.46):
    """Two crescents either side of a skull that holds a stone in its teeth (inv_axe_12 and 06's shape)."""
    w.haft(-0.6, 1.16, 0.042, haft); w.wrap(-0.42, -0.02, 0.047, 'leather', 'leatherdark', turns=6); w.wrap(0.5, 0.68, 0.052, wrap_, 'tan', turns=3); w.pommel(-0.64, 0.058, 'grey')
    for s in (1, -1): crescent(w, 0.05, 1.06, 0.4 if s > 0 else 0.34, blade, edge, reach=reach if s > 0 else reach * 0.84, s=s, neck=0.12, inset=0.05)
    w.skull((0, -0.02, 1.28), 0.13, bone, eye); w.skull((0, 0.03, 1.28), 0.115, bone, eye, rot=math.pi); w.ball((0, -0.045, 1.06), (0.062, 0.045, 0.07), glow, sides=8); w.ball((0, 0.045, 1.06), (0.062, 0.045, 0.07), glow, sides=8)
@weapon
def treants_bane(w):  # Treant's Bane: a skull with a yellow stone in its jaws between two red blades
    skull_axe(w, (0x9a2a20, 'm'), 'bright', 'bone', 'soot', 'g_yellow')

# ── Blackrock Spire's upper half ──────────────────────────────────────────────────────────────────────────────────────
@weapon
def tribal_guardian(w):  # Dal'Rend's Tribal Guardian: a broad straight blade, gold down it, a round steel hilt-cup, a nailed wooden grip
    w.blade([(0.16, .115), (0.9, .115), (1.1, .1), (1.34, 0)], 'steel', 'bright', core='palegold', t=0.036, core_w=0.12)
    w.tube([(0, 0, -0.01), (0, 0, 0.03), (0, 0, 0.12), (0, 0, 0.2)], [0.06, 0.1, 0.12, 0.085], ['blued', 'ice', 'steel'], sides=10, squash=0.7); two(lambda s, f: w.spike((0.09 * s, 0, 0.11), (s, 0, 0.4), 0.1, 0.035, 'steel', 'bright')); w.box((0, 0, -0.14), (0.042, 0.034, 0.13), 'leather', 'tan', bev=0.3); studs(w, [(0, z) for z in (-0.06, -0.14, -0.22)], 'bright', 0.013, -0.034); w.band(-0.28, 0.042, 0.05, 'steel')
@weapon
def felstriker(w):  # Felstriker: Illidari bronze: a blade in long waves, horned wings at its hilt, a winged pommel
    P(w, [(-0.045, 0.1, 1), (-0.075, 0.24), (-0.03, 0.4), (-0.05, 0.56), (0.0, 0.72), (0.12, 0.95, 1), (0.08, 0.72), (0.05, 0.58), (0.075, 0.42), (0.035, 0.26), (0.055, 0.1, 1)], 4, t=0.026, inset=0.03, col='bronze', edge='palegold', inner='oldgold', inner_w=0.01)
    two(lambda s, f: (w.horn([(0.03 * s, 0, 0.06), (0.12 * s, 0, 0.06), (0.17 * s, 0, 0.16), (0.12 * s, 0, 0.27)], 0.028, 'bronze', 'palegold'), w.horn([(0.03 * s, 0, 0.03), (0.13 * s, 0, -0.02), (0.18 * s, 0, 0.03)], 0.02, 'oldgold', 'palegold'), w.horn([(0.01 * s, 0, -0.19), (0.07 * s, 0, -0.21), (0.1 * s, 0, -0.15)], 0.02, 'oldgold', 'palegold'))); w.gem((0, -0.034, 0.08), 0.026, 'g_green', 'oldgold'); shank(w, 'leatherdark', 'soot', 'oldgold')
@weapon
def doomsaw(w):  # Blackhand Doomsaw: the cleft blade again, red-hot script burnt down it, a red-bound pole, gold claws
    saw_glaive(w, (0x9a8478, 'm'), 'white', 'gold', 'palegold', 'red', 'soot', cuts='g_red', top=2.3); [w.horn([(0.05 * s, 0, 0.8), (0.16 * s, 0, 0.84), (0.17 * s, 0, 0.98)], 0.03, 'gold', 'palegold') for s in (1, -1)]; w.feather((0, 0, -0.9), (0.3, 0, -1), 0.3, 0.04, 'red', 'crimson')
@weapon
def draconian_deflector(w):  # Draconian Deflector: an eight-sided shield of old gold, a black dragon curled round its dome
    o = arc(0, 0, 0.47, 22.5, 337.5, 7); on = face(w, o, 'brass', 'oldgold', rim_w=0.2, depth=0.08, rim_edge='palegold'); w.band(0, 0.32, 0.03, 'violetsteel', sides=20, axis='y', y=-0.045, fat=1.04); w.ball((0, -0.03, 0), (0.29, 0.12, 0.29), 'gold', sides=18, rings=8)
    up = lambda r: -0.03 - 0.12 * math.sqrt(max(0.0, 1 - (r / 0.29) ** 2)); n = 16; pts = []
    for i in range(n + 1): a = math.radians(95 - 285 * i / n); r = 0.15 + 0.085 * min(1, i / 4) - 0.02 * (i / n); pts.append((r * math.cos(a), up(r) - 0.004, r * math.sin(a)))
    w.tube(pts, [0.05 + 0.012 * math.sin(math.pi * i / n) - 0.048 * (i / n) ** 2 for i in range(n + 1)], [C('black') if i % 2 else C('dark') for i in range(n + 1)], sides=6); w.horn([(-0.02, up(0.15) - 0.02, 0.15), (-0.03, up(0.1) - 0.03, 0.08), (0.0, up(0.05) - 0.02, 0.0), (0.03, up(0.05) - 0.01, -0.06)], 0.05, 'black', 'dark')
    [w.spike((x, up(0.17) - 0.02, 0.16), (d, -0.3, 1), 0.1, 0.022, 'dark', 'steel', sides=4) for x, d in ((0.0, -0.4), (0.05, 0.5))]; w.ball((0.0, up(0.12) - 0.055, 0.12), 0.013, 'g_red', sides=6, rings=4)
@weapon
def shahram(w):  # Blackblade of Shahram: a teal-grey greatsword, spurred halfway up, a caged light in the hilt
    P(w, both([(0, 0.14, 1), (0.09, 0.14, 1), (0.1, 0.8), (0.09, 0.96, 1), (0.21, 0.92, 1), (0.14, 1.1), (0.21, 1.22, 1), (0.11, 1.24), (0.09, 1.6), (0, 2.0, 1)]), 1, t=0.036, inset=0.045, col=(0x5a8a90, 'm'), edge='white', inner=(0x2e5258, 'm'), inner_w=0.014)
    w.guard(0.08, 0.2, 'steel', h=0.04, sweep=0.06, tip='bright'); w.gem((0, -0.045, 0.08), 0.04, 'g_teal', 'steel'); long(w, 'tealdark', 'soot', 'steel')

# ── Scholomance, Stratholme ───────────────────────────────────────────────────────────────────────────────────────────
@weapon
def witchblade(w):  # Witchblade: a steel fir-tree of a blade, a big riveted collar, a violet grip
    w.plate(both([(0, 0.12), (0.06, 0.14), (0.055, 0.24), (0.15, 0.24), (0.09, 0.38), (0.135, 0.4), (0.075, 0.54), (0.11, 0.56), (0.05, 0.7), (0, 0.92)]), t=0.032, inset=0.034, col='steel', edge='white', inner='grey', inner_w=0.012); w.box((0, 0, 0.09), (0.075, 0.045, 0.06), 'steel', 'bright', bev=0.35); w.band(0.09, 0.034, 0.03, 'grey', axis='y', y=-0.045, sides=10); shank(w, (0x6a4a66, 'c'), 'soot', 'grey')
@weapon
def barovian_sword(w):  # Barovian Family Sword: a family crest for a hilt, pale steel leaves, blue fire on the blade
    w.blade([(0.2, .1), (0.3, .085), (0.4, .105), (0.55, .08), (0.7, .1), (0.9, .08), (1.5, .07), (1.9, 0)], 'steel', 'bright', core='g_blue', t=0.036, core_w=0.12); two(lambda s, f: (P(w, f([(0, 0.02, 1), (0.1, 0.02), (0.17, -0.05), (0.29, -0.02, 1), (0.22, 0.05), (0.3, 0.13), (0.24, 0.25, 1), (0.18, 0.15), (0.1, 0.2), (0.07, 0.3, 1), (0, 0.24, 1)]), 2, t=0.045, inset=0.025, col='ice', edge='white'), w.spike((0.1 * s, 0, 0.3), (0.8 * s, 0, 1), 0.12, 0.022, 'g_blue', 'g_white')))
    w.gem((0, -0.05, 0.13), 0.045, 'g_blue', 'steel'); long(w, 'blue', 'navy', 'ice')
@weapon
def demonshear(w):  # Demonshear: a rusty red pyramid of a blade, thorned at the root, orange horn round the hilt
    w.plate([(-0.12, 0.16), (-0.24, 0.3), (-0.12, 0.38), (-0.1, 0.9), (-0.12, 0.98), (-0.075, 1.04), (-0.05, 1.6), (0.0, 1.92), (0.05, 1.6), (0.075, 1.04), (0.12, 0.98), (0.1, 0.9), (0.12, 0.38), (0.24, 0.3), (0.12, 0.16)], t=0.045, inset=0.05, col=(0x8a4a34, 'm'), edge=(0xd89a78, 'm'), inner=(0x5a2a1e, 'm'), inner_w=0.016)
    two(lambda s, f: w.horn([(0.02 * s, 0, 0.1), (0.18 * s, 0, 0.04), (0.33 * s, 0, 0.1), (0.35 * s, 0, 0.26), (0.27 * s, 0, 0.3)], 0.055, 'orange', 'gold')); w.gem((0, -0.06, 0.1), 0.045, 'g_fire', 'orange'); long(w, 'rust', 'soot', 'orange')
@weapon
def grand_crusader(w):  # Hammer of the Grand Crusader: a white hammer with gold on its faces and rubies in its sides
    axe_haft(w, 'wooddark', 1.02, a='leather', b='red', metal='gold'); H = 1.2; w.box((0, 0, H), (0.15, 0.13, 0.15), 'white', 'bright', bev=0.2)
    for s in (1, -1): w.tube([(0.14 * s, 0, H), (0.2 * s, 0, H), (0.32 * s, 0, H)], [0.17, 0.2, 0.15], ['steel', 'white'], sides=4); w.tube([(0.32 * s, 0, H), (0.36 * s, 0, H)], [0.12, 0.02], 'gold', sides=4); w.gem((0, -0.13 * s, H), 0.05, 'g_red', 'gold', sides=10) if s > 0 else w.ball((0, 0.13, H), 0.05, 'g_red')
    w.band(0.98, 0.07, 0.08, 'gold'); w.gem((0, -0.06, 0.98), 0.03, 'gemred', 'palegold'); w.spike((0, 0, H + 0.14), (0, 0, 1), 0.14, 0.06, 'gold', 'palegold', sides=4)
@weapon
def elven_magi(w):  # Gift of the Elven Magi: a bright wide leaf of a blade, gold wings and a sapphire, a blue grip
    w.blade([(0.12, .06), (0.2, .05), (0.4, .075), (0.55, .07), (0.92, 0)], 'ice', 'white', core='steel', t=0.03, core_w=0.2); two(lambda s, f: P(w, f([(0, 0.0, 1), (0.08, 0.04), (0.16, 0.02), (0.2, 0.12, 1), (0.13, 0.1), (0.06, 0.13), (0, 0.2, 1)]), t=0.034, inset=0.016, col='gold', edge='palegold')); w.gem((0, -0.034, 0.08), 0.034, 'g_blue', 'palegold'); shank(w, 'blue', 'navy', 'gold')
def talon_sword(w, L, two_hand, col='ice', core=(0x7a9ac8, 'm'), metal='blued', tip='ice', eye='g_ice', a='navy'):
    """The ice-blue blade over a knot of talons (inv_sword_39's shape): Skullforge Reaver, Bonereaver's Edge."""
    k = 1.25 if two_hand else 1; w.blade([(0.18, .085 * k), (0.4, .1 * k), (0.46, .075 * k), (L * 0.6, .075 * k), (L, 0)], col, 'white', core=core, t=0.034, core_w=0.22)
    two(lambda s, f: (w.horn([(0.02 * s, 0, 0.12), (0.11 * s * k, 0, 0.16), (0.16 * s * k, 0, 0.28), (0.1 * s * k, 0, 0.38)], 0.036, metal, tip), w.horn([(0.04 * s, 0, 0.07), (0.18 * s * k, 0, 0.05), (0.27 * s * k, 0, 0.16)], 0.038, metal, tip), w.horn([(0.04 * s, 0, 0.04), (0.14 * s * k, 0, -0.05), (0.24 * s * k, 0, -0.03)], 0.028, metal, tip)))
    w.skull((0, -0.03, 0.08), 0.085 * k, metal, eye); w.ball((0, 0.02, 0.08), (0.085, 0.05, 0.08), metal, sides=8); (long if two_hand else held)(w, a, 'soot', metal)
@weapon
def skullforge(w):  # Skullforge Reaver: a cold blue blade out of a clutch of talons, a small skull in their midst
    talon_sword(w, 1.38, False)
@weapon
def slavedriver(w):  # Slavedriver's Cane: a long red-lacquered pole, brass chains and pale cord
    w.haft(-0.95, 1.5, 0.036, 'crimson'); [w.band(z, 0.041, 0.04, 'gold') for z in (-0.9, -0.55, -0.4, 0.4, 0.55, 0.95, 1.1, 1.46)]; w.wrap(-0.24, 0.24, 0.042, 'tan', 'leather', turns=7); w.wrap(1.14, 1.32, 0.042, 'tan', 'leather', turns=3); w.ball((0, 0, 1.52), (0.06, 0.06, 0.05), 'brass', sides=8); around(3, lambda c, s, k: w.tube([(c * 0.045, s * 0.045, 1.1), (c * 0.1, s * 0.1, 0.96), (c * 0.085, s * 0.085, 0.78 - 0.05 * k)], 0.012, 'gold', sides=4))
@weapon
def screeching_bow(w):  # Screeching Bow: the banshee's: grey wood in ragged orange binding, a green string
    p = limb(0.9, 0.36, 0.16); bow(w, p, [0.038, 0.04, 0.04, 0.05, 0.052, 0.05, 0.042, 0.03, 0.016], 'bark', squash=0.85, string='g_fel')
    for s in (1, -1):
        for i in (3, 4, 5, 6): w.band(0, 0.06 - 0.003 * i, 0.07, 'orange' if i % 2 else 'rust', at=(p[i][0] * s, 0), y=p[i][1], axis='x', fat=1.12)
        [w.feather((p[i][0] * s, p[i][1] - 0.03, 0), (0.3 * s, -1, 0.2), 0.16, 0.03, 'boneold', 'bonedark') for i in (4, 6)]
    grip(w, 0.048, 'boneold', 'bonedark'); w.skull((0, -0.03, 0.075), 0.05, 'bone', 'g_green', jaw=False, rot=0)
@weapon
def nerubenkan(w):  # Husk of Nerub'enkan: a crypt lord's shell: chitin plates in a stone ring, eight eyes on its boss
    on = face(w, arc(0, 0, 0.45, 0, 345, 23), 'stone', 'soot', rim_w=0.12, depth=0.1, rim_edge='stonelight'); plates(w, on, 0.19, 0.385, 8, ['tan', (0x5a4a72, 'c'), 'boneold', (0x5a4a72, 'c')], edge='bone', gap=6); w.ball((0, -0.1, 0), (0.17, 0.09, 0.19), (0x4a3a5c, 'c'), sides=10, rings=6)
    [w.ball((x * s, -0.175 + abs(x) * 0.35, z), 0.021, 'g_green', sides=6, rings=4) for s in (1, -1) for x, z in ((0.03, 0.06), (0.075, 0.085), (0.04, 0.0), (0.09, 0.03))]; two(lambda s, f: w.horn([(0.04 * s, -0.16, -0.1), (0.11 * s, -0.2, -0.17), (0.03 * s, -0.2, -0.26)], 0.03, 'boneold', 'cloth')); around(8, lambda c, s, k: w.spike((0.43 * c, -0.03, 0.43 * s), (c, -0.4, s), 0.12, 0.034, 'stone', 'bone'), 0.39)
@weapon
def bonescraper(w):  # Bonescraper: a long curved knife, dark in the middle and bright at the edge
    P(w, [(-0.045, 0.08, 1), (-0.07, 0.28), (-0.03, 0.52), (0.1, 0.74), (0.32, 0.9, 1), (0.21, 0.66), (0.12, 0.44), (0.1, 0.3), (0.06, 0.2, 1), (0.05, 0.08, 1)], 4, t=0.028, inset=0.036, col='blued', edge='bright', inner='dark', inner_w=0.012, cut=lambda x, z: x > 0.05 or z > 0.8); w.box((0, 0, 0.06), (0.075, 0.04, 0.035), 'dark', 'steel', bev=0.4); w.horn([(-0.06, 0, 0.06), (-0.14, 0, 0.08), (-0.16, 0, 0.16)], 0.022, 'dark', 'steel'); shank(w, 'red', 'crimson', 'dark')

# ── Molten Core, Onyxia's Lair ────────────────────────────────────────────────────────────────────────────────────────
@weapon
def brutality_blade(w):  # Brutality Blade: violet steel with a slot cut through it, toothed all the way round
    o = [(-0.08, 0.16), (-0.15, 0.3), (-0.11, 0.4), (-0.17, 0.56), (-0.13, 0.66), (-0.18, 0.84), (-0.12, 0.92), (-0.14, 1.12), (-0.02, 1.36), (0.1, 1.1), (0.09, 0.92), (0.15, 0.82), (0.11, 0.66), (0.15, 0.54), (0.1, 0.4), (0.13, 0.28), (0.07, 0.16)]
    w.plate(o, t=0.034, inset=0.036, col='violetsteel', edge='white'); [P(w, [(-0.03, 0.36, 1), (-0.055, 0.66), (-0.03, 1.02, 1), (0.03, 0.7), (0.015, 0.4, 1)], t=0.01, inset=0.012, col='soot', edge='purple', y=y) for y in (-0.034, 0.034)]
    two(lambda s, f: P(w, f([(0, 0.02, 1), (0.1, 0.02), (0.22, -0.06, 1), (0.23, 0.08), (0.17, 0.22, 1), (0.1, 0.14), (0, 0.16, 1)]), t=0.044, inset=0.024, col='violetsteel', edge='ice')); held(w, 'violet', 'soot', 'violetsteel')
@weapon
def gutgore_ripper(w):  # Gutgore Ripper: a flayer's hook on an inlaid bone handle, dark blood in the groove
    P(w, [(-0.05, 0.05, 1), (-0.08, 0.26), (-0.03, 0.5), (0.12, 0.7), (0.36, 0.76, 1), (0.24, 0.58), (0.16, 0.42), (0.14, 0.3, 1), (0.09, 0.3), (0.06, 0.05, 1)], 4, t=0.03, inset=0.03, col=(0x9a8688, 'm'), edge='white')
    [P(w, [(-0.03, 0.14, 1), (-0.045, 0.28), (0.0, 0.46), (0.15, 0.62, 1), (0.05, 0.44), (0.0, 0.28)], 3, t=0.01, inset=0.01, col='crimson', edge='red', y=y) for y in (-0.028, 0.028)]
    w.box((0, 0, 0.04), (0.066, 0.04, 0.05), (0x8a6a66, 'm'), 'ice', bev=0.4); w.gem((0, -0.04, 0.04), 0.024, 'soot', 'steel', sides=4); P(w, [(-0.045, 0.0, 1), (-0.045, -0.14), (-0.01, -0.28, 1), (0.055, -0.25, 1), (0.04, -0.12), (0.045, 0.0, 1)], t=0.036, inset=0.02, col='moss', edge='bone')
@weapon
def crimson_shocker(w):  # Crimson Shocker: a red crystal lance-head in a gold claw, sparks at its tip
    rod(w, 'crimson', 'soot', 'gold', 'redmetal', 0.4); claws(w, 0.38, 4, 0.11, 0.18, 0.024, 'gold', 'palegold'); w.crystal((0, 0, 0.38), (0, 0, 1), 0.44, 0.075, 'g_red', 'g_pink', sides=6); two(lambda s, f: w.spike((0.02 * s, 0, 0.7), (s, 0, 0.7), 0.11, 0.013, 'g_white', 'g_white', sides=4)); w.crystal((0, 0, -0.2), (0, 0, -1), 0.1, 0.03, 'g_red', 'g_pink')
@weapon
def sorcerous_dagger(w):  # Sorcerous Dagger: a steel sickle with a gold flower set in its root
    P(w, [(-0.06, 0.06, 1), (-0.075, 0.24), (-0.04, 0.46), (0.1, 0.68), (0.36, 0.8, 1), (0.19, 0.58), (0.1, 0.36), (0.06, 0.06, 1)], 4, t=0.03, inset=0.04, col='steel', edge='white', inner='grey', inner_w=0.012)
    for y in (-1, 1): (w.ball((0, 0.02 * y, 0.14), (0.062, 0.022, 0.062), 'gold', sides=12, rings=5), around(5, lambda c, s, k: w.ball((0.034 * c, 0.036 * y, 0.14 + 0.034 * s), 0.013, 'palegold', sides=6, rings=4)))
    w.box((0, 0, 0.03), (0.07, 0.04, 0.03), 'steel', 'bright', bev=0.4); shank(w, 'violet', 'navy', 'gold')
@weapon
def obsidian_blade(w):  # Obsidian Edged Blade: a slab of black glass hafted in dark iron, an ember in the guard
    P(w, [(-0.12, 0.2, 1), (-0.14, 0.7), (-0.16, 1.2), (-0.1, 1.6), (0.14, 2.0, 1), (0.18, 1.6), (0.24, 1.2, 1), (0.17, 1.1, 1), (0.2, 0.7), (0.15, 0.2, 1)], 3, t=0.044, inset=0.055, col=(0x2e2430, 'm'), edge=(0x8a7a86, 'm'), inner='black', inner_w=0.02)
    o = both([(0, -0.02), (0.12, -0.04), (0.23, 0.08), (0.2, 0.26), (0.08, 0.34), (0, 0.26)]); w.plate(o, t=0.07, inset=0.035, col='black', edge='oldgold'); w.gem((0, -0.07, 0.13), 0.075, 'g_fire', 'gold'); w.ball((0, 0.06, 0.13), 0.06, 'g_fire', sides=8); two(lambda s, f: w.spike((0.18 * s, 0, 0.14), (s, 0, 0.7), 0.15, 0.045, 'redmetal', 'gold')); long(w, 'crimson', 'soot', 'oldgold')
@weapon
def earthshaker(w):  # Earthshaker: a coffer of a hammer, gold straps and rivets over dark iron
    axe_haft(w, 'oldgold', 1.0, a='leatherdark', b='violet', metal='gold', r=0.046); H = 1.22; w.box((0, 0, H), (0.34, 0.17, 0.18), 'grey', 'steel', bev=0.14); [w.box((x, 0, H), (0.05, 0.182, 0.192), 'gold', 'palegold', bev=0.15) for x in (-0.28, 0.0, 0.28)]; [w.ball((x, y, H + z), 0.024, 'bright', sides=6, rings=4) for x in (-0.28, 0.28) for y in (-0.185, 0.185) for z in (-0.1, 0.1)]
    [w.plate(both([(0, H - 0.1), (0.05, H), (0, H + 0.1)]), t=0.02, inset=0.015, col='g_yellow', edge='gold', y=y) for y in (-0.185, 0.185)]; two(lambda s, f: w.box((0.36 * s, 0, H), (0.03, 0.12, 0.13), 'steel', 'bright', bev=0.3)); w.band(1.0, 0.07, 0.08, 'gold')
@weapon
def azuresong(w):  # Azuresong Mageblade: a blade of white light, gold wings folded round a sapphire
    w.blade([(0.16, .06), (0.24, .05), (0.5, .062), (1.1, .05), (1.4, 0)], 'g_ice', 'white', core='g_blue', t=0.03, core_w=0.24); two(lambda s, f: (P(w, f([(0, 0.02, 1), (0.1, 0.0), (0.2, -0.1, 1), (0.22, 0.02), (0.29, 0.1, 1), (0.18, 0.12), (0.1, 0.15), (0.06, 0.28, 1), (0, 0.24, 1)]), 2, t=0.04, inset=0.022, col='gold', edge='palegold'), w.spike((0.08 * s, 0, 0.16), (0.5 * s, 0, 1), 0.16, 0.024, 'blued', 'ice'))); w.gem((0, -0.042, 0.1), 0.044, 'g_blue', 'palegold'); held(w, 'blue', 'navy', 'gold')
@weapon
def shadowstrike(w):  # Shadowstrike: a black trident with green lights in its joints, a forked foot
    w.haft(-0.8, 1.4, 0.034, 'black'); [w.band(z, 0.05, 0.12, 'dark') for z in (-0.72, -0.3, 0.42, 1.0, 1.3)]; [w.band(z, 0.044, 0.04, 'g_green') for z in (-0.62, 0.52, 1.1, 1.4)]; w.wrap(-0.2, 0.3, 0.039, 'soot', 'dark', turns=7)
    w.blade([(1.42, .05), (1.52, .08), (1.66, .045), (2.0, .07), (2.3, 0)], 'dark', 'steel', core='black', t=0.036); two(lambda s, f: P(w, f([(0.02, 1.4, 1), (0.13, 1.42), (0.26, 1.52), (0.31, 1.66, 1), (0.26, 1.72), (0.24, 2.0, 1), (0.17, 1.74), (0.16, 1.62), (0.02, 1.52, 1)]), 2, t=0.034, inset=0.028, col='dark', edge='steel')); two(lambda s, f: w.horn([(0.02 * s, 0, -0.78), (0.13 * s, 0, -0.84), (0.17 * s, 0, -1.0), (0.1 * s, 0, -1.12)], 0.04, 'dark', 'steel')); w.gem((0, -0.05, 1.46), 0.036, 'g_green', 'dark')
@weapon
def lava_dredger(w):  # Finkle's Lava Dredger: a great iron cog on a shaft, brass at its axle, a second small one beside it
    axe_haft(w, 'grey', 1.1, a='leather', metal='brass', r=0.044); H = 1.24
    cog = lambda R, r, n: [(q * math.cos(math.radians(360 * k / n + a)), q * math.sin(math.radians(360 * k / n + a))) for k in range(n) for a, q in ((-360 / n * 0.27, r), (-360 / n * 0.2, R), (360 / n * 0.2, R), (360 / n * 0.27, r))]
    w.plate(move(cog(0.34, 0.25, 8), z=H), t=0.085, inset=0.045, col='grey', edge='bright', eth=0.055); [w.band(H, 0.12, 0.05, 'steel', axis='y', y=y, sides=12) for y in (-0.09, 0.09)]; [(w.ball((0, 0.1 * d, H), (0.1, 0.04, 0.1), 'brass', sides=12, rings=5), w.box((0, 0.135 * d, H), (0.085, 0.012, 0.018), 'oldgold', rot=(0, 0.7, 0))) for d in (-1, 1)]
    w.plate(move(cog(0.15, 0.1, 7), x=0.12, z=0.8), t=0.045, inset=0.03, col='steel', edge='bright', eth=0.03); w.band(0.94, 0.06, 0.09, 'brass'); w.tube([(-0.05, 0, 0.6), (-0.13, 0, 0.78), (-0.1, 0, 1.0)], 0.022, 'copper', sides=6)
@weapon
def bonereaver(w):  # Bonereaver's Edge: the talon-hilted blade at its greatest, white bone among the blue
    talon_sword(w, 2.02, True, a='soot'); [w.spike((0.1 * s, 0, 0.62 + 0.24 * k), (s, 0, 0.5), 0.1, 0.034, 'bone', 'white') for k in range(3) for s in (1, -1)]
@weapon
def spinal_reaper(w):  # Spinal Reaper: a spine for a shaft, two horn-coloured blades like wings, a green-eyed skull
    w.haft(-0.6, 1.1, 0.03, 'bonedark'); [w.ball((0, 0, -0.5 + 0.105 * k), (0.056, 0.052, 0.038), 'boneold', sides=7, rings=4, top=C('bone')) for k in range(15)]; [w.spike((0, 0.03, 0.1 + 0.21 * k), (0, 1, 0.4), 0.1, 0.026, 'bone') for k in range(4)]; w.wrap(-0.44, -0.08, 0.056, 'leather', 'leatherdark', turns=6); w.pommel(-0.64, 0.055, 'boneold')
    for s in (1, -1): P(w, (lambda o: o if s > 0 else turn(o))([(0.04, 1.18, 1), (0.2, 1.3), (0.3, 1.52, 1), (0.52, 1.26), (0.56, 0.92), (0.42, 0.56, 1), (0.36, 0.78), (0.26, 0.86, 1), (0.22, 0.98), (0.04, 0.98, 1)]), t=0.034, inset=0.05, col=(0xb89868, 'm'), edge=(0xf0e4c0, 'm'), cut=lambda x, z: abs(x) > 0.34)
    w.skull((0, -0.03, 1.3), 0.14, 'bone', 'g_green'); w.ball((0, -0.05, 1.06), (0.06, 0.045, 0.06), 'g_green', sides=8); two(lambda s, f: w.horn([(0.09 * s, 0, 1.38), (0.2 * s, 0, 1.44), (0.22 * s, 0, 1.58)], 0.03, 'boneold', 'cloth'))
@weapon
def malistar(w):  # Malistar's Defender: red leather over a brass-riveted round, a steel cone in the middle
    on = face(w, arc(0, 0, 0.45, 0, 345, 23), (0xa02c22, 'c'), 'steel', rim_w=0.07, depth=0.12, rim_edge='bright'); [lay(w, arc(0, 0, 0.4, 60 * k + 2, 60 * k + 58, 4) + list(reversed(arc(0, 0, 0.2, 60 * k + 4, 60 * k + 56, 3))), on, C((0xa02c22, 'c')) * (1.08 if k % 2 else 0.84), 'copper', t=0.03, inset=0.02) for k in range(6)]
    w.band(0, 0.17, 0.05, 'gold', axis='y', y=-0.13, sides=14); w.tube([(0, -0.11, 0), (0, -0.2, 0), (0, -0.22, 0), (0, -0.36, 0)], [0.165, 0.12, 0.075, 0.0], ['steel', 'grey', 'bright'], sides=12); studs(w, [(0.36 * math.cos(math.radians(60 * k + d)), 0.36 * math.sin(math.radians(60 * k + d))) for k in range(6) for d in (12, 48)], 'gold', 0.02, -0.085); around(4, lambda c, s, k: w.spike((0.42 * c, -0.02, 0.42 * s), (c, 0, s), 0.13, 0.05, 'copper', 'gold', sides=4), 0.78)
@weapon
def deathbringer(w):  # Deathbringer: a skull with green eyes and a green stone, blue-black crescents edged in steel
    w.haft(-0.3, 0.86, 0.034, 'wooddark'); held(w, 'leather', 'leatherdark', 'grey', r=0.038); w.wrap(0.4, 0.52, 0.044, 'boneold', 'tan', turns=2)
    for s in (1, -1): crescent(w, 0.04, 0.8, 0.31 if s > 0 else 0.24, (0x3a4a66, 'm'), 'bright', reach=0.38 if s > 0 else 0.28, s=s, neck=0.09, inset=0.045)
    w.skull((0, -0.02, 0.98), 0.105, (0xc8d0b8, 'c'), 'g_green'); w.ball((0, -0.035, 0.8), (0.05, 0.04, 0.058), 'g_green', sides=8); w.ball((0, 0.035, 0.8), (0.05, 0.04, 0.058), 'g_green', sides=8)
@weapon
def viskag(w):  # Vis'kag the Bloodletter: a broad chopper, dark blue script down its back, red at the edge, three talons at the tip
    P(w, [(-0.06, 0.14, 1), (-0.07, 0.5), (-0.1, 0.86), (-0.06, 1.14), (0.06, 1.34, 1), (0.05, 1.2, 1), (0.17, 1.38, 1), (0.16, 1.2, 1), (0.3, 1.34, 1), (0.3, 1.0), (0.25, 0.68), (0.16, 0.36), (0.07, 0.14, 1)], 3, t=0.034, inset=0.055, col=(0x34406a, 'm'), edge='white', inner=(0x222a4a, 'm'), inner_w=0.02, cut=lambda x, z: x > 0.05)
    P(w, [(0.1, 0.36, 1), (0.17, 0.62), (0.22, 0.98), (0.21, 1.1, 1), (0.13, 0.98), (0.1, 0.66)], 3, t=0.046, inset=0.02, col='red', edge='orange'); runes(w, (0.42, 0.62, 0.82), 'g_blue', y=0.036, x=-0.0, s=0.8); w.box((0, 0, 0.1), (0.1, 0.055, 0.075), 'blued', 'ice', bev=0.2); w.box((0, -0.05, 0.1), (0.05, 0.02, 0.04), 'blue', 'ice', bev=0.4); held(w, 'red', 'soot', 'blued')

# ── Blackwing Lair ────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def spineshatter(w):  # Spineshatter: a fist of cut grey crystal on a leather-wound haft
    w.haft(-0.3, 0.62, 0.036, 'woodlight'); held(w, 'leather', 'leatherdark', 'steel'); w.band(0.6, 0.055, 0.1, 'steel'); r = lambda z, q, j, sq=1: [V((math.cos(math.pi * k / 3 + j) * q, math.sin(math.pi * k / 3 + j) * q * sq, z)) for k in range(6)]; s = C('stonelight')
    w.loft([r(0.64, 0.07, 0), r(0.76, 0.19, 0.5), r(0.95, 0.24, 0.1), r(1.08, 0.13, 0.6), r(1.1, 0.03, 0.6)], [s * 0.7, s * 0.92, s * 1.2, C('white')]); around(5, lambda c, q, k: w.crystal((c * 0.14, q * 0.14, 0.86), (c, q, 0.5), 0.2, 0.065, 'stonelight', 'white', sides=5), 0.3)
@weapon
def untamed_blade(w):  # The Untamed Blade: a red heart in dark spurred steel, gold at every corner
    o = both([(0, 0.16), (0.12, 0.18), (0.09, 0.4), (0.1, 1.3), (0.2, 1.42), (0.12, 1.46), (0.24, 1.72), (0.08, 1.7), (0, 1.98)]); w.plate(o, t=0.04, inset=0.045, col='dark', edge='palegold'); [w.plate(both([(0, 0.24), (0.045, 0.34), (0.045, 1.36), (0.07, 1.54), (0, 1.76)]), t=0.012, inset=0.014, col='red', edge='g_red', y=y) for y in (-0.04, 0.04)]
    two(lambda s, f: w.plate(f([(0, 0.02), (0.12, 0.0), (0.24, 0.08), (0.36, 0.05), (0.28, 0.18), (0.3, 0.32), (0.17, 0.2), (0, 0.2)]), t=0.05, inset=0.028, col='dark', edge='gold')); w.gem((0, -0.055, 0.11), 0.042, 'gemred', 'palegold'); long(w, 'leatherdark', 'soot', 'gold'); two(lambda s, f: w.spike((0.04 * s, 0, -0.5), (s, 0, 0.3), 0.1, 0.03, 'gold', 'palegold'))
@weapon
def dragonfang(w):  # Dragonfang Blade: two white fangs grown together, red hide and gold round the root
    P(w, [(-0.06, 0.1, 1), (-0.09, 0.3), (-0.06, 0.56), (0.04, 0.8), (0.2, 0.94, 1), (0.15, 0.7), (0.12, 0.52), (0.2, 0.46), (0.3, 0.5, 1), (0.24, 0.32), (0.12, 0.2), (0.06, 0.1, 1)], 4, t=0.034, inset=0.04, col='cloud', edge='white', inner=(0xd8d4e4, 'c'), inner_w=0.014); P(w, [(-0.07, 0.08, 1), (-0.075, 0.3), (-0.05, 0.42, 1), (0.0, 0.24), (0.075, 0.18, 1), (0.06, 0.08, 1)], t=0.048, inset=0.02, col='red', edge='palegold')
    w.band(0.05, 0.062, 0.06, 'gold'); w.horn([(-0.05, 0, 0.06), (-0.13, 0, 0.06), (-0.16, 0, 0.16)], 0.024, 'gold', 'palegold'); shank(w, 'crimson', 'soot', 'gold')
@weapon
def red_dragonscale(w):  # Red Dragonscale Protector: the dragon round of gold, scaled in red
    o = arc(0, 0, 0.47, 22.5, 337.5, 7); on = face(w, o, 'gold', (0x7a1614, 'c'), rim_w=0.13, depth=0.12, rim_edge='palegold')
    for i, (z, n) in enumerate(((0.27, 4), (0.15, 5), (0.03, 6), (-0.09, 5), (-0.21, 4), (-0.32, 2))): [lay(w, move([(0, -0.12), (0.07, -0.02), (0.06, 0.07), (-0.06, 0.07), (-0.07, -0.02)], (k - (n - 1) / 2) * 0.128, z), on, C('red') * (0.8 + 0.22 * ((k + i) % 2)), 'orange', t=0.03 + 0.005 * (6 - i), inset=0.014) for k in range(n)]
    w.ball((0, -0.13, 0), (0.13, 0.06, 0.13), 'gold', sides=12); P(w, [(-0.03, 0.09, 1), (0.05, 0.08), (0.1, 0.0), (0.05, -0.08), (-0.04, -0.09, 1), (0.02, -0.04), (0.02, 0.03)], t=0.02, inset=0.012, col='black', edge='dark', y=-0.185, back=False)
@weapon
def heartstriker(w):  # Heartstriker: flame-shaped limbs, red to violet, a string of red light
    p = limb(0.9, 0.3, 0.22); bow(w, p, [0.044, 0.05, 0.052, 0.05, 0.044, 0.038, 0.032, 0.024, 0.014], [mix((0x6a2ac0, 'c'), (0xe03028, 'c'), min(1, k / 5)) for k in range(8)], string='g_red')
    for s in (1, -1): [w.horn([(p[i][0] * s, p[i][1], 0), ((p[i][0] + 0.06) * s, p[i][1] - d * 0.1, 0), ((p[i][0] + 0.19) * s, p[i][1] - d * 0.13 + 0.02, 0)], 0.034, 'g_pink' if i < 5 else 'g_red', 'g_white') for i, d in ((2, 1), (4, 1), (6, 1), (5, -0.6))]
    grip(w, 0.05, 'violet', 'soot'); w.gem((0, -0.02, 0.05), 0.026, 'g_red', 'gold')
@weapon
def maladath(w):  # Maladath: a white scimitar out of a dragon worked in gold, rubies along it
    P(w, [(-0.08, 0.14, 1), (-0.09, 0.5), (-0.13, 0.78), (-0.2, 0.96, 1), (0.0, 1.0), (0.16, 1.18), (0.4, 1.42, 1), (0.33, 1.08), (0.24, 0.76), (0.13, 0.48), (0.08, 0.14, 1)], 4, t=0.032, inset=0.05, col='ice', edge='white', inner=(0x8aa0a8, 'm'), inner_w=0.012); [P(w, [(-0.05, 0.12, 1), (-0.07, 0.36), (-0.03, 0.56), (-0.06, 0.72), (0.04, 0.88, 1), (0.06, 0.7), (0.03, 0.54), (0.09, 0.36), (0.05, 0.12, 1)], 3, t=0.016, inset=0.018, col='gold', edge='palegold', y=y) for y in (-0.028, 0.028)]; studs(w, [(0.0, 0.3), (0.02, 0.5), (0.0, 0.7)], 'gemred', 0.024, -0.042)
    two(lambda s, f: w.horn([(0.03 * s, 0, 0.08), (0.14 * s, 0, 0.05), (0.2 * s, 0, 0.14 if s > 0 else -0.05)], 0.044, 'gold', 'palegold')); w.ball((0, 0, 0.08), (0.09, 0.06, 0.07), 'gold', sides=9); held(w, 'gold', 'oldgold', 'palegold')
@weapon
def talon_cleaver(w):  # Drake Talon Cleaver: silver talons round a red flame, a gold drum of a head, a gold claw at the foot
    w.haft(-0.6, 0.9, 0.04, (0x5a4a24, 'c')); [w.band(z, 0.05, 0.06, 'gold') for z in (-0.05, 0.3, 0.6)]; w.wrap(-0.42, -0.1, 0.046, 'moss', 'leather', turns=6); w.tube([(0, 0, 0.76), (0, 0, 0.84), (0, 0, 1.26), (0, 0, 1.36)], [0.06, 0.09, 0.09, 0.06], ['gold', 'brass', 'gold'], sides=10); [w.band(z, 0.095, 0.03, 'palegold', sides=10) for z in (0.88, 1.05, 1.22)]; w.spike((0, 0, 1.36), (0, 0, 1), 0.14, 0.05, 'gold', 'palegold')
    P(w, [(0.06, 1.2, 1), (0.22, 1.22), (0.26, 1.4), (0.42, 1.54, 1), (0.6, 1.32), (0.62, 1.18, 1), (0.48, 1.12), (0.5, 1.02), (0.66, 0.98, 1), (0.6, 0.72), (0.42, 0.54, 1), (0.28, 0.7), (0.22, 0.88), (0.06, 0.9, 1)], 3, t=0.036, inset=0.05, col='steel', edge='white', cut=lambda x, z: x > 0.4)
    [P(w, [(0.14, 1.04, 1), (0.24, 1.14), (0.32, 1.36, 1), (0.36, 1.2), (0.5, 1.22, 1), (0.38, 1.08), (0.36, 1.0), (0.52, 0.86, 1), (0.36, 0.9), (0.32, 0.72, 1), (0.24, 0.94)], 2, t=0.012, inset=0.016, col='red', edge='orange', y=y) for y in (-0.034, 0.034)]; claws(w, -0.6, 4, 0.1, -0.2, 0.034, 'gold', 'palegold'); w.spike((-0.08, 0, 1.05), (-1, 0, 0), 0.24, 0.05, 'steel', 'white')
@weapon
def shadow_wing(w):  # Shadow Wing Focus Staff: a cage of gold flame over a red dragon's heart, scarlet bands
    shaft(w, (0x6a5648, 'c'), 0.9, (-0.74, -0.24, 0.32, 0.72), 'red', 'leather', 'leatherdark', foot='redmetal'); w.ball((0, 0, 1.0), (0.1, 0.1, 0.11), 'redmetal', sides=9); two(lambda s, f: w.horn([(0.06 * s, 0, 1.0), (0.19 * s, 0, 0.98), (0.22 * s, 0, 1.12)], 0.05, 'redmetal', 'orange')); w.gem((0, -0.09, 1.0), 0.04, 'g_fire', 'gold')
    around(3, lambda c, s, k: w.tube([(0.075 * math.cos(2.1 * k + j * 0.62) * math.sin(math.pi * (j + 0.6) / 9.6), 0.075 * math.sin(2.1 * k + j * 0.62) * math.sin(math.pi * (j + 0.6) / 9.6), 1.08 + 0.055 * j) for j in range(10)], 0.017, 'gold', sides=5)); w.crystal((0, 0, 1.1), (0, 0, 1), 0.4, 0.035, 'g_fire', 'g_yellow'); w.spike((0, 0, 1.58), (0, 0, 1), 0.1, 0.02, 'palegold')
@weapon
def dragons_touch(w):  # Dragon's Touch: an arrowhead of amber in a cream-bound handle
    rod(w, 'orange', 'leather', 'cloth', 'wood', 0.34); w.wrap(0.28, 0.4, 0.042, 'cloth', 'boneold', turns=2); w.crystal((0, 0, 0.4), (0, 0, 1), 0.44, 0.1, 'g_fire', 'g_yellow', sides=4); around(4, lambda c, s, k: w.horn([(c * 0.03, s * 0.03, 0.38), (c * 0.1, s * 0.1, 0.44), (c * 0.08, s * 0.08, 0.54)], 0.018, 'boneold', 'cloth', sides=4))
@weapon
def herald_woe(w):  # Herald of Woe: a pitted iron ball stuck with long spikes
    axe_haft(w, 'grey', 1.1, a='fur', b='leatherdark', metal='grey'); w.band(1.02, 0.06, 0.08, 'steel'); H = 1.26; w.ball((0, 0, H), 0.19, 'stonelight', sides=12, rings=8)
    for a, b in [(k * 72, 0) for k in range(5)] + [(36 + k * 120, 48) for k in range(3)] + [(k * 120, -40) for k in range(3)] + [(0, 90)]: a, b = math.radians(a), math.radians(b); d = V((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))); w.spike(V((0, 0, H)) + d * 0.17, d, 0.19, 0.045, 'grey', 'bright', sides=5)
@weapon
def chromatic_sword(w):  # Chromatically Tempered Sword: white steel with sky in its middle, crystal wings swept up from the hilt
    w.blade([(0.16, .06), (0.26, .1), (0.34, .075), (1.1, .085), (1.44, 0)], 'white', 'bright', core='g_blue', t=0.034, core_w=0.26); two(lambda s, f: (w.plate(f([(0, 0.03), (0.09, 0.04), (0.2, 0.12), (0.22, 0.34), (0.14, 0.2), (0.06, 0.18), (0, 0.2)]), t=0.036, inset=0.02, col='violetsteel', edge='ice'), w.plate(f([(0.02, 0.0), (0.16, -0.04), (0.27, 0.04), (0.13, 0.06), (0.02, 0.07)]), t=0.03, inset=0.016, col='violetsteel', edge='ice'))); w.gem((0, -0.04, 0.1), 0.036, 'g_pink', 'ice'); held(w, 'violet', 'soot', 'violetsteel')
@weapon
def claw_chromaggus(w):  # Claw of Chromaggus: a dragon's black claw, its scaled finger still on it, gold down the back
    P(w, [(-0.07, 0.1, 1), (-0.1, 0.32), (-0.05, 0.56), (0.08, 0.76), (0.28, 0.86, 1), (0.2, 0.64), (0.12, 0.42), (0.08, 0.1, 1)], 4, t=0.05, inset=0.055, col=(0x2c2438, 'm'), edge='lilac', eth=0.008); [w.plate(move([(-0.06, -0.02), (0.0, -0.05), (0.02, 0.05), (-0.09, 0.09)], -0.045 + 0.01 * k + (0.02 if k > 2 else 0), 0.16 + 0.11 * k), t=0.055 - 0.006 * k, inset=0.018, col='palegold', edge='cloth') for k in range(4)]
    w.ball((0, 0, 0.05), (0.09, 0.07, 0.08), 'purple', sides=8); two(lambda s, f: w.horn([(0.06 * s, 0, 0.04), (0.14 * s, 0, 0.06), (0.17 * s, 0, 0.15)], 0.026, 'bone', 'cloth')); shank(w, 'violet', 'soot', 'purple')
@weapon
def elementium(w):  # Elementium Reinforced Bulwark: a teardrop of pale elementium, barbed at its corners, dark inside with a bright boss
    o = both([(0, -0.62), (0.13, -0.4), (0.4, -0.46), (0.29, -0.2), (0.33, 0.02), (0.5, 0.1), (0.36, 0.22), (0.3, 0.38), (0.34, 0.54), (0.17, 0.46), (0, 0.56)]); on = face(w, o, 'stonelight', 'stonelight', rim_w=0.05, depth=0.12, rim_edge='white')
    lay(w, smooth([(0, -0.4, 1), (0.13, -0.16), (0.18, 0.08), (0.11, 0.28), (0, 0.34), (-0.11, 0.28), (-0.18, 0.08), (-0.13, -0.16)], 3, closed=True), on, 'leatherdark', 'white', t=0.04, inset=0.03); w.ball((0, on(0, 0.08) - 0.04, 0.08), (0.06, 0.05, 0.1), 'steel', sides=9, top=C('white')); [lay(w, f([(0.18, -0.24), (0.27, -0.3), (0.25, -0.06), (0.21, 0.0)]), on, 'cloud', 'white', t=0.035, inset=0.02) for f in ((lambda q: q), flip)]
@weapon
def ashkandi(w):  # Ashkandi: a man's height of rune-cut red steel, curling out to hooked corners at the tip
    P(w, [(-0.09, 0.2, 1), (-0.11, 0.7), (-0.13, 1.2), (-0.17, 1.6), (-0.27, 1.96, 1), (-0.1, 1.94), (0.02, 1.86, 1), (0.14, 1.96), (0.32, 2.02, 1), (0.21, 1.62), (0.15, 1.2), (0.13, 0.7), (0.09, 0.2, 1)], 3, t=0.04, inset=0.05, col=(0x9a5a4a, 'm'), edge='white', inner=(0x6a2a24, 'm'), inner_w=0.02); runes(w, (0.55, 0.85, 1.15, 1.45, 1.7), 'g_fire', y=0.034, s=1.3)
    two(lambda s, f: P(w, f([(0, 0.02, 1), (0.12, 0.0), (0.26, -0.08, 1), (0.28, 0.06), (0.2, 0.18), (0.14, 0.34, 1), (0.08, 0.22), (0, 0.24, 1)]), 2, t=0.05, inset=0.026, col='redmetal', edge='gold')); w.gem((0, -0.055, 0.12), 0.05, 'g_fire', 'gold'); long(w, 'crimson', 'soot', 'gold')
@weapon
def crulshorukh(w):  # Crul'shorukh: a bronze beard-axe written over with flame, a spare horn of steel behind
    w.haft(-0.3, 0.98, 0.034, 'wooddark'); held(w, 'leather', 'leatherdark', 'bronze', r=0.038); w.box((0, 0, 0.8), (0.065, 0.055, 0.14), 'oldgold', 'palegold', bev=0.4)
    P(w, [(0.04, 0.9, 1), (0.18, 0.96), (0.36, 1.14, 1), (0.44, 0.94), (0.46, 0.66), (0.34, 0.38), (0.1, 0.24, 1), (0.22, 0.44), (0.18, 0.62), (0.04, 0.7, 1)], 3, t=0.032, inset=0.045, col=(0xa86a34, 'm'), edge=(0xf4dcc0, 'm'), cut=lambda x, z: x > 0.3 or z < 0.36); [P(w, [(0.12, 0.76, 1), (0.22, 0.86), (0.33, 1.0, 1), (0.31, 0.82), (0.38, 0.72, 1), (0.28, 0.68), (0.3, 0.52, 1), (0.22, 0.66)], 2, t=0.012, inset=0.012, col='emberred', edge='orange', y=y) for y in (-0.03, 0.03)]
    P(w, [(-0.03, 0.9, 1), (-0.16, 0.94), (-0.28, 1.08, 1), (-0.27, 0.86), (-0.16, 0.74), (-0.03, 0.72, 1)], t=0.03, inset=0.035, col='steel', edge='white'); w.spike((0, 0, 0.98), (0, 0, 1), 0.16, 0.04, 'steel', 'bright')
@weapon
def lokamir(w):  # Lok'amir il Romathis: a gold rod blooming into black and red petals about a burning lance
    w.haft(-0.3, 0.56, 0.032, 'gold'); held(w, 'red', 'crimson', 'gold'); w.spike((0, 0, -0.3), (0, 0, -1), 0.12, 0.05, 'redmetal', 'orange'); [w.band(z, 0.044, 0.05, 'redmetal') for z in (0.1, 0.34)]; w.ball((0, 0, 0.56), (0.085, 0.085, 0.07), 'gold', sides=9)
    around(4, lambda c, s, k: w.horn([(c * 0.05, s * 0.05, 0.58), (c * 0.14, s * 0.14, 0.72), (c * 0.11, s * 0.11, 0.9), (c * 0.04, s * 0.04, 1.06)], 0.056, 'emberred', 'gold'), 0.78); around(4, lambda c, s, k: w.horn([(c * 0.05, s * 0.05, 0.56), (c * 0.17, s * 0.17, 0.56), (c * 0.21, s * 0.21, 0.68)], 0.034, 'black', 'orange')); w.crystal((0, 0, 0.6), (0, 0, 1), 0.66, 0.07, 'g_red', 'g_fire', sides=5)
@weapon
def shadow_flame(w):  # Staff of the Shadow Flame: thorned bronze, black dragon wings and long gold talons reaching past a red gem
    shaft(w, 'bronze', 1.0, (-0.6, -0.22, 0.32, 0.6), 'gold', 'leatherdark', 'soot'); [w.horn([(0.03 * s, 0, z), (0.1 * s, 0, z + 0.03), (0.12 * s, 0, z + 0.12)], 0.024, 'bronze', 'palegold') for z in (0.7, 0.86) for s in (1, -1)]; w.ball((0, 0, 1.04), (0.08, 0.07, 0.08), 'black', sides=8)
    P(w, [(0.03, 1.02, 1), (0.16, 1.04), (0.3, 1.16, 1), (0.23, 1.2), (0.27, 1.34, 1), (0.16, 1.28), (0.05, 1.2, 1)], 2, t=0.03, inset=0.02, col='black', edge='redmetal'); [w.horn([(x, y, 1.08), (x - 0.12, y, 1.24), (x - 0.12, y, 1.42), (x + 0.02 * k, y, 1.6)], 0.036, 'gold', 'palegold') for k, (x, y) in enumerate(((-0.02, 0.0), (0.03, -0.04), (0.06, 0.04)))]; w.crystal((0.04, 0, 1.1), (0.1, 0, 1), 0.28, 0.055, 'g_red', 'g_fire')

# ── Zul'Gurub ─────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def fang_venoxis(w):  # Fang of Venoxis: a bright saw-backed fang from a round of red enamel and gold
    P(w, [(-0.05, 0.16, 1), (-0.075, 0.24, 1), (-0.055, 0.34, 1), (-0.08, 0.42, 1), (-0.04, 0.54), (0.06, 0.7), (0.26, 0.84, 1), (0.2, 0.6), (0.13, 0.4), (0.13, 0.28, 1), (0.05, 0.16, 1)], 3, t=0.03, inset=0.036, col='ice', edge='white', inner='steel', inner_w=0.012); w.ball((0, 0, 0.09), (0.1, 0.05, 0.1), 'crimson', sides=12, rings=6); w.band(0.09, 0.1, 0.03, 'gold', axis='y', sides=14); around(5, lambda c, s, k: w.ball((0.055 * c, -0.045, 0.09 + 0.055 * s), 0.018, 'palegold', sides=6, rings=4)); w.gem((0, -0.05, 0.09), 0.022, 'g_green', 'gold'); shank(w, 'red', 'crimson', 'gold')
@weapon
def jeklik_crusher(w):  # Jeklik's Crusher: four slabs of violet-grey stone about a haft, green light in the gap
    axe_haft(w, 'dark', 1.0, a='tealdark', b='soot', metal='stonedark', r=0.044); H = 1.2; w.ball((0, 0, H), 0.1, 'g_green', sides=8); S = (0x6a6480, 'c')
    for s in (1, -1): w.box((0.17 * s, 0, H + 0.03 * s), (0.1, 0.15, 0.17), S, 'stonelight', bev=0.35, rot=(0, 0.14 * s, 0)); w.box((0.3 * s, 0, H + 0.03 * s), (0.045, 0.11, 0.12), S, 'stonelight', bev=0.45, rot=(0, 0.14 * s, 0)); w.spike((0.11 * s, 0, H + 0.16), (0.7 * s, 0, 1), 0.18, 0.055, S, 'stonelight', sides=4)
    w.box((0, 0, H + 0.17), (0.07, 0.09, 0.05), S, 'stonelight', bev=0.5); w.band(0.98, 0.065, 0.08, 'stonedark')
@weapon
def fish_terminator(w):  # Nat Pagle's Fish Terminator: driftwood, a chain looped along it, a gold treble hook hanging off the end
    bough(w, [(0.0, -0.9), (0.03, -0.4), (-0.02, 0.2), (0.02, 0.8), (-0.02, 1.25), (0.1, 1.5), (0.3, 1.62)], (0.04, 0.03), 'bark'); w.horn([(-0.01, 0, 1.2), (-0.1, 0, 1.32), (-0.1, 0, 1.44)], 0.024, 'bark', 'tan'); w.wrap(-0.3, 0.16, 0.05, 'blued', 'navy', turns=7)
    for a, b in (((0.02, 0.62), (0.0, 1.05)), ((0.0, 1.05), (0.12, 1.52))): w.tube([(a[0] + (b[0] - a[0]) * t + 0.17 * math.sin(math.pi * t) * (1 - 0.3 * t), -0.02, a[1] + (b[1] - a[1]) * t - 0.1 * math.sin(math.pi * t)) for t in [i / 9 for i in range(10)]], [0.013 if i % 2 else 0.019 for i in range(10)], 'grey', sides=5)
    w.tube([(0.31, 0, 1.6 - 0.05 * i) for i in range(9)], [0.012 if i % 2 else 0.019 for i in range(9)], 'grey', sides=5); w.tube([(0.31, 0, 1.2), (0.31, 0, 0.98)], 0.02, 'gold', sides=6); w.band(1.2, 0.03, 0.03, 'gold', at=(0.31, 0)); around(3, lambda c, s, k: w.horn([(0.31, 0, 0.98), (0.31 + c * 0.09, s * 0.09, 0.94), (0.31 + c * 0.13, s * 0.13, 1.08)], 0.02, 'gold', 'palegold', sides=5), math.pi)
@weapon
def tigule_harpoon(w):  # Tigule's Harpoon: a wound brown shaft, a long blue fork of light with a barb each side
    w.haft(-1.0, 1.3, 0.036, 'wood'); w.wrap(-0.3, 0.3, 0.042, 'leather', 'leatherdark', turns=9); [w.band(z, 0.042, 0.06, 'steel') for z in (-0.96, 0.9, 1.28)]; w.haft(1.28, 1.8, 0.024, 'steel'); two(lambda s, f: w.plate(f([(0.0, 1.5), (0.12, 1.42), (0.09, 1.56), (0.17, 1.76), (0.03, 1.68), (0.0, 1.7)]), t=0.03, inset=0.02, col='blued', edge='g_ice')); w.blade([(1.76, .035), (1.84, .075), (2.26, 0)], 'blued', 'ice', core='g_blue', t=0.034, core_w=0.24)
@weapon
def jindo_judgement(w):  # Jin'do's Judgement: a spoked wheel of green glass, a hexed green skull before it, silver round the rod
    shaft(w, 'copper', 0.92, (-0.74, -0.24, 0.34, 0.6), 'steel', 'leather', 'leatherdark', foot='grey'); H = 1.24; w.plate(arc(0, H, 0.29, 0, 340, 17), t=0.026, inset=0.05, col=(0x2e8a48, 'c'), edge='gold')
    for k in range(4): a = k * math.pi / 4; w.tube([(0.26 * math.cos(a), 0, H + 0.26 * math.sin(a)), (-0.26 * math.cos(a), 0, H - 0.26 * math.sin(a))], 0.034, 'gold', sides=6)
    around(16, lambda c, s, k: w.ball((c * 0.29, 0, H + s * 0.29), 0.034, 'gold', sides=5, rings=3)); w.skull((0, -0.06, H), 0.13, (0x9ac860, 'c'), 'g_red', fangs=True); w.box((0, 0, 0.88), (0.06, 0.05, 0.1), 'steel', 'bright', bev=0.4); w.box((0, -0.045, 0.88), (0.03, 0.02, 0.06), 'g_green', 'gold'); two(lambda s, f: w.feather((0.26 * s, 0, H - 0.12), (0.4 * s, -0.1, -1), 0.3, 0.04, 'red', 'orange'))
@weapon
def jindo_hexxer(w):  # Jin'do's Hexxer: grey stone blocks lashed together, a troll mask in green light on their face
    w.haft(-0.3, 0.7, 0.036, 'dark'); held(w, 'moss', 'soot', 'stonedark'); H = 0.86; w.box((0.02, 0, H), (0.19, 0.13, 0.14), 'stone', 'stonelight', bev=0.3); w.box((0.24, 0, H - 0.03), (0.07, 0.1, 0.1), 'stonedark', 'stonelight', bev=0.35); w.box((-0.19, 0, H + 0.03), (0.06, 0.1, 0.1), 'stonedark', 'stonelight', bev=0.35); w.box((0, 0, H + 0.16), (0.1, 0.09, 0.05), 'stonedark', 'stonelight', bev=0.4)
    m = both([(0, -0.12), (0.06, -0.09), (0.09, 0.0), (0.13, 0.06), (0.08, 0.07), (0.07, 0.13), (0, 0.16)]); w.plate(move(m, 0.02, H), t=0.05, inset=0.02, col='bronze', edge='g_green', y=-0.14, back=False); [w.ball((0.02 + 0.04 * s, -0.195, H + 0.035), 0.022, 'g_fel', sides=6, rings=4) for s in (1, -1)]; w.box((0.02, -0.19, H - 0.05), (0.04, 0.014, 0.014), 'g_fel', 'g_fel')
@weapon
def zulian_slicer(w):  # Zulian Slicer: a broad straight steel sword, a gold beak up its middle, square gold quillons turned down
    w.blade([(0.14, .1), (1.02, .1), (1.4, 0)], 'steel', 'bright', core='grey', t=0.032, core_w=0.2); [w.plate(both([(0, 0.08), (0.07, 0.12), (0.045, 0.3), (0, 0.44)]), t=0.02, inset=0.018, col='gold', edge='palegold', y=y) for y in (-0.028, 0.028)]; w.box((0, 0, 0.06), (0.2, 0.05, 0.035), 'gold', 'palegold', bev=0.3); two(lambda s, f: (w.box((0.18 * s, 0, 0.01), (0.032, 0.045, 0.06), 'gold', 'palegold', bev=0.3), w.box((0.13 * s, 0, -0.03), (0.04, 0.04, 0.022), 'gold', 'palegold', bev=0.3))); held(w, 'leather', 'leatherdark', 'gold')
@weapon
def grilek_carver(w):  # Gri'lek's Carver: a jawbone of grey steel, bitten along its edge, thorns down a bone back
    axe_haft(w, 'boneold', 0.72, a='fur', b='leatherdark', metal='bone', r=0.044); w.wrap(0.6, 0.76, 0.056, 'tan', 'leather', turns=3); o = [(-0.06, 0.7), (-0.12, 1.0), (-0.1, 1.3), (0.0, 1.56), (0.2, 1.74), (0.56, 1.76), (0.42, 1.6), (0.44, 1.48), (0.34, 1.42), (0.36, 1.28), (0.27, 1.24), (0.3, 1.08), (0.2, 1.02), (0.24, 0.88), (0.13, 0.82), (0.12, 0.7)]
    w.plate(o, t=0.036, inset=0.045, col=(0xa8a0a0, 'm'), edge='white', cut=lambda x, z: x > 0.16); w.tube([(-0.04, 0, 0.68), (-0.11, 0, 1.0), (-0.09, 0, 1.3), (0.02, 0, 1.56), (0.22, 0, 1.75), (0.6, 0, 1.79)], [0.05, 0.055, 0.052, 0.046, 0.034, 0.004], 'boneold', sides=6); [w.spike((x, 0, z), d, 0.17, 0.034, 'boneold', 'cloth') for x, z, d in ((-0.12, 0.94, (-1, 0, 0.3)), (-0.12, 1.2, (-1, 0, 0.5)), (-0.02, 1.46, (-0.8, 0, 0.8)), (0.16, 1.7, (-0.4, 0, 1)))]
@weapon
def thoughtblighter(w):  # Thoughtblighter: deep blue shards held in gold, black-wound
    cluster_wand(w, 'navy', 'gold', 'palegold', (0x4858ff, 'g'), 'g_ice', 'g_blue'); w.gem((0, -0.045, 0.42), 0.022, 'g_violet', 'gold')
@weapon
def soul_conduit(w):  # Renataki's Soul Conduit: a white blade let into barbed violet, a gold five-sided guard round an amethyst
    P(w, both([(0, 0.18, 1), (0.13, 0.2, 1), (0.08, 0.34), (0.15, 0.44, 1), (0.09, 0.52), (0.12, 0.64, 1), (0.08, 0.8), (0, 1.16, 1)]), 2, t=0.026, inset=0.03, col='purple', edge='lilac'); w.blade([(0.16, .075), (1.0, .06), (1.4, 0)], 'white', 'bright', core='steel', t=0.036, core_w=0.2); w.plate([(0.0, -0.03), (0.13, 0.05), (0.1, 0.2), (0.0, 0.28), (-0.1, 0.2), (-0.13, 0.05)], t=0.05, inset=0.03, col='gold', edge='palegold'); w.gem((0, -0.055, 0.11), 0.05, 'g_violet', 'palegold'); held(w, 'violet', 'soot', 'gold')
@weapon
def pitchfork(w):  # Pitchfork of Madness: three long tines, the middle one gold and burning, blue cord at the neck
    w.haft(-1.0, 1.3, 0.036, 'wood'); w.wrap(1.12, 1.3, 0.046, 'blue', 'navy', turns=4); w.wrap(-0.24, 0.26, 0.042, 'leather', 'leatherdark', turns=8); w.box((0, 0, 1.36), (0.15, 0.045, 0.045), 'bronze', 'gold', bev=0.4)
    two(lambda s, f: P(w, f([(0.08, 1.34, 1), (0.18, 1.32), (0.26, 1.46), (0.24, 1.72), (0.17, 2.12, 1), (0.16, 1.7), (0.15, 1.5), (0.08, 1.42, 1)]), 3, t=0.034, inset=0.028, col='gold', edge='white')); w.blade([(1.4, .04), (1.6, .055), (2.24, 0)], 'copper', 'palegold', core='g_fire', t=0.036, core_w=0.26); w.spike((0, 0, -1.0), (0, 0, -1), 0.14, 0.038, 'bronze', 'gold')
@weapon
def wushoolay_poker(w):  # Wushoolay's Poker: grey steel with violet lightning down it, a square of gold set with an amethyst
    w.blade([(0.16, .075), (0.62, .066), (0.92, 0)], 'grey', 'bright', core='steel', t=0.034, core_w=0.22); [P(w, [(0.0, 0.2, 1), (0.035, 0.34, 1), (0.01, 0.38, 1), (0.045, 0.54, 1), (0.012, 0.56, 1), (0.02, 0.78, 1), (-0.028, 0.52, 1), (0.0, 0.48, 1), (-0.035, 0.34, 1), (-0.006, 0.32, 1)], 1, t=0.012, inset=0.008, col='g_violet', edge='g_white', y=y) for y in (-0.03, 0.03)]
    two(lambda s, f: w.horn([(0.05 * s, 0, 0.06), (0.15 * s, 0, 0.05), (0.19 * s, 0, 0.13)], 0.04, 'gold', 'palegold')); w.plate([(0, -0.04), (0.11, 0.08), (0, 0.2), (-0.11, 0.08)], t=0.06, inset=0.026, col='gold', edge='palegold'); w.gem((0, -0.06, 0.08), 0.05, 'g_violet', 'palegold'); shank(w, 'violet', 'soot', 'gold')
@weapon
def hoodoo_bow(w):  # Hoodoo Hunting Bow: red wood out of a carved troll mask, tusks either side of its chin
    p = limb(0.86, 0.28, 0.24); bow(w, p, [0.044, 0.05, 0.05, 0.046, 0.042, 0.036, 0.03, 0.024, 0.014], [mix((0x9a2c1c, 'c'), (0xc8642a, 'c'), k % 2) for k in range(8)], string='cloth')
    [w.spike((p[i][0] * s, p[i][1] - 0.03, 0), (0.4 * s, -1, 0), 0.1, 0.022, 'bone', 'cloth', sides=4) for i in (4, 6) for s in (1, -1)]
    grip(w, 0.05, 'crimson', 'soot')
    w.box((0.03, -0.06, 0), (0.15, 0.05, 0.085), (0xc87830, 'c'), 'gold', bev=0.5); w.box((0.08, -0.115, 0), (0.026, 0.022, 0.085), (0x8a3a1c, 'c'), 'orange', bev=0.4); w.box((0.02, -0.12, 0), (0.05, 0.026, 0.02), (0xe09a48, 'c'), 'palegold', bev=0.5); w.box((-0.08, -0.105, 0), (0.026, 0.018, 0.05), 'crimson', 'soot', bev=0.3)
    for s in (1, -1): w.ball((0.045, -0.115, 0.045 * s), (0.016, 0.014, 0.024), 'g_fel', sides=6); w.horn([(-0.08, -0.1, 0.055 * s), (-0.1, -0.15, 0.13 * s), (-0.02, -0.18, 0.18 * s)], 0.026, 'bone', 'cloth')
@weapon
def marli_touch(w):  # Mar'li's Touch: a spider's bone hand: a ring of eight little legs round a red glass eye
    w.tube([(0, 0, -0.2), (0.012, 0, 0.0), (-0.012, 0, 0.22), (0, 0, 0.44)], [0.024, 0.03, 0.026, 0.034], 'bone', sides=7); w.wrap(-0.18, 0.1, 0.042, 'crimson', 'soot', turns=6); w.ball((0, 0, -0.22), 0.044, 'gemred', sides=8); H = 0.58; w.band(H, 0.1, 0.05, 'boneold', axis='y', sides=14); w.ball((0, 0, H), (0.08, 0.04, 0.08), 'g_red', sides=10, top=C('g_pink')); around(8, lambda c, s, k: w.horn([(c * 0.09, 0, H + s * 0.09), (c * 0.17, -0.02, H + s * 0.17 + 0.02), (c * 0.19, -0.05, H + s * 0.19 + 0.07)], 0.018, 'bone', 'cloth', sides=5), 0.39)
@weapon
def mandokir_sting(w):  # Mandokir's Sting: two green serpents back to back, jaws at the tips, a string of poison green
    p = limb(0.88, 0.32, 0.24); bow(w, p, [0.046, 0.054, 0.058, 0.056, 0.052, 0.046, 0.042, 0.04, 0.036], [mix((0x4a8a24, 'c'), (0x9ac83a, 'c'), k % 2) for k in range(8)], string='g_fel')
    for s in (1, -1):
        x, y, _ = p[-1]; w.ball(((x + 0.03) * s, y + 0.02, 0), (0.075, 0.05, 0.05), (0x6aa82c, 'c'), sides=8); w.box(((x + 0.1) * s, y + 0.05, 0.014), (0.055, 0.03, 0.014), (0x7ab838, 'c'), 'g_fel', bev=0.4); w.box(((x + 0.09) * s, y + 0.045, -0.02), (0.05, 0.026, 0.012), (0x4a8a24, 'c'), 'tan', bev=0.4)
        [w.ball(((x + 0.05) * s, y + 0.02 + d, 0.036), 0.013, 'g_pink', sides=6, rings=4) for d in (-0.03, 0.03)]; [w.spike((p[i][0] * s, p[i][1] - 0.04, 0), (0.3 * s, -1, 0), 0.08, 0.022, (0x9ac83a, 'c'), 'bone', sides=4) for i in (3, 4, 5, 6)]
    grip(w, 0.052, 'tan', 'leather')
@weapon
def warblade(w):  # Warblade of the Hakkari: a sickle of bright green troll-glass, pierced and scalloped, a violet shine
    P(w, [(-0.05, 0.12, 1), (-0.16, 0.34), (-0.22, 0.66), (-0.14, 0.98), (0.08, 1.24), (0.36, 1.34, 1), (0.2, 1.08), (0.1, 0.86, 1), (0.16, 0.74, 1), (0.07, 0.66), (0.13, 0.52, 1), (0.05, 0.42), (0.09, 0.28, 1), (0.05, 0.12, 1)], 3, t=0.032, inset=0.04, col=(0x2e8a3c, 'm'), edge=(0xc0f0c0, 'm'), cut=lambda x, z: x < 0.02 or z > 1.0)
    [P(w, [(-0.09, 0.4, 1), (-0.14, 0.66), (-0.06, 0.9), (0.08, 1.06, 1), (0.0, 0.8), (-0.03, 0.6)], 3, t=0.012, inset=0.012, col='green', edge='g_green', y=y) for y in (-0.03, 0.03)]; w.gem((-0.08, -0.034, 0.7), 0.026, 'g_pink', 'gold'); w.box((0, 0, 0.08), (0.07, 0.045, 0.05), 'gold', 'palegold', bev=0.3); held(w, 'violet', 'soot', 'gold')
@weapon
def fang_faceless(w):  # Fang of the Faceless: a serpent's jaw in gold scales, its steel lip the edge
    P(w, [(-0.07, 0.03, 1), (-0.1, 0.34), (-0.06, 0.58), (0.06, 0.78), (0.24, 0.9, 1), (0.13, 0.62), (0.03, 0.42), (0.02, 0.3), (0.1, 0.24), (0.24, 0.28, 1), (0.17, 0.12), (0.06, 0.03, 1)], 4, t=0.036, inset=0.036, col='oldgold', edge='white', inner=(0x6a4a1a, 'm'), inner_w=0.014); [w.plate(move([(0, -0.05), (0.03, 0), (0, 0.05), (-0.03, 0)], -0.05 + 0.02 * (k > 2) + 0.05 * (k > 3), 0.26 + 0.1 * k), t=0.05, inset=0.014, col='gold', edge='palegold') for k in range(5)]
    w.gem((0.0, -0.04, 0.14), 0.032, 'g_red', 'gold'); w.horn([(-0.05, 0, 0.1), (-0.14, 0, 0.12), (-0.16, 0, 0.22)], 0.026, 'steel', 'white'); w.band(0.03, 0.055, 0.05, 'gold'); shank(w, 'crimson', 'soot', 'gold')
@weapon
def zinrokh(w):  # Zin'rokh, Destroyer of Worlds: a straight-ended cleaver of sea-blue light, a horned mask for a guard, a swallowtail pommel
    P(w, [(-0.08, 0.26, 1), (-0.1, 0.8), (-0.14, 1.3), (-0.22, 1.72), (-0.3, 1.98, 1), (0.0, 1.92), (0.24, 2.06, 1), (0.2, 1.6), (0.15, 1.2), (0.11, 0.8), (0.08, 0.26, 1)], 3, t=0.04, inset=0.05, col='tealdark', edge='ice', inner=(0x3a9cc0, 'm'), inner_w=0.024); runes(w, (0.7, 1.0, 1.3, 1.6), 'g_ice', y=0.035, s=1.2)
    two(lambda s, f: (P(w, f([(0, 0.02, 1), (0.12, 0.0), (0.2, 0.1), (0.3, 0.08, 1), (0.25, 0.22), (0.12, 0.26), (0.05, 0.4, 1), (0, 0.36, 1)]), 2, t=0.055, inset=0.028, col='teal', edge='ice'), w.ball((0.05 * s, -0.065, 0.2), 0.022, 'g_white', sides=6, rings=4))); w.wrap(-0.46, 0.02, 0.038, 'tealdark', 'soot', turns=9); two(lambda s, f: w.plate(f([(0, -0.46), (0.05, -0.46), (0.17, -0.6), (0.05, -0.56), (0, -0.6)]), t=0.036, inset=0.02, col='teal', edge='ice'))
@weapon
def touch_chaos(w):  # Touch of Chaos: a skeleton's hand closed on a silver star
    w.tube([(0, 0, -0.22), (0.01, 0, 0.1), (0, 0, 0.4)], [0.02, 0.028, 0.034], 'boneold', sides=7); w.wrap(-0.18, 0.08, 0.032, 'violet', 'soot', turns=6); w.box((0, 0, 0.43), (0.06, 0.03, 0.05), 'bone', 'cloth', bev=0.5); H = 0.63
    for a, L in ((-62, 0.9), (-28, 1.05), (0, 1.1), (28, 1.05), (66, 0.85)): r = math.radians(a); d = V((math.sin(r), 0, math.cos(r))); w.horn([V((0, 0.03, 0.45)) + d * 0.02, V((0, 0.045, 0.45)) + d * 0.17 * L, V((0, 0.02, 0.45)) + d * 0.3 * L, V((0, -0.07, 0.45)) + d * 0.36 * L], 0.021, 'bone', 'cloth', sides=5)
    w.plate([(q * math.cos(math.radians(90 + 36 * k)), H + q * math.sin(math.radians(90 + 36 * k))) for k in range(10) for q in ((0.15 if k % 2 == 0 else 0.062),)], t=0.03, inset=0.022, col='steel', edge='white', y=-0.02); w.ball((0, -0.03, H), 0.034, 'g_violet', sides=8)
@weapon
def aegis_blood_god(w):  # Aegis of the Blood God: green plates in a dull violet frame, one diamond over another, orange studs, a fanged skull above
    V1 = (0x5a4a5a, 'c'); V2 = (0xa08a90, 'c'); G = (0x5a7a34, 'c'); o = both([(0, -0.62), (0.24, -0.38), (0.32, -0.24), (0.2, -0.08), (0.44, 0.16), (0.4, 0.3), (0.2, 0.48), (0, 0.52)]); on = face(w, o, V1, G, rim_w=0.14, depth=0.09, rim_edge=V2); lay(w, [(0, -0.36), (-0.17, -0.2), (0, -0.02), (0.17, -0.2)], on, V1, V2, t=0.05, inset=0.035); lay(w, [(0, -0.28), (-0.085, -0.2), (0, -0.11), (0.085, -0.2)], on, 'dark', 'steel', t=0.066, inset=0.018)
    [lay(w, q, on, C(G) * k, 'moss', t=0.03, inset=0.02) for f in ((lambda q: q), flip) for q, k in ((f([(0.03, 0.02), (0.18, -0.02), (0.36, 0.16), (0.2, 0.2), (0.03, 0.16)]), 0.85), (f([(0.04, 0.2), (0.2, 0.23), (0.34, 0.2), (0.32, 0.27), (0.17, 0.4), (0.04, 0.4)]), 1.1))]
    [w.box((x * s, on(x, z) - 0.04, z), (0.03, 0.028, 0.03), 'orange', 'gold', bev=0.6, rot=(0, 0.78, 0)) for s in (1, -1) for x, z in ((0.13, 0.06), (0.24, 0.1), (0.2, -0.3), (0.1, -0.43))]; w.skull((0, on(0, 0.36) - 0.04, 0.36), 0.13, (0x9ac05a, 'c'), 'g_yellow', fangs=True); two(lambda s, f: w.horn([(0.09 * s, -0.08, 0.42), (0.2 * s, -0.1, 0.5), (0.18 * s, -0.1, 0.62)], 0.03, 'bone', 'cloth'))

# ── The Ruins and the Temple of Ahn'Qiraj ─────────────────────────────────────────────────────────────────────────────
@weapon
def sacrificial_dagger(w):  # Qiraji Sacrificial Dagger: a wide leaf of red obsidian, notched at its shoulders, a dark eye in it
    w.plate(both([(0, 0.08), (0.07, 0.09), (0.17, 0.2), (0.12, 0.28), (0.18, 0.4), (0.13, 0.46), (0.16, 0.56), (0.07, 0.72), (0, 0.92)]), t=0.034, inset=0.04, col=(0xd04a20, 'm'), edge=(0xffb070, 'm'), inner=(0x8a2210, 'm'), inner_w=0.014); w.ball((0, -0.026, 0.3), (0.05, 0.022, 0.062), 'gold', sides=10, rings=5); w.ball((0, -0.045, 0.3), (0.028, 0.014, 0.04), 'soot', sides=8, rings=4); w.box((0, 0, 0.04), (0.06, 0.04, 0.04), 'dark', 'steel', bev=0.4); shank(w, 'crimson', 'soot', (0xd04a20, 'm'), size=0.055)
@weapon
def manslayer_qiraji(w):  # Manslayer of the Qiraji: black-green steel in a cross of gold wings, eyes along it, green vapour
    w.blade([(0.18, .07), (0.3, .09), (1.1, .07), (1.42, 0)], (0x2e4a34, 'm'), 'palegold', core='g_green', t=0.034, core_w=0.18); [w.ball((0, -0.022, z), (0.03, 0.02, 0.05), 'oldgold', sides=8, rings=4) for z in (0.42, 0.62, 0.82)]; two(lambda s, f: (P(w, f([(0, 0.0, 1), (0.1, 0.03), (0.22, -0.02), (0.32, 0.06, 1), (0.2, 0.11), (0.12, 0.13), (0.1, 0.28, 1), (0, 0.22, 1)]), 2, t=0.044, inset=0.024, col='oldgold', edge='palegold'), w.spike((0.12 * s, 0, 0.0), (0.7 * s, 0, -1), 0.12, 0.024, 'oldgold', 'palegold'))); w.gem((0, -0.045, 0.1), 0.04, 'g_green', 'gold'); held(w, 'tealdark', 'soot', 'oldgold')
@weapon
def buru_skull(w):  # Buru's Skull Fragment: a jagged star broken off a bug's brow, tan plates in gold seams, laced to its frame
    o = [(0.02, -0.56), (-0.12, -0.2), (-0.4, -0.28), (-0.26, 0.0), (-0.42, 0.24), (-0.3, 0.48), (0.0, 0.42), (0.26, 0.5), (0.3, 0.2), (0.46, 0.02), (0.2, -0.08), (0.3, -0.36), (0.12, -0.24)]; on = face(w, o, 'oldgold', (0x6a4a34, 'c'), rim_w=0.12, depth=0.09, rim_edge='palegold')
    for q, c in (([(-0.27, 0.42), (-0.35, 0.23), (-0.14, 0.12), (-0.03, 0.32)], 'tan'), ([(0.04, 0.33), (0.23, 0.42), (0.23, 0.18), (0.02, 0.1)], 'boneold'), ([(-0.21, 0.01), (-0.28, -0.19), (-0.1, -0.13), (-0.02, 0.04)], 'boneold'), ([(0.06, 0.06), (0.26, 0.14), (0.37, 0.03), (0.13, -0.04)], 'tan'), ([(-0.07, -0.16), (0.02, -0.42), (0.09, -0.2), (0.05, 0.02)], 'tan')): lay(w, q, on, c, 'cloth', t=0.035, inset=0.02)
    [w.band(0, 0.035, 0.05, 'blue', at=(x, z), y=-0.02, axis='x') for x, z in ((-0.36, 0.32), (0.32, 0.26), (0.24, -0.26), (-0.32, -0.2))]
@weapon
def ayamiss_stinger(w):  # Stinger of Ayamiss: a wasp's tail in pink segments, the sting for a blade
    pts = [(0, 0, 0.02), (-0.05, 0, 0.12), (-0.07, 0, 0.23), (-0.05, 0, 0.34), (0.02, 0, 0.44), (0.1, 0, 0.5)]
    for i, (p, r) in enumerate(zip(pts, (0.07, 0.085, 0.09, 0.085, 0.075, 0.06))): w.ball(p, (r, r * 0.85, r), C((0xc84a6a, 'c')) * (1.1 if i % 2 else 0.85), sides=9, rings=6, top=C('g_pink') * 0.8)
    w.horn([(0.12, 0, 0.5), (0.24, 0, 0.56), (0.32, 0, 0.7), (0.32, 0, 0.88)], 0.05, (0x6a2a4a, 'c'), 'cloth'); [w.horn([(p[0] - 0.06, 0, p[2]), (p[0] - 0.13, 0, p[2] + 0.02), (p[0] - 0.15, 0, p[2] + 0.08)], 0.018, (0x6a2a4a, 'c'), 'bone', sides=5) for p in pts[1:4]]; shank(w, 'violet', 'soot', (0xc84a6a, 'c'))
@weapon
def taut_sinew(w):  # Bow of Taut Sinew: black chitin limbs strung with red muscle, thorns where they meet
    p = limb(0.9, 0.34, 0.16); bow(w, p, [0.034, 0.036, 0.034, 0.032, 0.03, 0.026, 0.022, 0.018, 0.012], 'bonedark', string='g_red')
    for s in (1, -1): [w.ball(((p[i][0] + p[i + 1][0]) / 2 * s, (p[i][1] + p[i + 1][1]) / 2, 0), (0.07 - 0.005 * i, 0.05, 0.045), 'red', sides=8, rings=5, top=C('g_red')) for i in (1, 3, 5)]; [w.horn([(p[i][0] * s, p[i][1], 0), ((p[i][0] + 0.03) * s, p[i][1] - 0.09, 0.0), ((p[i][0] + 0.09) * s, p[i][1] - 0.15, 0)], 0.022, 'bonedark', 'bone') for i in (2, 4, 6)]
    grip(w, 0.05, 'crimson', 'soot')
@weapon
def imminent_doom(w):  # Crossbow of Imminent Doom: gilt limbs, blue-white steel at the nock and on the bolt
    pts = xbow(w, 'oldgold', 'gold', 'palegold'); [w.spike(pts[4 if len(pts) > 4 else -1] if s > 0 else (-pts[4][0], *pts[4][1:]), (s, -0.4, 0), 0.14, 0.03, 'blued', 'ice') for s in (1, -1)]
@weapon
def sand_hammer(w):  # Sand Polished Hammer: indigo stone blocks framed in cream
    axe_haft(w, 'wooddark', 1.0, a='navy', b='soot', metal='dark', r=0.044); H = 1.22; S = (0x4a4670, 'c'); T = 'cloth'
    for s in (1, -1): w.box((0.165 * s, 0, H), (0.09, 0.118, 0.14), T, 'white', bev=0.15); w.box((0.165 * s, 0, H), (0.07, 0.126, 0.118), S, S, bev=0.1); w.box((0.2 * s, 0, H), (0.064, 0.098, 0.118), S, S, bev=0.1)
    w.box((0, 0, H), (0.085, 0.078, 0.092), S, T, bev=0.25); [w.box((0, 0, z), (0.075, 0.07, 0.04), S, T, bev=0.4) for z in (1.0, 0.9)]
@weapon
def staff_ruins(w):  # Staff of the Ruins: violet chitin, three horned prongs about a lit crystal
    w.tube([(0, 0, -0.85), (0.01, 0, -0.3), (-0.01, 0, 0.3), (0, 0, 0.9)], [0.034, 0.036, 0.034, 0.045], [[C('violet') * k for k in (1.1, 0.75, 1.25, 0.8, 1.0, 0.7)]] * 3, sides=6); [w.ball((0, 0, z), (0.056, 0.056, 0.05), 'purple', sides=7, top=C('lilac')) for z in (-0.8, -0.62, 0.42, 0.62, 0.8)]; w.wrap(-0.16, 0.24, 0.042, 'teal', 'soot', turns=6); w.ball((0, 0, 0.98), (0.09, 0.09, 0.09), 'purple', sides=8, top=C('lilac'))
    claws(w, 1.0, 3, 0.2, 0.46, 0.046, 'purple', 'lilac', turn=0.7); two(lambda s, f: w.horn([(0.05 * s, 0, 0.94), (0.18 * s, 0, 0.88), (0.24 * s, 0, 0.98)], 0.034, 'purple', 'lilac')); w.crystal((0, 0, 1.04), (0, 0, 1), 0.42, 0.06, 'g_pink', 'g_white'); w.spike((0, 0, -0.85), (0, 0, -1), 0.16, 0.05, 'purple', 'lilac')
@weapon
def hammer_jizhi(w):  # Hammer of Ji'zhi: a black bug's husk for a head, gold wires over it, a hooked face hanging
    axe_haft(w, 'boneold', 1.0, a='fur', b='violet', metal='gold', r=0.042); H = 1.2; w.ball((0, 0, H), (0.27, 0.19, 0.18), 'black', sides=10, rings=7, top=C('dark'))
    [w.tube([(x * 1.05, 0.19 * math.cos(a) * math.sqrt(1 - (x / 0.28) ** 2), H + 0.185 * math.sin(a) * math.sqrt(1 - (x / 0.28) ** 2)) for a in [j * math.pi / 5 for j in range(11)]], 0.018, 'palegold', sides=5) for x in (-0.17, 0.0, 0.17)]; two(lambda s, f: (w.spike((0.25 * s, 0, H), (s, 0, 0), 0.17, 0.08, 'dark', 'gold'), w.horn([(0.18 * s, 0, H + 0.1), (0.26 * s, 0, H + 0.22), (0.2 * s, 0, H + 0.32)], 0.034, 'boneold', 'cloth'))); w.skull((0, -0.17, H), 0.085, 'gold', 'g_red', jaw=False)
@weapon
def qiraji_prophets(w):  # Staff of the Qiraji Prophets: purple chitin, two pale mandibles nearly closed, red eyes at head and foot
    w.haft(-0.75, 0.9, 0.034, (0x4a2050, 'c')); [w.ball((0, 0, z), (0.062, 0.062, 0.05), 'purple', sides=7) for z in (-0.68, -0.4, 0.5, 0.78)]; w.wrap(-0.16, 0.26, 0.04, 'violet', 'soot', turns=6); w.ball((0, 0, 1.0), (0.1, 0.08, 0.13), 'purple', sides=8, top=C('lilac')); w.gem((0, -0.075, 1.0), 0.032, 'g_red', 'oldgold')
    two(lambda s, f: P(w, f([(0.02, 1.06, 1), (0.16, 1.1), (0.27, 1.26), (0.25, 1.46), (0.08, 1.6, 1), (0.17, 1.44), (0.17, 1.28), (0.02, 1.2, 1)]), 4, t=0.04, inset=0.03, col='boneold', edge='cloth')); two(lambda s, f: w.plate(f([(0.0, -0.74), (0.14, -0.9), (0.1, -0.74), (0.12, -0.62), (0.0, -0.64)]), t=0.036, inset=0.02, col='purple', edge='lilac')); w.gem((0, -0.05, -0.7), 0.024, 'g_red', 'oldgold')
@weapon
def qiraji_wand(w):  # Wand of Qiraji Nobility: rose crystal in olive-gold chitin prongs
    cluster_wand(w, 'leatherdark', (0x8a8a2c, 'm'), 'palegold', (0xff4a78, 'g'), 'g_white', 'g_pink')
@weapon
def qiraji_ripper(w):  # Ancient Qiraji Ripper: a closed bud of black-gold husks, a green stone up its middle, violet inside
    P(w, both([(0, 0.1, 1), (0.08, 0.12), (0.13, 0.34), (0.19, 0.42, 1), (0.13, 0.56), (0.17, 0.72, 1), (0.1, 0.88), (0.05, 1.12), (0, 1.38, 1)]), 2, t=0.038, inset=0.038, col='black', edge='palegold', inner=(0x3a2a4a, 'm'), inner_w=0.014); [w.plate(both([(0, 0.62), (0.05, 0.74), (0, 1.04)]), t=0.018, inset=0.012, col='g_green', edge='gold', y=y) for y in (-0.036, 0.036)]; [w.plate(both([(0, 0.18), (0.05, 0.3), (0.045, 0.46), (0, 0.58)]), t=0.016, inset=0.014, col='g_violet', edge='purple', y=y) for y in (-0.036, 0.036)]
    around(5, lambda c, s, k: w.horn([(c * 0.05, s * 0.04, 0.06), (c * 0.13, s * 0.09, 0.02), (c * 0.15, s * 0.1, -0.09)], 0.022, 'dark', 'steel', sides=5)); held(w, 'violet', 'soot', 'gold')

@weapon
def silithid_femur(w):  # Sharpened Silithid Femur: a bug's thigh in olive shell, a fringe of grey spines for an edge
    w.tube([(0, 0, 0.04), (-0.04, 0, 0.2), (-0.06, 0, 0.45), (-0.03, 0, 0.7), (0.06, 0, 0.92), (0.2, 0, 1.1)], [0.05, 0.075, 0.08, 0.07, 0.05, 0.0], [[C((0x8a8a3a, 'c')) * k for k in (1.1, 0.8, 1.2, 0.85, 1.05, 0.75)]] * 5, sides=6, squash=0.7)
    [w.plate(move([(-0.04, -0.07), (0.17 - 0.012 * k, -0.02), (0.13 - 0.01 * k, 0.03), (-0.04, 0.07)], [0.0, -0.01, -0.01, 0.0, 0.03, 0.08, 0.15][k], 0.16 + 0.135 * k), t=0.03, inset=0.02, col='stonelight', edge='white') for k in range(7)]; [w.spike((x, 0, z), (-1, 0, 0.6), 0.1, 0.026, 'green', 'bone', sides=4) for x, z in ((-0.09, 0.22), (-0.12, 0.42), (-0.1, 0.62), (-0.03, 0.8))]; w.ball((0, 0, 0.04), (0.08, 0.06, 0.06), 'moss', sides=8); held(w, 'boneold', 'bonedark', 'moss')
@weapon
def huhuran_stinger(w):  # Huhuran's Stinger: a bow of rose-red wasp shell, segment on segment, a scarlet string
    p = limb(0.9, 0.34, 0.2); bow(w, p, [0.05, 0.056, 0.058, 0.054, 0.05, 0.044, 0.036, 0.028, 0.016], [mix((0x9a2448, 'c'), (0xe07a8a, 'c'), k % 2) for k in range(8)], string='g_red')
    for s in (1, -1): [w.ball((p[i][0] * s, p[i][1], 0), (0.065 - 0.004 * i, 0.075 - 0.005 * i, 0.07 - 0.005 * i), (0xc84460, 'c'), sides=8, rings=5, top=C((0xf0a0a8, 'c'))) for i in (1, 2, 3, 4, 5)]; [w.horn([(p[i][0] * s, p[i][1] - 0.03, 0), ((p[i][0] + 0.04) * s, p[i][1] - 0.13, 0), ((p[i][0] + 0.11) * s, p[i][1] - 0.17, 0)], 0.024, 'crimson', 'cloth', sides=5) for i in (2, 4)]
    grip(w, 0.05, 'leatherdark', 'soot')
@weapon
def kalimdors_revenge(w):  # Kalimdor's Revenge: black shell with fire inside, pale edges, claws clasping the hilt
    P(w, both([(0, 0.18, 1), (0.1, 0.2, 1), (0.13, 0.5), (0.11, 0.9), (0.16, 1.3), (0.2, 1.52, 1), (0.13, 1.62), (0.1, 1.82), (0, 2.0, 1)]), 2, t=0.04, inset=0.04, col='black', edge='white'); [P(w, both([(0, 0.3, 1), (0.05, 0.5), (0.045, 0.95), (0.08, 1.34), (0, 1.8, 1)]), 2, t=0.012, inset=0.014, col='g_fire', edge='g_red', y=y) for y in (-0.036, 0.036)]; [w.ball((0, -0.045, z), (0.045, 0.02, 0.05), 'black', sides=6) for z in (0.62, 0.9, 1.2)]
    two(lambda s, f: (w.horn([(0.04 * s, 0, 0.08), (0.18 * s, 0, 0.08), (0.24 * s, 0, 0.22), (0.17 * s, 0, 0.38)], 0.046, 'dark', 'bone'), w.horn([(0.04 * s, 0, 0.02), (0.15 * s, 0, -0.03), (0.21 * s, 0, 0.03)], 0.03, 'dark', 'bone'))); w.ball((0, 0, 0.1), (0.09, 0.07, 0.09), 'dark', sides=8); w.gem((0, -0.065, 0.1), 0.034, 'g_fire', 'oldgold'); long(w, 'emberred', 'soot', 'dark')
@weapon
def wormscale(w):  # Wormscale Blocker: a silithid worm's hide, ragged green scales hung in rows
    o = both([(0, -0.58), (0.2, -0.42), (0.34, -0.12), (0.38, 0.22), (0.3, 0.44), (0, 0.52)]); on = face(w, o, 'tealdark', 'moss', rim_w=0.07, depth=0.1, rim_edge='moss'); T = [(0x7a9a4a, 'c'), (0x5a8a4a, 'c'), (0x4a7a5a, 'c'), (0x9ab05a, 'c')]
    for i, (z, n) in enumerate(((0.32, 4), (0.18, 5), (0.04, 5), (-0.1, 4), (-0.24, 3), (-0.38, 2))): [lay(w, move([(-0.01, -0.13), (0.03, -0.09), (0.05, -0.11), (0.075, -0.02), (0.07, 0.08), (-0.07, 0.08), (-0.075, -0.03), (-0.04, -0.08)], (k - (n - 1) / 2) * 0.135, z), on, T[(k * 2 + i) % 4], 'bone', t=0.03 + 0.006 * (6 - i), inset=0.013) for k in range(n)]
@weapon
def dark_edge(w):  # Dark Edge of Insanity: an old god's eye staring out of raw red flesh, two steel crescents grown from it
    w.tube([(0, 0, -0.6), (0.015, 0, -0.1), (-0.015, 0, 0.4), (0, 0, 0.92)], [0.038, 0.044, 0.046, 0.066], [[C((0x9a2a3a, 'c')) * k for k in (1.15, 0.7, 1.2, 0.8, 1.05, 0.7)]] * 3, sides=6); w.wrap(-0.44, 0.0, 0.052, 'purple', 'soot', turns=7); w.ball((0, 0, -0.63), 0.06, 'dark', sides=7); H = 1.12
    for s in (1, -1): P(w, (lambda o: o if s > 0 else turn(o))([(0.08, H + 0.14, 1), (0.28, H + 0.2), (0.34, H + 0.42), (0.22, H + 0.62, 1), (0.52, H + 0.46), (0.64, H + 0.12), (0.6, H - 0.22), (0.4, H - 0.5, 1), (0.42, H - 0.24), (0.28, H - 0.14), (0.08, H - 0.12, 1)]), 4, t=0.036, inset=0.12, col=(0x3a2050, 'c'), edge='bright', cut=lambda x, z: abs(x) > 0.34 or abs(z - H) > 0.36)
    [w.tube([(0.1 * s, 0, H + z), (0.24 * s, 0, H + 1.5 * z), (0.4 * s, 0, H + 2.4 * z)], [0.05, 0.028, 0.008], (0xb03448, 'c'), sides=5) for s in (1, -1) for z in (-0.08, 0.0, 0.09)]; w.ball((0, 0, H), (0.17, 0.12, 0.17), (0xa83040, 'c'), sides=10, rings=7); [w.ball((0, -0.075 * d, H), (0.1, 0.07, 0.1), 'g_yellow', sides=10) for d in (1, -1)]; [w.ball((0, -0.14 * d, H), (0.026, 0.016, 0.065), 'soot', sides=6) for d in (1, -1)]; [w.spike((0.1 * k, 0, H + 0.15), (0.4 * k, 0, 1), 0.14, 0.03, (0xa83040, 'c'), 'bone') for k in (-1, 0, 1)]
@weapon
def deaths_sting(w):  # Death's Sting: two steel needles out of an orange claw, violet mist between
    w.haft(0.0, 0.3, 0.05, (0xb0501e, 'c')); two(lambda s, f: (w.blade([(0.26, .024), (0.4, .034), (0.9 if s > 0 else 0.8, 0)], 'grey', 'bright', t=0.026, bend=lambda z: 0.055 * s * (1 + 0.6 * math.sin((z - 0.26) * 3.2))), w.horn([(0.04 * s, 0, 0.16), (0.13 * s, 0, 0.22), (0.13 * s, 0, 0.36)], 0.036, (0xb0501e, 'c'), 'orange'), w.horn([(0.04 * s, 0, 0.05), (0.12 * s, 0, 0.05), (0.16 * s, 0, 0.14)], 0.028, (0xb0501e, 'c'), 'orange')))
    w.ball((0, 0, 0.2), (0.075, 0.06, 0.09), (0xb0501e, 'c'), sides=8); w.crystal((0, 0, 0.24), (0, 0, 1), 0.34, 0.03, 'g_violet', 'g_pink'); shank(w, 'violet', 'soot', (0xb0501e, 'c'))
@weapon
def false_prophet(w):  # Scepter of the False Prophet: a blue-steel star of a mace, an eye caged in it, two black pincers beyond
    w.haft(-0.3, 0.52, 0.034, 'blued'); held(w, 'navy', 'soot', 'blued'); [w.band(z, 0.046, 0.05, 'steel') for z in (0.1, 0.48)]; H = 0.7; w.plate([(q * math.cos(math.radians(22.5 * k)), H + q * math.sin(math.radians(22.5 * k))) for k in range(16) for q in ((0.24 if k % 2 == 0 else 0.145),)], t=0.05, inset=0.03, col='blued', edge='bright'); w.ball((0, 0, H), (0.12, 0.1, 0.12), 'steel', sides=10); [w.gem((0, -0.09 * d, H), 0.055, 'g_yellow', 'gold') if d > 0 else w.ball((0, 0.09, H), 0.05, 'g_yellow') for d in (1, -1)]
    around(4, lambda c, s, k: w.spike((c * 0.1, s * 0.08, H), (c, s, 0), 0.16, 0.045, 'steel', 'bright', sides=4), 0.78); two(lambda s, f: w.horn([(0.06 * s, 0, H + 0.12), (0.2 * s, 0, H + 0.28), (0.17 * s, 0, H + 0.46), (0.03 * s, 0, H + 0.52)], 0.05, 'black', 'blued'))

# ── Naxxramas ─────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def widows_remorse(w):  # Widow's Remorse: pale green-gold steel that widens to its point, a small skull at the hilt
    P(w, both([(0, 0.14, 1), (0.065, 0.16, 1), (0.07, 0.6), (0.1, 1.02), (0.125, 1.14, 1), (0, 1.44, 1)]), 2, t=0.03, inset=0.032, col=(0x8a8a50, 'm'), edge=(0xf0f0c8, 'm'), inner=(0x5a5a30, 'm'), inner_w=0.012); runes(w, (0.4, 0.62, 0.84), 'palegold', y=0.026, s=0.8)
    two(lambda s, f: P(w, f([(0, 0.02, 1), (0.1, 0.03), (0.21, -0.02, 1), (0.19, 0.1), (0.24, 0.2, 1), (0.1, 0.14), (0, 0.16, 1)]), 2, t=0.04, inset=0.02, col=(0x8a8a50, 'm'), edge='palegold')); w.skull((0, -0.03, 0.1), 0.06, 'bone', 'g_green', jaw=False); held(w, 'moss', 'soot', 'oldgold')
@weapon
def widows_embrace(w):  # The Widow's Embrace: a gold spade of a mace, a spider stamped on its face
    w.haft(-0.3, 0.6, 0.034, 'oldgold'); held(w, 'leather', 'leatherdark', 'gold'); w.box((0, 0, 0.58), (0.075, 0.06, 0.07), 'gold', 'palegold', bev=0.3); H = 0.84; w.plate(move([(-0.1, -0.2), (0.1, -0.2), (0.27, -0.02), (0.25, 0.1), (0.0, 0.27), (-0.25, 0.1), (-0.27, -0.02)], z=H), t=0.1, inset=0.045, col='gold', edge='palegold', inner='oldgold', inner_w=0.03, eth=0.05)
    for d in (1, -1): w.ball((0, -0.095 * d, H + 0.04), (0.06, 0.035, 0.07), 'palegold', sides=9); w.ball((0, -0.1 * d, H - 0.06), (0.036, 0.03, 0.04), 'palegold', sides=8); [w.tube([(0.03 * s, -0.095 * d, H - 0.02), (0.11 * s, -0.115 * d, H + z * 0.6 + 0.02), (0.16 * s, -0.09 * d, H + z)], [0.014, 0.012, 0.005], 'palegold', sides=4) for s in (1, -1) for z in (0.13, 0.05, -0.05, -0.12)]
@weapon
def maexxna_fang(w):  # Maexxna's Fang: a violet-black fang, saw-toothed down its edge, a spider's grip round the hilt
    P(w, [(-0.06, 0.08, 1), (-0.1, 0.3), (-0.08, 0.52), (0.04, 0.76), (0.24, 0.94, 1), (0.17, 0.72, 1), (0.2, 0.64, 1), (0.1, 0.57, 1), (0.14, 0.48, 1), (0.05, 0.42, 1), (0.1, 0.33, 1), (0.04, 0.27, 1), (0.05, 0.08, 1)], 3, t=0.036, inset=0.034, col=(0x3a2a48, 'm'), edge=(0xc0a8c8, 'm'), inner='purple', inner_w=0.012); two(lambda s, f: (w.horn([(0.03 * s, 0, 0.07), (0.13 * s, 0, 0.1), (0.16 * s, 0, 0.22)], 0.028, 'black', 'lilac', sides=5), w.horn([(0.03 * s, 0, 0.03), (0.13 * s, 0, 0.0), (0.18 * s, 0, 0.06)], 0.022, 'black', 'lilac', sides=5))); w.gem((0, -0.04, 0.08), 0.03, 'g_violet', 'dark'); shank(w, 'violet', 'soot', 'black')
@weapon
def wraith_blade(w):  # Wraith Blade: a hooked sword in violet light, spurs along its back, pale at the edge
    P(w, [(-0.06, 0.12, 1), (-0.12, 0.3, 1), (-0.08, 0.42), (-0.14, 0.6, 1), (-0.07, 0.72), (-0.08, 0.92, 1), (0.06, 1.1), (0.32, 1.3, 1), (0.26, 1.0), (0.17, 0.74), (0.12, 0.44), (0.06, 0.12, 1)], 3, t=0.032, inset=0.042, col='g_violet', edge='white', inner='purple', inner_w=0.016, cut=lambda x, z: x > 0.04)
    two(lambda s, f: w.horn([(0.03 * s, 0, 0.08), (0.14 * s, 0, 0.05), (0.21 * s, 0, 0.13), (0.18 * s, 0, 0.24)], 0.036, 'violetsteel', 'ice')); w.gem((0, -0.045, 0.08), 0.034, 'g_pink', 'violetsteel'); held(w, 'navy', 'soot', 'violetsteel')
@weapon
def severance(w):  # Severance: a flayed fan of an axe, pink steel in four long points, a bent brown haft
    w.tube([(0, 0, -0.6), (0.025, 0, -0.1), (-0.02, 0, 0.5), (0.0, 0, 1.3), (0.02, 0, 1.56)], [0.036, 0.042, 0.042, 0.04, 0.0], [[C('fur') * k for k in (1.1, 0.75, 1.2, 0.8, 1.05, 0.7)]] * 4, sides=6); w.wrap(-0.42, 0.0, 0.05, 'leather', 'leatherdark', turns=7); w.pommel(-0.62, 0.055, 'bronze'); [w.band(z, 0.052, 0.07, 'dark') for z in (0.78, 1.26)]
    w.plate([(0.03, 1.28), (0.2, 1.34), (0.4, 1.58), (0.38, 1.32), (0.62, 1.38), (0.46, 1.14), (0.66, 0.98), (0.42, 0.94), (0.48, 0.68), (0.26, 0.82), (0.12, 0.62), (0.12, 0.8), (0.03, 0.8)], t=0.036, inset=0.055, col=(0x8a4a54, 'm'), edge=(0xf0c8c0, 'm'), inner=(0x5a2630, 'm'), inner_w=0.016); w.plate([(-0.03, 1.22), (-0.2, 1.3), (-0.3, 1.18), (-0.18, 1.12), (-0.24, 0.98), (-0.03, 1.02)], t=0.032, inset=0.03, col=(0x8a4a54, 'm'), edge=(0xf0c8c0, 'm'))
@weapon
def plague_bearer(w):  # The Plague Bearer: a coffin lid in cold iron, a green jar of plague let into it
    o = both([(0, -0.6), (0.2, -0.6), (0.38, 0.12), (0.26, 0.5), (0, 0.5)]); on = face(w, o, (0x5a6a78, 'm'), (0x4a3a34, 'c'), rim_w=0.13, depth=0.1, rim_edge='steel'); [lay(w, [(x - 0.055, -0.46), (x - 0.055, 0.36), (x + 0.055, 0.36), (x + 0.055, -0.46)][::-1], on, C('wooddark') * k, 'leather', t=0.02, inset=0.014) for x, k in ((-0.12, 1.0), (0.0, 1.25), (0.12, 0.9))]
    w.ball((0, on(0, 0) - 0.05, 0.0), (0.12, 0.09, 0.15), 'g_green', sides=10, rings=7, top=C('g_fel')); [w.band(z, 0.1, 0.05, 'grey', y=on(0, 0) - 0.03, sides=10) for z in (0.17, -0.17)]; w.box((0, on(0, 0.26) - 0.03, 0.27), (0.06, 0.05, 0.05), 'grey', 'steel', bev=0.4); studs(w, [(0.3, 0.2), (-0.3, 0.2), (0.22, 0.42), (-0.22, 0.42), (0.16, -0.54), (-0.16, -0.54)], 'bright', 0.024, -0.06)
def flesh_wand(w, a, hot, hook, up):
    """A fist of raw red flesh, hooks curling out of it (inv_wand_1h_stratholme's shape)."""
    w.tube([(0, 0, -0.2), (0.015, 0, 0.05), (0, 0, 0.3), (0, 0, 0.42)], [0.026, 0.032, 0.036, 0.06], [[C((0x7a2420, 'c')) * k for k in (1.15, 0.7, 1.2, 0.8, 1.0)]] * 3, sides=5); w.wrap(-0.16, 0.08, 0.04, a, 'soot', turns=5); w.ball((0, 0, 0.48), (0.09, 0.08, 0.1), (0xa0302a, 'c'), sides=8, top=C(hot)); w.crystal((0, 0, 0.5), (0, 0, 1), up, 0.042, hot, 'g_yellow')
    [w.horn([(0.05 * s, y, 0.44), (0.17 * s, y, 0.48), (0.2 * s, y, 0.62), (0.11 * s, y, 0.74)], 0.034, (0xa0302a, 'c'), hook) for s in (1, -1) for y in (-0.03, 0.03)[:1 if s > 0 else 2]]; w.horn([(0, 0, -0.18), (0.05, 0, -0.26), (0.12, 0, -0.27)], 0.026, (0x7a2420, 'c'), hook)
@weapon
def wand_fates(w):  # Wand of Fates: raw red, hooked in bone, an ember at the heart
    flesh_wand(w, 'leatherdark', 'g_fire', 'bone', 0.34)
@weapon
def midnight_haze(w):  # Midnight Haze: a black hilt of stub claws, a violet blade with a line of light down it
    P(w, both([(0, 0.12, 1), (0.08, 0.14, 1), (0.05, 0.26), (0.09, 0.34, 1), (0.055, 0.46), (0.07, 0.62), (0, 0.92, 1)]), 2, t=0.03, inset=0.028, col='purple', edge='lilac', inner='g_pink', inner_w=0.01); two(lambda s, f: (w.horn([(0.02 * s, 0, 0.06), (0.13 * s, 0, 0.06), (0.16 * s, 0, 0.17)], 0.04, 'dark', 'boneold', sides=5), w.horn([(0.03 * s, 0, 0.03), (0.12 * s, 0, -0.04), (0.18 * s, 0, -0.02)], 0.028, 'dark', 'boneold', sides=5))); w.gem((0, -0.045, 0.06), 0.03, 'g_pink', 'dark'); shank(w, 'violet', 'soot', 'dark')
@weapon
def end_dreams(w):  # The End of Dreams: a black spiked helm of a mace, a violet fire where the face was
    w.haft(-0.3, 0.6, 0.034, 'dark'); held(w, 'violet', 'soot', 'dark'); w.band(0.56, 0.055, 0.08, 'grey'); H = 0.78; w.ball((0, 0, H), (0.16, 0.15, 0.18), 'dark', sides=9, rings=7, top=C('grey')); w.ball((0, -0.09, H - 0.02), (0.085, 0.075, 0.09), 'g_violet', sides=8); w.box((0, -0.165, H + 0.0), (0.018, 0.014, 0.1), 'grey', 'steel')
    [w.horn([(0.12 * s, 0, H + z), (0.25 * s, 0, H + z + 0.03), (0.29 * s, 0, H + z + 0.17)], 0.05, 'dark', 'steel', sides=6) for s in (1, -1) for z in (0.08, -0.08)]; w.spike((0, 0, H + 0.14), (0, 0, 1), 0.22, 0.055, 'dark', 'steel'); two(lambda s, f: w.spike((0.08 * s, 0, H + 0.13), (0.5 * s, 0, 1), 0.16, 0.04, 'dark', 'steel')); w.spike((0, 0.13, H), (0, 1, 0.3), 0.17, 0.05, 'dark', 'steel')
@weapon
def unholy_claymore(w):  # Claymore of Unholy Might: three rings of violet fire cut through a great flat blade
    o = [(-0.11, 0.22), (-0.13, 1.1), (-0.19, 1.86), (-0.06, 1.8), (0.0, 1.9), (0.06, 1.8), (0.19, 1.86), (0.13, 1.1), (0.11, 0.22)]; w.plate(o, t=0.04, inset=0.036, col='violetsteel', edge='white', inner='purple', inner_w=0.02)
    for z, r in ((0.56, 0.075), (0.98, 0.09), (1.42, 0.105)): w.band(z, r + 0.02, 0.1, 'steel', axis='y', sides=14); w.ball((0, 0, z), (r, 0.062, r), 'g_pink', sides=12, rings=5, top=C('g_white'))
    [w.box((0, 0, z), (0.018, 0.045, 0.1), 'g_violet', 'g_pink') for z in (0.36, 0.77, 1.2, 1.63)]; two(lambda s, f: P(w, f([(0, 0.02, 1), (0.13, 0.02), (0.27, -0.06, 1), (0.25, 0.1), (0.3, 0.22, 1), (0.14, 0.2), (0, 0.24, 1)]), 2, t=0.055, inset=0.028, col='violetsteel', edge='ice')); w.gem((0, -0.058, 0.12), 0.042, 'g_violet', 'steel'); long(w, 'violet', 'soot', 'violetsteel')
@weapon
def deaths_bargain(w):  # Death's Bargain: a dark arched tomb of a shield, four green faces in its windows
    o = both([(0, -0.5), (0.32, -0.5), (0.35, 0.1), (0.4, 0.2), (0.28, 0.42), (0.1, 0.52), (0, 0.6)]); on = face(w, o, 'tealdark', (0x1e3a30, 'c'), rim_w=0.13, depth=0.1, rim_edge=(0x5a9a80, 'm'))
    for s in (1, -1):
        for z in (0.16, -0.2): y = on(0.12, z); lay(w, move(smooth([(0, -0.15, 1), (0.085, -0.1), (0.1, 0.06), (0, 0.15), (-0.1, 0.06), (-0.085, -0.1)], 2, closed=True), 0.115 * s, z), on, 'g_green', (0x5a9a80, 'm'), t=0.03, inset=0.02); [w.ball((0.115 * s + 0.035 * d, y - 0.035, z + 0.03), (0.02, 0.012, 0.026), 'soot', sides=6, rings=4) for d in (1, -1)]; w.ball((0.115 * s, y - 0.032, z - 0.06), (0.02, 0.012, 0.032), 'soot', sides=6, rings=4)
    w.skull((0, on(0, 0.4) - 0.03, 0.44), 0.075, (0x7ab09a, 'c'), 'g_green', jaw=False)
@weapon
def spire_twilight(w):  # Spire of Twilight: a gold moon lying on its back on a banded gold rod, blue between
    shaft(w, 'gold', 1.06, (-0.7, -0.26, 0.34, 0.6, 0.84), 'navy', 'blue', 'navy', foot='navy', r=0.038); [w.band(z, 0.045, 0.03, 'palegold') for z in (0.4, 0.66, 0.9, 1.04)]; w.box((0, 0, 1.1), (0.06, 0.05, 0.05), 'gold', 'palegold', bev=0.4)
    P(w, [(-0.06, 1.12, 1), (-0.22, 1.26), (-0.31, 1.46), (-0.26, 1.74, 1), (-0.2, 1.52), (-0.04, 1.4), (0.14, 1.44), (0.3, 1.62, 1), (0.28, 1.36), (0.16, 1.18), (0.06, 1.12, 1)], 4, t=0.06, inset=0.045, col='gold', edge='palegold'); w.ball((0.02, 0, 1.6), 0.065, 'g_ice', sides=9, top=C('g_white')); w.gem((0, -0.06, 1.26), 0.034, 'g_blue', 'palegold')
@weapon
def castigator(w):  # The Castigator: a coffin-iron axe, broad beaks fore and aft, pale edges, a red light behind
    w.haft(-0.3, 0.9, 0.034, 'fur'); held(w, 'crimson', 'soot', 'dark', r=0.038); w.box((0, 0, 0.78), (0.06, 0.05, 0.15), 'dark', 'grey', bev=0.4)
    for s, k in ((1, 1.0), (-1, 0.72)): w.plate((lambda o: o if s > 0 else flip(o))([(0.04 * k, 0.92), (0.2 * k, 1.12), (0.27 * k, 1.0), (0.44 * k, 0.92), (0.36 * k, 0.76), (0.43 * k, 0.56), (0.25 * k, 0.56), (0.16 * k, 0.44), (0.04 * k, 0.66)]), t=0.034, inset=0.045, col=(0x5a4048, 'm'), edge=(0xe8d0d0, 'm'), inner='crimson', inner_w=0.014)
    w.spike((0, 0, 0.9), (0, 0, 1), 0.26, 0.05, (0x5a4048, 'm'), (0xe8d0d0, 'm'), sides=4); two(lambda s, f: w.spike((0.04 * s, 0, 0.92), (0.45 * s, 0, 1), 0.17, 0.03, (0x5a4048, 'm'), (0xe8d0d0, 'm'), sides=4)); w.gem((0, -0.05, 0.79), 0.036, 'g_red', 'dark')
@weapon
def iblis(w):  # Iblis, Blade of the Fallen Seraph: a dusk-blue falchion with swirls in its steel, a gold sunburst hilt
    P(w, [(-0.055, 0.14, 1), (-0.08, 0.5), (-0.07, 0.86), (0.06, 1.14), (0.3, 1.36, 1), (0.27, 1.06), (0.21, 0.76), (0.15, 0.46), (0.12, 0.32, 1), (0.06, 0.14, 1)], 4, t=0.032, inset=0.04, col='blued', edge='bright', inner='navy', inner_w=0.012, cut=lambda x, z: x > 0.06); [w.tube([(x + r * math.cos(a), y, z + r * math.sin(a)) for a, r in [(j * 0.9, 0.006 + 0.006 * j) for j in range(8)]], 0.007, 'ice', sides=4) for x, z in ((0.03, 0.44), (0.05, 0.68), (0.1, 0.92)) for y in (-0.026, 0.026)]
    w.ball((0, 0, 0.08), (0.085, 0.055, 0.085), 'gold', sides=10); w.gem((0, -0.052, 0.08), 0.04, 'g_red', 'palegold'); around(8, lambda c, s, k: w.spike((0.07 * c, 0, 0.08 + 0.07 * s), (c, 0, s), 0.09, 0.024, 'gold', 'palegold', sides=4), 0.39); held(w, 'navy', 'soot', 'gold')
@weapon
def whispering_dead(w):  # Wand of the Whispering Dead: the same raw red, violet-wound, a cold flame at its heart
    flesh_wand(w, 'violet', 'g_red', 'cloth', 0.26); w.skull((0, -0.07, 0.48), 0.05, 'bone', 'g_fire', jaw=False)
@weapon
def corrupted_ashbringer(w):  # Corrupted Ashbringer: a slab of dull steel, green runes, a green skull burning near the tip, a bronze cross of a hilt
    w.plate([(-0.12, 0.24), (-0.13, 1.3), (-0.2, 1.36), (-0.2, 1.62), (0.0, 2.06), (0.2, 1.62), (0.2, 1.36), (0.13, 1.3), (0.12, 0.24)], t=0.04, inset=0.055, col=(0x5a6054, 'm'), edge='bright', inner=(0x2e3a2e, 'm'), inner_w=0.02); runes(w, (0.46, 0.68, 0.9, 1.12), 'g_green', y=0.036, s=1.25)
    [w.ball((0, 0.03 * d, 1.5), (0.13, 0.02, 0.15), 'g_green', sides=12, rings=5) for d in (1, -1)]; w.skull((0, -0.05, 1.5), 0.1, (0xd0f0b8, 'c'), 'soot'); w.skull((0, 0.05, 1.5), 0.1, (0xd0f0b8, 'c'), 'soot', rot=math.pi)
    w.box((0, 0, 0.17), (0.17, 0.065, 0.06), 'bronze', 'gold', bev=0.3); two(lambda s, f: P(w, f([(0.12, 0.12, 1), (0.22, 0.1), (0.28, 0.2), (0.27, 0.46, 1), (0.2, 0.36), (0.18, 0.24), (0.12, 0.23, 1)]), 2, t=0.055, inset=0.022, col='bronze', edge='gold')); w.gem((0, -0.065, 0.17), 0.036, 'g_green', 'gold'); w.wrap(-0.46, 0.1, 0.04, 'crimson', 'soot', turns=9); w.box((0, 0, -0.51), (0.06, 0.05, 0.05), 'bronze', 'gold', bev=0.4)
@weapon
def soulstring(w):  # Soulstring: four charred bones for limbs, red hearts bound at the joints, a scarlet thread of a string
    p = limb(0.94, 0.3, 0.3); bow(w, p, [0.04, 0.036, 0.046, 0.034, 0.044, 0.03, 0.036, 0.024, 0.012], [mix('bonedark', 'boneold', k % 2) for k in range(8)], string='g_red')
    for s in (1, -1): [w.ball((p[i][0] * s, p[i][1] + 0.01, 0), 0.055 - 0.004 * i, 'g_red', sides=8, rings=5, top=C('red')) for i in (2, 4, 6)]; [w.horn([(p[i][0] * s, p[i][1], 0), ((p[i][0] - 0.01) * s, p[i][1] - 0.11, 0.0), ((p[i][0] + 0.07) * s, p[i][1] - 0.17, 0)], 0.026, 'boneold', 'bone') for i in (2, 4)]; w.horn([(p[8][0] * s, p[8][1], 0), ((p[8][0] + 0.07) * s, p[8][1] + 0.03, 0), ((p[8][0] + 0.08) * s, p[8][1] + 0.12, 0)], 0.022, 'red', 'g_red')
    grip(w, 0.048, 'crimson', 'soot'); w.skull((0, -0.045, 0.03), 0.055, 'boneold', 'g_red', jaw=False)
@weapon
def redeemed_crusader(w):  # Maul of the Redeemed Crusader: four winged fins of sea-green bronze, spurred, on a ringed gold haft
    axe_haft(w, 'oldgold', 1.0, a='leather', b='leatherdark', metal='teal'); [w.band(z, 0.052, 0.05, 'bronze') for z in (0.1, 0.4, 0.7, 0.94)]; H = 1.18; w.box((0, 0, H), (0.1, 0.1, 0.16), 'bronze', 'gold', bev=0.3); T = (0x4a9a94, 'm')
    for s in (1, -1): w.plate((lambda o: o if s > 0 else flip(o))([(0.08, H - 0.12), (0.18, H - 0.13), (0.24, H - 0.3), (0.36, H - 0.12), (0.52, H - 0.16), (0.42, H + 0.04), (0.5, H + 0.26), (0.32, H + 0.16), (0.24, H + 0.34), (0.16, H + 0.14), (0.08, H + 0.13)]), t=0.05, inset=0.04, col=T, edge='ice', inner='bronze', inner_w=0.016)
    [w.spike((0, 0.09 * d, H), (0, d, 0), 0.2, 0.11, T, 'ice', sides=4) for d in (1, -1)]; w.spike((0, 0, H + 0.14), (0, 0, 1), 0.2, 0.08, T, 'ice', sides=4); two(lambda s, f: w.spike((0.03 * s, 0, -0.62), (s, 0, -0.2), 0.12, 0.035, T, 'ice', sides=4))
@weapon
def sundered_bone(w):  # Hatchet of Sundered Bone: the jaw of something large, sharpened, its teeth left in
    w.tube([(0, 0, -0.27), (0.015, 0, 0.1), (-0.01, 0, 0.5), (0, 0, 0.95)], [0.036, 0.032, 0.034, 0.05], [[C('boneold') * k for k in (1.1, 0.8, 1.15, 0.85, 1.0)]] * 3, sides=6); held(w, 'fur', 'leatherdark', 'bone', r=0.04); w.wrap(0.62, 0.78, 0.055, 'tan', 'leather', turns=3); w.ball((0, 0, 0.98), (0.07, 0.06, 0.06), 'bone', sides=7)
    P(w, [(0.03, 0.92, 1), (0.16, 0.98), (0.3, 0.94), (0.42, 1.04, 1), (0.4, 0.86, 1), (0.48, 0.78, 1), (0.36, 0.7, 1), (0.42, 0.58, 1), (0.3, 0.56, 1), (0.28, 0.36, 1), (0.14, 0.56), (0.03, 0.66, 1)], 2, t=0.036, inset=0.045, col='stonelight', edge='white', inner='stone', inner_w=0.014); [w.spike((-0.03, 0, z), (-1, 0, 0.35), 0.13, 0.032, 'bone', 'cloth') for z in (0.72, 0.82, 0.92)]
@weapon
def brimstone_staff(w):  # Brimstone Staff: bat's wings of red skin spread from a horned bone head, a fire held at its brow, a clawed foot
    bough(w, [(0.0, -0.8), (0.02, -0.4), (-0.015, 0.1), (0.015, 0.6), (0, 1.22)], (0.034, 0.05), (0x8a4a3a, 'c')); [w.ball((0, 0, z), (0.052, 0.052, 0.04), 'boneold', sides=7) for z in (0.36, 0.5)]; w.wrap(-0.3, 0.26, 0.042, 'leatherdark', 'soot', turns=9); H = 1.24
    two(lambda s, f: (w.plate(f([(0.04, H - 0.08), (0.12, H - 0.16), (0.2, H - 0.05), (0.3, H - 0.18), (0.38, H - 0.04), (0.5, H - 0.12), (0.52, H + 0.12), (0.44, H + 0.28), (0.28, H + 0.2), (0.04, H + 0.12)]), t=0.02, inset=0.025, col=(0xa83a34, 'c'), edge='emberred'), [w.tube([(0.05 * s, 0, H + 0.06), (x * 0.6 * s, -0.012, H + 0.1), (x * s, 0, z)], [0.03, 0.02, 0.006], (0x8a4a3a, 'c'), sides=5) for x, z in ((0.44, H + 0.3), (0.52, H - 0.12), (0.31, H - 0.18))], w.horn([(0.05 * s, 0, H + 0.15), (0.12 * s, 0, H + 0.24), (0.08 * s, 0, H + 0.36)], 0.034, 'boneold', 'cloth')))
    w.ball((0, 0, H + 0.04), (0.09, 0.08, 0.14), 'boneold', sides=8, top=C('bone')); w.crystal((0, -0.08, H - 0.04), (0, -0.2, 1), 0.2, 0.052, 'g_fire', 'g_yellow'); claws(w, -0.78, 4, 0.11, -0.2, 0.034, (0x8a4a3a, 'c'), 'bone', turn=1.1)
@weapon
def eye_nerub(w):  # The Eye of Nerub: the cleft blade in violet steel, a green spider's eye in its sleeve
    saw_glaive(w, 'violetsteel', 'white', 'oldgold', 'palegold', 'purple', 'soot', cuts='g_violet', top=2.24); w.ball((0, -0.1, 1.14), (0.055, 0.03, 0.055), 'g_green', sides=9); w.ball((0, 0.1, 1.14), (0.055, 0.03, 0.055), 'g_green', sides=9); two(lambda s, f: w.horn([(0.07 * s, 0, 1.0), (0.18 * s, 0, 1.04), (0.2 * s, 0, 1.18)], 0.03, 'dark', 'lilac'))
@weapon
def face_death(w):  # The Face of Death: a disc of frozen steel with blades all round it, a horned death's head above blue ice
    o = [(q * math.cos(math.radians(a)), q * math.sin(math.radians(a))) for k in range(12) for a, q in ((30 * k - 10, 0.4), (30 * k + 6, 0.53), (30 * k + 12, 0.41))]; on = face(w, o, 'ice', (0x8ab0d0, 'm'), rim_w=0.1, depth=0.1, rim_edge='white'); w.band(0, 0.27, 0.04, 'steel', axis='y', y=-0.08, sides=16, fat=1.08)
    [lay(w, [(0.03 * math.cos(math.radians(a)), 0.03 * math.sin(math.radians(a)) - 0.06), (0.23 * math.cos(math.radians(a - 26)), 0.23 * math.sin(math.radians(a - 26)) - 0.02), (0.25 * math.cos(math.radians(a + 26)), 0.25 * math.sin(math.radians(a + 26)) - 0.02)], on, C('g_blue') * k, 'g_ice', t=0.04, inset=0.02) for a, k in ((210, 0.8), (270, 1.0), (330, 0.75), (30, 0.85), (150, 0.85))]
    w.skull((0, on(0, 0.12) - 0.05, 0.14), 0.16, (0xd8e6f0, 'c'), 'g_blue'); two(lambda s, f: w.horn([(0.11 * s, -0.14, 0.22), (0.27 * s, -0.16, 0.26), (0.32 * s, -0.16, 0.42)], 0.045, 'bonedark', 'bone'))
@weapon
def gressil(w):  # Gressil, Dawn of Ruin: a fanged mouth for a guard, violet steel cut into flames
    P(w, both([(0, 0.24, 1), (0.1, 0.28, 1), (0.07, 0.42), (0.14, 0.52, 1), (0.08, 0.64), (0.13, 0.78, 1), (0.07, 0.9), (0.11, 1.04, 1), (0.05, 1.18), (0, 1.46, 1)]), 2, t=0.034, inset=0.034, col=(0x5a4870, 'm'), edge='lilac', inner='soot', inner_w=0.014); [w.plate(both([(0, 0.3), (0.02, 0.5), (0.012, 0.8), (0, 1.26)]), t=0.01, inset=0.006, col='g_violet', edge='g_pink', y=y) for y in (-0.034, 0.034)]; w.wrap(-0.05, 0.08, 0.036, 'violet', 'soot', turns=2); w.ball((0, 0, 0.16), (0.17, 0.09, 0.12), (0x4a3a5a, 'm'), sides=10, rings=6, top=C('lilac'))
    w.ball((0, -0.055, 0.15), (0.115, 0.055, 0.065), 'soot', sides=10, rings=5); [(w.spike((x, -0.1, 0.205 - abs(x) * 0.3), (0, -0.15, -1), 0.06, 0.016, 'bone', 'white', sides=4), w.spike((x, -0.1, 0.095 + abs(x) * 0.3), (0, -0.15, 1), 0.05, 0.015, 'bone', 'white', sides=4)) for x in (-0.075, -0.037, 0, 0.037, 0.075)]; two(lambda s, f: (w.horn([(0.13 * s, 0, 0.2), (0.26 * s, 0, 0.22), (0.28 * s, 0, 0.38)], 0.04, (0x4a3a5a, 'm'), 'white'), w.horn([(0.13 * s, 0, 0.12), (0.24 * s, 0, 0.06), (0.32 * s, 0, 0.1)], 0.032, (0x4a3a5a, 'm'), 'white'))); held(w, 'violet', 'soot', (0x4a3a5a, 'm'))
@weapon
def kingsfall(w):  # Kingsfall: a single-edged blade of moonlit ice, bone teeth up its back by the hilt
    P(w, [(-0.055, 0.08, 1), (-0.06, 0.5), (-0.05, 0.72), (0.08, 0.94, 1), (0.1, 0.6), (0.11, 0.34), (0.14, 0.24, 1), (0.06, 0.16), (0.055, 0.08, 1)], 3, t=0.028, inset=0.034, col='g_ice', edge='white', inner=(0x7ab0f0, 'm'), inner_w=0.01); [w.spike((-0.045, 0, 0.12 + 0.09 * k), (-1, 0, 0.8), 0.13 - 0.02 * k, 0.032, 'boneold', 'white', sides=5) for k in range(4)]
    w.ball((0, 0, 0.05), (0.075, 0.05, 0.055), 'blued', sides=8); w.horn([(0.05, 0, 0.05), (0.14, 0, 0.03), (0.17, 0, -0.06)], 0.03, 'blued', 'ice'); w.gem((0, -0.045, 0.05), 0.026, 'g_blue', 'steel'); shank(w, 'navy', 'soot', 'blued')
@weapon
def menethil(w):  # Might of Menethil: a double horned head of blue-black steel, frost burning along its edges
    axe_haft(w, 'dark', 1.0, a='navy', b='soot', metal='blued', r=0.046); w.band(0.96, 0.075, 0.1, 'blued'); H = 1.22; w.box((0, 0, H), (0.12, 0.12, 0.17), 'dark', 'blued', bev=0.35)
    for s in (1, -1): P(w, (lambda o: o if s > 0 else turn(o))([(0.08, H + 0.12, 1), (0.22, H + 0.12), (0.3, H + 0.26), (0.26, H + 0.46, 1), (0.46, H + 0.28), (0.5, H), (0.42, H - 0.24, 1), (0.34, H - 0.12), (0.22, H - 0.13), (0.08, H - 0.12, 1)]), 3, t=0.09, inset=0.045, col='blued', edge='g_ice', inner='navy', inner_w=0.018, eth=0.03)
    w.skull((0, -0.1, H), 0.1, (0xb8d0e0, 'c'), 'g_blue', jaw=False); w.crystal((0, 0, H + 0.14), (0, 0, 1), 0.34, 0.07, 'g_blue', 'g_white'); two(lambda s, f: w.crystal((0.38 * s, 0, H + 0.2), (0.2 * s, 0, 1), 0.2, 0.035, 'g_blue', 'g_white'))
@weapon
def slavemaker(w):  # Nerubian Slavemaker: a crossbow of olive chitin like a split jaw, claws hanging, red eyes over the bolt
    pts = xbow(w, (0x5a5a34, 'c'), (0x7a7a44, 'c'), (0xc8c88a, 'c')); [w.horn([(x * s, y, 0.0), ((x + 0.05) * s, y - 0.1, 0), ((x + 0.03) * s, y - 0.2, 0)], 0.03, (0x7a7a44, 'c'), 'bone') for s in (1, -1) for x, y, z in pts[2:6:2]]; [w.ball((0.035 * s, pts[0][1] - 0.02, 0.075), 0.017, 'g_red', sides=6, rings=4) for s in (1, -1)]
@weapon
def soulseeker(w):  # Soulseeker: a spear of soul-ice, white lightning wrapped about it
    shaft(w, 'violetsteel', 0.94, (-0.74, -0.22, 0.34, 0.66, 0.92), 'ice', 'navy', 'soot', foot='ice'); w.plate([(-0.05, 0.9), (-0.12, 1.02), (-0.09, 1.16), (-0.17, 1.26), (-0.09, 1.38), (-0.12, 1.52), (0.0, 1.98), (0.1, 1.6), (0.07, 1.46), (0.16, 1.36), (0.09, 1.22), (0.14, 1.08), (0.05, 0.9)], t=0.07, inset=0.055, col=(0x8a94f0, 'g'), edge='g_white', inner=(0x5a60d0, 'g'), inner_w=0.018, eth=0.006)
    w.tube([(0.13 * math.cos(i * 1.15) * (1 - i / 16), 0.13 * math.sin(i * 1.15) * (1 - i / 16), 0.92 + 0.07 * i) for i in range(14)], [0.016 - 0.001 * i for i in range(14)], 'g_white', sides=4); two(lambda s, f: w.horn([(0.03 * s, 0, 0.9), (0.15 * s, 0, 0.94), (0.2 * s, 0, 1.1)], 0.034, 'violetsteel', 'ice'))
@weapon
def twisting_nether(w):  # Hammer of the Twisting Nether: two gold-framed fans of blue glass set back to back
    w.haft(-0.3, 0.86, 0.032, 'gold'); held(w, 'navy', 'soot', 'gold'); [w.band(z, 0.044, 0.05, 'palegold') for z in (0.1, 0.4)]; H = 0.72
    for s in (1, -1): w.plate((lambda o: o if s > 0 else flip(o))([(0.03, H - 0.07), (0.34, H - 0.2), (0.38, H + 0.2), (0.03, H + 0.07)]), t=0.05, inset=0.035, col='g_blue', edge='gold', eth=0.03); [w.box(((0.1 + 0.075 * k) * s, 0, H), (0.012, 0.072, 0.05 + 0.03 * k), 'g_white', 'g_ice') for k in range(4)]; [w.ball((0.36 * s, 0, H + z), 0.034, 'palegold', sides=6) for z in (0.2, -0.2)]
    w.ball((0, 0, H), (0.07, 0.06, 0.1), 'gold', sides=8); w.gem((0, -0.055, H), 0.034, 'g_blue', 'palegold'); w.spike((0, 0, 0.86), (0, 0, 1), 0.14, 0.036, 'gold', 'palegold')
@weapon
def doomfinger(w):  # Doomfinger: a crooked finger of mauve bone, wreathed in pink smoke
    bough(w, [(0.0, -0.22), (0.01, 0.05), (-0.03, 0.28), (0.0, 0.46), (0.09, 0.6), (0.06, 0.76)], (0.032, 0.026), (0x8a5a74, 'c')); [w.ball((x, 0, z), (0.05, 0.046, 0.04), (0xa8748c, 'c'), sides=7) for x, z in ((-0.03, 0.28), (0.0, 0.46), (0.09, 0.61))]; w.horn([(0.06, 0, 0.74), (0.02, 0, 0.84), (0.05, 0, 0.94)], 0.034, 'black', 'lilac'); w.wrap(-0.18, 0.08, 0.042, 'violet', 'soot', turns=5)
    w.ball((-0.1, 0, 0.56), 0.07, 'g_pink', sides=9, top=C('g_white')); w.tube([(-0.1 + 0.13 * math.cos(i * 0.7), 0.06 * math.sin(i * 0.7), 0.4 + 0.035 * i) for i in range(12)], [0.006 + 0.012 * math.sin(math.pi * i / 11) for i in range(12)], 'g_violet', sides=5); [w.horn([(0.01, 0, z), (0.09 * d, 0, z + 0.02), (0.11 * d, 0, z + 0.1)], 0.022, (0x8a5a74, 'c'), 'bone', sides=5) for z, d in ((0.2, 1), (0.36, -1))]
@weapon
def hungering_cold(w):  # The Hungering Cold: blue ice in white steel, barbed three times near the point, a horned skull at the hilt
    P(w, both([(0, 0.18, 1), (0.085, 0.2, 1), (0.08, 0.72, 1), (0.14, 0.78, 1), (0.08, 0.84, 1), (0.145, 0.96, 1), (0.08, 1.02, 1), (0.14, 1.14, 1), (0.07, 1.2, 1), (0, 1.5, 1)]), 1, t=0.034, inset=0.036, col='g_blue', edge='white', inner=(0x3a78d8, 'g'), inner_w=0.014); w.skull((0, -0.035, 0.12), 0.1, (0xc8dcec, 'c'), 'g_blue'); w.ball((0, 0.02, 0.12), (0.09, 0.05, 0.1), 'ice', sides=8)
    two(lambda s, f: (w.horn([(0.07 * s, 0, 0.14), (0.21 * s, 0, 0.12), (0.28 * s, 0, 0.22), (0.24 * s, 0, 0.38)], 0.046, 'boneold', 'cloth'), w.horn([(0.05 * s, 0, 0.05), (0.15 * s, 0, 0.0), (0.21 * s, 0, 0.05)], 0.03, 'blued', 'ice'))); w.wrap(-0.24, 0.02, 0.034, 'navy', 'soot', turns=5); w.crystal((0, 0, -0.24), (0, 0, -1), 0.15, 0.045, 'g_blue', 'g_ice')
