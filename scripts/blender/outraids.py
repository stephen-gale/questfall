# The bosses and guards of Karazhan, Gruul's Lair and Magtheridon's Lair that aren't of the household (karafolk.py) or mounted (naxxbeasts.py):
#
#   arcaneguard  the tower's golem: a broad shield of a breast, a small domed head, shoulder wings splayed out, an hourglass of light for a
#                waist, great clear hands, square boots with a spike at the knee. Violet; coat: curator (pale stone and turquoise).
#   malchezaar   a blue-grey man'ari prince: bald, long-eared, tendrils at the chin, curled bronze shoulders, hooves, an axe.
#   blackhand    the orcs' king of the chessboard: black plate edged red, white horns off the shoulders, a red topknot, a cleaver.
#   maulgar      an ogre king: a crown of flesh horns, one roaring mouth, horned shoulders, a chain, red studded bracers and apron, a stone maul.
#   warder       an orc woman in a red hood, laced leathers and a long skirt, a mace. channeler: a wide pale hat, violet robes, a long blade.
#   fleshbeast   a hunched bag of muscle on two long arms, a mouth for a face under a fan of bone, tails for legs. Coat: greater (blue).
#   brutallus    the same beast in green war plate: a long blade for each hand, green fire for a crown, no wings.
#   magtheridon  a pit lord: four pillars for legs, a man's trunk before them, tusks, horns, small wings, a great double glaive.
#                Coat: azgalor (red and black).
#
#   python scripts/blender/outraids.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png, the coats as <form>-<coat>_texture.png. (Briefs: models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_beast = sys.argv[-1] in ('fleshbeast', 'magtheridon', 'brutallus')
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
if not _beast:
    from karafolk import *
    from karafolk import C3, HR3, MT, FORMS as _K, coated, spikes, ears, gauss, slab, sym, seam, links, curve_, visage, facepaint, trunk, hooves, mane, beard, hornat, shoes, skullat, muscle, TUNIC, FAIR
    _K.clear()


@form
def arcaneguard():
    m = Man(KK, OUT, 'Arcaneguard', leg=2.9, sh=0.62, arm=1.6, w=1.0, ak=0.8, lk=0.8, hk=1.0, fk=1.0, bend={'chest': 4, 'head': -4}, wide=1.8, spine=1.25); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; z = CH.z + 0.2
    # the breast: a shield, wide at the shoulder, two plates laid over it; a small dome for a head with a slot of light
    slab(m, sym([(0.0, z - 0.42), (0.2, z - 0.36), (0.52, z - 0.02), (0.62, z + 0.2), (0.36, z + 0.32)]), -0.3, 0.28, METAL, 'chest', 0.8); slab(m, sym([(0.0, z - 0.3), (0.14, z - 0.24), (0.42, z + 0.04), (0.5, z + 0.2), (0.2, z + 0.26)]), -0.38, -0.2, PLATE, 'chest', 0.84); slab(m, sym([(0.0, z - 0.16), (0.12, z - 0.06), (0.24, z + 0.14), (0.1, z + 0.18)]), -0.43, -0.3, METAL, 'chest', 0.84)
    hz = z + 0.36; K.lathe(m.bits, V((0, -0.04, hz - 0.12)), V((0, -0.06, 1)), [(0, 0.1), (0.0, 0.17), (0.12, 0.175), (0.22, 0.14), (0.3, 0.07), (0.33, 0.0)], PLATE, 'head', sides=10); m.ball((0, -0.185, hz + 0.02), (0.1, 0.035, 0.02), EYE, 'head', g=1); slab(m, sym([(0.0, hz - 0.1), (0.07, hz - 0.08), (0.1, hz + 0.0), (0.0, hz - 0.01)]), -0.25, -0.1, METAL, 'head', 0.85); tg((0, -0.1, hz + 0.14), (0, 0.2, 1), 0.14, 0.05, METAL, sides=5)
    # what holds it: a cut stone of light between breast and hips, arcs either side
    sc = V((0, -0.04, SP.z + 0.02)); [tg(sc + V((0, 0, 0.02 * q)), (0, 0, q), 0.26, 0.13, GLOW, 'spine', sides=6, rings=4, profile=lambda t: 1 - t) for q in (1, -1)]; [tg(sc, (math.cos(a), 0.0, math.sin(a)), 0.34, 0.03, GLOW, 'spine', sides=4, rings=4) for a in (0.35, 2.8, -0.35, -2.8)]
    h0 = HP.z; slab(m, sym([(0.0, h0 - 0.24), (0.12, h0 - 0.14), (0.3, h0 + 0.06), (0.24, h0 + 0.16), (0.0, h0 + 0.12)]), -0.2, 0.2, METAL, 'hips', 0.8); slab(m, sym([(0.0, h0 - 0.12), (0.1, h0 + 0.0), (0.12, h0 + 0.1), (0.0, h0 + 0.08)]), -0.26, -0.14, PLATE, 'hips', 0.85)
    for s, x in SIDES:
        ua, ue, la, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}'); ul, ll, f = bh(f'upperleg.{x}'), bh(f'lowerleg.{x}'), bh(f'foot.{x}'); fl = lambda P: [(s * a, b) for a, b in P][::s]
        # the shoulder's wing: a long plate splayed out and up from the breast, a thinner one laid on it
        slab(m, fl([(0.66, z + 0.5), (0.96, z + 0.62), (1.24, z + 0.3), (1.36, z - 0.12), (1.08, z - 0.08), (0.86, z + 0.16)]), -0.16, 0.16, METAL, 'chest', 0.86); slab(m, fl([(0.78, z + 0.46), (0.95, z + 0.52), (1.16, z + 0.26), (1.26, z - 0.02), (1.1, z + 0.0), (0.94, z + 0.2)]), -0.21, 0.21, PLATE, 'chest', 0.86)
        m.ball(ua + V((0.02 * s, 0, 0)), (0.14, 0.13, 0.13), LEATHER, f'upperarm.{x}', g=0.4); c = ua.lerp(ue, 0.62); tg(c - V((0.16 * s, 0, 0)), (s, 0, 0), 0.42, 0.11, GLOW, f'upperarm.{x}', sides=5, rings=5, profile=lambda t: 1 - abs(2 * t - 1) ** 1.4 * 0.95)
        # the forearm: a bell of plate with a fin; a hand like a mitten of glass, four square fingers
        d = (ha - la).normalized(); K.lathe(m.bits, la - d * 0.04, d, [(0, 0.06), (0.0, 0.15), (0.2, 0.21), (0.42, 0.25), (0.48, 0.2), (0.48, 0.05)], METAL, f'lowerarm.{x}', sides=8); vs = [la + V((s * a, q, b)) for q in (-0.05, 0.05) for a, b in ((0.0, 0.16), (-0.1, 0.46), (0.34, 0.46), (0.72, 0.24))]; m.bits.add(vs, [(0, 1, 2, 3)[::-s], (4, 5, 6, 7)[::s]] + [(j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j)[::s] for j in range(4)], TRIM, [0.5, 1.0, 1.0, 0.8] * 2, f'lowerarm.{x}')
        block(m, ha.lerp(he, 0.6), (0.24, 0.26, 0.13), V((s, 0, 0)), V((0, 1, 0)), WING, f'hand.{x}'); [block(m, he + V((0.2 * s, 0.14 * (k - 1.4), -0.05)), (0.2, 0.062, 0.062), V((s, 0, -0.35)).normalized(), V((0, 1, 0)), WING, f'hand.{x}') for k in range(4)]; block(m, ha.lerp(he, 0.7) + V((0, -0.23, -0.05)), (0.17, 0.07, 0.06), V((s * 0.7, -0.5, -0.3)).normalized(), V((0, 0, 1)), WING, f'hand.{x}')
        # the leg: a plain thigh, a spike at the knee, a square boot that widens to the floor
        dt = ll - ul; K.lathe(m.bits, ul.lerp(ll, 0.12), dt.normalized(), [(0, 0.05), (0, 0.14), (dt.length * 0.75, 0.19), (dt.length * 0.8, 0.1)], METAL, f'upperleg.{x}', sides=7); n0 = ll.z + 0.06; K.lathe(m.bits, V((ll.x, ll.y, n0)), V((0, 0, -1)), [(0, 0.05), (0, 0.2), (0.12, 0.23), (n0 - 0.24, 0.23), (n0 - 0.2, 0.27), (n0 - 0.02, 0.29), (n0, 0.1)], METAL, f'lowerleg.{x}', sides=8)
        slab(m, [(ll.x + a * s, b) for a, b in ((-0.12, n0 * 0.35), (0.12, n0 * 0.35), (0.15, n0 * 0.75), (0.0, n0 + 0.3), (-0.15, n0 * 0.75))][::s], ll.y - 0.3, ll.y - 0.17, PLATE, f'lowerleg.{x}', 0.8); block(m, V((f.x, f.y - 0.22, 0.09)), (0.23, 0.3, 0.09), V((1, 0, 0)), V((0, 1, 0)), METAL, f'foot.{x}')
    COATS = {'violet': (((62, 52, 104), (168, 158, 206)), ((44, 24, 142), (128, 96, 232)), (226, 216, 255), ((70, 50, 150), (170, 150, 244)), (236, 120, 255), (255, 170, 90)), 'curator': (((104, 100, 112), (226, 214, 206)), ((20, 96, 116), (92, 206, 220)), (240, 255, 255), ((80, 120, 150), (190, 226, 240)), (150, 230, 255), (120, 255, 255))}
    def paint(b, C):
        st, pl, ln, gl, gw, ey = C; n = b.noise(4.0, 3, 5); q = np.clip(0.25 * n + 0.45 * ss(-0.3, 0.9, b.up) + 0.3 * b.g, 0, 1); f = lambda c: mix(rgb(*c[0]), rgb(*c[1]), q); run = ss(0.026, 0.012, np.abs(b.noise(2.6, 2, 8) - 0.5)); s_ = mix(f(st), rgb(*pl[1]), run * 0.8); s_ = mix(s_, rgb(*st[0]) * 0.7, ss(0.5, 0.0, b.z) * 0.35); p_ = mix(f(pl), rgb(*ln), np.maximum(ss(0.85, 1.0, b.g) * 0.7, ss(0.03, 0.014, np.abs(b.noise(3.4, 2, 4) - 0.5)) * 0.6))
        return b.layer(s_ * b.occ, ((METAL, s_ * b.occ), (PLATE, p_ * b.occ), (TRIM, mix(rgb(110, 60, 44), rgb(250, 190, 150), q) * b.occ), (LEATHER, rgb(*st[0]) * 0.5 * b.occ), (WING, f(gl) * b.occ), (GLOW, mix(rgb(*gw), one(b), b.g * 0.6)), (EYE, rgb(*ey) * one(b))))
    def every(b): K.save_tex(paint(b, COATS['curator']), f'{OUT}/{FORM}-curator_texture.png'); return paint(b, COATS['violet'])
    N.finish(FORM, [m.bits.build(smooth=False)], every, glow=[EYE, GLOW], strength=0.6)


@form
def malchezaar():
    m = Man(KK, OUT, 'Malchezaar', leg=3.3, sh=0.5, arm=1.6, w=1.35, ak=1.2, lk=1.05, hk=1.4, fk=0.7, waist=0.72, toes=0, fingers=3, wide=1.5, digi=0.8, hump=0.6, spine=1.1, bend={'spine': 2, 'chest': 6, 'head': -8}, body_ratio=0.07); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.2, at=(0, -0.08, 0.22), brow=1.0, jaw=1.05, eye=(0.024, 0.009, 0.013)); hp = m.hp; m.ball(hp(0, 0.03, 0.12), (0.12, 0.14, 0.12), HEAD, 'head', g=0.6, seg=14)
    for s in (1, -1): tg(hp(0.12 * s, 0.02, 0.02), (0.8 * s, 0.45, 0.75), 0.42, 0.075, HEAD, flat=0.35, rings=7)
    for k in range(5): u = (k - 2) / 2; pipe(m, [curve_([hp(0.06 * u, -0.12 + 0.02 * u * u, -0.13), hp(0.08 * u, -0.17, -0.27), hp(0.1 * u, -0.15, -0.42), hp(0.09 * u, -0.2, -0.54 + 0.08 * abs(u))], i / 9) for i in range(10)], lambda t: 0.026 * (1 - 0.7 * t), HEAD, 'head', sides=6)
    for s, x in SIDES:
        # the shoulders: a wide bronze saddle, its outer end rolled up in a beast's curl, ridges across it
        for i in range(4): m.shell(s, x, (-0.12 + 0.13 * i, 0, 0.15 - 0.05 * i), (0.17, 0.27 - 0.02 * i, 0.12), PLATE if i % 2 == 0 else LEATHER, 0.1 + 0.25 * i, 0.7, bone='chest' if i < 2 else f'upperarm.{x}')
        u = bh(f'upperarm.{x}'); pipe(m, [curve_([u + V((0.05 * s, -0.12, 0.26)), u + V((0.3 * s, -0.12, 0.34)), u + V((0.5 * s, -0.06, 0.34)), u + V((0.62 * s, -0.04, 0.28)), u + V((0.66 * s, -0.06, 0.16))], i / 15) for i in range(16)], lambda t: 0.13 * (1 - 0.35 * t), PLATE, 'chest', sides=8); spikes(m, x, s, [((-0.08, 0.1, 0.24), (0.2, 0.3, 1), 0.3, 0.09), ((0.12, 0.1, 0.22), (0.7, 0.3, 0.9), 0.3, 0.09)], TRIM, 'chest')
        m.cuff(f'lowerarm.{x}', 0.12, 1.0, 0.07, 0.03, PLATE, th=0.04, sides=13); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.06, 0.06, 0.035, TRIM, f'lowerarm.{x}', sides=13) for t in (0.12, 0.95)]; tg(m.on(f'lowerarm.{x}', 0.3)[0] + V((0, 0, 0.12)), (-0.6 * s, 0, 1), 0.28, 0.1, TRIM, f'lowerarm.{x}', flat=0.4)
        m.cuff(f'lowerleg.{x}', 0.0, 0.85, 0.06, 0.03, PLATE, th=0.04, sides=13); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.05, 0.06, 0.035, TRIM, f'lowerleg.{x}', sides=13) for t in (0.0, 0.45, 0.85)]; tg(bh(f'lowerleg.{x}') + V((0, -0.17, -0.08)), (0, -0.15, 1), 0.3, 0.12, TRIM, f'lowerleg.{x}', flat=0.4)
    hooves(m, 1.35); m.belt(0.06, 0.28, CLOTH, th=0.05); m.belt(0.2, 0.05, TRIM, th=0.07); f = m.front(0, HP.z + 0.05) or HP; m.ball(f + V((0, -0.06, 0)), (0.1, 0.04, 0.09), PLATE, 'hips', g=0.9)
    for k in range(9): a = -2.0 + 4.0 * k / 8; p, q = m.at(a, HP.z + 0.03); p is not None and N.panel(m.bits, [p + q * (0.04 + 0.08 * t) + V((0, 0, -0.04 - (0.46 if k % 2 else 0.6) * t)) for t in np.linspace(0, 1, 5)], 0.17, 0.02, CLOTH, 'hips' if k in (3, 4, 5) else f"upperleg.{'l' if a > 0 else 'r'}", taper=0.35)
    hl = m.staff(-0.5, 0.95, 0.034, LEATHER)
    for q in (1, -1): m.blade(hl, [(0.03 * q, 0.14 * q, 0.42), (0.03 * q, 0.4 * q, 0.3), (0.03 * q, 0.56 * q, 0.5), (0.03 * q, 0.6 * q, 0.68), (0.03 * q, 0.42 * q, 0.92), (0.03 * q, 0.12 * q, 0.84)], METAL, th=0.03)
    tg(hl(0, 0.92, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.3, 0.07, METAL, 'hand.r', flat=0.4)
    def paint(b):
        c = ((30, 32, 50), (92, 96, 126), (156, 162, 192)); sk = C3(b, c, 2.6); sk = muscle(b, m, sk, rgb(*c[0]), 0.55); br = MT(b, (58, 40, 26), (196, 156, 96)); dk = MT(b, (28, 24, 34), (112, 98, 104)); cl = C3(b, ((22, 16, 10), (70, 52, 34), (124, 98, 66))); pat = ss(0.09, 0.03, np.abs(np.abs(np.sin(b.z * 15 + 3 * b.ax)) - 0.45)); cl = mix(cl, rgb(214, 172, 80) * b.occ, pat * 0.75)
        return b.layer(sk, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(20, 24, 40), rgb(60, 66, 92))), (PLATE, dk), (TRIM, br), (LEATHER, C3(b, ((20, 16, 20), (66, 54, 60), (116, 100, 102)))), (CLOTH, cl), (CLAW, b.horn(rgb(20, 18, 26), rgb(66, 60, 76), rgb(140, 132, 150))), (METAL, MT(b, (46, 48, 58), (206, 208, 222))), (EYE, rgb(140, 255, 70) * one(b))))
    m.paint(FORM, paint, strength=0.8)


def orcface(m, k=1.2, at=(0, -0.08, 0.18), female=False, brow=1.0):
    """An orc's head: a sloped brow, a flat nose, a great jaw with tusks standing up from it, long ears."""
    j = 0.8 if female is True else 1.15
    def sculpt(hb):
        hb(0, 0.03, 0.06, 0.13, 0.95, 1.05, 1.0); hb(0, -0.05, -0.03, 0.105, 1.05, 0.95, 1.0); hb(0, -0.115, 0.055, 0.04, 2.2, 0.8, 0.6 * brow); hb(0, -0.15, -0.01, 0.028, 1.3, 1, 1.0); hb(0, -0.09, -0.105, 0.075, 1.3 * j, 1.05, 0.75)
        for s in (1, -1): hb(0.052 * s, -0.14, 0.02, 0.026, 1.15, 0.8, 0.7, neg=True); hb(0.085 * s, -0.07, -0.02, 0.04)
    m.head(at, sculpt, k, ratio=0.2, smooth=2); m.eyes(0.052, 0.02, (0.02, 0.01, 0.012), -0.2)
    for s in (1, -1): m.tg(m.hp(0.045 * s, -0.16, -0.085), (0.15 * s, -0.15, 1), 0.06 if female else 0.12, 0.018 if female else 0.032, BONE, rings=4); m.tg(m.hp(0.12 * s, 0.0, 0.0), (1.0 * s, 0.4, 0.3), 0.2, 0.06, HEAD, flat=0.4)


@form
def blackhand():
    m = Man(KK, OUT, 'Blackhand', leg=2.9, sh=0.46, arm=1.5, w=1.12, ak=1.05, lk=1.0, hk=1.5, fk=1.35, waist=0.95, toes=0, fingers=3, wide=1.55, hump=0.8, bend={'spine': 3, 'chest': 8, 'head': -10}, body_ratio=0.07); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    orcface(m, 1.4, at=(0, -0.12, 0.2)); hp = m.hp; [tg(hp(0.03 * math.sin(k * 2.1), 0.05 + 0.02 * k, 0.17), (0.25 * math.sin(k * 2.1), 0.3 + 0.12 * k, 1), 0.3 - 0.02 * k, 0.06, HAIR, part=m.hair, bend=V((0, 1, -0.4)), bendk=0.9) for k in range(6)]; ring(m.bits, hp(0, 0.06, 0.17), V((0, 0.2, 1)), 0.05, 0.05, 0.025, TRIM, 'head', sides=10)
    K.lathe(m.bits, HD + V((0, -0.02, -0.08)), V((0, -0.15, 1)), [(0, 0.32), (0.1, 0.27), (0.18, 0.25), (0.16, 0.2)], PLATE, 'chest', sides=16); ring(m.bits, HD + V((0, -0.05, 0.08)), V((0, -0.15, 1)), 0.25, 0.035, 0.025, FIN, 'chest', sides=16)
    # the breastplate, ridged; an upright blade of steel by each side of his neck; shoulders with one white horn as thick as his arm
    N.girdle(m.bits, m.btree, CH.z - 0.02, 0.0, 0.42, 0.05, PLATE, 'chest', far=0.56); [N.girdle(m.bits, m.btree, zz, 0.045, 0.035, 0.03, FIN, 'chest' if zz > SP.z + 0.25 else 'spine', far=0.58) for zz in (CH.z - 0.06, CH.z - 0.25)]; N.girdle(m.bits, m.btree, SP.z + 0.05, 0.0, 0.32, 0.04, LEATHER, 'spine', far=0.58)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); fl = lambda P: [(s * (abs(u.x) + a_), u.z + b_) for a_, b_ in P][::s]
        slab(m, fl([(-0.2, 0.02), (-0.16, 0.34), (-0.02, 0.32), (0.4, 0.2), (0.46, 0.06), (0.1, -0.02)]), -0.24, 0.24, PLATE, 'chest', 0.8); slab(m, fl([(-0.12, 0.1), (-0.12, 0.66), (0.0, 0.42), (0.04, 0.16)]), -0.09, 0.09, METAL, 'chest', 0.9); [tg(u + V((0.24 * s, 0.1 * q, 0.14)), (1.0 * s, 0.25 * q, e), 0.72, 0.17, BONE, 'chest', rings=6, sides=6, flat=0.7) for q, e in ((-1, 0.3), (1, -0.2))]; pipe(m, [curve_([u + V((-0.02 * s, -0.27, 0.34)), u + V((0.2 * s, -0.27, 0.24)), u + V((0.42 * s, -0.25, 0.16))], i / 9) for i in range(10)], lambda t: 0.022, FIN, 'chest', sides=6)
        m.cuff(f'upperarm.{x}', 0.5, 1.0, 0.03, 0.05, PLATE, th=0.03, sides=14); m.cuff(f'lowerarm.{x}', 0.05, 1.0, 0.04, 0.08, PLATE, th=0.04, sides=14); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.07, 0.035, 0.025, FIN, f'lowerarm.{x}', sides=14) for t in (0.1, 0.98)]; h = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.5); m.ball(h + V((0, 0, 0.03)), (0.17, 0.17, 0.1), PLATE, f'hand.{x}', g=0.7)
        m.cuff(f'upperleg.{x}', 0.2, 0.92, 0.04, 0.05, PLATE, th=0.04, sides=14); m.cuff(f'lowerleg.{x}', 0.0, 1.0, 0.05, 0.05, PLATE, th=0.04, sides=14); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.06, 0.04, 0.03, FIN, f'lowerleg.{x}', sides=14) for t in (0.05, 0.5, 0.95)]; f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.27, 0.09), (0.16, 0.2, 0.11), FIN, f'toes.{x}', g=0.6); m.ball((f.x, f.y - 0.1, 0.13), (0.18, 0.32, 0.14), PLATE, f'foot.{x}', g=0.5)
    m.belt(0.05, 0.16, FIN, th=0.05); m.skirt(HP.z + 0.04, HP.z - 0.24, 0.32, 0.37, PLATE, wave=0.02, folds=6, legs=0.85, rows=4)
    hl = m.staff(-0.2, 0.2, 0.034, LEATHER); m.blade(hl, [(-0.12, 0.14, 0.18), (-0.08, 0.16, 0.34), (-0.1, 0.22, 0.6), (-0.08, 0.3, 0.86), (0.1, 0.24, 1.15), (0.2, 0.22, 1.2)], METAL, th=0.03); [tg(hl(0, 0.18, 0), hl(q, 0.25, 0) - hl(0, 0, 0), 0.24, 0.05, BONE, 'hand.r') for q in (1, -1)]
    def paint(b):
        sk = C3(b, ((54, 74, 10), (134, 168, 40), (196, 220, 92)), 5.0); pl = MT(b, (14, 14, 24), (86, 86, 112)); rd = MT(b, (92, 10, 14), (220, 56, 52)); lt = C3(b, ((16, 14, 20), (48, 44, 58), (92, 86, 104)))
        return b.layer(np.where(b.z > HD.z, sk, lt), ((LEGS, lt), (HEAD, mix(sk, rgb(40, 56, 10), gauss(b.ax - 0.052 * m.hs, 0.03 * m.hs) * gauss(b.z - m.HC.z - 0.02 * m.hs, 0.022 * m.hs) * (b.front > 0) * 0.8)), (HAIR, HR3(b, ((50, 6, 6), (150, 24, 20), (216, 70, 50)))), (PLATE, pl), (FIN, rd), (TRIM, MT(b, (120, 80, 20), (240, 200, 96))), (LEATHER, lt), (METAL, MT(b, (90, 100, 124), (246, 250, 255))), (BONE, b.horn(rgb(150, 124, 116), rgb(234, 218, 208), rgb(255, 252, 246))), (EYE, rgb(255, 120, 50) * one(b))))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def maulgar():
    m = Man(KK, OUT, 'Maulgar', leg=2.0, sh=0.62, arm=1.7, w=1.6, ak=1.4, lk=1.55, hk=1.9, fk=1.8, waist=1.3, toes=3, fingers=3, wide=1.8, belly=1.75, hump=1.5, spine=1.2, bend={'spine': 3, 'chest': 10, 'head': -12}, body_ratio=0.06); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):      # a wedge of a head, bald, the mouth thrown open
        hb(0, 0.03, 0.07, 0.135, 0.95, 1.05, 1.05); hb(0, -0.06, -0.02, 0.105, 1.1, 1.0, 1.0); hb(0, -0.115, 0.075, 0.045, 2.0, 0.8, 0.6); hb(0, -0.155, 0.02, 0.034, 1.2, 1, 1.0); hb(0, -0.09, -0.17, 0.08, 1.3, 1.05, 0.7); hb(0, -0.165, -0.1, 0.055, 1.25, 1.2, 1.1, neg=True)
        for s in (1, -1): hb(0.055 * s, -0.14, 0.04, 0.027, 1.2, 0.8, 0.7, neg=True); hb(0.095 * s, -0.06, -0.09, 0.05, 0.8, 1, 1.6)
    m.head((0, -0.27, 0.24), sculpt, 1.7, ratio=0.2, smooth=2); hp = m.hp; m.eyes(0.055, 0.04, (0.022, 0.011, 0.013), -0.35); m.ball(hp(0, -0.09, -0.1), (0.13, 0.09, 0.11), MOUTH, 'head', g=0)
    for k in range(6): u = (k - 2.5) / 2.5; tg(hp(0.06 * u, -0.155 + 0.02 * u * u, -0.045), (0, -0.05, -1), 0.05, 0.02, BONE, rings=3); tg(hp(0.065 * u, -0.155 + 0.02 * u * u, -0.15), (0, -0.05, 1), 0.09 if k in (0, 5) else 0.05, 0.024, BONE, rings=3)
    [tg(hp(x_, y_, z_), d, L, 0.06, CLAW, rings=5) for x_, y_, z_, d, L in ((0.06, -0.03, 0.17, (0.25, -0.1, 1), 0.34), (-0.06, -0.03, 0.17, (-0.25, -0.1, 1), 0.34), (0, 0.05, 0.19, (0, 0.2, 1), 0.38), (0.11, 0.06, 0.12, (0.7, 0.2, 0.7), 0.2), (-0.11, 0.06, 0.12, (-0.7, 0.2, 0.7), 0.2))]; [m.ball(hp(0.14 * s, 0.02, 0.0), (0.03, 0.05, 0.08), HEAD, 'head') for s in (1, -1)]
    for s, x in SIDES:
        spikes(m, x, s, [((-0.2, 0.12, 0.26), (0.2, 0.4, 1), 0.34, 0.13), ((0.02, 0.1, 0.27), (0.5, 0.3, 1), 0.38, 0.14), ((0.2, 0.08, 0.2), (0.9, 0.25, 0.8), 0.32, 0.13)], CLAW); m.cuff(f'lowerarm.{x}', 0.35, 1.0, 0.06, 0.06, FIN, th=0.05, sides=15); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.06, 0.08, 0.05, FUR, f'lowerarm.{x}', sides=15) for t in (0.33, 1.0)]
        c, d, r = m.on(f'lowerarm.{x}', 0.68); [m.ball(c + V((0, math.sin(a), math.cos(a))) * (r + 0.1), 0.045, METAL, f'lowerarm.{x}', g=1, seg=8, rings=5) for a in np.linspace(0, 6.28, 8)[:-1]]
    links(m, [p + V((0, -0.05, 0)) for p in (m.at(a, z)[0] for a, z in ((-1.1, CH.z + 0.3), (-0.6, CH.z + 0.12), (0.0, CH.z - 0.1), (0.7, SP.z + 0.15), (1.4, SP.z))) if p is not None], 'spine', 0.075, METAL); links(m, [p + V((0, 0.05, 0)) for p in (m.at(a, z)[0] for a, z in ((-1.8, CH.z + 0.35), (-2.6, CH.z + 0.1), (2.8, SP.z + 0.3), (2.0, SP.z + 0.05))) if p is not None], 'spine', 0.075, METAL)
    m.toeclaws(0.08, 0.1, 3); m.belt(-0.02, 0.2, FIN, th=0.07); m.skirt(HP.z, HP.z - 0.42, 0.45, 0.55, FIN, wave=0.03, folds=7, legs=0.85, rows=4, gap=0.3); f = m.front(0, HP.z - 0.02) or HP; N.panel(m.bits, [f + V((0, -0.07 - 0.04 * t, 0.05 - 0.62 * t)) for t in np.linspace(0, 1, 5)], 0.24, 0.03, FIN, 'hips', taper=0.15); [m.ball(f + V((q * 0.1, -0.12 - 0.02 * i, -0.08 - 0.16 * i)), 0.04, METAL, 'hips', g=1, seg=8, rings=5) for i in range(3) for q in (-1, 1)]
    # the maul: a post of banded stone, a spike above, four about it
    hl = m.staff(-0.35, 0.75, 0.05, LEATHER); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); K.lathe(m.bits, hl(0, 0.55, 0), d, [(0, 0.05), (0.0, 0.2), (0.12, 0.26), (0.14, 0.33), (0.6, 0.33), (0.62, 0.26), (0.74, 0.18), (0.76, 0.0)], METAL, 'hand.r', sides=6); tg(hl(0, 1.25, 0), d, 0.42, 0.12, METAL, 'hand.r', sides=5); [tg(hl(0, 0.92, 0) + (hl(math.cos(a), 0, math.sin(a)) - hl(0, 0, 0)) * 0.27, hl(math.cos(a), 0, math.sin(a)) - hl(0, 0, 0), 0.28, 0.1, METAL, 'hand.r', sides=5) for a in np.linspace(0, 6.28, 5)[:-1]]
    def paint(b):
        c = ((104, 44, 28), (198, 114, 78), (236, 172, 128)); sk = C3(b, c, 2.4); sk = mix(sk, rgb(190, 88, 66) * b.occ, ss(0.56, 0.72, b.noise(1.8, 3, 5)) * 0.5); sk = muscle(b, m, sk, rgb(*c[0]), 0.3); rd = C3(b, ((74, 14, 10), (170, 48, 34), (220, 100, 72)), 4.0); hd = mix(sk, rgb(110, 44, 30), gauss(b.ax - 0.055 * m.hs, 0.03 * m.hs) * gauss(b.z - m.HC.z - 0.04 * m.hs, 0.022 * m.hs) * (b.front > 0) * 0.7)
        return b.layer(sk, ((LEGS, sk), (HEAD, hd), (CLAW, b.horn(rgb(150, 66, 50), rgb(210, 130, 100), rgb(246, 206, 176))), (FIN, rd), (FUR, b.fur(rgb(110, 84, 70), rgb(206, 184, 164), rgb(250, 240, 226))), (LEATHER, C3(b, ((40, 26, 18), (106, 76, 54), (156, 124, 94)))), (METAL, MT(b, (38, 38, 42), (150, 146, 146))), (BONE, b.horn(rgb(150, 124, 80), rgb(232, 214, 170), rgb(255, 250, 226))), (MOUTH, rgb(96, 10, 12) * one(b)), (EYE, rgb(255, 210, 120) * one(b))))
    m.paint(FORM, paint, strength=0.6)


def orcwoman(hat):
    m = Man(KK, OUT, 'Orcwoman', leg=2.9, sh=0.24, arm=1.3, w=0.86, ak=0.78, lk=0.5, hk=0.95, fk=0.95, waist=0.95, toes=0 if hat else 3, fingers=3, female=True, more=trunk, bend={'spine': 2, 'chest': 4, 'head': -4}, body_ratio=0.1); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    orcface(m, 1.05, at=(0, -0.05, 0.2), female=True, brow=0.8); hp = m.hp
    if hat: K.lathe(m.bits, hp(0, 0.01, 0.09), V((0, 0.08, 1)), [(0.03, 0.1), (-0.04, 0.4), (-0.02, 0.41), (0.1, 0.24), (0.22, 0.08), (0.27, 0.0)], PLATE, 'head', sides=22); mane(m, 0.5, 0.06, n=9, a0=1.4, cap=(0.14, 0.15, 0.13))
    else: K.lathe(m.bits, hp(0, 0.05, -0.2), V((0, -0.06, 1)), [(0, 0.24), (0.1, 0.16), (0.16, 0.165)], TUNIC, 'chest', sides=16); m.ball(hp(0, 0.045, 0.06), (0.165, 0.17, 0.19), TUNIC, 'head', g=0.4, seg=16, rings=10)
    for s, x in SIDES:
        if hat: m.cuff(f'upperarm.{x}', 0.0, 0.7, 0.02, 0.05, CLOTH, sides=13); m.cuff(f'lowerarm.{x}', 0.3, 1.0, 0.03, 0.12, CLOTH, sides=14); c, d, r = m.on(f'lowerarm.{x}', 0.99); ring(m.bits, c, d, r + 0.11, 0.05, 0.02, FIN, f'lowerarm.{x}', sides=14)
        else:
            [tg(bh(f'upperarm.{x}') + V((0.02 * s, 0.09 * k, 0.1)), (0.9 * s, 0.35 * k, 0.1), 0.24, 0.12, LEATHER, f'upperarm.{x}', flat=0.35, bend=V((0, 0, -1)), bendk=0.8) for k in (-1, 0, 1)]; c, d, r = m.on(f'upperarm.{x}', 0.75); ring(m.bits, c, d, r + 0.004, 0.07, 0.022, LEATHER, f'upperarm.{x}', sides=13)
            m.cuff(f'lowerarm.{x}', 0.15, 0.95, 0.03, 0.03, LEATHER, sides=13); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.03, 0.045, 0.022, METAL, f'lowerarm.{x}', sides=13) for t in (0.3, 0.8)]
    m.skirt(HP.z + 0.14, 0.09, 0.27, 0.52 if hat else 0.46, CLOTH, wave=0.05, folds=8, legs=0.55, n=28, rows=7); m.belt(0.14, 0.1, FIN if hat else LEATHER, th=0.035); f = m.front(0, HP.z + 0.14) or HP; hat or m.ball(f + V((0, -0.05, 0)), (0.08, 0.03, 0.065), METAL, 'hips', g=0.9); hat or [tg(p + q * 0.03, V((q.x * 0.2, q.y * 0.2, -1)), 0.3 + 0.06 * (k % 2), 0.11, LEATHER, 'hips', flat=0.25, rings=4) for k, (p, q) in enumerate(m.at(a, HP.z + 0.13) for a in np.linspace(-1.4, 1.4, 6)) if p is not None]; shoes(m, k=0.8) if hat else m.toeclaws(0.05, 0.035, 3)
    if hat: [tg(p + q * 0.03, V((q.x * 0.25, q.y * 0.25, -1)), 0.34 + 0.1 * (k % 2), 0.1, FIN, 'hips', flat=0.25, rings=4) for k, (p, q) in enumerate(m.at(a, HP.z + 0.13) for a in np.linspace(-2.6, 2.6, 10)) if p is not None]; hl = m.staff(-0.5, 0.28, 0.026, LEATHER); [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.03, 0.06, 0.012, FIN, 'hand.r', sides=9) for y in (-0.4, -0.2, 0.0, 0.2)]; m.blade(hl, [(-0.035, 0.035, 0.3), (-0.03, 0.035, 0.8), (-0.01, 0.05, 1.2), (0.05, 0.06, 1.35)], METAL, th=0.018)
    else: hl = m.staff(-0.2, 0.5, 0.026, LEATHER); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); K.lathe(m.bits, hl(0, 0.36, 0), d, [(0, 0.03), (0.02, 0.07), (0.1, 0.05), (0.16, 0.1), (0.28, 0.12), (0.36, 0.08), (0.38, 0.0)], TRIM, 'hand.r', sides=7); [tg(hl(0, 0.55, 0), hl(math.cos(a), 0.4, math.sin(a)) - hl(0, 0, 0), 0.22, 0.05, METAL, 'hand.r', flat=0.4) for a in np.linspace(0, 6.28, 5)[:-1]]
    def paint(b):
        sk = C3(b, ((28, 66, 14), (96, 160, 52), (166, 220, 104)), 6.0); rd = C3(b, ((44, 6, 8), (122, 24, 26), (180, 66, 58))); lt = C3(b, ((34, 20, 12), (98, 64, 40), (152, 112, 76))); vi = C3(b, ((28, 10, 40), (82, 42, 98), (140, 92, 156)), 4.0); ol = C3(b, ((30, 28, 14), (84, 80, 48), (134, 128, 84)), 4.0)
        if hat: body = np.where((b.z > HD.z - 0.02) | (b.ax > abs(bh('hand.l').x) - 0.02), sk, vi); cl = mix(vi, rgb(26, 22, 40) * b.occ, (b.z < 0.32) * (0.5 + 0.5 * np.sign(np.sin(np.arctan2(b.x, -b.y) * 26))) * 0.8); hd = sk
        else: vee = b.ax < 0.02 + 0.45 * np.clip(b.z - CH.z + 0.05, 0, 1); lace = (np.abs(np.abs(np.mod(b.z * 9, 1) - 0.5) * 0.22 - b.ax) < 0.014) & (b.front > 0) & (b.z < CH.z + 0.1); body = np.where((b.z > CH.z + 0.16) | (vee & (b.front > 0) & (b.z > CH.z - 0.04)) | (b.ax > 0.24), sk, lt); body = np.where(lace, rgb(196, 160, 110) * one(b), body); a = np.arctan2(b.x, -b.y); cl = mix(ol, rd, ss(0.06, 0.03, np.abs(np.abs(a) - 0.42))); cl = mix(cl, lt * 0.6, (np.abs(a) < 0.4) * 0.8)
        return b.layer(body, ((LEGS, sk), (HEAD, mix(sk, rgb(18, 44, 12), gauss(b.ax - 0.052 * m.hs, 0.028 * m.hs) * gauss(b.z - m.HC.z - 0.02 * m.hs, 0.02 * m.hs) * (b.front > 0) * 0.8)), (HAIR, HR3(b, ((10, 8, 10), (40, 34, 40), (88, 80, 90)))), (CLOTH, cl), (TUNIC, rd), (FIN, rd if not hat else C3(b, ((90, 10, 24), (190, 40, 54), (240, 100, 100)))), (LEATHER, lt), (PLATE, C3(b, ((84, 92, 120), (184, 192, 214), (240, 244, 252)), 4.0)), (TRIM, MT(b, (150, 96, 20), (255, 220, 110))), (METAL, MT(b, (70, 74, 84), (212, 216, 224))), (CLAW, b.horn(rgb(40, 40, 20), rgb(120, 120, 70), rgb(220, 220, 170))), (BONE, b.horn(rgb(150, 124, 80), rgb(232, 214, 170), rgb(255, 250, 226))), (EYE, rgb(255, 90, 40) * one(b))))
    m.paint(FORM, paint, strength=0.5)
@form
def warder(): orcwoman(False)
@form
def channeler(): orcwoman(True)


def beasts():
    FORM_ = sys.argv[-1]
    global FORMS
    from naxxbeasts import Own, curve, crawler, S, TAU, SIDES, X_, Y_, Z_, rad, rot, one, ss, K, N, V, rgb, MOUTH, EYE, CLAW, HIDE2, METAL, CLOTH, GEM, BONE, FLESH, PLATE, gauss, skullat, hoop, lathe, OUT, FORMS as _N
    import naxxbeasts as NB, numpy as np, math
    mix = NB.mix; _N.clear()

    def fleshbeast():
        LF, LB = ((0.42, -0.1, 1.45), (0.95, -0.25, 0.95), (0.95, -0.75, 0.0)), ((0.2, 0.45, 0.4), (0.5, 0.95, 0.12), (0.75, 1.55, 0.0))
        B = [('hips', (0, 0.4, 0.6), (0, 0.0, 1.35), 'root'), ('head', (0, -0.25, 1.4), (0, -0.9, 1.15), 'hips'), ('tail', (0, 0.55, 0.35), (0, 1.5, 0.1), 'hips')] + [q for n, L in (('f', LF), ('b', LB)) for q in ((f'leg{n}.*', L[0], L[1], 'hips'), (f'toe{n}.*', L[1], L[2], f'leg{n}.*'))]
        def flesh(bl, tb):
            bl((0, 0.1, 1.35), 0.46, 1.05, 1.0, 1.0); bl((0, 0.35, 0.95), 0.4, 1.0, 1.0, 1.1); bl((0, 0.45, 0.45), 0.36, 1.15, 1.1, 0.9); bl((0, -0.35, 1.35), 0.36, 0.95, 1.0, 1.05); bl((0, -0.62, 1.05), 0.33, 0.95, 0.75, 1.5); tb((0, 0.6, 0.35), (0, 1.6, 0.08), 0.2, 0.04, 8)
            for s in (1, -1): bl((0.42 * s, -0.05, 1.42), 0.27); tb((0.45 * s, -0.08, 1.4), (0.95 * s, -0.25, 0.95), 0.22, 0.15, 7); tb((0.95 * s, -0.25, 0.95), (0.96 * s, -0.7, 0.12), 0.17, 0.11, 7); bl((0.96 * s, -0.8, 0.08), 0.15, 1.1, 1.5, 0.55); tb((0.2 * s, 0.5, 0.35), (0.5 * s, 0.95, 0.12), 0.2, 0.14); tb((0.5 * s, 0.95, 0.12), (0.8 * s, 1.55, 0.05), 0.13, 0.03, 7); tb((0.25 * s, 0.1, 0.3), (0.7 * s, -0.35, 0.05), 0.17, 0.03, 7)
        o = Own('fleshbeast', B, flesh, soft=['hips', 'head', 'tail'] + [f'{a}{n}.{x}' for a in ('leg', 'toe') for n in 'fb' for x in 'LR'], voxel=0.024, ratio=0.13, ao=0.3); tg = o.tg; c = V((0, -0.84, 0.98)); o.ball(c + V((0, 0.04, 0)), (0.25, 0.1, 0.44), MOUTH, 'head', g=0, seg=16, rings=10); o.path([c + V((0.29 * math.sin(a), 0.03, 0.47 * math.cos(a))) for a in np.linspace(0, TAU, 21)], [0.07] * 21, FLESH, 'head', sides=7)
        for k in range(14): a = TAU * k / 14; p = c + V((0.25 * math.sin(a), 0.0, 0.43 * math.cos(a))); tg(p, (-0.55 * math.sin(a), -0.55, -0.6 * math.cos(a)), 0.3 if k in (1, 13, 6, 8) else 0.18, 0.045, BONE, 'head')
        for s in (1, -1): tg(c + V((0.24 * s, -0.02, -0.34)), (0.6 * s, -0.75, 0.9), 0.62, 0.08, BONE, 'head', bend=V((0, 0, 1)), bendk=0.6)
        for y, z, w, L, bn in ((-0.62, 1.55, 0.2, 0.42, 'head'), (-0.36, 1.68, 0.3, 0.6, 'head'), (0.02, 1.78, 0.36, 0.55, 'hips'), (0.42, 1.55, 0.3, 0.42, 'hips'), (0.72, 1.05, 0.22, 0.3, 'hips')):
            for q in (-1, 0, 1): tg((0.42 * w * q, y, z - 0.03 * abs(q)), (0.3 * q, 0.25 + 0.7 * max(0, y), 1), L * (1 - 0.18 * abs(q)), 0.5 * w, BONE, bn, flat=0.35, rings=5, sides=6, profile=lambda t: 0.9 + 0.35 * t if t < 0.95 else 0.7)
        for s, x in SIDES: [tg((0.96 * s + 0.09 * q, -0.98, 0.07), (0.4 * q, -1, 0.0), 0.26, 0.055, FLESH, f'toef.{x}') for q in (-1, 0, 1)]
        PAL = {'red': (((74, 10, 34), (178, 48, 62), (232, 116, 110)), (90, 30, 110)), 'greater': (((8, 14, 44), (42, 58, 112), (110, 128, 184)), (196, 40, 30))}
        def paint(p, C=PAL['red']):
            hd = p.hide(*(rgb(*c_) for c_ in C[0]), 2.6) * p.occ; hd = mix(hd, rgb(*C[1]) * p.occ, np.maximum(ss(0.5, 0.75, p.noise(1.7, 2, 6)) * 0.5, np.maximum(ss(1.25, 1.75, p.z), ss(0.4, 0.1, p.z)) * 0.8)); spot = ss(0.66, 0.74, p.noise(9.0, 2, 3)) * ss(0.9, 1.4, p.z); hd = mix(hd, rgb(236, 180, 210) if C is PAL['red'] else rgb(110, 210, 240), spot * 0.7); hd = mix(hd, rgb(214, 40, 36) * p.occ, ss(0.35, 0.05, p.z) * ss(-0.3, -0.7, p.y) * 0.4)
            return p.layer(hd, ((FLESH, p.hide(rgb(96, 8, 14), rgb(212, 50, 46), rgb(250, 130, 110)) * p.occ), (BONE, p.horn(rgb(150, 110, 84), rgb(236, 216, 184), rgb(255, 252, 240))), (MOUTH, mix(rgb(40, 0, 6), rgb(150, 16, 20), p.g) * one(p))))
        def every(p): K.save_tex(paint(p, PAL['greater']), f'{OUT}/fleshbeast-greater_texture.png'); return paint(p)
        o.paint(every, glow=(), strength=0); crawler(o, [('legf', 1, 0), ('toef', -0.5, 0.12), ('legb', -0.5, 0), ('toeb', 0.3, 0.02)], ['tail'], idle=2.5, swing=24, bob=0.06, fall=0.5, lie=0, roll=40, spread=14, rear=20, lunge=0.5, sway=3)

    def brutal(o, s, x, H):
        tg = o.tg; ARM_ = 31; a, b = V((1.42 * s, -0.86, 2.3)), V((1.5 * s, -1.4, 1.8)); d = (b - a).normalized(); e = V((0, 0, 1)) - d * d.z; e.normalize(); w = d.cross(e)
        lathe(o, a.lerp(b, 0.3), d, [(0, 0.24), (0.0, 0.34), (0.5, 0.4), (0.62, 0.3), (0.62, 0.1)], PLATE, f'fore.{x}', 12)
        pts = [(0.35, 0.3), (0.7, 0.46), (1.3, 0.5), (1.9, 0.34), (2.6, -0.12), (2.0, -0.12), (1.72, -0.3), (1.5, -0.14), (1.2, -0.38), (1.0, -0.18), (0.7, -0.36), (0.35, -0.24)]; R = [b + d * (q - 0.2) - e * k for q, k in pts]; c = sum(R, V((0, 0, 0))) / len(R); n = len(R); I = [c.lerp(r, 0.72) for r in R]; t = w * 0.07
        o.bits.add(R + [i + t for i in I] + [i - t for i in I], [f for j in range(n) for f in ((j, (j + 1) % n, n + (j + 1) % n, n + j), ((j + 1) % n, j, 2 * n + j, 2 * n + (j + 1) % n))] + [tuple(range(n, 2 * n)), tuple(range(2 * n, 3 * n))[::-1]], METAL, [1.0] * n + [0.3] * 2 * n, f'fore.{x}')
        for q in (0.15, 0.5): tg(b + d * q + w * 0.0 + e * 0.2, e * 1.0 - d * 0.4, 0.5, 0.17, ARM_, f'fore.{x}', flat=0.4)
        u = V((0.86 * s, -0.8, 3.2)); [tg(u + V((dx * s, dy, 0.2)), (ex * s, ey, 1), L, 0.24, PLATE, 'chest' if dx < 0.2 else f'arm.{x}', flat=0.35, bend=V((s, 0, 0)), bendk=0.4) for dx, dy, ex, ey, L in ((-0.1, 0.1, 0.2, 0.1, 0.85), (0.2, 0.1, 0.8, 0.1, 0.9), (0.4, -0.1, 1.4, -0.1, 0.7))]; tg(u + V((0.02 * s, 0.1, 0.5)), (0.12 * s, 0, 1), 0.85, 0.15, GEM, 'chest', bend=V((s, 0, 0)), bendk=0.4)
    def apron(o):       # his crown of green fire, a glowing gorget, the great shield of a belly plate, plate down his flanks
        tg = o.tg; ARM_ = 31; H = V((0, -1.3, 3.4)); [tg(H + V((0.11 * (k - 2), 0.02 + 0.06 * (k % 2), 0.2)), (0.22 * (k - 2), 0.15, 1), 0.7 - 0.09 * abs(k - 2), 0.17, GEM, 'head', bend=V((0.4 * (-1) ** k, 0, 0.6)), bendk=0.6, rings=6) for k in range(5)]
        hoop(o, H + V((0, 0.12, -0.3)), (0, -0.45, 1), 0.44, 0.16, 0.08, PLATE, 'chest', 18); hoop(o, H + V((0, 0.08, -0.42)), (0, -0.45, 1), 0.47, 0.05, 0.05, GEM, 'chest', 18)
        for z, r in ((2.78, 0.7), (2.5, 0.72)): hoop(o, V((0, -0.82, z)), (0, -0.12, 1), r, 0.16, 0.06, CLOTH, 'chest', 20)
        for pts, y, pid in (([(0, 0.95), (0.3, 1.1), (0.52, 1.5), (0.62, 2.1), (0.5, 2.5), (0.2, 2.4), (-0.2, 2.4), (-0.5, 2.5), (-0.62, 2.1), (-0.52, 1.5), (-0.3, 1.1)], -1.5, PLATE), ([(0, 1.15), (0.24, 1.4), (0.36, 1.95), (0.2, 2.25), (-0.2, 2.25), (-0.36, 1.95), (-0.24, 1.4)], -1.6, ARM_), ([(0, 1.35), (0.15, 1.6), (0.2, 1.95), (0, 2.1), (-0.2, 1.95), (-0.15, 1.6)], -1.66, PLATE)):
            n = len(pts); y_ = lambda a, k: y + 0.5 * a * a + k; vs = [V((a, y_(a, 0.0), z)) for a, z in pts] + [V((a, y_(a, 0.14), z)) for a, z in pts]; o.bits.add(vs, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)], pid, [0.9] * n + [0.3] * n, 'hips')
        for s in (1, -1): [tg((0.12 * s, -1.64, 1.2 + 0.36 * k), (0.8 * s, 0.35, 0.9), 0.62, 0.11, ARM_, 'hips', flat=0.5, bend=V((-s, 0, 1)), bendk=0.3) for k in range(3)]; [o.ball((0.72 * s, -0.1 + 0.52 * k, 1.95), (0.16, 0.34, 0.46), PLATE, 'hips', turn=rot(Y_, -0.25 * s), g=0.7) for k in range(4)]; [tg((0.8 * s, -0.1 + 0.52 * k, 1.7), (0.5 * s, 0, -1), 0.55, 0.2, CLOTH, 'hips', flat=0.3) for k in range(4)]
        for i in range(6): q = K.hit(o.bt, V((0, 0.0 + 0.4 * i, 5)), V((0, 0, -1)))[0]; q and tg(q - V((0, 0, 0.05)), (0, 0.6, 1), 0.5 - 0.05 * i, 0.2, PLATE, 'hips' if i < 4 else 'tail', flat=0.5)

    def magtheridon():
        BRUT = FORM_ == 'brutallus'      # (Brutallus: the same beast in green war plate, a blade for each hand, his crown alight, no wings)
        ARM_, HORN_, WEB, SKIN2 = 31, 29, 30, 28; LF, LB = ((0.62, -0.75, 1.7), (0.74, -0.95, 0.9), (0.76, -0.95, 0.0)), ((0.6, 1.2, 1.6), (0.76, 1.35, 0.85), (0.78, 1.3, 0.0))
        B = [('hips', (0, 1.0, 1.75), (0, -0.4, 1.85), 'root'), ('chest', (0, -0.6, 1.9), (0, -0.85, 3.2), 'hips'), ('head', (0, -1.0, 3.35), (0, -1.6, 3.4), 'chest'), ('tail', (0, 1.6, 1.6), (0, 3.3, 0.6), 'hips'), ('arm.*', (0.85, -0.8, 3.15), (1.42, -0.85, 2.35), 'chest'), ('fore.*', (1.42, -0.85, 2.35), (1.5, -1.45, 1.75), 'arm.*'), ('wing.*', (0.3, -0.35, 3.1), (1.0, 0.35, 3.8), 'chest')] + [q for n, L in (('f', LF), ('b', LB)) for q in ((f'leg{n}.*', L[0], L[1], 'hips'), (f'toe{n}.*', L[1], L[2], f'leg{n}.*'))]
        def flesh(bl, tb):
            bl((0, -0.45, 1.75), 0.72, 1.05, 1.0, 0.95); bl((0, 0.35, 1.72), 0.74, 1.05, 1.15, 0.95); bl((0, 1.1, 1.65), 0.66, 1.1, 1.05, 0.95); tb((0, 1.5, 1.5), (0, 2.5, 0.85), 0.46, 0.28, 9); tb((0, 2.5, 0.85), (0, 3.6, 0.45), 0.28, 0.05, 9); bl((0, -0.8, 2.15), 0.62, 1.1, 0.95, 1.0); bl((0, -0.85, 2.6), 0.62, 1.15, 0.85, 1.0); bl((0, -0.95, 2.35), 0.5, 1.1, 0.9, 1.0); bl((0, -0.7, 3.05), 0.5, 1.5, 0.9, 0.8); bl((0, -1.0, 3.2), 0.3, 1.1, 1.0, 1.0)
            bl((0, -1.25, 3.42), 0.29, 1.0, 1.05, 0.95); bl((0, -1.42, 3.25), 0.24, 1.25, 0.95, 0.8); bl((0, -1.5, 3.5), 0.12, 2.0, 0.8, 0.6)
            for s in (1, -1):
                bl((0.38 * s, -1.2, 2.88), 0.33, 1.15, 0.75, 0.85); bl((0.82 * s, -0.8, 3.12), 0.38); tb((0.9 * s, -0.8, 3.05), (1.42 * s, -0.85, 2.35), 0.29, 0.22, 7); tb((1.42 * s, -0.85, 2.35), (1.5 * s, -1.4, 1.8), 0.25, 0.18, 7); bl((1.5 * s, -1.55, 1.66), 0.22, 1.0, 1.15, 1.0)
                bl((0.6 * s, -0.7, 1.55), 0.45, 0.9, 1.0, 1.15); tb((0.68 * s, -0.78, 1.3), (0.76 * s, -0.95, 0.6), 0.36, 0.27, 7); tb((0.76 * s, -0.95, 0.6), (0.78 * s, -0.98, 0.12), 0.27, 0.33, 5); bl((0.6 * s, 1.2, 1.45), 0.46, 0.9, 1.1, 1.15); tb((0.7 * s, 1.25, 1.2), (0.78 * s, 1.35, 0.6), 0.36, 0.26, 7); tb((0.78 * s, 1.35, 0.6), (0.8 * s, 1.27, 0.12), 0.27, 0.32, 5)
        if BRUT: B = [q for q in B if q[0] != 'wing.*']
        o = Own(FORM_, B, flesh, soft=['hips', 'chest', 'head', 'tail'] + [f'{a}.{x}' for a in ('arm', 'fore') for x in 'LR'] + [f'{a}{n}.{x}' for a in ('leg', 'toe') for n in 'fb' for x in 'LR'], voxel=0.034, ratio=0.11, ao=0.4); tg = o.tg; bt_ = o.bt
        H = V((0, -1.3, 3.4))
        for s, x in SIDES:
            # brow horns swept up and out, tusks from the jaw, a ridge down the back of the head
            BRUT or o.path(curve([H + V((0.2 * s, 0.0, 0.16)), H + V((0.5 * s, 0.05, 0.36)), H + V((0.66 * s, 0.05, 0.74)), H + V((0.78 * s, 0.0, 1.15))], 14), [0.12 * (1 - 0.92 * (i / 13) ** 1.6) for i in range(14)], HORN_, 'head', sides=8); o.path(curve([H + V((0.2 * s, -0.2, -0.2)), H + V((0.42 * s, -0.5, -0.24)), H + V((0.44 * s, -0.8, 0.0)), H + V((0.32 * s, -0.95, 0.24))], 11), [0.09 * (1 - 0.92 * (i / 10) ** 1.6) for i in range(11)], HORN_, 'head', sides=7); o.ball(H + V((0.12 * s, -0.27, 0.06)), (0.05, 0.035, 0.03), EYE, 'head', g=1); tg(H + V((0.27 * s, 0.05, 0.02)), (1 * s, 0.4, 0.25), 0.32, 0.1, HIDE2, 'head', flat=0.4)
            # the shoulders: three deep plates, blades off each; a band on arm and wrist
            u = V((0.86 * s, -0.8, 3.2))
            for i in range(3): o.ball(u + V(((-0.08 + 0.2 * i) * s, 0, 0.14 - 0.12 * i)), (0.4 - 0.04 * i, 0.46 - 0.04 * i, 0.2), PLATE, 'chest' if i == 0 else f'arm.{x}', turn=rot(Y_, (0.3 + 0.3 * i) * s), g=0.75 - 0.15 * i, seg=14); [tg(u + V(((0.02 + 0.2 * i) * s, 0.24 * q, 0.26 - 0.12 * i)), (0.55 * s + 0.25 * i * s, 0.35 * q, 1 - 0.2 * i), 0.5 - 0.06 * i, 0.13, ARM_, 'chest' if i == 0 else f'arm.{x}', flat=0.4, bend=V((s, 0, 0)), bendk=0.3) for q in (-1, 1)]
            a_, b_ = V((1.42 * s, -0.86, 2.3)), V((1.5 * s, -1.4, 1.8)); lathe(o, a_.lerp(b_, 0.12), b_ - a_, [(0, 0.2), (0, 0.3), (0.55, 0.26), (0.55, 0.18)], PLATE, f'fore.{x}', 12); [hoop(o, a_.lerp(b_, t), b_ - a_, r, 0.09, 0.05, ARM_, f'fore.{x}', 12) for t, r in ((0.12, 0.29), (0.85, 0.25))]; hoop(o, V((1.18 * s, -0.83, 2.7)), (0.6 * s, 0, -0.75), 0.27, 0.12, 0.05, ARM_, f'arm.{x}', 12)
            for n, L in (('f', LF), ('b', LB)): [tg((L[2][0] * s + 0.19 * q, L[2][1] - 0.24 + 0.06 * abs(q), 0.1), (0.35 * q, -1, 0.02), 0.32, 0.13, CLAW, f'toe{n}.{x}', sides=7) for q in (-1, 0, 1)]
            lathe(o, (0.76 * s, -0.96, 0.95), (0.02 * s, -0.04, -1), [(0, 0.24), (-0.05, 0.36), (0.45, 0.34), (0.48, 0.25)], PLATE, f'toef.{x}', 12); tg((0.76 * s, -1.28, 0.8), (0, -0.3, 1), 0.4, 0.15, ARM_, f'toef.{x}', flat=0.4)
            if BRUT:
                brutal(o, s, x, H); continue
            # wings too small for him: three bone fingers and torn webs
            r_ = V((0.3 * s, -0.3, 3.1)); w_ = V((0.85 * s, 0.35, 4.0)); T = [V((1.75 * s, 0.75, 3.9)), V((1.6 * s, 0.95, 3.1)), V((1.1 * s, 0.9, 2.5))]; o.path([r_, r_.lerp(w_, 0.5) + V((0.12 * s, 0, 0)), w_], [0.12, 0.09, 0.08], HIDE2, f'wing.{x}', sides=7); [o.path(curve([w_, w_.lerp(t, 0.5) + V((0, 0.05, 0.12)), t], 6), [0.06, 0.055, 0.05, 0.04, 0.025, 0.005], HIDE2, f'wing.{x}', sides=5) for t in T]; tg(w_, (0.2 * s, -0.2, 1), 0.25, 0.06, CLAW, f'wing.{x}')
            for p_, q_ in zip([T[0], T[1], T[2]], [T[1], T[2], r_]): md = p_.lerp(q_, 0.5).lerp(w_, 0.22); vs = [w_, p_, md, q_]; o.bits.add([v + V((0, 0.012, 0)) for v in vs] + [v - V((0, 0.012, 0)) for v in vs], [(0, 1, 2), (0, 2, 3), (6, 5, 4), (7, 6, 4)], WEB, [0.2, 0.9, 0.9, 0.9] * 2, f'wing.{x}')
        o.ball(H + V((0, -0.26, -0.17)), (0.2, 0.1, 0.06), MOUTH, 'head', g=0); [tg(H + V((0.15 * u, -0.33 + 0.04 * u * u, -0.13)), (0, -0.05, -1), 0.1, 0.035, BONE, 'head') for u in np.linspace(-1, 1, 6)]
        for i in range(11 if not BRUT else 0): y = -0.25 + 0.33 * i; q = K.hit(bt_, V((0, y, 5)), V((0, 0, -1)))[0]; q and tg(q - V((0, 0, 0.05)), (0, 0.5, 1), 0.42 - 0.03 * i, 0.15, HORN_, 'hips' if i < 6 else 'tail', flat=0.5)
        if BRUT: apron(o)
        # chains over the breast to a dark clasp at the belly; a broad girdle where the man meets the beast
        if not BRUT: o.ball((0, -1.36, 2.2), (0.5, 0.12, 0.56), ARM_, 'chest', g=0.8, seg=14); o.ball((0, -1.42, 2.2), (0.42, 0.13, 0.48), PLATE, 'chest', g=0.8, seg=14); [tg((0.13 * q, -1.54, 2.6), (0.05 * q, 0.02, -1), 0.72, 0.07, ARM_, 'chest', flat=0.4) for q in (-1, 1)]; [o.path(curve([(0.7 * s, -1.12, 3.2), (0.5 * s, -1.5, 2.95), (0.34 * s, -1.42, 2.6)], 12), [0.05 + 0.02 * (i % 2) for i in range(12)], ARM_, 'chest', sides=6) for s in (1, -1)]; hoop(o, V((0, -0.72, 1.98)), (0, -0.25, 1), 0.68, 0.2, 0.07, PLATE, 'hips', 22); [tg((0.28 * u, -1.36 + 0.12 * abs(u), 1.95), (0.15 * u, -0.2, -1), 0.72 - 0.12 * abs(u), 0.2, CLOTH, 'hips', flat=0.25, profile=lambda t: 1 - t ** 3) for u in (-1.5, -0.5, 0.5, 1.5)]
        # the glaive, in his right hand: a haft, a hooked blade at each end, green light in the steel
        h = V((-1.5, -1.6, 1.66)); d = V((-0.35, -0.75, 0.55)).normalized(); e = d.cross(V((1, 0, 0))).normalized(); BRUT or o.path([h - d * 1.0, h + d * 1.0], [0.06, 0.06], HIDE2, 'fore.R', sides=8)
        for q in (1, -1) if not BRUT else ():
            pts = [(0.95, -0.12), (1.15, -0.34), (1.6, -0.36), (2.15, -0.1), (2.5, 0.28), (2.0, 0.2), (1.6, 0.2), (1.3, 0.3), (1.2, 0.12), (0.95, 0.12)]; R = [h + d * a * q * (1 if q > 0 else 0.8) + e * b_ * q for a, b_ in pts]; c = sum(R, V((0, 0, 0))) / len(R); n = len(R); I = [c.lerp(r, 0.7) for r in R]; w = d.cross(e) * 0.05; o.bits.add(R + [i + w for i in I] + [i - w for i in I], [f for j in range(n) for f in ((j, (j + 1) % n, n + (j + 1) % n, n + j), ((j + 1) % n, j, 2 * n + j, 2 * n + (j + 1) % n))] + [tuple(range(n, 2 * n)), tuple(range(2 * n, 3 * n))[::-1]], METAL, [1.0] * n + [0.3] * 2 * n, 'fore.R'); o.ball(h + d * 1.5 * q * (1 if q > 0 else 0.8), 0.09, GEM, 'fore.R', g=1)
        PAL = {'pit': (((14, 54, 48), (52, 130, 100), (128, 198, 146)), ((84, 16, 10), (206, 58, 34)), ((104, 94, 96), (230, 220, 212)), (90, 255, 110), (212, 92, 88)), 'brutallus': (((20, 28, 34), (58, 78, 84), (108, 132, 130)), ((8, 24, 20), (48, 88, 66)), ((52, 46, 60), (146, 134, 148)), (150, 255, 50), (90, 120, 60)), 'azgalor': (((52, 8, 10), (142, 36, 30), (206, 92, 66)), ((18, 14, 18), (86, 74, 84)), ((104, 66, 20), (232, 180, 84)), (255, 180, 60), (150, 40, 30))}
        def paint(p, C=PAL['pit']):
            sk, pl, tr, fi, wb = C; hd = p.hide(*(rgb(*c_) for c_ in sk), 1.8) * p.occ; hd = mix(hd, rgb(*sk[2]) * p.occ, ss(0.2, 0.7, p.front) * ss(1.0, 0.2, p.ax) * (p.y < -0.6) * 0.45); hd = mix(hd, rgb(*sk[0]) * 0.8, ss(0.55, 0.75, p.noise(1.3, 2, 4)) * 0.45); crk = ss(0.03, 0.012, np.abs(p.noise(2.2, 2, 8) - 0.5)); hd = mix(hd, rgb(*sk[0]) * 0.6, crk * 0.22); hd = mix(hd, rgb(*sk[0]) * 0.5, gauss(p.ax - 0.12, 0.08) * gauss(p.z - 3.46, 0.05) * ss(-1.4, -1.55, p.y))
            return p.layer(hd, ((HIDE2, hd * 0.8), (PLATE, p.metal(*(rgb(*c_) for c_ in pl))), (ARM_, p.metal(*(rgb(*c_) for c_ in tr))), (HORN_, p.horn(rgb(96, 76, 48), rgb(188, 166, 120), rgb(246, 236, 206))), (CLAW, p.horn(rgb(30, 28, 28), rgb(120, 110, 96), rgb(214, 204, 180))), (WEB, mix(rgb(*sk[0]), rgb(*wb), ss(0.15, 0.8, p.g)) * p.occ), (CLOTH, p.hide(rgb(20, 12, 16), rgb(70, 40, 44), rgb(120, 80, 76)) * p.occ), (METAL, mix(p.metal(rgb(50, 60, 62), rgb(206, 220, 214)), rgb(*fi), ss(0.45, 0.3, p.g) * 0.55)), (GEM, rgb(*fi) * one(p)), (MOUTH, rgb(60, 6, 10) * one(p)), (BONE, p.horn(rgb(150, 124, 80), rgb(232, 214, 170), rgb(255, 250, 226))), (EYE, np.minimum(rgb(*fi) + 0.15, 1) * one(p))))
        def every(p):
            if BRUT: return paint(p, PAL['brutallus'])
            K.save_tex(paint(p, PAL['azgalor']), f'{OUT}/magtheridon-azgalor_texture.png'); return paint(p)
        o.paint(every, glow=(EYE, GEM), strength=0.8); crawler(o, [('legf', 1, 0), ('toef', -0.5, 0.12), ('legb', -1, 0), ('toeb', 0.45, 0.12)], ['tail'], idle=1.2, swing=18, bob=0.06, fall=0.75, lie=0, roll=62, spread=10, rear=14, lunge=0.5, sway=2, tamp=8)
        import outkit as OB; f_ = lambda a, b, t: float(ss(a, b, t)); key_ = OB.key; keep = lambda D_: {n_: v_ for n_, v_ in D_.items() if not (BRUT and 'wing' in n_)}; OBk = lambda c_, fn, *a_: key_(c_, lambda t: keep(fn(t)), *a_)
        OBk('Bite', lambda t: {'arm.R': (X_, -95 * f_(0.0, 0.32, t) + 150 * f_(0.32, 0.47, t) - 55 * f_(0.58, 1, t)), 'fore.R': (X_, -30 * f_(0, 0.3, t) + 30 * f_(0.32, 0.47, t)), 'chest': (X_, -10 * f_(0, 0.3, t) + 26 * f_(0.32, 0.47, t) - 16 * f_(0.58, 1, t)), 'wing.L': (Z_, 20 * f_(0, 0.3, t) - 20 * f_(0.5, 1, t)), 'wing.R': (Z_, -20 * f_(0, 0.3, t) + 20 * f_(0.5, 1, t))}, 1)
        OBk('Idle', lambda t: {'arm.R': (X_, 4 * S(t)), 'arm.L': (X_, 5 * S(t, 1, 0.2)), 'chest': (X_, 2 * S(t, 1, 0.1)), 'wing.L': (Z_, 7 * S(t)), 'wing.R': (Z_, -7 * S(t))}); OBk('Run', lambda t: {'arm.R': (X_, 12 * S(t)), 'arm.L': (X_, -20 * S(t)), 'chest': (X_, 6 + 3 * S(t, 2)), 'wing.L': (Z_, 10 * S(t, 2)), 'wing.R': (Z_, -10 * S(t, 2))}, 1)

    FORMS = {'fleshbeast': fleshbeast, 'magtheridon': magtheridon, 'brutallus': magtheridon}; done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k)); FORMS[sys.argv[-1]](); N.finish = fin; [fin(*a, **k) for a, k in done]      # (the clips are keyed before the export)


if __name__ == '__main__': beasts() if _beast else FORMS[sys.argv[-1]]()
