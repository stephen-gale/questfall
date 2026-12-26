# The guns: rifles, blunderbusses and hand cannons, each after one of World of Warcraft's own, from its picture (the census and a
# verdict each: gear_weapons/guns-brief.md on the models branch). Built by weapons.py.
#
# Drawn side on, as their pictures show them: the muzzle toward +X, up +Z, the thickness across Y, the hand at the wrist of the
# stock (the origin). `weapon` turns each to lie as a crossbow does (weapons.py): its way out toward -Y.
import math
from mathutils import Vector as V
from weaponkit import C, mix, smooth

B = {}
def weapon(fn):
    def made(w):
        fn(w)
        for j, (p, part) in enumerate(w.v): w.v[j] = (V((p.y, -p.x, p.z)), part)
    B[fn.__name__] = made; return fn
def P(w, o, n=3, **k): w.plate(smooth(o, n, closed=True), **{'t': 0.022, 'inset': 0.03, **k})
def two(fn):
    for s in (1, -1): fn(s)

# ── What they're made of ────────────────────────────────────────────────────────────────────────────
def rings(w, rows, cols, y=0, sides=8, square=0.8, cap1=True, blend=True):
    """A rounded bar along X through (x, z, half-height, half-width)."""
    q = lambda c: math.copysign(abs(c) ** square, c)
    w.loft([[V((x, y + q(math.cos(a)) * hw, z + q(math.sin(a)) * hh)) for a in [2 * math.pi * (k + 0.5) / sides for k in range(sides)]] for x, z, hh, hw in rows], cols, cap1=cap1, blend=blend)
def stock(w, col, light=None, butt=-0.36, drop=0.15, fore=0.4, fat=1.0, plate=None, z=0.0):
    """The wood: the butt at his shoulder, the wrist where the hand is, the fore-end under the barrel; `plate`: the butt's metal."""
    c = C(col); l = C(light) if light else c * 1.35
    rows = [(butt, -drop, 0.1, 0.046), (butt + 0.09, -drop * 0.93, 0.095, 0.05), (-0.17, -drop * 0.62, 0.066, 0.046), (-0.05, -0.036, 0.05, 0.042), (0.06, -0.012, 0.062, 0.054), (fore * 0.62, -0.012, 0.055, 0.055), (fore, 0.0, 0.034, 0.044)]
    rings(w, [(x, zz + z, h * fat, d * fat) for x, zz, h, d in rows], [c * 0.8, c, l, c * 0.9, l, c, l])
    if plate: rings(w, [(butt - 0.018, -drop + z, 0.108 * fat, 0.054 * fat), (butt + 0.02, -drop + z, 0.106 * fat, 0.054 * fat)], [C(plate) * 0.9, C(plate) * 1.2])
def barrel(w, x0, x1, r, col, light=None, flare=1.0, y=0.0, z=0.055, sides=10, bell=0.2, bore='soot', back=1.12):
    """A barrel, wider at the breech, its mouth `flare` times as wide and hollow."""
    c = C(col); l = C(light) if light else c * 1.3; R = r * flare; t = lambda x, q: [V((x, y + math.cos(a) * q, z + math.sin(a) * q)) for a in [2 * math.pi * (k + 0.5) / sides for k in range(sides)]]
    rows = [(x0, r * back), (x0 + (x1 - x0) * 0.3, r), (x1 - bell, r * 0.9), (x1 - bell * 0.42, r * 0.9 + (R - r * 0.9) * 0.3), (x1 - 0.03, R * 0.98), (x1, R * 1.04)]
    tones = lambda b: [b * k for k in ([1.0, 1.16, 1.24, 1.1, 0.96, 0.8, 0.7, 0.66, 0.74, 0.88] if sides == 10 else [1.0 + 0.24 * math.sin(2 * math.pi * (k + 0.5) / sides) for k in range(sides)])]
    w.loft([t(x, q) for x, q in rows], [tones(c * 0.86), tones(c), tones(c), tones(mix(c, l, 0.4)), tones(l), tones(l)], cap1=False, blend=True)
    w.loft([t(x1, R * 1.04), t(x1 + 0.012, R * 0.94), t(x1, R * 0.8), t(x1 - 0.05, R * 0.66)], [l * 1.1, l * 0.8, C(bore), C(bore)], cap0=False, cap1=True)
def hoop(w, x, r, h, col, y=0.0, z=0.055, sides=10, fat=1.2): w.band(z, r, h, col, sides=sides, at=(x, 0), axis='x', y=y, fat=fat)
def trigger(w, col, x=0.02, r=0.062, z=-0.075, fat=0.014):
    """The guard, and the trigger in it."""
    w.tube([(x + math.cos(a) * r * 1.25, 0, z + math.sin(a) * r) for a in [math.radians(d) for d in range(35, -216, -25)]], fat, [C(col), C(col) * 1.25], sides=6)
    w.tube([(x, 0, z + r * 0.7), (x - 0.012, 0, z), (x + 0.012, 0, z - r * 0.45)], [0.011, 0.009, 0.006], C(col) * 0.8, sides=5)
def lock(w, col, light, x=0.03, z=0.045):
    """The breech, its side plates and the hammer drawn back."""
    w.box((x, 0, z), (0.095, 0.064, 0.055), col, light, bev=0.45)
    two(lambda s: w.ball((x + 0.02, 0.064 * s, z), (0.026, 0.012, 0.026), light, sides=8, rings=4))
    w.horn([(x - 0.07, 0, z + 0.03), (x - 0.11, 0, z + 0.09), (x - 0.085, 0, z + 0.14)], 0.022, col, light, sides=6)
def scope(w, x0, x1, col, trim, lens='g_blue', z=0.205, r=0.05, posts=True):
    c = C(col); m = (x0 + x1) / 2
    w.tube([(x0, 0, z), (x0 + 0.05, 0, z), (m, 0, z), (x1 - 0.08, 0, z), (x1 - 0.03, 0, z), (x1, 0, z)], [r * 0.85, r * 0.7, r * 0.7, r * 0.8, r * 1.15, r * 1.2], [c * 0.9, c, c * 1.2, c, c * 1.15], sides=10)
    for x, q in ((x0 + 0.03, 0.8), (m, 0.72), (x1 - 0.02, 1.16)): hoop(w, x, r * q, 0.03, trim, z=z)
    w.ball((x1, 0, z), (0.014, r * 0.95, r * 0.95), lens, sides=10, rings=4); w.ball((x0, 0, z), (0.01, r * 0.6, r * 0.6), lens, sides=8, rings=4)
    if posts:
        for x in (x0 + 0.08, x1 - 0.12): w.box((x, 0, z - r - 0.02), (0.018, 0.02, 0.04), trim, bev=0.3)
def crank(w, x, col, z=0.1, h=0.15): w.tube([(x, 0, z), (x - 0.012, 0, z + h * 0.55), (x - 0.03, 0, z + h)], [0.02, 0.014, 0.011], [C(col), C(col) * 1.2], sides=7); w.ball((x - 0.032, 0, z + h + 0.012), 0.026, C(col) * 1.2, sides=8, rings=5); hoop(w, x, 0.075, 0.05, col)
def rifle(w, wood, metal, trim, flare=1.5, x1=0.98, r=0.062, light=None, woodlit=None, **k):
    """WoW's plain gun: a stock, a round barrel with a bell of a mouth, two rings, a lock and a guard."""
    stock(w, wood, woodlit, **k); barrel(w, 0.02, x1, r, metal, light, flare * 1.16, bell=0.26); lock(w, metal, trim); trigger(w, trim)
    for x in (0.27, 0.62): hoop(w, x, r, 0.045, trim)
def pair(w, wood, metal, light, trim, x1=0.98, r=0.056, flare=1.35, gap=1.0, **k):
    """Two barrels side by side."""
    stock(w, wood, **k); two(lambda s: barrel(w, 0.03, x1, r, metal, light, flare, y=r * 1.15 * gap * s, sides=10, bell=0.24)); lock(w, metal, trim, z=0.05); trigger(w, trim)
    for x in (0.3, 0.6): w.box((x, 0, 0.055), (0.026, r * 2.35 * gap, r * 1.18), trim, bev=0.7)
def wind(w, x0, x1, col, r=0.066, z=0.03, n=4):
    for k in range(n): hoop(w, x0 + (x1 - x0) * (k + 0.5) / n, r, (x1 - x0) / n * 0.92, C(col) * (1 if k % 2 else 0.8), z=z, fat=1.12)

# ── Ordinary ones ────────────────────────────────────────────────────────────────────────────────
WALNUT, WALNUTLIT, PALEIRON = (0x9a5424, 'c'), (0xd0823c, 'c'), (0xb8bcc0, 'm')
@weapon
def old_blunderbuss(w):  # what Dwarves and Tauren start with: short, worn, grey iron on tired wood bound with cord
    stock(w, 'wooddark', 'wood', fore=0.34, butt=-0.33); barrel(w, 0.02, 0.74, 0.058, 'grey', 'steel', 1.75, bell=0.26); lock(w, 'grey', 'steel'); trigger(w, 'grey'); hoop(w, 0.42, 0.058, 0.04, 'rust'); wind(w, 0.14, 0.27, 'cord', r=0.076, n=3)
@weapon
def compact_shotgun(w):  # brass gone brown, a dark red stock
    rifle(w, (0x7c2c20, 'c'), 'brass', 'oldgold', flare=1.6, x1=0.76, r=0.064, light='gold', fore=0.34, butt=-0.33)
@weapon
def muzzle_loader(w):  # long and steel, a red-brown stock to the first ring, its ramrod under the barrel
    rifle(w, WALNUT, PALEIRON, 'steel', flare=1.6, x1=1.0, light='white', woodlit=WALNUTLIT, fore=0.5); w.tube([(0.36, 0, -0.03), (0.86, 0, -0.012)], 0.012, 'woodlight', sides=6)
@weapon
def mage_eye(w):  # a barrel of orange brass, the great telescope over it with its blue eye
    rifle(w, WALNUT, (0xc87a2c, 'm'), 'brass', flare=1.6, x1=0.94, light=(0xf0a850, 'm'), woodlit=WALNUTLIT); scope(w, -0.06, 0.46, 'gold', 'palegold', r=0.066, z=0.215)
@weapon
def explosive_shotgun(w):  # two pale barrels bound together
    pair(w, WALNUT, PALEIRON, 'white', 'steel', x1=0.9, fore=0.4)
@weapon
def thorium_rifle(w):  # a wide dun barrel sheathed in red wood past the lock, blue-grey fittings
    rifle(w, WALNUT, (0xa09484, 'm'), 'blued', flare=1.45, x1=1.0, r=0.07, light=(0xc8beb0, 'm'), woodlit=WALNUTLIT, fore=0.62, fat=1.12); two(lambda s: P(w, [(0.36, -0.03, 1), (0.56, -0.02), (0.76, 0.03, 1), (0.56, 0.075), (0.36, 0.08, 1)], col=WALNUT, edge=WALNUTLIT, y=0.062 * s))
@weapon
def dalsons_shotgun(w):  # a farmer's: khaki iron, a cocking lever standing up from it
    rifle(w, 'wood', (0x8e8e68, 'm'), (0xb0b088, 'm'), flare=1.65, x1=0.94, light=(0xc4c49a, 'm'), woodlit='ash'); crank(w, 0.42, 'steel')
@weapon
def peashooter(w):  # Lil Timmy's: a boy's, short, two thin barrels, a blue rag at the wrist
    pair(w, 'ash', PALEIRON, 'white', 'brass', x1=0.68, r=0.046, flare=1.5, fore=0.32, butt=-0.3); wind(w, 0.4, 0.48, 'blue', r=0.08, z=0.05, n=2); P(w, [(0.42, -0.02, 1), (0.47, -0.02, 1), (0.52, -0.16), (0.45, -0.22, 1), (0.42, -0.15), (0.36, -0.19, 1)], col='blue', edge='blue', y=0.0, t=0.012)
@weapon
def supergun(w):  # Gnomeregan's: steel, a brass telescope with a blue eye, cells of green light along the side
    rifle(w, WALNUT, 'steel', 'brass', flare=1.7, x1=0.98, r=0.07, light='bright', woodlit=WALNUTLIT); scope(w, -0.02, 0.4, 'gold', 'palegold', r=0.062, z=0.215)
    two(lambda s: [w.ball((0.36 + 0.09 * k, 0.07 * s, 0.055), (0.03, 0.016, 0.026), 'g_green', sides=8, rings=4) for k in range(3)])
@weapon
def bushmaster(w):  # the Shadowforge Bushmaster: a plain straight tube of iron, lashed to a brown stock, fire still in its mouth
    stock(w, 'wooddark', 'leather', fore=0.5); barrel(w, 0.02, 1.0, 0.068, 'grey', 'steel', 1.12, bell=0.12, bore='g_fire'); lock(w, 'dark', 'grey'); trigger(w, 'dark'); wind(w, 0.2, 0.34, 'leather', r=0.086); wind(w, 0.44, 0.52, 'leather', r=0.084, n=2); hoop(w, 0.93, 0.07, 0.05, 'dark')
    two(lambda s: w.tube([(0.2, 0.07 * s, 0.07), (0.34, 0.072 * s, 0.0), (0.5, 0.07 * s, 0.07)], 0.011, 'tan', sides=5))
@weapon
def guttbuster(w):  # an ogre's: two fat barrels, iron-bound, a studded stock
    pair(w, WALNUT, (0xa8a6a0, 'm'), 'white', 'dark', x1=0.94, r=0.07, flare=1.3, fore=0.42, fat=1.18, plate='dark'); two(lambda s: [w.ball((x, 0.05 * s, z), 0.016, 'brass', sides=6, rings=4) for x, z in ((-0.27, -0.09), (-0.27, -0.18), (-0.2, -0.12))])
@weapon
def arcanite_rifle(w):  # Flawless Arcanite Rifle: a very long straight barrel, blue-grey wood carved in cream, a wooden telescope, two charms on cords
    wd = (0x4a5480, 'm'); stock(w, wd, (0x8890b4, 'm'), fore=0.55, plate='cloth'); barrel(w, 0.02, 1.16, 0.05, (0x6a74a4, 'm'), 'bright', 1.35, bell=0.1); lock(w, 'oldgold', 'palegold'); trigger(w, 'gold')
    for x in (0.3, 0.56, 0.84): hoop(w, x, 0.052, 0.05, 'cloth')
    two(lambda s: w.tube([(0.1, 0.056 * s, 0.0), (0.24, 0.06 * s, 0.035), (0.38, 0.058 * s, -0.01), (0.52, 0.056 * s, 0.035)], 0.013, 'cloth', sides=5)); scope(w, 0.1, 0.44, 'woodlight', 'cloth', lens='g_ice', r=0.045, z=0.18)
    w.tube([(0.9, 0, 0.02), (0.89, 0, -0.1)], 0.007, 'cord', sides=4); w.feather((0.89, 0, -0.08), (0.05, 0, -1), 0.3, 0.05, 'g_blue', 'g_ice'); w.tube([(1.04, 0, 0.02), (1.05, 0, -0.06)], 0.007, 'cord', sides=4)
    P(w, [(1.0, -0.05, 1), (1.1, -0.06, 1), (1.12, -0.24), (1.04, -0.33, 1), (0.99, -0.22)], col='blued', edge='ice')

@weapon
def core_marksman(w):  # the Core Marksman Rifle, which a Hunter's sets have for theirs: blue steel all through, open work under the lock, and over it a great gold drum of a telescope round a pale blue eye
    b, l = (0x4c5c94, 'm'), (0xa8b8e0, 'm'); stock(w, b, l, fore=0.4, drop=0.16, plate=l); barrel(w, 0.02, 1.0, 0.076, b, l, 1.3, sides=8, bell=0.12); lock(w, b, l); trigger(w, l)
    for x in (0.32, 0.6): w.box((x, 0, 0.05), (0.035, 0.092, 0.1), l, 'white', bev=0.6)
    P(w, [(0.14, -0.04, 1), (0.3, -0.05), (0.5, -0.03, 1), (0.46, -0.16, 1), (0.36, -0.12), (0.3, -0.24, 1), (0.22, -0.15), (0.12, -0.2, 1)], col=b, edge=l); w.box((0.12, 0, 0.13), (0.03, 0.024, 0.06), 'oldgold', 'gold', bev=0.3)
    rings(w, [(-0.06, 0.27, 0.07, 0.07), (0.0, 0.27, 0.12, 0.12), (0.2, 0.27, 0.125, 0.125), (0.26, 0.27, 0.11, 0.11)], [C('oldgold'), C('gold'), C('palegold'), C('gold')], sides=12, square=1); hoop(w, 0.1, 0.124, 0.05, b, z=0.27, sides=12, fat=1.12); w.ball((0.26, 0, 0.27), (0.03, 0.088, 0.088), 'g_ice', sides=12, rings=5); two(lambda s: w.ball((0.1, 0.13 * s, 0.27), (0.045, 0.022, 0.045), 'g_blue', sides=10, rings=4))

# ── The old world's bosses' ──────────────────────────────────────────────────────────────────────
@weapon
def glass_shooter(w):  # gold hoops round a steel bell, a red stock, a gold lever
    rifle(w, (0x8c1c28, 'c'), 'steel', 'gold', flare=1.9, x1=0.92, r=0.066, light='ice', woodlit=(0xc83c44, 'c')); hoop(w, 0.9, 0.128, 0.04, 'gold', fat=1.1); crank(w, 0.44, 'gold')
    two(lambda s: P(w, [(-0.02, -0.03, 1), (0.1, -0.04), (0.24, 0.0, 1), (0.1, 0.06), (-0.04, 0.05)], col='gold', edge='palegold', y=0.062 * s, t=0.014))
@weapon
def galganns_blaster(w):  # Galgann's Fireblaster: soot-dark and copper, embers in its seams and its mouth
    rifle(w, (0x6a3018, 'c'), (0x8a5a44, 'm'), 'copper', flare=1.6, x1=0.94, r=0.074, light=(0xd08a5a, 'm'), fore=0.5, fat=1.1); w.ball((0.92, 0, 0.055), (0.02, 0.07, 0.07), 'g_fire', sides=10, rings=4)
    for x in (0.4, 0.47, 0.54): hoop(w, x, 0.066, 0.022, 'g_fire', fat=1.18)
@weapon
def megashot(w):  # orange brass, a long telescope, a drum of shot under it
    rifle(w, WALNUT, (0xb8702c, 'm'), 'gold', flare=1.7, x1=1.0, r=0.07, light=(0xe8a04c, 'm'), woodlit=WALNUTLIT); scope(w, 0.0, 0.54, 'brass', 'palegold', r=0.066, z=0.215); w.band(-0.07, 0.085, 0.09, 'bronze', sides=10, at=(0.24, 0), axis='y', y=0, fat=1.1)
@weapon
def houndmaster_rifle(w):  # Dark Iron: a black-red barrel, a hound's head snarling over the lock
    rifle(w, 'wooddark', (0x6e5a54, 'm'), 'redmetal', flare=1.5, x1=1.0, r=0.07, light=(0xa88878, 'm'), fore=0.56, fat=1.08)
    w.box((0.1, 0, 0.16), (0.09, 0.05, 0.05), 'dark', 'grey', bev=0.6); w.box((0.2, 0, 0.145), (0.06, 0.034, 0.03), 'dark', 'grey', bev=0.6); two(lambda s: [w.spike((0.04, 0.03 * s, 0.19), (-0.6, 0.15 * s, 1), 0.1, 0.026, 'dark', 'grey'), w.ball((0.155, 0.04 * s, 0.175), 0.014, 'g_red', sides=6, rings=4), w.spike((0.23, 0.02 * s, 0.13), (0.2, 0, -1), 0.05, 0.01, 'bone')])
@weapon
def harquebus(w):  # the Burstshot Harquebus: steel, a brass telescope, three small bores round the great one
    rifle(w, WALNUT, 'steel', 'brass', flare=1.6, x1=0.96, r=0.068, light='bright', woodlit=WALNUTLIT); scope(w, -0.02, 0.44, 'gold', 'palegold', r=0.06, z=0.23)
    for y, z in ((0.078, 0.02), (-0.078, 0.02), (0, -0.045)): barrel(w, 0.2, 0.8, 0.026, 'grey', 'steel', 1.2, y=y, z=z, sides=8, bell=0.08)
@weapon
def xorothian(w):  # a dreadsteed's lord's: old gold and blood-red wood, violet fire at its mouth, a horned lock
    rifle(w, (0x5c1420, 'c'), (0xa87830, 'm'), 'gold', flare=1.7, x1=0.96, r=0.064, light='palegold', woodlit=(0x9c2c38, 'c')); w.ball((0.945, 0, 0.055), (0.02, 0.07, 0.07), 'g_violet', sides=10, rings=4); two(lambda s: w.horn([(0.1, 0.05 * s, 0.09), (0.06, 0.12 * s, 0.17), (-0.05, 0.13 * s, 0.22)], 0.028, 'purple', 'lilac'))
    w.gem((0.05, -0.066, 0.05), 0.026, 'g_violet', 'gold')
@weapon
def howitzer(w):  # Willey's Portable Howitzer: a field gun with a stock: one short, very wide barrel
    stock(w, WALNUT, WALNUTLIT, fore=0.46, fat=1.25, plate='steel'); barrel(w, 0.0, 0.84, 0.105, (0xa09484, 'm'), (0xd0c6b8, 'm'), 1.32, z=0.08, bell=0.18, sides=12); trigger(w, 'steel', z=-0.1); hoop(w, 0.2, 0.108, 0.07, 'blued', z=0.08, sides=12); hoop(w, 0.54, 0.1, 0.05, 'blued', z=0.08, sides=12)
    w.horn([(-0.02, 0, 0.16), (-0.08, 0, 0.21), (-0.06, 0, 0.27)], 0.03, 'steel', 'bright'); w.box((0.46, 0, 0.2), (0.02, 0.012, 0.035), 'steel', bev=0.4)
@weapon
def blastershot(w):  # the Blastershot Launcher: two long silver trumpets side by side on red wood, a curled gold stock
    pair(w, (0x8a3420, 'c'), PALEIRON, 'white', 'steel', x1=1.14, r=0.062, flare=1.75, fore=0.62, fat=1.05, plate='gold'); scope(w, 0.02, 0.24, 'steel', 'gold', r=0.036, z=0.165)
    w.horn([(-0.3, 0, -0.05), (-0.39, 0, -0.01), (-0.41, 0, 0.06), (-0.35, 0, 0.09)], 0.03, 'gold', 'palegold'); P(w, [(0.24, -0.03, 1), (0.4, -0.1), (0.62, -0.02, 1), (0.4, -0.03)], col='gold', edge='palegold')
@weapon
def dragonbreath_cannon(w):  # a red dragon's head and neck: the mouth open round the bore, horns swept back, a gold belly
    red, lit = (0xa81c14, 'm'), (0xe05030, 'm'); stock(w, (0x7a1410, 'c'), red, fore=0.1, fat=1.1, plate='gold'); trigger(w, 'gold')
    rings(w, [(-0.02, 0.03, 0.08, 0.07), (0.16, 0.05, 0.1, 0.085), (0.36, 0.05, 0.105, 0.09), (0.54, 0.07, 0.135, 0.12), (0.68, 0.075, 0.13, 0.12)], [C(red) * 0.7, C(red), C(lit), C(red), C(lit)], sides=10, square=1)
    P(w, [(0.6, 0.16, 1), (0.78, 0.19), (0.96, 0.13), (1.06, 0.1, 1), (1.04, 0.04, 1), (0.84, 0.05), (0.62, 0.08, 1)], col=red, edge=lit, t=0.1, inset=0.05, eth=0.045); P(w, [(0.58, 0.0, 1), (0.76, -0.02), (0.94, -0.05, 1), (0.98, -0.1, 1), (0.8, -0.12), (0.6, -0.07, 1)], col=red, edge='gold', t=0.085, inset=0.04, eth=0.04)
    barrel(w, 0.6, 0.9, 0.062, 'dark', 'grey', 1.0, z=0.03, bore='g_fire', bell=0.1)
    two(lambda s: [w.horn([(0.62, 0.08 * s, 0.17), (0.48, 0.13 * s, 0.25), (0.28, 0.14 * s, 0.29)], 0.036, 'boneold', 'bone'), w.horn([(0.6, 0.11 * s, 0.06), (0.46, 0.16 * s, 0.06), (0.36, 0.17 * s, 0.1)], 0.026, 'boneold', 'bone'), w.ball((0.74, 0.092 * s, 0.15), 0.022, 'g_yellow', sides=7, rings=4)] + [w.spike((x, 0.06 * s, 0.055), (0.1, 0, -1), 0.065, 0.014, 'bone', sides=4) for x in (0.98, 0.9)] + [w.spike((x, 0.055 * s, -0.045), (0.1, 0, 1), 0.055, 0.013, 'bone', sides=4) for x in (0.92, 0.84)])
    for k in range(5): w.spike((0.02 + 0.11 * k, 0, 0.13 + 0.012 * k), (-0.6, 0, 1), 0.1, 0.03, 'gold', 'palegold', sides=4)
    for k in range(4): hoop(w, 0.1 + 0.12 * k, 0.088 + 0.004 * k, 0.03, 'oldgold', z=0.045, fat=1.1)
@weapon
def dwarf_destroyer(w):  # the Gurubashi Dwarf Destroyer: dark troll wood wound in violet cloth, a broad bloodied blade past the muzzle
    stock(w, (0x3c4a48, 'c'), (0x64807a, 'c'), fore=0.56, fat=1.08, plate='bone'); barrel(w, 0.02, 0.92, 0.06, (0x5a5470, 'm'), 'lilac', 1.3, bell=0.12); lock(w, 'violetsteel', 'bone'); trigger(w, 'bronze'); wind(w, 0.22, 0.36, 'violet', r=0.082); wind(w, 0.5, 0.6, 'violet', r=0.076, n=3)
    P(w, [(0.58, -0.02, 1), (0.72, -0.16), (0.98, -0.21, 1), (1.02, -0.1, 1), (1.36, 0.02, 1), (1.04, 0.05), (0.88, 0.0, 1), (0.74, 0.0)], col='grey', edge='bright', y=0); P(w, [(1.06, -0.06, 1), (1.33, 0.018, 1), (1.12, 0.03)], col='gemred', edge='gemred', t=0.026, inset=0.012)
    w.skull((0.13, 0, 0.17), 0.055, rot=(0, 0, math.pi / 2)); two(lambda s: w.horn([(0.08, 0.05 * s, 0.08), (0.0, 0.11 * s, 0.13), (-0.08, 0.1 * s, 0.2)], 0.022, 'boneold', 'bone'))
@weapon
def great_worm(w):  # Larvae of the Great Worm: a thing still alive: purple-grey ringed flesh, a round toothed mouth, teal light under the skin
    hide, lit = (0x6a5468, 'c'), (0xa88ca0, 'c'); stock(w, hide, lit, fore=0.12, fat=1.05); trigger(w, (0x4a3a4a, 'c'), fat=0.02)
    for k in range(7): x = 0.04 + 0.125 * k; r = 0.09 + 0.028 * math.sin(k * 0.55); rings(w, [(x, 0.045, r * 0.82, r * 0.82), (x + 0.045, 0.045, r * 1.08, r * 1.08), (x + 0.1, 0.045, r, r), (x + 0.13, 0.045, r * 0.8, r * 0.8)], [C(hide) * 0.7, C(lit), C(hide), C(hide) * 0.7], sides=10, square=1)
    for k in range(6): hoop(w, 0.155 + 0.125 * k, 0.088, 0.014, 'g_teal', z=0.045, fat=1.06)
    barrel(w, 0.88, 1.0, 0.1, hide, lit, 1.12, z=0.045, bell=0.08, bore='crimson')
    for k in range(9): a = 2 * math.pi * k / 9; w.spike((1.0, math.cos(a) * 0.1, 0.045 + math.sin(a) * 0.1), (0.8, -math.cos(a) * 0.5, -math.sin(a) * 0.5), 0.08, 0.018, 'boneold', 'bone', sides=4)
    for k in range(4): two(lambda s: w.spike((0.16 + 0.19 * k, 0.05 * s, 0.13), (-0.7, 0.35 * s, 1), 0.09, 0.022, hide, 'bone', sides=4))
def triple(w, metal, light, trim, glow=None):
    """Three black barrels, a row of teeth along the top, an axe's blade swept forward under them, a jagged stock (Toxin Injector's picture)."""
    stock(w, 'wooddark', 'leather', fore=0.3, plate=metal); lock(w, metal, light); trigger(w, metal)
    for y, z in ((0, 0.1), (0.05, 0.02), (-0.05, 0.02)): barrel(w, 0.06, 0.88, 0.042, metal, light, 1.1, y=y, z=z, sides=8, bell=0.08, bore=glow or 'soot')
    for x in (0.22, 0.5, 0.78): w.box((x, 0, 0.045), (0.024, 0.105, 0.098), trim, bev=0.8)
    for k in range(5): w.spike((0.1 + 0.15 * k, 0, 0.13), (-0.35, 0, 1), 0.11 - 0.008 * k, 0.026, metal, light, sides=4)
    P(w, [(0.3, -0.04, 1), (0.52, -0.05, 1), (0.66, -0.07), (0.88, -0.03), (1.16, 0.02, 1), (1.0, -0.12), (0.74, -0.2), (0.5, -0.27, 1), (0.52, -0.16), (0.42, -0.12), (0.3, -0.13, 1)], col=metal, edge=light, t=0.024)
    for k in range(3): P(w, [(-0.28 + 0.07 * k, -0.2 + 0.03 * k, 1), (-0.22 + 0.07 * k, -0.19 + 0.03 * k, 1), (-0.3 + 0.07 * k, -0.32 + 0.045 * k, 1)], n=1, col=metal, edge=light, t=0.018, inset=0.018)
@weapon
def toxin_injector(w): triple(w, 'dark', 'steel', 'black', 'g_green'); two(lambda s: w.tube([(0.02, 0.07 * s, 0.0), (0.14, 0.1 * s, -0.02), (0.3, 0.09 * s, 0.03)], 0.018, 'g_green', sides=6))  # black iron, a green poison in its pipes
@weapon
def rimebane(w):  # Rimebane Rifle: the same black gun, cased in saronite and ice
    triple(w, (0x4a5a72, 'm'), 'ice', 'dark', 'g_ice')
    for x, z, d in ((0.3, 0.14, 0.2), (0.45, 0.13, -0.2), (0.62, 0.13, 0.3)): w.crystal((x, 0, z), (d, 0.1, 1), 0.15, 0.03, 'g_blue', 'g_ice')

# ── Outland's ────────────────────────────────────────────────────────────────────────────────────
@weapon
def legion_blunderbuss(w):  # a black octagonal bell, great fel-green blades standing off it above and below
    stock(w, 'black', 'dark', fore=0.3, fat=1.05); barrel(w, 0.02, 0.94, 0.08, 'dark', 'grey', 1.55, sides=8, bell=0.3); lock(w, 'black', 'grey'); trigger(w, 'dark')
    for x in (0.26, 0.5): hoop(w, x, 0.084, 0.05, 'steel', sides=8)
    P(w, [(0.22, -0.04, 1), (0.4, -0.08), (0.62, -0.2), (0.86, -0.24), (1.08, -0.2, 1), (0.98, -0.26), (1.0, -0.38, 1), (0.8, -0.34), (0.52, -0.26), (0.3, -0.14)], col=(0x2a8a34, 'm'), edge='white', inner='g_green', inner_w=0.03)
    P(w, [(0.1, 0.12, 1), (0.26, 0.15), (0.4, 0.2), (0.5, 0.31, 1), (0.3, 0.28), (0.12, 0.24), (0.0, 0.3, 1), (0.02, 0.18)], col=(0x2a8a34, 'm'), edge='white', inner='g_green', inner_w=0.025); P(w, [(-0.3, -0.06, 1), (-0.42, 0.04, 1), (-0.38, -0.1), (-0.44, -0.3, 1), (-0.32, -0.24, 1)], col='black', edge='steel')
@weapon
def rocket_ripper(w):  # the X-54: one great grey tube rimmed in yellow, a cage of brass ribs over its back, a fuel can under it
    stock(w, 'dark', 'grey', fore=0.2, butt=-0.3); barrel(w, -0.12, 0.82, 0.125, (0x6c7468, 'm'), (0xe0b020, 'm'), 1.18, z=0.12, sides=12, bell=0.12, back=0.9); trigger(w, 'brass', z=-0.085); hoop(w, 0.78, 0.142, 0.07, (0xe8b820, 'm'), z=0.12, sides=12, fat=1.12)
    for x in (0.02, 0.24, 0.46): hoop(w, x, 0.125, 0.045, 'brass', z=0.12, sides=12, fat=1.14)
    two(lambda s: w.tube([(-0.06, 0.07 * s, 0.24), (0.2, 0.08 * s, 0.27), (0.56, 0.07 * s, 0.25)], 0.017, 'gold', sides=6)); w.tube([(0.28, 0, -0.06), (0.5, 0, -0.06)], [0.055, 0.055], 'redmetal', sides=10); w.box((0.12, 0, 0.29), (0.05, 0.03, 0.03), 'dark', 'grey'); w.ball((0.172, 0, 0.29), (0.01, 0.02, 0.02), 'g_red', sides=7, rings=4)
    w.spike((0.8, 0, 0.12), (1, 0, 0), 0.16, 0.075, 'redmetal', 'white', sides=8)
@weapon
def wrathfire(w):  # the Wrathfire Hand-Cannon: five white bores splayed in a bunch from a gold housing, gold on its butt
    stock(w, 'grey', 'steel', fore=0.12, butt=-0.3, plate='gold'); trigger(w, 'gold', z=-0.09); rings(w, [(-0.02, 0.05, 0.09, 0.08), (0.1, 0.055, 0.135, 0.13), (0.24, 0.055, 0.14, 0.135), (0.32, 0.055, 0.12, 0.12)], [C('oldgold'), C('gold'), C('palegold'), C('gold')], sides=10, square=0.9)
    for y, z, d in ((0, 0.055, 0.9), (0.105, 0.125, 0.82), (-0.105, 0.125, 0.82), (0.105, -0.025, 0.76), (-0.105, -0.025, 0.76)): barrel(w, 0.22, d, 0.062, (0xb4b4ae, 'm'), 'white', 1.36, y=y, z=z, sides=8, bell=0.16)
    P(w, [(0.02, 0.18, 1), (0.14, 0.26), (0.3, 0.2, 1), (0.16, 0.17)], col='gold', edge='palegold')
def longrifle(w, wood, metal, light, trim, blade, blit, lens='g_blue', scoped=True, box=True):
    """Barrel-Blade's shape: a broad tube under a thin one, a square housing, a leaf of a bayonet hung under the mouth."""
    stock(w, wood, fore=0.5, fat=1.02, plate=trim); barrel(w, 0.02, 0.92, 0.066, metal, light, 1.18, bell=0.1); barrel(w, 0.12, 0.76, 0.026, trim, light, 1.1, z=0.15, sides=8, bell=0.06); lock(w, metal, trim); trigger(w, trim)
    if box: w.box((0.16, 0, 0.12), (0.12, 0.066, 0.075), metal, light, bev=0.35); two(lambda s: w.ball((0.16, 0.068 * s, 0.125), (0.045, 0.014, 0.045), lens, sides=10, rings=4))
    for x in (0.4, 0.8): w.box((x, 0, 0.08), (0.025, 0.08, 0.105), trim, bev=0.6)
    P(w, [(0.46, -0.03, 1), (0.6, -0.03), (0.78, -0.09), (1.0, -0.1), (1.24, -0.06, 1), (1.12, -0.18), (0.92, -0.25), (0.84, -0.2), (0.74, -0.25, 1), (0.66, -0.17), (0.54, -0.16, 1), (0.52, -0.1)], col=blade, edge=blit, t=0.02)
    if scoped: scope(w, 0.0, 0.34, metal, trim, lens=lens, r=0.042, z=0.255)
@weapon
def the_boomstick(w): longrifle(w, WALNUT, (0xd8c8a0, 'm'), 'white', 'gold', (0xd8c49a, 'm'), 'white', scoped=False)  # The Boomstick: pale gold, a feathered blade under the mouth
@weapon
def sharprifle(w): longrifle(w, (0x8a7a6a, 'm'), (0xb0a8a0, 'm'), 'bright', 'gold', 'brass', 'palegold')  # the Telescopic Sharprifle: silver-grey, gold scrollwork, a long telescope
@weapon
def projectile_activator(w): longrifle(w, (0x3a4658, 'm'), 'blued', 'ice', 'palegold', 'steel', 'ice', lens='g_ice', scoped=False)  # the Projectile Activator: titan-steel, blue light in its housing
def housing(w, wood, metal, light, trim, glow=None):
    """The icon's other gun: a tall works over the lock, long thin blades running out past the mouth above and below."""
    stock(w, wood, fore=0.44, fat=1.05, plate=metal); barrel(w, 0.02, 0.96, 0.06, metal, light, 1.25, bell=0.12); trigger(w, metal); w.box((0.1, 0, 0.1), (0.14, 0.07, 0.085), metal, light, bev=0.3); w.box((0.06, 0, 0.21), (0.07, 0.045, 0.05), trim, light, bev=0.4)
    two(lambda s: [w.box((0.02 + 0.08 * k, 0.07 * s, 0.1), (0.018, 0.012, 0.06), glow or trim, bev=0.4) for k in range(3)])
    for x in (0.4, 0.66): w.box((x, 0, 0.055), (0.026, 0.082, 0.082), trim, bev=0.6)
    P(w, [(0.22, 0.13, 1), (0.5, 0.15), (0.84, 0.17), (1.14, 0.24, 1), (0.8, 0.25), (0.46, 0.23), (0.24, 0.24, 1)], col=metal, edge=light); P(w, [(0.36, -0.03, 1), (0.64, -0.03), (0.86, -0.01), (1.1, 0.03, 1), (0.88, -0.1), (0.62, -0.12), (0.36, -0.1, 1)], col=metal, edge=light)
@weapon
def wolfslayer(w):  # the Wolfslayer Sniper Rifle: black: three barrels, a drum of six rounds, a telescope, a carved fin at the mouth, a needle of a bayonet
    b, l = (0x2c2c34, 'm'), (0x7c7c88, 'm'); stock(w, (0x6a5c50, 'c'), (0x9a8878, 'c'), fore=0.5, drop=0.16, plate=b); lock(w, b, l); trigger(w, b)
    for y, z in ((0, 0.12), (0.044, 0.05), (-0.044, 0.05)): barrel(w, 0.08, 0.98, 0.04, b, l, 1.18, y=y, z=z, sides=8, bell=0.08)
    w.band(-0.07, 0.135, 0.13, b, sides=6, at=(0.24, 0), axis='x', fat=1.06); [w.ball((0.306, math.cos(a) * 0.085, -0.07 + math.sin(a) * 0.085), 0.026, 'brass', sides=6, rings=4) for a in [2 * math.pi * k / 6 for k in range(6)]]
    for x in (0.36, 0.64): w.box((x, 0, 0.075), (0.022, 0.092, 0.095), b, l, bev=0.7)
    scope(w, 0.12, 0.44, b, l, lens='g_ice', r=0.04, z=0.225); P(w, [(0.72, 0.16, 1), (0.84, 0.17), (0.96, 0.15, 1), (1.02, 0.23, 1), (0.92, 0.22), (0.95, 0.32, 1), (0.82, 0.26), (0.76, 0.31, 1)], col=b, edge=l); P(w, [(0.52, -0.01, 1), (0.8, -0.02), (1.32, 0.03, 1), (0.82, -0.1), (0.5, -0.08, 1)], col='steel', edge='bright', t=0.018)
@weapon
def steam_pistol(w):  # the Arcanite Steam-Pistol: a fat boiler of orange brass plates over dark steel, spikes round it, a rod of a handle
    g, d = (0xe09a24, 'm'), (0x3e3a44, 'm'); stock(w, 'wooddark', 'leather', fore=0.05, butt=-0.26, drop=0.17); trigger(w, g, z=-0.09)
    rings(w, [(-0.06, 0.06, 0.09, 0.08), (0.04, 0.07, 0.14, 0.13), (0.2, 0.07, 0.155, 0.145), (0.4, 0.07, 0.14, 0.135)], [C(d), C(d) * 1.3, C(d) * 1.5, C(d)], sides=12, square=1)
    hoop(w, 0.09, 0.15, 0.09, g, z=0.07, sides=12, fat=1.1); hoop(w, 0.42, 0.14, 0.05, g, z=0.07, sides=12, fat=1.12); barrel(w, 0.42, 0.76, 0.125, d, g, 1.1, z=0.07, sides=12, bell=0.1); hoop(w, 0.72, 0.135, 0.07, g, z=0.07, sides=12, fat=1.1); barrel(w, 0.7, 0.86, 0.05, d, 'steel', 1.1, z=0.07, bell=0.06, bore='g_fire')
    for a in [2 * math.pi * k / 6 for k in range(6)]: w.spike((0.56, math.cos(a) * 0.12, 0.07 + math.sin(a) * 0.12), (0.5, math.cos(a), math.sin(a)), 0.12, 0.034, d, 'steel', sides=4)
    two(lambda s: [w.ball((0.12 + 0.1 * k, 0.145 * s, 0.1), (0.022, 0.01, 0.022), 'g_fire', sides=7, rings=4) for k in range(3)]); w.tube([(0.26, 0, -0.06), (0.24, 0, -0.2)], 0.022, g, sides=8); w.ball((0.24, 0, -0.215), 0.03, d, sides=8); w.tube([(0.0, 0, 0.19), (-0.05, 0, 0.27)], 0.02, g, sides=7)
@weapon
def stoic_guardian(w): housing(w, WALNUT, (0x5c5c62, 'm'), 'bright', 'grey')  # the Rifle of the Stoic Guardian: dark steel works, long pale blades, a red-brown stock
@weapon
def tuskbreaker(w):  # troll work: a wide brown barrel bound in hide, two great tusks curving out under it, feathers
    stock(w, 'bark', 'woodlight', fore=0.5, fat=1.1); barrel(w, 0.02, 0.92, 0.076, (0x8a6c50, 'c'), 'boneold', 1.4, bell=0.16); trigger(w, 'bronze'); wind(w, 0.04, 0.2, 'leather', r=0.09, z=0.04); wind(w, 0.44, 0.56, 'leather', r=0.09, z=0.045, n=3); hoop(w, 0.88, 0.1, 0.04, 'boneold')
    two(lambda s: w.horn([(0.42, 0.05 * s, -0.03), (0.6, 0.1 * s, -0.17), (0.86, 0.1 * s, -0.2), (1.1, 0.05 * s, -0.06)], 0.05, 'boneold', 'bone', sides=7)); two(lambda s: w.feather((0.08, 0.06 * s, 0.11), (-0.7, 0.25 * s, 0.75), 0.24, 0.04, 'red', 'g_yellow')); w.gem((0.3, -0.078, 0.05), 0.03, 'teal', 'bronze')

# ── Northrend's ──────────────────────────────────────────────────────────────────────────────────
@weapon
def pierces_pistol(w):  # Pierce's Pistol: silvered, short, a curled grip, black wood
    stock(w, 'wooddark', 'leather', fore=0.34, butt=-0.24, drop=0.17, plate='palegold'); barrel(w, 0.02, 0.68, 0.06, 'steel', 'white', 1.55, bell=0.2); lock(w, 'steel', 'palegold'); trigger(w, 'palegold'); hoop(w, 0.3, 0.062, 0.045, 'palegold'); hoop(w, 0.65, 0.09, 0.026, 'palegold', fat=1.1)
@weapon
def prison_shotgun(w): housing(w, WALNUT, (0x5c5478, 'm'), 'lilac', 'steel', 'g_violet')  # the Prison Warden's Shotgun: the Violet Hold's: its colours, wards alight along the works
@weapon
def true_aim(w):  # the True-Aim Long Rifle: long and dark, a filigree of teal steel under the lock, a banded telescope
    t, l = (0x2c7c84, 'm'), (0x8ce0dc, 'm'); stock(w, 'wooddark', 'leather', fore=0.62); barrel(w, 0.02, 1.16, 0.052, 'dark', 'steel', 1.25, bell=0.1); lock(w, 'dark', 'steel'); scope(w, -0.02, 0.5, 'wooddark', 'white', lens='g_teal', r=0.046, z=0.19); hoop(w, 0.64, 0.054, 0.05, 'steel'); hoop(w, 0.94, 0.05, 0.04, 'steel')
    P(w, [(-0.08, -0.04, 1), (0.08, -0.06), (0.3, -0.03), (0.56, -0.02, 1), (0.42, -0.11), (0.5, -0.2, 1), (0.34, -0.16), (0.3, -0.26, 1), (0.2, -0.17), (0.06, -0.2), (-0.04, -0.27, 1), (-0.06, -0.14)], col=t, edge=l, inner='tealdark', inner_w=0.02); trigger(w, l, x=0.04, z=-0.1, r=0.05)
@weapon
def veranus_bane(w):  # Veranus' Bane: a bundle of six bronze barrels in square bands, turned by a crank
    z0 = 0.07; stock(w, 'wooddark', 'wood', fore=0.14, fat=1.1); trigger(w, 'bronze', z=-0.09)
    for a in [2 * math.pi * (k + 0.5) / 6 for k in range(6)]: barrel(w, 0.14, 0.94, 0.043, (0x7c5a34, 'm'), 'brass', 1.08, y=math.cos(a) * 0.085, z=z0 + math.sin(a) * 0.085, sides=8, bell=0.05)
    rings(w, [(-0.05, z0, 0.1, 0.09), (0.04, z0, 0.145, 0.14), (0.18, z0, 0.145, 0.14)], [C('bronze') * 0.7, C('bronze'), C('copper')], sides=8, square=0.8)
    for x in (0.5, 0.84): w.box((x, 0, z0), (0.035, 0.15, 0.15), 'bronze', 'copper', bev=0.5)
    w.tube([(0.04, -0.13, z0), (0.04, -0.2, z0), (0.1, -0.21, z0 + 0.1)], 0.017, 'brass', sides=6); w.ball((0.105, -0.23, z0 + 0.115), 0.032, 'woodlight', sides=8); w.horn([(-0.02, 0, 0.2), (-0.1, 0, 0.25), (-0.07, 0, 0.32)], 0.03, 'copper', 'palegold')
def titan(w, body, lit, trim, tlit, glow, wood='wooddark', x1=0.92, blades=False):
    """The red-and-gold gun of Ulduar's icon: a fat cylinder in scrolled gold, a deep round gold mouth, claws of gold under the wrist."""
    z0 = 0.075; stock(w, wood, fore=0.14, fat=1.05, plate=trim); trigger(w, trim, z=-0.085); rings(w, [(-0.04, z0, 0.08, 0.075), (0.06, z0, 0.12, 0.115), (0.4, z0, 0.125, 0.12), (0.62, z0, 0.115, 0.11)], [C(body) * 0.7, C(body), C(lit), C(body)], sides=12, square=1)
    barrel(w, 0.58, x1, 0.112, trim, tlit, 1.18, z=z0, sides=12, bell=0.16); w.ball((x1 - 0.02, 0, z0), (0.02, 0.078, 0.078), glow, sides=10, rings=4)
    for x in (0.08, 0.6): hoop(w, x, 0.12, 0.06, trim, z=z0, sides=12, fat=1.12)
    two(lambda s: w.tube([(0.12, 0.112 * s, z0 - 0.05), (0.22, 0.122 * s, z0 + 0.045), (0.32, 0.125 * s, z0 - 0.04), (0.42, 0.122 * s, z0 + 0.045), (0.54, 0.112 * s, z0 - 0.03)], 0.014, tlit, sides=5))
    w.horn([(0.16, 0, -0.04), (0.2, 0, -0.14), (0.32, 0, -0.19)], 0.032, trim, tlit); w.horn([(0.02, 0, 0.19), (-0.07, 0, 0.22), (-0.14, 0, 0.3)], 0.032, trim, tlit)
    if blades: P(w, [(0.4, 0.18, 1), (0.6, 0.2), (0.78, 0.28), (1.04, 0.3, 1), (0.76, 0.36), (0.5, 0.31), (0.38, 0.32, 1)], col=trim, edge=tlit)
@weapon
def giants_bane(w): titan(w, (0x8c1c1c, 'm'), (0xc83c30, 'm'), 'gold', 'palegold', 'g_fire')  # Giant's Bane: red and gold, as its icon
@weapon
def platinum_guard(w): titan(w, (0x3c4c78, 'm'), (0x7088b8, 'm'), 'steel', 'white', 'g_ice', blades=True)  # the Rifle of the Platinum Guard: platinum on blue, a plate standing over it
@weapon
def magnetized_emitter(w):  # the Magnetized Projectile Emitter: XT's: copper coils round a blue spark
    titan(w, 'dark', 'grey', 'copper', 'palegold', 'g_blue', x1=0.98); [hoop(w, 0.18 + 0.09 * k, 0.124, 0.036, 'g_blue' if k % 2 else 'copper', z=0.075, sides=12, fat=1.1) for k in range(5)]
@weapon
def the_diplomat(w):  # The Diplomat: Alliance blue and brass, a brass telescope, orange-bound grips
    b, l = (0x24407c, 'm'), (0x5478bc, 'm'); stock(w, b, l, fore=0.42, plate='brass'); barrel(w, 0.02, 1.06, 0.066, b, l, 1.18, sides=8, bell=0.12); lock(w, 'brass', 'palegold'); trigger(w, 'copper'); scope(w, -0.04, 0.42, 'brass', 'palegold', r=0.052, z=0.205)
    for x in (0.36, 0.7, 1.0): w.box((x, 0, 0.055), (0.03, 0.084, 0.084), 'brass', 'palegold', bev=0.7)
    w.horn([(0.2, 0, -0.04), (0.24, 0, -0.14), (0.18, 0, -0.22)], 0.034, 'copper', 'palegold'); wind(w, 0.48, 0.6, (0xc8641e, 'c'), r=0.074, z=0.05, n=3); P(w, [(0.5, -0.02, 1), (0.74, -0.03, 1), (0.92, 0.0, 1), (0.72, -0.11), (0.52, -0.1, 1)], col='brass', edge='palegold')
@weapon
def brk_1000(w):  # the BRK-1000: the same gun in black, two bores and a square clip of shells
    b, l = (0x2e3038, 'm'), (0x70788a, 'm'); stock(w, b, l, fore=0.42, plate='copper'); barrel(w, 0.02, 1.0, 0.056, b, l, 1.18, sides=8, bell=0.1, z=0.085); barrel(w, 0.1, 0.88, 0.044, b, l, 1.12, sides=8, bell=0.1, z=-0.015); lock(w, 'copper', 'palegold', z=0.07); trigger(w, 'copper'); scope(w, -0.02, 0.34, b, 'copper', lens='g_red', r=0.048, z=0.225)
    w.box((0.26, 0, -0.14), (0.05, 0.04, 0.09), b, 'copper', bev=0.3, rot=(0, 0.2, 0)); [w.box((x, 0, 0.04), (0.028, 0.075, 0.12), 'copper', 'palegold', bev=0.7) for x in (0.44, 0.78)]
def bell(w, body, lit, iron, trim, glow, x1=0.84):
    """A short red-and-gold body and a huge black-iron bell of a mouth (the Widebarrel's icon)."""
    z0 = 0.07; stock(w, 'wooddark', 'leather', fore=0.16, fat=1.08, plate=trim); trigger(w, trim, z=-0.088); rings(w, [(-0.04, z0, 0.08, 0.075), (0.05, z0, 0.11, 0.105), (0.34, z0, 0.1, 0.095)], [C(body) * 0.7, C(body), C(lit)], sides=12, square=1)
    hoop(w, 0.04, 0.112, 0.05, trim, z=z0, sides=12, fat=1.1); hoop(w, 0.36, 0.104, 0.07, trim, z=z0, sides=12, fat=1.2); barrel(w, 0.36, x1, 0.095, iron, 'grey', 2.0, z=z0, sides=12, bell=0.34); hoop(w, x1 - 0.03, 0.18, 0.035, trim, z=z0, sides=12, fat=1.08)
    two(lambda s: w.gem((0.2, 0.1 * s, z0), 0.034, glow, trim, back=False) if s < 0 else w.ball((0.2, 0.1, z0), (0.03, 0.02, 0.03), glow, sides=8, rings=4))
@weapon
def widebarrel(w): bell(w, (0xa81c18, 'm'), (0xe04830, 'm'), (0x4c443c, 'm'), 'gold', 'g_fire')  # the Widebarrel Flintlock: Horde red and gold
@weapon
def fezziks(w):  # Fezzik's Autocannon: the bell cannon in green brass, a drum of shells on its side
    bell(w, (0x5c6430, 'm'), (0x98a050, 'm'), (0x5a5a5c, 'm'), 'brass', 'g_yellow', x1=0.9); w.band(-0.06, 0.1, 0.12, 'brass', sides=10, at=(0.24, 0), axis='x', fat=1.08); [w.spike((0.3, math.cos(a) * 0.065, -0.06 + math.sin(a) * 0.065), (1, 0, 0), 0.06, 0.02, 'copper', 'palegold', sides=6) for a in [2 * math.pi * k / 6 for k in range(6)]]
def prongs(w, wood, metal, light, blade, blit, glow):
    """Icecrown's icon: a slatted grey body, four long pale prongs raking out past the mouth."""
    stock(w, wood, fore=0.3, fat=1.05, plate=metal); barrel(w, 0.02, 0.84, 0.066, metal, light, 1.15, bell=0.1, bore=glow); trigger(w, metal); w.box((0.16, 0, 0.08), (0.17, 0.075, 0.08), metal, light, bev=0.35)
    two(lambda s: [w.box((0.04 + 0.08 * k, 0.076 * s, 0.08), (0.014, 0.01, 0.055), glow, bev=0.4) for k in range(4)]); hoop(w, 0.52, 0.07, 0.05, light)
    two(lambda s: [w.horn([(0.3, 0.06 * s, 0.12), (0.6, 0.12 * s, 0.17), (0.92, 0.1 * s, 0.17), (1.26, 0.04 * s, 0.13)], 0.032, blade, blit, squash=0.55), w.horn([(0.3, 0.06 * s, 0.0), (0.56, 0.12 * s, -0.07), (0.86, 0.11 * s, -0.09), (1.18, 0.05 * s, -0.04)], 0.032, blade, blit, squash=0.55)])
    P(w, [(-0.02, 0.15, 1), (0.12, 0.17), (0.3, 0.16, 1), (0.2, 0.26), (0.02, 0.32, 1), (0.06, 0.23)], col=blade, edge=blit)
@weapon
def dreamhunter(w): prongs(w, 'wooddark', (0x5c6c54, 'm'), (0xa8b88c, 'm'), (0xb8c8a0, 'm'), 'white', 'g_green')  # Dreamhunter's Carbine: the green dragon's: its light through grey-green steel
@weapon
def stakethrower(w): prongs(w, (0x5c2a1c, 'c'), (0x6e5648, 'm'), (0xa88a70, 'm'), (0xc0c8d4, 'm'), 'white', 'g_red')  # Stakethrower: the Blood-Queen's: red light, prongs of pale steel
