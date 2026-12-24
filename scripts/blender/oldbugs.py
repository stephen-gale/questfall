# Silithus's two great insects made again beside large pictures of WoW's own (2026-12-24), on rigs of their own (qirajihive.py's kit):
#
#   silithidreaver     the hives' reaver: a mantis with a broad shield of a head run out to a beak, two wing cases thrown up behind, a skirt
#                      of brown fibre underneath, forearms broad and saw-edged on long black scythes. Yellow and black (Hive'Zora).
#   silithidcolossus   the hives' colossus: a dome of a belly reared up behind, the breast and head hung in front of it, two hooked arms
#                      raised at the sides, four red scythes. Violet barred with red (Ashi).
#
#   python scripts/blender/oldbugs.py x <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qirajihive import *
from qirajihive import FORMS as _Q, form, scythe, legs, legbones, crawler, curve, Own, S, TAU, SIDES, X_, Y_, Z_, rad, rot, one
import qirajihive as Q
globals().update({k: v for k, v in vars(Q).items() if not k.startswith('__')})
_Q.clear()


def dome(o, C, r, tilt, pid, bone, n=20, m=10, ribs=0, cut=0.97):       # an egg of shell, thick and closed below
    vs, gs, fs = [], [], []; q_ = rot(X_, tilt)
    for q in (1.0, 0.93):
        for i in range(m):
            e = math.pi * (i / (m - 1)) * cut; w = math.sin(e) ** 0.85
            for k in range(n): a = TAU * k / n; rb = 1 + 0.03 * math.sin(e * ribs) if ribs else 1; vs.append(V(C) + q_ @ (V((math.sin(a) * w * r[0] * rb, -math.cos(a) * w * r[1] * rb, math.cos(e) * r[2])) * q)); gs.append(i / (m - 1))
    id_ = lambda i, k, l: l * n * m + i * n + k % n
    for i in range(m - 1):
        for k in range(n): fs += [(id_(i, k, 0), id_(i + 1, k, 0), id_(i + 1, k + 1, 0), id_(i, k + 1, 0)), (id_(i, k, 1), id_(i, k + 1, 1), id_(i + 1, k + 1, 1), id_(i + 1, k, 1))]
    for k in range(n): fs.append((id_(m - 1, k, 0), id_(m - 1, k, 1), id_(m - 1, k + 1, 1), id_(m - 1, k + 1, 0)))
    o.bits.add(vs, fs, pid, gs, bone)


@form
def silithidreaver():
    L = {'a': ((0.3, -0.35, 1.3), (0.95, -0.85, 1.28), (1.1, -1.55, 0.0)), 'b': ((0.34, 0.05, 1.2), (1.08, 0.15, 1.3), (1.65, -0.1, 0.0)), 'c': ((0.28, 0.4, 1.15), (0.85, 0.95, 1.25), (1.2, 1.5, 0.0))}
    B = [('hips', (0, 0.35, 1.25), (0, -0.35, 1.35), 'root'), ('head', (0, -0.55, 1.55), (0, -1.35, 1.25), 'hips'), ('jaw', (0, -0.7, 1.3), (0, -1.15, 1.05), 'head'), ('wing.*', (0.16, 0.1, 1.6), (0.42, 1.2, 2.2), 'hips'), ('skirt', (0, 0.15, 1.1), (0, 0.45, 0.45), 'hips')] + legbones(L)
    def flesh(bl, tb): bl((0, -0.3, 1.42), 0.36, 1.1, 1.1, 0.95); bl((0, 0.1, 1.32), 0.37, 1.05, 1.1, 0.95); bl((0, 0.42, 1.2), 0.3, 1.0, 1.0, 1.0); tb((0, 0.3, 1.1), (0, 0.55, 0.45), 0.3, 0.13, 7); bl((0, -0.62, 1.55), 0.22, 1.1, 1.1, 0.9)
    o = Own('silithidreaver', B, flesh, soft=['hips', 'head', 'skirt'], voxel=0.022, ratio=0.12, ao=0.3); tg = o.tg; legs(o, L, 0.19, frill=4, bow=0.14)
    for s, x in SIDES:
        for k in range(5): p = V((0.3 * s, -0.35, 1.3)).lerp(V((0.95 * s, -0.85, 1.28)), 0.25 + 0.17 * k); tg(p - V((0, 0, 0.08)), (0.1 * s, -0.25, -1), 0.42 + 0.06 * math.sin(k), 0.12, LEG, f'lega.{x}', rings=5, flat=0.35)        # the broad saw of the forearm
        # a wing case: a long shield, thrown up and back
        o.path(curve([(0.13 * s, -0.12, 1.66), (0.24 * s, 0.35, 1.95), (0.36 * s, 0.85, 2.22), (0.5 * s, 1.4, 2.42)], 11), [r * 1.0 for r in (0.14, 0.24, 0.31, 0.35, 0.365, 0.36, 0.335, 0.29, 0.22, 0.13, 0.01)], WING, f'wing.{x}', sides=10, flat=0.3, n0=Y_)
        o.path(curve([(0.1 * s, 0.05, 1.5), (0.24 * s, 0.55, 1.62), (0.34 * s, 1.15, 1.72)], 8), [0.1, 0.19, 0.24, 0.25, 0.23, 0.18, 0.1, 0.005], WING2, f'wing.{x}', sides=8, flat=0.12, n0=Y_)       # the thin wing under it
        for k in range(4): tg((0.13 * s, -0.75 - 0.1 * k, 1.36 - 0.05 * k), (0.25 * s, -0.45, -1), 0.3 - 0.03 * k, 0.05, SHELL, 'jaw', rings=5)
        for k in range(4): a = 0.5 + 0.7 * k; tg((0.16 * math.sin(a) * s, 0.25 + 0.05 * k, 1.05), (0.25 * s * math.sin(a), 0.35, -1), 0.85, 0.12, HORN, 'skirt', rings=6, flat=0.5)
        o.ball((0.24 * s, -0.84, 1.52), (0.055, 0.075, 0.05), EYE, 'head', g=1)
    # the head's shield: flat, wide over the eyes, drawn out into a beak
    o.path(curve([(0, -0.38, 1.82), (0, -0.68, 1.76), (0, -1.0, 1.56), (0, -1.3, 1.32), (0, -1.56, 1.02)], 12), [0.16, 0.27, 0.335, 0.35, 0.33, 0.285, 0.235, 0.19, 0.15, 0.11, 0.065, 0.004], HEAD, 'head', sides=12, flat=0.42)
    for s, x in SIDES: tg((0.27 * s, -0.72, 1.72), (0.8 * s, 0.4, 0.3), 0.34, 0.1, HEAD, 'head', flat=0.4)
    COATS['silithidreaver'] = {}
    base = coat(shell=((120, 84, 6), (214, 168, 20), (252, 226, 78)), mark=(22, 18, 14), body=((96, 62, 10), (190, 140, 22), (240, 202, 66)), blade=((22, 12, 14), (72, 34, 30), (140, 84, 66)), fibre=((46, 16, 14), (112, 48, 34), (166, 92, 62)), eye=(255, 110, 40))
    def paint(p, C):
        q = p.noise(3.2, 2, 4); mk = ss(0.53, 0.58, 0.5 + 0.5 * np.sin(p.g * 26 + (q - 0.5) * 16 + p.ax * 9) * (0.35 + 0.75 * ss(0.3, 1.0, p.g))); edge = ss(0.72, 0.95, p.g)
        shl = mix(mix(C['shell'][0], C['shell'][1], ss(0.0, 0.4, p.g)), C['shell'][2], ss(0.35, 0.7, p.g) * 0.5) * (0.8 + 0.3 * q) * (0.45 + 0.55 * p.occ); shl = mix(shl, C['mark'], np.clip(mk * 0.95 + edge * 0.8, 0, 1))
        bd = p.hide(*C['body'], 4.0) * p.occ; sp = ss(0.6, 0.65, p.noise(7.0, 2, 8)); hd = mix(p.hide(*C['body'], 3.0) * p.occ, C['mark'], np.clip(sp * 0.8 + ss(0.8, 1.0, p.g) * 0.8, 0, 1)); fb = p.strands(9.0, 6, (1, 1, 0.12), 22); fi = mix(mix(C['fibre'][0], C['fibre'][1], fb), C['fibre'][2], ss(0.6, 1.0, fb) * 0.6) * p.occ
        return p.layer(mix(bd, fi, ss(1.5, 1.2, p.z)), ((WING, shl), (WING2, mix(C['shell'][0], C['fibre'][2], 0.5) * (0.7 + 0.4 * np.sin(p.y * 40) ** 2)), (LEG, mix(bd, C['mark'], sp * 0.75)), (HEAD, hd), (HORN, fi), (SHELL, p.horn(*C['blade'])), (EYE, C['eye'] * one(p))))
    save_coats(o, 'silithidreaver', base, paint, strength=0.35); crawler(o, [('lega', 1, 0), ('legb', 0.9, 0.35), ('legc', 0.9, 0.7), ('wing', 0.12, 0.2)], ['skirt'], jaw='jaw', idle=3, swing=17, bob=0.05, fall=0.75, lie=0, roll=10, spread=28, rear=14, lunge=0.5)


@form
def silithidcolossus():
    L = {'a': ((0.42, -0.55, 1.35), (1.05, -1.0, 1.5), (0.95, -1.75, 0.0)), 'b': ((0.6, 0.35, 1.45), (1.6, 0.3, 1.75), (1.95, 0.05, 0.0)), 'c': ((0.5, 0.85, 1.4), (1.25, 1.4, 1.6), (1.6, 1.95, 0.0))}
    B = [('hips', (0, 0.5, 1.5), (0, -0.3, 1.5), 'root'), ('head', (0, -0.7, 1.95), (0, -1.35, 1.4), 'hips'), ('jaw', (0, -0.95, 1.5), (0, -1.25, 1.05), 'head'), ('arm.*', (0.5, -0.45, 1.85), (1.3, -0.8, 1.75), 'hips'), ('hook.*', (1.3, -0.8, 1.75), (1.45, -1.3, 2.5), 'arm.*')] + legbones(L)
    def flesh(bl, tb):
        bl((0, 0.35, 1.5), 0.66, 1.1, 1.15, 0.8); bl((0, 0.95, 1.55), 0.55, 1.05, 1.0, 0.85); bl((0, -0.4, 1.55), 0.5, 1.15, 0.95, 1.05); bl((0, -0.62, 1.05), 0.4, 1.05, 0.95, 1.0); bl((0, -0.62, 0.72), 0.26, 1.0, 1.0, 1.0); bl((0, -0.72, 1.92), 0.34, 1.1, 1.0, 1.0)
        for s in (1, -1): tb((0.42 * s, -0.42, 1.88), (1.3 * s, -0.8, 1.75), 0.2, 0.25, 6)
    o = Own('silithidcolossus', B, flesh, soft=['hips', 'head', 'arm.L', 'arm.R'], voxel=0.034, ratio=0.12, ao=0.45); tg = o.tg; legs(o, L, 0.29, frill=2, bow=0.2)
    dome(o, (0, 0.62, 2.35), (1.08, 0.98, 1.16), -0.42, WING, 'hips', ribs=14)
    for s, x in SIDES:
        o.path(curve([(1.24 * s, -0.72, 1.72), (1.62 * s, -0.95, 1.86), (1.72 * s, -1.2, 2.2), (1.5 * s, -1.42, 2.75)], 11), [r * 0.3 for r in (0.85, 0.95, 0.95, 0.9, 0.82, 0.73, 0.62, 0.49, 0.35, 0.18, 0.01)], SHELL, f'hook.{x}', sides=8, flat=0.62)
        o.ball((1.28 * s, -0.8, 1.76), 0.3, LEG, f'arm.{x}')
        o.path(curve([(0.17 * s, -1.2, 1.62), (0.25 * s, -1.48, 1.35), (0.13 * s, -1.6, 0.95)], 8), [0.13, 0.14, 0.13, 0.115, 0.095, 0.07, 0.04, 0.004], SHELL, 'head', sides=7, flat=0.7)       # two fangs down from the brow
        for k in range(4): tg((0.12 * s, -0.95 - 0.02 * k, 1.42 - 0.14 * k), (0.4 * s, -0.6, -0.8), 0.32, 0.055, SHELL, 'jaw', rings=5)
        o.ball((0.26 * s, -1.06, 1.88), (0.07, 0.09, 0.06), EYE, 'head', g=1)
        for k in range(3): tg((0.3 * s, -0.86 + 0.05 * k, 1.35 - 0.3 * k), (0.8 * s, -0.5, -0.4), 0.42, 0.16, LEG, 'hips', rings=5, flat=0.5)      # plates down the breast
    o.path(curve([(0, -0.45, 2.3), (0, -0.88, 2.24), (0, -1.2, 1.95), (0, -1.42, 1.55)], 10), [0.24, 0.37, 0.42, 0.42, 0.39, 0.34, 0.28, 0.21, 0.13, 0.01], HEAD, 'head', sides=12, flat=0.5)
    COATS['silithidcolossus'] = {}
    base = coat(shell=((20, 14, 42), (50, 40, 96), (92, 80, 146)), mark=(186, 34, 28), body=((18, 13, 40), (46, 36, 88), (86, 72, 138)), blade=((110, 18, 16), (206, 50, 34), (250, 130, 90)), eye=(255, 190, 60))
    def paint(p, C):
        q = p.noise(1.7, 2, 4); bar = ss(0.42, 0.52, 0.5 + 0.5 * np.sin(p.g * 30 + (q - 0.5) * 9)); mk = bar * ss(0.62, 0.42, p.ax + (q - 0.5) * 0.6) * ss(0.92, 0.75, p.g)
        shl = mix(mix(C['shell'][1], C['shell'][2], ss(0.1, 0.9, p.up) * 0.7), C['shell'][0], ss(0.5, 0.95, p.g) * 0.7) * (0.8 + 0.3 * p.noise(4.0)) * (0.45 + 0.55 * p.occ) * (0.88 + 0.12 * np.sin(p.g * math.pi * 14)); shl = mix(shl, C['mark'] * (0.7 + 0.4 * q), mk * 0.92)
        bd = p.hide(*C['body'], 3.0) * p.occ; hd = mix(bd, C['mark'] * p.occ, ss(0.16, 0.06, p.ax) * 0.85 + 0)
        return p.layer(bd, ((WING, shl), (LEG, bd), (HEAD, hd), (SHELL, p.horn(*C['blade'])), (EYE, C['eye'] * one(p))))
    save_coats(o, 'silithidcolossus', base, paint, strength=0.35); crawler(o, [('lega', 1, 0), ('legb', 0.9, 0.35), ('legc', 0.9, 0.7), ('arm', 0.35, 0.1), ('hook', 0.3, 0.2)], jaw='jaw', idle=3, swing=13, bob=0.05, fall=0.7, lie=0, roll=8, spread=24, rear=12, lunge=0.5)


@form
def crab():        # the shore's crab (Sand and Shore Crawlers): a wide flat shell drawn out to a point at each side, long legs jointed high, one great square pincer
    L = {'a': ((0.42, -0.2, 0.62), (1.0, -0.42, 1.02), (1.42, -0.62, 0.0)), 'b': ((0.46, 0.05, 0.62), (1.12, 0.08, 1.1), (1.62, 0.06, 0.0)), 'c': ((0.4, 0.28, 0.6), (0.98, 0.55, 1.05), (1.38, 0.8, 0.0))}
    B = [('hips', (0, 0.35, 0.65), (0, -0.4, 0.65), 'root')] + legbones(L) + [('arm.*', (0.36, -0.42, 0.52), (0.72, -0.82, 0.62), 'hips'), ('claw.*', (0.72, -0.82, 0.62), (0.42, -1.35, 0.42), 'arm.*'), ('nip.*', (0.62, -0.98, 0.5), (0.3, -1.3, 0.3), 'claw.*'), ('eye.*', (0.12, -0.42, 0.82), (0.24, -0.5, 1.18), 'hips')]
    def flesh(bl, tb): bl((0, 0.05, 0.56), 0.46, 1.15, 1.0, 0.62); bl((0, -0.32, 0.56), 0.27, 1.25, 0.7, 0.95)
    o = Own('crab', B, flesh, soft=['hips'], voxel=0.022, ratio=0.12, ao=0.3); tg = o.tg
    # the shell: a wide lozenge, a point at each side, low in front over the face
    vs, gs, fs = [], [], []; n, m = 24, 6
    def rim(a): x, y = math.sin(a), -math.cos(a); k = abs(x) ** 5; return V((x * (0.62 + 0.36 * k), 0.02 + y * (0.46 if y < 0 else 0.5) * (1 - 0.25 * k) - 0.06 * k, 0.72 + 0.1 * k + (0.05 if y < 0 else -0.08) * abs(y)))
    for q in (1.0, 0.9):
        for i in range(m):
            t = i / (m - 1)
            for j in range(n): e = rim(TAU * j / n); r = math.sin(t * math.pi / 2); vs.append(V((e.x * r, 0.02 + (e.y - 0.02) * r, 0.96 + (e.z - 0.96) * (1 - math.cos(t * math.pi / 2)) - (0.05 if q < 1 else 0)))); gs.append(t)
    ix = lambda i, j, l: l * n * m + i * n + j % n
    for i in range(m - 1):
        for j in range(n): fs += [(ix(i, j, 0), ix(i + 1, j, 0), ix(i + 1, j + 1, 0), ix(i, j + 1, 0)), (ix(i, j, 1), ix(i, j + 1, 1), ix(i + 1, j + 1, 1), ix(i + 1, j, 1))]
    for j in range(n): fs.append((ix(m - 1, j, 0), ix(m - 1, j, 1), ix(m - 1, j + 1, 1), ix(m - 1, j + 1, 0)))
    o.bits.add(vs, fs, WING, gs, 'hips')
    for s, x in SIDES:
        for k, (h, kn, f) in L.items():      # a leg: a broad flat thigh up to the knee, a shorter shin, a pointed foot
            h, kn, f = (V((q[0] * s, q[1], q[2])) for q in (h, kn, f)); sh_ = kn.lerp(f, 0.5) + V((0.16 * s, 0, 0.12)); b1, b2 = f'leg{k}.{x}', f'toe{k}.{x}'
            o.path([h, h.lerp(kn, 0.3), h.lerp(kn, 0.7), kn], [0.07, 0.11, 0.14, 0.1], LEG, b1, sides=6, flat=0.6); o.path([kn + V((-0.03 * s, 0, 0.04)), kn.lerp(sh_, 0.35), kn.lerp(sh_, 0.8), sh_], [0.09, 0.115, 0.1, 0.06], LEG, b2, sides=6, flat=0.6); o.path([sh_ + V((0, 0, 0.03)), sh_.lerp(f, 0.3), sh_.lerp(f, 0.65), f], [0.055, 0.085, 0.06, 0.005], LEG, b2, sides=6, flat=0.6)
        big = s < 0; q = 1.0 if big else 0.62; el, wr, tp = V((0.72 * s, -0.82, 0.62)), V((0.7 * s, -1.0, 0.56)), V((0.34 * s, -1.42, 0.3))
        o.path([(0.34 * s, -0.4, 0.52), (0.52 * s, -0.6, 0.6), (0.68 * s, -0.78, 0.64), el], [0.09, 0.12, 0.13, 0.09], LEG, f'arm.{x}', sides=6, flat=0.8)
        d = (tp - wr); up = V((0.1 * s, 0.25, 1)).normalized(); P = [wr - d * 0.12, wr + d * 0.12 + up * 0.03, wr + d * 0.42 + up * 0.07 * q, wr + d * 0.72 + up * 0.06 * q, tp + up * 0.02]
        o.path(P, [r * (1.3 if big else 0.75) for r in (0.1, 0.19, 0.22, 0.15, 0.02)], SHELL, f'claw.{x}', sides=4 if big else 6, flat=0.85); lo = [p_ - up * 0.2 * q - V((0, 0, 0.02)) for p_ in P[1:]]; o.path([P[1] - up * 0.05, lo[1], lo[2] + up * 0.02, lo[3] + up * 0.06], [r * (1.3 if big else 0.75) for r in (0.13, 0.15, 0.1, 0.012)], SHELL, f'nip.{x}', sides=4 if big else 6, flat=0.8)
        o.path([(0.12 * s, -0.4, 0.8), (0.17 * s, -0.46, 0.94), (0.22 * s, -0.5, 1.08)], [0.035, 0.03, 0.035], HORN, f'eye.{x}', sides=6); o.ball((0.235 * s, -0.515, 1.13), (0.05, 0.05, 0.075), EYE, f'eye.{x}', g=1)
    for k in range(5): tg((0.055 * (k - 2), -0.535, 0.68 - 0.01 * abs(k - 2)), (0.02 * (k - 2), -0.25, -1), 0.2 - 0.02 * abs(k - 2), 0.032, MOUTH, 'hips', rings=5)
    COATS['crab'] = {}
    base = coat(top=((92, 56, 18), (170, 118, 50), (222, 178, 96)), edge=(16, 128, 128), limb=((70, 74, 40), (168, 170, 150), (236, 238, 232)), claw=((96, 70, 22), (186, 150, 76), (236, 226, 178)), body=((110, 92, 108), (196, 180, 194), (240, 230, 236)), face=((96, 52, 84), (182, 134, 170), (226, 196, 218)), eye=(16, 12, 20))
    def paint(p, C):
        q = p.noise(5.0, 2, 4); tp = mix(mix(C['top'][2], C['top'][1], ss(0.1, 0.6, p.g)), C['top'][0], ss(0.6, 0.45, q) * 0.4) * (0.5 + 0.5 * p.occ); tp = mix(tp, C['top'][0], ss(0.02, 0.008, p.ax) * 0.7); tp = mix(tp, C['edge'], np.clip(ss(0.45, 0.8, p.ax) + ss(0.85, 1.0, p.g) * 0.5, 0, 1) * 0.9)
        lb = mix(mix(C['limb'][1], C['limb'][2], ss(0.3, 0.9, p.g)), C['limb'][0], ss(0.55, 0.75, q) * 0.5) * (0.5 + 0.5 * p.occ); lb = mix(lb, C['edge'], ss(0.2, 0.75, p.up) * 0.85); lb = mix(lb, C['limb'][2], ss(-0.2, -0.7, p.up) * 0.4)
        cl = mix(mix(C['claw'][1], C['claw'][2], ss(0.1, 0.8, p.up)), C['claw'][0], ss(0.0, -0.7, p.up) * 0.6) * (0.55 + 0.45 * p.occ); cl = mix(cl, C['edge'], ss(0.45, 0.85, p.g) * 0.9)
        bd = p.hide(*C['body'], 4.0) * p.occ; return p.layer(bd, ((WING, tp), (LEG, lb), (SHELL, cl), (MOUTH, mix(C['face'][1], C['face'][2], ss(0, 1, p.g)) * (0.5 + 0.5 * p.occ)), (HORN, mix(C['top'][0], C['top'][1], p.g)), (EYE, C['eye'] * one(p))))
    save_coats(o, 'crab', base, paint, glow=[], strength=0.35); crawler(o, [('lega', 1, 0), ('legb', 0.9, 0.35), ('legc', 0.9, 0.7), ('arm', 0.5, 0.1), ('nip', 0.6, 0.2)], idle=4, swing=17, bob=0.03, fall=0.3, lie=0, roll=8, spread=24, rear=12, lunge=0.4)


if __name__ == '__main__':
    done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k)); FORMS[sys.argv[-1]](); N.finish = fin       # (the clips are keyed before the export, so finish() waits for them)
    for (name, parts, painter, *r), k in done:
        def every(brush, painter=painter):
            for c, pal in COATS.get(name, {}).items(): K.save_tex(painter(brush, pal), f'{OUT}/{name}-{c}_texture.png')
            return painter(brush)
        fin(name, parts, every, *r, **k)
