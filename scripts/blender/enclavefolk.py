# The Scarlet Crusade of Plaguelands: The Scarlet Enclave (Steve, 2026-12-26), each from his WoW picture, all on the players' own figures
# (Hero, herokit.py) with the town guards' kit (garrison.py):
#
#   fleetdefender    Scarlet Fleet Defender: a red winged helm shut but for the eyes, bare arms, the flame tabard, mail to the knee,
#                    orange-red bracers and greaves studded with steel, a sword
#   scarletinfantry  Scarlet Infantryman: bareheaded, a pointed brown beard, dull red shoulders, the same tabard and greaves, sword and shield
#   scarletmarksman  Scarlet Marksman: a red cap, red hair to the jaw, dark leathers under the tabard, black-red gloves, a long rifle
#   scarletmedic     Scarlet Medic: a woman in a red hood and mask of none, the tabard long, red breeches, stockings banded red and white, a gilt staff
#   scarletminer     Scarlet Miner: bare to the waist, ginger beard, orange breeches, blue boots with a yellow cuff, a yellow sack on his back, a pick
#   scarletpeasant   Scarlet Peasant: bare to the waist, black hair and goatee, blue-black breeches burst at the knee, an axe
#   valroth          High Inquisitor Valroth: a tall red mitre, black-red shoulders with horns of gold, a red coat open on a white skirt,
#                    a sword with a blade at either end
#
#   HEROES=<models branch>/mobs python scripts/blender/enclavefolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garrison import *
from garrison import FORMS as _G, start, tabard, pads, limbs, tassets, clasp, coat, colours, links, edge, rifle, robe, bell, straps, feather
from oldfolk import flame, crop, brows, ears, longhair, laces, gown_, front_panel, sleeves
_G.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
SACK, BLADE2 = 64, 65
import garrison as _g; _g.SACK, _g.BLADE2, _g.GEM = SACK, BLADE2, GEM
RED = ((92, 10, 8), (232, 74, 46)); ORANGE = ((104, 26, 8), (236, 104, 44)); GOLD_ = ((140, 88, 20), (252, 206, 104)); GREYMAIL = ((34, 38, 44), (84, 90, 98), (138, 146, 152))
BROWN = dict(hair=(rgb(44, 24, 12), rgb(150, 96, 56))); INK = dict(hair=(rgb(10, 10, 14), rgb(72, 72, 86))); GINGER = dict(hair=(rgb(84, 28, 8), rgb(206, 96, 40))); REDHAIR = dict(hair=(rgb(60, 10, 12), rgb(160, 44, 44)))

def beard(m, L=0.17, n=3):      # to a point under the chin, a moustache over it (`keep=(HAIR,)`, or it goes the way of the kit's own hair)
    hp = m.hp; tg = lambda *a, **k: m.tg(*a, part=m.hair, **k); [tg(hp(0.026 * j, -0.125 + 0.009 * abs(j), -0.115), (0.1 * j, -0.3, -1), L - 0.02 * abs(j), 0.06, HAIR, rings=5) for j in range(-n, n + 1)]; [tg(hp(0.112 * s, -0.06, -0.02), (-0.2 * s, -0.35, -1), 0.14, 0.038, HAIR, rings=6) for s in (1, -1)]
    [tg(hp(0.008 * s, -0.172, -0.062), (0.9 * s, 0.1, -0.5), 0.1, 0.03, HAIR, rings=5) for s in (1, -1)]
def crest(m, k=0.25): f = m.front(0, m.CH.z - 0.02) or m.CH; flame(m, V((0, f.y - 0.045, m.CH.z - 0.15)), k, TUNIC, 'chest')
def studded(m, pid, leg=True):      # long bracers and greaves, a boss of steel on each, a rolled edge at either end
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.02, 1.0, 0.045, 0.045, pid, th=0.03); rings(m, f'lowerarm.{x}', (0.08, 0.92), 0.05, 0.05, 0.026, LEATHER, 13)
        for t in (0.35, 0.65): c, d, r = m.on(f'lowerarm.{x}', t); [m.ball(c + V((0, math.sin(a) * (r + 0.05), math.cos(a) * (r + 0.05))), 0.02, METAL, f'lowerarm.{x}', g=1, seg=7, rings=4) for a in (-0.9, 0, 0.9)]
        if leg: m.cuff(f'lowerleg.{x}', -0.1, 0.95, 0.045, 0.035, pid, th=0.03); rings(m, f'lowerleg.{x}', (0.02, 0.9), 0.05, 0.05, 0.026, LEATHER, 13); k = bh(f'lowerleg.{x}'); m.ball(k + V((0, -0.115, 0.02)), (0.08, 0.05, 0.09), pid, f'lowerleg.{x}', g=0.8); m.ball(k + V((0, -0.16, 0.03)), (0.03, 0.02, 0.03), METAL, f'lowerleg.{x}', g=1); m.ball(k + V((0, -0.13, -0.16)), (0.028, 0.02, 0.028), METAL, f'lowerleg.{x}', g=1)
def winghelm(m, k=1.0, wing=0.44):      # shut from the crown to the throat, a dark slot for the eyes and one down the mouth, two tall wings
    hp = m.hp; ax = V((0, 0.0, 1)); lathe(m, hp(0, 0.01, -0.15), ax, [(0, 0.15 * k), (0.02, 0.172 * k), (0.12, 0.186 * k), (0.24, 0.186 * k), (0.34, 0.165 * k), (0.42, 0.115 * k), (0.47, 0.0)], PLATE, 'head', 20)
    P = lambda x, z, o=0.0: hp(x, -math.sqrt(max(0.0, (0.186 * k) ** 2 - x * x)) - 0.004 - o, z)
    for pts, pid, o in ((((-0.115, 0.035), (0.115, 0.035), (0.105, -0.015), (-0.105, -0.015)), MOUTH, 0.004), (((-0.017, 0.0), (0.017, 0.0), (0.013, -0.14), (-0.013, -0.14)), MOUTH, 0.004)):
        n = 7; vs = [P(pts[0][0] + (pts[1][0] - pts[0][0]) * i / n, pts[0][1], o) for i in range(n + 1)] + [P(pts[3][0] + (pts[2][0] - pts[3][0]) * i / n, pts[3][1], o) for i in range(n + 1)]; m.bits.add(vs, [(i, n + 1 + i, n + 2 + i, i + 1) for i in range(n)], pid, 0.2, 'head')
    [m.ball(P(0.052 * s, 0.01, 0.004), (0.026, 0.008, 0.013), BONE, 'head', g=1, seg=8, rings=5) for s in (1, -1)]      # (the whites of his eyes in the slot)
    tube(m, [P(0, 0.045, 0.012), hp(0, -0.15 * k, 0.21), hp(0, -0.06, 0.31), hp(0, 0.1, 0.27)], 0.016, TRIM, 'head', n=12, sides=6); [tube(m, [P(0.12 * s, 0.05, 0.004), P(0.0, 0.058, 0.01)], 0.013, TRIM, 'head', n=8, sides=5) for s in (1, -1)]
    for s in (1, -1): [m.tg(hp((0.165 - 0.004 * i) * s, -0.03 + 0.05 * i, 0.08), ((0.32 + 0.1 * i) * s, 0.12 + 0.3 * i, 1), wing * (1 - 0.2 * i), 0.1 - 0.012 * i, PLATE, 'head', flat=0.32, rings=7, bend=V((-0.2 * s, 0.4, 0.3)), bendk=0.4, profile=lambda t: 0.8 + 0.5 * t - 1.3 * t ** 3) for i in range(3)]; m.ball(hp(0.176 * s, 0.0, 0.07), (0.02, 0.05, 0.05), TRIM, 'head', g=0.9)
def cloth(b, m, w=0.115): wh = C3(b, ((150, 140, 128), (230, 224, 212), (255, 252, 246)), 3.0); gd = MT(b, *GOLD_); return np.where((b.z > m.HP.z)[...], mix(wh, gd, ss(0.015, 0.005, np.abs(b.ax - 0.165)) * (b.y < 0)), edge(b, m, wh, gd, w))
def bib(b, m, body, w=0.17):
    HD, CH = m.HD, m.CH; up = ss(CH.z - 0.02, HD.z - 0.02, b.z); neck = 0.02 + 0.1 * ss(CH.z + 0.06, HD.z, b.z) * (b.y < 0); inn = np.where(b.y < 0, neck, 0.0); on = (b.ax < w + 0.03 * up) & (b.z > m.HP.z) & (b.z < HD.z + 0.02) & ~((b.ax < inn) & (b.z > CH.z + 0.1))
    wh = C3(b, ((150, 140, 128), (230, 224, 212), (255, 252, 246)), 3.0); rim = np.maximum(ss(w - 0.022, w - 0.012, b.ax - 0.03 * up), ss(inn + 0.024, inn + 0.014, b.ax) * (b.z > CH.z + 0.08) * (b.y < 0)); return np.where(on, mix(wh, MT(b, *GOLD_), rim), body)
_colours = colours
def colours(b, m, body, legs, hair=((44, 24, 12), (124, 78, 46), (176, 124, 82)), **q): return _colours(b, m, body, legs, HAIR=HR3(b, hair), **q)
FL = lambda b: C3(b, ((110, 8, 8), (206, 30, 22), (250, 96, 60)))


@form
def fleetdefender():
    m, tg, HP, SP, CH, HD, hp = start('Fleetdefender', 'human', dye=BROWN, bare=True, tuck=0.8); winghelm(m); tabard(m, CLOTH, 0.56, 0.25); crest(m); clasp(m, PLATE, 0.03, 0.13); studded(m, FIN); shoes(m, FIN, 1.05); tassets(m, CORD, 0.24, (-1.35, -0.8, 0.8, 1.35)); sword(m, 0.86, 0.064, 0.13)
    def paint(b): sk = flesh(b); ml = links(b, GREYMAIL, (176, 184, 190)); return colours(b, m, bib(b, m, coat(b, m, sk, sk, ml, MT(b, *RED))), ml, CLOTH=cloth(b, m), TUNIC=FL(b), PLATE=C3(b, ((96, 8, 16), (190, 30, 44), (240, 92, 92)), 3.0), FIN=MT(b, *ORANGE), CORD=((92, 30, 8), (176, 72, 28), (228, 130, 74)), LEATHER=((90, 16, 10), (168, 44, 28), (224, 98, 72)))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def scarletinfantry():
    m, tg, HP, SP, CH, HD, hp = start('Scarletinfantry', 'human', dye=BROWN, keep=(HAIR,)); visage(m, 1.12, brow=0.8, jaw=1.2, eye=(0.018, 0.008, 0.011)); brows(m); ears(m); beard(m, 0.2); tabard(m, CLOTH, 0.6, 0.25); crest(m); clasp(m, PLATE, 0.03, 0.13); studded(m, FIN); shoes(m, FIN, 1.05); tassets(m, CORD, 0.24, (-1.35, -0.8, 0.8, 1.35))
    for s, x in SIDES:      # broad dull shoulders in three lames, rivets along them
        for i, (ox, oz, q) in enumerate(((0.02, 0.07, 1.0), (0.12, 0.0, 0.95), (0.2, -0.08, 0.85))): m.shell(s, x, (ox, 0, oz), (0.21 * q, 0.25 * q, 0.13 * q), PLATE, 0.3 + 0.2 * i, 0.6, bone='chest' if i == 0 else None) if i == 0 else m.shell(s, x, (ox, 0, oz), (0.21 * q, 0.25 * q, 0.12 * q), PLATE, 0.35 + 0.2 * i, 0.6)
        u = bh(f'upperarm.{x}'); [m.ball(u + V((0.15 * s, y, 0.17 - abs(y) * 0.45)), 0.02, METAL, 'chest', g=1, seg=8, rings=5) for y in (-0.13, 0, 0.13)]
    sword(m, 0.9, 0.066, 0.14); shield(m, [(-0.27, 0.34), (0.0, 0.38), (0.27, 0.34), (0.29, 0.0), (0.24, -0.36), (0.0, -0.44), (-0.24, -0.36), (-0.29, 0.0)], SHIELD, METAL)
    def paint(b): ml = links(b, GREYMAIL, (176, 184, 190)); sh = C3(b, ((138, 130, 126), (222, 216, 208), (255, 252, 246)), 3.0); return colours(b, m, bib(b, m, coat(b, m, ml, ml, ml, MT(b, *RED))), ml, CLOTH=cloth(b, m), TUNIC=FL(b), PLATE=C3(b, ((92, 34, 40), (166, 82, 86), (220, 144, 140)), 3.0), FIN=MT(b, *ORANGE), CORD=((92, 30, 8), (176, 72, 28), (228, 130, 74)), LEATHER=((90, 16, 10), (168, 44, 28), (224, 98, 72)), SHIELD=mix(sh, FL(b), ss(0.5, 0.62, b.g) * (1 - ss(0.72, 0.8, b.g))))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def scarletmarksman():
    m, tg, HP, SP, CH, HD, hp = start('Scarletmarksman', 'human', dye=REDHAIR, keep=(HAIR,)); visage(m, 1.12, brow=0.8, jaw=1.2, eye=(0.018, 0.008, 0.011)); [tg(hp(0.135 * s, -0.04 + 0.05 * j, 0.0), (0.05 * s, -0.1, -1), 0.22, 0.05, HAIR, part=m.hair, flat=0.55, rings=7) for s in (1, -1) for j in (0, 1, 2)]; brows(m); beard(m, 0.15); lathe(m, hp(0, 0.01, 0.075), V((0, 0.08, 1)), [(0, 0.178), (0.0, 0.196), (0.06, 0.2), (0.07, 0.18), (0.15, 0.176), (0.2, 0.12), (0.21, 0.0)], PLATE, 'head', 20); m.ball(hp(0, 0.01, 0.29), 0.024, BONE, 'head', g=0.9)
    tabard(m, CLOTH, 0.62, 0.25); crest(m); clasp(m, PLATE, 0.03, 0.12, TRIM); [m.shell(s, x, (0.05, 0, 0.0), (0.18, 0.2, 0.13), LEATHER, 0.4) for s, x in SIDES]; tassets(m, PLATE, 0.3, (-1.35, -0.8, 0.8, 1.35), 0.2)
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.1, 1.05, 0.04, 0.06, FIN, th=0.03); rings(m, f'lowerarm.{x}', (0.12, 0.5), 0.055, 0.045, 0.022, PLATE, 13)
    boots(m, FIN, FIN, 0.85, 0.03); [laces(m, f'lowerleg.{x}', (0.35, 0.55, 0.75), 0.045, PLATE) for x in 'lr']; rifle(m); m.ball(hp(0, 0, 0) + V((0.24, 0.12, -0.62)), (0.09, 0.07, 0.12), LEATHER, 'hips', g=0.6)
    RH = ((60, 10, 12), (138, 34, 36), (190, 76, 70))
    def paint(b): dk = C3(b, ((26, 20, 26), (62, 52, 60), (112, 100, 108)), 3.0); rd = C3(b, ((70, 8, 14), (150, 28, 38), (206, 78, 80)), 3.0); return colours(b, m, bib(b, m, coat(b, m, dk, dk, rd, C3(b, ((40, 4, 8), (104, 12, 22), (170, 50, 56))))), dk, RH, CLOTH=cloth(b, m), TUNIC=FL(b), PLATE=rd, FIN=C3(b, ((30, 6, 10), (82, 16, 24), (146, 54, 58)), 3.0), LEATHER=((30, 24, 28), (74, 62, 68), (126, 112, 116)))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def scarletmedic():
    m, tg, HP, SP, CH, HD, hp = start('Scarletmedic', 'human', 'mage', dye=REDHAIR); visage(m, 1.04, female=True, brow=0.4, jaw=0.85, eye=(0.022, 0.009, 0.012)); lathe(m, hp(0, 0.045, -0.2), (0, 0.02, 1), [(0, 0.17), (0.1, 0.16), (0.24, 0.166), (0.36, 0.14), (0.43, 0.07), (0.45, 0.0)], FIN, 'head', 18); tube(m, [hp(0.0, -0.115, -0.165), hp(0.1, -0.1, -0.13), hp(0.142, -0.075, 0.0), hp(0.105, -0.095, 0.13), hp(0.0, -0.115, 0.175), hp(-0.105, -0.095, 0.13), hp(-0.142, -0.075, 0.0), hp(-0.1, -0.1, -0.13), hp(0.0, -0.115, -0.165)], 0.024, FIN, 'head', n=30, sides=7); [tg(hp(0.13 * s, -0.1, -0.02), (0.05 * s, -0.12, -1), 0.24, 0.05, HAIR, part=m.hair, flat=0.55, rings=7) for s in (1, -1)]; m.ball(HD + V((0, 0.05, -0.08)), (0.22, 0.2, 0.09), FIN, 'chest', g=0.4)
    tunic(m, CLOTH, -0.24, 0.006, 0.36); p = m.front(0, HP.z + 0.06) or HP; [N.panel(m.bits, [p + V((0.0, -0.04 - 0.12 * t, 0.03 - 0.62 * t)) for t in np.linspace(0, 1, 7)], 0.24, 0.022, CLOTH, 'hips', taper=-0.2)]; q = m.at(math.pi, HP.z + 0.06)[0] or HP; [N.panel(m.bits, [q + V((0.13 * j * (1 + 0.4 * t), 0.04 + 0.16 * t, 0.03 - 0.6 * t)) for t in np.linspace(0, 1, 7)], 0.22, 0.022, CLOTH, 'hips', taper=-0.1) for j in (-1, 1)]; crest(m, 0.2); clasp(m, CORD, 0.03, 0.08, TRIM)
    for s, x in SIDES:
        m.cuff(f'upperarm.{x}', 0.05, 1.0, 0.02, 0.03, FIN, th=0.025); m.cuff(f'lowerarm.{x}', 0.0, 0.62, 0.025, 0.05, PLATE, th=0.025); m.cuff(f'lowerarm.{x}', 0.6, 0.95, 0.04, 0.075, LEATHER, th=0.025); rings(m, f'lowerarm.{x}', (0.93,), 0.075, 0.03, 0.02, TRIM, 13)
        m.cuff(f'lowerleg.{x}', 0.0, 1.0, 0.028, 0.03, SACK, th=0.03); rings(m, f'lowerleg.{x}', (0.02,), 0.035, 0.06, 0.03, PLATE, 13)
    shoes(m, PLATE, 0.95); hl = m.staff(-0.9, 0.74, 0.026, WOOD); d = hl(0, 1, 0) - hl(0, 0, 0); [ring(m.bits, hl(0, t, 0), d, 0.03, 0.05, 0.014, TRIM, 'hand.r', sides=10) for t in np.linspace(-0.8, 0.7, 9)]; m.ball(hl(0, 0.82, 0), (0.07, 0.07, 0.07), TRIM, 'hand.r', g=1); [tg(hl(0, 0.82, 0), hl(q, 0.4, r) - hl(0, 0, 0), 0.17, 0.045, TRIM, 'hand.r', rings=5) for q, r in ((1, 0), (-1, 0), (0, 1), (0, -1))]; tg(hl(0, 0.84, 0), d, 0.2, 0.05, TRIM, 'hand.r')
    def paint(b): rd = C3(b, ((110, 14, 14), (206, 48, 44), (250, 116, 96)), 3.0); wh = C3(b, ((150, 140, 128), (232, 226, 214), (255, 252, 246)), 3.0); band = np.where(np.sin(b.z * 44) > 0.1, wh, C3(b, ((90, 10, 30), (160, 30, 56), (216, 84, 100)))); return colours(b, m, bib(b, m, coat(b, m, rd, wh, rd)), rd, CLOTH=cloth(b, m, 0.1), TUNIC=FL(b), FIN=rd, PLATE=C3(b, ((90, 10, 30), (164, 32, 60), (220, 88, 104)), 3.0), SACK=band, WOOD=((150, 130, 100), (236, 224, 196), (255, 252, 240)), CORD=((104, 26, 8), (206, 84, 44), (246, 150, 104)), LEATHER=((26, 22, 40), (66, 56, 88), (120, 108, 140)))
    m.paint(FORM, paint, glow=[], strength=0)


def labourer(name, dye, minor):
    m, tg, HP, SP, CH, HD, hp = start(name, 'human', dye=dye, bare=True, keep=(HAIR,)); visage(m, 1.14, brow=0.85, jaw=1.2, eye=(0.02, 0.009, 0.012)); brows(m); ears(m); m.belt(0.0, 0.12, LEATHER, th=0.045); f = m.front(0, HP.z + 0.07) or HP; m.ball(f + V((0, -0.05, 0)), (0.06, 0.025, 0.05), TRIM, 'hips', g=1)
    for s, x in SIDES: c, d, r = m.on(f'lowerleg.{x}', 0.05); m.ball(c, (r + 0.05, r + 0.055, 0.15), FIN, f'lowerleg.{x}', g=0.4)
    return m, tg, HP, SP, CH, HD, hp


@form
def scarletminer():
    m, tg, HP, SP, CH, HD, hp = labourer('Scarletminer', GINGER, True); beard(m, 0.16); m.belt(0.1, 0.1, CORD, th=0.04); boots(m, STRAP, TRIM, 0.72, 0.05); [m.cuff(f'lowerarm.{x}', 0.55, 0.98, 0.03, 0.05, STRAP, th=0.03) or rings(m, f'lowerarm.{x}', (0.56,), 0.045, 0.045, 0.022, TRIM, 13) for s, x in SIDES]
    # the sack on his shoulders, roped across his breast, its neck tied off behind
    c = CH + V((0.05, 0.44, 0.12)); m.ball(c, (0.36, 0.28, 0.36), SACK, 'chest', g=0.6, seg=18, rings=12); m.ball(c + V((0.16, 0.04, 0.24)), (0.17, 0.16, 0.16), SACK, 'chest', g=0.7); m.ball(c + V((-0.2, 0.02, -0.1)), (0.19, 0.19, 0.22), SACK, 'chest', g=0.5); lathe(m, c + V((0.2, 0.04, 0.34)), V((0.4, 0.1, 1)), [(0, 0.06), (0.05, 0.05), (0.13, 0.12), (0.13, 0.04)], SACK, 'chest', 11); ring(m.bits, c + V((0.22, 0.045, 0.39)), V((0.4, 0.1, 1)), 0.055, 0.04, 0.02, CORD, 'chest', sides=11)
    cord(m, [HD + V((0.12, 0.2, 0.0)), HD + V((0.2, 0.0, -0.05)), (m.front(0.08, CH.z + 0.03) or CH) + V((0, -0.02, 0)), (m.front(-0.14, SP.z + 0.1) or SP) + V((0, -0.02, 0)), SP + V((-0.26, 0.12, 0.05))], 0.034, CORD, 'chest', n=18, sides=6, flat=0.6)
    hl = m.staff(-0.3, 0.62, 0.032, WOOD); o = hl(0, 0, 0); y = hl(0, 0.6, 0); [cord(m, [y, hl(0.2 * q, 0.6, 0), hl(0.4 * q, 0.47, 0)], lambda t: 0.055 * (1 - 0.85 * t), METAL, 'hand.r', n=9, sides=7) for q in (1, -1)]; m.ball(y, (0.06, 0.06, 0.07), METAL, 'hand.r', g=0.7)
    def paint(b): sk = flesh(b); og = C3(b, ((96, 36, 6), (190, 92, 26), (238, 146, 70)), 3.0); return colours(b, m, coat(b, m, sk, sk, og), og, ((84, 28, 8), (184, 80, 30), (232, 134, 74)), FIN=og, SACK=mix(C3(b, ((120, 92, 14), (212, 176, 48), (250, 226, 116)), 3.0), rgb(96, 66, 20), ss(0.97, 0.995, np.sin(b.x * 14 + b.z * 9)) * 0.5), STRAP=((22, 34, 48), (56, 78, 102), (108, 134, 158)), TRIM=((140, 88, 20), (250, 196, 60)), LEATHER=((36, 32, 36), (84, 76, 80), (136, 128, 130)), METAL=((78, 82, 94), (214, 220, 228)))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def scarletpeasant():
    m, tg, HP, SP, CH, HD, hp = labourer('Scarletpeasant', INK, False); [tg(hp(0.024 * j, -0.165, -0.12), (0.12 * j, -0.3, -1), 0.13, 0.045, HAIR, part=m.hair, rings=5) for j in (-1, 0, 1)]; [tg(hp(0.008 * s, -0.172, -0.062), (0.8 * s, 0.08, -0.75), 0.12, 0.028, HAIR, part=m.hair, rings=5) for s in (1, -1)]
    boots(m, STRAP, STRAP, 0.5, 0.04)
    for s, x in SIDES: k = bh(f'lowerleg.{x}'); m.ball(k + V((0.0, -0.105, 0.03)), (0.06, 0.035, 0.075), SACK, f'lowerleg.{x}', g=0.6)
    hl = m.staff(-0.2, 0.5, 0.03, TRIM); y = 0.42; m.blade(hl, [(0.02, 0.05, y - 0.07), (0.02, 0.17, y - 0.12), (0.02, 0.21, y), (0.02, 0.17, y + 0.12), (0.02, 0.05, y + 0.07)], METAL, th=0.05); m.ball(hl(-0.02, y, 0), (0.05, 0.05, 0.065), METAL, 'hand.r', g=0.6)
    def paint(b): sk = flesh(b); nv = C3(b, ((20, 20, 36), (54, 52, 80), (102, 98, 130)), 3.0); ink = ss(0.55, 0.7, np.sin(b.ax * 70) * np.cos(b.z * 40 + b.y * 30)) * (b.ax > abs(bh('lowerarm.l').x)) * 0.55; return colours(b, m, coat(b, m, mix(sk, rgb(120, 40, 34), ink), sk, nv, sk), nv, ((10, 10, 14), (46, 46, 58), (92, 92, 108)), FIN=nv, SACK=C3(b, ((120, 80, 30), (206, 160, 96), (246, 212, 156))), STRAP=((30, 34, 34), (74, 82, 82), (126, 134, 130)), LEATHER=((24, 24, 44), (60, 60, 96), (108, 108, 146)), TRIM=((150, 96, 30), (240, 190, 100)))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def valroth():
    m, tg, HP, SP, CH, HD, hp = start('Valroth', 'human', dye=BROWN, keep=(HAIR,)); visage(m, 1.12, brow=0.85, jaw=1.2, eye=(0.018, 0.008, 0.011)); brows(m); ears(m); beard(m, 0.13, 2)
    # the mitre: a broad gold band, sides flaring up and out to points, a black panel with a red stone in front
    lathe(m, hp(0, 0.01, 0.07), V((0, 0.05, 1)), [(0, 0.17), (0.0, 0.18), (0.07, 0.18), (0.2, 0.204), (0.24, 0.17), (0.27, 0.1), (0.27, 0.0)], FIN, 'head', 20); [ring(m.bits, hp(0, 0.01 + 0.05 * z, 0.07 + z), V((0, 0.05, 1)), r, h, 0.018, TRIM, 'head', sides=20) for z, r, h in ((0.025, 0.182, 0.05), (0.19, 0.203, 0.034))]
    slab(m, [(hp(0, 0, 0).x + a, hp(0, 0, 0).z + c) for a, c in ((-0.045, 0.09), (0.045, 0.09), (0.06, 0.26), (0.0, 0.34), (-0.06, 0.26))], hp(0, -0.212, 0).y, hp(0, -0.17, 0).y, LEATHER, 'head', 0.7); m.ball(hp(0, -0.216, 0.2), (0.028, 0.016, 0.04), GEM, 'head', g=0.9); [m.tg(hp(0.14 * math.sin(a), 0.01 - 0.17 * math.cos(a), 0.25), (0.5 * math.sin(a), -0.5 * math.cos(a), 1), 0.13, 0.07, TRIM, 'head', flat=0.4, rings=4) for a in (-2.3, -1.4, -0.7, 0.7, 1.4, 2.3)]
    gown_(m, 0.08, 0.46, SACK, w=0.035, folds=12); tunic(m, CLOTH, -0.27, 0.004, 0.44); collar(m, TRIM, 0.18, 0.11, 0.03)
    for a in (-2.8, -2.2, -1.6, -1.05, 1.05, 1.6, 2.2, 2.8):      # the coat's skirts, open in front, gold along the hem
        p, q = m.at(a, HP.z + 0.05)
        if p is None: continue
        N.panel(m.bits, [p + q * (0.06 + 0.17 * t) + V((0, 0, 0.03 - 0.36 * t)) for t in np.linspace(0, 1, 6)], 0.23, 0.028, CLOTH, 'hips', taper=-0.3); N.panel(m.bits, [p + q * (0.215 + 0.03 * t) + V((0, 0, -0.28 - 0.06 * t)) for t in (0, 1)], 0.31, 0.034, TRIM, 'hips')
    f = m.front(0, CH.z) or CH; N.panel(m.bits, [V((0, (m.front(0, z) or f).y - 0.03, z)) for z in np.linspace(HD.z - 0.1, HP.z + 0.16, 7)], 0.15, 0.028, METAL, 'chest'); [cord(m, [HD + V((0.17 * s, -0.08, -0.07)), (m.front(0.15 * s, CH.z + 0.02) or f) + V((0, -0.03, 0)), (m.front(0.09 * s, CH.z - 0.16) or f) + V((0, -0.035, 0)), (m.front(0.1 * s, HP.z + 0.16) or f) + V((0, -0.035, 0))], 0.022, TRIM, 'chest', n=14, sides=6) for s in (1, -1)]
    m.belt(0.05, 0.13, TRIM, off=0.02, th=0.06); m.ball((m.front(0, HP.z + 0.11) or HP) + V((0, -0.09, 0)), (0.07, 0.03, 0.06), GEM, 'hips', g=0.8)
    for s, x in SIDES:      # broad black-red shoulders rimmed in gold, a horn at each corner
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.04, 0, 0.08), (0.25, 0.27, 0.12), PLATE, 0.18, 0.6, bone='chest'); m.shell(s, x, (0.12, 0, 0.0), (0.23, 0.25, 0.09), LEATHER, 0.4, 0.6, bone='chest'); ring(m.bits, u + V((0.06 * s, 0, 0.09)), V((0.25 * s, 0, 1)), 0.255, 0.04, 0.024, TRIM, 'chest', sides=18); [tg(u + V(((0.02 + 0.22 * i) * s, y, 0.13 - 0.03 * i)), ((0.15 + 0.6 * i) * s, y * 1.6, 1), 0.25, 0.07, TRIM, 'chest', rings=6, bend=V((-0.4 * s, 0, 1)), bendk=0.6) for i, y in ((0, -0.2), (1, -0.13), (1, 0.13), (0, 0.2))]
    sleeves(m, CLOTH, TRIM, 0.13); shoes(m, LEATHER, 1.0)
    hl = m.staff(-0.2, 0.2, 0.032, STRAP); m.ball(hl(0, 0, 0), (0.05, 0.05, 0.05), TRIM, 'hand.r')
    for q in (1, -1): m.blade(hl, [(-0.05, 0.05, 0.2 * q), (-0.14, 0.06, 0.27 * q), (-0.06, 0.09, 0.36 * q), (-0.05, 0.1, 0.62 * q), (-0.02, 0.09, 0.86 * q), (0.04, 0.05, 1.05 * q)], BLADE2, th=0.03); m.ball(hl(0, 0.24 * q, 0), (0.07, 0.05, 0.06), GEM, 'hand.r', g=0.7)
    def paint(b): rd = C3(b, ((84, 4, 6), (178, 20, 22), (234, 76, 58)), 3.0); wh = C3(b, ((124, 108, 116), (218, 206, 208), (255, 250, 246)), 3.0); wh = mix(wh, wh * 0.72, ss(0.4, 1, np.sin(np.arctan2(b.x, -b.y) * 16)) * 0.6); gd = MT(b, (150, 88, 16), (255, 210, 96)); wh = mix(wh, gd, np.exp(-((b.z - 0.13) / 0.028) ** 2) * 0.95); return colours(b, m, coat(b, m, rd, rd, wh, flesh(b)), wh, CLOTH=rd, SACK=wh, TRIM=((150, 88, 16), (255, 210, 96)), FIN=rd, PLATE=MT(b, (60, 6, 10), (200, 44, 40)), LEATHER=((18, 12, 16), (50, 38, 44), (100, 82, 86)), GEM=((120, 0, 10), (230, 30, 30), (255, 150, 120)), BLADE2=mix(MT(b, (96, 100, 130), (232, 232, 250)), rgb(120, 90, 210), ss(0.6, 0.9, np.sin(b.z * 40 + b.x * 60)) * 0.35), STRAP=((16, 18, 40), (42, 48, 88), (90, 98, 146)))
    m.paint(FORM, paint, glow=[GEM], strength=0.25)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
