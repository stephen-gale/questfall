# The finished big cats (bigcat.py, lion.py) brought down to WoW's prowl (2026-12-24), beside large pictures of its own: the legs shorter and
# set wider, the shoulders the highest point, the head carried under them. Body and bones are bent alike, so clips, paint and coats all hold.
#
#   python scripts/blender/oldprowl.py <the cat's .blend or .glb> <out dir> <form>
# writes <out>/<form>.glb and <form>.blend.
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K, northkit as N
from elemkit import V
SRC, OUT, FORM = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3]
os.makedirs(OUT, exist_ok=True)
if SRC.endswith('.glb'): bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=SRC)
else: bpy.ops.wm.open_mainfile(filepath=os.path.abspath(SRC))
K.scene, K.OUT = bpy.context.scene, OUT
rig = K.rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
if rig.animation_data: rig.animation_data.action = None
for t in list(rig.animation_data.nla_tracks) if rig.animation_data else []: rig.animation_data.nla_tracks.remove(t)
for pb in rig.pose.bones: pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
rig.data.pose_position = 'REST'; bpy.context.view_layer.update()
parts = [o for o in bpy.data.objects if o.type == 'MESH' and o.find_armature() is rig and not o.hide_render]
s = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (x - a) / (b - a))))


def low(p):
    z = p.z; q = V(p)
    q.z = z if z < 0.35 else 0.35 + (z - 0.35) * 0.51 if z < 1.15 else z - 0.392               # the legs shorter, the paws as they were
    m = s(-1.45, -1.7, p.y) * s(0.45, 0.7, z); q.z += (z - 0.392 - q.z) * m
    h = s(-1.0, -1.6, p.y) * max(m, s(0.8, 1.2, z)); q.z -= 0.26 * h; q.y -= 0.12 * h                  # the head down and out, whole
    q.z -= 0.1 * s(-0.2, 0.7, p.y) * s(0.9, 1.4, z)                                            # the haunches under the shoulders
    q.x += (1 if p.x > 0 else -1) * 0.13 * s(1.25, 0.6, z) * s(0.08, 0.2, abs(p.x)) * s(-1.65, -1.45, p.y)      # the feet apart
    return q


N.reshape(parts, low)
print('TRIS', sum(K.tris(o) for o in parts)); K.export(parts, FORM)
