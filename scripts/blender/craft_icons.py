"""Professions' icons (src/engine/professions.ts): the materials, the fourteen professions and what they make, each built
from simple shapes after WoW's own icon for it (the census: docs/professions.md), lit as the bag's icons are, on a dark ground glowing its colour.

    python3.11 scripts/blender/craft_icons.py <out dir> <lm_gather's out dir> [name ...]

Writes <out dir>/<name>.png (transparent, 320 px); scripts/craft_icons_pack.py lays each on its ground and ships them to public/crafts/."""
import bpy, bmesh, math, os, sys, random
from mathutils import Vector, Matrix, noise
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from propkit import rgb
OUT, HERBS, ONLY = sys.argv[1], sys.argv[2], sys.argv[3:]

def mat(col, rough=0.5, metal=0.0, glow=0.0, clear=0.0, dark=None, scale=3.0, coat=0.0, bump=0.25):
    """A painted surface: its colour, mottled toward `dark`, a little rough; `clear` lets light through, `glow` is its own light."""
    m = bpy.data.materials.new('m'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; c = rgb(col)
    d = rgb(dark) if dark else tuple(x * 0.35 for x in c)
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 5
    t = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(t.outputs['Object'], n.inputs['Vector'])
    r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = 0.36; r.color_ramp.elements[1].position = 0.62; r.color_ramp.elements[0].color = (*d, 1); r.color_ramp.elements[1].color = (*c, 1)
    nt.links.new(n.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    if bump: u = nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = bump; nt.links.new(n.outputs['Fac'], u.inputs['Height']); nt.links.new(u.outputs['Normal'], b.inputs['Normal'])
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat
    if clear: b.inputs['Transmission Weight'].default_value = clear; b.inputs['IOR'].default_value = 1.25
    if glow: nt.links.new(r.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = glow
    return m

def obj(bm, m, smooth=False, sub=0, bevel=0.0, solid=0.0):
    me = bpy.data.meshes.new('o'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('o', me); bpy.context.scene.collection.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth = smooth
    if solid: x = o.modifiers.new('s', 'SOLIDIFY'); x.thickness = solid; x.offset = 0
    if bevel: x = o.modifiers.new('b', 'BEVEL'); x.width = bevel; x.segments = 2; x.limit_method = 'ANGLE'
    if sub: x = o.modifiers.new('u', 'SUBSURF'); x.levels = x.render_levels = sub
    return o
def put(o, at=(0, 0, 0), rot=(0, 0, 0), size=1.0):
    s = size if isinstance(size, tuple) else (size,) * 3
    o.matrix_world = Matrix.LocRotScale(Vector(at), Matrix.Rotation(math.radians(rot[2]), 3, 'Z') @ Matrix.Rotation(math.radians(rot[1]), 3, 'Y') @ Matrix.Rotation(math.radians(rot[0]), 3, 'X'), Vector(s)); return o
def box(s, m, at=(0, 0, 0), rot=(0, 0, 0), bevel=0.04, taper=1.0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: k = taper if v.co.z > 0 else 1; v.co = Vector((v.co.x * s[0] * k, v.co.y * s[1] * k, v.co.z * s[2]))
    return put(obj(bm, m, bevel=bevel), at, rot)
def ball(r, m, at=(0, 0, 0), sc=(1, 1, 1), rot=(0, 0, 0), sub=3, rough=0.0, smooth=True, seed=0):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)
    for v in bm.verts: k = r * (1 + rough * noise.noise(v.co * 1.4 + Vector((seed, seed * 2, 0)))); v.co = Vector((v.co.x * sc[0], v.co.y * sc[1], v.co.z * sc[2])) * k
    return put(obj(bm, m, smooth), at, rot)
def lathe(prof, m, at=(0, 0, 0), rot=(0, 0, 0), n=32, smooth=True, sc=1.0):
    """A turned thing: (radius, height) up its own Z."""
    bm = bmesh.new(); rows = [[bm.verts.new((math.cos(i / n * math.tau) * max(r, 1e-3), math.sin(i / n * math.tau) * max(r, 1e-3), z)) for i in range(n)] for r, z in prof]
    for a, b in zip(rows, rows[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(list(reversed(rows[0]))); bm.faces.new(rows[-1]); return put(obj(bm, m, smooth), at, rot, sc)
def rod(a, b, r, m, r2=None, n=16):
    a, b = Vector(a), Vector(b); o = lathe([(r, 0), (r2 if r2 is not None else r, (b - a).length)], m, n=n); o.matrix_world = Matrix.Translation(a) @ (b - a).to_track_quat('Z', 'Y').to_matrix().to_4x4(); return o
def ring(r, w, m, at=(0, 0, 0), rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=w, major_segments=40, minor_segments=12); o = bpy.context.active_object; o.data.materials.append(m); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; return put(o, at, rot)
def line(pts, r, m, taper=False):
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; s = cu.splines.new('NURBS'); s.points.add(len(pts) - 1); s.use_endpoint_u = True; s.order_u = 3
    for i, p in enumerate(pts): s.points[i].co = (*p, 1); s.points[i].radius = 1 - i / len(pts) * 0.9 if taper else 1
    o = bpy.data.objects.new('c', cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(m); return o
def plate(pts, m, thick=0.1, bevel=0.03, sub=0, at=(0, 0, 0), rot=(0, 0, 0), wave=None, cut=0):
    """A flat shape drawn in x, z, facing the eye."""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in pts])
    if cut:
        bmesh.ops.triangulate(bm, faces=[f])
        for _ in range(cut): bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=1, use_grid_fill=True)
    if wave:
        for v in bm.verts: v.co.y += wave(v.co.x, v.co.z)
    return put(obj(bm, m, bool(wave), solid=thick, bevel=0 if wave else bevel), at, rot)
def gem(m, r=0.8, tall=0.75, n=8, table=0.5, at=(0, 0, 0), rot=(0, 0, 0), sc=(1, 1, 1)):
    """A cut stone, its table to the eye."""
    o = lathe([(0.02, -r * 0.95), (r, -0.05), (r, 0.08), (r * (table + 1) / 2 * 1.08, r * tall * 0.3), (r * table, r * tall * 0.42)], m, n=n, smooth=False); o.matrix_world = Matrix.LocRotScale(Vector(at), Matrix.Rotation(math.radians(90 + rot[0]), 3, 'X') @ Matrix.Rotation(math.radians(rot[2]), 3, 'Z'), Vector(sc))
    # (Its facets by turns lighter and darker, as a cut stone's are.)
    b = m.node_tree.nodes['Principled BSDF']; ramp = next(x for x in m.node_tree.nodes if x.type == 'VALTORGB'); c = ramp.color_ramp.elements[1].color[:3]
    for k in (0.45, 0.8, 1.5):
        q = m.copy(); r = next(x for x in q.node_tree.nodes if x.type == 'VALTORGB'); r.color_ramp.elements[0].color = (*[min(1, x * k * 0.7) for x in c], 1); r.color_ramp.elements[1].color = (*[min(1, x * k + (0.12 if k > 1 else 0)) for x in c], 1); o.data.materials.append(q)
    for p in o.data.polygons: p.material_index = 0 if len(p.vertices) > 4 else (1 + (p.index * 7 + p.index // n) % 3)
    return o
def shard(m, at, rot, r, h, n=6): return lathe([(r * 0.7, 0), (r, h * 0.62), (0.01, h)], m, at, rot, n=n, smooth=False)

STEEL, DSTEEL, GOLD, BRASS = ('#b8c0cc', 0.28, 0.9), ('#5a6270', 0.35, 0.8), ('#f0c040', 0.28, 0.9), ('#c08a34', 0.35, 0.85)
def M(t, **k): return mat(t[0], t[1], t[2], **k)
WOOD = lambda: mat('#8a5a30', 0.6, dark='#4e2e16', scale=5)

# ---- the materials
ORES = [('#d8702a', '#7a3410'), ('#8c8c96', '#44444c'), ('#e4eea0', '#8a985c'), ('#5cc49a', '#1c5a44'), ('#b4c4d8', '#5a6a88'), ('#22d08a', '#04583c')]
def ore(i):
    c, d = ORES[i - 1]
    if i < 3 or i == 5: ball(0.95, mat(c, 0.38, 0.45, dark=d, scale=2.2, bump=0.6), sc=(1.05, 0.9, 0.8), rot=(0, 24, 0), rough=0.5, seed=i * 3, sub=4); ball(0.24, mat(c, 0.4, 0.4, dark=d), (-0.72, -0.5, -0.72), rough=0.5, seed=i)
    elif i < 6:
        ball(0.95, mat(c, 0.2, 0.1, dark=d, scale=1.6, coat=0.6, bump=0.1), sc=(1.0, 0.85, 0.85), rot=(10, 20, 30), rough=0.7, seed=i * 5, sub=2, smooth=False); ball(0.3, mat(c, 0.2, dark=d, coat=0.6), (0.66, -0.5, -0.7), rough=0.4, seed=2, sub=1, smooth=False)
    else:
        m = mat(c, 0.2, 0.2, glow=0.12, dark=d, scale=1.4, coat=0.7); ball(0.62, m, rough=0.6, sub=1, smooth=False)
        for a, h in ((0, 1.05), (50, 0.8), (105, 0.9), (160, 0.75), (215, 0.9), (262, 0.7), (315, 0.95)): shard(m, (0, -0.1, 0), (0, a, 0), 0.32, h, 4)
LEATHER = [('#c4915a', '#8a5a2c'), ('#a84a1c', '#5e2208'), ('#a98a50', '#64481e'), ('#96603a', '#573218'), ('#8c3c34', '#4a1816'), ('#8a4a3c', '#3e1c1a')]
def leather(i):
    c, d = LEATHER[i - 1]; r = random.Random(i * 7); n = 22
    pts = [(math.cos(a) * k * 1.05, math.sin(a) * k) for a, k in ((j / n * math.tau, 0.86 + 0.18 * math.cos(4 * j / n * math.tau + 0.8) + r.random() * 0.12 - 0.06) for j in range(n))]
    plate(pts, mat(c, 0.55, dark=d, scale=4, bump=0.7), 0.11, wave=lambda x, z: 0.2 * math.sin(x * 2.1 + i) + 0.14 * math.sin(z * 2.6 + i * 2), cut=4, rot=(-8, 0, 12))
    line([(x * 0.86, -0.12 + 0.2 * math.sin(x * 0.86 * 2.1 + i) + 0.14 * math.sin(z * 0.86 * 2.6 + i * 2), z * 0.86) for x, z in pts + pts[:2]], 0.018, mat('#e8c890', 0.7)).rotation_euler = (math.radians(-8), math.radians(12), 0) # (stitched round)
CLOTH = [('#c8995c', '#8a6030', 0), ('#c8a0cc', '#7c5688', 0.3), ('#e0c8dc', '#9a7c9c', 0.45), ('#8c78cc', '#c86a4a', 0.2), ('#d03cc0', '#6a1274', 0.5), ('#5aa8e0', '#1c4a84', 0.5)]
def cloth(i):
    c, d, sheen = CLOTH[i - 1]; m = mat(c, 0.75 - sheen, dark=d, scale=2.4, coat=sheen, glow=0.05 if i > 3 else 0, bump=0.1)
    plate([(-0.95, 0.75), (0.95, 0.85), (0.9, -0.75), (0.2, -0.95), (-0.85, -0.7)], m, 0.05, wave=lambda x, z: 0.17 * math.sin(x * 6.5 + z * 1.4) + 0.1 * math.sin(z * 3 + x), cut=5, rot=(-10, 0, 10))
    o = lathe([(0.2, -1.0), (0.23, -0.95), (0.23, 0.95), (0.2, 1.0)], m, (0, -0.18, 0.78), (0, 90, 0)); rod((-1.12, -0.18, 0.78), (1.12, -0.18, 0.78), 0.07, WOOD())
    if i in (4, 6): # (runes, or frost, worked into it)
        g = mat('#ffd070' if i == 4 else '#c8f4ff', glow=1.4, bump=0)
        for x, z in ((-0.5, 0.1), (0.05, -0.2), (0.55, 0.15)): line([(x - 0.14, -0.27, z - 0.18), (x, -0.3, z + 0.18), (x + 0.14, -0.27, z - 0.1)], 0.026, g)
def herb(i):
    bpy.ops.import_scene.gltf(filepath=f'{HERBS}/gn_herb_{i}.glb'); ms = [o for o in bpy.context.selected_objects if o.type == 'MESH']; pts = [o.matrix_world @ v.co for o in ms for v in o.data.vertices]
    lo, hi = Vector([min(p[k] for p in pts) for k in range(3)]), Vector([max(p[k] for p in pts) for k in range(3)]); s = 2.0 / max(hi.x - lo.x, hi.z - lo.z); c = (lo + hi) / 2
    for o in ms: o.matrix_world = Matrix.Rotation(math.radians(24), 4, 'X') @ Matrix.Scale(s, 4) @ Matrix.Translation(-c) @ o.matrix_world
DUST = ['#58d048', '#9ce4f0', '#d8a4d8', '#f06c84', '#b040f0', '#8a90f8']
def dust(i):
    c = DUST[i - 1]; m = mat(c, 0.8, glow=0.5, scale=14, bump=0.9, dark=c)
    lathe([(1.0, 0), (0.94, 0.05), (0.66, 0.42), (0.36, 0.9), (0.1, 1.28), (0.01, 1.32)], m, (0, 0, -0.75), n=40); r = random.Random(i); g = mat('#ffffff', glow=2.5, bump=0)
    for _ in range(16): a, h = r.random() * math.tau, r.random(); ball(0.016 + r.random() * 0.026, g, (math.cos(a) * (0.98 - h * 0.7), -abs(math.sin(a)) * (0.98 - h * 0.7) - 0.05, -0.72 + h * 1.6), sub=1)
    if i == 5: [shard(mat('#c060ff', 0.2, glow=0.5, coat=0.6), (x, -0.3, -0.7), (10, a, 0), 0.2, h) for x, a, h in ((-0.45, -18, 1.0), (0.0, 4, 1.5), (0.45, 22, 1.1))]
GEMS = [('#f09a30', 5), ('#3ad030', 6), ('#f0b050', 6), ('#f0285c', 7), ('#f0304c', 0), ('#e02828', 0)]
def gemstone(i):
    c, n = GEMS[i - 1]; m = mat(c, 0.08, glow=0.14, clear=0.25, coat=1, scale=1.4, bump=0)
    if i == 1: [gem(m, r, 0.7, 4, 0.55, at, rot, (1.2, 1, 0.8)) for r, at, rot in ((0.5, (0.35, 0, -0.4), (0, 0, 20)), (0.4, (-0.45, 0, 0.3), (0, 0, 64)), (0.32, (0.52, 0, 0.55), (0, 0, 40)))]
    elif n: gem(m, 0.95, 0.8, n, 0.52, rot=(0, 0, 14), sc=(1, 1, 1.0 if i != 3 else 1.0))
    else:
        for x, a, h, r in (((-0.5, -24, 1.0, 0.26), (0.0, -4, 1.7, 0.34), (0.42, 20, 1.2, 0.28), (0.72, 40, 0.8, 0.2), (-0.78, -44, 0.7, 0.18)) if i == 6 else ((-0.45, -34, 1.3, 0.3), (0.1, 6, 1.4, 0.32), (0.55, 38, 1.3, 0.28), (0, -70, 1.0, 0.2))): shard(m, (x * 0.6, -0.1, -0.75), (6, a, 0), r, h)
        ball(0.6, mat('#7a4026' if i == 5 else '#4a1a22', 0.8), (0, 0, -0.85), (1.5, 1, 0.35), rough=0.4)
FISH = [('#5a9cc0', '#e09870', '#e8f0f0', 1.0), ('#4e6e70', '#8a5a5c', '#c4d4cc', 1.0), ('#2c9a94', '#d8a844', '#c8ece0', 1.0), ('#2c3e90', '#5a4a9a', '#e4dca0', 1.0), ('#e07818', '#f0b030', '#ffd880', 1.25), ('#2060d0', '#50b0f8', '#f0d860', 1.3)]
def fish(i):
    c, fin, belly, tall = FISH[i - 1]; m, f = mat(c, 0.3, 0.25, coat=0.6, scale=6), mat(fin, 0.4, scale=6); T = lambda o: setattr(o, 'matrix_world', Matrix.Rotation(math.radians(-28), 4, 'Y') @ o.matrix_world)
    parts = [ball(0.92, m, (0.05, 0, 0), (1.05, 0.34, 0.46 * tall), sub=4), ball(0.86, mat(belly, 0.35, 0.1, coat=0.5), (0.08, -0.03, -0.09), (1.0, 0.34, 0.4 * tall), sub=4)]
    parts += [plate([(-0.72, 0), (-1.2, 0.46), (-1.06, 0), (-1.2, -0.46)], f, 0.06), plate([(-0.42, 0.3 * tall), (-0.3, 0.72 * tall), (0.3, 0.58 * tall), (0.42, 0.34 * tall)], f, 0.06), plate([(-0.3, -0.3 * tall), (-0.34, -0.62 * tall), (0.1, -0.36 * tall)], f, 0.06), plate([(0.3, -0.06), (-0.06, -0.24), (0.04, 0.12)], f, 0.05, at=(0, -0.34, 0)),
        ball(0.095, mat('#f4e8b0', 0.2), (0.62, -0.25, 0.1)), ball(0.052, mat('#101010', 0.1), (0.64, -0.33, 0.1))]
    if i == 2: parts += [line([(0.95, -0.12, -0.05), (1.12, -0.24, -0.3), (1.0, -0.3, -0.62)], 0.022, f), line([(0.9, -0.12, -0.08), (0.96, -0.3, -0.36), (0.8, -0.34, -0.6)], 0.02, f)]
    for o in parts: T(o)
def rare(i):
    if i == 4: [ball(0.3 + 0.3 * k, mat('#5cf0b0', glow=1.4 - k * 0.4, bump=0, clear=0.0 if k < 1 else 0.6), sub=3) for k in (0, 1)]; [plate([(0, 0), (0.14, 0.2), (0, 0.5), (-0.14, 0.2)], mat('#3cc060', 0.4, glow=0.3), 0.04, at=(math.cos(a) * 0.85, 0, math.sin(a) * 0.85), rot=(0, math.degrees(a) * -1 + 40, 0)) for a in (0.4, 1.7, 2.9, 4.0, 5.3)]
    elif i == 5: # (lightning, crackling over a storm's heart)
        g = mat('#a4f0ff', glow=2.2, bump=0); ball(0.5, mat('#1c6ab0', 0.2, glow=0.4, coat=1), (0, 0.1, 0))
        for k in range(6): a = k * 1.05; r = random.Random(k); line([(math.cos(a) * d + r.random() * 0.24 - 0.12, -0.5 + d * 0.3, math.sin(a) * d + r.random() * 0.24 - 0.12) for d in (0.1, 0.35, 0.6, 0.85, 1.1)], 0.045, g, True)
    else:
        ball(0.9, mat('#3c70f0', 0.08, glow=0.35, coat=1, scale=1.6, bump=0), rough=0.05); g = mat('#dcf4ff', glow=1.5, bump=0)
        for k in range(3): a = math.radians(k * 60 + 30); u = (math.cos(a), math.sin(a)); line([(-u[0] * 0.6, -0.9, -u[1] * 0.6), (0, -0.98, 0), (u[0] * 0.6, -0.9, u[1] * 0.6)], 0.036, g); [line([(s * u[0] * 0.36, -0.96, s * u[1] * 0.36), (s * math.cos(a + t) * 0.6, -0.92, s * math.sin(a + t) * 0.6)], 0.026, g) for s in (-1, 1) for t in (-0.5, 0.5)]

# ---- the professions
def scroll(ink=None, glow=1.6):
    """A sheet of parchment, its ends rolled, a sigil on it."""
    p, d = mat('#dcc08c', 0.8, dark='#b08a50', scale=3), mat('#b8905a', 0.8, dark='#7c5628'); plate([(-0.62, -0.78), (0.62, -0.78), (0.62, 0.78), (-0.62, 0.78)], p, 0.04, wave=lambda x, z: 0.05 * math.sin(z * 4), cut=4, rot=(0, 10, 0))
    for z in (-0.82, 0.82): lathe([(0.1, -0.74), (0.15, -0.72), (0.15, 0.72), (0.1, 0.74)], p, (z * 0.17, -0.06, z * 0.98), (0, 100, 0)); a = math.radians(-10); [ball(0.1, d, (z * 0.17 + s * 0.78, -0.06, z * 0.98 + s * -0.137)) for s in (-1, 1)]
    if ink:
        g = mat(ink, glow=glow, bump=0); ring(0.36, 0.034, g, (0, -0.12, 0), (90, 0, 0)); line([(-0.22, -0.13, -0.24), (0, -0.14, 0.3), (0.22, -0.13, -0.24)], 0.034, g); line([(-0.26, -0.13, 0.06), (0.26, -0.13, 0.06)], 0.03, g)
def mining(): m = M(STEEL, scale=5); rod((-0.55, 0, -0.95), (0.42, 0, 0.6), 0.09, WOOD(), 0.1); plate([(-0.75, 0.72), (-0.98, 0.3), (-0.3, 0.42), (0.5, 0.95), (0.9, 0.55), (1.05, -0.1), (0.72, 0.36), (0.42, 0.62), (0.1, 0.72)][::1], m, 0.2, 0.05, at=(0.05, -0.02, 0)); rod((0.3, 0, 0.41), (0.46, 0, 0.67), 0.15, M(DSTEEL))
def herbalism():
    w = WOOD(); line([(-1, 0, -0.75), (-0.4, 0.05, -0.3), (0.15, 0, -0.1), (0.5, 0, 0.35), (1.0, 0, 0.7)], 0.1, w); line([(0.0, 0, -0.15), (-0.2, -0.05, 0.4), (-0.6, 0, 0.8)], 0.065, w); m = mat('#5cb030', 0.45, dark='#2c6414', scale=2.5)
    for x, z, a in ((-0.62, 0.72, -50), (-0.32, 0.4, 62), (0.5, 0.4, -30), (0.72, 0.42, 120), (0.2, -0.12, 160), (-0.5, -0.36, -20)): plate([(0, 0), (0.15, 0.18), (0.13, 0.4), (0, 0.64), (-0.13, 0.4), (-0.15, 0.18)], m, 0.05, at=(x, -0.12, z), rot=(0, a, 0))
    [ball(0.13, mat('#d8281c', 0.2, coat=1), (x, -0.25, z)) for x, z in ((0.36, -0.12), (0.56, 0.02), (0.42, 0.16))]
def knife(at=(0, -0.3, 0), a=50): t = [plate([(-0.12, 0), (0.1, 0), (0.13, 0.7), (0.0, 1.12), (-0.14, 0.8)], M(STEEL), 0.07), rod((0, 0, 0), (0, 0, -0.58), 0.1, WOOD(), 0.12), box((0.36, 0.17, 0.08), M(BRASS)), ball(0.13, M(BRASS), (0, 0, -0.62))]; m = Matrix.Translation(at) @ Matrix.Rotation(math.radians(a), 4, 'Y'); [setattr(o, 'matrix_world', m @ o.matrix_world) for o in t]
def skinning(): leather(3); knife((-0.1, -0.5, -0.1), 48)
def fishing():
    line([(0.1, 0, 1.1), (0.1, 0, 0.55), (0.12, 0, -0.35), (-0.18, 0, -0.85), (-0.6, 0, -0.62), (-0.62, 0, -0.2)], 0.075, M(STEEL)); ring(0.15, 0.05, M(STEEL), (0.1, 0, 0.75), (90, 0, 0)); shard(M(STEEL), (-0.62, 0, -0.28), (0, 16, 0), 0.1, 0.34, 4)
    line([(-0.95, -0.12, 0.08), (-0.5, -0.15, 0.3), (-0.05, -0.2, -0.05), (0.3, -0.18, -0.42), (0.75, -0.1, -0.2), (0.9, -0.1, 0.28), (0.62, -0.1, 0.52)], 0.13, mat('#c0607a', 0.35, dark='#8a3450', scale=7, coat=0.5))
def blacksmithing(): m = M(DSTEEL, scale=4); box((1.35, 0.6, 0.34), m, (0.1, 0, 0.08)); lathe([(0.24, 0), (0.16, 0.4), (0.02, 0.78)], m, (-0.5, 0, 0.1), (0, -90, 0)); box((0.62, 0.4, 0.42), m, (0.1, 0, -0.28)); box((1.05, 0.62, 0.24), m, (0.1, 0, -0.62), taper=0.7); h = M(STEEL); rod((-0.55, -0.35, 1.0), (0.42, -0.35, 0.52), 0.065, WOOD()); box((0.3, 0.32, 0.6), h, (0.4, -0.35, 0.52), (0, 26, 0))
def leatherworking(): leather(4); knife((0.15, -0.55, 0.05), -52)
def tailoring():
    w = WOOD(); [lathe([(0.62, 0), (0.66, 0.05), (0.66, 0.16), (0.5, 0.24)] if z < 0 else [(0.5, 0), (0.66, 0.08), (0.66, 0.19), (0.62, 0.24)], w, (0, 0, z)) for z in (-0.98, 0.72)]; lathe([(0.42, 0), (0.5, 0.3), (0.5, 1.2), (0.42, 1.5)], mat('#e8cc80', 0.5, dark='#b08838', scale=2), (0, 0, -0.76)); [ring(0.505, 0.03, mat('#f0dc9c', 0.4), (0, 0, -0.5 + k * 0.13), (0, 5, 0)) for k in range(9)]
    rod((0.2, -0.75, -0.85), (0.72, -0.6, 0.75), 0.018, M(STEEL), 0.04); line([(0.7, -0.62, 0.7), (0.95, -0.55, 0.5), (0.75, -0.5, 0.05), (0.42, -0.45, 0.3)], 0.022, mat('#e8cc80'))
def enchanting(): g = mat('#50b0ff', 0.08, glow=0.7, coat=1, bump=0); rod((-0.85, 0, -0.95), (0.1, 0, 0.1), 0.09, M(GOLD), 0.07); [line([(0.05, 0, 0.05), (0.05 + s * 0.5 - 0.1 * s, -0.05, 0.1 + (0.5 if s > 0 else 0.55)), (0.45 + s * 0.24, 0, 0.45 - s * 0.3 + 0.3)], 0.06, M(GOLD)) for s in (-1, 1)]; gem(g, 0.44, 0.8, 6, 0.4, (0.42, -0.1, 0.42), (0, 0, 40)); ring(0.78, 0.022, mat('#b0e4ff', glow=2, bump=0), (0.3, -0.2, 0.3), (72, 24, 0))
def jewelcrafting(): gem(mat('#e8204c', 0.06, glow=0.16, clear=0.2, coat=1, bump=0), 0.72, 0.8, 8, 0.5, (-0.02, 0, 0.22), (0, 0, 12)); [line([(0.15 + s * 0.12, -0.1, -1.05), (s * 0.55, -0.12, -0.6), (s * 0.74, -0.14, 0.0), (s * 0.55, -0.3, 0.12)], 0.085, M(GOLD), False) for s in (-1, 1)]
def quill(at=(0.4, -0.35, -0.1), a=28, col='#c02c24'): t = [plate([(0, 0), (0.12, 0.3), (0.2, 0.85), (0.06, 1.25), (-0.1, 0.9), (-0.08, 0.35)], mat(col, 0.6, scale=5), 0.04), rod((0, 0, -0.42), (0.04, 0, 1.0), 0.03, mat('#f0e8d0'), 0.012)]; m = Matrix.Translation(at) @ Matrix.Rotation(math.radians(a), 4, 'Y'); [setattr(o, 'matrix_world', m @ o.matrix_world) for o in t]
def inscription(): scroll('#5a3018', 0); quill()
def bottle(col, prof, cork=0.92, glow=0.45): lathe(prof, mat(col, 0.06, glow=glow, coat=1, clear=0.2, scale=1.6, bump=0)); lathe([(0.17, 0), (0.2, 0.05), (0.2, 0.22), (0.15, 0.28)], mat('#b88a54', 0.8), (0, 0, cork)); ring(0.24, 0.055, M(GOLD), (0, 0, cork - 0.06))
ROUND = [(0.3, -0.98), (0.62, -0.85), (0.82, -0.5), (0.8, -0.1), (0.56, 0.24), (0.27, 0.42), (0.22, 0.6), (0.24, 0.9)]; CONE = [(0.86, -0.95), (0.95, -0.86), (0.92, -0.72), (0.34, 0.3), (0.24, 0.45), (0.24, 0.85)]
def alchemy(): bottle('#9a34e8', ROUND)
def engineering():
    m = M(GOLD, scale=4); pts = []
    for k in range(10): pts += [(math.cos(k * math.tau / 10 + d) * r, math.sin(k * math.tau / 10 + d) * r) for d, r in ((-0.2, 0.72), (-0.15, 0.98), (0.15, 0.98), (0.2, 0.72))]
    plate(pts, m, 0.32, 0.04, rot=(12, 0, 14)); ring(0.44, 0.09, m, (0, -0.2, 0.02), (102, 0, 0)); ball(0.26, mat('#1a1410', 0.8), (0, -0.16, 0), (1, 0.4, 1)); s = M(STEEL); rod((-0.95, -0.42, -0.85), (0.35, -0.42, 0.45), 0.1, s); ring(0.24, 0.1, s, (0.52, -0.42, 0.62), (90, 0, 0))
def bowl(col, soup, bits=True): m = mat(col, 0.5, 0.5); lathe([(0.4, -0.75), (0.74, -0.5), (0.92, 0.0), (0.92, 0.2), (0.98, 0.3), (0.86, 0.3), (0.84, 0.16)], m, rot=(24, 0, 0)); ball(0.86, mat(soup, 0.2, glow=0.15, scale=5, coat=1), (0, -0.09, 0.19), (1, 1, 0.12), rot=(24, 0, 0)); return m
def cooking(): m = bowl('#4a4444', '#e89030'); [line([(s * 0.9, 0, 0.28), (s * 1.02, 0, 0.7), (s * 0.5, 0.05, 1.05), (0, 0.05, 1.12)], 0.045, m) for s in (-1, 1)]; rod((0.16, -0.25, 0.1), (0.5, 0.1, 1.15), 0.075, WOOD()); [ball(0.13, mat(c, 0.5), (x, -0.32 + abs(x) * 0.2, 0.2), sub=2) for c, x in (('#c04020', -0.4), ('#68a030', -0.05), ('#f0c060', 0.42))]
def firstaid(): lathe([(0.92, -0.08), (0.98, 0), (0.92, 0.1)], M(GOLD), rot=(90, 0, 0)); lathe([(0.8, -0.1), (0.8, 0.14), (0.7, 0.2)], mat('#b0201c', 0.35, coat=0.6), rot=(90, 0, 0)); w = mat('#f4ecd8', 0.7); [box(s, w, (0, y, 0), bevel=0.05) for s, y in (((0.3, 0.14, 1.05), -0.24), ((1.05, 0.14, 0.3), -0.245))]

# ---- what they make
def blade(glow): g = mat(glow, glow=0.55, dark=glow, bump=0); t = [plate([(-0.17, -0.3), (0.17, -0.3), (0.15, 0.85), (0, 1.2), (-0.15, 0.85)], M(STEEL), 0.1, 0.05), plate([(-0.05, -0.25), (0.05, -0.25), (0.04, 0.75), (0, 0.95), (-0.04, 0.75)], g, 0.15, 0.01), box((0.72, 0.18, 0.13), M(GOLD), (0, 0, -0.36)), rod((0, 0, -0.42), (0, 0, -0.85), 0.075, mat('#5a2c1c')), ball(0.13, M(GOLD), (0, 0, -0.92)), ring(0.5, 0.026, mat(glow, glow=2.2, bump=0), (0, 0, 0.25), (70, 16, 0)), ring(0.36, 0.02, mat(glow, glow=2.2, bump=0), (0, 0, 0.62), (72, -20, 0))]; [setattr(o, 'matrix_world', Matrix.Rotation(math.radians(40), 4, 'Y') @ o.matrix_world) for o in t]
def stone(): ball(0.95, mat('#8a94a0', 0.7, dark='#525a66', scale=4, bump=0.8), sc=(1.05, 0.6, 0.72), rot=(0, -24, 0), rough=0.2, sub=4, seed=4); line([(-0.6, -0.62, 0.1), (-0.1, -0.66, 0.05), (0.5, -0.5, 0.32)], 0.03, mat('#343a44')); knife((0.35, -0.7, 0.0), 60)
def oil(): m = mat('#c0641c', 0.35, coat=0.6, dark='#7a3410'); lathe([(0.5, -0.95), (0.62, -0.85), (0.7, -0.3), (0.52, 0.2), (0.3, 0.45), (0.28, 0.8), (0.4, 0.95)], m); lathe([(0.7, -0.5), (0.73, -0.45), (0.73, -0.1), (0.66, -0.05)], mat('#3ab4e8', 0.2, glow=0.3, coat=1)); line([(0.3, 0, 0.8), (0.8, 0, 0.75), (0.86, 0, 0.2), (0.6, 0, -0.05)], 0.075, M(GOLD)); ring(0.31, 0.06, M(GOLD), (0, 0, 0.45)); ball(0.13, mat('#ffe890', glow=1.4, bump=0), (-0.55, -0.3, 0.75), (0.8, 0.8, 1.2))
def scope(): t = [lathe([(0.5, -0.95), (0.54, -0.9), (0.54, -0.35), (0.42, -0.3), (0.42, 0.25), (0.33, 0.3), (0.33, 0.95)], M(BRASS, scale=5), n=28), ring(0.52, 0.07, M(GOLD), (0, 0, -0.92)), ring(0.43, 0.055, M(GOLD), (0, 0, -0.32)), ring(0.34, 0.05, M(GOLD), (0, 0, 0.3)), lathe([(0.46, 0), (0.4, 0.02)], mat('#4cc0c8', 0.05, glow=0.5, coat=1, bump=0), (0, 0, -0.985))]; [setattr(o, 'matrix_world', Matrix.Rotation(math.radians(40), 4, 'Y') @ Matrix.Rotation(math.radians(-42), 4, 'X') @ o.matrix_world) for o in t]
def goggles(): line([(-1.05, 0.5, 0.3), (-0.95, 0.0, 0.05), (0, -0.2, 0), (0.95, 0.0, 0.05), (1.05, 0.5, 0.3)], 0.13, mat('#4a3020', 0.7)); [(ring(0.4, 0.11, M(GOLD), (s * 0.48, -0.32, 0), (90, 0, s * 12)), ball(0.38, mat('#2ca064', 0.06, glow=0.35, coat=1, bump=0), (s * 0.48, -0.3, 0), (1, 0.45, 1))) for s in (-1, 1)]; box((0.2, 0.12, 0.12), M(BRASS), (0, -0.36, 0.05))
def quillpot(): lathe([(0.5, -0.9), (0.62, -0.8), (0.6, -0.3), (0.34, -0.08), (0.32, 0.08), (0.4, 0.14)], mat('#5a44a8', 0.1, glow=0.15, coat=1), (-0.15, 0, 0)); quill((0.0, -0.1, 0.2), 28, '#2ca04c'); lathe([(0.13, -0.6), (0.17, -0.58), (0.17, 0.58), (0.13, 0.6)], mat('#dcc08c', 0.8), (0.5, -0.3, -0.72), (0, 78, 0))
def kit(): plate([(-0.85, -0.75), (0.75, -0.85), (0.9, 0.72), (-0.72, 0.85)], mat('#3c3634', 0.55, dark='#1e1a1a', scale=5, bump=0.6), 0.16, 0.06, rot=(-6, 0, 8)); m = M(STEEL); [lathe([(0.2, 0), (0.01, 0.22)], m, (-0.42 + 0.46 * a, -0.08, -0.42 + 0.46 * b), (90, 0, 0), n=4, smooth=False) for a in range(3) for b in range(3)]
def legs(): m, r = M(('#7c9cc4', 0.3, 0.8)), mat('#c03028', 0.4, 0.3, coat=0.5); hexa = lambda k: [(math.cos(a) * k, math.sin(a) * k) for a in (j * math.tau / 6 for j in range(6))]; [plate(hexa(0.36), r if k == 0 else m, 0.22, 0.07, at=(0 if k == 0 else math.cos(k * math.tau / 6 + 0.52) * 0.64, -0.08 * (k == 0), 0 if k == 0 else math.sin(k * math.tau / 6 + 0.52) * 0.64)) for k in range(7)]
def thread(): g = mat('#ffc850', glow=1.6, bump=0); line([(math.cos(t * 0.5) * (0.12 + t * 0.028), -0.2, math.sin(t * 0.5) * (0.12 + t * 0.028)) for t in range(36)], 0.034, g); w = mat('#fff2d0', glow=2.6, bump=0); [ball(0.09, w, (x, -0.35, z), sub=2) for x, z in ((0.3, 0.72), (-0.72, 0.1), (0.62, -0.62), (0, 0))]; rod((-0.95, -0.4, -0.95), (0.85, -0.4, 0.62), 0.024, M(STEEL), 0.045)
def buckle(): box((2.1, 0.12, 0.62), mat('#5a3420', 0.6, bump=0.6), (0, 0.12, 0)); m = M(STEEL); plate([(-0.62, 0.0), (-0.5, 0.42), (0, 0.8), (0.5, 0.42), (0.62, 0), (0.5, -0.42), (0, -0.8), (-0.5, -0.42)], M(DSTEEL), 0.2, 0.05); [plate([(0, -0.55), (0.15, -0.1), (0.08, 0.62), (-0.08, 0.62), (-0.15, -0.1)], m, 0.14, 0.03, at=(x, -0.16, -0.02), rot=(0, a, 0)) for x, a in ((0, 0), (-0.28, -20), (0.28, 20))]; ball(0.12, mat('#ffd860', glow=1, bump=0), (0, -0.28, -0.05))
def rocket(): b = mat('#5a3a24', 0.55, bump=0.5); lathe([(0.34, 0), (0.36, 0.4), (0.44, 1.05), (0.48, 1.1)], b, (0.1, 0, -0.35)); ball(0.5, b, (-0.28, -0.02, -0.52), (1.25, 0.7, 0.55)); box((1.35, 0.66, 0.14), mat('#2c2420'), (-0.22, 0, -0.82)); ring(0.47, 0.07, M(BRASS), (0.1, 0, 0.7)); lathe([(0.2, 0), (0.24, 0.05), (0.24, 0.7), (0.14, 0.95), (0.02, 1.05)], M(('#c03424', 0.3, 0.3)), (0.66, -0.12, -0.45)); lathe([(0.24, 0), (0.12, 0.16)], M(STEEL), (0.66, -0.12, -0.6)); lathe([(0.02, 0), (0.17, 0.34), (0.12, 0.42)], mat('#ffb030', glow=2.6, bump=0), (0.66, -0.12, -1.02))
def cut(col): m = mat(col, 0.05, glow=0.2, clear=0.2, coat=1, bump=0, scale=1.2); gem(m, 0.92, 0.8, 8, 0.6, rot=(0, 0, 22.5), sc=(0.8, 1, 1.08))
def meta(): m = mat('#e8dcf8', 0.04, glow=0.28, clear=0.35, coat=1, bump=0, dark='#a884d8', scale=1.3); gem(m, 0.95, 0.8, 9, 0.45, rot=(0, 0, 10)); w = mat('#ffffff', glow=3, bump=0); [ball(0.07, w, (x, -0.8, z), sub=2) for x, z in ((0.5, 0.62), (-0.6, -0.3), (0.2, -0.7))]
def feast(): lathe([(0.5, 0), (0.95, 0.1), (1.05, 0.2), (0.95, 0.2), (0.5, 0.1)], M(STEEL), (0, 0, -0.62), (16, 0, 0)); m = mat('#c87a34', 0.35, dark='#8a4414', scale=5, coat=0.7); [ball(r, m, (x, y, z), sc, (0, a, 0), rough=0.2, seed=k) for k, (r, x, y, z, sc, a) in enumerate(((0.5, -0.3, 0, -0.12, (1.2, 0.8, 0.75), -20), (0.48, 0.38, -0.1, -0.1, (1.15, 0.8, 0.8), 24), (0.42, 0.02, 0.0, 0.42, (1.3, 0.8, 0.7), 8)))]; [ball(0.1, mat('#58a830', 0.5), (x, -0.55, z), sub=2) for x, z in ((-0.05, -0.32), (0.75, -0.42), (-0.75, -0.42))]
def soup(): bowl('#6a5a34', '#4c7a3c'); s = mat('#e8f4e8', glow=0.35, bump=0); [line([(x, -0.1, 0.3), (x + 0.12, -0.1, 0.55), (x - 0.08, -0.1, 0.8), (x + 0.06, -0.1, 1.08)], 0.05, s, True) for x in (-0.4, 0.05, 0.48)]
def bandage(): m = mat('#c8b48c', 0.85, dark='#8a7450', scale=9, bump=0.7); lathe([(0.62, -0.42), (0.68, -0.38), (0.68, 0.38), (0.62, 0.42)], m, (0, 0, 0.0), (62, 0, 18)); r = Matrix.Rotation(math.radians(18), 4, 'Z') @ Matrix.Rotation(math.radians(62), 4, 'X'); o = line([(math.cos(t * 0.6) * (0.1 + t * 0.0145), math.sin(t * 0.6) * (0.1 + t * 0.0145), 0.425) for t in range(37)], 0.022, mat('#6a5636')); o.matrix_world = r; p = plate([(-0.15, -0.2), (1.1, -0.25), (1.15, 0.35), (-0.1, 0.42)], m, 0.05, wave=lambda x, z: 0.06 * math.sin(x * 5), cut=3, at=(-0.05, -0.2, -0.72), rot=(-34, 0, 0))
def philosopher(): ball(0.78, mat('#4ec0a0', 0.06, glow=0.3, coat=1, dark='#c8a850', scale=1.7, bump=0), (0, 0, 0.18), sub=4); m = M(GOLD); ring(0.5, 0.09, m, (0, 0, -0.55)); [(line([(s * 0.45, -0.1, -0.55), (s * 0.75, -0.2, -0.75), (s * 0.7, -0.2, -0.98)], 0.075, m), ball(0.12, m, (s * 0.7, -0.2, -0.95))) for s in (-1, 1)]; line([(0, -0.5, -0.55), (0, -0.66, -0.98)], 0.075, m)

ALL = {**{f'ore{i}': (lambda i=i: ore(i)) for i in range(1, 7)}, **{f'leather{i}': (lambda i=i: leather(i)) for i in range(1, 7)}, **{f'cloth{i}': (lambda i=i: cloth(i)) for i in range(1, 7)}, **{f'herb{i}': (lambda i=i: herb(i)) for i in range(1, 7)},
    **{f'dust{i}': (lambda i=i: dust(i)) for i in range(1, 7)}, **{f'gem{i}': (lambda i=i: gemstone(i)) for i in range(1, 7)}, **{f'fish{i}': (lambda i=i: fish(i)) for i in range(1, 7)}, **{f'rare{i}': (lambda i=i: rare(i)) for i in (4, 5, 6)},
    'mining': mining, 'herbalism': herbalism, 'skinning': skinning, 'fishing': fishing, 'blacksmithing': blacksmithing, 'leatherworking': leatherworking, 'tailoring': tailoring, 'enchanting': enchanting, 'jewelcrafting': jewelcrafting, 'inscription': inscription, 'alchemy': alchemy, 'engineering': engineering, 'cooking': cooking, 'firstaid': firstaid,
    'm_blade': lambda: blade('#a8d8ff'), 'm_fire': lambda: blade('#ff8a28'), 'm_drain': lambda: blade('#ff3048'), 'm_rally': lambda: blade('#ffd84a'), 'm_might': lambda: scroll('#ff5a30'), 'm_vigour': lambda: scroll('#38d860'), 'm_stats': lambda: scroll('#ffc030'), 'm_speed': lambda: scroll('#40b0ff'), 'm_glyph': lambda: scroll('#c060ff'),
    'm_stone': stone, 'm_oil': oil, 'm_scope': scope, 'm_goggles': goggles, 'm_quill': quillpot, 'm_kit': kit, 'm_legs': legs, 'm_thread': thread, 'm_buckle': buckle, 'm_rocket': rocket, 'm_red': lambda: cut('#f02c48'), 'm_yellow': lambda: cut('#f4c820'), 'm_blue': lambda: cut('#30a0f8'), 'm_meta': meta,
    'm_flask': lambda: bottle('#e05818', CONE), 'm_flaskint': lambda: bottle('#3878f8', CONE), 'm_titans': lambda: bottle('#c0d828', CONE), 'm_feast': feast, 'm_soup': soup, 'm_bandage': bandage, 'm_philosopher': philosopher}

def shoot(name, f):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 20; s.cycles.use_denoising = True; s.cycles.max_bounces = 5
    s.render.resolution_x = s.render.resolution_y = 320; s.render.film_transparent = True; s.view_settings.view_transform = 'Standard'
    s.world = bpy.data.worlds.new('W'); s.world.use_nodes = True; b = s.world.node_tree.nodes['Background']; b.inputs[0].default_value = (0.5, 0.56, 0.75, 1); b.inputs[1].default_value = 0.45
    f()
    for at, e, c, r in (((-2.6, -3.4, 3.6), 420, (1, 0.93, 0.8), 1.4), ((3.2, -1.2, -0.6), 110, (0.6, 0.7, 1), 1.6), ((1.6, 2.8, 2.6), 300, (1, 0.85, 0.6), 1.0)):
        l = bpy.data.lights.new('l', 'AREA'); l.energy = e; l.color = c; l.size = r; o = bpy.data.objects.new('l', l); s.collection.objects.link(o); o.location = at; o.rotation_euler = (-Vector(at)).to_track_quat('-Z', 'Y').to_euler()
    c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); s.collection.objects.link(c); s.camera = c; c.location = (0, -7, 0.9); c.rotation_euler = (Vector((0, 0, 0)) - c.location).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = 100
    s.render.filepath = os.path.join(OUT, f'{name}.png'); bpy.ops.render.render(write_still=True)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for n, f in ALL.items():
        if ONLY and n not in ONLY: continue
        try: shoot(n, f)
        except Exception as e: print('FAILED', n, repr(e))
