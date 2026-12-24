# Malygos's own, in the Eye of Eternity (templefolk.py's kit; the spark on a rig of its own, outfliers.py's Own):
#
#   nexuslord       a mage of the blue flight: a stiff three-pointed collar taller than her head, blue bodice worked in gold, copper-edged
#                   shoulders, a grey skirt with a blue panel up the front between red and cream stripes, a long cloak, a jagged sword of
#                   violet crystal
#   eternityscion   the men in the same dress: red hair, a short beard and two braids bound in leather, shoulders broader and barbed, a
#                   steel staff with ice alight on its end
#   powerspark      a knot of blue-white light with streams of it wheeling round
#
#   python scripts/blender/eternity.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from templefolk import *
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
CLOAKED, CUFF = 28, 31


def regalia(name, lady):
    q = dict(female=True, more=trunk, leg=3.0, sh=0.21, arm=1.35, w=0.78, ak=0.62, hk=0.82, waist=0.84, body_ratio=0.1) if lady else dict(more=trunk, leg=2.9, sh=0.3, arm=1.4, w=0.98, ak=0.84, hk=1.05, waist=0.94, body_ratio=0.1)
    m = robed(name, **q); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; k = 1.0 if lady else 1.25
    if lady: visage(m, 1.05, female=True, brow=0.6, jaw=0.78, eye=(0.02, 0.008, 0.011))
    else: visage(m, 1.12, brow=1.0, jaw=1.15, eye=(0.019, 0.009, 0.012), nose=1.1)
    hp = m.hp; ears(m)
    if lady: mane(m, 0.12, 0.055, n=11, a0=1.15, cap=(0.142, 0.152, 0.142)); tg(hp(0.06, -0.09, 0.19), (-0.9, -0.35, -0.55), 0.2, 0.07, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=0.7)
    else:
        mane(m, 0.36, 0.06, n=12, a0=1.0, cap=(0.146, 0.158, 0.146)); beard(m, 0.11, 0.045, rows=2)
        for s in (1, -1):
            P = [hp(0.13 * s, -0.04, -0.04), hp(0.16 * s, -0.14, -0.2), hp(0.16 * s, -0.21, -0.38), hp(0.155 * s, -0.24, -0.58)]; pipe(m, [curve_(P, i / 13) for i in range(14)], lambda t: 0.05 * (1 + 0.12 * math.sin(t * 24)), HAIR, 'chest', sides=8); [ring(m.bits, curve_(P, t), V((0, -0.15, -1)), 0.045, 0.09, 0.02, LEATHER, 'chest', sides=10) for t in (0.45, 0.66)]
    # the collar: a middle leaf square at the top and a horn-shaped one each side, standing off his shoulders behind the head
    cx, cy, cz = m.HC; Y = cy + 0.17
    slab(m, sym([(0.0, cz - 0.2), (0.13, cz - 0.2), (0.155, cz + 0.12), (0.19, cz + 0.42), (0.09, cz + 0.36), (0.0, cz + 0.37)]), Y + 0.03, Y, CLOTH + 30, 'chest', 0.9, 1.0)
    for s in (1, -1): slab(m, [(s * a, cz + z) for a, z in ((0.1, -0.24), (0.26, -0.18), (0.31, 0.06), (0.4, 0.3), (0.56, 0.52), (0.3, 0.34), (0.18, 0.08))][::s], Y - 0.02, Y - 0.05, CLOTH + 30, 'chest', 0.9, 1.0)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); fl = lambda P: [(s * (abs(u.x) + a * k), u.z + b_ * k) for a, b_ in P][::s]
        slab(m, fl([(-0.12, 0.1), (-0.08, 0.24), (0.1, 0.24), (0.36, 0.28), (0.28, 0.12), (0.32, 0.02), (0.12, 0.0)]), -0.17, 0.17, PLATE, f'upperarm.{x}', 0.8, 0.4)
        slab(m, fl([(-0.1, 0.2), (-0.05, 0.36), (0.12, 0.28), (0.3, 0.36), (0.22, 0.2)]), -0.12, 0.12, PLATE, f'upperarm.{x}', 0.78, 0.4)
        rings(m, f'upperarm.{x}', (0.62,), 0.02, 0.16, 0.022, TRIM); m.cuff(f'lowerarm.{x}', 0.12, 1.0, 0.03, 0.075, CUFF, sides=14, th=0.03); rings(m, f'lowerarm.{x}', (0.13, 0.97), 0.06, 0.035, 0.022, METAL); h = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.3)
    m.skirt(HP.z + 0.15, 0.03, 0.25 if lady else 0.29, 0.5 if lady else 0.54, CLOTH, wave=0.03, folds=8, legs=0.5, ry=1.0, n=32, rows=8); m.belt(0.16, 0.11, METAL, th=0.03); f = m.front(0, HP.z + 0.16) or HP; tg(f + V((0, -0.04, 0.07)), (0, -0.1, -1), 0.24, 0.12, METAL, 'hips', flat=0.35, rings=5); m.ball(f + V((0, -0.055, 0.02)), (0.04, 0.025, 0.04), GEM, 'hips', g=1)
    b_ = [V((0, 0.2 + 0.2 * t, CH.z + 0.18 - (CH.z + 0.02) * t)) for t in np.linspace(0, 1, 8)]; N.panel(m.bits, b_, 0.22 * k, 0.02, CLOAKED, ['chest'] * 2 + ['spine'] * 2 + ['hips'] * 4, taper=-0.35)
    if lady:
        hl = m.staff(-0.2, 0.14, 0.022, LEATHER); B = [(-0.16, 0.16, 0.14), (-0.05, 0.06, 0.2), (-0.07, 0.06, 0.34), (-0.05, 0.1, 0.5), (-0.1, 0.07, 0.66), (-0.06, 0.12, 0.82), (-0.13, 0.08, 0.98), (-0.06, 0.15, 1.12), (0.0, 0.1, 1.26), (0.09, 0.1, 1.44)]; m.blade(hl, [(a * 1.1, c * 1.1, y * 1.12) for a, c, y in B], GLOW, th=0.045)
        for a, y, d in ((0.12, 0.16, (1, 1.2)), (-0.12, 0.16, (-1, -0.6)), (-0.1, 1.08, (-0.7, 1.0)), (0.1, 0.92, (0.8, 0.9))): p = hl(a, y, 0); tg(p, hl(a + d[0], y + d[1], 0) - p, 0.24, 0.07, GLOW, 'hand.r', flat=0.4, rings=4)
    else: hl = m.staff(-0.55, 0.62, 0.026, STEEL_); [ring(m.bits, hl(0, y, 0), hl(0, y + 1, 0) - hl(0, y, 0), 0.02, 0.05, 0.02, LEATHER, 'hand.r', sides=10) for y in (-0.3, 0.2, 0.34, 0.48)]; c = hl(0, 0.76, 0); d = hl(0, 1.76, 0) - c; K.lathe(m.bits, hl(0, 0.55, 0), d, [(0, 0.03), (0.08, 0.06), (0.17, 0.09), (0.24, 0.06)], STEEL_, 'hand.r', sides=10); m.ball(hl(0, 0.84, 0), 0.085, GLOW, 'hand.r', g=0.8, seg=12); [tg(hl(0, 0.84, 0), d + V(o), 0.2, 0.05, GLOW, 'hand.r', rings=4) for o in ((0, 0, 0.1), (0.5, 0.2, 0), (-0.5, -0.2, 0.1))]
    def paint(b):
        sk = C3(b, PALE if lady else ((130, 78, 56), (222, 160, 126), (250, 208, 176)), 6.0); bl = C3(b, ((8, 14, 60), (28, 44, 140), (70, 96, 204)), 4.0); gy = C3(b, ((30, 28, 40), (84, 80, 98), (138, 134, 156)), 4.0); cop = MT(b, (130, 70, 50), (248, 196, 156)); lil = C3(b, ((46, 50, 120), (112, 124, 206), (178, 188, 246)), 4.0); red = rgb(140, 14, 18) * b.occ; crm = rgb(246, 220, 196) * b.occ; gd = MT(b, (130, 78, 10), (250, 206, 84))
        a = np.arctan2(b.x, -b.y); A = np.abs(a); skt = np.where(A < 0.55, C3(b, ((26, 26, 80), (62, 62, 148), (110, 110, 196))), gy); scr = np.abs(np.sin(b.ax * 16 + 1.1 * np.sin(b.z * 15)) * np.cos(b.z * 13)); skt = mix(skt, cop, ss(0.16, 0.05, scr) * (A < 0.5) * ss(HP.z * 0.42, HP.z * 0.6, b.z)); skt = np.where((A > 0.55) & (A < 0.63), crm, np.where((A >= 0.63) & (A < 0.8), red, np.where((A >= 0.8) & (A < 0.9), crm, skt))); skt = mix(skt, cop, ss(0.09, 0.07, np.abs(b.z)) * 0.9)
        nk = CH.z + 0.1; body = np.where(b.z > HD.z - 0.01, sk, bl); st = np.abs(np.mod(b.z * 9 + 1.6 * np.abs(b.x) * 9 * 0.35, 1) - 0.5); body = mix(body, gd, ss(0.16, 0.08, st) * ss(0.13, 0.09, b.ax + 0.35 * np.abs(b.z - CH.z)) * (b.front > 0.1) * (b.z < HD.z - 0.03)); body = np.where(b.ax > abs(bh('hand.l').x) - 0.03, C3(b, ((30, 26, 66), (70, 62, 130), (120, 112, 184))), body)
        ed = ss(0.8, 0.62, b.g) * (b.front > -0.55); pl = mix(lil, cop, ed); pl = mix(pl, cop, ss(0.14, 0.05, np.abs(np.sin(b.ax * 24) * np.cos(b.z * 22))) * 0.45); col_ = mix(gy * 0.75, crm, ss(0.86, 0.97, b.g) * (b.front > -0.55))
        return b.layer(body, ((LEGS, bl), (HEAD, facepaint(b, m, sk, rgb(60, 36, 34) if lady else rgb(150, 70, 24), rgb(180, 40, 44) if lady else rgb(180, 100, 80))), (HAIR, HR3(b, ((22, 10, 12), (64, 34, 34), (120, 76, 70)) if lady else ((110, 38, 6), (208, 98, 22), (252, 170, 70)))), (CLOTH, skt), (CLOTH + 30, col_), (CLOAKED, mix(gy * 0.6, gd, ss(0.16, 0.19, np.abs(b.x) / k - 0.0) * 0.8)), (PLATE, pl), (CUFF, mix(lil, cop, ss(0.2, 0.06, np.abs(np.sin(b.ax * 30) * np.cos(b.z * 34 + b.y * 30))) * 0.7)), (METAL, cop), (TRIM, gd), (LEATHER, rgb(74, 58, 62) * b.occ), (STEEL_, MT(b, (120, 130, 160), (244, 248, 255))), (GEM, rgb(80, 150, 240) * one(b)),
            (GLOW, mix(rgb(150, 50, 220), rgb(255, 190, 255), ss(0.4, 1, b.g)) if lady else mix(rgb(60, 140, 240), rgb(230, 250, 255), b.g)), (EYE, (rgb(40, 60, 90) if lady else rgb(60, 80, 90)) * one(b))))
    m.paint(FORM, paint, glow=[GLOW, GEM], strength=0.6)
STEEL_ = 29
@form
def nexuslord(): regalia('Nexuslord', True)
@form
def eternityscion(): regalia('Eternityscion', False)


@form
def powerspark():
    import outfliers as OF; from outfliers import Own, merge, sm; OF.OUT = OUT; done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k))
    C = V((0, 0, 1.25)); B = [('hips', C - V((0, 0, 0.3)), C, 'root'), ('head', C, C + V((0, 0, 0.4)), 'hips'), ('ringa', C + V((0, 0.05, 0)), C + V((0, 0.5, 0)), 'hips'), ('ringb', C + V((0, 0.02, 0.02)), C + V((0, 0.4, 0.2)), 'hips')]
    def flesh(bl, tb): bl(C, 0.13, 1.0, 0.9, 1.0)
    o = Own('powerspark', B, flesh, soft=['head'], pos=0.1, voxel=0.03, ratio=0.12, ao=0.3)
    def arm(a0, r0, r1, turn, w, bone, pid, tilt, n=14):      # a stream of light, wheeling out from the middle and thinning
        e1 = V((1, 0, 0)); e2 = V((0, -math.sin(tilt), math.cos(tilt))); Q = [C + (e1 * math.cos(a0 + turn * t) + e2 * math.sin(a0 + turn * t)) * (r0 + (r1 - r0) * t) for t in np.linspace(0, 1, n)]; o.path(Q, [w * (0.35 + 0.9 * math.sin(math.pi * min(1, 0.25 + 0.8 * i / (n - 1)))) * (1 - 0.9 * (i / (n - 1)) ** 3) for i in range(n)], pid, bone, sides=5, flat=0.5, n0=(0, 1, 0))
    for i in range(5): arm(math.tau * i / 5, 0.24, 0.72, 2.3, 0.07, 'ringa', METAL, 0.12); arm(math.tau * i / 5 + 0.6, 0.18, 0.48, 1.9, 0.045, 'ringa', GLOW, 0.12)
    for i in range(3): arm(math.tau * i / 3, 0.36, 0.56, 1.8, 0.035, 'ringb', GEM, 1.1)
    o.ball(C, (0.2, 0.19, 0.2), GLOW, 'head', None, 1, 14, 10)
    for i in range(6): a = math.tau * i / 6; d = V((math.sin(a), -0.35, math.cos(a))); o.tg(C + d * 0.1, d, 0.42 if i % 2 == 0 else 0.26, 0.06, GLOW, 'head', rings=4)
    def paint(p):
        cr = mix(rgb(10, 24, 110), rgb(40, 96, 230), p.noise(4.0, 2, 3)); return p.layer(cr, ((METAL, mix(rgb(24, 60, 200), rgb(90, 170, 255), p.noise(5, 2, 3))), (GEM, mix(rgb(70, 130, 255), rgb(160, 220, 255), p.g)), (GLOW, mix(rgb(150, 210, 255), rgb(244, 252, 255), p.g) * one(p))))
    o.paint(paint, glow=(GLOW, GEM, METAL), strength=0.6)
    R_ = lambda ax, d: (ax, math.radians(d)); Yx = (0, 1, 0); X = (1, 0, 0); osc = lambda t, k=1, q=0.0: math.sin(math.tau * (t * k + q))
    spin = lambda t, k=1: {'ringa': ([R_(Yx, 72 * t * k)], None), 'ringb': ([R_(X, 14 * osc(t)), R_(Yx, -120 * t * k)], None)}      # (a fifth and a third of a turn: each stream lands on the next)
    idle = lambda t: merge(spin(t), {'hips': ([], (0, 0, 0.08 * osc(t)))}); run = lambda t: merge(spin(t, 2), {'hips': ([R_(X, 10)], (0, 0, 0.06 * osc(t)))})
    def bite(t): w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge(spin(t, 3), {'hips': ([R_(X, -16 * w + 20 * h)], (0, 0.2 * w - 0.5 * h, 0.12 * w))})
    hit = lambda t: merge(spin(t, 1), {'hips': ([R_(X, -16 * math.sin(math.pi * sm(t)))], (0, 0.2 * math.sin(math.pi * sm(t)), 0))})
    def death(t): j = sm(t / 0.7) ** 1.6; return merge(spin(t, 2), {'hips': ([R_(X, -86 * j)], (0, 0, -1.12 * j))})
    o.clips(idle, run, bite, hit, death); N.finish = fin; [fin(*a, **k) for a, k in done]


if __name__ == '__main__': FORMS[sys.argv[-1]]()
