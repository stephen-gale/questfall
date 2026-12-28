# The bodies WoW's missing rares needed that nothing of ours had (Steve, 2026-12-28), each from its own large WoW picture (docs/rares.md):
#
#   wrathguard    Vorakem Doomspeaker: a slate-lilac demon in green plate, a tall blade standing on his helm, long blades of shoulders, two pale swords, a tail
#   crazedtuskarr       the Crazed Indu'le Survivor: a walrus-man, all belly, straw-yellow brows, moustache and beard, two tusks, a cleaver of an axe
#   drakkarigolem the Zul'drak Sentinel: carved purple stone, a great hood of a crest with a skull on its brow, cold eyes, cuffed fists, slab feet
#   voidlord      Voidhunter Yar: a shape of darkness worn like a suit by red plates rimmed in white, the head sunk in the hole of the breast  (the voidwalker's rig)
#   observer      Collidus the Warp-Watcher: a red floating head, one great eye and six round it, a wall of teeth, lapped plates on the crown, hanging feelers  (the spore bat's rig)
#   penguin       King Ping: a tall grey and white penguin, orange beak, rust-red plumes streaming back from the brow  (the tallstrider's rig)
#
#   python scripts/blender/rarefar.py <KayKit Adventurers dir> <out dir> <form>        (MOBS=<models repo>/mobs for the last three)
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oldfiends import *
from oldfiends import FORMS as _F
from citadelfolk import cord
from outhalls import curve_, pipe
from outhalls import facepaint
_F.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
SRC = os.environ.get('MOBS', '')
RIM, GREEN = 65, 66


# ---- On the Adventurers' rig ----
def edged_(m, pts, y0, y1, bone, pid=PLATE, rim=RIM, r=0.02, th=0.75):      # a flat plate of armour, a pale edge all round it
    slab(m, pts, y0, y1, pid, bone, th); y = (y0 + y1) / 2; cord(m, [V((x, y, z)) for x, z in (*pts, pts[0])], r, rim, bone, n=len(pts) * 5 + 1, sides=5)

@form
def wrathguard():
    m = Man(KK, OUT, 'Wrathguard', leg=2.55, spine=1.08, sh=0.42, arm=1.5, w=1.12, ak=0.98, lk=0.95, hk=1.3, fk=1.2, waist=0.72, wide=1.55, digi=0.8, fingers=3, toes=3, bend={'spine': 6, 'chest': 16, 'head': -18}); m.w_ = 1.12; tg, HP, SP, CH, HD = unpack(m)
    def sculpt(hb):
        hb(0, 0.02, 0.04, 0.12, 1.0, 1.1, 1.0); hb(0, -0.09, -0.03, 0.08, 1.0, 1.1, 1.0); hb(0, -0.1, -0.11, 0.055, 1.1, 1.0, 0.8)
    m.head((0, -0.15, 0.09), sculpt, 1.15); hp = m.hp; m.eyes(0.045, 0.02, (0.026, 0.014, 0.012), -0.4)
    # the helm: a cap and cheeks of green, one tall blade standing on the brow, feelers streaming behind
    K.lathe(m.bits, hp(0, 0.02, 0.05), V((0, 0.12, 1)), [(0, 0.15), (0, 0.17), (0.06, 0.165), (0.13, 0.1), (0.15, 0.0)], PLATE, 'head', sides=14)
    H = m.HC; edged_(m, [(H.x + a * 1.1, H.z + c * 1.1) for a, c in ((-0.1, 0.13), (-0.1, 0.42), (-0.13, 0.72), (-0.02, 0.96), (0.08, 0.72), (0.08, 0.42), (0.1, 0.13), (0, 0.06))], H.y - 0.21, H.y - 0.13, 'head')
    for s in (1, -1):
        edged_(m, [(H.x + a * s, H.z + c) for a, c in ((0.07, 0.13), (0.2, 0.16), (0.19, -0.02), (0.1, -0.22), (0.075, -0.05))][::s], H.y - 0.15, H.y - 0.02, 'head', r=0.014)
        cord(m, [hp(0.06 * s, 0.06, 0.15), hp(0.14 * s, 0.25, 0.34), hp(0.24 * s, 0.5, 0.3), hp(0.3 * s, 0.68, 0.12)], lambda t: 0.032 * (1 - 0.7 * t), BONE, 'head', n=12, sides=6)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.05), (0.26, 0.28, 0.14), PLATE, 0.4, 0.6, bone='chest')
        # three long blades a shoulder, fanned from straight out to steeply up
        for i, (ang, L, y) in enumerate(((0.42, 0.95, 0.12), (0.02, 0.85, -0.04), (-0.5, 0.66, -0.2))):
            c, n = math.cos(ang), math.sin(ang); P = [(0.0, -0.1), (L * 0.5, -0.2), (L * 0.98, -0.26), (L * 0.9, -0.02), (L * 0.5, 0.1), (0.0, 0.14)]; edged_(m, [(u.x + s * (0.02 + a * c - b * n), u.z + 0.12 + a * n + b * c) for a, b in P][::s], u.y + y - 0.03, u.y + y + 0.03, 'chest', r=0.017)
        m.cuff(f'lowerarm.{x}', 0.05, 0.95, 0.06, 0.05, PLATE, sides=11); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.055, 0.045, 0.025, RIM, f'lowerarm.{x}', sides=11) for t in (0.08, 0.5, 0.92)]
        m.cuff(f'upperleg.{x}', 0.45, 1.0, 0.03, 0.05, PLATE, sides=11); m.cuff(f'lowerleg.{x}', 0.15, 0.95, 0.045, 0.06, PLATE, sides=11); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.055, 0.045, 0.025, RIM, f'lowerleg.{x}', sides=11) for t in (0.18, 0.92)]
        k = bh(f'lowerleg.{x}'); [edged_(m, [(k.x + s * a, k.z + c) for a, c in ((-0.09, -0.08), (0.12, -0.1), (0.24, 0.1), (0.3, 0.34), (0.1, 0.16), (-0.08, 0.1))][::s], k.y - 0.24, k.y - 0.17, f'lowerleg.{x}', r=0.014)]
    # breast bare, a harness of green over the collar, a belt with a pointed apron
    for s in (1, -1): cord(m, [HD + V((0.22 * s, 0.08, -0.03)), (m.front(0.2 * s, CH.z + 0.06) or CH) + V((0, -0.03, 0)), (m.front(0.13 * s, CH.z - 0.14) or CH) + V((0, -0.03, 0))], lambda t: 0.1 * (1 - 0.6 * t), PLATE, 'chest', n=10, sides=7, flat=0.45)
    m.belt(0.06, 0.13, PLATE, th=0.05); f = m.front(0, HP.z + 0.1) or HP; edged_(m, [(-0.15, HP.z + 0.08), (-0.12, HP.z - 0.25), (0, HP.z - 0.42), (0.12, HP.z - 0.25), (0.15, HP.z + 0.08)], f.y - 0.1, f.y - 0.05, 'hips', r=0.014)
    P = [HP + V((0, 0.12, 0.02)), HP + V((0, 0.42, -0.18)), HP + V((0, 0.85, -0.42)), HP + V((0, 1.25, -0.42)), HP + V((0, 1.55, -0.22))]; cord(m, P, lambda t: 0.13 * (1 - 0.72 * t), LEGS, 'hips', n=20, sides=9); [tg(P[3] + V((0.0, 0.1, 0.02)), (0.35 * s, 1, 0.55), 0.62, 0.1, PLATE, 'hips', flat=0.35, rings=6) for s in (1, -1)]
    m.claws(0.16, 0.045, n=3, spread=0.11); m.toeclaws(0.17, 0.06)
    for sd in ('r', 'l'):      # the swords: ribbed blades of pale violet, each with an arrow's head
        hl = m.staff(-0.22, 0.12, 0.03, LEATHER, sd); m.blade(hl, [(-0.17, 0.17, 0.1), (-0.12, 0.12, 0.19)], GLOW, side=sd, th=0.05); m.blade(hl, [(-0.1, 0.1, 0.16), (-0.09, 0.09, 0.5), (-0.08, 0.08, 1.0)], METAL, side=sd, th=0.03); m.blade(hl, [(-0.2, 0.2, 0.98), (-0.09, 0.09, 1.14), (-0.005, 0.005, 1.36)], METAL, side=sd, th=0.035); m.ball(hl(0, 0.14, 0), (0.05, 0.05, 0.05), GLOW, f'hand.{sd}', g=1)
    def paint(b):
        T = ((48, 44, 86), (112, 108, 160), (184, 182, 224)); sk = muscle(b, m, C3(b, T, 4.0), rgb(*T[0]), 0.6); rune = ss(0.55, 0.75, np.sin(b.z * 34 + 2 * np.sin(b.x * 21)) * np.sin(b.x * 30 + b.z * 9)); gr = C3(b, ((8, 42, 32), (30, 104, 74), (84, 170, 126)), 3.0); gr = mix(gr, rgb(130, 206, 160) * b.occ, rune * 0.2)
        return b.layer(sk, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(20, 18, 44), rgb(40, 30, 70))), (PLATE, gr), (RIM, MT(b, (96, 140, 120), (220, 244, 226))), (BONE, b.horn(rgb(80, 74, 110), rgb(150, 144, 176), rgb(214, 210, 226))), (CLAW, b.horn(rgb(40, 36, 60), rgb(110, 104, 140), rgb(200, 196, 220))), (LEATHER, C3(b, ((40, 26, 60), (92, 66, 130), (150, 124, 186)))), (METAL, mix(MT(b, (110, 96, 160), (236, 230, 255)), rgb(120, 90, 180), ss(0.5, 0.8, np.sin((b.x + b.y + b.z) * 60)) * 0.4)), (GLOW, mix(rgb(120, 60, 190), rgb(220, 170, 255), b.g)), (EYE, one_(b, 255, 240, 140))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.6)

@form
def crazedtuskarr():
    m = Man(KK, OUT, 'Crazedtuskarr', leg=1.3, sh=0.42, arm=1.35, w=1.4, ak=1.4, lk=1.3, hk=1.35, fk=1.6, belly=1.75, hump=1.3, wide=1.4, fingers=3, toes=3, bend={'spine': 6, 'chest': 14, 'head': -16}); m.w_ = 1.4; tg, HP, SP, CH, HD = unpack(m)
    def sculpt(hb):      # a walrus's: a broad low skull running straight into the shoulders, two swollen cheeks of muzzle
        hb(0, 0.04, 0.03, 0.16, 1.05, 1.1, 0.9); hb(0, -0.1, -0.03, 0.12, 1.1, 1.0, 0.9); hb(0, -0.2, 0.02, 0.05, 1.3, 1, 0.8)
        for s in (1, -1): hb(0.075 * s, -0.19, -0.07, 0.085, 0.95, 1.0, 1.05)
        hb(0, -0.13, -0.16, 0.08, 1.2, 1, 0.8)
    m.head((0, -0.2, 0.06), sculpt, 1.25); hp = m.hp; m.eyes(0.08, 0.045, (0.02, 0.012, 0.016), -0.2); m.ball(hp(0, -0.25, 0.035), (0.055, 0.03, 0.034), MOUTH, 'head', g=0.3)
    for s in (1, -1):
        cord(m, [hp(0.085 * s, -0.24, -0.12), hp(0.115 * s, -0.31, -0.27), hp(0.11 * s, -0.32, -0.42), hp(0.09 * s, -0.28, -0.54)], lambda t: 0.046 * (1 - 0.8 * t ** 2), TOOTH, 'head', n=12, sides=8)
        [tg(hp((0.03 + 0.02 * k) * s, -0.2 + 0.02 * k, 0.09), (1 * s, -0.45 + 0.13 * k, 0.6 - 0.22 * k), 0.46 - 0.03 * k, 0.06, HAIR, part=m.hair, flat=0.5, rings=7, bend=V((0, 0, -1)), bendk=1.7) for k in range(4)]      # brows like thatch
        [tg(hp((0.035 + 0.032 * k) * s, -0.275 + 0.022 * k, -0.045), (0.75 * s + 0.12 * k * s, -0.3, -0.7), 0.5 - 0.04 * k, 0.06, HAIR, part=m.hair, flat=0.5, rings=7, bend=V((0.1 * s, 0.1, -1)), bendk=0.8) for k in range(5)]      # the moustache
    [tg(hp(0.032 * j, -0.21, -0.2), (0.06 * j, -0.15, -1), 0.62 - 0.1 * abs(j), 0.075, HAIR, part=m.hair, flat=0.6, rings=7, bend=V((0, 0.2, -1)), bendk=0.3) for j in (-1.5, -0.5, 0.5, 1.5)]
    [tg(hp(0.05 * j, 0.0 + 0.04 * i, 0.17), (0.7 * j, 0.6 - 0.9 * (i == 0), 0.5), 0.26, 0.055, HAIR, part=m.hair, flat=0.5, rings=5, bend=V((0, 0, -1)), bendk=1.2) for i in range(3) for j in (-1, 0, 1)]
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.1, 0.95, 0.035, 0.04, LEATHER, th=0.03); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.035, 0.035, 0.018, STRAP2, f'lowerarm.{x}', sides=13) for t in (0.14, 0.5, 0.9)]; ring(m.bits, *m.on(f'lowerleg.{x}', 0.7)[:2], m.on(f'lowerleg.{x}', 0.7)[2] + 0.03, 0.13, 0.04, LEATHER, f'lowerleg.{x}', sides=13)
    m.belt(0.06, 0.1, LEATHER, th=0.05); [N.panel(m.bits, [p + q * (0.04 + 0.1 * t) + V((0, 0, 0.06 - 0.3 * t)) for t in np.linspace(0, 1, 6)], 0.3 if i else 0.28, 0.03, CLOTH, 'hips', taper=0.25) for i, a in enumerate((math.pi, 0)) for p, q in (m.at(a, HP.z + 0.05),) if p]; [tg(p + q * 0.12 + V((0, 0, -0.2)), (q.x * 0.2, q.y * 0.2, -1), 0.15, 0.06, FUR, 'hips', flat=0.5, rings=3) for a in np.linspace(-0.5, 0.5, 7) for p, q in (m.at(a, HP.z + 0.05),) if p]
    # on his back: a roll of hides, a carved post standing up out of it
    c = CH + V((0, 0.5, 0.02)); K.lathe(m.bits, c - V((0.42, 0, 0)), V((1, 0, 0)), [(0, 0.0), (0, 0.17), (0.1, 0.19), (0.74, 0.19), (0.84, 0.17), (0.84, 0.0)], LEATHER, 'chest', sides=12); [ring(m.bits, c + V((q, 0, 0)), V((1, 0, 0)), 0.19, 0.06, 0.025, STRAP2, 'chest', sides=12) for q in (-0.22, 0.22)]; cord(m, [c + V((0.3, 0.04, -0.35)), c + V((0.34, 0.06, 0.4)), c + V((0.4, 0.08, 1.0))], lambda t: 0.06 * (1 - 0.6 * t), BONE, 'chest', n=8, sides=7)
    m.toeclaws(0.12, 0.05)
    hl = m.staff(-0.3, 0.72, 0.035, LEATHER); y = hl(0, 1, 0) - hl(0, 0, 0); m.blade(hl, [(0.02, 0.18, 0.3), (0.02, 0.4, 0.24), (0.02, 0.44, 0.4), (0.02, 0.42, 0.62), (0.02, 0.46, 0.8), (0.02, 0.16, 0.7)], METAL, th=0.05); m.blade(hl, [(-0.26, 0.02, 0.44), (-0.28, 0.02, 0.52), (-0.24, 0.02, 0.6)], METAL, th=0.05); tg(hl(0, 0.7, 0), y, 0.24, 0.07, METAL, 'hand.r', rings=4); [ring(m.bits, hl(0, q, 0), y, 0.037, 0.07, 0.02, FUR, 'hand.r', sides=9) for q in (-0.24, 0.1, 0.2)]
    def paint(b):
        T = ((34, 42, 58), (78, 92, 118), (138, 154, 178)); sk = muscle(b, m, C3(b, T, 4.0), rgb(*T[0]), 0.4); straw = C3(b, ((150, 130, 70), (214, 200, 140), (244, 236, 190)), 3.0); z = b.z - SP.z; on = (b.y < 0) * (b.ax < 0.42) * (b.z < CH.z) * (b.z > HP.z)
        sk = mix(sk, straw, on * np.maximum(ss(0.045, 0.03, np.abs(z - 0.2 - 0.25 * b.ax)), np.maximum(ss(0.04, 0.025, np.abs(z - 0.04 - 0.12 * b.ax)), ss(0.05, 0.03, np.abs(z + 0.12))))); hd = mix(sk, rgb(170, 180, 190) * b.occ, ss(0.0, -0.2, b.z - m.HC.z) * 0.35)
        return b.layer(sk, ((LEGS, sk), (HEAD, hd), (HAIR, HR3(b, ((130, 104, 30), (222, 194, 90), (252, 238, 164)))), (TOOTH, IV(b)), (LEATHER, C3(b, ((44, 26, 14), (100, 66, 42), (156, 114, 80)))), (STRAP2, C3(b, ((90, 74, 46), (160, 138, 94), (214, 196, 150)))), (CLOTH, C3(b, ((38, 40, 16), (88, 90, 44), (138, 138, 84)))), (FUR, HR3(b, ((130, 122, 104), (206, 198, 178), (246, 242, 230)))), (BONE, mix(C3(b, ((96, 80, 40), (180, 158, 96), (230, 212, 150))), rgb(110, 60, 30), ss(0.6, 0.8, np.sin(b.z * 40)) * 0.6)), (CLAW, b.horn(rgb(30, 28, 30), rgb(80, 76, 80), rgb(150, 146, 150))), (METAL, mix(MT(b, (60, 78, 92), (180, 204, 216)), rgb(50, 66, 80), ss(0.4, 0.8, np.sin(b.x * 40) * np.sin(b.z * 44)) * 0.5)), (MOUTH, one_(b, 34, 28, 34)), (EYE, one_(b, 30, 26, 24))))
    m.paint(FORM, paint, glow=[], strength=0)
STRAP2 = 67

@form
def drakkarigolem():
    m = Man(KK, OUT, 'Drakkarigolem', leg=1.35, sh=0.45, arm=1.25, w=1.2, ak=1.15, lk=1.05, hk=1.25, fk=1.0, wide=1.45, waist=0.9, toes=0, bend={'spine': 3, 'chest': 6, 'head': -8}); m.w_ = 1.2; tg, HP, SP, CH, HD = unpack(m)
    def sculpt(hb):
        hb(0, 0.0, 0.0, 0.17, 1.0, 0.95, 1.25, stiff=5); hb(0, -0.08, -0.08, 0.13, 1.1, 1, 1.0, stiff=5)
    m.head((0, -0.14, 0.04), sculpt, 1.25, ratio=0.09); hp = m.hp; H = m.HC
    # the face: two square lamps of eyes under one brow, a long nose, a lit mouth between four tusks
    for s in (1, -1):
        y = H.y - 0.25; slab(m, [(H.x + s * a, H.z + c) for a, c in ((0.035, 0.02), (0.15, 0.02), (0.15, 0.085), (0.035, 0.085))][::s], y - 0.03, y + 0.05, EYE, 'head', 1.0)
        slab(m, [(H.x + s * a, H.z + c) for a, c in ((0.1, 0.0), (0.19, 0.0), (0.18, -0.3), (0.12, -0.3))][::s], H.y - 0.29, H.y - 0.1, PELT, 'head', 0.85)
    slab(m, [(H.x + a, H.z + c) for a, c in ((-0.21, 0.1), (0.21, 0.1), (0.17, 0.19), (-0.17, 0.19))], H.y - 0.33, H.y - 0.1, PLATE, 'head', 0.9); slab(m, [(H.x + a, H.z + c) for a, c in ((-0.035, 0.1), (0.035, 0.1), (0.06, -0.1), (-0.06, -0.1))], H.y - 0.34, H.y - 0.15, PLATE, 'head', 0.8); slab(m, [(H.x + a, H.z + c) for a, c in ((-0.06, -0.16), (0.06, -0.16), (0.05, -0.24), (-0.05, -0.24))], H.y - 0.25, H.y - 0.1, EYE, 'head', 1.0); slab(m, [(H.x + a, H.z + c) for a, c in ((-0.17, -0.28), (0.17, -0.28), (0.12, -0.36), (-0.12, -0.36))], H.y - 0.3, H.y - 0.05, PLATE, 'head', 0.9)
    # the skull on the brow, the hood behind it: ribbed stone running from the shoulders to a peak
    slab(m, [(H.x + a, H.z + z) for a, z in ((-0.33, 0.1), (0.33, 0.1), (0.29, 0.42), (0.14, 0.62), (0, 0.7), (-0.14, 0.62), (-0.29, 0.42))], H.y - 0.16, H.y + 0.08, PLATE, 'head', 0.95); c = V((H.x, H.y - 0.17, H.z + 0.36)); m.ball(c, (0.11, 0.06, 0.1), RIM, 'head', g=0.9); [m.ball(c + V((0.042 * s, -0.052, 0.01)), (0.03, 0.02, 0.032), MOUTH, 'head', g=0) for s in (1, -1)]; [slab(m, [(c.x + 0.03 * i - 0.012, c.z - 0.16), (c.x + 0.03 * i + 0.012, c.z - 0.16), (c.x + 0.03 * i + 0.012, c.z - 0.08), (c.x + 0.03 * i - 0.012, c.z - 0.08)], c.y - 0.05, c.y + 0.02, RIM, 'head', 0.9) for i in (-1, 0, 1)]
    A = np.linspace(-1.8, 1.8, 15); r0, r1 = (lambda a: 0.3 * (1 + 0.75 * math.cos(a) ** 3 * (math.cos(a) > 0))), (lambda a: 0.5 * (1 + 0.75 * math.cos(a) ** 3 * (math.cos(a) > 0)))
    for i, (a, b_) in enumerate(zip(A, A[1:])):
        pt = lambda q, r: (H.x + math.sin(q) * r(q), H.z + 0.08 + math.cos(q) * r(q)); P = [pt(a + 0.012, r0), pt(b_ - 0.012, r0), pt(b_ - 0.02, r1), pt((a + b_) / 2, lambda q: r1(q) * 1.04), pt(a + 0.02, r1)]; slab(m, P, H.y - 0.12 + 0.02 * (i % 2), H.y + 0.14, HOOF if i % 2 else PELT, 'head', 0.9)
    cord(m, [V((H.x + math.sin(q) * r0(q), H.y - 0.13, H.z + 0.08 + math.cos(q) * r0(q))) for q in A], 0.05, PLATE, 'head', n=30, sides=6)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); edged_(m, [(u.x + s * a, u.z + c) for a, c in ((-0.34, -0.1), (-0.26, 0.24), (0.02, 0.3), (0.36, 0.08), (0.34, -0.14), (0.0, 0.02))][::s], u.y - 0.32, u.y + 0.3, 'chest', PELT, PLATE, 0.045, 0.95); [m.ball(u + V((s * (-0.16 + 0.14 * k), -0.34, 0.13 - 0.05 * k)), (0.05, 0.02, 0.05), RIM, 'chest', g=1, seg=8, rings=5) for k in range(4)]
        m.cuff(f'lowerarm.{x}', -0.1, 1.05, 0.05, 0.12, PELT, th=0.05, sides=10)
        for t, o in ((0.05, 0.06), (0.5, 0.08), (1.0, 0.11)): c, d, r = m.on(f'lowerarm.{x}', t); ring(m.bits, c, d, r + o, 0.12, 0.05, PLATE, f'lowerarm.{x}', sides=10)
        c, d, r = m.on(f'lowerarm.{x}', 0.72); [m.ball(c + V((0, math.sin(q) * (r + 0.09), math.cos(q) * (r + 0.09))), (0.05, 0.05, 0.05), RIM, f'lowerarm.{x}', g=1, seg=8, rings=5) for q in np.linspace(0, math.tau, 9)[:-1]]
        f = bh(f'foot.{x}'); fx = f.x; bn = f'foot.{x}'      # the feet: two steps of stone, square, three toes carved on the upper
        slab(m, [(fx - 0.24, 0.0), (fx + 0.24, 0.0), (fx + 0.24, 0.11), (fx - 0.24, 0.11)], f.y - 0.5, f.y + 0.22, PLATE, bn, 0.94); slab(m, [(fx - 0.2, 0.1), (fx + 0.2, 0.1), (fx + 0.17, 0.3), (fx - 0.17, 0.3)], f.y - 0.36, f.y + 0.16, PELT, bn, 0.85); [m.ball((fx + 0.13 * j, f.y - 0.4, 0.17), (0.065, 0.1, 0.07), PELT, f'toes.{x}', g=0.7, seg=8, rings=5) for j in (-1, 0, 1)]
        m.cuff(f'lowerleg.{x}', 0.1, 0.9, 0.05, 0.08, PELT, th=0.05, sides=9)
    m.belt(0.04, 0.17, PLATE, th=0.07); [m.ball(p + q * 0.07, (0.05, 0.05, 0.05), RIM, 'hips', g=1, seg=8, rings=5) for a in np.linspace(-1.4, 1.4, 7) for p, q in (m.at(a, HP.z + 0.12),) if p]; [N.panel(m.bits, [p + q * (0.06 + 0.07 * t) + V((0, 0, 0.05 - 0.32 * t)) for t in np.linspace(0, 1, 4)], 0.27, 0.05, CLOTH, 'hips', taper=0.3) for a in (0, math.pi) for p, q in (m.at(a, HP.z + 0.05),) if p]
    def paint(b):
        pu = C3(b, ((44, 22, 54), (112, 66, 126), (178, 126, 186)), 4.0); br = C3(b, ((44, 34, 36), (102, 82, 82), (156, 134, 128)), 4.0); carve = ss(0.5, 0.7, np.abs(np.sin(b.x * 24)) * np.abs(np.sin(b.z * 22 + 0.6))); pl = pu * (1 - 0.3 * carve); one__ = lambda *c: one_(b, *c)
        return b.layer(br, ((LEGS, br), (HEAD, pu), (PLATE, pl), (PELT, mix(br, pu, 0.18)), (HOOF, mix(br * 0.72, pu, 0.12)), (CLOTH, mix(pu, br, 0.3)), (RIM, C3(b, ((90, 76, 80), (172, 150, 150), (222, 204, 196)), 3.0)), (MOUTH, one__(24, 14, 28)), (EYE, one__(130, 236, 255))))
    m.paint(FORM, paint, glow=[EYE], strength=0.9)


# ---- On the rigs of finished mobs ----
def soften(name, blobs, voxel, ratio, pid=1, res=0.03, bone=None, bones=None, smooth=4):
    mb, o = K.family(name, res); [K.blob(mb, V(b[0]), *b[1:]) for b in blobs]; o = K.to_mesh(o, name, voxel, ratio, smooth)
    for a in o.data.attributes['pid'].data: a.value = pid
    K.rigid(o, bone) if bone else K.soft_weights(o, bones); return o, K.surface([o])
class Rigged:      # enough of a Man for the kit's cords and slabs
    def __init__(m, rig, old, name): m.rig = K.reopen(f'{SRC}/{rig}/{rig}.blend', OUT, f'{name}_Rig', old); m.bits, m.hair, m.parts = Part('bits'), Part('hair'), []; m.w_ = 1.0
    def tg(m, p, d, L, w, pid, bone, part=None, **k): K.tongue(part or m.bits, V(p), V(d), L, w, pid, bone, **{'sides': 6, 'rings': 6, **k})
    def ball(m, c, r, pid, bone, turn=None, g=0.5, seg=12, rings=8): K.ellipsoid(m.bits, V(c), r if isinstance(r, tuple) else (r, r, r), pid, bone, rot=turn, seg=seg, rings=rings, g=g)
    def paint(m, painter, glow=(), strength=0.6): N.finish(FORM, m.parts + [p.build() for p in (m.bits, m.hair) if p.verts], painter, glow=list(glow), strength=strength)

@form
def voidlord():
    m = Rigged('voidwalker', 'Void_Rig', 'Voidlord'); seg = K.seg; tg = m.tg; S = [('l', 1), ('r', -1)]
    B = [((0, 0.02, 1.2), 0.3, 1.25, 0.9, 1.1), ((0, 0.05, 1.45), 0.3, 1.5, 0.9, 0.8), ((0, 0.02, 0.92), 0.2, 1.1, 0.9, 1.2), ((0, 0.03, 0.62), 0.19, 1.15, 1.1, 1.1), ((0, 0.04, 0.35), 0.22, 1.25, 1.2, 0.9), ((0, 0.04, 0.12), 0.27, 1.4, 1.3, 0.5)]
    for x, s in S:
        (a, b_), (c, d), (e, f) = seg(f'upperarm.{x}'), seg(f'lowerarm.{x}'), seg(f'hand.{x}'); B += [(a.lerp(b_, t), 0.15 - 0.03 * t) for t in (0, 0.33, 0.66, 1)] + [(c.lerp(d, t), 0.115 + 0.05 * math.sin(3 * t)) for t in (0.2, 0.45, 0.7, 0.95)] + [(e.lerp(f, 0.5), 0.12)]
    o, bt_ = soften('dark', B, 0.02, 0.12, 1, 0.02, bones=['hips', 'spine', 'chest'] + [f'{n}.{x}' for n in ('upperarm', 'lowerarm', 'hand') for x in 'lr']); m.parts.append(o)
    for x, s in S:      # hands of long hooked fingers
        e, f = seg(f'hand.{x}'); [tg(f + V((0, 0.08 * j, 0)), (s, 0.3 * j, -0.25), 0.36, 0.055, 1, f'hand.{x}', bend=V((0, 0, -1)), bendk=1.1, rings=7) for j in (-1, 0, 1)]; tg(e + V((0.02 * s, -0.1, 0)), (0.4 * s, -1, -0.3), 0.26, 0.05, 1, f'hand.{x}', bend=V((0, 0, -1)), bendk=0.8)
    [tg((0.18 * math.sin(a), 0.05 + 0.16 * math.cos(a), 0.42), (0.75 * math.sin(a), 0.75 * math.cos(a), -1), 0.5, 0.13, 1, 'hips', flat=0.5, rings=6, bend=V((math.sin(a), math.cos(a), 0)), bendk=0.7) for a in np.linspace(0, math.tau, 12)[:-1]]      # smoke spreading at the foot
    [m.ball((0.075 * s, -0.375, 1.17), (0.032, 0.018, 0.032), EYE, 'chest', g=1) for s in (1, -1)]; m.ball((0, -0.21, 1.2), (0.25, 0.16, 0.3), HEAD, 'chest', g=0.4)
    def pl(pts, y0, y1, bone, r=0.032): edged_(m, pts, y0, y1, bone, PLATE, RIM, r, 0.85)
    pl([(-0.27, 1.5), (-0.16, 1.66), (0, 1.73), (0.16, 1.66), (0.27, 1.5), (0.12, 1.53), (0, 1.44), (-0.12, 1.53)], -0.3, 0.2, 'chest'); tg((0, 0.05, 1.62), (0, 0.25, 1), 0.26, 0.09, PLATE, 'chest', flat=0.5); [tg((0.2, 0.05, 1.78), (0.35, 0.1, 1), 0.36, 0.09, PLATE, 'chest', flat=0.35, rings=5)]      # the crown, a shard afloat over it
    pl([(-0.3, 1.18), (-0.33, 0.98), (-0.18, 0.92), (-0.13, 0.72), (0, 0.6), (0.13, 0.72), (0.18, 0.92), (0.33, 0.98), (0.3, 1.18), (0.2, 1.1), (0, 0.93), (-0.2, 1.1)], -0.42, -0.3, 'chest')      # the breastplate's lower half, a chevron
    for x, s in S:
        u = seg(f'upperarm.{x}')[0]
        for (y0, y1, k) in ((-0.32, -0.2, 0.92), (-0.18, 0.18, 1.0), (0.2, 0.32, 0.88)): pl([(u.x + s * (0.06 + a * k), u.z + 0.1 + c * k) for a, c in ((-0.08, 0.02), (-0.06, 0.26), (0.1, 0.32), (0.27, 0.2), (0.4, 0.2), (0.52, 0.44), (0.54, 0.14), (0.47, -0.08), (0.4, -0.26), (0.28, -0.1), (0.16, -0.1), (0.06, -0.16))][::s], u.y + y0, u.y + y1, 'chest', 0.03)
        [tg(u + V((s * 0.34, 0.1 * j, 0.22)), (0.2 * s, 0.2 * j, 1), 0.24, 0.09, PLATE, 'chest', flat=0.5, rings=5, bend=V((-s, 0, 0)), bendk=0.4) for j in (-1, 1)]
    def paint(b):
        dk = mix(rgb(6, 4, 16) * one(b), rgb(40, 26, 110), ss(0.2, 1.0, b.up) * 0.5 + 0.35 * b.noise(4.0, 3, 5) * (b.z < 0.6)); stars = ss(0.8, 0.9, b.noise(38.0, 1, 9)) * (b.z < 0.75); dk = mix(dk, rgb(190, 180, 255), stars); cr = ss(0.04, 0.015, np.abs(np.sin(b.x * 11 + 2.5 * np.sin(b.z * 7)) * 0.5)); rd = C3(b, ((62, 18, 22), (132, 52, 54), (186, 104, 98)), 4.0)
        return b.layer(dk, ((HEAD, mix(rgb(4, 4, 30) * one(b), rgb(24, 24, 150), ss(0.2, 1, b.front))), (PLATE, mix(rd, rgb(50, 14, 18), cr * 0.7)), (RIM, C3(b, ((120, 116, 122), (206, 202, 206), (250, 248, 250)), 3.0)), (EYE, one_(b, 235, 235, 255))))
    m.paint(paint, glow=[EYE], strength=1.0)
def one(b): return np.ones_like(b.pos)

@form
def observer():
    m = Rigged('sporebat', 'Sporebat_Rig', 'Observer'); tg = m.tg
    def hang(eb):      # the wings' bones hung down as the side feelers; the tail's shortened into the hind ones
        for x, s in (('L', 1), ('R', -1)):
            w, t = eb[f'wing.{x}'], eb[f'tip.{x}']; t.use_connect = False; w.head, w.tail = (0.62 * s, -0.05, 2.0), (0.74 * s, -0.1, 1.3); t.head, t.tail = (0.74 * s, -0.1, 1.3), (0.78 * s, -0.22, 0.45)
    N.edit(hang)
    skull = [((0, 0.05, 2.35), 0.55, 1.1, 1.05, 0.95), ((0, -0.2, 2.2), 0.42, 1.15, 1.0, 1.0), ((0, -0.42, 2.42), 0.2, 1.8, 0.8, 0.7)] + [((0.52 * s, 0.05, 2.48), 0.33, 0.95, 1.1, 1.0) for s in (1, -1)] + [((0.42 * s, -0.33, 2.02), 0.17, 1, 1, 1.2) for s in (1, -1)] + [((0, -0.62, 1.94), 0.3, 1.5, 0.9, 0.62, None, True)] + [((0, -0.5, 2.16), 0.13, 3.1, 0.8, 0.6)]
    o, st = soften('skull', skull, 0.03, 0.12, 1, 0.045, bone='hips'); m.parts.append(o)
    o, jt = soften('jaw', [((0, -0.3, 1.72), 0.3, 1.35, 1.0, 0.62), ((0, -0.42, 1.6), 0.2, 1.1, 0.9, 1.0), ((0, -0.52, 1.75), 0.12, 2.9, 0.8, 0.7), ((0, -0.05, 1.8), 0.28, 1.3, 1, 0.8)], 0.028, 0.14, 1, 0.04, bone='head'); m.parts.append(o)
    m.ball((0, -0.28, 1.93), (0.44, 0.26, 0.2), MOUTH, 'hips', g=0)
    for j in range(7):      # teeth like a broken wall, upper and lower
        x = (j - 3) * 0.125; y = -0.66 + 0.9 * x * x; tg((x, y, 2.1), (0.05 * (j % 2 - 0.5), -0.12, -1), 0.25 - 0.03 * (j % 2), 0.062, TOOTH, 'hips', sides=6, rings=4, profile=lambda t: 1 - 0.75 * t ** 2); tg((x * 0.95 + 0.05, y + 0.02, 1.76), (0, -0.1, 1), 0.23 - 0.04 * ((j + 1) % 2), 0.06, TOOTH, 'head', sides=6, rings=4, profile=lambda t: 1 - 0.75 * t ** 2)
    def eye(x, z, r, lid=0.3):
        loc, n = K.hit(st, V((x, -4, z)), V((0, 1, 0))); loc = loc or V((x, -0.6, z)); q = V((0, -1, 0)).rotation_difference(n); m.ball(loc + n * r * 0.1, (r, r * 0.55, r * 0.72), EYE, 'hips', q, 1); m.ball(loc + n * r * 0.5, (r * 0.17, r * 0.3, r * 0.5), NOSE, 'hips', q, 0); cord(m, [loc + n * 0.03 + V((r * 1.2 * math.cos(a), 0.0, r * 0.95 * math.sin(a) + abs(math.cos(a)) * r * lid)) for a in np.linspace(-0.3, math.pi + 0.3, 9)], r * 0.3, HEAD, 'hips', n=17, sides=6)
    eye(0, 2.36, 0.16); [eye(s * x, z, r) for s in (1, -1) for x, z, r in ((0.27, 2.26, 0.075), (0.42, 2.4, 0.08), (0.27, 2.53, 0.07))]
    for i, (y, z, w, h) in enumerate(((-0.5, 2.55, 0.26, 0.24), (-0.34, 2.72, 0.42, 0.3), (-0.05, 2.86, 0.4, 0.3))):      # three lapped plates on the crown, each a chevron, edges up
        for s in (1, -1): slab(m, [(0, z - h * 0.55), (s * w * 0.55, z - h * 0.35), (s * w, z + h * 0.1), (s * w * 0.6, z + h * 0.45), (0, z + h * 0.65)][::s], y - 0.05, y + 0.16, PLATE, 'hips', 0.86)
    for s in (1, -1):
        for p, d, L, w in (((0.72 * s, 0.0, 2.68), (0.5 * s, 0, 1), 0.28, 0.1), ((0.78 * s, 0.0, 2.05), (1 * s, 0.1, 0.2), 0.3, 0.09), ((0.7 * s, 0.35, 2.5), (0.7 * s, 0.7, 0.6), 0.26, 0.09)): tg(p, d, L, w, SPIKE2, 'hips', rings=5, bend=V((0, 0, 1)), bendk=0.4)
        x = 'L' if s > 0 else 'R'; feeler(m, [(0.62 * s, -0.05, 2.0), (0.74 * s, -0.1, 1.3), (0.78 * s, -0.22, 0.45)], 0.13, [f'wing.{x}', f'tip.{x}']); feeler(m, [(0.33 * s, -0.42, 1.65), (0.36 * s, -0.5, 1.1), (0.28 * s, -0.42, 0.3)], 0.11, ['head', 'head']); feeler(m, [(0.4 * s, 0.35, 2.0), (0.5 * s, 0.5, 1.2), (0.46 * s, 0.62, 0.5)], 0.11, ['tail_0', 'tail_1'])
    def paint(b):
        T = ((84, 16, 20), (176, 48, 46), (226, 112, 92)); sk = C3(b, T, 5.0); sk = mix(sk, rgb(120, 26, 30), ss(0.6, 0.8, b.noise(6.0, 2, 4)) * 0.5); tip = b.g
        return b.layer(sk, ((HEAD, sk * 0.86), (FIN, mix(mix(sk, rgb(206, 130, 100), 0.35), rgb(120, 14, 40), ss(0.45, 1, tip))), (PLATE, mix(C3(b, ((70, 40, 50), (146, 100, 104), (206, 166, 160)), 4.0), rgb(90, 40, 50), ss(0.6, 0.9, np.sin(b.ax * 34 + b.z * 16)) * 0.4)), (SPIKE2, mix(sk, rgb(110, 20, 34), tip)), (TOOTH, mix(rgb(150, 116, 40), rgb(244, 226, 140), ss(0.0, 0.7, b.g)) * (0.6 + 0.4 * b.occ)), (MOUTH, one_(b, 40, 6, 14)), (NOSE, one_(b, 40, 30, 60)), (EYE, one_(b, 240, 240, 255))))
    m.paint(paint, glow=[EYE], strength=0.7)
SPIKE2 = 68
def feeler(m, P, r, bones):      # hanging, thick at the root, a point at the end; half to one bone, half to the next
    P = [V(p) for p in P]; pts = [curve_(P, i / 9) for i in range(10)]; pipe(m, pts, lambda t: r * (1 - t) ** 0.75 * (0.8 + 0.5 * math.sin(2.6 * t)) + 0.006, FIN, [bones[0]] * 5 + [bones[1]] * 5, sides=8)

@form
def penguin():
    m = Rigged('strider', 'Strider_Rig', 'Penguin'); tg = m.tg
    J = {'Body': ((0, 0, .5), (0, 0, .8)), 'Hips': ((0, 0, .5), (0, -.02, .7)), 'Back': ((0, 0, .5), (0, .14, .45)), 'Torso': ((0, -.02, .7), (0, -.05, 1.12)), 'Shoulders': ((0, -.05, 1.12), (0, -.08, 1.35)), 'Neck': ((0, -.08, 1.35), (0, -.14, 1.66)), 'Head': ((0, -.14, 1.66), (0, -.5, 1.68)), 'Jaw': ((0, -.2, 1.62), (0, -.5, 1.6)), 'Tail1': ((0, .2, .42), (0, .34, .3)), 'Tail2': ((0, .34, .3), (0, .44, .22)), 'Tail3': ((0, .44, .22), (0, .5, .18)), 'Tail4': ((0, .5, .18), (0, .55, .15)), 'Tail5': ((0, .55, .15), (0, .6, .12))}
    for x, s in (('L', 1), ('R', -1)): J.update({f'BackLeg.{x}': ((.06 * s, 0, .4), (.17 * s, 0, .4)), f'BackUpLeg.{x}': ((.17 * s, 0, .4), (.19 * s, .08, .22)), f'BackLowLeg.{x}': ((.19 * s, .08, .22), (.19 * s, .03, .03)), f'BackFoot.{x}': ((.19 * s, .03, .03), (.19 * s, -.24, .03)), f'FrontLeg.{x}': ((.1 * s, -.02, 1.18), (.3 * s, -.02, 1.18)), f'FrontUpLeg.{x}': ((.3 * s, -.02, 1.18), (.43 * s, 0, .88)), f'FrontLowLeg.{x}': ((.43 * s, 0, .88), (.48 * s, .02, .6)), f'FrontFoot.{x}': ((.48 * s, .02, .6), (.48 * s, .0, .45))})
    def stand_(eb):
        for n in J: eb[n].use_connect = False
        for n, (a, b_) in J.items(): eb[n].head, eb[n].tail = a, b_
    N.edit(stand_)
    o, bt_ = soften('body', [((0, .02, .5), .36, 1.08, 1.0, 1.0), ((0, .0, .78), .35, 1.02, .98, 1.0), ((0, -.03, 1.05), .27, 1.05, 1, 1.05), ((0, -.06, 1.27), .185, 1.05, 1, 1.1), ((0, -.1, 1.47), .15, 1, 1, 1.3), ((0, .28, .38), .16, 1, 1.3, .8)], .022, .13, 1, .03, bones=['Hips', 'Torso', 'Shoulders', 'Neck']); m.parts.append(o)
    o, ht = soften('head', [((0, -.14, 1.66), .13, .95, 1.15, 1.0), ((0, -.24, 1.66), .1, .95, 1.1, .85)], .012, .2, HEAD, .016, bone='Head'); m.parts.append(o)
    pipe(m, [V(p) for p in ((0, -.28, 1.69), (0, -.42, 1.71), (0, -.58, 1.705), (0, -.7, 1.68), (0, -.75, 1.63))], lambda t: .066 * (1 - .75 * t), FIN, 'Head', sides=8); pipe(m, [V(p) for p in ((0, -.27, 1.6), (0, -.42, 1.56), (0, -.6, 1.53))], lambda t: .048 * (1 - .75 * t), FIN, 'Jaw', sides=8); m.ball((0, -.34, 1.632), (.035, .12, .02), MOUTH, 'Jaw', g=0)
    for s in (1, -1):
        m.ball((.098 * s, -.245, 1.7), (.02, .03, .028), EYE, 'Head', g=1); m.ball((.112 * s, -.255, 1.702), (.01, .015, .015), NOSE, 'Head', g=0)
        for k, (z, L) in enumerate(((1.76, .5), (1.74, .56), (1.71, .46))): cord(m, [V((.055 * s, -.27 + .02 * k, z)), V(((.12 + .03 * k) * s, -.1, z + .08 - .05 * k)), V(((.2 + .04 * k) * s, .14, z + .0 - .1 * k)), V(((.25 + .03 * k) * s, .1 + L * .45, z - .25 - .09 * k))], lambda t: .024 * (1 - .3 * t) * (1 + .8 * (t > .85)), CLOTH, 'Head', n=13, sides=6)      # the plumes
        x = 'L' if s > 0 else 'R'; slab_wing(m, s, x)
        P = [seg_(f'BackUpLeg.{x}')[0], seg_(f'BackLowLeg.{x}')[0], seg_(f'BackLowLeg.{x}')[1]]; pipe(m, [P[0], P[1], P[2]], lambda t: .12 - .07 * t, 1, [f'BackUpLeg.{x}', f'BackUpLeg.{x}', f'BackLowLeg.{x}'], sides=8)
        [tg((.19 * s + .02 * j, .04, .05), (.38 * j, -1, 0), .32, .06, FIN, f'BackFoot.{x}', flat=.45, rings=5, profile=lambda t: .8 + .5 * t - .9 * t ** 4) for j in (-1, 0, 1)]; [tg((.19 * s + .13 * j, -.24, .045), (.3 * j, -1, .1), .09, .03, CLAW, f'BackFoot.{x}', rings=3) for j in (-1, 0, 1)]
        cord(m, [V((.14 * s, -.12, 1.5)), V((.16 * s, -.2, 1.28)), V((.07 * s, -.285, 1.12)), V((0, -.32, 1.0))], .022, CLOTH, 'Shoulders', n=11, sides=6)      # his collar, two cords to a tag on the breast
    slab(m, [(-.05, 1.02), (.05, 1.02), (.035, .86), (0, .82), (-.035, .86)], -.38, -.34, CLOTH, 'Torso', .9)
    [tg((.09 * j, .36, .34), (.25 * j, 1, -.45), .3, .07, WING2, 'Tail1', flat=.35, rings=4) for j in (-1, 0, 1)]
    r_ = np.random.default_rng(3)
    for i in range(84):      # feathers shingled over back and breast
        z = .3 + 1.05 * (i / 84); a = i * 2.4; q = V((math.sin(a), math.cos(a), 0)); loc, n = K.hit(bt_, V((0, -.02, z)) + q * 1.2, -q)
        if loc: tg(loc - n * .03, V((0, 0, -1)) + n * .16, .26, .13, WING2 if q.y > -.55 else FUR, min(('Hips', 'Torso', 'Shoulders'), key=lambda k: K.dist_seg(loc, *K.seg(k))), sides=6, rings=4, flat=.3, profile=lambda t: 1 - .85 * t ** 2)
    def paint(b):
        dk = C3(b, ((22, 26, 30), (58, 66, 72), (108, 118, 124)), 5.0); wh = C3(b, ((130, 138, 144), (214, 220, 222), (252, 253, 250)), 5.0); a = np.arctan2(b.ax, -b.y - .02); body = mix(wh, dk, ss(.95, 1.15, a + ss(1.25, 1.45, b.z) * 1.0)); og = C3(b, ((150, 72, 10), (232, 140, 40), (255, 204, 110)), 3.0)
        return b.layer(body, ((HEAD, C3(b, ((40, 56, 62), (96, 120, 126), (156, 180, 184)), 4.0)), (WING2, mix(dk, rgb(120, 130, 138), b.g * .35)), (FUR, wh * (1.0 - .18 * (1 - b.g)[..., None] if b.g.ndim < wh.ndim else 1.0 - .18 * (1 - b.g))), (WING, dk), (FIN, mix(og, rgb(90, 40, 10), ss(.75, 1, b.g) * .4)), (CLOTH, C3(b, ((54, 18, 14), (120, 52, 40), (176, 104, 84)), 3.0)), (MOUTH, one_(b, 110, 26, 20)), (CLAW, one_(b, 40, 34, 32)), (NOSE, one_(b, 14, 12, 14)), (EYE, one_(b, 226, 150, 50))))
    m.paint(paint)
WING2 = 69
def seg_(n): return K.seg(n)
def slab_wing(m, s, x):      # a flipper: long, flat and rounded, grey-blue within
    P = [V((.27 * s, -.02, 1.24)), V((.42 * s, .0, .95)), V((.5 * s, .02, .65)), V((.5 * s, .0, .42))]; vs, fs, gs, bn = [], [], [], []; B = [f'FrontUpLeg.{x}', f'FrontUpLeg.{x}', f'FrontLowLeg.{x}', f'FrontFoot.{x}']
    for i, (p, w) in enumerate(zip(P, (.1, .17, .16, .06))):
        for a, c in ((0, -1), (1, 0), (0, 1), (-1, 0)): vs.append(p + V((.035 * a * s, w * c, 0))); gs.append(i / 3); bn.append(B[i])
    for i in range(3):
        for k in range(4): fs.append((i * 4 + k, i * 4 + (k + 1) % 4, i * 4 + 4 + (k + 1) % 4, i * 4 + 4 + k))
    fs += [(3, 2, 1, 0), (12, 13, 14, 15)]; m.bits.add(vs, fs, WING, gs, bn)


if __name__ == '__main__':
    for f in (sys.argv[-1].split(',') if sys.argv[-1] != 'all' else list(FORMS)): globals().__setitem__('FORM', f); FORMS[f]()
