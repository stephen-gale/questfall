# Frosty, the frost wyrm whelp that follows you (WoW's own, after a large picture of it, 2026-12-25): a skull as big as its
# body with a round burning socket a side, ribs of tan bone over a cold blue light, dark slate limbs and tail with bone
# knuckles, and slate wings on bone fingers held up behind. The whelp's shape and moves (dragonshape.py's whelp()).
#
#   python scripts/blender/frosty.py <out dir>
# writes <out>/baby_frosty.glb (Idle, Run, Bite, Hit, Death), .blend and _texture.png.
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from mathutils import Vector as Vec
import dragonkit as D, dragonshape as S
from dragonkit import V, build, standard_parts, rgb, cone, loft, Part
OUT = (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])[-1]
P, F, A = S.whelp(); K = 1.42
P.update(neck=[(0, 0.02, 1.14), (0, -0.06, 1.25), (0, -0.12, 1.36)], head_dir=(0, -1, -0.3), head_len=0.6, jaw=[(0, -0.14, 1.27), (0, -0.62, 1.1)],
         wing=[(0.12, 0.12, 1.2), (0.36, 0.26, 1.6), (0.56, 0.24, 1.98)], fingers=[(1.02, 0.42, 2.62), (1.2, 0.56, 2.0), (1.02, 0.6, 1.62), (0.6, 0.52, 1.28)], wing_attach=(0.13, 0.3, 0.96))
big = lambda r, k: tuple(q * k for q in r)
F['head_r'] = [(f, big(r, K * (1.0 if f < 0.4 else 0.92))) for f, r in F['head_r']]; F['jaw_r'] = [(f, big(r, K * 0.95)) for f, r in F['jaw_r']]
F['trunk_r'] = [(f, big(r, 0.62 if f > 0.45 else 1.25)) for f, r in F['trunk_r']]
F['back_r'] = [(0.1, 0.11), (0.085, 0.09), (0.075, 0.075), (0.12, 0.1), (0.11, 0.075)]; F['front_r'] = [(0.07, 0.07), (0.06, 0.06), (0.06, 0.055), (0.085, 0.07), (0.075, 0.05)]; F['claw'] = 0.13
F.update(brow=0.02, eye_at=(0.36, 0.33), eye_r=(0.05, 0.118, 0.105), eye_front=0.45, eye_in=0.98, eye_out=0.0, eye_tilt=8, jaw_scale=(0.95, 0.9), jaw_drop=0.05, spar_r=(0.075, 0.026),
         teeth=[(0.5, 0.07), (0.62, 0.1), (0.74, 0.07), (0.88, 0.11)],
         horns=[((0.1, 0.17, 0.2), (-0.42, 0.42, 0.2), 0.075, (0.08, 0, -0.12)), ((0.2, 0.05, 0.27), (0.12, 0.07, 0.56), 0.05, None)],
         spikes=[(0.06 + 0.055 * i, 0.075, 0.05) for i in range(15)])
bone = dict(main=rgb(240, 198, 172), light=rgb(252, 222, 200), dark=rgb(214, 160, 130), belly=rgb(206, 158, 128), belly_d=rgb(150, 100, 74), horn=rgb(196, 162, 138), horn_d=rgb(110, 78, 62), horn_l=rgb(240, 216, 194), tooth=rgb(250, 238, 220),
            tooth_d=rgb(190, 160, 134), spike=rgb(232, 178, 128), spike_d=rgb(150, 98, 60), mouth=rgb(24, 116, 226), mem=rgb(70, 78, 100), mem_l=rgb(104, 112, 138), mem_d=rgb(28, 32, 44))
slate = dict(bone, main=rgb(62, 70, 90), light=rgb(92, 102, 126), dark=rgb(36, 40, 54), belly=rgb(62, 70, 90), belly_d=rgb(36, 40, 54))
_paint = D.paint
def paint(maps, PAL, opts):   # bone for the skull and the wings' fingers, slate for the rest
    a, b = _paint(maps, bone, opts), _paint(maps, slate, opts); reg = np.floor(maps['par'][..., 2] * 16).astype(int); return np.where(np.isin(reg, (D.R_TRUNK, D.R_LIMB))[..., None], b, a)
D.paint = paint
def parts(P):
    out = standard_parts(P, F); ribs = Part('Ribs', smooth=True); hips, chest = Vec(P['hips']), Vec(P['chest'])
    for k in range(5):
        t = k / 4; c = chest.lerp(hips, t * 0.85) + V(0, 0.05, 0.02); w = 0.25 * (1 - 0.35 * abs(t - 0.3)); h = 0.36 * (1 - 0.3 * t)
        loft(ribs, [c + V(0.02, 0.02, 0), c + V(w * 0.8, 0, 0.02), c + V(w * 1.05, -h * 0.45, -0.02), c + V(w * 0.8, -h * 0.85, -0.05), c + V(w * 0.15, -h, -0.07)], [0.04, 0.046, 0.046, 0.04, 0.015], D.R_SPIKE, ['chest', 'hips'], sides=5, up=(0, 0, 1), s0=0.7, s1=0.9)
    ribs.fixed = [{c[0]: 1.0} if len(c) == 1 else None for c in ribs.cand]; return out + [(ribs, True, 0)]
_eyes = D.eyes
def eyes(name, P, rig, mat, segs):   # and the light between its ribs, in its nose and behind its teeth
    D.pupil_mat = lambda n: mat
    e = _eyes(name, P, rig, mat, segs); part = Part('Heart', smooth=True); c = Vec(P['chest']).lerp(Vec(P['hips']), 0.35) + V(0, -0.08, 0)
    loft(part, [c + V(0, 0, 0.25), c + V(0, 0, 0.13), c, c + V(0, 0, -0.15), c + V(0, 0, -0.27)], [0.04, 0.15, 0.17, 0.13, 0.03], 0, ['chest'], sides=9, up=(0, 1, 0))
    for n in P['_face']['nose']: n = Vec(n); loft(part, [n + V(0, 0.04, 0), n + V(0, -0.012, -0.004), n + V(0, -0.028, -0.006)], [0.036, 0.036, 0.014], 0, ['head'], sides=8, up=(0, 0, 1))
    part.fixed = [{q[0]: 1.0} for q in part.cand]
    o = D.build_part(part, rig, segs, mat, False, 0); [o.data.uv_layers.remove(o.data.uv_layers[n]) for n in ('par', 'reg') if n in o.data.uv_layers]
    return D.join([e, o], f'{name}_Eyes')
D.eyes = eyes
build('Baby_frosty', P, bone, A, parts, OUT, opts=dict(eye_glow=0.55, plates=26, belly_from=2, belly_to=3), eye_colour=(0.0, 0.2, 0.85))
