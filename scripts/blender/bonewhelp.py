# Builds the Frostwing Whelp (Icecrown Citadel's) in Blender, headless: the whelp's shape (dragonshape.py's whelp()) gone to teal
# bone, a knuckled backbone with bare ribs and a cold light in them, a big-browed skull with one great burning socket a side, and
# tattered teal wings hung round it like a shawl. Reference brief: mobs/bonewhelp/reference-brief.md (models branch).
#
#   python scripts/blender/bonewhelp.py <kk, unused> <out dir> bonewhelp
# writes <out>/bonewhelp.glb (Idle, Run, Bite, Hit, Death), bonewhelp.blend and bonewhelp_texture.png.
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector as Vec
import dragonkit as D, dragonshape as S
from dragonkit import V, build, standard_parts, rgb, cone, loft, Part
OUT = (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])[-2]
P, F, A = S.whelp()
def at(R, f):       # the shape's own radii at f along it
    for (a, ra), (b, rb) in zip(R, R[1:]):
        if a <= f <= b: k = (f - a) / max(1e-6, b - a); return tuple(x + (y - x) * k for x, y in zip(ra, rb))
    return R[-1][1] if f > R[-1][0] else R[0][1]
R0 = list(F['trunk_r']); N = 46
F['trunk_r'] = [(i / (N - 1), tuple(q * (0.52 if i % 2 else 0.3) for q in at(R0, i / (N - 1)))) for i in range(N)]; F['trunk_n'] = N; F['trunk_sides'] = 7
for k in ('back_r', 'front_r'): F[k] = [tuple(q * (0.75 if i in (1, 3) else 0.5) for q in r) if isinstance(r, tuple) else r * 0.55 for i, r in enumerate(F[k])] if k in F else F.get(k)
e = P['eye']; P['eye'] = (e[0], (0.095, 0.09, 0.045), *e[2:])
P['pupil'] = False; F['eye_r'] = (0.026, 0.062, 0.044); F['brow'] = 0.85; F['eye_out'] = 0.05; F['jaw_scale'] = (0.9, 1.1); F['teeth'] = [(0.45, 0.05), (0.55, 0.07), (0.65, 0.05), (0.75, 0.08), (0.85, 0.05), (0.93, 0.09)]; F['horns'] = [((0.04, 0.12, 0.13), (-0.34, 0.2, 0.5), 0.07, (0, 0, 0.1)), ((0.0, 0.18, 0.0), (-0.22, 0.3, 0.06), 0.045, None)]
PAL = dict(main=rgb(122, 172, 164), light=rgb(210, 240, 224), dark=rgb(84, 124, 120), belly=rgb(110, 160, 154), belly_d=rgb(40, 74, 82), mem=rgb(52, 104, 104), mem_l=rgb(110, 166, 156), mem_d=rgb(18, 44, 52),
           horn=rgb(140, 170, 156), horn_d=rgb(50, 74, 76), horn_l=rgb(216, 236, 220), tooth=rgb(226, 236, 216), tooth_d=rgb(130, 150, 140), spike=rgb(130, 164, 154), spike_d=rgb(40, 66, 70), mouth=rgb(16, 80, 120))
def parts(P):
    out = standard_parts(P, F); ribs = Part('Ribs', smooth=True); hips, mid, chest = (Vec(P[k]) for k in ('hips', 'mid', 'chest'))
    for k in range(6):
        t = k / 5; c = chest.lerp(hips, t * 0.8) + V(0, 0.05, 0.0); w = 0.2 * (1 - 0.4 * abs(t - 0.3)); h = 0.3 * (1 - 0.35 * t)
        loft(ribs, [c + V(0.02, 0, 0), c + V(w * 0.8, -0.02, 0.01), c + V(w * 1.05, -h * 0.45, -0.02), c + V(w * 0.8, -h * 0.85, -0.05), c + V(w * 0.2, -h, -0.07)], [0.03, 0.033, 0.033, 0.028, 0.01], D.R_LIMB, ['chest', 'hips'], sides=5, up=(0, 0, 1))
    ribs.fixed = [{c[0]: 1.0} if len(c) == 1 else None for c in ribs.cand]
    return out + [(ribs, True, 0)]
_eyes = D.eyes
def eyes(name, P, rig, mat, segs):       # and the cold light between its ribs
    e = _eyes(name, P, rig, mat, segs); part = Part('Heart', smooth=True); c = Vec(P['chest']).lerp(Vec(P['hips']), 0.25) + V(0, -0.08, 0)
    loft(part, [c + V(0, 0, 0.2), c + V(0, 0, 0.1), c, c + V(0, 0, -0.14), c + V(0, 0, -0.28)], [0.02, 0.09, 0.12, 0.08, 0.01], 0, ['chest'], sides=8, up=(0, 1, 0)); part.fixed = [{q[0]: 1.0} for q in part.cand]
    o = D.build_part(part, rig, segs, mat, False, 0); [o.data.uv_layers.remove(o.data.uv_layers[n]) for n in ('par', 'reg') if n in o.data.uv_layers]
    return D.join([e, o], f'{name}_Eyes')
D.eyes = eyes
build('Bonewhelp', P, PAL, A, parts, OUT, opts=dict(eye_glow=1.5, plates=26, belly_from=2, belly_to=3), eye_colour=(0.2, 0.75, 1.0))
