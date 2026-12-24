# What professions gather out in the zones (src/engine/gather.ts): six mineral veins, six herbs and a school of fish, one of
# each a tier, from WoW's own pictures (docs/professions.md has the census). A vein is one rock, as WoW's: broad and ledged below, a tapering
# flat-topped block above, in each ore's colours with its own crystals; adamantite's a round faceted boulder under a crown of them.
#
#   python scripts/blender/lm_gather.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from propkit import Kit, Paint
from mathutils import Vector

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]

def crystal(k, loc, rot, r, h, paint, tip=0.35, n=6):
    """A pointed crystal, growing out of `loc` along its own Z turned by `rot`, widest near its tip."""
    m = k.mark()
    k.cyl(r * 0.62, r, h * (1 - tip), n=n, paint=paint, cap=False); k.cyl(r, 0, h * tip, (0, 0, h * (1 - tip)), n=n, paint=paint, cap=False)
    k.group(m, rot=rot); k.group(m, loc=loc)

def vein(name, foot, rock, crack, seed, crystals):
    """The tall ledged rock every vein but adamantite's is."""
    k = Kit(name, seed); k.fine = 0.34
    k.cyl(0.62, 0.8, 0.8, (0, 0, -0.08), n=8, paint=foot, jitter=0.12, rings=2)
    k.cyl(0.8, 0.64, 0.2, (0, 0, 0.72), n=8, paint=rock, jitter=0.08)
    k.cyl(0.68, 0.42, 0.95, (0.04, 0.12, 0.76), n=7, paint=rock, jitter=0.1, rings=3)
    k.box((0.5, 0.5, 0.8), (0.6, 0.04, 0.36), (0, 4, 20), paint=rock, taper=0.75, jitter=0.12, bevel=0.05)
    k.box((0.46, 0.5, 0.5), (-0.58, 0.08, 0.6), (0, -6, -15), paint=rock, taper=0.7, jitter=0.12, bevel=0.05)
    k.box((0.86, 0.36, 0.82), (-0.1, -0.55, 0.0), (3, 0, -8), paint=foot, taper=0.88, jitter=0.1, bevel=0.05)
    k.box((0.42, 0.34, 0.56), (0.42, -0.58, 0.0), (0, 0, 24), paint=foot, taper=0.82, jitter=0.1, bevel=0.04)
    for x, y, z, r in ((0.3, -0.34, 1.3, 0.06), (0.21, -0.42, 1.22, 0.045), (0.38, -0.32, 1.2, 0.04), (-0.34, -0.62, 0.8, 0.05), (-0.24, -0.66, 0.78, 0.035)): k.ball(r, (x, y, z), (1.3, 1, 0.8), paint=crack, sub=1) # (a seam of ore showing in a crack)
    for c in crystals: crystal(k, *c)
    return k

def copper():
    c = Paint('#d8801e', top='#f0a83e', dark=0.75, blotch=0.35, var='#b85c14', edge=0.3)
    return vein('gn_ore_1', Paint('#3e2e20', top='#52402e', dark=0.5, blotch=0.35), Paint('#62503c', top='#76624c', dark=0.65, blotch=0.35), c, 11, [
        # (Seen from above in the game: the metal comes out of the top too, on every vein.)
        ((0.14, -0.02, 1.56), (16, 22, 0), 0.3, 0.42, c, 0.35, 4), ((-0.2, 0.2, 1.5), (-10, -28, 0), 0.24, 0.38, c, 0.35, 4), ((0.5, -0.42, 0.8), (34, 24, 0), 0.26, 0.36, c, 0.35, 4),
        ((-0.2, -0.52, 0.86), (50, 10, -14), 0.34, 0.46, c, 0.3, 4), ((0.74, -0.12, 0.5), (18, 82, 0), 0.18, 0.34, c, 0.3, 4), ((-0.72, -0.5, -0.02), (0, -70, 20), 0.15, 0.32, c, 0.35, 4), ((0.28, -0.12, 1.5), (30, 14, 0), 0.1, 0.26, c, 0.35, 4)])
def iron():
    c = Paint('#8e7274', top='#b09294', dark=0.7, blotch=0.2, edge=0.3)
    return vein('gn_ore_2', Paint('#3c3a3c', top='#585458', dark=0.5, blotch=0.35), Paint('#4a484c', top='#6a686c', dark=0.62, blotch=0.3), c, 12, [
        ((0.12, 0.08, 1.56), (10, 14, 0), 0.2, 0.52, c), ((-0.16, 0.2, 1.52), (-6, -30, 0), 0.16, 0.42, c),
        ((0.16, -0.62, 0.7), (46, 12, 0), 0.2, 0.44, c), ((0.58, -0.34, 0.86), (34, 40, 0), 0.17, 0.4, c), ((-0.5, -0.3, 0.92), (30, -36, 0), 0.15, 0.36, c)])
def mithril():
    c = Paint('#c46a2c', top='#dc8a4c', dark=0.75, blotch=0.3, var='#b04a24', edge=0.3)
    return vein('gn_ore_3', Paint('#26384a', top='#3a5068', dark=0.5, blotch=0.35), Paint('#3e566e', top='#56728c', dark=0.65, blotch=0.3), Paint('#a4d8ff', dark=1, glow=('#6ab0f0', 0.3)), 13, [
        ((-0.42, -0.28, 0.86), (16, -26, 0), 0.24, 1.0, c, 0.24), ((-0.22, -0.5, 0.8), (22, -8, 0), 0.18, 0.72, c), ((-0.62, -0.42, 0.42), (24, -34, 0), 0.17, 0.56, c), ((0.72, -0.28, 0.24), (20, 48, 0), 0.13, 0.42, c)])
def thorium():
    c = Paint('#18b87a', dark=0.9, glow=('#0c9058', 0.2))
    return vein('gn_ore_4', Paint('#144e38', top='#227456', dark=0.55, blotch=0.35), Paint('#206a50', top='#349074', dark=0.65, blotch=0.3), c, 14, [
        ((0.08, 0.04, 1.56), (12, 12, 0), 0.19, 0.5, c), ((-0.16, 0.2, 1.52), (-8, -28, 0), 0.15, 0.4, c),
        ((0.62, -0.32, 0.66), (28, 40, 0), 0.17, 0.38, c), ((0.46, -0.34, 1.06), (30, 30, 0), 0.13, 0.3, c), ((-0.62, -0.12, 1.0), (14, -34, 0), 0.18, 0.42, c)])
def adamantite():
    k = Kit('gn_ore_5', 15); k.fine = 0.34
    rock, shard = Paint('#1a1c50', top='#323e8a', dark=0.6, blotch=0.45, var='#4a3a86', edge=0.35), Paint('#2c98c4', top='#5cc4e4', dark=0.85, glow=('#1a6c98', 0.2))
    k.ball(0.76, (0, 0, 0.66), (1, 0.92, 1.0), paint=rock, sub=2, jitter=0.12)
    for i in range(30): a = i * 2.4; z = 0.12 + (i % 7) * 0.18; w = math.sqrt(max(0.02, 0.5 - (z - 0.66) ** 2)); k.ball(0.2, (math.cos(a) * w, math.sin(a) * w * 0.92, z), paint=rock, sub=1, jitter=0.1)
    for loc, rot, r, h in (((0.06, 0, 1.28), (8, 6, 0), 0.17, 0.72), ((-0.22, -0.06, 1.24), (14, -24, 0), 0.12, 0.44), ((0.1, -0.7, 0.8), (78, 6, 0), 0.12, 0.24), ((-0.5, -0.5, 0.74), (66, -40, 0), 0.09, 0.22), ((0.72, -0.24, 0.5), (30, 74, 0), 0.08, 0.26), ((-0.3, -0.62, 0.2), (96, -20, 0), 0.08, 0.24), ((-0.62, 0.1, 1.1), (0, -50, 0), 0.1, 0.24)): crystal(k, loc, rot, r, h, shard)
    return k
def saronite():
    c = Paint('#0ea088', top='#28c4aa', dark=0.85, glow=('#087460', 0.2))
    return vein('gn_ore_6', Paint('#081a1c', top='#103034', dark=0.6, blotch=0.4), Paint('#0b2628', top='#164044', dark=0.65, blotch=0.4), c, 16, [
        ((0.3, -0.1, 1.44), (16, 34, 0), 0.24, 0.48, c, 0.4, 5), ((-0.24, -0.02, 1.36), (6, -52, 0), 0.17, 0.42, c, 0.4, 5), ((0.02, 0.1, 1.62), (0, 4, 0), 0.13, 0.22, c, 0.4, 5), ((-0.46, -0.46, 0.62), (52, -40, 0), 0.16, 0.34, c, 0.4, 5), ((0.8, -0.1, 0.52), (14, 74, 0), 0.17, 0.36, c, 0.4, 5)])

def petal(k, base, turn, tilt, long, wide, paint, bend=0.3, thick=0.028, steps=4, n=6):
    """A petal or leaf from `base`, out along `turn` (degrees), `tilt` up from the ground, bending over as it goes."""
    a = math.radians(turn); pts, el = [Vector(base)], math.radians(tilt)
    for i in range(steps): pts.append(pts[-1] + Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el))) * (long / steps)); el -= bend
    shape = [0.35, 0.95, 1.0, 0.66, 0.05] if steps == 4 else [0.4] + [1.0] * (steps - 1) + [0.05]
    k.tube(pts, [wide * s for s in shape], paint, n=n, flat=(1, thick / max(0.01, wide)))
    return pts

def peacebloom():
    k = Kit('gn_herb_1', 21); k.fine = 9
    white, stem, leaf, eye = Paint('#8494dc', top='#c4d0fa', dark=0.92, blotch=0.12, smooth=True), Paint('#6a7a20', top='#8c9a2c', dark=0.7), Paint('#8a9a1c', top='#c4c83a', dark=0.75, blotch=0.3, smooth=True), Paint('#8aa040', top='#c8cc58', dark=0.95)
    for x, y, h, s, lean in ((-0.34, -0.16, 0.62, 1.05, -14), (0.34, -0.1, 0.82, 1.15, 12), (0.0, 0.26, 0.98, 0.8, 0)):
        top = Vector((x, y, h)); k.tube([(x * 0.2, y * 0.2, 0), (x * 0.6, y * 0.6, h * 0.55), top], [0.035, 0.03, 0.03], stem, n=5); m = k.mark()
        for i in range(9): petal(k, (0, 0, 0), i * 40, 62, 0.32 * s, 0.1 * s, white, 0.16)
        k.ball(0.07 * s, (0, 0, 0.04), paint=eye); k.group(m, rot=(16, lean, 0)); k.group(m, loc=top)
    for i in range(7): petal(k, (0, 0, 0.03), i * 51 + 14, 62 - (i % 2) * 24, 0.5, 0.12, leaf, 0.42)
    return k
def kingsblood():
    k = Kit('gn_herb_2', 22); k.fine = 9
    purple, pink, leaf = Paint('#4a2a96', top='#7448c8', dark=0.7, blotch=0.3, smooth=True), Paint('#9a3a92', top='#d060b0', dark=0.75, blotch=0.3, smooth=True), Paint('#2c5a5c', top='#4e8a80', dark=0.65, blotch=0.35, smooth=True)
    for ring, n, r, z, tilt in ((0, 9, 0.34, 0.12, 66), (1, 7, 0.22, 0.26, 78), (2, 5, 0.1, 0.36, 88)):
        for i in range(n): a = i * 360 / n + ring * 22; petal(k, (math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r, z), a, tilt + 6, 0.36, 0.14, pink if (i + ring) % 3 == 0 else purple, 0.5)
    for i in range(12): petal(k, (0, 0, 0.04), i * 30, 42 - (i % 2) * 16, 0.5, 0.12, leaf, 0.3)
    return k
def sungrass():
    k = Kit('gn_herb_3', 23); k.fine = 9
    green, gold, tip = Paint('#4c8a18', top='#9cb42a', dark=0.7, blotch=0.3), Paint('#b07a28', top='#f0c850', dark=0.7, blotch=0.3), Paint('#7a9a20', top='#ecd860', dark=0.7, blotch=0.3)
    for i in range(44):
        a, r = i * 137.5, 0.02 + 0.2 * math.sqrt(i / 44); lean = 88 - i * 0.5; petal(k, (math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r, -0.02), a, lean, 0.85 + (i * 7 % 10) * 0.07, 0.026, (gold, green, tip)[i % 3], 0.1, 0.018, n=4)
    return k
def dreamfoil():
    k = Kit('gn_herb_4', 24); k.fine = 9
    leaf, plume, vein_ = Paint('#2c7a1c', top='#58b42e', dark=0.65, blotch=0.35), Paint('#3a4a80', top='#7484b8', dark=0.7, blotch=0.3), Paint('#c0cce8', top='#e4ecff', dark=0.95)
    for i in range(7): # (jagged green leaves, low)
        a = i * 51 + 8; p = petal(k, (0, 0, 0.03), a, 30, 0.72, 0.1, leaf, 0.26)
        for j, q in enumerate(p[1:4]):
            for s in (-1, 1): petal(k, q, a + s * 58, 14, 0.24 - j * 0.04, 0.05, leaf, 0.2, steps=2, n=4)
    for a, tilt, long in ((90, 84, 0.95), (200, 26, 0.85), (-20, 32, 0.8), (145, 58, 0.62)): # (blue-grey plumes, pale down the middle, barbed)
        p = petal(k, (0, 0, 0.08), a, tilt, long, 0.1, plume, 0.06); k.tube([q + Vector((0, -0.012, 0.03)) for q in p[:4]], [0.018, 0.018, 0.014, 0.008], vein_, n=4)
        for j, q in enumerate(p[:4]):
            for s in (-1, 1): petal(k, q, a + s * 40, tilt * 0.75 + 8, 0.3, 0.055, plume, 0.05, steps=2, n=4)
    return k
def terocone():
    k = Kit('gn_herb_5', 25); k.fine = 9
    shell, light = Paint('#48c090', top='#c4ffe4', dark=0.9, glow=('#3cc494', 0.35)), Paint('#2a4a3c', top='#3e6a54', dark=0.6)
    k.ball(0.17, (0, 0, 0.05), (1, 1, 0.6), paint=light)
    for a, tilt, h, r in ((-16, 42, 0.92, 0.25), (196, 24, 0.7, 0.22), (118, 58, 0.55, 0.17)): # (three pointed husks, one far the longest)
        m = k.mark(); k.cyl(r * 0.35, r, h * 0.34, n=6, paint=shell, cap=False); k.cyl(r, 0, h * 0.66, (0, 0, h * 0.34), n=6, paint=shell, cap=False); k.group(m, rot=(0, 90 - tilt, 0)); k.group(m, rot=(0, 0, a)); k.group(m, loc=(math.cos(math.radians(a)) * 0.08, math.sin(math.radians(a)) * 0.08, 0.13))
    return k
def lichbloom():
    k = Kit('gn_herb_6', 26); k.fine = 9
    leaf, vine, mote = Paint('#0b4a70', top='#2f8fc0', dark=0.75, blotch=0.3, smooth=True, edge=0.2), Paint('#0c3440', top='#1c5a68', dark=0.7, blotch=0.3, smooth=True), Paint('#e8ffff', dark=1, glow=('#c8ffff', 1.0))
    for i in range(22): a = i * 137.5; petal(k, (math.cos(math.radians(a)) * 0.22, math.sin(math.radians(a)) * 0.22, 0.05), a, 48 - (i % 4) * 14, 0.42 + (i % 4) * 0.09, 0.13, leaf, 0.24)
    def curl(x, y, h, turn, size, r): # (a tendril up and over into a coil, a mote of light at its end)
        a = math.radians(turn); pts = [Vector((x, y, 0.03)), Vector((x - math.cos(a) * 0.08, y - math.sin(a) * 0.08, h * 0.4)), Vector((x + math.cos(a) * 0.02, y, h * 0.8))]; c = pts[-1] + Vector((math.cos(a) * size, math.sin(a) * size, 0)); s = size
        for i in range(1, 12): t = math.pi - i * 0.52; s = size * (1 - i * 0.062); pts.append(c + Vector((math.cos(a) * math.cos(t) * s, math.sin(a) * math.cos(t) * s, math.sin(t) * s)))
        k.tube(pts, [r * (1 - 0.055 * i) for i in range(len(pts))], vine, n=5); k.ball(0.036, pts[-1], paint=mote, sub=1)
    curl(0, 0.05, 1.05, 180, 0.19, 0.045); curl(-0.12, 0, 0.62, 205, 0.13, 0.034); curl(0.12, -0.04, 0.62, -10, 0.14, 0.034); curl(0.05, -0.14, 0.42, -70, 0.1, 0.026); curl(-0.12, -0.12, 0.36, -130, 0.09, 0.024); curl(-0.2, 0.08, 0.5, 160, 0.11, 0.028); curl(0.2, 0.1, 0.5, 30, 0.1, 0.028); curl(0.0, 0.0, 0.78, 20, 0.14, 0.034)
    return k

def school():
    """A school of fish: a few of them, nose to tail round a ring (the water's rings and glints are drawn: src/ui/gatherNodes.ts)."""
    k = Kit('gn_fish', 27); k.fine = 9
    back, belly = Paint('#4a7a8c', top='#8cc0d0', dark=0.9, blotch=0.2, smooth=True), Paint('#c8dce0', top='#e8f4f4', dark=0.95)
    for i in range(7):
        a, r, s = i * 51.4, 0.55 + (i * 3 % 4) * 0.16, 0.8 + (i % 3) * 0.22; m = k.mark()
        k.tube([(-0.2, 0, 0), (-0.12, 0, 0), (0.02, 0, 0), (0.14, 0, 0), (0.21, 0, 0)], [0.018, 0.06, 0.09, 0.065, 0.018], back, n=6, flat=(0.9, 1)); k.ball(0.045, (0.03, 0, -0.03), (1.8, 0.7, 0.6), paint=belly)
        for t in (-1, 1): k.tube([(-0.19, 0, 0), (-0.29, 0, 0.06 * t)], [0.018, 0.034], back, n=4, flat=(0.3, 1))
        k.group(m, rot=(0, 0, 90 + a), scale=s); k.group(m, loc=(math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r, 0))
    return k

ALL = {'copper': copper, 'iron': iron, 'mithril': mithril, 'thorium': thorium, 'adamantite': adamantite, 'saronite': saronite, 'peacebloom': peacebloom, 'kingsblood': kingsblood, 'sungrass': sungrass, 'dreamfoil': dreamfoil, 'terocone': terocone, 'lichbloom': lichbloom, 'school': school}
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
