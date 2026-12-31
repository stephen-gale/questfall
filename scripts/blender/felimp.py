# Outland's imp (WoW's `imp` of the fel kinds: Flamewaker Imp, Scorch Imp, Deathforge Imp, Hellfire Imp, Cabal Familiar), from the classic imp's script (imp.py):
# starved and bare, ember-orange with dark red limbs; a pair of broad notched horns like blades sweeping up and back; long pointed ears held out with a ragged
# bat's wing behind each, rings hung from them; bristling brows, a hooked nose, a full grin and a goat's beard; great shaggy forearms spiked along the top, big
# clawed hands; shaggy thighs, shins flaring to clawed hooves; a long plain tail ending in a barb; green fire licking round his legs.
#
#   python scripts/blender/felimp.py <KayKit Adventurers dir> <out dir>
import bpy, bmesh, math, sys, os
import numpy as np
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import V, Part, rgb, ss, mix, paint, recolour, blade_geo, tube, ball
from body import slim_body, BODY as SLIM

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
ADV, OUT = args[0], args[1]
os.makedirs(OUT, exist_ok=True)
SRC = f'{ADV}/addons/kaykit_character_pack_adventures/Characters/gltf/Barbarian.glb'

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)
rig = bpy.data.objects['Rig']
rig.name = 'FelImp_Rig'
if rig.animation_data: rig.animation_data.action = None  # (the importer leaves a clip on the rig)
for pb in rig.pose.bones:
    pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
rig.data.pose_position = 'REST'
bpy.context.view_layer.update()
HEAD0 = (rig.matrix_world @ rig.data.bones['head'].head_local).z

# ---- Set aside what an imp doesn't have (kept, hidden, in their own collection) ----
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
for a, b in [('Barbarian_Body', 'FelImp_Body'), ('Barbarian_ArmLeft', 'FelImp_ArmLeft'), ('Barbarian_ArmRight', 'FelImp_ArmRight'),
             ('Barbarian_LegLeft', 'FelImp_LegLeft'), ('Barbarian_LegRight', 'FelImp_LegRight')]:
    bpy.data.objects[a].name = b
BODY = [bpy.data.objects[n] for n in ['FelImp_Body', 'FelImp_ArmLeft', 'FelImp_ArmRight', 'FelImp_LegLeft', 'FelImp_LegRight']]

# ---- An imp's frame: thinner than the goblin's (a narrow chest, stick limbs), long arms, big hands ----
slim_body(rig, BODY, dict(SLIM, torso=(0.5, 0.56), limbs=0.5, hands=0.85))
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
STRETCH = {'upperarm': (1, 1.18, 1), 'lowerarm': (1, 1.24, 1), 'wrist': (1, 1, 1), 'hand': (1, 1, 1), 'handslot': (1, 1, 1),
           'upperleg': (1.1, 1.75, 1.1), 'lowerleg': (0.95, 1.7, 0.95), 'foot': (1, 1, 1), 'toes': (1, 1, 1)}   # (long shanks, the hips raised by what they gained)
leg0 = {n: rig.data.bones[n].length for n in ('upperleg.l', 'lowerleg.l')}
for side in ('l', 'r'):
    for b, sc in STRETCH.items():
        n = f'{b}.{side}'
        if b not in ('upperarm', 'upperleg'): rig.data.bones[n].inherit_scale = 'NONE'
        rig.pose.bones[n].scale = sc
rig.pose.bones['hips'].location = (0, leg0['upperleg.l'] * 0.75 + leg0['lowerleg.l'] * 0.7, 0)
apply_pose(BODY)
for side in ('l', 'r'):
    for b in STRETCH: rig.data.bones[f'{b}.{side}'].inherit_scale = 'FULL'
rig.data.pose_position = 'REST'
bpy.context.view_layer.update()
bones = {b.name: (rig.matrix_world @ b.head_local, rig.matrix_world @ b.tail_local) for b in rig.data.bones}
for o in BODY:
    for s in ('l', 'r'):
        K.grow(o, {f'hand.{s}', f'wrist.{s}', f'handslot.{s}'}, bones[f'wrist.{s}'][0], 1.0)
        K.grow(o, {f'foot.{s}', f'toes.{s}'}, bones[f'foot.{s}'][0] + V(0, 0, -0.12), 0.9)
print('IMP head', tuple(round(x, 3) for x in bones['head'][0]), 'hips', tuple(round(x, 3) for x in bones['hips'][0]),
      'knee', tuple(round(x, 3) for x in bones['lowerleg.l'][0]), 'ankle', tuple(round(x, 3) for x in bones['foot.l'][0]))

_b = bpy.data.objects['FelImp_Body']; _h, _c = bones['hips'][0].z, bones['chest'][0].z   # a wasp waist under the ribs
for v in _b.data.vertices:
    q = 1 - 0.36 * float(ss(_h - 0.1, _h + 0.06, v.co.z) * (1 - ss(_c - 0.02, _c + 0.12, v.co.z)))
    v.co.x *= q; v.co.y *= q
_b.data.update()

# His arms bare: the bracers' and shoulder pads' faces (and their studs) moved onto the skin swatch.
for o in BODY[1:3]:
    uv = o.data.uv_layers.active.data
    for p in o.data.polygons:
        u = sum(uv[i].uv.x for i in p.loop_indices) / p.loop_total; v = sum(uv[i].uv.y for i in p.loop_indices) / p.loop_total
        r, c = 3 - int(v * 4), int(u * 8)
        if r == 0 and c in (3, 6):
            for i in p.loop_indices: uv[i].uv.x += (1 - c) / 8

# ---- The texture: the Barbarian's atlas (8 x 4 swatches), repainted ----
src_img = bpy.data.images['barbarian_texture']
mat = bpy.data.materials['barbarian_texture']; mat.name = 'felimp'
px = K.setup(rig, src_img, mat)
SW, SH = K.SW, K.SH
blotch = lambda amt=0.06: K.blotch(SH, SW, amt=amt)

# The palette: pale grey skin (main), dark-brown fur and leather (supporting), horns banded near-black and bone, and
# the yellow of his eyes and fire (accent, on the glow material).
PAL = dict(skin=(rgb(104, 30, 12), rgb(192, 82, 36), rgb(236, 160, 84)), fur=(rgb(46, 12, 10), rgb(122, 34, 22), rgb(186, 66, 40)),
           horn=(rgb(62, 18, 16), rgb(126, 48, 40), rgb(226, 128, 104)))  # (the classic imp: pale grey, Steve 2026-12-16; was brick red)
# Colour variants (material only), as the wiki's imps run: a fel-green imp (the Felwood and Dire Maul ones) and a
# brick-red one (the Warlock's imp of later years), each with their own fur.
VARIANTS = {'variant-a': dict(skin=(rgb(30, 62, 22), rgb(84, 150, 54), rgb(182, 226, 120)), fur=(rgb(40, 24, 14), rgb(110, 50, 28), rgb(176, 104, 64)),
                              horn=(rgb(22, 20, 16), rgb(70, 64, 48), rgb(210, 204, 150))),
            'variant-b': dict(skin=(rgb(96, 22, 16), rgb(192, 58, 36), rgb(246, 128, 84)), fur=(rgb(34, 18, 12), rgb(104, 62, 36), rgb(170, 120, 78)),
                              horn=(rgb(30, 20, 18), rgb(92, 66, 50), rgb(226, 206, 160)))}
LEATHER_D, LEATHER = rgb(30, 18, 12), rgb(92, 56, 32)
BRASS_D, BRASS = rgb(110, 70, 20), rgb(236, 196, 96)
TOOTH_D, TOOTH = rgb(180, 160, 112), rgb(252, 246, 222)
CLAW_D, CLAW = rgb(20, 14, 12), rgb(214, 196, 150)

S_HEAD, S_SKIN, S_FUR, S_EARIN, S_TOOTH, S_HORN = (0, 0), (0, 1), (0, 2), (0, 4), (0, 5), (1, 3)
S_GUM, S_NOSE, S_CLAW, S_FUR2, S_IRON = (1, 4), (1, 5), (1, 6), (2, 0), (2, 1)

def skin_fn(d, m, l):
    return lambda u, v: (mix(d, m, ss(0.0, 0.6, v)) + (l - m)[None, None] * ss(0.72, 1.0, v) * 0.55) * blotch(0.06)
def fur_fn(d, m, l):
    """Shaggy fur: dark roots (v=0) to lighter tips, broken into locks across u."""
    def f(u, v):
        lock = 0.5 + 0.5 * np.sin(u * 40 + np.sin(v * 7) * 2.0)
        col = mix(d, m, ss(0.0, 0.7, v) * (0.6 + 0.4 * lock)); col = mix(col, l, ss(0.75, 1.0, v) * lock * 0.6)
        return col * blotch(0.05)
    return f

def paint_all(T):
    SD, SM, SL = T['skin']; FD, FM, FL = T['fur']; HD, HM, HL = T['horn']
    recolour(1, 0, SD, SM * 1.02, 0.05)            # the tunic: bare skin (his chest)
    recolour(1, 1, SD, SL * 0.9, 0.05)             # sleeves: bare arms
    recolour(1, 2, SD * 0.9, SM * 0.95, 0.06)       # fur trims (his cuffs and shoulders): bare skin, wiry muscle
    paint((1, 7), fur_fn(FD, FM, FL))               # trousers: the shaggy fur kilt over his thighs
    recolour(0, 6, SD, SM, 0.05)        # strap and belt: dark leather
    recolour(0, 7, SD * 0.9, SM * 0.95, 0.06)       # the back of the strap: bare skin
    recolour(0, 3, SD, SM)          # the buckle: a bone disc
    recolour(2, 7, FD, FM * 1.2, 0.05)             # the hands: bare skin
    paint((2, 3), fur_fn(FD, FM, FL))       # the boots: bare feet, a little darker
    # The head: u from the back of the skull (0) to the face (1), v from under the chin (0) to the crown (1). Skin,
    # darker round the back and under the jaw, a lighter brow and cheeks.
    def head_fn(u, v):
        col = mix(SD, SM, ss(0.0, 0.45, v)); col = mix(col, SL, ss(0.55, 0.9, v) * 0.3 + ss(0.75, 1.0, u) * 0.2)
        return col * (0.82 + 0.18 * ss(0.1, 0.6, u)) * blotch(0.05)
    paint(S_HEAD, head_fn)
    paint(S_SKIN, skin_fn(SD, SM, SL))
    paint(S_NOSE, lambda u, v: mix(SD * 0.7, SM, ss(0.0, 0.8, v)) * blotch(0.04))
    paint(S_EARIN, lambda u, v: mix(SD * 0.7, SM * 0.7 + rgb(240, 150, 110) * 0.3, ss(0.1, 0.8, v) * (1 - ss(0.3, 0.5, np.abs(u - 0.5)))))
    paint(S_FUR2, fur_fn(FD, FM, FL))
    # Horns: banded rings along their length (v), near-black at the root to bone at the tip, each ring's edge lit.
    def horn_fn(u, v):
        band = np.abs(((v * 9.0) % 1) - 0.5) * 2
        col = mix(HD, HM, ss(0.0, 0.6, v)); col = mix(col, HL, ss(0.55, 1.0, v))
        return col * (0.7 + 0.3 * ss(0.3, 0.9, band)) + 0.08 * ss(0.85, 1.0, band)
    paint(S_HORN, horn_fn)

paint(S_TOOTH, lambda u, v: mix(TOOTH_D, TOOTH, ss(0.0, 0.55, v)) + 0.06 * (np.abs(u - 0.3) < 0.06))
paint(S_IRON, lambda u, v: mix(rgb(16, 16, 20), rgb(96, 98, 108), ss(0.2, 1, v)))
paint(S_GUM, lambda u, v: mix(rgb(30, 6, 8), rgb(110, 26, 30), ss(0, 0.9, v)))
paint(S_CLAW, lambda u, v: mix(CLAW_D, CLAW, ss(0.2, 1.0, v)))

paint_all(PAL)
img = K.save('felimp_texture', f'{OUT}/felimp_texture.png')
for n in mat.node_tree.nodes:
    if n.type == 'TEX_IMAGE': n.image = img
img.pack()
GLOW = K.glow('felimp_glow', (1.0, 0.75, 0.2), 0.7)
FIRE = K.glow('felimp_fire_glow', (0.08, 0.8, 0.0), 0.7)  # (light, not a solid: seen through)
_b = FIRE.node_tree.nodes['Principled BSDF']; _b.inputs['Base Color'].default_value = (0.05, 0.25, 0.0, 1); _b.inputs['Alpha'].default_value = 0.5
FIRE.surface_render_method = 'BLENDED'  # (the eyes and the fire: yellow, as the classic imp's; above ~1 the game washes it white)

# The Barbarian's body is clothes: put away, and a starved bare one made on his bones.
for o in BODY:
    for c in list(o.users_collection): c.objects.unlink(o)
    removed.objects.link(o); o.hide_render = o.hide_viewport = True

# ---- New parts, in the rig's rest pose (T-pose; Blender Z up, facing -Y; +X is his left) ----
HB, CB = {'head': 1.0}, {'chest': 1.0}
UPZ = bones['head'][0].z - HEAD0   # (how far the longer legs raised him)
H0 = V(0, -0.03, 1.42 + UPZ)
k = 0.98  # (his head: a little bigger than the goblin's on a thinner body)
def P(x, f, z): return H0 + V(x, -f, z) * k  # (x out to his left, f forward, z up; in head units)

# The head: one smooth skin of soft blobs (metaballs, remeshed and smoothed).
mb = bpy.data.metaballs.new('FelImp_HeadBlobs'); mb.resolution = 0.011 * k; mb.render_resolution = 0.011 * k; mb.threshold = 0.6
mo = bpy.data.objects.new('FelImp_HeadBlobs', mb); bpy.context.scene.collection.objects.link(mo)
def blob(c, r, sx=1, sy=1, sz=1, neg=False, stiff=2.0):
    e = mb.elements.new(type='ELLIPSOID'); e.co = c; e.radius = r * k / 0.58
    e.size_x, e.size_y, e.size_z = sx, sy, sz; e.stiffness = stiff; e.use_negative = neg
blob(P(0, 0.0, 0.06), 0.17, 1.0, 1.05, 0.95)        # the skull: round
blob(P(0, -0.07, 0.03), 0.13, 1.0, 1.0, 1.0)
blob(P(0, 0.09, -0.06), 0.125, 1.1, 0.8, 0.75)      # the lower face, wide for the grin
for s in (1, -1):
    blob(P(s * 0.105, 0.085, 0.0), 0.055, 1.1, 0.8, 0.7)    # cheekbones
    blob(P(s * 0.08, 0.09, -0.11), 0.05, 1.0, 0.8, 0.8)     # the jaw's corners
blob(P(0, 0.11, -0.15), 0.045, 0.9, 1.0, 0.9)        # the chin, narrowing to a point forward and down
blob(P(0, 0.135, -0.2), 0.026, 0.9, 1.0, 1.0)
for s in (1, -1):                                    # the brow: a heavy ridge slanting up and out (the scowl)
    for t in (0.0, 0.5, 1.0):
        blob(P(s * (0.03 + 0.095 * t), 0.165 - 0.04 * t * t, 0.06 + 0.055 * t), 0.042 - 0.006 * t, 1.25, 0.95, 0.75, stiff=3.0)
for f, z, r in ((0.165, 0.04, 0.036), (0.21, 0.02, 0.032), (0.245, -0.01, 0.027), (0.255, -0.04, 0.018)):  # a short snub nose
    blob(P(0, f, z), r, 1.1, 1.0, 1.0, stiff=2.5)
for s in (1, -1): blob(P(s * 0.03, 0.205, -0.02), 0.022, 1.0, 1.0, 0.85)  # its nostrils' wings
for s in (1, -1): blob(P(s * 0.072, 0.17, 0.035), 0.03, 1.25, 1.0, 0.8, neg=True)  # the eye sockets
for t in (-1.0, -0.7, -0.35, 0.0, 0.35, 0.7, 1.0):  # the grin: a wide curved slot, the corners pulled up into the cheeks
    blob(P(t * 0.13, 0.19 - 0.05 * t * t, -0.085 + 0.06 * t * t), 0.028, 1.4, 1.3, 0.8, neg=True)
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
me = bpy.data.meshes.new_from_object(mo.evaluated_get(dg)); me.name = 'FelImp_Head'
bpy.data.objects.remove(mo); bpy.data.metaballs.remove(mb)
bm = bmesh.new(); bm.from_mesh(me)
bmesh.ops.smooth_vert(bm, verts=bm.verts[:], factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
bm.to_mesh(me); bm.free()
head = bpy.data.objects.new('FelImp_Head', me); bpy.context.scene.collection.objects.link(head)
bpy.context.view_layer.objects.active = head
m = head.modifiers.new('Decimate', 'DECIMATE'); m.ratio = min(1.0, 1600 / max(1, len(me.polygons) * 2))
bpy.ops.object.modifier_apply(modifier=m.name)
me = head.data
uvl = me.uv_layers.new(name='UVMap')
for p in me.polygons:
    c = sum((me.vertices[i].co for i in p.vertices), Vector()) / p.loop_total
    nose = (-(c.y - H0.y) / k) > 0.16 and abs(c.x - H0.x) / k < 0.05 and -0.04 < (c.z - H0.z) / k < 0.06
    for li in p.loop_indices:
        q = (me.vertices[me.loops[li].vertex_index].co - H0) / k
        if nose: uvl.data[li].uv = K.swatch_uv(S_NOSE, min(1, max(0, 0.5 + q.x * 5)), min(1, max(0, (q.z + 0.04) / 0.1)))
        else: uvl.data[li].uv = K.swatch_uv(S_HEAD, min(1, max(0, (-q.y + 0.21) / 0.4)), min(1, max(0, (q.z + 0.22) / 0.46)))
me.materials.append(mat)
for p in me.polygons: p.use_smooth = True
head.parent = rig
head.vertex_groups.new(name='head').add(list(range(len(me.vertices))), 1.0, 'REPLACE')
head.modifiers.new('Armature', 'ARMATURE').object = rig

# The face: the mouth's dark inside, a row of little pointed teeth above and fangs below, the eyes glowing.
face = Part('FelImp_Face')
for t in (-0.85, -0.45, 0.0, 0.45, 0.85):
    ball(face, S_GUM, tuple(P(t * 0.115, 0.165 - 0.045 * t * t, -0.085 + 0.055 * t * t)), (0.038 * k, 0.02 * k, 0.022 * k), HB, rings=3, sides=6)
for i in range(9):
    t = -0.88 + 0.22 * i; L = 0.03 if i % 2 else 0.04
    f = 0.195 - 0.05 * t * t; z = -0.072 + 0.06 * t * t
    tube(face, S_TOOTH, [tuple(P(t * 0.125, f - 0.012, z + 0.008)), tuple(P(t * 0.125, f, z - L * 0.4)), tuple(P(t * 0.125, f + 0.003, z - L))],
         [0.014 * k, 0.012 * k, 0.0], HB, sides=5)
for t in (-0.7, -0.25, 0.25, 0.7):
    f = 0.19 - 0.05 * t * t; z = -0.104 + 0.06 * t * t; L = 0.035 if abs(t) > 0.5 else 0.025
    tube(face, S_TOOTH, [tuple(P(t * 0.125, f - 0.012, z - 0.008)), tuple(P(t * 0.125, f + 0.003, z + L))], [0.013 * k, 0.0], HB, sides=5)
face.build(smooth=True)
eyes = Part('FelImp_Eyes', GLOW)
for s in (1, -1):  # small, slanted up and out under the brow
    ball(eyes, S_TOOTH, tuple(P(s * 0.072, 0.163, 0.036)), (0.03 * k, 0.016 * k, 0.017 * k), HB, rings=4, sides=8)
eyes.build(smooth=True)

# The body: a barrel of ribs over a wasp waist, each rib and the breastbone's hollow modelled; bony hips.
hpz, chz, nkz = bones['hips'][0], bones['chest'][0], bones['head'][0]
body = Part('FelImp_Torso')
def loft(part, rows, n=14, sw=S_SKIN, bulge=None):
    vs, uv, bn = [], [], []
    for i, (c, rx, ry, b) in enumerate(rows):
        for j in range(n):
            a = 2 * math.pi * j / n; q = bulge(i, a) if bulge else 1.0
            vs.append(V(c[0] + math.cos(a) * rx * q, c[1] + math.sin(a) * ry * q, c[2]))
            uv.append(K.swatch_uv(sw, j / n, 0.12 + 0.25 * i / (len(rows) - 1) + 0.5 * max(0, 0.35 - math.sin(a)) / 1.35)); bn.append(b)
    fs = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(rows) - 1) for j in range(n)]
    fs += [tuple(range(n - 1, -1, -1)), tuple(range((len(rows) - 1) * n, len(rows) * n))]
    part.add(vs, fs, [[uv[q] for q in f] for f in fs], bn)
Zt = nkz.z - hpz.z
HP, SPB = {'hips': 1.0}, {'spine': 1.0}
rows_ = [(-0.16, 0.05, 0.05, HP), (-0.10, 0.125, 0.10, HP), (0.0, 0.15, 0.115, HP), (0.12, 0.115, 0.095, {'hips': 0.5, 'spine': 0.5}), (0.24, 0.10, 0.088, SPB), (0.36, 0.125, 0.11, SPB),
         (0.42, 0.17, 0.145, {'spine': 0.4, 'chest': 0.6}), (0.50, 0.185, 0.15, CB), (0.55, 0.20, 0.165, CB), (0.62, 0.205, 0.16, CB), (0.67, 0.215, 0.168, CB), (0.75, 0.21, 0.155, CB), (0.85, 0.19, 0.13, CB), (0.94, 0.10, 0.09, CB), (1.0, 0.065, 0.065, CB)]
ribs_ = {7: 0.97, 9: 0.97}
loft(body, [((0, hpz.y + (0.03 if t > 0.4 else 0.0), hpz.z + Zt * t), rx, ry, b) for t, rx, ry, b in rows_],
     bulge=lambda i, a: (ribs_.get(i, 1.0)) * (1 - 0.13 * max(0, math.cos((a + math.pi / 2) * 3)) * (abs(math.sin(a / 2 + math.pi / 4)) < 0.4) * (6 <= i <= 12)))
for s in (1, -1):   # the breast muscles, the collarbones, the shoulder blades
    ball(body, S_SKIN, (s * 0.085, hpz.y - 0.088, hpz.z + Zt * 0.77), (0.1, 0.03, 0.085), CB, rings=5, sides=9)
    tube(body, S_SKIN, [(s * 0.03, hpz.y - 0.09, hpz.z + Zt * 0.9), (s * 0.2, hpz.y - 0.02, bones['upperarm.l'][0].z + 0.03)], [0.024, 0.03], CB, sides=6)
    ball(body, S_SKIN, (s * 0.1, hpz.y + 0.15, hpz.z + Zt * 0.74), (0.07, 0.035, 0.095), CB, rings=4, sides=8)
body.build(smooth=True)
def between(a, b): return {a: 0.5, b: 0.5}
for side, sg in (('l', 1), ('r', -1)):
    limb = Part('FelImp_Limb_' + side.upper())
    B = lambda n: bones[f'{n}.{side}'][0]
    sh, el_, wr_, h0, h1 = B('upperarm'), B('lowerarm'), B('wrist'), bones[f'hand.{side}'][0], bones[f'hand.{side}'][1]
    ua, la, ha, ul, ll, ft, ts = (f'{n}.{side}' for n in ('upperarm', 'lowerarm', 'hand', 'upperleg', 'lowerleg', 'foot', 'toes'))
    ball(limb, S_SKIN, tuple(sh), (0.075, 0.07, 0.07), {ua: 0.6, 'chest': 0.4}, rings=5, sides=9)
    tube(limb, S_SKIN, [tuple(sh - V(sg * 0.06, 0, 0)), tuple(sh.lerp(el_, 0.4)), tuple(sh.lerp(el_, 0.8)), tuple(el_)], [0.055, 0.055, 0.04, 0.048], [{'chest': 0.5, ua: 0.5}, {ua: 1.0}, {ua: 1.0}, between(ua, la)], sides=8)
    tube(limb, S_FUR2, [tuple(el_ - V(sg * 0.02, 0, 0)), tuple(el_.lerp(wr_, 0.4)), tuple(wr_), tuple(h0 + (h1 - h0) * 0.3)], [0.045, 0.072, 0.06, 0.07], [between(ua, la), {la: 1.0}, between(la, ha), {ha: 1.0}], sides=8)
    ball(limb, S_FUR2, tuple(h0.lerp(h1, 0.75)), (0.1, 0.055, 0.085), {ha: 1.0}, rings=5, sides=9)
    hj, kj, aj, tj = B('upperleg'), B('lowerleg'), B('foot'), B('toes')
    ball(limb, S_FUR2, tuple(hj + V(-sg * 0.015, 0, 0.04)), (0.105, 0.11, 0.12), between('hips', ul), rings=5, sides=9)
    tube(limb, S_FUR2, [tuple(hj + V(0, 0, 0.05)), tuple(hj.lerp(kj, 0.3)), tuple(hj.lerp(kj, 0.75)), tuple(kj)], [0.09, 0.115, 0.08, 0.07], [between('hips', ul), {ul: 1.0}, {ul: 1.0}, between(ul, ll)], sides=9)
    tube(limb, S_SKIN, [tuple(kj), tuple(kj.lerp(aj, 0.35)), tuple(kj.lerp(aj, 0.8)), tuple(aj)], [0.072, 0.056, 0.05, 0.075], [between(ul, ll), {ll: 1.0}, {ll: 1.0}, between(ll, ft)], sides=8)
    # the hoof: broad and flat, splaying out to the ground
    n = 9; g = 0.0; cy = (aj.y + tj.y) / 2
    vs, uv = [], []
    for i, (z, r, y) in enumerate(((aj.z + 0.03, 0.075, aj.y), (aj.z * 0.5, 0.115, cy + 0.02), (0.0, 0.16, cy - 0.02))):
        for j in range(n):
            a = 2 * math.pi * j / n; vs.append(V(aj.x + math.cos(a) * r * 0.85, y + math.sin(a) * r * 1.2, z)); uv.append(K.swatch_uv(S_FUR2, j / n, 0.8 - 0.35 * i))
    fs = [(i * n + (j + 1) % n, i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n) for i in range(2) for j in range(n)] + [tuple(range(3 * n - 1, 2 * n - 1, -1))]
    limb.add(vs, fs, [[uv[q] for q in f] for f in fs], {ft: 1.0})
    limb.build(smooth=True)

# The neck: thin, from the top of the chest up into the back of the skull.
neck = Part('FelImp_Neck')
tube(neck, S_SKIN, [(0, 0.03, 1.17 + UPZ), (0, 0.0, 1.26 + UPZ), (0, -0.02, 1.34 + UPZ)], [0.07, 0.062, 0.07], [CB, {'chest': 0.5, 'head': 0.5}, HB], sides=8)
neck.build(smooth=True)

# Ears: long and pointed, held out and a little back; behind each a ragged wing of skin on three ribs; two iron rings hung from the lobe.
ears = Part('FelImp_Ears_L')
ER = P(0.13, -0.01, 0.03)
blade_geo(ears, S_SKIN, tuple(ER), V(1, 0.42, 0.14), V(0, -0.3, 1), 0.62 * k, 0.17 * k, t=0.05, bones=HB, bend=V(0.0, 0.03, 0.05), profile=(0.9, 1.0, 0.7, 0.35, 0.0))
blade_geo(ears, S_EARIN, tuple(ER + V(0.02, -0.024, 0.0)), V(1, 0.42, 0.14), V(0, -0.3, 1), 0.5 * k, 0.1 * k, t=0.03, bones=HB, bend=V(0.0, 0.02, 0.04), profile=(0.9, 1.0, 0.65, 0.3, 0.0))
W0 = P(0.1, -0.1, 0.02)
ribs = [W0 + V(0.34, 0.3, 0.30) * k, W0 + V(0.30, 0.42, 0.1) * k, W0 + V(0.2, 0.44, -0.1) * k, W0 + V(0.07, 0.36, -0.22) * k]
for q in ribs: tube(ears, S_FUR2, [tuple(W0), tuple(W0.lerp(q, 0.55) + V(0.02, 0, 0.02)), tuple(q)], [0.024 * k, 0.017 * k, 0.0], HB, sides=5)
for q0, q1 in zip(ribs, ribs[1:]):  # the web between two ribs, its edge torn back in a scallop
    mid = q0.lerp(q1, 0.5).lerp(W0, 0.3); n = (q0 - W0).cross(q1 - W0).normalized() * 0.008
    vs = [W0 + n, q0.lerp(W0, 0.05) + n, mid + n, q1.lerp(W0, 0.05) + n]; vs += [v - 2 * n for v in vs]
    uv = [K.swatch_uv(S_EARIN, u, v) for u, v in ((0.5, 0.1), (0.35, 0.8), (0.5, 0.5), (0.65, 0.8))] * 2
    fs = [(0, 1, 2), (0, 2, 3), (4, 6, 5), (4, 7, 6), (1, 5, 6, 2), (2, 6, 7, 3)]
    ears.add(vs, fs, [[uv[i] for i in f] for f in fs], HB)
for i, x in enumerate((0.17, 0.25)):
    c = ER + V(x, 0.42 * x - 0.02, -0.03) * k; tube(ears, S_IRON, [tuple(c + V(0.0, math.sin(a) * 0.045, math.cos(a) * 0.05 - 0.05)) for a in [2 * math.pi * j / 8 for j in range(9)]], [0.009] * 9, HB, sides=4, cap_end=False)
ears.build(); ears.build(mirror=True)

# Horns: broad notched blades rising from the crown, back and up, each drawn out to one long tip curving in.
horns = Part('FelImp_Horns_L')
rows = [((0.01, 0.11, 0.13), (0.14, -0.06, 0.1)), ((0.07, 0.06, 0.27), (0.25, -0.18, 0.13)), ((0.17, -0.02, 0.38), (0.33, -0.33, 0.20)), ((0.15, -0.10, 0.36), (0.36, -0.44, 0.29)),
        ((0.21, -0.19, 0.51), (0.37, -0.49, 0.43)), ((0.23, -0.34, 0.54), (0.33, -0.57, 0.53)), ((0.20, -0.52, 0.66), (0.25, -0.62, 0.67)), ((0.08, -0.68, 0.84), (0.08, -0.68, 0.84))]
vs, uv = [], []
for i, (p0, p1) in enumerate(rows):
    a_, b_ = P(*p0), P(*p1); th = 0.06 * (1 - i / 7) + 0.004; m_ = a_.lerp(b_, 0.5); nn = V(0.8, 0.25, -0.35).normalized() * th
    vs += [a_, m_ + nn, b_, m_ - nn]; uv += [K.swatch_uv(S_HORN, u, i / 7) for u in (0.1, 0.35, 0.9, 0.6)]
fs = [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for i in range(7) for j in range(4)] + [(3, 2, 1, 0)]
horns.add(vs, fs, [[uv[q] for q in f] for f in fs], HB)
horns.build(); horns.build(mirror=True)

# Bristling brows standing off his face, a goat's beard, a mane of locks at the nape.
hairs = Part('FelImp_Bristles')
for s in (1, -1):
    for j, (x, u_, L) in enumerate(((0.05, 0.5, 0.12), (0.085, 0.9, 0.2), (0.12, 1.2, 0.17))): blade_geo(hairs, S_FUR2, tuple(P(s * x, 0.165 - 0.2 * x, 0.075 + 0.35 * x)), V(s * u_, -0.55, 0.45), V(0, 0.3, 1), L * k, 0.05 * k, t=0.02, bones=HB, profile=(1.0, 0.9, 0.7, 0.4, 0.0))
    for a in (0.2, 0.55, 0.95): blade_geo(hairs, S_FUR2, tuple(P(s * 0.12 * a, -0.17 + 0.03 * a, -0.05)), V(s * 0.35 * a, 0.45, -1), V(1, 0, 0), 0.27 * k, 0.085 * k, t=0.03, bones={'head': 0.5, 'chest': 0.5}, profile=(1.0, 1.0, 0.8, 0.5, 0.0))
for x, L, w in ((0, 0.27, 0.075), (0.035, 0.17, 0.05), (-0.035, 0.17, 0.05)): blade_geo(hairs, S_FUR2, tuple(P(x, 0.13, -0.19)), V(x * 1.5, -0.22, -1), V(1, 0, 0), L * k, w * k, t=0.04, bones=HB, bend=V(0, 0.05, 0), profile=(1.0, 1.0, 0.8, 0.5, 0.0))
hairs.build()

# Claws: four long hooked ones on each big hand, three on each foot.
claws = Part('FelImp_Claws_L')
hl = bones['hand.l']
for i, dz in enumerate((-0.055, -0.018, 0.018, 0.055)):
    p0 = hl[1] + V(-0.01, -0.02, dz); L = 0.13 - 0.012 * abs(i - 1.4)
    tube(claws, S_FUR2, [tuple(p0), tuple(p0 + V(L * 0.6, -0.02, dz * 0.4)), tuple(p0 + V(L, -0.05, dz * 0.6 - 0.02))], [0.034, 0.03, 0.024], {'hand.l': 1.0}, sides=6)
    p0 = p0 + V(L, -0.05, dz * 0.6 - 0.02)
    tube(claws, S_CLAW, [tuple(p0), tuple(p0 + V(0.06, -0.03, -0.03)), tuple(p0 + V(0.08, -0.06, -0.09))], [0.025, 0.018, 0.0], {'hand.l': 1.0}, sides=5)
p0 = hl[0] + V(0.06, -0.09, 0.0)  # the thumb's claw
tube(claws, S_CLAW, [tuple(p0), tuple(p0 + V(0.03, -0.04, 0.0)), tuple(p0 + V(0.06, -0.05, -0.02))], [0.018, 0.012, 0.0], {'hand.l': 1.0}, sides=5)
toe = bones['toes.l'][0]
for dx in (-0.045, 0.0, 0.045):
    p0 = toe + V(dx, -0.06, 0.02)
    tube(claws, S_CLAW, [tuple(p0), tuple(p0 + V(dx * 0.3, -0.05, -0.005)), tuple(p0 + V(dx * 0.5, -0.09, -0.03))], [0.02, 0.014, 0.0], {'toes.l': 1.0}, sides=5)
claws.build(); claws.build(mirror=True)

# Shaggy sleeves over great forearms, thorns of hair along the top; shins flaring out into hooves.
limbs = Part('FelImp_Shag_L')
el, wr, hd = bones['lowerarm.l'][0], bones['wrist.l'][0], bones['hand.l'][1]
tube(limbs, S_FUR2, [tuple(el + V(-0.03, 0, 0)), tuple(el.lerp(wr, 0.35)), tuple(el.lerp(wr, 0.8)), tuple(wr + V(0.03, 0, 0))], [0.05, 0.085, 0.1, 0.085], {'lowerarm.l': 1.0}, sides=9)
for i in range(5): blade_geo(limbs, S_FUR2, tuple(el.lerp(wr, 0.05 + 0.22 * i) + V(0, 0.02, 0.06)), V(-0.45, 0.25, 1), V(1, 0, 0), 0.15 + 0.02 * i, 0.09, t=0.035, bones={'lowerarm.l': 1.0}, profile=(1.0, 0.9, 0.7, 0.4, 0.0))
for i in range(3): blade_geo(limbs, S_FUR2, tuple(el + V(0.02, 0.03 * (i - 1) + 0.03, -0.02 + 0.03 * i)), V(-1, 0.4 * (i - 0.5), 0.1 * i), V(0, 0, 1), 0.13, 0.07, t=0.03, bones={'lowerarm.l': 1.0}, profile=(1.0, 1.0, 0.7, 0.4, 0.0))
for i, y in enumerate((-0.03, 0.02)): blade_geo(limbs, S_FUR2, tuple(wr + V(0.05 + 0.05 * i, y, 0.06)), V(-0.2, 0, 1), V(1, 0, 0), 0.13, 0.08, t=0.035, bones={'hand.l': 1.0}, profile=(1.0, 0.8, 0.6, 0.3, 0.0))
hp = bones['hips'][0]; u0, kn_, an_ = bones['upperleg.l'][0], bones['lowerleg.l'][0], bones['foot.l'][0]
for i in range(9):
    a = 2 * math.pi * i / 9; rd = V(math.cos(a), math.sin(a), 0)
    blade_geo(limbs, S_FUR2, tuple(u0.lerp(kn_, 0.15) + rd * 0.07), rd * 0.18 + V(0, 0, -1), rd.cross(V(0, 0, 1)), 0.2 + 0.05 * (i % 3), 0.085, t=0.035, bones={'upperleg.l': 1.0}, bend=rd * -0.04, profile=(1.0, 1.0, 0.8, 0.5, 0.0))
    blade_geo(limbs, S_FUR2, tuple(kn_.lerp(an_, 0.35) + rd * 0.05), rd * 0.42 + V(0, 0, -1), rd.cross(V(0, 0, 1)), 0.27 + 0.03 * (i % 2), 0.1, t=0.035, bones={'lowerleg.l': 1.0}, profile=(0.9, 1.0, 1.0, 0.7, 0.0))
limbs.build(); limbs.build(mirror=True)
# The tail: long and thin, out from the small of his back, down and curling up, a barbed tip.
tail = Part('FelImp_Tail')
TP = [hp + V(0, 0.08, 0.02), hp + V(0, 0.22, -0.06), hp + V(0, 0.4, -0.17), hp + V(0, 0.58, -0.25), hp + V(0, 0.76, -0.28), hp + V(0, 0.92, -0.27)]
tube(tail, S_SKIN, [tuple(p) for p in TP], [0.058, 0.046, 0.036, 0.029, 0.024, 0.02], {'hips': 1.0}, sides=7)
tip = TP[-1]
for s in (1, -1):
    blade_geo(tail, S_NOSE, tuple(tip), V(s * 0.6, 1, 0), V(0, 0, 1), 0.13, 0.07, t=0.03, bones={'hips': 1.0}, bend=V(0, 0.02, 0),
              profile=(0.6, 1.0, 0.8, 0.45, 0.0))
blade_geo(tail, S_NOSE, tuple(tip), V(0, 1, 0.05), V(1, 0, 0), 0.2, 0.08, t=0.03, bones={'hips': 1.0}, profile=(0.6, 1.0, 0.8, 0.4, 0.0))
tail.build(smooth=False)

# ---- Fire: tongues of flame round each leg from the knee down, and a flame cupped in his left hand ----
fire = Part('FelImp_Fire_L', FIRE)
kn, an = bones['lowerleg.l'][0], bones['foot.l'][0]
for ring, (t, n, L) in enumerate([(0.0, 4, 0.42), (0.7, 3, 0.5)]):
    c = an.lerp(kn, t) + V(0, 0, -0.02)
    for i in range(n):
        a = 2 * math.pi * (i + 0.5 * ring) / n
        rd = V(math.cos(a), math.sin(a), 0)
        wb = {'foot.l': 1.0} if t == 0 else {'lowerleg.l': 1.0}
        blade_geo(fire, S_TOOTH, tuple(c + rd * 0.08), rd * 0.12 + V(0, 0, 1), rd.cross(V(0, 0, 1)), L * (0.85 + 0.3 * ((i * 7) % 3) / 2), 0.2,
                  t=0.04, bones=wb, bend=rd * 0.08 + V(0, 0.03, 0), profile=(0.7, 1.0, 0.85, 0.45, 0.0))
fire.build(); fire.build(mirror=True)
# ---- Hunched: spine and chest bent forward, the head tipped back up to look ahead; made the rest pose ----
K.keep_rest(['hips', 'spine', 'chest', 'head', 'upperarm.l', 'upperarm.r', 'hand.l', 'hand.r', 'handslot.l', 'handslot.r'])
K.rest_pose_apply('FelImp', {'spine': 24, 'chest': 26, 'head': -44})

K.export('FelImp', OUT, 'felimp')
