# The dragonspawn (Classic's four-legged dragonkin: the Dragonspawn, Wyrmkin and Scalebanes of every flight), built in
# the broad Vanilla WoW style on KayKit's Barbarian rig: his armature lifted onto a dragon's body on new bones (four legs
# and a long tail, moved by scripts/blender/centaurkit.py), every one of the Adventurers' animations kept, all his
# meshes set aside, and a new body grown round the bones from soft blobs, the armour built over it.
# One body, three forms (Steve 2026-12-23: "All three"):
#   spawn      the warrior: a bare horned dragon's head, gold-rimmed shoulder plates, a belt, a scimitar
#   wyrmkin    the caster: a hood banded in gold, cloth sleeves, spines off the shoulders, a girdle, a staff with a gem
#   scalebane  the armoured one: a tall helm with a fan of spines, great horned shoulders, an apron of plate down the
#              front, plates on the haunches and shins, a long glaive
# What sells them at phone distance: four great clawed legs and a long spined tail, a pale belly from throat to groin,
# pale lightning markings down the flanks, a dragon's head on an upright trunk.
# (Reference brief: mobs/dragonspawn/reference-brief.md on the models branch.)
#   general    General Drakkisath (Upper Blackrock's boss: mobs/drakkisath/reference-brief.md): bare-chested and heavy, black
#              over orange, great orange wings, a tattered red banner on his back topped with a horned skull, bands of red,
#              cream and gold on his arms, a pale beard, a huge rune-cut cleaver. The black flight only.
#   captain    Blackwing Lair's Death Talon Captain (and Razorgore the Untamed): the general's body and wings with none of his
#              trappings, a scarlet front over a black back, thick ringed horns standing up, a scimitar.
#   overlord   WoW's great winged dragonspawn, broad as a barrel (Drakos the Interrogator, blue, and the Infinite Corruptor): the
#              captain with a wide belly, thick arms in cuffs of fur, forelegs set wide and bound with rope, wings standing up over his
#              shoulders and hanging, horns curving out. Unarmed. Writes drakos.glb and both coats.
#
#   guard      Northrend's (the blue flight's Scalebanes, Inquisitors and Mage Hunters, 2026-12-31): a steel cowl come to a point over his brow, tall blades of
#              plate standing off his shoulders, grey arms with gold studs, a long engraved apron, swept plates on the haunches, thin cyan spines. Unarmed.
#
# The four flights are palettes of one texture (green, red, blue, black): the same UVs, painted four times.
#
#   python scripts/blender/dragonspawn.py <KayKit Adventurers dir> <out dir> <spawn|wyrmkin|scalebane|general|captain>
# writes <out>/dragon<form>.glb (the green), .blend and dragon<form>-<flight>_texture.png for each flight.
import bpy, bmesh, math, sys, os
import numpy as np
from mathutils import Vector, Matrix, Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dragonkit as dk
from dragonkit import Part, loft, cone, rgb, ss, TAU
import centaurkit as K

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
ADV, OUT, FORM = args[0], args[1], args[2]
assert FORM in ('spawn', 'wyrmkin', 'scalebane', 'general', 'captain', 'overlord', 'guard')
GUARD = FORM == 'guard'; SPAWN, KIN, BANE, GEN = (FORM == f for f in ('spawn', 'wyrmkin', 'scalebane', 'general')); OVER = FORM == 'overlord'; CAP = FORM == 'captain' or OVER; GEN = GEN or CAP
NAME = {'spawn': 'Dragonspawn', 'wyrmkin': 'Dragonwyrmkin', 'scalebane': 'Dragonscalebane', 'general': 'Drakkisath', 'captain': 'Talonwing', 'overlord': 'Drakos', 'guard': 'Dragonguard'}[FORM]
os.makedirs(OUT, exist_ok=True)
SRC = f'{ADV}/addons/kaykit_character_pack_adventures/Characters/gltf/Barbarian.glb'
def V(*a): return Vector(a)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=SRC)
rig = bpy.data.objects['Rig']; rig.name = f'{NAME}_Rig'
if rig.animation_data: rig.animation_data.action = None
for pb in rig.pose.bones:
    pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1); pb.custom_shape = None
rig.data.pose_position = 'REST'
removed = bpy.data.collections.new('removed-original-parts'); scene.collection.children.link(removed)
for o in list(bpy.data.objects):
    if o.type == 'MESH':
        for c in o.users_collection: c.objects.unlink(o)
        removed.objects.link(o)
removed.hide_render = removed.hide_viewport = True

# ---- 1. The rig: the man's half lifted, a barrel, four legs and a tail ------------------------------------------------
LIFT = 0.62
LEGS = {'fl': [V(0.21, 0.0, 0.88), V(0.27, -0.1, 0.46), V(0.27, 0.02, 0.15), V(0.27, -0.03, 0.0)],
        'hl': [V(0.2, 0.86, 0.88), V(0.29, 1.08, 0.44), V(0.29, 0.93, 0.15), V(0.29, 0.89, 0.0)]}
if OVER: LEGS = {k: [V(p.x + (0.1 if k == 'fl' else 0.06) + 0.02 * i * (k == 'fl'), p.y, p.z) for i, p in enumerate(J)] for k, J in LEGS.items()}      # (wider in the stance)
for k in ('fl', 'hl'): LEGS[k[0] + 'r'] = [V(-p.x, p.y, p.z) for p in LEGS[k]]
TAIL = [V(0, 1.08, 0.9), V(0, 1.45, 0.74), V(0, 1.85, 0.5), V(0, 2.25, 0.33), V(0, 2.7, 0.3)]
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='EDIT')
eb = rig.data.edit_bones
def lift(b):
    b.head.z += LIFT; b.tail.z += LIFT
    for c in b.children: lift(c)
lift(eb['hips'])
for n in ('elbowIK.l', 'elbowIK.r', 'handIK.l', 'handIK.r'):
    if eb.get(n): eb[n].head.z += LIFT; eb[n].tail.z += LIFT
b = eb.new('barrel'); b.head, b.tail = V(0, 0.3, 0.88), V(0, 0.7, 0.9); b.parent = eb['root']; b.roll = 0
eb['hips'].use_connect = False; eb['hips'].parent = b
for k, J in LEGS.items():
    prev = eb['barrel']
    for i in range(3):
        nb = eb.new(f'leg_{k}_{i}'); nb.head, nb.tail = J[i], J[i + 1]; nb.parent = prev; nb.use_connect = False
        nb.align_roll(V(0, -1, 0)); prev = nb
prev = eb['barrel']
for i in range(4):
    nb = eb.new(f'tail_{i}'); nb.head, nb.tail = TAIL[i], TAIL[i + 1]; nb.parent = prev; nb.align_roll(V(0, 0, 1)); prev = nb
if GEN:  # his wings: arm, forearm and four fingers each, on the chest
    WING = dict(wing=[(0.11, 0.12, 1.66), (0.42, 0.42, 1.98), (0.85, 0.6, 2.3)],
                fingers=[(1.95, 0.72, 2.12), (2.0, 0.85, 1.52), (1.62, 0.9, 0.95), (0.95, 0.75, 0.82)], wing_attach=(0.13, 0.42, 1.12))
    if OVER: WING = dict(wing=[(0.2, 0.16, 1.74), (0.5, 0.36, 2.12), (0.7, 0.44, 2.78)], fingers=[(1.62, 0.66, 2.3), (1.7, 0.76, 1.66), (1.4, 0.78, 1.16), (0.86, 0.66, 1.0)], wing_attach=(0.2, 0.42, 1.2))      # standing up, and hung from the top
    for s, X in (('L', 1), ('R', -1)):
        m = lambda p: V(p[0] * X, p[1], p[2]); W_ = WING['wing']
        for n, a, b_, par_ in [('wing1', W_[0], W_[1], 'chest'), ('wing2', W_[1], W_[2], f'wing1.{s}')] + [(f'finger{i}', W_[2], t, f'wing2.{s}') for i, t in enumerate(WING['fingers'])]:
            nb = eb.new(f'{n}.{s}'); nb.head, nb.tail = m(a), m(b_); nb.parent = eb[par_]; nb.use_connect = False
bpy.ops.object.mode_set(mode='OBJECT')
bpy.context.view_layer.update()
hand_mw = rig.matrix_world @ rig.data.bones['handslot.r'].matrix_local
SH = rig.data.bones['upperarm.l'].head_local.copy()
AZ = SH.z                      # the arms' height
print('RIG shoulder', SH, 'head', rig.data.bones['head'].head_local, 'hips', rig.data.bones['hips'].head_local)

# ---- 2. The body: blobs ----------------------------------------------------------------------------------------------
def family(name, res):
    mb = bpy.data.metaballs.new(name); mb.resolution = res; mb.render_resolution = res; mb.threshold = 0.6
    o = bpy.data.objects.new(name, mb); scene.collection.objects.link(o); return mb, o
def blob(mb, c, r, sx=1, sy=1, sz=1, rot=None):
    e = mb.elements.new(type='ELLIPSOID'); e.co = c; e.radius = r / 0.58; e.size_x, e.size_y, e.size_z = sx, sy, sz; e.stiffness = 2
    if rot is not None: e.rotation = rot
def tube(mb, a, b, ra, rb, n=5, sx=1.0):
    for i in range(n):
        t = i / (n - 1); blob(mb, a.lerp(b, t), ra + (rb - ra) * t, sx)
mb, mbo = family('Body', 0.022)
# the barrel, deep at the chest, tucked at the loins, broad at the haunches
for y, z, r, sx, sz in ((0.02, 0.92, 0.25, 1.05, 1.1), (0.2, 0.88, 0.25, 1.02, 1.0), (0.42, 0.87, 0.23, 1.0, 0.95), (0.64, 0.88, 0.22, 1.0, 0.95),
                        (0.86, 0.9, 0.24, 1.05, 1.0), (1.03, 0.9, 0.18, 1.05, 1.0)):
    blob(mb, V(0, y, z), r, sx, 1.0, sz)
blob(mb, V(0, -0.13, 0.86), 0.19, 1.05, 0.9, 1.3)       # the sack of the belly, low between the forelegs
if GEN:  # heavier: a hanging paunch, deep chest and shoulders
    blob(mb, V(0, -0.17, 0.98), 0.24, 1.1, 0.9, 1.3); blob(mb, V(0, -0.1, 1.24), 0.22, 1.12, 0.9, 1.1); blob(mb, V(0, -0.05, 1.5), 0.21, 1.4, 0.95, 1.1)
    for s in (1, -1): blob(mb, V(0.3 * s, 0, AZ), 0.125); blob(mb, V(0.36 * s, 0, AZ), 0.115); blob(mb, V(0.56 * s, 0, AZ), 0.105, 1.3)
if OVER:      # a barrel of a belly, a chest as wide, arms like a bear's, stout forelegs
    blob(mb, V(0, -0.12, 0.98), 0.32, 1.1, 0.85, 1.0); blob(mb, V(0, -0.12, 1.22), 0.34, 1.1, 0.85, 1.0); blob(mb, V(0, -0.05, 1.5), 0.31, 1.2, 0.85, 1.0); blob(mb, V(0, 0.02, 1.72), 0.22, 1.7, 0.95, 0.9); blob(mb, V(0, 0.4, 0.92), 0.3); blob(mb, V(0, 0.8, 0.92), 0.29)
    for s in (1, -1):
        blob(mb, V(0.33 * s, 0.02, AZ), 0.19); tube(mb, V(0.34 * s, 0, AZ), V(0.5 * s, 0, AZ), 0.15, 0.13, 4); tube(mb, V(0.52 * s, 0, AZ), V(0.76 * s, 0, AZ), 0.135, 0.12, 5); blob(mb, V(0.84 * s, 0, AZ), 0.125, 1.1, 1.2, 0.85)
        t, k, f = [V(p.x * s, p.y, p.z) for p in LEGS['fl'][:3]]; tube(mb, t, k, 0.2, 0.16, 5); tube(mb, k, f, 0.16, 0.13, 5); blob(mb, f + V(0, -0.07, -0.06), 0.14, 1.15, 1.2, 0.65)
# the upright trunk, slender at the waist, broad at the chest
for y, z, r, sx, sy in ((-0.05, 1.1, 0.2, 1.0, 0.95), (-0.04, 1.26, 0.165, 1.05, 0.95), (-0.02, 1.42, 0.18, 1.18, 0.95), (-0.01, 1.58, 0.2, 1.3, 0.98), (0.02, 1.7, 0.17, 1.55, 0.95)):
    blob(mb, V(0, y, z), r, sx, sy, 1.0)
for s in (1, -1):
    blob(mb, V(0.1 * s, -0.1, 1.59), 0.115, 1.1, 0.85, 0.9)
# the neck, thick, arching forward to the head
tube(mb, V(0, 0.03, 1.76), V(0, 0.02, 1.95), 0.15, 0.132, 4)
blob(mb, V(0, -0.03, 2.03), 0.115)
# the tail
tp, _ = dk.resample([V(0, 1.0, 0.9)] + TAIL, 26)
for i, p in enumerate(tp):
    f = i / 25; blob(mb, p, 0.17 * (1 - f) ** 0.85 + 0.018)
for s in (1, -1):
    # arms
    blob(mb, V(0.25 * s, 0, AZ + 0.0), 0.105)
    tube(mb, V(0.3 * s, 0, AZ), V(0.46 * s, 0, AZ), 0.092, 0.072, 5)
    tube(mb, V(0.48 * s, 0, AZ), V(0.74 * s, 0, AZ), 0.084, 0.056, 6)
    blob(mb, V(0.81 * s, 0, AZ - 0.003), 0.08, 1.25, 1.2, 0.8)
    for y in (-0.055, 0.0, 0.055): tube(mb, V(0.86 * s, y, AZ - 0.01), V(0.965 * s, y * 1.35, AZ - 0.035), 0.031, 0.024, 4)
    tube(mb, V(0.79 * s, -0.07, AZ - 0.01), V(0.85 * s, -0.14, AZ - 0.03), 0.029, 0.023, 3)
    # forelegs: a heavy shoulder, a thick forearm, a broad three-toed foot
    t, k, f, so = [V(p.x * s, p.y, p.z) for p in LEGS['fl']]
    blob(mb, t + V(0.01 * s, 0.02, -0.02), 0.17, 0.8, 1.0, 1.25)
    tube(mb, t + V(0.03 * s, -0.02, -0.12), k, 0.14, 0.105, 5)
    tube(mb, k, f, 0.105, 0.088, 5)
    blob(mb, f + V(0, -0.05, -0.07), 0.095, 1.15, 1.1, 0.75)
    for dx in (-0.085, 0, 0.085): tube(mb, f + V(dx * 0.6, -0.1, -0.09), f + V(dx * 1.25, -0.22, -0.105), 0.05, 0.038, 4)
    # hind legs: a great haunch, the hock set back
    t, k, f, so = [V(p.x * s, p.y, p.z) for p in LEGS['hl']]
    blob(mb, t + V(0.03 * s, 0.0, -0.04), 0.21, 0.75, 1.1, 1.2)
    tube(mb, t + V(0.05 * s, 0.04, -0.16), k, 0.165, 0.105, 5)
    tube(mb, k, f, 0.1, 0.085, 5)
    blob(mb, f + V(0, -0.05, -0.07), 0.095, 1.15, 1.15, 0.75)
    for dx in (-0.085, 0, 0.085): tube(mb, f + V(dx * 0.6, -0.1, -0.09), f + V(dx * 1.25, -0.23, -0.105), 0.05, 0.038, 4)
# the head (2026-12-26, beside WoW's Red, Blue and Rage Talon dragonspawn): a crocodile's, low and long, the crown running on
# into a thick neck, heavy brows over small eyes, a dip and then a nose turned up at the end, a deep pale jaw and throat under it
hb, hbo = family('Head', 0.013)
HZ0 = 2.1
blob(hb, V(0, -0.07, HZ0 + 0.0), 0.142, 1.08, 1.15, 0.98)
blob(hb, V(0, 0.05, HZ0 - 0.05), 0.125, 1.05, 1.1, 1.1)                                          # the back of the skull, down to the nape
for s in (1, -1):
    tube(hb, V(0.118 * s, -0.08, HZ0 + 0.082), V(0.07 * s, -0.285, HZ0 + 0.042), 0.05, 0.034, 5)   # brows
    blob(hb, V(0.095 * s, -0.12, HZ0 - 0.05), 0.072)                                              # the jaw's hinge
    blob(hb, V(0.043 * s, -0.515, HZ0 + 0.026), 0.037)                                            # nostrils
for i in range(8):
    t = i / 7; blob(hb, V(0, -0.18 - 0.33 * t, HZ0 + 0.004 - 0.075 * math.sin(math.pi * t * 0.62) + 0.045 * t * t), 0.106 - 0.04 * t, 1.12, 1.0, 0.74)
jb, jbo = family('Jaw', 0.013)
for i in range(8):
    t = i / 7; blob(jb, V(0, -0.06 - 0.415 * t, HZ0 - 0.14 - 0.005 * t), 0.112 - 0.05 * t, 1.12, 1.0, 0.78)
blob(jb, V(0, -0.01, HZ0 - 0.2), 0.115, 1.02, 1.0, 1.1); blob(jb, V(0, -0.02, HZ0 - 0.3), 0.105, 1.05, 0.9, 1.0)  # the throat
mo, moo = family('Mouth', 0.014)
for i in range(5):
    t = i / 4; blob(mo, V(0, -0.15 - 0.22 * t, HZ0 - 0.08 - 0.03 * t), 0.062 - 0.02 * t, 1.2, 1.0, 0.6)
bpy.context.view_layer.update()
def skin(o, name, voxel, target, region):
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); ob = bpy.data.objects.new(name, me); scene.collection.objects.link(ob)
    bpy.data.objects.remove(o); bpy.context.view_layer.objects.active = ob
    m = ob.modifiers.new('R', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = voxel; bpy.ops.object.modifier_apply(modifier=m.name)
    m = ob.modifiers.new('S', 'SMOOTH'); m.factor = 0.5; m.iterations = 4; bpy.ops.object.modifier_apply(modifier=m.name)
    n = sum(len(p.vertices) - 2 for p in ob.data.polygons)
    m = ob.modifiers.new('D', 'DECIMATE'); m.ratio = target / n; bpy.ops.object.modifier_apply(modifier=m.name)
    me = ob.data
    for p in me.polygons: p.use_smooth = True
    par = me.uv_layers.new(name='par'); reg = me.uv_layers.new(name='reg')
    for d in par.data: d.uv = (0.5, 0.5)
    for d in reg.data: d.uv = (region / 16 + 1 / 32, 0)
    me.materials.clear()
    return ob
body = skin(mbo, 'Body', 0.016, 2700, dk.R_TRUNK)
head = skin(hbo, 'Head', 0.01, 620, dk.R_HEAD); jaw = skin(jbo, 'Jaw', 0.01, 200, dk.R_JAW); mouth = skin(moo, 'Mouth', 0.012, 90, dk.R_MOUTH)
# weights: bone heat for the body, the head's pieces on the head
DEFORM = {'hips', 'spine', 'chest', 'head', 'barrel'} | {f'{b}.{s}' for b in ('upperarm', 'lowerarm', 'wrist', 'hand') for s in 'lr'} \
    | {f'leg_{k}_{i}' for k in LEGS for i in range(3)} | {f'tail_{i}' for i in range(4)}
was = {b.name: b.use_deform for b in rig.data.bones}
for b in rig.data.bones: b.use_deform = b.name in DEFORM
bpy.ops.object.select_all(action='DESELECT')
body.select_set(True); rig.select_set(True); bpy.context.view_layer.objects.active = rig
bpy.ops.object.parent_set(type='ARMATURE_AUTO')
for b in rig.data.bones: b.use_deform = was[b.name]
if not any(v.groups for v in body.data.vertices): raise SystemExit('bone heat failed')
bpy.context.view_layer.objects.active = body
bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL', limit=4)
bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
for m in list(body.modifiers): body.modifiers.remove(m)
body.parent = None
for o in (head, jaw, mouth): o.vertex_groups.new(name='head').add(list(range(len(o.data.vertices))), 1.0, 'REPLACE')
from mathutils.bvhtree import BVHTree
bm0 = bmesh.new(); bm0.from_mesh(body.data); bvh = BVHTree.FromBMesh(bm0)
hm0 = bmesh.new(); hm0.from_mesh(head.data); hbvh = BVHTree.FromBMesh(hm0)
def cast(o, d, tree=None):
    h = (tree or bvh).ray_cast(V(*o), V(*d).normalized()); return h[0]

# ---- 3. Horns, spines, claws, teeth and the gear -----------------------------------------------------------------------
_mn = dk.mirror_name
dk.mirror_name = lambda b: _mn(b).replace('_fl_', '_fr_').replace('_hl_', '_hr_')
segs = dk.bone_segs(rig)
MEMB, BONE, BANNER, BAND, SPAR = 12, 13, 10, 5, 1   # (the general's own regions, painted below)
PLATE, HOOD, WRAP, GEM = dk.R_MEMBRANE, dk.R_CLUB, dk.R_SPAR, dk.R_STEEL
parts = []   # (Part, mirrored too?)
def part(name, both=False, smooth=True):
    p = Part(name, smooth=smooth); parts.append((p, both)); return p
def fix(p, w, start=0):
    for i in range(start, len(p.fixed)): p.fixed[i] = w
def sheet(p, fn, nu, nv, th, region, bones, fixed=None):
    """A thick curved plate: fn(u, v) -> its outer face; par = (u, v), so the paint can rim it in gold."""
    P_ = [[fn(i / nu, j / nv) for j in range(nv + 1)] for i in range(nu + 1)]
    def nrm(i, j):
        a = P_[min(i + 1, nu)][j] - P_[max(i - 1, 0)][j]; b_ = P_[i][min(j + 1, nv)] - P_[i][max(j - 1, 0)]
        n = a.cross(b_); return n.normalized() if n.length > 1e-9 else V(0, 0, 1)
    c = sum((P_[i][j] for i in range(nu + 1) for j in range(nv + 1)), V(0, 0, 0)) / ((nu + 1) * (nv + 1))
    verts, idx = [], {}
    for lay in (0, 1):
        for i in range(nu + 1):
            for j in range(nv + 1):
                idx[lay, i, j] = len(verts); verts.append(P_[i][j] - nrm(i, j) * (th * lay))
    faces, par = [], []
    uv = lambda i, j: (i / nu, j / nv)
    for i in range(nu):
        for j in range(nv):
            q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            faces.append(tuple(idx[0, *a] for a in q)); par.append([uv(*a) for a in q])
            faces.append(tuple(idx[1, *a] for a in reversed(q))); par.append([uv(*a) for a in reversed(q)])
    edge = [(i, 0) for i in range(nu)] + [(nu, j) for j in range(nv)] + [(i, nv) for i in range(nu, 0, -1)] + [(0, j) for j in range(nv, 0, -1)]
    for a, b_ in zip(edge, edge[1:] + edge[:1]):
        faces.append((idx[0, *b_], idx[0, *a], idx[1, *a], idx[1, *b_])); par.append([uv(*b_), uv(*a), uv(*a), uv(*b_)])
    p.add(verts, faces, par, region, bones, fixed=fixed)
def ringband(p, c, axis, up, rx, rz, w, th, region, bones, sides=12, flare=0.0, fixed=None):
    """A band round a limb or waist."""
    axis = axis.normalized(); a_ = axis.cross(up).normalized(); b_ = a_.cross(axis).normalized()
    def fn(u, v):
        an = TAU * v; k = 1 + flare * (u - 0.5)
        return c + axis * (w * (u - 0.5)) + (a_ * math.sin(an) * rx + b_ * math.cos(an) * rz) * k * (1 + th * math.sin(math.pi * u))
    st = len(p.verts); sheet(p, fn, 2, sides, 0.02, region, bones, fixed)
HD = {'head': 1.0}
# the spines, nape to tail's tip: thin and swept back (long ones on the caster and the scalebane)
sp = part('Spines', smooth=False)
long_ = 1.0 if SPAWN else 1.2
if GUARD:      # long and thin, close set, standing up off a frill
    for i in range(9):
        z = 2.0 - 0.085 * i; h = cast((0, 0.9, z), (0, -1, 0)); L = 0.3 - 0.018 * i
        if h: cone(sp, h - V(0, 0.03, 0), h + V(0, L, 0.05 + 0.1 * (i % 2)), 0.035, ['chest', 'spine', 'hips'], region=dk.R_SPIKE, sides=4, n=4, flat=0.4, bend=(0, 0, 0.03))
    for i in range(26):
        y = 1.2 + 0.056 * i; h = cast((0, y, 2.0), (0, 0, -1)); L = 0.26 - 0.006 * i
        if h: cone(sp, h - V(0, 0, 0.03), h + V(0, L * 0.7, L * (0.75 + 0.2 * (i % 2))), 0.032, ['barrel', 'tail_0', 'tail_1', 'tail_2', 'tail_3'], region=dk.R_SPIKE, sides=4, n=4, flat=0.4, bend=(0, -0.02, 0.02))
for i, z in enumerate((1.86, 1.72, 1.57, 1.42, 1.27) if not GUARD else ()):
    h = cast((0, 0.8, z), (0, -1, 0))
    if h: cone(sp, h - V(0, 0.02, 0), h + V(0, 0.16, 0.1) * long_, 0.042, ['chest', 'spine', 'hips'], region=dk.R_SPIKE, sides=4, n=3, flat=0.4)
for i in range(15 if not GUARD else 0):
    y = 0.42 + i * 0.145
    h = cast((0, y, 2.0), (0, 0, -1))
    if h is None: continue
    s_ = (0.19 if y < 1.9 else 0.19 - (y - 1.9) * 0.12) * long_
    cone(sp, h - V(0, 0, 0.02), h + V(0, s_ * 0.75, s_ * 0.85), 0.04, ['barrel', 'tail_0', 'tail_1', 'tail_2', 'tail_3'], region=dk.R_SPIKE, sides=4, n=3, flat=0.4)
# claws and teeth
cl = part('Claws', both=True)
for k in ('fl', 'hl'):
    f = LEGS[k][2]
    for dx in (-0.085, 0, 0.085):
        r = f + V(dx * 1.2, -0.23, -0.09)
        cone(cl, r, r + V(dx * 0.35, -0.13, -0.055), 0.036, [f'leg_{k}_2'], sides=6, n=4, bend=(0, 0, 0.03))
for y in (-0.055, 0.0, 0.055):
    r = V(0.955, y * 1.35, AZ - 0.03); cone(cl, r, r + V(0.1, y * 0.4, -0.055), 0.024, ['hand.l'], sides=5, n=3, bend=(0, 0, 0.02))
r = V(0.845, -0.135, AZ - 0.028); cone(cl, r, r + V(0.03, -0.09, -0.04), 0.022, ['hand.l'], sides=5, n=3)
tt = part('Teeth', both=True)
for y, L in ((-0.47, 0.035), (-0.4, 0.045), (-0.33, 0.04), (-0.26, 0.035)):
    h = 0.05 + (0.49 + y) * 0.17
    cone(tt, (h, y, HZ0 - 0.075), (h + 0.004, y - 0.004, HZ0 - 0.085 - L), 0.012, ['head'], region=dk.R_TOOTH, sides=4, n=3)
# the tusks: up out of the lower jaw's end, past the nose, a long pair and a shorter one behind
for y, x_, L in ((-0.452, 0.064, 0.185), (-0.39, 0.078, 0.12)) if not GUARD else ():
    cone(tt, (x_, y, HZ0 - 0.12), (x_ + 0.036, y - 0.012, HZ0 - 0.12 + L), 0.022, ['head'], region=dk.R_TOOTH, sides=5, n=3)
hn = part('Horns', both=True)
if OVER:      # a pale pair curving out and up at the tips, a small one before
    cone(hn, (0.08, -0.04, HZ0 + 0.09), (0.36, 0.02, HZ0 + 0.27), 0.062, ['head'], sides=7, n=8, bend=(0.06, 0, -0.1)); cone(hn, (0.0, -0.13, HZ0 + 0.1), (0.0, -0.06, HZ0 + 0.26), 0.032, ['head'], sides=5, n=3); cone(hn, (0.12, 0.02, HZ0 - 0.02), (0.27, 0.12, HZ0 + 0.0), 0.034, ['head'], sides=6, n=4)
elif CAP:      # a thick pair standing up off the brow
    cone(hn, (0.09, -0.06, HZ0 + 0.08), (0.24, 0.0, HZ0 + 0.46), 0.08, ['head'], sides=7, n=6, bend=(0.05, 0, 0)); cone(hn, (0.0, -0.14, HZ0 + 0.1), (0.0, -0.1, HZ0 + 0.32), 0.035, ['head'], sides=5, n=3)
    cone(hn, (0.11, 0.02, HZ0 - 0.02), (0.26, 0.15, HZ0 - 0.04), 0.035, ['head'], sides=6, n=4)
elif not KIN and not GUARD:  # (the caster's are under the hood)
    cone(hn, (0.095, 0.0, HZ0 + 0.075), (0.17, 0.24, HZ0 + 0.13), 0.043, ['head'], sides=6, n=5, bend=(0.03, 0, -0.03))
    cone(hn, (0.115, 0.0, HZ0 - 0.02), (0.2, 0.17, HZ0 - 0.02), 0.03, ['head'], sides=5, n=3, bend=(0.02, 0, -0.02))
if not KIN and not GUARD:  # the crest: thin spines down the crown and nape, running on into the back's
    for y_, z_, L in ((-0.1, 0.13, 0.07), (-0.02, 0.135, 0.1), (0.07, 0.1, 0.13), (0.14, 0.03, 0.14), (0.165, -0.07, 0.14)):
        cone(sp, (0, y_, HZ0 + z_ - 0.02), (0, y_ + L * 0.95, HZ0 + z_ + L * 0.55), 0.028, ['head'], region=dk.R_SPIKE, sides=4, n=3, flat=0.4)

# -- the belt or girdle: plates round the waist with a zigzag gold hem, for all three
g = part('Girdle')
def waist(z):
    f = cast((0, -1, z), (0, 1, 0)); k_ = cast((0, 0.15, z), (0, -1, 0)); s_ = cast((1, -0.04, z), (-1, 0, 0))
    return (s_.x if s_ else 0.2), (f.y if f else -0.2)
def girdle(z0, z1, grow, n=16):
    def fn(u, v):
        an = TAU * v; zig = 0.035 * (1 if round(v * n) % 2 else -1) * (1 if u > 0.99 else 0)
        z = z0 + (z1 - z0) * u; wx, fy = waist(z); cy = -0.04; ry = abs(fy - cy)
        return V(math.sin(an) * (wx + grow), cy - math.cos(an) * (ry + grow), z + zig)
    sheet(g, fn, 2, n, 0.02, PLATE, ['hips', 'spine'])
if not OVER and not GUARD: girdle(1.3, 1.14, 0.035 if not CAP else -0.08)
fr = waist(1.23)[1] + 0.2 * CAP
if GUARD: ringband(g, V(0, -0.03, 1.33), V(0, 0, 1), V(0, 1, 0), waist(1.33)[0] + 0.03, 0.2, 0.09, 0.08, dk.R_WOOD, ['hips', 'spine'], sides=14)
elif not OVER: loft(g, [V(0, fr - 0.04, 1.23), V(0, fr - 0.085, 1.23)], [(0.06, 0.06), (0.035, 0.035)], dk.R_GOLD, ['hips'], sides=8)   # the clasp
# -- cuffs on the wrists (the general's: two broad bands, red, cream and gold, on each arm)
cf = part('Cuffs', both=True)
if GEN:
    for x0, r_, w_, b_ in ((0.46, 0.18, 0.12, 'upperarm.l'), (0.6, 0.175, 0.11, 'lowerarm.l')) if OVER else ((0.42, 0.135, 0.17, 'upperarm.l'), (0.65, 0.118, 0.17, 'lowerarm.l')):
        ringband(cf, V(x0, 0, AZ), V(1, 0, 0), V(0, 0, 1), r_, r_, w_, 0.06, BAND, [b_], sides=10, fixed={b_: 1.0})
if OVER:      # tufts of fur out of the cuffs; rope wound round the forelegs
    for x0 in (0.53, 0.66):
        for i in range(12): a = TAU * i / 12; cone(cf, V(x0 - 0.03, 0.15 * math.sin(a), AZ + 0.15 * math.cos(a)), V(x0 + 0.12, 0.2 * math.sin(a), AZ + 0.2 * math.cos(a)), 0.05, ['lowerarm.l'], region=BONE, sides=4, n=3, flat=0.6)
    for i in range(4):
        q = LEGS['fl'][1].lerp(LEGS['fl'][2], 0.25 + 0.2 * i); ringband(cf, q, V(0.12 * (-1) ** i, 0.1, 1), V(0, 1, 0), 0.172, 0.172, 0.055, 0.12, dk.R_WOOD, ['leg_fl_1'], sides=10, fixed={'leg_fl_1': 1.0})
if not GEN and not GUARD: ringband(cf, V(0.68, 0, AZ), V(1, 0, 0), V(0, 0, 1), 0.078, 0.078, 0.16 if not KIN else 0.13, 0.05, PLATE if not KIN else WRAP, ['lowerarm.l'], sides=10, flare=-0.35, fixed={'lowerarm.l': 1.0})

def shoulder(p, c, R_, tilt, spread, bones, region=PLATE, fixed=None):
    """One shell of a shoulder plate: a quarter dome over the shoulder, its hem outward and down."""
    def fn(u, v):
        el = math.radians(82 - spread * u); az = math.radians(-105 + 210 * v)
        q = V(math.cos(el) * math.cos(az) * 1.1, math.cos(el) * math.sin(az), math.sin(el))
        q = Matrix.Rotation(math.radians(tilt), 3, 'Y') @ q
        return c + q * R_
    sheet(p, fn, 3, 8, 0.025, region, bones, fixed)
UA = {'upperarm.l': 0.6, 'chest': 0.4}
if SPAWN or BANE:
    sh = part('Shoulders', both=True)
    big = 1.0 if SPAWN else 1.22
    shoulder(sh, V(0.24, 0, AZ - 0.02), 0.215 * big, 25, 75, None, fixed={'upperarm.l': 0.8, 'chest': 0.2})
    shoulder(sh, V(0.21, 0, AZ + 0.04), 0.2 * big, 5, 62, None, fixed=UA)
    hs = part('ShoulderHorns', both=True)
    if SPAWN:
        cone(hs, (0.3, 0.0, AZ + 0.19), (0.42, 0.04, AZ + 0.4), 0.05, ['upperarm.l'], sides=6, n=4, bend=(0.04, 0, 0))
    else:
        cone(hs, (0.34, 0.0, AZ + 0.2), (0.46, 0.0, AZ + 0.56), 0.07, ['upperarm.l'], sides=6, n=6, bend=(0.1, 0, 0))
        cone(hs, (0.42, 0.03, AZ + 0.1), (0.66, 0.06, AZ + 0.3), 0.055, ['upperarm.l'], sides=6, n=5, bend=(0.05, 0, -0.05))
    hs.fixed = [UA for _ in hs.fixed]
    # the collar: a gorget round the neck's root
    co = part('Collar')
    def fn(u, v):
        an = math.radians(-150 + 300 * v); r_ = 0.17 + 0.1 * u
        return V(math.sin(an) * r_ * 1.1, 0.0 - math.cos(an) * r_ * 0.92, 1.86 - 0.1 * u - 0.03 * math.cos(an) * u)
    sheet(co, fn, 2, 12, 0.02, PLATE, ['chest'], {'chest': 1.0})
if KIN:
    # the hood: a cowl over the skull and down the neck to the shoulders, open to the snout, its rim banded in gold
    ho = part('Hood')
    # u: from the rim (0) back over the crown, down the nape and out onto the shoulders (1); v: round it, cheek to cheek
    # each step: (how far back, the centre's height, half-width, half-height, how far the ring tips over onto its back)
    ST = [(-0.235, HZ0 - 0.005, 0.165, 0.165, 0), (-0.13, HZ0 - 0.0, 0.205, 0.185, 8), (-0.02, HZ0 - 0.02, 0.215, 0.19, 28), (0.03, HZ0 - 0.1, 0.21, 0.17, 58), (0.03, HZ0 - 0.2, 0.22, 0.19, 78), (0.02, HZ0 - 0.29, 0.32, 0.25, 88), (0.02, HZ0 - 0.36, 0.38, 0.29, 90)]
    def fn(u, v):
        k = u * (len(ST) - 1); i = min(len(ST) - 2, int(k)); f = k - i; a_, b_ = ST[i], ST[i + 1]
        yb, zc, rx, rz, tip = (a_[n] + (b_[n] - a_[n]) * f for n in range(5))
        an = math.radians((-128 + 256 * v) * (1 + 0.12 * u)); q = V(math.sin(an) * rx, 0, math.cos(an) * rz)
        q = Matrix.Rotation(math.radians(-tip), 3, 'X') @ q
        return V(0, yb, zc) + q + V(0, 0, 0.05 * math.exp(-((u - 0.22) / 0.15) ** 2) * max(0, math.cos(an)) ** 2)
    sheet(ho, fn, 9, 14, 0.022, HOOD, ['head', 'chest'])
    for i in range(len(ho.fixed)):
        w = float(ss(1.86, 2.0, ho.verts[i].z)); ho.fixed[i] = {'head': w, 'chest': 1 - w} if 0 < w < 1 else ({'head': 1.0} if w >= 1 else {'chest': 1.0})
    # sleeves, puffed at the shoulder, banded at the elbow
    sl = part('Sleeves', both=True)
    loft(sl, [(0.2, 0, AZ), (0.28, 0, AZ), (0.38, 0, AZ), (0.47, 0, AZ), (0.56, 0, AZ), (0.59, 0, AZ)], [0.115, 0.13, 0.115, 0.1, 0.115, 0.1], WRAP, ['upperarm.l', 'lowerarm.l'], sides=10)
    ringband(sl, V(0.585, 0, AZ), V(1, 0, 0), V(0, 0, 1), 0.112, 0.112, 0.05, 0.05, dk.R_GOLD, ['lowerarm.l'], sides=10)
    # the spines off the shoulders
    ss_ = part('ShoulderSpines', both=True, smooth=False)
    for i, (x, y, L) in enumerate(((0.16, 0.08, 0.3), (0.22, 0.06, 0.36), (0.28, 0.04, 0.32), (0.32, 0.0, 0.24))):
        cone(ss_, (x, y, AZ + 0.07), (x + 0.12 + 0.05 * i, y + 0.16, AZ + 0.07 + L), 0.032, ['chest'], region=dk.R_SPIKE, sides=5, n=4, bend=(-0.03, 0, 0))
    ss_.fixed = [{'chest': 0.6, 'upperarm.l': 0.4} for _ in ss_.fixed]
if GUARD:
    stud = part('Studs', both=True)
    def spike_(c, d, r_, w): st = len(stud.verts); cone(stud, V(*c), V(*c) + V(*d), r_, [next(iter(w))], region=dk.R_GOLD, sides=6, n=2); fix(stud, w, st)
    # the cowl: steel plates over the skull, pointed at the brow, its cheeks coming forward and down to points, a dark raised rim, open at the throat
    ho = part('Cowl', smooth=False)
    ST = [(-0.2, HZ0 + 0.0, 0.18, 0.2, 0), (-0.1, HZ0 + 0.0, 0.215, 0.235, 4), (0.03, HZ0 - 0.0, 0.225, 0.235, 14), (0.15, HZ0 - 0.05, 0.19, 0.2, 36), (0.2, HZ0 - 0.12, 0.13, 0.14, 60)]
    def fn(u, v):
        k = u * (len(ST) - 1); i = min(len(ST) - 2, int(k)); f = k - i; a_, b_ = ST[i], ST[i + 1]; yb, zc, rx, rz, tip = (a_[n] + (b_[n] - a_[n]) * f for n in range(5))
        an = math.radians(-138 + 276 * v); q = Matrix.Rotation(math.radians(-tip), 3, 'X') @ V(math.sin(an) * rx, 0, math.cos(an) * rz * (1 + 0.12 * max(0, math.cos(an)) ** 6)); fw = (1 - u) ** 2
        return V(0, yb - 0.2 * fw * max(0, math.cos(an)) ** 5 - 0.1 * fw * max(0, -math.cos(an)), zc - 0.11 * fw * max(0, math.cos(an)) ** 8 - 0.1 * fw * max(0, -math.cos(an)) ** 1.5) + q
    sheet(ho, fn, 6, 16, 0.03, PLATE, ['head'], HD)
    def fn(u, v): an = math.radians(-128 + 256 * v); r_ = 1 + 0.16 * u; return V(math.sin(an) * 0.225 * r_, 0.06 + 0.05 * u, HZ0 + 0.0 + math.cos(an) * 0.24 * r_)
    sheet(ho, fn, 1, 16, 0.05, HOOD, ['head'], HD)
    st = len(stud.verts); cone(stud, V(0, -0.29, HZ0 + 0.17), V(0, -0.38, HZ0 + 0.23), 0.045, ['head'], region=dk.R_GOLD, sides=6, n=2); fix(stud, HD, st)
    spike_((0.16, -0.27, HZ0 - 0.16), (0.05, -0.03, 0.01), 0.032, HD)
    # the breast: crossed bands of pale cloth and plate; a yellow stone on it
    ap = part('Apron')
    def fn(u, v):
        x_ = (v - 0.5) * 2; z_ = 1.86 - 0.5 * u; w = 0.23 - 0.06 * u; h = cast((x_ * w, -1, z_), (0, 1, 0)); return V(x_ * w, (h.y if h else -0.12) - 0.035, z_)
    sheet(ap, fn, 5, 6, 0.02, WRAP, None, {'chest': 0.6, 'spine': 0.4})
    loft(ap, [V(0, -0.22, 1.72), V(0, -0.3, 1.72)], [(0.035, 0.07), (0.015, 0.035)], dk.R_GOLD, ['chest'], sides=6)
    # the apron: a rolled top at the waist, then a long shield of engraved plate down between the forelegs
    loft(ap, [V(-0.24, -0.1, 1.36), V(-0.16, -0.27, 1.37), V(0, -0.33, 1.37), V(0.16, -0.27, 1.37), V(0.24, -0.1, 1.36)], [0.04, 0.062, 0.07, 0.062, 0.04], HOOD, ['hips'], sides=7)
    def fn(u, v):
        x_ = (v - 0.5) * 2; w = 0.2 + 0.07 * math.sin(math.pi * min(1, u * 1.05)); w *= 1 if u < 0.74 else 1 - ((u - 0.74) / 0.26) * 0.62
        return V(x_ * w, -0.34 - 0.1 * math.sin(math.pi * min(1, u * 1.2)) + 0.13 * x_ * x_, 1.34 - 0.92 * u - 0.05 * (1 - abs(x_)) * ss(0.9, 1, u))
    sheet(ap, fn, 8, 8, 0.035, PLATE, None, {'barrel': 0.6, 'hips': 0.4})
    # the shoulders: two shells lapped down the arm, and a tall blade of dark plate standing up outside them
    sh = part('Shoulders', both=True, smooth=False)
    shoulder(sh, V(0.24, 0, AZ - 0.02), 0.22, 25, 75, None, fixed={'upperarm.l': 0.8, 'chest': 0.2}); shoulder(sh, V(0.2, 0, AZ + 0.04), 0.21, 5, 62, None, fixed=UA)
    def fn(u, v): hw = (0.16, 0.2, 0.22, 0.2, 0.1)[round(u * 4)]; x_ = (v - 0.5) * 2; return V(0.32 + 0.1 * u ** 1.4 + 0.03 * x_ * x_ - 0.05 * x_ * x_ * (1 - u), 0.02 + x_ * hw, AZ + 0.04 + 0.6 * u - 0.07 * (1 - abs(x_)) * 0 - 0.05 * abs(x_) * ss(0.7, 1, u))
    sheet(sh, fn, 4, 6, 0.045, HOOD, None, UA); spike_((0.27, 0.0, AZ + 0.23), (-0.02, -0.03, 0.12), 0.05, UA)
    # the arms: an elbow's plate, a flared gauntlet with a gold boss on its back
    for x0, w, r_, fl_, b_ in ((0.47, 0.15, 0.13, 0.35, 'upperarm.l'), (0.63, 0.12, 0.115, -0.5, 'lowerarm.l'), (0.77, 0.15, 0.125, -0.35, 'lowerarm.l')): ringband(cf, V(x0, 0, AZ), V(1, 0, 0), V(0, 0, 1), r_, r_, w, 0.05, PLATE, [b_], sides=8, flare=fl_, fixed={b_: 1.0})
    spike_((0.77, 0.0, AZ + 0.115), (0.0, 0.0, 0.075), 0.055, {'lowerarm.l': 1.0})
    # the haunches: a grey shell each side with a gold spike, two dark blades swept back over the rump
    lp = part('LegPlates', both=True, smooth=False); HW = {'leg_hl_0': 0.4, 'barrel': 0.6}; t = LEGS['hl'][0]
    def fn(u, v): a1 = math.radians(80 - 104 * u); x_ = (v - 0.5) * 2; a2 = math.radians(74 * x_) * (0.6 + 0.4 * math.sin(math.pi * min(1, 0.2 + u))); return t + V(-0.02, 0.04, 0.02) + V((0.12 + 0.88 * math.cos(a1)) * math.cos(a2) * 0.3, math.sin(a2) * 0.4, math.sin(a1) * 0.3 + 0.16 * abs(x_) ** 1.5 * u)
    sheet(lp, fn, 6, 10, 0.03, PLATE, None, HW)
    for y0, L, wd_, z0 in ((-0.34, 0.56, 0.17, 0.27), (0.0, 0.5, 0.16, 0.26)):
        def fn(u, v, y0=y0, L=L, wd_=wd_, z0=z0): x_ = (v - 0.5) * 2; w = wd_ * (0.55 + 0.45 * min(1, u * 2.5)) * (1 if u < 0.5 else 1 - ((u - 0.5) / 0.5) * 0.92); return t + V(0.0 + x_ * w + 0.09 * u, y0 + L * u, z0 + 0.24 * u - 0.09 * x_ * x_ - 0.05 * max(0, x_))
        sheet(lp, fn, 5, 4, 0.045, HOOD, None, HW)
    spike_(t + V(0.27, 0.0, 0.13), (0.15, 0.02, 0.1), 0.075, HW)
    # the knees: a cupped plate and a gold boss on each foreleg, brown wrappings above and below; the hind legs wrapped at the hock
    kn, ft = LEGS['fl'][1], LEGS['fl'][2]; FW = {'leg_fl_1': 1.0}
    def fn(u, v): c_ = kn.lerp(ft, -0.12 + 0.72 * u); an = math.radians(-100 + 200 * v); r2 = 0.15 - 0.025 * u + 0.03 * abs(u - 0.45); return c_ + V(math.sin(an) * r2, -math.cos(an) * r2 * 1.1, 0.05 * math.cos(an) * (1 - 2 * u))
    sheet(lp, fn, 4, 6, 0.03, PLATE, None, FW); spike_(kn + V(0.02, -0.13, -0.09), (0.0, -0.07, 0.0), 0.055, FW)
    for k, b_, a0 in (('fl', 1, 0.72), ('fl', 1, 0.86), ('hl', 1, 0.12), ('hl', 1, 0.27), ('hl', 1, 0.42)): ringband(cf, LEGS[k][b_].lerp(LEGS[k][b_ + 1], a0), (LEGS[k][b_ + 1] - LEGS[k][b_]), V(0, 1, 0), 0.115 if k == 'fl' else 0.135, 0.115 if k == 'fl' else 0.135, 0.07, 0.1, dk.R_WOOD, [f'leg_{k}_1'], sides=9, fixed={f'leg_{k}_1': 1.0})
if BANE:
    # the helm: a dome over the skull with cheek plates, a halo of plate behind it and a fan of spines round that
    he = part('Helm')
    def fn(u, v):
        an = math.radians(-115 + 230 * v)
        return V(math.sin(an) * (0.19 + 0.02 * u), -0.25 + 0.36 * u + 0.05 * (1 - math.cos(an)) * (1 - u), HZ0 + 0.01 + math.cos(an) * (0.175 + 0.035 * math.sin(math.pi * u * 0.6)))
    sheet(he, fn, 4, 10, 0.025, PLATE, ['head'], HD)
    def fn(u, v):
        an = math.radians(-108 + 216 * v); r_ = 0.05 + 0.27 * u
        return V(math.sin(an) * r_ * 0.95, 0.05 + 0.08 * u, HZ0 + 0.06 + math.cos(an) * r_ * 1.12)
    sheet(he, fn, 2, 14, 0.03, PLATE, ['head'], HD)
    fan = part('Fan', smooth=False)
    for i in range(11):
        an = math.radians(-90 + 18 * i); L = 0.2 + 0.12 * math.cos(an)
        r0, r1 = 0.29, 0.29 + L
        cone(fan, (math.sin(an) * r0 * 0.95, 0.12, HZ0 + 0.06 + math.cos(an) * r0 * 1.12), (math.sin(an) * r1 * 0.95, 0.24, HZ0 + 0.06 + math.cos(an) * r1 * 1.12), 0.024,
             ['head'], region=dk.R_SPIKE, sides=4, n=3)
    fan.fixed = [HD for _ in fan.fixed]
    # the breastplate, and the apron of plate from the girdle down between the forelegs
    ap = part('Apron')
    def fn(u, v):
        x = (v - 0.5) * 2; z = 1.72 - 0.38 * u; w = 0.2 - 0.04 * u
        h = cast((x * w, -1, z), (0, 1, 0)); y = h.y if h else -0.12
        return V(x * w, y - 0.03, z)
    sheet(ap, fn, 4, 6, 0.02, PLATE, ['chest', 'spine'])
    def fn(u, v):
        x = (v - 0.5) * 2; w = 0.2 + 0.05 * math.sin(math.pi * min(1, u * 1.1)); w *= (1 if u < 0.7 else 1 - ((u - 0.7) / 0.3) ** 2 * 0.75)
        return V(x * w, -0.32 - 0.06 * math.sin(math.pi * u) + 0.1 * x * x, 1.2 - 0.72 * u)
    sheet(ap, fn, 6, 6, 0.03, PLATE, ['barrel'], {'barrel': 0.7, 'hips': 0.3})
    loft(ap, [V(0, -0.38, 0.88), V(0, -0.43, 0.88)], [(0.07, 0.09), (0.03, 0.04)], dk.R_GOLD, ['barrel'], sides=8)
    # plates on the shoulders of the forelegs and the haunches, each with a horn, and greaves
    lp = part('LegPlates', both=True); lh = part('LegHorns', both=True)
    for k, r_, dz in (('fl', 0.245, 0.0), ('hl', 0.31, 0.0)):
        t = LEGS[k][0]
        def fn(u, v, t=t, r_=r_):
            a1 = math.radians(62 - 118 * u); a2 = math.radians(-58 + 116 * v)
            return t + V(0.03, 0.0, -0.05) + V(math.cos(a1) * math.cos(a2) * r_ * 0.95, math.sin(a2) * r_ * (1.0 - 0.3 * u), math.sin(a1) * r_ * 1.2)
        sheet(lp, fn, 4, 6, 0.025, PLATE, None, {f'leg_{k}_0': 0.7, 'barrel': 0.3})
        st = len(lh.verts); c = t + V(r_ * 0.8, 0.02, 0.09)
        cone(lh, c, c + V(0.18, 0.05, 0.22), 0.055, ['barrel'], sides=6, n=5, bend=(0.06, 0, -0.03)); fix(lh, {f'leg_{k}_0': 0.7, 'barrel': 0.3}, st)
        kn, ft = LEGS[k][1], LEGS[k][2]
        def fn(u, v, kn=kn, ft=ft):
            c_ = kn.lerp(ft, -0.25 + 1.1 * u); an = math.radians(-105 + 210 * v); r2 = 0.142 - 0.014 * u + 0.02 * abs(u - 0.5)
            return c_ + V(math.sin(an) * r2, -math.cos(an) * r2 * 1.1, 0.05 * math.cos(an) * (1 - u))
        sheet(lp, fn, 3, 6, 0.02, PLATE, None, {f'leg_{k}_1': 1.0})

if GEN:
    mem = part('Membrane', both=True); spar = part('Spars', both=True)
    dk.wing(mem, spar, WING, None, grid=(6, 4), sag=0.3, spar_r=(0.055, 0.026))
    mem.reg = [[(MEMB / 16 + 1 / 32, 0.0)] * len(f) for f in mem.faces]; spar.reg = [[(SPAR / 16 + 1 / 32 if r[0][0] * 16 // 1 == dk.R_SPAR else r[0][0], 0.0)] * len(r) for r in spar.reg]
if GEN and not CAP:
    # the banner: a pole on his back, a tattered cloth hung from its crossbar, a horned skull on the top
    bn = part('Banner'); FX = {'chest': 1.0}; T0, T1, YB = 1.5, 3.12, 0.24
    loft(bn, [V(0, YB, T0), V(0, YB + 0.02, T1)], [0.032, 0.028], dk.R_WOOD, None, sides=6, up=(0, 1, 0))
    loft(bn, [V(-0.36, YB, T1 - 0.1), V(0, YB, T1 - 0.05), V(0.36, YB, T1 - 0.1)], [0.026, 0.032, 0.026], BONE, None, sides=6)
    def fn(u, v):
        x = (v - 0.5) * 2; tat = (0.0, 0.16, 0.05, 0.2, 0.0, 0.14, 0.07, 0.19, 0.02)[int(round(v * 8))] if u > 0.99 else 0
        return V(x * (0.32 - 0.07 * u), YB - 0.05 - 0.07 * math.sin(math.pi * u) + 0.03 * math.sin(x * 5), T1 - 0.12 + 0.05 * (1 - abs(x)) * (1 - u) - 0.98 * u + tat)
    sheet(bn, fn, 5, 8, 0.03, BANNER, None)
    SK = V(0, YB - 0.05, T1 + 0.02)
    loft(bn, [SK + V(0, 0.12, 0.04), SK + V(0, 0.06, 0.06), SK + V(0, -0.05, 0.05), SK + V(0, -0.14, -0.02), SK + V(0, -0.26, -0.07), SK + V(0, -0.3, -0.08)],
         [0, (0.12, 0.11), (0.14, 0.12), (0.095, 0.085), (0.06, 0.05), 0], BONE, None, sides=8)
    for s in (1, -1):
        cone(bn, SK + V(0.1 * s, 0, 0.08), SK + V(0.34 * s, 0.02, 0.3), 0.045, None, region=BONE, sides=6, n=5, bend=(0.1 * s, 0, -0.08))
        cone(bn, SK + V(0.05 * s, 0.0, 0.13), SK + V(0.1 * s, 0.04, 0.34), 0.032, None, region=BONE, sides=5, n=4)
        loft(bn, [SK + V(0.062 * s, -0.09, 0.05), SK + V(0.066 * s, -0.135, 0.045)], [0.04, 0.03], dk.R_MOUTH, None, sides=6)
    bn.fixed = [FX for _ in bn.verts]
    # his beard
    bd = part('Beard', smooth=False)
    for x, L in ((-0.045, 0.2), (0.0, 0.3), (0.045, 0.2)): cone(bd, (x, -0.38, HZ0 - 0.17), (x * 1.5, -0.4, HZ0 - 0.2 - L), 0.036, ['head'], region=BONE, sides=5, n=4, bend=(0, -0.04, 0))
    bd.fixed = [HD for _ in bd.verts]

# -- the weapon, in the frame of the right hand's slot (its +Y ahead along the haft)
def hl(x, y, z): return hand_mw @ V(x, y, z)
R3 = hand_mw.to_3x3(); SZ = (R3 @ V(0, 0, 1)).normalized()
wp = part('Weapon', smooth=False)
if GEN and not CAP:  # a huge cleaver, its back notched
    loft(wp, [hl(0, -0.2, 0), hl(0, 0.17, 0)], [0.036, 0.036], dk.R_WOOD, ['hand.r'], sides=6, up=SZ)
    loft(wp, [hl(0, -0.26, 0), hl(0, -0.19, 0)], [0.055, 0.045], dk.R_GOLD, ['hand.r'], sides=6, up=SZ)
    loft(wp, [hl(0, 0.15, 0), hl(0, 0.22, 0)], [(0.06, 0.13), (0.06, 0.12)], dk.R_GOLD, ['hand.r'], sides=6, up=SZ)
    ys = [0.2, 0.4, 0.62, 0.66, 0.95, 1.2, 1.42]; wd = [0.08, 0.11, 0.15, 0.13, 0.175, 0.15, 0.0]; off = [0, -0.02, -0.03, -0.045, -0.03, 0.04, 0.2]
    loft(wp, [hl(0, y, o) for y, o in zip(ys, off)], [((0.024 if w else 0), w) for w in wd], GEM, ['hand.r'], sides=6, up=SZ)
elif OVER or GUARD: pass
elif SPAWN or CAP:  # a broad scimitar
    loft(wp, [hl(0, -0.13, 0), hl(0, 0.13, 0)], [0.027, 0.027], dk.R_WOOD, ['hand.r'], sides=6, up=SZ)
    loft(wp, [hl(0, -0.17, 0), hl(0, -0.12, 0)], [0.04, 0.03], dk.R_GOLD, ['hand.r'], sides=6, up=SZ)
    loft(wp, [hl(0, 0.12, 0), hl(0, 0.17, 0)], [(0.045, 0.11), (0.045, 0.1)], dk.R_GOLD, ['hand.r'], sides=6, up=SZ)
    ys = [0.16, 0.35, 0.55, 0.75, 0.92, 1.06]; wd = [0.055, 0.07, 0.085, 0.1, 0.075, 0.0]; off = [0, -0.015, -0.01, 0.03, 0.09, 0.17]
    loft(wp, [hl(0, y, o) for y, o in zip(ys, off)], [((0.016 if w else 0), w) for w in wd], GEM, ['hand.r'], sides=6, up=SZ)
elif KIN:  # a staff, a green gem held in gold claws
    loft(wp, [hl(0, -0.8, 0), hl(0, 0.1, 0), hl(0, 0.95, 0)], [0.026, 0.032, 0.036], dk.R_WOOD, ['hand.r'], sides=6, up=SZ)
    for a, b_, r_ in ((-0.84, -0.76, 0.042), (0.88, 1.0, 0.055)): loft(wp, [hl(0, a, 0), hl(0, b_, 0)], [r_, r_ * 1.15], dk.R_GOLD, ['hand.r'], sides=6, up=SZ)
    for a in (0, 120, 240):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        cone(wp, hl(0.05 * ca, 0.98, 0.05 * sa), hl(0.05 * ca, 1.3, 0.05 * sa), 0.03, ['hand.r'], region=dk.R_GOLD, sides=5, n=5, bend=R3 @ V(0.085 * ca, 0, 0.085 * sa))
else:      # a long glaive
    loft(wp, [hl(0, -0.85, 0), hl(0, 0.2, 0), hl(0, 1.0, 0)], [0.032, 0.032, 0.032], dk.R_WOOD, ['hand.r'], sides=6, up=SZ)
    loft(wp, [hl(0, 0.94, 0), hl(0, 1.03, 0), hl(0, 1.08, 0)], [0.055, 0.07, 0.05], dk.R_GOLD, ['hand.r'], sides=6, up=SZ)
    cone(wp, hl(0, -0.83, 0), hl(0, -1.0, 0), 0.04, ['hand.r'], region=dk.R_GOLD, sides=6, n=2)
    ys = [1.04, 1.15, 1.35, 1.52, 1.68]; wd = [0.06, 0.12, 0.13, 0.09, 0.0]; off = [0, 0.02, 0.03, 0.07, 0.14]
    loft(wp, [hl(0, y, o) for y, o in zip(ys, off)], [((0.018 if w else 0), w) for w in wd], GEM, ['hand.r'], sides=6, up=SZ)
    cone(wp, hl(0, 1.12, -0.05), hl(0, 1.3, -0.22), 0.045, ['hand.r'], region=GEM, sides=4, n=3, flat=0.3, up=SZ)
wp.fixed = [{'hand.r': 1.0} for _ in wp.fixed]

tmp = bpy.data.materials.new('tmp')
obs = [body, head, jaw, mouth]
for o in obs: o.data.materials.append(tmp)
for p, both in parts:
    if not p.verts: continue
    obs.append(dk.build_part(p, rig, segs, tmp, False))
    if both: obs.append(dk.build_part(p, rig, segs, tmp, True))
def tris(o): return sum(len(p.vertices) - 2 for p in o.data.polygons)
print('PARTS', {o.name: tris(o) for o in obs})
mesh = dk.join(obs, f'{NAME}_Body'); mesh.parent = rig
EY, EZ = -0.215, HZ0 + 0.016; EX = cast((1, EY, EZ), (-1, 0, 0), hbvh).x   # (on the head's own surface)
P = dict(eye=((EX - 0.004, EY, EZ), (0.016, 0.034, 0.0145), 0.4, Matrix.Rotation(-0.36, 3, 'Z') @ Matrix.Rotation(math.radians(24), 3, 'X')))
eye = dk.eyes(NAME, P, rig, dk.glow_material(NAME, (1.0, 0.85, 0.25), 1.0), segs); eye.parent = rig
glows = [eye]
if KIN:
    gem = Part('Gem', smooth=False); c = hl(0, 1.13, 0); ax = (R3 @ V(0, 1, 0)).normalized()
    loft(gem, [c - ax * 0.09, c, c + ax * 0.13], [0, 0.068, 0], dk.R_GOLD, ['hand.r'], sides=6, up=SZ); gem.fixed = [{'hand.r': 1.0} for _ in gem.fixed]
    gm = dk.glow_material(f'{NAME}_gem', (0.25, 1.0, 0.45), 1.0)
    go = dk.build_part(gem, rig, segs, gm); go.name = f'{NAME}_Gem'
    for n in ('par', 'reg'): go.data.uv_layers.remove(go.data.uv_layers[n])
    go.parent = rig; glows.append(go)

# ---- 4. Paint: baked once, each flight's palette laid on it ----------------------------------------------------------
def flight(main, light, dark, belly, belly_d, mark, plate, plate_d, cloth, cloth_d, spike, spike_d, horn=(236, 222, 184), horn_d=(84, 58, 40)):
    d = dict(main=main, light=light, dark=dark, belly=belly, belly_d=belly_d, mark=mark, plate=plate, plate_d=plate_d, cloth=cloth, cloth_d=cloth_d,
             spike=spike, spike_d=spike_d, horn=horn, horn_d=horn_d, horn_l=(255, 250, 228), tooth=(252, 246, 224), tooth_d=(200, 180, 130), mouth=(96, 16, 22),
             mem=(0, 0, 0), mem_l=(0, 0, 0), mem_d=(0, 0, 0), gold=(250, 206, 104), gold_d=(130, 82, 30), leather=(110, 66, 40), leather_d=(46, 26, 18),
             wood=(128, 82, 46), wood_d=(56, 34, 20), steel=(232, 238, 244), steel_d=(110, 120, 134))
    return {k: rgb(*v) for k, v in d.items()}
FLIGHTS = {
    'green': flight((36, 122, 70), (74, 172, 84), (12, 58, 48), (234, 224, 84), (168, 150, 42), (206, 240, 170), (112, 26, 42), (50, 10, 22), (140, 28, 44), (62, 10, 22), (226, 224, 96), (70, 120, 40)),
    'red':   flight((186, 34, 26), (230, 78, 40), (92, 12, 14), (252, 176, 84), (196, 104, 40), (255, 214, 130), (36, 62, 104), (14, 26, 50), (44, 84, 140), (16, 34, 66), (120, 30, 30), (50, 10, 12)),
    'blue':  flight((38, 108, 190), (86, 160, 226), (14, 44, 108), (240, 240, 232), (170, 176, 186), (214, 238, 255), (176, 62, 30), (84, 24, 14), (172, 40, 34), (80, 14, 16), (226, 236, 248), (60, 100, 160)),
    'black': flight((58, 44, 42), (104, 78, 66), (24, 17, 18), (250, 158, 74), (184, 88, 34), (236, 204, 170), (170, 32, 24), (76, 10, 10), (176, 28, 28), (78, 8, 12), (246, 178, 84), (110, 50, 24)),
    'infinite': flight((44, 46, 50), (74, 78, 80), (16, 17, 20), (104, 110, 108), (58, 62, 62), (206, 244, 240), (96, 100, 98), (30, 32, 34), (84, 88, 86), (36, 38, 40), (150, 158, 156), (60, 64, 66), (170, 176, 172), (56, 58, 58)),
}
FLIGHTS['infinite'].update(gold=rgb(132, 140, 146), gold_d=rgb(36, 40, 48))      # (their trim is dark steel)
FLIGHTS['guard'] = flight((18, 40, 84), (36, 84, 138), (8, 16, 40), (160, 218, 230), (86, 100, 156), (70, 220, 240), (146, 140, 142), (56, 56, 72), (92, 104, 112), (44, 52, 62), (84, 206, 206), (26, 104, 116), (96, 108, 128), (28, 32, 48)); FLIGHTS['guard'].update(gold=rgb(250, 180, 50), gold_d=rgb(146, 84, 16), wood=rgb(112, 82, 50), wood_d=rgb(44, 30, 22))
maps = dk.bake_maps(mesh, 1024)
pos, nor = maps['pos'][..., :3], maps['nor'][..., :3]; reg = np.floor(maps['par'][..., 2] * 16).astype(int)
u, v = maps['par'][..., 0], maps['par'][..., 1]; aov = maps['ao'][..., 0]
x, y, z = pos[..., 0], pos[..., 1], pos[..., 2]; ax = np.abs(x); nx, ny, nz = nor[..., 0], nor[..., 1], nor[..., 2]
def mx(a, b, k): k = np.asarray(k, dtype=np.float32)[..., None]; return a * (1 - k) + b * k
def seg(py, pz, a, b):   # distance in the side view to the stroke a-b
    d = (b[0] - a[0], b[1] - a[1]); t = np.clip(((py - a[0]) * d[0] + (pz - a[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2), 0, 1)
    return np.hypot(py - a[0] - d[0] * t, pz - a[1] - d[1] * t), t
def paint_skin(PAL):
    arm = (ax > 0.24) & (z > 1.5); trunk = (z > 1.12) & ~arm & (y < 0.4); leg = (z < 0.72) & (ax > 0.1) & (y < 1.4); tail = y > 1.1
    jag = 0.035 * np.sin(y * 21 + z * 9) + 0.03 * np.sin(z * 34 + y * 15) + 0.02 * np.sin(ax * 50 + z * 27)
    # the pale belly: the trunk's and neck's front, the barrel's underside, the legs' insides and feet, the tail's underside
    bt = ss(0.0, 0.05, -ny - 0.35 - jag * 3) * trunk
    bb = ss(0.0, 0.05, -nz - 0.15 - jag * 3) * (~trunk) * (~arm)
    bf = ss(0.0, 0.05, 0.27 + jag * 2.2 - z) * (~trunk) * (~tail)
    bi = ss(0.0, 0.06, -np.sign(x) * nx - 0.3 + jag * 2) * leg
    front = ss(0.0, 0.06, -ny - 0.35 - jag * 3) * (y < 0.05) * (~trunk) * (~arm) * (ax < 0.2)
    ba = ss(0.0, 0.05, -nz - 0.3 - jag * 3) * arm + ss(0.0, 0.05, ax - 0.76 + jag) * arm
    if GUARD: bf = bf * 0; bi = bi * 0; ba = ba * 0      # (its legs and hands are dark to the claws)
    bel = np.clip(np.maximum.reduce([bt, bb, bf, bi, front, ba]), 0, 1)
    c = mx(PAL['main'], PAL['light'], ss(-0.2, 0.7, -nz + 0.35 * np.sin(y * 5 + z * 7)) * 0.75)
    c = mx(c, PAL['dark'], ss(0.45, 0.95, nz) * 0.75 * (~arm)); c = mx(c, PAL['dark'], ss(0.4, 0.95, ny) * 0.6 * trunk)
    # soft rows of scales
    q = np.where(trunk | arm, z, y); w_ = np.where(trunk, x, np.where(arm, x, z)); q2 = np.where(arm, y + z, q)
    rv = q2 * 19; row = np.floor(rv); fv = rv - row; fu = (w_ * 17 + 0.5 * (row % 2)) % 1.0
    sd = np.sqrt(((fu - 0.5) * 1.5) ** 2 + (fv * 0.9) ** 2); c = c * (0.9 + 0.12 * ss(0.1, 0.7, fv) - 0.14 * ss(0.55, 0.75, sd))[..., None]
    # the lightning: jagged pale strokes across the shoulders, flanks, haunches and tail
    m = np.zeros_like(y); side = ss(0.25, 0.5, np.abs(nx))
    for pts in ([(-0.1, 0.98), (0.03, 0.82), (-0.03, 0.72), (0.08, 0.52)], [(0.2, 0.92), (0.06, 0.78), (0.14, 0.7), (-0.06, 0.55)],
                [(0.32, 1.04), (0.42, 0.9), (0.36, 0.84), (0.5, 0.72)], [(0.6, 1.02), (0.5, 0.88), (0.58, 0.83), (0.48, 0.74)],
                [(0.72, 1.04), (0.9, 0.86), (0.82, 0.78), (1.0, 0.58)], [(1.06, 0.98), (0.9, 0.8), (1.0, 0.72), (0.84, 0.54)],
                [(1.2, 0.92), (1.3, 0.8), (1.26, 0.75), (1.36, 0.66)], [(1.5, 0.78), (1.58, 0.66), (1.54, 0.62), (1.64, 0.52)], [(1.85, 0.58), (1.93, 0.48), (1.98, 0.4)]):
        for i in range(len(pts) - 1):
            d, t = seg(y, z, pts[i], pts[i + 1]); f = (i + t) / (len(pts) - 1); m = np.maximum(m, 1 - ss(0.6, 1.0, d / (0.024 * np.sin(np.pi * np.clip(f, 0.04, 0.96)) + 0.003)))
    c = mx(c, PAL['mark'], m * side * (~trunk) * (~arm) * 0.95)
    # the belly's plates
    pq = np.where(trunk | front.astype(bool), z * 13, y * 11); pv = pq % 1.0
    pl = mx(PAL['belly_d'], PAL['belly'], ss(0.0, 0.5, pv)) * (1 - 0.18 * ss(0.85, 1.0, pv))[..., None]
    pl = np.where((leg | arm)[..., None], mx(PAL['belly'], PAL['belly_d'], ss(0.2, 0.5, z) * 0.35), pl)
    c = mx(c, pl, bel)
    if PAL is not FLIGHTS['infinite']: return c
    # the infinite's: its limbs cracked with cold light, paler and paler to the claws
    lim = np.clip((~trunk) * (~tail) * ss(0.85, 0.3, z) * (ax > 0.08) + arm * ss(0.4, 0.62, ax), 0, 1); w1 = np.sin(z * 31 + 3.2 * np.sin(y * 9 + x * 7)) + np.sin(y * 27 + 2.7 * np.sin(z * 11 + x * 13)) * 0.8 + np.sin(x * 29 + z * 8) * 0.5
    return mx(mx(c, rgb(190, 246, 244), ss(0.24, 0.05, np.abs(w1)) * lim), rgb(196, 236, 240), np.clip(ss(0.2, 0.09, z) * (~trunk) * (~tail) + arm * ss(0.74, 0.86, ax), 0, 1) * 0.9)
def paint_face(PAL):
    c = mx(PAL['main'], PAL['light'], ss(-0.25, 0.3, -y - 0.3) * 0.5); c = mx(c, PAL['dark'], ss(0.5, 0.95, nz) * 0.6)
    c = mx(c, PAL['mark'], ss(0.0, 0.03, -(np.abs(z - (HZ0 - 0.072)) - 0.012)) * ss(0.4, 0.8, np.abs(nx)) * (y < -0.22) * 0.55)      # the pale lip
    e = np.sqrt((ax - EX) ** 2 + (y - EY) ** 2 + (z - EZ) ** 2); c = mx(c, PAL['dark'] * 0.4, (1 - ss(0.03, 0.068, e)) * 0.9)
    n_ = np.sqrt((ax - 0.05) ** 2 + (y + 0.545) ** 2 + (z - HZ0 - 0.034) ** 2); c = mx(c, PAL['mouth'] * 0.4, 1 - ss(0.012, 0.024, n_))
    c = c * (0.93 + 0.1 * np.sin(y * 70) * np.sin(ax * 80))[..., None]
    return np.where((reg == dk.R_JAW)[..., None], mx(PAL['belly_d'], PAL['belly'], ss(-0.6, 0.4, -nz) * 0.8 + 0.2), mx(c, PAL['mouth'], ss(0.55, 0.8, -nz) * (y < -0.16)))
light = 0.8 + 0.3 * np.clip(nz, -1, 1); occ = 0.45 + 0.55 * np.clip(aov, 0, 1) ** 1.1
img0 = None
if CAP: FLIGHTS['black'].update({k: rgb(*v) for k, v in dict(belly=(238, 74, 34), belly_d=(158, 30, 18), main=(52, 28, 26), light=(116, 44, 32), mark=(214, 60, 30), horn=(238, 128, 76), horn_d=(128, 40, 24), horn_l=(255, 190, 130), spike=(196, 66, 34)).items()})
if OVER:
    FLIGHTS['blue'].update({k: rgb(*v) for k, v in dict(main=(30, 66, 122), light=(62, 116, 168), dark=(14, 26, 62), belly=(154, 214, 222), belly_d=(78, 108, 150), mark=(96, 214, 238), horn=(196, 220, 222), horn_d=(70, 96, 120), horn_l=(236, 250, 250), spike=(60, 96, 150), spike_d=(20, 32, 70), wood=(140, 104, 66), wood_d=(64, 42, 28)).items()})
    FLIGHTS['infinite'].update({k: rgb(*v) for k, v in dict(belly=(92, 94, 96), belly_d=(44, 46, 48), horn=(74, 74, 78), horn_d=(20, 20, 24), horn_l=(130, 130, 134), wood=(70, 70, 70), wood_d=(24, 24, 26)).items()})
WMEM = {'blue': ((92, 84, 140), (30, 28, 66), (16, 12, 34), (124, 128, 184)), 'infinite': ((84, 84, 88), (34, 34, 38), (12, 12, 14), (118, 120, 124))}      # (the overlord's wings: by the arm, at the hem, its edge, along the ribs)
for fl, PAL in FLIGHTS.items():
    if GUARD != (fl == 'guard') or OVER and fl not in WMEM or GEN and not OVER and fl != 'black': continue
    col = dk.paint(maps, PAL, dict(seed=5))
    lit = (light * occ)[..., None]
    put = lambda mask, c: np.where(mask[..., None], np.clip(c * lit, 0, 1), col)
    col = put(reg == dk.R_TRUNK, paint_skin(PAL)); col = put((reg == dk.R_HEAD) | (reg == dk.R_JAW), paint_face(PAL))
    # plate: the flight's armour colour, polished toward the top, a broad gold rim round every piece with a dark line inside it
    ed = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)); shine = np.exp(-((u - 0.35) / 0.12) ** 2)
    pc = mx(PAL['plate_d'], PAL['plate'], ss(-0.5, 0.7, nz + 0.4 * (1 - u))); pc = pc + (0.16 * shine)[..., None]
    gold = mx(PAL['gold_d'], PAL['gold'], ss(-0.7, 0.5, nz)) + (0.15 * ss(0.6, 0.95, nz))[..., None]
    pc = mx(pc, PAL['plate_d'] * 0.5, 1 - ss(0.15, 0.19, ed)); pc = mx(pc, gold, 1 - ss(0.125, 0.14, ed)); col = put(reg == PLATE, pc)
    if GUARD:      # grey plates in a dark rim, a device cut in the greater ones; the blades near black; breast bands
        pc = mx(PAL['plate_d'], PAL['plate'], ss(-0.6, 0.8, nz + 0.35 * (1 - u))) * (0.9 + 0.14 * np.sin(x * 23 + z * 31) * np.sin(y * 27 + z * 12))[..., None] + (0.12 * shine)[..., None]
        big = (y < -0.2) & (ax < 0.3) & (z < 1.36) & (z > 0.4); e_ = np.abs(v - 0.5); di = e_ * 1.1 + np.abs(u - 0.27) * 1.7; mo = ((di > 0.16) & (di < 0.22)) | (di < 0.07) | ((np.abs(u - 0.68 + e_ * 0.45) < 0.017) & (e_ < 0.3)) | ((np.abs(u - 0.755 + e_ * 0.45) < 0.017) & (e_ < 0.24)) | ((np.abs(u - 0.83 + e_ * 0.45) < 0.017) & (e_ < 0.18)); fold = big & (np.abs(u - 0.5 - 0.08 * (1 - 2 * e_)) < 0.022)
        lines = (np.abs((v * 4) % 1 - 0.5) < 0.09) & (np.abs(u - 0.5) < 0.22)
        pc = mx(pc, PAL['plate_d'] * 0.8, big * 0.45); pc = mx(pc, rgb(186, 180, 172), (big & mo) * 0.9); pc = mx(pc, rgb(24, 28, 46), fold * 0.95); pc = mx(pc, PAL['plate_d'] * 0.7, (~big & lines) * 0.6)
        pc = mx(pc, rgb(30, 34, 54), 1 - ss(0.085, 0.1, ed)); pc = mx(pc, rgb(92, 98, 122), (ed < 0.03) * 0.7); col = put(reg == PLATE, pc)
    cl_ = mx(PAL['cloth'], PAL['cloth_d'], ss(0.3, 1.0, u) * 0.6) * (0.9 + 0.12 * np.sin(v * TAU * 6))[..., None]
    col = put(reg == HOOD, mx(mx(cl_, gold, 1 - ss(0.09, 0.1, u)), gold, ss(0.93, 0.94, u)))
    col = put(reg == WRAP, np.where((ax < 0.6)[..., None], cl_, mx(PAL['belly_d'], rgb(246, 236, 206), 0.6 + 0.4 * np.sin(ax * 190))))
    if GUARD:
        col = put(reg == HOOD, mx(mx(rgb(14, 18, 36), rgb(52, 60, 90), ss(-0.4, 0.9, nz + 0.3 * shine)), rgb(96, 104, 130), (ed < 0.05) * 0.6))
        dg = np.abs(((np.abs(v - 0.5) * 1.6 + u) * 4) % 1 - 0.5); col = put(reg == WRAP, mx(mx(rgb(56, 48, 44), rgb(104, 92, 80), ss(0.1, 0.4, dg)), rgb(196, 206, 204), (dg < 0.09) * 0.8))
    if GEN:
        g_ = 0.35 + 0.65 * u; mc = mx(rgb(250, 146, 40), rgb(150, 34, 20), ss(0.35, 1.0, u)) if not CAP else mx(rgb(236, 62, 26), rgb(150, 24, 14), ss(0.35, 1.0, u)); OVER and (mc := mx(rgb(*WMEM[fl][0]), rgb(*WMEM[fl][1]), ss(0.35, 1.0, u))) is None; mc = mx(mc, rgb(60, 14, 12) if not OVER else rgb(*WMEM[fl][2]), ss(0.9, 1.0, u) * 0.7)
        rib = np.abs(((v * 8) % 1) - 0.5) * 2; mc = mx(mc, rgb(120, 34, 18) if not OVER else rgb(*WMEM[fl][3]), ss(0.8, 1.0, rib) * 0.6); col = put(reg == MEMB, mc * (0.94 + 0.08 * np.sin(v * TAU * 40 + u * 9))[..., None])
        col = put(reg == SPAR, mx(PAL['dark'], PAL['light'], ss(-0.4, 0.9, nz - 0.3)))
        col = put(reg == BONE, mx(rgb(150, 118, 76), rgb(246, 232, 196), ss(-0.6, 0.6, nz + 0.4 * np.sin(z * 60) * 0.3)))
        bx = np.abs(v - 0.5); cl = mx(rgb(196, 30, 20), rgb(110, 12, 12), ss(0.3, 1.0, u)); cl = cl * (0.9 + 0.12 * np.sin(v * TAU * 5 + u * 3))[..., None]
        dev = ((np.abs(np.hypot((v - 0.5) * 1.0, (u - 0.42) * 1.7) - 0.24) < 0.045) | ((np.abs(bx - (u - 0.3) * 0.42) < 0.04) & (u > 0.3) & (u < 0.58)))
        cl = mx(cl, rgb(248, 170, 54), dev * 1.0); cl = mx(cl, rgb(246, 140, 40), 1 - ss(0.05, 0.07, np.minimum(v, 1 - v))); col = put(reg == BANNER, cl)
        e2 = np.minimum(u, 1 - u); bc = mx(rgb(176, 26, 22), rgb(248, 232, 196), (np.abs(u - 0.5) < 0.13) * 1.0) if not CAP else mx(rgb(222, 44, 26), rgb(150, 20, 16), ss(0.3, 0.7, u)); bc = mx(bc, gold, 1 - ss(0.13, 0.15, e2)); bc = bc if not OVER else mx(rgb(40, 44, 60), rgb(214, 214, 214) if fl == 'blue' else rgb(120, 120, 122), ss(0.3, 0.7, u)); col = put(reg == BAND, bc)
        # runes cut along the cleaver
        rn = (reg == GEM) & (np.abs(np.sin(u * 40) * np.sin(u * 17)) > 0.55) & (np.abs(v % 0.5 - 0.25) < 0.05) & (u > 0.15) & (u < 0.8); col = put(rn, np.ones_like(col) * rgb(60, 40, 44))
    mat = dk.finish_material(f'{NAME.lower()}-{fl}', col.astype(np.float32), 1024, OUT)
    if fl == ('blue' if OVER else 'black' if GEN else 'green'): img0 = mat
    if GUARD: img0 = mat
mesh.data.materials.clear(); mesh.data.materials.append(img0); img0.name = NAME.lower()
for n in ('par', 'reg'): mesh.data.uv_layers.remove(mesh.data.uv_layers[n])
for o in [mesh] + glows: o.modifiers.new('Armature', 'ARMATURE').object = rig
print(NAME.upper(), 'triangles', tris(mesh) + sum(tris(o) for o in glows))

# ---- 5. The four legs and the tail in motion, keyed into the clips the game plays --------------------------------------
K.setup(rig)
from centaurkit import REST, SOLE, PIV_HIND, barrel_M, key_clip, sm
def key_pose(fr, Mb, soles, curls=None, tail=(0.0, 0.0), wave=0.0):
    K.key_pose(fr, Mb, soles, curls, tail)
    for i in (2, 3):   # (the kit keys the tail's first two bones)
        pb = rig.pose.bones[f'tail_{i}']; M = REST[f'tail_{i}'].to_3x3()
        q = Matrix.Rotation(tail[0] * 1.4 + wave * math.sin(fr * 0.25 - i), 3, 'Z') @ Matrix.Rotation(-tail[1] * 0.8, 3, 'X')
        pb.rotation_quaternion = (M.inverted() @ q @ M).to_quaternion(); pb.keyframe_insert('rotation_quaternion', frame=fr)
PIV = V(0, 0.45, 0.88)
def idle(fr, t):
    b = math.sin(TAU * t)
    key_pose(fr, barrel_M(V(0, 0, 0.012 * b), pitch=0.5 * math.sin(TAU * t + 1), pivot=PIV), SOLE, tail=(0.09 * math.sin(TAU * t), 0.02 * b))
def run(fr, t):
    STRIDE, DUTY = 0.62, 0.52
    Mb = barrel_M(V(0, 0, 0.03 + 0.035 * math.cos(2 * TAU * t)), pitch=2.2 * math.sin(TAU * t * 2 + 0.6), roll=1.8 * math.sin(TAU * t), yaw=2 * math.sin(TAU * t), pivot=PIV)
    soles, curls = {}, {}
    for k, ph in (('fl', 0.0), ('hr', 0.08), ('fr', 0.5), ('hl', 0.58)):
        p = (t + ph) % 1.0; s0 = SOLE[k]
        if p < DUTY: soles[k] = s0 + V(0, -STRIDE / 2 + STRIDE * p / DUTY, 0); curls[k] = 0.0
        else:
            f = (p - DUTY) / (1 - DUTY)
            soles[k] = s0 + V(0, STRIDE / 2 - STRIDE * sm(f), 0.17 * math.sin(math.pi * f)); curls[k] = math.radians(42) * math.sin(math.pi * f)
    key_pose(fr, Mb, soles, curls, tail=(0.14 * math.sin(TAU * t), 0.1 + 0.04 * math.sin(2 * TAU * t)))
def strike(rear_deg, hit):
    def fn(fr, t):   # rears a little off the forefeet as the blow winds up, and drops behind it
        rear = sm(t / (hit * 0.75)) * (1 - sm((t - hit * 0.75) / (hit * 0.3))); drop = math.sin(math.pi * max(0.0, min(1.0, (t - hit * 0.9) / 0.4)))
        Mb = barrel_M(V(0, 0.05 * rear - 0.09 * drop, -0.04 * drop), pitch=rear_deg * rear - 3 * drop, pivot=PIV_HIND)
        soles, curls = dict(SOLE), {}
        for k in ('fl', 'fr'):
            m = (Mb @ REST['barrel'].inverted()) @ SOLE[k]; soles[k] = V(m.x, m.y, max(0.0, m.z)) if rear > 0.01 else SOLE[k]; curls[k] = math.radians(30) * rear
        key_pose(fr, Mb, soles, curls, tail=(0.12 * math.sin(TAU * t), 0.12 * drop - 0.08 * rear))
    return fn
def hit(fr, t):
    e = sm(t / 0.25) * (1 - sm((t - 0.25) / 0.75)); key_pose(fr, barrel_M(V(0, 0.07 * e, -0.01 * e), pitch=4 * e, roll=-3 * e, pivot=PIV), SOLE, tail=(-0.2 * e, 0.15 * e))
def death(fr, t):
    e = sm(t / 0.85); Mb = barrel_M(V(-0.08 * e, 0, -0.56 * e), pitch=-3 * e, roll=20 * e, pivot=PIV)
    soles = {k: s0 + V((-0.12 if k[1] == 'r' else 0.16) * e, (0.0 if k[0] == 'f' else 0.0) - (0.28 if k[0] == 'f' else -0.2) * e, 0.05 * e) for k, s0 in SOLE.items()}
    key_pose(fr, Mb, soles, {k: math.radians(35) * e for k in SOLE}, tail=(0.18 * e, -0.02 * e))
IDLE = '2H_Melee_Idle' if BANE else 'Idle'
ATTACK = {'spawn': '1H_Melee_Attack_Chop', 'captain': '1H_Melee_Attack_Chop', 'overlord': '1H_Melee_Attack_Chop', 'general': '1H_Melee_Attack_Chop', 'wyrmkin': 'Spellcast_Shoot', 'scalebane': '2H_Melee_Attack_Chop', 'guard': '1H_Melee_Attack_Chop'}[FORM]
key_clip(IDLE, idle); key_clip('Running_A', run); key_clip(ATTACK, strike(5 if KIN else 11, 0.45)); key_clip('Hit_A', hit); key_clip('Death_A', death)
for clip, kl, kr in ((IDLE, 0.4, 1.0), ('Running_A', 0.2, 0.5), (ATTACK, 0.3, 0.8), ('Hit_A', 0.4, 1.0), ('Death_A', 0.0, 0.35)): K.damp_hips(clip, kl, kr)
if GEN:  # his wings beat slowly, lift as he winds up, and fold over him as he falls
    poser = dk.Poser(rig); rad = math.radians
    def wing_pose(up, mid=0.0, sweep=0.0, fold=0.0):
        d = {}
        for s, Xs in (('L', 1), ('R', -1)):
            d[f'wing1.{s}'] = [((0, 1, 0), -Xs * rad(up)), ((0, 0, 1), Xs * rad(sweep))]; d[f'wing2.{s}'] = [((0, 1, 0), -Xs * rad(mid))]
            for i in range(4): d[f'finger{i}.{s}'] = [((0, 1, 0), Xs * rad(fold * (0.5 + 0.25 * i)))]
        return d
    def wings(clip, fn):
        def fr_(fr, t):
            for b_, rots in fn(t).items():
                pb = rig.pose.bones[b_]; pb.rotation_quaternion = poser.q(b_, rots); pb.keyframe_insert('rotation_quaternion', frame=fr)
        key_clip(clip, fr_)
    S1 = lambda t, p=0.0: math.sin(TAU * t - p)
    def lift_(t): e_ = sm(t / 0.42) - sm((t - 0.42) / 0.2) * 1.8 + sm((t - 0.62) / 0.38) * 0.8; return wing_pose(18 * e_, 10 * e_, -8 * e_, -6 * e_)
    wings(IDLE, lambda t: wing_pose(4 * S1(t), 3 * S1(t, 0.7), 0, 4 * S1(t, 1.2)))
    wings('Running_A', lambda t: wing_pose(-4 + 8 * S1(2 * t), 5 * S1(2 * t, 0.9), 16, 8 + 4 * S1(2 * t, 1.4)))
    wings(ATTACK, lift_)
    wings('Hit_A', lambda t: wing_pose(14 * math.sin(math.pi * t), 8 * math.sin(math.pi * t), 6 * math.sin(math.pi * t), -6 * math.sin(math.pi * t)))
    wings('Death_A', lambda t: wing_pose(-30 * sm(t * 1.3), -20 * sm(t * 1.3), 24 * sm(t * 1.3), 28 * sm(t * 1.2)))
K.rest_pose()
bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/{NAME.lower()}.blend')
dk.export(rig, [mesh] + glows, f'{OUT}/{NAME.lower()}.glb')
