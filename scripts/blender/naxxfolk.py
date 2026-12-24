# Naxxramas's living and its bone (KayKit's Barbarian rig, outkit.py, outhalls.py's faces, naxxflesh.py's chains):
#
#   naxcult       a cultist: bald, red-whiskered, a long violet robe banded in silver. Coat: acolyte (black and green, a white beard).
#   faerlina      the Grand Widow: a red-haired woman in a long amber gown worked in black and green, jewelled shoulders, a broad knife.
#   noth          the plague's bringer: white hair to his breast, a black robe with one great violet panel, gilt flames and a skull on it.
#   heigan        the unclean: a horned skull for a hood, a white beard to his belt, tiers of violet and red edged orange, skulls on a chain
#                 down his front, a green stone. Coat: gothik (blue and black, a yellow beard).
#   razuvious     the instructor: turquoise plate like carved ice, a huge flaring collar, brown hair and beard, a barbed blade.
#   kelthuzad     the lich: a horned skull before a tall gilt fan, ribs, clawed hands of bone, chains round a blue robe that ends in five
#                 stiff tails with red stones, never touching the ground.
#   necroknight   a skeleton in blue-black spiked plate, cold fire in his skull, a torn violet half-skirt, a shining blade.
#   dkcaptain     a tauren in the Scourge's plate: a cage of a helm, great flat pauldrons stood with spikes, white-shod hooves, a runeblade.
#   bonyconstruct a tall thing of long yellow bones: a maned skull held low, blades for hands, spikes on the shoulders, a skull at the belt.
#
#   python scripts/blender/naxxfolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png, the coats as <form>-<coat>_texture.png. (Briefs: models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_form = sys.argv[-1]
from naxxflesh import *
from naxxflesh import FORMS as _F, seam, links
from outhalls import visage, facepaint, trunk
from herokit import Hero
_F.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
PLATE, TRIM = 17, 18
gauss = lambda x, w: np.exp(-(x / w) ** 2)
def sockets(b, m, bn, dark=(26, 16, 18)): k = m.hs; f = ss(0.0, 0.35, b.front); return mix(bn, rgb(*dark), np.clip(np.maximum(gauss(b.ax - 0.052 * k, 0.034 * k) * gauss(b.z - m.HC.z - 0.025 * k, 0.032 * k), gauss(b.x, 0.02 * k) * gauss(b.z - m.HC.z + 0.028 * k, 0.022 * k)) * f * 1.25, 0, 0.95))


def skullat(m, c, r, bone, pid=BONE, d=(0, -1, 0)):
    """A little skull: a dome, a jaw, two dark sockets, facing d."""
    c, d = V(c), V(d).normalized(); u = V((0, 0, 1)); s_ = d.cross(u).normalized(); m.ball(c, (r, r * 0.95, r), pid, bone, g=0.7, seg=10, rings=7); m.ball(c + d * r * 0.3 - u * r * 0.85, (r * 0.62, r * 0.6, r * 0.5), pid, bone, g=0.45, seg=8, rings=5)
    for s in (1, -1): m.ball(c + d * r * 0.78 + s_ * s * r * 0.4 + u * r * 0.02, (r * 0.27,) * 3, MOUTH, bone, g=0, seg=7, rings=4)
def skullhead(m, at, k, jaw=0.0):
    """A man's bare skull, the jaw dropped by `jaw`."""
    def sculpt(hb):
        hb(0, 0.03, 0.07, 0.14, 0.95, 1.12, 1.0); hb(0, -0.06, 0.0, 0.1, 1.05, 0.9, 0.95); hb(0, -0.115, 0.07, 0.04, 2.1, 0.7, 0.55); hb(0, -0.11, -0.07, 0.062, 1.05, 0.8, 0.75); hb(0, -0.09, -0.155 - jaw, 0.055, 1.3, 1.0, 0.6)
        for s in (1, -1): hb(0.052 * s, -0.14, 0.025, 0.036, 1.1, 0.9, 0.95, neg=True); hb(0.088 * s, -0.075, -0.03, 0.035); hb(0.078 * s, -0.02, -0.1 - jaw * 0.6, 0.035, 0.7, 1, 1.8)
        hb(0, -0.165, -0.022, 0.02, 0.9, 1, 1.3, neg=True)
    m.head(at, sculpt, k, voxel=0.0095, ratio=0.19, smooth=2); hp = m.hp; m.ball(hp(0, -0.085, -0.115 - jaw * 0.5), (0.075, 0.045, 0.035 + jaw * 0.5), MOUTH, 'head', g=0)
    for i in range(6): u = (i - 2.5) / 2.5; m.tg(hp(0.052 * u, -0.142 + 0.02 * u * u, -0.09), (0, -0.05, -1), 0.045, 0.014, BONE, sides=5, rings=3); m.tg(hp(0.052 * u, -0.14 + 0.02 * u * u, -0.142 - jaw), (0, -0.05, 1), 0.035, 0.014, BONE, sides=5, rings=3)
def bones(m, ribs=6, k=1.0, arms=True):
    """A skeleton's own parts laid over a body shrunk to nothing: spine, ribs, hip bones, long bones with knuckled ends."""
    HP, SP, CH, HD = m.HP, m.SP, m.CH, m.HD
    def long(a, b, r, bone): d = (b - a); pipe(m, [a + d * t for t in (0, 0.08, 0.2, 0.5, 0.8, 0.92, 1)], lambda t: r * (1 + 0.75 * abs(2 * t - 1) ** 4), BONE, bone, sides=8, g=0.6)
    n = 13
    for i in range(n): t = i / (n - 1); p = HP.lerp(CH, t * 1.25) if t < 0.8 else CH.lerp(HD, (t - 0.8) / 0.2 * 1.05); m.ball(p + V((0, 0.05 * k, 0)), (0.062 * k, 0.066 * k, 0.042 * k), BONE, 'hips' if t < 0.25 else 'spine' if t < 0.55 else 'chest', g=0.5, seg=8, rings=5); m.tg(p + V((0, 0.08 * k, 0)), (0, 1, -0.3), 0.11 * k, 0.03 * k, BONE, 'hips' if t < 0.25 else 'spine' if t < 0.55 else 'chest', rings=3, sides=5)
    z0, z1 = SP.z + 0.05, HD.z - 0.1
    for i in range(ribs):
        t = i / (ribs - 1); z = z0 + (z1 - z0) * t; w = (0.17 + 0.09 * math.sin(math.pi * (0.25 + 0.6 * t))) * k; c = V((0, SP.lerp(HD, (z - SP.z) / (HD.z - SP.z)).y, z)); b = 'spine' if t < 0.35 else 'chest'
        for s in (1, -1): P = [c + V((0.03 * s, 0.06 * k, 0.03)), c + V((w * 0.85 * s, 0.07 * k, 0.03)), c + V((w * 1.08 * s, -0.06 * k, -0.03)), c + V((w * 0.75 * s, -0.17 * k, -0.07)), c + V((0.04 * s, -0.2 * k, -0.06))]; pipe(m, [curve_(P, j / 10) for j in range(11)], lambda t: 0.026 * k, BONE, b, sides=6, g=0.65)
    c = CH + V((0, -0.2 * k, 0)); pipe(m, [V((0, c.y + 0.01, z1 - 0.02)), V((0, c.y - 0.01, z0 + 0.1))], lambda t: 0.04 * k * (1 - 0.4 * t), BONE, 'chest', sides=6, flat=0.6, g=0.7)
    for s, x in SIDES:
        m.ball(HP + V((0.11 * s * k, 0.01, 0.04)), (0.11 * k, 0.07 * k, 0.12 * k), BONE, 'hips', rot((0, 1, 0), -0.5 * s), 0.6); long(bh(f'upperleg.{x}'), bt(f'upperleg.{x}'), 0.05 * k, f'upperleg.{x}'); long(bh(f'lowerleg.{x}'), bt(f'lowerleg.{x}'), 0.044 * k, f'lowerleg.{x}'); m.ball(bh(f'lowerleg.{x}') + V((0, -0.05 * k, 0)), 0.062 * k, BONE, f'lowerleg.{x}')
        if arms: long(bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), 0.044 * k, f'upperarm.{x}'); long(bh(f'lowerarm.{x}'), bh(f'hand.{x}'), 0.04 * k, f'lowerarm.{x}'); pipe(m, [CH.lerp(HD, 0.6) + V((0.02 * s, -0.12, 0)), bh(f'upperarm.{x}') + V((0, -0.04, 0.05))], lambda t: 0.03 * k, BONE, 'chest', sides=6)
def fingers(m, L=0.2, k=1.0, pid=BONE, n=4):
    """Hands of bare finger bones."""
    for s, x in SIDES:
        h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); d = (e - h).normalized(); m.ball(h.lerp(e, 0.4), (0.09 * k, 0.08 * k, 0.045 * k), pid, f'hand.{x}')
        for i in range(n + 1):
            u = (i - (n - 1) / 2) / ((n - 1) / 2) if i < n else 0; a = h.lerp(e, 0.5) + V((0, 0.07 * k * u, 0)) if i < n else h + V((0, -0.05 * k, -0.02)); q = (d + V((0, 0.45 * u, 0))).normalized() if i < n else (d * 0.5 + V((0, -1, 0))).normalized(); P = [a, a + q * L * 0.4 + V((0, 0, 0.03)), a + q * L * 0.75 + V((0, 0, -0.03)), a + q * L * 0.95 + V((0, 0, -0.14 * k))]
            pipe(m, [curve_(P, j / 7) for j in range(8)], lambda t: 0.024 * k * (1 - 0.8 * t ** 2) * (1 + 0.35 * abs(math.sin(t * 3 * math.pi))), pid, f'hand.{x}', sides=5)
def beard(m, L, w=0.075, pid=HAIR, wide=1.2, rows=3):
    hp = m.hp
    for i in range(rows):
        n = 7 - i
        for k in range(n): a = (-wide + 2 * wide * k / (n - 1)) * (1 - 0.15 * i); m.tg(hp(0.105 * math.sin(a), -0.05 - 0.09 * math.cos(a) - 0.01 * i, -0.06 - 0.03 * i), (0.12 * math.sin(a), -0.25, -1), L * (0.55 + 0.45 * math.cos(a)) * (1 - 0.08 * i), w, pid, 'head', part=m.hair, flat=0.5, bend=V((0, 0.35, -1)), bendk=0.4, rings=7, profile=lambda t: 1 - 0.9 * t ** 2.5)
    for s in (1, -1): m.tg(hp(0.012 * s, -0.17, -0.045), (0.6 * s, -0.15, -0.9), 0.2, 0.04, pid, 'head', part=m.hair, bend=V((0, 0, -1)), bendk=0.8)
def mane(m, L, w=0.09, n=11, a0=0.85, pid=HAIR, cap=(0.15, 0.165, 0.15), front=True):
    hp = m.hp; m.ball(hp(0, 0.035, 0.08), tuple(q * m.hs / 1.0 for q in cap), pid, 'head', g=0.3, seg=16, rings=10)
    for k in range(n): a = a0 + (math.tau - 2 * a0) * k / (n - 1); m.tg(hp(0.115 * math.sin(a), 0.03 - 0.115 * math.cos(a), 0.11), (0.35 * math.sin(a), -0.3 * math.cos(a), -0.75), L, w, pid, 'head', part=m.hair, bend=V((0, 0, -1)), bendk=1.1, rings=8, flat=0.6, profile=lambda t: 1 - 0.85 * t ** 3)
def hornat(m, P, r, bone='head', pid=CLAW, sides=8): P = [V(p) for p in P]; pipe(m, [curve_(P, i / 12) for i in range(13)], lambda t: r * (1 - 0.93 * t ** 1.4), pid, bone, sides=sides)
def robed(name, **q): return Man(KK, OUT, name, **{**dict(leg=2.3, sh=0.29, arm=1.3, w=0.92, ak=0.82, lk=0.42, hk=0.95, fk=1.0, toes=0, fingers=3, waist=0.92, bend={'chest': 4, 'head': -4}), **q})
def shoes(m, pid=LEATHER, k=1.0):
    for s, x in SIDES: f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.12, 0.07), (0.1 * k, 0.22 * k, 0.08), pid, f'toes.{x}', g=0.5)
def wide_sleeves(m, pid=CLOTH, r=0.13, trim=TRIM):
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.1, 1.0, 0.03, r, pid, sides=16); c, d, q = m.on(f'lowerarm.{x}', 0.97); ring(m.bits, c, d, q + r - 0.02, 0.05, 0.028, trim, f'lowerarm.{x}', sides=16)


@form
def naxcult():
    m = Hero(KK, OUT, 'Naxcult', 'knight', 'human', dye=dict(hair=(rgb(70, 28, 10), rgb(238, 98, 36))), bald=True, keep=(HAIR,)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.12, at=(0, -0.03, 0.2), brow=0.6, jaw=1.15, eye=(0.018, 0.009, 0.011)); hp = m.hp; beard(m, 0.14, 0.045, rows=2)
    for s, x in SIDES:
        m.ball(hp(0.135 * s, 0.0, 0.0), (0.02, 0.035, 0.05), HEAD, 'head'); [tg(hp(0.13 * s, 0.03 + 0.03 * k, 0.07), (0.1 * s, 0.2, -1), 0.15, 0.04, HAIR, part=m.hair, flat=0.5) for k in range(3)]; m.shell(s, x, (0.04, 0, 0.02), (0.14, 0.17, 0.07), PLATE, 0.4, 0.7); m.cuff(f'lowerarm.{x}', 0.35, 1.0, 0.025, 0.045, PLATE, sides=14); ring(m.bits, *m.on(f'lowerarm.{x}', 0.36)[:2], m.on(f'lowerarm.{x}', 0.36)[2] + 0.03, 0.035, 0.02, TRIM, f'lowerarm.{x}', sides=14)
    for k in range(4): a = 0.9 + (math.tau - 1.8) * k / 3; tg(hp(0.1 * math.sin(a), 0.05 - 0.1 * math.cos(a), -0.02), (0, 0.2, -1), 0.13, 0.06, HAIR, part=m.hair, flat=0.5)
    m.skirt(HP.z + 0.16, 0.06, 0.25, 0.39, CLOTH, wave=0.03, folds=8, legs=0.75); m.belt(0.17, 0.09, PLATE, th=0.03); K.lathe(m.bits, HD + V((0, 0.0, -0.05)), V((0, -0.12, 1)), [(0, 0.2), (0.08, 0.15), (0.09, 0.13)], TRIM, 'chest', sides=16); shoes(m)
    PAL = {'violet': ((26, 24, 62), (78, 72, 142), (136, 130, 200), (30, 26, 50), (196, 202, 226), (232, 184, 156), (176, 72, 26)), 'acolyte': ((10, 18, 16), (40, 58, 52), (88, 112, 98), (20, 14, 30), (136, 88, 148), (206, 176, 156), (214, 216, 220))}
    def paint(b, C=PAL['violet']):
        D, M, L, DK, TR, S, HR = (rgb(*c) for c in C); sk = b.hide(S * 0.55, S, np.minimum(S * 1.18, 1), 6.0) * b.occ; cl = b.hide(D, M, L, 5.0) * b.occ; dk = b.hide(DK * 0.5, DK, DK * 2, 5.0) * b.occ; tr = b.metal(TR * 0.5, TR); fr = ss(0.05, 0.3, b.front); a = np.arctan2(b.ax, -b.y)
        zc = CH.z - 0.02; edge = np.abs(b.z - zc - 0.5 * (b.ax - 0.1)); body = np.where(b.z > zc + 0.5 * (b.ax - 0.1), cl, dk); body = mix(body, tr, np.maximum(ss(0.02, 0.01, edge), ss(0.018, 0.008, np.abs(b.ax - 0.12 - 0.3 * np.clip(CH.z - b.z, 0, 1))) * (b.z < zc) * fr) * (b.ax < 0.3)); body = np.where(b.z > HD.z + 0.02, sk, body); hand = abs(bh('hand.l').x); body = np.where(b.ax > 0.3, cl, body); body = np.where(b.ax > hand - 0.02, dk, body)
        t = np.clip((HP.z + 0.1 - b.z) / HP.z, 0, 1); lob = 0.24 + 0.1 * np.sin(b.z * 7.5); pan = (a < lob + 0.12) & (b.front > 0); sk2 = np.where(pan, cl, dk); sk2 = mix(sk2, tr, ss(0.05, 0.025, np.abs(a - lob - 0.12)) * (b.front > 0)); dia = np.abs(np.mod(b.z * 2.6, 1) - 0.5) * 0.5 + a * 0.9; sk2 = mix(sk2, tr, ss(0.035, 0.018, np.abs(dia - 0.2)) * pan * 0.9); hem = np.abs(b.z - 0.2 - 0.12 * np.cos(a * 4)); sk2 = mix(sk2, tr, ss(0.022, 0.01, hem)); sk2 = np.where(b.z < 0.2 + 0.12 * np.cos(a * 4), dk, sk2)
        return b.layer(body, ((LEGS, dk), (HEAD, facepaint(b, m, sk, S * 0.4, S * np.array([0.8, 0.5, 0.5], np.float32))), (HAIR, b.fur(HR * 0.4, HR, np.minimum(HR * 1.35, 1))), (CLOTH, sk2), (PLATE, mix(cl, tr, ss(0.75, 0.95, b.g) * 0.4)), (TRIM, tr), (LEATHER, dk), (EYE, rgb(60, 70, 110) * one(b))))
    def every(b): K.save_tex(paint(b, PAL['acolyte']), f'{OUT}/{FORM}-acolyte_texture.png'); return paint(b)
    m.paint(FORM, every, glow=[], strength=0)


@form
def faerlina():
    m = Hero(KK, OUT, 'Faerlina', 'mage', dye=dict(hair=(rgb(90, 24, 12), rgb(240, 140, 90))), keep=(HAIR,)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.05, female=True, brow=0.4, jaw=0.75, eye=(0.021, 0.009, 0.012)); hp = m.hp; mane(m, 0.3, 0.07, n=11, a0=0.75, cap=(0.142, 0.155, 0.145)); [tg(hp(0.035 * k, -0.1, 0.175), (0.12 * k, -0.7, -0.6), 0.12, 0.05, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=0.8, flat=0.5) for k in (-1.6, -0.8, 0, 0.8, 1.6)]
    for s, x in SIDES:
        m.shell(s, x, (0.05, 0, 0.05), (0.14, 0.16, 0.12), LEATHER, 0.35, 0.6); u = bh(f'upperarm.{x}'); m.ball(u + V((0.09 * s, -0.1, 0.15)), (0.075, 0.06, 0.085), GLOW, f'upperarm.{x}', g=0.9); ring(m.bits, u + V((0.09 * s, -0.1, 0.15)), V((0.2 * s, -1, 0.2)), 0.07, 0.03, 0.02, METAL, f'upperarm.{x}', sides=11)
        for k in range(3): tg(u + V((0.02 * s + 0.07 * k * s, 0.04, 0.17 - 0.03 * k)), (0.35 * s, 0.1 + 0.2 * k, 1), 0.17, 0.045, LEATHER, f'upperarm.{x}', bend=V((-s, 0, 0)), bendk=0.5, rings=5)
        tg(u + V((0.05 * s, 0, -0.02)), (0.5 * s, 0, -1), 0.24, 0.09, METAL, f'upperarm.{x}', flat=0.4, rings=5); m.cuff(f'lowerarm.{x}', 0.05, 1.0, 0.03, 0.015, LEATHER, sides=13); m.cuff(f'lowerarm.{x}', 0.0, 0.18, 0.055, 0.035, METAL, sides=13)
    m.skirt(HP.z + 0.14, 0.06, 0.2, 0.33, CLOTH, wave=0.05, folds=9, legs=0.8, ry=0.9); m.belt(0.14, 0.09, FUR, th=0.035); f = m.front(0, HP.z + 0.15) or HP; m.ball(f + V((0, -0.04, 0)), (0.055, 0.025, 0.05), METAL, 'hips', g=0.8); K.lathe(m.bits, HD + V((0, 0.0, -0.05)), V((0, -0.1, 1)), [(0, 0.13), (0.1, 0.1), (0.14, 0.095)], LEATHER, 'chest', sides=14); shoes(m, k=0.8)
    hl = m.staff(-0.14, 0.12, 0.022, FUR); m.blade(hl, [(-0.1, 0.1, 0.1), (-0.06, 0.08, 0.16), (-0.06, 0.11, 0.38), (-0.05, 0.17, 0.62), (0.0, 0.18, 0.74), (0.14, 0.16, 0.9)], BONE, th=0.022); m.blade(hl, [(-0.03, 0.03, 0.14), (-0.02, 0.06, 0.45), (0.05, 0.08, 0.68)], METAL, th=0.032); skullat(m, hl(0, 0.12, 0.0), 0.045, 'hand.r')
    SK = (rgb(130, 78, 58), rgb(224, 164, 130), rgb(250, 212, 180))
    def paint(b):
        sk = b.hide(*SK, 6.0) * b.occ; am = b.hide(rgb(110, 52, 6), rgb(222, 146, 24), rgb(255, 214, 84), 5.0) * b.occ; rs = b.hide(rgb(92, 30, 8), rgb(176, 74, 22), rgb(226, 124, 50), 5.0) * b.occ; bk = b.hide(rgb(8, 8, 8), rgb(34, 30, 26), rgb(80, 72, 60), 5.0) * b.occ; gr = b.hide(rgb(4, 50, 40), rgb(30, 124, 92), rgb(90, 196, 150)) * b.occ
        w = b.ax + 0.03 * np.sin(b.z * 14); body = np.where((w > 0.1) & (w < 0.17), bk, am); body = np.where(np.sin(b.z * 19 + b.ax * 30) > 0.72, bk, body); body = mix(body, gr, gauss(b.x, 0.035) * gauss(b.z - CH.z - 0.1, 0.05) * (b.front > 0)); body = np.where(b.ax > 0.24, sk, body); body = np.where(b.z > HD.z + 0.05, sk, np.where(b.z > HD.z - 0.05, bk, body))
        a = np.arctan2(b.x, -b.y); q = np.mod(a / 0.9 + 0.5 + 0.1 * np.sin(b.z * 6), 1) - 0.5; skt = mix(rs, bk, ss(0.3, 0.36, np.abs(q))); skt = mix(skt, gr, ss(0.05, 0.025, np.abs(np.abs(q) - 0.31))); skt = mix(skt, am, ss(0.05, 0.025, np.abs(np.abs(q) - 0.24)) * 0.8); skt = mix(skt, gr, (b.z < 0.55) * ss(0.12, 0.06, np.abs(np.sin(b.z * 16) * 0.16 - q)) * 0.8)
        return b.layer(body, ((LEGS, bk), (HEAD, facepaint(b, m, sk, SK[0] * 0.5, rgb(170, 60, 50))), (HAIR, b.fur(rgb(90, 24, 12), rgb(186, 78, 40), rgb(240, 146, 88))), (CLOTH, skt), (LEATHER, mix(bk, gr, ss(0.55, 0.62, b.noise(7.0, 2, 3)) * 0.7)), (METAL, b.metal(rgb(120, 66, 14), rgb(250, 190, 70))), (FUR, b.hide(rgb(14, 14, 18), rgb(54, 52, 60), rgb(104, 102, 112)) * b.occ), (BONE, mix(b.metal(rgb(110, 92, 66), rgb(246, 236, 210)), rgb(120, 70, 30), ss(0.2, 0.05, b.g) * 0.4)), (MOUTH, bk), (GLOW, mix(rgb(20, 120, 20), rgb(170, 250, 90), b.up * 0.5 + 0.5)), (EYE, rgb(60, 110, 70) * one(b))))
    m.paint(FORM, paint, glow=[GLOW], strength=0.35)


@form
def noth():
    m = Hero(KK, OUT, 'Noth', 'knight', dye=dict(hair=(rgb(120, 116, 130), rgb(240, 236, 244))), keep=(HAIR,)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.15, at=(0, -0.04, 0.2), brow=0.75, jaw=1.2, eye=(0.018, 0.009, 0.011), nose=1.1); hp = m.hp; mane(m, 0.52, 0.075, n=12, a0=1.0, cap=(0.144, 0.158, 0.148)); wide_sleeves(m, r=0.15)
    for s, x in SIDES:
        m.ball(hp(0.135 * s, 0.0, 0.0), (0.02, 0.035, 0.05), HEAD, 'head'); [tg(hp((0.1 - 0.02 * k) * s, -0.075 - 0.03 * k, -0.02), (0.1 * s, -0.3, -1), 0.62, 0.05, HAIR, part=m.hair, bend=V((0, 0.3, -1)), bendk=0.3, rings=8, flat=0.7, profile=lambda t: 1 - 0.5 * t ** 2) for k in range(2)]; p = hp(0.09 * s, -0.14, -0.33); ring(m.bits, p, V((0.1 * s, -0.1, -1)), 0.045, 0.05, 0.018, TRIM, 'head', sides=9)
        [m.shell(s, x, (0.03 + 0.1 * i, 0, 0.05 - 0.05 * i), (0.17, 0.2, 0.085), CLOTH if i else PLATE, 0.3 + 0.3 * i, 0.6) for i in range(2)]; u = bh(f'upperarm.{x}'); skullat(m, u + V((0.1 * s, -0.11, 0.16)), 0.065, f'upperarm.{x}', d=(0.5 * s, -1, 0.2)); ring(m.bits, u + V((0.04 * s, 0, 0.05)), V((1 * s, 0, 0.6)), 0.18, 0.03, 0.02, TRIM, f'upperarm.{x}', sides=14)
    m.skirt(HP.z + 0.16, 0.05, 0.24, 0.56, CLOTH, wave=0.05, folds=7, legs=0.7, n=30, rows=8, flare=1.25); m.belt(0.17, 0.1, TRIM, th=0.03); f = m.front(0, HP.z + 0.18) or HP; m.ball(f + V((0, -0.035, 0)), (0.09, 0.025, 0.045), PLATE, 'hips', g=0.9); shoes(m); K.lathe(m.bits, HD + V((0, 0.0, -0.05)), V((0, -0.12, 1)), [(0, 0.19), (0.07, 0.15), (0.08, 0.13)], TRIM, 'chest', sides=16); f = m.front(0, CH.z + 0.05) or CH; skullat(m, f + V((0, -0.02, 0)), 0.06, 'chest')
    def paint(b):
        S = (rgb(110, 74, 84), rgb(204, 162, 164), rgb(240, 208, 204)); sk = b.hide(*S, 6.0) * b.occ; bk = b.hide(rgb(8, 6, 14), rgb(34, 28, 44), rgb(78, 68, 96), 5.0) * b.occ; vi = b.hide(rgb(44, 6, 84), rgb(116, 30, 172), rgb(186, 96, 232), 4.0) * b.occ; gd = b.metal(rgb(110, 72, 48), rgb(240, 204, 160)); fr = b.front > 0.02
        e = 0.045 + 0.25 * np.clip(b.z - SP.z, 0, 1); body = np.where((b.ax < e) & fr, vi, bk); body = mix(body, gd, ss(0.022, 0.012, np.abs(b.ax - e - 0.015)) * fr); body = np.where(b.z > HD.z + 0.02, sk, body); body = np.where(b.ax > abs(bh('hand.l').x) - 0.02, sk, body)
        a = np.arctan2(b.ax, -b.y); t = np.clip((HP.z + 0.1 - b.z) / HP.z, 0, 1); saw = np.abs(np.mod(b.z * 3.1, 1) - 0.5) * 2; w = 0.3 + 0.4 * t + 0.22 * saw * t; w = np.where(b.z < 0.2, 9, w); pn = mix(vi, rgb(24, 40, 150) * b.occ, ss(0.7, 0.3, b.z) * 0.9); pn = np.where(b.z < 0.12, bk, pn); skt = np.where((a < w) & fr, pn, bk); skt = mix(skt, gd, ss(0.1, 0.06, np.abs(a - w - 0.07)) * fr * (b.z > 0.12)); skt = mix(skt, gd, ss(0.03, 0.02, np.abs(b.z - 0.12)))
        y0 = 0.56; q = np.sqrt((b.x / 0.13) ** 2 + ((b.z - y0) / 0.16) ** 2); sku = ss(1.0, 0.92, q) * fr; hol = np.maximum(ss(1, 0.8, np.sqrt(((b.ax - 0.055) / 0.036) ** 2 + ((b.z - y0 - 0.0) / 0.04) ** 2)), ss(1, 0.7, np.sqrt((b.x / 0.02) ** 2 + ((b.z - y0 + 0.07) / 0.03) ** 2))); skt = mix(skt, rgb(176, 160, 226) * b.occ, sku * 0.95); skt = mix(skt, rgb(24, 10, 60), hol * fr)
        return b.layer(body, ((LEGS, bk), (HEAD, facepaint(b, m, sk, rgb(70, 30, 50), rgb(130, 80, 90))), (HAIR, b.fur(rgb(120, 116, 130), rgb(206, 202, 212), rgb(252, 250, 255))), (CLOTH, np.where(b.z > HP.z + 0.3, bk, skt)), (PLATE, vi), (TRIM, gd), (LEATHER, b.hide(rgb(70, 24, 10), rgb(168, 76, 34), rgb(220, 130, 70)) * b.occ), (BONE, b.horn(rgb(130, 112, 110), rgb(212, 196, 188), rgb(250, 242, 232))), (MOUTH, bk * 0.6), (EYE, rgb(200, 190, 220) * one(b))))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def heigan():
    m = Hero(KK, OUT, 'Heigan', 'knight', 'deathless', dye=dict(skin=(rgb(96, 86, 96), rgb(222, 208, 200)), hair=(rgb(60, 56, 60), rgb(150, 140, 140)))); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.05, at=(0, -0.05, 0.18), brow=0.7, jaw=1.1, eye=(0.02, 0.009, 0.012)); hp = m.hp; beard(m, 0.95, 0.075, wide=1.1, rows=4)
    # the hood: a beast's skull, its horns swept out and up, red wings of cloth standing behind
    m.ball(hp(0, 0.03, 0.1), (0.17, 0.18, 0.15), BONE, 'head', g=0.6, seg=16, rings=10); m.ball(hp(0, -0.11, 0.12), (0.1, 0.1, 0.075), BONE, 'head', rot((1, 0, 0), 0.5), 0.8); [m.ball(hp(0.065 * s, -0.155, 0.115), (0.034, 0.024, 0.026), MOUTH, 'head', g=0) for s in (1, -1)]; tg(hp(0, -0.17, 0.09), (0, -0.4, -1), 0.12, 0.045, BONE, rings=4)
    for s, x in SIDES:
        hornat(m, [hp(0.1 * s, 0.0, 0.14), hp(0.24 * s, -0.02, 0.17), hp(0.32 * s, -0.03, 0.27), hp(0.27 * s, -0.04, 0.42)], 0.06); tg(hp(0.05 * s, 0.1, 0.1), (0.35 * s, 0.35, 1), 0.36, 0.13, FIN, flat=0.3, rings=6); tg(hp(0.12 * s, 0.08, -0.05), (0.25 * s, 0.25, -1), 0.34, 0.12, FIN, flat=0.35, rings=6, profile=lambda t: 1 - 0.4 * t)
        u = bh(f'upperarm.{x}')
        for i in range(3): m.shell(s, x, (0.02 + 0.09 * i, 0, 0.08 - 0.07 * i), (0.2 - 0.01 * i, 0.22 - 0.01 * i, 0.08), PLATE if i % 2 == 0 else FIN, 0.3 + 0.28 * i, 0.6, bone='chest' if i == 0 else f'upperarm.{x}')
        for i, (dx, dz, d, L) in enumerate(((-0.03, 0.17, (0.7, 0, 1), 0.3), (0.12, 0.12, (1, 0, 0.55), 0.3), (0.2, 0.02, (1, 0, 0.0), 0.24))): tg(u + V((dx * s, 0.02, dz)), (d[0] * s, 0.05, d[2]), L, 0.15, FIN, 'chest' if i == 0 else f'upperarm.{x}', flat=0.25, rings=6, bend=V((0, 0, 1)), bendk=0.35, profile=lambda t: 1 - t ** 1.8)
        m.cuff(f'upperarm.{x}', 0.35, 1.0, 0.04, 0.09, PLATE, sides=15); m.cuff(f'lowerarm.{x}', 0.0, 0.7, 0.03, 0.06, FIN, sides=15); m.cuff(f'lowerarm.{x}', 0.55, 1.05, 0.05, 0.1, PLATE, sides=15)
    # three tiers of skirt, each longer, over the last
    for i, (z0, z1, r0, r1) in enumerate(((HP.z + 0.1, 0.06, 0.26, 0.44), (HP.z + 0.13, HP.z * 0.42, 0.27, 0.42), (HP.z + 0.16, HP.z * 0.72, 0.28, 0.4))): m.skirt(z0, z1, r0, r1, CLOTH, wave=0.05, folds=6, legs=0.7, gap=0.36 if i else 0.0, name=f'skirt{i}', rows=6 - i)
    f = m.front(0, HP.z + 0.18) or HP; Y = lambda z: -0.31 - 0.13 * (1 - z / HP.z); N.panel(m.bits, [V((0, Y(z) - 0.012, z)) for z in np.linspace(HP.z + 0.1, 0.12, 7)], 0.17, 0.016, CLOTH + 15, 'hips', taper=-0.25); m.belt(0.17, 0.1, PLATE, th=0.035)
    for k, z in enumerate((HP.z * 0.76, HP.z * 0.48, HP.z * 0.2)): skullat(m, V((0, Y(z) - 0.05, z)), 0.075 + 0.012 * k, 'hips'); top = HP.z + 0.05 if k == 0 else HP.z * (1.04 - 0.28 * k); [links(m, [V((0.17 * s, Y(top) + 0.03, top)), V((0.13 * s, Y(z) - 0.03, z + 0.13)), V((0.04 * s, Y(z) - 0.06, z + 0.03))], 'hips', 0.028) for s in (1, -1)]
    h = bt('hand.r'); rock(m, h + V((-0.07, 0, -0.02)), 0.12, 'hand.r', GLOW, n=7, seed=3); shoes(m)
    PAL = {'violet': ((18, 8, 72), (62, 30, 156), (122, 88, 220), (120, 14, 8), (190, 36, 18), (246, 150, 34), (216, 214, 216)), 'gothik': ((4, 14, 62), (22, 56, 172), (76, 124, 236), (8, 8, 14), (32, 32, 44), (170, 186, 214), (222, 188, 112))}
    def paint(b, C=PAL['violet']):
        D, M, L, R0, R1, TR, HR = (rgb(*c) for c in C); go = C is PAL['gothik']; vi = b.hide(D, M, L, 4.0) * b.occ; rd = b.hide(R0 * 0.6, R1 * 0.8, R1 * 1.35, 4.0) * b.occ; tr = b.metal(TR * 0.5, TR); sk = b.hide(rgb(96, 86, 96), rgb(176, 160, 160), rgb(222, 208, 200)) * b.occ
        body = np.where(b.ax > 0.3, rd, vi); body = np.where(b.ax > abs(bh('hand.l').x) - 0.02, sk, body); skt = mix(vi, tr, ss(0.12, 0.05, b.g)); skt = np.where(b.z < HP.z * 0.42, mix(rd, tr, ss(0.025, 0.012, np.abs(b.z - 0.1))), skt); shell = mix(vi, tr, ss(0.75, 0.95, 1 - b.g) * 0.8); fin = mix(rd, tr, ss(0.5, 0.95, b.g))
        return b.layer(body, ((LEGS, rd), (HEAD, facepaint(b, m, sk, rgb(40, 30, 50), rgb(110, 80, 90))), (HAIR, b.fur(HR * 0.55, HR, np.minimum(HR * 1.2, 1))), (CLOTH, skt), (CLOTH + 15, mix(b.hide(D * 0.5, D, M, 5.0) * b.occ, tr, ss(0.8, 0.95, np.abs(b.x) / 0.16) * 0.0)), (PLATE, shell), (FIN, fin), (BONE, b.horn(rgb(132, 118, 104), rgb(218, 206, 190), rgb(252, 246, 234))), (CLAW, b.horn(rgb(30, 28, 34), rgb(92, 88, 100), rgb(170, 166, 176), 60)), (METAL, b.metal(rgb(90, 80, 70), rgb(220, 206, 186))), (MOUTH, rgb(26, 14, 24) * one(b)), (LEATHER, rd), (GLOW, mix(rgb(90, 200, 20), rgb(220, 255, 100), b.g) if not go else mix(rgb(40, 70, 160), rgb(190, 220, 255), b.g)), (EYE, rgb(170, 220, 255) * one(b))))
    def every(b): K.save_tex(paint(b, PAL['gothik']), f'{OUT}/{FORM}-gothik_texture.png'); return paint(b)
    m.paint(FORM, every, glow=[EYE, GLOW], strength=0.45)


@form
def razuvious():
    m = Hero(KK, OUT, 'Razuvious', 'knight', dye=dict(hair=(rgb(40, 20, 12), rgb(168, 110, 76))), pad=0.72); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.15, at=(0, -0.05, 0.2), brow=0.8, jaw=1.35, eye=(0.018, 0.009, 0.011), nose=1.1); hp = m.hp; m.ball(hp(0, 0.03, 0.085), (0.168, 0.18, 0.17), HAIR, 'head', g=0.3, seg=16, rings=10); beard(m, 0.09, 0.042, rows=2)
    for i in range(4):
        for k in range(6): u = (k - 2.5) / 2.5; tg(hp(0.085 * u, -0.09 + 0.055 * i, 0.16 + 0.02 * (i in (1, 2))), (0.55 * u, -0.45 + 0.3 * i, 1), 0.14, 0.045, HAIR, part=m.hair, rings=4)
    for s, x in SIDES:
        m.ball(hp(0.135 * s, 0.0, 0.0), (0.02, 0.035, 0.05), HEAD, 'head'); u = bh(f'upperarm.{x}')
        # the great shoulders: a broad wing of plate from the neck out past the arm, a second under it, points at the hem; the collar behind
        P = lambda a, r, z: u + V((s * (r * math.cos(a) - 0.12), r * math.sin(a) * 0.95, z))
        for lay, (R_, z, dz) in enumerate(((0.52, 0.17, 0.2), (0.4, 0.02, 0.12))):
            vs, gs, fs = [], [], []; n = 9
            for i in range(n):
                a = -1.75 + 3.5 * i / (n - 1); e = R_ * (1.0 + 0.16 * (i % 2)); vs += [P(a, 0.06, z + dz), P(a, e * 0.6, z + dz * 0.72), P(a, e, z - 0.02 + 0.05 * (i % 2)), P(a, e * 0.97, z - 0.07 + 0.05 * (i % 2)), P(a, 0.1, z)]; gs += [0.9, 0.4, 1.0, 0.6, 0.1]
            for i in range(n - 1): fs += [((i * 5 + j), (i * 5 + (j + 1) % 5), (i * 5 + 5 + (j + 1) % 5), (i * 5 + 5 + j))[::-s] for j in range(5)]
            m.bits.add(vs, fs + [(0, 1, 2, 3, 4)[::s], tuple(5 * n - 5 + j for j in range(5))[::-s]], PLATE, gs, 'chest' if lay == 0 else f'upperarm.{x}')
        for k in range(3): tg(u + V((-0.12 * s - 0.09 * k * s, 0.12 + 0.02 * k, 0.2)), (0.45 * s - 0.2 * k * s, 0.35, 1), 0.46 - 0.05 * k, 0.17, PLATE, 'chest', flat=0.25, rings=6, profile=lambda t: 1 - 0.95 * t ** 2.2)
        m.cuff(f'lowerarm.{x}', 0.1, 0.95, 0.075, 0.03, PLATE, th=0.04, sides=12); [tg(m.on(f'lowerarm.{x}', 0.15)[0] + V((0, 0.1 * k, 0.1)), (-0.9 * s, 0.4 * k, 0.6), 0.2, 0.07, PLATE, f'lowerarm.{x}', flat=0.5, rings=4) for k in (-1, 0, 1)]; h = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.45); m.ball(h + V((0, 0, 0.03)), (0.13, 0.13, 0.09), PLATE, f'hand.{x}', g=0.6)
        m.cuff(f'lowerleg.{x}', 0.1, 0.98, 0.07, 0.04, PLATE, th=0.04, sides=12); K_ = bh(f'lowerleg.{x}'); [tg(K_ + V((0.09 * k, -0.12, -0.06)), (0.35 * k, -0.35, 1), 0.24 - 0.05 * abs(k), 0.09, PLATE, f'lowerleg.{x}', flat=0.5, rings=4) for k in (-1, 0, 1)]; f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.12, 0.09), (0.13, 0.27, 0.11), PLATE, f'toes.{x}', g=0.6)
        for k in range(3): loc, q = m.at(s * (0.55 + 0.75 * k), HP.z + 0.06, m.wtree); loc and tg(loc, (q.x * 0.35, q.y * 0.35, -1), 0.3, 0.14, PLATE, f'upperleg.{x}', flat=0.25, rings=5, profile=lambda t: 1 - t ** 3)
    m.belt(0.1, 0.11, TRIM, th=0.035); f = m.front(0, HP.z + 0.1); m.ball(f + V((0, -0.05, 0)), (0.08, 0.03, 0.06), PLATE, 'hips', g=0.9); f = m.front(0, CH.z); tg(f + V((0, 0.02, 0.18)), (0, -0.12, -1), 0.34, 0.12, TRIM, 'chest', flat=0.3, rings=6, profile=lambda t: 0.4 + 1.2 * t if t < 0.4 else 0.88 - 1.4 * (t - 0.4))
    # the runed blade: dark, toothed down one edge, claws of red gilt for a guard
    hl = m.staff(-0.24, 0.12, 0.026, LEATHER); m.blade(hl, [(-0.05, 0.06, 0.12), (-0.09, 0.09, 0.24), (-0.07, 0.14, 0.4), (-0.08, 0.07, 0.42), (-0.08, 0.15, 0.68), (-0.08, 0.07, 0.7), (-0.08, 0.15, 0.96), (-0.07, 0.07, 0.98), (-0.05, 0.12, 1.2), (0.08, 0.09, 1.45)], METAL, th=0.024); d = hl(0, 1, 0) - hl(0, 0, 0)
    for q in (1, -1): [tg(hl(0.04 * q, 0.12 + 0.06 * k, 0), (hl(q, 0.5 - k, 0) - hl(0, 0, 0)), 0.2 - 0.04 * k, 0.04, FIN, 'hand.r', bend=d, bendk=0.8, rings=5) for k in range(2)]
    SK = (rgb(120, 70, 54), rgb(210, 150, 122), rgb(244, 196, 166))
    def paint(b):
        sk = b.hide(*SK, 6.0) * b.occ; t = b.metal(rgb(4, 66, 92), rgb(60, 196, 214)); vein = ss(0.05, 0.015, np.abs(0.5 + 0.5 * np.sin(b.noise(3.2, 2, 3) * 26) - 0.5)); arm = mix(t, rgb(4, 40, 74) * b.occ, vein * 0.75); arm = mix(arm, rgb(206, 252, 250), ss(0.72, 0.98, b.g) * 0.75); base = mix(b.metal(rgb(6, 60, 96), rgb(48, 160, 190)), rgb(170, 240, 240), vein * 0.7)
        body = np.where(b.z > HD.z + 0.06, sk, base); return b.layer(body, ((LEGS, base), (HEAD, facepaint(b, m, sk, SK[0] * 0.5, rgb(150, 80, 70))), (HAIR, b.fur(rgb(40, 20, 12), rgb(106, 62, 40), rgb(168, 112, 76))), (PLATE, arm), (TRIM, b.metal(rgb(70, 150, 160), rgb(214, 252, 250))), (LEATHER, rgb(40, 24, 26) * one(b)), (FIN, b.metal(rgb(96, 24, 16), rgb(232, 122, 70))), (METAL, mix(b.metal(rgb(24, 26, 32), rgb(120, 126, 140)), rgb(236, 120, 90), ss(0.55, 0.7, np.sin(b.z * 40)) * ss(0.3, 0.1, b.g) * 0.7)), (EYE, rgb(170, 230, 255) * one(b))))
    m.paint(FORM, paint, strength=0.4)


@form
def kelthuzad():
    m = Man(KK, OUT, 'Kelthuzad', leg=3.4, sh=0.32, arm=1.55, w=0.3, ak=0.25, lk=0.22, hk=0.3, fk=0.3, toes=0, waist=0.8, bend={'chest': 6, 'head': -4}, body_ratio=0.1); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    bones(m, ribs=6, k=1.15); fingers(m, 0.42, 1.45); skullhead(m, (0, -0.1, 0.16), 1.5, 0.035); hp = m.hp; m.eyes(0.052, 0.025, (0.026, 0.02, 0.024), 0)
    # the jaw's long plate and side tusks; four horns; the fan: a tall gilt shield behind his head, a dark lattice in it
    tg(hp(0, -0.1, -0.17), (0, -0.2, -1), 0.24, 0.075, TRIM, flat=0.6, rings=6, profile=lambda t: 0.8 + 0.9 * t - 1.5 * t ** 2)
    for s in (1, -1): hornat(m, [hp(0.09 * s, 0.0, 0.13), hp(0.24 * s, -0.04, 0.17), hp(0.3 * s, -0.06, 0.33), hp(0.23 * s, -0.08, 0.5)], 0.075); hornat(m, [hp(0.09 * s, -0.02, -0.07), hp(0.22 * s, -0.07, -0.12), hp(0.32 * s, -0.12, -0.06), hp(0.35 * s, -0.14, 0.08)], 0.05); tg(hp(0.04 * s, -0.06, 0.18), (0.15 * s, -0.1, 1), 0.2, 0.05, TRIM, rings=5)
    c = hp(0, 0.16, 0.36); out = [(0.0, 0.62), (0.2, 0.57), (0.36, 0.42), (0.42, 0.2), (0.38, -0.05), (0.26, -0.28), (0.12, -0.42)]; O_ = [c + V((x, 0.06, z)) for x, z in out] ; full = [c + V((-x, 0.06, z)) for x, z in out[::-1]] + O_[1:]; pipe(m, [curve_(full, i / 35) for i in range(36)], lambda t: 0.062 + 0.012 * math.cos(t * 35 * math.pi), TRIM, 'head', sides=7, g=0.6)
    slab(m, sym([(x * 0.98, c.z + z * 0.98) for x, z in out]), c.y + 0.09, c.y + 0.05, PLATE, 'head', 0.97, 0.3)
    for s in (1, -1):
        for P in ([(0, -0.35), (0.09, -0.1), (0.24, 0.05), (0.27, 0.25), (0.12, 0.34), (0.06, 0.2)], [(0, -0.05), (0.07, 0.12), (0.0, 0.3), (0.1, 0.45)]): pipe(m, [curve_([c + V((x * s, 0.03, z)) for x, z in P], i / 15) for i in range(16)], lambda t: 0.022, METAL, 'head', sides=5, g=0.7)
    # the collar and shoulders: three stiff gilt blades each side, a spike off the last
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for i, (dx, dz, tilt, L, w) in enumerate(((-0.16, 0.12, 0.75, 0.5, 0.19), (-0.03, 0.08, 0.4, 0.52, 0.19), (0.05, 0.0, 0.02, 0.44, 0.17))): d = V((s, -0.05, tilt)); p = u + V((dx * s, 0.0, dz)); tg(p, d, L, w, TRIM, 'chest', flat=0.3, rings=6, bend=V((0, 0, 1)), bendk=0.3, profile=lambda t: 0.75 + 0.5 * t - 1.0 * t ** 4); tg(p + V((0, -0.035, 0.02)), d, L * 0.82, w * 0.72, PLATE, 'chest', flat=0.35, rings=6, bend=V((0, 0, 1)), bendk=0.3, profile=lambda t: 0.75 + 0.5 * t - 1.0 * t ** 4)
        tg(u + V((0.2 * s, 0, 0.28)), (0.55 * s, 0, 1), 0.5, 0.06, METAL, 'chest', rings=5); c_, d, r = m.on(f'lowerarm.{x}', 0.7); K.lathe(m.bits, bh(f'lowerarm.{x}').lerp(bh(f'hand.{x}'), 0.45), d, [(0, 0.07), (0, 0.12), (0.14, 0.11), (0.28, 0.16), (0.28, 0.1)], TRIM, f'lowerarm.{x}', sides=12); links(m, [u + V((0.02 * s, -0.12, 0.05)), V((0.24 * s, CH.y - 0.34, CH.z - 0.05)), V((0.05 * s, CH.y - 0.33, SP.z + 0.1))], 'chest', 0.05, METAL)
        links(m, [bh(f'hand.{x}') + V((-0.05 * s, 0, -0.1)), bh(f'hand.{x}') + V((-0.1 * s, -0.05, -0.35)), bh(f'hand.{x}') + V((0.02 * s, -0.04, -0.6))], f'lowerarm.{x}', 0.045, METAL)
    m.ball(CH + V((0, 0.0, -0.12)), (0.12, 0.1, 0.17), GLOW, 'chest', g=0.7)
    # the robe: a gilt girdle, a straight fall, then five stiff tails spread like a star, each ending in a gilt point and a red stone
    K.lathe(m.bits, HP + V((0, 0.03, -0.02)), V((0, 0, 1)), [(0, 0.2), (0, 0.27), (0.07, 0.25), (0.2, 0.31), (0.23, 0.27), (0.23, 0.2)], TRIM, 'hips', sides=14); [tg(HP + V((0.24 * math.sin(a), 0.03 - 0.24 * math.cos(a), 0.16)), (0.5 * math.sin(a), -0.5 * math.cos(a), 1), 0.16, 0.08, TRIM, 'hips', flat=0.5, rings=4) for a in np.linspace(0, math.tau, 9)[:-1]]
    m.skirt(HP.z + 0.05, HP.z * 0.42, 0.25, 0.3, CLOTH, wave=0.05, folds=9, legs=0.3, rows=6); N.panel(m.bits, [V((0, -0.31, HP.z + 0.0)), V((0, -0.33, HP.z - 0.3)), V((0, -0.35, HP.z - 0.62))], 0.17, 0.02, PLATE, 'hips', taper=0.1); N.panel(m.bits, [V((0, -0.325, HP.z - 0.06)), V((0, -0.355, HP.z - 0.5))], 0.05, 0.02, TRIM, 'hips')
    for i in range(5):
        a = math.tau * i / 5; q = V((math.sin(a), -math.cos(a), 0)); sd = V((math.cos(a), math.sin(a), 0)); z1 = HP.z * 0.46; Q = [q * 0.2 + V((0, 0.02, z1 + 0.1)), q * 0.3 + V((0, 0.02, z1 - 0.12)), q * 0.5 + V((0, 0.02, z1 * 0.45)), q * 0.88 + V((0, 0.02, 0.16))]; n = 9; vs, gs, fs = [], [], []
        for k in range(n): t = k / (n - 1); p = curve_(Q, t); w = 0.13 + 0.12 * t; vs += [p - sd * w, p + q * 0.02 + V((0, 0, 0.03)), p + sd * w, p - V((0, 0, 0.03)) - q * 0.02]; gs += [1 - t] * 4
        for k in range(n - 1): fs += [(k * 4 + j, k * 4 + (j + 1) % 4, k * 4 + 4 + (j + 1) % 4, k * 4 + 4 + j) for j in range(4)]
        m.bits.add(vs, fs + [(3, 2, 1, 0), tuple(4 * n - 4 + j for j in range(4))], CLOTH, gs, 'hips' if i == 0 else f"upperleg.{'l' if a < math.pi else 'r'}"); b_ = 'hips' if i == 0 else f"upperleg.{'l' if a < math.pi else 'r'}"; p = curve_(Q, 0.93); d = (Q[3] - curve_(Q, 0.85)).normalized(); up = sd.cross(d).normalized(); up = up if up.z > 0 else -up
        R = [p - d * 0.2 - sd * 0.24, p - d * 0.02, p - d * 0.2 + sd * 0.24, p + d * 0.02 + sd * 0.27, p + d * 0.3, p + d * 0.02 - sd * 0.27]; nn = len(R); m.bits.add([r + up * 0.05 for r in R] + [r - up * 0.03 for r in R], [tuple(range(nn))[::-1], tuple(range(nn, 2 * nn))] + [(j, (j + 1) % nn, nn + (j + 1) % nn, nn + j) for j in range(nn)], TRIM, [0.9] * nn + [0.2] * nn, b_); m.bits.add([p + d * 0.05 + v for v in (sd * 0.1, d * 0.12, -sd * 0.1, -d * 0.09, up * 0.12, -up * 0.02)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)], FIN, [0.3, 0.6, 0.3, 0.6, 1, 0], b_)
    links(m, [V((0.52 * math.sin(a), 0.02 - 0.5 * math.cos(a), HP.z * 0.62 - 0.08 * math.cos(a))) for a in np.linspace(0, math.tau, 17)], 'hips', 0.075, METAL)
    def paint(b):
        bn = b.horn(rgb(58, 90, 134), rgb(150, 186, 220), rgb(238, 250, 255)); gd = b.metal(rgb(66, 62, 70), rgb(206, 190, 140)); cl = b.hide(rgb(6, 14, 66), rgb(28, 58, 160), rgb(86, 130, 230), 4.0) * b.occ; cl = mix(cl, rgb(10, 20, 80), ss(0.6, 0.9, np.sin(np.arctan2(b.x, -b.y) * 18 + b.noise(2.0) * 5)) * 0.5)
        hd = sockets(b, m, bn, (8, 26, 66)); return b.layer(bn, ((LEGS, bn), (HEAD, hd), (BONE, bn), (TRIM, gd), (PLATE, b.hide(rgb(8, 12, 34), rgb(26, 38, 84), rgb(64, 84, 150)) * b.occ), (CLOTH, cl), (METAL, b.metal(rgb(50, 66, 96), rgb(170, 196, 226))), (CLAW, b.horn(rgb(24, 32, 56), rgb(80, 98, 136), rgb(170, 190, 220), 60)), (FIN, mix(rgb(110, 14, 20), rgb(255, 110, 96), b.g)), (MOUTH, rgb(90, 200, 240) * one(b)), (GLOW, mix(rgb(40, 130, 230), rgb(190, 246, 255), b.up * 0.5 + 0.5)), (EYE, rgb(170, 244, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.9)


@form
def necroknight():
    m = Man(KK, OUT, 'Necroknight', leg=2.7, sh=0.34, arm=1.4, w=0.3, ak=0.25, lk=0.25, hk=0.3, fk=0.4, toes=0, waist=0.8, wide=1.35, bend={'chest': 5, 'head': -5}, body_ratio=0.1); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    bones(m, ribs=6, k=1.1); fingers(m, 0.2, 1.0); skullhead(m, (0, -0.06, 0.18), 1.35, 0.01); hp = m.hp; m.eyes(0.052, 0.025, (0.022, 0.018, 0.02), 0)
    for k in range(5): a = math.tau * k / 5; tg(hp(0.06 * math.sin(a), 0.05 - 0.07 * math.cos(a), 0.17), (0.2 * math.sin(a), 0.35, 1), 0.26 + 0.08 * (k % 2), 0.06, GLOW, rings=6, bend=V((math.sin(a * 3), 0.4, 0)), bendk=0.5)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); [m.shell(s, x, (0.0 + 0.12 * i, 0, 0.12 - 0.05 * i), (0.22, 0.25, 0.12), PLATE, 0.2 + 0.35 * i, 0.6, bone='chest' if i == 0 else f'upperarm.{x}') for i in range(2)]
        for (dx, dy, dz), d, L in (((-0.08, 0.05, 0.25), (-0.1, 0.2, 1), 0.34), ((0.05, 0.0, 0.25), (0.4, 0, 1), 0.38), ((0.16, 0.0, 0.18), (0.9, 0, 0.8), 0.36), ((0.24, 0.0, 0.06), (1, 0, 0.15), 0.3), ((0.12, 0.17, 0.15), (0.6, 0.8, 0.5), 0.28), ((0.12, -0.17, 0.12), (0.6, -0.7, 0.4), 0.24)): tg(u + V((dx * s, dy, dz)), (d[0] * s, d[1], d[2]), L, 0.085, PLATE, 'chest' if dx < 0.1 else f'upperarm.{x}', flat=0.6, rings=5, bend=V((0, 0, 1)), bendk=0.3)
        m.cuff(f'lowerarm.{x}', 0.15, 1.0, 0.1, 0.075, PLATE, th=0.04, sides=11); c, d, r = m.on(f'lowerarm.{x}', 0.2); tg(c + V((0, 0.06, 0.08)), (-0.4 * s, 0.6, 0.8), 0.24, 0.07, PLATE, f'lowerarm.{x}', flat=0.5, rings=4); m.cuff(f'lowerleg.{x}', 0.1, 0.38, 0.05, 0.06, CLOTH + 15, th=0.03, sides=11); m.cuff(f'lowerleg.{x}', 0.35, 1.0, 0.12, 0.1, PLATE, th=0.05, sides=11); f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.12, 0.1), (0.13, 0.28, 0.12), PLATE, f'toes.{x}', g=0.5); tg(bh(f'lowerleg.{x}') + V((0, -0.08, 0.0)), (0, -0.4, 1), 0.22, 0.11, PLATE, f'lowerleg.{x}', flat=0.6, rings=4)
    K.lathe(m.bits, HP + V((0, 0.03, 0.03)), V((0, 0, 1)), [(0, 0.18), (0, 0.24), (0.12, 0.23), (0.12, 0.17)], PLATE, 'hips', sides=14); skullat(m, HP + V((0, -0.23, 0.08)), 0.07, 'hips')
    for k in range(9): a = 0.35 + (math.tau - 0.7) * k / 8; L = 0.95 - 0.22 * abs(math.cos(a * 2.3)); tg(HP + V((0.21 * math.sin(a), 0.03 - 0.21 * math.cos(a), 0.05)), (0.2 * math.sin(a), 0.1 - 0.2 * math.cos(a), -1), L, 0.11, CLOTH, 'hips' if abs(math.sin(a)) < 0.6 else f"upperleg.{'l' if math.sin(a) > 0 else 'r'}", flat=0.2, rings=6, profile=lambda t: 0.8 + 0.4 * t - 0.6 * t ** 4 - 0.12 * math.sin(t * 20))
    hl = m.staff(-0.2, 0.1, 0.024, PLATE); m.blade(hl, [(-0.06, 0.06, 0.12), (-0.09, 0.09, 0.2), (-0.085, 0.1, 0.7), (-0.02, 0.1, 1.0), (0.07, 0.09, 1.12)], GLOW + 11, th=0.022); d = hl(0, 1, 0) - hl(0, 0, 0); [tg(hl(0.03 * q, 0.1, 0), hl(q, 0.5 * k, 0) - hl(0, 0, 0), 0.2, 0.05, GLOW + 11, 'hand.r', bend=d, bendk=0.7, rings=5) for q in (1, -1) for k in (0, 1)]
    def paint(b):
        bn = b.horn(rgb(92, 82, 62), rgb(190, 178, 142), rgb(240, 232, 204)); pl = b.metal(rgb(10, 16, 34), rgb(62, 78, 116)); pl = mix(pl, rgb(120, 142, 180), ss(0.75, 1, b.g) * 0.6); w = ss(0.06, 0.02, np.abs(0.5 + 0.5 * np.sin(b.noise(3.5, 2, 8) * 24) - 0.5)); pl = mix(pl, rgb(96, 118, 160), w * 0.4)
        ice = mix(rgb(120, 170, 255), rgb(240, 250, 255), b.g); return b.layer(bn, ((LEGS, bn), (HEAD, sockets(b, m, bn)), (BONE, bn), (PLATE, pl), (CLOTH, b.hide(rgb(16, 8, 46), rgb(64, 42, 122), rgb(112, 88, 176)) * b.occ), (CLOTH + 15, b.hide(rgb(90, 74, 62), rgb(176, 154, 132), rgb(226, 208, 186)) * b.occ), (GLOW, mix(rgb(20, 120, 150), rgb(130, 250, 230), b.g)), (GLOW + 11, ice * one(b)), (MOUTH, rgb(20, 14, 18) * one(b)), (EYE, rgb(130, 250, 235) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW, GLOW + 11], strength=0.6)


@form
def dkcaptain():
    m = Man(KK, OUT, 'Dkcaptain', leg=2.0, sh=0.5, arm=1.6, w=1.3, ak=1.2, lk=1.1, hk=1.55, fk=1.25, digi=0.5, toes=0, waist=1.05, wide=1.7, fingers=2, hump=1.1, spine=1.1, bend={'spine': 6, 'chest': 12, 'head': -14}, body_ratio=0.07); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0.0, 0.03, 0.15, 1.0, 1.1, 1.0); hb(0, -0.15, -0.05, 0.1, 1.05, 1.3, 0.95); hb(0, -0.24, -0.08, 0.075, 1.2, 0.9, 0.9)
    m.head((0, -0.34, 0.27), sculpt, 1.42, ratio=0.16); hp = m.hp; m.eyes(0.075, 0.035, (0.03, 0.02, 0.018), -0.4)
    # the helm: a crowned cap, a visor's bars down over the muzzle, short thick horns out of it, a tall spike and two lesser
    m.ball(hp(0, 0.02, 0.09), (0.24, 0.25, 0.19), PLATE, 'head', g=0.6, seg=16, rings=10); ring(m.bits, hp(0, 0.0, 0.07), V((0, 0.25, 1)), 0.225, 0.075, 0.035, TRIM, 'head', sides=18)
    for x_, L in ((0, 0.52), (0.08, 0.34), (-0.08, 0.34), (0.145, 0.24), (-0.145, 0.24)): tg(hp(x_, -0.09 + abs(x_) * 0.7, 0.15), (x_ * 1.6, 0.05, 1), L, 0.07, TRIM, flat=0.5, rings=5)
    for q in (-1, 0, 1): pipe(m, [hp(0.075 * q, -0.15, 0.09), hp(0.085 * q, -0.24, 0.0), hp(0.08 * q, -0.32, -0.08), hp(0.05 * q, -0.3, -0.2)], lambda t: 0.033, TRIM, 'head', sides=5, flat=0.7)
    pipe(m, [hp(0.12 * math.sin(a), -0.1 - 0.2 * math.cos(a), -0.12) for a in np.linspace(-1.5, 1.5, 9)], lambda t: 0.03, TRIM, 'head', sides=5)
    for s, x in SIDES:
        hornat(m, [hp(0.14 * s, 0.0, 0.05), hp(0.3 * s, -0.04, 0.06), hp(0.38 * s, -0.1, 0.16), hp(0.36 * s, -0.16, 0.28)], 0.075); u = bh(f'upperarm.{x}')
        # the pauldrons: broad flat steps out past the arms, trimmed, tall square spikes standing on them, skulls at the front corners
        for i, (dx, dz, wx, wy) in enumerate(((-0.1, 0.33, 0.3, 0.4), (0.14, 0.24, 0.3, 0.42), (0.36, 0.12, 0.24, 0.38))):
            b_ = 'chest' if i < 1 else f'upperarm.{x}'; c = u + V((dx * s, 0, dz)); q = rot((0, 1, 0), s * (0.12 + 0.2 * i)); 
            for pid, k, h0, h1 in ((TRIM, 1.0, -0.06, 0.03), (PLATE, 0.86, 0.02, 0.09)): vs = [c + q @ V((sx * wx * k * kk, sy * wy * k * kk, z)) for z, kk in ((h0, 0.96), (h1, 1.0 if pid == TRIM else 0.8)) for sx, sy in ((-1, -0.75), (-0.6, -1), (0.6, -1), (1, -0.6), (1, 0.6), (0.6, 1), (-0.6, 1), (-1, 0.75))]; m.bits.add(vs, [tuple(range(8))[::-1], tuple(range(8, 16))] + [(j, (j + 1) % 8, 8 + (j + 1) % 8, 8 + j) for j in range(8)], pid, [0.3] * 8 + [0.9] * 8, b_)
        for dx, dy, L, w in ((-0.02, -0.12, 0.66, 0.085), (0.02, 0.18, 0.56, 0.08), (0.28, -0.05, 0.42, 0.075)): tg(u + V((dx * s, dy, 0.38 - 0.3 * max(0, dx))), (0.12 * s + dx * s, 0.05, 1), L, w, TRIM, 'chest' if dx < 0.1 else f'upperarm.{x}', sides=4, rings=4, profile=lambda t: 1 - 0.35 * t if t < 0.75 else 0.74 * (1 - (t - 0.75) / 0.25))
        skullat(m, u + V((0.06 * s, -0.4, 0.2)), 0.095, 'chest'); m.cuff(f'lowerarm.{x}', 0.05, 1.0, 0.09, 0.07, PLATE, th=0.05, sides=12); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.07, 0.07, 0.035, TRIM, f'lowerarm.{x}', sides=12) for t in (0.08, 0.95)]; h = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.5); m.ball(h + V((0, 0, 0.04)), (0.19, 0.19, 0.12), PLATE, f'hand.{x}', g=0.5)
        m.cuff(f'upperleg.{x}', 0.35, 1.0, 0.05, 0.08, PLATE, th=0.05, sides=13); ring(m.bits, *m.on(f'upperleg.{x}', 0.97)[:2], m.on(f'upperleg.{x}', 0.97)[2] + 0.07, 0.07, 0.035, TRIM, f'upperleg.{x}', sides=13); f = bh(f'foot.{x}'); [m.tg(V((f.x + 0.19 * math.sin(a), f.y + 0.02 - 0.19 * math.cos(a), 0.42)), (0.35 * math.sin(a), -0.35 * math.cos(a), -1), 0.38, 0.12, FUR, f'foot.{x}', part=m.hair, flat=0.6, rings=5) for a in np.linspace(0, math.tau, 12)[:-1]]; [m.ball((f.x + 0.085 * t, f.y - 0.18, 0.1), (0.1, 0.19, 0.12), CLAW, f'toes.{x}', g=0.5) for t in (1, -1)]
        for k in range(2): loc, q = m.at(s * (0.75 + 0.9 * k), HP.z + 0.05, m.wtree); loc and tg(loc, (q.x * 0.4, q.y * 0.4, -1), 0.42, 0.21, PLATE, f'upperleg.{x}', flat=0.25, rings=5, profile=lambda t: 1 - t ** 4)
    f = m.front(0, CH.z) or CH; m.ball(V((0, f.y + 0.16, CH.z + 0.05)), (0.42, 0.26, 0.34), PLATE, 'chest', g=0.6, seg=18, rings=12); [pipe(m, [V((0.38 * s, f.y + 0.05, CH.z + 0.28)), V((0.16 * s, f.y - 0.09, CH.z + 0.1)), V((0, f.y - 0.1, CH.z - 0.12))], lambda t: 0.035, TRIM, 'chest', sides=5) for s in (1, -1)]; m.belt(0.12, 0.2, PLATE, th=0.06); [m.belt(z, 0.045, TRIM, th=0.08) for z in (0.03, 0.22)]
    f = m.front(0, HP.z + 0.12) or HP; m.ball(f + V((0, -0.06, 0.02)), (0.17, 0.05, 0.17), TRIM, 'hips', g=0.7, seg=14); skullat(m, f + V((0, -0.13, 0.03)), 0.085, 'hips'); N.panel(m.bits, [f + V((0, -0.07, -0.1)), f + V((0, -0.12, -0.35)), f + V((0, -0.1, -0.62))], 0.17, 0.03, PLATE, 'hips', taper=0.35)
    hl = m.staff(-0.3, 0.14, 0.035, LEATHER); m.blade(hl, [(-0.17, 0.17, 0.14), (-0.1, 0.1, 0.24), (-0.09, 0.12, 0.6), (-0.13, 0.11, 0.8), (-0.09, 0.13, 1.05), (-0.09, 0.09, 1.4), (0.0, 0.03, 1.78)], METAL, th=0.035); skullat(m, hl(0, 0.18, 0), 0.075, 'hand.r')
    def paint(b):
        pl = b.metal(rgb(26, 18, 18), rgb(94, 72, 62)); pl = mix(pl, rgb(130, 60, 44) * b.occ, ss(0.6, 0.8, b.noise(3.0, 3, 4)) * 0.25); gd = b.metal(rgb(96, 62, 34), rgb(226, 178, 118)); fur = b.fur(rgb(120, 104, 92), rgb(206, 190, 172), rgb(250, 242, 230)); hide = b.fur(rgb(18, 14, 14), rgb(56, 46, 44), rgb(104, 90, 84))
        met = mix(b.metal(rgb(120, 70, 54), rgb(250, 206, 176)), rgb(110, 190, 240), ss(0.75, 0.9, np.sin(b.z * 34)) * ss(0.45, 0.3, b.g) * 0.9); return b.layer(np.where(b.ax > abs(bh('lowerarm.l').x), hide, pl), ((LEGS, np.where(b.z < 0.5, fur, hide)), (HEAD, hide), (PLATE, pl), (TRIM, gd), (FUR, fur), (BONE, b.horn(rgb(120, 96, 72), rgb(214, 190, 152), rgb(248, 234, 204))), (CLAW, b.horn(rgb(66, 54, 46), rgb(150, 132, 112), rgb(222, 206, 180), 50)), (LEATHER, hide), (METAL, met), (MOUTH, rgb(20, 12, 12) * one(b)), (EYE, rgb(110, 220, 255) * one(b))))
    m.paint(FORM, paint, strength=0.8)


@form
def bonyconstruct():
    m = Man(KK, OUT, 'Bonyconstruct', leg=2.9, sh=0.36, arm=1.7, w=0.35, ak=0.28, lk=0.28, hk=0.35, fk=0.4, toes=0, waist=0.8, wide=1.3, digi=0.6, spine=1.15, bend={'spine': 14, 'chest': 22, 'head': -30}, body_ratio=0.1); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    bones(m, ribs=4, k=1.15); skullhead(m, (0, -0.3, 0.02), 1.75, 0.07); hp = m.hp; m.eyes(0.052, 0.025, (0.026, 0.018, 0.024), 0); mane(m, 0.5, 0.07, n=12, a0=1.0, cap=(0.13, 0.15, 0.1))
    for s, x in SIDES:
        tg(hp(0.032 * s, -0.14, -0.09), (0, -0.05, -1), 0.13, 0.026, BONE, rings=4); u = bh(f'upperarm.{x}'); m.ball(u + V((0.0, 0, 0.06)), (0.15, 0.17, 0.14), BONE, 'chest', g=0.5); tg(u + V((0.02 * s, 0.02, 0.12)), (0.7 * s, 0.1, 1), 0.62, 0.095, CLAW, 'chest', flat=0.7, rings=5); tg(u + V((-0.1 * s, 0.08, 0.12)), (0.1 * s, 0.3, 1), 0.34, 0.07, BONE, 'chest', rings=4)
        # wrapped wrists and a long blade in place of each hand
        for t in (0.55, 0.72, 0.89): c = bh(f'lowerarm.{x}').lerp(bh(f'hand.{x}'), t); d = (bh(f'hand.{x}') - bh(f'lowerarm.{x}')).normalized(); ring(m.bits, c, d, 0.075, 0.12, 0.035, FUR, f'lowerarm.{x}', sides=10, bulge=0.015)
        h = bh(f'hand.{x}'); d = (bt(f'hand.{x}') - h).normalized(); m.ball(h, 0.095, BONE, f'hand.{x}'); tg(h, d, 0.95, 0.085, METAL, f'hand.{x}', flat=0.3, rings=6, profile=lambda t: 1 - 0.25 * t if t < 0.8 else 0.8 * (1 - (t - 0.8) / 0.2) + 0.02)
        f = bh(f'foot.{x}'); [pipe(m, [V((f.x, f.y + 0.03, 0.2)), V((f.x + 0.05 * k, f.y - 0.12, 0.13)), V((f.x + 0.1 * k, f.y - 0.3, 0.05)), V((f.x + 0.12 * k, f.y - 0.42, 0.02))], lambda t: 0.042 * (1 - 0.6 * t), BONE, f'foot.{x}' if False else f'toes.{x}', sides=6) for k in (-1, 0, 1)]; m.ball((f.x, f.y + 0.02, 0.12), (0.07, 0.12, 0.09), BONE, f'foot.{x}')
    skullat(m, SP + V((0, -0.16, 0.0)), 0.13, 'spine'); K.lathe(m.bits, HP + V((0, 0.03, 0.02)), V((0.1, 0, 1)), [(0, 0.17), (0, 0.21), (0.09, 0.2), (0.09, 0.15)], CLOTH, 'hips', sides=14)
    for a, L in ((0, 0.55), (0.5, 0.36), (-0.45, 0.42), (3.0, 0.5), (3.6, 0.36), (2.5, 0.4), (1.4, 0.24), (-1.4, 0.26)): tg(HP + V((0.18 * math.sin(a), 0.03 - 0.18 * math.cos(a), 0.05)), (0.2 * math.sin(a), -0.2 * math.cos(a), -1), L, 0.13, CLOTH, 'hips', flat=0.2, rings=5, profile=lambda t: 1 - 0.7 * t ** 3)
    def paint(b):
        bn = b.horn(rgb(96, 62, 24), rgb(214, 168, 96), rgb(252, 226, 164)); bn = mix(bn, rgb(120, 66, 30) * b.occ, ss(0.58, 0.75, b.noise(4.0, 3, 5)) * 0.5); return b.layer(bn, ((LEGS, bn), (HEAD, sockets(b, m, bn)), (BONE, bn), (HAIR, b.fur(rgb(84, 48, 30), rgb(160, 106, 72), rgb(214, 164, 122))), (CLAW, b.horn(rgb(150, 126, 90), rgb(232, 216, 186), rgb(255, 252, 240))), (METAL, b.metal(rgb(96, 70, 66), rgb(232, 206, 196))), (FUR, b.hide(rgb(52, 44, 44), rgb(116, 102, 100), rgb(172, 158, 150)) * b.occ), (CLOTH, b.hide(rgb(96, 40, 8), rgb(196, 104, 30), rgb(238, 164, 74)) * b.occ), (MOUTH, rgb(34, 14, 12) * one(b)), (EYE, rgb(120, 110, 255) * one(b))))
    m.paint(FORM, paint, strength=0.7)


if __name__ == '__main__': FORMS[FORM]()
