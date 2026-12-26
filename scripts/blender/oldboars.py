# The boars made again beside large pictures of WoW's own (2026-12-24), on outbeasts.py's `Beast` over the bull rig:
#
#   boar      long and low, tawny over white, a barrel falling to small hams, a great wedge of a head on a straight snout, two pairs of
#             tusks, a slate crest from the brow to the tail and a slate beard. Coat: boar-plagued (grey-green, sores, an ivory snout).
#   warboar   the same beast armoured for war (its armour made again 2026-12-26 from large pictures of Scruff, Hogzilla and Finn's
#             Gambit): a riveted mask with holes for the eyes, strapped over the snout; laps of plate hung down each side of the
#             spine; a six-sided shield with a rune at each shoulder and ham; a jagged black mane as tall as its chest is deep.
#
#   python scripts/blender/oldboars.py <dir with the .gltf rigs> <out dir> <form>
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import outbeasts as OB, elemkit as K
from outbeasts import Beast, curve, furs, locks, horns, hides, local, socket, one, V, X, rgb, mix, ss, R, FUR, HORN, PLATE, EYE, NAIL, NOSE, HEAD, SKIN, TOOTH, SPIKE, MOUTH
from oldhounds import coats
FORMS = {}


def swine(name, war=False):
    b = Beast('Bull', name, [(0, -1.5, 2.0), (0, -1.95, 1.95), (0, -2.35, 1.86), (0, -2.7, 1.76)], (0, -0.995, -0.1), [(-1.35, 1.9, 0.98, 0.95, 1.05, 1.1), (-0.9, 2.15, 0.82, 0.92, 1.2, 0.95), (-0.1, 1.86, 0.86, 0.92, 1.25, 0.95), (0.8, 1.8, 0.72, 0.92, 1.15, 0.95), (1.4, 1.78, 0.64, 0.92, 0.95, 1.0), (-0.4, 1.45, 0.72, 0.85, 1.6, 0.75)],
              (0.52, (0.36, 0.25, 0.17), (0.42, 0.24, 0.16)), (0, 1.75, 1.95), throat=(0.86, 0.62), head_len=0.9, hoof=True, drop=0.22, low=0.8)
    def hd(h):         # one long wedge from the crown to a tilted snout
        h(-0.05, 0, 0.08, 0.66, 0.95, 1.05, 1.0); h(0.5, 0, 0.0, 0.5, 0.92, 1.3, 0.88); h(1.1, 0, -0.06, 0.34, 0.95, 1.6, 0.85); h(1.75, 0, -0.04, 0.26, 1.0, 1.6, 0.88); h(2.2, 0, 0.02, 0.27, 1.05, 0.8, 1.0); h(1.15, 0, -0.42, 0.24, 1.0, 2.8, 0.7)
        for s in (1, -1): h(0.42, 0.34 * s, 0.26, 0.2, 0.8, 1.8, 0.7); h(0.3, 0.42 * s, -0.22, 0.32, 0.8, 1.2, 1); h(1.2, 0.2 * s, -0.12, 0.18, 1.0, 2.0, 0.8)
        h(1.7, 0, -0.29, 0.12, 2.6, 4.4, 0.4, neg=True)
    HK = 1.08; b.u *= HK; b.head(hd); hp, tg = b.hp, b.tg
    K.lathe(b.bits, hp(2.3, 0, 0.04), b.hf + V((0, 0, 0.3)), [(0, 0.2), (0.05, 0.285), (0.13, 0.275), (0.16, 0.17), (0.14, 0.0)], NOSE, 'Head', sides=14)
    for s in (1, -1):
        K.ellipsoid(b.bits, hp(2.46, 0.1 * s, 0.09), (0.055, 0.035, 0.075), MOUTH, 'Head', rot=b.q, seg=8, rings=6, g=0)
        for f, L, r, cv in ((1.35, 0.74, 0.115, 0.36), (1.95, 0.42, 0.08, 0.2)): a = hp(f, 0.24 * s, -0.22); b.path(curve([a, a + X * s * cv * 0.7 + b.up * L * 0.2, a + X * s * cv + b.up * L * 0.7, a + X * s * cv * 0.7 + b.up * L * 1.1 + b.hf * 0.06], 8), [r * q for q in (1, 1.05, 1.0, 0.92, 0.8, 0.62, 0.38, 0.04)], TOOTH, sides=8)
        tg(hp(-0.05, 0.42 * s, 0.42), (0.55 * s, 0.25, 0.95), 0.85, 0.25, HEAD, flat=0.35, rings=7, profile=lambda t: 0.75 + 0.9 * t - 1.6 * t ** 2.1)
        for k in range(7): tg(hp(0.95 - 0.17 * k, (0.2 + 0.05 * k) * s, -0.5), (0.12 * s, 0.35, -1), 0.6 + 0.05 * k, 0.17, FUR, part=b.hair, flat=0.5)       # the beard along the jaw
        for k in range(5): tg(hp(-0.05 - 0.08 * k, 0.55 * s, 0.1 - 0.16 * k), (0.5 * s, 1, -0.35), 0.6, 0.2, SPIKE, part=b.hair, flat=0.5)                   # pale cheek whiskers
    b.eye(0.62, 0.3, 0.2, 0.08); b.u /= HK
    if war: mane(b)
    else:
        n = 26; b.back([-2.65 + 0.165 * k for k in range(n)], lambda t: 0.5 + 0.5 * math.sin(math.pi * min(1, 0.12 + t * 1.15)) ** 1.0 - 0.2 * t, 0.2, FUR, d=(0, 0.7, 1), bend=V((0, 0.9, 0.1)), bendk=0.5, flat=0.55)
        for s in (1, -1): b.back([-2.4 + 0.2 * k for k in range(18)], lambda t: 0.5 + 0.35 * math.sin(math.pi * t), 0.17, FUR, x=0.17 * s, d=(0.55, 0.9, 0.8), bend=V((0, 1, -0.2)), bendk=0.5, flat=0.5)
    for k in range(12):         # and what hangs under the chest
        c = K.hit(b.bt, V((0.14 * (k % 3 - 1), -2.2 + 0.17 * k, 0.2)), V((0, 0, 1)))[0]; c and tg(c + V((0, 0, 0.08)), (0, 0.3, -1), 0.5, 0.17, FUR, b.near(c), b.hair, flat=0.6)
    for k_, f in b.foot.items():
        bone = ('FrontLowerLeg.' if 'Front' in k_ else 'BackLowerLeg.') + k_[-1]
        for sd in (1, -1): b.path([V((f.x + 0.06 * sd, f.y, 0.4)), V((f.x + 0.09 * sd, f.y - 0.06, 0.24)), V((f.x + 0.115 * sd, f.y - 0.16, 0.0))], [0.13, 0.155, 0.2], NAIL, bone, sides=8, flat=1.3)
    P, T = b.tail(0.09, n=6); [tg(P[-2], (0.35 * k, 0.4, -1), 0.7, 0.16, FUR, T[-1], b.hair, flat=0.6) for k in (-1, 0, 1)]
    if war: armour(b, HK)
    return b


def mane(b):
    prof = lambda x, xp, fp: float(np.interp(x, xp, fp))
    for row in range(3):             # great ragged blades, the tallest over the shoulders, raked back
        n = (17, 14, 14)[row]; x = (0, 0.15, -0.15)[row]
        for k in range(n):
            y = -2.62 + 4.2 * k / (n - 1) + (0.1 if row else 0); L = prof(y, (-2.7, -2.3, -1.7, -1.0, -0.3, 0.4, 1.6), (0.55, 1.15, 1.6, 1.55, 1.0, 0.65, 0.5)) * (1 if not row else 0.74) * R.uniform(0.85, 1.12); c = b.top(y, x)
            if c: b.tg(c - V((0, 0, 0.14)), (x * 2.2, 0.35 + 0.35 * (y > -1), 1), L, 0.27 if L > 0.8 else 0.21, FUR, b.near(c), b.hair, bend=V((0, 1, 0.25)), bendk=0.55, flat=0.42, rings=6, profile=lambda t: (0.7 + 0.75 * t - 1.45 * t * t) * (1 + 0.1 * math.sin(t * 9)))


RUNE = FIN = 11
def armour(b, HK):
    tr = K.surface([b.hm]); hp = b.hp; L = np.linspace; BUCKLE = SPIKE + 3; STRAP = SKIN
    def shell(at, nu, nv, bone, out=0.06, th=0.1, hole=lambda i, j: False, pid=PLATE, edge=1):       # a plate beaten to what's under it: `at(i, j)` gives the skin and its way out; a rim wherever a cell is missing
        P = [[at(i, j) for j in range(nv)] for i in range(nu)]
        if any(q is None for w in P for q in w): return
        cells = {(i, j) for i in range(nu - 1) for j in range(nv - 1) if not hole(i, j)}; Vt = [p + d * (out + th) for w in P for p, d in w] + [p + d * (out - 0.04) for w in P for p, d in w]; o = nu * nv; F = []; ids = lambda i, j: i * nv + j; rim = set()
        for i, j in cells:
            q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; F += [tuple(ids(*c) for c in q), tuple(o + ids(*c) for c in q[::-1])]
            for a, c, (di, dj) in ((q[0], q[1], (0, -1)), (q[1], q[2], (1, 0)), (q[2], q[3], (0, 1)), (q[3], q[0], (-1, 0))):
                if (i + di, j + dj) not in cells: F.append((ids(*a), o + ids(*a), o + ids(*c), ids(*c))); rim |= {a, c}
        G = [0.95 if (i, j) in rim else 0.42 for i in range(nu) for j in range(nv)]; b.bits.add(Vt, F, pid, G + G, bone); return P
    def round_head(f, a, x0=0.0):          # the skin of the head at `f` along it, `a` degrees round from the crown
        d = X * math.sin(math.radians(a)) + b.up * math.cos(math.radians(a)); c = hp(f, 0, 0.0); loc, n = K.hit(tr, c + d * 3, -d); return (loc, (d + n).normalized()) if loc else None
    b.u *= HK
    fs = [-0.12, 0.08, 0.28, 0.46, 0.62, 0.8, 1.0, 1.25, 1.55, 1.85, 2.08]; wide = lambda f: float(np.interp(f, (-0.12, 0.3, 0.7, 1.0, 1.3, 2.1), (52, 112, 122, 92, 62, 66)))
    na = 15; ang = lambda i, j: wide(fs[i]) * (2 * j / (na - 1) - 1)
    shell(lambda i, j: round_head(fs[i], ang(i, j)), len(fs), na, 'Head', 0.035, 0.07, hole=lambda i, j: 0.4 < (fs[i] + fs[i + 1]) / 2 < 0.86 and 48 < abs(ang(i, j) + ang(i, j + 1)) / 2 < 82)
    for s in (1, -1):
        for f, a in ((-0.02, 22), (0.02, 44), (0.3, 24), (0.62, 20), (0.95, 18), (0.3, 100), (0.6, 112), (0.86, 100), (1.18, 48), (1.98, 40)): q = round_head(f, a * s); q and K.ellipsoid(b.bits, q[0] + q[1] * 0.1, (0.042,) * 3, BUCKLE, 'Head', seg=6, rings=4, g=1)
        for f, a in ((1.3, 44), (1.8, 46), (0.98, 78)):          # thongs through the edge of it
            A = [round_head(f, a + q) for q in (0, 9 * s if s > 0 else 9, 18, 28)]; A = [round_head(f, (a + q) * s) for q in (-14, -4, 6, 16)]
            if all(A): b.path([p + d * w for (p, d), w in zip(A, (0.08, 0.14, 0.13, 0.0))], [0.075, 0.085, 0.085, 0.07], STRAP, 'Head', sides=6, flat=0.55, n0=b.hf)
    b.u /= HK
    # Laps: a tongue of plate at a time, hung over each side of the spine, each over the one behind.
    for s in (1, -1):
        for k in range(8):
            y = -1.72 + 0.4 * k; ln = (62, 66, 64, 58, 56, 58, 60, 56)[k]; cz = 1.95 if y < 0.6 else 1.85
            def at(i, j):
                t = i / 5; w = (0.17, 0.225, 0.23, 0.23, 0.2, 0.1)[i]; a = math.radians(10 + ln * t + (3 if j == 1 and i == 5 else 0)); d = V((s * math.sin(a), 0, math.cos(a))); yy = y + w * (j - 1) + 0.06 * t; loc, n = K.hit(b.bt, V((0, yy, cz)) + d * 4, -d); return (loc, d) if loc else None
            bn = b.near(V((0, y, 2.3))); q = shell(at, 6, 3, bn, 0.075 - 0.02 * (k % 2), 0.075)
            if q: K.ellipsoid(b.bits, q[1][1][0] + q[1][1][1] * 0.17, (0.045,) * 3, BUCKLE, bn, seg=6, rings=4, g=1); K.ellipsoid(b.bits, q[4][1][0] + q[4][1][1] * 0.17, (0.045,) * 3, BUCKLE, bn, seg=6, rings=4, g=1)
    # The four shields: six-sided, thick, a rim round a sunk face, a rune cut in it; each hung by two thongs clear of the leg behind it.
    hexa = [(-0.27, 0.42), (0.27, 0.42), (0.4, 0.24), (0.27, -0.44), (0.0, -0.52), (-0.27, -0.44), (-0.4, 0.24)]
    for s in (1, -1):
        for y, z, k, bone in ((-1.42, 1.4, 1.36, 'Torso3'), (1.36, 1.42, 1.28, 'Back')):
            xs = [K.hit(b.bt, V((3 * s, y + dy, z + dz)), V((-s, 0, 0)))[0] for dy in (-0.25, 0, 0.25) for dz in (-0.1, 0.15, 0.35)]; x = max([abs(q.x) for q in xs if q] + [0.6]) + 0.07
            tilt = 0.1; at = lambda u, v, o: V(((x + o - tilt * (v / 0.5) * k * 0.5) * s, y + u * k, z + v * k)); Vt, F, G = [], [], []; m = len(hexa)
            for sc, o, g in ((1.0, -0.06, 0.3), (1.0, 0.09, 0.95), (0.9, 0.12, 0.95), (0.78, 0.075, 0.4)):
                for u, v in hexa: Vt.append(at(u * sc, v * sc, o)); G.append(g)
            for q in range(3):
                for i in range(m): F.append((q * m + i, q * m + (i + 1) % m, q * m + m + (i + 1) % m, q * m + m + i))
            F += [tuple(range(m))[::-1], tuple(range(3 * m, 4 * m))]; b.bits.add(Vt, F, PLATE, G, bone)
            for pts, r0 in (([(-0.2, 0.2), (-0.02, 0.24), (0.15, 0.17), (0.02, 0.04), (-0.12, -0.02), (0.02, -0.12), (0.0, -0.3)], 0.055), ([(-0.19, 0.04), (-0.2, -0.12), (-0.12, -0.26)], 0.045), ([(0.2, 0.05), (0.12, -0.06), (0.17, -0.2)], 0.04)):
                P = curve([at(u, v, 0.082) for u, v in pts], 9 if len(pts) > 3 else 5); n = len(P) - 1; b.path(P, [r0 * (0.35 + 1.1 * math.sin(math.pi * min(1, i / n + 0.12))) for i in range(n + 1)], RUNE, bone, sides=5, flat=0.3, n0=V((0, 1, 0)) if False else V((0, 0.01, 1)))
            for u in (-0.17, 0.17):
                q = K.hit(b.bt, V((3 * s, y + u, z + 0.85)), V((-s, 0, 0)))[0]
                if q: b.path([at(u, 0.3, 0.1), at(u, 0.44, 0.12), (at(u, 0.5, 0.06) + q) / 2 + V((0.05 * s, 0, 0.08)), q], [0.05] * 4, STRAP, bone, sides=5, flat=0.5, n0=V((0, 1, 0)))


def pelt(b, H_, W_, C_, snout, leg, eye, sore=0.0, metal=((44, 72, 96), (104, 146, 176), (196, 220, 232)), whisk=None, strap=None):
    def paint(p):
        f, u = local(p, b); f, u = f / 1.08, u / 1.08; n = p.noise(3.0, 3, 6); W = furs(p, W_, 5.0, 18)
        c = mix(furs(p, H_, 5.0, 18), W, ss(1.55, 1.15, p.z + (n - 0.5) * 0.5) * 0.9); c = mix(c, rgb(*leg) * p.occ, ss(0.95, 0.55, p.z + (n - 0.5) * 0.3)); c = mix(c, rgb(*C_[1]) * p.occ, ss(0.3, 0.12, p.ax) * ss(1.9, 2.2, p.z) * 0.6)
        hc = mix(furs(p, H_, 5.0, 18), W, ss(0.0, -0.3, u + (n - 0.5) * 0.2) * 0.85); hc = mix(hc, rgb(*snout) * p.occ, ss(0.9, 1.6, f + (n - 0.5) * 0.3) * 0.75); hc = mix(hc, rgb(34, 16, 14), socket(p, f, u, 0.62, 0.2, 0.2) * 0.8); hc = mix(hc, rgb(84, 16, 20), np.exp(-(((u + 0.29) / 0.045) ** 2)) * ss(0.8, 1.0, f) * 0.85)
        ear = ss(0.5, 0.62, u) * ss(0.35, 0.1, f); hc = mix(hc, rgb(206, 118, 96) * p.occ, ear * ss(0.2, 0.5, p.front) * 0.8)
        if sore: q = p.noise(2.4, 2, 9); w = ss(0.6, 0.68, q); c = mix(c, rgb(150, 62, 56) * p.occ, w * sore); c = mix(c, rgb(214, 150, 120) * p.occ, ss(0.72, 0.78, q) * sore); hc = mix(hc, rgb(150, 62, 56) * p.occ, w * sore * 0.5 * ss(1.0, 0.7, f))
        st = mix(mix(rgb(*metal[0]) * one(p), rgb(*metal[1]), ss(0.2, 0.7, p.g)), rgb(*metal[2]), ss(0.7, 0.95, p.g) * 0.9) * (0.75 + 0.35 * n) * (0.4 + 0.6 * p.occ)
        return p.layer(c, ((HEAD, hc), (FUR, locks(p, C_)), (SPIKE, locks(p, whisk or W_)), (SKIN, furs(p, H_) if not strap else mix(rgb(38, 20, 14), rgb(*strap), ss(0.0, 0.8, p.up * 0.5 + 0.5)) * p.occ), (PLATE, st), (RUNE, rgb(28, 196, 190) * one(p)), (SPIKE + 3, rgb(232, 214, 150) * p.occ), (NOSE, mix(rgb(84, 34, 40), rgb(186, 98, 88), ss(0.2, 0.9, p.ao))), (MOUTH, rgb(40, 14, 18) * one(p)), (TOOTH, horns(p, ((186, 156, 106), (238, 226, 192), (255, 252, 240)))), (NAIL, horns(p, ((44, 34, 34), (74, 60, 56), (96, 80, 72)))), (EYE, rgb(*eye) * one(p))))
    return paint


def boar():
    b = swine('boar')
    coats(b, {'': pelt(b, ((112, 58, 26), (184, 108, 54), (226, 160, 98)), ((168, 130, 100), (222, 190, 158), (250, 232, 206)), ((26, 34, 44), (62, 78, 92), (116, 136, 146)), (150, 74, 52), (52, 32, 24), (255, 196, 70)),
              'plagued': pelt(b, ((62, 68, 50), (112, 118, 88), (166, 166, 130)), ((108, 108, 84), (166, 162, 128), (208, 202, 166)), ((40, 38, 32), (86, 82, 68), (142, 134, 110)), (226, 204, 158), (92, 90, 70), (190, 255, 110), sore=0.8)}, '', strength=0.2)


def warboar():
    b = swine('warboar', True); b.paint(pelt(b, ((100, 54, 26), (166, 100, 52), (212, 150, 94)), ((160, 124, 96), (214, 184, 152), (246, 228, 202)), ((24, 22, 40), (52, 50, 78), (104, 104, 140)), (176, 96, 76), (48, 32, 26), (255, 150, 60), strap=(104, 56, 32)), strength=0.2)


FORMS = {'boar': boar, 'warboar': warboar}
if __name__ == '__main__': OB.SRC, OB.OUT = sys.argv[1], os.path.abspath(sys.argv[2]); FORMS[sys.argv[3]]()
