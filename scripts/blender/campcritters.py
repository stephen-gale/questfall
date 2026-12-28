# The beasts of the zones' small camps on rigs of their own (outfliers.py's `Own`), each shaped from its own large WoW picture (Steve 2026-12-28);
# campbeasts.py has those that stand on a body of ours. What each must show: scripts/wow-maps/looks.txt.
#
#   wavethrasher   the coast's hydra: three broad heads frilled in gold webbing, throats of pale plates, an orange hide laid over a pale body, a finned tail
#   caverncrawler  a cellar spider: a pale round abdomen carried high on eight legs as thin as wire
#   fleshfiend     a flayed thing up on two long arms: blue-black, scarlet only at its hands and its fanged face, bone horns
#   fjordcrow      a great ragged raven, grey-barred: crest and beard of loose feathers, long wings, a broad fan of a tail
#
#   python scripts/blender/campcritters.py <unused> <out dir> <form>
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Matrix
import outfliers as F, northkit as N, elemkit as K
from outfliers import (Own, SIDES, S, X_, Y_, Z_, V, SKIN, EYE, HEAD, FUR, HORN, WING, WING2, GLOW, SPIKE, TOOTH, MOUTH, LEG, SHELL, curve, line, merge, mix, one, rad, rgb, rot, rt, sm, ss, flyer)
from outdens import crawler
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
def renamed(**k):
    for a, b in k.items(): bpy.data.actions[a].name = b
def again(a, b): bpy.data.actions[a].copy().name = b
def body(o, p, a, b, c, k=4.0): return p.hide(rgb(*a), rgb(*b), rgb(*c), k) * p.occ


@form
def wavethrasher():
    NK = {'': [(0, -0.72, 1.12), (0, -1.2, 1.42), (0, -1.55, 1.62), (0, -2.35, 1.55)], '.L': [(0.32, -0.62, 1.2), (0.66, -0.86, 1.85), (0.74, -0.98, 2.42), (0.86, -1.72, 2.5)], '.R': [(-0.32, -0.62, 1.2), (-0.7, -0.8, 1.98), (-0.8, -0.86, 2.66), (-0.92, -1.58, 2.78)]}
    T = [(0, 0.75, 0.98), (0, 1.45, 0.86), (0, 2.15, 0.72), (0, 2.9, 0.62)]; HN = {'': 'head', '.L': 'headl', '.R': 'headr'}
    B = [('hips', (0, 0.35, 1.0), (0, -0.5, 1.05), 'root')] + [(f'tail_{i}', T[i], T[i + 1], f'tail_{i - 1}' if i else 'hips') for i in range(3)]
    for k, q in NK.items():
        h = HN[k]; B += [(f'nk{h}', q[0], q[1], 'hips'), (f'nt{h}', q[1], q[2], f'nk{h}'), (h, q[2], q[3], f'nt{h}'), ('jaw' if h == 'head' else f'jaw{h}', tuple(V(q[2]).lerp(V(q[3]), 0.15) - V((0, 0, 0.12))), tuple(V(q[3]) - V((0, -0.05, 0.42))), h)]
    B += [('legf.*', (0.5, -0.3, 0.95), (0.74, -0.42, 0.45), 'hips'), ('toef.*', (0.74, -0.42, 0.45), (0.8, -0.7, 0.05), 'legf.*'), ('legb.*', (0.42, 0.62, 0.92), (0.66, 0.6, 0.45), 'hips'), ('toeb.*', (0.66, 0.6, 0.45), (0.72, 0.34, 0.05), 'legb.*')]
    def flesh(bl, tb):
        bl((0, -0.32, 1.02), 0.52, 1.2, 1.0, 0.92); bl((0, 0.3, 1.0), 0.46, 1.08, 1.25, 0.88); tb(T[0], T[1], 0.36, 0.25, 7); tb(T[1], T[2], 0.25, 0.15, 7); tb(T[2], T[3], 0.15, 0.05, 7)
        for k, q in NK.items():
            tb(q[0], q[1], 0.3, 0.215, 7); tb(q[1], q[2], 0.215, 0.19, 7); a, b = V(q[2]), V(q[3]); d = (b - a).normalized()
            bl(a + d * 0.06, 0.245, 1.12, 1.15, 0.85); tb(a + d * 0.1 + V((0, 0, 0.07)), a + d * 0.66 + V((0, 0, 0.02)), 0.2, 0.135, 7, sx=1.25); tb(a + d * 0.12 - V((0, 0, 0.14)), a + d * 0.58 - V((0, 0, 0.33)), 0.17, 0.11, 7, sx=1.35); bl(a + d * 0.6 - V((0, 0, 0.13)), 0.26, 0.95, 1.35, 0.36, neg=True)
        for s, _ in SIDES:
            for (h, k, f) in (((0.42 * s, -0.3, 0.98), (0.76 * s, -0.42, 0.52), (0.8 * s, -0.62, 0.1)), ((0.36 * s, 0.6, 0.95), (0.68 * s, 0.6, 0.5), (0.72 * s, 0.42, 0.1))): tb(h, k, 0.25, 0.17, 6); bl(k, 0.19); tb(k, f, 0.165, 0.13, 6); bl(V(f) + V((0, -0.08, -0.02)), 0.17, 1.15, 1.3, 0.55)
    o = Own('wavethrasher', B, flesh, soft=[n for n in ['hips', 'tail_0', 'tail_1', 'tail_2'] + [x for h in HN.values() for x in (f'nk{h}', f'nt{h}', h, 'jaw' if h == 'head' else f'jaw{h}')] + [f'{a}.{x}' for a in ('legf', 'toef', 'legb', 'toeb') for x in 'LR']], voxel=0.03, ratio=0.075, ao=0.3); tg = o.tg
    for k, q in NK.items():
        h = HN[k]; jw = 'jaw' if h == 'head' else f'jaw{h}'; a, b = V(q[2]), V(q[3]); d = (b - a).normalized(); sd = d.cross(V((0, 0, 1))).normalized(); up = sd.cross(d).normalized()
        for s in (1, -1):
            for j in range(4): t = 0.36 + 0.095 * j; tg(a + d * t + sd * s * (0.2 - 0.03 * j) - up * 0.04, d * 0.1 - up, 0.13 if j % 2 else 0.18, 0.025, TOOTH, h, rings=4, sides=5); j < 3 and tg(a + d * (t + 0.04) + sd * s * (0.17 - 0.03 * j) - up * (0.2 + 0.05 * j), up + d * 0.1, 0.11, 0.022, TOOTH, jw, rings=4, sides=5)
            e = a + d * 0.34 + sd * s * 0.215 + up * 0.135; o.ball(e, (0.035, 0.055, 0.028), EYE, h, g=1, seg=9, rings=6); tg(e - d * 0.1 + up * 0.03, d + up * -0.1, 0.26, 0.055, SPIKE, h, flat=0.5, rings=5)
            c = a + d * 0.02 + sd * s * 0.17      # the frill: a webbed ear of three ribs behind each cheek, two more down the neck
            for m_, (u0, z0, L) in enumerate(((0.0, 0.0, 0.5), (0.24, -0.26, 0.42), (0.46, -0.52, 0.34))):
                c1 = c.lerp(V(q[1]) + sd * s * 0.17, u0) if m_ else c; bn = h if m_ == 0 else f'nt{h}'; o.sheet(line(c1 + up * 0.13, c1 + up * 0.17 + sd * s * L * 0.55 - d * 0.08, c1 + up * 0.14 + sd * s * L - d * 0.24), line(c1 - up * 0.15, c1 - up * 0.16 + sd * s * L * 0.35 - d * 0.12, c1 - up * 0.1 + sd * s * L * 0.62 - d * 0.26), 6, 4, WING, [bn], th=0.014, up=d, scallop=0.22, ribs=2, name=f'frill{h}{s}{m_}')
                for z1, k1 in ((0.13, 1.06), (-0.02, 0.86)): tg(c1 + up * z1, sd * s + up * (0.05 if z1 > 0 else -0.2) - d * 0.45, L * k1, 0.028, SPIKE, bn, rings=5, sides=5)
        tg(a + d * 0.3 + up * 0.16, up - d * 0.5, 0.2, 0.055, SPIKE, h, flat=0.5, rings=4); o.path([a + d * 0.3 - up * 0.17, a + d * 0.5 - up * 0.2, a + d * 0.66 - up * 0.16], [0.05, 0.04, 0.012], MOUTH, jw, sides=6, flat=0.4, n0=sd)
    # the back's crest and the tail's fins, up and to either side, scalloped between their ribs
    top = lambda y: (K.hit(o.bt, V((0, y, 4)), V((0, 0, -1)))[0] or V((0, y, 1))).z
    for i in range(9): y = -0.35 + 0.37 * i; bn = 'hips' if y < 0.7 else f'tail_{min(2, int((y - 0.7) / 0.75))}'; tg((0, y, top(y) - 0.05), (0, 0.9, 0.75), 0.4 - 0.022 * i, 0.12, SPIKE, bn, flat=0.3, rings=5)
    for s, x in SIDES:
        for i in range(6): y = 0.95 + 0.33 * i; bn = f'tail_{min(2, int((y - 0.7) / 0.75))}'; r = 0.31 - 0.045 * i; z = 0.93 - 0.05 * i; tg((r * 0.7 * s, y, z), (s, 0.55, -0.05), 0.3 - 0.02 * i, 0.12, WING, bn, flat=0.22, rings=5)
        for q, (fx, fy) in (('f', (0.8, -0.72)), ('b', (0.72, 0.32))):
            for k in (-1, 0, 1): tg((fx * s + 0.11 * k, fy - 0.14, 0.075), (0.35 * k, -1, 0.1), 0.22, 0.075, LEG, f'toe{q}.{x}', rings=4); tg((fx * s + 0.13 * k, fy - 0.3, 0.09), (0.35 * k, -1, -0.12), 0.2, 0.052, HORN, f'toe{q}.{x}', bend=V((0, 0, -1)), bendk=0.8, rings=5)
    pale, gold, org = ((112, 84, 40), (206, 176, 106), (246, 226, 168)), ((120, 88, 24), (206, 164, 60), (248, 220, 122)), ((92, 30, 6), (196, 86, 16), (244, 148, 44))
    def paint(p):
        be = body(o, p, *pale, 3.0); og = body(o, p, *org, 7.0); og = og * (0.72 + 0.4 * ss(0.25, 0.75, p.noise(9.0)))
        k = np.zeros_like(p.x); back = ss(-0.15, 0.35, p.up) * ss(0.95, 1.15, p.z); nk = ss(1.25, 1.45, p.z); back = np.maximum(back, nk * ss(0.05, 0.4, np.maximum(p.up * 0.8, -p.front)))
        hd = np.maximum.reduce([ss(0.02, 0.1, _along(p, NK[q])) for q in NK]); back = np.maximum(back, hd); ring_ = ss(0.86, 0.99, np.sin(p.z * 26 + 3.5 * np.abs(np.sin(p.ax * 7)) + p.y * 6)); be = be * (1 - 0.38 * ring_)
        sk = mix(be, og, back); lg = ss(0.62, 0.5, p.z) * ss(0.45, 0.6, p.ax); sk = mix(sk, body(o, p, *gold, 5.0), lg)
        web = mix(rgb(*org[1]) * one(p), rgb(*gold[2]), ss(0.05, 0.5, p.g)); web = mix(web, rgb(*org[1]), ss(0.8, 1.0, p.g)) * (0.65 + 0.35 * p.occ)
        return p.layer(sk, ((WING, web), (SPIKE, mix(rgb(*org[1]) * one(p), rgb(*org[2]), p.g)), (LEG, body(o, p, *gold, 5.0)), (HORN, p.horn(rgb(20, 20, 24), rgb(58, 58, 66), rgb(150, 150, 160))), (TOOTH, p.horn(rgb(206, 190, 160), rgb(248, 240, 220), rgb(255, 255, 250))), (MOUTH, one(p) * rgb(190, 60, 70)), (EYE, one(p) * rgb(236, 232, 255))))
    o.paint(paint, glow=(), strength=0)
    crawler(o, [('legf', 1, 0), ('toef', -0.5, 0.12), ('legb', 0.9, 0.5), ('toeb', -0.45, 0.62)], ['tail_0', 'tail_1', 'tail_2'], jaw='jaw', tamp=9, idle=1.5, swing=24, bob=0.04, fall=0.62, lie=0, roll=46, spread=20, rear=9, lunge=0.45, sway=2)
    extra_necks(o, ('head', 'headl', 'headr'))
def _along(p, q):      # how far past a neck's top a point lies, within reach of that head
    a, b = np.array(q[2]), np.array(q[3]); d = (b - a) / np.linalg.norm(b - a); P = (p.x, p.y, p.z); t = sum((c - a[i]) * d[i] for i, c in enumerate(P)); w = np.sqrt(sum((c - a[i] - t * d[i]) ** 2 for i, c in enumerate(P))); return np.where(w < 0.42, t + 0.02, -1)
def extra_necks(o, hs):      # each neck weaves and strikes in its own time, over whatever the crawl has given the body
    from mathutils import Quaternion
    rig = o.rig; rig.data.pose_position = 'POSE'
    for n in ('Idle', 'Run', 'Bite', 'Hit', 'Death'):
        a = bpy.data.actions[n]; rig.animation_data_create(); rig.animation_data.action = a
        if a.slots: rig.animation_data.action_slot = a.slots[0]
        f0, f1 = a.frame_range
        for i in range(13):
            t = i / 12
            for j, h in enumerate(hs):
                ph = j / 3; k = sm(t / 0.7) if n == 'Death' else 0; w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)) if n == 'Bite' else 0; g = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)) if n == 'Bite' else 0; A = 0 if n == 'Death' else 1; side = (0, 1, -1)[j]
                R = {f'nk{h}': [(X_, -10 * w + 14 * g + (0 if j == 0 else 38 * k)), (Z_, 6 * A * S(t, 1, ph)), (Y_, side * 24 * k)], f'nt{h}': [(X_, 5 * A * S(t, 1, ph + 0.2) - 16 * w + 26 * g + 18 * k), (Z_, 9 * A * S(t, 1, ph + 0.15))]}
                if h != 'head': R[h] = [(X_, 6 * A * S(t, 1, ph) - 8 * w + 6 * g), (Z_, -8 * A * S(t, 1, ph + 0.1))]; R[f'jaw{h}'] = [(X_, 10 + 8 * A * S(t, 1, ph) + 24 * w)]
                for bn, rs in R.items():
                    pb = rig.pose.bones[bn]; pb.rotation_mode = 'QUATERNION'; q = rig.data.bones[bn].matrix_local.to_quaternion(); r = Quaternion()
                    for ax, dg in rs: r = Quaternion(V(ax), rad(dg)) @ r
                    pb.rotation_quaternion = q.inverted() @ r @ q; pb.keyframe_insert('rotation_quaternion', frame=f0 + (f1 - f0) * t)
        rig.animation_data.action = None
    rig.data.pose_position = 'REST'
    for pb in rig.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0)


@form
def caverncrawler():
    LG = {'a': [(0.12, -0.28, 0.78), (0.42, -0.72, 1.38), (0.62, -1.12, 0.86), (0.78, -1.72, 0.0)], 'b': [(0.14, -0.16, 0.8), (0.72, -0.38, 1.4), (1.12, -0.58, 0.92), (1.62, -0.86, 0.0)], 'c': [(0.14, -0.02, 0.8), (0.74, 0.22, 1.42), (1.14, 0.38, 0.94), (1.64, 0.64, 0.0)], 'd': [(0.12, 0.08, 0.8), (0.46, 0.56, 1.46), (0.76, 1.02, 0.96), (1.06, 1.62, 0.0)]}
    B = [('hips', (0, 0.05, 0.8), (0, -0.3, 0.8), 'root'), ('head', (0, -0.3, 0.8), (0, -0.55, 0.72), 'hips'), ('tail', (0, 0.1, 0.84), (0, 0.6, 1.25), 'hips')]
    for q, J in LG.items(): B += [(f'leg{q}.*', J[0], J[1], 'hips'), (f'toe{q}.*', J[1], J[2], f'leg{q}.*'), (f'tip{q}.*', J[2], J[3], f'toe{q}.*')]
    def flesh(bl, tb): bl((0, -0.1, 0.8), 0.15, 1.0, 1.25, 0.8); bl((0, -0.36, 0.77), 0.105, 1.0, 1.1, 0.95); bl((0, 0.06, 0.86), 0.09); bl((0, 0.42, 1.14), 0.42, 0.94, 1.05, 1.08); bl((0, 0.48, 1.46), 0.26, 1, 1, 0.9)
    o = Own('caverncrawler', B, flesh, soft=['hips', 'head', 'tail'], voxel=0.016, ratio=0.12, ao=0.2); tg = o.tg
    for s, x in SIDES:
        for q, J in LG.items():
            j = [V((a * s, b, c)) for a, b, c in J]; w = 1.15 if q == 'a' else 1.0
            o.path([j[0], j[0].lerp(j[1], 0.5), j[1]], [0.05 * w, 0.044 * w, 0.034 * w], LEG, f'leg{q}.{x}', sides=6); o.ball(j[1], 0.047 * w, SHELL, f'toe{q}.{x}', g=0.4, seg=8, rings=5); o.path([j[1], j[1].lerp(j[2], 0.5) + V((0.03 * s, 0, 0.05)), j[2]], [0.034 * w, 0.03 * w, 0.026 * w], LEG, f'toe{q}.{x}', sides=6); o.ball(j[2], 0.036 * w, SHELL, f'tip{q}.{x}', g=0.4, seg=8, rings=5)
            o.path([j[2], j[2].lerp(j[3], 0.35) + V((0.05 * s, 0, 0.08)), j[2].lerp(j[3], 0.7) + V((0.045 * s, 0, 0.06)), j[3]], [0.025 * w, 0.02 * w, 0.014 * w, 0.005], LEG, f'tip{q}.{x}', sides=5)
        tg((0.045 * s, -0.45, 0.74), (0.12 * s, -0.55, -1), 0.24, 0.026, HORN, 'head', bend=V((0, 0.4, -1)), bendk=0.4, rings=5); tg((0.08 * s, -0.4, 0.73), (0.5 * s, -0.7, -0.6), 0.2, 0.017, LEG, 'head', rings=5)
        for a, b, r in ((0.03, 0.845, 0.024), (0.066, 0.825, 0.02), (0.035, 0.795, 0.017), (0.075, 0.785, 0.014)): o.ball((a * s, -0.455 + 0.3 * a, b), r, EYE, 'head', g=1, seg=8, rings=5)
    def paint(p):
        bd = body(o, p, (52, 50, 58), (118, 114, 128), (186, 178, 204), 5.0); ab = ss(0.12, 0.2, p.y); lump = ss(0.55, 0.8, p.noise(11.0)); pale_ = mix(rgb(92, 82, 122) * one(p), rgb(184, 170, 216), ss(0.9, 1.5, p.z)); pale_ = mix(pale_, rgb(206, 168, 140), 0.7 * ss(1.15, 0.9, p.z) * ss(0.6, 0.2, p.y)) * (0.84 + 0.24 * lump); pale_ = mix(pale_, rgb(80, 62, 112), 0.5 * ss(0.035, 0.01, np.abs(p.ax - 0.1 - 0.05 * np.sin(p.z * 14)))); bd = mix(bd, pale_ * p.occ, ab)
        lg = mix(rgb(70, 70, 76) * one(p), rgb(148, 146, 156), p.noise(5.0)) * p.occ; return p.layer(bd, ((LEG, lg), (SHELL, lg * 0.66), (HORN, p.horn(rgb(24, 22, 30), rgb(62, 58, 76), rgb(150, 140, 170))), (EYE, one(p) * rgb(206, 196, 255))))
    o.paint(paint, strength=0.4)
    crawler(o, [('lega', 0.8, 0), ('toea', -0.4, 0.1), ('legb', 0.7, 0.5), ('toeb', 0.3, 0.6), ('legc', 0.7, 0), ('toec', 0.3, 0.1), ('legd', 0.8, 0.5), ('toed', -0.4, 0.6)], ['tail'], tamp=3, idle=1.5, swing=20, bob=0.03, fall=0.5, lie=0, roll=150, spread=-26, rear=14, lunge=0.4, sway=1.5, tail_ax=X_)
    renamed(Idle='Spider_Idle', Run='Spider_Walk', Bite='Spider_Attack', Hit='Spider_Jump', Death='Spider_Death')


@form
def fleshfiend():
    LF, LB = ((0.36, -0.12, 1.62), (0.74, 0.02, 1.02), (0.86, -0.62, 0.06)), ((0.18, 0.3, 0.42), (0.62, 0.62, 0.12), (1.0, 1.15, 0.04))
    B = [('hips', (0, 0.3, 0.55), (0, 0.0, 1.4), 'root'), ('head', (0, -0.2, 1.72), (0, -0.72, 1.62), 'hips'), ('jaw', (0, -0.36, 1.52), (0, -0.7, 1.26), 'head'), ('tail', (0, 0.38, 0.35), (0, 1.3, 0.06), 'hips')] + [q for n, L in (('f', LF), ('b', LB)) for q in ((f'leg{n}.*', L[0], L[1], 'hips'), (f'toe{n}.*', L[1], L[2], f'leg{n}.*'))]
    def flesh(bl, tb):
        bl((0, 0.02, 1.5), 0.34, 1.2, 0.9, 0.95); bl((0, 0.06, 1.16), 0.24, 1.05, 0.9, 1.2); tb((0, 0.1, 1.05), (0, 0.32, 0.42), 0.2, 0.25, 6); bl((0, 0.32, 0.36), 0.27, 1.2, 1.1, 0.85); tb((0, 0.5, 0.3), (0, 1.35, 0.06), 0.17, 0.05, 16)
        tb((0, -0.1, 1.66), (0, -0.3, 1.74), 0.21, 0.2, 4); bl((0, -0.42, 1.74), 0.22, 0.95, 1.05, 1.0); tb((0, -0.36, 1.5), (0, -0.62, 1.32), 0.14, 0.11, 5, sx=1.25); bl((0, -0.62, 1.54), 0.2, 1.05, 1.0, 0.72, neg=True)
        for s in (1, -1):
            bl((0.36 * s, -0.08, 1.62), 0.2); tb((0.38 * s, -0.1, 1.58), (0.74 * s, 0.02, 1.04), 0.145, 0.095, 6); bl((0.76 * s, 0.02, 1.0), 0.12); tb((0.75 * s, 0.0, 1.0), (0.86 * s, -0.5, 0.14), 0.125, 0.075, 12); bl((0.8 * s, -0.2, 0.7), 0.115, 0.9, 1.1, 1.4); bl((0.87 * s, -0.6, 0.07), 0.11, 1.15, 1.4, 0.55)
            tb((0.15 * s, 0.32, 0.36), (0.62 * s, 0.62, 0.12), 0.17, 0.1, 6); tb((0.62 * s, 0.62, 0.12), (1.05 * s, 1.2, 0.05), 0.1, 0.05, 14); bl((0.15 * s, -0.13, 1.42), 0.13, 1.2, 0.7, 0.9)
    o = Own('fleshfiend', B, flesh, soft=['hips', 'head', 'jaw', 'tail'] + [f'{a}{n}.{x}' for a in ('leg', 'toe') for n in 'fb' for x in 'LR'], voxel=0.02, ratio=0.11, ao=0.26, bias={'jaw': 1.4}); tg = o.tg
    o.ball((0, -0.48, 1.54), (0.17, 0.13, 0.17), MOUTH, 'head', g=0.1); [o.path(curve([(0.02 * s, -0.66, 1.7), (0.17 * s, -0.58, 1.66), (0.215 * s, -0.5, 1.52), (0.18 * s, -0.6, 1.38), (0.02 * s, -0.75, 1.3)], 8), [0.035, 0.042, 0.045, 0.045, 0.045, 0.045, 0.042, 0.035], LEG, 'head', sides=6) for s in (1, -1)]
    for s, x in SIDES:
        for u, L in ((0.045, 0.2), (0.12, 0.15), (0.17, 0.11)): tg((u * s, -0.66 + 0.8 * u * u * 2, 1.67), (0.05 * s, -0.1, -1), L, 0.026, TOOTH, 'head', rings=4)
        for u, L in ((0.035, 0.12), (0.1, 0.13)): tg((u * s, -0.72 + u, 1.33), (0.08 * s, -0.1, 1), L, 0.026, TOOTH, 'jaw', rings=4)
        tg((0.17 * s, -0.6, 1.36), (0.55 * s, -0.8, 0.75), 0.46, 0.055, TOOTH, 'jaw', bend=V((-0.4 * s, 0, 1)), bendk=1.1, rings=8); tg((0.12 * s, -0.4, 1.9), (0.35 * s, -0.2, 1), 0.42, 0.06, HORN, 'head', bend=V((0, -1, 0.4)), bendk=0.6, rings=7)
        for k in (-1, 0, 1): tg((0.87 * s + 0.07 * k, -0.7, 0.06), (0.4 * k + 0.15 * s, -1, 0.02), 0.42, 0.042, LEG, f'toef.{x}', bend=V((0, 0, -0.4)), bendk=0.2, rings=6)
        tg((0.34 * s, 0.06, 1.72), (0.5 * s, 0.6, 0.8), 0.24, 0.07, HORN, 'hips', rings=5); [tg((0.13 * s * (1 - 0.2 * k), 0.16 + 0.05 * k, 1.72 - 0.17 * k), (0.4 * s, 0.75, 0.9), 0.38 - 0.05 * k, 0.12, HORN, 'hips', flat=0.35, rings=6) for k in range(3)]
        o.ball((0.085 * s, -0.625, 1.79), (0.026, 0.018, 0.018), EYE, 'head', rot(Y_, -0.4 * s), 1, 8, 5)
    tg((0, -0.36, 1.92), (0, -0.25, 1), 0.36, 0.06, HORN, 'head', bend=V((0, -1, 0.3)), bendk=0.5, rings=6)
    def paint(p):
        sk = body(o, p, (8, 8, 18), (32, 32, 58), (84, 88, 126), 3.5); vein = ss(0.05, 0.01, np.abs(p.noise(5.0) - 0.5)) * 0.45; sk = mix(sk, rgb(96, 22, 40), vein); red = body(o, p, (84, 6, 8), (196, 30, 26), (250, 104, 74), 4.0)
        r = np.maximum(ss(-0.36, -0.56, p.y) * ss(1.2, 1.3, p.z), ss(0.55, 0.12, p.z) * ss(0.55, 0.7, p.ax)); r = np.maximum(r, ss(0.8, 1.25, p.y)); return p.layer(mix(sk, red, r), ((LEG, red), (MOUTH, one(p) * rgb(54, 4, 8)), (TOOTH, p.horn(rgb(186, 160, 116), rgb(240, 226, 192), rgb(255, 252, 240))), (HORN, p.horn(rgb(70, 48, 44), rgb(196, 166, 136), rgb(246, 232, 206))), (EYE, one(p) * rgb(255, 196, 80))))
    o.paint(paint, strength=0.7); crawler(o, [('legf', 1, 0), ('toef', -0.5, 0.12), ('legb', -0.4, 0), ('toeb', 0.3, 0.02)], ['tail'], jaw='jaw', idle=2.5, swing=24, bob=0.05, fall=0.42, lie=0, roll=44, spread=14, rear=18, lunge=0.45, sway=3)


@form
def fjordcrow():
    W = [(0.14, -0.1, 1.5), (0.72, 0.02, 1.86), (1.28, 0.0, 1.98), (2.05, 0.18, 2.0)]; T = [(0, 0.36, 1.28), (0, 0.62, 1.12), (0, 1.12, 0.86)]
    B = [('hips', (0, 0.25, 1.32), (0, -0.2, 1.48), 'root'), ('head', (0, -0.3, 1.58), (0, -0.66, 1.58), 'hips'), ('jaw', (0, -0.42, 1.52), (0, -0.7, 1.46), 'head'), ('tail_0', T[0], T[1], 'hips'), ('tail_1', T[1], T[2], 'tail_0'), ('wing.*', W[0], W[1], 'hips'), ('fore.*', W[1], W[2], 'wing.*'), ('tip.*', W[2], W[3], 'fore.*'), ('leg.*', (0.1, 0.12, 1.22), (0.13, 0.02, 0.98), 'hips')]
    def flesh(bl, tb):
        bl((0, -0.04, 1.42), 0.215, 0.95, 1.35, 0.95, rot=None); tb((0, 0.1, 1.36), (0, 0.5, 1.2), 0.19, 0.09, 6); tb((0, -0.2, 1.5), (0, -0.36, 1.58), 0.16, 0.135, 4); bl((0, -0.42, 1.6), 0.135, 0.95, 1.1, 0.95)
        for s in (1, -1): bl((0.12 * s, -0.06, 1.5), 0.12, 1, 1.3, 0.9); tb((0.1 * s, 0.1, 1.26), (0.13 * s, 0.02, 1.02), 0.085, 0.04, 4)
    o = Own('fjordcrow', B, flesh, soft=['hips', 'head', 'tail_0'], voxel=0.016, ratio=0.12, ao=0.2); tg = o.tg; fe = lambda p, d, L, w, bone, pid=FUR, **k: tg(p, d, L, w, pid, bone, **{'flat': 0.22, 'rings': 5, 'sides': 5, 'profile': lambda t: (0.75 + 0.6 * t) if t < 0.7 else max(0.02, 1.17 * (1 - (t - 0.7) / 0.3)), **k})
    # a hooked bill, open; loose feathers for a crest, a beard under the chin, a mantle down the breast
    tg((0, -0.5, 1.6), (0, -1, -0.02), 0.3, 0.062, HORN, 'head', bend=V((0, 0, -1)), bendk=0.55, rings=8); tg((0, -0.48, 1.53), (0, -1, -0.35), 0.21, 0.045, HORN, 'jaw', rings=5)
    for s, x in SIDES:
        o.ball((0.1 * s, -0.5, 1.635), (0.022, 0.03, 0.026), EYE, 'head', g=1, seg=8, rings=5)
        for k in range(4): fe((0.05 * s + 0.02 * s * k, -0.42 + 0.05 * k, 1.69 - 0.015 * k), ((0.25 + 0.2 * k) * s, 0.75, 0.75 - 0.18 * k), 0.24 + 0.02 * k, 0.034, 'head', SPIKE)
        for k in range(4): fe((0.045 * s + 0.025 * s * (k % 2), -0.47 + 0.05 * k, 1.5 - 0.02 * k), (0.25 * s, -0.15 + 0.1 * k, -1), 0.2 + 0.025 * k, 0.03, 'head', SPIKE)
        for r in range(3):
            for k in range(4): a = 0.25 + 0.55 * k; fe((0.17 * math.sin(a) * s, -0.24 + 0.14 * r + 0.05 * (1 - math.cos(a)), 1.42 - 0.17 * math.cos(a) + 0.02 * r), (0.45 * math.sin(a) * s, 0.75, -0.75), 0.25, 0.052, 'hips')
        # the wing: an arm of small lapped feathers, long narrow quills behind it, longer to the tip
        P = lambda t: curve([V((q[0] * s, q[1], q[2])) for q in W], 41)[min(40, int(t * 40))]; bn = lambda t: f'wing.{x}' if t < 0.32 else f'fore.{x}' if t < 0.6 else f'tip.{x}'
        o.path([P(t) for t in (0, 0.2, 0.4, 0.6, 0.8, 1.0)], [0.075, 0.065, 0.055, 0.045, 0.032, 0.012], FUR, [f'wing.{x}', f'wing.{x}', f'fore.{x}', f'fore.{x}', f'tip.{x}', f'tip.{x}'], sides=6, flat=0.7)
        for k in range(17): t = 0.06 + 0.055 * k; u = max(0, (t - 0.55) / 0.45); fe(P(t), (s * (0.12 + 1.5 * u), 1 - 0.35 * u, -0.18 + 0.1 * u), 0.44 + 0.2 * math.sin(2.2 * t) + 0.12 * u, 0.062, bn(t), WING)
        for k in range(12): t = 0.05 + 0.075 * k; fe(P(t) + V((0, 0.0, 0.03)), (s * (0.25 + 0.9 * max(0, t - 0.5)), 1, -0.05), 0.26, 0.056, bn(t), FUR)
        for k in range(5): a = (k + 0.5) * 0.2; fe((0.045 * s * (k + 0.5), 0.5, 1.17), (math.sin(a) * s, math.cos(a), -0.85), 0.8 - 0.04 * k, 0.085, 'tail_1', WING)
        for k in range(3): fe((0.05 * s * (k + 0.4), 0.38, 1.27), (0.25 * s * k, 1, -0.5), 0.34, 0.06, 'tail_0', FUR)
        o.path([(0.13 * s, 0.02, 1.02), (0.13 * s, -0.05, 0.9)], [0.032, 0.026], LEG, f'leg.{x}', sides=6)
        for k in (-1, 0, 1): tg((0.13 * s + 0.02 * k, -0.06, 0.9), (0.45 * k, -0.75, -0.6), 0.17, 0.024, LEG, f'leg.{x}', rings=4); tg((0.13 * s + 0.07 * k, -0.17, 0.81), (0.35 * k, -0.4, -1), 0.13, 0.022, HORN, f'leg.{x}', bend=V((0, 1, 0)), bendk=0.8, rings=5)
        tg((0.13 * s, -0.03, 0.9), (0, 0.8, -0.6), 0.17, 0.022, HORN, f'leg.{x}', bend=V((0, 0, -1)), bendk=0.6, rings=5)
    def paint(p):
        bar = ss(0.35, 0.75, np.sin((p.y * 1.0 + p.x * 0.15) * 52 + 6 * p.noise(6.0)) * 0.5 + 0.5); dk, gr = rgb(16, 20, 24), rgb(122, 142, 150); f = mix(dk * one(p), gr, bar * 0.62) * (0.62 + 0.38 * p.occ); w = mix(f, rgb(176, 196, 202), 0.55 * ss(0.72, 0.98, p.g)); sk = body(o, p, (14, 17, 20), (44, 52, 58), (112, 128, 134), 8.0); sc = np.sin(p.z * 46 + 2.2 * np.abs(np.sin(p.y * 24 + p.x * 20))); sk = mix(sk * 0.8, rgb(150, 170, 178), ss(0.55, 0.95, sc) * 0.6 * ss(-0.62, -0.5, p.y))
        return p.layer(sk, ((FUR, mix(f, dk, 0.25)), (WING, w), (SPIKE, mix(rgb(40, 48, 54) * one(p), rgb(184, 200, 206), p.g)), (LEG, one(p) * rgb(96, 104, 108) * p.occ), (HORN, p.horn(rgb(20, 22, 26), rgb(60, 64, 70), rgb(150, 156, 162))), (EYE, one(p) * rgb(255, 214, 50))))
    o.paint(paint, strength=0.6); flyer(o, [('wing', 1, 0), ('fore', 0.5, 0.08), ('tip', 0.45, 0.16)], ['tail_0', 'tail_1'], tamp=4, idle_flap=20, run_flap=30, fall=1.2, bob=0.07, idle_beats=2, jaw='jaw', lie=0, tail_ax=X_, wing_fall=-14)
    renamed(Run='Fly', Bite='Rake')


def beast_clips(o, limbs, attack='Attack', gallop=True, **k):      # a four-legged beast's, under the names the animals' packs use
    crawler(o, limbs, **k); renamed(Run='Walk', Bite=attack, Hit='Idle_HitReact_Left')
    if gallop: again('Walk', 'Gallop')
def fourlegs(spec):      # the bones of its legs: (front or back, hip, knee, foot)
    return [q for n, h, k, a in spec for q in ((f'leg{n}.*', h, k, 'hips'), (f'toe{n}.*', k, a, f'leg{n}.*'))]


def tusker(name, wool):
    """The calves of the north. The Mammoth Calf's a baby elephant: bare blue-grey hide, ears like sails, blue eyes, two stumps of tusks.
    The Emaciated one is a grown mammoth made small: a peaked skull, wool in grey hanks, tusks as long as its legs that sweep down and turn up."""
    LS = (('f', (0.27, -0.42, 0.95), (0.3, -0.42, 0.5), (0.3, -0.46, 0.06)), ('b', (0.26, 0.52, 0.9), (0.29, 0.56, 0.48), (0.29, 0.5, 0.06)))
    T = [(0, -1.18, 1.12), (0, -1.36, 0.86), (0, -1.4, 0.56), (0, -1.4, 0.2)]
    B = [('hips', (0, 0.3, 1.0), (0, -0.4, 1.1), 'root'), ('head', (0, -0.6, 1.25), (0, -1.15, 1.2), 'hips'), ('ear.*', (0.26, -0.72, 1.35), (0.66, -0.5, 1.2), 'head'), ('rump', (0, 0.75, 1.0), (0, 0.95, 0.5), 'hips')] + [(f'trunk_{i}', T[i], T[i + 1], f'trunk_{i - 1}' if i else 'head') for i in range(3)] + fourlegs(LS)
    def flesh(bl, tb):
        bl((0, -0.22, 1.08), 0.44, 0.98, 1.1, 0.98); bl((0, 0.36, 1.0), 0.43, 0.98, 1.15, 0.95); bl((0, -0.05, 0.92), 0.4, 0.95, 1.3, 0.85)
        bl((0, -0.84, 1.36), 0.33, 0.98, 1.0, 1.08); bl((0, -0.98, 1.2), 0.25, 1.05, 0.95, 1.05); tb((0, -0.6, 1.2), (0, -0.4, 1.12), 0.28, 0.36, 4)
        if wool: bl((0, -0.84, 1.68), 0.19, 0.95, 1.1, 0.9); bl((0, -0.3, 1.38), 0.28, 1, 1.2, 0.8)
        else: bl((0, -0.92, 1.5), 0.22, 1.15, 0.9, 0.7)
        tb(T[0], T[1], 0.165, 0.125, 6); tb(T[1], T[2], 0.125, 0.095, 6); tb(T[2], T[3], 0.095, 0.065, 7); bl((0, -1.14, 0.96), 0.12, 1.25, 1, 0.9); bl((0, -0.98, 0.92), 0.12, 0.9, 1.3, 0.8)
        for s, _ in SIDES:
            for n, h, k, a in LS: h, k, a = (V((q[0] * s, q[1], q[2])) for q in (h, k, a)); tb(h, k, 0.22, 0.155, 6); tb(k, a, 0.155, 0.15, 6); bl(a + V((0, -0.02, 0.02)), 0.165, 1.05, 1.1, 0.6)
            bl((0.15 * s, -1.05, 1.24), 0.12, 1, 1, 1.0); bl((0.17 * s, -1.04, 1.47), 0.1, 1.15, 1.1, 0.55)      # cheek and brow, the eye between
    o = Own(name, B, flesh, soft=['hips', 'head', 'trunk_0', 'trunk_1', 'trunk_2'] + [f'{a}{n}.{x}' for a in ('leg', 'toe') for n in 'fb' for x in 'LR'], voxel=0.022, ratio=0.085, ao=0.3); tg = o.tg
    for s, x in SIDES:
        k = 0.8 if wool else 1.25      # the ears: a flap wide at the top, drawn to a point below
        o.sheet(line((0.25 * s, -0.78, 1.36 + 0.2 * k), (0.25 * s + 0.26 * k * s, -0.62, 1.36 + 0.24 * k), (0.25 * s + 0.4 * k * s, -0.46, 1.36 + 0.02 * k)), line((0.24 * s, -0.76, 1.12), (0.24 * s + 0.2 * k * s, -0.64, 1.16 - 0.2 * k), (0.25 * s + 0.31 * k * s, -0.5, 1.2 - 0.52 * k)), 10, 6, WING, [f'ear.{x}'], th=0.03, up=(0.3 * s, -0.9, 0.1), camber=0.03, name='ear' + x)
        q = V((0.8 * s, -0.6, 0.05)).normalized(); c = K.hit(o.bt, V((0.2 * s, -1.05, 1.35)) + q * 0.6, -q)[0]; e = 0.05 if not wool else 0.038; o.ball(c - q * e * 0.5, e, EYE, 'head', g=1)
        o.ball((0.18 * s, -1.08, 1.04), (0.12, 0.12, 0.11), SKIN, 'head', g=0.6)
        if wool:
            P = curve([(0.17 * s, -1.08, 1.0), (0.3 * s, -1.3, 0.72), (0.4 * s, -1.52, 0.4), (0.38 * s, -1.86, 0.26), (0.2 * s, -2.1, 0.42), (0.06 * s, -2.14, 0.56)], 14); o.path(P, [0.085 * (1 - (i / 13) ** 2.2) + 0.008 for i in range(14)], HORN, 'head', sides=7)
        else: tg((0.15 * s, -1.12, 1.02), (0.3 * s, -0.8, -0.65), 0.22, 0.062, HORN, 'head', rings=5)
        for n, h, k_, a in LS: [tg((a[0] * s + 0.08 * j, a[1] - 0.13, 0.05), (0.3 * j, -1, -0.05), 0.1, 0.075, HORN, f'toe{n}.{x}', rings=4, flat=0.7) for j in (-1, 0, 1)]
        if wool:      # the wool: hanks in three rows down each flank, a fringe under the belly, a shock on the crown
            for r in range(3):
                for i in range(9): y = -0.55 + 0.17 * i; c = K.hit(o.bt, V((1.5 * s, y, 1.24 - 0.17 * r)), V((-s, 0, 0)))[0]; c and tg(c + V((-0.05 * s, 0, 0.05)), (0.22 * s, 0.1 * math.sin(i * 2.1), -1), 0.36 + 0.06 * ((i + r) % 3), 0.11, FUR, 'hips', flat=0.3, rings=5, sides=5)
    if wool:
        for i in range(0): a = (i - 3) * 0.5; tg((0.12 * math.sin(a), -0.86 + 0.05 * abs(i - 3), 1.78), (0.5 * math.sin(a), 0.35, 0.55), 0.2, 0.06, FUR, 'head', flat=0.4, rings=4, bend=V((0, 0.4, -1)), bendk=0.9)
        for i in range(6): tg((0.05 * (-1) ** i, -1.0 + 0.08 * i, 0.9), (0.1 * (-1) ** i, 0, -1), 0.24, 0.06, FUR, 'head', flat=0.4, rings=4)
    o.path([(0, 0.8, 1.05), (0, 0.92, 0.85), (0, 0.95, 0.6)], [0.045, 0.03, 0.022], SKIN, 'rump', sides=6); tg((0, 0.95, 0.62), (0, 0.1, -1), 0.2, 0.045, FUR, 'rump', flat=0.5)
    C = ((44, 42, 42), (104, 98, 94), (164, 156, 148)) if wool else ((40, 40, 56), (88, 90, 108), (148, 150, 164))
    def paint(p):
        sk = body(o, p, *C, 3.5); fold = ss(0.8, 0.98, np.sin(p.z * 60 + 4 * p.noise(3.0))) * ss(-1.05, -1.2, p.y); sk = sk * (1 - 0.32 * fold); sk = sk * (0.86 + 0.28 * p.noise(5.0)); sk = sk if wool else mix(sk, rgb(120, 108, 74) * p.occ, 0.55 * ss(1.35, 1.65, p.z) * ss(-0.6, -0.8, p.y)); sk = mix(sk, sk * rgb(255, 214, 190) * 1.05, 0.45 * ss(0.75, 0.5, p.z) * ss(0.35, 0.1, p.ax))
        ey = np.exp(-(((p.z - 1.36) / 0.06) ** 2 + ((p.y + 1.05) / 0.11) ** 2)) * ss(0.13, 0.17, p.ax); sk = mix(sk, rgb(26, 24, 34), 0.75 * ey)
        if wool: sk = mix(sk, rgb(116, 122, 92) * one(p) * p.occ, 0.5 * ss(-0.95, -1.1, p.y) * ss(1.1, 1.3, p.z)); w = np.maximum(ss(-0.62, -0.5, p.y) * ss(0.6, 0.7, p.z), ss(1.5, 1.6, p.z)); sk = mix(sk, mix(rgb(112, 106, 102) * one(p), rgb(200, 194, 186), ss(0.2, 0.9, p.noise(9.0) * 0.6 + 0.3 * p.up + 0.2)) * (0.55 + 0.45 * p.occ), w)
        er = mix(sk * 0.95, body(o, p, (110, 58, 48), (176, 104, 86), (206, 146, 118), 4.0), ss(0.02, 0.12, p.g) * ss(1.0, 0.85, p.g) * (0.55 if wool else 0.8))
        fur = mix(rgb(148, 142, 136) * one(p), rgb(212, 206, 198), ss(0.1, 1, p.g)) * (0.6 + 0.4 * p.occ); return p.layer(sk, ((WING, er), (FUR, fur), (HORN, p.horn(*((rgb(120, 84, 46), rgb(214, 176, 112), rgb(250, 232, 188)) if wool else (rgb(150, 124, 104), rgb(200, 178, 156), rgb(236, 222, 204))))), (EYE, one(p) * (rgb(230, 190, 60) if wool else rgb(40, 96, 220)))))
    o.paint(paint, glow=(), strength=0)
    beast_clips(o, [('legf', 1, 0), ('toef', -0.5, 0.12), ('legb', 0.9, 0.5), ('toeb', -0.45, 0.62)], 'Attack_Headbutt', False, tail=['trunk_0', 'trunk_1', 'trunk_2'], tamp=5, idle=1.2, swing=20, bob=0.03, fall=0.5, lie=0, roll=70, spread=8, rear=7, lunge=0.45, sway=1.5, tail_ax=X_)
@form
def mammothcalf(): tusker('mammothcalf', False)
@form
def emaciatedcalf(): tusker('emaciatedcalf', True)


@form
def bearcub():
    """The Arctic Grizzly Cub: round ears standing up off a round head, a short closed muzzle, a high soft rump, feet too big for it."""
    LS = (('f', (0.2, -0.3, 0.62), (0.22, -0.34, 0.32), (0.22, -0.42, 0.05)), ('b', (0.2, 0.42, 0.6), (0.24, 0.42, 0.3), (0.24, 0.32, 0.05)))
    B = [('hips', (0, 0.3, 0.7), (0, -0.25, 0.72), 'root'), ('head', (0, -0.42, 0.78), (0, -0.98, 0.7), 'hips'), ('tail', (0, 0.7, 0.72), (0, 0.85, 0.7), 'hips')] + fourlegs(LS)
    def flesh(bl, tb):
        bl((0, -0.18, 0.72), 0.31, 0.98, 1.1, 0.95); bl((0, 0.28, 0.76), 0.345, 1.0, 1.1, 1.0); bl((0, 0.05, 0.62), 0.3, 0.95, 1.2, 0.85); tb((0, -0.35, 0.74), (0, -0.6, 0.76), 0.26, 0.24, 4)
        bl((0, -0.68, 0.78), 0.255, 1.08, 0.95, 0.95); bl((0, -0.86, 0.71), 0.13, 1.05, 1.15, 0.85); bl((0, -0.96, 0.69), 0.085, 1.1, 1, 0.85); bl((0, 0.68, 0.76), 0.09)
        for s, _ in SIDES:
            bl((0.16 * s, -0.72, 0.68), 0.13); tb((0.19 * s, -0.62, 0.95), (0.235 * s, -0.6, 1.06), 0.095, 0.08, 4); bl((0.215 * s, -0.7, 1.03), 0.055, 1.0, 0.7, 1.1, neg=True)
            for n, h, k, a in LS: h, k, a = (V((q[0] * s, q[1], q[2])) for q in (h, k, a)); tb(h, k, 0.175, 0.125, 5); tb(k, a, 0.125, 0.115, 5); bl(a + V((0, -0.06, 0.01)), 0.13, 1.15, 1.35, 0.6)
    o = Own('bearcub', B, flesh, soft=['hips', 'head', 'tail'] + [f'{a}{n}.{x}' for a in ('leg', 'toe') for n in 'fb' for x in 'LR'], voxel=0.016, ratio=0.1, ao=0.25); tg = o.tg; o.ball((0, -1.035, 0.72), (0.048, 0.034, 0.034), MOUTH, 'head', g=0.3)
    o.eyes(0.1, -0.88, 0.83, (0.026, 0.026, 0.028), d=(0.5, -0.8, 0.1))
    for s, x in SIDES:
        for n, h, k, a in LS: [tg((a[0] * s + 0.06 * j, a[1] - 0.2, 0.04), (0.2 * j, -1, -0.25), 0.07, 0.018, HORN, f'toe{n}.{x}', rings=3, sides=5) for j in (-1.2, -0.4, 0.4, 1.2)]
        for i in range(3): tg((0.2 * s, -0.6 + 0.07 * i, 0.68 - 0.02 * i), (0.6 * s, 0.6, -0.7), 0.13, 0.05, FUR, 'head', flat=0.4, rings=4)
    def paint(p):
        st = 0.5 + 0.5 * np.sin(p.y * 30 + p.z * 40 + 7 * p.noise(5.0)); sk = body(o, p, (150, 146, 138), (216, 212, 204), (250, 248, 242), 3.0) * (0.95 + 0.06 * st) * (0.9 + 0.2 * p.noise(9.0)); sk = mix(sk, rgb(176, 160, 142) * p.occ, 0.5 * ss(0.3, 0.05, p.z)); sk = mix(sk, rgb(120, 98, 92) * one(p), 0.8 * ss(0.95, 1.0, p.z) * ss(0.4, 0.8, p.front) * ss(0.12, 0.17, p.ax))
        rim = np.exp(-(((p.ax - 0.1) / 0.036) ** 2 + ((p.z - 0.83) / 0.034) ** 2)) * ss(-0.75, -0.85, p.y); sk = mix(sk, rgb(74, 64, 60), 0.75 * rim); m = np.exp(-((p.z - 0.655 - 0.25 * p.ax) / 0.009) ** 2) * ss(-0.86, -0.95, p.y) * ss(0.11, 0.07, p.ax); sk = mix(sk, rgb(60, 40, 40), 0.85 * m)
        return p.layer(sk, ((FUR, sk * 1.02), (MOUTH, one(p) * rgb(30, 26, 28)), (HORN, p.horn(rgb(60, 54, 50), rgb(110, 100, 92), rgb(170, 160, 150))), (EYE, one(p) * rgb(20, 18, 22))))
    o.paint(paint, glow=(), strength=0); beast_clips(o, [('legf', 1, 0), ('toef', -0.5, 0.12), ('legb', 0.9, 0.5), ('toeb', -0.45, 0.62)], tail=['tail'], tamp=4, idle=1.2, swing=26, bob=0.03, fall=0.32, lie=0, roll=76, spread=8, rear=10, lunge=0.35, sway=2)


@form
def cragstalker():
    """The Crag Stalker: a lynx crouched to spring, spotted close all over, black-tufted ears up, black at the eyes and brow, two long fangs."""
    LS = (('f', (0.2, -0.42, 0.78), (0.28, -0.4, 0.4), (0.26, -0.62, 0.06)), ('b', (0.2, 0.62, 0.8), (0.3, 0.46, 0.42), (0.27, 0.62, 0.06)))
    B = [('hips', (0, 0.4, 0.82), (0, -0.35, 0.86), 'root'), ('head', (0, -0.6, 0.86), (0, -1.12, 0.76), 'hips'), ('jaw', (0, -0.78, 0.72), (0, -1.06, 0.62), 'head'), ('tail', (0, 0.85, 0.86), (0, 1.12, 0.84), 'hips')] + fourlegs(LS)
    def flesh(bl, tb):
        bl((0, -0.32, 0.82), 0.29, 0.95, 1.1, 1.05); bl((0, 0.15, 0.82), 0.235, 0.9, 1.5, 0.95); bl((0, 0.58, 0.84), 0.265, 0.95, 1.05, 1.05); bl((0, -0.3, 1.02), 0.17, 1.1, 1.1, 0.8); tb((0, -0.45, 0.9), (0, -0.72, 0.86), 0.23, 0.19, 5); tb((0, 0.8, 0.88), (0, 1.12, 0.86), 0.075, 0.06, 5)
        bl((0, -0.8, 0.86), 0.23, 1.12, 1.0, 0.92); bl((0, -0.92, 0.95), 0.12, 1.5, 0.8, 0.6); tb((0, -0.88, 0.82), (0, -1.1, 0.78), 0.14, 0.1, 4, sx=1.1); tb((0, -0.8, 0.72), (0, -1.03, 0.655), 0.1, 0.06, 4, sx=1.1)
        for s, _ in SIDES:
            bl((0.2 * s, -0.34, 0.9), 0.19, 0.8, 1, 1.1); bl((0.19 * s, 0.6, 0.76), 0.2, 0.8, 1.1, 1.15); bl((0.07 * s, -1.06, 0.765), 0.06, 1, 1, 0.8)
            for n, h, k, a in LS: h, k, a = (V((q[0] * s, q[1], q[2])) for q in (h, k, a)); tb(h, k, 0.15, 0.1, 6); tb(k, a, 0.1, 0.075, 6); bl(a + V((0, -0.05, 0.0)), 0.095, 1.15, 1.45, 0.62)
    o = Own('cragstalker', B, flesh, soft=['hips', 'head', 'jaw', 'tail'] + [f'{a}{n}.{x}' for a in ('leg', 'toe') for n in 'fb' for x in 'LR'], voxel=0.016, ratio=0.1, ao=0.22, bias={'jaw': 1.4}); tg = o.tg; o.ball((0, -1.15, 0.805), (0.036, 0.024, 0.024), MOUTH, 'head', g=0.3)
    o.eyes(0.1, -0.98, 0.9, (0.042, 0.022, 0.026), d=(0.5, -0.85, 0.15))
    for s, x in SIDES:
        tg((0.13 * s, -0.76, 1.0), (0.45 * s, 0.05, 1), 0.23, 0.125, FUR, 'head', flat=0.4, rings=6); tg((0.215 * s, -0.75, 1.17), (0.45 * s, 0.1, 1), 0.13, 0.03, SPIKE, 'head', rings=4); tg((0.055 * s, -1.07, 0.745), (0.06 * s, -0.05, -1), 0.24, 0.032, TOOTH, 'head', bend=V((0, 0.5, 0)), bendk=0.4, rings=6)
        for i in range(4): tg((0.17 * s, -0.78 + 0.05 * i, 0.8 - 0.05 * i), (0.7 * s, 0.35, -0.75), 0.2, 0.055, FUR, 'head', flat=0.35, rings=4)
        for n, h, k, a in LS: [tg((a[0] * s + 0.045 * j, a[1] - 0.16, 0.045), (0.2 * j, -1, -0.15), 0.11, 0.022, HORN, f'toe{n}.{x}', bend=V((0, 0, -1)), bendk=0.8, rings=4) for j in (-1, 0, 1)]
    def paint(p):
        sk = body(o, p, (150, 84, 24), (222, 150, 54), (250, 200, 110), 3.0); low = np.maximum(ss(0.66, 0.5, p.z) * ss(0.35, 0.1, p.ax), ss(0.22, 0.08, p.z)); low = np.maximum(low, ss(0.8, 0.72, p.z) * ss(-0.85, -0.95, p.y)); sk = mix(sk, body(o, p, (176, 164, 146), (232, 224, 208), (255, 252, 244), 3.0), low)
        g = 46.0; u, v, w = p.x * g, p.y * g * 0.8, p.z * g; sp = np.cos(u + 1.3 * np.sin(w * 0.7)) * np.cos(v + 1.1 * np.sin(u * 0.6)) + np.cos(w + np.sin(v * 0.8)) * 0.9; dot = ss(0.45, 0.75, sp + 0.5 * (p.noise(6.0) - 0.5)); sk = mix(sk, rgb(44, 24, 14), dot * 0.9 * (1 - 0.7 * low) * ss(-0.95, -0.8, p.y)); wm = np.clip(np.exp(-(((p.ax - 0.1) / 0.06) ** 2 + ((p.z - 0.96) / 0.022) ** 2)) + ss(0.86, 0.79, p.z) * ss(0.02, 0.06, p.ax), 0, 1) * ss(-0.85, -0.93, p.y); sk = mix(sk, rgb(250, 242, 222) * p.occ, 0.9 * wm); ridge = ss(0.07, 0.03, p.ax) * ss(0.95, 1.05, p.z); sk = mix(sk, rgb(54, 30, 18), ridge * 0.75)
        ey = np.clip(1.6 * np.exp(-(((p.ax - 0.11) / 0.07) ** 2 + ((p.z - 0.905 - 0.4 * (p.ax - 0.1)) / 0.045) ** 2)), 0, 1) * ss(-0.82, -0.92, p.y); ch = ss(0.8, 0.97, np.sin(p.z * 70 - p.ax * 30)) * ss(-0.7, -0.78, p.y) * ss(0.1, 0.13, p.ax); sk = mix(sk, rgb(24, 14, 12), np.maximum(ey, ch * 0.8))
        return p.layer(sk, ((FUR, mix(rgb(214, 146, 60) * one(p), rgb(250, 224, 170), p.g) * (0.6 + 0.4 * p.occ)), (SPIKE, one(p) * rgb(26, 18, 16)), (MOUTH, one(p) * rgb(74, 34, 32)), (TOOTH, p.horn(rgb(214, 200, 170), rgb(250, 244, 226), rgb(255, 255, 250))), (HORN, p.horn(rgb(30, 24, 22), rgb(80, 68, 60), rgb(150, 136, 120))), (EYE, one(p) * rgb(255, 224, 90))))
    o.paint(paint, glow=(), strength=0); beast_clips(o, [('legf', 1, 0), ('toef', -0.5, 0.12), ('legb', 0.9, 0.5), ('toeb', -0.45, 0.62)], tail=['tail'], jaw='jaw', tamp=8, idle=1.2, swing=30, bob=0.04, fall=0.5, lie=0, roll=80, spread=10, rear=12, lunge=0.5, sway=2)


@form
def mamtothblood():
    """The Blood of Mam'toth: a clear dark drop drawn up to a point, bubbles hanging in it, a thin torn skirt where it meets the floor; nothing in its belly."""
    B = [('hips', (0, 0, 0.1), (0, 0, 0.6), 'root'), ('head', (0, 0, 0.6), (0, 0, 1.3), 'hips')]
    def flesh(bl, tb): bl((0, 0, 0.3), 0.6, 1.05, 1.0, 0.62); bl((0, 0, 0.62), 0.6, 1.12, 1.06, 0.9); tb((0, 0, 0.75), (0, 0.02, 1.42), 0.5, 0.06, 9)
    o = Own('mamtothblood', B, flesh, voxel=0.028, ratio=0.12, ao=0.3)
    n = 42; vs, gs, fs = [], [], []
    for r, z, g in ((0.5, 0.2, 0.2), (0.78, 0.05, 0.5), (1.0, 0.09, 1.0)):
        for k in range(n): a = math.tau * k / n; q = r * (1 + (0.13 * math.sin(a * 7) + 0.07 * math.sin(a * 12 + 1) if r == 1.0 else 0)); vs.append(V((math.sin(a) * q, math.cos(a) * q, z + (0.07 * math.sin(a * 7 + 1.2) if r > 0.7 else 0)))); gs.append(g)
    fs = [(i * n + k, i * n + (k + 1) % n, i * n + n + (k + 1) % n, i * n + n + k) for i in range(2) for k in range(n)]; o.bits.add(vs, fs, WING, gs, 'hips')
    for a, z, r in ((-0.35, 0.82, 0.19), (0.45, 0.68, 0.15), (0.2, 0.36, 0.23), (-0.12, 1.12, 0.09), (-1.0, 0.72, 0.08), (2.5, 0.62, 0.17), (3.6, 0.85, 0.12)):
        q = V((math.sin(a), -math.cos(a), 0)); c = K.hit(o.bt, V((0, 0, z)) + q * 2, -q)[0]; c and o.ball(c - q * r * 1.35, (r, r, r), GLOW, 'head' if z > 0.75 else 'hips', g=0.5, seg=14, rings=10)
    def paint(p):
        sk = mix(rgb(20, 20, 48) * one(p), rgb(78, 78, 122), 0.55 * ss(-0.2, 1, p.up) + 0.3 * p.noise(2.0)); fl = ss(0.85, 1.0, np.sin(p.z * 20 + 3 * np.sin(p.x * 4) + 2 * p.noise(2.0))); sk = mix(sk, rgb(130, 128, 176), 0.4 * fl); edge = ss(0.45, 0.1, np.abs(p.front)) * 0.3; sk = mix(sk, rgb(120, 126, 176), edge)
        bu = mix(rgb(70, 64, 130) * one(p), rgb(96, 170, 176), ss(-0.6, 0.7, p.up)); hi = ss(0.55, 0.9, p.up * 0.6 + p.front * 0.45); bu = mix(bu, rgb(214, 240, 246), 0.8 * hi); bu = mix(bu, rgb(140, 200, 206), 0.5 * ss(0.35, 0.05, p.front)); wt = mix(sk, rgb(120, 128, 180), ss(0.4, 1, p.g)); return p.layer(sk, ((WING, wt), (GLOW, bu)))
    mats = K.materials; K.materials = lambda f, parts, tex, kinds: mats(f, parts, tex, {k or '_clear': v for k, v in kinds.items()}); o.paint(paint, glow=(GLOW,), strength=0.25)      # (clear: src/ui/models.ts draws it half see-through)
    H = lambda r, q=None: {'hips': (r, q)}; hd = lambda r: {'head': (r, None)}
    idle = lambda t: merge(H([rt(Y_, 2 * S(t))], (0, 0, 0.0)), hd([rt(X_, 5 * S(t)), rt(Y_, 6 * S(t, 1, 0.25))])); run = lambda t: merge(H([rt(X_, 5 * S(t, 2))], (0, 0, 0.03 * abs(S(t)))), hd([rt(X_, -12 + 12 * S(t, 2, 0.2)), rt(Y_, 6 * S(t))]))
    def slam(t): w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge(H([rt(X_, -8 * w + 14 * h)], (0, 0.1 * w - 0.35 * h, 0.05 * w)), hd([rt(X_, -24 * w + 46 * h)]))
    hit = lambda t: merge(H([rt(Y_, 8 * math.sin(math.pi * sm(t)))], (0, 0.1 * math.sin(math.pi * sm(t)), 0)), hd([rt(X_, -22 * math.sin(math.pi * sm(t)))])); death = lambda t: merge(H([], (0, 0, -0.55 * sm(t / 0.8))), hd([rt(X_, 40 * sm(t / 0.7)), rt(Y_, 24 * sm(t / 0.8))]))
    o.clips(idle, run, slam, hit, death); renamed(Run='Walk', Bite='Slam')


@form
def quetzscion():
    """The Scion of Quetz'lun: a white serpent reared in a hook, dark rings down its throat between two edges of white lace, a white mask under a crown of dark blades, and a
    dragon's wings, white and black along the arm, amber skin between their fingers; a webbed coil of a tail."""
    P = curve([(0, -0.62, 2.5), (0, -0.46, 2.36), (0, -0.2, 2.12), (0, -0.08, 1.7), (0, -0.02, 1.2), (0, 0.1, 0.72), (0, 0.42, 0.36), (0, 0.86, 0.3), (0, 1.16, 0.56), (0, 1.12, 0.86)], 28); R = [0.8 * r for r in (0.1, 0.125, 0.135, 0.15, 0.165, 0.175, 0.18, 0.18, 0.178, 0.175, 0.17, 0.165, 0.16, 0.155, 0.148, 0.14, 0.132, 0.124, 0.115, 0.105, 0.095, 0.085, 0.075, 0.065, 0.055, 0.045, 0.034, 0.02)]
    W = [(0.1, 0.0, 1.86), (0.72, 0.1, 2.12), (1.3, 0.12, 2.1), (2.1, 0.3, 1.92)]; at = lambda i: tuple(P[i])
    B = [('hips', at(13), at(7), 'root'), ('neck', at(7), at(3), 'hips'), ('head', at(3), (0, -1.0, 2.42), 'neck'), ('jaw', (0, -0.6, 2.36), (0, -0.92, 2.26), 'head'), ('tail_0', at(13), at(18), 'hips'), ('tail_1', at(18), at(23), 'tail_0'), ('tail_2', at(23), at(27), 'tail_1'), ('wing.*', W[0], W[1], 'neck'), ('tip.*', W[1], W[3], 'wing.*')]
    def flesh(bl, tb):
        for i in range(27): bl(P[i], R[i], 1.0, 1.0, 1.0); bl(P[i].lerp(P[i + 1], 0.5), (R[i] + R[i + 1]) / 2)
        bl((0, -0.62, 2.5), 0.15, 1.0, 1.1, 0.95); tb((0, -0.68, 2.49), (0, -1.02, 2.4), 0.12, 0.065, 6); tb((0, -0.62, 2.39), (0, -0.92, 2.28), 0.075, 0.045, 5)
        for s, _ in SIDES: bl((0.08 * s, -0.72, 2.555), 0.05, 1, 1.6, 0.8)
    o = Own('quetzscion', B, flesh, soft=['hips', 'neck', 'head', 'tail_0', 'tail_1', 'tail_2'], voxel=0.016, ratio=0.1, ao=0.2, bias={'head': 1.3}); tg = o.tg; bone = lambda i: 'neck' if i < 7 else 'hips' if i < 13 else 'tail_0' if i < 18 else 'tail_1' if i < 23 else 'tail_2'
    for i in range(2, 26):      # the scutes: a white plate across the throat at every turn, its two ends curled out past the flank
        d = (P[i + 1] - P[i]).normalized(); fr = d.cross(V((1, 0, 0))).normalized(); fr = -fr if (fr.y > 0 if i < 14 else fr.z > 0) else fr; bn = bone(i); c = K.hit(o.bt, P[i] + fr * 0.5, -fr)[0] or P[i] + fr * R[i]; r = max((c - P[i]).length, 0.03); m = Matrix((V((1, 0, 0)), fr, d)).transposed().to_quaternion(); o.ball(P[i] + fr * r * 0.5, (r * 0.8, r * 0.66, min(0.1, r * 0.75)), MOUTH, bn, m, 0.7, 10, 6)
        for s in (1, -1): tg(P[i] + fr * r * 0.35 + V((s * r * 0.75, 0, 0)), V((s, 0, 0)) - d * 0.4 - fr * 0.5, 0.05 + r * 0.8, r * 0.5, SHELL, bn, flat=0.7, rings=4, sides=5)
    for s, x in SIDES:
        for a, z0, L, u in ((0.12, 0.0, 0.62, 1.0), (0.45, -0.02, 0.52, 0.75), (0.85, -0.06, 0.42, 0.4), (1.2, -0.12, 0.32, 0.0)): tg((0.07 * s + 0.05 * s * a, -0.6 + 0.03 * a, 2.6 + z0), (a * s, 0.75, u), L, 0.066, SPIKE, 'head', flat=0.55, rings=6, bend=V((0, -0.2, 1)), bendk=0.3)
        tg((0.1 * s, -0.66, 2.44), (s, 0.55, -0.35), 0.28, 0.055, SHELL, 'head', flat=0.4, rings=5); tg((0.035 * s, -0.99, 2.4), (0.05 * s, -0.1, -1), 0.11, 0.018, TOOTH, 'head', rings=4)
        Q = lambda t: curve([V((q[0] * s, q[1], q[2])) for q in W], 41)[min(40, int(round(t * 40)))]; bn = lambda t: f'wing.{x}' if t < 0.34 else f'tip.{x}'      # the wing's arm: white plates to the elbow, black blades past it
        o.path([Q(t) for t in (0, 0.17, 0.33)], [0.12, 0.1, 0.085], SHELL, f'wing.{x}', sides=7); o.path([Q(t) for t in (0.33, 0.55, 0.78, 1.0)], [0.065, 0.055, 0.04, 0.01], SPIKE, f'tip.{x}', sides=7)
        for k in range(4): t = 0.04 + 0.09 * k; tg(Q(t) + V((0, 0.02, 0.03)), (0.55 * s, 0.35, 0.75), 0.3 + 0.03 * k, 0.11, SHELL if k % 2 else SPIKE, bn(t), flat=0.35, rings=5)
        for k in range(4): t = 0.4 + 0.13 * k; tg(Q(t), (s, 0.45 - 0.05 * k, 0.28), 0.42, 0.1, SPIKE, bn(t), flat=0.35, rings=5)
        tl = lambda t: V((s * (0.1 + 1.5 * t), 0.34 + 0.1 * t, 1.42 - 0.02 * t + 0.32 * t * t)); o.sheet(lambda t: Q(t * 0.95), tl, 26, 6, WING, [f'wing.{x}', f'tip.{x}'], th=0.012, up=(0, 1, 0.2), split=0.36, scallop=0.24, ribs=4, name='wing' + x)
        for k in range(1, 5): t = k / 4; a, b = Q(t * 0.95 * 0.99), tl(t * 0.99); o.path([a, a.lerp(b, 0.5) + V((0, -0.02, 0)), a.lerp(b, 1.02)], [0.03, 0.022, 0.008], SPIKE, bn(t * 0.9), sides=5)
    c = [P[i] for i in (17, 19, 21, 23, 25, 27)]; o.sheet(lambda t: curve(c, 21)[min(20, int(t * 20))], lambda t: curve([p + V((0, (p.y - 0.75) * 0.35 + 0.02, -0.26 if i < 2 else -0.1 if i < 4 else 0.12)) + V((0, 0.16 if i > 2 else 0, 0)) for i, p in enumerate(c)], 21)[min(20, int(t * 20))], 14, 3, WING, ['tail_1'], th=0.01, up=(1, 0, 0), scallop=0.3, ribs=4, name='coil'); o.eyes(0.08, -0.78, 2.53, (0.024, 0.034, 0.02))
    def paint(p):
        bk = body(o, p, (112, 100, 96), (206, 198, 192), (246, 242, 236), 5.0) * (0.8 + 0.2 * ss(-0.4, 0.6, np.sin(p.z * 46 + p.y * 30))); fc = ss(-0.6, -0.68, p.y) * ss(2.3, 2.4, p.z); wh = body(o, p, (150, 142, 136), (226, 222, 216), (255, 254, 250), 4.0); dark = np.exp(-(((p.ax - 0.08) / 0.035) ** 2 + ((p.z - 2.53) / 0.035) ** 2)); sk = mix(bk, mix(wh, rgb(120, 20, 16), 0.8 * dark), fc)
        v = ss(0.03, 0.01, np.abs(p.noise(5.0) - 0.5)); web = mix(rgb(188, 116, 58) * one(p), rgb(250, 204, 140), ss(0.1, 0.8, p.g)); web = mix(web, rgb(120, 74, 44), 0.35 * v + 0.35 * ss(0.9, 1, p.g)) * (0.7 + 0.3 * p.occ)
        return p.layer(sk, ((SHELL, mix(rgb(170, 160, 152) * one(p), rgb(255, 254, 250), p.g) * (0.62 + 0.38 * p.occ)), (SPIKE, p.horn(rgb(22, 16, 18), rgb(70, 56, 54), rgb(150, 130, 120))), (WING, web), (MOUTH, mix(rgb(44, 36, 38) * one(p), rgb(126, 112, 108), ss(0.2, 1, p.up * 0.5 + 0.5)) * (0.5 + 0.5 * p.occ)), (TOOTH, one(p) * rgb(250, 246, 236)), (EYE, one(p) * rgb(255, 90, 40))))
    o.paint(paint, strength=0.8); flyer(o, [('wing', 1, 0), ('tip', 0.5, 0.12)], ['tail_0', 'tail_1', 'tail_2'], tamp=8, idle_flap=14, run_flap=24, fall=0.3, bob=0.07, idle_beats=1, jaw='jaw', lie=0, tail_ax=X_, wing_fall=-26); renamed(Run='Fly'); again('Bite', 'Breath')


@form
def skytalon():
    """The Emerald Skytalon: a bird of the Dream grown from leaves: a ruff of them round a small dark violet-eyed face, bare vine arms opening into a leaf at the tip, pale claws bunched beneath, a long leaf of a tail."""
    W = [(0.16, -0.02, 1.52), (0.78, 0.06, 1.44), (1.42, 0.04, 1.86), (1.85, 0.1, 2.72)]; T = [(0, 0.5, 1.36), (0, 0.85, 1.18), (0, 1.5, 0.9)]
    B = [('hips', (0, 0.3, 1.42), (0, -0.2, 1.5), 'root'), ('head', (0, -0.3, 1.52), (0, -0.7, 1.42), 'hips'), ('jaw', (0, -0.5, 1.38), (0, -0.7, 1.3), 'head'), ('tail_0', T[0], T[1], 'hips'), ('tail_1', T[1], T[2], 'tail_0'), ('wing.*', W[0], W[1], 'hips'), ('tip.*', W[1], W[2], 'wing.*'), ('leaf.*', W[2], W[3], 'tip.*'), ('leg.*', (0.13, -0.05, 1.28), (0.16, -0.2, 1.02), 'hips')]
    def flesh(bl, tb):
        bl((0, 0.05, 1.46), 0.27, 1.0, 1.35, 0.95); tb((0, 0.3, 1.42), T[1], 0.2, 0.06, 7); bl((0, -0.38, 1.5), 0.2, 1.0, 1.0, 1.0); bl((0, -0.6, 1.46), 0.13, 1.05, 0.8, 1.0); tb((0, -0.6, 1.44), (0, -0.74, 1.41), 0.09, 0.05, 4); tb((0, -0.45, 1.38), (0, -0.66, 1.31), 0.07, 0.035, 4)
        for s in (1, -1): bl((0.16 * s, -0.02, 1.48), 0.14)
    o = Own('skytalon', B, flesh, soft=['hips', 'head', 'tail_0', 'tail_1'], voxel=0.018, ratio=0.12, ao=0.25); tg = o.tg; leaf = lambda p, d, L, w, bone, pid=FUR, **k: tg(p, d, L, w, pid, bone, **{'flat': 0.2, 'rings': 6, 'sides': 5, 'profile': lambda t: math.sin(math.pi * min(1, 0.12 + 0.88 * t) ** 0.75) + 0.02, **k})
    for r, (y, z, rad_, L, lean, n) in enumerate(((-0.62, 1.47, 0.1, 0.17, -0.25, 8), (-0.5, 1.5, 0.15, 0.26, 0.2, 9), (-0.36, 1.52, 0.18, 0.32, 0.7, 9), (-0.16, 1.52, 0.2, 0.36, 1.1, 9), (0.06, 1.49, 0.2, 0.36, 1.5, 9), (0.26, 1.45, 0.17, 0.36, 2.0, 8))):      # the ruff: broad leaves lapped like a cabbage's, close round the face, opening back
        for k in range(n):
            a = math.tau * (k + 0.5 * (r % 2)) / n; q = V((math.sin(a), 0, math.cos(a))); leaf(V((0, y, z)) + q * rad_, q + V((0, lean, 0)), L * (0.65 if math.cos(a) < -0.6 else 1), 0.13 + 0.012 * r, 'head' if r < 3 else 'hips', flat=0.22, bend=V((0, 1, 0)) - q * 0.6, bendk=1.0, profile=lambda t: (math.sin(math.pi * min(1, 0.2 + 0.8 * t) ** 0.9)) ** 0.6 + 0.02)
    for s, x in SIDES:
        Q = [V((q[0] * s, q[1], q[2])) for q in W]; o.path([Q[0], Q[0].lerp(Q[1], 0.5) + V((0, 0, 0.04)), Q[1]], [0.085, 0.06, 0.055], LEG, f'wing.{x}', sides=7); o.path([Q[1], Q[1].lerp(Q[2], 0.5) + V((0.05 * s, 0, -0.03)), Q[2]], [0.055, 0.05, 0.04], LEG, f'tip.{x}', sides=7)
        for k in range(3): leaf(Q[1].lerp(Q[2], 0.1 + 0.32 * k), (0.4 * s, 0.75, 0.2 + 0.1 * k), 0.42 + 0.16 * k, 0.11, f'tip.{x}', WING)
        leaf(Q[2] - V((0.03 * s, 0, 0.1)), (0.4 * s, 0.05, 1), 1.18, 0.25, f'leaf.{x}', WING, rings=9, bend=V((-s, 0.2, 0)), bendk=0.3); leaf(Q[2] - V((0, 0, 0.05)), (-0.35 * s, 0.45, 1), 0.78, 0.17, f'leaf.{x}', WING, rings=7); leaf(Q[1].lerp(Q[2], 0.8), (0.95 * s, 0.5, 0.75), 0.6, 0.13, f'leaf.{x}', WING, rings=6)
        leaf(Q[0].lerp(Q[1], 0.75), (0.15 * s, 0.5, -1), 0.62, 0.12, f'wing.{x}', WING, rings=7); o.path([(0.13 * s, -0.05, 1.32), (0.16 * s, -0.16, 1.1)], [0.07, 0.045], LEG, f'leg.{x}', sides=6)
        for k in (-1, 0, 1): tg((0.16 * s + 0.045 * k, -0.18, 1.11), (0.35 * k, -0.6, -0.9), 0.26, 0.038, HORN, f'leg.{x}', bend=V((0, 0.8, -0.6)), bendk=0.8, rings=6)
        o.ball((0.07 * s, -0.7, 1.485), (0.036, 0.022, 0.022), EYE, 'head', rot(Y_, -0.4 * s), 1, 8, 5); leaf((0.06 * s, 0.75, 1.24), (0.3 * s, 1, -0.45), 0.7, 0.12, 'tail_1', WING, rings=7); leaf((0.12 * s, 0.4, 1.36), (0.55 * s, 1, -0.3), 0.55, 0.12, 'tail_0')
    leaf((0, 0.72, 1.25), (0, 1, -0.5), 1.15, 0.17, 'tail_1', WING, rings=9); tg((0, -0.7, 1.43), (0, -1, -0.5), 0.13, 0.04, HORN, 'head', bend=V((0, 0, -1)), bendk=0.7, rings=6)
    def paint(p):
        sk = body(o, p, (14, 66, 34), (38, 128, 70), (110, 210, 120), 4.0); vein = ss(0.75, 1, np.sin(p.y * 40 + p.x * 34 + p.z * 40)); lf = mix(rgb(24, 112, 52) * one(p), rgb(132, 226, 116), ss(0.1, 0.95, p.g)); lf = mix(lf, rgb(210, 255, 214), 0.25 * vein) * (0.58 + 0.42 * p.occ); wg = mix(rgb(16, 120, 62) * one(p), rgb(108, 236, 140), ss(0.15, 0.9, p.g)); wg = mix(wg, rgb(20, 120, 84), 0.4 * ss(0.7, 0.95, np.sin(p.z * 26 + p.x * 14))) * (0.65 + 0.35 * p.occ)
        return p.layer(sk, ((FUR, lf), (WING, wg), (LEG, body(o, p, (8, 60, 46), (28, 128, 86), (96, 204, 140), 7.0)), (HORN, p.horn(rgb(120, 190, 150), rgb(206, 246, 214), rgb(244, 255, 244))), (EYE, one(p) * rgb(206, 120, 255))))
    o.paint(paint, strength=0.9); flyer(o, [('wing', 1, 0), ('tip', 0.45, 0.1), ('leaf', 0.4, 0.2)], ['tail_0', 'tail_1'], tamp=5, idle_flap=18, run_flap=28, fall=1.05, bob=0.08, idle_beats=1, jaw='jaw', lie=0, tail_ax=X_, wing_fall=-10)


if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    F.OUT = os.path.abspath(args[1])
    # (the clips are keyed before the export: finish() writes the file, so it waits for them)
    done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k))
    FORMS[args[2]](); [fin(*a, **k) for a, k in done]
