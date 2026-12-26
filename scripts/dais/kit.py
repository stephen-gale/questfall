# What the dais screen's backdrops are made with (scenes.py says what stands in each): the game's own props set out in
# metres as the game has them (x right, y up, z towards the camera; the character stands at the origin on y 0), given
# painted stone, wood and leaf, a dais laid block by block, grass, water, sun and lamps, filmed once with Cycles from
# exactly where the game's camera stands (CAM, as in src/ui/charStage.ts).
import math
import os
import random

import bpy
import numpy as np
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
GROUND = os.path.join(HERE, '../../public/ground')
# Where the camera stands, and how much of the plane the character stands on the picture holds (m). charStage.ts has the same.
CAM = dict(y=1.55, z=8.2, x=(-2.45, 2.45), up=(-1.7, 4.4))

P = lambda x, y, z: Vector((x, -z, y))
S = lambda: bpy.context.scene


def begin(props, wide=1260, samples=64):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = S()
    s['props'] = props
    s.render.engine = 'CYCLES'
    s.cycles.samples = samples
    s.cycles.use_denoising = True
    s.cycles.denoiser = 'OPENIMAGEDENOISE'
    s.cycles.max_bounces = 5
    s.cycles.transparent_max_bounces = 6
    s.cycles.caustics_reflective = s.cycles.caustics_refractive = False
    s.cycles.sample_clamp_indirect = 4
    s.render.film_transparent = True
    w, h = CAM['x'][1] - CAM['x'][0], CAM['up'][1] - CAM['up'][0]
    s.render.resolution_x, s.render.resolution_y = wide, round(wide * h / w)
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
    s.collection.objects.link(cam)
    s.camera = cam
    cam.location = P(0, CAM['y'], CAM['z'])
    cam.rotation_euler = (math.pi / 2, 0, 0)
    c = cam.data
    c.sensor_fit, c.sensor_height, c.sensor_width, c.lens = 'VERTICAL', h, w, CAM['z']
    c.shift_y = ((CAM['up'][0] + CAM['up'][1]) / 2 - CAM['y']) / max(w, h)
    c.clip_end = 400
    c.dof.use_dof, c.dof.focus_distance, c.dof.aperture_fstop = True, CAM['z'] - 0.3, 0.11
    v = s.view_layers[0]
    v.use_pass_mist = True
    for g in ('lamps', 'sun'):
        v.lightgroups.add(name=g)
    a = v.aovs.add()
    a.name, a.type = 'move', 'COLOR'
    return s


def world(up, down, strength=1.0):
    """What light the sky gives: from above, and from the ground and the horizon."""
    w = bpy.data.worlds.new('w')
    S().world = w
    w.use_nodes = True
    t = w.node_tree
    n, l = t.nodes, t.links
    geo, sep, ramp = n.new('ShaderNodeTexCoord'), n.new('ShaderNodeSeparateXYZ'), n.new('ShaderNodeValToRGB')
    l.new(geo.outputs['Generated'], sep.inputs[0])
    m = n.new('ShaderNodeMapRange')
    m.inputs[1].default_value, m.inputs[2].default_value = -0.3, 0.8
    l.new(sep.outputs[2], m.inputs[0])
    l.new(m.outputs[0], ramp.inputs[0])
    ramp.color_ramp.elements[0].color, ramp.color_ramp.elements[1].color = (*down, 1), (*up, 1)
    l.new(ramp.outputs[0], n['Background'].inputs[0])
    n['Background'].inputs[1].default_value = strength
    S().world.mist_settings.start, S().world.mist_settings.depth = 6, 120
    S().world.mist_settings.falloff = 'LINEAR'


def sun(frm, colour, power, soft=2.0):
    """The sun or moon, shining from a point (m, as if near) towards the character."""
    d = bpy.data.lights.new('sun', 'SUN')
    d.color, d.energy, d.angle = colour, power, math.radians(soft)
    o = bpy.data.objects.new('sun', d)
    o.rotation_euler = (-(P(0, 1, 0) - P(*frm))).to_track_quat('Z', 'Y').to_euler()
    o.lightgroup = 'sun'
    S().collection.objects.link(o)
    return o


def lamp(at, colour, power, size=0.12, group='lamps'):
    d = bpy.data.lights.new('lamp', 'POINT')
    d.color, d.energy, d.shadow_soft_size = colour, power, size
    o = bpy.data.objects.new('lamp', d)
    o.location = P(*at)
    o.lightgroup = group
    S().collection.objects.link(o)
    return o


def panel(at, to, colour, power, size=2.0, group=''):
    """A soft light, as a film's: its shape never seen."""
    d = bpy.data.lights.new('panel', 'AREA')
    d.color, d.energy, d.size = colour, power, size
    o = bpy.data.objects.new('panel', d)
    o.location = P(*at)
    o.rotation_euler = (P(*at) - P(*to)).to_track_quat('Z', 'Y').to_euler()
    o.visible_camera = o.visible_glossy = False
    if group:
        o.lightgroup = group
    S().collection.objects.link(o)
    return o


# ---- what things are painted as ----
_img = {}


def tile(name):
    if name not in _img:
        i = bpy.data.images.load(os.path.join(GROUND, name + '.webp'))
        i.colorspace_settings.name = 'Non-Color'
        _img[name] = i
    try:
        _img[name].name
    except ReferenceError:
        del _img[name]
        return tile(name)
    return _img[name]


def paint(t, colour, kind='stone', size=1.6, deep=0.7, bump=0.5, rough=0.85, metal=0.0, wear=0.0, bevel=0.0, blotch=0.25, dirt=0.0, sway=0.0, wet=0.0):
    """A material's painting over the colour (a socket or an RGB): one of the ground's own hand-painted tiles laid on from every side,
    blotches of light and dark, edges caught by the light, grime in the corners."""
    n, l = t.nodes, t.links
    b = next((x for x in n if x.type == 'BSDF_PRINCIPLED'), None) or n.new('ShaderNodeBsdfPrincipled')
    out = next((x for x in n if x.type == 'OUTPUT_MATERIAL'), None) or n.new('ShaderNodeOutputMaterial')
    if not out.inputs[0].is_linked:
        l.new(b.outputs[0], out.inputs[0])

    def mix(a, c, f, mode='MULTIPLY'):
        m = n.new('ShaderNodeMix')
        m.data_type, m.blend_type = 'RGBA', mode
        for sock, v in ((m.inputs[0], f), (m.inputs[6], a), (m.inputs[7], c)):
            if hasattr(v, 'links'):
                l.new(v, sock)
            else:
                sock.default_value = v if isinstance(v, (int, float)) else (*v[:3], 1)
        return m.outputs[2]

    geo = n.new('ShaderNodeNewGeometry')
    at = geo.outputs['Position']
    col = colour
    if kind:
        sc = n.new('ShaderNodeVectorMath')
        sc.operation = 'SCALE'
        sc.inputs[3].default_value = 1 / size
        l.new(at, sc.inputs[0])
        im = n.new('ShaderNodeTexImage')
        im.image, im.projection, im.projection_blend = tile(kind), 'BOX', 0.25
        l.new(sc.outputs[0], im.inputs[0])
        # (128 leaves the colour be.)
        g = n.new('ShaderNodeMath')
        g.operation = 'MULTIPLY_ADD'
        g.inputs[1].default_value, g.inputs[2].default_value = 2 * 1.35 * deep, 1 - 1.35 * deep
        l.new(im.outputs[0], g.inputs[0])
        grey = n.new('ShaderNodeCombineColor')
        for i in range(3):
            l.new(g.outputs[0], grey.inputs[i])
        col = mix(col, grey.outputs[0], 1.0)
    if blotch:
        no = n.new('ShaderNodeTexNoise')
        no.inputs['Scale'].default_value, no.inputs['Detail'].default_value = 0.9, 4
        l.new(at, no.inputs[0])
        r = n.new('ShaderNodeValToRGB')
        r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = 0.3, 0.7
        k = 1 - blotch
        r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (k * 0.92, k * 0.96, k * 1.08, 1), (1 + blotch, 1 + blotch * 0.9, 1 + blotch * 0.6, 1)
        l.new(no.outputs[0], r.inputs[0])
        col = mix(col, r.outputs[0], 1.0)
    normal = None
    if bevel:
        bv = n.new('ShaderNodeBevel')
        bv.samples = 4
        bv.inputs[0].default_value = bevel
        normal = bv.outputs[0]
        if wear:
            # Where the rounded normal parts from the flat one is an edge: worn pale.
            d = n.new('ShaderNodeVectorMath')
            d.operation = 'DOT_PRODUCT'
            l.new(normal, d.inputs[0])
            l.new(geo.outputs['Normal'], d.inputs[1])
            m = n.new('ShaderNodeMapRange')
            m.inputs[1].default_value, m.inputs[2].default_value, m.inputs[3].default_value, m.inputs[4].default_value = 0.995, 0.86, 0, wear
            l.new(d.outputs['Value'], m.inputs[0])
            col = mix(col, (1.9, 1.85, 1.75), m.outputs[0])
    if dirt:
        ao = n.new('ShaderNodeAmbientOcclusion')
        ao.samples = 4
        ao.inputs['Distance'].default_value = 0.35
        m = n.new('ShaderNodeMapRange')
        m.inputs[1].default_value, m.inputs[2].default_value, m.inputs[3].default_value, m.inputs[4].default_value = 0.35, 0.95, dirt, 0
        l.new(ao.outputs['AO'], m.inputs[0])
        col = mix(col, (0.32, 0.3, 0.3), m.outputs[0])
    if hasattr(col, 'links'):
        l.new(col, b.inputs['Base Color'])
    else:
        b.inputs['Base Color'].default_value = (*col[:3], 1)
    if kind and bump:
        bm = n.new('ShaderNodeBump')
        bm.inputs['Strength'].default_value, bm.inputs['Distance'].default_value = bump, 0.03 * size
        l.new(im.outputs[0], bm.inputs['Height'])
        if normal:
            l.new(normal, bm.inputs['Normal'])
        normal = bm.outputs[0]
    if normal:
        l.new(normal, b.inputs['Normal'])
    b.inputs['Roughness'].default_value, b.inputs['Metallic'].default_value = rough, metal
    if wet:
        b.inputs['Coat Weight'].default_value, b.inputs['Coat Roughness'].default_value = wet, 0.25
    if sway:
        moves(t, (sway, 0, 0))
    return b


def moves(t, v):
    a = t.nodes.new('ShaderNodeOutputAOV')
    a.aov_name = 'move'
    a.inputs[0].default_value = (*v, 1)


def stuff(name, colour, **k):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    paint(m.node_tree, colour, **k)
    return m


def glow(name, colour, power, group=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0, 0, 0, 1)
    b.inputs['Emission Color'].default_value, b.inputs['Emission Strength'].default_value = (*colour, 1), power
    return m


# ---- the game's props ----
def prop(name, x, z, tall=None, turn=0.0, y=0.0, tint=None, scale=None, glowing=1.0, lit='lamps', leaf=None, lean=0.0, unlit=False, **k):
    """One of the game's props stood on y, so many metres tall. `tint` multiplies its colours; `leaf` dresses its crown in leaves:
    (how many, how big, colour or None); `unlit` leaves its fire to be drawn live by the game; the rest as `paint`."""
    before = set(S().objects)
    bpy.ops.import_scene.gltf(filepath=f"{S()['props']}/{name}.glb")
    got = [o for o in S().objects if o not in before]
    root = bpy.data.objects.new(name, None)
    S().collection.objects.link(root)
    for o in got:
        if o.parent is None:
            o.parent = root
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in got if o.type == 'MESH' for c in o.bound_box]
    lo, hi = min(p.z for p in pts), max(p.z for p in pts)
    f = scale or (tall / (hi - lo) if tall else 1)
    root.scale = (f, f, f)
    root.rotation_euler = (lean, 0, turn)
    root.location = P(x, y, z) - Vector((0, 0, lo * f))
    bpy.context.view_layer.update()
    k = {**dict(kind='stone', size=1.4, deep=0.55, bump=0.35, bevel=0.02, wear=0.35, dirt=0.5), **k}
    done = set()
    for o in got:
        if o.type != 'MESH':
            continue
        for sl in o.material_slots:
            m = sl.material
            if m is None or m.name in done:
                continue
            done.add(m.name)
            t = m.node_tree
            b = next((q for q in t.nodes if q.type == 'BSDF_PRINCIPLED'), None)
            if not b:
                continue
            if '_glow' in m.name:
                b.inputs['Emission Strength'].default_value *= glowing
                o.lightgroup = lit if len(o.material_slots) == 1 else ''
                continue
            src = b.inputs['Base Color']
            c = src.links[0].from_socket if src.is_linked else tuple(src.default_value)[:3]
            if tint and not (isinstance(tint, dict)):
                mx = t.nodes.new('ShaderNodeMix')
                mx.data_type, mx.blend_type = 'RGBA', 'MULTIPLY'
                mx.inputs[0].default_value = 1
                if hasattr(c, 'links'):
                    t.links.new(c, mx.inputs[6])
                else:
                    mx.inputs[6].default_value = (*c, 1)
                mx.inputs[7].default_value = (*tint, 1)
                c = mx.outputs[2]
            elif tint:
                c = next((v for w, v in tint.items() if w in m.name), c)
            kk = dict(k)
            if 'Wood' in m.name:
                kk['kind'] = 'wood'
            if 'Snow' in m.name:
                kk.update(kind='snow', bump=0.2, deep=0.3, wear=0, dirt=0)
            if any(w in m.name for w in ('Green', 'Leaves', 'Leaf')):
                kk.update(kind='moss', size=0.8, wear=0, sway=0.6)
            paint(t, c, **kk)
    if leaf:
        n, big, colour = leaf[:3]
        leaves(got, n, big, colour, *(leaf[3:]))
    if unlit:
        import bmesh
        for o in got:
            if o.type != 'MESH':
                continue
            fire = [i for i, m in enumerate(o.data.materials) if m and '_glow' in m.name]
            bm = bmesh.new()
            bm.from_mesh(o.data)
            bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index in fire], context='FACES')
            bm.to_mesh(o.data)
            bm.free()
    return root


def colour_at(o):
    """Each face's own colour (linear), whether a flat colour, a corner colour or an atlas gives it."""
    me = o.data
    out = np.zeros((len(me.polygons), 3))
    mi = np.empty(len(me.polygons), int)
    me.polygons.foreach_get('material_index', mi)
    first = np.empty(len(me.polygons), int)
    me.polygons.foreach_get('loop_start', first)
    names = []
    for k, m in enumerate(me.materials):
        names.append(m.name)
        t = m.node_tree
        im = next((q for q in t.nodes if q.type == 'TEX_IMAGE' and q.image and q.image.filepath.find('ground') < 0 and q.projection != 'BOX'), None)
        w = mi == k
        if im and me.uv_layers:
            uv = np.empty(len(me.loops) * 2)
            me.uv_layers.active.data.foreach_get('uv', uv)
            uv = uv.reshape(-1, 2)
            wd, hg = im.image.size
            px = np.empty(wd * hg * 4, np.float32)
            im.image.pixels.foreach_get(px)
            px = px.reshape(hg, wd, 4)
            mid = (uv[first] + uv[first + 1] + uv[first + 2]) / 3
            c = px[(np.clip(mid[:, 1] % 1, 0, .999) * hg).astype(int), (np.clip(mid[:, 0] % 1, 0, .999) * wd).astype(int), :3]
            out[w] = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)[w]
        elif me.color_attributes:
            a = me.color_attributes[0]
            v = np.empty(len(a.data) * 4, np.float32)
            a.data.foreach_get('color', v)
            v = v.reshape(-1, 4)[:, :3]
            if a.domain == 'POINT':
                vi = np.empty(len(me.loops), int)
                me.loops.foreach_get('vertex_index', vi)
                v = v[vi]
            out[w] = v[first][w]
    return out, mi, names


def is_leaf(c, mi, names):
    named = np.array([any(w in n for w in ('Green', 'Leaves', 'Leaf')) for n in names] or [False])
    if named.any():
        return named[mi]
    return (c[:, 1] > c[:, 2] * 1.35) & (c[:, 1] > c[:, 0] * 1.05)


def spread(o, pick, n, rng):
    """So many points over an object's chosen faces, in the world, with the faces' normals."""
    me = o.data
    me.calc_loop_triangles()
    t = np.empty(len(me.loop_triangles) * 3, int)
    me.loop_triangles.foreach_get('vertices', t)
    pf = np.empty(len(me.loop_triangles), int)
    me.loop_triangles.foreach_get('polygon_index', pf)
    v = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get('co', v)
    M = np.array(o.matrix_world)
    v = v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
    t = t.reshape(-1, 3)
    t, pf = t[pick[pf]], pf[pick[pf]]
    if not len(t):
        return None
    a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]
    nm = np.cross(b - a, c - a)
    ar = np.linalg.norm(nm, axis=1)
    i = rng.choice(len(t), n, p=ar / ar.sum())
    r1, r2 = np.sqrt(rng.random(n)), rng.random(n)
    p = a[i] * (1 - r1)[:, None] + b[i] * (r1 * (1 - r2))[:, None] + c[i] * (r1 * r2)[:, None]
    return p, nm[i] / (ar[i][:, None] + 1e-12), pf[i], ar.sum()


def quads(name, verts, faces, mat, shade=None):
    me = bpy.data.meshes.new(name)
    v, f = np.asarray(verts, np.float32), np.asarray(faces, np.int32)
    k = f.shape[1]
    me.vertices.add(len(v))
    me.vertices.foreach_set('co', v.ravel())
    me.loops.add(f.size)
    me.loops.foreach_set('vertex_index', f.ravel())
    me.polygons.add(len(f))
    me.polygons.foreach_set('loop_start', np.arange(0, f.size, k, dtype=np.int32))
    me.polygons.foreach_set('loop_total', np.full(len(f), k, np.int32))
    if shade is not None:
        a = me.color_attributes.new('shade', 'FLOAT_COLOR', 'POINT')
        a.data.foreach_set('color', np.c_[shade, np.ones(len(shade))].astype(np.float32).ravel())
    me.update(calc_edges=True)
    me.materials.append(mat)
    o = bpy.data.objects.new(name, me)
    S().collection.objects.link(o)
    return o


def blade_stuff(name, through=0.45, sway=1.0, rough=0.6):
    """Leaves and grass: their corners' own colour, the sun coming through them."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    t = m.node_tree
    n, l = t.nodes, t.links
    a = n.new('ShaderNodeVertexColor')
    a.layer_name = 'shade'
    b = n['Principled BSDF']
    b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = 0.25
    l.new(a.outputs[0], b.inputs['Base Color'])
    tr = n.new('ShaderNodeBsdfTranslucent')
    l.new(a.outputs[0], tr.inputs[0])
    mx = n.new('ShaderNodeMixShader')
    mx.inputs[0].default_value = through
    l.new(b.outputs[0], mx.inputs[1])
    l.new(tr.outputs[0], mx.inputs[2])
    l.new(mx.outputs[0], n['Material Output'].inputs[0])
    moves(t, (sway, 0, 0))
    return m


def leaves(objs, n, big, colour=None, puff=0.35, droop=0.25, pick=None, long=1.7, seed=3):
    """A crown dressed in leaves: little folded blades all over it, standing off it a little, its own faces behind them."""
    rng = np.random.default_rng(seed)
    meshes = [o for o in objs if o.type == 'MESH']
    info = []
    for o in meshes:
        c, mi, names = colour_at(o)
        w = (pick or is_leaf)(c, mi, names)
        if w.any():
            info.append((o, c, w))
    if not info:
        print('no leaves on', [o.name for o in meshes])
        return
    V, C = [], []
    for o, c, w in info:
        got = spread(o, w, n // len(info), rng)
        p, nm, face, area = got
        k = len(p)
        nm = np.where((nm[:, 2:3] < 0) & (rng.random((k, 1)) < 0.5), -nm, nm)
        d = nm * 0.6 + rng.normal(size=(k, 3)) * 0.55 + np.array([0, 0, -droop])
        d /= np.linalg.norm(d, axis=1)[:, None]
        side = np.cross(d, rng.normal(size=(k, 3)))
        side /= np.linalg.norm(side, axis=1)[:, None]
        up = np.cross(side, d)
        s = big * rng.uniform(0.6, 1.3, (k, 1))
        p = p + nm * big * puff * rng.uniform(-0.6, 1.6, (k, 1)) * 2
        v = np.stack([p, p + d * s * .5 * long + side * s * .42 + up * s * .12, p + d * s * long, p + d * s * .5 * long - side * s * .42 + up * s * .12], 1)
        base = np.array(colour)[None] if colour is not None else c[face]
        hue = rng.normal(0, 0.13, (k, 1)) * np.array([[1.4, 0.4, -0.6]])
        cc = np.clip(base * (1 + hue) * rng.uniform(0.6, 1.45, (k, 1)), 0.002, 1)
        V.append(v.reshape(-1, 3))
        C.append(np.repeat(cc, 4, 0))
    v = np.concatenate(V)
    quads('leaves', v, np.arange(len(v)).reshape(-1, 4), blade_stuff('leaf'), np.concatenate(C))


def grass(n, where, colour, tip, tall=(0.12, 0.3), wide=0.014, seed=5, bend=0.45, height=None, clump=0.0, sway=1.0, keep=None):
    """Blades over a stretch (x0, x1, z0, z1), darker at the foot; `keep(x, z)` says where they may stand."""
    rng = np.random.default_rng(seed)
    x0, x1, z0, z1 = where
    # (More of them near.)
    x, z = rng.uniform(x0, x1, n), z1 - (z1 - z0) * rng.random(n) ** 1.5
    if clump:
        cx, cz = rng.uniform(x0, x1, max(4, n // 60)), z1 - (z1 - z0) * rng.random(max(4, n // 60)) ** 1.5
        i = rng.integers(0, len(cx), n)
        w = rng.random(n) < clump
        x, z = np.where(w, cx[i] + rng.normal(0, .07, n), x), np.where(w, cz[i] + rng.normal(0, .07, n), z)
    if keep:
        w = keep(x, z)
        x, z = x[w], z[w]
    n = len(x)
    y = height(x, z) if height else np.zeros(n)
    # (Short before the dais, so it's seen whole.)
    h = rng.uniform(*tall, n) * np.where(z > -.9, np.clip(.3 + (np.hypot(x * .8, z) - 1.45) * .5 * (z < .4) + np.clip(np.abs(x) - 1.7, 0, 1) * .5, .3, 1), 1)
    a = rng.uniform(0, 2 * np.pi, n)
    lean = rng.uniform(0.1, 1, n) * bend
    ax, az = np.cos(a), np.sin(a)
    # (Turned mostly to the camera, so none is seen edge on.)
    b = rng.normal(0, 0.7, n)
    sx, sz = np.cos(b) * wide, np.sin(b) * wide
    big = np.clip(1 + (6 - z) * 0.03, 1, 2.2)
    sx, sz = sx * big, sz * big

    def at(k, w):
        q = lean * h * k * k
        return np.stack([x + ax * q + sx * w, -(z + az * q + sz * w), y + h * k * (1 - 0.25 * lean * k)], 1)
    v = np.stack([at(0, -1), at(0, 1), at(.55, -.75), at(.55, .75), at(1, 0)], 1)
    j = np.arange(n)[:, None] * 5
    f3 = np.concatenate([j + [0, 1, 3], j + [0, 3, 2], j + [2, 3, 4]])
    c0, c1 = np.array(colour), np.array(tip)
    var = rng.uniform(0.65, 1.35, (n, 1, 1)) * (1 + rng.normal(0, .1, (n, 1, 1)) * np.array([[[1.3, .3, -.5]]]))
    k = np.array([0, 0, .55, .55, 1])[None, :, None]
    c = np.clip((c0 * (1 - k) + c1 * k) * var, 0.002, 1)
    return quads('grass', v.reshape(-1, 3), f3, blade_stuff('blade', 0.5, sway), c.reshape(-1, 3))


# ---- the dais and what it stands on ----
def solid(name, verts, faces, mat, bevel=0.0, seg=2, smooth=False):
    me = bpy.data.meshes.new(name)
    me.from_pydata([P(*v) for v in verts], [], faces)
    me.update()
    me.materials.append(mat)
    o = bpy.data.objects.new(name, me)
    S().collection.objects.link(o)
    bpy.context.view_layer.objects.active = o
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    if bevel:
        m = o.modifiers.new('b', 'BEVEL')
        m.width, m.segments, m.limit_method = bevel, seg, 'ANGLE'
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    return o


def ring(r0, r1, y, h, n, mats, gap=0.012, jitter=0.004, bevel=0.012, turn=0.0, rng=None, sag=0.0, arc=(0, 2 * math.pi), flare=0.0):
    """A course of wedge stones: from r0 to r1, tops at y, h deep, n round it, no two quite level."""
    rng = rng or random.Random(int(r1 * 1000))
    mats = mats if isinstance(mats, (list, tuple)) else [mats]
    for m in range(len(mats)):
        V, F = [], []
        for i in range(n):
            if hash((i * 7919 + int(r1 * 997)) % 1009) % len(mats) != m:
                continue
            span = (arc[1] - arc[0]) / n
            a0, a1 = turn + arc[0] + i * span, turn + arc[0] + (i + 1) * span
            dy = rng.uniform(-jitter, jitter) - sag * rng.random() ** 4
            dr = rng.uniform(-jitter, jitter) * 1.5
            k = max(2, int(span * r1 / 0.09))
            base = len(V)
            for lev in (0, 1):
                for j in range(k + 1):
                    for r in (r0 + gap / 2, r1 - gap / 2 + dr + (flare if lev == 0 else 0)):
                        g = gap / 2 / max(r, 0.05)
                        a = a0 + g + (a1 - a0 - 2 * g) * j / k
                        V.append((math.sin(a) * r, y + dy - (h if lev == 0 else 0), math.cos(a) * r))
            w = 2 * (k + 1)
            for j in range(k):
                q = base + 2 * j
                F += [(q + w, q + w + 2, q + w + 3, q + w + 1), (q, q + 1, q + 3, q + 2), (q + 1, q + w + 1, q + w + 3, q + 3), (q, q + 2, q + w + 2, q + w)]
            F += [(base, base + w, base + w + 1, base + 1), (base + 2 * k, base + 2 * k + 1, base + 2 * k + 1 + w, base + 2 * k + w)]
        if V:
            solid('ring', V, F, mats[m], bevel)


def lathe(profile, mat, n=96, smooth=False, bevel=0.0):
    """Turned: (radius, height) from the middle of the top outwards and down."""
    V, F = [], []
    for i in range(n):
        a = 2 * math.pi * i / n
        V += [(math.sin(a) * r, y, math.cos(a) * r) for r, y in profile]
    k = len(profile)
    for i in range(n):
        for j in range(k - 1):
            F.append((i * k + j, i * k + j + 1, (i + 1) % n * k + j + 1, (i + 1) % n * k + j))
    return solid('lathe', V, F, mat, bevel, smooth=smooth)


def band(r0, r1, y, mat, n=128, h=0.008):
    """A flat inlaid band."""
    return lathe([(r0, y - 0.01), (r0, y + h), (r1, y + h), (r1, y - 0.01)], mat, n)


def star(points, r0, r1, y, mat, h=0.006, turn=0.0, at=(0, 0)):
    """A flat inlaid star of `points`."""
    V = [(at[0], y + h, at[1])]
    for i in range(points * 2):
        a, r = turn + math.pi * i / points, r1 if i % 2 == 0 else r0
        V.append((at[0] + math.sin(a) * r, y + h, at[1] + math.cos(a) * r))
    return solid('star', V, [(0, i + 1, (i + 1) % (points * 2) + 1) for i in range(points * 2)], mat)


def stroke(pts, w, y, mat, h=0.006):
    """An inlaid line through points (x, z)."""
    V, F = [], []
    for i, (x, z) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
        dx, dz = b[0] - a[0], b[1] - a[1]
        q = math.hypot(dx, dz) or 1
        ww = w[i] if isinstance(w, (list, tuple)) else w
        V += [(x - dz / q * ww, y + h, z + dx / q * ww), (x + dz / q * ww, y + h, z - dx / q * ww)]
    for i in range(len(pts) - 1):
        F.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    return solid('stroke', V, F, mat)


def box(x, y, z, w, h, d, mat, turn=0.0, bevel=0.015, taper=1.0, tilt=0.0):
    V = []
    M = Matrix.Rotation(turn, 3, 'Y') @ Matrix.Rotation(tilt, 3, 'Z')
    for yy, k in ((-h / 2, 1), (h / 2, taper)):
        for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            q = M @ Vector((a * w / 2 * k, yy, b * d / 2 * k))
            V.append((x + q.x, y + q.y, z + q.z))
    return solid('box', V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], mat, bevel)


def pave(where, size, mats, y=0.0, gap=0.02, jitter=0.012, h=0.12, pattern='rows', skip=None, bevel=0.012, turn=0.0, seed=2):
    """Laid stones over (x0, x1, z0, z1): rows, or a herringbone of bricks (size = long, short)."""
    rng = random.Random(seed)
    x0, x1, z0, z1 = where
    V, F = [[] for _ in mats], [[] for _ in mats]
    c, s = math.cos(turn), math.sin(turn)

    def put(cx, cz, w, d, a):
        X, Z = cx * c - cz * s, cx * s + cz * c
        if not (x0 <= X <= x1 and z0 <= Z <= z1) or skip and skip(X, Z):
            return
        i = rng.randrange(len(mats))
        a += turn
        ca, sa, dy, b = math.cos(a), math.sin(a), rng.uniform(-jitter, jitter), len(V[i])
        tx, tz = rng.uniform(-1, 1) * jitter * .7, rng.uniform(-1, 1) * jitter * .7
        for lev in (0, 1):
            for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                u, v = p * (w - gap) / 2, q * (d - gap) / 2
                V[i].append((X + u * ca - v * sa, y + dy + tx * p + tz * q - (0 if lev else h), Z + u * sa + v * ca))
        F[i].extend([(b, b + 1, b + 2, b + 3), (b + 7, b + 6, b + 5, b + 4), (b, b + 4, b + 5, b + 1), (b + 1, b + 5, b + 6, b + 2), (b + 2, b + 6, b + 7, b + 3), (b + 3, b + 7, b + 4, b)])
    reach = max(abs(x0), abs(x1), abs(z0), abs(z1)) * 1.5
    if pattern == 'herring':
        L, W = size
        m = int(reach / W) + 2
        for i in range(-m, m):
            for j in range(-m // 2, m // 2):
                # (Two bricks at right angles, stepping.)
                ox, oz = i * W + j * L, i * W - j * L
                put(ox + L / 2, oz + W / 2, L, W, 0)
                put(ox + W / 2 + 0, oz + W + L / 2, W, L, 0)
    else:
        L, W = size
        for j in range(-int(reach / W) - 1, int(reach / W) + 2):
            x = -reach + rng.random() * L
            while x < reach:
                w = L * rng.uniform(0.7, 1.35)
                put(x + w / 2, j * W, w, W, 0)
                x += w
    for i, m in enumerate(mats):
        if V[i]:
            solid('pave', V[i], F[i], m, bevel, 1)


def ground(mat, y=-0.42, hill=None, x=(-30, 30), z=(-90, 9), n=(120, 160)):
    """The lie of the land: a sheet, `hill(x, z)` high."""
    xs = np.linspace(-1, 1, n[0])
    xs = np.sign(xs) * np.abs(xs) ** 1.8 * (x[1] - x[0]) / 2 + (x[0] + x[1]) / 2
    zs = z[1] - (z[1] - z[0]) * np.linspace(0, 1, n[1]) ** 1.9
    V = [(a, y + (hill(a, b) if hill else 0), b) for b in zs for a in xs]
    F = [(j * n[0] + i, j * n[0] + i + 1, (j + 1) * n[0] + i + 1, (j + 1) * n[0] + i) for j in range(n[1] - 1) for i in range(n[0] - 1)]
    o = solid('ground', V, F, mat, smooth=True)
    return o


def water(where, y, colour, rough=0.06, wave=0.12, scale=3.0):
    m = bpy.data.materials.new('water')
    m.use_nodes = True
    t = m.node_tree
    n, l = t.nodes, t.links
    b = n['Principled BSDF']
    b.inputs['Base Color'].default_value, b.inputs['Roughness'].default_value = (*colour, 1), rough
    b.inputs['Specular IOR Level'].default_value = 0.9
    g, no, bm, mp = n.new('ShaderNodeNewGeometry'), n.new('ShaderNodeTexNoise'), n.new('ShaderNodeBump'), n.new('ShaderNodeMapping')
    l.new(g.outputs['Position'], mp.inputs[0])
    mp.inputs['Scale'].default_value = (1, 2.2, 1)
    l.new(mp.outputs[0], no.inputs[0])
    no.inputs['Scale'].default_value, no.inputs['Detail'].default_value = scale, 3
    bm.inputs['Strength'].default_value, bm.inputs['Distance'].default_value = wave, 0.1
    l.new(no.outputs[0], bm.inputs['Height'])
    l.new(bm.outputs[0], b.inputs['Normal'])
    moves(t, (0, 1, 0))
    x0, x1, z0, z1 = where
    return solid('water', [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [(0, 1, 2, 3)], m)


def rock(x, z, size, mat, y=0.0, seed=0, flat=0.75, sharp=0.35, cut=3):
    """A boulder of our own: hewn, not round."""
    import bmesh
    rng = random.Random(seed * 131 + 7)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=cut, radius=1)
    planes = [(Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))).normalized(), rng.uniform(0.55, 0.9)) for _ in range(14)]
    for v in bm.verts:
        for nrm, d in planes:
            k = v.co.dot(nrm)
            if k > d:
                v.co -= nrm * (k - d) * (1 - sharp * 0.2)
        v.co += Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))) * 0.012
    me = bpy.data.meshes.new('rock')
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    o = bpy.data.objects.new('rock', me)
    S().collection.objects.link(o)
    s = size if isinstance(size, (tuple, list)) else (size, size * flat, size)
    o.scale = (s[0], s[2], s[1])
    o.rotation_euler = (0, 0, rng.uniform(0, 6.28))
    o.location = P(x, y, z)
    return o


def shoot(out):
    s = S()
    s.render.image_settings.media_type = 'MULTI_LAYER_IMAGE'
    s.render.image_settings.file_format = 'OPEN_EXR_MULTILAYER'
    s.render.image_settings.color_depth = '16'
    s.render.filepath = out
    bpy.ops.render.render(write_still=True)


# ---- far country ----
def topped(name, side, top, y0=0.45, y1=0.75, size=6, kind='rock', line=None, bump=0.8):
    """Rock with something lain on it (snow, grass): wherever it faces up, and, over `line` (m), more of it."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    t = m.node_tree
    n, l = t.nodes, t.links
    g, s, r, no, a = n.new('ShaderNodeNewGeometry'), n.new('ShaderNodeSeparateXYZ'), n.new('ShaderNodeMapRange'), n.new('ShaderNodeTexNoise'), n.new('ShaderNodeMath')
    l.new(g.outputs['Normal'], s.inputs[0])
    no.inputs['Scale'].default_value, no.inputs['Detail'].default_value = 3 / size, 6
    l.new(g.outputs['Position'], no.inputs[0])
    a.operation = 'MULTIPLY_ADD'
    a.inputs[1].default_value, a.inputs[2].default_value = 0.6, -0.3
    l.new(no.outputs[0], a.inputs[0])
    b = n.new('ShaderNodeMath')
    l.new(a.outputs[0], b.inputs[0])
    l.new(s.outputs[2], b.inputs[1])
    r.inputs[1].default_value, r.inputs[2].default_value = y0, y1
    l.new(b.outputs[0], r.inputs[0])
    mx = n.new('ShaderNodeMix')
    mx.data_type = 'RGBA'
    l.new(r.outputs[0], mx.inputs[0])
    mx.inputs[6].default_value, mx.inputs[7].default_value = (*side, 1), (*top, 1)
    paint(t, mx.outputs[2], kind=kind, size=size, deep=.5, bump=bump)
    return m


def strata(name, colours, step=1.2, size=5, sway=0.5):
    """Banded rock, as the red country's."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    t = m.node_tree
    n, l = t.nodes, t.links
    g, s, no, a, fr, rp = n.new('ShaderNodeNewGeometry'), n.new('ShaderNodeSeparateXYZ'), n.new('ShaderNodeTexNoise'), n.new('ShaderNodeMath'), n.new('ShaderNodeMath'), n.new('ShaderNodeValToRGB')
    l.new(g.outputs['Position'], s.inputs[0])
    l.new(g.outputs['Position'], no.inputs[0])
    no.inputs['Scale'].default_value = 0.35
    a.operation = 'MULTIPLY_ADD'
    a.inputs[1].default_value = sway * step * 2
    l.new(no.outputs[0], a.inputs[0])
    l.new(s.outputs[2], a.inputs[2])
    d = n.new('ShaderNodeMath')
    d.operation = 'MULTIPLY'
    d.inputs[1].default_value = 1 / (step * len(colours))
    l.new(a.outputs[0], d.inputs[0])
    fr.operation = 'FRACT'
    l.new(d.outputs[0], fr.inputs[0])
    l.new(fr.outputs[0], rp.inputs[0])
    e = rp.color_ramp.elements
    while len(e) < len(colours):
        e.new(0.5)
    for i, c in enumerate(colours):
        e[i].position, e[i].color = i / len(colours), (*c, 1)
    paint(t, rp.outputs[0], kind='rock', size=size, deep=.6, bump=.8)
    return m


def _field(seed):
    from mathutils import noise
    return lambda x, y, z=0.0: noise.noise(Vector((x + seed * 17.3, y - seed * 9.1, z + seed * 3.7)))


def peak(x, z, r, h, mat, y=-0.5, seed=1, sharp=1.25, n=(150, 60)):
    """A mountain: ridges running down from its top."""
    f = _field(seed)
    V, F = [(0, 0, 0)], []
    top = h * (1 + .1 * f(.3, .2))
    V[0] = (x, y + top, z)
    for j in range(1, n[1]):
        q = j / (n[1] - 1)
        for i in range(n[0]):
            a = 2 * math.pi * i / n[0]
            cx, cz = math.sin(a), math.cos(a)
            rr = r * q * (1 + .25 * f(cx * 1.3, cz * 1.3))
            ridge = 1 - abs(f(cx * 2.6, cz * 2.6, q * .8)) * 2.2
            fine = abs(f(cx * q * 9, cz * q * 9, 3)) + .5 * abs(f(cx * q * 20, cz * q * 20, 7))
            hh = h * ((1 - q) ** sharp + (.2 * ridge - .16 * fine) * math.sin(math.pi * min(1, q * 1.15)) * .8)
            V.append((x + cx * rr, y + max(hh, -.5), z + cz * rr))
    for i in range(n[0]):
        F.append((0, 1 + i, 1 + (i + 1) % n[0]))
        for j in range(n[1] - 2):
            p, q = 1 + j * n[0], 1 + (j + 1) * n[0]
            k = (i + 1) % n[0]
            F.append((p + i, q + i, q + k, p + k))
    return solid('peak', V, F, mat)


def mesa(x, z, r, h, mat, y=-0.5, seed=1, stretch=1.0, n=(140, 40)):
    """A flat-topped bluff, stepped and weathered."""
    f = _field(seed)
    V, F = [], []
    for j in range(n[1]):
        q = j / (n[1] - 1)
        for i in range(n[0]):
            a = 2 * math.pi * i / n[0]
            cx, cz = math.sin(a), math.cos(a)
            lay = math.floor(q * 6 + .6 * f(cx, cz, 5)) / 6
            foot = max(0, 1 - q / .3) ** 2 * .55
            rr = r * (1 + foot - .13 * lay + .28 * f(cx * 1.2, cz * 1.2) + .16 * abs(f(cx * 4.5, cz * 4.5, lay * 2)) + .05 * f(cx * 12, cz * 12, q * 6))
            V.append((x + cx * rr * stretch, y + h * q * (1 + .05 * f(cx * 2, cz * 2, 9)), z + cz * rr))
    m = n[0]
    for j in range(n[1] - 1):
        for i in range(m):
            k = (i + 1) % m
            F.append((j * m + i, j * m + k, (j + 1) * m + k, (j + 1) * m + i))
    b = (n[1] - 1) * m
    V.append((x, y + h * 1.01, z))
    F += [(b + i, b + (i + 1) % m, len(V) - 1) for i in range(m)]
    return solid('mesa', V, F, mat)


def scatter(n, where, size, mat, y=0.0, seed=1, flat=0.7, keep=None):
    """Loose stones."""
    rng = random.Random(seed)
    for i in range(n):
        x, z = rng.uniform(where[0], where[1]), rng.uniform(where[2], where[3])
        if keep and not keep(x, z):
            continue
        rock(x, z, rng.uniform(*size), mat, y, seed * 100 + i, flat, cut=2)


def crystal(x, z, tall, wide, mat, y=0.0, lean=(0, 0), turn=0.0, n=6):
    """A six-sided crystal, its point cut askew."""
    V = []
    for yy, r in ((-.1, .8), (.62, 1), (.68, .96)):
        for i in range(n):
            a = turn + 2 * math.pi * i / n
            V.append((math.sin(a) * r * wide, yy * tall, math.cos(a) * r * wide))
    V.append((wide * .25, tall, wide * .1))
    V = [(x + vx + lean[0] * vy, y + vy, z + vz + lean[1] * vy) for vx, vy, vz in V]
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(2) for i in range(n)]
    F += [(2 * n + i, 2 * n + (i + 1) % n, 3 * n) for i in range(n)]
    return solid('crystal', V, F, mat, wide * .05, 1)


def gem(name, colour, power, deep=0.4):
    """Crystal lit from within: brighter where it's thin."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    t = m.node_tree
    n, l = t.nodes, t.links
    b = n['Principled BSDF']
    b.inputs['Base Color'].default_value, b.inputs['Roughness'].default_value = (*[c * deep for c in colour], 1), .12
    b.inputs['Emission Color'].default_value = (*colour, 1)
    w, no, a = n.new('ShaderNodeLayerWeight'), n.new('ShaderNodeTexNoise'), n.new('ShaderNodeMath')
    w.inputs[0].default_value = .35
    no.inputs['Scale'].default_value = 4
    g = n.new('ShaderNodeNewGeometry')
    l.new(g.outputs['Position'], no.inputs[0])
    a.operation = 'MULTIPLY'
    l.new(w.outputs[1], a.inputs[0])
    l.new(no.outputs[0], a.inputs[1])
    c = n.new('ShaderNodeMath')
    c.operation = 'MULTIPLY_ADD'
    c.inputs[1].default_value, c.inputs[2].default_value = power * 2.2, power * .25
    l.new(a.outputs[0], c.inputs[0])
    l.new(c.outputs[0], b.inputs['Emission Strength'])
    return m


def pole(a, b, r, mat, r1=None, n=10, bevel=0.0):
    """A round post from a to b."""
    a, b = Vector(a), Vector(b)
    d = (b - a).normalized()
    u = d.cross(Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0))).normalized()
    v = d.cross(u)
    V = []
    for p, rr in ((a, r), (b, r if r1 is None else r1)):
        for i in range(n):
            q = p + (u * math.cos(2 * math.pi * i / n) + v * math.sin(2 * math.pi * i / n)) * rr
            V.append(tuple(q))
    F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n)), tuple(range(n, 2 * n))]
    return solid('pole', V, F, mat, bevel)


def horn(at, tall, r, mat, out=(1, 0), curl=0.5, n=10, k=14):
    """A tusk rising and curling inward or out."""
    V, F = [], []
    for j in range(k + 1):
        q = j / k
        o = math.sin(q * math.pi * .5 * (1 + curl)) * tall * .38
        cx, cy, cz = at[0] + out[0] * o, at[1] + q * tall, at[2] + out[1] * o
        for i in range(n):
            a = 2 * math.pi * i / n
            rr = r * (1 - q) ** .7 + .002
            V.append((cx + math.sin(a) * rr, cy, cz + math.cos(a) * rr))
    for j in range(k):
        for i in range(n):
            F.append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))
    return solid('horn', V, F, mat, smooth=True)
