# What Ulduar grows and hides, each on a rig of its own (kit: outfliers.py):
#
#   yoggsaron      a hill of green and violet hide that is one mouth: a wide arch hung with fangs, two long tusks in the middle of
#                  it, four small maws up its brow, great side fangs hooked in, more teeth standing out of the ground before it, two
#                  arms of tentacle behind
#   crushtentacle  a trunk of pale teal out of the floor, arched over forward, shingled with crystal scales, a burr of spines for a head
#   constellation  the Living Constellation: a burning star in a lattice of small ones, joined by lines of light
#   leafent        the Mangrove Ents: the old wood's treant (treant.blend) in full yellow leaf at its boughs and wrists
#
#   python scripts/blender/ulduardeep.py <treant.blend, for the ent> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outfliers import *
import outfliers as OF, elemkit as K, northkit as N, bmesh
SRC, OUT, FORM = sys.argv[-3:]; OUT = os.path.abspath(OUT); OF.OUT = OUT; FORMS.clear()
swing = lambda t: (sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)), sm((t - 0.44) / 0.1) * (1 - sm((t - 0.66) / 0.34)))      # wind up, blow
hurt = lambda t: math.sin(math.pi * sm(t))


@form
def yoggsaron():
    ARCH = [(-2.75, -0.75, 0.0), (-2.6, -0.7, 0.75), (-2.15, -0.75, 1.42), (-1.45, -0.95, 1.75), (-0.75, -1.15, 1.78), (0, -1.3, 1.95), (0.75, -1.15, 1.78), (1.45, -0.95, 1.75), (2.15, -0.75, 1.42), (2.6, -0.7, 0.75), (2.75, -0.75, 0.0)]
    TN = [(2.1, 1.3, 0.2), (2.5, 1.5, 1.5), (2.55, 1.3, 2.6), (2.25, 0.75, 3.3), (1.95, 0.2, 3.35)]
    B = [('hips', (0, 1.3, 0.1), (0, 0.4, 0.6), 'root'), ('crown', (0, 1.6, 0.5), (0, -1.2, 1.9), 'hips')] + [(f'arm{i}.*', TN[i], TN[i + 1], f'arm{i - 1}.*' if i else 'hips') for i in range(4)]
    def flesh(bl, tb):
        for a, b_ in zip(ARCH, ARCH[1:]): tb(a, b_, 0.44, 0.44, 6)
        bl((0, 0.9, 1.0), 1.5, 1.5, 1.0, 0.95); bl((1.3, 0.75, 0.8), 1.15, 1.1, 1, 1); bl((-1.3, 0.75, 0.8), 1.15, 1.1, 1, 1)      # the hill behind; the mouth is the hollow in front of it
        for s in (1, -1):
            bl((0.95 * s, -1.0, 2.05), 0.42, 1.2, 1, 0.9); bl((2.1 * s, -0.85, 1.75), 0.4, 1.1, 1, 0.95); bl((0.42 * s, -1.5, 1.95), 0.3, 1, 1.1, 0.9); tb((0.3 * s, -1.2, 2.2), (1.0 * s, 0.6, 2.35), 0.24, 0.3, 6); tb((2.0 * s, -0.7, 1.95), (1.8 * s, 0.6, 1.75), 0.26, 0.34, 6)
            for i in range(4): a, b_ = ((TN[k][0] * s, *TN[k][1:]) for k in (i, i + 1)); tb(a, b_, 0.34 - 0.07 * i, 0.27 - 0.07 * i, 7)
        bl((0, -1.55, 1.82), 0.26, 1.1, 1, 0.8)
    o = Own('yoggsaron', B, flesh, soft=['hips', 'crown'] + [f'arm{i}.{x}' for i in range(4) for x in 'LR'], pos=0.3, voxel=0.045, ratio=0.12, ao=0.35, smooth=5, bias={'crown': 1.6}); tg = o.tg; rnd = random.Random(4)
    arch = curve(ARCH, 41)
    for i in range(3, 38):      # the upper teeth, two ranks, longest towards the middle, two tusks of all
        p = arch[i]; mid = 1 - abs(i - 20) / 20; dn = V((0, 0, 1)).lerp(V((-p.x, 0, 0)).normalized() if abs(p.x) > 0.1 else V((0, 0, 0)), 0.0); q = V((p.x * 0.9, p.y - 0.16 * (i % 2), p.z - 0.3 if abs(p.x) < 2.2 else p.z)); d = V((-0.08 * p.x if abs(p.x) < 2.2 else -0.9 * (1 if p.x > 0 else -1), -0.1, -1 if abs(p.x) < 2.2 else -0.35)); tg(q, d, (0.34 + 0.34 * mid) * rnd.uniform(0.7, 1.2), 0.075, TOOTH, 'crown', bend=V((0, 0.4, -1)), bendk=0.5, sides=5, rings=5)
    for s, x in SIDES:
        tg((0.52 * s, -1.4, 1.95), (0.12 * s, -0.75, -0.9), 1.1, 0.15, TOOTH, 'crown', bend=V((0.05 * s, 0.35, -1)), bendk=1.1, rings=8); tg((1.35 * s, -1.02, 1.7), (0.1 * s, -0.5, -1), 0.8, 0.11, TOOTH, 'crown', bend=V((0, 0.3, -1)), bendk=0.8); tg((2.95 * s, -0.95, 0.35), (0.5 * s, -0.9, 0.7), 1.25, 0.2, TOOTH, 'hips', bend=V((-1.2 * s, 0.1, 0.8)), bendk=1.7, rings=9); tg((2.75 * s, -1.0, 0.1), (0.1 * s, -1, 0.5), 0.8, 0.13, TOOTH, 'hips', bend=V((-1 * s, 0, 0.8)), bendk=1.5)
        # the maws on the brow: a dark pit in a thick lip, teeth from above and below
        for cx, cz, y, r in ((0.98, 2.12, -1.38, 0.27), (2.12, 1.84, -1.22, 0.25)):
            c = V((cx * s, y, cz)); o.ball(c, (r, 0.1, r * 0.78), MOUTH, 'crown'); n = 12; o.path([c + V((math.cos(TAU * k / n) * r * 1.12, -0.03, math.sin(TAU * k / n) * r * 0.9)) for k in range(n + 1)], [0.085] * (n + 1), SPIKE, 'crown', sides=6, n0=Y_)
            for k in range(-2, 3): [tg(c + V((k * r * 0.36, -0.1, j * r * 0.72)), (0, -0.25, -j), 0.21, 0.035, TOOTH, 'crown', sides=5, rings=4) for j in (1, -1)]
        for i, (px, py, pz, L) in enumerate(((0.35, -1.05, 2.3, 0.4), (0.75, -0.7, 2.45, 0.5), (1.3, -0.8, 2.4, 0.45), (1.75, -0.7, 2.1, 0.45), (2.45, -0.75, 1.95, 0.6), (2.6, -0.5, 1.5, 0.4), (0.6, 0.1, 2.5, 0.5), (1.4, 0.2, 2.25, 0.5), (0.2, -0.3, 2.45, 0.45))): tg((px * s, py, pz - 0.08), (0.45 * s, 0.3, 1), L, 0.15, HORN, 'crown', bend=V((0.4 * s, 0.8, 0)), bendk=0.6, sides=5, rings=5)
        for k in range(12):      # scales up the arms, points at the tips
            t = k / 11; p = curve([(q[0] * s, *q[1:]) for q in TN], 23)[min(22, int(t * 22))]; a = k * 2.4; d = V((math.cos(a), math.sin(a), 0.3)); tg(p + d * 0.1, d * 0.6 + V((0, 0, 0.8)), 0.5 - 0.15 * t, 0.15 - 0.05 * t, HORN, f'arm{min(3, int(t * 4))}.{x}', flat=0.4, sides=5, rings=5)
        tg((TN[4][0] * s, *TN[4][1:]), (-0.3 * s, -1, -0.4), 0.6, 0.12, HORN, f'arm3.{x}', bend=V((0, 0, -1)), bendk=0.9)
    for i in range(11):         # the teeth in the floor
        a = math.pi * (0.1 + 0.08 * i); p = V((-math.cos(a) * 2.35, -1.35 - 0.75 * math.sin(a), -0.05)); tg(p, (0.1 * p.x, -0.12, 1), 0.42 + 0.5 * rnd.random() + 0.2 * math.sin(a), 0.11, TOOTH, 'hips', bend=V((-p.x * 0.3, 0.6, 0.4)), bendk=0.5, sides=6, rings=6)
    C = dict(g=((14, 34, 30), (62, 104, 62), (142, 170, 96)), v=((22, 14, 50), (62, 48, 116), (118, 100, 168)))
    def paint(p):
        gr, vi = p.hide(*(rgb(*c) for c in C['g']), 2.0), p.hide(*(rgb(*c) for c in C['v']), 2.0); k = ss(0.4, 0.75, p.noise(1.6, 3, 5) + 0.3 * (p.y < -0.9) * ss(1.7, 1.3, p.z)); arms = (p.z > 2.7) | ((p.y > 0.9) & (p.ax > 2.3)); sk = mix(gr, vi, k * 0.75) * p.occ; sk = mix(sk, p.hide(rgb(14, 60, 66), rgb(48, 142, 138), rgb(142, 214, 192), 2.0) * p.occ, arms * 0.8)
        inside = ss(-0.62, -0.42, p.y) * ss(1.6, 1.5, p.z) * ss(2.0, 1.85, p.ax) * (p.y < 0.4); sk = mix(sk, rgb(26, 34, 96) * (0.5 + 0.5 * p.occ), inside); warts = ss(0.62, 0.7, p.noise(7.0, 2, 8)) * (1 - inside); sk = mix(sk, rgb(150, 178, 112), warts * 0.35)
        return p.layer(sk, ((TOOTH, p.horn(rgb(96, 92, 66), rgb(224, 214, 172), rgb(80, 72, 60))), (HORN, p.horn(rgb(20, 58, 66), rgb(104, 196, 190), rgb(24, 70, 84))), (SPIKE, mix(rgb(30, 40, 50), rgb(96, 128, 96), p.occ)), (MOUTH, rgb(14, 8, 26) * one(p)))) * 0.86
    o.paint(paint, glow=())
    ar = lambda a, t, lift=0.0: {f'arm{i}.{x}': ([rt(X_, a * S(t, 1, -0.12 * i + 0.3 * (s > 0)) + lift), rt(Y_, 0.7 * a * S(t, 1, -0.12 * i + 0.25))], None) for s, x in SIDES for i in range(4)}
    def bite(t): w, h = swing(t); return merge(ar(5, t, -10 * w + 22 * h), {'crown': ([rt(X_, -15 * w + 8 * h)], (0, 0.1 * w - 0.25 * h, 0)), 'hips': ([], (0, 0, 0.08 * w))})
    def death(t): k = sm(t / 0.8); return merge(ar(6 * (1 - k), t, 16 * k), {'crown': ([rt(X_, -12 * sm(t / 0.25) * (1 - k) + 13 * k)], (0, 0, -0.3 * k)), 'hips': ([], (0, 0.1 * k, -0.55 * k))})
    o.clips(lambda t: merge(ar(9, t), {'crown': ([rt(X_, -4 + 4 * S(t))], None), 'hips': ([], (0, 0, 0.03 * S(t)))}), lambda t: merge(ar(12, t), {'crown': ([rt(X_, -6 + 6 * S(t))], None)}), bite, lambda t: merge(ar(10 * hurt(t), t, -14 * hurt(t)), {'crown': ([rt(X_, -10 * hurt(t)), rt(Z_, 4 * hurt(t))], None)}), death)


@form
def crushtentacle():
    T = [(0, 0.3, 0.0), (0, 0.38, 0.95), (0, 0.36, 1.9), (0, -0.02, 2.62), (0, -0.7, 2.75), (0, -1.3, 2.35), (0, -1.65, 1.85)]; Rr = [0.62, 0.46, 0.42, 0.38, 0.32, 0.28, 0.4]
    B = [('hips', T[0], T[1], 'root')] + [(f't{i}', T[i], T[i + 1], f't{i - 1}' if i > 1 else 'hips') for i in range(1, 6)]
    def flesh(bl, tb):
        for i in range(6): tb(T[i], T[i + 1], Rr[i], Rr[i + 1], 7)
        bl((0, 0.3, 0.05), 0.72, 1.1, 1.1, 0.6)
    o = Own('crushtentacle', B, flesh, pos=0.2, voxel=0.03, ratio=0.14, ao=0.3); tg = o.tg; P = curve(T, 61); bone = lambda t: B[min(5, int(t * 6))][0]
    for j in range(15):      # scales in rows over its back, lapped towards the tip; the underside bare
        t = 0.1 + 0.056 * j; i = int(t * 60); p = P[i]; d = (P[min(60, i + 1)] - P[max(0, i - 1)]).normalized(); up = V((1, 0, 0)).cross(d).normalized(); up = up if up.y + up.z > 0 else -up; r = np.interp(t * 6, range(7), Rr)
        for k in range(-2, 3):
            a = (k + 0.5 * (j % 2)) * 0.62; n = up * math.cos(a) + V((1, 0, 0)) * math.sin(a); tg(p + n * r * 0.86, d + n * 0.3, 0.5, 0.2, HORN, bone(t), flat=0.35, sides=5, rings=5, bend=n, bendk=0.35)
    c = P[59]; ax = (P[60] - P[52]).normalized()
    for j, (z, n, L) in enumerate(((-0.35, 9, 0.5), (-0.1, 10, 0.62), (0.15, 9, 0.62), (0.36, 6, 0.55), (0.46, 1, 0.6))):
        u = V((1, 0, 0)); w = ax.cross(u).normalized()
        for k in range(n): a = TAU * (k + 0.5 * (j % 2)) / n; e = u * math.cos(a) + w * math.sin(a); s_ = max(0.0, 1 - abs(z) * 1.6); tg(c + ax * z * 0.8 + e * 0.3 * s_, e * (0.4 + s_) + ax * (0.7 + z), L, 0.19, HORN, 't5', flat=0.45, sides=5, rings=5)
    def paint(p):
        sk = p.hide(rgb(34, 60, 74), rgb(112, 158, 162), rgb(196, 214, 200), 3.0) * p.occ; sk = mix(sk, rgb(24, 30, 44), ss(0.35, 0.02, p.z) * 0.8); return p.layer(sk, ((HORN, p.horn(rgb(16, 84, 104), rgb(110, 214, 214), rgb(32, 112, 134))),)) * 0.86
    o.paint(paint, glow=())
    def bend(fn): return {n[0]: ([rt(X_, fn(i)[0]), rt(Y_, fn(i)[1])], None) for i, n in enumerate(B)}
    def bite(t): w, h = swing(t); return bend(lambda i: ((-9 * w + (15 if i > 0 else 8) * h) * (0.6 if i > 3 else 1), 0))
    o.clips(lambda t: bend(lambda i: (3 * S(t, 1, -0.1 * i), 4 * S(t, 1, -0.12 * i))), lambda t: bend(lambda i: (5 * S(t, 1, -0.1 * i), 7 * S(t, 1, -0.12 * i))), bite, lambda t: bend(lambda i: (-6 * hurt(t), 5 * hurt(t))), lambda t: merge(bend(lambda i: (15 * sm(t / 0.8) * (i > 0), 9 * sm(t / 0.8))), {'hips': ([rt(X_, 8 * sm(t / 0.8))], (0, 0, -1.0 * sm((t - 0.35) / 0.65)))}))


@form
def constellation():
    C = V((0, 0, 1.6)); nodes = [V((math.cos(a) * r, z * 0.5, math.sin(a) * r)) for a, r, z in ((TAU * k / 9 + 0.17, 1.16 + 0.12 * (k % 2), 0.55 * (-1) ** k) for k in range(9))] + [V((0.25, -1.1, 0.35)), V((-0.3, 1.1, -0.25))]
    o = Own('constellation', [('hips', (0, 0, 1.6), (0, -0.5, 1.6), 'root'), ('core', (0, 0, 1.6), (0, 0, 2.2), 'hips'), ('ring', (0, 0, 1.6), (0, -0.6, 1.6), 'hips')], lambda bl, tb: bl(tuple(C), 0.74), soft=['core'], voxel=0.03, ratio=0.3); rnd = random.Random(3)
    for i, n in enumerate(nodes):
        o.ball(C + n, 0.105, GLOW, 'ring', g=1, seg=10, rings=6)
        for m_ in ([nodes[(i + 1) % 9]] if i < 9 else nodes[(i - 9) * 4:9:3]): o.path([C + n, C + m_], [0.022, 0.022], EYE, 'ring', sides=4, n0=(0.3, 1, 0.2))
    for k in range(16):       # its rays
        z = 1 - 2 * (k + 0.5) / 16; a = 2.399963 * k; d = V((math.cos(a) * math.sqrt(1 - z * z), math.sin(a) * math.sqrt(1 - z * z), z)); o.tg(C + d * 0.6, d, 0.55 + 0.5 * rnd.random(), 0.035, HORN, 'core', sides=5, rings=4)
    for k in range(5): a = TAU * k / 5 + math.pi / 2; d = V((math.cos(a), -0.1, math.sin(a))); o.tg(C + V((0, -0.62, 0)), d, 0.5, 0.11, GLOW, 'core', sides=5, rings=5, flat=0.5, bend=V((0, 1, 0)), bendk=0.9)
    def paint(p): sw = p.noise(4.0, 3, 2); sk = mix(mix(rgb(40, 84, 160), rgb(120, 190, 244), ss(0.3, 0.7, sw)), rgb(210, 240, 255), ss(0.55, 0.05, np.hypot(p.x, p.z - 1.6)) * ss(0.0, -0.4, p.y)); return p.layer(sk, ((HORN, mix(rgb(170, 220, 255), rgb(40, 80, 170), p.g)), (GLOW, rgb(214, 240, 255) * one(p)), (EYE, rgb(120, 180, 240) * one(p))))
    o.paint(paint, glow=(GLOW, EYE, HORN), strength=0.7)
    spin = lambda t, k=1, tilt=8: {'ring': ([rt(Y_, 360 / 9 * 2 * t * k), rt(X_, tilt * S(t))], None), 'core': ([rt(Y_, -40 * S(t, 1)), rt(Z_, 10 * S(t))], None)}
    def bite(t): w, h = swing(t); return merge(spin(0), {'hips': ([rt(X_, -14 * w + 24 * h)], (0, 0.25 * w - 0.6 * h, 0.1 * w)), 'ring': ([rt(Y_, -40 * w + 80 * h)], None)})
    o.clips(lambda t: merge(spin(t), {'hips': ([], (0, 0, 0.07 * S(t)))}), lambda t: merge(spin(t, 2, 12), {'hips': ([rt(X_, 8)], (0, 0, 0.05 * S(t)))}), bite, lambda t: merge(spin(0), {'hips': ([rt(X_, -12 * hurt(t))], (0, 0.2 * hurt(t), 0)), 'core': ([rt(Z_, 40 * hurt(t))], None)}), lambda t: (lambda k: merge(spin(0), {'hips': ([rt(X_, 30 * k)], (0, 0, -1.0 * k)), 'ring': ([rt(Y_, 120 * k), rt(X_, 60 * k)], None)}))(sm(t / 0.8)))


@form
def leafent():
    os.makedirs(OUT, exist_ok=True); bpy.ops.wm.open_mainfile(filepath=SRC); rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); rig.data.pose_position = 'REST'; bpy.context.view_layer.update()
    body = [o for o in bpy.data.objects if o.type == 'MESH' and not o.hide_render and o.find_armature() == rig]; V_ = []
    for o in body:
        names = {g.index: g.name for g in o.vertex_groups}; V_ += [(o.matrix_world @ v.co, {names[g.group]: g.weight for g in v.groups}) for v in o.data.vertices]
    top = max(v.z for v, _ in V_); lead = lambda w: max(w, key=w.get) if w else ''; H = [q for q in V_ if q[0].z > top * 0.72]; tips = [max(H, key=lambda q: q[0].z)]
    while len(tips) < 15: tips.append(max(H, key=lambda q: min((q[0] - t[0]).length for t in tips) + 0.25 * q[0].z))
    for x in 'lr':
        A = [q for q in V_ if lead(q[1]).lower() in (f'lowerarm.{x}', f'wrist.{x}')]; w = [max(A, key=lambda q: q[0].z)] if A else []
        while A and len(w) < 3: w.append(max(A, key=lambda q: min((q[0] - t[0]).length for t in w)))
        tips += w
    rnd = random.Random(8); bm = bmesh.new(); own = []; k = top / 3
    for p, w in tips:
        for j in range(11):
            z = rnd.uniform(-0.35, 1); a = 2.4 * j + rnd.random(); d = V((math.cos(a) * math.sqrt(max(0.05, 1 - z * z)), math.sin(a) * math.sqrt(max(0.05, 1 - z * z)), z)).normalized(); sd = d.cross(V((rnd.random(), rnd.random(), 0.3))).normalized(); n = d.cross(sd); L = rnd.uniform(0.3, 0.46) * k; W = 0.12 * k; b0 = p + d * 0.02
            vs = [bm.verts.new(q) for q in (b0, b0 + d * L * 0.4 + sd * W, b0 + d * L * 0.4 - sd * W, b0 + d * L * 0.45 + n * W * 0.4, b0 + d * L - n * 0.07 * k, b0 + d * L * 0.4 - n * W * 0.2)]; own += [w] * 6; [bm.faces.new([vs[i] for i in f]) for f in ((0, 1, 3), (0, 3, 2), (1, 4, 3), (3, 4, 2), (0, 5, 1), (0, 2, 5), (1, 5, 4), (5, 2, 4))]
    me = bpy.data.meshes.new('leaves'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('leaves', me); bpy.context.scene.collection.objects.link(o)
    for n in {n for w in own for n in w}: g = o.vertex_groups.new(name=n); [g.add([i], w[n], 'REPLACE') for i, w in enumerate(own) if n in w]
    m = o.modifiers.new('Armature', 'ARMATURE'); m.object = rig; o.parent = rig; o.matrix_parent_inverse = rig.matrix_world.inverted()
    for i, c in enumerate(((0.80, 0.47, 0.05), (0.92, 0.66, 0.12))):
        mt = bpy.data.materials.new(f'leafent_leaf{i}'); mt.use_nodes = True; b = mt.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = 1; me.materials.append(mt)
    for f in me.polygons: f.material_index = (f.index // 8) % 2
    rig.data.pose_position = 'POSE'; bpy.ops.object.select_all(action='DESELECT')
    for q in body + [o, rig]: q.hide_set(False); q.select_set(True)
    bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/leafent.blend'); bpy.ops.export_scene.gltf(filepath=f'{OUT}/leafent.glb', export_format='GLB', use_selection=True, export_animations=True, export_animation_mode='ACTIONS', export_yup=True)


if __name__ == '__main__':      # (the clips are keyed before the export: finish() writes the file, so it waits for them)
    done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k)); FORMS[FORM](); [fin(*a, **k) for a, k in done]
