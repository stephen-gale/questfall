"""Pictures of the game's own models for the painted icons to use (scripts/icons/paint.py lights and paints them itself): for each,
its flat colours, which way each spot faces and how deep in a crease it is, in scripts/icons/casts/<name>.npz.

    python3.11 scripts/icons/cast.py <models dir> [name ...]        (python3.11 -m pip install bpy)

<models dir> holds the models unpacked for Blender, from public/models or public/models/props:
    npx @gltf-transform/cli copy public/models/wolf.glb <models dir>/wolf.glb"""
import bpy, json, math, os, sys, tempfile
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__)); SIZE = 288
CASTS = json.load(open(os.path.join(HERE, 'casts.json')))


def look(o):
    """Wait for the figure to stand as it does, then take its corners in the world."""
    dg = bpy.context.evaluated_depsgraph_get(); out = []
    for m in o:
        e = m.evaluated_get(dg); me = e.to_mesh(); a = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', a)
        out.append(a.reshape(-1, 3) @ np.array(e.matrix_world)[:3, :3].T + np.array(e.matrix_world)[:3, 3]); e.to_mesh_clear()
    return np.concatenate(out)


def emit(mat, what):
    nt = mat.node_tree; L = nt.links.new; out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None); e = nt.nodes.get('cast') or nt.nodes.new('ShaderNodeEmission'); e.name = 'cast'
    for l in list(e.inputs['Color'].links): nt.links.remove(l)
    if what == 'albedo':
        if b and b.inputs['Base Color'].links: L(b.inputs['Base Color'].links[0].from_socket, e.inputs['Color'])
        elif b: e.inputs['Color'].default_value = b.inputs['Base Color'].default_value
    elif what == 'normal':
        g = nt.nodes.new('ShaderNodeNewGeometry'); m = nt.nodes.new('ShaderNodeVectorMath'); m.operation = 'MULTIPLY_ADD'
        m.inputs[1].default_value = m.inputs[2].default_value = (0.5, 0.5, 0.5); L(g.outputs['Normal'], m.inputs[0]); L(m.outputs[0], e.inputs['Color'])
    else:
        a = nt.nodes.new('ShaderNodeAmbientOcclusion'); a.inputs['Distance'].default_value = what; a.samples = 6; L(a.outputs['AO'], e.inputs['Color'])
    L(e.outputs[0], out.inputs['Surface'])


def shoot(sc, samples):
    sc.cycles.samples = samples; f = os.path.join(tempfile.gettempdir(), f'cast{os.getpid()}.exr'); sc.render.filepath = f; bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(f, check_existing=False); im.colorspace_settings.name = 'Non-Color'; a = np.empty(SIZE * SIZE * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(SIZE, SIZE, 4)[::-1]


def cast(name, mdir, out):
    c = CASTS[name]; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    bpy.ops.import_scene.gltf(filepath=os.path.join(mdir, c.get('of', name) + '.glb'))
    for a in bpy.context.scene.objects:
        if a.type == 'ARMATURE':
            acts = [x for x in bpy.data.actions if x.name.split('.')[0].lower().startswith(c.get('clip', 'idle').lower())]
            if a.animation_data:
                for t in list(a.animation_data.nla_tracks): a.animation_data.nla_tracks.remove(t)
                a.animation_data.action = acts[0] if acts else None
            sc.frame_set(int(c.get('frame', 5)))
            for b, r in c.get('bones', {}).items():
                if b in a.pose.bones: a.animation_data.action = None; pb = a.pose.bones[b]; pb.rotation_mode = 'XYZ'; pb.rotation_euler = [x + math.radians(y) for x, y in zip(pb.rotation_euler, r)]
    bpy.context.view_layer.update()
    ms = [o for o in sc.objects if o.type == 'MESH' and not o.hide_render and not any(h in o.name.lower() for h in c.get('hide', []))]
    for o in sc.objects:
        if o.type == 'MESH' and o not in ms: o.hide_render = True
    P = look(ms); mn, mx = P.min(0), P.max(0); tall = float((mx - mn).max())
    at = Vector([mn[i] + (mx[i] - mn[i]) * c.get('at', [0.5, 0.5, 0.5])[i] for i in range(3)]); span = tall * c.get('span', 1.1)
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
    yaw, up, roll = [math.radians(v) for v in c.get('from', [-35, 10, 0])]  # (0: from the front; to the left of the picture is where it faces for a negative turn)
    d = Vector((math.sin(yaw) * math.cos(up), -math.cos(yaw) * math.cos(up), math.sin(up))); R = d.to_track_quat('Z', 'Y').to_matrix() @ Matrix.Rotation(roll, 3, 'Z')
    cam.matrix_world = Matrix.Translation(at + d * tall * 6) @ R.to_4x4(); cam.data.type = 'ORTHO'; cam.data.ortho_scale = span; cam.data.clip_end = tall * 20
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 1; sc.render.threads_mode = 'FIXED'; sc.render.threads = 1
    sc.render.resolution_x = sc.render.resolution_y = SIZE; sc.render.film_transparent = True; sc.render.image_settings.file_format = 'OPEN_EXR'; sc.view_settings.view_transform = 'Raw'
    mats = {m for o in ms for m in o.data.materials if m}
    for m in mats: emit(m, 'albedo')
    al = shoot(sc, 12)
    for m in mats: emit(m, 'normal')
    no = shoot(sc, 12)
    for m in mats: emit(m, tall * c.get('crease', 0.09))
    ao = shoot(sc, 8)
    a = np.maximum(al[..., 3:], 1e-3); n = (no[..., :3] / a * 2 - 1) @ np.array(R, np.float32); n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-4)
    np.savez_compressed(os.path.join(out, name + '.npz'), albedo=(np.clip(np.concatenate([(al[..., :3] / a).clip(0, 1) ** (1 / 2.2), al[..., 3:]], -1), 0, 1) * 255 + .5).astype(np.uint8),
                        normal=np.round(n * 127).astype(np.int8), ao=(np.clip(ao[..., 0] / a[..., 0], 0, 1) * 255).astype(np.uint8))
    print('cast', name, [round(float(v), 2) for v in (*mn, *mx)])


if __name__ == '__main__':
    mdir, names = sys.argv[1], sys.argv[2:] or list(CASTS); out = os.path.join(HERE, 'casts'); os.makedirs(out, exist_ok=True)
    for n in names: cast(n, mdir, out)
