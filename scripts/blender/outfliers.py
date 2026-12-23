# Outland's creatures that no pack has a skeleton for, in the broad Burning Crusade style: each on a rig of its own made
# here, a smooth metaball body with what grows on it, one painted atlas, and five keyed clips (Idle, Run, Bite, Hit, Death):
#
#   ravager      an upright, hunched thing of plates and spines, a horned beast's head hung before it, borne on four long
#                legs that end in blades.
#   netherray    a hovering slug under a folded shell, a light in its brow, fangs, two blade fins for arms, a tail that
#                curls up and splits into bulbs.
#   sporebat     a hood like a manta's arched over a burning underside, the face at its front edge, tendrils trailing with
#                lit tips.
#   marshstrider a star-crested stalk on ribbon legs, two lit bulbs hung beneath its head.
#   dragonhawk   an upright serpent with a butterfly's feathered wings, a beaked head trailing long plumes.
#   moth         a furred silkwing: four veined wings, feathered feelers, a horn between the eyes.
#   windroc      Nagrand's great eagle, wings spread, its tail trailing long ribbons of feather.
#
#   python scripts/blender/outfliers.py <unused> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import bpy, math, sys, os, random
import numpy as np
from mathutils import Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K, northkit as N, dragonkit as D
from elemkit import V, Part, rgb, mix, ss
from dragonkit import merge, sm
SKIN, EYE, HEAD, FUR, HORN, WING, WING2, GLOW, SPIKE, TOOTH, MOUTH, LEG, SHELL = 1, 5, 9, 3, 4, 6, 7, 10, 11, 12, 13, 14, 15
BONE_ = 16; R = random.Random(9); SIDES = ((1, 'L'), (-1, 'R')); X_, Y_, Z_ = (1, 0, 0), (0, 1, 0), (0, 0, 1); rad = math.radians; TAU = math.tau
rot = lambda axis, a: Quaternion(V(axis), a)
S = lambda t, k=1, p=0.0: math.sin(TAU * (t * k + p))
one = lambda p: np.ones_like(p.pos)


class Own:
    """A rig from [(bone, head, tail, parent)], one-sided names given once with '.*' and mirrored; the body fleshed by `flesh(blob, tube)`."""
    def __init__(o, form, bones, flesh, soft=None, pos=0.16, voxel=0.018, ratio=0.12, ao=0.2, smooth=4, power=4, bias=None):
        o.form = form; K.OUT = OUT; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); K.scene = bpy.context.scene; K.POS, K.AO_DIST = pos, ao
        arm = bpy.data.armatures.new(f'{form}_Rig'); K.rig = o.rig = bpy.data.objects.new(f'{form.capitalize()}_Rig', arm); K.link(o.rig); o.J = {}
        def make(eb):
            for n, h, t, p in [('root', (0, 0, 0), (0, 0.3, 0), None)] + bones:
                for s, x in (SIDES if '*' in n else ((1, ''),)):
                    m = lambda q: V((q[0] * s, q[1], q[2])); e = eb.new(n.replace('*', x)); e.head, e.tail = m(h), m(t); e.use_connect = False
                    if p: e.parent = eb[p.replace('*', x)]
        N.edit(make); o.rig.data.pose_position = 'REST'; bpy.context.view_layer.update(); o.names = [b.name for b in o.rig.data.bones if b.name != 'root']; o.seg = K.seg
        mb, mo = K.family('body', 0.022); flesh(lambda c, r, *a, **k: K.blob(mb, V(c), r, *a, **k), lambda a, b, ra, rb, n=6, **k: K.tube(mb, V(a), V(b), ra, rb, n, **k)); o.body = K.to_mesh(mo, 'body', voxel=voxel, ratio=ratio, smooth_it=smooth)
        K.soft_weights(o.body, soft or o.names, power=power, bias=bias); o.bt = K.surface([o.body]); o.bits, o.extra = Part('bits'), []
    def tg(o, p, d, L, w, pid, bone, **k): K.tongue(o.bits, V(p), V(d), L, w, pid, bone, **{'sides': 6, 'rings': 6, **k})
    def ball(o, c, r, pid, bone, turn=None, g=0.5, seg=12, rings=8): K.ellipsoid(o.bits, V(c), r if isinstance(r, tuple) else (r,) * 3, pid, bone, rot=turn, seg=seg, rings=rings, g=g)
    def path(o, pts, radii, pid, bone, sides=8, flat=1.0, n0=X_, g0=0.0, g1=1.0):
        vs, gs, fs, bn = [], [], [], []; n = len(pts); pts = [V(p) for p in pts]
        for i, (p, r) in enumerate(zip(pts, radii)):
            t = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized(); sd = V(n0).cross(t).normalized(); nn = t.cross(sd).normalized()
            for k in range(sides): a = TAU * k / sides; vs.append(p + (sd * math.cos(a) + nn * math.sin(a) * flat) * r); gs.append(g0 + (g1 - g0) * i / (n - 1)); bn.append(bone if isinstance(bone, str) else bone[min(len(bone) - 1, i * len(bone) // n)])
        fs = [(i * sides + k, i * sides + (k + 1) % sides, (i + 1) * sides + (k + 1) % sides, (i + 1) * sides + k) for i in range(n - 1) for k in range(sides)] + [tuple(range(sides))[::-1], tuple(range((n - 1) * sides, n * sides))]; o.bits.add(vs, fs, pid, gs, bn)
    def sheet(o, lead, trail, n, m, pid, bones, th=0.012, camber=0.0, up=(0, 0, 1), split=0.5, soft=0.12, scallop=0.0, ribs=0, name='wing', g=None):
        """A wing's skin between two edges (each a function of 0..1 out along the span), weighted softly from bones[0] to bones[1] about `split`."""
        p = Part(name); vs, gs, W = [], [], []; u = V(up)
        for side in (1, -1):
            for i in range(n + 1):
                t = i / n; a, b = V(lead(t)), V(trail(t)); b = a.lerp(b, 1 - scallop * abs(math.sin(math.pi * ribs * t)) if ribs else 1)
                for j in range(m + 1): c = j / m; vs.append(a.lerp(b, c) + u * (camber * math.sin(math.pi * c) + side * th * (1 - 0.7 * c))); gs.append(g(t, c) if g else c); W.append(float(sm((t - split + soft) / (2 * soft))))
        k0 = (n + 1) * (m + 1); id_ = lambda i, j, s: s * k0 + i * (m + 1) + j; fs = []
        for i in range(n):
            for j in range(m): fs += [(id_(i, j, 0), id_(i + 1, j, 0), id_(i + 1, j + 1, 0), id_(i, j + 1, 0)), (id_(i, j, 1), id_(i, j + 1, 1), id_(i + 1, j + 1, 1), id_(i + 1, j, 1))]
            fs += [(id_(i, 0, 0), id_(i, 0, 1), id_(i + 1, 0, 1), id_(i + 1, 0, 0)), (id_(i, m, 0), id_(i + 1, m, 0), id_(i + 1, m, 1), id_(i, m, 1))]
        for j in range(m): fs += [(id_(0, j, 0), id_(0, j + 1, 0), id_(0, j + 1, 1), id_(0, j, 1)), (id_(n, j, 0), id_(n, j, 1), id_(n, j + 1, 1), id_(n, j + 1, 0))]
        p.add(vs, fs, pid, gs, None); q = p.build(); ga, gb = q.vertex_groups.new(name=bones[0]), q.vertex_groups.new(name=bones[-1]) if len(bones) > 1 else None
        for i, w in enumerate(W):
            if gb is None: ga.add([i], 1, 'REPLACE'); continue
            if w < 0.99: ga.add([i], 1 - w, 'REPLACE')
            if w > 0.01: gb.add([i], w, 'REPLACE')
        o.extra.append(q)
    def eyes(o, x, y, z, r, bone='head', d=(0.8, -0.6, 0.1)):
        for s, _ in SIDES:
            q = V((d[0] * s, d[1], d[2])).normalized(); loc = K.hit(o.bt, V((x * s, y, z)) + q * 0.6, -q)[0]; loc and o.ball(loc, r, EYE, bone, g=1, seg=10, rings=6)
    def paint(o, painter, glow=(EYE,), strength=0.5): N.finish(o.form, [o.body] + o.extra + ([o.bits.build()] if o.bits.verts else []), painter, glow=list(glow), strength=strength)
    def clips(o, idle, run, bite, hit, death, frames=(48, 20, 24, 12, 30)):
        P = D.Poser(o.rig); o.rig.data.pose_position = 'POSE'
        for n, f, fn in zip(('Idle', 'Run', 'Bite', 'Hit', 'Death'), frames, (idle, run, bite, hit, death)): D.key_clip(o.rig, n, f, fn, P)
        o.rig.animation_data.action = None; o.rig.data.pose_position = 'REST'
        for pb in o.rig.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0)


def curve(ps, n):
    ps = [V(p) for p in ps]; ps = [ps[0] * 2 - ps[1]] + ps + [ps[-1] * 2 - ps[-2]]; out = []
    for k in range(n):
        t = k / (n - 1) * (len(ps) - 3); i = min(int(t), len(ps) - 4); t -= i; a, b, c, d = ps[i:i + 4]; out.append((b * 2 + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * t * t + (b * 3 - a - c * 3 + d) * t ** 3) * 0.5)
    return out
def line(*pts): return lambda t: curve(pts, 33)[min(32, int(round(t * 32)))]
rt = lambda ax, deg: (ax, rad(deg))
def pose(**k): return {n.replace('_', '.', 1) if n[-2:] in ('_L', '_R') else n: (v if isinstance(v, tuple) else (v, None)) for n, v in k.items()}
def flyer(o, wings, tail=(), tamp=7, idle_flap=16, run_flap=30, fall=1.0, lunge=0.45, bob=0.06, idle_beats=2, run_beats=1, droop=0, jaw=None, lie=0, tail_ax=Z_, rest=0, wing_fall=0):
    """The five clips of a hoverer: `wings` [(bone without its side, share of the beat, lag)], `tail` a chain that ripples."""
    def beat(a, t, k, off=0.0):
        d = {}
        for b, sh, lag in wings:
            for s, x in SIDES: d[f'{b}.{x}'] = ([(Y_, rad(-s * (a * sh * S(t, k, -lag) + off * sh)))], None)
        return d
    def wave(a, t, k=1, lift=0.0): return {b: ([(tail_ax, rad(a * (0.5 + 0.5 * i / max(1, len(tail) - 1)) * S(t, k, -0.12 * i))), (X_, rad(lift))], None) for i, b in enumerate(tail)}
    J = lambda a: {jaw: ([(X_, rad(a))], None)} if jaw else {}
    idle = lambda t: merge(beat(idle_flap, t, idle_beats, rest), wave(tamp, t), J(4 + 3 * S(t)), {'hips': ([(X_, rad(2 * S(t)))], (0, 0, bob * S(t, idle_beats, 0.25))), 'head': ([(X_, rad(3 * S(t, 1, 0.2)))], None)})
    run = lambda t: merge(beat(run_flap, t, run_beats, rest), wave(tamp * 1.5, t, 1, 2), J(6), {'hips': ([(X_, rad(9))], (0, 0, bob * S(t, run_beats, 0.25))), 'head': ([(X_, rad(-8))], None)})
    def bite(t):
        w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge(beat(0, t, 1, rest + 34 * w - 22 * h), wave(tamp, t), J(32 * sm(t / 0.4) * (1 - sm((t - 0.5) / 0.06)) + 3), {'hips': ([(X_, rad(-16 * w + 22 * h))], (0, 0.2 * w - lunge * h, 0.14 * w - 0.1 * h)), 'head': ([(X_, rad(-14 * w + 14 * h))], None)})
    def hit(t): e = math.sin(math.pi * sm(t)); return merge(beat(0, t, 1, rest + 24 * e), wave(tamp + 12 * e, t), J(18 * e), {'hips': ([(X_, rad(-14 * e)), (Z_, rad(12 * e))], (0, 0.16 * e, 0)), 'head': ([(Z_, rad(16 * e))], None)})
    def death(t): k = sm(t / 0.75) ** 1.4; u = sm(t / 0.2) * (1 - sm((t - 0.2) / 0.3)); return merge(beat(14 * (1 - k), t, 3, rest * (1 - k) + 26 * u + wing_fall * k), wave(5, t, 1, droop * k), J(22 * k), {'hips': ([(X_, rad(-12 * u + lie * k)), (Y_, rad(16 * k))], (0, 0, 0.08 * u - fall * k)), 'head': ([(X_, rad(16 * k)), (Z_, rad(14 * k))], None)})
    o.clips(idle, run, bite, hit, death)


def ravager():
    # (its legs: out flat from the hips to the knee, then a blade from above the knee to the ground; `a`, the great scythe arms held before its chest)
    LG = {'f': [(0.18, -0.1, 0.95), (0.62, -0.32, 0.98), (1.08, -0.55, 1.02), (1.28, -0.72, 0.0)], 'b': [(0.18, 0.2, 0.95), (0.5, 0.55, 1.0), (0.82, 0.98, 1.0), (0.98, 1.28, 0.0)], 'a': [(0.24, -0.14, 1.5), (0.5, -0.5, 1.28), (0.5, -0.92, 1.62), (0.36, -1.22, 0.12)]}
    sp = [(0, 0.1, 1.0), (0, 0.22, 1.4), (0, 0.2, 1.85), (0, -0.04, 2.22), (0, -0.32, 2.3)]
    B = [('hips', sp[0], sp[1], 'root'), ('chest', sp[1], sp[2], 'hips'), ('neck', sp[2], sp[3], 'chest'), ('head', sp[3], (0, -0.8, 2.12), 'neck'), ('jaw', (0, -0.22, 2.14), (0, -0.66, 1.98), 'head'), ('tail', (0, 0.1, 0.98), (0, 0.42, 0.55), 'hips')]
    for q, J in LG.items(): B += [(f'{q}1.*', J[0], J[1], 'hips'), (f'{q}2.*', J[1], J[2], f'{q}1.*'), (f'{q}3.*', J[2], J[3], f'{q}2.*')]
    def flesh(bl, tb):
        bl((0, 0.08, 1.08), 0.26, 1.1, 1.05, 0.95); bl((0, 0.12, 1.4), 0.27, 1.05, 1, 1.1); bl((0, 0.12, 1.72), 0.31, 1.05, 1.05, 1.1); bl((0, 0.02, 2.02), 0.28, 1.05, 1.05, 0.95); bl((0, -0.12, 1.55), 0.22, 1.0, 0.8, 1.5); tb((0, 0.1, 1.0), (0, 0.38, 0.6), 0.2, 0.06)
        tb((0, -0.12, 2.2), (0, -0.3, 2.25), 0.21, 0.2, 4); bl((0, -0.36, 2.26), 0.19, 1, 1, 0.95); tb((0, -0.4, 2.24), (0, -0.78, 2.14), 0.17, 0.11, 5); bl((0, -0.8, 2.15), 0.105, 1, 0.9, 1)
        tb((0, -0.28, 2.1), (0, -0.66, 1.99), 0.1, 0.07, 5)
        for s, _ in SIDES:
            bl((0.1 * s, -0.36, 2.35), 0.075, 1, 1.5, 0.8)
            for J, r in ((LG['f'], 1.05), (LG['b'], 0.95), (LG['a'], 1.2)): q = [V((p[0] * s, p[1], p[2])) for p in J]; tb(q[0], q[1], 0.115 * r, 0.075 * r, 14); bl(q[1], 0.09 * r); tb(q[1], q[2], 0.08 * r, 0.075 * r, 15)
    o = Own('ravager', B, flesh, ratio=0.11, bias={'jaw': 1.4}); tg = o.tg
    for s, x in SIDES:
        for q, w in (('f', 0.2), ('b', 0.16), ('a', 0.24)):
            J = [V((p[0] * s, p[1], p[2])) for p in LG[q]]; d = J[3] - J[2]; b = f'{q}3.{x}'; tg(J[2] - d * 0.32, d, d.length * 1.32, w, HORN, b, flat=0.36, sides=6, rings=9, profile=lambda t: 0.04 + 4.2 * t if t < 0.22 else 0.97 * (1 - (t - 0.22) / 0.78) ** 0.75)
            for k in range(3 if q != 'a' else 1): c = J[1].lerp(J[2], 0.25 + 0.3 * k); tg(c, (0.35 * s, 0.35, 1), 0.2, 0.05, SPIKE, f'{q}2.{x}', bend=V((0, 0.4, 0)), bendk=0.5)
        tg((0.12 * s, -0.24, 2.4), (0.45 * s, 0.7, 0.75), 0.66, 0.075, HORN, 'head', bend=V((0, -0.3, 1)), bendk=0.9, rings=8); tg((0.085 * s, -0.62, 1.99), (0.5 * s, -0.9, 0.25), 0.42, 0.06, HORN, 'jaw', bend=V((-0.2 * s, 0.1, 1)), bendk=1.9, rings=8); tg((0.16 * s, -0.3, 2.22), (0.8 * s, 0.9, 0.1), 0.34, 0.06, SPIKE, 'head', flat=0.5)
        for k in range(4): tg((0.075 * s * (1 - 0.1 * k), -0.52 - 0.09 * k, 2.08 - 0.02 * k), (0.1 * s, -0.1, -1), 0.11 + 0.05 * (k == 3), 0.022, TOOTH, 'head', rings=4)
        for i in range(5): z = 1.22 + 0.2 * i; c = K.hit(o.bt, V((1.0 * s, 0.32, z)), V((-s, -0.25, 0)))[0]; c and tg(c - V((0.03 * s, 0, 0)), (0.55 * s, 0.9, 0.35), 0.3 + 0.04 * i, 0.085, SPIKE, 'hips' if i < 1 else 'chest' if i < 4 else 'neck', flat=0.55)
    for i in range(8): t = i / 7; c0 = V((0, 0.0, 1.15)).lerp(V((0, -0.1, 2.0)), t); d = V((0, 1, 0.15 + 0.9 * t)).normalized(); c = K.hit(o.bt, c0 + d * 1.2, -d)[0]; c and tg(c - d * 0.05, d + V((0, 0, 0.5)), 0.3 + 0.28 * math.sin(math.pi * t), 0.1, SPIKE, 'hips' if t < 0.2 else 'chest' if t < 0.65 else 'neck', flat=0.55, bend=V((0, 0.2, 1)), bendk=0.5)
    for i in range(6):        # the belly's plates
        z = 1.15 + 0.15 * i; f = K.hit(o.bt, V((0, -2, z)), V((0, 1, 0)))[0]; f and o.ball(f + V((0, 0.03, 0)), (0.17 + 0.015 * i, 0.06, 0.085), SHELL, 'hips' if i < 2 else 'chest', rot(X_, 0.25), 0.6)
    for k in range(3): tg((0.05 * (k - 1), 0.34, 0.66), (0.3 * (k - 1), 0.7, -1), 0.45, 0.06, SPIKE, 'tail', bend=V((0, 0.4, -1)), bendk=0.6)
    o.eyes(0.1, -0.44, 2.3, (0.03, 0.045, 0.028))
    C = dict(d=(40, 8, 14), m=(136, 26, 26), l=(216, 80, 52), dark=(24, 11, 19))
    def paint(p):
        sk = p.hide(rgb(*C['d']), rgb(*C['m']), rgb(*C['l']), 5.0) * p.occ; bands = ss(0.3, 0.75, np.sin(p.z * 34 + 3 * p.noise(4.0))); sk = mix(sk, rgb(*C['dark']), bands * ss(0.0, 0.5, -p.front) * 0.7); leg = ss(0.34, 0.5, np.hypot(p.x, p.y * 0.7)); sk = mix(sk, rgb(*C['dark']) * 1.6, leg * ss(0.35, 0.7, p.noise(5.0)) * 0.6)
        hd = ss(-0.12, -0.2, p.y) * ss(1.88, 1.95, p.z) * ss(0.35, 0.3, p.ax); sk = mix(sk, rgb(40, 8, 12), hd * np.exp(-(((p.ax - 0.1) / 0.05) ** 2 + ((p.z - 2.3) / 0.045) ** 2)) * 0.8)
        return p.layer(sk, ((HORN, p.horn(rgb(70, 16, 20), rgb(206, 62, 40), rgb(44, 16, 26))), (SPIKE, p.horn(rgb(120, 24, 24), rgb(58, 18, 28), rgb(30, 14, 24))), (SHELL, mix(rgb(60, 10, 14), rgb(236, 110, 70), ss(-0.6, 0.6, p.up)) * p.occ), (TOOTH, p.horn(rgb(170, 140, 90), rgb(240, 226, 190), rgb(255, 250, 230))), (EYE, rgb(255, 220, 90) * one(p))))
    o.paint(paint)
    def legs(fn): return {f'{q}{i}.{x}': (r, None) for s, x in SIDES for q in 'fba' for i, r in fn(q, s, x).items()}
    def idle(t): return merge({'hips': ([], (0, 0, 0.025 * S(t))), 'chest': ([rt(X_, 3 * S(t))], None), 'neck': ([rt(Z_, 7 * S(t))], None), 'head': ([rt(X_, 4 * S(t, 1, 0.2))], None), 'jaw': ([rt(X_, 8 + 6 * S(t, 2))], None), 'tail': ([rt(Z_, 8 * S(t))], None)}, legs(lambda q, s, x: {1: [rt(X_, 5 * S(t, 1, 0.1 * s))], 3: [rt(X_, 5 * S(t, 1, 0.25))]} if q == 'a' else {1: [rt(Y_, s * 2 * S(t))], 2: [rt(Y_, -s * 3 * S(t))]}))
    def run(t):
        def f(q, s, x):
            if q == 'a': return {1: [rt(X_, 12 * S(t, 1, 0.25 * s))], 3: [rt(X_, 10 + 8 * S(t, 1, 0.25 * s))]}
            ph = (0 if (q == 'f') == (x == 'L') else 0.5); a = S(t, 1, ph); lift = max(0, S(t, 1, ph + 0.25)); return {1: [rt(Z_, -s * 20 * a), rt(Y_, -s * 20 * lift)], 2: [rt(Y_, s * 16 * lift)], 3: [rt(Y_, s * 14 * lift)]}
        return merge({'hips': ([rt(X_, 5), rt(Y_, 3 * S(t))], (0, 0, 0.05 * S(t, 2))), 'neck': ([rt(X_, 6)], None), 'head': ([rt(X_, -6)], None), 'jaw': ([rt(X_, 12)], None), 'tail': ([rt(Z_, 14 * S(t))], None)}, legs(f))
    def bite(t):
        w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.66) / 0.34))
        return merge({'hips': ([rt(X_, -10 * w + 12 * h)], (0, 0.14 * w - 0.32 * h, 0.05 * w - 0.05 * h)), 'chest': ([rt(X_, -10 * w + 20 * h)], None), 'neck': ([rt(X_, -10 * w + 16 * h)], None), 'jaw': ([rt(X_, 30 * w + 6)], None)}, legs(lambda q, s, x: {1: [rt(X_, -46 * w + 12 * h), rt(Y_, -s * 14 * w)], 2: [rt(X_, -26 * w + 10 * h)], 3: [rt(X_, -30 * w + 22 * h)]} if q == 'a' else {1: [rt(X_, -4 * h)]}))
    def hit(t): e = math.sin(math.pi * sm(t)); return merge({'hips': ([rt(X_, -8 * e)], (0, 0.14 * e, -0.03 * e)), 'chest': ([rt(X_, -10 * e), rt(Z_, 12 * e)], None), 'neck': ([rt(Z_, 14 * e)], None), 'jaw': ([rt(X_, 24 * e)], None)}, legs(lambda q, s, x: {1: [rt(Y_, -s * 6 * e)]}))
    def death(t): k = sm(t / 0.7); return merge({'hips': ([rt(Y_, 30 * k)], (0.1 * k, 0, -0.78 * k)), 'chest': ([rt(X_, 22 * k)], None), 'neck': ([rt(X_, 26 * k)], None), 'jaw': ([rt(X_, 22 * k)], None)}, legs(lambda q, s, x: {1: [rt(Y_, -s * 34 * k - 30 * k)], 2: [rt(Y_, s * 62 * k)], 3: [rt(Y_, s * 44 * k)]}))
    o.clips(idle, run, bite, hit, death)


FORMS = {}
def form(f): FORMS[f.__name__] = f; return f


@form
def netherray():
    T = [(0, 0.95, 1.4), (0, 1.4, 1.34), (0, 1.85, 1.36), (0, 2.3, 1.55)]; W = [(0.5, -0.4, 1.3), (1.15, -0.42, 1.46), (1.95, 0.12, 1.1)]
    B = [('hips', (0, 0.35, 1.42), (0, -0.4, 1.42), 'root'), ('head', (0, -0.62, 1.42), (0, -1.45, 1.26), 'hips'), ('jaw', (0, -0.85, 1.24), (0, -1.38, 1.06), 'head')] + [(f'tail_{i}', T[i], T[i + 1], f'tail_{i - 1}' if i else 'hips') for i in range(3)] + [('wing.*', W[0], W[1], 'hips'), ('tip.*', W[1], W[2], 'wing.*')]
    def flesh(bl, tb):
        tb((0, -0.5, 1.4), T[0], 0.32, 0.13, 8, sx=1.2); tb(T[0], T[1], 0.13, 0.08); tb(T[1], T[2], 0.08, 0.055); tb(T[2], T[3], 0.055, 0.04)
        tb((0, -0.6, 1.44), (0, -1.12, 1.36), 0.27, 0.2, 5); bl((0, -1.24, 1.3), 0.17, 1.0, 1.15, 0.9); tb((0, -0.8, 1.22), (0, -1.28, 1.06), 0.15, 0.1, 5)      # (a long skull, jaw hung open under it)
        for s, _ in SIDES: bl((0.13 * s, -1.02, 1.5), 0.085, 1, 1.7, 0.8); bl((0.17 * s, -0.95, 1.28), 0.08, 1, 1.4, 1)
    o = Own('netherray', B, flesh, ratio=0.12); tg = o.tg
    o.ball((0, -1.02, 1.6), (0.085, 0.17, 0.085), GLOW, 'head', rot(X_, 0.35), 1)
    # the shell: hard-edged halves, collared out at the shoulders and swept back to a point, a narrower crest over them
    for s, x in SIDES:
        for rows, pid, bone in (([((0.05, -0.92, 1.62), (0.27, -0.98, 1.72), (0.4, -0.86, 1.46)), ((0.05, -0.62, 1.74), (0.5, -0.74, 2.02), (0.84, -0.5, 1.5)), ((0.05, -0.05, 1.8), (0.42, -0.1, 1.86), (0.95, 0.1, 1.24)), ((0.05, 0.55, 1.68), (0.3, 0.5, 1.68), (0.62, 0.72, 1.2)), ((0.02, 1.2, 1.5), (0.08, 1.2, 1.49), (0.16, 1.32, 1.36))], SHELL, 'hips'),
                                ([((0.0, -0.9, 1.78), (0.1, -0.88, 1.74), (0.17, -0.84, 1.62)), ((0.0, -0.6, 2.04), (0.16, -0.56, 1.96), (0.28, -0.5, 1.74)), ((0.0, -0.05, 2.06), (0.17, 0.0, 1.98), (0.3, 0.05, 1.78)), ((0.0, 0.6, 1.86), (0.1, 0.6, 1.8), (0.18, 0.62, 1.66))], WING, 'hips')):
            vs, gs, fs = [], [], []; n, m = len(rows), 3
            for inner in (0, 1):
                for i, row in enumerate(rows):
                    for j, (px, py, pz) in enumerate(row): vs.append(V((px * s, py, pz)) - (V((0.05 * s * (j > 0), 0, 0.05)) if inner else V((0, 0, 0)))); gs.append(((0.35, 1.0, 0.1)[j]) if not inner else 0.0)
            q = lambda i, j, k: k * n * m + i * m + j
            for i in range(n - 1):
                for j in range(m - 1): fs += [(q(i, j, 0), q(i, j + 1, 0), q(i + 1, j + 1, 0), q(i + 1, j, 0)), (q(i, j, 1), q(i + 1, j, 1), q(i + 1, j + 1, 1), q(i, j + 1, 1))]
                for j in (0, m - 1): g_ = (q(i, j, 0), q(i, j, 1), q(i + 1, j, 1), q(i + 1, j, 0)); fs.append(g_ if j else g_[::-1])
            for i in (0, n - 1):
                for j in range(m - 1): g_ = (q(i, j, 0), q(i, j, 1), q(i, j + 1, 1), q(i, j + 1, 0)); fs.append(g_ if i else g_[::-1])
            if s < 0: fs = [f[::-1] for f in fs]
            o.bits.add(vs, fs, pid, gs, bone)
        o.path([V((p.x * s, p.y, p.z)) for p in curve([W[0], (0.8, -0.5, 1.42), W[1], (1.6, -0.25, 1.36), W[2], (2.15, 0.35, 0.92)], 12)], [0.13, 0.16, 0.17, 0.16, 0.15, 0.15, 0.15, 0.145, 0.13, 0.1, 0.06, 0.01], LEG, [f'wing.{x}'] * 6 + [f'tip.{x}'] * 6, flat=0.28, n0=(0, 0.3, 1))
        tg((0.3 * s, -0.82, 1.22), (0.35 * s, -0.75, -0.8), 0.78, 0.075, LEG, 'head', flat=0.45, bend=V((-0.35 * s, 0.1, -1)), bendk=1.2, rings=8)
        for k in range(5): tg((0.15 * s * (1 - 0.16 * k), -1.08 - 0.075 * k, 1.2), (0.08 * s, -0.15, -1), 0.13 + 0.05 * (k % 2), 0.032, TOOTH, 'head', rings=4)
        for k in range(4): tg((0.1 * s * (1 - 0.2 * k), -1.06 - 0.08 * k, 1.1), (0.05 * s, -0.2, 1), 0.12, 0.026, TOOTH, 'jaw', rings=4)
        tg((0.05 * s, -1.33, 1.02), (0.05 * s, -0.5, -1), 0.3, 0.05, TOOTH, 'jaw', bend=V((0, 0.3, -0.4)), bendk=0.5)
        # its tail's three streamers, trailing straight back
        P0 = V(T[1]); d = V((0.32 * s, 1, 0.28)); tg(P0, d, 0.85, 0.045, SKIN, 'tail_1', profile=lambda t: 1 - 0.45 * t); e = P0 + d.normalized() * 0.92; o.ball(e, (0.08, 0.19, 0.06), FUR, 'tail_1', V((0, 1, 0)).rotation_difference(d.normalized()), 0.9, 9, 7)
        for k in range(2): o.ball((0.13 * s, -1.12 - 0.09 * k, 1.44 - 0.07 * k), (0.026, 0.045, 0.022), EYE, 'head', rot(X_, 0.3), 1, 8, 6)
    d = V((0, 1, 0.45)); o.ball(V(T[3]) + d * 0.12, (0.1, 0.24, 0.07), FUR, 'tail_2', V((0, 1, 0)).rotation_difference(d.normalized()), 0.9, 9, 7)
    o.eyes(0.13, -1.0, 1.46, (0.035, 0.055, 0.028))
    def paint(p):
        sk = p.hide(rgb(26, 14, 52), rgb(78, 54, 134), rgb(146, 116, 204), 4.5) * p.occ; sk = mix(sk, rgb(196, 140, 210) * p.occ, ss(0.1, -0.7, p.up) * 0.4); sk = mix(sk, rgb(30, 8, 30), ss(1.24, 1.18, p.z) * ss(-0.9, -1.0, p.y) * ss(0.5, 0.9, p.up) * 0.8)
        sh = mix(rgb(96, 50, 134), rgb(224, 206, 236), ss(0.1, 0.95, p.g)) * (0.82 + 0.3 * p.noise(5.0)) * p.occ; cr = mix(rgb(112, 36, 128), rgb(226, 120, 214), ss(0.2, 0.95, p.g)) * (0.8 + 0.3 * p.noise(6.0)) * p.occ
        return p.layer(sk, ((SHELL, sh), (WING, cr), (LEG, mix(rgb(84, 52, 140), rgb(26, 16, 62), p.g) * (0.85 + 0.25 * p.noise(6.0)) * p.occ), (TOOTH, p.horn(rgb(190, 160, 150), rgb(244, 230, 214), rgb(255, 252, 246))), (FUR, mix(rgb(150, 50, 140), rgb(255, 150, 220), ss(-0.5, 0.8, p.up)) * p.occ), (GLOW, rgb(226, 206, 255) * one(p)), (EYE, rgb(206, 180, 255) * one(p))))
    o.paint(paint, glow=(EYE, GLOW)); flyer(o, [('wing', 1, 0), ('tip', 0.9, 0.12)], ['tail_0', 'tail_1', 'tail_2'], tamp=8, idle_flap=13, run_flap=24, fall=1.0, jaw='jaw', wing_fall=20)


@form
def sporebat():
    A = [(0, -0.95, 1.95), (0, -0.55, 2.3), (0, 0.0, 2.4), (0, 0.5, 2.2), (0, 0.75, 1.75), (0, 0.8, 1.2), (0, 0.7, 0.7)]
    B = [('hips', A[3], A[2], 'root'), ('head', A[1], A[0], 'hips'), ('tail_0', A[3], A[4], 'hips'), ('tail_1', A[4], A[5], 'tail_0'), ('tail_2', A[5], A[6], 'tail_1'), ('wing.*', (0.22, -0.1, 2.32), (0.75, -0.05, 2.12), 'hips'), ('tip.*', (0.75, -0.05, 2.12), (1.15, 0.0, 1.7), 'wing.*')]
    def flesh(bl, tb):
        tb(A[1], A[2], 0.22, 0.25, 5, sx=1.05, sz=0.8); tb(A[2], A[3], 0.25, 0.22, 5, sx=1.0, sz=0.8); tb(A[3], A[4], 0.2, 0.13); tb(A[4], A[5], 0.13, 0.085); tb(A[5], A[6], 0.085, 0.06); tb(A[1], (0, -0.85, 2.05), 0.22, 0.2, 4); bl((0, -0.94, 1.92), 0.2, 1.05, 0.85, 1.15); bl((0, -0.92, 1.76), 0.12, 1, 0.9, 1.1)
    o = Own('sporebat', B, flesh, ratio=0.12); tg = o.tg
    for s, x in SIDES:
        L = line((0.05 * s, -0.8, 2.22), (0.55 * s, -0.75, 2.12), (1.05 * s, -0.35, 1.78), (1.25 * s, 0.0, 1.5)); Tr = line((0.05 * s, 0.75, 2.02), (0.5 * s, 0.6, 1.95), (0.95 * s, 0.35, 1.66), (1.25 * s, 0.05, 1.5)); o.sheet(L, Tr, 12, 7, WING, [f'wing.{x}', f'tip.{x}'], th=0.03, camber=0.2, scallop=0.1, ribs=3)
        o.ball((0.1 * s, -1.08, 1.94), (0.07, 0.04, 0.1), EYE, 'head', rot(Y_, 0.35 * s), 1)
        for k in range(3): tg((0.15 * s, -0.78 + 0.14 * k, 1.95 + 0.04 * k), (0.4 * s, 0.1, -1), 0.4 - 0.07 * k, 0.045, SKIN, 'head', bend=V((0, 0.4, -1)), bendk=0.6)
    for i in range(6): c = V(A[1]).lerp(V(A[3]), i / 5); z = K.hit(o.bt, V((0, c.y, 4)), V((0, 0, -1)))[0]; [o.ball((z.x + q, z.y, z.z - 0.03 * abs(q) * 10), (0.055, 0.075, 0.03), FUR, 'hips', g=1, seg=8, rings=5) for q in ((-0.15, 0.15) if i % 2 else (0,))] if z else None
    for k, (dx, dy, L, b, i) in enumerate(((0.35, 0.2, 0.75, 'tail_2', 6), (-0.35, 0.2, 0.7, 'tail_2', 6), (0.0, -0.3, 0.85, 'tail_2', 6), (0.15, 0.6, 0.6, 'tail_2', 6), (0.5, 0.2, 0.42, 'tail_1', 5), (-0.5, 0.3, 0.42, 'tail_1', 5), (-0.4, -0.2, 0.38, 'tail_0', 4))): p0 = V(A[i]) + V((0, 0, 0.05)); d = V((dx, dy, -1)); pts = curve([p0, p0 + d * L * 0.5, p0 + d * L + V((0.1 * dx, 0.1, 0))], 7); o.path(pts, [0.055, 0.05, 0.045, 0.04, 0.036, 0.032, 0.03], SKIN, b, sides=6); o.ball(pts[-1], (0.055, 0.055, 0.09), GLOW, b, g=1, seg=8, rings=6)
    o.ball((0, -0.35, 2.12), (0.3, 0.42, 0.12), GLOW, 'hips', g=0.5); o.ball((0, 0.25, 2.06), (0.24, 0.3, 0.12), GLOW, 'hips', rot(X_, -0.4), 0.5)
    def paint(p):
        n = p.noise(6.0); sk = p.hide(rgb(20, 50, 60), rgb(60, 134, 132), rgb(140, 210, 182), 5.0) * p.occ; sk = mix(sk, rgb(96, 50, 120) * p.occ, ss(1.9, 1.0, p.z) * 0.75); un = ss(0.1, -0.5, p.up)
        wg = mix(rgb(44, 118, 116), rgb(118, 196, 156), 0.4 * p.g + 0.5 * n); wg = mix(wg, rgb(196, 226, 90), ss(0.62, 0.72, p.noise(4.0, 2, 12)) * 0.9); wg = mix(wg, rgb(140, 70, 150), ss(0.85, 1.0, p.g) * 0.7); wg = mix(wg, mix(rgb(255, 120, 40), rgb(40, 190, 150), ss(0.35, 1.0, p.ax)), un * 0.92) * (0.65 + 0.35 * p.occ)
        return p.layer(sk, ((WING, wg), (FUR, rgb(236, 240, 96) * p.occ), (GLOW, mix(rgb(255, 96, 40), rgb(255, 190, 90), ss(0.3, 0.7, n)) * one(p)), (EYE, rgb(255, 150, 50) * one(p))))
    o.paint(paint, glow=(EYE, GLOW)); flyer(o, [('wing', 1, 0), ('tip', 1.2, 0.14)], ['tail_0', 'tail_1', 'tail_2'], tamp=9, idle_flap=14, run_flap=26, fall=1.55, droop=22, tail_ax=X_, idle_beats=1, bob=0.09)


@form
def marshstrider():
    LG = [(0.1, 0.0, 2.2), (0.62, 0.0, 2.02), (0.74, 0.0, 1.05), (0.5, 0.0, 0.0)]; Bk = [(0, 0.1, 2.2), (0, 0.42, 1.95), (0, 0.5, 1.0), (0, 0.42, 0.0)]
    B = [('hips', (0, 0, 2.1), (0, 0, 2.42), 'root'), ('head', (0, 0, 2.45), (0, -0.05, 3.2), 'hips'), ('bulb.*', (0.13, -0.16, 2.62), (0.24, -0.2, 1.5), 'hips')]
    for q, J in (('leg', LG),): B += [(f'{q}1.*', J[0], J[1], 'hips'), (f'{q}2.*', J[1], J[2], f'{q}1.*'), (f'{q}3.*', J[2], J[3], f'{q}2.*')]
    B += [('back1', Bk[0], Bk[1], 'hips'), ('back2', Bk[1], Bk[2], 'back1'), ('back3', Bk[2], Bk[3], 'back2')]
    def flesh(bl, tb): bl((0, 0, 2.24), 0.17, 1.15, 1, 1.15); tb((0, 0, 2.3), (0, -0.02, 2.62), 0.09, 0.12); bl((0, -0.04, 2.84), 0.27, 1.15, 1.1, 0.9); bl((0, -0.2, 2.66), 0.13, 0.95, 1.2, 0.9)
    o = Own('marshstrider', B, flesh, ratio=0.2, voxel=0.018); tg = o.tg; c = V((0, -0.05, 2.98))
    # its head: a broad drooping brim drawn out to a point either side, a dome and a spike over it, one great glowing eye under the front
    vs, gs, fs = [], [], []; n = 20; RG = [(0.0, 0.42, 0.0), (0.26, 0.34, 0.1), (0.52, 0.2, 0.3), (0.8, 0.06, 0.6), (1.0, -0.06, 1.0), (0.93, -0.11, 0.7), (0.5, -0.02, 0.2), (0.2, 0.0, 0.0)]
    for q, z, g in RG:
        for k in range(n):
            a = TAU * k / n; sx, cy = math.sin(a), -math.cos(a); w = 0.52 + 0.46 * abs(sx) ** 4 - 0.06 * max(0, -cy); vs.append(c + V((sx * w * q, cy * w * q * 0.92, z - 0.12 * q ** 2 * max(0, cy) + 0.05 * q ** 3 * abs(sx) ** 4 + 0.05 * q ** 2 * max(0, -cy)))); gs.append(g)
    for i in range(len(RG) - 1): fs += [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for k in range(n)]
    o.bits.add(vs, fs, SHELL, gs, 'head'); tg(c + V((0, 0, 0.38)), (0, 0.15, 1), 0.42, 0.075, SHELL, 'head', g0=0.2)
    o.ball(c + V((0, -0.3, -0.12)), (0.16, 0.13, 0.19), GLOW, 'head', g=1, seg=14, rings=10); K.lathe(o.bits, c + V((0, -0.24, -0.12)), V((0, -1, 0)), [(0, 0.24), (0.06, 0.21), (0.08, 0.17), (0.02, 0.16)], FUR, 'head', sides=14)
    for s, x in SIDES:
        P = curve([c + V((0.2 * s, -0.02, 0.24)), c + V((0.5 * s, -0.08, 0.42)), c + V((0.86 * s, -0.12, 0.36))], 7); o.path(P, [0.035, 0.03, 0.035, 0.05, 0.075, 0.085, 0.05], FUR, 'head', sides=6, flat=0.4, n0=(0, 1, 0))      # feelers, clubbed at the ends
        for (dx, dy, dz), L, w in (((1, -0.25, -0.3), 0.62, 0.1), ((0.8, -0.5, -0.8), 0.46, 0.085), ((0.8, 0.6, -0.4), 0.5, 0.09)): tg(c + V((0.2 * s, -0.08 if dy < 0 else 0.12, -0.2)), (dx * s, dy, dz), L, w, FUR, 'head', flat=0.32, bend=V((0, 0, 1)), bendk=0.7, rings=7, profile=lambda t: 0.6 + 1.1 * t - 1.6 * t ** 2.2)
        o.path(curve([(0.1 * s, -0.2, 2.72), (0.17 * s, -0.27, 2.35), (0.23 * s, -0.22, 1.98)], 6), [0.028] * 6, SKIN, f'bulb.{x}', sides=6); tg((0.23 * s, -0.22, 2.04), (0.02 * s, 0, -1), 0.95, 0.2, BONE_, f'bulb.{x}', sides=9, rings=9, profile=lambda t: 0.12 + 2.6 * t * (1 - t) ** 0.9 if t < 0.97 else 0.02)
    def leg(J, bn, n0, k_=1.0):
        P = curve([J[0], J[1], V(J[1]).lerp(V(J[2]), 0.5) + V((J[1][0] * 0.12, J[1][1] * 0.12, 0)), J[2], V(J[2]).lerp(V(J[3]), 0.5), J[3]], 19); o.path(P, [(0.05 + 0.15 * math.sin(math.pi * min(1, i / 18 * 1.3)) ** 1.6 * (i < 14) + 0.11 * math.exp(-((i - 16) / 1.3) ** 2)) * k_ for i in range(19)], LEG, [bn[0]] * 3 + [bn[1]] * 8 + [bn[2]] * 8, sides=6, flat=0.3, n0=n0)
    for s, x in SIDES: leg([(p[0] * s, p[1] - 0.12, p[2]) for p in LG], [f'leg{i}.{x}' for i in (1, 2, 3)], (0, 1, 0))
    leg(Bk, ['back1', 'back2', 'back3'], X_, 0.75); o.eyes(0.2, -0.3, 2.78, (0.03, 0.04, 0.03))
    def paint(p):
        sk = p.hide(rgb(8, 60, 90), rgb(30, 150, 176), rgb(120, 230, 226), 6.0) * p.occ; lg = mix(rgb(16, 104, 130), rgb(130, 236, 230), 0.5 + 0.5 * np.sin(p.z * 26 + 2 * p.noise(4.0))) * (0.7 + 0.3 * p.occ); lg = mix(lg, rgb(236, 90, 90), ss(0.18, 0.04, p.z) * 0.7)
        cap = mix(rgb(14, 84, 116), rgb(70, 196, 206), ss(0.0, 1.0, p.g)) * (0.75 + 0.45 * p.noise(4.0)); cap = mix(cap, rgb(190, 252, 240), ss(0.86, 1.0, p.g) * 0.8) * p.occ
        blb = mix(rgb(24, 128, 156), rgb(150, 236, 232), ss(0.0, 0.8, p.g)) * (0.8 + 0.3 * p.noise(5.0)); return p.layer(sk, ((LEG, lg), (SHELL, cap), (BONE_, blb * p.occ), (FUR, mix(rgb(20, 120, 150), rgb(160, 250, 240), p.g) * (0.8 + 0.25 * np.sin(p.g * 30)) * p.occ), (GLOW, mix(rgb(40, 200, 230), rgb(200, 255, 250), ss(0.3, 0.7, p.noise(5.0))) * one(p)), (EYE, rgb(255, 170, 70) * one(p))))
    o.paint(paint, glow=(EYE, GLOW))
    def bulbs(a, t): return {f'bulb.{x}': ([rt(X_, a * S(t, 1, 0.1 * s)), rt(Y_, a * 0.6 * S(t))], None) for s, x in SIDES}
    idle = lambda t: merge(bulbs(7, t), {'hips': ([rt(Y_, 2 * S(t))], (0, 0, 0.03 * S(t, 2))), 'head': ([rt(X_, 4 * S(t)), rt(Z_, 12 * S(t))], None), 'leg1.L': ([rt(Y_, -3 * S(t))], None), 'leg1.R': ([rt(Y_, 3 * S(t))], None)})
    def run(t):
        d = {}
        for b, ph in (('leg', 0), ('back', 0.33)):
            for s, x in (((1, '.L'), (-1, '.R')) if b == 'leg' else ((1, ''),)): p = ph + (0.5 if s < 0 else 0) + (0.25 if b == 'back' else 0); a = S(t, 1, p); l = max(0, S(t, 1, p + 0.25)); d |= {f'{b}1{x}': ([rt(X_, -22 * a - 14 * l)], None), f'{b}2{x}': ([rt(X_, 10 * l)], None), f'{b}3{x}': ([rt(X_, 32 * l)], None)}
        return merge(d, bulbs(16, t), {'hips': ([rt(X_, 5)], (0, 0, 0.05 * S(t, 2))), 'head': ([rt(X_, 6 * S(t, 2))], None)})
    def bite(t): w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge(bulbs(10, t), {'hips': ([rt(X_, -12 * w + 16 * h)], (0, 0.1 * w - 0.2 * h, 0)), 'head': ([rt(X_, -20 * w + 30 * h)], None)}, {f'leg{i}.{x}': ([rt(X_, a * w - b * h)], None) for _, x in SIDES for i, a, b in ((1, 48, 34), (2, 30, 14), (3, 20, 0))})
    def hit(t): e = math.sin(math.pi * sm(t)); return merge(bulbs(20 * e, t), {'hips': ([rt(X_, -10 * e)], (0, 0.1 * e, 0)), 'head': ([rt(X_, -16 * e), rt(Z_, 14 * e)], None)})
    def death(t): k = sm(t / 0.7) ** 1.2; return merge({'hips': ([rt(X_, 62 * k), rt(Y_, 20 * k)], (0, -0.3 * k, -1.95 * k)), 'head': ([rt(X_, 20 * k)], None)}, {f'leg{i}.{x}': ([rt(X_, a * k), rt(Y_, -s * b * k)], None) for s, x in SIDES for i, a, b in ((1, 0, 40), (2, 0, 30), (3, -20, 10))}, {'back1': ([rt(X_, -20 * k)], None), 'back2': ([rt(X_, 20 * k)], None)})
    o.clips(idle, run, bite, hit, death)


@form
def dragonhawk():
    A = [(0, -0.3, 1.95), (0, -0.05, 1.7), (0, 0.05, 1.3), (0, 0.1, 0.9), (0, 0.4, 0.62), (0, 0.85, 0.6), (0, 1.3, 0.72)]
    B = [('hips', A[2], A[1], 'root'), ('neck', A[1], A[0], 'hips'), ('head', (0, -0.3, 1.98), (0, -0.78, 1.92), 'neck'), ('jaw', (0, -0.42, 1.9), (0, -0.7, 1.8), 'head')] + [(f'tail_{i}', A[2 + i], A[3 + i], f'tail_{i - 1}' if i else 'hips') for i in range(4)] + [('wing.*', (0.12, 0.08, 1.62), (0.75, 0.25, 1.95), 'hips'), ('tip.*', (0.75, 0.25, 1.95), (1.5, 0.4, 2.2), 'wing.*'), ('arm.*', (0.12, -0.1, 1.55), (0.22, -0.36, 1.3), 'hips')]
    def flesh(bl, tb):
        tb(A[0], A[1], 0.13, 0.17); tb(A[1], A[2], 0.19, 0.17, 7); tb(A[2], A[3], 0.165, 0.125, 7); tb(A[3], A[4], 0.12, 0.09); tb(A[4], A[5], 0.09, 0.06); tb(A[5], A[6], 0.06, 0.03); bl((0, -0.36, 2.0), 0.15, 0.95, 1.15, 0.95); tb((0, -0.45, 1.98), (0, -0.68, 1.9), 0.105, 0.06, 4)
        for s, _ in SIDES: tb((0.12 * s, -0.06, 1.55), (0.2 * s, -0.3, 1.36), 0.06, 0.035); bl((0.07 * s, -0.42, 2.06), 0.05)
    o = Own('dragonhawk', B, flesh, ratio=0.13); tg = o.tg
    tg((0, -0.6, 1.96), (0, -1, -0.12), 0.32, 0.075, HORN, 'head', bend=V((0, 0, -1)), bendk=1.2, rings=7); tg((0, -0.5, 1.85), (0, -1, -0.25), 0.22, 0.05, HORN, 'jaw')
    for s, x in SIDES:
        sgn = lambda *P: [(p[0] * s, p[1], p[2]) for p in P]
        o.sheet(line(*sgn((0.08, 0.06, 1.72), (0.6, 0.12, 2.25), (1.2, 0.2, 2.62), (1.72, 0.3, 2.6))), line(*sgn((0.1, 0.14, 1.45), (0.65, 0.35, 1.5), (1.25, 0.45, 1.8), (1.75, 0.42, 2.35))), 14, 6, WING, [f'wing.{x}', f'tip.{x}'], th=0.012, camber=-0.05, up=(0, 1, 0), scallop=0.22, ribs=5, split=0.45)
        o.sheet(line(*sgn((0.08, 0.12, 1.46), (0.6, 0.3, 1.52), (1.05, 0.42, 1.55), (1.3, 0.45, 1.4))), line(*sgn((0.08, 0.16, 1.12), (0.45, 0.38, 0.88), (0.85, 0.5, 0.78), (1.25, 0.5, 1.1))), 11, 5, WING2, [f'wing.{x}'], th=0.012, camber=-0.05, up=(0, 1, 0), scallop=0.24, ribs=4)
        o.path(curve(sgn((0.08, 0.06, 1.7), (0.6, 0.12, 2.24), (1.2, 0.2, 2.6), (1.78, 0.32, 2.58)), 10), [0.055, 0.05, 0.046, 0.042, 0.038, 0.034, 0.028, 0.022, 0.016, 0.006], SKIN, [f'wing.{x}'] * 5 + [f'tip.{x}'] * 5, sides=6)
        for k, (dx, dz, L) in enumerate(((0.35, 0.9, 0.85), (0.7, 0.45, 0.7), (0.9, 0.05, 0.55))): tg((0.09 * s, -0.24, 2.08 - 0.04 * k), (dx * s, 0.8, dz), L, 0.05, FUR, 'head', flat=0.45, bend=V((0, 0.6, -0.3)), bendk=0.7, rings=8, profile=lambda t: 0.7 + 0.9 * t - 1.5 * t ** 2.5)
        for k in (-1, 0, 1): tg((0.21 * s, -0.33, 1.34), (0.25 * s + 0.3 * k * s, -0.6, -0.7), 0.16, 0.028, HORN, f'arm.{x}', bend=V((0, 0, -1)), bendk=0.8, rings=5)
        tg((0.03 * s, 1.22, 0.7), (0.75 * s, 1, 0.2), 0.75, 0.075, FUR, 'tail_3', flat=0.35, bend=V((-0.4 * s, 0.6, 0)), bendk=0.6, rings=8, profile=lambda t: 0.6 + 1.2 * t - 1.7 * t ** 2.4)
    tg((0, 1.25, 0.72), (0, 1, 0.35), 0.85, 0.08, FUR, 'tail_3', flat=0.35, rings=8, profile=lambda t: 0.6 + 1.2 * t - 1.7 * t ** 2.4); o.eyes(0.08, -0.46, 2.03, (0.022, 0.034, 0.02))
    def paint(p):
        rings = 0.5 + 0.5 * np.sin(p.z * 60 + p.y * 40); sk = p.hide(rgb(52, 10, 60), rgb(150, 40, 116), rgb(224, 110, 160), 5.0) * p.occ; bel = ss(0.0, 0.5, p.front) * ss(0.13, 0.07, p.ax); sk = mix(sk, mix(rgb(230, 150, 90), rgb(255, 224, 160), rings) * p.occ, bel * 0.85)
        def wg(a, b_, c): vein = ss(0.75, 1.0, np.abs(np.sin(p.g * 3 + p.ax * 14))); q = mix(rgb(*a), rgb(*b_), ss(0.0, 0.7, p.g)); q = mix(q, rgb(*c), ss(0.62, 0.95, p.g)); return mix(q, rgb(*a) * 0.6, vein * 0.4) * (0.75 + 0.25 * p.occ)
        return p.layer(sk, ((WING, wg((96, 30, 130), (70, 90, 220), (70, 230, 214))), (WING2, wg((120, 30, 120), (110, 70, 210), (90, 220, 230))), (FUR, mix(rgb(120, 40, 140), rgb(80, 220, 226), p.g) * p.occ), (HORN, p.horn(rgb(150, 90, 50), rgb(240, 190, 90), rgb(255, 236, 170))), (EYE, rgb(255, 230, 120) * one(p))))
    o.paint(paint); flyer(o, [('wing', 1, 0), ('tip', 0.7, 0.12)], [f'tail_{i}' for i in range(4)], tamp=9, idle_flap=20, run_flap=34, fall=0.75, jaw='jaw', bob=0.07)


@form
def moth():
    B = [('hips', (0, 0.1, 1.35), (0, -0.3, 1.42), 'root'), ('head', (0, -0.42, 1.42), (0, -0.8, 1.36), 'hips'), ('tail_0', (0, 0.15, 1.32), (0, 0.9, 1.1), 'hips'), ('wing.*', (0.12, -0.12, 1.56), (0.7, 0.05, 2.1), 'hips'), ('tip.*', (0.7, 0.05, 2.1), (1.25, 0.25, 2.6), 'wing.*'), ('hind.*', (0.12, 0.12, 1.5), (0.75, 0.6, 1.75), 'hips'), ('legs.*', (0.12, -0.2, 1.24), (0.4, -0.25, 0.85), 'hips')]
    def flesh(bl, tb): bl((0, -0.12, 1.42), 0.25, 1.0, 1.1, 0.95); tb((0, 0.15, 1.36), (0, 0.85, 1.12), 0.23, 0.11, 9); bl((0, -0.5, 1.4), 0.18, 1.05, 1.0, 0.95); bl((0, -0.64, 1.33), 0.1, 1, 1, 0.9)
    o = Own('moth', B, flesh, ratio=0.13); tg = o.tg
    for s, x in SIDES:
        sgn = lambda *P: [(p[0] * s, p[1], p[2]) for p in P]
        o.sheet(line(*sgn((0.08, -0.2, 1.56), (0.5, -0.32, 2.05), (1.0, -0.2, 2.55), (1.42, 0.12, 2.82))), line(*sgn((0.08, 0.12, 1.55), (0.6, 0.42, 1.95), (1.1, 0.62, 2.25), (1.5, 0.5, 2.62))), 13, 6, WING, [f'wing.{x}', f'tip.{x}'], th=0.012, camber=0.04, scallop=0.1, ribs=4, split=0.45)
        o.sheet(line(*sgn((0.08, 0.02, 1.52), (0.5, 0.38, 1.75), (0.95, 0.65, 1.98), (1.2, 0.95, 2.0))), line(*sgn((0.08, 0.3, 1.45), (0.35, 0.85, 1.48), (0.65, 1.25, 1.6), (1.12, 1.2, 1.88))), 10, 5, WING2, [f'hind.{x}'], th=0.012, scallop=0.12, ribs=3)
        P = curve([(0.09 * s, -0.55, 1.52), (0.25 * s, -0.75, 1.78), (0.42 * s, -0.8, 2.05), (0.6 * s, -0.68, 2.2)], 9); o.path(P, [0.022] * 9, LEG, 'head', sides=5)
        for i in range(1, 9):
            for q in (-1, 1): tg(P[i], (P[i] - P[i - 1]).normalized() * 0.6 + V((0.5 * s, 0.4, -0.3)) * q, 0.17 - 0.008 * i, 0.03, FUR, 'head', rings=4, sides=5, flat=0.5)
        o.ball((0.12 * s, -0.6, 1.44), (0.055, 0.07, 0.07), EYE, 'head', g=1)
        for k in range(3): y = -0.3 + 0.16 * k; o.path(curve([(0.12 * s, y, 1.24), (0.4 * s, y - 0.12 + 0.1 * k, 1.18), (0.46 * s, y - 0.2 + 0.16 * k, 0.86), (0.36 * s, y - 0.28 + 0.2 * k, 0.72)], 8), [0.035, 0.034, 0.032, 0.03, 0.027, 0.023, 0.016, 0.004], LEG, f'legs.{x}', sides=5)
    tg((0, -0.62, 1.52), (0, -0.7, 1), 0.38, 0.055, LEG, 'head', bend=V((0, 0.8, 0.6)), bendk=0.8)
    for r_, (y, z, rr) in enumerate(((-0.34, 1.42, 0.17), (-0.18, 1.44, 0.21), (0.02, 1.42, 0.21), (0.25, 1.35, 0.2), (0.5, 1.26, 0.18), (0.72, 1.18, 0.13), (0.84, 1.13, 0.08))):       # the ruffs of fur
        for k in range(11): a = TAU * k / 11 + 0.3 * r_; d = V((math.sin(a), 0, math.cos(a))); tg(V((0, y, z)) + d * rr, d * 0.4 + V((0, 1, 0)), 0.3 if r_ < 3 else 0.26, 0.095, FUR, 'hips' if r_ < 3 else 'tail_0', flat=0.5, rings=4, sides=5, profile=lambda t: 1 - t ** 2)
    def paint(p):
        body = mix(rgb(120, 78, 44), rgb(246, 222, 168), 0.4 * p.noise(6.0) + 0.6 * ss(-0.4, 0.8, p.up)); body = body * (1 - 0.35 * ss(0.2, 0.8, np.sin(p.y * 24)) * ss(0.1, 0.3, p.y)) * p.occ
        def wg(m, e): cell = p.noise(3.2, 1, 5); v = ss(0.05, 0.015, np.abs(cell - 0.5)) + ss(0.05, 0.015, np.abs(p.noise(3.6, 1, 8) - 0.5)); q = mix(rgb(*m), rgb(*e), 0.6 * p.g); q = mix(q, rgb(244, 236, 180), ss(0.35, 0.0, p.ax) * 0.75); q = mix(q, rgb(10, 30, 90), np.clip(v, 0, 1) * 0.75); return mix(q, rgb(236, 214, 90), ss(0.5, 0.95, p.g) * 0.85) * (0.8 + 0.2 * p.occ)
        return p.layer(body, ((WING, wg((30, 110, 214), (70, 190, 240))), (WING2, wg((40, 130, 220), (110, 210, 236))), (FUR, mix(rgb(196, 140, 80), rgb(255, 244, 206), ss(0.0, 0.8, p.g)) * (0.65 + 0.35 * p.occ)), (LEG, rgb(48, 34, 38) * (0.7 + 0.6 * ss(-0.4, 0.8, p.up))), (EYE, rgb(60, 220, 255) * one(p))))
    o.paint(paint, strength=0.4); flyer(o, [('wing', 1, 0), ('tip', 0.35, 0.1), ('hind', 0.8, 0.06)], ['tail_0'], tamp=5, idle_flap=34, run_flap=42, idle_beats=4, run_beats=2, fall=1.1, rest=-20, wing_fall=-40, tail_ax=X_)


@form
def windroc():
    B = [('hips', (0, 0.2, 1.6), (0, -0.35, 1.7), 'root'), ('head', (0, -0.5, 1.82), (0, -0.95, 1.85), 'hips'), ('jaw', (0, -0.78, 1.8), (0, -1.0, 1.72), 'head'), ('tail_0', (0, 0.5, 1.55), (0, 1.0, 1.45), 'hips'), ('tail_1', (0, 1.0, 1.45), (0, 1.9, 1.25), 'tail_0'), ('wing.*', (0.2, -0.2, 1.8), (0.9, -0.1, 2.02), 'hips'), ('tip.*', (0.9, -0.1, 2.02), (1.9, 0.2, 2.1), 'wing.*'), ('leg.*', (0.14, 0.2, 1.42), (0.2, 0.1, 1.0), 'hips')]
    def flesh(bl, tb):
        bl((0, -0.15, 1.66), 0.29, 1.0, 1.25, 0.95); bl((0, 0.25, 1.58), 0.23, 1, 1.4, 0.9); tb((0, -0.35, 1.74), (0, -0.62, 1.86), 0.2, 0.17, 4); bl((0, -0.68, 1.9), 0.175, 1, 1.1, 0.95)
        for s, _ in SIDES: tb((0.13 * s, 0.18, 1.45), (0.18 * s, 0.12, 1.2), 0.1, 0.06); tb((0.18 * s, 0.12, 1.2), (0.2 * s, 0.05, 1.0), 0.04, 0.035); tb((0.18 * s, -0.2, 1.78), (0.9 * s, -0.12, 2.0), 0.11, 0.07, 9); tb((0.9 * s, -0.12, 2.0), (1.5 * s, 0.0, 2.08), 0.065, 0.035, 7)
    o = Own('windroc', B, flesh, ratio=0.12); tg = o.tg; fe = lambda t: 0.75 + 0.5 * t - 1.2 * t ** 4
    P = curve([(0, -0.8, 1.94), (0, -0.96, 1.95), (0, -1.08, 1.86), (0, -1.08, 1.72)], 7); o.path(P, [0.1, 0.1, 0.092, 0.075, 0.055, 0.032, 0.005], HORN, 'head'); tg((0, -0.78, 1.8), (0, -1, -0.15), 0.24, 0.065, HORN, 'jaw', flat=0.7)
    for s, x in SIDES:
        for i in range(9): t = i / 8; b = V((0.95 * s, -0.12, 2.0)).lerp(V((1.55 * s, 0.02, 2.08)), t); d = V((math.sin(0.35 + 1.05 * t) * s, math.cos(0.35 + 1.05 * t), 0.02 + 0.05 * t)); tg(b, d, 0.82 + 0.3 * math.sin(math.pi * t * 0.8), 0.1, WING, f'tip.{x}', flat=0.16, rings=6, sides=6, profile=fe)      # the primaries
        for i in range(8): t = i / 7; b = V((0.22 * s, -0.12, 1.8)).lerp(V((0.92 * s, -0.08, 2.0)), t); tg(b, (0.12 * s + 0.2 * t * s, 1, -0.06), 0.72 + 0.1 * t, 0.105, WING, f'wing.{x}', flat=0.16, rings=6, profile=fe)
        for i in range(12): t = i / 11; b = V((0.2 * s, -0.2, 1.88)).lerp(V((1.5 * s, -0.02, 2.13)), t); tg(b, (0.25 * s, 1, 0.05), 0.38, 0.085, FUR, f'wing.{x}' if t < 0.55 else f'tip.{x}', flat=0.25, rings=5, profile=fe)
        for k in range(3): tg((0.2 * s, 0.03, 1.02), (0.25 * (k - 1), -1, -0.45), 0.2, 0.038, HORN, f'leg.{x}', bend=V((0, 0, -1)), bendk=1.4, rings=5)
        tg((0.2 * s, 0.08, 1.02), (0, 1, -0.4), 0.15, 0.035, HORN, f'leg.{x}', bend=V((0, 0, -1)), bendk=1.2, rings=5)
        for k in range(4): tg((0.08 * s, -0.58, 2.02 - 0.05 * k), (0.35 * s, 1, 0.35 - 0.2 * k), 0.34, 0.06, FUR, 'head', flat=0.4)
        for k, (dx, L) in enumerate(((0.05, 1.9), (0.16, 1.65), (0.3, 1.25))): tg((0.05 * s + 0.04 * k * s, 0.55, 1.56), (dx * s, 1, -0.16), L * 0.42, 0.085, SHELL, 'tail_0', flat=0.2, profile=lambda t: 1 - 0.1 * t); a = V((0.05 * s + 0.04 * k * s, 0.55, 1.56)) + V((dx * s, 1, -0.16)).normalized() * L * 0.38; tg(a, (dx * s * 1.25, 1, -0.22), L * 0.66, 0.085, SHELL, 'tail_1', flat=0.2, bend=V((0, 0, -1)), bendk=0.35, rings=8, profile=lambda t: 1 - 0.35 * t - 0.6 * t ** 5)
    for r_, (y, z, rr, L) in enumerate(((-0.66, 1.88, 0.13, 0.26), (-0.5, 1.8, 0.17, 0.3), (-0.3, 1.7, 0.24, 0.32), (0.0, 1.64, 0.25, 0.34), (0.3, 1.58, 0.21, 0.36))):
        for k in range(12): a = TAU * k / 12 + 0.26 * r_; d = V((math.sin(a), 0, math.cos(a))); tg(V((0, y, z)) + d * rr, d * 0.3 + V((0, 1, -0.05)), L, 0.085, SPIKE if r_ < 2 else FUR, 'head' if r_ < 1 else 'hips', flat=0.35, rings=4, sides=5, profile=lambda t: 1 - t ** 2.2)
    o.eyes(0.13, -0.78, 1.93, (0.024, 0.036, 0.026)); [tg((0.09 * s, -0.7, 2.0), (0.25 * s, -1, -0.25), 0.2, 0.035, SPIKE, 'head', rings=4) for s, _ in SIDES]
    def paint(p):
        sk = p.hide(rgb(60, 34, 24), rgb(140, 88, 54), rgb(200, 146, 96), 5.0) * p.occ; hd = ss(-0.45, -0.6, p.y); sk = mix(sk, rgb(244, 232, 210) * p.occ, hd * 0.9); sk = mix(sk, rgb(230, 170, 60) * p.occ, ss(1.22, 1.15, p.z)); sk = mix(sk, rgb(40, 20, 16), np.exp(-(((p.ax - 0.12) / 0.05) ** 2 + ((p.y + 0.8) / 0.07) ** 2 + ((p.z - 1.93) / 0.045) ** 2)) * 0.8)
        bar = 0.5 + 0.5 * np.sin(p.g * 26); q = lambda a, m, t, k=0.5: mix(mix(rgb(*a), rgb(*m), ss(0.1, 0.7, p.g)), rgb(*t), ss(0.72, 0.95, p.g)) * (1 - 0.3 * k * bar) * (0.6 + 0.4 * p.occ)
        return p.layer(sk, ((WING, q((150, 96, 58), (120, 72, 46), (54, 32, 34))), (FUR, q((120, 70, 42), (170, 108, 64), (222, 170, 112), 0.2)), (SHELL, q((160, 104, 66), (214, 168, 116), (246, 230, 196), 0.6)), (SPIKE, mix(rgb(210, 190, 160), rgb(255, 250, 236), p.g) * p.occ), (HORN, p.horn(rgb(180, 110, 30), rgb(246, 186, 60), rgb(70, 50, 40))), (EYE, rgb(255, 200, 60) * one(p))))
    o.paint(paint); flyer(o, [('wing', 1, 0), ('tip', 0.8, 0.13), ], ['tail_0', 'tail_1'], tamp=6, idle_flap=26, run_flap=36, fall=1.35, jaw='jaw', idle_beats=2, bob=0.1, tail_ax=X_, wing_fall=14)


FORMS['ravager'] = ravager
if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    OUT = os.path.abspath(args[1])
    # (the clips are keyed before the export: finish() writes the file, so it waits for them)
    done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k))
    FORMS[args[2]](); [fin(*a, **k) for a, k in done]
