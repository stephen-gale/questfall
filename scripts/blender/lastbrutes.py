# Three of Northrend's walkers we had lent others' bodies for (2026-12-31; each shaped beside WoW's own model turned in eight views), on KayKit's Barbarian
# rig (outkit.py's `Man`), so they play the Adventurers' own clips:
#
#   direfurbolg   the Grizzly Hills' Frostpaws: a pale bear twice a furbolg's size, bent so far over that his roaring head hangs before his chest; a shaggy mane
#                 up over the shoulders, arms to his knees ending in great dark paws; leather bands on the arms, a string of thorns with a skull on it, a hide loincloth.
#   taunka        the bison-folk (Risen Longrunner, Vengeful Taunka Spirit): a tauren's height, humped and black-maned, the broad head low, short horns, a long beard
#                 between two beaded braids; hide shoulder pads edged with fur, thorned arm straps, an open red jerkin, laced trousers, fur at the knee, great hooves.
#   goblinsapper  the Storm Peaks' Goblin Sapper, a goblin woman: cropped red hair, goggles alight, a steel breastplate cut off above a bare midriff, a
#                 buckled belt, great flared gauntlets with clawed fingers, thigh plates on straps, banded boots.
#
#   python scripts/blender/lastbrutes.py <KayKit Adventurers dir> <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outkit import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]
K.POS, K.AO_DIST = 0.16, 0.26
STUD, DARK = 6, 14
unpack = lambda m: (m.tg, m.HP, m.SP, m.CH, m.HD)
rng = np.random.default_rng(7)
def shag(m, n, zs, a0, a1, L, w, pid, bone, d, tree=None, flat=0.45, jit=0.25, bend=(0, 0.2, -1), bendk=0.6, out=0.3):
    """Locks of fur standing off the skin in rows: at angles a0..a1 round the body (0 the front) at each height."""
    for r, z in enumerate(zs):
        for i in range(n):
            a = a0 + (a1 - a0) * (i + 0.5 * (r % 2)) / max(1, n - 1); c, q = m.at(a, z, tree)
            if c and abs(c.x) < 0.62: m.tg(c - q * 0.05, V(d) + q * out + V((0, 0, jit * (rng.random() - 0.5))), L * (0.8 + 0.4 * rng.random()), w, pid, bone, flat=flat, rings=5, bend=V(bend), bendk=bendk)
def limbfur(m, bone, t, n, L, w, pid, down=1.0):
    c, d, r = m.on(bone, t)
    a = V((0, 0, 1)).cross(d); a = (a if a.length > 0.1 else V((1, 0, 0))).normalized(); b = d.cross(a).normalized()
    for i in range(n): q = a * math.cos(math.tau * i / n) + b * math.sin(math.tau * i / n); m.tg(c + q * (r - 0.03), d * down + q * 0.22, L * (0.85 + 0.3 * rng.random()), w, pid, bone, flat=0.5, rings=4)


def direfurbolg():
    m = Man(KK, OUT, 'Direfurbolg', leg=2.0, sh=0.5, arm=1.75, w=1.5, ak=1.35, lk=1.45, hk=1.7, fk=1.9, bend={'spine': 14, 'chest': 26, 'head': -34}, wide=1.7, waist=1.15, belly=0.7, hump=1.7, fingers=0, toes=3, spine=1.6, digi=0.9, body_ratio=0.05, leg_ratio=0.07); tg, HP, SP, CH, HD = unpack(m)
    def sculpt(b):
        b(0, 0.02, 0.05, 0.16, 1.2, 1.05, 1.0); b(0, 0.1, 0.02, 0.15, 1.2, 1, 1.05); b(0, -0.1, 0.045, 0.11, 1.15, 1.1, 0.85); b(0, -0.17, 0.045, 0.092, 1.1, 1.05, 0.8); b(0, -0.225, 0.05, 0.075, 1.1, 0.9, 0.8)
        b(0, -0.05, -0.14, 0.07, 1.1, 1.1, 0.7); b(0, -0.13, -0.175, 0.055, 1.05, 1.15, 0.65); b(0, -0.2, -0.2, 0.042, 1, 1.0, 0.7)
        for s, _ in SIDES: b(0.115 * s, -0.02, -0.02, 0.09, 1, 1, 1.25); b(0.055 * s, -0.09, 0.115, 0.038, 1.2, 1.1, 0.7); b(0.05 * s, -0.24, 0.035, 0.036); b(0.125 * s, 0.05, 0.165, 0.045, 1, 0.6, 1.1)
    m.head((0, -0.16, -0.1), sculpt, 2.15, ratio=0.09); hp, k = m.hp, m.hs
    m.ball(hp(0, -0.292, 0.085), (0.042 * k, 0.026 * k, 0.026 * k), DARK, 'head', g=0.6); m.ball(hp(0, -0.1, -0.06), (0.075 * k, 0.12 * k, 0.07 * k), MOUTH, 'head', g=0.1); tg(hp(0, -0.04, -0.125), (0, -1, -0.25), 0.2 * k, 0.045 * k, MOUTH, flat=0.4, g0=0.6)
    m.eyes(0.088, 0.125, (0.017, 0.012, 0.01), -0.45)
    for s in (1, -1): m.ball(hp(0.082 * s, -0.115, 0.152), (0.05 * k, 0.045 * k, 0.017 * k), LEGS, 'head', rot((0, 1, 0), -0.45 * s), 0.8, 10, 6)
    for s, x in SIDES:
        for i, (px, py, pz, L, w) in enumerate(((0.045, -0.275, 0.0, 0.085, 0.017), (0.072, -0.2, -0.005, 0.045, 0.014), (0.02, -0.295, 0.0, 0.04, 0.012), (0.08, -0.13, -0.012, 0.04, 0.014))): tg(hp(px * s, py, pz), (0, 0, -1), L * k, w * k, BONE, rings=4)
        for px, py, pz, L in ((0.036, -0.215, -0.175, 0.075), (0.055, -0.16, -0.155, 0.045), (0.065, -0.1, -0.13, 0.04)): tg(hp(px * s, py, pz), (0.1 * s, -0.1, 1), L * k, 0.014 * k, BONE, rings=4)
        m.ball(hp(0.128 * s, 0.03, 0.17), (0.028 * k, 0.012 * k, 0.034 * k), DARK, 'head', g=0.2)
        for i in range(9): a = -0.6 + 0.35 * i; tg(hp(0.115 * s * math.cos(a) + 0.02 * s, 0.06, 0.03 + 0.14 * math.sin(a)), (0.75 * s * math.cos(a) + 0.15 * s, 0.75, math.sin(a) * 0.8), 0.2 * k, 0.1 * k, FUR, flat=0.35, rings=5)       # the ruff
        for i in range(3): tg(hp((0.14 - 0.02 * i) * s, -0.02 + 0.04 * i, -0.06 - 0.04 * i), (0.5 * s, 0.45, -0.85), 0.15 * k, 0.085 * k, FUR, flat=0.35, rings=5)
        tg(hp(0.09 * s, -0.045, 0.14), (0.55 * s, -0.35, 0.9), 0.1 * k, 0.022 * k, BONE, rings=5, bend=V((-0.6 * s, 0, 0.4)), bendk=0.5)       # thorns at the brow
        m.cuff(f'upperarm.{x}', 0.62, 0.86, 0.012, 0.012, LEATHER); m.cuff(f'upperarm.{x}', 0.6, 0.65, 0.026, 0.026, CLOTH); m.cuff(f'upperarm.{x}', 0.83, 0.88, 0.026, 0.026, CLOTH)
        c, dd, rr = m.on(f'lowerarm.{x}', 0.12)
        for i in range(5): tg(c + V((0.1 * s * i, 0.04, 0.0)) + V((0, rr * 0.7, 0)), (0.5 * s, 0.9, -0.55), 0.24, 0.12, FUR, f'lowerarm.{x}', flat=0.35, rings=4)       # the elbow's shag
        h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); d_ = (e - h).normalized()       # long dark fingers, crooked, a claw on each
        for i in range(4):
            u_ = (i - 1.5) / 1.5; b0 = e + V((0, 0.13 * u_, 0)) - d_ * 0.04; f_ = (d_ + V((0, 0.3 * u_, -0.12))).normalized(); b1 = b0 + f_ * 0.2; g_ = (f_ + V((-0.25 * s, 0, -0.75))).normalized(); b2 = b1 + g_ * 0.17
            K.lathe(m.bits, b0, b1 - b0, [(0, 0.065), (0.2, 0.055)], WING, f'hand.{x}', sides=7); m.ball(b1, 0.058, WING, f'hand.{x}', seg=7, rings=5); K.lathe(m.bits, b1, b2 - b1, [(0, 0.055), (0.17, 0.042)], WING, f'hand.{x}', sides=7); tg(b2 - g_ * 0.02, g_, 0.17, 0.045, DARK, f'hand.{x}', rings=4, bend=V((-0.5 * s, 0, -0.6)), bendk=0.6)
        t0 = h.lerp(e, 0.4) + V((0, -0.14, -0.02)); g_ = V((0.45 * s, -0.75, -0.5)).normalized(); K.lathe(m.bits, t0, g_, [(0, 0.06), (0.17, 0.045)], WING, f'hand.{x}', sides=7); tg(t0 + g_ * 0.15, g_, 0.15, 0.042, DARK, f'hand.{x}', rings=4, bend=V((0.4 * s, 0, -0.7)), bendk=0.6)
    for i in range(7): a = math.pi * (i / 6); tg(hp(0.1 * math.cos(a), 0.06, 0.1 + 0.06 * math.sin(a)), (0.45 * math.cos(a), 0.75, 0.9), 0.2 * k, 0.09 * k, FUR, flat=0.4, rings=5)       # the crest between the ears
    for r_, (dy, n, wd, L_) in enumerate(((0.02, 7, 0.34, 0.36), (0.14, 8, 0.42, 0.4), (0.27, 9, 0.46, 0.42), (0.4, 8, 0.44, 0.42), (0.52, 7, 0.36, 0.42))):       # the mane: broad locks lying over one another, up behind the head and down over the hump and shoulders
        for i in range(n):
            u = (i - (n - 1) / 2) / ((n - 1) / 2); o = V((HD.x + wd * u, HD.y + dy, 9)); c = K.hit(m.btree, o, V((0, 0, -1)))[0]
            if c and c.z > CH.z - 0.1: tg(c - V((0, 0, 0.08)), (0.7 * u, 0.5 + 0.12 * r_, 0.95 - 0.2 * r_ - 0.45 * abs(u)), L_ * (0.85 + 0.35 * rng.random()), 0.17, FUR, 'chest', flat=0.36, rings=5, bend=V((0.3 * u, 0.5, -1)), bendk=0.8)
    # the thorns and skull hung round his neck
    P = []
    for i in range(15):
        t = i / 14 * 2 - 1; z = CH.z + 0.3 - 0.58 * (1 - t * t); c, q = m.at(t * 0.72, z); P.append((c + q * 0.03) if c else None)
    P = [p for p in P if p]
    for i, p in enumerate(P):
        m.ball(p, 0.034, LEATHER, 'chest', seg=7, rings=5); i % 2 == 0 and tg(p, (p.x * 1.6, -1, -0.3), 0.17, 0.034, BONE, 'chest', rings=4)
        if i: a, b = P[i - 1], p; K.lathe(m.bits, a, b - a, [(0, 0.014), ((b - a).length, 0.014)], LEATHER, 'chest', sides=5)
    s0 = P[len(P) // 2] + V((0, -0.07, -0.12)); m.ball(s0, (0.105, 0.1, 0.1), BONE, 'chest', g=0.8); m.ball(s0 + V((0, -0.035, -0.09)), (0.065, 0.07, 0.05), BONE, 'chest', g=0.7)
    for s, _ in SIDES: m.ball(s0 + V((0.042 * s, -0.088, 0.0)), (0.03, 0.02, 0.032), DARK, 'chest', g=0, seg=8, rings=5); m.ball(s0 + V((0.08 * s, -0.05, -0.03)), 0.035, BONE, 'chest', seg=7, rings=5)
    m.ball(s0 + V((0, -0.1, -0.045)), (0.014, 0.012, 0.022), DARK, 'chest', g=0, seg=6, rings=4)
    for i in range(5): tg(s0 + V((0.025 * (i - 2), -0.09, -0.115)), (0, 0, -1), 0.04, 0.013, BONE, 'chest', rings=3)
    m.belt(0.03, 0.09, LEATHER, off=0.0, th=0.035)
    for f in (1, -1):       # the loincloth, before and behind, its hem in rags
        c = [m.at((0 if f > 0 else math.pi) + a, HP.z + 0.0)[0] for a in (-0.55, 0, 0.55)]
        if all(c):
            for j, u in enumerate((-0.6, 0, 0.6)): b = c[1].lerp(c[2] if u > 0 else c[0], abs(u)); tg(b + V((0, -0.02 * f, 0.04)), (-0.35 * (b.x - c[1].x), -0.1 * f, -1), 0.46 - 0.2 * abs(u), 0.2, CLOTH, 'hips', flat=0.14, rings=6, profile=lambda t: 1 - t ** 2.2)
    m.toeclaws(0.15, 0.045, 3, pid=DARK)
    d, md, l = rgb(78, 74, 70), rgb(122, 117, 110), rgb(174, 169, 160)
    def paint(p):
        hair = 0.74 + 0.26 * p.strands(24.0); up_ = ss(-0.7, 0.9, p.up); fur = mix(d * 1.25, l, 0.25 + 0.6 * up_) * hair * p.occ; grey = mix(rgb(56, 52, 52), rgb(138, 130, 126), 0.2 + 0.6 * up_) * hair * p.occ
        hand = np.clip(ss(CH.x + 1.15, CH.x + 1.45, p.ax), 0, 1); low = ss(0.5, 0.18, p.z); fur = mix(fur, md * hair, 0.35); body = mix(fur, grey, np.maximum(hand, low)); belly = ss(0.45, 0.1, p.ax) * p.front * ss(SP.z + 0.4, SP.z, p.z); body = mix(body, l * 0.86 * p.occ, belly * 0.4)
        hd = mix(fur, grey * 1.15, ss(HD.y - 0.42, HD.y - 0.6, p.y) * 0.85); eye = np.exp(-(((p.ax - 0.085 * k) / (0.045 * k)) ** 2 + ((p.z - m.HC.z - 0.12 * k) / (0.035 * k)) ** 2)) * ss(0, 0.3, p.front); hd = mix(hd, rgb(48, 42, 40), eye * 0.8)
        lea = mix(rgb(58, 32, 16), rgb(134, 82, 40), p.noise(6.0)) * p.occ; clo = mix(rgb(70, 46, 18), rgb(146, 98, 42), p.noise(5.0)) * (0.8 + 0.2 * p.strands(20.0)) * p.occ
        return p.layer(body, ((LEGS, body), (HEAD, hd), (WING, mix(rgb(40, 36, 38), rgb(96, 88, 88), ss(-0.6, 0.8, p.up)) * (0.75 + 0.25 * p.strands(22.0))), (FUR, mix(md, l * 1.08, ss(0.1, 0.95, p.g)) * (0.72 + 0.28 * p.strands(26.0))), (LEATHER, lea), (CLOTH, clo), (BONE, p.horn(rgb(104, 80, 42), rgb(178, 150, 96), rgb(232, 214, 168))), (DARK, mix(rgb(16, 14, 14), rgb(70, 64, 62), p.g)), (MOUTH, mix(rgb(70, 14, 8), rgb(206, 74, 36), p.g)), (EYE, rgb(255, 214, 120) * np.ones_like(p.g))))
    m.paint(FORM, paint, glow=())


def taunka():
    def bones(eb):
        h = eb['hips'].head.copy(); T = [h + V((0, 0.24, 0.08)), h + V((0, 0.5, -0.12)), h + V((0, 0.7, -0.42)), h + V((0, 0.82, -0.72))]
        for i in range(3): b = eb.new(f'tail_{i}'); b.head, b.tail = T[i], T[i + 1]; b.parent = eb['hips' if i == 0 else f'tail_{i - 1}']
    m = Man(KK, OUT, 'Taunka', leg=2.3, sh=0.42, arm=1.5, w=1.18, ak=1.15, lk=0.86, hk=1.35, fk=0.75, bend={'spine': 8, 'chest': 20, 'head': -24}, wide=1.55, waist=0.98, hump=1.4, digi=1.2, fingers=3, toes=0, spine=1.4, bones=bones, body_ratio=0.05, leg_ratio=0.07); tg, HP, SP, CH, HD = unpack(m)
    def sculpt(b):
        b(0, 0.03, 0.05, 0.14, 1.05, 1.1, 1.15); b(0, -0.07, 0.06, 0.11, 1.05, 0.9, 1.2); b(0, -0.12, -0.04, 0.09, 1.1, 0.9, 1.0); b(0, -0.17, -0.085, 0.085, 1.3, 0.8, 0.85); b(0, -0.17, -0.03, 0.05, 1.3, 0.8, 1.3); b(0, -0.12, -0.135, 0.072, 1.4, 0.95, 0.7); b(0, -0.155, 0.01, 0.045, 0.9, 0.8, 1.6)
        for s, _ in SIDES: b(0.065 * s, -0.135, 0.075, 0.042, 1.4, 0.9, 0.62); b(0.05 * s, -0.215, -0.07, 0.034, 1.1, 0.8, 0.8); b(0.1 * s, -0.04, -0.03, 0.07, 0.9, 1, 1.4)
    m.head((0, -0.17, 0.05), sculpt, 1.6, ratio=0.13); hp, k = m.hp, m.hs; m.eyes(0.066, 0.04, (0.014, 0.006, 0.006), -0.35)
    m.ball(hp(0, -0.228, -0.07), (0.052 * k, 0.018 * k, 0.03 * k), FIN, 'head', g=0.6); [m.ball(hp(0.028 * s, -0.244, -0.075), (0.012 * k, 0.008 * k, 0.012 * k), DARK, 'head', g=0, seg=7, rings=5) for s in (1, -1)]; m.ball(hp(0, -0.2, -0.118), (0.075 * k, 0.03 * k, 0.017 * k), FIN, 'head', g=0.8); m.ball(hp(0, -0.198, -0.136), (0.066 * k, 0.026 * k, 0.008 * k), DARK, 'head', g=0.0); m.ball(hp(0, -0.193, -0.152), (0.062 * k, 0.03 * k, 0.017 * k), FIN, 'head', g=0.9)
    for i in range(7): u = (i - 3) / 3; tg(hp(0.08 * u, -0.135 + 0.05 * abs(u), -0.16 + 0.06 * abs(u)), (0.1 * u, -0.1, -1), (0.36 - 0.12 * abs(u)) * k, 0.05 * k, HAIR, flat=0.55, rings=6, g0=0.25)       # the beard
    for s, x in SIDES:
        tg(hp(0.1 * s, 0.03, 0.14), (0.9 * s, -0.1, 0.35), 0.19 * k, 0.045 * k, BONE, rings=8, sides=8, bend=V((-0.35 * s, -0.1, 1)), bendk=1.1)
        tg(hp(0.115 * s, 0.05, 0.07), (1 * s, 0.35, -0.35), 0.13 * k, 0.035 * k, HAIR, flat=0.4, rings=5, g0=0.4)       # ears
        tg(hp(0.025 * s, -0.17, 0.085), (1 * s, 0.25, 0.35), 0.12 * k, 0.03 * k, FUR, flat=0.5, rings=4); [tg(hp(0.05 * s * i, -0.1, 0.16), (0.3 * s * i, -0.55, -0.35), 0.1 * k, 0.04 * k, FUR, flat=0.5, rings=4) for i in (0.3, 1.0, 1.7)]       # brow
        z0 = hp(0.105 * s, -0.05, -0.02)       # the braids: strand over strand, two white beads, a loose end
        for i in range(6): m.ball(z0 + V((0.012 * s * (-1) ** i, -0.012 * i, -0.075 * i)), (0.038, 0.036, 0.052), HAIR if i % 2 else FUR, 'head', rot((0, 1, 0), 0.5 * (-1) ** i), 0.5, 8, 6)
        for i in range(2): m.ball(z0 + V((0, -0.075, -0.45 - 0.06 * i)), (0.05, 0.05, 0.028), STUD, 'head', g=1, seg=10, rings=5)
        for i in range(3): tg(z0 + V((0, -0.08, -0.53)), (0.25 * (i - 1), 0, -1), 0.2, 0.035, HAIR, rings=4)
        for i in range(4): tg(hp(0.09 * s, 0.03 + 0.03 * i, -0.02 - 0.03 * i), (0.35 * s, 0.35, -1), 0.24 * k, 0.05 * k, FUR, flat=0.5, rings=5)
        # hide pads, their edges hung with grey fur; the straps under them set with thorns
        u = bh(f'upperarm.{x}')
        top_ = K.hit(m.btree, V((u.x + 0.02 * s, u.y, 5)), V((0, 0, -1)))[0]; zt = (top_.z if top_ else u.z + 0.2) + 0.07; NU, NV = 7, 6
        P_ = lambda a, v: V((u.x + s * (-0.1 + 0.6 * v), u.y + 0.02 + (0.27 + 0.1 * v) * a, zt + 0.08 - 0.3 * max(0, v - 0.2) ** 1.3 - (0.12 + 0.08 * v) * abs(a) ** 2.0))
        vs = [P_(-1 + 2 * i / (NU - 1), j / (NV - 1)) - V((0, 0, q_)) for q_ in (0, 0.045) for j in range(NV) for i in range(NU)]; O = NU * NV; fs = []
        for j in range(NV - 1):
            for i in range(NU - 1): a_ = j * NU + i; f_ = (a_, a_ + 1, a_ + NU + 1, a_ + NU); f_ = f_ if s > 0 else f_[::-1]; fs += [f_[::-1], tuple(q + O for q in f_)]
        rim = [i for i in range(NU)] + [j * NU + NU - 1 for j in range(1, NV)] + [(NV - 1) * NU + i for i in range(NU - 2, -1, -1)] + [j * NU for j in range(NV - 2, 0, -1)]
        for a_, b_ in zip(rim, rim[1:] + rim[:1]): fs += [(a_, b_, b_ + O, a_ + O), (a_ + O, b_ + O, b_, a_)][:: 1 if s > 0 else -1][:1]
        m.bits.add(vs, fs, CLOTH, 0.6, f'upperarm.{x}')
        E_ = [(-1, v / 7, 0, -0.35) for v in range(1, 8)] + [(-1 + i / 7, 1, 0.35, 0) for i in range(15)] + [(1, v / 7, 0, 0.35) for v in range(7, 0, -1)]
        for a, v, ox, oy in E_: tg(P_(a, v) + V((0, 0, -0.01)), (ox * s, oy, -1), 0.13 + 0.06 * rng.random(), 0.055, WING, f'upperarm.{x}', flat=0.35, rings=3, sides=4)
        m.cuff(f'upperarm.{x}', 0.52, 0.62, 0.014, 0.014, LEATHER); cc, dd, rr = m.on(f'upperarm.{x}', 0.57)
        for i in range(8): a = math.tau * i / 8; e = V((0, 0, 1)).cross(dd).normalized(); g = dd.cross(e); q = e * math.cos(a) + g * math.sin(a); tg(cc + q * rr, q, 0.08, 0.022, STUD, f'upperarm.{x}', rings=4)
        for i in range(4): m.cuff(f'lowerarm.{x}', 0.3 + 0.15 * i, 0.46 + 0.15 * i, 0.012, 0.026, DARK, wob=None)
        limbfur(m, f'lowerleg.{x}', 0.1, 12, 0.15, 0.075, WING); limbfur(m, f'lowerleg.{x}', 0.06, 14, 0.09, 0.06, WING, down=-0.8)
        f = bh(f'foot.{x}')       # a cloven hoof, flaring to the ground, hair falling over it
        for h in (1, -1):
            R_ = [(0.42, 0.12, 0.04, 0.1, 0.1), (0.3, 0.06, 0.05, 0.12, 0.15), (0.15, -0.02, 0.075, 0.135, 0.2), (0.02, -0.08, 0.1, 0.14, 0.26), (0.0, -0.08, 0.1, 0.13, 0.25)]; vs = [V((f.x + ox * h + rx * math.cos(math.tau * i / 10), f.y + oy + ry * math.sin(math.tau * i / 10), z)) for z, oy, ox, rx, ry in R_ for i in range(10)]
            m.bits.add(vs, [(r * 10 + (i + 1) % 10, r * 10 + i, r * 10 + 10 + i, r * 10 + 10 + (i + 1) % 10) for r in range(4) for i in range(10)] + [tuple(range(10)), tuple(49 - i for i in range(10))], CLAW, 0.5, f'foot.{x}')
        # the jerkin's straps: over the shoulder and round under the arm
        for a0, a1, z0_, z1_, n in ((0.42, 0.62, SP.z + 0.05, CH.z + 0.36, 9), (math.pi - 0.42, math.pi - 0.75, SP.z + 0.05, CH.z + 0.3, 9)):
            Q = [m.at((a0 + (a1 - a0) * i / (n - 1)) * s, z0_ + (z1_ - z0_) * i / (n - 1)) for i in range(n)]; Q = [c_ + q_ * 0.012 for c_, q_ in Q if c_]
            vs, fs = [], []
            for i, p_ in enumerate(Q): d_ = Q[min(i + 1, len(Q) - 1)] - Q[max(i - 1, 0)]; q_ = V((p_.x, p_.y, 0)).normalized(); w_ = d_.cross(q_).normalized() * 0.055; e_ = q_ * 0.02; vs += [p_ - w_ - e_, p_ - w_ + e_, p_ + w_ + e_, p_ + w_ - e_]
            for i in range(len(Q) - 1): fs += [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for j in range(4)]
            m.bits.add(vs, fs, METAL, 0.6, ['spine' if i // 4 < 4 else 'chest' for i in range(len(vs))])
    m.band(SP.lerp(CH, 0.75).z, 0.09, METAL, 'chest', off=0.0, th=0.03, most=0.75, n=30)
    for i in range(7): c, q = m.at(-0.9 + 0.3 * i, SP.lerp(CH, 0.75).z); c and m.ball(c + q * 0.035, 0.03, STUD, 'chest', seg=8, rings=5)
    m.belt(0.1, 0.15, LEATHER, off=0.0, th=0.04)
    for i in range(12): c, q = m.at(math.tau * i / 12, HP.z + 0.1); c and m.ball(c + q * 0.045, (0.032, 0.032, 0.04), STUD, 'hips', seg=6, rings=4)
    top = CH.z + 0.42; shag(m, 7, [top - 0.0, top - 0.14, top - 0.28, top - 0.42], 2.3, math.tau - 2.3, 0.36, 0.16, FUR, 'chest', (0, 0.15, -0.8)); shag(m, 3, [CH.z - 0.06], 2.85, math.tau - 2.85, 0.34, 0.14, FUR, 'spine', (0, 0.1, -0.9))
    for i in range(11): t = i / 10; b = hp(0, 0.0, 0.19).lerp(HD + V((0, 0.16, 0.24)), t); [tg(b + V((0.05 * s, 0, -0.03)), (0.35 * s, 0.35 + 0.5 * t, 0.9 - 0.5 * t), 0.24, 0.085, FUR, 'head' if t < 0.6 else 'chest', flat=0.5, rings=5) for s in (1, 0, -1)]
    T = [bh('tail_0'), bh('tail_1'), bh('tail_2'), bt('tail_2')]
    for i in range(3): K.lathe(m.bits, T[i], T[i + 1] - T[i], [(-0.06, (0.055, 0.046, 0.037)[i]), ((T[i + 1] - T[i]).length + 0.03, (0.046, 0.037, 0.03)[i])], HAIR, f'tail_{i}', sides=8)
    for i in range(7): a = math.tau * i / 7; tg(T[3] + V((0, 0, 0.08)), (math.cos(a) * 0.3, 0.35 + math.sin(a) * 0.3, -1), 0.36, 0.07, FUR, 'tail_2', flat=0.5, rings=5, profile=lambda t: 0.5 + 2 * t if t < 0.3 else 1.1 * (1 - ((t - 0.3) / 0.7) ** 1.6))
    d, md, l = rgb(30, 22, 18), rgb(56, 42, 35), rgb(86, 66, 55)
    def paint(p):
        skin = mix(md * 0.9, l, ss(-0.5, 0.9, p.up)) * (0.8 + 0.2 * p.strands(26.0)) * p.occ; jk = mix(rgb(40, 22, 18), rgb(70, 42, 32), p.noise(5.0)) * p.occ; back = ss(0.0, 0.25, -p.front) + ss(0.3, 0.42, p.ax); body = mix(skin, jk, np.clip(back, 0, 1) * ss(HP.z + 0.1, HP.z + 0.2, p.z) * ss(CH.z + 0.3, CH.z + 0.2, p.z) * ss(0.55, 0.45, p.ax))
        tr = p.hide(rgb(16, 18, 22), rgb(44, 44, 50), rgb(84, 80, 76), 5.0); lace = ss(0.8, 0.9, np.sin(p.z * 46 + 4 * p.ax)) * ss(0.35, 0.55, p.noise(3.0)); tr = mix(tr, rgb(170, 136, 88), lace * 0.7) * 0.85; patch = ss(0.52, 0.56, p.noise(2.2, 2, 4)); tr = mix(tr, rgb(44, 32, 27), patch * 0.7) * p.occ
        body = mix(body, tr, ss(HP.z + 0.1, HP.z + 0.04, p.z)); low = mix(tr, p.fur(rgb(28, 18, 15), rgb(54, 37, 30), rgb(84, 60, 50), 10.0) * p.occ, ss(0.5, 0.36, p.z))
        hd = p.hide(rgb(40, 28, 22), rgb(80, 60, 47), rgb(122, 96, 76), 5.0) * p.occ; eye = np.exp(-(((p.ax - 0.056 * k) / (0.03 * k)) ** 2 + ((p.z - m.HC.z - 0.045 * k) / (0.022 * k)) ** 2)) * ss(0, 0.3, p.front); hd = mix(hd, rgb(40, 18, 12), eye * 0.85); hd = mix(hd, rgb(74, 52, 40) * p.occ, ss(0.06 * k, 0.12 * k, p.ax) * 0.6)
        pad = mix(rgb(40, 28, 32), rgb(84, 62, 66), p.noise(4.0)); seam = ss(0.03, 0.01, np.abs(p.noise(2.4, 2, 6) - 0.5)); pad = mix(pad, rgb(22, 12, 14), seam * 0.8) * (0.55 + 0.45 * p.occ)
        return p.layer(body, ((LEGS, low), (HEAD, hd), (HAIR, p.fur(rgb(42, 28, 21), rgb(80, 57, 42), rgb(118, 88, 68), 14.0) * (0.6 + 0.4 * p.g)), (FUR, p.fur(rgb(14, 10, 8), rgb(44, 30, 22), rgb(88, 64, 46), 14.0) * (0.55 + 0.45 * ss(0, 0.6, p.g))), (WING, mix(rgb(40, 40, 38), rgb(128, 128, 118), p.g)), (CLOTH, pad), (METAL, mix(rgb(62, 36, 25), rgb(116, 72, 48), ss(-0.5, 0.8, p.up)) * (0.7 + 0.3 * p.noise(8.0))),
            (FIN, mix(rgb(44, 32, 40), rgb(150, 132, 148), ss(-0.6, 0.7, p.up)) * p.occ), (LEATHER, mix(rgb(36, 24, 21), rgb(78, 56, 48), p.noise(6.0)) * p.occ), (STUD, mix(rgb(130, 126, 118), rgb(236, 232, 222), ss(-0.3, 0.9, p.up))), (BONE, p.horn(rgb(34, 28, 26), rgb(82, 72, 64), rgb(150, 138, 120))), (DARK, mix(rgb(18, 16, 20), rgb(72, 64, 74), p.g) * p.occ), (CLAW, mix(rgb(28, 18, 15), rgb(62, 42, 34), p.noise(4.0) * 0.6 + 0.4 * ss(0.3, 0, p.z)) * (0.6 + 0.4 * p.occ)), (EYE, rgb(255, 190, 90) * np.ones_like(p.g))))
    swing = lambda a, b=1: lambda t: {f'tail_{i}': ((0, 0, 1), a * (0.6 + 0.4 * i) * S(t, b, -0.12 * i)) for i in range(3)}
    for c, a in (('Idle', 9), ('Running_A', 14), ('1H_Melee_Attack_Chop', 10), ('Hit_A', 12), ('Death_A', 6), ('Unarmed_Melee_Attack_Punch_A', 10)):
        if c in bpy.data.actions: key(c, swing(a))
    m.paint(FORM, paint, glow=())


def ribbon(m, P, w, th, pid, bone):
    """A flat strap or a rim laid along points of the skin: P = [(where, the way out)]."""
    P = [(V(c), V(q).normalized()) for c, q in P if c]; vs, fs = [], []
    for i, (c, q) in enumerate(P): d = P[min(i + 1, len(P) - 1)][0] - P[max(i - 1, 0)][0]; e = d.cross(q).normalized() * w; q = q * th; vs += [c - e - q * 0.6, c - e * 0.8 + q, c + e * 0.8 + q, c + e - q * 0.6]
    for i in range(len(P) - 1): fs += [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for j in range(4)]
    m.bits.add(vs, fs + [(3, 2, 1, 0), tuple(len(vs) - 4 + j for j in range(4))], pid, [0.3, 0.9, 0.9, 0.3] * len(P), bone)


def goblinsapper():
    def flesh(m, bl):
        for s, x in SIDES: bl(m.HP + V((0.155 * s, 0.03, -0.01)), 0.165, 1, 1.0, 1.0); bl(m.HP + V((0.085 * s, 0.13, 0.0)), 0.12, 1, 0.95, 1.05)
        K_ = m.CH.lerp(m.HD, 0.35)
        for i in range(8): t = i / 7; bl(m.HP.lerp(K_, t) + V((0, 0.03 * math.sin(math.pi * t), 0)), 0.185 - 0.062 * math.sin(math.pi * min(1, t * 1.2)) - 0.02 * t, 1.12, 0.88, 0.8)
        for s, x in SIDES: bl(m.mid + V((0.088 * s, 0.0, -0.05)) + m.fwd * 0.15, 0.115, 1, 1, 0.95)
    m = Man(KK, OUT, 'Goblinsapper', leg=2.15, sh=0.245, arm=1.5, w=0.8, ak=0.7, lk=0.86, hk=1.15, fk=1.12, bend={'spine': 8, 'chest': 16, 'head': -14}, wide=1.2, waist=0.95, fingers=4, toes=0, female=True, spine=0.98, more=flesh, body_ratio=0.07, leg_ratio=0.1); tg, HP, SP, CH, HD = unpack(m)
    def sculpt(b):
        b(0, 0.03, 0.06, 0.15, 1.02, 1.08, 1.05); b(0, -0.05, 0.02, 0.12, 1.02, 1, 1); b(0, -0.075, -0.075, 0.075, 1.0, 0.95, 0.9); b(0, -0.115, -0.115, 0.04, 1.0, 1, 0.9)       # skull, face, jaw, chin
        b(0, -0.175, -0.012, 0.03, 0.8, 1.2, 0.9); b(0, -0.205, -0.03, 0.024, 0.9, 1.1, 0.8); b(0, -0.16, 0.025, 0.026, 0.7, 1, 1.4); b(0, -0.155, -0.07, 0.03, 1.3, 0.7, 0.5); b(0, -0.15, -0.088, 0.027, 1.1, 0.75, 0.5)
        for s, _ in SIDES: b(0.07 * s, -0.095, -0.02, 0.05, 1, 0.9, 0.8); b(0.13 * s, 0.03, 0.0, 0.05, 1, 0.8, 1.3)
    m.head((0, -0.03, 0.13), sculpt, 1.22, ratio=0.12); hp, k = m.hp, m.hs
    for s, x in SIDES:       # the ears: long, up and out, curling back at the tip, a paler hollow in each
        d = V((0.86 * s, 0.22, 0.55)); a = hp(0.105 * s, 0.03, 0.01); ear = lambda t: 0.55 + 1.1 * math.sin(min(1, t * 1.5 + 0.12) * math.pi / 2) - 1.62 * t ** 1.7
        q = rot((0, 1, 0), 0); tg(a, d, 0.47 * k, 0.088 * k, HEAD, flat=0.24, rings=11, sides=10, g0=0.3, g1=1, profile=ear, bend=V((0.1 * s, 0.5, 0.75)), bendk=0.55)
        tg(a + V((0.03 * s, -0.02 * k, 0.012)), d, 0.36 * k, 0.056 * k, FIN, flat=0.16, rings=9, sides=8, profile=ear, bend=V((0.1 * s, 0.5, 0.75)), bendk=0.5)
        m.ball(hp(0.135 * s, 0.02, -0.055), (0.018 * k, 0.018 * k, 0.026 * k), HEAD, 'head', g=0.4)
        c = hp(0.064 * s, -0.135, 0.035); d = V((0.2 * s, -1, -0.04)).normalized()       # the goggles: a stepped rim with rivets round it, a lens alight behind it
        K.lathe(m.bits, c, d, [(-0.03, 0.046), (0.02, 0.064), (0.045, 0.066), (0.06, 0.06), (0.062, 0.05), (0.035, 0.046), (-0.03, 0.046)], STUD, 'head', sides=16); m.ball(c + d * 0.036, (0.05, 0.05, 0.02), EYE, 'head', V((0, 0, 1)).rotation_difference(d), 1.0, 14, 8)
        for i in range(8): a_ = math.tau * i / 8; e = V((1, 0, 0)); f_ = d.cross(e).normalized(); m.ball(c + d * 0.058 + (e * math.cos(a_) + f_ * math.sin(a_)) * 0.056, 0.0085, METAL, 'head', g=1, seg=6, rings=4)
        P = []       # its strap: from the rim up over the temple, above the ear and round behind the crown
        for i in range(9): t = i / 8; a_ = (0.75 + (math.pi - 0.75) * t) * s; o = hp(0, 0.02, 0.05 + 0.09 * math.sin(min(1, t * 1.25) * math.pi / 2)); q = V((math.sin(a_), -math.cos(a_), 0)); loc = K.hit(m.htree, o + q * 2, -q)[0]; loc and P.append((loc + q * 0.02, q))
        ribbon(m, P if s > 0 else P[::-1], 0.03, 0.014, STUD, 'head')
    ribbon(m, [(hp(x_, -0.172 - 0.012 * (1 - abs(x_) / 0.03), 0.045), (0, -1, 0.2)) for x_ in (-0.03, 0, 0.03)], 0.014, 0.012, STUD, 'head')
    # her hair: cropped close, a fringe combed forward in points, shorter at the nape
    m.ball(hp(0, 0.026, 0.083), (0.17 * k, 0.186 * k, 0.158 * k), HAIR, 'head', g=0.35, seg=22, rings=14)
    for i in range(15): a = -1.35 + 2.7 * i / 14; b = hp(0.158 * math.sin(a), 0.026 - 0.162 * math.cos(a), 0.145 - 0.025 * abs(a)); tg(b, (math.sin(a) * 0.55, -math.cos(a) * 0.5, -0.75), (0.085 + 0.02 * (i % 3)) * k, 0.036 * k, HAIR, flat=0.4, rings=5, bend=V((-math.sin(a) * 0.4, math.cos(a) * 0.4, -1)), bendk=0.6)
    for r_ in range(2):
        for i in range(12): a = math.pi - 1.3 + 2.6 * (i + 0.5 * r_) / 11; b = hp(0.14 * math.sin(a), 0.035 - 0.15 * math.cos(a), 0.06 - 0.055 * r_); tg(b, (math.sin(a) * 0.2, -math.cos(a) * 0.2, -1), 0.075 * k, 0.045 * k, HAIR, flat=0.4, rings=5, bend=V((-math.sin(a), math.cos(a), -0.3)), bendk=0.5)
    # the breastplate's lower edge: a pale rim, arched up over the bare midriff; and its neck
    low = lambda a: SP.z + 0.13 + 0.075 * max(0, math.cos(a)) ** 1.4 - 0.035 * math.exp(-((abs(a) - 1.05) / 0.35) ** 2)
    ang = [math.tau * i / 36 - math.pi for i in range(37)]; ribbon(m, [(c and c + q * 0.012, q) for a in ang for c, q in (m.at(a, low(a)),)], 0.016, 0.018, BONE, 'spine')
    m.belt(0.105, 0.075, METAL, off=0.0, th=0.03)
    c, q = m.at(0, HP.z + 0.105); c = c + q * 0.036       # the buckle: two rings either side of a stud
    for s, _ in SIDES:
        ribbon(m, [(c + V((0.045 * s + 0.032 * math.cos(math.tau * i / 10), 0, 0.03 * math.sin(math.tau * i / 10))), (0, -1, 0)) for i in range(11)], 0.012, 0.014, BONE, 'hips'); tg(c + V((0.075 * s, 0, 0)), (s, -0.1, 0.0), 0.06, 0.022, BONE, 'hips', flat=0.5, rings=4)
    m.ball(c + V((0, -0.006, 0)), (0.022, 0.016, 0.03), BONE, 'hips', g=1)
    for s, x in SIDES:
        for a0, a1, z1 in ((1.15, 1.35, 0.0), (1.75, 1.6, 0.0)):       # straps holding plate to belt at her sides, buckled
            P = [m.at((a0 + (a1 - a0) * t) * s, low(a0 * s) + 0.02 + (HP.z + 0.13 - low(a0 * s)) * t) for t in (0, 0.25, 0.5, 0.75, 1)]; P = [(c_ + q_ * 0.012, q_) for c_, q_ in P if c_]; ribbon(m, P, 0.024, 0.014, LEATHER, 'spine'); c_, q_ = P[2]; m.ball(c_ + q_ * 0.018, (0.02, 0.02, 0.024), BONE, 'spine', g=1, seg=8, rings=5)
        # the upper arm: a plate on its outside, two buckled straps
        for t in (0.6, 0.8): m.cuff(f'upperarm.{x}', t, t + 0.1, 0.012, 0.012, LEATHER, th=0.018); cc, dd, rr = m.on(f'upperarm.{x}', t + 0.05); m.ball(cc + V((0, -rr - 0.012, 0)), (0.028, 0.013, 0.02), BONE, f'upperarm.{x}', g=1, seg=8, rings=5)
        # the gauntlets: a great flared cuff, standing up to a point on the outside, steel over leather
        b = f'lowerarm.{x}'; (a, d, ra), (e, _, re) = m.on(b, 0.14), m.on(b, 0.98); L = (e - a).length; n = 18; ax = (e - a).normalized(); u = (V((0, 0, 1)) - ax * ax.z).normalized(); v = ax.cross(u); vs, gs, fs = [], [], []
        R_ = [(0.0, ra + 0.088, 1), (0.08 * L, ra + 0.088, 1), (0.4 * L, ra * 0.5 + re * 0.5 + 0.052, 0.4), (0.8 * L, re + 0.02, 0.3), (L + 0.02, re + 0.024, 0.35)]
        for j, (t, r, g) in enumerate(R_ + [(t, r - 0.024, 0) for t, r, _ in R_[::-1]]):
            for i in range(n): w_ = math.tau * i / n; up_ = max(0, math.cos(w_)) ** 1.5; k_ = 1 - min(1, t / (0.4 * L)); vs.append(a + ax * (t - 0.15 * up_ * k_) + (u * math.cos(w_) + v * math.sin(w_)) * (r + 0.02 * up_ * k_)); gs.append(g)
        N_ = len(R_) * 2; fs = [(j * n + i, (j * n + (i + 1) % n), ((j + 1) % N_) * n + (i + 1) % n, ((j + 1) % N_) * n + i) for j in range(N_) for i in range(n)]; m.bits.add(vs, fs, CLOTH, gs, b)
        for w_ in (-0.95, -0.35, 0.35, 0.95): m.ball(a + ax * (0.17 * L) + (u * math.cos(w_) + v * math.sin(w_)) * (ra + 0.078), 0.015, BONE, b, g=1, seg=7, rings=5)
        ribbon(m, [(a + ax * (0.36 * L) + (u * math.cos(w_) + v * math.sin(w_)) * (ra * 0.5 + re * 0.5 + 0.062), u * math.cos(w_) + v * math.sin(w_)) for w_ in np.linspace(1.5, math.tau - 1.5, 10)], 0.024, 0.01, BONE, b)       # the pale band on the leather side
        h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); d_ = (e - h).normalized(); hk = 1.15
        for i in range(4): u_ = (i - 1.5) / 1.5; o = e + V((0.055 * s * hk, 0.1 * hk * u_, -0.045 * hk)); tg(o - d_ * 0.02, d_ + V((0, 0.12 * u_, -0.7)), 0.15 - 0.015 * abs(u_), 0.04, DARK, f'hand.{x}', rings=5, bend=V((-0.4 * s, 0, -1)), bendk=0.8); m.ball(o + V((0, 0, 0.018)), (0.038, 0.034, 0.03), METAL, f'hand.{x}', g=1, seg=8, rings=5)
        tg(h.lerp(e, 0.55) + V((0.05 * s, -0.17, -0.06)), d_ * 0.7 + V((0, -0.55, -0.5)), 0.12, 0.042, DARK, f'hand.{x}', rings=5, bend=V((0.2 * s, 0, -1)), bendk=0.5)
        # the thigh: straps, one of them buckled, over the plate; the boots cuffed at the knee and banded
        for t, w_ in ((0.62, 0.05), (0.82, 0.045)): m.cuff(f'upperleg.{x}', t, t + 0.1, 0.012, 0.012, LEATHER, th=0.016); cc, dd, rr = m.on(f'upperleg.{x}', t + 0.05); m.ball(cc + V((0.04 * s, -rr - 0.008, 0)), (0.026, 0.014, 0.026), BONE, f'upperleg.{x}', g=1, seg=8, rings=5)
        lb = f'lowerleg.{x}'; kn_, fo_ = bh(lb), bh(f'foot.{x}'); cc, rr = V((kn_.x, kn_.y, kn_.z - 0.02)), 0
        for z_ in (kn_.z - 0.02, kn_.z - 0.08):
            H_ = [K.hit(m.LT[x], V((kn_.x, kn_.y, z_)) + V((math.cos(a_), math.sin(a_), 0)) * 0.6, V((-math.cos(a_), -math.sin(a_), 0)))[0] for a_ in np.linspace(0, math.tau, 13)[:-1]]; H_ = [h_ for h_ in H_ if h_ and abs(h_.x - kn_.x) < 0.3]
            cc = V((sum(h_.x for h_ in H_) / len(H_), sum(h_.y for h_ in H_) / len(H_), z_)); rr = max(rr, max((V((h_.x, h_.y, z_)) - cc).length for h_ in H_))
        ft = V((fo_.x, fo_.y + 0.01, 0.13)); up_b = (cc - ft); Lb = up_b.length
        for t0_, t1_, r0_, r1_, pid_ in ((0.0, 0.32, 0.105, 0.125, METAL), (0.26, 0.54, 0.118, 0.135, METAL), (0.48, 0.76, 0.128, rr + 0.02, METAL), (0.7, 1.06, rr + 0.015, rr + 0.058, DARK), (1.04, 1.16, rr + 0.03, rr + 0.026, BONE)):
            K.lathe(m.bits, ft + up_b * t0_, up_b, [(0, r0_ - 0.03), (0, r0_ + 0.006), (0.03, r0_ + 0.006), ((t1_ - t0_) * Lb - 0.02, r1_), ((t1_ - t0_) * Lb, r1_ + 0.008), ((t1_ - t0_) * Lb, r1_ - 0.026), (0, r0_ - 0.03)], pid_, lb, sides=18, g=lambda j, k: (0.2, 1, 0.3, 0.6, 1, 0.1, 0.2)[j])
        for a_ in (-0.7, 0.7): m.ball(cc + V((math.sin(a_), -math.cos(a_), 0)) * (rr + 0.05), 0.016, BONE, lb, g=1, seg=7, rings=5)
        f = bh(f'foot.{x}'); m.ball(V((f.x, f.y - 0.25, 0.062)), (0.118, 0.125, 0.076), DARK, f'toes.{x}', g=0.6, seg=14, rings=9)       # the toecap
    skin_ = (rgb(38, 66, 24), rgb(80, 122, 46), rgb(126, 166, 74)); st = (rgb(18, 23, 26), rgb(44, 54, 59), rgb(98, 113, 117)); br = (rgb(34, 18, 9), rgb(84, 47, 20), rgb(132, 82, 40)); A = math.pi
    def paint(p):
        sk = p.hide(*skin_, 5.0) * (0.75 + 0.25 * p.occ); steel = p.hide(*st, 6.0); steel = mix(steel, st[2] * 1.1, ss(0.56, 0.72, p.noise(9.0, 2, 11)) * 0.28); steel = mix(steel, rgb(96, 70, 44), ss(0.6, 0.75, p.noise(5.0, 3, 8)) * 0.35) * p.occ; lea = p.hide(*br, 6.0) * p.occ
        aa = np.abs(np.arctan2(p.x, -p.y)); lo = SP.z + 0.13 + 0.075 * np.clip(np.cos(aa), 0, 1) ** 1.4 - 0.035 * np.exp(-((aa - 1.05) / 0.35) ** 2); neck = CH.z + np.where(p.front > 0, 0.26, 0.33) - 0.1 * np.exp(-(p.ax / 0.09) ** 2) * (p.front > 0)
        on = ss(lo - 0.006, lo + 0.006, p.z) * ss(neck + 0.008, neck - 0.004, p.z) * ss(0.225, 0.212, p.ax); edge = np.exp(-((p.z - neck + 0.012) / 0.012) ** 2) + np.exp(-((p.ax - 0.207) / 0.011) ** 2) * (p.z > SP.z + 0.2)
        seam = np.exp(-(p.ax / 0.006) ** 2) * (p.front < 0) + np.exp(-((p.z - CH.z + 0.03) / 0.008) ** 2) * (p.front < 0.1); pl = mix(steel, rgb(150, 146, 130), np.clip(edge, 0, 1) * 0.55); pl = mix(pl, st[0], np.clip(seam, 0, 1) * 0.75)
        body = mix(sk, pl, on); shade = np.exp(-((p.z - lo + 0.03) / 0.02) ** 2) * (1 - on); body = mix(body, skin_[0], shade * 0.45); nav = np.exp(-(((p.ax) / 0.014) ** 2 + ((p.z - SP.z - 0.09) / 0.018) ** 2)) * (p.front > 0); body = mix(body, skin_[0] * 0.6, nav)
        cut = HP.z + 0.06 - 0.55 * np.clip(p.ax - 0.03, 0, 1) ** 0.9 * 0 + 0.0; leg_line = HP.z - 0.17 + 1.05 * p.ax; br_ = ss(HP.z + 0.1, HP.z + 0.09, p.z) * ss(leg_line - 0.006, leg_line + 0.006, p.z); rim = np.exp(-((p.z - leg_line - 0.014) / 0.012) ** 2) * br_; body = mix(body, mix(steel, rgb(150, 146, 130), rim * 0.45), br_)
        arm = p.ax > 0.3; plate = ss(0.1, 0.35, p.up) * ss(m.uz0, m.uz0 + 0.02, p.ax) * ss(m.uz1, m.uz1 - 0.02, p.ax); body = np.where(arm, mix(body, steel, plate), body)
        hand = ss(m.wr - 0.02, m.wr, p.ax); body = mix(body, mix(lea, mix(steel, st[0], np.exp(-((np.abs(np.mod(p.ax * 11, 1) - 0.5)) / 0.07) ** 2) * 0.6), ss(-0.25, -0.05, p.up)), hand)
        out = ss(-0.25, 0.05, np.abs(p.nrm[..., 0:1]) * np.sign(p.x * p.nrm[..., 0:1]) + 0.2 * p.front); lg = mix(sk, mix(steel, st[0], np.exp(-((p.z - m.kz - 0.27) / 0.008) ** 2) * 0.7), out * ss(m.kz + 0.1, m.kz + 0.12, p.z)); inst = mix(lea, steel, ss(0.15, 0.17, p.z)); lg = mix(lg, inst, ss(m.kz - 0.02, m.kz - 0.04, p.z))
        hd = p.hide(*skin_, 5.0) * (0.72 + 0.28 * p.occ); hd = mix(hd, skin_[2], ss(0.2, 1, p.g) * 0.12); H = m.HC; lip = np.exp(-(((p.ax) / 0.04) ** 2 + ((p.z - H.z + 0.094) / 0.012) ** 2)) * (p.front > 0.1); hd = mix(hd, rgb(120, 52, 40), lip * 0.8); hd = mix(hd, rgb(150, 116, 62), np.exp(-(((p.ax - 0.08) / 0.04) ** 2 + ((p.z - H.z + 0.03) / 0.03) ** 2)) * (p.front > 0) * 0.3); hd = mix(hd, skin_[0] * 0.6, np.exp(-((p.z - H.z + 0.097) / 0.0035) ** 2) * (p.ax < 0.045) * (p.front > 0.1) * 0.9)
        hr = p.fur(rgb(26, 6, 6), rgb(70, 20, 16), rgb(122, 44, 32), 16.0) * (0.6 + 0.4 * p.occ); gm = mix(rgb(70, 74, 80), rgb(178, 184, 188), 0.55 * p.g + 0.45 * ss(-0.4, 0.8, p.up)) * p.occ
        return p.layer(body, ((LEGS, lg), (HEAD, hd), (FIN, mix(rgb(96, 60, 40), rgb(160, 112, 72), p.g) * p.occ), (HAIR, hr), (METAL, mix(steel, st[2], ss(0.7, 1.0, p.g) * 0.4)), (LEATHER, lea), (CLOTH, mix(lea, mix(steel, rgb(160, 156, 140), ss(0.75, 1, p.g) * 0.45), ss(-0.3, -0.1, p.up))), (BONE, mix(rgb(84, 78, 62), rgb(206, 200, 178), 0.5 * p.g + 0.5 * ss(-0.4, 0.8, p.up)) * p.occ), (STUD, gm), (DARK, mix(rgb(20, 24, 28), rgb(78, 88, 92), 0.5 * p.g + 0.5 * ss(-0.2, 0.9, p.up)) * (0.75 + 0.25 * p.noise(6.0)) * p.occ), (EYE, mix(rgb(150, 8, 14), rgb(255, 96, 92), ss(0.3, 1.0, p.up * 0.5 + 0.6)))))
    u0, u1, w1, kn = bh('upperarm.l').x, bt('upperarm.l').x, bt('lowerarm.l').x, bh('lowerleg.l').z; m.uz0, m.uz1, m.wr, m.kz = u0 + 0.55 * (u1 - u0), u1, w1, kn
    m.paint(FORM, paint, glow=(EYE,), strength=0.9)


{'direfurbolg': direfurbolg, 'taunka': taunka, 'goblinsapper': goblinsapper}[FORM]()
