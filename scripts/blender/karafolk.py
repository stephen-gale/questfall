# Karazhan's household and its stage (KayKit's Barbarian rig, outkit.py, outhalls.py's faces, naxxfolk.py's hair and robes):
#
#   moroes      the steward: a lean dead man, black hair, a red coat with an orange frill, bare bone at elbow and knee, two burning knives.
#   maiden      Virtue: a tall pale statue, silver curls, a green dress slit over gilt greaves, a gilt bodice.
#   romulo      a white shirt with full sleeves, a red sash, dark breeches, blue boots, a rapier with a gilt cup.
#   julianne    black hair, white sleeves, a violet bodice and gown, a curved knife. Coats: dorothee (white and blue), patron (yellow), valet (white blouse, navy),
#               hostess (violet and gilt).
#   phantomman  a townsman in shirt and waistcoat. Coats: guest, attendant, valet.
#   crone       a green witch: a crooked hat, a black gown, gilt shoulders, a burning broom.
#   strawman    (and harvestcollector, Northrend's, with no hat; unboundseer, a satyr of starlight) a hulking scarecrow in blue: a wide hat, a white cape collar, straw ropes, long tin fingers.
#   tinhead     a man all of tin: a barrel helm with a slit, plate hands and boots, a great axe.
#   roar        a lion on his hind legs: a gilt collar, bracers and belt.
#   aran        an old mage: a tall horned collar behind his head, grey braids, pointed shoulders, a long panelled robe.
#   illhoof     a great satyr: red skin, a dark brown pelt on shoulder and leg, curled violet horns, a beard.
#   homunculus  a gaunt long-eared imp on shaggy legs, all claws and grin. Coat: kilrek (orange, with a waistcoat, `vest`).
#   attumen     see outraids.py.
#
#   python scripts/blender/karafolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png, the coats as <form>-<coat>_texture.png. (Briefs: models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from naxxfolk import *
from naxxfolk import FORMS as _F, seam, links, gauss, hornat, mane, beard, robed, shoes, wide_sleeves, skullat, slab, sym, curve_, visage, facepaint, trunk, hooves
from herokit import Hero
from kinds import stand
_F.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
TUNIC, BARE, GEM = 19, 20, 21
C3 = lambda b, c, n=5.0: b.hide(rgb(*c[0]), rgb(*c[1]), rgb(*c[2]), n) * b.occ
HR3 = lambda b, c: b.fur(rgb(*c[0]), rgb(*c[1]), rgb(*c[2]))
MT = lambda b, d, l: b.metal(rgb(*d), rgb(*l))
PALE, FAIR = ((130, 78, 60), (224, 168, 138), (250, 214, 188)), ((120, 70, 52), (214, 154, 124), (246, 200, 170))
def ears(m, k=1.0):
    for s in (1, -1): m.ball(m.hp(0.135 * s, 0.0, 0.0), (0.02 * k, 0.035 * k, 0.05 * k), HEAD, 'head')
def spikes(m, x, s, P, pid=CLAW, bone='upperarm'):      # (at, direction, length, width) off the shoulder
    u = bh(f'upperarm.{x}')
    for (dx, dy, dz), (ex, ey, ez), L, w in P: m.tg(u + V((dx * s, dy, dz)), (ex * s, ey, ez), L, w, pid, f'{bone}.{x}' if bone != 'chest' else 'chest', flat=0.5, rings=6)
def coated(m, painter, coats, base, **q):
    def every(b): [K.save_tex(painter(b, coats[c]), f'{OUT}/{FORM}-{c}_texture.png') for c in coats if c != base]; return painter(b, coats[base])
    m.paint(FORM, every, **q)


@form
def moroes():
    m = Hero(KK, OUT, 'Moroes', 'knight', 'deathless', dye=dict(skin=(rgb(66, 56, 66), rgb(210, 200, 202)), hair=(rgb(12, 12, 16), rgb(84, 84, 98))), keep=(HAIR,)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.12, at=(0, -0.08, 0.18), brow=0.85, jaw=1.1, eye=(0.02, 0.009, 0.012), nose=0.7); hp = m.hp; mane(m, 0.32, 0.07, n=11, a0=1.25, cap=(0.142, 0.158, 0.148)); beard(m, 0.1, 0.035, rows=2, wide=0.9); ears(m)
    [tg(hp(0.05 * k, -0.08, 0.17), (0.2 * k, 0.5, 0.45), 0.24, 0.055, HAIR, part=m.hair, bend=V((0, 0.6, -1)), bendk=0.9) for k in (-1.5, -0.5, 0.5, 1.5)]
    for s, x in SIDES:
        # the coat's puffed sleeve with its yellow edge, black splinters of leather over it; bare forearm, a red cuff
        m.cuff(f'upperarm.{x}', 0.0, 0.85, 0.05, 0.09, CLOTH, sides=14); c, d, r = m.on(f'upperarm.{x}', 0.85); ring(m.bits, c, d, r + 0.06, 0.07, 0.03, FIN, f'upperarm.{x}', sides=14)
        spikes(m, x, s, [((0.0, 0.05, 0.1), (0.9, 0.2, 0.75), 0.36, 0.12), ((0.06, -0.06, 0.08), (1, -0.25, 0.3), 0.34, 0.12), ((0.08, 0.12, 0.04), (0.9, 0.7, 0.15), 0.32, 0.11), ((-0.1, 0.1, 0.14), (0.35, 0.5, 1), 0.3, 0.11)], LEATHER)
        m.cuff(f'lowerarm.{x}', 0.45, 1.0, 0.035, 0.05, CLOTH, sides=13); c, d, r = m.on(f'lowerarm.{x}', 0.45); ring(m.bits, c, d, r + 0.03, 0.05, 0.03, FIN, f'lowerarm.{x}', sides=13); m.ball(bh(f'lowerarm.{x}'), (0.075, 0.07, 0.07), BONE, f'lowerarm.{x}', g=0.6)
        k = bh(f'lowerleg.{x}'); m.ball(k + V((0, -0.05, 0.0)), (0.085, 0.09, 0.1), BONE, f'lowerleg.{x}', g=0.7); m.cuff(f'upperleg.{x}', 0.1, 0.92, 0.05, 0.075, TUNIC, sides=14); [tg(m.on(f'upperleg.{x}', 0.88)[0] + V((0.1 * math.sin(a), -0.1 * math.cos(a), 0)), (0.2 * math.sin(a), -0.2 * math.cos(a), -1), 0.16, 0.08, TUNIC, f'upperleg.{x}', flat=0.3, rings=4) for a in np.linspace(0, 6.28, 7)[:-1]]
        m.cuff(f'lowerleg.{x}', 0.42, 1.0, 0.05, 0.02, LEATHER, sides=13); [tg(m.on(f'lowerleg.{x}', 0.42)[0] + V((0.09 * q, -0.08, 0)), (0.2 * q, -0.2, 1), 0.16, 0.055, LEATHER, f'lowerleg.{x}', flat=0.4, rings=4) for q in (-1, 0, 1)]
    m.toeclaws(0.13, 0.05, 3); m.claws(0.14, 0.03, n=3, spread=0.12)
    # the frill down the breast, a scarf at the neck, the coat's short tails, a studded belt
    f = m.front(0, CH.z + 0.05) or CH
    for i in range(5): z = CH.z + 0.22 - 0.1 * i; q = m.front(0, z) or f; [tg(q + V((0.0, 0.01, 0)), (0.75 * s, -0.5, -0.5), 0.17 - 0.012 * i, 0.075, FIN, 'chest' if z > SP.z + 0.15 else 'spine', flat=0.35, rings=5) for s in (1, -1)]
    K.lathe(m.bits, HD + V((0, 0.0, -0.06)), V((0, -0.2, 1)), [(0, 0.2), (0.07, 0.16), (0.1, 0.13)], CLOTH, 'chest', sides=14); m.belt(0.08, 0.12, LEATHER, th=0.035); [(lambda pq: pq[0] is not None and m.ball(pq[0] + pq[1] * 0.03, 0.022, METAL, 'hips', g=0.9, seg=7, rings=5))(m.at(a, HP.z + 0.08)) for a in np.linspace(-1.3, 1.3, 9)]
    for side in 'rl':
        hl = N.slot(side); N.haft(m.bits, hl, -0.12, 0.1, 0.024, LEATHER, f'hand.{side}'); m.blade(hl, [(-0.03, 0.05, 0.1), (-0.07, 0.07, 0.24), (-0.05, 0.12, 0.42), (0.03, 0.17, 0.62), (0.16, 0.2, 0.8)], METAL, side=side, th=0.024); m.blade(hl, [(-0.12, 0.0, 0.14), (-0.1, -0.02, 0.3), (-0.05, 0.0, 0.45)], GLOW, side=side, th=0.02); [tg(hl(0.02, -0.12, 0), hl(0.05 * q, -1, 0) - hl(0, 0, 0), 0.3, 0.035, CLOTH, f'hand.{side}', rings=4) for q in (-1, 1)]
    def paint(b):
        sk = C3(b, ((66, 56, 66), (156, 142, 148), (210, 200, 202)), 6.0); arm = C3(b, ((92, 66, 50), (178, 140, 112), (222, 192, 164)), 6.0); rd = C3(b, ((92, 8, 6), (198, 30, 16), (246, 84, 42))); bk = C3(b, ((14, 10, 20), (52, 42, 62), (104, 90, 116))); og = mix(rgb(222, 84, 14), rgb(255, 216, 76), b.noise(9.0, 2, 3)) * (0.6 + 0.4 * b.occ)
        body = np.where(b.z > HD.z + 0.02, sk, rd); body = np.where(b.ax > abs(bh('upperarm.l').x) + 0.2, arm, body); body = np.where(b.z < SP.z + 0.05, bk, body)
        return b.layer(body, ((LEGS, arm), (HEAD, facepaint(b, m, sk, rgb(50, 36, 48), rgb(120, 84, 90))), (HAIR, mix(HR3(b, ((6, 6, 10), (30, 28, 36), (84, 80, 94))), sk * 0.8, ss(m.HC.z - 0.06, m.HC.z - 0.1, b.z) * (b.front > 0.4) * 0.7)), (CLOTH, rd), (FIN, og), (TUNIC, bk), (LEATHER, C3(b, ((14, 10, 16), (56, 44, 58), (124, 108, 126)))), (BONE, b.horn(rgb(120, 88, 60), rgb(206, 176, 138), rgb(246, 226, 196))), (CLAW, b.horn(rgb(110, 84, 60), rgb(222, 196, 158), rgb(252, 238, 210))), (METAL, mix(MT(b, (120, 40, 50), (250, 214, 200)), rgb(255, 96, 40), ss(0.5, 0.2, b.g) * 0.5)), (GLOW, mix(rgb(230, 30, 10), rgb(255, 170, 70), b.g)), (EYE, rgb(230, 226, 220) * one(b))))
    m.paint(FORM, paint, glow=[GLOW], strength=0.5)


@form
def maiden():
    m = Man(KK, OUT, 'Maiden', leg=3.5, sh=0.25, arm=1.4, w=0.9, ak=0.72, lk=0.68, hk=0.9, fk=1.0, waist=0.9, toes=0, fingers=3, female=True, more=trunk, wide=1.2, bend={'head': -2}, body_ratio=0.1); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.08, female=True, at=(0, -0.03, 0.2), brow=0.45, jaw=0.85, eye=(0.02, 0.009, 0.012)); hp = m.hp; m.ball(hp(0, 0.035, 0.08), (0.15, 0.165, 0.15), HAIR, 'head', g=0.3, seg=16, rings=10)
    for s in (1, -1):
        for k in range(4): a = 0.95 + 0.62 * k; P = [hp(0.12 * s * math.sin(a), 0.03 - 0.12 * math.cos(a), 0.06), hp(0.165 * s * math.sin(a), 0.03 - 0.14 * math.cos(a), -0.06), hp(0.15 * s * math.sin(a), 0.03 - 0.15 * math.cos(a), -0.17), hp(0.2 * s * math.sin(a), 0.03 - 0.18 * math.cos(a), -0.23)]; pipe(m, [curve_(P, i / 9) for i in range(10)], lambda t: 0.05 * (1 + 0.25 * math.sin(t * 14)) * (1 - 0.45 * t), HAIR, 'head', sides=7)
    # the bodice: teal cups, a pointed gilt girdle below them; bands on the arms
    N.girdle(m.bits, m.btree, SP.z + 0.12, 0.0, 0.26, 0.028, TRIM, 'spine', far=1.2); f = m.front(0, SP.z + 0.24) or SP; tg(f + V((0, 0.0, -0.05)), (0, -0.06, 1), 0.3, 0.13, TRIM, 'chest', flat=0.3, rings=6); tg((m.front(0, HP.z + 0.16) or HP), (0, -0.05, -1), 0.24, 0.12, TRIM, 'hips', flat=0.3, rings=5); m.belt(0.12, 0.07, TRIM, th=0.045)
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.15, 0.95, 0.02, 0.03, CLOTH, sides=14)
        for t in (0.13, 0.95): c, d, r = m.on(f'lowerarm.{x}', t); ring(m.bits, c, d, r + 0.025, 0.06, 0.028, TRIM, f'lowerarm.{x}', sides=14)
        c, d, r = m.on(f'upperarm.{x}', 0.45); ring(m.bits, c, d, r + 0.004, 0.05, 0.025, TRIM, f'upperarm.{x}', sides=14)
        # tall greaves: gilt to over the knee, a crest at it, a collar at the calf, a sabaton
        m.cuff(f'lowerleg.{x}', -0.02, 1.0, 0.055, 0.02, PLATE, th=0.035, sides=15); m.cuff(f'upperleg.{x}', 0.55, 1.0, 0.04, 0.03, PLATE, sides=15); k = bh(f'lowerleg.{x}'); tg(k + V((0, -0.12, -0.14)), (0, -0.12, 1), 0.38, 0.13, TRIM, f'lowerleg.{x}', flat=0.35, rings=6); f_ = bh(f'foot.{x}'); m.ball((f_.x, f_.y - 0.13, 0.08), (0.15, 0.32, 0.12), PLATE, f'toes.{x}', g=0.6)
        for t in (0.3, 0.62): c, d, r = m.on(f'lowerleg.{x}', t); ring(m.bits, c, (d + V((0, 0.25, 0))).normalized(), r + 0.05, 0.05, 0.025, TRIM, f'lowerleg.{x}', sides=14)
    # the skirt: hung from the girdle, open over the right leg, its hem falling from that hip to the left ankle
    n, rows = 30, 9; vs, gs, fs = [], [], []
    for i in range(n + 1):
        a = -0.55 + (math.tau - 0.5) * i / n; u = i / n; z1 = 0.62 - 0.3 * math.sin(math.pi * min(1, u * 1.15)) if u < 0.87 else 0.42 + 2.2 * (u - 0.87); z1 = HP.z * (0.62 - 0.42 * float(ss(0, 0.35, u)) + 0.35 * float(ss(0.75, 1, u))); z0 = HP.z + 0.13
        for j in range(rows): t = j / (rows - 1); r = 0.255 + (0.16 + 0.03 * math.sin(a * 6)) * t ** 0.5; vs.append(V((r * 1.2 * math.sin(a), HP.y - r * math.cos(a), z0 + (z1 - z0) * t))); gs.append(1 - t)
    k0 = len(vs); vs += [v * 1 - V(((v.x) * 0.06, (v.y - HP.y) * 0.06, 0)) for v in vs]; gs += gs[:k0]; q_ = lambda i, j, o=0: o * k0 + i * rows + j
    fs = [f_ for i in range(n) for j in range(rows - 1) for f_ in ((q_(i, j), q_(i, j + 1), q_(i + 1, j + 1), q_(i + 1, j)), (q_(i, j, 1), q_(i + 1, j, 1), q_(i + 1, j + 1, 1), q_(i, j + 1, 1)))]
    m.bits.add(vs, fs, CLOTH, gs, [('hips' if v.z > HP.z * 0.75 else 'upperleg.l' if v.x > 0.02 else 'upperleg.r' if v.x < -0.02 else 'hips') for v in vs]) if False else m.bits.add(vs, fs, CLOTH, gs, 'hips')
    def paint(b):
        sk = C3(b, ((92, 90, 100), (196, 192, 196), (244, 242, 240)), 6.0); te = C3(b, ((4, 48, 46), (18, 128, 112), (72, 196, 166)), 3.0); te = te * (0.82 + 0.3 * (0.5 + 0.5 * np.sin(np.arctan2(b.x, -b.y) * 11 + b.z * 5))); gd = MT(b, (128, 74, 10), (255, 206, 82)); body = np.where((b.z > CH.z - 0.28) & (b.z < HD.z - 0.1 + 0.25 * np.abs(b.ax - 0.12)) & (b.ax < 0.24), te, sk); body = mix(body, gd, ss(0.025, 0.012, np.abs(b.z - (HD.z - 0.1 + 0.25 * np.abs(b.ax - 0.12)))) * (b.ax < 0.24)); body = np.where(b.z < SP.z + 0.1, te, body)
        fl = 0.5 + 0.5 * np.sin(b.noise(6.0, 2, 3) * 30); return b.layer(body, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(84, 82, 96), rgb(150, 140, 146))), (HAIR, HR3(b, ((110, 108, 112), (206, 204, 200), (255, 254, 246)))), (CLOTH, mix(te, gd, ss(0.1, 0.05, b.g) * 1.0)), (PLATE, mix(gd, gd * 0.55, ss(0.8, 0.95, fl) * 0.7)), (TRIM, mix(MT(b, (150, 88, 14), (255, 222, 110)), rgb(120, 66, 10), ss(0.85, 0.97, fl) * 0.5)), (EYE, rgb(250, 250, 255) * one(b))))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def romulo():
    m = Hero(KK, OUT, 'Romulo', 'knight', dye=dict(hair=(rgb(12, 12, 16), rgb(84, 84, 98)))); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.12, at=(0, -0.03, 0.2), brow=0.8, jaw=1.3, eye=(0.019, 0.009, 0.012)); hp = m.hp; ears(m); m.ball(hp(0, 0.035, 0.08), (0.148, 0.16, 0.15), HAIR, 'head', g=0.3, seg=16, rings=10); [tg(hp(0.035 * k, -0.1, 0.17), (0.15 * k, 0.55, 0.5), 0.22, 0.055, HAIR, part=m.hair, bend=V((0, 0.5, -1)), bendk=0.8) for k in (-2, -1, 0, 1, 2)]; [tg(hp(0.135 * s, -0.02, 0.05), (0, -0.1, -1), 0.14, 0.035, HAIR, part=m.hair) for s in (1, -1)]
    for s, x in SIDES:
        m.cuff(f'upperarm.{x}', 0.05, 1.02, 0.05, 0.085, CLOTH, sides=15); m.cuff(f'lowerarm.{x}', -0.02, 0.88, 0.085, 0.09, CLOTH, sides=15); c, d, r = m.on(f'lowerarm.{x}', 0.9); K.lathe(m.bits, c, d, [(-0.05, r + 0.08), (0.0, r + 0.02), (0.05, r + 0.03), (0.12, r + 0.09), (0.12, r + 0.02)], CLOTH, f'lowerarm.{x}', sides=15)
        m.cuff(f'lowerleg.{x}', 0.22, 1.0, 0.03, 0.02, LEATHER, sides=14); c, d, r = m.on(f'lowerleg.{x}', 0.2); K.lathe(m.bits, c, d, [(0.1, r + 0.03), (-0.02, r + 0.09), (0.0, r + 0.1), (0.14, r + 0.04)], FUR, f'lowerleg.{x}', sides=14); K.lathe(m.bits, HD + V((0, 0.02, -0.04)), V((0.28 * s, -0.2, 1)), [(0, 0.17), (0.09, 0.15), (0.13, 0.17), (0.1, 0.12)], CLOTH, 'chest', sides=12)
    shoes(m, FUR, 1.4); N.girdle(m.bits, m.btree, HP.z + 0.16, 0.0, 0.2, 0.035, FIN, 'hips', far=1.4); tg(m.at(0.9, HP.z + 0.14)[0] or HP, (0.15, -0.15, -1), 0.4, 0.11, FIN, 'hips', flat=0.3)
    hl = m.staff(-0.12, 0.08, 0.02, LEATHER); K.lathe(m.bits, hl(0, 0.05, 0), hl(0, 1, 0) - hl(0, 0, 0), [(-0.02, 0.13), (0.03, 0.12), (0.08, 0.075), (0.11, 0.02)], TRIM, 'hand.r', sides=14); m.blade(hl, [(-0.018, 0.018, 0.1), (-0.015, 0.015, 0.8), (-0.008, 0.008, 1.05)], METAL, th=0.018); pipe(m, [hl(0.1, 0.05, 0), hl(0.12, -0.04, 0), hl(0.02, -0.13, 0)], lambda t: 0.014, TRIM, 'hand.r', sides=6)
    def paint(b):
        sk = C3(b, FAIR, 6.0); wh = C3(b, ((116, 112, 130), (214, 210, 216), (255, 254, 252)), 3.5); br = C3(b, ((16, 12, 12), (48, 40, 38), (92, 80, 74))); v = 0.02 + 0.3 * np.clip(b.z - CH.z + 0.02, 0, 1); body = np.where(b.z > HD.z + 0.0, sk, wh); body = np.where((b.ax < v) & (b.front > 0) & (b.z > CH.z - 0.02), sk, body); body = np.where(b.ax > abs(bh('hand.l').x) - 0.03, sk, body)
        lace = (np.abs(np.abs(np.mod(b.z * 16, 1) - 0.5) * 0.3 - b.ax) < 0.02) & (b.front > 0) & (b.z > CH.z - 0.1) & (b.z < CH.z + 0.14); body = np.where(lace, rgb(150, 96, 40) * one(b), body); body = np.where(b.z < HP.z + 0.1, br, body)
        return b.layer(body, ((LEGS, br), (HEAD, facepaint(b, m, sk, rgb(86, 50, 40), rgb(170, 96, 80))), (HAIR, HR3(b, ((10, 8, 10), (44, 34, 34), (98, 80, 76)))), (CLOTH, wh), (FIN, C3(b, ((60, 8, 14), (136, 28, 36), (190, 70, 70)))), (LEATHER, C3(b, ((24, 26, 44), (72, 78, 112), (124, 132, 170)))), (FUR, C3(b, ((70, 62, 76), (168, 154, 158), (222, 210, 206)))), (TRIM, MT(b, (130, 80, 10), (255, 220, 90))), (METAL, MT(b, (100, 106, 120), (240, 244, 250))), (EYE, rgb(60, 40, 30) * one(b))))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def julianne():
    m = Hero(KK, OUT, 'Julianne', 'mage', keep=(HAIR,)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.05, female=True, brow=0.4, jaw=0.75, eye=(0.021, 0.009, 0.012)); hp = m.hp; mane(m, 0.4, 0.075, n=11, a0=0.85, cap=(0.142, 0.155, 0.145)); [tg(hp(0.04 * k, -0.09, 0.175), (0.55 * k, -0.35, -0.5), 0.17, 0.05, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=0.9) for k in (-1.4, -0.5, 0.5, 1.4)]
    for s, x in SIDES: m.cuff(f'upperarm.{x}', 0.0, 0.5, 0.03, 0.05, TUNIC, sides=13); m.cuff(f'upperarm.{x}', 0.45, 1.02, 0.03, 0.035, CLOTH + 18, sides=13); m.cuff(f'lowerarm.{x}', 0.0, 0.92, 0.035, 0.04, CLOTH + 18, sides=13)
    m.skirt(HP.z + 0.14, 0.05, 0.235, 0.39, CLOTH, wave=0.06, folds=10, legs=0.75, ry=0.95, n=28, rows=7); N.girdle(m.bits, m.btree, HP.z + 0.18, 0.0, 0.09, 0.03, FIN, 'hips', far=1.2); [tg((m.front(0.05, HP.z + 0.18) or HP) + V((0, -0.03, 0)), (0.15 * q, -0.12, -1), 0.5, 0.06, FIN, 'hips', flat=0.3) for q in (1, -1)]; shoes(m, k=0.75)
    hl = m.staff(-0.12, 0.08, 0.02, LEATHER); m.blade(hl, [(-0.03, 0.03, 0.09), (-0.05, 0.05, 0.22), (-0.03, 0.08, 0.38), (0.04, 0.1, 0.52), (0.15, 0.17, 0.66)], METAL, th=0.02)
    SKN = PALE; COATS = {'violet': dict(top=((30, 22, 52), (80, 62, 118), (136, 116, 176)), slv=((130, 120, 140), (222, 212, 220), (255, 250, 252)), sk=((26, 24, 70), (72, 66, 140), (124, 118, 198)), belt=((40, 10, 34), (112, 34, 84), (170, 84, 136)), hair=((10, 8, 12), (44, 34, 42), (100, 84, 94))),
        'dorothee': dict(top=((120, 124, 160), (220, 224, 244), (255, 255, 255)), slv=PALE, sk=((14, 20, 92), (52, 66, 178), (110, 128, 232)), belt=((44, 26, 14), (112, 74, 44), (164, 120, 80)), hair=((44, 16, 14), (108, 50, 40), (164, 96, 76))),
        'patron': dict(top=((140, 126, 116), (228, 218, 206), (255, 252, 246)), slv=PALE, sk=((120, 70, 6), (222, 160, 34), (255, 220, 100)), belt=((70, 40, 16), (150, 100, 50), (206, 160, 96)), hair=((120, 56, 16), (206, 122, 50), (250, 186, 104))),
        'valet': dict(top=((130, 134, 156), (222, 224, 236), (255, 255, 255)), slv=PALE, sk=((8, 9, 24), (28, 32, 62), (62, 70, 112)), belt=((44, 34, 22), (108, 88, 56), (180, 146, 84)), hair=((50, 48, 66), (116, 112, 138), (178, 174, 200))),
        'hostess': dict(top=((26, 10, 52), (74, 32, 120), (130, 80, 184)), slv=((26, 10, 52), (74, 32, 120), (130, 80, 184)), sk=((26, 10, 52), (74, 32, 120), (130, 80, 184)), belt=((120, 70, 10), (226, 168, 48), (255, 226, 120)), hair=((130, 90, 40), (214, 172, 96), (255, 230, 160)))}
    def paint(b, C):
        sk = C3(b, SKN, 6.0); top, slv, skt, bel = (C3(b, C[k]) for k in ('top', 'slv', 'sk', 'belt')); neck = CH.z + 0.1 + 0.25 * np.abs(b.ax - 0.1); body = np.where(b.z > neck, sk, top); body = mix(body, slv, ss(0.018, 0.008, np.abs(b.z - neck)) * (b.ax < 0.22)); body = np.where(b.ax > 0.24, sk, body); host = C is COATS['hostess']
        a = np.arctan2(b.x, -b.y); skt = skt * (0.85 + 0.25 * (0.5 + 0.5 * np.sin(a * 10))); skt = mix(skt, bel, ss(0.03, 0.015, np.abs(b.z - 0.12)) * 0.8) if not host else mix(skt, bel, np.maximum(ss(0.05, 0.02, np.abs(np.abs(a) - 0.4 - 0.12 * np.sin(b.z * 12))), ss(0.03, 0.015, np.abs(b.z - 0.12))))
        return b.layer(body, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(86, 50, 44), rgb(180, 70, 70))), (HAIR, HR3(b, C['hair'])), (CLOTH, skt), (TUNIC, top), (CLOTH + 18, slv), (FIN, bel), (LEATHER, C3(b, ((30, 20, 16), (84, 60, 50), (134, 104, 88)))), (METAL, MT(b, (90, 94, 112), (236, 238, 246))), (EYE, rgb(60, 80, 130) * one(b))))
    coated(m, paint, COATS, 'violet', glow=[], strength=0)


@form
def phantomman():
    m = Hero(KK, OUT, 'Phantomman', 'knight', 'human', dye=dict(hair=(rgb(56, 30, 14), rgb(196, 144, 88)))); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.12, at=(0, -0.03, 0.2), brow=0.7, jaw=1.2, eye=(0.019, 0.009, 0.012)); hp = m.hp; ears(m); mane(m, 0.24, 0.07, n=11, a0=1.05, cap=(0.148, 0.16, 0.15)); beard(m, 0.09, 0.04, rows=2, wide=1.1)
    for s, x in SIDES:
        m.cuff(f'upperarm.{x}', 0.0, 1.0, 0.025, 0.045, CLOTH, sides=14); m.cuff(f'lowerarm.{x}', 0.0, 0.88, 0.04, 0.05, CLOTH, sides=14); c, d, r = m.on(f'lowerarm.{x}', 0.88); ring(m.bits, c, d, r + 0.03, 0.09, 0.028, TUNIC, f'lowerarm.{x}', sides=14); m.cuff(f'lowerleg.{x}', 0.3, 1.0, 0.035, 0.025, LEATHER, sides=14); c, d, r = m.on(f'lowerleg.{x}', 0.3); ring(m.bits, c, d, r + 0.04, 0.08, 0.03, LEATHER, f'lowerleg.{x}', sides=14)
    shoes(m, LEATHER, 1.4); N.girdle(m.bits, m.btree, SP.z + 0.1, 0.006, 0.5, 0.02, TUNIC, 'spine', far=1.4); m.belt(0.1, 0.09, LEATHER, th=0.035); f = m.front(0, HP.z + 0.1) or HP; m.ball(f + V((0, -0.05, 0)), (0.055, 0.02, 0.05), TRIM, 'hips', g=0.9); m.skirt(HP.z + 0.1, HP.z - 0.2, 0.24, 0.3, TUNIC, wave=0.03, folds=6, legs=0.8, rows=4, gap=0.5); K.lathe(m.bits, HD + V((0, 0.0, -0.05)), V((0, -0.2, 1)), [(0, 0.17), (0.07, 0.15), (0.1, 0.12)], CLOTH, 'chest', sides=14)
    COATS = {'guest': (((52, 40, 66), (120, 104, 142), (180, 166, 200)), ((36, 10, 62), (92, 36, 134), (148, 90, 194)), ((34, 26, 30), (82, 66, 70), (130, 112, 114))), 'attendant': (((60, 70, 60), (142, 156, 136), (200, 212, 192)), ((8, 44, 26), (34, 112, 66), (90, 172, 116)), ((40, 30, 18), (98, 74, 48), (150, 122, 84))), 'valet': (((130, 130, 140), (220, 220, 228), (255, 255, 255)), ((12, 12, 18), (48, 48, 60), (100, 100, 116)), ((12, 12, 18), (44, 44, 56), (92, 92, 108)))}
    def paint(b, C):
        sk = C3(b, FAIR, 6.0); sh, ve, br = (C3(b, c) for c in C); body = np.where(b.z > HD.z + 0.02, sk, sh); body = np.where(b.ax > abs(bh('hand.l').x) - 0.03, sk, body); body = np.where((b.ax < 0.22) & (b.z < HD.z - 0.06) & ~((b.front > 0) & (b.ax < 0.02 + 0.5 * np.clip(b.z - CH.z, 0, 1))), ve, body); body = mix(body, rgb(226, 190, 90), ss(0.014, 0.007, np.sqrt(b.x ** 2 + (np.mod(b.z, 0.09) - 0.045) ** 2)) * (b.front > 0) * (b.z < CH.z)); body = np.where(b.z < HP.z + 0.06, br, body); ve2 = np.where((b.ax < 0.012) & (b.front > 0), ve * 0.5, ve)
        return b.layer(body, ((LEGS, br), (HEAD, facepaint(b, m, sk, rgb(86, 50, 40), rgb(170, 100, 84))), (HAIR, HR3(b, ((56, 30, 14), (132, 84, 44), (196, 144, 88)))), (CLOTH, sh), (TUNIC, ve2), (LEATHER, C3(b, ((30, 18, 12), (86, 56, 38), (138, 100, 72)))), (TRIM, MT(b, (130, 84, 20), (250, 212, 96))), (EYE, rgb(60, 80, 110) * one(b))))
    coated(m, paint, COATS, 'guest', glow=[], strength=0)


@form
def crone():
    m = Hero(KK, OUT, 'Crone', 'mage', dye=dict(skin=(rgb(16, 84, 58), rgb(158, 244, 190)), hair=(rgb(12, 12, 16), rgb(84, 84, 98))), keep=(HAIR,)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.1, female=True, at=(0, -0.05, 0.2), brow=0.75, jaw=0.95, eye=(0.022, 0.009, 0.013), nose=1.3); hp = m.hp; mane(m, 0.26, 0.055, n=10, a0=1.0, cap=(0.14, 0.152, 0.14))
    # the hat: a wide brim, a crown that leans back and crooks
    K.lathe(m.bits, hp(0, 0.02, 0.13), V((0, 0.15, 1)), [(0.02, 0.1), (-0.02, 0.29), (0.01, 0.3), (0.05, 0.16), (0.16, 0.13), (0.17, 0.12)], LEATHER, 'head', sides=20); P = [hp(0, 0.04, 0.24), hp(0.01, 0.06, 0.38), hp(0.03, 0.12, 0.5), hp(0.12, 0.16, 0.56)]; pipe(m, [curve_(P, i / 9) for i in range(10)], lambda t: 0.125 * (1 - 0.9 * t), LEATHER, 'head', sides=11); ring(m.bits, hp(0, 0.035, 0.2), V((0, 0.15, 1)), 0.135, 0.05, 0.02, TUNIC, 'head', sides=18)
    for s, x in SIDES:
        tg(hp(0.12 * s, 0.0, 0.01), (1, 0.3, 0.2) if s > 0 else (-1, 0.3, 0.2), 0.17, 0.055, HEAD, flat=0.4); ring(m.bits, hp(0.15 * s, -0.01, -0.09), V((1, 0, 0)), 0.028, 0.012, 0.012, TRIM, 'head', sides=10)
        for i in range(2): m.shell(s, x, (0.02 + 0.08 * i, 0, 0.07 - 0.04 * i), (0.14, 0.16, 0.055), TRIM if i == 0 else LEATHER, 0.35 + 0.3 * i, 0.7)
        tg(bh(f'upperarm.{x}') + V((0.08 * s, 0, 0.1)), (1.0 * s, 0, 0.55), 0.2, 0.07, TRIM, f'upperarm.{x}', flat=0.4); m.cuff(f'upperarm.{x}', 0.1, 0.55, 0.02, 0.04, LEATHER, sides=13); m.cuff(f'lowerarm.{x}', 0.45, 1.0, 0.02, 0.06, LEATHER, sides=13)
    m.claws(0.09, 0.024, n=3, spread=0.1); m.toeclaws(0.08, 0.035, 3); m.skirt(HP.z + 0.16, 0.12, 0.235, 0.39, CLOTH, wave=0.04, folds=8, legs=0.75, ry=0.95, n=28, rows=7); m.belt(0.16, 0.07, TUNIC, th=0.03); f = m.front(0, HP.z + 0.16) or HP; tg(f + V((0, -0.03, 0.05)), (0, -0.1, -1), 0.35, 0.14, LEATHER, 'hips', flat=0.3)
    hl = m.staff(-0.55, 0.42, 0.022, FUR); c = hl(0, 0.4, 0); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); K.lathe(m.bits, c, d, [(-0.05, 0.03), (0.0, 0.07), (0.08, 0.065), (0.12, 0.12), (0.34, 0.15), (0.5, 0.1), (0.56, 0.0)], GLOW, 'hand.r', sides=11); [tg(c + d * (0.1 + 0.06 * k), d + V((0.6 * math.sin(k * 2.4), 0.6 * math.cos(k * 2.4), 0.4)), 0.32, 0.075, GLOW, 'hand.r', rings=5) for k in range(7)]
    def paint(b):
        sk = C3(b, ((16, 84, 58), (72, 190, 134), (158, 244, 190)), 6.0); bk = C3(b, ((8, 6, 14), (38, 32, 52), (92, 84, 116)), 4.0); vi = C3(b, ((26, 12, 40), (74, 44, 100), (134, 98, 164))); a = np.arctan2(b.x, -b.y); body = np.where(b.z > CH.z + 0.12 + 0.2 * np.abs(b.ax - 0.08), sk, bk); body = np.where(b.ax > 0.24, sk, body); lines = ss(0.05, 0.02, np.abs(np.abs(a) - 0.35 - 0.25 * np.sin(b.z * 4))); skt = mix(bk, rgb(110, 104, 136) * b.occ, lines * 0.8)
        return b.layer(body, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(10, 50, 44), rgb(30, 90, 70))), (HAIR, HR3(b, ((8, 8, 12), (32, 28, 40), (80, 74, 96)))), (CLOTH, skt), (LEATHER, mix(bk, vi, 0.35)), (TUNIC, vi), (TRIM, MT(b, (92, 58, 20), (224, 178, 96))), (CLAW, b.horn(rgb(20, 60, 50), rgb(80, 160, 120), rgb(200, 240, 200))), (FUR, C3(b, ((60, 24, 8), (142, 72, 28), (200, 122, 60)))), (GLOW, mix(rgb(255, 96, 10), rgb(255, 216, 70), b.noise(9.0, 2, 3))), (EYE, rgb(255, 236, 90) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.55)


def patched(b, bl):      # patches let into the cloth, each a darker square with stitches round it; creases
    g = 3.1; u, v = b.x * g + 0.2 * np.sin(b.z * 3), b.z * g + 0.35 * np.floor(b.x * g); iu, iv = np.floor(u), np.floor(v); on = (np.sin(iu * 12.9 + iv * 78.2 + (b.front > 0) * 3.1) > 0.45) * 1.0; du, dv = np.abs(u - iu - 0.5), np.abs(v - iv - 0.5); e = np.maximum(du, dv); inn = ss(0.34, 0.31, e) * on
    st = ss(0.03, 0.012, np.abs(e - 0.36)) * ss(0.1, 0.5, np.sin((u + v) * 34)) * on; cr = ss(0.8, 1.0, np.sin(b.x * 16 + 5 * b.noise(2.0) + b.z * 5)); return mix(mix(bl * (1 - 0.22 * cr), bl * 0.62, inn), rgb(196, 170, 110), 0.85 * st)
@form
def strawman(collector=False):      # (collector: Northrend's Harvest Collector, which has no hat)
    m = Man(KK, OUT, 'Strawman', leg=1.75, sh=0.5, arm=1.6, w=1.55, ak=1.35, lk=1.75, hk=1.2, fk=1.75, waist=1.35, toes=3, wide=1.75, belly=1.5, hump=1.2, spine=1.05, bend={'chest': 8, 'head': -8}, body_ratio=0.07); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0.02, 0.02, 0.16, 1.05, 1.0, 1.0); hb(0, -0.06, -0.08, 0.12, 1.15, 1.0, 0.9)
    m.head((0, -0.24, 0.17 + 0.05 * collector), sculpt, 1.35 + 0.05 * collector, ratio=0.2); hp = m.hp; m.eyes(0.062, 0.03, (0.026, 0.012, 0.016), -0.25)
    if collector:
        # a sack sewn up the middle and over the brow; one wide mantle of pale cloth, its edge cut to points
        n = 30; vs, gs = [], []
        for q, (r0, zz, g) in enumerate(((0.2, 0.19, 1), (0.38, 0.17, 0.8), (0.62, 0.07, 0.5), (0.8, -0.03, 0.2))):
            for i in range(n): a = math.tau * i / n; w = abs(math.sin(a)); k = (1 + (0.16 if i % 3 == 0 else -0.1 if i % 3 == 1 else 0.0)) if q == 3 else 1; vs.append(HD + V((math.sin(a) * r0 * 1.22 * k, -0.06 - math.cos(a) * r0 * 0.74 * k, zz - (1 - w) * 0.34 * r0 + 0.1 * w * r0 - (0.06 if q == 3 and i % 3 == 0 else 0)))); gs.append(g)
        fs = [(q * n + i, q * n + (i + 1) % n, (q + 1) * n + (i + 1) % n, (q + 1) * n + i) for q in range(3) for i in range(n)]; nv = len(vs); m.bits.add(vs + [v - V((0, 0, 0.035)) for v in vs], [f[::-1] for f in fs] + [tuple(i + nv for i in f) for f in fs] + [(3 * n + i, 3 * n + (i + 1) % n, nv + 3 * n + (i + 1) % n, nv + 3 * n + i)[::-1] for i in range(n)], PLATE, gs + gs, 'chest')
        for i in range(5): e = -0.2 + 0.42 * i; c = hp(0, -0.155 * math.cos(e) - 0.0, 0.02 + 0.15 * math.sin(e)); m.ball(c, (0.045, 0.012, 0.012), METAL, 'head', g=0.1)
        for s, x in SIDES:
            [m.ball(hp((0.03 + 0.04 * i) * s, -0.16 + 0.012 * i, -0.075 + 0.008 * i), (0.008, 0.012, 0.026), METAL, 'head', g=0.1) for i in range(3)]; m.ball(hp(0.07 * s, -0.15, 0.07), (0.06, 0.03, 0.022), HEAD, 'head', rot((0, 1, 0), -0.35 * s), 0.8)
            for t in (0.35,): c, d, r = m.on(f'upperarm.{x}', t); ring(m.bits, c, (d + V((0, 0.1, -0.12 * s))).normalized(), r + 0.005, 0.075, 0.035, FUR, f'upperarm.{x}', sides=14)
            he = bt(f'lowerarm.{x}'); [tg(he + V((-0.02 * s, 0.09 * math.cos(a), 0.09 * math.sin(a))), (1.0 * s, 0.5 * math.cos(a), 0.5 * math.sin(a)), 0.2, 0.022, FUR, f'lowerarm.{x}', rings=3, sides=4) for a in np.linspace(0, 5.6, 8)]
            f_ = bh(f'foot.{x}'); [tg((f_.x + 0.2 * math.sin(a), f_.y + 0.02 - 0.2 * math.cos(a), 0.3), (0.5 * math.sin(a), -0.5 * math.cos(a), -1), 0.2, 0.024, FUR, f'lowerleg.{x}', rings=3, sides=4) for a in np.linspace(0.3, 6.0, 8)]
    else:
        # a sewn mouth of rope, hanging like a moustache; the hat: a broad soft brim, a low crown banded with rope
        pipe(m, [hp(-0.13, -0.09, -0.08), hp(-0.07, -0.17, -0.05), hp(0, -0.19, -0.03), hp(0.07, -0.17, -0.05), hp(0.13, -0.09, -0.08)], lambda t: 0.03, FUR, 'head', sides=7); [pipe(m, [hp(0.03 * s, -0.19, -0.04), hp(0.075 * s, -0.23, -0.16), hp(0.05 * s, -0.24, -0.3)], lambda t: 0.032 * (1 - 0.4 * t), FUR, 'head', sides=7) for s in (1, -1)]
        K.lathe(m.bits, hp(0, 0.03, 0.12), V((0, 0.1, 1)), [(0.0, 0.12), (-0.045, 0.5), (-0.01, 0.52), (0.05, 0.22), (0.2, 0.19), (0.24, 0.13), (0.24, 0.0)], LEATHER, 'head', sides=20); ring(m.bits, hp(0, 0.04, 0.16), V((0, 0.1, 1)), 0.215, 0.055, 0.03, FUR, 'head', sides=18)
        # the cape collar: stiff pale points spread over both shoulders, front and back
        for k in range(11): a = math.tau * k / 11 + 0.28; tg(HD + V((0.3 * math.sin(a), -0.05 - 0.3 * math.cos(a), 0.1 - 0.12 * max(0, math.cos(a)))), (1.0 * math.sin(a), -0.7 * math.cos(a), -0.05 - 0.85 * max(0, math.cos(a)) - 0.3 * max(0, -math.cos(a))), 0.62 + 0.3 * abs(math.sin(a)), 0.33, PLATE, 'chest', flat=0.14, rings=6, profile=lambda t: 0.6 + 0.6 * t - 1.2 * t ** 4)
    for s, x in SIDES:
        for t, bn in ((0.75, 'upperarm'), (0.25, 'lowerarm')): c, d, r = m.on(f'{bn}.{x}', t); ring(m.bits, c, (d + V((0, 0.12, 0.1 * s))).normalized(), r + 0.005, 0.075, 0.035, FUR, f'{bn}.{x}', sides=14)
        c, d, r = m.on(f'lowerarm.{x}', 0.8); K.lathe(m.bits, c, d, [(-0.12, r + 0.02), (0.0, r + 0.09), (0.12, r + 0.13), (0.1, r + 0.02)], CLOTH, f'lowerarm.{x}', sides=14)
        for t in (0.2, 0.85): c, d, r = m.on(f'lowerleg.{x}', t); ring(m.bits, c, (d + V((0.1 * s, 0.15, 0))).normalized(), r + 0.005, 0.08, 0.04, FUR, f'lowerleg.{x}', sides=14); [tg(c + V((0.0, -r - 0.03, 0)), (0.6 * q, -0.4, -1), 0.17, 0.045, FUR, f'lowerleg.{x}', rings=4) for q in (-1, 1)]
    m.claws(0.62, 0.055, n=4, spread=0.3, pid=METAL); m.toeclaws(0.14, 0.09, 3, pid=PLATE); m.belt(0.02, 0.16, LEATHER, th=0.05); f = m.front(-0.15, CH.z) or CH
    P = [m.at(a, z)[0] for a, z in ((-0.75, CH.z + 0.25), (-0.4, CH.z + 0.02), (0.0, SP.z + 0.15), (0.45, SP.z - 0.05), (0.9, HP.z + 0.1))]; P = [p + V((0, -0.04, 0)) for p in P if p is not None]; len(P) > 3 and pipe(m, [curve_(P, i / 13) for i in range(14)], lambda t: 0.055 if not collector else 0.085, LEATHER, 'spine', sides=6, flat=0.5)
    if collector:      # the strap's great buckle, another on the belt, the straps' ends hanging
        for a, z_, t_ in ((-0.4, CH.z + 0.02, 0.6), (0.12, HP.z + 0.06, 0.2)):
            c = m.at(a, z_)[0]
            if c is not None: c = c + V((0, -0.11, 0)); ring(m.bits, c, V((0, -1, 0)), 0.085, 0.04, 0.045, METAL, 'spine' if z_ > SP.z else 'hips', sides=8); tg(c, (0.5, -0.1, -1), 0.34, 0.075, LEATHER, 'spine' if z_ > SP.z else 'hips', flat=0.3, rings=5)
    def paint(b):
        bl = C3(b, ((24, 26, 62), (78, 82, 140), (138, 144, 200)) if not collector else ((22, 28, 60), (62, 80, 132), (122, 144, 196)), 2.6); bl = mix(bl, rgb(46, 44, 90) * b.occ, ss(0.55, 0.72, b.noise(1.8, 3, 5)) * 0.7); wv = 0.5 + 0.5 * np.sin(b.x * 90) * np.sin(b.z * 90); bl = bl * (0.88 + 0.16 * wv) if not collector else patched(b, bl); ro = C3(b, ((92, 62, 20), (196, 150, 66), (246, 212, 124)), 4.0); ro = ro * (0.72 + 0.4 * (0.5 + 0.5 * np.sin(b.x * 55 + b.z * 55)))
        hd = C3(b, ((40, 44, 60), (120, 126, 146), (182, 188, 204)), 5.0); return b.layer(bl, ((LEGS, bl), (HEAD, mix(hd, rgb(20, 20, 32), gauss(b.ax - 0.062 * m.hs, 0.045 * m.hs) * gauss(b.z - m.HC.z - 0.03 * m.hs, 0.035 * m.hs) * (b.front > 0))), (CLOTH, bl), (PLATE, C3(b, ((92, 96, 130), (192, 196, 218), (244, 246, 252)), 3.0)), (LEATHER, C3(b, ((30, 20, 24), (84, 62, 66), (132, 106, 108)))), (FUR, ro), (METAL, MT(b, (60, 64, 92), (190, 196, 224))), (EYE, rgb(255, 150, 50) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.6)


@form
def harvestcollector(): strawman(True)


@form
def tinhead():
    m = Man(KK, OUT, 'Tinhead', leg=2.8, sh=0.38, arm=1.4, w=1.12, ak=1.0, lk=1.0, hk=1.15, fk=1.05, waist=0.88, toes=0, fingers=3, wide=1.35, bend={'head': -2}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0.02, 0.04, 0.12, 1, 1.05, 1.1)
    m.head((0, -0.03, 0.2), sculpt, 1.0, ratio=0.2); hp = m.hp; K.lathe(m.bits, hp(0, 0.01, -0.12), V((0, 0, 1)), [(0, 0.15), (0.0, 0.17), (0.12, 0.172), (0.2, 0.17), (0.3, 0.158), (0.38, 0.115), (0.42, 0.05), (0.45, 0.0)], PLATE, 'head', sides=18, ) ; tg(hp(0, 0.0, 0.29), (0, 0.05, 1), 0.1, 0.05, PLATE)
    # the slit, and the ridge down the face with its breaths
    m.ball(hp(0, -0.14, 0.055), (0.12, 0.045, 0.018), MOUTH, 'head', g=0); ring(m.bits, hp(0, 0.01, 0.09), V((0, 0, 1)), 0.172, 0.028, 0.02, TRIM, 'head', sides=18); ring(m.bits, hp(0, 0.01, 0.02), V((0, 0, 1)), 0.172, 0.028, 0.02, TRIM, 'head', sides=18); tg(hp(0, -0.165, 0.015), (0, 0.0, -1), 0.15, 0.04, TRIM, flat=0.6); [m.eyes(0.045, 0.055, (0.016, 0.01, 0.009), 0)] ; K.lathe(m.bits, HD + V((0, 0, -0.07)), V((0, 0, 1)), [(0, 0.21), (0.06, 0.18), (0.12, 0.15)], PLATE, 'chest', sides=16)
    for s, x in SIDES:
        c, d, r = m.on(f'upperarm.{x}', 0.12); ring(m.bits, c, d, r + 0.004, 0.05, 0.025, LEATHER, f'upperarm.{x}', sides=16); m.cuff(f'lowerarm.{x}', 0.3, 1.0, 0.05, 0.03, PLATE, th=0.035, sides=14); c, d, r = m.on(f'lowerarm.{x}', 0.3); ring(m.bits, c, d, r + 0.045, 0.06, 0.03, TRIM, f'lowerarm.{x}', sides=14); h = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.4); m.ball(h + V((0, 0, 0.05)), (0.13, 0.12, 0.07), PLATE, f'hand.{x}', g=0.7)
        k = bh(f'lowerleg.{x}'); m.ball(k + V((0, -0.05, 0)), (0.13, 0.12, 0.14), PLATE, f'lowerleg.{x}', g=0.7); [ring(m.bits, m.on(f'lowerleg.{x}', 0.05)[0] + V((0, 0, dz)), V((0, 0.2, 1)), 0.135, 0.035, 0.025, TRIM, f'lowerleg.{x}', sides=14) for dz in (0.1, -0.12)]; m.cuff(f'lowerleg.{x}', 0.35, 1.0, 0.04, 0.05, PLATE, th=0.035, sides=14); f = bh(f'foot.{x}'); tg((f.x, f.y - 0.02, 0.08), (0, -1, -0.02), 0.5, 0.17, PLATE, f'toes.{x}', flat=0.8, rings=7, profile=lambda t: 1 - t ** 3); m.ball((f.x, f.y, 0.13), (0.14, 0.17, 0.13), PLATE, f'foot.{x}', g=0.5)
    N.girdle(m.bits, m.btree, HP.z + 0.08, 0.0, 0.14, 0.03, PLATE, 'hips', far=1.4); f = m.front(0, HP.z + 0.05) or HP; tg(f + V((0, -0.02, 0.1)), (0, 0.1, -1), 0.34, 0.15, PLATE, 'hips', flat=0.4, profile=lambda t: 1 - t ** 3); m.ball(f + V((0, -0.05, 0.05)), (0.05, 0.02, 0.05), TRIM, 'hips', g=0.9)
    hl = m.staff(-0.35, 0.7, 0.028, FUR); m.blade(hl, [(0.03, 0.12, 0.28), (0.03, 0.34, 0.2), (0.03, 0.42, 0.42), (0.03, 0.36, 0.6), (0.03, 0.14, 0.62)], METAL, th=0.03); m.blade(hl, [(-0.2, -0.03, 0.42), (-0.24, -0.03, 0.5), (-0.1, -0.03, 0.62)], METAL, th=0.026); tg(hl(0, 0.68, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.4, 0.075, METAL, 'hand.r', flat=0.4)
    def paint(b):
        tn = MT(b, (104, 112, 122), (236, 236, 232)); tn = muscle(b, m, tn, rgb(110, 118, 130), 0.5); tn = mix(tn, rgb(176, 160, 150), ss(0.6, 0.8, b.noise(2.0, 3, 5)) * 0.35); tr = MT(b, (56, 68, 82), (170, 188, 198)); riv = ss(0.012, 0.006, np.abs(np.mod(b.z * 1.0, 0.24) - 0.12)) * (b.ax > 0.04); body = mix(tn, tr * 0.6, np.maximum(ss(0.01, 0.004, b.ax) * (b.z > SP.z), 0) * 0.6)
        return b.layer(body, ((LEGS, tn), (HEAD, tr * 0.4), (PLATE, MT(b, (112, 120, 130), (248, 246, 240))), (TRIM, tr), (LEATHER, C3(b, ((16, 16, 20), (56, 56, 64), (104, 104, 114)))), (MOUTH, rgb(8, 8, 12) * one(b)), (FUR, C3(b, ((60, 34, 16), (142, 92, 48), (200, 146, 90)))), (METAL, MT(b, (110, 120, 136), (250, 252, 255))), (EYE, rgb(255, 170, 60) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.6)


@form
def roar():
    m = Man(KK, OUT, 'Roar', leg=2.9, sh=0.42, arm=1.55, w=1.18, ak=1.05, lk=1.0, hk=1.45, fk=1.6, waist=0.78, toes=3, fingers=3, wide=1.5, digi=0.8, hump=0.4, bend={'spine': 4, 'chest': 8, 'head': -12}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.03, 0.05, 0.15, 1.05, 1.05, 0.95); hb(0, -0.1, -0.035, 0.085, 1.1, 1.05, 0.85); hb(0, -0.17, -0.02, 0.05, 1.25, 0.9, 0.85); hb(0, -0.12, 0.04, 0.045, 0.8, 1.6, 0.9); hb(0, -0.13, -0.115, 0.05, 1.1, 1.1, 0.6)
        for s in (1, -1): hb(0.06 * s, -0.11, 0.075, 0.035, 1.3, 0.8, 0.6); hb(0.045 * s, -0.185, -0.045, 0.042); hb(0.09 * s, -0.03, -0.04, 0.07); hb(0.058 * s, -0.148, 0.045, 0.022, 1.2, 0.8, 0.8, neg=True)
    m.head((0, -0.13, 0.18), sculpt, 1.35, ratio=0.2, smooth=2); hp = m.hp; m.eyes(0.06, 0.045, (0.022, 0.011, 0.013), -0.35); m.ball(hp(0, -0.215, 0.012), (0.04, 0.025, 0.026), LEATHER, 'head', g=0.6); m.ball(hp(0, -0.155, -0.085), (0.08, 0.055, 0.03), MOUTH, 'head', g=0)
    for s in (1, -1): tg(hp(0.05 * s, -0.2, -0.07), (0, -0.05, -1), 0.12, 0.028, BONE, rings=5); tg(hp(0.04 * s, -0.17, -0.11), (0, -0.1, 1), 0.07, 0.022, BONE, rings=4); tg(hp(0.1 * s, 0.02, 0.13), (0.7 * s, 0.1, 1), 0.17, 0.1, HEAD, flat=0.5, profile=lambda t: 1 - t ** 3)
    # the collar: a deep dark band studded gilt; gilt bracers ringed three times; a plate loincloth; the tail
    K.lathe(m.bits, HD + V((0, -0.02, -0.12)), V((0, -0.22, 1)), [(0, 0.34), (0.02, 0.37), (0.12, 0.31), (0.19, 0.25), (0.19, 0.2)], LEATHER, 'chest', sides=20); [ring(m.bits, HD + V((0, -0.02, -0.12)) + V((0, -0.22, 1)).normalized() * z, V((0, -0.22, 1)), r, 0.035, 0.025, TRIM, 'chest', sides=20) for z, r in ((0.015, 0.365), (0.18, 0.255))]; [m.ball(HD + V((0.345 * math.sin(a), -0.05 - 0.345 * math.cos(a), -0.045 + 0.07 * math.cos(a))), 0.028, TRIM, 'chest', g=0.9, seg=7, rings=5) for a in np.linspace(0, 6.28, 13)[:-1]]
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.25, 0.95, 0.04, 0.03, LEATHER, th=0.03, sides=14); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.045, 0.07, 0.04, TRIM, f'lowerarm.{x}', sides=14) for t in (0.25, 0.6, 0.95)]; c, d, r = m.on(f'upperarm.{x}', 0.85); ring(m.bits, c, d, r + 0.005, 0.08, 0.03, TRIM, f'upperarm.{x}', sides=14)
    N.girdle(m.bits, m.btree, HP.z + 0.08, 0.0, 0.17, 0.04, TRIM, 'hips', far=1.4); m.skirt(HP.z + 0.05, HP.z - 0.24, 0.25, 0.31, LEATHER, wave=0.03, folds=6, legs=0.85, rows=4); tg(m.front(0, HP.z + 0.05) or HP, (0, -0.1, -1), 0.42, 0.17, LEATHER, 'hips', flat=0.3)
    P = [HP + V((0, 0.2, 0.02)), HP + V((0.05, 0.5, -0.15)), HP + V((0.2, 0.65, -0.55)), HP + V((0.35, 0.8, -0.75)), HP + V((0.4, 0.95, -0.6))]; pipe(m, [curve_(P, i / 13) for i in range(14)], lambda t: 0.06 * (1 - 0.45 * t), LEGS + 20, 'hips', sides=8); [tg(P[-1], (0.3 * q, 0.6, 0.8), 0.22, 0.06, HAIR, 'hips') for q in (-1, 0, 1)]
    m.claws(0.16, 0.045, n=3, spread=0.14); m.toeclaws(0.15, 0.06, 3)
    def paint(b):
        f = b.fur(rgb(116, 58, 18), rgb(206, 128, 58), rgb(248, 190, 112)); dk = b.fur(rgb(80, 30, 10), rgb(158, 78, 34), rgb(214, 130, 70)); bel = ss(0.2, 0.7, b.front) * ss(0.28, 0.1, b.ax) * (b.z < HD.z) * (b.z > HP.z); body = mix(f, rgb(250, 212, 152) * b.occ, bel * 0.55); body = muscle(b, m, body, rgb(130, 70, 28), 0.4); body = mix(body, dk, ss(0.5, 0.8, b.ax) * 0.4)
        hd = mix(f, rgb(252, 226, 180) * b.occ, gauss(b.ax, 0.085 * m.hs) * gauss(b.z - m.HC.z + 0.07 * m.hs, 0.05 * m.hs) * (b.front > 0.2) * 0.8); hd = mix(hd, rgb(40, 20, 12), gauss(b.ax - 0.06 * m.hs, 0.03 * m.hs) * gauss(b.z - m.HC.z - 0.045 * m.hs, 0.022 * m.hs) * (b.front > 0) * 0.8)
        return b.layer(body, ((LEGS, mix(f, dk, ss(HP.z, 0.3, b.z))), (LEGS + 20, f), (HEAD, hd), (HAIR, dk), (LEATHER, C3(b, ((34, 28, 14), (88, 74, 40), (140, 122, 74)))), (TRIM, MT(b, (120, 80, 16), (250, 212, 92))), (BONE, b.horn(rgb(180, 160, 120), rgb(244, 234, 206), rgb(255, 255, 246))), (CLAW, b.horn(rgb(80, 60, 50), rgb(190, 170, 146), rgb(250, 242, 224))), (MOUTH, rgb(110, 20, 20) * one(b)), (EYE, rgb(190, 255, 70) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.5)


@form
def aran():
    m = Hero(KK, OUT, 'Aran', 'knight', dye=dict(hair=(rgb(96, 92, 100), rgb(232, 228, 234))), keep=(HAIR,)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.12, at=(0, -0.05, 0.18), brow=0.75, jaw=1.15, eye=(0.019, 0.009, 0.012), nose=1.1); hp = m.hp; ears(m); mane(m, 0.18, 0.06, n=10, a0=1.1, cap=(0.146, 0.158, 0.148)); beard(m, 0.1, 0.04, rows=2)
    for s in (1, -1):      # two braids to his breast, bound at the end
        P = [hp(0.11 * s, -0.07, -0.02), hp(0.13 * s, -0.12, -0.2), hp(0.11 * s, -0.17, -0.4), hp(0.1 * s, -0.19, -0.56)]; pipe(m, [curve_(P, i / 15) for i in range(16)], lambda t: 0.034 * (1 + 0.3 * math.sin(t * 28)), HAIR, 'head', sides=7); m.ball(P[-1], (0.035, 0.035, 0.045), TRIM, 'head', g=0.8)
    # the headpiece: a flared band with two tall points either side of the brow, standing behind his head
    slab(m, sym([(0.0, m.HC.z + 0.1), (0.13, m.HC.z + 0.08), (0.19, m.HC.z + 0.24), (0.25, m.HC.z + 0.46), (0.11, m.HC.z + 0.24), (0.0, m.HC.z + 0.22)]), m.HC.y + 0.1, m.HC.y + 0.05, PLATE, 'head', 0.93, 0.4); ring(m.bits, hp(0, 0.02, 0.11), V((0, 0.1, 1)), 0.155, 0.06, 0.022, TRIM, 'head', sides=18)
    for s, x in SIDES:
        for i, (dz, w, L, e) in enumerate(((0.13, 0.26, 0.72, 0.2), (0.03, 0.22, 0.56, -0.08))): u = bh(f'upperarm.{x}'); tg(u + V((-0.12 * s, 0.0, dz)), (s, 0.0, e), L, w, PLATE if i == 0 else TUNIC, 'chest' if i == 0 else f'upperarm.{x}', flat=0.28, rings=7, bend=V((0, 0, 1)), bendk=0.18, profile=lambda t: 0.9 + 0.5 * t - 1.4 * t ** 4)
    wide_sleeves(m, r=0.12); m.skirt(HP.z + 0.18, 0.05, 0.25, 0.4, CLOTH, wave=0.035, folds=7, legs=0.7, n=30, rows=8); m.belt(0.19, 0.12, TUNIC, th=0.035); f = m.front(0, HP.z + 0.2) or HP; tg(f + V((0, -0.04, 0.05)), (0, -0.05, -1), 0.2, 0.09, GLOW, 'hips', flat=0.4); shoes(m); Y = lambda z: -0.29 - 0.12 * (1 - z / HP.z); N.panel(m.bits, [V((0, Y(z) - 0.01, z)) for z in np.linspace(HP.z + 0.1, 0.1, 7)], 0.14, 0.016, CLOTH + 18, 'hips', taper=-0.35); K.lathe(m.bits, HD + V((0, 0.02, -0.06)), V((0, -0.08, 1)), [(0, 0.21), (0.1, 0.18), (0.16, 0.19), (0.12, 0.13)], TUNIC, 'chest', sides=16)
    def paint(b):
        sk = C3(b, FAIR, 6.0); vi = C3(b, ((36, 28, 70), (92, 78, 148), (152, 140, 204)), 4.0); mg = C3(b, ((52, 14, 42), (118, 50, 94), (176, 108, 150)), 4.0); sv = MT(b, (110, 100, 130), (228, 214, 236)); a = np.arctan2(b.x, -b.y); body = np.where(b.z > HD.z + 0.02, sk, np.where(b.ax < 0.12, mg, vi)); body = mix(body, sv, ss(0.018, 0.008, np.abs(b.ax - 0.12)) * (b.ax < 0.3)); body = np.where(b.ax > abs(bh('hand.l').x) - 0.02, sk, body)
        skt = np.where(np.abs(a) < 0.95, mg, vi); skt = mix(skt, sv, np.maximum(ss(0.04, 0.02, np.abs(np.abs(a) - 0.95)), ss(0.025, 0.012, np.abs(b.z - 0.12)))); w = 0.14 + 0.05 * (1 - b.z / HP.z); pn = mix(C3(b, ((26, 12, 30), (74, 42, 78), (130, 94, 134))), sv, np.maximum(ss(0.75, 0.9, b.ax / w), ss(0.12, 0.05, np.abs(np.abs(b.ax) - 0.09 * np.abs(np.sin(b.z * 8))) / 0.2) * 0.75)); sl = np.where(b.g > 0.9, sv, vi)
        pl = mix(MT(b, (66, 50, 100), (176, 160, 216)), rgb(236, 220, 246), ss(0.75, 0.95, b.g) * 0.6); return b.layer(body, ((LEGS, mg), (HEAD, facepaint(b, m, sk, rgb(86, 56, 50), rgb(170, 110, 100))), (HAIR, HR3(b, ((96, 92, 100), (178, 174, 180), (232, 230, 232)))), (CLOTH, np.where(b.z > HP.z + 0.4, mix(vi, mg, 0.4), skt)), (CLOTH + 18, pn), (PLATE, pl), (TUNIC, mix(vi, sv, ss(0.6, 0.9, b.g) * 0.4)), (TRIM, sv), (LEATHER, C3(b, ((30, 14, 26), (78, 44, 66), (130, 90, 116)))), (GLOW, mix(rgb(60, 110, 230), rgb(180, 230, 255), b.g)), (EYE, rgb(120, 170, 255) * one(b))))
    m.paint(FORM, paint, glow=[GLOW], strength=0.4)


def goatlegs(m, k=1.0, pid=FUR, rows=5, long_=0.24):      # a shaggy pelt from hip to pastern
    for s, x in SIDES:
        for i in range(rows):
            bn, t = (f'upperleg.{x}', i / (rows * 0.55)) if i < rows * 0.55 else (f'lowerleg.{x}', (i - rows * 0.55) / (rows * 0.5)); c, d, r = m.on(bn, min(0.95, t))
            for j in range(8): a = math.tau * (j + 0.5 * (i % 2)) / 8; q = V((math.sin(a), -math.cos(a), 0)); m.tg(c + q * r * 0.8, q * 0.35 + V((0, 0.1, -1)), long_ * k * (1 + 0.15 * math.sin(3 * j + i)), 0.095 * k, pid, bn, part=m.hair, flat=0.45, rings=4)


@form
def illhoof():
    m = stand('satyr', 'Illhoof'); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.25, at=(0, -0.08, 0.16), brow=1.0, jaw=1.1, eye=(0.022, 0.009, 0.012), nose=1.1); hp = m.hp; mane(m, 0.24, 0.07, n=10, a0=1.1); beard(m, 0.3, 0.05, wide=0.8, rows=2)
    for s, x in SIDES:
        P = [hp(0.07 * s, -0.04, 0.17), hp(0.13 * s, -0.06, 0.29), hp(0.24 * s, 0.0, 0.33), hp(0.3 * s, 0.06, 0.24), hp(0.24 * s, 0.03, 0.17)]; pipe(m, [curve_(P, i / 19) for i in range(20)], lambda t: 0.055 * (1 - 0.8 * t ** 1.5) * (1 + 0.1 * math.sin(t * 60)), CLAW, 'head', sides=8); tg(hp(0.12 * s, 0.0, 0.0), (1.0 * s, 0.35, 0.25), 0.27, 0.075, HEAD, flat=0.35)
        # the pelt on his shoulders, elbows and round his neck
        u = bh(f'upperarm.{x}')
        for i in range(3):
            for j in range(6): a = -1.3 + 2.6 * j / 5; tg(u + V((s * (-0.06 + 0.1 * i), 0.18 * math.sin(a), 0.2 * math.cos(a) - 0.03 * i)), (0.8 * s, 0.5 * math.sin(a), 0.35 - 0.45 * i), 0.3, 0.11, FUR, 'chest' if i == 0 else f'upperarm.{x}', part=m.hair, flat=0.45, rings=5, bend=V((0, 0, -1)), bendk=0.8)
        for t in (0.15, 0.4): c, d, r = m.on(f'lowerarm.{x}', t); [tg(c + V((0, math.sin(a), math.cos(a))) * r * 0.8, d * 0.6 + V((0, math.sin(a), math.cos(a))) * 0.6, 0.24, 0.08, FUR, f'lowerarm.{x}', part=m.hair, flat=0.45, rings=4) for a in np.linspace(-0.4, 2.8, 5)]
    for k in range(9): a = -1.3 + 2.6 * k / 8; p = m.at(a, HD.z - 0.13)[0]; p is not None and tg(p, (0.35 * math.sin(a), -0.35, -1), 0.34, 0.11, FUR, 'chest', part=m.hair, flat=0.45, rings=5)
    goatlegs(m); hooves(m, 1.15); m.claws(0.18, 0.04, n=3, spread=0.15, pid=METAL); m.belt(0.04, 0.12, LEATHER, th=0.035); f = m.front(0, HP.z + 0.04) or HP; [m.ball(f + V((0.13 * k, -0.04 + 0.02 * abs(k), 0)), (0.045, 0.02, 0.045), METAL, 'hips', g=0.8) for k in (-1, 0, 1)]; N.panel(m.bits, [f + V((0, -0.03 - 0.05 * t, -0.02 - 0.5 * t)) for t in np.linspace(0, 1, 6)], 0.2, 0.02, CLOTH, 'hips', taper=0.25)
    P = [HP + V((0, 0.2, 0.05)), HP + V((-0.1, 0.5, -0.2)), HP + V((-0.3, 0.55, -0.7)), HP + V((-0.25, 0.7, -1.1))]; pipe(m, [curve_(P, i / 13) for i in range(14)], lambda t: 0.05 * (1 - 0.6 * t), LEGS + 20, 'hips', sides=7); tg(P[-1], (0.1, 0.2, -1), 0.24, 0.07, FUR, 'hips')
    def paint(b):
        rd = C3(b, ((84, 8, 26), (184, 34, 62), (238, 96, 112)), 3.0); rd = muscle(b, m, rd, rgb(90, 10, 30), 0.5); fu = HR3(b, ((24, 8, 8), (76, 32, 28), (134, 72, 58)))
        return b.layer(rd, ((LEGS, fu), (LEGS + 20, rd), (HEAD, facepaint(b, m, rd, rgb(60, 6, 18), rgb(90, 14, 30))), (HAIR, mix(fu, rgb(110, 18, 24), 0.35)), (FUR, fu), (LEATHER, C3(b, ((36, 22, 30), (96, 66, 78), (150, 116, 126)))), (CLOTH, C3(b, ((60, 48, 50), (142, 120, 116), (196, 178, 168)))), (METAL, MT(b, (60, 54, 74), (186, 178, 206))), (CLAW, b.horn(rgb(34, 22, 58), rgb(96, 78, 136), rgb(176, 162, 206))), (EYE, rgb(255, 210, 90) * one(b))))
    m.paint(FORM, paint, strength=0.6)


@form
def unboundseer():
    """Crystalsong's Unbound Seer: a satyr gone to starlight: white antlers in three tines, long navy hair and beard, a pale furred yoke of shoulders over a body that
    darkens down to near-black shaggy legs."""
    m = stand('satyr', 'Unboundseer'); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.05, at=(0, -0.06, 0.16), brow=1.0, jaw=0.9, eye=(0.022, 0.009, 0.012), nose=1.2); hp = m.hp; mane(m, 0.42, 0.06, n=13, a0=0.95); beard(m, 0.46, 0.05, wide=0.8, rows=3)
    for s, x in SIDES:
        P = [hp(0.06 * s, 0.0, 0.17), hp(0.13 * s, 0.02, 0.36), hp(0.3 * s, 0.02, 0.45), hp(0.47 * s, -0.02, 0.5), hp(0.54 * s, -0.06, 0.66)]; pipe(m, [curve_(P, i / 17) for i in range(18)], lambda t: 0.058 * (1 - 0.75 * t ** 1.6), CLAW, 'head', sides=7)
        for a, d, L in ((hp(0.17 * s, 0.02, 0.4), (-0.15 * s, -0.1, 1), 0.3), (hp(0.32 * s, 0.02, 0.46), (0.15 * s, -0.2, 1), 0.28), (hp(0.44 * s, 0.0, 0.49), (1 * s, 0.1, -0.25), 0.2), (hp(0.1 * s, 0.0, 0.29), (0.5 * s, -0.9, 0.5), 0.17)): tg(a, d, L * m.hs, 0.045 * m.hs, CLAW, 'head', bend=V((-0.3 * s, -0.3, 0.6)), bendk=0.5, rings=5)
        tg(hp(0.12 * s, 0.0, 0.0), (1.0 * s, 0.35, 0.45), 0.3, 0.06, HEAD, flat=0.35); [tg(hp(0.13 * s, -0.08 + 0.05 * i, 0.06), (0.3 * s, -0.25 + 0.1 * i, -1), 0.42, 0.045, HAIR, 'head', part=m.hair, flat=0.5, rings=6) for i in range(3)]
        u = bh(f'upperarm.{x}')
        for i in range(3):      # the yoke: pale fur lapped over the shoulder, a few hard points standing up out of it
            for j in range(7): a = -1.4 + 2.8 * j / 6; tg(u + V((s * (-0.1 + 0.11 * i), 0.19 * math.sin(a), 0.2 * math.cos(a) - 0.03 * i)), (0.9 * s, 0.5 * math.sin(a), 0.1 - 0.5 * i), 0.27, 0.13, FUR, 'chest' if i == 0 else f'upperarm.{x}', part=m.hair, flat=0.4, rings=5, bend=V((0, 0, -1)), bendk=1.0)
        for k in range(3): tg(u + V((s * (-0.08 + 0.1 * k), 0.02, 0.19 - 0.03 * k)), (0.5 * s, 0.1, 1), 0.2 - 0.02 * k, 0.05, CLAW, 'chest', rings=4)
        for t in (0.3, 0.55, 0.8): c, d, r = m.on(f'lowerarm.{x}', t); [tg(c + V((0, math.sin(a), math.cos(a))) * r * 0.8, d * 0.8 + V((0, math.sin(a), math.cos(a))) * 0.5, 0.2, 0.06, FUR + 20, f'lowerarm.{x}', part=m.hair, flat=0.45, rings=4) for a in np.linspace(0.6, 2.6, 3)]
    for k in range(9): a = -1.2 + 2.4 * k / 8; p = m.at(a, HD.z - 0.12)[0]; p is not None and tg(p, (0.35 * math.sin(a), -0.35, -1), 0.26, 0.1, FUR, 'chest', part=m.hair, flat=0.4, rings=5)
    goatlegs(m); hooves(m, 1.2); m.claws(0.17, 0.034, n=4, spread=0.15, pid=CLAW)
    P = [HP + V((0, 0.2, 0.05)), HP + V((-0.1, 0.5, -0.2)), HP + V((-0.3, 0.55, -0.7)), HP + V((-0.25, 0.7, -1.1))]; pipe(m, [curve_(P, i / 13) for i in range(14)], lambda t: 0.045 * (1 - 0.6 * t), LEGS + 20, 'hips', sides=7); tg(P[-1], (0.1, 0.2, -1), 0.24, 0.07, HAIR, 'hips')
    def paint(b):
        up = ss(HP.z - 0.1, CH.z + 0.15, b.z); dk, pl = C3(b, ((18, 18, 44), (62, 58, 104), (130, 124, 176)), 3.0), C3(b, ((104, 96, 142), (196, 190, 224), (244, 242, 255)), 3.0); sk = mix(dk, pl, np.clip(0.12 + 0.75 * up, 0, 1)); sk = muscle(b, m, sk, rgb(40, 36, 84), 0.6); st = ss(0.7, 0.95, np.sin(b.z * 22 + 5 * b.noise(3.0) + 6 * b.ax)); sk = mix(sk, sk * 0.72, 0.6 * st); arm = ss(m.HP.x + 0.55, 1.1, b.ax); sk = mix(sk, dk, 0.35 * arm)
        lg = HR3(b, ((10, 10, 26), (40, 36, 74), (104, 98, 146))); lg = mix(lg, HR3(b, ((60, 54, 96), (142, 134, 182), (214, 208, 236))), 0.6 * ss(HP.z * 0.72, HP.z, b.z)); return b.layer(sk, ((LEGS, lg), (LEGS + 20, dk), (HEAD, facepaint(b, m, mix(dk, pl, 0.35), rgb(24, 24, 60), rgb(70, 66, 120))), (HAIR, HR3(b, ((6, 8, 28), (22, 32, 78), (70, 96, 158)))), (FUR, mix(HR3(b, ((14, 14, 34), (48, 44, 86), (112, 106, 156))), HR3(b, ((120, 112, 158), (206, 200, 230), (250, 248, 255))), ss(HP.z - 0.05, HP.z + 0.25, b.z))), (FUR + 20, HR3(b, ((60, 56, 104), (136, 130, 184), (208, 202, 236)))), (CLAW, mix(rgb(40, 38, 66) * b.occ, b.horn(rgb(150, 148, 178), rgb(224, 224, 240), rgb(255, 255, 255)), ss(HP.z * 0.3, HP.z * 0.5, b.z))), (EYE, rgb(120, 230, 255) * one(b))))
    m.paint(FORM, paint, strength=0.8)


def imp_(vest):
    m = Man(KK, OUT, 'Homunculus', leg=2.4, sh=0.3, arm=1.75, w=0.88, ak=0.62, lk=0.8, hk=1.6, fk=1.7, waist=0.85, body_ratio=0.1, toes=3, fingers=3, wide=1.6, digi=0.9, hump=0.4, spine=0.95, bend={'spine': 8, 'chest': 12, 'head': -18}, more=lambda m, bl: [bl(m.HP.lerp(m.CH, t), 0.17, 1.1, 0.9, 1) for t in (0, 0.2, 0.4, 0.6)]); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):      # a wide flat head, all grin: a heavy brow, a stub of nose, the jaw thrust out
        hb(0, 0.02, 0.05, 0.13, 1.15, 1.05, 0.8); hb(0, -0.09, -0.05, 0.1, 1.35, 1.0, 0.75); hb(0, -0.12, 0.06, 0.045, 2.3, 0.8, 0.6); hb(0, -0.18, -0.005, 0.025, 1.2, 1, 0.9); hb(0, -0.12, -0.12, 0.07, 1.6, 1.0, 0.5)
        for s in (1, -1): hb(0.07 * s, -0.145, 0.025, 0.03, 1.2, 0.8, 0.75, neg=True)
    m.head((0, -0.17, 0.12), sculpt, 1.3, ratio=0.2, smooth=2); hp = m.hp; m.eyes(0.068, 0.028, (0.03, 0.014, 0.018), -0.3); m.ball(hp(0, -0.165, -0.075), (0.125, 0.05, 0.035), MOUTH, 'head', g=0)
    for k in range(8): u = (k - 3.5) / 3.5; tg(hp(0.115 * u, -0.2 + 0.04 * u * u, -0.045), (0, -0.05, -1), 0.05, 0.022, BONE, rings=3); tg(hp(0.115 * u, -0.2 + 0.04 * u * u, -0.105), (0, -0.05, 1), 0.05, 0.022, BONE, rings=3)
    for s, x in SIDES:
        slab(m, [(m.HC.x + s * a * m.hs, m.HC.z + b_ * m.hs) for a, b_ in ((0.08, 0.1), (0.3, 0.15), (0.62, 0.05), (0.45, -0.03), (0.28, -0.1), (0.1, -0.05))][::s], m.HC.y - 0.01, m.HC.y + 0.05, HEAD, 'head', 0.85, 0.4); [ring(m.bits, hp((0.25 + 0.07 * k) * s, 0.01, -0.09 + 0.02 * k), V((0.2, 1, 0)), 0.036, 0.014, 0.012, METAL, 'head', sides=9) for k in (0, 1)]
        for k in range(3): tg(hp(0.03 * s + 0.035 * k * s, -0.06, 0.13), (0.5 * s * k, -0.35, 1), 0.13 - 0.02 * k, 0.025, HAIR, rings=4)
    goatlegs(m, 0.85, rows=4, long_=0.26); m.claws(0.2, 0.05, n=3, spread=0.16); m.toeclaws(0.15, 0.06, 3)
    P = [HP + V((0, 0.15, 0.05)), HP + V((0.1, 0.5, 0.0)), HP + V((0.25, 0.8, -0.3)), HP + V((0.2, 1.1, -0.35)), HP + V((0.1, 1.3, -0.1))]; pipe(m, [curve_(P, i / 15) for i in range(16)], lambda t: 0.05 * (1 - 0.65 * t), LEGS + 20, 'hips', sides=7); tg(P[-1], (-0.1, 0.4, 1), 0.2, 0.08, HAIR, 'hips', flat=0.4, profile=lambda t: 1 - t)
    def paint(b):
        c = ((150, 50, 6), (246, 134, 30), (255, 206, 90)) if vest else ((86, 52, 126), (176, 134, 212), (236, 208, 252)); f = ((90, 12, 6), (190, 42, 20), (244, 104, 44)) if vest else ((52, 22, 78), (118, 66, 146), (190, 142, 206)); sk = C3(b, c, 3.0); sk = muscle(b, m, sk, rgb(*c[0]), 0.45); fu = HR3(b, f)
        cl = C3(b, ((60, 74, 120), (160, 180, 222), (232, 242, 255))); cl = np.where((np.abs(np.arctan2(b.x, -b.y)) < 0.62), sk, cl); aa = np.abs(np.arctan2(b.x, -b.y)); on = (b.z > m.SP.z - 0.05) & (b.z < m.HD.z - 0.02) & (aa > 0.55) & (b.ax < 0.3); body = np.where(on, mix(C3(b, ((60, 74, 120), (160, 180, 222), (232, 242, 255))), rgb(150, 30, 24), ss(0.06, 0.03, np.abs(aa - 0.63))), sk) if vest else sk
        return b.layer(body, ((LEGS, mix(sk, fu, 0.6)), (LEGS + 20, sk), (HEAD, sk), (HAIR, fu), (FUR, fu), (CLOTH, mix(cl, rgb(140, 40, 30), ss(0.05, 0.02, np.abs(np.abs(np.arctan2(b.x, -b.y)) - 0.7)))), (MOUTH, rgb(70, 10, 20) * one(b)), (BONE, b.horn(rgb(190, 170, 140), rgb(248, 238, 214), rgb(255, 255, 248))), (CLAW, b.horn(rgb(60, 40, 60), rgb(190, 170, 196), rgb(250, 244, 250))), (METAL, MT(b, (40, 60, 50), (140, 190, 160))), (EYE, (rgb(255, 224, 80) if vest else rgb(255, 60, 60)) * one(b))))
    m.paint(FORM, paint, strength=0.8)
@form
def homunculus(): imp_(False)
@form
def kilrek(): imp_(True)


if __name__ == '__main__': FORMS[FORM]()
