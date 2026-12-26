# Azuremyst Isle's landmarks, each from its own WoW picture: the Exodar's hull standing over the firs, the Alliance's palisade at
# Odesyus' Landing, the furbolgs' logs and Stillpine Hold, the Emberglade's scorched firs, the Crash Site and its flower fields, the
# owlkin's hollow stumps, the blood elves' camp on Shadow Ridge, Geezle's crystal diggings, the naga's ruins and their cave, the lodge
# on Silvermyst Isle, Valaar's Berth, two shores and two wrecks. The hull kit here (`patch`, `pod`, `strut`) builds Bloodmyst's too.
#
#   python scripts/blender/lm_azuremyst.py <out dir> [name ...]
from quelkit import *
from capital_exodar import burst, slab, GLOWP, VIO, WHITEL, CR, CRP
from lm_eversong import hutstilts, ROPEP
import lm_elven as el
ST = Stone('#8a98a0', '#7c8a94', '#98a6ac', '#b0bcc0', '#5e6c78', '#42505c'); MARB = Stone('#8ea092', '#7e9084', '#9cae9e', '#b2c2b0', '#5e7468', '#465a50')
HW = P('#8f96a6', '#c6cad4', 0.6, 0.22, var='#80879a'); HG = P('#4c5468', '#747e94', 0.6, 0.25, var='#424a5e'); STR = P('#40303a', '#644c56', 0.62, 0.3, var='#36282f'); PANE = lit('#ff6c9c', '#d43c74', 0.4); PANEV = lit('#c060ff', '#8a30d8', 0.4); BRASS = P('#80602c', '#ac8844', 0.65, 0.25)
SEAROCK = Paint('#3e5260', top='#64808a', dark=0.55, blotch=0.35, var='#36485a', smooth=True); FIR = Paint('#4a4048', top='#6c6068', dark=0.5, blotch=0.35, var='#3c343e'); FIRL = Paint('#1c2648', top='#3c4c80', dark=0.5, blotch=0.4, smooth=True); PINKL = Paint('#8c3868', top='#d874a4', dark=0.55, blotch=0.45, smooth=True); TWIGP = P('#5a4a5c', '#746076', 0.7, 0.3)
SEA = Paint('#4c9094', top='#64a8a8', dark=1.0, blotch=0.12); SAND = Paint('#8c7c68', top='#a89680', dark=0.85, blotch=0.3); LOGB = Paint('#6a4c34', top='#927050', dark=0.55, blotch=0.35, var='#583e2a'); LOGIN = P('#b48e58', '#cca870', 0.8, 0.25); WICK = P('#6e4c28', '#94703c', 0.62, 0.35); PLANKR = P('#a07858', '#c49c78', 0.68, 0.3)

def patch(k, prof, a0, a1, paint, t=0.16, n=8, at=(0, 0, 0), squash=1.0):
    """A curved, thick sheet of a hull lying along y: from angle a0 to a1 (0 east, 90 the crown) down a profile of (y, radius)."""
    v = []; m = len(prof); N = n + 1
    for q in (0, t):
        for y, r in prof:
            for i in range(N): a = math.radians(a0 + (a1 - a0) * i / n); v.append((at[0] + math.cos(a) * (r - q), at[1] + y, at[2] + math.sin(a) * (r - q) * squash))
    f = []; B = m * N
    for j in range(m - 1):
        for i in range(n): p, q, r, s = j * N + i, j * N + i + 1, j * N + N + i + 1, j * N + N + i; f += [[s, r, q, p], [B + p, B + q, B + r, B + s]]
    for i in range(n): f += [[i, i + 1, B + i + 1, B + i], [B + (m - 1) * N + i, B + (m - 1) * N + i + 1, (m - 1) * N + i + 1, (m - 1) * N + i]]
    for j in range(m - 1): f += [[B + j * N, B + j * N + N, j * N + N, j * N], [j * N + n, j * N + N + n, B + j * N + N + n, B + j * N + n]]
    k.mesh(v, f, paint)
def sill(k, r, y, z=0, x=0, w=0.16, a0=0, a1=180, paint=STR, n=14, squash=1.0): k.tube([(x + math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r, y, z + math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r * squash) for i in range(n + 1)], w, paint, n=5)
def swirl(k, r, y, paint=STR, x=0, z=0, w=0.07, squash=1.0):
    """The flowing bars over one of their windows."""
    S = squash
    for q in (-1, 1): k.tube(spline([(x + q * r * 0.1, y, z + 0.05), (x + q * r * 0.52, y, z + r * 0.34 * S), (x + q * r * 0.3, y, z + r * 0.72 * S), (x + q * r * 0.04, y, z + r * 0.95 * S)], 3), w, paint, n=4); k.tube(spline([(x + q * r * 0.52, y, z + r * 0.34 * S), (x + q * r * 0.8, y, z + r * 0.4 * S), (x + q * r * 0.9, y, z + r * 0.12 * S)], 3), w, paint, n=4)
def pod(k, x, y, r, L, turn=0, hull=HW, light=PANE, bars=STR, tilt=0, sink=0.0, broken=False, s=1.0, way=True):
    """One of the Exodar's escape pods: a rounded hull of overlapping pale plates, pink panes between them, a barred round window in
    its mouth with a dark way in."""
    m = k.mark(); F = -L / 2; prof = [(F, r * 0.96), (F + L * 0.25, r * 1.04), (F + L * 0.6, r * 0.96), (F + L * 0.85, r * 0.62), (F + L, r * 0.16)]; sub = lambda a, b, g: [(F + L * t, g * r * f) for t, f in ((0, 0.96), (0.25, 1.04), (0.6, 0.96), (0.85, 0.62), (1.0, 0.16)) if a <= t <= b]
    patch(k, [(y_, q * 0.92) for y_, q in prof], -8, 188, light, 0.1, 14, squash=0.92)
    for a0, a1, g, hi in ((-8, 34, 1.0, 1), (146, 188, 1.0, 1), (62, 118, 1.06, 1)) if not broken else ((-8, 40, 1.0, 1), (70, 120, 1.06, 0.85)): patch(k, sub(0, hi, g), a0, a1, hull, 0.2, 6, squash=0.92)
    for a0, a1 in ((30, 66), (114, 150)): patch(k, sub(0.6, 1, 1.02), a0, a1, HG, 0.16, 4, squash=0.92); patch(k, [(F + L * 0.02, r * 1.02), (F + L * 0.16, r * 1.06)], a0, a1, hull, 0.18, 4, squash=0.92)
    sill(k, r * 0.98, F - 0.02, w=0.17, paint=hull, squash=0.92); k.prism([(math.cos(i / 14 * math.pi) * r * 0.86, math.sin(i / 14 * math.pi) * r * 0.8) for i in range(15)], F + 0.25, F + 0.4, light); swirl(k, r * 0.86, F + 0.16, bars, squash=0.92); sill(k, r * 0.84, F + 0.16, w=0.09, paint=bars, squash=0.92)
    if way: k.prism([(-r * 0.3, 0), (r * 0.3, 0), (r * 0.32, r * 0.36), (0, r * 0.56), (-r * 0.32, r * 0.36)], F + 0.06, F + 0.3, VOID); k.box((r * 1.1, 0.7, 0.14), (0, F - 0.25, 0), paint=HG)
    if tilt: k.group(m, rot=(tilt, 0, 0))
    k.at(m, x, y, -sink, turn, s)
def strut(k, pts, r=0.24, paint=STR, collars=(0.5,)):
    """A twisted beam of the ship's frame: square, bent, with a collar where it was joined."""
    k.tube(pts, r, paint, n=4)
    for i in range(1, len(pts) - 1): k.ball(r * 1.5, pts[i], scale=(1, 1, 0.8), paint=paint, sub=1)
def scrap(k, x, y, r, turn=0, paint=HW, a0=20, a1=140, L=1.6, tilt=0): m = k.mark(); patch(k, [(-L / 2, r * 0.9), (0, r), (L / 2, r * 0.8)], a0, a1, paint, 0.18, 6); k.group(m, rot=(0, tilt, 0)); k.at(m, x, y, -r * 0.12, turn)
def pinktree(k, x, y, s=1.0, turn=0, leaf=PINKL, h=2.6):
    """The isles' bushy pink tree: many thin stems from one foot, blossom in small clumps."""
    m = k.mark()
    for i in range(6):
        a = i / 6 * math.tau + 0.4; R = 0.95 + 0.25 * (i % 2); c, d = math.cos(a), math.sin(a); k.tube(spline([(0, 0, -0.05), (c * R * 0.35, d * R * 0.35, h * 0.35), (c * R, d * R, h * (0.72 + 0.08 * (i % 3)))], 3), [0.13, 0.08, 0.03], TWIGP, n=5); k.ball(0.6, (c * R * 1.02, d * R * 1.02, h * (0.78 + 0.08 * (i % 3))), scale=(1.05, 1.05, 0.72), paint=leaf, sub=2, jitter=0.16)
    k.ball(0.78, (0, 0, h * 1.0), scale=(1.1, 1.1, 0.75), paint=leaf, sub=2, jitter=0.18); k.at(m, x, y, 0, turn, s)
def bigfir(k, x, y, h=7.0, r=0.62, burnt=False, snapped=False, turn=0):
    """The foot of one of the isles' giant firs: a flared fluted trunk, dead spikes for boughs."""
    m = k.mark(); B = P('#2c2628', '#423a3c', 0.6, 0.35) if burnt else FIR; N = 12; rows = ((-0.1, 1.7), (0.35, 1.25), (1.0, 1.03), (h * 0.5, 0.88), (h, 0.74 if snapped else 0.6)); v = [(math.cos(i / N * math.tau) * r * q * (1.14 if i % 2 else 0.9), math.sin(i / N * math.tau) * r * q * (1.14 if i % 2 else 0.9), z + (k.r.uniform(-0.1, 0.6) if snapped and z == h else 0)) for z, q in rows for i in range(N)]
    k.mesh(v, [list(range(N))[::-1], list(range(4 * N, 5 * N))] + [[l * N + i, l * N + (i + 1) % N, l * N + N + (i + 1) % N, l * N + N + i] for l in range(4) for i in range(N)], B)
    if not snapped: k.tube([(0, 0, h - 0.1), (0.05, 0, h * 1.18)], [r * 0.56, 0.04], B, n=7)
    for i in range(9 if not snapped else 3): a = i * 2.4; z = h * (0.42 + 0.075 * i); L = (2.3 - 0.14 * i) * (1 if i % 2 else 0.75); k.tube([(math.cos(a) * r * 0.4, math.sin(a) * r * 0.4, z), (math.cos(a) * L * 0.6, math.sin(a) * L * 0.6, z - 0.05), (math.cos(a) * L, math.sin(a) * L, z - 0.35)], [0.11, 0.07, 0.01], B, n=5)
    k.at(m, x, y, 0, turn)
def boughs(k, x, y, z0, z1, r, n=5):
    """A fir's skirts: ragged tiers of dark needles, each hanging over the one below."""
    for j in range(n):
        t = j / n; z = z0 + (z1 - z0) * t; R = r * (1 - 0.8 * t); H = (z1 - z0) / n * 1.75; k.lathe([(R, z - 0.35), (R * 0.62, z + H * 0.35), (0.06, z + H)], (x, y, 0), 14, FIRL, wob=lambda i, q, w, z=z: (q * (1.1 if i % 2 else 0.82) * (1 + 0.1 * math.sin(i * 1.7)), w - (0.35 if i % 2 and w < z else 0)), turn=j * 0.4)
def hollowlog(k, x, y, L, r, turn, flap=True):
    """A furbolg's den: a giant hollow log, a sheet of bark propped on poles over its mouth."""
    m = k.mark(); N = 16; v = []
    for yy, q in ((0, 1.0), (L * 0.5, 1.05), (L, 0.95)): v += [(math.cos(i / N * math.tau) * r * q * (1 + 0.05 * math.sin(i * 2.7)), yy, r * 0.82 + math.sin(i / N * math.tau) * r * q * (1 + 0.05 * math.sin(i * 2.7))) for i in range(N)]
    v += [(math.cos(i / N * math.tau) * r * 0.78, 0.02, r * 0.82 + math.sin(i / N * math.tau) * r * 0.78) for i in range(N)]; k.mesh(v, [list(range(2 * N, 3 * N))] + [[l * N + i, l * N + (i + 1) % N, l * N + N + (i + 1) % N, l * N + N + i] for l in (0, 1) for i in range(N)], LOGB)
    k.mesh([v[i] for i in range(N)] + v[3 * N:4 * N] + [(math.cos(i / N * math.tau) * r * 0.76, 0.8, r * 0.82 + math.sin(i / N * math.tau) * r * 0.76) for i in range(N)], [[i, (i + 1) % N, N + (i + 1) % N, N + i] for i in range(N)] + [[N + i, N + (i + 1) % N, 2 * N + (i + 1) % N, 2 * N + i] for i in range(N)], LOGIN); k.cyl(r * 0.77, r * 0.77, 0.06, (0, 0.85, r * 0.82), rot=(90, 0, 0), n=N, paint=VOID)
    if flap: k.fin([(0, 1.0, r * 1.86), (0, -0.1, r * 1.98), (0, -1.3, r * 1.62)], [r * 1.5, r * 1.9, r * 1.7], [0.1] * 3, PLANKR); [k.tube([(q * r * 0.72, -1.2, 0), (q * r * 0.7, -1.2, r * 1.62)], 0.1, LOGB, n=5) for q in (-1, 1)]
    k.tube([(r * 0.8, L * 0.6, r * 1.3), (r * 1.4, L * 0.65, r * 1.9)], [0.2, 0.12], LOGB, n=6); k.at(m, x, y, 0, turn)
def drumstump(k, x, y, r, h): k.cyl(r, r * 0.92, h, (x, y, 0), n=10, paint=LOGB); k.cyl(r * 1.06, r * 1.04, 0.16, (x, y, h * 0.62), n=10, paint=ROPEP); k.cyl(r * 0.88, r * 0.88, 0.05, (x, y, h), n=10, paint=LOGIN)
def totem(k, x, y, r, h, turn=0, arms=True):
    """A furbolg's totem: a log cut with a scowling face, narrow eyes under a crest, a mouthful of teeth, two arms held out."""
    m = k.mark(); k.cyl(r * 1.04, r * 0.96, h, (0, 0, 0), n=9, paint=LOGB); k.lathe([(r * 1.0, h), (r * 0.96, h * 1.05), (r * 0.6, h * 1.1), (0.02, h * 1.11)], (0, 0, 0), 9, LOGIN); D = P('#3a2618', '#4c3422', 0.7); F = -r * 0.98
    for q in (-1, 1): k.box((r * 0.62, 0.16, r * 0.24), (q * r * 0.42, F, h * 0.72), rot=(0, q * -18, 0), paint=D); k.box((r * 0.26, 0.2, r * 0.12), (q * r * 0.4, F - 0.04, h * 0.735), rot=(0, q * -18, 0), paint=lit('#ffc050', '#c07818', 0.3)); k.tube([(q * r * 0.1, F - 0.02, h * 0.98), (q * r * 0.7, F + 0.1, h * 0.88), (q * r * 0.78, F + 0.2, h * 0.76)], [0.07, 0.1, 0.04], LOGIN, n=5)
    k.prism([(-r * 0.16, h * 0.76), (r * 0.16, h * 0.76), (r * 0.28, h * 0.52), (-r * 0.28, h * 0.52)], F - 0.14, F + 0.3, LOGIN); k.box((r * 1.2, 0.18, h * 0.16), (0, F, h * 0.26), paint=D); [k.box((r * 0.2, 0.24, h * 0.07), (r * (i - 1.5) * 0.3, F - 0.02, h * (0.26 if i % 2 else 0.35)), paint=P('#d8c8a0', '#ece0c0', 0.8)) for i in range(4)]
    if arms: [k.tube(spline([(q * r * 0.8, 0, h * 0.7), (q * r * 1.9, -0.1, h * 0.74), (q * r * 2.5, -0.1, h * 0.86)], 3), [r * 0.26, r * 0.24, r * 0.1], LOGB, n=6) for q in (-1, 1)]
    k.at(m, x, y, 0, turn)
def crystals(k, x, y, s=1.0, turn=0, paint=CR, n=3):
    m = k.mark(); [k.crystal((a, b, -0.2), l, h, r, paint) for a, b, l, h, r in ((0, 0, (0.18, 0, 1), 4.0, 0.62), (-0.8, 0.1, (-0.34, 0.1, 1), 2.6, 0.45), (0.7, -0.3, (0.55, -0.1, 1), 2.0, 0.4), (-0.2, -0.7, (-0.1, -0.3, 1), 1.2, 0.3))[:n]]; k.at(m, x, y, 0, turn, s)
def crysttorch(k, x, y, h=1.9, paint=GLOWP): [k.tube([(math.cos(a) * 0.28, math.sin(a) * 0.28, 0), (0, 0, h * 0.5), (math.cos(a) * 0.14, math.sin(a) * 0.14, h * 0.8)], 0.05, STR, n=4) for a in (0.5, 2.6, 4.7)]; k.crystal((x * 0, 0, h * 0.62), (0, 0, 1), h * 0.42, 0.15, paint)
def ctorch(k, x, y, h=1.9, paint=VIO): m = k.mark(); crysttorch(k, 0, 0, h, paint); k.at(m, x, y)
def orchid(k, x, y, s=1.0, c=None): C = c or P('#e8c8d0', '#fff0f0', 0.8, 0.2); k.tube([(x, y, 0), (x + 0.1 * s, y, 0.6 * s), (x, y - 0.05, 1.0 * s)], 0.05 * s, P('#5a7a2a', '#76983c'), n=4); [k.ball(0.26 * s, (x + math.cos(a) * 0.26 * s, y - 0.1, (1.15 + math.sin(a) * 0.24) * s), scale=(1, 0.3, 1), paint=C, sub=1) for a in (0.3, 1.57, 2.84, 4.2, 5.2)]; k.ball(0.12 * s, (x, y - 0.2 * s, 1.12 * s), paint=P('#c02860', '#e04880'), sub=1)
def petals(k, cx, cy, R, n, paints, s=0.14):
    for i in range(n): a = i * 2.399; q = R * math.sqrt((i + 0.5) / n); k.ball(s * k.r.uniform(0.7, 1.25), (cx + math.cos(a) * q, cy + math.sin(a) * q * 0.85, s * 0.8), scale=(1.2, 1.2, 0.7), paint=paints[i % len(paints)], sub=1)
def column(k, x, y, h, r=0.5, broken=False, turn=(0, 0, 0)): k.fluted(x, y, h, r, broken, turn)

def exodarhull(n):
    """The Exodar: the ship's prow stood on end in the hill. A carved pointed gate at its foot, three discs of rose light up its front,
    curved horns off its shoulders, and violet crystals taller than it bursting out behind."""
    k = Quel(n, 401, ST); Y = 2.6
    k.lathe([(4.1, 0), (3.8, 2.0), (3.2, 4.6), (2.4, 7.6), (1.6, 10.2), (0.3, 11.9)], (0, Y, 0), 12, HG, wob=lambda i, r, z: (r * (1.0 if i % 2 else 0.94), z))
    for x, y, l, h, r in ((0.2, 5.4, (0, 0.02, 1), 15.6, 1.55), (-2.2, 4.8, (-0.06, 0.05, 1), 13.0, 1.35), (2.5, 5.0, (0.07, 0.05, 1), 13.6, 1.3), (-3.9, 4.0, (-0.1, 0, 1), 9.8, 1.1), (4.2, 3.8, (0.12, 0, 1), 9.2, 1.1), (-5.0, 2.6, (-0.3, -0.05, 1), 4.6, 0.65), (5.2, 2.4, (0.3, -0.05, 1), 5.0, 0.7), (-6.3, 0.2, (-0.2, -0.1, 1), 3.0, 0.5), (6.6, 0.0, (0.28, -0.1, 1), 3.4, 0.52)): k.crystal((x, y, -0.3), l, h, r, CR)
    # The gate: a pointed front of plates, one frame inside another.
    f = lambda w, h: [(-w, 0), (w, 0), (w * 0.92, h * 0.45), (w * 0.5, h * 0.82), (0, h), (-w * 0.5, h * 0.82), (-w * 0.92, h * 0.45)]
    k.prism(f(3.5, 6.0), Y - 5.0, Y - 1.4, HG); k.prism(f(3.0, 5.3), Y - 5.25, Y - 4.8, HW); k.prism(f(2.45, 4.5), Y - 5.4, Y - 5.0, HG); k.prism(f(1.75, 3.5), Y - 5.52, Y - 5.1, STR); k.prism(f(1.35, 2.9), Y - 5.6, Y - 5.1, PANEV); k.prism(f(0.95, 2.1), Y - 5.68, Y - 5.1, VOID)
    for q in (-1, 1): k.tube(spline([(q * 1.75, Y - 5.45, 1.0), (q * 1.55, Y - 5.5, 2.5), (q * 0.7, Y - 5.5, 3.6), (q * 0.15, Y - 5.5, 4.3)], 3), 0.1, HW, n=5); k.tube(spline([(q * 0.7, Y - 5.5, 3.6), (q * 1.3, Y - 5.5, 3.9), (q * 1.1, Y - 5.5, 3.2)], 3), 0.07, HW, n=4)
    k.star(0, Y - 5.55, 4.55, 0.34, PANE, 4, 0.12)
    # The discs, each in its collar, climbing the front.
    for z, r, y in ((6.9, 0.85, -2.75), (8.9, 0.68, -2.15), (10.5, 0.5, -1.55)): k.cyl(r * 1.45, r * 1.35, 0.5, (0, Y + y, z), rot=(78, 0, 0), n=16, paint=HG); k.cyl(r * 1.2, r * 1.15, 0.6, (0, Y + y - 0.05, z), rot=(78, 0, 0), n=16, paint=HW); k.cyl(r, r * 0.95, 0.7, (0, Y + y - 0.05, z), rot=(78, 0, 0), n=14, paint=PANE); [k.tube([(q * r * 0.12, Y + y - 0.8, z - r * 0.6), (q * r * 0.6, Y + y - 0.78, z + 0.1), (q * r * 0.2, Y + y - 0.72, z + r * 0.8)], 0.06, STR, n=4) for q in (-1, 1)]
    k.fin([(0, Y - 1.5, 11.0), (0, Y - 1.4, 12.2), (0, Y - 0.4, 13.2)], [1.7, 1.4, 0.2], [0.4, 0.4, 0.2], HG)
    for q in (-1, 1):
        for a, z, L in ((2.9, 5.0, 3.6), (2.0, 7.8, 3.0)): k.fin(spline([(q * a, Y - 2.4, z), (q * (a + 1.3), Y - 2.9, z + L * 0.35), (q * (a + 1.2), Y - 3.0, z + L * 0.75), (q * (a + 0.5), Y - 3.0, z + L)], 3), [0.9, 0.8, 0.5, 0.06], [0.34, 0.3, 0.2, 0.08], HG if z < 6 else HW)
        k.fin([(q * 3.4, Y - 3.6, 0), (q * 4.2, Y - 4.0, 2.4), (q * 3.5, Y - 3.8, 4.6)], [1.9, 1.7, 0.4], [0.5, 0.45, 0.2], HW); k.tube([(q * 4.5, Y - 4.4, 0.2), (q * 4.55, Y - 4.45, 2.0)], 0.13, PANE, n=5)
        ctorch(k, q * 2.6, -5.0, 2.0, VIO)
    k.lathe([(3.0, 0), (2.9, 0.14)], (0, Y - 6.2, 0), 18, HG); k.disc(2.4, (0, Y - 6.2, 0.16), n=18, paint=HW); pinktree(k, -6.8, -3.4, 0.85); k.boulders([(7.6, -2.0, 0, 1.0, 1.0), (-8.0, 0.0, 0, 0.9, 1.0), (7.0, 4.4, 0, 1.4, 1.4), (-6.6, 5.2, 0, 1.5, 1.5)], SEAROCK); return k
def crashsite(n):
    """The Crash Site: the medical bay, nose down in the bank and leaning, a great rose window for its face ringed by smaller panes,
    crystals driven through its back, its skirt of white hull run down to a small lit door."""
    k = Quel(n, 402, ST); m = k.mark(); prof = [(0, 3.9), (1.6, 3.8), (3.4, 3.3), (5.2, 2.5), (6.8, 1.3), (7.6, 0.3)]; q = k.mark()
    patch(k, [(y, r * 0.93) for y, r in prof], -10, 190, PANE, 0.12, 18)
    for a0, a1, g, p in ((-10, 22, 1.0, HW), (158, 190, 1.0, HW), (38, 60, 1.05, HG), (120, 142, 1.05, HG), (76, 104, 1.08, HG)): patch(k, [(y, r * g) for y, r in prof], a0, a1, p, 0.24, 6)
    k.group(q, rot=(74, 0, 0)); k.group(q, loc=(0, 3.4, 0.6))   # Stood up: its crown points at the sky, its open side at us.
    # The rose window.
    Z, Y = 4.6, -0.75; R = 1.75; k.cyl(R * 1.42, R * 1.34, 0.6, (0, Y + 0.3, Z), rot=(80, 0, 0), n=22, paint=HG); k.cyl(R * 1.16, R * 1.1, 0.7, (0, Y + 0.22, Z), rot=(80, 0, 0), n=20, paint=HW); k.cyl(R * 0.96, R * 0.92, 0.8, (0, Y + 0.18, Z), rot=(80, 0, 0), n=20, paint=PANE); k.cyl(R * 0.52, R * 0.5, 0.9, (0, Y + 0.16, Z), rot=(80, 0, 0), n=16, paint=HG); k.cyl(R * 0.4, R * 0.38, 0.98, (0, Y + 0.16, Z), rot=(80, 0, 0), n=16, paint=PANE)
    for a in range(20, 380, 60): c, d = math.cos(math.radians(a)), math.sin(math.radians(a)); k.tube([(c * R * 0.5, Y - 0.72 + d * 0.1, Z + d * R * 0.5), (c * R * 0.98, Y - 0.6 + d * 0.16, Z + d * R * 0.98)], 0.11, HG, n=5)
    k.fin([(0, Y - 0.4, 6.6), (0, Y + 0.1, 8.2), (0, Y + 1.8, 9.4)], [2.6, 1.9, 0.3], [0.5, 0.4, 0.2], HW); [k.fin(spline([(s * 3.9, 0.8, 0.0), (s * 4.3, 0.3, 2.6), (s * 3.3, 0.0, 5.4), (s * 1.6, 0.3, 7.6)], 3), [1.6, 1.5, 1.1, 0.3], [0.5, 0.45, 0.35, 0.2], HG if s < 0 else HW) for s in (-1, 1)]; k.group(m, rot=(0, -9, 0))
    for x, y, l, h, r in ((-1.6, 5.4, (-0.28, 0.1, 1), 11.0, 1.05), (0.4, 5.8, (-0.12, 0.1, 1), 9.6, 0.9), (-3.4, 5.0, (-0.42, 0.05, 1), 8.6, 0.8), (-4.6, 3.8, (-0.5, 0, 1), 5.6, 0.62), (2.4, 5.0, (0.06, 0.1, 1), 7.4, 0.7), (6.8, -1.4, (-0.5, 0.05, 1), 3.8, 0.55)): k.crystal((x, y, -0.3), l, h, r, CR)
    # The skirt and its door.
    for a, L, w in ((-150, 4.4, 2.2), (-116, 4.0, 2.2), (-64, 4.6, 2.3), (-30, 4.6, 2.2)): c, d = math.cos(math.radians(a)), math.sin(math.radians(a)); k.fin([(c * 2.4, 1.2 + d * 1.6, 2.9), (c * 3.6, 1.2 + d * 2.8, 1.6), (c * (2.4 + L * 0.7), 1.2 + d * (1.8 + L * 0.62), -0.05)], [w * 0.8, w, w * 0.9], [0.3, 0.3, 0.2], HW, side=(-d, c, 0))
    pod(k, 0.2, -3.4, 1.5, 3.4, 4); [k.tube([(x, y, 0.1), (x + dx, y - 0.6, 0.35), (x + 2 * dx, y - 1.4, 0.1)], [0.26, 0.2, 0.05], FIR, n=6) for x, y, dx in ((-3.6, -2.6, -1.4), (-4.4, -1.4, -1.3))]
    ctorch(k, 2.8, -5.6); ctorch(k, -2.4, -5.8); k.pool(-6.0, -4.0, 3.2, 1.9, SEA, SEAROCK, 1.0); scrap(k, 5.4, -4.4, 0.9, 40); k.boulders([(8.0, 1.6, 0, 1.0, 0.9), (-8.4, 0.6, 0, 1.2, 1.0), (4.6, -3.0, 0, 0.6, 0.6)], SEAROCK); return k
def ammenfields(n):
    """The Ammen Fields: two pale shells of the ship lying in magenta blossom, orchids and violet toadstools, crystals behind."""
    k = Quel(n, 403, ST); MG = Paint('#a03088', top='#d058b0', dark=0.7, blotch=0.35); BL = Paint('#2c60c8', top='#58a0f0', dark=0.75, blotch=0.3); VT = Paint('#7038c0', top='#a870f0', dark=0.65, blotch=0.25, smooth=True)
    for x, y, r, L, t, a0, a1 in ((0.6, 1.0, 2.5, 4.2, 74, 4, 176), (-5.0, 3.0, 2.0, 2.2, 100, 30, 172)):
        m = k.mark(); patch(k, [(-L / 2, r * 0.95), (-L * 0.2, r * 1.04), (L * 0.2, r), (L / 2, r * 0.7)], a0, a1, HW, 0.24, 14); sill(k, r * 0.99, -L / 2, w=0.15, a0=a0, a1=a1, paint=HG)
        for q in (0.0, 0.5): k.tube([(math.cos(math.radians(a)) * r * 1.03, -L * 0.2 + L * 0.35 * q + 0.35 * math.sin(math.radians(a * 3)), math.sin(math.radians(a)) * r * 1.03) for a in range(int(a0) + 16, int(a1) - 14, 14)], 0.07, HG, n=4)
        k.at(m, x, y, -r * 0.1, t)
    petals(k, -2.4, -2.6, 4.2, 46, [MG, MG, BL]); petals(k, 4.6, -1.4, 3.2, 28, [BL, MG]); petals(k, -5.6, 0.2, 2.0, 14, [MG]); [orchid(k, x, y, s, c) for x, y, s, c in ((-4.4, -3.2, 1.1, None), (2.2, -3.8, 1.3, None), (5.8, -2.6, 1.0, None), (-1.2, -4.6, 0.9, P('#c84828', '#f07048')), (-6.8, -0.8, 0.9, None))]
    for x, y, s in ((-0.4, -2.6, 1.0), (0.4, -2.2, 0.7), (4.0, -4.4, 0.9), (-5.8, -2.2, 0.8), (7.0, 0.4, 1.0)): k.tube([(x, y, 0), (x + 0.05, y, 0.55 * s)], 0.09 * s, P('#b8a8c8', '#d8ccE4'.lower()), n=6); k.lathe([(0.5 * s, 0.5 * s), (0.46 * s, 0.62 * s), (0.24 * s, 0.84 * s), (0.02, 0.92 * s)], (x + 0.05, y, 0), 10, VT)
    crystals(k, 5.6, 4.4, 0.8); crystals(k, -2.0, 5.6, 0.6, 30); pinktree(k, 3.4, 4.8, 1.25, 0, Paint('#8c1c54', top='#d03c78', dark=0.55, blotch=0.4, smooth=True)); return k
def odesyus(n):
    """Odesyus' Landing: a palisade of whole logs and a gate between two tall watchtowers hung with the lion's blue, the ship's boat and
    stores behind, the ship herself at the back."""
    k = Quel(n, 404, ST); LOGY = Paint('#9a6c38', top='#cc9c58', dark=0.55, blotch=0.35, var='#865a2c'); TIP = P('#d4c094', '#ecdcb4', 0.8, 0.2); WD = P('#5c4430', '#7a5c42', 0.62, 0.35, var='#4e3826'); BLU = P('#1f3a90', '#3858b8', 0.65, 0.2); GD = P('#c09430', '#e4bc50', 0.7, 0.2)
    def stakes(pts, h):
        for a, b in zip(pts, pts[1:]):
            c = max(1, round(math.dist(a, b) / 0.62))
            for i in range(c): t = (i + 0.5) / c; q = h * k.r.uniform(0.82, 1.12); x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; k.cyl(0.36, 0.32, q, (x, y, 0), n=7, paint=LOGY); k.cyl(0.32, 0.0, 0.55, (x, y, q), n=7, paint=TIP)
            k.tube([(a[0], a[1] - 0.34, h * 0.6), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 0.36, h * 0.54), (b[0], b[1] - 0.34, h * 0.6)], 0.08, ROPEP, n=4)
    def lion(x, y, z, w, h):
        k.box((w * 1.2, 0.14, 0.16), (x, y, z), paint=P('#7a3420', '#964a30')); k.prism([(x - w / 2, z), (x + w / 2, z), (x + w / 2, z - h), (x, z - h * 0.94), (x - w / 2, z - h)], y - 0.12, y - 0.04, GD); k.prism([(x - w * 0.42, z), (x + w * 0.42, z), (x + w * 0.42, z - h * 0.93), (x, z - h * 0.88), (x - w * 0.42, z - h * 0.93)], y - 0.17, y - 0.1, BLU)
        c = z - h * 0.46; s = w * 0.34; k.prism([(x + math.cos(a) * s * (1.0 if i % 2 else 0.74), c + math.sin(a) * s * (1.15 if i % 2 else 0.85)) for i, a in enumerate(i / 16 * math.tau for i in range(16))], y - 0.22, y - 0.15, GD); k.prism([(x - s * 0.4, c + s * 0.4), (x + s * 0.4, c + s * 0.4), (x + s * 0.34, c - s * 0.3), (x, c - s * 0.62), (x - s * 0.34, c - s * 0.3)], y - 0.26, y - 0.2, P('#e8c868', '#f4dc88')); [k.box((s * 0.2, 0.05, s * 0.1), (x + q * s * 0.2, y - 0.27, c + s * 0.06), paint=BLU) for q in (-1, 1)]
    def tower(x, y, h, s):
        w = 1.15 * s
        for a in (-1, 1):
            for b in (-1, 1): k.tube([(x + a * w * 1.3, y + b * w * 1.3, 0), (x + a * w * 0.86, y + b * w * 0.86, h)], 0.2 * s, WD, n=5)
        for q in (-1, 1): k.tube([(x - w * 1.2, y + q * w * 1.2, 0.5), (x + w, y + q * w, h * 0.52)], 0.1, WD, n=4); k.tube([(x + w * 1.2, y + q * w * 1.2, 0.5), (x - w, y + q * w, h * 0.52)], 0.1, WD, n=4); k.tube([(x + q * w * 1.2, y - w * 1.2, 0.5), (x + q * w, y + w, h * 0.52)], 0.1, WD, n=4)
        k.box((w * 2.5, w * 2.5, 0.26), (x, y, h * 0.76), paint=WD); [k.box((w * 2.4 if a else 0.12, 0.12 if a else w * 2.4, 0.75), (x + (0 if a else q * w * 1.16), y + (q * w * 1.16 if a else 0), h * 0.78), paint=WD) for a in (0, 1) for q in (-1, 1)]; [k.box((0.2, 0.2, h * 0.26), (x + a * w * 1.05, y + b * w * 1.05, h * 0.78), paint=WD) for a in (-1, 1) for b in (-1, 1)]
        k.box((w * 2.9, w * 2.9, 0.2), (x, y, h * 1.02), paint=WD); k.cyl(w * 2.0, 0.12, 0.95 * s, (x, y, h * 1.04), n=4, rot=(0, 0, 45), paint=P('#8c7454', '#ac9270', 0.66, 0.35)); lion(x, y - w * 1.32, h * 0.8, 1.7 * s, 3.0 * s)
    tower(-3.4, 0.4, 6.4, 1.0); tower(4.0, 1.4, 5.8, 0.92); stakes([(-9.4, 0.4), (-7.2, -1.6), (-4.9, -2.6), (-2.3, -3.0)], 1.9); stakes([(2.3, -3.0), (4.6, -2.8), (7.4, -1.8), (9.2, 0.2)], 1.9); stakes([(-2.3, -3.0), (-1.7, -3.1)], 3.0); stakes([(1.7, -3.1), (2.3, -3.0)], 3.0)
    for q in (-1, 1): k.tube([(q * 2.9, -4.4, 0), (q * 2.9, -4.4, 1.9)], 0.1, WD, n=5); lion(q * 2.9, -4.4, 1.9, 1.0, 1.35); k.tube([(q * 1.7, -3.5, 0), (q * 1.75, -3.6, 1.9)], 0.07, WD, n=5); k.flame(q * 1.75, -3.6, 1.85, 0.4)
    k.crates([(0.6, 3.4, 0, 0.8), (1.5, 3.7, 0, 0.7)]) if False else [k.crate(x, y, s, t) for x, y, s, t in ((0.4, 2.6, 0.8, 10), (1.4, 2.9, 0.7, -14), (-0.6, 3.0, 0.7, 30))]; k.keg(-6.4, 1.4, 0.45); k.keg(-7.3, 1.9, 0.42); k.keg(6.8, 1.4, 0.42)
    # The ship, moored behind.
    k.pool(0.2, 8.0, 7.6, 3.0, SEA, SAND, 0.6); m = k.mark(); H = P('#a8621f', '#cc8434', 0.62, 0.3, var='#94541a'); N = 10; v = []
    for i in range(N): t = i / (N - 1); X = -5.0 + 10.0 * t; w = 1.45 * math.sin(math.pi * (0.06 + 0.72 * t)) ** 0.8; zt = 1.7 + 1.5 * max(0, t - 0.68) * 3 + 0.8 * max(0, 0.25 - t) * 3; v += [(X, -w, zt), (X, -w * 0.8, 0.5), (X, 0, -0.2), (X, w * 0.8, 0.5), (X, w, zt), (X, w * 0.86, zt - 0.3), (X, -w * 0.86, zt - 0.3)]
    k.mesh(v, [[i * 7 + a, i * 7 + (a + 1) % 7, i * 7 + 7 + (a + 1) % 7, i * 7 + 7 + a] for i in range(N - 1) for a in range(7)] + [list(range(7))[::-1], list(range((N - 1) * 7, N * 7))], H); k.tube([(X, -1.45 * math.sin(math.pi * (0.06 + 0.72 * (X + 5) / 10)) ** 0.8 - 0.05, 1.25 + 1.1 * max(0, (X + 5) / 10 - 0.68) * 3) for X in (-4.4, -2, 0, 2, 4, 4.9)], 0.17, BLU, n=5)
    k.box((2.2, 2.3, 0.9), (3.7, 0, 2.3), paint=P('#a03c20', '#c05430', 0.65, 0.3), taper=0.9); k.box((2.4, 2.5, 0.16), (3.7, 0, 3.2), paint=BLU); k.tube([(-4.8, 0, 2.1), (-7.0, 0, 3.0)], [0.15, 0.06], H, n=6)
    for x, h in ((-2.6, 5.4), (0.4, 7.0), (3.0, 5.0)):
        k.cyl(0.16, 0.08, h, (x, 0, 1.0), n=7, paint=H)
        for z, L in ((h * 0.62, 1.9), (h * 0.92, 1.4)): k.tube([(x, -L, z + 0.8), (x, 0, z + 1.0), (x, L, z + 0.8)], 0.07, H, n=5); k.tube([(x + 0.08, -L * 0.9, z + 0.7), (x + 0.12, 0, z + 0.72), (x + 0.08, L * 0.9, z + 0.7)], [0.1, 0.22, 0.1], P('#a89a80', '#c8bca4', 0.75, 0.25), n=6)
        [k.tube([(x, 0, h * 0.95), (x + 0.4, q * 1.2, 1.9)], 0.025, ROPEP, n=3) for q in (-1, 1)]
    k.at(m, 0.3, 8.0, -0.1, 8, 0.86); return k
def bristlelimb_village(n):
    """Bristlelimb Village: hollow logs for dens, sheets of bark propped at their mouths, cages of sticks for the Stillpine they've
    taken, a pink tree and a violet crystal in the grass."""
    k = Quel(n, 405, ST); hollowlog(k, -4.2, 0.8, 3.6, 1.45, 28); hollowlog(k, 3.6, 2.4, 4.2, 1.55, -22); hollowlog(k, -0.6, 4.6, 3.0, 1.25, 4)
    k.fire(0.2, -0.6, 1.0); k.cage(-6.4, -2.6, 0.95, 14); k.cage(5.2, -2.4, 1.0, -18); k.cage(7.0, -0.4, 0.8, 24); pinktree(k, -0.9, 1.9 + 0.4, 0.95); crystals(k, 7.4, 3.0, 0.62); [drumstump(k, *q) for q in ((-2.2, -2.2, 0.42, 0.7), (-3.0, -2.8, 0.34, 0.5), (2.2, -2.6, 0.45, 0.8), (3.0, -3.0, 0.3, 0.5), (1.6, 1.2, 0.36, 0.6))]
    totem(k, -7.6, 1.8, 0.55, 2.8, 18); k.tube([(2.0, -4.4, 0.35), (4.4, -4.9, 0.4), (6.6, -4.4, 0.35)], [0.42, 0.4, 0.5], LOGB, n=8); return k
def stillpine(n):
    """Stillpine Hold: the wide low mouth of the cave under a cap of brown rock, totems with carved faces to either side, a palisade
    of bones and sticks, the bonfire, baskets piled by it."""
    k = Quel(n, 406, ST); BR = Paint('#6a563c', top='#92795a', dark=0.55, blotch=0.35, var='#5a4832', smooth=True); k.boulders([(-5.2, 4.6, 0, 2.5, 1.05), (5.4, 4.6, 0, 2.5, 1.1), (0, 6.2, 0, 3.0, 1.2), (-7.6, 2.6, 0, 1.6, 0.8), (7.8, 2.8, 0, 1.6, 0.8)], SEAROCK)
    k.cave(0, 2.6, 2.7, 2.3, BR, 1.8, 0.75); k.rock(2.4, (0, 4.0, 3.2), scale=(1.75, 1.0, 0.5), paint=BR, sub=2, rough=0.25); k.rock(1.4, (2.4, 3.4, 2.6), scale=(1.4, 1.0, 0.6), paint=BR, sub=2, rough=0.3); bigfir(k, -0.6, 5.6, 7.6, 0.6); boughs(k, -0.6, 5.6, 5.2, 10.0, 2.3)
    totem(k, 5.0, 0.8, 0.92, 3.6, -12); totem(k, 3.5, 0.2, 0.55, 2.0, -6, False); totem(k, 6.7, 0.1, 0.55, 2.1, -20, False); totem(k, -5.2, 0.9, 0.62, 2.2, 14); totem(k, -6.9, 0.3, 0.5, 1.8, 22, False)
    for i in range(12): x = -3.4 + i * 0.62; y = 1.3 - 0.5 * math.sin(i / 11 * math.pi); q = 0 if 4 <= i <= 7 else 1; q and k.tube([(x, y, 0), (x + 0.15 * (i % 3 - 1), y - 0.1, 0.9 + 0.3 * (i % 2))], [0.12, 0.03], k_BONE if i % 2 else LOGB, n=5)
    k.skull(-2.2, 0.6, 0, 0.32); k.skull(2.4, 0.7, 0, 0.32); k.fire(0, -2.8, 1.35); [k.cyl(q * 0.85, q, q * 1.3, (x, y, z), n=9, paint=WICK) for x, y, z, q in ((-3.2, -2.4, 0, 0.45), (-3.9, -2.9, 0, 0.42), (-3.5, -2.6, 0.58, 0.36), (2.6, -3.4, 0, 0.45))]; [k.cyl(q * 1.04, q * 1.04, 0.1, (x, y, z), n=9, paint=ROPEP) for x, y, z, q in ((-3.2, -2.4, 0.5, 0.45), (-3.9, -2.9, 0.46, 0.42), (2.6, -3.4, 0.5, 0.45))]; return k
k_BONE = P('#c4b898', '#e2d8bc', 0.7, 0.2)
def emberglade(n):
    """The Emberglade: scorched giants of firs with dead spikes for boughs, a grey stone cut with the sign of fire, embers underfoot."""
    k = Quel(n, 407, ST); bigfir(k, -4.8, 2.6, 7.6, 0.85, True); bigfir(k, 3.4, 4.4, 8.2, 0.8, True, turn=40); bigfir(k, 0.0, 5.8, 6.4, 0.55, True, turn=80); bigfir(k, 6.6, 0.8, 3.0, 0.7, True, True); bigfir(k, -1.6, 1.4, 1.1, 0.75, True, True)
    m = k.mark(); k.lathe([(0.98, -0.1), (1.02, 0.8), (0.96, 2.0), (0.7, 2.7), (0.05, 2.85)], (0, 0, 0), 9, P('#747680', '#9c9ea6', 0.6, 0.25), wob=lambda i, r, z: (r * (1.0 if i % 2 else 0.9), z)); k.group(m, scale=1.0); F = -1.02; FS = lit('#ff9040', '#e05810', 0.4)
    [k.tube(spline([(q * 0.05, F, 0.9), (q * 0.42, F, 1.2), (q * 0.4, F, 1.65), (q * 0.12, F + 0.04, 1.55)], 3), 0.06, FS, n=4) for q in (-1, 1)]; k.tube([(0, F, 0.8), (0.05, F, 1.5), (-0.05, F + 0.05, 2.1)], 0.06, FS, n=4); k.at(m, 3.0, 0.4, 0, -8, 1.1)
    for x, y, r in ((-1.0, -1.8, 1.5), (-5.2, -1.2, 0.9), (4.6, -2.6, 1.0)): k.lathe([(r, 0), (r * 0.7, 0.07), (0.02, 0.09)], (x, y, 0), 11, Paint('#1c1512', top='#2e221c', dark=0.7, blotch=0.4)); [k.ball(0.13, (x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5, 0.1), paint=FIRE, sub=1) for a in (0.4, 1.7, 3.0, 4.6)]; k.flame(x, y, 0, r * 0.62)
    k.tube([(-3.6, -3.4, 0.3), (-1.2, -4.2, 0.42), (1.4, -4.2, 0.34)], [0.36, 0.34, 0.2], P('#2c2628', '#423a3c', 0.6, 0.35), n=8); [k.flame(x, y, 0.5, 0.32) for x, y in ((-2.4, -3.8), (0.4, -4.2))]; k.boulders([(-7.0, 0.4, 0, 0.8, 0.8), (6.8, -1.6, 0, 0.6, 0.6)], SEAROCK); return k
def stumpden(k, x, y, r, h, turn=0, lamp=None):
    """An owlkin's den: the hollow stump of a giant fir, split and jagged at its top, a low dark door between the roots."""
    m = k.mark(); N = 18; v = []; rows = ((0, 1.35), (0.5, 1.1), (h * 0.45, 0.96), (h, 0.92)); J = [k.r.uniform(-0.2, 0.9) * (1.6 if 3 < i < 9 else 0.8) for i in range(N)]
    for z, q in rows: v += [(math.cos(i / N * math.tau) * r * q * (1.08 if i % 2 else 0.93), math.sin(i / N * math.tau) * r * q * (1.08 if i % 2 else 0.93), z + (J[i] if z == h else 0)) for i in range(N)]
    v += [(math.cos(i / N * math.tau) * r * 0.72, math.sin(i / N * math.tau) * r * 0.72, h + J[i] - 0.05) for i in range(N)] + [(math.cos(i / N * math.tau) * r * 0.66, math.sin(i / N * math.tau) * r * 0.66, h * 0.7) for i in range(N)]
    k.mesh(v, [list(range(5 * N, 6 * N))] + [[l * N + i, l * N + (i + 1) % N, l * N + N + (i + 1) % N, l * N + N + i] for l in range(5) for i in range(N)], FIR); k.prism([(-r * 0.4, 0), (r * 0.4, 0), (r * 0.34, r * 0.55), (0, r * 0.85), (-r * 0.34, r * 0.55)], -r * 1.3, -r * 0.4, VOID); k.tube(spline([(-r * 0.55, -r * 1.3, 0), (-r * 0.44, -r * 1.2, r * 0.6), (0, -r * 1.12, r * 0.98), (r * 0.44, -r * 1.2, r * 0.6), (r * 0.55, -r * 1.3, 0)], 3), 0.16, FIR, n=6)
    k.ball(r * 0.7, (r * 0.15, 0.1, h + 0.2), scale=(1, 0.9, 0.3), paint=P('#8a7a62', '#a8967a', 0.7, 0.3), sub=1)
    if lamp: k.ball(r * 0.3, (0, -r * 0.95, r * 0.25), paint=lamp, sub=1)
    k.at(m, x, y, 0, turn)
def brush(k, x, y, s=1.0, turn=0):
    """A hut of woven sticks."""
    W = P('#4e4030', '#6c5a42', 0.62, 0.4); m = k.mark(); k.lathe([(1.2, 0), (1.16, 0.5), (0.8, 1.15), (0.3, 1.6), (0.03, 1.75)], (0, 0, 0), 9, P('#3a3024', '#524432', 0.6, 0.4), wob=lambda i, r, z: (r * (1.06 if i % 2 else 0.95), z)); [k.tube([(math.cos(a) * 1.3, math.sin(a) * 1.3, 0), (math.cos(a + 0.35) * 0.9, math.sin(a + 0.35) * 0.9, 1.1), (math.cos(a + 0.9) * 0.16, math.sin(a + 0.9) * 0.16, 1.95)], [0.07, 0.06, 0.03], W, n=4) for a in (i / 10 * math.tau for i in range(10))]
    [k.tube([(math.cos(a) * 1.3, math.sin(a) * 1.3, 0), (math.cos(a - 0.4) * 0.92, math.sin(a - 0.4) * 0.92, 1.1)], 0.05, W, n=4) for a in (i / 10 * math.tau for i in range(10))]; k.prism([(-0.4, 0), (0.4, 0), (0.25, 0.7), (-0.25, 0.7)], -1.32, -0.8, VOID); k.at(m, x, y, 0, turn, s)
def feathertotem(k, x, y, h=3.2, turn=0):
    """The owlkin's marker: a post in bundled sticks and feathers, antlers on top."""
    m = k.mark(); W = P('#4a3c2e', '#66543e', 0.62, 0.35); k.cyl(0.18, 0.14, h, (0, 0, 0), n=7, paint=W); k.lathe([(0.75, h * 0.42), (0.6, h * 0.66), (0.3, h * 0.86)], (0, 0, 0), 9, W, wob=lambda i, r, z: (r * (1.1 if i % 2 else 0.8), z - 0.2 * (i % 2))); k.tube([(-1.1, 0, h * 0.72), (1.1, 0, h * 0.72)], 0.1, W, n=5); [k.tube([(q * a, 0, h * 0.72), (q * a, -0.05, h * 0.5)], [0.1, 0.02], P('#a898b0', '#c8bcd0'), n=4) for q in (-1, 1) for a in (0.6, 0.85, 1.05)]
    k.skull(0, -0.15, h * 0.84, 0.24); [k.tube(spline([(0, 0, h), (q * 0.5, 0, h + 0.3), (q * 0.75, 0, h + 0.9)], 3), [0.09, 0.07, 0.01], k_BONE, n=5) for q in (-1, 1)]; [k.tube([(q * 0.5, 0, h + 0.3), (q * 0.95, 0, h + 0.45)], [0.06, 0.01], k_BONE, n=4) for q in (-1, 1)]; k.at(m, x, y, 0, turn)
def owlkinden_nestlewood(n):
    """Nestlewood Hills: the hollow stumps of two giants, a bonfire between them, huts of woven sticks, a pink tree, a crystal in a cauldron."""
    k = Quel(n, 408, ST); stumpden(k, 4.4, 1.8, 2.2, 4.4, -16); stumpden(k, -4.6, 2.6, 1.7, 3.2, 18); brush(k, -5.6, -2.2, 1.0, 40); brush(k, 0.4, 5.4, 1.05, -4); k.fire(-0.2, 0.0, 1.35); feathertotem(k, -1.8, 3.4, 3.2, 8); pinktree(k, 2.6, -2.8, 0.9)
    k.tube([(-3.4, -1.0, 0.26), (-1.9, -1.9, 0.26)], 0.26, FIR, n=8); k.tube([(1.6, 1.2, 0.24), (2.2, -0.6, 0.24)], 0.24, FIR, n=8); [(k.tube([(x, y, 0), (x, y, 1.8)], 0.07, FIR, n=5), k.flame(x, y, 1.75, 0.35)) for x, y in ((-2.8, 1.6), (1.8, 2.6), (6.6, -1.2))]
    k.lathe([(0.2, 0.1), (0.56, 0.3), (0.62, 0.6), (0.5, 0.8), (0.42, 0.7)], (-1.4, -3.8, 0), 10, BLACK); k.crystal((-1.4, -3.8, 0.6), (-0.5, 0, 1), 1.0, 0.22, CR); k.boulders([(7.6, 3.6, 0, 1.2, 1.2), (-7.4, 1.4, 0, 0.8, 0.9)], SEAROCK); return k
def pavilion(k, x, y, s=1.0, turn=0, cloth=None, shut=False):
    """The blood elves' field pavilion: a low scalloped top of olive cloth over bent golden ribs that run on past the eaves."""
    C = cloth or P('#6e6a48', '#928c62', 0.6, 0.28, var='#5e5a3c'); W = P('#a87c44', '#cca064', 0.62, 0.25); m = k.mark(); N = 8; k.lathe([(1.75, 1.75), (1.85, 2.1), (1.3, 2.65), (0.5, 3.05), (0.04, 3.1)], (0, 0, 0), 16, C, wob=lambda i, r, z: (r, z - (0.22 if i % 2 and z < 1.8 else 0)))
    for i in range(N): a = i / N * math.tau + 0.2; c, d = math.cos(a), math.sin(a); k.tube(spline([(c * 0.2, d * 0.2, 3.15), (c * 1.35, d * 1.35, 2.74), (c * 1.98, d * 1.98, 2.1), (c * 2.25, d * 2.25, 2.0)], 3), [0.1, 0.1, 0.1, 0.05], W, n=5); i % 2 or k.tube([(c * 1.7, d * 1.7, 0), (c * 1.76, d * 1.76, 2.1)], 0.13, W, n=6)
    k.basin([(1.92, 1.98), (1.92, 2.14), (1.8, 2.14), (1.8, 1.98)], (0, 0, 0), 16, P('#a8341c', '#cc5030')); k.ball(0.16, (0, 0, 3.3), paint=GO, sub=1)
    if shut: k.lathe([(1.7, 0), (1.66, 1.8)], (0, 0, 0), 16, P('#7a3028', '#983e34', 0.62, 0.25), wob=lambda i, r, z: (r * (1.0 if i % 2 else 0.95), z)); k.prism([(-0.5, 0), (0.5, 0), (0.1, 1.7), (-0.1, 1.7)], -1.72, -1.1, VOID)
    else: k.disc(1.5, (0, 0, 0.05), n=16, paint=P('#7a2424', '#963434', 0.75, 0.2)); k.cyl(0.42, 0.5, 0.7, (-0.5, 0.2, 0), n=9, paint=P('#8a6a3c', '#a8854e')); k.crate(0.55, 0.3, 0.6, 14)
    k.at(m, x, y, 0, turn, s)
def elfscouts(n):
    """Shadow Ridge: the Sunhawks' camp in a fold of the rocks, round pavilions of olive cloth on gilded ribs, a red one laced shut,
    torches along the track and a gilded brazier burning blue."""
    k = Quel(n, 409, ST); pavilion(k, 4.0, -0.6, 1.15, -12); pavilion(k, 4.6, 4.2, 0.95, -20, shut=True); pavilion(k, -1.2, 4.6, 1.0, 6); pavilion(k, -4.6, 1.6, 0.92, 18); BL = lit('#5890ff', '#2c5ce0', 0.4)
    k.lathe([(0.6, 0), (0.3, 0.3), (0.22, 1.2), (0.7, 1.7), (0.75, 1.95), (0.55, 1.85)], (-4.4, -2.0, 0), 10, P('#a8241c', '#cc3c2c', 0.65)); [k.fin(spline([(-4.4 + math.cos(a) * 0.65, -2.0 + math.sin(a) * 0.65, 1.7), (-4.4 + math.cos(a) * 1.0, -2.0 + math.sin(a) * 1.0, 2.3), (-4.4 + math.cos(a) * 0.7, -2.0 + math.sin(a) * 0.7, 3.0)], 3), [0.24, 0.2, 0.02], [0.08] * 3, GO, side=(-math.sin(a), math.cos(a), 0)) for a in (0.5, 2.6, 4.7)]; k.flame(-4.4, -2.0, 1.85, 0.6, BL, lit('#c0d8ff', '#80a8f0', 0.4))
    [(k.tube([(x, y, 0), (x, y, 1.8)], 0.07, TIMBER, n=5), k.flame(x, y, 1.75, 0.36)) for x, y in ((1.2, -3.8), (-1.4, 1.6), (1.6, 2.4))]; k.elfbanner(1.0, 6.0, 3.0); k.crate(-2.4, 0.2, 0.7, 20); k.keg(6.4, -2.6, 0.45); k.keg(5.7, -3.2, 0.42); k.boulders([(-7.0, 3.8, 0, 1.9, 1.1), (-6.8, -0.4, 0, 1.2, 1.1), (7.6, 2.0, 0, 1.3, 1.4), (1.8, 7.2, 0, 1.3, 1.2)], SEAROCK); return k
def geezle(n):
    """Geezle's Camp: blue and green tarpaulins slung on lashed frames, cauldrons with crystals steeping in them, the great cluster they
    were cut from, and the pick that did it."""
    k = Quel(n, 410, ST); BT = P('#2c6cb0', '#4c94d8', 0.65, 0.25); GT = P('#6c9424', '#98bc3c', 0.65, 0.25); W = P('#7a5434', '#987048', 0.65, 0.35)
    def lean(x, y, w, d, turn, cloths):
        m = k.mark()
        for q in (-1, 1): k.tube([(q * w / 2, -d / 2, 0), (q * w / 2, -d / 2, 2.1)], 0.12, W, n=5); k.tube([(q * w / 2, d / 2, 0), (q * w / 2, d / 2, 1.2)], 0.12, W, n=5); k.tube([(q * w / 2, -d / 2 - 0.3, 2.15), (q * w / 2, d / 2 + 0.3, 1.1)], 0.1, W, n=5); k.cyl(0.18, 0.18, 0.3, (q * w / 2, -d / 2, 1.85), n=6, paint=ROPEP)
        k.tube([(-w / 2 - 0.3, -d / 2, 2.12), (w / 2 + 0.3, -d / 2, 2.12)], 0.11, W, n=5); k.tube([(-w / 2 - 0.3, d / 2, 1.2), (w / 2 + 0.3, d / 2, 1.2)], 0.1, W, n=5); c = len(cloths)
        for i, p in enumerate(cloths): x0, x1 = -w / 2 + w * i / c, -w / 2 + w * (i + 1) / c; k.fin([((x0 + x1) / 2, -d / 2 - 0.15, 2.22), ((x0 + x1) / 2, 0, 1.48), ((x0 + x1) / 2, d / 2 + 0.1, 1.32), ((x0 + x1) / 2, d / 2 + 0.4, 0.4)], [(x1 - x0) * 0.98] * 4, [0.06] * 4, p)
        k.at(m, x, y, 0, turn)
    lean(-4.2, 0.8, 3.0, 2.2, 26, [BT, GT]); lean(-0.6, 3.6, 3.0, 2.0, 4, [GT, GT]); lean(3.6, 3.0, 3.2, 2.2, -16, [BT, BT, GT]); k.fire(-0.2, -0.4, 0.8)
    for x, y in ((-2.0, 1.4), (-1.0, 1.5), (-5.0, -1.8)): k.lathe([(0.2, 0.08), (0.52, 0.28), (0.58, 0.56), (0.46, 0.76), (0.4, 0.66)], (x, y, 0), 10, BLACK); k.crystal((x, y, 0.5), (0.2, 0, 1), 0.7, 0.2, CR)
    [k.crystal((x, y, -0.2), l, h, r, CR) for x, y, l, h, r in ((3.6, -2.0, (-0.12, 0, 1), 3.4, 0.62), (4.7, -1.7, (0.22, 0, 1), 2.7, 0.55), (4.4, -2.8, (0.1, -0.2, 1), 1.7, 0.6), (3.0, -2.8, (-0.3, -0.1, 1), 1.2, 0.36))]; k.tube([(6.0, -2.8, 0), (6.25, -2.8, 1.3)], 0.07, W, n=5); k.tube(spline([(5.7, -2.8, 1.0), (6.25, -2.8, 1.4), (6.8, -2.8, 1.05)], 3), [0.02, 0.1, 0.02], STEEL, n=5)
    k.crate(2.4, 0.8, 0.8, 10); k.crate(3.3, 0.6, 0.65, -16); k.keg(-5.8, -0.8, 0.42); pinktree(k, 0.9, 5.6, 1.1); pinktree(k, -5.6, 3.6, 1.0); return k
STEEL = P('#7c8894', '#b0bcc8', 0.65, 0.15)
def rotunda(k, x, y, z, r, h, dome=True, broken=False):
    """A round open temple of the night elves': fluted columns under a heavy ring and a carved dome."""
    st = MARB; k.cyl(r * 1.22, r * 1.18, 0.35, (x, y, z), n=20, paint=st.foot); k.cyl(r * 1.08, r * 1.04, 0.3, (x, y, z + 0.35), n=20, paint=st.trim); Z = z + 0.65; k.cyl(r * 0.6, r * 0.58, h, (x, y, Z), n=14, paint=st.tones[1])
    for i in range(8): a = (i + 0.5) / 8 * math.tau; m = k.mark(); k.fluted(0, 0, h - 0.5, r * 0.16); k.at(m, x + math.cos(a) * r * 0.88, y + math.sin(a) * r * 0.88, Z); 
    for i in range(4): a = i / 4 * math.tau - math.pi / 2; m = k.mark(); k.prism([(-r * 0.24, 0.3), (r * 0.24, 0.3), (r * 0.24, h * 0.6), (0, h * 0.8), (-r * 0.24, h * 0.6)], -r * 0.62, -r * 0.4, VOID); k.group(m, rot=(0, 0, math.degrees(a) + 90)); k.group(m, loc=(x, y, Z))
    k.cyl(r * 1.1, r * 1.14, 0.4, (x, y, Z + h), n=20, paint=st.tones[2]); k.cyl(r * 1.2, r * 1.2, 0.2, (x, y, Z + h + 0.4), n=20, paint=st.trim); T = Z + h + 0.6; G = P('#7ea07c', '#a4c09c', 0.65, 0.3, var='#6e906c'); k.lathe([(r * 1.04, T), (r * 1.0, T + r * 0.3), (r * 0.78, T + r * 0.62), (r * 0.4, T + r * 0.82), (0.03, T + r * 0.88)], (x, y, 0), 18, G)
    for i in range(8): a = i / 8 * math.tau; k.tube([(x + math.cos(a) * r * q, y + math.sin(a) * r * q, T + r * w) for q, w in ((1.06, 0.02), (1.02, 0.32), (0.79, 0.65), (0.4, 0.85))], 0.09, st.trim, n=5); k.tube(spline([(x + math.cos(a + 0.12) * r * 1.05, y + math.sin(a + 0.12) * r * 1.05, T + 0.1), (x + math.cos(a + 0.4) * r * 0.98, y + math.sin(a + 0.4) * r * 0.98, T + r * 0.4), (x + math.cos(a + 0.6) * r * 1.04, y + math.sin(a + 0.6) * r * 1.04, T + 0.1)], 3), 0.06, st.trim, n=4)
def lintel(k, x, y, h=3.0, w=2.6, turn=0, down=False):
    """Two columns and what they still hold up."""
    m = k.mark(); [k.fluted(q * w / 2, 0, h, 0.42) for q in (-1, 1)]; k.box((w + 1.3, 1.0, 0.5), (0, 0, h + 0.5), paint=MARB.trim); k.box((w + 1.5, 1.1, 0.16), (0, 0, h + 1.0), paint=MARB.foot); k.at(m, x, y, 0, turn)
def wrathscale_point(n):
    """Wrathscale Point: a round domed temple of green-white marble on its mound, columns left standing with blocks for hats, a paired
    pier, steps, coral lamps the naga have set there."""
    k = Quel(n, 411, MARB); k.rock(3.8, (1.6, 3.6, 0.2), scale=(1.2, 1.0, 0.42), paint=SEAROCK, sub=2, rough=0.15); rotunda(k, 1.6, 3.6, 1.35, 2.2, 3.1); [k.box((3.0 - 0.1 * i, 0.6, 0.3), (1.6, -1.0 + 0.52 * i, 0.27 * i), paint=MARB.tones[i % 3]) for i in range(5)]
    for x, y, h in ((-3.4, -1.4, 2.6), (3.6, -2.8, 2.9), (7.0, -1.2, 2.5)): k.fluted(x, y, h, 0.48); k.prism([(x - 0.95, h + 0.4), (x + 0.95, h + 0.4), (x + 1.2, h + 1.05), (x - 1.2, h + 1.05)], y - 0.7, y + 0.7, MARB.tones[2])
    m = k.mark(); [k.fluted(a, b, 4.2, 0.4) for a, b in ((-0.6, 0), (0.6, 0), (0, 0.8))]; k.cyl(1.35, 1.4, 0.4, (0, 0.3, 4.7), n=12, paint=MARB.trim); k.cyl(1.2, 1.1, 0.25, (0, 0.3, 5.1), n=12, paint=MARB.foot); k.at(m, -6.0, 3.6); k.fluted(-1.6, 1.4, 1.2, 0.45, True); k.at(_lay(k, 2.4), -0.6, -3.6, 0.42, 24); k.boulders([(-3.6, 4.8, 0, 0.8, 0.7), (6.6, 4.8, 0, 1.0, 1.0)], SEAROCK)
    for x, y in ((-1.4, -2.6), (5.2, -0.4)): coral(k, x, y)
    pinktree(k, -3.8, 1.6, 0.95); return k
def _lay(k, L, S=None): S = S or k.st; m = k.mark(); k.tube([(-L / 2, 0, 0), (L / 2, 0, 0)], 0.44, S.tones[0], n=12); k.cyl(0.58, 0.55, 0.25, (L / 2, 0, 0), rot=(0, 90, 0), n=12, paint=S.trim); return m
def coral(k, x, y, s=1.0, c=None): C = c or lit('#50e0e8', '#20a0b8', 0.35); [k.tube(spline([(x, y, 0), (x + math.cos(a) * 0.3 * s, y + math.sin(a) * 0.3 * s, 0.6 * s), (x + math.cos(a) * 0.5 * s, y + math.sin(a) * 0.5 * s, 1.2 * s)], 3), [0.12 * s, 0.09 * s, 0.03], P('#2c6c78', '#4c98a4', 0.65), n=5) for a in (0.4, 2.4, 4.4)]; k.ball(0.26 * s, (x, y, 1.0 * s), paint=C, sub=2)
def tidecave(n):
    """Tides' Hollow: a cave under smooth dark rock with great flat slabs stood about its mouth, the naga's marble steps going down,
    a column fallen askew, a carved block, their red standard."""
    k = Quel(n, 412, MARB); SL = Paint('#5c5e68', top='#82848e', dark=0.6, blotch=0.3, var='#50525c'); k.boulders([(-3.6, 4.8, 0, 2.5, 0.95), (3.4, 5.0, 0, 2.5, 0.95), (0, 5.8, 0, 2.7, 1.3)], SEAROCK); k.cave(0, 2.6, 2.1, 2.7, SEAROCK, 1.8, 0.8); k.rock(2.6, (0, 4.2, 3.0), scale=(1.5, 0.9, 0.5), paint=SEAROCK, sub=2, rough=0.12)
    for x, y, h, w, l, t in ((-4.0, 2.2, 3.6, 2.0, -0.4, 12), (4.4, 2.4, 4.4, 1.8, 1.3, -10), (2.6, -0.4, 2.7, 1.7, 0.2, -24), (-5.8, 0.0, 1.9, 2.2, -0.5, 30), (6.2, 0.2, 1.9, 2.0, 0.6, -28), (4.8, -1.2, 1.7, 1.2, 0.1, -20)): m = k.mark(); k.prism([(-w / 2, -0.1), (w / 2, -0.1), (w * 0.52 + l * 0.6, h * 0.6), (l + w * 0.3, h), (l - w * 0.3, h * 0.86), (-w * 0.52 + l * 0.4, h * 0.5)], -0.42, 0.42, SL); k.at(m, x, y, 0, t)
    [k.box((3.6 - 0.2 * i, 0.55, 0.16), (-0.6, 0.9 - 0.5 * i, 0.44 - 0.11 * i), paint=MARB.tones[i % 3]) for i in range(5)]; m = k.mark(); k.fluted(0, 0, 2.6, 0.42); k.group(m, rot=(0, 16, 0)); k.at(m, -3.0, -0.2, 0, 0); m = k.mark(); k.box((2.0, 0.6, 1.1), (0, 0, 0), paint=MARB.tones[0]); k.star(0, -0.36, 0.55, 0.42, MARB.trim, 8, 0.1); k.group(m, rot=(-52, 0, 0)); k.at(m, 1.8, -3.6, 0.5, -22)
    m = k.mark(); k.tube([(0, 0, 0), (0, 0, 2.6)], 0.06, TIMBER, n=5); k.prism([(0, 2.5), (1.0, 2.35), (0.7, 1.95), (1.0, 1.6), (0, 1.75)], -0.04, 0.04, P('#a8242c', '#cc3c40')); [k.tube([(0, 0, 2.5), (q * 0.25, 0, 2.7), (q * 0.22, 0, 3.0)], [0.05, 0.04, 0.01], GO, n=4) for q in (-1, 0, 1)]; k.at(m, -1.6, 1.8); coral(k, 1.2, 1.0, 0.9); coral(k, -4.8, -1.8, 0.8); k.pool(-1.0, -2.9, 2.0, 1.0, SEA, SAND, 1.0); return k
def silvermyst(n):
    """Silvermyst Isle: the night elves' fishing lodge with the ship's crystals fallen clean through its roof, a great blue shark hung
    by the tail from its gable, the tree's violet banner over the door."""
    k = Quel(n, 413, ST); W = P('#5c5264', '#7e7288', 0.62, 0.35, var='#4e4456'); RF = P('#4a4454', '#6a6276', 0.62, 0.35, var='#3e3848'); Y0, Y1 = -1.2, 4.6; HX = 3.2
    k.box((7.6, 6.8, 0.4), (0, 1.6, 0), paint=ST.foot); k.box((3.0, 1.0, 0.2), (0, -2.2, 0), paint=ST.trim)
    for q in (-1, 1): k.cyl(0.52, 0.44, 2.2, (q * 1.6, Y0 - 0.2, 0.4), n=9, paint=ST.tones[1]); k.cyl(0.62, 0.62, 0.3, (q * 1.6, Y0 - 0.2, 0.4), n=9, paint=ST.trim); k.cyl(0.6, 0.62, 0.3, (q * 1.6, Y0 - 0.2, 2.4), n=9, paint=ST.trim); k.box((0.6, 0.6, 2.4), (q * HX, Y0, 0.4), paint=W); k.box((0.4, 5.6, 2.2), (q * HX, 1.7, 0.4), paint=W); k.box((0.6, 0.6, 2.4), (q * HX, Y1, 0.4), paint=W)
    k.box((6.0, 0.4, 2.2), (0, Y1, 0.4), paint=W); k.prism([(-1.1, 0.4), (1.1, 0.4), (1.1, 2.6), (-1.1, 2.6)], Y0 + 0.5, Y0 + 0.8, VOID); k.tube([(-HX - 1.1, Y0 - 0.5, 2.95), (0, Y0 - 0.65, 3.05), (HX + 1.1, Y0 - 0.5, 2.9)], 0.3, W, n=7)
    k.prism([(-HX, 2.7), (HX, 2.7), (0, 6.1)], Y0, Y0 + 0.3, W); k.prism([(-HX, 2.7), (HX, 2.7), (0, 6.1)], Y1 - 0.2, Y1, W)
    for s in (-1, 1):   # The roof, a side torn open where the crystals came in.
        for i in range(7):
            y0 = Y0 - 0.7 + i * 0.98; lo = 0.0; hi = 1.0 if s > 0 or i not in (2, 3, 4) else (0.4 if i != 3 else 0.28); P0 = [(s * (HX + 0.8) * (1 - t * hi) , y0 + 0.5, 2.5 + 3.9 * (t * hi) ** 1.25) for t in (0, 0.35, 0.7, 1)]; k.fin(P0, [1.04] * 4, [0.2, 0.2, 0.2, 0.18], RF if i % 2 else W, side=(0, 1, 0))
    k.tube(spline([(0, Y1 + 1.0, 6.7), (0, 1.8, 6.25), (0, Y0 - 0.6, 6.7), (0, Y0 - 1.3, 7.6)], 3), [0.24, 0.26, 0.34, 0.4], W, n=5); [k.box((0.3, 0.26, 0.9), (-HX * 0.55 - 0.3 * i, 0.4 + 0.8 * i, 4.2 - 0.3 * i), rot=(0, 24 - 40 * (i % 2), 0), paint=W) for i in range(4)]
    for x, y, l, h, r in ((-1.6, 2.0, (-0.55, 0.1, 1), 8.4, 0.95), (-0.8, 3.0, (-0.32, 0.08, 1), 8.8, 0.8), (-2.6, 1.2, (-0.7, 0, 1), 5.4, 0.6)): k.crystal((x, y, 0.2), l, h, r, CR)
    # The shark.
    SH = Paint('#2c7cb4', top='#60b4e0', dark=0.6, blotch=0.2, smooth=True); BE = P('#a8c4cc', '#d0e4e8'); X, YY = 1.75, Y0 - 1.3; k.tube([(0.2, Y0 - 1.2, 7.3), (X, YY, 6.5)], 0.05, ROPEP, n=4); k.tube([(X, YY, 6.3), (X, YY, 5.4), (X + 0.05, YY, 4.2), (X + 0.12, YY, 3.2), (X + 0.2, YY - 0.1, 2.3), (X + 0.26, YY - 0.2, 1.8)], [0.1, 0.22, 0.46, 0.5, 0.3, 0.04], SH, n=9); k.tube([(X + 0.02, YY - 0.2, 4.4), (X + 0.1, YY - 0.24, 3.2), (X + 0.18, YY - 0.24, 2.3)], [0.2, 0.32, 0.16], BE, n=7)
    [k.fin([(X, YY, 6.2), (X + q * 0.45, YY, 6.5), (X + q * 0.8, YY, 6.4)], [0.3, 0.24, 0.03], [0.1, 0.08, 0.02], SH, side=(0, 0, 1)) for q in (-1, 1)]; [k.fin([(X + q * 0.35, YY, 3.6), (X + q * 0.85, YY, 4.0), (X + q * 1.15, YY, 4.2)], [0.5, 0.32, 0.03], [0.1, 0.08, 0.02], SH, side=(0, 0, 1)) for q in (-1, 1)]; k.box((0.4, 0.14, 0.12), (X + 0.2, YY - 0.34, 2.35), paint=VOID)
    k.prism([(-1.05, 5.0), (-0.0, 5.0), (0.0, 3.5), (-0.5, 3.3), (-1.05, 3.5)], Y0 - 0.12, Y0 - 0.04, P('#38206c', '#54389a')); k.tube([(-0.52, Y0 - 0.16, 3.6), (-0.52, Y0 - 0.16, 4.2)], 0.05, STEEL, n=4); k.ball(0.26, (-0.52, Y0 - 0.16, 4.45), scale=(1, 0.2, 0.8), paint=STEEL, sub=1); k.torii(5.6, -1.6, 1.0, 0.6) if False else None
    k.cyl(0.34, 0.3, 1.3, (5.6, -1.4, 0), n=8, paint=ST.trim); k.ball(0.24, (5.6, -1.4, 1.5), paint=GLASSB, sub=2); bigfir(k, 6.6, 3.8, 6.8, 0.6); boughs(k, 6.6, 3.8, 3.6, 10.0, 2.5); pinktree(k, -6.4, -0.6, 0.9); k.crate(-3.0, -2.6, 0.7, 14); k.keg(-3.9, -2.4, 0.42); return k
GLASSB = lit('#80c8ff', '#4890e0', 0.4)
def valaar(n):
    """Valaar's Berth: the night elves' covered landing, four bowed posts under a steep swept roof on a deck over the water, lanterns at
    its corners, a boat with a blue sail alongside, the draenei's crystal lights on the bank."""
    k = Quel(n, 414, ST); W = P('#584c50', '#7c6c70', 0.6, 0.35, var='#4a4044'); RB = P('#6a4c38', '#8c6a50', 0.62, 0.35, var='#5a3f2e'); k.pool(0.8, 2.6, 8.0, 5.2, SEA, SAND, 0.4); X, Y = -1.0, 2.6; k.box((5.6, 5.0, 0.3), (X, Y, 0.75), paint=RB); [k.box((5.7, 0.12, 0.08), (X, Y - 2.4 + i * 0.6, 1.04), paint=W) for i in range(9)]; [k.cyl(0.3, 0.26, 1.3, (X + a * 2.5, Y + b * 2.2, -0.1), n=7, paint=W) for a in (-1, 0, 1) for b in (-1, 1)]
    for a in (-1, 1):
        for b in (-1, 1): x, y = X + a * 1.9, Y + b * 1.7; k.tube(spline([(x + a * 0.1, y + b * 0.1, 1.0), (x - a * 0.12, y - b * 0.1, 2.2), (x + a * 0.05, y, 3.1), (x + a * 0.55, y + b * 0.5, 3.8)], 3), [0.36, 0.28, 0.28, 0.32], W, n=5); k.box((0.7, 0.7, 0.4), (x + a * 0.7, y + b * 0.65, 3.65), rot=(0, 0, 45), paint=W); k.lathe([(0.12, 2.9), (0.2, 3.0), (0.18, 3.3), (0.05, 3.42)], (x + a * 0.75, y + b * 0.7, 0), 6, STR); k.ball(0.13, (x + a * 0.75, y + b * 0.7, 3.12), paint=VIO, sub=1)
    k.box((4.8, 0.3, 0.3), (X, Y - 1.8, 3.3), paint=W); k.box((4.8, 0.3, 0.3), (X, Y + 1.8, 3.3), paint=W); [k.fin([(X + q * 2.9, Y, 3.55), (X + q * 1.9, Y, 4.05), (X + q * 1.1, Y, 5.0), (X + q * 0.15, Y, 6.3)], [5.0, 4.4, 3.9, 3.6], [0.26] * 4, RB, side=(0, 1, 0)) for q in (-1, 1)]
    for y in (Y - 1.9, Y + 1.9): [k.tube(spline([(X + q * 2.95, y - (0.5 if y < Y else -0.5), 3.6), (X + q * 1.9, y - (0.2 if y < Y else -0.2), 4.2), (X + q * 1.1, y, 5.1), (X + q * 0.1, y, 6.5)], 3), 0.22, W, n=5) for q in (-1, 1)]; k.box((0.9, 0.6, 0.55), (X, y, 6.35), paint=W); k.prism([(X - 1.7, 3.9), (X + 1.7, 3.9), (X, 6.2)], y - 0.08, y + 0.08, W)
    k.box((0.6, 4.4, 0.4), (X, Y, 6.3), paint=W); k.box((1.2, 1.6, 0.9), (X, Y, 6.5), paint=RB, taper=0.75); k.box((0.5, 2.2, 0.35), (X, Y, 7.3), paint=W); k.box((1.8, 3.6, 0.2), (X, Y - 3.8, 0.55), rot=(10, 0, 0), paint=RB)
    m = k.mark(); H = P('#4c3c44', '#6c5860', 0.62, 0.3); N = 8; v = []
    for i in range(N): t = i / (N - 1); xx = -3.0 + 6.0 * t; w = 0.9 * math.sin(math.pi * (0.1 + 0.8 * t)); zt = 0.9 + 0.9 * (2 * t - 1) ** 4; v += [(xx, -w, zt), (xx, -w * 0.7, 0.2), (xx, 0, -0.1), (xx, w * 0.7, 0.2), (xx, w, zt), (xx, w * 0.8, zt - 0.2), (xx, -w * 0.8, zt - 0.2)]
    k.mesh(v, [[i * 7 + a, i * 7 + (a + 1) % 7, i * 7 + 7 + (a + 1) % 7, i * 7 + 7 + a] for i in range(N - 1) for a in range(7)] + [list(range(7))[::-1], list(range((N - 1) * 7, N * 7))], H); k.cyl(0.13, 0.08, 6.2, (0, 0, 0.3), n=7, paint=W); SA = P('#28409c', '#4864c8', 0.65, 0.25); k.fin([(1.35, 0, 1.6), (1.1, 0.12, 3.2), (0.6, 0.08, 5.0), (0.1, 0, 6.4)], [2.5, 2.1, 1.2, 0.1], [0.06] * 4, SA); k.tube([(-0.1, 0, 1.5), (2.8, 0, 1.5)], 0.07, W, n=5); k.tube(spline([(0.5, -0.12, 2.4), (1.2, -0.02, 3.0), (1.5, -0.02, 2.4), (1.9, -0.05, 2.9)], 3), 0.06, P('#182866', '#24388a'), n=4)
    k.tube([(-2.9, 0, 1.8), (-3.5, 0, 2.6), (-3.2, 0, 3.0)], [0.18, 0.14, 0.03], W, n=5); k.at(m, 5.2, 4.4, 0, 24); ctorch(k, -3.0, -4.0); ctorch(k, 1.2, -4.2); [(k.cyl(0.16, 0.13, 2.0, (x, y, 0), n=7, paint=W), k.ball(0.26, (x, y, 2.1), scale=(1, 0.6, 1.2), paint=BRASS, sub=1)) for x, y in ((-5.6, -2.2), (-4.4, -3.0))]; k.boulders([(-6.8, -1.0, 0, 1.2, 1.0), (4.4, -3.4, 0, 0.9, 0.7)], SEAROCK); pinktree(k, 6.4, -2.6, 0.8); return k
def murlochuts_silting(n):
    """The Silting Shore: the murlocs' bright straw parasols on their stilts, strung out along the sand by the water."""
    k = Quel(n, 415, ST); Y_ = Paint('#b89010', top='#f0cc28', dark=0.6, blotch=0.3, var='#a07c0c'); [hutstilts(k, *q, Y_) for q in ((3.0, -0.6, 1.4, -12), (-2.0, 2.6, 0.85, 14), (-3.9, 1.8, 0.72, 30), (0.0, 4.0, 0.8, 0), (-5.6, -0.6, 0.9, 40))]; k.pool(-1.0, -1.6, 3.4, 2.2, SEA, SAND, 1.4); W = P('#5a4630', '#74603f', 0.68, 0.35)
    k.tube([(5.0, 1.8, 0), (5.1, 1.8, 2.0)], 0.08, W, n=5); k.tube([(6.4, -0.6, 0), (6.5, -0.6, 2.0)], 0.08, W, n=5); k.tube([(5.1, 1.8, 1.9), (5.8, 0.6, 1.5), (6.5, -0.6, 1.9)], 0.03, ROPEP, n=4); [k.ball(0.17, (5.35 + i * 0.3, 1.3 - i * 0.5, 1.4), scale=(0.35, 0.6, 1.4), paint=P('#7a9aa0', '#a4c0c0'), sub=1) for i in range(4)]
    for x, y, r, t in ((1.4, -4.2, 0.36, 0), (-3.4, -4.0, 0.28, 1), (-6.4, 1.6, 0.3, 2)): k.lathe([(r, 0.05), (r * 0.8, r * 0.5), (r * 0.2, r * 1.3), (0.01, r * 1.5)], (x, y, 0), 8, P('#d8b498', '#f0d8c0', 0.75), turn=t)
    m = k.mark(); [k.tube([(-1.6 + 0.8 * i, 0, 0.1), (-1.6 + 0.8 * i, 0, 0.9)], 0.05, W, n=4) for i in range(5)]; [k.tube([(-1.6, 0, z), (1.6, 0, z)], 0.025, ROPEP, n=3) for z in (0.3, 0.55, 0.8)]; k.at(m, 2.6, 3.6, 0, -20); k.boulders([(6.8, 3.4, 0, 1.0, 1.0), (-7.0, 3.4, 0, 1.1, 1.2)], SEAROCK); return k
def murlochuts_fairbridge(n):
    """The Fairbridge Strand: two bridges of living root, vines trailing under them, met on a rock in the shallows that still holds a
    marble arch; more of the night elves' columns on the far bank."""
    k = Quel(n, 416, MARB); k.pool(0, 0.6, 8.2, 3.2, SEA, SAND, 0.9); k.rock(2.2, (0, 1.2, 0.2), scale=(1.3, 1.0, 0.6), paint=SEAROCK, sub=2, rough=0.12); RT = Paint('#4a4030', top='#6e7044', dark=0.55, blotch=0.45, var='#3e3a28', smooth=True); IV = Paint('#3c5c28', top='#648840', dark=0.6, blotch=0.4)
    for s in (-1, 1):
        for dy in (0.8, 1.6): k.tube(spline([(s * 1.6, dy, 1.1), (s * 3.8, dy, 2.2), (s * 6.0, dy, 1.6), (s * 8.0, dy + 0.1, 0.2)], 4), [0.28, 0.34, 0.32, 0.4], RT, n=7)
        for i in range(9): t = i / 8; x = s * (1.9 + 5.6 * t); z = 1.25 + 1.0 * math.sin(math.pi * min(1, t * 1.05 + 0.08)) - 0.9 * t ** 2.4; k.box((0.62, 1.5, 0.12), (x, 1.2, z + 0.12), rot=(0, 0, k.r.uniform(-6, 6)), paint=LOGB); k.tube([(x, 0.62, z), (x + 0.06, 0.55, z - k.r.uniform(0.7, 1.3))], [0.14, 0.02], IV, n=5)
    k.boulders([(-7.8, 1.4, 0, 1.4, 1.2), (7.9, 1.6, 0, 1.4, 1.1)], SEAROCK); m = k.mark(); [k.fluted(q * 0.85, 0, 2.7, 0.36) for q in (-1, 1)]; k.arch(-0.4, 0.4, 1.3, 0.9, 0.42, MARB.trim, 0, 3.15, 0.0, legs=False); k.box((2.7, 0.9, 0.2), (0, 0, 3.05), paint=MARB.foot); k.at(m, 0, 1.6, 1.0); lintel(k, 4.8, 4.8, 2.4, 1.8, -8); k.fluted(-4.4, 4.6, 1.5, 0.42, True)
    CRB = P('#a8683c', '#cc8c58'); [(k.ball(0.34, (x, y, 0.28), scale=(1.3, 0.9, 0.6), paint=CRB, sub=1), [k.tube([(x + q * 0.3, y, 0.25), (x + q * 0.6, y - 0.2, 0.35), (x + q * 0.62, y - 0.45, 0.2)], [0.07, 0.1, 0.02], CRB, n=4) for q in (-1, 1)]) for x, y in ((-3.6, -3.6), (0.4, -4.0), (4.0, -3.2))]; return k
def podwreck_menagerie(n):
    """The Menagerie Wreckage: the ship's beast hold burst across the hill, a fan of violet crystal at its head, a curved rib still
    holding a pane, cages and crates thrown about, a gilded hatch."""
    k = Quel(n, 417, ST); crystals(k, 0.4, 4.0, 1.45, 0, n=4); crystals(k, -5.6, -2.6, 0.5, 20, n=2); m = k.mark(); sill(k, 1.9, 0, w=0.26, a0=18, a1=162, paint=STR); patch(k, [(-0.2, 1.5), (0.3, 1.45)], 30, 150, PANE, 0.5, 10); [k.tube([(math.cos(a) * 1.0, -0.25, math.sin(a) * 1.0), (math.cos(a) * 1.75, -0.25, math.sin(a) * 1.75)], 0.08, STR, n=4) for a in (0.9, 1.57, 2.25)]; k.at(m, 3.6, 0.8, -0.35, -14)
    def bcage(x, y, s, turn, tip=0): m = k.mark(); [k.box((1.3, 1.0, 0.14), (0, 0, z), paint=STR) for z in (0, 1.0)]; [k.box((0.08, 0.08, 1.0), (a, b, 0.1), paint=BRASS) for a in (-0.56, -0.28, 0, 0.28, 0.56) for b in (-0.44, 0.44)]; k.group(m, rot=(0, tip, 0)); k.at(m, x, y, 0.5 if tip else 0, turn, s)
    bcage(-3.2, 1.4, 1.1, 20); bcage(-0.8, -0.4, 1.0, -12, 90); bcage(2.2, -2.4, 1.1, 30); bcage(-4.2, -0.6, 0.9, 50, 90)
    k.fin([(1.0, -3.6, 0.1), (1.4, -3.7, 0.7), (1.6, -3.4, 1.3)], [1.3, 1.5, 0.8], [0.14] * 3, BRASS); scrap(k, 5.2, -2.0, 1.1, 60, HG); scrap(k, -2.4, -3.0, 0.9, 120); scrap(k, 5.8, 3.0, 1.3, -20); [strut(k, p, 0.16) for p in ([(-6.0, 2.6, 0), (-5.6, 2.4, 1.6), (-4.4, 2.0, 2.4)], [(-1.6, -2.0, 0.15), (0.4, -2.6, 0.2), (1.6, -2.2, 0.5)])]; k.crystal((0.2, -1.6, 0), (0.6, 0, 1), 0.9, 0.26, CR); [k.crate(x, y, s, t, HG) for x, y, s, t in ((3.8, -3.6, 0.7, 20), (-6.2, 0.6, 0.7, 44))]; return k
def podwreck_cluster(n):
    """The Pod Cluster: an escape pod come down through a giant fir, its rose windows still lit, the snapped trunk smoking over it, a
    crystal hung in the boughs, smaller pods rolled in the grass."""
    k = Quel(n, 418, ST); pod(k, -0.8, 1.8, 2.2, 6.0, -62, tilt=-6, sink=0.25); strut(k, [(-5.0, 2.6, 0), (-5.6, 3.0, 2.6), (-4.0, 3.2, 4.4), (-3.0, 3.0, 4.2)], 0.26); bigfir(k, -5.8, 0.4, 4.6, 0.85, False, True); bigfir(k, 3.6, 3.6, 5.6, 0.9, True, True); [k.flame(3.6 + a, 3.6, 5.6 + b, 0.45) for a, b in ((-0.3, 0.1), (0.25, 0.3))]
    k.tube(spline([(4.4, 0.6, 0), (3.2, 0.2, 0.6), (1.6, -1.6, 0.5), (0.4, -2.6, 0.9), (-0.4, -2.7, 2.0)], 3), [0.7, 0.6, 0.5, 0.4, 0.06], FIR, n=9); [k.tube(spline([(a, b, 0.6), (a + c, b - 0.2, 1.4), (a + c * 1.4, b - 0.1, 2.4)], 3), [0.24, 0.18, 0.02], FIR, n=6) for a, b, c in ((2.6, -0.6, 0.5), (1.4, -1.7, -0.5), (3.6, 0.3, 0.8))]; k.crystal((5.6, 2.4, -0.3), (-0.22, 0.05, 1), 4.6, 0.7, CR); crystals(k, 6.4, -0.8, 0.5, 0, n=3)
    pod(k, -5.0, -3.2, 0.8, 1.7, 40, HG, way=False); pod(k, 5.0, -3.8, 0.8, 1.6, -36, HG, way=False); pod(k, -2.4, -4.2, 0.55, 1.2, -100, way=False); scrap(k, 1.8, 5.6, 1.3, 10); return k
ALL = dict(exodarhull=exodarhull, odesyus=odesyus, bristlelimb_village=bristlelimb_village, stillpine=stillpine, emberglade=emberglade, crashsite=crashsite, ammenfields=ammenfields, owlkinden_nestlewood=owlkinden_nestlewood, elfscouts=elfscouts, geezle=geezle, wrathscale_point=wrathscale_point, tidecave=tidecave, silvermyst=silvermyst, valaar=valaar, murlochuts_silting=murlochuts_silting, murlochuts_fairbridge=murlochuts_fairbridge, podwreck_menagerie=podwreck_menagerie, podwreck_cluster=podwreck_cluster)
if __name__ == '__main__': run(ALL)
