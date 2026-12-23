# Builds the Scourge's death knight initiate (Icecrown and Zul'Drak; the Ebon Hold's raw recruits) on KayKit's Barbarian
# rig with outkit.py: a big-shouldered man lost in a deep plated cowl, two cold eyes in its dark, square studded slabs of
# pauldron, a long panelled robe under a skull-buckled girdle, and a broad runed blade.
#
#   python scripts/blender/acherus.py <KayKit Adventurers dir> <out dir> deathknight
# writes <out>/deathknight.glb, .blend and _texture.png. (Brief: mobs/deathknight/reference-brief.md, models branch.)
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outkit as O, elemkit as K, northkit as N
from outkit import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]
one = lambda b: np.ones_like(b.pos)
m = Man(KK, OUT, 'Deathknight', leg=1.5, sh=0.34, arm=1.25, w=1.05, ak=1.0, lk=0.7, hk=1.0, fk=1.05, bend={'spine': 6, 'chest': 10, 'head': -10}, wide=1.15, waist=0.85, fingers=3, toes=0); tg = m.tg; CH, SP, HP, HD = m.CH, m.SP, m.HP, m.HD
def sculpt(hb):       # the cowl: tall, peaked at the brow, deep and empty
    hb(0, 0.03, 0.06, 0.19, 0.95, 1.05, 1.15); hb(0, 0.0, 0.2, 0.11, 0.9, 1.1, 0.9); hb(0, -0.02, -0.1, 0.18, 1.1, 1.0, 0.8); hb(0, -0.22, -0.01, 0.14, 0.88, 1.3, 1.35, neg=True, stiff=4)
m.head((0, -0.05, 0.2), sculpt, 1.3, voxel=0.012, ratio=0.16); hp = m.hp
m.ball(hp(0, -0.035, 0.0), (0.135, 0.1, 0.17), MOUTH, 'head', g=0)       # (the dark inside)
for s in (1, -1): m.ball(hp(0.045 * s, -0.115, 0.04), (0.026, 0.012, 0.013), EYE, 'head', rot((0, 1, 0), -0.3 * s), 1, 8, 5)
P = [hp(0.128 * math.sin(a) * (1 if abs(a) < 1.9 else 0.8), -0.155 - 0.02 * math.cos(a), 0.02 + 0.185 * math.cos(a)) for a in np.linspace(-2.7, 2.7, 19)]
vs, fs = [], []       # the hood's bronze rim
for i, p in enumerate(P):
    t = (P[min(i + 1, 18)] - P[max(i - 1, 0)]).normalized(); q = V((0, -1, 0)).cross(t).normalized()
    for a, y in ((-0.03, 0.03), (-0.03, -0.02), (0.03, -0.02), (0.03, 0.03)): vs.append(p + q * a + V((0, y, 0)))
for i in range(18): fs += [(i * 4 + k, i * 4 + (k + 1) % 4, i * 4 + 4 + (k + 1) % 4, i * 4 + 4 + k) for k in range(4)]
m.bits.add(vs, fs, METAL, 0.7, 'head')
for k in range(5): tg(hp(0, -0.12 + 0.085 * k, 0.24 + 0.035 * math.sin(k * 0.8)), (0, 1, 0.1 - 0.2 * k), 0.13, 0.05, METAL, flat=0.5, rings=4)
for k in range(12): a = math.tau * k / 12; tg(HD + V((0.16 * math.sin(a), -0.14 * math.cos(a), 0.06)), (math.sin(a), -math.cos(a), -0.5), 0.34, 0.12, CLOTH, 'chest', flat=0.4, rings=5, bend=V((0, 0, -1)), bendk=0.9, profile=lambda t: 1 - t ** 4)
f = m.front(0, CH.z + 0.06); f and m.ball(f + V((0, 0.0, 0.03)), (0.1, 0.05, 0.09), HAIR, 'chest', None, 0.6)       # the violet scarf at his throat
for s, x in SIDES:
    u = bh(f'upperarm.{x}'); b_ = f'upperarm.{x}'       # the pauldron: one great square slab standing up beside the head, another hung under it, studded
    for z0, dx, w, d_, h, tilt in ((0.19, 0.06, 0.26, 0.32, 0.085, 0.55), (0.04, 0.2, 0.19, 0.28, 0.07, 1.0)):
        c = u + V((dx * s, 0.01, z0)); q = rot((0, 1, 0), tilt * s); vs = []
        for zz, k in ((-h, 0.92), (0, 1.0), (h, 0.86)):
            for ax_, ay in ((-1, -0.8), (-0.8, -1), (0.8, -1), (1, -0.8), (1, 0.8), (0.8, 1), (-0.8, 1), (-1, 0.8)): vs.append(c + q @ V((ax_ * w * k, ay * d_ * k, zz)))
        fs = [(i * 8 + k, i * 8 + (k + 1) % 8, i * 8 + 8 + (k + 1) % 8, i * 8 + 8 + k) for i in range(2) for k in range(8)] + [tuple(range(8))[::-1], tuple(range(16, 24))]
        m.bits.add(vs, fs, WING, [0.2] * 8 + [0.9] * 8 + [0.45] * 8, b_)
        for i in range(3):
            for j in range(2): o = c + q @ V((w * 0.5 * (2 * j - 1) * 0.9, d_ * 0.62 * (i - 1), h * 0.9)); tg(o, q @ V((0, 0, 1)), 0.13, 0.042, METAL, b_, sides=4, rings=3)
    for k in range(3): o = u + V((-0.06 * s, 0.2 * (k - 1), 0.4)); tg(o, (-0.1 * s, 0.1 * (k - 1), 1), 0.2, 0.05, WING, b_, sides=5, rings=4)
    m.cuff(f'lowerarm.{x}', 0.1, 0.98, 0.05, 0.04, LEATHER); m.cuff(f'lowerarm.{x}', 0.0, 0.3, 0.06, 0.05, METAL); m.cuff(f'lowerarm.{x}', 0.72, 0.98, 0.05, 0.075, METAL)
m.skirt(HP.z + 0.14, 0.06, 0.27, 0.43, CLOTH, wave=0.05, folds=9, legs=0.75)
for t0, w in ((0.0, 0.13),):       # the front panel, edged in bronze
    pts = [V((0, min((m.front(0, z, m.wtree) or V((0, -0.3, z))).y - 0.04, -(0.27 + 0.16 * (HP.z + 0.14 - z) / (HP.z + 0.08)) * 1.06) - 0.035, z)) for z in np.linspace(HP.z + 0.1, 0.1, 7)]; N.panel(m.bits, pts, w, 0.02, FUR, 'hips'); [N.panel(m.bits, [p + V((sx * w, -0.012, 0)) for p in pts], 0.022, 0.02, METAL, 'hips') for sx in (1, -1)]
for k in range(8):
    a = math.tau * (k + 0.5) / 8
    if abs(math.remainder(a, math.tau)) > 0.5: loc, q = m.at(a, HP.z + 0.14, m.wtree); loc and tg(loc + q * 0.04, (q.x * 0.45, q.y * 0.45, -1), 0.62, 0.15, WING if k % 2 else LEATHER, 'hips', flat=0.25, rings=5, bend=V((0, 0, -1)), bendk=0.3, profile=lambda t: 1 - t ** 5)
m.belt(0.13, 0.15, LEATHER, th=0.05); f = m.front(0, HP.z + 0.13) or HP; m.ball(f + V((0, -0.07, 0)), (0.12, 0.045, 0.085), METAL, 'hips', g=0.9); [m.ball(f + V((0.045 * s, -0.11, 0.01)), (0.028, 0.015, 0.016), EYE, 'hips', None, 1, 8, 5) for s in (1, -1)]; [tg(f + V((0.09 * s, -0.07, 0.05)), (1 * s, 0, 0.8), 0.17, 0.04, METAL, 'hips', bend=V((0, 0, 1)), bendk=1) for s in (1, -1)]
z = CH.z - 0.08; N.girdle(m.bits, m.btree, SP.z + 0.12, 0.0, 0.05, 0.03, LEATHER, 'spine'); m.ball((m.front(0, SP.z + 0.18) or SP) + V((0, -0.03, 0)), (0.1, 0.03, 0.09), METAL, 'spine', rot((0, 1, 0), 0.78), 0.8, 4, 4)
hl = m.staff(-0.16, 0.14, 0.03, LEATHER)       # the runeblade: a notched, waisted ricasso, then a blade as broad as a hand
m.blade(hl, [(-0.05, 0.05, 0.12), (-0.075, 0.075, 0.2), (-0.055, 0.055, 0.25), (-0.085, 0.085, 0.31), (-0.06, 0.06, 0.36), (-0.095, 0.095, 0.42), (-0.075, 0.075, 0.47)], BONE, th=0.03); m.blade(hl, [(-0.06, 0.06, 0.46), (-0.15, 0.15, 0.56), (-0.135, 0.135, 0.9), (-0.1, 0.1, 1.15), (-0.005, 0.005, 1.42)], CLAW, th=0.03)
for s in (1, -1): K.tongue(m.bits, hl(0, 0.12, 0), hl(s * 0.3, 0.17, 0) - hl(0, 0.12, 0), 0.3, 0.04, BONE, 'hand.r', sides=5, rings=5, bend=hl(0, 1, 0) - hl(0, 0, 0), bendk=0.8)
def paint(b):
    lea = b.hide(rgb(26, 16, 12), rgb(82, 54, 38), rgb(130, 92, 64), 7.0) * b.occ; cl = b.hide(rgb(34, 16, 14), rgb(98, 50, 38), rgb(146, 82, 58), 6.0) * b.occ; cl = cl * (0.86 + 0.16 * np.sin(np.arctan2(b.x, -b.y) * 14)); br = b.metal(rgb(78, 46, 24), rgb(212, 150, 88)); pl = b.metal(rgb(70, 48, 36), rgb(176, 134, 100)); pl = mix(pl, rgb(230, 180, 124), ss(0.75, 0.95, b.g) * 0.7)
    sk = b.hide(rgb(60, 68, 72), rgb(134, 146, 142), rgb(184, 194, 180), 6.0) * b.occ; bd = np.where(b.ax > 0.62, sk, lea); hood = mix(cl, rgb(128, 58, 40) * b.occ, 0.45); st = mix(rgb(70, 82, 108), rgb(236, 242, 250), ss(0.25, 0.95, b.g)); rn = mix(rgb(196, 206, 220), rgb(180, 26, 34), ss(0.6, 0.7, b.noise(14.0, 2, 5))) * (0.6 + 0.4 * b.g)
    return b.layer(bd, ((LEGS, lea), (HEAD, hood), (CLOTH, cl), (FUR, b.hide(rgb(46, 14, 12), rgb(122, 46, 34), rgb(166, 78, 54), 6.0) * b.occ), (LEATHER, lea), (METAL, br), (WING, pl), (HAIR, b.hide(rgb(36, 14, 58), rgb(98, 50, 140), rgb(154, 100, 196), 6.0) * b.occ), (MOUTH, rgb(10, 8, 10) * one(b)), (CLAW, st), (BONE, rn), (EYE, rgb(110, 210, 255) * one(b))))
m.paint(FORM, paint, glow=[EYE])
