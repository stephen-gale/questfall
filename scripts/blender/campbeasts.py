# The beasts, demons and machines of the zones' small camps that had been standing in another's body with a new coat (Steve 2026-12-28: "a lot are
# missing a lot of detail"), each now with the shape in its own large WoW picture. What each must show is a row in scripts/wow-maps/looks.txt.
#
#   shade          smooth and dark: a pointed hood of a head, two horns of shoulders curving in over it, thick forearms, one long point below the waist
#   collapsingvoid a voidwalker so dark there's only the violet glow in its chest, two white eyes and two horned shoulder plates
#   elementalslave green slabs of rock, a band of fire locked round each forearm between two studded irons
#   airspirit      grey wind in ragged layers, a torn crown over yellow eyes, thick rusty cuffs
#
#   python scripts/blender/campbeasts.py <KayKit Adventurers dir> <out dir> <form>        (MOBS=<models repo>/mobs)
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png.
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rarefar import *
from rarefar import FORMS as _R
_R.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
from rarefar import one as ones
import rarefar as RF
S_ = ((1, 'l'), (-1, 'r')); X_, Y_, Z_ = (1, 0, 0), (0, 1, 0), (0, 0, 1)
HORN, ROCKY, FIRE = 69, 70, 71
def named(): RF.FORM = globals()['FORM']      # (`Rigged.paint` writes under rarefar's own name for the form)
def shell_(m, pts, r0, r1, pid, bone, n=9, k=1.0, g=0.5): cord(m, [V(p) for p in pts], lambda t: r0 + (r1 - r0) * t, pid, bone, n=n, sides=7)


@form
def shade():
    m = Rigged('voidwraith', 'Voidwraith_Rig', 'Shade'); seg = K.seg; tg = m.tg
    B = [((0, -0.1, 1.38), 0.2, 1.6, 0.85, 0.8), ((0, -0.06, 1.2), 0.2, 1.35, 0.85, 1.0), ((0, -0.01, 1.0), 0.15, 1.1, 0.85, 1.2), ((0, 0, 0.84), 0.115, 1.1, 0.95, 1.0), ((0, 0.0, 0.7), 0.15, 1.35, 0.95, 0.8)] + [((0.15 * s, -0.19, 1.29), 0.155, 1.15, 0.7, 0.85) for s, _ in S_] + [((0.2 * s, 0.0, 1.12), 0.12, 0.8, 1.0, 1.3) for s, _ in S_]
    for s, x in S_:
        (a, b_), (c, d), (e, f) = seg(f'upperarm.{x}'), seg(f'lowerarm.{x}'), seg(f'hand.{x}')
        B += [(a, 0.17)] + [(a.lerp(b_, t), 0.1) for t in (0.35, 0.65, 0.95)] + [(c.lerp(d, t), r) for t, r in ((0.12, 0.11), (0.35, 0.15), (0.6, 0.14), (0.85, 0.1))] + [(e.lerp(f, 0.4), 0.1, 1.1, 1.1, 0.8)]
    o, _ = soften('dark', B, 0.02, 0.16, 1, 0.02, bones=['hips', 'spine', 'chest'] + [f'{n}.{x}' for n in ('upperarm', 'lowerarm', 'hand') for x in 'lr']); m.parts.append(o)
    tg((0, 0.0, 0.78), (0, 0.06, -1), 0.8, 0.215, 1, 'hips', sides=9, rings=9, profile=lambda t: (1 - t) ** 0.8, flat=0.8)      # all there is below the waist: one long point
    # the head: a hood drawn up to a point behind, a narrow mask running down to a chin, two slanting eyes
    o, ht = soften('head', [((0, -0.2, 1.66), 0.15, 0.95, 1.1, 1.15), ((0, -0.13, 1.79), 0.12, 0.85, 1.0, 1.1), ((0, -0.29, 1.56), 0.085, 0.75, 0.9, 1.6)], 0.014, 0.2, HEAD, 0.018, bone='head'); m.parts.append(o); tg((0, -0.12, 1.8), (0, 0.35, 1), 0.2, 0.125, HEAD, 'head', sides=8, rings=6)
    for s, x in S_:
        q = K.hit(ht, V((0.062 * s, -3, 1.665)), V((0, 1, 0)))[0] or V((0.06 * s, -0.35, 1.665)); m.ball(q, (0.042, 0.02, 0.014), EYE, 'head', rot(Y_, -0.5 * s), 1, 9, 6); tg(q + V((-0.045 * s, 0.0, 0.012)), (s, 0.15, 0.55), 0.17, 0.03, HEAD, 'head', flat=0.6, rings=5)
        u = V(seg(f'upperarm.{x}')[0])      # the horns of its shoulders: broad at the root, standing tall, their points bent in
        for (dx, dy, L, w) in ((0.02, 0.0, 0.74, 0.2), (0.1, 0.06, 0.36, 0.13)): tg(u + V((dx * s, dy, 0.02)), (0.42 * s, 0.05, 1), L, w, HORN, 'chest', flat=0.62, sides=9, rings=10, bend=V((-s, 0, 0.15)), bendk=0.85, profile=lambda t: (1 - t ** 1.5) * (0.85 + 0.3 * math.sin(3 * t)))
        m.ball(u + V((0.03 * s, 0, 0.03)), (0.21, 0.2, 0.15), HORN, 'chest', rot(Y_, 0.5 * s), 0.5)
        c, d = seg(f'lowerarm.{x}'); tg(c + V((-0.02 * s, 0.06, 0.02)), (-0.5 * s, 0.9, 0.3), 0.24, 0.08, HORN, f'lowerarm.{x}', rings=5)
        e, f = seg(f'hand.{x}'); [tg(f + V((-0.02 * s, 0.075 * j, 0)), (s, 0.28 * j, -0.12), 0.36 - 0.04 * abs(j), 0.044, HORN, f'hand.{x}', bend=V((0, 0, -1)), bendk=0.8, rings=7) for j in (-1, 0, 1)]; tg(e + V((0.03 * s, -0.08, 0)), (0.7 * s, -1, -0.15), 0.27, 0.042, HORN, f'hand.{x}', bend=V((s, 0, -0.5)), bendk=0.8)
    def paint(b):
        sk = C3(b, ((16, 15, 14), (54, 50, 46), (108, 102, 92)), 3.0) * (0.72 + 0.4 * ss(-0.2, 0.9, b.front)); hn = C3(b, ((14, 13, 12), (44, 41, 38), (98, 92, 82)), 4.0)
        return b.layer(sk, ((HEAD, sk * 0.82), (HORN, hn), (EYE, one_(b, 255, 214, 60))))
    named(); m.paint(paint, glow=[EYE], strength=0.9)

@form
def collapsingvoid():
    m = Rigged('voidwraith', 'Voidwraith_Rig', 'Collapsingvoid'); seg = K.seg; tg = m.tg
    B = [((0, -0.08, 1.36), 0.27, 1.35, 0.9, 0.9), ((0, -0.05, 1.12), 0.24, 1.3, 0.95, 1.1), ((0, 0.0, 0.86), 0.19, 1.15, 0.95, 1.1), ((0, 0.0, 0.6), 0.2, 1.2, 1.1, 1.0), ((0, -0.08, 1.56), 0.15, 1.2, 1.0, 0.8)]
    for s, x in S_:
        (a, b_), (c, d), (e, f) = seg(f'upperarm.{x}'), seg(f'lowerarm.{x}'), seg(f'hand.{x}'); B += [(a.lerp(b_, t), 0.17 - 0.05 * t) for t in (0, 0.33, 0.66, 1)] + [(c.lerp(d, t), 0.1 + 0.055 * math.sin(3 * t)) for t in (0.2, 0.45, 0.7, 0.95)] + [(e.lerp(f, 0.4), 0.11)]
    o, bt_ = soften('dark', B, 0.02, 0.14, 1, 0.02, bones=['hips', 'spine', 'chest'] + [f'{n}.{x}' for n in ('upperarm', 'lowerarm', 'hand') for x in 'lr']); m.parts.append(o)
    for k in range(3):      # smoke pouring down and out at its foot, three rings of it
        for a in np.linspace(0, math.tau, 11)[:-1] + 0.3 * k: tg((0.15 * math.sin(a), 0.14 * math.cos(a), 0.66 - 0.17 * k), (0.45 * math.sin(a), 0.45 * math.cos(a), -1), 0.36, 0.115, HAIR, 'hips', flat=0.5, rings=5, bend=V((math.sin(a), math.cos(a), 0.2)), bendk=0.9 + 0.2 * k)
    y = (K.hit(bt_, V((0, -3, 1.24)), V((0, 1, 0)))[0] or V((0, -0.3, 1.24))).y; m.ball((0, y + 0.085, 1.24), (0.19, 0.11, 0.24), HEAD, 'chest', g=0.4, seg=16, rings=11); [m.ball((0.066 * s, y - 0.022, 1.25), (0.028, 0.018, 0.028), EYE, 'chest', g=1) for s in (1, -1)]
    for s, x in S_:
        e, f = seg(f'hand.{x}'); [tg(f + V((-0.02 * s, 0.075 * j, 0)), (s, 0.28 * j, -0.2), 0.32, 0.05, 1, f'hand.{x}', bend=V((0, 0, -1)), bendk=1.1, rings=7) for j in (-1, 0, 1)]; tg(e + V((0.02 * s, -0.09, 0)), (0.5 * s, -1, -0.2), 0.25, 0.046, 1, f'hand.{x}', bend=V((s, 0, -1)), bendk=0.8)
        u = V(seg(f'upperarm.{x}')[0])      # the plates: a kite of cracked violet stone lying on each shoulder, a white rim, two horns up its outer edge
        for y0, y1, k in ((-0.36, -0.24, 0.92), (-0.25, 0.22, 1.0)): edged_(m, [(u.x + s * a * k, u.z + 0.13 + c * k) for a, c in ((-0.14, 0.3), (0.02, 0.2), (0.24, 0.3), (0.44, 0.24), (0.4, 0.02), (0.44, -0.3), (0.2, -0.13), (-0.1, -0.02))][::s], u.y + y0, u.y + y1, 'chest', PLATE, RIM, 0.032, 0.88)
        for dx, L in ((-0.06, 0.34), (0.36, 0.4)): tg(u + V((s * dx, -0.08, 0.32)), (0.25 * s, 0, 1), L, 0.12, PLATE, 'chest', flat=0.45, rings=6, bend=V((s if dx > 0 else -s, 0, 0.3)), bendk=-0.5)
    def paint(b):
        dk = mix(rgb(4, 3, 9) * ones(b), rgb(38, 14, 74), ss(0.1, 1.0, b.up) * 0.35 + 0.3 * ss(0.6, 0.9, b.noise(5.0))); smoke = mix(rgb(5, 4, 10) * ones(b), rgb(48, 30, 84), ss(0.4, 0.9, b.noise(6.0))); smoke = mix(smoke, rgb(214, 204, 255), ss(0.84, 0.9, b.noise(38.0, 1, 9)))
        gl = np.exp(-((b.x / 0.13) ** 2 + ((b.z - 1.24) / 0.17) ** 2)); dk = mix(dk, rgb(96, 20, 190), 0.75 * np.exp(-((b.x / 0.2) ** 2 + ((b.z - 1.24) / 0.26) ** 2)) * ss(0, 0.5, b.front)); cr = ss(0.05, 0.015, np.abs(np.sin(b.x * 13 + 2.5 * np.sin(b.z * 9)) * 0.5)); pl = C3(b, ((44, 38, 62), (92, 84, 122), (140, 134, 172)), 3.0)
        return b.layer(dk, ((HAIR, smoke), (HEAD, mix(rgb(40, 4, 96) * ones(b), rgb(150, 44, 255), gl)), (PLATE, mix(pl, rgb(34, 28, 54), cr * 0.7)), (RIM, C3(b, ((120, 118, 134), (206, 206, 218), (250, 250, 255)), 3.0)), (EYE, one_(b, 255, 250, 255))))
    named(); m.paint(paint, glow=[EYE, HEAD], strength=1.1)

@form
def elementalslave():
    m = Rigged('elemental/rockelemental', 'Rock_Rig', 'Elementalslave'); tg = m.tg; seg = K.seg; ST = 1
    def crag(c, r, bone, sq, n=8, sd=1, pid=ST, tilt=0.0, ax=(0, 1, 0)):      # one great faceted stone, tipped
        q = random.Random(sd); vs, gs, fs = [], [], []; R_ = rot(V(ax), tilt); H_ = (-1, -0.72, -0.25, 0.3, 0.75, 1); W_ = (0.38, 0.74, 0.98, 1.0, 0.72, 0.3)
        for j, (h, w) in enumerate(zip(H_, W_)):
            for k in range(n): a = math.tau * (k + 0.35 * (j % 2)) / n; u = r * w * (0.9 + 0.2 * q.random()); vs.append(V(c) + R_ @ V((math.cos(a) * u * sq[0], math.sin(a) * u * sq[1], (h + 0.12 * (q.random() - 0.5)) * r * sq[2]))); gs.append(0.3 + 0.6 * q.random())
        for j in range(5):
            for k in range(n): a, b_, c_, d = j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k; fs += [(a, b_, c_), (a, c_, d)] if (j + k) % 2 else [(a, b_, d), (b_, c_, d)]
        m.bits.add(vs, fs + [tuple(range(n))[::-1], tuple(range(5 * n, 6 * n))], pid, gs, bone)
    crag((0, 0.02, 1.13), 0.46, 'chest', (1.05, 0.78, 0.72), 10, 2, tilt=0.12); crag((0, 0.04, 0.77), 0.24, 'spine', (1.0, 0.85, 0.5), 8, 3, tilt=-0.16); crag((0.02, 0.03, 0.6), 0.17, 'hips', (1.0, 0.85, 0.42), 7, 4, tilt=0.15); crag((-0.01, 0.03, 0.47), 0.11, 'hips', (1, 0.9, 0.5), 6, 5)
    for i, (x, y, r) in enumerate(((0.3, -0.05, 0.13), (-0.27, 0.05, 0.14), (0.02, -0.2, 0.15), (0.05, 0.26, 0.11), (-0.42, -0.12, 0.07), (0.44, 0.16, 0.07))): crag((x, y, 0.09 + 0.03 * (i % 2)), r, 'hips', (1.15, 1.0, 0.7), 6, 10 + i, pid=ROCKY, tilt=0.3 * (i % 3 - 1))
    crag((0, -0.14, 1.56), 0.115, 'head', (1.15, 1.0, 0.85), 7, 7, pid=HEAD); [m.ball((0.048 * s, -0.25, 1.575), (0.03, 0.02, 0.022), EYE, 'head', rot(Y_, -0.35 * s), 1, 8, 5) for s in (1, -1)]; [tg((0.05 * j, -0.12, 1.63), (0.25 * j, 0.2, 1), 0.17 - 0.04 * abs(j), 0.045, EYE, 'head', rings=5) for j in (-1, 0, 1)]
    for s, x in S_:
        u, u1 = map(V, seg(f'upperarm.{x}')); c, d = map(V, seg(f'lowerarm.{x}')); h, e = map(V, seg(f'hand.{x}'))
        crag(u + V((0.04 * s, 0.02, 0.2)), 0.23, 'chest', (1.15, 0.85, 0.62), 7, 20, tilt=-0.35 * s); crag(u.lerp(u1, 0.75), 0.19, f'upperarm.{x}', (1.25, 0.95, 0.9), 7, 21, tilt=1.35)
        crag(c.lerp(d, 0.2), 0.2, f'lowerarm.{x}', (0.95, 0.95, 0.95), 8, 22, tilt=1.45); crag(h + V((0.06 * s, 0, -0.01)), 0.245, f'hand.{x}', (0.95, 0.9, 1.2), 8, 23, tilt=1.5); crag(e + V((0.14 * s, -0.06, -0.04)), 0.14, f'hand.{x}', (0.9, 1.0, 1.1), 7, 24, tilt=1.2)
        ax = (d - c).normalized(); mid = c.lerp(d, 0.62); la = f'lowerarm.{x}'; ring(m.bits, mid, ax, 0.1, 0.2, 0.11, FIRE, la, sides=14)
        for t in (-0.13, 0.13):
            ring(m.bits, mid + ax * t, ax, 0.12, 0.085, 0.13, METAL, la, sides=14); [m.ball(mid + ax * t + V((0, math.sin(a) * 0.25, math.cos(a) * 0.25)), (0.036, 0.036, 0.036), RIM, la, g=1, seg=6, rings=4) for a in np.linspace(0, math.tau, 9)[:-1]]
        for k, a in enumerate(np.linspace(0, math.tau, 8)[:-1]): q = mid + V((0, math.sin(a) * 0.215, math.cos(a) * 0.215)); m.ball(q, (0.05, 0.018, 0.018), MOUTH, la, g=0, seg=5, rings=3); m.ball(q + ax * 0.03, (0.012, 0.03, 0.03), MOUTH, la, g=0, seg=5, rings=3)      # (runes on the fire)
    def paint(b):
        ly = 0.5 + 0.5 * np.sin(b.z * 34 + b.x * 9 + 5 * b.noise(3.0)); gn = C3(b, ((14, 44, 32), (40, 104, 72), (128, 190, 150)), 3.0); gn = gn * (0.72 + 0.36 * ss(0.12, 0.5, ly)); gn = mix(gn, rgb(196, 228, 204), 0.35 * ss(0.75, 1.0, b.up)); br = C3(b, ((66, 48, 40), (136, 112, 96), (196, 172, 152)), 3.0)
        fi = mix(rgb(232, 84, 10) * ones(b), rgb(255, 196, 60), b.noise(9.0)); return b.layer(gn, ((ROCKY, mix(br, gn, ss(0.2, 0.8, b.up) * 0.7)), (HEAD, gn), (FIRE, fi), (METAL, C3(b, ((44, 44, 50), (112, 112, 120), (190, 190, 198)), 4.0)), (RIM, one_(b, 214, 214, 220)), (MOUTH, one_(b, 70, 14, 4)), (EYE, one_(b, 226, 232, 60))))
    named(); m.paint(paint, glow=[EYE, FIRE], strength=0.9)
@form
def airspirit():
    m = Rigged('elemental/airelemental', 'Air_Rig', 'Airspirit'); tg = m.tg; seg = K.seg
    def gust(c, r0, r1, h, bone, n=20, sd=1, rag=0.5, up=False, sy=0.8, tilt=0.0):      # a torn band of wind: round and smooth at one edge, in long swept tatters at the other
        q = random.Random(sd); c = V(c); R_ = rot(V((0, 1, 0)), tilt); vs, gs, fs = [], [], []; J = [0.35 + 0.65 * q.random() if k % 2 else -0.15 * q.random() for k in range(n)]
        for i, (t, w) in enumerate(((0, 0.86), (0.12, 1.0), (0.55, 1.0), (1, 1.0))):
            for k in range(n):
                a = math.tau * k / n + 0.22 * t; r = (r0 + (r1 - r0) * t) * w; jag = rag * h * J[k] if i == 3 else 0; r += 0.32 * jag; z = h * (0.5 - t) - jag; z = -z if up else z
                vs.append(c + R_ @ V((math.sin(a + (0.35 * jag / h)) * r, -math.cos(a + 0.35 * jag / h) * r * sy, z))); gs.append((0.9, 1.0, 0.45, 0.8 if J[k] > 0 else 0.1)[i])
        for i in range(3):
            for k in range(n): f = (i * n + k, i * n + (k + 1) % n, i * n + n + (k + 1) % n, i * n + n + k); fs.append(f if up else f[::-1])
        cap = tuple(range(n)); fs.append(cap if not up else cap[::-1]); m.bits.add(vs, fs, 1, gs, bone)
    # two funnels of it, one on the other, each of three layers torn and flaring at the top; dark where they pinch
    m.ball((0, 0, 0.92), (0.2, 0.17, 0.16), HAIR, 'spine', g=0.1)
    for i, (z, r0, r1, h, bn, t) in enumerate(((1.06, 0.2, 0.36, 0.24, 'chest', 0.1), (1.19, 0.3, 0.46, 0.22, 'chest', -0.1), (1.32, 0.38, 0.52, 0.16, 'chest', 0.08), (0.12, 0.2, 0.18, 0.2, 'hips', 0.0), (0.3, 0.13, 0.25, 0.24, 'hips', -0.08), (0.5, 0.18, 0.3, 0.24, 'hips', 0.1), (0.68, 0.23, 0.35, 0.22, 'spine', -0.1))): gust((0, 0.01, z), r0, r1, h, bn, 22, i + 1, 0.6, True, tilt=t)
    for s, x in S_:      # the shoulders' tatters, flung out to the sides
        for j in range(4): tg((0.36 * s, 0.1 - 0.07 * j, 1.36 - 0.05 * j), (s, 0.3 - 0.2 * j, 0.28 - 0.18 * j), 0.36 - 0.03 * j, 0.1, 1, 'chest', flat=0.3, rings=6, bend=V((0, 0, 1)), bendk=0.3)
        u, u1 = map(V, seg(f'upperarm.{x}')); c, d = map(V, seg(f'lowerarm.{x}')); h, e = map(V, seg(f'hand.{x}')); la = f'lowerarm.{x}'
        cord(m, [u, u.lerp(u1, 0.6), c.lerp(d, 0.2)], lambda t: 0.1 - 0.02 * t, HAIR, f'upperarm.{x}', n=6, sides=7); ax = (d - c).normalized()
        for t, r, w, pid in ((0.16, 0.2, 0.07, RIM), (0.4, 0.225, 0.15, LEATHER), (0.62, 0.23, 0.05, RIM), (0.82, 0.215, 0.15, LEATHER), (1.02, 0.2, 0.06, RIM)): ring(m.bits, c.lerp(d, t), ax, r - 0.1, w * 1.25, 0.1, pid, la, sides=11)
        m.ball(h.lerp(e, 0.4), (0.14, 0.13, 0.12), LEATHER, f'hand.{x}'); [tg(e + V((-0.02 * s, 0.08 * j, 0)), (s, 0.3 * j, -0.3), 0.24, 0.055, LEATHER, f'hand.{x}', bend=V((0, 0, -1)), bendk=1.0) for j in (-1, 0, 1)]; tg(h + V((0.05 * s, -0.1, 0)), (0.6 * s, -1, -0.2), 0.2, 0.05, LEATHER, f'hand.{x}', bend=V((s, 0, -1)), bendk=0.8)
    m.ball((0, -0.06, 1.56), (0.125, 0.12, 0.15), HEAD, 'head', g=0.3); gust((0, -0.05, 1.67), 0.135, 0.21, 0.13, 'head', 14, 31, 0.8, True, 0.95, 0.06); tg((-0.1, -0.02, 1.72), (-0.8, 0.1, 0.9), 0.32, 0.08, 1, 'head', flat=0.4, rings=6); tg((0.1, -0.02, 1.72), (0.9, 0.1, 0.8), 0.28, 0.08, 1, 'head', flat=0.4, rings=6)
    [m.ball((0.05 * s, -0.175, 1.585), (0.032, 0.014, 0.016), EYE, 'head', rot(Y_, -0.45 * s), 1, 8, 5) for s in (1, -1)]
    def paint(b):
        an = np.arctan2(b.x, -b.y); st = 0.5 + 0.5 * np.sin(b.z * 46 + an * 5 + 4 * b.noise(4.0)); wd = C3(b, ((30, 30, 33), (84, 84, 90), (170, 172, 178)), 3.0) * (0.66 + 0.42 * st); wd = mix(rgb(24, 24, 28) * ones(b), wd, ss(0.0, 0.35, b.g))
        return b.layer(wd, ((HEAD, one_(b, 16, 16, 20)), (HAIR, wd * 0.6), (LEATHER, C3(b, ((30, 22, 18), (78, 58, 46), (134, 106, 84)), 4.0)), (RIM, C3(b, ((54, 18, 14), (112, 44, 34), (166, 84, 66)), 4.0)), (EYE, one_(b, 255, 224, 40))))
    named(); m.paint(paint, glow=[EYE], strength=0.7)


if __name__ == '__main__':
    for f in (sys.argv[-1].split(',') if sys.argv[-1] != 'all' else list(FORMS)): globals().__setitem__('FORM', f); FORMS[f]()
