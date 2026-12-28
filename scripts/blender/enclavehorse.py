# The horses of Plaguelands: The Scarlet Enclave (Steve, 2026-12-26), on the four horsemen's rig (naxxbeasts.py) but alive:
#
#   havenhorse      a Havenshire Stallion: a brown draught horse, white blaze and nose, dark mane, white feathers over its hooves, a red
#                   saddle cloth and a leather saddle
#   mustang         a Highland Mustang of the Grizzly Hills: the same horse wild, bare-backed, a chestnut pinto
#   scarletcaptain  a Scarlet Captain on one: the winged red helm, red plate in broad lames, the flame tabard, a long notched polearm
#
#   folk_jonathan_human  General Marcus Jonathan of Stormwind's Valley of Heroes on his dapple grey: bareheaded, red hair and beard, steel edged in
#                   blue, the blue and gold tabard, a hammer hung behind him (Steve, 2026-12-28: docs/city-people.md)
#
#   HEROES=<models branch>/mobs python scripts/blender/enclavehorse.py x <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from naxxbeasts import *
from naxxbeasts import FORMS as _N, MANE_, ARM_
import outkit as OB
_N.clear(); FORMS = {}
FEATH, COATH, MUZZLE, TRIM_, TAB, FLAME, WOODY = 40, 41, 42, 43, 44, 45, 46

def horse(kind, rider, wild=False):
    LF, LB = ((0.24, -0.72, 1.5), (0.26, -0.78, 0.85), (0.26, -0.74, 0.0)), ((0.26, 0.82, 1.5), (0.28, 0.98, 0.88), (0.28, 0.9, 0.0)); SEAT = V((0, 0.05, 1.98)); u = 1.0; P = lambda x, y, z: SEAT + V((x, y, z)) * u
    B = [('hips', (0, 0.3, 1.6), (0, -0.4, 1.7), 'root'), ('head', (0, -0.95, 1.95), (0, -1.7, 2.3), 'hips'), ('tail', (0, 1.2, 1.75), (0, 1.7, 1.0), 'hips'), ('rider', P(0, 0, 0.05), P(0, 0, 0.7), 'hips'), ('riderarm', P(-0.3, 0, 0.72), P(-0.5, -0.2, 0.4), 'rider')] + [q for n, L in (('f', LF), ('b', LB)) for q in ((f'leg{n}.*', L[0], L[1], 'hips'), (f'toe{n}.*', L[1], L[2], f'leg{n}.*'))]
    H = V((0, -1.48, 2.44))
    def flesh(bl, tb):
        bl((0, -0.55, 1.62), 0.42, 0.95, 1.05, 1.1); bl((0, 0.0, 1.6), 0.4, 1.0, 1.3, 1.0); bl((0, 0.62, 1.66), 0.42, 1.0, 1.1, 1.0); tb((0, -0.8, 1.8), (0, -1.38, 2.45), 0.33, 0.19, 8, sx=0.8); tb((0, 1.0, 1.8), (0, 1.5, 1.5), 0.08, 0.06)
        bl(H + V((0, 0.0, 0.0)), 0.19, 0.85, 1.1, 1.0); tb(H + V((0, -0.08, -0.03)), H + V((0, -0.44, -0.44)), 0.17, 0.115, 8, sx=0.86); bl(H + V((0, -0.49, -0.5)), 0.125, 0.98, 1.0, 1.0); bl(H + V((0, -0.05, -0.2)), 0.14, 0.95, 1.0, 1.0)
        for s in (1, -1): bl((0.2 * s, -0.68, 1.4), 0.24, 0.9, 1, 1.4); tb((0.25 * s, -0.75, 1.2), (0.26 * s, -0.78, 0.8), 0.13, 0.09); tb((0.26 * s, -0.78, 0.8), (0.26 * s, -0.74, 0.18), 0.08, 0.085); bl((0.24 * s, 0.75, 1.4), 0.28, 0.85, 1.05, 1.35); tb((0.27 * s, 0.85, 1.15), (0.28 * s, 1.0, 0.85), 0.15, 0.09); tb((0.28 * s, 1.0, 0.85), (0.28 * s, 0.9, 0.18), 0.085, 0.085)
    o = Own(kind, B, flesh, soft=['hips', 'head', 'tail'] + [f'{a}{n}.{x}' for a in ('leg', 'toe') for n in 'fb' for x in 'LR'], voxel=0.024, ratio=0.12, ao=0.3); tg = o.tg
    for s, x in SIDES:
        o.ball(H + V((0.145 * s, -0.11, 0.0)), (0.04, 0.05, 0.05), MOUTH, 'head', g=0.1); o.ball(H + V((0.172 * s, -0.125, 0.02)), (0.012, 0.014, 0.014), CLAW, 'head', g=1, seg=6, rings=4); o.ball(H + V((0.075 * s, -0.59, -0.48)), (0.025, 0.02, 0.03), MOUTH, 'head', g=0.1)
        tg(H + V((0.09 * s, 0.04, 0.14)), (0.3 * s, -0.05, 1), 0.27, 0.085, HIDE2, 'head', flat=0.45, rings=6, profile=lambda t: 0.75 + 0.8 * t - 1.55 * t ** 2.2)
        for n, L in (('f', LF), ('b', LB)):
            c = V((L[2][0] * s, L[2][1], 0)); lathe(o, c, (0, 0, 1), [(0, 0.02), (0.0, 0.175), (0.13, 0.13), (0.16, 0.05)], CLAW, f'toe{n}.{x}', 10); [tg(c + V((0.085 * math.sin(a), -0.085 * math.cos(a), 0.44)), (0.3 * math.sin(a), -0.3 * math.cos(a), -1), 0.4, 0.085, FEATH, f'toe{n}.{x}', flat=0.6, rings=5) for a in np.linspace(0, TAU, 9)[:-1]]
        o.path(curve([(0.115 * s, -1.86, 2.06), (0.3 * s, -1.0, 1.98), P(0.1 * s, -0.42, 0.3)], 12), [0.022] * 12, HIDE2 if False else COATH, ['head', 'head', 'hips'], sides=5)
    hoop(o, H + V((0, -0.31, -0.29)), (0, -0.66, -0.75), 0.148, 0.045, 0.014, COATH, 'head', 14); hoop(o, H + V((0, -0.01, -0.02)), (0, -0.95, 0.1), 0.19, 0.04, 0.014, COATH, 'head', 14)
    for i in range(11): t = i / 10; c = V((0, -0.62, 2.06)).lerp(V((0, -1.42, 2.68)), t); [tg(c + V((0.02 * q, 0, 0.02)), (0.85 * q, 0.3, 0.35), 0.5 if q > 0 else 0.34, 0.1, MANE_, 'head', flat=0.42, rings=6, bend=V((0, 0.1, -1)), bendk=1.1) for q in (1, -1)]
    [tg(H + V((0.03 * k, -0.02, 0.17)), (0.25 * k, -0.9, 0.2), 0.3, 0.07, MANE_, 'head', flat=0.5, bend=V((0, 0, -1)), bendk=0.9) for k in (-1, 0, 1)]
    for a in np.linspace(-0.5, 0.5, 6): tg((0.1 * a, 1.42, 1.62), (0.3 * a, 0.5, -0.6), 1.05, 0.12, MANE_, 'tail', flat=0.6, rings=7, bend=V((0, 0, -1)), bendk=0.8)
    # The saddle over its cloth, girth and breast strap.
    for s in (1, -1):
        n, m_ = 6, 5; vs, gs = [], []
        for i in range(n + 1):
            for j in range(m_ + 1): t = j / m_; vs.append(V(((0.12 + 0.36 * math.sin(min(1, t * 1.7) * math.pi / 2)) * s, -0.34 + 0.86 * i / n, 2.02 - 0.8 * t ** 1.3))); gs.append(1 - t)
        k0 = len(vs); vs += [v - V((0.03 * s, 0, 0)) for v in vs]; gs += gs[:k0]; q_ = lambda i, j, b=0: b * k0 + i * (m_ + 1) + j
        o.bits.add(vs, [(q_(i, j), q_(i + 1, j), q_(i + 1, j + 1), q_(i, j + 1))[::s] for i in range(n) for j in range(m_)] + [(q_(i, j, 1), q_(i, j + 1, 1), q_(i + 1, j + 1, 1), q_(i + 1, j, 1))[::s] for i in range(n) for j in range(m_)], CLOTH, gs, 'hips')
    o.ball((0, 0.4, 2.06), (0.27, 0.09, 0.2), COATH, 'hips', g=0.6); o.ball((0, -0.26, 2.06), (0.13, 0.08, 0.15), COATH, 'hips', g=0.6); o.ball((0, 0.06, 2.0), (0.29, 0.36, 0.09), COATH, 'hips', g=0.4); hoop(o, (0, -0.62, 1.72), (0, -0.85, 0.5), 0.46, 0.075, 0.02, COATH, 'hips', 20)
    general = kind == 'folk_jonathan_human'
    if rider:
        import herokit
        body, J, HC, hsz = herokit.seated('knight', P(0, 0, 0.12), u, dict(skin=SKIN, hair=HAIR, eyes=EYE, body=LEG, legs=LEG)); o.extra += body; hs = hsz.x; h = lambda x, y, z: HC + V((x, y, z)) * hs * u
        if general:
            [tg(h(0.03 * k, -0.17 + 0.02 * abs(k), -0.1), (0.2 * k, -0.25, -1), 0.16 * u - 0.015 * abs(k), 0.05, HAIR, 'rider', flat=0.6, rings=5) for k in (-3, -2, -1, 0, 1, 2, 3)]; [tg(h(0.035 * q, -0.175, -0.055), (1 * q, -0.2, -0.45), 0.12, 0.035, HAIR, 'rider', flat=0.6, rings=5) for q in (1, -1)]; [tg(h(0.045 * k, -0.1, 0.13), (0.3 * k, -0.35, 1), 0.13, 0.06, HAIR, 'rider', flat=0.6, rings=4) for k in (-2, -1, 0, 1, 2)]
        else:
            lathe(o, h(0, 0.01, -0.13), (0, 0, 1), [(0, 0.15 * hs), (0.02, 0.17 * hs), (0.12 * hs, 0.18 * hs), (0.24 * hs, 0.178 * hs), (0.33 * hs, 0.14 * hs), (0.38 * hs, 0.0)], PLATE, 'rider', 18)
            Y = lambda x, z, e=0.008: h(x, -math.sqrt(max(0, 0.182 ** 2 - x * x)) , z) + V((0, -e, 0))
            for a, b_, c_, d_ in (((-0.11, 0.045), (0.11, 0.045), (0.1, -0.01), (-0.1, -0.01)), ((-0.018, 0.0), (0.018, 0.0), (0.014, -0.12), (-0.014, -0.12))):
                n = 7; vs = [Y(a[0] + (b_[0] - a[0]) * i / n, a[1]) for i in range(n + 1)] + [Y(d_[0] + (c_[0] - d_[0]) * i / n, d_[1]) for i in range(n + 1)]; o.bits.add(vs, [(i, n + 1 + i, n + 2 + i, i + 1) for i in range(n)], MOUTH, 0.1, 'rider')
            [o.ball(Y(0.05 * s, 0.018, 0.01), (0.03, 0.01, 0.015), CLAW, 'rider', g=1, seg=7, rings=4) for s in (1, -1)]; o.path(curve([Y(0, 0.055, 0.016), h(0, -0.14, 0.2), h(0, -0.04, 0.27), h(0, 0.09, 0.24)], 9), [0.018] * 9, TRIM_, 'rider', sides=5)
            [tg(h(0.165 * s, 0.05 * i, 0.07), ((0.32 + 0.1 * i) * s, 0.12 + 0.3 * i, 1), 0.52 - 0.1 * i, 0.12 - 0.015 * i, PLATE, 'rider', flat=0.32, rings=7, bend=V((-0.2 * s, 0.4, 0.3)), bendk=0.4, profile=lambda t: 0.8 + 0.5 * t - 1.3 * t ** 3) for s in (1, -1) for i in range(3)]
        for s, b in ((1, 'rider'), (-1, 'riderarm')):
            Q = J[s]; sh, el, ha, kn, an = Q['sh'], Q['el'], Q['ha'], Q['kn'], Q['an']
            for i in range(3): o.ball(sh + V(((0.0 + 0.085 * i) * s, 0, 0.09 - 0.07 * i)), (0.18 - 0.015 * i, 0.21 - 0.01 * i, 0.1), CLOTH if general and i != 1 else PLATE, b, turn=rot(Y_, (0.25 + 0.3 * i) * s), g=0.85 - 0.25 * i); hoop(o, sh + V(((0.05 + 0.085 * i) * s, 0, 0.09 - 0.075 * i)), (0.8 * s, 0, 0.6), 0.17 - 0.012 * i, 0.03, 0.014, TRIM_, b, 14)
            a_, c_ = el.lerp(ha, 0.02), el.lerp(ha, 0.75); lathe(o, a_, c_ - a_, [(0, 0.1), (0, 0.16), ((c_ - a_).length * 0.95, 0.125), ((c_ - a_).length * 0.95, 0.09)], PLATE, b, 10); o.ball(ha, 0.075, PLATE, b, g=0.4)
            a_, c_ = kn, kn.lerp(an, 0.95); lathe(o, a_, c_ - a_, [(0, 0.11), (-0.05, 0.165), ((c_ - a_).length, 0.14), ((c_ - a_).length, 0.1)], PLATE, 'hips', 10); o.ball(kn + V((0.03 * s, -0.06, 0.03)), (0.1, 0.09, 0.1), PLATE, 'hips', g=0.9); o.ball(an + V((0, -0.08, -0.03)), (0.09, 0.17, 0.075), PLATE, 'hips', g=0.5)
            tg(P(0.17 * s, -0.12, 0.17), (0.85 * s, -0.7, -0.15), 0.34, 0.17, PLATE, 'rider', flat=0.3, rings=5, profile=lambda t: 1 - t ** 4)
        # the tabard, breast to saddle, with the flame on it
        c = J[1]['sh'].lerp(J[-1]['sh'], 0.5); top, bot = c + V((0, -0.2, 0.0)), P(0, -0.27, 0.12); W = 0.2
        ys = lambda t: top.lerp(bot, t) + V((0, -0.05 * math.sin(math.pi * t), 0)); vs = [ys(t) + V((q * W * (0.85 + 0.25 * t), 0.09 * q * q, 0)) for t in np.linspace(0, 1, 6) for q in (-1, -0.5, 0, 0.5, 1)]; gs = [abs(q) for t in range(6) for q in (-1, -0.5, 0, 0.5, 1)]; o.bits.add(vs, [(i * 5 + j, i * 5 + 5 + j, i * 5 + 6 + j, i * 5 + 1 + j) for i in range(5) for j in range(4)], TAB, gs, 'rider')
        f = ys(0.5) + V((0, -0.02, -0.12)); general and [tg(f + V((0, 0, 0.16)), (math.sin(a), -0.05, math.cos(a)), 0.13, 0.07, TRIM_, 'rider', flat=0.4, rings=4) for a in np.linspace(0, math.tau, 8)[:-1]]; general or [tg(f + V((0.05 * q, 0, 0)), (0.45 * q, -0.05, 1), 0.28 - 0.07 * abs(q), 0.075, FLAME, 'rider', flat=0.4, rings=5) for q in (-1.4, -0.7, 0, 0.7, 1.4)]; lathe(o, P(0, 0, 0.17), (0, 0, 1), [(0, 0.17), (0, 0.27), (0.08, 0.27), (0.08, 0.17)], COATH, 'rider', 14)
        if general: a_ = P(0.0, 0.4, 0.12); b_ = V((-0.8, 0.12, -0.2)).normalized(); o.path([a_ - b_ * 0.2, a_ + b_ * 0.55], [0.03, 0.03], WOODY, 'hips', sides=7); q_ = a_ + b_ * 0.55; o.ball(q_, (0.13, 0.2, 0.12), METAL, 'hips', g=0.8, seg=4, rings=3); hoop(o, q_, (0, 1, 0), 0.12, 0.05, 0.02, TRIM_, 'hips', 12)
        hnd = J[-1]['ha']; d = V((-0.3, -0.35, 1)).normalized(); general or o.path([hnd - d * 0.75, hnd + d * 1.0], [0.03, 0.03], WOODY, 'riderarm', sides=7); general or tg(hnd + d * 0.92, d, 0.95, 0.13, METAL, 'riderarm', flat=0.22, rings=9, profile=lambda t: 0.6 + 0.9 * t if t < 0.45 else 1.0 if t < 0.8 else 5 * (1 - t))
        sd = d.cross(V((0, 1, 0))).normalized(); general or [tg(hnd + d * (1.05 + 0.2 * k), sd * -1 + d * 0.5, 0.24, 0.07, METAL, 'riderarm', flat=0.3, rings=4) for k in range(3)]; general or hoop(o, hnd + d * 0.9, d, 0.045, 0.1, 0.018, TRIM_, 'riderarm', 9)
    if wild:      # (a mustang: no tack on it)
        b = o.bits; keep = [f for f in b.faces if b.pid[f[0]] not in (CLOTH, COATH, TRIM_)]; at = {v: i for i, v in enumerate(sorted({v for f in keep for v in f}))}
        b.faces = [tuple(at[v] for v in f) for f in keep]; b.verts, b.pid, b.g, b.bone = ([x[v] for v in at] for x in (b.verts, b.pid, b.g, b.bone))
    def paint(p):
        coat = p.fur(rgb(74, 34, 14), rgb(162, 88, 44), rgb(214, 144, 92));
        if wild: coat = mix(coat * rgb(255, 225, 215), p.fur(rgb(168, 156, 144), rgb(238, 232, 224), rgb(255, 254, 250)), ss(0.5, 0.56, p.noise(1.9)))      # (a pinto's patches)
        face = np.array(tuple(H), np.float32); bl = ss(0.055, 0.04, np.abs(p.x)) * ss(H.y - 0.02, H.y - 0.1, p.y) * (p.z > 1.85) + ss(H.z - 0.36, H.z - 0.44, p.z) * (p.y < H.y - 0.25) * (p.z > 1.7); coat = mix(coat, rgb(240, 226, 210), np.clip(bl, 0, 1)); coat = mix(coat, rgb(228, 214, 198), ss(0.62, 0.5, p.z))
        rd = p.metal(rgb(80, 8, 16), rgb(214, 56, 62)); wh = p.hide(rgb(150, 140, 128), rgb(236, 230, 218), rgb(255, 252, 246), 4.0); gd = p.metal(rgb(150, 96, 24), rgb(255, 212, 110))
        if general:
            base = p.fur(rgb(96, 96, 104), rgb(186, 184, 190), rgb(232, 230, 234)); coat = mix(base, rgb(66, 64, 74), ss(1.25, 0.75, p.z) * 0.85 + ss(0.045, 0.02, np.abs(p.noise(7.0, 2, 3) - 0.5)) * 0.25 * (p.z > 1.2)) if hasattr(p, 'noise') else mix(base, rgb(66, 64, 74), ss(1.25, 0.75, p.z) * 0.85); coat = mix(coat, rgb(70, 66, 76), ss(H.z - 0.32, H.z - 0.44, p.z) * (p.y < H.y - 0.25) * (p.z > 1.7))
            st = p.metal(rgb(70, 76, 92), rgb(196, 202, 216)); bl = p.hide(rgb(16, 26, 80), rgb(40, 66, 160), rgb(96, 130, 214), 4.0); dark = p.fur(rgb(20, 18, 22), rgb(58, 54, 62), rgb(104, 98, 108))
            return p.layer(coat, ((HIDE2, p.fur(rgb(60, 58, 66), rgb(140, 136, 146), rgb(200, 196, 204))), (MANE_, dark), (FEATH, p.fur(rgb(170, 164, 160), rgb(236, 230, 224), rgb(255, 252, 248))), (CLOTH, mix(bl, gd, ss(0.12, 0.08, p.g)) * p.occ), (COATH, p.hide(rgb(50, 26, 14), rgb(140, 80, 44), rgb(196, 130, 84), 5.0) * p.occ), (CLAW, p.horn(rgb(40, 36, 40), rgb(90, 84, 90), rgb(150, 144, 150))), (PLATE, st), (TRIM_, gd), (TAB, mix(bl, gd, ss(0.75, 0.95, p.g))), (FLAME, gd), (LEG, st), (SKIN, rgb(222, 164, 130) * one(p)), (HAIR, p.fur(rgb(84, 22, 8), rgb(190, 66, 24), rgb(236, 120, 60))), (METAL, st), (WOODY, p.hide(rgb(40, 22, 14), rgb(104, 64, 42), rgb(156, 108, 78), 5.0)), (MOUTH, rgb(20, 12, 12) * one(p)), (EYE, rgb(30, 30, 40) * one(p))))
        return p.layer(coat, ((HIDE2, p.fur(rgb(64, 30, 14), rgb(138, 74, 38), rgb(190, 124, 80))), (MANE_, p.fur(rgb(18, 10, 8), rgb(56, 34, 26), rgb(110, 76, 58))), (FEATH, p.fur(rgb(160, 144, 130), rgb(236, 226, 214), rgb(255, 252, 248))), (CLOTH, mix(mix(rgb(96, 10, 14), rgb(196, 34, 34), p.g), rgb(246, 200, 96), ss(0.12, 0.08, p.g)) * p.occ), (COATH, p.hide(rgb(34, 18, 12), rgb(96, 56, 36), rgb(150, 100, 70), 5.0) * p.occ), (CLAW, p.horn(rgb(90, 76, 70), rgb(176, 158, 146), rgb(240, 230, 220))), (PLATE, rd), (TRIM_, gd), (TAB, mix(wh, gd, ss(0.75, 0.95, p.g))), (FLAME, rgb(214, 34, 24) * one(p)), (LEG, p.metal(rgb(44, 16, 20), rgb(140, 52, 54))), (SKIN, rgb(222, 164, 130) * one(p)), (HAIR, rgb(90, 50, 30) * one(p)), (METAL, p.metal(rgb(70, 56, 52), rgb(206, 190, 180))), (WOODY, p.hide(rgb(40, 22, 14), rgb(104, 64, 42), rgb(156, 108, 78), 5.0)), (MOUTH, rgb(20, 12, 12) * one(p)), (EYE, rgb(24, 16, 16) * one(p))))
    o.paint(paint, glow=(), strength=0); R = [('legf', 1, 0), ('toef', -0.6, 0.14), ('legb', -1, 0), ('toeb', 0.6, 0.14)]
    crawler(o, R, ['tail'], idle=1.5, swing=30, bob=0.06, fall=1.0, lie=0, roll=62, spread=0, rear=24, lunge=0.45, sway=1.5, tamp=9)
    if rider and not general: OB.key('Bite', lambda t: {'riderarm': (X_, -58 * float(ss(0.0, 0.3, t)) + 118 * float(ss(0.3, 0.46, t)) - 60 * float(ss(0.55, 1, t))), 'rider': (X_, 16 * float(ss(0.28, 0.45, t)) - 16 * float(ss(0.55, 1, t)))}, 1); OB.key('Idle', lambda t: {'riderarm': (X_, 5 * S(t)), 'rider': (X_, 2 * S(t, 1, 0.2))}); OB.key('Run', lambda t: {'riderarm': (X_, 9 * S(t, 2)), 'rider': (X_, 8 + 3 * S(t, 2))}, 1)
FORMS.update(havenhorse=lambda: horse('havenhorse', False), mustang=lambda: horse('mustang', False, True), scarletcaptain=lambda: horse('scarletcaptain', True), folk_jonathan_human=lambda: horse('folk_jonathan_human', True))


if __name__ == '__main__':      # (the clips are keyed before the export, so finish() waits for them)
    done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k)); FORMS[sys.argv[-1]](); N.finish = fin; [fin(*a, **k) for a, k in done]
