# The camps' machines looked at again beside WoW's own (Steve, 2026-12-28: "a lot are missing a lot of detail"), each of which had been drawn
# as another machine in a new coat (parts: botkit.py; rigs: ulduarbots.py):
#
#   sentrybot      Sentry-bot 57-K: a red glass dome with a grey cap, a column of fire in it, an orange chevron for a breast, two green goggles of
#                  different sizes between its legs, a flared horn for each hand, chevroned boots on round studded tracks
#   defendotank    Defendo-tank 66D: a boxy orange cab with a grille and two headlamps, a smaller one on it, a fat steel flue with an orange cap,
#                  perforated tubes behind; the Arachnopod's six legs, their bolts red
#   collectatron   55-D Collect-a-tron: the scrapyard walker in olive and bone, tall dark fins, lamps on its shoulders, a hammer and a clamp
#   mechalaborer   the Mechagnome Laborer: a bald riveted brass head with a seamed face and curled ears, a bib of plate with a lamp in it,
#                  lines of yellow light at shoulder, thigh and knee, hands as big as his head
#
#   python scripts/blender/campbots.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: models branch.)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ulduarbots import *
from ulduarbots import FORMS as _B
import ulduarbots as UB
from ulduarfolk import curve_, pipe, slab, sym, bh
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
GLASS = CLOTH
def glassy(ids):      # parts drawn half see-through (`_clear`: src/ui/models.ts)
    mats = K.materials; K.materials = lambda f, parts, tex, kinds: mats(f, parts, tex, {k: (([i for i in v[0] if i not in ids], *v[1:]) if not k else v) for k, v in kinds.items()} | {'_clear': (list(ids), 0, 0.5)})


@form
def sentrybot():
    m = bare('Sentrybot', leg=1.35, sh=0.56, arm=1.4, w=1.1, wide=1.9, spine=1.0); HP, CH = m.HP, m.CH; y = CH.y; z = HP.z
    box((0, y, z + 0.02), (0.5, 0.42, 0.26), DARK, 'hips', 0.06); [lamp((q * 0.17, y - 0.33, z + 0.04 + d), (0.06 * q, -1, 0), r_, 'hips') for q, r_, d in ((-1, 0.165, 0.0), (1, 0.115, 0.05))]; drum((0.02, y - 0.24, z - 0.1), (0.02, y - 0.42, z - 0.12), 0.07, 0.085, BRASS, 'hips', 7, hollow=True); [drum((0.3 * q, y - 0.1, z + 0.08), (0.44 * q, y - 0.16, z + 0.08), 0.1, 0.12, TRIM, 'hips', 8, hollow=True) for q in (-1, 1)]
    K.lathe(m.bits, V((0, y, z + 0.14)), V((0, 0, 1)), [(0, 0), (0, 0.3), (0.16, 0.5), (0.36, 0.56), (0.42, 0.5), (0.42, 0)], HULL, 'chest', sides=8); rivets((0, y, z + 0.47), (0, 0, 1), 0.55, 10, 'chest', 0.028, 0.3)
    b0 = z + 0.36; slab(m, sym([(0, b0 - 0.1), (0.2, b0 - 0.06), (0.52, b0 - 0.02), (0.52, b0 + 0.12), (0.0, b0 + 0.5)]), y - 0.62, y - 0.4, HULL, 'chest', 0.9); slab(m, sym([(0, b0 + 0.02), (0.4, b0 + 0.02), (0.36, b0 + 0.08), (0.0, b0 + 0.36)]), y - 0.68, y - 0.58, TRIM, 'chest', 0.9); slab(m, sym([(0, b0 + 0.02), (0.24, b0 + 0.02), (0.23, b0 + 0.06), (0.0, b0 + 0.24)]), y - 0.72, y - 0.64, STEEL, 'chest', 0.85)
    t = z + 0.54; K.lathe(m.bits, V((0, y, t)), V((0, 0, 1)), [(0, 0), (0, 0.4), (0.5, 0.4), (0.68, 0.32), (0.74, 0.2), (0.74, 0)], GLASS, 'chest', sides=10); drum((0, y, t), (0, y, t + 0.7), 0.17, 0.13, FIRE, 'chest', 8); [drum((0, y, t + q), (0, y, t + q + 0.07), 0.23, 0.23, TRIM, 'chest', 8) for q in (0.08, 0.5)]; [spike((0.26 * math.cos(a), y + 0.26 * math.sin(a), t), (0.33 * math.cos(a), y + 0.33 * math.sin(a), t + 0.46), 0.1, FIRE, 'chest', 5) for a in (0.7, 2.44, 3.84, 5.58)]
    drum((0, y, t + 0.7), (0, y, t + 0.8), 0.3, 0.3, STEEL, 'head', 8, 0.2); drum((0, y, t + 0.78), (0, y, t + 0.88), 0.14, 0.12, DARK, 'head', 8); [box((0.25 * math.cos(a), y + 0.25 * math.sin(a), t + 0.84), (0.17, 0.12, 0.13), STEEL, 'head', 0.03, rot=Q4(V((0, 0, 1)), a + math.pi / 2)) for a in [TAU * (i + 0.5) / 5 for i in range(5)]]
    for s, x in SIDES:
        ua, ue = seg('upperarm', x); la, le = seg('lowerarm', x); ha, he = seg('hand', x); D = V((s, 0, 0)); uo, lo, n = f'upperarm.{x}', f'lowerarm.{x}', f'hand.{x}'
        drum(ua - D * 0.3, ua, 0.07, 0.07, DARK, 'chest', 7); box(ua + V((0.04 * s, -0.02, 0.08)), (0.26, 0.32, 0.26), HULL, uo, 0.05, (0.8, 0.85)); box(ua + V((0.04 * s, -0.19, 0.08)), (0.17, 0.05, 0.14), TRIM, uo, 0.02); drum(ua + V((0, 0.05, 0)), la, 0.06, 0.06, STEEL, uo, 8); drum(ua + V((0, -0.08, -0.05)), la + V((0, -0.06, 0)), 0.035, 0.035, PIPE, uo, 6); [drum(ua.lerp(la, q), ua.lerp(la, q + 0.09), 0.1, 0.1, DARK, uo, 8) for q in (0.45, 0.65)]
        ball(la, 0.115, STEEL, lo); drum(la, le, 0.08, 0.1, DARK, lo, 8); drum(la.lerp(le, 0.35), la.lerp(le, 0.75), 0.13, 0.15, STEEL, lo, 7); ball(ha.lerp(he, 0.5), 0.15, STEEL, n, 9, 7); c = ha.lerp(he, 0.75)
        drum(c + V((0, 0.12, 0)), c + V((0, -0.14, 0)), 0.1, 0.13, STEEL, n, 6); K.lathe(m.bits, c + V((0, -0.08, 0)), V((0.15 * s, -1, 0)), [(0, 0), (0, 0.15), (0.12, 0.24), (0.36, 0.45), (0.42, 0.47), (0.42, 0.41), (0.2, 0.2), (0.14, 0)], BRASS, n, sides=6); drum(c + V((0.02 * s, -0.2, 0)), c + V((0.05 * s, -0.4, 0)), 0.07, 0.05, DARK, n, 6)
        u0, u1 = seg('upperleg', x); l0 = bh(f'lowerleg.{x}'); f = bh(f'foot.{x}'); g = f'lowerleg.{x}'; ft = f'foot.{x}'; drum(u0, l0, 0.1, 0.1, STEEL, f'upperleg.{x}', 8); ball(l0, 0.13, BRASS, g); drum(l0, V((f.x, f.y, 0.3)), 0.09, 0.12, DARK, g, 8)
        drum((f.x, f.y - 0.06, 0.0), (f.x, f.y - 0.06, 0.19), 0.33, 0.33, DARK, ft, 14, 0.12); [ball((f.x + 0.33 * math.sin(a), f.y - 0.06 - 0.33 * math.cos(a), 0.095), 0.03, STEEL, ft, 6, 4) for a in [TAU * i / 12 for i in range(12)]]
        K.lathe(m.bits, V((f.x, f.y - 0.06, 0.17)), V((0, 0.12, 1)), [(0, 0), (0, 0.31), (0.12, 0.28), (0.24, 0.18), (0.26, 0)], HULL, ft, sides=8); slab(m, [(f.x + a, b_) for a, b_ in ((-0.25, 0.17), (0.25, 0.17), (0.25, 0.25), (0, 0.42), (-0.25, 0.25))], f.y - 0.42, f.y - 0.25, HULL, ft, 0.9); slab(m, [(f.x + a, b_) for a, b_ in ((-0.16, 0.19), (0.16, 0.19), (0.16, 0.23), (0, 0.34), (-0.16, 0.23))], f.y - 0.46, f.y - 0.38, TRIM, ft, 0.85)
    glassy([GLASS]); done(m, dict(hull=((124, 58, 8), (222, 142, 32), (254, 212, 100)), steel=((36, 36, 36), (104, 106, 100), (186, 188, 176)), trim=((130, 76, 10), (232, 166, 40), (255, 226, 120)), trim2=((92, 22, 10), (188, 62, 30), (242, 126, 74)), lamp=(96, 235, 0), fire=(255, 60, 30), cloth=((150, 10, 10), (240, 40, 30), (255, 130, 110))), k=0.92)


@form
def defendotank():
    def hull():
        H, d = 'hips', 'driver'; box((0, 0.0, 0.98), (1.02, 1.1, 0.36), TRIM, H, 0.1, (1.12, 1.1)); box((0, 0.0, 1.38), (1.2, 1.26, 0.5), HULL, H, 0.13, (0.86, 0.86)); drum((0, 0, 0.62), (0, 0, 0.84), 0.34, 0.44, STEEL, H, 8)
        box((0, -0.63, 1.4), (0.84, 0.08, 0.3), BRASS, H, 0.03); [box((0, -0.68, 1.32 + 0.08 * i), (0.62, 0.05, 0.04), DARK, H, 0.01) for i in range(3)]; box((0, -0.6, 1.02), (0.5, 0.1, 0.2), HULL, H, 0.03); gon((0, -0.7, 0.86), (0, -1, 0), 0.15, 0.14, STEEL, H, 6, TRIM)
        for s in (1, -1):
            lamp((0.48 * s, -0.66, 1.52), (0.05 * s, -1, 0.05), 0.12, H); box((0.6 * s, 0.05, 1.32), (0.07, 0.62, 0.4), STEEL, H, 0.03); box((0.64 * s, 0.05, 1.36), (0.05, 0.44, 0.22), DARK, H, 0.02); [ball((0.56 * s, -0.5 + 0.33 * i, 1.12), 0.035, STEEL, H, 6, 4) for i in range(4)]; box((0.3 * s, -0.63, 1.17), (0.16, 0.07, 0.1), BRASS, H, 0.02)
        box((0, 0.1, 1.78), (0.64, 0.6, 0.36), HULL, H, 0.1, (0.7, 0.75)); box((0, -0.17, 1.82), (0.36, 0.09, 0.05), DARK, H, 0.01); box((0, -0.18, 1.72), (0.4, 0.08, 0.06), BRASS, H, 0.015); drum((0, 0.12, 1.93), (0, 0.12, 2.0), 0.22, 0.22, BRASS, H, 8)
        K.lathe(B.P, V((0, 0.12, 1.98)), V((0, 0, 1)), [(0, 0), (0, 0.15), (0.12, 0.2), (0.32, 0.27), (0.48, 0.26), (0.66, 0.17), (0.72, 0.17), (0.72, 0)], PIPE, d, sides=10); drum((0, 0.12, 2.66), (0, 0.12, 2.84), 0.24, 0.25, HULL, d, 6, 0.12, hollow=True); [drum((0, 0.12, q), (0, 0.12, q + 0.05), r_, r_, STEEL, d, 10) for q, r_ in ((2.1, 0.225), (2.42, 0.275))]
        for x, y0, a in ((0.3, 0.42, 0.25), (0.52, 0.34, 0.42), (-0.32, 0.46, -0.2)): B.pipe((x, y0, 1.45), (x + a, y0 + 0.42, 2.06), 0.13, H)
        drum((-0.6, 0.3, 1.5), (-0.68, 0.34, 1.86), 0.05, 0.05, STEEL, H, 7); drum((-0.68, 0.34, 1.84), (-0.68, 0.24, 2.0), 0.07, 0.08, HULL, H, 7, hollow=True)
        c = V((-0.42, -0.5, 0.86)); drum(c, c + V((-0.05, -0.34, 0)), 0.13, 0.13, DARK, H, 8); drum(c + V((-0.05, -0.32, 0)), c + V((-0.08, -0.74, 0.0)), 0.075, 0.085, PIPE, H, 8, hollow=True)
    UB.arachnobot(hull, dict(hull=((128, 44, 6), (222, 116, 24), (254, 194, 88)), steel=((62, 66, 68), (142, 148, 146), (222, 226, 218)), lamp=(255, 246, 170), trim=((136, 66, 6), (236, 146, 28), (255, 208, 96)), trim2=((104, 24, 12), (196, 62, 34), (240, 124, 84))))


@form
def collectatron(): UB.compactbot(True)


@form
def mechalaborer():
    m = bare('Mechalaborer', leg=1.3, sh=0.36, arm=1.2, w=0.95, wide=1.45, spine=0.9); HP, CH, HD = m.HP, m.CH, m.HD; y, z = CH.y, CH.z; c = V((0, y, 0))
    # the trunk: a plated barrel, a bib edged in dark steel with a lamp in it, bands and rivets, a wedge of plate at the hips
    K.lathe(m.bits, c + V((0, 0, HP.z + 0.08)), V((0, 0, 1)), [(0, 0), (0, 0.23), (0.14, 0.26), (z - HP.z - 0.04, 0.33), (z - HP.z + 0.12, 0.29), (z - HP.z + 0.18, 0.14), (z - HP.z + 0.18, 0)], HULL, 'chest', sides=10); drum(c + V((0, 0, HP.z + 0.14)), c + V((0, 0, HP.z + 0.2)), 0.285, 0.285, STEEL, 'chest', 10); rivets(c + V((0, 0, HP.z + 0.17)), (0, 0, 1), 0.285, 10, 'chest', 0.018, 0.3)
    slab(m, sym([(0, z - 0.17), (0.15, z - 0.13), (0.23, z + 0.02), (0.22, z + 0.2), (0, z + 0.24)]), y - 0.36, y - 0.2, STEEL, 'chest', 0.92); slab(m, sym([(0, z - 0.11), (0.1, z - 0.08), (0.165, z + 0.03), (0.16, z + 0.17), (0, z + 0.2)]), y - 0.4, y - 0.3, HULL, 'chest', 0.9); lamp((0, y - 0.4, z + 0.05), (0, -1, 0.05), 0.062, 'chest'); [ball((q * 0.19, y - 0.37, z + e), 0.02, BRASS, 'chest', 6, 4) for q in (-1, 1) for e in (0.14, 0.0)]
    slab(m, sym([(0, HP.z - 0.16), (0.1, HP.z - 0.08), (0.27, HP.z + 0.09), (0.26, HP.z + 0.16), (0, HP.z + 0.13)]), y - 0.27, y + 0.22, HULL, 'hips', 0.88); slab(m, sym([(0, HP.z - 0.1), (0.13, HP.z + 0.07), (0, HP.z + 0.1)]), y - 0.31, y - 0.22, STEEL, 'hips', 0.85); ball((0, y - 0.32, HP.z + 0.04), 0.025, BRASS, 'hips', 6, 4)
    # the head: a round skull, a riveted band over its crown, a brow line, seams down the cheeks, a wedge of a nose, plain lips, a lamp in the forehead
    h = V((0, HD.y - 0.02, HD.z + 0.3)); R_ = 0.31; drum(h + V((0, 0.02, -0.4)), h + V((0, 0.02, -0.2)), 0.11, 0.12, DARK, 'head', 9); ball(h, (R_, R_ * 0.95, R_), HULL, 'head', 18, 13); on = lambda a, e, k=1.0: h + V((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e) * 0.95, math.sin(e))) * R_ * k
    for i in range(9): e = 0.62 + i * 0.27; p = V((0, -math.cos(e) * 0.95, math.sin(e))); box(h + p * R_ * 1.005, (0.1, 0.09, 0.035), STEEL, 'head', 0.01, rot=V((0, 0, 1)).rotation_difference(p.normalized())); i % 2 and [ball(h + p * R_ * 1.06 + V((0.032 * q, 0, 0)), 0.013, BRASS, 'head', 5, 3) for q in (-1, 1)]
    for a in np.linspace(-1.5, 1.5, 13): p = on(a, 0.3, 1.0); box(p, (0.085, 0.035, 0.045), STEEL, 'head', 0.01, rot=Q4(V((0, 0, 1)), a))
    lamp(on(0, 0.62, 1.03), on(0, 0.62) - h, 0.05, 'head'); box(on(0, -0.12, 1.02), (0.075, 0.09, 0.17), HULL, 'head', 0.02, (0.5, 0.5)); [box(on(0, -0.52 - 0.12 * i, 1.0), (0.15 - 0.03 * i, 0.05, 0.026), STEEL if i else HULL, 'head', 0.008) for i in range(2)]; box(on(0, -0.86, 0.98), (0.12, 0.07, 0.05), HULL, 'head', 0.02)
    for s, x in SIDES:
        e_ = on(0.42 * s, 0.05, 0.99); drum(e_ - (e_ - h).normalized() * 0.03, e_ + (e_ - h).normalized() * 0.015, 0.075, 0.07, DARK, 'head', 10); ball(e_, (0.058, 0.03, 0.05), LAMP, 'head', g=1); o_ = [on(a * s, e, 1.004) for a, e in ((0.75, -0.02), (0.62, -0.28), (0.78, -0.45), (0.6, -0.72), (0.34, -0.8))]; pipe(m, o_, lambda t: 0.009, DARK, 'head', sides=5); pipe(m, [on(a * s, e, 1.004) for a, e in ((0.8, 0.5), (0.8, 0.85), (0.5, 1.1))], lambda t: 0.009, DARK, 'head', sides=5)
        ec = h + V((0.32 * s, 0.03, 0)); pipe(m, [ec + V((0.03 * s * (1 - i / 16), math.cos(a) * r_, math.sin(a) * r_)) for i in range(17) for a, r_ in [(0.8 + i * 0.52, 0.115 - 0.0058 * i)]], lambda t: 0.034 * (1 - 0.35 * t), HULL, 'head', sides=6); drum(h + V((0.27 * s, 0.03, 0)), ec, 0.08, 0.07, STEEL, 'head', 8)
        ua, ue = seg('upperarm', x); la, le = seg('lowerarm', x); ha, he = seg('hand', x); D = V((s, 0, 0)); uo, lo, n = f'upperarm.{x}', f'lowerarm.{x}', f'hand.{x}'
        box(ua + V((0.03 * s, 0, 0.03)), (0.22, 0.27, 0.25), HULL, uo, 0.05, (0.86, 0.86)); box(ua + V((0.15 * s, 0, 0.02)), (0.028, 0.285, 0.265), LAMP, uo, 0.008); [ball(ua + V((0.03 * s, -0.135, 0.03 + 0.06 * q)), 0.018, BRASS, uo, 5, 3) for q in (-1, 1)]; drum(ua + D * 0.15, la, 0.075, 0.07, DARK, uo, 8); drum(ua.lerp(la, 0.62), ua.lerp(la, 0.78), 0.1, 0.1, STEEL, uo, 8)
        drum(la, le, 0.09, 0.11, DARK, lo, 8); drum(la + D * 0.02, la.lerp(le, 0.42), 0.14, 0.15, HULL, lo, 8, 0.15); drum(la.lerp(le, 0.52), le + D * 0.03, 0.17, 0.15, STEEL, lo, 6, 0.14); [ball(la.lerp(le, 0.76) + V((0, 0.142 * math.cos(a), 0.142 * math.sin(a))), 0.024, BRASS, lo, 6, 4) for a in (0.5, 1.57, 2.6, 3.7, 4.7, 5.8)]
        b0 = ha.lerp(he, 0.3); box(b0 + D * 0.03, (0.17, 0.23, 0.11), HULL, n, 0.03)
        for q in range(4): p0 = b0 + V((0.11 * s, 0.085 - 0.057 * q, 0.01)); p1 = p0 + V((0.13 * s, 0, -0.02)); p2 = p1 + V((0.09 * s, 0, -0.07)); drum(p0, p1, 0.034, 0.032, STEEL, n, 6); ball(p1, 0.036, BRASS, n, 6, 4); drum(p1, p2, 0.032, 0.022, STEEL, n, 6)
        p0 = b0 + V((0.0, -0.13, 0)); drum(p0, p0 + V((0.09 * s, -0.09, -0.03)), 0.036, 0.034, STEEL, n, 6); drum(p0 + V((0.09 * s, -0.09, -0.03)), p0 + V((0.18 * s, -0.1, -0.06)), 0.034, 0.022, STEEL, n, 6)
        u0, u1 = seg('upperleg', x); l0 = bh(f'lowerleg.{x}'); f = bh(f'foot.{x}'); g = f'lowerleg.{x}'; ul = f'upperleg.{x}'; drum(u0 + V((0, 0, 0.03)), l0, 0.14, 0.115, HULL, ul, 8); mid = u0.lerp(l0, 0.5); [box(mid + V((0.075 * q, -0.125, 0.0)), (0.026, 0.03, abs(u0.z - l0.z) * 0.8), LAMP, ul, 0.006, rot=Q4(V((0, 1, 0)), 0.18 * q)) for q in (s,)]
        k0 = l0.z; K.lathe(m.bits, V((l0.x, l0.y, k0 + 0.09)), V((0, 0, -1)), [(0, 0), (0, 0.14), (0.05, 0.175), (0.15, 0.2), (0.16, 0)], STEEL, g, sides=8); K.lathe(m.bits, V((l0.x, l0.y, k0 - 0.065)), V((0, 0, -1)), [(0, 0), (0, 0.185), (0.028, 0.185), (0.028, 0)], LAMP, g, sides=8); drum((l0.x, l0.y, k0 - 0.09), (f.x, f.y, 0.12), 0.165, 0.15, HULL, g, 8, 0.12); box((l0.x, l0.y - 0.17, k0 + 0.0), (0.12, 0.06, 0.12), HULL, g, 0.02, (0.6, 1)); [ball((l0.x + 0.09 * q, l0.y - 0.15, k0 - 0.15), 0.02, BRASS, g, 5, 3) for q in (-1, 1)]
        slab(m, [(f.x + a, b_) for a, b_ in ((-0.16, 0.0), (0.16, 0.0), (0.15, 0.1), (0.07, 0.19), (-0.07, 0.19), (-0.15, 0.1))], f.y - 0.22, f.y + 0.14, STEEL, f'foot.{x}', 0.92); slab(m, [(f.x + a, b_) for a, b_ in ((-0.12, 0.0), (0.12, 0.0), (0.1, 0.09), (0, 0.14), (-0.1, 0.09))], f.y - 0.36, f.y - 0.18, HULL, f'foot.{x}', 0.7)
    done(m, dict(hull=((44, 46, 26), (128, 130, 84), (214, 214, 156)), steel=((34, 30, 20), (92, 82, 56), (162, 148, 108)), trim=((70, 62, 30), (158, 140, 80), (228, 212, 150)), lamp=(255, 220, 60)), k=0.94)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
