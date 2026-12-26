# The game's older hounds made again beside large pictures of WoW's own (2026-12-24), on outbeasts.py's `Beast` over the wolf rig of
# Quaternius's Ultimate Animated Animals, brought down so they prowl: the head at or under the shoulder, legs apart, great black claws.
#
#   wolf         a grey mane of long spikes over the shoulders, falling away to a low rump, white below, a snarl of red gums. Two more coats:
#                wolf-canyon (the coyote's) and wolf-silvermane.
#   worg         plum brown, shaggier and heavier: a mane like a yoke, pale grey legs, a gaping mouth of long fangs, a skirted tail.
#   firehound    Blackrock's bloodhound: bare crimson hide, a crest of flame from the brow to the shoulders, legs gone to charcoal.
#   plaguehound  the Scourge's: dark green hide cut with glowing runes, tall ears, two small horns, a dirty white mane, burning feet.
#   felhound     the felhunter: hunched and eyeless, a bone mask on a low wedge of a head, tusk-like horns out of its shoulders, a great mane of
#                gold-banded quills, scaled red hide, dark shaggy shanks and beard, one white claw a foot, two banded feelers on the back.
#
#   python scripts/blender/oldhounds.py <dir with the .gltf rigs> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png (and <form>-<coat>_texture.png). (Briefs: models branch.)
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import outbeasts as OB, elemkit as K, northkit as N
from outbeasts import Beast, curve, furs, locks, horns, hides, local, socket, one, V, X, rgb, mix, ss, R, FUR, HORN, PLATE, EYE, NAIL, NOSE, HEAD, SKIN, FIN, TOOTH, SPIKE, MOUTH
BONE, PALE = 1, 2
FORMS = {}


def form(f): FORMS[f.__name__] = f; return f


def canine(b, HK, long=1.0, wide=1.0, gape=0.2, brow=1.0):
    """The head: a broad skull, a straight muzzle, the jaw dropped by `gape` on a mouth of red."""
    b.gape, b.long, b.HK = gape, long, HK; L = long
    def hd(h):
        h(0, 0, 0.06, 0.52, 1.02 * wide, 1.05, 0.9); h(0.36, 0, 0.06, 0.4, 1.05 * wide, 1.2, 0.82); h(0.74 * L, 0, 0.02, 0.27, 1.02 * wide, 1.7, 0.8); h(1.16 * L, 0, 0.02, 0.22, 1.05 * wide, 1.2, 0.85)
        for s in (1, -1): h(0.36, 0.24 * s * wide, 0.24, 0.17, 1.0, 1.7, 0.7 * brow); h(0.05, 0.36 * s * wide, -0.16, 0.32, 0.8, 1.2, 1.0); h(0.95 * L, 0.13 * s * wide, -0.03, 0.15, 1.0, 1.8, 0.8)
        for f, r in ((0.2, 0.26), (0.5, 0.2), (0.8, 0.17), (1.04, 0.145)): h(f * L, 0, -0.26 - gape * (0.25 + f), r, 1.12 * wide, 1.5, 0.62)
        h(0.85 * L, 0, -0.17 - gape * 0.55, 0.115 + gape * 0.32, 3.0, 3.4, 0.45 + gape * 0.25, neg=True)
    b.u *= HK; b.head(hd, voxel=0.034, ratio=0.17)
    for s in (1, -1): b.path(curve([b.hp(0.12, 0.47 * s * wide, 0.33), b.hp(0.42, 0.33 * s * wide, 0.34), b.hp(0.66, 0.16 * s * wide, 0.235), b.hp(0.8, 0.07 * s, 0.16)], 7), [0.05, 0.1, 0.125, 0.125, 0.11, 0.085, 0.03], HEAD, sides=7, flat=0.7, n0=b.up)       # the brows, drawn down to the nose
    K.ellipsoid(b.bits, b.hp(1.36 * L, 0, 0.1), (0.13 * b.u, 0.09 * b.u, 0.1 * b.u), NOSE, 'Head', rot=b.q, seg=10, rings=7)
    K.ellipsoid(b.bits, b.hp(0.62 * L, 0, -0.2 - gape * 0.75), (0.13 * b.u, 0.42 * L * b.u, 0.06 * b.u), MOUTH, 'Head', rot=b.q, seg=10, rings=6, g=1)       # the tongue


def fangs(b, big=0.3, w=0.055):
    L, g, W = b.long, b.gape, b.wide
    for s in (1, -1):
        for f, l, x in ((1.2, 1.0, 0.13), (1.04, 0.42, 0.18), (0.9, 0.46, 0.2), (0.75, 0.42, 0.22)): b.tg(b.hp(f * L, x * s * W, -0.08), -b.up + b.hf * 0.1, big * l, w * (0.75 + 0.5 * l), TOOTH, g0=0.4, rings=4)
        for f, l, x in ((1.12, 0.85, 0.12), (0.97, 0.38, 0.16), (0.83, 0.38, 0.17)): b.tg(b.hp(f * L, x * s * W, -0.24 - g * (0.25 + f)), b.up + b.hf * 0.05, big * l * 0.9, w * (0.75 + 0.5 * l), TOOTH, g0=0.4, rings=4)


def ears(b, f, x, u, L, w, out=0.6, back=0.6, pid=HEAD):
    for s in (1, -1): b.tg(b.hp(f, x * s, u), X * s * out + b.up - b.hf * back, L, w, pid, flat=0.4, rings=7, profile=lambda t: 0.8 + 0.8 * t - 1.6 * t ** 2)


def yoke(b, rows, w=0.2, back=0.75, out=0.55, pid=FUR, **k):
    """Locks all round the neck and shoulders, laid back: (y, z of the middle, from angle, to angle, how many, length); angle 0 is straight up."""
    for y, z, a0, a1, n, L in rows:
        for i in range(n):
            for s in (1, -1):
                a = math.radians(a0 + (a1 - a0) * (i + R.uniform(-0.2, 0.2)) / max(1, n - 1)); d = V((math.sin(a) * s, 0, math.cos(a))); loc, nn = K.hit(b.bt, V((0, y + R.uniform(-0.05, 0.05), z)) + d * 3, -d)
                up = max(0.0, math.cos(a))
                if loc and loc.z > 0.72: b.tg(loc - d * 0.05, d * (out + 0.35 * up) + V((0, back, -0.35 * abs(math.sin(a)))), L * R.uniform(0.82, 1.18), w * R.uniform(0.85, 1.15), pid, b.near(loc), b.hair, **{'flat': 0.45, 'bend': V((0, 0.6, -0.8)), 'bendk': 0.45, 'rings': 6, 'profile': lambda t: (1 - t ** 1.9) * (0.85 + 0.35 * math.sin(t * 5)), **k})


def brush(b, r0, L, w, n=8, hang=0.7, flat=1.0):
    """A bushy tail: a stem and the locks along it."""
    P, T = b.tail(r0 * 0.45, n=n)
    for i in range(1, 11):
        t = i / 11
        for k in range(5): a = math.tau * (k + 0.5 * (i % 2)) / 5; d = V((math.cos(a), 0, math.sin(a))); b.tg(P[i] + d * r0 * 0.3, d * 0.45 + V((0, 1, -hang * t)), L * (0.6 + 0.6 * math.sin(math.pi * t)), w, FUR, T[min(len(T) - 1, i * len(T) // 12)], b.hair, flat=0.5, bend=V((0, 0.3, -1)), bendk=0.5 * hang)
    return P, T


def rig(name, z=0.68, sh=0.5, legs=None, neck=None, hf=(0, -0.96, -0.26), trunk=None, rump=None, splay=0.12, **k):
    b = Beast('Wolf', name, neck, hf, trunk, legs, rump, **{'u': 0.55, 'throat': (0.4, 0.3), 'head_len': 0.45, 'voxel': 0.045, 'ratio': 0.13, 'low': z, 'splay': splay, **k})
    q = b.head; b.wide = 1.0; return b


def gum(p, f, u, L, g):       # the red inside of the mouth
    return ss(0.3, 0.42, f / L) * ss(0.02, -0.05, u + 0.1) * ss(-0.24 - g * (0.05 + f / L) - 0.02, -0.2 - g * (0.05 + f / L) + 0.03, u) * ss(1.24, 1.14, f / L)


def wolfish(b, HK, FURC, LOW, LOCK, mane_tip, mouth=(168, 34, 40), nose=(26, 22, 28), eye=(255, 206, 70), sock=(24, 20, 28), z0=0.95, z1=1.35, leg=None, nail=((60, 60, 74), (30, 30, 40), (12, 12, 18)), mask=0.0):
    def paint(p):
        f, u = local(p, b); f, u = f / HK, u / HK; n = p.noise(5.0, 3, 6)
        c = mix(furs(p, LOW, 6.0, 20), furs(p, FURC, 6.0, 20), ss(z0, z1, p.z + (n - 0.5) * 0.35)); paw = ss(0.2, 0.1, p.z); c = mix(c, rgb(*sock), paw * 0.25)
        if leg: c = mix(c, furs(p, leg, 6.0, 20), ss(z0 + 0.05, z0 - 0.25, p.z + (n - 0.5) * 0.2))
        hc = mix(furs(p, LOW, 7.0, 20), furs(p, FURC, 7.0, 20), ss(-0.1, 0.16, u + (n - 0.5) * 0.12)); hc = mix(hc, rgb(*sock), socket(p, f, u, 0.5, 0.2, 0.12) * 0.85); hc = mix(hc, rgb(*sock), ss(0.85, 1.25, f / b.long) * ss(0.02, 0.14, u) * 0.7)
        if mask: hc = mix(hc, rgb(*sock), mask * ss(0.05, 0.3, u))
        hc = mix(hc, rgb(*mouth) * (0.7 + 0.4 * n), gum(p, f, u, b.long, b.gape) * 0.95)
        lk = locks(p, LOCK); lk = mix(lk, rgb(*mane_tip) * p.occ, ss(0.5, 1.0, p.g) * 0.45); low = ss(z0 + 0.1, z0 - 0.2, p.z); lk = mix(lk, locks(p, LOW), low * 0.8)
        return p.layer(c, ((HEAD, hc), (FUR, lk), (SKIN, furs(p, FURC)), (PALE, locks(p, LOW)), (MOUTH, rgb(*mouth) * (0.85 + 0.3 * n)), (NOSE, rgb(*nose) * one(p)), (TOOTH, horns(p, ((186, 160, 112), (240, 230, 200), (255, 252, 240)))), (NAIL, horns(p, nail)), (EYE, rgb(*eye) * one(p))))
    return paint


def coats(b, made, base, strength=0.25):
    """Paints `base`'s coat into the model and writes the others beside it."""
    fn = K.save_tex; seen = {}
    def save(img, path, *a): fn(img, path, *a)
    class Keep:
        def __call__(q, br):
            for k, f in made.items():
                if k != base: fn(f(br), f'{K.OUT}/{b.form}-{k}_texture.png')
            return made[base](br)
    b.paint(Keep(), strength=strength)


@form
def wolf():
    b = rig('wolf', 0.7, neck=[(0, -1.05, 1.36), (0, -1.4, 1.36), (0, -1.68, 1.28), (0, -1.9, 1.18)], trunk=[(-0.95, 1.2, 0.48, 0.92, 1, 1.05), (-0.45, 1.14, 0.42, 0.95, 1.4, 1), (0.1, 1.1, 0.36, 0.95, 1.4, 0.95), (0.6, 1.12, 0.36, 1.0, 1.1, 1.0), (-1.2, 1.0, 0.36, 0.95, 1, 1)], legs=(0.33, (0.2, 0.15, 0.13), (0.23, 0.13, 0.12)), rump=(0, 0.86, 1.2))
    canine(b, 1.0, 1.0, gape=0.26); fangs(b); ears(b, -0.05, 0.36, 0.38, 0.62, 0.2, out=0.45, back=0.85)
    for s in (1, -1):
        for k in range(5): b.tg(b.hp(0.12 - 0.07 * k, 0.46 * s, 0.22 - 0.17 * k), X * s * 0.75 - b.hf * 0.8 - b.up * (0.1 + 0.15 * k), 0.62, 0.17, FUR if k < 2 else PALE, part=b.hair, flat=0.5)         # the cheeks' ruff
    b.eye(0.52, 0.3, 0.15, 0.072); b.u /= b.HK
    yoke(b, ((-1.62, 1.25, 0, 150, 7, 0.72), (-1.35, 1.25, 8, 150, 8, 0.85), (-1.08, 1.2, 0, 150, 8, 0.92), (-0.8, 1.15, 8, 125, 7, 0.85), (-0.5, 1.12, 0, 100, 5, 0.75), (-0.2, 1.1, 0, 80, 4, 0.62)), w=0.21)
    b.back([-1.5 + 0.2 * k for k in range(9)], lambda t: 1.15 - 0.6 * t, 0.2, FUR, d=(0, 0.8, 1), flat=0.5, bend=V((0, 1, 0)), bendk=0.4)
    b.toes(3, 0.085, claw=0.42); brush(b, 0.3, 0.75, 0.2)
    W = ((150, 142, 146), (212, 204, 202), (250, 246, 240)); G = ((44, 46, 60), (98, 100, 112), (164, 164, 168)); L_ = ((40, 42, 56), (100, 102, 114), (190, 190, 192))
    C = ((104, 72, 48), (172, 124, 82), (222, 182, 134)); CL = ((78, 60, 56), (160, 116, 80), (232, 196, 148)); CW = ((176, 144, 116), (232, 208, 180), (255, 246, 228))
    S = ((120, 134, 152), (184, 196, 208), (236, 240, 244)); SL = ((112, 128, 148), (186, 198, 210), (246, 248, 250)); SW = ((158, 168, 180), (214, 220, 226), (252, 252, 252))
    coats(b, {'': wolfish(b, 1.0, G, W, L_, (206, 206, 206)), 'canyon': wolfish(b, 1.0, C, CW, CL, (240, 214, 170)), 'silvermane': wolfish(b, 1.0, S, SW, SL, (252, 252, 252), eye=(150, 220, 255))}, '')


@form
def worg():
    b = rig('worg', 0.7, neck=[(0, -1.05, 1.44), (0, -1.42, 1.46), (0, -1.72, 1.38), (0, -1.96, 1.28)], trunk=[(-0.95, 1.22, 0.56, 0.92, 1, 1.08), (-0.45, 1.16, 0.48, 0.95, 1.4, 1), (0.1, 1.12, 0.42, 0.95, 1.4, 0.95), (0.6, 1.16, 0.42, 1.0, 1.1, 1.0), (-1.25, 1.02, 0.42, 0.95, 1, 1)], legs=(0.36, (0.24, 0.19, 0.16), (0.27, 0.16, 0.15)), rump=(0, 0.92, 1.28), throat=(0.48, 0.36), hf=(0, -0.99, -0.12))
    canine(b, 1.1, 1.0, gape=0.42, brow=1.2); fangs(b, 0.5, 0.075); ears(b, -0.12, 0.38, 0.36, 0.62, 0.18, out=0.6, back=1.0)
    for s in (1, -1):
        for k in range(6): b.tg(b.hp(0.1 - 0.05 * k, 0.46 * s, 0.3 - 0.17 * k), X * s * 0.75 - b.hf * 0.8 - b.up * (0.1 + 0.15 * k), 0.78, 0.18, FUR, part=b.hair, flat=0.5)
    for k in range(4): b.tg(b.hp(0.25 + 0.17 * k, 0, -0.62 - 0.12 * k), (0, 0.4, -1), 0.4, 0.13, FUR, part=b.hair, flat=0.6)       # a beard along the jaw
    b.eye(0.52, 0.3, 0.15, 0.07); b.u /= b.HK
    yoke(b, ((-1.7, 1.36, 0, 160, 8, 0.95), (-1.42, 1.34, 8, 160, 9, 1.1), (-1.12, 1.28, 0, 160, 9, 1.15), (-0.82, 1.2, 8, 140, 8, 1.05), (-0.5, 1.15, 0, 125, 6, 0.9), (-0.15, 1.12, 0, 115, 5, 0.75), (0.25, 1.12, 0, 110, 5, 0.65), (0.6, 1.14, 0, 100, 4, 0.6)), w=0.23)
    b.back([-1.55 + 0.2 * k for k in range(11)], lambda t: 1.35 - 0.75 * t, 0.2, FUR, d=(0, 0.9, 1), flat=0.5, bend=V((0, 1, 0)), bendk=0.4)
    b.toes(3, 0.085, claw=0.4); brush(b, 0.36, 0.95, 0.24, hang=1.3)
    F = ((34, 22, 34), (74, 52, 64), (120, 92, 104)); L_ = ((28, 18, 30), (74, 50, 62), (126, 96, 108)); G = ((74, 62, 72), (124, 108, 116), (172, 156, 160))
    b.paint(wolfish(b, 1.1, F, F, L_, (120, 92, 104), z0=0.75, z1=1.0, leg=G, eye=(255, 170, 60), nail=((90, 84, 88), (150, 142, 140), (214, 206, 196))), strength=0.3)


@form
def firehound():
    b = rig('firehound', 0.72, neck=[(0, -1.05, 1.36), (0, -1.42, 1.36), (0, -1.72, 1.26), (0, -1.98, 1.12)], trunk=[(-0.95, 1.2, 0.46, 0.9, 1, 1.1), (-0.45, 1.16, 0.38, 0.92, 1.4, 1), (0.1, 1.16, 0.31, 0.95, 1.4, 0.95), (0.6, 1.2, 0.34, 1.0, 1.1, 1.0), (-1.2, 1.0, 0.36, 0.95, 1, 1.05)], legs=(0.32, (0.19, 0.15, 0.15), (0.24, 0.125, 0.14)), rump=(0, 0.86, 1.3), throat=(0.36, 0.25), hf=(0, -0.95, -0.32))
    canine(b, 1.0, 1.12, gape=0.12); fangs(b, 0.22, 0.05)
    for s in (1, -1):
        b.tg(b.hp(-0.1, 0.4 * s, 0.3), X * s * 0.75 + b.up * 0.95 - b.hf * 0.5, 0.95, 0.24, HEAD, flat=0.35, rings=8, profile=lambda t: 0.7 + 1.0 * t - 1.7 * t ** 2.1)
        for k in range(4): b.tg(b.hp(0.0 - 0.08 * k, 0.4 * s, -0.1 - 0.1 * k), X * s * 0.7 - b.hf * 0.7 - b.up * 0.5, 0.42, 0.13, PALE, part=b.hair, flat=0.5)      # charcoal points behind the jaw
    b.eye(0.52, 0.3, 0.15, 0.07); b.u /= b.HK
    fl = lambda t: (1 - t ** 1.7) * (0.8 + 0.4 * math.sin(t * 4))
    b.back([-1.95 + 0.14 * k for k in range(11)], lambda t: 0.75 + 0.9 * math.sin(math.pi * min(1, t * 1.25)) - 0.35 * t, 0.24, FUR, d=(0, 0.75, 1), flat=0.5, bend=V((0, 1, 0.1)), bendk=0.3, profile=fl)
    yoke(b, ((-1.75, 1.2, 12, 70, 4, 0.75), (-1.5, 1.25, 8, 80, 5, 0.9), (-1.22, 1.25, 12, 85, 5, 0.95), (-0.95, 1.2, 8, 75, 4, 0.8)), w=0.23, out=0.75, bendk=0.2, profile=fl)
    b.toes(3, 0.095, claw=0.34)
    for k_, f in b.foot.items():       # shaggy fetlocks
        bone = ('FrontLowerLeg.' if 'Front' in k_ else 'BackLowerLeg.') + k_[-1]
        for q in range(6): a = math.tau * q / 6; b.tg((f.x + 0.09 * math.sin(a), f.y + 0.09 * math.cos(a), 0.52), (0.4 * math.sin(a), 0.5 * math.cos(a) + 0.2, -1), 0.45, 0.17, PALE, bone, b.hair, flat=0.5)
    b.tail(0.16, n=6, prof=lambda t: 1 - 0.9 * t)
    H_ = ((92, 14, 14), (178, 34, 24), (232, 78, 44)); D = ((22, 14, 18), (52, 34, 38), (92, 64, 64)); T_ = ((190, 40, 10), (255, 150, 20), (255, 236, 96))
    def paint(p):
        f, u = local(p, b); n = p.noise(4.0, 3, 6); c = hides(p, H_); c = mix(c, hides(p, D), ss(0.95, 0.5, p.z + (n - 0.5) * 0.35)); c = mix(c, rgb(110, 16, 18) * p.occ, ss(0.0, -0.7, p.up) * 0.5)
        hc = hides(p, H_); hc = mix(hc, rgb(60, 12, 16), socket(p, f, u, 0.52, 0.18, 0.12) * 0.85); hc = mix(hc, rgb(40, 12, 16), ss(-0.35, -0.75, f) * 0.5); hc = mix(hc, rgb(90, 14, 18), ss(-0.18, -0.45, u) * 0.5); hc = mix(hc, rgb(88, 10, 20), gum(p, f, u, b.long, b.gape) * 0.95); hc = mix(hc, hides(p, D), ss(0.75, 1.0, p.ax / 0.55) * 0.75)
        fire = mix(mix(rgb(*T_[0]) * one(p), rgb(*T_[1]), ss(0.0, 0.4, p.g)), rgb(*T_[2]), ss(0.35, 0.9, p.g))
        return p.layer(c, ((HEAD, hc), (SKIN, hides(p, H_)), (FUR, fire), (PALE, locks(p, D)), (MOUTH, rgb(150, 24, 30) * one(p)), (NOSE, rgb(30, 14, 18) * one(p)), (TOOTH, horns(p, ((186, 160, 112), (240, 230, 200), (255, 252, 240)))), (NAIL, horns(p, ((60, 48, 48), (130, 116, 108), (206, 192, 176)))), (EYE, rgb(255, 226, 90) * one(p))))
    b.paint(paint, glow=(EYE, FUR), strength=0.35)


@form
def plaguehound():
    b = rig('plaguehound', 0.76, neck=[(0, -1.0, 1.5), (0, -1.36, 1.6), (0, -1.64, 1.64), (0, -1.88, 1.62)], trunk=[(-0.95, 1.28, 0.46, 0.9, 1, 1.15), (-0.45, 1.24, 0.37, 0.92, 1.4, 1), (0.1, 1.22, 0.29, 0.95, 1.4, 0.95), (0.6, 1.28, 0.34, 1.0, 1.1, 1.05), (-1.18, 1.1, 0.36, 0.95, 1, 1.1)], legs=(0.33, (0.18, 0.13, 0.15), (0.23, 0.12, 0.14)), rump=(0, 0.86, 1.4), throat=(0.37, 0.27), hf=(0, -0.97, -0.24))
    canine(b, 0.92, 0.98, gape=0.2); fangs(b, 0.26)
    for s in (1, -1):
        b.tg(b.hp(-0.12, 0.38 * s, 0.32), X * s * 0.55 + b.up * 1.1 - b.hf * 0.35, 1.05, 0.25, HEAD, flat=0.32, rings=8, profile=lambda t: 0.7 + 1.0 * t - 1.7 * t ** 2.1)
        b.tg(b.hp(0.4, 0.17 * s, 0.34), b.up + b.hf * 0.25 + X * s * 0.2, 0.42, 0.085, HORN, bend=-b.hf, bendk=0.5)
    b.eye(0.5, 0.3, 0.17, 0.085); b.u /= b.HK
    yoke(b, ((-1.7, 1.6, 0, 110, 6, 0.8), (-1.5, 1.55, 8, 125, 7, 0.95), (-1.3, 1.48, 0, 130, 8, 1.0), (-1.1, 1.4, 8, 125, 8, 1.0), (-0.9, 1.32, 0, 75, 5, 0.85)), w=0.2, out=0.4)
    b.back([-1.7 + 0.17 * k for k in range(7)], lambda t: 0.95 - 0.35 * t, 0.17, FUR, d=(0, 0.7, 1), flat=0.5, bend=V((0, 1, -0.2)), bendk=0.5)
    b.toes(3, 0.1, pid=SPIKE, claw=0.4); b.tail(0.15, n=6, prof=lambda t: 1 - 0.88 * t)
    for k_, f in b.foot.items():       # the feet alight, licking up the shins
        bone = ('FrontLowerLeg.' if 'Front' in k_ else 'BackLowerLeg.') + k_[-1]; K.lathe(b.bits, V((f.x, f.y - 0.03, 0.0)), V((0, 0.1, 1)), [(0, 0.19), (0.12, 0.2), (0.34, 0.165), (0.5, 0.135)], SPIKE, bone, sides=10); K.ellipsoid(b.bits, V((f.x, f.y - 0.15, 0.11)), (0.185, 0.27, 0.125), SPIKE, bone, g=0.6)
        for q in range(7): a = math.tau * q / 7; b.tg((f.x + 0.12 * math.sin(a), f.y - 0.04 + 0.12 * math.cos(a), 0.34), (0.12 * math.sin(a), 0.12 * math.cos(a), 1), 0.42 * R.uniform(0.7, 1.2), 0.12, SPIKE, bone, g0=0.5, flat=0.6)
    H_ = ((10, 24, 26), (26, 56, 54), (62, 104, 92)); M = ((92, 88, 74), (170, 166, 144), (236, 234, 216)); G = rgb(110, 255, 170)
    def runes(p):       # rings with a spiral in them on the shoulder and the haunch, and bars down the ribs
        o = np.zeros_like(p.x)
        for y, z, r in ((-0.95, 1.22, 0.24), (0.55, 1.24, 0.24)):
            q, a = np.hypot(p.y - y, p.z - z), np.arctan2(p.z - z, p.y - y); o = np.maximum(o, np.exp(-((q - r) / 0.022) ** 2)); o = np.maximum(o, np.exp(-((q - (0.05 + 0.1 * (a + math.pi) / math.tau)) / 0.02) ** 2))
        bars = np.exp(-((np.sin((p.y + 0.12 * p.z) * 24)) / 0.22) ** 2) * ss(-0.55, -0.5, p.y) * ss(0.12, 0.05, p.y) * ss(1.02, 1.08, p.z) * ss(1.3, 1.24, p.z)
        return np.maximum(o * (0.6 + 0.4 * np.abs(np.sin(p.y * 30))), bars * 0.7) * ss(0.12, 0.22, p.ax)
    def paint(p):
        f, u = local(p, b); f, u = f / b.HK, u / b.HK; n = p.noise(4.0, 3, 6); c = hides(p, H_); c = mix(c, G * one(p), runes(p) * 0.9); c = mix(c, G * one(p), ss(0.6, 0.35, p.z + (n - 0.5) * 0.2) * 0.35)
        hc = hides(p, ((26, 40, 38), (62, 84, 74), (120, 138, 116))); hc = mix(hc, rgb(8, 16, 18), socket(p, f, u, 0.5, 0.18, 0.12) * 0.9); ear = ss(0.42, 0.55, u); hc = mix(hc, rgb(12, 34, 32) * one(p), ear * 0.8); hc = mix(hc, G * one(p), ear * ss(0.25, 0.4, p.front) * ss(0.4, 0.7, np.abs(np.sin(u * 13 + 1.5))) * 0.85); hc = mix(hc, rgb(120, 200, 90) * one(p), gum(p, f, u, b.long, b.gape) * 0.8)
        gl = mix(rgb(120, 255, 170) * one(p), rgb(250, 255, 224), ss(0.2, 0.85, p.g + 0.3 * n))
        return p.layer(c, ((HEAD, hc), (SKIN, hides(p, H_)), (FUR, locks(p, M)), (SPIKE, gl), (HORN, horns(p, ((90, 66, 40), (168, 130, 84), (226, 198, 150)))), (MOUTH, rgb(150, 230, 110) * one(p)), (NOSE, rgb(14, 20, 20) * one(p)), (TOOTH, horns(p, ((170, 160, 110), (232, 228, 196), (250, 252, 236)))), (EYE, rgb(236, 255, 130) * one(p))))
    b.paint(paint, glow=(EYE, SPIKE), strength=0.4)


def cells(pos, scale, seed=5):
    """How far each texel is from the seam between scales (a 3D Voronoi's F2 - F1), and a number of its own for each scale."""
    g = np.random.default_rng(seed); lat = g.random((16, 16, 16, 4)).astype(np.float32); P = pos * scale; ip = np.floor(P).astype(np.int32)
    f1 = np.full(P.shape[:2], 9.0, np.float32); f2 = f1.copy(); tone = np.zeros(P.shape[:2], np.float32)
    for o in np.ndindex(3, 3, 3):
        c = ip + np.array(o, np.int32) - 1; q = lat[c[..., 0] % 16, c[..., 1] % 16, c[..., 2] % 16]; d = np.sqrt(((c + q[..., :3] - P) ** 2).sum(-1)); near = d < f1
        f2 = np.where(near, f1, np.minimum(f2, d)); tone = np.where(near, q[..., 3], tone); f1 = np.minimum(f1, d)
    return (f2 - f1)[..., None], tone[..., None]


@form
def felhound():
    # (hunched: the shoulders its highest and broadest, the neck falling away from them to a head hung low, the waist and haunches small)
    b = rig('felhound', 0.6, neck=[(0, -1.0, 1.2), (0, -1.37, 1.18), (0, -1.7, 1.08), (0, -1.95, 0.95)], trunk=[(-0.98, 1.12, 0.52, 1.1, 1, 1.0), (-0.5, 1.02, 0.42, 1.0, 1.3, 0.95), (0.08, 0.96, 0.31, 1.0, 1.5, 0.92), (0.6, 0.95, 0.35, 1.0, 1.1, 0.95), (-1.3, 1.0, 0.4, 1.0, 1, 1)], legs=(0.44, (0.23, 0.17, 0.13), (0.24, 0.14, 0.11)), rump=(0, 0.92, 0.98), throat=(0.44, 0.3), hf=(0, -0.93, -0.36), splay=0.3, ratio=0.07)
    HK, g = 1.38, 0.38; b.gape, b.long, b.HK = g, 1.0, HK
    def hd(h):       # an eyeless wedge of bone, its brow a dome, its snout blunt and turned down; a long jaw hung open under it
        h(-0.05, 0, 0.08, 0.42, 1.12, 1.1, 0.85); h(0.35, 0, 0.12, 0.38, 1.1, 1.3, 0.82); h(0.75, 0, 0.05, 0.28, 1.05, 1.4, 0.82); h(1.1, 0, -0.05, 0.19, 1.05, 1.3, 0.85); h(1.3, 0, -0.13, 0.11, 1.1, 1.0, 1.0)
        for s in (1, -1): h(0.4, 0.3 * s, 0.06, 0.17, 0.8, 2.4, 0.6); h(0.62, 0.36 * s, 0.2, 0.17, 1.0, 1.7, 0.6, neg=True); h(-0.1, 0.33 * s, -0.2, 0.27, 0.8, 1.2, 1.1)
        for f, r in ((0.05, 0.27), (0.4, 0.21), (0.72, 0.17), (1.0, 0.14)): h(f, 0, -0.27 - g * (0.2 + f), r, 1.2, 1.5, 0.55)
        h(0.85, 0, -0.17 - g * 0.55, 0.115 + g * 0.32, 3.0, 3.2, 0.5, neg=True)
    b.u *= HK; b.head(hd, voxel=0.036, ratio=0.09)
    K.ellipsoid(b.bits, b.hp(0.5, 0, -0.24 - g * 0.55), (0.14 * b.u, 0.4 * b.u, 0.05 * b.u), MOUTH, 'Head', rot=b.q, seg=9, rings=5, g=1)
    for s in (1, -1):
        for k in range(8):
            f = 1.28 - 0.13 * k; big = 0.24 if k in (1, 2) else 0.17; x = 0.08 + 0.032 * k
            b.tg(b.hp(f, x * s * 1.05, -0.12), -b.up + X * s * 0.12, big, 0.045, TOOTH, g0=0.4, sides=4, rings=3); b.tg(b.hp(f - 0.1, x * s * 0.95, -0.22 - g * (0.2 + f)), b.up + X * s * 0.12, big * 0.9, 0.042, TOOTH, g0=0.4, sides=4, rings=3)
        for k in range(8):       # the beard: bristles down both sides of the jaw
            b.tg(b.hp(1.0 - 0.17 * k, (0.08 + 0.028 * k) * s, -0.34 - g * (0.95 - 0.13 * k)), -b.up * 0.8 - b.hf * 0.8 + X * s * 0.2, 0.42 + 0.06 * (k % 3), 0.17, FUR, part=b.hair, flat=0.45, sides=5, rings=4)
    b.u /= HK
    for k in range(8):       # and on down the throat to the chest
        for s in (1, -1):
            y = -1.8 + 0.13 * k; c = K.hit(b.bt, V((0.12 * s, y, -1)), V((0, 0, 1)))[0]; c and b.tg(c + V((0, 0, 0.06)), (0.15 * s, 0.35, -1), 0.6 + 0.15 * (k % 2), 0.2, FUR, b.near(c), b.hair, flat=0.45, sides=5, rings=4)
    for s in (1, -1):        # the horns: out of the shoulders on roots of bone, round and forward past the head like a bull's
        a = V((0.4 * s, -1.02, 1.3)); b.path(curve([a, a + V((0.36 * s, -0.1, 0.2)), a + V((0.72 * s, -0.5, 0.27)), a + V((0.88 * s, -1.05, 0.22)), a + V((0.86 * s, -1.72, 0.2))], 12), [0.42 * q for q in (0.9, 0.98, 0.97, 0.89, 0.82, 0.74, 0.65, 0.55, 0.44, 0.32, 0.18, 0.02)], HORN, 'Torso3', sides=9, flat=0.85)
        for k in range(4): q = -0.6 + 0.45 * k; d = V((s, 0, 0)); c = K.hit(b.bt, V((0, -1.05 + 0.2 * math.sin(q), 1.32 - 0.1 * math.cos(q))) + d * 3, -d)[0]; c and b.tg(c + V((0.0, 0, 0.12)), (0.35 * s, 0.75 * math.sin(q), -1), 0.72, 0.13, HORN, 'Torso3', flat=0.5, sides=5, rings=5, g0=0.05, g1=0.4, bend=V((-0.6 * s, 0, -1)), bendk=0.9)
    # the mane: long quills, thick from the brow over the neck and shoulders, short along the back and tail
    pf = lambda t: 0.55 + 0.75 * t - 1.3 * t ** 3
    for k in range(6):
        for x in (-0.24, -0.08, 0.08, 0.24): b.tg(b.hp(0.32 - 0.13 * k, (x + 0.04 * (k % 2)) * (1 + 0.1 * k) * HK, 0.36 + 0.02 * k - 0.3 * abs(x)), b.up * 0.62 - b.hf * 1.05 + X * x * 1.7, 1.15 + 0.2 * k, 0.16, SPIKE, sides=4, rings=5, flat=0.7, profile=pf, bend=b.up, bendk=0.2)
    for k in range(9):
        y = -1.72 + 0.15 * k; L = 1.85 * (1 - 0.05 * abs(k - 3)) * (1 if k < 7 else 0.8)
        for x in ((0.0, 0.2, 0.4) if k % 2 else (0.1, 0.31, 0.46)):
            for s in ((1, -1) if x else (1,)): c = b.top(y, x * s); c and b.tg(c - V((0, 0, 0.08)), (1.1 * x * s, 0.95 - 0.02 * k, 0.95), L * (1 - 0.45 * x) * R.uniform(0.9, 1.1), 0.165, SPIKE, b.near(c), sides=4, rings=5, flat=0.7, profile=pf, bend=V((0, 0.5, 0.6)), bendk=0.25)
    for k in range(7):
        for x in ((0, ) if k % 2 else (0.12, -0.12)): c = b.top(-0.3 + 0.17 * k, x); c and b.tg(c - V((0, 0, 0.05)), (x, 1, 0.65), 0.75 - 0.03 * k, 0.1, SPIKE, b.near(c), sides=4, rings=4, flat=0.6, g1=0.45)
    P, T = b.tail(0.24, prof=lambda t: 1 - 0.85 * t)
    for i in range(1, 12):
        for s in (1, -1): b.tg(P[i], (0.4 * s, 1, 0.5), 0.6 - 0.01 * i, 0.09, SPIKE, T[min(len(T) - 1, i * len(T) // 12)], sides=4, rings=4, flat=0.6, g1=0.45)
    for k_, f in b.foot.items():       # one great claw a foot, out of a dark shaggy shank
        bone = ('FrontLowerLeg.' if 'Front' in k_ else 'BackLowerLeg.') + k_[-1]; big = 1.0 if 'Front' in k_ else 0.85
        b.tg((f.x, f.y + 0.05, 0.17), (0.12 * (1 if f.x > 0 else -1), -1, -0.02), 1.12 * big, 0.31 * big, NAIL, bone, sides=8, rings=6, flat=0.85, profile=lambda t: 0.75 + 0.75 * t - 1.5 * t ** 2.4, bend=V((0, 0, -1)), bendk=0.25)
        for q in range(8): a = math.tau * (q + 0.5) / 8; d = V((math.sin(a), math.cos(a), 0)); b.tg(V((f.x, f.y - 0.02, 0.5)) + d * 0.07, d * 0.5 + V((0, 0.1, -1)), 0.62 if d.y > -0.5 else 0.42, 0.16, FUR, bone, b.hair, flat=0.5, sides=5, rings=4)
    for s in (1, -1):        # the feelers: up behind the mane and over it, each opening in a blue cup into five red blades
        c = b.top(-0.5, 0.24 * s) - V((0, 0, 0.12)); Q = curve([c, c + V((0.14 * s, 0.24, 0.45)), c + V((0.32 * s, 0.24, 1.0)), c + V((0.46 * s, -0.08, 1.42)), c + V((0.56 * s, -0.55, 1.42))], 13); b.path(Q, [0.215 - 0.007 * i for i in range(10)] + [0.16, 0.2, 0.24], PLATE, 'Torso3', sides=8)
        d = (Q[-1] - Q[-3]).normalized(); a, w = K.frame(d)
        for q in range(5): t = math.tau * (q + 0.5) / 5; e = a * math.cos(t) + w * math.sin(t); b.tg(Q[-1] + e * 0.06 - d * 0.1, d * 0.9 + e * 0.8, 1.3, 0.34, FIN, 'Torso3', flat=0.3, sides=6, rings=6, bend=d, bendk=0.2, profile=lambda t: 0.4 + 1.9 * t - 2.3 * t ** 1.9)
    H_ = ((104, 22, 14), (186, 54, 26), (228, 96, 48)); D = ((16, 26, 38), (40, 62, 82), (84, 114, 134)); F_ = ((24, 12, 14), (58, 30, 28), (104, 62, 50)); B_ = ((96, 86, 90), (164, 154, 146), (214, 206, 192))
    def paint(p):
        f, u = local(p, b); f, u = f / HK, u / HK; n = p.noise(4.5, 3, 6); e, tone = cells(p.pos, 4.6)
        skin = hides(p, H_, 3.0) * (0.86 + 0.28 * tone); vein = ss(0.1, 0.03, e) * (0.35 + 0.65 * ss(0.3, 0.6, n)); skin = mix(skin, rgb(246, 176, 142) * (0.35 + 0.65 * p.occ), vein * 0.8)
        c = mix(skin, rgb(70, 18, 18) * p.occ, ss(-0.2, -0.8, p.up) * ss(0.5, 0.7, p.z) * 0.6); c = mix(c, furs(p, F_, 6.0, 20), ss(0.66, 0.4, p.z + (n - 0.5) * 0.25))
        edge = u + 0.1 * ss(0.3, 0.9, f) + 0.24 * (n - 0.5) + 0.04 * np.sin(f * 22); mask = ss(-0.06, 0.0, edge) * ss(-0.22, -0.08, f + 0.4 * (n - 0.5)); hc = mix(skin, furs(p, F_, 6.0, 20), ss(-0.34 - 0.42 * 0.2, -0.5, u + 0.42 * f) * 0.8); hc = mix(hc, hides(p, B_, 3.0), mask); crack = ss(0.05, 0.015, cells(p.pos, 5.5, 9)[0]) * ss(0.5, 0.65, n)
        hc = mix(hc, rgb(116, 100, 100), mask * crack * 0.8); hc = mix(hc, rgb(62, 44, 50) * p.occ, mask * np.clip(1.5 * np.exp(-(((f - 0.6) / 0.24) ** 2 + ((u - 0.18 + 0.25 * (f - 0.6)) / 0.085) ** 2)), 0, 1) * ss(0.12, 0.24, p.ax) * 0.85); hc = mix(hc, rgb(150, 132, 126) * p.occ, mask * ss(0.05, -0.12, u) * 0.6)      # (hollows where eyes would be, and none in them)
        hc = mix(hc, rgb(70, 8, 14), gum(p, f, u, 1.0, g) * 0.97)
        band = ss(0.8, 0.95, np.sin(p.g * 38)) * ss(0.2, 0.3, p.g); fe = mix(hides(p, D), rgb(206, 158, 52) * p.occ, band)
        qb = np.maximum(ss(0.025, 0.012, np.abs(p.g - 0.5)), ss(0.025, 0.012, np.abs(p.g - 0.6))) * ss(0.45, 0.55, p.noise(2.0, 2, 3)); qu = mix(horns(p, D), rgb(214, 164, 54), qb * 0.95)
        fin = mix(rgb(60, 16, 18) * one(p), rgb(178, 44, 28), ss(0.02, 0.4, p.g)); fin = mix(fin, rgb(64, 20, 24), ss(0.6, 1.0, p.g) * 0.7) * (0.8 + 0.35 * n) * p.occ
        return p.layer(c, ((HEAD, hc), (SKIN, mix(skin, horns(p, D), ss(0.6, 0.95, p.g))), (SPIKE, qu), (PLATE, fe), (FIN, fin), (FUR, locks(p, F_)), (HORN, horns(p, ((112, 92, 88), (204, 194, 182), (246, 240, 226)), 0)), (MOUTH, rgb(132, 22, 26) * one(p)), (TOOTH, horns(p, ((186, 160, 112), (240, 230, 200), (255, 252, 240)))), (NAIL, horns(p, ((124, 112, 108), (206, 198, 190), (246, 242, 234))))))
    b.ease(0.5, ('Attack',)); b.paint(paint, glow=(), strength=0.4)


if __name__ == '__main__': OB.SRC, OB.OUT = sys.argv[1], os.path.abspath(sys.argv[2]); FORMS[sys.argv[3]]()
