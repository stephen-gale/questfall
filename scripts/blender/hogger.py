# Builds Hogger (mobs/hogger source GLB), Elwynn Forest's elite gnoll and its rift guardian, on top of the Gnoll: it opens
# the gnoll.blend that scripts/blender/gnoll.py writes (so any change to the gnoll carries over) and dresses him as
# Classic's Hogger is (reference brief: mobs/hogger/reference-brief.md on the models branch): paler, heavily spotted
# fur under a tall navy mohawk, a spiked brow band, a black hide vest slung over his left shoulder with an orange lining,
# one great black-and-bone pauldron on that side only, flared bracers and thigh guards set with iron rings, and a long
# steel cleaver. The game draws him bigger.
#
#   python scripts/blender/hogger.py <dir holding gnoll.blend> <out dir>
#
# Writes <out>/hogger.glb (every clip), .blend and _texture.png.
import bpy, math, sys, os
import numpy as np
from mathutils import Matrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import V, Part, rgb, ss, mix, paint, recolour, blade_geo, tube, ball, slab

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT = args[0], args[1]
os.makedirs(OUT, exist_ok=True)
mat = K.open_parent(f'{SRC}/gnoll.blend', 'hogger', hide=['Gnoll_Cleaver', 'Gnoll_Mane'])
rig = K.rig
handslot_mw = rig.matrix_world @ rig.data.bones['handslot.r'].matrix_local
# Where the forearms and legs stood before the hunch (K.up), which the gnoll's script didn't keep: the forearms went
# with the hands, the legs never moved.
for s in 'lr':
    f = list(rig[f'rest0_hand.{s}']); H0 = Matrix([f[0:4], f[4:8], f[8:12], f[12:16]])
    carry = rig.data.bones[f'hand.{s}'].matrix_local @ H0.inverted()
    rig[f'rest0_lowerarm.{s}'] = [x for row in carry.inverted() @ rig.data.bones[f'lowerarm.{s}'].matrix_local for x in row]
    for b in ('upperleg', 'lowerleg'): rig[f'rest0_{b}.{s}'] = [x for row in rig.data.bones[f'{b}.{s}'].matrix_local for x in row]

# ---- His atlas: pale tawny fur thick with near-black spots, a navy mane, rust-red rags, and new swatches for his gear ----
blot = lambda a=0.07: K.blotch(K.SH, K.SW, amt=a)
SPOT = rgb(34, 24, 22)
def fur(d, m, l, sp):
    return lambda u, v: mix(mix(mix(d, m, ss(0.0, 0.55, v)), l, ss(0.75, 1.0, v) * 0.6), SPOT[None, None] * np.ones((K.SH, K.SW, 3)), sp * 0.92) * blot(0.06)
D, M, L = rgb(104, 72, 46), rgb(196, 152, 104), rgb(232, 200, 154)
dense, fine = K.spots(34, (0.06, 0.1), seed=5), K.spots(44, (0.045, 0.075), seed=9)
paint((0, 1), fur(D, M, L, dense)); paint((1, 1), fur(D, M, L, fine)); paint((0, 7), fur(D * 0.8, M * 0.9, L * 0.9, dense))
NAVY_D, NAVY, NAVY_L = rgb(14, 18, 34), rgb(38, 50, 84), rgb(126, 146, 190)
paint((0, 2), lambda u, v: mix(NAVY_D, NAVY, ss(0.1, 0.9, v)) * (1 - 0.35 * ss(0.5, 1, np.abs(u - 0.5) * 2)) + (NAVY_L - NAVY)[None, None] * (np.abs(u - 0.5) < 0.09) * ss(0.2, 0.7, v))
RUSTD, RUST = rgb(64, 22, 14), rgb(156, 62, 34)
recolour(1, 7, RUSTD, RUST, 0.08); recolour(1, 2, RUSTD * 1.2, RUST * 1.2, 0.08)
paint((2, 6), lambda u, v: mix(RUSTD, RUST, ss(0.0, 0.8, v)) * blot(0.08) * (1 - 0.25 * ss(0.6, 1, np.abs(u - 0.5) * 2)))
S_HIDE, S_BONE, S_RING, S_LINING, S_STEEL, S_GRIP, S_PLATE, S_MANE = (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (0, 6), (3, 6), (0, 2)
HIDE_D, HIDE, HIDE_L = rgb(20, 18, 24), rgb(56, 52, 62), rgb(132, 126, 138)
BONE_D, BONE, BONE_L = rgb(120, 92, 56), rgb(214, 194, 150), rgb(250, 240, 212)
STEEL_D, STEEL, STEEL_L = rgb(70, 78, 94), rgb(150, 164, 184), rgb(240, 246, 252)
paint(S_HIDE, lambda u, v: mix(HIDE_D, HIDE, ss(0.0, 0.75, v)) * blot(0.1) + (HIDE_L - HIDE)[None, None] * ss(0.88, 0.96, v) * 0.7)
paint(S_BONE, lambda u, v: mix(mix(BONE_D, BONE, ss(0.0, 0.5, v)), BONE_L, ss(0.7, 1.0, v)) * blot(0.05))
paint(S_RING, lambda u, v: mix(STEEL_D, STEEL_L, ss(0.0, 0.9, v)))
paint(S_LINING, lambda u, v: mix(rgb(120, 44, 16), rgb(220, 104, 44), ss(0.0, 0.8, v)) * blot(0.06))
# Steel: a bright honed edge along the bottom of the blade (v = 0), a darker flat, a few nicks.
paint(S_STEEL, lambda u, v: mix(mix(STEEL_L, STEEL, ss(0.1, 0.3, v)), STEEL_D, ss(0.6, 1.0, v) * 0.7) * blot(0.05))
paint(S_PLATE, lambda u, v: mix(STEEL_D * 0.8, STEEL, ss(0.0, 0.8, v)) * blot(0.08) + (STEEL_L - STEEL)[None, None] * ss(0.86, 0.95, v) * 0.8)
K.finish_atlas('hogger_texture', f'{OUT}/hogger_texture.png')

HB, CB = {'head': 1.0}, {'chest': 1.0}
def ring(part, c, n, r, w, bones, sw=S_RING, sides=12):
    """An iron ring lying flat on a face whose outward direction is n."""
    n = n.normalized(); a = n.cross(V(0, 0, 1)); a = a.normalized() if a.length > 0.1 else V(1, 0, 0); b = n.cross(a)
    tube(part, sw, [tuple(c + a * math.cos(t) * r + b * math.sin(t) * r) for t in np.linspace(0, 2 * math.pi, sides + 1)], [w] * (sides + 1), bones, sides=5, cap_end=False)

# The mohawk: taller, navy, a stiff comb from the brow to the hump.
H0 = V(0, -0.05, 1.33)
mane = Part('Gnoll_Mohawk')
for k in range(5):
    t = k / 4
    blade_geo(mane, S_MANE, tuple(H0 + V(0, -0.09 + 0.26 * t, 0.2 - 0.05 * t * t)), V(0, 0.35 + 0.35 * t, 1), V(0, 1, 0), 0.34 + 0.06 * math.sin(t * math.pi), 0.2, t=0.09, bones=HB, bend=V(0, 0.12, -0.04))
for k in range(6):
    t = k / 5
    blade_geo(mane, S_MANE, (0, 0.12 + 0.24 * t, 1.5 - 0.42 * t * t), V(0, 0.5 + 0.8 * t, 1.0 - 0.7 * t), V(0, 1, 0), 0.32 - 0.1 * t, 0.22, t=0.09, bones=CB, bend=V(0, 0.08, -0.05))
mane.build(carry=True)

# The brow band: black hide round his skull, bone spikes out to the sides and over the brow.
band = Part('Gnoll_Browband')
pts = [tuple(H0 + V(math.sin(a) * 0.235, -0.03 - math.cos(a) * 0.17, 0.135 + 0.045 * math.cos(a))) for a in np.linspace(-math.pi, math.pi, 17)]
tube(band, S_HIDE, pts, [0.034] * 17, HB, sides=6, cap_end=False)
for a, l in ((-1.55, 0.2), (-0.75, 0.15), (0.0, 0.17), (0.75, 0.15), (1.55, 0.2)):
    p = H0 + V(math.sin(a) * 0.245, -0.03 - math.cos(a) * 0.18, 0.14 + 0.045 * math.cos(a)); d = V(math.sin(a), -math.cos(a) * 0.7, 0.55).normalized()
    ball(band, S_RING, tuple(p), 0.04, HB, rings=4, sides=7)
    tube(band, S_BONE, [tuple(p), tuple(p + d * l * 0.55), tuple(p + d * l + V(0, 0, l * 0.25))], [0.038, 0.026, 0.0], HB, sides=6)
band.build(carry=True)

# The vest: black hide over his left side and shoulder, its edge turned back to the orange lining, iron-ringed.
vest = Part('Gnoll_Vest')
def rib(a, z, r=1.0): return V(math.sin(a) * 0.315 * r, 0.0 - math.cos(a) * 0.29 * r, z)
A = np.linspace(-0.55, 2.7, 9)
Z = [0.7, 0.86, 1.02, 1.16]
verts, faces, uvs = [], [], []
for j, z in enumerate(Z):
    for i, a in enumerate(A):
        a2 = a if i else a + (z - 0.7) * 1.3  # (the open edge runs slantwise up to the shoulder)
        verts.append(tuple(rib(a2, z, 1.0 if j < 3 else 0.86)))
n = len(A)
for j in range(len(Z) - 1):
    for i in range(n - 1):
        faces.append((j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i))
        uvs.append([K.swatch_uv(S_HIDE, i / (n - 1), j / 3 * 0.8), K.swatch_uv(S_HIDE, (i + 1) / (n - 1), j / 3 * 0.8), K.swatch_uv(S_HIDE, (i + 1) / (n - 1), (j + 1) / 3 * 0.8), K.swatch_uv(S_HIDE, i / (n - 1), (j + 1) / 3 * 0.8)])
vest.add(verts, faces, uvs, [{'spine': 1.0} if j == 0 else {'spine': 0.4, 'chest': 0.6} if j == 1 else CB for j in range(4) for _ in A])
edge = [rib(A[0] + (z - 0.7) * 1.3, z, 1.03 if z < 1.1 else 0.9) for z in Z] + [V(0.2, 0.0, 1.27)]
tube(vest, S_LINING, [tuple(p) for p in edge], [0.035, 0.04, 0.045, 0.045, 0.04], [{'spine': 1.0}, {'spine': 0.4, 'chest': 0.6}, CB, CB, CB], sides=6)
for a, z in ((0.45, 0.9), (1.0, 0.98)):
    ring(vest, rib(a, z, 1.04), rib(a, 0), 0.055, 0.016, CB)
vo = vest.build(carry=True)
vo.modifiers.new('Thick', 'SOLIDIFY').thickness = 0.03
with bpy.context.temp_override(object=vo, active_object=vo, selected_objects=[vo]):
    bpy.ops.object.modifier_move_to_index(modifier='Thick', index=0); bpy.ops.object.modifier_apply(modifier='Thick')

# The belt: wide hide, a round iron buckle, studs.
belt = Part('Gnoll_Belt')
for z, r, sw in ((0.6, 0.055, S_HIDE),):
    tube(belt, sw, [(math.sin(a) * 0.29, -math.cos(a) * 0.27, z) for a in np.linspace(0, 2 * math.pi, 17)], [r] * 17, {'hips': 1.0}, sides=6, cap_end=False)
ball(belt, S_RING, (0, -0.325, 0.6), (0.075, 0.03, 0.075), {'hips': 1.0}, rings=5, sides=10)
for a in (-1.2, -0.65, 0.65, 1.2): ball(belt, S_RING, (math.sin(a) * 0.345, -math.cos(a) * 0.325, 0.6), 0.024, {'hips': 1.0}, rings=4, sides=6)
belt.build(carry=True)

# The pauldron, on his left shoulder only: three overlapping plates, black hide, bone, black, ridged and huge.
pa = Part('Gnoll_Pauldron')
PB = {'upperarm.l': 1.0}
c = V(0.3, 0.02, 1.2)
ball(pa, S_HIDE, tuple(c + V(0.07, 0, -0.07)), (0.215, 0.235, 0.15), PB, rings=5, sides=12, v0=0.1)
ball(pa, S_BONE, tuple(c + V(0.03, 0, 0.02)), (0.21, 0.225, 0.165), PB, rings=5, sides=12, v0=0.1)
ball(pa, S_HIDE, tuple(c + V(-0.035, 0, 0.105)), (0.165, 0.185, 0.135), PB, rings=5, sides=12, v0=0.1)
tube(pa, S_RING, [tuple(c + V(0.03 + math.cos(t) * 0.215, math.sin(t) * 0.23, 0.02)) for t in np.linspace(0, 2 * math.pi, 15)], [0.016] * 15, PB, sides=5, cap_end=False)
for dy in (-0.13, 0.0, 0.13):
    p = c + V(0.02, dy, 0.2 - abs(dy) * 0.3)
    tube(pa, S_BONE, [tuple(p), tuple(p + V(0.05, dy * 0.2, 0.09)), tuple(p + V(0.1, dy * 0.3, 0.2))], [0.045, 0.03, 0.0], PB, sides=6)
pa.build(carry=True)

# Bracers: black hide cuffs flaring to the elbow, iron-rimmed, a ring set on the back of each; and thigh guards to match.
br = Part('Gnoll_Bracer_L'); FB = {'lowerarm.l': 1.0}
tube(br, S_HIDE, [(0.7, 0, 1.11), (0.6, 0, 1.11), (0.5, 0, 1.11), (0.42, 0, 1.11)], [0.125, 0.15, 0.175, 0.2], FB, sides=10, cap_end=True)
for x, r in ((0.7, 0.13), (0.42, 0.205)): tube(br, S_RING, [(x, math.cos(t) * r, 1.11 + math.sin(t) * r) for t in np.linspace(0, 2 * math.pi, 13)], [0.018] * 13, FB, sides=5, cap_end=False)
for d in (V(0, 0, 1), V(0, -1, 0)): ring(br, V(0.55, 0, 1.11) + d * 0.172, d + V(-0.22, 0, 0), 0.058, 0.018, FB, sw=S_BONE)
br.build(carry=True); br.build(mirror=True, carry=True)
th = Part('Gnoll_Thighguard_L'); LB = {'upperleg.l': 1.0}
slab(th, S_HIDE, [V(0.07, -0.2, 0.27), V(0.31, -0.13, 0.27), V(0.29, -0.09, 0.27), V(0.07, -0.16, 0.27),
                  V(0.05, -0.235, 0.56), V(0.33, -0.15, 0.56), V(0.31, -0.11, 0.56), V(0.05, -0.195, 0.56)], LB)
nn = V(0.28, -1, 0.1)
ring(th, V(0.19, -0.185, 0.42), nn, 0.07, 0.02, LB, sw=S_BONE)
tube(th, S_RING, [(0.05, -0.235, 0.56), (0.33, -0.15, 0.56)], [0.02, 0.02], LB, sides=5)
th.build(carry=True); th.build(mirror=True, carry=True)

# The cleaver, in his right hand's weapon slot (+Y along it): a leather-bound grip, a long broad blade with a clipped tip.
we = Part('Gnoll_BigCleaver'); WB = {'hand.r': 1.0}
def hl(x, y, z): return handslot_mw @ V(x, y, z)
tube(we, S_GRIP, [tuple(hl(0, y, 0)) for y in (-0.2, 0.05, 0.24)], [0.042, 0.042, 0.04], WB, sides=7)
ball(we, S_BONE, tuple(hl(0, -0.22, 0)), 0.06, WB, rings=4, sides=7)
T = 0.028
prof = [(0.22, 0.05, -0.1), (0.36, 0.075, -0.2), (0.75, 0.085, -0.27), (1.0, 0.09, -0.29), (1.16, 0.1, -0.12)]  # (y along, back z, edge z)
vs, fs, fu = [], [], []
for y, b, e in prof: vs += [hl(-T, y, b), hl(T, y, b), hl(T * 0.8, y, e + 0.07), hl(0, y, e), hl(-T * 0.8, y, e + 0.07)]
vv = [1.0, 1.0, 0.3, 0.0, 0.3]
for i in range(len(prof) - 1):
    for k in range(5):
        k2 = (k + 1) % 5
        fs.append((i * 5 + k, i * 5 + k2, (i + 1) * 5 + k2, (i + 1) * 5 + k))
        fu.append([K.swatch_uv(S_STEEL, i / 4, vv[k]), K.swatch_uv(S_STEEL, i / 4, vv[k2]), K.swatch_uv(S_STEEL, (i + 1) / 4, vv[k2]), K.swatch_uv(S_STEEL, (i + 1) / 4, vv[k])])
fs += [(4, 3, 2, 1, 0), (20, 21, 22, 23, 24)]; fu += [[K.swatch_uv(S_STEEL, 0.5, 0.8)] * 5, [K.swatch_uv(S_STEEL, 0.5, 0.2)] * 5]
we.add([tuple(v) for v in vs], fs, fu, WB)
tube(we, S_PLATE, [tuple(hl(0, 0.2, 0.09)), tuple(hl(0, 0.2, -0.13))], [0.035, 0.035], WB, sides=6)
we.build()

K.export('Gnoll', OUT, 'hogger')
