# The rare elites' four-legged bodies that no ordinary mob has, in the broad Vanilla WoW style, on the wolf rig of
# Quaternius's Ultimate Animated Animals (KayKit has no quadruped), the wolf's clips kept (as firehound.py):
#
#   fox         slight and low, a needle of a muzzle, great dark-backed ears, thin legs in dark stockings, a brush of a tail as long as its body.
#   mastiff     broad and barrel-chested on thick straight legs; a block of a head with hanging jowls, a pushed-in black
#               nose, a furrowed brow, small folded ears, bare hide over muscle, a short tail.
#   corehound   the Molten Core's: two heads on one vast pair of shoulders, falling away to low haunches; slabs of
#               charred rock over molten flesh, black claws, teeth like a trap, a mane of fire down the back.
#
#   python scripts/blender/rarehounds.py <Wolf.gltf> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Brief: mobs/rarebodies/reference-brief.md, models branch.)
import bpy, math, sys, os, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K, northkit as N
from elemkit import V, Part, BODY, EYE, rgb, mix, ss
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, FORM = os.path.abspath(args[1]), args[2]
NAME = FORM; MAG, CHR = FORM == 'magmadar', FORM == 'chromaggus'     # (the raids' two great core hounds, armoured)
if MAG or CHR: FORM = 'corehound'
assert FORM in ('fox', 'mastiff', 'corehound')
FOX, MAS, CORE = (FORM == f for f in ('fox', 'mastiff', 'corehound')); IRON, HORNS = 13, 14
R = random.Random(7)
rig = K.adopt(args[0], OUT, 'Hound_Rig', 'AnimalArmature'); K.POS = 0.14
B, X = K.blob, V((1, 0, 0))
MANE, CLAW, EAR, NOSE, TOOTH, MOUTH, HEAD, PLATE, TAIL = 3, 4, 6, 7, 8, 9, 10, 11, 12

# ---- The body ----
mb, mbo = K.family('body', 0.03)
TRUNK = {'fox': [(0.62, 1.62, .27, 1, 1.05, 1), (0.25, 1.62, .26, 1, 1.3, 1), (-0.2, 1.6, .29, .95, 1.3, 1), (-0.65, 1.58, .34, .9, 1.1, 1.1), (-0.98, 1.72, .27, .95, 1.0, 1), (-1.1, 1.5, .25, .95, .9, 1)],
         'mastiff': [(0.62, 1.66, .42, 1.08, 1.05, 1), (0.2, 1.6, .42, 1.05, 1.25, .95), (-0.25, 1.62, .47, 1.08, 1.2, 1), (-0.7, 1.62, .58, 1.08, 1.0, 1.08), (-0.95, 1.92, .44, 1.15, 1.1, .85), (-1.15, 1.45, .44, 1.1, .85, 1.0)],
         'corehound': [(0.62, 1.42, .46, 1.1, 1.0, .95), (0.2, 1.55, .5, 1.1, 1.2, .95), (-0.25, 1.68, .6, 1.12, 1.15, 1), (-0.75, 1.75, .74, 1.15, .95, 1.05), (-0.95, 2.15, .56, 1.35, 1.1, .8), (-1.2, 1.55, .5, 1.3, .8, 1.0)]}[FORM]
for y, z, r, sx, sy, sz in TRUNK: B(mb, V((0, y, z)), r, sx, sy, sz)
LX = {'fox': .24, 'mastiff': .42, 'corehound': .56}[FORM]; F = {'fox': .72, 'mastiff': 1.5, 'corehound': 1.95}[FORM]
if FOX: K.tube(mb, V((0, -1.02, 1.74)), V((0, -1.72, 1.98)), .27, .19, 7, sx=.9)
if MAS: K.tube(mb, V((0, -1.05, 1.85)), V((0, -1.72, 2.12)), .46, .37, 7)
for s in (1, -1):
    x = LX * s
    if CORE: K.tube(mb, V((.22 * s, -1.05, 2.0)), V((.56 * s, -1.85, 2.1)), .46, .33, 7)
    B(mb, V((x * .8, -.88, 1.5)), .2 * F ** .75 + .06, .8, 1.05, 1.35)
    K.tube(mb, V((x, -.88, 1.3)), V((x, -.9, .8)), .14 * F, .105 * F, 6); K.tube(mb, V((x, -.92, .75)), V((x, -1.05, .2)), .1 * F, .1 * F, 6)
    B(mb, V((x, -1.2, .11)), .135 * F, 1.05, 1.4, .72)
    B(mb, V((x * .8, .6, 1.45)), .24 * F ** .75 + .07, .75, 1.05, 1.25)
    K.tube(mb, V((x, .6, 1.25)), V((x, 1.16, .84)), .165 * F, .1 * F ** .8, 6); K.tube(mb, V((x, 1.16, .8)), V((x, .99, .22)), .09 * F ** .9, .095 * F, 6)
    B(mb, V((x, .84, .11)), .125 * F, 1.05, 1.4, .72)
    for k in range(3):
        for y in (-1.38 - .06 * (F - .7), .67 - .06 * (F - .7)): B(mb, V((x + (k - 1) * .088 * F, y + .03 * abs(k - 1), .075)), .056 * F, 1, 1.35, .95)
body = K.to_mesh(mbo, 'body', voxel=.021 if not CORE else .028, ratio=.1, smooth_it=4)
BN = ['Back', 'Torso', 'Torso2', 'Torso3', 'Neck1', 'Neck2', 'Neck3'] + [f'{n}.{x}' for n in ('FrontUpperLeg', 'FrontLowerLeg', 'BackLeg', 'BackUpperLeg', 'BackLowerLeg', 'FF', 'FFB') for x in 'LR']
K.soft_weights(body, BN, power=5, t0={f'{n}.{x}': .3 for n in ('FrontUpperLeg', 'BackLeg') for x in 'LR'})
for v in body.data.vertices:
    z, o = v.co.z, 'R' if v.co.x > 0 else 'L'
    if z < 1.3:
        for n in BN:
            if n.endswith('.' + o) or (z < 1.1 and '.' not in n): body.vertex_groups[n].remove([v.index])
bpy.context.view_layer.objects.active = body; bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
bt = K.surface([body]); bits, fire = Part('bits'), Part('fire'); parts = [body]

# ---- The head, or the two ----
HEADS = []
def head(H, HF, HS, turn=0):
    HF = HF.normalized(); SD = HF.cross(V((0, 0, 1))).normalized() * -1; SD = SD if SD.x > 0 else -SD; UP = HF.cross(SD).normalized(); UP = UP if UP.z > 0 else -UP
    hp = lambda f, x, u: H + (HF * f + SD * x + UP * u) * HS
    HQ = V((0, 1, 0)).rotation_difference(HF); hm, ho = K.family('head', .02); HEADS.append((H, HF, UP, SD, HS))
    def hb(f, x, u, r, sx=1, sy=1, sz=1, **k): B(hm, hp(f, x, u), r * HS, sx, sy, sz, rot=HQ, **k)
    if FOX:
        hb(-.02, 0, 0, .23, 1.08, 1.0, .92); hb(.2, 0, .02, .15, 1.05, 1.3, .8); hb(.46, 0, -.03, .085, .95, 2.4, .85); hb(.68, 0, -.03, .062, 1, 1.1, .9)
        for s in (1, -1): hb(.06, .16 * s, -.07, .13, .9, 1.2, .9); hb(.17, .09 * s, .08, .06, 1, 1.5, .7)
        hb(.14, 0, -.15, .1, .95, 1.4, .6); hb(.42, 0, -.13, .05, 1, 2.6, .7); teeth = ()
    elif MAS:
        hb(-.02, 0, .02, .31, 1.12, 1.0, .95); hb(.24, 0, -.02, .23, 1.22, 1.1, .95); hb(.42, 0, -.06, .19, 1.25, 1.0, .95)
        for s in (1, -1):
            hb(.1, .22 * s, -.1, .17, .85, 1.2, 1.1); hb(.24, .11 * s, .15, .075, 1.1, 1.4, .75)         # cheeks, brow
            hb(.42, .15 * s, -.2, .115, .75, 1.35, 1.35); hb(.34, .17 * s, -.32, .075, .7, 1.4, 1.2)       # the jowls
        hb(.36, 0, -.27, .13, 1.3, 1.4, .6); hb(.34, 0, .12, .05, .5, 1.6, .8); teeth = ((.5, .12, .08, 1),)
    else:
        hb(-.04, 0, .02, .31, 1.15, 1.05, .95); hb(.24, 0, .03, .22, 1.15, 1.4, .75); hb(.56, 0, .02, .17, 1.2, 1.6, .7); hb(.74, 0, .04, .13, 1.3, 1, .8)
        for s in (1, -1): hb(.18, .15 * s, .14, .085, 1, 1.8, .7); hb(.02, .2 * s, -.16, .17, .85, 1.3, 1.1)
        hb(.14, 0, -.3, .16, 1.15, 1.5, .6); hb(.46, 0, -.36, .11, 1.35, 2.2, .55); hb(.66, 0, -.35, .1, 1.35, 1, .6)
        teeth = [(f, .15, L, d) for f, L in ((.74, .15), (.62, .1), (.5, .13), (.38, .09)) for d in (1, -1)]
    o = K.to_mesh(ho, f'head{len(HEADS)}', voxel=.014, ratio=.13 if not CORE else .1, smooth_it=2); K.rigid(o, 'Head')
    for a in o.data.attributes['pid'].data: a.value = HEAD
    parts.append(o); ht = K.surface([o]); W = {'fox': 1, 'mastiff': 1.15, 'corehound': 1.25}[FORM]
    for s in (1, -1):
        e, r = {'fox': (.24, .036), 'mastiff': (.31, .034), 'corehound': (.3, .05)}[FORM]; d = (SD * s * (1 if not MAS else .55) + HF * (.45 if not MAS else .9) + UP * .3).normalized()
        loc, n = K.hit(ht, hp(e, .08 * s * W, .05) + d, -d)
        if loc: K.ellipsoid(bits, loc, (r * .9 * HS, r * 1.5 * HS, r * HS), EYE, 'Head', rot=HQ, seg=8, rings=6, g=1)
        for f, x, L, up in teeth:
            if up > 0: K.tongue(bits, hp(f, x * s * (.9 if f < .7 else .7), -.05 if CORE else -.17), -UP + HF * .1 if CORE else UP, L * HS, .03 * HS, TOOTH, 'Head', sides=6, rings=4)
            else: K.tongue(bits, hp(f - .06, x * s * .85, -.32), UP + SD * s * .15, L * .85 * HS, .028 * HS, TOOTH, 'Head', sides=6, rings=4)
        if FOX: K.tongue(bits, hp(-.04, .15 * s, .13), SD * s * .42 + UP * 1.0 - HF * .1, .46 * HS, .135 * HS, EAR, f'Ear1.{"L" if s > 0 else "R"}', bend=UP, bendk=.2, sides=8, rings=7, flat=.4, profile=lambda t: .75 + .95 * t - 1.68 * t * t)
        if MAS: K.tongue(bits, hp(-.02, .24 * s, .2), SD * s * .9 + UP * .35 + HF * .1, .3 * HS, .11 * HS, EAR, 'Head', bend=-UP + HF * .3, bendk=2.6, sides=8, rings=7, flat=.35, profile=lambda t: .75 + .9 * t - 1.6 * t * t)
        if CORE:
            K.tongue(bits, hp(-.02, .2 * s, .16), SD * s * .55 + UP * .6 - HF * .7, .5 * HS, .1 * HS, PLATE, 'Head', bend=UP, bendk=.6, sides=7, rings=6)
            K.tongue(bits, hp(.0, .27 * s, -.08), SD * s * .7 - HF * .6 - UP * .2, .32 * HS, .08 * HS, PLATE, 'Head', bend=UP, bendk=.3, sides=6, rings=5)
    if FOX: K.ellipsoid(bits, hp(.75, 0, -.01), (.045, .04, .036), NOSE, 'Head', seg=8, rings=6)
    if MAS: K.ellipsoid(bits, hp(.6, 0, .03), (.12, .06, .075), NOSE, 'Head', seg=10, rings=6)
    if CORE:
        K.ellipsoid(bits, hp(.34, 0, -.19), (.14 * HS, .36 * HS, .1 * HS), MOUTH, 'Head', rot=HQ, seg=10, rings=6)
        for k, (f, u, L) in enumerate(((.5, .12, .26), (.26, .17, .34), (.0, .28, .42))): K.tongue(bits, hp(f, 0, u - .03), UP * .55 - HF * .9, L * HS, .15 * HS, PLATE, 'Head', bend=-HF, bendk=.3, sides=7, rings=5, flat=.5)
if CORE:
    for s in (1, -1): head(V((.6 * s, -1.9, 2.12)) if NAME == 'corehound' else V((.68 * s, -1.85, 2.0)), V((.3 * s, -.95, -.26)), 1.35 if NAME == 'corehound' else 1.62)
else: head(V((0, -1.82, 2.04 if FOX else 2.16)), V((0, -.96, -.2 if FOX else -.14)), 1.12 if FOX else 1.3)

# ---- Paws' claws, the tail, the fur or rock on the back ----
for s in (1, -1):
    for y, bone in ((-1.42, 'FF'), (.63, 'FFB')):
        for k in range(3): K.tongue(bits, V((LX * s + (k - 1) * .088 * F, y - .1 * (F - .7) + .03 * abs(k - 1), .08)), V((0, -1, -.2)), .1 * F ** .8, .028 * F, CLAW, f'{bone}.{"L" if s > 0 else "R"}', bend=V((0, 0, -1)), bendk=.6, sides=6, rings=4)
TB = [f'Tail{i}' for i in range(1, 8)]; SEG = [K.seg(n) for n in TB]
radius = {'fox': lambda t: .07 + .3 * math.sin(math.pi * min(1, .02 + t * .98) ** 1.5) ** .9, 'mastiff': lambda t: .12 * (1 - t * .8), 'corehound': lambda t: .24 * (1 - t * .9)}[FORM]
pts = [V((0, .8, 1.72 if not CORE else 1.55))] + [b for _, b in SEG]
if not FOX: pts = [pts[0].lerp(p, .72 if MAS else .85) for p in pts]
vs, fs, gs, bn = [], [], [], []
for i, p in enumerate(pts):
    d = (pts[min(i + 1, 7)] - pts[max(i - 1, 0)]).normalized(); u, w = K.frame(d); r = radius(i / 7)
    for k in range(10): a = math.tau * k / 10; vs.append(p + (u * math.cos(a) + w * math.sin(a)) * max(.015, r)); gs.append(i / 7); bn.append(TB[max(0, i - 1)])
for i in range(7):
    for k in range(10): fs.append((i * 10 + k, i * 10 + (k + 1) % 10, i * 10 + 10 + (k + 1) % 10, i * 10 + 10 + k))
fs += [tuple(range(10)), tuple(range(70, 80))]; bits.add(vs, fs, TAIL, gs, bn)
near = lambda p, names=('Back', 'Torso', 'Torso2', 'Torso3', 'Neck1', 'Neck2', 'Neck3'): min(names, key=lambda n: K.dist_seg(p, *K.seg(n)))
if FOX:
    for i in range(2, 7):                                                                        # the brush's locks
        for k in range(6): a = math.tau * (k + .5 * (i % 2)) / 6; d = (pts[i + 1] - pts[i]).normalized(); u, w = K.frame(d); q = u * math.cos(a) + w * math.sin(a); K.tongue(bits, pts[i] + q * radius(i / 7) * .7, d + q * .35, .34, .11, TAIL, TB[i - 1], bend=d, bendk=.5, sides=6, rings=4, flat=.6, g0=i / 7, g1=min(1, i / 7 + .16))
if CORE:
    for y, a, L, w in [(y, a, L, w) for y, L, w in ((-1.15, .62, .3), (-.7, .72, .34), (-.25, .62, .32), (.2, .55, .28), (.6, .46, .25)) for a in (-1.0, -.45, .45, 1.0)]:
        o = V((0, y, 1.75)); d = V((math.sin(a), 0, math.cos(a))); loc, n = K.hit(bt, o + d * 3, -d)     # slabs of rock over the back and flanks
        if loc: K.tongue(bits, loc - n * .13, n * .45 + V((0, .85, .1)), L, w, PLATE, near(loc), bend=V((0, .2, -.2)), bendk=.3, sides=7, rings=5, flat=.5, profile=lambda t: (1 - t ** 2.2) * (.85 + .3 * t))
    for s in (1, -1):
        for y, z, bone in ((-.9, 1.25, 'FrontUpperLeg'), (.75, 1.2, 'BackUpperLeg'), (-1.0, .55, 'FrontLowerLeg'), (1.05, .6, 'BackLowerLeg')):
            loc, n = K.hit(bt, V((LX * s + 2 * s, y - .5, z)), V((-s, .25, 0)))
            if loc: K.tongue(bits, loc - n * .1, n * .5 + V((0, .1, .85)), .5, .24, PLATE, f'{bone}.{"L" if s > 0 else "R"}', bend=V((s, 0, 0)), bendk=.3, sides=7, rings=5, flat=.5, profile=lambda t: 1 - t ** 2.2)
    for k in range(15):
        t = k / 14; y = -1.5 + 2.1 * t; loc, _ = K.hit(bt, V((0, y, 4)), V((0, 0, -1)))
        if not loc: continue
        for x in ((0,) if k % 2 else (-.13, .13)): K.tongue(fire, loc + V((x, 0, -.08)), V((x * 1.8, .45 + .3 * t, 1)), (.8 - .4 * t) * R.uniform(.85, 1.15), .15, MANE, near(loc), bend=V((0, 1, .2)), bendk=.5, sides=6, rings=6, flat=.6, profile=lambda q: max(.05, .75 + 1.1 * q - 1.85 * q * q))
if MAG or CHR:
    T = lambda c, d, L, w, bone, **k: K.tongue(bits, V(c), V(d), L, w, HORNS, bone, **{'sides': 7, 'rings': 7, 'profile': lambda t: 1 - t ** 1.5, **k})
    for i, (H, HF, UP, SD, HS) in enumerate(HEADS):
        s = 1 if i == 0 else -1; hp = lambda f, x, u: H + (HF * f + SD * x * s + UP * u) * HS; c = H - HF * .22 * HS       # an iron collar behind each skull, spiked
        N.ring(bits, c, HF, .4 * HS, .2 * HS, .07 * HS, IRON, 'Head', sides=14); top = [(a, L) for a, L in ((-1.0, .3), (-.35, .42), (.35, .42), (1.0, .3))]
        for a, L in top: q = UP * math.cos(a) + SD * math.sin(a); T(c + q * .43 * HS, q + HF * .25, L * HS, .1 * HS, 'Head')
        T(hp(.62, 0, .12), HF * .75 + UP * .75, (.75 if MAG else .5) * HS, .15 * HS, 'Head', bend=UP, bendk=.4)                 # the horn on the nose
        for x in (1, -1):
            if MAG: T(hp(.02, .3 * x, .0), SD * x * .8 - UP * .5 + HF * .3, .75 * HS, .13 * HS, 'Head', bend=HF - UP * .3, bendk=1.0)
            else: [T(hp(f, .2 * x, u), SD * x * .8 + UP * .7 - HF * .3, L * HS, .07 * HS, 'Head') for f, u, L in ((.4, .1, .22), (.16, .16, .3), (-.06, .2, .36))]
            T(hp(.44, .16 * x, -.42), UP * -1 + HF * .3 + SD * x * .3, .2 * HS, .05 * HS, 'Head')
    for s, x in ((1, 'L'), (-1, 'R')):       # plates over the shoulders and bands round the forelegs, all studded with spikes
        loc, n = K.hit(bt, V((1.0 * s, -.95, 4)), V((-.18 * s, 0, -1))); loc = loc or V((.7 * s, -.95, 2.4))
        K.ellipsoid(bits, loc + V((.05 * s, .02, -.1)), (.46, .5, .2), IRON, 'Torso3', rot=V((0, 0, 1)).rotation_difference(V((.55 * s, 0, 1)).normalized()), seg=14, rings=7, g=.6)
        for a, b_, L in ((.0, -.25, .55), (.2, .15, .6), (.36, -.1, .42), (-.2, 0, .5)): T(loc + V((a * s, b_, .06 - .3 * max(0, a))), (.35 * s + a * 1.2 * s, b_ * .6, 1), L, .11, 'Torso3')
        up_, dn_ = V((LX * s, -.9, 1.02)), V((LX * s, -.98, .4)); ax = (up_ - dn_).normalized()       # one great cuff, rims top and bottom
        N.ring(bits, dn_ + ax * .27, ax, .37, .54, .06, IRON, f'FrontLowerLeg.{x}', sides=12, bulge=.02)
        for q in (.0, .54): N.ring(bits, dn_ + ax * q, ax, .39, .13, .11, IRON, f'FrontLowerLeg.{x}', sides=12)
        N.ring(bits, V((LX * s, 1.02, .48)), V((0, .1, 1)), .3, .26, .08, IRON, f'BackLowerLeg.{x}', sides=10)
    if CHR:
        for i in range(9): N.ring(bits, V((0, -1.75 - .012 * i * i, 1.75 - .13 * i)), V((i % 2, 1 - i % 2, .1)), .05, .05, .035, IRON, 'Torso3', sides=8)
        for k in range(8): y = -1.2 + .26 * k; loc, _ = K.hit(bt, V((0, y, 4)), V((0, 0, -1))); loc and T(loc - V((0, 0, .06)), (0, .5, 1), .62 - .04 * k, .13, near(loc))
parts.append(bits.build())
if CORE and not CHR: parts.append(fire.build())

def paint(P):
    n1, n2 = P.noise(2.5), P.noise(7.0, 2, 4); hh = P.pid == HEAD
    f = u = None
    for H, HF, UP, SD, HS in HEADS:
        q = (P.pos - np.array(H, np.float32)) / HS; a, b = (q * np.array(HF, np.float32)).sum(-1, keepdims=True), (q * np.array(UP, np.float32)).sum(-1, keepdims=True)
        side = np.ones_like(a) if len(HEADS) == 1 else (P.x * SD.x * np.sign(H.x) * np.sign(SD.x) > 0); f, u = (a, b) if f is None else (np.where(side, a, f), np.where(side, b, u))
    if FOX:
        d, m, l, pale, dark = rgb(38, 52, 96), rgb(84, 112, 176), rgb(142, 170, 222), rgb(206, 214, 226), rgb(34, 30, 40)
        col = mix(P.fur(d, m, l, 7, 9, (1, .2, 1)), m * P.occ, .55); belly = ss(.1, -.7, P.up + (n1 - .5) * .4); col = mix(col, pale * P.occ, belly * .7)
        col = mix(col, dark * (.8 + .5 * n2), ss(.92, .62, P.z + (n1 - .5) * .35))
        face = mix(col, pale * P.occ, ss(-.02, -.1, u) * .9); face = mix(face, d, np.exp(-((f - .26) / .1) ** 2 - ((u - .04) / .045) ** 2) * .8)
        tail = mix(P.fur(d, m, l, 11, 9, (1, .25, 1)), pale, ss(.76, .9, P.g + (n2 - .5) * .15)); ear = mix(m, dark, ss(.45, .8, P.g)) * P.occ; ear = np.where(P.front > .35, mix(rgb(150, 110, 120), ear, ss(.6, .85, P.g)), ear)
        return P.layer(col, [(HEAD, face), (TAIL, tail), (MANE, mix(pale * .85, pale, P.g) * P.occ), (EAR, ear), (NOSE, rgb(24, 20, 26) * np.ones_like(col)), (CLAW, mix(rgb(30, 28, 34), rgb(90, 86, 92), P.g)), (EYE, rgb(255, 206, 84) * np.ones_like(col))])
    if MAS:
        d, m, l, pale, dark = rgb(82, 56, 42), rgb(168, 122, 88), rgb(214, 172, 132), rgb(226, 206, 184), rgb(44, 34, 36)
        col = P.hide(d, m, l, 3.2); ribs = (.5 + .5 * np.cos((P.y + .15 * P.z) * math.tau / .2)) ** 3 * ss(-.75, -.5, P.y) * ss(.35, .15, P.y) * ss(1.2, 1.4, P.z) * ss(2.0, 1.75, P.z); col = mix(col, d, ribs * .35)
        col = mix(col, pale, ss(.2, -.7, P.up) * .55 + ss(.35, .1, P.z) * .4) * P.occ
        fold = np.exp(-((np.sin((f * 1.2 + u * 1.4) * 34)) / .28) ** 2) * ss(.42, .2, f) * ss(-.05, .1, u); face = mix(col, d, fold * .4); face = mix(face, dark, ss(.3, .44, f + (n2 - .5) * .12) * .8); face = mix(face, dark, np.exp(-((f - .3) / .09) ** 2 - ((u - .05) / .06) ** 2) * .7)
        return P.layer(col, [(HEAD, face), (TAIL, P.hide(d, m, l) * P.occ), (EAR, mix(m, dark, .45 + .4 * P.g) * P.occ), (NOSE, rgb(22, 18, 20) * (.7 + .6 * ss(.2, 1, P.up))), (TOOTH, mix(rgb(206, 178, 130), rgb(255, 248, 226), P.g)), (CLAW, mix(rgb(30, 26, 26), rgb(110, 96, 84), P.g)), (EYE, rgb(46, 26, 16) if FORM == 'mastiff' else rgb(236, 176, 70) * np.ones_like(col))])
    rock, lit, deep = rgb(62, 52, 54), rgb(116, 100, 98), rgb(26, 20, 24); hot, gold = rgb(236, 84, 18), rgb(255, 196, 60)
    if MAG: rock, lit, deep = rgb(38, 31, 34), rgb(76, 64, 64), rgb(14, 10, 13)  # (near black, as the game's light lifts it)
    c1 = np.abs(np.sin(P.noise(2.6, 4, 5) * 17)); crack = ss(.34 if not MAG else .62, .08, c1); col = P.hide(deep, rock, lit, 4.0); col = mix(col, hot * np.ones_like(col), crack * .95); col = mix(col, gold * np.ones_like(col), ss(.12, .0, c1) * .8)
    col = mix(col, hot * (.7 + .5 * n1), ss(-.1, -.75, P.up) * .65)
    if CHR: rock, lit, deep = rgb(60, 26, 21), rgb(106, 54, 38), rgb(22, 10, 11); col = P.hide(deep, rock, lit, 4.0) * (.8 + .4 * n2); col = mix(col, rgb(30, 27, 25) * P.occ, ss(.5, .75, n1) * .6); col = mix(col, rgb(136, 72, 44) * P.occ, ss(-.2, -.8, P.up) * .5)
    plate = mix(deep, rock, ss(.0, .5, P.g)); plate = mix(plate, lit, ss(.5, 1, P.g) * .55 + .35 * np.clip(P.up, 0, 1)); plate = mix(plate, hot if not CHR else rock, ss(.22, .0, P.g) * .7) * (.85 + .3 * n2)
    fl = mix(mix(rgb(196, 34, 10), rgb(255, 136, 22), ss(0, .42, P.g)), rgb(255, 232, 100), ss(.35, .85, P.g))
    return P.layer(col, [(TAIL, col), (HEAD, col), (PLATE, plate), (MANE, fl), (TOOTH, mix(rgb(120, 92, 70), rgb(244, 226, 190), P.g)), (MOUTH, mix(rgb(130, 24, 8), hot, .5) * np.ones_like(col)), (CLAW, mix(rgb(24, 20, 22), rgb(96, 84, 80), P.g)), (EYE, (rgb(255, 226, 90) if not CHR else rgb(214, 255, 60)) * np.ones_like(col)),
                         (IRON, P.metal(rgb(52, 46, 48), rgb(168, 156, 152)) if MAG else P.metal(rgb(110, 48, 20), rgb(236, 146, 82))), (HORNS, P.horn(rgb(28, 22, 22), rgb(96, 82, 76), rgb(170, 150, 136)) if MAG else P.horn(rgb(66, 24, 14), rgb(164, 78, 42), rgb(232, 158, 108)))])
N.finish(NAME, parts, paint, glow=(EYE,) if CHR else (EYE, MANE, MOUTH) if CORE else (EYE,) if FORM == 'fox' else (), strength=.5)
