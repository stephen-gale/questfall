# The qiraji themselves, on KayKit's Barbarian rig (outkit.py, northhalls.py, corefolk.py):
#
#   qirajiwarrior  a hulk under a collar like a winged cloak: a black and gold shell flaring past the shoulders, a face set low in it with
#                  one tall horn, wine-red plates, a jewelled tabard, one arm a great pincer, the other a pair of hooked blades. Coats:
#                  gladiator (blue-black), rajaxx (the same darker, red jewels), captain (ice white and blue).
#   swarmguard     a veiled lady of wasps: pink sleeves and full trousers, a bone bodice, a horned crown, a second pair of short arms
#                  ending in thorns, four clear wings, taloned feet that don't touch the ground. Coats: needler (blue), sartura (pale blue).
#   mindslayer     a beetle's hood standing over a narrow body, long feelers, amber beads down its edges, little arms folded on the chest,
#                  a dark skirt over six jointed legs. Coats: brainwasher (green), skeram (crimson and gold).
#   veknilash      the elder emperor: orange plate on a violet body, a hood and two great horns, a sword as wide as a door.
#   veklor         his twin the sorcerer: the same man in violet and rust, a red tabard, no sword, violet eyes.
#
#   python scripts/blender/qirajifolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png, the coats as <form>-<coat>_texture.png. (Briefs: models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gurubfolk import *
from gurubfolk import curve_, FORMS as _F
_F.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
def coats(m, name, painter, PAL, first):
    def every(b): [K.save_tex(painter(b, PAL[c]), f'{OUT}/{name}-{c}_texture.png') for c in PAL if c != first]; return painter(b, PAL[first])
    return every
def plate_sheet(m, rows, pid, bone, th=0.02, g=None):       # a shell through rows of points (each a list of V), given thickness downward
    n, k = len(rows), len(rows[0]); vs, gs, fs = [], [], []
    for d in (0, 1):
        for i, r in enumerate(rows):
            for j, p in enumerate(r): vs.append(p - V((0, 0, th * d))); gs.append(g(i / (n - 1), j / (k - 1)) if g else i / (n - 1))
    q = lambda i, j, d: d * n * k + i * k + j
    for i in range(n - 1):
        for j in range(k - 1): fs += [(q(i, j, 0), q(i, j + 1, 0), q(i + 1, j + 1, 0), q(i + 1, j, 0)), (q(i, j, 1), q(i + 1, j, 1), q(i + 1, j + 1, 1), q(i, j + 1, 1))]
    for i in range(n - 1): fs += [(q(i, 0, 0), q(i + 1, 0, 0), q(i + 1, 0, 1), q(i, 0, 1)), (q(i, k - 1, 0), q(i, k - 1, 1), q(i + 1, k - 1, 1), q(i + 1, k - 1, 0))]
    for j in range(k - 1): fs += [(q(0, j, 0), q(0, j, 1), q(0, j + 1, 1), q(0, j + 1, 0)), (q(n - 1, j, 0), q(n - 1, j + 1, 0), q(n - 1, j + 1, 1), q(n - 1, j, 1))]
    m.bits.add(vs, fs, pid, gs, bone)
def scroll(b, k=0.05, s=5.0, seed=4): return ss(k, k * 0.5, np.abs(b.noise(s, 1, seed) - 0.5))       # pale tracery


@form
def qirajiwarrior():
    m = Man(KK, OUT, 'Qirajiwarrior', spine=1.18, leg=3.0, sh=0.5, arm=1.95, w=1.3, ak=0.95, lk=1.15, hk=0.7, fk=1.35, wide=1.6, waist=0.72, hump=1.0, bend={'spine': 4, 'chest': 14, 'head': -10}, toes=0); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0.0, 0.03, 0.15, 0.85, 0.95, 1.1); hb(0, -0.09, -0.06, 0.1, 0.8, 0.9, 1.2); hb(0, -0.12, 0.06, 0.05, 1.5, 0.8, 0.6); [hb(0.05 * s, -0.145, 0.03, 0.028, 1.4, 0.8, 0.6, neg=True) for s in (1, -1)]; hb(0, -0.15, -0.1, 0.035, 0.5, 1, 1.9)
    m.head((0, -0.24, 0.05), sculpt, 1.6); hp = m.hp; m.eyes(0.052, 0.03, (0.03, 0.012, 0.011), 0.35); tg(hp(0, -0.09, 0.14), (0, -0.25, 1), 0.72, 0.075, CLAW, 'head', bend=V((0, 0.45, 0.6)), bendk=0.5, rings=9)
    # the collar: a hood rising behind the head and running out to a long wing over each shoulder, cut in a V before the face, a second tier below
    c = HD + V((0, 0.05, 0.0))
    for tier, (R, z0, up, drop, wing, pid) in enumerate(((0.6, 0.06, 0.6, 0.2, 0.85, METAL), (0.56, -0.12, 0.1, 0.22, 0.45, METAL), (0.5, -0.27, 0.0, 0.18, 0.2, CLOTH))):
        rows = []
        for i in range(7):
            t = i / 6; row = []
            for j in range(27):
                a = -2.75 + 5.5 * j / 26; sd = math.sin(a); bk = -math.cos(a); w = abs(sd) ** 6; r = 0.2 + (R - 0.2) * t + wing * w * t ** 1.4; h = z0 + (up * max(0, bk) ** 1.2 + 0.34 * w * (1.6 if tier == 0 else 0.5)) * t ** 1.3 - drop * t * (1 - w) * (0.4 + 0.6 * max(0, -bk)) + 0.02
                row.append(c + V((sd * r, -math.cos(a + math.pi) * r * 0.85 if False else bk * r * 0.8, h)))
            rows.append(row)
        plate_sheet(m, rows, pid, 'chest', 0.035)
    for s, x in SIDES:
        [tg(HD + V((0.62 * s, 0.05 + 0.16 * k, -0.2 - 0.1 * k)), (1 * s, 0.2, 0.45), 0.62 - 0.1 * k, 0.12, CLOTH, 'chest', flat=0.4, bend=V((0, 0, 1)), bendk=0.8) for k in (0, 1)]
        m.cuff(f'upperarm.{x}', 0.5, 0.95, 0.03, 0.05, METAL); [ring(m.bits, *m.on(f'upperarm.{x}', t)[:2], m.on(f'upperarm.{x}', t)[2] + 0.04, 0.05, 0.03, BONE, f'upperarm.{x}') for t in (0.5, 0.95)]
        m.cuff(f'lowerarm.{x}', 0.05, 0.95, 0.05, 0.11, CLOTH if s > 0 else METAL, sides=12); ring(m.bits, *m.on(f'lowerarm.{x}', 0.95)[:2], m.on(f'lowerarm.{x}', 0.95)[2] + 0.1, 0.06, 0.03, BONE, f'lowerarm.{x}'); c_, d, r = m.on(f'lowerarm.{x}', 0.2); tg(c_ + V((0, 0.08, 0.05)), (-0.4 * s, 0.8, 0.6), 0.34, 0.11, METAL, f'lowerarm.{x}', flat=0.5)
        h = bh(f'hand.{x}'); d = V((s, 0, 0))
        if s < 0:       # the pincer: two saw-toothed crescents, tip to tip
            for q in (1, -1):
                P = [h - V((0.05 * s, 0, 0)), h + V((0.28 * s, -0.46 * q, 0.02)), h + V((0.85 * s, -0.52 * q, 0.0)), h + V((1.3 * s, -0.3 * q, -0.03)), h + V((1.6 * s, -0.02 * q, -0.05))]; pipe(m, [curve_(P, i / 13) for i in range(14)], lambda t: 0.2 * (0.75 + 0.75 * t - 1.44 * t ** 3) + 0.006, CLAW, f'hand.{x}', sides=7, flat=0.7)
                for t in (0.35, 0.5, 0.65, 0.8): p = curve_(P, t); tg(p, (0.1 * s, 0.9 * q, 0), 0.24, 0.07, CLAW, f'hand.{x}', rings=3)
        else: [tg(h + V((0.0, -0.07 * q, 0.0)), (1 * s, -0.22 * q, -0.05), 1.1 - 0.15 * (q < 0), 0.14, CLAW, f'hand.{x}', flat=0.45, bend=V((0, 0.4 * q, -0.4)), bendk=0.5, rings=8) for q in (1, -1)]; tg(h + V((0.1, 0, 0.03)), (1, 0, 0.55), 0.4, 0.07, CLAW, f'hand.{x}')
        m.cuff(f'upperleg.{x}', 0.15, 0.95, 0.05, 0.04, CLOTH); m.cuff(f'lowerleg.{x}', 0.0, 0.95, 0.05, 0.05, CLOTH); [ring(m.bits, *m.on(f'{b}.{x}', t)[:2], m.on(f'{b}.{x}', t)[2] + 0.05, 0.06, 0.03, BONE, f'{b}.{x}') for b, t in (('upperleg', 0.92), ('lowerleg', 0.1), ('lowerleg', 0.92))]
        k_, d, r = m.on(f'lowerleg.{x}', 0.0); tg(k_ + V((0, -r - 0.03, -0.12)), (0, -0.25, 1), 0.42, 0.13, METAL, f'lowerleg.{x}', flat=0.45); m.ball(m.on(f'upperleg.{x}', 0.7)[0] + V((0, -m.on(f'upperleg.{x}', 0.7)[2] - 0.05, 0)), (0.045, 0.03, 0.065), GLOW, f'upperleg.{x}')
    N.panel(m.bits, [hp(0, -0.155, -0.04), hp(0, -0.19, -0.14), hp(0, -0.17, -0.26), hp(0, -0.13, -0.38)], 0.105, 0.03, LEATHER, 'head', taper=0.75)
    m.toeclaws(0.26, 0.1, 3, pid=CLAW)
    for k in range(4): m.band(SP.z + 0.2 - 0.1 * k, 0.085, CLOTH, 'spine' if k < 3 else 'hips', off=0.0, th=0.035); m.band(SP.z + 0.155 - 0.1 * k, 0.02, BONE, 'spine' if k < 3 else 'hips', off=0.02, th=0.03)
    f = m.front(0, HP.z + 0.12) or HP
    for pid, w, o in ((BONE, 0.17, 0.0), (METAL, 0.14, -0.018)): N.panel(m.bits, [f + V((0, -0.08 + o, 0.05)), f + V((0, -0.15 + o, -0.3)), f + V((0, -0.14 + o, -0.62)), f + V((0, -0.1 + o, -0.95 + 0.03 * (o < 0)))], w, 0.016, pid, 'hips', taper=-0.25)
    m.ball(f + V((0, -0.12, 0.0)), (0.05, 0.035, 0.075), GLOW, 'hips')
    PAL = {'wine': dict(cl=((50, 6, 30), (128, 22, 74), (196, 70, 120)), bl=((8, 8, 12), (30, 28, 38), (104, 98, 110)), tr=((110, 70, 20), (250, 214, 140)), face=((150, 110, 60), (232, 204, 150), (255, 246, 214)), jaw=(110, 40, 90), gem=(60, 210, 190), eye=(40, 20, 20), arm=((150, 100, 60), (214, 164, 110), (244, 206, 156))),
           'gladiator': dict(cl=((18, 16, 50), (56, 54, 112), (118, 116, 178)), bl=((8, 8, 20), (28, 28, 54), (90, 90, 128)), tr=((96, 90, 80), (218, 214, 204)), face=((90, 80, 76), (168, 154, 140), (220, 208, 190)), jaw=(140, 140, 190), gem=(230, 40, 30), eye=(120, 60, 60), arm=((120, 80, 44), (196, 148, 92), (236, 196, 140))),
           'rajaxx': dict(cl=((14, 10, 40), (44, 38, 92), (104, 94, 164)), bl=((6, 6, 14), (20, 20, 38), (76, 76, 104)), tr=((90, 84, 90), (232, 228, 226)), face=((104, 88, 80), (190, 172, 154), (236, 222, 204)), jaw=(150, 150, 206), gem=(240, 30, 24), eye=(255, 60, 40), arm=((120, 80, 44), (196, 148, 92), (236, 196, 140))),
           'captain': dict(cl=((70, 92, 130), (150, 182, 218), (226, 242, 255)), bl=((90, 110, 150), (166, 196, 228), (236, 248, 255)), tr=((150, 140, 170), (255, 250, 255)), face=((150, 120, 140), (232, 210, 220), (255, 250, 250)), jaw=(150, 110, 130), gem=(240, 36, 30), eye=(40, 20, 30), arm=((150, 100, 60), (222, 172, 118), (250, 214, 164)))}
    def paint(b, C):
        t3 = lambda k, s=5.0: b.hide(*(rgb(*c) for c in C[k]), s) * b.occ; tr = b.metal(*(rgb(*c) for c in C['tr'])); cl = t3('cl'); bl = t3('bl'); cl2 = mix(cl, tr, scroll(b, 0.035, 5.0, 4) * 0.8); edge = ss(0.9, 0.97, b.g)
        col = mix(mix(bl, tr, scroll(b, 0.03, 4.0, 8) * 0.75), tr, edge); sh = mix(cl2, tr, edge); arm = t3('arm'); ex = abs(bh('lowerarm.l').x); body = np.where((b.ax > 0.55) & (b.ax < ex + 0.02), arm, cl2)
        HC, k = m.HC, m.hs; hd = t3('face'); hd = mix(hd, rgb(*C['jaw']) * b.occ, ss(-0.04, -0.075, (b.z - HC.z) / k) * ss(0.075, 0.06, b.ax / k)); hd = mix(hd, rgb(24, 14, 16), np.exp(-(((b.ax - 0.052 * k) / (0.04 * k)) ** 2 + ((b.z - HC.z - 0.03 * k) / (0.017 * k)) ** 2)) * ss(0, 0.4, b.front) * 0.8)
        z = b.z - (HP.z - 0.4); tab = mix(bl, rgb(4, 4, 8), 0.5); tab = np.where((b.z < HP.z + 0.05) & (b.front > 0.5), mix(tab, tr, ss(0.02, 0.01, np.abs(b.ax - 0.06 - 0.04 * np.cos(z * 7))) * 0.9), col)
        return b.layer(body, ((LEGS, cl2), (HEAD, hd), (METAL, tab), (CLOTH, sh), (BONE, tr), (CLAW, b.horn(rgb(8, 8, 12), rgb(34, 32, 42), rgb(120, 116, 128))), (LEATHER, rgb(*C['jaw']) * 0.7 * b.occ), (GLOW, rgb(*C['gem']) * one(b)), (EYE, rgb(*C['eye']) * one(b))))
    m.paint(FORM, coats(m, FORM, paint, PAL, 'wine'), glow=[GLOW], strength=0.45)


@form
def swarmguard():
    W = {}
    def bones(eb):
        c = eb['chest'].head
        for s, x in SIDES:
            for n, d in (('wing', (0.95, 0.75, 0.55)), ('hind', (0.8, 0.8, -0.35))): p = V((0.07 * s, c.y + 0.15, c.z + 0.1)); q = p + V((d[0] * s, d[1], d[2])); e = eb.new(f'{n}.{x}'); e.head, e.tail, e.parent = p, q, eb['chest']; W[n + x] = (V(p), V(q))
    m = Man(KK, OUT, 'Swarmguard', bones=bones, leg=2.3, lift=0.3, sh=0.23, arm=1.3, w=0.82, ak=0.6, lk=0.75, hk=0.5, fk=0.9, waist=0.7, female=True, toes=0, body_ratio=0.1, more=trunk); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.05, female=True, brow=0.45, jaw=0.8, eye=(0.026, 0.01, 0.013)); hp = m.hp
    # veil, crown and the two tall horns
    K.lathe(m.bits, hp(0, 0.0, -0.24), V((0, 0.0, 1)), [(0.0, 0.1), (0, 0.13), (0.1, 0.135), (0.17, 0.165), (0.235, 0.18), (0.25, 0.18), (0.25, 0.15)], CLOTH, 'head', sides=16); m.ball(hp(0, 0.05, 0.06), (0.165, 0.17, 0.17), METAL, 'head', g=0.6); tg(hp(0, -0.08, 0.14), (0, 0.05, 1), 0.24, 0.08, METAL, 'head', flat=0.5)
    N.panel(m.bits, [hp(0, -0.185, 0.0), hp(0, -0.2, -0.07), hp(0, -0.165, -0.16), hp(0, -0.14, -0.26)], 0.115, 0.03, CLOTH, 'head', taper=-0.15)
    for s, x in SIDES:
        H = [hp(*q) for q in ((0.09 * s, 0.0, 0.14), (0.12 * s, -0.01, 0.3), (0.07 * s, 0.0, 0.44), (0.1 * s, 0.02, 0.62))]; pipe(m, [curve_(H, i / 11) for i in range(12)], lambda t: 0.038 * (1.1 - 0.95 * t) * (1 + 0.25 * math.cos(t * 19)), BONE, 'head', sides=7)
        m.ball(hp(0.145 * s, 0.03, 0.04), (0.04, 0.06, 0.07), LEATHER, 'head', g=0.8)
        # the short arms: a sleeve out and up, a thorn curling over
        u = bh(f'upperarm.{x}'); a = V((0.13 * s, u.y + 0.02, u.z + 0.06)); P = [a, a + V((0.24 * s, 0.0, -0.02)), a + V((0.4 * s, -0.02, 0.06)), a + V((0.44 * s, -0.02, 0.22))]; pipe(m, [curve_(P, i / 9) for i in range(10)], lambda t: 0.06 + 0.05 * math.sin(math.pi * min(1, t * 0.8 + 0.15)), CLOTH if s else CLOTH, 'chest', sides=10); ring(m.bits, P[1], P[1] - P[0], 0.1, 0.05, 0.02, METAL, 'chest'); tg(P[3] - V((0, 0, 0.05)), (0.35 * s, -0.05, 1), 0.36, 0.095, CLAW, 'chest', bend=V((-0.9 * s, 0, 0.3)), bendk=0.9, rings=8)
        # long bell sleeves on the other two
        m.cuff(f'upperarm.{x}', 0.3, 1.0, 0.025, 0.05, CLOTH); a_ = m.on(f'lowerarm.{x}', 0.0)[0]; e_ = bh(f'hand.{x}'); q = (e_ - a_) * 1.35; K.lathe(m.bits, a_, q, [(0, 0.085), (0.4 * q.length, 0.13), (0.78 * q.length, 0.19), (q.length, 0.235), (q.length, 0.2), (0.7 * q.length, 0.1)], CLOTH, f'lowerarm.{x}', sides=14, g=lambda j, k: 0.5); ring(m.bits, a_ + q * 0.9, q, 0.215, 0.12, 0.025, METAL, f'lowerarm.{x}', sides=14)
        # full trousers gathered at the knee, thin bone shins, long talons
        c0, _, _ = m.on(f'upperleg.{x}', 0.0); c1, _, _ = m.on(f'lowerleg.{x}', 0.4); q = c1 - c0; L = q.length; K.lathe(m.bits, c0, q, [(0, 0.12), (0.2 * L, 0.17), (0.5 * L, 0.21), (0.8 * L, 0.25), (0.95 * L, 0.2), (L, 0.08)], CLOTH, f'upperleg.{x}', sides=16, wob=lambda a, j: 1 + 0.05 * math.sin(a * 7) * (j in (1, 2, 3, 4))); ring(m.bits, c1, q, 0.085, 0.05, 0.02, METAL, f'lowerleg.{x}')
        m.cuff(f'lowerleg.{x}', 0.6, 0.95, 0.015, 0.035, BONE); f = bh(f'foot.{x}')
        for k in (-1, 0, 1): tg((f.x + 0.045 * k, f.y - 0.06, f.z + 0.02), (0.25 * k, -0.85, -0.75), 0.42, 0.055, CLAW, f'foot.{x}', bend=V((0, 0.2, -1)), bendk=0.8, rings=7)
        tg((f.x, f.y + 0.03, f.z + 0.02), (0, 0.7, -0.8), 0.24, 0.045, CLAW, f'foot.{x}', bend=V((0, 0, -1)), bendk=0.8)
        for n, L, w in (('wing', 1.55, 0.2), ('hind', 1.35, 0.17)): a, q = W[n + x]; dd = (q - a).normalized(); up = V((0, 0, 1)) - dd * dd.z; tg(a, dd, L, w, WING, f'{n}.{x}', flat=0.05, rings=10, sides=8, profile=lambda t: (0.12 + 1.5 * t ** 0.8) * (1 - t ** 5) if t < 0.99 else 0.02); tg(a, dd, L * 0.95, 0.02, METAL, f'{n}.{x}', rings=4)
    m.skirt(HP.z + 0.14, HP.z - 0.32, 0.19, 0.3, CLOTH, wave=0.05, folds=8, legs=0.6); m.belt(0.15, 0.06, METAL, th=0.03)
    for k in range(4): m.band(SP.z + 0.24 - 0.085 * k, 0.05, METAL if k % 2 else BONE, 'spine', off=-0.004, th=0.022)
    f = m.front(0, CH.z + 0.06) or CH; [m.ball((m.front(0.085 * s, CH.z + 0.1) or f) + V((0, 0.01, 0)), (0.115, 0.055, 0.1), LEATHER, 'chest', g=0.7) for s in (1, -1)]; m.band(CH.z - 0.0, 0.05, BONE, 'chest', off=0.0, th=0.03)
    O.key('Idle', lambda t: {f'{n}.{x}': ((0, 1, 0), s * a * O.S(t, 8, p)) for s, x in SIDES for n, a, p in (('wing', 14, 0), ('hind', 11, 0.2))}, 1); O.key('Running_A', lambda t: {f'{n}.{x}': ((0, 1, 0), s * a * O.S(t, 4, p)) for s, x in SIDES for n, a, p in (('wing', 16, 0), ('hind', 12, 0.2))}, 1); O.key('Death_A', lambda t: {f'{n}.{x}': ((0, 1, 0), s * 30 * float(ss(0.1, 0.7, t))) for s, x in SIDES for n in ('wing', 'hind')})
    PAL = {'pink': dict(cl=((96, 6, 60), (206, 26, 122), (248, 104, 176)), tr=((70, 20, 24), (232, 196, 178)), arm=(150, 20, 40), top=(214, 60, 80)), 'needler': dict(cl=((14, 26, 66), (40, 70, 134), (96, 130, 190)), tr=((40, 46, 66), (196, 204, 220)), arm=(20, 116, 122), top=(70, 90, 120)), 'sartura': dict(cl=((44, 62, 130), (104, 130, 206), (170, 192, 244)), tr=((50, 54, 80), (208, 214, 232)), arm=(20, 124, 116), top=(80, 100, 140))}
    def paint(b, C):
        cl = b.hide(*(rgb(*c) for c in C['cl']), 4.0) * b.occ; cl = cl * (0.86 + 0.2 * b.strands(8.0, 5, (1, 1, 0.1), 22)); tr = b.metal(*(rgb(*c) for c in C['tr'])); tr = mix(tr, rgb(20, 14, 20), scroll(b, 0.05, 9.0, 3) * 0.7); sk = b.hide(rgb(140, 92, 76), rgb(222, 176, 150), rgb(250, 218, 196)) * b.occ
        body = np.where((b.z > CH.z + 0.13) | (b.ax > 0.2), sk, rgb(*C['arm']) * b.occ); body = np.where(b.z < HP.z + 0.1, cl, body); arm = np.where((b.z > CH.z + 0.02) & (b.ax < 0.72) & (b.ax > 0.27), rgb(*C['arm']) * (0.5 + 0.5 * b.occ) * (0.8 + 0.4 * np.clip(b.up, 0, 1)), cl)
        return b.layer(body, ((LEGS, b.horn(rgb(60, 30, 40), rgb(160, 120, 120), rgb(240, 220, 214))), (HEAD, facepaint(b, m, sk, rgb(40, 14, 34), rgb(170, 60, 80))), (CLOTH, arm), (METAL, tr), (LEATHER, rgb(*C['arm']) * b.occ), (BONE, b.horn(rgb(150, 110, 100), rgb(238, 214, 200), rgb(255, 250, 244))), (CLAW, b.horn(rgb(60, 52, 60), rgb(40, 36, 44), rgb(150, 146, 156))), (WING, mix(rgb(120, 116, 118), rgb(212, 212, 208), b.noise(5.0, 2, 3)) * (0.8 + 0.2 * b.occ)), (EYE, rgb(60, 200, 210) * one(b))))
    m.paint(FORM, coats(m, FORM, paint, PAL, 'pink'), strength=0.5)


@form
def mindslayer():
    LG = {}
    def bones(eb):
        h = eb['hips'].head
        for s, x in SIDES:
            for n, a in (('a', 0.35), ('b', 1.05), ('c', 2.0)): d = V((math.sin(a) * s, -math.cos(a), 0)); p = V((0, 0.02, 0.62)) + d * 0.22; k = V((0, 0.02, 1.02)) + d * 0.62; f = V((0, 0.02, 0.0)) + d * 0.92; e = eb.new(f'leg{n}.{x}'); e.head, e.tail, e.parent = p, k, eb['hips']; g = eb.new(f'toe{n}.{x}'); g.head, g.tail, g.parent = k, f, e; LG[n + x] = (V(p), V(k), V(f), d)
            c = eb['head'].head
    m = Man(KK, OUT, 'Mindslayer', bones=bones, leg=2.5, sh=0.2, arm=1.0, w=0.75, ak=0.42, lk=0.2, hk=0.5, fk=0.2, waist=0.8, toes=0, spine=1.05); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0, 0.02, 0.13, 1.1, 0.95, 0.8); hb(0, -0.09, -0.02, 0.07, 1.2, 0.8, 0.8)
    m.head((0, -0.17, 0.1), sculpt, 1.1); hp = m.hp; m.eyes(0.06, 0.02, (0.036, 0.014, 0.014), 0.35)
    c = HD + V((0, 0.1, 0.12))       # the hood: one great shell from over the brow down past the elbows at each side, scalloped, open in front
    rows = []
    for i in range(12):
        t = i / 11; row = []; ph = t * 1.9
        for j in range(25): a = -2.45 + 4.9 * j / 24; e = max(0, math.cos(ph)); R = 0.03 + 0.69 * math.sin(min(ph, 1.5)) * (1.0 + 0.12 * abs(math.sin(a))); z = 0.36 * e - (1.12 * max(0, (t - 0.35)) / 0.65) * (0.72 + 0.28 * abs(math.sin(a))) - (0.05 * abs(math.sin(j * math.pi / 3)) if i == 11 else 0); row.append(c + V((math.sin(a) * R * 1.08, math.cos(a) * R * 0.85 - 0.02, z)))
        rows.append(row)
    plate_sheet(m, rows, METAL, 'chest', 0.03, g=lambda u, v: u)
    for k in range(3): z = 0.02 - 0.27 * k; rr = [[c + V((math.sin(a) * (0.7 + 0.05 * q + 0.03 * k) * 1.08, math.cos(a) * (0.7 + 0.05 * q + 0.03 * k) * 0.85, z - 0.24 * q ** 0.8 - 0.06 * abs(math.sin(a * 4)) * q)) for a in np.linspace(-2.3, 2.3, 21)] for q in (0, 0.5, 1)]; plate_sheet(m, rr, METAL, 'chest', 0.025, g=lambda u, v: 0.3 + 0.7 * u)
    for s, x in SIDES:
        for k in range(5): a = 2.42 - 0.05 * k; m.ball(c + V((math.sin(a) * s * (0.5 + 0.075 * k), math.cos(a) * (0.62 + 0.03 * k), 0.02 - 0.17 * k)), 0.062 - 0.004 * k, GLOW, 'chest', g=0.8)
        P = [hp(0.07 * s, -0.02, 0.08), hp(0.2 * s, -0.12, 0.42), hp(0.42 * s, -0.2, 0.5), hp(0.72 * s, -0.22, 0.05), hp(0.86 * s, -0.2, -0.85)]; pipe(m, [curve_(P, i / 17) for i in range(18)], lambda t: 0.032 * (1 - 0.85 * t) * (1 + 0.2 * math.cos(t * 60)), CLAW, 'head', sides=6)
        # the small arms, folded: two pairs of thin bone claws on the breast
        for z, L in ((CH.z + 0.05, 0.42), (SP.z + 0.12, 0.32)): f = m.front(0.09 * s, z) or V((0.09 * s, -0.2, z)); Q = [f, f + V((0.14 * s, -0.13, -0.05)), f + V((0.13 * s, -0.17, -0.22)), f + V((0.07 * s, -0.17, -L))]; pipe(m, [curve_(Q, i / 10) for i in range(11)], lambda t: 0.03 * (1.1 - 0.9 * t), BONE, 'spine' if z < CH.z else 'chest', sides=6)
        m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.03, 0.07, CLOTH); r_ = m.on(f'lowerarm.{x}', 1.0); ring(m.bits, r_[0], r_[1], r_[2] + 0.06, 0.07, 0.025, LEATHER, f'lowerarm.{x}')
        for n in 'abc':
            p, k, f, d = LG[n + x]; pipe(m, [curve_([p, p.lerp(k, 0.6) + V((0, 0, 0.06)), k], i / 6) for i in range(7)], lambda t: 0.06, CLAW, f'leg{n}.{x}', sides=7); q = f - k
            K.lathe(m.bits, k + V((0, 0, 0.13)), q, [(0, 0.0), (0.12, 0.075), (0.26, 0.125), (0.42, 0.15), (0.6, 0.145), (0.86, 0.1), (1.05, 0.06)], FIN, f'toe{n}.{x}', sides=10); ring(m.bits, k + V((0, 0, 0.13)) + q.normalized() * 0.32, q, 0.135, 0.07, 0.025, LEATHER, f'toe{n}.{x}', sides=10); tg(f - q.normalized() * 0.13 + V((0, 0, 0.06)), q, 0.18, 0.06, CLAW, f'toe{n}.{x}', rings=4)
    m.skirt(HP.z + 0.2, 0.12, 0.2, 0.3, CLOTH, wave=0.12, folds=9, legs=0.15); m.belt(0.2, 0.07, LEATHER, th=0.03); f = m.front(0, HP.z + 0.2) or HP; N.panel(m.bits, [f + V((0, -0.05, 0)), f + V((0, -0.1, -0.35)), f + V((0, -0.12, -0.8))], 0.09, 0.016, LEATHER, 'hips', taper=0.2)
    for k in range(6): z = CH.z + 0.16 - 0.125 * k; f = m.front(0, z); f and m.ball(f + V((0, -0.01, 0)), (0.13 - 0.008 * k, 0.045, 0.058), FIN, 'chest' if k < 3 else 'spine', g=0.6)
    m.ball((m.front(0, CH.z + 0.22) or CH) + V((0, -0.03, 0)), 0.045, EYE, 'chest', g=1)
    ST = lambda a, t, k=1: {f'{b}{n}.{x}': ((1, 0, 0), a * w * O.S(t, k, p + 0.25 * s)) for s, x in SIDES for n, p in (('a', 0), ('b', 0.33), ('c', 0.66)) for b, w in (('leg', 1), ('toe', -0.5))}
    O.key('Idle', lambda t: ST(3, t)); O.key('Running_A', lambda t: ST(20, t), 1); O.key('1H_Melee_Attack_Chop', lambda t: ST(8, t)); O.key('Hit_A', lambda t: ST(10, t)); O.key('Death_A', lambda t: ST(16 * (1 - t), t, 3), 1)
    if 'Spellcast_Shoot' in K.bpy.data.actions: O.key('Spellcast_Shoot', lambda t: ST(6, t))
    PAL = {'slate': dict(sh=((16, 30, 50), (64, 104, 140), (150, 190, 214)), mk=(10, 16, 30), leg=((8, 50, 26), (28, 128, 70), (110, 210, 150)), cl=((8, 20, 34), (28, 56, 84), (70, 104, 130)), tr=((60, 60, 60), (196, 200, 196)), bead=(214, 190, 170), rib=((30, 60, 70), (90, 136, 150), (170, 204, 210))), 'brainwasher': dict(sh=((6, 50, 36), (34, 140, 100), (130, 220, 176)), mk=(6, 22, 22), leg=((8, 56, 20), (30, 138, 60), (120, 214, 130)), cl=((8, 22, 44), (24, 54, 92), (60, 96, 130)), tr=((60, 60, 50), (206, 204, 180)), bead=(236, 176, 120), rib=((14, 50, 36), (60, 120, 92), (150, 196, 160))),
           'skeram': dict(sh=((86, 8, 20), (196, 42, 56), (246, 128, 124)), mk=(24, 52, 46), leg=((100, 14, 16), (206, 60, 48), (250, 150, 116)), cl=((50, 4, 6), (134, 16, 18), (196, 60, 40)), tr=((120, 86, 20), (250, 216, 110)), bead=(250, 210, 50), rib=((110, 50, 10), (206, 120, 40), (250, 206, 110)))}
    def paint(b, C):
        t3 = lambda k, s=4.0: b.hide(*(rgb(*c) for c in C[k]), s) * b.occ; sh = t3('sh'); a = np.arctan2(b.x, b.y); st = ss(0.5, 0.6, 0.5 + 0.5 * np.sin(a * 11 + (b.noise(4, 2, 5) - 0.5) * 9)) * ss(0.55, 0.62, 0.5 + 0.5 * np.sin(b.z * 17 + a * 2 + b.noise(3, 2, 8) * 5)); sh = mix(sh, rgb(*C['mk']), st * 0.9); sh = mix(sh, rgb(*C['sh'][0]), ss(0.93, 1.0, b.g) * 0.5); tr = b.metal(*(rgb(*c) for c in C['tr'])); tr = mix(tr, rgb(*C['cl'][0]), scroll(b, 0.06, 10, 3) * 0.8)
        cl = t3('cl') * (0.8 + 0.3 * b.strands(8.0, 5, (1, 1, 0.1), 22)); lg = t3('leg'); lg = mix(lg, rgb(*C['leg'][2]) * b.occ, ss(0.25, 0.0, b.g) * 0.4); return b.layer(cl, ((LEGS, cl), (HEAD, t3('rib')), (METAL, sh), (FIN, np.where(b.z < 1.4, lg, t3('rib'))), (CLOTH, cl), (LEATHER, tr), (BONE, b.horn(rgb(150, 110, 70), rgb(232, 196, 140), rgb(255, 240, 206))), (CLAW, b.horn(rgb(50, 26, 24), rgb(84, 50, 44), rgb(180, 150, 130))), (GLOW, rgb(*C['bead']) * (0.6 + 0.4 * b.occ)), (EYE, rgb(60, 230, 150) * one(b))))
    m.paint(FORM, coats(m, FORM, paint, PAL, 'slate'), strength=0.7)


def emperor(sword):
    m = Man(KK, OUT, 'Emperor', leg=2.75, sh=0.42, arm=1.45, w=1.15, ak=0.92, lk=0.82, hk=1.25, fk=1.05, wide=1.25, waist=0.72, toes=0, fingers=4, bend={'spine': 2, 'chest': 5, 'head': -4}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.12, brow=0.7, jaw=1.0, eye=(0.03, 0.011, 0.013)); hp = m.hp
    m.ball(hp(0, 0.045, 0.06), (0.165, 0.185, 0.185), CLOTH, 'head', g=0.6); tg(hp(0, 0.0, 0.18), (0, 0.15, 1), 0.14, 0.09, CLOTH, 'head'); m.ball(hp(0, -0.12, -0.085), (0.095, 0.075, 0.075), LEATHER, 'head', g=0.4)
    for k in range(5): tg(hp(0.036 * (k - 2), -0.175, -0.06), (0.1 * (k - 2), -0.1, -1), 0.11, 0.018, BONE, rings=3)
    for s, x in SIDES:
        N.panel(m.bits, [hp(0.13 * s, -0.04, 0.02), hp(0.15 * s, -0.12, -0.25), hp(0.14 * s, -0.17, -0.5), hp(0.12 * s, -0.16, -0.78)], 0.06, 0.02, CLOTH, ['head', 'head', 'chest', 'chest'], taper=0.1)
        H = [CH + V((0.17 * s, 0.14, 0.3)), CH + V((0.42 * s, 0.14, 0.48)), CH + V((0.52 * s, 0.1, 0.78)), CH + V((0.36 * s, 0.02, 1.1))]; pipe(m, [curve_(H, i / 13) for i in range(14)], lambda t: 0.115 * (1.05 - 0.97 * t ** 1.3) * (1 + 0.06 * math.cos(t * 50)), BONE, 'chest', sides=9)
        for i, (ox, oz, w, q) in enumerate(((0.08, 0.13, 0.34, 0.2), (0.16, 0.06, 0.36, 0.28), (0.22, -0.02, 0.33, 0.36))): m.shell(s, x, (ox, 0, oz), (w, w * 0.95, 0.075), METAL if i < 2 else LEATHER, q, 0.7 - 0.15 * i); 
        u = bh(f'upperarm.{x}'); [tg(u + V((0.22 * s, 0.14 * q, 0.08)), (1 * s, 0.4 * q, 0.0), 0.5, 0.15, METAL, f'upperarm.{x}', flat=0.4, bend=V((0, 0, -1)), bendk=0.4) for q in (-1, 0, 1)]
        m.cuff(f'lowerarm.{x}', 0.1, 0.98, 0.045, 0.085, METAL, sides=13); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + o, 0.05, 0.03, CLAW, f'lowerarm.{x}', sides=13) for t, o in ((0.12, 0.045), (0.96, 0.082))]; c, d, r = m.on(f'lowerarm.{x}', 0.1); tg(c + V((0, 0.08, 0.03)), (-0.4 * s, 0.9, 0.3), 0.3, 0.1, METAL, f'lowerarm.{x}')
        m.cuff(f'lowerleg.{x}', -0.05, 1.0, 0.05, 0.045, METAL, sides=13); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.05, 0.05, 0.028, CLAW, f'lowerleg.{x}', sides=13) for t in (0.0, 0.97)]; c, d, r = m.on(f'lowerleg.{x}', 0.12); [tg(c + V((0.07 * q, -r * 0.8, -0.05)), (0.4 * q, -0.4, 1), 0.46, 0.13, METAL, f'lowerleg.{x}', flat=0.4) for q in (-1, 1)]
        m.cuff(f'upperleg.{x}', 0.45, 0.95, 0.02, 0.05, LEATHER, sides=13); f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.12, 0.08), (0.12, 0.24, 0.1), LEATHER, f'toes.{x}', g=0.6); tg((f.x, f.y - 0.28, 0.07), (0, -1, 0.15), 0.2, 0.08, METAL, f'toes.{x}')
    m.belt(0.14, 0.13, CLAW, th=0.05); f = m.front(0, HP.z + 0.13) or HP; N.panel(m.bits, [f + V((0, -0.06, 0)), f + V((0, -0.13, -0.3)), f + V((0, -0.12, -0.72))], 0.17, 0.02, CLOTH, 'hips', taper=0.55); m.ball(f + V((0, -0.06, 0)), (0.07, 0.04, 0.07), METAL, 'hips', g=1)
    b_ = m.at(math.pi, HP.z + 0.1)[0] or HP; N.panel(m.bits, [b_ + V((0, 0.05, 0)), b_ + V((0, 0.12, -0.3)), b_ + V((0, 0.1, -0.8))], 0.2, 0.02, CLOTH, 'hips', taper=0.3)
    if sword:       # a slab of dark iron with a burning edge, cut like an arrowhead
        hl = m.staff(-0.28, 0.2, 0.035, CLAW); prof = [(-0.2, 0.2, 0.16), (-0.5, 0.5, 0.2), (-0.42, 0.42, 0.5), (-0.36, 0.36, 0.95), (-0.52, 0.52, 1.35), (-0.6, 0.6, 1.62), (-0.03, 0.03, 2.15)]; m.blade(hl, prof, GLOW, th=0.018); m.blade(hl, [(a * 0.55, b * 0.55, 0.2 + (y - 0.2) * 0.88) for a, b, y in prof], CLAW, th=0.05)
        for q in (-1, 1): tg(hl(0.05 * q, 0.16, 0), hl(q, -0.35, 0) - hl(0, 0, 0), 0.32, 0.06, BONE, 'hand.r', bend=hl(0, 1, 0) - hl(0, 0, 0), bendk=0.8)
        m.ball(hl(0, 1.32, 0.045), (0.07, 0.07, 0.09), EYE, 'hand.r')
    C = dict(pl=((110, 24, 8), (208, 70, 18), (244, 140, 60)), un=((44, 12, 74), (110, 34, 150), (170, 90, 206)), cl=((80, 6, 4), (186, 24, 14), (240, 80, 50)), eye=(255, 214, 120)) if sword else dict(pl=((64, 10, 70), (150, 34, 146), (222, 110, 210)), un=((70, 24, 22), (146, 62, 50), (206, 116, 86)), cl=((84, 6, 4), (180, 22, 14), (236, 76, 48)), eye=(240, 90, 255))
    def paint(b):
        t3 = lambda k, s=5.0: b.hide(*(rgb(*c) for c in C[k]), s) * b.occ; pl = t3('pl'); un = t3('un'); mus = un if sword else mix(b.hide(rgb(60, 34, 24), rgb(128, 86, 64), rgb(182, 138, 106)) * b.occ, un, 0.3); wr = ss(0.3, 0.8, np.sin(b.z * 48)) * (b.ax < 0.24) * (b.z > SP.z - 0.05) * (b.z < CH.z + 0.1); body = mix(mus, un if sword else rgb(236, 120, 40) * b.occ, wr * 0.8); body = np.where((b.z > CH.z + 0.1) & (b.ax < 0.3), t3('cl') if sword else mix(rgb(222, 110, 34) * b.occ, t3('cl'), ss(0.4, 0.6, np.sin(b.x * 60))), body); hand = b.hide(rgb(60, 46, 36), rgb(126, 104, 84), rgb(190, 166, 138)) * b.occ; body = np.where(b.ax > abs(bh('hand.l').x) - 0.02, hand, body)
        dk = b.metal(rgb(24, 20, 20), rgb(116, 96, 78)); return b.layer(body, ((LEGS, un), (HEAD, facepaint(b, m, hand, rgb(20, 10, 14), rgb(80, 50, 46))), (METAL, mix(pl, rgb(255, 220, 150), ss(0.9, 1, b.g) * 0.25)), (CLOTH, t3('cl') * (0.85 + 0.2 * b.strands(8.0, 5, (1, 1, 0.1), 20))), (LEATHER, un * 0.9), (CLAW, dk), (BONE, b.horn(rgb(60, 48, 34), rgb(112, 92, 66), rgb(196, 176, 140), 40)), (GLOW, mix(rgb(230, 40, 16), rgb(255, 210, 150), ss(0.35, 1.0, b.g)) * one(b)), (EYE, rgb(*C['eye']) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.8)
@form
def veknilash(): emperor(True)
@form
def veklor(): emperor(False)


if __name__ == '__main__': FORMS[FORM]()
