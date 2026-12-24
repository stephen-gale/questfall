# Naxxramas's constructs: what its surgeons sewed together (KayKit's Barbarian rig, outkit.py, northhalls.py and corefolk.py):
#
#   patchwerk   a hill of stitched flesh: a flat bald head sunk between vast shoulders, a third arm behind the left with a hook, one great
#               hand hung with chains, a cleaver, the belly laid open. Coats: golem (green, risen of slime), retcher (blue).
#   grobbulus   a pale fat man rebuilt with pumps: a hose from his mask to his chest, a syringe for a right arm, an orange iron fist for
#               the left, green glass in shoulder and side, steel trunks and boots.
#   feugen      a hunched white hulk with a skull's face in a black ruff, bone knobs on the shoulders, long clawed hands, bandaged shins.
#               Coats: stalagg (tawny), monstrosity (pink).
#   thaddius    a giant sewn from the best parts: sallow stitched chest, grey beard, red crest, a spined red pauldron on one shoulder,
#               bolts at the neck, spined gauntlets, brown leather trunks.
#
#   python scripts/blender/naxxflesh.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png, the coats as <form>-<coat>_texture.png. (Briefs: models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_form = sys.argv[-1]
from corefolk import *
from corefolk import curve_, FORMS as _F, block
_F.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f


def seam(m, pts, bone, pid=FUR, r=0.014, n=9, tree=None):
    """A sewn cut across the skin through (angle, height) points, a staple over it at every step."""
    P = []
    for i in range(n):
        t = i / (n - 1) * (len(pts) - 1); k = min(int(t), len(pts) - 2); a, z = (pts[k][j] + (pts[k + 1][j] - pts[k][j]) * (t - k) for j in (0, 1)); p, q = m.at(a, z, tree); p and P.append((p, q))
    if len(P) < 3: return print('SEAM missed', pts)
    pipe(m, [p for p, q in P], lambda t: r, pid, bone, sides=5, g=0.1)
    for i in range(1, len(P) - 1): (p, q), d = P[i], (P[i + 1][0] - P[i - 1][0]).normalized(); w = d.cross(q).normalized() * r * 3.4; pipe(m, [p - w - q * r, p + q * r * 0.9, p + w - q * r], lambda t: r * 0.75, pid, bone, sides=4, g=0.9)
def links(m, P, bone, r=0.05, pid=METAL):
    """A chain along the points P, each link turned a quarter on from the last."""
    P = [V(p) for p in P]; L = sum((b - a).length for a, b in zip(P, P[1:])); n = max(3, int(L / (r * 1.75)))
    for i in range(n):
        c, d = curve_(P, i / (n - 1)), (curve_(P, min(1, i / (n - 1) + 0.02)) - curve_(P, max(0, i / (n - 1) - 0.02))).normalized(); u = d.cross(V((0.3, 1, 0.2))).normalized(); u = u if i % 2 else d.cross(u); Q = [c + d * math.cos(a) * r * 1.25 + u * math.sin(a) * r * 0.75 for a in np.linspace(0, math.tau, 9)]; pipe(m, Q, lambda t: r * 0.3, pid, bone, sides=4, g=0.6)


@form
def patchwerk():
    m = Man(KK, OUT, 'Patchwerk', leg=2.0, sh=0.66, arm=1.75, w=1.5, ak=1.5, lk=1.75, hk=1.95, fk=1.9, bend={'spine': 4, 'chest': 14, 'head': -14}, wide=1.95, belly=2.0, hump=1.7, waist=1.35, fingers=3, toes=3, spine=1.25, body_ratio=0.07); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):      # a low flat skull, all jaw: a shelf of brow, no neck, thick lips drawn off the teeth
        hb(0, 0.05, 0.03, 0.14, 1.05, 1.1, 0.85); hb(0, -0.05, -0.04, 0.125, 1.15, 1.0, 0.85); hb(0, -0.115, 0.05, 0.05, 2.0, 0.8, 0.6); hb(0, -0.15, 0.0, 0.032, 1.2, 0.9, 0.9); hb(0, -0.1, -0.12, 0.09, 1.35, 1.05, 0.65); hb(0, -0.175, -0.07, 0.04, 2.2, 1.0, 0.5, neg=True)
        for s in (1, -1): hb(0.055 * s, -0.14, 0.025, 0.027, 1.2, 0.8, 0.7, neg=True); hb(0.1 * s, -0.05, -0.05, 0.06)
    m.head((0, -0.36, 0.1), sculpt, 1.5, ratio=0.18); hp = m.hp; m.eyes(0.055, 0.022, (0.022, 0.012, 0.013), -0.2); m.ball(hp(0, -0.13, -0.07), (0.115, 0.05, 0.035), MOUTH, 'head', g=0)
    for k in range(6): u = (k - 2.5) / 2.5; tg(hp(0.075 * u, -0.16 + 0.03 * u * u, -0.055), (0, -0.1, -1), 0.05, 0.02, BONE, rings=3); tg(hp(0.07 * u, -0.165 + 0.03 * u * u, -0.095), (0, -0.1, 1), 0.05, 0.02, BONE, rings=3)
    for s in (1, -1): m.ball(hp(0.15 * s, 0.03, 0.0), (0.03, 0.05, 0.07), HEAD, 'head')
    # the belly's gash: a red hollow, ribs hooked over it, the guts let down over the belt like a skirt of rope
    f = m.front(0, SP.z + 0.05) or SP; W, H = 0.4, 0.36; m.ball(f + V((0, 0.05, 0.02)), (W, 0.16, H), MOUTH, 'spine', g=0.1, seg=18, rings=10)
    for k in range(5):
        for s in (1, -1): z = f.z + 0.3 - 0.13 * k; p, q = m.at(s * (0.52 - 0.035 * k), z); p and tg(p, (-0.95 * s, -0.55, -0.1), 0.36, 0.055, BONE, 'spine', bend=V((-0.5 * s, 1.0, 0)), bendk=0.8, rings=6)
    for k in range(13):
        u = (k - 6) / 6; z = f.z - 0.06 + 0.1 * (k % 3); w = 0.09 * (1 if k % 2 else -1); P = [f + V((0.34 * u, 0.0, z - f.z)), f + V((0.36 * u + w, -0.15 - 0.04 * (k % 3), z - f.z - 0.13)), f + V((0.35 * u - w, -0.19, -0.3 - 0.04 * (k % 3))), f + V((0.36 * u + w * 0.7, -0.17, -0.48)), f + V((0.36 * u, -0.12, -0.6 - 0.1 * ((k * 2) % 3)))]
        pipe(m, [curve_(P, i / 11) for i in range(12)], lambda t: 0.05 - 0.018 * t, FIN, ['spine', 'spine', 'hips'], sides=7)
    m.belt(-0.02, 0.13, LEATHER, th=0.06); m.skirt(HP.z, HP.z - 0.5, 0.42, 0.52, CLOTH, wave=0.07, folds=9, legs=0.8, rows=4, gap=0.45)
    for a0, z0, a1, z1, b in ((0.3, CH.z + 0.25, 1.0, CH.z - 0.1, 'chest'), (-0.2, CH.z + 0.2, -0.95, CH.z - 0.15, 'chest'), (1.2, SP.z + 0.3, 1.0, SP.z - 0.25, 'spine'), (-1.2, SP.z + 0.3, -1.1, SP.z - 0.2, 'spine'), (2.4, CH.z + 0.1, 3.8, CH.z - 0.1, 'chest'), (2.8, SP.z + 0.2, 3.2, SP.z - 0.3, 'spine')): seam(m, [(a0, z0), (a1, z1)], b, n=9, r=0.017)
    # tusks of rib along the shoulders; the third arm, reared up behind the left one, a hook in its fist
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for k in range(3): c, d, r = m.on(f'upperarm.{x}', 0.15 + 0.28 * k); tg(c + V((0, 0.05, r * 0.7)), (0.4 * s, 0.35, 1), 0.2, 0.06, BONE, f'upperarm.{x}', rings=4)
        ring(m.bits, *m.on(f'upperarm.{x}', 0.95)[:2], m.on(f'upperarm.{x}', 0.95)[2] + 0.01, 0.06, 0.03, FUR, f'upperarm.{x}', sides=13)
        for t in (0.55, 0.78, 1.0) if x == 'r' else (0.75, 1.0): ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.02, 0.1, 0.055, METAL, f'lowerarm.{x}', sides=13, bulge=0.02)
        fo = bh(f'foot.{x}'); ring(m.bits, V((fo.x, fo.y, 0.42)), V((0.05 * s, 0.1, 1)), 0.27, 0.1, 0.045, LEATHER, f'lowerleg.{x}', sides=13)
    u = bh('upperarm.l') + V((-0.18, 0.3, 0.3)); P = [u + V((-0.1, -0.1, -0.15)), u + V((0.12, 0.12, 0.3)), u + V((0.34, 0.0, 0.62)), u + V((0.62, -0.2, 0.72))]; pipe(m, [curve_(P, i / 11) for i in range(12)], lambda t: 0.17 - 0.07 * t + 0.03 * math.sin(math.pi * 2 * t), BONE + 5, 'chest', sides=10, g=0.5); e = P[-1]; m.ball(e + V((0.06, -0.04, 0)), (0.12, 0.12, 0.11), BONE + 5, 'chest')
    pipe(m, [e + V((0.08, -0.06, -0.12)), e + V((0.08, -0.08, 0.2))], lambda t: 0.035, LEATHER, 'chest', sides=6); H_ = [e + V((0.08, -0.08, 0.16)), e + V((0.14, -0.1, 0.42)), e + V((0.38, -0.14, 0.56)), e + V((0.6, -0.16, 0.42)), e + V((0.6, -0.16, 0.2))]; pipe(m, [curve_(H_, i / 13) for i in range(14)], lambda t: 0.06 * (1 - 0.9 * t ** 2.5), METAL, 'chest', sides=6, flat=0.5)
    # chains hanging from the right wrist, a cleaver in the left hand
    h = bt('hand.r'); w_ = bh('hand.r'); [links(m, [w_ + V((0.03 * k, -0.12 * k, -0.1)), h + V((0.0, -0.16 * k, -0.35)), h + V((-0.1 * k, -0.2 * k, -0.85 - 0.12 * k))], 'hand.r', 0.075) for k in (-1, 0, 1)]
    hl = N.slot('l'); N.haft(m.bits, hl, -0.18, 0.4, 0.04, LEATHER, 'hand.l'); m.blade(hl, [(-0.1, 0.34, 0.3), (-0.14, 0.46, 0.42), (-0.12, 0.44, 0.95), (-0.12, 0.52, 1.12)], METAL, side='l', th=0.035)
    PAL = {'tan': ((84, 42, 34), (196, 132, 108), (244, 198, 166), (150, 82, 74)), 'golem': ((8, 44, 14), (42, 132, 44), (132, 214, 92), (24, 92, 60)), 'retcher': ((26, 28, 62), (86, 96, 152), (156, 170, 216), (64, 58, 112))}
    def paint(b, C=PAL['tan']):
        D, M, L, B2 = (rgb(*c) for c in C); g = C is PAL['golem']; sk = b.hide(D, M, L, 2.8) * b.occ; sk = mix(sk, B2 * b.occ, ss(0.52, 0.72, b.noise(2.0, 3, 5)) * 0.65); sk = muscle(b, m, sk, D * 0.8, 0.35); gut = mix(rgb(20, 70, 30), rgb(110, 200, 70), b.g) if g else mix(rgb(24, 44, 84), rgb(90, 150, 190), b.g) if C is PAL['retcher'] else mix(rgb(86, 14, 8), rgb(204, 78, 40), ss(-0.3, 0.8, b.up + b.front))
        gut = gut * (0.55 + 0.45 * b.occ); mt = b.metal(rgb(50, 40, 44), rgb(168, 152, 150)); mt = mix(mt, M * 0.5, 0.45 if g else 0.0)
        return b.layer(sk, ((LEGS, sk), (HEAD, sk), (BONE + 5, mix(sk, B2, 0.35)), (FIN, gut), (MOUTH, mix(D * 0.4, rgb(110, 10, 10), 0.0 if g else 0.5) * one(b)), (BONE, b.horn(D, mix(L, rgb(230, 214, 180), 0.6), rgb(250, 240, 214))), (FUR, rgb(38, 22, 24) * one(b)), (LEATHER, b.hide(rgb(34, 20, 16), rgb(98, 62, 44), rgb(150, 110, 82)) * b.occ), (CLOTH, b.hide(rgb(30, 14, 14), rgb(96, 44, 36), rgb(140, 84, 66), 5.0) * b.occ), (METAL, mt), (EYE, rgb(*((190, 255, 120) if g else (255, 214, 120))) * one(b))))
    def every(b): [K.save_tex(paint(b, PAL[c]), f'{OUT}/{FORM}-{c}_texture.png') for c in ('golem', 'retcher')]; return paint(b)
    m.paint(FORM, every, strength=0.4)


@form
def grobbulus():
    m = Man(KK, OUT, 'Grobbulus', leg=3.7, sh=0.5, arm=1.5, w=1.3, ak=1.15, lk=1.15, hk=0.5, fk=1.5, bend={'chest': 2, 'head': 6}, wide=1.6, belly=1.35, hump=0.5, waist=1.2, toes=0, spine=1.25, body_ratio=0.07); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0.03, 0.06, 0.145, 0.95, 1.05, 1.0); hb(0, -0.04, -0.05, 0.115, 1.05, 1.0, 1.0); hb(0, -0.11, 0.06, 0.045, 1.9, 0.8, 0.6); hb(0, -0.06, -0.12, 0.09, 1.2, 1.0, 0.7)
    m.head((0, -0.1, 0.12), sculpt, 1.2, ratio=0.18); hp = m.hp; m.eyes(0.055, 0.025, (0.02, 0.012, 0.012), 0.0)
    for s in (1, -1): m.ball(hp(0.138 * s, 0.03, 0.0), (0.03, 0.05, 0.07), HEAD, 'head')
    m.ball(hp(0, 0.03, 0.09), (0.225, 0.235, 0.2), HAIR, 'head', g=0.5, seg=16, rings=10); m.ball(hp(0, -0.13, -0.05), (0.13, 0.1, 0.12), LEATHER, 'head', g=0.6)
    # the hose: ribbed, from the mask down to a collar bolted in his breastbone
    a = hp(0, -0.18, -0.06); c = m.front(0, CH.z - 0.12) or CH; P = [a, a + V((0, -0.16, -0.1)), V((0.02, min(a.y, c.y) - 0.24, (a.z + c.z) / 2)), c + V((0, -0.16, 0.06)), c]; pipe(m, [curve_(P, i / 27) for i in range(28)], lambda t: 0.088 + 0.018 * math.cos(t * 27 * math.pi), LEATHER, ['head', 'head', 'chest', 'chest'], sides=10, g=0.5)
    ring(m.bits, c, V((0, -1, 0.1)), 0.08, 0.05, 0.05, METAL, 'chest', sides=12); ring(m.bits, a, V((0, -1, -0.4)), 0.08, 0.05, 0.035, METAL, 'head', sides=12)
    # the strap round his ribs with its screws; steel trunks
    m.band(SP.z + 0.2, 0.17, METAL, 'spine', th=0.03, most=0.75); [(lambda pq: m.ball(pq[0] + pq[1] * 0.02, (0.075, 0.035, 0.075), METAL, 'spine', g=0.95))(m.at(q, SP.z + 0.2)) for q in (0.42, -0.42) if m.at(q, SP.z + 0.2)[0]]
    m.belt(0.02, 0.16, METAL, th=0.05); # green glass let into the left shoulder and side
    u = bh('upperarm.l'); [(m.ball(p, r, GLOW, b, g=0.8), ring(m.bits, p + V(n) * 0.02, V(n), max(r) * 0.8, 0.04, 0.03, METAL, b, sides=11)) for p, r, n, b in ((u + V((-0.08, -0.1, 0.27)), (0.17, 0.15, 0.13), (0.1, -0.3, 1), 'chest'), (u + V((0.22, -0.04, 0.2)), (0.13, 0.13, 0.12), (0.5, 0, 1), 'upperarm.l'), (u + V((-0.2, -0.33, -0.12)), (0.09, 0.07, 0.13), (0, -1, 0), 'chest'))]
    for k in range(3): (lambda pq: pq[0] and (m.ball(pq[0], (0.09, 0.09, 0.12), GLOW, 'spine', g=0.8), pipe(m, [pq[0] + V((0, 0, 0.12)), pq[0] + pq[1] * 0.14, pq[0] + V((0, 0, -0.14))], lambda t: 0.035, LEATHER, 'spine')))(m.at(1.05 + 0.14 * k, SP.z + 0.42 - 0.24 * k))
    for a0, z0, a1, z1 in ((-0.25, CH.z + 0.22, -1.0, CH.z + 0.05), (-0.9, SP.z + 0.05, -0.15, SP.z - 0.05), (2.6, CH.z, 3.7, CH.z)): seam(m, [(a0, z0), (a1, z1)], 'chest' if z0 > SP.z + 0.3 else 'spine')
    # the syringe: a steel cuff, a glass of slime, a long needle
    c, d, r = m.on('lowerarm.r', 0.35); e = bt('hand.r'); L = lambda t: c + d * t; K.lathe(m.bits, c, d, [(0, r + 0.02), (0, r + 0.1), (0.13, r + 0.13), (0.15, r + 0.08), (0.3, r + 0.1), (0.32, r + 0.02)], METAL, 'lowerarm.r', sides=14); K.lathe(m.bits, L(0.3), d, [(0, 0.17), (0.08, 0.2), (0.5, 0.2), (0.62, 0.13)], GLOW, 'lowerarm.r', sides=14); K.lathe(m.bits, L(0.88), d, [(0, 0.15), (0.04, 0.17), (0.12, 0.12), (0.16, 0.06), (0.2, 0.05)], CLOTH, 'lowerarm.r', sides=12); tg(L(1.05), d, 0.75, 0.042, METAL, 'lowerarm.r', rings=4, profile=lambda t: 1 - 0.6 * t)
    # the fist: an orange drum and three square fingers of iron
    c, d, r = m.on('lowerarm.l', 0.2); L = lambda t: c + d * t; K.lathe(m.bits, c, d, [(0, r + 0.02), (0, r + 0.07), (0.1, r + 0.1), (0.12, r + 0.14), (0.42, r + 0.16), (0.44, r + 0.06)], CLAW, 'lowerarm.l', sides=14); ring(m.bits, L(0.06), d, r + 0.05, 0.1, 0.06, METAL, 'lowerarm.l', sides=14); e = L(0.62); m.ball(e, (0.2, 0.2, 0.18), CLAW, 'lowerarm.l', g=0.7, seg=10, rings=7)
    for k in range(3): q = V((0, 0.17 * (k - 1), 0)); pipe(m, [e + q + d * 0.08, e + q * 1.15 + d * 0.34, e + q * 1.1 + d * 0.4 + V((0, 0, -0.24)), e + q + d * 0.2 + V((0, 0, -0.32))], lambda t: 0.1, CLAW, 'lowerarm.l', sides=4, g=0.6)
    pipe(m, [e + V((0, -0.16, -0.06)), e + d * 0.15 + V((0, -0.34, -0.1)), e + d * 0.36 + V((0, -0.24, -0.2))], lambda t: 0.09, CLAW, 'lowerarm.l', sides=4, g=0.6); [m.ball(L(0.27) + V((0, math.cos(q) * (r + 0.15), math.sin(q) * (r + 0.15))), 0.045, METAL, 'lowerarm.l', g=0.9, seg=8, rings=5) for q in (2.6, 1.6, 4.2)]
    for s, x in SIDES:
        m.cuff(f'upperleg.{x}', 0.45, 0.75, 0.05, 0.05, METAL, th=0.06, sides=14); m.cuff(f'lowerleg.{x}', 0.0, 0.42, 0.05, 0.05, METAL, th=0.05, sides=14); m.cuff(f'lowerleg.{x}', 0.48, 0.92, 0.07, 0.08, CLAW, th=0.05, sides=14); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.07, 0.05, 0.03, METAL, f'lowerleg.{x}', sides=14) for t in (0.45, 0.95)]
        f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.18, 0.13), (0.22, 0.38, 0.17), METAL, f'toes.{x}', g=0.55, seg=14); m.ball((f.x, f.y - 0.02, 0.24), (0.2, 0.2, 0.2), METAL, f'foot.{x}', g=0.45); [m.ball((f.x + 0.09 * q, f.y - 0.3, 0.27), 0.035, METAL, f'toes.{x}', g=1, seg=7, rings=4) for q in (-1, 1)]
    def paint(b):
        sk = b.hide(rgb(140, 78, 78), rgb(236, 188, 172), rgb(255, 232, 216), 2.6) * b.occ; sk = mix(sk, rgb(206, 120, 112) * b.occ, ss(0.55, 0.78, b.noise(2.4, 3, 7)) * 0.5); sk = muscle(b, m, sk, rgb(170, 100, 92), 0.3); st = b.metal(rgb(52, 52, 58), rgb(168, 168, 166)); st = mix(st, rgb(110, 74, 50) * b.occ, ss(0.58, 0.8, b.noise(4.0, 3, 9)) * 0.45); og = b.metal(rgb(112, 52, 10), rgb(246, 164, 44)); og = mix(og, rgb(86, 50, 28) * b.occ, ss(0.56, 0.76, b.noise(4.5, 3, 4)) * 0.6)
        gl = mix(rgb(26, 150, 10), rgb(176, 255, 60), ss(-0.3, 0.7, b.up + 0.6 * b.front)); return b.layer(np.where(b.z < HP.z + 0.06, st, sk), ((LEGS, np.where(b.z > HP.z - 0.32, st, mix(st, rgb(70, 44, 60) * b.occ, 0.6))), (HEAD, sk), (HAIR, b.hide(rgb(110, 88, 60), rgb(206, 182, 132), rgb(244, 228, 184)) * b.occ), (LEATHER, mix(rgb(58, 26, 14), rgb(178, 96, 48), ss(-0.3, 0.8, b.up + b.front) * 0.7 + 0.3 * b.g) * b.occ), (METAL, st), (CLAW, og), (CLOTH, st * 0.8), (GLOW, gl), (FUR, rgb(70, 34, 34) * one(b)), (EYE, rgb(220, 255, 140) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.45)


@form
def feugen():
    m = Man(KK, OUT, 'Feugen', leg=3.1, sh=0.6, arm=2.05, w=1.25, ak=1.05, lk=0.95, hk=2.0, fk=1.95, bend={'spine': 16, 'chest': 26, 'head': -34}, wide=2.3, hump=2.0, waist=0.62, fingers=4, toes=3, spine=1.15); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):      # a long skull: high dome, sunk eyes, a hole for a nose, a hanging jaw
        hb(0, 0.02, 0.1, 0.13, 0.95, 1.1, 1.2); hb(0, -0.07, 0.0, 0.1, 1.05, 0.95, 1.0); hb(0, -0.115, 0.075, 0.042, 2.1, 0.8, 0.6); hb(0, -0.1, -0.06, 0.07, 1.1, 0.9, 0.8); hb(0, -0.1, -0.2, 0.062, 1.25, 1.0, 0.7); hb(0, -0.03, -0.14, 0.07, 1.25, 0.8, 1.2)
        for s in (1, -1): hb(0.056 * s, -0.145, 0.035, 0.034, 1.15, 0.9, 0.85, neg=True); hb(0.09 * s, -0.07, -0.02, 0.045); hb(0.016 * s, -0.17, -0.02, 0.016, 0.8, 1, 1.4, neg=True)
    m.head((0, -0.4, -0.04), sculpt, 1.65, ratio=0.18); hp = m.hp; m.eyes(0.056, 0.035, (0.026, 0.012, 0.014), -0.3); m.ball(hp(0, -0.105, -0.13), (0.1, 0.06, 0.085), MOUTH, 'head', g=0)
    for k in range(6): u = (k - 2.5) / 2.5; tg(hp(0.058 * u, -0.15 + 0.025 * u * u, -0.09), (0.05 * u, -0.05, -1), 0.11 if k in (1, 4) else 0.075, 0.022, BONE, rings=4); tg(hp(0.058 * u, -0.15 + 0.025 * u * u, -0.185), (0.05 * u, -0.1, 1), 0.1 if k in (0, 5) else 0.06, 0.022, BONE, rings=4)
    # the ruff: long black hair from ear to ear, under the jaw and down the breast
    for i in range(2):
        for k in range(15): a = -2.2 + 4.4 * k / 14; tg(hp(0.125 * math.sin(a), 0.03 - 0.05 * math.cos(a) + 0.03 * i, -0.13 - 0.05 * math.cos(a)), (0.75 * math.sin(a), -0.35 * math.cos(a), -1), 0.42 + 0.14 * math.cos(a) - 0.08 * i, 0.075, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=0.4, flat=0.5)
    for s, x in SIDES:
        # a bone's end through each shoulder, a pin through each temple; wraps on shin and wrist
        u = bh(f'upperarm.{x}'); p = hp(0.13 * s, 0.03, 0.06); K.lathe(m.bits, p, V((s, 0.1, 0.05)), [(-0.02, 0.05), (0.16, 0.05), (0.17, 0.08), (0.26, 0.08), (0.28, 0.0)], BONE, 'head', sides=9)
        q = u + V((-0.02 * s, 0.05, 0.22)); K.lathe(m.bits, q, V((0.35 * s, 0.1, 1)), [(-0.1, 0.11), (0.06, 0.1), (0.09, 0.14), (0.17, 0.13), (0.2, 0.0)], BONE, 'chest', sides=10)
        for t in (0.12, 0.34, 0.56, 0.78): c, d, r = m.on(f'lowerleg.{x}', t); ring(m.bits, c, (d + V((0.14 * s * (1 if t in (0.12, 0.56) else -1), 0.1, 0))).normalized(), r + 0.01, 0.13, 0.03, CLOTH, f'lowerleg.{x}', sides=11, bulge=0.012)
        c, d, r = m.on(f'lowerarm.{x}', 0.12); ring(m.bits, c, d, r + 0.005, 0.12, 0.03, FIN, f'lowerarm.{x}', sides=11)
    m.claws(0.42, 0.1, n=4, spread=0.24); m.toeclaws(0.16, 0.075, 3); m.belt(0.02, 0.14, LEATHER, th=0.045); m.skirt(HP.z + 0.03, HP.z - 0.4, 0.33, 0.44, LEATHER, wave=0.13, folds=8, legs=0.85, rows=4)
    for a0, z0, a1, z1, b in ((0.2, CH.z + 0.1, 0.95, CH.z - 0.15, 'chest'), (2.7, CH.z + 0.2, 3.6, CH.z - 0.1, 'chest'), (2.2, SP.z + 0.2, 2.5, SP.z - 0.15, 'spine'), (-0.5, SP.z + 0.15, 0.4, SP.z + 0.05, 'spine')): seam(m, [(a0, z0), (a1, z1)], b)
    PAL = {'white': ((62, 88, 110), (170, 196, 208), (240, 248, 250), (30, 30, 34), (84, 54, 40), (120, 230, 255)), 'stalagg': ((92, 58, 26), (206, 158, 96), (250, 220, 160), (74, 44, 26), (110, 62, 34), (255, 220, 110)), 'monstrosity': ((104, 44, 66), (220, 150, 160), (255, 214, 208), (52, 26, 38), (120, 40, 60), (120, 255, 220))}
    def paint(b, C=PAL['white']):
        D, M, L, HR, BR, E = (rgb(*c) for c in C); sk = b.hide(D, M, L, 2.6) * b.occ; raw = mix(rgb(84, 12, 10), rgb(196, 60, 44), b.noise(8.0)); w = ss(0.63, 0.7, b.noise(1.5, 3, 11)); sk = mix(sk, raw * b.occ, w); sk = muscle(b, m, sk, D, 0.4); el = abs(bh('lowerarm.l').x); arm = mix(sk, BR * (0.6 + 0.8 * b.noise(5.0)) * b.occ, ss(el - 0.12, el + 0.02, b.ax) * ss(el + 0.4, el + 0.25, b.ax) * 0.8); sk = arm
        th = mix(sk, BR * b.occ, ss(HP.z - 0.1, HP.z - 0.3, b.z) * ss(0.4, 0.6, b.z) * 0.6)
        return b.layer(sk, ((LEGS, th), (HEAD, mix(mix(sk, L * b.occ, 0.3), rgb(24, 20, 26), np.exp(-(((b.ax - 0.056 * m.hs) / (0.036 * m.hs)) ** 2 + ((b.z - m.HC.z - 0.04 * m.hs) / (0.036 * m.hs)) ** 2)) * ss(0.0, 0.4, b.front) * 0.9)), (HAIR, b.fur(HR * 0.4, HR, HR * 2.2)), (BONE, b.horn(D, mix(L, rgb(236, 224, 196), 0.6), rgb(255, 250, 236))), (CLOTH, b.hide(rgb(82, 66, 56), rgb(168, 148, 128), rgb(222, 206, 184), 6.0) * b.occ), (FIN, raw * b.occ), (LEATHER, b.hide(rgb(16, 12, 12), rgb(62, 46, 40), rgb(110, 86, 74)) * b.occ), (CLAW, b.horn(rgb(20, 20, 24), rgb(66, 62, 66), rgb(150, 144, 140))), (FUR, rgb(40, 26, 30) * one(b)), (MOUTH, rgb(44, 8, 10) * one(b)), (EYE, E * one(b))))
    def every(b): [K.save_tex(paint(b, PAL[c]), f'{OUT}/{FORM}-{c}_texture.png') for c in ('stalagg', 'monstrosity')]; return paint(b)
    m.paint(FORM, every, strength=0.7)


@form
def thaddius():
    m = Man(KK, OUT, 'Thaddius', leg=3.1, sh=0.48, arm=1.6, w=1.2, ak=1.15, lk=1.02, hk=1.5, fk=1.55, bend={'chest': 4, 'head': -4}, wide=1.6, hump=0.6, waist=0.82, fingers=3, toes=0, spine=1.2); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    from outhalls import visage
    visage(m, 1.45, at=(0, -0.06, 0.17), brow=0.85, jaw=1.45, eye=(0.026, 0.011, 0.014), nose=1.25); hp = m.hp
    for s in (1, -1): m.ball(hp(0.138 * s, 0.01, 0.0), (0.03, 0.05, 0.075), HEAD, 'head')
    # a red crest on a shaved skull, a full grey beard in blunt locks
    for i in range(7): t = i / 6; a = -0.45 + 2.0 * t; tg(hp(0, 0.04 - 0.13 * math.cos(a + 0.35), 0.06 + 0.14 * math.sin(a + 0.6)), (0, -0.35 + 1.1 * t, 1 - 0.75 * t), 0.24, 0.085, FIN, part=m.hair, flat=0.8, bend=V((0, 1, 0)), bendk=0.4, rings=5)
    for i in range(3):
        for k in range(9 - 2 * i): n = 8 - 2 * i; a = (-1.25 + 2.5 * k / n) * (1 - 0.18 * i); tg(hp(0.115 * math.sin(a), -0.05 - 0.085 * math.cos(a), -0.07 - 0.035 * i), (0.35 * math.sin(a), -0.3 * math.cos(a), -1), 0.24 + 0.06 * i, 0.07, HAIR, part=m.hair, bend=V((0, 0.3, -1)), bendk=0.4, flat=0.6, rings=5, profile=lambda t: 1 - 0.85 * t ** 3)
        if i < 2: [tg(hp(0.012 * s, -0.17, -0.045), (0.75 * s, -0.15, -0.6), 0.17, 0.045, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.0) for s in (1, -1)]
    for s, x in SIDES:
        # bolts at the neck; gauntlets: a brown cuff, two ranks of red-black spines sweeping back off it
        K.lathe(m.bits, HD + V((0.17 * s, 0.0, -0.02)), V((s, 0, 0.35)), [(-0.05, 0.05), (0.14, 0.05), (0.15, 0.095), (0.25, 0.095), (0.26, 0.0)], METAL, 'chest', sides=8)
        m.cuff(f'lowerarm.{x}', 0.12, 1.0, 0.09, 0.035, LEATHER, th=0.05, sides=14); m.cuff(f'lowerarm.{x}', 0.05, 0.2, 0.1, 0.1, FUR, th=0.04, sides=14); c, d, r = m.on(f'lowerarm.{x}', 0.75)
        for i in range(2):
            for k in range(5): a = -0.9 + 0.62 * k; q = V((0, -math.sin(a) * 0.8, math.cos(a))); p = m.on(f'lowerarm.{x}', 0.85 - 0.4 * i); tg(p[0] + q * (p[2] + 0.04), q * 0.75 - d * 0.9, 0.36, 0.075, CLAW, f'lowerarm.{x}', flat=0.6, bend=-d, bendk=0.3)
        m.ball(bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.5) + V((0, 0, 0.05)), (0.17, 0.17, 0.1), LEATHER, f'hand.{x}', g=0.6)
        c, d, r = m.on(f'upperleg.{x}', 0.62); ring(m.bits, c, d, r + 0.005, 0.1, 0.03, CLOTH, f'upperleg.{x}', sides=14); tg(m.front(0.33 * s, HP.z - 0.05, m.wtree) or HP, (0.05 * s, 0.05, -1), 0.42, 0.07, CLOTH, f'upperleg.{x}', flat=0.3, rings=4, profile=lambda t: 1 - 0.3 * t)
        m.cuff(f'lowerleg.{x}', 0.12, 0.98, 0.07, 0.035, LEATHER, th=0.05, sides=14); m.cuff(f'lowerleg.{x}', 0.02, 0.2, 0.09, 0.1, FUR, th=0.05, sides=14); f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.15, 0.12), (0.19, 0.36, 0.15), LEATHER, f'toes.{x}', g=0.5, seg=14); m.ball((f.x, f.y - 0.36, 0.13), (0.17, 0.15, 0.13), METAL, f'toes.{x}', g=0.7)
        for t in (0.3, 0.75): c, d, r = m.on(f'upperarm.{x}', t); ring(m.bits, c, (d + V((0, 0.1, 0.1))).normalized(), r - 0.004, 0.03, 0.012, FIN + 4, f'upperarm.{x}', sides=13)
    # one shoulder's armour: four overlapping dark plates edged red, spines standing off them; a grey boil of iron on the other
    for i, (ox, oz, q) in enumerate(((-0.08, 0.1, 1.05), (0.04, 0.05, 1.05), (0.16, -0.02, 0.98), (0.27, -0.1, 0.88))):
        m.shell(1, 'l', (ox, 0, oz), (0.17 * q, 0.36 * q, 0.16 * q), CLAW, 0.15 + 0.3 * i, 0.7, bone='chest' if i < 1 else 'upperarm.l'); u = bh('upperarm.l')
        for k in (-1, 0, 1): tg(u + V((ox + 0.05, 0.2 * k, 0.27 + oz - 0.03 * abs(k))), (0.75 + 0.2 * i, 0.5 * k, 0.9 - 0.25 * i), 0.4 - 0.04 * i, 0.1, CLAW, 'chest' if i < 1 else 'upperarm.l', flat=0.5, bend=V((0, 0, 1)), bendk=0.4)
    u = bh('upperarm.r'); m.ball(u + V((-0.16, -0.04, 0.12)), (0.12, 0.13, 0.13), METAL, 'upperarm.r', g=0.5)
    m.belt(0.08, 0.26, HAIR + 14, th=0.05); [ring(m.bits, *(lambda pq: (pq[0] + pq[1] * 0.05, pq[1]))(m.at(a, HP.z + 0.14)), 0.03, 0.02, 0.015, METAL, 'hips', sides=8) for a in np.linspace(-1.2, 1.2, 8) if m.at(a, HP.z + 0.14)[0]]; f = m.front(0, HP.z + 0.1); m.ball(f + V((0, -0.06, 0)), (0.11, 0.035, 0.12), METAL, 'hips', g=0.8); [m.cuff(f'upperleg.{x}', 0.24, 0.42, 0.025, 0.04, CLOTH, th=0.03, sides=16) for s, x in SIDES]
    for a0, z0, a1, z1, b in ((0, HD.z - 0.12, 0, SP.z + 0.2, 'chest'), (0.03, CH.z + 0.08, 0.85, CH.z + 0.18, 'chest'), (-0.03, CH.z + 0.08, -0.85, CH.z + 0.2, 'chest'), (0.55, CH.z - 0.1, 0.75, SP.z, 'spine'), (-0.55, CH.z - 0.08, -0.7, SP.z + 0.02, 'spine'), (2.7, CH.z + 0.1, 3.6, CH.z - 0.1, 'chest')): seam(m, [(a0, z0), (a1, z1)], b, n=8)
    from outhalls import facepaint
    def paint(b):
        SK = (rgb(92, 84, 40), rgb(208, 198, 128), rgb(248, 242, 190)); sk = b.hide(*SK, 2.6) * b.occ; sk = mix(sk, rgb(150, 160, 92) * b.occ, ss(0.55, 0.7, b.noise(1.6, 3, 5)) * 0.6); sk = muscle(b, m, sk, SK[0], 0.45); br = b.hide(rgb(52, 26, 14), rgb(140, 78, 44), rgb(196, 126, 76), 4.0) * b.occ; sp = mix(mix(rgb(28, 24, 28), rgb(98, 92, 92), ss(-0.3, 0.8, b.up)), rgb(196, 42, 30), np.clip(ss(0.35, 0.75, b.g) * 0.75 + ss(0.35, 0.6, b.noise(5.0, 2, 3)) * 0.2, 0, 1)) * (0.5 + 0.5 * b.occ)
        tr = b.hide(rgb(44, 18, 12), rgb(124, 56, 34), rgb(176, 98, 62), 4.0) * b.occ; lz = bh('upperleg.l').lerp(bt('upperleg.l'), 0.4).z
        return b.layer(np.where(b.z < HP.z + 0.1, tr, sk), ((LEGS, np.where(b.z > lz, tr, sk)), (HEAD, facepaint(b, m, sk, SK[0] * 0.55, rgb(130, 100, 70))), (HAIR, b.fur(rgb(56, 62, 58), rgb(132, 142, 132), rgb(206, 214, 204))), (FIN, b.fur(rgb(84, 10, 8), rgb(184, 34, 24), rgb(240, 110, 80))), (LEATHER, br), (FUR, np.where(b.g > 0.2, rgb(110, 34, 24), rgb(60, 20, 16)) * b.occ), (CLAW, sp), (CLOTH, b.hide(rgb(44, 18, 12), rgb(124, 56, 34), rgb(176, 98, 62), 4.0) * b.occ), (METAL, b.metal(rgb(44, 44, 46), rgb(150, 150, 142))), (HAIR + 14, b.hide(rgb(20, 14, 12), rgb(64, 44, 32), rgb(112, 84, 62)) * b.occ), (EYE, rgb(90, 255, 170) * one(b))))
    m.paint(FORM, paint, strength=0.9)


if __name__ == '__main__': FORMS[FORM]()
