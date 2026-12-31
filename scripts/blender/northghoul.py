# Northrend's ghoul (WoW's `northrendghoul`: En'kilah Ghoul, Ravenous Ghoul, Mindless Ghoul, Plagued Ghoul), from the old ghoul's script (ghoul.py: the
# Barbarian's rig starved thin, hunched deep, long-armed). What sets him apart: a long pale face with a drooping snout of an upper lip and a gaping mouth
# under it, fangs hanging from the top; a curtain of long hair all round the face and a tuft tied up on the crown; the backbone standing out of a torn back in
# knobs, the ribs open to raw flesh; hide bracers with bone spikes and long rags trailing from them; huge dark hands, three long claws each; thick dark
# wrappings from knee to ankle over broad clawed feet; the thigh torn open to the bone.
#
#   python scripts/blender/northghoul.py <KayKit Adventurers dir> <out dir>
import bpy, math, sys, os
import numpy as np
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import V, Part, rgb, ss, mix, paint, recolour, blade_geo, tube, ball, slab, loft
from body import slim_body, BODY

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
ADV, OUT = args[0], args[1]
os.makedirs(OUT, exist_ok=True)
SRC = f'{ADV}/addons/kaykit_character_pack_adventures/Characters/gltf/Barbarian.glb'

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)
rig = bpy.data.objects['Rig']
rig.name = 'NorthGhoul_Rig'
if rig.animation_data: rig.animation_data.action = None  # (the importer leaves a clip on the rig)
for pb in rig.pose.bones:
    pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
rig.data.pose_position = 'REST'
bpy.context.view_layer.update()

# ---- Set aside what a ghoul doesn't have (kept, hidden, in their own collection) ----
removed = bpy.data.collections.new('removed-original-parts')
bpy.context.scene.collection.children.link(removed)
for n in ['Barbarian_Head', 'Barbarian_Hat', 'Barbarian_Cape', '1H_Axe', '1H_Axe_Offhand', '2H_Axe', 'Barbarian_Round_Shield', 'Mug', 'Icosphere', 'Cube']:
    o = bpy.data.objects.get(n)
    if not o: continue
    for c in o.users_collection: c.objects.unlink(o)
    removed.objects.link(o)
    o.hide_render = o.hide_viewport = True
removed.hide_render = removed.hide_viewport = True
for n in ['Camera', 'Light']:
    if bpy.data.objects.get(n): bpy.data.objects.remove(bpy.data.objects[n])
for pb in rig.pose.bones: pb.custom_shape = None
for a, b in [('Barbarian_Body', 'NorthGhoul_Body'), ('Barbarian_ArmLeft', 'NorthGhoul_ArmLeft'), ('Barbarian_ArmRight', 'NorthGhoul_ArmRight'),
             ('Barbarian_LegLeft', 'NorthGhoul_LegLeft'), ('Barbarian_LegRight', 'NorthGhoul_LegRight')]:
    bpy.data.objects[a].name = b
BODY_OBS = [bpy.data.objects[n] for n in ['NorthGhoul_Body', 'NorthGhoul_ArmLeft', 'NorthGhoul_ArmRight', 'NorthGhoul_LegLeft', 'NorthGhoul_LegRight']]

# ---- The texture: the Barbarian's atlas (8 x 4 swatches), repainted ----
src_img = bpy.data.images['barbarian_texture']
mat = bpy.data.materials['barbarian_texture']; mat.name = 'northghoul'
px = K.setup(rig, src_img, mat)
SW, SH = K.SW, K.SH
blotch = lambda amt=0.06: K.blotch(SH, SW, amt=amt)

# ---- The shared slim body, then gaunter still: a starved torso, thin limbs, long arms, big hands ----
slim_body(rig, BODY_OBS, dict(BODY, torso=(0.58, 0.66), limbs=0.6, hands=1.0))


def apply_pose(objs):
    """Bake the rig's current pose into the meshes and make it the rest pose (clearing the pose after)."""
    bpy.context.view_layer.update()
    for ob in objs:
        with bpy.context.temp_override(object=ob, active_object=ob, selected_objects=[ob]):
            bpy.ops.object.modifier_apply(modifier='Armature')
    bpy.context.view_layer.objects.active = rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode='POSE')
    bpy.ops.pose.select_all(action='SELECT')
    bpy.ops.pose.armature_apply(selected=False)
    bpy.ops.object.mode_set(mode='OBJECT')
    for ob in objs: ob.modifiers.new('Armature', 'ARMATURE').object = rig
    for pb in rig.pose.bones:
        pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)


rig.data.pose_position = 'POSE'
# Long arms and long shanks (the hips raised by what the legs gained, so the feet stay on the ground).
STRETCH = {'upperarm': (1, 1.3, 1), 'lowerarm': (1, 1.38, 1), 'wrist': (1.0, 1.0, 1.0), 'hand': (1.0, 1.0, 1.0), 'handslot': (1, 1, 1),
           'upperleg': (1.12, 1.55, 1.12), 'lowerleg': (1, 1.55, 1), 'foot': (0.9, 0.9, 0.9), 'toes': (0.85, 0.85, 0.85)}
TOP = {'upperarm', 'upperleg'}
leg0 = {n: (rig.data.bones[n].head_local - rig.data.bones[n].tail_local).length for n in ('upperleg.l', 'lowerleg.l')}
for side in ('l', 'r'):
    for b, sc in STRETCH.items():
        n = f'{b}.{side}'
        if b not in TOP: rig.data.bones[n].inherit_scale = 'NONE'
        rig.pose.bones[n].scale = sc
LIFT = leg0['upperleg.l'] * 0.55 + leg0['lowerleg.l'] * 0.55
rig.pose.bones['hips'].location = (0, LIFT, 0)  # (the hips bone points up: its local Y is the world's Z)
apply_pose(BODY_OBS)
for side in ('l', 'r'):
    for b in STRETCH: rig.data.bones[f'{b}.{side}'].inherit_scale = 'FULL'
rig.data.pose_position = 'REST'
bpy.context.view_layer.update()
bones = {b.name: (rig.matrix_world @ b.head_local, rig.matrix_world @ b.tail_local) for b in rig.data.bones}
for o in BODY_OBS:
    for s in ('l', 'r'):
        K.grow(o, {f'hand.{s}', f'handslot.{s}'}, bones[f'hand.{s}'][0], 1.05)

# A starved waist: the belt and the belly drawn in.
_b = bpy.data.objects['NorthGhoul_Body']; _h, _c = bones['hips'][0].z, bones['chest'][0].z
for v in _b.data.vertices:
    k = 1 - 0.3 * float(ss(_h - 0.14, _h + 0.06, v.co.z) * (1 - ss(_c - 0.02, _c + 0.16, v.co.z)))
    v.co.x *= k; v.co.y *= k
_b.data.update()

# The palette: grey-green dead skin (main), crimson-black hands and claws, near-black hair (supporting), off-white
# bandages, raw red wounds and pale glowing eyes (accent).
SKIN_D, SKIN, SKIN_L = rgb(58, 82, 92), rgb(124, 158, 166), rgb(188, 212, 214)
ROT = rgb(80, 104, 110)
BLOOD_D, BLOOD, BLOOD_L = rgb(20, 18, 20), rgb(52, 44, 38), rgb(140, 40, 34)
HAIR_D, HAIR, HAIR_L = rgb(20, 30, 36), rgb(50, 70, 78), rgb(130, 156, 162)
BAND_D, BAND, BAND_L = rgb(20, 24, 28), rgb(52, 58, 62), rgb(92, 84, 70)
LEATHER_D, LEATHER = rgb(30, 38, 38), rgb(70, 82, 78)
IRON_D, IRON_L = rgb(28, 32, 30), rgb(74, 80, 74)
CLOTH_D, CLOTH = rgb(28, 24, 20), rgb(78, 68, 52)
TOOTH_D, TOOTH = rgb(150, 130, 80), rgb(246, 236, 200)
GUM_D, GUM = rgb(50, 8, 14), rgb(150, 42, 52)
BONE_D, BONE = rgb(168, 92, 62), rgb(238, 206, 178)


def skin_fn(d, m, l, rot=None, amt=0.07):
    def f(u, v):
        col = mix(d, m, ss(0.0, 0.6, v)); col = mix(col, l, ss(0.78, 1.0, v) * 0.5)
        if rot is not None: col = mix(col, rot[None, None] * np.ones_like(col), K.spots(14, (0.06, 0.12), seed=11) * 0.35)
        return col * blotch(amt)
    return f


def band_fn(u, v):
    """Bandage wraps: off-white strips wound round, each edge shaded, stained brown and blood-pink here and there."""
    t = (v * 9 + u * 0.6) % 1
    col = mix(BAND_D, BAND, ss(0.0, 0.25, t) * (1 - ss(0.8, 1.0, t)))
    col = mix(col, BAND_L, ss(0.35, 0.5, t) * (1 - ss(0.5, 0.65, t)) * 0.6)
    col = mix(col, rgb(120, 84, 50)[None, None] * np.ones_like(col), K.spots(10, (0.05, 0.1), seed=3) * 0.5)
    return col * blotch(0.04)


def hand_fn(u, v):
    """The hands: crimson-black from the fingertips, fading to dead skin at the wrist."""
    return mix(mix(BLOOD_D, BLOOD, ss(0.0, 0.7, v)), SKIN_D, 0.15) * blotch(0.06)


# The Barbarian's own swatches, kept on his body, arms and legs: recoloured.
paint((1, 0), skin_fn(SKIN_D, SKIN, SKIN_L, ROT))              # the torso: bare dead skin
paint((1, 1), skin_fn(SKIN_D, SKIN, SKIN_L, ROT))              # sleeves: bare arms
paint((0, 7), skin_fn(SKIN_D * 0.9, SKIN * 0.92, SKIN_L * 0.9, ROT))  # (the chest's sides)
paint((1, 2), band_fn)                                         # fur trims: bandage ends
paint((1, 7), skin_fn(SKIN_D * 0.8, SKIN * 0.85, SKIN_L * 0.85, ROT))                                         # trousers: bandaged thighs
recolour(0, 6, LEATHER_D, LEATHER, 0.06)                       # strap, belt and bracers: dark leather
recolour(0, 3, IRON_D, IRON_L)                                 # buckles: iron
paint((2, 7), hand_fn)                                         # hands

# New swatches for the new parts (and the shanks and feet, moved onto them).
S_HEAD, S_JAW, S_HAIR, S_EAR, S_TOOTH, S_GUM = (0, 0), (0, 1), (0, 2), (0, 4), (0, 5), (1, 3)
S_CLAW, S_FOOT, S_SHIN, S_WOUND, S_BONE, S_RAG, S_NOSE = (1, 4), (1, 5), (1, 6), (2, 0), (2, 1), (2, 2), (2, 4)


def head_fn(u, v):
    """u from the back of the skull (0) to the face (1), v from the jaw line (0) to the crown (1): dead skin, the brow
    and the cheeks hollowed dark, mottled with rot."""
    col = mix(SKIN_D, SKIN, ss(0.0, 0.7, v))
    col = mix(col, ROT[None, None] * np.ones_like(col), K.spots(12, (0.07, 0.12), seed=7) * 0.3)
    col = mix(col, SKIN_D * 0.6, ss(0.75, 0.95, u) * (1 - ss(0.3, 0.55, v)) * 0.5)  # (sunken cheeks)
    col = mix(col, SKIN_D * 0.55, ss(0.8, 0.95, u) * ss(0.45, 0.55, v) * (1 - ss(0.6, 0.7, v)) * 0.6)  # (dark round the eyes)
    return col * blotch(0.05)


paint(S_HEAD, head_fn)
paint(S_JAW, lambda u, v: mix(SKIN_D * 0.8, SKIN, ss(0.0, 0.9, v)) * blotch(0.05))
paint(S_HAIR, lambda u, v: mix(HAIR_D, HAIR, ss(0.0, 0.8, v)) * (1 - 0.3 * ss(0.5, 1, np.abs(u - 0.5) * 2))
      + (HAIR_L - HAIR)[None, None] * (np.abs(((u * 3) % 1) - 0.5) < 0.05) * ss(0.3, 0.9, v) * 0.6)
paint(S_EAR, lambda u, v: mix(SKIN_D, SKIN * 0.95, ss(0.0, 0.7, v)) * blotch(0.04))
paint(S_TOOTH, lambda u, v: mix(TOOTH_D, TOOTH, ss(0.0, 0.6, v)))
paint(S_GUM, lambda u, v: mix(GUM_D, GUM, ss(0, 0.9, v)))
paint(S_CLAW, lambda u, v: mix(rgb(20, 16, 16), rgb(104, 82, 58), ss(0.1, 0.95, v)))
paint(S_FOOT, lambda u, v: mix(BLOOD_D, BLOOD, ss(0.0, 0.9, v)) * blotch(0.05))
paint(S_SHIN, band_fn)
paint(S_WOUND, lambda u, v: mix(rgb(40, 4, 8), BLOOD_L, ss(0.0, 1.0, np.hypot(u - 0.5, v - 0.5) * 2.2)))
paint(S_BONE, lambda u, v: mix(BONE_D, BONE, ss(0.0, 0.7, v)) * blotch(0.03))
paint(S_RAG, lambda u, v: mix(CLOTH_D, CLOTH, ss(0.0, 0.8, v)) * blotch(0.08) * (1 - 0.25 * ss(0.6, 1, np.abs(u - 0.5) * 2)))
paint(S_NOSE, lambda u, v: mix(rgb(20, 14, 16), SKIN_D, ss(0.2, 1.0, v)))

img = K.save('northghoul_texture', f'{OUT}/northghoul_texture.png')
for n in mat.node_tree.nodes:
    if n.type == 'TEX_IMAGE': n.image = img
img.pack()

# ---- Shanks and feet: faces moved onto new swatches by the bone they follow ----
for side in ('Left', 'Right'):
    K.move_faces(bpy.data.objects[f'NorthGhoul_Leg{side}'], lambda b, rc: S_FOOT if b.startswith(('foot', 'toes')) else S_SHIN if b.startswith('lowerleg') else None)

# ---- New parts, in the rig's rest pose (T-pose; Blender Z up, facing -Y; +X is his left) ----
HB = {'head': 1.0}
CB = {'chest': 1.0}
neck0 = bones['head'][0]
# The head: a loft along his facing, from the back of the skull to the face; its underside is the upper lip line.
# Rings (forward f, height z, half-width, top half-height, bottom half-height), about H0.
H0 = neck0 + V(0, -0.02, 0.16)
HR = [(-0.2, 0.12, 0.08, 0.09, 0.07), (-0.15, 0.12, 0.16, 0.19, 0.14), (-0.06, 0.11, 0.2, 0.25, 0.18), (0.04, 0.09, 0.2, 0.25, 0.2),
      (0.12, 0.05, 0.18, 0.22, 0.18), (0.19, 0.0, 0.145, 0.2, 0.15), (0.24, -0.05, 0.12, 0.17, 0.12), (0.27, -0.09, 0.09, 0.11, 0.08)]
TIP = 0.29


def rx_at(f):
    for a, b in zip(HR, HR[1:]):
        if a[0] <= f <= b[0]:
            t = (f - a[0]) / (b[0] - a[0]); return [x + (y - x) * t for x, y in zip(a, b)]
    return list(HR[-1]) if f > HR[-1][0] else list(HR[0])


head = Part('NorthGhoul_Head')
loft(head, S_HEAD, HR, H0, HB, ns=14, back=(0, 0.22, 0.08), tip=(0, -TIP, -0.1),
     uv_fn=lambda p: (min(1, max(0, (-(p.y - H0.y) + 0.22) / (TIP + 0.22))), min(1, max(0, (p.z - (H0.z - 0.12)) / 0.46))))
head.build(smooth=True)

face = Part('NorthGhoul_Face')
# The mouth: gaping, the jaw dropped long and narrow, fangs hanging from the snout's lip and shorter ones standing up from the jaw.
JR = [(-0.02, -0.18, 0.12, 0.05, 0.07), (0.05, -0.28, 0.125, 0.05, 0.075), (0.12, -0.36, 0.115, 0.05, 0.07), (0.18, -0.41, 0.095, 0.05, 0.06), (0.22, -0.42, 0.07, 0.05, 0.05)]
loft(face, S_JAW, JR, H0, HB, ns=10, back=(0, 0.06, -0.16), tip=(0, -0.24, -0.41), uv_fn=lambda p: (0.5, min(1, max(0, (p.z - (H0.z - 0.5)) / 0.3))))
for f, z, rr in ((0.04, -0.17, 0.12), (0.1, -0.24, 0.1), (0.15, -0.3, 0.08)): ball(face, S_GUM, tuple(H0 + V(0, -f, z)), (rr, 0.08, 0.1), HB, rings=4, sides=8)
for s in (1, -1):
    for f, L in ((0.245, 0.09), (0.205, 0.15), (0.15, 0.08), (0.1, 0.08)):
        _, z, rx, rt, rb = rx_at(f); p = H0 + V(s * rx * (0.45 if f > 0.24 else 0.78), -f - 0.01, z - rb * 0.8)
        tube(face, S_TOOTH, [tuple(p), tuple(p + V(0, -0.012, -L * 0.6)), tuple(p + V(0, 0.0, -L))], [0.026, 0.019, 0.0], HB, sides=5)
    for f, z, w, L in ((0.215, -0.38, 0.05, 0.1), (0.17, -0.37, 0.08, 0.07), (0.11, -0.31, 0.1, 0.06)):
        p = H0 + V(s * w, -f, z); tube(face, S_TOOTH, [tuple(p), tuple(p + V(0, 0, L * 0.6)), tuple(p + V(0, 0.01, L))], [0.022, 0.015, 0.0], HB, sides=5)
# A flat nose: a low bridge with two dark slits.
ball(face, S_HEAD, tuple(H0 + V(0, -0.24, 0.03)), (0.05, 0.05, 0.1), HB, rings=4, sides=8)
for s in (1, -1):
    ball(face, S_NOSE, tuple(H0 + V(s * 0.03, -TIP + 0.01, -0.03)), (0.014, 0.014, 0.03), HB, rings=3, sides=6)
# The brow: a heavy ridge over the eyes.
for s in (1, -1):
    tube(face, S_HEAD, [tuple(H0 + V(s * 0.015, -0.25, 0.1)), tuple(H0 + V(s * 0.08, -0.225, 0.155)), tuple(H0 + V(s * 0.15, -0.15, 0.16))],
         [0.035, 0.04, 0.025], HB, sides=6)
# Ears: small, pointed, swept back.
blade_geo(face, S_EAR, tuple(H0 + V(0.2, 0.02, 0.06)), V(0.6, 0.8, 0.25), V(0, 0, 1), 0.16, 0.1, t=0.04, bones=HB, bend=V(0, 0.02, 0.02))
blade_geo(face, S_EAR, tuple(H0 + V(-0.2, 0.02, 0.06)), V(-0.6, 0.8, 0.25), V(0, 0, 1), 0.16, 0.1, t=0.04, bones=HB, bend=V(0, 0.02, 0.02))
face.build()

# Eyes: small, sunk under the brow, glowing pale (a second material, `northghoul_glow`, kept lit by the game's hit flash).
eyes = Part('NorthGhoul_Eyes', material=K.glow('northghoul_glow', (0.2, 0.65, 1.0), 1.1))
for s in (1, -1):
    ball(eyes, S_HEAD, tuple(H0 + V(s * 0.09, -0.2, 0.085)), (0.036, 0.024, 0.03), HB, rings=4, sides=8)
eyes.build()

# Hair: lank, stringy black locks from the crown and the back of the skull, hanging down to the shoulders.
hair = Part('NorthGhoul_Hair')
for ring, (n, r0, zz, L0) in enumerate(((17, 1.0, 0.27, 0.66), (13, 0.72, 0.33, 0.6))):  # two layers, parted over the face and hanging past the chin all round
    for k in range(n):
        a = math.radians(-142 + 284 * k / (n - 1)); sa, ca = math.sin(a), math.cos(a)
        root = H0 + V(sa * 0.19 * r0, ca * 0.16 * r0 + 0.02, zz - 0.06 * abs(sa) - (0.04 if ca < -0.3 else 0))
        out = V(sa * 0.3, ca * 0.3 + 0.03, 0)
        blade_geo(hair, S_HAIR, tuple(root), out + V(0, 0, -1), V(ca, -sa, 0), L0 + 0.12 * ((k * 5) % 3) - (0.16 if ca > 0.55 else 0), 0.13, t=0.04, bones=HB, bend=V(sa * 0.05, 0.03 * ((k * 7) % 3 - 1), 0), profile=(0.75, 1.0, 0.95, 0.6, 0.0))
CAP = [(-0.235, 0.12, 0.1, 0.12, 0.1), (-0.17, 0.13, 0.19, 0.21, 0.14), (-0.06, 0.13, 0.222, 0.255, 0.1), (0.05, 0.13, 0.215, 0.235, 0.06), (0.11, 0.17, 0.17, 0.13, 0.02)]
loft(hair, S_HAIR, CAP, H0, HB, ns=12, back=(0, 0.25, 0.1), tip=(0, -0.14, 0.24), uv_fn=lambda p: ((math.atan2(p.x, p.y) * 3) % 1, min(1, max(0, (p.z - H0.z + 0.05) / 0.4))))  # the scalp, so no crown shows bald
top = H0 + V(0, 0.08, 0.33)  # the tuft tied up on the crown: a thin stalk, then it bursts and falls back
tube(hair, S_RAG, [tuple(top), tuple(top + V(0, 0.05, 0.09)), tuple(top + V(0, 0.09, 0.15))], [0.06, 0.04, 0.055], HB, sides=6)
for k in range(15):
    a = 2 * math.pi * k / 15 + (0.3 if k % 2 else 0); d = V(math.sin(a) * 0.7, 0.75 + math.cos(a) * 0.45, 0.5 + 0.3 * math.cos(a * 2) - (0.45 if k % 2 else 0))
    blade_geo(hair, S_HAIR, tuple(top + V(0, 0.08, 0.12)), d, d.cross(V(0, 0, 1)), 0.34 + 0.06 * (k % 3), 0.13, t=0.035, bones=HB, bend=V(0, 0.02, -0.12), profile=(0.7, 1.0, 0.9, 0.6, 0.0))
hair.build()

# The head as a whole, a little smaller about the neck, so his chest shows under the jaw.
for n in ('NorthGhoul_Head', 'NorthGhoul_Face', 'NorthGhoul_Eyes', 'NorthGhoul_Hair'):
    me = bpy.data.objects[n].data
    for v in me.vertices: v.co = neck0 + (v.co - neck0) * 0.72 + V(0, -0.05, -0.02)
    me.update()

# The neck: thin and sinewy, from the top of the chest up into the back of the skull.
neck = Part('NorthGhoul_Neck')
tube(neck, S_HEAD, [tuple(neck0 + V(0, 0.03, -0.12)), tuple(neck0 + V(0, 0.02, -0.02)), tuple(neck0 + V(0, -0.0, 0.08))],
     [0.11, 0.1, 0.1], [CB, {'chest': 0.5, 'head': 0.5}, HB], sides=8)
neck.build(smooth=True)

# The chest: ribs standing out over a hollow belly, and a raw red wound below them.
ribs = Part('NorthGhoul_Ribs')
spine0, chest0 = bones['spine'][0], bones['chest'][0]
for k, z in enumerate((0.04, -0.04, -0.12)):
    for s in (1, -1):
        c = chest0 + V(0, 0, z)
        pts = [c + V(s * 0.03, -0.17, 0.02), c + V(s * 0.1, -0.155, 0.0), c + V(s * 0.16, -0.1, -0.03), c + V(s * 0.19, -0.03, -0.05)]
        tube(ribs, S_BONE, [tuple(p) for p in pts], [0.026, 0.028, 0.024, 0.016], {'chest': 1.0} if k < 2 else {'chest': 0.5, 'spine': 0.5}, sides=5)
tube(ribs, S_BONE, [tuple(chest0 + V(0, -0.17, 0.08)), tuple(chest0 + V(0, -0.175, -0.04)), tuple(chest0 + V(0, -0.165, -0.14))], [0.024, 0.024, 0.018], CB, sides=5)
for k in range(8):  # the backbone, in knobs standing out of the torn back
    z = chest0.z + 0.2 - 0.075 * k; w = {'chest': 1.0} if z > chest0.z - 0.02 else {'spine': 1.0}
    ball(ribs, S_BONE, (0, 0.155 - 0.012 * abs(k - 2), z), (0.042, 0.04, 0.034), w, rings=4, sides=7)
    tube(ribs, S_BONE, [(0, 0.17 - 0.012 * abs(k - 2), z), (0, 0.225 - 0.012 * abs(k - 2), z - 0.015), (0, 0.25 - 0.012 * abs(k - 2), z - 0.05)], [0.026, 0.018, 0.0], w, sides=5)
for s in (1, -1):  # the back torn open either side of it, ribs across the gap
    ball(ribs, S_WOUND, tuple(chest0 + V(s * 0.1, 0.105, -0.08)), (0.09, 0.05, 0.13), {'chest': 0.7, 'spine': 0.3}, rings=5, sides=9, front=(0, 1, 0))
    for k in range(3):
        c = chest0 + V(0, 0, 0.0 - 0.075 * k)
        tube(ribs, S_BONE, [tuple(c + V(s * 0.02, 0.16, 0)), tuple(c + V(s * 0.1, 0.165, -0.012)), tuple(c + V(s * 0.185, 0.09, -0.04))], [0.024, 0.022, 0.012], {'chest': 0.7, 'spine': 0.3}, sides=5)
ball(ribs, S_WOUND, tuple(spine0 + V(0.03, -0.12, 0.2)), (0.085, 0.04, 0.1), {'spine': 1.0}, rings=5, sides=10, front=(0, -1, 0))
ribs.build()

# Claws: three long hooked claws from each hand, a short one from the thumb, and three from each foot.
claws = Part('NorthGhoul_Claws_L')
h0, h1 = bones['hand.l']
span = (h1 - h0).length
for k, dz in enumerate((-0.05, 0.0, 0.05)):
    # A long bony finger, blood-dark, then a long hooked claw curling down and in.
    p0 = h1 + V(-span * 0.3, -0.01, dz)
    f1 = p0 + V(0.12, -0.02, dz * 0.4)
    tube(claws, (2, 7), [tuple(p0), tuple(p0.lerp(f1, 0.5)), tuple(f1)], [0.052, 0.048, 0.04], {'hand.l': 1.0}, sides=6)
    L = 0.3 + (0.07 if k == 1 else 0)
    tube(claws, S_CLAW, [tuple(f1), tuple(f1 + V(L * 0.45, -0.04, -0.02)), tuple(f1 + V(L * 0.8, -0.1, -0.07)), tuple(f1 + V(L * 0.9, -0.15, -0.14))],
         [0.04, 0.034, 0.022, 0.0], {'hand.l': 1.0}, sides=6)
p0 = h0 + V(span * 0.4, -0.07, 0)
tube(claws, S_CLAW, [tuple(p0), tuple(p0 + V(0.04, -0.09, -0.01)), tuple(p0 + V(0.06, -0.17, -0.06))], [0.03, 0.02, 0.0], {'hand.l': 1.0}, sides=5)
t0 = bones['toes.l'][1]
for dx in (-0.055, 0.0, 0.055):
    p0 = V(t0.x + dx, t0.y + 0.03, 0.04)
    tube(claws, S_CLAW, [tuple(p0), tuple(p0 + V(dx * 0.3, -0.06, -0.005)), tuple(p0 + V(dx * 0.5, -0.1, -0.035))], [0.024, 0.017, 0.0], {'toes.l': 1.0}, sides=5)
claws.build(); claws.build(mirror=True)

# Bracers of hide with bone spikes and rags trailing from them; wrappings heaped from knee to ankle; the torn thigh.
ends = Part('NorthGhoul_Wraps_L')
def ring(p, q, a, d, r, w, sw, bn, sides=8):
    tube(ends, sw, [tuple(p.lerp(q, a)), tuple(p.lerp(q, (a + d) / 2)), tuple(p.lerp(q, d))], [r * 0.9, r, r * 0.88], bn, sides=sides)
a0, a1 = bones['lowerarm.l']; AB = {'lowerarm.l': 1.0}
for i in range(3): ring(a0, a1, 0.3 + 0.2 * i, 0.54 + 0.2 * i, 0.088 - 0.006 * i, 0, S_RAG if i != 1 else S_SHIN, AB)
for t, yy, zz in ((0.42, 0.05, 0.08), (0.62, 0.07, 0.05), (0.52, 0.08, -0.03)):
    p = a0.lerp(a1, t) + V(0, yy * 0.8, zz * 0.8); tube(ends, S_BONE, [tuple(p), tuple(p + V(-0.02, yy, zz)), tuple(p + V(-0.05, yy * 2.1, zz * 2.1))], [0.03, 0.02, 0.0], AB, sides=5)
for t, L, dx in ((0.4, 0.8, 0.05), (0.62, 0.95, -0.08), (0.8, 0.6, 0.02)):
    blade_geo(ends, S_SHIN, tuple(a0.lerp(a1, t) + V(0, 0.02, -0.06)), V(1, 0.22, -0.3 + dx), V(0, 1, 0), L, 0.055, t=0.018, bones=AB, bend=V(0, 0.05, -0.06), profile=(0.8, 1.0, 0.75, 0.9, 0.35))
l0, l1 = bones['lowerleg.l']; LB = {'lowerleg.l': 1.0}
for i in range(5): ring(l0, l1, 0.02 + 0.19 * i, 0.25 + 0.19 * i, 0.105 + 0.013 * i + (0.012 if i % 2 else 0), 0, S_SHIN if i % 2 else S_RAG, LB, 9)
u0, u1 = bones['upperleg.l']; UB = {'upperleg.l': 1.0}
ball(ends, S_WOUND, tuple(u0.lerp(u1, 0.45) + V(0.05, -0.055, 0)), (0.045, 0.03, 0.12), UB, rings=5, sides=8, front=(0.4, -1, 0))
tube(ends, S_BONE, [tuple(u0.lerp(u1, t) + V(0.068, -0.082, 0)) for t in (0.24, 0.45, 0.66)], [0.012, 0.026, 0.012], UB, sides=5)
t0a, t1a = bones['foot.l']
ball(ends, S_SHIN, tuple(V(l1.x, (t1a.y + t0a.y) / 2 - 0.03, 0.075)), (0.115, 0.19, 0.075), {'foot.l': 1.0}, rings=5, sides=9)
ends.build(); ends.build(mirror=True)

# ---- Hunched deep: spine and chest bent well forward, the head tipped back up to look ahead; made the rest pose ----
K.keep_rest(['hips', 'spine', 'chest', 'head', 'upperarm.l', 'upperarm.r', 'hand.l', 'hand.r', 'handslot.l', 'handslot.r'])
K.rest_pose_apply('NorthGhoul', {'spine': 34, 'chest': 44, 'head': -66})

K.export('NorthGhoul', OUT, 'northghoul')
