# The rare elites' four-legged bodies that no ordinary mob has, in the broad Vanilla WoW style, on the wolf rig of
# Quaternius's Ultimate Animated Animals (KayKit has no quadruped), the wolf's clips kept (as firehound.py):
#
#   fox         long and sleek, its head carried low before it on a thick neck, a wedge of a muzzle, great furry ears,
#               dark legs, a smooth brush of a tail held out behind.
#   mastiff     its head high on an upright neck: a flat pushed-in face, flews hanging past its chin like curtains, a
#               furrowed brow over sunk eyes, cropped ears standing in points; a deep chest, a tucked waist, bare hide.
#               (Both rebuilt 2026-12-26 beside large pictures of WoW's.)
#   heckler     Snort's kind of hyena: high in the shoulder and low behind, wine-pink scaled hide over black legs, a ragged
#               black crest, round black-rimmed ears, two pairs of tusks as long as its head standing out of its back.
#   corehound   the Molten Core's: two heads on one vast pair of shoulders, falling away to low haunches; slabs of
#               charred rock over molten flesh, black claws, teeth like a trap, a mane of fire down the back.
#
#   immolthar   Dire Maul's: the core hound's body in midnight blue, one eye in each brow and seven more on stalks.
#   python scripts/blender/rarehounds.py <Wolf.gltf> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Brief: mobs/rarebodies/reference-brief.md, models branch.)
import bpy, math, sys, os, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K, northkit as N, mountkit as MK
from elemkit import V, Part, BODY, EYE, rgb, mix, ss
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, FORM = os.path.abspath(args[1]), args[2]
NAME = FORM; LAV = FORM == 'lavanthor'; MAG, CHR = FORM == 'magmadar' or LAV, FORM == 'chromaggus'     # (the raids' two great core hounds, armoured; Lavanthor of the Violet Hold in blue iron)
IMM = FORM == 'immolthar'     # (Dire Maul's: one great eye a head, and more on stalks over his shoulders)
if MAG or CHR or IMM: FORM = 'corehound'
assert FORM in ('fox', 'mastiff', 'heckler', 'corehound')
FOX, MAS, HEC, CORE = (FORM == f for f in ('fox', 'mastiff', 'heckler', 'corehound')); IRON, HORNS = 13, 14
R = random.Random(7)
rig = K.adopt(args[0], OUT, 'Hound_Rig', 'AnimalArmature'); K.POS = 0.14
B, X = K.blob, V((1, 0, 0))
if not CORE:     # the neck let down (fox) or set up on end (mastiff), each clip turning it from there
    J = [V((0, *j)) for j in (((-1.0, 1.68), (-1.24, 1.7), (-1.46, 1.69), (-1.68, 1.66)) if FOX else ((-1.0, 1.96), (-1.24, 1.98), (-1.46, 1.95), (-1.68, 1.86)) if HEC else ((-1.0, 1.86), (-1.13, 2.03), (-1.25, 2.2), (-1.36, 2.36)))]; FACE = V((0, -.96, -.27)) if FOX or HEC else V((0, -.995, -.1))
    bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT'); E = rig.data.edit_bones; by = J[3] - E['Head'].head
    for b in E: b.use_connect = False
    for b in E:
        if b.name.startswith('Ear'): b.head += by; b.tail += by
    for i in range(3): E[f'Neck{i + 1}'].head, E[f'Neck{i + 1}'].tail = J[i], J[i + 1]
    E['Head'].head, E['Head'].tail = J[3], J[3] + FACE * .33
    bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update(); MK.rig = rig; MK.settle(('Neck1', 'Neck2', 'Neck3', 'Head'))
MANE, CLAW, EAR, NOSE, TOOTH, MOUTH, HEAD, PLATE, TAIL = 3, 4, 6, 7, 8, 9, 10, 11, 12

# ---- The body ----
mb, mbo = K.family('body', 0.03)
TRUNK = {'fox': [(0.66, 1.5, .42, .92, 1.0, 1.08), (0.25, 1.46, .42, .92, 1.3, 1.08), (-0.2, 1.44, .44, .9, 1.3, 1.12), (-0.65, 1.44, .48, .88, 1.1, 1.18), (-0.95, 1.55, .43, .9, 1.0, 1.08)],
         'mastiff': [(0.66, 1.62, .4, 1.1, 1.0, 1.08), (0.25, 1.62, .37, 1.05, 1.25, .95), (-0.2, 1.6, .44, 1.08, 1.2, 1), (-0.65, 1.6, .56, 1.08, 1.0, 1.12), (-0.9, 1.78, .46, 1.12, 1.0, 1.0), (-1.02, 1.44, .44, 1.12, .8, 1.05)],
         'heckler': [(0.68, 1.36, .36, 1.05, 1.0, 1.05), (0.3, 1.45, .37, 1.02, 1.25, 1), (-0.15, 1.62, .45, 1.0, 1.2, 1.05), (-0.6, 1.74, .56, 1.02, 1.0, 1.12), (-0.92, 1.82, .5, 1.02, 1.0, 1.05)],
         'corehound': [(0.62, 1.42, .46, 1.1, 1.0, .95), (0.2, 1.55, .5, 1.1, 1.2, .95), (-0.25, 1.68, .6, 1.12, 1.15, 1), (-0.75, 1.75, .74, 1.15, .95, 1.05), (-0.95, 2.15, .56, 1.35, 1.1, .8), (-1.2, 1.55, .5, 1.3, .8, 1.0)]}[FORM]
for y, z, r, sx, sy, sz in TRUNK: B(mb, V((0, y, z)), r, sx, sy, sz)
LX = {'fox': .27, 'mastiff': .42, 'heckler': .4, 'corehound': .56}[FORM]; F = {'fox': .86, 'mastiff': 1.4, 'heckler': 1.4, 'corehound': 1.95}[FORM]
if FOX: K.tube(mb, V((0, -.95, 1.62)), J[3] + V((0, .04, .0)), .4, .3, 7, sx=.92)
if HEC: K.tube(mb, V((0, -.95, 1.84)), J[3] + V((0, .06, .0)), .46, .36, 7, sx=.92)
if MAS: K.tube(mb, V((0, -.8, 1.76)), J[3] + V((0, .1, .0)), .47, .4, 7); B(mb, V((0, -.95, 1.98)), .36, 1.2, .9, 1.0)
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
if CORE:
    K.soft_weights(body, BN, power=5, t0={f'{n}.{x}': .3 for n in ('FrontUpperLeg', 'BackLeg') for x in 'LR'})
    for v in body.data.vertices:
        z, o = v.co.z, 'R' if v.co.x > 0 else 'L'
        if z < 1.3:
            for n in BN:
                if n.endswith('.' + o) or (z < 1.1 and '.' not in n): body.vertex_groups[n].remove([v.index])
    bpy.context.view_layer.objects.active = body; bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
else:            # (weighted by the bones' heat: a soft waist creases, never tears, at a gallop)
    no = [b for b in rig.data.bones if b.use_deform and b.name not in BN]
    for b in no: b.use_deform = False
    bpy.ops.object.select_all(action='DESELECT'); body.select_set(True); rig.select_set(True); bpy.context.view_layer.objects.active = rig; bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    for b in no: b.use_deform = True
    if not any(v.groups for v in body.data.vertices): raise SystemExit('bone heat failed')
    bpy.context.view_layer.objects.active = body; bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL', limit=4); bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
    body.modifiers.clear(); body.parent = None; body.matrix_world.identity()
bt = K.surface([body]); bits, fire = Part('bits'), Part('fire'); parts = [body]

# ---- The head, or the two ----
HEADS = []
def head(H, HF, HS, turn=0):
    HF = HF.normalized(); SD = HF.cross(V((0, 0, 1))).normalized() * -1; SD = SD if SD.x > 0 else -SD; UP = HF.cross(SD).normalized(); UP = UP if UP.z > 0 else -UP
    hp = lambda f, x, u: H + (HF * f + SD * x + UP * u) * HS
    HQ = V((0, 1, 0)).rotation_difference(HF); hm, ho = K.family('head', .02); HEADS.append((H, HF, UP, SD, HS))
    def hb(f, x, u, r, sx=1, sy=1, sz=1, **k): B(hm, hp(f, x, u), r * HS, sx, sy, sz, rot=HQ, **k)
    if FOX:
        hb(-.02, 0, 0, .24, 1.1, 1.0, .95); hb(.16, 0, .0, .175, 1.1, 1.3, .9); hb(.4, 0, -.04, .11, 1.0, 2.0, .85); hb(.62, 0, -.055, .075, 1.0, 1.4, .85)
        for s in (1, -1): hb(.04, .17 * s, -.09, .15, .9, 1.2, .95); hb(.17, .1 * s, .09, .06, 1, 1.7, .7)
        hb(.14, 0, -.19, .11, 1.0, 1.5, .55); hb(.42, 0, -.2, .06, 1.05, 2.4, .55); teeth = [(f, .1 - .05 * (f - .4), L, d) for f, L in ((.62, .06), (.46, .035), (.36, .035)) for d in (1, -1)]
    elif HEC:
        hb(-.02, 0, .02, .27, 1.05, 1.0, .95); hb(.2, 0, .0, .2, 1.12, 1.2, .9); hb(.44, 0, -.02, .145, 1.15, 1.6, .85); hb(.64, 0, .0, .115, 1.2, .9, .9)
        for s in (1, -1): hb(.04, .18 * s, -.1, .16, .9, 1.2, 1.05); hb(.22, .12 * s, .12, .07, 1.1, 1.6, .7)
        hb(.16, 0, -.26, .13, 1.1, 1.4, .6); hb(.44, 0, -.31, .09, 1.35, 2.0, .55); teeth = [(f, .15 - .08 * max(0, f - .45), L, d) for f, L in ((.7, .15), (.56, .07), (.44, .09), (.33, .06)) for d in (1, -1)]
    elif MAS:
        hb(-.02, 0, .03, .32, 1.08, 1.0, .98); hb(.2, 0, -.06, .25, 1.12, .95, 1.0); hb(.34, 0, -.1, .19, 1.3, .75, .85)      # the skull, and the muzzle pushed in
        for s in (1, -1):
            hb(.08, .22 * s, -.12, .18, .85, 1.1, 1.2); hb(.27, .14 * s, .125, .085, 1.35, 1.0, .62); hb(.3, .05 * s, .06, .05, .9, 1.0, 1.3)       # cheeks, the heavy brow, the fold between the eyes
            for u, r_ in ((-.14, .12), (-.26, .125), (-.38, .12), (-.5, .11), (-.58, .09)): hb(.36 - .1 * (u + .16) * (u + .16), (.15 + .035 * (u < -.2)) * s, u, r_, .85, 1.0, 1.0)       # the flews
        hb(.36, 0, -.27, .1, 1.5, .8, .7); hb(.24, 0, -.36, .12, 1.4, 1.1, .8); teeth = ()
    else:
        hb(-.04, 0, .02, .31, 1.15, 1.05, .95); hb(.24, 0, .03, .22, 1.15, 1.4, .75); hb(.56, 0, .02, .17, 1.2, 1.6, .7); hb(.74, 0, .04, .13, 1.3, 1, .8)
        for s in (1, -1): hb(.18, .15 * s, .14, .085, 1, 1.8, .7); hb(.02, .2 * s, -.16, .17, .85, 1.3, 1.1)
        hb(.14, 0, -.3, .16, 1.15, 1.5, .6); hb(.46, 0, -.36, .11, 1.35, 2.2, .55); hb(.66, 0, -.35, .1, 1.35, 1, .6)
        teeth = [(f, .15, L, d) for f, L in ((.74, .15), (.62, .1), (.5, .13), (.38, .09)) for d in (1, -1)]
    o = K.to_mesh(ho, f'head{len(HEADS)}', voxel=.014, ratio=.13 if not CORE else .1, smooth_it=2); K.rigid(o, 'Head')
    for a in o.data.attributes['pid'].data: a.value = HEAD
    parts.append(o); ht = K.surface([o]); W = {'fox': 1, 'mastiff': 1.15, 'heckler': 1.1, 'corehound': 1.25}[FORM]
    if IMM:
        c = hp(.5, 0, .13); K.ellipsoid(bits, c, (.17 * HS, .13 * HS, .17 * HS), EYE, 'Head', rot=HQ, seg=12, rings=8, g=1); K.ellipsoid(bits, c + (HF * .115 + UP * .04) * HS, (.028 * HS, .05 * HS, .11 * HS), NOSE, 'Head', rot=HQ, seg=8, rings=6)
        for a in range(-3, 4): K.tongue(bits, c + (UP * math.cos(a * .5) + SD * math.sin(a * .5)) * .16 * HS - HF * .1 * HS, UP * math.cos(a * .5) + SD * math.sin(a * .5) - HF * .2, (.34 - .03 * abs(a)) * HS, .06 * HS, PLATE, 'Head', bend=-HF, bendk=.4, sides=6, rings=4)
    for s in (1, -1):
        e, r = {'fox': (.27, .026), 'mastiff': (.3, .03), 'heckler': (.32, .036), 'corehound': (.3, .05)}[FORM]; d = (SD * s * (1 if not MAS else .55) + HF * (.45 if not MAS else .9) + UP * .3).normalized()
        loc, n = K.hit(ht, hp(e, (.08 if not MAS else .15) * s * W, .05 if not MAS else .035) + d, -d)
        if loc and MAS: loc -= n * .012 * HS
        if loc and not IMM: K.ellipsoid(bits, loc, (r * .9 * HS, r * 1.5 * HS, r * HS), EYE, 'Head', rot=HQ, seg=8, rings=6, g=1)
        for f, x, L, up in teeth:
            if up > 0: K.tongue(bits, hp(f, x * s * (.9 if f < .7 else .7), -.05 if CORE or HEC else -.085), -UP + HF * .1, L * HS, .03 * HS, TOOTH, 'Head', sides=6, rings=4)
            else: K.tongue(bits, hp(f - .06, x * s * .85, -.32 if CORE else -.29 if HEC else -.19), UP + SD * s * .15, L * .85 * HS, .028 * HS, TOOTH, 'Head', sides=6, rings=4)
        if FOX:
            for L, w, pid, o in ((.5, .17, EAR, 0), (.38, .11, MANE, .035)): K.tongue(bits, hp(-.06 + o, .15 * s, .1), SD * s * .5 + UP * 1.0 - HF * .35, L * HS, w * HS, pid, f'Ear1.{"L" if s > 0 else "R"}', bend=UP, bendk=.2, sides=8, rings=7, flat=.36, profile=lambda t: .8 + .6 * t - 1.38 * t * t)
        if HEC:         # round ears, a dark rim curled about the pink of them
            q = Matrix((SD * .8 - HF * .6 * s, HF * .8 + SD * .6 * s, UP)).transposed().to_quaternion() if False else V((0, 1, 0)).rotation_difference((HF + SD * s * .55).normalized()); c = hp(.0, .25 * s, .25)
            K.ellipsoid(bits, c, (.2 * HS, .05 * HS, .2 * HS), EAR, 'Head', rot=q, seg=14, rings=8, g=.9); K.ellipsoid(bits, c + (HF + SD * s * .55).normalized() * .035 * HS, (.135 * HS, .04 * HS, .135 * HS), HEAD, 'Head', rot=q, seg=12, rings=6)
        if MAS:
            for L, w, pid, o in ((.42, .125, EAR, 0), (.31, .08, MOUTH, .035)): K.tongue(bits, hp(-.08 + o, .23 * s, .17), SD * s * .32 + UP * 1.0 - HF * .1, L * HS, w * HS, pid, 'Head', bend=UP, bendk=.2, sides=8, rings=7, flat=.4, profile=lambda t: .85 + .55 * t - 1.38 * t * t)
        if CORE:
            K.tongue(bits, hp(-.02, .2 * s, .16), SD * s * .55 + UP * .6 - HF * .7, .5 * HS, .1 * HS, PLATE, 'Head', bend=UP, bendk=.6, sides=7, rings=6)
            K.tongue(bits, hp(.0, .27 * s, -.08), SD * s * .7 - HF * .6 - UP * .2, .32 * HS, .08 * HS, PLATE, 'Head', bend=UP, bendk=.3, sides=6, rings=5)
    if FOX: K.ellipsoid(bits, hp(.735, 0, -.035), (.062, .055, .05), NOSE, 'Head', seg=8, rings=6); K.ellipsoid(bits, hp(.36, 0, -.125), (.1 * HS, .3 * HS, .045 * HS), MOUTH, 'Head', rot=HQ, seg=10, rings=6)
    if HEC: K.ellipsoid(bits, hp(.745, 0, .035), (.135, .08, .09), NOSE, 'Head', seg=12, rings=7); K.ellipsoid(bits, hp(.38, 0, -.17), (.13 * HS, .33 * HS, .07 * HS), MOUTH, 'Head', rot=HQ, seg=10, rings=6)
    if MAS: K.ellipsoid(bits, hp(.475, 0, -.015), (.15, .08, .1), NOSE, 'Head', seg=12, rings=7)
    if CORE:
        K.ellipsoid(bits, hp(.34, 0, -.19), (.14 * HS, .36 * HS, .1 * HS), MOUTH, 'Head', rot=HQ, seg=10, rings=6)
        for k, (f, u, L) in enumerate(((.5, .12, .26), (.26, .17, .34), (.0, .28, .42)) if not IMM else ()): K.tongue(bits, hp(f, 0, u - .03), UP * .55 - HF * .9, L * HS, .15 * HS, PLATE, 'Head', bend=-HF, bendk=.3, sides=7, rings=5, flat=.5)
if CORE:
    for s in (1, -1): head(V((.6 * s, -1.9, 2.12)) if NAME == 'corehound' else V((.68 * s, -1.85, 2.0)), V((.3 * s, -.95, -.26)), 1.35 if NAME == 'corehound' else 1.62)
else: head(J[3], FACE, 1.42 if FOX else 1.42)

# ---- Paws' claws, the tail, the fur or rock on the back ----
for s in (1, -1):
    for y, bone in ((-1.42, 'FF'), (.63, 'FFB')):
        for k in range(3): K.tongue(bits, V((LX * s + (k - 1) * .088 * F, y - .1 * (F - .7) + .03 * abs(k - 1), .08)), V((0, -1, -.2)), .1 * F ** .8, .028 * F, CLAW, f'{bone}.{"L" if s > 0 else "R"}', bend=V((0, 0, -1)), bendk=.6, sides=6, rings=4)
TB = [f'Tail{i}' for i in range(1, 8)]; SEG = [K.seg(n) for n in TB]
radius = {'fox': lambda t: (.13 + .23 * ss(.0, .5, t)) * max(.0, 1 - max(0, t - .5) ** 1.5 * 2.83) ** .8, 'mastiff': lambda t: .12 * (1 - t * .8), 'heckler': lambda t: .13 * (1 - t * .7), 'corehound': lambda t: .24 * (1 - t * .9)}[FORM]
pts = [V((0, .8, 1.72 if not CORE else 1.55))] + [b for _, b in SEG]
if not FOX: pts = [pts[0].lerp(p, .72 if MAS else .5 if HEC else .85) for p in pts]
vs, fs, gs, bn = [], [], [], []; TN = 7
if FOX: pts = [pts[0] + V((0, -.42, -.2))] + pts[1:] + [pts[7] + (pts[7] - pts[6]).normalized() * .34]; TN = 20; m_ = len(pts) - 1; at_ = [k / TN * m_ for k in range(TN + 1)]; pts = [pts[min(int(q), m_ - 1)].lerp(pts[min(int(q), m_ - 1) + 1], q - min(int(q), m_ - 1)) for q in at_]; [pts.__setitem__(k, (pts[k - 1] + pts[k] * 2 + pts[k + 1]) / 4) for _ in range(3) for k in range(1, TN)]
for i, p in enumerate(pts):
    d = (pts[min(i + 1, TN)] - pts[max(i - 1, 0)]).normalized(); u, w = K.frame(d); r = radius(i / TN)
    for k in range(10): a = math.tau * k / 10; vs.append(p + (u * math.cos(a) + w * math.sin(a)) * max(.015, r)); gs.append(i / TN); bn.append(TB[min(6, max(0, round(i / TN * 8) - 1))])
for i in range(TN):
    for k in range(10): fs.append((i * 10 + k, i * 10 + (k + 1) % 10, i * 10 + 10 + (k + 1) % 10, i * 10 + 10 + k))
fs += [tuple(range(10)), tuple(range(TN * 10, TN * 10 + 10))]; bits.add(vs, fs, TAIL, gs, bn)
near = lambda p, names=('Back', 'Torso', 'Torso2', 'Torso3', 'Neck1', 'Neck2', 'Neck3'): min(names, key=lambda n: K.dist_seg(p, *K.seg(n)))
if HEC:
    for row in range(3):             # the crest: ragged black blades from the brow to the loins, tallest over the neck
        n = (15, 12, 12)[row]; x = (0, .11, -.11)[row]
        for k in range(n):
            y = -1.8 + 1.95 * k / (n - 1) + (.06 if row else 0); L = float(np.interp(y, (-1.85, -1.5, -1.0, -.5, .2), (.38, .66, .74, .55, .3))) * (1 if not row else .75) * R.uniform(.85, 1.15); t_ = K.surface([body] + parts[1:]) if k == 0 and row == 0 else t_; loc, _ = K.hit(t_, V((x, y, 4)), V((0, 0, -1)))
            if loc: K.tongue(bits, loc - V((0, 0, .08)), V((x * 2.4, .45, 1)), L, .15, MANE, 'Head' if y < -1.62 else near(loc), bend=V((0, 1, .1)), bendk=.5, sides=6, rings=5, flat=.45, profile=lambda t: .75 + .7 * t - 1.45 * t * t)
    for k in range(3): K.tongue(bits, pts[3 + 2 * k - (k > 0)], (pts[7] - pts[5]).normalized() + V((0, .1 * (k - 1), .25)), .42, .11, MANE, TB[min(6, 3 + k)], sides=6, rings=4, flat=.6)
    for s in (1, -1):                # the great pale tusks, out of the shoulder and the ribs, curving up and in
        for y, a, L, w in ((-.78, 52, .95, .135), (-.2, 50, .8, .12)):
            d = V((math.sin(math.radians(a)) * s, 0, math.cos(math.radians(a)))); loc, n = K.hit(bt, V((0, y, 1.75)) + d * 3, -d)
            if loc: K.tongue(bits, loc - d * .2, d + V((0, -.08, .1)), L + .15, w * 1.1, PLATE, near(loc), bend=V((-.5 * s, .12, .9)), bendk=.75, sides=8, rings=10, profile=lambda t: 1 - t ** 1.9)
if CORE:
    for y, a, L, w in [(y, a, L, w) for y, L, w in ((-1.15, .62, .3), (-.7, .72, .34), (-.25, .62, .32), (.2, .55, .28), (.6, .46, .25)) for a in (-1.0, -.45, .45, 1.0)]:
        o = V((0, y, 1.75)); d = V((math.sin(a), 0, math.cos(a))); loc, n = K.hit(bt, o + d * 3, -d)     # slabs of rock over the back and flanks
        if loc: K.tongue(bits, loc - n * .13, n * .45 + V((0, .85, .1)), L, w, PLATE, near(loc), bend=V((0, .2, -.2)), bendk=.3, sides=7, rings=5, flat=.5, profile=lambda t: (1 - t ** 2.2) * (.85 + .3 * t))
    for s in (1, -1):
        for y, z, bone in ((-.9, 1.25, 'FrontUpperLeg'), (.75, 1.2, 'BackUpperLeg'), (-1.0, .55, 'FrontLowerLeg'), (1.05, .6, 'BackLowerLeg')):
            loc, n = K.hit(bt, V((LX * s + 2 * s, y - .5, z)), V((-s, .25, 0)))
            if loc: K.tongue(bits, loc - n * .1, n * .5 + V((0, .1, .85)), .5, .24, PLATE, f'{bone}.{"L" if s > 0 else "R"}', bend=V((s, 0, 0)), bendk=.3, sides=7, rings=5, flat=.5, profile=lambda t: 1 - t ** 2.2)
    for k in range(15 if not IMM else 0):
        t = k / 14; y = -1.5 + 2.1 * t; loc, _ = K.hit(bt, V((0, y, 4)), V((0, 0, -1)))
        if not loc: continue
        for x in ((0,) if k % 2 else (-.13, .13)): K.tongue(fire, loc + V((x, 0, -.08)), V((x * 1.8, .45 + .3 * t, 1)), (.8 - .4 * t) * R.uniform(.85, 1.15), .15, MANE, near(loc), bend=V((0, 1, .2)), bendk=.5, sides=6, rings=6, flat=.6, profile=lambda q: max(.05, .75 + 1.1 * q - 1.85 * q * q))
if IMM:
    for i, (a, L, y) in enumerate(((0, .95, -1.0), (.45, 1.0, -1.05), (-.45, 1.0, -1.05), (.85, .95, -.95), (-.85, .95, -.95), (1.25, .8, -.85), (-1.25, .8, -.85))):      # the stalks, fanned over his shoulders, an eye on the end of each
        d = V((math.sin(a), 0, math.cos(a))); loc, _ = K.hit(bt, V((0, y, 1.75)) + d * 3, -d)
        if not loc: continue
        P0 = loc - d * .15; P1 = P0 + (d * .8 + V((0, .15, .45))) * L * .42; P2 = P1 + (d * .45 + V((0, -.45, .55))) * L * .42
        C = [P0.lerp(P1, t).lerp(P1.lerp(P2, t), t) for t in [k / 9 for k in range(10)]]; vs = []
        for k, p in enumerate(C): u, w = K.frame((C[min(k + 1, 9)] - C[max(k - 1, 0)]).normalized()); vs += [p + (u * math.cos(math.tau * j / 8) + w * math.sin(math.tau * j / 8)) * (.1 - .004 * k) for j in range(8)]
        bits.add(vs, [(k * 8 + j, k * 8 + (j + 1) % 8, k * 8 + 8 + (j + 1) % 8, k * 8 + 8 + j) for k in range(9) for j in range(8)], TAIL, [k / 9 for k in range(10) for _ in range(8)], ['Torso3'] * 80)
        K.ellipsoid(bits, P2, (.17, .17, .17), TAIL, 'Torso3', seg=10, rings=7); K.ellipsoid(bits, P2 + V((0, -.07, 0)), (.13, .13, .13), EYE, 'Torso3', seg=10, rings=7, g=1); K.ellipsoid(bits, P2 + V((0, -.185, 0)), (.024, .03, .085), NOSE, 'Torso3', seg=6, rings=5)
    for s, x in ((1, 'L'), (-1, 'R')):
        up_, dn_ = V((LX * s, -.9, 1.02)), V((LX * s, -.98, .4)); ax = (up_ - dn_).normalized()
        N.ring(bits, dn_ + ax * .3, ax, .37, .5, .06, IRON, f'FrontLowerLeg.{x}', sides=12, bulge=.02); N.ring(bits, dn_ + ax * .52, ax, .39, .1, .1, IRON, f'FrontLowerLeg.{x}', sides=12); N.ring(bits, dn_ + ax * .02, ax, .39, .12, .09, HORNS, f'FrontLowerLeg.{x}', sides=12)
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
if CORE and not CHR and not IMM: parts.append(fire.build())

def paint(P):
    n1, n2 = P.noise(2.5), P.noise(7.0, 2, 4); hh = P.pid == HEAD
    f = u = None
    for H, HF, UP, SD, HS in HEADS:
        q = (P.pos - np.array(H, np.float32)) / HS; a, b = (q * np.array(HF, np.float32)).sum(-1, keepdims=True), (q * np.array(UP, np.float32)).sum(-1, keepdims=True)
        side = np.ones_like(a) if len(HEADS) == 1 else (P.x * SD.x * np.sign(H.x) * np.sign(SD.x) > 0); f, u = (a, b) if f is None else (np.where(side, a, f), np.where(side, b, u))
    if FOX:
        d, m, l, pale, dark = rgb(44, 58, 104), rgb(80, 104, 170), rgb(130, 156, 214), rgb(196, 206, 228), rgb(34, 28, 42)
        col = mix(P.fur(d, m, l, 9, 9, (1, .35, 1)), m * P.occ, .72); col = mix(col, l * P.occ, ss(.45, .75, n1) * .35); belly = ss(-.05, -.75, P.up + (n1 - .5) * .4); col = mix(col, pale * P.occ, np.maximum(belly * .6, ss(-.7, -1.1, P.y) * ss(1.6, 1.4, P.z) * .8))
        col = mix(col, d * P.occ, ss(.55, .95, P.up) * .45); col = mix(col, dark * (.8 + .5 * n2), ss(1.12, .7, P.z + (n1 - .5) * .35))
        face = mix(col, pale * P.occ, ss(-.02, -.16, u) * .85); face = mix(face, d, np.exp(-((f - .3) / .11) ** 2 - ((u - .06) / .05) ** 2) * .85); face = mix(face, dark, ss(.62, .72, f) * ss(-.12, -.05, u) * .6)
        tail = mix(mix(P.fur(d, m, l, 11, 9, (1, .25, 1)), m * P.occ, .6), l, ss(.2, -.8, P.up) * .5); ear = mix(m, d, ss(.4, .9, P.g)) * P.occ
        return P.layer(col, [(HEAD, face), (TAIL, tail), (MANE, mix(rgb(40, 34, 52), rgb(74, 70, 98), P.g) * P.occ), (EAR, ear), (NOSE, rgb(24, 20, 26) * np.ones_like(col)), (MOUTH, rgb(120, 42, 46) * np.ones_like(col)), (TOOTH, mix(rgb(206, 190, 160), rgb(255, 250, 236), P.g)), (CLAW, mix(rgb(26, 22, 30), rgb(70, 64, 76), P.g)), (EYE, rgb(120, 240, 220) * np.ones_like(col))])
    if HEC:
        d, m, l, dark = rgb(104, 12, 46), rgb(180, 32, 88), rgb(222, 84, 128), rgb(40, 30, 34)
        cell = P.noise(17, 2, 6); hide = lambda: mix(mix(P.hide(d, m, l, 3.0), d, ss(.5, .3, cell) * .55), l, ss(.6, .75, cell) * .3)                                       # a hide pebbled like scales
        col = hide(); col = mix(col, dark * P.occ, ss(.62, .74, P.noise(4.5, 2, 9)) * ss(1.5, 1.8, P.z) * .8); col = mix(col, dark * (.8 + .5 * n2), ss(1.18, .92, P.z + (n1 - .5) * .35))
        face = hide(); face = mix(face, dark * (.8 + .5 * n2), np.maximum(ss(.34, .5, f + (n2 - .5) * .12), ss(-.12, -.22, u) * ss(.1, .25, f)) * .95); face = mix(face, dark, np.exp(-((f - .33) / .1) ** 2 - ((u - .06) / .05) ** 2) * .85)
        return P.layer(col, [(HEAD, face), (TAIL, mix(col, d, .3)), (MANE, mix(rgb(22, 18, 24), rgb(64, 58, 70), P.g) * P.occ), (EAR, dark * (.7 + .5 * ss(-.4, .8, P.up))), (NOSE, mix(rgb(70, 36, 26), rgb(166, 100, 68), ss(.0, 1, P.up))), (MOUTH, rgb(96, 26, 34) * np.ones_like(col)), (TOOTH, mix(rgb(206, 186, 150), rgb(255, 250, 234), P.g)), (PLATE, P.horn(rgb(146, 122, 96), rgb(222, 208, 180), rgb(252, 248, 234))), (CLAW, mix(rgb(26, 22, 24), rgb(84, 76, 78), P.g)), (EYE, rgb(255, 170, 70) * np.ones_like(col))])
    if MAS:
        d, m, l, pale, dark = rgb(84, 58, 44), rgb(168, 124, 90), rgb(212, 172, 134), rgb(226, 200, 172), rgb(30, 20, 13)
        col = P.hide(d, m, l, 3.2); ribs = (.5 + .5 * np.cos((P.y + .15 * P.z) * math.tau / .2)) ** 3 * ss(-.75, -.5, P.y) * ss(.35, .15, P.y) * ss(1.2, 1.4, P.z) * ss(2.0, 1.75, P.z); col = mix(col, d, ribs * .3)
        col = mix(col, pale, ss(.2, -.7, P.up) * .4 + ss(.3, .1, P.z) * .55); col = mix(col, dark, ss(1.05, .75, P.z) * ss(.25, .45, P.z) * .55); col = mix(col, dark, ss(-.35, -.05, P.y) * 0) * P.occ
        toe = np.abs(np.sin((np.abs(P.x) - LX) * math.pi / (.088 * F))); col = mix(col, dark, ss(.3, .05, 1 - toe) * 0 + ss(.22, .1, P.z) * ss(.25, .0, np.abs(np.abs(np.abs(P.x) - LX) - .044 * F) / .05) * .6)
        ax = np.abs(P.x) / HEADS[0][4]; w = .5 + .5 * np.sin(ax * 62 + u * 9 + n2 * 2)                          # folds running down the cheeks and flews
        face = mix(col, pale * P.occ, ss(.2, .32, f) * ss(-.02, -.08, u) * ss(-.36, -.2, u) * .75)
        face = mix(face, dark, w ** 4 * ss(.12, .17, ax) * ss(.06, .0, u) * .55); face = mix(face, dark, np.maximum(ss(-.4, -.66, u) * ss(.06, .1, ax), ss(.26, .32, ax) * ss(-.1, -.2, u) * ss(.1, .2, f)) * .95)
        brow = (.5 + .5 * np.sin(u * 60 - np.cos(P.x * 9) * 5)) ** 5 * ss(.1, .16, u) * ss(-.05, .1, f) * ss(.34, .2, u); face = mix(face, dark, brow * .6); face = mix(face, dark, np.exp(-(ax / .016) ** 2) * ss(.1, .3, f) * ss(.05, -.05, u) * .8)
        face = mix(face, dark, np.exp(-((ax - .15) / .075) ** 2 - ((u - .045) / .06) ** 2) * ss(.1, .2, f) * .97)
        return P.layer(col, [(HEAD, face), (TAIL, P.hide(d, m, l) * P.occ), (EAR, mix(m, dark, ss(.3, 1, P.g) * .6) * P.occ), (MOUTH, mix(rgb(120, 62, 58), rgb(70, 40, 40), P.g) * P.occ), (NOSE, mix(rgb(58, 34, 34), rgb(120, 78, 74), ss(.2, 1, P.up))), (CLAW, mix(rgb(30, 26, 26), rgb(110, 96, 84), P.g)), (EYE, rgb(150, 196, 214) * np.ones_like(col))])
    rock, lit, deep = rgb(62, 52, 54), rgb(116, 100, 98), rgb(26, 20, 24); hot, gold = rgb(236, 84, 18), rgb(255, 196, 60)
    if MAG and not LAV: rock, lit, deep = rgb(38, 31, 34), rgb(76, 64, 64), rgb(14, 10, 13)  # (near black, as the game's light lifts it)
    c1 = np.abs(np.sin(P.noise(2.6, 4, 5) * 17)); crack = ss(.34 if not MAG or LAV else .62, .08, c1); col = P.hide(deep, rock, lit, 4.0); col = mix(col, hot * np.ones_like(col), crack * .95); col = mix(col, gold * np.ones_like(col), ss(.12, .0, c1) * .8)
    col = mix(col, hot * (.7 + .5 * n1), ss(-.1, -.75, P.up) * .65)
    if CHR: rock, lit, deep = rgb(60, 26, 21), rgb(106, 54, 38), rgb(22, 10, 11); col = P.hide(deep, rock, lit, 4.0) * (.8 + .4 * n2); col = mix(col, rgb(30, 27, 25) * P.occ, ss(.5, .75, n1) * .6); col = mix(col, rgb(136, 72, 44) * P.occ, ss(-.2, -.8, P.up) * .5)
    if IMM:
        rock, lit, deep = rgb(36, 40, 62), rgb(74, 80, 112), rgb(12, 14, 26); col = P.hide(deep, rock, lit, 4.0) * (.8 + .4 * n2); col = mix(col, rgb(176, 112, 116) * P.occ, ss(-.1, -.7, P.up) * ss(.9, 1.2, P.z) * .85); one_ = np.ones_like(col)
        return P.layer(col, [(TAIL, P.hide(deep, rock, lit, 5.0)), (HEAD, col), (PLATE, P.horn(rgb(84, 76, 70), rgb(166, 152, 134), rgb(224, 212, 190))), (TOOTH, mix(rgb(170, 140, 100), rgb(250, 236, 204), P.g)), (MOUTH, rgb(190, 60, 70) * one_), (NOSE, rgb(16, 6, 8) * one_), (CLAW, mix(rgb(60, 48, 34), rgb(160, 140, 104), P.g)), (EYE, mix(rgb(220, 40, 10), rgb(255, 130, 40), ss(-.4, .8, P.up)) * one_), (IRON, P.metal(rgb(56, 52, 78), rgb(176, 172, 200))), (HORNS, rgb(255, 96, 40) * one_)])
    plate = mix(deep, rock, ss(.0, .5, P.g)); plate = mix(plate, lit, ss(.5, 1, P.g) * .55 + .35 * np.clip(P.up, 0, 1)); plate = mix(plate, hot if not CHR else rock, ss(.22, .0, P.g) * .7) * (.85 + .3 * n2)
    fl = mix(mix(rgb(196, 34, 10), rgb(255, 136, 22), ss(0, .42, P.g)), rgb(255, 232, 100), ss(.35, .85, P.g))
    return P.layer(col, [(TAIL, col), (HEAD, col), (PLATE, plate), (MANE, fl), (TOOTH, mix(rgb(120, 92, 70), rgb(244, 226, 190), P.g)), (MOUTH, mix(rgb(130, 24, 8), hot, .5) * np.ones_like(col)), (CLAW, mix(rgb(24, 20, 22), rgb(96, 84, 80), P.g)), (EYE, (rgb(255, 226, 90) if not CHR else rgb(214, 255, 60)) * np.ones_like(col)),
                         (IRON, P.metal(rgb(24, 26, 44), rgb(112, 122, 158)) if LAV else P.metal(rgb(52, 46, 48), rgb(168, 156, 152)) if MAG else P.metal(rgb(110, 48, 20), rgb(236, 146, 82))), (HORNS, P.horn(rgb(28, 22, 22), rgb(96, 82, 76), rgb(170, 150, 136)) if MAG else P.horn(rgb(66, 24, 14), rgb(164, 78, 42), rgb(232, 158, 108)))])
N.finish(NAME, parts, paint, glow=(EYE, HORNS) if IMM else (EYE,) if CHR else (EYE, MANE, MOUTH) if CORE else (EYE,) if FORM == 'fox' else (), strength=.5)
