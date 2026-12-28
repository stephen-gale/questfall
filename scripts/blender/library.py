# The Lore Library (Steve, 2026-12-27: "a library model we could put in cities to house it"): one building in every capital, the
# Horde's own in Orgrimmar and Thunder Bluff, as the trainers' halls are. Original designs, no WoW building behind them. Each is told
# by the great open book over its door, leaning up to the camera. Its front toward -Y. Ship with `node scripts/landmarks.mjs <out dir>`.
#   lm_library       a pale stone reading hall under a blue tiled roof, tall lit windows between buttresses, a glazed lantern on the ridge
#   lm_org_library   the orcs': daub over grey boulders, red tiles, the book held up between two tusks
#
#   python3.11 scripts/blender/library.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from capitalkit import *
import lm_orgrimar as og

PAGE, INK, RIBBON = P('#e6d9b4', '#f4eaca', 0.9, 0.08), P('#6a543a', None, 0.95, 0.05), P('#a3201c', '#c23028', 0.85, 0.1)
COVERS = [P('#8a2a20', '#a83a2c', 0.8, 0.15), P('#2c4c80', '#3a62a0', 0.8, 0.15), P('#3e6a34', '#528444', 0.8, 0.15), P('#7a5428', '#96703a', 0.8, 0.15)]
GLOWP = Paint('#ffd890', dark=1.0, glow=('#ffb850', 0.7))

def book(k, at, w=2.6, h=1.9, tilt=58, cover=None, s=1.0):
    """A great open book, standing at `at` (the foot of its spine), leaning back so its pages face up and out."""
    m = k.mark(); half = w / 2
    for q in (-1, 1):
        k.box((half + 0.12, h + 0.26, 0.12), (q * (half + 0.12) / 2, h / 2, 0), rot=(0, -q * 7, 0), paint=cover or COVERS[1])
        top = [(q * half * t, 0.16 + 0.34 * math.sin(math.pi * min(1, t * 1.25 + 0.06)) ** 0.8 * (1 - 0.45 * t) + 0.08 * t) for t in (0.0, 0.12, 0.28, 0.46, 0.64, 0.82, 1.0)]
        k.prism([(q * half, 0.1), (0, 0.06)] + top, 0.02, h - 0.02, PAGE)
        for i in range(6):
            y = h * (0.84 - i * 0.135)
            for (x0, z0), (x1, z1) in zip(top[2:5], top[3:6]):
                e = 0.55 if i == 5 and abs(x1) > half * 0.7 else 1.0; k.mesh([(x0, y, z0 + 0.025), (x0 + (x1 - x0) * e, y, z1 + 0.025), (x0 + (x1 - x0) * e, y - 0.085, z1 + 0.025), (x0, y - 0.085, z0 + 0.025)], [[0, 1, 2, 3]], INK)
        for y in (0.0, h): k.box((0.3, 0.3, 0.2), (q * (half + 0.06), y, 0.03 + half * 0.12), paint=GOLD)
    k.box((0.2, h + 0.3, 0.16), (0, h / 2, -0.03), paint=GOLD); k.box((0.16, h * 0.55, 0.05), (0.02, h * 0.12, 0.24), rot=(-6, 0, 0), paint=RIBBON)
    k.group(m, rot=(tilt, 0, 0), scale=s); k.group(m, loc=at)

def stack(k, x, y, n=4, s=1.0, z=0.0):
    """Big old books in a heap, no two square to each other."""
    for i in range(n):
        w, d, h = 0.62 * s * k.r.uniform(0.85, 1.1), 0.46 * s * k.r.uniform(0.85, 1.1), 0.17 * s; a = k.r.uniform(-28, 28); c = COVERS[(i + n) % 4]
        k.box((w * 0.94, d * 0.92, h), (x, y, z), rot=(0, 0, a), paint=PAGE); [k.box((w, d, 0.045 * s), (x, y, z + q), rot=(0, 0, a), paint=c) for q in (0, h - 0.03 * s)]
        r = math.radians(a); k.box((0.06 * s, d, h + 0.01), (x - math.cos(r) * w / 2, y - math.sin(r) * w / 2, z), rot=(0, 0, a), paint=c); z += h + 0.015

def lectern(k, x, y, turn=0):
    m = k.mark(); k.cyl(0.3, 0.24, 0.12, (0, 0, 0), n=8, paint=TIMBER_D); k.cyl(0.1, 0.08, 0.85, (0, 0, 0.1), n=6, paint=TIMBER); k.box((0.75, 0.55, 0.08), (0, 0, 0.95), rot=(28, 0, 0), paint=TIMBER)
    book(k, (0, -0.24, 0.98), 2.4, 1.7, 28, COVERS[0], 0.32); k.at(m, x, y, 0, turn)

def tall_window(k, x, y, z, w, h, side=False):
    """A tall round-headed window, lit, two lights and a bar across; on the front, or (`side`) on an end wall."""
    m = k.mark(); s = w / 2; hh = h - s; o = lambda q: [(-s - q, -q), (s + q, -q)] + [(math.cos(math.pi * i / 8) * (s + q), hh + math.sin(math.pi * i / 8) * (s + q)) for i in range(9)]
    k.prism(o(0.16), -0.12, 0.2, k.st.trim); k.prism(o(0), -0.18, 0.2, GLOWP); k.box((0.07, 0.1, h), (0, -0.2, 0), paint=TIMBER_D); [k.box((w, 0.1, 0.07), (0, -0.2, h * t), paint=TIMBER_D) for t in (0.3, 0.62)]
    k.box((w + 0.5, 0.34, 0.14), (0, -0.1, -0.22), paint=k.st.trim); k.group(m, rot=(0, 0, side * 90)); k.group(m, loc=(x, y, z))

def library():
    k = Cap('lm_library', 620, WHITE); w, d, h = 7.0, 4.4, 3.7; F = -d / 2
    k.house(w + 0.5, d + 0.5, 0, 0.45, 1, nw=6, nd=4, corners=False); k.house(w, d, 0.4, h, 5, nw=6, nd=4)
    k.box((w + 0.25, d + 0.25, 0.22), (0, 0, h - 0.1), paint=k.st.trim)
    for s in (-1, 1):  # buttresses, and the windows between them
        for x in (3.3, 1.75): k.box((0.42, 0.62, 2.5), (s * x, F - 0.22, 0.2), paint=k.st.foot, taper=0.8); k.box((0.5, 0.7, 0.16), (s * x, F - 0.18, 2.6), paint=k.st.trim)
        tall_window(k, s * 2.52, F, 1.05, 0.85, 2.1); [tall_window(k, s * w / 2, y, 1.05, 0.8, 2.1, s) for y in (-1.05, 1.05)]
    m = k.mark(); k.pitched(d / 2, h, 2.3, -w / 2 - 0.3, w / 2 + 0.3, BLUE_R, rows=6, ends=PLASTER, sag=0.06, over=0.45); k.group(m, rot=(0, 0, 90))
    # The porch: a gabled bay stepping out, the door in it and the book over that.
    B = F - 1.0; m = k.mark(); k.house(2.9, 1.7, 0, 3.4, 5, at=(0, B + 0.85), nw=3, nd=2)
    k.round_door(B - 0.1, 1.25, 2.25, 0.3); k.steps(B - 0.1, 2, 1.9, rise=0.15); k.box((3.2, 0.5, 0.2), (0, B + 0.1, 3.25), paint=k.st.trim)
    k.pitched(1.45, 3.4, 1.4, B - 0.02, 0.2, BLUE_R, rows=4, ends=PLASTER, over=0.3)
    for s in (-1, 1): k.box((0.26, 1.0, 0.3), (s * 0.8, B - 0.4, 2.74), paint=k.st.trim); k.cyl(0.12, 0.16, 0.34, (s * 1.12, B - 0.32, 2.05), n=6, paint=GLOWP); k.cyl(0.24, 0.03, 0.2, (s * 1.12, B - 0.32, 2.39), n=6, paint=IRON); k.box((0.07, 0.4, 0.07), (s * 1.12, B - 0.15, 2.58), paint=IRON)
    book(k, (0, B - 0.62, 3.02), 2.7, 1.75, 56)
    # The glazed lantern on the ridge, for reading by day.
    z = h + 2.05; k.cyl(0.95, 0.9, 0.5, (0, 0, z - 0.2), n=8, paint=k.st.trim); k.cyl(0.68, 0.68, 0.95, (0, 0, z + 0.3), n=8, paint=GLOWP)
    for i in range(8): a = (i + 0.5) / 8 * math.tau - math.pi / 8; k.box((0.13, 0.13, 0.95), (math.cos(a) * 0.72, math.sin(a) * 0.72, z + 0.3), rot=(0, 0, math.degrees(a)), paint=k.st.trim)
    k.cyl(0.95, 0.95, 0.12, (0, 0, z + 1.25), n=8, paint=k.st.trim); k.dome(0.88, (0, 0, z + 1.35), 0.75, BLUE_R.rows[0], n=8, rows=4, tip=0.25, ribs=8, rib=BLUE_R.ridge); k.ball(0.14, (0, 0, z + 2.42), paint=GOLD); k.cyl(0.05, 0.02, 0.4, (0, 0, z + 2.5), n=5, paint=GOLD)
    lectern(k, -1.95, B - 0.25, 14); stack(k, 1.9, B - 0.2, 5); stack(k, 2.5, B + 0.15, 3)
    return k

class Shelf(Cap, og.Orc): pass
def org_library():
    k = Shelf('lm_org_library', 621); r = 3.5; og.boulderhall(k, r, 8, 1.9, 2.1, 27); k.tiled(8, r * 1.24, 4.0, r * 0.6, 4.75, 3, size=1.15)
    k.storey(8, r * 0.54, r * 0.66, 4.6, 5.7, og.DAUB_D, brace=False, over=0.0); k.lamps(8, r * 0.62, 4.9, w=0.85, h=0.45); k.tiled(8, r * 0.8, 5.6, r * 0.14, 6.4, 3, size=1.05); k.cap(0, 0, 6.3, 0.36)
    y = -r * 1.22
    for s in (-1, 1): k.tube([(s * 1.75, y - 0.05, 0), (s * 1.62, y - 0.1, 2.9)], [0.26, 0.2], og.BEAM_L, n=6); k.horn(s * 1.62, y - 0.1, 2.85, 2.1, 0.32, 0.24, a=0 if s > 0 else math.pi); [k.cyl(0.3, 0.3, 0.16, (s * 1.7, y - 0.06, z), n=6, paint=og.LASH) for z in (0.9, 2.5)]
    k.beam((-1.95, y - 0.1, 2.85), (1.95, y - 0.1, 2.85), 0.2, og.BEAM); book(k, (0, y - 0.3, 2.95), 2.7, 1.75, 60, COVERS[0])
    k.lantern(-2.75, y + 0.15, 2.0); stack(k, 2.5, y + 0.1, 5); stack(k, 3.05, y + 0.6, 3)
    return k

if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    for f in (library, org_library):
        if not args[1:] or f.__name__ in args[1:]: f().export(args[0])
