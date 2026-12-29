# Two of Northrend's small camps' creatures that had stood in another's body (2026-12-29), each on a rig of its own (`Own`, outfliers.py). What
# each must show is its row in scripts/wow-maps/looks.txt.
#
#   spore         Howling Fjord's Spore: a burr of long thorns adrift, yellow at the crown, orange, red and then green at its foot, gold motes round it
#   flamespitter  Borean Tundra's Scourged Flamespitter: a nerubian on the wing, a round orange head under a mane of red bristles, green eyes, two thick
#                 forelegs curled before it, and two wings hung like a torn tent on black-clawed fingers
#
#   python scripts/blender/campnorth.py <unused> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outfliers as F
from outfliers import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]


def spore():
    C = V((0, 0, 1.0)); r0 = 0.4
    B = [('hips', C, C + V((0, 0, 0.3)), 'root'), ('head', C + V((0, 0, 0.1)), C + V((0, -0.3, 0.1)), 'hips'), ('motes', C, C + V((0, 0.3, 0)), 'hips')]
    def flesh(bl, tb): bl(C, 0.44, 1, 1, 1.02)
    o = Own('spore', B, flesh, soft=['hips'], voxel=0.03, ratio=0.12)
    n = 48; dirs = []
    for i in range(n): z = 1 - 2 * (i + 0.5) / n; a = i * 2.39996; q = math.sqrt(1 - z * z); dirs.append(V((q * math.cos(a), q * math.sin(a), z)))
    dirs[0], dirs[-1] = V((0, 0, 1)), V((0, 0, -1))
    for i, d in enumerate(dirs):      # each thorn grows out of a broad root, so the ball itself is all their feet; the longest at crown, sides and foot
        pole = abs(d.z) > 0.98; side = R.random(); L = 0.72 if pole else 0.44 + 0.24 * side; w = 0.235 if not pole else 0.17
        o.tg(C + d * (r0 - 0.1), d + V((R.uniform(-0.1, 0.1), R.uniform(-0.1, 0.1), R.uniform(-0.06, 0.06))), L + 0.1, w, SPIKE, 'hips', sides=5, rings=6, profile=lambda t: (1 - t) ** 1.8 * 0.95 + 0.07 * (1 - t), bend=V((R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(-0.6, 0.6))), bendk=0.3, twist=0.5)
    for i in range(16): a = i * 2.4; z = R.uniform(-0.6, 0.75); q = R.uniform(0.85, 1.12); o.ball(C + V((q * math.cos(a), q * math.sin(a), z)), R.uniform(0.014, 0.024), GLOW, 'motes', seg=5, rings=4)
    def paint(p):
        h = np.clip((p.z - 0.12) / 1.78, 0, 1); n1 = p.noise(4.0); q = np.sqrt((p.x) ** 2 + (p.y) ** 2 + (p.z - 1.0) ** 2)
        c = mix(rgb(120, 22, 6), rgb(214, 58, 10), ss(0.12, 0.42, h + 0.12 * (n1 - 0.5))); c = mix(c, rgb(244, 118, 16), ss(0.42, 0.66, h)); c = mix(c, rgb(255, 206, 62), ss(0.7, 0.92, h))
        c = mix(c, c * 0.55, ss(0.5, 0.36, q)); tip = ss(0.62, 0.9, q); c = mix(c, mix(rgb(214, 120, 40), rgb(255, 214, 96), ss(0.2, 0.7, h)), tip * 0.7)      # dark in the hollows, pale at the points
        c = mix(c, rgb(96, 112, 44), ss(0.16, 0.02, h) * 0.85); vein = ss(0.55, 0.8, np.sin(np.arctan2(p.y, p.x) * 17 + p.z * 9 + 5 * n1)); c = mix(c, c * 1.35 + 0.04, vein * 0.35); c = mix(c, rgb(255, 170, 60), ss(0.35, 0.9, p.up) * 0.3)
        c = c * (0.55 + 0.45 * p.occ); return p.layer(c, ((GLOW, rgb(255, 214, 90) * one(p)),))
    o.paint(paint, glow=(GLOW, SPIKE), strength=0.16)
    turn = lambda t, a=1: {'motes': ([(Z_, TAU * t * a)], None)}
    idle = lambda t: merge({'hips': ([(Z_, rad(14 * S(t))), (X_, rad(5 * S(t, 1, 0.25)))], (0, 0, 0.07 * S(t)))}, turn(t))
    run = lambda t: merge({'hips': ([(X_, rad(14 + 6 * S(t))), (Y_, rad(9 * S(t, 1, 0.25)))], (0, 0, 0.06 * S(t, 2)))}, turn(t))
    def bite(t): w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge({'hips': ([(X_, rad(-30 * w + 70 * h))], (0, 0.24 * w - 0.6 * h, 0.12 * w - 0.12 * h))}, turn(t, 0))
    def hit(t): e = math.sin(math.pi * sm(t)); return {'hips': ([(X_, rad(-26 * e)), (Z_, rad(20 * e))], (0, 0.22 * e, 0.05 * e))}
    def death(t): k = sm(t / 0.6) ** 1.6; b = max(0, math.sin(math.pi * (t - 0.6) / 0.25)) if t < 0.85 else 0; return {'hips': ([(X_, rad(74 * sm(t / 0.9))), (Y_, rad(20 * k))], (0, -0.35 * sm(t), -0.52 * k + 0.1 * b)), 'motes': ([], None)}
    o.clips(idle, run, bite, hit, death, frames=(60, 24, 24, 12, 26))


def flamespitter():
    m = lambda s, q: V((q[0] * s, q[1], q[2]))
    SH, EL, PK, WR, T1 = (0.2, 0.1, 1.5), (0.78, 0.02, 2.02), (0.7, -0.1, 2.62), (1.5, -0.04, 1.62), (1.84, -0.2, 0.42)
    A2, M2, T2 = (1.12, 0.1, 1.62), (1.3, 0.04, 1.12), (1.27, -0.12, 0.42); A3, M3, T3 = (0.58, 0.16, 1.5), (0.74, 0.14, 1.04), (0.7, -0.06, 0.36)
    B = [('hips', (0, 0.12, 1.35), (0, -0.2, 1.4), 'root'), ('head', (0, -0.22, 1.4), (0, -0.6, 1.36), 'hips'), ('tail', (0, 0.2, 1.3), (0, 0.95, 1.0), 'hips'), ('arm.*', (0.2, -0.3, 1.32), (0.52, -0.52, 1.16), 'head'), ('arm2.*', (0.52, -0.52, 1.16), (0.36, -0.7, 0.72), 'arm.*'),
         ('wing1.*', SH, EL, 'hips'), ('wing2.*', EL, WR, 'wing1.*')]
    def flesh(bl, tb):
        bl((0, -0.02, 1.36), 0.27, 1.05, 1.0, 0.95); bl((0, -0.36, 1.4), 0.25, 1.0, 1.0, 1.0); bl((0, -0.5, 1.3), 0.17, 1.05, 0.8, 1.0); bl((0, 0.36, 1.24), 0.3, 1.05, 1.1, 0.95); bl((0, 0.66, 1.1), 0.22, 1, 1.2, 0.9); tb((0, 0.8, 1.05), (0, 1.02, 0.92), 0.13, 0.04)
        for s, _ in SIDES: bl((0.17 * s, -0.05, 1.46), 0.15)
    o = Own('flamespitter', B, flesh, soft=['hips', 'head', 'tail'], ratio=0.1); tg = o.tg
    for s, x in SIDES:
        w1, w2 = f'wing1.{x}', f'wing2.{x}'; P = lambda *q: [m(s, k) for k in q]
        # the wing's bones: a thick arm up to the peak, whose spike stands over all; three fingers hanging from it, each a black claw from its last joint
        arm = curve(P(SH, (0.48, 0.04, 1.84), EL), 6); o.path(arm, [0.085, 0.085, 0.08, 0.085, 0.095, 0.1], LEG, w1, sides=6); tg(m(s, EL) + V((-0.02 * s, 0, -0.06)), m(s, PK) - m(s, EL), 0.74, 0.115, LEG, w1, flat=0.7, bend=V((-0.35 * s, -0.3, 0.6)), bendk=0.5, sides=6, rings=7)
        o.path(curve(P(EL, (1.2, 0.0, 1.9), WR), 6), [0.095, 0.08, 0.072, 0.07, 0.075, 0.08], LEG, w2, sides=6); tg(m(s, WR) + V((0.0, 0, -0.04)), V((0.55 * s, -0.1, 0.55)), 0.3, 0.075, HORN, w2, bend=V((s, 0, -0.2)), bendk=0.4)
        o.path(curve(P(WR, (1.66, -0.06, 1.2), (1.74, -0.1, 0.92)), 5), [0.1, 0.13, 0.14, 0.13, 0.12], LEG, w2, sides=6, flat=0.5, n0=Y_); tg(m(s, (1.74, -0.1, 0.97)), V((0.3 * s, -0.12, -1)), 0.8, 0.135, HORN, w2, bend=V((-0.55 * s, -0.35, -0.5)), bendk=0.8, sides=6, rings=8, flat=0.75)
        o.path(curve(P(EL, (1.0, 0.08, 1.75), A2, (1.24, 0.08, 1.36), M2), 7), [0.05, 0.05, 0.055, 0.06, 0.055, 0.05, 0.054], LEG, w2, sides=6); tg(m(s, M2) + V((0, 0, 0.03)), V((0.1 * s, -0.1, -1)), 0.8, 0.1, HORN, w2, bend=V((-0.5 * s, -0.4, -0.5)), bendk=0.7, rings=8, flat=0.75)
        o.path(curve(P(SH, A3, (0.7, 0.16, 1.28), M3), 6), [0.06, 0.06, 0.058, 0.055, 0.05, 0.054], LEG, w1, sides=6); tg(m(s, M3) + V((0, 0, 0.03)), V((0.06 * s, -0.12, -1)), 0.78, 0.095, HORN, w1, bend=V((-0.45 * s, -0.4, -0.5)), bendk=0.7, rings=8, flat=0.75)
        for q, b in ((EL, w1), (WR, w2), (A2, w2), (M2, w2), (A3, w1), (M3, w1), ((1.74, -0.1, 0.93), w2)): o.ball(m(s, q), ((0.09, 0.09, 0.09) if q in (EL, WR) else (0.06, 0.06, 0.05)), WING2, b, seg=8, rings=6, g=0.9)      # the orange joints
        for q, d, b in (((0.42, 0.02, 1.82), (-0.3 * s, 0.2, 1), w1), ((1.15, -0.02, 1.96), (0.2 * s, 0.1, 1), w2), ((1.67, -0.06, 1.22), (s, 0, 0.2), w2)): tg(m(s, q), d, 0.2, 0.045, HORN, b, rings=4)      # thorns on their outer edge
        def skin(a, b, holes, bones, n=11, k=12, sag=0.05, notch=0.2, name='skin'):      # hide hung between two fingers, a ragged hem, holes eaten through it
            a, b = curve(P(*a), 33), curve(P(*b), 33); p = Part(name); vs, gs, gone = [], [], set(); rnd = random.Random(int(a[0].x * 100) + n)
            hem = [1 - (notch * math.sin(math.pi * i / n) ** 0.8 + rnd.uniform(0, 0.05) * (0 < i < n)) * (notch > 0) for i in range(n + 1)]
            for i in range(n + 1):
                for j in range(k + 1):
                    u, v = i / n, j / k
                    for hu, hv, ru, rv in holes:      # (a hole's rim is drawn round, the grid's corners pushed out to it)
                        z = math.hypot((u - hu) / ru, (v - hv) / rv)
                        if z < 1: gone.add(i * (k + 1) + j); z = max(z, 0.05); u, v = hu + (u - hu) / z, hv + (v - hv) / z
                    v *= hem[i]; q = 32 * v; e = min(31, int(q)); f = q - e; c = a[e].lerp(a[e + 1], f).lerp(b[e].lerp(b[e + 1], f), u); vs.append(c + V((0, sag * math.sin(math.pi * u) * math.sin(math.pi * min(1, v * 1.2)), 0))); gs.append(j / k)
            fs = []
            for i in range(n):
                for j in range(k):
                    q = i * (k + 1) + j; c = (q, q + k + 1, q + k + 2, q + 1)
                    if not all(e in gone for e in c): fs.append(c)
            used = sorted({q for f in fs for q in f}); at = {q: i for i, q in enumerate(used)}; vs, gs, fs = [vs[q] for q in used], [gs[q] for q in used], [tuple(at[q] for q in f) for f in fs]; N0 = len(vs)
            edges = {}
            for f in fs:
                for q in range(4): e = (f[q], f[(q + 1) % 4]); edges[tuple(sorted(e))] = None if tuple(sorted(e)) in edges else e
            back = [q + V((0, 0.016, 0)) for q in vs]; al = fs + [tuple(q + N0 for q in f[::-1]) for f in fs] + [(e[1], e[0], e[0] + N0, e[1] + N0) for e in edges.values() if e]
            p.add(vs + back, al, WING, gs + gs, None); q = p.build(); ga = q.vertex_groups.new(name=bones[0]); gb = q.vertex_groups.new(name=bones[1]) if len(bones) > 1 else None
            for i, u_ in enumerate(used + used):
                w = (u_ // (k + 1)) / n
                if gb is None: ga.add([i], 1, 'REPLACE')
                else: ga.add([i], max(0.001, 1 - w), 'REPLACE'); gb.add([i], max(0.001, w), 'REPLACE')
            o.extra.append(q)
        skin((SH, (0.48, 0.04, 1.84), EL), (SH, (0.38, 0.14, 1.52), A3), (), (w1,), 6, 6, 0.03, 0.0)
        skin((EL, (1.2, 0.0, 1.9), WR), (A3, (0.86, 0.14, 1.52), A2), (), (w2, w1), 6, 8, 0.04, 0.0, 'canopy')
        skin((WR, (1.66, -0.06, 1.2), (1.76, -0.1, 0.8)), (A2, (1.28, 0.06, 1.24), (1.3, 0.02, 0.8)), ((0.35, 0.72, 0.17, 0.13), (0.68, 0.55, 0.13, 0.09)), (w2,), notch=0.26)
        skin((A2, (1.28, 0.06, 1.24), (1.3, 0.02, 0.8)), (A3, (0.74, 0.14, 1.14), (0.74, 0.08, 0.76)), ((0.3, 0.62, 0.11, 0.12), (0.62, 0.7, 0.14, 0.11), (0.5, 0.42, 0.08, 0.07)), (w2, w1), notch=0.3)
        skin((A3, (0.74, 0.14, 1.14), (0.74, 0.08, 0.82)), (SH, (0.24, 0.22, 1.3), (0.24, 0.3, 1.16)), ((0.36, 0.66, 0.15, 0.12),), (w1, 'hips'), 8, 10, notch=0.24)
        # the forelegs: two thick orange limbs bowed out and curled in under the face, blunt at the end
        o.path(curve(P((0.15, -0.3, 1.38), (0.36, -0.42, 1.36), (0.53, -0.53, 1.16)), 6), [0.1, 0.125, 0.13, 0.115, 0.105, 0.115], SHELL, f'arm.{x}', sides=9, g1=0.5); o.path(curve(P((0.52, -0.52, 1.2), (0.56, -0.6, 0.98), (0.46, -0.68, 0.76), (0.32, -0.72, 0.66)), 7), [0.112, 0.115, 0.12, 0.12, 0.125, 0.13, 0.06], SHELL, f'arm2.{x}', sides=9, g0=0.5)
        for k in range(3): c = m(s, (0.3 + 0.1 * k, -0.4 - 0.05 * k, 1.47 - 0.06 * k)); tg(c, (0.3 * s, 0, 1), 0.13, 0.03, FUR, f'arm.{x}', rings=4)
        for k in range(2): tg((0.05 * s + 0.055 * s * k, -0.64 + 0.03 * k, 1.27), (0.12 * s, -0.25, -1), 0.24 - 0.04 * k, 0.036, TOOTH, 'head', bend=V((-0.2 * s, 0.4, -0.3)), bendk=0.6, rings=6)      # its feelers, hung under the mouth
    # the mane: bristles in rows from brow to nape, all laid back and out
    for i in range(120):
        a = R.uniform(-1.9, 1.9); b = R.uniform(0.15, 1.5); d = V((math.sin(a), 0.75 * (b - 0.62), math.cos(a) * 0.9 + 0.18)).normalized(); c = K.hit(o.bt, V((0, -0.32 + 0.12 * b, 1.4)) + d * 0.9, -d)[0]
        if c and not (abs(c.x) < 0.16 and c.y < -0.5): tg(c - d * 0.02, d + V((0, 0.35, 0.3)), R.uniform(0.17, 0.32), 0.03, FUR, 'head', sides=3, rings=4, bend=V((0, 1, 0.1)), bendk=0.5)
    for k in range(5): z = 1.52 - 0.09 * k; c = K.hit(o.bt, V((0, 0.12 + 0.2 * k, 3)), V((0, 0, -1)))[0]; c and o.ball(c + V((0, 0, -0.03)), (0.2 - 0.02 * k, 0.13, 0.055), LEG, 'hips' if k < 1 else 'tail', rot(X_, -0.25), g=0.5, seg=10, rings=6)      # plates down its back
    front = lambda x, z: K.hit(o.bt, V((x, -2, z)), V((0, 1, 0)))[0]
    for x, z, r in ((0, 1.53, 0.03), (0.09, 1.47, 0.028), (0.15, 1.39, 0.023), (0.05, 1.4, 0.019)):
        for s in ((1,) if x == 0 else (1, -1)): c = front(x * s, z); c and (o.ball(c + V((0, 0.012, 0)), (r * 1.45, 0.02, r * 1.45), HEAD, 'head', seg=9, rings=6, g=0.1), o.ball(c, (r, 0.022, r), EYE, 'head', seg=9, rings=6, g=1))
    def paint(p):
        n1, n2 = p.noise(4.0), p.noise(13.0, 2, 5); bd = p.hide(rgb(54, 12, 8), rgb(138, 40, 22), rgb(204, 96, 52), 9.0) * (0.6 + 0.4 * p.occ); back = ss(0.05, 0.4, p.y); bd = mix(bd, p.hide(rgb(40, 22, 14), rgb(104, 58, 34), rgb(150, 104, 60), 5.0), back * 0.8); bd = mix(bd, rgb(74, 92, 44), ss(0.1, 0.5, p.y) * ss(0.0, -0.6, p.up) * 0.7)
        face = ss(-0.5, -0.56, p.y) * ss(0.2, 0.12, p.ax); bd = mix(bd, rgb(246, 168, 110), face * ss(0.45, 0.6, np.sin(p.z * 52 + 9 * p.ax)) * 0.5); bd = mix(bd, rgb(96, 28, 16), np.exp(-(p.x / 0.012) ** 2) * face * 0.7)
        rib = np.sin(p.g * 23 + 9 * n1 + 5 * n2); leg = p.hide(rgb(22, 24, 14), rgb(70, 72, 40), rgb(136, 132, 82), 9.0); leg = mix(leg, rgb(28, 24, 18), ss(0.3, 0.95, rib) * 0.4 + ss(0.6, 0.7, n2) * 0.35); leg = mix(leg, mix(rgb(128, 40, 14), rgb(214, 100, 38), n1), ss(0.05, 0.03, np.abs(p.g - 0.62))); leg = mix(leg, rgb(190, 186, 128), ss(0.4, 0.9, p.up) * 0.35)
        w = mix(rgb(52, 58, 40), rgb(104, 110, 78), ss(0.25, 0.8, n1)); w = mix(w, rgb(154, 160, 118), ss(0.5, 0.95, np.sin(p.x * 30 + 6 * n1 + p.z * 5)) * 0.4); w = mix(w, rgb(30, 28, 24), ss(0.72, 1.0, p.g) * 0.75); w = mix(w, rgb(40, 38, 28), ss(0.62, 0.74, n2) * 0.45); w = w * (0.6 + 0.4 * p.occ)
        arm = p.hide(rgb(66, 18, 10), rgb(148, 58, 28), rgb(216, 122, 68), 9.0); arm = mix(arm, rgb(98, 30, 14), ss(0.8, 0.98, np.sin(p.g * 26)) * 0.65); arm = arm * (0.65 + 0.35 * p.occ); arm = mix(arm, rgb(64, 20, 16), ss(0.8, 0.98, p.g) * 0.85)
        return p.layer(bd, ((LEG, leg), (WING, w), (WING2, mix(rgb(120, 44, 14), rgb(232, 116, 40), ss(-0.5, 0.6, p.up))), (HORN, p.horn(rgb(74, 66, 48), rgb(44, 38, 34), rgb(14, 12, 14))), (SHELL, arm), (FUR, p.horn(rgb(84, 14, 10), rgb(176, 36, 18), rgb(226, 78, 34))), (TOOTH, p.horn(rgb(196, 96, 50), rgb(150, 58, 30), rgb(90, 30, 18))), (HEAD, rgb(70, 18, 12) * one(p)), (EYE, mix(rgb(20, 92, 54), rgb(104, 216, 120), ss(0.0, 0.8, p.up + 0.3)))))
    o.paint(paint, strength=0.55)
    W = lambda a, t, k, off=0.0: {f'{b}.{x}': ([(Y_, rad(-s * (a * sh * S(t, k, -lag) + off * sh)))], None) for b, sh, lag in (('wing1', 1, 0), ('wing2', 0.7, 0.13)) for s, x in SIDES}
    A = lambda a, b=0.0: {f'arm.{x}': ([(X_, rad(a)), (Z_, rad(s * b))], None) for s, x in SIDES}
    idle = lambda t: merge(W(13, t, 2), A(6 * S(t), 4 * S(t, 1, 0.3)), {'hips': ([(X_, rad(3 * S(t)))], (0, 0, 0.07 * S(t, 2, 0.25))), 'head': ([(Z_, rad(8 * S(t))), (X_, rad(4 * S(t, 2, 0.1)))], None), 'tail': ([(X_, rad(6 * S(t, 1, 0.2)))], None)})
    run = lambda t: merge(W(24, t, 1), A(-10), {'hips': ([(X_, rad(12))], (0, 0, 0.09 * S(t, 1, 0.25))), 'head': ([(X_, rad(-9))], None), 'tail': ([(X_, rad(-8 + 5 * S(t)))], None)})
    def bite(t): w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge(W(0, t, 1, 26 * w - 20 * h), A(-34 * w + 20 * h, 24 * h), {'hips': ([(X_, rad(-22 * w + 20 * h))], (0, 0.2 * w - 0.3 * h, 0.16 * w - 0.08 * h)), 'head': ([(X_, rad(-20 * w + 22 * h))], None), 'tail': ([(X_, rad(18 * w - 14 * h))], None)})
    def hit(t): e = math.sin(math.pi * sm(t)); return merge(W(0, t, 1, 22 * e), A(-20 * e), {'hips': ([(X_, rad(-16 * e)), (Z_, rad(12 * e))], (0, 0.18 * e, 0)), 'head': ([(Z_, rad(16 * e))], None)})
    def death(t): k = sm(t / 0.7) ** 1.4; u = sm(t / 0.2) * (1 - sm((t - 0.2) / 0.3)); return merge(W(14 * (1 - k), t, 3, 24 * u + 34 * k), A(-30 * k), {'hips': ([(X_, rad(-12 * u + 4 * k)), (Y_, rad(10 * k))], (0, 0, 0.1 * u - 0.98 * k)), 'head': ([(X_, rad(14 * k)), (Z_, rad(18 * k))], None), 'tail': ([(X_, rad(12 * k))], None)})
    o.clips(idle, run, bite, hit, death)


if __name__ == '__main__':
    F.OUT = os.path.abspath(args[1]); done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k))      # (the clips are keyed before the export)
    {'spore': spore, 'flamespitter': flamespitter}[args[2]](); [fin(*a, **k) for a, k in done]
