# Four of Northrend's walkers on KayKit's Barbarian rig (elemkit.py: the rig, part builders, bake and export;
# northkit.py: bands, ruffs and brushes), so they play the Adventurers' own clips:
#
#   geist     the Scourge's leapers: a gaunt crouched corpse in a sack hood with one torn eyehole, a hangman's noose
#             round its neck with the rope trailing to its knees, bandaged arms, long claws on hand and foot.
#   valkyr    the Lich King's shield-maidens: an armoured woman in a winged helm that hides her eyes, hovering on huge
#             pale feathered wings (bones of their own, beating), cold light burning round her hands and feet.
#   wolvar    the wolverine-folk: squat, thick-armed and badger-striped, fangs bared, under vast stitched leather
#             pauldrons, a belt of teeth, great claws and a bone-tipped spear.
#   gorloc    the frog-folk's bigger cousins: nearly all mouth, round glowing eyes, long fin ears and whiskers, a
#             splay-clawed webbed hand on each long arm, a lizard's tail.
#
#   python scripts/blender/northfolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import bpy, math, sys, os
import numpy as np
from mathutils import Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K, northkit as N
from elemkit import V, Part, BODY, EYE, rgb, mix, ss
from northkit import R, bh, bt, ring, tufts, line
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]
assert FORM in ('geist', 'valkyr', 'wolvar', 'gorloc')
GEI, VAL, WOL, GOR = (FORM == f for f in ('geist', 'valkyr', 'wolvar', 'gorloc'))
LEGS, HAIR, CLOTH, CLAW, METAL, LEATHER, HEAD, FUR, GLOW, BONE, WING, FIN, MOUTH = 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15    # part ids (1 the body, 5 the eyes)
# leg length, how far the hips lift, shoulder, arm length, torso, arm, leg, hand, foot thickness
P = {'geist': (1.4, 0, 0.25, 1.75, 0.74, 0.62, 0.6, 1.35, 1.15), 'valkyr': (2.4, 0.46, 0.225, 1.2, 0.76, 0.64, 0.77, 0.76, 0.8),
     'wolvar': (1.35, 0, 0.36, 1.35, 1.02, 1.05, 0.82, 1.15, 1.2), 'gorloc': (0.85, 0, 0.28, 1.6, 0.95, 0.72, 0.8, 1.15, 1.15)}[FORM]
LEG, LIFT, K.SHOULDER, K.ARM_K, W, AK, LK, HK, FK = P
rig = K.load(KK, OUT, 'Folk_Rig'); B = K.blob
def shape(eb):
    z0, z1 = eb['foot.l'].head.z, eb['upperleg.l'].head.z; up = (z1 - z0) * (LEG - 1)
    for b in eb:
        n = b.name.split('.')[0]
        if n in ('root', 'Rig') or 'IK' in n and 'elbow' not in n and 'hand' not in n or 'control' in n: continue
        for p in (b.head, b.tail):
            if 'foot' in n or 'toe' in n: p.z += LIFT
            else: p.z = (z0 + (p.z - z0) * LEG if n in ('upperleg', 'lowerleg') else p.z + up) + LIFT
        if GOR or WOL:
            if n in ('upperleg', 'lowerleg', 'foot', 'toes'):
                for p in (b.head, b.tail): p.x *= 1.28
    if VAL:       # two bones a wing
        for s, x in ((1, 'l'), (-1, 'r')):
            c = eb['chest'].head.copy(); a = eb.new(f'wing_a.{x}'); a.head = c + V((0.07 * s, 0.14, 0.1)); a.tail = c + V((0.95 * s, 0.3, 0.85)); a.parent = eb['chest']
            b2 = eb.new(f'wing_b.{x}'); b2.head = a.tail; b2.tail = a.tail + V((0.8 * s, 0.06, -0.12)); b2.parent = a
    if GOR:
        t = eb.new('tail_a'); t.head = eb['hips'].head + V((0, 0.12, 0.02)); t.tail = t.head + V((0, 0.42, -0.1)); t.parent = eb['hips']
        u = eb.new('tail_b'); u.head = t.tail; u.tail = u.head + V((0, 0.45, 0.08)); u.parent = t
N.edit(shape)
for pb in rig.pose.bones: pb.rotation_mode = 'QUATERNION'
BEND = {'geist': {'spine': 34, 'chest': 28, 'head': -44}, 'valkyr': {}, 'wolvar': {'spine': 6, 'chest': 12, 'head': -12}, 'gorloc': {'spine': 42, 'chest': 26, 'head': -62}}[FORM]
if BEND: N.stoop(BEND)
CH, SP, HP, HD = bh('chest'), bh('spine'), bh('hips'), bh('head')
print('BONES', {n: tuple(round(x, 2) for x in bh(n)) for n in ('hips', 'spine', 'chest', 'head', 'upperarm.l', 'lowerarm.l', 'hand.l', 'upperleg.l', 'lowerleg.l', 'foot.l')})
SIDES = ((1, 'l'), (-1, 'r'))

# ---- The body ----
mb, mbo = K.family('body', 0.02); mid = CH.lerp(HD, 0.5); up_ = (HD - CH).normalized(); fwd = up_.cross(V((1, 0, 0)));
if fwd.y > 0: fwd = -fwd
bl = lambda c, r, *a, **k: B(mb, c, r, *a, **k)
for s, x in SIDES:
    if VAL:
        bl(mid + V((0.085 * s, -0.12, -0.03)), 0.115, 1, 0.95, 0.95); bl(mid + V((0.1 * s, 0.03, 0)), 0.145, 1.05, 0.95, 1.1); bl(HD + V((0.1 * s, 0.03, -0.05)), 0.08, 1.4, 0.95, 0.7)
    else:
        bl(mid + V((0.14 * s * W, 0, -0.02)) + fwd * 0.11 * W, 0.175 * W, 1.15, 0.85, 0.9); bl(mid + V((0.15 * s * W, 0, 0)) - fwd * 0.08, 0.19 * W, 1.05, 1, 1.1); bl(SP.lerp(CH, 0.7) + V((0.15 * s * W, 0.02, 0)), 0.145 * W, 0.9, 1, 1.25)
    ua, ue, la, le, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}')
    bl(ua + V((0.03 * s, 0, 0.02)), 0.17 * AK); K.tube(mb, ua, ue, 0.12 * AK, 0.1 * AK, 5); bl(ua.lerp(ue, 0.6) + V((0, 0, 0.02 * AK)), 0.115 * AK, 1.25, 1.05, 0.95)
    lk = AK * (1.25 if GEI or GOR else 1); K.tube(mb, la, le, 0.105 * lk, 0.092 * lk, 5); bl(la.lerp(le, 0.4) + V((0, 0, 0.02)), 0.125 * lk, 1.25, 1, 0.95)
    c = ha.lerp(he, 0.55); bl(c, 0.115 * HK, 1.1, 1.15, 0.72 if not VAL else 0.9, stiff=3)
    if VAL:
        for dy in (-0.09, -0.03, 0.03, 0.09): bl(he + V((0.03 * s, dy * HK, 0.0)), 0.042 * HK, 1.5, 1, 1)
bl(SP.lerp(CH, 0.35), (0.2 if WOL else 0.225) * W * (0.72 / 0.72 if not VAL else 1.0), 1.08, 0.88, 1.12); bl(HP + V((0, 0, 0.05)), 0.225 * (0.86 if VAL else W * 0.98), 1.12, 0.95, 0.9)
if GEI: bl(CH.lerp(HD, 0.35) - fwd * 0.05, 0.17)
bl(HD + V((0, 0.01, 0.0)), 0.125 * (0.7 if VAL or GEI else 1.25), 1, 1, 1.1)
if WOL: bl(mid + V((0, 0.05, -0.02)), 0.25, 1.35, 1.0, 1.0)
if GOR: bl(SP.lerp(CH, 0.3) + fwd * 0.06, 0.25, 1.1, 0.95, 1.2); bl(CH + fwd * 0.05, 0.25, 1.15, 1, 1.1)
body = K.to_mesh(mbo, 'body', voxel=0.014, ratio=0.075, smooth_it=4)
K.soft_weights(body, ['hips', 'spine', 'chest', 'head'] + [f'{n}.{x}' for n in ('upperarm', 'lowerarm', 'hand') for x in 'lr'], t0={'upperarm.l': 0.3, 'upperarm.r': 0.3}, bias={'head': 1.7})
legs = []
for s, x in SIDES:
    ua, ue, la, le, fa = bh(f'upperleg.{x}'), bt(f'upperleg.{x}'), bh(f'lowerleg.{x}'), bt(f'lowerleg.{x}'), bh(f'foot.{x}'); lm, lo = K.family(f'leg.{x}', 0.018)
    kn = V((0.17 * s, -0.24, 0.03)) if GEI else V((0.06 * s, -0.1, 0)) if GOR else V((0, -0.02, 0))       # (the crouchers' knees pushed forward)
    K.tube(lm, ua, ue + kn, 0.17 * LK, 0.12 * LK, 7); B(lm, ua.lerp(ue, 0.4) + V((0.03 * s, -0.03, 0)), 0.145 * LK, 1, 0.95, 1.25); B(lm, ue + kn, 0.1 * LK)
    K.tube(lm, la + kn, le, 0.115 * LK, 0.09 * LK, 6); B(lm, la.lerp(le, 0.4) + V((0.01 * s, 0.045 * LK, 0)), 0.11 * LK, 1, 0.95, 1.25)
    if VAL: K.tube(lm, fa, fa + V((0, -0.06, -0.16)), 0.075, 0.045, 5); B(lm, fa + V((0, -0.08, -0.22)), 0.04, 1, 1.2, 1.4)       # (toes pointed: she never lands)
    else:
        B(lm, V((fa.x, fa.y - 0.06, 0.07)), 0.12 * FK, 1.05, 1.5, 0.55)
        for k in (-1, 0, 1): B(lm, V((fa.x + 0.075 * k * FK, fa.y - 0.22 * FK, 0.05)), 0.055 * FK, 0.9, 1.6, 0.8)
    leg = K.to_mesh(lo, f'leg.{x}', voxel=0.015, ratio=0.1, smooth_it=4 if VAL else 3)
    for a in leg.data.attributes['pid'].data: a.value = LEGS
    K.soft_weights(leg, ['hips', f'upperleg.{x}', f'lowerleg.{x}', f'foot.{x}', f'toes.{x}'], t0={f'upperleg.{x}': 0.15}); legs.append(leg)
btree, wtree = K.surface([body]), K.surface([body] + legs); LT = {'l': K.surface([legs[0]]), 'r': K.surface([legs[1]])}
bits, hair = Part('bits'), Part('hair')

# ---- The head: each its own ----
fd = {'geist': 0.12, 'valkyr': 0.03, 'wolvar': 0.1, 'gorloc': 0.2}[FORM]; hu = {'geist': 0.16, 'valkyr': 0.175, 'wolvar': 0.2, 'gorloc': 0.27}[FORM]
HC = HD + V((0, -fd, hu)); hp = lambda x, y, z: HC + V((x, y, z)); hm, ho = K.family('head', 0.013 if not GOR else 0.018); hb = lambda x, y, z, r, *a, **k: B(hm, hp(x, y, z), r, *a, **k)
eyes = lambda x, z, r, rot=0.0: [K.ellipsoid(bits, K.hit(htree, hp(x * s, -2, z), V((0, 1, 0)))[0] + V((0, 0.004, 0)), r, EYE, 'head', rot=Quaternion(V((0, 1, 0)), rot * s), seg=10, rings=6, g=1) for s in (1, -1)]
if GEI:
    hb(0, 0.03, 0.03, 0.165, 0.92, 1.1, 1.05); hb(0, -0.06, -0.09, 0.115, 0.95, 1.0, 1.25); hb(0, 0.07, 0.15, 0.085, 0.85, 1.2, 1.0); hb(0, 0.05, -0.14, 0.13, 1, 1, 0.7); hb(0, -0.19, 0.0, 0.062, 1.15, 0.9, 1.0, neg=True, stiff=3)
if VAL:
    hb(0, 0.02, 0.04, 0.145, 0.93, 1.08, 1.0); hb(0, -0.05, -0.07, 0.085, 0.98, 1, 1.05); hb(0, -0.115, -0.125, 0.036, 0.9, 1, 0.8); hb(0, -0.15, -0.05, 0.022); hb(0, -0.135, -0.09, 0.021, 1.7, 1, 0.75)
if WOL:
    hb(0, 0.03, 0.04, 0.2, 1.1, 1.05, 0.95); hb(0, -0.13, -0.04, 0.115, 1.1, 1.2, 0.8); hb(0, -0.23, -0.045, 0.075, 1.15, 1.0, 0.75); hb(0, -0.12, -0.2, 0.085, 1.15, 1.25, 0.5); hb(0, -0.03, -0.12, 0.13, 1.1, 0.8, 0.9); hb(0, -0.29, -0.015, 0.035, 1.3, 0.8, 0.8)
    for s in (1, -1): hb(0.085 * s, -0.12, 0.09, 0.05, 1.6, 0.9, 0.6, rot=Quaternion(V((0, 1, 0)), -0.35 * s)); hb(0.17 * s, 0.05, 0.16, 0.06, 1, 0.6, 1.0); hb(0.15 * s, -0.02, -0.08, 0.1)
if GOR:
    hb(0, 0.06, 0.06, 0.3, 1.1, 1.1, 0.85); hb(0, -0.12, 0.05, 0.27, 1.25, 1.0, 0.6); hb(0, -0.12, -0.2, 0.25, 1.2, 1.1, 0.45); hb(0, 0.1, -0.12, 0.27, 1.05, 1, 0.9)
    hb(0, -0.34, -0.075, 0.2, 1.45, 1.05, 0.42, neg=True, stiff=3); hb(0.0, -0.33, 0.12, 0.05, 1.6, 0.8, 0.7)
    for s in (1, -1): hb(0.17 * s, -0.14, 0.2, 0.105, 1, 1, 0.95); hb(0.2 * s, -0.2, -0.17, 0.08)
head = K.to_mesh(ho, 'head', voxel=0.011 if not GOR else 0.015, ratio=0.13, smooth_it=3 if not GOR else 2)
for a in head.data.attributes['pid'].data: a.value = HEAD
K.rigid(head, 'head'); htree = K.surface([head]); TG = lambda p, d, L, w, pid, bone='head', part=bits, **k: K.tongue(part, p, d, L, w, pid, bone, **{'sides': 6, 'rings': 6, **k})
def claws(bone, c, d, side, n, L, w, spread, droop, pid=CLAW):       # finger by finger off the end of a hand
    for k in range(n): u = (k - (n - 1) / 2) / max(1, (n - 1) / 2); TG(c + side * (u * spread), d + side * (0.35 * u), L * (1 - 0.12 * abs(u)), w, pid, bone, bend=V((0, 0, -1)), bendk=droop, rings=6)

def blade(p, d, L, w, bone, g0, s, rows=6):         # a feather, its flat to the front, curving down to a rounded tip
    vs, fs, gs = [], [], []
    for j in range(rows):
        t = j / (rows - 1); W = w * (0.62 + 0.75 * t - 1.33 * t ** 3.2); x = d.cross(V((0, 1, 0))).normalized()
        for a, y in ((-1, 0), (0, -0.016), (1, 0), (0, 0.016)): vs.append(p + x * (a * W) + V((0, y * (1 - 0.7 * t), 0))); gs.append(g0 + (1 - g0) * t)
        p = p + d * (L / (rows - 1)); d = (d + V((0, 0.012, -0.09))).normalized()
    for j in range(rows - 1):
        for k in range(4): fs.append((j * 4 + k, j * 4 + (k + 1) % 4, j * 4 + 4 + (k + 1) % 4, j * 4 + 4 + k))
    fs += [(0, 1, 2, 3), tuple(4 * rows - 1 - k for k in range(4))]; bits.add(vs, fs, WING, gs, bone)

if GEI:
    loc, n = K.hit(htree, hp(0, -2, 0.0), V((0, 1, 0))); K.ellipsoid(bits, loc, (0.062, 0.04, 0.052), EYE, 'head', seg=14, rings=8, g=1)       # one great bare eye, the hood torn open round it
    for k in range(9): a = math.tau * k / 9; q = V((math.cos(a), 0, math.sin(a))); TG(loc + V((q.x * 0.055, 0.012, q.z * 0.047)), V((q.x, -0.75, q.z)), 0.075, 0.03, CLOTH, flat=0.35, rings=4, profile=lambda t: 1 - t)
    neck = HD + V((0, -0.03, 0.02)); ax_ = (up_ + V((0, -0.5, 0.25))).normalized(); ROPE = 14
    for k, (o, r) in enumerate(((0.0, 0.155), (0.05, 0.165))): K.lathe(bits, neck + ax_ * (o - 0.03), ax_, [(0, r - 0.02), (0, r + 0.018), (0.042, r + 0.018), (0.042, r - 0.02), (0, r - 0.02)], FIN, 'head', sides=16, wob=lambda a, t: 1 + 0.03 * math.sin(a * 16))
    kp = K.hit(btree, HD + V((0, -2, -0.05)), V((0, 1, 0)))[0]; kp = (kp if kp else HD) + V((0, -0.09, -0.02))
    for k in range(6): K.ellipsoid(bits, kp + V((0, -0.012 * k, -0.043 * k)), (0.05, 0.05, 0.026), FIN, 'chest', seg=9, rings=5, g=0.4 + 0.4 * (k % 2))                                             # the hangman's knot
    q = kp + V((0, -0.06, -0.26))
    for k in range(10): K.ellipsoid(bits, q + V((0.012 * math.sin(k), 0.0, -0.05 * k)), (0.03, 0.03, 0.034), FIN, 'chest' if k < 4 else 'spine', rot=Quaternion(V((0, 1, 0)), 0.5), seg=7, rings=5, g=0.35 + 0.5 * (k % 2))
    for k in range(4): TG(q + V((0, 0, -0.5)), V((0.25 * (k - 1.5), -0.1, -1)), 0.13, 0.014, FIN, 'spine', rings=4)
    for s, x in SIDES:
        c, d, r = N.around(btree, f'lowerarm.{x}', 0.5)
        for k in range(3): cc, _, rr = N.around(btree, f'lowerarm.{x}', 0.36 + 0.22 * k); ring(bits, cc, d + V((0, 0.06 * (-1) ** k, 0.05)), rr - 0.012, 0.13, 0.045 + 0.012 * k, CLOTH, f'lowerarm.{x}', sides=12)     # thick stitched bracers
        for k in range(2): TG(c.lerp(bt(f'lowerarm.{x}'), 0.1 + 0.4 * k) + V((0, 0.02, r + 0.02)), V((-0.55 * s, 0.35, 1)), 0.22, 0.042, BONE, f'lowerarm.{x}', rings=5, profile=lambda t: 1 - t)
        ua = bh(f'upperarm.{x}')
        for k in range(7): a = -2.4 + 4.8 * k / 6; TG(ua + V((0.03 * s, 0.13 * math.sin(a), 0.1 * math.cos(a))), V((s, 0.5 * math.sin(a), 0.25 * math.cos(a) - 0.35)), 0.2 + 0.07 * R.random(), 0.075, CLOTH, f'upperarm.{x}', flat=0.3, rings=5, bend=V((0, 0, -1)), bendk=0.7, profile=lambda t: 1 - t ** 2.5)     # the cowl's rags over the shoulders
        h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); dd = (e - h).normalized(); claws(f'hand.{x}', e - dd * 0.02, dd, V((0, 1, 0)), 4, 0.24, 0.05, 0.125, 0.7, LEGS); claws(f'hand.{x}', e + dd * 0.17, dd + V((0, 0, -0.35)), V((0, 1, 0)), 4, 0.25, 0.042, 0.15, 1.2); TG(h.lerp(e, 0.4) + V((0, -0.13, 0)), dd * 0.5 + V((0, -1, 0)), 0.28, 0.042, CLAW, f'hand.{x}', bend=dd, bendk=1.0)
        f_ = bh(f'foot.{x}')
        for k in (-1, 0, 1): TG(V((f_.x + 0.08 * k, f_.y - 0.27, 0.055)), V((0.25 * k, -1, 0.25)), 0.2, 0.034, CLAW, f'toes.{x}', bend=V((0, 0, -1)), bendk=1.3)
        c, d, r = N.around(LT[x], f'lowerleg.{x}', 0.45); 
        for k in range(5): cc, _, rr = N.around(LT[x], f'lowerleg.{x}', 0.32 + 0.15 * k); ring(bits, cc, V((0, 0.1, 1)), rr - 0.01, 0.055, 0.02, HAIR, f'lowerleg.{x}', sides=11)
    N.girdle(bits, btree, HP.z + 0.1, -0.012, 0.08, 0.035, LEATHER, 'hips')
    for k in range(13):
        a = math.tau * k / 13; q = V((math.sin(a), -math.cos(a), 0)); loc, _ = K.hit(wtree, V((0, 0, HP.z + 0.07)) + q * 0.7, -q)
        if loc: TG(loc, V((q.x * 0.35, q.y * 0.35, -1)), 0.2 + 0.1 * R.random(), 0.09, CLOTH, 'hips', flat=0.3, rings=5, bend=V((0, 0, -1)), bendk=0.4, profile=lambda t: 1 - t ** 2.5)
    for k in range(5):           # the spine's knuckles through the skin
        p = SP.lerp(HD, k / 4.4); loc, n = K.hit(btree, p + V((0, 2, 0.8)), V((0, -2, -0.8)))
        if loc and k != 2: K.ellipsoid(bits, loc, (0.03, 0.035, 0.035), BONE, 'chest' if k > 1 else 'spine', seg=7, rings=5, g=0.8)
if WOL:
    eyes(0.082, 0.045, (0.026, 0.014, 0.017), -0.45); K.ellipsoid(bits, hp(0, -0.315, -0.01), (0.045, 0.028, 0.032), MOUTH, 'head', seg=9, rings=6, g=0.5)
    K.ellipsoid(bits, hp(0, -0.17, -0.12), (0.088, 0.075, 0.07), MOUTH, 'head', seg=12, rings=7, g=0.0); K.ellipsoid(bits, hp(0, -0.21, -0.155), (0.05, 0.075, 0.018), MOUTH, 'head', seg=10, rings=6, g=0.5)
    for s in (1, -1):
        for x, y, z, L, u in ((0.062, -0.285, -0.075, 0.1, -1), (0.075, -0.205, -0.19, 0.11, 1), (0.035, -0.3, -0.075, 0.045, -1), (0.09, -0.2, -0.075, 0.06, -1), (0.035, -0.235, -0.19, 0.055, 1)): TG(hp(x * s, y, z), V((0.1 * s, -0.15, u)), L, 0.019, BONE, rings=4, profile=lambda t: 1 - t)
        for k in range(4): TG(hp(0.18 * s, -0.02 + 0.05 * k, -0.05 - 0.02 * k), V((s, 0.5, -0.5)), 0.17, 0.05, FUR, part=hair, bend=V((0, 0.3, -1)), bendk=0.8)       # cheek ruffs
    for j in range(3):
        for k in range(5): u = (k - 2) / 2; TG(hp(0.13 * u, 0.1 + 0.05 * j, 0.17 - 0.1 * j), V((0.45 * u, 1, 0.35 - 0.3 * j)), 0.24, 0.06, FUR, part=hair, bend=V((0, 0.2, -1)), bendk=1.1)
    for s, x in SIDES:
        ua = bh(f'upperarm.{x}'); c = ua + V((0.09 * s, 0, 0.1)); q_ = Quaternion(V((0, 1, 0)), -0.18 * s)      # tall leather plates, standing to a point beside the head
        K.ellipsoid(bits, c, (0.185, 0.27, 0.27), LEATHER, f'upperarm.{x}', rot=q_, seg=16, rings=9, g=0.6)
        TG(c + V((-0.03 * s, 0, 0.08)), V((-0.1 * s, 0.05, 1)), 0.42, 0.2, LEATHER, f'upperarm.{x}', sides=10, rings=8, bend=V((-0.6 * s, 0, 0.2)), bendk=0.5, profile=lambda t: (1 - t ** 1.6) + 0.02)
        ring(bits, c + V((0.05 * s, 0, -0.14)), V((0.35 * s, 0, 1)), 0.2, 0.05, 0.03, LEATHER, f'upperarm.{x}', sides=14)
        tufts(hair, ua + V((0.16 * s, 0, 0.0)), V((s, 0, -0.55)), 0.15, 12, 0.19, 0.06, FUR, f'upperarm.{x}', out=0.5)
        c, d, r = N.around(btree, f'lowerarm.{x}', 0.35); tufts(hair, c, d, r - 0.03, 12, 0.24, 0.06, FUR, f'lowerarm.{x}', out=0.45); c, d, r = N.around(btree, f'lowerarm.{x}', 0.8); ring(bits, c, d, r - 0.012, 0.1, 0.028, LEATHER, f'lowerarm.{x}')
        h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); dd = (e - h).normalized(); claws(f'hand.{x}', e + dd * 0.0 + V((0, 0, 0.0)), dd + V((0, 0, -0.35)), V((0, 1, 0)), 4, 0.27, 0.042, 0.11, 1.5)
        for k in range(3): K.ellipsoid(bits, e + V((0.0, -0.075 + 0.075 * k, 0.035)), (0.05, 0.036, 0.036), HEAD, f'hand.{x}', seg=7, rings=5, g=0.2)
        f_ = bh(f'foot.{x}')
        for k in (-1, 0, 1): TG(V((f_.x + 0.094 * k, f_.y - 0.32, 0.055)), V((0.15 * k, -1, 0.3)), 0.14, 0.042, CLAW, f'toes.{x}', bend=V((0, 0, -1)), bendk=1.3)
        c, d, r = N.around(LT[x], f'lowerleg.{x}', 0.3); tufts(hair, c, V((0, 0, -1)), r - 0.03, 11, 0.22, 0.06, FUR, f'lowerleg.{x}', out=0.5)
    WZ = HP.z + 0.13; N.girdle(bits, btree, WZ, -0.008, 0.1, 0.04, LEATHER, 'hips')
    for k in range(11): 
        a = -1.25 + 0.25 * k; q = V((math.sin(a), -math.cos(a), 0)); loc, _ = K.hit(wtree, V((0, 0, WZ)) + q * 0.8, -q)
        if loc: TG(loc + q * 0.04 + V((0, 0, -0.01)), V((q.x * 0.3, q.y * 0.3, -1)), 0.15, 0.03, BONE, 'hips', rings=5, bend=-q, bendk=0.5)
    hl = N.slot('r'); N.haft(bits, hl, -0.85, 1.02, 0.026, FIN, 'hand.r', wob=0.006, rows=6); d = hl(0, 1, 0) - hl(0, 0, 0)
    K.tongue(bits, hl(0, 0.96, 0), d, 0.42, 0.062, BONE, 'hand.r', sides=6, rings=7, flat=0.35, profile=lambda t: 0.75 + 0.7 * math.sin(t * 2.2) - 1.15 * t ** 1.5); ring(bits, hl(0, 0.98, 0), d, 0.02, 0.1, 0.022, LEATHER, 'hand.r', sides=8)
    for k in range(3): K.tongue(bits, hl(0.0, 0.92 - 0.04 * k, 0), V((0.4 * (k - 1), -0.2, -1)), 0.22, 0.03, FUR, 'hand.r', sides=6, rings=5, flat=0.4)
if GOR:
    for s in (1, -1):
        loc = hp(0.185 * s, -0.235, 0.205); K.ellipsoid(bits, loc, (0.078, 0.05, 0.072), EYE, 'head', seg=12, rings=8, g=1); K.ellipsoid(bits, loc + V((0.004 * s, -0.045, 0)), (0.012, 0.012, 0.05), MOUTH, 'head', seg=6, rings=5, g=0)
        K.ellipsoid(bits, loc + V((0, 0.02, 0.045)), (0.085, 0.06, 0.035), HEAD, 'head', rot=Quaternion(V((0, 1, 0)), -0.3 * s), seg=10, rings=6, g=0.5)       # lids
        root = hp(0.27 * s, 0.03, 0.12)                                             # a fin for an ear: three spines and the web between
        tips = [root + V((0.62 * s, 0.3, 0.42)), root + V((0.42 * s, 0.32, 0.1)), root + V((0.2 * s, 0.24, -0.08))]
        for t_ in tips: TG(root, t_ - root, (t_ - root).length, 0.034, FIN, rings=5)
        pts = [root + V((-0.02 * s, 0, 0.07)), tips[0], tips[0].lerp(tips[1], 0.5) + V((-0.09 * s, -0.02, 0)), tips[1], tips[1].lerp(tips[2], 0.5) + V((-0.09 * s, -0.02, 0)), tips[2], root + V((-0.02 * s, 0, -0.07))]
        n_ = (tips[0] - root).cross(tips[2] - root).normalized() * 0.012; m = len(pts)
        bits.add([p + n_ for p in pts] + [p - n_ for p in pts], [tuple(range(m)), tuple(range(2 * m - 1, m - 1, -1))] + [(i, (i + 1) % m, m + (i + 1) % m, m + i) for i in range(m)], WING, [0, 1, .8, 1, .8, 1, 0] * 2, 'head')
        for k, (x, y, z, L) in enumerate(((0.2, -0.3, 0.02, 0.5), (0.27, -0.2, -0.02, 0.42), (0.16, -0.31, -0.26, 0.3))): TG(hp(x * s, y, z), V((0.8 * s, -0.35, 0.1)), L, 0.024, FIN, bend=V((-0.2 * s, 0, -1)), bendk=2.2, rings=8)        # whiskers
    for k in range(9): u = (k - 4) / 4; TG(hp(0.25 * u, -0.36 + 0.13 * u * u, 0.0), V((0, -0.05, -1)), 0.105 if k % 2 else 0.075, 0.024, BONE, rings=4, profile=lambda t: 1 - t); TG(hp(0.235 * u, -0.35 + 0.12 * u * u, -0.175), V((0, -0.08, 1)), 0.1 if k % 2 == 0 else 0.07, 0.024, BONE, rings=4, profile=lambda t: 1 - t)
    K.ellipsoid(bits, hp(0, -0.17, -0.09), (0.25, 0.17, 0.085), MOUTH, 'head', seg=12, rings=7, g=0.0); K.ellipsoid(bits, hp(0, -0.25, -0.14), (0.13, 0.14, 0.035), GLOW, 'head', seg=10, rings=6, g=0.5)
    for k in range(6):         # a crest of spines from the brow down the back
        p = [hp(0, -0.1, 0.27), hp(0, 0.06, 0.29), hp(0, 0.2, 0.22)][k] if k < 3 else None
        if p is None: loc, _ = K.hit(btree, CH.lerp(SP, (k - 3) / 2) + V((0, 1.5, 0.9)), V((0, -1.5, -0.9))); p = loc
        if p: TG(p, V((0, 0.65, 1)), 0.34 - 0.04 * k, 0.06, CLAW, 'head' if k < 3 else 'chest', bend=V((0, 1, 0)), bendk=0.8, flat=0.6)
    for s, x in SIDES:
        h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); dd = (e - h).normalized(); F = []
        for k in range(4):
            u = (k - 1.5) / 1.5; b0, dr = h.lerp(e, 0.6) + V((0, 0.07 * u, 0)), (dd + V((0, 0.62 * u, -0.1))).normalized(); L = 0.36 - 0.03 * abs(u); TG(b0, dr, L, 0.043, HEAD, f'hand.{x}', rings=5, profile=lambda t: 1 - 0.45 * t); TG(b0 + dr * (L - 0.05), dr, 0.17, 0.03, CLAW, f'hand.{x}', bend=V((0, 0, -1)), bendk=1.0); F.append((b0, b0 + dr * L * 0.72))
        for (a0, a1), (b0, b1) in zip(F, F[1:]):
            m_ = a1.lerp(b1, 0.5) - dd * 0.05; q = [a0, a1, m_, b1, b0]; t_ = V((0, 0, 0.01)); bits.add([p + t_ for p in q] + [p - t_ for p in q], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)] + [(i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)], WING, 0.7, f'hand.{x}')
        f_ = bh(f'foot.{x}')
        for k in (-1, 0, 1): TG(V((f_.x + 0.086 * k, f_.y - 0.3, 0.055)), V((0.3 * k, -1, 0.2)), 0.16, 0.036, CLAW, f'toes.{x}', bend=V((0, 0, -1)), bendk=1.2)
        for k in range(3): c, d, r = N.around(btree, f'upperarm.{x}', 0.3 + 0.28 * k); TG(c + V((0, 0.0, r * 0.8)), V((0.5 * s, 0.3, 1)), 0.13, 0.05, FIN, f'upperarm.{x}', bend=V((s, 0, 0)), bendk=0.8, flat=0.6)
    a, b_, c_ = bh('tail_a'), bt('tail_a'), bt('tail_b')
    TG(a - V((0, 0.12, 0)), V((0, 1, -0.1)), 1.05, 0.17, HEAD, 'tail_a', sides=9, rings=11, bend=V((0, 0, 1)), bendk=0.35, profile=lambda t: (1 - t) ** 0.85)
    for k in range(4): TG(a + V((0, 0.1 + 0.17 * k, 0.12 - 0.035 * k)), V((0, 0.7, 1)), 0.13 - 0.015 * k, 0.04, CLAW, 'tail_a', bend=V((0, 1, 0)), bendk=0.7, flat=0.6)
    for i in range(3): p = K.hit(btree, V((0.09 * (i - 1), -3, HD.z - 0.1 - 0.03 * (i % 2))), V((0, 1, 0)))[0]; p and TG(p + V((0, -0.02, 0)), V((0, -0.4, -1)), 0.14, 0.035, BONE, 'chest')      # a necklace of teeth
if VAL:
    # The helm: a visor over the eyes, two feathered wings swept back from the temples; long pale hair beneath
    prof = [(-0.055, 0.158), (-0.055, 0.172), (0.01, 0.178), (0.07, 0.168), (0.13, 0.13), (0.17, 0.07), (0.19, 0.0)]
    K.lathe(bits, hp(0, 0.022, 0.03), V((0, 0.0, 1)), prof, METAL, 'head', sides=18, wob=lambda a, t: 1.03)
    TG(hp(0, -0.155, 0.06), V((0, -0.25, -1)), 0.15, 0.045, METAL, flat=0.4, rings=5); TG(hp(0, -0.12, 0.13), V((0, -0.35, 1)), 0.2, 0.045, METAL, bend=V((0, 1, 0)), bendk=1.8, rings=7, flat=0.5)
    for s in (1, -1):
        for k in range(5): TG(hp(0.165 * s, 0.0 + 0.012 * k, 0.05 - 0.018 * k), V((0.5 * s, 0.75 + 0.12 * k, 0.95 - 0.34 * k)), 0.4 - 0.045 * k, 0.05, BONE, bend=V((-0.35 * s, 0.4, 0.5)), bendk=0.7, flat=0.28, rings=6, profile=lambda t: 0.6 + 0.9 * t - 1.5 * t ** 3)
        for k in range(3): TG(hp((0.08 + 0.03 * k) * s, 0.02 + 0.03 * k, -0.06), V((0.25 * s, -0.12 + 0.1 * k, -1)), 0.44, 0.05, HAIR, part=hair, bend=V((-0.1 * s, -0.1, -1)), bendk=0.5, profile=lambda t: 1 - 0.8 * t ** 2, flat=0.6)
    for k in range(6): u = (k - 2.5) / 2.5; TG(hp(0.1 * u, 0.13, -0.02), V((0.2 * u, 0.5, -1)), 0.62 - 0.08 * abs(u), 0.06, HAIR, part=hair, bend=V((0, 0.1, -1)), bendk=0.7, profile=lambda t: 1 - 0.8 * t ** 2, flat=0.6, rings=7)
    WZ = HP.z + 0.11; N.girdle(bits, btree, WZ, -0.004, 0.09, 0.034, METAL, 'hips'); f = K.hit(btree, V((0, -2, WZ)), V((0, 1, 0)))[0]; K.ellipsoid(bits, f + V((0, -0.035, 0)), (0.06, 0.03, 0.06), BONE, 'hips', seg=8, rings=6, g=0.9)      # a skull at the belt
    for row, (n_, L, o) in enumerate(((9, 0.34, 0.0), (9, 0.2, 0.022))):
        for k in range(n_):
            a = math.tau * (k + 0.5 * row) / n_; q = V((math.sin(a), -math.cos(a), 0)); loc, _ = K.hit(wtree, V((0, 0, WZ - 0.03)) + q * 0.6, -q)
            if loc: TG(loc + q * (0.008 + o), V((q.x * 0.35, q.y * 0.35, -1)), L, 0.085, METAL if row else CLOTH, 'hips', bend=V((0, 0, -1)), bendk=0.3, flat=0.22, rings=5, profile=lambda t: 1 - 0.8 * max(0, t - 0.5) * 2)
    for s, x in SIDES:
        ua = bh(f'upperarm.{x}')
        for k, (ox, oz, sz) in enumerate(((0.0, 0.05, 1.0), (0.065, 0.015, 0.85))): K.ellipsoid(bits, ua + V((ox * s, 0, oz)), (0.12 * sz, 0.135 * sz, 0.09 * sz), METAL, f'upperarm.{x}', rot=Quaternion(V((0, 1, 0)), (0.3 + 0.3 * k) * s), seg=12, rings=7, g=0.85 - 0.3 * k)
        for k in (-1, 0, 1): TG(ua + V((0.02 * s, 0.05 * k, 0.1)), V((0.6 * s, 0.4 * k + 0.2, 1)), 0.17, 0.03, METAL, f'upperarm.{x}', rings=5, bend=V((0, 0, 1)), bendk=0.4)
        c, d, r = N.around(btree, f'lowerarm.{x}', 0.55); K.lathe(bits, c - d * 0.12, d, [(0, r - 0.01), (0, r + 0.014), (0.2, r + 0.03), (0.2, r - 0.01), (0, r - 0.01)], METAL, f'lowerarm.{x}', sides=12)
        c, d, r = N.around(LT[x], f'lowerleg.{x}', 0.35); L = (bt(f'lowerleg.{x}') - bh(f'lowerleg.{x}')).length; K.lathe(bits, c - d * 0.12, d, [(0, r + 0.0), (0, r + 0.035), (L * 0.55, r * 0.8 + 0.01), (L * 0.55, r * 0.7), (0, r + 0.0)], METAL, f'lowerleg.{x}', sides=12); kp = bh(f'lowerleg.{x}'); K.ellipsoid(bits, kp + V((0, -0.085, 0.0)), (0.06, 0.045, 0.085), METAL, f'lowerleg.{x}', seg=9, rings=6, g=0.9)
        h, e, f_ = bh(f'hand.{x}'), bt(f'hand.{x}'), bh(f'foot.{x}')       # cold fire: round each hand and streaming from the feet
        for k in range(6): a = math.tau * k / 6; TG(h.lerp(e, 0.7) + V((0.03 * s, 0.07 * math.cos(a), 0.07 * math.sin(a))), V((0.5 * s, 0.5 * math.cos(a), 0.9 + 0.4 * math.sin(a))), 0.26 + 0.06 * (k % 2), 0.05, GLOW, f'hand.{x}', bend=V((0, 0.2, 1)), bendk=0.8, rings=5)
        for k in range(4): a = math.tau * k / 4; TG(f_ + V((0.03 * math.cos(a), -0.05 + 0.03 * math.sin(a), -0.12)), V((0.12 * math.cos(a), 0.25 + 0.12 * math.sin(a), -1)), 0.34 + 0.08 * (k % 2), 0.055, GLOW, f'foot.{x}', bend=V((0, 0.6, -0.4)), bendk=0.7, rings=6)
        # The wing: an arm of muscle and down, long blades of feather in three rows, the outermost longest
        A, M_, E = bh(f'wing_a.{x}'), bt(f'wing_a.{x}'), bt(f'wing_b.{x}'); TG(A, M_ - A, (M_ - A).length, 0.075, WING, f'wing_a.{x}', sides=8, rings=6, flat=0.7, profile=lambda t: 1 - 0.2 * t); TG(M_ - (E - M_).normalized() * 0.03, E - M_, (E - M_).length + 0.1, 0.06, WING, f'wing_b.{x}', sides=8, rings=6, flat=0.7, profile=lambda t: 1 - 0.75 * t); K.ellipsoid(bits, M_, (0.075, 0.07, 0.075), WING, f'wing_b.{x}', seg=9, rings=6, g=0.3)
        feather = lambda p, d, L, w, b, o, g0: blade(p + V((0, o, 0)), d.normalized(), L, w, b, g0, s)
        for k in range(8):                            # (few and broad: narrow ones shimmer at the game's distance)
            t = k / 7; b = f'wing_a.{x}' if t < 0.5 else f'wing_b.{x}'; p = A.lerp(M_, t / 0.5) if t < 0.5 else M_.lerp(E, (t - 0.5) / 0.5); fan = V((0.55 - 0.4 * t, 0, 0)) * s      # (the nearest sweep out, the last hang straight down)
            feather(p, fan + V((0, 0.06, -1)), 0.5 + 0.95 * t ** 1.6, 0.16, b, 0.02, 0.35)
            if k % 2 == 0 or t > 0.5: feather(p + V((0, 0, 0.02)), fan * 0.9 + V((0, 0.0, -1)), 0.36 + 0.5 * t ** 1.6, 0.13, b, -0.025, 0.2)
        for k in range(6): t = (k + 0.5) / 6; b = f'wing_a.{x}' if t < 0.5 else f'wing_b.{x}'; p = A.lerp(M_, t / 0.5) if t < 0.5 else M_.lerp(E, (t - 0.5) / 0.5); feather(p + V((0, 0, 0.04)), V(((0.55 - 0.3 * t) * s, -0.12, -1)), 0.25, 0.115, b, -0.05, 0.1)

# ---- New bones keyed into the clips the game plays; the val'kyr sinks to the ground as she dies ----
def key(clip, fn, step=3):
    a = bpy.data.actions[clip]; rig.animation_data_create(); rig.animation_data.action = a
    if a.slots: rig.animation_data.action_slot = a.slots[0]
    f0, f1 = a.frame_range; n = max(4, int(round((f1 - f0) / step)))
    for i in range(n + 1):
        t = i / n
        for bone, (axis, deg) in fn(t).items():
            pb = rig.pose.bones[bone]; q = rig.data.bones[bone].matrix_local.to_quaternion(); pb.rotation_quaternion = q.inverted() @ Quaternion(V(axis), math.radians(deg)) @ q; pb.keyframe_insert('rotation_quaternion', frame=f0 + (f1 - f0) * t)
    rig.animation_data.action = None
    for pb in rig.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0)
S = lambda t, k=1, p=0.0: math.sin(math.tau * (t * k + p))
if VAL:
    flap = lambda A0, A1, B0, B1, k: (lambda t: {**{f'wing_a.{x}': ((0, 1, 0), s * (A0 + A1 * S(t, k))) for s, x in SIDES}, **{f'wing_b.{x}': ((0, 1, 0), s * (B0 + B1 * S(t, k, -0.18))) for s, x in SIDES}})
    key('Idle', flap(4, 9, 4, 12, 1)); key('Running_A', flap(2, 16, 6, 20, 1)); key('Hit_A', lambda t: {**{f'wing_a.{x}': ((0, 0, 1), s * 28 * S(t, 0.5)) for s, x in SIDES}})
    for c in ('Spellcast_Shoot', '1H_Melee_Attack_Chop', '1H_Melee_Attack_Slice_Diagonal'): key(c, lambda t: {f'wing_a.{x}': ((0, 1, 0), s * (-26 * S(min(1, t * 1.2), 0.5) + 4)) for s, x in SIDES})
    key('Death_A', lambda t: {**{f'wing_a.{x}': ((0, 1, 0), s * 46 * ss(0.1, 0.8, t)) for s, x in SIDES}, **{f'wing_b.{x}': ((0, 1, 0), s * 60 * ss(0.15, 0.9, t)) for s, x in SIDES}})
    for name in ('Death_A',):
        for fc in bpy.data.actions[name].layers[0].strips[0].channelbags[0].fcurves:
            if fc.data_path == 'pose.bones["hips"].location' and fc.array_index == 1:
                f1 = fc.keyframe_points[-1].co.x
                for kp in fc.keyframe_points: dz = LIFT * float(ss(0.0, 0.6, kp.co.x / f1)); kp.co.y -= dz; kp.handle_left.y -= dz; kp.handle_right.y -= dz
if GOR:
    for c, k, a in (('Idle', 1, 9), ('Running_A', 1, 16), ('Spellcast_Shoot', 1, 12), ('Hit_A', 1, 14), ('Death_A', 0.5, 14)): key(c, lambda t: {'tail_a': ((0, 0, 1), a * S(t, k)), 'tail_b': ((0, 0, 1), a * 1.4 * S(t, k, -0.15))})

parts = [body, head] + legs + [bits.build()] + ([hair.build()] if hair.verts else [])
if GOR:      # the tail's far half on its own bone
    o = next(p for p in parts if p.name.startswith('bits')); ga, gb = o.vertex_groups['tail_a'], o.vertex_groups.get('tail_b') or o.vertex_groups.new(name='tail_b'); y0 = bt('tail_a').y
    for v in o.data.vertices:
        if any(g.group == ga.index for g in v.groups): w = float(ss(y0 - 0.12, y0 + 0.12, v.co.y)); ga.add([v.index], 1 - w, 'REPLACE'); gb.add([v.index], w, 'REPLACE')

def paint(b):
    z, x, y, ax = b.z, b.x, b.y, b.ax; n = b.noise(5.0); n2 = b.noise(13.0, 2, 6); fr = ss(0.0, 0.5, b.front); hz, hy = z - HC.z, y - HC.y; one = np.ones_like(b.pos)
    bone = b.horn(rgb(104, 82, 58), rgb(214, 194, 150), rgb(250, 240, 212)); claw = b.horn(rgb(58, 44, 40), rgb(140, 116, 94), rgb(220, 204, 172))
    if GEI:
        skin = b.hide(rgb(44, 48, 34), rgb(134, 142, 98), rgb(192, 196, 146), 6.0); skin = mix(skin, rgb(96, 60, 56), ss(0.58, 0.75, n2) * 0.45)
        rib = line(np.mod((z - CH.z) + 0.25 * ax, 0.06) - 0.03, 0.012) * ss(0.02, 0.05, ax) * ss(0.24, 0.16, ax) * ss(SP.z - 0.05, SP.z + 0.06, z) * fr; skin = mix(skin, rgb(44, 44, 36), rib * 0.8) * b.occ
        thread = rgb(116, 158, 132); hood = b.hide(rgb(22, 22, 24), rgb(66, 66, 66), rgb(108, 106, 102), 7.0); st = line(np.mod(z, 0.075) - 0.037, 0.009) * ss(0.045, 0.038, ax); hood = mix(mix(hood, rgb(14, 12, 12), line(x, 0.007)), thread, st * 0.9)      # a seam from crown to chin, laced
        hood = mix(hood, rgb(70, 14, 12), ss(0.085, 0.06, np.sqrt(x ** 2 + hz ** 2)) * fr); cloth = b.hide(rgb(18, 17, 18), rgb(52, 48, 48), rgb(90, 84, 80), 8.0)
        band = b.hide(rgb(70, 62, 46), rgb(166, 154, 118), rgb(208, 198, 160), 9.0); rope = b.hide(rgb(70, 46, 24), rgb(178, 134, 78), rgb(226, 186, 122), 9.0) * (0.82 + 0.25 * np.sin((z * 1.0 + x + y) * 190))
        lg = np.where(z > bh('lowerleg.l').z + 0.02, cloth, skin); base = np.where(z < HP.z + 0.1, cloth, skin); cowl = (ax < 0.33 + 0.05 * np.sin(y * 40)) & (z > CH.z - 0.02 + 0.05 * np.sin(x * 38)); lace = line(np.mod(ax * 0.8 + y * 0.6, 0.17) - 0.08, 0.008) * line(np.mod(z, 0.05) - 0.025, 0.02); base = np.where(cowl, mix(cloth * 1.25, thread, lace * 0.8), base)
        return b.layer(base, ((LEGS, lg), (HEAD, hood), (CLOTH, cloth), (HAIR, band), (FIN, rope), (CLAW, claw), (BONE, bone), (LEATHER, b.hide(rgb(26, 16, 12), rgb(82, 50, 32), rgb(126, 82, 54), 8.0)), (EYE, mix(mix(rgb(196, 60, 30), rgb(255, 222, 130), ss(0.05, 0.034, np.hypot(x, hz))), rgb(90, 8, 4), ss(1.0, 0.7, np.hypot(x / 0.013, hz / 0.032)) * ss(0.1, 0.4, b.front)) * one)))
    if WOL:
        fur = b.fur(rgb(26, 20, 20), rgb(86, 64, 52), rgb(146, 116, 92), 13.0); pale = b.fur(rgb(96, 82, 72), rgb(192, 176, 154), rgb(238, 228, 206), 13.0)
        belly = ss(0.24, 0.12, ax + 0.04 * (n - 0.5)) * fr * ss(HP.z, HP.z + 0.12, z); base = mix(fur, b.hide(rgb(120, 92, 78), rgb(206, 178, 148), rgb(238, 216, 186)) * b.occ, belly)
        ab = (line(ax, 0.01) + line(np.mod(z - HP.z, 0.115) - 0.057, 0.009) * ss(0.13, 0.08, ax)) * belly; base = mix(base, rgb(112, 80, 66), np.clip(ab, 0, 1) * 0.5)
        mask = np.exp(-((hz - 0.045 - 0.12 * np.maximum(0, ax - 0.09)) / 0.042) ** 4) * ss(0.12, 0.02, hy) + ss(0.0, 0.09, hy) * ss(0.05, 0.1, hz + 0.5 * hy); hd = mix(pale, b.fur(rgb(20, 16, 18), rgb(52, 42, 40), rgb(98, 80, 72), 14.0), np.clip(mask, 0, 1))      # a white face, a dark band across the eyes
        hd = mix(hd, rgb(14, 8, 10), np.exp(-(((ax - 0.082) / 0.03) ** 2 + ((hz - 0.045) / 0.02) ** 2)) * fr * 0.6)
        lea = b.hide(rgb(28, 24, 28), rgb(76, 68, 72), rgb(128, 116, 116), 6.0); stitch = line(np.mod(y + 0.35 * z, 0.13) - 0.065, 0.007); tick = line(np.mod(z * 1.0 - 0.3 * y, 0.034) - 0.017, 0.007) * ss(0.026, 0.02, np.abs(np.mod(y + 0.35 * z, 0.13) - 0.065)); lea = mix(mix(lea, rgb(24, 18, 26), stitch * 0.9), rgb(210, 190, 150), tick * 0.55)
        pants = b.hide(rgb(30, 24, 24), rgb(82, 68, 62), rgb(128, 108, 94), 8.0); lg = np.where(z > bh('lowerleg.l').z + 0.03, pants, fur); base = np.where(z < HP.z + 0.1, pants, base); lg = mix(lg, rgb(196, 170, 126), line(np.mod(z, 0.1) - 0.05, 0.007) * ss(0.03, 0.02, np.abs(ax - bh('lowerleg.l').x - 0.02)) * fr * (z > bh('lowerleg.l').z))
        return b.layer(base, ((LEGS, lg), (HEAD, hd), (FUR, fur), (LEATHER, lea), (BONE, bone), (CLAW, claw), (MOUTH, np.where(hy < -0.275, rgb(20, 14, 18) * one, mix(rgb(120, 22, 18), rgb(220, 96, 84), b.g * 2) * one)), (FIN, mix(rgb(62, 40, 26), rgb(136, 96, 60), b.strands(12.0, 4)) * b.occ), (EYE, rgb(236, 226, 190) * one)))
    if GOR:
        blue, lt, dk = rgb(104, 116, 34), rgb(190, 192, 78), rgb(34, 42, 14); skin = b.hide(dk, blue, lt, 5.0); skin = mix(skin, rgb(62, 78, 26), ss(0.56, 0.66, n2) * 0.7 * (1 - fr))
        belly = ss(0.23, 0.13, ax) * fr * ss(HP.z - 0.05, HP.z + 0.08, z); bl_ = b.hide(rgb(92, 96, 62), rgb(166, 166, 116), rgb(212, 208, 158)) * (1 - 0.12 * ss(0.6, 0.95, np.sin(z * 75))); base = mix(skin, bl_, belly) * b.occ;
        lip = ss(0.03, 0.0, np.abs(np.abs(hz + 0.08) - 0.095)) * ss(-0.2, -0.28, hy); hd = mix(skin, bl_, ss(-0.1, -0.2, hz) * fr); hd = mix(hd, rgb(96, 116, 60), lip * 0.7) * b.occ
        web = mix(rgb(84, 92, 28), rgb(188, 164, 62), b.g) * (0.85 + 0.2 * n) * b.occ; web = mix(web, rgb(190, 130, 50), ss(0.75, 1.0, b.g) * 0.5)
        return b.layer(base, ((LEGS, skin * b.occ), (HEAD, np.where((np.abs(hy) < 0.45) & (np.abs(hz) < 0.45) & (ax < 0.42), hd, skin * b.occ)), (WING, web), (FIN, mix(dk, rgb(150, 156, 56), b.g + 0.2) * b.occ), (BONE, bone), (CLAW, claw), (MOUTH, mix(rgb(96, 34, 14), rgb(14, 8, 8), 1 - b.g) * one), (GLOW, mix(rgb(170, 70, 24), rgb(244, 140, 62), ss(-0.2, 0.9, b.up)) * one), (EYE, mix(rgb(214, 170, 40), rgb(255, 240, 130), ss(0, 0.8, b.up)) * one)))
    skin = b.hide(rgb(84, 104, 140), rgb(178, 200, 220), rgb(228, 240, 248), 6.0) * b.occ; plate = b.metal(rgb(28, 34, 62), rgb(112, 132, 172)); plate = mix(plate, rgb(216, 200, 150), ss(0.82, 0.95, b.g) * 0.6)
    lea = b.hide(rgb(18, 20, 38), rgb(48, 54, 88), rgb(86, 96, 138), 7.0) * b.occ; neck = CH.z + 0.185 - 0.4 * np.clip(0.11 - ax, 0, 1); top = (ax < 0.215) & (z < neck); trim = mix(lea, rgb(214, 196, 140), ss(0.014, 0.008, np.abs(z - neck + 0.008))); mid_ = (z < CH.z + 0.02) & (z > SP.z + 0.03) & (ax < 0.11) & (b.front > 0.1)
    base = np.where(top, np.where(mid_, skin, trim), skin); base = np.where(z < SP.z, lea, base); kz = bh('lowerleg.l').z; lg = np.where(z < kz + 0.1, lea, skin); lg = mix(lg, rgb(214, 196, 140), line(z - kz - 0.1, 0.01)); lg = np.where(z > HP.z - 0.05, lea, lg)
    hd = mix(skin, rgb(92, 70, 128), np.exp(-((ax / 0.04) ** 2 + ((hz + 0.092) / 0.014) ** 2)) * fr * 0.85); hd = np.where(hz > 0.0, rgb(16, 20, 40) * one, hd)
    vane = 0.5 + 0.5 * np.sin((x * 1.6 + z) * 120); wing = mix(rgb(112, 136, 184), rgb(226, 238, 250), ss(0.1, 0.75, b.g)); wing = mix(wing, rgb(140, 190, 240), ss(0.86, 1.0, b.g) * 0.7) * (0.9 + 0.12 * vane) * b.occ
    return b.layer(base, ((LEGS, lg), (HEAD, hd), (HAIR, b.fur(rgb(126, 144, 178), rgb(206, 218, 234), rgb(246, 250, 255), 14.0)), (METAL, plate), (CLOTH, b.hide(rgb(22, 26, 56), rgb(58, 74, 130), rgb(104, 126, 184))), (BONE, mix(rgb(150, 168, 200), rgb(244, 248, 255), b.g) * b.occ), (WING, wing), (GLOW, mix(rgb(210, 250, 255), rgb(70, 170, 255), b.g) * one)))
N.finish(FORM, parts, paint, glow=[EYE, GLOW], strength=0.6 if not VAL else 0.8,
         warp=(lambda ps: N.grow(ps, 'head', HD + V((0, 0.08, 0.1)), (1.5, 1.42, 1.25))) if GOR else (lambda ps: N.grow(ps, 'head', HD, (0.86, 0.86, 0.95))) if GEI else None)
