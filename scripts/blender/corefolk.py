# The folk of the Molten Core and Blackwing Lair who share no other mob's body (KayKit's Barbarian rig, outkit.py and northhalls.py):
#
#   flamewaker   Ragnaros's servants: a great-shouldered man of scales to the waist and a serpent below it, two tall ringed horns off the
#                brow, two more curling from the shoulders, thorns out of the forearms, banded whiskers to the belt, a forked staff. His
#                coats are the captains: lucifron, gehennas, shazzrah, sulfuron, majordomo.
#   moltengiant  a mountain walking: slabs of black rock with fire in every crack, a square bearded head sunk between the shoulders.
#                (golemagg: his darker coat.)
#   ragnaros     the Firelord: a giant of white fire from the waist up out of a smoking cone of rock, a crown of flame horns, black
#                bands on his arms and breast, a great spiked hammer of gold.
#   slaglord     the Core's bound stone: slabs hanging in the air, forearms in studded iron with fire between. (gharr, earth: his coats.)
#   baltharus    the Ruby Sanctum's: the same build in orange gold, a great black sword.
#   talonguard   Blackwing Lair's drakonid: a dragon stood up like a man on great clawed legs, in violet plate edged with bronze.
#
#   python scripts/blender/corefolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png, the coats as <form>-<coat>_texture.png. (Briefs: models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from northhalls import *
from northhalls import curve_, random_
GEM = 21
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f


def serpent(name, TL, **q):
    """A man to the hips on six bones of tail."""
    def bones(eb):
        h = eb['hips'].head.copy(); par = eb['hips']
        for i in range(6):
            a = eb.new(f'tail_{i}'); a.head = V((h.x + TL[i][0], h.y + TL[i][1], TL[i][2] / TL[0][2] * h.z)); a.tail = V((h.x + TL[i + 1][0], h.y + TL[i + 1][1], TL[i + 1][2] / TL[0][2] * h.z)); a.parent = par; par = a
    return Man(KK, OUT, name, bones=bones, toes=0, **q)
def coil(m, TL, r, n=26, low=0.27):
    """Its tail, one long tube from the hips down, round and away; returns its middle line."""
    HP = m.HP; k = HP.z / TL[0][2]; P0 = [HP + V((0, 0.02, 0.12))] + [V((HP.x + q[0], HP.y + q[1], q[2] * k)) for q in TL[1:]]
    P = [curve_(P0, i / (n - 1)) for i in range(n)]; P = [V((p.x, p.y, max(p.z, low * (1 - i / (n - 1)) ** 0.7 + 0.01))) if i > 7 else p for i, p in enumerate(P)]
    pipe(m, P, r, LEGS, ['hips'] + [f'tail_{i}' for i in range(6)], sides=16)
    for c, a, k in (('Idle', 5, 1), ('Running_A', 13, 1), ('1H_Melee_Attack_Chop', 6, 1), ('Hit_A', 8, 0.5), ('Death_A', 5, 0.5)): O.key(c, lambda t, a=a, k=k: {f'tail_{i}': ((0, 0, 1), a * (0.4 + 0.25 * i) * O.S(t, k, -0.13 * i)) for i in range(1, 6)})
    return P


@form
def flamewaker():
    TL = [(0, 0.0, 1.05), (0, -0.2, 0.66), (0, -0.3, 0.26), (0.02, 0.3, 0.19), (0.12, 0.9, 0.15), (0.38, 1.35, 0.13), (0.8, 1.6, 0.1)]
    m = serpent('Flamewaker', TL, leg=2.35, sh=0.46, arm=1.55, w=1.22, ak=1.12, lk=0.3, hk=1.5, fk=0.3, bend={'spine': -4, 'chest': 12, 'head': -8}, hump=0.75, waist=0.78, fingers=4); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    # a long hard face: heavy brow, hollow cheeks, a hooked nose
    def sculpt(hb):
        hb(0, 0.03, 0.07, 0.135, 0.92, 1.1, 1.0); hb(0, -0.09, -0.02, 0.105, 0.95, 1.0, 1.0); hb(0, -0.12, 0.065, 0.045, 2.0, 0.8, 0.55); hb(0, -0.16, -0.0, 0.032, 0.75, 1.0, 1.7); hb(0, -0.13, -0.12, 0.066, 0.95, 0.85, 1.0)
        for s in (1, -1): hb(0.05 * s, -0.17, 0.025, 0.028, 1.2, 0.8, 0.7, neg=True); hb(0.088 * s, -0.09, -0.015, 0.045, 0.8, 1, 1); hb(0.085 * s, -0.13, -0.075, 0.03, 0.8, 1, 1.4, neg=True)
    m.head((0, -0.1, 0.1), sculpt, 1.28); hp = m.hp; m.eyes(0.052, 0.022, (0.026, 0.012, 0.013), -0.35); m.ball(hp(0, -0.178, -0.082), (0.05, 0.02, 0.01), MOUTH, 'head', g=0)
    H = lambda P, r, bone, n=15, sides=8, pid=BONE: pipe(m, [curve_([V(p) for p in P], i / (n - 1)) for i in range(n)], lambda t: r * (1 - 0.93 * t ** 1.5), pid, bone, sides=sides)
    for s, x in SIDES:
        H([hp(*p) for p in ((0.05 * s, -0.05, 0.13), (0.09 * s, -0.09, 0.3), (0.165 * s, -0.03, 0.52), (0.13 * s, 0.02, 0.78), (0.085 * s, 0.0, 1.0))], 0.068, 'head')
        for a, L, w in (((0.1, 0.0, 0.1), 0.34, 0.042), ((0.115, 0.03, 0.02), 0.26, 0.036), ((0.1, 0.04, -0.06), 0.2, 0.03)): tg(hp(a[0] * s, a[1], a[2]), (0.95 * s, 0.35, 0.3 + a[2] * 4), L, w, BONE, bend=V((0, 0, 1)), bendk=0.9, rings=6)
        tg(hp(0.1 * s, -0.02, 0.03), (1 * s, 0.15, 0.2), 0.2, 0.05, HEAD, flat=0.4)                                   # ears
        for k in range(2): tg(hp(0.03 * s, 0.13, 0.14 - 0.13 * k), (0.25 * s, 0.9, 0.5), 0.3 - 0.06 * k, 0.04, BONE, bend=V((0, 0, 1)), bendk=0.6)
        # whiskers: two long ropes from the cheeks to the belt, banded at the top
        p = hp(0.1 * s, -0.125, -0.07); q = V((0.06 * s, -0.3, -1)).normalized(); P = [p, p + q * 0.22, V((p.x + 0.1 * s, p.y - 0.16, CH.z - 0.1)), V((p.x + 0.12 * s, p.y - 0.12, CH.z - 0.42)), V((p.x + 0.16 * s, p.y - 0.02, HP.z + 0.3))]
        pipe(m, [curve_(P, i / 11) for i in range(12)], lambda t: 0.042 * (1 - 0.8 * t ** 1.4), HAIR, ['head', 'head', 'chest', 'chest'], sides=7); [ring(m.bits, p + q * z, q, 0.034, 0.042, 0.016, FUR, 'head', sides=9) for z in (0.03, 0.1, 0.17)]
        # the shoulders' horns, a fan of thorns below them; three thorns out of each forearm
        u = bh(f'upperarm.{x}'); a = u + V((0.05 * s, 0.06, 0.14)); H([a, a + V((0.2 * s, 0.05, 0.2)), a + V((0.33 * s, 0.05, 0.52)), a + V((0.24 * s, 0.03, 0.88)), a + V((0.2 * s, 0.0, 1.08))], 0.075, 'chest')
        for dx, dy, dz, L, d in ((0.12, 0.05, 0.14, 0.42, (1, 0.1, 0.85)), (0.2, 0.05, 0.08, 0.34, (1, 0.15, 0.45)), (-0.05, 0.12, 0.17, 0.36, (0.25, 0.7, 1))): tg(u + V((dx * s, dy, dz)), (d[0] * s, d[1], d[2]), L, 0.052, BONE, 'chest', bend=V((0, 0, 1)), bendk=0.8, rings=7)
        for t, L in ((0.02, 0.4), (0.36, 0.34), (0.7, 0.28)): c, d, r = m.on(f'lowerarm.{x}', t); tg(c + V((0, 0.03, r * 0.8)), (0.35 * s, 0.35, 1), L, 0.05, BONE, f'lowerarm.{x}', bend=V((0.6 * s, 0, 0.5)), bendk=0.8, rings=7)
    m.claws(0.27, 0.05, n=4, spread=0.1)
    for k in range(5): p = K.hit(m.btree, V((0, 4, CH.z + 0.18 - 0.2 * k)), V((0, -1, 0)))[0]; p and tg(p, (0, 1, 0.75), 0.36 - 0.03 * k, 0.06, BONE, 'chest' if k < 3 else 'spine', bend=V((0, 0, 1)), bendk=0.7)
    P = coil(m, TL, lambda t: float(np.interp(t, [0, 0.1, 0.25, 0.4, 0.55, 0.8, 1], [0.27, 0.29, 0.31, 0.3, 0.235, 0.12, 0.015])))
    for i in range(11, 24, 2): tg(P[i] + V((0, 0, 0.2 * (1 - i / 26))), (0, 0.55, 1), 0.62 - 0.016 * i, 0.085, BONE, f'tail_{min(5, i * 7 // 26 - 1)}', bend=V((0, 0, 1)), bendk=0.6)
    hl = m.staff(-0.95, 0.75, 0.032, LEATHER); d = hl(0, 1, 0) - hl(0, 0, 0); [ring(m.bits, hl(0, y, 0), d, 0.03, 0.05, 0.022, METAL, 'hand.r', sides=9) for y in (-0.93, 0.35, 0.68)]
    m.blade(hl, [(-0.03, 0.03, 0.72), (-0.05, 0.05, 0.86), (0, 0, 1.12)], METAL, th=0.03)
    for s in (1, -1): pipe(m, [hl(*curve_([(0.02 * s, 0.72, 0), (0.15 * s, 0.7, 0), (0.18 * s, 0.84, 0), (0.1 * s, 0.98, 0)], i / 8)) for i in range(9)], lambda t: 0.032 * (1 - 0.85 * t), METAL, 'hand.r', sides=6)
    front = min(p.y for p in P[2:8])
    PAL = {'gold': dict(sk=((132, 44, 10), (232, 140, 28), (255, 214, 92)), b0=(86, 60, 108), b1=(196, 160, 200), hot=(214, 84, 40), h0=(108, 66, 74), h1=(226, 186, 190), face=(240, 160, 44), w=(214, 88, 24), eye=(255, 236, 120)),
           'lucifron': dict(sk=((22, 28, 36), (84, 98, 108), (156, 172, 178)), b0=(92, 74, 70), b1=(240, 220, 166), hot=(220, 124, 62), h0=(122, 74, 66), h1=(244, 208, 188), face=(86, 100, 110), w=(56, 72, 88), eye=(255, 190, 80)),
           'gehennas': dict(sk=((110, 18, 6), (232, 82, 16), (255, 170, 48)), b0=(44, 34, 50), b1=(140, 118, 134), hot=(200, 50, 16), h0=(56, 40, 60), h1=(150, 112, 132), face=(212, 52, 14), w=(190, 36, 10), eye=(255, 220, 90)),
           'shazzrah': dict(sk=((8, 26, 74), (28, 98, 178), (96, 178, 236)), b0=(56, 74, 142), b1=(188, 208, 246), hot=(120, 150, 230), h0=(64, 92, 142), h1=(206, 226, 246), face=(30, 74, 140), w=(38, 98, 150), eye=(170, 240, 255)),
           'sulfuron': dict(sk=((130, 20, 6), (240, 84, 18), (255, 166, 50)), b0=(34, 40, 54), b1=(122, 128, 148), hot=(196, 56, 24), h0=(34, 40, 56), h1=(118, 128, 152), face=(240, 112, 26), w=(224, 72, 18), eye=(255, 220, 90)),
           'majordomo': dict(sk=((16, 20, 24), (62, 72, 74), (128, 138, 134)), b0=(76, 48, 40), b1=(198, 168, 124), hot=(196, 98, 48), h0=(84, 44, 26), h1=(212, 146, 96), face=(46, 58, 60), w=(28, 34, 38), eye=(255, 160, 60))}
    def paint(b, C=PAL['gold']):
        T = [rgb(*c) for c in C['sk']]; sk = b.hide(*T, 5.0) * b.occ; sc = 0.5 + 0.5 * np.sin(b.x * 62 + b.z * 30) * np.sin(b.z * 62 - b.x * 30 + b.y * 40); sk = sk * (0.82 + 0.26 * sc); b0, b1 = rgb(*C['b0']), rgb(*C['b1'])
        # the breast and belly: broad overlapping scutes, each lit at its lower lip, running on down the coil
        saw = np.mod(b.z * 9.5 - 2.6 * b.ax, 1); sct = mix(b1, b0, ss(0.0, 0.9, 1 - saw)) * (0.45 + 0.55 * b.occ)
        w = np.interp(b.z, [HP.z, HP.z + 0.25, SP.z + 0.3, CH.z + 0.1], [0.17, 0.165, 0.2, 0.3]); inb = (ss(w + 0.02, w - 0.02, b.ax) * ss(0.0, 0.3, b.front) * ss(CH.z + 0.2, CH.z + 0.08, b.z)); hot = rgb(*C['hot']) * (0.5 + 0.5 * b.occ)
        body = mix(sk, sct, inb); body = mix(body, hot, inb * ss(CH.z - 0.16, CH.z + 0.06, b.z) * 0.75); body = mix(body, hot, 0.5 * ss(w + 0.1, w, b.ax) * (1 - inb) * ss(0, 0.3, b.front))
        st = np.sin(b.y * 13 + b.noise(4, 2, 7) * 3); tail = mix(sk, rgb(24, 10, 10), ss(0.72, 0.95, st) * (b.z > 0.12) * (b.y > HP.y + 0.12) * 0.85); fr = ss(0.02, 0.3, b.front) * ss(0.2, 0.16, b.ax) * ss(0.42, 0.5, b.z) * (b.y < HP.y + 0.05); tail = mix(tail, sct, fr); un = ss(0.1, 0.05, b.z) * (b.y > HP.y - 0.1); tail = mix(tail, b0, un * 0.6)
        low = ss(-0.02, 0.25, b.front) * ss(0.24, 0.2, b.ax) * (b.z < 0.5) * (b.y < HP.y - 0.1); tail = mix(tail, sct, low)
        F = rgb(*C['face']); hd = b.hide(F * 0.3, F, mix(F, rgb(255, 255, 255), 0.4), 6.0) * b.occ; HC, k = m.HC, m.hs; tat = ss(0.012, 0.006, np.abs(np.mod(np.hypot(b.ax * 1.4, b.z - HC.z - 0.1 * k) * 9, 1) - 0.5) * 0.11) * ss(0.2, 0.5, b.front); hd = mix(hd, F * 0.25, tat * 0.55); sock = np.exp(-(((b.ax - 0.055 * k) / (0.036 * k)) ** 2 + ((b.z - HC.z - 0.025 * k) / (0.02 * k)) ** 2)) * ss(0.1, 0.5, b.front); hd = mix(hd, F * 0.16, sock * 0.85)
        h0, h1 = rgb(*C['h0']), rgb(*C['h1']); hn = mix(mix(h0, h1, 0.3), h1, ss(-0.5, 0.5, np.sin(b.g * 40))) * (0.55 + 0.45 * b.occ); W_ = rgb(*C['w'])
        return b.layer(body, ((LEGS, tail), (HEAD, hd), (BONE, hn), (HAIR, b.horn(W_ * 0.5, W_, mix(W_, rgb(255, 220, 160), 0.4))), (FUR, b.metal(h0, h1)), (LEATHER, b.hide(rgb(40, 28, 26), rgb(108, 84, 76), rgb(160, 136, 124)) * b.occ), (METAL, b.metal(rgb(96, 88, 92), rgb(240, 232, 226))),
                              (CLAW, b.horn(rgb(12, 10, 12), rgb(40, 34, 38), rgb(96, 88, 92))), (MOUTH, rgb(40, 8, 8) * np.ones_like(b.g)), (EYE, rgb(*C['eye']) * np.ones_like(sk))))
    def every(b): [K.save_tex(paint(b, PAL[c]), f'{OUT}/{FORM}-{c}_texture.png') for c in list(PAL)[1:]]; return paint(b)
    m.paint(FORM, every, strength=0.8)


def rock(m, c, r, bone, pid=METAL, n=6, seed=1, squash=(1, 1, 1)):
    """A broken lump of rock: two caps and a belt of flat faces, each with corners and a shade of its own, so its edges stay sharp."""
    q = random_(seed); R_ = lambda: 0.86 + 0.28 * q.random(); c = V(c); P = lambda a, e, w: c + V((math.cos(a) * math.cos(e) * w * squash[0], math.sin(a) * math.cos(e) * w * squash[1], math.sin(e) * w * squash[2])) * r
    rows = [[P(math.tau * (k + 0.5 * (j % 2)) / n + 0.3 * seed, e, R_()) for k in range(n)] for j, e in enumerate((-0.95, -0.2, 0.45, 1.05))]; T = []
    for j in range(3):
        for k in range(n):
            a, b, c_, d = rows[j][k], rows[j][(k + 1) % n], rows[j + 1][(k + 1) % n], rows[j + 1][k]; T += [(a, b, d), (b, c_, d)] if j % 2 == 0 else [(a, b, c_), (a, c_, d)]
    vs, fs, gs = [], [], []
    for t in T: fs.append((len(vs), len(vs) + 1, len(vs) + 2)); vs += t; gs += [q.random()] * 3
    fs += [tuple(len(vs) + i for i in range(n))]; vs += rows[3]; gs += [0.8] * n; fs += [tuple(len(vs) + n - 1 - i for i in range(n))]; vs += rows[0]; gs += [0.2] * n; m.bits.add(vs, fs, pid, gs, bone)


@form
def moltengiant():
    m = Man(KK, OUT, 'Moltengiant', leg=3.3, sh=0.56, arm=1.62, w=1.6, ak=1.55, lk=1.5, hk=1.8, fk=1.7, bend={'spine': 4, 'chest': 12, 'head': -8}, wide=1.75, waist=1.0, hump=0.8, fingers=3, toes=3); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):       # a square block: a shelf of brow over burning eyes, a slab of beard in steps
        hb(0, 0.04, 0.05, 0.16, 1.05, 1.1, 1.0, stiff=5); hb(0, -0.1, 0.09, 0.07, 1.9, 0.9, 0.6, stiff=6); hb(0, -0.11, -0.02, 0.05, 0.9, 1.1, 1.4, stiff=5); hb(0, -0.07, -0.1, 0.12, 1.15, 0.9, 0.9, stiff=5)
        for s in (1, -1): hb(0.066 * s, -0.17, 0.035, 0.036, 1.25, 0.9, 0.7, neg=True); hb(0.12 * s, -0.04, -0.01, 0.06, 0.9, 1.1, 1.2)
    m.head((0, -0.2, 0.16), sculpt, 1.6); hp = m.hp; m.eyes(0.066, 0.032, (0.03, 0.012, 0.014), -0.25)
    for k in range(7):        # the beard: columns of rock, longest in the middle
        u = (k - 3) / 3; [K.lathe(m.bits, hp(0.13 * u, -0.13 + 0.05 * u * u - 0.012 * j, -0.07 - 0.07 * j), V((0.1 * u, -0.12, -1)), [(0, 0.0), (0, 0.085 - 0.01 * j), (0.15, 0.066 - 0.012 * j), (0.2, 0.0)], METAL, 'head', sides=5) for j in range(3 - (abs(k - 3) > 1) - (abs(k - 3) > 2))]
    for k in range(5): u = (k - 2) / 2; rock(m, hp(0.13 * u, -0.03, 0.15 - 0.03 * abs(u)), 0.16, 'head', n=6, seed=30 + k, squash=(0.9, 1.1, 0.8))
    rock(m, hp(0, 0.03, 0.16), 0.23, 'head', n=7, seed=70, squash=(1.0, 1.1, 0.7)); rock(m, hp(0, -0.15, 0.105), 0.13, 'head', n=6, seed=77, squash=(2.0, 0.8, 0.45)); [rock(m, hp(0.13 * s, -0.09, -0.01), 0.11, 'head', n=6, seed=78 + s, squash=(0.7, 1, 1.2)) for s in (1, -1)]; rock(m, hp(0, -0.2, 0.0), 0.06, 'head', n=5, seed=80, squash=(0.7, 0.8, 1.2))
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for i, (dx, dy, dz, r) in enumerate(((0.0, 0.05, 0.3, 0.34), (0.26, -0.05, 0.2, 0.3), (-0.2, 0.2, 0.32, 0.3), (0.14, 0.24, 0.2, 0.28), (0.1, -0.24, 0.12, 0.26))): rock(m, u + V((dx * s, dy, dz)), r, f'upperarm.{x}' if dx > 0.05 else 'chest', n=7, seed=i + 3 * s + 9, squash=(1, 1, 0.62))
        for t, r in ((0.15, 0.3), (0.7, 0.28)):
            for a in (0.2, 1.6, 3.0, 4.6): c, d, q = m.on(f'lowerarm.{x}', t); rock(m, c + V((0, math.sin(a), math.cos(a))) * q * 0.85, r * 0.72, f'lowerarm.{x}', n=6, seed=int(a * 7 + t * 10) + s, squash=(1.1, 0.75, 0.75))
            for a in (0.0, 1.4, 2.8, 4.2, 5.3): c, d, q = m.on(f'lowerleg.{x}', t); rock(m, c + V((math.sin(a), -math.cos(a), 0)) * q * 0.88, r * 0.7, f'lowerleg.{x}', n=6, seed=int(a * 9 + t * 10) + s + 40, squash=(0.8, 0.8, 1.1))
        for a in (0.0, 1.2, 2.6, 5.0): c, d, q = m.on(f'upperleg.{x}', 0.55); rock(m, c + V((math.sin(a) * s, -math.cos(a), 0)) * q * 0.9, 0.24, f'upperleg.{x}', n=6, seed=int(a * 5) + s + 60, squash=(0.8, 0.8, 1.1))
        h = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.6); rock(m, h + V((0, -0.13, 0.02)), 0.2, f'hand.{x}', n=6, seed=s + 85, squash=(1.2, 0.8, 0.8)); rock(m, h + V((0.1 * s, 0.04, 0.0)), 0.26, f'hand.{x}', n=6, seed=s + 80, squash=(1.2, 1.1, 0.6)); f = bh(f'foot.{x}'); rock(m, V((f.x, f.y - 0.08, 0.17)), 0.36, f'foot.{x}', n=6, seed=s + 90, squash=(0.95, 1.25, 0.6)); rock(m, V((f.x, f.y - 0.36, 0.11)), 0.25, f'toes.{x}', n=6, seed=s + 95, squash=(1.2, 0.8, 0.6))
    # breast, belly and back
    for i, (a, z, r, bone, sq) in enumerate(((0.45, CH.z + 0.12, 0.3, 'chest', (1.1, 0.5, 0.9)), (-0.45, CH.z + 0.12, 0.3, 'chest', (1.1, 0.5, 0.9)), (0.35, SP.z + 0.08, 0.23, 'spine', (1, 0.55, 0.8)), (-0.35, SP.z + 0.08, 0.23, 'spine', (1, 0.55, 0.8)), (0.0, SP.z - 0.16, 0.24, 'spine', (1.2, 0.5, 0.7)), (0.75, SP.z - 0.1, 0.2, 'hips', (0.8, 0.7, 0.9)), (-0.75, SP.z - 0.1, 0.2, 'hips', (0.8, 0.7, 0.9)), (0.0, HP.z - 0.04, 0.26, 'hips', (1.0, 0.5, 1.0)),
                                              (3.14, CH.z + 0.25, 0.38, 'chest', (1.2, 0.6, 0.9)), (2.5, CH.z - 0.05, 0.32, 'chest', (1, 0.6, 1)), (3.8, CH.z - 0.05, 0.32, 'chest', (1, 0.6, 1)), (3.14, SP.z - 0.08, 0.3, 'spine', (1.2, 0.6, 0.8)))):
        loc, q = m.at(a, z); loc and rock(m, loc - V(q) * 0.05, r, bone, n=7, seed=100 + i, squash=sq)
    PAL = {'ember': ((26, 8, 7), (112, 26, 10), (196, 74, 24)), 'golemagg': ((18, 14, 20), (58, 48, 58), (122, 108, 114))}
    def paint(b, C=PAL['ember']):
        T = [rgb(*c) for c in C]; n = b.noise(3.0, 3, 5); st = b.hide(*T, 3.0) * (0.35 + 0.65 * b.occ); st = st * (0.78 + 0.4 * ss(0.2, 0.95, b.g)) * (0.9 + 0.25 * n); st = mix(st, T[2], ss(0.5, 0.9, b.up) * 0.45 * b.occ)
        cr = np.abs(np.mod(b.noise(2.2, 2, 9) * 4.5, 1) - 0.5); fire = lambda w: mix(rgb(200, 30, 6), rgb(255, 180, 60), ss(w, 0, cr)); lava = mix(st * 0.45, fire(0.09), ss(0.13, 0.05, cr))       # the flesh under the slabs: rock split by fire, hottest in the hollows
        deep = ss(0.55, 0.2, b.ao); lava = mix(lava, mix(rgb(220, 50, 8), rgb(255, 150, 40), n), deep * 0.9); hair = mix(st, rgb(255, 120, 30), ss(0.022, 0.01, cr) * 0.8)
        hd = mix(st, rgb(255, 130, 34), ss(0.6, 0.25, b.ao) * 0.85)
        return b.layer(lava, ((LEGS, lava), (HEAD, hd), (METAL, hair), (EYE, rgb(255, 150, 40) * np.ones_like(st))))
    def every(b): K.save_tex(paint(b, PAL['golemagg']), f'{OUT}/{FORM}-golemagg_texture.png'); return paint(b)
    m.paint(FORM, every, strength=0.9)


def block(m, c, size, x, y, g, bone='hand.r', k=0.8):       # a chamfered block, for heavy heads and anvils
    z = x.cross(y).normalized(); vs, fs = [], []; a, b, h = (q / 2 for q in size)
    for t, u in ((-1, k), (-0.8, 1), (0.8, 1), (1, k)): vs += [c + x * a * t + y * b * u * p + z * h * u * q for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    fs = [(j * 4 + i, j * 4 + (i + 1) % 4, j * 4 + 4 + (i + 1) % 4, j * 4 + 4 + i) for j in range(3) for i in range(4)] + [(3, 2, 1, 0), (12, 13, 14, 15)]
    m.bits.add(vs, fs, g, [0.3 + 0.5 * (i // 4 in (1, 2)) for i in range(16)], bone)


@form
def ragnaros():
    # (no legs: he stands to the hips in a cone of smoking rock, so his feet do nothing and the cone hangs from the root)
    m = Man(KK, OUT, 'Ragnaros', leg=3.0, sh=0.62, arm=1.75, w=1.75, ak=1.5, lk=0.9, hk=1.9, fk=0.6, bend={'spine': 2, 'chest': 6, 'head': -4}, waist=0.82, hump=0.5, fingers=4, toes=0); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):       # a burnt skull of a face: great empty sockets, a gaping grin
        hb(0, 0.0, 0.05, 0.14, 0.95, 1.0, 1.05); hb(0, -0.08, -0.08, 0.09, 0.95, 0.95, 1.1); hb(0, -0.115, 0.07, 0.05, 1.9, 0.8, 0.5)
        for s in (1, -1): hb(0.055 * s, -0.16, 0.02, 0.042, 1.1, 0.9, 0.9, neg=True)
        hb(0, -0.17, -0.09, 0.045, 1.5, 0.9, 0.55, neg=True)
    m.head((0, -0.18, 0.2), sculpt, 1.35); hp = m.hp; m.eyes(0.055, 0.02, (0.024, 0.012, 0.02), -0.2)
    for k in range(7):
        for z, dz in ((-0.062, -1), (-0.118, 1)): u = (k - 3) / 3; tg(hp(0.058 * u, -0.155 + 0.03 * u * u, z), (0, -0.1, dz), 0.05, 0.016, GLOW, rings=3, sides=4)
    F = lambda p, d, L, w, bone='head', **k: tg(p, d, L, w, WING, bone, part=m.hair, **{'flat': 0.45, 'rings': 8, 'bend': V((0, 0, 1)), 'bendk': 0.9, 'profile': lambda t: 0.55 + 1.2 * t - 1.75 * t ** 2.4, **k})
    # a crown of flame: one tall tongue over the brow, others standing back from it
    for a, L, w in ((0, 0.95, 0.2), (0.9, 0.75, 0.17), (-0.9, 0.75, 0.17), (1.8, 0.6, 0.15), (-1.8, 0.6, 0.15)): F(hp(0.1 * math.sin(a), -0.04 + 0.1 * (1 - math.cos(a)), 0.1), (0.4 * math.sin(a), 0.2, 1), L, w)
    for k in range(5): a = (k - 2) * 0.7; F(hp(0.1 * math.sin(a), 0.12, 0.05), (0.5 * math.sin(a), 0.9, 0.8), 0.55, 0.14)
    ring(m.bits, HD + V((0, -0.1, -0.02)), V((0, -0.35, 1)), 0.27, 0.11, 0.07, PLATE, 'chest', sides=12)              # the black collar
    y0 = min((m.front(q, CH.z + 0.05) or CH).y for q in (0, 0.25, 0.32)); bar = lambda P, z, w: (pipe(m, [curve_([V(p) for p in P], i / 12) for i in range(13)], lambda t: w, PLATE, 'chest', sides=5, flat=1.0))
    # a yoke of black iron from shoulder to shoulder, a plate under it with fire between
    for dz, w, k in ((0.26, 0.085, 1.0), (0.1, 0.06, 0.82)): bar([(-0.68 * k, y0 + 0.24, CH.z + dz + 0.08), (-0.36 * k, y0 - 0.02, CH.z + dz), (0, y0 - 0.08, CH.z + dz - 0.03), (0.36 * k, y0 - 0.02, CH.z + dz), (0.68 * k, y0 + 0.24, CH.z + dz + 0.08)], 0, w)
    slab(m, [(-0.36, CH.z + 0.1), (-0.26, CH.z - 0.16), (0.26, CH.z - 0.16), (0.36, CH.z + 0.1)], y0 - 0.02, y0 + 0.2, FIN, 'chest'); bar([(-0.36, y0 + 0.02, CH.z - 0.1), (0, y0 - 0.06, CH.z - 0.17), (0.36, y0 + 0.02, CH.z - 0.1)], 0, 0.05)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        m.shell(s, x, (0.02, -0.04, 0.16), (0.24, 0.26, 0.12), PLATE, 0.2, 0.5); tg(u + V((0.02 * s, -0.16, 0.2)), (0.15 * s, -0.5, 1), 0.62, 0.17, LEATHER, f'upperarm.{x}', bend=V((0, 0.4, 1)), bendk=0.6, rings=7)
        # flames like wings off the shoulders' backs
        for dx, dy, L, w, d in ((0.05, 0.16, 1.0, 0.2, (0.35, 0.6, 1)), (0.24, 0.12, 1.25, 0.24, (0.7, 0.4, 1)), (-0.12, 0.22, 1.0, 0.22, (0.15, 0.8, 1)), (0.34, 0.02, 0.55, 0.13, (1, 0.1, 0.6))): F(u + V((dx * s, dy, 0.14)), (d[0] * s, d[1], d[2]), L, w, f'upperarm.{x}' if dx > 0.1 else 'chest')
        m.cuff(f'upperarm.{x}', 0.62, 0.95, 0.05, 0.05, PLATE, sides=9)
        for t0, t1 in ((0.1, 0.36), (0.5, 0.78)): m.cuff(f'lowerarm.{x}', t0, t1, 0.06, 0.08, PLATE, sides=9)
        c, d, r = m.on(f'lowerarm.{x}', 0.95); [F(c + V((0, 0.05 * k, r * 0.7)), (-0.6 * s, 0.3 * k + 0.2, 0.9), 0.36, 0.1, f'lowerarm.{x}', rings=6) for k in (-1, 0, 1)]
    # the waist is flame running down into the rock; the rock's cone, its lip broken, lava down its sides
    for k in range(12): a = math.tau * k / 12; F(HP + V((0.3 * math.sin(a), 0.26 * math.cos(a), 0.0)), (0.7 * math.sin(a), 0.7 * math.cos(a), 1), 0.5 + 0.1 * (k % 2), 0.17, 'hips', rings=7)
    cone = [(0.0, 1.05), (0.06, 1.0), (0.32, 0.84), (0.48, 0.82), (0.53, 0.62), (0.74, 0.54), (0.9, 0.6), (0.82, 0.3)]; n = 22; vs, gs, fs = [], [], []; R = random_(4); H_ = HP.z * 0.96 / 1.16
    for j, (z, r) in enumerate(cone):
        for k in range(n): a = math.tau * k / n; w = r * (1 + 0.1 * math.sin(a * 5 + j * 0.5) + 0.06 * math.sin(a * 11) + 0.05 * R.uniform(-1, 1)); vs.append(V((w * math.sin(a), w * 0.95 * math.cos(a), max(0.0, z * H_ + 0.05 * R.uniform(-1, 1) * (j > 0))))); gs.append(j / 7)
    for j in range(len(cone) - 1):
        for k in range(n): fs.append((j * n + k, (j + 1) * n + k, (j + 1) * n + (k + 1) % n, j * n + (k + 1) % n))
    m.bits.add(vs, fs, METAL, gs, 'root')
    K.lathe(m.bits, V((0, 0, 0.5 * H_)), V((0, 0, 1)), [(0, 0.5), (0.3 * H_, 0.42), (0.62 * H_, 0.36), (0.9 * H_, 0.42)], 1, 'hips', sides=14)
    # the hammer: a gold head of great blunt spikes round a black band, on a short haft
    hl = m.staff(-0.55, 0.95, 0.055, LEATHER); d = hl(0, 1, 0) - hl(0, 0, 0); X_, Z_ = (hl(1, 0, 0) - hl(0, 0, 0)).normalized(), (hl(0, 0, 1) - hl(0, 0, 0)).normalized(); block(m, hl(0, 1.08, 0), (0.6, 0.4, 0.4), X_, d.normalized(), CLOTH); [block(m, hl(0, 1.08, 0) + X_ * 0.33 * q, (0.14, 0.54, 0.54), X_, d.normalized(), CLOTH) for q in (1, -1)]; ring(m.bits, hl(0, 1.05, 0), d, 0.3, 0.1, 0.06, PLATE, 'hand.r', sides=8); ring(m.bits, hl(0, -0.52, 0), d, 0.05, 0.1, 0.05, CLOTH, 'hand.r', sides=8)
    c = hl(0, 1.08, 0); dn = d.normalized()
    for w, L in [(X_ * q, 0.4) for q in (1, -1)] + [(X_ * q * 0.7 + (dn * e + Z_ * f) * 0.6, 0.3) for q in (1, -1) for e in (1, -1) for f in (1, -1)] + [(dn, 0.3)]:
        tg(c + X_ * (0.34 * (w.dot(X_) > 0.1) - 0.34 * (w.dot(X_) < -0.1)) + (w - X_ * w.dot(X_)) * 0.3, w, L, 0.12, CLOTH, 'hand.r', sides=4, rings=4, profile=lambda t: 1.0 if t < 0.3 else (1 - t) / 0.7)
    for leg in m.legs: [leg.data.vertices[v.index].co.__setitem__(slice(None), HP) for v in leg.data.vertices]      # (his legs are nowhere)
    def paint(b):
        n = b.noise(3.0, 3, 5); fl = np.abs(np.mod(b.noise(1.8, 2, 4) * 3.5 - b.z * 0.6, 1) - 0.5) * 2; W_, Y, O_, R_ = rgb(255, 206, 96), rgb(255, 156, 34), rgb(232, 88, 10), rgb(156, 26, 4)
        fire = mix(mix(Y, W_, ss(0.35, 0.85, fl)), O_, ss(0.45, 0.1, b.ao) * 0.8 + 0.35 * ss(0.3, 0.05, fl)); fire = mix(fire, R_, ss(HP.z + 0.25, HP.z - 0.1, b.z) * 0.4)
        tong = mix(mix(W_, Y, ss(0.1, 0.35, b.g)), mix(O_, R_, ss(0.75, 1.0, b.g)), ss(0.4, 0.75, b.g)) if False else mix(mix(R_, O_, ss(0.0, 0.3, b.g)), mix(Y, W_, ss(0.7, 1.0, b.g)), ss(0.3, 0.7, b.g))
        pl = b.metal(rgb(24, 14, 16), rgb(96, 62, 58)); pl = mix(pl, rgb(200, 60, 14), ss(0.5, 0.2, b.ao) * 0.5); rk = mix(rgb(70, 50, 52), rgb(166, 140, 136), 0.5 * n + 0.5 * ss(-0.1, 0.7, b.up)) * (0.5 + 0.5 * b.occ)
        run = ss(0.5, 0.66, b.noise(1.7, 5, 3)) * ss(0.95, 0.5, b.z / HP.z); rk = mix(rk, mix(rgb(226, 64, 12), rgb(255, 176, 60), run), run * 0.9)
        gold = b.metal(rgb(166, 84, 14), rgb(255, 226, 130)) * (0.9 + 0.2 * ss(0.3, 0.8, b.g)); fc = mix(rgb(30, 8, 4), rgb(140, 50, 16), ss(0.2, 0.9, b.ao) * ss(0.15, 0.6, b.front)); fc = mix(fc, fire, ss(0.3, -0.1, b.front))
        return b.layer(fire, ((HEAD, fc), (WING, tong), (PLATE, pl), (METAL, rk), (CLOTH, gold), (FIN, mix(pl, rgb(214, 74, 18), 0.6)), (LEATHER, b.horn(rgb(40, 18, 16), rgb(120, 70, 54), rgb(210, 160, 120))), (GLOW, W_ * np.ones_like(fire)), (EYE, W_ * np.ones_like(fire))))
    m.paint(FORM, paint, glow=[EYE, GLOW, WING, 1, LEGS], strength=0.55)


@form
def talonguard():
    # the drakonid of the Death Talon: a dragon stood up like a man on great clawed legs, in violet plate edged with bronze
    TL = [(0, 0.14, 0.02), (0, 0.55, -0.22), (0, 1.0, -0.46), (0, 1.5, -0.62), (0, 2.05, -0.62)]
    def bones(eb):
        h = eb['hips'].head.copy(); par = eb['hips']
        for i in range(4): a = eb.new(f'tail_{i}'); a.head = h + V(TL[i]); a.tail = h + V(TL[i + 1]); a.parent = par; par = a
    m = Man(KK, OUT, 'Talonguard', bones=bones, leg=2.75, sh=0.47, arm=1.5, w=1.32, ak=1.3, lk=1.08, hk=1.6, fk=1.75, bend={'spine': 8, 'chest': 14, 'head': -16}, wide=1.75, waist=0.95, hump=0.75, digi=1.5, fingers=4, toes=3); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    # a dragon's face, short and broad: heavy brows, a blunt snout, a grin of teeth
    def sculpt(hb):
        hb(0, 0.02, 0.05, 0.14, 1.0, 1.15, 0.95); hb(0, -0.13, 0.0, 0.1, 1.05, 1.3, 0.8); hb(0, -0.26, -0.03, 0.075, 1.15, 1.0, 0.8); hb(0, -0.14, -0.115, 0.075, 1.1, 1.6, 0.5); hb(0, 0.06, -0.12, 0.13, 1, 1, 1.2)
        for s in (1, -1): hb(0.075 * s, -0.12, 0.085, 0.045, 1.1, 1.5, 0.7); hb(0.065 * s, -0.19, 0.04, 0.03, 1.2, 1.1, 0.7, neg=True); hb(0.04 * s, -0.32, 0.0, 0.026); hb(0.1 * s, -0.03, -0.06, 0.065, 0.8, 1.2, 1.1)
        hb(0, -0.24, -0.082, 0.05, 2.0, 1.6, 0.22, neg=True)
    m.head((0, -0.16, 0.12), sculpt, 1.5); hp = m.hp; m.eyes(0.068, 0.047, (0.03, 0.016, 0.016), -0.45)
    H = lambda P, r, bone, pid=BONE: pipe(m, [curve_([V(p) for p in P], i / 13) for i in range(14)], lambda t: r * (1 - 0.94 * t ** 1.6), pid, bone, sides=8)
    for s, x in SIDES:
        H([hp(*p) for p in ((0.085 * s, 0.0, 0.13), (0.16 * s, 0.02, 0.3), (0.17 * s, 0.06, 0.5), (0.12 * s, 0.05, 0.7))], 0.1, 'head')
        for k in range(4): tg(hp(0.1 * s, 0.04, 0.09 - 0.065 * k), (0.9 * s, 0.75, 0.65 - 0.45 * k), 0.34 - 0.04 * k, 0.055, HEAD, flat=0.35, rings=5)       # fins of skin behind the cheek
        for k in range(3): tg(hp(0.062 * s, -0.3 + 0.075 * k, -0.045), (0.1 * s, -0.05, -1), 0.075 + 0.03 * (k == 0), 0.018, GLOW, sides=4, rings=3); tg(hp(0.05 * s, -0.27 + 0.075 * k, -0.105), (0.1 * s, -0.05, 1), 0.06, 0.016, GLOW, sides=4, rings=3)
        for k, L in enumerate((0.36, 0.46)): tg(hp((0.03 + 0.045 * k) * s, -0.22 + 0.09 * k, -0.14), (0.12 * s, 0.02, -1), L, 0.034, HAIR, bend=V((0.5 * s, -0.3, 0)), bendk=0.5, rings=7)
        # shoulders: a broad violet lame edged in bronze over another, the left with a great horn standing off it
        u = bh(f'upperarm.{x}')
        for dz, dx, q, a in ((0.1, 0.12, 0.36, 0.55), (0.24, -0.02, 0.33, 0.25)):
            m.shell(s, x, (dx, 0.0, dz - 0.04), (q * 1.06, q * 1.12, 0.12), METAL, a, 0.5); m.shell(s, x, (dx + 0.01, 0.0, dz), (q * 0.86, q * 0.92, 0.125), PLATE, a, 0.6)
        H([u + V((0.0, 0.08, 0.36)), u + V((0.16 * s, 0.14, 0.52)), u + V((0.4 * s, 0.18, 0.72)), u + V((0.66 * s, 0.16, 0.78))], 0.12 if s > 0 else 0.08, 'chest')
        m.ball(bt(f'upperarm.{x}') + V((0, 0, 0.12)), (0.12, 0.13, 0.1), BONE, f'upperarm.{x}', g=0.7); m.cuff(f'upperarm.{x}', 0.62, 0.8, 0.03, 0.03, LEATHER)
        m.cuff(f'lowerarm.{x}', 0.05, 0.92, 0.1, 0.06, PLATE, sides=10); m.cuff(f'lowerarm.{x}', 0.0, 0.14, 0.14, 0.13, METAL, sides=10); m.cuff(f'lowerarm.{x}', 0.84, 0.96, 0.09, 0.085, METAL, sides=10)
        c, d, r = m.on(f'lowerarm.{x}', 0.4); [tg(c + V((0, -0.1 * k, r + 0.06)), (0.3 * s, -0.3 * k, 1), 0.2, 0.09, METAL, f'lowerarm.{x}', sides=4, rings=3) for k in (0, 1)]
        m.cuff(f'upperleg.{x}', 0.62, 0.8, 0.035, 0.035, LEATHER); c, d, r = m.on(f'lowerleg.{x}', 0.05); tg(c + V((0.05 * s, -r * 0.8, 0.02)), (0.1 * s, -1, -0.5), 0.17, 0.05, CLAW, f'lowerleg.{x}')
    m.claws(0.2, 0.05, n=4, spread=0.13); m.toeclaws(0.34, 0.085)
    # a harness of bronze over the breast; a violet sash and its long fall
    m.band(CH.z - 0.06, 0.09, METAL, 'chest', most=0.6); [m.ball(m.front(0.17 * s, CH.z + 0.06) or CH, (0.17, 0.05, 0.12), METAL, 'chest', g=0.6) for s in (1, -1)]
    m.belt(0.06, 0.13, CLOTH, th=0.05); f = m.front(0, HP.z + 0.05) or HP
    for y, d in ((f.y - 0.03, -1), (HP.y + 0.34, 1)): slab(m, [(-0.17, HP.z + 0.06), (-0.13, 0.42), (-0.05, 0.3), (0.04, 0.38), (0.14, 0.3), (0.17, HP.z + 0.06)], y - 0.05, y, CLOTH, 'hips')
    # the tail, spined to its tip
    P = [curve_([HP + V((0, 0.0, 0.04))] + [HP + V(q) for q in TL], i / 19) for i in range(20)]; pipe(m, P, lambda t: 0.3 * (1 - t) ** 0.8 + 0.012, LEGS, ['hips'] + [f'tail_{i}' for i in range(4)], sides=12)
    for i in range(3, 19): tg(P[i] + V((0, 0, 0.27 * (1 - i / 19) ** 0.8)), (0, 0.8, 1), 0.2 * (1 - 0.5 * i / 19), 0.06, BONE, f'tail_{min(3, i * 5 // 20)}', sides=4, rings=3)
    for k in range(4): p = K.hit(m.btree, V((0, 4, CH.z + 0.2 - 0.2 * k)), V((0, -1, 0)))[0]; p and tg(p, (0, 1, 0.8), 0.26, 0.07, BONE, 'chest' if k < 2 else 'spine', sides=4, rings=3)
    for c, a, k in (('Idle', 5, 1), ('Running_A', 12, 1), ('1H_Melee_Attack_Chop', 8, 1), ('Hit_A', 8, 0.5), ('Death_A', 5, 0.5)): O.key(c, lambda t, a=a, k=k: {f'tail_{i}': ((0, 0, 1), a * (0.5 + 0.25 * i) * O.S(t, k, -0.12 * i)) for i in range(4)})
    # a long curved blade on a pole's haft
    hl = m.staff(-0.75, 0.55, 0.036, LEATHER); d = hl(0, 1, 0) - hl(0, 0, 0); ring(m.bits, hl(0, 0.55, 0), d, 0.03, 0.08, 0.05, METAL, 'hand.r', sides=8); ring(m.bits, hl(0, -0.75, 0), d, 0.02, 0.07, 0.04, METAL, 'hand.r', sides=8)
    m.blade(hl, [(-0.05, 0.05, 0.56), (-0.07, 0.09, 0.8), (-0.05, 0.15, 1.1), (0.02, 0.2, 1.4), (0.2, 0.22, 1.68)], WING, th=0.022)
    def paint(b):
        T = [rgb(28, 21, 25), rgb(78, 63, 62), rgb(136, 114, 104)]; sk = b.hide(*T, 5.0) * b.occ; sk = sk * (0.82 + 0.34 * b.noise(7.0, 2, 6))
        saw = np.mod(b.z * 7.5 - 1.4 * b.ax, 1); bel = mix(rgb(232, 172, 104), rgb(150, 88, 46), ss(0.15, 1.0, saw)) * (0.45 + 0.55 * b.occ); body = mix(sk, bel, ss(0.36, 0.3, b.ax) * ss(0.0, 0.25, b.front) * ss(CH.z + 0.25, CH.z + 0.1, b.z))
        hd = sk * 1.15; hd = mix(hd, rgb(206, 160, 112) * b.occ, ss(0.1, -0.5, b.up) * ss(m.HC.z, m.HC.z - 0.12, b.z) * 0.7); rn = mix(rgb(118, 70, 46), rgb(236, 186, 134), ss(0.05, 0.6, b.g)); hn = rn * (0.92 + 0.1 * ss(-0.5, 0.5, np.sin(b.g * 44))) * (0.55 + 0.45 * b.occ)
        vi = mix(b.metal(rgb(78, 14, 40), rgb(206, 56, 104)), rgb(224, 84, 128), 0.12); br = b.metal(rgb(122, 74, 42), rgb(248, 204, 146)); cl = mix(rgb(72, 12, 36), rgb(168, 36, 76), 0.55 + 0.45 * np.sin(b.x * 46)) * (0.5 + 0.5 * b.occ)
        return b.layer(body, ((LEGS, sk), (HEAD, hd), (BONE, hn), (HAIR, b.horn(rgb(20, 14, 18), rgb(66, 50, 52), rgb(126, 104, 98))), (PLATE, vi), (METAL, br), (CLOTH, cl), (LEATHER, b.metal(rgb(150, 66, 20), rgb(248, 150, 60))), (WING, b.metal(rgb(120, 112, 118), rgb(250, 244, 240))),
                              (CLAW, b.horn(rgb(60, 48, 46), rgb(190, 172, 152), rgb(248, 240, 224))), (GLOW, rgb(250, 242, 218) * np.ones_like(sk)), (EYE, rgb(255, 176, 50) * np.ones_like(sk))))
    m.paint(FORM, paint, strength=0.7)



@form
def baltharus():
    # Baltharus the Warborn, of the Ruby Sanctum: a black drakonid, blue in the light, in a whole cuirass of orange gold; ram's horns swept back,
    # white spikes off the shoulders, green fire at his bracers, a long striped fall at the hip, a great blade of black horn alight along its edge
    TL = [(0, 0.14, 0.02), (0, 0.55, -0.22), (0, 1.0, -0.46), (0, 1.5, -0.62), (0, 2.05, -0.62)]
    def bones(eb):
        h = eb['hips'].head.copy(); par = eb['hips']
        for i in range(4): a = eb.new(f'tail_{i}'); a.head = h + V(TL[i]); a.tail = h + V(TL[i + 1]); a.parent = par; par = a
    m = Man(KK, OUT, 'Baltharus', bones=bones, leg=2.75, sh=0.47, arm=1.5, w=1.32, ak=1.3, lk=1.08, hk=1.6, fk=1.75, bend={'spine': 8, 'chest': 14, 'head': -16}, wide=1.75, waist=0.95, hump=0.75, digi=1.5, fingers=4, toes=3); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    # a dragon's face, short and broad: heavy brows, a blunt snout, a grin of teeth
    def sculpt(hb):
        hb(0, 0.02, 0.05, 0.14, 1.0, 1.15, 0.95); hb(0, -0.13, 0.0, 0.1, 1.05, 1.3, 0.8); hb(0, -0.26, -0.03, 0.075, 1.15, 1.0, 0.8); hb(0, -0.14, -0.115, 0.075, 1.1, 1.6, 0.5); hb(0, 0.06, -0.12, 0.13, 1, 1, 1.2)
        for s in (1, -1): hb(0.075 * s, -0.12, 0.085, 0.045, 1.1, 1.5, 0.7); hb(0.065 * s, -0.19, 0.04, 0.03, 1.2, 1.1, 0.7, neg=True); hb(0.04 * s, -0.32, 0.0, 0.026); hb(0.1 * s, -0.03, -0.06, 0.065, 0.8, 1.2, 1.1)
        hb(0, -0.24, -0.082, 0.05, 2.0, 1.6, 0.22, neg=True)
    m.head((0, -0.16, 0.12), sculpt, 1.5); hp = m.hp; m.eyes(0.068, 0.047, (0.03, 0.016, 0.016), -0.45)
    H = lambda P, r, bone, pid=BONE: pipe(m, [curve_([V(p) for p in P], i / 13) for i in range(14)], lambda t: r * (1 - 0.94 * t ** 1.6), pid, bone, sides=8)
    for s, x in SIDES:
        H([hp(*p) for p in ((0.08 * s, 0.0, 0.12), (0.17 * s, 0.05, 0.24), (0.24 * s, 0.14, 0.32), (0.27 * s, 0.16, 0.46))], 0.09, 'head')
        for k in range(4): tg(hp(0.1 * s, 0.04, 0.09 - 0.065 * k), (0.9 * s, 0.75, 0.65 - 0.45 * k), 0.34 - 0.04 * k, 0.055, HEAD, flat=0.35, rings=5)       # fins of skin behind the cheek
        for k in range(3): tg(hp(0.062 * s, -0.3 + 0.075 * k, -0.045), (0.1 * s, -0.05, -1), 0.075 + 0.03 * (k == 0), 0.018, GLOW, sides=4, rings=3); tg(hp(0.05 * s, -0.27 + 0.075 * k, -0.105), (0.1 * s, -0.05, 1), 0.06, 0.016, GLOW, sides=4, rings=3)
        for k, L in enumerate((0.36, 0.46)): tg(hp((0.03 + 0.045 * k) * s, -0.22 + 0.09 * k, -0.14), (0.12 * s, 0.02, -1), L, 0.034, HAIR, bend=V((0.5 * s, -0.3, 0)), bendk=0.5, rings=7)
        # shoulders: a broad violet lame edged in bronze over another, the left with a great horn standing off it
        u = bh(f'upperarm.{x}')
        for dz, dx, q, a in ((0.1, 0.12, 0.36, 0.55), (0.24, -0.02, 0.33, 0.25)):
            m.shell(s, x, (dx, 0.0, dz - 0.04), (q * 1.06, q * 1.12, 0.12), METAL, a, 0.5); m.shell(s, x, (dx + 0.01, 0.0, dz), (q * 0.86, q * 0.92, 0.125), PLATE, a, 0.6)
        H([u + V((0.1 * s, -0.02, 0.3)), u + V((0.26 * s, 0.0, 0.42)), u + V((0.36 * s, 0.02, 0.58)), u + V((0.32 * s, 0.02, 0.74))], 0.1, 'chest', GLOW); H([u + V((0.24 * s, 0.1, 0.16)), u + V((0.44 * s, 0.14, 0.24)), u + V((0.62 * s, 0.18, 0.4))], 0.08, 'chest', GLOW)
        m.ball(bt(f'upperarm.{x}') + V((0, 0, 0.12)), (0.12, 0.13, 0.1), BONE, f'upperarm.{x}', g=0.7); m.cuff(f'upperarm.{x}', 0.62, 0.8, 0.03, 0.03, LEATHER)
        m.cuff(f'lowerarm.{x}', 0.05, 0.92, 0.1, 0.06, PLATE, sides=10); m.cuff(f'lowerarm.{x}', 0.0, 0.14, 0.14, 0.13, METAL, sides=10); m.cuff(f'lowerarm.{x}', 0.84, 0.96, 0.09, 0.085, METAL, sides=10)
        c, d, r = m.on(f'lowerarm.{x}', 0.4); [tg(c + V((0, -0.1 * k, r + 0.06)), (0.3 * s, -0.3 * k, 1), 0.2, 0.09, METAL, f'lowerarm.{x}', sides=4, rings=3) for k in (0, 1)]
        c, d, r = m.on(f'lowerarm.{x}', 0.5); [m.ball(c + V((0, q * (r + 0.1), 0.05)), (0.075, 0.05, 0.075), GEM, f'lowerarm.{x}', g=1) for q in (-1, 1)]; [tg(c + V((0.1 * q * s, 0, r + 0.08)), (0.5 * s, 0.0, 1), 0.3, 0.06, GLOW, f'lowerarm.{x}', sides=5, rings=4) for q in (-1, 1)]
        k = bh(f'lowerleg.{x}'); m.cuff(f'lowerleg.{x}', 0.12, 0.9, 0.06, 0.04, PLATE, th=0.04, sides=12); tg(k + V((0, -0.2, -0.3)), (0, -0.16, 1), 0.5, 0.17, METAL, f'lowerleg.{x}', flat=0.4, rings=5)
        m.cuff(f'upperleg.{x}', 0.62, 0.8, 0.035, 0.035, LEATHER); c, d, r = m.on(f'lowerleg.{x}', 0.05); tg(c + V((0.05 * s, -r * 0.8, 0.02)), (0.1 * s, -1, -0.5), 0.17, 0.05, CLAW, f'lowerleg.{x}')
    m.claws(0.2, 0.05, n=4, spread=0.13); m.toeclaws(0.34, 0.085)
    # a harness of bronze over the breast; a violet sash and its long fall
    m.band(CH.z + 0.06, 0.5, PLATE, 'chest', off=0.0, th=0.05, most=0.7); m.band(CH.z - 0.26, 0.24, PLATE, 'spine', off=0.0, th=0.05, most=0.7); [m.band(z, 0.05, METAL, bn, off=0.03, th=0.035, most=0.7) for z, bn in ((CH.z + 0.3, 'chest'), (CH.z - 0.16, 'chest'), (CH.z - 0.38, 'spine'))]
    [m.ball((m.front(0.17 * s, CH.z + 0.08) or CH) + V((0, 0.0, 0)), (0.2, 0.09, 0.17), PLATE, 'chest', g=0.6) for s in (1, -1)]; q = m.front(0, CH.z + 0.22) or CH; m.ball(q + V((0, -0.07, 0)), (0.1, 0.03, 0.04), GEM, 'chest', g=1)
    m.belt(0.06, 0.16, LEATHER, th=0.06); f = m.front(-0.2, HP.z + 0.05) or HP
    slab(m, [(-0.36, HP.z + 0.08), (-0.4, 0.34), (-0.28, 0.24), (-0.12, 0.34), (-0.06, HP.z + 0.08)], f.y - 0.1, f.y - 0.05, CLOTH, 'hips'); slab(m, [(-0.17, HP.z + 0.06), (-0.13, 0.42), (0.14, 0.42), (0.17, HP.z + 0.06)], HP.y + 0.29, HP.y + 0.34, CLOTH, 'hips')
    # the tail, spined to its tip
    P = [curve_([HP + V((0, 0.0, 0.04))] + [HP + V(q) for q in TL], i / 19) for i in range(20)]; pipe(m, P, lambda t: 0.3 * (1 - t) ** 0.8 + 0.012, LEGS, ['hips'] + [f'tail_{i}' for i in range(4)], sides=12)
    for i in range(3, 19): tg(P[i] + V((0, 0, 0.27 * (1 - i / 19) ** 0.8)), (0, 0.8, 1), 0.2 * (1 - 0.5 * i / 19), 0.06, BONE, f'tail_{min(3, i * 5 // 20)}', sides=4, rings=3)
    for k in range(4): p = K.hit(m.btree, V((0, 4, CH.z + 0.2 - 0.2 * k)), V((0, -1, 0)))[0]; p and tg(p, (0, 1, 0.8), 0.26, 0.07, BONE, 'chest' if k < 2 else 'spine', sides=4, rings=3)
    for c, a, k in (('Idle', 5, 1), ('Running_A', 12, 1), ('1H_Melee_Attack_Chop', 8, 1), ('Hit_A', 8, 0.5), ('Death_A', 5, 0.5)): O.key(c, lambda t, a=a, k=k: {f'tail_{i}': ((0, 0, 1), a * (0.5 + 0.25 * i) * O.S(t, k, -0.12 * i)) for i in range(4)})
    hl = m.staff(-0.5, 0.3, 0.04, LEATHER); d = hl(0, 1, 0) - hl(0, 0, 0); [tg(hl(0, 0.3, 0), hl(0.6 * q, 1, 0) - hl(0, 0, 0), 0.34, 0.09, CLAW, 'hand.r', flat=0.6, rings=5) for q in (-1, 1)]; ring(m.bits, hl(0, -0.5, 0), d, 0.03, 0.08, 0.05, METAL, 'hand.r', sides=8)
    m.blade(hl, [(-0.1, 0.1, 0.34), (-0.17, 0.17, 0.6), (-0.14, 0.15, 1.1), (-0.2, 0.2, 1.5), (0.0, 0.03, 2.0)], WING, th=0.045); m.blade(hl, [(-0.22, 0.22, 0.62), (-0.19, 0.19, 1.1), (-0.26, 0.26, 1.48), (0.0, 0.03, 2.1)], GEM, th=0.012)
    def paint(b):
        T = [rgb(18, 18, 36), rgb(56, 58, 92), rgb(116, 120, 164)]; sk = b.hide(*T, 5.0) * b.occ; sk = sk * (0.82 + 0.34 * b.noise(7.0, 2, 6))
        saw = np.mod(b.z * 7.5 - 1.4 * b.ax, 1); bel = mix(rgb(84, 88, 128), rgb(44, 46, 80), ss(0.15, 1.0, saw)) * (0.45 + 0.55 * b.occ); body = mix(sk, bel, ss(0.36, 0.3, b.ax) * ss(0.0, 0.25, b.front) * ss(CH.z + 0.25, CH.z + 0.1, b.z))
        hd = sk * 1.15; hd = mix(hd, rgb(104, 108, 150) * b.occ, ss(0.1, -0.5, b.up) * ss(m.HC.z, m.HC.z - 0.12, b.z) * 0.7); rn = mix(rgb(20, 24, 40), rgb(84, 104, 140), ss(0.05, 0.6, b.g)); hn = rn * (0.92 + 0.1 * ss(-0.5, 0.5, np.sin(b.g * 44))) * (0.55 + 0.45 * b.occ)
        vi = b.metal(rgb(136, 58, 8), rgb(255, 178, 64)); vi = mix(vi, rgb(120, 50, 8) * b.occ, ss(0.03, 0.01, np.abs(np.sin(b.z * 11 + 2.4 * np.sin(b.ax * 8))) * 0.14) * 0.5); br = b.metal(rgb(166, 88, 20), rgb(255, 222, 130)); cl = np.where(np.mod(b.x * 14, 1) < 0.28, rgb(196, 84, 44) * b.occ, rgb(52, 56, 66) * (0.5 + 0.7 * b.occ))
        return b.layer(body, ((LEGS, sk), (HEAD, hd), (BONE, hn), (HAIR, b.horn(rgb(20, 14, 18), rgb(66, 50, 52), rgb(126, 104, 98))), (PLATE, vi), (METAL, br), (CLOTH, cl), (LEATHER, b.metal(rgb(22, 26, 40), rgb(92, 104, 136))), (WING, b.metal(rgb(16, 18, 26), rgb(84, 92, 112))),
                              (CLAW, b.horn(rgb(26, 32, 44), rgb(92, 108, 128), rgb(180, 198, 212))), (GLOW, rgb(250, 242, 218) * np.ones_like(sk)), (GEM, mix(rgb(40, 255, 160) * np.ones_like(sk), rgb(255, 60, 40) * np.ones_like(sk), ss(1.95, 2.0, np.abs(b.x)) * 1.0)), (EYE, rgb(255, 210, 60) * np.ones_like(sk))))
    m.paint(FORM, paint, glow=[EYE, GEM], strength=0.7)


@form
def slaglord():
    # the Core's bound stone (Lava Annihilators, Firesworn, Garr): slabs hanging in the air round nothing, a coal of a head with two flames
    # for eyes, forearms bigger than the breast in studded iron with fire running round between, hot boulders rolling where legs would be
    def rock(m, c, r, bone, pid=METAL, n=6, seed=1, squash=(1, 1, 1)):      # (here a hewn block: straight sides, a flat top and foot)
        q = random_(seed); c = V(c); vs, fs, gs = [], [], []; J = [0.85 + 0.3 * q.random() for _ in range(n)]; A = [math.tau * (k + 0.25 * q.random()) / n + seed for k in range(n)]
        rows = [[c + V((math.cos(a) * w * j * squash[0], math.sin(a) * w * j * squash[1], (z + 0.16 * q.uniform(-1, 1)) * squash[2])) * r for a, j in zip(A, J)] for z, w in ((-0.85, 0.72), (-0.45, 1.0), (0.4, 0.96), (0.85, 0.66))]
        for j in range(3):
            for k in range(n): a, b = rows[j], rows[j + 1]; fs.append(tuple(len(vs) + i for i in range(4))); vs += [a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]]; gs += [0.35 + 0.5 * q.random()] * 4
        for R_, o in ((rows[3], 1), (rows[0], -1)): fs.append(tuple(range(len(vs), len(vs) + n))[::o]); vs += R_; gs += [0.8 if o > 0 else 0.3] * n
        m.bits.add(vs, fs, pid, gs, bone)
    m = Man(KK, OUT, 'Slaglord', leg=2.0, sh=0.62, arm=1.45, w=0.5, ak=0.4, lk=0.4, hk=0.5, fk=0.4, bend={'spine': 4, 'chest': 10, 'head': -6}, wide=1.8, toes=0); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    # the breast: long flat slabs laid one on another, widest at the top
    for i, (x, y, z, r, sq, n) in enumerate(((0.0, 0.06, 0.2, 0.5, (1.4, 0.9, 0.44), 7), (0.12, -0.08, 0.06, 0.5, (1.5, 0.85, 0.42), 7), (-0.12, 0.0, -0.08, 0.5, (1.35, 0.85, 0.44), 7), (0.05, 0.0, -0.24, 0.42, (1.25, 0.8, 0.45), 6), (-0.3, 0.05, 0.26, 0.3, (1, 0.9, 0.55), 6), (0.33, 0.08, 0.22, 0.28, (1, 0.9, 0.6), 6))): rock(m, CH + V((x, y, z)), r, 'chest', n=n, seed=11 + i, squash=sq)
    for i, (x, dz, r) in enumerate(((0.02, -0.42, 0.26), (-0.05, -0.6, 0.19))): rock(m, V((x, SP.y, CH.z + dz - 0.05)), r, 'spine', n=6, seed=31 + i, squash=(1.2, 1, 0.42))
    rock(m, HD + V((0, -0.14, 0.32)), 0.14, 'head', n=6, seed=41, squash=(1.15, 1, 0.8)); e = HD + V((0, -0.25, 0.35))
    for s in (1, -1): m.ball(e + V((0.06 * s, -0.005, -0.01)), (0.035, 0.02, 0.026), EYE, 'head', g=1); tg(e + V((0.065 * s, 0.03, 0.03)), (0.05 * s, 0.1, 1), 0.34, 0.05, WING, 'head', bend=V((0, 0.5, 1)), bendk=0.3)
    for s, x in SIDES:
        u, a, h = bh(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bh(f'hand.{x}'); f = bt(f'lowerarm.{x}')
        rock(m, u + V((0.02 * s, 0.05, 0.38)), 0.34, f'upperarm.{x}', n=5, seed=51 + s, squash=(1.0, 0.9, 0.72)); rock(m, u + V((0.2 * s, 0.0, 0.18)), 0.2, f'upperarm.{x}', n=5, seed=54 + s, squash=(1, 1, 0.7))
        ax = (f - a).normalized(); L = (f - a).length; P = lambda t: a + ax * L * t       # the forearm
        rock(m, P(-0.12), 0.36, f'lowerarm.{x}', n=7, seed=61 + s, squash=(0.8, 1, 1)); K.lathe(m.bits, P(0.05), ax, [(0, 0.3), (0, 0.345), (L * 0.55, 0.355), (L * 0.55, 0.3)], GLOW, f'lowerarm.{x}', sides=10)
        for t in (0.05, 0.62):
            ring(m.bits, P(t), ax, 0.33, 0.14, 0.085, PLATE, f'lowerarm.{x}', sides=10)
            for k in range(8): q = math.tau * (k + 0.5) / 8; m.ball(P(t) + V((0, math.sin(q), math.cos(q))) * 0.42, (0.04, 0.04, 0.04), FUR, f'lowerarm.{x}', seg=6, rings=4)
        for i, (t, dy, dz, r, sq) in enumerate(((1.02, 0, 0, 0.36, (1.0, 1.0, 0.95)), (1.55, -0.2, 0.05, 0.27, (1.55, 0.72, 0.7)), (1.6, 0.03, 0.1, 0.28, (1.6, 0.68, 0.7)), (1.52, 0.24, 0.05, 0.25, (1.5, 0.72, 0.7)), (1.3, -0.3, -0.12, 0.2, (1.4, 0.75, 0.75)))): rock(m, P(t) + V((0, dy, dz)), r, f'hand.{x}' if t > 1.2 else f'lowerarm.{x}', n=6, seed=71 + i + 9 * s, squash=sq)
        foot = bh(f'foot.{x}')
        rock(m, V((foot.x * 1.5, foot.y - 0.05, 0.18)), 0.36, f'foot.{x}', pid=CLOTH, n=6, seed=91 + s, squash=(1.1, 1, 0.6)); rock(m, V((foot.x * 0.42, foot.y - 0.42 + 0.75 * (s > 0), 0.12)), 0.24, f'foot.{x}', pid=CLOTH, n=6, seed=94 + s, squash=(1.1, 1, 0.6))
    for o, c in [(m.body, CH + V((0, 0.05, 0)))] + [(l, V((0, SP.y, CH.z - 0.45))) for l in m.legs]:       # (no flesh between: what's left of it hides in the breast)
        for v in o.data.vertices: v.co = c + (v.co - c) * 0.02
    PAL = {'umber': ((30, 22, 22), (92, 70, 64), (160, 132, 118)), 'gharr': ((9, 8, 11), (38, 34, 40), (90, 82, 92)), 'earth': ((84, 68, 52), (166, 146, 118), (222, 206, 176))}
    def paint(b, N_='umber'):
        T = [rgb(*c) for c in PAL[N_]]; n = b.noise(3.0, 3, 5); st = b.hide(*T, 3.5) * (0.5 + 0.5 * b.occ); lay = 0.5 + 0.5 * np.sin(b.z * 46 + b.noise(2.5, 2, 8) * 9); st = st * (0.8 + 0.3 * ss(0.2, 0.95, b.g)) * (0.8 + 0.28 * lay); st = mix(st, T[2], ss(0.45, 0.9, b.up) * 0.5)
        hot = N_ != 'earth'; under = ss(0.34, 0.08, b.ao) * (0.3 + 0.7 * n); st = mix(st, rgb(176, 40, 14), under * (0.65 if hot else 0)); fr = mix(rgb(250, 92, 16), rgb(255, 214, 90), ss(0.3, 0.7, n)); ru = ss(0.03, 0.016, np.abs(np.mod(b.noise(7, 2, 3) * 3, 1) - 0.5)); fr = mix(fr, rgb(130, 24, 8), ru * 0.6)
        bo = mix(mix(rgb(206, 66, 34), rgb(120, 30, 18), n), st, ss(0.0, 0.6, b.up)) if hot else st; ir = b.metal(rgb(44, 42, 46), rgb(180, 176, 178)); fl = mix(mix(rgb(255, 236, 130), rgb(255, 150, 34), ss(0.1, 0.6, b.g)), rgb(220, 60, 10), ss(0.6, 1, b.g))
        return b.layer(st, ((LEGS, st), (METAL, st), (CLOTH, bo), (GLOW, fr), (PLATE, ir), (FUR, ir * 1.15), (WING, fl), (EYE, rgb(255, 210, 90) * np.ones_like(st))))
    def every(b): [K.save_tex(paint(b, c), f'{OUT}/{FORM}-{c}_texture.png') for c in list(PAL)[1:]]; return paint(b)
    m.paint(FORM, every, glow=[EYE, WING, GLOW], strength=0.8)


if __name__ == '__main__': FORMS[FORM]()
