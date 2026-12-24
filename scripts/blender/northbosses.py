# The masters of Northrend's dungeons, dressed on northhalls.py's bodies (KayKit's Barbarian rig, outkit.py):
#
#   ingvar      Utgarde Keep: a vrykul risen, white-skinned, long pale dreadlocks and plaited beard, red-brown spiked plate on his
#               shoulders and arms, dark red breeches and boots, a great crescent axe.
#   ymiron      Utgarde Pinnacle: a crowned helm in great curled ram's horns, a red plaited beard, tattooed arms, a scaled mantle, a
#               bronze mask at his belt with burning eyes, grey greaves.
#   galdarah    Gundrak: a blue forest troll in ribbed bone-and-rust armour, a crest of maroon mane and a beast's skull over
#               his head, a rhino's skull with burning eyes on each shoulder.
#   loken       the Halls of Lightning: a golden titan-made man, blond mane and beard under a white band, a white tunic, a pale stole
#               edged in blue, stone bracers and knees, sandals bound to the knee.
#   malganis    the Culling of Stratholme: a dreadlord in black plate edged in violet steel, two horns, vast ragged wings, hooves.
#   trialknight the Trial of the Champion: black plate with red fire in its shoulders, tall pale horns on a fanged helm, a skull at the
#               belt, a jagged sword.
#   tyrannus    the Pit of Saron: a tall crowned helm with a blue stone, blue light round his head, dark green and violet plate, a huge
#               violet runed mace.
#   marwyn      the Halls of Reflection: a drowned captain, ghost-blue, yellow eyes under a crested helm, two broad notched swords.
#   devourer    the Forge of Souls: a vast floating head with three faces, plates of red-lit stone behind them like petals.
#
#   python scripts/blender/northbosses.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from northhalls import *
from northhalls import curve_, random_
from outhalls import wings, flap
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
def boots(m, pid, L=0.24, w=0.12, h=0.1):
    for s, x in SIDES: f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.12, h * 0.85), (w, L, h), pid, f'toes.{x}', g=0.5)
def skull(m, c, r, bone, pid=BONE, d=(0, -1, 0), eye=GLOW, horn=0.0):
    """A small skull facing d: dome, cheeks, jaw, two eyes."""
    d = V(d).normalized(); u = V((0, 0, 1)); w = d.cross(u).normalized(); u = w.cross(d); P = lambda a, b, e: V(c) + (w * a + d * b + u * e) * r; q = V((0, -1, 0)).rotation_difference(d)
    m.ball(P(0, 0, 0.1), (r * 0.8, r * 0.85, r * 0.75), pid, bone, q, 0.7); m.ball(P(0, 0.45, -0.5), (r * 0.48, r * 0.5, r * 0.42), pid, bone, q, 0.5)
    for s in (1, -1): m.ball(P(0.34 * s, 0.72, 0.02), (r * 0.24, r * 0.16, r * 0.2), eye, bone, q, 1, seg=8, rings=5); horn and m.tg(P(0.6 * s, 0.2, 0.4), w * s + u * 0.6, r * horn, r * 0.3, pid, bone, bend=d * 0.5 + u, bendk=1.2)
    return P
def spikes(m, o, dirs, L, w, pid, bone): [m.tg(V(o) + V(d).normalized() * 0.02, d, L, w, pid, bone, rings=4, sides=5) for d in dirs]


@form
def ingvar():
    m = warrior('Ingvar', leg=3.1, w=1.16, ak=1.16, lk=1.0, sh=0.4, bend={'spine': 8, 'chest': 16, 'head': -20}, toes=0); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.22, at=(0, -0.1, 0.13), brow=0.8, jaw=1.2, eye=(0.028, 0.011, 0.012), nose=1.2); hp = m.hp; crop(m, 15, 0.85, 0.05, 2.2, e=0.12, drop=0.8)
    for s in (1, -1): rope(m, hp(0.05 * s, -0.16, -0.12), (0.12 * s, -0.35, -1), 0.62, 0.042); tg(hp(0.03 * s, -0.17, -0.05), (0.8 * s, -0.3, -0.6), 0.2, 0.036, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=0.9); rope(m, hp(0.12 * s, -0.04, 0.02), (0.3 * s, -0.2, -1), 0.74, 0.036)
    rope(m, hp(0, -0.17, -0.14), (0, -0.45, -1), 0.78, 0.05, n=7)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        if s < 0 or True: [m.shell(s, x, (ox, 0, oz), (0.23 * q, 0.25 * q, 0.12 * q), PLATE, 0.32 + 0.3 * i, 0.5) for i, (ox, oz, q) in enumerate(((0.03, 0.08, 1.05), (0.13, 0.01, 1.0)))]; spikes(m, u + V((0.06 * s, 0, 0.2)), ((0.5 * s, -0.5, 1), (0.6 * s, 0.4, 1), (1 * s, -0.1, 0.5)), 0.34, 0.07, METAL, f'upperarm.{x}')
        m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.05, 0.06, PLATE, sides=11); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.055, 0.04, 0.025, METAL, f'lowerarm.{x}', sides=11) for t in (0.08, 0.92)]; c, d, r = m.on(f'lowerarm.{x}', 0.45); spikes(m, c + V((0, 0.02, r + 0.03)), ((0, 0.2, 1),), 0.2, 0.055, METAL, f'lowerarm.{x}')
        m.cuff(f'lowerleg.{x}', -0.02, 1.0, 0.045, 0.03, PLATE); c, d, r = m.on(f'lowerleg.{x}', 0.0); m.ball(c + V((0, -r - 0.02, 0.03)), (0.1, 0.06, 0.12), METAL, f'lowerleg.{x}', g=0.6); spikes(m, c + V((0, -r - 0.06, 0.05)), ((0.1 * s, -0.9, 0.6),), 0.16, 0.05, METAL, f'lowerleg.{x}'); furtop(m, f'lowerleg.{x}', 0.85, 0.14, 0.06, 10)
    boots(m, PLATE); m.belt(0.13, 0.13, LEATHER, th=0.045); f = m.front(0, HP.z + 0.13) or HP; m.ball(f + V((0, -0.05, 0)), (0.1, 0.035, 0.09), METAL, 'hips', g=0.8); rag(m, 12, 0.32, 0.13, CLOTH, 0.08); [tg(f + V((0.08 * k, -0.02, -0.06)), (0.04 * k, -0.12, -1), 0.6, 0.12, CLOTH, 'hips', flat=0.25, rings=5, profile=lambda t: 1 - 0.5 * t ** 3) for k in (-1, 0, 1)]
    hl = m.staff(-0.55, 0.85, 0.03, LEATHER); m.ball(hl(0, -0.57, 0), 0.05, METAL, 'hand.r'); ring(m.bits, hl(0, 0.68, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.035, 0.3, 0.02, METAL, 'hand.r', sides=8)
    m.blade(hl, [(0.03, 0.42, 0.28), (0.03, 0.52, 0.42), (0.03, 0.55, 0.6), (0.03, 0.5, 0.8), (0.03, 0.34, 0.98), (0.12, 0.16, 1.12)], WING, th=0.035); tg(hl(0.32, 0.34, 0), hl(0.6, -1, 0) - hl(0, 0, 0), 0.24, 0.1, WING, 'hand.r', flat=0.3); tg(hl(-0.02, 0.68, 0), hl(-1, 0.1, 0) - hl(0, 0, 0), 0.32, 0.08, WING, 'hand.r', flat=0.5)
    def paint(b):
        sk = b.hide(rgb(70, 88, 90), rgb(154, 172, 168), rgb(222, 232, 222), 5.0) * b.occ; sk = mix(sk, rgb(104, 128, 132) * b.occ, ss(0.5, 0.75, b.noise(3.0, 3, 5)) * 0.5); sk = muscle(b, m, sk, rgb(54, 72, 76)); pl = b.metal(rgb(44, 16, 14), rgb(154, 70, 52)); cl = b.hide(rgb(30, 10, 14), rgb(92, 34, 36), rgb(146, 74, 64), 6.0) * b.occ
        return b.layer(sk, ((LEGS, lit(cl, b)), (HEAD, facepaint(b, m, mix(sk, rgb(90, 130, 150) * b.occ, 0.35), rgb(20, 26, 34), rgb(64, 60, 72))), (HAIR, b.fur(rgb(96, 86, 72), rgb(190, 178, 152), rgb(246, 238, 218))), (PLATE, pl), (LEATHER, b.hide(rgb(26, 16, 14), rgb(80, 54, 42), rgb(136, 100, 76)) * b.occ), (CLOTH, cl), (FUR, b.fur(rgb(60, 48, 44), rgb(140, 122, 108), rgb(214, 200, 180))), (METAL, b.metal(rgb(66, 58, 58), rgb(206, 190, 176))), (WING, b.metal(rgb(80, 88, 100), rgb(236, 240, 244))), (EYE, rgb(255, 150, 60) * one(b))))
    m.paint(FORM, paint, strength=0.7)


@form
def ymiron():
    m = warrior('Ymiron', leg=3.1, w=1.18, ak=1.2, lk=1.05, sh=0.4, toes=0, bend={'spine': 3, 'chest': 8, 'head': -10}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.22, at=(0, -0.08, 0.16), brow=0.85, jaw=1.2, eye=(0.026, 0.01, 0.012), nose=1.15); hp = m.hp
    # helm: a peaked bowl with a sunburst, cheek guards, a crest; the horns coiled out and round
    K.lathe(m.bits, hp(0, 0.02, 0.035), V((0, 0.05, 1)), [(0, 0.17), (0, 0.205), (0.1, 0.205), (0.18, 0.16), (0.25, 0.07), (0.28, 0.0)], PLATE, 'head', sides=14); tg(hp(0, -0.13, 0.13), (0, -0.25, 1), 0.3, 0.09, METAL, flat=0.4, rings=5); m.ball(hp(0, -0.17, 0.11), (0.06, 0.03, 0.06), METAL, 'head', g=1); [tg(hp(0.03 * k, -0.17, 0.12), (0.7 * k, -0.1, 1 - 0.2 * abs(k)), 0.13, 0.03, METAL, flat=0.5, rings=4) for k in (-2, -1, 1, 2)]
    for s in (1, -1):
        N.panel(m.bits, [hp(0.115 * s, -0.1, 0.06), hp(0.13 * s, -0.12, -0.05), hp(0.11 * s, -0.14, -0.17)], 0.05, 0.016, PLATE, 'head', taper=0.3)
        P = [hp(*p) for p in ((0.12 * s, 0.04, 0.16), (0.26 * s, 0.0, 0.3), (0.45 * s, -0.02, 0.3), (0.54 * s, -0.05, 0.12), (0.48 * s, -0.1, -0.08), (0.34 * s, -0.17, -0.12), (0.3 * s, -0.2, 0.0))]; pipe(m, [curve_(P, i / 21) for i in range(22)], lambda t: 0.105 * (1 - 0.86 * t ** 1.3) + 0.008 * (int(t * 21) % 2), BONE, 'head', sides=9); tg(hp(0.1 * s, 0.05, 0.2), (0.5 * s, 0.3, 1), 0.24, 0.07, PLATE, flat=0.4)
        tg(hp(0.03 * s, -0.17, -0.05), (0.8 * s, -0.3, -0.6), 0.2, 0.036, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=0.9); rope(m, hp(0.1 * s, -0.1, -0.12), (0.15 * s, -0.3, -1), 0.6, 0.036)
    rope(m, hp(0, -0.17, -0.12), (0, -0.4, -1), 0.8, 0.062, n=8); [tg(hp(0.04 * k, -0.16, -0.1), (0.12 * k, -0.4, -1), 0.28, 0.05, HAIR, part=m.hair) for k in (-1, 0, 1)]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for i in range(3):
            for k in range(4): a = -1.2 + 0.8 * k; tg(u + V((-0.04 * s + 0.09 * i * s, 0.17 * math.sin(a), 0.22 - 0.07 * i)), (0.8 * s, 0.7 * math.sin(a), 0.1), 0.25, 0.1, LEATHER, f'upperarm.{x}', flat=0.35, rings=4, profile=lambda t: 1 - t ** 3)
        N.tufts(m.bits, u + V((0.12 * s, 0, 0.02)), V((0.9 * s, 0, -0.4)), 0.17, 12, 0.17, 0.05, FUR, f'upperarm.{x}')
        m.cuff(f'lowerarm.{x}', -0.02, 1.0, 0.085, 0.05, PLATE, sides=7); c, d, r = m.on(f'lowerarm.{x}', 0.15); spikes(m, c + V((0, 0, r + 0.05)), ((-0.3 * s, 0.2, 1),), 0.2, 0.055, METAL, f'lowerarm.{x}'); spikes(m, c + d * 0.12 + V((0, -r - 0.05, 0)), ((-0.3 * s, -1, 0.1),), 0.18, 0.055, METAL, f'lowerarm.{x}'); spikes(m, c + d * 0.2 + V((0, 0, r + 0.04)), ((-0.2 * s, 0.2, 1),), 0.17, 0.05, METAL, f'lowerarm.{x}')
        h = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.5); m.ball(h + V((0, 0, 0.07)), (0.1, 0.1, 0.04), LEATHER, f'hand.{x}'); m.ball(h + V((0, 0, 0.11)), (0.03, 0.03, 0.02), GLOW, f'hand.{x}', g=1)
        m.cuff(f'lowerleg.{x}', -0.06, 0.98, 0.075, 0.045, FIN, sides=9); c, d, r = m.on(f'lowerleg.{x}', 0.0); m.ball(c + V((0, -r - 0.05, 0.05)), (0.12, 0.06, 0.13), FIN, f'lowerleg.{x}', g=0.8, seg=7, rings=5); m.ball(c + V((0, -r - 0.11, 0.05)), 0.03, GLOW, f'lowerleg.{x}', g=1); spikes(m, c + V((0, -r - 0.05, 0.06)), ((0.8 * s, -0.6, 0.6), (-0.8 * s, -0.6, 0.6)), 0.16, 0.045, METAL, f'lowerleg.{x}'); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.055, 0.04, 0.022, METAL, f'lowerleg.{x}', sides=9) for t in (0.62, 0.95)]
    boots(m, FIN, 0.25, 0.13, 0.11); m.belt(0.16, 0.16, LEATHER, th=0.055); f = m.front(0, HP.z + 0.14) or HP; [m.ball((m.at(a, HP.z + 0.16)[0] or HP) + V(m.at(a, 0)[1]) * 0.06, 0.035, METAL, 'hips', seg=7, rings=5) for a in (0.7, 1.2, 1.8, -0.7, -1.2, -1.8)]
    m.ball(f + V((0, -0.06, 0.0)), (0.15, 0.07, 0.13), METAL, 'hips', g=0.6); tg(f + V((0, -0.12, 0.05)), (0, -0.3, -1), 0.3, 0.075, METAL, 'hips', flat=0.7); [m.ball(f + V((0.06 * s, -0.115, 0.015)), (0.035, 0.02, 0.016), GLOW, 'hips', rot((0, 1, 0), 0.35 * s), 1) for s in (1, -1)]; [tg(f + V((0.1 * s, -0.06, 0.06)), (0.8 * s, -0.1, 0.9), 0.2, 0.05, BONE, 'hips', bend=V((0, 0, 1)), bendk=0.8) for s in (1, -1)]
    N.panel(m.bits, [f + V((0, -0.07, -0.08)), f + V((0, -0.13, -0.32)), f + V((0, -0.1, -0.62))], 0.15, 0.025, FIN, 'hips', taper=-0.1); tg(f + V((0, -0.1, -0.56)), (0, 0, -1), 0.17, 0.19, FIN, 'hips', flat=0.15, rings=4, profile=lambda t: 1 - t ** 2); m.ball(f + V((0, -0.15, -0.34)), (0.05, 0.02, 0.014), GLOW, 'hips', g=1); rag(m, 13, 0.36, 0.16, CLOTH, 0.08, only=lambda a: 0.4 < a < math.tau - 0.4)
    hl = m.staff(-0.4, 0.55, 0.03, LEATHER); m.ball(hl(0, -0.42, 0), 0.055, METAL, 'hand.r'); m.blade(hl, [(-0.16, 0.16, 0.2), (-0.08, 0.08, 0.28), (-0.1, 0.1, 0.6), (-0.13, 0.13, 1.1), (-0.1, 0.1, 1.4), (0, 0, 1.68)], WING, th=0.035); rune(m, [hl(0, 0.4, 0.04), hl(0.03, 0.6, 0.04), hl(-0.03, 0.8, 0.045), hl(0.03, 1.0, 0.045), hl(0, 1.25, 0.04)], 'hand.r', r=0.012)
    def paint(b):
        sk = b.hide(rgb(92, 48, 32), rgb(186, 124, 90), rgb(234, 184, 146), 5.0) * b.occ; sw = ss(0.06, 0.03, np.abs(np.mod(b.noise(2.4, 1, 5) * 5, 1) - 0.5)); arm = b.ax > abs(bh('upperarm.l').x) + 0.02; sk = np.where(arm, mix(sk, rgb(120, 40, 26) * b.occ, sw * 0.8), sk)
        vest = b.hide(rgb(24, 20, 18), rgb(70, 60, 52), rgb(120, 106, 90), 5.0) * b.occ; sc = 0.5 + 0.5 * np.sin(b.x * 50) * np.sin(b.z * 50); vest = mix(vest, rgb(30, 26, 24), ss(0.6, 0.9, sc) * 0.6); body = np.where((b.ax < abs(bh('upperarm.l').x) - 0.02) > 0, vest, sk); st = b.metal(rgb(46, 42, 42), rgb(170, 160, 152)); br = b.hide(rgb(24, 18, 14), rgb(78, 60, 46), rgb(136, 110, 84), 5.0) * b.occ
        return b.layer(body, ((LEGS, mix(sk, rgb(90, 44, 30) * b.occ, 0.4)), (HEAD, facepaint(b, m, sk, rgb(50, 24, 18), rgb(140, 70, 60))), (HAIR, b.fur(rgb(84, 20, 8), rgb(178, 62, 24), rgb(240, 128, 62))), (PLATE, b.metal(rgb(42, 34, 30), rgb(150, 128, 106))), (FIN, st), (BONE, b.horn(rgb(52, 42, 36), rgb(120, 102, 86), rgb(190, 172, 146), rings=60)), (LEATHER, br), (FUR, b.fur(rgb(24, 18, 16), rgb(66, 52, 44), rgb(120, 100, 84))), (METAL, b.metal(rgb(96, 74, 48), rgb(226, 194, 138))), (CLOTH, b.hide(rgb(52, 14, 8), rgb(132, 46, 26), rgb(188, 92, 60)) * b.occ), (WING, b.metal(rgb(80, 86, 96), rgb(230, 234, 238))), (GLOW, mix(rgb(255, 130, 20), rgb(255, 220, 90), b.g) * one(b)), (EYE, rgb(255, 190, 80) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.7)


@form
def loken():
    m = Man(KK, OUT, 'Loken', leg=2.75, sh=0.44, arm=1.35, w=1.3, ak=1.2, lk=1.0, hk=1.35, fk=1.35, bend={'spine': 0, 'chest': 4, 'head': -4}, wide=1.4, waist=0.92, fingers=4, toes=4); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.42, at=(0, -0.05, 0.17), brow=0.9, jaw=1.2, eye=(0.026, 0.01, 0.012), nose=1.15); hp = m.hp; K.ellipsoid(m.hair, hp(0, 0.05, 0.08), (0.2, 0.2, 0.17), HAIR, 'head', seg=14, rings=9, g=0.6)
    for k in range(17): a = -2.2 + 4.4 * k / 16; tg(hp(0.12 * math.sin(a), 0.03 + 0.12 * math.cos(a), 0.13), (0.45 * math.sin(a), 0.3 * math.cos(a), -0.6), 0.5 - 0.05 * (k % 2), 0.075, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=0.7, flat=0.6, rings=7, profile=LOCK)
    ring(m.bits, hp(0, 0.01, 0.085), V((0, -0.08, 1)), 0.195, 0.06, 0.016, WING, 'head', sides=20); m.ball(hp(0, -0.155, 0.09), (0.035, 0.015, 0.03), CLAW, 'head', g=1)
    for k in range(7): u = (k - 3) / 3; tg(hp(0.09 * u, -0.13 + 0.05 * u * u, -0.09 + 0.05 * abs(u)), (0.2 * u, -0.45, -1), 0.34 - 0.12 * abs(u), 0.075, HAIR, part=m.hair, bend=V((-0.4 * u, 0.3, -1)), bendk=0.8, rings=6, flat=0.8, profile=LOCK)
    [tg(hp(0.02 * s, -0.17, -0.05), (0.8 * s, -0.3, -0.7), 0.17, 0.04, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.0) for s in (1, -1)]
    for s, x in SIDES:
        [m.shell(s, x, (ox, 0, oz), (0.27 * q, 0.29 * q, 0.1 * q), PLATE, 0.25 + 0.28 * i, 0.5, bone='chest') for i, (ox, oz, q) in enumerate(((0.0, 0.08, 1.0), (0.14, 0.02, 1.0), (0.25, -0.06, 0.85)))]
        m.cuff(f'lowerarm.{x}', 0.25, 1.0, 0.05, 0.08, PLATE, sides=8); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + o, 0.07, 0.035, LEATHER, f'lowerarm.{x}', sides=10) for t, o in ((0.25, 0.05), (1.0, 0.08))]
        c, d, r = m.on(f'lowerleg.{x}', 0.03); m.cuff(f'lowerleg.{x}', -0.1, 0.2, 0.06, 0.05, PLATE, sides=8); slab(m, [(c.x - 0.15, c.z - 0.13), (c.x + 0.15, c.z - 0.13), (c.x + 0.17, c.z + 0.1), (c.x + 0.09, c.z + 0.16), (c.x - 0.09, c.z + 0.16), (c.x - 0.17, c.z + 0.1)], c.y - r - 0.12, c.y - r + 0.02, PLATE, f'lowerleg.{x}', 0.85)
        rune(m, [c + V((a, -r - 0.125, b_)) for a, b_ in ((-0.08, 0.05), (-0.03, 0.0), (-0.05, -0.06), (0.05, -0.06), (0.03, 0.0), (0.08, 0.05))], f'lowerleg.{x}', FIN, 0.016)
        L_ = [m.on(f'lowerleg.{x}', t) for t in np.linspace(0.25, 1.0, 13)]        # sandal straps, crossed
        for q in (1, -1): pipe(m, [c_ + V((math.sin(q * (0.6 + 4.4 * i / 12)), -math.cos(q * (0.6 + 4.4 * i / 12)), 0)) * (r_ + 0.012) for i, (c_, d_, r_) in enumerate(L_)], lambda t: 0.024, CLAW, f'lowerleg.{x}', sides=5)
        f = bh(f'foot.{x}'); blocks(m, f'toes.{x}', [((f.x, f.y - 0.12, 0.022), (0.17, 0.33, 0.03), (0, 0, 0))], CLAW); ring(m.bits, V((f.x, f.y - 0.17, 0.1)), V((0, 1, 0.1)), 0.13, 0.08, 0.03, CLAW, f'toes.{x}', sides=11)
    # the tunic to mid thigh, a broad belt, and the stole: two long strips over the shoulders and down, before and behind
    m.skirt(HP.z + 0.16, HP.z - 0.34, 0.43, 0.5, CLOTH, wave=0.05, folds=9, legs=0.95, rows=5); m.belt(0.17, 0.12, LEATHER, th=0.05); f = m.front(0, HP.z + 0.17) or HP; m.ball(f + V((0, -0.05, 0)), (0.06, 0.03, 0.05), METAL, 'hips', g=0.9)
    for s, x in SIDES:
        for y in (-1, 1):
            q = K.hit(m.btree, V((0.2 * s, y * 4, CH.z + 0.12)), V((0, -y, 0)))[0] or CH; w = K.hit(m.btree, V((0.2 * s, y * 4, HP.z + 0.15)), V((0, -y, 0)))[0] or HP; top = K.hit(m.btree, V((0.2 * s, 0.0, 5)), V((0, 0, -1)))[0] or CH; o = 0.06 * y
            N.panel(m.bits, [top + V((0, 0, 0.09)), V((0.2 * s, q.y + o * 0.9, CH.z + 0.2)), V((0.21 * s, q.y + o * 1.5, CH.z)), V((0.22 * s, w.y + o * 2.0, HP.z + 0.2)), V((0.24 * s, w.y + o * 3.0, HP.z - 0.15)), V((0.26 * s, w.y + o * 3.6, HP.z - 0.5))], 0.125, 0.018, WING, ['chest', 'chest', 'chest', 'spine', 'hips', 'hips'], taper=-0.12)
    def paint(b):
        sk = b.hide(rgb(138, 74, 24), rgb(230, 164, 84), rgb(255, 220, 150), 5.0) * b.occ; wh = b.hide(rgb(142, 134, 112), rgb(226, 220, 198), rgb(255, 252, 238), 5.0) * b.occ; st = mix(rgb(74, 62, 48), rgb(204, 184, 146), 0.2 + 0.4 * b.noise(4.0, 3, 5) + 0.4 * b.g) * b.occ; bl = b.hide(rgb(20, 52, 66), rgb(56, 118, 138), rgb(118, 180, 192), 6.0) * b.occ
        body = np.where((b.ax < 0.5) * (b.z < CH.z + 0.12), wh, sk); body = np.where((b.ax < 0.12) * (b.z > CH.z + 0.0) * (b.front > 0), sk, body); e = np.abs(b.ax - 0.2 - 0.05 * np.clip((CH.z - b.z) / (CH.z - HP.z + 0.5), 0, 1)); sto = np.where((e > 0.085)[...], mix(bl, wh, ss(0.6, 0.9, 0.5 + 0.5 * np.sin(b.z * 60)) * 0.35), wh)
        return b.layer(body, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(90, 44, 16), rgb(170, 90, 50))), (HAIR, b.fur(rgb(140, 72, 16), rgb(232, 158, 56), rgb(255, 226, 130))), (PLATE, st), (FIN, bl), (WING, np.where((b.z > m.HC.z)[...], wh, sto)), (CLOTH, mix(wh, bl, bands(b.z, (HP.z - 0.27,), 0.03))), (LEATHER, b.hide(rgb(40, 18, 14), rgb(104, 56, 40), rgb(160, 104, 76)) * b.occ), (CLAW, b.hide(rgb(58, 30, 14), rgb(128, 76, 40), rgb(182, 126, 78)) * b.occ), (METAL, b.metal(rgb(120, 40, 20), rgb(240, 140, 80))), (EYE, rgb(255, 244, 190) * one(b))))
    m.paint(FORM, paint, strength=0.6)


def wingbones(up=1.0):
    def bones(eb):
        for s, x in SIDES: c = eb['chest'].head.copy(); a = eb.new(f'wing.{x}'); a.head = c + V((0.12 * s, 0.24, 0.18)); a.tail = c + V((0.42 * s, 0.46, up)); a.parent = eb['chest']
    return bones


@form
def malganis():
    m = Man(KK, OUT, 'Malganis', leg=2.75, sh=0.34, arm=1.4, w=1.02, ak=0.9, lk=0.9, hk=1.15, fk=0.85, bend={'spine': 2, 'chest': 6, 'head': -8}, wide=1.45, waist=0.82, fingers=4, toes=0, digi=0.8, bones=wingbones(1.15)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.2, at=(0, -0.06, 0.17), brow=0.8, jaw=1.0, eye=(0.028, 0.011, 0.012), nose=1.0); hp = m.hp; [tg(hp(0.12 * s, 0.0, 0.0), (1 * s, 0.35, 0.45), 0.24, 0.05, HEAD, flat=0.4) for s in (1, -1)]; [tg(hp(0.04 * k, -0.13, -0.14), (0.1 * k, -0.2, -1), 0.17, 0.035, HAIR, part=m.hair) for k in (-1, 0, 1)]; crop(m, 9, 0.45, 0.06, 1.5, e=0.08, drop=0.8)
    for s, x in SIDES:
        P = [hp(*p) for p in ((0.08 * s, -0.04, 0.15), (0.2 * s, -0.1, 0.24), (0.24 * s, -0.12, 0.4), (0.15 * s, -0.08, 0.6))]; pipe(m, [curve_(P, i / 12) for i in range(13)], lambda t: 0.062 * (1 - 0.9 * t), BONE, 'head'); wings(m, s, x, [(0.95, 0.1, -0.02), (1.35, 0.14, -0.75), (1.2, 0.16, -1.6), (0.65, 0.18, -2.3), (0.15, 0.2, -2.2)], (0.05, 0.08, -0.7), arm=PLATE, r=0.09, claw=METAL)
        a = bt(f'wing.{x}'); m.ball(a, (0.12, 0.1, 0.12), METAL, f'wing.{x}', g=0.7, seg=7, rings=5); [tg(a + V((0, 0, 0.03)), (q * s, -0.1, r_), 0.34, 0.075, METAL, f'wing.{x}', flat=0.5) for q, r_ in ((-0.5, 0.9), (0.8, 0.6))]
        u = bh(f'upperarm.{x}'); [m.shell(s, x, (ox, 0, oz), (0.23 * q, 0.25 * q, 0.1 * q), PLATE, 0.2 + 0.28 * i, 0.5) for i, (ox, oz, q) in enumerate(((0.03, 0.09, 1.0), (0.13, 0.04, 1.0), (0.21, -0.04, 0.85)))]; [tg(u + V((0.08 * s, 0.12 * k, 0.2)), (0.55 * s, 0.35 * k, 1), 0.36 - 0.08 * abs(k), 0.07, METAL, f'upperarm.{x}', flat=0.4, bend=V((-0.3 * s, 0, 1)), bendk=0.7) for k in (-1, 0, 1)]
        m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.035, 0.05, PLATE); c, d, r = m.on(f'lowerarm.{x}', 0.05); m.ball(c + V((0, 0.02, r + 0.03)), (0.06, 0.06, 0.05), GLOW, f'lowerarm.{x}', g=1); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.045, 0.03, 0.02, METAL, f'lowerarm.{x}') for t in (0.15, 0.95)]
        m.cuff(f'upperleg.{x}', 0.3, 0.9, 0.035, 0.03, PLATE); m.cuff(f'lowerleg.{x}', 0.0, 0.82, 0.05, 0.05, PLATE); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.055, 0.035, 0.022, METAL, f'lowerleg.{x}') for t in (0.1, 0.8)]; c, d, r = m.on(f'lowerleg.{x}', 0.0); tg(c + V((0, -r - 0.03, -0.04)), (0.15 * s, -0.35, 1), 0.28, 0.1, METAL, f'lowerleg.{x}', flat=0.4)
        f = bh(f'foot.{x}'); K.lathe(m.bits, V((f.x, f.y - 0.1, 0.0)), V((0, 0.16, 1)), [(0, 0.02), (0, 0.22), (0.14, 0.18), (0.3, 0.12), (0.3, 0.02)], CLAW, f'foot.{x}', sides=13)
    f = m.front(0, CH.z - 0.02); [tg(f + V((0.02 * s, -0.01, -0.1)), (0.8 * s, 0.1, 0.8), 0.36, 0.05, METAL, 'chest', flat=0.4, bend=V((0.4 * s, 0.7, 0.4)), bendk=0.7) for s in (1, -1)]; [tg(f + V((0.02 * s, 0.01, -0.12)), (0.7 * s, 0.1, -0.8), 0.26, 0.04, METAL, 'chest', flat=0.4, bend=V((0.4 * s, 0.7, 0)), bendk=0.7) for s in (1, -1)]
    m.belt(0.08, 0.13, PLATE, th=0.05); fb = m.front(0, HP.z + 0.08) or HP; m.ball(fb + V((0, -0.05, 0)), (0.09, 0.04, 0.08), METAL, 'hips', g=0.8); m.ball(fb + V((0, -0.09, 0)), (0.035, 0.02, 0.05), GLOW, 'hips', g=1); N.panel(m.bits, [fb + V((0, -0.05, -0.04)), fb + V((0, -0.1, -0.3)), fb + V((0, -0.08, -0.62))], 0.13, 0.016, CLOTH, 'hips', taper=0.1)
    for s in (1, -1):
        for k in range(2): loc, q = m.at(s * (0.8 + 0.8 * k), HP.z + 0.05, m.wtree); loc and tg(loc, (q.x * 0.45, q.y * 0.45, -1), 0.36, 0.15, PLATE, f'upperleg.{"l" if s > 0 else "r"}', flat=0.25, rings=5, profile=lambda t: 1 - t ** 3)
    flap(m, idle=4, run=9, hit=12, chop=16, fall=40); m.claws(0.17, 0.032, n=4, spread=0.06)
    def paint(b):
        sk = b.hide(rgb(44, 36, 74), rgb(124, 108, 164), rgb(196, 184, 224), 5.0) * b.occ; pl = b.metal(rgb(10, 8, 18), rgb(66, 56, 88)); body = np.where(b.ax < abs(bh('upperarm.l').x) + 0.02, pl, sk); web = mix(rgb(20, 12, 36), rgb(82, 56, 122), ss(0.0, 0.9, b.g)) * (0.75 + 0.35 * b.noise(5.0)) * b.occ
        return b.layer(body, ((LEGS, pl), (HEAD, facepaint(b, m, sk, rgb(24, 12, 40), rgb(70, 34, 80))), (HAIR, b.fur(rgb(12, 8, 18), rgb(40, 32, 56), rgb(90, 78, 116))), (PLATE, pl), (METAL, b.metal(rgb(66, 58, 98), rgb(196, 188, 230))), (WING, web), (BONE, b.horn(rgb(16, 12, 22), rgb(58, 48, 66), rgb(130, 116, 140), rings=50)), (CLOTH, b.hide(rgb(26, 8, 48), rgb(74, 34, 118), rgb(122, 74, 172)) * b.occ), (CLAW, b.horn(rgb(20, 16, 26), rgb(62, 52, 70), rgb(120, 108, 128))), (GLOW, mix(rgb(200, 40, 220), rgb(255, 150, 255), b.g) * one(b)), (EYE, rgb(130, 255, 150) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.7)


def plateman(m, x, s, spike=METAL):
    m.cuff(f'lowerarm.{x}', -0.04, 1.0, 0.07, 0.06, PLATE, sides=8); m.cuff(f'lowerleg.{x}', -0.05, 1.0, 0.07, 0.05, PLATE, sides=8); m.cuff(f'upperleg.{x}', 0.3, 0.9, 0.04, 0.035, LEATHER); c, d, r = m.on(f'lowerleg.{x}', 0.0); m.ball(c + V((0, -r - 0.04, 0.04)), (0.12, 0.07, 0.13), PLATE, f'lowerleg.{x}', g=0.8, seg=8, rings=6)
    for t, bone in ((0.1, 'lowerarm'), (0.95, 'lowerarm'), (0.18, 'lowerleg'), (0.9, 'lowerleg')): c, d, r = m.on(f'{bone}.{x}', t); ring(m.bits, c, d, r + 0.062, 0.035, 0.025, METAL, f'{bone}.{x}', sides=8)


@form
def trialknight():
    m = Man(KK, OUT, 'Trialknight', leg=2.6, sh=0.36, arm=1.22, w=1.08, ak=0.95, lk=0.95, hk=1.15, fk=1.05, bend={'chest': 6, 'head': -6}, wide=1.3, waist=0.85, fingers=4, toes=0); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.18, at=(0, -0.05, 0.16), brow=0.9, jaw=1.1, eye=(0.028, 0.011, 0.012)); hp = m.hp
    # the helm: a dark dome, a fanged half-mask left open over a dead jaw, tall horns bent up
    K.lathe(m.bits, hp(0, 0.02, 0.02), V((0, 0.04, 1)), [(0, 0.17), (0, 0.205), (0.12, 0.195), (0.2, 0.13), (0.27, 0.0)], PLATE, 'head', sides=12); slab(m, sym([(0, hp(0, 0, 0.055).z), (0.13, hp(0, 0, 0.09).z), (0.15, hp(0, 0, 0.2).z), (0.05, hp(0, 0, 0.3).z), (0, hp(0, 0, 0.32).z)]), hp(0, -0.2, 0).y, hp(0, -0.05, 0).y, PLATE, 'head', 0.82, 0.8)
    for s in (1, -1):
        N.panel(m.bits, [hp(0.12 * s, -0.11, 0.05), hp(0.13 * s, -0.15, -0.06), hp(0.07 * s, -0.17, -0.19)], 0.05, 0.022, METAL, 'head', taper=0.3); P = [hp(*p) for p in ((0.1 * s, 0.0, 0.17), (0.26 * s, -0.02, 0.23), (0.29 * s, -0.03, 0.35), (0.2 * s, -0.03, 0.46), (0.22 * s, -0.04, 0.58))]; pipe(m, [curve_(P, i / 13) for i in range(14)], lambda t: 0.075 * (1 - 0.88 * t ** 1.2), BONE, 'head', sides=7)
    [tg(hp(0.022 * k, -0.18, -0.035), (0, -0.1, -1), 0.06, 0.017, BONE, rings=3) for k in (-2, -1, 0, 1, 2)]
    for s, x in SIDES:
        plateman(m, x, s); u = bh(f'upperarm.{x}'); [m.shell(s, x, (ox, 0, oz), (0.27 * q, 0.29 * q, 0.13 * q), PLATE, 0.2 + 0.3 * i, 0.5, bone='chest') for i, (ox, oz, q) in enumerate(((0.02, 0.1, 1.0), (0.15, 0.02, 1.05), (0.26, -0.08, 0.9)))]
        m.ball(u + V((-0.03 * s, -0.24, 0.33)), (0.09, 0.09, 0.07), GLOW, 'chest', g=1); ring(m.bits, u + V((-0.03 * s, -0.27, 0.34)), V((0, -1, 0.4)), 0.095, 0.05, 0.03, PLATE, 'chest', sides=9); [tg(u + V((dx * s, dy, 0.2)), (0.9 * s, dy, 0.55), L, 0.08, METAL, 'chest', bend=V((-0.4 * s, 0, 1)), bendk=1.2, flat=0.6) for dx, dy, L in ((0.18, -0.12, 0.44), (0.24, 0.08, 0.4), (0.1, 0.2, 0.34))]
        c, d, r = m.on(f'lowerarm.{x}', 0.3); skull(m, c + V((0, -r - 0.04, 0.02)), 0.075, f'lowerarm.{x}', PLATE); c, d, r = m.on(f'lowerleg.{x}', 0.0); [m.ball(c + V((0.04 * q, -r - 0.1, 0.07)), (0.022, 0.014, 0.014), GLOW, f'lowerleg.{x}', g=1) for q in (1, -1)]
    boots(m, PLATE, 0.24, 0.12, 0.1); [pipe(m, [V((0.0, 0, 0)) + (m.front(x_, z_) or CH) + V((0, -0.015, 0)) for x_, z_ in ((0.02 * s, CH.z - 0.25), (0.12 * s, CH.z - 0.14), (0.2 * s, CH.z + 0.02), (0.1 * s, CH.z + 0.1))], lambda t: 0.018, METAL, 'chest', sides=5) for s in (1, -1)]
    m.belt(0.1, 0.14, PLATE, th=0.055); f = m.front(0, HP.z + 0.1) or HP; skull(m, f + V((0, -0.06, 0.02)), 0.12, 'hips', BONE, horn=1.4)
    for a, L in ((0, 0.6), (0.75, 0.44), (-0.75, 0.44), (1.6, 0.4), (-1.6, 0.4), (2.5, 0.5), (-2.5, 0.5)): loc, q = m.at(a, HP.z + 0.04, m.wtree); loc and tg(loc + q * 0.02, (q.x * 0.35, q.y * 0.35 if a else -0.12, -1), L, 0.17, PLATE if a else LEATHER, 'hips', flat=0.22, rings=5, profile=lambda t: 1 - t ** 3)
    hl = m.staff(-0.42, 0.2, 0.03, LEATHER); m.ball(hl(0, -0.45, 0), 0.06, METAL, 'hand.r', seg=6, rings=4); [tg(hl(0.0, 0.2, 0), hl(q, 0.35, 0) - hl(0, 0, 0), 0.24, 0.06, METAL, 'hand.r', flat=0.6) for q in (1, -1)]
    m.blade(hl, [(-0.1, 0.1, 0.22), (-0.14, 0.11, 0.42), (-0.1, 0.1, 0.5), (-0.16, 0.12, 0.72), (-0.1, 0.11, 0.8), (-0.16, 0.13, 1.05), (-0.09, 0.12, 1.14), (-0.13, 0.12, 1.38), (0, 0.02, 1.75)], WING, th=0.04); rune(m, [hl(0, 0.3, 0.045), hl(0.02, 0.7, 0.048), hl(-0.02, 1.1, 0.045), hl(0, 1.4, 0.035)], 'hand.r', r=0.014)
    def paint(b):
        pl = b.metal(rgb(14, 12, 14), rgb(92, 82, 80)); sk = b.hide(rgb(50, 62, 80), rgb(112, 130, 156), rgb(176, 190, 210)) * b.occ
        return b.layer(pl, ((LEGS, pl), (HEAD, facepaint(b, m, sk, rgb(20, 20, 34), rgb(60, 50, 70))), (PLATE, mix(pl, rgb(120, 44, 28) * b.occ, ss(0.6, 0.8, b.noise(3.0, 2, 8)) * 0.3)), (LEATHER, b.hide(rgb(16, 12, 12), rgb(52, 42, 40), rgb(94, 80, 74)) * b.occ), (METAL, b.metal(rgb(62, 48, 42), rgb(190, 168, 148))), (BONE, b.horn(rgb(64, 52, 46), rgb(166, 148, 128), rgb(236, 224, 200))), (WING, b.metal(rgb(18, 16, 20), rgb(112, 106, 114))), (GLOW, mix(rgb(200, 10, 4), rgb(255, 60, 24), b.g) * one(b)), (EYE, rgb(255, 90, 40) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.8)


@form
def tyrannus():
    m = Man(KK, OUT, 'Tyrannus', leg=2.7, sh=0.4, arm=1.3, w=1.14, ak=1.0, lk=1.0, hk=1.2, fk=1.2, bend={'spine': 3, 'chest': 10, 'head': -12}, wide=1.5, waist=0.88, fingers=4, toes=4); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.2, at=(0, -0.06, 0.16), brow=0.8, eye=(0.032, 0.012, 0.013)); hp = m.hp; Z = lambda q: hp(0, 0, q).z
    # a crowned helm: brow plate rising to a spire with its stone, two horns closing up round it; a barred visor running down like a beard
    K.lathe(m.bits, hp(0, 0.02, 0.03), V((0, 0.04, 1)), [(0, 0.17), (0, 0.205), (0.12, 0.195), (0.22, 0.12), (0.28, 0.0)], METAL, 'head', sides=12); slab(m, sym([(0, Z(0.07)), (0.17, Z(0.09)), (0.19, Z(0.2)), (0.1, Z(0.27)), (0.045, Z(0.5)), (0, Z(0.66))]), hp(0, -0.19, 0).y, hp(0, -0.07, 0).y, METAL, 'head', 0.86, 0.8); tg(hp(0, -0.2, 0.26), (0, 0.06, 1), 0.3, 0.06, GLOW, sides=4, flat=0.6, profile=lambda t: 1 - abs(2 * t - 0.8) ** 1.5 * 0.9)
    for s in (1, -1):
        P = [hp(*p) for p in ((0.11 * s, -0.05, 0.17), (0.25 * s, -0.08, 0.24), (0.27 * s, -0.1, 0.4), (0.17 * s, -0.1, 0.56))]; pipe(m, [curve_(P, i / 12) for i in range(13)], lambda t: 0.08 * (1 - 0.88 * t), METAL, 'head', sides=7); N.panel(m.bits, [hp(0.12 * s, -0.12, 0.05), hp(0.12 * s, -0.16, -0.08), hp(0.09 * s, -0.2, -0.25)], 0.05, 0.02, PLATE, 'head', taper=0.2)
    [N.panel(m.bits, [hp(0.032 * k, -0.175, 0.0), hp(0.032 * k, -0.2, -0.12), hp(0.026 * k, -0.22, -0.32 + 0.03 * abs(k))], 0.013, 0.012, METAL, 'head') for k in (-2, -1, 0, 1, 2)]
    [tg(hp(0.17 * math.sin(a), 0.05 + 0.16 * math.cos(a), 0.0), (0.7 * math.sin(a), 0.6 * math.cos(a), 0.5), 0.3, 0.055, FIN, bend=V((0, 0, 1)), bendk=0.9, rings=6) for a in np.linspace(-1.9, 1.9, 9)]
    for s, x in SIDES:
        plateman(m, x, s); u = bh(f'upperarm.{x}'); [m.shell(s, x, (ox, 0, oz), (0.29 * q, 0.31 * q, 0.12 * q), PLATE, 0.2 + 0.3 * i, 0.5, bone='chest') for i, (ox, oz, q) in enumerate(((0.02, 0.1, 1.0), (0.15, 0.03, 1.1), (0.28, -0.06, 1.0)))]; tg(u + V((0.08 * s, 0, 0.25)), (0.2 * s, 0, 1), 0.42, 0.13, PLATE, 'chest', sides=5); [tg(u + V((0.3 * s, 0.14 * k, 0.08)), (1 * s, 0.3 * k, 0.25), 0.3, 0.085, PLATE, 'chest', sides=5) for k in (-1, 1)]; [m.ball(u + V((dx * s, -0.27, dz)), 0.035, WING, 'chest', g=1, seg=6, rings=4) for dx, dz in ((0.02, 0.12), (0.16, 0.06))]
        c, d, r = m.on(f'lowerarm.{x}', 0.05); m.ball(c + V((0, 0, 0.0)), (r + 0.09, r + 0.1, r + 0.09), METAL, f'lowerarm.{x}', g=0.5, seg=9, rings=6); m.ball(c + V((0, -r - 0.1, 0.03)), 0.035, WING, f'lowerarm.{x}', g=1); c, d, r = m.on(f'lowerleg.{x}', 0.0); [m.ball(c + V((0.05 * q, -r - 0.1, 0.05)), (0.026, 0.014, 0.016), WING, f'lowerleg.{x}', g=1) for q in (1, -1)]; furtop(m, f'lowerleg.{x}', 0.6, 0.2, 0.06, 10)
    m.belt(0.1, 0.15, METAL, th=0.055); f = m.front(0, HP.z + 0.1) or HP; skull(m, f + V((0, -0.05, 0.02)), 0.11, 'hips', METAL, eye=WING); rag(m, 9, 0.34, 0.17, LEATHER, 0.06)
    hl = m.staff(-0.5, 0.6, 0.045, FIN); ax = hl(0, 1, 0) - hl(0, 0, 0); ring(m.bits, hl(0, -0.42, 0), ax, 0.045, 0.24, 0.035, BONE, 'hand.r', sides=6)
    m.blade(hl, [(-0.06, 0.06, 0.45), (-0.2, 0.2, 0.62), (-0.12, 0.12, 0.72), (-0.28, 0.28, 0.95), (-0.17, 0.17, 1.02), (-0.24, 0.24, 1.25), (-0.12, 0.12, 1.36), (0, 0, 1.62)], BONE, th=0.09); m.ball(hl(0, 0.98, 0), 0.115, GLOW, 'hand.r', g=1, seg=10, rings=7); [tg(hl(0.2 * q, y, 0), hl(q, 0.55, 0) - hl(0, 0, 0), 0.24, 0.07, BONE, 'hand.r', flat=0.5) for q in (1, -1) for y in (0.62, 0.95, 1.2)]
    def paint(b):
        pl = b.metal(rgb(12, 18, 16), rgb(70, 86, 66)); vi = b.metal(rgb(28, 22, 38), rgb(116, 102, 128)); pl = mix(pl, vi, ss(0.45, 0.65, b.noise(2.6, 2, 8)) * 0.6)
        return b.layer(pl, ((LEGS, mix(pl, rgb(38, 60, 32) * b.occ, 0.4)), (HEAD, rgb(14, 30, 60) * one(b)), (PLATE, pl), (LEATHER, b.hide(rgb(14, 16, 18), rgb(44, 48, 46), rgb(82, 86, 80)) * b.occ), (METAL, b.metal(rgb(44, 44, 54), rgb(158, 156, 170))), (FUR, b.fur(rgb(24, 26, 36), rgb(78, 80, 98), rgb(150, 152, 170))), (FIN, mix(rgb(30, 60, 160), rgb(110, 190, 255), b.g) * one(b)), (BONE, mix(rgb(62, 46, 122), rgb(184, 166, 236), 0.2 + 0.8 * b.g) * b.occ), (WING, rgb(220, 70, 255) * one(b)), (GLOW, mix(rgb(40, 170, 255), rgb(170, 246, 255), b.g) * one(b)), (EYE, rgb(130, 235, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW, WING], strength=0.7)


@form
def marwyn():
    m = Man(KK, OUT, 'Marwyn', leg=2.7, sh=0.34, arm=1.3, w=1.08, ak=0.98, lk=0.95, hk=1.1, fk=1.1, bend={'chest': 6, 'head': -6}, wide=1.5, waist=0.82, fingers=4, toes=0); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.16, at=(0, -0.05, 0.16), brow=0.8, eye=(0.03, 0.011, 0.012)); hp = m.hp; Z = lambda q: hp(0, 0, q).z
    K.lathe(m.bits, hp(0, 0.02, 0.03), V((0, 0.04, 1)), [(0, 0.165), (0, 0.2), (0.12, 0.19), (0.2, 0.13), (0.25, 0.0)], PLATE, 'head', sides=12); slab(m, sym([(0, Z(0.05)), (0.15, Z(0.09)), (0.17, Z(0.17)), (0.05, Z(0.25)), (0, Z(0.36))]), hp(0, -0.19, 0).y, hp(0, -0.05, 0).y, PLATE, 'head', 0.84, 0.8); tg(hp(0, -0.17, 0.27), (0, -0.1, 1), 0.2, 0.05, WING, sides=4)
    for s in (1, -1): N.panel(m.bits, [hp(0.12 * s, -0.11, 0.06), hp(0.125 * s, -0.14, -0.06), hp(0.08 * s, -0.16, -0.2)], 0.045, 0.02, PLATE, 'head', taper=0.3); tg(hp(0.14 * s, 0.02, 0.12), (0.5 * s, 0.3, 1), 0.3, 0.07, PLATE, flat=0.4, bend=V((0, 0, 1)), bendk=0.6)
    for k in range(5): u = (k - 2) / 2; tg(hp(0.06 * u, -0.15, -0.1), (0.15 * u, -0.35, -1), 0.4 - 0.14 * abs(u), 0.055, HAIR, part=m.hair, flat=0.7)
    for s, x in SIDES:
        plateman(m, x, s); u = bh(f'upperarm.{x}'); [m.shell(s, x, (ox, 0, oz), (0.24 * q, 0.26 * q, 0.12 * q), PLATE, 0.2 + 0.3 * i, 0.5) for i, (ox, oz, q) in enumerate(((0.02, 0.09, 1.0), (0.13, 0.02, 1.0), (0.22, -0.07, 0.9)))]; spikes(m, u + V((0.1 * s, 0, 0.18)), ((0.7 * s, -0.5, 1), (0.8 * s, 0.4, 0.9), (1 * s, 0, 0.3)), 0.26, 0.065, METAL, f'upperarm.{x}'); [m.ball(p, 0.03, WING, b_, g=1, seg=6, rings=4) for p, b_ in ((m.on(f'lowerarm.{x}', 0.2)[0] + V((0, -m.on(f'lowerarm.{x}', 0.2)[2] - 0.07, 0.03)), f'lowerarm.{x}'), (m.on(f'lowerleg.{x}', 0.0)[0] + V((0.04, -m.on(f'lowerleg.{x}', 0.0)[2] - 0.1, 0.05)), f'lowerleg.{x}'), (m.on(f'lowerleg.{x}', 0.0)[0] + V((-0.04, -m.on(f'lowerleg.{x}', 0.0)[2] - 0.1, 0.05)), f'lowerleg.{x}'))]
        hl = m.staff(-0.2, 0.16, 0.028, LEATHER, side=x); m.blade(hl, [(-0.1, 0.1, 0.16), (-0.07, 0.08, 0.24), (-0.1, 0.11, 0.5), (-0.06, 0.11, 0.54), (-0.12, 0.14, 0.8), (-0.14, 0.17, 1.02), (-0.02, 0.2, 1.14), (0.17, 0.2, 1.28)], FIN, side=x, th=0.035); m.ball(hl(0, 0.3, 0), 0.055, GLOW, f'hand.{x}', g=1); [tg(hl(0, 0.17, 0), hl(q, 0.4, 0) - hl(0, 0, 0), 0.2, 0.05, METAL, f'hand.{x}', flat=0.6) for q in (1, -1)]
    boots(m, PLATE, 0.24, 0.12, 0.1); m.belt(0.1, 0.13, METAL, th=0.05); f = m.front(0, HP.z + 0.1) or HP; skull(m, f + V((0, -0.05, 0)), 0.1, 'hips', PLATE, eye=WING); rag(m, 11, 0.42, 0.16, CLOTH, 0.05); [tg(f + V((0.09 * k, -0.03, -0.05)), (0.03 * k, -0.1, -1), 0.66, 0.12, CLOTH, 'hips', flat=0.25, rings=5, profile=lambda t: 1 - 0.6 * t ** 3) for k in (-1, 0, 1)]
    def paint(b):
        q = b.noise(3.0, 3, 5); pl = mix(rgb(14, 34, 66), rgb(76, 138, 168), 0.25 * q + 0.7 * ss(-0.3, 0.9, b.up + 0.6 * b.front)) * b.occ; pl = mix(pl, rgb(150, 214, 224), ss(0.85, 1.0, b.g) * 0.35)
        return b.layer(mix(pl, rgb(40, 100, 110) * b.occ, 0.5), ((LEGS, pl), (HEAD, facepaint(b, m, b.hide(rgb(20, 60, 90), rgb(76, 140, 170), rgb(150, 206, 220)) * b.occ, rgb(8, 24, 44), rgb(30, 70, 90))), (HAIR, b.fur(rgb(20, 60, 70), rgb(80, 146, 146), rgb(170, 220, 210))), (PLATE, pl), (LEATHER, pl * 0.7), (METAL, mix(rgb(40, 84, 104), rgb(158, 214, 220), b.g) * b.occ), (CLOTH, b.hide(rgb(10, 24, 48), rgb(32, 72, 104), rgb(76, 130, 156)) * b.occ), (FIN, mix(rgb(44, 96, 150), rgb(176, 226, 250), ss(0.3, 1, b.g)) * b.occ), (WING, rgb(255, 216, 50) * one(b)), (GLOW, rgb(90, 200, 255) * one(b)), (EYE, rgb(255, 240, 110) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW, WING], strength=0.7)


@form
def galdarah():
    m = Man(KK, OUT, 'Galdarah', leg=2.75, sh=0.36, arm=1.5, w=1.0, ak=0.9, lk=0.9, hk=1.35, fk=1.4, bend={'spine': 8, 'chest': 22, 'head': -26}, wide=1.4, waist=0.82, fingers=3, toes=2, hump=0.5); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.03, 0.06, 0.13, 0.88, 1.15, 1.0); hb(0, -0.09, -0.04, 0.095, 1.0, 1.0, 1.15); hb(0, -0.12, 0.055, 0.045, 1.8, 0.8, 0.6); hb(0, -0.19, -0.0, 0.03, 0.8, 1.5, 1.2); hb(0, -0.25, -0.025, 0.026, 0.9, 1.3, 0.9); hb(0, -0.14, -0.13, 0.05, 1.2, 1.0, 0.9)
        for s in (1, -1): hb(0.055 * s, -0.15, 0.022, 0.028, 1.25, 0.9, 0.7, neg=True); hb(0.085 * s, -0.08, -0.03, 0.04)
    m.head((0, -0.18, 0.1), sculpt, 1.35, ratio=0.17); hp = m.hp; m.eyes(0.054, 0.022, (0.024, 0.011, 0.012), -0.25)
    for s in (1, -1): tg(hp(0.06 * s, -0.17, -0.1), (0.75 * s, -0.6, -0.15), 0.32, 0.036, BONE, bend=V((-0.1 * s, -0.2, 1)), bendk=1.6, rings=8); tg(hp(0.11 * s, 0.0, 0.04), (1 * s, 0.4, 0.6), 0.5, 0.075, HEAD, flat=0.35, rings=6, profile=lambda t: 0.7 + 1.0 * t - 1.65 * t ** 2.2)
    # the headdress: a beast's skull on his crown, its jaw pushed forward, a great maroon mane streaming up and back from it
    P = skull(m, hp(0, 0.04, 0.27), 0.18, 'head', BONE, d=(0, -1, -0.15)); slab(m, sym([(0, hp(0, 0, 0.18).z), (0.05, hp(0, 0, 0.18).z), (0.08, hp(0, 0, 0.25).z), (0, hp(0, 0, 0.29).z)]), hp(0, -0.27, 0).y, hp(0, -0.08, 0).y, BONE, 'head', 0.7, 0.7)
    for i in range(4):
        for k in range(7): a = -1.35 + 2.7 * k / 6; tg(hp(0.12 * math.sin(a), 0.05 + 0.1 * i, 0.36 - 0.1 * i + 0.06 * math.cos(a)), (0.7 * math.sin(a), 0.75 + 0.1 * i, 0.9 * math.cos(a) - 0.25 * i), 0.66, 0.1, HAIR, part=m.hair, bend=V((0, 0.5, -0.8)), bendk=0.9, flat=0.6, rings=5, profile=LOCK)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.09), (0.25, 0.28, 0.13), PLATE, 0.3, 0.5); ring(m.bits, u + V((0.1 * s, 0, 0.06)), V((0.8 * s, 0, 0.7)), 0.235, 0.07, 0.035, METAL, f'upperarm.{x}', sides=9)
        c = u + V((0.2 * s, -0.07, 0.03)); m.ball(c, (0.15, 0.17, 0.13), BONE, f'upperarm.{x}', g=0.6); m.ball(c + V((0.05 * s, -0.16, -0.06)), (0.09, 0.13, 0.085), BONE, f'upperarm.{x}', g=0.5); tg(c + V((0.06 * s, -0.25, -0.02)), (0.15 * s, -0.6, 1), 0.3, 0.06, BONE, f'upperarm.{x}', bend=V((0, 0.5, 1)), bendk=0.6); [m.ball(c + V((0.05 * s + 0.09 * q, -0.13, 0.03)), (0.038, 0.03, 0.032), GLOW, f'upperarm.{x}', g=1) for q in (1, -1)]
        if s < 0: tg(u + V((-0.05, 0.05, 0.2)), (-0.1, 0.1, 1), 0.3, 0.025, LEATHER, f'upperarm.{x}', profile=lambda t: 1); skull(m, u + V((-0.08, 0.07, 0.54)), 0.09, f'upperarm.{x}', BONE, eye=MOUTH); tg(u + V((-0.09, 0.08, 0.6)), (-0.1, 0.1, 1), 0.2, 0.03, METAL, f'upperarm.{x}')
        m.cuff(f'lowerarm.{x}', 0.05, 1.0, 0.05, 0.07, PLATE, sides=11); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.055, 0.05, 0.03, METAL, f'lowerarm.{x}', sides=11) for t in (0.08, 0.95)]
        m.cuff(f'upperleg.{x}', 0.15, 0.9, 0.04, 0.05, PLATE, sides=11); m.cuff(f'lowerleg.{x}', -0.05, 0.92, 0.07, 0.05, PLATE, sides=11); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.065, 0.06, 0.03, METAL, f'lowerleg.{x}', sides=11) for t in (0.0, 0.9)]
    m.toeclaws(0.1, 0.05, 2); m.belt(0.12, 0.14, LEATHER, th=0.05); f = m.front(0, HP.z + 0.1) or HP; N.panel(m.bits, [f + V((0, -0.06, 0)), f + V((0, -0.12, -0.3)), f + V((0, -0.09, -0.62))], 0.15, 0.02, PLATE, 'hips', taper=0.1); rag(m, 10, 0.32, 0.16, PLATE, 0.06, only=lambda a: 0.5 < a < math.tau - 0.5); m.claws(0.08, 0.03, n=3)
    def paint(b):
        sk = b.hide(rgb(12, 36, 96), rgb(44, 112, 200), rgb(124, 184, 240), 5.0) * b.occ; rb = 0.5 + 0.5 * np.sin(np.where(b.ax > abs(bh('upperarm.l').x) - 0.02, b.z, b.x) * 105 + 2.5 * b.noise(2.0, 1, 4)); pl = mix(rgb(84, 50, 40), rgb(176, 150, 132), 0.1 + 0.5 * ss(0.15, 0.6, rb) + 0.4 * b.noise(3.0, 2, 6)) * b.occ; pl = mix(pl, rgb(150, 44, 26) * b.occ, ss(0.6, 0.8, b.noise(2.2, 2, 9)) * 0.5); body = np.where((b.ax < abs(bh('upperarm.l').x) - 0.02), pl, sk); body = np.where((b.z > CH.z + 0.14) * (b.ax < 0.14), sk, body); toe = np.where(b.z < 0.2, mix(sk, rgb(170, 34, 24) * b.occ, ss(0.1, 0.17, b.z)), pl)
        return b.layer(body, ((LEGS, toe), (HEAD, sk), (HAIR, b.fur(rgb(44, 8, 22), rgb(116, 30, 52), rgb(178, 80, 96))), (PLATE, pl), (METAL, b.hide(rgb(84, 18, 8), rgb(188, 58, 24), rgb(236, 116, 60), 7.0) * b.occ), (BONE, b.horn(rgb(120, 96, 76), rgb(214, 196, 168), rgb(250, 242, 220))), (LEATHER, b.hide(rgb(30, 18, 14), rgb(88, 58, 42), rgb(140, 102, 76)) * b.occ), (CLAW, b.horn(rgb(20, 24, 60), rgb(50, 60, 130), rgb(110, 124, 190))), (MOUTH, rgb(20, 12, 14) * one(b)), (GLOW, mix(rgb(255, 170, 30), rgb(255, 240, 130), b.g) * one(b)), (EYE, rgb(255, 80, 50) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.7)


@form
def devourer():
    m = Man(KK, OUT, 'Devourer', leg=1.6, sh=0.3, arm=1.0, w=0.6, ak=0.5, lk=0.5, hk=0.5, fk=0.5, toes=0); CH = V((0, 0, 1.55)); tg = m.tg; hm, ho = K.family('faces', 0.03); m.bone = 'chest'
    # three faces round one core, each a brow, sockets, a nose, cheeks, an open mouth and a chin
    faces = [rot((0, 0, 1), a) for a in (0.0, 2.05, -2.05)]; F_ = lambda q, x, y, z: CH + q @ V((x, y, z))
    K.blob(hm, CH + V((0, 0.06, 0.1)), 0.62, 0.95, 0.95, 1.25)
    for q in faces:
        hb = lambda x, y, z, r, sx=1, sy=1, sz=1, neg=False: K.blob(hm, F_(q, x, y, z), r, sx, sy, sz, rot=q, neg=neg)
        hb(0, -0.42, 0.35, 0.36, 1.05, 0.85, 1.0); hb(0, -0.45, -0.25, 0.32, 1.0, 0.85, 1.25); hb(0, -0.52, -0.62, 0.17, 1.2, 0.9, 0.9); hb(0, -0.68, 0.2, 0.12, 2.1, 0.7, 0.6); hb(0, -0.78, 0.02, 0.085, 0.8, 0.9, 2.0); hb(0, -0.83, -0.12, 0.085, 1.2, 0.9, 0.75)
        for s in (1, -1): hb(0.19 * s, -0.75, 0.1, 0.11, 1.35, 0.8, 0.65, neg=True); hb(0.26 * s, -0.56, -0.08, 0.13); hb(0.15 * s, -0.68, -0.32, 0.075, 0.8, 0.8, 1.6)
        hb(0, -0.8, -0.38, 0.15, 1.25, 1.1, 0.8, neg=True); hb(0, -0.72, -0.26, 0.055, 2.4, 0.8, 0.7); hb(0, -0.7, -0.52, 0.06, 2.0, 0.8, 0.7)
    hd = K.to_mesh(ho, 'faces', voxel=0.028, ratio=0.13, smooth_it=3)
    for a in hd.data.attributes['pid'].data: a.value = HEAD
    K.rigid(hd, 'chest'); tr = K.surface([hd])
    for i, q in enumerate(faces):
        for s in (1, -1): o = F_(q, 0.19 * s, -3, 0.095); loc = K.hit(tr, o, q @ V((0, 1, 0)))[0]; loc and m.ball(loc, (0.105, 0.035, 0.036), EYE, 'chest', q @ rot((0, 1, 0), -0.55 * s), 1)
        o = K.hit(tr, F_(q, 0, -3, -0.38), q @ V((0, 1, 0)))[0]; o and m.ball(o + q @ V((0, -0.005, 0)), (0.17, 0.035, 0.09), MOUTH, 'chest', q, 0)
        for k in range(5): p = K.hit(tr, F_(q, 0.06 * (k - 2), -3, -0.28), q @ V((0, 1, 0)))[0]; p and tg(p, q @ V((0, -0.1, -1)), 0.075, 0.05, BONE, 'chest', rings=3, flat=0.6, profile=lambda t: 1 - t ** 4)
        for k in range(7): u = (k - 3) / 3; p = K.hit(tr, F_(q, 0.3 * u, -3, 0.62 - 0.1 * u * u), q @ V((0, 1, 0)))[0]; p and tg(p, q @ V((0.1 * u, 0.0, -1)), 0.17, 0.075, FIN, 'chest', flat=0.5, rings=4)
    # the stone petals: a hood over the crown, wedges out from between the faces, long ones hanging below
    R_ = random_(4)
    def petal(a, z0, L, w, th, el, r0=0.62): d = V((math.sin(a) * math.cos(el), -math.cos(a) * math.cos(el), math.sin(el))); p = CH + V((math.sin(a) * r0, -math.cos(a) * r0 + 0.05, z0)); t = V((math.cos(a), math.sin(a), 0)); n = d.cross(t).normalized(); vs = [p + d * (L * f) + t * (w * x) + n * (th * y) for f, x, y in ((0, -0.7, -1), (0, 0.7, -1), (0, 0.7, 1), (0, -0.7, 1), (0.55, -1, -1), (0.55, 1, -1), (0.55, 0.85, 1), (0.55, -0.85, 1), (1, 0, -0.1), (1, 0.05, 0.2))]; m.bits.add(vs, [(3, 2, 1, 0), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 8), (5, 6, 9, 8), (6, 7, 9), (7, 4, 8, 9)], PLATE, [0.2] * 4 + [0.7] * 4 + [1.0] * 2, 'chest')
    for a in (1.02, -1.02, math.pi):
        for da in (-0.32, 0.32):
            for z0, L, el in ((0.5, 0.62, 0.55), (0.1, 0.55, 0.15), (-0.32, 0.6, -0.4)): petal(a + da, z0, L * (0.9 + 0.2 * R_.random()), 0.2, 0.085, el)
    for k in range(6): petal(math.tau * k / 6, 0.7, 0.62, 0.26, 0.08, 1.0, 0.38)
    petal(0, 0.95, 0.7, 0.24, 0.12, 1.45, 0.08)
    for k in range(6): petal(math.tau * (k + 0.5) / 6, -0.45, 0.72, 0.16, 0.07, -1.15, 0.5)
    m.ball(CH + V((0, 0.05, -0.05)), (0.66, 0.62, 0.6), GLOW, 'chest', g=0.4, seg=14, rings=10); [tg(CH + V((0.45 * math.sin(a), -0.45 * math.cos(a), -0.35)), (0.7 * math.sin(a), -0.7 * math.cos(a), -1), 0.62, 0.14, GLOW, 'chest', bend=V((0, 0, -1)), bendk=0.6, sides=6) for a in np.arange(7) * math.tau / 7 + 0.4]
    def paint(b):
        n = b.noise(3.0, 3, 5); sk = b.hide(rgb(84, 40, 32), rgb(196, 150, 116), rgb(246, 216, 176), 3.0) * b.occ; mk = ss(0.04, 0.02, np.abs(np.mod(b.noise(1.8, 1, 9) * 4, 1) - 0.5)); sk = mix(sk, rgb(130, 38, 28) * b.occ, mk * 0.6); sk = mix(sk, rgb(150, 50, 36) * b.occ, ss(CH.z + 0.45, CH.z + 0.7, b.z) * 0.6)
        st = mix(rgb(70, 22, 18), rgb(206, 128, 104), 0.2 * n + 0.8 * b.g) * (0.5 + 0.5 * b.occ)
        return b.layer(sk, ((HEAD, sk), (PLATE, st), (FIN, b.hide(rgb(70, 20, 14), rgb(150, 56, 36), rgb(206, 108, 74)) * b.occ), (BONE, b.horn(rgb(120, 90, 80), rgb(196, 176, 160), rgb(236, 226, 214))), (MOUTH, rgb(40, 8, 8) * one(b)), (GLOW, mix(rgb(255, 50, 30), rgb(200, 12, 16), b.g) * one(b)), (EYE, rgb(226, 255, 60) * one(b))))
    N.finish(FORM, [hd, m.bits.build()], paint, glow=[EYE, GLOW], strength=0.7)


if __name__ == '__main__': FORMS[FORM]()
