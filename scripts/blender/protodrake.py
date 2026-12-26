# Builds the proto-drake (Northrend's first dragons: the Storm Peaks' and Utgarde's) in Blender, headless, with
# scripts/blender/dragonkit.py: no forelegs, it walks on the knuckles of its wings; a thick low body and a short neck
# under overlapping slabs of armour, a blunt heavy head with an underslung jaw bristling with tusks, horns raked back
# off the cheeks, long hooked wing blades and a stubby club of a tail. Glacial blue; the Time-Lost one is bronze.
#
# `razorscale` is Ulduar's Razorscale, the same beast in slate violet, cold light in its hide's seams.
#
#   python scripts/blender/protodrake.py <out dir> protodrake|razorscale
# writes <out>/protodrake.glb (Idle, Run, Bite, Hit, Death), protodrake.blend and protodrake_texture.png.
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
import dragonkit as D
from dragonkit import build, standard_parts, rgb, cone, Part, resample, keyed
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = args[-2]; V = Vector
P = dict(
    hips=(0, 0.75, 1.1), mid=(0, 0.1, 1.25), chest=(0, -0.6, 1.4),
    neck=[(0, -0.6, 1.4), (0, -0.95, 1.55), (0, -1.25, 1.66), (0, -1.5, 1.72), (0, -1.7, 1.75)],
    head_dir=(0, -1, -0.24), head_len=0.9, jaw=[(0, -1.6, 1.56), (0, -2.68, 1.26)],
    tail=[(0, 0.75, 1.1), (0, 1.25, 0.98), (0, 1.7, 0.85), (0, 2.1, 0.74), (0, 2.45, 0.66), (0, 2.78, 0.62), (0, 3.05, 0.62)],
    back_leg=[(0.44, 0.75, 1.0), (0.64, 0.28, 0.72), (0.64, 0.78, 0.3), (0.64, 0.58, 0.06), (0.64, 0.26, 0.04)],
    front_leg=[(0.12, -0.45, 1.35), (0.13, -0.4, 1.3), (0.13, -0.35, 1.28), (0.13, -0.3, 1.27), (0.13, -0.2, 1.26)],      # (none: folded away inside the chest)
    wing=[(0.42, -0.55, 1.55), (1.2, -0.2, 2.25), (1.55, -0.85, 0.32)],
    fingers=[(2.75, 0.05, 0.95), (2.7, 0.75, 1.35), (2.2, 1.25, 1.25), (1.5, 1.25, 1.05)],
    wing_attach=(0.4, 0.75, 1.2), eye=((0.2, -1.9, 1.9), (0.06, 0.09, 0.05), 0.4))
F = dict(
    trunk_r=[(0, (0.08, 0.07)), (0.06, (0.17, 0.15)), (0.14, (0.15, 0.14)), (0.3, (0.25, 0.25)), (0.45, (0.42, 0.42)), (0.56, (0.56, 0.52)), (0.68, (0.62, 0.62)), (0.78, (0.56, 0.6)), (0.86, (0.44, 0.45)), (0.93, (0.36, 0.37)), (1, (0.33, 0.33))],
    # (2026-12-26, beside WoW's: a blunt slab of a head, wider at the jaw than the brow, the lower jaw longer than the upper and
    # ringed with great pale fangs standing up outside the lips, small burning eyes deep under a plated brow)
    head_r=[(-0.15, (0.33, 0.32)), (0.05, (0.38, 0.33)), (0.25, (0.36, 0.28)), (0.45, (0.31, 0.22)), (0.7, (0.29, 0.19)), (0.92, (0.27, 0.18)), (1.0, (0.21, 0.14)), (1.04, (0.12, 0.08))],
    head_lift=[(-0.2, 0.02), (0.3, 0.06), (1.1, 0.0)],
    jaw_r=[(0, (0.3, 0.19)), (0.3, (0.32, 0.21)), (0.7, (0.3, 0.19)), (0.92, (0.25, 0.16)), (1.0, (0.15, 0.1))],
    jaw_scale=(1.2, 1.35), jaw_drop=0.03, eye_at=(0.36, 0.3), eye_front=0.7, eye_in=0.95, eye_out=0.02, eye_r=(0.022, 0.066, 0.022), eye_tilt=30, brow=2.6,
    teeth=[(0.5, 0.08), (0.63, 0.1), (0.76, 0.08), (0.9, 0.12)],
    horns=[((0.04, 0.24, 0.16), (-0.62, 0.52, 0.36), 0.095, (0, 0, 0.12)), ((0.02, 0.32, 0.0), (-0.42, 0.62, 0.02), 0.075, (0, 0, 0.05)), ((0.1, 0.3, -0.16), (-0.22, 0.52, -0.3), 0.055, None),
           ((0.86, 0.0, 0.14), (0.88, 0.0, 0.34), 0.055, None)],
    spikes=[], club=[(0.05, 0.24, 0.07, (-80, -40, 0, 40, 80))],
    back_r=[(0.36, 0.42), (0.25, 0.27), (0.16, 0.16), (0.16, 0.1), (0.12, 0.06)], front_r=[(0.05, 0.05)] * 5,
    claw=0.17, spar_r=(0.15, 0.06), membrane_th=0.03, sag=0.34)
PAL = dict(main=rgb(34, 104, 158), light=rgb(96, 176, 214), dark=rgb(14, 36, 78), belly=rgb(206, 220, 214), belly_d=rgb(110, 140, 160), mem=rgb(150, 168, 188), mem_l=rgb(208, 220, 226), mem_d=rgb(46, 70, 110),
           horn=rgb(214, 226, 222), horn_d=rgb(44, 74, 104), horn_l=rgb(250, 255, 250), tooth=rgb(250, 248, 228), tooth_d=rgb(196, 180, 140), spike=rgb(150, 226, 236), spike_d=rgb(26, 74, 122), mouth=rgb(70, 16, 34))
if args[-1] == 'razorscale': PAL.update(main=rgb(76, 52, 88), light=rgb(140, 112, 156), dark=rgb(16, 12, 26), belly=rgb(84, 78, 104), belly_d=rgb(36, 32, 52), mem=rgb(38, 48, 86), mem_l=rgb(74, 92, 142), mem_d=rgb(18, 18, 40), horn=rgb(122, 112, 138), horn_d=rgb(24, 20, 36), horn_l=rgb(190, 184, 206), spike=rgb(92, 78, 112), spike_d=rgb(22, 18, 34), mouth=rgb(30, 60, 96))
A = dict(size=1.0, wing_spread=0, wing_fold=0.0, wing_sweep=0, run_flap=0, wing_walk=24, jaw_open=42, bite_flare=9, death_drop=0.62)

def parts(P):
    out = standard_parts(P, F); arm = Part('Armour'); spikes = Part('JawSpikes')
    tb = ['hips', 'chest'] + [f'neck_{i}' for i in range(4)] + [f'tail_{i}' for i in range(6)]
    path, fr = resample(list(reversed(P['tail'])) + [P['mid'], P['chest']] + P['neck'][1:], 40)
    for k in range(13):         # slabs down the back like roof tiles, each lapping the one behind, and a smaller row either side
        f = 0.13 + 0.066 * k; i = min(range(40), key=lambda j: abs(fr[j] - f)); c = path[i]; rx, rz = keyed(F['trunk_r'], f); d = (path[min(i + 1, 39)] - path[max(i - 1, 0)]).normalized()
        for th, w, L in ((0, 0.62, 0.6), (48, 0.5, 0.48), (-48, 0.5, 0.48)):
            t = math.radians(th); up = V((0, 0, 1)) - d * d.z; up.normalize(); side = d.cross(up).normalized(); n = up * math.cos(t) + side * math.sin(t); r = 1 / math.sqrt((math.cos(t) / rz) ** 2 + (math.sin(t) / rx) ** 2)
            root = c + n * r * 0.86 + d * L * 0.3 * (0.5 + rx); tip = root - d * L * (0.45 + 0.75 * rx) + n * (0.13 + 0.16 * rx)
            cone(arm, root, tip, w * (0.16 + 0.55 * rx), tb, region=D.R_SPIKE, sides=6, n=4, flat=0.28, up=tuple(n), bend=n * 0.05)
    j0, j1 = V(P['jaw'][0]), V(P['jaw'][1])
    for f, L, r in ((0.2, 0.22, 0.055), (0.45, 0.24, 0.06), (0.7, 0.22, 0.055)):       # spurs off the jaw's underside, raked back
        for X in (1, -1):
            w = keyed(F['jaw_r'], f)[0] * 1.05; root = j0.lerp(j1, f) + V((X * w, 0, -0.16)); cone(spikes, root, root + V((X * 0.4, 0.25, -0.7)).normalized() * L, r, ['jaw'], region=D.R_SPIKE, sides=5, n=4)
    for f, L, r in ((0.3, 0.17, 0.05), (0.44, 0.24, 0.062), (0.58, 0.2, 0.055), (0.72, 0.3, 0.07), (0.85, 0.24, 0.06), (0.95, 0.32, 0.066)):       # the fangs, up out of the jaw and outside the lip
        for X in (1, -1):
            w = keyed(F['jaw_r'], f)[0] * (1.12 if f < 0.9 else 0.8); root = j0.lerp(j1, f) + V((X * w, -0.02 if f < 0.9 else -0.06, 0.08)); cone(spikes, root, root + V((X * 0.32, -0.12, 0.95)).normalized() * L, r, ['jaw'], region=D.R_TOOTH, sides=6, n=4, bend=V((X * 0.05, 0, 0)))
    hb = V(P['neck'][-1]); hd = V(P['head_dir']).normalized(); hu = V((0, hd.z, -hd.y)); st = len(arm.verts); crown = Part('Crown')
    for k in range(5):          # slabs lapped down the brow to the nose, the hindmost standing up as a crest
        f = 0.72 - 0.19 * k; rx, rz = keyed(F['head_r'], max(0, f)); c = hb + hd * (P['head_len'] * f) + hu * (rz * 0.72 + 0.05)
        cone(crown, c + hd * 0.12, c - hd * (0.3 + 0.03 * k) + hu * (0.05 + 0.045 * k), rx * (0.72 + 0.1 * k), ['head'], region=D.R_SPIKE, sides=6, n=4, flat=1.0 if False else 0.95, up=tuple(hd), bend=hu * 0.04)
    crown.fixed = [{'head': 1.0} for _ in crown.cand]
    spikes.fixed = [{'jaw': 1.0} for _ in spikes.cand]
    W = [V(p) for p in P['wing']]; plates = Part('WingPlates')
    for a, b, bone, m in ((W[0], W[1], 'wing1.L', 3), (W[1], W[2], 'wing2.L', 4)):          # and slabs down the wing's arm, spurred at the elbow
        for k in range(m): p = a.lerp(b, (k + 0.2) / m); n = V((0.75, -0.45, 0.5)).normalized(); q = p + n * 0.1; cone(plates, q, q + (b - a).normalized() * 0.5 + n * 0.13, 0.2, [bone], region=D.R_SPIKE, sides=6, n=4, flat=0.35, up=tuple(n))
    cone(plates, W[1], W[1] + V((0.15, 0.25, 0.6)), 0.1, ['wing1.L'], region=D.R_HORN, sides=6, n=5, bend=V((0, 0.12, 0)))
    for k in (-1, 0, 1): cone(plates, W[2] + V((0.1 * k, 0, -0.12)), W[2] + V((0.16 * k, -0.42, -0.28)), 0.075, ['wing2.L'], region=D.R_HORN, sides=5, n=4, bend=V((0, 0, 0.08)))
    plates.fixed = [{c[0]: 1.0} for c in plates.cand]
    return out + [(arm, False, 0), (crown, False, 0), (spikes, False, 0), (plates, True, 0)]
build(args[-1].capitalize(), P, PAL, A, parts, OUT, opts=dict(plates=26, belly_from=0.4, belly_to=0.86), eye_colour=(0.4, 0.8, 1.0) if args[-1] == 'razorscale' else (1.0, 0.8, 0.2))
