# Builds the Dragon (models/wyrm source GLB: the dragon peaks' boss, the Ember Wyrm) in Blender, headless, with
# scripts/blender/dragonkit.py, grown from the Drake's joints (scripts/blender/drake.py): a grown dragon, heavier in
# the chest and haunches, its neck longer and its head bigger, crowned with three pairs of horns swept back and a
# frill of spikes at the jaw, big blade-spikes down its back and a heavier spiked club on its tail, and wings broader
# still. A black dragon of the lava: charcoal scales with a deep red sheen, a molten orange belly and membranes like
# embers, glowing red-orange eyes.
#
#   python scripts/blender/dragon.py <out dir>
#
# Writes <out>/dragon.glb (Idle, Run, Bite, Hit, Death), <out>/dragon.blend and <out>/Dragon_texture.png.
import sys, os, copy, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dragonkit import build, standard_parts, rgb
from mathutils import Vector
import drake

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = args[0]; VARIANT = args[1] if len(args) > 1 else ''      # ('infinite': Aeonus's coat; keristrasza, eregos, cyanigosa)

P = copy.deepcopy(drake.P)
# a longer neck (each joint up the neck further from the chest) and the head with it
c = Vector(P['chest'])
P['neck'] = [tuple(c + (Vector(q) - c) * 1.2) for q in P['neck']]
shift = Vector(P['neck'][-1]) - Vector(drake.P['neck'][-1])
P['jaw'] = [tuple(Vector(q) + shift) for q in P['jaw']]
eye_c = Vector(drake.P['eye'][0]) + shift
P['head_len'] = 1.0
P['jaw'][1] = tuple(Vector(P['jaw'][0]) + (Vector(P['jaw'][1]) - Vector(P['jaw'][0])) * 1.18)
P['eye'] = (tuple(eye_c + Vector((0.05, -0.08, 0.01))), (0.075, 0.11, 0.05), 0.45)
# broader wings: each finger's tip and the wrist further out from the shoulder
w0 = Vector(P['wing'][0])
P['wing'] = [tuple(w0 + (Vector(q) - w0) * 1.15) for q in P['wing']]
P['fingers'] = [tuple(w0 + (Vector(q) - w0) * 1.22) for q in P['fingers']]

F = copy.deepcopy(drake.F)
sc = lambda keys, k: [(f, (r[0] * k, r[1] * k) if isinstance(r, tuple) else r * k) for f, r in keys]
F['trunk_r'] = sc(F['trunk_r'], 1.22)
F['head_r'] = sc(F['head_r'], 1.22)
F['jaw_r'] = sc(F['jaw_r'], 1.2)
F['back_r'] = [(a * 1.25, b * 1.25) for a, b in F['back_r']]
F['front_r'] = [(a * 1.25, b * 1.25) for a, b in F['front_r']]
F['claw'] = 0.14
F['teeth'] = [(0.42, 0.05), (0.51, 0.05), (0.6, 0.055), (0.69, 0.055), (0.78, 0.06), (0.86, 0.06), (0.94, 0.1)]
F['eye_r'] = (0.06, 0.12, 0.065); F['eye_at'] = (0.3, 0.37); F['brow'] = 1.15
F['horns'] = [((0.05, 0.14, 0.2), (-0.85, 0.34, 0.62), 0.1, (0, 0, 0.15)),       # the great horns
              ((0.0, 0.24, 0.1), (-0.7, 0.55, 0.3), 0.075, (0, 0, 0.1)),         # the second pair, out to the side
              ((-0.05, 0.27, -0.05), (-0.5, 0.58, -0.08), 0.055, None),           # the third, low
              ((0.25, 0.27, -0.12), (0.1, 0.48, -0.22), 0.04, None),             # jaw frill
              ((0.42, 0.23, -0.12), (0.3, 0.42, -0.2), 0.035, None),
              ((0.34, 0.2, 0.22), (0.12, 0.3, 0.42), 0.04, None)]                # a spike off each brow
F['spikes'] = [(0.2 + 0.03 * i, 0.18 + 0.2 * (1 - abs(i - 15) / 15), 0.09) for i in range(27)]
F['club'] = [(0.09, 0.26, 0.06, (-80, -40, 0, 40, 80, 120, -120)), (0.06, 0.18, 0.045, (-60, 0, 60))]
F['spar_r'] = (0.09, 0.045)
F['trunk_n'] = 36; F['trunk_sides'] = 14; F['wing_grid'] = (7, 4)

PAL = dict(main=rgb(70, 34, 32), light=rgb(120, 54, 42), dark=rgb(26, 14, 14), belly=rgb(255, 160, 54),
           belly_d=rgb(200, 70, 20), mem=rgb(236, 100, 30), mem_l=rgb(255, 178, 70), mem_d=rgb(96, 22, 12),
           horn=rgb(232, 212, 168), horn_d=rgb(40, 24, 20), horn_l=rgb(255, 246, 220), tooth=rgb(252, 246, 224),
           tooth_d=rgb(200, 180, 130), spike=rgb(244, 140, 54), spike_d=rgb(50, 18, 14), mouth=rgb(150, 40, 10))
A = dict(size=1.25, wing_spread=0, wing_fold=0.12, wing_sweep=0, run_flap=26, jaw_open=38, bite_flare=18, death_drop=0.6)

if VARIANT == 'infinite': PAL = drake.PALETTES['infinite']
# Northrend's three consorts and guardians (briefs: mobs/<name>/reference-brief.md on the models branch): cream wings and throat on
# all three, each with a crown of its own.
pale = dict(belly=rgb(240, 226, 196), belly_d=rgb(172, 150, 112), mem=rgb(236, 220, 188), mem_l=rgb(255, 246, 222), mem_d=rgb(150, 126, 92), tooth=rgb(252, 246, 224), tooth_d=rgb(200, 180, 130),
            horn=rgb(236, 222, 190), horn_d=rgb(120, 92, 60), horn_l=rgb(255, 250, 230), mouth=rgb(120, 40, 40), leather=rgb(196, 176, 120), leather_d=rgb(104, 84, 48), steel=rgb(255, 236, 244), steel_d=rgb(170, 190, 236), gold=rgb(250, 234, 200), gold_d=rgb(206, 176, 126), cloth=rgb(200, 180, 140), cloth_d=rgb(120, 96, 60), wood=rgb(110, 90, 80), wood_d=rgb(50, 40, 40))
COATS = {'keristrasza': dict(pale, main=rgb(212, 84, 24), light=rgb(246, 140, 60), dark=rgb(96, 22, 12), spike=rgb(120, 92, 66), spike_d=rgb(40, 26, 20)),
         'eregos': dict(pale, main=rgb(24, 140, 156), light=rgb(84, 206, 206), dark=rgb(10, 58, 82), spike=rgb(240, 222, 178), spike_d=rgb(150, 116, 70)),
         'cyanigosa': dict(pale, main=rgb(28, 112, 178), light=rgb(80, 176, 220), dark=rgb(12, 40, 92), spike=rgb(238, 212, 164), spike_d=rgb(150, 112, 66)),
         # Blackrock's and the marsh's great dragons (briefs: mobs/raids-vanilla): Vaelastrasz the red, Nefarian and Onyxia of the black
         'vaelastrasz': dict(pale, main=rgb(150, 40, 22), light=rgb(206, 84, 44), dark=rgb(70, 14, 10), belly=rgb(196, 170, 104), belly_d=rgb(110, 84, 40), gold=rgb(252, 226, 150), gold_d=rgb(176, 142, 78), mem=rgb(240, 176, 34), mem_l=rgb(255, 222, 92), mem_d=rgb(150, 74, 16), horn=rgb(196, 130, 60), horn_d=rgb(84, 44, 20), horn_l=rgb(246, 206, 140), spike=rgb(232, 142, 60), spike_d=rgb(110, 44, 20), leather=rgb(226, 178, 84), leather_d=rgb(120, 76, 28)),
         # the Sunwell's (brief: mobs/raids-outland): Kalecgos of the blue
         'kalecgos': dict(pale, main=rgb(34, 72, 124), light=rgb(78, 128, 178), dark=rgb(14, 26, 62), belly=rgb(150, 142, 138), belly_d=rgb(84, 78, 84), gold=rgb(168, 158, 158), gold_d=rgb(96, 92, 104), mem=rgb(176, 176, 160), mem_l=rgb(214, 214, 198), mem_d=rgb(92, 96, 104), horn=rgb(52, 56, 88), horn_d=rgb(18, 20, 40), horn_l=rgb(120, 130, 170), leather=rgb(34, 44, 88), leather_d=rgb(14, 18, 44), steel=rgb(236, 246, 255), steel_d=rgb(130, 190, 236), spike=rgb(30, 44, 92), spike_d=rgb(12, 18, 44), cloth=rgb(74, 62, 128), cloth_d=rgb(30, 24, 66)),
         'nefarian': dict(pale, main=rgb(56, 36, 42), light=rgb(128, 74, 62), dark=rgb(16, 11, 17), belly=rgb(152, 124, 116), belly_d=rgb(76, 52, 56), gold=rgb(244, 186, 166), gold_d=rgb(160, 100, 96), mem=rgb(134, 100, 70), mem_l=rgb(190, 156, 104), mem_d=rgb(38, 24, 24), horn=rgb(206, 188, 160), horn_d=rgb(120, 98, 76), horn_l=rgb(248, 238, 214), spike=rgb(224, 150, 62), spike_d=rgb(70, 28, 18), leather=rgb(232, 158, 66), leather_d=rgb(92, 38, 20), wood=rgb(62, 50, 62), wood_d=rgb(18, 14, 20)),
         'onyxia': dict(pale, main=rgb(76, 54, 50), light=rgb(150, 110, 92), dark=rgb(22, 15, 20), belly=rgb(196, 146, 112), belly_d=rgb(112, 68, 56), gold=rgb(255, 176, 134), gold_d=rgb(172, 94, 78), mem=rgb(140, 84, 196), mem_l=rgb(196, 142, 238), mem_d=rgb(58, 28, 92), horn=rgb(172, 160, 184), horn_d=rgb(92, 80, 106), horn_l=rgb(216, 204, 226), spike=rgb(186, 134, 216), spike_d=rgb(74, 40, 104), leather=rgb(214, 162, 226), leather_d=rgb(96, 50, 126), wood=rgb(210, 104, 56), wood_d=rgb(104, 38, 26))}
RAM = VARIANT in ('cyanigosa', 'nefarian', 'onyxia')       # horns curled as a ram's
EYE_ = {'keristrasza': (1.0, 0.8, 0.3), 'eregos': (0.8, 1.0, 1.0), 'cyanigosa': (0.9, 0.7, 1.0), 'vaelastrasz': (1.0, 0.75, 0.2), 'nefarian': (1.0, 0.45, 0.2), 'onyxia': (1.0, 0.85, 0.2), 'kalecgos': (1.0, 0.35, 0.8)}.get(VARIANT, (1.0, 0.35, 0.05))
if VARIANT in COATS:
    PAL = COATS[VARIANT]; F['club'] = [(0.06, 0.2, 0.05, (-60, 0, 60))]
    # a grown dragon of the flights: heavy limbs with great claws, the neck carried forward, the wing's arm standing tall over the back
    # and its fingers falling from the wrist like a tent
    neck = P['neck']; end = Vector(neck[-1]); P['neck'] = [tuple(c + Vector((0, (Vector(q) - c).y * 1.12, (Vector(q) - c).z * 0.62))) for q in neck]; d_ = Vector(P['neck'][-1]) - end
    P['jaw'] = [tuple(Vector(q) + d_) for q in P['jaw']]; P['eye'] = (tuple(Vector(P['eye'][0]) + d_), *P['eye'][1:])
    P['wing'] = [(0.34, -0.2, 1.7), (0.95, 0.35, 2.75), (1.45, -0.25, 3.75)]; P['fingers'] = [(4.1, 0.1, 2.35), (3.3, 0.95, 1.65), (2.3, 1.5, 1.4), (1.35, 1.65, 1.45)]; F['spar_r'] = (0.12, 0.07)
    H = 0.42; lift = lambda q, k=1.0: (q[0], q[1], q[2] + H * k)        # and stood up off the ground
    for k in ('hips', 'mid', 'chest', 'wing_attach'): P[k] = lift(P[k])
    for k in ('neck', 'jaw', 'wing', 'fingers'): P[k] = [lift(q) for q in P[k]]
    P['eye'] = (lift(P['eye'][0]), *P['eye'][1:]); P['tail'] = [lift(q, 1 - i / 6) for i, q in enumerate(P['tail'])]
    for k in ('back_leg', 'front_leg'): P[k] = [lift(q, (1, 0.75, 0.3, 0, 0)[i]) for i, q in enumerate(P[k])]
    for k in ('back_leg', 'front_leg'): P[k] = [(x * 1.2, y, z) for x, y, z in P[k]]
    F['back_r'] = [(a * 1.35, b * 1.3) for a, b in F['back_r']]; F['front_r'] = [(a * 1.5, b * 1.4) for a, b in F['front_r']]; F['claw'] = 0.25; F['trunk_r'] = sc(F['trunk_r'], 1.1); F['head_r'] = sc(F['head_r'], 1.12); F['jaw_r'] = sc(F['jaw_r'], 1.1)
    if not RAM:      # two long horns straight back, a fan of three lesser ones behind the cheek
        F['horns'] = [((0.05, 0.13, 0.2), (-1.25, 0.34, 0.72), 0.1, (0, 0, 0.12)), ((0.12, 0.05, 0.24), (-0.55, 0.12, 0.78), 0.06, None), ((0.0, 0.24, 0.06), (-0.62, 0.5, 0.3), 0.06, None),
                      ((-0.02, 0.26, -0.08), (-0.4, 0.55, -0.04), 0.05, None), ((0.9, 0.0, 0.1), (0.86, 0.0, 0.42 if VARIANT == 'eregos' else 0.24), 0.05, None)]
        F['spikes'] = [(0.2 + 0.034 * i, 0.16 + 0.14 * max(0, 1 - abs(i - 8) / 8), 0.09) for i in range(20)]
    elif VARIANT != 'cyanigosa': F['horns'] = []; F['spikes'] = [(0.24 + 0.034 * i, 0.2 + 0.2 * max(0, 1 - abs(i - 9) / 7), 0.09) for i in range(20)]
    else: F['horns'] = []; F['spikes'] = [(0.3 + 0.036 * i, 0.12, 0.08) for i in range(14)]

# Vaelastrasz, Nefarian and Onyxia: WoW's own great dragons are deep-chested, with a head a quarter of the body and heavy paws
BIG = VARIANT in ('vaelastrasz', 'nefarian', 'onyxia', 'kalecgos'); HK = 1.45 if BIG else 1.0
if BIG:
    hb0 = Vector(P['neck'][-1]); P['head_len'] *= HK; P['jaw'] = [tuple(hb0 + (Vector(q) - hb0) * HK) for q in P['jaw']]
    F['head_r'] = sc(F['head_r'], 1.34); F['jaw_r'] = sc(F['jaw_r'], 1.34); F['head_lift'] = [(f, v * HK) for f, v in F['head_lift']]; F['teeth'] = [(f, w * HK) for f, w in F['teeth']]; F['eye_r'] = tuple(q * 1.25 for q in F['eye_r'])
    F['horns'] = [((a[0], a[1] * HK, a[2] * HK), (b[0], b[1] * HK, b[2] * HK), r * HK, k) for a, b, r, k in F['horns']]
    F['trunk_r'] = [(f, (r[0] * (1 + 0.14 * k), r[1] * (1 + 0.24 * k))) for f, r in F['trunk_r'] for k in [max(0, 1 - abs(f - 0.62) / 0.3)]]
    for k in ('back_r', 'front_r'): F[k] = [(a * (1, 1, 1.15, 1.6, 1.8)[i], b * (1, 1, 1.15, 1.5, 1.6)[i]) for i, (a, b) in enumerate(F[k])]
    F['claw'] = 0.36; F['club'] = [(0.02 + 0.03 * i, 0.34, 0.11, (-90, -45, 0, 45, 90, 135, 180)) for i in range(4)] if VARIANT == 'vaelastrasz' else [(0.05, 0.75, 0.14, (-90, 90)), (0.1, 0.5, 0.12, (-90, 90)), (0.08, 0.4, 0.1, (0,))]
    PAL.update(cloth=rgb(150, 58, 32) if VARIANT != 'vaelastrasz' else rgb(128, 40, 20), cloth_d=rgb(58, 18, 14)) if VARIANT != 'kalecgos' else None


def consort(P):
    """What the standard dragon lacks: a hanging beard; Cyanigosa's ram's horns and the white crystals standing out of her."""
    from dragonkit import Part, loft, cone, V, R_HORN, R_STEEL, R_LEATHER, R_GOLD, R_WOOD, R_CLOTH
    out = standard_parts(P, F); one = Part('Crown', smooth=True); hb = V(P['neck'][-1]); hd = V(P['head_dir']).normalized(); up = V(0, hd.z, -hd.y); at = lambda f, x, h: hb + hd * (P['head_len'] * f) + V(1, 0, 0) * (x * HK) + up * (h * HK)
    jr, jt = V(P['jaw'][0]), V(P['jaw'][1])
    N_ = [V(q) for q in P['neck']]
    for i in range(len(N_) - 1):        # the throat's fan of pale skin, hanging in folds to the breast
        for j in range(3):
            c = N_[i].lerp(N_[i + 1], j / 3) + V(0, -0.16 + 0.03 * i, -0.24); L = 0.6 - 0.09 * (i + j / 3)
            if BIG: L = L * 1.75 + 0.1; c = c + V(0, 0, 0.06)
            for s in (1, -1): cone(one, c + V(0.1 * s, 0, 0.06), c + V((0.22 - 0.03 * i) * s, 0.2, -L), (0.27 - 0.03 * i) * (1.6 if BIG else 1), [f'neck_{i}'], region=R_GOLD, sides=5, n=4, flat=0.55)
    if BIG:
        W = [V(q) for q in P['wing']]; tips = [V(q) for q in P['fingers']]; m_ = lambda q, s: V(q.x * s, q.y, q.z)
        for s, x in ((1, 'L'), (-1, 'R')):
            for i in range(7):      # folds of rust-red skin round the root of each wing
                t = 0.02 + i * 0.13; c = W[0].lerp(W[1], t); d = (W[1] - W[0]).normalized() * 0.075; q = 0.36 - 0.025 * i; loft(one, [m_(c - d, s), m_(c, s), m_(c + d, s)], [q * 0.7, q, q * 0.7], R_CLOTH, [f'wing1.{x}'], sides=8)
            for i, t in enumerate(tips): d = (t - W[2]).normalized(); cone(one, m_(t - d * 0.45, s), m_(t + d * 0.55, s), 0.13, [f'finger{i}.{x}'], region=R_LEATHER, sides=5, n=4)       # a blade at each finger's end
    if not RAM:
        if VARIANT == 'vaelastrasz':
            for s in (1, -1): cone(one, at(0.86, 0, 0.1), at(0.98, 0, 0.55), 0.12, ['head'], region=R_HORN, sides=6, n=4) if s > 0 else None; cone(one, at(-0.05, 0.3 * s, -0.12), at(-0.4, 0.6 * s, -0.5), 0.07, ['head'], region=R_HORN, sides=6, n=4)
        for k, (f, L) in enumerate(((0.95, 0.75), (0.8, 0.6), (0.65, 0.42)) if VARIANT != 'vaelastrasz' else ((0.98, 1.05), (0.88, 0.9), (0.76, 0.6))):
            for s in ((1, -1) if k else (0,)): c = jr.lerp(jt, f) + V(0.07 * s, 0, -0.03); cone(one, c, c + V(0.05 * s, 0.12, -L), 0.07 * HK, ['jaw'], region=R_LEATHER, sides=5, n=5, bend=(0, -0.12, 0))
    elif VARIANT != 'cyanigosa':
        NEF = VARIANT == 'nefarian'; web = lambda a, b, r, bone, **k: cone(one, a, b, r * HK, [bone], sides=5, n=5, **k)
        for s in (1, -1):
            # the ram's horns: out and back from the brow, round under the cheek and forward again
            p = [at(0.12, 0.14 * s, 0.2), at(-0.12, 0.36 * s, 0.34), at(-0.38, 0.5 * s, 0.2), at(-0.36, 0.6 * s, -0.12), at(-0.02, 0.66 * s, -0.24), at(0.34, 0.68 * s, -0.12)] if NEF else [at(0.12, 0.14 * s, 0.22), at(-0.16, 0.34 * s, 0.42), at(-0.46, 0.46 * s, 0.22), at(-0.4, 0.54 * s, -0.1), at(-0.12, 0.6 * s, -0.16), at(0.02, 0.64 * s, 0.02)]
            loft(one, p, [0.18, 0.23, 0.23, 0.19, 0.12, 0.015], R_HORN, ['head'], sides=8)
            if NEF:
                for a, b, r in (((0.0, 0.1, 0.26), (-0.55, 0.3, 1.15), 0.11), ((-0.1, 0.26, 0.0), (-1.05, 0.95, 0.12), 0.1), ((-0.1, 0.24, -0.16), (-0.75, 0.8, -0.5), 0.08), ((0.0, 0.22, -0.22), (-0.3, 0.5, -0.75), 0.06)): web(at(a[0], a[1] * s, a[2]), at(b[0], b[1] * s, b[2]), r, 'head', region=R_LEATHER, flat=0.8)
                for a, b in (((-0.12, 0.16, 0.2), (-0.7, 0.5, 0.62)), ((-0.16, 0.26, -0.06), (-0.8, 0.8, -0.16))): web(at(a[0], a[1] * s, a[2]), at(b[0], b[1] * s, b[2]), 0.24, 'head', region=R_WOOD, flat=0.25)
                # two long black tusks from the chin, a pale band round each
                c = jr.lerp(jt, 0.72) + V(0.16 * s, 0, -0.06); e = c + V(0.08 * s, 0.05, -1.35); web(c, e, 0.1, 'jaw', region=R_WOOD, bend=(0, 0.1, 0)); loft(one, [c.lerp(e, 0.28), c.lerp(e, 0.4)], [0.15, 0.135], R_HORN, ['jaw'], sides=7)
            else:
                web(at(0.0, 0.26 * s, -0.16), at(-0.35, 0.56 * s, -0.5), 0.05, 'head', region=R_LEATHER); web(jr.lerp(jt, 0.6) + V(0.09 * s, 0, -0.02), jr.lerp(jt, 0.55) + V(0.16 * s, 0.1, -0.32), 0.05, 'jaw', region=R_LEATHER)
        if not NEF:         # a crest of violet spines standing round the back of her skull, orange skin between them
            for k in range(7):
                a = (k - 3) * 0.42; q = lambda r, b, aa=a: at(-0.16 - b, r * math.sin(aa), 0.1 + r * math.cos(aa)); web(q(0.2, 0), q(0.86 if k % 2 else 1.02, 0.42), 0.06, 'head', region=R_LEATHER)
                if k < 6: web(q(0.12, 0.02, a + 0.21), q(0.66, 0.3, a + 0.21), 0.2, 'head', region=R_WOOD, flat=0.25)
        web(at(0.86, 0, 0.1), at(1.0, 0, 0.6) if NEF else at(1.45, 0, 0.42), 0.1, 'head', region=R_LEATHER)
    else:
        gem = lambda a, b, r, bone: loft(one, [a, a.lerp(b, 0.35), b], [(r * 0.55, r * 0.55), (r, r), (0.008, 0.008)], R_STEEL, [bone], sides=5)
        for s in (1, -1):
            p = [at(0.05, 0.16 * s, 0.2), at(-0.2, 0.42 * s, 0.42), at(-0.5, 0.62 * s, 0.38), at(-0.62, 0.72 * s, 0.08), at(-0.42, 0.78 * s, -0.16), at(-0.14, 0.78 * s, -0.16)]
            loft(one, p, [0.13, 0.13, 0.11, 0.09, 0.06, 0.012], R_HORN, ['head'], sides=7)
            for a, b, r in (((0.1, 0.1, 0.24), (-0.25, 0.22, 1.05), 0.12), ((0.0, 0.26, 0.0), (-0.3, 0.72, 0.0), 0.09), ((0.1, 0.24, -0.16), (-0.1, 0.62, -0.32), 0.08)): gem(at(a[0], a[1] * s, a[2]), at(b[0], b[1] * s, b[2]), r, 'head')
            gem(jr.lerp(jt, 0.75) + V(0.08 * s, 0, -0.04), jr.lerp(jt, 0.7) + V(0.2 * s, 0.08, -0.5), 0.08, 'jaw')
            for leg, bone in ((P['front_leg'], 'forearm'), (P['back_leg'], 'shin')): k = V(leg[1]); k.x *= s; [gem(k + V(0, 0.08, 0.1 * j), k + V(0.14 * s * j, 0.5, 0.12 + 0.22 * j), 0.08, bone + ('.L' if s > 0 else '.R')) for j in (0, 1)]
        gem(at(0.95, 0, 0.08), at(1.5, 0, 0.34), 0.11, 'head'); gem(at(0.75, 0, 0.14), at(0.85, 0, 0.62), 0.09, 'head')
    if VARIANT == 'kalecgos':       # white crystal at brow, cheek, chin and elbow, and a cluster for a tail club
        gem = lambda a, b, r, bone: loft(one, [a, a.lerp(b, 0.35), b], [(r * 0.55, r * 0.55), (r, r), (0.008, 0.008)], R_STEEL, [bone], sides=5)
        for s in (1, -1):
            for a, b, r in (((0.2, 0.12, 0.2), (0.05, 0.3, 0.66), 0.06), ((0.0, 0.26, -0.02), (-0.35, 0.6, 0.02), 0.07), ((0.08, 0.24, -0.16), (-0.16, 0.5, -0.36), 0.06), ((0.42, 0.14, 0.16), (0.34, 0.24, 0.42), 0.045)): gem(at(a[0], a[1] * s, a[2]), at(b[0], b[1] * s, b[2]), r * HK, 'head')
            for f, L in ((0.95, 0.5), (0.75, 0.42), (0.55, 0.3)): gem(jr.lerp(jt, f) + V(0.09 * s, 0, -0.05), jr.lerp(jt, f) + V(0.16 * s, 0.08, -0.05 - L), 0.1, 'jaw')
            for leg, bone in ((P['front_leg'], 'forearm'), (P['back_leg'], 'shin')): k = V(leg[1]); k.x *= s; [gem(k + V(0, 0.08, 0.1 * j), k + V(0.14 * s * j, 0.55, 0.12 + 0.22 * j), 0.1, bone + ('.L' if s > 0 else '.R')) for j in (0, 1)]
    one.fixed = [{c[0]: 1.0} for c in one.cand]
    return out + [(one, False, 0)]


name = VARIANT.title() if VARIANT in COATS else 'Dragon'
build(name, P, PAL, A, consort if VARIANT in COATS else lambda P: standard_parts(P, F), OUT, opts=dict(plates=34, belly_from=0.42, belly_to=0.86),
      eye_colour=EYE_)
