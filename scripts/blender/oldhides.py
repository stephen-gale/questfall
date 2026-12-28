# More of the old world's folk made again to WoW's own proportions (Steve, 2026-12-23; see oldbeasts.py, whose fur and teeth these use).
#
#   tauren          Grimtotem Brute: black hide, a white painted face, a black mane, horns out to the side, buckled breeches, a stone maul
#   taurencaster    Grimtotem Geomancer: a banded violet robe, a red panel of triangles, pale horns, a red-tipped wand
#   quilboar        Razormane Hunter: grey hide, a great fan of black quills, thorns bound at the wrist, dark breeches, a cleaver
#   earthcaller     Razormane Geomancer: violet-grey, a black robe worked in gold, a smouldering stone
#   ogre            Dustbelcher / Boulderfist Brute: tall, a great belly, one horn, banded bracers and loincloth, painted arms
#   ogremage        Boulderfist Magus: two heads, the same folk
#   rareogre        Foulbelly: a warlord, ringed steel plates chained over breast and belly, gilt points to his shoulders, a helm
#                   with three thin horns, dark breeches and boots, fur at elbow, wrist and knee, a cleaver toothed behind
#   rareogrelord    Kovork, Omgorn: a lord, a fitted breastplate, one great swept shoulder rimmed in bone, bone-bound bracers,
#                   loincloth and greaves, bare feet, a hammer (both only a rare's; again 2026-12-26 beside large pictures)
#   rareogresage    Mogor, Mugdorg, Fingrom (named villains): two heads, one hooded, the cloth over that shoulder and across to the hip, a long panel hung before him, bone and banded bracers
#   moonkin         Moonkin: a dark mantle hung with charms, long-feathered arms, a white belly, antlers. Coat: owlbeast
#   moonkincaster   Moonkin Oracle: teal and blue, green charms, a light in each hand
#   moonkin_nightelf, moonkin_tauren   a player Druid's Moonkin Form (the Faction Champions'): antlers or a bull's horns, silver charms
#   murloc          Murloc Forager: green, red hands, feet and spines, down on its knuckles, a spear
#   tideseer        Murloc Oracle: blue, yellow spines, green hands, a shell-topped staff
#
#   python scripts/blender/oldhides.py <KayKit Adventurers dir> <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oldbeasts import *
from oldbeasts import FORMS as _C, one_, IV, teeth, locks, backline, spots, make, pal, unpack, muscle, coated, tailbones, NOSE, TOOTH, STONE, QUILL_, GEAR
from outhalls import hooves
from herokit import Hero
_C.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
COVER, CHARM, SPINE = 50, 51, 52
def skirt_(m, r1, dz=0.1, r0=0.25, z1=0.05, ry=0.95, pid=CLOTH, **q): m.skirt(m.HP.z + dz, z1, r0, r1, pid, n=30, rows=8, ry=ry, **{'wave': 0.03, 'folds': 7, 'legs': 0.7, **q})


# ---- Tauren ----
TA = dict(leg=2.55, spine=1.12, sh=0.5, arm=1.85, w=1.32, ak=1.32, lk=1.12, hk=1.55, fk=1.0, waist=0.82, toes=0, fingers=3, wide=1.65, digi=0.7, hump=1.7, bend={'spine': 9, 'chest': 24, 'head': -26})
def bull(m, k, horn, horns):
    def sculpt(hb):
        hb(0, 0.05, 0.07, 0.13, 1.05, 1.05, 1.0); hb(0, -0.05, 0.0, 0.1, 1.05, 1.1, 1.1); hb(0, -0.13, -0.085, 0.084, 0.98, 1.15, 1.0); hb(0, -0.19, -0.13, 0.078, 1.2, 0.95, 0.85); hb(0, -0.11, -0.185, 0.058, 1.05, 1.2, 0.6)
        for s in (1, -1): hb(0.07 * s, -0.075, 0.075, 0.04, 1.2, 0.95, 0.7); hb(0.07 * s, -0.12, 0.035, 0.024, neg=True); hb(0.045 * s, -0.235, -0.12, 0.036)
    m.head((0, -0.28, 0.0), sculpt, k, ratio=0.22, smooth=2); hp = m.hp; m.eyes(0.066, 0.04, (0.018, 0.011, 0.013), -0.4); tg = m.tg
    [m.ball(hp(0.046 * s, -0.262, -0.122), tuple(q * k for q in (0.018, 0.012, 0.016)), MOUTH, 'head', g=0) for s in (1, -1)]; m.ball(hp(0, -0.17, -0.168), tuple(q * k for q in (0.07, 0.06, 0.012)), MOUTH, 'head', g=0); teeth(m, 0.06, -0.225, -0.175, 5, 0.022, 0.026, True, 0.5)
    ring(m.bits, hp(0, -0.265, -0.158), V((0, 1, 0.3)), 0.034 * k, 0.014 * k, 0.012 * k, TRIM, 'head', sides=10)
    for s in (1, -1):
        P = [hp(x_ * s, y, z) for x_, y, z in horns]; pipe(m, [curve_(P, i / 23) for i in range(24)], lambda t: 0.062 * k * (1 - 0.88 * t ** 1.4), horn, 'head', sides=9)
        tg(hp(0.12 * s, 0.03, 0.03), (1.0 * s, 0.2, -0.3), 0.19 * k, 0.075 * k, HEAD, flat=0.4, rings=6, profile=lambda t: 0.7 + 0.9 * t - 1.5 * t ** 2.2)
    # the mane: a thick mop from the brow over the nape and hump, locks falling beside the face, a beard under the jaw
    m.ball(hp(0, 0.04, 0.1), tuple(q * k for q in (0.13, 0.14, 0.1)), HAIR, 'head', g=0.2); [tg(hp(0.028 * j, -0.045 + 0.05 * i, 0.185 - 0.01 * abs(j)), (0.32 * j, 0.3 + 0.25 * i, 0.35 - 0.12 * abs(j)), (0.27 + 0.03 * i) * k, 0.055 * k, HAIR, part=m.hair, flat=0.55, rings=6, bend=V((0, 0.15, -1)), bendk=1.1) for i in range(4) for j in (-2.4, -1.2, 0, 1.2, 2.4)]
    [tg(hp(0.115 * s, 0.0 + 0.04 * i, 0.08), (0.35 * s, -0.1 + 0.1 * i, -1), 0.4 * k, 0.05 * k, HAIR, part=m.hair, flat=0.55, rings=6) for s in (1, -1) for i in range(3)]; [tg(hp(0.026 * j, -0.13 + 0.05 * i, -0.215), (0.1 * j, 0.05, -1), (0.17 - 0.02 * abs(j)) * k, 0.045 * k, HAIR, part=m.hair, flat=0.55, rings=5) for i in (0, 1) for j in (-1.5, -0.5, 0.5, 1.5)]
    for i, (p, d) in enumerate(backline(m, 8, 0.0, 0.75)): [tg(p + V((0.06 * j, 0, -0.02)), V((0.3 * j, 0.9, 0.05 - 0.05 * i)), 0.34, 0.11, HAIR, 'chest', part=m.hair, flat=0.5, rings=5, bend=V((0, 0, -1)), bendk=0.8) for j in (-2, -1, 0, 1, 2)]
def tauren_(name, caster):
    m = Hero(KK, OUT, name, 'knight', 'tauren', dye=dict(skin=(rgb(22, 20, 24), rgb(112, 104, 110)), hair=(rgb(12, 10, 12), rgb(84, 78, 86))), bare=not caster); m.w_ = 1.0; m.digi_ = 0; tg, HP, SP, CH, HD = unpack(m)
    bull(m, 1.42, CLAW, ((0.1, 0.02, 0.12), (0.22, 0.02, 0.14), (0.35, -0.02, 0.13), (0.43, -0.1, 0.17), (0.46, -0.17, 0.26)) if caster else ((0.1, 0.03, 0.1), (0.22, 0.04, 0.09), (0.36, 0.0, 0.05), (0.43, -0.1, 0.08), (0.43, -0.2, 0.17)))
    m.claws(0.07, 0.05, n=3, spread=0.14, pid=MOUTH + 40)
    if caster:
        skirt_(m, 0.6, 0.2, 0.32); m.belt(0.16, 0.13, LEATHER, th=0.045); f = m.front(0, HP.z + 0.2) or HP; m.ball(f + V((0, -0.06, 0)), (0.11, 0.03, 0.07), METAL, 'hips', g=0.8); hooves(m, 1.5, HEAD)
        N.panel(m.bits, [V((0, -(0.33 + 0.22 * t) - 0.06, HP.z + 0.12 - 0.5 * t)) for t in np.linspace(0, 1, 7)], 0.26, 0.02, FIN, 'hips', taper=0.12); K.lathe(m.bits, HD + V((0, 0.0, -0.16)), V((0, -0.42, 1)), [(0, 0.35), (0.07, 0.32), (0.13, 0.27), (0.13, 0.22)], TEAL, 'chest', sides=18)
        for s, x in SIDES:
            for t0, t1, o0, o1 in ((0.15, 0.55, 0.03, 0.05), (0.5, 0.95, 0.03, 0.055)): m.cuff(f'upperarm.{x}', t0, t1, o0, o1, CLOTH, th=0.03, sides=14)
            for t0, t1, o0, o1 in ((-0.05, 0.38, 0.035, 0.06), (0.32, 0.72, 0.04, 0.075), (0.66, 1.02, 0.05, 0.11)): m.cuff(f'lowerarm.{x}', t0, t1, o0, o1, CLOTH, th=0.03, sides=14)
            rings(m, f'lowerarm.{x}', (0.98,), 0.1, 0.05, 0.022, LEATHER, 14); m.shell(s, x, (0.0, 0, 0.0), (0.21, 0.24, 0.16), TEAL, 0.3, 0.45)
        cord(m, [(m.front(0.0, z) or CH) + V((0, -0.035, 0)) for z in (CH.z + 0.05, CH.z - 0.1, SP.z + 0.08, HP.z + 0.25)], 0.035, FIN, 'chest'); [N.girdle(m.bits, m.btree, z, 0.0, 0.05, 0.025, LEATHER, 'spine' if z < CH.z - 0.1 else 'chest', far=0.55) for z in (CH.z - 0.08, SP.z + 0.1)]
        hl = m.staff(-0.2, 0.5, 0.03, LEATHER); y = hl(0, 1, 0) - hl(0, 0, 0); [ring(m.bits, hl(0, q, 0), y, 0.03, 0.05, 0.02, FIN, 'hand.r') for q in (0.2, 0.3, 0.4)]; m.ball(hl(0, 0.58, 0), (0.065, 0.065, 0.1), GLOW, 'hand.r', g=0.9)
    else:
        hooves(m, 1.7, HEAD); m.belt(0.1, 0.13, LEATHER, th=0.045); [m.ball(p + q * 0.05, 0.026, METAL, 'hips', g=1, seg=7, rings=5) for a in (-1.0, -0.6, -0.2, 0.2, 0.6, 1.0) for p, q in (m.at(a, HP.z + 0.17),) if p is not None]
        for s, x in SIDES:
            for bn, ts in ((f'upperleg.{x}', (0.4, 0.78)),):
                for t in ts: c, d, r = m.on(bn, t); ring(m.bits, c, d, r + 0.012, 0.07, 0.025, LEATHER, bn, sides=14); m.ball(c + V((0.05 * s, -r - 0.04, 0)), (0.06, 0.02, 0.055), METAL, bn, g=0.95, seg=8); m.ball(c + V((0.05 * s, -r - 0.055, 0)), (0.034, 0.015, 0.03), LEATHER, bn, g=0.3, seg=8)
            c, d, r = shank(m, x, 0.42); ring(m.bits, c, d, r + 0.015, 0.16, 0.03, HIDE, f'lowerleg.{x}', sides=13); locks(m, f'lowerleg.{x}', (0.75,), 0.24, 0.12, FUR, n=8, out=0.3, down=0.95)
            m.cuff(f'lowerarm.{x}', 0.1, 0.85, 0.035, 0.045, LEATHER, th=0.03, sides=14); rings(m, f'lowerarm.{x}', (0.12, 0.82), 0.045, 0.05, 0.025, HIDE, 14); locks(m, f'upperarm.{x}', (0.25, 0.55), 0.24, 0.12, FUR, n=8, out=0.25, down=0.97)
            cord(m, [HD + V((0.2 * s, 0.2, 0.02)), HD + V((0.27 * s, -0.02, 0.02)), (m.front(0.24 * s, CH.z + 0.02) or CH) + V((0, -0.02, 0)), (m.front(0.12 * s, SP.z + 0.1) or SP) + V((0, -0.02, 0))], 0.036, LEATHER, 'chest')
        # the maul: a boulder bound to a trunk with green and white cloth
        hl = m.staff(-0.55, 0.95, 0.055, CORD, wob=0.02); y = hl(0, 1, 0) - hl(0, 0, 0); m.ball(hl(0, 1.02, 0), (0.24, 0.24, 0.24), STONE, 'hand.r', g=0.6, seg=12, rings=8, lump=0.12, seed=4); [ring(m.bits, hl(0, q, 0), (y + V((0.1 * (-1) ** i, 0, 0.1))).normalized(), 0.052, 0.08, 0.018, (FIN, BONE2)[i % 2], 'hand.r', sides=9) for i, q in enumerate(np.linspace(0.2, 0.76, 6))]
    def paint(b):
        bk = C3(b, ((14, 14, 20), (48, 46, 58), (100, 98, 114)), 5.0); bk = muscle(b, m, bk, rgb(8, 8, 14), 0.45); wh = rgb(226, 220, 212) * b.occ; HC, k = m.HC, m.hs
        fx = b.ax / k; fz = (b.z - HC.z) / k; w = ss(0.105, 0.085, fx) * ss(-0.14, -0.1, fz) * ss(0.1, 0.075, fz) * (b.front > 0.05); w = w * (1 - 0.95 * np.exp(-(((fx - 0.066) / 0.04) ** 2 + ((fz - 0.035) / 0.034) ** 2))) * (1 - 0.8 * ss(0.012, 0.005, np.abs(fx - 0.066 - 0.12 * (0.03 - fz) * 0.2)) * (fz < 0.03) * (fz > -0.07)); hd = mix(bk, wh, np.clip(w, 0, 1) * 0.95); hd = mix(hd, rgb(26, 22, 28), ss(-0.215, -0.25, (b.y - HC.y) / k) * 0.85); hd = mix(hd, wh * 0.8, ss(-0.15, -0.175, fz) * 0.5)
        if caster:
            z = np.where(b.ax > 0.36, b.ax, b.z); vi = C3(b, ((32, 8, 40), (88, 26, 92), (148, 72, 142)), 4.0); mg = C3(b, ((46, 4, 22), (108, 18, 52), (164, 58, 92)), 4.0); dk = C3(b, ((20, 14, 26), (54, 44, 62), (104, 92, 112))); sl = mix(vi, dk, ss(0.72, 0.8, b.g) * 0.9); sk = mix(mg, rgb(20, 22, 62) * b.occ, np.maximum(ss(0.17, 0.14, b.z), ss(0.02, 0.01, np.abs(b.z - 0.23)))); cl = np.where((b.z < HP.z + 0.22) & (b.ax < 0.75), sk, mix(vi, dk, ss(0.35, 0.5, 0.5 + 0.5 * np.sin(b.ax * 34)) * (b.ax > 0.4) * 0.85))
            u = (b.z - HP.z) * 14; tri = np.abs(((b.x * 12) % 2) - 1); pn = mix(C3(b, ((96, 6, 8), (204, 24, 24), (252, 84, 70))), rgb(30, 14, 30), ss(0.05, 0.15, (u % 1) - tri) * 0.9); body = np.where((b.z < HD.z - 0.02), np.where(b.ax < 0.42, vi, bk), bk)
            return b.layer(body, ((LEGS, bk), (HEAD, np.where(b.z < 0.4, C3(b, ((50, 48, 56), (118, 114, 122), (178, 172, 176))), hd)), (HAIR, HR3(b, ((6, 6, 10), (26, 26, 34), (70, 70, 84)))), (CLOTH, cl), (FIN, pn), (TEAL, C3(b, ((6, 34, 24), (22, 86, 62), (72, 150, 116)))), (LEATHER, dk), (METAL, MT(b, (80, 84, 120), (190, 196, 226))), (TRIM, MT(b, (120, 84, 20), (246, 204, 96))), (CLAW, b.horn(rgb(150, 130, 96), rgb(228, 214, 180), rgb(255, 250, 232))), (MOUTH + 40, bk), (TOOTH, IV(b)), (MOUTH, one_(b, 40, 12, 18)), (GLOW, mix(rgb(240, 40, 20), rgb(255, 170, 110), b.g)), (EYE, one_(b, 255, 210, 120))))
        gr = C3(b, ((16, 22, 18), (48, 60, 50), (96, 110, 94)), 4.0); arm_ = (b.ax > 0.55) * ss(0.4, 0.5, 0.5 + 0.5 * np.sin(np.arctan2(b.z - bh('upperarm.l').z, b.y - bh('upperarm.l').y) * 3 + b.ax * 26)) * ss(0.74, 0.8, 0.5 + 0.5 * np.sin(b.ax * 44 + b.y * 30)); body = np.where(b.z < HP.z + 0.1, gr, mix(bk, wh, arm_ * 0.8 * (b.ax < bh('hand.l').x)))
        return b.layer(body, ((LEGS, np.where(b.z > shank(m, 'l', 0.4)[0].z, gr, C3(b, ((40, 40, 50), (100, 98, 110), (164, 160, 168))))), (LEGS + 20, bk), (HEAD, np.where(b.z < 0.4, C3(b, ((60, 58, 66), (130, 126, 134), (190, 184, 188))), hd)), (HAIR, HR3(b, ((6, 6, 10), (26, 26, 34), (76, 76, 92)))), (FUR, HR3(b, ((14, 14, 20), (50, 48, 60), (112, 110, 126)))), (LEATHER, C3(b, ((18, 14, 14), (56, 46, 42), (112, 96, 84)))), (HIDE, gr), (METAL, MT(b, (110, 90, 60), (232, 210, 160))), (TRIM, MT(b, (120, 84, 20), (246, 204, 96))), (CLAW, b.horn(rgb(20, 18, 22), rgb(62, 54, 56), rgb(138, 124, 118))), (STONE, C3(b, ((120, 118, 122), (208, 206, 208), (250, 250, 250)), 4.0)), (CORD, C3(b, ((54, 34, 20), (120, 82, 50), (182, 138, 92)))), (FIN, C3(b, ((20, 50, 24), (60, 112, 60), (124, 178, 112)))), (BONE2, C3(b, ((140, 128, 110), (218, 208, 190), (250, 244, 230)))), (MOUTH + 40, one_(b, 24, 22, 28)), (TOOTH, IV(b)), (MOUTH, one_(b, 40, 12, 18)), (EYE, one_(b, 255, 210, 120))))
    m.paint(FORM, paint, glow=[EYE] + ([GLOW] if caster else []), strength=0.45)
@form
def tauren(): tauren_('Tauren', False)
@form
def taurencaster(): tauren_('Taurencaster', True)


# ---- Quilboar ----
QB = dict(leg=1.75, spine=1.12, sh=0.46, arm=1.75, w=1.3, ak=1.2, lk=1.12, hk=1.65, fk=1.25, waist=1.0, toes=0, fingers=3, wide=1.6, digi=0.5, hump=1.2, belly=0.7, bend={'spine': 8, 'chest': 20, 'head': -22})
def quilboar_(name, caster, boss=None, coat=None):      # boss: what's built in the weapon's place; coat: his own colours laid over these (oldchiefs.py)
    q_ = {**QB, **(dict(lk=0.5, digi=0.0, wide=1.2) if caster else {})}; m = make(name, q_); m.digi_ = q_['digi']; tg, HP, SP, CH, HD = unpack(m); k = 1.5
    def sculpt(hb):      # a boar's: a long flat-ended snout hanging from a heavy brow
        hb(0, 0.05, 0.06, 0.14, 1.05, 1.0, 1.0); hb(0, -0.05, 0.0, 0.1, 1.1, 1.05, 1.0); hb(0, -0.13, -0.075, 0.078, 1.0, 1.15, 1.1); hb(0, -0.2, -0.15, 0.064, 1.0, 1.1, 1.15); hb(0, -0.1, -0.16, 0.064, 1.2, 1.2, 0.6)
        for s in (1, -1): hb(0.06 * s, -0.1, 0.07, 0.048, 1.4, 1, 0.6, stiff=3); hb(0.064 * s, -0.14, 0.03, 0.027, 1.2, 1, 0.8, neg=True); hb(0.1 * s, -0.02, -0.06, 0.075)
    m.head((0, -0.26, 0.0), sculpt, k, ratio=0.22, smooth=2); hp = m.hp; m.eyes(0.062, 0.036, (0.018, 0.01, 0.011), -0.4); ax = V((0, -1, -0.75)).normalized(); [tg(hp((0.03 + 0.026 * j) * s, -0.13 + 0.012 * j, 0.082), (0.7 * s, -0.35, 0.55), 0.085 * k, 0.032 * k, FUR, rings=4) for s in (1, -1) for j in range(3)]; [tg(hp(0.13 * s, -0.03 + 0.03 * j, -0.05 - 0.035 * j), (0.6 * s, -0.1, -0.8), 0.14 * k, 0.05 * k, FUR, part=m.hair, flat=0.5, rings=4) for s in (1, -1) for j in range(3)]; lathe(m, hp(0, -0.225, -0.172), ax, [(0, 0.0), (0, 0.05 * k), (0.03, 0.054 * k), (0.045, 0.042 * k), (0.045, 0.0)], NOSE, 'head', 14); [m.ball(hp(0.022 * s, -0.251, -0.198), tuple(q * k for q in (0.012, 0.01, 0.016)), MOUTH, 'head', g=0) for s in (1, -1)]
    for s in (1, -1): tg(hp(0.066 * s, -0.14, -0.175), (0.85 * s, -0.45, 0.3), 0.13 * k, 0.026 * k, TOOTH, bend=V((-0.1 * s, -0.1, 1)), bendk=1.3, rings=7); tg(hp(0.115 * s, 0.03, 0.09), (0.9 * s, 0.0, 0.55), 0.2 * k, 0.085 * k, HEAD, flat=0.38, rings=7, sides=8, profile=lambda t: 0.75 + 0.7 * t - 1.4 * t ** 2.2)
    # the quills: a fan three deep from ear to ear, then down the back
    for i in range(3):
        n = (13, 12, 9)[i]
        for j in range(n): a = (j / (n - 1) - 0.5) * (2.7 - 0.25 * i); tg(hp(0.12 * math.sin(a), 0.03 + 0.055 * i, 0.09 + 0.07 * math.cos(a)), (math.sin(a), 0.15 + 0.35 * i, math.cos(a) * 1.05), (0.5 - 0.07 * abs(math.sin(a)) + 0.03 * math.sin(j * 4)) * 1.1, 0.062, HAIR, part=m.hair, rings=5, sides=5, profile=lambda t: 1 - 0.9 * t ** 1.6)
    for i, (p, d) in enumerate(backline(m, 7, 0.0, 0.9)): [tg(p + V((0.09 * j, 0, -0.03)), d + V((0.35 * j, 0.5, 0.1)), 0.46 - 0.04 * i, 0.062, HAIR, 'chest' if i < 5 else 'spine', part=m.hair, rings=5, sides=5, profile=lambda t: 1 - 0.9 * t ** 1.6) for j in (-2, -1, 0, 1, 2)]
    m.claws(0.17, 0.05, n=3, spread=0.15)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); [tg(u + V((s * (-0.02 + 0.09 * i), 0.05 * j, 0.17 - 0.04 * i)), (0.55 * s, 0.4 * j, 1), 0.17, 0.05, CLAW, f'upperarm.{x}', rings=4, sides=5) for i in range(2) for j in (-1, 1)] if not caster else None
        f = bh(f'foot.{x}'); [m.ball((f.x + 0.075 * j, f.y - 0.28, 0.095), (0.082, 0.17, 0.11), CLAW, f'toes.{x}', g=0.6, seg=9, rings=6) for j in (-1, 1)]
        if not caster:
            for i, t in enumerate((0.42, 0.56, 0.7, 0.84)): c, d, r = m.on(f'lowerarm.{x}', t); ring(m.bits, c, (d + V((0.2 * (-1) ** i, 0.12, 0.1))).normalized(), r + 0.02, 0.06, 0.03, CORD, f'lowerarm.{x}', sides=12); u_, v_ = K.frame(d); [tg(c + (u_ * math.cos(a + i) + v_ * math.sin(a + i)) * (r + 0.02), u_ * math.cos(a + i) + v_ * math.sin(a + i) - d * 0.3, 0.17, 0.045, CLAW, f'lowerarm.{x}', rings=4, sides=5) for a in (0, 2.1, 4.2)]
            m.cuff(f'upperleg.{x}', 0.72, 1.02, 0.03, 0.07, CLOTH, th=0.03, sides=15); tatters(m, CLOTH, 1.0, 'upperleg', L=0.13)
        else: m.cuff(f'lowerarm.{x}', 0.2, 1.0, 0.03, 0.16, CLOTH, th=0.03, sides=14); rings(m, f'lowerarm.{x}', (0.96,), 0.14, 0.06, 0.02, LEATHER, 14); m.cuff(f'upperarm.{x}', 0.05, 0.55, 0.035, 0.05, CLOTH, th=0.03, sides=14)
    [m.belt(dz, 0.05, CORD, th=0.04) for dz in ((0.08, 0.13) if not caster else (0.16, 0.21))]; f = m.front(0, HP.z + 0.13) or HP; m.ball(f + V((0, -0.05, 0)), 0.05, CORD, 'hips', g=0.6); [tg(f + V((0.03 * s, -0.05, -0.02)), (0.3 * s, -0.2, -1), 0.24, 0.045, CORD, 'hips', rings=5) for s in (1, -1)]
    if not caster:
        cord(m, [HD + V((-0.24, 0.12, 0.05)), HD + V((-0.27, -0.1, -0.02)), (m.front(-0.14, CH.z - 0.02) or CH) + V((0, -0.025, 0)), (m.front(0.04, CH.z - 0.16) or CH) + V((0, -0.025, 0)), (m.front(0.24, SP.z + 0.12) or SP) + V((0, -0.02, 0))], 0.042, CORD, 'chest')
        if boss: boss(m)
        else: hl = m.staff(-0.16, 0.12, 0.03, LEATHER); m.blade(hl, [(-0.05, 0.09, 0.12), (-0.05, 0.11, 0.3), (-0.05, 0.13, 0.55), (-0.05, 0.1, 0.66), (-0.03, 0.0, 0.78)], METAL, th=0.03); m.ball(hl(0.03, 0.2, 0), (0.05, 0.045, 0.05), TRIM, 'hand.r', g=0.9, seg=6)
    else:
        skirt_(m, 0.58, 0.22, 0.33, wave=0.045); [tg(V((0.33 * math.sin(a), -0.33 * math.cos(a) * 0.95, HP.z + 0.17)), (0.45 * math.sin(a), -0.45 * math.cos(a), -1), 0.42 + 0.16 * (math.cos(a) > 0.7), 0.2, TEAL, 'hips', flat=0.2, rings=5, sides=8, profile=lambda t: 1.0 - 0.8 * t ** 2.5) for a in np.linspace(0, 6.28, 13)[:-1]]
        for s in (1, -1): f_ = m.front(0.15 * s, CH.z + 0.0) or CH; m.ball(f_ + V((0, 0.03, -0.01)), (0.17, 0.09, 0.15), CLOTH, 'chest', g=0.5); ring(m.bits, f_ + V((0, -0.055, -0.01)), V((0.15 * s, -1, 0.15)), 0.07, 0.03, 0.018, TRIM, 'chest', sides=14); cord(m, [HD + V((0.2 * s, 0.12, 0.05)), HD + V((0.24 * s, -0.08, 0.0)), f_ + V((0.02 * s, -0.04, 0.1))], 0.045, CLOTH, 'chest')
        if boss: boss(m)
        else: hl = m.staff(-0.5, 0.72, 0.035, LEATHER, wob=0.05); m.ball(hl(0, 0.82, 0), (0.1, 0.1, 0.12), GLOW, 'hand.r', g=0.8, seg=8, rings=6, lump=0.2, seed=2); [tg(hl(0, 0.66, 0), hl(0.7 * math.cos(a), 1, 0.7 * math.sin(a)) - hl(0, 0, 0), 0.28, 0.045, CLAW, 'hand.r', bend=hl(0, 1, 0) - hl(0, 0, 0), bendk=0.8) for a in (0, 1.57, 3.14, 4.71)]
    sk_ = ((52, 42, 66), (120, 104, 136), (182, 164, 190)) if caster else ((54, 52, 58), (112, 108, 112), (168, 162, 160)); mark = (232, 180, 60) if caster else (92, 128, 190)
    def paint(b):
        s0 = muscle(b, m, C3(b, sk_, 3.5), rgb(*sk_[0]), 0.5); s0 = mix(s0, rgb(*sk_[2]) * b.occ, ss(0.28, 0.12, b.ax) * ss(0.2, 0.6, b.front) * (b.z < CH.z) * 0.55); st = ss(0.012, 0.004, np.abs(((b.ax * 9) % 1 - 0.5) * 0.11)) * ss(HP.z + 0.13, HP.z + 0.18, b.z) * ss(SP.z + 0.24, SP.z + 0.16, b.z) * (b.front > 0.2) * (b.ax < 0.3); u = bh('upperarm.l'); an = np.arctan2(b.z - u.z, b.y - u.y); sh_ = ss(0.62, 0.72, 0.5 + 0.5 * np.sin(an * 5 + b.ax * 24)) * ss(u.x - 0.05, u.x, b.ax) * ss(u.x + 0.34, u.x + 0.28, b.ax) * (b.up > -0.2); body = mix(s0, rgb(*mark) * b.occ, np.clip(st + sh_, 0, 1) * 0.8)
        body = np.where(b.z < HP.z + 0.08, C3(b, ((22, 14, 16), (58, 44, 44), (110, 90, 84))), body); body = mix(body, rgb(*sk_[0]) * b.occ, ss(bh('hand.l').x - 0.1, bh('hand.l').x + 0.1, b.ax) * 0.5); HC = m.HC; hd = facepaint(b, m, mix(s0, rgb(*sk_[2]) * b.occ, ss(HC.y - 0.1 * k, HC.y - 0.2 * k, b.y) * 0.5), rgb(*sk_[0]) * 0.7, rgb(*sk_[0])); wr = 0.5 + 0.5 * np.sin((b.z - b.y * 0.6) * 90); hd = mix(hd, rgb(*sk_[0]), wr * ss(HC.y - 0.1 * k, HC.y - 0.15 * k, b.y) * 0.3); hd = mix(hd, rgb(*sk_[0]) * 0.5, np.exp(-(((b.ax - 0.062 * k) / 0.045) ** 2 + ((b.z - HC.z - 0.036 * k) / 0.034) ** 2)) * (b.front > 0) * 0.5)
        rb = C3(b, ((20, 16, 18), (54, 46, 46), (104, 92, 84)), 3.0); gd = rgb(236, 184, 66) * b.occ; a = np.arctan2(b.x, -b.y); em = ss(0.03, 0.018, np.abs(np.abs(b.z - HP.z + 0.32 - 0.13 * np.cos(a * 9)) - 0.02)) * (np.abs(a) < 0.55) * (b.z < HP.z - 0.1) * (b.z > HP.z - 0.55) + ss(0.016, 0.006, np.abs(((b.ax * 5) % 1 - 0.5) * 0.2 - 0.05 * np.sin(an * 4))) * (b.ax > 0.36) * (b.z > HP.z + 0.3); cl = mix(rb, gd, np.clip(em, 0, 1) * 0.9) if caster else C3(b, ((22, 14, 16), (58, 44, 44), (110, 90, 84)))
        return b.layer(body, ((LEGS, np.where(b.z > bt('upperleg.l').z, C3(b, ((22, 14, 16), (58, 44, 44), (110, 90, 84))), s0)), (HEAD, hd), (NOSE, C3(b, ((92, 56, 62), (156, 112, 112), (204, 164, 160)))), (FUR, mix(s0, rgb(*sk_[2]), 0.35)), (HAIR, mix(HR3(b, ((14, 14, 24), (44, 46, 66), (112, 116, 146))) if not caster else HR3(b, ((22, 10, 16), (66, 42, 54), (138, 106, 120))), rgb(8, 8, 14), ss(0.8, 1.0, b.g) * 0.5)), (CLAW, b.horn(rgb(14, 14, 24), rgb(44, 44, 62), rgb(112, 112, 136))), (TOOTH, IV(b)), (CLOTH, cl), (TEAL, mix(C3(b, ((30, 26, 22), (84, 76, 62), (146, 134, 108))), gd, ss(0.016, 0.006, np.abs(b.g - 0.7) * 0.1) * 0.8)), (CORD, C3(b, ((44, 46, 30), (104, 106, 76), (162, 160, 122)))), (LEATHER, C3(b, ((48, 34, 22), (112, 84, 56), (170, 136, 96)))), (METAL, MT(b, (94, 104, 130), (220, 228, 244))), (TRIM, MT(b, (130, 88, 20), (250, 206, 96)) if caster else MT(b, (70, 78, 100), (180, 190, 214))), (MOUTH, one_(b, 40, 14, 20)), (GLOW, mix(rgb(230, 90, 10), rgb(255, 220, 110), b.noise(9.0, 2, 3))), (EYE, one_(b, 255, 170, 60))))
    m.paint(FORM, (lambda b: coat(b, paint(b))) if coat else paint, glow=[EYE] + ([GLOW] if caster else []), strength=0.55)
@form
def quilboar(): quilboar_('Quilboar', False)
@form
def earthcaller(): quilboar_('Earthcaller', True)


# ---- Ogres ----
OG = dict(leg=2.25, spine=1.35, sh=0.5, arm=1.72, w=1.5, ak=1.45, lk=1.55, hk=1.7, fk=1.75, waist=1.15, toes=4, fingers=4, wide=1.75, hump=0.7, belly=1.25, bend={'spine': 2, 'chest': 9, 'head': -8}, more=lambda m, bl: [bl(m.HP.lerp(m.CH, t) + V((0, -0.05, 0)), r, 1.15, 0.98, 1) for t, r in ((0.05, 0.33), (0.25, 0.4), (0.45, 0.41), (0.7, 0.35))] + [bl(m.HP.lerp(m.CH, 0.3) + V((0, -0.17, 0)), 0.43, 1.05, 0.95, 1.0)])
def ogre_(name, sk, cloth, paint_, two, mail=None, boss=None, coat=None, drape=None):
    m = make(name, OG); tg, HP, SP, CH, HD = unpack(m); k = 1.5 if not two else 1.25; X = (0.0,) if not two else (0.19, -0.19)
    def sculpt(hb):      # bald, small for him: a shelf of brow, a flat nose, a great underslung jaw
        for o in X:
            hb(o, 0.04, 0.05, 0.13, 0.95, 1.05, 1.05); hb(o * 0.85, 0.07, -0.13, 0.13, 1.1, 1, 1.1); hb(o, -0.05, -0.05, 0.1, 1.1, 1.0, 1.0); hb(o, -0.07, -0.14, 0.095, 1.25, 1.15, 0.75); hb(o, -0.115, 0.045, 0.045, 2.0, 0.85, 0.6); hb(o, -0.14, -0.02, 0.036, 1.25, 1.0, 1.1)
            for s in (1, -1): hb(o + 0.052 * s, -0.13, 0.012, 0.028, 1.15, 0.9, 0.7, neg=True); hb(o + 0.08 * s, -0.06, -0.06, 0.05)
            hb(o, -0.145, -0.1, 0.045, 1.7, 1.0, 0.35, neg=True, stiff=4)
    m.head((0, -0.13, 0.17), sculpt, k, ratio=0.22 if not two else 0.16, smooth=2); hp = m.hp
    for o in X:
        hood = drape and o > 0
        for s in (1, -1):
            loc = K.hit(m.htree, hp(o + 0.05 * s, -3, 0.012), V((0, 1, 0)))[0]; loc and m.ball(loc + V((0, 0.004, 0)), tuple(q * k for q in (0.018, 0.01, 0.011)), EYE, 'head', rot((0, 1, 0), -0.3 * s), 1, 10, 6)
            hood or tg(hp(o + 0.118 * s, 0.03, 0.0), (0.75 * s, 0.35, 0.5), 0.13 * k, 0.07 * k, HEAD, flat=0.4, rings=6, profile=lambda t: 0.8 + 0.6 * t - 1.3 * t ** 2.2); tg(hp(o + 0.06 * s, -0.155, -0.125), (0.12 * s, -0.25, 1), 0.1 * k, 0.034 * k, TOOTH, rings=4)
        [tg(hp(o + 0.026 * j, -0.17, -0.12), (0, -0.2, 1), 0.04 * k, 0.026 * k, TOOTH, rings=3, sides=5) for j in (-1, 0, 1)]; hood or mail == 'warlord' or tg(hp(o, -0.02, 0.165), (0, -0.12, 1), 0.17 * k, 0.05 * k, CLAW, rings=6, sides=8, profile=lambda t: 1 - 0.92 * t); hood or mail == 'warlord' or ring(m.bits, hp(o, -0.02, 0.17), V((0, -0.12, 1)), 0.022 * k, 0.025 * k, 0.014 * k, HEAD, 'head', sides=11)
    # banded bracers from wrist to elbow, a cloth belt under the belly, a panel before and behind
    if mail: ogremail(m, mail)
    if not mail:
        for s, x in () if drape else SIDES: m.cuff(f'lowerarm.{x}', 0.2, 0.92, 0.05, 0.05, CLOTH, th=0.035, sides=16); rings(m, f'lowerarm.{x}', (0.2, 0.92), 0.05, 0.09, 0.028, TRIM, 16); tg(bt(f'hand.{x}'), (0, 0, 1), 0.001, 0.001, CLAW, f'hand.{x}') if False else None
        m.toeclaws(0.03, 0.05, 4, HAIR); N.girdle(m.bits, m.btree, HP.z - 0.02, 0.0, 0.13, 0.045, CLOTH, 'hips', far=1.4, n=30); [N.girdle(m.bits, m.btree, HP.z + dz, 0.01, 0.035, 0.045, TRIM, 'hips', far=1.4, n=30) for dz in (-0.04, 0.085)]
        for sg in () if drape else (1, -1):
            f = K.hit(m.btree, V((0, -4 * sg, HP.z + 0.1)), V((0, sg, 0)))[0] or HP; N.panel(m.bits, [f + V((0, -sg * (0.07 - 0.02 * t), 0.06 - 0.78 * t)) for t in np.linspace(0, 1, 7)], 0.27, 0.025, TRIM, 'hips', taper=0.1); N.panel(m.bits, [f + V((0, -sg * (0.085 - 0.02 * t), 0.06 - 0.72 * t)) for t in np.linspace(0, 1, 7)], 0.18, 0.025, CLOTH, 'hips', taper=0.1)
    if drape: drape(m)
    if boss: boss(m)
    elif mail == 'warlord':      # a cleaver: a broad notched blade before, long steel teeth and a gilt boss behind
        hl = m.staff(-0.35, 0.98, 0.046, CORD); m.blade(hl, [(-0.04, 0.16, 0.42), (-0.06, 0.4, 0.36), (-0.06, 0.52, 0.5), (-0.06, 0.47, 0.66), (-0.06, 0.55, 0.82), (-0.06, 0.5, 1.0), (-0.04, 0.12, 0.96)], METAL, th=0.05); d = hl(-1, 0, 0) - hl(0, 0, 0); y = hl(0, 1, 0) - hl(0, 0, 0)
        lathe(m, hl(0.03, 0.7, 0), d, [(0, 0.17), (0.12, 0.15), (0.2, 0.09), (0.2, 0)], TRIM, 'hand.r', 10); [tg(hl(-0.1, 0.7 + 0.14 * q, 0), d + y * 0.45 * q, 0.34 - 0.06 * abs(q), 0.075, METAL, 'hand.r', rings=4) for q in (-1.1, 0, 1.1)]
    elif mail:                   # a hammer: a banded bone head on a wooden haft
        hl = m.staff(-0.3, 0.72, 0.045, WOOD); d = hl(1, 0, 0) - hl(0, 0, 0); lathe(m, hl(-0.24, 0.74, 0), d, [(0, 0), (0.0, 0.12), (0.04, 0.17), (0.12, 0.17), (0.15, 0.12), (0.33, 0.12), (0.36, 0.17), (0.44, 0.17), (0.48, 0.12), (0.48, 0)], FUR, 'hand.r', 8); ring(m.bits, hl(0, 0.74, 0), d, 0.12, 0.1, 0.03, CORD, 'hand.r', sides=8)
    elif two:
        hl = m.staff(-0.75, 0.85, 0.042, CORD, wob=0.03); y = hl(0, 1, 0) - hl(0, 0, 0); m.ball(hl(0, 0.98, 0), (0.12, 0.12, 0.12), GLOW, 'hand.r', g=0.8, seg=12); [tg(hl(0, 0.78, 0), hl(0.8 * math.cos(a), 1, 0.8 * math.sin(a)) - hl(0, 0, 0), 0.36, 0.06, METAL, 'hand.r', bend=y, bendk=1.0) for a in (0, 1.57, 3.14, 4.71)]
        if not drape: cord(m, [HD + V((0.3, 0.2, 0.02)), HD + V((0.36, -0.06, 0.0)), (m.front(0.22, CH.z) or CH) + V((0, -0.03, 0)), (m.front(-0.05, SP.z + 0.2) or CH) + V((0, -0.03, 0)), (m.front(-0.33, HP.z + 0.25) or SP) + V((0, -0.03, 0))], 0.05, TRIM, 'chest')
    else:
        hl = m.staff(-0.3, 0.75, 0.046, CORD); d = hl(1, 0, 0) - hl(0, 0, 0); lathe(m, hl(-0.28, 0.76, 0), d, [(0, 0), (0.0, 0.17), (0.56, 0.17), (0.56, 0)], WOOD, 'hand.r', 12); [ring(m.bits, hl(q, 0.76, 0), d, 0.17, 0.07, 0.025, METAL, 'hand.r', sides=13) for q in (-0.2, 0.2)]
    def paint(b):
        s0 = C3(b, sk, 3.0); s0 = mix(muscle(b, m, s0, rgb(*sk[0]), 0.5), s0, ((b.ax < 0.42) & (b.z < CH.z)) * 1.0); s0 = mix(s0, rgb(*sk[2]) * b.occ, ss(0.3, 0.1, b.ax) * ss(0.1, 0.6, b.front) * 0.3); z = b.z; nv = ss(0.045, 0.02, np.hypot(b.x, z - SP.z - 0.02)) * (b.front > 0.3); cr = ss(0.03, 0.01, np.abs(z - CH.z + 0.1 - 0.5 * (b.ax - 0.16) ** 2)) * (b.ax < 0.36) * (b.front > 0.2); body = mix(s0, rgb(*sk[0]) * 0.8, np.clip(nv + cr, 0, 1) * 0.6)
        u = bh('upperarm.l'); a = np.arctan2(z - u.z, b.y - u.y); w_ = ss(0.66, 0.74, 0.5 + 0.5 * np.sin(a * 2 + (b.ax - u.x) * 30)) * ss(u.x - 0.06, u.x, b.ax) * ss(u.x + 0.36, u.x + 0.3, b.ax) * (b.up > -0.4); body = mix(body, rgb(*paint_) * b.occ, w_ * 0.85 * (not mail)); o = m.HC; hd = s0; fx = np.abs(b.x) if not two else np.abs(np.abs(b.x) - 0.19 * k); fz = b.z - o.z
        if drape: q = z - CH.z; sig = np.maximum(ss(0.035, 0.02, np.abs(b.ax - 0.06 - 5 * (q + 0.02) ** 2 * 1.0)) * (np.abs(q + 0.02) < 0.16), ss(0.035, 0.02, np.abs(b.ax - 0.19 + 3 * (q + 0.36) ** 2)) * (np.abs(q + 0.36) < 0.16)); body = mix(body, rgb(*paint_) * b.occ, sig * (b.front > 0.2) * 0.85)
        hd = mix(hd, rgb(*sk[0]) * 0.6, np.exp(-(((fx - 0.05 * k) / 0.036) ** 2 + ((fz - 0.012 * k) / 0.026) ** 2)) * (b.front > 0) * 0.85); hd = mix(hd, rgb(*sk[0]) * 0.5, ss(0.03, 0.01, np.abs(fz + 0.1 * k)) * ss(0.09, 0.07, fx) * (b.front > 0.1) * 0.8); hd = mix(hd, rgb(*paint_) * b.occ, ss(0.012, 0.006, np.abs(fx - 0.05 * k - 0.1 * (0.02 - fz))) * (fz < -0.0) * (fz > -0.075 * k) * (b.front > 0) * 0.9)
        return b.layer(body, ((LEGS, mix(s0, rgb(*sk[0]) * b.occ, ss(0.35, 0.1, b.z) * 0.45)), (HEAD, hd), (CLOTH, C3(b, cloth, 3.0) if not mail else MT(b, (30, 66, 96), (120, 172, 206))), (LEATHER, C3(b, ((70, 14, 6), (150, 44, 26), (208, 100, 70)))), (FUR, HR3(b, ((96, 84, 64), (176, 160, 130), (232, 220, 194)))), (TRIM, C3(b, ((120, 104, 80), (214, 200, 170), (250, 242, 222)))), (WOOD, mix(C3(b, ((60, 34, 18), (134, 88, 52), (192, 142, 94))), rgb(50, 28, 16), ss(0.03, 0.01, np.abs(((b.y * 9 + b.z * 9) % 1) - 0.5) * 0.2) * 0.5)), (METAL, MT(b, (80, 82, 92), (204, 208, 218))), (CORD, C3(b, ((54, 34, 22), (118, 78, 50), (178, 132, 90)))), (CLAW, IV(b)), (TOOTH, IV(b)), (HAIR, C3(b, ((60, 44, 34), (126, 100, 78), (190, 164, 136)))), (GLOW, mix(rgb(250, 110, 20), rgb(255, 236, 150), b.g)), (EYE, one_(b, 255, 90, 40) if not two else one_(b, 255, 220, 110))))
    if mail: paint = lambda b: mailed(b, m, sk, mail)
    m.paint(FORM, (lambda b: coat(b, paint(b))) if coat else paint, glow=[EYE] + ([GLOW] if two else []), strength=0.55)
def pad(m, s, x, c, L, r0, flare, pid, rim, span=100, th=0.035, dip=0.0, lean=0.0):
    """A shoulder's plate bent over the arm: from `c` (off the joint) it runs L out along it, r0 round it and widening by `flare`, its edge bound in `rim`."""
    B = f'chest+upperarm.{x}'; u = bh(f'upperarm.{x}'); vs, fs, gs, rm = [], [], [], []; nu, nv = 6, 11
    def at(i, j, o=0.0): t = i / (nu - 1); a = math.radians(span * (2 * j / (nv - 1) - 1)); r = r0 + flare * t ** 1.8 + o; return V((u.x + (c[0] + L * t) * s, u.y + c[1] + math.sin(a) * r * 1.05, u.z + c[2] - dip * t + lean * t + math.cos(a) * r))
    for o in (0.0, -th):
        for i in range(nu):
            for j in range(nv): vs.append(at(i, j, o)); gs.append(0.35 + 0.5 * i / (nu - 1))
    n = nu * nv
    for i in range(nu - 1):
        for j in range(nv - 1): q = (i * nv + j, i * nv + j + 1, (i + 1) * nv + j + 1, (i + 1) * nv + j); fs += [q, tuple(n + k for k in q[::-1])]
    m.bits.add(vs, fs, pid, gs, B)
    edge = [at(i, 0) for i in range(nu)] + [at(nu - 1, j) for j in range(1, nv)] + [at(i, nv - 1) for i in range(nu - 2, -1, -1)] + [at(0, j) for j in range(nv - 2, 0, -1)] + [at(0, 0)]; cord(m, edge, 0.032, rim, B)
    return at
def corselet(m, z0, z1, neck, out, pid, rim, n=36, rows=8):      # a breastplate and back beaten to the body, cut in a V at the neck, a ridge down the middle
    W = []
    for i in range(rows):
        row = []
        for k in range(n):
            a = math.tau * k / n; top = z1 - neck * max(0, math.cos(a)) ** 6; z = z0 + (top - z0) * i / (rows - 1); q = V((math.sin(a), -math.cos(a), 0)); c = V((0, m.SP.lerp(m.HD, max(0, min(1, (z - m.SP.z) / (m.HD.z - m.SP.z)))).y, z)); loc = K.hit(m.btree, c + q * 0.62, -q)[0]; r_ = min((loc - c).length if loc else 0.4, 0.6)
            row.append(c + q * (r_ + out + 0.05 * math.exp(-((abs(a if a < math.pi else a - math.tau) - 0.42) / 0.26) ** 2) * math.sin(math.pi * min(1, i / (rows - 1) * 1.15)) ** 2))
        W.append(row)
    vs = [p for r_ in W for p in r_]; fs = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(rows - 1) for k in range(n)]; m.bits.add(vs, fs, pid, [0.3 + 0.5 * i / (rows - 1) for i in range(rows) for _ in range(n)], 'chest')
    for i in (0, rows - 1): cord(m, W[i] + [W[i][0]], 0.03, rim, 'chest')
def ogremail(m, kind):
    tg, HP, SP, CH, HD = unpack(m)
    def disc(f, d, r):       # a bowl of steel hammered in rings, a gilt rim about it
        bone = 'spine' if r > 0.2 else 'chest'; lathe(m, f - d * 0.05, d, [(0, r * 1.02), (0.08, r), (0.12, r * 0.9), (0.118, r * 0.78), (0.15, r * 0.7), (0.148, r * 0.55), (0.18, r * 0.46), (0.176, r * 0.3), (0.2, r * 0.2), (0.205, 0)], METAL, bone, 22); ring(m.bits, f + d * 0.01, d, r * 1.0, 0.07, r * 0.16, TRIM, bone, sides=22, bulge=0.01)
    if kind == 'warlord':
        P = [(m.front(0.23 * s, CH.z + 0.02) or CH, V((0.3 * s, -1, 0.12)).normalized()) for s in (1, -1)]; [disc(f, d, 0.165) for f, d in P]; g = m.front(0, HP.z + 0.4) or SP; disc(g, V((0, -1, 0.05)).normalized(), 0.35)
        for s, (f, d) in zip((1, -1), P):
            for a, b_, n in ((f + d * 0.05 + V((0, 0, 0.14)), HD + V((0.24 * s, -0.12, 0.05)), 6), (f + d * 0.05 + V((-0.02 * s, 0, -0.14)), g + V((0.17 * s, -0.06, 0.27)), 4)):
                for i in range(n): p = a.lerp(b_, (i + 0.5) / n); fr = m.front(p.x, p.z); p = V((p.x, min(p.y, fr.y - 0.03), p.z)) if fr else p; ax = V((1, 0, 0)) if i % 2 else V((0.2, 1, 0)); ring(m.bits, p, ax, 0.026, 0.024, 0.02, CORD, 'chest', sides=7)
        for s, x in SIDES:
            B = f'chest+upperarm.{x}'; u = bh(f'upperarm.{x}'); pad(m, s, x, (0.1, 0, 0.02), 0.34, 0.36, 0.05, TRIM, TRIM, 74, dip=0.06); pad(m, s, x, (-0.1, 0, 0.1), 0.34, 0.33, 0.03, CLOTH, TRIM, 80, dip=0.05)        # black over gilt, and the gilt drawn out to a point
            tg(u + V((0.36 * s, -0.04, 0.3)), (1 * s, -0.12, 0.0), 0.46, 0.2, TRIM, B, flat=0.45, rings=5); m.ball(u + V((0.36 * s, -0.16, 0.38)), 0.045, FUR, B)
            m.cuff(f'lowerarm.{x}', 0.12, 0.95, 0.045, 0.045, CLOTH, th=0.035, sides=16); rings(m, f'lowerarm.{x}', (0.42, 0.62), 0.05, 0.05, 0.03, TRIM, 16)
            for t, L in ((0.02, 0.26), (0.72, 0.3)):
                for q in (0.0,): c, d, r = m.on(f'lowerarm.{x}', t + q); N.tufts(m.hair, c, d, r + 0.03, 11, L, 0.14, FUR, f'lowerarm.{x}', out=0.35, jag=0.2, a0=q * 3)
            rings(m, f'upperleg.{x}', (0.45,), 0.03, 0.06, 0.03, LEATHER, 16)
            c, d, r = m.on(f'lowerleg.{x}', 0.05); loc = c + V((0, -r - 0.03, 0)); lathe(m, loc, V((0.1 * s, -1, 0.1)), [(0, 0.16), (0.05, 0.15), (0.09, 0.09), (0.1, 0)], METAL, f'lowerleg.{x}', 10); ring(m.bits, loc, V((0.1 * s, -1, 0.1)), 0.15, 0.05, 0.025, TRIM, f'lowerleg.{x}', sides=10)
            for t in (0.12, 0.3): c, d, r = m.on(f'lowerleg.{x}', t); N.tufts(m.hair, c, d, r + 0.03, 11, 0.24, 0.14, FUR, f'lowerleg.{x}', out=0.35, jag=0.2, a0=t * 9)
            tg(m.hp(0.115 * s, 0.0, 0.1), (1 * s, -0.15, 0.25), 0.3, 0.06, CLAW, bend=V((-0.35 * s, 0, 1)), bendk=1.5, rings=8, profile=lambda t: 1 - t ** 1.5); h = bh(f'hand.{x}')
            m.ball(m.hp(0.135 * s, -0.01, -0.06), (0.045, 0.11, 0.16), LEATHER, 'head', g=0.4, seg=10)                                             # the helm's cheeks
        tg(m.hp(0, -0.06, 0.17), (0, -0.25, 1), 0.36, 0.062, CLAW, rings=7, sides=8, profile=lambda t: 1 - t ** 1.3); m.ball(m.hp(0, 0.04, 0.085), (0.225, 0.25, 0.185), LEATHER, 'head', g=0.4, seg=18, rings=10); ring(m.bits, m.hp(0, 0.01, 0.062), V((0, -0.3, 1)), 0.215, 0.055, 0.03, TRIM, 'head', sides=20); cord(m, [m.hp(0, -0.15, 0.08), m.hp(0, -0.1, 0.17), m.hp(0, 0.04, 0.215), m.hp(0, 0.18, 0.13)], 0.035, TRIM, 'head')
        N.girdle(m.bits, m.btree, HP.z + 0.02, 0.0, 0.16, 0.05, TRIM, 'hips', far=1.4, n=30); N.girdle(m.bits, m.btree, HP.z - 0.12, 0.0, 0.2, 0.045, CLOTH, 'hips', far=1.4, n=30)
    else:
        corselet(m, CH.z - 0.2, CH.z + 0.24, 0.12, 0.035, CLOTH, FUR)
        for h, w in ((0.1, 0.36), (-0.02, 0.3), (-0.12, 0.24)): cord(m, [(m.front(w * q, CH.z + h + 0.05 * abs(q)) or CH) + V((0, -0.055, 0)) for q in (-1, -0.6, -0.25, 0, 0.25, 0.6, 1)], 0.03, CLOTH, 'chest')       # its beaten ridges
        # The great shoulder: a plate swept up at its edge, bound in bone, two smaller beneath it, spikes along it. The other only a sleeve.
        pad(m, 1, 'l', (0.16, 0, 0.0), 0.32, 0.32, 0.03, CLOTH, LEATHER, 80, dip=0.05); at = pad(m, 1, 'l', (-0.16, 0, 0.12), 0.52, 0.34, 0.2, METAL, FUR, 78, lean=0.12); u = bh('upperarm.l'); cord(m, [at(5, j, 0.01) for j in range(11)], 0.06, FUR, 'chest+upperarm.l'); cord(m, [at(2, j, 0.012) for j in range(11)], 0.03, LEATHER, 'chest+upperarm.l')
        for i, j in ((4, 2), (4, 5), (4, 8), (2, 4), (2, 7)): p = at(i, j); tg(p - V((0, 0, 0.03)), (0.5 + 0.1 * i, 0.16 * (j - 5), 1), 0.3 if i > 2 else 0.22, 0.085, CLAW, 'chest+upperarm.l', rings=4)
        pad(m, -1, 'r', (0.12, 0, 0.0), 0.3, 0.33, 0.03, CLOTH, LEATHER, 78, dip=0.06); pad(m, -1, 'r', (-0.1, 0, 0.06), 0.3, 0.33, 0.03, CLOTH, LEATHER, 80, dip=0.04)
        for s, x in SIDES:
            m.cuff(f'lowerarm.{x}', 0.1, 0.92, 0.035, 0.035, METAL, th=0.03, sides=18)
            for t, o in ((0.1, 0.09), (0.92, 0.08)): c, d, r = m.on(f'lowerarm.{x}', t); ring(m.bits, c, d, r + 0.02, 0.1, o, FUR, f'lowerarm.{x}', sides=18, bulge=0.015)
            c, d, r = m.on(f'lowerarm.{x}', 0.52); u_, v_ = K.frame(d); [tg(c + (u_ * math.cos(a) + v_ * math.sin(a)) * (r + 0.03), u_ * math.cos(a) + v_ * math.sin(a), 0.15, 0.055, CLAW, f'lowerarm.{x}', rings=3) for a in np.linspace(0, 6.28, 7)[:-1]]
            lg = f'lowerleg.{x}'; (a, d, _), (b_, _, rb) = m.on(lg, 0.15), m.on(lg, 0.78); ra = rb = min(rb, 0.3); L = (b_ - a).length; lathe(m, a, b_ - a, [(0, ra), (0, ra + 0.08), (L * 0.35, ra + 0.03), (L * 0.75, rb + 0.03), (L, rb + 0.06), (L, rb)], CLOTH, lg, 18); ring(m.bits, a, d, ra + 0.05, 0.1, 0.07, FUR, lg, sides=18, bulge=0.02); ring(m.bits, b_, d, rb + 0.04, 0.07, 0.05, FUR, lg, sides=18, bulge=0.02); m.ball(a.lerp(b_, 0.5) + V((0, -ra - 0.05, 0)), (0.08, 0.04, 0.09), FUR, lg, g=0.6, seg=6, rings=5)
        m.toeclaws(0.03, 0.05, 4, HAIR); N.girdle(m.bits, m.btree, HP.z + 0.04, 0.0, 0.07, 0.05, FUR, 'hips', far=1.4, n=30); N.girdle(m.bits, m.btree, HP.z - 0.05, 0.0, 0.14, 0.04, CLOTH, 'hips', far=1.4, n=30)
        for sg in (1, -1):         # three tabs, the middle one long, edged in bone and pointed
            for q, w, L in ((-0.25, 0.115, 0.38), (0.25, 0.115, 0.38), (0, 0.155, 0.62)):
                f = K.hit(m.btree, V((q, -4 * sg, HP.z + 0.02)), V((0, sg, 0)))[0] or HP
                for o, k_, pid in ((0.06, 1.0, FUR), (0.085, 0.74, CLOTH)): vs = [f + V((x_ * w * k_, -sg * (o + e), z_)) for e in (0, 0.02) for x_, z_ in ((-1, 0), (1, 0), (0.95, -L * k_), (0, -L * k_ - 0.09 * k_), (-0.95, -L * k_))]; m.bits.add(vs, [tuple(range(5)), tuple(range(9, 4, -1))] + [(a, (a + 1) % 5, 5 + (a + 1) % 5, 5 + a) for a in range(5)], pid, 0.6, 'hips')
def mailed(b, m, sk, kind):
    z = b.z; s0 = C3(b, sk, 3.0); body = mix(muscle(b, m, s0, rgb(*sk[0]), 0.5), s0, ((b.ax < 0.42) & (z < m.CH.z)) * 1.0); nv = ss(0.045, 0.02, np.hypot(b.x, z - m.SP.z - 0.02)) * (b.front > 0.3); body = mix(body, rgb(*sk[0]) * 0.8, nv * 0.6); cl = ((34, 34, 52), (64, 66, 96), (118, 122, 156)); DK = ((24, 24, 30), (50, 50, 62), (96, 96, 112))
    if kind == 'warlord': gl = ss(bh('hand.l').x - 0.12, bh('hand.l').x - 0.02, b.ax); body = mix(body, C3(b, DK, 3.0), gl)               # gloves
    FC = ((92, 48, 34), (182, 120, 92), (230, 178, 150)); hd = C3(b, FC, 3.0); o = m.HC; k = 1.5; fx, fz = np.abs(b.x), z - o.z; hd = mix(hd, rgb(60, 28, 20), np.exp(-(((fx - 0.05 * k) / 0.036) ** 2 + ((fz - 0.012 * k) / 0.026) ** 2)) * (b.front > 0) * 0.85); hd = mix(hd, rgb(60, 24, 20), ss(0.03, 0.01, np.abs(fz + 0.1 * k)) * ss(0.09, 0.07, fx) * (b.front > 0.1) * 0.8)
    n = b.noise(6.0, 3, 5) if hasattr(b, 'noise') else 0.5; steel = MT(b, (50, 60, 74), (168, 186, 206)); steel = mix(steel, rgb(60, 72, 88), ss(0.5, 0.2, b.occ) * 0.6)
    if kind == 'warlord':      # the belly's plate beaten in rings, the breasts' in bands
        rr = np.hypot(b.x, z - m.HP.z - 0.4); band = np.where(z > m.HP.z + 0.4 + 0.36, np.sin((b.ax - 0.23) * 34), np.sin(rr * 52 + 1.2)); steel = mix(steel, rgb(30, 36, 48), ss(-0.1, 0.8, band) * (b.y < m.HP.y) * (z < m.CH.z + 0.25) * 0.75)
    gold = mix(MT(b, (96, 64, 14), (226, 174, 66)), rgb(80, 54, 10), 0.3); lea = C3(b, ((44, 14, 10), (104, 36, 26), (166, 82, 62)))
    legs = mix(s0, rgb(*sk[0]) * b.occ, ss(0.35, 0.1, z) * 0.45)
    if kind == 'lord':      # the plate and its sleeves to the elbow, cut away about the neck; war paint down through the eyes
        body = np.where((z > m.CH.z - 0.2) & (b.ax < bh('upperarm.l').x + 0.36) & ~((b.ax < 0.27 - 0.1 * (b.front > 0)) & (z > m.CH.z + 0.16)), C3(b, cl, 3.0), body); hd = mix(hd, rgb(170, 34, 20), ss(0.034, 0.02, np.abs(fx - 0.05 * k)) * ss(0.13, 0.1, np.abs(fz + 0.02)) * (b.front > 0) * 0.5)
    else: legs = mix(C3(b, ((26, 22, 24), (58, 50, 52), (104, 94, 94)), 3.0), C3(b, DK, 3.0), ss(0.36, 0.32, z))          # breeches, and boots
    return b.layer(body, ((LEGS, legs), (HEAD, hd), (CLOTH, C3(b, DK, 3.0) if kind == 'warlord' else mix(C3(b, cl, 4.0), rgb(24, 24, 40), ss(0.35, 0.65, n) * 0.35)), (LEATHER, lea), (FUR, HR3(b, ((96, 84, 64), (176, 160, 130), (232, 220, 194)))), (TRIM, gold), (WOOD, C3(b, ((60, 34, 18), (134, 88, 52), (192, 142, 94)))), (METAL, steel), (CORD, C3(b, ((52, 48, 46), (112, 106, 102), (176, 170, 164)))), (CLAW, IV(b)), (TOOTH, IV(b)), (HAIR, C3(b, ((60, 44, 34), (126, 100, 78), (190, 164, 136)))), (EYE, one_(b, 255, 90, 40))))
TANO = ((104, 66, 28), (198, 146, 82), (240, 202, 144))
@form
def ogre(): ogre_('Ogre', TANO, ((14, 22, 84), (40, 62, 164), (96, 126, 224)), (36, 70, 170), False)
@form
def ogremage(): ogre_('Ogremage', ((28, 48, 110), (72, 112, 188), (140, 180, 232)), ((90, 10, 10), (184, 34, 28), (236, 96, 76)), (196, 36, 30), True)


@form
def rareogre(): ogre_('Rareogre', TANO, ((14, 22, 84), (40, 62, 164), (96, 126, 224)), (150, 40, 24), False, 'warlord')
@form
def rareogrelord(): ogre_('Rareogrelord', TANO, ((14, 22, 84), (40, 62, 164), (96, 126, 224)), (150, 40, 24), False, 'lord')


def cloth_(m, rows, out, trim=False):
    """A sheet through `rows` of (point, bone), thick enough to have a back; out(i, j) is the way off the body."""
    n, W = len(rows), len(rows[0]); vs = [p - out(i, j) * o for o in (0, 0.03) for i, r in enumerate(rows) for j, (p, _) in enumerate(r)]; bn = [b for _ in (0, 1) for r in rows for _, b in r]; N1 = n * W; fs = []
    for i in range(n - 1):
        for j in range(W - 1): a = i * W + j; q = (a, a + 1, a + W + 1, a + W); fs += [q, tuple(N1 + k for k in q[::-1])]
    m.bits.add(vs, fs, CLOTH, [0.45 + 0.4 * math.cos(j * 2.1) for _ in (0, 1) for r in rows for j in range(W)], bn)
def draped(m):      # a hood on his left head, its cloth over that shoulder and across to the right hip, a long panel before and behind; a bone plate on the other shoulder, banded bracers
    tg, HP, SP, CH, HD = unpack(m); W = 13
    for sg in (1, -1):       # (before, and behind)
        rows = []
        for i in range(17):
            t = i / 16; c = V((0.4 - 0.78 * t, 0, CH.z + 0.3 - (CH.z + 0.25 - HP.z) * t ** 0.9)); row = []
            for j in range(W):
                u = j / (W - 1) - 0.5; w = 0.3 + 0.34 * t; x, z = c.x - u * w * 0.9, c.z + u * w; h = K.hit(m.btree, V((x, -4 * sg, z)), V((0, sg, 0)))[0]
                row.append((h + V((0, -sg * (0.055 + 0.02 * math.cos(u * 26)), 0)), 'chest' if z > SP.z + 0.25 else 'chest+spine' if z > SP.z + 0.05 else 'spine+hips' if z > HP.z + 0.12 else 'hips') if h else None)
            if all(row): rows.append(row)
        cloth_(m, rows, lambda i, j: V((0, -sg, 0)))
        f = K.hit(m.btree, V((0, -4 * sg, HP.z + 0.06)), V((0, sg, 0)))[0] or HP
        cloth_(m, [[(f + V((0.27 * u * (1 + 0.12 * t), -sg * (0.075 + 0.05 * t + 0.02 * math.cos(u * 13) * min(1, t * 4)), 0.04 - (HP.z - 0.1) * t)), 'hips') for u in np.linspace(-1, 1, 13)] for t in np.linspace(0, 1, 8)], lambda i, j: V((0, -sg, 0)))
    N.girdle(m.bits, m.btree, HP.z + 0.1, 0.05, 0.09, 0.05, TRIM, 'hips', far=1.4, n=30)
    o = m.hp(0.19, 0.03, 0.0); rows = []; fw = V((0, -1, -0.1)).normalized(); rt = V((1, 0, 0)); up = rt.cross(fw); up = up if up.z > 0 else -up       # the hood, drawn round from the brow
    for i in range(7):
        th = math.radians(66 + 114 * i / 6); row = []
        for j in range(21):
            a = math.tau * j / 20; q = fw * math.cos(th) + (rt * math.sin(a) + up * math.cos(a)) * math.sin(th); h = K.hit(m.htree, o + q * 1.2, -q)[0]; r = min((h - o).length if h else 0.2, 0.3) + 0.045 + 0.03 * max(0, q.z) * (i < 5); row.append((o + q * r, 'head'))
        rows.append(row)
    cloth_(m, rows, lambda i, j: (rows[i][j][0] - o).normalized())
    lathe(m, V((o.x, o.y + 0.02, CH.z + 0.16)), V((0.35, 0, 1)), [(0, 0.42), (0.08, 0.36), (0.18, 0.26), (0.28, 0.2)], CLOTH, 'chest', 18)
    pad(m, -1, 'r', (-0.06, 0.0, 0.1), 0.3, 0.2, 0.1, FUR, TRIM); u = bh('upperarm.r'); [tg(u + V((-0.02 - 0.12 * j, -0.02, 0.27 - 0.02 * j)), (-0.7 - 0.2 * j, 0, 1), 0.24 - 0.03 * j, 0.07, CLAW, 'upperarm.r', rings=4) for j in range(3)]
    for s, x in SIDES:
        for t in (0.2, 0.45, 0.7): m.cuff(f'lowerarm.{x}', t, t + 0.24, 0.06, 0.13, TRIM, sides=16)
        c, d, r = m.on(f'lowerarm.{x}', 0.92); [tg(c + V((0.02 * s, dy, 0)), V((0.6 * s, dy * 3, 0)) + d * 0.8, 0.2, 0.05, CLAW, f'lowerarm.{x}', rings=3) for dy in (-0.1, 0.0, 0.1)]
@form
def rareogresage(): ogre_('Rareogresage', ((28, 48, 110), (72, 112, 188), (140, 180, 232)), ((90, 10, 10), (184, 34, 28), (236, 96, 76)), (214, 116, 40), True, drape=draped)


# ---- Moonkin ----
MK = dict(leg=1.7, spine=1.4, sh=0.42, arm=1.75, w=1.4, ak=1.25, lk=1.6, hk=1.35, fk=1.6, waist=1.2, toes=3, fingers=3, wide=1.6, hump=1.0, belly=1.2, bend={'spine': 3, 'chest': 14, 'head': -14}, more=lambda m, bl: [bl(m.HP.lerp(m.CH, t) + V((0, -0.03, 0)), r, 1.12, 1.0, 1) for t, r in ((-0.1, 0.4), (0.12, 0.45), (0.35, 0.45), (0.6, 0.4), (0.85, 0.33))])
def moonkin_(name, C, caster, coats=None, druid='', orbs=None):   # (`druid`: a player Druid's form, silver discs for charms; the Tauren's with a bull's horns)
    orbs = caster if orbs is None else orbs
    m = make(name, MK); tg, HP, SP, CH, HD = unpack(m); k = 1.45
    def sculpt(hb): hb(0, 0.04, 0.05, 0.13, 1.0, 1.1, 1.0); hb(0, -0.05, 0.02, 0.095, 1.0, 1.05, 1.0); hb(0, -0.04, -0.09, 0.09, 1.0, 1.05, 0.9); [(hb(0.055 * s, -0.09, 0.075, 0.036, 1.3, 1, 0.6), hb(0.06 * s, -0.115, 0.035, 0.024, neg=True)) for s in (1, -1)]
    m.head((0, -0.24, 0.05), sculpt, k, ratio=0.2, smooth=2); hp = m.hp; m.eyes(0.058, 0.035, (0.02, 0.012, 0.016), -0.3)
    tg(hp(0, -0.1, 0.05), (0, -1, -0.12), 0.2 * k, 0.062 * k, NOSE, bend=V((0, 0.1, -1)), bendk=1.5, rings=8, sides=9, profile=lambda t: 1.0 - 0.85 * t ** 1.8); tg(hp(0, -0.09, -0.045), (0, -1, -0.5), 0.14 * k, 0.06 * k, NOSE, rings=6, sides=8, flat=0.6); m.ball(hp(0, -0.12, -0.015), tuple(q * k for q in (0.04, 0.06, 0.028)), MOUTH, 'head', g=0.2)
    for s in (1, -1):
        if druid == 'tauren':
            A = [hp(0.03 * s, 0.03, 0.11), hp(0.13 * s, 0.03, 0.175), hp(0.27 * s, 0.02, 0.19), hp(0.4 * s, 0.0, 0.14), hp(0.47 * s, -0.02, 0.05)]; pipe(m, [curve_(A, i / 23) for i in range(24)], lambda t: 0.062 * k * (1 - 0.86 * t ** 1.5), CLAW, 'head', sides=9)
        else: A = [hp(0.07 * s, 0.03, 0.12), hp(0.18 * s, 0.06, 0.22), hp(0.36 * s, 0.08, 0.3), hp(0.45 * s, 0.06, 0.46), hp(0.38 * s, 0.02, 0.66)]; pipe(m, [curve_(A, i / 23) for i in range(24)], lambda t: 0.042 * k * (1 - 0.7 * t), CLAW, 'head', sides=7); [tg(curve_(A, t), d, L * k, 0.066, CLAW, bend=V((0, 0, 1)), bendk=0.8, rings=6) for t, d, L in ((0.2, (0.1 * s, -0.8, 0.7), 0.26), (0.38, (-0.1 * s, 0.1, 1), 0.3), (0.55, (1 * s, 0.0, 0.5), 0.26), (0.75, (0.9 * s, 0.1, 0.8), 0.2))]
        tg(hp(0.11 * s, 0.03, 0.04), (1 * s, 0.35, 0.2), 0.22 * k, 0.085 * k, HEAD, flat=0.4, rings=6, profile=lambda t: 0.7 + 0.9 * t - 1.5 * t ** 2.2); [tg(hp(0.05 * s + 0.015 * j * s, -0.06, -0.12), (0.2 * s, -0.3, -1), 0.26 * k, 0.045 * k, FUR, part=m.hair, flat=0.5, rings=5) for j in range(3)]
    # the belly: rows of short broad feathers lapped like tiles, each row over the one below
    for i in range(6):
        z = HP.z - 0.02 + 0.13 * i
        for j in range(7): a = (j - 3 + 0.5 * (i % 2)) * 0.27; p, q = m.at(a, z); p is not None and abs(p.x) < 0.42 and tg(p - q * 0.03, q * 0.2 + V((0, 0, -1)), 0.27, 0.2, BONE, 'hips' if z < HP.z + 0.15 else 'spine' if z < CH.z - 0.1 else 'chest', part=m.hair, flat=0.22, rings=5, sides=8, profile=lambda t: 1.05 - 0.85 * t ** 2.6)
    # the mantle: dark, ragged-edged, over the shoulders and breast, charms hung round its hem with a feather under each
    for i, (z, L, w) in enumerate(((HD.z - 0.02, 0.34, 0.17), (CH.z + 0.13, 0.34, 0.19), (CH.z + 0.0, 0.32, 0.18))):
        for j in range(16): a = math.tau * (j + 0.5 * (i % 2)) / 16; p, q = m.at(a, z); p = p if p is None or abs(p.x) < 0.46 else V((math.copysign(0.44, p.x), p.y, z)); p is not None and tg(p - q * 0.01, q * 0.4 + V((0, 0, -1)), L, w, COVER, 'chest', part=m.hair, flat=0.35, rings=4)
    for a in (-1.35, -0.8, -0.3, 0.3, 0.8, 1.35): p, q = m.at(a, CH.z - 0.12 - 0.1 * math.cos(a)); p = p if p is not None and abs(p.x) < 0.5 else (V((math.copysign(0.46, a), -0.2, CH.z - 0.02))); p = p + q * 0.07; m.ball(p + q * 0.07, (0.08, 0.055, 0.09), CHARM, 'chest', None, 0.8, 9, 7); [m.ball(p + q * 0.115 + V((0.024 * j, 0, 0.012)), 0.014, MOUTH, 'chest', None, 0, 6, 4) for j in (() if druid else (-1, 1))]; tg(p + q * 0.07 + V((0, 0, -0.06)), q * 0.1 + V((0, 0, -1)), 0.32, 0.08, LEGS if druid else QUILL_, 'chest', flat=0.3, rings=6)
    for s, x in SIDES:      # the arms: long feathers off the outside from shoulder to wrist, longest at the elbow
        for bn, ts, Ls in ((f'upperarm.{x}', (0.15, 0.45, 0.75), (0.42, 0.52, 0.6)), (f'lowerarm.{x}', (0.0, 0.25, 0.5, 0.75), (0.66, 0.64, 0.56, 0.44))):
            for t, L in zip(ts, Ls): c, d, r = m.on(bn, t); [tg(c + V((0, math.sin(a), math.cos(a))) * r * 0.85, d * 0.9 + V((0, math.sin(a), math.cos(a))) * 0.62, L * (1 - 0.18 * abs(a)), 0.13, QUILL_, bn, part=m.hair, flat=0.3, rings=6, bend=d, bendk=0.35, profile=lambda t: 0.75 + 0.7 * t - 1.35 * t ** 3) for a in (-0.7, 0.0, 0.7)]
        locks(m, f'upperleg.{x}', (0.4, 0.75), 0.2, 0.13, HIDE, n=9, out=0.25, down=0.95); locks(m, f'lowerleg.{x}', (0.1, 0.45), 0.2, 0.13, HIDE, n=9, out=0.3, down=0.95)
        if orbs: m.ball(bt(f'hand.{x}') + V((0.1 * s, -0.02, -0.12)), 0.1, GLOW, f'hand.{x}', g=0.8, seg=12)
    m.claws(0.2, 0.05, n=3, spread=0.13, pid=SPINE); m.toeclaws(0.22, 0.06, 3, SPINE)
    def paint(b, C):
        f = HR3(b, C['fur']); dk = HR3(b, C['dark']); pa = HR3(b, C['pale']); q = b.cells_(9.0) if hasattr(b, 'cells_') else 0; body = mix(f, dk, ss(CH.z - 0.1, CH.z + 0.02, b.z) * (b.ax < 0.5)); body = mix(body, pa, ss(0.36, 0.28, b.ax) * (b.front > 0.1) * (b.z < CH.z - 0.02) * 0.9); body = mix(body, rgb(*C['foot']) * b.occ, ss(bh('hand.l').x - 0.1, bh('hand.l').x + 0.05, b.ax) * 0.8); hd = mix(dk, pa, ss(-0.02, -0.09, (b.z - m.HC.z) / k) * 0.75); hd = mix(hd, rgb(10, 8, 12), np.exp(-(((b.ax - 0.058 * k) / 0.045) ** 2 + ((b.z - m.HC.z - 0.035 * k) / 0.035) ** 2)) * (b.front > 0) * 0.5)
        wing = mix(mix(f, dk, 0.15), pa, ss(0.35, 0.85, b.g)); beard = pa
        if 'wing' in C: w3 = HR3(b, C['wing']); wing = mix(w3, rgb(*C['tip']) * b.occ, ss(0.72, 0.86, b.g)); beard = HR3(b, C['beard']); hd = mix(hd, beard, ss(0.0, -0.08, (b.z - m.HC.z) / k))
        return b.layer(body, ((LEGS, mix(f, rgb(*C['foot']) * b.occ, ss(0.24, 0.12, b.z))), (HEAD, hd), (FUR, beard), (HIDE, mix(f, pa, ss(0.6, 1, b.g) * 0.35)), (BONE, mix(mix(pa, f, 0.28), rgb(*C['pale'][2]) * b.occ, ss(0.1, 0.95, b.g) * 0.8)), (COVER, mix(dk, rgb(*C['dark'][0]), ss(0.2, 0.0, b.g) * 0.5)), (QUILL_, wing), (CHARM, C3(b, C['charm'])), (NOSE, b.horn(*[rgb(*c) for c in C['beak']])), (CLAW, b.horn(*[rgb(*c) for c in C['antler']])), (SPINE, b.horn(rgb(30, 28, 34), rgb(82, 80, 92), rgb(168, 166, 176))), (MOUTH, one_(b, 90, 20, 26)), (GLOW, mix(rgb(120, 190, 255), rgb(240, 250, 255), b.g)), (EYE, one_(b, *C['eye']))))
    if coats: coated(m, paint, {'base': C, **coats}, 'base', glow=[EYE], strength=0.6)
    else: m.paint(FORM, lambda b: paint(b, C), glow=[EYE, GLOW], strength=0.6)
@form
def moonkin(): moonkin_('Moonkin', dict(fur=((84, 48, 14), (166, 106, 44), (222, 166, 92)), dark=((28, 16, 12), (72, 46, 36), (126, 92, 74)), pale=((132, 122, 110), (214, 206, 192), (252, 248, 238)), foot=(178, 112, 34), charm=((78, 84, 84), (158, 166, 162), (222, 228, 222)), beak=((150, 80, 10), (234, 160, 40), (255, 220, 120)), antler=((82, 72, 64), (158, 146, 132), (222, 212, 196)), eye=(255, 210, 60)), False,
    {'owlbeast': dict(fur=((96, 14, 6), (196, 48, 20), (246, 120, 60)), dark=((8, 12, 24), (30, 38, 62), (76, 88, 124)), pale=((150, 96, 34), (236, 188, 96), (255, 238, 180)), foot=(222, 104, 28), charm=((90, 88, 84), (170, 168, 160), (232, 230, 222)), beak=((24, 24, 34), (66, 66, 84), (136, 136, 156)), antler=((18, 18, 28), (52, 54, 74), (118, 120, 146)), eye=(255, 160, 40))})
@form
def moonkincaster(): moonkin_('Moonkincaster', dict(fur=((6, 50, 70), (22, 122, 146), (90, 200, 210)), dark=((8, 12, 44), (24, 40, 104), (66, 96, 176)), pale=((40, 110, 160), (130, 208, 236), (224, 250, 255)), foot=(30, 130, 150), charm=((14, 70, 30), (46, 144, 72), (130, 218, 130)), beak=((30, 80, 130), (96, 170, 214), (190, 232, 250)), antler=((24, 70, 110), (76, 142, 180), (160, 212, 232)), eye=(210, 255, 90)), True)
# A player Druid's Moonkin Form (docs/raid-encounters.md), as the Faction Champions': the Night Elf's in dark blue over plum with antlers, the Tauren's tawny
# with white wings tipped in orange and a bull's horns. (FORMS' names are the models'.)
SILVER = ((92, 100, 106), (174, 184, 190), (236, 242, 244))
@form
def moonkin_nightelf(): moonkin_('Moonkin_nightelf', dict(fur=((44, 24, 40), (104, 66, 88), (160, 116, 134)), dark=((6, 16, 26), (20, 44, 60), (58, 98, 116)), pale=((96, 122, 118), (178, 198, 188), (232, 242, 230)), foot=(122, 84, 100), charm=SILVER, beak=((16, 14, 22), (52, 48, 62), (112, 106, 124)), antler=((64, 52, 40), (136, 118, 94), (196, 180, 152)), eye=(255, 226, 60), wing=((8, 20, 30), (24, 54, 70), (62, 108, 124)), tip=(40, 84, 98), beard=((8, 20, 30), (26, 56, 74), (66, 108, 124))), True, druid='nightelf', orbs=False)
@form
def moonkin_tauren(): moonkin_('Moonkin_tauren', dict(fur=((70, 44, 16), (142, 98, 42), (196, 150, 82)), dark=((24, 14, 8), (62, 38, 22), (112, 76, 48)), pale=((140, 126, 100), (218, 208, 184), (252, 248, 236)), foot=(196, 128, 40), charm=SILVER, beak=((150, 78, 8), (238, 158, 34), (255, 216, 104)), antler=((44, 36, 30), (112, 98, 84), (172, 156, 136)), eye=(255, 236, 150), wing=((150, 140, 116), (222, 214, 194), (252, 248, 238)), tip=(214, 124, 36), beard=((150, 144, 134), (220, 216, 206), (252, 250, 246))), True, druid='tauren', orbs=False)


# ---- Murlocs ----
ML = dict(leg=1.5, spine=1.15, sh=0.32, arm=2.05, w=0.92, ak=0.66, lk=0.74, hk=1.6, fk=1.75, waist=0.72, toes=3, fingers=3, wide=1.9, digi=1.6, hump=0.9, bend={'spine': 30, 'chest': 40, 'head': -48})
def murloc_(name, C, caster):
    m = make(name, ML); tg, HP, SP, CH, HD = unpack(m); k = 2.0
    def sculpt(hb):      # all head: a flat skull running straight into the back, a mouth from side to side
        hb(0, 0.09, 0.04, 0.12, 1.1, 1.2, 0.95); hb(0, -0.02, 0.015, 0.115, 1.12, 1.15, 0.8); hb(0, -0.12, -0.01, 0.085, 1.25, 1.1, 0.7); hb(0, -0.03, -0.095, 0.11, 1.12, 1.25, 0.5); hb(0, -0.12, -0.105, 0.08, 1.2, 1.1, 0.45); hb(0, -0.13, -0.058, 0.085, 1.6, 1.3, 0.28, neg=True, stiff=4)
        for s in (1, -1): hb(0.098 * s, -0.055, 0.045, 0.05, 0.9, 1.05, 1.0)
    m.head((0, -0.18, -0.1), sculpt, k, ratio=0.2, smooth=2); hp = m.hp; m.ball(hp(0, -0.08, -0.058), tuple(q * k for q in (0.1, 0.1, 0.026)), MOUTH, 'head', g=0.2); teeth(m, 0.105, -0.185, -0.035, 13, 0.03, 0.013, False, 1.0); teeth(m, 0.095, -0.18, -0.085, 12, 0.03, 0.013, True, 1.0)
    for s in (1, -1): m.ball(hp(0.122 * s, -0.072, 0.052), tuple(q * k for q in (0.032, 0.042, 0.042)), EYE, 'head', g=1, seg=14, rings=9); m.ball(hp(0.145 * s, -0.09, 0.052), tuple(q * k for q in (0.012, 0.016, 0.026)), MOUTH, 'head', g=0); m.ball(hp(0.116 * s, -0.062, 0.078), tuple(q * k for q in (0.042, 0.052, 0.03)), HEAD, 'head', g=0.5)
    # the spines: a row down the middle and one either side, longest over the shoulders, swept back
    B = [(hp(0, 0.05 + 0.05 * i, 0.13 - 0.005 * i), V((0, 0.35 + 0.1 * i, 1)), 'head') for i in range(2)] + [(p, d, 'chest' if i < 5 else 'spine') for i, (p, d) in enumerate(backline(m, 7, 0.0, 1.0))]
    for i, (p, d, bn) in enumerate(B):
        L = 0.86 * (0.6 + 0.4 * math.sin(math.pi * min(1, (i + 1) / 6))) * (1 if i < 7 else 0.75)
        for j in ((0,) if i < 1 else (-1, 0, 1)): tg(p + V((0.1 * j, 0, -0.03)), d.normalized() + V((0.4 * j, 0.35, 0.2)), L * (1 if j == 0 else 0.72), 0.046, FIN, bn, part=m.hair, rings=8, sides=6, bend=V((0, 1, -0.2)), bendk=0.55, profile=lambda t: 0.7 + 0.5 * t if t < 0.8 else 1.1 - (t - 0.8) * 4.5)
    for s, x in SIDES: [tg(bh(f'lowerarm.{x}') + V((0, 0.03, 0.04)), (0.2 * s * (1 + j), 0.5, 1 - 0.3 * j), 0.26, 0.05, FIN, f'lowerarm.{x}', part=m.hair, rings=5) for j in range(2)]
    m.claws(0.24, 0.075, n=3, spread=0.16, droop=0.7, pid=PAW); m.toeclaws(0.24, 0.085, 3, PAW, 0.1)
    if caster:
        hl = m.staff(-0.45, 0.85, 0.032, CORD, wob=0.05); y = hl(0, 1, 0) - hl(0, 0, 0); [tg(hl(0, 0.8, 0), hl(0.55 * math.cos(a), 1, 0.55 * math.sin(a)) - hl(0, 0, 0), 0.26, 0.11, BONE, 'hand.r', flat=0.4, bend=y, bendk=0.8, rings=6, sides=8) for a in np.linspace(0, 6.28, 6)[:-1]]; m.ball(hl(0, 0.98, 0), 0.09, GLOW, 'hand.r', g=0.9)
        p_ = [m.at(a, CH.z + 0.05 - 0.12 * math.cos(a)) for a in np.linspace(-0.8, 0.8, 7)]; [m.ball(p + q * 0.02, 0.04, BONE, 'chest', g=0.9, seg=8, rings=6) for p, q in p_ if p is not None and abs(p.x) < 0.3]
    else: hl = m.staff(-0.7, 0.85, 0.028, CORD, wob=0.03); m.blade(hl, [(-0.03, 0.03, 0.82), (-0.075, 0.075, 0.92), (-0.05, 0.05, 1.08), (-0.004, 0.004, 1.24)], METAL, th=0.022); [ring(m.bits, hl(0, q, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.028, 0.035, 0.012, LEATHER, 'hand.r') for q in (0.74, 0.8)]
    def paint(b):
        s0 = C3(b, C['skin'], 3.0); s0 = muscle(b, m, s0, rgb(*C['skin'][0]), 0.45); s0 = mix(s0, rgb(*C['skin'][0]), spots(b, 11.0, 0.24) * ss(0.0, 0.6, b.up) * 0.5); bl = rgb(*C['belly']) * b.occ; body = mix(s0, bl, ss(0.2, 0.08, b.ax) * ss(0.1, 0.6, b.front) * 0.8); body = mix(body, C3(b, C['back']), ss(-0.05, -0.55, b.front) * 0.75 * (b.ax < 0.35)); hand = C3(b, C['hand'], 3.0); body = mix(body, hand, ss(bh('lowerarm.l').x + 0.12, bh('hand.l').x - 0.02, b.ax))
        HC = m.HC; hd = mix(s0, bl, ss(-0.05, -0.085, (b.z - HC.z) / k) * 0.9); hd = mix(hd, C3(b, C['back']), ss(0.03, 0.1, (b.y - HC.y) / k) * ss(0.02, 0.06, (b.z - HC.z) / k) * 0.6); hd = mix(hd, rgb(*C['skin'][0]) * 0.6, ss(0.012, 0.005, np.abs((b.z - HC.z) / k + 0.038)) * (b.front > -0.4) * 0.5)
        lk = mix(s0, C3(b, C['back']), ss(0.35, 0.7, b.z) * 0.5); lg = mix(lk, hand, ss(0.42, 0.26, b.z)); ey = mix(rgb(*C['iris'][0]), rgb(*C['iris'][1]), ss(0.1, 0.9, b.g)); return b.layer(body, ((LEGS, lg), (HEAD, hd), (FIN, mix(C3(b, C['fin'], 3.0), rgb(*C['fin'][2]), ss(0.65, 1, b.g) * 0.6)), (PAW, hand), (BONE, C3(b, ((150, 120, 96), (226, 204, 178), (255, 246, 230)))), (CORD, C3(b, ((72, 48, 26), (150, 110, 66), (208, 168, 116)))), (LEATHER, C3(b, ((40, 24, 16), (98, 62, 42), (158, 112, 80)))), (METAL, MT(b, (90, 96, 104), (222, 226, 230))), (TOOTH, IV(b)), (MOUTH, one_(b, 40, 8, 16)), (GLOW, mix(rgb(110, 190, 255), rgb(236, 250, 255), b.g)), (EYE, ey * one(b))))
    m.paint(FORM, paint, glow=[EYE] + ([GLOW] if caster else []), strength=0.35)
@form
def murloc(): murloc_('Murloc', dict(skin=((44, 92, 14), (110, 176, 42), (182, 224, 96)), belly=(214, 222, 140), back=((6, 70, 62), (24, 146, 122), (100, 212, 174)), hand=((104, 10, 6), (206, 34, 20), (250, 112, 80)), fin=((100, 6, 8), (204, 26, 24), (250, 96, 72)), iris=((210, 60, 20), (255, 190, 90))), False)
@form
def tideseer(): murloc_('Tideseer', dict(skin=((8, 54, 104), (30, 124, 190), (104, 192, 236)), belly=(176, 214, 222), back=((50, 20, 100), (108, 52, 170), (170, 116, 220)), hand=((28, 90, 10), (92, 180, 34), (170, 234, 96)), fin=((130, 84, 4), (230, 178, 30), (255, 230, 120)), iris=((230, 150, 20), (255, 236, 130))), True)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
