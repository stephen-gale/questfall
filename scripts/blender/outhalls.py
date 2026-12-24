# The peoples of Outland's dungeons on KayKit's Barbarian rig (outkit.py: the body and what dresses it):
#
#   auchenai        the crypts' draenei gone mad with grief: a broad blue man in a brown and gold robe with a blue front, bare
#                   arms, a horned plate for a brow, ringed feelers for a beard, a tail, hooves, a mace alight.
#   auchenaipriest  their soulpriest: a slight blue woman with ram's horns in a sky-blue robe edged white, a crystal staff,
#                   shadow about one hand.
#   wretched        a blood elf starved of magic: chalk pale, gaunt, bent nearly to the floor, black clawed hands and feet,
#                   ragged blue breeches, green crystals through the skin.
#   durnholde       Durnholde's guard: steel breastplate over mail, blue shoulders, scaled breeches, steel boots, red whiskers.
#   shivarra        six arms and six blades: a tall blue demon under a towering crown with green fire in it, a winged collar.
#   doomguard       a blue-black winged demon on hooves in dark plate edged with gold, a green stone on his breast.
#   tempestgolem    the naaru's guardian: plates of carved stone held in the air round a star, winged shoulders, crystal elbows.
#   bogstrok        a crab-man on pointed legs, one claw as big as himself, spiny shoulders, orange feelers.
#
#   python scripts/blender/outhalls.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outkit as O, elemkit as K, northkit as N
from outkit import *
from outbrutes import blocks
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]
one = lambda b: np.ones_like(b.pos); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
def fit(L, w, tip=2.6): return dict(rings=9, flat=0.7, profile=lambda t: 1 - t ** tip)


def visage(m, k=1.2, female=False, at=(0, -0.03, 0.19), brow=0.5, jaw=1.0, eye=(0.024, 0.01, 0.013), nose=1.0):
    """A human face: skull, cheeks, brow, nose, lips and chin."""
    def sculpt(hb):
        hb(0, 0.03, 0.05, 0.14, 0.92, 1.0, 1.05); hb(0, -0.05, -0.02, 0.105, 1.0 * (0.95 if female else 1.06), 0.95, 1.25); hb(0, -0.085, -0.115, 0.055, 1.35 * jaw, 0.95, 0.9); hb(0, -0.13, 0.055, 0.05, 1.7, 0.7, brow); hb(0, -0.155, 0.0, 0.026 * nose, 0.9, 1.1, 1.8); hb(0, -0.17, -0.025, 0.02 * nose, 1.2, 1, 1); hb(0, -0.13, -0.07, 0.026, 1.6, 0.8, 0.6)
        for s in (1, -1): hb(0.062 * s, -0.095, -0.015, 0.038, 1.1, 1, 0.9); hb(0.05 * s, -0.145, 0.026, 0.03, 1.15, 0.8, 0.75, neg=True); (not female) and hb(0.075 * s, -0.05, -0.09, 0.04 * jaw)
    m.head(at, sculpt, k, voxel=0.0095, ratio=0.19, smooth=2); m.eyes(0.05, 0.024, eye, -0.2)
def facepaint(b, m, sk, dark, lips):
    HC, k = m.HC, m.hs; f = ss(0.1, 0.5, b.front); hd = mix(sk, dark, np.exp(-(((b.ax - 0.05 * k) / (0.036 * k)) ** 2 + ((b.z - HC.z - 0.03 * k) / (0.024 * k)) ** 2)) * f * 0.75)
    return mix(hd, lips, np.exp(-((b.x / (0.034 * k)) ** 2 + ((b.z - HC.z + 0.07 * k) / (0.01 * k)) ** 2)) * f * 0.8)
def hooves(m, r=1.0, pid=CLAW):
    for s, x in SIDES:
        f = bh(f'foot.{x}')
        for t in (1, -1): m.ball((f.x + 0.05 * t * r, f.y - 0.17 * r, 0.075 * r), (0.062 * r, 0.14 * r, 0.09 * r), pid, f'toes.{x}', g=0.5, seg=9, rings=6)
def edged(b, base, edge, z0, z1, w=0.018):       # a robe's hem band and the two lines down its front
    return mix(base, edge, np.clip(ss(w, w * 0.5, np.abs(b.z - z0)) + ss(w, w * 0.5, np.abs(b.z - z1)), 0, 1))


def trunk(m, bl): [bl(m.HP.lerp(m.CH, t), r, 1.15, 0.85, 1) for t, r in ((0.1, 0.19), (0.3, 0.165), (0.5, 0.15), (0.7, 0.155), (0.9, 0.165))]      # a woman's waist, whole from hip to breast


@form
def auchenai():
    m = Man(KK, OUT, 'Auchenai', leg=2.3, sh=0.33, arm=1.35, w=1.02, ak=0.95, lk=0.5, hk=1.1, fk=1.0, bend={'spine': 3, 'chest': 8, 'head': -8}, fingers=3, toes=0, waist=0.95, hump=0.3); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.28, at=(0, -0.06, 0.16), brow=0.7, jaw=1.25, eye=(0.026, 0.01, 0.014), nose=1.15); hp = m.hp
    # the brow's plate, rising to two horns; feelers with their rings; long ears
    m.ball(hp(0, -0.06, 0.115), (0.158, 0.13, 0.12), BONE, 'head', rot((1, 0, 0), 0.35), 0.5); [tg(hp(0.03 * k, -0.17 + 0.02 * abs(k), 0.09), (0.15 * k, 0.35, 1), 0.17, 0.028, BONE, bend=V((0, 1, 0.3)), bendk=0.6, rings=5) for k in (-1, 0, 1)]
    for s, x in SIDES:
        tg(hp(0.075 * s, -0.08, 0.13), (0.9 * s, 0.05, 0.6), 0.36, 0.08, BONE, bend=V((-0.3 * s, 0.1, 1)), bendk=1.0, rings=8, flat=0.55, profile=lambda t: 1 - t ** 1.6); tg(hp(0.13 * s, 0.0, 0.02), (1 * s, 0.45, 0.35), 0.24, 0.045, HEAD, flat=0.4, profile=lambda t: 0.8 + 0.8 * t - 1.6 * t ** 2)
        for i, (dx, dy, L) in enumerate(((0.05, -0.13, 0.42), (0.1, -0.09, 0.34))):
            p = hp(dx * s, dy, -0.12); d = V((0.1 * s, -0.32, -1)).normalized(); tg(p, d, L, 0.034, HEAD, bend=V((0.1 * s, 0.4, -1)), bendk=0.5, rings=8, profile=lambda t: 1 - 0.55 * t); ring(m.bits, p + d * L * 0.42, d, 0.03, 0.04, 0.014, METAL, 'head', sides=9)
        for k in range(3): tg(hp((0.06 + 0.035 * k) * s, -0.1 + 0.05 * k, -0.13 + 0.03 * k), (0.25 * s, -0.25, -1), 0.24, 0.05, HAIR, part=m.hair, flat=0.6, rings=5)
        tg(hp(0.03 * s, 0.06, 0.13), (0.3 * s, 1, 0.1), 0.38, 0.08, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.7, **fit(0, 0))
        m.cuff(f'lowerarm.{x}', 0.3, 0.98, 0.022, 0.03, LEATHER, th=0.03); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.018, 0.03, 0.022, METAL, f'lowerarm.{x}') for t in (0.32, 0.95)]
    m.skirt(HP.z + 0.22, 0.1, 0.27, 0.4, CLOTH, wave=0.03, folds=8, legs=0.75, ry=0.92); m.belt(0.2, 0.2, WING, th=0.03); m.belt(0.31, 0.035, METAL, th=0.045); m.belt(0.09, 0.035, METAL, th=0.045)
    a = K.hit(m.btree, V((0, 3, HP.z + 0.05)), V((0, -1, 0)))[0]; a and tg(a + V((0, 0.02, -0.02)), (0, 0.8, -1), 0.85, 0.085, HEAD, 'hips', bend=V((0, 0.8, 0.1)), bendk=0.8, rings=9)
    hooves(m, 1.15); hl = m.staff(-0.2, 0.42, 0.027, LEATHER)
    blocks(m, 'hand.r', [(hl(0, 0.55, 0), (0.13, 0.13, 0.13), (0.8, 0.0, 0.0))], GLOW)
    for k in range(4): a = math.tau * k / 4; q = hl(0.1 * math.cos(a), 0.55, 0.1 * math.sin(a)); tg(q, q - hl(0, 0.55, 0), 0.1, 0.06, METAL, 'hand.r', sides=4, rings=3)
    ring(m.bits, hl(0, 0.42, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.04, 0.05, 0.03, METAL, 'hand.r'); tg(hl(0, 0.64, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.13, 0.05, METAL, 'hand.r', rings=4)
    SK = (rgb(58, 62, 128), rgb(118, 128, 206), rgb(178, 190, 246)); mid = m.mid
    def paint(b):
        sk = b.hide(*SK, 5.0) * b.occ; gold = b.metal(rgb(150, 92, 24), rgb(255, 214, 104)); br = b.hide(rgb(62, 34, 12), rgb(158, 98, 34), rgb(214, 150, 66), 4.0) * b.occ; bl = b.hide(rgb(12, 36, 96), rgb(36, 92, 196), rgb(92, 152, 240), 4.0) * b.occ
        z = b.z - SP.z; edge = 0.075 + 0.28 * np.clip(z, 0, 0.3); fr = ss(0.1, 0.35, b.front); rob = mix(br, bl, ss(0.012, 0.0, b.ax - edge) * fr); rob = mix(rob, gold, ss(0.026, 0.014, np.abs(b.ax - edge - 0.02)) * fr)
        body = np.where(b.ax > 0.36, sk, rob); body = np.where(b.z > HD.z - 0.01 + 0.25 * np.clip(0.2 - b.ax, 0, 0.2) * 0, sk, body); body = mix(body, gold, ss(0.022, 0.012, np.abs(b.ax - 0.355)) * (b.z > SP.z)); body = mix(body, gold, ss(0.02, 0.01, np.abs(b.z - HD.z + 0.02)) * (b.ax < 0.3))
        skirt = mix(br, gold, np.clip(ss(0.02, 0.01, np.abs(b.z - 0.17)) + ss(0.02, 0.01, np.abs(b.z - 0.32)), 0, 1)); skirt = np.where((b.z > 0.17) & (b.z < 0.32), bl, skirt); wd = 0.1 + 0.11 * ss(HP.z - 0.25, 0.35, b.z) + 0.02 * np.sin(b.z * 14); on = (b.front > 0) & (b.z > 0.32); panel = mix(bl, gold, ss(0.016, 0.008, np.abs(b.z - HP.z + 0.08 + 1.2 * b.ax ** 2)) + ss(0.016, 0.008, np.abs(b.z - HP.z + 0.2 + 1.2 * b.ax ** 2)) + ss(0.016, 0.008, np.abs(b.z - HP.z + 0.32 + 1.2 * b.ax ** 2))); skirt = np.where(on & (b.ax < wd), panel, skirt); skirt = mix(skirt, gold, ss(0.024, 0.012, np.abs(b.ax - wd)) * on)
        hd = facepaint(b, m, sk, SK[0] * 0.6, rgb(70, 60, 130))
        return b.layer(body, ((LEGS, np.where(b.z < 0.12, rgb(80, 70, 134), rgb(150, 92, 32)) * one(b)), (HEAD, hd), (BONE, mix(sk, rgb(206, 214, 250), 0.35 + 0.3 * b.g)), (HAIR, b.fur(rgb(110, 116, 140), rgb(196, 202, 220), rgb(248, 250, 255))), (CLOTH, skirt), (WING, mix(br, gold, 0.45)), (METAL, gold), (LEATHER, b.hide(rgb(16, 18, 54), rgb(36, 42, 104), rgb(74, 82, 156)) * b.occ), (CLAW, b.horn(rgb(44, 38, 84), rgb(80, 70, 134), rgb(120, 110, 176))), (GLOW, mix(rgb(255, 176, 80), rgb(255, 246, 206), b.noise(6.0)) * one(b)), (EYE, rgb(170, 235, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.5)


@form
def auchenaipriest():
    m = Man(KK, OUT, 'Auchenaipriest', leg=2.3, sh=0.2, arm=1.2, w=0.76, ak=0.62, lk=0.36, hk=0.75, fk=0.85, waist=0.95, toes=0, female=True, more=trunk, bend={'spine': 2, 'chest': 4, 'head': -4}, body_ratio=0.1); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.12, female=True, brow=0.4, jaw=0.75); hp = m.hp
    m.ball(hp(0, 0.045, 0.075), (0.15, 0.165, 0.155), HAIR, 'head', g=0.3, seg=16, rings=10)
    for s, x in SIDES:
        # ram's horns: up off the temples, round and back to the cheeks
        pts = [hp(*p) for p in ((0.085 * s, -0.05, 0.15), (0.16 * s, -0.03, 0.22), (0.24 * s, 0.05, 0.2), (0.27 * s, 0.09, 0.08), (0.24 * s, 0.03, -0.02), (0.22 * s, -0.05, -0.02))]; n = 14; P = [curve_(pts, i / (n - 1)) for i in range(n)]
        pipe(m, P, lambda t: 0.046 * (1 - 0.8 * t) + 0.006, BONE, 'head')
        tg(hp(0.115 * s, 0.0, 0.02), (1 * s, 0.4, 0.3), 0.2, 0.036, HEAD, flat=0.4); [tg(hp(0.1 * s, 0.02 + 0.03 * i, -0.06), (0.1 * s, -0.1 + 0.1 * i, -1), 0.3, 0.022, HEAD, rings=7, profile=lambda t: 1 - 0.5 * t) for i in range(2)]
        m.cuff(f'upperarm.{x}', 0.25, 1.0, 0.03, 0.045, CLOTH); m.cuff(f'lowerarm.{x}', 0.0, 0.95, 0.035, 0.12, CLOTH, sides=15); c, d, r = m.on(f'lowerarm.{x}', 0.92); ring(m.bits, c, d, r + 0.1, 0.045, 0.025, METAL, f'lowerarm.{x}', sides=15)
        m.shell(s, x, (0.02, 0, 0.03), (0.13, 0.15, 0.08), CLOTH, 0.35, 0.7); ring(m.bits, bh(f'upperarm.{x}') + V((0.07 * s, 0, 0.0)), V((1 * s, 0, 0.4)), 0.12, 0.03, 0.02, METAL, f'upperarm.{x}')
    for k in range(9): a = 0.8 + (math.tau - 1.6) * k / 8; tg(hp(0.12 * math.sin(a), 0.06 - 0.06 * math.cos(a), 0.05), (0.15 * math.sin(a), 0.5, -0.7), 0.34, 0.055, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.2, **fit(0, 0))
    for k in range(9): a = 0.9 + (math.tau - 1.8) * k / 8; tg(HD + V((0.11 * math.sin(a), -0.11 * math.cos(a) + 0.02, -0.02)), (0.5 * math.sin(a), -0.5 * math.cos(a), 1), 0.17, 0.065, CLOTH, 'chest', flat=0.3, rings=5, profile=lambda t: 1 - t ** 3)
    m.skirt(HP.z + 0.14, 0.07, 0.2, 0.44, CLOTH, wave=0.045, folds=9, legs=0.75, ry=0.95); m.belt(0.16, 0.07, METAL)
    a = K.hit(m.btree, V((0, 3, HP.z + 0.05)), V((0, -1, 0)))[0]; a and tg(a + V((0, 0.03, -0.25)), (0, 0.8, -1), 0.5, 0.04, HEAD, 'hips', bend=V((0, 0.8, 0.1)), bendk=0.8, rings=7); hooves(m, 0.85)
    hl = m.staff(-0.8, 0.85, 0.022, LEATHER); d = hl(0, 1, 0) - hl(0, 0, 0); ring(m.bits, hl(0, 0.84, 0), d, 0.02, 0.08, 0.04, METAL, 'hand.r'); tg(hl(0, 0.86, 0), d, 0.52, 0.09, GLOW, 'hand.r', sides=5, rings=5, profile=lambda t: (0.45 + 1.6 * t) if t < 0.35 else (1.0 - (t - 0.35) / 0.66)); [tg(hl(0.03 * math.cos(q), 0.88, 0.03 * math.sin(q)), d + (hl(math.cos(q), 0, math.sin(q)) - hl(0, 0, 0)) * 0.7, 0.18, 0.03, METAL, 'hand.r', bend=d, bendk=1.2) for q in (0, 1.57, 3.14, 4.71)]
    h = bt('hand.l') + V((0.08, 0, 0.02)); m.ball(h, 0.075, SHADE, 'hand.l', g=0.0); [tg(h, (0.5 + math.cos(q), 0.3 * math.sin(3 * q), math.sin(q)), 0.22, 0.045, SHADE, 'hand.l', rings=5, bend=V((math.sin(q), 0, -math.cos(q))), bendk=1.6) for q in np.linspace(0, math.tau, 8)[:-1]]
    SK = (rgb(40, 64, 128), rgb(96, 132, 206), rgb(168, 200, 246))
    def paint(b):
        sk = b.hide(*SK, 5.0) * b.occ; wh = b.metal(rgb(120, 150, 190), rgb(240, 250, 255)); sky = b.hide(rgb(16, 66, 120), rgb(52, 146, 212), rgb(134, 212, 250), 4.0) * b.occ; dp = b.hide(rgb(10, 32, 92), rgb(26, 78, 174), rgb(74, 134, 226), 4.0) * b.occ
        z = b.z - SP.z; edge = 0.05 + 0.2 * np.clip(z, 0, 1); fr = ss(0.1, 0.35, b.front); body = mix(sky, dp, ss(0.012, 0, b.ax - edge) * fr * (z > 0)); body = mix(body, wh, ss(0.02, 0.01, np.abs(b.ax - edge - 0.01)) * fr); body = np.where((b.z > CH.z + 0.1) & (b.ax < 0.085 + 0.3 * np.clip(b.z - CH.z - 0.1, 0, 1)) & (b.front > 0), sk, body); body = np.where(b.z > HD.z + 0.02, sk, body); body = np.where(b.ax > abs(bh('hand.l').x) - 0.03, sk, body)
        a = np.arctan2(b.ax, -b.y); cl = mix(sky, wh, np.clip(ss(0.02, 0.01, np.abs(b.z - 0.13)) + ss(0.02, 0.01, np.abs(b.z - 0.24)) + ss(0.05, 0.03, np.abs(a - 0.75 - 0.35 * np.sin(b.z * 4))), 0, 1) * (b.z < HP.z + 0.2)); t = np.clip((HP.z - b.z) / HP.z, 0, 1); wd = 0.06 + 0.12 * t; on = (b.front > 0) & (b.z > 0.26) & (b.z < HP.z + 0.13); cl = np.where(on & (b.ax < wd), mix(dp, wh, ss(0.014, 0.007, np.abs(np.mod(b.z - HP.z - 5 * b.ax ** 2, 0.34) - 0.1))), cl); cl = mix(cl, wh, ss(0.02, 0.01, np.abs(b.ax - wd)) * on)
        return b.layer(body, ((LEGS, np.where(b.z < 0.12, rgb(38, 36, 70), rgb(40, 120, 190)) * one(b)), (HEAD, facepaint(b, m, sk, SK[0] * 0.6, rgb(90, 60, 140))), (HAIR, b.fur(rgb(16, 12, 34), rgb(48, 40, 84), rgb(104, 92, 150))), (BONE, b.horn(rgb(74, 86, 140), rgb(132, 150, 200), rgb(206, 218, 244), 60)), (CLOTH, cl), (METAL, wh), (LEATHER, b.hide(rgb(110, 116, 140), rgb(190, 196, 214), rgb(240, 244, 255)) * b.occ), (CLAW, b.horn(rgb(14, 14, 34), rgb(38, 36, 70), rgb(80, 78, 120))), (GLOW, mix(rgb(255, 60, 200), rgb(255, 190, 250), b.g) * one(b)), (SHADE, mix(rgb(10, 8, 24), rgb(44, 110, 190), ss(0.3, 1, b.g)) * one(b)), (EYE, rgb(170, 240, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.5)
SHADE = MOUTH


def curve_(ps, t):
    ps = [V(p) for p in ps]; q = [ps[0] * 2 - ps[1]] + ps + [ps[-1] * 2 - ps[-2]]; t = t * (len(ps) - 1); i = min(int(t), len(ps) - 2); t -= i; a, b, c, d = q[i:i + 4]; return (b * 2 + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * t * t + (b * 3 - a - c * 3 + d) * t ** 3) * 0.5
def pipe(m, P, r, pid, bone, sides=8, flat=1.0, g=None):
    """A tube through the points P, r(t) thick."""
    vs, gs, fs = [], [], []; n = len(P); nn = None
    for i, p in enumerate(P):
        d = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized(); u = d.cross(V((0, 1, 0.01)) if nn is None else nn.cross(d)).normalized() if nn is None else (nn - d * nn.dot(d)).normalized(); nn = u; w = d.cross(u)
        for k in range(sides): a = math.tau * k / sides; vs.append(p + (u * math.cos(a) + w * math.sin(a) * flat) * r(i / (n - 1))); gs.append(i / (n - 1) if g is None else g)
    for i in range(n - 1):
        for k in range(sides): fs.append((i * sides + k, i * sides + (k + 1) % sides, (i + 1) * sides + (k + 1) % sides, (i + 1) * sides + k))
    fs += [tuple(range(sides))[::-1], tuple(range((n - 1) * sides, n * sides))]; m.bits.add(vs, fs, pid, gs, bone if isinstance(bone, str) else [bone[min(len(bone) - 1, i * len(bone) // n)] for i in range(n) for _ in range(sides)])


@form
def wretched():
    m = Man(KK, OUT, 'Wretched', leg=1.95, sh=0.27, arm=1.55, w=0.84, ak=0.6, lk=0.68, hk=1.0, fk=0.95, waist=0.8, wide=1.6, bend={'spine': 34, 'chest': 34, 'head': -56}, hump=0.75, toes=3, fingers=4, digi=0.6, body_ratio=0.1, more=lambda m, bl: [(bl(V(bh(f'upperleg.{x}')) + V((-0.03 * s, 0.02, 0.02)), 0.13, 1.1, 1, 0.9), bl(m.HP.lerp(V(bh(f'upperleg.{x}')), 0.5) - V((0, 0, 0.03)), 0.14)) for s, x in SIDES] + [bl(m.HP.lerp(m.CH, t), 0.15, 1.15, 0.95, 1.1) for t in (0.2, 0.4, 0.6)]); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.2, at=(0, -0.13, 0.08), brow=0.55, jaw=0.6, eye=(0.03, 0.012, 0.02)); hp = m.hp
    for s, x in SIDES:
        tg(hp(0.115 * s, 0.02, 0.03), (0.75 * s, 0.55, 0.9), 0.62, 0.036, HEAD, flat=0.45, rings=9, bend=V((-0.1 * s, 0, 1)), bendk=0.7, profile=lambda t: 1 - 0.95 * t ** 0.8)
        for i, (bone, t, up, L) in enumerate(((f'upperarm.{x}', 0.15, 1, 0.2), (f'upperarm.{x}', 0.4, 1, 0.15), (f'lowerarm.{x}', 0.2, 1, 0.16))): c, d, r = m.on(bone, t); tg(c + V((0, 0.03, r * 0.8)), (0.2 * s * (-1) ** i, 0.3, 1), L, 0.045, GLOW, bone, sides=5, rings=4)
        c, d, r = m.on(f'lowerleg.{x}', 0.22); ring(m.bits, c, d, r - 0.004, 0.035, 0.02, METAL, f'lowerleg.{x}'); m.cuff(f'lowerarm.{x}', 0.55, 0.98, 0.012, 0.03, LEATHER)
        m.shell(s, x, (0.03, 0.02, -0.01), (0.14, 0.17, 0.06), CLOTH, 0.4, 0.4)
    m.claws(0.27, 0.036, n=4, spread=0.11, droop=1.1); m.toeclaws(0.19, 0.042)
    m.belt(0.1, 0.09, LEATHER, th=0.03)
    for k in range(5): p = K.hit(m.btree, HD.lerp(SP, 0.1 + k / 4.6) + V((0, 1.6, 2)), V((0, -1.6, -2)))[0]; p and tg(p - V((0, 0, 0.02)), (0, 0.5, 1), 0.09, 0.05, 1, 'chest' if k < 3 else 'spine', rings=4)
    for k in range(3): u = k - 1; tg(hp(0.03 * u, 0.1, 0.14), (0.5 * u, 0.9, 0.5), 0.3, 0.05, HAIR, part=m.hair, bend=V((0, 0.2, -1)), bendk=1.4, **fit(0, 0))
    f = m.front(0, HP.z + 0.06) or HP; N.panel(m.bits, [f + V((0, -0.03, 0)), f + V((0, -0.07, -0.2)), f + V((0, -0.05, -0.42))], 0.09, 0.01, FIN, 'hips', taper=0.5)
    SK = (rgb(98, 86, 104), rgb(204, 196, 206), rgb(248, 244, 246)); xh = abs(bh('hand.l').x); xl = abs(bh('lowerarm.l').x); XF = lambda b, z: ss(z + 0.1, z - 0.06, b.z)
    def paint(b):
        sk = b.hide(*SK, 5.0) * b.occ; sk = mix(sk, rgb(150, 124, 126), ss(0.56, 0.7, b.noise(4.0, 2, 6)) * 0.5); ribs = ss(0.35, 0.9, np.sin((b.z + 0.5 * b.y) * 68)) * ss(0.05, 0.1, b.ax) * (b.pid == 1)[..., None] * (b.ax < 0.24) * 0.3; sk1 = mix(sk, SK[0], ribs)
        blk = b.hide(rgb(16, 12, 16), rgb(48, 40, 48), rgb(98, 86, 96), 8.0) * b.occ; body = mix(sk1, blk, ss(xl + 0.12, xh - 0.02, b.ax)); blue = b.hide(rgb(8, 24, 60), rgb(28, 74, 150), rgb(80, 134, 206), 6.0) * b.occ; lz = bh('foot.l').z; body = np.where(b.z < HP.z + 0.13, blue, body); HC = m.HC; k = m.hs
        hd = facepaint(b, m, sk, rgb(40, 30, 40), rgb(24, 10, 14)); hd = mix(hd, rgb(20, 8, 12), np.exp(-((b.x / (0.03 * k)) ** 2 + ((b.z - HC.z + 0.078 * k) / (0.022 * k)) ** 2)) * ss(0.1, 0.5, b.front) * 0.95); hd = mix(hd, SK[0], np.exp(-(((b.ax - 0.075 * k) / (0.022 * k)) ** 2 + ((b.z - HC.z + 0.04 * k) / (0.035 * k)) ** 2)) * 0.6)
        return b.layer(body, ((LEGS, np.where(b.z < bh('lowerleg.l').z - 0.1, blk, mix(blue, rgb(110, 160, 224), ss(0.5, 1, b.noise(5.0)) * 0.3))), (METAL, b.metal(rgb(110, 70, 40), rgb(220, 170, 110))), (HEAD, hd), (CLOTH, mix(blue, rgb(196, 160, 84), ss(0.04, 0.02, np.abs(b.g - 0.85)) * 0.4)), (LEATHER, blk), (CLAW, b.horn(rgb(26, 20, 26), rgb(44, 36, 42), rgb(110, 98, 104))), (HAIR, b.fur(rgb(36, 14, 46), rgb(96, 44, 112), rgb(160, 96, 176))), (FIN, b.hide(rgb(120, 116, 124), rgb(190, 186, 194), rgb(236, 234, 240)) * b.occ), (GLOW, mix(rgb(110, 220, 30), rgb(224, 255, 130), b.g) * one(b)), (EYE, rgb(170, 255, 60) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.55)


@form
def durnholde():
    m = Man(KK, OUT, 'Durnholde', leg=2.4, sh=0.31, arm=1.32, w=0.96, ak=0.9, lk=0.84, hk=0.95, fk=1.0, toes=0, waist=0.95, fingers=0); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.12, at=(0, -0.03, 0.21), brow=0.6, jaw=1.2, eye=(0.017, 0.008, 0.011)); hp = m.hp; m.ball(hp(0, 0.03, 0.085), (0.145, 0.158, 0.15), HAIR, 'head', g=0.3, seg=16, rings=10)
    for k in range(13): a = 0.95 + (math.tau - 1.9) * k / 12; tg(hp(0.105 * math.sin(a), 0.03 - 0.1 * math.cos(a), 0.13), (0.3 * math.sin(a), 0.1 - 0.2 * math.cos(a), -0.7), 0.29, 0.06, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.2, **fit(0, 0))
    for k in range(6): u = (k - 2.5) / 2.5; tg(hp(0.05 * u, -0.1, 0.16), (0.9 * u, -0.25, 0.1), 0.18, 0.05, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.4, rings=6)
    for s, x in SIDES:
        tg(hp(0.014 * s, -0.175, -0.05), (0.7 * s, -0.1, -0.35), 0.13, 0.03, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=1.6, rings=6); tg(hp(0.04 * s, -0.15, 0.065), (1 * s, 0.1, 0.05), 0.07, 0.014, HAIR, sides=5, rings=4); m.ball(hp(0.135 * s, 0.0, 0.0), (0.02, 0.035, 0.05), HEAD, 'head')
        for i, (ox, oz, q) in enumerate(((0.03, 0.05, 1.0), (0.12, 0.0, 0.92), (0.2, -0.06, 0.82))): m.shell(s, x, (ox, 0, oz), (0.16 * q, 0.2 * q, 0.09 * q), WING, 0.3 + 0.35 * i, 0.7 - 0.12 * i)
        m.cuff(f'upperarm.{x}', 0.45, 1.0, 0.025, 0.04, CLOTH); m.cuff(f'lowerarm.{x}', 0.1, 0.85, 0.07, 0.02, METAL); m.cuff(f'lowerarm.{x}', 0.5, 1.0, 0.045, 0.03, LEATHER)
        m.cuff(f'lowerleg.{x}', 0.12, 1.0, 0.045, 0.02, METAL); m.cuff(f'lowerleg.{x}', 0.06, 0.16, 0.035, 0.055, LEATHER); m.cuff(f'upperleg.{x}', 0.86, 1.0, 0.014, 0.014, LEATHER); c, d, r = m.on(f'lowerleg.{x}', 0.15); c; f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.1, 0.07), (0.095, 0.21, 0.08), LEATHER, f'toes.{x}', g=0.6)
        for k in range(3): a = s * (0.7 + 0.7 * k); loc, q = m.at(a, HP.z + 0.05, m.wtree); loc and tg(loc - q * 0.01, (q.x * 0.35, q.y * 0.35, -1), 0.26, 0.13, WING, f'upperleg.{x}', flat=0.22, rings=5, profile=lambda t: 1 - t ** 4)
    # the breastplate, rounded over the chest, and its mail
    f = m.front(0, CH.z + 0.02); m.ball(V((0, f.y + 0.13, CH.z + 0.1)), (0.27, 0.2, 0.25), METAL, 'chest', g=0.75, seg=18, rings=12); K.lathe(m.bits, HD + V((0, 0.0, -0.04)), V((0, -0.12, 1)), [(0, 0.2), (0.09, 0.15), (0.1, 0.13)], CLOTH, 'chest', sides=16); m.belt(0.1, 0.09, LEATHER, th=0.035); f = m.front(0, HP.z + 0.1); m.ball(f + V((0, -0.045, 0)), (0.075, 0.025, 0.055), METAL, 'hips', g=0.95)
    hl = m.staff(-0.14, 0.12, 0.024, LEATHER); m.blade(hl, [(-0.17, 0.17, 0.11), (-0.15, 0.15, 0.17)], FIN, th=0.035); m.blade(hl, [(-0.07, 0.07, 0.17), (-0.078, 0.078, 0.4), (-0.072, 0.072, 0.75), (0.0, 0.004, 0.95)], METAL, th=0.02); m.ball(hl(0, -0.17, 0), 0.04, FIN, 'hand.r')
    SK = (rgb(136, 84, 62), rgb(222, 164, 130), rgb(250, 208, 176)); gl = abs(bh('lowerarm.l').x)
    def paint(b):
        sk = b.hide(*SK, 6.0) * b.occ; st = b.metal(rgb(84, 90, 110), rgb(232, 236, 246)); nv = b.hide(rgb(14, 20, 38), rgb(40, 52, 84), rgb(84, 98, 136), 6.0) * b.occ; mail = mix(nv, rgb(170, 178, 200), ss(0.2, 0.8, np.sin(b.z * 150) * np.sin(b.x * 120 + b.y * 90)) * 0.7 * b.occ)
        cl = b.hide(rgb(60, 92, 122), rgb(128, 168, 200), rgb(186, 214, 236)) * b.occ; body = np.where(b.z < SP.z + 0.16, mail, nv); body = np.where(b.ax > 0.3, cl, body); body = np.where(b.ax > gl - 0.08, sk, body); body = np.where(b.ax > gl + 0.12, nv, body); body = np.where(b.z > HD.z + 0.06, sk, body); st = mix(st, nv, ss(0.02, 0.01, np.abs(b.z - CH.z - 0.14 + 0.9 * np.abs(b.ax - 0.11))) * (b.pid == METAL)[..., None] * (b.ax < 0.24) * (b.z > CH.z - 0.2) * 0.7)
        sc = np.abs(np.mod(b.z * 9 + np.arctan2(b.x - np.sign(b.x) * 0.15, -b.y) * 1.3, 1) - 0.5) + 0; sd = np.abs(np.mod(b.z * 9 - np.arctan2(b.x - np.sign(b.x) * 0.15, -b.y) * 1.3, 1) - 0.5); leg = mix(b.metal(rgb(84, 90, 116), rgb(190, 196, 216)), nv, np.clip(ss(0.09, 0.04, sc) + ss(0.09, 0.04, sd), 0, 1) * 0.85)
        bl = b.metal(rgb(40, 48, 92), rgb(140, 152, 206)); bl = mix(bl, rgb(214, 220, 240), ss(0.05, 0.02, np.abs(b.g - 0.18)))
        return b.layer(body, ((LEGS, np.where(b.z < 0.3, nv, leg)), (HEAD, facepaint(b, m, sk, SK[0] * 0.55, rgb(160, 80, 70))), (HAIR, b.fur(rgb(66, 16, 8), rgb(158, 54, 24), rgb(224, 112, 60))), (CLOTH, cl), (WING, bl), (METAL, st), (LEATHER, nv), (FIN, b.metal(rgb(140, 84, 24), rgb(248, 200, 96))), (EYE, rgb(60, 90, 130) * one(b))))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def shivarra():
    # two more pairs of arms, each on a bone of its own from the chest, held out and down with the blades
    A = {}
    def bones(eb):
        c = eb['chest'].head
        for s, x in SIDES:
            for n, (dy, dz, d) in (('b', (0.03, 0.12, (0.86, -0.02, -0.5))), ('c', (0.12, -0.02, (0.4, 0.12, -0.92)))):
                p = V((0.2 * s, c.y + dy, c.z + dz)); q = p + V((d[0] * s, d[1], d[2])) * 0.42; e = eb.new(f'arm{n}.{x}'); e.head, e.tail, e.parent = p, q, eb['chest']; r = q + V((d[0] * s * 0.75, d[1] - 0.55, d[2] * 0.75)).normalized() * 0.42; g = eb.new(f'fore{n}.{x}'); g.head, g.tail, g.parent = q, r, e; A[n + x] = (V(p), V(q), V(r))
    m = Man(KK, OUT, 'Shivarra', leg=3.1, sh=0.22, arm=1.25, w=0.82, ak=0.64, lk=0.7, hk=0.75, fk=0.9, waist=0.9, toes=0, female=True, more=trunk, bones=bones, body_ratio=0.1); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.15, female=True, brow=0.4, jaw=0.75, eye=(0.026, 0.01, 0.015)); hp = m.hp; mb, mo = K.family('arms', 0.012); own = []
    for s, x in SIDES:
        for n in 'bc':
            p, q, r = A[n + x]; nm = f'{n}{x}'; am, ao_ = K.family('arm' + nm, 0.012); K.blob(am, p, 0.085); K.tube(am, p, q, 0.075, 0.056, 7); K.tube(am, q, r, 0.06, 0.046, 7); d = (r - q).normalized(); K.blob(am, r + d * 0.05, 0.06, 0.9, 0.9, 1.2)
            o = K.to_mesh(ao_, 'arm' + nm, voxel=0.013, ratio=0.12, smooth_it=3); K.soft_weights(o, ['chest', f'arm{n}.{x}', f'fore{n}.{x}'], t0={f'arm{n}.{x}': 0.1}); own.append(o)
            for t0, t1, w in ((0.15, 0.4, 0.07), (0.62, 0.92, 0.064)): a, b_ = q.lerp(r, t0), q.lerp(r, t1); K.lathe(m.bits, a, b_ - a, [(0, w - 0.02), (0, w), ((b_ - a).length, w), ((b_ - a).length, w - 0.02)], LEATHER, f'fore{n}.{x}', sides=11); ring(m.bits, b_, b_ - a, w - 0.01, 0.02, 0.018, METAL, f'fore{n}.{x}', sides=11)
            c = p.lerp(q, 0.55); ring(m.bits, c, q - p, 0.062, 0.07, 0.014, LEATHER, f'arm{n}.{x}', sides=11)
            blade_(m, r + d * 0.06, V((0.95 * s, -0.35, 0.12 if n == 'b' else -0.35)), f'fore{n}.{x}')
        hl = N.slot(x); blade_(m, hl(0, 0, 0), hl(0, 1, 0) - hl(0, 0, 0), f'hand.{x}'); m.cuff(f'lowerarm.{x}', 0.1, 0.35, 0.012, 0.012, LEATHER); m.cuff(f'lowerarm.{x}', 0.6, 0.95, 0.012, 0.012, LEATHER); m.cuff(f'upperarm.{x}', 0.5, 0.7, 0.012, 0.012, LEATHER)
        # the collar's wings, the tall boots and their knees
        tg(HD + V((0.05 * s, 0.03, -0.03)), (1 * s, -0.12, 0.08), 0.72, 0.23, CLOTH, 'chest', flat=0.3, rings=7, bend=V((0.3 * s, 0, 1)), bendk=0.7, profile=lambda t: 0.8 + 0.55 * t - 1.1 * t ** 4); tg(HD + V((0.05 * s, 0.04, 0.0)), (1 * s, -0.1, 0.18), 0.76, 0.06, METAL, 'chest', flat=0.5, rings=7, bend=V((0.3 * s, 0, 1)), bendk=0.7)
        m.cuff(f'lowerleg.{x}', -0.1, 1.0, 0.045, 0.03, CLOTH); c, d, r = m.on(f'lowerleg.{x}', -0.02); tg(c + V((0, -r + 0.0, -0.1)), (0, -0.2, 1), 0.36, 0.1, CLOTH, f'lowerleg.{x}', flat=0.35, rings=5); m.cuff(f'lowerleg.{x}', 0.72, 0.8, 0.055, 0.05, METAL); f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.12, 0.06), (0.085, 0.2, 0.07), CLOTH, f'toes.{x}', g=0.4)
    for z, r0, r1, h, pid in ((0.1, 0.165, 0.2, 0.09, METAL), (0.17, 0.2, 0.235, 0.12, CROWN), (0.28, 0.24, 0.17, 0.1, CROWN), (0.37, 0.15, 0.12, 0.05, METAL)): K.lathe(m.bits, hp(0, 0.02, z), V((0, 0.12, 1)), [(0, 0.02), (0, r0), (h, r1), (h, 0.02)], pid, 'head', sides=18, g=lambda t: t) if 0 else K.lathe(m.bits, hp(0, 0.02, z), V((0, 0.12, 1)), [(0, 0.02), (0, r0), (h, r1), (h, 0.02)], pid, 'head', sides=18)
    for k in range(9): a = -1.9 + 3.8 * k / 8; q = V((math.sin(a), -math.cos(a), 0)); tg(hp(0.17 * q.x, 0.02 + 0.17 * q.y, 0.15), (0.75 * q.x, 0.75 * q.y, 1), 0.24, 0.06, METAL, flat=0.4, bend=V((-q.x, -q.y, 1)), bendk=0.9, rings=6)
    for s in (1, -1):       # the crown's two great scrolls and the claw between, fire inside
        P = [hp(*p) for p in ((0.1 * s, 0.03, 0.3), (0.24 * s, 0.04, 0.32), (0.34 * s, 0.05, 0.42), (0.33 * s, 0.05, 0.56), (0.24 * s, 0.05, 0.62))]; pipe(m, [curve_(P, i / 11) for i in range(12)], lambda t: 0.1 * (0.6 + 1.9 * t - 2.3 * t ** 2.6), CLOTH, 'head', flat=0.45); pipe(m, [curve_(P, i / 11) + V((0, -0.035, 0)) for i in range(12)], lambda t: 0.02, METAL, 'head', sides=5)
        tg(hp(0.05 * s, 0.0, 0.4), (0.5 * s, -0.1, 1), 0.24, 0.035, METAL, bend=V((-0.9 * s, 0, 1)), bendk=1.4, rings=7); tg(hp(0.0, -0.01, 0.62), (0.9 * s, 0, 0.7), 0.17, 0.035, METAL, bend=V((0, 0, 1)), bendk=1.0)
    tg(hp(0, -0.01, 0.4), (0, 0, 1), 0.36, 0.035, METAL); m.ball(hp(0, 0.05, 0.5), (0.13, 0.09, 0.16), GLOW, 'head', g=0.6)
    for k in range(7): a = math.tau * k / 7; tg(hp(0.09 * math.sin(a), 0.05 + 0.05 * math.cos(a), 0.48), (0.4 * math.sin(a), 0.1, 1), 0.38 + 0.1 * (k % 3), 0.075, GLOW, rings=6, bend=V((-0.5 * math.sin(a), 0, 1)), bendk=0.7)
    m.belt(0.02, 0.06, METAL, th=0.03); f = m.front(0, HP.z + 0.02) or HP; N.panel(m.bits, [f + V((0, -0.045, 0)), f + V((0, -0.1, -0.3)), f + V((0, -0.08, -0.6)), f + V((0, -0.05, -0.85))], 0.085, 0.014, CLOTH, 'hips', taper=-0.35); N.panel(m.bits, [f + V((0, 0.33, 0.02)), f + V((0, 0.4, -0.35)), f + V((0, 0.36, -0.9))], 0.1, 0.014, CLOTH, 'hips', taper=-0.2); tg(f + V((0, -0.055, -0.8)), (0, 0, -1), 0.17, 0.115, METAL, 'hips', flat=0.15, rings=4)
    for z, tw in ((SP.z + 0.06, 0.0), (SP.z + 0.16, 0)): fr = m.front(0, z); fr and [tg(fr + V((0.0, -0.012, 0)), (0.9 * s, 0.2, 0.55), 0.17, 0.03, METAL, 'spine', flat=0.35, bend=V((0, 0.5, 0.6)), bendk=0.8) for s in (1, -1)]
    for i, (n, k) in enumerate((('b', 1), ('c', 1))):
        for c, amp in (('Idle', 5), ('Running_A', 14), ('Hit_A', 14)): O.key(c, lambda t, n=n, i=i, amp=amp: {f'arm{n}.{x}': ((0, 1, 0), s * amp * O.S(t, 1, 0.25 * i)) for s, x in SIDES})
        for c in ('1H_Melee_Attack_Chop',): O.key(c, lambda t, n=n, i=i: {f'arm{n}.{x}': ((0, 1, 0), -s * (62 - 18 * i) * float(ss(0.05, 0.35, t) - 1.5 * ss(0.4, 0.6, t) + 0.5 * ss(0.7, 1.0, t))) for s, x in SIDES}, 2)
    BL = (rgb(14, 26, 88), rgb(40, 74, 190), rgb(106, 146, 244)); lx = abs(bh('hand.l').x)
    def paint(b):
        sk = b.hide(*BL, 5.0) * b.occ; gold = b.metal(rgb(84, 80, 22), rgb(196, 190, 76)); mar = b.hide(rgb(30, 10, 14), rgb(86, 34, 30), rgb(146, 74, 54), 7.0) * b.occ; mar = mix(mar, gold, ss(0.05, 0.02, np.abs(b.noise(4.5, 2, 4) - 0.5)) * 0.55)
        z = b.z; ch = (z > HP.z - 0.06) & (z < CH.z + 0.12) & ((b.ax < 0.02 + 0.75 * np.clip(np.abs(z - SP.z - 0.02), 0, 0.22)) | (np.abs(b.ax - 0.11 - 0.3 * np.abs(z - SP.z - 0.02)) < 0.022)); body = np.where(ch & (b.front > -0.2), mar, sk); body = np.where((z > CH.z - 0.03) & (z < CH.z + 0.13) & (b.ax < 0.24), mar, body)
        cr = b.hide(rgb(12, 14, 44), rgb(34, 40, 104), rgb(78, 86, 168), 6.0) * b.occ; cr = mix(cr, gold, ss(0.4, 0.8, np.sin(np.arctan2(b.x, -b.y) * 9) * np.sin(b.z * 45)) * 0.9)
        return b.layer(body, ((LEGS, sk), (HEAD, facepaint(b, m, sk, BL[0] * 0.6, rgb(24, 20, 90))), (CLOTH, mix(mar, gold, ss(0.05, 0.03, b.g) * 0.8)), (LEATHER, mar), (METAL, gold), (CROWN, cr), (BONE, b.metal(rgb(100, 140, 140), rgb(216, 244, 236))), (FIN, b.metal(rgb(14, 70, 24), rgb(60, 196, 60))), (GLOW, mix(rgb(120, 230, 60), rgb(236, 255, 170), b.g) * one(b)), (EYE, rgb(190, 240, 255) * one(b))))
    N.finish(FORM, [m.body, m.headm] + m.legs + own + [m.bits.build()], paint, glow=[EYE, GLOW], strength=0.55)
CROWN = WING
def blade_(m, h, d, bone, L=0.62):       # a shivarra's short blade: green iron between gilt edges, a barbed tip
    d = V(d).normalized(); u = d.cross(V((0, 0, 1)) if abs(d.y) > 0.8 else V((0, 1, 0))).normalized(); w = d.cross(u)
    def slab(prof, pid, th):
        vs, fs = [], []; n = len(prof)
        for a, y in prof: vs += [h + d * y + u * a, h + d * y + w * th, h + d * y - u * a, h + d * y - w * th]
        for i in range(n - 1):
            for k in range(4): fs.append((i * 4 + k, i * 4 + (k + 1) % 4, i * 4 + 4 + (k + 1) % 4, i * 4 + 4 + k))
        m.bits.add(vs, fs + [(0, 1, 2, 3), tuple(n * 4 - 1 - k for k in range(4))], pid, [0.3 + 0.6 * i / (4 * n) for i in range(4 * n)], bone)
    slab([(0.022, -0.1), (0.022, 0.08)], LEATHER, 0.022); slab([(0.02, 0.06), (0.1, 0.09), (0.04, 0.13)], METAL, 0.03); slab([(0.05, 0.12), (0.055, L)], METAL, 0.02); slab([(0.03, 0.14), (0.034, L - 0.02)], FIN, 0.032); slab([(0.05, L - 0.02), (0.12, L + 0.05), (0.05, L + 0.1), (0.0, L + 0.24)], BONE, 0.022)


def wings(m, s, x, tips, root, pid=WING, arm=HEAD, r=0.08, claw=BONE, bone='wing', th=0.012):
    """A wing of skin on one bone: an arm to the wrist, a finger to each tip, the web between, drawn in at its edge."""
    a, t = bh(f'{bone}.{x}'), bt(f'{bone}.{x}'); m.tg(a, t - a, (t - a).length, r, arm, f'{bone}.{x}', sides=7, profile=lambda q: 1 - 0.4 * q); m.tg(t, (0.2 * s, -0.15, 1), 0.24, r * 0.65, claw, f'{bone}.{x}', rings=5, bend=V((s, 0, 0)), bendk=0.8)
    tips = [t + V((q[0] * s, q[1], q[2])) for q in tips]
    for q in tips: m.tg(t, q - t, (q - t).length, r * 0.55, arm, f'{bone}.{x}', rings=7, bend=V((0, 0, 1)), bendk=0.12)
    root = a + V((root[0] * s, root[1], root[2])); pts, g = [t], [0.1]
    for i, q in enumerate(tips + [root]):
        if i: p = tips[i - 1]; mid = p.lerp(q, 0.5); pts.append(mid.lerp(t, 0.24)); g.append(0.8)
        pts.append(q); g.append(1.0 if i < len(tips) else 0.4)
    k = len(pts); d = V((0, th, 0)); m.bits.add([p + d for p in pts] + [p - d for p in pts], [(0, i, i + 1) for i in range(1, k - 1)] + [(k, k + i + 1, k + i) for i in range(1, k - 1)] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], pid, g * 2, f'{bone}.{x}')
def flap(m, idle=5, run=12, hit=16, chop=24, fall=48):
    for c, k, a in (('Idle', 1, idle), ('Running_A', 1, run), ('Hit_A', 0.5, hit)): O.key(c, lambda t, k=k, a=a: {f'wing.{x}': ((0, 1, 0), s * a * O.S(t, k)) for s, x in SIDES})
    O.key('1H_Melee_Attack_Chop', lambda t: {f'wing.{x}': ((0, 1, 0), -s * chop * O.S(min(1, t * 1.2), 0.5)) for s, x in SIDES}); O.key('Death_A', lambda t: {f'wing.{x}': ((0, 1, 0), s * fall * float(ss(0.1, 0.8, t))) for s, x in SIDES})


def doomguard_(name, boss=None, coat=None, leg=2.3, head=1.32, wrist=(0.62, 0.5, 1.0), web=None, root=(0.02, 0.06, -0.5), gem=True, tall=True):      # boss: what he holds in the blade's place; coat: his own colours over these; wrist, web, root: where his wings bend and end; gem: the stone in his breast; tall: the two horns between the great ones (oldterrors.py)
    def bones(eb):
        for s, x in SIDES: c = eb['chest'].head.copy(); a = eb.new(f'wing.{x}'); a.head = c + V((0.1 * s, 0.22, 0.18)); a.tail = c + V((wrist[0] * s, wrist[1], wrist[2])); a.parent = eb['chest']
    m = Man(KK, OUT, name, leg=leg, sh=0.4, arm=1.45, w=1.15, ak=1.05, lk=1.05, hk=1.15, fk=0.8, bend={'spine': 10, 'chest': 20, 'head': -26}, hump=0.9, wide=1.75, fingers=3, toes=0, waist=0.85, bones=bones, digi=0.9); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.03, 0.06, 0.15, 0.95, 1.05, 0.95); hb(0, -0.09, -0.05, 0.12, 1.15, 1.0, 0.9); hb(0, -0.17, -0.09, 0.085, 1.35, 0.95, 0.75); hb(0, -0.17, -0.0, 0.04, 1.2, 0.9, 1.0)
        for s in (1, -1): hb(0.065 * s, -0.13, 0.06, 0.045, 1.5, 0.9, 0.7, rot=rot((0, 1, 0), 0.35 * s)); hb(0.09 * s, -0.09, -0.03, 0.05)
    m.head((0, -0.16, 0.1), sculpt, head); hp = m.hp; m.eyes(0.06, 0.012, (0.03, 0.012, 0.011), -0.45); m.ball(hp(0, -0.225, -0.085), (0.1, 0.045, 0.034), MOUTH, 'head', g=0); [(tg(hp(0.022 * k, -0.262 + 0.004 * k * k, -0.06), (0, -0.1, -1), 0.06, 0.015, FIN, rings=3, sides=5), tg(hp(0.022 * k + 0.011, -0.255 + 0.004 * k * k, -0.11), (0, -0.1, 1), 0.05, 0.014, FIN, rings=3, sides=5)) for k in (-3, -2, -1, 0, 1, 2)]; [tg(hp(0.02 * s, -0.17, 0.045), (1 * s, 0.05, 0.5), 0.17, 0.045, HEAD, rings=5) for s in (1, -1)]
    m.ball(hp(0, -0.02, 0.1), (0.17, 0.17, 0.11), PLATE, 'head', rot((1, 0, 0), 0.15), 0.4); tg(hp(0, -0.15, 0.1), (0, -0.5, 1), 0.22, 0.06, PLATE, flat=0.5, bend=V((0, 1, 0.5)), bendk=0.9); tg(hp(0, -0.17, -0.12), (0, -0.4, -1), 0.24, 0.05, PLATE, bend=V((0, -0.4, 0)), bendk=0.5)
    for s, x in SIDES:
        # two great horns out and up, two lesser straight ones between
        P = [hp(*p) for p in ((0.1 * s, -0.06, 0.1), (0.3 * s, -0.1, 0.05), (0.52 * s, -0.12, 0.14), (0.56 * s, -0.1, 0.4))]; pipe(m, [curve_(P, i / 11) for i in range(12)], lambda t: 0.075 * (1 - 0.93 * t), PLATE, 'head'); tall and tg(hp(0.07 * s, 0.03, 0.15), (0.35 * s, 0.35, 1), 0.6, 0.07, BONE, bend=V((-0.1 * s, 0.2, 1)), bendk=0.5, rings=8)
        tg(hp(0.08 * s, -0.2, -0.1), (0.3 * s, -0.3, 1), 0.16, 0.028, FIN, rings=5); tg(hp(0.14 * s, 0.0, -0.02), (1 * s, 0.3, 0.1), 0.2, 0.045, HEAD, flat=0.4)
        wings(m, s, x, web or [(1.35, 0.1, -0.12), (1.3, 0.16, -0.75), (0.85, 0.2, -1.25), (0.25, 0.22, -1.5)], root, arm=40 if web else WING)
        for i, (ox, oz, q) in enumerate(((0.02, 0.06, 1.0), (0.13, 0.01, 0.9))): m.shell(s, x, (ox, 0, oz), (0.22 * q, 0.26 * q, 0.12 * q), PLATE, 0.3 + 0.35 * i, 0.6); ring(m.bits, bh(f'upperarm.{x}') + V((0.07 * s, 0, 0.1)), V((0.9 * s, 0, 0.6)), 0.2, 0.04, 0.035, METAL, f'upperarm.{x}', sides=15)
        for k in (-1, 0, 1): tg(bh(f'upperarm.{x}') + V((0.07 * s, 0.13 * k, 0.24)), (0.7 * s, 0.4 * k, 0.8), 0.24, 0.05, METAL, f'upperarm.{x}', bend=V((0, 0, 1)), bendk=0.8)
        m.cuff(f'lowerarm.{x}', 0.1, 0.98, 0.05, 0.055, PLATE); c, d, r = m.on(f'lowerarm.{x}', 0.5); tg(c + V((0, 0.05, r + 0.03)), (-0.3 * s, 0.5, 1), 0.24, 0.06, METAL, f'lowerarm.{x}', flat=0.5); m.ball(c + V((0.05 * s, -r - 0.05, 0.02)), (0.05, 0.02, 0.04), GLOW, f'lowerarm.{x}', g=1); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.045, 0.035, 0.022, METAL, f'lowerarm.{x}') for t in (0.12, 0.95)]
        m.cuff(f'lowerleg.{x}', 0.0, 0.8, 0.06, 0.05, PLATE); c, d, r = m.on(f'lowerleg.{x}', 0.0); m.ball(c + V((0, -r - 0.03, 0.03)), (0.11, 0.07, 0.13), PLATE, f'lowerleg.{x}', g=0.7); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.05, 0.035, 0.022, METAL, f'lowerleg.{x}') for t in (0.18, 0.78)]
        f = bh(f'foot.{x}'); K.lathe(m.bits, V((f.x, f.y - 0.1, 0.0)), V((0, 0.16, 1)), [(0, 0.02), (0, 0.23), (0.14, 0.19), (0.3, 0.13), (0.3, 0.02)], CLAW, f'foot.{x}', sides=13)
    f = m.front(0, CH.z - 0.02); f = f + V((0, 0, -0.06))
    if gem: m.ball(f, (0.2, 0.07, 0.2), METAL, 'chest', g=0.6, seg=8); m.ball(f + V((0, -0.045, 0)), (0.13, 0.06, 0.13), GLOW, 'chest', g=0.8, seg=14)
    for s in (1, -1) if gem else (): [tg(f + V((0.07 * s, 0.0, 0.03)), (1 * s, 0.35, q), 0.36, 0.055, METAL, 'chest', flat=0.35, bend=V((0, 1, 0.3)), bendk=0.8, rings=7) for q in (0.75, -0.3)]
    m.belt(0.06, 0.12, PLATE, th=0.05); fb = m.front(0, HP.z + 0.05) or HP; m.ball(fb + V((0, -0.06, 0)), (0.08, 0.03, 0.07), METAL, 'hips', g=0.9); N.panel(m.bits, [fb + V((0, -0.05, -0.04)), fb + V((0, -0.1, -0.25)), fb + V((0, -0.08, -0.55))], 0.15, 0.014, CLOTH, 'hips', taper=0.15); tg(fb + V((0, -0.08, -0.5)), (0, 0, -1), 0.18, 0.13, METAL, 'hips', flat=0.15, rings=4)
    for s in (1, -1):
        for k in range(2): loc, q = m.at(s * (0.9 + 0.8 * k), HP.z + 0.03, m.wtree); loc and tg(loc, (q.x * 0.4, q.y * 0.4, -1), 0.34, 0.15, PLATE, f'upperleg.{"l" if s > 0 else "r"}', flat=0.25, rings=5, profile=lambda t: 1 - t ** 4)
    flap(m); m.claws(0.13, 0.036, n=3, spread=0.09)
    if boss: boss(m)
    else: hl = m.staff(-0.2, 0.16, 0.03, LEATHER); m.blade(hl, [(-0.09, 0.1, 0.16), (-0.06, 0.05, 0.24), (-0.03, 0.09, 0.42), (0.04, 0.17, 0.62), (0.17, 0.25, 0.8), (0.34, 0.35, 0.92)], FIN, th=0.026)
    BL = (rgb(6, 12, 46), rgb(26, 48, 132), rgb(78, 110, 206))
    def paint(b):
        sk = b.hide(*BL, 4.5) * b.occ; sk = mix(sk, BL[0], N.line(b.x, 0.014) * (b.pid == 1)[..., None] * ss(0.2, 0.6, b.front) * 0.6); gold = b.metal(rgb(96, 74, 56), rgb(232, 206, 170)); pl = b.metal(rgb(20, 16, 34), rgb(76, 66, 104)); pl = mix(pl, gold, ss(0.4, 0.75, np.sin(b.noise(3.0, 2, 4) * 40)) * 0.28)
        web = mix(rgb(22, 18, 42), rgb(70, 58, 96), ss(0.0, 0.9, b.g)) * (0.75 + 0.35 * b.noise(5.0)) * b.occ
        return b.layer(sk, ((LEGS, sk), (HEAD, mix(sk, rgb(8, 8, 30), np.exp(-(((b.ax - 0.078) / 0.05) ** 2 + ((b.z - m.HC.z - 0.03) / 0.03) ** 2)) * ss(0.1, 0.5, b.front) * 0.85)), (PLATE, pl), (METAL, gold), (WING, web), (CLOTH, mix(b.hide(rgb(8, 14, 40), rgb(26, 40, 96), rgb(60, 78, 150)) * b.occ, gold, ss(0.11, 0.125, b.ax))), (CLAW, b.horn(rgb(30, 34, 74), rgb(60, 70, 130), rgb(120, 130, 190))), (LEATHER, pl), (BONE, b.horn(rgb(24, 36, 92), rgb(56, 78, 160), rgb(150, 170, 226))), (MOUTH, rgb(24, 6, 14) * one(b)), (FIN, b.metal(rgb(120, 150, 170), rgb(226, 246, 255))), (GLOW, mix(rgb(20, 170, 50), rgb(150, 255, 130), ss(0.2, 0.9, b.up)) * one(b)), (EYE, rgb(130, 255, 110) * one(b))))
    m.paint(FORM, (lambda b: coat(b, paint(b), m)) if coat else paint, glow=[EYE, GLOW], strength=0.5)
PLATE = FUR
@form
def doomguard(): doomguard_('Doomguard')


@form
def tempestgolem():
    m = Man(KK, OUT, 'Tempestgolem', leg=2.5, sh=0.6, arm=1.6, w=1.0, ak=0.8, lk=0.8, hk=1.0, fk=1.0, bend={'chest': 8, 'head': -6}, wide=1.7, spine=1.3); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def slab(pts, y0, y1, pid, bone, k=0.8, off=(0, 0, 0), g=0.6):       # a plate cut to an outline (x, z), from front to back, its edges bevelled
        n = len(pts); cx = sum(p[0] for p in pts) / n; cz = sum(p[1] for p in pts) / n; L = [(y0, k), (y0 + (y1 - y0) * 0.25, 1), (y0 + (y1 - y0) * 0.75, 1), (y1, k)]; vs = [V((cx + (x - cx) * q, y, cz + (z - cz) * q)) + V(off) for y, q in L for x, z in pts]
        fs = [(i * n + j, i * n + (j + 1) % n, i * n + n + (j + 1) % n, i * n + n + j) for i in range(3) for j in range(n)] + [tuple(range(n))[::-1], tuple(range(3 * n, 4 * n))]; m.bits.add(vs, fs, pid, [1.0] * n + [g] * 2 * n + [0.4] * n, bone)
    z = CH.z + 0.22; sym = lambda P: P + [(-x, q) for x, q in P[::-1] if abs(x) > 1e-4]
    # the breast: a broad shield coming to a point, a face carved small and low between the shoulders
    slab(sym([(0.0, z - 0.5), (0.22, z - 0.4), (0.5, z - 0.1), (0.56, z + 0.12), (0.34, z + 0.24)]), -0.3, 0.26, METAL, 'chest', 0.84); slab(sym([(0.0, z - 0.3), (0.17, z - 0.14), (0.36, z + 0.08), (0.2, z + 0.2)]), -0.4, -0.2, PLATE, 'chest', 0.86); slab(sym([(0.0, z + 0.02), (0.13, z + 0.1), (0.17, z + 0.26), (0.09, z + 0.38)]), -0.44, -0.02, METAL, 'head', 0.8)
    slab(sym([(0.0, z + 0.14), (0.06, z + 0.17), (0.13, z + 0.3), (0.0, z + 0.26)]), -0.485, -0.36, PLATE, 'head', 0.86); [m.ball((0.055 * s, -0.455, z + 0.17), (0.034, 0.03, 0.017), EYE, 'head', rot((0, 1, 0), -0.4 * s), 1) for s in (1, -1)]
    for s in (1, -1): tg((0.2 * s, -0.33, z + 0.16), (0.9 * s, -0.1, -0.6), 0.4, 0.05, PLATE, 'chest', sides=4, rings=5)
    # the star that holds it all
    sc = V((0, -0.05, SP.z + 0.03)); m.ball(sc, 0.12, GLOW, 'spine', g=1)
    for k in range(10): a = math.tau * k / 10; tg(sc, (math.cos(a), 0.0, math.sin(a)), 0.28 if k % 2 else 0.19, 0.045, GLOW, 'spine', sides=4, rings=4)
    hz = HP.z - 0.02; slab(sym([(0.0, hz - 0.26), (0.14, hz - 0.1), (0.34, hz + 0.1), (0.18, hz + 0.06), (0.0, hz + 0.0)]), -0.2, 0.2, METAL, 'hips', 0.82); slab(sym([(0.0, hz - 0.18), (0.08, hz - 0.08), (0.05, hz - 0.02)]), -0.26, -0.14, PLATE, 'hips', 0.85)
    for s, x in SIDES:
        ua, ue, la, le, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}'); ul, ll, f = bh(f'upperleg.{x}'), bh(f'lowerleg.{x}'), bh(f'foot.{x}')
        # (The arm lies out along X at rest: what hangs below the elbow in play reaches on along it here.)
        def fin(o, L, w, up, bone, pid=METAL, curve=0.0, y=0.0, th=0.07):        # a blade of plate along the arm, `up` off it, swept outward
            P = [(0.0, 0.0), (0.12 * L, w), (0.5 * L, w * 1.15 + curve * 0.4), (L, curve), (0.55 * L, -w * 0.35 + curve * 0.3)]; vs = [o + V((s * a, y + q * th, up + b)) for q in (-1, 1) for a, b in P] ; n = len(P); m.bits.add(vs, [tuple(range(n))[::-s], tuple(range(n, 2 * n))[::s]] + [(j, (j + 1) % n, n + (j + 1) % n, n + j)[::s] for j in range(n)], pid, [1.0, 0.6, 0.6, 1.0, 0.5] * 2, bone)
        o = ua + V((0.0, 0, 0)); m.ball(o + V((0.05 * s, 0, 0.0)), (0.13, 0.13, 0.12), LEATHER, f'upperarm.{x}', g=0.4)
        P = [(0.1, 0.22), (-0.02, 0.36), (0.1, 0.5), (0.26, 0.78), (0.34, 0.3), (0.42, -0.12), (0.24, 0.16)]      # the winged shoulder, standing clear above the joint
        vs = [o + V((s * (a + 0.02), q, 0.12 + b)) for q in (-0.13, 0.13) for a, b in P]; n = len(P); m.bits.add(vs, [tuple(range(n))[::-s], tuple(range(n, 2 * n))[::s]] + [(j, (j + 1) % n, n + (j + 1) % n, n + j)[::s] for j in range(n)], PLATE, [0.6, 0.8, 1.0, 1.0, 0.7, 1.0, 0.6] * 2, 'chest')
        c = ua.lerp(ue, 0.78); tg(c - V((0.14 * s, 0, 0)), (s, 0, 0), 0.4, 0.13, GLOW, f'upperarm.{x}', sides=4, rings=5, profile=lambda t: 1 - abs(2 * t - 1) ** 1.4 * 0.95)
        K.lathe(m.bits, la.lerp(le, 0.05), le - la, [(0, 0.08), (0, 0.17), (0.18, 0.21), (0.4, 0.16), (0.42, 0.08)], METAL, f'lowerarm.{x}', sides=8); fin(la + V((-0.16 * s, 0, 0)), 0.95, 0.1, 0.2, f'lowerarm.{x}', PLATE, 0.02, 0.0, 0.12)
        m.ball(ha.lerp(he, 0.4), (0.15, 0.17, 0.12), LEATHER, f'hand.{x}', g=0.4)
        for k in range(3): p = he + V((0.02 * s, 0.12 * (k - 1), 0)); blocks(m, f'hand.{x}', [(p + V((0.05 * s, 0, 0)), (0.1, 0.05, 0.05), (0, 0, 0)), (p + V((0.18 * s, 0, -0.035)), (0.09, 0.045, 0.045), (0, 0.4 * s, 0))], LEATHER); tg(p + V((0.24 * s, 0, -0.06)), (s, 0, -0.6), 0.15, 0.05, LEATHER, f'hand.{x}', sides=5, rings=3)
        d = (ll - ul); blocks(m, f'upperleg.{x}', [(ul.lerp(ll, 0.55), (0.12, 0.13, d.length * 0.36), (0.1, 0.1 * s, 0))], METAL)
        K.lathe(m.bits, V((ll.x, ll.y, ll.z + 0.04)), V((0, 0.04, -1)), [(0, 0.05), (0, 0.16), (0.16, 0.22), (ll.z - 0.2, 0.23), (ll.z - 0.02, 0.27), (ll.z, 0.1)], LEATHER, f'lowerleg.{x}', sides=8); blocks(m, f'lowerleg.{x}', [(V((f.x, f.y - 0.22, ll.z * 0.52)), (0.15, 0.05, 0.13), (0.1, 0, 0))], PLATE); tg((ll.x, ll.y - 0.17, ll.z + 0.02), (0, -0.4, 1), 0.16, 0.09, PLATE, f'lowerleg.{x}', sides=4, rings=3)
        blocks(m, f'foot.{x}', [(V((f.x, f.y - 0.14, 0.07)), (0.19, 0.28, 0.07), (0, 0, 0))], LEATHER)
    def paint(b):
        n = b.noise(4.0, 3, 5); lo = ss(HP.z + 0.1, 0.1, b.z) ; st = mix(rgb(74, 74, 112), rgb(172, 178, 220), 0.25 * n + 0.45 * ss(-0.3, 0.9, b.up) + 0.3 * b.g); st = mix(st, rgb(116, 100, 104), lo * 0.6); ln = ss(0.028, 0.012, np.abs(b.noise(2.6, 2, 8) - 0.5)); st = mix(st, rgb(44, 48, 92), ln * 0.75); st = mix(st, rgb(236, 240, 255), ss(0.88, 1.0, b.g) * 0.4) * b.occ
        bl = mix(rgb(86, 98, 170), rgb(206, 222, 255), 0.3 * n + 0.4 * ss(-0.3, 0.9, b.up) + 0.3 * b.g); bl = mix(bl, rgb(58, 74, 160), ss(0.03, 0.014, np.abs(b.noise(3.4, 2, 4) - 0.5)) * 0.8) * b.occ
        dk = mix(rgb(46, 40, 52), rgb(122, 108, 118), 0.4 * n + 0.6 * ss(-0.3, 0.9, b.up)); dk = mix(dk, rgb(30, 26, 40), ln * 0.6) * b.occ
        return b.layer(st, ((METAL, st), (PLATE, bl), (LEATHER, dk), (GLOW, mix(rgb(200, 140, 255), rgb(255, 246, 255), b.g) * one(b)), (EYE, rgb(170, 220, 255) * one(b))))
    N.finish(FORM, [m.bits.build(smooth=False)], paint, glow=[EYE, GLOW], strength=0.6)


@form
def bogstrok():
    m = Man(KK, OUT, 'Bogstrok', leg=1.45, sh=0.46, arm=1.3, w=1.15, ak=0.62, lk=0.32, hk=0.7, fk=0.3, bend={'spine': 30, 'chest': 26, 'head': -38}, wide=1.7, hump=1.3, toes=0, waist=0.8, belly=0.45, spine=0.72); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0.03, 0.03, 0.15, 1, 1.1, 0.9); hb(0, -0.12, -0.03, 0.12, 0.9, 1.1, 0.85); hb(0, -0.22, -0.08, 0.08, 0.9, 1, 0.8)
    m.head((0, -0.16, 0.1), sculpt, 1.15); hp = m.hp
    for s, x in SIDES:
        # eyes on stalks, the banded feelers standing off the brow, the orange feelers hung from the mouth
        P = [hp(*p) for p in ((0.07 * s, -0.08, 0.08), (0.14 * s, -0.14, 0.13), (0.19 * s, -0.16, 0.14))]; pipe(m, P, lambda t: 0.032, HEAD, 'head', sides=7); m.ball(P[-1], 0.05, EYE, 'head', g=1)
        P = [hp(*p) for p in ((0.06 * s, 0.0, 0.1), (0.13 * s, -0.02, 0.3), (0.3 * s, -0.12, 0.42), (0.44 * s, -0.2, 0.46))]; pipe(m, [curve_(P, i / 9) for i in range(10)], lambda t: 0.062 * (1 - 0.15 * t), FIN, 'head', flat=0.6); tg(hp(0.42 * s, -0.19, 0.44), (0.5 * s, -0.2, 1), 0.24, 0.07, BONE, flat=0.5)
        for k in range(3): tg(hp((0.02 + 0.045 * k) * s, -0.24 + 0.04 * k, -0.08), (0.18 * k * s, -0.45, -1), 0.44 - 0.05 * k, 0.034, FIN, bend=V((0, 0.5, -0.3)), bendk=0.7, rings=8)
        # the shoulders' shells and their fringe of spines
        m.shell(s, x, (0.03, 0.02, 0.06), (0.31, 0.34, 0.27), METAL, 0.35, 0.6, seg=16, rings=10)
        for k in range(9): a = -0.3 + 3.5 * k / 8; q = V((math.sin(a) * s, -math.cos(a), 0)); tg(bh(f'upperarm.{x}') + V((0.06 * s + 0.24 * q.x, 0.02 + 0.28 * q.y, 0.05)), (q.x, q.y, -0.1 + 0.35 * (k % 2)), 0.36, 0.085, CLAW, f'upperarm.{x}', flat=0.5, rings=5, bend=V((0, 0, 1)), bendk=0.5)
        for bone, t0, t1 in ((f'upperarm.{x}', 0.5, 1.0), (f'lowerarm.{x}', 0.0, 0.8)): m.cuff(bone, t0, t1, 0.03, 0.05, METAL, sides=11)
        # the claws: his right a boulder with two thick fingers, his left a slim pair of shears
        h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); m.cuff(f'lowerarm.{x}', 0.7, 1.05, 0.03, 0.02, WING); q = 1.25 if s < 0 else 0.72; c = e + V((0.1 * s * q, 0, 0)); m.ball(c, (0.34 * q, 0.2 * q, 0.27 * q), WING, f'hand.{x}', g=0.45, seg=16, rings=10)
        for sg, L, w in ((1, 0.66, 0.185), (-1, 0.58, 0.135)): tg(c + V((0.16 * s * q, 0, 0.12 * q * sg)), (1 * s, -0.15, 0.6 * sg), L * q, w * q, WING, f'hand.{x}', bend=V((0.5 * s, 0, -1.0 * sg)), bendk=1.7, rings=10, sides=8, flat=0.7, profile=lambda t: 0.95 + 0.35 * t - 1.28 * t ** 2.6)
        for k in range(4): tg(c + V((s * q * (0.3 + 0.09 * k), -0.02, 0.17 * q)), (0.2 * s, 0, -1), 0.09 * q, 0.035 * q, BONE, f'hand.{x}', rings=3); tg(c + V((-0.1 * s * q + 0.12 * k * s * q, 0.02, 0.24 * q)), (0.2 * s, 0.1, 1), 0.13 * q, 0.05 * q, CLAW, f'hand.{x}', rings=3)
        # pointed legs, jointed high, two more behind them
        for j, (dy, kx, ky, kz, gx, gy) in enumerate(((-0.02, 0.36, -0.2, 0.1, 0.2, -0.16), (0.12, 0.42, 0.06, 0.12, 0.26, 0.04), (0.2, 0.34, 0.26, 0.06, 0.2, 0.18))):
            a = HP + V((0.13 * s, dy, 0.02)); k = a + V((kx * s, ky, kz)); g = V((k.x + gx * s, k.y + gy, 0.0)); bone = f'upperleg.{x}' if j != 1 else f'upperleg.{"r" if x == "l" else "l"}'; low = f'lowerleg.{x}' if j == 0 else bone
            pipe(m, [a, a.lerp(k, 0.5) + V((0, 0, 0.07)), k], lambda t: 0.095 - 0.02 * t, METAL, bone, sides=7); tg(k + V((-0.02 * s, 0, 0.05)), g - k, (g - k).length + 0.05, 0.085, CLAW, bone, rings=6, bend=V((s, 0.3, 0)), bendk=0.25)
    # the back's plates, one over another down to a short tail, spined along the middle
    for k in range(5):
        o = HD.lerp(HP, 0.12 + k / 4.4); n = V((0, 1.0, 1.1 - 0.35 * k)).normalized(); p = K.hit(m.btree, o + n * 3, -n)[0]
        if p: bone = 'chest' if k < 3 else ('spine' if k < 4 else 'hips'); m.ball(p - n * 0.05, (0.36 - 0.035 * k, 0.19, 0.1), METAL, bone, rot((1, 0, 0), -math.atan2(n.y, n.z)), 0.6, 14, 8); tg(p, n + V((0, 0.3, 0.2)), 0.26 - 0.03 * k, 0.065, CLAW, bone, rings=5)
    for k in range(5): z = CH.z - 0.02 - 0.13 * k; p = m.front(0, z); p and m.ball(p + V((0, 0.03, 0)), (0.2 - 0.015 * k, 0.055, 0.075), HAIR, 'chest' if k < 2 else 'spine' if k < 4 else 'hips', rot((1, 0, 0), 0.3), 0.6, 12, 6)
    def paint(b):
        pur = b.hide(rgb(24, 12, 44), rgb(74, 46, 104), rgb(138, 104, 166), 4.0) * b.occ; teal = b.hide(rgb(8, 58, 66), rgb(36, 146, 150), rgb(126, 226, 214), 4.0) * b.occ; shell = mix(teal, pur, ss(0.45, 0.7, b.noise(3.2, 2, 6)) * 0.55); shell = mix(shell, rgb(190, 250, 236), ss(0.72, 0.82, b.noise(12.0, 1, 3)) * 0.5)
        claw = mix(pur, teal, ss(0.3, 0.9, b.up) * 0.35 * ss(0.4, 0.7, b.noise(3.0, 2, 9))); hot = b.horn(rgb(150, 16, 12), rgb(240, 90, 26), rgb(255, 196, 70)); band = ss(0.1, 0.6, np.sin(b.z * 46)); hot = mix(hot, rgb(146, 22, 18), band * 0.45 * (b.z > m.HC.z)[...])
        return b.layer(pur, ((HEAD, mix(pur, teal, 0.35)), (METAL, shell), (WING, claw), (CLAW, b.horn(rgb(20, 12, 36), rgb(56, 38, 84), rgb(120, 96, 150))), (HAIR, mix(teal, rgb(150, 206, 206), 0.3)), (FIN, hot), (BONE, b.horn(rgb(220, 150, 60), rgb(250, 206, 110), rgb(255, 244, 190))), (EYE, rgb(255, 190, 50) * one(b))))
    N.finish(FORM, [m.body, m.headm, m.bits.build()], paint, glow=[EYE], strength=0.5)      # (his rig's own legs go bare: he stands on the pointed ones)


@form
def boglurker():
    m = Man(KK, OUT, 'Boglurker', leg=2.75, sh=0.44, arm=1.75, w=1.1, ak=0.8, lk=0.95, hk=1.9, fk=0.55, bend={'spine': 14, 'chest': 16, 'head': -26}, wide=1.75, fingers=0, toes=0, waist=1.1, hump=1.0); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.55, at=(0, -0.24, -0.02), brow=1.0, jaw=0.9, eye=(0.03, 0.012, 0.012), nose=1.2); hp = m.hp
    # a beard of tendrils over a beard of moss; brows
    for k in range(6): u = (k - 2.5) / 2.5; tg(hp(0.07 * u, -0.15 + 0.03 * abs(u), -0.06), (0.45 * u, -0.45, -1), 0.42 - 0.12 * abs(u), 0.04, HEAD, bend=V((0.5 * u, -0.5, 0.2)), bendk=0.8, rings=8)
    for k in range(9): a = -1.2 + 2.4 * k / 8; tg(hp(0.13 * math.sin(a), 0.0 - 0.06 * math.cos(a), -0.1), (0.25 * math.sin(a), -0.15, -1), 0.6 - 0.1 * abs(a), 0.1, HAIR, 'chest', part=m.hair, **fit(0, 0) | dict(flat=0.4))
    # the mantle: a thatch of moss from the crown out past the shoulders, three storeys of it, and caps grown on top
    top = HD + V((0, 0.02, 0.3))
    for row, (r0, z0, L, w, n, out) in enumerate(((0.44, -0.2, 0.78, 0.12, 28, 0.75), (0.3, -0.06, 0.7, 0.125, 24, 1.0), (0.12, 0.04, 0.62, 0.13, 16, 1.5))):
        for k in range(n):
            a = math.tau * (k + 0.5 * row) / n; d = V((math.sin(a) * 1.35, -math.cos(a), 0)); face = max(0, math.cos(a)) ** 6
            if row == 0 and face > 0.55: continue
            tg(top + V((d.x * r0 * 1.15, d.y * r0 + 0.04, z0 + 0.06 * face)), (d.x * out, d.y * out, -0.75), L * (0.92 + 0.16 * ((k * 7) % 5) / 4) * (1 - 0.35 * face), w, HAIR, 'head' if row == 2 else 'chest', part=m.hair, bend=V((0, 0, -1)), bendk=0.9, **fit(0, 0, 3) | dict(flat=0.35, rings=5))
    K.ellipsoid(m.bits, top + V((0, 0.05, -0.12)), (0.52, 0.42, 0.24), FUR, 'chest', seg=16, rings=9, g=0.5)
    for x0, y0, z0, r, tx, ty in ((0.03, 0.06, 0.3, 0.27, 0.0, -0.1), (0.36, -0.02, 0.1, 0.24, 0.75, 0.1), (-0.36, 0.0, 0.1, 0.23, -0.75, 0.1), (0.04, -0.22, 0.12, 0.13, 0.1, 0.5), (-0.16, 0.3, 0.12, 0.17, -0.2, -0.6)):
        ax = (rot((0, 1, 0), tx) @ (rot((1, 0, 0), ty) @ V((0, 0, 1)))); c = top + V((x0, y0, z0)); bone = 'head' if abs(tx) < 0.5 else 'chest'
        K.lathe(m.bits, c - ax * 0.28, ax, [(0, 0.0), (0, r * 0.3), (0.22, r * 0.22), (0.24, r * 0.4), (0.2, r * 1.0), (0.27, r * 0.97), (0.33, r * 0.72), (0.37, r * 0.35), (0.38, 0.0)], FIN, bone, sides=13)
    for s, x in SIDES:
        # plates of bark standing off the wrist, over a hand like a tree's root with three thick fingers
        for t, r, w in ((0.4, 0.13, 0.12), (0.7, 0.2, 0.13), (1.02, 0.27, 0.14)):
            c, d, rr = m.on(f'lowerarm.{x}', t); vs, fs = [], []; n = 11
            for q, (o_, rad_) in enumerate(((0, rr * 0.8), (0.03, rr + r), (0.085, rr + r * 0.92), (0.1, rr * 0.8))):
                b1 = d.cross(V((0, 0, 1))).normalized(); b2 = d.cross(b1)
                for j in range(n): a = math.tau * j / n; jag = (1 + 0.16 * ((j * 5) % 3 - 1)) if q in (1, 2) else 1; vs.append(c + d * (o_ + 0.05 * math.sin(a * 2)) + (b1 * math.cos(a) + b2 * math.sin(a)) * rad_ * jag)
            for q in range(3): fs += [(q * n + j, q * n + (j + 1) % n, (q + 1) * n + (j + 1) % n, (q + 1) * n + j) for j in range(n)]
            m.bits.add(vs, fs, METAL, [0.1] * n + [1.0] * n + [0.8] * n + [0.1] * n, f'lowerarm.{x}')
        h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); d = (e - h).normalized(); m.ball(h.lerp(e, 0.7), (0.3, 0.29, 0.21), WING, f'hand.{x}', g=0.4)
        for u, L in ((-1, 0.8), (0, 0.9), (1, 0.8)): tg(e + V((0.02 * s, 0.17 * u, 0)), d + V((0, 0.45 * u, 0.1)), L, 0.165, WING, f'hand.{x}', bend=V((-0.25 * s, 0, -1)), bendk=1.7, rings=9, sides=7, profile=lambda t: 0.95 + 0.25 * t - 0.85 * t ** 2.2)
        tg(h.lerp(e, 0.5) + V((0, -0.14, -0.02)), d * 0.5 + V((0, -1, -0.2)), 0.52, 0.13, WING, f'hand.{x}', bend=V((0.3 * s, 0, -1)), bendk=1.2, rings=7)
        # legs that spread into the ground like stumps
        c, d2, rr = m.on(f'lowerleg.{x}', 0.02); f = bh(f'foot.{x}'); K.lathe(m.bits, V((f.x, f.y - 0.02, 0)), V((0, 0, 1)), [(0.0, 0.0), (0.0, 0.33), (0.05, 0.31), (0.15, 0.25), (c.z * 0.4, rr + 0.075), (c.z * 0.7, rr + 0.035), (c.z, rr + 0.0), (c.z, rr - 0.03)], LEATHER, f'lowerleg.{x}', sides=12, wob=lambda a, i: 1 + 0.1 * math.sin(a * 4 + i) if i < 5 else 1)
    base = dict(sk=((84, 18, 66), (188, 78, 148), (250, 176, 220)), claw=((92, 24, 76), (176, 84, 140), (240, 170, 214)), moss=((18, 22, 10), (60, 70, 32), (128, 136, 70)), cap=((150, 40, 110), (244, 150, 214), (255, 226, 246)), foot=((40, 16, 22), (124, 48, 56), (206, 110, 110)), eye=(255, 60, 60))
    blue = dict(sk=((44, 24, 120), (102, 66, 204), (176, 146, 250)), claw=((26, 24, 130), (50, 84, 224), (90, 220, 255)), moss=((4, 32, 40), (18, 92, 104), (70, 176, 182)), cap=((20, 130, 200), (70, 224, 255), (214, 252, 255)), foot=((6, 22, 30), (18, 62, 72), (50, 116, 122)), eye=(120, 220, 255))
    def paint(b, C=base):
        T = lambda k: [rgb(*c) for c in C[k]]; sk = b.hide(*T('sk'), 5.0); sk = mix(sk, T('sk')[0], ss(0.5, 0.75, b.strands(5.0, 4, (1, 1, 0.2), 18)) * 0.55) * b.occ; moss = mix(*T('moss')[:2], 0.25 + 0.75 * b.strands(9.0, 5, (1, 1, 0.12), 22)); moss = mix(moss, T('moss')[2], ss(0.55, 0.95, b.g) * 0.35 + ss(0.5, 1, b.up) * 0.2) * (0.4 + 0.6 * b.occ); body = np.where((b.z > HP.z + 0.05) & (b.ax < abs(bh('lowerarm.l').x) - 0.1), moss, sk); hd = facepaint(b, m, sk, T('sk')[0], T('sk')[0]); K_ = T('claw'); cp = T('cap')
        claw = mix(mix(K_[0], K_[1], b.noise(3.0) + 0.2), K_[2], ss(0.5, 1, b.g) * 0.8) * (0.55 + 0.45 * b.occ); pl = mix(K_[1], K_[2], ss(0.4, 1, b.g)) * (0.7 + 0.4 * b.noise(6.0)) * (0.6 + 0.4 * b.occ); cap = mix(cp[1], cp[2], ss(0.2, 0.9, b.up)); cap = mix(cap, cp[0], ss(0.5, 0.62, b.noise(9.0, 1, 4)) * 0.6); cap = mix(cp[0], cap, ss(-0.4, 0.1, b.up)); ft = b.hide(*T('foot'), 5.0)
        return b.layer(body, ((LEGS, mix(ft, sk, ss(0.1, bh('lowerleg.l').z * 0.75, b.z + 0.12 * b.noise(4.0)))), (LEATHER, mix(ft * b.occ, sk, ss(0.1, bh('lowerleg.l').z * 0.75, b.z + 0.12 * b.noise(4.0)))), (HEAD, hd), (HAIR, moss), (FUR, moss * 0.6), (FIN, cap), (METAL, pl), (WING, claw), (EYE, rgb(*C['eye']) * one(b))))
    def every(b): K.save_tex(paint(b, blue), f'{OUT}/{FORM}-blue_texture.png'); return paint(b)
    m.paint(FORM, every, glow=[EYE], strength=0.5)



if __name__ == '__main__': FORMS[FORM]()
