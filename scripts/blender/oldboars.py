# The boars made again beside large pictures of WoW's own (2026-12-24), on outbeasts.py's `Beast` over the bull rig:
#
#   boar      long and low, tawny over white, a barrel falling to small hams, a great wedge of a head on a straight snout, two pairs of
#             tusks, a slate crest from the brow to the tail and a slate beard. Coat: boar-plagued (grey-green, sores, an ivory snout).
#   warboar   the same beast armoured for war: a riveted mask, plates along the spine and hung at the shoulders and hams, in blue steel.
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


def armour(b, HK):
    tr = K.surface([b.hm]); hp = b.hp; b.u *= HK
    def slab(at, us, vs, bone, out=0.07, th=0.09, tree=None, rise=0.0, pid=PLATE):       # a plate hammered to what's under it: `at(u, v)` gives a ray's start and way
        Vt, F, G = [], [], []; nu, nv = len(us), len(vs)
        for inner in (0, 1):
            for j, v in enumerate(vs):
                for i, u in enumerate(us):
                    o, d = at(u, v); loc, n = K.hit(tree or b.bt, o, d); loc = loc or o + d * 3; e = max(abs(2 * i / (nu - 1) - 1), abs(2 * j / (nv - 1) - 1)); Vt.append(loc - d * ((out + rise * j / (nv - 1)) if not inner else -0.03)); G.append(0.95 if e > 0.99 else 0.45)
        id_ = lambda i, j, q: q * nu * nv + j * nu + i
        for i in range(nu - 1):
            for j in range(nv - 1): F += [(id_(i, j, 0), id_(i + 1, j, 0), id_(i + 1, j + 1, 0), id_(i, j + 1, 0)), (id_(i, j, 1), id_(i, j + 1, 1), id_(i + 1, j + 1, 1), id_(i + 1, j, 1))]
        for i in range(nu - 1): F += [(id_(i, 0, 0), id_(i, 0, 1), id_(i + 1, 0, 1), id_(i + 1, 0, 0)), (id_(i, nv - 1, 0), id_(i + 1, nv - 1, 0), id_(i + 1, nv - 1, 1), id_(i, nv - 1, 1))]
        for j in range(nv - 1): F += [(id_(0, j, 0), id_(0, j + 1, 0), id_(0, j + 1, 1), id_(0, j, 1)), (id_(nu - 1, j, 0), id_(nu - 1, j, 1), id_(nu - 1, j + 1, 1), id_(nu - 1, j + 1, 0))]
        b.bits.add(Vt, F, pid, G, bone); return Vt
    L = np.linspace
    slab(lambda u, v: (hp(v, u * (0.42 - 0.13 * v), 2.0), -b.up), L(-1, 1, 7), L(-0.1, 1.85, 9), 'Head', 0.06, tree=tr)      # the mask, down to the snout
    for s in (1, -1):
        slab(lambda u, v: (hp(v, 2 * s, u), -X * s), L(-0.42, 0.0, 4), L(0.15, 0.9, 5), 'Head', 0.07, tree=tr)                  # cheek plates
        for f, u in ((0.05, 0.62), (0.45, 0.5), (0.85, 0.36), (1.3, 0.26), (1.7, 0.22)): loc = K.hit(tr, hp(f, 0.24 * s * (1 - 0.3 * f / 1.7), 2.0), -b.up)[0]; loc and K.ellipsoid(b.bits, loc + b.up * 0.09, (0.05,) * 3, SPIKE + 3, 'Head', seg=7, rings=5, g=1)
        b.tg(hp(0.35, 0.5 * s, 0.32), X * s * 0.7 + b.up * 0.8, 0.45, 0.1, PLATE)
    b.u /= HK
    for s in (1, -1):         # lapped shields hung at the shoulder and the ham
        for y0, y1, z0, z1, bone in ((-1.75, -0.95, 1.7, 2.45, 'Torso3'), (-1.65, -1.05, 1.15, 1.75, f'FrontUpperLeg.{"L" if s > 0 else "R"}'), (0.75, 1.55, 1.65, 2.2, 'Back'), (0.85, 1.45, 1.15, 1.7, f'BackUpperLeg.{"L" if s > 0 else "R"}')):
            slab(lambda u, v: (V((3 * s, u, v)), V((-s, 0, 0))), L(y0, y1, 5), L(z0, z1, 5), bone, 0.09, rise=0.04)
            for y in (y0 + 0.1, y1 - 0.1): c = K.hit(b.bt, V((3 * s, y, z1 - 0.1)), V((-s, 0, 0)))[0]; c and K.ellipsoid(b.bits, c + V((0.16 * s, 0, 0)), (0.055,) * 3, SPIKE + 3, bone, seg=7, rings=5, g=1)
        for k in range(5): y = -1.0 + 0.42 * k; slab(lambda u, v: (V((u * s, v, 4)), V((0, 0, -1))), L(0.16, 0.56, 4), L(y, y + 0.5, 4), 'Torso2' if y < 0 else 'Torso' if y < 0.5 else 'Back', 0.06, rise=0.07)         # and lapped down each side of the crest


def pelt(b, H_, W_, C_, snout, leg, eye, sore=0.0, metal=((40, 58, 84), (104, 138, 176), (206, 226, 240)), whisk=None):
    def paint(p):
        f, u = local(p, b); f, u = f / 1.08, u / 1.08; n = p.noise(3.0, 3, 6); W = furs(p, W_, 5.0, 18)
        c = mix(furs(p, H_, 5.0, 18), W, ss(1.55, 1.15, p.z + (n - 0.5) * 0.5) * 0.9); c = mix(c, rgb(*leg) * p.occ, ss(0.95, 0.55, p.z + (n - 0.5) * 0.3)); c = mix(c, rgb(*C_[1]) * p.occ, ss(0.3, 0.12, p.ax) * ss(1.9, 2.2, p.z) * 0.6)
        hc = mix(furs(p, H_, 5.0, 18), W, ss(0.0, -0.3, u + (n - 0.5) * 0.2) * 0.85); hc = mix(hc, rgb(*snout) * p.occ, ss(0.9, 1.6, f + (n - 0.5) * 0.3) * 0.75); hc = mix(hc, rgb(34, 16, 14), socket(p, f, u, 0.62, 0.2, 0.2) * 0.8); hc = mix(hc, rgb(84, 16, 20), np.exp(-(((u + 0.29) / 0.045) ** 2)) * ss(0.8, 1.0, f) * 0.85)
        ear = ss(0.5, 0.62, u) * ss(0.35, 0.1, f); hc = mix(hc, rgb(206, 118, 96) * p.occ, ear * ss(0.2, 0.5, p.front) * 0.8)
        if sore: q = p.noise(2.4, 2, 9); w = ss(0.6, 0.68, q); c = mix(c, rgb(150, 62, 56) * p.occ, w * sore); c = mix(c, rgb(214, 150, 120) * p.occ, ss(0.72, 0.78, q) * sore); hc = mix(hc, rgb(150, 62, 56) * p.occ, w * sore * 0.5 * ss(1.0, 0.7, f))
        st = mix(mix(rgb(*metal[0]) * one(p), rgb(*metal[1]), ss(0.2, 0.7, p.g)), rgb(*metal[2]), ss(0.7, 0.95, p.g) * 0.9) * (0.75 + 0.35 * n) * (0.4 + 0.6 * p.occ)
        return p.layer(c, ((HEAD, hc), (FUR, locks(p, C_)), (SPIKE, locks(p, whisk or W_)), (SKIN, furs(p, H_)), (PLATE, st), (SPIKE + 3, rgb(232, 214, 150) * p.occ), (NOSE, mix(rgb(84, 34, 40), rgb(186, 98, 88), ss(0.2, 0.9, p.ao))), (MOUTH, rgb(40, 14, 18) * one(p)), (TOOTH, horns(p, ((186, 156, 106), (238, 226, 192), (255, 252, 240)))), (NAIL, horns(p, ((44, 34, 34), (74, 60, 56), (96, 80, 72)))), (EYE, rgb(*eye) * one(p))))
    return paint


def boar():
    b = swine('boar')
    coats(b, {'': pelt(b, ((112, 58, 26), (184, 108, 54), (226, 160, 98)), ((168, 130, 100), (222, 190, 158), (250, 232, 206)), ((26, 34, 44), (62, 78, 92), (116, 136, 146)), (150, 74, 52), (52, 32, 24), (255, 196, 70)),
              'plagued': pelt(b, ((62, 68, 50), (112, 118, 88), (166, 166, 130)), ((108, 108, 84), (166, 162, 128), (208, 202, 166)), ((40, 38, 32), (86, 82, 68), (142, 134, 110)), (226, 204, 158), (92, 90, 70), (190, 255, 110), sore=0.8)}, '', strength=0.2)


def warboar():
    b = swine('warboar', True); b.paint(pelt(b, ((100, 54, 26), (166, 100, 52), (212, 150, 94)), ((160, 124, 96), (214, 184, 152), (246, 228, 202)), ((22, 34, 50), (54, 84, 112), (120, 160, 184)), (176, 96, 76), (48, 32, 26), (255, 150, 60)), strength=0.2)


FORMS = {'boar': boar, 'warboar': warboar}
if __name__ == '__main__': OB.SRC, OB.OUT = sys.argv[1], os.path.abspath(sys.argv[2]); FORMS[sys.argv[3]]()
