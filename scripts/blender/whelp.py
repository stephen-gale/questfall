# Builds the Crimson Whelp (models/whelp source GLB) in Blender, headless, with scripts/blender/dragonkit.py: a dragon
# hatchling half a man's height, never standing: it hangs upright on its wings (dragonshape.py's whelp(), against large
# pictures of WoW's), a blunt heavy head, slit glowing eyes, two horns swept back, little arms at its breast, big clawed
# feet dangling and a thin tail hanging down. A red whelp: bright crimson, an orange-gold belly, orange membranes.
#
#   python scripts/blender/whelp.py <out dir> [variant]      (variant: black, green; the default is red)
#
# Writes <out>/whelp.glb (Idle, Run, Bite, Hit, Death), <out>/whelp.blend and <out>/Whelp_texture.png.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dragonkit import build, standard_parts, rgb
import dragonshape as S

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = args[0]; VARIANT = args[1] if len(args) > 1 else 'red'

P, F, A = S.whelp()
PALETTES = {
    'red': dict(main=rgb(200, 40, 28), light=rgb(236, 96, 50), dark=rgb(104, 16, 14), belly=rgb(255, 196, 92),
                belly_d=rgb(214, 110, 40), mem=rgb(246, 150, 52), mem_l=rgb(255, 214, 110), mem_d=rgb(150, 34, 20),
                horn=rgb(236, 220, 180), horn_d=rgb(60, 30, 22), horn_l=rgb(255, 250, 230), tooth=rgb(255, 250, 232),
                tooth_d=rgb(210, 190, 140), spike=rgb(250, 170, 80), spike_d=rgb(120, 20, 16), mouth=rgb(90, 12, 16)),
    # The black whelp (Redridge's and the Burning Steppes'): near-black brown, tan-orange belly, orange membranes.
    'black': dict(main=rgb(54, 40, 34), light=rgb(96, 72, 58), dark=rgb(22, 16, 14), belly=rgb(244, 170, 90),
                  belly_d=rgb(176, 96, 40), mem=rgb(240, 132, 44), mem_l=rgb(255, 196, 96), mem_d=rgb(110, 34, 16),
                  horn=rgb(226, 210, 170), horn_d=rgb(36, 24, 20), horn_l=rgb(255, 246, 220), tooth=rgb(250, 244, 222),
                  tooth_d=rgb(190, 170, 120), spike=rgb(220, 120, 50), spike_d=rgb(36, 20, 16), mouth=rgb(90, 16, 12)),
    # The green whelp (Feralas's and the Swamp of Sorrows'): leaf green, yellow belly, yellow-green membranes.
    'green': dict(main=rgb(54, 150, 48), light=rgb(120, 200, 70), dark=rgb(20, 70, 26), belly=rgb(246, 230, 110),
                  belly_d=rgb(170, 150, 50), mem=rgb(200, 210, 80), mem_l=rgb(246, 246, 150), mem_d=rgb(40, 100, 30),
                  horn=rgb(236, 226, 190), horn_d=rgb(40, 50, 26), horn_l=rgb(255, 255, 230), tooth=rgb(255, 252, 232),
                  tooth_d=rgb(200, 190, 140), spike=rgb(230, 220, 90), spike_d=rgb(24, 60, 22), mouth=rgb(70, 16, 20)),
    # The other flights' (companions, and the dragon halls'): the blue, the nether, the frost and the twilight whelp.
    'azure': dict(main=rgb(44, 96, 190), light=rgb(110, 170, 236), dark=rgb(18, 34, 96), belly=rgb(196, 214, 236),
                  belly_d=rgb(110, 140, 190), mem=rgb(120, 170, 226), mem_l=rgb(200, 226, 250), mem_d=rgb(30, 54, 130),
                  horn=rgb(214, 226, 240), horn_d=rgb(30, 40, 70), horn_l=rgb(250, 252, 255), tooth=rgb(250, 250, 240),
                  tooth_d=rgb(180, 190, 200), spike=rgb(170, 206, 240), spike_d=rgb(24, 40, 96), mouth=rgb(70, 20, 50)),
    'nether': dict(main=rgb(20, 122, 106), light=rgb(70, 206, 168), dark=rgb(6, 46, 44), belly=rgb(190, 255, 226),
                   belly_d=rgb(80, 180, 150), mem=rgb(60, 200, 170), mem_l=rgb(180, 255, 226), mem_d=rgb(10, 80, 74),
                   horn=rgb(190, 220, 214), horn_d=rgb(24, 50, 50), horn_l=rgb(244, 255, 250), tooth=rgb(246, 250, 244),
                   tooth_d=rgb(160, 190, 180), spike=rgb(150, 250, 214), spike_d=rgb(10, 60, 56), mouth=rgb(30, 40, 60)),
    # (Frosty, the frost whelp: slate hide, icy blue skin)
    'frosty': dict(main=rgb(92, 112, 138), light=rgb(170, 194, 214), dark=rgb(34, 44, 60), belly=rgb(216, 244, 255),
                   belly_d=rgb(110, 160, 196), mem=rgb(80, 176, 226), mem_l=rgb(200, 244, 255), mem_d=rgb(28, 80, 120),
                   horn=rgb(206, 224, 236), horn_d=rgb(40, 56, 74), horn_l=rgb(250, 254, 255), tooth=rgb(246, 250, 255),
                   tooth_d=rgb(160, 180, 196), spike=rgb(190, 236, 255), spike_d=rgb(40, 70, 100), mouth=rgb(40, 40, 70)),
    'twilight': dict(main=rgb(104, 58, 138), light=rgb(170, 116, 200), dark=rgb(42, 20, 62), belly=rgb(48, 140, 170),
                     belly_d=rgb(20, 62, 90), mem=rgb(96, 50, 124), mem_l=rgb(160, 100, 190), mem_d=rgb(40, 18, 60),
                     horn=rgb(70, 76, 84), horn_d=rgb(20, 24, 30), horn_l=rgb(200, 220, 220), tooth=rgb(236, 220, 170),
                     tooth_d=rgb(160, 140, 90), spike=rgb(60, 66, 76), spike_d=rgb(24, 20, 34), mouth=rgb(60, 16, 60)),
}
EYES = {'red': (1.0, 0.85, 0.2), 'black': (0.4, 1.0, 0.3), 'green': (1.0, 0.95, 0.3)}

name = 'Whelp' if VARIANT == 'red' else f'Whelp_{VARIANT}'
build(name, P, PALETTES[VARIANT], A, lambda P: standard_parts(P, F), OUT,
      opts=dict(eye_glow=0.5, plates=26, belly_from=0.42, belly_to=0.97, belly_w=(0.5, 0.66), coats={k: v for k, v in PALETTES.items() if k != 'red'} if VARIANT == 'red' else {}, scale_rows=40, scale_cols=12), eye_colour=EYES.get(VARIANT, (0.8, 0.95, 1.0)))
