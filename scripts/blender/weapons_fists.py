# The fist weapons: knuckles, claws and bladed gauntlets, each after one of World of Warcraft's own, from its picture (the census
# and a verdict each: gear_weapons/fist-brief.md on the models branch). Built by weapons.py.
#
# Their frame is their own: the middle of the closed hand at the origin (about 0.1 every way), the knuckles and whatever is on them
# toward +Z, the forearm toward -Z, the back of the hand toward -Y, the four knuckles in a row along X. gearLook.ts (`hold`) sets
# that on each hand. So what's worn is hollow, 0.15 or so across, and the blades stand clear of the fist.
import math
from mathutils import Vector as V
from weaponkit import C, mix, smooth, arc, flip, both
from weapons_bosses import two, around

B = {}
def weapon(fn):
    def made(w): # (built straight, then drawn in behind the hand, so its cuff sits on the forearm)
        fn(w)
        for j, (p, part) in enumerate(w.v): t = min(1, max(0, -p.z - 0.04) / 0.2); k = 1 - 0.34 * t * t * (3 - 2 * t); w.v[j] = (V((p.x * k, p.y * k, p.z)), part)
    B[fn.__name__] = fn if fn.__name__ in LOOSE else made; return fn
LOOSE = ('bone_shredder', 'fist_deity') # (held, not worn)
def P(w, o, n=3, **k): w.plate(smooth(o, n, closed=True), **k)
KNUCKLES = (-0.105, -0.035, 0.035, 0.105)

# ── What they're made of ──────────────────────────────────────────────────────────────────────────────────────────────
def glove(w, col, z0=-0.24, z1=0.13, wide=0.15, deep=0.14, flare=1.12, sides=12, top=None):
    """A mitt round the fist and wrist, open behind: rounded at the knuckles, flared a little at the cuff."""
    ring = lambda z, k: [V((math.copysign(abs(math.cos(a)) ** 0.75, math.cos(a)) * wide * k, math.copysign(abs(math.sin(a)) ** 0.75, math.sin(a)) * deep * k, z)) for a in [2 * math.pi * (i + 0.5) / sides for i in range(sides)]]
    zs = [(z0, flare), (z0 * 0.55, 0.92), (-0.06, 1.0), (z1 * 0.45, 1.04), (z1 * 0.85, 0.94), (z1 + 0.02, 0.62)]
    c, t = C(col), C(top or col); w.loft([ring(z, k) for z, k in zs], [c * 0.72, c * 0.86, mix(c, t, 0.4), mix(c, t, 0.7), t, t * 1.12], cap0=True, cap1=True, blend=True)
def cuff(w, z, h, col, r=0.165, squash=0.93, sides=12, fat=1.08):
    """A band round the wrist."""
    ring = lambda q, k: [V((math.cos(a) * r * k, math.sin(a) * r * k * squash, q)) for a in [2 * math.pi * (i + 0.5) / sides for i in range(sides)]]
    c = C(col); w.loft([ring(z - h / 2, 0.98), ring(z - h * 0.3, fat), ring(z + h * 0.3, fat), ring(z + h / 2, 0.98)], [c * 0.72, c, c * 1.22])
def back(w, o, col, edge, y=-0.15, t=0.022, inset=0.025, n=3, **k):
    """A plate lying on the back of the hand."""
    P(w, o, n, t=t, inset=inset, col=col, edge=edge, y=y, eth=0.008, **k)
def talon(w, x, L, r, col, tip=None, y=-0.06, z=0.1, out=0.25, hook=0.16, squash=0.75, sides=6):
    """A claw from a knuckle at x: up and forward, then hooking over toward the palm."""
    w.horn([(x, y, z), (x * (1 + out * 0.6), y - hook * 0.35, z + L * 0.34), (x * (1 + out), y - hook * 0.2, z + L * 0.7), (x * (1 + out * 0.8), y + hook * 0.75, z + L)], r, col, tip, sides=sides, squash=squash)
def edge_blade(w, x, prof, col, edge, t=0.02, inset=0.03, lean=0.0, turn=38, **k):
    """A blade over a knuckle at x, on edge but turned a little so its flat shows from above: prof = its outline as (y, z), y toward the
    palm; lean: how far its point goes out."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn)) * (1 if x < 0 or (x == 0 and lean <= 0) else -1)
    i = len(w.v); hi = max(q[1] for q in prof); P(w, prof, t=t, inset=inset, col=col, edge=edge, **k)
    for j in range(i, len(w.v)): p, part = w.v[j]; w.v[j] = (V((x + (p.x + 0.06) * s - p.y * c + lean * max(0, p.z) / hi, -0.06 + (p.x + 0.06) * c + p.y * s, p.z)), part)
def fur(w, z, r, n, L, col, tip, lean=-0.7, off=0.0, squash=0.93, fat=0.05):
    """A ring of tufts, lying back along the arm (lean < 0) or forward."""
    around(n, lambda c, s, k: w.horn([(c * r * 0.93, s * r * squash * 0.93, z + 0.05), (c * (r + 0.02), s * (r + 0.02) * squash, z - 0.02 if lean < 0 else z + 0.09), (c * (r + 0.3 * L), s * (r + 0.3 * L) * squash, z + (L if lean > 0 else -L) * (0.85 + 0.3 * ((k * 7) % 3) / 2))], fat, C(col) * (0.8 + 0.3 * ((k * 5) % 3) / 2), mix(col, tip, 0.6), sides=5, squash=0.55, n=2), off)
def paw(w, col, tip, claw=('bone', 'white'), L=0.42, r=0.036, hook=0.2, strap=None, n=4, long=0.3):
    """A great beast's paw worn as a glove: shaggy, its toes over the fist, a claw in each."""
    glove(w, col, z0=-long, z1=0.12, wide=0.16, deep=0.15, flare=1.18)
    for k, z in enumerate((-long + 0.03, -long * 0.55, -0.05)): fur(w, z, 0.165 - 0.006 * k, 13, 0.15, col, tip, off=k * 0.24)
    for x in KNUCKLES if n == 4 else (-0.1, 0, 0.1):
        w.ball((x * 1.05, -0.06, 0.13), (0.052, 0.07, 0.075), col, sides=7, rings=5, top=mix(col, tip, 0.5)); talon(w, x * 1.05, L * (1 if abs(x) < 0.06 else 0.88), r, *claw, y=-0.08, z=0.16, hook=hook)
    w.horn([(0.14, 0.06, 0.02), (0.2, 0.08, 0.1), (0.19, 0.12, 0.22)], r * 0.85, *claw, squash=0.75) # (the dewclaw)
    if strap: cuff(w, -long * 0.72, 0.05, strap, r=0.17)
def knuckled(w, col, trim, cuffcol=None, spikes=None, z0=-0.22):
    """A plated fist: finger plates in three rows, a plate over the back, a banded cuff."""
    c = C(col); glove(w, 'leatherdark', z0=z0, z1=0.1, wide=0.135, deep=0.125); cuff(w, z0 + 0.04, 0.07, cuffcol or col); cuff(w, z0 + 0.1, 0.03, trim, r=0.15)
    for x in KNUCKLES:
        w.box((x, -0.1, 0.03), (0.034, 0.045, 0.05), c * 0.95, trim, bev=0.4); w.box((x, -0.085, 0.115), (0.036, 0.055, 0.042), c * 1.05, trim, bev=0.45); w.box((x, 0.01, 0.145), (0.034, 0.055, 0.032), c, trim, bev=0.45)
        if spikes: w.spike((x, -0.05, 0.15), (x * 1.2, -0.25, 1), *spikes)
    back(w, [(-0.12, -0.14, 1), (-0.145, -0.04), (-0.13, 0.02, 1), (0.13, 0.02, 1), (0.145, -0.04), (0.12, -0.14, 1)], col, trim, y=-0.135)
    w.box((0.15, 0.03, 0.03), (0.032, 0.05, 0.07), c * 0.9, trim, bev=0.4)

# ── Ordinary ones, green and blue ─────────────────────────────────────────────────────────────────────────────────────
@weapon
def brass_knuckles(w): knuckled(w, 'brass', 'palegold', 'leather')  # Brass Knuckles: a fist of banded brass plates, a leather cuff
@weapon
def heavy_knuckles(w):  # Heavy Iron Knuckles: the same fist in grey iron, a blunt stud on each knuckle
    knuckled(w, 'grey', 'steel', 'dark')
    for x in KNUCKLES: w.box((x, -0.05, 0.2), (0.03, 0.035, 0.04), 'grey', 'bright', bev=0.6)
@weapon
def iron_knuckles(w): knuckled(w, 'dark', 'copper', 'wooddark', spikes=(0.13, 0.032, 'grey', 'bright'))  # Iron Knuckles: dark plates edged in bronze, a short spike on each

def punch(w, grip, blade, edge, inner=None):
    """The oldest of WoW's claws (its concept sheet's first): a bound bar in the fist, hooked guards at its ends, barbs before the knuckles."""
    w.tube([(-0.17, 0.02, 0), (0.17, 0.02, 0)], 0.036, grip, sides=8)
    for k in range(5): w.box((-0.1 + 0.05 * k, 0.02, 0), (0.014, 0.042, 0.042), C(grip) * (1.2 if k % 2 else 0.8), bev=0.6)
    P(w, [(-0.2, -0.05, 1), (-0.22, 0.08), (-0.26, 0.3), (-0.34, 0.56, 1), (-0.18, 0.42), (-0.13, 0.26), (-0.1, 0.24, 1), (-0.075, 0.46, 1), (-0.03, 0.27, 1), (0.03, 0.27, 1), (0.075, 0.46, 1), (0.1, 0.24, 1), (0.13, 0.26), (0.18, 0.42), (0.34, 0.56, 1), (0.26, 0.3), (0.22, 0.08), (0.2, -0.05, 1),
          (0.155, -0.02), (0.15, 0.13), (0, 0.15), (-0.15, 0.13), (-0.155, -0.02)], 2, t=0.034, inset=0.035, col=blade, edge=edge, y=-0.02, eth=0.006)
    two(lambda s, f: w.horn([(0.18 * s, -0.02, -0.02), (0.25 * s, -0.02, -0.08), (0.24 * s, -0.02, -0.2)], 0.036, blade, edge, squash=0.6))
def twin(w, sleeve, trim, blade, edge, gem=None, L=0.72):
    """The sheet's last: a hard bracer over the back of the hand, a long hooked blade slung down each side of it."""
    back(w, [(-0.12, -0.32, 1), (-0.15, -0.16), (-0.13, 0.05), (0, 0.1, 1), (0.13, 0.05), (0.15, -0.16), (0.12, -0.32, 1), (0, -0.38, 1)], sleeve, trim, y=-0.155, t=0.03, inset=0.035)
    cuff(w, -0.12, 0.09, sleeve, r=0.155)
    for s in (1, -1):
        edge_blade(w, 0.16 * s, [(-0.06, -0.26, 1), (-0.11, -0.02), (-0.13, 0.2), (-0.09, L * 0.66), (0.08, L, 1), (0.02, L * 0.62), (0.03, 0.3, 1), (-0.01, 0.24), (0.05, 0.08, 1), (0.02, -0.04), (0.02, -0.18)], blade, edge, t=0.024, inset=0.035, lean=0.07 * s)
        if gem: w.box((0.185 * s, -0.04, 0.04), (0.02, 0.026, 0.034), gem, bev=0.7)
def armclaw(w, plate, trim, blade, edge, L=0.52, crest=None, mark=None):
    """The sheet's second: a plated hand and a flared bracer, three broad blades from the knuckles."""
    glove(w, C(plate) * 0.8, z0=-0.2, z1=0.12, wide=0.145, deep=0.135)
    back(w, [(-0.13, -0.1, 1), (-0.2, -0.3), (-0.17, -0.42, 1), (0, -0.36), (0.17, -0.42, 1), (0.2, -0.3), (0.13, -0.1, 1), (0, -0.05)], plate, trim, y=-0.17, t=0.028)
    back(w, [(-0.13, -0.06, 1), (-0.15, 0.06), (-0.08, 0.15, 1), (0, 0.12), (0.08, 0.15, 1), (0.15, 0.06), (0.13, -0.06, 1), (0, -0.1)], C(plate) * 1.15, trim, y=-0.155, t=0.03)
    for x in (-0.11, 0, 0.11): edge_blade(w, x, [(-0.1, 0.06, 1), (-0.16, 0.2), (-0.12, L * 0.7), (0.06, L + 0.1, 1), (0.02, L * 0.6), (0.04, 0.2), (0.02, 0.1, 1)], blade, edge, t=0.024, inset=0.036, lean=x * 0.9)
    if crest: two(lambda s, f: [w.horn([(0.12 * s, -0.17, -0.34), (0.2 * s, -0.22, -0.46), (0.2 * s, -0.22, -0.62)], 0.034, *crest), w.horn([(0.05 * s, -0.18, -0.36), (0.09 * s, -0.24, -0.48), (0.08 * s, -0.24, -0.58)], 0.03, *crest)])
    if mark: w.box((0, -0.205, -0.24), (0.04, 0.01, 0.055), mark, bev=0.9); w.box((0, -0.19, 0.03), (0.028, 0.012, 0.028), mark, bev=0.9)

@weapon
def slicing_claw(w):  # Slicing Claw: a brown paw, four steel claws, a silver crescent on its back
    paw(w, (0x6e5a44, 'c'), 'tan', ('grey', 'bright'), L=0.34); w.plate(smooth(arc(0, -0.1, 0.11, 200, 340, 8)[::1] + arc(0, -0.06, 0.09, 335, 205, 8), 1, closed=True), t=0.012, inset=0.01, col='white', edge='bright', y=-0.18)
@weapon
def deadly_fist_blades(w): twin(w, 'leather', 'steel', 'steel', 'bright')  # Deadly Fist Blades: a leather bracer, a long steel blade down each side
@weapon
def bone_shredder(w): punch(w, 'leather', 'bone', 'white')  # White Bone Shredder: barbs and hooks of white bone on a bound bar
@weapon
def jagged_bone_fist(w):  # Jagged Bone Fist: a skull lashed over the knuckles, a chain at the wrist
    glove(w, 'leather', z0=-0.26, z1=0.09, wide=0.14, deep=0.13); w.skull((0, -0.13, 0.05), 0.17, 'bone', jaw=False, fangs=True)
    for x in KNUCKLES: w.spike((x, 0.0, 0.1), (x, 0, 1), 0.17, 0.036, 'boneold', 'bone')
    around(9, lambda c, s, k: w.box((c * 0.165, s * 0.155, -0.17), (0.03, 0.03, 0.022), 'grey', 'bright', bev=0.6)); cuff(w, -0.24, 0.05, 'leatherdark')
@weapon
def bone_knuckles(w):  # Bone Knuckles: a row of beast's teeth bound over a hide wrap
    glove(w, 'tan', z0=-0.22, z1=0.09, wide=0.135, deep=0.125)
    for k in range(4): cuff(w, -0.19 + 0.055 * k, 0.045, 'leather' if k % 2 else 'tan', r=0.146)
    w.tube([(-0.16, -0.07, 0.08), (-0.06, -0.11, 0.11), (0.06, -0.11, 0.11), (0.16, -0.07, 0.08)], 0.045, 'boneold', sides=7)
    for x in KNUCKLES: w.spike((x, -0.09, 0.11), (x * 1.5, -0.2, 1), 0.2, 0.042, 'bone', 'white', sides=6)
@weapon
def cell_keepers_claws(w): paw(w, (0x5a4c40, 'c'), 'tan', ('dark', 'bright'), L=0.46, strap='grey')  # Cell Keeper's Claws: a dark paw, long black claws
@weapon
def muggs_crosser(w):  # Mugg's Crosser: a studded golden sleeve, two broad steel blades with gold down their middles
    glove(w, 'leather', z0=-0.34, z1=0.1, wide=0.15, deep=0.14); back(w, [(-0.14, -0.34, 1), (-0.16, -0.1), (-0.17, 0.12, 1), (0.17, 0.12, 1), (0.16, -0.1), (0.14, -0.34, 1)], 'leather', 'gold', y=-0.16, t=0.03, inset=0.03); cuff(w, -0.33, 0.05, 'gold', r=0.17)
    for x, z in ((-0.06, -0.22), (0.06, -0.22), (-0.06, -0.09), (0.06, -0.09)): w.box((x, -0.195, z), (0.042, 0.014, 0.042), 'gold', 'palegold', bev=0.5)
    for x in (-0.09, 0.09):
        P(w, [(x - 0.075, 0.02, 1), (x * 1.15 - 0.1, 0.3), (x * 1.5, 0.76, 1), (x * 1.15 + 0.1, 0.3), (x + 0.075, 0.02, 1)], t=0.034, inset=0.045, col='steel', edge='white', y=-0.12, eth=0.006)
        P(w, [(x - 0.035, 0.06, 1), (x * 1.15 - 0.045, 0.28), (x * 1.4, 0.6, 1), (x * 1.15 + 0.045, 0.28), (x + 0.035, 0.06, 1)], t=0.042, inset=0.02, col='gold', edge='palegold', y=-0.12)
@weapon
def vilerend_slicer(w): armclaw(w, 'dark', 'moss', (0x7c9a6a, 'm'), (0xd4e8b0, 'm'), crest=('boneold', 'bone'), mark='g_fel')  # Vilerend Slicer: dark plates, three blades green with venom, bone spines behind

# ── The old world's bosses' own ───────────────────────────────────────────────────────────────────────────────────────
@weapon
def claw_celebras(w): armclaw(w, 'moss', 'oldgold', (0x9ab0a0, 'm'), 'white', crest=('green', 'moss'), mark='g_green')  # Claw of Celebras: leaf-green plates, thorns behind, three pale blades

def ringed(w, hide, trim, spike, spiked, rings='brass'):
    """A fist of quilted scales, wire laid across it, gold rings along the edge, stout points over the knuckles (Bloodfist's picture)."""
    glove(w, hide, z0=-0.28, z1=0.1, wide=0.15, deep=0.14, top=C(hide) * 1.15); h = C(hide)
    for r in range(4):
        for k in range(4 if r % 2 else 5): x = (k - (1.5 if r % 2 else 2)) * 0.062; w.box((x, -0.148 + abs(x) * 0.12, -0.2 + r * 0.075), (0.032, 0.016, 0.032), h * (1.25 if (r + k) % 2 else 1.0), trim, bev=0.7, rot=(0, math.radians(45), 0))
    for x in KNUCKLES: w.spike((x, -0.06, 0.1), (x * 0.9, -0.12, 1), 0.24, 0.05, spike, spiked, sides=6)
    w.tube([(-0.17, -0.1, 0.09), (-0.06, -0.165, 0.1), (0.06, -0.165, 0.1), (0.17, -0.1, 0.09)], 0.016, rings, sides=6)
    for x in (-0.12, -0.04, 0.04, 0.12): w.tube([(x + math.cos(a) * 0.034, -0.178 + abs(x) * 0.25, 0.06 + math.sin(a) * 0.034) for a in [2 * math.pi * k / 8 for k in range(9)]], 0.012, rings, sides=5)
    cuff(w, -0.27, 0.05, rings, r=0.168)
@weapon
def hurd_smasher(w): ringed(w, 'stone', 'stonelight', 'steel', 'white')  # Hurd Smasher: as its picture, grey scales and steel points
@weapon
def bloodfist(w): hurd_smasher(w)  # Bloodfist: the same picture
@weapon
def leftys_knuckle(w): ringed(w, 'oldgold', 'palegold', 'brass', 'palegold', rings='gold')  # Lefty's Brass Knuckle: the same all in brass
@weapon
def shredder_talons(w):  # Gargoyle Shredder Talons: stone-grey scales, the points drawn out to hooked talons
    ringed(w, 'stonedark', 'stone', 'dark', 'grey', rings='bronze')
    for x in KNUCKLES: talon(w, x, 0.42, 0.04, 'stonedark', 'palestone', y=-0.09)

def curved(w, bind, bind2, horn, tip, L=0.8):
    """One great curved horn from a bound fist (Willey's Back Scratcher's picture)."""
    glove(w, bind, z0=-0.2, z1=0.1, wide=0.14, deep=0.13)
    for k in range(5): cuff(w, -0.17 + 0.062 * k, 0.055, bind2 if k % 2 else bind, r=0.15 - 0.004 * k)
    w.horn([(0, -0.02, 0.05), (0.02, -0.09, 0.05 + L * 0.3), (0.1, -0.09, 0.05 + L * 0.65), (0.3, 0.0, 0.05 + L)], 0.115, horn, tip, sides=9, squash=0.8)
    cuff(w, 0.11, 0.045, 'dark', r=0.125)
@weapon
def willeys_scratcher(w): curved(w, 'violet', 'navy', 'grey', 'white')  # Willey's Back Scratcher: a grey horn from a violet binding
@weapon
def creepjacker(w): willeys_scratcher(w)  # Creepjacker: the same picture
@weapon
def eskhandar_right(w): paw(w, (0x8a6a44, 'c'), 'tan', ('grey', 'bright'), L=0.56, r=0.042, hook=0.26, strap='leatherdark')  # Eskhandar's Right Claw: a great tawny paw with long steel-grey claws
@weapon
def eskhandar_left(w):  # Eskhandar's Left Claw: its twin for the other hand
    eskhandar_right(w)
    w.v = [(V((-p.x, p.y, p.z)), k) for p, k in w.v]; w.f = [(tuple(reversed(i)), list(reversed(c))) for i, c in w.f]
def talons(w, hide, lit, steel, tip):
    """A dragon's knuckle, three slim talons sweeping up out of it (Claw of the Black Drake's picture)."""
    g = C(hide); glove(w, g * 0.8, z0=-0.26, z1=0.12, wide=0.15, deep=0.145, flare=1.25, top=lit)
    around(5, lambda c, s, k: w.spike((c * 0.15, s * 0.14, -0.22), (c, s, -0.9), 0.14, 0.05, g, lit, sides=4, squash=0.6))
    for z, r in ((-0.1, 0.05), (0.02, 0.045)): two(lambda s, f: w.ball((0.09 * s, -0.12, z), (r * 1.2, r, r), g * 1.1, sides=7, rings=5))
    for x, L in ((-0.09, 0.6), (0, 0.74), (0.09, 0.6)): w.ball((x, -0.06, 0.13), (0.05, 0.06, 0.06), g * 1.15, sides=7, rings=5); talon(w, x, L, 0.036, steel, tip, y=-0.07, z=0.14, hook=0.22, out=0.6)
@weapon
def claw_black_drake(w): talons(w, (0x4e8c34, 'c'), (0x86c050, 'c'), 'steel', 'white')  # Claw of the Black Drake: green hide, steel talons
@weapon
def blood_talon(w): claw_black_drake(w)  # Blood Talon: WoW gives it the same picture

def beasthead(w, plate, trim, eye, tooth=('steel', 'white'), ears=True, stripe=None):
    """A tiger's (or a panther's) head cast over the fist: brows, burning eyes, three great steel fangs (Thekal's Grasp's picture)."""
    c = C(plate); glove(w, c * 0.85, z0=-0.28, z1=0.08, wide=0.155, deep=0.145, flare=1.15); cuff(w, -0.27, 0.05, trim, r=0.176)
    w.box((0, -0.12, 0.03), (0.075, 0.075, 0.11), c * 1.1, trim, bev=0.55); w.box((0, -0.15, 0.13), (0.05, 0.05, 0.03), 'soot', 'dark', bev=0.6) # (the muzzle and nose)
    two(lambda s, f: [w.ball((0.095 * s, -0.135, -0.03), (0.042, 0.03, 0.026), eye, sides=7, rings=5), w.box((0.1 * s, -0.155, -0.075), (0.07, 0.035, 0.024), c * 1.25, trim, bev=0.7, rot=(0, math.radians(22) * s, 0)),
                      w.box((0.13 * s, -0.08, 0.07), (0.045, 0.06, 0.065), c, trim, bev=0.6)])
    if ears: two(lambda s, f: w.spike((0.11 * s, -0.13, -0.13), (0.45 * s, -0.55, -0.7), 0.17, 0.05, plate, trim, sides=4, squash=0.5))
    if stripe: 
        for z in (-0.2, -0.13): back(w, [(-0.1, z - 0.02, 1), (0, z + 0.025), (0.1, z - 0.02, 1), (0, z - 0.01)], stripe, stripe, y=-0.158, t=0.012, inset=0.006)
    for x, L in ((-0.105, 0.44), (0, 0.52), (0.105, 0.44)): talon(w, x, L, 0.045, *tooth, y=-0.05, z=0.1, hook=0.18, out=0.4)
@weapon
def thekals_grasp(w): beasthead(w, (0x3c5a40, 'm'), 'boneold', 'g_red', stripe='moss')  # Thekal's Grasp: a tiger's head in green bronze, red eyes, three steel fangs
@weapon
def arlokks_grasp(w): thekals_grasp(w)  # Arlokk's Grasp: its twin, the same picture
@weapon
def silithid_claw(w):  # Silithid Claw: amber chitin, great orange fangs jutting from its rim above and below
    a, b = (0xc86a18, 'c'), (0x6e2c10, 'c'); glove(w, b, z0=-0.26, z1=0.09, wide=0.15, deep=0.14, flare=1.2, top=a)
    for k in range(3): back(w, [(-0.15 + 0.012 * k, -0.24 + 0.1 * k, 1), (-0.1, -0.13 + 0.1 * k), (0, -0.09 + 0.1 * k, 1), (0.1, -0.13 + 0.1 * k), (0.15 - 0.012 * k, -0.24 + 0.1 * k, 1), (0, -0.2 + 0.1 * k)], a, (0xf0b040, 'c'), y=-0.15 - 0.012 * k, t=0.02, inset=0.02)
    for x, L in ((-0.12, 0.5), (0.12, 0.5), (-0.04, 0.38), (0.04, 0.38)): talon(w, x, L, 0.052, a, (0xffe08a, 'c'), y=-0.08, hook=0.24, out=0.5)
    for x in (-0.08, 0.08): w.horn([(x, 0.11, 0.08), (x * 1.3, 0.17, 0.2), (x * 1.1, 0.1, 0.36)], 0.045, a, (0xffe08a, 'c'))
    around(8, lambda c, s, k: w.spike((c * 0.15, s * 0.14, -0.2), (c, s, -0.5), 0.1, 0.03, b, a, sides=4))
@weapon
def claw_frost_wyrm(w):  # Claw of the Frost Wyrm: a broad steel hook, its back torn into teeth, blue cloth trailing at the wrist
    glove(w, 'navy', z0=-0.22, z1=0.1, wide=0.14, deep=0.13); cuff(w, -0.08, 0.05, 'steel', r=0.15)
    w.plate([(-0.12, -0.06), (-0.22, 0.12), (-0.33, 0.14), (-0.27, 0.27), (-0.38, 0.34), (-0.26, 0.42), (-0.32, 0.55), (-0.17, 0.55), (-0.16, 0.7), (-0.03, 0.62), (0.08, 0.72), (0.14, 0.6), (0.36, 0.56), (0.5, 0.36), (0.3, 0.42), (0.13, 0.4), (0.05, 0.28), (0.1, 0.16), (0.24, 0.1), (0.46, 0.14), (0.3, -0.02), (0.12, -0.08)], t=0.036, inset=0.05, col=(0x8a9aa0, 'm'), edge='ice', y=-0.15, eth=0.006)
    back(w, [(-0.04, 0.12, 1), (-0.13, 0.32), (0.02, 0.5, 1), (0.2, 0.5, 1), (0.02, 0.38), (-0.02, 0.26)], 'g_ice', 'g_blue', y=-0.15, t=0.044, inset=0.02)
    for x, y, L in ((-0.1, -0.1, 0.34), (0.02, -0.13, 0.42), (0.11, -0.06, 0.3), (0.0, 0.12, 0.3)): w.feather((x, y, -0.18), (x * 1.6, y * 1.2, -1), L, 0.07, 'blue', 'navy')

# ── Outland's ─────────────────────────────────────────────────────────────────────────────────────────────────────────
@weapon
def boggspine(w):  # Boggspine Knuckles: a sea beast's shell in plates of teal, a violet frill behind, tentacles curling from under it
    v, t = (0x6a2a86, 'c'), (0x2c8c84, 'c'); glove(w, v, z0=-0.24, z1=0.1, wide=0.15, deep=0.14)
    for k, (z, r) in enumerate(((-0.13, 0.15), (0.0, 0.165), (0.12, 0.14))): w.ball((0, -0.05, z), (r, r * 0.95, 0.095), t, sides=11, rings=6, top=(0x6ad0b8, 'c'))
    two(lambda s, f: [w.ball((0.11 * s, -0.17, -0.06), 0.022, 'g_teal', sides=6, rings=4), w.ball((0.07 * s, -0.205, 0.05), 0.018, 'g_teal', sides=6, rings=4)])
    around(9, lambda c, s, k: w.feather((c * 0.13, s * 0.12, -0.18), (c * 1.1, s * 1.1, -0.8), 0.25, 0.075, v, (0xd890d8, 'c')))
    for x, L, h in ((-0.12, 0.5, 0.28), (-0.04, 0.6, 0.2), (0.05, 0.56, 0.3), (0.13, 0.46, 0.22)): w.horn([(x, 0.05, 0.08), (x * 1.3, 0.0, 0.08 + L * 0.4), (x * 1.9, 0.04, 0.08 + L * 0.8), (x * 2.1 + 0.05, h, 0.08 + L), (x * 1.6, h + 0.06, 0.08 + L * 0.75)], 0.052, v, (0xc070d0, 'c'), sides=7)
@weapon
def claw_watcher(w):  # Claw of the Watcher: a staring red eye set in the back of the hand, pale talons spread all round it
    f, b = (0xa04a38, 'c'), (0xe8c8a0, 'c'); glove(w, f, z0=-0.24, z1=0.1, wide=0.15, deep=0.14, top=(0xd08860, 'c'))
    w.ball((0, -0.12, -0.01), (0.115, 0.075, 0.115), f, sides=11, rings=6, top=(0xe09a70, 'c')); w.ball((0, -0.155, -0.01), (0.082, 0.06, 0.082), 'g_red', sides=11, rings=6, top=C('g_fire')); w.ball((0, -0.206, -0.01), (0.016, 0.015, 0.06), 'soot', sides=7, rings=5)
    for a, L in ((-62, 0.32), (-34, 0.5), (-11, 0.6), (11, 0.6), (34, 0.5), (62, 0.32)): q = math.radians(a); x, z = math.sin(q), math.cos(q); w.horn([(x * 0.11, -0.12, z * 0.11), (x * 0.24, -0.18, z * 0.28), (x * 0.24, -0.08, 0.08 + L * z)], 0.055, b, 'white', sides=6)
    fur(w, -0.2, 0.15, 9, 0.12, f, (0x6a2a24, 'c'))
@weapon
def demonblood(w):  # Demonblood Eviscerator: a ridged hand of red chitin, two long blades like flame rising from it
    r, d = (0x9a2a1a, 'c'), (0x4a1410, 'c'); glove(w, d, z0=-0.34, z1=0.1, wide=0.145, deep=0.135, flare=1.05, top=r)
    for k in range(5): cuff(w, -0.3 + 0.07 * k, 0.05, r, r=0.148 + 0.003 * k, fat=1.12)
    around(4, lambda c, s, k: w.spike((c * 0.16, s * 0.15, -0.22 + 0.05 * k), (c, s, -0.5), 0.12, 0.035, r, d, sides=4), 0.6)
    for x, L, o in ((-0.08, 0.9, -0.1), (0.08, 0.78, 0.12)): edge_blade(w, x, [(-0.13, 0.04, 1), (-0.2, 0.22), (-0.2, L * 0.55), (-0.04, L, 1), (-0.05, L * 0.55), (0.01, 0.28), (0.0, 0.08, 1)], (0xd8481c, 'm'), (0xffb040, 'g'), t=0.03, inset=0.03, lean=o)
    talon(w, 0.13, 0.26, 0.04, r, 'orange', y=0.02); talon(w, -0.13, 0.26, 0.04, r, 'orange', y=0.02)

def fan(w, plate, trim, blade, edge, tip=None):
    """Four slim blades in a fan, set in a skeletal frame that runs back along the arm (Reflex Blades' pictures)."""
    glove(w, C(plate) * 0.6, z0=-0.22, z1=0.09, wide=0.135, deep=0.125)
    for z in (-0.3, -0.18, -0.06): back(w, [(-0.15, z - 0.03, 1), (-0.13, z + 0.03), (0, z + 0.055, 1), (0.13, z + 0.03), (0.15, z - 0.03, 1), (0, z)], plate, trim, y=-0.15, t=0.022, inset=0.016)
    w.tube([(0, -0.165, -0.36), (0, -0.17, 0.06)], 0.024, plate, sides=6); w.box((0, -0.12, 0.08), (0.15, 0.045, 0.045), plate, trim, bev=0.5)
    for x, L in ((-0.12, 0.6), (-0.04, 0.72), (0.04, 0.72), (0.12, 0.6)): edge_blade(w, x, [(-0.16, 0.06, 1), (-0.2, 0.24), (-0.15, L * 0.7), (0.06, L + 0.05, 1), (-0.04, L * 0.6), (-0.09, 0.26), (-0.07, 0.08, 1)], blade, edge, t=0.02, inset=0.026, lean=x * 1.1)
@weapon
def reflex_blades(w): fan(w, 'boneold', 'bone', (0xd8c89a, 'm'), 'white')  # Reflex Blades: a frame like bone, four slim pale blades
@weapon
def stormreaver(w): fan(w, 'navy', 'violetsteel', (0x4a4ac0, 'm'), 'g_ice')  # Stormreaver Warblades: four blades of deep blue light
@weapon
def wolfs_paw(w): paw(w, (0xd8c8a4, 'c'), 'cloth', ('dark', 'steel'), L=0.42, r=0.044, hook=0.2, strap='leather', long=0.36)  # Big Bad Wolf's Paw: a shaggy cream paw, dark claws, a leather strap at the top

def phoenix(w, down):
    """A phoenix's mark in a bronze oval, a fan of flame behind it, long golden feathers for talons."""
    glove(w, 'oldgold', z0=-0.22, z1=0.09, wide=0.14, deep=0.13); back(w, arc(0, -0.02, 0.15, 0, 337.5, 15, rz=0.2), 'bronze', 'gold', y=-0.16, t=0.035, inset=0.035, n=1)
    two(lambda s, f: w.horn([(0.0, -0.198, -0.13), (0.075 * s, -0.198, -0.07), (0.055 * s, -0.198, 0.03), (0.015 * s, -0.198, 0.0)], 0.02, 'g_yellow', 'g_fire', squash=0.7)); w.ball((0, -0.198, 0.06), (0.024, 0.014, 0.036), 'g_yellow', sides=6, rings=4)
    for x, L in ((-0.1, 0.42), (0, 0.56), (0.1, 0.42)): edge = 'g_yellow'; P(w, [(x - 0.055, 0.1, 1), (x * 1.5 - 0.065, 0.26), (x * (1.9 if down else 2.3), 0.1 + L, 1), (x * 1.5 + 0.065, 0.26), (x + 0.055, 0.1, 1)], t=0.026, inset=0.026, col='gold', edge=edge, y=-0.09, eth=0.006)
    for a, L in ((-50, 0.3), (-25, 0.42), (0, 0.5), (25, 0.42), (50, 0.3)): q = math.radians(a); w.horn([(math.sin(q) * 0.1, -0.12, -0.12), (math.sin(q) * 0.22, -0.2, -0.12 - L * 0.5), (math.sin(q) * 0.26 + 0.04, -0.24, -0.12 - L)], 0.055, 'g_fire', 'g_yellow', squash=0.5)
@weapon
def claw_phoenix(w): phoenix(w, False)  # Claw of the Phoenix
@weapon
def talon_phoenix(w): phoenix(w, True)  # Talon of the Phoenix: its twin, the feathers held close

def carapace(w, shell, lit, under, sinew, glow=None):
    """Three long ribbed shells side by side, pale sinew looped between them, a sharp point to each (Hand of the Deceiver's picture)."""
    glove(w, under, z0=-0.26, z1=0.1, wide=0.145, deep=0.135)
    for x, L, r in ((-0.115, 0.5, 0.07), (0, 0.66, 0.085), (0.115, 0.5, 0.07)):
        for k in range(3): z = -0.24 + k * 0.14; w.ball((x * (1 + 0.12 * k), -0.12 - 0.01 * k, z), (r * (0.8 + 0.12 * k), 0.06, 0.1), shell, sides=8, rings=5, top=lit)
        w.horn([(x * 1.25, -0.13, 0.1), (x * 1.5, -0.16, 0.1 + L * 0.35), (x * 1.6, -0.1, 0.1 + L * 0.7), (x * 1.3, 0.02, 0.1 + L)], r * 0.95, shell, lit, sides=7, squash=0.8)
    for s in (-1, 1): w.tube([(0.06 * s, -0.16, 0.24), (0.035 * s, -0.17, 0.06), (0.06 * s, -0.17, -0.12), (0.1 * s, -0.15, 0.06), (0.06 * s, -0.16, 0.24)], 0.013, sinew, sides=5)
    w.tube([(-0.19, -0.1, 0.13), (-0.08, -0.17, 0.1), (0.08, -0.17, 0.1), (0.19, -0.1, 0.13)], 0.015, sinew, sides=5)
    if glow: around(5, lambda c, s, k: w.spike((c * 0.12, s * 0.12, -0.24), (c * 0.5, s * 0.5, -1), 0.2, 0.03, glow, 'g_white', sides=4))
@weapon
def hand_deceiver(w): carapace(w, (0x8a9018, 'c'), (0xe4e040, 'c'), 'crimson', 'ice', glow='g_teal')  # Hand of the Deceiver: yellow-green shells over crimson, pale sinew, blue fire at the wrist
@weapon
def grip_mannoroth(w): hand_deceiver(w)  # Grip of Mannoroth: the same picture
@weapon
def fury_fist(w): hand_deceiver(w)  # Fury: the same picture
@weapon
def rage_fist(w): hand_deceiver(w)  # Rage: the same picture

# ── Northrend's ───────────────────────────────────────────────────────────────────────────────────────────────────────
def armblade(w, plate, trim, blade, edge, glow):
    """A dragon's head cast round the fist, one long broad blade thrust from its jaws, spines swept back (Arm Blade of Augelmir's pictures)."""
    glove(w, C(plate) * 0.7, z0=-0.26, z1=0.1, wide=0.15, deep=0.14, flare=1.15)
    P(w, [(-0.13, 0.02, 1), (-0.17, 0.2), (-0.13, 0.34, 1), (-0.15, 0.5), (0, 0.98, 1), (0.15, 0.5), (0.13, 0.34, 1), (0.17, 0.2), (0.13, 0.02, 1)], 2, t=0.036, inset=0.06, col=blade, edge=edge, y=-0.12, eth=0.006)
    P(w, [(-0.03, 0.1, 1), (-0.05, 0.36), (0, 0.76, 1), (0.05, 0.36), (0.03, 0.1, 1)], 2, t=0.044, inset=0.018, col=glow, edge=glow, y=-0.12)
    back(w, [(-0.15, -0.24, 1), (-0.17, -0.05), (-0.11, 0.14, 1), (-0.05, 0.05), (0, 0.1, 1), (0.05, 0.05), (0.11, 0.14, 1), (0.17, -0.05), (0.15, -0.24, 1), (0, -0.3, 1)], plate, trim, y=-0.17, t=0.034, inset=0.035, n=2)
    two(lambda s, f: [w.ball((0.075 * s, -0.2, -0.04), (0.028, 0.02, 0.018), glow, sides=6, rings=4), w.horn([(0.12 * s, -0.17, -0.12), (0.22 * s, -0.22, -0.24), (0.25 * s, -0.2, -0.44)], 0.045, plate, trim), w.horn([(0.14 * s, 0.05, 0.05), (0.2 * s, 0.08, 0.2), (0.15 * s, 0.03, 0.36)], 0.042, plate, trim)])
@weapon
def augelmir(w): armblade(w, (0x2c7a5a, 'm'), 'teal', (0x3c9a74, 'm'), 'ice', 'g_ice')  # Arm Blade of Augelmir: sea green, a pale crystal down the blade
@weapon
def drakonid_blade(w): armblade(w, 'blued', 'ice', (0x2c4a78, 'm'), 'g_ice', 'g_blue')  # Drakonid Arm Blade: black-blue steel, its edges and eyes shining ice blue
@weapon
def fist_deity(w):  # Fist of the Deity: one long white blade running past the fist both ways, swept like a wing, light at the hand
    glove(w, 'leather', z0=-0.16, z1=0.09, wide=0.135, deep=0.125); cuff(w, -0.13, 0.05, 'palegold', r=0.145)
    P(w, [(-0.06, -0.62, 1), (-0.14, -0.3), (-0.13, 0.02), (-0.15, 0.36), (-0.02, 0.72), (0.18, 1.02, 1), (0.12, 0.66), (0.1, 0.34), (0.13, 0.12, 1), (0.1, -0.02), (0.12, -0.16, 1), (0.02, -0.34)], 3, t=0.036, inset=0.045, col='white', edge='g_ice', y=-0.16, eth=0.006)
    P(w, [(-0.08, -0.2, 1), (-0.07, 0.1), (-0.07, 0.36), (0.06, 0.74, 1), (0.02, 0.36), (0.02, 0.06), (-0.02, -0.18)], 3, t=0.044, inset=0.02, col='palegold', edge='gold', y=-0.16)
    w.gem((-0.02, -0.21, 0.0), 0.045, 'g_blue', 'palegold', back=False)
@weapon
def greed(w):  # Greed: a snarling head carved of dark wood, the fist in its open jaws, eyes like coals, violet cloth bound round it
    b, l = (0x7a3a16, 'c'), (0xb8642a, 'c'); glove(w, b, z0=-0.3, z1=0.02, wide=0.16, deep=0.15, flare=1.1); cuff(w, -0.15, 0.05, 'violet', r=0.172); cuff(w, -0.29, 0.05, b, r=0.18)
    P(w, [(-0.14, -0.1, 1), (-0.16, 0.08), (-0.1, 0.3), (-0.07, 0.42, 1), (0, 0.38), (0.07, 0.42, 1), (0.1, 0.3), (0.16, 0.08), (0.14, -0.1, 1)], 3, t=0.06, inset=0.05, col=b, edge=l, y=-0.17, eth=0.02) # (the snout)
    P(w, [(-0.12, -0.02, 1), (-0.13, 0.12), (-0.08, 0.32, 1), (0.08, 0.32, 1), (0.13, 0.12), (0.12, -0.02, 1)], 3, t=0.036, inset=0.04, col=b, edge=l, y=0.16, eth=0.014) # (the jaw)
    two(lambda s, f: [w.ball((0.095 * s, -0.215, 0.02), (0.036, 0.024, 0.026), 'g_fire', sides=7, rings=5), w.box((0.1 * s, -0.235, -0.03), (0.075, 0.03, 0.022), l, bev=0.7, rot=(0, math.radians(24) * s, 0)), w.ball((0.045 * s, -0.235, 0.34), 0.018, 'soot', sides=6, rings=4),
                      w.horn([(0.11 * s, -0.17, -0.1), (0.2 * s, -0.25, -0.22), (0.2 * s, -0.24, -0.42)], 0.05, b, l), w.horn([(0.16 * s, -0.08, -0.06), (0.26 * s, -0.08, -0.14), (0.3 * s, -0.04, -0.28)], 0.042, b, l)])
    for k in range(4): w.box((0, -0.235, 0.04 + 0.085 * k), (0.055 - 0.008 * k, 0.022, 0.036), l, bev=0.7)
    two(lambda s, f: [w.spike((0.05 * s, -0.1, 0.37), (0.15 * s, 0.35, 1), 0.13, 0.03, 'bone', 'white'), w.spike((0.06 * s, 0.13, 0.3), (0.2 * s, -0.4, 1), 0.13, 0.03, 'bone', 'white')])
    for z in (0.16, 0.24, 0.32): two(lambda s, f: [w.spike(((0.125 - (z - 0.16) * 0.35) * s, -0.13, z), (0.1 * s, 1, 0.1), 0.1, 0.022, 'bone', 'white'), w.spike(((0.1 - (z - 0.16) * 0.3) * s, 0.14, z - 0.02), (0.1 * s, -1, 0.1), 0.08, 0.02, 'bone', 'white')])
@weapon
def crimson_steel(w):  # Crimson Steel: overlapping blue dragon scales, a black disc with a shining rune on the back, hooked claws
    b, l = (0x1c3c74, 'm'), (0x5a90d8, 'm'); glove(w, b, z0=-0.32, z1=0.1, wide=0.155, deep=0.145, flare=1.25, top=l)
    for k, n in ((0, 7), (1, 7), (2, 7)): fur(w, -0.27 + 0.11 * k, 0.165 - 0.008 * k, n, 0.14, b, l, off=k * 0.45, fat=0.06, lean=-0.9)
    disc = lambda r, y, t, c, e: back(w, arc(0, -0.03, r, 0, 337.5, 15), c, e, y=y, t=t, inset=0.02, n=1)
    disc(0.13, -0.17, 0.03, b, l); disc(0.105, -0.18, 0.032, 'g_blue', 'g_ice'); disc(0.08, -0.185, 0.034, 'black', 'navy')
    w.tube([(0.035, -0.222, 0.02), (-0.03, -0.222, 0.01), (0.03, -0.222, -0.03), (-0.035, -0.222, -0.055), (0.01, -0.222, -0.085)], 0.011, 'g_teal', sides=5)
    for x, L in ((-0.11, 0.42), (-0.035, 0.52), (0.035, 0.52), (0.11, 0.42)): talon(w, x, L, 0.045, b, 'g_ice', hook=0.22, out=0.45)

def lens(w, ring, rim, blade, edge, orb):
    """A pale lamp in a segmented ring on the back of the hand, broad crystal blades running forward from under it (Kinetic Ripper's picture)."""
    glove(w, C(blade) * 0.5, z0=-0.24, z1=0.1, wide=0.145, deep=0.135); cuff(w, -0.23, 0.06, ring, r=0.165)
    for x, L in ((-0.12, 0.5), (0, 0.66), (0.12, 0.5)): P(w, [(x - 0.06, 0.02, 1), (x * 1.4 - 0.07, 0.26), (x * 1.8, 0.08 + L, 1), (x * 1.4 + 0.07, 0.26), (x + 0.06, 0.02, 1)], 2, t=0.034, inset=0.034, col=blade, edge=edge, y=-0.1 - (0.03 if x == 0 else 0), eth=0.006)
    around(10, lambda c, s, k: w.box((c * 0.115, -0.175, -0.04 + s * 0.115), (0.034, 0.03, 0.026), C(ring) * (1.12 if k % 2 else 0.9), rim, bev=0.4, rot=(0, -math.atan2(s, c) + math.pi / 2, 0)))
    w.ball((0, -0.17, -0.04), (0.09, 0.055, 0.09), orb, sides=11, rings=6, top=C('g_white')); two(lambda s, f: w.box((0.05 * s, -0.17, 0.1), (0.03, 0.03, 0.035), 'bronze', rim, bev=0.5))
@weapon
def kinetic_ripper(w): lens(w, 'gold', 'palegold', (0x3a9ca0, 'm'), 'g_ice', 'g_ice')  # Kinetic Ripper: gold round a pale lamp, blades of teal crystal
@weapon
def masticator(w): kinetic_ripper(w)  # The Masticator: the same picture

def idol(w, metal, trim, dark, orb, eye):
    """A stern golden face over the knuckles, a white orb cupped above its brow (Golden Saronite Dragon's picture)."""
    m = C(metal); glove(w, dark, z0=-0.28, z1=0.08, wide=0.15, deep=0.14, flare=1.15); cuff(w, -0.27, 0.05, metal, r=0.172)
    w.ball((0, -0.165, -0.14), (0.07, 0.06, 0.07), orb, sides=11, rings=6, top=C('g_white')); two(lambda s, f: w.horn([(0.03 * s, -0.17, -0.04), (0.12 * s, -0.18, -0.08), (0.125 * s, -0.18, -0.18), (0.06 * s, -0.18, -0.25)], 0.036, metal, trim))
    back(w, [(-0.15, -0.06, 1), (-0.16, 0.06), (-0.1, 0.18), (0, 0.34, 1), (0.1, 0.18), (0.16, 0.06), (0.15, -0.06, 1), (0, -0.02)], metal, trim, y=-0.17, t=0.04, inset=0.04)
    two(lambda s, f: [w.box((0.075 * s, -0.215, 0.015), (0.062, 0.028, 0.02), m * 1.2, trim, bev=0.7, rot=(0, math.radians(20) * s, 0)), w.ball((0.07 * s, -0.212, 0.052), (0.03, 0.014, 0.014), eye, sides=6, rings=4), w.box((0.06 * s, -0.205, 0.13), (0.045, 0.022, 0.03), m, trim, bev=0.7, rot=(0, math.radians(-30) * s, 0))])
    w.box((0, -0.22, 0.09), (0.022, 0.034, 0.06), m * 1.15, trim, bev=0.6)
    for x, L in ((-0.13, 0.42), (0.13, 0.42)): talon(w, x, L, 0.05, metal, trim, hook=0.14, out=0.5)
    P(w, [(-0.055, 0.1, 1), (-0.065, 0.36), (0, 0.66, 1), (0.065, 0.36), (0.055, 0.1, 1)], 2, t=0.03, inset=0.035, col=metal, edge=trim, y=-0.1, eth=0.006)
@weapon
def saronite_dragon(w): idol(w, 'gold', 'palegold', 'crimson', 'g_white', 'g_yellow')  # Golden Saronite Dragon
@weapon
def insanitys_grip(w): saronite_dragon(w)  # Insanity's Grip: the same picture
@weapon
def deliriums_touch(w): saronite_dragon(w)  # Delirium's Touch: the same picture
@weapon
def spinebreaker(w):  # The Spinebreaker: a white shield of a plate rimmed in gold, a green stone in it, a crescent blade curving round its foot
    glove(w, 'steel', z0=-0.26, z1=0.1, wide=0.145, deep=0.135); cuff(w, -0.25, 0.05, 'gold', r=0.166)
    P(w, [(-0.34, -0.2, 1), (-0.25, 0.04), (-0.13, 0.2), (0.02, 0.24), (0.16, 0.18), (0.27, 0.0), (0.38, -0.14, 1), (0.42, 0.14), (0.3, 0.42), (0.08, 0.56), (-0.14, 0.52), (-0.32, 0.32), (-0.4, 0.06)], 3, t=0.034, inset=0.05, col='steel', edge='white', y=-0.13, eth=0.006)
    back(w, [(-0.15, -0.22, 1), (-0.19, 0.0), (-0.16, 0.2), (0, 0.32, 1), (0.16, 0.2), (0.19, 0.0), (0.15, -0.22, 1), (0, -0.26)], 'cloud', 'gold', y=-0.17, t=0.034, inset=0.03)
    P(w, [(-0.12, 0.06, 1), (-0.02, 0.12), (0.12, 0.04, 1), (0.13, 0.14), (0, 0.26, 1), (-0.12, 0.17)], 3, t=0.012, inset=0.012, col='navy', edge='blue', y=-0.205)
    w.gem((0, -0.2, -0.06), 0.062, 'g_green', 'steel', back=False, sides=10); two(lambda s, f: w.ball((0.1 * s, -0.2, 0.0), 0.018, 'gold', sides=6, rings=4))
@weapon
def facebreaker(w):  # The Facebreaker: a great stitched mitt of brown hide, grey spikes thrust up through its knuckles
    b, s1 = (0x8a4420, 'c'), (0xc88a58, 'c'); glove(w, b, z0=-0.32, z1=0.17, wide=0.19, deep=0.175, flare=1.08, top=(0xa85a2c, 'c')); w.ball((0.17, 0.03, 0.06), (0.06, 0.08, 0.12), b, sides=8, rings=5, top=(0xa85a2c, 'c'))
    cuff(w, -0.3, 0.06, b, r=0.2); cuff(w, -0.2, 0.03, 'leatherdark', r=0.185)
    for k in range(7): w.tube([(-0.035, -0.182 + 0.004 * k, -0.15 + 0.045 * k), (0.035, -0.186 + 0.004 * k, -0.135 + 0.045 * k)], 0.011, s1, sides=5)
    around(14, lambda c, s, k: w.box((c * 0.188, s * 0.176, -0.2), (0.012, 0.012, 0.024), s1, bev=0.6))
    for x, y, z, L in ((-0.12, -0.1, 0.12, 0.24), (-0.04, -0.13, 0.15, 0.28), (0.05, -0.13, 0.15, 0.28), (0.13, -0.09, 0.12, 0.24), (-0.09, 0.02, 0.17, 0.24), (0.0, 0.0, 0.18, 0.28), (0.09, 0.02, 0.17, 0.24), (-0.12, -0.15, 0.02, 0.2), (0.12, -0.15, 0.02, 0.2)): w.spike((x, y, z), (x * 2.2, y * 2.4, 0.35 + z * 3.4), L, 0.046, 'grey', 'white', sides=6)

def maw(w, bone, bonelit, steel, glow, core):
    """Two long ribbed jaws closing on a shard of light, dark saronite between them (Black Bruise's picture)."""
    glove(w, C(steel) * 0.8, z0=-0.28, z1=0.1, wide=0.145, deep=0.135, flare=1.15); w.gem((0, -0.17, -0.14), 0.06, 'gemblue' if glow != 'g_violet' else 'g_violet', bone, back=False, tall=1.3)
    for s in (1, -1):
        w.horn([(0.12 * s, -0.12, -0.26), (0.21 * s, -0.17, 0.0), (0.2 * s, -0.16, 0.34), (0.05 * s, -0.08, 0.72)], 0.075, bone, bonelit, sides=7)
        for k in range(5): q = k / 4; w.spike((0.205 * s - 0.02 * s * q, -0.17, -0.05 + 0.4 * q), (s, -0.35, 0.5), 0.13, 0.034, bone, bonelit, sides=4)
        w.horn([(0.1 * s, -0.13, 0.05), (0.13 * s, -0.17, 0.2), (0.03 * s, -0.12, 0.5)], 0.04, steel, glow, squash=0.6)
    back(w, [(-0.12, -0.08, 1), (-0.1, 0.06), (0, 0.0, 1), (0.1, 0.06), (0.12, -0.08, 1), (0, -0.14)], bone, bonelit, y=-0.17, t=0.028)
    w.crystal((0, -0.13, 0.06), (0, -0.05, 1), 0.46, 0.075, core, glow); two(lambda s, f: w.crystal((0.03 * s, -0.14, 0.08), (0.45 * s, -0.2, 1), 0.24, 0.036, core, glow))
@weapon
def black_bruise(w): maw(w, (0x5a4638, 'c'), 'boneold', 'black', 'g_ice', 'g_teal')  # Black Bruise: jaws of brown bone, black metal, a blue shard burning in them
@weapon
def keleseths_seducer(w): black_bruise(w)  # Keleseth's Seducer: the same picture

def plated(w, plate, lit, glow, trim, blade=None):
    """A heavy gauntlet of lapped plates, three slits of light in its crest, a spade of a blade over the knuckles and a curved claw each side (Pugius's pictures)."""
    c = C(plate); glove(w, c * 0.6, z0=-0.3, z1=0.1, wide=0.155, deep=0.145, flare=1.2)
    back(w, [(-0.15, -0.36, 1), (-0.2, -0.18), (-0.16, -0.06), (0, 0.0, 1), (0.16, -0.06), (0.2, -0.18), (0.15, -0.36, 1), (0.05, -0.3), (0, -0.42, 1), (-0.05, -0.3)], plate, trim, y=-0.185, t=0.045, inset=0.04)
    for x in (-0.085, 0, 0.085): w.ball((x, -0.226, -0.2 + abs(x) * 0.4), (0.021, 0.018, 0.055), glow, sides=7, rings=5)
    back(w, [(-0.15, -0.06, 1), (-0.16, 0.08), (0, 0.15, 1), (0.16, 0.08), (0.15, -0.06, 1), (0, -0.1)], lit, trim, y=-0.17, t=0.04, inset=0.03); two(lambda s, f: w.ball((0.1 * s, -0.205, 0.02), 0.018, trim, sides=6, rings=4))
    P(w, [(-0.06, 0.08, 1), (-0.07, 0.2), (-0.16, 0.3, 1), (-0.1, 0.52), (0, 0.76, 1), (0.1, 0.52), (0.16, 0.3, 1), (0.07, 0.2), (0.06, 0.08, 1)], 2, t=0.036, inset=0.045, col=blade or lit, edge=trim, y=-0.14, eth=0.006)
    P(w, [(0, 0.24, 1), (-0.035, 0.36, 1), (0, 0.6, 1), (0.035, 0.36, 1)], 1, t=0.044, inset=0.012, col=glow, edge=glow, y=-0.14)
    two(lambda s, f: [w.horn([(0.15 * s, -0.08, 0.02), (0.29 * s, -0.12, 0.14), (0.32 * s, -0.08, 0.34), (0.22 * s, 0.0, 0.56)], 0.06, plate, trim, sides=7, squash=0.7), w.horn([(0.16 * s, -0.12, -0.2), (0.27 * s, -0.16, -0.22), (0.33 * s, -0.12, -0.08)], 0.05, plate, trim, squash=0.7)])
    w.horn([(0, 0.12, 0.08), (0.0, 0.2, 0.22), (0.0, 0.14, 0.42)], 0.055, plate, trim, squash=0.7)
@weapon
def pugius(w): plated(w, (0x24407c, 'm'), (0x3c62a8, 'm'), 'g_ice', 'ice')  # Pugius, Fist of Defiance: deep blue plates edged in ice, slits of pale fire
@weapon
def splintershard(w): plated(w, (0x4a7a8c, 'm'), (0x88b8c4, 'm'), 'g_teal', 'white', blade='ice')  # Splintershard: as its picture, grey-teal plates, a blade of ice
@weapon
def abom_knuckles(w): plated(w, (0x6a2418, 'm'), (0xa04028, 'm'), 'g_fire', 'copper')  # Abomination Knuckles: rust-red plates, a coal in the blade
