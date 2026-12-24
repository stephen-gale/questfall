# The old world's named bosses, made again to WoW's own proportions (Steve, 2026-12-24: every older mob held against a large picture of
# its own; these had been dressed on KayKit's squat figures by bossmen.py, bossbrutes.py and hogger.py). Man (outkit.py), oldfolk.py's kit.
#
#   vancleeve  a midnight coat laced with gold, points at collar and shoulder, flared cuffs and boot tops, a red mask, two scimitars
#   thredd     studded blue-grey plate, a red mask, long black hair, oxblood breeches, two scimitars
#   herod      bare-chested, a red helm with a gold cross for a face and white horns laid out sideways, one horned shoulder, a rune axe
#   caliph     saffron leathers under a bib of mail, black hair and beard, studded brown bracers, two curved knives
#   nathanos   risen: a bare skull of a face in an orange hood, green and orange leathers, great cuffs at wrist and knee, two bone axes
#   arugal     a black robe piped in silver, a horned silver mitre over a veil, two sprays of thorns lit green, a hoop of a staff
#   doane      bald, a ginger beard, a rust robe under violet-edged stoles, black shoulders ending in points, a green crystal
#   whitemane  a tall red cap over long white hair, a red bodice and hose, winged shoulders, a long gold-worked panel, a ringed staff
#   gandling   a dark crowned cap, a veil, teal stoles on black, silver shoulders and sleeves of lames, a sceptre of gilt bone
#   helculer   a grey cowl, a dead white face, scarlet sleeves worn to the bone, a brown robe with a scarlet front edged in gold
#
#   python scripts/blender/oldlords.py <KayKit Adventurers dir> <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oldfolk import *
from oldfolk import FORMS as _E, tube, unpack
from herokit import Hero
_E.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
PLATE2, SKIRT2 = 40, 41
BLACK, WHITE = (rgb(12, 12, 16), rgb(84, 84, 98)), (rgb(140, 140, 150), rgb(248, 248, 250))      # (hair dyed)
BIG = {**MAN, 'sh': 0.315, 'w': 0.94, 'ak': 0.76, 'lk': 0.78, 'leg': 3.15}


def scimitar(m, side='r', L=0.95, w=0.06, pid=METAL, curve=0.2):      # one in either hand: broad towards the tip, swept back
    hl = m.staff(-0.14, 0.1, 0.024, LEATHER, side); m.ball(hl(0, -0.16, 0), 0.038, TRIM, f'hand.{side}'); m.blade(hl, [(-0.13, 0.13, 0.08), (-0.11, 0.11, 0.13)], TRIM, side, th=0.035)
    ts = np.linspace(0, 0.8, 7); m.blade(hl, [(-w * (1 - 0.2 * t) - curve * t * t, w * (1 + 1.1 * t) - curve * t * t, 0.13 + (L - 0.13) * t) for t in ts] + [(-curve * 1.05 - 0.01, -curve * 1.05 + 0.01, L)], pid, side, th=0.022); return hl
def hands(b): return abs(bh('hand.l').x) - 0.03
def scroll(b, k=9.0): return ss(0.55, 0.9, filigree(b, k))
def cloths(b, m, base, legs, glove, sk): return np.where(b.z > m.HD.z + 0.02, sk, np.where(b.ax > hands(b), glove, np.where(b.z < m.HP.z + 0.05, legs, base)))
def spikepad(m, s, x, pid, rim, L=0.34, up=0.55, n=(-0.13, 0.13)):      # a plate on the shoulder with a peaked wing standing out past it
    u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.05), (0.2, 0.23, 0.12), pid, 0.35, 0.6, bone='chest')
    vs = [u + V((q[0] * s, q[1], q[2])) for q in ((0.0, -0.2, 0.17), (0.0, 0.2, 0.17), (0.2, 0.22, 0.12), (0.2, -0.22, 0.12), (L + 0.08, 0.16, 0.0 + up * 0.18), (L + 0.08, -0.16, up * 0.18), (0.16, -0.2, 0.02), (0.16, 0.2, 0.02))]
    F = [(0, 3, 2, 1), (3, 5, 4, 2), (6, 7, 4, 5), (0, 6, 5, 3), (1, 2, 4, 7), (0, 1, 7, 6)]; m.bits.add(vs, F if s > 0 else [f[::-1] for f in F], pid, 0.6, 'chest'); P = [vs[0], vs[3], vs[5], vs[4], vs[2], vs[1]]
    [cord(m, [P[i], P[i].lerp(P[i + 1], 0.5), P[i + 1]], 0.018, rim, 'chest', n=5, sides=6) for i in range(5)]


@form
def vancleeve():
    m = Hero(KK, OUT, 'Vancleeve', 'knight', dye=dict(hair=BLACK), keep=(HAIR,)); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.1, brow=0.8, jaw=1.15, eye=(0.02, 0.01, 0.012)); hp = m.hp; longhair(m, 0.3, 10); brows(m); mask(m, 0.4)
    N.girdle(m.bits, m.btree, CH.z - 0.1, 0.0, 0.5, 0.028, FIN, 'chest', far=0.6); [cord(m, [V((x * s, (m.front(x * s, z) or CH).y - 0.03, z)) for x, z in ((0.05, HD.z - 0.1), (0.055, CH.z), (0.045, SP.z + 0.1), (0.05, HP.z + 0.1))], 0.018, TRIM, 'chest', n=14, sides=6) for s in (1, -1)]
    [m.ball(V((0, (m.front(0, z) or CH).y - 0.028, z)), (0.035, 0.018, 0.022), METAL, 'chest' if z > CH.z - 0.15 else 'spine', g=0.9) for z in np.linspace(HD.z - 0.2, HP.z + 0.2, 7)]
    for s, x in SIDES:
        # the collar's points, up past the jaw; the shoulders'; a flared cuff over the glove; the coat's flare over the boot
        P = [HD + V((0.13 * s, -0.17, -0.12)), HD + V((0.24 * s, -0.05, -0.1)), HD + V((0.24 * s, 0.1, -0.08)), HD + V((0.34 * s, -0.08, 0.36))]; Q = [p * 1.0 + V((0.035 * s, 0.02, 0)) for p in P]; F = [(0, 1, 3), (1, 2, 3), (4, 7, 5), (5, 7, 6), (0, 3, 7, 4), (2, 6, 7, 3), (0, 4, 5, 1), (1, 5, 6, 2)]; m.bits.add(P + Q, F if s > 0 else [f[::-1] for f in F], FIN, 0.6, 'chest'); cord(m, [P[0], P[0].lerp(P[3], 0.5), P[3]], 0.018, TRIM, 'chest', n=6, sides=6); cord(m, [P[2], P[2].lerp(P[3], 0.5), P[3]], 0.018, TRIM, 'chest', n=6, sides=6)
        spikepad(m, s, x, FIN, TRIM, 0.36, 1.1); m.cuff(f'upperarm.{x}', 0.2, 1.0, 0.03, 0.03, FIN, th=0.025); rings(m, f'upperarm.{x}', (0.55, 0.95), 0.035, 0.03, 0.02, TRIM, 13)
        m.cuff(f'lowerarm.{x}', 0.05, 0.62, 0.03, 0.085, FIN, th=0.025, sides=14); rings(m, f'lowerarm.{x}', (0.36, 0.6), 0.06, 0.03, 0.022, TRIM, 14); m.cuff(f'lowerarm.{x}', 0.55, 1.05, 0.03, 0.025, FIN, th=0.03)
        m.cuff(f'lowerleg.{x}', -0.04, 0.34, 0.075, 0.05, FIN, th=0.025, sides=14); rings(m, f'lowerleg.{x}', (-0.03, 0.34), 0.06, 0.035, 0.022, TRIM, 14); m.cuff(f'lowerleg.{x}', 0.28, 1.0, 0.06, 0.07, FIN, th=0.03, sides=14); rings(m, f'lowerleg.{x}', (0.97,), 0.07, 0.03, 0.025, TRIM, 14)
    shoes(m, LEATHER, 1.05); m.belt(0.02, 0.07, TRIM, th=0.04); scimitar(m); scimitar(m, 'l')
    def paint(b):
        nv = C3(b, ((10, 14, 34), (28, 36, 68), (68, 80, 126)), 3.0); gd = MT(b, (110, 66, 22), (240, 186, 104)); sk = flesh(b); wk = mix(nv, gd, scroll(b, 8.0) * 0.85); f = np.abs(np.arctan2(b.x, -b.y)); lg = mix(nv, gd, ss(0.02, 0.008, np.abs(b.ax - 0.16 - 0.25 * np.maximum(0, HP.z - 0.05 - b.z) * 0.35)) * (b.y < 0)); st = MT(b, (100, 120, 124), (220, 240, 236))
        return b.layer(cloths(b, m, wk, lg, nv * 0.7, sk), ((LEGS, lg), (HEAD, facepaint(b, m, sk, rgb(70, 40, 30), rgb(140, 70, 60))), (HAIR, HR3(b, ((14, 12, 16), (44, 40, 48), (98, 92, 104)))), (CLOTH, C3(b, ((84, 8, 8), (178, 28, 26), (232, 84, 70)))), (FIN, mix(nv, gd, scroll(b, 9.0) * 0.6)), (TRIM, gd), (METAL, st), (LEATHER, C3(b, ((16, 16, 26), (44, 44, 62), (92, 92, 116)))), (EYE, rgb(130, 210, 230) * one(b))))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def thredd():
    m = Hero(KK, OUT, 'Thredd', 'knight', dye=dict(hair=BLACK), keep=(HAIR,)); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.1, brow=0.8, jaw=1.15, eye=(0.018, 0.009, 0.011)); hp = m.hp; longhair(m, 0.36, 11); brows(m); mask(m, 0.34); collar(m, PLATE2, 0.17, 0.07, 0.0)
    N.girdle(m.bits, m.btree, CH.z - 0.13, 0.004, 0.32, 0.03, PLATE2, 'chest', far=0.6); [N.girdle(m.bits, m.btree, z, 0.0, 0.1, 0.026, PLATE2, 'spine', far=0.6) for z in (CH.z - 0.24, CH.z - 0.33)]
    for i in range(9): p, q = m.at(-1.2 + 0.3 * i, CH.z - 0.1); p is not None and m.ball(p + q * 0.035, 0.016, METAL, 'chest', g=1, seg=7, rings=5)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for i, (ox, oz, q) in enumerate(((0.02, 0.07, 1.0), (0.13, 0.01, 0.95), (0.22, -0.07, 0.85))):
            m.shell(s, x, (ox, 0, oz), (0.2 * q, 0.24 * q, 0.11 * q), FIN, 0.4 + 0.1 * i, 0.55, bone='chest' if i < 1 else None); [m.ball(V((u.x + (ox + 0.12) * s, u.y + 0.2 * q * j, u.z + 0.1 + oz - 0.05)), 0.018, METAL, f'upperarm.{x}', g=1, seg=7, rings=5) for j in (-0.9, -0.3, 0.3)]
        m.cuff(f'lowerarm.{x}', 0.0, 0.5, 0.045, 0.065, FIN, th=0.025); m.cuff(f'lowerarm.{x}', 0.42, 1.0, 0.05, 0.035, FIN, th=0.03); rings(m, f'lowerarm.{x}', (0.06, 0.5, 0.9), 0.05, 0.025, 0.016, METAL, 13)
        m.cuff(f'lowerleg.{x}', 0.02, 0.4, 0.04, 0.06, PLATE2, th=0.025, sides=14); rings(m, f'lowerleg.{x}', (0.05, 0.4), 0.05, 0.025, 0.016, METAL, 14)
    boots(m, LEATHER, LEATHER, 0.42, -0.01); buckle(m, 0.03, 0.13, 0.08); scimitar(m, 'r', 1.0, 0.065); scimitar(m, 'l', 1.0, 0.065)
    def paint(b):
        bl = MT(b, (34, 46, 64), (134, 154, 178)); dk = MT(b, (18, 30, 38), (84, 112, 124)); ox = C3(b, ((44, 14, 18), (108, 42, 48), (166, 92, 96)), 3.0); lg = np.where(b.z < bh('lowerleg.l').z + 0.05, C3(b, ((44, 46, 58), (96, 100, 116), (152, 156, 172))), ox); sk = flesh(b, ((104, 84, 92), (196, 172, 178), (238, 222, 226)))
        return b.layer(cloths(b, m, bl, lg, sk, sk), ((LEGS, lg), (HEAD, facepaint(b, m, sk, rgb(60, 44, 54), rgb(140, 70, 70))), (HAIR, HR3(b, ((12, 12, 18), (38, 38, 52), (92, 94, 118)))), (CLOTH, C3(b, ((84, 8, 8), (168, 28, 26), (228, 84, 70)))), (PLATE2, bl), (FIN, dk), (TRIM, MT(b, (80, 84, 100), (210, 216, 230))), (METAL, MT(b, (90, 104, 120), (232, 244, 252))), (LEATHER, C3(b, ((40, 36, 40), (88, 80, 82), (146, 138, 140)))), (EYE, rgb(40, 40, 50) * one(b))))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def herod():
    m = Hero(KK, OUT, 'Herod', 'knight', bald=True, bare=True, tuck=0.88, keep=(EYE,)); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.08, brow=0.8, jaw=1.15); hp = m.hp
    # the helm: a close red skull and cheeks, the gold cross down the face and over the eyes, horns laid out to the sides
    lathe(m, hp(0, 0.02, -0.16), (0, -0.02, 1), [(0, 0.13), (0.02, 0.17), (0.16, 0.18), (0.27, 0.165), (0.36, 0.115), (0.42, 0.0)], PLATE2, 'head', 18); cord(m, [hp(0, -0.17, -0.18), hp(0, -0.195, -0.05), hp(0, -0.18, 0.08), hp(0, -0.1, 0.22), hp(0, 0.04, 0.27)], 0.02, TRIM, 'head', n=14, sides=6)
    for s in (1, -1): cord(m, [hp(0.0, -0.19, 0.07), hp(0.09 * s, -0.17, 0.09), hp(0.17 * s, -0.05, 0.1), hp(0.17 * s, 0.08, 0.08)], 0.02, TRIM, 'head', n=10, sides=6); m.ball(hp(0.055 * s, -0.17, 0.028), (0.034, 0.02, 0.014), EYE, 'head', g=1); pipe(m, [curve_([hp(*p) for p in ((0.13 * s, 0.02, 0.1), (0.24 * s, 0.03, 0.13), (0.34 * s, 0.02, 0.08), (0.37 * s, -0.02, 0.0))], i / 13) for i in range(14)], lambda t: 0.055 * (1 - 0.92 * t ** 1.5), BONE, 'head', sides=9)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.03, 0, 0.06), (0.21, 0.25, 0.13), PLATE2, 0.35, 0.6, bone='chest'); m.shell(s, x, (0.15, 0, -0.03), (0.17, 0.22, 0.09), PLATE2, 0.7, 0.6); ring(m.bits, u + V((0.06 * s, 0, 0.08)), V((0.7 * s, 0, 1)), 0.225, 0.035, 0.022, TRIM, 'chest', sides=16)
        if s < 0: [tg(u + V((-0.12 - 0.05 * k, 0.12 * j, 0.2 - 0.09 * k)), (-1, 0.3 * j, 0.55 - 0.3 * k), 0.34, 0.12, BONE, f'upperarm.{x}', bend=V((0, 0, -1)), bendk=0.6, rings=8) for k in (0, 1) for j in (-1, 1)]
        cord(m, [u + V((-0.02 * s, -0.2, 0.08)), CH + V((0.12 * s, -0.27, 0.16)), CH + V((0, -0.29, 0.13))], 0.022, TRIM, 'chest', n=9, sides=6)
        m.cuff(f'lowerarm.{x}', -0.02, 0.35, 0.08, 0.05, PLATE2, th=0.03, sides=14); m.cuff(f'lowerarm.{x}', 0.3, 1.02, 0.055, 0.04, PLATE2, th=0.03); rings(m, f'lowerarm.{x}', (0.02, 0.35, 0.95), 0.075, 0.03, 0.025, TRIM, 14)
        m.cuff(f'lowerleg.{x}', 0.0, 1.0, 0.06, 0.035, LEATHER, th=0.03, sides=14); rings(m, f'lowerleg.{x}', (0.04, 0.5, 0.95), 0.05, 0.03, 0.02, TRIM, 14); k = bh(f'lowerleg.{x}'); m.ball(k + V((0, -0.13, -0.02)), (0.1, 0.05, 0.12), PLATE2, f'lowerleg.{x}', g=0.7)
    shoes(m, LEATHER, 1.05); m.belt(0.02, 0.12, PLATE2, th=0.05); m.belt(0.13, 0.03, TRIM, off=0.02, th=0.05); f = m.front(0, HP.z) or HP; [m.ball(f + V((x, -0.03, z)), (r, 0.03, r * 0.9), TRIM, 'hips', g=0.8) for x, z, r in ((0, -0.02, 0.1), (0.09, 0.05, 0.06), (-0.09, 0.05, 0.06), (0, -0.12, 0.06))]
    hl = m.staff(-0.75, 0.86, 0.034, LEATHER); [ring(m.bits, hl(0, q, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.034, 0.06, 0.025, METAL, 'hand.r', sides=9) for q in (-0.72, 0.36, 0.84)]; m.blade(hl, [(0.0, 0.14, 0.34), (0.0, 0.42, 0.24), (0.0, 0.47, 0.46), (0.0, 0.46, 0.7), (0.0, 0.36, 0.92), (0.0, 0.12, 0.8)], METAL, th=0.04); m.blade(hl, [(0.12, 0.2, 0.4), (0.18, 0.32, 0.5), (0.14, 0.24, 0.6), (0.18, 0.3, 0.74)], GLOW, th=0.05); m.blade(hl, [(-0.16, 0, 0.44), (-0.22, 0, 0.56), (-0.14, 0, 0.7)], METAL, th=0.035)
    def paint(b):
        rd = MT(b, (62, 6, 8), (196, 34, 30)); gd = MT(b, (120, 72, 18), (246, 198, 104)); T = ((130, 82, 52), (212, 156, 116), (246, 206, 168)); sk = muscle(b, m, C3(b, T, 5.0), rgb(*T[0]), 0.55); lg = C3(b, ((44, 6, 8), (112, 20, 22), (176, 62, 54)), 3.0); dk = MT(b, (24, 12, 14), (98, 50, 46))
        return b.layer(np.where(b.ax > hands(b), rd, np.where(b.z < HP.z + 0.05, lg, sk)), ((LEGS, lg), (HEAD, rgb(20, 12, 12) * one(b)), (PLATE2, rd), (TRIM, gd), (BONE, b.horn(rgb(120, 96, 66), rgb(214, 194, 158), rgb(250, 240, 218))), (METAL, MT(b, (74, 74, 88), (222, 224, 232))), (LEATHER, dk), (GLOW, mix(rgb(210, 20, 10), rgb(255, 110, 60), b.g)), (EYE, rgb(255, 226, 150) * one(b))))
    m.paint(FORM, paint, glow=[GLOW, EYE], strength=0.45)


@form
def caliph():
    m = Hero(KK, OUT, 'Caliph', 'knight', dye=dict(hair=BLACK), keep=(HAIR,)); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.1, brow=0.8, jaw=1.15, eye=(0.018, 0.009, 0.011)); hp = m.hp; longhair(m, 0.34, 11); brows(m); ears(m)
    [tg(hp(0.026 * k, -0.16, -0.12), (0.1 * k, -0.25, -1), 0.13, 0.055, HAIR, part=m.hair, rings=5) for k in (-1, 0, 1)]; [tg(hp(0.012 * s, -0.175, -0.05), (0.8 * s, 0, -0.5), 0.08, 0.02, HAIR, rings=4) for s in (1, -1)]; collar(m, FIN, 0.17, 0.09, 0.03)
    N.girdle(m.bits, m.btree, CH.z - 0.02, 0.012, 0.3, 0.024, METAL, 'chest', far=0.45); cord(m, [HD + V((0.12, -0.13, -0.1)), CH + V((0.04, -0.29, 0.1)), CH + V((0, -0.3, 0.05))], 0.02, LEATHER, 'chest', n=8, sides=6); cord(m, [HD + V((-0.12, -0.13, -0.1)), CH + V((-0.04, -0.29, 0.1)), CH + V((0, -0.3, 0.05))], 0.02, LEATHER, 'chest', n=8, sides=6); skullhead_(m, CH + V((0, -0.31, 0.03)), 0.045)
    for z in (SP.z + 0.1, SP.z + 0.02, SP.z - 0.06): p = m.front(0, z); p and [m.ball(p + V((0.02 * s, -0.012, 0)), (0.03, 0.012, 0.01), LEATHER, 'spine', rot((0, 1, 0), 0.6 * s), 0.8) for s in (1, -1)]
    for s, x in SIDES:
        m.shell(s, x, (0.05, 0, 0.0), (0.19, 0.21, 0.15), FIN, 0.4, 0.5); m.cuff(f'upperarm.{x}', 0.3, 0.75, 0.03, 0.045, FIN, th=0.03); rings(m, f'upperarm.{x}', (0.72,), 0.045, 0.04, 0.025, FIN, 13)
        m.cuff(f'lowerarm.{x}', 0.02, 1.0, 0.08, 0.03, LEATHER, th=0.028, sides=14); [m.ball(c + V((0.0, -r - o, 0.02)), 0.022, METAL, f'lowerarm.{x}', g=1, seg=8, rings=5) for t, o in ((0.2, 0.075), (0.45, 0.06), (0.7, 0.045)) for c, d, r in (m.on(f'lowerarm.{x}', t),)]; [m.ball(c + V((0.0, -r - 0.05, 0)), 0.022, METAL, f'lowerleg.{x}', g=1, seg=8, rings=5) for t in (0.55, 0.75) for c, d, r in (m.on(f'lowerleg.{x}', t),)]
    boots(m, LEATHER, LEATHER, 0.6, 0.05); buckle(m, 0.03, 0.11, 0.07)
    for side in 'rl': hl = m.staff(-0.13, 0.08, 0.026, LEATHER, side); ts = np.linspace(0, 0.85, 7); m.blade(hl, [(-0.05 * (1 - 0.4 * t) - 0.16 * math.sin(2.4 * t), 0.045 * (1 - 0.4 * t) - 0.16 * math.sin(2.4 * t), 0.08 + 0.5 * t) for t in ts] + [(-0.06, -0.05, 0.62)], METAL, side, th=0.022)
    def paint(b):
        sf = C3(b, ((92, 56, 6), (190, 132, 26), (238, 192, 84)), 3.0); sf = mix(sf, sf * 0.55, ss(0.4, 0.9, np.sin(b.z * 30)) * 0.25 + np.exp(-((b.ax - 0.17) / 0.012) ** 2) * (b.z < HP.z) * 0.6); T = ((104, 60, 36), (190, 128, 88), (234, 182, 140)); sk = C3(b, T, 5.0); br = C3(b, ((40, 18, 10), (98, 52, 30), (156, 98, 62))); mail = mix(MT(b, (70, 70, 74), (206, 206, 208)), rgb(40, 40, 44), ss(0.1, 0.7, np.sin(b.z * 90 + b.x * 60) * np.sin(b.z * 90 - b.x * 60)) * 0.6); arm = (b.ax > abs(bh('upperarm.l').x) + 0.18)
        return b.layer(np.where(arm, sk, cloths(b, m, sf, sf, sk, sk)), ((LEGS, np.where(b.z < 0.2, br, sf)), (HEAD, facepaint(b, m, sk, rgb(56, 30, 20), rgb(140, 74, 60))), (HAIR, HR3(b, ((14, 14, 18), (42, 42, 50), (96, 96, 108)))), (FIN, sf), (LEATHER, br), (TRIM, br), (METAL, np.where((b.z > CH.z - 0.2) & (b.ax < 0.33), mail, MT(b, (110, 112, 100), (236, 238, 220)))), (MOUTH, rgb(30, 20, 14) * one(b)), (EYE, rgb(50, 44, 40) * one(b))))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def nathanos():
    m = Hero(KK, OUT, 'Nathanos', 'knight', 'deathless', dye=dict(hair=BLACK)); tg, HP, SP, CH, HD = unpack(m); corpseface(m, 1.12); hp = m.hp; hoodcap(m, FIN); lathe(m, HD + V((0, 0.0, -0.2)), V((0, -0.15, 1)), [(0, 0.2), (0.08, 0.2), (0.18, 0.16), (0.18, 0.13)], FIN, 'chest', 18)
    f = m.front(0, CH.z - 0.02) or CH; N.girdle(m.bits, m.btree, CH.z - 0.16, 0.002, 0.3, 0.022, CLOTH, 'chest', far=0.45); m.belt(0.14, 0.16, FIN, off=0.0, th=0.04); [m.ball(p + q * 0.05, (0.045, 0.02, 0.075), TRIM, 'hips', g=0.7) for a in np.linspace(-1.2, 1.2, 7) for p, q in (m.at(a, HP.z + 0.22),) if p is not None]
    for s, x in SIDES:
        spikepad(m, s, x, CLOTH2, FIN, 0.26, 0.9); rings(m, f'upperarm.{x}', (0.45, 0.8), 0.02, 0.07, 0.022, FIN, 13); bared(m, f'lowerarm.{x}', 0.0, 0.5, 0.045)
        m.cuff(f'lowerarm.{x}', 0.42, 1.0, 0.06, 0.085, FIN, th=0.035, sides=12); rings(m, f'lowerarm.{x}', (0.48, 0.92), 0.07, 0.04, 0.022, FIN, 12)
        c, d, r = m.on(f'lowerleg.{x}', 0.02); [tg(c + V((0.06 * j, -r - 0.03, 0.05)), (0.3 * j, -0.5, 1), 0.2, 0.07, BONE, f'lowerleg.{x}', rings=5) for j in (-1, 0, 1)]
        m.cuff(f'lowerleg.{x}', 0.05, 0.6, 0.06, 0.09, FIN, th=0.035, sides=12); rings(m, f'lowerleg.{x}', (0.12, 0.55), 0.085, 0.04, 0.022, FIN, 12); m.cuff(f'lowerleg.{x}', 0.6, 0.95, 0.03, 0.02, HAIR, th=0.02)
    m.claws(0.12, 0.045, n=3, pid=BONE); m.toeclaws(0.12, 0.05, 4, pid=BONE)
    for side in 'rl':       # an axe of bone, hung with a rag
        hl = m.staff(-0.3, 0.6, 0.026, LEATHER, side); m.blade(hl, [(0.0, 0.1, 0.24), (0.0, 0.3, 0.2), (0.0, 0.34, 0.36), (0.0, 0.32, 0.54), (0.0, 0.1, 0.6)], BONE, side, th=0.035); [m.blade(hl, [(-0.03, 0.03, 0.2 + 0.18 * k), (-0.02 + 0.08, 0.03 + 0.08, 0.2 + 0.18 * k + 0.0), (0.36, 0.38, 0.22 + 0.18 * k)], BONE, side, th=0.045) for k in (0, 1, 2)]; q = hl(0.2, 0.36, 0); N.panel(m.bits, [q + V((0.05 * j, 0, -0.34 * t)) for t in np.linspace(0, 1, 5) for j in (0,)], 0.13, 0.03, CLOTH, f'hand.{side}', taper=0.35)
    def paint(b):
        og = C3(b, ((96, 40, 8), (190, 98, 32), (240, 160, 84)), 3.0); gn = C3(b, ((18, 50, 16), (54, 112, 44), (112, 172, 88)), 3.0); wh = C3(b, ((118, 104, 82), (212, 198, 170), (250, 244, 224))); sk = C3(b, ((70, 72, 66), (152, 156, 142), (212, 214, 198)), 5.0); lg = mix(C3(b, ((56, 26, 12), (124, 72, 40), (184, 126, 84))), gn, ss(0.4, 0.8, np.sin(b.z * 26)) * 0.4)
        body = np.where(b.ax > 0.24, gn, wh); body = mix(body, og, ss(0.05, 0.03, np.abs(b.ax - 0.24)) * 0.9); body = np.where(b.ax > abs(bh('lowerarm.l').x) - 0.02, sk, body); body = np.where(b.z > HD.z - 0.02, og, body); body = np.where(b.z < HP.z + 0.05, lg, body)
        return b.layer(body, ((LEGS, np.where(b.z < bh('lowerleg.l').z * 0.55, sk, lg)), (HEAD, facepaint(b, m, sk, rgb(26, 28, 22), rgb(80, 60, 50))), (HAIR, C3(b, ((90, 82, 66), (166, 154, 130), (220, 210, 188)))), (CLOTH, wh), (CLOTH2, gn), (FIN, og), (TRIM, MT(b, (120, 74, 22), (240, 190, 110))), (LEATHER, C3(b, ((30, 24, 24), (78, 64, 60), (134, 116, 108)))), (BONE, C3(b, ((128, 104, 64), (216, 194, 146), (252, 242, 212)))), (MOUTH, rgb(40, 20, 14) * one(b)), (EYE, rgb(255, 224, 80) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.6)


def veil(m, pid): mask(m, 0.34, pid)
def stoles(m, pid, edge, w=0.09, x=0.12, z1=0.3):      # two strips from the neck to the shin, laid on breast and skirt
    HP, HD = m.HP, m.HD
    for s in (1, -1):
        P = []
        for z in np.linspace(HD.z - 0.12, z1, 14):
            q = [h for h in [m.front(x * s, z) if z > HP.z else None] + [K.hit(K.surface([e]), V((x * s, -4, z)), V((0, 1, 0)))[0] for e in m.extra] if h]; P.append(V((x * s, (min(h.y for h in q) if q else HP.y - 0.3) - 0.035, z)))
        k = next(i for i, p in enumerate(P) if p.z < HP.z + 0.1); N.panel(m.bits, P[:k + 1], w, 0.02, pid, 'chest'); N.panel(m.bits, P[k:], w, 0.02, pid, 'hips')
        for e in (1, -1): Q = [p + V((e * w * 0.98, -0.006, 0)) for p in P]; tube(m, Q[:k + 1], 0.011, edge, 'chest', n=10, sides=5); tube(m, Q[k:], 0.011, edge, 'hips', n=12, sides=5)


@form
def arugal():
    m = Hero(KK, OUT, 'Arugal', 'knight', bald=True); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.08, brow=0.75, jaw=1.1, eye=(0.02, 0.009, 0.012)); hp = m.hp; veil(m, CLOTH)
    lathe(m, hp(0, 0.015, 0.045), (0, -0.03, 1), [(0, 0.162), (0.06, 0.166), (0.15, 0.15), (0.24, 0.1), (0.33, 0.035), (0.36, 0)], METAL, 'head', 16); ring(m.bits, hp(0, 0.01, 0.06), V((0, -0.05, 1)), 0.166, 0.045, 0.016, TRIM, 'head', sides=18); jewel(m, hp(0, -0.155, 0.17), 0.5, 'head'); [tube(m, [hp(0.13 * s, -0.05, 0.06), hp(0.16 * s, -0.07, -0.04), hp(0.12 * s, -0.12, -0.13)], 0.024, METAL, 'head', n=9, sides=6) for s in (1, -1)]
    for s, x in SIDES:
        pipe(m, [curve_([hp(*p) for p in ((0.12 * s, 0.0, 0.1), (0.25 * s, -0.02, 0.16), (0.27 * s, -0.04, 0.3), (0.19 * s, -0.05, 0.46))], i / 13) for i in range(14)], lambda t: 0.042 * (1 - 0.92 * t ** 1.6), METAL, 'head', sides=9)
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.0, 0, 0.05), (0.18, 0.2, 0.1), TRIM, 0.3, 0.6, bone='chest')
        for d, L in (((0.75, -0.1, 1.0), 0.6), ((1.0, -0.15, 0.55), 0.56), ((1.0, 0.1, 0.12), 0.46), ((0.95, 0.35, 0.8), 0.5), ((0.85, -0.2, -0.3), 0.32)): tg(u + V((0.02 * s, 0.0, 0.1)), (d[0] * s, d[1], d[2]), L, 0.13, TRIM, 'chest', flat=0.5, rings=8); q = V((d[0] * s, d[1], d[2])).normalized(); m.ball(u + V((0.02 * s, -0.045, 0.1)) + q * L * 0.5, (0.024, 0.02, 0.07), GLOW, 'chest', V((0, 0, 1)).rotation_difference(q), 1)
        cord(m, [HD + V((0.13 * s, -0.12, -0.12)), CH + V((0.2 * s, -0.24, 0.1)), CH + V((0.31 * s, -0.16, 0.0))], 0.03, CLOTH2, 'chest', n=9, sides=6)
    sleeves(m, CLOTH, CLOTH2, 0.15); m.belt(0.07, 0.12, CLOTH2, off=0.015, th=0.05); gown_(m, 0.07, 0.42, w=0.03, folds=9); shoes(m, LEATHER, 1.0); N.panel(m.bits, [V((0, (m.front(0, z) or CH).y - 0.02, z)) for z in np.linspace(HD.z - 0.16, HP.z + 0.2, 7)], 0.055, 0.02, CLOTH2, 'chest')
    hl = m.staff(-0.8, 0.5, 0.028, LEATHER); d = hl(0, 1, 0) - hl(0, 0, 0); Z = [hl(0.22 * math.sin(a), 0.74 - 0.22 * math.cos(a), 0) for a in np.linspace(0, math.tau, 21)]; tube(m, Z, 0.026, LEATHER, 'hand.r', n=30, sides=7); [m.tg(hl(0.23 * math.sin(a), 0.74 - 0.23 * math.cos(a), 0), hl(math.sin(a), -math.cos(a), 0) - hl(0, 0, 0), 0.12, 0.045, LEATHER, 'hand.r', rings=4) for a in np.linspace(0.9, math.tau - 0.9, 6)]; m.ball(hl(0, 0.72, 0), 0.12, GLOW, 'hand.r', g=0.5)
    def paint(b):
        bk = C3(b, ((18, 14, 22), (50, 42, 54), (102, 90, 108)), 3.0); si = C3(b, ((104, 100, 110), (190, 184, 192), (240, 236, 238))); sk = flesh(b); st = MT(b, (74, 84, 90), (218, 228, 224)); bk = mix(bk, bk * 0.5, ss(0.5, 1, np.sin(np.arctan2(b.x, -b.y) * 15)) * 0.45); hem = np.clip(np.exp(-((b.z - 0.17) / 0.014) ** 2) + np.exp(-((b.z - 0.22) / 0.008) ** 2) + ss(0.12, 0.1, b.z), 0, 1); piping = np.exp(-((b.ax - 0.1 - 0.14 * np.maximum(0, HP.z + 0.05 - b.z)) / 0.01) ** 2) * (b.y < 0) * (b.z > HP.z * 0.62)
        return b.layer(np.where(b.z > HD.z + 0.02, sk, np.where(b.ax > hands(b), sk, bk)), ((HEAD, facepaint(b, m, sk, rgb(70, 40, 32), rgb(140, 70, 60))), (CLOTH, mix(bk, si, np.clip(hem + piping, 0, 1) * (b.z < HP.z + 0.1))), (CLOTH2, si), (METAL, st), (TRIM, C3(b, ((60, 56, 20), (138, 130, 62), (206, 198, 116)))), (LEATHER, C3(b, ((34, 16, 14), (84, 42, 36), (140, 86, 74)))), (GEM, mix(rgb(120, 30, 20), rgb(240, 130, 90), b.g)), (GLOW, mix(rgb(70, 200, 20), rgb(210, 255, 130), b.g)), (EYE, rgb(70, 60, 60) * one(b))))
    m.paint(FORM, paint, glow=[GLOW], strength=0.6)


@form
def doane():
    m = Hero(KK, OUT, 'Doane', 'knight', bald=True, keep=(HAIR,)); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.1, brow=0.75, jaw=1.15, eye=(0.018, 0.009, 0.011)); hp = m.hp; ears(m); brows(m)
    [tg(hp(0.028 * j, -0.13 + 0.012 * abs(j), -0.11 + 0.012 * abs(j)), (0.12 * j, -0.3, -1), 0.17 - 0.018 * abs(j), 0.065, HAIR, part=m.hair, rings=6) for j in range(-3, 4)]; [m.ball(hp(0.112 * s, -0.05, -0.06), (0.026, 0.055, 0.075), HAIR, 'head', g=0.4) for s in (1, -1)]; [tg(hp(0.01 * s, -0.175, -0.045), (0.9 * s, 0.05, -0.6), 0.09, 0.028, HAIR, rings=4) for s in (1, -1)]
    lathe(m, HD + V((0, 0.03, -0.14)), V((0, 0.12, 1)), [(0, 0.24), (0.08, 0.19), (0.2, 0.22), (0.2, 0.19), (0.08, 0.16)], CLOTH2, 'chest', 18)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.02, 0, 0.05), (0.21, 0.23, 0.11), FIN, 0.3, 0.6, bone='chest'); m.shell(s, x, (0.0, -0.02, 0.1), (0.13, 0.15, 0.07), TUNIC, 0.3, 0.6, bone='chest'); ring(m.bits, u + V((0.05 * s, 0, 0.06)), V((0.5 * s, 0, 1)), 0.225, 0.045, 0.025, CLOTH2, 'chest', sides=16); [tg(u + V((0.18 * s, 0.13 * j, 0.1)), (0.9 * s, 0.25 * j, 0.9), 0.24, 0.1, CLOTH2, 'chest', bend=V((0, 0, 1)), bendk=0.8, rings=7) for j in (-1, 0.0, 1)]
        m.cuff(f'upperarm.{x}', 0.4, 1.03, 0.05, 0.075, CLOTH3, th=0.03, sides=14); m.cuff(f'lowerarm.{x}', -0.02, 0.55, 0.08, 0.045, CLOTH3, th=0.03, sides=14); m.cuff(f'lowerarm.{x}', 0.5, 1.0, 0.035, 0.035, FIN, th=0.025); rings(m, f'lowerarm.{x}', (0.55, 0.75, 0.95), 0.04, 0.035, 0.022, CLOTH2, 13)
    gown_(m, 0.07, 0.4, w=0.025, folds=9); stoles(m, FIN2, CLOTH2, 0.085, 0.13, 0.3); m.belt(0.07, 0.12, CLOTH2, off=0.03, th=0.06); shoes(m, LEATHER, 1.0); wand(m)
    def paint(b):
        ru = C3(b, ((72, 18, 6), (158, 62, 26), (216, 122, 70)), 3.0); vi = C3(b, ((44, 34, 86), (104, 88, 168), (170, 156, 222))); br = C3(b, ((46, 24, 12), (112, 70, 42), (170, 124, 86)), 3.0); wh = C3(b, ((110, 108, 116), (188, 186, 192), (238, 236, 238))); sk = flesh(b, ((126, 74, 50), (214, 152, 116), (250, 204, 170))); nv = C3(b, ((14, 14, 30), (38, 38, 64), (84, 84, 120))); hem = np.clip(np.exp(-((b.z - 0.16) / 0.02) ** 2) + ss(0.11, 0.09, b.z), 0, 1); ru = mix(ru, ru * 0.55, ss(0.5, 1, np.sin(np.arctan2(b.x, -b.y) * 15)) * 0.4)
        return b.layer(np.where(b.z > HD.z + 0.0, sk, np.where(b.ax > hands(b), sk, np.where((b.ax < 0.1) & (b.y < 0), wh, nv))), ((HEAD, facepaint(b, m, sk, rgb(84, 44, 30), rgb(150, 74, 60))), (HAIR, HR3(b, ((110, 42, 8), (196, 96, 34), (246, 160, 88)))), (CLOTH, mix(ru, vi, hem)), (CLOTH2, vi), (CLOTH3, C3(b, ((120, 24, 4), (214, 72, 24), (255, 136, 74)))), (FIN, nv), (FIN2, br), (TUNIC, C3(b, ((90, 8, 14), (190, 30, 40), (240, 90, 90)))), (METAL, MT(b, (44, 42, 80), (150, 150, 200))), (LEATHER, C3(b, ((20, 18, 24), (54, 50, 60), (104, 98, 110)))), (GEM, mix(rgb(10, 140, 30), rgb(150, 255, 150), b.g)), (EYE, rgb(60, 50, 44) * one(b))))
    m.paint(FORM, paint, glow=[GEM], strength=0.5)
CLOTH3, FIN2 = 42, 43


@form
def whitemane():
    m = Hero(KK, OUT, 'Whitemane', 'mage', dye=dict(hair=WHITE), keep=(HAIR,)); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.04, female=True, brow=0.4, jaw=0.85, eye=(0.022, 0.009, 0.012)); hp = m.hp; longhair(m, 0.46, 12)
    # the cap: a red band and a tall front swept to two points, edged in gold
    lathe(m, hp(0, 0.02, 0.09), (0, -0.02, 1), [(0, 0.15), (0.07, 0.158), (0.14, 0.13), (0.17, 0.0)], PLATE2, 'head', 16); ring(m.bits, hp(0, 0.015, 0.095), V((0, -0.05, 1)), 0.152, 0.03, 0.016, TRIM, 'head', sides=18); C = [(-0.16, 0.12), (-0.2, 0.33), (-0.09, 0.25), (0, 0.31), (0.09, 0.25), (0.2, 0.33), (0.16, 0.12)]; Q = [hp(x, -0.135 + 0.55 * abs(x) ** 1.4 + (0.03 if x else 0), z) for x, z in C]; n = len(Q); vs = [q + V((0, o, 0)) for o in (0, 0.03) for q in Q]; m.bits.add(vs, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], PLATE2, 0.7, 'head'); tube(m, Q[1:-1], 0.014, TRIM, 'head', n=17, sides=6); jewel(m, hp(0, -0.17, 0.2), 0.35, 'head')
    N.girdle(m.bits, m.btree, CH.z - 0.3, 0.004, 0.32, 0.018, PLATE2, 'spine', far=0.45); collar(m, PLATE2, 0.1, 0.1, 0.02)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.02, 0, 0.05), (0.14, 0.17, 0.09), PLATE2, 0.35, 0.6, bone='chest'); [tg(u + V((0.07 * s, 0.09 * j, 0.09 - 0.03 * k)), (1.0 * s, 0.3 * j, 0.95 - 0.5 * k), 0.27 - 0.05 * k, 0.09, TRIM if k else PLATE2, 'chest', flat=0.5, bend=V((0, 0, 1)), bendk=0.8, rings=7) for k in (0, 1) for j in (-1, 0, 1)]
        m.cuff(f'lowerarm.{x}', -0.1, 1.0, 0.035, 0.02, PLATE2, th=0.02); rings(m, f'upperarm.{x}', (0.6, 0.72), 0.012, 0.045, 0.014, LEATHER, 12); rings(m, f'lowerarm.{x}', (0.0,), 0.035, 0.03, 0.02, TRIM, 12)
        m.cuff(f'lowerleg.{x}', -0.12, 1.0, 0.035, 0.025, PLATE2, th=0.022); rings(m, f'lowerleg.{x}', (-0.1, 0.95), 0.035, 0.03, 0.02, TRIM, 13); m.cuff(f'upperleg.{x}', 0.62, 0.86, 0.015, 0.02, LEATHER, th=0.018); k = bh(f'lowerleg.{x}'); m.ball(k + V((0, -0.1, 0.0)), (0.065, 0.04, 0.1), PLATE2, f'lowerleg.{x}', g=0.8)
    shoes(m, PLATE2, 0.9); m.belt(0.04, 0.08, TRIM, th=0.03); y = (m.front(0, HP.z + 0.05) or HP).y; [N.panel(m.bits, [V((0, (y if d < 0 else -y + 2 * HP.y) + d * (0.045 + 0.07 * t), HP.z + 0.07 - L * t)) for t in np.linspace(0, 1, 8)], w, 0.02, CLOTH, 'hips', taper=-0.25) for d, w, L in ((-1, 0.14, 0.4), (1, 0.2, 0.4))]
    hl = m.staff(-0.85, 0.62, 0.026, PLATE2); [ring(m.bits, hl(0, q, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.026, 0.05, 0.02, TRIM, 'hand.r', sides=9) for q in (-0.8, 0.2, 0.58)]; tube(m, [hl(0.17 * math.sin(a), 0.8 - 0.17 * math.cos(a), 0) for a in np.linspace(0, math.tau, 21)], 0.032, PLATE2, 'hand.r', n=28, sides=7); [m.tg(hl(0.18 * math.sin(a), 0.8 - 0.18 * math.cos(a), 0), hl(math.sin(a), -math.cos(a), 0) - hl(0, 0, 0), 0.15, 0.08, TRIM, 'hand.r', rings=4) for a in (math.pi / 2, math.pi, 3 * math.pi / 2)]; m.ball(hl(0, 0.8, 0), 0.085, GEM, 'hand.r', g=0.9, seg=7, rings=5)
    def paint(b):
        rd = C3(b, ((62, 4, 10), (146, 16, 26), (212, 66, 64)), 3.0); gd = MT(b, (150, 84, 14), (255, 206, 96)); sk = flesh(b, ((160, 116, 118), (238, 200, 196), (255, 232, 226))); dk = C3(b, ((36, 6, 10), (86, 18, 24), (140, 54, 56)), 3.0); wk = mix(rd, gd, scroll(b, 7.0) * 0.8); body = np.where(b.z > CH.z + 0.18, sk, np.where(b.ax > abs(bh('upperarm.l').x) + 0.1, sk, mix(rd, gd, scroll(b, 7.0) * 0.55))); body = np.where(b.z < HP.z + 0.05, dk, body)
        return b.layer(body, ((LEGS, dk), (HEAD, facepaint(b, m, sk, rgb(120, 60, 80), rgb(190, 50, 60))), (HAIR, HR3(b, ((150, 144, 164), (222, 216, 230), (255, 252, 255)))), (CLOTH, wk), (PLATE2, rd), (TRIM, gd), (LEATHER, dk * 0.7), (GEM, mix(rgb(190, 8, 24), rgb(255, 120, 120), b.g)), (EYE, rgb(120, 50, 60) * one(b))))
    m.paint(FORM, paint, glow=[GEM], strength=0.45)


@form
def gandling():
    m = Hero(KK, OUT, 'Gandling', 'knight', 'deathless', bald=True); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.08, brow=0.75, jaw=1.1, eye=(0.022, 0.01, 0.012)); hp = m.hp; veil(m, TUNIC); mane(m, 0.18, 0.06, n=9, a0=1.5, cap=(0.13, 0.14, 0.12))
    ring(m.bits, hp(0, 0.0, 0.075), V((0, -0.06, 1)), 0.158, 0.07, 0.02, METAL, 'head', sides=18); [tg(hp(0.15 * math.sin(a), -0.15 * math.cos(a), 0.09), (0.25 * math.sin(a), -0.25 * math.cos(a), 1), 0.24 + 0.09 * math.cos(a), 0.085, LEATHER, flat=0.6, rings=5) for a in np.linspace(-2.6, 2.6, 9)]; lathe(m, hp(0, 0.01, 0.06), (0, -0.05, 1), [(0, 0.15), (0.14, 0.16), (0.3, 0.13), (0.4, 0.05), (0.42, 0)], LEATHER, 'head', 14)
    lathe(m, HD + V((0, 0.03, -0.12)), V((0, 0.1, 1)), [(0, 0.24), (0.08, 0.2), (0.24, 0.25), (0.24, 0.215), (0.08, 0.165)], FIN, 'chest', 18)
    for s, x in SIDES:
        for i, (ox, oz, q) in enumerate(((0.0, 0.07, 1.0), (0.1, 0.02, 1.0), (0.2, -0.05, 0.9))): m.shell(s, x, (ox, 0, oz), (0.2 * q, 0.24 * q, 0.1 * q), METAL, 0.35 + 0.1 * i, 0.6, bone='chest' if i < 2 else None)
        u = bh(f'upperarm.{x}'); [tg(u + V((0.24 * s, 0.13 * j, 0.06)), (1 * s, 0.2 * j, 0.25), 0.2, 0.12, METAL, f'upperarm.{x}', flat=0.5, bend=V((0, 0, 1)), bendk=0.6) for j in (-1, 0, 1)]; m.cuff(f'upperarm.{x}', 0.2, 1.0, 0.03, 0.045, CLOTH, th=0.03)
        for k in range(5): t = 0.05 + 0.19 * k; m.cuff(f'lowerarm.{x}', t, t + 0.21, 0.045 + 0.012 * k, 0.075 + 0.012 * k, METAL, th=0.025, sides=13)
    gown_(m, 0.07, 0.43, w=0.03, folds=9); stoles(m, CLOTH2, TRIM, 0.075, 0.12, 0.28); m.belt(0.07, 0.13, LEATHER, off=0.03, th=0.06); f = V((0, (m.front(0, HP.z + 0.13) or HP).y - 0.11, HP.z + 0.13)); skullhead_(m, f, 0.07); shoes(m, LEATHER, 1.0)
    hl = m.staff(-0.35, 0.62, 0.032, BONE); d = hl(0, 1, 0) - hl(0, 0, 0); [m.tg(hl(0, 0.2 + 0.11 * k, 0), hl(q, 0.5, 0) - hl(0, 0, 0), 0.15, 0.04, BONE, 'hand.r', rings=5) for k in range(4) for q in (1, -1)]; m.ball(hl(0, 0.72, 0), 0.105, GLOW, 'hand.r', g=0.6); [tube(m, [hl(0.03 * q, 0.6, 0), hl(0.15 * q, 0.68, 0), hl(0.15 * q, 0.84, 0), hl(0.04 * q, 0.92, 0)], 0.022, BONE, 'hand.r', n=10, sides=6) for q in (1, -1)]; tube(m, [hl(0, -0.32, 0), hl(0.08, -0.42, 0), hl(0.05, -0.54, 0), hl(-0.06, -0.52, 0)], 0.028, BONE, 'hand.r', n=10, sides=6)
    def paint(b):
        bk = C3(b, ((16, 18, 20), (46, 52, 54), (96, 104, 106)), 3.0); te = C3(b, ((6, 56, 62), (24, 124, 132), (92, 190, 192)), 3.0); si = MT(b, (80, 86, 82), (220, 226, 214)); sk = flesh(b, ((90, 80, 78), (170, 156, 148), (216, 204, 192))); hem = np.clip(np.exp(-((b.z - 0.17) / 0.02) ** 2) + ss(0.11, 0.09, b.z), 0, 1); wh = C3(b, ((126, 116, 100), (206, 196, 176), (246, 240, 224)))
        return b.layer(np.where(b.z > HD.z, sk, np.where(b.ax > hands(b), bk * 0.6, np.where((b.ax < 0.09) & (b.y < 0) & (b.z > SP.z), wh, bk))), ((HEAD, facepaint(b, m, sk, rgb(40, 34, 36), rgb(110, 70, 70))), (HAIR, HR3(b, ((14, 14, 16), (42, 42, 46), (96, 96, 102)))), (CLOTH, mix(bk, si, hem * 0.85)), (CLOTH2, te), (FIN, te), (TUNIC, wh), (METAL, si), (TRIM, si), (LEATHER, C3(b, ((14, 12, 16), (44, 40, 46), (94, 88, 96)))), (BONE, C3(b, ((120, 74, 14), (222, 172, 82), (255, 236, 170)))), (MOUTH, rgb(20, 16, 16) * one(b)), (GLOW, mix(rgb(255, 180, 60), rgb(255, 250, 200), b.g)), (EYE, rgb(230, 240, 220) * one(b))))
    m.paint(FORM, paint, glow=[GLOW], strength=0.6)


@form
def helculer():
    m = Hero(KK, OUT, 'Helculer', 'knight', 'deathless', dye=dict(hair=BLACK)); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.12, brow=1.1, jaw=1.1, eye=(0.03, 0.014, 0.012)); hp = m.hp; hoodcap(m, CLOTH2); lathe(m, HD + V((0, -0.01, -0.22)), V((0, -0.2, 1)), [(0, 0.27), (0.1, 0.25), (0.2, 0.17), (0.2, 0.14)], CLOTH2, 'chest', 18)
    N.girdle(m.bits, m.btree, CH.z - 0.12, 0.0, 0.34, 0.022, CLOTH, 'chest', far=0.5); y = lambda z: (m.front(0, z) or CH).y - 0.035; N.panel(m.bits, [V((0, y(z), z)) for z in np.linspace(CH.z + 0.06, SP.z + 0.04, 5)], 0.07, 0.02, TUNIC, 'chest', taper=0.4)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); c, d, r = m.on(f'upperarm.{x}', 0.62); m.ball(c, (0.16, r + 0.06, r + 0.065), TUNIC, f'upperarm.{x}', g=0.6); m.cuff(f'upperarm.{x}', 0.5, 1.0, 0.05, 0.02, TUNIC, th=0.025); rings(m, f'upperarm.{x}', (0.22,), 0.03, 0.05, 0.025, TRIM, 14); m.shell(s, x, (0.04, 0, 0.0), (0.15, 0.17, 0.11), TUNIC, 0.3, 0.5); tg(u + V((0.05 * s, -0.05, 0.12)), (0.4 * s, -0.1, 1), 0.13, 0.07, BONE, f'upperarm.{x}', rings=4)
        bared(m, f'lowerarm.{x}', -0.02, 0.45, 0.045); m.cuff(f'lowerarm.{x}', 0.38, 1.02, 0.035, 0.09, TUNIC, th=0.03); rings(m, f'lowerarm.{x}', (0.86,), 0.085, 0.1, 0.025, CLOTH, 14); rings(m, f'lowerarm.{x}', (0.78, 0.95), 0.1, 0.02, 0.02, TRIM, 14)
    m.claws(0.16, 0.05, n=3, spread=0.1, pid=BONE); gown_(m, 0.07, 0.48, w=0.03, folds=8, r0=0.23); [m.belt(dz, h, p, off=o, th=0.04) for dz, h, p, o in ((0.05, 0.12, CLOTH, 0.02), (0.05, 0.02, TRIM, 0.035), (0.15, 0.02, TRIM, 0.035))]; shoes(m, HEAD, 0.9); m.toeclaws(0.1, 0.055, 4, pid=BONE)
    hl = m.staff(-0.8, 0.62, 0.03, LEATHER, wob=0.02); m.ball(hl(0, 0.72, 0), 0.09, GEM, 'hand.r', g=0.8, seg=8, rings=6); d = hl(0, 1, 0) - hl(0, 0, 0); [m.tg(hl(0.06 * math.cos(a), 0.58, 0.06 * math.sin(a)), hl(math.cos(a), 1, math.sin(a)) - hl(0, 0, 0), 0.25, 0.05, LEATHER, 'hand.r', bend=d, bendk=1.4, rings=6) for a in np.linspace(0, math.tau, 5)[:-1]]
    def paint(b):
        br = C3(b, ((26, 16, 12), (70, 48, 38), (124, 94, 78)), 3.0); sc = C3(b, ((96, 8, 4), (206, 30, 16), (252, 90, 62)), 3.0); gd = MT(b, (120, 74, 14), (244, 196, 80)); gy = C3(b, ((36, 32, 26), (88, 80, 68), (144, 134, 116)), 3.0); sk = C3(b, ((120, 120, 118), (208, 210, 206), (248, 248, 246)), 5.0); d = HP.z - b.z; p = b.ax - (0.05 + 0.42 * d); q = (d > 0.0) & (b.z > 0.18) & (b.y < 0); fr = mix(np.where((p < 0) & q, sc, br), gd, np.clip(ss(0.02, 0.01, np.abs(p)) * q + ss(0.018, 0.008, np.abs(b.z - 0.18)) * (p < 0) * (b.y < 0), 0, 1)); fr = mix(fr, gd, scroll(b, 10.0) * (p > 0.02) * ss(0.3, 0.2, b.z) * 0.8)
        dk = C3(b, ((14, 12, 14), (44, 40, 44), (92, 86, 92)))
        return b.layer(np.where(b.z > HD.z - 0.1, gy, np.where(b.ax > hands(b), dk, br)), ((LEGS, br), (HEAD, np.where(b.z < 0.4, C3(b, ((110, 100, 70), (190, 180, 140), (236, 230, 200))), facepaint(b, m, sk, rgb(40, 34, 36), rgb(120, 110, 112)))), (CLOTH, np.where(b.z > HP.z + 0.05, mix(br, gd, scroll(b, 11.0) * 0.5 * (b.ax > 0.4)), fr)), (CLOTH2, gy), (TUNIC, sc), (TRIM, gd), (LEATHER, C3(b, ((26, 18, 12), (72, 52, 38), (126, 98, 76)))), (BONE, C3(b, ((120, 112, 78), (206, 198, 152), (248, 244, 212)))), (GEM, mix(rgb(150, 10, 10), rgb(255, 120, 90), b.g)), (EYE, rgb(255, 214, 70) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM], strength=0.5)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
