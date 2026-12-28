# The beasts and horrors of Outland's dungeons, on rigs of their own (outfliers.py's `Own`), smooth metaball bodies with
# what grows on them, one painted atlas; the hound on Quaternius's wolf (outbeasts.py's `Beast`):
#
#   deathwatcher    a head and nothing else, as big as a cart, carried on hanging tentacles: slabs of shell over the brow,
#                   one great eye among small ones, a wide grin of long teeth. Three coats: green, violet, tan.
#   fenray          a dark blue ray that stands on the tips of its long arms: a tall hollow back, a yellow light through the
#                   belly and the crown, a gaping mouth between two sickles, a whip of a tail with a leaf at its end.
#   underbat        eyeless, green: a long neck curled over a hood of skin lit pink and orange from inside, thin arms, two
#                   dangling legs with pink lights for feet.
#   frayer          an orchid on the move: three broad speckled petals round a horned throat, a ribbed stem, two thorny
#                   arms, a skirt of leaves, roots like claws. Three coats: blue and green, white and red, the tulip's gold.
#   proteanhorror   a legless trunk dragged on two strong arms, three tails behind, its head all mouth under a crest of horn.
#                   Two coats: white, and black and red.
#   ruinsdweller    (Gundrak's) a lizard on two legs, more than half of it head: an underbite of long teeth, webbed fins fanned
#                   from the crown and cheeks, two spiked whiskers, thin arms, a banded tail held high. Two coats: olive, blue.
#   warhound        the Shattered Hand's: black and shaggy, a mask and collar of spiked bone, a red saddle, red bindings.
#
#   python scripts/blender/outdens.py <dir with the .gltf rigs> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend, <form>_texture.png and a <form>-<coat>_texture.png for each other coat.
# (Briefs: mobs/<form>/reference-brief.md, models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outfliers as F, elemkit as K, northkit as N, dragonkit as D
from outfliers import *
from outfliers import Own, curve, line, rt, flyer, S, TAU, SIDES, X_, Y_, Z_, rad, rot, one
FORMS = {}; COATS = {}
def form(f): FORMS[f.__name__] = f; return f


def crawler(o, limbs, tail=(), jaw=None, tamp=6, idle=4, swing=24, bob=0.05, lunge=0.4, rear=16, fall=0.4, lie=24, roll=20, sway=3, tail_ax=Z_, spread=0, frames=(48, 24, 26, 12, 30)):
    """The five clips of what goes on its arms or roots: `limbs` [(bone without its side, share of the stride, phase)], swung fore and aft, side against side."""
    def step(a, t, k=1, out=0.0): return {f'{b}.{x}': ([(X_, rad(a * sh * S(t, k, ph + (0.25 if s > 0 else -0.25)))), (Y_, rad(-s * out * abs(sh)))], None) for b, sh, ph in limbs for s, x in SIDES}
    def wave(a, t, k=1, lift=0.0): return {b: ([(tail_ax, rad(a * (0.5 + 0.5 * i / max(1, len(tail) - 1)) * S(t, k, -0.12 * i))), (X_, rad(lift))], None) for i, b in enumerate(tail)}
    J = lambda a: {jaw: ([(X_, rad(a))], None)} if jaw else {}
    idle_ = lambda t: merge(step(idle, t), wave(tamp, t), J(5 + 4 * S(t)), {'hips': ([(Y_, rad(sway * S(t))), (X_, rad(2 * S(t, 1, 0.25)))], (0, 0, bob * S(t, 1, 0.2))), 'head': ([(X_, rad(4 * S(t, 1, 0.2)))], None)})
    run = lambda t: merge(step(swing, t), wave(tamp * 1.6, t), J(8), {'hips': ([(X_, rad(6)), (Y_, rad(sway * 1.5 * S(t)))], (0, 0, bob * 1.4 * abs(S(t)))), 'head': ([(X_, rad(-5 + 3 * S(t, 2)))], None)})
    def bite(t):
        w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge({f'{b}.{x}': ([(X_, rad((-20 * w + 34 * h) * sh)), (Y_, rad(-s * 14 * w * abs(sh)))], None) for b, sh, ph in limbs for s, x in SIDES}, wave(tamp, t), J(34 * sm(t / 0.4) * (1 - sm((t - 0.5) / 0.06)) + 4), {'hips': ([(X_, rad(-rear * w + rear * 1.3 * h))], (0, 0.18 * w - lunge * h, 0.1 * w - 0.05 * h)), 'head': ([(X_, rad(-14 * w + 14 * h))], None)})
    def hit(t): e = math.sin(math.pi * sm(t)); return merge(step(8, t), wave(tamp + 12 * e, t), J(18 * e), {'hips': ([(X_, rad(-12 * e)), (Z_, rad(10 * e))], (0, 0.14 * e, 0)), 'head': ([(Z_, rad(14 * e))], None)})
    def death(t): k = sm(t / 0.75) ** 1.4; u = sm(t / 0.2) * (1 - sm((t - 0.2) / 0.3)); return merge({f'{b}.{x}': ([(Y_, rad(-s * (spread * k + 14 * u) * abs(sh)))], None) for b, sh, ph in limbs for s, x in SIDES}, wave(4, t), J(24 * k), {'hips': ([(X_, rad(-10 * u + lie * k)), (Y_, rad(roll * k))], (0, 0, 0.06 * u - fall * k)), 'head': ([(X_, rad(14 * k)), (Z_, rad(12 * k))], None)})
    o.clips(idle_, run, bite, hit, death, frames)
def coat(**k): return {n: [rgb(*c) for c in v] if isinstance(v[0], tuple) else rgb(*v) for n, v in k.items()}


@form
def deathwatcher(slant=False):      # (slant: Moragg, Broggok and Shirrak, WoW's three: two great angry eyes set aslant under a heavier brow)
    L = {'a': (0.42, -0.62, 1.35), 'b': (0.78, -0.12, 1.3), 'c': (0.62, 0.45, 1.3)}
    B = [('hips', (0, 0.1, 1.9), (0, -0.4, 1.9), 'root'), ('head', (0, -0.1, 2.0), (0, -0.9, 2.1), 'hips'), ('jaw', (0, -0.3, 1.55), (0, -0.95, 1.4), 'head')] + [(f'leg{k}.*', p, (p[0] * 1.22, p[1] * 1.25, 0.72), 'hips') for k, p in L.items()] + [(f'toe{k}.*', (p[0] * 1.22, p[1] * 1.25, 0.72), (p[0] * 1.3, p[1] * 1.35, 0.0), f'leg{k}.*') for k, p in L.items()]
    def flesh(bl, tb):
        bl((0, 0.1, 2.0), 0.78, 1.18, 1.1, 0.92); bl((0, -0.42, 2.2), 0.52, 1.25, 0.95, 0.85); bl((0, 0.1, 1.55), 0.6, 1.2, 1.1, 0.7)
        for s in (1, -1): bl((0.8 * s, 0.16, 2.12), 0.52, 0.95, 1.15, 1.1); bl((0.24 * s, -0.86, 2.44), 0.15, 1.9, 0.9, 0.6, rot=rot(Y_, 0.35 * s)); bl((0.42 * s, -0.68, 1.92), 0.26, 1.2, 0.9, 0.8)
        bl((0, -0.72, 1.98), 0.28, 1.6, 0.8, 0.6); bl((0, -0.6, 1.42), 0.36, 1.5, 0.95, 0.72); bl((0, -0.78, 1.42), 0.26, 1.9, 0.7, 0.5)      # (the lip above the teeth, the heavy chin under them)
        bl((0, -1.0, 1.7), 0.17, 3.0, 1.5, 0.95, neg=True, stiff=4)
    o = Own('moragg' if slant else 'deathwatcher', B, flesh, soft=['hips', 'head', 'jaw'], pos=0.16, voxel=0.028, ratio=0.13, ao=0.35, bias={'hips': 1.3}); tg = o.tg
    o.ball((0, -0.62, 1.7), (0.62, 0.3, 0.24), MOUTH, 'head', g=0, seg=16)
    for k in range(9):       # the grin
        u = (k - 4) / 4; y = -0.95 + 0.2 * u * u; x = 0.5 * u; tg((x, y + 0.04, 1.9 - 0.05 * abs(u)), (0.1 * u, -0.06, -1), (0.27 if k % 2 == 0 else 0.2), 0.062, TOOTH, 'head', rings=5, bend=V((0, 0.4, 0)), bendk=0.3, profile=lambda t: 0.8 + 0.5 * t - 1.25 * t ** 3); tg((x + 0.055 * (1 if u <= 0 else -1), y + 0.02, 1.5 + 0.05 * abs(u)), (0.1 * u, -0.06, 1), (0.25 if k % 2 else 0.19), 0.06, TOOTH, 'jaw', rings=5, profile=lambda t: 0.8 + 0.5 * t - 1.25 * t ** 3)
    # one great eye, three small ones to each side, heavy lids round them
    def eye(x, z, r, y=-3):
        loc, n = K.hit(o.bt, V((x, y, z)), V((0, 1, 0)))
        if loc: q = V((0, -1, 0)).rotation_difference(n); o.ball(loc - n * r * 0.45, (r * 1.45, r * 1.0, r * 1.22), HEAD, 'head', q, 0.4, 14, 9); o.ball(loc + n * r * 0.12, (r * 1.08, r * 0.62, r * 0.86), EYE, 'head', q, 1.0, 14, 9); o.ball(loc + n * r * 0.52, (r * 0.13, r * 0.25, r * 0.62), WING2, 'head', q, 0, 8, 6)
    for s in (1, -1) if slant else ():
        loc, n = K.hit(o.bt, V((0.3 * s, -3, 2.24)), V((0, 1, 0))); q = V((0, -1, 0)).rotation_difference(n) @ rot(Y_, -0.5 * s); o.ball(loc - n * 0.05, (0.31, 0.13, 0.17), HEAD, 'head', q, 0.1, 16, 9); o.ball(loc + n * 0.03, (0.245, 0.11, 0.105), EYE, 'head', q, 1.0, 16, 9)
        P = curve([(0.02 * s, loc.y - 0.12, 2.16), (0.28 * s, loc.y - 0.17, 2.36), (0.56 * s, loc.y - 0.02, 2.55), (0.74 * s, loc.y + 0.2, 2.62)], 9); o.path(P, [0.06, 0.1, 0.125, 0.135, 0.13, 0.115, 0.09, 0.06, 0.015], SHELL, 'head', sides=8)
    if not slant: eye(0, 2.3, 0.21)
    for s in () if slant else (1, -1): eye(0.36 * s, 2.13, 0.1); eye(0.4 * s, 2.42, 0.095); eye(0.6 * s, 2.24, 0.085)
    # the brow's shell: three broad slabs, each over the last, a horn at each side
    for y, z, w, d, hh, tilt in ((0.42, 2.72, 0.74, 0.5, 0.13, -0.22), (-0.08, 2.86, 0.68, 0.52, 0.13, 0.22), (-0.6, 2.72, 0.46, 0.42, 0.11, 0.62)):
        q = rot(X_, tilt); pts = [(-1, 0.1), (-0.55, -0.72), (0, -1.35), (0.55, -0.72), (1, 0.1), (0.7, 0.9), (0, 1), (-0.7, 0.9)]; vs = [V((0, y, z)) + q @ V((a * w, b * d, h0 + (0.1 * (1 - abs(a)) if h0 > 0 else 0))) for h0 in (-hh, 0) for a, b in pts] + [V((0, y, z)) + q @ V((0, 0, hh * 1.1))]
        o.bits.add(vs, [tuple(range(8))[::-1]] + [(j, (j + 1) % 8, 8 + (j + 1) % 8, 8 + j) for j in range(8)] + [(8 + j, 8 + (j + 1) % 8, 16) for j in range(8)], SHELL, [0.1] * 8 + [1.0] * 8 + [0.5], 'head')
    for s, x in SIDES:
        tg((0.98 * s, 0.0, 2.3), (0.55 * s, -0.1, 1), 0.42, 0.17, SHELL, 'hips', flat=0.5, sides=5, bend=V((-0.4 * s, 0, 1)), bendk=0.5); tg((1.1 * s, 0.1, 1.72), (1 * s, 0.3, -0.15), 0.4, 0.16, SHELL, 'hips', flat=0.35, sides=5)
        for k, p in L.items():
            P = curve([(p[0] * s, p[1], p[2] + 0.12), (p[0] * 1.2 * s, p[1] * 1.2, 1.05), (p[0] * 1.26 * s, p[1] * 1.28, 0.6), (p[0] * 1.3 * s, p[1] * 1.35, 0.0)], 11); o.path(P, [0.15, 0.165, 0.16, 0.145, 0.13, 0.115, 0.1, 0.08, 0.06, 0.038, 0.008], LEG, [f'leg{k}.{x}'] * 6 + [f'toe{k}.{x}'] * 5, sides=9)
            for i in (1, 2): o.path([P[i] + V((0, 0, 0.03)), P[i], P[i] - V((0, 0, 0.035))], [0.165, 0.185, 0.165], FUR, f'leg{k}.{x}', sides=9)
        for i in range(2): p = V((0.3 * s * (1 + i), 0.3 + 0.2 * i, 1.25)); tg(p, (0.15 * s, 0.1, -1), 1.05, 0.085, LEG, 'hips', rings=9, bend=V((0.2 * s, 0, 0)), bendk=0.4)
    COATS['moragg'] = {'broggok': coat(skin=((20, 40, 34), (64, 110, 92), (128, 176, 148)), shell=((44, 74, 62), (112, 156, 130), (190, 218, 192)), lip=(120, 90, 120), tooth=((180, 140, 80), (236, 216, 168), (255, 250, 232)), eye=(232, 90, 255)), 'shirrak': coat(skin=((22, 20, 32), (68, 62, 80), (122, 114, 136)), shell=((48, 44, 58), (112, 104, 124), (180, 172, 190)), lip=(96, 80, 104), tooth=((170, 140, 110), (228, 212, 190), (252, 246, 236)), eye=(90, 236, 250))}
    COATS['deathwatcher'] = {'violet': coat(skin=((24, 18, 52), (74, 64, 124), (130, 118, 184)), shell=((36, 26, 74), (86, 72, 146), (150, 134, 208)), lip=(96, 70, 120), tooth=((190, 130, 80), (240, 214, 170), (255, 250, 232)), eye=(80, 226, 255)), 'tan': coat(skin=((50, 40, 48), (126, 108, 112), (184, 164, 156)), shell=((84, 62, 44), (166, 132, 98), (222, 194, 152)), lip=(140, 100, 100), tooth=((180, 140, 90), (236, 214, 176), (255, 250, 234)), eye=(255, 140, 60))}
    base = coat(skin=((26, 56, 46), (78, 134, 110), (142, 192, 158)), shell=((74, 110, 84), (156, 196, 158), (222, 240, 214)), lip=(130, 116, 110), tooth=((190, 110, 40), (240, 206, 140), (255, 250, 226)), eye=(214, 70, 255))
    def paint(p, C=base):
        sk = p.hide(*C['skin'], 3.0) * p.occ; sk = mix(sk, C['skin'][0], ss(0.6, 0.7, p.noise(7.0, 2, 6)) * ss(-0.3, 0.3, p.y) * 0.55); sk = mix(sk, C['lip'] * p.occ, np.exp(-(((p.z - 1.98) / 0.05) ** 2)) * ss(-0.7, -0.85, p.y) * 0.8 + np.exp(-(((p.z - 1.5) / 0.05) ** 2)) * ss(-0.7, -0.85, p.y) * 0.8)
        wr = 0.5 + 0.5 * np.sin(p.z * 40 + p.ax * 10); sk = sk * (1 - 0.14 * wr * ss(-0.5, -0.8, p.y)); sh = mix(mix(C['shell'][0], C['shell'][1], 0.4 + 0.6 * p.noise(3.0)), C['shell'][2], ss(0.55, 1.0, p.g) * 0.7); sh = mix(sh, C['lip'] * 0.8, ss(0.55, 0.8, np.sin(p.y * 9 + p.ax * 13 + 3 * p.noise(2.0))) * 0.55) * (0.6 + 0.4 * p.occ)
        lg = mix(C['skin'][1], C['skin'][0] * 0.8, ss(0.2, 1, p.g)) * (0.85 + 0.25 * p.strands(9.0, 5, (1, 1, 0.1), 24)) * p.occ
        return p.layer(sk, ((SHELL, sh), (LEG, lg), (FUR, C['skin'][0] * one(p)), (HEAD, mix(C['skin'][0], C['skin'][1], 0.35 + 0.4 * ss(0, 0.9, p.up)) * one(p)), (TOOTH, p.horn(*C['tooth'])), (MOUTH, rgb(40, 8, 20) * one(p)), (WING2, rgb(14, 6, 22) * one(p)), (EYE, C['eye'] * one(p))))
    if slant: base = coat(skin=((60, 16, 26), (146, 58, 68), (212, 122, 120)), shell=((62, 24, 26), (136, 66, 58), (208, 142, 118)), lip=(120, 60, 60), tooth=((170, 120, 70), (236, 208, 156), (255, 248, 228)), eye=(255, 214, 70)); paint.__defaults__ = (base,)
    o.paint(paint, strength=0.5); crawler(o, [('lega', 1, 0), ('legb', 0.9, 0.3), ('legc', 0.9, 0.6), ('toea', 0.7, -0.1), ('toeb', 0.7, 0.2), ('toec', 0.7, 0.5)], jaw='jaw', idle=6, swing=20, bob=0.08, fall=1.15, lie=6, roll=14, spread=38, rear=9)


@form
def fenray():
    T = [(0, 0.75, 0.95), (0, 1.2, 0.72), (0, 1.75, 0.62), (0, 2.3, 0.72)]; A = [(0.55, -0.35, 1.75), (1.0, -0.75, 1.15), (1.05, -1.05, 0.0)]
    B = [('hips', (0, 0.45, 1.05), (0, -0.3, 1.45), 'root'), ('head', (0, -0.5, 1.6), (0, -1.15, 1.62), 'hips'), ('jaw', (0, -0.75, 1.42), (0, -1.15, 1.3), 'head')] + [(f'tail_{i}', T[i], T[i + 1], f'tail_{i - 1}' if i else 'hips') for i in range(3)] + [('arm.*', A[0], A[1], 'hips'), ('fore.*', A[1], A[2], 'arm.*')]
    def flesh(bl, tb):
        tb((0, -0.3, 1.72), (0, 0.5, 0.9), 0.4, 0.23, 7, sx=1.35); tb(T[0], T[1], 0.2, 0.12); bl((0, -0.2, 1.32), 0.34, 1.35, 0.8, 1.25); tb((0, -0.4, 1.74), (0, -0.85, 1.8), 0.24, 0.2, 4); bl((0, -1.0, 1.82), 0.23, 1.1, 1.15, 0.95); bl((0, -1.14, 1.66), 0.16, 1.2, 0.95, 0.7); bl((0, -1.06, 1.47), 0.14, 1.2, 1.2, 0.5)
        for s in (1, -1): bl((0.5 * s, -0.28, 1.78), 0.3, 1.2, 1.1, 0.95); tb((0.45 * s, -0.2, 1.8), (0.4 * s, 0.55, 1.2), 0.24, 0.12, 6)
        bl((0, -1.22, 1.56), 0.1, 1.6, 1.4, 0.7, neg=True, stiff=4)
    o = Own('fenray', B, flesh, soft=['hips', 'head', 'jaw', 'tail_0', 'tail_1', 'tail_2'], voxel=0.022, ratio=0.12, ao=0.3); tg = o.tg
    o.ball((0, -1.08, 1.56), (0.16, 0.12, 0.09), MOUTH, 'head', g=0); o.path(curve([(0, 1.0, 0.8)] + T[1:], 12), [0.13, 0.115, 0.1, 0.088, 0.078, 0.07, 0.062, 0.056, 0.05, 0.046, 0.042, 0.04], SKIN, ['tail_0'] * 3 + ['tail_1'] * 5 + ['tail_2'] * 4)
    # the hollow back: two ridges of hide rising off the shoulders, folding down to the tail
    for s, x in SIDES:
        rows = [((0.16, -0.62, 1.96), (0.46, -0.72, 2.1), (0.78, -0.55, 1.75)), ((0.14, -0.35, 2.0), (0.55, -0.4, 2.3), (0.98, -0.2, 1.62)), ((0.12, 0.15, 1.75), (0.46, 0.15, 1.98), (0.82, 0.25, 1.3)), ((0.08, 0.6, 1.35), (0.28, 0.65, 1.45), (0.48, 0.7, 1.0)), ((0.02, 1.0, 0.95), (0.07, 1.0, 0.95), (0.12, 1.05, 0.85))]; vs, gs, fs = [], [], []; n = 5
        for inner in (0, 1):
            for r_ in rows:
                for j, q in enumerate(r_): vs.append(V((q[0] * s, q[1], q[2])) - (V((0.06 * s * (j > 0), 0, 0.06)) if inner else V((0, 0, 0)))); gs.append((0.3, 1.0, 0.1)[j] if not inner else 0)
        q = lambda i, j, k: k * n * 3 + i * 3 + j
        for i in range(n - 1):
            for j in range(2): fs += [(q(i, j, 0), q(i, j + 1, 0), q(i + 1, j + 1, 0), q(i + 1, j, 0)), (q(i, j, 1), q(i + 1, j, 1), q(i + 1, j + 1, 1), q(i, j + 1, 1))]
            fs += [(q(i, 0, 0), q(i + 1, 0, 0), q(i + 1, 0, 1), q(i, 0, 1)), (q(i, 2, 0), q(i, 2, 1), q(i + 1, 2, 1), q(i + 1, 2, 0))]
        for i in (0, n - 1):
            for j in range(2): g_ = (q(i, j, 0), q(i, j, 1), q(i, j + 1, 1), q(i, j + 1, 0)); fs.append(g_ if i else g_[::-1])
        o.bits.add(vs, fs if s > 0 else [f[::-1] for f in fs], SHELL, gs, 'hips')
        P = curve([(0.6 * s, -0.4, 1.85), (0.95 * s, -0.72, 1.45), (1.12 * s, -0.92, 0.95), (1.12 * s, -1.02, 0.45), (1.0 * s, -1.12, 0.0)], 12); o.path(P, [0.17, 0.18, 0.175, 0.165, 0.155, 0.145, 0.135, 0.12, 0.1, 0.075, 0.045, 0.01], LEG, [f'arm.{x}'] * 6 + [f'fore.{x}'] * 6, sides=8, flat=0.55, n0=(1, 0, 0.3))
        tg((0.24 * s, -0.75, 1.6), (0.9 * s, -0.5, -0.5), 0.8, 0.085, LEG, 'head', bend=V((-1.0 * s, -0.2, -0.6)), bendk=1.9, rings=8)      # the sickles at its mouth
        for k in range(4): tg((0.03 * s + 0.045 * s * k, -1.26 + 0.03 * k, 1.63), (0.1 * s, -0.15, -1), 0.13 + 0.05 * (k % 2), 0.026, TOOTH, 'head', rings=4); tg((0.025 * s + 0.042 * s * k, -1.2 + 0.03 * k, 1.48), (0.1 * s, -0.2, 1), 0.13, 0.025, TOOTH, 'jaw', rings=4)
        loc, n_ = K.hit(o.bt, V((0.14 * s, -2, 1.8)), V((0, 1, 0))); loc and o.ball(loc, (0.055, 0.035, 0.032), EYE, 'head', rot(Y_, 0.4 * s), 1, 9, 6)
        for k, (yy, L) in enumerate(((1.0, 0.5), (1.2, 0.36))): tg((0.03 * s, yy, 0.8), (0.9 * s, 0.7, -0.35), L, 0.13, SHELL, 'tail_0', flat=0.2, rings=5)
    tg((0, -1.2, 1.46), (0, -0.4, -1), 0.28, 0.05, FUR, 'jaw', flat=0.5)       # its tongue
    o.ball((0, -0.98, 2.02), (0.13, 0.16, 0.13), GLOW, 'head', g=1); [o.ball((0.17 * s, -0.94, 1.96), (0.07, 0.09, 0.07), GLOW, 'head', g=0.9) for s in (1, -1)]
    
    tg(V(T[3]) - V((0, 0.05, 0)), (0, 1, 0.35), 0.5, 0.17, LEG, 'tail_2', flat=0.2, rings=6, profile=lambda t: 0.3 + 2.2 * t - 2.4 * t ** 2)
    def paint(p):
        sk = p.hide(rgb(8, 14, 62), rgb(30, 50, 140), rgb(76, 108, 206), 4.0) * p.occ; h = np.sqrt((p.ax / np.clip(0.1 + 0.42 * (p.z - 0.72) / 0.55, 0.02, 0.46)) ** 2) + ss(1.42, 1.56, p.z - 0.25 * p.ax) * 2 + ss(0.8, 0.7, p.z) * 2; on = ss(-0.2, 0.15, p.front) * (p.y > -0.92) * (p.y < 0.35); sk = mix(sk, rgb(70, 200, 150), ss(1.35, 1.0, h) * on * 0.6); sk = mix(sk, mix(rgb(214, 206, 60), rgb(255, 252, 160), ss(0.9, 0.2, h) * 0.6 + 0.4 * p.noise(4.0)), ss(1.02, 0.94, h) * on)
        sh = mix(rgb(14, 22, 84), rgb(74, 112, 206), ss(0.1, 1, p.g)) * (0.8 + 0.3 * p.noise(5.0)) * p.occ; sh = mix(sh, rgb(130, 180, 236), ss(0.8, 1.0, p.g) * 0.5)
        return p.layer(sk, ((SHELL, sh), (LEG, mix(rgb(36, 60, 156), rgb(12, 20, 78), ss(0.2, 1, p.g)) * (0.8 + 0.3 * p.strands(8.0, 4, (1, 1, 0.1), 20)) * p.occ), (TOOTH, p.horn(rgb(200, 170, 140), rgb(250, 236, 210), rgb(255, 255, 246))), (MOUTH, rgb(90, 20, 40) * one(p)), (FUR, rgb(214, 110, 190) * one(p)), (GLOW, mix(rgb(226, 200, 60), rgb(255, 250, 150), p.noise(4.0)) * one(p)), (EYE, rgb(255, 230, 80) * one(p))))
    o.paint(paint, glow=(EYE, GLOW), strength=0.5); crawler(o, [('arm', 1, 0), ('fore', 0.5, -0.12)], ['tail_0', 'tail_1', 'tail_2'], jaw='jaw', tamp=10, idle=3, swing=26, fall=0.65, lie=14, roll=12, spread=34)


@form
def underbat():
    NK = [(0, 0.55, 1.35), (0, 0.72, 1.85), (0, 0.45, 2.35), (0, -0.1, 2.52), (0, -0.62, 2.42)]; G = [(0.12, 0.2, 1.05), (0.2, -0.3, 0.72), (0.2, -0.4, 0.1)]
    B = [('hips', NK[0], NK[1], 'root'), ('neck', NK[1], NK[2], 'hips'), ('neck2', NK[2], NK[3], 'neck'), ('head', NK[3], NK[4], 'neck2'), ('tail_0', NK[0], (0, 0.1, 1.05), 'hips'), ('leg.*', G[0], G[1], 'tail_0'), ('shin.*', G[1], G[2], 'leg.*'), ('wing.*', (0.1, 0.35, 2.1), (0.75, 0.0, 1.95), 'neck')]
    def flesh(bl, tb):
        P = curve(NK, 13); R_ = [0.17, 0.18, 0.19, 0.19, 0.18, 0.17, 0.155, 0.14, 0.135, 0.135, 0.14, 0.15, 0.16]
        for i in range(12): tb(P[i], P[i + 1], R_[i], R_[i + 1], 3)
        bl((0, -0.72, 2.42), 0.19, 0.95, 1.35, 0.8); bl((0, -0.95, 2.36), 0.12, 1, 1.2, 0.7); tb(NK[0], (0, 0.1, 1.05), 0.15, 0.13); bl((0, 0.12, 1.02), 0.15, 1.1, 1, 1)
    o = Own('underbat', B, flesh, soft=['hips', 'neck', 'neck2', 'head', 'tail_0'], voxel=0.018, ratio=0.14); tg = o.tg
    for s, x in SIDES:
        # the hood: a broad sheet from the neck's whole curve, drawn forward to a tip on each side
        E = line((0.05 * s, 0.5, 1.45), (0.62 * s, 0.28, 1.5), (0.92 * s, -0.12, 1.9), (0.66 * s, -0.4, 2.3), (0.08 * s, -0.5, 2.38)); I = line((0.03 * s, 0.62, 1.42), (0.05 * s, 0.68, 1.75), (0.05 * s, 0.6, 2.1), (0.05 * s, 0.2, 2.42), (0.03 * s, -0.42, 2.44))
        o.sheet(E, I, 14, 7, WING, [f'wing.{x}'], th=0.018, camber=-0.12, up=(0, 1, 0.3), scallop=0.13, ribs=4, name='hood' + x)
        for t in (0.25, 0.5, 0.75): a, b_ = I(t), E(t); o.path([a, a.lerp(b_, 0.5) + V((0, 0.12, 0.03)), b_ + (b_ - a) * 0.1], [0.045, 0.034, 0.012], SKIN, f'wing.{x}', sides=6)
        P = curve([(0.1 * s, 0.15, 1.05), (0.2 * s, -0.12, 1.0), (0.26 * s, -0.36, 0.72), (0.22 * s, -0.42, 0.4), (0.2 * s, -0.5, 0.2)], 10); o.path(P, [0.08, 0.075, 0.07, 0.062, 0.055, 0.048, 0.042, 0.038, 0.036, 0.034], LEG, [f'leg.{x}'] * 5 + [f'shin.{x}'] * 5); d = (P[-1] - P[-3]).normalized(); o.ball(P[-1] + d * 0.12, (0.075, 0.075, 0.19), GLOW, f'shin.{x}', V((0, 0, -1)).rotation_difference(d), 1, 9, 8)
        P = curve([(0.1 * s, 0.35, 1.3), (0.22 * s, 0.4, 1.05), (0.3 * s, 0.2, 0.86), (0.32 * s, 0.02, 0.95)], 8); o.path(P, [0.05, 0.045, 0.04, 0.036, 0.032, 0.028, 0.02, 0.008], LEG, 'hips', sides=6)
        for k in range(3): tg((0.04 * s * (k + 1), -1.0 + 0.05 * k, 2.32), (0.1 * s, -0.4, -1), 0.075, 0.018, TOOTH, 'head', rings=4)
        tg((0.12 * s, -0.7, 2.5), (0.5 * s, 0.8, 0.7), 0.26, 0.05, SKIN, 'head', flat=0.4)
    tg((0, 0.1, 1.02), (0, 0.6, -0.8), 0.6, 0.09, LEG, 'tail_0', bend=V((0, 0.8, 0.2)), bendk=0.8, rings=8); [o.ball((0, y, z), (0.05, 0.075, 0.03), FUR, b, g=1, seg=8, rings=5) for y, z, b in ((-0.72, 2.57, 'head'), (-0.45, 2.6, 'head'), (-0.15, 2.655, 'neck2'), (0.15, 2.62, 'neck2'))]
    def paint(p):
        sk = p.hide(rgb(12, 60, 40), rgb(44, 138, 88), rgb(120, 206, 130), 5.0) * p.occ; st = ss(0.4, 0.7, np.sin(p.y * 22 + 3 * p.noise(4.0))); sk = mix(sk, rgb(14, 70, 66), st * ss(2.2, 2.5, p.z) * 0.55); sk = mix(sk, rgb(60, 44, 74) * p.occ, ss(1.7, 1.2, p.z) * 0.8); sk = mix(sk, rgb(214, 130, 40), np.exp(-(((p.ax - 0.15) / 0.05) ** 2 + ((p.y + 0.8) / 0.12) ** 2 + ((p.z - 2.46) / 0.03) ** 2)) * 0.8)
        n = p.noise(5.0, 3, 8); glow = mix(rgb(255, 130, 90), rgb(230, 70, 170), ss(0.35, 0.65, n)); glow = mix(glow, rgb(250, 200, 100), ss(0.62, 0.75, p.noise(9.0, 2, 3)) * 0.8); rim = mix(rgb(40, 190, 150), rgb(20, 120, 90), ss(0.2, 0.0, p.g)); wg = mix(rim, glow, ss(0.12, 0.42, p.g)); wg = mix(rgb(24, 104, 70) * p.occ, wg, ss(0.35, -0.1, p.nrm[..., 1:2])) * (0.8 + 0.2 * p.occ)
        return p.layer(sk, ((WING, wg), (LEG, p.hide(rgb(30, 20, 40), rgb(78, 58, 90), rgb(130, 104, 140), 6.0) * p.occ), (FUR, rgb(90, 220, 190) * one(p)), (TOOTH, p.horn(rgb(190, 180, 160), rgb(240, 236, 220), rgb(255, 255, 250))), (GLOW, mix(rgb(255, 60, 170), rgb(255, 190, 230), ss(0.2, 0.9, p.noise(5.0))) * one(p)), (EYE, rgb(255, 170, 60) * one(p))))
    o.paint(paint, glow=(GLOW,), strength=0.55); flyer(o, [('wing', 1, 0), ('leg', 0.35, 0.2), ('shin', 0.3, 0.35)], ['tail_0'], tamp=6, idle_flap=12, run_flap=26, fall=0.85, lie=30, bob=0.09, idle_beats=2, tail_ax=X_)


@form
def frayer():
    ST = [(0, 0.0, 0.3), (0, 0.06, 0.85), (0, 0.1, 1.3), (0, 0.0, 1.7), (0, -0.2, 1.95)]
    B = [('hips', (0, 0, 0.2), (0, 0.02, 0.55), 'root'), ('stem_0', (0, 0.02, 0.55), ST[2], 'hips'), ('stem_1', ST[2], ST[3], 'stem_0'), ('head', ST[3], (0, -0.45, 1.95), 'stem_1'), ('jaw', (0, -0.25, 1.72), (0, -0.62, 1.5), 'head'), ('arm.*', (0.1, 0.05, 1.12), (0.6, -0.05, 1.12), 'stem_0'), ('vine.*', (0.6, -0.05, 1.12), (1.2, -0.25, 0.85), 'arm.*'), ('root.*', (0.2, -0.1, 0.2), (0.75, -0.3, 0.02), 'hips'), ('petal.*', (0.1, -0.12, 1.85), (0.8, -0.2, 2.1), 'head')]
    def flesh(bl, tb): tb((0, 0, 0.2), ST[1], 0.24, 0.12, 6); tb(ST[1], ST[2], 0.12, 0.09, 5); tb(ST[2], ST[3], 0.09, 0.085, 5); tb(ST[3], ST[4], 0.085, 0.12, 4); bl((0, 0, 0.18), 0.23, 1.1, 1.1, 0.6); bl((0, -0.22, 1.86), 0.17, 1.05, 0.9, 1.0)
    o = Own('frayer', B, flesh, soft=['hips', 'stem_0', 'stem_1', 'head'], voxel=0.02, ratio=0.12); tg = o.tg
    def petal(c, u, L, W, back, bone, pid=WING, n=9, m=7, y0=-0.2, cup=0.16):       # a broad round leaf from c along u, cupped forward
        u = V(u).normalized(); w = V((u.z, 0, -u.x)); vs, gs, fs = [], [], []
        for sd in (0, 1):
            for i in range(n):
                t = i / (n - 1); r = W * math.sin(math.pi * min(1, 0.06 + 0.9 * t ** 0.72)) ** 0.6
                for j in range(m): v = 2 * j / (m - 1) - 1; vs.append(V(c) + u * (L * t) + w * (r * v) + V((0, y0 * 0 + back * t + cup * (v * v * 0.8 - 0.25) * -1 * math.sin(math.pi * t) + (0.022 if sd else -0.0) + 0.02 * math.sin(v * 7 + t * 5) * t, 0))); gs.append(t)
        q = lambda i, j, k: k * n * m + i * m + j
        for i in range(n - 1):
            for j in range(m - 1): fs += [(q(i, j, 0), q(i, j + 1, 0), q(i + 1, j + 1, 0), q(i + 1, j, 0))[::-1], (q(i, j, 1), q(i, j + 1, 1), q(i + 1, j + 1, 1), q(i + 1, j, 1))]
        for i in range(n - 1): fs += [(q(i, 0, 0), q(i + 1, 0, 0), q(i + 1, 0, 1), q(i, 0, 1)), (q(i, m - 1, 0), q(i, m - 1, 1), q(i + 1, m - 1, 1), q(i + 1, m - 1, 0))]
        for j in range(m - 1): fs += [(q(n - 1, j, 0), q(n - 1, j + 1, 0), q(n - 1, j + 1, 1), q(n - 1, j, 1))]
        o.bits.add(vs, fs, pid, gs, bone)
    petal((0, -0.12, 1.92), (0, 0, 1), 1.05, 0.52, 0.12, 'head')
    for s, x in SIDES:
        petal((0.05 * s, -0.2, 1.82), (1 * s, 0, 0.1), 1.18, 0.68, 0.02, f'petal.{x}', cup=0.2)
        tg((0.07 * s, -0.36, 1.98), (0.9 * s, -0.5, 0.35), 0.34, 0.12, FUR, 'head', flat=0.4, rings=6, profile=lambda t: 0.6 + 1.1 * t - 1.6 * t ** 2.2)       # the throat's own small petals
        tg((0.07 * s, -0.4, 1.76), (0.35 * s, -1, -0.5), 0.36, 0.05, HORN, 'jaw', bend=V((-0.4 * s, -0.2, 0.9)), bendk=1.6, rings=7)
        P = curve([(0.1 * s, 0.05, 1.12), (0.42 * s, 0.05, 1.22), (0.78 * s, -0.1, 1.1), (1.05 * s, -0.25, 0.95), (1.25 * s, -0.42, 0.62)], 11); o.path(P, [0.07, 0.066, 0.06, 0.056, 0.052, 0.048, 0.043, 0.038, 0.03, 0.02, 0.005], LEG, [f'arm.{x}'] * 6 + [f'vine.{x}'] * 5, sides=7)
        for i in range(1, 10): tg(P[i], (0.1 * s, 0.3 * (-1) ** i, 1 if i % 3 else -1), 0.12, 0.035, SPIKE, f'arm.{x}' if i < 6 else f'vine.{x}', rings=3, sides=5)
        for k, (dx, dy, L) in enumerate(((1, -0.75, 1.05), (1, 0.55, 0.95), (0.35, -1, 0.8))): P = curve([(0.16 * dx * s, 0.16 * dy, 0.24), (0.5 * dx * s * L, 0.5 * dy * L, 0.24), (0.82 * dx * s * L, 0.82 * dy * L, 0.1), (1.1 * dx * s * L, 1.1 * dy * L, 0.0)], 9); o.path(P, [0.13, 0.135, 0.13, 0.115, 0.095, 0.075, 0.052, 0.028, 0.004], HEAD, f'root.{x}' if k == 0 else 'hips', sides=7)
    for k in range(7): a = TAU * (k + 0.5) / 7; d = V((math.sin(a), math.cos(a), 0.42)); tg(d * 0.14 + V((0, 0, 0.24)), d, 0.98, 0.21, SHELL, 'hips', flat=0.12, rings=7, bend=V((0, 0, -1)), bendk=0.8, profile=lambda t: 0.6 + 1.3 * t - 1.85 * t ** 2.1)
    tg((0, -0.38, 1.78), (0, -0.6, -1), 0.5, 0.055, FUR, 'jaw', rings=7, bend=V((0, 0.4, -1)), bendk=0.7); o.ball((0, -0.4, 1.88), (0.1, 0.1, 0.11), MOUTH, 'head', g=0.6); o.ball((0, -0.38, 2.02), (0.085, 0.13, 0.065), FUR, 'head', rot(X_, 0.5), 0.9); [o.ball((0.05 * s, -0.49, 1.93), (0.02, 0.015, 0.02), EYE, 'head', g=1, seg=7, rings=5) for s in (1, -1)]
    COATS['frayer'] = {'white': coat(leaf=((74, 12, 62), (150, 36, 122), (214, 96, 176)), stem=((66, 18, 60), (150, 50, 124), (206, 120, 180)), rim=(250, 246, 240), mid=(255, 226, 226), spot=(176, 20, 54), core=(214, 40, 84), lip=(250, 240, 210)), 'gold': coat(leaf=((40, 60, 20), (96, 130, 40), (170, 190, 80)), stem=((30, 70, 24), (62, 134, 52), (140, 196, 90)), rim=(250, 180, 70), mid=(246, 150, 70), spot=(150, 60, 30), core=(120, 150, 40), lip=(150, 220, 110))}
    base = coat(leaf=((14, 66, 20), (46, 146, 44), (130, 210, 86)), stem=((40, 60, 40), (110, 142, 92), (190, 206, 160)), rim=(196, 240, 200), mid=(150, 190, 250), spot=(30, 26, 150), core=(50, 60, 220), lip=(222, 214, 255))
    def paint(p, C=base):
        st = p.hide(*C['stem'], 5.0) * p.occ; a = np.arctan2(p.x, -p.y); st = st * (0.78 + 0.25 * ss(-0.4, 0.6, np.sin(a * 9))); st = mix(st, C['leaf'][1] * p.occ, ss(1.0, 1.5, p.z) * 0.6)
        sp = ss(0.55, 0.62, p.noise(26.0, 1, 3)); pt = mix(C['core'], C['mid'], ss(0.1, 0.5, p.g)); pt = mix(pt, C['rim'], ss(0.5, 0.95, p.g)); pt = mix(pt, C['spot'], sp * ss(1.0, 0.5, p.g) * 0.85); pt = pt * (0.72 + 0.28 * p.occ); lf = mix(mix(C['leaf'][0], C['leaf'][1], ss(0.0, 0.5, p.g)), C['leaf'][2], ss(0.6, 1.0, p.g)) * (0.8 + 0.25 * p.noise(5.0)) * (0.55 + 0.45 * p.occ)
        rt_ = mix(C['stem'][1], rgb(112, 96, 50), ss(0.2, 0.7, p.g)) * (0.8 + 0.3 * p.strands(8.0, 4, (0.3, 0.3, 1), 22)) * p.occ
        return p.layer(st, ((WING, pt), (SHELL, lf), (LEG, C['leaf'][1] * (0.7 + 0.4 * p.noise(6.0)) * p.occ), (HEAD, rt_), (SPIKE, mix(C['leaf'][1], rgb(240, 226, 180), ss(0.2, 0.8, p.g))), (FUR, mix(C['core'], C['lip'], ss(0.1, 0.5, p.g)) * (0.6 + 0.4 * p.occ)), (HORN, p.horn(rgb(120, 90, 50), rgb(226, 196, 120), rgb(255, 246, 214))), (MOUTH, rgb(40, 8, 50) * one(p)), (EYE, rgb(255, 230, 120) * one(p))))
    o.paint(paint, strength=0.5); crawler(o, [('arm', 1, 0), ('vine', 0.8, -0.15), ('root', 0.4, 0.3), ('petal', 0.12, 0.1)], ['stem_0', 'stem_1'], jaw='jaw', tamp=5, idle=7, swing=18, bob=0.02, fall=0.05, lie=0, roll=0, sway=2, tail_ax=Y_, rear=8, spread=30, lunge=0.3)
    droop(o, {'stem_0': 34, 'stem_1': 44, 'head': 30})
def droop(o, bends):      # a rooted thing dies by bowing over: its death's last bends laid on the stem
    act = bpy.data.actions['Death']; o.rig.animation_data.action = act
    if act.slots: o.rig.animation_data.action_slot = act.slots[0]
    f0, f1 = act.frame_range; o.rig.data.pose_position = 'POSE'
    for f in range(int(f0), int(f1) + 1, 3):
        k = float(ss(0.1, 0.8, (f - f0) / (f1 - f0)))
        for n, deg in bends.items(): pb = o.rig.pose.bones[n]; pb.rotation_mode = 'QUATERNION'; q = o.rig.data.bones[n].matrix_local.to_quaternion(); pb.rotation_quaternion = q.inverted() @ Quaternion(V((1, 0.25, 0)).normalized(), rad(deg * k)) @ q; pb.keyframe_insert('rotation_quaternion', frame=f)
    o.rig.animation_data.action = None; o.rig.data.pose_position = 'REST'
    for pb in o.rig.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0)


@form
def proteanhorror():
    T = [(0, 0.3, 0.3), (0, 0.8, 0.14), (0, 1.35, 0.09), (0, 1.9, 0.1)]; A = [(0.42, -0.1, 1.45), (0.78, -0.02, 0.85), (0.82, -0.32, 0.1)]
    B = [('hips', (0, 0.25, 0.35), (0, 0.05, 0.95), 'root'), ('chest', (0, 0.05, 0.95), (0, -0.05, 1.5), 'hips'), ('head', (0, -0.1, 1.55), (0, -0.75, 1.6), 'chest'), ('jaw', (0, -0.3, 1.25), (0, -0.8, 1.05), 'head')] + [(f'tail_{i}', T[i], T[i + 1], f'tail_{i - 1}' if i else 'hips') for i in range(3)] + [('arm.*', A[0], A[1], 'chest'), ('fore.*', A[1], A[2], 'arm.*'), ('side.*', (0.2, 0.25, 0.2), (1.1, 0.5, 0.05), 'hips')]
    def flesh(bl, tb):
        tb((0, 0.22, 0.22), (0, 0.05, 1.0), 0.33, 0.3, 6); bl((0, 0.05, 1.3), 0.42, 1.15, 0.95, 0.95); tb(T[0], T[1], 0.24, 0.1)
        bl((0, -0.22, 1.72), 0.36, 1.0, 1.25, 0.85); bl((0, -0.6, 1.72), 0.24, 1.2, 1.0, 0.7); bl((0, -0.38, 1.18), 0.27, 1.1, 1.3, 0.6); bl((0, -0.68, 1.42), 0.24, 1.15, 1.5, 0.95, neg=True, stiff=4)
        for s in (1, -1): bl((0.46 * s, 0.0, 1.45), 0.27, 1.05, 1, 1); tb((0.5 * s, 0, 1.42), (0.78 * s, 0.02, 0.88), 0.26, 0.16, 6); bl((0.66 * s, -0.02, 1.2), 0.25, 1, 1.05, 1.3); tb((0.78 * s, 0.02, 0.88), (0.82 * s, -0.24, 0.2), 0.15, 0.1, 6); bl((0.82 * s, -0.36, 0.09), 0.13, 1.1, 1.5, 0.6); tb((0.2 * s, 0.2, 0.2), (0.6 * s, 0.4, 0.14), 0.19, 0.09, 5); None
    o = Own('proteanhorror', B, flesh, soft=['hips', 'chest', 'head', 'jaw', 'tail_0', 'tail_1', 'tail_2', 'arm.L', 'arm.R', 'fore.L', 'fore.R', 'side.L', 'side.R'], voxel=0.022, ratio=0.15); tg = o.tg
    o.ball((0, -0.42, 1.44), (0.27, 0.32, 0.2), MOUTH, 'head', g=0.2); o.path(curve([(0, 0.3, 0.28), (0, 0.85, 0.17), (0, 1.5, 0.1), (0.1, 2.3, 0.03)], 11), [0.22, 0.225, 0.21, 0.19, 0.165, 0.14, 0.115, 0.09, 0.062, 0.033, 0.005], FUR, ['tail_0'] * 3 + ['tail_1'] * 4 + ['tail_2'] * 4)
    for s, x in SIDES: o.path([V((q.x * s, q.y, q.z)) for q in curve([(0.08, 0.2, 0.24), (0.55, 0.4, 0.17), (1.1, 0.5, 0.1), (1.65, 0.4, 0.03)], 10)], [0.2, 0.2, 0.185, 0.165, 0.14, 0.115, 0.09, 0.065, 0.035, 0.005], FUR, f'side.{x}')
    for s, x in SIDES:
        for k in range(4): u = k / 3; tg((s * (0.07 + 0.2 * math.sin(u * 1.5)), -0.82 + 0.34 * u * u, 1.62), (0.05 * s, -0.15, -1), 0.27 - 0.05 * u, 0.045, TOOTH, 'head', rings=5); tg((s * (0.06 + 0.2 * math.sin(u * 1.5)), -0.74 + 0.34 * u * u, 1.2), (0.05 * s, -0.2, 1), 0.23 - 0.03 * u, 0.042, TOOTH, 'jaw', rings=5)
        tg((0.23 * s, -0.52, 1.16), (0.5 * s, -0.4, 1), 0.66, 0.075, HORN, 'jaw', bend=V((-0.3 * s, 0.2, 1)), bendk=0.8, rings=7)       # the tusks standing past its lip
        for k in range(3): tg((0.82 * s + 0.09 * (k - 1), -0.48, 0.09), (0.15 * (k - 1), -1, 0.15), 0.2, 0.045, HORN, f'fore.{x}', rings=4, bend=V((0, 0, -1)), bendk=1.0)
        tg((0.7 * s, 0.05, 1.55), (0.7 * s, 0.5, 0.8), 0.24, 0.07, HORN, f'arm.{x}', sides=5, rings=4)
    for x, y, z, L, w, d in ((0, -0.72, 1.86, 0.34, 0.085, (0, -0.2, 1)), (0.12, -0.42, 1.98, 0.42, 0.11, (0.3, 0.25, 1)), (-0.12, -0.42, 1.98, 0.48, 0.115, (-0.25, 0.2, 1)), (0, -0.18, 2.0, 0.6, 0.13, (0.05, 0.35, 1)), (0.17, -0.02, 1.95, 0.42, 0.1, (0.45, 0.6, 1)), (-0.17, -0.02, 1.95, 0.36, 0.1, (-0.45, 0.6, 1)), (0, 0.22, 1.72, 0.36, 0.1, (0, 1, 0.9)), (0, 0.4, 1.4, 0.3, 0.09, (0, 1, 0.6))): tg((x, y, z - 0.1), d, L, w, HORN, 'head' if y < 0.1 else 'chest', sides=4, rings=4, flat=0.55, profile=lambda t: 1 - 0.55 * t ** 2)
    COATS['proteanhorror'] = {'black': coat(skin=((14, 14, 30), (46, 50, 82), (96, 98, 140)), tip=(150, 16, 24), gum=(214, 30, 28), horn=((150, 80, 30), (236, 176, 100), (255, 232, 176)))}
    base = coat(skin=((126, 84, 124), (222, 196, 216), (255, 246, 250)), tip=(196, 140, 180), gum=(206, 110, 130), horn=((110, 76, 40), (204, 172, 116), (250, 236, 196)))
    def paint(p, C=base):
        sk = p.hide(*C['skin'], 4.0) * p.occ; mus = ss(0.03, 0.01, np.abs(np.abs(np.sin(p.z * 13)) - 0.02)) * ss(0.3, 0.7, p.front) * (p.ax < 0.24) * ss(0.4, 0.6, p.z) * ss(1.1, 1.0, p.z); sk = mix(sk, C['skin'][0], mus * 0.5); sk = mix(sk, C['tip'] * p.occ, ss(0.9, 1.7, p.y) * 0.8 + ss(0.85, 1.25, p.ax) * 0.8); sk = mix(sk, C['gum'] * (0.6 + 0.4 * p.occ), ss(-0.42, -0.62, p.y) * ss(0.36, 0.24, np.abs(p.z - 1.42)) * (p.ax < 0.42)); sk = mix(sk, C['tip'], ss(0.6, 0.72, p.noise(5.0, 2, 9)) * 0.35)
        return p.layer(sk, ((HORN, p.horn(*C['horn'])), (TOOTH, p.horn(C['horn'][1], rgb(246, 232, 200), rgb(255, 255, 246))), (FUR, mix(p.hide(*C['skin'], 4.0), C['tip'] * one(p), ss(0.3, 1, p.g)) * (0.75 + 0.25 * p.occ)), (MOUTH, rgb(66, 6, 16) * one(p)), (EYE, C['gum'] * one(p))))
    o.paint(paint, glow=()); crawler(o, [('arm', 1, 0), ('fore', -0.45, 0.1), ('side', 0.35, 0.3)], ['tail_0', 'tail_1', 'tail_2'], jaw='jaw', tamp=12, idle=3, swing=28, bob=0.05, fall=0.28, lie=46, roll=8, spread=34, rear=14)


def warhound():
    import outbeasts as OB
    OB.SRC, OB.OUT = args[0], OUT; from outbeasts import Beast, furs, locks, horns, local, socket
    b = Beast('Wolf', 'warhound', [(0, -1.05, 1.75), (0, -1.4, 1.9), (0, -1.7, 2.02), (0, -1.95, 2.05)], (0, -0.96, -0.28), [(-0.95, 1.5, 0.5, 0.95, 1, 1.12), (-0.3, 1.5, 0.42, 0.95, 1.5, 1.05), (0.45, 1.56, 0.38, 0.95, 1.2, 1.0), (-1.2, 1.7, 0.42, 1.05, 0.95, 1.1)], (0.34, (0.24, 0.16, 0.14), (0.26, 0.15, 0.13)), (0, 0.95, 1.65), u=0.7, throat=(0.46, 0.34), head_len=0.5, voxel=0.045, ratio=0.12); hp, tg = b.hp, b.tg; HK = 1.0
    P_ = OB
    def hd(h):
        h(0, 0, 0.05, 0.42, 1.05, 1, 0.98); h(0.4, 0, -0.05, 0.31, 1.05, 1.1, 0.95); h(0.8, 0, -0.1, 0.24, 1.0, 1.1, 0.9); h(1.0, 0, -0.06, 0.18, 1.0, 0.9, 0.9); h(0.6, 0, -0.4, 0.17, 1.15, 1.9, 0.62)
        for s in (1, -1): h(0.15, 0.3 * s, -0.12, 0.24, 0.8, 1.1, 1.1); h(0.4, 0.2 * s, 0.18, 0.13, 1.0, 1.4, 0.7)
    b.u *= 1.3; b.head(hd, voxel=0.045, ratio=0.13)
    # the mask: plates of bone down the brow and nose, over the cheeks and under the jaw, a collar of tusks behind it
    def plate(f, x, u, r, t=0.0, s=1): K.ellipsoid(b.bits, hp(f, x, u), tuple(q * b.u for q in r), OB.PLATE, 'Head', rot=Quaternion(V((0, 1, 0)), t) @ b.q, seg=12, rings=8, g=0.7)
    plate(0.05, 0, 0.32, (0.27, 0.42, 0.2)); plate(0.5, 0, 0.13, (0.2, 0.46, 0.13)); plate(0.88, 0, 0.0, (0.17, 0.28, 0.13)); K.ellipsoid(b.bits, hp(1.12, 0, 0.0), tuple(q * b.u for q in (0.12, 0.08, 0.09)), OB.NOSE, 'Head', seg=9, rings=6); plate(0.75, 0, -0.52, (0.2, 0.36, 0.08))
    for s in (1, -1):
        plate(0.1, 0.34 * s, -0.2, (0.09, 0.4, 0.17), 0.1 * s); plate(0.6, 0.17 * s, -0.06, (0.08, 0.42, 0.12)); tg(hp(0.3, 0.12 * s, 0.24), X * s + b.up * 0.35 - b.hf * 0.25, 0.42, 0.11, OB.PLATE, flat=0.5); tg(hp(0.1, 0.22 * s, 0.4), b.up + X * s * 0.35 - b.hf * 0.5, 0.62, 0.1, OB.SPIKE); tg(hp(0.4, 0.13 * s, 0.24), b.up + X * s * 0.2 - b.hf * 0.4, 0.34, 0.07, OB.SPIKE); tg(hp(0.55, 0.22 * s, -0.5), -b.up * 0.8 + X * s * 0.6, 0.2, 0.06, OB.SPIKE)
        for k in range(6): a = 0.25 + 2.5 * k / 5; d = X * s * math.sin(a) + b.up * math.cos(a); tg(hp(-0.5, 0, -0.05) + d * 0.5 * b.u, d + b.hf * 0.45, 0.85 - 0.05 * k, 0.13, OB.SPIKE, 'Neck3', bend=b.hf, bendk=0.9)
        for f in (0.98, 0.75, 0.5): tg(hp(f, 0.14 * s, -0.22), -b.up, 0.16 if f > 0.9 else 0.11, 0.035, OB.TOOTH, rings=4); tg(hp(f - 0.05, 0.13 * s, -0.4), b.up, 0.13, 0.032, OB.TOOTH, rings=4)
    b.eye(0.42, 0.24, 0.08, 0.075)
    K.lathe(b.bits, hp(-0.42, 0, -0.05), b.hf, [(-0.1 * b.u, 0.4 * b.u), (-0.1 * b.u, 0.56 * b.u), (0.1 * b.u, 0.54 * b.u), (0.1 * b.u, 0.4 * b.u)], OB.PLATE, 'Neck3', sides=16)
    b.u /= 1.3
    # the coat: ragged black locks down the neck, chest and flanks; the red saddle with its bone edge; red bindings
    b.rows([(-1.55, -0.9, 7, 2.05, 1.95, 0.55, 0.2), (-1.5, -0.7, 8, 1.8, 1.7, 0.55, 0.2), (-1.4, -0.4, 8, 1.55, 1.35, 0.5, 0.19), (-0.3, 0.8, 8, 1.4, 1.5, 0.42, 0.17), (0.2, 0.95, 6, 1.75, 1.75, 0.4, 0.17)], out=0.3); b.back([-1.6, -1.4, -1.2, -1.0], 0.5, 0.17, OB.FUR, d=(0, 0.9, 0.7), flat=0.5)
    vs, gs, fs = [], [], []; n, m = 10, 13
    for i in range(n):
        y = -0.7 + 1.25 * i / (n - 1)
        for j in range(m): a = -1.25 + 2.5 * j / (m - 1); d = V((math.sin(a), 0, math.cos(a))); c = K.hit(b.bt, V((0, y, 1.5)) + d * 3, -d)[0]; vs.append((c or V((0, y, 1.5)) + d * 0.4) + d * 0.045); gs.append(1.0 if i in (0, n - 1) or j in (0, m - 1) else 0.4)
    fs = [(i * m + j, i * m + j + 1, i * m + m + j + 1, i * m + m + j) for i in range(n - 1) for j in range(m - 1)]; b.bits.add(vs + [v - V((0, 0, 0.03)) for v in vs], fs + [tuple(q + n * m for q in f)[::-1] for f in fs], OB.FIN, gs * 2, [b.near(v) for v in vs] * 2)
    for y in (-0.78, 0.6): N.girdle(b.bits, b.bt, 0, 0, 0.1, 0.03, OB.PLATE, 'Torso') if 0 else [tg(b.top(y, 0.2) and V((0.2 * s, y, b.top(y, 0.2).z)), (s * 0.7, 0.3 * (1 if y > 0 else -1), 0.6), 0.6, 0.15, OB.SPIKE, b.near(V((0, y, 1.8)))) for s in (1, -1)]
    tg(V((0, -0.72, b.top(-0.72).z - 0.05)), (0, 0.35, 1), 1.0, 0.45, OB.FIN, 'Torso2', flat=0.35, rings=6, profile=lambda t: 1 - t ** 2.2)
    for k_, f in b.foot.items():
        bone = ('FrontLowerLeg.' if 'Front' in k_ else 'BackLowerLeg.') + k_[-1]
        for dz in (0.16, 0.25, 0.34): c = V((f.x, f.y + 0.02, f.z + dz)); r = max((K.hit(b.bt, c + V((math.cos(a), math.sin(a), 0)) * 0.7, -V((math.cos(a), math.sin(a), 0)))[0] - c).length if K.hit(b.bt, c + V((math.cos(a), math.sin(a), 0)) * 0.7, -V((math.cos(a), math.sin(a), 0)))[0] else 0 for a in (0.7, 2.4, 3.9, 5.5)); r = min(max(r, 0.09), 0.2); K.lathe(b.bits, c - V((0, 0, 0.045)), V((0, 0, 1)), [(0, r - 0.03), (0, r + 0.004), (0.045, r + 0.018), (0.09, r + 0.004), (0.09, r - 0.03)], OB.SKIN, bone, sides=11)
    b.toes(3, 0.06, claw=0.24); P, T = b.tail(0.2, prof=lambda t: 1 - 0.7 * t, pid=OB.FUR)
    for i in range(1, 11):
        for a in (0.4, 2.2, 4.3): tg(P[i], (math.cos(a) * 0.5, 1, math.sin(a) * 0.4 - 0.3), 0.8, 0.2, OB.FUR, T[min(len(T) - 1, i * len(T) // 12)], b.hair, flat=0.5, rings=5)
    BK = ((14, 12, 18), (46, 42, 54), (104, 98, 116))
    def paint(p):
        c = furs(p, BK); leg = ss(1.05, 0.75, p.z) * ss(0.12, 0.2, p.ax); c = mix(c, p.hide(rgb(46, 42, 52), rgb(112, 106, 118), rgb(168, 160, 170), 6.0) * p.occ, leg * 0.85)
        bone = horns(p, ((110, 66, 46), (214, 170, 138), (250, 224, 196))); red = p.hide(rgb(70, 12, 10), rgb(168, 40, 28), rgb(224, 96, 62), 3.0) * p.occ; red = mix(red, rgb(236, 206, 176) * p.occ, ss(0.6, 0.85, p.g) * 0.75 * (p.z < 9)); red = mix(red, rgb(50, 8, 8), ss(0.5, 0.8, np.sin(p.y * 16 + 4 * p.noise(3.0))) * 0.35)
        hc = mix(c, p.hide(rgb(120, 66, 50), rgb(206, 148, 116), rgb(244, 204, 172), 4.0) * p.occ, ss(0.3, 0.45, list(local(p, b))[0]))
        return p.layer(c, ((OB.HEAD, hc), (OB.FUR, locks(p, BK)), (OB.PLATE, p.hide(rgb(120, 74, 52), rgb(214, 160, 128), rgb(248, 214, 186), 4.0) * p.occ), (OB.SPIKE, bone), (OB.FIN, red), (OB.SKIN, p.hide(rgb(110, 22, 10), rgb(214, 66, 30), rgb(250, 130, 70)) * p.occ), (OB.TOOTH, horns(p, ((180, 160, 130), (240, 230, 206), (255, 252, 240)))), (OB.NOSE, rgb(20, 16, 20) * one(p)), (OB.NAIL, horns(p, ((60, 56, 64), (150, 146, 152), (236, 232, 230)))), (OB.EYE, rgb(130, 230, 255) * one(p))))
    b.paint(paint, strength=0.5)
FORMS['warhound'] = warhound
FORMS['moragg'] = lambda: deathwatcher(True)


@form
def ruinsdweller():       # (Northrend's: what Eck bred in Gundrak's drowned halls)
    B = [('hips', (0, 0.35, 1.2), (0, -0.1, 1.25), 'root'), ('chest', (0, -0.1, 1.25), (0, -0.5, 1.45), 'hips'), ('head', (0, -0.42, 1.5), (0, -1.2, 1.5), 'chest'), ('jaw', (0, -0.55, 1.3), (0, -1.25, 1.12), 'head'),
         ('tail1', (0, 0.6, 1.25), (0, 1.1, 1.4), 'hips'), ('tail2', (0, 1.1, 1.4), (0, 1.48, 1.8), 'tail1'), ('tail3', (0, 1.48, 1.8), (0, 1.6, 2.4), 'tail2'),
         ('thigh.*', (0.34, 0.35, 1.2), (0.55, 0.02, 0.82), 'hips'), ('shin.*', (0.55, 0.02, 0.82), (0.58, 0.42, 0.36), 'thigh.*'), ('foot.*', (0.58, 0.42, 0.36), (0.62, -0.05, 0.08), 'shin.*'),
         ('arm.*', (0.36, -0.32, 1.12), (0.56, -0.2, 0.74), 'chest'), ('hand.*', (0.56, -0.2, 0.74), (0.46, -0.72, 0.52), 'arm.*')]
    def flesh(bl, tb):
        bl((0, 0.3, 1.2), 0.46, 0.95, 1.15, 0.9); bl((0, -0.12, 1.15), 0.46, 0.98, 1.1, 0.95); tb((0, 0.5, 1.22), (0, 1.1, 1.4), 0.27, 0.17); tb((0, 1.1, 1.4), (0, 1.48, 1.8), 0.17, 0.12); tb((0, 1.48, 1.8), (0, 1.6, 2.4), 0.12, 0.05)
        # the head: more than half of it, a high ridged skull running down to a blunt snout, the jaw thrust out below
        bl((0, -0.5, 1.72), 0.5, 0.92, 1.1, 0.88); bl((0, -0.2, 1.86), 0.36, 0.8, 1.2, 0.8); bl((0, -0.88, 1.6), 0.38, 0.92, 1.15, 0.72); bl((0, -1.14, 1.46), 0.25, 1.05, 1.0, 0.66); bl((0, -0.55, 1.22), 0.34, 1.1, 1.1, 0.7); bl((0, -0.98, 1.1), 0.25, 1.35, 1.35, 0.5); bl((0, -1.24, 1.12), 0.17, 1.5, 0.9, 0.55)
        for s in (1, -1):
            bl((0.3 * s, -0.66, 1.9), 0.17, 0.8, 1.7, 0.6, rot=rot(X_, 0.35)); bl((0.33 * s, -0.42, 1.44), 0.24, 0.8, 1.1, 1.1)
            tb((0.3 * s, 0.38, 1.22), (0.55 * s, 0.02, 0.84), 0.29, 0.19); tb((0.55 * s, 0.02, 0.82), (0.58 * s, 0.42, 0.38), 0.17, 0.12); tb((0.58 * s, 0.42, 0.36), (0.62 * s, 0.02, 0.12), 0.125, 0.12); bl((0.62 * s, -0.04, 0.09), 0.17, 1.25, 1.3, 0.5)
            tb((0.34 * s, -0.32, 1.12), (0.56 * s, -0.2, 0.74), 0.125, 0.085); tb((0.56 * s, -0.2, 0.74), (0.46 * s, -0.7, 0.52), 0.085, 0.07); bl((0.45 * s, -0.76, 0.5), 0.1, 1.1, 1.2, 0.6)
        bl((0, -1.12, 1.29), 0.13, 3.2, 2.6, 0.5, neg=True, stiff=4)
    o = Own('ruinsdweller', B, flesh, pos=0.14, voxel=0.024, ratio=0.13, ao=0.3, bias={'head': 1.4}); tg = o.tg
    o.ball((0, -0.95, 1.29), (0.32, 0.36, 0.09), MOUTH, 'head', g=0, seg=14)
    for k in range(9):       # the underbite: long teeth up from the jaw, fewer coming down
        u = (k - 4) / 4; y = -1.36 + 0.42 * u * u; x = 0.3 * u; tg((x, y + 0.03, 1.13), (0.25 * u, -0.25, 1), 0.27 if k % 2 == 0 else 0.19, 0.046, TOOTH, 'jaw', rings=5); k % 2 and tg((x * 0.9, y + 0.09, 1.42), (0.1 * u, -0.1, -1), 0.17, 0.042, TOOTH, 'head', rings=5)
    o.eyes(0.29, -0.86, 1.76, (0.115, 0.115, 0.115), d=(0.85, -0.45, 0.15))
    for s in (1, -1):       # heavy lids and brows, scowling down to the snout
        o.ball((0.33 * s, -0.86, 1.88), (0.13, 0.24, 0.07), HEAD, 'head', rot(X_, 0.45) @ rot(Y_, 0.35 * s), 0.6, 12, 8); o.ball((0.34 * s, -0.82, 1.64), (0.1, 0.19, 0.05), HEAD, 'head', rot(X_, 0.2), 0.3, 12, 8)
        loc = K.hit(o.bt, V((0.29 * s, -0.86, 1.76)) + V((0.85 * s, -0.45, 0.15)).normalized() * 0.6, -V((0.85 * s, -0.45, 0.15)).normalized())[0]; q = V((0.85 * s, -0.45, 0.15)).normalized(); loc and o.ball(loc + q * 0.108, (0.02, 0.022, 0.085), WING2, 'head', V((0, 1, 0)).rotation_difference(q), 0, 8, 6)
    def fin(at, d, L, w, bone, thin=X_): d = V(d).normalized(); o.path([V(at) + d * (L * i / 7 - 0.06) + V((0, 0.12 * L, 0)) * (i / 7) ** 2 for i in range(8)], [max(0.012, w * (0.8 + 1.1 * t - 1.88 * t ** 2.2)) for t in (i / 7 for i in range(8))], WING, bone, sides=7, flat=0.16, n0=V(thin))
    for y, z, L, w in ((-0.72, 2.0, 0.5, 0.19), (-0.38, 2.12, 0.85, 0.25), (0.02, 2.0, 0.8, 0.26)): fin((0, y, z), (0, 0.75, 1), L, w, 'head')
    for s, x in SIDES:
        for dz, L in ((0.75, 1.0), (0.2, 1.05), (-0.35, 0.7)): fin((0.36 * s, -0.24, 1.66), (0.75 * s, 0.8, dz), L, 0.25, 'head', (0.8 * s, -0.75, 0))
        s > 0 and tg((0, 1.59, 2.3), (0, 0.1, 1), 0.5, 0.058, SPIKE, 'tail3', rings=5)
        # a spiked whisker hanging from each side of the snout
        P = curve([(0.24 * s, -1.2, 1.42), (0.36 * s, -1.4, 1.3), (0.38 * s, -1.42, 0.9), (0.34 * s, -1.36, 0.5)], 9); o.path(P, [0.05, 0.05, 0.047, 0.045, 0.045, 0.05, 0.06, 0.06, 0.012], LEG, 'head', sides=7)
        for i in (4, 5, 6, 7): tg(P[i], (s, -0.35, -0.25), 0.17, 0.04, TOOTH, 'head', rings=4); tg(P[i], (-s * 0.6, -0.8, -0.25), 0.15, 0.036, TOOTH, 'head', rings=4)
        for a in (-0.75, 0, 0.75): tg(((0.62 + 0.13 * math.sin(a)) * s, -0.14, 0.08), (math.sin(a) * s, -math.cos(a), 0), 0.38, 0.085, SPIKE, f'foot.{x}', flat=0.6); tg(((0.62 + 0.42 * math.sin(a)) * s, -0.14 - 0.28 * math.cos(a), 0.09), (math.sin(a) * s, -math.cos(a), -0.15), 0.17, 0.045, TOOTH, f'foot.{x}', rings=4)
        for a in (-0.6, 0, 0.6): tg((0.45 * s, -0.8, 0.5), (math.sin(a), -math.cos(a), -0.12), 0.24, 0.034, TOOTH, f'hand.{x}', rings=5, bend=V((0, 0, -1)), bendk=0.4)
    for y, z, b_ in ((0.25, 1.58, 'hips'), (0.55, 1.5, 'hips'), (0.9, 1.52, 'tail1')): fin((0, y, z), (0, 0.8, 1), 0.3, 0.14, b_)
    COATS['ruinsdweller'] = {'blue': coat(skin=((16, 30, 44), (52, 84, 108), (128, 166, 184)), belly=(120, 176, 176), band=(12, 18, 30), fin=((20, 70, 92), (90, 180, 190)), eye=(120, 255, 190))}
    base = coat(skin=((34, 42, 14), (104, 116, 40), (200, 194, 92)), belly=(206, 186, 158), band=(34, 38, 14), fin=((84, 76, 24), (222, 128, 50)), eye=(255, 190, 60))
    def paint(p, C=base):
        n = p.noise(5.0, 3, 6); sk = p.hide(*C['skin'], 2.6); wr = 0.5 + 0.5 * np.sin(p.z * 34 + p.y * 16 + 3 * n); head = ss(-0.3, -0.5, p.y) * ss(1.3, 1.45, p.z); sk = sk * (1 - 0.42 * wr ** 2 * (1 - 0.35 * head)) * (0.72 + 0.4 * n); sk = mix(sk, C['skin'][2] * p.occ, head * ss(0.2, 0.9, p.up) * 0.5)
        sk = mix(sk, C['belly'] * p.occ, ss(0.1, -0.55, p.up) * ss(0.7, 0.85, p.z) * ss(0.45, 0.3, p.ax) * (1 - 0.7 * head) * ss(0.7, 0.4, p.y) * 0.85); sk = mix(sk, C['band'] * p.occ, ss(0.35, 0.7, np.sin(p.y * 15 + p.z * 13 + 2 * n)) * ss(0.55, 0.9, p.y) * 0.75); sk = mix(sk, C['band'] * p.occ, ss(0.4, 0.7, np.sin(p.z * 24 + 2 * n)) * ss(0.4, 0.5, p.ax) * ss(0.9, 0.7, p.z) * 0.45)
        fn = mix(C['fin'][0], C['fin'][1], ss(0.15, 0.95, p.g)) * (0.75 + 0.3 * p.strands(9.0, 5, (1, 0.2, 0.2), 24)) * p.occ
        return p.layer(sk, ((WING, fn), (LEG, mix(C['skin'][1], C['fin'][1], 0.55) * (0.8 + 0.25 * np.sin(p.g * 30)) * p.occ), (SPIKE, mix(C['skin'][1], C['skin'][2], 0.3) * p.occ), (HEAD, mix(C['skin'][0], C['skin'][1], 0.3 + 0.7 * ss(-0.2, 0.9, p.up)) * p.occ), (WING2, rgb(30, 8, 6) * one(p)), (TOOTH, p.horn(rgb(150, 120, 80), rgb(232, 218, 180), rgb(255, 252, 236))), (MOUTH, rgb(70, 16, 20) * one(p)), (EYE, C['eye'] * one(p))))
    o.paint(paint, strength=0.5); crawler(o, [('thigh', 1, 0), ('shin', -0.6, 0.12), ('foot', 0.4, 0.2), ('arm', 0.5, 0.5), ('hand', 0.3, 0.55)], tail=('tail1', 'tail2', 'tail3'), jaw='jaw', idle=3, swing=30, bob=0.06, lunge=0.45, rear=14, fall=0.55, lie=-10, roll=78, tamp=8)


if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    OUT = F.OUT = os.path.abspath(args[1]); X = V((1, 0, 0))
    # (the clips are keyed before the export, so finish() waits for them; the other coats are painted on the same maps)
    done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k)); FORMS[args[2]](); N.finish = fin
    for (name, parts, painter, *r), k in done:
        def every(brush, painter=painter):
            for c, pal in COATS.get(name, {}).items(): K.save_tex(painter(brush, pal), f'{OUT}/{name}-{c}_texture.png')
            return painter(brush)
        fin(name, parts, every, *r, **k)
