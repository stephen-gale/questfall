# Insects WoW draws on bodies we had lent others' for (2026-12-31; each shaped beside WoW's own model turned in eight views), on rigs of their own (outfliers.py's
# `Own`, outdens.py's clips), one painted atlas each:
#
#   swarmer   Northrend's nerubian spiderlings (Skittering Swarmer, Ahn'kahar Swarmer, Nerub'ar Skitterer): a small round body slung between six tall legs, each a thin
#             arched thigh and a broad blade like a claw from the knee to the ground, red running down into blue-black; a gold mask with a cluster of blue eyes, a crown of
#             red tendrils, two short fangs; lapped blue plates down its back and one red horn.
#   firefly   Zangarmarsh's (Umbraglow Stinger, Lykul Wasp): slim, black under gold plates, two long wings held up and two out flat, green cells in a blue-green rim;
#             great green eyes, two hooked fore legs, a ribbed black waist bent down to a big glowing bulb.
#
#   python scripts/blender/lastbeasts.py x <out dir> <form>
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_me = sys.argv[-2:]
from outdens import *
from outdens import Own, curve, line, rt, flyer, crawler, coat, S, TAU, SIDES, X_, Y_, Z_, rad, rot, one, merge, sm, FORMS as _F, COATS
_F.clear(); FORMS = _F; OUT = F.OUT = os.path.abspath(sys.argv[-2])
def form(f): FORMS[f.__name__] = f; return f


@form
def swarmer():
    # hip, the arch's top, knee, foot, blade's breadth
    L = {'a': ((0.17, -0.3, 0.72), (0.42, -0.42, 0.98), (0.72, -0.62, 1.62), (1.12, -0.86, 0.0), 0.2), 'b': ((0.2, 0.0, 0.7), (0.52, 0.02, 0.84), (0.84, 0.02, 1.28), (1.3, 0.04, 0.0), 0.15), 'c': ((0.16, 0.25, 0.7), (0.42, 0.5, 0.82), (0.62, 0.74, 1.2), (0.98, 1.16, 0.0), 0.13)}
    B = [('hips', (0, 0.25, 0.78), (0, -0.2, 0.78), 'root'), ('head', (0, -0.25, 0.8), (0, -0.6, 0.76), 'hips'), ('jaw', (0, -0.42, 0.66), (0, -0.5, 0.42), 'head'), ('tail', (0, 0.25, 0.85), (0, 0.6, 0.95), 'hips')]
    B += [(f'leg{n}.*', h, k, 'hips') for n, (h, m, k, f, w) in L.items()] + [(f'toe{n}.*', k, f, f'leg{n}.*') for n, (h, m, k, f, w) in L.items()]
    def flesh(bl, tb):
        bl((0, -0.12, 0.76), 0.25, 1.05, 1.15, 0.9); bl((0, -0.4, 0.8), 0.21, 1.05, 0.95, 1.05); bl((0, 0.26, 0.88), 0.3, 1.0, 0.95, 1.0); bl((0, 0.4, 0.84), 0.22)
        for s, _ in SIDES: bl((0.14 * s, 0.0, 0.68), 0.15)
    o = Own('swarmer', B, flesh, soft=['hips', 'head', 'tail'], voxel=0.02, ratio=0.13, ao=0.25); tg = o.tg
    for s, x in SIDES:
        for n, (h, m, k, f, w) in L.items():
            q = lambda v: V((v[0] * s, v[1], v[2])); h_, m_, k_, f_ = q(h), q(m), q(k), q(f); up, lo = f'leg{n}.{x}', f'toe{n}.{x}'; big = w / 0.2
            o.path(curve([h_, m_, m_.lerp(k_, 0.6) + V((0.05 * s, 0, -0.04)), k_ + V((-0.02 * s, 0, 0.04))], 9), [w * r for r in (0.42, 0.5, 0.5, 0.44, 0.42, 0.44, 0.48, 0.5, 0.42)], LEG, up, sides=8)
            for j in range(2): tg(h_.lerp(m_, 0.45 + 0.4 * j) - V((0, 0, w * 0.3)), (0.2 * s, 0, -1), w * 1.1, w * 0.3, LEG, up, rings=4, flat=0.6)
            for d, l_ in (((0.35 * s, 0.1, 1), 1.6), ((-0.9 * s, 0, 0.45), 1.3)): tg(k_, d, w * l_, w * 0.26, SPIKE, up, rings=5)       # the knee's thorns
            ax = f_ - k_; side_ = V((-ax.y, ax.x, 0)).normalized()     # the blade: widest half way down, its broad side to the front, ending in a claw
            pts = curve([k_ + V((0, 0, 0.03)), k_.lerp(f_, 0.3) + V((0.1 * s * big, 0, 0.0)), k_.lerp(f_, 0.62) + V((0.09 * s * big, 0, 0.0)), f_], 13)
            o.path(pts, [w * r for r in (0.42, 0.6, 0.74, 0.86, 0.96, 1.02, 1.05, 1.02, 0.78, 0.6, 0.42, 0.22, 0.01)], SHELL, lo, sides=8, flat=0.68, n0=Y_)
            tg(k_.lerp(f_, 0.24) + V((w * 0.6 * s, 0, 0)), (0.42 * s, 0, 1), w * 1.7, w * 0.3, SPIKE, lo, rings=5)
            for j in range(4):       # torn edges where the blade narrows
                c = k_.lerp(f_, 0.52 + 0.035 * j) + V((0.1 * s * big, 0, 0)); e = (1, -1)[j % 2]; tg(c + V((e * w * 0.55 * s, 0, 0.05)), (0.25 * e * s, 0.1 * (j - 1.5), -1), w * 1.25, w * 0.42, WING2, lo, rings=5, flat=0.35)
        tg((0.075 * s, -0.5, 0.66), (0.1 * s, -0.35, -1), 0.3, 0.07, LEG, 'jaw', bend=V((-0.15 * s, 0.4, 0)), bendk=0.5, rings=6); tg((0.15 * s, -0.42, 0.66), (0.2 * s, -0.1, -1), 0.2, 0.05, LEG, 'jaw', rings=5)
        for ex, ez, r in ((0.052, 0.86, 0.058), (0.125, 0.78, 0.05), (0.058, 0.74, 0.04), (0.11, 0.9, 0.034)):       # the eyes, each in a gold rim
            loc, n = K.hit(o.bt, V((ex * s, -2, ez)), V((0, 1, 0)))
            if loc: t = V((0, -1, 0)).rotation_difference(n); o.ball(loc - n * r * 0.2, (r * 1.3, r * 0.6, r * 1.45), HEAD, 'head', t, 0.6, 9, 6); o.ball(loc + n * r * 0.28, (r * 0.95, r * 0.55, r * 1.1), EYE, 'head', t, 0.8, 9, 6)
        tg((0.08 * s, -0.5, 0.93), (0.6 * s, -0.4, 0.5), 0.17, 0.05, HEAD, 'head', flat=0.5, rings=5); tg((0.13 * s, -0.48, 0.7), (0.7 * s, -0.5, -0.3), 0.14, 0.045, HEAD, 'head', flat=0.5, rings=5)
    tg((0, -0.56, 0.9), (0, -0.4, 1), 0.2, 0.055, HEAD, 'head', flat=0.5, rings=5)
    rng = np.random.default_rng(4)
    for i in range(20):      # the crown of tendrils
        a = TAU * i / 20; r = 0.05 + 0.09 * (i % 2); p = V((math.sin(a) * r * 1.2, -0.36 + math.cos(a) * r, 0.97)); d = V((math.sin(a) * 0.7, math.cos(a) * 0.5 + 0.1, 1)); tg(p, d, 0.2 + 0.1 * rng.random(), 0.026, FUR, 'head', rings=6, sides=5, bend=V((math.cos(a * 3) * 0.5, math.sin(a * 2) * 0.4, -0.2)), bendk=0.8)
    C0 = V((0, 0.22, 0.88))
    for i in range(6):       # lapped plates over the back and down behind, each with a torn hem
        e = rad(-8 + 27 * i); d0 = V((0, math.sin(e), math.cos(e)))
        for k in range(-3, 4):
            a = k * (0.4 if i in (0, 5) else 0.46); d = V((math.sin(a), math.cos(a) * d0.y, math.cos(a) * d0.z)).normalized(); hh = K.hit(o.bt, C0 + d * 2, -d)[0]
            if hh: dn_ = V((d.x * 0.2, math.cos(e), -math.sin(e))).normalized(); tg(hh - dn_ * 0.05 - d * 0.005, dn_ + d * 0.3, 0.23 - 0.02 * abs(k), 0.105, WING, 'hips' if i < 2 else 'tail', flat=0.3, rings=5, sides=6, profile=lambda q: 1 - q ** 2.6)
    tg((0, 0.18, 1.1), (0, 0.25, 1), 0.36, 0.11, SPIKE, 'hips', rings=6, bend=V((0, 0.6, 0)), bendk=0.4)
    R, D_, G_ = ((44, 10, 8), (108, 32, 20), (172, 74, 42)), ((8, 14, 26), (24, 50, 76), (74, 128, 160)), ((84, 48, 12), (176, 116, 40), (246, 206, 110))
    base = coat(red=R, blue=D_, gold=G_, body=((36, 14, 10), (92, 46, 26), (160, 94, 52)), eye=(20, 150, 230)); COATS['swarmer'] = {}
    def paint(p, C):
        bd = p.hide(*C['body'], 5.0) * p.occ; bd = mix(bd, C['gold'][1] * p.occ, ss(0.6, 0.72, p.noise(9.0, 2, 3)) * 0.5)
        ve = ss(0.05, 0.015, np.abs(p.noise(3.2, 2, 5) - 0.5)); mt = ss(0.5, 0.75, p.noise(6.0, 2, 8)); red = mix(mix(C['red'][0], C['red'][1], 0.35 + 0.65 * p.noise(4.0)), C['red'][2], mt * 0.35)
        blue = mix(mix(C['blue'][0], C['blue'][1], p.noise(5.0)), C['blue'][2], ss(0.55, 0.9, p.noise(3.0, 2, 6)) * 0.35); dn = ss(1.0, 0.5, p.z + 0.22 * (p.noise(4.0, 2, 7) - 0.5))
        bl = mix(red, blue, dn); bl = mix(bl, mix(C['red'][0] * 0.6, C['blue'][2], dn), ve * 0.55) * (0.62 + 0.38 * p.occ)
        lg = mix(p.hide(*C['body'], 5.0), red, ss(0.35, 0.95, p.g)) * p.occ; lg = mix(lg, C['gold'][2] * p.occ, ss(0.7, 0.8, p.noise(11.0, 2, 2)) * 0.5)
        pl = mix(mix(C['blue'][0], C['blue'][1], ss(0, 0.6, p.g)), C['blue'][2], ss(0.7, 1.0, p.g) * 0.7) * (0.6 + 0.4 * p.occ)
        return p.layer(bd, ((SHELL, bl), (WING2, mix(blue, C['blue'][2], ss(0.75, 1.0, p.g) * 0.5)), (LEG, lg), (WING, pl), (HEAD, p.hide(*C['gold'], 5.0) * (0.6 + 0.4 * p.occ)), (FUR, mix(C['red'][1], C['red'][2], p.g)), (SPIKE, p.horn(C['red'][1], C['red'][1], C['red'][2])), (EYE, mix(C['eye'], rgb(150, 230, 255), ss(0.6, 1.0, p.up) * 0.5))))
    o.paint(lambda p, C=base: paint(p, C)); crawler(o, [('lega', 1, 0), ('legb', 0.9, 0.35), ('legc', 0.9, 0.7)], ['tail'], jaw='jaw', idle=3, swing=17, bob=0.035, fall=0.42, lie=0, roll=10, spread=24, rear=14, lunge=0.35)


@form
def firefly():
    T = [(0, 0.12, 1.36), (0, 0.3, 1.24), (0, 0.42, 1.04), (0, 0.38, 0.56)]
    B = [('hips', (0, 0.1, 1.42), (0, -0.3, 1.42), 'root'), ('head', (0, -0.4, 1.42), (0, -0.72, 1.32), 'hips'), ('wing.*', (0.09, 0.02, 1.54), (0.62, 0.22, 2.0), 'hips'), ('tip.*', (0.62, 0.22, 2.0), (1.12, 0.5, 2.5), 'wing.*'), ('low.*', (0.1, 0.1, 1.45), (1.2, 0.5, 1.42), 'hips'),
         ('arm.*', (0.12, -0.32, 1.36), (0.5, -0.42, 1.44), 'hips'), ('fore.*', (0.5, -0.42, 1.44), (0.82, -0.75, 1.16), 'arm.*'), ('leg.*', (0.1, -0.1, 1.3), (0.4, 0.02, 1.1), 'hips')] + [(f'tail_{i}', T[i], T[i + 1], 'hips' if i == 0 else f'tail_{i - 1}') for i in range(3)]
    def flesh(bl, tb): bl((0, -0.12, 1.42), 0.15, 0.95, 1.5, 0.85); bl((0, -0.32, 1.42), 0.11, 1, 1, 0.9); tb(T[0], T[1], 0.095, 0.08, 4); tb(T[1], T[2], 0.08, 0.075, 5); bl((0, -0.56, 1.4), 0.135, 1.15, 0.95, 0.85); bl((0, -0.68, 1.3), 0.075, 1, 0.9, 1)
    o = Own('firefly', B, flesh, soft=['hips', 'head', 'tail_0', 'tail_1'], voxel=0.015, ratio=0.14, ao=0.16); tg = o.tg
    o.path(curve([V(T[2]) + V((0, -0.02, 0.1)), (0, 0.44, 0.94), (0, 0.44, 0.74), (0, 0.36, 0.42)], 11), [0.07, 0.11, 0.155, 0.185, 0.2, 0.2, 0.19, 0.165, 0.125, 0.07, 0.004], TOOTH, 'tail_2', sides=12)      # the bulb
    for k in range(6): a = TAU * k / 6; tg(V(T[2]) + V((math.sin(a) * 0.07, math.cos(a) * 0.07, 0.03)), (math.sin(a) * 0.75, math.cos(a) * 0.75, -1), 0.21, 0.07, LEG, 'tail_2', flat=0.35, rings=5)       # held in black sepals
    for i in range(6): t = i / 5; c = V(T[0]).lerp(V(T[1]), t * 2) if t < 0.5 else V(T[1]).lerp(V(T[2]), t * 2 - 1); [tg(c + V((0.06 * s, 0.03, 0.03)), (0.6 * s, 0.6, -0.5), 0.14, 0.05, LEG, f'tail_{min(1, i // 3)}', flat=0.4, rings=4) for s in (1, -1)]
    for i, (y, z, L, w) in enumerate(((-0.34, 1.53, 0.26, 0.12), (-0.18, 1.56, 0.28, 0.15), (0.0, 1.53, 0.26, 0.13))): tg((0, y, z - 0.02), (0, 1, 0.12 - 0.2 * i), L, w, HEAD, 'hips', flat=0.38, rings=6, sides=8, profile=lambda q: 1 - q ** 2.4)
    for s, x in SIDES:
        tg((0.1 * s, -0.24, 1.46), (0.5 * s, 0.9, -0.2), 0.24, 0.075, HEAD, 'hips', flat=0.4, rings=5); tg((0.1 * s, -0.08, 1.44), (0.5 * s, 0.9, -0.3), 0.22, 0.065, HEAD, 'hips', flat=0.4, rings=5)
        o.ball((0.105 * s, -0.63, 1.41), (0.075, 0.085, 0.062), EYE, 'head', rot(Y_, 0.55 * s) @ rot(Z_, 0.3 * s), 0.9, 10, 7)
        tg((0.03 * s, -0.55, 1.5), (0.3 * s, -0.75, 0.35), 0.24, 0.065, HEAD, 'head', flat=0.45, rings=5, bend=V((0.2 * s, 0, -0.5)), bendk=0.5)
        tg((0.035 * s, -0.62, 1.5), (0.35 * s, -0.6, 1), 0.32, 0.013, LEG, 'head', rings=7, sides=4, bend=V((0.5 * s, -0.5, -0.3)), bendk=0.7)
        tg((0.045 * s, -0.7, 1.27), (0.1 * s, -0.4, -1), 0.17, 0.034, LEG, 'head', bend=V((-0.5 * s, 0, 0)), bendk=0.6)
        for a, h, kn, m1, ft, r in (('arm', (0.1, -0.3, 1.36), (0.48, -0.42, 1.5), (0.76, -0.7, 1.4), (0.72, -0.95, 1.08), 0.05), ('leg', (0.09, -0.1, 1.32), (0.36, 0.0, 1.22), (0.44, 0.02, 1.02), (0.3, -0.06, 0.8), 0.036), ('leg', (0.09, 0.02, 1.32), (0.28, 0.16, 1.2), (0.32, 0.2, 1.0), (0.2, 0.12, 0.8), 0.032)):
            q = lambda v: V((v[0] * s, v[1], v[2])); hi, lo = f'{a}.{x}', ('fore.' + x if a == 'arm' else f'{a}.{x}')
            o.path(curve([q(h), q(h).lerp(q(kn), 0.5) + V((0, 0, 0.03)), q(kn)], 6), [r * f for f in (0.7, 0.95, 1.05, 1.0, 0.9, 0.8)], LEG, hi, sides=6)
            o.path(curve([q(kn), q(m1)], 6), [r * f for f in (0.8, 1.2, 1.35, 1.2, 0.95, 0.75)], HEAD, lo, sides=7); o.path(curve([q(m1), q(m1).lerp(q(ft), 0.5) + V((0.05 * s, -0.04, 0.04)), q(ft)], 8), [r * f for f in (0.8, 0.95, 1.0, 0.9, 0.7, 0.45, 0.22, 0.01)], LEG, lo, sides=6, flat=0.7)
            if a == 'arm': [tg(q(kn).lerp(q(m1), 0.3 + 0.3 * j), (0.1 * s, -0.3, -1), 0.09, 0.022, LEG, lo, rings=4) for j in range(3)]
        ld = line((0.08 * s, 0.0, 1.55), (0.42 * s, 0.1, 1.98), (0.86 * s, 0.3, 2.5), (1.04 * s, 0.42, 2.6)); tr = line((0.1 * s, 0.05, 1.52), (0.56 * s, 0.24, 1.88), (1.08 * s, 0.45, 2.24), (1.13 * s, 0.46, 2.54)); o.sheet(ld, tr, 14, 6, WING, [f'wing.{x}', f'tip.{x}'], th=0.008, camber=0.02, name=f'wing{x}', g=lambda t, c: 0.999 * t)
        ld = line((0.1 * s, 0.06, 1.46), (0.5 * s, 0.12, 1.52), (1.0 * s, 0.3, 1.5), (1.32 * s, 0.5, 1.42)); tr = line((0.1 * s, 0.13, 1.44), (0.48 * s, 0.36, 1.44), (0.98 * s, 0.6, 1.38), (1.31 * s, 0.54, 1.4)); o.sheet(ld, tr, 12, 6, WING2, [f'low.{x}'], th=0.008, camber=0.03, name=f'low{x}', g=lambda t, c: 0.999 * t)
    base = coat(gold=((70, 40, 10), (158, 108, 38), (244, 206, 120)), black=((6, 8, 8), (24, 28, 26), (92, 96, 84)), cell=((40, 170, 50), (140, 246, 60)), rim=(20, 118, 110), eye=(150, 230, 40)); COATS['firefly'] = {}
    # (the wings' veins and rim go by how near their edge each spot is, worked out from the two edges they were laid between)
    E = {}
    for s in (1, -1):
        E[s] = [(np.array([list(V(a(t / 40))) for t in range(41)]), np.array([list(V(b(t / 40))) for t in range(41)])) for a, b in (
            (line((0.08 * s, 0.0, 1.55), (0.42 * s, 0.1, 1.98), (0.86 * s, 0.3, 2.5), (1.04 * s, 0.42, 2.6)), line((0.1 * s, 0.05, 1.52), (0.56 * s, 0.24, 1.88), (1.08 * s, 0.45, 2.24), (1.13 * s, 0.46, 2.54))),
            (line((0.1 * s, 0.06, 1.46), (0.5 * s, 0.12, 1.52), (1.0 * s, 0.3, 1.5), (1.32 * s, 0.5, 1.42)), line((0.1 * s, 0.13, 1.44), (0.48 * s, 0.36, 1.44), (0.98 * s, 0.6, 1.38), (1.31 * s, 0.54, 1.4))))]
    def chord(p, k):       # 0 at the leading edge, 1 at the trailing one
        t = np.clip(p.g, 0, 1) * 40; i = np.clip(t.astype(int), 0, 39); f = (t - i)[..., None]; out = np.zeros_like(p.g)
        for s in (1, -1):
            A, Z = E[s][k]; a = A[i] * (1 - f) + A[i + 1] * f; z = Z[i] * (1 - f) + Z[i + 1] * f; q = np.stack([p.x, p.y, p.z], -1); d = z - a; c = ((q - a) * d).sum(-1) / np.maximum(1e-6, (d * d).sum(-1)); out = np.where(p.x * s > 0, c, out)
        return np.clip(out, 0, 1)
    def paint(p, C):
        bk = p.hide(*C['black'], 6.0) * p.occ; gd = p.hide(*C['gold'], 5.0) * (0.55 + 0.45 * p.occ); gd = mix(gd, C['gold'][2], ss(0.55, 1, p.g) * 0.35)
        def wing(k):
            c = chord(p, k); u = p.g; mid = np.abs(c - 0.5) * 2; w = mix(C['cell'][0], C['cell'][1], ss(0.25, 0.7, u) * ss(1.0, 0.4, mid)); root = ss(0.45, 0.15, u); w = mix(w, rgb(120, 170, 130), root * 0.7)
            r = ss(0.62, 0.8, mid + 0.35 * ss(0.85, 1.0, u)); w = mix(w, C['rim'], r * ss(0.15, 0.35, u)); ribs = ss(0.05, 0.02, np.abs(((c + 0.2 * (1 - u)) * 4) % 1 - 0.5) * (0.4 + u)); cross = ss(0.12, 0.05, np.abs((u * 11 + np.abs(c - 0.5) * 3.2) % 1 - 0.5)) * ss(0.3, 0.45, u); scallop = ss(0.55, 0.7, mid + 0.25 * np.abs(np.sin(u * 34)))
            w = mix(w, C['rim'], scallop * ss(0.4, 0.55, u) * 0.6); return mix(w, rgb(10, 34, 30), np.clip(ribs * ss(0.75, 0.3, u) + cross * 0.6 + ss(0.94, 1.0, mid) * 0.7, 0, 0.85))
        bulb = mix(rgb(40, 150, 4), rgb(176, 236, 6), ss(0.12, 0.5, p.g)); bulb = mix(bulb, rgb(250, 255, 150), ss(0.7, 1.0, p.g)); bulb = bulb * (0.86 + 0.2 * p.noise(5.0))
        return p.layer(mix(bk, gd, ss(0.25, 0.6, p.up) * (p.y < 0.1) * 0.8), ((HEAD, gd), (LEG, bk), (WING, wing(0)), (WING2, wing(1)), (TOOTH, bulb), (EYE, mix(C['eye'], rgb(240, 255, 150), ss(0.2, 1.0, p.up) * 0.7))))
    o.paint(lambda p, C=base: paint(p, C), glow=(EYE, TOOTH), strength=0.5)
    flyer(o, [('wing', 1, 0), ('tip', 0.35, 0.12), ('low', 0.9, 0.2)], ['tail_0', 'tail_1', 'tail_2'], tamp=4, idle_flap=20, run_flap=26, idle_beats=8, run_beats=4, fall=0.95, lunge=0.4, bob=0.06, tail_ax=X_, wing_fall=36)


# (the clips are keyed before the export: finish() writes the file, so it waits for them; each named as its kind's: the scarab's, the wasp's)
done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k)); FORM = sys.argv[-1]; FORMS[FORM]()
for a, b in {'swarmer': (('Bite', 'Slash'),), 'firefly': (('Idle', 'Stinger_Fly'), ('Bite', 'Stinger_Attack'), ('Hit', 'Stinger_Hit'), ('Death', 'Stinger_Death'))}[FORM]: bpy.data.actions[a].name = b
[fin(*a, **k) for a, k in done]
