# Builds the bosses with more than one head (rift guardians to be: docs/guardians.md) from their nearest kin: the neck and
# head are copied, each copy swung out from the shoulders on the same bones, so every clip works for all of them. Dressed
# from the pictures of that one creature (mobs/<form>/reference-brief.md on the models branch).
#
#   omen     Omen (the Moonglade): plaguehound.blend. A blue-white hound with two heads, red eyes, a dark spiked collar and
#            cuffs, pale fire burning between his shoulders.
#   akumei   Aku'mei (Blackfathom Depths): threshadon.blend. A hydra: three long necks sailed in orange, a stone-grey hide
#            tawny underneath, heavy forelegs.
#
#   python scripts/blender/bossbeasts.py <dir holding the bodies' .blend files> <out dir> <form>
#
# Writes <out>/<form>.glb (every clip), .blend and _texture.png.
import bpy, bmesh, math, sys, os
import numpy as np
from mathutils import Matrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import V, Part, rgb, ss, mix, paint, blade_geo, tube, ball
import bosskit as B

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT, FORM = args[0], args[1], args[2]
os.makedirs(OUT, exist_ok=True)
FILE = {'omen': 'plaguehound', 'akumei': 'threshadon'}[FORM]
bpy.ops.wm.open_mainfile(filepath=f'{SRC}/{FILE}.blend')
rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); rig.data.pose_position = 'REST'
if rig.animation_data: rig.animation_data.action = None
rig.name = f'{FORM}_Rig'; bpy.context.view_layer.update()
MESH = [o for o in bpy.data.objects if o.type == 'MESH' and o.name.lower().startswith(FILE)]
for o in list(bpy.data.objects):
    if o.type == 'MESH' and o not in MESH: bpy.data.objects.remove(o)
for o in MESH: o.name = f'{FORM}_{o.name}'

# the hide: the kin's own painted atlas, recoloured by its colours
SKIN = next(m for m in bpy.data.materials if m.name.lower() == FILE); SKIN.name = FORM
tex = next(n for n in SKIN.node_tree.nodes if n.type == 'TEX_IMAGE'); im = tex.image
if not im.size[0]: im = bpy.data.images.load(f'{SRC}/{FILE}_texture.png')   # (kept beside the .blend, not in it)
W, H = im.size
px = np.array(im.pixels[:], dtype=np.float32).reshape(H, W, 4); c = px[..., :3]; lum = c @ np.array([0.3, 0.59, 0.11], dtype=np.float32)
r, g, b = c[..., 0], c[..., 1], c[..., 2]
def ramp(t, *stops):
    xs = [s[0] for s in stops]; return np.stack([np.interp(t, xs, [s[1][k] / 255 for s in stops]) for k in range(3)], -1).astype(np.float32)
if FORM == 'omen':
    fur = ramp(lum, (0.0, (6, 16, 42)), (0.2, (22, 74, 146)), (0.36, (52, 132, 204)), (0.48, (128, 202, 240)), (0.7, (214, 242, 252)), (1.0, (255, 255, 255)))
    red = (r > g * 1.6) & (r > 0.12); rune = (g > r * 1.12) & (g > 0.16)
    for _ in range(4): rune = rune | np.roll(rune, 1, 0) | np.roll(rune, -1, 0) | np.roll(rune, 1, 1) | np.roll(rune, -1, 1)   # (their soft edges too)
    c = np.where(red[..., None], c, np.where(rune[..., None], rgb(52, 132, 204)[None, None], fur))   # (none of the plaguehound's runes)
else:
    teal = (b > r * 1.12) & (g > r * 1.12); tan = (r > b * 1.25) & (r < 0.86) & (g > b) & (g > r * 0.62)
    c = np.where(teal[..., None], ramp(lum, (0.0, (34, 34, 38)), (0.25, (104, 106, 108)), (0.5, (168, 166, 156)), (0.75, (222, 214, 196))), np.where(tan[..., None], ramp(lum, (0.0, (64, 32, 14)), (0.35, (176, 112, 62)), (0.7, (240, 196, 142))), c))
out = np.dstack([np.clip(c, 0, 1), px[..., 3]]); ni = bpy.data.images.new(f'{FORM}_texture', W, H); ni.pixels[:] = out.ravel(); ni.filepath_raw = f'{OUT}/{FORM}_texture.png'; ni.file_format = 'PNG'; ni.save(); tex.image = ni

# what's built on: an atlas of its own, small
ki = bpy.data.images.new(f'{FORM}_kit', 256, 256); KIT = bpy.data.materials.new(f'{FORM}_kit'); KIT.use_nodes = True; nt = KIT.node_tree; bs = nt.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value = 1.0
K.setup(rig, ki, KIT); S_DARK, S_BAND, S_SPIKE, S_SAIL, S_TOOTH = (0, 0), (0, 1), (0, 2), (0, 3), (0, 4)
paint(S_DARK, lambda u, v: mix(rgb(10, 18, 26), rgb(66, 92, 104), ss(0.0, 0.9, v)))
B.rimmed(S_BAND, rgb(12, 22, 30), rgb(56, 82, 94), rgb(20, 40, 50), rgb(120, 164, 176), w=0.18, sides=False, mark=lambda u, v: (np.abs(np.sin(u * 19) * 0.16 + 0.5 - v) < 0.045) * 0.8)
paint(S_SPIKE, lambda u, v: mix(rgb(22, 34, 44), rgb(150, 188, 200), ss(0.1, 1.0, v)))
paint(S_SAIL, lambda u, v: mix(rgb(250, 128, 48), rgb(150, 40, 18), ss(0.1, 1.0, v)) * (0.8 + 0.2 * np.cos(u * 2 * np.pi * 3)))
paint(S_TOOTH, lambda u, v: mix(rgb(150, 140, 110), rgb(250, 246, 226), ss(0.0, 0.7, v)))
ka = bpy.data.images.new(f'{FORM}_kitatlas', 256, 256); ka.pixels[:] = K.px.ravel(); ka.filepath_raw = f'{OUT}/{FORM}_kit.png'; ka.file_format = 'PNG'; ka.save()
tn = nt.nodes.new('ShaderNodeTexImage'); tn.image = ka; nt.links.new(tn.outputs['Color'], bs.inputs['Base Color'])

def lamp(name, colour, strength):
    bsdf = bpy.data.materials[name].node_tree.nodes['Principled BSDF']
    for k in ('Base Color', 'Emission Color'):
        for l in list(bsdf.inputs[k].links): bpy.data.materials[name].node_tree.links.remove(l)
        bsdf.inputs[k].default_value = (*colour, 1)
    bsdf.inputs['Emission Strength'].default_value = strength
def weights(o): n = {g.index: g.name for g in o.vertex_groups}; return [{n[g.group]: g.weight for g in v.groups} for v in o.data.vertices]
def move(o, f):
    mw = o.matrix_world; mi = mw.inverted(); ws = weights(o)
    for v, w in zip(o.data.vertices, ws): v.co = mi @ f(mw @ v.co, w)
    o.data.update()
def share(w, table): t = sum(w.values()) or 1; return sum(x * table.get(b, 0) for b, x in w.items()) / t
def heads(objs, table, swings, centre=False):
    """Copy what hangs on the neck once for each swing(point, how far up the neck 0..1) -> point; `centre` keeps the first."""
    for o in objs:
        ks = [share(w, table) for w in weights(o)]
        if not any(k > 0 for k in ks): continue
        for i, sw in enumerate(swings):
            n = o.copy(); n.data = o.data.copy(); n.name = f'{o.name}_{i}'; bpy.context.scene.collection.objects.link(n); mw = n.matrix_world; mi = mw.inverted()
            for v, k in zip(n.data.vertices, ks): v.co = mi @ sw(mw @ v.co, k)
            prune(n, [k > 0 for k in ks], True)
        if not centre: prune(o, [k > 0 for k in ks], False)
def prune(o, up, keep_up):
    """Keep only the faces that touch the neck (keep_up), or only those that touch the body."""
    bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table()
    bad = [f for f in bm.faces if not any(up[v.index] == keep_up for v in f.verts)]
    bmesh.ops.delete(bm, geom=bad, context='FACES'); bm.to_mesh(o.data); bm.free()
def swing(pivot, yaw, roll=0.0, pitch=0.0, size=1.0, out=(0, 0, 0)):
    P = V(*pivot)
    def f(p, k):
        if k <= 0: return p
        R = Matrix.Rotation(math.radians(yaw) * k, 3, 'Z') @ Matrix.Rotation(math.radians(roll) * k, 3, 'Y') @ Matrix.Rotation(math.radians(pitch) * k, 3, 'X')
        return P + R @ ((p - P) * (1 + (size - 1) * k)) + V(*out) * k
    return f

if FORM == 'omen':
    lamp('plaguehound_glow', (0.55, 0.88, 1.0), 0.9); bpy.data.materials['plaguehound_glow'].name = 'omen_glow'; glow = bpy.data.materials['omen_glow']
    LEG = {'FrontUpperLeg.L': 1, 'FrontLowerLeg.L': 1, 'IKFrontLeg.L': 1, 'FF.L': 1, 'FrontUpperLeg.R': 1, 'FrontLowerLeg.R': 1, 'IKFrontLeg.R': 1, 'FF.R': 1}
    CH = {'Torso2': 0.6, 'Torso3': 1, 'Neck1': 1, 'FrontShoulder.L': 0.8, 'FrontShoulder.R': 0.8}
    def bulk(p, w):   # (a deeper chest and thick forelegs)
        k, q = share(w, LEG), share(w, CH); s = 1 if p.x > 0 else -1
        p = V(p.x + (p.x - s * 0.36) * 0.55 * k + s * 0.07 * k, p.y + (p.y + 1.0) * 0.35 * k, p.z); return V(p.x * (1 + 0.32 * q), p.y, 1.62 + (p.z - 1.62) * (1 + 0.16 * q))
    for o in MESH: move(o, bulk)
    red = K.glow('omen_eyes_glow', (1.0, 0.12, 0.08), 0.9)   # (his eyes: what glows on the head)
    for o in MESH:
        if glow.name not in [m.name for m in o.data.materials]: continue
        o.data.materials.append(red); k = [share(w, {'Head': 1, 'Neck3': 1}) for w in weights(o)]
        for p in o.data.polygons:
            if all(k[i] > 0.4 for i in p.vertices): p.material_index = len(o.data.materials) - 1
    tb = {'Neck1': 0.25, 'Neck2': 0.65, 'Neck3': 1, 'Head': 1, **{f'Ear{i}.{s}': 1 for i in range(1, 5) for s in 'LR'}}
    piv = (0, -1.15, 1.8); heads(MESH, tb, [swing(piv, 27 * s, 0, 0, 1.3, (0.24 * s, 0.02, -0.02 + 0.06 * (s < 0))) for s in (1, -1)])
    # the collars, one round each neck, spiked; the cuffs; and the fire between the shoulders
    for s in (1, -1):
        f = swing(piv, 27 * s, 0, 0, 1.3, (0.24 * s, 0.02, -0.02 + 0.06 * (s < 0))); co = Part(f'omen_Collar{s}', KIT); W_ = {'Neck2': 0.5, 'Neck3': 0.5}
        a, z = f(V(0, -1.62, 1.95), 0.8), f(V(0, -1.47, 1.92), 0.7); d = (a - z).normalized(); x = d.cross(V(0, 0, 1)).normalized(); y = x.cross(d); B.cuff(co, S_BAND, a, z, 0.46, 0.52, W_, sides=12, n=2)
        for i in range(8): t = i * math.pi / 4 + 0.2; o = x * math.cos(t) + y * math.sin(t); B.horn(co, S_SPIKE, [z + d * 0.06 + o * 0.47, z + o * 0.62, z - d * 0.14 + o * 0.74], 0.07, W_, sides=5)
        co.build(); bn = Part(f'omen_Cuff{s}', KIT); q = 'L' if s > 0 else 'R'
        B.cuff(bn, S_BAND, (0.42 * s, -0.95, 0.5), (0.42 * s, -0.9, 0.98), 0.24, 0.29, {f'FrontLowerLeg.{q}': 1.0}, sides=10, n=2, up=(0, -1, 0)); bn.build()
    sp = Part('omen_Mantle', KIT)
    for y0, L in ((-0.95, 0.42), (-0.6, 0.38), (-0.25, 0.32), (0.1, 0.26)):
        for s in (1, -1): B.horn(sp, S_SPIKE, [(0.2 * s, y0, 2.1 - 0.08 * (y0 > 0)), (0.36 * s, y0 + 0.06, 2.1 + L * 0.6), (0.4 * s, y0 + 0.2, 2.1 + L * 1.1)], 0.1, {'Torso2': 1.0} if y0 < -0.3 else {'Torso': 1.0}, sides=5)
    sp.build(); fl = Part('omen_Fire', glow); rng = np.random.default_rng(4)
    for i in range(11): a = rng.uniform(0, 6.28); r0 = rng.uniform(0, 0.16); L = 1.15 - r0 * 2.6; blade_geo(fl, (0, 0), (math.cos(a) * r0, -0.8 + math.sin(a) * r0 * 1.4, 2.12), V(math.cos(a) * 0.3, 0.35 + math.sin(a) * 0.3, 1), V(math.sin(a), -math.cos(a), 0), L, 0.3, t=0.14, bones={'Torso2': 1.0}, bend=V(0, 0.12, 0), profile=(0.6, 1.0, 0.85, 0.45, 0.0))
    fl.build()

if FORM == 'akumei':
    for m in bpy.data.materials:
        if m.name == 'Threshadon_glow': lamp(m.name, (1.0, 0.86, 0.35), 0.9); m.name = 'akumei_glow'
    ARM = {f'{b}.{s}': 1 for b in ('upperarm', 'forearm', 'hand', 'fingers') for s in 'LR'}; BK = {f'{b}.{s}': 1 for b in ('thigh', 'shin', 'foot', 'toe') for s in 'LR'}
    def bulk(p, w):
        k = share(w, ARM); s = 1 if p.x > 0 else -1; return V(p.x + (p.x - s * 0.42) * 0.6 * k + s * 0.1 * k, p.y + (p.y + 0.42) * 0.55 * k, p.z)
    for o in MESH: move(o, bulk)
    for o in MESH:   # (the swimmer's two back fins turned to the same orange sails)
        o.data.materials.append(KIT); mw = o.matrix_world; ws = weights(o); uv = o.data.uv_layers.active.data
        for p in o.data.polygons:
            P_ = [mw @ o.data.vertices[i].co for i in p.vertices]
            if not all(q.z > 1.47 and abs(q.x) < 0.12 and -0.4 < q.y < 1.5 for q in P_) or any(share(ws[i], {'neck_0': 1, 'neck_1': 1, 'neck_2': 1}) > 0.05 for i in p.vertices): continue
            p.material_index = len(o.data.materials) - 1
            for i, q in zip(p.loop_indices, P_): uv[i].uv = K.swatch_uv(S_SAIL, (q.y * 3) % 1, min(1, (q.z - 1.47) / 0.6))
    body = max(MESH, key=lambda o: len(o.data.vertices)); sk = Part('akumei_Sails', KIT); bw = weights(body); BP = [(body.matrix_world @ v.co, i) for i, v in enumerate(body.data.vertices)]
    near = lambda q: {k: x for k, x in bw[min(BP, key=lambda p: (p[0] - q).length)[1]].items() if x > 0.02}
    NK = [(0, -0.72, 1.6), (0, -0.92, 1.86), (0, -1.04, 2.14), (0, -1.12, 2.4), (0, -1.2, 2.64), (0, -1.36, 2.88)]
    def sail(q, back, L, w):   # (a spine with a web of orange behind it)
        q = V(*q); W_ = near(q); back = V(*back).normalized(); up = V(0, 0, 1); d = (back + up * 0.12).normalized(); tip = q + d * L; lo = q - up * w - back * 0.02
        for s in (1, -1): sk.add([q + V(0.012 * s, 0, 0), tip, lo + back * L * 0.42, lo], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], [[K.swatch_uv(S_SAIL, *t) for t in (((0.1, 0.1), (0.5, 1.0), (0.9, 0.7), (0.9, 0.1)) if s > 0 else ((0.9, 0.1), (0.9, 0.7), (0.5, 1.0), (0.1, 0.1)))]], W_)
        B.horn(sk, S_SPIKE, [q - d * 0.03, q + d * L * 0.6, tip + d * 0.05], 0.035, W_, sides=5)
    for i, q in enumerate(NK): sail(q, (0, 1, 0.1), 0.36 - 0.02 * i, 0.26)
    so = sk.build(); allm = MESH + [so]
    tb = {'neck_0': 0.3, 'neck_1': 0.72, 'neck_2': 1, 'neck_3': 1, 'neck_4': 1, 'head': 1, 'jaw': 1}; piv = (0, -0.62, 1.12)
    heads(allm, tb, [swing(piv, 26 * s, 27 * s, 9, 0.92, (0.16 * s, 0.0, 0.0)) for s in (1, -1)], centre=True)
    # the middle neck stands tallest; sails down the back and tail
    mid = swing(piv, 0, 0, -6, 1.1)
    for o in allm: ks = [share(w, tb) for w in weights(o)]; mw = o.matrix_world; mi = mw.inverted(); [setattr(v, 'co', mi @ mid(mw @ v.co, k)) for v, k in zip(o.data.vertices, ks)]
    sk = Part('akumei_Back', KIT)
    for y, z, L in ((-0.4, 1.5, 0.3), (1.3, 1.02, 0.3), (1.65, 0.82, 0.27), (2.0, 0.64, 0.23), (2.35, 0.48, 0.19), (2.65, 0.38, 0.15)): sail((0, y, z), (0, 0.8, 0.9), L, 0.12)
    for s, q in ((1, 'L'), (-1, 'R')):   # (claws on the great forefeet)
        for x in (-0.12, 0.0, 0.12): B.horn(sk, S_TOOTH, [(s * 0.84 + x, -0.92, 0.1), (s * 0.85 + x * 1.2, -1.08, 0.12), (s * 0.86 + x * 1.3, -1.2, 0.02)], 0.055, {f'fingers.{q}': 1.0}, sides=5)
    sk.build()

for o in bpy.data.objects:
    if o.type == 'MESH' and o.name.startswith(FORM): o.hide_render = o.hide_viewport = False
K.export(FORM, OUT, FORM)
