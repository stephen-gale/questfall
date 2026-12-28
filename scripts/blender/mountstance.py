# mountstance.py <mob.blend|glb> <form> <out.blend>: stands a flying beast as a mount stands in WoW, on the ground with its wings folded along its
# flanks (Steve 2026-12-28: "Flying mounts will use their running animation and not fly in Questfall"), before mounts.py dresses it. Those that
# already gallop (gryphon, wyvern, hippogryph) only fold their wings; the drakes, which rear up in the air as mobs, are set down on
# all fours and lent the gryphon's gallop, bone for bone (`GALLOP`, its blend).
import bpy, sys, os, math
from mathutils import Vector as V, Quaternion as Q, Matrix
SRC, FORM, OUT = sys.argv[1:4]
GALLOP = os.path.join(os.path.dirname(os.path.abspath(SRC)), '..', 'gryphon', 'gryphon.blend')
both = lambda d: {**{k: v for k, v in d.items() if not k.endswith('.L')}, **{k[:-1] + e: V((v[0] * s, v[1], v[2])) for k, v in d.items() if k.endswith('.L') for e, s in (('L', 1), ('R', -1))}}
# Which way each bone points, folded or set down: parents first.
FOLD = dict(
    gryphon={'wing1.L': (0.5, 0.35, 0.8), 'wing2.L': (0.16, 1, -0.3), 'wing3.L': (0.03, 1, -0.5)},
    wyvern={'wing1.L': (0.5, 0.35, 0.8), 'wing2.L': (0.18, 1, -0.3), 'wing3.L': (0.03, 1, -0.5)},
    hippogryph={'wing1.L': (0.45, 0.6, 0.55), 'wing2.L': (0.1, 1, -0.1), 'finger0.L': (0.08, 1, -0.15), 'finger1.L': (0.09, 1, -0.4), 'finger2.L': (0.1, 1, -0.7), 'finger3.L': (0.1, 0.8, -1)},
    drake={'wing1.L': (0.62, 0.35, 0.8), 'wing2.L': (0.3, 1, 0.2), 'finger0.L': (0.12, 1, -0.55), 'finger1.L': (0.12, 0.9, -0.75), 'finger2.L': (0.12, 0.75, -0.95), 'finger3.L': (0.1, 0.5, -1)},
)
FOLD['netherdrake'] = FOLD['drake']; FOLD['scourgegryphon'] = FOLD['gryphon']
FOLD['frostwyrm'] = {**FOLD['drake'], 'wing1.L': (0.75, 0.3, 0.9), 'wing2.L': (0.22, 1, 0.12)}
SET = dict(drake={'hips': (0, -1, 0.1), 'chest': (0, -1, 0.16), 'neck_0': (0, -0.85, 0.5), 'neck_1': (0, -0.85, 0.55), 'neck_2': (0, -0.95, 0.3), 'neck_3': (0, -1, 0.05), 'head': (0, -1, -0.22),
    'tail_0': (0, 1, -0.12), 'tail_1': (0, 1, -0.28), 'tail_2': (0, 1, -0.22), 'tail_3': (0, 1, 0.0), 'tail_4': (0, 1, 0.12), 'tail_5': (0, 1, 0.2),
    'upperarm.L': (0.42, 0.2, -1), 'forearm.L': (0.08, -0.25, -1), 'hand.L': (0.05, -0.8, -0.55), 'fingers.L': (0.05, -1, -0.12), 'thigh.L': (0.4, -0.45, -0.8), 'shin.L': (0.12, 0.45, -0.8), 'foot.L': (0.05, -0.3, -0.9), 'toe.L': (0.05, -1, -0.05)})
SET['netherdrake'] = SET['drake']
SET['dragonhawk'] = {'hips': (0, -1, 0.3), 'neck': (0, -0.9, 0.65), 'head': (0, -1, -0.12), 'tail_0': (0, 1, -0.22), 'tail_1': (0, 1, -0.12), 'tail_2': (0, 1, 0.05), 'tail_3': (0, 1, 0.2), 'wing.L': (0.9, 0.3, 0.42), 'tip.L': (0.85, 0.65, 0.05), 'arm.L': (0.3, -0.5, -0.8)}
OWN = {'dragonhawk': 0.45}   # (these keep their own clips, and hang this far off the ground)

if SRC.endswith('.glb'): bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=SRC)
else: bpy.ops.wm.open_mainfile(filepath=SRC)
scene = bpy.context.scene; rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); P = rig.pose.bones; upd = bpy.context.view_layer.update
rig.data.pose_position = 'POSE'; act = lambda a: (setattr(rig.animation_data, 'action', a), a and a.slots and setattr(rig.animation_data, 'action_slot', a.slots[0]))
def rest():
    act(None)
    for b in P: b.matrix_basis = Matrix(); b.rotation_mode = 'QUATERNION'
    upd()
def aim(name, d, turn=0):
    """Turns a posed bone to point along d, the least turn that does it."""
    b = P.get(name)
    if not b: return
    m = b.matrix.copy(); y = (b.tail - b.head).normalized(); q = y.rotation_difference(V(d).normalized()); r = q.to_matrix().to_4x4() @ m.to_3x3().to_4x4(); r.translation = m.translation; b.matrix = r; upd()
rest()
if FORM in SET:
    base = {b.name: (rig.matrix_world @ b.matrix).copy() for b in P}
    for k, d in both(SET[FORM]).items(): aim(k, d)
    for o in [o for o in bpy.data.objects if o.type == 'MESH' and any(m.type == 'ARMATURE' for m in o.modifiers)]:
        bpy.context.view_layer.objects.active = o
        for m in [m for m in o.modifiers if m.type == 'ARMATURE']:
            with bpy.context.temp_override(object=o, active_object=o): bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.context.view_layer.objects.active = rig; rig.select_set(True); bpy.ops.object.mode_set(mode='POSE'); bpy.ops.pose.armature_apply(selected=False); bpy.ops.object.mode_set(mode='OBJECT')
    meshes = [o for o in bpy.data.objects if o.type == 'MESH' and o.vertex_groups]; lo = min((o.matrix_world @ v.co).z for o in meshes for v in o.data.vertices)
    for o in meshes: m = o.modifiers.new('Armature', 'ARMATURE'); m.object = rig
    # set down on the ground: everything lowered together
    lo -= OWN.get(FORM, 0)
    for o in meshes: o.data.transform(o.matrix_world.inverted() @ Matrix.Translation((0, 0, -lo)) @ o.matrix_world)
    rig.data.transform(rig.matrix_world.inverted() @ Matrix.Translation((0, 0, -lo)) @ rig.matrix_world)
    if FORM not in OWN:
        for a in list(bpy.data.actions): bpy.data.actions.remove(a)
        # the gryphon's gait, each bone's turn from its own rest laid on ours
        with bpy.data.libraries.load(os.path.abspath(GALLOP)) as (src, dst): dst.objects = [n for n in src.objects if 'Rig' in n]; dst.actions = ['Idle', 'Run']
        g = next(o for o in dst.objects if o.type == 'ARMATURE'); scene.collection.objects.link(g); g.animation_data_create(); upd()
        size = rig.data.bones['hips'].head_local.z / g.data.bones['hips'].head_local.z
        CALM = {'neck_0': 0.5, 'neck_1': 0.4, 'neck_2': 0.4, 'head': 0.4}
        for ga in dst.actions:
            nm = ga.name.split('.')[0]; ga.name = 'g_' + nm; a = bpy.data.actions.new(nm); rig.animation_data_create(); rig.animation_data.action = a; f0, f1 = (int(x) for x in ga.frame_range)
            for f in range(f0, f1 + 1, 2 if nm == 'Idle' else 1):
                g.animation_data.action = ga; g.animation_data.action_slot = ga.slots[0]; scene.frame_set(f); upd(); rig.animation_data.action = a
                for b in P:
                    b.rotation_mode = 'QUATERNION'; s = g.pose.bones.get(b.name)
                    if not s or b.name.startswith('wing') or b.name == 'jaw': b.matrix_basis = Matrix()
                    else:
                        turn = s.matrix.to_3x3() @ s.bone.matrix_local.to_3x3().inverted(); t = turn.to_quaternion(); t = Q().slerp(t, CALM.get(b.name, 1.0)) if b.name in CALM else t
                        r = (t.to_matrix() @ b.bone.matrix_local.to_3x3()).to_4x4(); par = b.parent; pm = par.matrix @ par.bone.matrix_local.inverted() @ b.bone.matrix_local if par else b.bone.matrix_local.copy(); r.translation = pm.translation + (V(s.matrix.translation - s.bone.matrix_local.translation) * size if b.name == 'hips' else V((0, 0, 0))); b.matrix = r
                    upd()
                    b.keyframe_insert('rotation_quaternion', frame=f); b.name == 'hips' and b.keyframe_insert('location', frame=f)
        for ga in dst.actions: bpy.data.actions.remove(ga)
        bpy.data.objects.remove(g)
if FORM in FOLD:
    rest()
    for k, d in both(FOLD[FORM]).items(): aim(k, d)
    held = {k: P[k].rotation_quaternion.copy() for k in both(FOLD[FORM]) if k in P}; at = {k: P[k].location.copy() for k in held}
    for a in [a for a in bpy.data.actions if a.name in ('Idle', 'Run')]:
        bag = a.layers[0].strips[0].channelbags[0]
        for fc in [fc for fc in bag.fcurves if any(f'"{k}"' in fc.data_path for k in held)]: bag.fcurves.remove(fc)
        act(a); f0, f1 = a.frame_range; n = 8
        for i in range(n + 1):
            f = f0 + (f1 - f0) * i / n; scene.frame_set(int(f)); s = math.sin(2 * math.pi * i / n)
            for k, q in held.items():
                w = P[k]; w.location = (0, 0, 0); w.scale = (1, 1, 1); w.rotation_mode = 'QUATERNION'; lift = math.radians((5 if a.name == 'Run' else 1.6) * s * (1 if k.startswith('wing') else 0.4)); w.rotation_quaternion = q @ Q((1, 0, 0), lift if k.endswith('L') else lift); w.keyframe_insert('rotation_quaternion', frame=f)
rest(); idle = bpy.data.actions.get('Idle'); act(idle); scene.frame_set(0)
for a in list(bpy.data.actions):
    if a.name not in ('Idle', 'Run'): bpy.data.actions.remove(a)
    else: a.use_fake_user = True   # (or saving drops the one it isn't holding)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT))
bpy.ops.export_scene.gltf(filepath=os.path.abspath(OUT)[:-6] + '.glb', export_format='GLB', export_animation_mode='ACTIONS')
