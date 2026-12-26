# Builds the Drake (models/drake source GLB) in Blender, headless, with scripts/blender/dragonkit.py: an adolescent
# dragon the size of a horse, lean and long-necked, on four legs, with wings broader than its body is long. A red
# drake: crimson scales darkening to maroon down the spine, gold belly plates, pale ivory wing membranes veined in
# rust, two horns swept back off the skull with a pair of cheek horns under them, a row of spikes down the neck and
# back, and the tail ending in a spiked club. Glowing yellow eyes.
#
#   python scripts/blender/drake.py <out dir> [variant]      (variant: black, blue, nether, infinite, nazan; the default is red)
#
# Writes <out>/drake.glb (Idle, Run, Bite, Hit, Death), <out>/drake.blend and <out>/Drake_texture.png.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dragonkit import build, standard_parts, rgb

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = args[0]; VARIANT = args[1] if len(args) > 1 else 'red'

P = dict(
    hips=(0, 0.75, 1.25), mid=(0, 0.1, 1.32), chest=(0, -0.55, 1.42),
    neck=[(0, -0.55, 1.42), (0, -0.95, 1.78), (0, -1.2, 2.12), (0, -1.38, 2.42), (0, -1.55, 2.62)],
    head_dir=(0, -1, -0.22), head_len=0.85,
    jaw=[(0, -1.62, 2.5), (0, -2.3, 2.33)],
    tail=[(0, 0.75, 1.25), (0, 1.35, 1.1), (0, 1.95, 0.88), (0, 2.55, 0.65), (0, 3.15, 0.48), (0, 3.75, 0.38), (0, 4.3, 0.35)],
    back_leg=[(0.38, 0.75, 1.15), (0.54, 0.3, 0.8), (0.54, 0.72, 0.3), (0.54, 0.55, 0.3), (0.54, 0.3, 0.28)],
    front_leg=[(0.38, -0.5, 1.2), (0.48, -0.3, 0.8), (0.5, -0.52, 0.47), (0.5, -0.6, 0.3), (0.5, -0.85, 0.28)],
    wing=[(0.28, -0.35, 1.78), (1.15, -0.05, 2.35), (2.05, 0.05, 2.75)],
    fingers=[(3.15, 0.35, 2.95), (3.0, 1.15, 2.15), (2.35, 1.6, 1.7), (1.55, 1.6, 1.55)],
    wing_attach=(0.32, 0.9, 1.5),
    eye=((0.21, -1.86, 2.69), (0.065, 0.095, 0.045), 0.45),
)
# Low-slung, as a drake on the ground is: everything dropped by DROP (the legs' feet put back on the ground).
DROP = 0.25
def _drop(p): return (p[0], p[1], max(0.03, p[2] - DROP)) if p[2] > 0.1 else p
P = {k: ([_drop(q) for q in v] if isinstance(v, list) else (_drop(v) if k in ('hips', 'mid', 'chest', 'wing_attach') else v)) for k, v in P.items()}
P['eye'] = ((0.21, -1.86, 2.69 - DROP), (0.065, 0.095, 0.045), 0.45)
F = dict(
    trunk_r=[(0, (0.03, 0.03)), (0.05, (0.11, 0.1)), (0.09, (0.17, 0.15)), (0.14, (0.1, 0.1)), (0.35, (0.16, 0.17)),
             (0.5, (0.3, 0.33)), (0.57, (0.44, 0.47)), (0.68, (0.48, 0.55)), (0.78, (0.44, 0.55)), (0.84, (0.29, 0.33)),
             (0.92, (0.22, 0.24)), (1, (0.2, 0.22))],
    head_r=[(-0.15, (0.2, 0.21)), (0.05, (0.27, 0.27)), (0.25, (0.27, 0.25)), (0.42, (0.21, 0.18)), (0.7, (0.18, 0.14)),
            (0.92, (0.17, 0.13)), (1.0, (0.14, 0.1)), (1.04, (0.08, 0.06))],
    head_lift=[(-0.2, 0.04), (0.3, 0.07), (1.1, 0.0)],
    jaw_r=[(0, (0.16, 0.09)), (0.3, (0.15, 0.08)), (0.7, (0.12, 0.065)), (0.95, (0.09, 0.05)), (1.0, (0.05, 0.03))],
    jaw_scale=(1.2, 1.35), jaw_drop=0.03, eye_at=(0.3, 0.36), eye_r=(0.05, 0.1, 0.055), eye_tilt=14,
    teeth=[(0.45, 0.04), (0.55, 0.04), (0.64, 0.045), (0.73, 0.045), (0.82, 0.05), (0.92, 0.08)],
    horns=[((0.05, 0.12, 0.17), (-0.75, 0.3, 0.5), 0.075, (0, 0, 0.12)),
           ((0.02, 0.21, 0.02), (-0.45, 0.44, -0.04), 0.05, None),
           ((0.32, 0.17, 0.15), (0.16, 0.22, 0.3), 0.03, None)],
    spikes=[(0.2 + 0.034 * i, 0.12 + 0.13 * (1 - abs(i - 13) / 13), 0.06) for i in range(23)],
    club=[(0.09, 0.17, 0.045, (-75, -35, 0, 35, 75, 115, -115))],
    back_r=[(0.32, 0.38), (0.2, 0.22), (0.13, 0.13), (0.12, 0.08), (0.08, 0.05)],
    front_r=[(0.27, 0.3), (0.17, 0.17), (0.12, 0.12), (0.11, 0.08), (0.08, 0.05)],
    claw=0.11, spar_r=(0.07, 0.035), membrane_th=0.03,
)
PALETTES = {
    # The red drake (the Wetlands' and Grim Batol's): crimson, gold belly, ivory membranes.
    'red': dict(main=rgb(176, 34, 24), light=rgb(222, 78, 42), dark=rgb(86, 14, 14), belly=rgb(240, 190, 98),
                belly_d=rgb(176, 104, 42), mem=rgb(236, 214, 172), mem_l=rgb(252, 242, 214), mem_d=rgb(150, 58, 38),
                horn=rgb(232, 214, 170), horn_d=rgb(72, 36, 24), horn_l=rgb(255, 248, 222), tooth=rgb(252, 246, 224),
                tooth_d=rgb(200, 180, 130), spike=rgb(244, 164, 72), spike_d=rgb(112, 20, 16), mouth=rgb(84, 12, 16)),
    # The black drake (the Burning Steppes'): charcoal, ember-orange belly and membranes.
    'black': dict(main=rgb(52, 40, 40), light=rgb(92, 72, 64), dark=rgb(22, 16, 18), belly=rgb(250, 168, 70),
                  belly_d=rgb(190, 90, 30), mem=rgb(232, 96, 34), mem_l=rgb(255, 170, 70), mem_d=rgb(110, 28, 14),
                  horn=rgb(226, 206, 160), horn_d=rgb(40, 26, 20), horn_l=rgb(255, 244, 214), tooth=rgb(250, 244, 220),
                  tooth_d=rgb(190, 170, 120), spike=rgb(232, 120, 50), spike_d=rgb(40, 20, 18), mouth=rgb(90, 16, 12)),
    # The blue drake (Winterspring's and Azshara's): cobalt, pale icy belly and membranes.
    'blue': dict(main=rgb(40, 96, 196), light=rgb(90, 150, 230), dark=rgb(18, 36, 98), belly=rgb(222, 236, 248),
                 belly_d=rgb(130, 160, 200), mem=rgb(210, 220, 246), mem_l=rgb(244, 248, 255), mem_d=rgb(60, 80, 160),
                 horn=rgb(236, 230, 210), horn_d=rgb(40, 50, 90), horn_l=rgb(255, 255, 240), tooth=rgb(250, 250, 240),
                 tooth_d=rgb(190, 190, 170), spike=rgb(150, 200, 255), spike_d=rgb(24, 40, 110), mouth=rgb(60, 14, 30)),
    # The nether drakes (Netherstorm's, Blade's Edge's and Shadowmoon's): teal shot with violet, a fan of tall horns.
    'nether': dict(gold=rgb(44, 146, 156), gold_d=rgb(22, 52, 96), main=rgb(26, 118, 132), light=rgb(92, 206, 204), dark=rgb(34, 26, 82), belly=rgb(150, 232, 224),
                   belly_d=rgb(70, 110, 160), mem=rgb(118, 78, 190), mem_l=rgb(196, 150, 240), mem_d=rgb(40, 24, 96),
                   horn=rgb(150, 220, 226), horn_d=rgb(50, 34, 104), horn_l=rgb(230, 255, 250), tooth=rgb(236, 250, 250),
                   tooth_d=rgb(150, 180, 200), spike=rgb(140, 236, 240), spike_d=rgb(60, 36, 130), mouth=rgb(60, 20, 80)),
    # The Infinite flight's (the Caverns of Time): charcoal, white lightning in the cracks of hide and wing.
    'infinite': dict(main=rgb(58, 62, 66), light=rgb(104, 110, 112), dark=rgb(22, 24, 30), belly=rgb(92, 98, 100),
                     belly_d=rgb(44, 48, 54), mem=rgb(66, 72, 76), mem_l=rgb(112, 120, 122), mem_d=rgb(24, 26, 32),
                     horn=rgb(150, 156, 154), horn_d=rgb(30, 32, 38), horn_l=rgb(236, 255, 250), tooth=rgb(236, 250, 246),
                     tooth_d=rgb(150, 170, 170), spike=rgb(206, 250, 242), spike_d=rgb(40, 46, 52), mouth=rgb(70, 24, 90), crack=rgb(200, 255, 246)),
    # Nazan (Hellfire Ramparts): a nether drake gone grey, in violet-silver plate, a blue crystal lance on his brow, Vazruden on his back.
    'nazan': dict(main=rgb(146, 136, 128), light=rgb(196, 186, 172), dark=rgb(74, 66, 72), belly=rgb(196, 176, 190),
                  belly_d=rgb(120, 100, 130), mem=rgb(150, 138, 124), mem_l=rgb(196, 184, 160), mem_d=rgb(70, 60, 60),
                  horn=rgb(150, 210, 214), horn_d=rgb(70, 62, 110), horn_l=rgb(230, 255, 255), tooth=rgb(240, 246, 240),
                  tooth_d=rgb(170, 170, 160), spike=rgb(180, 172, 160), spike_d=rgb(70, 62, 66), mouth=rgb(70, 30, 70),
                  gold=rgb(206, 186, 226), gold_d=rgb(62, 54, 108), cloth=rgb(176, 44, 44), cloth_d=rgb(110, 22, 26), leather=rgb(92, 84, 124),
                  leather_d=rgb(36, 32, 58), wood=rgb(110, 90, 80), wood_d=rgb(50, 40, 40), steel=rgb(120, 214, 255), steel_d=rgb(40, 110, 220)),
}
# the Obsidian Sanctum's three of the twilight flight, the Ruby Sanctum's Saviana, Vyragosa of the blue
PALETTES['twilight'] = dict(PALETTES['blue'], main=rgb(52, 34, 138), light=rgb(94, 72, 200), dark=rgb(18, 10, 58), belly=rgb(98, 112, 206), belly_d=rgb(48, 48, 130), mem=rgb(108, 58, 214), mem_l=rgb(92, 124, 255), mem_d=rgb(38, 18, 104), horn=rgb(158, 146, 196), horn_d=rgb(50, 38, 96), spike=rgb(120, 104, 232), spike_d=rgb(34, 22, 96), paw=rgb(104, 104, 190))
PALETTES['saviana'] = dict(PALETTES['black'], main=rgb(60, 26, 22), light=rgb(150, 66, 34), dark=rgb(22, 10, 12), belly=rgb(240, 160, 74), mem=rgb(226, 78, 26), mem_l=rgb(244, 118, 46), mem_d=rgb(86, 22, 12), paw=rgb(228, 126, 66))
PALETTES['green'] = dict(PALETTES['blue'], main=rgb(42, 132, 66), light=rgb(104, 190, 92), dark=rgb(14, 54, 38), belly=rgb(230, 178, 84), belly_d=rgb(150, 98, 40), mem=rgb(206, 178, 82), mem_l=rgb(240, 216, 130), mem_d=rgb(70, 96, 36), horn=rgb(216, 196, 150), horn_d=rgb(92, 76, 44), spike=rgb(232, 170, 74), spike_d=rgb(110, 74, 26), paw=rgb(196, 170, 70))
PALETTES['emberstrife'] = dict(PALETTES['black'], main=rgb(40, 20, 20), light=rgb(112, 44, 30), dark=rgb(14, 8, 10), belly=rgb(226, 148, 72), belly_d=rgb(120, 56, 26), mem=rgb(238, 92, 24), mem_l=rgb(255, 150, 58), mem_d=rgb(96, 24, 10), paw=rgb(190, 104, 48))
PALETTES['vyragosa'] = dict(PALETTES['blue'], main=rgb(24, 122, 142), light=rgb(92, 204, 206), dark=rgb(8, 44, 62), belly=rgb(240, 228, 190), belly_d=rgb(150, 140, 110), mem=rgb(232, 216, 170), mem_l=rgb(255, 246, 216), mem_d=rgb(70, 110, 116), spike=rgb(160, 236, 230), spike_d=rgb(14, 70, 84), paw=rgb(150, 206, 200))
import dragonshape as S
OLD_P, OLD_F = P, F      # (frostwyrm.py's bones are strung on these)
P, F, _A = S.drake()
if VARIANT == 'nether':       # (2026-12-26, beside WoW's: a sleek wedge of a head, one tall blade of horn off the back of the skull, ridged
    F['horns'] = [((0.0, 0.24, -0.04), (-0.4, 0.33, 0.0), 0.05, None), ((0.04, 0.22, -0.16), (-0.26, 0.31, -0.24), 0.04, None)]      # plates down brow and nape, a forked fin of a tail)
    F['head_r'] = [(-0.2, (0.28, 0.31)), (0.05, (0.3, 0.31)), (0.26, (0.29, 0.27)), (0.45, (0.22, 0.2)), (0.7, (0.17, 0.145)), (0.9, (0.12, 0.105)), (1.0, (0.075, 0.07)), (1.04, (0.04, 0.035))]
    F['jaw_r'] = [(0, (0.2, 0.12)), (0.3, (0.18, 0.105)), (0.7, (0.12, 0.075)), (0.95, (0.07, 0.05)), (1.0, (0.035, 0.03))]
    F['teeth'] = [(0.42, 0.045), (0.52, 0.06), (0.62, 0.05), (0.72, 0.07), (0.82, 0.05)]; F['head_lift'] = [(-0.2, 0.05), (0.3, 0.08), (0.8, 0.02), (1.1, -0.06)]
    F['spikes'] = [(0.46 + 0.034 * i, 0.07, 0.06) for i in range(8)] + [(0.33, 0.3, 0.1), (0.37, 0.34, 0.1), (0.73, 0.4, 0.12)]; F['club'] = [(0.0, 0.01, 0.01, (0,))]
if VARIANT == 'nazan':
    F['horns'] = [((-0.02, 0.2, 0.04), (-0.8, 0.5, 0.2), 0.055, None), ((0.02, 0.21, -0.06), (-0.5, 0.42, -0.2), 0.045, None)]
    F['spikes'] = [(0.2 + 0.034 * i, 0.1, 0.05) for i in range(9)]; F['club'] = [(0.02, 0.75, 0.09, (-60, 0, 60, 180))]
EYES = {'infinite': (0.75, 1.0, 0.95), 'nazan': (0.4, 0.85, 1.0), 'red': (1.0, 0.82, 0.18), 'black': (1.0, 0.55, 0.08), 'blue': (0.55, 0.95, 1.0), 'nether': (0.8, 1.0, 1.0)}
A = _A
for c_ in PALETTES.values(): c_.setdefault('gold', c_['belly']); c_.setdefault('gold_d', c_['belly_d']); c_.setdefault('paw', c_['light'] * 0.5 + c_['belly'] * 0.5); c_.setdefault('cloth', c_['paw']); c_.setdefault('cloth_d', c_['dark']); [c_.setdefault(k, c_['horn']) for k in ('leather', 'wood', 'steel')]; [c_.setdefault(k, c_['horn_d']) for k in ('leather_d', 'wood_d', 'steel_d')]
OLD_A = dict(size=1.0, wing_spread=0, wing_fold=0.12, wing_sweep=0, run_flap=30, jaw_open=35, bite_flare=15, death_drop=0.5)
def drake_parts(P): return standard_parts(P, F) + [(S.folds(P, 5, (0.27, 0.2)), True, 0)] + ([(S.cone_club(P, F), False, 0)] if not F['club'] else [])

def nether_parts(P):
    """The horn, the lapped ridges and the tail's fin."""
    from dragonkit import Part, cone, V, R_HORN, R_GOLD, R_MEMBRANE
    one = Part('Crest'); hb = V(P['neck'][-1]); hd = V(P['head_dir']).normalized(); up = V(0, hd.z, -hd.y); at = lambda f, h: hb + hd * (P['head_len'] * f) + up * h
    cone(one, at(-0.02, 0.22), at(-0.3, 1.02), 0.15, ['head'], region=R_HORN, sides=6, n=6, flat=0.45, up=tuple(hd), bend=(0, 0.1, 0))
    for k, f in enumerate((0.42, 0.24, 0.06, -0.14)): cone(one, at(f + 0.16, 0.17 + 0.03 * k), at(f - 0.17, 0.33 + 0.045 * k), 0.13 + 0.02 * k, ['head'], region=R_GOLD, sides=5, n=3, flat=1.5, up=(0, 0, 1))
    t0, t = V(P['tail'][-2]), V(P['tail'][-1])
    for s, L in ((1, 1.0), (-1, 0.72)): cone(one, t0.lerp(t, 0.55), t + V(0, 0.62 * L, 0.72 * s * L), 0.2, ['tail_5'], region=R_MEMBRANE, sides=5, n=5, flat=0.25, up=(0, 0, 1), bend=(0, 0.1, -0.12 * s))
    one.fixed = [{c[0]: 1.0} for c in one.cand]
    return standard_parts(P, F) + [(S.folds(P, 5, (0.27, 0.2)), True, 0), (one, False, 0)]

def nazan_parts(P):
    """Nazan's plate and his rider, on the drake's own parts."""
    from dragonkit import Part, loft, cone, V, R_GOLD, R_STEEL, R_CLOTH, R_LEATHER, R_HORN
    out = standard_parts(P, F); one, two = Part('Plate', smooth=True), Part('Plates', smooth=True)
    hb = V(P['neck'][-1]); hd = V(P['head_dir']).normalized(); up = V(0, hd.z, -hd.y); at = lambda f, x, h: hb + hd * (P['head_len'] * f) + V(1, 0, 0) * x + up * h
    # the mask over his skull and snout, swept up behind in points, and the long blue lance standing forward from it
    loft(one, [at(-0.1, 0, 0.1), at(0.15, 0, 0.13), at(0.5, 0, 0.1), at(0.85, 0, 0.06), at(1.1, 0, 0.02)], [(0.26, 0.2), (0.33, 0.24), (0.29, 0.2), (0.25, 0.17), (0.14, 0.1)], R_GOLD, ['head'], sides=8)
    cone(one, at(0.85, 0, 0.08), at(2.75, 0, 0.02), 0.2, ['head'], region=R_STEEL, sides=6, n=5, flat=0.6)
    for s in (1, -1):
        cone(one, at(0.15, 0.2 * s, 0.2), at(-0.55, 0.34 * s, 0.85), 0.16, ['head'], region=R_GOLD, sides=5, bend=(0, 0, -0.12), flat=0.5); cone(one, at(0.4, 0.16 * s, 0.22), at(0.1, 0.26 * s, 0.62), 0.1, ['head'], region=R_GOLD, sides=5, flat=0.5); cone(one, at(0.05, 0.2 * s, 0.3), at(-0.3, 0.27 * s, 0.66), 0.07, ['head'], region=R_STEEL, sides=5, flat=0.7)
    # rings of plate down the neck, a saddle, and plates on wing arms, haunches and shins
    N_ = [V(q) for q in P['neck']]
    for i in range(1, len(N_)): d = (N_[i] - N_[i - 1]).normalized(); c = N_[i - 1].lerp(N_[i], 0.5); r = 0.42 - 0.05 * i; loft(one, [c - d * 0.17, c + d * 0.02, c + d * 0.1], [(r + 0.1, r + 0.12), (r + 0.02, r + 0.04), (r - 0.08, r - 0.06)], R_GOLD if i % 2 else R_LEATHER, [f'neck_{i - 1}'], sides=10)
    W = [V(q) for q in P['wing']]
    for a, b, bone in ((W[0], W[1], 'wing1.L'), (W[1], W[2], 'wing2.L')): loft(two, [a.lerp(b, t) for t in (0.08, 0.3, 0.7, 0.95)], [(0.13, 0.13), (0.19, 0.18), (0.16, 0.15), (0.08, 0.08)], R_GOLD, [bone], sides=8)
    cone(two, W[1], W[1] + V(-0.1, -0.35, 0.3), 0.1, ['wing2.L'], region=R_GOLD, sides=5)
    for leg, bones in ((P['back_leg'], ('thigh.L', 'shin.L')), (P['front_leg'], ('upperarm.L', 'forearm.L'))):
        L_ = [V(q) for q in leg]
        for k, bone in enumerate(bones): q = 0.3 - 0.1 * k; loft(two, [L_[k].lerp(L_[k + 1], t) for t in (0.1, 0.4, 0.85, 1.0)], [(q, q), (q + 0.05, q + 0.05), (q - 0.04, q - 0.04), (q - 0.1, q - 0.1)], R_LEATHER if k else R_GOLD, [bone], sides=8)
    # Vazruden: a fel orc in the same plate astride the shoulders
    S = V(P['chest']) + V(0, 0.18, 0.5); B = ['chest']; g_ = 1.4; q = lambda x, y, z: S + V(x * g_, y * g_, z * g_)
    loft(one, [q(0, 0.4, 0.0), q(0, 0.1, 0.08), q(0, -0.3, 0.0)], [(0.420, 0.168), (0.476, 0.224), (0.336, 0.140)], R_LEATHER, B, sides=8); loft(one, [q(0, 0.05, 0.1), q(0, 0.02, 0.38), q(0, -0.03, 0.66), q(0, -0.03, 0.8)], [(0.238, 0.210), (0.252, 0.210), (0.378, 0.252), (0.168, 0.140)], R_GOLD, B, sides=10, up=(0, -1, 0))
    loft(one, [q(0, -0.05, 0.78), q(0, -0.09, 0.88), q(0, -0.09, 1.02), q(0, -0.06, 1.1)], [(0.112, 0.112), (0.175, 0.182), (0.161, 0.168), (0.056, 0.070)], R_CLOTH, B, sides=9, up=(0, -1, 0))
    [cone(one, q(0.05 * s, -0.19, 0.86), q(0.08 * s, -0.25, 0.97), 0.02, B, region=R_HORN, sides=4, n=3) for s in (1, -1)]; [cone(one, q(0, -0.05 + 0.06 * k, 1.09 - 0.02 * k), q(0, 0.02 + 0.09 * k, 1.27 - 0.05 * k), 0.045, B, region=R_LEATHER, sides=4, n=3) for k in range(3)]
    for s in (1, -1):
        loft(one, [q(0.14 * s, 0.05, 0.14), q(0.42 * s, -0.12, 0.1), q(0.5 * s, 0.02, -0.28), q(0.5 * s, -0.12, -0.36)], [0.154, 0.161, 0.126, 0.070], R_LEATHER, B, sides=7); loft(one, [q(0.27 * s, -0.02, 0.62), q(0.4 * s, -0.08, 0.4), q(0.22 * s, -0.34, 0.32)], [0.112, 0.105, 0.084], R_GOLD, B, sides=7); loft(one, [q(0.17 * s, -0.02, 0.76), q(0.32 * s, -0.02, 0.76), q(0.46 * s, -0.02, 0.6)], [(0.140, 0.084), (0.238, 0.140), (0.168, 0.084)], R_GOLD, B, sides=8)
        for a, h in ((0.2, 0.42), (0.32, 0.5), (0.42, 0.34)): cone(one, q(a * s, 0.0, 0.76 - 0.3 * max(0, a - 0.3)), q((a + 0.12) * s, 0.06, 0.76 + h), 0.075, B, region=R_GOLD, sides=5, bend=(0.06 * s, 0, 0), flat=0.6)
    one.fixed = [{c[0]: 1.0} for c in one.cand]; two.fixed = [{c[0]: 1.0} for c in two.cand]
    return out + [(one, False, 0), (two, True, 0)]


if __name__ == '__main__':
  name = 'Drake' if VARIANT == 'red' else f'Drake_{VARIANT}'
  build(name, P, PALETTES[VARIANT], A, {'nazan': nazan_parts, 'nether': nether_parts}.get(VARIANT, drake_parts), OUT, opts=dict(eye_glow=0.5, plates=34, belly_from=0.46, belly_to=0.98, belly_w=(0.54, 0.64), coats={k: PALETTES[k] for k in ('black', 'blue', 'infinite', 'twilight', 'saviana', 'emberstrife', 'vyragosa')} if VARIANT == 'red' else None),
        eye_colour=EYES[VARIANT])
