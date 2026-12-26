# The bosses of the Blood Elves' and Draenei's first zones (templefolk.py's kit, oldtrolls.py's trolls, sunfolk.py's eredar):
#
#   zulmarosh   an Amani chieftain: the forest troll's own body, a red crest, hide at the shoulders, a gold sword as long as he is.
#   darkhan     the traitor of Quel'Thalas: a dead blood elf, blue-grey and white-haired, in a high-collared indigo robe with pale cuffs, a gilt mace.
#   sironas     an eredar on Alythess's body: violet, horns swept back, bare at the waist, a skull for a buckle, a torn skirt, greaves and hooves.
#
#   python scripts/blender/mistbosses.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (The fourth, Sriss'tiz, is a naga's coat: guardian_tints.py.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oldtrolls as T
from oldtrolls import *
import templefolk as F
from sunfolk import tube
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f


@form
def zulmarosh():
    m = Hero(KK, OUT, 'Zulmarosh', 'knight', 'troll', dye=dict(skin=(rgb(52, 92, 30), rgb(206, 226, 150)), hair=(rgb(96, 4, 8), rgb(255, 84, 70))), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = T.unpack(m)
    T.face(m, 1.15, tusk=0.26, ear=0.42, up=0.9); T.crest(m, 0.46, 12, 0.085); T.buckle(m, 0.05, 0.1)
    for s, x in SIDES:
        T.pauldron(m, s, x, HIDE, LEATHER, 1.0); p = m.front(0.2 * s, CH.z + 0.1) or CH
        tube(m, [p + V((-0.02 * s, -0.02, 0.1)), p + V((-0.09 * s, -0.03, -0.1)), (m.front(0.02 * s, HP.z + 0.2) or HP) + V((0, -0.02, 0))], 0.03, LEATHER, 'chest')
        m.cuff(f'lowerarm.{x}', 0.1, 0.95, 0.04, 0.05, LEATHER, th=0.03); T.rings(m, f'lowerarm.{x}', (0.12, 0.92), 0.05, 0.05, 0.022, HIDE, 13); m.cuff(f'upperleg.{x}', 0.0, 0.95, 0.02, 0.04, CLOTH, th=0.03)
    m.toeclaws(0.06, 0.06, 2); hl = m.staff(-0.34, 0.2, 0.034, LEATHER)
    m.blade(hl, [(-0.12, 0.1, 0.2), (-0.16, 0.05, 0.26), (-0.17, 0.05, 0.8), (-0.18, 0.05, 1.35), (-0.05, 0.04, 1.5)], METAL, th=0.045)       # gilt along the back, a rusted edge laid under it, toothed at the end
    m.blade(hl, [(0.03, 0.14, 0.2), (0.02, 0.2, 0.32), (0.02, 0.15, 0.42), (0.02, 0.17, 1.2), (0.02, 0.3, 1.52), (0.02, 0.04, 1.44)], TEAL, th=0.03); m.ball(hl(0, -0.36, 0), (0.05, 0.05, 0.05), METAL, 'hand.r', g=0.8)
    def paint(b):
        sk = T.tskin(b, m, ((52, 92, 30), (122, 168, 78), (206, 226, 150)), (24, 50, 18)); nv = C3(b, ((12, 14, 24), (34, 38, 58), (72, 78, 106)), 3.0)
        return T.pal(b, m, sk, hair=((96, 4, 8), (206, 18, 26), (255, 84, 70)), vest=nv, teal=C3(b, ((74, 24, 8), (158, 66, 26), (220, 126, 66)), 3.0), hide=C3(b, ((66, 50, 34), (140, 116, 84), (204, 184, 148)), 3.0), legs=np.where(b.z < bt('lowerleg.l').z + 0.16, sk, nv), head=T.skull(b, m, sk, rgb(30, 60, 24)), body=T.zones(b, m, sk, sk, nv, 0.0), leather=((52, 18, 10), (122, 52, 32), (178, 96, 66)), metal=((120, 76, 8), (255, 222, 104)))
    m.paint(FORM, paint, glow=[EYE], strength=0.35)


@form
def darkhan():
    m = Hero(KK, OUT, 'Darkhan', 'knight', 'bloodelf', dye=dict(skin=(rgb(52, 74, 92), rgb(170, 194, 206)), hair=(rgb(120, 126, 140), rgb(255, 255, 255)))); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    F.visage(m, 1.05, brow=0.9, jaw=0.95, eye=(0.022, 0.009, 0.012)); hp = m.hp; F.longears(m); F.mane(m, 0.42, 0.06, n=13, a0=0.95, cap=(0.138, 0.152, 0.13))
    N.girdle(m.bits, m.btree, CH.z + 0.02, 0.0, 0.36, 0.026, CLOTH, 'chest', far=0.5); N.girdle(m.bits, m.btree, SP.z + 0.06, 0.0, 0.32, 0.02, CLOTH, 'spine', far=0.5)
    for a in np.linspace(0.75, math.tau - 0.75, 13): tg(HD + V((0.17 * math.sin(a), 0.03 - 0.17 * math.cos(a), -0.12)), (0.5 * math.sin(a), -0.45 * math.cos(a), 1), 0.3 + 0.07 * (math.cos(a) < 0), 0.085, CLOTH, 'chest', flat=0.35, rings=5)       # the collar, stood up behind his head
    F.ring(m.bits, HD + V((0, 0.02, -0.12)), V((0, -0.2, 1)), 0.18, 0.05, 0.03, TRIM, 'chest', sides=16)
    for s, x in SIDES:
        [m.shell(s, x, (0.0 + 0.09 * i, 0, 0.08 - 0.06 * i), (0.17, 0.18, 0.07), CLOTH, 0.3 + 0.3 * i, 0.6) for i in range(2)]; m.cuff(f'upperarm.{x}', 0.2, 1.02, 0.03, 0.04, CLOTH); m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.03, 0.11, CLOTH, sides=16); F.rings(m, f'lowerarm.{x}', (0.94,), 0.1, 0.11, 0.022, TRIM, 16)
    m.skirt(HP.z + 0.16, 0.03, 0.25, 0.52, CLOTH, wave=0.035, folds=9, legs=0.5, n=28, rows=7); m.belt(0.15, 0.1, LEATHER, th=0.03); f = m.front(0, HP.z + 0.16) or HP; m.ball(f + V((0, -0.05, 0)), (0.05, 0.022, 0.045), METAL, 'hips', g=1)
    N.panel(m.bits, [f + V((0, -0.05 - 0.15 * t, -0.03 - (HP.z + 0.02) * t)) for t in np.linspace(0, 1, 7)], 0.12, 0.018, TRIM, 'hips', taper=-0.15)
    N.panel(m.bits, [(m.front(0, z) or CH) + V((0, -0.035, 0)) for z in np.linspace(CH.z + 0.18, HP.z + 0.2, 6)], 0.05, 0.02, TRIM, 'chest')
    hl = m.staff(-0.36, 0.62, 0.028, LEATHER); [m.ball(hl(0, t, 0), (0.045, 0.045, 0.03), METAL, 'hand.r', g=0.8) for t in (-0.36, 0.12, 0.58)]       # the mace: a black haft, gilt flanges, a spear's point
    m.blade(hl, [(-0.04, 0.04, 0.58), (-0.15, 0.15, 0.66), (-0.12, 0.12, 0.78), (-0.05, 0.05, 0.84), (-0.06, 0.06, 0.92), (0, 0, 1.14)], METAL, th=0.05); [tg(hl(0.0, 0.7, 0.04 * s), (0.1 * s, 0.2, 0.4 * s), 0.16, 0.05, METAL, 'hand.r', flat=0.5) for s in (1, -1)]
    def paint(b):
        sk = C3(b, ((52, 74, 92), (118, 146, 164), (170, 194, 206)), 6.0); ind = C3(b, ((16, 16, 38), (46, 48, 88), (92, 96, 142)), 3.0); pale = C3(b, ((96, 98, 112), (178, 180, 190), (232, 232, 236)), 3.0)
        a = np.arctan2(b.x, -b.y); cl = mix(ind, pale, ss(0.1, 0.075, b.z) * (b.z < HP.z) * 0.9); cl = mix(cl, ind * 0.7, 0.5 * ss(0.3, 0.9, np.sin(a * 18)) * (b.z < HP.z))
        return b.layer(np.where(b.z > HD.z - 0.03, sk, ind), ((LEGS, ind), (HEAD, F.facepaint(b, m, sk, rgb(200, 206, 214), rgb(80, 96, 116))), (HAIR, F.HR3(b, ((120, 126, 140), (214, 218, 226), (255, 255, 255)))), (CLOTH, cl), (TRIM, pale), (LEATHER, C3(b, ((10, 10, 16), (36, 34, 44), (78, 74, 90)))), (METAL, F.MT(b, (110, 70, 8), (255, 220, 100))), (EYE, rgb(130, 236, 255) * F.one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.7)


@form
def sironas():
    m = F.Man(KK, OUT, 'Sironas', leg=3.5, sh=0.27, arm=1.45, w=0.88, ak=0.72, lk=0.7, hk=0.95, fk=0.6, waist=0.76, female=True, more=F.trunk, toes=0, fingers=3, wide=1.15, digi=0.7, bend={'chest': 4, 'head': -4}, body_ratio=0.1); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    F.visage(m, 1.12, female=True, brow=0.5, jaw=0.78, eye=(0.024, 0.01, 0.013)); hp = m.hp; F.mane(m, 0.4, 0.06, n=12, a0=1.2, cap=(0.138, 0.152, 0.148)); m.ball(hp(0, 0.05, 0.2), (0.1, 0.12, 0.09), HAIR, 'head', g=0.7)
    for s in (1, -1):       # two horns, laid back over the hair and turned up at the tips
        tube(m, [hp(0.08 * s, -0.08, 0.15), hp(0.13 * s, 0.03, 0.28), hp(0.17 * s, 0.2, 0.3), hp(0.2 * s, 0.34, 0.42)], lambda t: 0.052 * (1 - 0.9 * t ** 1.3) * (1 + 0.07 * math.sin(60 * t)), CLAW, 'head'); tg(hp(0.13 * s, 0.0, 0.02), (0.9 * s, 0.35, 0.3), 0.24, 0.05, HEAD, flat=0.4)
    F.ring(m.bits, HD + V((0, 0.02, -0.03)), m.up, 0.105, 0.06, 0.03, CLOTH, 'chest', sides=14)
    N.girdle(m.bits, m.btree, CH.z + 0.03, 0.0, 0.2, 0.028, CLOTH, 'chest', far=0.5); f = m.front(0, CH.z - 0.04) or CH; N.panel(m.bits, [f + V((0, -0.05 - 0.02 * t, -0.24 * t)) for t in np.linspace(0, 1, 4)], 0.07, 0.016, CLOTH, 'chest', taper=0.6)
    for s, x in SIDES:
        q = m.front(0.12 * s, CH.z + 0.06) or CH; tube(m, [q + V((0, -0.035, -0.06)), q + V((0.05 * s, -0.04, 0.05)), q + V((0.02 * s, 0.0, 0.17))], lambda t: 0.024 * (1 - 0.5 * t), TRIM, 'chest')
        m.cuff(f'lowerarm.{x}', 0.35, 0.95, 0.02, 0.035, CLOTH); [tg(m.on(f'lowerarm.{x}', t)[0] + V((0, 0.02, m.on(f'lowerarm.{x}', t)[2])), (-0.6 * s, 0.3, 1), 0.24, 0.05, CLAW, f'lowerarm.{x}', flat=0.4) for t in (0.45, 0.75)]
        m.cuff(f'upperleg.{x}', 0.55, 0.68, 0.02, 0.025, CLOTH, sides=14); [tg(m.on(f'upperleg.{x}', 0.6)[0] + V((0.13 * s, 0.03 * k, 0)), (1 * s, 0.4 * k, 0.4), 0.18, 0.045, CLAW, f'upperleg.{x}', flat=0.4) for k in (0, 1)]
        m.cuff(f'lowerleg.{x}', 0.2, 0.95, 0.035, 0.07, PLATE); F.rings(m, f'lowerleg.{x}', (0.22, 0.6, 0.93), 0.055, 0.035, 0.018, TRIM); c, d, r = m.on(f'lowerleg.{x}', 0.2); tg(c + V((0, -r - 0.04, -0.06)), (0.1 * s, -0.25, 1), 0.3, 0.075, PLATE, f'lowerleg.{x}', flat=0.4)
    F.hooves(m, 1.15)
    m.belt(0.1, 0.1, LEATHER, th=0.04); f = m.front(0, HP.z + 0.08) or HP       # the skull at her belt
    m.ball(f + V((0, -0.06, 0.02)), (0.095, 0.05, 0.085), BONE, 'hips', g=0.8, seg=12); m.ball(f + V((0, -0.065, -0.065)), (0.055, 0.04, 0.04), BONE, 'hips', g=0.6); [m.ball(f + V((0.038 * s, -0.103, 0.015)), (0.024, 0.014, 0.024), MOUTH, 'hips', g=0) for s in (1, -1)]
    m.skirt(HP.z + 0.08, HP.z - 0.3, 0.22, 0.33, TUNIC, wave=0.05, folds=9, legs=0.85, rows=5)
    for a, L in ((0, 0.8), (math.pi, 0.7)): c, q = m.at(a, HP.z + 0.03); c = c or HP; N.panel(m.bits, [c + q * (0.09 + 0.09 * t) + V((0, 0, -0.03 - L * t)) for t in np.linspace(0, 1, 6)], 0.13, 0.02, CLOTH, 'hips', taper=0.45)
    def paint(b):
        sk = C3(b, ((40, 22, 72), (112, 80, 160), (176, 144, 212)), 6.0); dk = C3(b, ((14, 10, 26), (44, 34, 70), (92, 78, 128))); pl = F.MT(b, (40, 30, 62), (150, 134, 186)); net = np.minimum(np.abs(np.mod((b.x + b.z) * 14, 1) - 0.5), np.abs(np.mod((b.x - b.z) * 14, 1) - 0.5)); lg = mix(sk, dk, ss(0.09, 0.04, net) * (b.z < HP.z * 0.72) * 0.8)
        return b.layer(sk, ((LEGS, lg), (HEAD, F.facepaint(b, m, sk, rgb(40, 24, 60), rgb(96, 40, 120))), (HAIR, F.HR3(b, ((20, 10, 34), (62, 40, 92), (124, 96, 160)))), (CLOTH, dk), (TUNIC, mix(dk, rgb(72, 46, 118), 0.4 * b.g)), (LEATHER, dk * 0.9), (PLATE, pl), (TRIM, mix(pl, rgb(206, 196, 226), 0.4)), (CLAW, C3(b, ((22, 14, 34), (74, 58, 96), (140, 124, 160)))), (BONE, C3(b, ((110, 92, 76), (206, 190, 164), (250, 240, 218)))), (EYE, rgb(170, 255, 90) * F.one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.8)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
