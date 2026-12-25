# Outland's men of war on KayKit's Barbarian rig (outkit.py: the body and what dresses it), so they play the Adventurers' clips:
#
#   bloodelf        the Sunfury, Firewing and Eclipsion soldier: tall and lean, long upswept ears and brows, green-lit
#                   eyes, pale gold hair, red plate edged in gold with winged shoulders, a curved sword and a tall shield.
#   bloodelfcaster  their magister: a long red and gold robe with a high collar, red hair, a crystal-bladed staff.
#   demonhunter     bare to the waist and blindfolded, dark tattoos over chest and arms, a long dark red skirt worked in
#                   gold, a pair of crescent glaives.
#   felorc          the Bonechewer and Shattered Hand: red-skinned, hunched, bone spikes through back, shoulders and arms,
#                   tusks, burning eyes, dark iron, a hooked axe.
#   felorccaster    their warlock: the same red orc in a black and purple robe and cowl of spikes, green fire in hand.
#
#   python scripts/blender/outelves.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outkit as O, elemkit as K, northkit as N
from outkit import *
from kinds import stand
from herokit import Hero
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]
one = lambda b: np.ones_like(b.pos)


def elfhead(m, hair, beard=False, blind=False, glow=True):
    def sculpt(hb):
        hb(0, 0.03, 0.05, 0.14, 0.88, 1.0, 1.05); hb(0, -0.05, -0.02, 0.105, 0.95, 0.95, 1.25); hb(0, -0.075, -0.115, 0.055, 1.0, 0.95, 0.9); hb(0, -0.13, 0.055, 0.05, 1.7, 0.7, 0.5); hb(0, -0.152, 0.0, 0.026, 0.8, 1.1, 1.9); hb(0, -0.168, -0.025, 0.019); hb(0, -0.13, -0.07, 0.026, 1.5, 0.8, 0.6)
        for s in (1, -1): hb(0.062 * s, -0.095, -0.015, 0.036, 1.1, 1, 0.9); hb(0.05 * s, -0.145, 0.026, 0.03, 1.15, 0.8, 0.75, neg=True)
    m.head((0, -0.03, 0.19), sculpt, 1.07, voxel=0.0095, ratio=0.2, smooth=2); hp, tg = m.hp, m.tg
    if not blind: m.eyes(0.05, 0.024, (0.024, 0.01, 0.013), -0.25)
    for s in (1, -1):
        tg(hp(0.115 * s, 0.0, 0.02), (1 * s, 0.35, 0.55), 0.44, 0.052, HEAD, flat=0.4, rings=8, bend=V((-0.1 * s, 0.3, 1)), bendk=0.5, profile=lambda t: 0.75 + 1.1 * t - 1.8 * t ** 2.0)
        tg(hp(0.05 * s, -0.142, 0.062), (0.9 * s, -0.15, 0.4), 0.24, 0.013, HAIR, bend=V((0.2 * s, 0.6, 0.7)), bendk=0.8, sides=5)
    if blind:
        K.lathe(m.bits, hp(0, -0.012, 0.026), V((0, 0, 1)), [(-0.045, 0.158), (-0.045, 0.186), (0.045, 0.184), (0.045, 0.156), (-0.045, 0.158)], CLOTH, 'head', sides=20); [m.ball(hp(0.05 * s, -0.168, 0.026), (0.02, 0.008, 0.013), EYE, 'head', g=1, seg=8, rings=5) for s in (1, -1)]
    m.ball(hp(0, 0.045, 0.075), (0.165, 0.18, 0.165), HAIR, 'head', g=0.3, seg=16, rings=10)
    for k in range(17):       # the hair: swept back off the brow, falling behind the ears
        a = -1.9 + 3.8 * k / 16; p = hp(0.125 * math.sin(a * 0.82), -0.02 - 0.1 * math.cos(a) + 0.03, 0.15 - 0.03 * abs(a)); tg(p, (0.35 * math.sin(a), 0.9, 0.55 - 0.3 * abs(a)), hair, 0.062, HAIR, part=m.hair, bend=V((0.05 * math.sin(a), 0.35, -1)), bendk=2.4, rings=9, flat=0.7, profile=lambda t: 1.0 - t ** 2.6)
    for k in range(9): a = -1.2 + 2.4 * k / 8; tg(hp(0.13 * math.sin(a), 0.07 + 0.05 * math.cos(a), 0.06), (0.3 * math.sin(a), 0.6, -0.5), hair * 0.95, 0.065, HAIR, part=m.hair, bend=V((0, 0.0, -1)), bendk=1.6, rings=8, flat=0.7, profile=lambda t: 1 - t ** 2.6)


def elfpaint(b, m, skin, hairc):
    sk = b.hide(*skin, 6.0) * b.occ; HC = m.HC; k = m.hs; f = ss(0.1, 0.5, b.front); hd = sk
    hd = mix(hd, skin[0] * 0.5, np.exp(-(((b.ax - 0.05 * k) / (0.036 * k)) ** 2 + ((b.z - HC.z - 0.03 * k) / (0.024 * k)) ** 2)) * f * 0.75); hd = mix(hd, rgb(150, 60, 56), np.exp(-((b.x / (0.03 * k)) ** 2 + ((b.z - HC.z + 0.07 * k) / (0.01 * k)) ** 2)) * f * 0.8)
    s = b.strands(18.0, 9, (1, 1, 0.12), 26); h = mix(mix(hairc[0], hairc[1], 0.25 + 0.75 * s), hairc[2], ss(0.55, 1.0, s) * ss(-0.2, 0.7, b.up) * 0.8) * b.occ
    return sk, hd, h
ELF = (rgb(150, 92, 74), rgb(230, 178, 146), rgb(255, 222, 194))
def gilt(b, base, z0, period, w=0.12): g = np.abs(np.mod((b.z - z0) / period, 1) - 0.5); return mix(base, rgb(238, 186, 72), ss(w, w * 0.5, g))


def bloodelf(caster):
    m = Hero(KK, OUT, 'Bloodelf', 'mage', 'bloodelf', dye=dict(hair=(rgb(110, 26, 12), rgb(246, 140, 70)))) if caster else Hero(KK, OUT, 'Bloodelf', 'knight', 'bloodelf'); tg = m.tg; CH, SP, HP, HD = m.CH, m.SP, m.HP, m.HD
    elfhead(m, 0.42 if caster else 0.36)
    if caster:
        m.skirt(HP.z + 0.16, 0.05, 0.25, 0.46, CLOTH, wave=0.05, folds=9, legs=0.5, ry=1.0, n=30, rows=9); m.belt(0.15, 0.09, METAL)
        N.panel(m.bits, [(m.front(0, HP.z + 0.12) or HP) + V((0, -0.05, 0)), HP + V((0, -0.33, -0.3)), HP + V((0, -0.4, -0.62)), V((0, -0.44, 0.12))], 0.1, 0.012, FIN, 'hips', taper=-0.3)
        for s, x in SIDES:
            m.cuff(f'upperarm.{x}', 0.1, 1.0, 0.03, 0.04, CLOTH); m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.04, 0.14, CLOTH, sides=15); c, d, r = m.on(f'lowerarm.{x}', 0.97); ring(m.bits, c, d, r + 0.11, 0.05, 0.03, METAL, f'lowerarm.{x}', sides=15)
            m.shell(s, x, (0.02, 0, 0.03), (0.15, 0.17, 0.08), CLOTH, 0.35, 0.7); [tg(bh(f'upperarm.{x}') + V((0.03 * s, 0.07 * k, 0.13)), (0.75 * s, 0.35 * k, 0.75), 0.3 - 0.05 * abs(k), 0.05, METAL, f'upperarm.{x}', flat=0.4, bend=V((0, 0, 1)), bendk=0.9) for k in (-1, 0, 1)]
        for k in range(9): a = 0.7 + (math.tau - 1.4) * k / 8; p = HD + V((0.14 * math.sin(a), -0.14 * math.cos(a) + 0.02, 0.0)); tg(p, (0.6 * math.sin(a), -0.6 * math.cos(a), 1), 0.24, 0.075, CLOTH, 'chest', flat=0.3, rings=5, profile=lambda t: 1 - t ** 3)
        hl = m.staff(-0.75, 0.95, 0.02, METAL); m.blade(hl, [(-0.03, 0.03, 0.92), (-0.13, 0.05, 1.05), (-0.1, 0.12, 1.25), (0.0, 0.14, 1.45), (0.08, 0.09, 1.66)], GLOW, th=0.025); m.blade(hl, [(-0.02, 0.09, 0.86), (0.05, 0.2, 0.95), (0.13, 0.24, 1.06), (0.2, 0.21, 1.18)], METAL, th=0.02)
    else:
        for s, x in SIDES:
            m.shell(s, x, (0.02, 0, 0.05), (0.19, 0.2, 0.12), CLOTH, 0.3, 0.7); m.shell(s, x, (0.1, 0, 0.0), (0.16, 0.18, 0.09), CLOTH, 0.75, 0.4); c = bh(f'upperarm.{x}') + V((0.02 * s, 0, 0.13)); ring(m.bits, c, V((0.35 * s, 0, 1)), 0.155, 0.03, 0.03, METAL, f'upperarm.{x}', sides=15)
            for k, L in ((-1, 0.26), (0, 0.42), (1, 0.32)): tg(c + V((0.05 * s, 0.08 * k, 0.04)), (0.75 * s, 0.25 * k + 0.15, 0.85), L, 0.065, METAL, f'upperarm.{x}', flat=0.35, bend=V((-0.1 * s, 0.2, 1)), bendk=0.9, rings=7)
            m.cuff(f'upperarm.{x}', 0.45, 1.0, 0.02, 0.03, LEATHER); m.cuff(f'lowerarm.{x}', 0.1, 0.98, 0.03, 0.065, CLOTH); c, d, r = m.on(f'lowerarm.{x}', 0.95); ring(m.bits, c, d, r + 0.05, 0.035, 0.025, METAL, f'lowerarm.{x}')
            m.cuff(f'lowerleg.{x}', -0.05, 0.95, 0.05, 0.03, CLOTH); c, d, r = m.on(f'lowerleg.{x}', 0.02); m.ball(c + V((0, -r - 0.03, 0.02)), (0.075, 0.05, 0.1), METAL, f'lowerleg.{x}', g=0.8); tg(c + V((0, -r - 0.05, 0.08)), (0, -0.25, 1), 0.16, 0.05, METAL, f'lowerleg.{x}', flat=0.4)
            for k in range(3): a = s * (0.55 + 0.6 * k); loc, q = m.at(a, HP.z + 0.06, m.wtree); loc and tg(loc - q * 0.01, (q.x * 0.45, q.y * 0.45, -1), 0.36 - 0.03 * k, 0.13, CLOTH, f'upperleg.{x}', flat=0.22, rings=5, profile=lambda t: 1 - t ** 3)
        N.panel(m.bits, [(m.front(0, HP.z + 0.08) or HP) + V((0, -0.05, 0)), HP + V((0, -0.24, -0.25)), HP + V((0, -0.23, -0.55))], 0.1, 0.012, FIN, 'hips'); m.belt(0.1, 0.07, METAL)
        z = CH.z + 0.13; f = m.front(0, z); m.ball(f + V((0, -0.0, 0)), (0.05, 0.03, 0.06), GLOW, 'chest', g=1); [tg(f + V((0.03 * s, -0.012, 0.0)), (0.9 * s, 0.25, 0.55 - 0.7 * k), 0.24, 0.045, METAL, 'chest', flat=0.3, bend=V((0, 0.8, 0.4)), bendk=0.8) for s in (1, -1) for k in (0, 1)]
        for k in range(7): a = 1.2 + (math.tau - 2.4) * k / 6; tg(HD + V((0.12 * math.sin(a), -0.12 * math.cos(a) + 0.02, 0.0)), (0.5 * math.sin(a), -0.5 * math.cos(a), 1), 0.17, 0.065, CLOTH, 'chest', flat=0.3, rings=5, profile=lambda t: 1 - t ** 3)
        hl = m.staff(-0.14, 0.12, 0.022, LEATHER); m.blade(hl, [(-0.09, 0.09, 0.1), (-0.05, 0.05, 0.14), (-0.05, 0.04, 0.35), (-0.03, 0.08, 0.62), (0.04, 0.14, 0.84), (0.17, 0.19, 1.02)], BONE, th=0.014)
        # the shield: a tall kite on the left forearm, gold-rimmed, a wing worked on it
        c, d, r = m.on('lowerarm.l', 0.7); c = c + V((0, -0.04, 0.16)); u, w = V((1, 0, 0)), V((0, 1, 0)); prof = [(0.0, 0.03), (0.17, 0.12), (0.25, 0.3), (0.24, 0.5), (0.17, 0.74), (0.0, 0.98)]
        out = [V((x, y - 0.42)) if 0 else (x, y - 0.42) for x, y in prof] + [(-x, y - 0.42) for x, y in prof[-2:0:-1]]
        for th, k, pid in ((0.0, 1.0, METAL), (0.022, 0.87, CLOTH)):
            n = len(out); vs = [c + w * x * k + u * y * k + V((0, 0, h - 0.5 * x * x)) for h in (th, th + 0.035) for x, y in out] + [c + V((0, 0, th + 0.075))]; m.bits.add(vs, [tuple(range(n))[::-1]] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [(n + i, n + (i + 1) % n, 2 * n) for i in range(n)], pid, [0.3] * n + [0.6] * n + [1.0], 'lowerarm.l')
        m.ball(c + V((0, 0, 0.1)), (0.09, 0.07, 0.03), GLOW, 'lowerarm.l', g=1); [tg(c + V((0.02 * k, 0, 0.085)), (0.5 * k, sg, 0.02), 0.19, 0.04, METAL, 'lowerarm.l', flat=0.35, bend=V((k, 0, 0)), bendk=0.8) for k in (1, -1) for sg in (1, -1)]
    H_ = (rgb(110, 26, 12), rgb(196, 62, 28), rgb(246, 140, 70)) if caster else (rgb(160, 118, 48), rgb(236, 202, 116), rgb(255, 242, 190))
    def paint(b):
        sk, hd, h = elfpaint(b, m, ELF, H_); red = b.hide(rgb(72, 8, 16), rgb(176, 28, 32), rgb(236, 84, 56), 5.0) * b.occ; gold = b.metal(rgb(150, 92, 24), rgb(255, 216, 104)); dk = b.hide(rgb(26, 14, 24), rgb(66, 40, 54), rgb(110, 76, 88)) * b.occ
        if caster:
            cl = mix(red, rgb(238, 186, 72) * b.occ, ((b.pid == CLOTH)[..., None] & (b.g < 0.07) & (b.z < 0.4)) * 1.0); torso = mix(red, gold, ss(0.02, 0.012, np.abs(b.ax - 0.05 - 0.25 * (b.z - SP.z))) * ss(0.2, 0.5, b.front)); torso = np.where(b.z > HD.z + 0.02, sk, torso); torso = np.where(b.ax > abs(bh('hand.l').x) - 0.02, sk, torso); lg = red / np.maximum(b.occ, 0.05)     # (lit as the robe is, for where a stride pushes through it)
        else:
            pl = b.metal(rgb(84, 12, 20), rgb(214, 48, 40)); cl = mix(pl, gold, ss(0.8, 0.93, b.g)); torso = np.where(b.z > CH.z - 0.1, pl, dk); torso = mix(torso, gold, N.line(b.z - CH.z + 0.1, 0.016)); torso = np.where(b.z > HD.z + 0.02, sk, torso); torso = np.where(b.ax > abs(bh('lowerarm.l').x) - 0.03, dk, torso); lg = dk
        fin = mix(b.hide(rgb(26, 14, 30), rgb(60, 36, 66), rgb(104, 76, 110)) * b.occ, gold, ss(0.062, 0.078, b.ax)) if not caster else mix(dk, gold, np.clip(ss(0.075, 0.09, b.ax) + ss(0.02, 0.01, np.abs(b.ax - 0.05 - 0.03 * np.sin(b.z * 22))), 0, 1))
        return b.layer(torso, ((LEGS, lg), (HEAD, hd), (HAIR, h), (CLOTH, cl), (METAL, gold), (LEATHER, dk), (FIN, fin), (BONE, b.metal(rgb(110, 120, 140), rgb(244, 248, 255))), (GLOW, (mix(rgb(255, 130, 40), rgb(255, 236, 150), b.g) if caster else rgb(120, 255, 130)) * one(b)), (EYE, rgb(130, 255, 120) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW])


def demonhunter():
    m = Hero(KK, OUT, 'Demonhunter', 'knight', 'bloodelf', dye=dict(skin=(rgb(104, 64, 62), rgb(228, 182, 152))), bare=True); tg = m.tg; CH, SP, HP, HD = m.CH, m.SP, m.HP, m.HD; elfhead(m, 0.55, blind=True)
    m.skirt(HP.z + 0.1, 0.06, 0.25, 0.46, CLOTH, wave=0.045, folds=8, legs=0.5, ry=1.0, n=30, rows=9); m.belt(0.1, 0.1, METAL); f = m.front(0, HP.z + 0.1) or HP; m.ball(f + V((0, -0.05, 0)), (0.07, 0.03, 0.06), GLOW, 'hips', g=1)
    N.panel(m.bits, [f + V((0, -0.045, -0.03)), HP + V((0, -0.31, -0.3)), HP + V((0, -0.37, -0.65)), V((0, -0.4, 0.12))], 0.11, 0.012, FIN, 'hips', taper=-0.35)
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.25, 0.95, 0.018, 0.03, LEATHER); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.01, 0.03, 0.022, METAL, f'lowerarm.{x}') for t in (0.28, 0.92)]
        tg(m.hp(0.06 * s, -0.06, 0.13), (0.4 * s, -0.2, 1), 0.2, 0.03, BONE, bend=V((0.2 * s, 1, 0)), bendk=1.1)
        hl = N.slot(x); N.haft(m.bits, hl, -0.12, 0.12, 0.024, LEATHER, f'hand.{x}')
        for q in (1, -1): m.blade(lambda a, b, c, hl=hl, q=q: hl(a, b * q, c), [(-0.045, 0.05, 0.1), (-0.09, 0.055, 0.24), (-0.05, 0.1, 0.4), (0.03, 0.17, 0.56), (0.15, 0.24, 0.68), (0.31, 0.32, 0.74)], BONE, side=x, th=0.02); tg(hl(-0.05, 0.2 * q, 0), V(hl(-0.3, 0.32 * q, 0)) - V(hl(-0.05, 0.2 * q, 0)), 0.15, 0.03, METAL, f'hand.{x}', flat=0.5)
    H_ = (rgb(150, 112, 52), rgb(232, 200, 124), rgb(255, 244, 200)); SK = (rgb(104, 64, 62), rgb(190, 138, 114), rgb(228, 182, 152))
    def paint(b):
        sk, hd, h = elfpaint(b, m, SK, H_); z = b.z - CH.z; t1 = np.abs(b.ax - 0.1 - 0.05 * np.sin(z * 18)) ; t2 = np.abs(b.ax - 0.19 - 0.04 * np.sin(z * 22 + 1.5)); tat = np.clip(ss(0.02, 0.012, t1) + ss(0.018, 0.01, t2), 0, 1) * ss(SP.z, SP.z + 0.1, b.z) * ss(HD.z + 0.05, HD.z, b.z); arm = ss(0.35, 0.4, b.ax) * ss(0.35, 0.55, np.sin(b.ax * 40 + 6 * b.y)) * ss(0.95, 0.85, b.ax); sk = mix(sk, rgb(30, 60, 30), np.clip(tat + arm * 0.8, 0, 1) * 0.85); mus = N.line(b.x, 0.012) * ss(HP.z, HP.z + 0.1, b.z) * ss(CH.z + 0.15, CH.z, b.z) * ss(0.2, 0.6, b.front); sk = mix(sk, SK[0], mus * 0.6)
        gold = b.metal(rgb(150, 92, 24), rgb(255, 210, 100)); red = b.hide(rgb(14, 8, 24), rgb(44, 28, 62), rgb(92, 62, 112), 5.0) * b.occ; cl = mix(red, gold, np.clip((b.g < 0.07) * 1.0 + ss(0.02, 0.012, np.abs(b.ax - 0.16 - 0.03 * np.sin(b.z * 16))) * ss(0.0, 0.4, b.front), 0, 1)); dk = b.hide(rgb(18, 14, 22), rgb(50, 42, 56), rgb(90, 78, 92)) * b.occ; fin = mix(dk, gold, np.clip(ss(0.085, 0.1, b.ax) + ss(0.018, 0.01, np.abs(b.ax - 0.05 - 0.03 * np.sin(b.z * 20))), 0, 1))
        return b.layer(sk, ((LEGS, red / np.maximum(b.occ, 0.05)), (HEAD, hd), (HAIR, h), (CLOTH, np.where((b.z > HP.z + 0.2), dk, cl)), (METAL, gold), (LEATHER, dk), (FIN, fin), (BONE, mix(rgb(150, 60, 34), rgb(255, 232, 176), ss(0.4, 0.95, b.g)) * (0.7 + 0.3 * b.occ)), (GLOW, rgb(255, 150, 50) * one(b)), (EYE, rgb(150, 255, 90) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW])


def felorc(caster):
    m = Hero(KK, OUT, 'Felorc', 'knight', 'orc', dye=dict(skin=(rgb(76, 12, 14), rgb(214, 92, 62)), hair=(rgb(12, 12, 16), rgb(84, 84, 98))), bare=True); m.w_ = 1.0; tg = m.tg; CH, SP, HP, HD = m.CH, m.SP, m.HP, m.HD
    def sculpt(hb):
        hb(0, 0.03, 0.06, 0.14, 0.95, 1.1, 0.9); hb(0, -0.1, -0.05, 0.12, 1.15, 1.0, 0.85); hb(0, -0.115, 0.05, 0.05, 2.0, 0.8, 0.6); hb(0, -0.19, -0.075, 0.07, 1.4, 0.8, 0.7); hb(0, -0.19, -0.01, 0.04, 1.35, 0.8, 0.8)
        for s in (1, -1): hb(0.065 * s, -0.165, 0.015, 0.032, 1.2, 0.8, 0.7, neg=True); hb(0.1 * s, -0.09, -0.03, 0.05)
    m.head((0, -0.12, 0.1), sculpt, 1.2, voxel=0.011, ratio=0.16); hp = m.hp; m.eyes(0.062, 0.014, (0.028, 0.013, 0.014), -0.35)
    for s, x in SIDES:
        tg(hp(0.075 * s, -0.225, -0.075), (0.35 * s, -0.25, 1), 0.17, 0.028, BONE, bend=V((-0.2 * s, 0.1, 1)), bendk=0.6); tg(hp(0.13 * s, 0.0, 0.02), (1 * s, 0.4, 0.3), 0.24, 0.045, HEAD, flat=0.4, profile=lambda t: 0.8 + 0.8 * t - 1.6 * t ** 2)
        ua = bh(f'upperarm.{x}')
        for k, (dx, dy, L, lean) in enumerate(((-0.02, 0.1, 0.5, 0.35), (0.09, 0.0, 0.4, 0.8), (-0.12, 0.17, 0.42, 0.1), (0.05, -0.1, 0.28, 0.6))): p = K.hit(m.btree, V((ua.x + dx * s, ua.y + dy, 4)), V((0, 0, -1)))[0]; p and tg(p - V((0, 0, 0.05)), (lean * s, 0.45, 1), L, 0.065, FIN, f'upperarm.{x}', bend=V((0, 0.3, 1)), bendk=0.5)       # the bone through his shoulders
        c, d, r = m.on(f'lowerarm.{x}', 0.3); [tg(c + d * 0.12 * k + V((0, 0.06, r * 0.75)), (0.1 * s, 0.7, 1), 0.22, 0.045, FIN, f'lowerarm.{x}') for k in range(2 if caster else 3)]
        m.cuff(f'lowerarm.{x}', 0.35, 0.95, 0.03, 0.05, METAL); m.cuff(f'lowerleg.{x}', 0.2, 0.9, 0.04, 0.03, METAL if not caster else LEATHER)
    for row in range(5): o = HD.lerp(SP, row / 4.6); p = K.hit(m.btree, o + V((0, 2.5, 1.4)), V((0, -2.5, -1.4)))[0]; p and tg(p - V((0, 0.04, 0.02)), (0, 0.9, 1), 0.42 - 0.03 * row, 0.07, FIN, 'chest' if row < 4 else 'spine', bend=V((0, 0.3, 1)), bendk=0.6)
    m.belt(0.1, 0.12, LEATHER, th=0.045); f = m.front(0, HP.z + 0.1) or HP; m.ball(f + V((0, -0.06, 0)), (0.085, 0.035, 0.08), METAL, 'hips', g=0.9)
    if caster:
        m.skirt(HP.z + 0.12, 0.08, 0.26, 0.42, CLOTH, wave=0.05, folds=9, legs=0.75); tufty = [(0.9 * k / 6 + 0.5) for k in range(7)]
        for k in range(12): a = math.tau * k / 12; tg(HD + V((0.17 * math.sin(a), -0.14 * math.cos(a) - 0.01, -0.02)), (math.sin(a), -math.cos(a), -0.35), 0.34, 0.12, CLOTH, 'chest', flat=0.35, rings=5, bend=V((0, 0, -1)), bendk=0.8, profile=lambda t: 1 - t ** 4)
        for k in range(9): a = -1.3 + 2.6 * k / 8; tg(hp(0.14 * math.sin(a), 0.02 + 0.05 * math.cos(a), 0.12), (0.4 * math.sin(a), 0.8, 0.3), 0.36, 0.09, CLOTH, flat=0.6, bend=V((0, 0.2, -1)), bendk=1.6, rings=6, profile=lambda t: 1 - t ** 3)
        for s, x in SIDES: h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); c = h.lerp(e, 0.9) + V((0, 0, 0.12)); m.ball(c, 0.075, GLOW, f'hand.{x}', g=0.8); [tg(c, (0.4 * math.cos(q), 0.4 * math.sin(q), 1), 0.26, 0.055, GLOW, f'hand.{x}', rings=5) for q in (0.3, 2.4, 4.5)]
    else:
        for k in range(10): a = math.tau * k / 10; loc, q = m.at(a, HP.z + 0.05, m.wtree); loc and tg(loc, (q.x * 0.35, q.y * 0.35, -1), 0.42, 0.12, CLOTH, 'hips', flat=0.28, rings=5, bend=V((0, 0, -1)), bendk=0.4, profile=lambda t: 1 - t ** 4)
        for s, x in SIDES:       # the spiked shoulders of dark red plate
            m.shell(s, x, (0.05, 0, 0.03), (0.27, 0.29, 0.14), WING, 0.45, 0.6); [tg(bh(f'upperarm.{x}') + V((0.12 * s, 0.13 * k, 0.2)), (0.7 * s, 0.35 * k, 0.8), 0.5 - 0.08 * abs(k), 0.075, FIN, f'upperarm.{x}', bend=V((-0.25 * s, 0.3, 1)), bendk=0.6) for k in (-1, 0, 1)]
        tg(hp(0, 0.06, 0.16), (0, 0.8, 0.8), 0.46, 0.07, HAIR, part=m.hair, bend=V((0, 0.2, -1)), bendk=1.8, rings=8); pts = [(m.front(0.26 - 0.5 * t, HD.z - 0.02 - 0.55 * t) or V((0, -0.3, 1))) + V((0, -0.02, 0)) for t in np.linspace(0, 1, 7)]; N.panel(m.bits, pts, 0.05, 0.014, LEATHER, ['chest'] * 4 + ['spine'] * 3)
        hl = m.staff(-0.35, 0.8, 0.026, LEATHER); m.blade(hl, [(0.0, 0.05, 0.42), (0.02, 0.32, 0.36), (0.03, 0.4, 0.55), (0.03, 0.36, 0.72), (0.0, 0.42, 0.9), (0.12, 0.14, 0.86)], BONE, th=0.022); m.blade(hl, [(-0.05, 0.0, 0.5), (-0.26, 0.0, 0.62), (-0.3, -0.26, 0.76)], BONE, th=0.02)
    m.toeclaws(0.1, 0.035, pid=FIN)
    S_ = (rgb(76, 12, 14), rgb(158, 36, 30), rgb(214, 92, 62))
    def paint(b):
        sk = b.hide(*S_, 5.0) * b.occ; sk = mix(sk, rgb(86, 14, 22), ss(0.55, 0.75, b.noise(4.0, 2, 6)) * 0.35); mus = N.line(b.x, 0.014) * (b.pid == 1)[..., None] * ss(0.2, 0.6, b.front); sk = mix(sk, S_[0], mus * 0.5); HC = m.HC; hd = mix(sk, rgb(50, 8, 10), np.exp(-(((b.ax - 0.074) / 0.045) ** 2 + ((b.z - HC.z - 0.02) / 0.026) ** 2)) * ss(0.1, 0.5, b.front) * 0.85); hd = mix(hd, rgb(60, 8, 12), np.exp(-((b.ax / 0.09) ** 2 + ((b.z - HC.z + 0.075) / 0.012) ** 2)) * ss(0.1, 0.5, b.front) * 0.8)
        iron = b.metal(rgb(34, 30, 36), rgb(150, 146, 152)); lea = b.hide(rgb(22, 14, 14), rgb(68, 48, 40), rgb(116, 88, 70)) * b.occ; cl = b.hide(rgb(24, 10, 34), rgb(72, 34, 92), rgb(124, 76, 150)) * b.occ if caster else lea; cl = np.where((b.g < 0.07) & (b.z < 0.4), rgb(190, 60, 40) * b.occ, cl) if caster else cl; body = np.where(b.z < HP.z + 0.03, lea, sk); body = np.where((b.z > SP.z - 0.05) & (b.ax < 0.42) & caster, cl, body) if caster else body
        return b.layer(body, ((LEGS, np.where(b.z > bh('lowerleg.l').z - 0.02, cl / np.maximum(b.occ, 0.05) if caster else lea, sk)), (HEAD, hd), (CLOTH, cl), (LEATHER, lea), (WING, b.metal(rgb(40, 10, 10), rgb(150, 50, 36))), (METAL, iron), (HAIR, b.fur(rgb(10, 8, 10), rgb(34, 28, 32), rgb(80, 70, 76))), (FIN, b.horn(rgb(110, 40, 30), rgb(120, 104, 92), rgb(236, 224, 200))), (BONE, mix(rgb(92, 84, 92), rgb(196, 190, 196), b.g) * b.occ), (GLOW, mix(rgb(70, 220, 40), rgb(220, 255, 130), b.g) * one(b)), (EYE, rgb(255, 170, 40) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW])


if __name__ == '__main__': {'bloodelf': lambda: bloodelf(False), 'bloodelfcaster': lambda: bloodelf(True), 'demonhunter': demonhunter, 'felorc': lambda: felorc(False), 'felorccaster': lambda: felorc(True)}[FORM]()
