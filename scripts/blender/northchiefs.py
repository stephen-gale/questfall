# The other bosses of Northrend's dungeons who aren't of a playable race (Steve, 2026-12-28: "Yes do all"), each on his kind's standard body
# (kinds.py) in his own WoW outfit, or on one of his own where WoW gave him one. The census: docs/dungeon-bosses.md.
#
#   skadi      Utgarde Pinnacle: a horned helm hung with ice, a pale plaited beard, a great fur mantle, everything frost-blue
#   skarvald   Utgarde Keep: a bare-chested builder, black dreadlocks and plaits, a horn on one shoulder, tattooed arms
#   bjarngrim  the Halls of Lightning: a golden iron vrykul in a runed leather kilt, vast spiked gauntlets, plaits to the waist
#   epoch      the Culling of Stratholme: an armoured dragonkin, horned plates over both shoulders. Coats: varos, deja
#   sladran    Gundrak: a cobra stood upright, green over a gold belly, gold wings of plate on his shoulders
#   xevozz     the Violet Hold: a hooded ethereal, violet light in his wraps, one spiked shoulder, a long scrolled robe
#   volkhan    the Halls of Lightning: the forge giant, smokestacks for a crown, a fire burning in his iron belly
#   garfrost   the Pit of Saron: a frost giant bowed under a mountain of ice and white fur, one arm all in spiked plate
#   krikthir   Azjol-Nerub: a nerubian seer, a wheel of shell behind his head, a robe, four long blade legs. Coat: nadox
#   amanitar   Ahn'kahet: a violet fungus giant under a pelt of dark moss, glowing caps on his back and wrists, feelers for a beard
#   svala      Utgarde Pinnacle: a val'kyr with no wings yet, blue-skinned, black steel and a black cape, cold light at her hands and feet
#
#   python scripts/blender/northchiefs.py <KayKit Adventurers dir> <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from northbosses import *
from northbosses import FORMS as _N, curve_
_N.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
def ramp3(b, c, k=5.0): return b.hide(*(rgb(*q) for q in c), k) * b.occ
def furr(b, c): return b.fur(*(rgb(*q) for q in c))
def metal(b, lo, hi): return b.metal(rgb(*lo), rgb(*hi))
def tail_(TL):      # a chain of bones on from the hips, through these points
    def bones(eb):
        h = eb['hips'].head.copy(); par = eb['hips']; P = [h] + [V((h.x + q[0], h.y + q[1], q[2] * h.z)) for q in TL]
        for i in range(len(P) - 1): a = eb.new(f'tail_{i}'); a.head = P[i]; a.tail = P[i + 1]; a.parent = par; par = a
    return bones
def sway(n, clips): [O.key(c, lambda t, a=a, k=k: {f'tail_{i}': ((0, 0, 1), a * (0.4 + 0.25 * i) * O.S(t, k, -0.13 * i)) for i in range(n)}) for c, a, k in clips]
def plaits(m, L=0.7):      # a moustache and a beard in plaits, one great one at the chin
    for s in (1, -1): rope(m, m.hp(0.055 * s, -0.16, -0.11), (0.12 * s, -0.35, -1), L * 0.85, 0.044); rope(m, m.hp(0.11 * s, -0.08, -0.08), (0.2 * s, -0.25, -1), L, 0.036); m.tg(m.hp(0.03 * s, -0.17, -0.05), (0.8 * s, -0.3, -0.6), 0.2, 0.038, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=0.9)
    rope(m, m.hp(0, -0.17, -0.12), (0, -0.42, -1), L * 1.1, 0.062, n=8); [m.tg(m.hp(0.04 * k, -0.15, -0.1), (0.12 * k, -0.4, -1), 0.26, 0.055, HAIR, part=m.hair) for k in (-1, 0, 1)]


@form
def skadi():
    m = stand('vrykul', 'Skadi'); tg, HP, CH, HD = m.tg, m.HP, m.CH, m.HD
    visage(m, 1.22, at=(0, -0.09, 0.15), brow=0.85, jaw=1.2, eye=(0.028, 0.011, 0.013), nose=1.15); hp = m.hp; plaits(m, 0.75)
    K.lathe(m.bits, hp(0, 0.02, 0.03), V((0, 0.05, 1)), [(0, 0.17), (0, 0.205), (0.09, 0.205), (0.18, 0.165), (0.25, 0.08), (0.28, 0.0)], PLATE, 'head', sides=14); ring(m.bits, hp(0, 0.015, 0.05), V((0, 0.05, 1)), 0.2, 0.06, 0.02, METAL, 'head', sides=16); tg(hp(0, -0.165, 0.09), (0, -0.05, -1), 0.17, 0.045, PLATE, flat=0.5, rings=4); [tg(hp(0, -0.14 + 0.08 * k, 0.2 + 0.03 * min(k, 2)), (0, 0.4 * k - 0.4, 1), 0.13, 0.05, METAL, rings=4) for k in range(4)]
    for s, x in SIDES:
        P = [hp(*p) for p in ((0.15 * s, 0.02, 0.11), (0.3 * s, 0.0, 0.1), (0.4 * s, -0.02, 0.2), (0.4 * s, -0.02, 0.36))]; pipe(m, [curve_(P, i / 11) for i in range(12)], lambda t: 0.07 * (1 - 0.88 * t ** 1.3), PLATE, 'head', sides=8)
        for k in range(5): c = curve_(P, 0.12 + 0.16 * k); tg(c - V((0, 0, 0.03)), (0, 0, -1), 0.2 + 0.09 * math.sin(k * 2.1), 0.03, WING, rings=4, sides=5)      # icicles
        u = bh(f'upperarm.{x}')
        for i in range(4):      # the mantle: rows of long fur from the neck down over the shoulder
            for k in range(6): a = -2.0 + 0.8 * k; tg(u + V(((-0.14 + 0.1 * i) * s, 0.16 * math.sin(a), 0.25 - 0.06 * i)), (0.85 * s, 0.75 * math.sin(a), -0.05 - 0.15 * i), 0.36, 0.13, FUR, 'chest' if i < 2 else f'upperarm.{x}', flat=0.4, rings=5, bend=V((0, 0, -1)), bendk=0.7)
        m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.045, 0.05, LEATHER, sides=11); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.05, 0.07, 0.022, PLATE, f'lowerarm.{x}', sides=11) for t in (0.06, 0.34, 0.62, 0.92)]
        m.cuff(f'lowerleg.{x}', 0.0, 1.0, 0.04, 0.03, LEATHER); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.04, 0.09, 0.022, PLATE, f'lowerleg.{x}', sides=11) for t in (0.2, 0.42, 0.64, 0.86)]; furtop(m, f'lowerleg.{x}', 0.02, 0.18, 0.07, 11)
    m.skirt(HP.z + 0.16, HP.z - 0.42, 0.32, 0.46, CLOTH, wave=0.05, folds=6, legs=0.9, rows=5); m.belt(0.16, 0.15, LEATHER, th=0.05); f = m.front(0, HP.z + 0.16) or HP; m.ball(f + V((0, -0.06, 0)), (0.11, 0.04, 0.11), METAL, 'hips', g=0.9); m.ball(f + V((0, -0.095, 0)), (0.06, 0.02, 0.06), PLATE, 'hips', g=0.3)
    N.panel(m.bits, [V((0, (m.at(math.pi, HP.z + 0.1)[0] or CH).y + 0.09 + 0.18 * t, CH.z + 0.15 - (CH.z - 0.35) * t)) for t in np.linspace(0, 1, 8)], 0.42, 0.03, CLOTH, 'chest', taper=-0.15)
    hl = m.staff(-0.75, 0.75, 0.032, LEATHER); [m.blade(hl, [(0.03 * q, 0.03 * q, 0.42), (0.18 * q, 0.42 * q, 0.44), (0.12 * q, 0.5 * q, 0.6), (0.18 * q, 0.42 * q, 0.78), (0.03 * q, 0.03 * q, 0.82)][::q], WING, th=0.04) for q in (1, -1)]; tg(hl(0, 0.75, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.4, 0.07, WING, 'hand.r', flat=0.4)
    def paint(b):
        sk = ramp3(b, ((30, 38, 62), (74, 92, 132), (132, 156, 196))); ic = ramp3(b, ((18, 36, 58), (52, 92, 130), (128, 184, 214)), 4.0); lt = ramp3(b, ((14, 22, 36), (44, 62, 90), (92, 122, 156)), 6.0)
        body = np.where((b.ax < abs(bh('upperarm.l').x) + 0.02) & (b.z > HP.z - 0.1), lt, sk); body = mix(body, ic, bands(np.mod(b.z, 0.15), (0.07,), 0.014) * 0.4 * (b.ax < 0.4)); cl = mix(ic, lt, np.maximum(ss(0.05, 0.03, np.abs(b.z - HP.z + 0.32)), ss(0.02, 0.01, np.abs(np.mod(np.arctan2(b.x, -b.y), 0.8) - 0.4) * 0.3)) * 0.7)
        return b.layer(body, ((LEGS, mix(sk, lt, 0.5)), (HEAD, facepaint(b, m, sk, rgb(14, 20, 36), rgb(70, 80, 116))), (HAIR, furr(b, ((90, 116, 146), (176, 206, 226), (244, 252, 255)))), (PLATE, metal(b, (24, 36, 54), (118, 150, 180))), (LEATHER, lt), (FUR, furr(b, ((22, 46, 80), (66, 118, 168), (150, 206, 238)))), (CLOTH, cl), (METAL, metal(b, (70, 90, 112), (220, 238, 248))), (WING, mix(rgb(120, 190, 230), rgb(236, 252, 255), b.g) * (0.6 + 0.4 * b.occ)), (EYE, rgb(110, 236, 255) * one(b))))
    m.paint(FORM, paint, strength=0.9)


@form
def skarvald():
    m = stand('vrykul', 'Skarvald'); tg, HP, CH, HD = m.tg, m.HP, m.CH, m.HD
    visage(m, 1.24, at=(0, -0.09, 0.15), brow=0.9, jaw=1.2, eye=(0.024, 0.01, 0.012), nose=1.15); hp = m.hp; plaits(m, 0.95); [rope(m, hp(0.13 * s, 0.0, 0.05), (0.3 * s, -0.2, -1), 0.85, 0.036) for s in (1, -1)]
    for k in range(15): a = math.tau * k / 15 * 2.4; r = 0.03 + 0.007 * k; tg(hp(r * math.sin(a), 0.03 + r * math.cos(a), 0.16), (0.9 * math.sin(a), 0.25 + 0.8 * math.cos(a), 1.0), 0.36 + 0.05 * (k % 3), 0.05, HAIR, part=m.hair, rings=6, bend=V((0.5 * math.sin(a), 0.5, -0.6)), bendk=0.7, profile=lambda t: 1 - 0.35 * t)      # dreadlocks, tied up and falling every way
    ring(m.bits, hp(0, 0.03, 0.185), V((0, 0.1, 1)), 0.075, 0.06, 0.02, LEATHER, 'head', sides=12)
    u = bh('upperarm.l'); [m.shell(1, 'l', (ox, 0, oz), (0.24 * q, 0.27 * q, 0.12 * q), PLATE if i else LEATHER, 0.35 + 0.3 * i, 0.6) for i, (ox, oz, q) in enumerate(((0.02, 0.07, 1.05), (0.1, 0.05, 0.95)))]; tg(u + V((0.1, -0.02, 0.17)), (0.8, 0, 0.75), 0.62, 0.12, BONE, 'upperarm.l', rings=9, bend=V((0.6, 0, -1)), bendk=1.3); ring(m.bits, u + V((0.15, -0.02, 0.21)), V((0.8, 0, 0.75)), 0.11, 0.07, 0.025, LEATHER, 'upperarm.l', sides=11)
    pts = [(m.front(0.28 - 0.5 * t, CH.z + 0.15 - 0.48 * t) or CH) + V((0, -0.025, 0)) for t in np.linspace(0, 1, 7)]; N.panel(m.bits, pts, 0.055, 0.02, LEATHER, ['chest'] * 4 + ['spine'] * 3)
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.12, 1.02, 0.03, 0.03, LEATHER, sides=11); ring(m.bits, *m.on(f'lowerarm.{x}', 0.14)[:2], m.on(f'lowerarm.{x}', 0.14)[2] + 0.03, 0.06, 0.025, LEATHER, f'lowerarm.{x}', sides=11); h = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.35); m.ball(h, (0.12, 0.12, 0.09), LEATHER, f'hand.{x}', g=0.3)
        m.cuff(f'lowerleg.{x}', 0.1, 1.0, 0.045, 0.035, LEATHER); c, d, r = m.on(f'lowerleg.{x}', 0.12); ring(m.bits, c, d, r + 0.05, 0.12, 0.03, PLATE, f'lowerleg.{x}', sides=11); [m.ball(m.on(f'lowerleg.{x}', t)[0] + V((0.05 * s, -m.on(f'lowerleg.{x}', t)[2] - 0.045, 0)), 0.024, METAL, f'lowerleg.{x}', g=1, seg=7, rings=5) for t in (0.35, 0.55, 0.75)]; m.cuff(f'upperleg.{x}', 0.25, 0.62, 0.03, 0.035, CLOTH, sides=10); m.cuff(f'upperleg.{x}', 0.6, 0.92, 0.03, 0.035, CLOTH, sides=10)
    boots(m, LEATHER); m.belt(0.12, 0.13, LEATHER, th=0.05); f = m.front(0, HP.z + 0.12) or HP; m.ball(f + V((0, -0.055, 0)), (0.08, 0.03, 0.07), METAL, 'hips', g=0.9)
    hl = m.staff(-0.55, 0.7, 0.036, LEATHER); X = (hl(1, 0, 0) - hl(0, 0, 0)).normalized(); K.lathe(m.bits, hl(-0.32, 0.72, 0), X, [(0, 0.0), (0, 0.15), (0.05, 0.19), (0.2, 0.19), (0.23, 0.14), (0.41, 0.14), (0.44, 0.19), (0.59, 0.19), (0.64, 0.15), (0.64, 0.0)], PLATE, 'hand.r', sides=8); ring(m.bits, hl(0, 0.72, 0), X, 0.145, 0.1, 0.025, METAL, 'hand.r', sides=8)
    def paint(b):
        sk = ramp3(b, ((96, 56, 36), (190, 130, 94), (238, 190, 150))); sk = muscle(b, m, sk, rgb(100, 52, 34), 0.7); ua = abs(bh('upperarm.l').x); tat = ss(0.55, 0.7, np.abs(np.sin(b.z * 46 + 3 * np.sin(b.ax * 30)))) * (b.ax > ua + 0.08); tat = np.maximum(tat, ss(0.6, 0.75, np.abs(np.sin(b.z * 30 + 5 * b.ax))) * (b.ax > 0.18) * (b.ax < ua) * (b.z < CH.z) * (b.front > 0)); sk = mix(sk, rgb(126, 34, 22) * b.occ, tat * 0.65)
        lt = ramp3(b, ((18, 12, 10), (54, 38, 32), (102, 78, 64)), 6.0); br = ramp3(b, ((44, 28, 14), (112, 80, 46), (172, 134, 88)), 6.0); br = mix(br, rgb(50, 30, 18) * b.occ, ss(0.62, 0.7, np.sin(b.z * 40 + 9 * b.ax)) * 0.7)
        return b.layer(sk, ((LEGS, br), (HEAD, facepaint(b, m, ramp3(b, ((96, 56, 36), (196, 138, 102), (240, 196, 158))), rgb(40, 20, 16), rgb(130, 70, 56))), (HAIR, furr(b, ((10, 8, 8), (44, 34, 30), (96, 78, 68)))), (LEATHER, lt), (PLATE, ramp3(b, ((58, 44, 34), (136, 110, 86), (204, 180, 150)))), (CLOTH, br * 1.12), (BONE, b.horn(rgb(66, 42, 26), rgb(150, 116, 82), rgb(226, 200, 160), rings=50)), (METAL, metal(b, (80, 62, 44), (214, 184, 138))), (EYE, rgb(110, 70, 40) * one(b))))
    m.paint(FORM, paint, glow=[])


@form
def bjarngrim():
    m = stand('vrykul', 'Bjarngrim'); tg, HP, CH, HD = m.tg, m.HP, m.CH, m.HD
    visage(m, 1.24, at=(0, -0.08, 0.16), brow=0.95, jaw=1.2, eye=(0.03, 0.011, 0.014), nose=1.15); hp = m.hp; K.ellipsoid(m.hair, hp(0, 0.05, 0.1), (0.17, 0.18, 0.14), HAIR, 'head', seg=13, rings=8, g=0.6); crop(m, 13, 0.42, 0.075, 2.1, e=0.12, drop=0.9); plaits(m, 0.62); [rope(m, hp(0.13 * s, -0.03, 0.02), (0.25 * s, -0.25, -1), 0.7, 0.042) for s in (1, -1)]
    for s, x in SIDES:      # gauntlets like buckets, a fin and spikes standing off the elbow
        m.cuff(f'lowerarm.{x}', 0.1, 1.05, 0.13, 0.06, PLATE, th=0.05, sides=9); c, d, r = m.on(f'lowerarm.{x}', 0.1); ring(m.bits, c, d, r + 0.13, 0.07, 0.035, LEATHER, f'lowerarm.{x}', sides=9); tg(c + V((0, 0.02, r + 0.1)), -d * 0.8 + V((0, 0.1, 0.8)), 0.42, 0.18, PLATE, f'lowerarm.{x}', flat=0.35, rings=5); c, d, r = m.on(f'lowerarm.{x}', 0.85); spikes(m, c, [V((0, math.sin(a), math.cos(a))) * (r + 0.1) for a in (-1.2, 0.0, 1.2, 2.4)], 0.2, 0.06, METAL, f'lowerarm.{x}') if False else [tg(c + V((0, math.sin(a), math.cos(a))) * (r + 0.06), V((0, math.sin(a), math.cos(a))) + d * 0.3, 0.2, 0.065, METAL, f'lowerarm.{x}', rings=4) for a in (-1.2, -0.1, 1.0)]
        c, d, r = m.on(f'lowerarm.{x}', 0.45); rune(m, [c + d * a + V((0, -r - 0.135, z)) for a, z in ((-0.14, 0.1), (-0.02, 0.07), (0.03, -0.02), (-0.06, -0.08))], f'lowerarm.{x}', r=0.017)
        m.cuff(f'lowerleg.{x}', -0.02, 1.0, 0.07, 0.045, PLATE, th=0.04, sides=9); L_ = lambda t, a: m.on(f'lowerleg.{x}', t)[0] + V((math.sin(a), -math.cos(a), 0)) * (m.on(f'lowerleg.{x}', t)[2] + 0.085 - 0.02 * t)
        for a0 in (-0.7, 0.15): rune(m, [L_(0.05, a0 + 0.3), L_(0.25, a0), L_(0.55, a0 + 0.1), L_(0.7, a0 + 0.5), L_(0.95, a0 + 0.45)], f'lowerleg.{x}', r=0.016)
    boots(m, PLATE); m.skirt(HP.z + 0.2, HP.z - 0.5, 0.33, 0.52, CLOTH, wave=0.03, folds=6, legs=0.9, rows=6); m.belt(0.2, 0.14, LEATHER, th=0.045)
    S = lambda a, z: (lambda p: (p[0] or HP) + (p[1] or V((0, -1, 0))) * (0.035 + 0.13 * max(0, (HP.z + 0.16 - z) / 0.62)))(m.at(a, max(z, HP.z - 0.05), m.wtree))
    KY = S(0, HP.z).y - 0.07
    for s in (1, -1): rune(m, [V((0.0, KY - 0.09, HP.z + 0.06)), V((0.13 * s, KY - 0.08, HP.z + 0.08)), V((0.17 * s, KY - 0.07, HP.z - 0.06)), V((0.0, KY - 0.13, HP.z - 0.17))], 'hips', r=0.022); rune(m, [V((0.17 * s, KY - 0.07, HP.z - 0.06)), V((0.27 * s, KY - 0.03, HP.z - 0.05)), V((0.29 * s, KY - 0.05, HP.z - 0.27)), V((0.38 * s, KY + 0.03, HP.z - 0.28))], 'hips', r=0.02)
    m.ball(m.front(0, HP.z + 0.03) + V((0, -0.05, -0.02)), (0.14, 0.05, 0.13), PLATE, 'hips', g=0.5); tg(V((0, S(0, HP.z).y - 0.05, HP.z - 0.04)), (0, -0.12, -1), 0.26, 0.24, PLATE, 'hips', flat=0.2, rings=4, profile=lambda t: 1 - t ** 2)
    hl = m.staff(-0.2, 0.2, 0.034, LEATHER); m.blade(hl, [(-0.2, 0.2, 0.2), (-0.09, 0.09, 0.28), (-0.11, 0.11, 0.7), (-0.12, 0.12, 1.2), (0, 0, 1.5)], METAL, th=0.045); rune(m, [hl(0, 0.35, 0.045), hl(0.035, 0.6, 0.05), hl(-0.035, 0.8, 0.05), hl(0, 1.1, 0.045)], 'hand.r', r=0.013)
    def paint(b):
        n = b.noise(4.0, 3, 5); sk = metal(b, (40, 27, 14), (188, 146, 84)); sk = mix(sk, ramp3(b, ((44, 29, 14), (124, 90, 48), (200, 158, 96))), 0.6); sk = muscle(b, m, sk, rgb(74, 44, 18), 0.75); sk = mix(sk, rgb(84, 98, 72) * b.occ, ss(0.58, 0.75, n) * 0.4)
        lt = ramp3(b, ((18, 14, 16), (58, 46, 46), (108, 90, 84)), 6.0); body = np.where((b.z < HP.z + 0.28) & (b.ax < 0.45), lt, sk)
        return b.layer(body, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(40, 24, 12), rgb(110, 66, 34))), (HAIR, furr(b, ((34, 20, 12), (88, 58, 34), (156, 114, 72)))), (PLATE, mix(lt, metal(b, (30, 24, 28), (130, 114, 112)), 0.5)), (CLOTH, lt), (LEATHER, ramp3(b, ((40, 24, 16), (104, 70, 46), (164, 122, 84)))), (METAL, metal(b, (80, 76, 80), (220, 216, 214))), (GLOW, mix(rgb(20, 150, 230), rgb(120, 230, 255), b.g) * one(b)), (EYE, rgb(120, 236, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.8)


@form
def epoch():
    TL = [(0, 0.55, 0.8), (0, 1.05, 0.62), (0, 1.55, 0.52), (0, 2.1, 0.54)]; m = stand('drakonid', 'Epoch', bones=tail_(TL)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):      # a dragon's face: heavy brows, a hooked snout, jaw spines
        hb(0, 0.02, 0.05, 0.14, 1.0, 1.15, 0.95); hb(0, -0.13, 0.0, 0.1, 1.0, 1.35, 0.8); hb(0, -0.27, -0.03, 0.07, 1.1, 1.05, 0.85); hb(0, -0.15, -0.12, 0.072, 1.1, 1.7, 0.5); hb(0, 0.06, -0.12, 0.13, 1, 1, 1.2)
        for s in (1, -1): hb(0.072 * s, -0.12, 0.09, 0.045, 1.1, 1.5, 0.7); hb(0.065 * s, -0.19, 0.04, 0.03, 1.2, 1.1, 0.7, neg=True); hb(0.038 * s, -0.33, 0.0, 0.026); hb(0.1 * s, -0.03, -0.06, 0.065, 0.8, 1.2, 1.1)
        hb(0, -0.24, -0.082, 0.05, 2.0, 1.7, 0.24, neg=True)
    m.head((0, -0.22, 0.04), sculpt, 1.4); hp = m.hp; m.eyes(0.066, 0.047, (0.034, 0.018, 0.018), -0.45)
    hn = lambda P, r, bone, pid=BONE, n=13: pipe(m, [curve_([V(q) for q in P], i / (n - 1)) for i in range(n)], lambda t: r * (1 - 0.94 * t ** 1.6), pid, bone, sides=7)
    for s, x in SIDES:
        hn([hp(*p) for p in ((0.07 * s, 0.0, 0.13), (0.13 * s, 0.09, 0.3), (0.17 * s, 0.12, 0.48), (0.16 * s, 0.05, 0.64))], 0.075, 'head'); hn([hp(*p) for p in ((0.12 * s, 0.05, 0.06), (0.24 * s, 0.12, 0.16), (0.32 * s, 0.12, 0.32))], 0.05, 'head')
        for k in range(3): tg(hp(0.1 * s, 0.02, 0.0 - 0.07 * k), (0.9 * s, 0.4, -0.1 - 0.4 * k), 0.24, 0.05, BONE, rings=5)
        for k in range(4): tg(hp(0.06 * s, -0.31 + 0.065 * k, -0.045), (0.1 * s, -0.05, -1), 0.08, 0.02, CLAW, sides=4, rings=3); tg(hp(0.05 * s, -0.28 + 0.065 * k, -0.108), (0.1 * s, -0.05, 1), 0.07, 0.018, CLAW, sides=4, rings=3)
        u = bh(f'upperarm.{x}')      # a great curved shield of plate over each shoulder, higher than his head, rimmed, horns standing off it
        for i, (dx, dz, q) in enumerate(((0.02, 0.2, 1.0), (0.16, 0.1, 1.0), (0.28, -0.04, 0.88))): m.shell(s, x, (dx, 0.04, dz), (0.3 * q, 0.42 * q, 0.17 * q), PLATE, 0.3 + 0.3 * i, 0.55, bone='chest'); ring(m.bits, u + V(((dx + 0.06) * s, 0.04, dz - 0.01)), V((0.75 * s, 0, 1)), 0.33 * q, 0.06, 0.03, METAL, 'chest', sides=16)
        pts = [(u.x + a * s, u.z + c) for a, c in ((-0.14, 0.2), (0.3, 0.16), (0.42, 0.42), (0.26, 0.68), (0.02, 0.74), (-0.12, 0.5))]; slab(m, pts[::s], u.y + 0.12, u.y + 0.24, PLATE, 'chest', 0.86)
        cord_ = [V((a, u.y + 0.1, c)) for a, c in pts[1:]]; pipe(m, [curve_(cord_, i / 15) for i in range(16)], lambda t: 0.034, METAL, 'chest', sides=6)
        for a, y, c, d_, L, r in ((0.24, 0.1, 0.62, (0.35, 0.05, 1), 0.62, 0.085), (0.0, 0.12, 0.7, (-0.1, 0.1, 1), 0.72, 0.09), (0.4, 0.08, 0.4, (1, -0.1, 0.7), 0.55, 0.08), (0.3, -0.16, 0.16, (0.8, -0.7, 0.5), 0.42, 0.07), (0.12, -0.3, 0.2, (0.3, -1, 0.7), 0.36, 0.065)): tg(u + V((a * s, y, c)), (d_[0] * s, d_[1], d_[2]), L, r, BONE, 'chest', rings=8, bend=V((-0.4 * s, 0, 1)), bendk=0.5)
        m.cuff(f'lowerarm.{x}', 0.05, 0.95, 0.07, 0.05, PLATE, sides=11); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.075, 0.06, 0.028, METAL, f'lowerarm.{x}', sides=11) for t in (0.08, 0.92)]; m.ball(m.on(f'lowerarm.{x}', 0.5)[0] + V((0, -m.on(f'lowerarm.{x}', 0.5)[2] - 0.05, 0.02)), (0.09, 0.05, 0.08), GLOW, f'lowerarm.{x}', g=0.8)
        m.cuff(f'lowerleg.{x}', -0.05, 0.6, 0.07, 0.05, PLATE, sides=10); ring(m.bits, *m.on(f'lowerleg.{x}', 0.0)[:2], m.on(f'lowerleg.{x}', 0.0)[2] + 0.08, 0.07, 0.03, METAL, f'lowerleg.{x}', sides=11); c, d, r = m.on(f'lowerleg.{x}', 0.05); tg(c + V((0, -r - 0.03, 0)), (0.1 * s, -0.7, 0.8), 0.24, 0.07, BONE, f'lowerleg.{x}')
    m.claws(0.19, 0.05, n=4, spread=0.13); m.toeclaws(0.3, 0.085); m.band(CH.z - 0.04, 0.2, PLATE, 'chest', most=0.62); f = m.front(0, CH.z) or CH; m.ball(f + V((0, -0.06, 0)), (0.1, 0.05, 0.1), GLOW, 'chest', g=0.9); ring(m.bits, f + V((0, -0.05, 0)), V((0, 1, 0)), 0.1, 0.05, 0.03, METAL, 'chest', sides=12)
    m.belt(0.08, 0.15, PLATE, th=0.05); f = m.front(0, HP.z + 0.08) or HP; N.panel(m.bits, [V((0, f.y - 0.07 - 0.05 * t, HP.z + 0.12 - (HP.z - 0.12) * t)) for t in np.linspace(0, 1, 8)], 0.18, 0.025, CLOTH, 'hips', taper=0.25); N.panel(m.bits, [V((0, HP.y + 0.32 + 0.06 * t, HP.z + 0.08 - 0.5 * t)) for t in np.linspace(0, 1, 6)], 0.18, 0.025, CLOTH, 'hips', taper=0.2)
    P = [curve_([HP + V((0, 0.0, 0.04)), HP + V((0, 0.14, 0))] + [V((HP.x + q[0], HP.y + q[1], q[2] * HP.z)) for q in TL], i / 19) for i in range(20)]; pipe(m, P, lambda t: 0.27 * (1 - t) ** 0.8 + 0.012, LEGS, ['hips'] + [f'tail_{i}' for i in range(4)], sides=12)
    for i in range(3, 19): tg(P[i] + V((0, 0, 0.24 * (1 - i / 19) ** 0.8)), (0, 0.8, 1), 0.24 * (1 - 0.5 * i / 19), 0.06, BONE, f'tail_{min(3, i * 5 // 20)}', sides=4, rings=3)
    sway(4, (('Idle', 5, 1), ('Running_A', 12, 1), ('2H_Melee_Attack_Chop', 8, 1), ('Hit_A', 8, 0.5), ('Death_A', 5, 0.5)))
    hl = m.staff(-0.6, 0.6, 0.036, LEATHER); m.blade(hl, [(-0.05, 0.05, 0.6), (-0.1, 0.12, 0.76), (-0.08, 0.2, 1.05), (0.0, 0.27, 1.3), (0.2, 0.3, 1.55)], METAL, th=0.028); tg(hl(-0.05, 0.68, 0), hl(-1, 0.4, 0) - hl(0, 0, 0), 0.26, 0.08, BONE, 'hand.r')
    # (Epoch near black, light in the cracks of him; Varos blue-skinned in burnt orange shell, green lamps; Deja the older black and bronze)
    COAT = {'base': (((14, 16, 20), (50, 54, 60), (104, 110, 116)), ((18, 18, 24), (104, 108, 118)), ((56, 62, 74), (196, 210, 222)), ((16, 18, 24), (58, 64, 74), (176, 188, 198)), ((40, 160, 150), (170, 255, 244)), 0.75),
            'varos': (((10, 24, 44), (40, 78, 112), (104, 156, 184)), ((52, 22, 8), (182, 92, 32)), ((40, 24, 14), (150, 96, 54)), ((46, 34, 26), (118, 96, 78), (214, 196, 170)), ((10, 130, 40), (110, 250, 130)), 0.0),
            'deja': (((10, 12, 14), (38, 42, 46), (88, 98, 104)), ((26, 24, 22), (112, 98, 78)), ((70, 50, 22), (206, 164, 90)), ((30, 22, 16), (92, 76, 58), (206, 190, 160)), ((50, 110, 200), (180, 226, 255)), 0.35)}
    def paint(b, C=COAT['base']):
        hide_, pl_, rim, horn, gl, lit = C; cr = ss(0.05, 0.015, np.abs(np.mod(b.noise(2.8, 2, 6) * 5, 1) - 0.5)); li = rgb(*gl[1]); sk = ramp3(b, hide_, 5.0) * (0.85 + 0.3 * b.noise(7.0, 2, 6)); sk = mix(sk, li, cr * lit); pl = metal(b, *pl_)
        return b.layer(sk, ((LEGS, sk), (HEAD, mix(sk, ramp3(b, hide_), 0.6)), (PLATE, mix(pl, li, cr * lit * 0.33)), (METAL, metal(b, *rim)), (CLOTH, ramp3(b, ((12, 14, 18), (44, 48, 56), (88, 94, 104)))), (LEATHER, ramp3(b, ((12, 12, 16), (42, 42, 50), (82, 84, 94)))), (BONE, b.horn(*(rgb(*q) for q in horn))), (CLAW, b.horn(rgb(90, 100, 106), rgb(180, 192, 196), rgb(246, 252, 252))), (GLOW, mix(rgb(*gl[0]), rgb(*gl[1]), b.g) * one(b)), (EYE, li * one(b))))
    def every(b): [K.save_tex(paint(b, COAT[c]), f'{OUT}/{FORM}-{c}_texture.png') for c in ('varos', 'deja')]; return paint(b)
    m.paint(FORM, every, glow=[EYE, GLOW], strength=0.7)


@form
def sladran():
    TL = [(0, 0.02, 0.62), (0, -0.12, 0.26), (0, 0.38, 0.17), (0.35, 0.85, 0.15), (0.1, 1.35, 0.13), (-0.45, 1.5, 0.11)]; m = stand('naga', 'Sladran', bones=tail_(TL)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):      # a cobra's head, broad and flat, smiling
        hb(0, 0.02, 0.03, 0.15, 1.15, 1.15, 0.8); hb(0, -0.14, 0.0, 0.12, 1.2, 1.25, 0.65); hb(0, -0.25, -0.02, 0.085, 1.35, 1.0, 0.65); hb(0, -0.18, -0.09, 0.085, 1.3, 1.4, 0.4)
        for s in (1, -1): hb(0.09 * s, -0.12, 0.06, 0.045, 1.0, 1.3, 0.8)
    m.head((0, -0.2, 0.16), sculpt, 1.35); hp = m.hp; m.eyes(0.095, 0.05, (0.026, 0.02, 0.022), -0.3); [tg(hp(0.05 * s, -0.31, -0.04), (0, -0.1, -1), 0.12, 0.022, BONE, rings=4) for s in (1, -1)]
    for s, x in SIDES:      # the hood spread behind his head and neck
        slab(m, [(a * s, HD.z + c) for a, c in ((0.0, 0.46), (0.17, 0.44), (0.34, 0.3), (0.42, 0.08), (0.36, -0.14), (0.14, -0.3), (0.0, -0.32))][::s], HD.y + 0.02, HD.y + 0.13, HEAD, 'head', 0.72); [tg(V((0.04 * s, HD.y - 0.0, HD.z + 0.34 - 0.13 * k)), (1 * s, 0.05, 0.3 - 0.2 * k), 0.34, 0.035, BONE, 'head', flat=0.6, rings=5) for k in range(4)]
        u = bh(f'upperarm.{x}')      # three gold plates a shoulder, swept out to a point
        for i, (ox, oz, q) in enumerate(((0.02, 0.1, 1.0), (0.13, 0.02, 0.95), (0.22, -0.09, 0.8))): m.shell(s, x, (ox, 0, oz), (0.26 * q, 0.31 * q, 0.12 * q), PLATE, 0.25 + 0.3 * i, 0.55, bone='chest'); ring(m.bits, u + V(((ox + 0.04) * s, 0, oz)), V((0.75 * s, 0, 1)), 0.27 * q, 0.05, 0.024, METAL, 'chest', sides=16)
        pts = [(u.x + a * s, u.z + c) for a, c in ((-0.08, 0.08), (0.2, 0.02), (0.44, 0.12), (0.72, 0.36), (0.36, 0.32), (0.06, 0.28))]; slab(m, pts[::s], u.y - 0.13, u.y + 0.13, PLATE, 'chest', 0.8); pipe(m, [curve_([V((a, u.y - 0.13, c)) for a, c in pts[2:]], i / 11) for i in range(12)], lambda t: 0.026, METAL, 'chest', sides=6); m.ball(u + V((0.12 * s, -0.17, 0.2)), (0.07, 0.05, 0.06), GLOW, 'chest', g=1)
        m.cuff(f'lowerarm.{x}', 0.1, 0.95, 0.1, 0.05, PLATE, th=0.04, sides=10); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + o, 0.06, 0.028, METAL, f'lowerarm.{x}', sides=11) for t, o in ((0.1, 0.1), (0.52, 0.08), (0.95, 0.05))]; c, d, r = m.on(f'lowerarm.{x}', 0.12); tg(c + V((0, 0.02, r + 0.07)), -d + V((0, 0.1, 0.6)), 0.3, 0.13, PLATE, f'lowerarm.{x}', flat=0.35)
    m.claws(0.24, 0.055, n=3, spread=0.12); m.belt(0.26, 0.2, PLATE, th=0.06); [m.belt(z, 0.05, METAL, th=0.075) for z in (0.17, 0.35)]; f = m.front(0, HP.z + 0.26) or HP; m.ball(f + V((0, -0.09, 0)), (0.07, 0.04, 0.08), GLOW, 'hips', g=1); ring(m.bits, f + V((0, -0.075, 0)), V((0, 1, 0)), 0.085, 0.05, 0.026, METAL, 'hips', sides=12)
    P0 = [HP + V((0, 0.02, 0.14))] + [V((HP.x + q[0], HP.y + q[1], q[2] * HP.z)) for q in TL]; n = 26; P = [curve_(P0, i / (n - 1)) for i in range(n)]; rr = lambda t: float(np.interp(t, [0, 0.12, 0.3, 0.45, 0.6, 0.8, 1], [0.3, 0.34, 0.33, 0.29, 0.22, 0.12, 0.015])); P = [V((p.x, p.y, max(p.z, 0.95 * rr(i / (n - 1)) + 0.005))) if i > 7 else p for i, p in enumerate(P)]
    pipe(m, P, rr, LEGS, ['hips'] + [f'tail_{i}' for i in range(6)], sides=14); [tg(P[i] + V((0, 0, rr(i / (n - 1)) * 0.85)), (0, 0.5, 1), 0.2 - 0.004 * i, 0.07, HEAD, f'tail_{min(5, i * 7 // 26 - 1)}', flat=0.5, rings=4) for i in range(9, 24)]
    sway(6, (('Idle', 5, 1), ('Running_A', 13, 1), ('1H_Melee_Attack_Chop', 6, 1), ('Hit_A', 8, 0.5), ('Death_A', 5, 0.5)))
    def paint(b):
        sc = 0.5 + 0.5 * np.sin(b.x * 60 + b.y * 30) * np.sin(b.z * 60); gr = ramp3(b, ((10, 34, 10), (50, 106, 28), (124, 182, 62)), 4.0) * (0.82 + 0.25 * sc); gr = mix(gr, rgb(18, 70, 60) * b.occ, ss(0.55, 0.75, b.noise(3.0, 2, 4)) * 0.7); st = np.mod(b.z * 6.5 - 0.5 * b.ax, 1); be = ramp3(b, ((84, 56, 20), (178, 140, 74), (244, 218, 150)), 3.0); be = mix(be, rgb(112, 70, 24) * b.occ, ss(0.8, 1.0, st) * 0.8)
        body = np.where((b.ax < 0.27) & (b.front > 0.05), be, gr); tl = np.where((b.front > 0.35) & (b.z > 0.08), be, gr); hd = np.where((b.z < m.HC.z - 0.07) & (b.front > -0.1), be, gr); hd = np.where((b.y > HD.y - 0.02) & (b.front > 0.2) & (b.ax < 0.33) & ((b.ax > 0.14) | (b.z > m.HC.z + 0.17)), be, hd)
        return b.layer(body, ((LEGS, tl), (HEAD, hd), (PLATE, mix(metal(b, (44, 38, 6), (176, 156, 36)), rgb(24, 22, 6), ss(0.55, 0.75, np.sin(b.noise(4.0, 2, 4) * 30)) * 0.55)), (METAL, metal(b, (130, 100, 12), (255, 236, 96))), (GLOW, mix(rgb(196, 80, 10), rgb(255, 190, 80), b.g) * one(b)), (BONE, be), (CLAW, b.horn(rgb(30, 60, 20), rgb(90, 130, 50), rgb(200, 214, 150))), (EYE, rgb(255, 214, 40) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.5)


@form
def xevozz():
    m = stand('ethereal', 'Xevozz'); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0.0, 0.04, 0.15, 0.95, 1.1, 1.15); hb(0, -0.05, -0.07, 0.11)
    m.head((0, -0.03, 0.17), sculpt, 1.0); hp = m.hp
    # the hood, drawn forward to a peak, silver-edged; bands of cloth over the light where a face would be
    n = 11; rows = ((-0.2, 0.24, 0.2, 0.75), (-0.06, 0.215, 0.2, 0.62), (0.08, 0.205, 0.21, 0.6), (0.18, 0.165, 0.2, 0.55), (0.27, 0.09, 0.14, 0.3)); vs, gs, fs = [], [], []
    for inn in (0, 1):
        for i, (z, rx, ry, a0) in enumerate(rows):
            for j in range(n): a = a0 + (math.tau - 2 * a0) * j / (n - 1); vs.append(hp((rx - 0.02 * inn) * math.sin(a), 0.03 - (ry - 0.02 * inn) * math.cos(a), z)); gs.append(1.0 if j in (0, n - 1) else 0.4)
    q = lambda i, j, k: k * len(rows) * n + i * n + j
    for i in range(len(rows) - 1):
        for j in range(n - 1): fs += [(q(i, j, 0), q(i, j + 1, 0), q(i + 1, j + 1, 0), q(i + 1, j, 0)), (q(i, j, 1), q(i + 1, j, 1), q(i + 1, j + 1, 1), q(i, j + 1, 1))]
        fs += [(q(i, 0, 0), q(i + 1, 0, 0), q(i + 1, 0, 1), q(i, 0, 1)), (q(i, n - 1, 0), q(i, n - 1, 1), q(i + 1, n - 1, 1), q(i + 1, n - 1, 0))]
    fs.append(tuple(q(len(rows) - 1, j, 0) for j in range(n))); m.bits.add(vs, fs, FUR, gs, 'head')
    edge = [hp((rx + 0.005) * math.sin(a0) * s, 0.02 - (ry + 0.01) * math.cos(a0), z) for s, R_ in ((1, rows), (-1, rows[::-1])) for z, rx, ry, a0 in R_]; pipe(m, [curve_(edge, i / 24) for i in range(25)], lambda t: 0.02, METAL, 'head', sides=6); [K.lathe(m.bits, hp(0, 0.0, z), V((0.3 * k, 0.1, 1)), [(0, 0.14), (0, 0.158), (0.045, 0.158), (0.045, 0.14), (0, 0.14)], CLOTH, 'head', sides=12) for z, k in ((-0.05, 1), (0.05, -1), (0.12, 1))]
    for s, x in SIDES:
        for bone, ts in ((f'upperarm.{x}', (0.5, 0.75, 0.95)), (f'lowerarm.{x}', (0.12,))):
            for i, t in enumerate(ts): c, d, r = m.on(bone, t); ring(m.bits, c, d + V((0.1 * (-1) ** i, 0.16 * (-1) ** i, 0.08)), r - 0.006, 0.055, 0.016, CLOTH, bone, sides=12)
        m.cuff(f'lowerarm.{x}', 0.45, 1.0, 0.03, 0.05, FUR); ring(m.bits, *m.on(f'lowerarm.{x}', 0.47)[:2], m.on(f'lowerarm.{x}', 0.47)[2] + 0.03, 0.045, 0.02, METAL, f'lowerarm.{x}', sides=12); c, d, r = m.on(f'lowerarm.{x}', 0.5); tg(c + V((0, 0.03, r + 0.02)), (-0.3 * s, 0.3, 1), 0.26, 0.055, METAL, f'lowerarm.{x}', flat=0.5)
        for k in range(3): tg(bt(f'upperarm.{x}') + V((0, 0.05, -0.02)), (0.2 * s * k, 0.4, -1), 0.34 + 0.05 * k, 0.03, CLOTH, f'upperarm.{x}', flat=0.3, rings=5, bend=V((0, 0.6, -0.4)), bendk=0.8)
    for i in range(6): m.band(SP.z - 0.02 + 0.095 * i, 0.05, CLOTH, 'spine' if i < 3 else 'chest', tilt=0.09 * (-1) ** i, th=0.018)
    K.lathe(m.bits, HD + V((0, 0.02, -0.14)), V((0, -0.05, 1)), [(0, 0.36), (0.05, 0.36), (0.16, 0.24), (0.14, 0.2), (0.02, 0.31)], FUR, 'chest', sides=16); ring(m.bits, HD + V((0, 0.02, -0.12)), V((0, -0.05, 1)), 0.35, 0.05, 0.02, METAL, 'chest', sides=18)
    u = bh('upperarm.l')      # a scrolled mantle over both, highest at his left, and three horned plates there
    for s, k in ((1, 1.25), (-1, 0.95)):
        a = HD + V((0.05 * s, 0.03, -0.1)); o = bh('upperarm.l' if s > 0 else 'upperarm.r'); slab(m, [(a.x + dx * s * k, a.z + dz * k) for dx, dz in ((0, -0.22), (0.16, -0.24), (0.34, -0.2), (0.52, -0.02), (0.46, 0.16), (0.32, 0.05), (0.14, 0.07), (0, 0.08))][::s], o.y - 0.24, o.y + 0.24, FUR, 'chest', 0.8)
        pipe(m, [curve_([V((a.x + dx * s * k, o.y - 0.24, a.z + dz * k)) for dx, dz in ((0.02, -0.17), (0.18, -0.18), (0.36, -0.12), (0.5, 0.04), (0.42, 0.14), (0.35, 0.04), (0.41, 0.0))], i / 15) for i in range(16)], lambda t: 0.026, METAL, 'chest', sides=6)
    for i, (ox, oz, k) in enumerate(((0.0, 0.08, 1.0), (0.11, 0.03, 0.95), (0.19, -0.06, 0.8))): m.shell(1, 'l', (ox, 0, oz), (0.22 * k, 0.25 * k, 0.12 * k), FUR, 0.25 + 0.3 * i, 0.6); ring(m.bits, u + V((ox + 0.04, 0, oz)), V((0.75, 0, 1)), 0.225 * k, 0.04, 0.02, METAL, 'upperarm.l', sides=14)
    [tg(u + V((a, y, 0.12)), (0.9, y * 2, 0.5), 0.42, 0.09, METAL, 'upperarm.l', flat=0.45, bend=V((0, 0, 1)), bendk=0.6) for a, y in ((0.16, 0.0), (0.06, -0.14), (0.06, 0.14))]
    m.skirt(HP.z + 0.16, 0.05, 0.22, 0.47, FUR, wave=0.03); m.belt(0.17, 0.09, METAL); f = m.front(0, HP.z + 0.16) or HP
    for k in range(6): z = HP.z + 0.02 - 0.12 * k; w = 0.08 + 0.018 * k; y = f.y - 0.05 - 0.045 * k; pipe(m, [curve_([V((-w, y + 0.03, z + 0.07)), V((0, y - 0.02, z)), V((w, y + 0.03, z + 0.07))], i / 6) for i in range(7)], lambda t: 0.024, CLOTH, 'hips', sides=5)      # the ladder of wraps down his robe
    for s in (1, -1): pipe(m, [curve_([V((0.05 * s, f.y - 0.05, HP.z + 0.13)), V((0.14 * s, f.y - 0.08, HP.z - 0.1)), V((0.2 * s, f.y - 0.16, HP.z - 0.42)), V((0.31 * s, f.y - 0.12, HP.z - 0.72))], i / 11) for i in range(12)], lambda t: 0.03 * (1 - 0.5 * t), METAL, 'hips', sides=6)
    hl = m.staff(-0.85, 0.95, 0.024, LEATHER, wob=0.004); d = hl(0, 1, 0) - hl(0, 0, 0); [tg(hl(0.02 * math.cos(a), 0.9, 0.02 * math.sin(a)), d * 0.7 + (hl(math.cos(a), 0, math.sin(a)) - hl(0, 0, 0)) * 0.8, 0.3, 0.036, METAL, 'hand.r', bend=d, bendk=1.8) for a in (0, 1.57, 3.14, 4.71)]; m.ball(hl(0, 1.1, 0), 0.085, GLOW, 'hand.r', g=1)
    def paint(b):
        light = mix(rgb(150, 20, 190), rgb(255, 130, 255), ss(0.2, 0.75, b.noise(5.0)) * 0.7 + 0.3 * ss(-0.5, 0.8, b.up)); cl = ramp3(b, ((44, 36, 48), (112, 98, 116), (178, 164, 182)), 9.0); rb = ramp3(b, ((16, 12, 32), (48, 40, 78), (98, 86, 136)), 5.0); w = ss(0.27, 0.2, b.ax) * (b.front > 0.1) * (b.z < HP.z); rb = mix(rb, cl, w * ss(0.35, 0.6, np.sin((b.z - 1.1 * b.ax ** 2 * 3) * 52)) * 0.85); rb = mix(rb, rgb(196, 190, 210) * b.occ, ss(0.022, 0.01, np.abs(b.ax - 0.14 - 0.2 * (HP.z - b.z))) * (b.front > 0) * (b.z < HP.z) * 0.8)
        return b.layer(light, ((CLOTH, cl), (METAL, metal(b, (70, 66, 84), (202, 198, 214))), (FUR, rb), (LEATHER, ramp3(b, ((30, 24, 40), (76, 66, 92), (130, 118, 146)))), (GLOW, mix(rgb(200, 60, 240), rgb(255, 200, 255), b.g) * one(b))))
    m.paint(FORM, paint, glow=[1, LEGS, HEAD, GLOW], strength=0.55)


GIANT = dict(leg=2.55, sh=0.56, arm=1.55, w=1.65, ak=1.45, lk=1.35, hk=1.75, fk=1.7, wide=1.6, waist=1.05, fingers=4, toes=0)
@form
def volkhan():
    m = Man(KK, OUT, 'Volkhan', **{**GIANT, 'belly': 1.15, 'hump': 1.3, 'bend': {'spine': 4, 'chest': 12, 'head': -14}}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.4, at=(0, -0.32, 0.14), brow=0.95, jaw=1.2, eye=(0.03, 0.012, 0.013), nose=1.5); hp = m.hp; stack = lambda c, d, r, L, bone: K.lathe(m.bits, c, V(d), [(0, r * 1.15), (L * 0.12, r), (L * 0.72, r * 0.85), (L * 0.74, r * 1.15), (L, r * 1.2), (L, r * 0.7), (L * 0.8, r * 0.6), (L * 0.8, 0.0)], PLATE, bone, sides=11)
    K.lathe(m.bits, hp(0, 0.02, 0.03), V((0, 0.05, 1)), [(0, 0.19), (0, 0.23), (0.08, 0.23), (0.16, 0.2), (0.2, 0.13)], PLATE, 'head', sides=14); stack(hp(0, 0.03, 0.15), (0, 0.1, 1), 0.13, 0.42, 'head'); [m.ball(hp(0.17 * math.sin(a), 0.02 - 0.17 * math.cos(a), 0.06), 0.028, METAL, 'head', g=1, seg=7, rings=5) for a in np.linspace(-1.4, 1.4, 6)]
    for k in range(11): u = (k - 5) / 5; tg(hp(0.15 * u, -0.13 + 0.08 * u * u, -0.08 + 0.08 * abs(u)), (0.75 * u, -0.6, -1), 0.36 - 0.08 * abs(u), 0.12, HAIR, part=m.hair, bend=V((0.2 * u, 0.2, -1)), bendk=0.6, rings=7, profile=lambda t: 1 - t ** 2.2)      # a beard spread like an apron, two banded forks below
    for s in (1, -1): tg(hp(0.03 * s, -0.19, -0.05), (0.85 * s, -0.4, -0.5), 0.42, 0.075, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.0); p = hp(0.19 * s, -0.27, -0.28); ring(m.bits, p, V((0.2 * s, -0.2, -1)), 0.09, 0.1, 0.03, METAL, 'head', sides=10); tg(p, (0.5 * s, 0.0, -1), 0.2, 0.09, HAIR, part=m.hair, rings=5)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); [m.shell(s, x, (ox, 0, oz), (0.33 * q, 0.38 * q, 0.15 * q), CLOTH, 0.3 + 0.3 * i, 0.5, bone='chest') for i, (ox, oz, q) in enumerate(((-0.03, 0.17, 1.0), (0.13, 0.05, 1.0)))]; stack(u + V((-0.04 * s, 0.14, 0.24)), (0.2 * s, 0.15, 1), 0.09, 0.5, 'chest')
        P = [u + V((0.06 * s, -0.33, 0.2)), u + V((-0.02 * s, -0.46, 0.02)), u + V((-0.16 * s, -0.5, -0.18)), u + V((-0.24 * s, -0.42, -0.34))]; pipe(m, [curve_(P, i / 11) for i in range(12)], lambda t: 0.07 + 0.012 * (int(t * 11) % 2), PLATE, 'chest', sides=8)      # ribbed pipes over the breast
        m.cuff(f'lowerarm.{x}', -0.05, 0.85, 0.09, 0.08, LEATHER, th=0.05, sides=9)
        for t in np.linspace(0.0, 0.8, 5): c, d, r = m.on(f'lowerarm.{x}', t); [ring(m.bits, c, d + V((0.0, 0.35 * q_, 0.2)), r + 0.1, 0.03, 0.03, METAL, f'lowerarm.{x}', sides=13) for q_ in (1, -1)]      # chain wound on the arm
        c, d, r = m.on(f'lowerarm.{x}', 0.2); [tg(c + V((0, 0.12 * q_, r + 0.08)), (0.2 * s, 0.4 * q_, 1), 0.22, 0.06, METAL, f'lowerarm.{x}') for q_ in (-1, 1)]; m.ball(bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.3), (0.17, 0.17, 0.13), PLATE, f'hand.{x}', g=0.4)
        for t0 in (0.0, 0.33, 0.66): c, d, r = m.on(f'lowerleg.{x}', t0); N.tufts(m.bits, c, V((0, 0, -1)), r + 0.03, 13, 0.3, 0.12, FUR, f'lowerleg.{x}')
        f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.14, 0.12), (0.2, 0.33, 0.13), LEATHER, f'toes.{x}', g=0.5); m.cuff(f'upperleg.{x}', 0.2, 0.95, 0.04, 0.05, CLOTH, sides=11)
    # the belly: a great iron pot let into him, the fire alight in its mouth, chains across it
    zc = SP.z + 0.02; f = m.front(0, zc) or SP; c = f + V((0, 0.0, 0.02)); m.ball(c + V((0, -0.03, -0.1)), (0.46, 0.34, 0.34), PLATE, 'spine', g=0.6, seg=18, rings=11); K.lathe(m.bits, c + V((0, -0.15, 0.1)), V((0, -0.55, 1)), [(0, 0.33), (0.06, 0.37), (0.12, 0.37), (0.12, 0.29), (0.05, 0.26)], METAL, 'spine', sides=18); m.ball(c + V((0, -0.19, 0.16)), (0.31, 0.24, 0.12), GLOW, 'spine', g=0.9); [tg(c + V((0.09 * k, -0.22, 0.17)), (0.12 * k, -0.25, 1), 0.3 - 0.06 * abs(k), 0.09, GLOW, 'spine', rings=5) for k in (-2, -1, 0, 1, 2)]
    for z0, dip in ((zc - 0.1, 0.1), (zc - 0.27, 0.12)):
        P = [V((x_, 0, z0 - dip * (1 - (x_ / 0.42) ** 2))) for x_ in np.linspace(-0.42, 0.42, 9)]
        for i, p in enumerate(P): q_ = m.front(p.x, p.z); y = min((q_ or c).y, c.y - 0.03 - 0.3 * math.sqrt(max(0, 1 - (p.x / 0.4) ** 2 - min(0.9, ((p.z - c.z + 0.1) / 0.32) ** 2)))) - 0.03; ring(m.bits, V((p.x, y, p.z)), V((0, 1, 0)) if i % 2 else V((0.3, 0.3, 1)), 0.035, 0.03, 0.022, METAL, 'spine', sides=9)
    m.belt(0.02, 0.14, LEATHER, th=0.06); rag(m, 13, 0.42, 0.18, CLOTH, 0.02); m.ball((m.front(0.32, HP.z + 0.1) or HP) + V((0, -0.08, 0)), (0.09, 0.05, 0.11), METAL, 'hips', g=0.9)
    hl = m.staff(-0.55, 0.85, 0.05, LEATHER); X = (hl(1, 0, 0) - hl(0, 0, 0)).normalized(); K.lathe(m.bits, hl(-0.42, 0.88, 0), X, [(0, 0.0), (0, 0.2), (0.07, 0.26), (0.24, 0.26), (0.28, 0.19), (0.56, 0.19), (0.6, 0.26), (0.77, 0.26), (0.84, 0.2), (0.84, 0.0)], PLATE, 'hand.r', sides=8); [ring(m.bits, hl(a, 0.88, 0), X, 0.24, 0.05, 0.035, GLOW, 'hand.r', sides=8) for a in (-0.27, 0.27)]
    def paint(b):
        n = b.noise(4.0, 3, 5); sk = ramp3(b, ((66, 40, 34), (156, 106, 88), (218, 168, 140))); rd = ramp3(b, ((30, 10, 6), (88, 34, 20), (150, 74, 46)), 4.0); rd = mix(rd, rgb(40, 14, 10) * b.occ, ss(0.5, 0.75, n) * 0.6); body = np.where((b.ax < 0.5) & ((b.z > CH.z - 0.02) | (b.front < 0) | (b.ax > 0.33)), rd, sk); ir = metal(b, (26, 22, 24), (124, 108, 104)); ir = mix(ir, rgb(116, 56, 28) * b.occ, ss(0.55, 0.75, n) * 0.45)
        return b.layer(body, ((LEGS, rd), (HEAD, facepaint(b, m, sk, rgb(30, 18, 16), rgb(230, 150, 50))), (HAIR, furr(b, ((30, 28, 32), (92, 90, 98), (166, 164, 172)))), (PLATE, ir), (METAL, metal(b, (52, 48, 50), (176, 168, 164))), (CLOTH, rd), (LEATHER, ramp3(b, ((28, 18, 14), (84, 58, 44), (138, 104, 80)))), (FUR, furr(b, ((54, 32, 18), (142, 98, 60), (208, 166, 118)))), (GLOW, mix(rgb(255, 70, 0), rgb(255, 224, 110), ss(-0.2, 0.9, b.up)) * one(b)), (EYE, rgb(255, 170, 50) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.9)


@form
def garfrost():
    m = Man(KK, OUT, 'Garfrost', **{**GIANT, 'leg': 2.9, 'sh': 0.6, 'arm': 1.75, 'hump': 2.0, 'bend': {'spine': 10, 'chest': 26, 'head': -26}}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.5, at=(0, -0.34, -0.04), brow=1.0, jaw=1.2, eye=(0.036, 0.014, 0.018), nose=1.6); hp = m.hp
    for k in range(7): u = (k - 3) / 3; tg(hp(0.1 * u, -0.14 + 0.05 * u * u, -0.08 + 0.05 * abs(u)), (0.3 * u, -0.5, -1), 0.42, 0.11, HAIR, part=m.hair, bend=V((-0.3 * u, 0.1, -1)), bendk=0.7, rings=6)
    z = 0.0
    for L, w in ((0.3, 0.15), (0.3, 0.16), (0.32, 0.17)): p = hp(0, -0.26 - 0.1 * z, -0.28 - z); tg(p, (0, -0.15, -1), L * 1.25, w, HAIR, part=m.hair, rings=5, profile=lambda t: 0.75 + 0.6 * t - 0.7 * t ** 3); ring(m.bits, p, V((0, -0.15, -1)), w * 0.72, 0.09, 0.035, LEATHER, 'head', sides=11); z += L / 1.5      # the beard, bound three times over
    [tg(hp(0.03 * s, -0.19, -0.05), (0.8 * s, -0.4, -0.7), 0.36, 0.07, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.0) for s in (1, -1)]
    # the mountain on his back: facets of ice from his brow to his tail, white fur hanging from under it
    for x_, y, z_, dx, dy, L, w in ((0.0, 0.12, 0.34, 0.12, 0.25, 0.75, 0.42), (0.3, 0.12, 0.26, 0.4, 0.2, 0.62, 0.36), (-0.3, 0.14, 0.26, -0.3, 0.25, 0.58, 0.36), (0.12, 0.42, 0.16, 0.2, 0.7, 0.65, 0.4), (-0.22, 0.42, 0.12, -0.2, 0.7, 0.6, 0.38), (0.0, 0.5, -0.2, 0.0, 1.0, 0.5, 0.4), (0.5, 0.18, 0.12, 0.8, 0.3, 0.45, 0.28), (-0.5, 0.18, 0.1, -0.8, 0.3, 0.4, 0.27)): tg(V((x_, y, CH.z + z_)), (dx, dy, 1), L, w, GLOW, 'chest', sides=6, rings=4, profile=lambda t: 1 - 0.55 * t ** 1.5 if t < 0.98 else 0.3)
    for row in range(4):
        for k in range(25): a = math.tau * k / 25 + 0.13 * row; r_ = 0.42 + 0.11 * row; p = V((r_ * 1.45 * math.sin(a), 0.06 - r_ * 1.05 * math.cos(a), CH.z + 0.36 - 0.13 * row)); abs(a - math.tau * round(a / math.tau)) < (0.3 if row < 2 else 0.12) or tg(p, (0.7 * math.sin(a), -0.6 * math.cos(a), -0.5), 0.5, 0.14, FUR, 'chest', flat=0.35, rings=5, bend=V((0, 0, -1)), bendk=0.8)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        if s < 0:      # the plated arm, all spikes, and a horn off its shoulder
            for i, t in enumerate((0.45, 0.8)): m.cuff(f'upperarm.{x}', t - 0.12, t + 0.18, 0.09, 0.06, PLATE, th=0.05, sides=9)
            m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.12, 0.1, PLATE, th=0.06, sides=9); [tg(m.on(f'lowerarm.{x}', t)[0] + V((0, math.sin(a), math.cos(a))) * (m.on(f'lowerarm.{x}', t)[2] + 0.1), V((-0.3, math.sin(a), math.cos(a))), 0.34, 0.1, METAL, f'lowerarm.{x}', rings=5) for t in (0.2, 0.7) for a in (-1.3, -0.2, 0.9)]; P = [u + V((0.0, 0, 0.3)), u + V((-0.25, -0.02, 0.6)), u + V((-0.5, -0.02, 0.62)), u + V((-0.62, -0.05, 0.36))]; pipe(m, [curve_(P, i / 13) for i in range(14)], lambda t: 0.12 * (1 - 0.8 * t ** 1.4) + 0.008 * (int(t * 13) % 2), BONE, 'chest', sides=8); h = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.4); m.ball(h, (0.22, 0.2, 0.17), PLATE, f'hand.{x}', g=0.5); [tg(h + V((-0.05, 0.12 * k, 0.1)), (-0.5, 0.3 * k, 1), 0.2, 0.08, METAL, f'hand.{x}') for k in (-1, 0, 1)]
        else: m.cuff(f'lowerarm.{x}', 0.05, 0.95, 0.08, 0.09, LEATHER, th=0.05, sides=10); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.1, 0.07, 0.04, METAL, f'lowerarm.{x}', sides=11) for t in (0.1, 0.5, 0.9)]
        m.cuff(f'lowerleg.{x}', -0.05, 1.0, 0.09, 0.08, CLOTH, th=0.05, sides=10); furtop(m, f'lowerleg.{x}', 0.0, 0.3, 0.13, 12, HAIR); c, d, r = m.on(f'lowerleg.{x}', 0.1); tg(c + V((0.06 * s, -r - 0.05, 0)), (0.15 * s, -0.5, 1), 0.34, 0.1, BONE, f'lowerleg.{x}'); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.09, 0.05, 0.035, METAL, f'lowerleg.{x}', sides=11) for t in (0.45, 0.8)]; f = bh(f'foot.{x}'); blocks(m, f'toes.{x}', [((f.x, f.y - 0.15, 0.13), (0.24, 0.36, 0.13), (0, 0, 0))], GLOW)
    m.belt(0.12, 0.2, LEATHER, th=0.07); [m.ball(p + q * 0.1, (0.1, 0.07, 0.09), BONE if k % 2 else METAL, 'hips', g=0.8) for k, a in enumerate((-1.3, -0.8, -0.3, 0.3, 0.8, 1.3)) for p, q in (m.at(a, HP.z + 0.12, m.wtree),) if p]; rag(m, 13, 0.4, 0.2, CLOTH, 0.02); f = m.front(0, HP.z + 0.05) or HP; [tg(f + V((0.1 * k, -0.06, -0.02)), (0.05 * k, -0.12, -1), 0.85 - 0.18 * abs(k), 0.19, HAIR, 'hips', flat=0.3, rings=5) for k in (-1, 0, 1)]
    hl = m.staff(-0.5, 0.85, 0.05, LEATHER); blocks(m, 'hand.r', []) if False else [tg(hl(0, 0.82, 0), hl(a, b_, c_) - hl(0, 0, 0), L, 0.17, GLOW, 'hand.r', sides=6, rings=4, profile=lambda t: 1 - 0.6 * t ** 1.4) for a, b_, c_, L in ((1, 0.25, 0, 0.5), (-1, 0.25, 0, 0.5), (0, 1, 0, 0.42), (0.5, 0.6, 0.6, 0.38), (-0.5, 0.6, -0.6, 0.38))]
    def paint(b):
        n = b.noise(3.0, 3, 5); sk = ramp3(b, ((40, 58, 78), (108, 138, 160), (186, 210, 224)), 4.0); bl = ramp3(b, ((12, 26, 52), (40, 72, 112), (96, 140, 176)), 5.0); body = np.where((b.z < CH.z - 0.1) & (b.ax < 0.5), bl, np.where(b.ax < 0.5, furr(b, ((46, 70, 92), (120, 150, 170), (214, 230, 238))), sk)); ice = mix(rgb(34, 104, 146), rgb(206, 240, 252), 0.25 * n + 0.45 * ss(-0.3, 0.9, b.up) + 0.3 * ss(0.3, 1.0, b.g)) * (0.55 + 0.45 * b.occ)
        return b.layer(body, ((LEGS, bl), (HEAD, facepaint(b, m, sk, rgb(30, 50, 74), rgb(110, 130, 150))), (HAIR, furr(b, ((120, 142, 158), (204, 218, 226), (252, 255, 255)))), (FUR, furr(b, ((58, 84, 106), (140, 168, 186), (230, 242, 248)))), (PLATE, metal(b, (38, 48, 62), (150, 166, 182))), (METAL, metal(b, (80, 98, 114), (222, 236, 244))), (LEATHER, ramp3(b, ((24, 32, 44), (72, 88, 104), (132, 150, 164)))), (CLOTH, bl), (BONE, b.horn(rgb(84, 84, 78), rgb(180, 180, 170), rgb(244, 246, 240), rings=46)), (GLOW, ice), (EYE, rgb(120, 240, 255) * one(b))))
    m.paint(FORM, paint, strength=0.9)


@form
def krikthir():
    m = Man(KK, OUT, 'Krikthir', leg=3.3, sh=0.28, arm=1.25, w=0.86, ak=0.6, lk=0.25, hk=0.8, fk=0.3, bend={'spine': 4, 'chest': 8, 'head': -10}, waist=0.72, toes=0, fingers=3); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):      # a narrow insect's face, long in the jaw
        hb(0, 0.02, 0.05, 0.13, 0.95, 1.0, 1.1); hb(0, -0.08, -0.03, 0.09, 1.0, 1.0, 1.1); hb(0, -0.12, -0.12, 0.05, 1.1, 0.9, 1.1)
    m.head((0, -0.08, 0.16), sculpt, 1.15); hp = m.hp; [m.ball(hp(x_, -0.135 + 0.2 * abs(x_), z), (0.02, 0.014, 0.022), EYE, 'head', g=1, seg=8, rings=6) for x_, z in ((0.035, 0.02), (-0.035, 0.02), (0.065, 0.055), (-0.065, 0.055), (0.03, 0.085), (-0.03, 0.085))]
    for s in (1, -1): tg(hp(0.05 * s, -0.12, -0.13), (0.5 * s, -0.4, -1), 0.24, 0.045, BONE, bend=V((-0.9 * s, 0, 0)), bendk=1.0, rings=6); tg(hp(0.025 * s, -0.13, -0.15), (0.1 * s, -0.2, -1), 0.17, 0.03, BONE, rings=4)
    # the wheel of shell behind his head: a ribbed dish, seven thorns round it, a line of stones down its middle
    c = hp(0, 0.13, 0.2); n = 22; R_ = lambda a: 0.5 * (1 - 0.16 * (1 - math.cos(a)) / 2 * 0) * (1.0 if abs(a) < 2.2 else 0.8); vs, gs, fs = [], [], []
    for face, off in ((0, 0.0), (1, 0.05)):
        for i, r in enumerate((0.0, 0.17, 0.34, 0.5)):
            for k in range(n): a = math.tau * k / n; w_ = r * (0.92 if math.cos(a) > -0.3 else 0.7); vs.append(c + V((w_ * math.sin(a), off - 0.55 * r * r, w_ * 1.12 * math.cos(a)))); gs.append(0.3 + 0.7 * (k % 2) if i else 0.5)
    q = lambda f, i, k: f * 4 * n + i * n + k % n
    for i in range(3):
        for k in range(n): fs += [(q(0, i, k), q(0, i + 1, k), q(0, i + 1, k + 1), q(0, i, k + 1)), (q(1, i, k), q(1, i, k + 1), q(1, i + 1, k + 1), q(1, i + 1, k))]
    fs += [(q(0, 3, k), q(1, 3, k), q(1, 3, k + 1), q(0, 3, k + 1)) for k in range(n)]; m.bits.add(vs, fs, PLATE, gs, 'head')
    rim = [c + V((0.47 * math.sin(a), -0.13, 0.53 * math.cos(a))) for a in np.linspace(-1.85, 1.85, 9)]; pipe(m, [curve_(rim, i / 26) for i in range(27)], lambda t: 0.032, WING, 'head', sides=6)
    for a in np.linspace(-1.75, 1.75, 7): tg(c + V((0.47 * math.sin(a), -0.12, 0.53 * math.cos(a))), (math.sin(a), 0, math.cos(a)), 0.2, 0.055, WING, 'head', rings=4); pipe(m, [c + V((r * math.sin(a), -0.5 * r * r - 0.012, r * 1.12 * math.cos(a))) for r in (0.1, 0.22, 0.34, 0.45)], lambda t: 0.016, WING, 'head', sides=5)
    [m.ball(hp(0, y, z), r, GLOW, 'head', g=1) for y, z, r in ((-0.1, 0.16, (0.035, 0.02, 0.05)), (0.0, 0.27, (0.045, 0.025, 0.06)))]
    for s, x in SIDES:
        m.shell(s, x, (0.0, 0, 0.0), (0.18, 0.21, 0.11), CLOTH, 0.4, 0.6); K.lathe(m.bits, bh(f'lowerarm.{x}'), (bt(f'lowerarm.{x}') - bh(f'lowerarm.{x}')).normalized(), [(-0.02, 0.1), (0.14, 0.15), (0.32, 0.24), (0.32, 0.2), (0.1, 0.1)], CLOTH, f'lowerarm.{x}', sides=13); ring(m.bits, bt(f'lowerarm.{x}') if False else bh(f'lowerarm.{x}') + (bt(f'lowerarm.{x}') - bh(f'lowerarm.{x}')).normalized() * 0.28, bt(f'lowerarm.{x}') - bh(f'lowerarm.{x}'), 0.18, 0.04, 0.02, TRIM_, f'lowerarm.{x}', sides=13)
        # four legs: a slim thigh up to a high knee, a long shin like a sword
        for ang, reach, up, bone in ((0.75, 1.0, 0.82, f'upperleg.{x}'), (2.15, 0.9, 0.72, f'upperleg.{"r" if x == "l" else "l"}')):
            d = V((s * math.sin(ang), -math.cos(ang), 0)); a = d * 0.12 + V((0, 0.05, HP.z * 0.72)); k_ = d * reach * 0.62 + V((0, 0.05, HP.z * up)); g = d * reach * 1.12 + V((0, 0.05, 0)); pipe(m, [curve_([a, a.lerp(k_, 0.5) + V((0, 0, -0.2)), k_], i / 6) for i in range(7)], lambda t: 0.055 + 0.025 * t, WING, bone, sides=7)
            P = [k_ + V((0, 0, 0.16)), k_, k_.lerp(g, 0.35) + d * 0.07, k_.lerp(g, 0.7) + d * 0.06, g]; pipe(m, [curve_(P, i / 13) for i in range(14)], lambda t: float(np.interp(t, [0, 0.12, 0.4, 0.62, 0.8, 1], [0.01, 0.075, 0.09, 0.115, 0.08, 0.008])), WING, bone, sides=8); tg(k_.lerp(g, 0.35) + d * 0.1, d + V((0, 0, -0.4)), 0.16, 0.05, CLAW, bone)
    gown = lambda z0, z1, r0, r1, pid: K.lathe(m.bits, V((0, 0.03, z0)), V((0, 0, -1)), [(0, r0), ((z0 - z1) * 0.5, (r0 + r1) * 0.46), (z0 - z1, r1), (z0 - z1, r1 - 0.05), (0, r0 - 0.05)], pid, 'hips', sides=16)
    gown(HP.z + 0.2, 0.3, 0.2, 0.34, CLOTH); m.belt(0.17, 0.09, TRIM_, th=0.04); f = m.front(0, HP.z + 0.17) or HP; m.ball(f + V((0, -0.05, 0)), (0.055, 0.03, 0.075), GLOW, 'hips', g=1); [m.ball(f + V((0.12 * s, -0.03, -0.02)), (0.03, 0.02, 0.035), GLOW, 'hips', g=1) for s in (1, -1)]
    N.panel(m.bits, [f + V((0, -0.05, -0.05)), V((0, f.y - 0.12, HP.z * 0.62)), V((0, f.y - 0.17, HP.z * 0.32)), V((0, f.y - 0.18, 0.16))], 0.13, 0.02, LEATHER, 'hips', taper=-0.1); [pipe(m, [V((0.13 * s, f.y - 0.07, HP.z + 0.08)), V((0.133 * s, f.y - 0.13, HP.z * 0.62)), V((0.14 * s, f.y - 0.185, HP.z * 0.32)), V((0.143 * s, f.y - 0.195, 0.17))], lambda t: 0.016, TRIM_, 'hips', sides=5) for s in (1, -1)]; K.lathe(m.bits, HD + V((0, 0.02, -0.12)), V((0, 0, 1)), [(0, 0.25), (0.05, 0.24), (0.15, 0.17), (0.14, 0.13), (0.0, 0.2)], CLOTH, 'chest', sides=16); m.claws(0.12, 0.03, n=3, spread=0.08)
    hl = m.staff(-0.9, 0.95, 0.026, WING, wob=0.02); d = hl(0, 1, 0) - hl(0, 0, 0); m.ball(hl(0, 1.08, 0), (0.09, 0.09, 0.11), GLOW, 'hand.r', g=1); [tg(hl(0, 0.92, 0), d * 0.6 + (hl(math.cos(a), 0, math.sin(a)) - hl(0, 0, 0)), 0.34, 0.04, CLAW, 'hand.r', bend=d, bendk=1.6) for a in (0, 2.1, 4.2)]
    PAL = {'base': (((32, 18, 8), (94, 58, 30), (160, 114, 68)), ((50, 42, 30), (122, 104, 78), (194, 178, 144)), ((10, 24, 28), (30, 66, 70), (76, 124, 124)), (40, 200, 150)), 'nadox': (((70, 40, 8), (170, 116, 38), (236, 190, 96)), ((96, 48, 14), (178, 108, 46), (238, 182, 100)), ((34, 20, 12), (92, 60, 34), (146, 106, 66)), (40, 170, 170))}
    def paint(b, C=PAL['base']):
        leg, sh, cl, gl = C; L = ramp3(b, leg, 4.0); S_ = ramp3(b, sh, 3.0); S_ = mix(S_, rgb(*sh[0]) * b.occ, ss(0.6, 0.72, np.sin(b.noise(4.0, 2, 4) * 26)) * 0.7)
        return b.layer(mix(L, S_, 0.4), ((HEAD, L), (LEGS, L), (PLATE, S_), (WING, L), (CLOTH, ramp3(b, cl)), (LEATHER, ramp3(b, tuple(tuple(int(v * 0.7) for v in q) for q in cl))), (TRIM_, metal(b, (80, 56, 24), (214, 176, 104))), (BONE, b.horn(rgb(70, 50, 30), rgb(170, 140, 100), rgb(240, 222, 186))), (CLAW, b.horn(rgb(40, 24, 14), rgb(96, 66, 40), rgb(170, 134, 92))), (GLOW, mix(rgb(*gl) * 0.7, rgb(190, 255, 236), b.g) * one(b)), (EYE, mix(rgb(*gl), rgb(255, 255, 255), 0.3) * one(b))))
    def every(b): K.save_tex(paint(b, PAL['nadox']), f'{OUT}/{FORM}-nadox_texture.png'); return paint(b)
    m.paint(FORM, every, glow=[EYE, GLOW], strength=0.25)
TRIM_ = 70


@form
def amanitar():
    m = Man(KK, OUT, 'Amanitar', leg=2.2, sh=0.62, arm=1.95, w=1.35, ak=1.05, lk=1.2, hk=1.7, fk=1.4, bend={'spine': 10, 'chest': 24, 'head': -22}, hump=1.7, wide=1.7, waist=0.72, fingers=3, toes=0); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0.02, 0.06, 0.14, 1.0, 1.0, 1.15); hb(0, -0.09, -0.02, 0.1, 1.1, 1.0, 0.9); hb(0, -0.12, 0.05, 0.05, 1.8, 0.8, 0.6); [hb(0.05 * s, -0.15, 0.015, 0.03, 1.2, 0.8, 0.7, neg=True) for s in (1, -1)]
    m.head((0, -0.38, 0.0), sculpt, 1.05); hp = m.hp; m.eyes(0.055, 0.02, (0.036, 0.016, 0.018), -0.4)
    for k in range(7): u = (k - 3) / 3; tg(hp(0.09 * u, -0.14 + 0.03 * abs(u), -0.09), (0.35 * u, -0.45, -1), 0.5 - 0.13 * abs(u) + 0.08 * (k % 2), 0.045, HEAD, rings=8, bend=V((0.5 * (-1) ** k, -0.3, 0.2)), bendk=0.9)      # feelers for a beard
    for row in range(5):      # the pelt of moss, from his crown over the back and shoulders to the elbows
        n = 15 + row * 4
        for k in range(n):
            a = math.tau * k / n + 0.2 * row; r_ = 0.14 + 0.105 * row; p = V((r_ * 1.5 * math.sin(a), 0.02 - r_ * 1.05 * math.cos(a), CH.z + 0.46 - 0.085 * row - 0.018 * row * row))
            abs(a - math.tau * round(a / math.tau)) < 0.2 and 0 < row < 3 or tg(p, (0.8 * math.sin(a), -0.6 * math.cos(a), -0.35), 0.4, 0.105, FUR, 'chest', flat=0.4, rings=5, bend=V((0, 0, -1)), bendk=0.9)
    cap = lambda c, d, r, bone: (K.lathe(m.bits, V(c), V(d), [(0, r * 0.22), (r * 0.7, r * 0.2), (r * 0.62, r * 0.85), (r * 0.72, r), (r * 0.95, r * 0.82), (r * 1.2, r * 0.45), (r * 1.28, 0.0)], GLOW, bone, sides=13))
    for c, d, r in (((0, 0.0, 0.5), (0, -0.05, 1), 0.2), ((0.22, 0.05, 0.42), (0.5, 0.0, 1), 0.15), ((-0.22, 0.02, 0.42), (-0.5, -0.1, 1), 0.16), ((0.08, 0.28, 0.4), (0.2, 0.7, 1), 0.17), ((-0.14, 0.32, 0.34), (-0.3, 0.8, 1), 0.14)): cap(CH + V(c), d, r, 'chest')
    for s, x in SIDES:
        for t, r_, k_ in ((0.25, 0.26, 1.0), (0.52, 0.3, 1.0), (0.8, 0.26, 0.9)): c, d, r = m.on(f'lowerarm.{x}', t); K.lathe(m.bits, c, d + V((0, 0.1, 0.12)), [(0, r - 0.01), (0.015, r + 0.05), (0.03, r + 0.17 * k_), (0.055, r + 0.18 * k_), (0.1, r + 0.02)], GLOW, f'lowerarm.{x}', sides=11, wob=lambda a, t: 1 + 0.12 * math.sin(a * 4))      # shelves of it round each wrist
        m.cuff(f'lowerleg.{x}', 0.2, 1.1, 0.05, 0.16, FUR, th=0.05, sides=11, wob=lambda a, t: 1 + 0.1 * math.sin(a * 5)); f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.1, 0.1), (0.24, 0.3, 0.12), FUR, f'toes.{x}', g=0.3)
    m.claws(0.34, 0.085, n=3, spread=0.16); rag(m, 13, 0.24, 0.12, FUR, 0.12); f = m.front(0, SP.z + 0.1) or SP; [tg(f + V((0.1 * k, -0.02, 0.08)), (0.1 * k, -0.15, -1), 0.62 - 0.12 * abs(k), 0.15, FUR, 'spine', flat=0.35, rings=5) for k in (-1, 0, 1)]
    def paint(b):
        n = b.noise(3.0, 3, 5); vi = ramp3(b, ((28, 12, 56), (80, 42, 128), (150, 98, 186)), 3.5); vi = mix(vi, rgb(48, 52, 150) * b.occ, ss(0.5, 0.75, n) * 0.6); mo = furr(b, ((4, 30, 32), (16, 84, 80), (60, 150, 132)))
        return b.layer(np.where((b.ax < 0.42), mo * 0.9, vi), ((LEGS, vi), (HEAD, mix(vi, ramp3(b, ((50, 20, 80), (116, 66, 156), (184, 132, 210))), 0.6)), (FUR, mo), (GLOW, mix(rgb(4, 96, 120), rgb(60, 226, 226), ss(-0.4, 0.8, b.up) * 0.6 + 0.4 * ss(0.3, 0.7, n))), (CLAW, mix(vi, rgb(40, 214, 230), ss(0.2, 0.9, b.g))), (EYE, rgb(130, 250, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.45)


@form
def svala():
    m = stand('valkyr', 'Svala'); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; visage(m, 1.05, female=True, brow=0.6, jaw=0.85, eye=(0.022, 0.009, 0.012)); hp = m.hp
    # a steel mask of a helm down to the cheekbones, two tall blades swept up from the temples
    K.lathe(m.bits, hp(0, 0.02, 0.0), V((0, 0.1, 1)), [(0, 0.125), (0, 0.16), (0.12, 0.165), (0.22, 0.13), (0.29, 0.05), (0.3, 0.0)], PLATE, 'head', sides=16); slab(m, [(hp(a, 0, 0).x, hp(0, 0, c).z) for a, c in ((-0.13, 0.09), (0, 0.16), (0.13, 0.09), (0.14, -0.05), (0.09, -0.02), (0.03, -0.005), (0, -0.07), (-0.03, -0.005), (-0.09, -0.02), (-0.14, -0.05))][::-1], hp(0, -0.18, 0).y, hp(0, -0.08, 0).y, PLATE, 'head', 0.9)
    for s, x in SIDES:
        slab(m, [(hp(a * s, 0, 0).x, hp(0, 0, c).z) for a, c in ((0.08, 0.1), (0.17, 0.02), (0.22, 0.26), (0.19, 0.5), (0.12, 0.3))][::s], hp(0, -0.06, 0).y, hp(0, 0.03, 0).y, METAL, 'head', 0.8)
        u = bh(f'upperarm.{x}'); [m.shell(s, x, (ox, 0.03, oz), (0.2 * q, 0.24 * q, 0.09 * q), PLATE, 0.2 + 0.3 * i, 0.5, bone='chest') for i, (ox, oz, q) in enumerate(((-0.02, 0.1, 1.0), (0.1, 0.05, 0.9)))]; [tg(u + V((dx * s, dy, 0.12)), (lx * s, 0.25, 1), L, 0.075, METAL, 'chest', flat=0.4) for dx, dy, lx, L in ((-0.02, 0.1, 0.2, 0.34), (0.1, 0.06, 0.6, 0.36), (0.18, 0.0, 1.1, 0.3))]
        m.cuff(f'lowerarm.{x}', 0.1, 0.9, 0.02, 0.04, PLATE, th=0.025); c, d, r = m.on(f'lowerarm.{x}', 0.15); tg(c + V((0, 0.02, r)), (0.1 * s, 0.4, 1), 0.2, 0.05, METAL, f'lowerarm.{x}', flat=0.4)
        m.cuff(f'lowerleg.{x}', 0.05, 0.98, 0.025, 0.03, PLATE, th=0.025); k = bh(f'lowerleg.{x}'); tg(k + V((0, -0.11, -0.06)), (0.05 * s, -0.12, 1), 0.3, 0.11, METAL, f'lowerleg.{x}', flat=0.35); ring(m.bits, *m.on(f'upperleg.{x}', 0.5)[:2], m.on(f'upperleg.{x}', 0.5)[2] + 0.01, 0.05, 0.02, LEATHER, f'upperleg.{x}', sides=11)
        for bone in (f'hand.{x}', f'foot.{x}'):      # cold light burning off her hands and feet
            c = bh(bone).lerp(bt(bone), 0.6); m.ball(c, (0.085, 0.085, 0.085), GLOW, bone, g=0.6); [tg(c + V((0.04 * math.cos(a), 0.04 * math.sin(a), 0)), (0.45 * math.cos(a), 0.45 * math.sin(a), 1 if 'hand' in bone else -1), 0.32, 0.075, GLOW, bone, rings=5, bend=V((0, 0.3, 0.5)), bendk=0.4) for a in (0.4, 1.7, 3.0, 4.4)]
    m.band(CH.z + 0.02, 0.19, PLATE, 'chest', most=0.5); f = m.front(0, CH.z + 0.04) or CH; slab(m, [(a, CH.z + c) for a, c in ((0, -0.2), (0.12, -0.02), (0.25, 0.12), (0.13, 0.1), (0, 0.04), (-0.13, 0.1), (-0.25, 0.12), (-0.12, -0.02))], f.y - 0.07, f.y - 0.01, METAL, 'chest', 0.86)
    m.belt(0.1, 0.1, PLATE, th=0.035); f = m.front(0, HP.z + 0.1) or HP; tg(f + V((0, -0.04, 0.06)), (0, -0.1, -1), 0.34, 0.13, METAL, 'hips', flat=0.25, rings=4); K.lathe(m.bits, HD + V((0, 0.03, -0.1)), V((0, 0.15, 1)), [(0, 0.2), (0.04, 0.2), (0.12, 0.17), (0.11, 0.14), (0, 0.17)], METAL, 'chest', sides=14)
    b0 = (m.at(math.pi, CH.z)[0] or CH).y; vs, gs, fs, bn = [], [], [], []; R_, C_ = 9, 9      # the cape, near black, wider than she is, to the ground
    for th in (0.0, 0.03):
        for i in range(R_):
            t = i / (R_ - 1)
            for j in range(C_): u = (j / (C_ - 1) - 0.5) * 2; vs.append(V((u * (0.24 + 0.3 * t ** 0.7), b0 + 0.05 + 0.26 * t - 0.12 * u * u * (1 - 0.3 * t) + 0.025 * math.cos(j * math.pi) * t + th, CH.z + 0.2 - (CH.z + 0.12) * t))); gs.append(0.3 + 0.7 * (j % 2)); bn.append('chest' if t < 0.45 else 'hips')
    q = lambda k, i, j: k * R_ * C_ + i * C_ + j
    for i in range(R_ - 1):
        for j in range(C_ - 1): fs += [(q(0, i, j), q(0, i + 1, j), q(0, i + 1, j + 1), q(0, i, j + 1)), (q(1, i, j), q(1, i, j + 1), q(1, i + 1, j + 1), q(1, i + 1, j))]
        fs += [(q(0, i, 0), q(1, i, 0), q(1, i + 1, 0), q(0, i + 1, 0)), (q(0, i, C_ - 1), q(0, i + 1, C_ - 1), q(1, i + 1, C_ - 1), q(1, i, C_ - 1))]
    m.bits.add(vs, fs, FUR, gs, bn); [tg(hp(0.07 * s, 0.1, -0.03), (0.3 * s * i, 0.4, -1), 0.45, 0.05, HAIR, part=m.hair, bend=V((0, 0.2, -1)), bendk=0.6, rings=7) for s in (1, -1) for i in range(3)]
    def paint(b):
        sk = ramp3(b, ((34, 70, 116), (104, 160, 204), (196, 232, 250)), 4.0); st = ss(0.35, 0.5, np.sin(b.z * 26 + 6 * b.ax)) * (b.ax > 0.16); sk = mix(sk, rgb(24, 40, 78) * b.occ, st * 0.35); mt = metal(b, (16, 18, 26), (92, 98, 116))
        return b.layer(sk, ((HEAD, facepaint(b, m, sk, rgb(24, 40, 70), rgb(50, 70, 120))), (HAIR, furr(b, ((80, 100, 124), (170, 196, 214), (240, 250, 255)))), (PLATE, mt), (METAL, metal(b, (34, 38, 50), (146, 154, 172))), (LEATHER, ramp3(b, ((14, 14, 20), (42, 42, 54), (84, 84, 98)))), (FUR, ramp3(b, ((8, 10, 16), (26, 32, 44), (62, 72, 92)), 5.0)), (GLOW, mix(rgb(40, 180, 235), rgb(214, 250, 255), b.g) * one(b)), (EYE, rgb(170, 246, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.8)


if __name__ == '__main__': FORMS[FORM]()
