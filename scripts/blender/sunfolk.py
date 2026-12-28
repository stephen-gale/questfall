# The Sunwell's bosses who share no other mob's body (templefolk.py's kit; the naaru on a rig of his own, outfliers.py's Own):
#
#   sathrovarr   a dread lord of shadow: hooves, tall horns, ragged wings from head to heel, plate the colour of night.
#   alythess     an eredar warlock: ram's horns, hooves, dark horned armour, skin like embers. Coat: sacrolash (violet).
#   muru         a naaru gone dark: blades of violet crystal hung round a star.
#   entropius    what is left of him: a black shape of a giant with a galaxy in his breast, ending in a spike.
#   kiljaeden    a red giant to the waist in a pool of gold light: a beard of feelers, horned shoulders alight, black and burning plate.
#
#   python scripts/blender/sunfolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png, the coats as <form>-<coat>_texture.png. (Briefs: models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from templefolk import *
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
def tube(m, P, r, pid, bone, n=14, **k): pipe(m, [curve_([V(p) for p in P], i / (n - 1)) for i in range(n)], r if callable(r) else (lambda t: r), pid, bone, **{'sides': 8, **k})


@form
def sathrovarr():
    m = stand('dreadlord', 'Sathrovarr', bones=wingbones(1.1)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.2, at=(0, -0.06, 0.21), brow=1.1, jaw=0.9, eye=(0.026, 0.01, 0.013)); hp = m.hp; m.ball(hp(0, 0.03, 0.1), (0.13, 0.14, 0.13), HEAD, 'head', g=0.5, seg=14)
    for s in (1, -1):
        tg(hp(0.12 * s, 0.02, 0.02), (1.0 * s, 0.35, 0.7), 0.4, 0.07, HEAD, flat=0.35, rings=7)
        tube(m, [hp(0.07 * s, -0.04, 0.14), hp(0.24 * s, 0.0, 0.3), hp(0.27 * s, 0.02, 0.56), hp(0.14 * s, -0.04, 0.8)], lambda t: 0.065 * (1 - 0.93 * t ** 1.5) * (1 + 0.06 * math.sin(50 * t)), CLAW, 'head', n=16); tg(hp(0.04 * s, -0.1, 0.15), (0.1 * s, 0.0, 1), 0.42, 0.05, CLAW, bend=V((0, 0.4, 0)), bendk=0.5)
    for s, x in SIDES:
        wings(m, s, x, [(1.75, 0.12, 0.25), (2.0, 0.18, -0.75), (1.7, 0.22, -1.75), (1.05, 0.25, -2.45), (0.4, 0.24, -2.3)], (0.04, 0.08, -0.9), arm=FUR, r=0.1, claw=CLAW)
        for i in range(3): m.shell(s, x, (-0.04 + 0.13 * i, 0, 0.13 - 0.07 * i), (0.24, 0.28 - 0.02 * i, 0.09), PLATE, 0.25 + 0.28 * i, 0.6, bone='chest' if i < 1 else f'upperarm.{x}')
        spikes(m, x, s, [((-0.02, 0.0, 0.2), (0.35, 0.1, 1), 0.46, 0.12), ((0.12, 0.05, 0.16), (0.8, 0.1, 0.8), 0.5, 0.12), ((0.24, 0.0, 0.04), (1, 0.0, 0.35), 0.4, 0.1), ((0.1, -0.2, 0.1), (0.7, -0.5, 0.7), 0.3, 0.09)], TRIM)
        m.cuff(f'lowerarm.{x}', 0.05, 1.0, 0.05, 0.06, PLATE, th=0.035); rings(m, f'lowerarm.{x}', (0.06, 0.97), 0.055, 0.05, 0.025, TRIM); tg(m.on(f'lowerarm.{x}', 0.35)[0] + V((0, 0, 0.12)), (-0.7 * s, 0, 1), 0.36, 0.1, TRIM, f'lowerarm.{x}', flat=0.4)
        m.cuff(f'upperleg.{x}', 0.2, 0.95, 0.03, 0.05, PLATE, sides=15); m.cuff(f'lowerleg.{x}', -0.02, 0.9, 0.06, 0.05, PLATE, sides=15); rings(m, f'lowerleg.{x}', (0.02, 0.9), 0.06, 0.05, 0.025, TRIM); tg(bh(f'lowerleg.{x}') + V((0, -0.2, -0.12)), (0, -0.2, 1), 0.42, 0.13, TRIM, f'lowerleg.{x}', flat=0.4)
    m.claws(0.3, 0.05, n=4, spread=0.12); hooves(m, 1.7)
    f = m.front(0, CH.z + 0.02) or CH; slab(m, sym([(0.0, CH.z - 0.3), (0.12, CH.z - 0.12), (0.3, CH.z + 0.12), (0.1, CH.z + 0.18), (0.0, CH.z + 0.08)]), f.y - 0.07, f.y + 0.0, PLATE, 'chest', 0.9)
    for z in (SP.z + 0.26, SP.z + 0.13, SP.z): m.band(z, 0.09, PLATE, 'spine', th=0.03)
    m.belt(0.1, 0.18, PLATE, th=0.06); m.belt(0.19, 0.04, TRIM, th=0.075); f = m.front(0, HP.z + 0.08) or HP; m.ball(f + V((0, -0.08, 0)), (0.12, 0.05, 0.12), TRIM, 'hips', g=0.8); m.ball(f + V((0, -0.12, 0)), (0.05, 0.03, 0.06), GEM, 'hips', g=1)
    for a in (0, math.pi): c, q = m.at(a, HP.z + 0.05); c = c or HP; N.panel(m.bits, [c + q * (0.06 + 0.12 * t) + V((0, 0, -0.05 - 1.15 * t)) for t in np.linspace(0, 1, 7)], 0.25, 0.028, CLOTH, 'hips', taper=0.15); [tg(c + q * 0.18 + V((0.09 * k, 0, -1.18)), (0.1 * k, 0, -1), 0.22 + 0.08 * (k == 0), 0.07, CLOTH, 'hips', flat=0.3) for k in (-1, 0, 1)]
    for s in (1, -1): [N.panel(m.bits, [p + q * (0.05 + 0.1 * t) + V((0, 0, -0.42 * t)) for t in np.linspace(0, 1, 4)], 0.17, 0.03, PLATE, f"upperleg.{'l' if s > 0 else 'r'}", taper=0.4) for p, q in (m.at(a * s, HP.z + 0.06) for a in (0.8, 1.5)) if p is not None]
    flap(m, idle=4, run=9, hit=12, chop=16, fall=40)
    def paint(b):
        c = ((20, 14, 40), (64, 48, 104), (124, 100, 176)); sk = muscle(b, m, C3(b, c, 4.0), rgb(*c[0]), 0.5); pl = b.metal(rgb(12, 10, 26), rgb(82, 72, 126)); tr = b.metal(rgb(30, 20, 58), rgb(150, 124, 206))
        return b.layer(sk, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(14, 8, 30), rgb(70, 40, 100))), (PLATE, mix(pl, tr, filigree(b, 4.0) * 0.5)), (TRIM, tr), (FUR, sk), (WING, mix(rgb(16, 8, 34), rgb(76, 46, 130), ss(0.0, 0.9, b.g)) * (0.7 + 0.4 * b.noise(5.0)) * b.occ), (CLOTH, mix(C3(b, ((12, 12, 44), (38, 40, 104), (80, 86, 168))), tr, ss(0.12, 0.05, b.g) * 0.6)), (CLAW, b.horn(rgb(12, 10, 20), rgb(48, 42, 66), rgb(130, 118, 160))), (GEM, rgb(190, 120, 255) * one(b)), (EYE, rgb(214, 150, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM], strength=0.8)


@form
def alythess():
    m = Man(KK, OUT, 'Alythess', leg=3.5, sh=0.27, arm=1.45, w=0.88, ak=0.72, lk=0.7, hk=0.95, fk=0.6, waist=0.84, female=True, more=trunk, toes=0, fingers=3, wide=1.15, digi=0.7, bend={'chest': 4, 'head': -4}, body_ratio=0.1); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.12, female=True, brow=0.6, jaw=0.8, eye=(0.024, 0.01, 0.013)); hp = m.hp; mane(m, 0.24, 0.05, n=10, a0=1.5, cap=(0.138, 0.152, 0.148)); m.ball(hp(0, 0.03, 0.24), (0.08, 0.09, 0.075), HAIR, 'head', g=0.8)
    for s in (1, -1):       # the ram's horns: a full turn beside the face, thick at the brow
        P = [hp(0.05 * s, -0.05, 0.17), hp(0.17 * s, 0.03, 0.23), hp(0.25 * s, 0.1, 0.1), hp(0.25 * s, 0.05, -0.09), hp(0.21 * s, -0.09, -0.13), hp(0.2 * s, -0.16, -0.02), hp(0.21 * s, -0.12, 0.05)]; tube(m, P, lambda t: 0.082 * (1 - 0.8 * t ** 1.4) * (1 + 0.09 * math.sin(75 * t)), CLAW, 'head', n=26, sides=9)
        tg(hp(0.13 * s, 0.0, -0.03), (0.6 * s, 0.1, -1), 0.2, 0.04, HEAD, flat=0.4)
    # a horned bodice, whole from collar to belt; a kilt of hide and plates
    N.girdle(m.bits, m.btree, CH.z + 0.02, 0.0, 0.36, 0.03, CLOTH, 'chest', far=0.5); N.girdle(m.bits, m.btree, SP.z + 0.06, 0.0, 0.34, 0.022, TUNIC, 'spine', far=0.5); m.belt(0.14, 0.12, CLOTH, th=0.03); ring(m.bits, HD + V((0, 0.02, -0.02)), m.up, 0.11, 0.09, 0.035, CLOTH, 'chest', sides=14)
    f = m.front(0, CH.z + 0.04) or CH
    for s in (1, -1): [tube(m, [f + V((0.03 * s, -0.045, -0.13 + 0.05 * k)), f + V((0.12 * s, -0.05, -0.08 + 0.08 * k)), f + V(((0.2 + 0.03 * k) * s, 0.02, 0.05 + 0.11 * k))], lambda t: 0.03 * (1 - 0.75 * t), BONE, 'chest', n=8, sides=6) for k in range(3)]
    for s, x in SIDES:
        [m.shell(s, x, (0.0 + 0.09 * i, 0, 0.08 - 0.06 * i), (0.16, 0.18, 0.07), PLATE, 0.3 + 0.3 * i, 0.6) for i in range(2)]; spikes(m, x, s, [((0.0, 0.0, 0.12), (0.3, 0.1, 1), 0.3, 0.075), ((0.1, 0.02, 0.09), (0.8, 0.1, 0.9), 0.36, 0.08), ((0.16, 0.0, 0.0), (1, 0, 0.3), 0.26, 0.065)], BONE)
        m.cuff(f'upperarm.{x}', 0.3, 1.02, 0.015, 0.02, LEATHER); m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.025, 0.05, PLATE); rings(m, f'lowerarm.{x}', (0.04, 0.96), 0.04, 0.04, 0.02, TRIM)
        for t, L in ((0.15, 0.46), (0.45, 0.36)): c, d, r = m.on(f'lowerarm.{x}', t); tg(c + V((0, 0.03, r + 0.01)), (-0.55 * s, 0.25, 1), L, 0.08, BONE, f'lowerarm.{x}', flat=0.45, bend=V((-s, 0, 0)), bendk=0.3)
        m.cuff(f'upperleg.{x}', 0.0, 1.0, 0.015, 0.02, LEATHER, sides=14); m.cuff(f'lowerleg.{x}', 0.0, 0.92, 0.035, 0.06, PLATE); rings(m, f'lowerleg.{x}', (0.02, 0.5, 0.92), 0.05, 0.04, 0.02, TRIM); [tg(bh(f'lowerleg.{x}') + V((0.05 * q * s, -0.13, -0.06)), (0.35 * q * s, -0.15, 1), 0.27, 0.07, PLATE, f'lowerleg.{x}', flat=0.4) for q in (-1, 1)]
    hooves(m, 1.15); m.skirt(HP.z + 0.1, HP.z - 0.36, 0.23, 0.34, TUNIC, wave=0.05, folds=9, legs=0.85, rows=5); m.belt(0.06, 0.09, PLATE, th=0.05); f = m.front(0, HP.z + 0.06) or HP; m.ball(f + V((0, -0.07, 0)), (0.075, 0.045, 0.075), GEM, 'hips', g=1)
    for a in (0, math.pi): c, q = m.at(a, HP.z + 0.03); c = c or HP; N.panel(m.bits, [c + q * (0.08 + 0.1 * t) + V((0, 0, -0.04 - 0.78 * t)) for t in np.linspace(0, 1, 6)], 0.13, 0.022, CLOTH, 'hips', taper=0.2)
    for s in (1, -1): [tg(p + q * 0.05, (0.45 * s, -0.1, -1), 0.4, 0.13, PLATE, f"upperleg.{'l' if s > 0 else 'r'}", flat=0.3) for p, q in (m.at(a * s, HP.z + 0.06) for a in (0.7, 1.3, 1.9)) if p is not None]
    COATS = {'alythess': (((92, 26, 8), (210, 86, 34), (250, 162, 90)), ((26, 12, 12), (72, 38, 32), (124, 78, 62)), ((40, 22, 18), (150, 100, 76)), ((14, 10, 16), (48, 34, 44), (110, 86, 92)), (255, 170, 60), (255, 230, 150)), 'sacrolash': (((36, 20, 78), (108, 78, 178), (174, 146, 226)), ((14, 8, 30), (48, 32, 84), (96, 74, 142)), ((28, 20, 52), (128, 106, 172)), ((14, 10, 24), (52, 40, 78), (116, 98, 150)), (120, 255, 110), (236, 160, 255))}
    def paint(b, C):
        s_, d_, p_, h_, e_, g_ = C; sk = C3(b, s_, 6.0); dk = C3(b, d_); pl = MT(b, p_[0], p_[1]); tr = mix(pl, rgb(*s_[2]), 0.35)
        return b.layer(np.where((b.z > SP.z - 0.2) & (b.z < CH.z + 0.1) & (b.ax < 0.26), dk, sk), ((LEGS, dk), (HEAD, facepaint(b, m, sk, rgb(*d_[0]), mix(rgb(*s_[0]), rgb(*s_[1]), 0.4))), (HAIR, HR3(b, h_)), (CLOTH, dk), (TUNIC, mix(dk, rgb(*s_[0]), 0.3)), (LEATHER, dk * 1.1), (PLATE, mix(pl, tr, filigree(b, 6.0) * 0.5)), (TRIM, tr), (BONE, b.horn(rgb(*p_[0]), rgb(*p_[1]), rgb(250, 230, 214))), (CLAW, b.horn(rgb(*d_[0]), mix(rgb(*p_[1]), rgb(*d_[1]), 0.3), rgb(214, 180, 160))), (GEM, rgb(*g_) * one(b)), (EYE, rgb(*e_) * one(b))))
    def every(b): K.save_tex(paint(b, COATS['sacrolash']), f'{OUT}/{FORM}-sacrolash_texture.png'); return paint(b, COATS['alythess'])
    m.paint(FORM, every, glow=[EYE, GEM], strength=0.8)


@form
def kiljaeden():
    # (no legs: he stands to the waist in the Sunwell, so the pool and the plate that ends in it hang from the root)
    m = Man(KK, OUT, 'Kiljaeden', leg=2.2, sh=0.56, arm=1.85, w=1.5, ak=1.25, lk=0.7, hk=1.8, fk=0.5, waist=0.9, toes=0, fingers=4, hump=0.7, spine=1.1, bend={'spine': 6, 'chest': 12, 'head': -14}, body_ratio=0.075, bones=wingbones(0.9)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.75, at=(0, -0.14, 0.24), brow=1.3, jaw=1.1, eye=(0.03, 0.012, 0.016)); hp = m.hp; m.ball(hp(0, 0.03, 0.11), (0.135, 0.15, 0.13), HEAD, 'head', g=0.6, seg=14)
    for s in (1, -1): tg(hp(0.12 * s, 0.02, 0.02), (1 * s, 0.4, 0.5), 0.3, 0.075, HEAD, flat=0.35, rings=7); [tg(hp(0.05 * k * s, -0.06 + 0.02 * k, 0.15), (0.15 * k * s, 0.1, 1), 0.2 - 0.02 * k, 0.05, CLAW, rings=4) for k in (1, 2)]
    for k in range(7): u = (k - 3) / 3; tube(m, [hp(0.075 * u, -0.12 + 0.04 * u * u, -0.12), hp(0.11 * u, -0.18, -0.3), hp(0.12 * u, -0.17, -0.5), hp(0.1 * u, -0.22, -0.72 + 0.16 * abs(u))], lambda t: 0.034 * (1 - 0.7 * t), HEAD, 'head', n=11, sides=6)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for i in range(3): m.shell(s, x, (-0.12 + 0.17 * i, 0, 0.17 - 0.07 * i), (0.28, 0.34 - 0.02 * i, 0.12), PLATE, 0.12 + 0.28 * i, 0.6, bone='chest' if i < 2 else f'upperarm.{x}')
        [tube(m, [u + V((a[0] * s, a[1], a[2])), u + V((b_[0] * s, b_[1], b_[2])), u + V((c_[0] * s, c_[1], c_[2]))], lambda t, r=r: r * (1 - 0.93 * t ** 1.5), BONE, 'chest' if a[0] < 0.2 else f'upperarm.{x}', n=10) for a, b_, c_, r in (((0.05, 0.05, 0.25), (0.35, 0.08, 0.6), (0.36, 0.0, 1.05), 0.12), ((0.22, 0.0, 0.2), (0.6, 0.0, 0.42), (0.75, -0.05, 0.75), 0.11), ((0.3, -0.05, 0.06), (0.65, -0.1, 0.1), (0.85, -0.2, 0.28), 0.1), ((-0.1, -0.2, 0.2), (-0.08, -0.42, 0.4), (0.0, -0.45, 0.68), 0.08))]
        m.ball(u + V((0.0, -0.05, 0.3)), (0.17, 0.17, 0.06), GLOW, 'chest', g=0.2)        # a brazier in each shoulder
        for k in range(6): a = 1.05 * k; tg(u + V((0.09 * math.cos(a), -0.05 + 0.09 * math.sin(a), 0.3)), (0.3 * math.cos(a), 0.3 * math.sin(a), 1), 0.42 + 0.12 * (k % 3), 0.11, GLOW, 'chest', part=m.hair, bend=V((0.3 * (-1) ** k, 0, 1)), bendk=0.5, rings=6)
        m.cuff(f'lowerarm.{x}', 0.15, 1.0, 0.07, 0.08, PLATE, th=0.045, sides=14); rings(m, f'lowerarm.{x}', (0.16, 0.97), 0.08, 0.06, 0.03, BONE); [tg(m.on(f'lowerarm.{x}', t)[0] + V((0, 0, 0.15)), (-0.6 * s, 0.1, 1), 0.36, 0.1, BONE, f'lowerarm.{x}') for t in (0.25, 0.6)]; rings(m, f'lowerarm.{x}', (0.55,), 0.085, 0.05, 0.02, GEM)
        # the wings, folded: two red pillars standing behind him
        wings(m, s, x, [(0.55, 0.12, 0.1), (0.75, 0.2, -1.0), (0.55, 0.25, -1.9), (0.1, 0.22, -2.1)], (0.0, 0.1, -0.9), arm=FUR, r=0.12, claw=CLAW)
    m.claws(0.36, 0.075, n=4, spread=0.16); y0 = (m.front(0, CH.z) or CH).y; links(m, [(-0.5, y0 + 0.12, CH.z + 0.3), (-0.25, y0 - 0.1, CH.z), (0, y0 - 0.12, CH.z - 0.2), (0.25, y0 - 0.1, CH.z), (0.5, y0 + 0.12, CH.z + 0.3)], 'chest', 0.055, TRIM); m.ball((0, y0 - 0.14, CH.z - 0.26), (0.09, 0.05, 0.1), BONE, 'chest', g=0.8)
    # black plate from the waist into the light, cracks of fire in it, a burning mask at the front
    H = HP.z + 0.12; lathe(m, (0, HP.y, H), (0, 0, -1), [(-0.02, 0.3), (0.0, 0.42), (0.2, 0.46), (0.22, 0.52), (0.5, 0.58), (0.52, 0.64), (H - 0.02, 0.78)], CLOTH, 'hips', 18)
    for i, z in enumerate((H - 0.22, H - 0.52)): [tg((math.sin(a) * (0.5 + 0.1 * i), HP.y - math.cos(a) * (0.5 + 0.1 * i), z), (0.5 * math.sin(a), -0.5 * math.cos(a), 1 if k % 2 else -1), 0.34, 0.14, PLATE, 'hips', flat=0.4, rings=4) for k in range(12) for a in [math.tau * (k + 0.5 * i) / 12]]
    c = V((0, HP.y - 0.55, H - 0.22)); m.ball(c, (0.2, 0.1, 0.24), PLATE, 'hips', g=0.8); [m.ball(c + V((0.08 * s, -0.085, 0.05)), (0.05, 0.03, 0.045), GEM, 'hips', g=1) for s in (1, -1)]; m.ball(c + V((0, -0.08, -0.1)), (0.1, 0.04, 0.05), GEM, 'hips', g=1); tg(c + V((0, -0.05, 0.15)), (0, -0.3, 1), 0.3, 0.1, GEM, 'hips', rings=4)
    n = 28; vs, fs, gs = [], [], []        # the well: a disc of light in a carved rim
    for j, (r, z) in enumerate(((0.0, 0.1), (0.9, 0.09), (1.55, 0.07))):
        for k in range(n): a = math.tau * k / n; vs.append(V((r * math.sin(a), r * math.cos(a) - 0.05, z))); gs.append(1 - 0.5 * j)
    fs = [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(2) for k in range(n)]; m.bits.add(vs, fs, FIN, gs, 'root'); lathe(m, (0, -0.05, 0), (0, 0, 1), [(0, 1.86), (0.09, 1.84), (0.13, 1.72), (0.11, 1.56), (0.0, 1.5)], METAL, 'root', 28)
    for leg in m.legs: [leg.data.vertices[v.index].co.__setitem__(slice(None), HP) for v in leg.data.vertices]
    flap(m, idle=2, run=4, hit=5, chop=6, fall=10)
    def paint(b):
        c = ((58, 10, 8), (126, 28, 20), (180, 70, 46)); sk = muscle(b, m, C3(b, c, 3.0), rgb(*c[0]), 0.55); pl = b.metal(rgb(12, 10, 12), rgb(84, 70, 70)); crk = ss(0.06, 0.02, np.abs(b.noise(3.0, 2, 5) - 0.5)); fire = mix(rgb(255, 110, 20), rgb(255, 230, 90), b.noise(4, 2, 3)); a = np.arctan2(b.x, -b.y); key = ss(0.35, 0.2, np.abs(np.mod(a * 12 / math.tau, 1) - 0.5)); wl = mix(rgb(255, 176, 30), rgb(255, 250, 170), ss(0.2, 0.9, b.g))
        return b.layer(sk, ((HEAD, facepaint(b, m, sk, rgb(50, 8, 8), rgb(100, 20, 16))), (LEGS, sk), (PLATE, mix(pl, fire, crk * 0.5)), (CLOTH, mix(pl, fire, np.maximum(crk, ss(0.05, 0.02, np.abs(np.mod(a * 9 / math.tau + 0.12 * np.sin(b.z * 30), 1) - 0.5)) * ss(0.9, 0.3, b.z / H)) * 0.95)), (BONE, b.horn(rgb(44, 32, 26), rgb(124, 102, 80), rgb(196, 176, 146))), (TRIM, b.metal(rgb(50, 40, 36), rgb(152, 132, 112))), (FUR, C3(b, ((60, 8, 8), (134, 32, 22), (190, 76, 50)))), (WING, mix(rgb(60, 8, 10), rgb(168, 44, 30), ss(0, 0.9, b.g)) * b.occ), (CLAW, b.horn(rgb(16, 10, 10), rgb(60, 44, 40), rgb(140, 116, 104))), (METAL, mix(b.metal(rgb(110, 60, 16), rgb(250, 196, 84)), rgb(120, 30, 24), key * 0.7)), (FIN, wl * one(b)), (GLOW, mix(rgb(255, 90, 10), rgb(255, 224, 90), b.g)), (GEM, rgb(255, 200, 50) * one(b)), (EYE, rgb(255, 226, 90) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM, GLOW, FIN], strength=0.7)


@form
def entropius():
    m = Man(KK, OUT, 'Entropius', leg=3.0, sh=0.46, arm=1.75, w=1.2, ak=0.78, lk=0.6, hk=1.25, fk=0.4, waist=0.7, toes=0, fingers=3, hump=0.2, spine=1.1, bend={'spine': 3, 'chest': 6, 'head': -4}, body_ratio=0.07); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    m.head((0, -0.04, 0.18), lambda hb: (hb(0, 0, 0.03, 0.12, 0.9, 1.0, 1.25), hb(0, -0.05, -0.08, 0.075, 0.9, 1, 1.1)), 1.2); hp = m.hp; [m.ball(hp(0.05 * s, -0.115, 0.04), (0.05, 0.022, 0.02), EYE, 'head', rot((0, 1, 0), 0.3 * s), g=1) for s in (1, -1)]
    F = lambda p, d, L, w, bone, pid=GLOW, **k: tg(p, d, L, w, pid, bone, part=m.hair, **{'flat': 0.45, 'rings': 8, 'bend': V((0, 0, 1)), 'bendk': 0.7, 'profile': lambda t: 0.55 + 1.2 * t - 1.75 * t ** 2.4, **k})
    for s, x in SIDES:       # two clouds of violet light, like wings, behind his head; shards at the shoulder
        for k in range(7): a = 0.15 + 0.26 * k; F(CH + V((0.12 * s, 0.24, 0.2)), (math.sin(a) * s, 0.35, math.cos(a)), 1.05 - 0.07 * k, 0.24, 'chest', GEM if k % 2 else GLOW)
        u = bh(f'upperarm.{x}'); [m.shell(s, x, (0.02 + 0.12 * i, 0, 0.1 - 0.07 * i), (0.22, 0.24, 0.1), PLATE, 0.4 + 0.3 * i, 0.6) for i in range(2)]; tg(u + V((0.02 * s, 0, 0.18)), (0.5 * s, 0.1, 1), 0.3, 0.13, PLATE, f'upperarm.{x}', flat=0.5); m.cuff(f'lowerarm.{x}', 0.1, 0.95, 0.03, 0.07, PLATE, sides=9); rings(m, f'lowerarm.{x}', (0.97,), 0.06, 0.04, 0.02, GEM)
        c, d = m.at(0.55 * s, HP.z + 0.0); c = c or HP; tg(c + V((0.1 * s, 0, 0)), (0.12 * s, 0, -1), 0.62, 0.14, FIN, 'hips', sides=5)
    m.claws(0.3, 0.05, n=4, spread=0.13); 
    tg(HP + V((0, 0, 0.18)), (0, 0, -1), HP.z + 0.06, 0.34, PLATE, 'hips', sides=7, rings=8, profile=lambda t: 0.7 + 1.3 * t * (t < 0.2) + (0.26 if t >= 0.2 else 0) - 0.95 * max(0, t - 0.2) / 0.8)
    for k in range(6): a = math.tau * k / 6 + 0.3; F(HP + V((0.2 * math.sin(a), 0.2 * math.cos(a), 0.05)), (0.6 * math.sin(a), 0.6 * math.cos(a), -0.4), 0.6, 0.12, 'hips', GEM)
    for leg in m.legs: [leg.data.vertices[v.index].co.__setitem__(slice(None), HP) for v in leg.data.vertices]
    def paint(b):
        bk = C3(b, ((6, 4, 18), (26, 18, 56), (74, 50, 134)), 4.0); bk = mix(bk, rgb(150, 90, 255), ss(0.55, 1.0, b.up) * 0.25); st = ss(0.72, 0.8, b.noise(16.0, 1, 4)); bk = mix(bk, rgb(200, 160, 255), st * 0.5)
        r = np.sqrt((b.x / 0.33) ** 2 + ((b.z - CH.z + 0.02) / 0.44) ** 2) + 0.35 * (b.noise(5.0, 3, 9) - 0.5); neb = mix(rgb(120, 70, 230), rgb(244, 226, 255), ss(0.75, 0.2, r) * (0.55 + 0.6 * b.noise(8.0, 3, 2))); bk = mix(bk, neb, ss(1.05, 0.7, r) * ss(0.0, 0.35, b.front))
        return b.layer(bk, ((HEAD, mix(rgb(30, 22, 110), rgb(110, 110, 255), ss(0, 0.6, b.front))), (LEGS, bk), (PLATE, mix(b.metal(rgb(8, 6, 22), rgb(70, 52, 128)), rgb(140, 90, 255), ss(0.8, 1, b.g) * 0.4)), (GLOW, mix(rgb(60, 20, 190), rgb(170, 110, 255), b.g)), (GEM, mix(rgb(70, 24, 170), rgb(210, 100, 255), b.g)), (FIN, mix(rgb(170, 130, 255), rgb(246, 236, 255), b.g)), (CLAW, b.horn(rgb(8, 6, 20), rgb(40, 28, 80), rgb(120, 90, 200))), (EYE, rgb(236, 240, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW, GEM, FIN], strength=0.7)


@form
def muru():
    # a naaru: no body, only long curved blades of crystal set about a star, mirrored left and right (a rig of its own)
    import outfliers as OF; from outfliers import Own, merge, sm; OF.OUT = OUT; done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k))
    C = V((0, 0, 2.1)); B = [('hips', C - V((0, 0, 0.3)), C, 'root'), ('head', C, C + V((0, 0, 0.5)), 'hips'), ('wing.*', C + V((0.2, 0, 0.1)), C + V((1.0, 0, 0.3)), 'hips'), ('low.*', C + V((0.12, 0, -0.2)), C + V((0.3, 0, -1.2)), 'hips')]
    def flesh(bl, tb): bl(C, 0.17, 1.0, 0.8, 1.5); bl(C + V((0, 0, 0.18)), 0.1, 1.0, 0.8, 1.6); bl(C - V((0, 0, 0.2)), 0.1, 1.0, 0.8, 1.6)
    o = Own('muru', B, flesh, soft=['head'], pos=0.1, voxel=0.026, ratio=0.14, ao=0.3)
    def blade(P, w, bone, pid=METAL, flat=0.45, n=14):       # a crescent of crystal, broad in the middle, keen at both ends, a bright core along it
        Q = [curve_([V(p) + C for p in P], i / (n - 1)) for i in range(n)]; r = [w * (0.06 + 0.94 * math.sin(math.pi * min(1, (i / (n - 1)) * 0.82 + 0.1)) ** 1.2) * (1 - 0.94 * (i / (n - 1)) ** 5) for i in range(n)]
        o.path(Q, r, pid, bone, sides=6, flat=flat, n0=(0, 1, 0)); o.path([q + V((0, -w * 0.4, 0)) for q in Q[1:-1]], [k * 0.42 for k in r[1:-1]], GEM, bone, sides=5, flat=0.6, n0=(0, 1, 0))
    for s, x in ((1, 'L'), (-1, 'R')):
        e = lambda *P: [(a * s, b, c) for a, b, c in P]; w, l = f'wing.{x}', f'low.{x}'
        blade(e((0.14, 0, 0.16), (0.52, -0.06, 0.62), (0.44, -0.08, 1.12), (0.12, -0.04, 1.42)), 0.17, 'head')             # the two that close over the top
        blade(e((0.2, 0.04, 0.1), (0.85, 0.02, 0.55), (1.3, 0.0, 1.0), (1.5, -0.05, 1.5)), 0.15, w)
        blade(e((0.22, 0.0, 0.02), (0.95, -0.05, 0.3), (1.35, -0.12, 0.05), (1.22, -0.2, -0.42), (0.86, -0.22, -0.62)), 0.19, w)    # the hooks at each side
        blade(e((0.26, 0.05, -0.04), (0.8, 0.08, -0.1), (1.25, 0.1, 0.45), (1.85, 0.1, 0.62)), 0.12, w)
        blade(e((0.2, 0.02, -0.12), (0.62, 0.0, -0.4), (0.68, -0.02, -0.85), (0.42, -0.04, -1.2)), 0.14, l)
        blade(e((0.09, -0.03, -0.24), (0.2, -0.05, -0.7), (0.17, -0.05, -1.25), (0.06, -0.03, -1.85)), 0.12, l)                   # the long pair below
        for p, q, r in (((0.5, 0.02, 1.35), (0.62, 0, 1.75), 0.06), ((1.62, 0, 0.1), (1.95, 0, -0.1), 0.055), ((0.98, 0, -0.95), (1.1, 0, -1.35), 0.055)): a, c = V((p[0] * s, p[1], p[2])) + C, V((q[0] * s, q[1], q[2])) + C; o.path([a, a.lerp(c, 0.4), c], [0.004, r, 0.004], GEM, w, sides=5)
    o.ball(C + V((0, -0.06, 0.04)), (0.17, 0.15, 0.24), GLOW, 'head', None, 1, 14, 10)
    for k in range(8): a = math.tau * k / 8; d = V((math.sin(a), -0.15, math.cos(a))); o.tg(C + d * 0.12 + V((0, -0.05, 0.04)), d, 0.6 if k % 2 == 0 else 0.34, 0.07, GLOW, 'head', rings=4)
    def paint(p):
        cr = mix(rgb(18, 10, 62), rgb(78, 54, 176), p.noise(4.0, 2, 3)); cr = mix(cr, rgb(170, 140, 255), ss(0.55, 0.95, p.up) * 0.5 + ss(0.62, 0.7, p.noise(9, 2, 5)) * 0.25) * (0.6 + 0.4 * p.occ)
        return p.layer(cr, ((METAL, cr), (GEM, mix(rgb(96, 60, 220), rgb(186, 150, 255), p.noise(5, 2, 3))), (GLOW, mix(rgb(236, 170, 230), rgb(255, 244, 255), p.g) * one(p))))
    o.paint(paint, glow=(GLOW, GEM), strength=0.6)
    R_ = lambda ax, d: (ax, math.radians(d)); Y = (0, 1, 0); X = (1, 0, 0); Z = (0, 0, 1); osc = lambda t, k=1, q=0.0: math.sin(math.tau * (t * k + q))
    fan = lambda a, b, y=0: {**{f'wing.{x}': ([R_(Y, -a * s), R_(Z, y * s)], None) for s, x in ((1, 'L'), (-1, 'R'))}, **{f'low.{x}': ([R_(Y, -b * s)], None) for s, x in ((1, 'L'), (-1, 'R'))}}
    idle = lambda t: merge(fan(5 * osc(t), 4 * osc(t, 1, 0.3), 5 * osc(t, 1, 0.15)), {'hips': ([], (0, 0, 0.09 * osc(t))), 'head': ([], (0, 0, 0.05 * osc(t, 1, 0.4)))})
    run = lambda t: merge(fan(9 * osc(t), 6 * osc(t, 1, 0.3), 8), {'hips': ([R_(X, 9)], (0, 0, 0.07 * osc(t)))})
    def bite(t): w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge(fan(-20 * w + 26 * h, -12 * w + 22 * h, -18 * w + 24 * h), {'hips': ([R_(X, -10 * w + 14 * h)], (0, 0.2 * w - 0.4 * h, 0.1 * w))})
    hit = lambda t: merge(fan(-14 * math.sin(math.pi * sm(t)), -10 * math.sin(math.pi * sm(t))), {'hips': ([R_(X, -10 * math.sin(math.pi * sm(t)))], (0, 0.16 * math.sin(math.pi * sm(t)), 0))})
    def death(t): k = sm(t / 0.7) ** 1.6; return merge(fan(-34 * k, -20 * k, 30 * k), {'hips': ([R_(X, -80 * k)], (0, 0, -1.85 * k))})
    o.clips(idle, run, bite, hit, death); N.finish = fin; [fin(*a, **k) for a, k in done]



@form
def geras():
    # G'eras of Shattrath City: a naaru whole, straight shards about a star, a crowned head of them above and two long blades below
    import outfliers as OF; from outfliers import Own, merge, sm; OF.OUT = OUT; done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k))
    C = V((0, 0, 2.5)); B = [('hips', C - V((0, 0, 0.3)), C, 'root'), ('head', C, C + V((0, 0, 0.5)), 'hips'), ('wing.*', C + V((0.2, 0, 0.1)), C + V((1.0, 0, 0.3)), 'hips'), ('low.*', C + V((0.12, 0, -0.2)), C + V((0.3, 0, -1.2)), 'hips')]
    def flesh(bl, tb): bl(C, 0.17, 1.0, 0.8, 1.5); bl(C + V((0, 0, 0.18)), 0.1, 1.0, 0.8, 1.6); bl(C - V((0, 0, 0.2)), 0.1, 1.0, 0.8, 1.6)
    o = Own('folk_geras_naaru', B, flesh, soft=['head'], pos=0.1, voxel=0.026, ratio=0.14, ao=0.3)
    def blade(P, w, bone, pid=METAL, flat=0.45, n=14):       # a crescent of crystal, broad in the middle, keen at both ends, a bright core along it
        Q = [curve_([V(p) + C for p in P], i / (n - 1)) for i in range(n)]; r = [w * (0.06 + 0.94 * math.sin(math.pi * min(1, (i / (n - 1)) * 0.82 + 0.1)) ** 1.2) * (1 - 0.94 * (i / (n - 1)) ** 5) for i in range(n)]
        o.path(Q, r, pid, bone, sides=6, flat=flat, n0=(0, 1, 0)); o.path([q + V((0, -w * 0.4, 0)) for q in Q[1:-1]], [k * 0.42 for k in r[1:-1]], GEM, bone, sides=5, flat=0.6, n0=(0, 1, 0))
    for s, x in ((1, 'L'), (-1, 'R')):
        e = lambda *P: [(a * s, b, c) for a, b, c in P]; w, l = f'wing.{x}', f'low.{x}'
        def shard(P, W, bone, core=True):       # a flat plate of violet crystal, keen at its end, lit along its middle
            Q = [V(p) + C for p in e(*P)]; o.path(Q, W, METAL, bone, sides=6, flat=0.3, n0=(0, 1, 0)); core and o.path([q + V((0, -w_ * 0.22, 0)) for q, w_ in zip(Q[:-1], W)], [w_ * k for w_, k in zip(W, [0.5, 0.3, 0.22, 0.1][-len(W) + 1:] if len(W) < 5 else [0.5, 0.3, 0.2, 0.02])], GEM, bone, sides=5, flat=0.5, n0=(0, 1, 0))
        shard([(0.1, 0, 0.18), (0.36, -0.03, 0.42), (0.7, -0.05, 0.66)], [0.03, 0.12, 0.01], w)                                         # close about the star
        shard([(0.28, 0.05, 0.16), (0.95, 0.05, 0.58), (1.36, 0.05, 0.86), (1.62, 0.05, 1.02)], [0.02, 0.075, 0.09, 0.006], w)             # the lances out and up
        shard([(1.22, -0.02, 0.36), (0.98, -0.02, 0.12), (0.72, -0.02, -0.2), (0.62, -0.02, -0.62), (0.46, -0.02, -1.3)], [0.012, 0.22, 0.15, 0.17, 0.008], w)      # the great wings
        shard([(0.26, 0.06, -0.12), (0.8, 0.07, -0.52), (1.2, 0.07, -0.8), (1.42, 0.07, -1.02)], [0.02, 0.08, 0.14, 0.006], l)              # the lances out and down
        shard([(0.1, 0, -0.3), (0.17, 0, -0.95), (0.27, 0, -1.65), (0.3, 0, -2.05), (0.52, 0, -2.36)], [0.02, 0.1, 0.17, 0.19, 0.01], l)      # the long pair below
        shard([(0.1, 0, 0.62), (0.44, 0, 0.78), (0.66, 0, 1.0)], [0.02, 0.12, 0.01], 'head'); shard([(0.12, 0, 1.0), (0.2, 0, 1.3), (0.14, 0, 1.55)], [0.05, 0.12, 0.04], 'head')
        shard([(0.06, 0.02, 1.42), (0.4, 0.02, 1.34), (0.92, 0.02, 1.38)], [0.06, 0.13, 0.006], 'head'); shard([(0.04, 0.02, 1.64), (0.3, 0.02, 1.64), (0.56, 0.02, 1.68)], [0.05, 0.08, 0.006], 'head')
        o.ball(V((0.42 * s, -0.08, 1.14)) + C, (0.1, 0.07, 0.13), GLOW, 'head', None, 1, 12, 8)
        o.path([C + V((0.36 * s * math.cos(t), 0, 1.76 + 0.26 * math.sin(t))) for t in (i * math.pi / 14 for i in range(8))], [0.06] * 8, GLOW, 'head', sides=6, flat=0.5, n0=(0, 1, 0))
    o.ball(C + V((0, -0.06, 0.04)), (0.17, 0.15, 0.24), GLOW, 'head', None, 1, 14, 10)
    for k in range(8): a = math.tau * k / 8; d = V((math.sin(a), -0.15, math.cos(a))); o.tg(C + d * 0.12 + V((0, -0.05, 0.04)), d, 0.6 if k % 2 == 0 else 0.34, 0.07, GLOW, 'head', rings=4)
    def paint(p):
        cr = mix(rgb(58, 34, 104), rgb(128, 78, 176), p.noise(4.0, 2, 3)); cr = mix(cr, rgb(170, 140, 255), ss(0.55, 0.95, p.up) * 0.5 + ss(0.62, 0.7, p.noise(9, 2, 5)) * 0.25) * (0.6 + 0.4 * p.occ)
        return p.layer(cr, ((METAL, cr), (GEM, mix(rgb(236, 120, 170), rgb(255, 196, 190), p.noise(5, 2, 3))), (GLOW, mix(rgb(255, 196, 160), rgb(255, 250, 236), p.g) * one(p))))
    o.paint(paint, glow=(GLOW, GEM), strength=0.6)
    R_ = lambda ax, d: (ax, math.radians(d)); Y = (0, 1, 0); X = (1, 0, 0); Z = (0, 0, 1); osc = lambda t, k=1, q=0.0: math.sin(math.tau * (t * k + q))
    fan = lambda a, b, y=0: {**{f'wing.{x}': ([R_(Y, -a * s), R_(Z, y * s)], None) for s, x in ((1, 'L'), (-1, 'R'))}, **{f'low.{x}': ([R_(Y, -b * s)], None) for s, x in ((1, 'L'), (-1, 'R'))}}
    idle = lambda t: merge(fan(5 * osc(t), 4 * osc(t, 1, 0.3), 5 * osc(t, 1, 0.15)), {'hips': ([], (0, 0, 0.09 * osc(t))), 'head': ([], (0, 0, 0.05 * osc(t, 1, 0.4)))})
    run = lambda t: merge(fan(9 * osc(t), 6 * osc(t, 1, 0.3), 8), {'hips': ([R_(X, 9)], (0, 0, 0.07 * osc(t)))})
    def bite(t): w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge(fan(-20 * w + 26 * h, -12 * w + 22 * h, -18 * w + 24 * h), {'hips': ([R_(X, -10 * w + 14 * h)], (0, 0.2 * w - 0.4 * h, 0.1 * w))})
    hit = lambda t: merge(fan(-14 * math.sin(math.pi * sm(t)), -10 * math.sin(math.pi * sm(t))), {'hips': ([R_(X, -10 * math.sin(math.pi * sm(t)))], (0, 0.16 * math.sin(math.pi * sm(t)), 0))})
    def death(t): k = sm(t / 0.7) ** 1.6; return merge(fan(-34 * k, -20 * k, 30 * k), {'hips': ([R_(X, -80 * k)], (0, 0, -1.85 * k))})
    o.clips(idle, run, bite, hit, death); N.finish = fin; [fin(*a, **k) for a, k in done]


if __name__ == '__main__': FORMS[sys.argv[-1]]()
