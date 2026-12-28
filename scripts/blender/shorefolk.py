# The kinds of mob nobody had checked for (Steve 2026-12-28): what WoW has in its waters and along its shores that ours had no body for.
# Each on a rig of its own (outfliers.py's `Own`): a smooth body, what grows on it, one painted atlas, five keyed clips (Idle, Run, Bite, Hit, Death):
#
#   frenzy       a deep-bodied fish, all underbite and teeth: a tall fin curling back from its brow, a fan of a tail set with spines, two fins like
#                arms that end in claws.
#   shark        a great white: blunt snout, white below, the tail's upper blade the longer.
#   hammerhead   the same body under a wide, flat hammer of a head, an eye at each end.
#   lionseal     a sea lion that is half lion: a great pointed mane, a long blunt face with fangs, two clawed flippers for forelegs, a tail behind.
#   eel          a long finned swimmer with a dragon's narrow head: a sail down its back, a fan at the end of it.
#   beholder     a floating head: one great eye among four small, a grin of long teeth, a crest of plates, tentacles hanging beneath.
#   tuskarr      a walrus-man: a barrel of a body on short legs, long arms, two tusks out of a pale moustache, hide gauntlets, a bone knife.
#
#   python scripts/blender/shorefolk.py <unused> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, questfall-models.)
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outfliers as F, northkit as N, elemkit as K
from outfliers import (Own, SIDES, S, X_, Y_, Z_, V, SKIN, EYE, HEAD, FUR, HORN, WING, WING2, GLOW, SPIKE, TOOTH, MOUTH, LEG, SHELL, curve, line, merge, mix, one, pose, rad, rgb, rot, rt, sm, ss)
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f


def swims(o, tail, fins=(), jaw='jaw', sway=11, fall=0.0, bob=0.03, lie=78):
    """The five clips of a fish: the wave runs back from the hips down `tail`, side to side; `fins` paddle; dead, it rolls on its side."""
    def wave(a, t, k=1): return {b: ([rt(Z_, a * (0.55 + 0.6 * i) * S(t, k, -0.13 * i))], None) for i, b in enumerate(tail)}
    def paddle(a, t, k=1, off=0): return {f'{b}.{x}': ([rt(Y_, -s * (a * S(t, k, 0.15 * i) + off))], None) for i, b in enumerate(fins) for s, x in SIDES}
    J = lambda a: {jaw: ([rt(X_, a)], None)} if jaw else {}
    H = lambda r, p=None: {'hips': (r, p)}
    idle = lambda t: merge(wave(sway, t), paddle(9, t, 2), J(5 + 4 * S(t)), H([rt(Z_, 2.5 * S(t, 1, 0.3))], (0, 0, bob * S(t, 1, 0.2))))
    run = lambda t: merge(wave(sway * 1.9, t), paddle(7, t, 1, -8), J(7), H([rt(Z_, 6 * S(t, 1, 0.35)), rt(X_, 3)], (0, 0, bob * S(t))))
    def bite(t):
        w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36))
        return merge(wave(sway * (1 + w), t, 2), paddle(6, t, 1, 22 * w - 14 * h), J(36 * sm(t / 0.4) * (1 - sm((t - 0.5) / 0.06)) + 3), H([rt(X_, -15 * w + 9 * h)], (0, 0.22 * w - 0.6 * h, 0.12 * w)))
    def hit(t): e = math.sin(math.pi * sm(t)); return merge(wave(sway + 16 * e, t), paddle(4, t, 1, 20 * e), J(20 * e), H([rt(Z_, 14 * e), rt(Y_, 12 * e)], (0, 0.18 * e, 0)))
    def death(t): k = sm(t / 0.7) ** 1.3; return merge(wave(sway * 1.6 * (1 - k), t, 3), paddle(12 * (1 - k), t, 3, -10 * k), J(24 * k), H([rt(Y_, lie * k)], (0, 0, 0.12 * math.sin(math.pi * k) - fall * k)))
    o.clips(idle, run, bite, hit, death)


def larger(o, bones, at, k):
    """All that hangs on `bones` grown `k` times about `at`."""
    at = V(at); names = {o.body.vertex_groups[b].index for b in bones if b in o.body.vertex_groups}
    for v in o.body.data.vertices: w = sum(g.weight for g in v.groups if g.group in names); v.co = at + (v.co - at) * (1 + (k - 1) * w)
    for i, q in enumerate(o.bits.verts): b = o.bits.bone[i]; w = (b in bones) if isinstance(b, str) else sum(x for n, x in (b.items() if isinstance(b, dict) else b) if n in bones); o.bits.verts[i] = tuple(at + (V(q) - at) * (1 + (k - 1) * w))
def teeth(o, n, w0, y0, y1, zu, zl, L, r=0.03, jaw='jaw', gape=0.0):
    """Two rows down either side of a mouth that narrows from w0 at y0 (its corners) to its front at y1."""
    for s, x in SIDES:
        for k in range(n):
            t = (k + 0.5) / n; a = t * math.pi / 2; px = w0 * math.cos(a) * s; py = y0 + (y1 - y0) * math.sin(a); l = L * (0.75 + 0.45 * ((k * 7) % 3) / 2)
            o.tg((px, py, zu), (0.08 * s, -0.12, -1), l, r, TOOTH, 'head', rings=4, sides=5); o.tg((px * 0.94, py + 0.03, zl - gape), (0.06 * s, -0.1, 1), l * 0.85, r * 0.9, TOOTH, jaw, rings=4, sides=5)


# A frenzy's four coats, each from its own pictures: head and jaw, back, flank, belly; a fin's root, middle and edge; its spots, its eye.
FRENZIES = dict(
    frenzy=((44, 150, 128), (20, 96, 100), (196, 142, 62), (226, 176, 92), (40, 120, 112), (196, 136, 48), (188, 74, 22), (240, 140, 40), (232, 170, 40)),      # Mudfin, Canal, Loch, Sharptooth
    frenzy_gold=((226, 190, 64), (206, 160, 44), (52, 92, 172), (92, 142, 206), (60, 96, 180), (56, 84, 190), (200, 34, 96), (120, 40, 110), (250, 220, 80)),      # Lake, Hooktooth
    frenzy_green=((104, 156, 58), (52, 112, 46), (204, 190, 74), (232, 218, 124), (84, 138, 56), (214, 178, 56), (206, 66, 26), (222, 90, 34), (240, 210, 60)),      # Sawfin
    frenzy_coral=((240, 190, 170), (104, 84, 44), (212, 72, 40), (232, 104, 66), (190, 84, 48), (148, 92, 60), (64, 34, 168), (92, 52, 170), (90, 90, 190)))      # Drakkari
def frenzied(name):
    """Long and slim behind a snapping head: a steep fin on its back drawn out into a lure, a great spined fan of a tail, broad forefins with spines at the edge."""
    T = [(0, 0.24, 0.9), (0, 0.72, 0.9), (0, 1.16, 0.92), (0, 1.7, 0.94)]
    B = [('hips', (0, 0.06, 0.9), (0, -0.35, 0.9), 'root'), ('head', (0, -0.42, 0.94), (0, -1.05, 1.0), 'hips'), ('jaw', (0, -0.55, 0.84), (0, -1.0, 0.74), 'head'), ('tail_0', T[0], T[1], 'hips'), ('tail_1', T[1], T[2], 'tail_0'), ('tail_2', T[2], T[3], 'tail_1'), ('fin.*', (0.17, -0.3, 0.74), (0.6, 0.02, 0.34), 'hips'), ('top', (0, -0.3, 1.16), (0, 0.2, 1.7), 'hips')]
    def flesh(bl, tb):
        bl((0, -0.3, 0.92), 0.27, 0.8, 1.35, 1.12); bl((0, 0.0, 0.92), 0.24, 0.76, 1.4, 1.08); tb((0, 0.18, 0.92), T[1], 0.2, 0.135, 7, sx=0.8); tb(T[1], T[2], 0.135, 0.1, 5, sx=0.72); tb(T[2], (0, 1.3, 0.92), 0.1, 0.1, 3, sx=0.5)
        tb((0, -0.5, 1.03), (0, -1.08, 1.05), 0.2, 0.105, 7, sx=0.98); bl((0, -0.62, 1.12), 0.13, 0.9, 1.6, 0.7)      # (the head runs down to a snout that turns up)
        tb((0, -0.5, 0.8), (0, -1.06, 0.76), 0.18, 0.125, 7, sx=1.04); bl((0, -1.08, 0.79), 0.115, 1.1, 0.8, 0.8); bl((0, -1.02, 0.905), 0.25, 1.05, 1.15, 0.24, neg=True)
        for s, _ in SIDES: tb((0.13 * s, -0.32, 0.78), (0.36 * s, -0.12, 0.54), 0.12, 0.085, 6, sx=0.7); bl((0.12 * s, -0.7, 1.1), 0.055, 0.8, 1.4, 0.8)
    o = Own(name, B, flesh, ratio=0.13, voxel=0.018, bias={'jaw': 1.4}); tg = o.tg
    teeth(o, 6, 0.125, -0.78, -1.12, 0.965, 0.84, 0.125, 0.026); o.ball((0, -0.84, 0.9), (0.12, 0.2, 0.05), MOUTH, 'head', g=0.4)
    # the back's fin: broad at its foot, swept to a point that runs out in a short whip and a leaf; a smaller one with a spike behind it
    o.sheet(line((0, -0.44, 1.12), (0, -0.18, 1.52), (0, 0.24, 1.74)), line((0, 0.36, 1.08), (0, 0.24, 1.38), (0, 0.3, 1.72)), 10, 5, WING, ['top'], th=0.022, up=(1, 0, 0), scallop=0.14, ribs=3, name='brow')
    o.path(curve([(0, 0.22, 1.72), (0, 0.44, 1.82), (0, 0.62, 1.8)], 5), [0.034, 0.028, 0.024, 0.02, 0.014], WING, 'top', sides=6, flat=0.8); o.sheet(line((0, 0.56, 1.81), (0, 0.72, 1.87), (0, 0.92, 1.8)), line((0, 0.56, 1.79), (0, 0.72, 1.74), (0, 0.92, 1.79)), 6, 3, WING2, ['top'], th=0.02, up=(1, 0, 0), name='leaf')
    o.sheet(line((0, 0.34, 1.06), (0, 0.5, 1.22), (0, 0.72, 1.24)), line((0, 0.76, 1.0), (0, 0.74, 1.1), (0, 0.76, 1.22)), 7, 3, WING, ['tail_0'], th=0.016, up=(1, 0, 0), scallop=0.2, ribs=2, name='back'); tg((0, 0.4, 1.2), (0, 0.95, 0.5), 0.34, 0.03, SPIKE, 'tail_0', sides=5, rings=5)
    # under the belly, a hanging fin with spines to its edge
    o.sheet(line((0, -0.5, 0.7), (0, -0.4, 0.42), (0, -0.05, 0.3)), line((0, 0.4, 0.76), (0, 0.36, 0.56), (0, 0.24, 0.36)), 9, 5, WING2, ['hips'], th=0.018, up=(1, 0, 0), scallop=0.25, ribs=4, name='keel'); [tg((0, -0.36 + 0.17 * k, 0.5 - 0.02 * k), (0, 0.15 + 0.2 * k, -1), 0.34, 0.024, SPIKE, 'hips', sides=5, rings=5) for k in range(4)]
    # the tail: a round fan of skin, nine spines standing well past its edge
    A = [rad(a) for a in (112, 86, 60, 34, 6, -22, -50, -78, -106)]; c = V((0, 1.2, 0.92)); P = lambda a, r: c + V((0, math.cos(a), math.sin(a))) * r
    o.sheet(lambda t: P(A[0] + (A[-1] - A[0]) * t, 0.06), lambda t: P(A[0] + (A[-1] - A[0]) * t, 0.66 - 0.12 * abs(2 * t - 1) ** 2), 28, 6, WING2, ['tail_2'], th=0.022, up=(1, 0, 0), scallop=0.16, ribs=8, name='fan')
    for i, a in enumerate(A): r = 0.66 - 0.12 * abs(i / 4 - 1) ** 2; tg(P(a, r * 0.62), (0, math.cos(a), math.sin(a)), r * 0.62, 0.026, SPIKE, 'tail_2', sides=5, rings=5, profile=lambda t: (1 - t) ** 0.7)
    for s, x in SIDES:      # the forefins: a fleshy arm opening into a broad paddle, four spines at its edge
        o.sheet(line((0.24 * s, -0.36, 0.7), (0.48 * s, -0.3, 0.46), (0.74 * s, -0.12, 0.2)), line((0.22 * s, 0.02, 0.66), (0.44 * s, 0.2, 0.48), (0.7 * s, 0.26, 0.2)), 10, 6, WING, [f'fin.{x}'], th=0.05, up=(0.6 * s, 0, 0.8), soft=0.3, name='paddle' + x)
        for k in range(4): t = k / 3; tg(V((0.68 * s, -0.12 + 0.37 * t, 0.25)), (0.55 * s, -0.35 + 0.95 * t, -0.75), 0.27, 0.026, SPIKE, f'fin.{x}', rings=4, sides=5)
        for k in range(3): o.sheet(line((0.15 * s, -0.5, 1.08 - 0.14 * k), (0.23 * s, -0.4, 1.1 - 0.15 * k), (0.28 * s, -0.24, 1.08 - 0.16 * k)), line((0.15 * s, -0.5, 0.96 - 0.14 * k), (0.22 * s, -0.4, 0.96 - 0.15 * k), (0.28 * s, -0.25, 1.05 - 0.16 * k)), 4, 2, HORN, ['hips'], th=0.02, up=(s, 0, 0), name=f'ruff{k}{x}')
        for k in range(4): o.ball((0.165 * s, -0.12 + 0.17 * k, 1.04 - 0.01 * k), (0.018, 0.035, 0.026), HORN, 'hips', g=0.5, seg=8, rings=5)
    o.eyes(0.115, -0.76, 1.1, (0.032, 0.05, 0.046))
    for s, _ in SIDES: q = V((0.8 * s, -0.6, 0.1)).normalized(); at = K.hit(o.bt, V((0.115 * s, -0.76, 1.1)) + q * 0.6, -q)[0]; o.ball(at + q * 0.03, (0.012, 0.022, 0.03), LEG, 'head', rot(Z_, 0.6 * s), 0, 8, 5)
    hd_, bk_, fl_, be_, f0, f1, f2, sp_, ey_ = (rgb(*c_) for c_ in FRENZIES[name])
    def paint(p):
        q = p.noise(4.0); n6 = p.noise(6.0); lift = lambda c_, k: c_ * (1 + k * (n6[..., None] - 0.5) if n6.ndim == 1 and np.ndim(c_) > 1 else 1 + k * (n6 - 0.5))
        sk = mix(fl_ * one(p), be_, ss(0.92, 0.74, p.z)); sk = mix(sk, fl_ * 0.72, ss(0.3, 0.75, q) * 0.45); sk = mix(sk, mix(bk_ * 0.75, bk_ * 1.25, q), ss(0.96, 1.06, p.z + 0.09 * (p.noise(5.0) - 0.5) + 0.05 * ss(0.2, 0.9, p.y)))
        hd = ss(-0.4, -0.56, p.y + 0.1 * (p.z - 0.95)); sk = mix(sk, mix(hd_ * 0.82, hd_ * 1.15, ss(0.85, 1.1, p.z)), hd); sk = mix(sk, mix(hd_, rgb(250, 246, 236), 0.45), hd * ss(0.86, 0.78, p.z) * 0.8)
        sc = 0.5 + 0.5 * np.sin(p.y * 40 + 3.1 * np.floor(p.z * 20)) * np.sin(p.z * 60); sk = sk * (0.88 + 0.16 * sc * ss(-0.5, -0.3, p.y)) * (0.55 + 0.45 * p.occ)
        rib = 0.92 + 0.1 * np.sin(p.y * 46 + p.z * 22); fin = mix(mix(f0 * one(p), f1, ss(0.1, 0.5, p.g)), f2, ss(0.62, 0.95, p.g)) * rib * (0.62 + 0.38 * p.occ); fan = mix(mix(f0 * one(p), f1, ss(0.05, 0.4, p.g)), f2, ss(0.5, 0.85, p.g)) * rib * (0.62 + 0.38 * p.occ)
        return p.layer(sk, ((WING, fin), (WING2, fan), (SPIKE, mix(mix(f1, rgb(230, 226, 200), 0.6) * one(p), rgb(246, 244, 226), p.g)), (TOOTH, p.horn(rgb(206, 170, 100), rgb(250, 232, 180), rgb(255, 252, 240))), (MOUTH, rgb(120, 22, 26) * one(p)), (LEG, rgb(20, 16, 14) * one(p)), (HORN, sp_ * one(p) * (0.7 + 0.3 * p.occ)), (EYE, ey_ * one(p))))
    o.paint(paint, strength=0.2); swims(o, ['tail_0', 'tail_1', 'tail_2'], ['fin'], sway=11, fall=0.5)
for _n in FRENZIES: FORMS[_n] = (lambda n: lambda: frenzied(n))(_n)


def sharkly(name, hammer):
    T = [(0, 0.5, 0.92), (0, 1.0, 0.94), (0, 1.5, 0.96), (0, 1.95, 0.98)]
    B = [('hips', (0, 0.2, 0.9), (0, -0.4, 0.9), 'root'), ('head', (0, -0.6, 0.94), (0, -1.4, 0.98), 'hips'), ('jaw', (0, -0.7, 0.8), (0, -1.15, 0.74), 'head'), ('tail_0', T[0], T[1], 'hips'), ('tail_1', T[1], T[2], 'tail_0'), ('tail_2', T[2], T[3], 'tail_1'), ('fin.*', (0.28, -0.3, 0.76), (0.95, 0.12, 0.42), 'hips')]
    def flesh(bl, tb):
        tb((0, -0.6, 0.94), (0, 0.0, 0.92), 0.36, 0.42, 6, sx=0.95); tb((0, 0.0, 0.92), T[0], 0.42, 0.34, 6, sx=0.92); tb(T[0], T[1], 0.34, 0.2, 6, sx=0.9); tb(T[1], T[2], 0.2, 0.11, 6, sx=0.95); tb(T[2], (0, 1.62, 0.98), 0.11, 0.1, 3)
        tb((0, -0.6, 1.02), (0, -1.18, 1.08), 0.33, 0.21, 7, sx=1.05); tb((0, -1.2, 1.08), (0, -1.58, 1.08), 0.19, 0.075, 6, sx=1.05); tb((0, -0.55, 0.74), (0, -1.04, 0.72), 0.27, 0.16, 6, sx=1.12); bl((0, -1.12, 0.9), 0.36, 1.0, 1.15, 0.26, neg=True)
        if hammer:
            for s, _ in SIDES: tb((0, -1.12, 1.06), (0.88 * s, -0.98, 1.05), 0.17, 0.105, 12); bl((0.9 * s, -0.96, 1.05), 0.12, 0.8, 1.25, 0.85)
    o = Own(name, B, flesh, ratio=0.12, voxel=0.024, bias={'jaw': 1.4}); tg = o.tg
    teeth(o, 8, 0.23, -0.84, -1.2, 0.965, 0.81, 0.115, 0.03); o.ball((0, -0.88, 0.89), (0.24, 0.26, 0.075), MOUTH, 'head', g=0.4)
    fin = lambda nm, a, b, bones, th=0.045, up=(1, 0, 0), pid=WING: o.sheet(line(*a), line(*b), 9, 5, pid, bones, th=th, up=up, name=nm)
    fin('dorsal', [(0, -0.28, 1.26), (0, 0.08, 1.72), (0, 0.52, 2.06)], [(0, 0.42, 1.24), (0, 0.38, 1.56), (0, 0.53, 2.05)], ['hips'], 0.034)
    fin('second', [(0, 0.92, 1.1), (0, 1.02, 1.22), (0, 1.14, 1.28)], [(0, 1.14, 1.08), (0, 1.12, 1.16), (0, 1.17, 1.27)], ['tail_0'], 0.02); fin('vent', [(0, 0.86, 0.74), (0, 0.96, 0.6), (0, 1.1, 0.52)], [(0, 1.1, 0.8), (0, 1.09, 0.68), (0, 1.13, 0.53)], ['tail_0'], 0.02)
    fin('upper', [(0, 1.46, 1.02), (0, 1.76, 1.42), (0, 2.32, 2.0)], [(0, 1.74, 0.96), (0, 1.94, 1.32), (0, 2.33, 1.99)], ['tail_2'], 0.026); fin('lower', [(0, 1.48, 0.94), (0, 1.66, 0.7), (0, 1.98, 0.36)], [(0, 1.74, 0.98), (0, 1.82, 0.74), (0, 1.99, 0.37)], ['tail_2'], 0.024)
    for s, x in SIDES:
        fin('pec' + x, [(0.3 * s, -0.42, 0.78), (0.7 * s, -0.16, 0.56), (1.22 * s, 0.44, 0.3)], [(0.3 * s, 0.06, 0.74), (0.62 * s, 0.18, 0.56), (1.22 * s, 0.45, 0.3)], [f'fin.{x}'], 0.03, (0, 0, 1)); fin('pelvic' + x, [(0.18 * s, 0.6, 0.72), (0.3 * s, 0.76, 0.6), (0.4 * s, 0.94, 0.5)], [(0.16 * s, 0.86, 0.76), (0.27 * s, 0.93, 0.62), (0.4 * s, 0.98, 0.5)], ['tail_0'], 0.018, (0, 0, 1))
        if hammer: o.ball((0.985 * s, -0.98, 1.06), (0.035, 0.06, 0.055), EYE, 'head', g=1, seg=10, rings=6)
        else: o.eyes(0.2, -1.06, 1.13, (0.04, 0.052, 0.05)) if s > 0 else None
        tg((0.075 * s, -1.42, 1.05), (0.3 * s, -0.5, -0.2), 0.045, 0.018, MOUTH, 'head', rings=3)      # (the nostrils)
        for k in range(4): tg(V((0.335 * s, -0.5 + 0.085 * k, 1.04)), (0.12 * s, 0.25, -1), 0.24, 0.016, MOUTH, 'hips', flat=0.5, rings=4)      # (the gills)
    top, low = (((62, 44, 58), (138, 100, 122)) if hammer else ((44, 50, 58), (92, 100, 108))), ((206, 196, 192), (250, 244, 238))
    def paint(p):
        q = p.noise(3.0); back = mix(rgb(*top[0]), rgb(*top[1]), ss(0.2, 0.85, q) * 0.7 + 0.3 * ss(1.0, 1.35, p.z)); belly = mix(rgb(*low[0]), rgb(*low[1]), ss(0.2, 0.8, q)); edge = 0.88 + 0.05 * np.sin(p.y * 9) + 0.05 * (q - 0.5) + 0.1 * ss(-0.7, -1.1, p.y)
        sk = mix(belly, back, ss(edge - 0.03, edge + 0.05, p.z)); sk = mix(sk, rgb(168, 112, 112), ss(0.13, 0.05, np.abs(p.z - 0.89)) * ss(-0.72, -0.86, p.y) * 0.6); sk = sk * (0.5 + 0.5 * p.occ)
        f = mix(rgb(*top[0]), rgb(*top[1]), 0.55 * (1 - p.g) + 0.25 * q) * (0.6 + 0.4 * p.occ); f = mix(f, rgb(*low[1]) * 0.9, ss(-0.3, -0.7, p.up) * ss(0.75, 0.6, p.z) * 0.85)
        return p.layer(sk, ((WING, f), (TOOTH, p.horn(rgb(214, 206, 190), rgb(252, 248, 238), rgb(255, 255, 250))), (MOUTH, rgb(74, 18, 24) * one(p)), (EYE, rgb(222, 206, 70) * one(p) if hammer else rgb(14, 14, 18) * one(p) + rgb(90, 90, 100) * ss(0.8, 1.0, p.up))))
    o.paint(paint, glow=()); swims(o, ['tail_0', 'tail_1', 'tail_2'], ['fin'], sway=10, fall=0.5)
@form
def shark(): sharkly('shark', True)      # (Ravenous Jaws, hammer-headed: the only sharks near enough a shore to meet)
@form
def greyshark(): sharkly('greyshark', False)      # (the plain one, for when there's a sea to put it in)


# Its two coats: back, mark, belly; fins' root and edge; spines, eye.
EELS = dict(eel=((62, 62, 196), (28, 26, 104), (232, 140, 220), (220, 40, 80), (255, 168, 214), (150, 110, 240), (255, 90, 60)), eel_shimmer=((38, 116, 80), (16, 62, 50), (150, 206, 170), (70, 160, 220), (226, 250, 255), (190, 236, 244), (80, 220, 255)))
def eely(name):
    """A sea serpent as thick as a man, finned from its head to its tail's tip above and below, a tall fan of webbed spines behind a dragon's long jaws."""
    T = [(0, 0.2, 0.72), (0, 0.75, 0.7), (0, 1.3, 0.72), (0, 1.85, 0.76), (0, 2.45, 0.8)]
    B = [('hips', (0, 0.0, 0.74), (0, -0.4, 0.78), 'root'), ('neck', (0, -0.4, 0.78), (0, -0.9, 0.88), 'hips'), ('head', (0, -0.9, 0.88), (0, -1.6, 0.84), 'neck'), ('jaw', (0, -1.0, 0.78), (0, -1.55, 0.68), 'head')] + [(f'tail_{i}', T[i], T[i + 1], f'tail_{i - 1}' if i else 'hips') for i in range(4)] + [('fin.*', (0.2, -0.5, 0.74), (0.7, 0.05, 0.6), 'neck')]
    def flesh(bl, tb):
        tb((0, -0.9, 0.9), (0, -0.4, 0.78), 0.2, 0.27, 6, sx=0.92); tb((0, -0.4, 0.78), T[1], 0.27, 0.27, 8, sx=0.86); tb(T[1], T[2], 0.27, 0.23, 7, sx=0.82); tb(T[2], T[3], 0.23, 0.16, 7, sx=0.76); tb(T[3], T[4], 0.16, 0.05, 7, sx=0.66)
        bl((0, -1.0, 0.95), 0.2, 0.95, 1.2, 0.85); tb((0, -1.05, 0.93), (0, -1.66, 0.86), 0.155, 0.085, 8, sx=1.02); tb((0, -1.0, 0.76), (0, -1.6, 0.68), 0.125, 0.07, 7, sx=1.1); bl((0, -1.68, 0.89), 0.08, 1.0, 0.8, 0.9)
        for s, _ in SIDES: bl((0.105 * s, -1.1, 1.05), 0.07, 0.9, 1.8, 0.65)
    o = Own(name, B, flesh, ratio=0.13, voxel=0.019, bias={'jaw': 1.4}); tg = o.tg
    teeth(o, 7, 0.125, -1.12, -1.68, 0.82, 0.74, 0.085, 0.018); o.ball((0, -1.25, 0.8), (0.1, 0.24, 0.035), MOUTH, 'jaw', g=0.3)
    W = lambda nm, a, b, bones, n, k=6: o.sheet(line(*a), line(*b), n, 4, WING, bones, th=0.018, up=(1, 0, 0), scallop=0.3, ribs=k, soft=0.3, split=0.5, name=nm)
    # the ridge's fin: a high crest behind the head falling to one height all down the back and round the tail, and its like beneath
    W('crest', [(0, -0.86, 1.06), (0, -0.5, 1.5), (0, 0.0, 1.5), (0, 0.42, 1.1)], [(0, -0.72, 1.0), (0, -0.35, 1.0), (0, 0.1, 0.96), (0, 0.44, 0.93)], ['neck', 'hips'], 16); W('ridge', [(0, 0.36, 1.06), (0, 0.95, 1.2), (0, 1.75, 1.18), (0, 2.75, 1.12)], [(0, 0.36, 0.9), (0, 0.95, 0.9), (0, 1.75, 0.86), (0, 2.45, 0.8)], ['tail_0', 'tail_1', 'tail_2', 'tail_3'], 22, 9)
    W('under', [(0, 0.5, 0.36), (0, 1.1, 0.3), (0, 1.85, 0.36), (0, 2.75, 0.5)], [(0, 0.5, 0.5), (0, 1.1, 0.54), (0, 1.85, 0.62), (0, 2.45, 0.78)], ['tail_0', 'tail_1', 'tail_2', 'tail_3'], 22, 8); o.sheet(line((0, 2.35, 0.86), (0, 2.62, 1.06), (0, 2.95, 0.98)), line((0, 2.35, 0.74), (0, 2.62, 0.56), (0, 2.95, 0.64)), 8, 5, WING2, ['tail_3'], th=0.018, up=(1, 0, 0), scallop=0.2, ribs=4, name='tip')
    for k in range(7): t = k / 6; tg((0, -0.74 + 1.05 * t, 0.98), (0, 0.35 + 0.35 * t, 1), 0.5 * math.sin(math.pi * (0.25 + 0.62 * t)) + 0.12, 0.026, SPIKE, 'neck' if t < 0.35 else 'hips', rings=5, sides=5)
    for k in range(8):
        t = k / 7; b = f'tail_{min(3, int(t * 4))}'; tg((0, 0.5 + 1.95 * t, 0.9 - 0.06 * t), (0, 0.9, 0.75), 0.42, 0.02, SPIKE, b, rings=4, sides=5); tg((0, 0.6 + 1.85 * t, 0.52 + 0.2 * t), (0, 0.9, -0.7), 0.36, 0.02, SPIKE, b, rings=4, sides=5)
    for s, x in SIDES:
        o.sheet(line((0.18 * s, -0.66, 0.8), (0.56 * s, -0.36, 0.78), (0.96 * s, 0.3, 0.66)), line((0.2 * s, -0.12, 0.72), (0.42 * s, 0.1, 0.68), (0.72 * s, 0.4, 0.62)), 10, 5, WING, [f'fin.{x}'], th=0.018, scallop=0.3, ribs=4, name='side' + x); [tg((0.2 * s, -0.6 + 0.14 * k, 0.79 - 0.015 * k), (0.8 * s, 0.35 + 0.35 * k, -0.08), 0.8 - 0.1 * k, 0.024, SPIKE, f'fin.{x}', rings=5, sides=5) for k in range(4)]
        # the fan either side of its head: three long spines, skin between
        F = [((0.14 * s, -0.96, 1.06), (0.42 * s, -0.42, 1.62)), ((0.17 * s, -0.94, 0.96), (0.62 * s, -0.36, 1.26)), ((0.16 * s, -0.94, 0.84), (0.6 * s, -0.34, 0.86))]
        for (a, b), (c, d) in zip(F, F[1:]): o.sheet(line(a, b), line(c, d), 6, 4, WING, ['head'], th=0.016, up=(s, 0.4, 0), scallop=0.0, name=f'fan{a[2]}{x}')
        for a, b in F: d = V(b) - V(a); tg(a, d, d.length * 1.16, 0.034, SPIKE, 'head', rings=6, sides=5)
        for k in range(2): tg((0.06 * s, -1.56 + 0.1 * k, 0.72 - 0.0 * k), (0.5 * s, -0.1 + 0.4 * k, -0.5), 0.46, 0.016, WING2, 'jaw', bend=V((0.1 * s, 1, 0.1)), bendk=1.6, rings=8, sides=5)      # (whiskers)
        tg((0.05 * s, -1.62, 0.93), (0.3 * s, -0.2, 1), 0.2, 0.03, SPIKE, 'head', bend=V((0, 1, 0)), bendk=0.8, rings=5)
    o.eyes(0.125, -1.16, 1.0, (0.036, 0.06, 0.034))
    bk_, mk_, be_, f0, f1, sp_, ey_ = (rgb(*c_) for c_ in EELS[name])
    def paint(p):
        q = p.noise(5.0); sk = mix(bk_ * 0.75 * one(p), bk_ * 1.2, ss(0.2, 0.85, q)); sc = np.abs(np.sin(p.y * 30)) * np.abs(np.sin(np.arctan2(p.x, p.z - 0.74) * 7 + 1.57 * np.floor(p.y * 30 / math.pi))); sk = mix(sk, mk_, ss(0.55, 0.15, sc) * 0.55); sk = mix(sk, be_, ss(0.66, 0.52, p.z) * ss(-1.3, -0.8, p.y) * 0.8) * (0.55 + 0.45 * p.occ); sk = mix(sk, mk_, np.exp(-(((p.ax - 0.13) / 0.06) ** 2 + ((p.z - 1.0) / 0.05) ** 2 + ((p.y + 1.16) / 0.1) ** 2)) * 0.9)
        f = mix(f0 * one(p), f1, ss(0.1, 0.85, p.g)) * (0.92 + 0.08 * np.sin(p.y * 34)) * (0.75 + 0.25 * p.occ)
        return p.layer(sk, ((WING, f), (WING2, f1 * one(p)), (SPIKE, mix(bk_ * one(p), sp_, ss(0.1, 0.7, p.g))), (TOOTH, rgb(250, 240, 220) * one(p)), (MOUTH, rgb(90, 20, 40) * one(p)), (EYE, ey_ * one(p))))
    o.paint(paint, strength=0.5); swims(o, ['tail_0', 'tail_1', 'tail_2', 'tail_3'], ['fin'], sway=10, fall=0.3, lie=60)
for _n in EELS: FORMS[_n] = (lambda n: lambda: eely(n))(_n)


@form
def lionseal():
    T = [(0, 0.45, 0.62), (0, 0.95, 0.42), (0, 1.4, 0.26), (0, 1.85, 0.16)]; A = [(0.34, -0.35, 0.78), (0.84, -0.55, 0.42), (1.12, -0.92, 0.1)]
    B = [('hips', (0, 0.3, 0.62), (0, -0.05, 0.75), 'root'), ('chest', (0, -0.05, 0.75), (0, -0.5, 1.0), 'hips'), ('head', (0, -0.55, 1.12), (0, -1.25, 1.02), 'chest'), ('jaw', (0, -0.78, 0.94), (0, -1.16, 0.7), 'head'), ('tail_0', T[0], T[1], 'hips'), ('tail_1', T[1], T[2], 'tail_0'), ('tail_2', T[2], T[3], 'tail_1'), ('arm.*', A[0], A[1], 'chest'), ('paw.*', A[1], A[2], 'arm.*')]
    def flesh(bl, tb):
        bl((0, -0.12, 0.8), 0.42, 1.0, 1.1, 1.0); bl((0, 0.25, 0.64), 0.4, 1.0, 1.15, 0.95); tb((0, 0.4, 0.58), T[1], 0.36, 0.24, 6); tb(T[1], T[2], 0.24, 0.13, 6); tb(T[2], (0, 1.55, 0.2), 0.13, 0.09, 4)
        bl((0, -0.55, 1.08), 0.33, 1.0, 0.9, 1.05); bl((0, -0.72, 1.16), 0.25, 1.0, 1.0, 0.95); tb((0, -0.78, 1.14), (0, -1.18, 1.1), 0.22, 0.185, 6, sx=0.95); bl((0, -1.26, 1.09), 0.215, 1.02, 0.85, 1.0); [bl((0.09 * s, -1.3, 1.0), 0.13, 0.9, 0.85, 1.0) for s, _ in SIDES]; [bl((0.13 * s, -0.98, 1.31), 0.075, 1.3, 0.8, 0.6) for s, _ in SIDES]      # (a long face, heavy and blunt at the nose)
        tb((0, -0.76, 0.86), (0, -1.08, 0.68), 0.18, 0.125, 5, sx=1.1); bl((0, -1.14, 0.87), 0.25, 0.95, 1.2, 0.36, neg=True)
        for s, _ in SIDES: q = [V((a[0] * s, a[1], a[2])) for a in A]; tb(q[0], q[1], 0.2, 0.155, 7); tb(q[1], q[2], 0.155, 0.13, 7, sx=1.1); bl((1.14 * s, -1.0, 0.1), 0.17, 1.15, 1.35, 0.5); bl((0.14 * s, -0.86, 1.3), 0.08, 1.2, 1.2, 0.7)
    o = Own('lionseal', B, flesh, ratio=0.115, voxel=0.024, bias={'jaw': 1.4}); tg = o.tg
    # the mane: rows of thick locks swept back off the face, a tall crest standing over the brow
    o.ball((0, -0.42, 1.2), (0.42, 0.36, 0.42), FUR, 'head', rot(X_, 0.5), 0.25, 16, 10); o.ball((0, -0.12, 0.98), (0.47, 0.42, 0.44), FUR, 'chest', rot(X_, 0.5), 0.2, 16, 10)
    for r, (y, z, w, h, L, n) in enumerate([(-0.7, 1.08, 0.33, 0.37, 0.62, 15), (-0.5, 1.06, 0.41, 0.46, 0.85, 14), (-0.24, 1.02, 0.45, 0.47, 0.95, 13), (0.04, 0.9, 0.43, 0.42, 0.8, 11)]):
        for k in range(n):
            a = math.tau * (k + 0.5 * (r % 2)) / n; u, v = math.sin(a), math.cos(a); up = max(0, v)
            tg((w * u * 0.88, y, z + h * v * 0.88), (u * (0.75 if r == 0 else 0.42), (0.55 if r == 0 else 1) - 0.3 * up, v * (0.8 if r == 0 else 0.42) + 0.35 * up - 0.16), L * (1 + 0.3 * up) * (0.85 + 0.3 * ((k * 5) % 3) / 2), 0.25, FUR, 'head' if r < 2 else 'chest', bend=V((-0.35 * u, 1, -0.35 - 0.3 * v)), bendk=1.1, sides=6, rings=6, flat=0.3, profile=lambda t: (1 - t ** 2.2) * (0.75 + 0.45 * t))
    for k in range(5): tg((0, -0.8 + 0.12 * k, 1.38 + 0.035 * k), (0, 0.18 + 0.16 * k, 1), 0.5 + 0.05 * k, 0.21, FUR, 'head', bend=V((0, 1, 0)), bendk=0.9, rings=6, flat=0.62, profile=lambda t: (1 - t ** 2) * (0.85 + 0.4 * t))
    for s, _ in SIDES:
        for k in range(4): tg((0.13 * s, -0.74 + 0.13 * k, 1.36 + 0.02 * k), (0.35 * s, 0.3 + 0.15 * k, 1), 0.42 + 0.04 * k, 0.17, FUR, 'head', bend=V((0, 1, 0)), bendk=0.9, rings=5, flat=0.6, profile=lambda t: (1 - t ** 2) * (0.85 + 0.4 * t))
    teeth(o, 5, 0.13, -0.92, -1.2, 0.97, 0.79, 0.06, 0.022)
    for s, x in SIDES:
        tg((0.12 * s, -1.14, 1.0), (0.12 * s, -0.12, -1), 0.24, 0.042, TOOTH, 'head', rings=5); tg((0.1 * s, -1.08, 0.76), (0.14 * s, -0.15, 1), 0.2, 0.034, TOOTH, 'jaw', rings=5); tg((0.085 * s, -1.36, 1.17), (0.3 * s, -0.6, 0.2), 0.05, 0.034, HORN, 'head', rings=3)
        tg((0.21 * s, -0.68, 1.32), (0.95 * s, 0.25, 0.65), 0.3, 0.085, HEAD, 'head', flat=0.4, rings=6)      # (the ears)
        for k in range(4): tg((1.14 * s + 0.1 * (k - 1.5), -1.12, 0.1), (0.2 * (k - 1.5) + 0.25 * s, -1, -0.12), 0.32, 0.06, SPIKE, f'paw.{x}', bend=V((0, 0, -1)), bendk=0.5, rings=5)
        o.sheet(line((0.03 * s, 1.42, 0.2), (0.28 * s, 1.66, 0.16), (0.52 * s, 2.06, 0.1)), line((0.0, 1.62, 0.18), (0.14 * s, 1.88, 0.14), (0.42 * s, 2.14, 0.1)), 8, 4, LEG, ['tail_2'], th=0.035, name='fluke' + x)
    o.ball((0, -0.96, 0.88), (0.13, 0.2, 0.09), MOUTH, 'head', g=0.4); o.eyes(0.16, -1.06, 1.205, (0.03, 0.062, 0.034)); [tg((0.05 * s, -1.12, 1.27), (1 * s, 0.35, 0.42), 0.24, 0.07, SKIN, 'head', flat=0.6, rings=5) for s, _ in SIDES]
    larger(o, ('head', 'jaw'), (0, -0.55, 1.0), 1.4)      # (WoW's is nearly half head)
    def paint(p):
        q = p.noise(4.0); sk = mix(rgb(74, 60, 52), rgb(150, 128, 106), ss(0.15, 0.85, q)); st = ss(0.2, 0.75, np.sin(p.y * 11 + 3.5 * p.noise(2.0))); sk = mix(sk, rgb(66, 60, 58), st * ss(0.0, 0.3, p.y) * ss(0.2, 0.6, p.up + 0.3) * 0.7); fold = ss(0.55, 0.95, np.sin((p.z + p.ax * 0.5) * 46)); sk = sk * (1 - 0.18 * fold * ss(0.45, 0.6, p.ax))
        f = ss(-0.74, -0.86, p.y); sk = mix(sk, mix(rgb(100, 82, 72), rgb(172, 148, 130), ss(0.2, 0.9, q)), f); sk = mix(sk, rgb(44, 30, 34), f * np.exp(-(((p.ax - 0.15) / 0.06) ** 2 + ((p.z - 1.23) / 0.07) ** 2)) * 0.85) * (0.5 + 0.5 * p.occ)
        hair = mix(mix(rgb(20, 36, 38), rgb(50, 82, 80), ss(0.0, 0.5, p.g + 0.25 * (p.noise(9.0) - 0.5))), rgb(98, 134, 126), ss(0.65, 1.0, p.g)) * (0.7 + 0.4 * (0.5 + 0.5 * np.sin(p.x * 34 + p.z * 26 + p.noise(5.0) * 5))) * (0.55 + 0.45 * p.occ)
        return p.layer(sk, ((FUR, hair), (HEAD, mix(rgb(120, 84, 78), rgb(70, 56, 54), p.g)), (LEG, mix(rgb(120, 104, 90), rgb(62, 56, 54), p.g)), (SPIKE, p.horn(rgb(60, 66, 60), rgb(28, 32, 32), rgb(150, 160, 146))), (TOOTH, p.horn(rgb(206, 186, 130), rgb(248, 238, 200), rgb(255, 252, 236))), (MOUTH, rgb(130, 30, 30) * one(p)), (HORN, rgb(40, 28, 30) * one(p)), (EYE, rgb(190, 60, 255) * one(p))))
    o.paint(paint, strength=0.6)
    G = lambda ph, s: S(ph, 1, 0.0 if s > 0 else 0.5)
    def arms(fn): return {f'{n}.{x}': (r, None) for s, x in SIDES for n, r in fn(s).items()}
    wave = lambda a, t: {f'tail_{i}': ([rt(Z_, a * (0.6 + 0.4 * i) * S(t, 1, -0.12 * i))], None) for i in range(3)}
    idle = lambda t: merge(wave(5, t), {'chest': ([rt(X_, 2.5 * S(t))], None), 'head': ([rt(X_, 3 * S(t, 1, 0.2)), rt(Z_, 6 * S(t, 1, 0.1))], None), 'jaw': ([rt(X_, 6 + 5 * S(t))], None)})
    run = lambda t: merge(wave(9, t), {'hips': ([rt(X_, 5 * S(t, 2))], (0, 0, 0.07 + 0.07 * S(t, 2, 0.1))), 'head': ([rt(X_, -5 * S(t, 2))], None), 'jaw': ([rt(X_, 9)], None)}, arms(lambda s: {'arm': [rt(Z_, -s * 26 * G(t, s)), rt(Y_, -s * 10 * max(0, S(t, 1, 0.25 if s > 0 else 0.75)))], 'paw': [rt(X_, -16 * max(0, S(t, 1, 0.25 if s > 0 else 0.75)))]}))
    def bite(t):
        w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36))
        return merge(wave(5, t), {'hips': ([rt(X_, -16 * w + 9 * h)], (0, 0.16 * w - 0.4 * h, 0.12 * w)), 'head': ([rt(X_, -22 * w + 20 * h)], None), 'jaw': ([rt(X_, 32 * sm(t / 0.4) * (1 - sm((t - 0.5) / 0.06)) + 3)], None)}, arms(lambda s: {'arm': [rt(X_, 12 * w - 8 * h)]}))
    def hit(t): e = math.sin(math.pi * sm(t)); return merge(wave(6, t), {'chest': ([rt(X_, -8 * e), rt(Z_, 10 * e)], None), 'head': ([rt(Z_, 16 * e)], None), 'jaw': ([rt(X_, 18 * e)], None)})
    def death(t): k = sm(t / 0.7) ** 1.3; return merge({'hips': ([rt(Y_, 62 * k)], (0, 0, 0.16 * math.sin(math.pi * k) - 0.12 * k)), 'head': ([rt(X_, 14 * k), rt(Z_, 12 * k)], None), 'jaw': ([rt(X_, 20 * k)], None)}, arms(lambda s: {'arm': [rt(Y_, 24 * k)]}))
    o.clips(idle, run, bite, hit, death)


@form
def beholder():
    L = [((0.34, -0.42, 1.5), 0.0, 1.35, 0.11), ((0.6, -0.12, 1.55), 0.5, 1.15, 0.1), ((0.42, 0.34, 1.5), 0.9, 1.0, 0.09)]      # (each arm: its root, how far back it leans, its length, its width)
    B = [('hips', (0, 0.1, 2.05), (0, 0.1, 2.6), 'root'), ('head', (0, 0.0, 2.1), (0, -0.7, 2.1), 'hips'), ('jaw', (0, -0.05, 1.78), (0, -0.62, 1.55), 'head')]
    for k, (c, _, l, _w) in enumerate(L): B += [(f'arm{k}.*', c, (c[0] + 0.03, c[1] - 0.05, c[2] - l / 2), 'hips'), (f'end{k}.*', (c[0] + 0.03, c[1] - 0.05, c[2] - l / 2), (c[0] + 0.02, c[1] - 0.02, c[2] - l), f'arm{k}.*')]
    def flesh(bl, tb):
        bl((0, 0.05, 2.2), 0.66, 1.0, 0.95, 0.92); bl((0, -0.3, 2.42), 0.4, 1.25, 0.8, 0.75); bl((0, -0.36, 1.72), 0.3, 1.25, 1.0, 0.62)
        for s, _ in SIDES: bl((0.62 * s, 0.06, 2.24), 0.3, 0.75, 1.0, 1.25); bl((0.34 * s, -0.5, 2.36), 0.16, 1.3, 0.8, 0.7); bl((0.36 * s, -0.36, 1.92), 0.17, 1, 1, 1.4)
        for c, _, l, w in L:
            for s, _ in SIDES: tb((c[0] * s, c[1], c[2] + 0.2), (c[0] * s, c[1], c[2] - 0.05), w * 1.25, w, 4)
    o = Own('beholder', B, flesh, ratio=0.11, voxel=0.028, pos=0.12, bias={'jaw': 1.5}); tg = o.tg
    o.ball((0, -0.42, 1.98), (0.47, 0.3, 0.25), MOUTH, 'head', g=0.3)
    for s, x in SIDES:
        for k in range(5): a = 0.15 + 0.29 * k; tg((0.5 * math.sin(a) * s, -0.3 - 0.42 * math.cos(a), 2.13 - 0.03 * k), (0.05 * s, -0.12, -1), 0.28 + 0.07 * (k % 2), 0.062, TOOTH, 'head', rings=5, sides=6); tg((0.48 * math.sin(a) * s, -0.3 - 0.4 * math.cos(a), 1.74 + 0.02 * k), (0.05 * s, -0.14, 1), 0.25 + 0.07 * ((k + 1) % 2), 0.06, TOOTH, 'jaw', rings=5, sides=6)
        for (ex, ez, r) in ((0.24, 2.36, 0.072), (0.42, 2.5, 0.062)):
            q = V((ex * 1.1 * s, -1, 0.1)).normalized(); at = K.hit(o.bt, V((ex * s, 0.0, ez)) + q * 1.6, -q)[0]; at and (o.ball(at, (r * 1.45, r * 0.8, r * 0.85), EYE, 'head', rot(Y_, 0.35 * s), g=1), tg(at + V((-0.11 * s, -0.02, 0.0)), (0.9 * s, -0.12, 0.75), 0.26, 0.055, SKIN, 'head', flat=0.6, rings=5), o.ball(at + q * r * 0.72, (r * 0.2, 0.02, r * 0.7), HORN, 'head', g=0, seg=8, rings=5))
        tg((0.72 * s, 0.05, 2.42), (0.55 * s, 0.35, 0.9), 0.55, 0.26, SHELL, 'hips', flat=0.45, rings=6); tg((0.72 * s, -0.1, 1.98), (1 * s, -0.1, -0.1), 0.3, 0.12, SHELL, 'hips', flat=0.4, rings=5)
        for k, (c, lean, l, w) in enumerate(L):
            pts = curve([(c[0] * s, c[1], c[2] + 0.05), ((c[0] + 0.05) * s, c[1] - 0.08, c[2] - l * 0.4), ((c[0] + 0.03) * s, c[1] - 0.05, c[2] - l * 0.75), ((c[0] - 0.02) * s, c[1] + 0.04, c[2] - l * 1.05)], 10); o.path(pts, [w * (1.1 - 0.98 * (i / 9) ** 1.3) for i in range(10)], LEG, [f'arm{k}.{x}'] * 5 + [f'end{k}.{x}'] * 5, sides=7, flat=0.7)
    at = K.hit(o.bt, V((0, -2, 2.45)), V((0, 1, 0)))[0]; o.ball(at, (0.17, 0.1, 0.14), EYE, 'head', g=1, seg=14, rings=9); o.ball(at + V((0, -0.085, 0)), (0.03, 0.025, 0.115), HORN, 'head', g=0, seg=8, rings=6); tg(at + V((0, 0.03, 0.09)), (0, -0.5, 1), 0.2, 0.2, SKIN, 'head', flat=0.4, rings=4)
    for r in range(4):      # the crest: plates laid one over another, back over the crown
        for k in range(-(2 - r // 2), 3 - r // 2): b = K.hit(o.bt, V((0.23 * k, -0.42 + 0.26 * r, 4)), V((0, 0, -1)))[0]; b and tg(b - V((0, 0.02, 0.05)), (0.3 * k, -0.75 + 0.3 * r, 0.62), 0.42 - 0.05 * abs(k), 0.25, SHELL, 'hips', flat=0.2, bend=V((0, 0, 1)), bendk=0.4, rings=5, profile=lambda t: (1 - t ** 1.6) * (0.9 + 0.3 * t))
    def paint(p):
        q = p.noise(3.5); sk = mix(rgb(84, 14, 22), rgb(196, 56, 58), ss(0.15, 0.85, q)); sk = mix(sk, rgb(226, 104, 92), ss(0.5, 0.95, p.up) * 0.3 + ss(2.0, 1.8, p.z) * ss(-0.4, -0.6, p.y) * 0.25); vein = ss(0.12, 0.02, np.abs(p.noise(5.0) - 0.5)); sk = mix(sk, rgb(70, 10, 24), vein * 0.4) * (0.45 + 0.55 * p.occ)
        return p.layer(sk, ((LEG, mix(rgb(186, 58, 58), rgb(110, 20, 40), p.g) * (0.8 + 0.3 * p.noise(6.0))), (SHELL, mix(rgb(120, 40, 40), rgb(74, 50, 48), ss(0.1, 0.8, p.g)) * (0.75 + 0.4 * p.noise(7.0)) * (0.6 + 0.4 * p.occ)), (TOOTH, p.horn(rgb(170, 130, 50), rgb(244, 224, 150), rgb(255, 250, 220))), (MOUTH, rgb(66, 8, 16) * one(p)), (HORN, rgb(30, 10, 40) * one(p)), (EYE, rgb(222, 214, 255) * one(p))))
    o.paint(paint, strength=0.6)
    def hang(a, t, k=1, back=0.0, up=0.0): return {f'{n}{i}.{x}': ([rt(X_, (a * S(t, k, 0.17 * i + (0.25 if n == 'end' else 0) + 0.06 * s) + back) * (1 if n == 'arm' else 1.2)), rt(Y_, -s * up)], None) for s, x in SIDES for i in range(3) for n in ('arm', 'end')}
    idle = lambda t: merge(hang(7, t), {'hips': ([rt(X_, 2 * S(t))], (0, 0, 0.07 * S(t, 1, 0.2))), 'jaw': ([rt(X_, 4 + 5 * S(t, 1, 0.4))], None)})
    run = lambda t: merge(hang(9, t, 1, 20), {'hips': ([rt(X_, 9)], (0, 0, 0.06 * S(t))), 'jaw': ([rt(X_, 8)], None)})
    def bite(t):
        w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36))
        return merge(hang(4, t, 1, 14 * w - 34 * h, 8 * w), {'hips': ([rt(X_, -18 * w + 20 * h)], (0, 0.25 * w - 0.5 * h, 0.15 * w - 0.12 * h)), 'jaw': ([rt(X_, 26 * sm(t / 0.4) * (1 - sm((t - 0.5) / 0.06)) + 2)], None)})
    def hit(t): e = math.sin(math.pi * sm(t)); return merge(hang(6, t, 1, -14 * e, 10 * e), {'hips': ([rt(X_, -12 * e), rt(Z_, 14 * e)], (0, 0.2 * e, 0)), 'jaw': ([rt(X_, 16 * e)], None)})
    def death(t): k = sm(t / 0.7) ** 1.5; return merge(hang(12 * (1 - k), t, 2, 62 * k, 16 * k), {'hips': ([rt(X_, -10 * math.sin(math.pi * k)), rt(Y_, 24 * k)], (0, 0, -1.42 * k)), 'jaw': ([rt(X_, 14 * k)], None)})
    o.clips(idle, run, bite, hit, death)


@form
def tuskarr():
    A = [(0.52, 0.06, 1.72), (0.86, 0.02, 1.26), (0.96, -0.18, 0.84)]; L = [(0.26, 0.04, 0.72), (0.3, -0.02, 0.4), (0.32, 0.04, 0.1)]
    B = [('hips', (0, 0.06, 0.8), (0, 0.06, 1.2), 'root'), ('chest', (0, 0.06, 1.2), (0, 0.04, 1.75), 'hips'), ('head', (0, -0.08, 1.86), (0, -0.3, 2.3), 'chest'), ('arm.*', A[0], A[1], 'chest'), ('fore.*', A[1], A[2], 'arm.*'), ('hand.*', A[2], (0.98, -0.26, 0.6), 'fore.*'), ('leg.*', L[0], L[1], 'hips'), ('shin.*', L[1], L[2], 'leg.*'), ('foot.*', L[2], (0.34, -0.28, 0.04), 'shin.*')]
    def flesh(bl, tb):
        bl((0, -0.02, 1.12), 0.52, 1.02, 0.95, 0.98); bl((0, -0.12, 1.02), 0.44, 1.05, 0.95, 0.85); bl((0, 0.08, 1.56), 0.46, 1.15, 0.85, 0.85); bl((0, 0.14, 1.78), 0.32, 1.35, 0.9, 0.7)
        bl((0, -0.12, 2.02), 0.27, 1.0, 1.0, 1.05); bl((0, -0.3, 1.94), 0.2, 1.15, 0.85, 0.85); tb((0, 0.05, 1.9), (0, -0.1, 1.96), 0.3, 0.26, 3)      # (the head low between the shoulders)
        for s, _ in SIDES:
            q = [V((a[0] * s, a[1], a[2])) for a in A]; bl(q[0], 0.25, 1, 1, 1); tb(q[0], q[1], 0.2, 0.165, 7); tb(q[1], q[2], 0.17, 0.14, 7); bl((0.97 * s, -0.24, 0.7), 0.13, 0.85, 1.1, 1.2)
            q = [V((a[0] * s, a[1], a[2])) for a in L]; tb(q[0], q[1], 0.26, 0.2, 6); tb(q[1], q[2], 0.2, 0.16, 6); bl((0.33 * s, -0.12, 0.09), 0.15, 0.95, 1.55, 0.6)
    o = Own('tuskarr', B, flesh, ratio=0.1, voxel=0.026, power=5); tg = o.tg
    lock = dict(sides=6, rings=5, flat=0.55, profile=lambda t: (1 - t ** 1.9) * (0.85 + 0.35 * t))
    for s, x in SIDES:
        o.path([V((p.x * s, p.y, p.z)) for p in curve([(0.1, -0.44, 1.9), (0.125, -0.56, 1.66), (0.12, -0.58, 1.4), (0.1, -0.52, 1.2)], 9)], [0.062, 0.066, 0.066, 0.064, 0.06, 0.054, 0.044, 0.03, 0.008], TOOTH, 'head', sides=8)      # (his tusks, each with a carved band)
        o.path([V((0.122 * s, -0.575, 1.6)), V((0.122 * s, -0.582, 1.52))], [0.076, 0.076], HORN, 'head', sides=8)
        for k in range(7): tg((0.035 * s + 0.042 * k * s, -0.5 + 0.022 * k, 1.97), ((0.22 + 0.16 * k) * s, -0.45 + 0.05 * k, -1 + 0.03 * k), 0.36 + 0.03 * (k % 3), 0.07, FUR, 'head', bend=V((0.1 * s, 0.3, -1)), bendk=0.8, **lock)      # (the moustache)
        for k in range(4): tg((0.19 * s, -0.2 + 0.12 * k, 2.14 - 0.05 * k), (0.75 * s, 0.2, -0.75), 0.36, 0.085, FUR, 'head', **lock)      # (side hair, a brow)
        tg((0.05 * s, -0.4, 2.13), (1 * s, 0.1, -0.12), 0.24, 0.055, FUR, 'head', rings=5, flat=0.6); o.ball((0.045 * s, -0.505, 2.0), (0.022, 0.014, 0.018), MOUTH, 'head', g=0.2, seg=8, rings=5)
        # hide gauntlets, their cuffs notched; thumbed mitts of claws; boots bound at the ankle
        a, b = V((A[1][0] * s, A[1][1], A[1][2])), V((A[2][0] * s, A[2][1], A[2][2])); d = (b - a).normalized(); N.ring(o.bits, a.lerp(b, 0.62), d, 0.155, 0.34, 0.035, HORN, f'fore.{x}', bulge=0.02); N.tufts(o.bits, a.lerp(b, 0.34), -d, 0.17, 10, 0.17, 0.075, HORN, f'fore.{x}', out=0.55)
        for k in range(4): tg(((0.9 + 0.05 * k) * s, -0.34 + 0.05 * k, 0.6), (0.08 * (k - 1.5) * s, -0.3, -1), 0.22, 0.052, HORN, f'hand.{x}', bend=V((0, 0.4, -1)), bendk=0.5, rings=5)
        tg((0.88 * s, -0.36, 0.74), (-0.5 * s, -0.7, -0.6), 0.18, 0.05, HORN, f'hand.{x}', rings=5); N.ring(o.bits, V((0.32 * s, 0.03, 0.26)), V((0, 0, 1)), 0.235, 0.24, 0.03, HORN, f'shin.{x}'); N.tufts(o.bits, V((0.32 * s, 0.03, 0.36)), V((0, 0, 1)), 0.24, 12, 0.13, 0.07, WING2, f'shin.{x}', out=0.8)
        for k in range(3): tg(((0.26 + 0.075 * k) * s, -0.34, 0.07), (0.1 * (k - 1) * s, -1, -0.1), 0.12, 0.05, HORN, f'foot.{x}', rings=4)
        for k in range(5): tg((0.3 * s, 0.34 - 0.15 * k, 2.02 - 0.05 * abs(k - 2)), (0.9 * s, -0.14 * (k - 2), -0.3), 0.42, 0.13, WING2, 'chest', **lock)      # (a fur collar on his shoulders)
    o.ball((0, -0.5, 2.05), (0.1, 0.07, 0.06), MOUTH, 'head', g=0.5)      # (a dark nose)
    for k in range(6): tg((0.06 * (k - 2.5), -0.16 + 0.04 * k, 2.28), (0.22 * (k - 2.5), 0.45, 0.55), 0.26, 0.09, FUR, 'head', bend=V((0, 1, -0.6)), bendk=1.3, **lock)
    N.girdle(o.bits, o.bt, 0.84, 0.02, 0.14, 0.035, LEG, 'hips', far=0.68)      # (the belt, and an apron of hide before and behind)
    for y, ww in ((-1, 0.27), (1, 0.3)):
        for k in range(5): u = (k - 2) / 2; at = K.hit(o.bt, V((u * ww, y * 1.4, 0.82)), V((0, -y, 0)))[0]; at and tg(at + V((0, y * 0.02, 0.05)), (0.12 * u, y * 0.12, -1), 0.62 - 0.12 * abs(u), 0.11, HORN if k % 2 else LEG, 'hips', sides=6, rings=6, flat=0.35, profile=lambda t: 1 - 0.75 * t ** 4)
    # a bone knife, hooked, in his right hand
    h = V((-0.95, -0.34, 0.66)); o.path([h + V((0, 0.1, -0.02)), h + V((0, -0.14, 0.02))], [0.034, 0.034], LEG, 'hand.R', sides=7); o.path([h + V(q) for q in ((0, -0.12, 0.02), (0, -0.34, 0.08), (0, -0.56, 0.2), (0, -0.74, 0.4))], [0.05, 0.09, 0.075, 0.008], SPIKE, 'hand.R', sides=6, flat=0.25, n0=(1, 0, 0))
    o.eyes(0.13, -0.32, 2.09, (0.032, 0.026, 0.026), d=(0.5, -0.9, 0.1))
    def paint(p):
        q = p.noise(3.0); sk = mix(rgb(74, 48, 40), rgb(136, 94, 76), ss(0.15, 0.85, q)); sk = mix(sk, rgb(178, 140, 116), ss(-0.25, -0.5, p.y) * ss(1.5, 1.3, p.z) * ss(0.75, 0.9, p.z) * ss(0.5, 0.3, p.ax) * 0.7); fold = ss(0.6, 0.98, np.sin(p.z * 34 + 2 * p.noise(2.0))); sk = sk * (1 - 0.07 * fold) * (0.5 + 0.5 * p.occ)
        hide = mix(rgb(70, 48, 26), rgb(134, 98, 54), ss(0.1, 0.9, p.noise(5.0))) * (0.6 + 0.4 * p.occ); hair = mix(rgb(178, 146, 94), rgb(246, 230, 190), ss(0.0, 0.8, p.g + 0.3 * (p.noise(12.0) - 0.5))) * (0.65 + 0.35 * p.occ)
        return p.layer(sk, ((FUR, hair), (HORN, hide), (LEG, hide * np.array([0.9, 0.62, 0.55], dtype=np.float32)), (WING2, mix(rgb(96, 82, 66), rgb(196, 182, 158), p.g) * (0.6 + 0.4 * p.occ)), (TOOTH, p.horn(rgb(214, 196, 150), rgb(250, 244, 220), rgb(255, 255, 245))), (SPIKE, mix(rgb(196, 178, 140), rgb(246, 238, 214), p.g)), (MOUTH, rgb(36, 24, 26) * one(p)), (EYE, rgb(230, 60, 40) * one(p))))
    o.paint(paint, strength=0.4)
    def limbs(fn): return {f'{n}.{x}': (r, None) for s, x in SIDES for n, r in fn(s).items()}
    ph = lambda t, s, off=0.0: S(t, 1, off + (0.0 if s > 0 else 0.5))
    idle = lambda t: merge({'chest': ([rt(X_, 2 * S(t))], None), 'head': ([rt(Z_, 5 * S(t)), rt(X_, 2 * S(t, 1, 0.2))], None)}, limbs(lambda s: {'arm': [rt(Y_, s * 2 * S(t, 1, 0.15))], 'fore': [rt(X_, -6 + 3 * S(t))]}))
    run = lambda t: merge({'hips': ([rt(X_, 8), rt(Y_, 5 * S(t)), rt(Z_, 7 * S(t, 1, 0.25))], (0, 0, 0.03 + 0.045 * S(t, 2, 0.1))), 'head': ([rt(X_, -8)], None)}, limbs(lambda s: {'leg': [rt(X_, -32 * ph(t, s))], 'shin': [rt(X_, 14 + 26 * max(0, ph(t, s, 0.28)))], 'foot': [rt(X_, 8 * ph(t, s))], 'arm': [rt(X_, 26 * ph(t, s))], 'fore': [rt(X_, -26)]}))
    def bite(t):
        w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36))
        return merge({'hips': ([rt(X_, -6 * w + 12 * h), rt(Z_, -10 * w + 14 * h)], (0, 0.05 * w - 0.22 * h, 0)), 'chest': ([rt(X_, -10 * w + 14 * h), rt(Z_, -14 * w + 20 * h)], None), 'arm.R': ([rt(X_, -118 * w - 46 * h)], None), 'fore.R': ([rt(X_, -52 * w - 18 * h)], None), 'arm.L': ([rt(X_, 14 * w - 10 * h)], None), 'fore.L': ([rt(X_, -24)], None), 'leg.L': ([rt(X_, -14 * h)], None), 'leg.R': ([rt(X_, 10 * h)], None)})
    def hit(t): e = math.sin(math.pi * sm(t)); return merge({'chest': ([rt(X_, -12 * e), rt(Z_, 12 * e)], None), 'head': ([rt(X_, -10 * e)], None)}, limbs(lambda s: {'arm': [rt(X_, 12 * e), rt(Y_, -s * 12 * e)], 'fore': [rt(X_, -18 * e)]}))
    def death(t): k = sm(t / 0.72) ** 1.6; b = math.sin(math.pi * min(1, t / 0.45)); return merge({'hips': ([rt(X_, -84 * k)], (0, 0.35 * k, -0.42 * k)), 'head': ([rt(X_, 10 * b - 8 * k)], None)}, limbs(lambda s: {'arm': [rt(Y_, -s * 34 * k), rt(X_, 12 * k)], 'fore': [rt(X_, -16 * k)], 'leg': [rt(X_, -10 * k), rt(Y_, -s * 8 * k)]}))
    o.clips(idle, run, bite, hit, death)


if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    F.OUT = os.path.abspath(args[1])
    # (the clips are keyed before the export: finish() writes the file, so it waits for them)
    done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k))
    FORMS[args[2]](); [fin(*a, **k) for a, k in done]
