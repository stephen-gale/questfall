# Ahn'Qiraj's insects and what they serve, on rigs of their own (outfliers.py's `Own`, outdens.py's clips), one painted atlas each:
#
#   sandreaver    a long low burrower armoured in saw-edged plates, six legs of fat thigh and long black scythe, two thick arms either side
#                 of a black bundle of mandibles. Coats: kurinnaxx (violet stripes), fankriss (red stripes).
#   hornbeetle    a great domed shell on six scythes, two long blades sweeping out from under its rim, a long horned snout held low.
#                 Coats: buru (blue veined with red), vem (dark red), kri (orange), yauj (blue).
#   greatwasp     a wasp as big as a gryphon: two scythes raised over its head, two more folded under, broad veined wings, a long belly
#                 hanging to its sting. Coats: ayamiss (gold, violet and red), huhuran (green).
#   ouro          the great sand worm's fore end, a tower of overlapping rings out of broken ground, a red jawed head among feelers.
#   cthun         the eye: a globe as big as a house, a burning slit in it, in a ring of bone spikes with small eyes on stalks around.
#   eyetentacle   one of those stalks alone.   clawtentacle   a bent arm of flesh ending in a hooked blade. (Coat: flesh, sand-brown.)
#
#   python scripts/blender/qirajihive.py x <out dir> <form>
# writes <out>/<form>.glb, <form>.blend, <form>_texture.png and a <form>-<coat>_texture.png for each other coat. (Briefs: models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outdens import *
from outdens import Own, curve, line, rt, flyer, crawler, coat, S, TAU, SIDES, X_, Y_, Z_, rad, rot, one, merge, sm, FORMS as _F, COATS
_F.clear(); FORMS = _F; OUT = F.OUT = os.path.abspath(sys.argv[-2])
def form(f): FORMS[f.__name__] = f; return f
def stripes(p, cells=2.4, k=0.52, seed=4, sc=(1, 1, 1)):       # torn dark flames across a shell
    q = p.noise(cells, 2, seed); return ss(k, k + 0.05, 0.5 + 0.5 * np.sin(p.y * 13 + (q - 0.5) * 14 + p.ax * 6) * 0.9 * (0.6 + 0.8 * q))
def scythe(o, x, bones, hip, knee, foot, r, bow=0.25, frill=3, flat=0.62, up=0.2):
    """A leg: a fat thigh, saw-toothed below, and a long curved blade from the knee to the ground."""
    a, b, c = V(hip), V(knee), V(foot); s = 1 if x == 'l' else -1; m = a.lerp(b, 0.55) + V((0, 0, up * 0.35)); o.path(curve([a, m, b], 8), [r * q for q in (0.6, 0.85, 1.05, 1.15, 1.12, 1.0, 0.82, 0.55)], LEG, bones[0], sides=10, flat=0.85)
    for k in range(frill): p = a.lerp(b, 0.4 + 0.2 * k); o.tg(p - V((0, 0, r * 0.75)), (0.25 * s, 0, -1), r * 0.85, r * 0.3, LEG, bones[0], rings=4, flat=0.5)
    out = V((b.x - a.x, b.y - a.y, 0)).normalized(); P = curve([b - (c - b).normalized() * r * 0.2, b.lerp(c, 0.3) + out * bow + V((0, 0, up)), b.lerp(c, 0.68) + out * bow * 0.7 + V((0, 0, up * 0.4)), c], 11); o.path(P, [r * q for q in (0.62, 0.8, 0.86, 0.84, 0.78, 0.7, 0.6, 0.47, 0.33, 0.18, 0.02)], SHELL, bones[1], sides=8, flat=flat)
def legs(o, L, r, **k):
    for s, x in SIDES:
        for n, (h, kn, f) in L.items(): m = lambda q: (q[0] * s, q[1], q[2]); scythe(o, x, (f'leg{n}.{x}', f'toe{n}.{x}'), m(h), m(kn), m(f), r, **k)
def legbones(L, par='hips'): return [(f'leg{n}.*', h, k, par) for n, (h, k, f) in L.items()] + [(f'toe{n}.*', k, f, f'leg{n}.*') for n, (h, k, f) in L.items()]
def save_coats(o, name, base, painter, **k): o.paint(lambda p, C=base: painter(p, C), **k)


@form
def sandreaver():
    L = {'a': ((0.3, -0.5, 0.75), (0.95, -0.85, 1.0), (1.55, -1.25, 0.0)), 'b': ((0.36, 0.0, 0.78), (1.1, 0.05, 1.08), (1.95, 0.1, 0.0)), 'c': ((0.32, 0.55, 0.75), (1.0, 0.95, 1.05), (1.7, 1.55, 0.0))}
    T = [(0, 0.95, 0.72), (0, 1.45, 0.66), (0, 1.9, 0.6), (0, 2.45, 0.62)]
    B = [('hips', (0, 0.3, 0.75), (0, -0.4, 0.8), 'root'), ('head', (0, -0.72, 0.82), (0, -1.25, 0.72), 'hips')] + legbones(L) + [('arm.*', (0.2, -0.95, 0.7), (0.42, -1.35, 0.45), 'head')] + [(f'tail_{i}', T[i], T[i + 1], 'hips' if i == 0 else f'tail_{i - 1}') for i in range(3)]
    def flesh(bl, tb):
        bl((0, -0.42, 0.85), 0.42, 1.08, 1.1, 0.8); bl((0, 0.05, 0.85), 0.44, 1.1, 1.1, 0.8); bl((0, 0.5, 0.8), 0.41, 1.08, 1.1, 0.8); bl((0, 0.95, 0.74), 0.35, 1.08, 1.1, 0.8); tb(T[0], T[3], 0.3, 0.07, 9); bl((0, -0.95, 0.88), 0.34, 1.05, 0.95, 0.85); bl((0, -1.12, 0.78), 0.26, 1.1, 0.8, 0.85)
    o = Own('sandreaver', B, flesh, soft=['hips', 'head', 'tail_0', 'tail_1', 'tail_2'], voxel=0.024, ratio=0.12, ao=0.3); tg = o.tg; legs(o, L, 0.2)
    for i in range(11):        # the back's plates, a saw edge at each side
        y = -0.62 + 0.27 * i; w = float(np.interp(y, [-0.7, 0.1, 0.9, 1.9, 2.4], [0.4, 0.46, 0.38, 0.2, 0.08])); loc = K.hit(o.bt, V((0, y, 3)), V((0, 0, -1)))[0]; bn = 'hips' if y < 0.95 else f'tail_{min(2, int((y - 0.95) / 0.5))}'
        if not loc: continue
        for s in (1, -1): tg((w * 0.72 * s, y - 0.05, loc.z - w * 0.38), (0.75 * s, 0.75, 0.28), 0.3 * (0.35 + w), 0.2 * (0.35 + w), HEAD, bn, flat=0.4, rings=5)
        tg((0, y - 0.1, loc.z - 0.05), (0, 1, 0.3), 0.42 * (0.4 + w), 0.6 * w, HEAD, bn, flat=0.3, rings=6, sides=8, profile=lambda t: 1 - t ** 1.6)
    for k in range(5): u = (k - 2) / 2; o.path(curve([(0.11 * u, -1.22, 0.86 - 0.05 * abs(u)), (0.15 * u, -1.42, 0.7), (0.12 * u, -1.46, 0.45), (0.05 * u, -1.36, 0.24)], 8), [0.07, 0.085, 0.09, 0.085, 0.075, 0.06, 0.04, 0.01], MOUTH, 'head', sides=7)
    for s, x in SIDES:
        o.ball((0.2 * s, -1.2, 0.97), (0.075, 0.06, 0.075), EYE, 'head', g=1); o.path(curve([(0.24 * s, -1.0, 0.72), (0.45 * s, -1.25, 0.68), (0.44 * s, -1.5, 0.42), (0.36 * s, -1.6, 0.22)], 9), [0.13, 0.16, 0.17, 0.165, 0.15, 0.14, 0.13, 0.1, 0.05], LEG, f'arm.{x}', sides=9); tg((0.37 * s, -1.58, 0.28), (-0.05 * s, -0.35, -1), 0.36, 0.08, SHELL, f'arm.{x}', bend=V((0, 0.4, 0)), bendk=0.5); tg((0.45 * s, -1.42, 0.42), (0.7 * s, -0.2, -0.6), 0.2, 0.05, LEG, f'arm.{x}')
        [tg((0.05 * s, 2.4, 0.62), (0.45 * s, 1, 0.1), 0.5, 0.07, SHELL, 'tail_2', bend=V((-0.4 * s, 0, 0.2)), bendk=0.8)]
    COATS['sandreaver'] = {'fankriss': coat(hide=((150, 50, 14), (236, 172, 60), (255, 232, 140)), mark=(190, 20, 10), thigh=((130, 80, 14), (218, 178, 66), (252, 234, 146)), blade=((50, 10, 8), (110, 26, 18), (190, 84, 60)), eye=(120, 20, 10), maw=(36, 14, 10))}
    base = coat(hide=((120, 34, 6), (214, 104, 20), (246, 174, 66)), mark=(44, 26, 62), thigh=((130, 48, 8), (206, 116, 28), (246, 188, 88)), blade=((16, 12, 22), (48, 40, 62), (120, 110, 140)), eye=(40, 10, 16), maw=(26, 22, 30))
    def paint(p, C):
        st = np.clip(stripes(p, 2.6, 0.5) * ss(0.0, 0.5, p.up + 0.25), 0, 1); hd = p.hide(*C['hide'], 3.0) * p.occ; sh = mix(hd, C['mark'], st * 0.95); sh = mix(sh, C['hide'][0], ss(-0.2, -0.7, p.up) * 0.6); pl = mix(mix(C['hide'][1], C['hide'][2], ss(0.4, 1, p.g)) * (0.6 + 0.4 * p.occ), C['mark'], st * 0.95)
        lg = p.hide(*C['thigh'], 4.0) * p.occ; lg = mix(lg, C['hide'][0], ss(0.85, 1.0, p.g) * 0.6); return p.layer(sh, ((HEAD, pl), (LEG, lg), (SHELL, p.horn(*C['blade'])), (MOUTH, mix(C['maw'], rgb(120, 110, 120), ss(0.8, 1, np.sin(p.x * 160)) * 0.25) * one(p)), (EYE, C['eye'] * one(p))))
    save_coats(o, 'sandreaver', base, paint, glow=[]); crawler(o, [('lega', 1, 0), ('legb', 0.9, 0.35), ('legc', 0.9, 0.7), ('arm', 1.1, 0.1)], ['tail_0', 'tail_1', 'tail_2'], idle=4, swing=17, bob=0.04, fall=0.36, lie=0, roll=8, spread=26, rear=13, lunge=0.5)


@form
def hornbeetle():
    L = {'a': ((0.35, -0.45, 0.85), (1.0, -0.85, 1.05), (1.45, -1.35, 0.0)), 'b': ((0.45, 0.1, 0.9), (1.2, 0.1, 1.15), (1.85, 0.05, 0.0)), 'c': ((0.4, 0.55, 0.85), (1.05, 0.95, 1.1), (1.5, 1.5, 0.0))}
    B = [('hips', (0, 0.3, 1.0), (0, -0.4, 1.0), 'root'), ('head', (0, -0.6, 1.0), (0, -1.3, 0.75), 'hips'), ('jaw', (0, -0.75, 0.82), (0, -1.2, 0.6), 'head'), ('horn.*', (0.45, -0.45, 1.2), (1.7, -0.75, 1.6), 'hips')] + legbones(L)
    def flesh(bl, tb): bl((0, 0.1, 0.95), 0.5, 1.05, 1.25, 0.75); bl((0, 0.65, 0.85), 0.38, 1.0, 1.1, 0.9); bl((0, -0.62, 1.05), 0.34, 1.1, 1.0, 0.85); bl((0, -0.88, 0.95), 0.24, 1.0, 1.1, 0.9); tb((0, -0.9, 0.95), (0, -1.45, 0.66), 0.17, 0.085, 6)
    o = Own('hornbeetle', B, flesh, soft=['hips', 'head'], voxel=0.026, ratio=0.12, ao=0.35); tg = o.tg; legs(o, L, 0.23, frill=4, bow=0.3)
    # the dome: a high ribbed shell, narrower and lapped at the front, open at the sides
    n, m = 20, 11; C0 = V((0, 0.22, 1.12))
    for part, (sx, sy, sz, y0, lift) in enumerate(((0.98, 1.05, 1.42, 0.0, 0.0), (0.82, 0.62, 0.86, -0.52, -0.02))):
        vs, gs, fs = [], [], []
        for q in (1.0, 0.94):
            for i in range(m):
                e = math.pi / 2 * 0.965 * i / (m - 1); r = math.cos(e) ** 0.72
                for k in range(n): a = TAU * k / n; rib = 1 + 0.022 * math.cos(a * 10) * r; vs.append(C0 + V((math.sin(a) * r * sx * rib, y0 - math.cos(a) * r * sy * rib + 0.12 * math.sin(e), lift + math.sin(e) * sz)) * q); gs.append(i / (m - 1))
        id_ = lambda i, k, l: l * n * m + i * n + k % n
        for i in range(m - 1):
            for k in range(n): fs += [(id_(i, k, 0), id_(i, k + 1, 0), id_(i + 1, k + 1, 0), id_(i + 1, k, 0)), (id_(i, k, 1), id_(i + 1, k, 1), id_(i + 1, k + 1, 1), id_(i, k + 1, 1))]
        fs += [tuple(id_(m - 1, k, 0) for k in range(n)), tuple(id_(m - 1, k, 1) for k in range(n))[::-1]]
        for k in range(n): fs.append((id_(0, k, 0), id_(0, k, 1), id_(0, k + 1, 1), id_(0, k + 1, 0)))
        o.bits.add(vs, fs, WING if part == 0 else WING2, gs, 'hips')
    for s, x in SIDES:
        o.path(curve([(0.35 * s, -0.55, 1.12), (1.0 * s, -0.95, 1.14), (1.75 * s, -1.0, 1.4), (2.35 * s, -0.75, 2.1)], 13), [0.16, 0.2, 0.225, 0.235, 0.235, 0.23, 0.215, 0.195, 0.17, 0.135, 0.095, 0.05, 0.004], SHELL, f'horn.{x}', sides=8, flat=0.32, n0=Y_)
        o.eyes(0.2, -0.95, 1.05, (0.06, 0.05, 0.05)) if s > 0 else None
        for k in range(3): tg((0.17 * s, -0.95 - 0.12 * k, 0.82 - 0.03 * k), (0.4 * s, -0.4, -1), 0.24 - 0.03 * k, 0.05, LEG, 'jaw', rings=5)
        tg((0.12 * s, -1.38, 0.72), (0.6 * s, -1, 0.05), 0.42, 0.075, HEAD, 'head', flat=0.4, bend=V((0.2 * s, 0, 0.4)), bendk=0.5)
    o.path(curve([(0, -1.0, 1.02), (0, -1.45, 0.78), (0, -1.85, 0.72), (0, -2.15, 0.9)], 10), [0.15, 0.15, 0.14, 0.13, 0.115, 0.1, 0.085, 0.065, 0.04, 0.005], HEAD, 'head', sides=9); tg((0, -0.95, 0.75), (0, -1, -0.5), 0.55, 0.11, MOUTH, 'jaw', flat=0.6)
    COATS['hornbeetle'] = {'vem': coat(shell=((70, 10, 20), (166, 40, 34), (226, 98, 66)), mark=(38, 14, 40), body=((50, 8, 22), (130, 26, 38), (190, 72, 66)), blade=((36, 12, 24), (98, 40, 50), (190, 130, 120)), eye=(250, 90, 60)), 'kri': coat(shell=((130, 44, 8), (226, 122, 28), (255, 190, 90)), mark=(36, 18, 46), body=((110, 34, 10), (208, 104, 28), (250, 176, 84)), blade=((40, 18, 18), (104, 58, 40), (206, 160, 110)), eye=(250, 220, 90)), 'yauj': coat(shell=((14, 40, 110), (44, 116, 206), (110, 196, 250)), mark=(24, 18, 56), body=((10, 44, 100), (32, 106, 176), (90, 186, 226)), blade=((22, 16, 40), (74, 60, 104), (170, 156, 196)), eye=(240, 90, 120))}
    for C in COATS['hornbeetle'].values(): C['veins'] = 0
    base = coat(shell=((24, 22, 66), (72, 66, 142), (134, 128, 200)), mark=(230, 46, 22), body=((22, 20, 60), (62, 58, 130), (120, 116, 190)), blade=((110, 14, 8), (222, 54, 24), (255, 140, 90)), eye=(255, 60, 40)); base['veins'] = 1
    def paint(p, C):
        vn = ss(0.06, 0.02, np.abs(p.noise(1.7, 2, 4) - 0.5)) * ss(0.95, 1.4, p.z); fl = ss(0.5, 0.56, p.noise(2.3, 2, 9)) * ss(0.35, 0.95, p.g) * ss(0.5, 0.62, 0.5 + 0.5 * np.sin(p.x * 9 + p.noise(2, 2, 3) * 9)); mk = np.clip((vn if C['veins'] else fl) * 0.95, 0, 1)
        shl = mix(mix(C['shell'][0], C['shell'][1], ss(0.0, 0.45, p.g)), C['shell'][2], ss(0.4, 0.95, p.g) * 0.5) * (0.82 + 0.25 * p.noise(3.0)) * (0.5 + 0.5 * p.occ); shl = shl * (0.86 + 0.14 * np.cos(np.arctan2(p.x, -(p.y - 0.22)) * 10)); shl = mix(shl, C['mark'], mk); fr = mix(C['shell'][1], C['mark'], ss(0.55, 0.62, 0.5 + 0.5 * np.sin(p.z * 26 + p.noise(4, 2, 2) * 8)) * (0.35 if C['veins'] else 0.85)) * (0.55 + 0.45 * p.occ)
        bd = p.hide(*C['body'], 4.0) * p.occ; return p.layer(bd, ((WING, shl), (WING2, fr), (LEG, bd), (HEAD, bd if not C['veins'] else mix(bd, C['mark'] * p.occ, ss(-1.3, -1.8, p.y))), (SHELL, p.horn(*C['blade'])), (MOUTH, C['body'][0] * one(p)), (EYE, C['eye'] * one(p))))
    save_coats(o, 'hornbeetle', base, paint); crawler(o, [('lega', 1, 0), ('legb', 0.9, 0.35), ('legc', 0.9, 0.7), ('horn', 0.18, 0.2)], jaw='jaw', idle=3, swing=15, bob=0.05, fall=0.5, lie=0, roll=10, spread=26, rear=12, lunge=0.5)


@form
def greatwasp():
    T = [(0, 0.2, 1.85), (0, 0.5, 1.5), (0, 0.52, 1.1), (0, 0.32, 0.7)]
    B = [('hips', (0, 0.1, 2.0), (0, -0.4, 2.1), 'root'), ('head', (0, -0.48, 2.2), (0, -0.95, 2.15), 'hips'), ('wing.*', (0.2, 0.05, 2.25), (1.1, 0.2, 2.5), 'hips'), ('tip.*', (1.1, 0.2, 2.5), (2.1, 0.35, 2.75), 'wing.*'), ('arm.*', (0.25, -0.4, 2.15), (0.7, -0.6, 2.45), 'hips'), ('fore.*', (0.7, -0.6, 2.45), (0.75, -1.2, 2.9), 'arm.*'), ('leg.*', (0.28, -0.1, 1.9), (0.75, -0.35, 1.75), 'hips'), ('toe.*', (0.75, -0.35, 1.75), (0.85, -0.75, 1.0), 'leg.*')] + [(f'tail_{i}', T[i], T[i + 1], 'hips' if i == 0 else f'tail_{i - 1}') for i in range(3)]
    def flesh(bl, tb): bl((0, -0.12, 2.08), 0.34, 1.05, 1.2, 0.95); bl((0, 0.18, 1.98), 0.25); tb(T[0], T[1], 0.16, 0.27, 5); tb(T[1], T[2], 0.28, 0.25, 5); tb(T[2], T[3], 0.24, 0.07, 6); bl((0, -0.6, 2.2), 0.24, 1.2, 0.95, 0.9); bl((0, -0.78, 2.1), 0.15, 1.1, 1, 0.9)
    o = Own('greatwasp', B, flesh, soft=['hips', 'head', 'tail_0', 'tail_1', 'tail_2'], voxel=0.022, ratio=0.13, ao=0.3); tg = o.tg; tg((0, 0.33, 0.72), (0, -0.25, -1), 0.45, 0.08, SHELL, 'tail_2', bend=V((0, -1, 0)), bendk=0.4)
    for i in range(6): t = i / 5; c = V(T[0]).lerp(V(T[1]), t * 2) if t < 0.5 else V(T[1]).lerp(V(T[3]), t * 2 - 1); [tg(c + V((0.17 * s, 0.13, 0.05)), (0.75 * s, 0.6, -0.55), 0.34 - 0.03 * i, 0.17, HEAD, f'tail_{min(2, i // 2)}', flat=0.35, rings=5) for s in (1, -1)]
    for k in range(4): tg((0, -0.45 + 0.2 * k, 2.36 - 0.03 * k), (0, 0.75, 0.75), 0.3, 0.13, HEAD, 'hips', flat=0.5, rings=5)
    for s, x in SIDES:
        o.ball((0.2 * s, -0.7, 2.26), (0.1, 0.12, 0.1), EYE, 'head', rot(Y_, 0.5 * s), 1); tg((0.08 * s, -0.75, 2.38), (0.35 * s, -0.5, 1), 0.5, 0.025, SHELL, 'head', rings=8, bend=V((0.6 * s, -0.6, 0)), bendk=0.9); [tg((0.08 * s * (1 + k), -0.88 + 0.05 * k, 2.02), (0.15 * s, -0.5, -1), 0.26, 0.055, LEG, 'head', bend=V((-0.6 * s, 0, 0)), bendk=0.7) for k in (0, 1)]
        for a, h, kn, m1, ft, r in (('arm', (0.24, -0.36, 2.15), (0.72, -0.62, 2.5), (0.85, -0.95, 3.05), (0.5, -1.55, 3.0), 0.15), ('leg', (0.28, -0.05, 1.92), (0.8, -0.35, 1.8), (1.02, -0.72, 1.6), (0.72, -1.0, 0.85), 0.17)):
            q = lambda v: V((v[0] * s, v[1], v[2])); lo = 'fore' if a == 'arm' else 'toe'; o.path(curve([q(h), q(h).lerp(q(kn), 0.55) + V((0, 0, 0.05)), q(kn)], 7), [r * f for f in (0.55, 0.85, 1.1, 1.2, 1.15, 0.95, 0.6)], LEG, f'{a}.{x}', sides=9)
            for k in range(3): p = q(h).lerp(q(kn), 0.45 + 0.22 * k); tg(p - V((0, 0, r * 0.7)), (0.5 * s, 0, -1), r * 1.1, r * 0.36, LEG, f'{a}.{x}', rings=4, flat=0.5)
            o.path(curve([q(kn), q(m1), q(ft)], 11), [r * f for f in (0.6, 0.72, 0.76, 0.74, 0.68, 0.6, 0.5, 0.38, 0.26, 0.13, 0.01)], SHELL, f'{lo}.{x}', sides=8, flat=0.6)
        o.path(curve([(0.25 * s, 0.1, 1.85), (0.6 * s, 0.35, 1.7), (0.55 * s, 0.35, 1.15), (0.4 * s, 0.15, 0.85)], 9), [0.07, 0.085, 0.08, 0.06, 0.055, 0.045, 0.035, 0.02, 0.003], LEG, f'leg.{x}', sides=6)
        ld = line((0.2 * s, 0.02, 2.3), (0.9 * s, -0.1, 2.72), (1.7 * s, 0.02, 3.05), (2.25 * s, 0.3, 3.05)); tr = line((0.22 * s, 0.2, 2.12), (0.8 * s, 0.6, 2.12), (1.55 * s, 0.75, 2.3), (2.25 * s, 0.32, 3.0)); o.sheet(ld, tr, 12, 6, WING, [f'wing.{x}', f'tip.{x}'], th=0.012, camber=0.05, name=f'wing{x}')
        ld = line((0.2 * s, 0.2, 2.18), (0.7 * s, 0.45, 2.1), (1.25 * s, 0.75, 2.05)); tr = line((0.18 * s, 0.32, 2.05), (0.55 * s, 0.8, 1.8), (1.24 * s, 0.78, 2.02)); o.sheet(ld, tr, 7, 5, WING, [f'wing.{x}'], th=0.01, name=f'hind{x}')
    COATS['greatwasp'] = {'huhuran': coat(body=((60, 84, 10), (150, 176, 36), (220, 232, 110)), belly=((50, 40, 8), (120, 100, 26), (190, 170, 70)), mark=(70, 96, 14), blade=((150, 50, 20), (226, 104, 50), (255, 190, 120)), wing=((190, 206, 50), (110, 170, 40)), spot=(214, 30, 80), eye=(255, 90, 120))}
    base = coat(body=((140, 60, 10), (226, 150, 34), (255, 222, 110)), belly=((22, 14, 44), (64, 48, 100), (130, 112, 166)), mark=(196, 60, 16), blade=((130, 90, 10), (222, 190, 60), (255, 246, 160)), wing=((196, 24, 8), (255, 128, 50)), spot=(255, 214, 120), eye=(255, 214, 120))
    def paint(p, C):
        bd = p.hide(*C['body'], 4.0) * p.occ; bd = mix(bd, C['mark'] * p.occ, stripes(p, 3.0, 0.62) * 0.8); be = p.hide(*C['belly'], 4.0) * p.occ; be = mix(be, C['belly'][0], ss(0.7, 0.9, np.sin(p.z * 26)) * 0.6); body = mix(bd, be, ss(1.85, 1.7, p.z)); hd = mix(C['body'][1], C['body'][2], ss(0.4, 1, p.g)) * (0.6 + 0.4 * p.occ)
        lg = mix(p.hide(*C['body'], 4.0) * p.occ, C['mark'] * p.occ, ss(0.4, 0.0, p.g) * 0.6); ve = ss(0.05, 0.015, np.abs(p.noise(2.6, 1, 5) - 0.5)); w = mix(C['wing'][0], C['wing'][1], ss(0.0, 0.7, p.g)) * one(p); w = mix(w, C['wing'][0] * 0.6, ve * 0.6); cel = ss(0.6, 0.66, p.noise(3.4, 1, 12)); w = mix(w, C['spot'], cel * (0.85 if C['wing'][0][1] > C['wing'][0][0] else 0.3))
        return p.layer(body, ((HEAD, hd), (LEG, lg), (SHELL, p.horn(*C['blade'])), (WING, w * (0.75 + 0.25 * p.occ)), (EYE, C['eye'] * one(p))))
    save_coats(o, 'greatwasp', base, paint)
    flyer(o, [('wing', 1, 0), ('tip', 0.5, 0.12)], ['tail_0', 'tail_1', 'tail_2'], tamp=5, idle_flap=20, run_flap=26, idle_beats=8, run_beats=4, fall=1.3, lunge=0.5, bob=0.08, tail_ax=X_, wing_fall=40)


def rooted(o, chain, arms=(), jaw=None, amp=5, strike=26, sink=0.0, frames=(48, 24, 26, 12, 30)):
    """What stands in the ground: `chain` sways from the root up; the bite draws back and strikes; it dies by bowing over and sinking."""
    wave = lambda a, t, k=1, pitch=0.0: {b: ([(Y_, rad(a * S(t, k, -0.12 * i))), (X_, rad(pitch + 0.5 * a * S(t, k, 0.25 - 0.12 * i)))], None) for i, b in enumerate(chain)}; ar = lambda a, t, k=1: {f'{b}.{x}': ([(X_, rad(a * sh * S(t, k, ph + 0.25 * s))), (Y_, rad(s * a * 0.6 * sh * S(t, k, ph)))], None) for b, sh, ph in arms for s, x in SIDES}; J = lambda a: {jaw: ([(X_, rad(a))], None)} if jaw else {}
    def bite(t): w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge(wave(2, t, 1, (-strike * 0.6 * w + strike * h)), ar(14, t, 2), J(36 * sm(t / 0.4) * (1 - sm((t - 0.5) / 0.06)) + 4))
    def death(t): k = sm(t / 0.8) ** 1.3; return merge(wave(4 * (1 - k), t, 2, 34 * k), ar(10 * (1 - k), t, 2), J(26 * k), {'hips': ([(Y_, rad(8 * k))], (0, 0, -sink * k))})
    o.clips(lambda t: merge(wave(amp, t), ar(9, t), J(6 + 5 * S(t))), lambda t: merge(wave(amp * 1.4, t), ar(16, t), J(10)), bite, lambda t: merge(wave(4, t, 1, -14 * math.sin(math.pi * sm(t))), ar(16, t), J(16 * math.sin(math.pi * sm(t)))), death, frames)


@form
def ouro():
    Z = [0.0, 0.9, 1.7, 2.45, 3.1]; B = [('hips', (0, 0.1, 0.0), (0, 0.1, 0.8), 'root')] + [(f'seg_{i}', (0, 0.1 - 0.05 * i, Z[i + 1]), (0, 0.05 - 0.05 * i, Z[i + 2]), 'hips' if i == 0 else f'seg_{i - 1}') for i in range(3)] + [('head', (0, -0.05, 3.1), (0, -0.9, 3.3), 'seg_2'), ('jaw', (0, -0.25, 3.0), (0, -0.95, 2.8), 'head'), ('arm.*', (0.35, -0.3, 2.5), (0.9, -0.9, 2.7), 'seg_2'), ('low.*', (0.5, -0.3, 1.5), (1.1, -0.8, 1.7), 'seg_0')]
    def flesh(bl, tb): tb((0, 0.08, 0.55), (0, 0.04, 1.7), 0.5, 0.38, 8); tb((0, 0.04, 1.7), (0, -0.02, 3.0), 0.38, 0.26, 8); bl((0, -0.12, 3.25), 0.38, 1.1, 1.2, 0.8); tb((0, -0.3, 3.34), (0, -0.95, 3.38), 0.27, 0.15, 6); tb((0, -0.2, 2.98), (0, -0.85, 2.78), 0.2, 0.11, 6)
    o = Own('ouro', B, flesh, soft=['hips', 'seg_0', 'seg_1', 'seg_2', 'head', 'jaw'], pos=0.13, voxel=0.034, ratio=0.13, ao=0.45); tg = o.tg
    rows = [(0.15, 0.94, 0.72, 0.62, 'hips'), (0.75, 0.83, 0.62, 0.55, 'hips'), (1.3, 0.73, 0.54, 0.5, 'seg_0'), (1.78, 0.64, 0.47, 0.42, 'seg_0'), (2.2, 0.56, 0.42, 0.38, 'seg_1'), (2.58, 0.49, 0.36, 0.34, 'seg_2'), (2.9, 0.42, 0.3, 0.26, 'seg_2')]
    for z, r0, r1, h, bn in rows: K.lathe(o.bits, V((0, 0.1 - 0.04 * z, z)), V((0, -0.03, 1)), [(0.02, r0 - 0.09), (0, r0), (0.05, r0 + 0.015), (h, r1 + 0.05), (h + 0.02, r1 - 0.05)], SHELL, bn, sides=12)
    for k in range(11): a = TAU * k / 11 + 0.2; d = V((math.sin(a), -math.cos(a), 0)); tg(d * 0.98 + V((0, 0.1, -0.12)), d * (0.6 + 0.2 * (k % 2)) + V((0, 0, 1)), 0.62 + 0.22 * (k % 3), 0.27, LEG, 'root', flat=0.5, sides=5, rings=4, profile=lambda t: 1 - t ** 1.6)       # the broken ground
    o.ball((0, -0.35, 3.14), (0.22, 0.45, 0.12), MOUTH, 'head', g=0)
    for s, x in SIDES:
        for k in range(6): tg((0.15 * s * (1 - 0.06 * k), -0.38 - 0.1 * k, 3.24 + 0.02 * k), (0.12 * s, -0.1, -1), 0.13 + 0.05 * (k % 2), 0.032, TOOTH, 'head', rings=4); tg((0.12 * s * (1 - 0.05 * k), -0.35 - 0.09 * k, 2.98 - 0.025 * k), (0.12 * s, -0.1, 1), 0.12 + 0.05 * (k % 2), 0.03, TOOTH, 'jaw', rings=4)
        o.eyes(0.24, -0.45, 3.44, (0.055, 0.06, 0.045)) if s > 0 else None
        [tg((x_ * s, y_, z_), (dx * s, 1, dz), L, w, HEAD, 'head', flat=0.4, bend=V((0, 0, -1)), bendk=0.4) for x_, y_, z_, dx, dz, L, w in ((0.09, -0.35, 3.52, 0.12, 0.35, 0.75, 0.2), (0.27, -0.25, 3.42, 0.5, 0.15, 0.8, 0.2), (0.33, -0.1, 3.2, 0.7, -0.1, 0.7, 0.18))]; tg((0.3 * s, -0.25, 3.0), (0.8 * s, -0.75, -0.35), 1.0, 0.19, HEAD, 'jaw', flat=0.5, bend=V((-0.9 * s, -0.6, 0.2)), bendk=1.1); tg((0.1 * s, -0.95, 3.4), (0.25 * s, -1, 0.35), 0.3, 0.08, HEAD, 'head')
        for bn, pts, r in ((f'arm.{x}', [(0.3, -0.25, 2.5), (0.8, -0.55, 2.35), (1.2, -0.95, 2.75), (1.15, -1.4, 3.15)], 0.1), (f'arm.{x}', [(0.35, 0.0, 2.7), (0.85, 0.1, 2.9), (1.25, -0.2, 3.35), (1.2, -0.55, 3.9)], 0.085), (f'low.{x}', [(0.5, -0.3, 1.5), (0.95, -0.7, 1.5), (1.3, -1.1, 1.85), (1.2, -1.5, 2.2)], 0.12)):
            P = curve([(q[0] * s, q[1], q[2]) for q in pts], 13); o.path(P, [r * f for f in (1.0, 1.25, 1.15, 0.75, 1.2, 1.15, 0.7, 1.1, 1.0, 0.6, 0.8, 0.5, 0.02)], HEAD, bn, sides=7)
    def paint(p):
        T = (rgb(80, 26, 6), rgb(196, 98, 30), rgb(246, 178, 88)); rg = mix(mix(T[2], T[1], ss(0.0, 0.35, p.g)), T[0], ss(0.55, 1.0, p.g) * 0.85) * (0.8 + 0.3 * p.strands(5.0, 4, (1, 1, 0.12), 24)) * (0.5 + 0.5 * p.occ); red = p.hide(rgb(64, 4, 10), rgb(156, 22, 26), rgb(222, 80, 62), 3.0) * p.occ; body = mix(p.hide(*T, 3.0) * p.occ, red, ss(2.95, 3.12, p.z))
        return p.layer(body, ((SHELL, rg), (HEAD, mix(red, rgb(90, 10, 14), ss(0.85, 1, p.g) * 0.5)), (LEG, p.hide(rgb(84, 62, 40), rgb(168, 132, 88), rgb(222, 192, 146), 3.0) * p.occ), (MOUTH, rgb(60, 6, 12) * one(p)), (TOOTH, p.horn(rgb(170, 130, 80), rgb(240, 216, 160), rgb(255, 250, 230))), (EYE, rgb(255, 210, 90) * one(p))))
    o.paint(paint); rooted(o, ['seg_0', 'seg_1', 'seg_2'], [('arm', 1, 0), ('low', 0.8, 0.3)], jaw='jaw', amp=4, strike=15, sink=0.7)


def eyeball(o, c, r, d, bone, pid=EYE, slit=1.0, up=(0, 0, 1)):
    """An eye looking along d: a globe, a burning iris laid on it and its slit pupil."""
    d = V(d).normalized(); q = V((0, -1, 0)).rotation_difference(d); c = V(c); o.ball(c, r, WING, bone, q, 0.5, 30 if r > 1 else 18, 20 if r > 1 else 12)
    for pid_, w, h, off in ((EYE, 0.3, 0.74, 1.012 if r > 1 else 1.03), (MOUTH, 0.11, 0.5, 1.022 if r > 1 else 1.06)):      # shells of the same globe, cut to an almond
        n, m = 18, 9; vs, gs, fs = [], [], []
        for i in range(n + 1):
            v = 2 * i / n - 1; ww = w * (1 - abs(v) ** 1.8) * (1 + 0.1 * (-1) ** i) + 0.004
            for j in range(m): u = (2 * j / (m - 1) - 1) * ww * slit; e = v * h * 1.35; vs.append(c + q @ (V((math.sin(u * 1.35) * math.cos(e), -math.cos(u * 1.35) * math.cos(e), math.sin(e))) * r * off)); gs.append(abs(2 * j / (m - 1) - 1))
        for i in range(n):
            for j in range(m - 1): a = i * m + j; fs.append((a, a + 1, a + m + 1, a + m))
        o.bits.add(vs, fs, pid_, gs, bone)


def stalk(o, pts, r, bones, d, er=0.17, s=1):
    P = curve(pts, 12); o.path(P, [r * f for f in (1.35, 1.2, 1.1, 1.02, 0.97, 0.93, 0.9, 0.88, 0.88, 0.95, 1.1, 1.0)], LEG, bones, sides=9); c = P[-1] + V(d).normalized() * er * 0.35; bn = bones if isinstance(bones, str) else bones[-1]; o.ball(c - V(d).normalized() * er * 0.35, er * 1.12, HEAD, bn, g=0.4); eyeball(o, c, er, d, bn)
    q = V(d).normalized(); o.tg(c - q * er * 0.7 + V((0, 0, er * 0.5)), -q + V((0, 0, 0.3)), er * 2.2, er * 0.45, TOOTH, bn); i = 6; o.tg(P[i], -q + V((0, 0, -0.5)), er * 1.9, er * 0.4, TOOTH, bones if isinstance(bones, str) else bones[len(bones) // 2])


def oldgod(p):
    fl = p.hide(rgb(46, 34, 44), rgb(126, 98, 104), rgb(196, 162, 156), 3.0) * p.occ; fl = mix(fl, rgb(60, 44, 66), ss(0.55, 0.7, p.noise(3.0, 2, 7)) * 0.4); gl = mix(rgb(62, 38, 84), rgb(132, 92, 138), ss(-0.6, 0.7, p.up)); gl = mix(gl, rgb(226, 190, 130), ss(0.1, 0.95, p.nrm[..., 0:1] * 0.6 + p.up * 0.6) * 0.55); gl = gl * (0.9 + 0.2 * p.noise(9.0, 2, 3))
    return fl, gl
def godlayers(p, fl, gl): return ((LEG, fl), (HEAD, mix(rgb(30, 22, 34), rgb(86, 64, 84), p.noise(4.0)) * p.occ), (WING, gl), (EYE, mix(rgb(255, 236, 90), rgb(250, 150, 20), ss(0.4, 1.0, p.g)) * one(p)), (MOUTH, rgb(20, 8, 10) * one(p)), (TOOTH, p.horn(rgb(230, 206, 170), rgb(186, 156, 132), rgb(60, 62, 92))), (SHELL, p.horn(rgb(120, 84, 70), rgb(196, 160, 136), rgb(248, 232, 214))))


@form
def cthun():
    ST = [(1.95, -0.95), (2.25, 0.35), (1.35, 1.6)]
    B = [('hips', (0, 0, 0.3), (0, 0, 1.0), 'root'), ('head', (0, 0, 1.9), (0, -1, 1.9), 'hips')] + [(f'stalk{i}.*', (x, y, 0.0), (x * 1.04, y * 1.04, 1.4), 'root') for i, (x, y) in enumerate(ST)]
    def flesh(bl, tb):
        for k in range(18): a = TAU * k / 18; bl((1.42 * math.sin(a), 1.42 * math.cos(a), 0.16), 0.44, 1, 1, 0.75)
        bl((0, 0, 0.2), 1.35, 1, 1, 0.3)
    o = Own('cthun', B, flesh, soft=['hips'], pos=0.11, voxel=0.05, ratio=0.12, ao=0.5); eyeball(o, (0, 0, 2.05), 1.62, (0, -1, 0.22), 'head')
    for j, (r, L, w, up, n) in enumerate(((1.5, 1.0, 0.3, 1.15, 13), (1.75, 1.05, 0.3, 0.5, 14), (1.72, 0.8, 0.26, 0.12, 13))):
        for k in range(n): a = TAU * (k + 0.5 * (j % 2)) / n; d = V((math.sin(a), math.cos(a), 0)); o.tg(d * r + V((0, 0, 0.22 - 0.07 * j)), d * (0.65 if j == 0 else 1) + V((0, 0, up)), L * (0.85 + 0.3 * ((k * 7) % 5) / 5), w, TOOTH, 'hips', flat=0.55, sides=6, rings=5, bend=V((0, 0, 1)), bendk=0.5)
    for s, x in SIDES:
        for i, (px, py) in enumerate(ST): d = V((px * 0.35 * s, py * 0.3 - 1.0, 0.1)); hgt = (1.35, 1.9, 2.3)[i]; stalk(o, [(px * s, py, -0.05), (px * 1.1 * s, py * 1.08 + 0.1, hgt * 0.4), (px * 1.16 * s, py * 1.1 + 0.05, hgt * 0.8), (px * 1.08 * s, py * 1.05 - 0.12, hgt)], 0.15, f'stalk{i}.{x}', d, 0.21)
    def paint(p): fl, gl = oldgod(p); return p.layer(fl, godlayers(p, fl, gl))
    o.paint(paint, strength=0.9)
    st = lambda a, t, k=1: {f'stalk{i}.{x}': ([(X_, rad(a * S(t, k, 0.17 * i + 0.2 * s))), (Y_, rad(a * 0.8 * S(t, k, 0.31 * i)))], None) for i in range(3) for s, x in SIDES}; look = lambda yaw, pit, z=0.0: {'head': ([(X_, rad(pit)), (Z_, rad(yaw))], (0, 0, z))}
    def bite(t): w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge(st(6, t, 2), look(0, -16 * w + 14 * h, 0.12 * w - 0.05 * h))
    o.clips(lambda t: merge(st(7, t), look(9 * S(t), 3 * S(t, 2), 0.03 * S(t))), lambda t: merge(st(10, t), look(6 * S(t), 4)), bite, lambda t: merge(st(14, t), look(12 * math.sin(math.pi * sm(t)), -10 * math.sin(math.pi * sm(t)))), lambda t: merge(st(8 * (1 - sm(t)), t, 2), look(26 * sm(t), 46 * sm(t / 0.8), -1.15 * sm(t / 0.9))), (60, 40, 26, 12, 36))


@form
def eyetentacle():
    Z = [(0, 0.05, 0.0), (0, 0.22, 0.75), (0, 0.18, 1.45), (0, -0.05, 2.1)]; B = [('hips', Z[0], Z[1], 'root'), ('seg_0', Z[1], Z[2], 'hips'), ('head', Z[2], Z[3], 'seg_0')]
    def flesh(bl, tb): bl((0, 0.05, 0.05), 0.3, 1.2, 1.2, 0.5)
    o = Own('eyetentacle', B, flesh, soft=['hips'], voxel=0.03, ratio=0.2); stalk(o, Z, 0.19, ['hips'] * 4 + ['seg_0'] * 4 + ['head'] * 4, (0, -1, 0.0), 0.3)
    for k in range(7): a = TAU * k / 7; d = V((math.sin(a), math.cos(a), 0)); o.tg(d * 0.3, d + V((0, 0, 0.7)), 0.34, 0.11, TOOTH, 'root', flat=0.6)
    def paint(p): fl, gl = oldgod(p); return p.layer(fl, godlayers(p, fl, mix(gl, rgb(214, 200, 246), 0.6)))
    o.paint(paint, strength=0.8); rooted(o, ['hips', 'seg_0', 'head'], amp=6, strike=16, sink=0.4)


@form
def clawtentacle():
    Z = [(0, 0.35, 0.0), (0, 0.42, 0.9), (0, 0.3, 1.75), (0, -0.05, 2.3), (0, -0.85, 2.0)]; B = [('hips', Z[0], Z[1], 'root'), ('seg_0', Z[1], Z[2], 'hips'), ('seg_1', Z[2], Z[3], 'seg_0'), ('head', Z[3], Z[4], 'seg_1')]
    def flesh(bl, tb): tb((0, 0.38, 0.35), Z[1], 0.42, 0.34, 7); tb(Z[1], Z[2], 0.34, 0.29, 7); tb(Z[2], Z[3], 0.29, 0.27, 6)
    o = Own('clawtentacle', B, flesh, voxel=0.03, ratio=0.12, ao=0.35); tg = o.tg
    o.path(curve([(0, 0.1, 2.22), (0, -0.2, 2.55), (0, -0.75, 2.45), (0, -1.45, 1.75)], 12), [0.4, 0.46, 0.47, 0.45, 0.41, 0.36, 0.3, 0.235, 0.17, 0.11, 0.05, 0.004], TOOTH, 'head', sides=7, flat=0.72)
    for z, y, w in ((-0.02, 0.35, 0.74), (0.4, 0.37, 0.65), (0.82, 0.39, 0.56), (1.22, 0.38, 0.49), (1.6, 0.32, 0.43)): K.lathe(o.bits, V((0, y, z)), V((0, 0.0, 1)), [(0, w - 0.05), (0, w + 0.05), (0.42, w - 0.02), (0.44, w - 0.09)], LEG, 'hips' if z < 0.8 else 'seg_0', sides=10)
    for s, x in SIDES:
        for z, y, r, L, bn in ((0.4, 0.25, 0.55, 0.42, 'hips'), (1.05, 0.3, 0.47, 0.36, 'seg_0'), (1.62, 0.2, 0.4, 0.34, 'seg_1')): tg((r * 0.85 * s, y, z), (1 * s, -0.35, 0.35), L, 0.16, SHELL, bn, sides=6, rings=5, bend=V((0, 0, 1)), bendk=0.5)
        [tg((0.3 * s, -0.02 + 0.15 * k, 2.12 - 0.05 * k), (1 * s, -0.5 + 0.4 * k, -0.25), 0.36, 0.17, SHELL, 'seg_1', rings=5) for k in (0, 1)]
    for k in range(7): a = TAU * k / 7; d = V((math.sin(a), math.cos(a), 0)); tg(d * 0.68 + V((0, 0.35, 0.05)), d + V((0, 0, 0.6)), 0.42, 0.18, SHELL, 'root', flat=0.6)
    COATS['clawtentacle'] = {'flesh': dict(a=(70, 52, 30), b=(158, 126, 80), c=(214, 188, 134))}
    def paint(p, C):
        fl = p.hide(rgb(*C['a']), rgb(*C['b']), rgb(*C['c']), 3.0) * p.occ; fl = fl * (0.8 + 0.3 * p.strands(5.0, 4, (1, 1, 0.12), 24)); return p.layer(fl, ((LEG, fl * 0.92), (TOOTH, p.horn(rgb(214, 160, 140), rgb(236, 206, 190), rgb(34, 44, 84))), (SHELL, p.horn(rgb(170, 130, 110), rgb(236, 214, 196), rgb(255, 250, 244)))))
    save_coats(o, 'clawtentacle', dict(a=(62, 26, 24), b=(142, 74, 58), c=(204, 132, 104)), paint, glow=[]); rooted(o, ['hips', 'seg_0', 'seg_1', 'head'], amp=5, strike=14, sink=0.4)


if __name__ == '__main__':
    done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k)); FORMS[sys.argv[-1]](); N.finish = fin       # (the clips are keyed before the export, so finish() waits for them)
    for (name, parts, painter, *r), k in done:
        def every(brush, painter=painter):
            for c, pal in COATS.get(name, {}).items(): K.save_tex(painter(brush, pal), f'{OUT}/{name}-{c}_texture.png')
            return painter(brush)
        fin(name, parts, every, *r, **k)
