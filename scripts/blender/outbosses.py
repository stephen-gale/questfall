# The lords of Outland's dungeons who share no other mob's body, on KayKit's Barbarian rig (outkit.py; heads and helpers from
# outhalls.py and outelves.py):
#
#   kelidan       the Blood Furnace's fel orc warlock: bald and tusked, a long brown and purple robe, broad pale shoulders,
#                 thick purple cuffs, a round-headed staff.
#   kargath       a fel orc warlord in silver plate, tall horned shoulders, a sword blade in place of each hand.
#   maladaar      a dead draenei exarch, all pale blue light: towering flamed shoulders, long feelers, a robe that fades out.
#   kalithresh    a naga warlord: gold plate, a banner-winged shoulder, a skull on his breast, a great red-hot trident.
#   murmur        sound given a body: pale rings and hoops held about a gale, a spiked crown over an open mouth, no legs.
#   warpsplinter  an ancient of dark twisted wood: huge club arms, violet leaves, faces carved at the knees, white crystal.
#   skyriss       an old one's prophet: six crab legs under a robe, a patterned green mantle, a dead man's arms folded.
#                 Skeram's coat is the crimson one.
#   kaelthas      the Sun King: red robes under gold thorns, a horned crown, white-gold hair, three orbs of green fire.
#   pathaleon     his calculator: long red hair, a goatee, violet-grey robes over red, spined shoulders.
#   ikiss         the arakkoa's king: a hunched bird in dark violet robes, a white crown, clawed skulls on his shoulders.
#
#   python scripts/blender/outbosses.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outhalls import *
from outhalls import curve_, blade_
import outelves as E
from kinds import stand
from herokit import Hero
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
lit = lambda c, b: c / np.maximum(b.occ, 0.05)      # (a leg lit as its robe is, for where a stride pushes through)
def bands(z, zs, w=0.02): return np.clip(sum(ss(w, w * 0.5, np.abs(z - q)) for q in zs), 0, 1)
def orchead(m, k=1.2, at=(0, -0.12, 0.1), tusk=0.2, eyes=(0.028, 0.013, 0.014)):
    def sculpt(hb):
        hb(0, 0.03, 0.06, 0.14, 0.95, 1.1, 0.95); hb(0, -0.1, -0.05, 0.12, 1.15, 1.0, 0.85); hb(0, -0.115, 0.05, 0.05, 2.0, 0.8, 0.6); hb(0, -0.19, -0.075, 0.07, 1.4, 0.8, 0.7); hb(0, -0.19, -0.01, 0.04, 1.35, 0.8, 0.8)
        for s in (1, -1): hb(0.065 * s, -0.165, 0.015, 0.032, 1.2, 0.8, 0.7, neg=True); hb(0.1 * s, -0.09, -0.03, 0.05)
    m.head(at, sculpt, k, voxel=0.011, ratio=0.16); m.eyes(0.062, 0.014, eyes, -0.35)
    m.ball(m.hp(0, -0.235, -0.062), (0.07, 0.03, 0.018), MOUTH, 'head', g=0)
    for s in (1, -1): m.tg(m.hp(0.075 * s, -0.235, -0.085), (0.4 * s, -0.3, 1), tusk, 0.03, BONE, bend=V((-0.4 * s, 0.1, 1)), bendk=0.7); m.tg(m.hp(0.045 * s, -0.25, -0.07), (0.1 * s, -0.1, 1), 0.07, 0.016, BONE, rings=4); m.tg(m.hp(0.13 * s, 0.0, 0.02), (1 * s, 0.4, 0.3), 0.2, 0.05, HEAD, flat=0.4, profile=lambda t: 0.8 + 0.8 * t - 1.6 * t ** 2)
def orcskin(b, m):
    S_ = (rgb(80, 16, 10), rgb(176, 58, 34), rgb(232, 122, 76)); sk = b.hide(*S_, 5.0) * b.occ; HC, k = m.HC, m.hs / 1.2
    return sk, mix(sk, rgb(50, 8, 10), np.exp(-(((b.ax - 0.074 * k) / (0.045 * k)) ** 2 + ((b.z - HC.z - 0.02 * k) / (0.026 * k)) ** 2)) * ss(0.1, 0.5, b.front) * 0.85)
def robefront(m, w, pid, z1=0.12, taper=-0.25):       # the robe's middle panel, belt to hem
    HP = m.HP; f = m.front(0, HP.z + 0.1) or HP; N.panel(m.bits, [f + V((0, -0.045, 0)), HP + V((0, -0.33, -0.3)), HP + V((0, -0.44, -0.62)), V((0, -0.52, z1))], w, 0.012, pid, 'hips', taper=taper)


@form
def kelidan():
    m = Hero(KK, OUT, 'Kelidan', 'knight', 'orc', dye=dict(skin=(rgb(84, 16, 14), rgb(224, 92, 70)), hair=(rgb(40, 8, 8), rgb(170, 70, 50))), pad=0.8); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    orchead(m, 1.25, at=(0, -0.13, 0.12), tusk=0.24); hp = m.hp
    [tg(hp(0, 0.03 + 0.04 * k, 0.17 - 0.02 * k), (0, 0.25 * k, 1), 0.24 - 0.04 * k, 0.04, HAIR, part=m.hair, rings=5) for k in range(3)]
    for s, x in SIDES:
        for i, (ox, oz, q) in enumerate(((0.05, 0.07, 1.0), (0.2, 0.0, 0.9))): m.shell(s, x, (ox, 0, oz), (0.27 * q, 0.31 * q, 0.13 * q), PLATE, 0.22 + 0.3 * i, 0.55, bone='chest')
        tg(bh(f'upperarm.{x}') + V((0.3 * s, 0, 0.12)), (1 * s, 0, -0.25), 0.24, 0.17, PLATE, 'chest', flat=0.4, rings=5); K.lathe(m.bits, bh(f'upperarm.{x}') + V((-0.04 * s, 0, 0.09)), V((1 * s, 0, -0.32)), [(0, 0.2), (0, 0.24), (0.2, 0.31), (0.42, 0.33), (0.42, 0.29)], PLATE, 'chest', sides=14, wob=lambda a, i: 1 if math.sin(a) > -9 else 0)
        m.cuff(f'upperarm.{x}', 0.6, 0.78, 0.02, 0.02, LEATHER); m.cuff(f'lowerarm.{x}', 0.0, 0.98, 0.05, 0.12, CLOTH, sides=15); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + o, 0.05, 0.028, WING, f'lowerarm.{x}', sides=15) for t, o in ((0.05, 0.04), (0.5, 0.075), (0.95, 0.105))]; c, d, r = m.on(f'lowerarm.{x}', 0.9); tg(c + V((0, 0.05, r + 0.05)), d * 0.8 + V((0, 0.2, 0.8)), 0.2, 0.09, WING, f'lowerarm.{x}', flat=0.3)
    m.skirt(HP.z + 0.2, 0.12, 0.3, 0.5, CLOTH, wave=0.05, folds=9, legs=0.75, ry=0.95); m.belt(0.16, 0.15, WING, th=0.05); m.belt(0.17, 0.05, LEATHER, th=0.07); f = m.front(0, HP.z + 0.17) or HP; m.ball(f + V((0, -0.08, 0)), (0.09, 0.03, 0.065), METAL, 'hips', g=0.9)
    m.toeclaws(0.08, 0.035, pid=CLAW)
    hl = m.staff(-0.35, 0.62, 0.028, LEATHER); d = hl(0, 1, 0) - hl(0, 0, 0); K.lathe(m.bits, hl(0, 0.78, -0.05), hl(0, 0, 1) - hl(0, 0, 0), [(0, 0.0), (0, 0.16), (0.03, 0.2), (0.07, 0.2), (0.1, 0.16), (0.1, 0.0)], METAL, 'hand.r', sides=16); m.ball(hl(0, 0.78, 0), (0.07, 0.07, 0.07), GLOW, 'hand.r', g=1)
    for a, pid in ((0.0, WING), (0.75, GLOW), (-0.75, GLOW), (2.3, WING), (-2.3, WING)): u = hl(math.sin(a), math.cos(a), 0) - hl(0, 0, 0); tg(hl(0.19 * math.sin(a), 0.78 + 0.19 * math.cos(a), 0), u, 0.24, 0.07, pid, 'hand.r', flat=0.4, rings=5, profile=lambda t: 0.5 + 1.6 * t - 2.1 * t ** 2)
    def paint(b):
        sk, hd = orcskin(b, m); br = b.hide(rgb(20, 13, 8), rgb(56, 42, 26), rgb(100, 80, 52), 4.0) * b.occ; pu = b.hide(rgb(36, 6, 34), rgb(98, 22, 86), rgb(160, 62, 136), 4.0) * b.occ; gr = b.hide(rgb(90, 90, 110), rgb(164, 166, 188), rgb(222, 226, 240), 4.0) * b.occ
        z = b.z - SP.z; edge = 0.06 + 0.32 * np.clip(z, 0, 1); fr = ss(0.1, 0.35, b.front); body = mix(pu, gr, ss(0.012, 0, b.ax - edge) * fr * (z > 0)); body = np.where(b.ax > 0.4, gr, body); body = np.where((b.z > HD.z - 0.03) & (b.ax < 0.2), sk, body); body = np.where(b.ax > abs(bh('hand.l').x) - 0.04, sk, body)
        cl = mix(br, pu, bands(b.z, (0.17, 0.3 + 0.0)) * 0.9); cl = np.where(b.z > HP.z - 0.06, pu, cl) ; pn = (b.y < 0) & (b.z < HP.z + 0.1); wd = 0.1 + 0.1 * np.clip(1 - b.z / HP.z, 0, 1); cl = np.where(pn & (b.ax < wd), mix(rgb(20, 11, 14) * one(b), pu, bands(np.mod(b.z, 0.26), (0.13,), 0.02) * 0.8), cl); cl = np.where(pn, mix(cl, mix(pu, rgb(214, 90, 180), 0.35), ss(0.03, 0.02, np.abs(b.ax - wd))), cl); arm = mix(br, pu, 0.8); cl = np.where(b.ax > 0.55, arm, cl); pl = b.metal(rgb(120, 116, 136), rgb(238, 236, 246)); pl = mix(pl, rgb(150, 66, 76) * b.occ, ss(0.35, 0.5, np.sin(b.noise(2.4, 2, 4) * 34)) * 0.8 * ss(0.2, 0.6, b.up)); pl = mix(pl, rgb(206, 196, 206), ss(0.8, 0.95, b.g))
        fin = mix(rgb(24, 14, 16) * b.occ, pu, np.clip(ss(0.085, 0.1, b.ax) + bands(np.mod(b.z, 0.24), (0.12,), 0.03) * 0.8, 0, 1))
        return b.layer(body, ((LEGS, np.where(b.z < bh('foot.l').z + 0.1, sk, lit(br, b))), (HEAD, hd), (HAIR, b.fur(rgb(40, 8, 8), rgb(120, 30, 20), rgb(170, 70, 50))), (PLATE, pl), (CLOTH, cl), (WING, pu), (LEATHER, b.hide(rgb(16, 12, 12), rgb(50, 38, 34), rgb(96, 78, 68)) * b.occ), (METAL, b.metal(rgb(74, 92, 90), rgb(206, 220, 206))), (FIN, fin), (CLAW, b.horn(rgb(20, 14, 12), rgb(52, 40, 34), rgb(110, 90, 76))), (BONE, b.horn(rgb(170, 120, 60), rgb(240, 214, 160), rgb(255, 250, 230))), (MOUTH, rgb(50, 8, 10) * one(b)), (GLOW, mix(rgb(60, 200, 60), rgb(210, 255, 150), b.g) * one(b)), (EYE, rgb(255, 60, 70) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.5)


@form
def kargath():
    m = Hero(KK, OUT, 'Kargath', 'knight', 'orc', dye=dict(skin=(rgb(84, 16, 14), rgb(224, 92, 70)), hair=(rgb(12, 12, 16), rgb(84, 84, 98))), pad=0.85); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    orchead(m, 1.12, at=(0, -0.13, 0.12), tusk=0.26); hp = m.hp; [tg(hp(0, 0.02 + 0.05 * k, 0.17 - 0.02 * k), (0, 0.3 * k + 0.1, 1), 0.22, 0.045, HAIR, part=m.hair, rings=5) for k in range(3)]
    for s, x in SIDES:
        # shoulders: two great plates, two horns like tusks rising from them past his head, a point hung low outside
        for i, (ox, oz, q) in enumerate(((0.02, 0.08, 1.0), (0.17, -0.0, 1.0), (0.28, -0.1, 0.86))): m.shell(s, x, (ox, 0, oz), (0.27 * q, 0.33 * q, 0.15 * q), PLATE, 0.3 + 0.32 * i, 0.55, bone='chest')
        u = bh(f'upperarm.{x}')
        for (dx, dy, dz), L, w in (((0.2, -0.1, 0.18), 0.98, 0.15), ((0.02, 0.14, 0.2), 0.8, 0.11)): P = [u + V((dx * s, dy, dz)), u + V(((dx + 0.22) * s, dy + 0.02, dz + 0.28 * L)), u + V(((dx + 0.2) * s, dy + 0.04, dz + 0.65 * L)), u + V(((dx + 0.02) * s, dy + 0.02, dz + L))]; pipe(m, [curve_(P, i / 9) for i in range(10)], lambda t, w=w: w * (0.8 + 0.6 * t - 1.36 * t ** 2.2), BONE, 'chest', flat=0.55)
        tg(u + V((0.32 * s, -0.05, 0.02)), (1 * s, 0, -0.5), 0.42, 0.22, PLATE, 'chest', flat=0.45, rings=5); K.lathe(m.bits, u + V((0.05 * s, 0, 0.06)), V((0.75 * s, 0, -0.75)), [(0, 0.2), (0, 0.24), (0.25, 0.3), (0.52, 0.31), (0.52, 0.27)], PLATE, 'chest', sides=14)
        # the blades: a riveted iron cuff, and a sword's length straight on from the wrist
        m.cuff(f'upperarm.{x}', 0.55, 1.0, 0.03, 0.03, LEATHER); m.cuff(f'lowerarm.{x}', 0.0, 0.6, 0.04, 0.05, LEATHER); m.cuff(f'lowerarm.{x}', 0.45, 0.85, 0.09, 0.11, METAL, sides=16); c, d, r = m.on(f'lowerarm.{x}', 0.65); [m.ball(c + V((0, math.cos(a), math.sin(a))) * (r + 0.105), 0.022, BONE, f'lowerarm.{x}', seg=6, rings=4) for a in np.linspace(0, math.tau, 11)[:-1]]
        h = bh(f'hand.{x}'); e = V((s, 0, 0)); prof = [(-0.12, 0.11, 0.09), (0.05, 0.13, 0.11), (0.4, 0.12, 0.1), (0.75, 0.1, 0.08), (1.05, 0.05, 0.05), (1.25, -0.04, 0.0)]; vs, gs, fs = [], [], []; n = len(prof)
        for t, a, q in prof: vs += [h + e * t + V((0, -a * 1.5, 0)), h + e * t + V((0, 0, 0.03)), h + e * t + V((0, q * 1.3, 0)), h + e * t + V((0, 0, -0.03))]; gs += [1.0, 0.4, 0.8, 0.4]
        for i in range(n - 1):
            for k in range(4): fs.append((i * 4 + k, i * 4 + (k + 1) % 4, i * 4 + 4 + (k + 1) % 4, i * 4 + 4 + k))
        fs += [(3, 2, 1, 0), tuple(range(4 * n - 4, 4 * n))]; m.bits.add(vs, fs, FIN, gs, f'hand.{x}'); [tg(h + e * (0.25 + 0.2 * k) + V((0, 0.06, 0)), (0.5 * s, 1, 0), 0.1, 0.05, FIN, f'hand.{x}', flat=0.3, rings=3) for k in range(4)]
        m.cuff(f'upperleg.{x}', 0.3, 0.9, 0.035, 0.03, LEATHER); m.cuff(f'lowerleg.{x}', 0.05, 0.9, 0.06, 0.05, LEATHER); c, d, r = m.on(f'lowerleg.{x}', 0.0); m.ball(c + V((0, -r - 0.04, 0.03)), (0.15, 0.09, 0.15), PLATE, f'lowerleg.{x}', g=0.7); ring(m.bits, *m.on(f'lowerleg.{x}', 0.9)[:2], m.on(f'lowerleg.{x}', 0.9)[2] + 0.05, 0.06, 0.03, PLATE, f'lowerleg.{x}'); f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.12, 0.08), (0.13, 0.25, 0.095), LEATHER, f'toes.{x}', g=0.5)
        for k in range(2): loc, q = m.at(s * (0.75 + 0.9 * k), HP.z + 0.05, m.wtree); loc and tg(loc, (q.x * 0.5, q.y * 0.5, -1), 0.34, 0.18, METAL, f'upperleg.{x}', flat=0.25, rings=5, profile=lambda t: 1 - t ** 4)
    f = m.front(0, CH.z + 0.03); m.ball(f + V((0, 0.05, 0.0)), (0.3, 0.12, 0.24), METAL, 'chest', g=0.7); m.ball(f + V((0, -0.04, 0.02)), (0.13, 0.08, 0.16), PLATE, 'chest', g=0.6, seg=8)
    m.belt(0.1, 0.13, METAL, th=0.05); f = m.front(0, HP.z + 0.1) or HP; m.ball(f + V((0, -0.07, 0)), (0.1, 0.04, 0.08), PLATE, 'hips', g=0.9); N.panel(m.bits, [f + V((0, -0.06, -0.05)), f + V((0, -0.1, -0.3)), f + V((0, -0.08, -0.6))], 0.12, 0.014, CLOTH, 'hips', taper=0.1)
    def paint(b):
        sk, hd = orcskin(b, m); st = b.metal(rgb(62, 72, 84), rgb(214, 214, 220)); dk = b.metal(rgb(8, 18, 26), rgb(58, 82, 92)); eng = ss(0.3, 0.55, np.sin(b.noise(2.6, 2, 4) * 36)); pl = mix(dk, st, 0.12 + 0.88 * eng); pl = mix(pl, rgb(240, 238, 232), ss(0.85, 1.0, b.g) * 0.6)
        body = np.where((b.z > HD.z + 0.0) & (b.ax < 0.2), sk, np.where(b.z > SP.z + 0.05, mix(st, dk, 0.3 * (1 - eng)), st)); iv = b.horn(rgb(96, 92, 98), rgb(196, 188, 190), rgb(246, 236, 236)); iv = mix(iv, rgb(52, 66, 76), ss(0.35, 0.55, np.sin(b.noise(3.0, 2, 7) * 34)) * 0.7 * ss(0.95, 0.6, b.g))
        return b.layer(body, ((LEGS, mix(dk, rgb(16, 20, 24), 0.4)), (HEAD, mix(hd, rgb(84, 16, 18), 0.5)), (PLATE, pl), (METAL, mix(st, dk, 0.25)), (LEATHER, b.hide(rgb(10, 18, 22), rgb(34, 50, 58), rgb(80, 102, 110)) * b.occ), (FIN, b.metal(rgb(70, 82, 100), rgb(226, 234, 244))), (CLOTH, mix(rgb(18, 16, 20), rgb(110, 116, 122), ss(0.5, 0.8, np.abs(np.sin(b.z * 34) * np.cos(b.x * 40)))) * b.occ), (HAIR, b.fur(rgb(20, 14, 14), rgb(60, 50, 50), rgb(130, 120, 116))), (BONE, iv), (MOUTH, rgb(60, 8, 10) * one(b)), (EYE, rgb(255, 50, 40) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.5)


@form
def maladaar():
    m = stand('draenei', 'Maladaar'); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.12, at=(0, -0.06, 0.17), brow=0.7, jaw=1.1, eye=(0.026, 0.01, 0.014)); hp = m.hp
    m.ball(hp(0, -0.05, 0.12), (0.15, 0.13, 0.13), BONE, 'head', rot((1, 0, 0), 0.25), 0.5); [tg(hp(0.05 * k, -0.12 + 0.02 * abs(k), 0.2), (0.25 * k, 0.1, 1), 0.2 - 0.04 * abs(k), 0.05, BONE, rings=5) for k in (-2, -1, 0, 1, 2)]
    for s, x in SIDES:
        tg(hp(0.13 * s, 0.0, 0.02), (1 * s, 0.35, 0.6), 0.26, 0.045, HEAD, flat=0.4); [tg(hp(dx * s, dy, -0.12), (0.12 * s, -0.25, -1), L, 0.032, HEAD, bend=V((0.05 * s, 0.4, -1)), bendk=0.5, rings=8, profile=lambda t: 1 - 0.6 * t) for dx, dy, L in ((0.045, -0.14, 0.72), (0.1, -0.08, 0.62))]
        tg(hp(0.12 * s, 0.06, -0.02), (0.3 * s, -0.25, -1), 0.52, 0.05, HAIR, part=m.hair, rings=7, bend=V((0, 0, -1)), bendk=0.8, profile=lambda t: 1 - 0.3 * t); ring(m.bits, hp(0.17 * s, -0.0, -0.28), V((0, 0, 1)), 0.05, 0.05, 0.03, METAL, 'head', sides=9)
        # the shoulders: stacked plates, a round boss, horns of flame that curl in on themselves
        u = bh(f'upperarm.{x}')
        for i, (ox, oz, q) in enumerate(((0.08, 0.1, 1.0), (0.22, 0.0, 0.95), (0.3, -0.12, 0.85))): m.shell(s, x, (ox, 0, oz), (0.25 * q, 0.3 * q, 0.14 * q), PLATE, 0.25 + 0.35 * i, 0.55, bone='chest')
        m.ball(u + V((0.2 * s, -0.3, 0.06)), (0.12, 0.05, 0.12), METAL, 'chest', g=0.9); m.ball(u + V((0.2 * s, -0.34, 0.06)), (0.06, 0.03, 0.06), CLOTH, 'chest', g=0.4)
        for (dx, dy, dz), L, lean, w in (((0.3, 0.0, 0.16), 0.95, 0.42, 0.11), ((0.1, 0.05, 0.24), 0.55, 0.1, 0.08)):
            P = [u + V((dx * s, dy, dz)), u + V(((dx + lean * 0.8) * s, dy, dz + 0.3 * L)), u + V(((dx + lean * 0.75) * s, dy, dz + 0.62 * L)), u + V(((dx + lean * 0.25) * s, dy, dz + 0.8 * L)), u + V(((dx + lean * 0.45) * s, dy, dz + L))]; pipe(m, [curve_(P, i / 12) for i in range(13)], lambda t, w=w: w * (0.85 + 0.7 * t - 1.52 * t ** 1.8), FIN, 'chest', flat=0.3); q_ = curve_(P, 0.5); tg(q_, (1 * s, 0, 0.9), 0.24 * L + 0.08, w * 0.6, FIN, 'chest', flat=0.35, rings=5, bend=V((-0.6 * s, 0, 1)), bendk=1.0)
        m.cuff(f'upperarm.{x}', 0.6, 1.0, 0.03, 0.03, CLOTH); m.cuff(f'lowerarm.{x}', 0.1, 0.98, 0.04, 0.07, PLATE); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + o, 0.05, 0.025, METAL, f'lowerarm.{x}') for t, o in ((0.14, 0.035), (0.92, 0.06))]
    m.skirt(HP.z + 0.24, 0.02, 0.26, 0.34, CLOTH, wave=0.03, folds=7, legs=0.7, ry=0.92); m.belt(0.2, 0.17, METAL, th=0.04); f = m.front(0, HP.z + 0.2) or HP; m.ball(f + V((0, -0.05, 0)), (0.09, 0.04, 0.055), GLOW, 'hips', g=1); hooves(m, 0.9)
    def paint(b):
        L = lambda lo, mid, hi, s=4.0: b.hide(rgb(*lo), rgb(*mid), rgb(*hi), s) * (0.45 + 0.55 * b.occ); sk = L((90, 124, 196), (160, 194, 244), (226, 242, 255)); dk = L((18, 24, 82), (46, 60, 144), (104, 128, 210)); lt = b.metal(rgb(120, 146, 206), rgb(240, 250, 255)); tra = ss(0.35, 0.6, np.sin(b.noise(2.2, 2, 5) * 32))
        body = mix(dk, sk, np.clip(ss(0.03, 0.015, np.abs(b.ax - 0.1 - 0.3 * np.abs(b.z - SP.z - 0.2))) + ss(0.45, 0.5, b.ax), 0, 1)); body = np.where(b.z > HD.z - 0.02, sk, body); cl = mix(dk, lt, tra * 0.55 * ss(0.12, 0.45, np.abs(np.sin(b.z * 7))) + bands(b.z, (0.95, 0.7, 0.16)) * 0.8)
        fade = ss(0.75, 0.05, b.z); out = b.layer(body, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(74, 98, 176), rgb(96, 110, 190))), (BONE, sk), (HAIR, dk), (PLATE, mix(dk, lt, 0.35 + 0.5 * tra)), (FIN, mix(dk, lt, ss(0.5, 0.2, b.up) * 0.35 + ss(0.75, 1.0, b.g) * 0.8)), (METAL, lt), (CLOTH, cl), (CLAW, sk), (GLOW, rgb(226, 246, 255) * one(b)), (EYE, rgb(255, 255, 255) * one(b))))
        return mix(out, rgb(120, 170, 255), fade * 0.45)
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.6)


@form
def kalithresh(): nagaman('Kalithresh', True)
@form
def naga(): nagaman('Naga', False)
def nagaman(name, lord):      # the ordinary one: bare scales, a webbed crest, a trident; the warlord: all his plate over the same body
    TL = [(0, 0.0, 1.05), (0, 0.02, 0.62), (0, -0.05, 0.24), (0, 0.42, 0.17), (0, 1.0, 0.15), (0, 1.5, 0.13), (0.1, 1.95, 0.1)]
    def bones(eb):
        h = eb['hips'].head.copy(); par = eb['hips']
        for i in range(6):
            a = eb.new(f'tail_{i}'); a.head = V((h.x + TL[i][0], h.y + TL[i][1], TL[i][2] / 1.05 * h.z)); a.tail = V((h.x + TL[i + 1][0], h.y + TL[i + 1][1], TL[i + 1][2] / 1.05 * h.z)); a.parent = par; par = a
    m = stand('naga', name, bones=bones); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.02, 0.04, 0.15, 0.95, 1.1, 0.9); hb(0, -0.13, -0.0, 0.11, 1.05, 1.2, 0.75); hb(0, -0.25, -0.02, 0.085, 1.15, 1.1, 0.65); hb(0, -0.2, -0.1, 0.08, 1.15, 1.3, 0.45)
        for s in (1, -1): hb(0.07 * s, -0.09, 0.075, 0.045, 1.2, 1.3, 0.8)
    m.head((0, -0.14, 0.14), sculpt, 1.3); hp = m.hp; m.eyes(0.085, 0.05, (0.024, 0.014, 0.02), -0.3)
    for k in range(5):
        for s in (1, -1): tg(hp(0.02 + 0.075 * s * 1, -0.3 + 0.05 * k, -0.04), (0.1 * s, -0.1, -1), 0.075, 0.018, BONE, rings=3); tg(hp(0.065 * s, -0.27 + 0.05 * k, -0.09), (0.1 * s, -0.1, 1), 0.06, 0.016, BONE, rings=3)
    # the frill: long spines with webs lit orange, a wheel of them behind the skull; feelers hung from the jaw with rings
    for k in range(13):
        a = -1.75 + 3.5 * k / 12; d = V((math.sin(a), 0.4, math.cos(a))); tg(hp(0.1 * math.sin(a), 0.08, 0.04 + 0.1 * math.cos(a)), d, 0.5 + 0.16 * math.cos(a), 0.03, FIN, rings=5, sides=5); tg(hp(0.09 * math.sin(a), 0.07, 0.04 + 0.09 * math.cos(a)), d, (0.32 if lord else 0.42) + 0.08 * math.cos(a), 0.11 if lord else 0.15, WING, flat=0.2, rings=5, profile=lambda t: 0.8 + 0.5 * t - 1.25 * t ** 3)
    for s, x in SIDES:
        for dx, dy, L in ((0.1, -0.24, 0.95), (0.13, -0.14, 0.8), (0.14, -0.04, 0.6)): p = hp(dx * s, dy, -0.12); d = V((0.28 * s, -0.12, -1)).normalized(); tg(p, d, L, 0.038, HEAD, bend=V((0.1 * s, 0.1, -1)), bendk=0.4, rings=8, profile=lambda t: 1 - 0.7 * t); ring(m.bits, p + d * L * 0.4, d, 0.028, 0.045, 0.014, BONE, 'head', sides=9)
        u = bh(f'upperarm.{x}')
        if not lord:      # bracers of hide and gold, a fin off each forearm
            m.cuff(f'lowerarm.{x}', 0.3, 0.98, 0.025, 0.04, LEATHER); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.03, 0.045, 0.022, METAL, f'lowerarm.{x}') for t in (0.32, 0.95)]; c, d, r = m.on(f'lowerarm.{x}', 0.4); [tg(c - d * (0.11 * k - 0.05) + V((0, 0.02, r)), (-0.6 * s, 0.5, 0.9 - 0.2 * k), 0.34 - 0.05 * k, 0.12, WING, f'lowerarm.{x}', flat=0.2, rings=5) for k in range(3)]; continue
        for i, (ox, oz, q) in enumerate(((0.05, 0.08, 1.0), (0.19, 0.0, 1.0), (0.3, -0.12, 0.85))): m.shell(s, x, (ox, 0, oz), (0.25 * q, 0.32 * q, 0.13 * q), PLATE, 0.25 + 0.32 * i, 0.55, bone='chest'); tg(u + V(((0.22 + 0.1 * i) * s, 0, 0.12 - 0.12 * i)), (1 * s, 0, 0.35 - 0.3 * i), 0.3, 0.15, PLATE, 'chest', flat=0.35, rings=5)
        for k in range(2 if s < 0 else 3): c = u + V((s * (0.02 + 0.17 * k), 0.1, 0.24 - 0.02 * k)); vs = [c + V((s * a, q, h)) for q in (-0.045, 0.045) for a, h in ((-0.08, 0), (0.08, 0), (0.2 + 0.05 * k, 0.62 if s > 0 else 0.4), (0.02 + 0.05 * k, 0.7 if s > 0 else 0.46))]; m.bits.add(vs, [(3, 2, 1, 0)[::s], (4, 5, 6, 7)[::s]] + [(j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j)[::s] for j in range(4)], METAL, [0.3, 0.3, 0.9, 0.9] * 2, 'chest'); vs = [c + V((s * a, q, h)) for q in (-0.055, 0.055) for a, h in (((0.2 + 0.05 * k) - 0.2, 0.6 if s > 0 else 0.38), (0.22 + 0.05 * k, 0.53 if s > 0 else 0.32), (0.23 + 0.05 * k, 0.63 if s > 0 else 0.41), (0.01 + 0.05 * k, 0.71 if s > 0 else 0.47))]; m.bits.add(vs, [(3, 2, 1, 0)[::s], (4, 5, 6, 7)[::s]] + [(j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j)[::s] for j in range(4)], PLATE, [0.5] * 8, 'chest')      # the squared banners of gold plate standing off them
        m.cuff(f'upperarm.{x}', 0.45, 1.0, 0.03, 0.05, CLOTH); m.cuff(f'lowerarm.{x}', 0.05, 0.98, 0.06, 0.08, METAL); c, d, r = m.on(f'lowerarm.{x}', 0.5); [tg(c + d * (0.14 * k) + V((0, 0.03, r + 0.04)), (-0.5 * s, 0.4, 1), 0.2, 0.07, PLATE, f'lowerarm.{x}', flat=0.5) for k in (-1, 0, 1)]
    if lord: f = m.front(0, CH.z + 0.05); m.ball(f + V((0, 0.03, 0)), (0.3, 0.1, 0.24), METAL, 'chest', g=0.6); m.ball(f + V((0, -0.06, 0.02)), (0.17, 0.12, 0.18), BONE, 'chest', g=0.6); [m.ball(f + V((0.06 * s, -0.17, 0.05)), (0.042, 0.025, 0.045), MOUTH, 'chest', g=0) for s in (1, -1)]; [tg(f + V((0.1 * s, -0.04, 0.1)), (0.6 * s, -0.1, 1), 0.22, 0.05, BONE, 'chest') for s in (1, -1)]
    [m.belt(0.16 + 0.12 * k, 0.1, METAL if k % 2 else PLATE, th=0.045 + 0.012 * k) for k in range(3)] if lord else (m.belt(0.2, 0.1, LEATHER, th=0.035), m.ball((m.front(0, HP.z + 0.2) or HP) + V((0, -0.05, 0)), (0.07, 0.03, 0.06), METAL, 'hips', g=0.9))
    # the coil: one long tube down from the hips, round under him and away
    k_ = HP.z / 1.05; P0 = [HP + V((0, 0.02, 0.12))] + [V((HP.x + q[0], HP.y + q[1], q[2] * k_)) for q in TL[1:]]; n = 24; P = [curve_(P0, i / (n - 1)) for i in range(n)]; P = [V((p.x, p.y, max(p.z, 0.27 * (1 - i / (n - 1)) ** 0.7 + 0.01))) if i > 7 else p for i, p in enumerate(P)]
    pipe(m, P, lambda t: float(np.interp(t, [0, 0.12, 0.3, 0.45, 0.6, 0.8, 1], [0.27, 0.3, 0.31, 0.27, 0.2, 0.11, 0.015])), LEGS, ['hips'] + [f'tail_{i}' for i in range(6)], sides=14)
    for i in range(9, 22, 2): tg(P[i] + V((0, 0, 0.12 * (1 - i / 24))), (0, 0.5, 1), 0.42 - 0.012 * i, 0.09, WING, f'tail_{min(5, i * 7 // 24 - 1)}', flat=0.2, rings=5); tg(P[i] + V((0, 0, 0.12 * (1 - i / 24))), (0, 0.4, 1), 0.52 - 0.014 * i, 0.028, FIN, f'tail_{min(5, i * 7 // 24 - 1)}', rings=4)
    for c, a, k in (('Idle', 5, 1), ('Running_A', 13, 1), ('1H_Melee_Attack_Chop', 6, 1), ('Hit_A', 8, 0.5), ('Death_A', 5, 0.5)): O.key(c, lambda t, a=a, k=k: {f'tail_{i}': ((0, 0, 1), a * (0.4 + 0.25 * i) * O.S(t, k, -0.13 * i)) for i in range(1, 6)})
    hl = m.staff(-0.75, 0.55, 0.035, LEATHER); d = hl(0, 1, 0) - hl(0, 0, 0); [ring(m.bits, hl(0, 0.2 + 0.09 * k, 0), d, 0.05, 0.055, 0.03, METAL, 'hand.r', sides=9) for k in range(4)]
    m.blade(hl, [(-0.05, 0.05, 0.55), (-0.045, 0.045, 0.85), (-0.12, 0.12, 0.92), (-0.06, 0.06, 1.12), (0.0, 0.0, 1.32)], GLOW, th=0.035)
    for s in (1, -1): P = [(0.0, 0.62), (0.2 * s, 0.6), (0.3 * s, 0.72), (0.28 * s, 0.9)]; pipe(m, [hl(*curve_([(a, y, 0) for a, y in P], i / 7)) for i in range(8)], lambda t: 0.045 - 0.012 * t, GLOW, 'hand.r', sides=6); m.blade(hl, [(0.17 * s if s > 0 else -0.4, 0.4 if s > 0 else -0.17, 0.88), (0.24 if s > 0 else -0.33, 0.33 if s > 0 else -0.24, 1.0), (0.285 * s, 0.285 * s, 1.14)], GLOW, th=0.03)
    def paint(b):
        te = b.hide(rgb(4, 40, 46), rgb(16, 112, 108), rgb(84, 204, 180), 4.0) * b.occ; bel = mix(rgb(140, 96, 50), rgb(238, 208, 144), ss(0.0, 0.6, np.mod(b.z * 9 + 1.2 * b.ax * 3, 1.0))) * b.occ; bel = mix(bel, rgb(120, 78, 40), ss(0.85, 1, np.mod(b.z * 9 + 3.6 * b.ax, 1.0)) * 0.6); gold = b.metal(rgb(140, 88, 30), rgb(255, 222, 120)); sil = b.metal(rgb(94, 90, 104), rgb(226, 222, 226))
        body = np.where(b.ax > 0.42, te, mix(sil, gold, bands(np.mod(b.z, 0.14), (0.07,), 0.03))); body = np.where((b.z > HD.z), te, body); body = body if lord else mix(te, bel, ss(0.45, 0.7, b.front) * (b.ax < 0.24) * (b.z < HD.z - 0.08)); tail = mix(te, bel, ss(0.35, 0.6, b.front) * (b.z > 0.05)); sc = b.scales(20.0, 20.0) if hasattr(b, 'scales') else 0; orange = mix(rgb(190, 60, 16), rgb(255, 196, 70), ss(0.1, 0.9, b.g)); pl = mix(gold, sil, ss(0.85, 0.6, b.g) * 0.9 * (b.z > CH.z + 0.05))
        return b.layer(body, ((LEGS, tail), (HEAD, mix(te, rgb(10, 60, 66), bands(np.mod(b.z, 0.07), (0.035,), 0.02) * 0.35)), (PLATE, pl), (METAL, mix(sil, gold, ss(0.02, 0.0, np.abs(np.mod(b.ax * 1.0 - 0.28 * (b.z - CH.z), 0.17) - 0.085) - 0.045) * 0 + (np.abs(np.mod(b.ax - 0.28 * (b.z - CH.z), 0.17) - 0.085) > 0.045) * (b.z > CH.z + 0.45))), (CLOTH, b.hide(rgb(60, 6, 10), rgb(140, 24, 26), rgb(200, 70, 56)) * b.occ), (WING, orange), (FIN, b.horn(rgb(10, 60, 66), rgb(30, 130, 126), rgb(170, 240, 220))), (BONE, b.horn(rgb(150, 120, 80), rgb(236, 220, 180), rgb(255, 252, 236))), (LEATHER, b.hide(rgb(30, 14, 10), rgb(96, 48, 34), rgb(150, 90, 66)) * b.occ), (MOUTH, rgb(20, 8, 10) * one(b)), (GLOW, mix(rgb(196, 50, 20), rgb(255, 170, 90), b.g) * one(b)), (EYE, rgb(255, 200, 60) * one(b))))
    parts = [m.body, m.headm] + m.extra + [m.bits.build()]; N.finish(FORM, parts, paint, glow=[EYE, GLOW], strength=0.5)


@form
def murmur():
    m = Man(KK, OUT, 'Murmur', leg=2.6, sh=0.62, arm=1.6, w=0.9, ak=0.5, lk=0.5, hk=0.8, fk=0.5, bend={'chest': 4, 'head': -4}, wide=1.3, spine=1.35); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def hoop(c, d, r, h, th, pid, bone, sides=10, spike=0, up=0.0):
        K.lathe(m.bits, V(c) - V(d).normalized() * h / 2, V(d), [(0, r - th), (0, r), (h * 0.5, r + th * 0.5), (h, r), (h, r - th), (0, r - th)], pid, bone, sides=sides)
    z = CH.z + 0.1
    # the barrel of him: hoops one above another, wide at the shoulders, and the gale inside
    for dz, r, h, pid in ((0.28, 0.52, 0.14, METAL), (0.03, 0.48, 0.24, PLATE), (-0.24, 0.4, 0.2, PLATE)): hoop((0, 0, z + dz), (0, 0, 1), r, h, 0.09, pid, 'chest' if dz > -0.2 else 'spine')
    m.ball((0, 0, z + 0.02), (0.36, 0.33, 0.36), GLOW, 'chest', g=0.7, seg=16, rings=10)
    P = [V((0, 0, z - 0.3)), V((0.03, 0, SP.z)), V((-0.03, 0.02, HP.z)), V((0, 0, HP.z - 0.35))]; pipe(m, [curve_(P, i / 10) for i in range(11)], lambda t: 0.27 - 0.06 * math.sin(math.pi * t), WING, ['spine', 'spine', 'hips', 'hips'], sides=14)
    for k in range(16): a = math.tau * k / 16 * 2.2; q = V((math.sin(a), -math.cos(a), 0)); tg(V((0, 0, HP.z + 0.5 - 0.055 * k)) + q * 0.22, V((math.cos(a), math.sin(a), 0.35 * (-1) ** k)), 0.42, 0.07, FIN, 'spine' if k < 7 else 'hips', flat=0.3, bend=-q, bendk=1.5, rings=6)
    # below the waist a boiling mass of white, broken into crests
    K.lathe(m.bits, V((0, 0, 0.02)), V((0, 0, 1)), [(0, 0), (0, 0.82), (0.1, 0.9), (0.32, 0.72), (0.55, 0.62), (HP.z * 0.8, 0.54), (HP.z * 0.92, 0.42), (HP.z * 0.94, 0.2)], CLOTH, 'hips', sides=22, wob=lambda a, i: 1 + 0.12 * math.sin(a * 5 + i * 1.3) + 0.06 * math.sin(a * 11 + i))
    for k in range(22): a = math.tau * k / 22 + 0.2 * (k % 2); q = V((math.sin(a), -math.cos(a), 0)); tg(q * (0.72 - 0.16 * (k % 3) / 2) + V((0, 0, 0.12 + 0.4 * (k % 3))), q * 0.8 + V((-q.y * 0.6, q.x * 0.6, 0.5)), 0.27, 0.2, CLOTH, 'hips', flat=0.4, bend=V((0, 0, 1)), bendk=0.8, rings=5)
    # the crown: a spiked helm over an open black mouth
    hz = HD.z + 0.2; c = V((0, HD.y - 0.06, hz)); K.lathe(m.bits, c - V((0, 0, 0.16)), V((0, 0, 1)), [(0, 0.1), (0, 0.22), (0.12, 0.25), (0.26, 0.22), (0.36, 0.14), (0.4, 0.0)], PLATE, 'head', sides=12); m.ball(c + V((0, -0.19, -0.03)), (0.13, 0.1, 0.13), MOUTH, 'head', g=0); [m.ball(c + V((0.07 * s, -0.24, 0.09)), (0.035, 0.03, 0.02), EYE, 'head', g=1) for s in (1, -1)]
    tg(c + V((0, 0, 0.2)), (0, 0, 1), 0.55, 0.12, PLATE, sides=5); [tg(c + V((0.2 * math.sin(a), -0.2 * math.cos(a), 0.05)), (math.sin(a), -math.cos(a), 0.5), 0.26, 0.08, PLATE, flat=0.5) for a in np.linspace(0.5, math.tau - 0.5, 9)]
    for k in range(7): u = (k - 3) / 3; tg(c + V((0.1 * u, -0.27 + 0.04 * u * u, 0.05)), (0, 0, -1), 0.09, 0.022, PLATE, rings=3); tg(c + V((0.1 * u, -0.26 + 0.04 * u * u, -0.13)), (0, 0, 1), 0.08, 0.022, PLATE, rings=3)
    for s, x in SIDES:
        ua, ue, la, le, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}'); d = V((s, 0, 0))
        m.ball(ua + V((0.02 * s, 0, 0.06)), (0.2, 0.2, 0.18), GLOW, f'upperarm.{x}', g=0.8); [tg(ua + V((0.03 * s + 0.1 * s * k, 0.08 * k, 0.14)), (0.35 * s + 0.4 * s * k, 0.25 * k, 1), 0.5 - 0.12 * abs(k), 0.12, PLATE, f'upperarm.{x}', sides=5, flat=0.6) for k in (-1, 0, 1)]
        m.ball(ua.lerp(ue, 0.6), (0.22, 0.09, 0.09), WING, f'upperarm.{x}'); hoop(ua.lerp(ue, 0.45), d, 0.2, 0.09, 0.05, METAL, f'upperarm.{x}'); hoop(ua.lerp(ue, 0.85), d, 0.18, 0.08, 0.05, PLATE, f'upperarm.{x}')
        m.ball(la.lerp(he, 0.45), (0.36, 0.08, 0.08), WING, f'lowerarm.{x}')
        for t, r, pid in ((0.1, 0.21, PLATE), (0.42, 0.26, METAL), (0.75, 0.32, PLATE), (1.05, 0.36, METAL)): hoop(la.lerp(le, t), d, r, 0.11, 0.075, pid, f'lowerarm.{x}')
        m.ball(ha.lerp(he, 0.6), (0.13, 0.13, 0.1), WING, f'hand.{x}'); [tg(he + V((0, 0.07 * k, 0)), (s, 0.35 * k, -0.3), 0.26, 0.05, PLATE, f'hand.{x}', bend=V((0, 0, -1)), bendk=1.0) for k in (-1, 0, 1)]; tg(ha + V((0.05 * s, -0.08, 0)), (0.5 * s, -1, 0), 0.18, 0.05, PLATE, f'hand.{x}')
    def paint(b):
        n = b.noise(3.0, 3, 5); bone = mix(rgb(96, 138, 140), rgb(236, 246, 238), 0.3 + 0.5 * n + 0.3 * ss(-0.2, 0.8, b.up)) * (0.45 + 0.55 * b.occ); aq = mix(rgb(14, 120, 140), rgb(96, 226, 236), 0.3 + 0.5 * n + 0.3 * ss(-0.2, 0.8, b.up)) * (0.5 + 0.5 * b.occ); w = b.strands(6.0, 5, (1, 1, 1), 18)
        gale = mix(mix(rgb(60, 116, 112), rgb(214, 246, 236), w), rgb(40, 86, 90), ss(0.6, 0.8, b.noise(5.0, 2, 3)) * 0.6); foam = mix(rgb(120, 224, 214), rgb(250, 255, 252), ss(0.15, 0.75, 0.6 * n + 0.5 * b.occ + 0.2 * b.up))
        return b.layer(gale, ((PLATE, bone), (METAL, aq), (WING, gale), (FIN, mix(gale, rgb(230, 252, 246), 0.4)), (CLOTH, foam), (GLOW, mix(rgb(150, 250, 236), rgb(255, 255, 255), n) * one(b)), (MOUTH, rgb(6, 14, 18) * one(b)), (EYE, rgb(210, 255, 250) * one(b))))
    N.finish(FORM, [m.bits.build()], paint, glow=[EYE, GLOW], strength=0.5)


@form
def warpsplinter():
    m = Man(KK, OUT, 'Warpsplinter', leg=2.9, sh=0.56, arm=1.9, w=1.3, ak=1.05, lk=1.15, hk=1.6, fk=1.0, bend={'spine': 4, 'chest': 10, 'head': -12}, wide=2.1, hump=1.3, belly=0.6, toes=0, waist=1.05); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.02, 0.04, 0.17, 1.2, 1.0, 0.85); hb(0, -0.13, -0.05, 0.12, 1.2, 1.0, 0.8); hb(0, -0.2, -0.06, 0.075, 1.5, 0.9, 0.8); hb(0, -0.14, 0.07, 0.06, 2.1, 0.9, 0.6); hb(0, -0.22, -0.02, 0.05, 1.3, 0.9, 0.9)
        for s in (1, -1): hb(0.075 * s, -0.19, 0.025, 0.035, 1.3, 0.9, 0.7, neg=True); hb(0.16 * s, -0.04, 0.16, 0.06, 1.1, 0.7, 1.2)
    m.head((0, -0.22, 0.12), sculpt, 1.5); hp = m.hp; m.eyes(0.075, 0.022, (0.034, 0.014, 0.018), -0.3)
    def lump(c, n_, bone, L=0.34, w=0.13):  # a bunch of leaves
        for k in range(n_): a = math.tau * k / n_ + 0.4 * (k % 2); tg(V(c) + V((0.12 * math.sin(a), -0.02, 0.12 * math.cos(a))), (0.75 * math.sin(a), -0.75, 0.55 * math.cos(a) - 0.4), L, w, HAIR, bone, part=m.hair, flat=0.25, rings=4, bend=V((0, 0, -1)), bendk=0.6, profile=lambda t: 0.6 + 1.2 * t - 1.75 * t ** 2.4)
    for row in range(8):       # the beard of leaves from chin to groin
        z = CH.z + 0.12 - 0.15 * row; n_ = 6 - (row > 5)
        for k in range(n_): u = (k - (n_ - 1) / 2) / ((n_ - 1) / 2) + 0.12 * (row % 2); f = m.front(0.34 * u * (1 - 0.06 * row), z); f and tg(f + V((0, -0.0, 0)), (0.35 * u, -0.6, -1), 0.34, 0.13, HAIR, 'chest' if row < 4 else 'spine' if row < 6 else 'hips', part=m.hair, flat=0.25, rings=4, bend=V((0, 0.2, -1)), bendk=0.6, profile=lambda t: 0.6 + 1.2 * t - 1.75 * t ** 2.4)
    for k in range(15): a = -1.7 + 3.4 * k / 14; tg(hp(0.17 * math.sin(a), 0.02 + 0.02 * math.cos(a), 0.1 + 0.06 * math.cos(a)), (1.0 * math.sin(a), 0.1, 0.8 * math.cos(a) + 0.2), 0.34, 0.12, HAIR, 'head', part=m.hair, flat=0.25, rings=4, profile=lambda t: 0.6 + 1.2 * t - 1.75 * t ** 2.4)
    [tg(hp(0.05 * k, -0.23, -0.06), (0.35 * k, -0.5, -0.8), 0.2, 0.05, HEAD, flat=0.6, bend=V((0.5 * k, 0, 0.3)), bendk=0.8) for k in (-2, -1, 1, 2)]
    def crystal(c, d, L, w, bone): tg(V(c), V(d), L, w, GLOW, bone, sides=5, rings=5, profile=lambda t: 0.7 + 0.9 * t if t < 0.35 else 1.02 - 1.0 * ((t - 0.35) / 0.65) ** 2.2)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); P = m.mid
        crystal(P + V((0.2 * s, 0.22, 0.3)), (0.12 * s, 0.15, 1), 0.72, 0.13, 'chest'); crystal(u + V((-0.08 * s, -0.3, 0.1)), (0.9 * s, -0.45, 0.25), 0.5, 0.12, 'chest')
        for (dx, dy, dz), dd, L in (((0.1, 0, 0.22), (0.9, 0.1, 0.75), 0.62), ((0.2, 0.1, 0.12), (1, 0.4, 0.2), 0.5), ((0.05, -0.12, 0.22), (0.6, -0.3, 0.9), 0.42), ((0.0, 0.2, 0.2), (0.3, 0.7, 0.9), 0.5)): tg(u + V((dx * s, dy, dz)), (dd[0] * s, dd[1], dd[2]), L, 0.1, FIN, f'upperarm.{x}', sides=6, rings=6, bend=V((0.3 * s, 0, 0.6)), bendk=0.6)
        # forearms like knotted clubs, wrapped in root
        la, le = bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'); K.lathe(m.bits, la - V((0.08 * s, 0, 0)), V((s, 0, 0)), [(0, 0.0), (0, 0.14), (0.16, 0.25), (0.42, 0.31), (0.66, 0.29), (0.8, 0.2), (0.82, 0)], WING, f'lowerarm.{x}', sides=8)
        for k in range(6): a = math.tau * k / 6; q = V((0, math.cos(a), math.sin(a))); P_ = [la.lerp(le, t) + V((0, math.cos(a + 1.3 * t), math.sin(a + 1.3 * t))) * r for t, r in ((-0.15, 0.14), (0.15, 0.24), (0.55, 0.3), (0.95, 0.3), (1.25, 0.2))]; pipe(m, [curve_(P_, i / 9) for i in range(10)], lambda t: 0.055 * (0.5 + 2 * t * (1 - t)), FIN, f'lowerarm.{x}', sides=6)
        h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); [tg(e + V((0, 0.14 * k, 0)), (1 * s, 0.3 * k, -0.15), 0.42, 0.1, FIN, f'hand.{x}', bend=V((0, 0, -1)), bendk=1.1) for k in (-1, 0, 1)]; tg(h + V((0.05 * s, -0.2, 0)), (0.6 * s, -1, -0.2), 0.34, 0.09, FIN, f'hand.{x}', bend=V((s, 0, -0.5)), bendk=0.8)
        # legs: a face at each knee, leaves at the ankle, roots for toes
        c, d, r = m.on(f'lowerleg.{x}', 0.02); f = c + V((0, -r - 0.02, 0.02)); m.ball(c + V((0, -0.05, 0.02)), (0.36, 0.3, 0.27), WING, f'lowerleg.{x}', g=0.5, seg=18, rings=12); [m.ball(f + V((0.11 * q, -0.1, 0.07)), (0.055, 0.03, 0.025), EYE, f'lowerleg.{x}', rot((0, 1, 0), -0.4 * q), 1) for q in (1, -1)]; [tg(f + V((0.03 * q, -0.1, 0.13)), (1 * q, 0.15, 0.4), 0.26, 0.05, FIN, f'lowerleg.{x}', rings=5) for q in (1, -1)]; [tg(f + V((0.02 * q, -0.12, -0.05)), (1 * q, 0.1, -0.35), 0.24, 0.05, FIN, f'lowerleg.{x}', rings=5) for q in (1, -1)]
        g = bh(f'foot.{x}'); K.lathe(m.bits, V((g.x, g.y - 0.02, 0)), V((0, 0, 1)), [(0, 0), (0, 0.36), (0.08, 0.34), (0.22, 0.25), (c.z * 0.75, r + 0.06), (c.z * 0.85, r)], WING, f'lowerleg.{x}', sides=14, wob=lambda a, i: 1 + 0.08 * math.sin(a * 6))
        for k in range(12): a = math.tau * k / 12; q = V((math.sin(a), -math.cos(a), 0)); tg(V((g.x, g.y, 0.36)) + q * 0.2, q * 0.6 + V((0, 0, -1)), 0.32, 0.12, HAIR, f'lowerleg.{x}', part=m.hair, flat=0.3, rings=4)
        for k in range(7): a = -1.9 + 3.8 * k / 6; q = V((math.sin(a), -math.cos(a), 0)); tg(V((g.x, g.y, 0.08)) + q * 0.24, q + V((0, 0, 0.05)), 0.34, 0.09, FIN, f'foot.{x}', bend=V((0, 0, -1)), bendk=0.6, rings=5)
    def paint(b):
        n = b.strands(7.0, 5, (1, 1, 0.14), 24); wood = mix(mix(rgb(18, 20, 36), rgb(86, 92, 124), 0.2 + 0.8 * n), rgb(186, 194, 222), ss(0.6, 1.0, n) * ss(0.0, 0.8, b.up) * 0.8); wh = ss(0.04, 0.015, np.abs(np.mod(b.noise(2.4, 2, 6) * 6, 1) - 0.5)); wood = mix(wood, rgb(14, 14, 30), wh * 0.7) * b.occ; lf = mix(rgb(26, 14, 100), rgb(70, 54, 220), ss(0.0, 0.7, b.g) * (0.6 + 0.4 * b.noise(6.0))) ; lf = mix(lf, rgb(140, 120, 255), ss(0.75, 1.0, b.g) * 0.5) * (0.5 + 0.5 * b.occ)
        return b.layer(wood, ((LEGS, wood), (HEAD, wood), (WING, wood), (FIN, mix(wood, rgb(110, 118, 150) * b.occ, 0.25)), (HAIR, lf), (GLOW, mix(rgb(226, 190, 255), rgb(255, 252, 255), b.g) * one(b)), (EYE, rgb(236, 226, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.5)


@form
def skyriss():
    m = Man(KK, OUT, 'Skyriss', leg=3.6, sh=0.26, arm=1.0, w=0.8, ak=0.4, lk=0.25, hk=0.5, fk=0.3, bend={'spine': 6, 'chest': 16, 'head': -20}, hump=1.6, waist=0.9, toes=0); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0.02, 0.02, 0.12, 1.2, 1.0, 0.75); hb(0, -0.1, -0.03, 0.08, 1.1, 1.0, 0.8); hb(0, -0.16, -0.08, 0.05, 0.9, 0.8, 1.0)
    m.head((0, -0.16, 0.06), sculpt, 1.1); hp = m.hp; m.eyes(0.06, 0.012, (0.04, 0.014, 0.013), 0.35); [tg(hp(0.035 * s, -0.18, -0.09), (0.3 * s, -0.3, -1), 0.13, 0.025, BONE, bend=V((-0.6 * s, 0, 0)), bendk=0.8) for s in (1, -1)]; tg(hp(0, -0.02, 0.05), (0, -0.5, 0.7), 0.2, 0.12, METAL, flat=0.4)
    import bmesh
    bm = bmesh.new(); bm.from_mesh(m.body.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if abs(v.co.x) > 0.34], context='VERTS'); bm.to_mesh(m.body.data); bm.free()      # (his own arms: the mantle's sleeves hang empty)
    # the mantle: a hood of overlapping shell plates from the crown to the elbows, open in front, bossed along its edge
    for s, x in SIDES:
        rows = [(HD.z + 0.24, 0.07, 0.12, 0.0), (HD.z + 0.06, 0.4, 0.32, 0.24), (CH.z + 0.14, 0.56, 0.42, 0.42), (CH.z - 0.14, 0.62, 0.44, 0.52), (CH.z - 0.42, 0.58, 0.42, 0.56), (SP.z - 0.22, 0.5, 0.38, 0.66)]; n = 9; vs, gs, fs = [], [], []; R_ = len(rows)
        for inn in (0, 1):
            for i, (z, rx, ry, a0) in enumerate(rows):
                for j in range(n): a = a0 + (math.pi - a0) * j / (n - 1); jag = 0.03 * ((j + i) % 2) if i else 0; vs.append(V((s * (rx + jag - 0.035 * inn) * math.sin(a) + (0.001 * s), 0.12 - (ry + jag - 0.035 * inn) * math.cos(a), z - 0.06 * ((j + i) % 2) * (i > 0) - 0.02 * inn))); gs.append((i / (R_ - 1)) if j else 1.0)
        q = lambda i, j, k: k * R_ * n + i * n + j
        for i in range(R_ - 1):
            for j in range(n - 1): fs += [(q(i, j, 0), q(i, j + 1, 0), q(i + 1, j + 1, 0), q(i + 1, j, 0))[::-s], (q(i, j, 1), q(i + 1, j, 1), q(i + 1, j + 1, 1), q(i, j + 1, 1))[::-s]]
            fs += [(q(i, 0, 0), q(i + 1, 0, 0), q(i + 1, 0, 1), q(i, 0, 1))[::-s]]
        for j in range(n - 1): fs.append((q(R_ - 1, j, 0), q(R_ - 1, j + 1, 0), q(R_ - 1, j + 1, 1), q(R_ - 1, j, 1))[::-s])
        m.bits.add(vs, fs, METAL, gs, 'chest')
        for i in range(1, 5): z, rx, ry, a0 = rows[i]; p = V((s * rx * math.sin(a0 + 0.12), 0.1 - ry * math.cos(a0 + 0.12), z - 0.03)); m.ball(p, (0.06, 0.05, 0.06), BONE, 'chest', g=0.8); tg(p + V((0.1 * s, 0.02, -0.02)), (0.8 * s, -0.3, -0.5), 0.2, 0.14, METAL, 'chest', flat=0.25, rings=4)
        for i, r in enumerate(rows[4:5]): [tg(V((s * r[1] * math.sin(a), 0.12 - r[2] * math.cos(a), r[0])), (s * math.sin(a), -math.cos(a), -0.9), 0.26, 0.17, METAL, 'chest', flat=0.25, rings=4) for a in (1.3, 1.9, 2.5, 3.0)]
        # wide sleeves hanging empty, banded; the thin dead arms folded down the breast; the long feelers
        K.lathe(m.bits, V((0.42 * s, -0.02, CH.z - 0.15)), V((0.08 * s, -0.02, -1)), [(0, 0.05), (0, 0.14), (0.5, 0.17), (0.72, 0.2), (0.72, 0.15)], CLOTH, 'chest', sides=12); K.lathe(m.bits, V((0.475 * s, -0.035, CH.z - 0.75)), V((0.08 * s, -0.02, -1)), [(0, 0.16), (0, 0.205), (0.11, 0.215), (0.11, 0.17)], FIN, 'chest', sides=12)
        P = [V((0.12 * s, -0.3, CH.z + 0.06)), V((0.2 * s, -0.4, CH.z - 0.14)), V((0.15 * s, -0.44, CH.z - 0.42)), V((0.1 * s, -0.42, SP.z - 0.16))]; pipe(m, [curve_(P, i / 8) for i in range(9)], lambda t: 0.036 - 0.012 * abs(math.sin(3 * math.pi * t)), BONE, 'chest', sides=6); [tg(P[3], (0.12 * k * s, -0.1, -1), 0.24, 0.018, BONE, 'chest', rings=5) for k in (-1, 0, 1)]
        P = [hp(0.06 * s, 0.02, 0.06), hp(0.16 * s, -0.02, 0.52), hp(0.36 * s, 0.05, 0.62), HD + V((0.72 * s, 0.05, 0.05)), HD + V((0.86 * s, -0.02, -0.85))]; pipe(m, [curve_(P, i / 13) for i in range(14)], lambda t: 0.035 * (1 - 0.88 * t), LEATHER, 'head', sides=6)
    # the ribbed breast, its green stone, the plate below it; the robe and its long banded stole
    for k in range(6): z = CH.z + 0.1 - 0.13 * k; f = m.front(0, z); f and [tg(f + V((0, -0.02, 0)), (1 * s, 0.35, 0.35), 0.24 - 0.01 * k, 0.032, BONE, 'chest' if k < 4 else 'spine', bend=V((0, 1, 0.4)), bendk=0.8, rings=6) for s in (1, -1)]
    f = m.front(0, CH.z + 0.08); m.ball(f + V((0, -0.05, 0)), (0.045, 0.03, 0.055), GLOW, 'chest', g=1); f = m.front(0, HP.z + 0.15) or HP; tg(f + V((0, -0.04, 0.05)), (0, -0.25, -1), 0.62, 0.11, BONE, 'hips', flat=0.4, rings=7, profile=lambda t: 0.7 + 0.8 * t - 1.45 * t ** 2.2)
    K.lathe(m.bits, V((0, 0.05, CH.z + 0.2)), V((0, 0, -1)), [(0, 0.1), (0.1, 0.24), (CH.z + 0.2 - HP.z, 0.24), (CH.z - 0.1, 0.4), (CH.z - 0.1, 0.34)], CLOTH, ['chest', 'hips', 'hips'][1], sides=16)
    m.skirt(HP.z + 0.28, 0.24, 0.24, 0.4, CLOTH, wave=0.05, folds=9, legs=0.0, ry=0.95, y0=0.02); N.panel(m.bits, [f + V((0.13, -0.02, 0.4)), HP + V((0.14, -0.3, -0.1)), HP + V((0.16, -0.38, -0.5)), V((0.17, -0.42, 0.26))], 0.075, 0.014, FIN, ['chest', 'hips', 'hips', 'hips'], taper=0)
    # six crab legs: up out of the hem to a pointed knee, banded, then a fat shin tapering to one claw
    for s, x in SIDES:
        for j, (ang, reach, bone) in enumerate(((0.42, 0.66, f'upperleg.{x}'), (1.25, 0.78, f'upperleg.{"r" if x == "l" else "l"}'), (2.2, 0.72, f'upperleg.{x}'))):
            q = V((s * math.sin(ang), -math.cos(ang), 0)); a = q * 0.16 + V((0, 0.04, HP.z * 0.4)); k = q * reach * 0.86 + V((0, 0.04, HP.z * 0.5)); g = q * reach * 1.25 + V((0, 0.04, 0)); w = a.lerp(k, 0.5) + V((0, 0, -0.08)); pipe(m, [curve_([a, w, k - V((0, 0, 0.14))], i / 5) for i in range(6)], lambda t: 0.08 + 0.02 * t, LEATHER, bone, sides=7)
            top = k + V((0, 0, 0.26)); P = [top, k, k.lerp(g, 0.42) + q * 0.1, k.lerp(g, 0.75) + q * 0.07, g]; pipe(m, [curve_(P, i / 13) for i in range(14)], lambda t: float(np.interp(t, [0, 0.1, 0.25, 0.45, 0.62, 0.8, 1], [0.012, 0.08, 0.125, 0.145, 0.13, 0.075, 0.01])), WING, bone, sides=9)
            d = (P[2] - k).normalized(); ring(m.bits, k + d * 0.05, d, 0.12, 0.09, 0.03, FIN, bone, sides=11); tg(g + (P[3] - g) * 0.45, g - P[3], 0.2, 0.06, CLAW, bone, rings=4)
    PAL = {'green': dict(main=((6, 60, 60), (30, 150, 120), (130, 226, 180)), leg=((8, 64, 26), (30, 144, 62), (120, 214, 130)), cl=((8, 18, 70), (26, 52, 136), (70, 100, 190)), band=((12, 18, 30), (190, 206, 220))), 'crimson': dict(main=((90, 8, 34), (212, 44, 84), (255, 150, 170)), leg=((110, 10, 46), (216, 36, 92), (255, 120, 170)), cl=((40, 6, 40), (104, 16, 76), (160, 50, 110)), band=((16, 12, 12), (236, 206, 130)))}
    def paint(b, C=PAL['green']):
        T = lambda k: [rgb(*c) for c in C[k]]; sh = b.hide(*T('main'), 3.0) * (0.5 + 0.5 * b.occ); sh = mix(sh, rgb(8, 14, 20), ss(0.58, 0.64, b.strands(7.0, 3, (0.6, 0.6, 1.2), 9)) * 0.92); leg = b.hide(*T('leg'), 4.0) * b.occ; leg = mix(leg, rgb(14, 22, 24), ss(0.72, 0.9, b.g) * 0.7); cl = b.hide(*T('cl'), 4.0) * b.occ; d, l = T('band'); a = np.arctan2(b.x, -b.y); band = mix(d, l, np.clip(ss(0.25, 0.1, np.abs(np.sin(b.z * 26) + 0.9 * np.sin(b.x * 40))), 0, 1)) * (0.5 + 0.5 * b.occ)
        bone = b.horn(rgb(120, 90, 50), rgb(226, 200, 150), rgb(255, 244, 214)); rib = mix(T('main')[0], T('main')[1], 0.4) * b.occ
        return b.layer(rib, ((LEGS, cl), (HEAD, mix(rib, bone, 0.55)), (METAL, sh), (WING, leg), (CLOTH, cl), (FIN, band), (BONE, bone), (LEATHER, b.hide(rgb(24, 10, 10), rgb(76, 40, 34), rgb(130, 84, 66)) * b.occ), (CLAW, b.horn(rgb(90, 76, 70), rgb(200, 186, 170), rgb(255, 250, 240))), (GLOW, rgb(80, 255, 190) * one(b)), (EYE, rgb(150, 255, 190) * one(b))))
    def every(b): K.save_tex(paint(b, PAL['crimson']), f'{OUT}/{FORM}-crimson_texture.png'); return paint(b)
    N.finish(FORM, [m.body, m.headm, m.bits.build()], every, glow=[EYE, GLOW], strength=0.5)


def elfrobe(name, k_hair, dark, crown):
    m = stand('elf', name); tg = m.tg; HP, SP, CH, HD = m.HP, m.SP, m.CH, m.HD
    E.elfhead(m, k_hair * 0.6); hp = m.hp
    for s, x in SIDES:       # the hair hung long down each side of the breast, and down the back
        for j in range(3): tg(hp((0.09 + 0.025 * j) * s, -0.09 + 0.05 * j, 0.06 - 0.02 * j), (0.45 * s, -0.25, -0.8), k_hair, 0.066, HAIR, 'head', part=m.hair, bend=V((-0.12 * s, 0.05, -1)), bendk=1.0, rings=9, flat=0.6, profile=lambda t: 1 - t ** 2.6)
    for k in range(9): a = -1.2 + 2.4 * k / 8; tg(hp(0.12 * math.sin(a), 0.08 + 0.05 * math.cos(a), 0.05), (0.2 * math.sin(a), 0.55, -0.8), k_hair, 0.065, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.4, rings=9, flat=0.7, profile=lambda t: 1 - t ** 2.6)
    m.skirt(HP.z + 0.2, 0.04, 0.21, 0.42, CLOTH, wave=0.05, folds=9, legs=0.75, ry=0.95); m.belt(0.17, 0.12, METAL)
    robefront(m, 0.13, FIN)
    return m


@form
def kaelthas():
    m = elfrobe('Kaelthas', 0.62, False, True); tg, hp, HP, SP, CH, HD = m.tg, m.hp, m.HP, m.SP, m.CH, m.HD
    # the crown: a gold band with a swept horn to each side and a ring of thorns standing behind
    K.lathe(m.bits, hp(0, 0.02, 0.1), V((0, 0.25, 1)), [(0, 0.15), (0, 0.18), (0.06, 0.19), (0.06, 0.15)], METAL, 'head', sides=16); [tg(hp(0.17 * math.sin(a), 0.04 - 0.16 * math.cos(a), 0.14), (0.8 * math.sin(a), 0.35, 0.9), L, 0.06, METAL, bend=V((0, 0, 1)), bendk=0.8, flat=0.5) for a, L in ((1.75, 0.46), (-1.75, 0.46), (2.7, 0.3), (-2.7, 0.3))]
    for s, x in SIDES:
        P = [hp(0.14 * s, 0.05, 0.1), hp(0.32 * s, 0.1, 0.1), hp(0.48 * s, 0.1, 0.2), hp(0.62 * s, 0.08, 0.34)]; pipe(m, [curve_(P, i / 9) for i in range(10)], lambda t: 0.07 * (1 - 0.93 * t), METAL, 'head')
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.06), (0.24, 0.23, 0.1), PLATE, 0.2, 0.6, bone='chest'); m.shell(s, x, (0.17, 0, 0.0), (0.2, 0.2, 0.08), PLATE, 0.5, 0.6, bone='chest')
        for k, (dy, dz, L, up) in enumerate(((-0.1, 0.1, 0.5, 0.22), (0.06, 0.12, 0.62, 0.35), (0.0, 0.02, 0.5, -0.05), (-0.16, 0.05, 0.36, 0.0))): tg(u + V((0.06 * s, dy, dz)), (1 * s, 0.4 * dy, up), L, 0.085, METAL, 'chest', bend=V((0.2 * s, 0, 0.9)), bendk=0.7, flat=0.5, rings=7)
        m.cuff(f'upperarm.{x}', 0.2, 1.0, 0.03, 0.04, LEATHER); m.cuff(f'lowerarm.{x}', 0.0, 0.98, 0.03, 0.07, LEATHER); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + o, 0.05, 0.025, METAL, f'lowerarm.{x}') for t, o in ((0.5, 0.04), (0.92, 0.055))]
        # the mantle: long straight panels off the shoulders to the shins, before and behind
        for y, bone in ((-0.2, 'chest'), (0.2, 'chest')): N.panel(m.bits, [V((0.26 * s, y * 0.8, CH.z + 0.26)), V((0.33 * s, y * 1.25, SP.z)), V((0.4 * s, y * 1.5, HP.z - 0.35)), V((0.46 * s, y * 1.75, 0.26))], 0.15, 0.016, WING, ['chest', 'spine', 'hips', 'hips'], taper=-0.25)
    N.panel(m.bits, [V((0, 0.24, CH.z + 0.24)), V((0, 0.33, SP.z)), V((0, 0.42, HP.z - 0.35)), V((0, 0.52, 0.22))], 0.36, 0.016, WING, ['chest', 'spine', 'hips', 'hips'], taper=-0.2)
    for k in range(9): a = 0.8 + (math.tau - 1.6) * k / 8; tg(HD + V((0.13 * math.sin(a), -0.13 * math.cos(a) + 0.02, 0.0)), (0.6 * math.sin(a), -0.6 * math.cos(a), 1), 0.26, 0.07, METAL, 'chest', flat=0.3, rings=5)
    f = m.front(0, CH.z + 0.18); m.ball(f + V((0, -0.03, 0)), (0.035, 0.03, 0.045), GLOW, 'chest', g=1); [m.ball(V((0, y, z)), (0.05, 0.02, 0.08), GLOW, 'hips', g=0.3) for y, z in ((-0.4, HP.z - 0.35), (-0.475, 0.3))]
    for k, (x_, z_) in enumerate(((0.75, 0.55), (-0.75, 0.5), (0.0, 0.95))): c = HD + V((x_, 0.25, z_)); m.ball(c, 0.12, GLOW, 'chest', g=0.8, seg=14, rings=10)
    def paint(b):
        sk, hd, h = E.elfpaint(b, m, E.ELF, (rgb(180, 150, 90), rgb(246, 226, 160), rgb(255, 252, 226))); red = b.hide(rgb(70, 4, 4), rgb(186, 22, 16), rgb(240, 76, 40), 5.0) * b.occ; dkr = b.hide(rgb(34, 4, 6), rgb(110, 12, 12), rgb(170, 36, 26), 5.0) * b.occ; gold = b.metal(rgb(150, 78, 16), rgb(255, 196, 70)); swirl = ss(0.16, 0.07, np.abs(np.sin(b.z * 17 + 3 * np.sin(b.ax * 21)) * np.cos(b.ax * 24 - b.z * 5)))
        t = np.abs(b.ax - 0.07 - 0.16 * np.abs(b.z - SP.z)); body = mix(red, gold, ss(0.022, 0.012, t) * ss(0.1, 0.4, b.front)); body = np.where(b.z > HD.z + 0.01, sk, body); body = np.where(b.ax > abs(bh('hand.l').x) - 0.02, sk, body); cl = mix(red, gold, np.clip(bands(b.z, (0.12, 0.24)) + swirl * (b.z < 0.8) * 0.8, 0, 1)); fin = mix(red, gold, np.clip(swirl * 0.85 + ss(0.105, 0.12, b.ax), 0, 1)); w = mix(dkr, gold, ss(0.05, 0.03, np.minimum(b.g, 1 - b.g)) * 0.9 + bands(b.z, (0.32,)) * 0.9)
        return b.layer(body, ((LEGS, red), (HEAD, hd), (HAIR, h), (CLOTH, cl), (WING, w), (PLATE, mix(red, gold, 0.25 + 0.6 * swirl)), (METAL, gold), (LEATHER, dkr), (FIN, fin), (GLOW, mix(rgb(20, 170, 40), rgb(120, 255, 110), b.g * 0.6) * one(b)), (EYE, rgb(130, 255, 110) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.5)


@form
def pathaleon():
    m = elfrobe('Pathaleon', 0.7, True, False); tg, hp, HP, SP, CH, HD = m.tg, m.hp, m.HP, m.SP, m.CH, m.HD
    tg(hp(0, -0.14, -0.14), (0, -0.2, -1), 0.09, 0.022, HAIR, rings=4); [tg(hp(0.012 * s, -0.17, -0.045), (1 * s, 0.1, -0.5), 0.06, 0.01, HAIR, rings=4) for s in (1, -1)]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for i, (ox, oz, q) in enumerate(((0.03, 0.08, 1.0), (0.15, 0.02, 1.0), (0.25, -0.07, 0.9))): m.shell(s, x, (ox, 0, oz), (0.2 * q, 0.24 * q, 0.09 * q), (PLATE, LEATHER, PLATE)[i], 0.3 + 0.28 * i, 0.55, bone='chest'); tg(u + V(((0.16 + 0.1 * i) * s, 0, 0.12 - 0.1 * i)), (1 * s, 0.05, 0.1 - 0.12 * i), 0.3, 0.13, PLATE, 'chest', flat=0.35, rings=5)
        for dy, L in ((-0.1, 0.36), (0.08, 0.42)): tg(u + V((0.02 * s, dy, 0.16)), (0.12 * s, 0.1, 1), L, 0.05, METAL, 'chest', flat=0.5)
        m.cuff(f'upperarm.{x}', 0.3, 1.0, 0.03, 0.05, LEATHER); m.cuff(f'lowerarm.{x}', 0.0, 0.7, 0.04, 0.09, PLATE); ring(m.bits, *m.on(f'lowerarm.{x}', 0.66)[:2], m.on(f'lowerarm.{x}', 0.66)[2] + 0.075, 0.05, 0.03, METAL, f'lowerarm.{x}'); m.cuff(f'lowerarm.{x}', 0.6, 1.0, 0.015, 0.02, LEATHER)
    for k in range(7): a = 1.3 + (math.tau - 2.6) * k / 6; tg(HD + V((0.13 * math.sin(a), -0.13 * math.cos(a) + 0.02, 0.0)), (0.5 * math.sin(a), -0.5 * math.cos(a), 1), 0.24, 0.075, CLOTH, 'chest', flat=0.3, rings=5)
    f = m.front(0, CH.z + 0.02); m.ball(f + V((0, -0.03, 0)), (0.05, 0.03, 0.07), GLOW, 'chest', g=1)
    hl = m.staff(-0.12, 0.12, 0.022, LEATHER); m.blade(hl, [(-0.12, 0.12, 0.12), (-0.05, 0.05, 0.17), (-0.05, 0.05, 0.45), (-0.045, 0.045, 0.85), (0.0, 0.0, 1.05)], BONE, th=0.02)
    def paint(b):
        sk, hd, h = E.elfpaint(b, m, E.ELF, (rgb(110, 26, 12), rgb(206, 72, 30), rgb(250, 150, 80))); red = b.hide(rgb(66, 6, 20), rgb(160, 26, 46), rgb(220, 78, 80), 5.0) * b.occ; vi = b.hide(rgb(30, 24, 58), rgb(76, 66, 118), rgb(140, 130, 186), 5.0) * b.occ; sil = b.metal(rgb(110, 108, 150), rgb(236, 232, 250))
        body = mix(vi, red, ss(0.02, 0.0, 0.1 + 0.25 * np.clip(b.z - SP.z, 0, 1) - b.ax) * 0 + ss(0.02, 0.01, np.abs(b.ax - 0.12)) * 0.0); body = mix(body, sil, ss(0.03, 0.0, b.ax - 0.05 - 0.15 * np.clip(b.z - CH.z + 0.1, 0, 1)) * (b.z > CH.z - 0.1) * ss(0.1, 0.4, b.front)); body = mix(body, red, ss(0.02, 0.01, np.abs(b.z - SP.z - 0.02 - 0.5 * b.ax)) ); body = np.where(b.z > HD.z + 0.01, sk, body); body = np.where(b.ax > abs(bh('hand.l').x) - 0.02, sk, body)
        a = np.arctan2(b.ax, -b.y); cl = mix(vi, sil, ss(0.05, 0.03, np.abs(a - 0.5)) * (b.z < HP.z + 0.1)); cl = np.where((b.z < 0.42) & (b.z > 0.12), red, cl); cl = mix(cl, sil, bands(b.z, (0.42, 0.13))); fin = mix(red, sil, ss(0.02, 0.0, b.ax - 0.055 * np.clip(1 - np.abs(b.z - HP.z + 0.35) / 0.35, 0, 1))); fin = mix(fin, sil, ss(0.11, 0.125, b.ax))
        return b.layer(body, ((LEGS, lit(vi, b)), (HEAD, hd), (HAIR, h), (CLOTH, cl), (PLATE, mix(vi, mix(sil, red, 0.0), 0.35 + 0.45 * ss(0.75, 0.9, b.g))), (METAL, sil), (LEATHER, red), (FIN, fin), (BONE, b.metal(rgb(110, 120, 150), rgb(244, 248, 255))), (GLOW, rgb(255, 120, 170) * one(b)), (EYE, rgb(150, 255, 130) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.5)


@form
def ikiss():
    m = stand('arakkoa', 'Ikiss'); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0.02, 0.05, 0.16, 0.95, 1.15, 1.0); hb(0, -0.12, 0.0, 0.1, 1, 1.2, 0.9); hb(0, 0.12, -0.05, 0.13); [hb(0.07 * s, -0.11, 0.075, 0.045, 1.3, 1.2, 0.7) for s in (1, -1)]
    m.head((0, -0.24, 0.1), sculpt, 1.4); hp = m.hp; tg(hp(0, -0.12, 0.02), (0, -1, 0.0), 0.5, 0.095, BONE, bend=V((0, 0.1, -1)), bendk=1.7, sides=8, rings=9, flat=1.25, profile=lambda t: 1.05 - 0.95 * t ** 1.3); tg(hp(0, -0.12, -0.05), (0, -1, -0.15), 0.24, 0.055, BONE, sides=7, rings=5, flat=0.7, g1=0.4); m.eyes(0.085, 0.05, (0.024, 0.014, 0.024))
    # his crown of white tines on a violet band, the fire-coloured mane down his back, gold tassels at the cheeks
    K.lathe(m.bits, hp(0, 0.05, 0.15), V((0, 0.7, 1)), [(0, 0.16), (0, 0.19), (0.09, 0.2), (0.09, 0.16)], CLOTH, 'head', sides=16)
    for k in range(9): a = -1.9 + 3.8 * k / 8; q = V((math.sin(a), -math.cos(a), 0)); c = hp(0.17 * q.x, 0.09 + 0.14 * q.y, 0.22 - 0.1 * q.y); tg(c, (0.4 * q.x, 0.3 * q.y + 0.45, 1), 0.3, 0.07, FIN, flat=0.4, rings=5, profile=lambda t: 0.6 + 1.5 * t - 1.6 * t ** 3); m.ball(c + V((0.09 * q.x, 0.09 * q.y, 0.2)), (0.035, 0.03, 0.045), CLOTH, 'head', g=0.3, seg=7, rings=5)
    for row in range(5):
        for k in range(7): u = (k - 3) / 3; o = hp(0, 0.12, 0.1).lerp(CH + V((0, 0.42, 0.05)), row / 4); tg(o + V((0.15 * u, 0, -0.05 * abs(u))), (0.6 * u, 0.6, 1.05 - 0.2 * row), 0.58, 0.09, HAIR, 'head' if row < 2 else 'chest', part=m.hair, bend=V((0, 0.5, -0.8)), bendk=0.9, flat=0.35, rings=5, profile=lambda t: 0.5 + 1.1 * t - 1.6 * t ** 3)
    for s, x in SIDES:
        [tg(hp(0.13 * s, -0.04 + 0.05 * k, -0.02), (0.2 * s, -0.1, -1), 0.3, 0.05, METAL, flat=0.4, rings=5) for k in range(3)]
        # a clawed beast's skull on each shoulder
        u = bh(f'upperarm.{x}') + V((0.1 * s, 0.06, 0.2)); m.ball(u, (0.3, 0.27, 0.19), FIN, 'chest', g=0.5, seg=16, rings=10); m.ball(u + V((0.2 * s, -0.12, -0.04)), (0.18, 0.18, 0.12), FIN, 'chest', g=0.5); [m.ball(u + V((0.15 * s + 0.1 * s * j, -0.24 + 0.1 * j, 0.06)), (0.05, 0.04, 0.045), GLOW, 'chest', g=1) for j in (0, 1)]
        for k in range(4): a = -0.6 + 0.6 * k; tg(u + V((0.24 * s * math.cos(a), -0.12 + 0.24 * math.sin(a), -0.08)), (0.7 * s * math.cos(a), 0.6 * math.sin(a), -0.8), 0.22, 0.07, FIN, 'chest', bend=V((0, 0, -1)), bendk=0.6, rings=5)
        m.cuff(f'upperarm.{x}', 0.3, 1.0, 0.08, 0.1, CLOTH); m.cuff(f'lowerarm.{x}', 0.0, 0.72, 0.06, 0.16, CLOTH, sides=15); c, d, r = m.on(f'lowerarm.{x}', 0.7); ring(m.bits, c, d, r + 0.13, 0.06, 0.03, FIN, f'lowerarm.{x}', sides=15)
        for k in range(4): cc, d, r = m.on(f'lowerarm.{x}', 0.05 + 0.13 * k); tg(cc + V((0, 0.02, -r * 0.5)), (0.25 * s, 0.35, -1), 0.36 - 0.03 * k, 0.08, HAIR, f'lowerarm.{x}', part=m.hair, flat=0.3, rings=5, bend=V((s, 0, -0.5)), bendk=0.4)
    m.skirt(HP.z + 0.2, 0.05, 0.33, 0.58, CLOTH, wave=0.05, folds=9, y0=0.02, ry=1.05); c = CH.lerp(HD, 0.3)
    for row, (dz, r, L) in enumerate(((-0.1, 0.4, 0.44), (0.08, 0.36, 0.4))):      # the cape of dark cloth in broad tongues
        for k in range(16): a = math.tau * (k + 0.5 * row) / 16; q = V((math.sin(a), -math.cos(a) * 0.9, 0)); tg(c + V((q.x * (r + 0.06), 0.05 + q.y * r, dz)), (q.x * 0.9, q.y * 0.7, -0.9), L, 0.15, WING, 'chest', flat=0.28, rings=5, bend=V((0, 0, -1)), bendk=0.7, profile=lambda t: 0.8 + 0.5 * t - 1.25 * t ** 3.5)
    for k in range(9): u = (k - 4) / 4; tg(V((0.2 * u, 0.36, HP.z + 0.05)), (0.4 * u, 0.8, -1), 0.85, 0.12, HAIR, 'hips', part=m.hair, bend=V((0, 0.1, -1)), bendk=0.4, flat=0.3, rings=5, profile=lambda t: 0.8 + 0.5 * t - 1.25 * t ** 3.5)
    m.claws(0.26, 0.036, n=3, spread=0.08, droop=1.1); m.toeclaws(0.2, 0.036, lift=0.1)
    hl = m.staff(-0.35, 0.35, 0.03, METAL); d = hl(0, 1, 0) - hl(0, 0, 0); m.ball(hl(0, -0.4, 0), 0.07, GLOW, 'hand.r', g=0.6); m.ball(hl(0, 0.48, 0), (0.17, 0.15, 0.16), FIN, 'hand.r', g=0.6); tg(hl(0, 0.5, 0.1), hl(0, -0.2, 1) - hl(0, 0, 0), 0.3, 0.08, BONE, 'hand.r', bend=hl(0, -1, 0.2) - hl(0, 0, 0), bendk=1.2, rings=6); m.ball(hl(0.0, 0.5, 0.1), (0.05, 0.05, 0.05), GLOW, 'hand.r', g=1); [tg(hl(0.1 * math.sin(a), 0.5 + 0.08 * math.cos(a), 0), hl(math.sin(a), math.cos(a) + 0.3, 0) - hl(0, 0, 0), 0.32, 0.05, WING, 'hand.r', flat=0.4, rings=5) for a in np.linspace(-1.7, 1.7, 9)]
    def paint(b):
        vi = b.hide(rgb(14, 10, 34), rgb(46, 38, 84), rgb(92, 82, 146), 4.0) * b.occ; dk = b.hide(rgb(12, 10, 28), rgb(38, 34, 70), rgb(80, 74, 126), 4.0) * b.occ; fire = mix(mix(rgb(140, 30, 20), rgb(240, 110, 30), ss(0, 0.6, b.g)), rgb(255, 200, 70), ss(0.7, 1, b.g)) * (0.5 + 0.5 * b.occ); iv = b.hide(rgb(62, 54, 106), rgb(138, 128, 184), rgb(214, 208, 244), 4.0) * (0.45 + 0.55 * b.occ); ora = b.hide(rgb(130, 50, 10), rgb(230, 116, 30), rgb(255, 176, 80)) * b.occ
        body = np.where(b.ax > abs(bh('lowerarm.l').x) + 0.2, ora, dk); cl = mix(vi, dk, ss(0.4, 0.6, np.sin(b.z * 13)) * 0.4); eye = np.sqrt((b.x / 0.13) ** 2 + ((b.z - HP.z * 0.62) / 0.16) ** 2); on = (b.y < -0.2) & (b.z < HP.z); cl = np.where(on & (eye < 1.35), rgb(150, 140, 186) * b.occ, cl); cl = np.where(on & (eye < 1), mix(rgb(255, 130, 80), rgb(200, 30, 30), eye) * one(b), cl); cl = mix(cl, rgb(214, 70, 36), bands(b.z, (HP.z * 0.3,), 0.03) * ss(0.35, 0.2, b.ax) * on * 1.0); cl = mix(cl, rgb(150, 144, 190), bands(b.z, (0.1,), 0.05))
        return b.layer(body, ((LEGS, ora), (HEAD, mix(b.hide(rgb(70, 50, 100), rgb(170, 156, 200), rgb(236, 230, 250)), rgb(240, 190, 60), ss(0.55, 0.65, b.noise(6.0, 1, 3)) * 0.4) * b.occ), (HAIR, fire), (BONE, b.horn(rgb(120, 60, 90), rgb(214, 170, 196), rgb(250, 236, 244))), (CLOTH, cl), (WING, vi), (FIN, iv), (METAL, b.metal(rgb(150, 96, 24), rgb(255, 210, 90))), (CLAW, b.horn(rgb(120, 40, 14), rgb(210, 96, 30), rgb(60, 30, 26))), (GLOW, mix(rgb(230, 60, 190), rgb(150, 220, 255), b.g) * one(b)), (EYE, rgb(90, 240, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.5)


if __name__ == '__main__': FORMS[FORM]()
