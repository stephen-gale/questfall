# The peoples of Northrend's dungeons on KayKit's Barbarian rig (outkit.py: the body and what dresses it):
#
#   ymirjar        a vrykul raised in the Lich King's service: pale blue-grey and bare to the waist, black dreadlocks and a long
#                  plaited beard, one horned fur shoulder, wrapped arms, a skull-buckled belt over red rags, fur-topped boots, a
#                  greatsword.
#   ymirjarseer    their necromancer: bald above long white hair, a white beard to the belt, tattoos on his breast, tufted
#                  shoulders, a long patterned brown skirt, shadow in his hands.
#   ironvrykul     a vrykul of living iron: grey-green metal skin, a beard in five beaded ropes, a dark kilt, flared bracers and
#                  greaves cut with runes that burn blue, a broad gold blade.
#   sjonnir        the shaper of them all: taller and broader, bald but for a ridge, bare-fisted, two plaits before his ears.
#   runeconstruct  a dwarf of blocks: boulder fists bigger than his chest, crystal set in his shoulders, a pale belt with a
#                  burning rune, plated boots.
#   irongiant      a giant of black iron: a stone beard to the waist, spiked shoulders over his ears, skirts of plate, blue runes.
#   faceless       a thing from below: a hanging trunk of feelers for a face, one arm a huge coiled feeler, the other a claw,
#                  shell plates on its shoulders, a long scaled apron.
#   diretroll      a troll three times too broad: ox tusks, long ears, banded forearms, painted war marks, knuckles near the floor.
#   fleshgiant     a giant sewn from the dead: a small lolling head, a spill of violet gut, boils and bone spurs, wrapped limbs.
#   argent         the Argent Crusade's champion: bright white-silver plate, a grey tabard with a sun, red hair, a spiked mace.
#   argentpriest   its priestess: white and gold robes, winged shoulders, dark hair pinned up, a great gold staff.
#   soulreaper     a small dead thing in a tall stitched hood, a beaked iron mask, a scythe twice its height.
#   centrifuge     a broken giant of carved plate held in the air round a white star, one shoulder gone.
#
#   python scripts/blender/northhalls.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outhalls import *
from outhalls import curve_, blade_
from herokit import Hero
from kinds import stand
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
PLATE = 17       # (outhalls' own is fur's id: these wear both)
lit = lambda c, b: c / np.maximum(b.occ, 0.05)
LOCK = lambda t: 1 - t ** 2.4
def bands(z, zs, w=0.02): return np.clip(sum(ss(w, w * 0.5, np.abs(z - q)) for q in zs), 0, 1)
def rope(m, p, d, L, w, pid=None, bone='head', n=6, bead=True, bend=(0, 0, -1), bendk=0.6):
    """A plait: beads of hair one under another, a ring near its end."""
    pid = HAIR if pid is None else pid; d = V(d).normalized(); q = V(p)
    for i in range(n):
        r = w * (1 - 0.4 * i / n); K.ellipsoid(m.hair, q, (r, r * 0.9, L / n * 0.72), pid, bone, rot=V((0, 0, 1)).rotation_difference(d), seg=6, rings=4, g=0.25 + 0.5 * (i % 2))
        q = q + d * (L / n); d = (d + V(bend) * (bendk / n)).normalized()
    if bead: ring(m.bits, q - d * 0.02, d, w * 0.35, 0.04, w * 0.35, METAL, bone, sides=7)
    m.tg(q, d, L * 0.2, w * 0.6, pid, bone, part=m.hair, rings=3)
def crop(m, n, L, w, a1=2.0, up=0.1, down=1.0, e=0.12, pid=None, drop=1.4, back=0.35):
    """Long hair off the back and sides of the skull (a: a round from the nape)."""
    for k in range(n): a = -a1 + 2 * a1 * k / (n - 1); m.tg(m.hp(0.12 * math.sin(a), 0.03 + 0.11 * math.cos(a), e + 0.02 * (k % 2)), (0.42 * math.sin(a), back * math.cos(a) + 0.1, up - 0.75), L * (1 - 0.12 * (k % 2)), w, HAIR if pid is None else pid, part=m.hair, bend=V((0, 0, -down)), bendk=drop, rings=7, flat=0.6, profile=LOCK)
def furtop(m, bone, t, L=0.2, w=0.07, n=12, pid=FUR, down=True):
    c, d, r = m.on(bone, t); N.tufts(m.bits, c, V((0, 0, -1)) if down else d, r - 0.01, n, L, w, pid, bone)
def rag(m, n, L, w, pid, z=0.02, sway=0.25, only=None):
    for k in range(n):
        a = math.tau * k / n
        if only and not only(a): continue
        loc, q = m.at(a, m.HP.z + z, m.wtree); loc and m.tg(loc, (q.x * sway, q.y * sway, -1), L * (1 + 0.18 * math.sin(k * 2.3)), w, pid, 'hips', flat=0.3, rings=5, profile=lambda t: 1 - 0.6 * t ** 3)
def muscle(b, m, sk, d, k=0.55):
    """The breast, the ribs and the belly's blocks, drawn on as shadow."""
    z = b.z - m.CH.z; f = ss(0.1, 0.5, b.front) * (b.ax < 0.42); w = m.CH.z - m.HP.z
    a = np.exp(-((z + 0.13 * w / 0.5 + 0.05 * np.cos(b.ax * 9)) / 0.018) ** 2) * (b.ax < 0.33) + np.exp(-(b.ax / 0.014) ** 2) * (z < 0.12) * (z > -0.75 * w)
    for q in (0.38, 0.54, 0.7): a = a + np.exp(-((z + q * w) / 0.013) ** 2) * (b.ax < 0.14)
    a = a + np.exp(-((b.ax - 0.15) / 0.016) ** 2) * (z < -0.3 * w) * (z > -0.8 * w)
    return mix(sk, d * b.occ, np.clip(a, 0, 1) * f * k)
def rune(m, pts, bone, pid=GLOW, r=0.014): pipe(m, [V(p) for p in pts], lambda t: r, pid, bone, sides=5)
def tuskface(m, k=1.0): pass


@form
def ymirjar():
    m = stand('vrykul', 'Ymirjar'); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.2, at=(0, -0.1, 0.12), brow=0.75, jaw=1.2, eye=(0.026, 0.01, 0.012), nose=1.2); hp = m.hp
    for k in range(15): a = -2.3 + 4.6 * k / 14; tg(hp(0.115 * math.sin(a), 0.03 + 0.11 * math.cos(a), 0.12 + 0.02 * (k % 2)), (0.4 * math.sin(a), 0.22 * math.cos(a), -0.7), 0.66 - 0.1 * (k % 3), 0.04, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.0, rings=8, sides=5, profile=lambda t: 1 - 0.55 * t)
    for s in (1, -1): rope(m, hp(0.05 * s, -0.16, -0.12), (0.12 * s, -0.35, -1), 0.5, 0.036); tg(hp(0.03 * s, -0.17, -0.05), (0.8 * s, -0.3, -0.6), 0.16, 0.03, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=0.9)
    rope(m, hp(0, -0.17, -0.14), (0, -0.45, -1), 0.62, 0.042, n=7)
    for s, x in SIDES:
        c0, d0, r0 = m.on(f'lowerarm.{x}', 0.5); m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.022, 0.022, LEATHER); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.012, 0.05, 0.022, CLOTH if i % 2 else FUR, f'lowerarm.{x}') for i, t in enumerate((0.05, 0.28, 0.5, 0.72, 0.94))]
        m.cuff(f'lowerleg.{x}', 0.12, 1.0, 0.035, 0.045, LEATHER); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.035, 0.05, 0.018, FUR, f'lowerleg.{x}') for t in (0.55, 0.78)]; furtop(m, f'lowerleg.{x}', 0.12, 0.26, 0.085, 13)
    u = bh('upperarm.r'); m.shell(-1, 'r', (0.05, 0, 0.05), (0.21, 0.22, 0.11), LEATHER, 0.35, 0.5); N.tufts(m.bits, u + V((-0.08, 0, 0.06)), V((-0.8, 0, -0.6)), 0.15, 13, 0.19, 0.07, FUR, 'upperarm.r'); tg(u + V((-0.04, 0, 0.14)), (-0.7, 0, 1), 0.42, 0.085, BONE, 'upperarm.r', bend=V((0.5, 0, 0.6)), bendk=0.8, rings=7)
    m.belt(0.13, 0.13, LEATHER, th=0.045); f = m.front(0, HP.z + 0.13) or HP; m.ball(f + V((0, -0.06, 0)), (0.085, 0.05, 0.085), BONE, 'hips', g=0.7); [m.ball(f + V((0.033 * s, -0.1, 0.012)), (0.02, 0.014, 0.022), MOUTH, 'hips', g=0) for s in (1, -1)]; [m.ball((m.at(a, HP.z + 0.13)[0] or HP) + V(m.at(a, 0)[1]) * 0.05, 0.028, METAL, 'hips', seg=7, rings=5) for a in (0.6, 1.1, 1.6, -0.6, -1.1, -1.6)]
    rag(m, 16, 0.36, 0.1, CLOTH, 0.08); rag(m, 9, 0.22, 0.1, LEATHER, 0.1); [tg(f + V((0.06 * k, -0.02, -0.06)), (0.05 * k, -0.15, -1), 0.6 - 0.05 * abs(k), 0.09, CLOTH, 'hips', flat=0.25, rings=5, profile=lambda t: 1 - 0.5 * t ** 3) for k in (-1, 0, 1)]
    hl = m.staff(-0.42, 0.16, 0.027, LEATHER); m.ball(hl(0, -0.44, 0), 0.05, METAL, 'hand.r'); tg(hl(-0.17, 0.17, 0), hl(1, 0, 0) - hl(0, 0, 0), 0.34, 0.036, METAL, 'hand.r', profile=lambda t: 1); m.blade(hl, [(-0.07, 0.07, 0.18), (-0.075, 0.075, 0.4), (-0.068, 0.068, 1.2), (-0.055, 0.055, 1.45), (0, 0, 1.68)], WING, th=0.026)
    def paint(b):
        sk = b.hide(rgb(20, 44, 58), rgb(74, 122, 134), rgb(150, 192, 194), 5.0) * b.occ; n = b.noise(3.0, 3, 5); sk = mix(sk, rgb(38, 84, 112) * b.occ, ss(0.5, 0.75, n) * 0.55); sk = muscle(b, m, sk, rgb(18, 40, 54)); sk = mix(sk, rgb(104, 60, 74) * b.occ, ss(0.6, 0.78, b.noise(5.0, 2, 8)) * 0.4)
        hd = facepaint(b, m, mix(sk, rgb(96, 92, 120) * b.occ, 0.35), rgb(20, 18, 34), rgb(70, 50, 72)); lt = b.hide(rgb(38, 30, 28), rgb(98, 80, 68), rgb(160, 138, 116), 6.0) * b.occ
        leg = np.where(b.z < bh('lowerleg.l').z - 0.05, lt, lit(sk, b) * b.occ)
        return b.layer(sk, ((LEGS, np.where(b.z < bh('foot.l').z + 0.12, sk, leg)), (HEAD, hd), (HAIR, b.fur(rgb(14, 12, 14), rgb(52, 42, 40), rgb(110, 94, 86))), (LEATHER, lt), (FUR, b.fur(rgb(72, 66, 66), rgb(160, 152, 146), rgb(232, 226, 216))), (CLOTH, b.hide(rgb(48, 8, 8), rgb(134, 34, 26), rgb(190, 84, 58), 6.0) * b.occ), (METAL, b.metal(rgb(70, 56, 40), rgb(206, 160, 96))), (WING, b.metal(rgb(110, 122, 134), rgb(246, 250, 252))), (BONE, b.horn(rgb(120, 104, 82), rgb(214, 198, 166), rgb(250, 242, 218))), (MOUTH, rgb(24, 10, 12) * one(b)), (EYE, rgb(130, 220, 255) * one(b))))
    m.paint(FORM, paint, strength=0.6)


@form
def ymirjarseer():
    m = stand('vrykul', 'Ymirjarseer'); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.18, at=(0, -0.07, 0.15), brow=0.85, jaw=1.15, eye=(0.024, 0.009, 0.011), nose=1.15); hp = m.hp; crop(m, 13, 0.75, 0.062, 2.0, e=0.08, drop=1.9)
    for k in range(7): u = (k - 3) / 3; tg(hp(0.1 * u, -0.13 + 0.05 * u * u, -0.1 + 0.03 * abs(u)), (0.25 * u, -0.4, -1), 0.58 - 0.2 * abs(u), 0.055, HAIR, part=m.hair, bend=V((-0.5 * u, 0.25, -1)), bendk=0.7, rings=7, flat=0.75, profile=LOCK)
    for s in (1, -1): tg(hp(0.02 * s, -0.17, -0.055), (0.7 * s, -0.4, -0.7), 0.22, 0.035, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.0); rope(m, hp(0.12 * s, -0.03, 0.02), (0.25 * s, -0.25, -1), 0.6, 0.034)
    rope(m, hp(0, -0.27, -0.42), (0, 0.05, -1), 0.42, 0.055, n=5)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); [m.shell(s, x, (ox, 0, oz), (0.2 * q, 0.22 * q, 0.1 * q), PLATE, 0.35 + 0.3 * i, 0.5) for i, (ox, oz, q) in enumerate(((0.04, 0.06, 1.05), (0.14, 0.0, 0.95)))]
        for k in range(5): tg(u + V((0.03 * s, -0.12 + 0.06 * k, 0.12)), (0.35 * s + 0.1 * s * (k % 2), 0.35 * (k - 2) / 2, 1), 0.42, 0.07, FUR, f'upperarm.{x}', flat=0.4, rings=5, profile=lambda t: 0.6 + 1.0 * t - 1.55 * t ** 3)
        m.cuff(f'lowerarm.{x}', 0.05, 0.95, 0.03, 0.04, LEATHER); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.025, 0.035, 0.022, METAL, f'lowerarm.{x}') for t in (0.08, 0.36, 0.64, 0.92)]; ring(m.bits, *m.on(f'upperarm.{x}', 0.72)[:2], m.on(f'upperarm.{x}', 0.72)[2] - 0.004, 0.05, 0.018, CLOTH, f'upperarm.{x}')
        h = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.8); [tg(h + V((0.0, 0.13 * math.cos(a), 0.13 * math.sin(a))), (0.3 * s, -math.sin(a), math.cos(a)), 0.2, 0.034, GLOW, f'hand.{x}', bend=V((0, -math.cos(a), -math.sin(a))), bendk=1.2, sides=5, rings=5) for a in np.linspace(0, math.tau, 6)[:-1]]
    m.skirt(HP.z + 0.12, 0.07, 0.31, 0.5, CLOTH, wave=0.05, folds=8, legs=0.75, ry=0.95, flare=0.75); m.belt(0.14, 0.12, LEATHER, th=0.05); f = m.front(0, HP.z + 0.14) or HP; m.ball(f + V((0, -0.06, 0)), (0.09, 0.03, 0.07), METAL, 'hips', g=0.9)
    def paint(b):
        sk = b.hide(rgb(66, 50, 54), rgb(146, 122, 122), rgb(208, 188, 184), 5.0) * b.occ; f = ss(0.15, 0.4, b.front); z = b.z - CH.z - 0.03; tat = np.clip(ss(0.02, 0.01, np.abs(np.sqrt((b.ax - 0.14) ** 2 + z ** 2) - 0.1)) + ss(0.016, 0.008, np.abs(np.sqrt((b.ax - 0.14) ** 2 + z ** 2) - 0.055)) + ss(0.25, 0.4, np.sin(b.ax * 60 + 2.4 * np.sin(b.z * 34)) * np.sin(b.z * 52)) * (z < -0.12), 0, 1); body = mix(sk, rgb(96, 44, 38) * b.occ, 0); body = mix(body, rgb(236, 220, 204) * b.occ, tat * f * (b.ax < 0.27) * (z < 0.1) * 0.9)
        br = b.hide(rgb(26, 16, 10), rgb(82, 58, 34), rgb(136, 104, 66), 5.0) * b.occ; gold = b.metal(rgb(96, 58, 24), rgb(212, 156, 82)); fr = b.y < 0; u = b.ax / (0.16 + 0.12 * np.clip((HP.z - b.z) / HP.z, 0, 1)); h = b.z / HP.z; q = np.sqrt((b.x / 1.25) ** 2 + ((b.z - 0.3 * HP.z) / 0.8) ** 2)
        pat = np.clip(ss(0.1, 0.05, np.abs(u - 1)) + ss(0.022, 0.012, np.abs(q - 0.1)) + ss(0.014, 0.008, np.abs(b.ax - 0.03)) * (h < 0.62) * (h > 0.42) + (u < 1) * ss(0.02, 0.01, np.abs(h - 0.7 + 0.13 * np.cos(b.x * 13))) + (u < 1) * ss(0.02, 0.01, np.abs(h - 0.5 - 0.1 * np.cos(b.x * 13))) + bands(b.z, (0.13,), 0.02), 0, 1) * fr
        dark = b.hide(rgb(26, 12, 8), rgb(66, 36, 18), rgb(108, 68, 38), 5.0) * b.occ; cl = np.where((u > 1) + (h < 0.55) * fr > 0, dark, br); cl = np.where(fr, cl, br); cl = mix(cl, gold, pat * 0.65)
        return b.layer(body, ((LEGS, np.where(b.z < bh('foot.l').z + 0.1, sk, lit(br, b) * 0.7)), (HEAD, facepaint(b, m, sk, rgb(40, 24, 40), rgb(120, 80, 90))), (HAIR, b.fur(rgb(118, 124, 144), rgb(208, 212, 224), rgb(252, 252, 255))), (PLATE, mix(b.hide(rgb(48, 12, 8), rgb(132, 48, 28), rgb(196, 98, 58), 6.0) * b.occ, gold, ss(0.8, 0.95, b.g) * 0.8)), (FUR, mix(rgb(150, 66, 26), rgb(240, 196, 140), ss(0.1, 0.8, b.g)) * b.occ), (LEATHER, b.hide(rgb(30, 18, 12), rgb(96, 58, 32), rgb(158, 108, 66), 6.0) * b.occ), (METAL, gold), (CLOTH, cl), (GLOW, mix(rgb(90, 40, 200), rgb(170, 120, 255), b.g) * one(b)), (EYE, rgb(150, 225, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.6)


def BVH(m):
    if not hasattr(m, 'skt'): m.skt = K.surface([m.sk])
    return m.skt
def ironbody(m, sjon=False):
    tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.15, at=(0, -0.05, 0.16), brow=0.85, jaw=1.2, eye=(0.026, 0.01, 0.013), nose=1.15); hp = m.hp
    if sjon: [tg(hp(0, -0.09 + 0.055 * k, 0.17 - 0.012 * k * k), (0, 0.2 * k - 0.1, 1), 0.13, 0.04, HAIR, part=m.hair, rings=4, sides=5) for k in range(4)]; [rope(m, hp(0.13 * s, -0.02, 0.03), (0.3 * s, -0.2, -1), 0.62, 0.04, n=7) for s in (1, -1)]
    else: crop(m, 11, 0.62, 0.05, 1.9, e=0.1, drop=1.0); [tg(hp(0.045 * (k % 3 - 1), -0.11 + 0.03 * k, 0.15 + 0.02 * (k % 3 == 1)), (0.1 * (k % 3 - 1), 0.95, 0.4 - 0.08 * k), 0.24, 0.055, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=0.9, rings=5) for k in range(7)]; [rope(m, hp(0.09 * q, 0.13, 0.02), (0.3 * q, 0.5, -1), 0.5, 0.036, n=6) for q in (-1, 0, 1)]
    for u in (-2, -1, 0, 1, 2): rope(m, hp(0.05 * u, -0.15 + 0.022 * abs(u), -0.1 + 0.02 * abs(u)), (0.1 * u, -0.4, -1), 0.78 - 0.13 * abs(u), 0.04, n=8)
    for s in (1, -1): tg(hp(0.025 * s, -0.17, -0.05), (0.8 * s, -0.3, -0.5), 0.2, 0.036, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.1)
    for s, x in SIDES:
        # bracers flared at the elbow, a point standing off each; a rune down the back of the hand
        la, le = bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'); m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.075, 0.025, PLATE, sides=9); c, d, r = m.on(f'lowerarm.{x}', 0.12); tg(c + V((0, 0.03, r + 0.05)), (-0.6 * s, 0.25, 0.8), 0.24, 0.11, PLATE, f'lowerarm.{x}', flat=0.45, rings=4); tg(c + V((0, -r - 0.04, 0)), (-0.7 * s, -0.8, 0), 0.18, 0.09, PLATE, f'lowerarm.{x}', flat=0.45, rings=4)
        c1, _, r1 = m.on(f'lowerarm.{x}', 0.85)
        for ang in (0.35, 1.5, 2.65): q = V((0, -math.sin(ang), math.cos(ang))); rune(m, [c + q * (r + 0.075), c.lerp(c1, 0.45) + q * (r + 0.05) + V((0, 0.035, 0)), c.lerp(c1, 0.55) + q * (r + 0.045) - V((0, 0.03, 0)), c1 + q * (r1 + 0.035)], f'lowerarm.{x}', r=0.013)
        m.cuff(f'lowerleg.{x}', -0.02, 1.0, 0.045, 0.035, PLATE, sides=9); c, d, r = m.on(f'lowerleg.{x}', 0.05); c1, _, r1 = m.on(f'lowerleg.{x}', 0.9)
        for ang in (-0.7, 0.0, 0.7, 2.2, -2.2): q = V((math.sin(ang), -math.cos(ang), 0)); t = V((math.cos(ang), math.sin(ang), 0)); rune(m, [c + q * (r + 0.05) + t * 0.02, c.lerp(c1, 0.35) + q * (r + 0.05) - t * 0.03, c.lerp(c1, 0.5) + q * (r + 0.05) + t * 0.035, c1 + q * (r1 + 0.045) - t * 0.01], f'lowerleg.{x}', r=0.013)
        f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.12, 0.085), (0.125, 0.24, 0.1), LEATHER, f'toes.{x}', g=0.5); [tg((f.x + 0.06 * k, f.y - 0.3, 0.1), (0.25 * k, -0.6, 1), 0.13, 0.036, METAL, f'toes.{x}', rings=4) for k in (-1, 0, 1)]
    m.skirt(HP.z + 0.17, HP.z - 0.42, 0.34, 0.46, CLOTH, wave=0.02, folds=6, legs=0.6, ry=0.92, rows=5, flare=0.7); m.belt(0.17, 0.09, LEATHER, th=0.045); f = m.front(0, HP.z + 0.17) or HP
    m.sk = bpy.data.objects['skirt']
    def on(a, z): o = V((math.sin(a), -math.cos(a) * 0.9, 0)); k = (HP.z + 0.17 - z) / 0.59; d = o.normalized(); w = K.hit(BVH(m), V((0, 0, z)) + d * 1.4, -d)[0]; return w + d * 0.008 if w else V((o.x * 0.45, o.y * 0.45, z))
    z = HP.z
    rune(m, [on(-0.32, z + 0.06), on(-0.42, z - 0.1), on(0, z - 0.2), on(0.42, z - 0.1), on(0.32, z + 0.06), on(-0.32, z + 0.06)], 'hips', r=0.017); rune(m, [on(-0.13, z - 0.02), on(0, z - 0.1), on(0.13, z - 0.02)], 'hips', r=0.017)
    for s in (1, -1): rune(m, [on(1.5 * s, z + 0.03), on(1.15 * s, z - 0.02), on(1.05 * s, z - 0.2), on(0.78 * s, z - 0.28)], 'hips', r=0.016); rune(m, [on(2.6 * s, z + 0.02), on(2.3 * s, z - 0.12), on(2.6 * s, z - 0.25)], 'hips', r=0.016)
    def paint(b):
        sk = b.hide(rgb(16, 20, 16), rgb(70, 80, 62), rgb(142, 152, 118), 4.0) * b.occ; sk = muscle(b, m, sk, rgb(18, 22, 18), 0.7); cr = ss(0.035, 0.012, np.abs(np.mod(b.noise(2.4, 2, 6) * 4, 1) - 0.5)); sk = mix(sk, rgb(24, 30, 24) * b.occ, cr * 0.45); hd = facepaint(b, m, sk, rgb(10, 14, 14), rgb(50, 52, 46)); dk = b.metal(rgb(18, 18, 20), rgb(82, 76, 70)); rust = b.hide(rgb(20, 14, 12), rgb(62, 44, 36), rgb(112, 82, 64), 5.0) * b.occ
        cl = mix(b.hide(rgb(10, 10, 12), rgb(38, 34, 34), rgb(76, 66, 60), 5.0) * b.occ, dk, 0.3); body = np.where(b.ax > 9, sk, sk)
        return b.layer(body, ((LEGS, lit(cl, b) * 0.9), (HEAD, hd), (HAIR, b.fur(rgb(22, 12, 10), rgb(74, 46, 36), rgb(136, 96, 76))), (PLATE, mix(dk, rgb(150, 124, 98) * b.occ, ss(0.75, 1.0, b.g) * 0.4)), (LEATHER, rust), (CLOTH, cl), (METAL, b.metal(rgb(104, 82, 50), rgb(236, 200, 126))), (WING, b.metal(rgb(124, 86, 34), rgb(255, 224, 138))), (FIN, b.metal(rgb(50, 60, 72), rgb(176, 192, 204))), (GLOW, mix(rgb(30, 190, 240), rgb(140, 246, 255), b.g) * one(b)), (EYE, rgb(130, 246, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.7)


@form
def ironvrykul():
    m = stand('vrykul', 'Ironvrykul')
    hl = m.staff(-0.2, 0.14, 0.028, LEATHER); m.ball(hl(0, -0.22, 0), 0.045, WING, 'hand.r'); m.ball(hl(0, 0.16, 0), (0.13, 0.045, 0.05), WING, 'hand.r')
    m.blade(hl, [(-0.06, 0.1, 0.17), (-0.05, 0.17, 0.3), (0.05, 0.27, 0.55), (0.07, 0.3, 0.75), (0.0, 0.26, 1.0), (-0.12, 0.14, 1.2), (-0.26, -0.2, 1.38)], WING, th=0.035)
    ironbody(m)


@form
def sjonnir():
    m = Hero(KK, OUT, 'Sjonnir', 'knight', 'dwarf', dye=dict(skin=(rgb(38, 46, 40), rgb(150, 162, 144)), hair=(rgb(24, 16, 12), rgb(104, 78, 58)), eyes=(rgb(90, 230, 255), rgb(170, 250, 255))), bald=True)
    ironbody(m, True)


def slab(m, pts, y0, y1, pid, bone, k=0.8, g=0.6, off=(0, 0, 0)):
    """A plate cut to an outline (x, z), from front to back, its edges bevelled."""
    n = len(pts); cx = sum(p[0] for p in pts) / n; cz = sum(p[1] for p in pts) / n; L = [(y0, k), (y0 + (y1 - y0) * 0.25, 1), (y0 + (y1 - y0) * 0.75, 1), (y1, k)]; vs = [V((cx + (x - cx) * q, y, cz + (z - cz) * q)) + V(off) for y, q in L for x, z in pts]
    fs = [(i * n + j, i * n + (j + 1) % n, i * n + n + (j + 1) % n, i * n + n + j) for i in range(3) for j in range(n)] + [tuple(range(n))[::-1], tuple(range(3 * n, 4 * n))]; m.bits.add(vs, fs, pid, [1.0] * n + [g] * 2 * n + [0.4] * n, bone)
sym = lambda P: P + [(-x, q) for x, q in P[::-1] if abs(x) > 1e-4]
def rock(m, c, r, bone, pid=METAL, n=7, seed=1, squash=(1, 1, 1), g0=0.35):
    """A faceted boulder: rings of a few corners, no two alike."""
    q = random_(seed); vs, gs, fs = [], [], []; rows = 5
    for j in range(rows):
        e = -1.25 + 2.5 * j / (rows - 1)
        for k in range(n): a = math.tau * (k + 0.5 * (j % 2)) / n; w = r * (0.9 + 0.2 * q.random()); vs.append(V(c) + V((math.cos(a) * math.cos(e) * w * squash[0], math.sin(a) * math.cos(e) * w * squash[1], math.sin(e) * w * squash[2]))); gs.append(g0 + 0.6 * q.random())
    for j in range(rows - 1):
        for k in range(n):
            a, b_, c_, d = j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k
            fs += [(a, b_, d), (b_, c_, d)] if j % 2 == 0 else [(a, b_, c_), (a, c_, d)]
    m.bits.add(vs, fs + [tuple(range(n))[::-1], tuple(range((rows - 1) * n, rows * n))], pid, gs, bone)
def random_(s): import random; return random.Random(s)


@form
def runeconstruct():
    m = Man(KK, OUT, 'Runeconstruct', leg=1.65, sh=0.55, arm=1.1, w=1.0, ak=0.8, lk=0.8, hk=0.8, fk=1.0, bend={'chest': 4, 'head': -4}, wide=1.75); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; B = lambda bone, it, pid=METAL: blocks(m, bone, it, pid)
    z = CH.z + 0.02
    slab(m, sym([(0.0, z - 0.42), (0.2, z - 0.4), (0.4, z + 0.0), (0.46, z + 0.2), (0.3, z + 0.32), (0.0, z + 0.34)]), -0.3, 0.3, METAL, 'chest', 0.84); slab(m, sym([(0.0, z - 0.36), (0.13, z - 0.3), (0.3, z + 0.04), (0.2, z + 0.16), (0.0, z + 0.05)]), -0.36, -0.2, METAL, 'chest', 0.84, 0.9)
    # the face sunk between the shoulders under a hood of stone, the beard cut in slabs
    hz = HD.z + 0.06; hy = HD.y - 0.2; slab(m, sym([(0.0, hz - 0.1), (0.13, hz - 0.08), (0.17, hz + 0.1), (0.1, hz + 0.25), (0.0, hz + 0.29)]), hy - 0.06, hy + 0.3, METAL, 'head', 0.82, 0.7); slab(m, sym([(0.0, hz - 0.03), (0.09, hz - 0.03), (0.105, hz + 0.1), (0.0, hz + 0.13)]), hy - 0.1, hy, PLATE, 'head', 0.86, 0.6); slab(m, sym([(0.0, hz + 0.1), (0.13, hz + 0.1), (0.12, hz + 0.16), (0.0, hz + 0.17)]), hy - 0.14, hy, METAL, 'head', 0.9, 1.0); slab(m, sym([(0, hz + 0.0), (0.024, hz + 0.0), (0.017, hz + 0.1), (0, hz + 0.1)]), hy - 0.15, hy, METAL, 'head', 0.9, 0.8)
    [m.ball((0.052 * s, hy - 0.105, hz + 0.075), (0.032, 0.014, 0.015), EYE, 'head', rot((0, 1, 0), -0.2 * s), 1) for s in (1, -1)]
    for x_, L, w in ((0.0, 0.4, 0.055), (0.085, 0.32, 0.045), (-0.085, 0.32, 0.045)): slab(m, [(x_ - w, hz - 0.02), (x_ + w, hz - 0.02), (x_ + w * 0.8, hz - L * 0.7), (x_, hz - L), (x_ - w * 0.8, hz - L * 0.7)], hy - 0.17, hy - 0.05, METAL, 'head', 0.85, 0.75)
    # the belt, pale, with its burning rune; a kilt of blocks
    slab(m, sym([(0.0, HP.z - 0.12), (0.34, HP.z - 0.1), (0.4, HP.z + 0.16), (0.0, HP.z + 0.17)]), -0.3, 0.3, PLATE, 'hips', 0.88); slab(m, sym([(0.0, HP.z - 0.3), (0.16, HP.z - 0.24), (0.2, HP.z - 0.08), (0.0, HP.z - 0.08)]), -0.27, 0.24, METAL, 'hips', 0.86)
    for dz in (0.05, -0.03): rune(m, [(-0.1, -0.315, HP.z + dz + 0.06), (0, -0.325, HP.z + dz - 0.02), (0.1, -0.315, HP.z + dz + 0.06)], 'hips', r=0.022)
    for s, x in SIDES:
        ua, ue, la, le, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}'); ul, ll, f = bh(f'upperleg.{x}'), bh(f'lowerleg.{x}'), bh(f'foot.{x}')
        slab(m, [(ua.x - 0.24 * s, ua.z - 0.1), (ua.x + 0.14 * s, ua.z - 0.14), (ua.x + 0.24 * s, ua.z + 0.02), (ua.x + 0.02 * s, ua.z + 0.26), (ua.x - 0.24 * s, ua.z + 0.3)][::s], -0.31, 0.31, PLATE, 'chest', 0.86); slab(m, [(ua.x - 0.18 * s, ua.z - 0.06), (ua.x + 0.1 * s, ua.z - 0.1), (ua.x + 0.17 * s, ua.z + 0.02), (ua.x + 0.0 * s, ua.z + 0.19), (ua.x - 0.18 * s, ua.z + 0.23)][::s], -0.345, 0.345, METAL, 'chest', 0.86); [tg((ua.x + dx * s, -0.345, ua.z + 0.17 - 0.35 * abs(dx + 0.12)), (0.25 * s, 0, -1), L, 0.06, GLOW, 'chest', sides=4, flat=0.5, rings=5, profile=lambda t: 1 - abs(2 * t - 0.9) ** 1.6 * 0.95) for dx, L in ((-0.13, 0.3), (-0.02, 0.26))]; [tg(ua + V((dx * s, dy, 0.08)), (0.35 * s, dy * 1.5, 1), L, 0.062, GLOW, 'chest', sides=4, rings=5, profile=lambda t: 0.9 + 0.3 * t if t < 0.5 else 1.05 - 2.0 * (t - 0.5) ** 1.5) for dx, dy, L in ((-0.08, -0.17, 0.32), (0.08, -0.2, 0.26), (-0.08, 0.16, 0.3), (0.1, 0.17, 0.24)) if dy > 0]
        B(f'upperarm.{x}', [(ua.lerp(ue, 0.65), (0.13, 0.12, 0.12), (0, 0, 0))]); K.lathe(m.bits, la - V((0.06 * s, 0, 0)), V((s, 0, 0)), [(0, 0.0), (0, 0.13), (0.1, 0.2), (0.34, 0.29), (0.4, 0.24), (0.4, 0)], METAL, f'lowerarm.{x}', sides=7)
        rock(m, ha.lerp(he, 0.55) + V((0.05 * s, 0, 0)), 0.33, f'hand.{x}', LEATHER, 5, 5 + (s > 0), (1.05, 1.1, 1.05)); K.lathe(m.bits, ha - V((0.16 * s, 0, 0)), V((s, 0, 0)), [(0, 0.24), (0.0, 0.33), (0.1, 0.35), (0.1, 0.24)], PLATE, f'hand.{x}', sides=7); [rock(m, he + V((0.2 * s, 0.13 * k, -0.07)), 0.12, f'hand.{x}', LEATHER, 6, 9 + k, (1.2, 0.9, 1)) for k in (-1, 0, 1)]
        B(f'upperleg.{x}', [(ul.lerp(ll, 0.6), (0.14, 0.14, 0.13), (0, 0, 0))]); K.lathe(m.bits, V((f.x, f.y, ll.z + 0.06)), V((0, 0, -1)), [(0, 0), (0, 0.17), (0.05, 0.22), (0.12, 0.19), (ll.z - 0.05, 0.24), (ll.z - 0.02, 0.2), (ll.z - 0.02, 0)], PLATE, f'lowerleg.{x}', sides=8)
        slab(m, [(f.x - 0.2, 0.0), (f.x + 0.2, 0.0), (f.x + 0.21, 0.09), (f.x + 0.15, 0.2), (f.x - 0.15, 0.2), (f.x - 0.21, 0.09)], f.y - 0.36, f.y + 0.16, LEATHER, f'foot.{x}', 0.8); slab(m, [(f.x - 0.225, 0.0), (f.x + 0.225, 0.0), (f.x + 0.23, 0.08), (f.x - 0.23, 0.08)], f.y - 0.4, f.y + 0.19, PLATE, f'foot.{x}', 0.88)
    def paint(b):
        n = b.noise(4.0, 3, 5); st = mix(rgb(34, 32, 28), rgb(98, 94, 82), 0.25 + 0.4 * n + 0.35 * b.g); st = mix(st, rgb(156, 162, 154), ss(0.2, 0.9, b.up) * 0.4) * (0.45 + 0.55 * b.occ); cr = ss(0.03, 0.012, np.abs(np.mod(b.noise(2.6, 2, 6) * 5, 1) - 0.5)); st = mix(st, rgb(170, 168, 140), cr * 0.35); pl = mix(rgb(74, 78, 66), rgb(166, 170, 146), 0.2 + 0.4 * n + 0.4 * b.g) * (0.45 + 0.55 * b.occ); dk = mix(rgb(30, 28, 28), rgb(88, 82, 76), 0.2 + 0.4 * n + 0.4 * b.g) * (0.45 + 0.55 * b.occ)
        return b.layer(st, ((PLATE, pl), (METAL, st), (LEATHER, dk), (GLOW, mix(rgb(20, 120, 240), rgb(110, 220, 255), b.g) * one(b)), (EYE, rgb(130, 230, 255) * one(b))))
    N.finish(FORM, [m.bits.build()], paint, glow=[EYE, GLOW], strength=0.7)


@form
def faceless():
    m = Man(KK, OUT, 'Faceless', leg=2.6, sh=0.42, arm=1.45, w=1.12, ak=0.95, lk=0.95, hk=1.0, fk=1.3, bend={'spine': 6, 'chest': 16, 'head': -14}, wide=1.45, waist=0.86, hump=0.9, toes=3); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.04, 0.1, 0.17, 0.95, 1.15, 1.1); hb(0, 0.1, 0.24, 0.12, 0.85, 1.1, 1.0); hb(0, -0.06, 0.0, 0.13, 1.0, 1.0, 1.1); hb(0, -0.12, 0.08, 0.06, 1.7, 0.8, 0.6)
        for s in (1, -1): hb(0.09 * s, -0.12, 0.05, 0.035, 1.3, 0.9, 0.7, neg=True); hb(0.1 * s, -0.03, 0.02, 0.07)
    m.head((0, -0.16, 0.14), sculpt, 1.35, ratio=0.15); hp = m.hp; m.eyes(0.082, 0.052, (0.03, 0.012, 0.014), -0.4)
    # the face: a curtain of feelers, long in the middle, reaching to his belt
    for u, L, w in ((0, 1.0, 0.11), (1, 0.95, 0.062), (-1, 0.95, 0.062), (2, 0.7, 0.05), (-2, 0.7, 0.05), (3, 0.5, 0.04), (-3, 0.5, 0.04)): tg(hp(0.036 * u, -0.13 + 0.012 * abs(u), -0.02), (0.07 * u, -0.6, -1), L, w * 1.15, HEAD, bend=V((0.02 * u, 0.3, -0.9)), bendk=1.2, rings=10, profile=lambda t: 1 - 0.75 * t ** 1.3)
    for k in range(4): tg(hp(0, 0.02 + 0.08 * k, 0.3 - 0.05 * k), (0, 0.8, 1 - 0.2 * k), 0.26 - 0.03 * k, 0.07, FIN, flat=0.6, rings=5)
    for s in (1, -1): [tg(hp(0.12 * s, 0.06 + 0.06 * k, 0.12 - 0.04 * k), (1 * s, 0.7, 0.3), 0.2, 0.05, FIN, rings=4) for k in range(3)]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for i, (ox, oz, q) in enumerate(((0.02, 0.09, 1.05), (0.15, 0.02, 1.0), (0.25, -0.08, 0.8))): m.shell(s, x, (ox, 0.02, oz), (0.28 * q, 0.31 * q, 0.14 * q), PLATE, 0.3 + 0.3 * i, 0.5, bone='chest')
        for (dx, dy, dz), L in (((0.02, 0.0, 0.2), 0.42), ((0.14, 0.08, 0.14), 0.36), ((0.24, -0.02, 0.04), 0.3)): tg(u + V((dx * s, dy, dz)), (0.9 * s, 0.35, 0.75), L, 0.08, PLATE, 'chest', bend=V((0.2 * s, 0, 0.9)), bendk=0.7, rings=6)
    # the left arm all one great feeler, curling under itself; the right a forked claw
    la, ha, he = bh('lowerarm.l'), bh('hand.l'), bt('hand.l'); P = [bh('upperarm.l').lerp(la, 0.5), la, la.lerp(ha, 0.6) + V((0.02, 0, -0.02)), ha + V((0.14, -0.02, -0.02)), ha + V((0.42, -0.06, 0.02)), ha + V((0.62, -0.12, 0.2)), ha + V((0.52, -0.2, 0.4)), ha + V((0.32, -0.22, 0.38))]
    pipe(m, [curve_(P, i / 21) for i in range(22)], lambda t: float(np.interp(t, [0, 0.2, 0.45, 0.6, 0.8, 1], [0.13, 0.15, 0.19, 0.17, 0.1, 0.025])), HEAD, ['upperarm.l', 'lowerarm.l', 'lowerarm.l', 'hand.l', 'hand.l', 'hand.l', 'hand.l'], sides=10); ring(m.bits, *m.on('upperarm.l', 0.75)[:2], m.on('upperarm.l', 0.75)[2], 0.09, 0.04, PLATE, 'upperarm.l')
    for i in range(5): p = curve_(P, 0.42 + 0.11 * i); m.ball(p + V((0, -0.12 + 0.015 * i, -0.08)), 0.045 - 0.004 * i, FIN, 'hand.l' if i > 1 else 'lowerarm.l', g=0.9, seg=7, rings=5)
    m.cuff('lowerarm.r', 0.2, 0.95, 0.03, 0.045, PLATE); h, e = bh('hand.r'), bt('hand.r'); [tg(e + V((0.02, 0.09 * k, 0)), (-1, 0.35 * k, -0.1), 0.46, 0.075, HEAD, 'hand.r', bend=V((0, 0, -1)), bendk=1.2, rings=7) for k in (-1, 0, 1)]; tg(h + V((-0.05, -0.1, 0)), (-0.6, -1, 0), 0.32, 0.06, HEAD, 'hand.r', bend=V((-1, 0, -0.4)), bendk=1.0)
    m.belt(0.12, 0.12, LEATHER, th=0.05); f = m.front(0, HP.z + 0.12) or HP; tg(f + V((0, -0.06, 0.1)), (0, -0.1, -1), 0.22, 0.09, GLOW, 'hips', sides=4, flat=0.4, rings=5, profile=lambda t: 1 - abs(2 * t - 1) ** 1.3 * 0.95)
    y0 = f.y - 0.05; dz = HP.z - 0.16       # the apron: scale over scale to the shins on a backing cloth
    N.panel(m.bits, [V((0, y0, HP.z + 0.05)), V((0, y0 - 0.05, HP.z - dz * 0.4)), V((0, y0 - 0.06, HP.z - dz * 0.7)), V((0, y0 - 0.03, 0.14))], 0.2, 0.02, CLOTH, 'hips', taper=0.0)
    for row in range(6):
        for k in range(4 + row % 2): u = k - (3 + row % 2) / 2; tg(V((0.105 * u, y0 - 0.05 - 0.012 * min(row, 4), HP.z - 0.02 - dz * 0.158 * row)), (0.02 * u, -0.12, -1), dz * 0.27, 0.115, CLOTH, 'hips', flat=0.25, rings=4, profile=lambda t: 1 - t ** 3)
    rag(m, 14, 0.4, 0.12, LEATHER, 0.06, only=lambda a: 0.6 < a < math.tau - 0.6); m.toeclaws(0.12, 0.05, pid=CLAW)
    PAL = {'violet': dict(sk=((44, 16, 58), (128, 66, 138), (206, 146, 204)), pl=((18, 12, 28), (56, 42, 74), (116, 96, 134)), cl=((24, 14, 34), (66, 42, 84), (120, 88, 134)), gem=(255, 150, 40), eye=(255, 190, 80)), 'deep': dict(sk=((12, 18, 62), (30, 70, 70), (122, 150, 56)), pl=((14, 22, 30), (52, 70, 78), (120, 142, 140)), cl=((16, 28, 26), (62, 82, 52), (134, 142, 86)), gem=(120, 255, 170), eye=(150, 255, 110))}
    def paint(b, C=PAL['deep']):
        T = lambda k: [rgb(*c) for c in C[k]]; sk = b.hide(*T('sk'), 5.0) * b.occ; d = T('sk')[0]; sk = mix(sk, d * b.occ, ss(0.58, 0.72, b.noise(7.0, 2, 4)) * 0.55); hd = mix(sk, d * 0.7, ss(0.45, 0.75, 0.5 + 0.5 * np.sin(b.g * 60)) * (b.pid == HEAD)[..., None] * (b.z < m.HC.z)[...] * 0.35)
        pl = b.hide(*T('pl'), 5.0) * b.occ; pl = mix(pl, T('pl')[2], ss(0.8, 1.0, b.g) * 0.5)
        return b.layer(sk, ((LEGS, sk), (HEAD, hd), (PLATE, pl), (FIN, mix(sk, T('sk')[2] * b.occ, 0.6)), (LEATHER, b.hide(*T('cl'), 6.0) * b.occ * 0.8), (CLOTH, mix(b.hide(*T('cl'), 6.0), T('cl')[0], ss(0.7, 1.0, b.g) * 0.7) * b.occ), (CLAW, b.horn(rgb(30, 24, 30), rgb(90, 78, 84), rgb(190, 176, 170))), (GLOW, rgb(*C['gem']) * one(b)), (EYE, rgb(*C['eye']) * one(b))))
    def every(b): K.save_tex(paint(b, PAL['violet']), f'{OUT}/{FORM}-violet_texture.png'); return paint(b)
    m.paint(FORM, every, glow=[EYE, GLOW], strength=0.6)


@form
def diretroll():
    m = Man(KK, OUT, 'Diretroll', leg=2.0, sh=0.62, arm=1.75, w=1.6, ak=1.55, lk=1.3, hk=2.25, fk=1.75, bend={'spine': 14, 'chest': 32, 'head': -34}, wide=2.2, waist=0.92, hump=2.0, belly=0.5, fingers=3, toes=2, spine=1.05); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.03, 0.05, 0.15, 0.9, 1.1, 0.95); hb(0, -0.1, -0.05, 0.12, 1.1, 1.0, 0.85); hb(0, -0.13, 0.06, 0.055, 1.9, 0.8, 0.55); hb(0, -0.2, -0.005, 0.045, 0.9, 1.4, 1.2); hb(0, -0.25, -0.03, 0.035, 1.1, 1, 0.8); hb(0, -0.17, -0.1, 0.07, 1.5, 0.8, 0.6)
        for s in (1, -1): hb(0.062 * s, -0.165, 0.022, 0.03, 1.3, 0.9, 0.7, neg=True); hb(0.1 * s, -0.1, -0.03, 0.055)
    m.head((0, -0.42, -0.06), sculpt, 1.7, ratio=0.16); hp = m.hp; m.eyes(0.06, 0.022, (0.026, 0.012, 0.013), -0.3); m.ball(hp(0, -0.225, -0.085), (0.1, 0.04, 0.024), MOUTH, 'head', g=0); [tg(hp(0.028 * k, -0.25, -0.1), (0, -0.1, 1), 0.05, 0.016, BONE, rings=3) for k in (-2, -1, 0, 1, 2)]
    for s in (1, -1):
        tg(hp(0.085 * s, -0.22, -0.09), (0.35 * s, -0.75, -0.7), 0.74, 0.085, BONE, bend=V((0.15 * s, 0.25, -0.9)), bendk=0.9, rings=10, profile=lambda t: 1 - 0.75 * t ** 1.8); tg(hp(0.13 * s, 0.0, 0.05), (1 * s, 0.25, 0.35), 0.5, 0.13, HEAD, flat=0.35, bend=V((0, 0, 0.4)), bendk=0.4, rings=7, profile=lambda t: 0.6 + 1.3 * t - 1.85 * t ** 2.2)
        N.ring(m.bits, hp(0.13 * s, -0.24, -0.125), V((0.35 * s, -0.75, -0.7)), 0.075, 0.09, 0.03, LEATHER, 'head', sides=9)
    [tg(hp(0.05 * k, 0.02, 0.17 - 0.008 * k * k), (0.3 * k, 1, 0.1), 0.34, 0.075, HAIR, part=m.hair, flat=0.5, rings=6, bend=V((0, 0.2, -1)), bendk=1.0) for k in (-2, -1, 0, 1, 2)]
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.1, 1.02, 0.06, 0.1, LEATHER, th=0.05, sides=15); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.065, 0.075, 0.035, METAL, f'lowerarm.{x}', sides=15) for t in (0.12, 0.56, 1.0)]
        c, d, r = m.on(f'lowerarm.{x}', 0.33); [m.ball(c + V((0, math.cos(a), math.sin(a))) * (r + 0.08), 0.035, METAL, f'lowerarm.{x}', seg=6, rings=4, g=1) for a in np.linspace(0, math.tau, 9)[:-1]]
        m.cuff(f'lowerleg.{x}', 0.25, 0.95, 0.04, 0.06, LEATHER, sides=13); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.045, 0.06, 0.03, METAL, f'lowerleg.{x}', sides=13) for t in (0.28, 0.9)]
    m.toeclaws(0.12, 0.06, 2); m.belt(0.16, 0.2, LEATHER, th=0.06); m.belt(0.05, 0.05, METAL, th=0.085); f = m.front(0, HP.z + 0.05) or HP
    N.panel(m.bits, [f + V((0, -0.07, -0.02)), f + V((0, -0.12, -0.24)), f + V((0, -0.08, -0.48))], 0.22, 0.02, LEATHER, 'hips', taper=0.35); rag(m, 13, 0.3, 0.16, LEATHER, 0.04, only=lambda a: a > 0.5 and a < math.tau - 0.5)
    for s, x in SIDES:      # three great fingers and a thumb, hanging open, a black nail to each
        h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); d = (e - h).normalized()
        for k, (dy, dx) in enumerate(((-0.17, -0.05), (-0.07, 0.05), (0.07, 0.06), (0.17, 0.0))): p = e + V((dx * s, dy, 0.02)); q = d + V((0.12 * s, dy * 1.5, -0.35)); tg(p, q, 0.42, 0.105, LEGS, bone=f'hand.{x}', rings=6, profile=lambda t: 1 - 0.45 * t ** 2); tg(p + q.normalized() * 0.35, q + V((0, -0.3, -0.3)), 0.2, 0.065, CLAW, bone=f'hand.{x}', rings=5)
    PAL = {'trollgore': dict(sk=((18, 62, 76), (74, 146, 152), (150, 206, 204)), mk=(108, 28, 84), mk2=(226, 200, 48), face=(98, 28, 88)), 'atalalarion': dict(sk=((50, 18, 10), (132, 58, 30), (196, 116, 74)), mk=(210, 160, 24), mk2=(62, 66, 160), face=(214, 158, 22)),
           'gurubashberserker': dict(sk=((24, 40, 52), (78, 116, 134), (148, 184, 192)), mk=(96, 40, 82), mk2=(180, 150, 60), face=(110, 48, 92)), 'gurubashberserker_amani': dict(sk=((26, 48, 16), (94, 134, 62), (176, 204, 128)), mk=(158, 38, 24), mk2=(70, 90, 180), face=(170, 44, 28)), 'grilek': dict(sk=((26, 32, 18), (92, 106, 70), (176, 188, 146)), mk=(52, 100, 32), mk2=(170, 160, 60), face=(76, 128, 44)),
           'blue': dict(sk=((30, 58, 96), (90, 146, 184), (164, 214, 226)), mk=(112, 44, 142), mk2=(232, 206, 70), face=(92, 40, 130)), 'white': dict(sk=((104, 140, 138), (196, 226, 214), (244, 255, 246)), mk=(150, 24, 92), mk2=(40, 190, 150), face=(196, 30, 110))}
    def paint(b, C=PAL['white']):
        sk = b.hide(*(rgb(*c) for c in C['sk']), 4.0) * b.occ; mk = ss(0.62, 0.72, 0.5 + 0.5 * np.sin(b.noise(1.7, 2, 11) * 30 + b.z * 9)); arm = (b.ax > m.CH.x + 0.42) * (b.ax < abs(bh('lowerarm.l').x)); body = mix(sk, rgb(*C['mk']) * b.occ, mk * arm * 0.85); body = mix(body, rgb(*C['mk2']) * b.occ, ss(0.1, 0.06, np.sqrt((b.ax - 0.66) ** 2 + (b.y + 0.0) ** 2)) * ss(0.2, 0.6, b.up) * 0.9)
        HC, k = m.HC, m.hs; hd = mix(sk, rgb(*C['face']) * b.occ, ss(0.13, 0.1, b.ax / k) * ss(-0.02, 0.1, b.front) * ss(0.13, 0.08, np.abs(b.z - HC.z - 0.0)) * 0.85); hd = mix(hd, rgb(14, 8, 18), np.exp(-(((b.ax - 0.06 * k) / (0.03 * k)) ** 2 + ((b.z - HC.z - 0.025 * k) / (0.018 * k)) ** 2)) * ss(0.1, 0.5, b.front))
        return b.layer(body, ((LEGS, sk), (HEAD, hd), (HAIR, b.fur(rgb(24, 20, 22), rgb(62, 54, 54), rgb(116, 104, 100))), (LEATHER, mix(b.hide(rgb(16, 18, 22), rgb(52, 50, 54), rgb(104, 98, 96), 6.0), rgb(190, 176, 60), ss(0.55, 0.8, np.sin(b.z * 46 + 2.4 * np.sin(b.y * 22)) * np.cos(b.y * 30)) * (b.ax > 0.5) * 0.9) * b.occ), (METAL, b.metal(rgb(96, 100, 110), rgb(228, 224, 214))), (CLOTH, b.hide(rgb(70, 8, 12), rgb(166, 28, 28), rgb(220, 90, 66), 6.0) * b.occ), (BONE, b.horn(rgb(150, 116, 74), rgb(228, 206, 160), rgb(255, 248, 224))), (CLAW, b.horn(rgb(30, 28, 34), rgb(76, 72, 80), rgb(150, 146, 150))), (MOUTH, rgb(60, 14, 26) * one(b)), (EYE, rgb(255, 214, 70) * one(b))))
    def every(b): [K.save_tex(paint(b, PAL[k]), f'{OUT}/{FORM}-{k}_texture.png') for k in PAL if k != 'white']; return paint(b)
    m.paint(FORM, every, strength=0.5)



@form
def irongiant():
    m = Man(KK, OUT, 'Irongiant', leg=2.75, sh=0.55, arm=1.5, w=1.6, ak=1.4, lk=1.35, hk=1.75, fk=1.7, bend={'spine': 4, 'chest': 12, 'head': -14}, wide=1.6, belly=0.5, hump=1.0, waist=1.0, fingers=4, toes=0); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.55, at=(0, -0.3, 0.07), brow=0.95, jaw=1.2, eye=(0.03, 0.012, 0.013), nose=1.5); hp = m.hp
    crop(m, 11, 0.5, 0.09, 1.9, e=0.12, drop=0.8); [tg(hp(0.06 * k, -0.1, 0.16), (0.12 * k, 0.9, 0.5), 0.3, 0.09, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.0, flat=0.6) for k in (-1, 0, 1)]
    for k in range(9): u = (k - 4) / 4; tg(hp(0.14 * u, -0.13 + 0.07 * u * u, -0.09 + 0.07 * abs(u)), (0.45 * u, -0.6, -1), 0.72 - 0.32 * abs(u), 0.1, HAIR, part=m.hair, bend=V((-0.2 * u, 0.2, -1)), bendk=0.6, rings=7, sides=5, profile=lambda t: 1 - t ** 2.2)
    for s in (1, -1): tg(hp(0.03 * s, -0.19, -0.05), (0.75 * s, -0.4, -0.7), 0.36, 0.06, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.0, sides=5); rope(m, hp(0.12 * s, -0.13, -0.05), (0.2 * s, -0.55, -1), 0.92, 0.07, n=7)
    rope(m, hp(0, -0.3, -0.36), (0, -0.12, -1), 0.78, 0.1, n=6)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); [m.shell(s, x, (ox, 0, oz), (0.29 * q, 0.35 * q, 0.13 * q), PLATE, 0.32 + 0.3 * i, 0.5, bone='chest') for i, (ox, oz, q) in enumerate(((0.0, 0.14, 1.0), (0.13, 0.04, 1.0)))]
        for dx, dy, L in ((-0.06, -0.15, 0.3), (0.08, -0.17, 0.34), (0.2, -0.08, 0.3), (0.0, 0.04, 0.4), (0.14, 0.08, 0.36), (0.02, 0.2, 0.3), (0.22, 0.1, 0.26)): tg(u + V((dx * s, dy, 0.36 - 0.5 * max(0, dx))), (0.35 * s + dx * 1.6 * s, dy, 1), L * 1.15, 0.065, WING, 'chest', sides=5, rings=4)
        for k in (-1, 0, 1): m.ball(u + V((0.16 * s, -0.36 + 0.03 * abs(k), 0.05 + 0.02 * k)) + V((0.1 * k, 0, 0)), 0.035, METAL, 'chest', seg=6, rings=4, g=1)
        # great forearm guards cut with a rune, and shin guards the same
        m.cuff(f'lowerarm.{x}', -0.02, 0.98, 0.1, 0.09, PLATE, th=0.05, sides=9); c, d, r = m.on(f'lowerarm.{x}', 0.05); ring(m.bits, c, d, r + 0.11, 0.09, 0.05, LEATHER, f'lowerarm.{x}', sides=9); c, d, r = m.on(f'lowerarm.{x}', 0.5); ring(m.bits, c, d, r + 0.1, 0.06, 0.045, LEATHER, f'lowerarm.{x}', sides=9)
        for ang in (0.5, 1.9): q = V((0, -math.sin(ang), math.cos(ang))); t = V((0, math.cos(ang), math.sin(ang))); o = c + q * (r + 0.155); rune(m, [o + d * a + t * b_ for a, b_ in ((-0.12, -0.06), (-0.12, 0.07), (0.0, 0.09), (0.13, 0.05), (0.13, -0.05), (0.02, -0.09), (-0.12, -0.06))], f'lowerarm.{x}', r=0.016); rune(m, [o + d * a + t * b_ for a, b_ in ((-0.05, 0.0), (0.06, 0.02), (0.02, -0.04))], f'lowerarm.{x}', r=0.014)
        c, d, r = m.on(f'upperarm.{x}', 0.78); q = V((0, -0.85, 0.5)).normalized(); rune(m, [c + q * (r + 0.01) + V((a * s, 0, b_)) for a, b_ in ((-0.1, 0.05), (0.02, 0.02), (0.02, -0.04), (0.1, -0.05))], f'upperarm.{x}', r=0.016)
        m.cuff(f'lowerleg.{x}', -0.1, 0.4, 0.07, 0.06, PLATE, th=0.05, sides=9); c, d, r = m.on(f'lowerleg.{x}', 0.12); rune(m, [c + V((a * 1.0, -r - 0.1, b_)) for a, b_ in ((-0.1, 0.07), (0.1, 0.08), (0.11, -0.05), (-0.09, -0.08), (-0.1, 0.07))], f'lowerleg.{x}', r=0.015); rune(m, [c + V((a, -r - 0.1, b_)) for a, b_ in ((-0.04, 0.03), (0.03, 0.03), (-0.02, -0.04), (0.04, -0.04))], f'lowerleg.{x}', r=0.013)
        f = bh(f'foot.{x}'); m.cuff(f'lowerleg.{x}', 0.62, 1.05, 0.06, 0.09, PLATE, th=0.05, sides=9); blocks(m, f'toes.{x}', [((f.x, f.y - 0.15, 0.1), (0.21, 0.34, 0.11), (0, 0, 0))], PLATE); blocks(m, f'toes.{x}', [((f.x, f.y - 0.06, 0.2), (0.17, 0.2, 0.1), (-0.25, 0, 0))], PLATE)
    # the vest, and skirts of plate hung at front, back and sides
    m.belt(0.14, 0.18, PLATE, th=0.06); f = m.front(0, HP.z + 0.1) or HP; w = 0.34
    for a, L, W in ((0, 0.62, 0.25), (0.95, 0.42, 0.2), (-0.95, 0.42, 0.2), (math.pi, 0.62, 0.3), (2.0, 0.45, 0.2), (-2.0, 0.45, 0.2)):
        loc, q = m.at(a, HP.z + 0.1, m.wtree); loc = loc or HP
        if abs(a) < 1.6 or a == math.pi: N.panel(m.bits, [loc + q * 0.05, loc + q * 0.13 - V((0, 0, L * 0.45)), loc + q * 0.12 - V((0, 0, L))], W, 0.05, CLOTH if a else PLATE, 'hips', taper=0.25) if a in (0, math.pi) else tg(loc + q * 0.05, (q.x * 0.35, q.y * 0.35, -1), L, W, CLOTH, 'hips', flat=0.25, rings=4, profile=lambda t: 1 - 0.5 * t ** 3)
        else: tg(loc + q * 0.05, (q.x * 0.35, q.y * 0.35, -1), L, W, CLOTH, 'hips', flat=0.25, rings=4, profile=lambda t: 1 - 0.5 * t ** 3)
    o, q = m.at(-0.62, HP.z + 0.13, m.wtree); o = (o or HP) + q * 0.09; t = V((q.y, -q.x, 0)); rune(m, [o + t * a + V((0, 0, b_)) for a, b_ in ((-0.1, 0.05), (0.1, 0.06), (0.06, -0.05), (-0.02, -0.08), (-0.1, 0.05))], 'hips', r=0.015)
    def paint(b):
        n = b.noise(4.0, 3, 5); sk = b.hide(rgb(44, 38, 34), rgb(122, 108, 92), rgb(190, 174, 150), 4.0) * b.occ; cr = ss(0.03, 0.012, np.abs(np.mod(b.noise(2.6, 2, 6) * 5, 1) - 0.5)); sk = mix(sk, rgb(216, 206, 180) * b.occ, cr * 0.35); vest = b.hide(rgb(18, 18, 20), rgb(62, 60, 58), rgb(112, 108, 98), 4.0) * b.occ; vest = mix(vest, rgb(150, 148, 130) * b.occ, cr * 0.4)
        body = np.where((b.ax < CH.x + 0.34) * (b.z > HP.z - 0.1), vest, sk); pl = mix(rgb(20, 24, 38), rgb(70, 78, 102), 0.2 + 0.4 * n + 0.4 * b.g) * b.occ; pl = mix(pl, rgb(150, 156, 160), cr * 0.35 + ss(0.85, 1.0, b.g) * 0.2)
        hr = b.fur(rgb(48, 48, 46), rgb(118, 116, 106), rgb(196, 192, 176))
        return b.layer(body, ((LEGS, mix(sk, vest, 0.35)), (HEAD, facepaint(b, m, sk, rgb(30, 24, 22), rgb(90, 66, 58))), (HAIR, hr), (PLATE, pl), (CLOTH, pl * 0.8), (LEATHER, pl * 0.72), (METAL, b.metal(rgb(96, 84, 58), rgb(220, 200, 150))), (WING, b.metal(rgb(56, 64, 76), rgb(196, 206, 214))), (GLOW, mix(rgb(20, 150, 240), rgb(110, 232, 255), b.g) * one(b)), (EYE, rgb(130, 236, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.7)


@form
def fleshgiant():
    m = Man(KK, OUT, 'Fleshgiant', leg=3.4, sh=0.62, arm=1.85, w=1.45, ak=1.3, lk=1.15, hk=1.9, fk=1.5, bend={'spine': 6, 'chest': 14, 'head': -10}, wide=1.65, hump=1.4, waist=0.74, fingers=3, toes=3, spine=1.3); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.04, 0.07, 0.13, 0.9, 1.05, 1.05); hb(0, -0.07, -0.02, 0.1, 1.05, 0.95, 1.1); hb(0, -0.115, 0.055, 0.05, 1.7, 0.75, 0.6); hb(0, -0.1, -0.13, 0.065, 1.3, 1.0, 0.75); hb(0, -0.15, 0.0, 0.03, 1.0, 0.9, 1.1); hb(0, -0.17, -0.07, 0.045, 1.35, 1, 1.0, neg=True)
        for s in (1, -1): hb(0.055 * s, -0.135, 0.02, 0.03, 1.2, 0.8, 0.8, neg=True); hb(0.085 * s, -0.06, -0.04, 0.045)
    m.head((0.04, -0.24, 0.12), sculpt, 1.45, ratio=0.18); hp = m.hp; m.eyes(0.055, 0.02, (0.024, 0.012, 0.014), -0.25); m.ball(hp(0, -0.125, -0.07), (0.085, 0.05, 0.07), MOUTH, 'head', g=0)
    for k in (-2, -1, 0, 1, 2): tg(hp(0.024 * k, -0.155, -0.02), (0, -0.1, -1), 0.06 if k % 2 else 0.045, 0.02, BONE, rings=3); tg(hp(0.026 * k, -0.155, -0.115), (0, -0.15, 1), 0.075 if k % 2 else 0.05, 0.022, BONE, rings=3)
    for k in range(8): a = -1.9 + 3.8 * k / 7; tg(hp(0.11 * math.sin(a), 0.05 + 0.1 * math.cos(a), 0.05), (0.4 * math.sin(a), 0.3 * math.cos(a), -0.5), 0.36, 0.035, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.2)
    for u in (-1, 0, 1): tg(hp(0.05 * u, -0.1, -0.15), (0.1 * u, -0.3, -1), 0.24 + 0.4 * (u == 1), 0.045, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=0.6)
    # the belly open and spilling over the belt; boils and spurs along the shoulders
    g = V((0.0, -0.17, SP.z + 0.06)); [m.ball(g + V(p), r, FIN, 'spine', g=q, seg=12, rings=8) for p, r, q in (((0, -0.03, -0.02), (0.33, 0.24, 0.25), 0.5), ((-0.14, -0.1, 0.02), (0.14, 0.12, 0.13), 0.8), ((0.13, -0.11, 0.0), (0.15, 0.12, 0.12), 0.65), ((0.0, -0.14, -0.08), (0.17, 0.11, 0.1), 0.9), ((0.02, -0.13, 0.09), (0.13, 0.1, 0.08), 0.75))]
    for k in range(5): a = -0.8 + 0.4 * k; tg(g + V((0.28 * math.sin(a), -0.12 * math.cos(a), 0.2)), (-0.2 * math.sin(a), -0.3, -1), 0.15, 0.05, HEAD, 'spine', rings=4, sides=5)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for (dx, dy, dz), r in (((-0.2, 0.08, 0.31), 0.17), ((-0.02, 0.0, 0.31), 0.12), ((0.06, 0.16, 0.25), 0.14), ((-0.26, 0.26, 0.22), 0.15)): m.ball(u + V((dx * s, dy, dz)), r * (1.1 if s < 0 else 0.85), GLOW, 'chest', g=0.8, seg=10, rings=7)
        c, d, r = m.on(f'upperarm.{x}', 0.6); tg(c + V((0, 0.05, r * 0.6)), (0.5 * s, 0.3, 1), 0.36, 0.1, BONE, f'upperarm.{x}', rings=5); tg(c + d * 0.12 + V((0, 0.1, r * 0.3)), (0.4 * s, 0.7, 0.6), 0.24, 0.07, BONE, f'upperarm.{x}', rings=4)
        for t, o in ((0.0, 0.05), (0.2, 0.02), (0.42, 0.045), (0.64, 0.02), (0.86, 0.05)): c, d, r = m.on(f'lowerarm.{x}', t); ring(m.bits, c, (d + V((0, 0.12 * (o - 0.03) * 30, 0.1))).normalized(), r + o * 0.5, 0.15, 0.045, LEATHER, f'lowerarm.{x}', sides=11, bulge=0.02)
        for t, o in ((0.12, 0.06), (0.36, 0.02), (0.6, 0.045), (0.84, 0.07)): c, d, r = m.on(f'lowerleg.{x}', t); ring(m.bits, c, (d + V((0.12 * s, 0.1 * (o - 0.04) * 30, 0))).normalized(), r + o * 0.5, 0.15, 0.045, LEATHER, f'lowerleg.{x}', sides=11, bulge=0.02)
    m.toeclaws(0.1, 0.06, 3); m.belt(0.02, 0.1, LEATHER, th=0.05); m.skirt(HP.z + 0.03, HP.z - 0.34, 0.36, 0.42, CLOTH, wave=0.06, folds=9, legs=0.8, rows=4); f = m.front(0, HP.z) or HP; [tg(f + V((0.15 * k, -0.05, 0)), (0.02 * k, -0.08, -1), 0.95 - 0.16 * abs(k), 0.2, CLOTH, 'hips', flat=0.25, rings=5, profile=lambda t: 1 - 0.7 * t ** 2.5) for k in (-1, 0, 1)]
    def paint(b):
        sk = b.hide(rgb(48, 54, 40), rgb(126, 132, 98), rgb(196, 192, 146), 3.5) * b.occ; n = b.noise(2.6, 3, 5); sk = mix(sk, rgb(134, 100, 122) * b.occ, ss(0.5, 0.72, n) * 0.6); sk = mix(sk, rgb(70, 100, 100) * b.occ, ss(0.55, 0.8, b.noise(2.2, 3, 12)) * 0.5); sk = muscle(b, m, sk, rgb(40, 44, 34)); sk = np.where((b.z < 0.3 * HP.z), mix(sk, rgb(180, 150, 150) * b.occ, 0.35), sk); hand = (b.ax > abs(bh('hand.l').x)); sk = np.where(hand, mix(sk, rgb(190, 174, 160) * b.occ, 0.5), sk)
        gut = mix(rgb(74, 34, 130), rgb(160, 110, 226), 0.3 + 0.7 * ss(-0.3, 0.8, b.up + 0.6 * b.front)) * (0.5 + 0.5 * b.occ); gut = mix(gut, rgb(60, 20, 90), ss(0.55, 0.8, 0.5 + 0.5 * np.sin(b.noise(4.0, 2, 3) * 22)) * 0.4)
        wr = b.hide(rgb(66, 48, 44), rgb(150, 126, 116), rgb(214, 194, 178), 6.0) * b.occ; cl = b.hide(rgb(24, 14, 58), rgb(66, 48, 128), rgb(116, 96, 176), 5.0) * b.occ; cl = mix(cl, rgb(50, 32, 46) * b.occ, ss(0.4, 0.9, b.g) * 0.6)
        return b.layer(sk, ((LEGS, sk), (HEAD, mix(sk, rgb(176, 130, 120) * b.occ, 0.35)), (HAIR, b.fur(rgb(44, 30, 60), rgb(112, 92, 126), rgb(190, 176, 186))), (FIN, gut), (GLOW, mix(rgb(96, 130, 20), rgb(214, 232, 70), ss(-0.2, 0.8, b.up)) * b.occ), (LEATHER, wr), (CLOTH, cl), (BONE, b.horn(rgb(150, 100, 110), rgb(214, 186, 172), rgb(250, 238, 214))), (CLAW, b.horn(rgb(120, 92, 92), rgb(190, 160, 156), rgb(230, 210, 200))), (MOUTH, rgb(52, 14, 30) * one(b)), (EYE, rgb(255, 130, 60) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.6)


def lady(m, bob):
    """A woman's face and her hair: cut to the jaw, or drawn up in a knot under a band."""
    visage(m, 1.02, female=True, at=(0, -0.02, 0.17), brow=0.5, jaw=0.9, eye=(0.022, 0.009, 0.012), nose=0.9); hp = m.hp; K.ellipsoid(m.hair, hp(0, 0.045, 0.085), (0.142, 0.15, 0.125), HAIR, 'head', seg=14, rings=9, g=0.6)
    if bob:
        for k in range(15): a = -2.45 + 4.9 * k / 14; m.tg(hp(0.115 * math.sin(a), 0.03 + 0.12 * math.cos(a), 0.14), (0.35 * math.sin(a), 0.3 * math.cos(a), -0.7), 0.3 - 0.03 * (abs(a) > 2), 0.055, HAIR, part=m.hair, bend=V((-0.2 * math.sin(a), 0, -1)), bendk=0.8, flat=0.6, rings=6, profile=lambda t: 1 - t ** 4)
        [m.tg(hp(0.03 * k, -0.08, 0.17), (0.4 * k - 0.3, -0.6, -0.35), 0.15, 0.045, HAIR, part=m.hair, flat=0.6, bend=V((0, 0, -1)), bendk=1.0) for k in (-1, 0, 1)]
    else:
        m.ball(hp(0, 0.17, 0.13), (0.075, 0.07, 0.075), HAIR, 'head', g=0.8); ring(m.bits, hp(0, 0.03, 0.105), V((0, -0.15, 1)), 0.145, 0.03, 0.012, WING, 'head', sides=18)


@form
def argent():
    m = Hero(KK, OUT, 'Argent', 'rogue', 'human', dye=dict(hair=(rgb(110, 26, 8), rgb(255, 150, 70)))); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; lady(m, True)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); [m.shell(s, x, (ox, 0, oz), (0.2 * q, 0.21 * q, 0.1 * q), METAL, 0.3 + 0.28 * i, 0.6) for i, (ox, oz, q) in enumerate(((0.02, 0.09, 1.0), (0.09, 0.05, 1.0), (0.15, 0.0, 0.92)))]
        m.cuff(f'lowerarm.{x}', 0.05, 0.98, 0.02, 0.05, METAL); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + o, 0.03, 0.02, WING, f'lowerarm.{x}') for t, o in ((0.08, 0.03), (0.95, 0.055))]; c, d, r = m.on(f'lowerarm.{x}', 0.0); m.ball(c + V((0, 0.02, 0)), (0.085, 0.085, 0.08), METAL, f'lowerarm.{x}', g=0.8)
        m.cuff(f'lowerleg.{x}', -0.02, 0.95, 0.04, 0.025, METAL); c, d, r = m.on(f'lowerleg.{x}', 0.0); m.ball(c + V((0, -r - 0.02, 0.02)), (0.07, 0.05, 0.09), METAL, f'lowerleg.{x}', g=0.9); ring(m.bits, *m.on(f'lowerleg.{x}', 0.12)[:2], m.on(f'lowerleg.{x}', 0.12)[2] + 0.045, 0.035, 0.02, WING, f'lowerleg.{x}'); m.cuff(f'upperleg.{x}', 0.3, 0.85, 0.025, 0.02, METAL)
        f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.1, 0.07), (0.08, 0.18, 0.075), METAL, f'toes.{x}', g=0.7)
    for k in range(3): m.belt(0.12 - 0.075 * k, 0.09, METAL, th=0.035 + 0.012 * k)
    m.belt(0.2, 0.035, WING, th=0.045); f = m.front(0, HP.z + 0.1) or HP; N.panel(m.bits, [f + V((0, -0.05, 0)), f + V((0, -0.1, -0.25)), f + V((0, -0.08, -0.6))], 0.1, 0.016, CLOTH, 'hips', taper=0.0)
    b_ = m.at(math.pi, HP.z + 0.1)[0] or HP; N.panel(m.bits, [b_ + V((0, 0.05, 0)), b_ + V((0, 0.1, -0.25)), b_ + V((0, 0.08, -0.6))], 0.12, 0.016, CLOTH, 'hips', taper=0.0)
    hl = m.staff(-0.3, 0.4, 0.026, LEATHER); d = hl(1, 0, 0) - hl(0, 0, 0)
    ax = (hl(0, 0.5, 0) - hl(0, 0.4, 0)).normalized(); K.lathe(m.bits, hl(0, 0.36, 0), ax, [(0, 0.03), (0, 0.075), (0.09, 0.1), (0.32, 0.15), (0.5, 0.17), (0.52, 0.12), (0.45, 0.0)], BONE, 'hand.r', sides=9); [ring(m.bits, hl(0, 0.36 + t, 0), ax, r + 0.012, 0.08, 0.02, FUR, 'hand.r', sides=9) for t, r in ((0.08, 0.1), (0.28, 0.142))]
    u_, w_ = K.frame(ax); [tg(hl(0, 0.36 + t, 0) + (u_ * math.cos(a) + w_ * math.sin(a)) * r, u_ * math.cos(a) + w_ * math.sin(a), 0.13, 0.035, EYE if False else CLAW, 'hand.r', rings=4) for t, r, o in ((0.08, 0.11, 0), (0.28, 0.15, 0.6)) for a in np.arange(5) * math.tau / 5 + o]
    def paint(b):
        pl = b.metal(rgb(108, 116, 142), rgb(246, 248, 255)); n = b.noise(9.0, 2, 4); pl = mix(pl, rgb(150, 160, 190) * b.occ, ss(0.55, 0.75, n) * 0.25); sk = b.hide(rgb(150, 98, 84), rgb(228, 178, 156), rgb(252, 218, 200)) * b.occ; bl = b.hide(rgb(48, 56, 84), rgb(104, 114, 150), rgb(158, 170, 200)) * b.occ; wh = b.hide(rgb(150, 156, 176), rgb(226, 230, 242), rgb(255, 255, 255)) * b.occ
        z = b.z - CH.z; f = ss(0.0, 0.3, b.front); tab = (b.ax < 0.17) * (b.z < CH.z + 0.14) * (b.z > HP.z + 0.06); q = np.sqrt((b.x / 1.4) ** 2 + (z + 0.02) ** 2); sun = np.clip(ss(0.045, 0.035, q) + ss(0.09, 0.08, q) * ss(0.3, 0.6, np.cos(np.arctan2(z + 0.02, b.x) * 8)), 0, 1); tb = mix(wh, bl, ss(0.13, 0.14, b.ax)); tb = mix(tb, rgb(226, 178, 90) * b.occ, sun); body = np.where(tab, mix(pl, tb, f), pl); body = np.where((b.z > CH.z + 0.17) * (b.ax < 0.12), mix(pl, rgb(40, 40, 48), 0.6), body)
        cl = mix(wh, bl, ss(0.05, 0.06, b.ax))
        return b.layer(body, ((LEGS, pl), (HEAD, facepaint(b, m, sk, rgb(60, 34, 30), rgb(176, 84, 80))), (HAIR, b.fur(rgb(110, 26, 8), rgb(206, 72, 24), rgb(255, 150, 70))), (METAL, pl), (WING, b.metal(rgb(120, 92, 70), rgb(236, 214, 190))), (CLOTH, cl), (LEATHER, b.hide(rgb(30, 26, 40), rgb(70, 64, 92), rgb(120, 112, 140)) * b.occ), (BONE, mix(b.hide(rgb(44, 26, 14), rgb(116, 76, 42), rgb(172, 124, 78), 8.0) * b.occ, rgb(50, 28, 14), ss(0.6, 0.9, 0.5 + 0.5 * np.sin(b.noise(5.0, 1, 2) * 40)) * 0.4)), (FUR, b.metal(rgb(110, 76, 20), rgb(246, 206, 92))), (CLAW, b.metal(rgb(130, 134, 142), rgb(250, 252, 255))), (EYE, rgb(50, 60, 70) * one(b))))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def argentpriest():
    m = Hero(KK, OUT, 'Argentpriest', 'mage', 'human', dye=dict(hair=(rgb(12, 12, 16), rgb(84, 84, 98)), skin=(rgb(108, 66, 50), rgb(226, 178, 148)))); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; lady(m, False)
    m.skirt(HP.z + 0.12, 0.05, 0.25, 0.46, CLOTH, wave=0.05, folds=9, legs=0.7, ry=0.97, flare=0.8); m.skirt(HP.z + 0.14, HP.z - 0.36, 0.265, 0.36, FIN, wave=0.03, folds=7, legs=0.35, ry=0.97, gap=0.42, name='over', flare=0.8); m.belt(0.14, 0.09, LEATHER, th=0.045); f = m.front(0, HP.z + 0.14) or HP; m.ball(f + V((0, -0.05, 0)), (0.065, 0.03, 0.06), METAL, 'hips', g=0.9)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.02, 0, 0.05), (0.15, 0.17, 0.08), FIN, 0.35, 0.6); ring(m.bits, u + V((0.09 * s, 0, 0.0)), V((1 * s, 0, -0.3)), 0.12, 0.04, 0.03, METAL, f'upperarm.{x}')
        for k, L in ((-1, 0.26), (0, 0.36), (1, 0.3)): tg(u + V((0.02 * s, 0.07 * k, 0.1)), (0.35 * s, 0.3 * k + 0.1, 1), L, 0.07, FIN if k else METAL, f'upperarm.{x}', flat=0.3, rings=5, profile=lambda t: 0.75 + 0.7 * t - 1.4 * t ** 3)
        m.cuff(f'upperarm.{x}', 0.35, 1.0, 0.015, 0.025, FIN); m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.025, 0.06, FIN, sides=13); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + o, 0.05, 0.02, METAL, f'lowerarm.{x}', sides=13) for t, o in ((0.7, 0.05), (0.97, 0.062))]
    hl = m.staff(-0.75, 0.95, 0.024, METAL); d = hl(1, 0, 0) - hl(0, 0, 0); P = lambda pts: [hl(*p) for p in pts]
    m.ball(hl(0, 0.6, 0), 0.075, METAL, 'hand.r', g=0.9); m.ball(hl(0, 0.6, 0), 0.05, GLOW, 'hand.r'); [tg(hl(0, 0.62, 0), hl(q * 0.7, 1, 0) - hl(0, 0, 0), 0.18, 0.04, METAL, 'hand.r', flat=0.5) for q in (-1, 1)]
    pipe(m, [curve_(P([(0, 0.8, 0), (0.2, 0.95, 0), (0.3, 1.2, 0), (0.16, 1.42, 0), (-0.06, 1.42, 0)]), i / 14) for i in range(15)], lambda t: 0.04 * (1 - 0.4 * t), METAL, 'hand.r', sides=6); pipe(m, [curve_(P([(0, 0.8, 0), (-0.16, 0.95, 0), (-0.22, 1.15, 0)]), i / 8) for i in range(9)], lambda t: 0.038 * (1 - 0.3 * t), METAL, 'hand.r', sides=6)
    tg(hl(-0.22, 1.12, 0), hl(-0.5, 1, 0) - hl(0, 0, 0), 0.24, 0.085, METAL, 'hand.r', flat=0.4); tg(hl(-0.04, 1.42, 0), hl(-1, 0.45, 0) - hl(0, 0, 0), 0.26, 0.09, METAL, 'hand.r', flat=0.4); tg(hl(0.28, 1.2, 0), hl(1, 0.3, 0) - hl(0, 0, 0), 0.2, 0.07, METAL, 'hand.r', flat=0.4); m.ball(hl(0.02, 1.14, 0), 0.075, GLOW, 'hand.r', g=1)
    def paint(b):
        wh = b.hide(rgb(142, 136, 140), rgb(222, 218, 214), rgb(255, 252, 244), 5.0) * b.occ; bl = b.hide(rgb(66, 84, 116), rgb(146, 168, 200), rgb(208, 224, 242), 5.0) * b.occ; gd = b.metal(rgb(126, 82, 22), rgb(255, 212, 100)); sk = b.hide(rgb(108, 66, 50), rgb(184, 132, 104), rgb(226, 178, 148)) * b.occ
        z = b.z - CH.z; f = ss(0.0, 0.3, b.front); vee = (b.ax < 0.09 + 0.5 * np.maximum(0, z)) * (z > -0.22); body = np.where(b.ax < 0.3, mix(wh, rgb(74, 82, 116) * b.occ, vee * f * 0.9), bl); body = np.where((z > 0.08) * (b.ax < 0.09) * (b.front > 0.1) > 0, sk, body); hem = bands(b.z, (0.1, 0.17), 0.014)
        ov = mix(bl, gd, np.clip(ss(HP.z - 0.31, HP.z - 0.325, b.z) + ss(0.6, 0.62, np.abs(np.arctan2(b.x, -b.y)) / 1.0) * ss(0.7, 0.68, np.abs(np.arctan2(b.x, -b.y))), 0, 1))
        return b.layer(body, ((LEGS, wh), (HEAD, facepaint(b, m, sk, rgb(44, 26, 24), rgb(150, 74, 66))), (HAIR, b.fur(rgb(14, 10, 12), rgb(50, 36, 34), rgb(104, 82, 74))), (CLOTH, mix(wh, gd, hem)), (FIN, ov * (b.ax < 0.45) + bl * (b.ax >= 0.45)), (METAL, gd), (WING, bl), (LEATHER, b.hide(rgb(44, 26, 16), rgb(110, 72, 44), rgb(166, 122, 82)) * b.occ), (GLOW, mix(rgb(255, 120, 60), rgb(200, 255, 140), b.g) * one(b)), (EYE, rgb(44, 40, 44) * one(b))))
    m.paint(FORM, paint, glow=[GLOW], strength=0.5)


@form
def soulreaper():
    m = Man(KK, OUT, 'Soulreaper', leg=0.95, sh=0.42, arm=0.95, w=1.12, ak=0.95, lk=0.7, hk=1.2, fk=1.15, wide=1.2, belly=0.5, waist=1.15, toes=0, bend={'chest': 4, 'head': -4}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0, 0.05, 0.15, 1.0, 1.0, 1.1)
    m.head((0, -0.08, 0.14), sculpt, 1.5, ratio=0.2); hp = m.hp; m.eyes(0.066, 0.045, (0.036, 0.013, 0.02), -0.45)
    # the mask: a brow, a breather over the mouth, prongs below it; the hood round it, its cone laced up the front
    slab(m, sym([(0, hp(0, 0, -0.12).z), (0.15, hp(0, 0, -0.1).z), (0.19, hp(0, 0, 0.0).z), (0.14, hp(0, 0, 0.015).z), (0, hp(0, 0, 0.0).z)]), hp(0, -0.2, 0).y, hp(0, -0.08, 0).y, METAL, 'head', 0.85, 0.5); m.ball(hp(0, -0.17, -0.01), (0.05, 0.05, 0.06), CLOTH, 'head', g=0.9); [m.ball(hp(0.016 * s, -0.203, -0.005), (0.012, 0.01, 0.016), MOUTH, 'head', g=0) for s in (1, -1)]
    [tg(hp(0.035 * k, -0.18, -0.06), (0.1 * k, -0.1, -1), 0.15 - 0.02 * abs(k), 0.04, METAL, flat=0.6, rings=4) for k in (-2, -1, 0, 1, 2)]; slab(m, sym([(0, hp(0, 0, 0.065).z), (0.16, hp(0, 0, 0.115).z), (0.13, hp(0, 0, 0.16).z), (0, hp(0, 0, 0.13).z)]), hp(0, -0.17, 0).y, hp(0, -0.05, 0).y, METAL, 'head', 0.85, 0.7)
    o = hp(0, -0.1, 0.02); K.lathe(m.bits, o, V((0, -0.55, 0.12)), [(-0.3, 0.0), (-0.28, 0.2), (-0.1, 0.33), (0.07, 0.34), (0.1, 0.3), (0.05, 0.26), (-0.04, 0.24)], LEATHER, 'head', sides=16)
    top = hp(0, 0.0, 0.06); P = [top, top + V((0, 0.02, 0.18)), top + V((0, 0.03, 0.42)), top + V((0, 0.0, 0.7)), top + V((0, 0.02, 0.98))]; pipe(m, [curve_(P, i / 11) for i in range(12)], lambda t: 0.34 * (1 - t) ** 0.95 + 0.012, LEATHER, 'head', sides=14)
    for i in range(6):
        t = 0.24 + 0.115 * i; c = curve_(P, t); r = 0.34 * (1 - t) ** 0.95 + 0.012; w = 0.075 * (1 - 0.5 * t); q = V((0, -r - 0.004, 0)); rune(m, [c + q + V((-w, 0.012, -0.035)), c + q, c + q + V((w, 0.012, 0.035))], 'head', BONE, 0.013); i % 2 or rune(m, [c + q + V((-w, 0.012, 0.035)), c + q, c + q + V((w, 0.012, -0.035))], 'head', BONE, 0.012)
    m.skirt(HP.z + 0.18, 0.07, 0.31, 0.42, CLOTH, wave=0.03, folds=8, legs=0.55, ry=1.0); m.belt(0.2, 0.1, METAL, th=0.05); f = m.front(0, HP.z + 0.2) or HP; m.ball(f + V((0, -0.06, 0)), (0.08, 0.04, 0.07), BONE, 'hips', g=0.4); [m.ball(f + V((0.03 * s, -0.095, 0.01)), 0.017, MOUTH, 'hips', g=0, seg=6, rings=4) for s in (1, -1)]
    for s, x in SIDES:
        [m.shell(s, x, (ox, 0, oz), (0.2 * q, 0.24 * q, 0.1 * q), LEATHER, 0.3 + 0.3 * i, 0.5, bone='chest') for i, (ox, oz, q) in enumerate(((0.05, 0.07, 1.0), (0.16, 0.0, 0.95)))]; u = bh(f'upperarm.{x}'); [tg(u + V((0.1 * s, 0.1 * k, 0.12)), (0.6 * s, 0.4 * k, 0.8), 0.2, 0.06, METAL, 'chest', flat=0.5, rings=4) for k in (-1, 0, 1)]
        m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.03, 0.09, LEATHER, sides=11); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + o_, 0.045, 0.025, METAL, f'lowerarm.{x}', sides=11) for t, o_ in ((0.3, 0.05), (0.96, 0.09))]; fo = bh(f'foot.{x}'); m.ball((fo.x, fo.y - 0.14, 0.08), (0.12, 0.23, 0.09), LEATHER, f'toes.{x}', g=0.4)
    hl = m.staff(-0.75, 0.95, 0.024, BONE); m.ball(hl(0, -0.78, 0), 0.045, METAL, 'hand.r'); ring(m.bits, hl(0, 0.8, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.02, 0.24, 0.03, METAL, 'hand.r', sides=8); m.blade(hl, [(-0.08, 0.08, 0.88), (-0.15, 0.13, 1.05), (-0.13, 0.2, 1.3), (0.0, 0.32, 1.55), (0.22, 0.48, 1.72), (0.55, 0.66, 1.8)], WING, th=0.03)
    def paint(b):
        n = b.noise(6.0, 2, 4); lt = mix(rgb(24, 22, 30), rgb(84, 74, 78), 0.3 * n + 0.6 * ss(-0.2, 0.9, b.up + 0.7 * b.front)) * b.occ; mt = b.metal(rgb(34, 44, 50), rgb(130, 146, 148)); cl = mix(rgb(16, 18, 24), rgb(56, 52, 60), 0.3 * n + 0.6 * ss(-0.2, 0.9, b.up + b.front)) * b.occ
        a = np.arctan2(b.x, -b.y); u = np.mod(a / 1.05, 1) - 0.5; v = np.mod((b.z - 0.1) / 0.34, 1) - 0.5; sig = np.clip(ss(0.07, 0.04, np.abs(np.abs(u) + 0.5 * v * np.sign(np.sin(a * 3)) - 0.2)) + ss(0.05, 0.03, np.abs(v + 0.25)) * (np.abs(u) < 0.25), 0, 1) * (np.abs(v) < 0.4); cl2 = mix(cl, rgb(236, 104, 40), sig * 0.9)
        return b.layer(mt * 0.8, ((LEGS, cl), (HEAD, rgb(16, 16, 22) * one(b)), (LEATHER, lt), (METAL, mt), (CLOTH, cl2), (BONE, b.hide(rgb(110, 98, 84), rgb(196, 182, 156), rgb(240, 230, 204)) * b.occ), (WING, mix(rgb(70, 110, 150), rgb(236, 220, 168), ss(0.2, 0.8, b.g)) * (0.5 + 0.5 * b.occ)), (MOUTH, rgb(10, 8, 12) * one(b)), (EYE, rgb(255, 176, 50) * one(b))))
    m.paint(FORM, paint, strength=0.8)


@form
def centrifuge():
    m = Man(KK, OUT, 'Centrifuge', leg=2.75, sh=0.62, arm=1.55, w=0.9, ak=0.8, lk=0.8, hk=1.0, fk=1.0, bend={'chest': 14, 'head': -10}, wide=1.85, spine=1.2); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; z = CH.z + 0.24
    # a carved breast and hood, its back broken open; a star beneath, and every piece hanging clear of the next
    slab(m, sym([(0.0, z - 0.34), (0.2, z - 0.3), (0.44, z - 0.02), (0.38, z + 0.14), (0.0, z + 0.18)]), -0.28, 0.26, METAL, 'chest', 0.82); slab(m, sym([(0.0, z - 0.22), (0.14, z - 0.16), (0.32, z + 0.02), (0.18, z + 0.08), (0.0, z - 0.02)]), -0.37, -0.2, FIN, 'chest', 0.85); slab(m, sym([(0.0, z + 0.02), (0.15, z + 0.06), (0.2, z + 0.24), (0.1, z + 0.36), (0.0, z + 0.4)]), -0.4, 0.06, METAL, 'chest', 0.8, 0.8); slab(m, sym([(0.0, z + 0.1), (0.07, z + 0.12), (0.1, z + 0.24), (0.0, z + 0.3)]), -0.45, -0.3, FIN, 'chest', 0.85); [m.ball((0.06 * s, -0.43, z + 0.15), (0.032, 0.025, 0.014), EYE, 'chest', rot((0, 1, 0), -0.4 * s), 1) for s in (1, -1)]
    c = V((0, -0.12, SP.z + 0.1)); m.ball(c, 0.14, GLOW, 'spine', g=1)
    for k in range(14): a = math.tau * k / 14 + 0.1; tg(c, (math.cos(a), -0.15, math.sin(a)), (0.46, 0.24, 0.34)[k % 3], 0.045, GLOW, 'spine', sides=4, rings=4)
    hz = HP.z - 0.08; slab(m, sym([(0.0, hz - 0.3), (0.12, hz - 0.12), (0.3, hz + 0.08), (0.2, hz + 0.1), (0.0, hz + 0.04)]), -0.18, 0.18, METAL, 'hips', 0.84); slab(m, sym([(0.0, hz - 0.22), (0.08, hz - 0.08), (0.05, hz + 0.0)]), -0.25, -0.12, FIN, 'hips', 0.85)
    for s, x in SIDES:
        ua, ue, la, le, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}'); ul, ll, f = bh(f'upperleg.{x}'), bh(f'lowerleg.{x}'), bh(f'foot.{x}')
        h = 0.62 if s > 0 else 0.4; X = lambda a, b_: (ua.x + a * s, ua.z + b_); slab(m, [X(-0.1, 0.12), X(0.12, 0.1), X(0.34, 0.3), X(0.2, h), X(-0.06, h - 0.1)][::s], -0.17, 0.17, METAL, 'chest', 0.86); slab(m, [X(0.0, 0.2), X(0.1, 0.18), X(0.24, 0.32), X(0.14, h - 0.08), X(0.02, h - 0.16)][::s], -0.22, 0.22, WING, 'chest', 0.85)
        p = ua.lerp(ue, 0.7); K.lathe(m.bits, p - V((0.16 * s, 0, 0)), V((s, 0, 0)), [(0, 0), (0, 0.08), (0.14, 0.14), (0.3, 0.06), (0.3, 0)], FIN, f'upperarm.{x}', sides=6)
        K.lathe(m.bits, la + V((0.04 * s, 0, 0)), V((s, 0, 0)), [(0, 0), (0, 0.15), (0.12, 0.2), (0.38, 0.15), (0.38, 0)], METAL, f'lowerarm.{x}', sides=7)
        if s > 0 or True: vs = [V((la.x + a * s, y, la.z + b_)) for y in (-0.05, 0.05) for a, b_ in ((-0.22, 0.2), (0.02, 0.36), (0.42, 0.3), (0.74, 0.12), (0.4, 0.2), (0.0, 0.2))]; n = 6; m.bits.add(vs, [tuple(range(n))[::-s], tuple(range(n, 2 * n))[::s]] + [(j, (j + 1) % n, n + (j + 1) % n, n + j)[::s] for j in range(n)], FUR, [1, 0.8, 0.6, 1, 0.5, 0.4] * 2, f'lowerarm.{x}')
        m.ball(ha.lerp(he, 0.4), (0.19, 0.2, 0.15), LEATHER, f'hand.{x}', g=0.5); [tg(he + V((0.02 * s, 0.13 * k, 0)), (s, 0.05 * k, -0.25), 0.42, 0.095, LEATHER, f'hand.{x}', sides=6, rings=5, bend=V((0, 0, -1)), bendk=0.5, profile=lambda t: 1 - 0.7 * t) for k in (-1, 0, 1)]
        q = ul.lerp(ll, 0.55); slab(m, [(q.x - 0.1, ll.z + 0.1), (q.x + 0.08, ll.z + 0.1), (q.x + 0.15, ul.z - 0.1), (q.x - 0.1, ul.z - 0.06)], -0.12, 0.12, FIN, f'upperleg.{x}', 0.8); slab(m, [(ll.x, ll.z - 0.05), (ll.x + 0.1, ll.z + 0.08), (ll.x, ll.z + 0.24), (ll.x - 0.1, ll.z + 0.08)], ll.y - 0.27, ll.y - 0.17, FIN, f'lowerleg.{x}', 0.75, 0.9)
        K.lathe(m.bits, V((ll.x, ll.y, ll.z + 0.03)), V((0, 0, -1)), [(0, 0), (0, 0.2), (0.12, 0.26), (0.34, 0.22), (0.36, 0.0)], METAL, f'lowerleg.{x}', sides=7); K.lathe(m.bits, V((ll.x, ll.y, ll.z - 0.32)), V((0, 0, -1)), [(0, 0), (0, 0.19), (ll.z - 0.42, 0.24), (ll.z - 0.33, 0.25), (ll.z - 0.33, 0)], LEATHER, f'lowerleg.{x}', sides=7)
        slab(m, [(f.x - 0.19, 0.0), (f.x + 0.19, 0.0), (f.x + 0.17, 0.13), (f.x + 0.1, 0.2), (f.x - 0.1, 0.2), (f.x - 0.17, 0.13)], f.y - 0.34, f.y + 0.12, LEATHER, f'foot.{x}', 0.78)
    def paint(b):
        n = b.noise(4.0, 3, 5); wh = mix(rgb(112, 104, 124), rgb(226, 216, 226), 0.2 + 0.4 * n + 0.4 * b.g) * (0.45 + 0.55 * b.occ); pk = mix(rgb(120, 24, 92), rgb(238, 104, 190), 0.2 + 0.35 * n + 0.45 * b.g) * (0.45 + 0.55 * b.occ); sc = ss(0.05, 0.025, np.abs(np.mod(b.noise(2.0, 1, 6) * 4.2, 1) - 0.5)); gr = mix(rgb(56, 54, 62), rgb(146, 142, 150), 0.2 + 0.4 * n + 0.4 * b.g) * (0.45 + 0.55 * b.occ)
        return b.layer(wh, ((METAL, mix(wh, pk, sc * 0.85)), (FIN, mix(pk, rgb(240, 220, 236), sc * 0.6)), (WING, mix(rgb(84, 130, 214), wh, 0.35)), (FUR, mix(wh, rgb(214, 190, 60), ss(0.85, 1.0, b.g) * 0.8)), (LEATHER, gr), (GLOW, mix(rgb(255, 176, 240), rgb(255, 252, 250), b.g) * one(b)), (EYE, rgb(255, 190, 250) * one(b))))
    N.finish(FORM, [m.bits.build()], paint, glow=[EYE, GLOW], strength=0.8)


if __name__ == '__main__': FORMS[FORM]()
