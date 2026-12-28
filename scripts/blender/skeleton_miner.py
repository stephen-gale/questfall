# Builds the Reanimated Miner (models/reanimatedminer source GLB): the bare skeleton (skeleton.blend, from scripts/blender/skeleton.py), his
# sword and rope-hung rags set aside for WoW's own: a full torn kilt of green cloth folded over at the waist, and a great pickaxe.
#
#   python scripts/blender/skeleton_miner.py <dir with skeleton.blend> <out dir>
#
# Writes <out>/reanimatedminer.glb (every clip), .blend and _texture.png.
import bpy, math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import V, Part, rgb, ss, mix, paint, tube, ball, blade_geo
import skelkit as S

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT = args[0], args[1]
os.makedirs(OUT, exist_ok=True)
rig, mat, B = S.open_skeleton(f'{SRC}/skeleton.blend', 'reanimatedminer', hide=['Skeleton_Sword', 'Skeleton_Loincloth'])
S_CLOTH, S_IRON, S_WOOD, S_BAND = (0, 5), (1, 2), (1, 3), (1, 4)
grain = K.blotch(K.SH, K.SW, amt=0.1)
paint(S_CLOTH, lambda u, v: mix(mix(rgb(26, 34, 12), rgb(74, 86, 34), ss(0.0, 0.6, v)), rgb(128, 136, 66), ss(0.75, 1.0, v) * 0.6) * (0.8 + 0.2 * np.abs(np.sin(u * 14 + v * 2))) * grain)
paint(S_IRON, lambda u, v: mix(mix(rgb(54, 56, 60), rgb(150, 152, 150), ss(0.0, 0.7, v)), rgb(236, 236, 226), ss(0.8, 1.0, v)) * grain)
paint(S_WOOD, lambda u, v: mix(rgb(60, 36, 16), rgb(134, 92, 46), 0.5 + 0.5 * np.sin(u * 40 + v * 5)) * grain)
paint(S_BAND, lambda u, v: mix(rgb(70, 40, 16), rgb(176, 122, 58), v) * grain)

# The kilt: one piece round the hips, its hem torn into points of every length, a fold of the same cloth turned down over the waist.
kilt = Part('Skeleton_Kilt')
for k in range(15):
    a = math.tau * k / 15; c, s_ = math.cos(a), math.sin(a); L = 0.44 + 0.08 * math.sin(k * 2.7) + 0.05 * math.cos(k * 5.1); side = 'l' if s_ > 0.25 else 'r' if s_ < -0.25 else None
    blade_geo(kilt, S_CLOTH, (s_ * 0.205, 0.01 - c * 0.165, 1.14), V(s_ * 0.24, -c * 0.24, -1), V(c, s_, 0), L, 0.125, t=0.025, bones={'hips': 0.65, f'upperleg.{side}': 0.35} if side else {'hips': 1.0}, bend=V(0, 0, 0), profile=(1.0, 1.0, 1.05, 0.8, 0.0))
for k in range(12):
    a = math.tau * k / 12; c, s_ = math.cos(a), math.sin(a)
    blade_geo(kilt, S_CLOTH, (s_ * 0.225, 0.01 - c * 0.185, 1.185), V(s_ * 0.1, -c * 0.1, -1), V(c, s_, 0), 0.13 + 0.03 * math.sin(k * 3.3), 0.135, t=0.03, bones={'hips': 1.0}, bend=V(0, 0, 0), profile=(0.9, 1.0, 1.0, 0.75, 0.2))
ring = [(math.sin(a) * 0.215, 0.01 - math.cos(a) * 0.175, 1.185 - 0.02 * math.cos(a)) for a in np.linspace(0, math.tau, 17)]
tube(kilt, S_CLOTH, ring, [0.034] * len(ring), {'hips': 1.0}, sides=6, cap_end=False)

# The pick: a stout haft bound at its head, two long curved points, a square socket.
pick = Part('Skeleton_Pick'); mw = rig.matrix_world @ rig.data.bones['handslot.r'].matrix_local; WB = {'hand.r': 1.0}
hl = lambda x, y, z: tuple(mw @ V(x, y, z))
tube(pick, S_WOOD, [hl(0, y, 0) for y in (-0.34, 0.0, 0.4, 0.8)], [0.032, 0.028, 0.03, 0.036], WB, sides=7)
for y in (0.55, 0.62): tube(pick, S_BAND, [hl(0, y, 0), hl(0, y + 0.03, 0)], [0.044, 0.044], WB, sides=7)
ball(pick, S_IRON, hl(0, 0.76, 0), (0.07, 0.07, 0.075), WB, rings=4, sides=8)
for s in (1, -1): tube(pick, S_IRON, [hl(0, 0.76, 0), hl(0, 0.775, 0.16 * s), hl(0, 0.74, 0.32 * s), hl(0, 0.65, 0.47 * s), hl(0, 0.54, 0.56 * s)], [0.062, 0.058, 0.047, 0.028, 0.0], WB, sides=6)
for p in (kilt, pick): p.build()

K.finish_atlas('reanimatedminer_texture', f'{OUT}/reanimatedminer_texture.png')
K.export('Skeleton', OUT, 'reanimatedminer')
