"""The ten classes' symbols, each after WoW's own class icon (its subject and pose, our own drawing), as flat
shapes: the light on them is `classMark`'s (src/ui/classMark.ts), which this writes the shapes for.

    python3 scripts/icons/classmarks.py      (needs shapely)
"""
import math, pathlib
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity as A

GAP = 13  # the dark line between one part and the part behind it


def smooth(pts, closed=True, n=10):
    k, out = len(pts), []
    for i in range(k if closed else k - 1):
        g = (lambda j: pts[j % k]) if closed else (lambda j: pts[max(0, min(k - 1, j))])
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        for s in range(n):
            t = s / n
            out.append(tuple(.5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * t * t
                                   + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * t ** 3) for q in (0, 1)))
    if not closed: out.append(pts[-1])
    return out


def poly(*p): return Polygon(p).buffer(0)
def blob(*p): return Polygon(smooth(p)).buffer(0)
def line(w, *p, flat=False): return LineString(p).buffer(w / 2, cap_style=2 if flat else 1, join_style=1)
def curve(w, *p): return LineString(smooth(p, False)).buffer(w / 2)
def dot(x, y, r): return Point(x, y).buffer(r)
def both(s): return unary_union([s, A.scale(s, -1, 1, origin=(0, 0))])
def turn(s, a): return A.rotate(s, a, origin=(0, 0))
def join(*s): return unary_union(s)


def taper(pts, w0, w1):
    """A curved horn or claw: round at the root, a point at the tip."""
    c = smooth(pts, False, 12); L, R = [], []
    for i, (x, y) in enumerate(c):
        x0, y0 = c[max(0, i - 1)]; x1, y1 = c[min(len(c) - 1, i + 1)]
        d = math.hypot(x1 - x0, y1 - y0) or 1; t = i / (len(c) - 1)
        w = (w0 + (w1 - w0) * t ** 1.5) / 2; nx, ny = -(y1 - y0) / d * w, (x1 - x0) / d * w
        L.append((x + nx, y + ny)); R.append((x - nx, y - ny))
    return join(Polygon(L + R[::-1]).buffer(0), dot(*pts[0], w0 / 2))


def stack(*parts):
    """Parts from the front to the back, a gap round each where it covers the next."""
    out = seen = None
    for p in parts:
        out = p if out is None else join(out, p.difference(seen.buffer(GAP)))
        seen = p if seen is None else join(seen, p)
    return out


def wraps(y0, y1, w, step=30, lean=9): return join(*[line(9, (-w, y + lean), (w, y - lean)) for y in range(y0, y1, step)])


def warrior():
    blade = poly((-50, 70), (-46, -60), (-68, -200), (0, -318), (68, -200), (46, -60), (50, 70)).difference(poly((-8, 70), (-6, -215), (6, -215), (8, 70)))
    guard = join(curve(44, (-160, 14), (-92, 70), (0, 90), (92, 70), (160, 14)), dot(0, 90, 46)).difference(dot(0, 90, 21))
    grip = box(-29, 90, 29, 224).difference(wraps(158, 224, 46))
    return turn(stack(guard, dot(0, 252, 42), blade, grip), 45)


def rogue():
    def dagger():
        blade = poly((-46, 40), (-60, -70), (-40, -150), (0, -290), (40, -150), (60, -70), (46, 40)).difference(poly((-9, 40), (0, -200), (9, 40)))
        guard = both(taper([(0, 62), (50, 60), (92, 34), (104, -14)], 48, 8))
        grip = box(-25, 60, 25, 150).difference(wraps(112, 150, 46, 27))
        return stack(guard, dot(0, 172, 37), blade, grip)
    d = turn(dagger(), 225)
    front = A.translate(d, 62, 52)
    return stack(front, A.translate(A.scale(d, .92, .92, origin=(0, 0)), -82, -62))


def hunter():
    limb = taper([(30, -46), (62, -130), (30, -225), (-62, -285), (-100, -338)], 100, 34)
    limb = join(limb, taper([(-94, -330), (-112, -350), (-104, -372)], 34, 10))
    bow = join(limb, A.scale(limb, 1, -1, origin=(0, 0))).difference(box(-200, -62, 200, 62))
    grip = box(-24, -52, 76, 52).difference(wraps(-26, 40, 100, 26, 7))
    string = line(18, (-101, -318), (-101, 318))
    return A.scale(turn(stack(grip, bow, string), -45), .9, .9)


def mage():
    gem = poly((0, -330), (66, -215), (46, -75), (0, -30), (-46, -75), (-66, -215))
    gem = gem.difference(join(line(10, (0, -330), (0, -205)), line(10, (-66, -215), (0, -195), (66, -215)), line(10, (0, -195), (0, -30))))
    claw = both(join(taper([(18, 16), (74, -14), (102, -80), (96, -168)], 50, 5)))
    collar = join(box(-42, 6, 42, 48), box(-32, 62, 32, 84))
    shaft = box(-27, 84, 27, 290).difference(join(line(10, (-40, 190), (40, 190)), line(10, (-40, 212), (40, 212))))
    fire = join(*[taper(p, w, 3) for p, w in [
        ([(-118, 10), (-150, -70), (-132, -150), (-152, -240)], 48), ([(118, 10), (150, -70), (132, -150), (152, -240)], 48),
        ([(-98, -205), (-96, -260), (-62, -325)], 32), ([(98, -205), (96, -260), (62, -325)], 32)]])
    return turn(stack(gem, claw, collar, shaft, fire), 45)


def paladin():
    head = poly((-190, -256), (-162, -280), (162, -280), (190, -256), (190, -84), (162, -60), (-162, -60), (-190, -84))
    head = head.difference(join(line(12, (-126, -300), (-126, -40)), line(12, (126, -300), (126, -40))))
    head = head.difference(A.translate(turn(box(-52, -52, 52, 52), 45), 0, -170))
    gem = A.translate(turn(box(-30, -30, 30, 30), 45), 0, -170)
    cap = poly((-50, -294), (-32, -322), (32, -322), (50, -294))
    collar = poly((-64, -47), (64, -47), (40, 0), (-40, 0))
    haft = box(-29, 0, 29, 230).difference(wraps(70, 215, 46, 38))
    return turn(join(stack(head, cap, collar, haft, dot(0, 256, 42)), gem), 45)


def priest():
    arm = poly((-30, -60), (-34, -120), (-76, -178), (-30, -170), (0, -192), (30, -170), (76, -178), (34, -120), (30, -60))
    arms = join(arm, turn(arm, 90), turn(arm, -90))
    heart = turn(box(-62, -62, 62, 62), 0).buffer(10)
    core = heart.difference(dot(0, 0, 46))
    studs = join(*[turn(dot(0, -118, 13), a) for a in (0, 90, -90)])
    collar = poly((-34, 86), (34, 86), (50, 128), (-50, 128))
    haft = box(-31, 141, 31, 330).difference(wraps(190, 315, 48, 40))
    s = join(stack(core, arms.difference(studs), collar, haft), dot(0, 0, 30))
    return turn(A.translate(s, 0, -90), 45)


def dreadknight():
    skull = join(dot(0, -118, 44), box(-24, -100, 24, -58)).difference(join(dot(-18, -114, 12), dot(18, -114, 12), poly((0, -98), (-7, -84), (7, -84)), line(6, (-8, -72), (-8, -50)), line(6, (8, -72), (8, -50))))
    spikes = join(*[A.translate(turn(poly((-22, -50), (0, -100), (22, -50)), a), 0, -112) for a in (45, -45, 135, -135)], dot(0, -112, 66))
    blade = Polygon(smooth([(50, -150), (110, -178), (150, -262)], False) + smooth([(150, -262), (214, -190), (226, -112), (214, -34), (150, 38)], False)
                    + smooth([(150, 38), (110, -46), (50, -74)], False)).buffer(0)
    rune = join(line(11, (150, -160), (178, -112), (150, -64)), line(11, (150, -112), (178, -112)))
    blades = both(blade.difference(rune))
    spike = poly((-30, -195), (0, -340), (30, -195))
    haft = box(-27, -60, 27, 290).difference(wraps(120, 270, 44, 38))
    return turn(A.translate(stack(join(skull), spikes.difference(skull.buffer(9)), blades, spike, haft), 0, 10), 45)


def druid():
    fur = [(-205, 60), (-232, 10), (-205, -10), (-226, -66), (-184, -80), (-190, -136), (-142, -138), (-132, -196), (-84, -180), (-56, -232), (-14, -200),
           (28, -240), (56, -196), (108, -216), (118, -162), (170, -160), (166, -104), (214, -84), (192, -34), (228, 6), (200, 60)]
    palm = Polygon(fur + smooth([(200, 60), (120, 40), (0, 20), (-120, 40), (-205, 60)], False)).buffer(0)
    toes = [blob((x - 48, y), (x - 34, y - 52), (x, y - 68), (x + 34, y - 52), (x + 48, y), (x + 34, y + 38), (x, y + 50), (x - 34, y + 38)) for x, y in ((-172, 52), (-58, 16), (60, 16), (174, 52))]
    claws = [taper([(x, y + 34), (x - 4, y + 110), (x - 28, y + 170), (x - 74, y + 222)], 50, 3) for x, y in ((-160, 52), (-46, 16), (72, 16), (186, 52))]
    lines = join(*[taper(p, 15, 3) for p in ([(-92, -60), (-98, -106), (-84, -146)], [(2, -80), (0, -130), (10, -166)], [(96, -60), (104, -106), (92, -146)])])
    return A.translate(stack(*claws, *toes, palm.difference(lines)), 14, 0)


def shaman():
    face = poly((-236, -170), (30, -236), (228, -62), (152, 60), (62, 4), (52, 72), (18, 36), (-66, 196), (-84, 24), (-140, 82), (-168, 40), (-140, -22), (-222, -34))
    inner = face.buffer(-20, join_style=2).difference(face.buffer(-31, join_style=2))
    def eye(x, y, a, w, h): return A.translate(turn(box(-w, -h, w, h), a), x, y)
    eyes = join(eye(-88, -106, 42, 42, 42), eye(86, -84, 25, 44, 33)); pupils = join(eye(-88, -106, 42, 17, 17), eye(86, -84, 25, 18, 12))
    drip = lambda x, a, b, r: join(line(r * 1.1, (x, a), (x, b)), dot(x, b, r))
    drips = join(drip(-190, 0, 112, 17), drip(-118, 100, 176, 15), drip(22, 80, 168, 17), drip(118, 52, 150, 19))
    return stack(join(face.difference(join(inner, eyes)), pupils), drips)


def warlock():
    bag = blob((-62, -62), (-150, 10), (-204, 110), (-190, 200), (-110, 240), (0, 246), (110, 240), (190, 200), (204, 110), (150, 10), (62, -62), (0, -50))
    specks = join(*[A.rotate(A.scale(dot(x, y, r), 1.35, .8), a) for x, y, r, a in ((-108, 120, 30, -30), (28, 112, 24, 15), (-26, 186, 20, 10), (112, 166, 27, -30))])
    folds = both(taper([(34, -40), (62, -8), (80, 34)], 13, 3))
    cord = join(curve(40, (-74, -84), (0, -70), (74, -84)), dot(16, -76, 34))
    ends = join(taper([(34, -66), (110, -76), (168, -36), (216, -44)], 28, 8), taper([(30, -56), (92, -30), (124, 24), (168, 40)], 28, 8))
    frill = Polygon(smooth([(-52, -96), (-72, -150), (-150, -206)], False) + [(-92, -214), (-66, -252), (-22, -216), (18, -258), (48, -214), (104, -240), (112, -200)]
                    + smooth([(156, -190), (76, -150), (52, -96)], False)).buffer(0)
    frill = frill.difference(join(taper([(-18, -104), (-26, -150), (-50, -196)], 13, 3), taper([(18, -104), (26, -150), (46, -192)], 13, 3)))
    return stack(cord, ends, bag.difference(join(specks, folds)), frill)


MARKS = dict(knight=warrior, archer=hunter, mage=mage, rogue=rogue, priest=priest, paladin=paladin, warlock=warlock, druid=druid, shaman=shaman, dreadknight=dreadknight)


def d(shape):
    x0, y0, x1, y1 = shape.bounds; k = 492 / max(x1 - x0, y1 - y0)
    s = A.scale(A.translate(shape, 256 - (x0 + x1) / 2, 256 - (y0 + y1) / 2), k, k, origin=(256, 256)).buffer(-2.5).buffer(5).buffer(-2.5).simplify(.7)
    rings = [r for g in getattr(s, 'geoms', [s]) if g.area > 60 for r in (g.exterior, *g.interiors)]
    return ''.join('M' + 'L'.join(f'{round(x)} {round(y)}' for x, y in list(r.coords)[:-1]) + 'Z' for r in rings)


if __name__ == '__main__':
    out = pathlib.Path(__file__).resolve().parents[2] / 'src/ui/classShapes.ts'
    out.write_text("// Made by scripts/icons/classmarks.py: change the shapes there.\nimport type { ClassId } from '../engine/loot';\n\nexport const CLASS_SHAPE: Record<ClassId, string> = {\n"
                   + ''.join(f"  {k}: '{d(f())}',\n" for k, f in MARKS.items()) + '};\n')
    print(out, out.stat().st_size)
