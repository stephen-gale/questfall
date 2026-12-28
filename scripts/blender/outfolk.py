# Outland's peoples on KayKit's Barbarian rig (outkit.py: the body and what dresses it), so they play the Adventurers' clips:
#
#   arakkoa         the Skettis talonite: a hunched bird-man in a full green robe under a vast mantle of layered feathers,
#                   a flame-orange crest, a long hooked beak, red scaled claws, a curved knife.
#   arakkoamage     their sorcerer: indigo and gold, a crown of white bone feathers, lightning in one hand.
#   ethereal        a being of light held in by wrappings: glowing violet-white between dark bandages, a high steel collar
#                   and shoulders, a loincloth, bracers, two burning crescent blades; no face, only light.
#   etherealcaster  the nethermancer: maroon collar and a long dark skirt, a staff with a burning blue head.
#   broken          a Broken raider: a big stooped violet draenei gone to seed, ridged brow, feelers for a beard, great steel
#                   vambraces and leg plates over hooves, a cruel cleaver.
#   brokenseer      his seer: a hood and a ragged tan kilt, a crystal-headed staff.
#   ganarg          the Legion's little smith: a pot-bellied hunched imp-man lost in a pale hood, one arm a spiked claw of
#                   metal and fel light, a hammer in the other hand.
#
#   python scripts/blender/outfolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outkit as O, elemkit as K, northkit as N
from outkit import *
from kinds import stand
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]
one = lambda b: np.ones_like(b.pos)


def arakkoa(mage):
    m = stand('arakkoa', 'Arakkoa')
    def sculpt(hb):
        hb(0, 0.02, 0.05, 0.16, 0.95, 1.15, 1.0); hb(0, -0.12, 0.0, 0.1, 1, 1.2, 0.9); hb(0, 0.12, -0.05, 0.13)
        for s in (1, -1): hb(0.07 * s, -0.11, 0.075, 0.045, 1.3, 1.2, 0.7)
    m.head((0, -0.12, 0.1), sculpt, 1.12)
    hp, tg, HC = m.hp, m.tg, m.HC
    tg(hp(0, -0.12, 0.02), (0, -1, 0.05), 0.42, 0.085, BONE, bend=V((0, 0.1, -1)), bendk=1.5, sides=8, rings=9, flat=1.25, profile=lambda t: 1.05 - 0.95 * t ** 1.3)
    tg(hp(0, -0.12, -0.05), (0, -1, -0.12), 0.2, 0.05, BONE, sides=7, rings=5, flat=0.7, g1=0.4)
    m.eyes(0.085, 0.05, (0.022, 0.014, 0.022))
    # the crest: tall feathers fanned back off the brow
    for row, (n, L, zz, yy) in enumerate(((7, 0.36, 0.13, -0.04), (9, 0.42, 0.13, 0.05), (9, 0.4, 0.08, 0.13))):
        for k in range(n):
            u = (k - (n - 1) / 2) / ((n - 1) / 2); tg(hp(0.12 * u, yy, zz - 0.05 * abs(u)), (0.75 * u, 0.25 + 0.4 * row, 1.0 - 0.35 * row), L * (1 - 0.2 * abs(u)) * (1.15 if mage else 1), 0.052 if not mage else 0.062, HAIR, part=m.hair, bend=V((0.2 * u, 0.6, 0.2)), bendk=0.8, flat=0.35, profile=lambda t: 0.5 + 1.1 * t - 1.6 * t ** 3)
    # the robe, and the mantle over it in three layers of broad feathers
    m.skirt(m.HP.z + 0.16, 0.05, 0.27, 0.47, CLOTH, wave=0.05, folds=9, y0=0.02, ry=1.05)
    c = m.CH.lerp(m.HD, 0.35)
    for row, (n, dz, r, L, w) in enumerate(((20, -0.16, 0.36, 0.42, 0.115), (18, 0.0, 0.34, 0.38, 0.11), (16, 0.12, 0.26, 0.32, 0.1))):
        for k in range(n):
            a = math.tau * (k + 0.5 * (row % 2)) / n; q = V((math.sin(a), -math.cos(a) * 0.9, 0)); 
            if row == 0 and abs(math.remainder(a, math.tau)) < 0.42: continue
            p = c + V((0, 0.05, dz)) + V((q.x * (r + 0.05), q.y * r, 0)); bone = 'chest' if abs(q.x) < 0.8 else f'upperarm.{"l" if q.x > 0 else "r"}'
            tg(p, (q.x * 0.9, q.y * 0.7, -0.8), L * R.uniform(0.9, 1.1), w, WING if row < 2 else FUR, bone, part=m.hair, bend=V((0, 0, -1)), bendk=0.7, flat=0.28, rings=5, profile=lambda t: 0.75 + 0.55 * t - 1.25 * t ** 3.5)
    f = m.front(0, m.CH.z - 0.02); m.ball((f or m.CH) + V((0, -0.05, 0)), (0.05, 0.03, 0.06), GLOW if mage else EYE, 'chest', g=1)
    for s, x in SIDES:
        m.cuff(f'upperarm.{x}', 0.35, 1.0, 0.07, 0.09, CLOTH); m.cuff(f'lowerarm.{x}', 0.0, 0.72, 0.05, 0.13, CLOTH, wob=lambda a, t: 1 + 0.06 * math.sin(a * 5))
        for k in range(4): cc, d, r = m.on(f'lowerarm.{x}', 0.05 + 0.13 * k); tg(cc + V((0, 0.02, -r * 0.5)), (0.25 * s, 0.35, -1), 0.3 - 0.03 * k, 0.07, WING, f'lowerarm.{x}', part=m.hair, flat=0.3, rings=5, bend=V((s, 0, -0.5)), bendk=0.4, profile=lambda t: 0.8 + 0.5 * t - 1.25 * t ** 3)
    m.claws(0.24, 0.032, n=3, spread=0.075, droop=1.1); m.toeclaws(0.2, 0.034, lift=0.1)
    for k in range(7): u = (k - 3) / 3; tg(V((0.16 * u, 0.3, m.HP.z + 0.02)), (0.25 * u, 0.6, -1), 0.62, 0.1, WING, 'hips', part=m.hair, bend=V((0, 0.1, -1)), bendk=0.4, flat=0.3, rings=5, profile=lambda t: 0.8 + 0.5 * t - 1.25 * t ** 3.5)
    if mage:
        h = bt('hand.l') + V((0.12, -0.02, 0.0)); m.ball(h, 0.075, GLOW, 'hand.l', g=1)
        for k in range(7): a = math.tau * k / 7; tg(h, (math.cos(a), 0.4 * math.sin(k * 2.0), math.sin(a)), 0.24, 0.024, GLOW, 'hand.l', rings=5, bend=V((math.sin(a), 0, -math.cos(a))), bendk=1.4)
        for s, x in SIDES: tg(bh(f'upperarm.{x}') + V((0.02 * s, -0.22, 0.08)), (0.9 * s, 0.1, 0.35), 0.46, 0.09, METAL, f'upperarm.{x}', flat=0.4, bend=V((0, 0.4, 0.6)), bendk=0.7, profile=lambda t: 1 - t ** 1.6); tg(bh(f'upperarm.{x}') + V((0.0, -0.24, 0.03)), (0.5 * s, 0, -0.7), 0.26, 0.075, METAL, f'upperarm.{x}', flat=0.4)
    else:
        hl = m.staff(-0.1, 0.1, 0.025, LEATHER); m.blade(hl, [(-0.03, 0.03, 0.08), (-0.05, 0.045, 0.2), (-0.03, 0.075, 0.34), (0.03, 0.11, 0.46), (0.13, 0.14, 0.56)], METAL)
    for s, x in SIDES:
        pass
    P = dict(robe=((18, 44, 34), (52, 118, 84), (104, 176, 126)), wing=((22, 56, 48), (76, 150, 116), (150, 212, 168)), tuft=((34, 70, 62), (98, 174, 138), (184, 232, 192)), crest=((150, 30, 20), (240, 96, 26), (255, 178, 60)), skin=((86, 20, 24), (184, 48, 38), (232, 108, 70)), trim=(196, 150, 60)) if not mage else \
        dict(robe=((26, 22, 48), (72, 64, 122), (118, 104, 172)), wing=((30, 24, 62), (88, 66, 150), (150, 122, 206)), tuft=((60, 54, 92), (150, 140, 190), (226, 218, 244)), crest=((110, 96, 110), (214, 206, 214), (255, 250, 250)), skin=((120, 60, 20), (218, 126, 44), (250, 184, 96)), trim=(226, 176, 66))
    C = {k: [rgb(*q) for q in v] if k != 'trim' else rgb(*v) for k, v in P.items()}
    def paint(b):
        n = b.noise(6.0); skin = b.hide(*C['skin'], 9.0) * b.occ; skin = mix(skin, C['skin'][0], 0.4 * ss(0.4, 0.9, np.sin(b.z * 120)))
        robe = b.hide(*C['robe'], 7.0) * b.occ; robe = robe * (0.86 + 0.16 * np.sin(np.arctan2(b.x, -b.y) * 18)); robe = mix(robe, C['trim'], ss(0.03, 0.02, np.abs(b.g - 0.09)) * (b.pid == CLOTH)[..., None] * 0.9)
        def plume(c, tip): return mix(b.fur(*c, 12.0), tip, ss(0.72, 0.95, b.g) * 0.55) * (0.82 + 0.25 * ss(0.0, 0.5, b.g))
        hd = b.fur(*C['tuft'], 12.0); hd = mix(hd, skin, ss(-0.02, -0.1, b.y - HC.y) * ss(0.16, 0.08, b.z - HC.z) * 0.8); hd = mix(hd, rgb(20, 10, 12), np.exp(-(((b.ax - 0.09) / 0.045) ** 2 + ((b.z - HC.z - 0.055) / 0.035) ** 2)) * 0.8)
        beak = b.horn(rgb(150, 92, 96), rgb(196, 150, 140), rgb(70, 54, 66)) if not mage else b.horn(rgb(190, 130, 60), rgb(236, 196, 130), rgb(120, 70, 50))
        return b.layer(robe, ((HEAD, hd), (LEGS, skin), (HAIR, plume(C['crest'], C['crest'][2])), (WING, plume(C['wing'], C['wing'][0])), (FUR, plume(C['tuft'], C['tuft'][2])), (BONE, beak), (CLAW, mix(skin, b.horn(rgb(60, 40, 36), rgb(40, 28, 30), rgb(20, 14, 18)), ss(0.45, 0.7, b.g))), (METAL, b.metal(rgb(90, 64, 24), C['trim']) if mage else b.metal(rgb(90, 96, 110), rgb(226, 232, 240))), (LEATHER, b.hide(rgb(30, 18, 12), rgb(96, 60, 36), rgb(150, 100, 60))), (GLOW, mix(rgb(120, 150, 255), rgb(230, 244, 255), b.g) * one(b)), (EYE, rgb(190, 240, 70) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW])


def ethereal(mage, prince=False):
    # (prince: Nexus-Prince Shaffar, broader, white light in bleached wraps, one great scrolled mantle over the left shoulder, an axe)
    m = stand('ethereal', 'Ethereal')
    def sculpt(hb): hb(0, 0.0, 0.04, 0.15, 0.95, 1.1, 1.15); hb(0, -0.05, -0.07, 0.11)
    m.head((0, -0.03, 0.17), sculpt, 1.0); hp, tg = m.hp, m.tg
    # the wrappings: bands round trunk, limbs and head, the light showing between
    for s, x in SIDES:
        for bone, ts, h in ((f'upperarm.{x}', (0.42, 0.64, 0.86), 0.06), (f'lowerarm.{x}', (0.08, 0.27), 0.055), (f'upperleg.{x}', (0.3, 0.48, 0.66, 0.84, 1.0), 0.068), (f'lowerleg.{x}', (0.12, 0.3), 0.065)):
            for i, t in enumerate(ts): c, d, r = m.on(bone, t); ring(m.bits, c, d + V((0.1 * (-1) ** i, 0.16 * (-1) ** i, 0.08)), r - 0.006, h, 0.016, CLOTH, bone, sides=12)
        m.cuff(f'lowerarm.{x}', 0.42, 0.98, 0.03, 0.045, METAL); m.cuff(f'lowerleg.{x}', 0.45, 0.98, 0.03, 0.02, METAL)
        cc, d, r = m.on(f'lowerarm.{x}', 0.5); tg(cc + V((0, 0.03, r + 0.02)), (0.2 * s, 0.3, 1), 0.16, 0.04, METAL, f'lowerarm.{x}', flat=0.5)
        m.ball(bh(f'lowerleg.{x}') + V((0, -0.11, 0)), (0.075, 0.05, 0.1), METAL, f'lowerleg.{x}', g=0.9)
        if prince:
            q_ = 1.12 if s > 0 else 0.8; tg(bh(f'lowerleg.{x}') + V((0.03 * s, -0.12, -0.02)), (0.25 * s, -0.25, 1), 0.3, 0.075, METAL, f'lowerleg.{x}', flat=0.4)
            for i, (ox, oz) in enumerate(((0.0, 0.07), (0.12, 0.02), (0.2, -0.08))[:3 if s > 0 else 2]): m.shell(s, x, (ox, 0, oz), (0.2 * q_, 0.23 * q_, 0.11 * q_), METAL, 0.25 + 0.3 * i, 0.6)
            if s > 0: tg(bh(f'upperarm.{x}') + V((0.2, 0, 0.08)), (1, 0, 0.35), 0.42, 0.13, METAL, f'upperarm.{x}', flat=0.4, bend=V((0, 0, 1)), bendk=0.5)
        for i, (ox, oz, q) in enumerate(() if prince else ((0.02, 0.05, 1.0), (0.12, 0.015, 0.85))): m.shell(s, x, (ox, 0, oz), (0.17 * q, 0.2 * q, 0.1 * q), METAL, 0.3 + 0.35 * i, 0.65 - 0.2 * i)
        for k in () if prince else (-1, 0, 1): tg(bh(f'upperarm.{x}') + V((0.05 * s, 0.09 * k, 0.16)), (0.8 * s, 0.4 * k, 0.8), 0.24, 0.055, METAL, f'upperarm.{x}', flat=0.5, bend=V((0, 0, 1)), bendk=0.6)
        for k in range(3): tg(bt(f'upperarm.{x}') + V((0, 0.05, -0.02)), (0.2 * s * k, 0.4, -1), 0.26 + 0.05 * k, 0.03, CLOTH, f'upperarm.{x}', flat=0.3, rings=5, bend=V((0, 0.6, -0.4)), bendk=0.8)      # loose ends
    for i in range(6): m.band(m.SP.z - 0.02 + 0.095 * i, 0.066, CLOTH, 'spine' if i < 3 else 'chest', tilt=0.05 * (-1) ** i, th=0.018)
    for i, (z, r) in enumerate(((0.1, 0.168), (0.0, 0.172))): K.lathe(m.bits, hp(0, 0.0, z), V((0.12 * (-1) ** i, 0.2, 1)), [(0, r - 0.02), (0, r), (0.05, r), (0.05, r - 0.02), (0, r - 0.02)], CLOTH, 'head', sides=14, wob=lambda a, t: 1.04)
    for k in range(3): K.lathe(m.bits, hp(0, 0.02, 0.15 + 0.03 * k), V((0, 0.2, 1)), [(0, 0.15 - 0.05 * k), (0.045, 0.1 - 0.05 * k)], CLOTH, 'head', sides=12)
    # the high collar standing round the head
    n = 9
    for k in range(n):
        a = -2.35 + 4.7 * k / (n - 1) + math.pi; q = V((math.sin(a), -math.cos(a), 0)); tg(m.HD + V((q.x * 0.19, q.y * 0.17 + 0.02, -0.02)), (q.x * 0.55, q.y * 0.45, 1), (0.17 if prince else 0.3) + 0.06 * abs(math.cos(a / 2)), 0.085, METAL, 'chest', flat=0.35, rings=5, bend=V((-q.x, -q.y, 0.6)), bendk=0.4, profile=lambda t: 1 - t ** 3)
    m.belt(0.12, 0.09, METAL); f = m.front(0, m.HP.z + 0.12); f = f or m.HP; m.ball(f + V((0, -0.05, 0)), (0.06, 0.03, 0.06), GLOW, 'hips', g=1)
    if mage: m.skirt(m.HP.z + 0.12, 0.06, 0.23, 0.42, FUR, wave=0.03)
    else:
        N.panel(m.bits, [f + V((0, -0.035, -0.02)), f + V((0, -0.08, -0.2)), f + V((0, -0.06, -0.42)), f + V((0, -0.05, -0.85 if prince else -0.62))], 0.14 if prince else 0.12, 0.012, FUR, 'hips', taper=0.35)
        bk = K.hit(m.btree, V((0, 3, m.HP.z + 0.1)), V((0, -1, 0)))[0] or V((0, 0.2, m.HP.z)); N.panel(m.bits, [bk + V((0, 0.03, 0)), bk + V((0, 0.09, -0.24)), bk + V((0, 0.07, -0.5))], 0.13, 0.012, FUR, 'hips', taper=0.3)
    if prince:       # his axe, two-bladed and scrolled, on a bound haft
        hl = m.staff(-0.25, 0.75, 0.024, LEATHER); m.blade(hl, [(-0.05, 0.05, 0.5), (0.03, 0.2, 0.56), (0.05, 0.27, 0.68), (0.03, 0.2, 0.8), (-0.05, 0.05, 0.84)], METAL); m.blade(hl, [(-0.05, 0.05, 0.54), (-0.15, -0.03, 0.6), (-0.2, -0.05, 0.68), (-0.15, -0.03, 0.76), (-0.05, 0.05, 0.8)], METAL); m.blade(hl, [(-0.04, 0.04, 0.82), (-0.03, 0.03, 0.9), (0, 0, 1.0)], METAL)
    elif mage:
        hl = m.staff(-0.85, 0.95, 0.024, LEATHER, wob=0.004); d = hl(0, 1, 0) - hl(0, 0, 0)
        for k in range(4): a = math.tau * k / 4; tg(hl(0.02 * math.cos(a), 0.9, 0.02 * math.sin(a)), d * 0.7 + (hl(math.cos(a), 0, math.sin(a)) - hl(0, 0, 0)) * 0.8, 0.3, 0.036, METAL, 'hand.r', bend=d, bendk=1.8)
        m.ball(hl(0, 1.1, 0), 0.085, GLOW, 'hand.r', g=1)
        for k in range(5): a = math.tau * k / 5; tg(hl(0, 1.12, 0), d + (hl(math.cos(a), 0, math.sin(a)) - hl(0, 0, 0)) * 0.6, 0.3, 0.05, GLOW, 'hand.r', bend=d, bendk=0.9, rings=5)
    else:
        for s, x in SIDES:
            hl = m.staff(-0.1, 0.1, 0.024, LEATHER, x); m.blade(hl, [(-0.03, 0.05, 0.1), (-0.06, 0.09, 0.2), (-0.02, 0.15, 0.36), (0.08, 0.2, 0.5), (0.22, 0.23, 0.6)], GLOW, x); m.blade(hl, [(-0.03, 0.05, -0.1), (-0.05, 0.08, -0.18), (0.0, 0.1, -0.28), (0.09, 0.1, -0.36)], GLOW, x)
    wrap, pl = ((rgb(20, 26, 48), rgb(64, 78, 112), rgb(118, 136, 168)), (rgb(26, 34, 66), rgb(108, 134, 176))) if not mage else ((rgb(34, 22, 34), rgb(92, 70, 88), rgb(148, 122, 136)), (rgb(56, 12, 22), rgb(158, 44, 54)))
    if prince: wrap, pl = (rgb(60, 84, 92), rgb(150, 178, 182), rgb(222, 236, 232)), (rgb(110, 132, 122), rgb(240, 250, 244))
    def paint(b):
        light = mix(rgb(84, 34, 190), rgb(200, 150, 255), ss(0.2, 0.75, b.noise(5.0)) * 0.7 + 0.3 * ss(-0.5, 0.8, b.up)) if not mage else mix(rgb(24, 80, 200), rgb(140, 210, 255), ss(0.2, 0.75, b.noise(5.0)) * 0.7 + 0.3 * ss(-0.5, 0.8, b.up))
        if prince: light = mix(rgb(60, 176, 214), rgb(214, 250, 255), ss(0.2, 0.75, b.noise(5.0)) * 0.7 + 0.3 * ss(-0.5, 0.8, b.up))
        cl = b.hide(*wrap, 9.0) * (0.85 + 0.2 * b.strands(14.0, 5, (0.2, 0.2, 1), 40)) * b.occ; plate = b.metal(*pl); plate = mix(plate, rgb(214, 180, 104), ss(0.86, 0.96, b.g) * 0.7) if not prince else mix(plate, rgb(112, 124, 96) * b.occ, ss(0.35, 0.55, np.sin(b.noise(4.0, 2, 4) * 34)) * 0.7)
        kilt = b.hide(rgb(48, 16, 66), rgb(118, 48, 140), rgb(176, 96, 190), 7.0) * b.occ if not mage else b.hide(rgb(24, 16, 22), rgb(70, 52, 66), rgb(118, 92, 104), 7.0) * b.occ; kilt = mix(kilt, rgb(206, 166, 90), ss(0.035, 0.02, np.abs(b.g - 0.08)))
        if prince: kilt = b.hide(rgb(30, 60, 66), rgb(86, 132, 136), rgb(150, 190, 188), 7.0) * b.occ
        fire = mix(rgb(255, 120, 40), rgb(255, 230, 150), b.g) if not mage else mix(rgb(80, 180, 255), rgb(220, 250, 255), b.g)
        return b.layer(light, ((CLOTH, cl), (METAL, plate), (FUR, kilt), (LEATHER, b.metal(rgb(40, 34, 50), rgb(120, 112, 136))), (GLOW, fire * one(b))))
    m.paint(FORM, paint, glow=[1, LEGS, HEAD, GLOW], strength=0.55)


def broken(seer, robe=False, drudge=False):      # (drudge: a naga's slave, bare to the waist: a leather collar, great banded bracers, short breeches)
    m = stand('broken', 'Broken')
    def sculpt(hb):
        hb(0, 0.03, 0.05, 0.165, 0.95, 1.1, 1.05); hb(0, -0.06, -0.08, 0.12, 1.0, 1.0, 1.0); hb(0, -0.18, 0.0, 0.03, 0.9, 1, 1.8); hb(0, -0.12, 0.15, 0.09, 1.1, 0.7, 1.2)
        for s in (1, -1): hb(0.065 * s, -0.16, 0.055, 0.042, 1.5, 0.9, 0.6, rot=rot((0, 1, 0), 0.25 * s)); hb(0.1 * s, -0.11, -0.05, 0.05); hb(0.07 * s, -0.19, 0.01, 0.033, neg=True, stiff=3)
    m.head((0, -0.1, 0.15), sculpt, 1.1); hp, tg, HC = m.hp, m.tg, m.HC
    m.eyes(0.07, 0.012, (0.026, 0.014, 0.016), -0.2)
    for s in (1, -1):
        tg(hp(0.16 * s, 0.03, 0.02), (1 * s, 0.35, 0.15), 0.22, 0.045, HEAD, flat=0.4, bend=V((0, 0.3, -0.5)), bendk=0.6)          # the ears
        for i, (x, y, L) in enumerate(((0.045, -0.13, 0.3), (0.095, -0.09, 0.36), (0.135, -0.03, 0.3))): tg(hp(x * s, y, -0.13), (0.12 * s, -0.25, -1), L, 0.036, FIN, bend=V((0.2 * s, -0.4, 0.2)), bendk=0.9, rings=8, profile=lambda t: 1 - 0.7 * t)      # feelers for a beard
        for k in range(3): tg(hp((0.05 + 0.02 * k) * s, -0.14 + 0.06 * k, 0.15 + 0.02 * k), (0.15 * s, 0.3, 1), 0.07, 0.035, HEAD, rings=4)         # the brow's knobs
    for k in range(5): p = K.hit(m.btree, m.HD.lerp(m.SP, k / 4.5) + V((0, 3, 1.0)), V((0, -3, -1.0)))[0]; p and tg(p, (0, 0.6, 1), 0.12, 0.05, HEAD, 'chest' if k < 3 else 'spine', rings=4)
    a = K.hit(m.btree, V((0, 3, m.HP.z + 0.05)), V((0, -1, 0)))[0]; a and tg(a - V((0, 0.06, 0)), (0, 0.6, -1), 0.5, 0.075, HEAD, 'hips', bend=V((0, 0.8, 0)), bendk=0.7, rings=8)
    for s, x in SIDES:
        f = bh(f'foot.{x}')
        for t in (1, -1): m.ball((f.x + 0.052 * t, f.y - 0.2, 0.06), (0.062, 0.13, 0.075), CLAW, f'toes.{x}', g=0.5, seg=9, rings=6)
        if robe: m.cuff(f'upperarm.{x}', 0.05, 1.0, 0.04, 0.06, FUR); m.cuff(f'lowerarm.{x}', -0.05, 0.9, 0.05, 0.15, FUR); c, d, r_ = m.on(f'lowerarm.{x}', 0.88); ring(m.bits, c, d, r_ + 0.13, 0.07, 0.025, METAL, f'lowerarm.{x}')
        elif drudge:
            m.cuff(f'lowerarm.{x}', 0.3, 1.0, 0.035, 0.085, LEATHER, th=0.03, sides=14)
            for t, o_ in ((0.32, 0.05), (0.62, 0.075), (0.97, 0.105)): c, d, r_ = m.on(f'lowerarm.{x}', t); ring(m.bits, c, d, r_ + o_, 0.05, 0.022, METAL, f'lowerarm.{x}', sides=14); [m.ball(c + V((0, math.cos(a), math.sin(a))) * (r_ + o_ + 0.02), 0.018, FIN, f'lowerarm.{x}', seg=5, rings=4) for a in np.linspace(0, 5.5, 7)] if t != 0.62 else None
            m.cuff(f'upperleg.{x}', 0.05, 0.6, 0.02, 0.025, FUR, sides=14); c, d, r_ = m.on(f'upperleg.{x}', 0.6); ring(m.bits, c, d, r_ + 0.03, 0.045, 0.02, METAL, f'upperleg.{x}', sides=14); m.cuff(f'lowerleg.{x}', 0.3, 0.95, 0.03, 0.045, FUR, sides=13); c, d, r_ = m.on(f'lowerleg.{x}', 0.3); ring(m.bits, c, d, r_ + 0.03, 0.05, 0.02, METAL, f'lowerleg.{x}', sides=13)
        elif seer:
            for t in (0.25, 0.45, 0.65, 0.85): c, d, r = m.on(f'lowerarm.{x}', t); ring(m.bits, c, d + V((0, 0.12, 0.1)), r - 0.008, 0.055, 0.02, LEATHER, f'lowerarm.{x}')
            m.cuff(f'upperarm.{x}', 0.5, 0.66, 0.018, 0.018, METAL)
        else:
            m.cuff(f'lowerarm.{x}', 0.12, 0.98, 0.07, 0.035, METAL, wob=lambda a, t: 1 + (0.06 if t in (0, 1, 4) else 0) * math.sin(a * 3)); m.cuff(f'lowerarm.{x}', 0.05, 0.2, 0.1, 0.085, BONE)
            m.cuff(f'lowerleg.{x}', 0.1, 0.8, 0.06, 0.03, METAL); m.ball(bh(f'lowerleg.{x}') + V((0, -0.17, 0.0)), (0.09, 0.06, 0.12), METAL, f'lowerleg.{x}', g=0.9)
            m.cuff(f'upperleg.{x}', 0.35, 0.85, 0.03, 0.03, LEATHER)
    m.belt(0.1, 0.11, METAL if robe or drudge else LEATHER, th=0.045); f = m.front(0, m.HP.z + 0.1) or m.HP; drudge or m.ball(f + V((0, -0.05, 0)), (0.085, 0.035, 0.07), METAL, 'hips', g=0.9)
    if robe: m.skirt(m.HP.z + 0.12, 0.42, 0.31, 0.44, FUR, wave=0.04, folds=8, rows=5, gap=0.55)
    if seer:
        m.skirt(m.HP.z + 0.1, 0.12 if robe else bh('lowerleg.l').z - 0.02, 0.27, 0.38, CLOTH, wave=0.09, folds=6, rows=4)
        K.lathe(m.bits, hp(0, 0.0, -0.15), V((0, 0.12, 1)), [(0, 0.225), (0.06, 0.24), (0.15, 0.215), (0.25, 0.2), (0.33, 0.14), (0.38, 0.03)], CLOTH, 'head', sides=18)
        face = lambda f: (c := sum((V(m.bits.verts[i]) for i in f), V((0, 0, 0))) / len(f)) and c.y < HC.y - 0.07 and abs(c.x) < 0.2 and c.z < HC.z + 0.17 and m.bits.pid[f[0]] == CLOTH and m.bits.bone[f[0]] == 'head'
        m.bits.faces = [f for f in m.bits.faces if not face(f)]       # (cut open for the face)
        for k in range(12): a = math.tau * k / 12; q = V((math.sin(a), -math.cos(a), 0)); tg(m.HD + V((q.x * 0.2, q.y * 0.18, 0.02)), (q.x, q.y * 0.9, -0.7), 0.27, 0.095, CLOTH, 'chest', flat=0.3, rings=5, bend=V((0, 0, -1)), bendk=0.8, profile=lambda t: 1 - t ** 4)
        if robe: hl = m.staff(-0.1, 0.1, 0.03, BONE); tg(hl(0, 0.08, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.3, 0.08, BONE, 'hand.r', sides=5, rings=4, profile=lambda t: 0.8 + 0.5 * t - 1.25 * t ** 2.5)
        else: hl = m.staff(-0.8, 1.0, 0.03, LEATHER, wob=0.01, rows=6)
        d = hl(0, 1, 0) - hl(0, 0, 0)
        for k in range(0 if robe else 3): a = math.tau * k / 3; tg(hl(0.02 * math.cos(a), 0.95, 0.02 * math.sin(a)), d * 0.6 + (hl(math.cos(a), 0, math.sin(a)) - hl(0, 0, 0)), 0.36, 0.036, BONE, 'hand.r', bend=d, bendk=2.0)
        for k, (L, w, q) in enumerate(() if robe else ((0.34, 0.06, 0), (0.22, 0.045, 0.3), (0.2, 0.04, -0.3))): tg(hl(0.05 * q, 1.02, 0.03 * k), d + (hl(q, 0, 0.2 * k) - hl(0, 0, 0)), L, w, GLOW, 'hand.r', sides=5, rings=4, profile=lambda t: 0.8 + 0.5 * t - 1.25 * t ** 2.5)
    elif drudge:      # the collar: stiff leather lying on the shoulders, its front cut to a point, a dark edge to it
        for s in (1, -1): p_ = m.front(0.1 * s, m.CH.z + 0.1) or m.CH; m.ball(p_ + V((0, -0.03, 0)), 0.02, METAL, 'chest')
    else:
        for sgn in (1, -1): N.panel(m.bits, [V((0, 0, 0)) + (m.front(0.0, z) if sgn > 0 else (K.hit(m.btree, V((0, 4, z)), V((0, -1, 0)))[0] or V((0, 0.2, z)))) + V((0.0, -0.02 * sgn, 0)) for z in (m.CH.z + 0.12, m.CH.z - 0.08, m.SP.z + 0.1, m.SP.z)], 0.055, 0.012, LEATHER, ['chest', 'chest', 'spine', 'spine'])
        for s, x in SIDES: m.shell(s, x, (0.02, 0, 0.05), (0.25, 0.27, 0.15), METAL, 0.35, 0.85); m.shell(s, x, (0.15, 0, 0.0), (0.2, 0.24, 0.13), METAL, 0.8, 0.55)
        hl = m.staff(-0.22, 0.42, 0.03, LEATHER); m.blade(hl, [(-0.05, 0.1, 0.3), (-0.05, 0.25, 0.36), (-0.03, 0.2, 0.5), (-0.03, 0.27, 0.62), (0.0, 0.2, 0.78), (0.06, 0.1, 0.92)], METAL, th=0.028)
    def paint(b):
        sk = b.hide(rgb(48, 40, 84), rgb(122, 110, 170), rgb(180, 172, 216), 5.0) * b.occ
        if drudge: lim = ss(0.0, 0.5, b.ax - 0.35) * 0.8 + ss(m.HP.z + 0.1, m.HP.z - 0.35, b.z); sk = mix(b.hide(rgb(120, 84, 140), rgb(196, 160, 210), rgb(240, 214, 244), 3.0) * 0.25 + rgb(206, 170, 218) * 0.75, b.hide(rgb(54, 22, 84), rgb(122, 72, 156), rgb(176, 126, 204), 3.0) * 0.4 + rgb(122, 72, 156) * 0.6, np.clip(lim, 0, 1)) * b.occ; e_ = m.CH.z - 0.2 + b.ax * 1.0 + 0.012 * np.sign(np.sin(b.x * 60)); top = ss(0.44, 0.4, b.ax) * (b.z < m.HC.z + 0.15) * ss(0.25, 0.28, np.sqrt((b.x - m.HC.x) ** 2 + (b.y - m.HC.y) ** 2 + (b.z - m.HC.z - 0.02) ** 2)); sk = mix(sk, rgb(40, 16, 18), ss(e_ - 0.03, e_, b.z) * top); sk = mix(sk, b.hide(rgb(50, 22, 22), rgb(104, 58, 54), rgb(150, 98, 88), 6.0) * b.occ, ss(e_ + 0.015, e_ + 0.03, b.z) * top)
        sk = mix(sk, rgb(78, 66, 124), ss(0.55, 0.7, b.noise(12.0, 2, 6)) * 0.4)
        sk = mix(sk, rgb(70, 60, 116), (N.line(b.x, 0.01) + N.line(np.mod(b.z - m.HP.z, 0.12) - 0.06, 0.008) * ss(0.14, 0.08, b.ax)) * ss(0.0, 0.5, b.front) * ss(m.CH.z + 0.1, m.CH.z, b.z) * (b.pid == 1)[..., None] * 0.6)
        lea = b.hide(rgb(36, 24, 20), rgb(98, 68, 48), rgb(150, 110, 78), 7.0) * b.occ; steel = b.metal(rgb(48, 50, 66), rgb(170, 174, 192)); pants = b.hide(rgb(22, 22, 34), rgb(64, 64, 88), rgb(108, 106, 132), 7.0) * b.occ
        cloth = b.hide(rgb(62, 40, 26), rgb(146, 104, 66), rgb(200, 156, 104), 6.0) * b.occ; cloth = mix(cloth, rgb(48, 60, 110), ss(0.05, 0.03, np.abs(b.g - 0.16)) * 0.8)
        if drudge: lea = b.hide(rgb(28, 18, 14), rgb(70, 48, 36), rgb(118, 86, 62), 6.0) * b.occ; steel = b.metal(rgb(48, 38, 30), rgb(156, 134, 104)); pants = sk
        if robe: cloth = b.hide(rgb(16, 66, 104), rgb(48, 142, 184), rgb(120, 206, 230), 5.0) * b.occ; steel = b.hide(rgb(60, 130, 150), rgb(150, 224, 230), rgb(226, 252, 250)) * b.occ
        coat = b.hide(rgb(16, 30, 92), rgb(40, 84, 168), rgb(96, 150, 220), 5.0) * b.occ
        hd = mix(sk, rgb(30, 22, 56), np.exp(-(((b.ax - 0.077) / 0.045) ** 2 + ((b.z - HC.z - 0.013) / 0.03) ** 2)) * ss(0.1, 0.5, b.front) * 0.85)
        if drudge: coat = b.hide(rgb(18, 14, 28), rgb(58, 48, 74), rgb(104, 92, 120), 6.0) * b.occ
        if drudge: pants = np.where(b.z > m.HP.z - 0.2, coat, sk)
        out = b.layer(np.where(b.z < m.HP.z + 0.08, pants, np.where(b.ax < 0.13, cloth, coat) if robe else sk), ((FUR, coat), (LEGS, np.where(b.z > bh('lowerleg.l').z, cloth / np.maximum(b.occ, 0.05) if seer else pants, sk)), (HEAD, hd), (FIN, mix(sk, rgb(160, 150, 206), b.g)), (METAL, steel), (LEATHER, lea), (CLOTH, cloth), (BONE, b.horn(rgb(120, 40, 30), rgb(186, 70, 46), rgb(230, 130, 80)) if not seer else b.horn(rgb(90, 70, 50), rgb(190, 170, 130), rgb(240, 226, 190))), (CLAW, b.horn(rgb(40, 34, 44), rgb(84, 74, 90), rgb(120, 110, 126))), (GLOW, mix(rgb(210, 80, 255), rgb(255, 200, 255), b.g) * one(b)), (EYE, rgb(140, 220, 255) * one(b))))
        return out
    m.paint(FORM, paint, glow=[EYE, GLOW])


def ganarg():
    m = Man(KK, OUT, 'Ganarg', leg=0.95, sh=0.29, arm=1.35, w=1.0, ak=0.95, lk=0.95, hk=1.15, fk=1.25, bend={'spine': 14, 'chest': 22, 'head': -24}, belly=1.05, hump=1.0, fingers=3, wide=1.2)
    def sculpt(hb): hb(0, 0.02, 0.05, 0.16, 1, 1.05, 1.05); hb(0, -0.07, -0.05, 0.11, 1, 1, 1.0); hb(0, -0.17, -0.02, 0.04, 0.8, 1, 1.3)
    m.head((0, -0.09, 0.14), sculpt, 1.1); hp, tg, HC = m.hp, m.tg, m.HC
    m.eyes(0.055, 0.03, (0.024, 0.014, 0.018))
    # the hood: a shell round the head, open at the face, its long lappets down the chest
    p = Part('hood'); n, rows = 22, 7; vs, gs, fs = [], [], []
    for off in (0.0, 0.022):
        for i in range(rows):
            t = i / (rows - 1)
            for k in range(n + 1):
                open_ = 0.62 * ss(0.12, 0.45, t); a = open_ + (math.tau - 2 * open_) * k / n; r = (0.225 + off) * math.sin(min(math.pi * 0.62, 0.12 + t * 1.9)) * (1.0 + 0.16 * t); z = 0.235 + off - 0.5 * t ** 1.35
                vs.append(hp(math.sin(a) * r, 0.02 - math.cos(a) * r * 1.12 - 0.045 * (1 - abs(math.sin(a / 2))) * ss(0, 0.3, t), z)); gs.append(1 - t)
    o0 = rows * (n + 1)
    for i in range(rows - 1):
        for k in range(n): a, b = i * (n + 1) + k, (i + 1) * (n + 1) + k; fs += [(a, b, b + 1, a + 1), (o0 + a, o0 + a + 1, o0 + b + 1, o0 + b)]
        for k in (0, n): a, b = i * (n + 1) + k, (i + 1) * (n + 1) + k; fs.append((a, b, o0 + b, o0 + a))
    for k in range(n): a = (rows - 1) * (n + 1) + k; fs.append((a, a + 1, o0 + a + 1, o0 + a))
    p.add(vs, fs, CLOTH, gs, 'head'); m.extra.append(p.build()); tg(hp(0, 0.08, 0.2), (0, 1, 0.35), 0.26, 0.1, CLOTH, bend=V((0, 0, -1)), bendk=1.3, g0=0.7, g1=0.4)
    for s in (1, -1):
        for k, x in enumerate((0.11, 0.17)): tg(hp(x * s, -0.17 + 0.05 * k, -0.17), (0.05 * s, -0.25, -1), 0.42 - 0.08 * k, 0.05, CLOTH, 'chest', flat=0.35, bend=V((0, 0.35, -1)), bendk=0.4, profile=lambda t: 1 - 0.8 * t ** 2, g0=0.3, g1=0)
    # the sack on his back, the apron, the belt
    b_ = K.hit(m.btree, m.CH + V((0, 3, 0.9)), V((0, -3, -0.9)))[0] or m.CH; m.ball(b_ + V((0, 0.05, 0.05)), (0.23, 0.17, 0.2), CLOTH, 'chest', rot((1, 0, 0), -0.5), 0.5, 14, 9)
    m.belt(0.12, 0.09, LEATHER, th=0.04); f = m.front(0, m.HP.z + 0.1) or m.HP
    N.panel(m.bits, [f + V((0, -0.04, 0.02)), f + V((0, -0.07, -0.1)), f + V((0, -0.03, -0.24)), f + V((0, 0.02, -0.34))], 0.17, 0.014, CLOTH, 'hips', taper=0.2)
    # the hammer hand and the claw arm of metal and fel light
    m.cuff('lowerarm.r', 0.2, 0.92, 0.03, 0.03, LEATHER)
    c0, d, r0 = m.on('upperarm.l', 0.7); m.cuff('upperarm.l', 0.55, 0.98, 0.05, 0.06, METAL); m.cuff('lowerarm.l', 0.0, 0.5, 0.09, 0.1, METAL); m.cuff('lowerarm.l', 0.5, 0.62, 0.05, 0.05, GLOW); m.cuff('lowerarm.l', 0.62, 1.0, 0.1, 0.07, METAL); m.cuff('lowerarm.l', 0.28, 0.34, 0.115, 0.115, GLOW)
    h, e = bh('hand.l'), bt('hand.l'); m.ball(h.lerp(e, 0.4), (0.13, 0.15, 0.11), METAL, 'hand.l', g=0.6)
    for dy, dz, L in ((-0.11, 0.03, 0.4), (0.0, 0.05, 0.48), (0.11, 0.03, 0.4), (-0.03, -0.09, 0.3)): tg(e + V((-0.02, dy, dz)), (1, dy * 3, 0.35 if dz > 0 else -0.6), L, 0.07, METAL, 'hand.l', bend=V((0, 0, -1 if dz > 0 else 1)), bendk=1.3, flat=0.7, sides=5)
    for k in range(3): cc, _, rr = m.on('lowerarm.l', 0.1 + 0.28 * k); tg(cc + V((0, 0.03, rr + 0.06)), (-0.3, 0.3, 1), 0.2, 0.05, METAL, 'lowerarm.l', flat=0.6, bend=V((-1, 0, 0)), bendk=0.5)
    hl = m.staff(-0.2, 0.5, 0.026, LEATHER); d = hl(1, 0, 0) - hl(0, 0, 0); K.lathe(m.bits, hl(-0.19, 0.5, 0), d, [(0, 0.0), (0, 0.075), (0.09, 0.085), (0.1, 0.06), (0.28, 0.06), (0.29, 0.085), (0.38, 0.075), (0.38, 0.0)], METAL, 'hand.r', sides=8)
    def paint(b):
        sk = b.hide(rgb(84, 38, 36), rgb(178, 100, 84), rgb(224, 160, 128), 6.0) * b.occ; cl = b.hide(rgb(92, 76, 48), rgb(188, 166, 118), rgb(232, 216, 168), 6.0) * b.occ * (0.97 + 0.05 * b.strands(5.0, 5)); lea = b.hide(rgb(34, 24, 18), rgb(92, 66, 46), rgb(140, 106, 74)) * b.occ
        st = b.metal(rgb(44, 34, 62), rgb(142, 126, 168)); st = mix(st, rgb(110, 240, 80), ss(0.6, 0.75, b.noise(9.0, 2, 4)) * 0.0)
        hd = mix(sk * 0.75, rgb(28, 12, 14), np.exp(-(((b.ax - 0.06) / 0.045) ** 2 + ((b.z - HC.z - 0.033) / 0.035) ** 2)) * 0.8); low = b.z < m.HP.z + 0.1
        return b.layer(np.where(low, cl, sk), ((LEGS, np.where(b.z > bh('lowerleg.l').z + 0.02, lea, sk)), (HEAD, hd), (CLOTH, cl), (LEATHER, lea), (METAL, st), (GLOW, rgb(120, 255, 70) * one(b)), (EYE, rgb(150, 255, 90) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW])


FORMS = {'arakkoa': lambda: arakkoa(False), 'arakkoamage': lambda: arakkoa(True), 'shaffar': lambda: ethereal(False, True), 'ethereal': lambda: ethereal(False), 'etherealcaster': lambda: ethereal(True), 'broken': lambda: broken(False), 'brokenseer': lambda: broken(True), 'dreghooddrudge': lambda: broken(False, drudge=True), 'folk_nobundo_broken': lambda: broken(True, True), 'ganarg': ganarg}
if __name__ == '__main__': FORMS[FORM]()
