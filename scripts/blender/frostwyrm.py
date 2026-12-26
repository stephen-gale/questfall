# Builds the frost wyrm (Icecrown's: a dragon's bones raised by the Scourge) in Blender, headless, with
# scripts/blender/dragonkit.py on the drake's joints: a knuckled backbone and bare ribs round a heart of cold blue
# fire, a horned skull with burning sockets, legs of jointed bone, and vast wings gone to spars, with only rags of
# their membrane left. Reference brief: mobs/frostwyrm/reference-brief.md (models branch).
#
#   python scripts/blender/frostwyrm.py <out dir> frostwyrm
#   python scripts/blender/frostwyrm.py <out dir> sindragosa     (the queen of them: bone gone brown and gold, great dark horns,
#     wings strung from finger to finger with violet sinew, a violet mane; Icecrown Citadel)
# writes <out>/<name>.glb (Idle, Run, Bite, Hit, Death), frostwyrm.blend and frostwyrm_texture.png.
import bpy, sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector as Vec
import dragonkit as D, drake
from dragonkit import V, build, standard_parts, rgb, cone, loft, Part, resample, keyed
OUT = (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])[-2]
QUEEN = sys.argv[-1] == 'sindragosa'
R = random.Random(7)
P = dict(drake.OLD_P); F = dict(drake.OLD_F)
P['wing'] = [(0.26, -0.35, 1.5), (1.25, 0.1, 2.35), (2.1, -0.35, 3.05)]
P['fingers'] = [(4.1, 0.1, 2.75), (3.9, 1.15, 1.9), (3.05, 1.95, 1.3), (1.95, 2.1, 1.1)]
KNOT = lambda f, a, b: (a, a) if int(f * 58) % 2 else (b, b)       # vertebra, gap, vertebra
F['trunk_r'] = [(i / 58, tuple(q * k for q in KNOT(i / 58, 0.055, 0.115))) for i in range(59) for k in (min(1, 0.35 + 2.4 * i / 58) * (1.25 if 24 < i < 46 else 1),)]
F['trunk_n'] = 59; F['trunk_sides'] = 6
F['head_r'] = [(-0.15, (0.13, 0.13)), (0.02, (0.24, 0.23)), (0.18, (0.27, 0.24)), (0.34, (0.21, 0.18)), (0.5, (0.15, 0.13)), (0.75, (0.14, 0.11)), (0.93, (0.13, 0.1)), (1.02, (0.05, 0.04))]
F['jaw_r'] = [(0, (0.13, 0.08)), (0.3, (0.1, 0.05)), (0.7, (0.085, 0.045)), (0.95, (0.08, 0.05)), (1.0, (0.03, 0.02))]
P['pupil'] = False       # (2026-12-26, beside WoW's: a bare skull with fire in the sockets, no eyeballs)
F['jaw_drop'] = 0.1; F['eye_r'] = (0.028, 0.06, 0.036); F['eye_tilt'] = 28; F['eye_front'] = 0.6; F['eye_in'] = 0.93; F['brow'] = 2.1
F['teeth'] = [(0.4, 0.07), (0.49, 0.1), (0.58, 0.08), (0.67, 0.11), (0.76, 0.08), (0.85, 0.13), (0.94, 0.09)]
F['horns'] = [((0.05, 0.2, -0.1), (-0.3, 0.36, -0.3), 0.045, None), ((0.85, 0.0, 0.08), (0.78, 0.0, 0.24), 0.04, None)]      # (and the great ones, below)
F['spikes'] = [(0.08 + 0.0345 * i, 0.13 + 0.2 * math.exp(-((i - 16) / 6) ** 2), 0.05) for i in range(26)]
F['club'] = [(0.02, 0.3, 0.04, (-60, 0, 60)), (0.07, 0.24, 0.04, (-80, -30, 30, 80))]
bone = lambda a, b: [(a * k, a * k) for k in b]
F['back_r'] = bone(0.13, (1.35, 0.95, 0.85, 0.8, 0.5)); F['front_r'] = bone(0.12, (1.35, 0.95, 0.85, 0.8, 0.5))
F['claw'] = 0.15; F['spar_r'] = (0.1, 0.06)
PAL = dict(main=rgb(196, 198, 180), light=rgb(238, 234, 208), dark=rgb(128, 140, 140), belly=rgb(196, 198, 178), belly_d=rgb(96, 110, 114), mem=rgb(96, 112, 124), mem_l=rgb(150, 176, 186), mem_d=rgb(40, 52, 68),
           horn=rgb(168, 160, 136), horn_d=rgb(92, 92, 88), horn_l=rgb(238, 230, 200), tooth=rgb(246, 240, 214), tooth_d=rgb(150, 150, 130), spike=rgb(196, 194, 172), spike_d=rgb(110, 122, 122), mouth=rgb(24, 40, 62), steel=rgb(120, 212, 226), steel_d=rgb(22, 92, 122), **{k: rgb(120, 212, 226) for k in ('gold', 'gold_d', 'cloth', 'cloth_d', 'leather', 'leather_d', 'wood', 'wood_d')})
if QUEEN:
    F['horns'] = [((0.05, 0.13, 0.16), (-0.62, 0.34, 1.15), 0.13, (0, 0, -0.3)), ((0.0, 0.2, 0.06), (-0.72, 0.66, 0.42), 0.11, (0, 0, -0.16)), ((0.05, 0.2, -0.08), (-0.42, 0.5, -0.2), 0.07, None), ((0.3, 0.08, 0.2), (0.1, 0.14, 0.52), 0.055, None), ((0.85, 0.0, 0.08), (0.78, 0.0, 0.32), 0.05, None), ((0.3, 0.1, -0.12), (0.2, 0.16, -0.42), 0.045, None)]
    F['spikes'] = [(0.08 + 0.0345 * i, 0.2 + 0.26 * math.exp(-((i - 16) / 6) ** 2), 0.06) for i in range(26)]; F['club'] = [(0.02, 0.75, 0.07, (-50, 50)), (0.07, 0.5, 0.06, (-90, 0, 90))]
    PAL.update(main=rgb(196, 164, 98), light=rgb(244, 220, 152), dark=rgb(110, 88, 54), belly=rgb(164, 136, 84), belly_d=rgb(76, 60, 42), mem=rgb(98, 52, 82), mem_l=rgb(146, 84, 118), mem_d=rgb(46, 24, 44), horn=rgb(58, 46, 46), horn_d=rgb(28, 22, 26), horn_l=rgb(120, 100, 88), spike=rgb(96, 78, 56), spike_d=rgb(44, 34, 30))
A = dict(drake.OLD_A, wing_spread=0, wing_fold=0.02, run_flap=34)

def parts(P):
    out = standard_parts(P, F); out = [o for o in out if o[0].name != 'Membrane']
    bones, rags = Part('Ribs', smooth=True), Part('Rags'); hips, mid, chest = (Vec(P[k]) for k in ('hips', 'mid', 'chest'))
    for k in range(8):       # the ribs: from the backbone round and under, longest behind the shoulders
        t = k / 7; c = chest.lerp(mid, t * 1.05) + V(0, 0.08, 0.02); w = 0.42 * (1 - 0.42 * abs(t - 0.3) ** 1.2); h = 0.78 * (1 - 0.45 * t)
        pts = [c + V(0.03, 0, 0.0), c + V(w * 0.75, 0.05, 0.02), c + V(w * 1.05, 0.02, -h * 0.35), c + V(w * 0.9, -0.08, -h * 0.72), c + V(w * 0.3, -0.18, -h * 0.98)]
        loft(bones, pts, [0.05, 0.06, 0.06, 0.05, 0.014], D.R_LIMB, ['chest', 'hips'], sides=5, up=(0, 1, 0))
    for a, b, r in ((chest + V(0.05, -0.1, 0.1), chest + V(0.5, 0.3, 0.3), 0.15), (hips + V(0.02, -0.12, 0.08), hips + V(0.42, 0.22, 0.2), 0.16), (hips + V(0.05, 0.05, 0.0), hips + V(0.34, 0.5, -0.12), 0.1)):       # shoulder blades and hips
        loft(bones, [a, a.lerp(b, 0.5) + V(0.03, 0, 0.05), b], [(r * 0.8, 0.05), (r * 1.2, 0.06), (r * 0.5, 0.03)], D.R_LIMB, ['chest' if a.y < 0 else 'hips'], sides=6)
    for leg, B in ((P['back_leg'], ['thigh.L', 'shin.L', 'foot.L']), (P['front_leg'], ['upperarm.L', 'forearm.L', 'hand.L'])):       # knuckles at the joints
        for i in (1, 2, 3): p = Vec(leg[i]); loft(bones, [p - V(0, 0, 0.13), p, p + V(0, 0, 0.13)], [0.05, 0.155, 0.05], D.R_LIMB, [B[i - 1]], sides=7, up=(0, 1, 0))
        p = Vec(leg[1]); cone(bones, p, p + V(0.08, 0.32, 0.1), 0.07, [B[0]], region=D.R_HORN, sides=5, n=3)
    W = [Vec(p) for p in P['wing']]; tips = [Vec(p) for p in P['fingers']]
    for p, b in ((W[1], 'wing1.L'), (W[2], 'wing2.L')): cone(bones, p, p + V(0.1, -0.12, 0.55), 0.09, [b], region=D.R_HORN, sides=6, n=4, bend=V(0.1, 0, 0))
    for i, t in enumerate(tips):       # each finger ends in a scythe of claw, with a knuckle halfway
        b = f'finger{i}.L'; d = (t - W[2]).normalized(); m = W[2].lerp(t, 0.52); loft(bones, [m - d * 0.12, m, m + d * 0.12], [0.05, 0.1, 0.05], D.R_SPAR, [b], sides=6, up=(0, 1, 0)); cone(bones, W[2].lerp(t, 0.93), t + d * 0.45 + V(0, 0, -0.25), 0.085, [b], region=D.R_HORN, sides=5, n=5, bend=V(0, 0, 0.16))
        nx = tips[i + 1] if i < 3 else Vec(P['wing_attach']) + V(0.5, 0.8, 0)
        for k in range(8):       # the rags: strips hung off the finger towards the next one
            u = 0.06 + 0.115 * k + R.uniform(-0.02, 0.02); r0 = W[2].lerp(t, u); to = (W[2].lerp(nx, u) - r0); L = R.uniform(0.4, 0.95) * (1.15 - 0.55 * u)
            if to.length > 1e-3: cone(rags, r0, r0 + to.normalized() * min(to.length * 0.95, L) + V(0, 0, -0.25 * L), 0.12 + 0.05 * R.random(), [b], region=D.R_MEMBRANE, sides=4, n=4, flat=0.14, up=tuple(d), bend=V(0, 0, -0.06))
    if QUEEN:       # her wings are strung: sinews all the way across from each finger to the next, close as a harp's
        for i, t in enumerate(tips):
            nx = tips[i + 1] if i < 3 else Vec(P['wing_attach']) + V(0.5, 0.8, 0); base = W[2] if i < 3 else W[0]
            for k in range(15): u = 0.1 + 0.058 * k; r0 = W[2].lerp(t, u); r1 = base.lerp(nx, u if i < 3 else 0.25 + 0.75 * u); m = r0.lerp(r1, 0.5) + (W[2] - r0) * 0.1 + V(0, 0, -0.06); loft(rags, [r0, m, r1], [(0.05, 0.025), (0.04, 0.02), (0.05, 0.025)], D.R_MEMBRANE, [f'finger{i}.L'], sides=4)
        for i in range(1, 5):       # the mane
            c = Vec(P['neck'][i])
            for q in (-0.9, -0.3, 0.3, 0.9): cone(rags, c + V(0.16 * q, 0, 0.1), c + V(0.42 * q, 0.42, 0.34 - 0.25 * abs(q)), 0.1, [f'neck_{i - 1}'], region=D.R_MEMBRANE, sides=4, n=3, flat=0.4)
    for k in range(9): u = k / 8; r0 = W[0].lerp(W[1], u * 2) if u < 0.5 else W[1].lerp(W[2], u * 2 - 1); cone(rags, r0, r0 + V(0.05, 0.55 * R.uniform(0.6, 1.2), -0.55), 0.14, ['wing1.L' if u < 0.5 else 'wing2.L'], region=D.R_MEMBRANE, sides=4, n=4, flat=0.14, up=(1, 0, 0), bend=V(0, 0, -0.08))
    for p in (bones, rags): p.fixed = [{c[0]: 1.0} if len(c) == 1 else None for c in p.cand]
    if not QUEEN:       # one tall blade of bone standing off the back of the skull, and a ram's horn of ice curled round each cheek
        hb = Vec(P['neck'][-1]); hd = Vec(P['head_dir']).normalized(); up = Vec((0, hd.z, -hd.y)); at = lambda f, x, h: hb + hd * (P['head_len'] * f) + V(x, 0, 0) + up * h; crown = Part('Crown', smooth=True)
        cone(crown, at(0.1, 0, 0.16), at(-0.42, 0, 1.02), 0.13, ['head'], region=D.R_HORN, sides=7, n=6, flat=0.7, bend=(0, 0.04, 0.02))
        for s in (1, -1):
            ram, fr_ = resample([at(0.06, 0.14 * s, 0.14), at(-0.12, 0.31 * s, 0.25), at(-0.33, 0.4 * s, 0.14), at(-0.36, 0.45 * s, -0.12), at(-0.14, 0.48 * s, -0.27), at(0.1, 0.5 * s, -0.18), at(0.14, 0.51 * s, -0.02)], 15)
            loft(crown, ram, [0.075 + 0.04 * math.sin(math.pi * min(1, f * 1.6)) if f < 0.5 else 0.11 * (1 - (f - 0.5) / 0.5) ** 0.8 + 0.004 for f in fr_], D.R_STEEL, ['head'], sides=9)
        crown.fixed = [{'head': 1.0} for _ in crown.cand]; out.append((crown, False, 0))
    beard = Part('Beard')       # dried hide hanging off the throat
    for i in range(1, 5):
        c = Vec(P['neck'][i])
        for s in (-1, 0, 1): cone(beard, c + V(0.07 * s, 0, -0.06), c + V(0.12 * s, 0.12, -0.42 - 0.1 * (i % 2)), 0.09, [f'neck_{i - 1}'], region=D.R_MEMBRANE, sides=4, n=3, flat=0.2)
    beard.fixed = [{c[0]: 1.0} for c in beard.cand]
    return out + [(bones, True, 0), (rags, True, 0), (beard, False, 0)]

_eyes = D.eyes
def eyes(name, P, rig, mat, segs):       # and the cold fire in its ribs, licking up the neck and out between them
    e = _eyes(name, P, rig, mat, segs); part = Part('Heart', smooth=True); c = Vec(P['chest']) + V(0, 0.12, -0.32)
    loft(part, [c + V(0, -0.36, 0), c + V(0, -0.2, 0.02), c, c + V(0, 0.32, 0.03), c + V(0, 0.6, 0.06)], [0.02, 0.2, 0.27, 0.2, 0.02], 0, ['chest'], sides=9)
    for k in range(9): a = math.tau * k / 9; d = V(math.sin(a), 0.25 * math.cos(k * 2.1), math.cos(a)); cone(part, c + d * 0.12, c + d * (0.52 if k % 2 else 0.42) + V(0, 0.1, 0.12), 0.1, ['chest'], region=0, sides=5, n=4, bend=V(0, 0.1, 0.05))
    for i in range(1, 4): n0, n1 = Vec(P['neck'][i]), Vec(P['neck'][i + 1]); cone(part, n0 + V(0, 0, -0.03), n1 + V(0, 0, -0.12), 0.09, [f'neck_{i}'], region=0, sides=5, n=3)
    j = Vec(P['jaw'][0]).lerp(Vec(P['jaw'][1]), 0.25); loft(part, [j + V(0, 0.1, 0.06), j + V(0, -0.05, 0.08), j + V(0, -0.3, 0.02)], [0.03, 0.085, 0.02], 0, ['head'], sides=6)
    part.fixed = [{q[0]: 1.0} for q in part.cand]
    o = D.build_part(part, rig, segs, mat, False, 0); [o.data.uv_layers.remove(o.data.uv_layers[n]) for n in ('par', 'reg') if n in o.data.uv_layers]
    return D.join([e, o], f'{name}_Eyes')
D.eyes = eyes
build('Sindragosa' if QUEEN else 'Frostwyrm', P, PAL, A, parts, OUT, opts=dict(plates=26, belly_from=2, belly_to=3, eye_glow=1.6), eye_colour=(0.25, 0.8, 1.0))
