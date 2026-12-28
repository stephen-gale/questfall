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

import dragonshape as S
P, F, A = S.great(); c = Vector(P['chest'])

PAL = dict(main=rgb(70, 34, 32), light=rgb(120, 54, 42), dark=rgb(26, 14, 14), belly=rgb(255, 160, 54),
           belly_d=rgb(200, 70, 20), mem=rgb(236, 100, 30), mem_l=rgb(255, 178, 70), mem_d=rgb(96, 22, 12),
           horn=rgb(232, 212, 168), horn_d=rgb(40, 24, 20), horn_l=rgb(255, 246, 220), tooth=rgb(252, 246, 224),
           tooth_d=rgb(200, 180, 130), spike=rgb(244, 140, 54), spike_d=rgb(50, 18, 14), mouth=rgb(150, 40, 10))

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
# the black flight's plain dragon, and Northrend's raids' (brief: mobs/raids-northrend): Sartharion the black, Malygos the blue, Halion of the twilight
black = dict(pale, main=rgb(62, 30, 28), light=rgb(126, 62, 40), dark=rgb(22, 12, 14), belly=rgb(222, 142, 50), belly_d=rgb(128, 60, 22), gold=rgb(226, 148, 54), gold_d=rgb(138, 66, 24), mem=rgb(214, 116, 40), mem_l=rgb(250, 180, 84), mem_d=rgb(104, 40, 18),
             horn=rgb(226, 200, 144), horn_d=rgb(96, 62, 34), horn_l=rgb(255, 242, 208), spike=rgb(232, 170, 90), spike_d=rgb(110, 54, 26), mouth=rgb(110, 26, 16), cloth=rgb(172, 74, 38), cloth_d=rgb(74, 26, 18), leather=rgb(226, 196, 120), leather_d=rgb(140, 104, 52), paw=rgb(150, 78, 40))
COATS.update({'': black, 'infinite': dict(black, cloth=rgb(74, 80, 84), cloth_d=rgb(28, 30, 36), gold=rgb(92, 98, 100), gold_d=rgb(44, 48, 54), leather=rgb(180, 190, 188), leather_d=rgb(70, 76, 80), paw=rgb(84, 90, 92), **{k: v for k, v in drake.PALETTES['infinite'].items() if k not in ('cloth', 'cloth_d', 'gold', 'gold_d', 'leather', 'leather_d', 'paw')}),
              'sartharion': dict(black, main=rgb(58, 24, 28), light=rgb(116, 50, 40), dark=rgb(18, 9, 13), belly=rgb(228, 150, 44), gold=rgb(232, 158, 48), mem=rgb(222, 138, 46), mem_l=rgb(252, 196, 96), paw=rgb(66, 32, 30)),
              'malygos': dict(pale, main=rgb(28, 78, 150), light=rgb(72, 138, 206), dark=rgb(12, 28, 78), belly=rgb(166, 172, 200), belly_d=rgb(88, 92, 134), gold=rgb(176, 178, 204), gold_d=rgb(96, 98, 140), mem=rgb(160, 176, 196), mem_l=rgb(206, 220, 232), mem_d=rgb(52, 70, 126),
                              horn=rgb(170, 160, 170), horn_d=rgb(74, 70, 96), horn_l=rgb(226, 224, 236), spike=rgb(204, 214, 250), spike_d=rgb(60, 84, 160), cloth=rgb(140, 132, 158), cloth_d=rgb(40, 56, 110), steel=rgb(226, 238, 255), steel_d=rgb(120, 156, 240), paw=rgb(96, 116, 170)),
              'halion': dict(pale, main=rgb(88, 40, 150), light=rgb(142, 84, 200), dark=rgb(38, 16, 78), belly=rgb(176, 150, 158), belly_d=rgb(98, 74, 98), gold=rgb(170, 142, 156), gold_d=rgb(98, 72, 104), mem=rgb(124, 94, 116), mem_l=rgb(168, 134, 150), mem_d=rgb(66, 34, 96),
                             horn=rgb(168, 148, 160), horn_d=rgb(76, 58, 84), horn_l=rgb(224, 208, 214), spike=rgb(176, 120, 214), spike_d=rgb(70, 30, 120), cloth=rgb(130, 70, 170), cloth_d=rgb(54, 22, 96), wood=rgb(112, 56, 168), wood_d=rgb(58, 24, 100), leather=rgb(150, 100, 190), leather_d=rgb(70, 36, 116), paw=rgb(112, 58, 170))})
# (brief: docs/raid-encounters.md): Valithria Dreamwalker of the green, asleep: jade hide, bronze plates down her back, yellow wings, great white horns and one on her nose
COATS['valithria'] = dict(pale, main=rgb(100, 204, 96), light=rgb(196, 244, 120), dark=rgb(26, 118, 66), belly=rgb(206, 190, 128), belly_d=rgb(128, 106, 60), gold=rgb(212, 188, 120), gold_d=rgb(124, 98, 54), mem=rgb(226, 210, 66), mem_l=rgb(250, 240, 132), mem_d=rgb(92, 128, 40), horn=rgb(255, 246, 214), horn_d=rgb(206, 178, 126), horn_l=rgb(255, 252, 234), spike=rgb(196, 112, 50), spike_d=rgb(96, 44, 20), cloth=rgb(168, 92, 46), cloth_d=rgb(80, 36, 18), paw=rgb(150, 186, 96), leather=rgb(244, 166, 62), leather_d=rgb(170, 90, 30))
for k_ in ('', 'sartharion', 'nefarian', 'onyxia'): COATS[k_].update({q: COATS[k_][q] * 1.5 for q in ('main', 'light', 'dark')})      # (the black flight's hide, lifted: it sank to pure black in a dungeon's light)
for c_ in COATS.values(): c_.setdefault('paw', c_['light'] * 0.65 + c_['belly'] * 0.35); c_.setdefault('cloth', c_['light']); c_.setdefault('cloth_d', c_['dark'])
RAM = VARIANT in ('cyanigosa', 'nefarian', 'onyxia', 'malygos')       # horns curled as a ram's
EYE_ = {'keristrasza': (1.0, 0.8, 0.3), 'eregos': (0.8, 1.0, 1.0), 'cyanigosa': (0.9, 0.7, 1.0), 'vaelastrasz': (1.0, 0.75, 0.2), 'nefarian': (1.0, 0.45, 0.2), 'onyxia': (1.0, 0.85, 0.2), 'kalecgos': (1.0, 0.35, 0.8), 'infinite': (0.75, 1.0, 0.95), 'malygos': (0.8, 0.6, 1.0), 'halion': (0.3, 1.0, 0.9), 'valithria': (1.0, 0.85, 0.3)}.get(VARIANT, (1.0, 0.35, 0.05))
if VARIANT in COATS:
    PAL = COATS[VARIANT]
    if VARIANT in ('', 'sartharion', 'infinite', 'halion'): F['horns'] = [((0.92, 0.0, 0.08), (0.99, 0.0, 0.46), 0.075, None)]
    elif not RAM:      # two long horns straight back, a fan of three lesser ones behind the cheek
        F['horns'] = [((0.08, 0.16, 0.2), (-0.62, 0.46, 1.12), 0.14, (0.06, 0, -0.14)), ((0.12, 0.05, 0.24), (-0.55, 0.12, 0.78), 0.06, None), ((0.0, 0.24, 0.06), (-0.62, 0.5, 0.3), 0.06, None),
                      ((-0.02, 0.26, -0.08), (-0.4, 0.55, -0.04), 0.05, None), ((0.9, 0.0, 0.1), (0.86, 0.0, 0.42 if VARIANT == 'eregos' else 0.24), 0.05, None)]
        F['spikes'] = [(0.2 + 0.034 * i, 0.16 + 0.14 * max(0, 1 - abs(i - 8) / 8), 0.09) for i in range(20)]
    elif VARIANT not in ('cyanigosa', 'malygos'): F['horns'] = []; F['spikes'] = [(0.24 + 0.034 * i, 0.2 + 0.2 * max(0, 1 - abs(i - 9) / 7), 0.09) for i in range(20)]
    else: F['horns'] = []; F['spikes'] = [(0.3 + 0.036 * i, 0.12, 0.08) for i in range(14)]

if VARIANT == 'valithria':      # two great horns up and back, orange ones before and behind them, a rhino's on her nose; lapped plates for spines
    F['horns'] = []        # (hers curve: `consort`)
    F['spikes'] = []; A['sleeps'] = True
HK = 1.5       # (the head's trimmings are given for a skull of 0.33 half across: this one's half as big again)
F['horns'] = [((a[0], a[1] * HK, a[2] * HK), (b[0], b[1] * HK, b[2] * HK), r * HK, k) for a, b, r, k in F['horns']]
if VARIANT in ('nefarian', 'onyxia'): F['club'] = [(0.03, 0.8, 0.14, (-90, 90)), (0.08, 0.55, 0.12, (-90, 90)), (0.06, 0.4, 0.1, (0,))]
if VARIANT in ('vaelastrasz', 'nefarian', 'onyxia'): PAL.update(cloth=rgb(150, 58, 32) if VARIANT != 'vaelastrasz' else rgb(128, 40, 20), cloth_d=rgb(58, 18, 14))


def consort(P):
    """What the standard dragon lacks: a hanging beard; Cyanigosa's ram's horns and the white crystals standing out of her."""
    from dragonkit import Part, loft, cone, resample, keyed, V, R_HORN, R_STEEL, R_LEATHER, R_GOLD, R_WOOD, R_CLOTH
    out = standard_parts(P, F); one = Part('Crown', smooth=True); hb = V(P['neck'][-1]); hd = V(P['head_dir']).normalized(); up = V(0, hd.z, -hd.y); at = lambda f, x, h: hb + hd * (P['head_len'] * f) + V(1, 0, 0) * (x * HK) + up * (h * HK)
    jr, jt = V(P['jaw'][0]), V(P['jaw'][1])
    folds_, fan = S.folds(P, 6, (0.44, 0.33)), S.throat(P)
    if not RAM:
        if VARIANT in ('', 'sartharion', 'infinite'):      # the black's: two great horns out from the brow and swept back, a comb of spines behind them
            for s in (1, -1):
                loft(one, [at(0.1, 0.18 * s, 0.2), at(-0.06, 0.42 * s, 0.32), at(-0.28, 0.7 * s, 0.36), at(-0.56, 0.93 * s, 0.48), at(-0.86, 1.04 * s, 0.78)], [0.17, 0.17, 0.14, 0.09, 0.012], R_HORN, ['head'], sides=8)
                for a, b in (((-0.05, 0.08, 0.28), (-0.38, 0.2, 0.78)), ((-0.1, 0.2, 0.22), (-0.5, 0.46, 0.5)), ((-0.05, 0.3, 0.0), (-0.42, 0.62, 0.02)), ((0.0, 0.29, -0.16), (-0.3, 0.52, -0.3))): cone(one, at(a[0], a[1] * s, a[2]), at(b[0], b[1] * s, b[2]), 0.1, ['head'], region=R_CLOTH, sides=6, n=4)
        if VARIANT == 'halion':        # two grey horns laid back off the brow, webbed fins behind the cheek
            for s in (1, -1):
                loft(one, [at(0.1, 0.16 * s, 0.22), at(-0.2, 0.32 * s, 0.44), at(-0.55, 0.44 * s, 0.5), at(-0.95, 0.46 * s, 0.4)], [0.16, 0.16, 0.12, 0.012], R_HORN, ['head'], sides=8)
                for a, b in (((0.0, 0.29, 0.04), (-0.62, 0.86, 0.22)), ((0.0, 0.3, -0.1), (-0.6, 0.82, -0.2)), ((0.02, 0.27, -0.2), (-0.36, 0.6, -0.5))): cone(one, at(a[0], a[1] * s, a[2]), at(b[0], b[1] * s, b[2]), 0.08, ['head'], region=R_LEATHER, sides=5, n=4)
                for a, b in (((-0.02, 0.29, -0.02), (-0.5, 0.74, 0.02)), ((0.0, 0.28, -0.15), (-0.4, 0.64, -0.3))): cone(one, at(a[0], a[1] * s, a[2]), at(b[0], b[1] * s, b[2]), 0.3, ['head'], region=R_WOOD, sides=5, n=4, flat=0.25)
        if VARIANT == 'valithria':
            loft(one, [at(0.88, 0, 0.06), at(1.04, 0, 0.26), at(1.1, 0, 0.5), at(1.04, 0, 0.74), at(0.93, 0, 0.92)], [0.2, 0.17, 0.125, 0.07, 0.01], R_HORN, ['head'], sides=9, up=(1, 0, 0))
            for s in (1, -1):
                loft(one, [at(0.1, 0.17 * s, 0.16), at(-0.02, 0.29 * s, 0.44), at(-0.18, 0.39 * s, 0.74), at(-0.33, 0.45 * s, 1.06), at(-0.42, 0.46 * s, 1.36), at(-0.45, 0.43 * s, 1.66)], [0.24, 0.215, 0.17, 0.125, 0.07, 0.01], R_HORN, ['head'], sides=9, up=(1, 0, 0))
                for a, b, r in (((0.2, 0.1, 0.24), (0.02, 0.18, 0.72), 0.09), ((-0.04, 0.27, 0.12), (-0.5, 0.5, 0.6), 0.1), ((0.0, 0.3, -0.06), (-0.5, 0.62, 0.12), 0.09)): cone(one, at(a[0], a[1] * s, a[2]), at(b[0], b[1] * s, b[2]), r, ['head'], region=R_LEATHER, sides=6, n=4)
        if VARIANT == 'vaelastrasz':
            for s in (1, -1): cone(one, at(0.86, 0, 0.1), at(0.98, 0, 0.55), 0.12, ['head'], region=R_HORN, sides=6, n=4) if s > 0 else None; cone(one, at(-0.05, 0.3 * s, -0.12), at(-0.4, 0.6 * s, -0.5), 0.07, ['head'], region=R_HORN, sides=6, n=4)
        for k, (f, L) in enumerate(() if VARIANT == 'valithria' else ((0.95, 0.75), (0.8, 0.6), (0.65, 0.42)) if VARIANT not in ('vaelastrasz', 'sartharion') else ((0.98, 1.05), (0.88, 0.9), (0.76, 0.6))):
            for s in ((1, -1) if k else (0,)): c = jr.lerp(jt, f) + V(0.07 * s, 0, -0.03); cone(one, c, c + V(0.05 * s, 0.12, -L), 0.07 * HK, ['jaw'], region=R_LEATHER, sides=5, n=5, bend=(0, -0.12, 0))
    elif VARIANT not in ('cyanigosa', 'malygos'):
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
    if VARIANT in ('kalecgos', 'malygos'):       # white crystal at brow, cheek, chin and elbow, and a cluster for a tail club
        gem = lambda a, b, r, bone: loft(one, [a, a.lerp(b, 0.35), b], [(r * 0.55, r * 0.55), (r, r), (0.008, 0.008)], R_STEEL, [bone], sides=5)
        for s in (1, -1):
            for a, b, r in (((0.2, 0.12, 0.2), (0.05, 0.3, 0.66), 0.06), ((0.0, 0.26, -0.02), (-0.35, 0.6, 0.02), 0.07), ((0.08, 0.24, -0.16), (-0.16, 0.5, -0.36), 0.06), ((0.42, 0.14, 0.16), (0.34, 0.24, 0.42), 0.045)): gem(at(a[0], a[1] * s, a[2]), at(b[0], b[1] * s, b[2]), r * HK, 'head')
            for f, L in ((0.95, 0.5), (0.75, 0.42), (0.55, 0.3)): gem(jr.lerp(jt, f) + V(0.09 * s, 0, -0.05), jr.lerp(jt, f) + V(0.16 * s, 0.08, -0.05 - L), 0.1, 'jaw')
            for leg, bone in ((P['front_leg'], 'forearm'), (P['back_leg'], 'shin')): k = V(leg[1]); k.x *= s; [gem(k + V(0, 0.08, 0.1 * j), k + V(0.14 * s * j, 0.55, 0.12 + 0.22 * j), 0.1, bone + ('.L' if s > 0 else '.R')) for j in (0, 1)]
    one.fixed = [{c[0]: 1.0} for c in one.cand]
    if VARIANT == 'valithria':      # the bronze plates: broad, each lapping the next, from her skull to her tail
        plates = Part('Plates', smooth=True); path, _ = resample(list(P['neck'][::-1]) + [P['mid'], P['hips']] + P['tail'][1:], 40); names = ['neck_3', 'neck_2', 'neck_1', 'neck_0', 'chest', 'hips', 'tail_0', 'tail_1', 'tail_2', 'tail_3']
        for i in range(2, 32, 2):
            c = V(path[i]); d = (V(path[i + 1]) - V(path[i - 1])).normalized(); u = V(1, 0, 0).cross(d).normalized(); u = u if u.z > 0 else -u; f = i / 39; r = keyed(F['trunk_r'], 1 - f); w_, h_ = (r if isinstance(r, (tuple, list)) else (r, r)); wide = max(0.12, w_ * 0.62)
            top = c + u * h_ * 0.98; L = 0.21
            loft(plates, [top - d * L * 0.6 - u * 0.05, top - d * L * 0.2 + u * 0.03, top + d * L * 0.8 + u * 0.1, top + d * L * 1.5 + u * 0.12], [(wide * 0.7, 0.05), (wide, 0.08), (wide * 0.94, 0.08), (wide * 0.35, 0.03)], R_CLOTH, names, sides=8, up=tuple(u))
        out = out + [(plates, False, 0)]
    ends = [] if F['club'] else [(S.cone_club(P, F, k=1.5), False, 0)]
    if VARIANT in ('kalecgos', 'malygos', 'cyanigosa'):       # (their tails end in a burst of crystal)
        t = V(P['tail'][-1]); burst = Part('Burst', smooth=True); ends = [(burst, False, 0)]
        for k in range(9): a = k * 2.4; d_ = V(0.8 * math.cos(a), 0.5 + 0.1 * (k % 3), 0.8 * math.sin(a)).normalized(); b = t + V(0, -0.35 + 0.06 * k, 0); e = b + d_ * (0.62 - 0.02 * k); loft(burst, [b, b.lerp(e, 0.35), e], [0.06, 0.11, 0.008], R_STEEL, ['tail_5'], sides=5)
    return out + [(folds_, True, 0), (fan, False, 0), (one, False, 0)] + ends


green = dict(COATS['keristrasza'], main=rgb(38, 128, 58), light=rgb(110, 196, 84), dark=rgb(12, 56, 36), belly=rgb(236, 170, 72), belly_d=rgb(158, 92, 34), gold=rgb(240, 164, 66), gold_d=rgb(160, 92, 34), mem=rgb(216, 184, 78), mem_l=rgb(246, 220, 130), mem_d=rgb(76, 104, 34), cloth=rgb(176, 74, 32), cloth_d=rgb(84, 30, 16), horn=rgb(222, 206, 172), horn_d=rgb(120, 92, 66), spike=rgb(240, 172, 72), spike_d=rgb(130, 76, 26), paw=rgb(222, 170, 54), leather=rgb(196, 166, 120), leather_d=rgb(116, 84, 52))
ALSO = {'': {'infinite': COATS['infinite']}, 'keristrasza': {'green': green}, 'malygos': {'azuregos': dict(COATS['malygos'], main=rgb(30, 104, 186), light=rgb(84, 164, 226), cloth=rgb(168, 146, 132), belly=rgb(196, 184, 190), gold=rgb(204, 190, 194), gold_d=rgb(120, 108, 122), mem=rgb(196, 190, 206), steel=rgb(250, 226, 246), steel_d=rgb(200, 140, 210), horn=rgb(182, 164, 156))}}
name = VARIANT.title() if VARIANT else 'Dragon'
build(name, P, PAL, A, consort, OUT, opts=dict(eye_glow=0.5, plates=34, belly_from=0.42, belly_to=0.98, belly_w=(0.55, 0.66), coats=ALSO.get(VARIANT)), eye_colour=EYE_)
