# Zul'Aman's bosses on KayKit's Barbarian rig (outkit.py, gurubfolk.py's trolls and feathers, templefolk.py's kit):
#
#   akilzon    the eagle's chosen: a white eagle's head and yellow beak under a tall crest of blue plumes, carved blue and white armour with
#              red discs, red quills at shoulder and wrist, brown feathered thighs, yellow talons.
#   nalorakk   the bear's: a black bear's head and pelt, a white crest, tusks round his neck, claw blades of red, white and wood.
#   janalai    the dragonhawk's: a green crested mask with two long horns and a violet beak, green wings tipped violet at shoulder and arm.
#   halazzi    the lynx's: a red-brown lynx's head and pale ruff, a studded collar with a skull, a great clawed blade in violet fire.
#   malacrass  the hex lord: two tall horns, batwing shoulders with burning pads, a long robe edged in green light, a burning green shield.
#   zuljin     one arm, a violet scarf over face and shoulder, long white braids, broad maroon trousers, wrapped shins, a dagger.
#
#   python scripts/blender/amanifolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from templefolk import *
from gurubfolk import trollface, ears as trollears, feather
import bmesh
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
def amani(name, **q): return Man(KK, OUT, name, **{**dict(leg=3.1, sh=0.34, arm=1.5, w=0.96, ak=0.84, lk=0.78, hk=1.3, fk=1.45, waist=0.74, wide=1.45, toes=2, fingers=3, hump=0.5, bend={'spine': 5, 'chest': 12, 'head': -14}), **q})
def tube(m, P, r, pid, bone, n=14, **k): pipe(m, [curve_([V(p) for p in P], i / (n - 1)) for i in range(n)], r if callable(r) else (lambda t: r), pid, bone, **{'sides': 8, **k})
def fret(b, n=9.0):       # the Amani's carving: a square key running round
    u = np.mod(b.z * n, 1); a = np.mod((np.arctan2(b.x, -b.y) * 1.6 + b.x * 2.0) * n * 0.3, 1); return np.where((u > 0.42) & (u < 0.62), a < 0.75, np.where(u >= 0.62, (a > 0.6) & (a < 0.78), (a > 0.05) & (a < 0.22))) * 1.0
WOOD = 31
GREEN = ((44, 72, 22), (118, 160, 58), (184, 212, 112))
DARK = ((24, 48, 40), (64, 104, 84), (118, 158, 128))


@form
def akilzon():
    m = amani('Akilzon', leg=3.35, w=0.86, ak=0.7, lk=0.72, hk=1.15, fk=0.95, toes=0, hump=0.2, sh=0.32, bend={'chest': 5, 'head': -5}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0.04, 0.06, 0.145, 0.95, 1.1, 1.0); hb(0, -0.07, 0.02, 0.095, 1.0, 1.1, 0.95); hb(0, 0.0, -0.1, 0.12, 1.05, 1.0, 1.0); [hb(0.062 * s, -0.105, 0.07, 0.034, 1.3, 1.1, 0.7) for s in (1, -1)]
    m.head((0, -0.06, 0.18), sculpt, 1.2); hp = m.hp
    tube(m, [hp(0, -0.08, 0.02), hp(0, -0.22, 0.035), hp(0, -0.315, -0.03), hp(0, -0.315, -0.13)], lambda t: 0.1 * (1 - 0.92 * t ** 2.0), PLATE, 'head', sides=9); tg(hp(0, -0.12, -0.055), (0, -1, -0.25), 0.18, 0.062, PLATE, flat=0.6)
    for s in (1, -1): m.ball(hp(0.088 * s, -0.135, 0.045), (0.02, 0.026, 0.02), EYE, 'head', g=1); m.ball(hp(0.16 * s, 0.0, 0.03), (0.02, 0.05, 0.05), GEM, 'head', g=0.8); tg(hp(0.15 * s, -0.02, 0.1), (0.25 * s, -0.1, -1), 0.42, 0.05, METAL, flat=0.4)
    for i in range(3):      # the ruff
        for k in range(13 - i): u = (k - (12 - i) / 2) / ((12 - i) / 2); a = u * 2.2; tg(hp(0.13 * math.sin(a), 0.0 - 0.1 * math.cos(a), -0.05 - 0.07 * i), (0.7 * math.sin(a), -0.6 * math.cos(a), -1), 0.24, 0.05, HAIR, part=m.hair, flat=0.4, bend=V((0, 0, -1)), bendk=0.4)
    # the headdress: two carved bands, and the fan of plumes
    lathe(m, hp(0, 0.03, 0.1), (0, 0.1, 1), [(0, 0.17), (0, 0.21), (0.09, 0.215), (0.1, 0.19), (0.2, 0.185), (0.21, 0.15), (0.22, 0)], METAL, 'head', 16)
    for r_, n_, L in ((0.12, 9, 0.82), (0.17, 8, 0.66), (0.05, 5, 0.9)):
        for k in range(n_): u = (k - (n_ - 1) / 2) / ((n_ - 1) / 2); feather(m, hp(r_ * u, 0.05 + 0.04 * (L < 0.7), 0.25), (0.68 * u, 0.12 + 0.25 * (L < 0.7), 1), L * (1 - 0.18 * u * u), 0.085, FIN, 'head', bend=(0.3 * u, 0.4, 0), bendk=0.3, part=m.hair)
    for k in range(4): feather(m, hp(-0.17, 0.04 + 0.03 * k, 0.12), (-1, 0.3 * k, -0.15 * k), 0.26, 0.05, FIN, 'head', part=m.hair)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); [m.shell(s, x, (0.0 + 0.13 * i, 0, 0.13 - 0.09 * i), (0.25, 0.28, 0.1), METAL if i != 1 else TRIM, 0.35 + 0.28 * i, 0.6) for i in range(3)]
        for k in range(8): tg(u + V((0.03 * s * k - 0.02 * s, 0.1, 0.16)), ((0.1 + 0.14 * k) * s, 0.45 - 0.1 * (k % 3), 1.1 - 0.06 * k), 0.4 - 0.03 * (k % 3), 0.026, WING if k % 2 else LEATHER, f'upperarm.{x}', flat=0.4, rings=5)
        p = m.front(0.18 * s, CH.z + 0.06) or CH; ring(m.bits, p + V((0, -0.05, 0)), V((0.2 * s, -1, 0.1)), 0.062, 0.05, 0.03, TRIM, 'chest', sides=12); m.ball(p + V((0, -0.06, 0)), (0.06, 0.025, 0.06), GEM, 'chest', g=0.8)
        N.panel(m.bits, [p + V((0, -0.04, -0.06)), p + V((0, -0.07, -0.16)), p + V((0, -0.06, -0.28))], 0.055, 0.025, METAL, 'chest', taper=0.2)
        m.cuff(f'upperarm.{x}', 0.45, 0.85, 0.02, 0.03, METAL); m.cuff(f'lowerarm.{x}', 0.35, 1.0, 0.03, 0.045, METAL); rings(m, f'lowerarm.{x}', (0.36, 0.97), 0.045, 0.045, 0.022, TRIM)
        for k in range(7): c, d, r = m.on(f'lowerarm.{x}', 0.5); a = -1.0 + 0.35 * k; tg(c + V((0, r * math.sin(a), r * math.cos(a))), V((-0.8 * s, math.sin(a), math.cos(a) + 0.3)), 0.36, 0.022, WING if k % 2 else LEATHER, f'lowerarm.{x}', flat=0.4, rings=5)
        for i in range(4):
            for k in range(7): c, d, r = m.on(f'upperleg.{x}', 0.45 + 0.15 * i); a = 6.283 * (k + 0.5 * (i % 2)) / 7; q = V((math.sin(a), -math.cos(a), 0)); tg(c + q * (r - 0.01), q * 0.35 + V((0, 0, -1)), 0.26, 0.055, LEATHER, f'upperleg.{x}', flat=0.35, rings=4)
        m.cuff(f'lowerleg.{x}', 0.12, 0.82, 0.05, 0.06, METAL); rings(m, f'lowerleg.{x}', (0.12, 0.84), 0.06, 0.05, 0.025, TRIM); c, d, r = m.on(f'lowerleg.{x}', 0.1); m.ball(c + V((0, -r - 0.05, 0.02)), (0.085, 0.05, 0.1), TRIM, f'lowerleg.{x}', g=0.8)
        f = bh(f'foot.{x}'); [tg(V((f.x + 0.07 * q, f.y - 0.05, 0.09)), (0.5 * q, -1, -0.05), 0.42 if q == 0 else 0.38, 0.09, PLATE, f'foot.{x}', bend=V((0, 0, -1)), bendk=0.15, profile=lambda t: 1 - 0.45 * t ** 3) for q in (-1, 0, 1)]; [tg(V((f.x + 0.07 * q + 0.16 * q, f.y - 0.38 + 0.05 * abs(q), 0.1)), (0.35 * q, -1, 0.1), 0.24, 0.062, CLAW, f'foot.{x}', bend=V((0, 0, -1)), bendk=1.4) for q in (-1, 0, 1)]
    N.girdle(m.bits, m.btree, CH.z + 0.0, 0.0, 0.34, 0.03, METAL, 'chest', far=0.55); N.girdle(m.bits, m.btree, SP.z + 0.05, 0.0, 0.26, 0.024, METAL, 'spine', far=0.55); m.belt(0.14, 0.14, TRIM, th=0.05); f = m.front(0, HP.z + 0.14) or HP; m.ball(f + V((0, -0.06, 0)), (0.1, 0.03, 0.045), GEM, 'hips', g=0.8)
    for q, L in ((0, 0.72), (math.pi, 0.6)): c, w = m.at(q, HP.z + 0.08); c = c or HP; N.panel(m.bits, [c + w * (0.05 + 0.1 * t) + V((0, 0, -L * t)) for t in np.linspace(0, 1, 6)], 0.17, 0.028, METAL, 'hips', taper=0.12)
    for s in (1, -1): [tg((m.at((0.5 + 0.35 * k) * s, HP.z + 0.1)[0] or HP), (0.5 * s, -0.2, -1), 0.3 - 0.03 * k, 0.09, METAL, 'hips', flat=0.35) for k in range(3)]
    m.claws(0.13, 0.036, n=3, spread=0.07)
    def paint(b):
        sk = C3(b, ((28, 50, 112), (80, 128, 208), (150, 194, 240)), 6.0); sk = muscle(b, m, sk, rgb(40, 70, 140), 0.4); fr = fret(b, 7.0); wh = b.metal(rgb(96, 116, 136), rgb(232, 240, 246)); bl = b.metal(rgb(16, 48, 74), rgb(64, 160, 196)); st = mix(wh, bl, fr * 0.95); st = mix(st, rgb(120, 220, 240), fr * ss(0.55, 0.9, b.g) * 0.5); ye = C3(b, ((150, 84, 10), (240, 184, 34), (255, 232, 120)))
        return b.layer(sk, ((LEGS, mix(sk, C3(b, ((40, 22, 12), (96, 58, 32), (146, 98, 60))), ss(0.5, 0.6, b.z / HP.z))), (HEAD, C3(b, ((130, 140, 156), (228, 232, 238), (255, 255, 255)))), (HAIR, HR3(b, ((140, 150, 166), (232, 236, 240), (255, 255, 255)))), (FIN, HR3(b, ((10, 40, 130), (40, 140, 228), (150, 222, 255)))), (METAL, st), (TRIM, wh), (WING, HR3(b, ((90, 14, 10), (200, 44, 34), (246, 140, 110)))), (LEATHER, HR3(b, ((40, 22, 12), (98, 58, 32), (156, 104, 62)))), (PLATE, ye), (GEM, b.metal(rgb(110, 10, 8), rgb(232, 60, 44))), (CLAW, b.horn(rgb(20, 22, 30), rgb(70, 74, 88), rgb(160, 166, 180))), (EYE, rgb(255, 220, 90) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.5)


def maw(m, hp, y, z, w, n=4, L=0.07, up=True):       # teeth either side of an open mouth
    for s in (1, -1):
        for k in range(n): m.tg(hp((w - 0.012 * k) * s, y - 0.035 * k, z), (0.1 * s, -0.1, -1 if up else 1), L * (1.9 if k == n - 1 else 1), 0.018, BONE, rings=3)


@form
def nalorakk():
    m = amani('Nalorakk', w=1.12, ak=1.0, lk=0.92, sh=0.38, arm=1.55, hump=1.1, leg=2.9, fk=1.6, bend={'spine': 10, 'chest': 20, 'head': -26}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.05, 0.06, 0.17, 1.05, 1.1, 0.95); hb(0, -0.1, 0.03, 0.1, 1.0, 1.2, 0.8); hb(0, -0.2, 0.015, 0.07, 1.05, 1.1, 0.75); hb(0, -0.04, -0.12, 0.09, 1.1, 1.1, 0.8); hb(0, -0.14, -0.165, 0.058, 1.1, 1.4, 0.65)
        for s in (1, -1): hb(0.11 * s, -0.02, -0.02, 0.08, 0.9, 1, 1.2); hb(0.065 * s, -0.12, 0.1, 0.036, 1.3, 1, 0.7); hb(0.125 * s, 0.07, 0.19, 0.05, 1.1, 0.6, 1.2)
    m.head((0, -0.14, 0.12), sculpt, 1.45); hp = m.hp; m.ball(hp(0, -0.275, 0.05), (0.05, 0.03, 0.035), MOUTH, 'head', g=0); m.ball(hp(0, -0.1, -0.075), (0.11, 0.17, 0.06), GEM, 'head', g=0.2); tg(hp(0, -0.04, -0.1), (0, -1, -0.25), 0.27, 0.055, GEM, flat=0.4)
    maw(m, hp, -0.13, -0.02, 0.07); maw(m, hp, -0.1, -0.135, 0.068, L=0.06, up=False)
    for s, x in SIDES:
        m.ball(hp(0.07 * s, -0.16, 0.085), (0.036, 0.022, 0.02), EYE, 'head', rot((0, 1, 0), 0.35 * s), g=1)
        for k in range(3): tg(hp(0.13 * s, -0.02 + 0.06 * k, -0.08), (0.5 * s, -0.2, -1), 0.3, 0.08, FUR, part=m.hair, flat=0.4)
    for k in range(11): t = k / 10; tg(hp(0, -0.1 + 0.36 * t, 0.17 + 0.05 * math.sin(math.pi * t) - 0.1 * t * t), (0, 0.15 + 0.9 * t, 1 - 0.3 * t), 0.36 + 0.3 * math.sin(math.pi * t) , 0.07, HAIR, part=m.hair, flat=0.4, rings=5)
    # the pelt over shoulders, back and right arm, its tail behind; tusks for a collar
    for i in range(5):
        for k in range(11): a = math.pi + (k - 5) * 0.3; z = CH.z + 0.3 - 0.16 * i; c, q = m.at(a, z); c and tg(c, q * 0.5 + V((0, 0, -1)), 0.32, 0.1, FUR, 'chest' if i < 3 else 'spine', part=m.hair, flat=0.4, rings=5)
    for t in np.linspace(0.05, 0.95, 5):
        for k in range(7): c, d, r = m.on('upperarm.r', t); a = 6.283 * k / 7; q = V((0, math.sin(a), math.cos(a))); tg(c + q * (r - 0.01), q * 0.6 + V((-1, 0, 0)), 0.26, 0.08, FUR, 'upperarm.r', part=m.hair, flat=0.4, rings=4)
    m.cuff('lowerarm.r', 0.0, 0.45, 0.04, 0.03, FUR)
    b_ = m.at(math.pi, HP.z + 0.05)[0] or HP; tube(m, [b_ + V((0, -0.05, 0.05)), b_ + V((0.05, 0.22, -0.2)), b_ + V((0.1, 0.32, -0.7)), b_ + V((0.12, 0.5, -1.0))], lambda t: 0.1 + 0.07 * math.sin(math.pi * t) - 0.06 * t, FUR, 'hips'); [tg(b_ + V((0.12, 0.5, -0.98)), (0.4 * q, 0.6, -0.3 + 0.3 * abs(q)), 0.3, 0.09, FUR, 'hips', part=m.hair) for q in (-1, 0, 1)]
    for k in range(8): a = (k - 3.5) * 0.36; c, q = m.at(a, CH.z + 0.24 - 0.1 * math.cos(a)); c and tg(c + q * 0.04, q * 0.5 + V((0, 0, -1)), 0.32 - 0.02 * abs(k - 3.5), 0.05, BONE, 'chest', bend=q, bendk=0.6)
    # the left shoulder: a red and white shield bristling with tusks
    u = bh('upperarm.l'); m.shell(1, 'l', (0.06, 0, 0.1), (0.24, 0.27, 0.1), CLOTH, 0.4, 0.6); m.shell(1, 'l', (0.13, 0, 0.06), (0.2, 0.24, 0.1), TRIM, 0.7, 0.6)
    for d, L in (((0.5, -0.5, 1), 0.42), ((1, -0.4, 0.5), 0.46), ((0.9, 0.4, 0.8), 0.4), ((0.2, 0.3, 1), 0.44), ((1, 0.1, 0.0), 0.36)): tg(u + V((0.12, d[1] * 0.2, 0.18)), d, L, 0.075, BONE, 'upperarm.l', rings=5, sides=5)
    for k in range(4): c, d, r = m.on('upperarm.l', 0.4 + 0.18 * k); m.ball(c + V((0, -r, 0.04)), (0.05, 0.05, 0.05), TRIM, 'upperarm.l', g=0.8); ring(m.bits, c, d, r + 0.015, 0.04, 0.02, CLOTH, 'upperarm.l', sides=12)
    for s, x in SIDES:      # the claws: a red cuff, a wooden back, white blades past the fist
        m.cuff(f'lowerarm.{x}', 0.4, 1.0, 0.05, 0.08, CLOTH); rings(m, f'lowerarm.{x}', (0.42, 0.98), 0.075, 0.06, 0.03, TRIM); h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); d = (e - h).normalized(); top = h + V((0, 0, 0.13 * m.hk))
        for pid, w, o in ((TRIM, 0.27, 0.0), (WOOD, 0.2, 0.03)): N.panel(m.bits, [top + V((-0.2 * s, 0, 0.02 + o)), top + V((0.08 * s, 0, 0.05 + o)), top + V((0.3 * s, 0, 0.0 + o))], w, 0.03, pid, f'hand.{x}', taper=0.1)
        for q in (-1, 0, 1): tg(top + V((0.24 * s, 0.13 * q, 0.0)), (s, 0.25 * q, -0.1), 0.66 - 0.1 * abs(q), 0.13, METAL, f'hand.{x}', flat=0.35, bend=V((0, 0, -1)), bendk=0.5, rings=7)
        m.cuff(f'lowerleg.{x}', -0.02, 0.85, 0.05, 0.07, TRIM); rings(m, f'lowerleg.{x}', (0.0, 0.45), 0.075, 0.09, 0.02, CLOTH); [tg(m.on(f'lowerleg.{x}', 0.0)[0] + V((0.09 * q, -0.12, 0.0)), (0.35 * q, -0.4, 1), 0.2, 0.06, CLOTH, f'lowerleg.{x}', flat=0.4) for q in (-1, 0, 1)]; m.cuff(f'upperleg.{x}', 0.05, 0.62, 0.03, 0.05, LEATHER)
    m.belt(0.12, 0.13, LEATHER, th=0.04); rag(m, 9, 0.24, 0.16, LEATHER, 0.03); m.toeclaws(0.08, 0.07, 2, pid=PLATE)
    def paint(b):
        sk = muscle(b, m, C3(b, GREEN, 6.0), rgb(60, 92, 32), 0.45); fu = HR3(b, ((10, 9, 10), (48, 42, 40), (104, 92, 84))); body = np.where((b.x < -0.05) | (b.y > 0.08) | (b.z > CH.z + 0.12), fu, sk); body = np.where(b.x < bh('lowerarm.r').x - 0.12, sk, body); wd = C3(b, ((58, 32, 14), (136, 86, 42), (190, 136, 78))); wd = mix(wd, rgb(70, 40, 18), ss(0.6, 0.95, np.sin(b.y * 70 + b.noise(4, 2, 3) * 8)) * 0.5); hd = mix(fu, C3(b, ((60, 46, 40), (130, 106, 90), (180, 156, 136))), ss(m.HC.y - 0.14 * m.hs, m.HC.y - 0.24 * m.hs, b.y) * 0.8); wh = b.metal(rgb(104, 110, 122), rgb(244, 244, 240))
        return b.layer(body, ((LEGS, sk), (HEAD, hd), (FUR, fu), (HAIR, HR3(b, ((130, 140, 160), (230, 234, 242), (255, 255, 255)))), (BONE, b.horn(rgb(150, 136, 104), rgb(236, 226, 200), rgb(255, 252, 240))), (CLOTH, C3(b, ((60, 6, 6), (150, 22, 20), (212, 74, 60)))), (TRIM, wh), (METAL, b.metal(rgb(90, 100, 120), rgb(240, 246, 252))), (WOOD, wd), (LEATHER, C3(b, ((40, 30, 12), (92, 74, 34), (144, 122, 66)))), (PLATE, b.horn(rgb(24, 20, 34), rgb(66, 58, 84), rgb(130, 122, 150))), (GEM, C3(b, ((80, 8, 8), (176, 50, 34), (230, 120, 90)))), (MOUTH, rgb(14, 12, 14) * one(b)), (EYE, rgb(235, 248, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.9)


@form
def janalai():
    m = amani('Janalai', w=1.1, sh=0.37, leg=2.75, ak=0.92, lk=0.95, fk=1.6, bend={'spine': 8, 'chest': 16, 'head': -18}, hump=0.8); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.04, 0.08, 0.16, 0.95, 1.15, 1.05); hb(0, 0.03, 0.22, 0.1, 0.85, 1.1, 1.0); hb(0, -0.1, 0.0, 0.1, 1.05, 1.1, 0.9); hb(0, -0.17, -0.06, 0.07, 0.95, 1.1, 1.0)
        for s in (1, -1): hb(0.075 * s, -0.11, 0.07, 0.042, 1.3, 1, 0.65); hb(0.095 * s, -0.04, -0.06, 0.06)
    m.head((0, -0.16, 0.14), sculpt, 1.4); hp = m.hp
    tube(m, [hp(0, -0.13, -0.03), hp(0, -0.24, -0.07), hp(0, -0.27, -0.16), hp(0, -0.24, -0.27)], lambda t: 0.135 * (1 - 0.95 * t ** 1.5), FIN, 'head', sides=8); tg(hp(0, -0.13, -0.12), (0, -0.55, -1), 0.24, 0.07, FIN, flat=0.6); [tg(hp(0, 0.0 + 0.055 * k, 0.29 - 0.03 * k), (0, 0.5 + 0.2 * k, 0.8), 0.17, 0.1, HEAD, flat=0.3, rings=4) for k in range(4)]
    for s, x in SIDES:
        m.ball(hp(0.085 * s, -0.17, 0.035), (0.034, 0.024, 0.024), EYE, 'head', rot((0, 1, 0), 0.45 * s), g=1); tg(hp(0.09 * s, -0.17, 0.05), (0.35 * s, -0.25, 1), 0.16, 0.03, EYE, rings=4)
        tube(m, [hp(0.08 * s, -0.12, 0.12), hp(0.16 * s, -0.16, 0.26), hp(0.27 * s, -0.12, 0.42), hp(0.36 * s, -0.02, 0.6)], lambda t: 0.058 * (1 - 0.93 * t ** 1.3), CLAW, 'head', sides=7)
        for k in range(2): p = hp((0.12 + 0.03 * k) * s, -0.06 + 0.06 * k, -0.08); tg(p, (0.35 * s, -0.2, -1), 0.44, 0.045, HAIR, part=m.hair, flat=0.7); m.ball(p + V((0.03 * s, -0.02, -0.1)), 0.045, METAL, 'head', g=0.8)
        # shoulders: blue and gilt plates fringed with blue feathers, a green wing standing out of each
        u = bh(f'upperarm.{x}'); [m.shell(s, x, (0.03 + 0.1 * i, 0, 0.11 - 0.07 * i), (0.22, 0.26, 0.09), CLOTH if i else METAL, 0.35 + 0.28 * i, 0.6) for i in range(3)]
        for k in range(8): feather(m, u + V((0.22 * s, 0.075 * (k - 3.5), 0.02)), (0.8 * s, 0.18 * (k - 3.5), -0.75), 0.42, 0.075, PLATE, f'upperarm.{x}', part=m.hair)
        def fan(o, a, e, n, L, w, bone, base=METAL):      # a wing: the arm's plate, feathers graded along it
            o, a = V(o), V(a); N.panel(m.bits, [o, o + a * 0.5, o + a], w, 0.03, base, bone, taper=0.15)
            for k in range(n): t = (k + 0.5) / n; q = V(e) * (1 - 0.55 * t) + a.normalized() * (0.25 + 1.0 * t); feather(m, o + a * t, q, L * (0.8 + 0.55 * t), w * 1.0, WING, bone, part=m.hair, bend=(0, 0, 0.4), rings=7)
        fan(u + V((0.0, 0.08, 0.2)), (0.42 * s, 0.1, 0.52), (1.1 * s, 0.1, -0.35), 7, 0.55, 0.17, f'upperarm.{x}')
        m.cuff(f'lowerarm.{x}', 0.05, 0.98, 0.04, 0.06, LEATHER); rings(m, f'lowerarm.{x}', (0.12, 0.5, 0.93), 0.065, 0.06, 0.02, METAL); c, d, r = m.on(f'lowerarm.{x}', 0.95)
        N.panel(m.bits, [c + V((0.02 * s, 0, r + 0.05)), c + V((-0.22 * s, 0.02, r + 0.13)), c + V((-0.42 * s, 0.04, r + 0.1))], 0.05, 0.03, HAIR, f'lowerarm.{x}', taper=0.6); [feather(m, c + V(((-0.06 - 0.055 * k) * s, 0.03, r + 0.09)), ((0.1 - 0.13 * k) * s, 0.35, 1), 0.5 - 0.03 * k, 0.12, WING, f'lowerarm.{x}', part=m.hair) for k in range(6)]
        m.cuff(f'lowerleg.{x}', 0.0, 0.9, 0.055, 0.09, LEATHER); c, d, r = m.on(f'lowerleg.{x}', 0.35)
        for k in range(4): z = 0.12 - 0.09 * k; [tube(m, [c + V((0.0, -r - 0.095, z - 0.05)), c + V((0.05 * q, -r - 0.085, z)), c + V((0.1 * q, -r - 0.05, z + 0.05))], 0.02, METAL, f'lowerleg.{x}', n=5, sides=5) for q in (-1, 1)]
    N.girdle(m.bits, m.btree, CH.z + 0.02, 0.0, 0.32, 0.03, CLOTH, 'chest', far=0.55); f = m.front(0, CH.z + 0.05) or CH; m.ball(f + V((0, -0.05, 0)), (0.1, 0.03, 0.1), METAL, 'chest', g=0.8)
    m.belt(0.14, 0.14, CLOTH, th=0.05); f = m.front(0, HP.z + 0.16) or HP; m.ball(f + V((0, -0.08, 0.02)), (0.1, 0.06, 0.09), HAIR, 'hips', g=0.8); [m.ball(f + V((0.04 * s, -0.135, 0.03)), (0.026, 0.02, 0.026), MOUTH, 'hips', g=0) for s in (1, -1)]
    N.panel(m.bits, [f + V((0, -0.06, -0.03)), f + V((0, -0.1, -0.2)), f + V((0, -0.08, -0.42))], 0.2, 0.025, CLOTH, 'hips', taper=0.75); m.ball(f + V((0, -0.115, -0.15)), (0.03, 0.02, 0.05), GEM, 'hips', g=1); [tg((m.at((0.6 + 0.45 * k) * s, HP.z + 0.1)[0] or HP), (0.4 * s, -0.1, -1), 0.34, 0.1, PLATE, 'hips', flat=0.35) for s in (1, -1) for k in range(4)]
    m.toeclaws(0.09, 0.07, 2)
    def paint(b):
        sk = muscle(b, m, C3(b, ((44, 72, 14), (112, 152, 40), (176, 204, 90)), 6.0), rgb(60, 90, 24), 0.45); bl = C3(b, ((8, 16, 52), (30, 52, 118), (84, 110, 180))); hx = abs(bh('hand.l').x); body = np.where(b.ax > hx - 0.05, bl, sk); gd = b.metal(rgb(96, 84, 6), rgb(222, 206, 40)); cl = mix(b.metal(rgb(12, 24, 66), rgb(66, 96, 170)), gd, fret(b, 6.0) * 0.9); gn = HR3(b, ((40, 80, 10), (120, 180, 44), (194, 226, 110))); wg = mix(gn, HR3(b, ((60, 14, 80), (150, 50, 176), (216, 130, 236))), ss(0.72, 0.9, b.g)); hd = C3(b, ((66, 96, 8), (150, 188, 30), (212, 232, 100)), 6.0); hd = mix(hd, rgb(70, 120, 30), ss(0.1, 0.7, b.noise(4, 2, 5)) * 0.35)
        return b.layer(body, ((LEGS, np.where(b.z < bt('lowerleg.l').z + 0.12, bl, sk)), (HEAD, hd), (FIN, C3(b, ((70, 14, 80), (168, 60, 176), (226, 140, 226)))), (CLAW, mix(hd, rgb(150, 80, 170), ss(0.4, 0.9, b.g))), (HAIR, C3(b, ((120, 116, 90), (216, 212, 184), (252, 250, 232)))), (WING, wg), (PLATE, mix(HR3(b, ((10, 18, 60), (34, 60, 136), (96, 130, 206))), gd, ss(0.8, 0.95, b.g) * 0.4)), (METAL, gd), (CLOTH, cl), (LEATHER, C3(b, ((34, 26, 22), (84, 68, 56), (132, 112, 94)))), (GEM, rgb(60, 220, 230) * one(b)), (MOUTH, rgb(16, 14, 12) * one(b)), (EYE, rgb(120, 245, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM], strength=0.9)


@form
def halazzi():
    m = amani('Halazzi', w=1.06, ak=0.92, lk=0.86, sh=0.36, hump=0.9, bend={'spine': 8, 'chest': 16, 'head': -20}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.05, 0.05, 0.165, 1.1, 1.05, 1.0); hb(0, -0.09, 0.0, 0.1, 1.1, 1.0, 0.85); hb(0, -0.165, -0.02, 0.065, 1.2, 1.0, 0.8); hb(0, -0.12, 0.05, 0.045, 0.9, 1.6, 0.9); hb(0, -0.08, -0.15, 0.075, 1.05, 1.1, 0.7)
        for s in (1, -1): hb(0.045 * s, -0.18, -0.045, 0.042, 1.1, 0.9, 0.85); hb(0.12 * s, -0.02, -0.06, 0.08, 0.9, 1, 1.2); hb(0.07 * s, -0.12, 0.095, 0.036, 1.3, 1, 0.65)
    m.head((0, -0.13, 0.17), sculpt, 1.62); hp = m.hp; m.ball(hp(0, -0.225, 0.015), (0.035, 0.022, 0.024), GEM, 'head', g=0.4); m.ball(hp(0, -0.13, -0.095), (0.085, 0.09, 0.05), GEM, 'head', g=0.1); maw(m, hp, -0.15, -0.055, 0.06, 3); maw(m, hp, -0.12, -0.135, 0.055, 3, 0.055, False)
    for s, x in SIDES:
        m.ball(hp(0.075 * s, -0.15, 0.065), (0.032, 0.02, 0.017), EYE, 'head', rot((0, 1, 0), 0.4 * s), g=1)
        E_ = dict(flat=0.35, rings=7, sides=7, profile=lambda t: 0.75 + 0.7 * t - 1.4 * t ** 2.2); tg(hp(0.115 * s, 0.04, 0.15), (0.32 * s, 0.05, 1), 0.52, 0.11, HEAD, **E_); tg(hp(0.115 * s, 0.018, 0.17), (0.32 * s, 0.03, 1), 0.42, 0.07, MOUTH, **E_); [tg(hp(0.115 * s, 0.04, 0.15) + V((0.32 * s, 0.05, 1)).normalized() * 0.49, (0.5 * s + 0.15 * q, 0.1, 1), 0.24, 0.02, CLAW, part=m.hair, bend=V((s, 0, -0.3)), bendk=0.8) for q in (-1, 0, 1)]
        for i in range(4):       # cheek ruffs
            for k in range(5): a = 1.0 + 0.32 * k; tg(hp(0.15 * math.sin(a) * s, -0.1 * math.cos(a) + 0.03 * i, 0.06 - 0.09 * i), (0.75 * math.sin(a) * s, -0.4 * math.cos(a), -1.0), 0.36, 0.09, HAIR, part=m.hair, flat=0.4)
        u = bh(f'upperarm.{x}'); [tg(u + V(((0.02 + 0.05 * (k % 3)) * s, 0.09 * (k - 3), 0.15 - 0.02 * (k % 3))), (1.0 * s, 0.2 * (k - 3), -0.25), 0.42, 0.11, FUR, f'upperarm.{x}', part=m.hair, flat=0.4) for k in range(7)]; [tg(u + V((-0.08 * s, 0.09 * (k - 2), 0.2)), (1.0 * s, 0.2 * (k - 2), 0.1), 0.4, 0.11, FUR, 'chest', part=m.hair, flat=0.4) for k in range(5)]
        m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.04, 0.065, LEATHER); rings(m, f'lowerarm.{x}', (0.04, 0.96), 0.05, 0.045, 0.022, TRIM); m.cuff(f'lowerleg.{x}', 0.0, 0.88, 0.045, 0.06, LEATHER); rings(m, f'lowerleg.{x}', (0.02, 0.86), 0.055, 0.045, 0.022, TRIM)
    for i in range(4):
        for k in range(9): a = math.pi + (k - 4) * (0.34 - 0.04 * i); c, q = m.at(a, CH.z + 0.34 - 0.15 * i); c and tg(c, q * 0.5 + V((0, 0, -1)), 0.3, 0.1, FUR, 'chest', part=m.hair, flat=0.4, rings=4)
    # collar, skull and teeth
    for k in range(9): a = (k - 4) * 0.33; c, q = m.at(a, CH.z + 0.25 - 0.17 * math.cos(a)); c and (m.ball(c + q * 0.03, (0.06, 0.04, 0.06), TRIM, 'chest', g=0.7), tg(c + q * 0.03 + V((0, 0, -0.04)), q * 0.3 + V((0, 0, -1)), 0.16, 0.034, BONE, 'chest', rings=4))
    f = m.front(0, CH.z + 0.05) or CH; m.ball(f + V((0, -0.08, 0)), (0.075, 0.055, 0.075), BONE, 'chest', g=0.7); m.ball(f + V((0, -0.09, -0.07)), (0.045, 0.04, 0.04), BONE, 'chest', g=0.6); [m.ball(f + V((0.03 * s, -0.13, 0.0)), (0.022, 0.016, 0.022), MOUTH, 'chest', g=0) for s in (1, -1)]
    m.belt(0.12, 0.14, LEATHER, th=0.045); m.belt(0.12, 0.05, TRIM, th=0.06); rag(m, 10, 0.3, 0.17, LEATHER, 0.03); m.toeclaws(0.08, 0.07, 2)
    # the blade: a black slab of hooks, violet fire about the fist
    hl = m.staff(-0.25, 0.2, 0.035, PLATE); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); m.blade(hl, [(-0.08, 0.1, 0.12), (-0.13, 0.16, 0.3), (-0.12, 0.2, 0.6), (-0.1, 0.22, 0.9), (-0.02, 0.2, 1.08), (0.1, 0.16, 1.16)], PLATE, th=0.06)
    for k in range(5): tg(hl(0.12, 0.42 + 0.16 * k, 0), hl(1, 0.35, 0) - hl(0, 0, 0), 0.52 - 0.02 * k, 0.085, METAL, 'hand.r', bend=-d, bendk=0.7, flat=0.35, rings=8)
    for k in range(3): tg(hl(-0.1, 0.35 + 0.25 * k, 0), hl(-1, 0.4, 0) - hl(0, 0, 0), 0.22, 0.07, METAL, 'hand.r', bend=d, bendk=0.6, flat=0.4)
    for k in range(9): a = k * 2.4; w = hl(math.cos(a), 0, math.sin(a)) - hl(0, 0, 0); tg(hl(0, 0.02 + 0.03 * (k % 4), 0) + w * 0.1, w + d * 0.3, 0.26, 0.07, GLOW, 'hand.r', rings=4, sides=5)
    def paint(b):
        sk = muscle(b, m, C3(b, DARK, 6.0), rgb(30, 60, 48), 0.45); fu = HR3(b, ((66, 26, 12), (150, 74, 40), (206, 128, 84))); HC, k = m.HC, m.hs; hd = mix(fu, HR3(b, ((120, 86, 66), (206, 172, 144), (244, 222, 200))), ss(HC.z - 0.01 * k, HC.z - 0.08 * k, b.z) * ss(-0.1, 0.4, b.front) * 0.8); hd = mix(hd, rgb(60, 24, 14), ss(0.6, 0.95, np.sin(b.ax * 90 / k)) * ss(HC.z + 0.05 * k, HC.z + 0.12 * k, b.z) * 0.45); le = C3(b, ((44, 18, 12), (104, 52, 36), (154, 94, 70)))
        return b.layer(sk, ((LEGS, sk), (HEAD, hd), (FUR, HR3(b, ((90, 44, 24), (186, 112, 74), (232, 176, 138)))), (HAIR, HR3(b, ((116, 74, 56), (206, 160, 134), (246, 218, 198)))), (LEATHER, le), (TRIM, b.metal(rgb(74, 42, 22), rgb(196, 134, 76))), (BONE, b.horn(rgb(140, 120, 86), rgb(226, 210, 176), rgb(252, 246, 226))), (PLATE, b.metal(rgb(14, 12, 20), rgb(70, 64, 84))), (METAL, b.metal(rgb(26, 24, 36), rgb(150, 144, 172))), (GEM, C3(b, ((70, 14, 12), (160, 58, 46), (220, 120, 100)))), (MOUTH, C3(b, ((60, 24, 18), (120, 62, 48), (170, 104, 84)))), (CLAW, b.horn(rgb(16, 12, 12), rgb(50, 40, 38), rgb(100, 90, 84))), (GLOW, mix(rgb(90, 20, 110), rgb(220, 110, 240), b.g)), (EYE, rgb(236, 246, 60) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.7)


@form
def malacrass():
    m = amani('Malacrass', w=0.96, sh=0.34, lk=0.7, hk=1.15, bend={'spine': 4, 'chest': 12, 'head': -14}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    trollface(m, 1.22, (0, -0.1, 0.15)); hp = m.hp; trollears(m, 0.34, 0.06); m.eyes(0.055, 0.012, (0.024, 0.012, 0.013), -0.3)
    for s in (1, -1):
        tube(m, [hp(0.06 * s, -0.13, 0.05), hp(0.1 * s, -0.17, 0.2), hp(0.13 * s, -0.12, 0.42), hp(0.125 * s, -0.06, 0.66)], lambda t: 0.042 * (1 - 0.94 * t ** 1.4), BONE, 'head', sides=7); tg(hp(0.05 * s, -0.16, -0.13), (0.3 * s, -0.5, -0.8), 0.19, 0.036, BONE, bend=V((0, -0.2, 1)), bendk=1.4)
    tg(hp(0, -0.12, -0.17), (0, -0.4, -1), 0.14, 0.06, HEAD, flat=0.7); ring(m.bits, HD + V((0, 0.02, 0.05)), m.up, 0.2, 0.2, 0.04, CLOTH, 'chest', sides=16)
    for s, x in SIDES:
        # shoulders: a violet wing of three points, gilt ribs, a burning pad at the root
        u = bh(f'upperarm.{x}'); o = u + V((-0.06 * s, -0.05, 0.12)); [m.shell(s, x, (0.08 * i, 0, 0.1 - 0.06 * i), (0.24, 0.27, 0.1), PLATE, 0.3 + 0.3 * i, 0.6) for i in range(2)]
        W_ = [(-0.02, -0.12), (0.42, -0.2), (0.36, 0.02), (0.66, 0.1), (0.5, 0.24), (0.62, 0.5), (0.36, 0.4), (0.3, 0.7), (0.1, 0.42), (-0.06, 0.2)]
        for (y0, y1), k, pid in (((-0.11, -0.05), 1.0, PLATE), ((0.08, 0.14), 0.9, PLATE)): slab(m, [(o.x + a * k * s, o.z + c * k) for a, c in (W_ if s > 0 else W_[::-1])], o.y + y0, o.y + y1, pid, 'chest', 0.94)
        for q, L in (((0.62, 0.5), 0.92), ((0.66, 0.1), 0.92), ((0.3, 0.7), 0.92)): tube(m, [o + V((0, -0.13, 0.0)), o + V((q[0] * 0.5 * s, -0.15, q[1] * 0.42)), o + V((q[0] * L * s, -0.12, q[1] * L))], lambda t: 0.034 * (1 - 0.6 * t), METAL, 'chest', n=8, sides=6)
        for c, r in (((0.0, -0.2, -0.05), 0.085), ((0.04, -0.17, 0.08), 0.07), ((0.13, -0.16, -0.05), 0.06)): m.ball(u + V((c[0] * s, c[1], c[2])), (r, r * 0.8, r * 1.1), GLOW, 'chest', g=0.8)
        m.cuff(f'upperarm.{x}', 0.1, 1.0, 0.02, 0.03, CLOTH); m.cuff(f'lowerarm.{x}', 0.0, 0.95, 0.03, 0.16, PLATE, sides=15); rings(m, f'lowerarm.{x}', (0.0, 0.92), 0.05, 0.07, 0.035, TRIM); rings(m, f'lowerarm.{x}', (0.93,), 0.135, 0.05, 0.02, METAL, 15)
        c, d, r = m.on(f'lowerarm.{x}', 0.55); tg(c + V((0, 0.05, r + 0.04)), (-0.6 * s, 0.4, 1), 0.34, 0.1, FIN, f'lowerarm.{x}', flat=0.35)
    N.girdle(m.bits, m.btree, CH.z, 0.0, 0.4, 0.02, CLOTH, 'chest', far=0.5); f = m.front(0, CH.z - 0.02) or CH; m.ball(f + V((0, -0.05, 0)), (0.06, 0.03, 0.05), GLOW, 'chest', g=1); [tube(m, [f + V((0, -0.045, 0)), f + V((0.12 * s, -0.05, 0.07)), f + V((0.22 * s, 0.02, 0.2))], 0.016, METAL, 'chest', n=7, sides=5) for s in (1, -1)]
    R0, R1, Z0, Z1 = 0.32, 0.74, HP.z + 0.24, 0.09; m.skirt(Z0, Z1, R0, R1, CLOTH, wave=0.05, folds=6, legs=0.5, n=30, rows=8); m.belt(0.2, 0.1, TRIM, th=0.04)
    on = lambda a, t, o=0.035: V((math.sin(a) * (R0 + (R1 - R0) * t + o), -math.cos(a) * (R0 + (R1 - R0) * t + o), Z0 + (Z1 - Z0) * t))
    N.panel(m.bits, [on(0, t, 0.05) for t in np.linspace(0.05, 0.97, 8)], 0.13, 0.03, FUR, 'hips', taper=-0.8); f = on(0, 0.12, 0.06)
    for s in (1, -1): m.ball(f + V((0.1 * s, 0, 0)), (0.06, 0.03, 0.06), GLOW, 'hips', g=0.9); tube(m, [on(a * s, t, 0.055) for a, t in ((0.12, 0.16), (0.36, 0.4), (0.42, 0.7), (0.52, 0.98))], 0.026, METAL, 'hips', n=9, sides=6); m.ball(on(0.52 * s, 0.93, 0.04), (0.06, 0.03, 0.07), GLOW, 'hips', g=0.6); m.ball(on(1.15 * s, 0.93, 0.03), (0.05, 0.04, 0.06), GLOW, 'hips', g=0.6)
    m.ball(on(0, 0.9, 0.07), (0.11, 0.03, 0.06), GLOW, 'hips', g=0.7)
    # the shield: a disc of green fire in a dark frame, two pale wings, quills round
    c, d, r = m.on('lowerarm.l', 0.85); o = c + V((0, -r - 0.14, 0)); ax = V((0.1, -1, 0)); lathe(m, o, ax, [(0, 0.0), (0, 0.27), (0.03, 0.29), (0.06, 0.24), (0.06, 0.2)], TRIM, 'lowerarm.l', 16); m.ball(o + V((0, -0.05, 0)), (0.215, 0.07, 0.215), GEM, 'lowerarm.l', g=0.9)
    for q in (1, -1): N.panel(m.bits, [o + V((0.0, -0.06, 0.17 * q)), o + V((-0.02, -0.08, 0.32 * q)), o + V((-0.08, -0.05, 0.48 * q))], 0.17, 0.03, BONE, 'lowerarm.l', taper=0.7)
    [tg(o + V((0.26 * math.sin(a), 0.0, 0.26 * math.cos(a))), (math.sin(a), -0.1, math.cos(a)), 0.18, 0.035, PLATE, 'lowerarm.l') for a in np.linspace(0.6, 2.5, 7)]; m.toeclaws(0.08, 0.07, 2)
    def paint(b):
        sk = C3(b, ((56, 48, 20), (128, 112, 56), (186, 168, 102)), 6.0); vi = C3(b, ((22, 8, 26), (66, 28, 66), (118, 70, 114))); ed = ss(0.62, 0.2, b.z); a = np.arctan2(b.x, -b.y); gn = mix(rgb(16, 58, 14), rgb(80, 210, 40), b.g * 0.5 + 0.2); cl = mix(vi, C3(b, ((14, 34, 12), (40, 84, 32), (84, 140, 64))), ss(HP.z * 0.95, HP.z * 0.4, b.z) * 0.75); hem = ss(0.3, 0.14, b.z + 0.07 * np.sin(a * 6)); cl = mix(cl, rgb(70, 220, 40), hem * 0.75); sp = np.exp(-((np.mod(a * 6 / math.tau, 1) - 0.5) / 0.13) ** 2 - ((b.z - 0.24) / 0.06) ** 2); cl = mix(cl, rgb(250, 230, 50), sp * 0.9); cl = np.where(b.z > HP.z + 0.24, vi, cl)
        pl = mix(b.metal(rgb(28, 8, 34), rgb(110, 50, 112)), rgb(70, 150, 90), ss(0.35, 0.1, b.g) * 0.35); hands = b.ax > abs(bh('hand.l').x) - 0.04
        return b.layer(np.where(hands, sk, vi), ((FUR, mix(C3(b, ((40, 18, 14), (98, 48, 38), (150, 90, 70))), rgb(206, 120, 80), ss(0.7, 0.9, np.mod(b.z * 6 + b.ax * 7, 1)) * 0.8)), (LEGS, np.where(b.z < 0.2, C3(b, ((30, 28, 30), (74, 70, 66), (120, 114, 106))), vi)), (HEAD, facepaint(b, m, sk, rgb(40, 30, 20), rgb(90, 64, 40))), (CLOTH, cl), (PLATE, pl), (TRIM, b.metal(rgb(50, 26, 34), rgb(170, 110, 110))), (METAL, b.metal(rgb(110, 84, 16), rgb(250, 220, 90))), (FIN, mix(vi, rgb(250, 200, 50), ss(0.5, 0.9, b.g))), (BONE, b.horn(rgb(120, 92, 50), rgb(220, 196, 140), rgb(252, 244, 216))), (GLOW, mix(rgb(220, 170, 10), rgb(255, 248, 130), b.g)), (GEM, mix(rgb(20, 150, 20), rgb(170, 255, 130), b.g)), (CLAW, b.horn(rgb(90, 50, 30), rgb(190, 130, 80), rgb(240, 200, 150))), (EYE, rgb(255, 190, 60) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW, GEM], strength=0.75)


@form
def zuljin():
    m = amani('Zuljin', leg=3.5, w=0.96, ak=0.86, lk=0.78, fk=1.3, waist=0.72, bend={'spine': 4, 'chest': 8, 'head': -10}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    # the left arm is gone, long ago and by his own hand: cut at the shoulder and closed, under the scarf
    cut = bh('upperarm.l').x + 0.09; bm = bmesh.new(); bm.from_mesh(m.body.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(cut, 0, 0), plane_no=(1, 0, 0), clear_outer=True); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary]); bm.to_mesh(m.body.data); bm.free(); m.btree = K.surface([m.body]); m.wtree = K.surface([m.body] + m.legs)
    trollface(m, 1.16, (0, -0.08, 0.17)); hp = m.hp; trollears(m, 0.42, 0.07); m.eyes(0.055, 0.012, (0.024, 0.012, 0.013), -0.3)
    for k in range(8): t = k / 7; tg(hp(0, -0.1 + 0.26 * t, 0.17 - 0.05 * t * t), (0, 0.1 + 0.8 * t, 1 - 0.2 * t), 0.24, 0.07, HAIR, part=m.hair, flat=0.55, rings=5)
    # the scarf: over the mouth, round the neck, across the left shoulder, its ends down the front
    lathe(m, hp(0, -0.02, -0.21), (0, -0.05, 1), [(0, 0.2), (0.0, 0.225), (0.1, 0.23), (0.19, 0.205), (0.23, 0.185), (0.23, 0.15)], CLOTH, 'head', 16); m.ball(hp(0, -0.17, -0.09), (0.1, 0.08, 0.12), CLOTH, 'head', g=0.6)
    for z, r, h in ((0.0, 0.25, 0.14), (-0.08, 0.31, 0.12)): ring(m.bits, HD + V((0, -0.02, z)), m.up + V((0.06, 0, 0)), r, h, 0.06, CLOTH, 'chest', sides=20)
    c, q = m.at(0, CH.z + 0.1); c = c or CH; N.panel(m.bits, [c + V((0, 0.02, 0.18)), c + V((0, -0.06, 0.04)), c + V((0, -0.05, -0.14))], 0.27, 0.04, CLOTH, 'chest', taper=0.85); u = bh('upperarm.l')
    m.ball(u + V((-0.02, 0.0, 0.04)), (0.34, 0.33, 0.22), CLOTH, 'chest', rot((0, 1, 0), 0.75), 0.6, 20, 12)
    vs, fs, gs = [], [], []; n_ = 13      # the cape's hem, hanging past where the arm would be
    for i in range(4):
        for k in range(n_): a = -1.75 + 3.5 * k / (n_ - 1); r = 0.27 + 0.05 * i + 0.02 * math.sin(a * 6) * i / 3; vs.append(u + V((-0.05 + math.cos(a) * r, math.sin(a) * (r + 0.03), 0.08 - 0.13 * i - (0.06 * (k % 2) if i == 3 else 0)))); gs.append(0.7 - 0.15 * i)
    N_ = len(vs); vs += [v + V((-0.03, 0, 0)) for v in vs]; gs += gs
    for i in range(3):
        for k in range(n_ - 1): a = i * n_ + k; fs += [(a, a + n_, a + n_ + 1, a + 1), (N_ + a, N_ + a + 1, N_ + a + n_ + 1, N_ + a + n_)]
    for k in range(n_ - 1): a = 3 * n_ + k; fs.append((a, N_ + a, N_ + a + 1, a + 1))
    m.bits.add(vs, fs, CLOTH, gs, 'chest')
    for x0, L, w in ((0.2, 1.15, 0.11), (0.3, 1.0, 0.09), (-0.12, 0.5, 0.07)): p = m.front(x0, CH.z + 0.12) or CH; N.panel(m.bits, [p + V((0.02 * t, -0.07 - 0.1 * t, 0.12 - L * t)) for t in np.linspace(0, 1, 7)], w, 0.024, CLOTH, 'chest', taper=0.05); [tg(p + V((0.02 + w * 0.5 * e, -0.17, 0.13 - L)), (0.1 * e, 0, -1), 0.16, 0.035, CLOTH, 'chest', flat=0.4) for e in (-1, 0, 1)]
    for s in (1, -1):       # the braids, bound near the ends
        for k in range(3): tg(hp(0.13 * s, -0.09 + 0.03 * k, -0.02), ((0.55 - 0.12 * k) * s, -0.35, -1), 0.42 - 0.05 * k, 0.045, HAIR, part=m.hair, flat=0.6)
        P = [hp(0.15 * s, -0.12, 0.0), hp(0.27 * s, -0.25, -0.3), hp(0.25 * s, -0.28, -0.75), hp(0.235 * s, -0.27, -1.05)]; tube(m, P, lambda t: 0.034 * (1 - 0.25 * t), HAIR, 'head', n=16, sides=6); [m.ball(P[-1] + V((0, 0, 0.09 * k)), (0.042, 0.042, 0.03), GEM if k % 2 else METAL, 'head', g=0.8) for k in range(3)]; tg(P[-1], (0, -0.05, -1), 0.4, 0.04, HAIR, rings=5)
    for z, t in ((SP.z + 0.2, 0.02), (SP.z + 0.09, -0.02), (SP.z - 0.02, 0.02)): m.band(z, 0.075, LEATHER, 'spine', th=0.03, tilt=t)
    m.ball(HP + V((0, 0.0, 0.02)), (0.31, 0.25, 0.2), FIN, 'hips', g=0.6, seg=18); m.belt(0.17, 0.12, PLATE, th=0.045); [m.ball((m.at((k - 3) * 0.28, HP.z + 0.23)[0] or HP) + V((0, -0.03, 0)), (0.045, 0.035, 0.03), BONE, 'hips', g=0.8) for k in range(7)]
    for s, x in SIDES:      # trousers like sacks
        a, q = bh(f'upperleg.{x}'), bt(f'upperleg.{x}'); L = (q - a).length; lathe(m, a + V((0.02 * s, 0, 0.12)), q - a, [(0, 0.0), (0.0, 0.17), (0.16, 0.235), (0.12 + L * 0.5, 0.275), (0.12 + L * 0.85, 0.29), (0.12 + L * 1.12, 0.25), (0.12 + L * 1.25, 0.12)], FIN, f'upperleg.{x}', 18); a, q = bh(f'lowerleg.{x}'), bt(f'lowerleg.{x}'); lathe(m, a, q - a, [(-0.12, 0.2), (0.0, 0.265), (0.1, 0.245), (0.2, 0.17), (0.25, 0.11)], FIN, f'lowerleg.{x}', 18)
        for t in (0.42, 0.58, 0.74, 0.9): c, d, r = m.on(f'lowerleg.{x}', t); ring(m.bits, c, d + V((0.1 * math.sin(t * 30), 0.1, 0)), r + 0.012, 0.1, 0.022, WING, f'lowerleg.{x}', sides=13)
        c, d, r = m.on(f'foot.{x}', 0.2) if 0 else (bh(f'foot.{x}'), 0, 0); ring(m.bits, c + V((0, -0.1, 0.02)), V((0, 1, 0.5)), 0.15 * m.fk * 0.8, 0.1, 0.02, WING, f'foot.{x}', sides=13)
    for t in (0.55, 0.75, 0.95): c, d, r = m.on('lowerarm.r', t); ring(m.bits, c, d + V((0, 0.1, 0.08)), r + 0.01, 0.09, 0.022, WING, 'lowerarm.r', sides=13)
    m.toeclaws(0.08, 0.06, 2); hl = m.staff(-0.14, 0.1, 0.026, LEATHER); ring(m.bits, hl(0, 0.11, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.06, 0.04, 0.03, METAL, 'hand.r', sides=10); m.blade(hl, [(-0.045, 0.045, 0.12), (-0.05, 0.05, 0.3), (-0.035, 0.05, 0.52), (0.02, 0.045, 0.72)], TRIM, th=0.022)
    def paint(b):
        sk = muscle(b, m, C3(b, ((30, 78, 22), (86, 172, 62), (162, 224, 122)), 6.0), rgb(44, 104, 34), 0.5); t = np.abs(np.mod(b.ax * 4.2 + 0.35 * np.sin(b.z * 9 + b.y * 12), 1) - 0.5); tat = ss(0.16, 0.11, t) * ss(0.05, 0.3, b.g) * (b.ax > bh('upperarm.l').x + 0.05) * (b.ax < abs(bh('lowerarm.l').x) + 0.3) * ss(-0.35, -0.1, b.up); sk = mix(sk, rgb(76, 32, 110), tat * 0.9)
        pu = C3(b, ((46, 6, 74), (122, 26, 168), (186, 92, 224))); ma = C3(b, ((44, 10, 14), (108, 34, 36), (158, 76, 70))); n = np.mod(np.arctan2(b.x - np.sign(b.x) * abs(bh('upperleg.l').x), -b.y + HP.y) * 1.2, 1); pat = ss(0.2, 0.15, np.abs(n - 0.5) + 0.35 * np.abs(np.mod(b.z * 2.6, 1) - 0.5)); ma = mix(ma, C3(b, ((40, 14, 66), (92, 46, 130), (140, 96, 170))), pat); ma = mix(ma, rgb(190, 130, 70), ss(0.03, 0.01, np.abs(np.abs(n - 0.5) + 0.35 * np.abs(np.mod(b.z * 2.6, 1) - 0.5) - 0.175)) * 0.6)
        return b.layer(sk, ((LEGS, np.where(b.z < bt('lowerleg.l').z + 0.1, sk, ma)), (HEAD, facepaint(b, m, sk, rgb(24, 40, 20), rgb(70, 90, 40))), (HAIR, HR3(b, ((130, 136, 146), (230, 232, 234), (255, 255, 255)))), (CLOTH, pu), (FIN, ma), (WING, C3(b, ((86, 76, 52), (176, 162, 122), (224, 214, 182)))), (LEATHER, C3(b, ((22, 16, 20), (62, 48, 52), (108, 88, 90)))), (PLATE, C3(b, ((34, 18, 12), (92, 54, 40), (146, 100, 78)))), (BONE, b.horn(rgb(120, 70, 50), rgb(206, 150, 116), rgb(246, 214, 186))), (METAL, b.metal(rgb(80, 60, 30), rgb(220, 186, 120))), (GEM, C3(b, ((70, 10, 8), (160, 40, 30), (216, 100, 80)))), (TRIM, b.metal(rgb(96, 100, 116), rgb(240, 242, 250))), (CLAW, b.horn(rgb(30, 30, 24), rgb(84, 84, 70), rgb(150, 150, 130))), (EYE, rgb(255, 170, 60) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.5)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
