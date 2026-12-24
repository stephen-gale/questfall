# The folk of Zul'Gurub who share no other mob's body (KayKit's Barbarian rig, outkit.py, northhalls.py and corefolk.py's coils):
#
#   hakkar     the blood god: a red-scaled serpent with a man's trunk, a caged violet heart under black ribs, a feathered lizard's head
#              under a mane of blue plumes, wings of blue feathers on red arms, and for hands two black scythes that reach the ground.
#   arlokk     the panther's priestess in her other shape: a woman with a panther's head, claws and tail, night-blue fur, a red and iron
#              cuirass, iron shoulders and bracers.
#   jindo      the hexxer: a troll in violet plate edged with green, a tall fan of white bone over a skull mask with a beard of leaves,
#              carved wooden faces for shoulders, a staff of spines and skulls in violet fire.
#   withered   the withered mistress: a troll woman wound head to foot in grey linen, white hair in a knot.
#
#   python scripts/blender/gurubfolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png, the coats as <form>-<coat>_texture.png. (Briefs: models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_form = sys.argv[-1]
from corefolk import *
from corefolk import curve_, FORMS as _F
_F.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
PLATE = 17


def feather(m, p, d, L, w, pid, bone, bend=(0, 0, -1), bendk=0.3, part=None, rings=6): m.tg(p, d, L, w, pid, bone, part=part, flat=0.22, rings=rings, bend=V(bend), bendk=bendk, profile=lambda t: (0.55 + 0.75 * t) * (1 - t ** 5))


@form
def hakkar():
    TL = [(0, 0.0, 1.05), (0, -0.22, 0.66), (0, -0.34, 0.26), (0.02, 0.3, 0.2), (0.14, 0.95, 0.16), (0.45, 1.4, 0.13), (0.95, 1.6, 0.1)]; W = {}
    def bones(eb):
        h = eb['hips'].head.copy(); par = eb['hips']; c = eb['chest'].head
        for i in range(6): a = eb.new(f'tail_{i}'); a.head = V((h.x + TL[i][0], h.y + TL[i][1], TL[i][2] / TL[0][2] * h.z)); a.tail = V((h.x + TL[i + 1][0], h.y + TL[i + 1][1], TL[i + 1][2] / TL[0][2] * h.z)); a.parent = par; par = a
        for s, x in SIDES: p = V((0.16 * s, c.y + 0.24, c.z + 0.12)); q = p + V((1.45 * s, 0.35, 0.5)); e = eb.new(f'wing.{x}'); e.head, e.tail, e.parent = p, q, eb['chest']; W[x] = (V(p), V(q))
    m = Man(KK, OUT, 'Hakkar', bones=bones, leg=3.2, sh=0.36, arm=1.5, w=1.0, ak=0.92, lk=0.25, hk=0.6, fk=0.2, toes=0, spine=1.15, waist=0.72, hump=0.7, bend={'spine': -4, 'chest': 8, 'head': -4}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):      # a lizard's: long flat snout, jaws wide apart, a ridge over each eye
        hb(0, 0.06, 0.06, 0.12, 1.0, 1.25, 0.85); hb(0, -0.08, 0.05, 0.085, 1.0, 1.5, 0.75); hb(0, -0.21, 0.045, 0.062, 1.05, 1.5, 0.75); hb(0, -0.28, 0.06, 0.04, 1.2, 0.9, 0.9)
        hb(0, 0.02, -0.06, 0.085, 1.0, 1.1, 0.9); hb(0, -0.09, -0.115, 0.055, 1.15, 1.6, 0.6); hb(0, -0.2, -0.15, 0.042, 1.15, 1.5, 0.6)
        for s in (1, -1): hb(0.072 * s, -0.06, 0.105, 0.036, 0.9, 1.6, 0.8); hb(0.08 * s, 0.02, -0.0, 0.055, 0.7, 1.2, 1.3)
    m.head((0, -0.16, 0.16), sculpt, 1.55); hp = m.hp
    m.ball(hp(0, -0.09, -0.035), (0.1, 0.2, 0.07), MOUTH, 'head', g=0.2); tg(hp(0, -0.02, -0.06), (0, -1, -0.15), 0.3, 0.05, MOUTH, flat=0.4, bend=V((0, 0, 1)), bendk=0.6)
    for s, x in SIDES:
        m.ball(hp(0.083 * s, -0.1, 0.075), (0.026, 0.036, 0.022), EYE, 'head', g=1)
        for k in range(6): tg(hp((0.062 - 0.004 * k) * s, -0.07 - 0.04 * k, 0.02), (0.15 * s, -0.1, -1), 0.1 if k in (2, 5) else 0.065, 0.017, BONE, rings=3); tg(hp((0.06 - 0.005 * k) * s, -0.05 - 0.036 * k, -0.095 - 0.009 * k), (0.1 * s, -0.1, 1), 0.085 if k == 5 else 0.055, 0.015, BONE, rings=3)
        for a, L, w in (((0.07, 0.03, 0.12), 0.4, 0.05), ((0.1, 0.08, 0.05), 0.34, 0.045), ((0.1, 0.1, -0.04), 0.26, 0.04)): tg(hp(a[0] * s, a[1], a[2]), (0.65 * s, 1, 0.55 + a[2] * 4), L, w, CLAW, bend=V((0, -0.2, 1)), bendk=0.8, rings=7)
        tg(hp(0.035 * s, -0.27, 0.085), (0.3 * s, -0.4, 1), 0.13, 0.022, CLAW, rings=4)
    # the mane: blue plumes brow to loins, longest behind the skull
    for i in range(3):
        for k in range(9 - i): u = (k - (8 - i) / 2) / ((8 - i) / 2); feather(m, hp(0.09 * u, 0.09 + 0.04 * i, 0.12 - 0.05 * i - 0.05 * u * u), (0.85 * u, 0.75 + 0.25 * i, 1.0 - 0.45 * i - 0.5 * abs(u)), 0.62 - 0.06 * i - 0.12 * abs(u), 0.085, HAIR, 'head', bend=(0, 0.6, -0.5), bendk=0.5, part=m.hair)
    for j in range(7):
        z = HD.z - 0.02 - (HD.z - HP.z) * j / 6.5; p = K.hit(m.btree, V((0, 4, z)), V((0, -1, 0)))[0]
        if p: [feather(m, p + V((0.07 * q, -0.02, 0)), (0.5 * q, 0.9, -0.35), 0.52 - 0.02 * j, 0.09, HAIR, 'chest' if j < 3 else 'spine' if j < 5 else 'hips', part=m.hair) for q in (-1, 0, 1)]
    # the heart, caged
    f = m.front(0, SP.z + 0.24) or CH; m.ball(f + V((0, 0.06, 0)), (0.17, 0.13, 0.24), GLOW, 'spine', g=0.6)
    for k in range(4):
        z = SP.z + 0.44 - 0.13 * k
        for s in (1, -1): p, q = m.at(1.1 * s, z); p = p or V((0.25 * s, 0, z)); pipe(m, [curve_([p + V((-0.02 * s, 0.05, 0.02)), V((0.23 * s, f.y - 0.09, z + 0.03)), V((0.11 * s, f.y - 0.17, z - 0.01)), V((0.02 * s, f.y - 0.12, z - 0.06))], i / 9) for i in range(10)], lambda t: 0.042 * (1 - 0.9 * t ** 2), CLAW, 'spine', sides=7)
    # collar: red blades edged in gold, two standing high; the gorget; the loin flaps
    for s, x in SIDES:
        for (dx, dy, dz), d, L, w in (((0.13, 0.02, 0.0), (0.75, -0.1, 1), 0.66, 0.13), ((0.24, 0.05, -0.02), (1, 0.05, 0.6), 0.58, 0.13), ((0.32, 0.0, -0.09), (1, -0.1, 0.12), 0.46, 0.12)):
            p = HD + V((dx * s, dy, dz - 0.03)); d = V((d[0] * s, d[1], d[2])); [tg(p + o, d, L * k, w * k, pid, 'chest', flat=0.28, bend=V((0, 0, 1)), bendk=0.7, rings=8, profile=lambda t: (0.75 + 0.6 * t) * (1 - t ** 2.6)) for pid, k, o in ((METAL, 1.0, V((0, 0.012, 0))), (CLOTH, 0.84, V((0, -0.022, 0.01))))]
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.05), (0.2, 0.22, 0.12), METAL, 0.4, 0.7); m.shell(s, x, (0.07, -0.01, 0.075), (0.17, 0.19, 0.105), CLOTH, 0.4, 0.6)
        for t in (0.35, 0.8): c, d, r = m.on(f'upperarm.{x}', t); tg(c + V((0, 0.02, r * 0.8)), (0.5 * s, 0.35, 1), 0.36, 0.05, CLAW, f'upperarm.{x}', bend=V((s, 0, 0)), bendk=0.8)
        # the scythes, out from the elbow
        e, h = bh(f'lowerarm.{x}'), bt(f'hand.{x}'); d = (h - e).normalized(); L = 2.75
        P = [e + d * (L * t) + V((0, -0.34 * math.sin(math.pi * t) + 0.02, 0)) for t in np.linspace(0, 1, 15)]; w = lambda t: 0.115 * (0.85 + 0.55 * t - 1.35 * t ** 2.6) + 0.006; pipe(m, P, w, PLATE, [f'lowerarm.{x}'], sides=8, flat=0.5)
        for t in (0.05, 0.16, 0.27): tg(e + d * (L * t) + V((0, 0.05, 0.03)), (0.55 * s, 0.9, 0.35), 0.42 - 0.5 * t, 0.055, CLAW, f'lowerarm.{x}', bend=d, bendk=0.7)
        a_ = 0.62 * s; p = m.at(a_, HP.z + 0.16)[0] or HP
        for pid, k, o in ((METAL, 1.0, 0.0), (CLOTH, 0.82, 0.022)): q = V((math.sin(a_), -math.cos(a_), 0)); N.panel(m.bits, [p + q * (0.05 + o), p + q * (0.16 + o) + V((0, 0, -0.24)), p + q * (0.22 + o) + V((0, 0, -0.62 * k))], 0.17 * k, 0.018, pid, 'hips', taper=0.75)
        # the wings: a red arm, one white claw, two ranks of blue feathers
        A, T = W[x]; D = T - A; pipe(m, [curve_([A, A.lerp(T, 0.35) + V((0, 0, 0.14)), A.lerp(T, 0.72) + V((0, 0, 0.12)), T], i / 11) for i in range(12)], lambda t: 0.105 * (1 - 0.55 * t), LEGS, f'wing.{x}', sides=9); tg(T, D.normalized() + V((0, -0.3, -0.25)), 0.3, 0.06, BONE, f'wing.{x}', bend=V((0, -0.3, -1)), bendk=0.8)
        for j, (n_, L0, L1, w) in enumerate(((11, 1.05, 1.0, 0.12), (10, 0.62, 0.6, 0.1), (9, 0.34, 0.34, 0.09))):
            for k in range(n_): t = (k + 0.4) / n_; o = A.lerp(T, t) + V((0, 0.03 - 0.045 * j, 0.1 * math.sin(math.pi * t))); feather(m, o, (s * (-0.15 + 1.05 * t), 0.22, -1 + 0.45 * t), (L0 + (L1 - L0) * t) * (1 + 0.2 * math.sin(math.pi * t)), w, WING, f'wing.{x}', bend=(s, 0, 0), bendk=0.25)
    ring(m.bits, HD + V((0, 0.0, 0.03)), m.up, 0.15, 0.08, 0.04, METAL, 'chest', sides=18); m.belt(0.17, 0.09, METAL, th=0.045)
    P = coil(m, TL, lambda t: float(np.interp(t, [0, 0.1, 0.25, 0.4, 0.55, 0.8, 1], [0.27, 0.31, 0.35, 0.34, 0.26, 0.14, 0.02])), low=0.3)
    for i in range(20, 26): [feather(m, P[i] + V((0, 0, 0.05)), (0.7 * q + 0.35, 0.8, 0.75), 0.62, 0.1, HAIR, 'tail_5', part=m.hair, bendk=0.2) for q in (-1, 0, 1)] if i % 2 else None
    O.key('Idle', lambda t: {f'wing.{x}': ((0, 1, 0), s * 6 * O.S(t)) for s, x in SIDES}); O.key('Running_A', lambda t: {f'wing.{x}': ((0, 1, 0), s * 14 * O.S(t)) for s, x in SIDES}); O.key('Hit_A', lambda t: {f'wing.{x}': ((0, 1, 0), s * 16 * O.S(t, 0.5)) for s, x in SIDES})
    O.key('1H_Melee_Attack_Chop', lambda t: {f'wing.{x}': ((0, 1, 0), -s * 26 * O.S(min(1, t * 1.2), 0.5)) for s, x in SIDES}); O.key('Death_A', lambda t: {f'wing.{x}': ((0, 1, 0), s * 44 * float(ss(0.1, 0.8, t))) for s, x in SIDES})
    def paint(b):
        T = (rgb(92, 8, 16), rgb(190, 30, 38), rgb(244, 112, 96)); sc = 0.5 + 0.5 * np.sin(b.x * 46 + b.z * 26) * np.sin(b.z * 46 - b.x * 26 + b.y * 40); red = b.hide(*T, 5.0) * b.occ * (0.78 + 0.32 * sc)
        pk = b.hide(rgb(150, 50, 50), rgb(226, 124, 104), rgb(255, 196, 166), 5.0) * b.occ; body = mix(red, pk, ss(0.0, 0.35, b.front) * ss(HP.z + 0.1, HP.z + 0.4, b.z)); vi = b.hide(rgb(40, 20, 110), rgb(96, 58, 196), rgb(176, 140, 250)) * b.occ; el = abs(bh('lowerarm.l').x); body = mix(body, vi, ss(el - 0.22, el - 0.02, b.ax)); body = mix(body, vi, ss(0.3, 0.12, np.sqrt((b.x / 1.0) ** 2 + ((b.z - SP.z - 0.24) / 1.5) ** 2)) * ss(0, 0.3, b.front))
        saw = np.mod(b.z * 8.5 + b.y * 2, 1); tan = mix(b.hide(rgb(70, 56, 44), rgb(150, 132, 108), rgb(206, 190, 160), 4.0), rgb(40, 30, 26), ss(0.82, 1.0, saw) * 0.6) * b.occ; fr = ss(0.05, 0.3, b.front) * ss(0.2, 0.16, b.ax) * (b.y < HP.y + 0.05); tail = mix(red, tan, fr); wing = b.z > HP.z + 0.35
        hd = mix(pk, red, ss(0.0, 0.6, b.up) * 0.75); bl = lambda: mix(mix(rgb(14, 60, 170), rgb(40, 150, 226), b.g), rgb(150, 226, 250), ss(0.7, 1, b.g) * 0.6) * (0.5 + 0.5 * b.occ)
        gd = b.metal(rgb(116, 84, 30), rgb(250, 220, 130)); blk = b.horn(rgb(10, 12, 18), rgb(34, 40, 52), rgb(116, 128, 148))
        return b.layer(body, ((LEGS, np.where(wing, red, tail)), (HEAD, hd), (HAIR, bl()), (WING, bl()), (CLAW, blk), (PLATE, mix(blk, rgb(150, 162, 180), ss(0.6, 1.0, np.abs(b.up)) * 0.25)), (METAL, gd), (CLOTH, b.hide(rgb(80, 4, 10), rgb(168, 18, 28), rgb(226, 70, 60)) * b.occ), (BONE, b.horn(rgb(170, 150, 116), rgb(236, 224, 196), rgb(255, 252, 240))), (MOUTH, rgb(96, 10, 24) * one(b)), (GLOW, mix(rgb(96, 40, 230), rgb(190, 130, 255), ss(0.3, 0.8, b.noise(6, 2, 3))) * one(b)), (EYE, rgb(255, 214, 90) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.8)


@form
def arlokk():
    m = Man(KK, OUT, 'Arlokk', leg=2.75, sh=0.3, arm=1.45, w=0.92, ak=0.84, lk=0.84, hk=1.5, fk=1.55, waist=0.8, female=True, digi=0.8, wide=1.35, toes=3, fingers=4, hump=0.3, bend={'spine': 4, 'chest': 8, 'head': -8}, more=trunk); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.03, 0.05, 0.135, 1.0, 1.05, 0.95); hb(0, -0.08, -0.01, 0.09, 1.05, 1.0, 0.85); hb(0, -0.15, -0.025, 0.058, 1.05, 1.1, 0.8); hb(0, -0.14, 0.03, 0.036, 0.9, 1.5, 0.8); hb(0, -0.1, -0.1, 0.062, 0.95, 1.1, 0.75)
        for s in (1, -1): hb(0.04 * s, -0.17, -0.045, 0.036, 1.0, 0.9, 0.85); hb(0.09 * s, -0.03, -0.045, 0.058, 0.9, 1, 1.15); hb(0.055 * s, -0.115, 0.082, 0.034, 1.2, 0.8, 0.6); hb(0.055 * s, -0.135, 0.045, 0.025, 1.2, 0.8, 0.7, neg=True)
    m.head((0, -0.07, 0.17), sculpt, 1.4); hp = m.hp; m.eyes(0.055, 0.045, (0.026, 0.012, 0.017), -0.35); m.ball(hp(0, -0.192, 0.0), (0.03, 0.02, 0.018), MOUTH, 'head', g=1); m.ball(hp(0, -0.16, -0.075), (0.06, 0.04, 0.022), MOUTH, 'head', g=0)
    for s, x in SIDES:
        tg(hp(0.095 * s, 0.03, 0.12), (0.42 * s, 0.05, 1), 0.27, 0.085, HEAD, flat=0.4, rings=6, profile=lambda t: 1 - t ** 1.7); tg(hp(0.093 * s, 0.005, 0.13), (0.42 * s, 0.03, 1), 0.2, 0.055, FIN, flat=0.35, rings=5)
        tg(hp(0.038 * s, -0.185, -0.055), (0.05 * s, -0.15, -1), 0.1, 0.02, BONE); tg(hp(0.036 * s, -0.17, -0.09), (0.05 * s, -0.2, 1), 0.06, 0.016, BONE)
        for k in range(4): tg(hp(0.1 * s, 0.0, -0.03 - 0.03 * k), (0.8 * s, 0.1, -0.7), 0.13, 0.04, HEAD, flat=0.5, rings=4)
        m.shell(s, x, (0.05, 0, 0.06), (0.22, 0.25, 0.1), LEATHER, 0.45, 0.4, seg=9, rings=5); m.shell(s, x, (0.13, -0.01, -0.02), (0.2, 0.24, 0.1), METAL, 0.8, 0.4, seg=9, rings=5); u = bh(f'upperarm.{x}'); tg(u + V((-0.02 * s, 0.0, 0.14)), (-0.05 * s, 0, 1), 0.42, 0.15, METAL, 'chest', flat=0.4, rings=6, profile=lambda t: 1 - t ** 2.2)
        m.cuff(f'lowerarm.{x}', 0.35, 1.0, 0.02, 0.045, METAL, sides=15); m.cuff(f'lowerarm.{x}', 0.5, 0.82, 0.04, 0.055, CLOTH, sides=15)
    m.claws(0.24, 0.052, n=4, spread=0.13); m.toeclaws(0.22, 0.062)
    m.belt(0.13, 0.13, METAL, th=0.04); f = m.front(0, HP.z + 0.1) or HP; N.panel(m.bits, [f + V((0, -0.045, 0.02)), f + V((0, -0.08, -0.2)), f + V((0, -0.07, -0.5))], 0.16, 0.02, CLOTH, 'hips', taper=0.5); N.panel(m.bits, [f + V((0, -0.06, 0.03)), f + V((0, -0.09, -0.07)), f + V((0, -0.08, -0.2))], 0.19, 0.02, METAL, 'hips', taper=0.8)
    b_ = m.at(math.pi, HP.z + 0.05)[0] or HP; pipe(m, [curve_([b_ + V((0, -0.04, 0)), b_ + V((0.03, 0.25, -0.12)), b_ + V((0.18, 0.42, -0.5)), b_ + V((0.45, 0.5, -0.62)), b_ + V((0.62, 0.5, -0.4))], i / 13) for i in range(14)], lambda t: 0.06 * (1 - 0.35 * t), HEAD, 'hips', sides=8)
    def paint(b):
        fr = b.fur(rgb(10, 10, 30), rgb(32, 34, 78), rgb(80, 88, 146)); pale = b.fur(rgb(40, 46, 82), rgb(88, 102, 148), rgb(160, 174, 208)); z = b.z - CH.z; f = ss(0, 0.3, b.front)
        far = abs(bh('hand.l').x); body = mix(fr, pale, ss(far - 0.05, far + 0.15, b.ax) * 0.6); iron = b.metal(rgb(58, 54, 66), rgb(196, 192, 206)); red = b.hide(rgb(72, 8, 16), rgb(158, 28, 42), rgb(214, 84, 88), 6.0) * b.occ
        top = CH.z + 0.24; on = (b.ax < 0.27) * (b.z > HP.z + 0.02) * (b.z < top); body = np.where(on > 0, red, body); mid = np.abs(b.ax - 0.1 - 0.02 * np.sin(b.z * 9)); body = np.where(on * (b.ax < 0.09) > 0, iron * 0.8, body); body = np.where(on * (mid < 0.018) > 0, iron, body); body = np.where((np.abs(b.z - top) < 0.018) * (b.ax < 0.27) > 0, iron, body)
        legs = mix(fr, pale, ss(0.32, 0.1, b.z) * 0.7); HC, k = m.HC, m.hs; hd = mix(fr, pale, ss(0.1, 0.03, b.ax / k) * ss(-0.1, -0.16, (b.y - HC.y) / k) * 0.55); hd = mix(hd, rgb(8, 8, 22), np.exp(-(((b.ax - 0.055 * k) / (0.034 * k)) ** 2 + ((b.z - HC.z - 0.045 * k) / (0.022 * k)) ** 2)) * f * 0.85)
        return b.layer(body, ((LEGS, legs), (HEAD, hd), (METAL, iron), (LEATHER, b.metal(rgb(52, 46, 60), rgb(152, 146, 166))), (CLOTH, red), (FIN, rgb(96, 70, 96) * b.occ), (MOUTH, mix(rgb(70, 10, 22) * one(b), rgb(196, 120, 120) * one(b), b.g)), (CLAW, b.horn(rgb(90, 80, 130), rgb(180, 170, 214), rgb(255, 250, 255))), (BONE, b.horn(rgb(190, 176, 150), rgb(244, 236, 214), rgb(255, 255, 250))), (EYE, rgb(255, 190, 50) * one(b))))
    m.paint(FORM, paint, strength=0.6)


def trollface(m, k, at, female=False):
    def sculpt(hb):
        hb(0, 0.05, 0.06, 0.135 if female else 0.15, 0.95, 1.15, 0.95); hb(0, -0.05, -0.05, 0.1, 1.0, 1.0, 1.1); hb(0, -0.09, -0.14, 0.07, 1.1, 1.0, 0.8); hb(0, -0.16, 0.0, 0.028, 1, 1, 1.9); hb(0, -0.185, -0.045, 0.032, 1, 1.15, 0.9)
        for s in (1, -1): hb(0.06 * s, -0.13, 0.045, 0.038, 1.5, 0.85, 0.62); hb(0.055 * s, -0.155, 0.005, 0.03, 1.1, 0.9, 0.8, neg=True); hb(0.085 * s, -0.08, -0.05, 0.042)
    m.head(at, sculpt, k)
def ears(m, L=0.42, w=0.07, pid=HEAD):
    for s in (1, -1): m.tg(m.hp(0.11 * s, 0.05, 0.02), (0.9 * s, 0.35, 0.5), L, w, pid, flat=0.32, bend=V((0.2 * s, 0.3, 0.3)), bendk=0.4, sides=8, rings=8, profile=lambda t: 0.55 + 1.0 * t - 1.55 * t ** 2.4)


@form
def jindo():
    m = Man(KK, OUT, 'Jindo', leg=3.2, sh=0.36, arm=1.5, w=0.98, ak=0.9, lk=0.76, hk=1.15, fk=1.35, waist=0.68, wide=1.5, toes=2, fingers=3, hump=0.6, bend={'spine': 6, 'chest': 16, 'head': -16}); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    trollface(m, 1.2, (0, -0.12, 0.13)); hp = m.hp; ears(m, 0.5, 0.075)
    # the mask: a skull's face under a crown of three tall bone slabs in a black frame, leaves for a beard
    m.ball(hp(0, -0.13, 0.01), (0.15, 0.09, 0.17), BONE, 'head', g=0.6); [m.ball(hp(0.055 * s, -0.2, 0.04), (0.042, 0.03, 0.034), MOUTH, 'head', g=0) for s in (1, -1)]; [m.ball(hp(0.055 * s, -0.222, 0.04), 0.016, EYE, 'head', g=1) for s in (1, -1)]; tg(hp(0, -0.215, 0.0), (0, -0.4, -1), 0.13, 0.03, BONE, rings=4)
    for k in range(5): tg(hp(0.028 * (k - 2), -0.195, -0.065), (0, -0.05, -1), 0.1, 0.022, BONE, sides=5, rings=3)
    for k in (-1, 0, 1):
        o = hp(0.115 * k, -0.07 - 0.02 * (k == 0), 0.12); d = V((0.16 * k, 0.12, 1)); L = 0.74 if k == 0 else 0.68
        for pid, q, y in ((PLATE, 1.0, 0.02), (BONE, 0.84, -0.012)): N.panel(m.bits, [o + V((0, y, 0)), o + d * (L * 0.5 * q) + V((0, y, 0.02)), o + d * (L * q) + V((0, y + 0.05, 0.03))], 0.098 * q, 0.02, pid, 'head', taper=-0.45)
    for s in (1, -1): tg(hp(0.15 * s, -0.06, 0.1), (0.42 * s, 0.1, 1), 0.98, 0.045, PLATE, 'head', bend=V((-0.4 * s, 0, 0.6)), bendk=0.5, rings=7); tg(hp(0.12 * s, -0.17, -0.06), (0.8 * s, -0.7, -0.5), 0.3, 0.036, BONE, bend=V((0, 0, 1)), bendk=1.2)
    for k in range(13): a = -2.0 + 4.0 * k / 12; tg(hp(0.13 * math.sin(a), -0.05 - 0.1 * math.cos(a), -0.05), (0.8 * math.sin(a), -0.4 * math.cos(a), -0.75 + 0.5 * abs(math.sin(a))), 0.36, 0.06, FUR, part=m.hair, flat=0.35, bend=V((0, 0, -1)), bendk=0.6)
    [tg(hp(0.1 * k, -0.02, 0.62 - 0.05 * abs(k)), (0.3 * k, -0.1, 1), 0.26, 0.05, FUR, part=m.hair, flat=0.35) for k in (-1.4, 0, 1.4)]
    for s, x in SIDES:
        # carved wooden shields for shoulders, a face cut in each, white plumes under
        u = bh(f'upperarm.{x}'); c = u + V((0.1 * s, 0.0, 0.2)); ax = V((0.5 * s, -0.42, 0.75)).normalized(); K.lathe(m.bits, c, ax, [(-0.03, 0), (-0.03, 0.34), (0.02, 0.36), (0.07, 0.3), (0.1, 0.0)], WOOD_, f'upperarm.{x}', sides=9); u_, w_ = K.frame(ax); w_ = V((0, 0, 1)) - ax * ax.z; w_.normalize(); u_ = w_.cross(ax)
        for q in (1, -1): m.ball(c + ax * 0.09 + u_ * 0.12 * q + w_ * 0.06, (0.06, 0.05, 0.035), MOUTH, f'upperarm.{x}', g=0)
        m.ball(c + ax * 0.085 - w_ * 0.13, (0.12, 0.05, 0.04), MOUTH, f'upperarm.{x}', g=0)
        for k in range(5): feather(m, c + V((0.13 * s, 0.13 * (k - 2), -0.08)), (0.9 * s, 0.25 * (k - 2), -0.55), 0.42, 0.075, HAIR, f'upperarm.{x}', part=m.hair)
        m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.045, 0.075, CLOTH, sides=13); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + o, 0.07, 0.03, METAL, f'lowerarm.{x}', sides=13) for t, o in ((0.05, 0.045), (0.97, 0.07))]; c, d, r = m.on(f'lowerarm.{x}', 0.0); tg(c + V((0, 0.06, 0.04)), (-0.2 * s, 0.8, 0.6), 0.26, 0.08, METAL, f'lowerarm.{x}')
        m.cuff(f'lowerleg.{x}', -0.02, 0.92, 0.055, 0.085, METAL, sides=13); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + o, 0.07, 0.03, PLATE, f'lowerleg.{x}', sides=13) for t, o in ((0.02, 0.055), (0.92, 0.085))]; c, d, r = m.on(f'lowerleg.{x}', 0.0); m.ball(c + V((0, -r - 0.03, 0.02)), (0.1, 0.06, 0.12), METAL, f'lowerleg.{x}', g=0.9)
        c, d, r = m.on(f'lowerleg.{x}', 0.5); m.ball(c + V((0, -r - 0.075, 0)), (0.035, 0.02, 0.12), BONE, f'lowerleg.{x}', g=0.7)
        for t in (0.3, 0.75): c, d, r = m.on(f'upperleg.{x}', t); ring(m.bits, c, d, r + 0.02, 0.05, 0.025, METAL, f'upperleg.{x}', sides=13)
    ring(m.bits, HD + V((0, -0.03, 0.0)), m.up, 0.2, 0.11, 0.05, HAIR, 'chest', sides=18); m.belt(0.14, 0.12, PLATE, th=0.05); m.belt(0.14, 0.04, METAL, th=0.07); rag(m, 11, 0.26, 0.17, METAL, 0.03)
    for z in (SP.z + 0.12, CH.z + 0.02): m.band(z, 0.05, METAL, 'chest' if z > SP.z + 0.2 else 'spine', th=0.03)
    m.toeclaws(0.08, 0.06, 2, pid=PLATE)
    hl = m.staff(-0.9, 1.05, 0.036, WING); d = hl(0, 1, 0) - hl(0, 0, 0)
    for i in range(8): y = 0.3 + 0.1 * i; [tg(hl(0.02 * q, y, 0), hl(q, 0.55, 0) - hl(0, 0, 0), 0.2 - 0.008 * i, 0.028, WING, 'hand.r', bend=d, bendk=0.6, rings=5) for q in ((-1, 1) if i % 2 else (1,))]
    sk = hl(0, 1.2, 0); m.ball(sk, (0.13, 0.15, 0.14), WING, 'hand.r', g=0.8); m.ball(sk + V((0, 0, 0)) + (hl(0, 0, 1) - hl(0, 0, 0)) * 0.02 - d * 0.1, 0.09, WING, 'hand.r', g=0.6)
    for q in (-1, 1): tg(sk + d * 0.05, hl(q, 0.2, 0) - hl(0, 0, 0), 0.42, 0.05, WING, 'hand.r', bend=d, bendk=1.4, rings=8); [m.ball(sk + (hl(0.055 * e, 0.01, 0.125 * q) - hl(0, 0, 0)), 0.035, GLOW, 'hand.r', g=1) for e in (-1, 1)]
    for k in range(7): a = k * 1.7; tg(hl(0.04 * math.cos(a), 0.5 + 0.09 * k, 0.04 * math.sin(a)), d, 0.22, 0.03, GLOW, 'hand.r', rings=4)
    def paint(b):
        pu = b.metal(rgb(40, 18, 54), rgb(138, 88, 164)); gr = b.metal(rgb(14, 48, 36), rgb(112, 190, 140)); sk = b.hide(rgb(70, 104, 130), rgb(140, 182, 204), rgb(204, 232, 242)) * b.occ; h = abs(bh('hand.l').x); body = mix(pu, gr, ss(0.62, 0.8, np.sin(b.z * 24)) * (b.ax < 0.3) * 0.8); body = np.where(b.ax > h - 0.06, sk, body); studs = ss(0.8, 0.95, np.sin(b.x * 34) * np.sin(b.z * 34)); body = mix(body, rgb(214, 196, 226), studs * (b.ax <= h - 0.06) * 0.7)
        leg = np.where(b.z < bt('lowerleg.l').z + 0.1, sk, mix(pu, rgb(214, 196, 226), studs * 0.7)); blk = b.metal(rgb(10, 12, 14), rgb(76, 82, 86)); wo = b.hide(rgb(110, 60, 20), rgb(206, 142, 66), rgb(246, 200, 122), 7.0) * b.occ; wo = mix(wo, rgb(120, 70, 28), ss(0.7, 0.95, np.sin(b.z * 60 + b.noise(4, 2, 3) * 8)) * 0.4); bn = b.horn(rgb(170, 158, 130), rgb(242, 236, 218), rgb(255, 255, 250)); bn = mix(bn, rgb(180, 160, 120), ss(0.75, 0.95, np.sin(b.x * 90)) * 0.25)
        return b.layer(body, ((LEGS, leg), (HEAD, sk), (BONE, bn), (PLATE, blk), (CLOTH, pu), (METAL, gr), (FUR, b.fur(rgb(36, 96, 12), rgb(104, 184, 34), rgb(190, 240, 96))), (HAIR, b.fur(rgb(110, 130, 158), rgb(206, 220, 236), rgb(255, 255, 255))), (WOOD_, wo), (WING, b.horn(rgb(120, 70, 60), rgb(216, 170, 130), rgb(255, 230, 196))), (MOUTH, rgb(18, 10, 14) * one(b)), (GLOW, mix(rgb(130, 50, 230), rgb(214, 160, 255), b.g) * one(b)), (EYE, rgb(210, 130, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.8)
WOOD_ = LEATHER


@form
def withered():
    m = Man(KK, OUT, 'Withered', leg=2.7, sh=0.25, arm=1.42, w=0.84, ak=0.68, lk=0.78, hk=0.95, fk=1.15, waist=0.74, female=True, toes=2, fingers=3, bend={'spine': 3, 'chest': 6, 'head': -4}, more=trunk); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    trollface(m, 1.08, (0, -0.05, 0.16), True); hp = m.hp; ears(m, 0.34, 0.055); m.eyes(0.052, 0.008, (0.022, 0.01, 0.012), -0.2)
    for s in (1, -1): tg(hp(0.05 * s, -0.12, -0.135), (0.5 * s, -0.6, 0.3), 0.12, 0.022, BONE, bend=V((0, 0, 1)), bendk=0.8)
    K.ellipsoid(m.hair, hp(0, 0.06, 0.09), (0.15, 0.16, 0.13), HAIR, 'head', seg=14, rings=9, g=0.6); m.ball(hp(0, 0.12, 0.23), (0.07, 0.07, 0.08), HAIR, 'head', g=0.7)
    for k in range(9): a = math.tau * k / 9; tg(hp(0, 0.12, 0.27), (0.5 * math.sin(a), 0.6 * math.cos(a) + 0.5, 1.0), 0.34, 0.05, HAIR, part=m.hair, bend=V((0, 0.3, -1)), bendk=2.2, flat=0.6)
    for s in (1, -1): [tg(hp((0.115 + 0.01 * k) * s, -0.04 + 0.05 * k, 0.07), (0.3 * s, -0.15 + 0.1 * k, -1), 0.5 - 0.05 * k, 0.045, HAIR, part=m.hair, flat=0.55, bend=V((0, 0, -1)), bendk=0.3) for k in range(3)]
    wr = lambda s: 0.01 + 0.005 * math.sin(s)
    for z, t in ((CH.z + 0.13, 0.03), (CH.z + 0.02, -0.03), (SP.z + 0.17, 0.025), (SP.z + 0.05, -0.02), (SP.z - 0.07, 0.03)): m.band(z, 0.085, CLOTH, 'chest' if z > SP.z + 0.18 else 'spine', th=wr(z * 40), tilt=t)
    m.belt(0.1, 0.09, CLOTH, th=0.018); m.belt(0.0, 0.09, CLOTH, th=0.014)
    for s, x in SIDES:
        for b_, ts in ((f'upperarm.{x}', (0.4, 0.68, 0.94)), (f'lowerarm.{x}', (0.15, 0.42, 0.68, 0.94)), (f'upperleg.{x}', (0.3, 0.55, 0.8)), (f'lowerleg.{x}', (0.02, 0.22, 0.42, 0.62, 0.82))):
            for t in ts: c, d, r = m.on(b_, t); ring(m.bits, c, d + V((0.12 * math.sin(t * 30), 0.12 * math.cos(t * 23), 0.1 * math.sin(t * 17))), r - 0.004, 0.07, wr(t * 50), CLOTH, b_, sides=12)
        c, d, r = m.on(f'lowerarm.{x}', 0.8); N.panel(m.bits, [c + V((0, 0, -r)), c + V((0, 0.03, -r - 0.17)), c + V((0.02 * s, 0.02, -r - 0.36))], 0.04, 0.012, CLOTH, f'lowerarm.{x}', taper=0.3)
    c = m.front(0.12, HP.z) or HP; N.panel(m.bits, [c + V((0, -0.02, 0)), c + V((0.03, -0.05, -0.3)), c + V((0.02, -0.03, -0.55))], 0.045, 0.012, CLOTH, 'hips', taper=0.3)
    m.claws(0.09, 0.028, n=3, spread=0.06, droop=0.6)
    def paint(b):
        li = b.hide(rgb(74, 74, 68), rgb(166, 166, 154), rgb(222, 222, 208), 7.0) * b.occ; st = np.sin(b.z * 62 + 5 * np.sin(b.x * 7) + b.noise(3, 2, 5) * 5); w = mix(li, rgb(70, 64, 58), ss(0.55, 0.95, st) * 0.7); w = mix(w, rgb(120, 84, 66), ss(0.62, 0.85, b.noise(2.5, 2, 8)) * 0.35); arms = mix(li, rgb(70, 64, 58), ss(0.55, 0.95, np.sin(b.x * 62 + b.noise(3, 2, 5) * 5)) * 0.7); sk = b.hide(rgb(58, 74, 78), rgb(120, 142, 144), rgb(178, 198, 196)) * b.occ
        body = np.where(b.ax > 0.3, arms, w); body = np.where(b.ax > abs(bh('hand.l').x) - 0.02, sk, body); body = np.where((b.z > CH.z + 0.27) * (b.ax < 0.13) > 0, sk, body); HC, k = m.HC, m.hs; hd = mix(sk, rgb(20, 22, 26), np.exp(-(((b.ax - 0.053 * k) / (0.034 * k)) ** 2 + ((b.z - HC.z - 0.008 * k) / (0.024 * k)) ** 2)) * ss(0.1, 0.5, b.front) * 0.85); hd = mix(hd, rgb(50, 40, 44), np.exp(-((b.x / (0.05 * k)) ** 2 + ((b.z - HC.z + 0.105 * k) / (0.009 * k)) ** 2)) * ss(0.1, 0.5, b.front) * 0.8)
        return b.layer(body, ((LEGS, np.where(b.z < 0.16, sk, w)), (HEAD, hd), (HAIR, b.fur(rgb(110, 126, 142), rgb(204, 216, 226), rgb(255, 255, 255))), (CLOTH, mix(li, rgb(90, 82, 74), ss(0.5, 0.8, b.noise(5, 2, 4)) * 0.4)), (BONE, b.horn(rgb(150, 140, 110), rgb(222, 214, 186), rgb(255, 250, 236))), (CLAW, b.horn(rgb(30, 30, 34), rgb(80, 80, 84), rgb(150, 150, 150))), (EYE, rgb(230, 240, 210) * one(b))))
    m.paint(FORM, paint, strength=0.4)


if __name__ == '__main__': FORMS[FORM]()
