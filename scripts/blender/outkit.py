# What Outland's walkers share (outfolk.py, outbrutes.py), on top of elemkit.py and northkit.py: a body in metaballs on
# KayKit's Barbarian rig, its proportions given by the mob, and the pieces that dress it, each measured off that body.
import bpy, math
import numpy as np
from mathutils import Quaternion
import elemkit as K, northkit as N
from elemkit import V, Part, rgb, mix, ss
from northkit import R, bh, bt, ring, around

SIDES = ((1, 'l'), (-1, 'r'))
# Part ids: 1 the body, 2 the legs, 5 the eyes; the rest are each mob's own
LEGS, HAIR, CLOTH, EYE, CLAW, METAL, LEATHER, HEAD, FUR, GLOW, BONE, WING, FIN, MOUTH = 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15
rot = lambda axis, a: Quaternion(V(axis), a)


class Man:
    """The rig in the mob's proportions and its body: `leg` and `arm` lengthen the bones, `w` `ak` `lk` thicken the trunk,
    arms and legs, `hk` `fk` size the hands and feet, `bend` stoops the rest pose, `wide` spreads the legs, `belly` and
    `hump` add those, `digi` pushes the knees on and the heels back, `bones(eb)` adds bones, `more(man, metaball)` flesh."""
    def __init__(m, kk, out, name, leg=1.5, lift=0, sh=0.28, arm=1.2, w=1.0, ak=1.0, lk=1.0, hk=1.0, fk=1.0, bend=None, wide=1.0, belly=0.0, hump=0.0,
                 digi=0.0, waist=1.0, fingers=0, toes=3, bones=None, more=None, female=False, body_ratio=0.075, leg_ratio=0.1, spine=1.0):
        K.SHOULDER, K.ARM_K = sh, arm; m.rig = K.load(kk, out, f'{name}_Rig'); m.name = name; m.fk, m.lk, m.hk = fk, lk, hk
        def shape(eb):
            z0, z1 = eb['foot.l'].head.z, eb['upperleg.l'].head.z; up = (z1 - z0) * (leg - 1); h0 = eb['hips'].head.z
            for b in eb:
                n = b.name.split('.')[0]
                if n in ('root', 'Rig') or 'IK' in n and 'elbow' not in n and 'hand' not in n or 'control' in n: continue
                for p in (b.head, b.tail):
                    if 'foot' in n or 'toe' in n: p.z += lift
                    elif n in ('upperleg', 'lowerleg'): p.z = z0 + (p.z - z0) * leg + lift
                    else: p.z = h0 + (p.z - h0) * spine + up + lift
                if n in ('upperleg', 'lowerleg', 'foot', 'toes'):
                    for p in (b.head, b.tail): p.x *= wide
            if bones: bones(eb)
        N.edit(shape)
        for pb in m.rig.pose.bones: pb.rotation_mode = 'QUATERNION'
        if bend: N.stoop(bend)
        m.CH, m.SP, m.HP, m.HD = CH, SP, HP, HD = bh('chest'), bh('spine'), bh('hips'), bh('head')
        print('BONES', {n: tuple(round(x, 2) for x in bh(n)) for n in ('hips', 'spine', 'chest', 'head', 'upperarm.l', 'lowerarm.l', 'hand.l', 'upperleg.l', 'lowerleg.l', 'foot.l')})
        mb, mbo = K.family('body', 0.02); mid = CH.lerp(HD, 0.5); m.up = (HD - CH).normalized(); f = m.up.cross(V((1, 0, 0))); m.fwd = f = f if f.y < 0 else -f; m.mid = mid
        bl = lambda c, r, *a, **k: K.blob(mb, c, r, *a, **k)
        sx = sh / 0.3 if sh > 0.3 else 1.0
        for s, x in SIDES:
            if female: bl(mid + V((0.085 * s, 0, -0.03)) + f * 0.12, 0.112, 1, 0.95, 0.95); bl(mid + V((0.1 * s, 0.03, 0)), 0.145, 1.05, 0.95, 1.1); bl(HD + V((0.1 * s, 0.03, -0.05)), 0.08, 1.4, 0.95, 0.7)
            else: bl(mid + V((0.14 * s * w * sx, 0, -0.02)) + f * 0.11 * w, 0.175 * w, 1.15, 0.85, 0.9); bl(mid + V((0.15 * s * w * sx, 0, 0)) - f * 0.08, 0.19 * w, 1.05, 1, 1.1); bl(SP.lerp(CH, 0.7) + V((0.15 * s * w, 0.02, 0)), 0.145 * w * (0.5 + 0.5 * waist), 0.9, 1, 1.25)
            ua, ue, la, le, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}')
            bl(ua + V((0.03 * s, 0, 0.02)), (0.12 if female else 0.17) * ak); K.tube(mb, ua, ue, 0.12 * ak, 0.1 * ak, 5); bl(ua.lerp(ue, 0.6) + V((0, 0, 0.02 * ak)), 0.115 * ak, 1.25, 1.05, 0.95)
            K.tube(mb, la, le, 0.105 * ak, 0.09 * ak, 5); bl(la.lerp(le, 0.4) + V((0, 0, 0.02)), 0.125 * ak, 1.25, 1, 0.95); bl(ha.lerp(he, 0.55), 0.11 * hk, 1.1, 1.1, 0.75, stiff=3)
            for k in range(fingers): u = (k - (fingers - 1) / 2) / max(1, (fingers - 1) / 2); q = he + V((0.0, 0.09 * hk * u, 0)); bl(q, 0.045 * hk, 1.2, 0.95, 0.9); bl(q + V((0.055 * s * hk, 0.01 * u, -0.05 * hk)), 0.04 * hk)
            if fingers: bl(ha.lerp(he, 0.5) + V((0.02 * s, -0.13 * hk, -0.04 * hk)), 0.045 * hk, 1.3, 1, 1)
        bl(SP.lerp(CH, 0.35), 0.225 * w * waist * (0.72 if female else 1), 1.08, 0.88, 1.12); bl(HP + V((0, 0, 0.05)), 0.225 * (0.86 if female else w * 0.98 * (0.4 + 0.6 * waist)), 1.12, 0.95, 0.9); bl(HD, 0.125 * (0.7 if female else min(w, 1.15)), 1, 1, 1.1)
        if belly: bl(SP.lerp(CH, 0.2) + V((0, -0.11 * belly, 0)), 0.23 * belly, 1.12, 0.95, 1.05)
        if hump: bl(CH.lerp(HD, 0.5) - f * 0.14 * hump, 0.2 * hump, 1.3, 1, 1)
        if more: more(m, bl)
        m.body = K.to_mesh(mbo, 'body', voxel=0.014 * max(1, w * 0.85), ratio=body_ratio, smooth_it=4)
        K.soft_weights(m.body, ['hips', 'spine', 'chest', 'head'] + [f'{n}.{x}' for n in ('upperarm', 'lowerarm', 'hand') for x in 'lr'], t0={'upperarm.l': 0.3, 'upperarm.r': 0.3}, bias={'head': 1.7})
        m.legs = []
        for s, x in SIDES:
            ua, ue, la, le, fa = bh(f'upperleg.{x}'), bt(f'upperleg.{x}'), bh(f'lowerleg.{x}'), bt(f'lowerleg.{x}'), bh(f'foot.{x}'); lm, lo = K.family(f'leg.{x}', 0.018); kn = V((0.02 * s * wide, -0.02 - 0.1 * digi, 0)); an = V((0, 0.1 * digi, 0.05 * digi))
            K.tube(lm, ua, ue + kn, 0.17 * lk, 0.12 * lk, 7); K.blob(lm, ua.lerp(ue, 0.4) + V((0.03 * s, -0.03, 0)), 0.145 * lk, 1, 0.95, 1.25); K.blob(lm, ue + kn, 0.1 * lk)
            K.tube(lm, la + kn, le + an, 0.115 * lk, 0.088 * lk, 6); K.blob(lm, la.lerp(le, 0.4) + V((0.01 * s, 0.045 * lk, 0)), 0.11 * lk, 1, 0.95, 1.25)
            if digi: K.tube(lm, le + an, V((fa.x, fa.y - 0.1, 0.09)), 0.085 * lk, 0.09 * lk, 4)
            if lift: K.tube(lm, fa, fa + V((0, -0.06, -0.16)), 0.075 * fk, 0.045 * fk, 5)
            else:
                K.blob(lm, V((fa.x, fa.y - 0.06, 0.07 * fk)), 0.12 * fk, 1.05, 1.5, 0.55)
                for k in range(toes): q = k - (toes - 1) / 2; K.blob(lm, V((fa.x + 0.075 * q * fk, fa.y - 0.2 * fk, 0.05 * fk)), 0.055 * fk, 0.9, 1.6, 0.8)
                if not toes: K.blob(lm, V((fa.x, fa.y - 0.17 * fk, 0.06 * fk)), 0.1 * fk, 1.0, 1.4, 0.6)
            leg_ = K.to_mesh(lo, f'leg.{x}', voxel=0.015 * max(1, lk * 0.85), ratio=leg_ratio, smooth_it=3)
            for a in leg_.data.attributes['pid'].data: a.value = LEGS
            K.soft_weights(leg_, ['hips', f'upperleg.{x}', f'lowerleg.{x}', f'foot.{x}', f'toes.{x}'], t0={f'upperleg.{x}': 0.15}); m.legs.append(leg_)
        m.btree, m.wtree = K.surface([m.body]), K.surface([m.body] + m.legs); m.LT = {'l': K.surface([m.legs[0]]), 'r': K.surface([m.legs[1]])}
        m.bits, m.hair, m.extra = Part('bits'), Part('hair'), []

    # ---- The head: `sculpt(hb)` lays its metaballs from its own middle HC, scaled by k ----
    def head(m, at, sculpt, k=1.0, voxel=0.012, ratio=0.13, smooth=3, res=0.014):
        m.HC, m.hs = m.HD + V(at), k; m.hp = lambda x, y, z: m.HC + V((x, y, z)) * k; hm, ho = K.family('head', res)
        sculpt(lambda x, y, z, r, *a, **q: K.blob(hm, m.hp(x, y, z), r * k, *a, **q)); m.headm = K.to_mesh(ho, 'head', voxel=voxel * k, ratio=ratio, smooth_it=smooth)
        for a in m.headm.data.attributes['pid'].data: a.value = HEAD
        K.rigid(m.headm, 'head'); m.htree = K.surface([m.headm])
    def eyes(m, x, z, r, turn=0.0, pid=EYE):
        for s in (1, -1):
            loc = K.hit(m.htree, m.hp(x * s, -3, z), V((0, 1, 0)))[0]
            if loc: K.ellipsoid(m.bits, loc + V((0, 0.004, 0)), tuple(q * m.hs for q in r), pid, 'head', rot=rot((0, 1, 0), turn * s), seg=10, rings=6, g=1)
    def tg(m, p, d, L, w, pid, bone='head', part=None, **k): K.tongue(part or m.bits, V(p), V(d), L, w, pid, bone, **{'sides': 6, 'rings': 6, **k})
    def ball(m, c, r, pid, bone, turn=None, g=0.5, seg=12, rings=8, **k): K.ellipsoid(m.bits, V(c), r if isinstance(r, tuple) else (r, r, r), pid, bone, rot=turn, seg=seg, rings=rings, g=g, **k)

    # ---- What dresses it ----
    def claws(m, L, w, n=4, spread=0.1, droop=1.0, pid=CLAW, thumb=True):
        for s, x in SIDES:
            h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); d = (e - h).normalized()
            for k in range(n): u = (k - (n - 1) / 2) / max(1, (n - 1) / 2); m.tg(e + V((0, u * spread, 0)), d + V((0, 0.35 * u, 0)), L * (1 - 0.12 * abs(u)), w, pid, f'hand.{x}', bend=V((0, 0, -1)), bendk=droop)
            if thumb: m.tg(h.lerp(e, 0.4) + V((0, -0.1 * m.hk, 0)), d * 0.5 + V((0, -1, 0)), L * 0.7, w, pid, f'hand.{x}', bend=d, bendk=1.0)
    def toeclaws(m, L, w, n=3, pid=CLAW, lift=0.2):
        for s, x in SIDES:
            f = bh(f'foot.{x}')
            for k in range(n): q = k - (n - 1) / 2; m.tg(V((f.x + 0.078 * q * m.fk, f.y - 0.27 * m.fk, 0.055 * m.fk)), (0.2 * q, -1, lift), L, w, pid, f'toes.{x}', bend=V((0, 0, -1)), bendk=1.2)
    def on(m, bone, t): return around(m.LT[bone[-1]] if 'leg' in bone else m.btree, bone, t)
    def cuff(m, bone, t0, t1, out0, out1, pid, th=0.022, sides=13, wob=None):
        """A tube round a limb from t0 to t1 along it, standing `out` proud at each end (a bracer, a greave, a sleeve)."""
        (a, d, ra), (b, _, rb) = m.on(bone, t0), m.on(bone, t1); L = (b - a).length; K.lathe(m.bits, a, b - a, [(0, ra + out0 - th), (0, ra + out0), (L, rb + out1), (L, rb + out1 - th), (0, ra + out0 - th)], pid, bone, sides=sides, wob=wob)
    def belt(m, dz, h, pid, off=-0.008, th=0.034): N.girdle(m.bits, m.btree, m.HP.z + dz, off, h, th, pid, 'hips', far=1.4)
    def front(m, x, z, tree=None):
        loc = K.hit(tree or m.btree, V((x, -4, z)), V((0, 1, 0)))[0]; return loc
    def at(m, a, z, tree=None, far=2.0, c=(0, 0)):
        """The skin at angle a round the body (0 the front, + to his left) and height z, and the way out of it."""
        q = V((math.sin(a), -math.cos(a), 0)); loc, n = K.hit(tree or m.btree, V((c[0], c[1], z)) + q * far, -q); return loc, q
    def skirt(m, z0, z1, r0, r1, pid, n=22, rows=5, wave=0.02, folds=7, ry=1.0, legs=0.6, gap=0.0, y0=0.0, name='skirt', flare=1.0):
        """A robe's skirt from z0 down to z1, following the legs as it falls; `gap` leaves the front open that far (rad)."""
        p = Part(name); W = []; vs, gs, fs = [], [], []
        for inner in (1.0, 0.93):
            for i in range(rows):
                t = i / (rows - 1); r = r0 + (r1 - r0) * t ** flare
                for k in range(n + 1):
                    a = gap + (math.tau - 2 * gap) * k / n; d = V((math.sin(a), -math.cos(a) * ry, 0)).normalized(); o = V((0, y0, z0 + (z1 - z0) * t)); loc = K.hit(m.wtree, o + d * 1.4, -d)[0]; q = max(r * (1 + wave * t * math.sin(a * folds)), (loc - o).length + 0.025 if loc else 0) * inner; vs.append(V((math.sin(a) * q, y0 - math.cos(a) * q * ry, z0 + (z1 - z0) * t))); gs.append(1 - t)
                    wl = min(1, max(0, 0.5 + vs[-1].x / 0.3)); lg = legs * t; W.append((1 - lg, lg * wl, lg * (1 - wl)))
        o0 = rows * (n + 1)
        for i in range(rows - 1):
            for k in range(n): a, b = i * (n + 1) + k, (i + 1) * (n + 1) + k; fs += [(a, a + 1, b + 1, b), (o0 + a, o0 + b, o0 + b + 1, o0 + a + 1)]
        for k in range(n): a = (rows - 1) * (n + 1) + k; fs.append((a, a + 1, o0 + a + 1, o0 + a)); fs.append((k + 1, k, o0 + k, o0 + k + 1))
        for i in range(rows - 1):
            for k in (0, n): a, b = i * (n + 1) + k, (i + 1) * (n + 1) + k; fs.append((a, b, o0 + b, o0 + a))
        p.add(vs, fs, pid, gs, None); o = p.build(); g = [o.vertex_groups.new(name=q) for q in ('hips', 'upperleg.l', 'upperleg.r')]
        for i, w in enumerate(W):
            for q, v in zip(g, w):
                if v > 0.01: q.add([i], v, 'REPLACE')
        if z1 < 0.2 and not gap and not getattr(m, 'slimmed', False):      # (a robe to the ground: the legs in it slimmed, or a stride puts a thigh through the cloth)
            m.slimmed = True
            for leg, x in zip(m.legs, 'lr'):
                a, b, c = bh(f'upperleg.{x}'), bh(f'lowerleg.{x}'), bh(f'foot.{x}')
                for v in leg.data.vertices:
                    z = v.co.z; k = 0.5 * min(1, max(0, (z - z1 - 0.06) / 0.1))
                    if z < z0 + 0.05: q = a.lerp(b, min(1, max(0, (a.z - z) / (a.z - b.z)))) if z > b.z else b.lerp(c, min(1, (b.z - z) / (b.z - c.z))); v.co.x += (q.x - v.co.x) * k; v.co.y += (q.y - v.co.y) * k
        m.extra.append(o); return o
    def shell(m, s, x, c, r, pid, turn=0.35, g=0.6, bone=None, seg=14, rings=8):
        """A pauldron's plate laid on the shoulder: c its middle from the joint across and back, and how far it stands off the skin."""
        u = bh(f'upperarm.{x}'); p = V((u.x + c[0] * s, u.y + c[1], 0)); top = K.hit(m.btree, p + V((0, 0, 5)), V((0, 0, -1)))[0]
        m.ball(V((p.x, p.y, (top.z if top else u.z + 0.1) - r[2] * 0.35 + c[2])), r, pid, bone or f'upperarm.{x}', rot((0, 1, 0), turn * s), g, seg, rings)
    def band(m, z, h, pid, bone, off=-0.004, th=0.016, most=0.36, n=24, tilt=0.0):
        """A wrapping round the trunk at height z, kept off the arms."""
        vs, fs = [], []; cy = m.SP.lerp(m.HD, max(0, min(1, (z - m.SP.z) / (m.HD.z - m.SP.z)))).y
        for k in range(n):
            a = math.tau * k / n; q = V((math.sin(a), -math.cos(a), 0)); zz = z + tilt * math.sin(a); loc, _ = K.hit(m.btree, V((0, cy, zz)), q); r = min(most, (loc - V((0, cy, zz))).length if loc else 0.24) + off
            for dz, dr in ((-h / 2, 0), (-h / 2, th), (h / 2, th), (h / 2, 0)): vs.append(V((0, cy, zz + dz)) + q * (r + dr))
        for k in range(n):
            for j in range(4): fs.append((k * 4 + j, k * 4 + (j + 1) % 4, ((k + 1) % n) * 4 + (j + 1) % 4, ((k + 1) % n) * 4 + j))
        m.bits.add(vs, fs, pid, 0.5, bone)
    def staff(m, y0, y1, r, pid, side='r', **k): hl = N.slot(side); N.haft(m.bits, hl, y0, y1, r, pid, f'hand.{side}', **k); return hl
    def blade(m, hl, prof, pid, side='r', th=0.02, n0=0):
        """A blade in the hand's plane: prof = [(x left edge, x right edge, y)] from the hilt up."""
        vs, gs, fs = [], [], []; n = len(prof)
        for i, (a, b, y) in enumerate(prof): c = (a + b) / 2; vs += [hl(a, y, 0), hl(c, y, th), hl(b, y, 0), hl(c, y, -th)]; gs += [1.0, 0.35, 0.85, 0.35]
        for i in range(n - 1):
            for k in range(4): fs.append((i * 4 + k, i * 4 + (k + 1) % 4, i * 4 + 4 + (k + 1) % 4, i * 4 + 4 + k))
        fs += [(0, 1, 2, 3), tuple(n * 4 - 1 - k for k in range(4))]; m.bits.add(vs, fs, pid, gs, f'hand.{side}')

    def paint(m, form, painter, glow=(EYE,), strength=0.6):
        parts = [m.body] + ([m.headm] if hasattr(m, 'headm') else []) + m.legs + m.extra + [p.build() for p in (m.bits, m.hair) if p.verts]
        N.finish(form, parts, painter, glow=list(glow), strength=strength)


def key(clip, fn, step=3):
    """Extra bones keyed into one of the rig's clips: fn(t 0..1) gives {bone: (axis, degrees)}."""
    rig = K.rig; a = bpy.data.actions[clip]; rig.animation_data_create(); rig.animation_data.action = a
    if a.slots: rig.animation_data.action_slot = a.slots[0]
    f0, f1 = a.frame_range; n = max(4, int(round((f1 - f0) / step)))
    for i in range(n + 1):
        t = i / n
        for bone, (axis, deg) in fn(t).items():
            pb = rig.pose.bones[bone]; pb.rotation_mode = 'QUATERNION'; q = rig.data.bones[bone].matrix_local.to_quaternion(); pb.rotation_quaternion = q.inverted() @ Quaternion(V(axis), math.radians(deg)) @ q; pb.keyframe_insert('rotation_quaternion', frame=f0 + (f1 - f0) * t)
    rig.animation_data.action = None
    for pb in rig.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0)
S = lambda t, k=1, p=0.0: math.sin(math.tau * (t * k + p))
