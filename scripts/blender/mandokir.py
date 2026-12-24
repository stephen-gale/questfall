# The bloodlord of Zul'Gurub up on his raptor: the finished raptor (raptor.py's .blend) in its orange coat, armoured in bone and iron
# (a skull mask with a horn on the nose, black plumes behind it, cuffs on the thighs, plates down the tail, saddle and reins), and on it a
# troll in red plate with a red crest and a long blade, on two bones of his own so he swings as the raptor bites.
#
#   python scripts/blender/mandokir.py <raptor.blend> <raptor-variant-b_texture.png> <out dir>
# writes <out>/mandokir.glb, .blend, its texture and mandokir-raptor_texture.png. (Brief: models branch.)
import bpy, bmesh, math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K, northkit as N, outkit as O
from elemkit import V, Part, rgb, mix, ss
from mathutils import Matrix
SRC, TEX, OUT = sys.argv[-3], sys.argv[-2], os.path.abspath(sys.argv[-1])
os.makedirs(OUT, exist_ok=True); bpy.ops.wm.open_mainfile(filepath=SRC); K.scene = bpy.context.scene; K.OUT = OUT; rig = K.rig = bpy.data.objects['Raptor_Rig']
K.AO_DIST = 1.2; rig.animation_data.action = None
for a in bpy.data.actions: a.use_fake_user = True
for pb in rig.pose.bones: pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
rig.data.pose_position = 'REST'; rig.scale = (1, 1, 1); bpy.context.view_layer.update()       # (built in the raptor's own units, shrunk again at the end)
for o in [o for o in bpy.data.objects if o.name.startswith('Velociraptor')]: bpy.data.objects.remove(o)
from PIL import Image
im = np.asarray(Image.open(TEX).convert('RGB')).astype(float); Image.fromarray((im * (0.84, 0.66, 0.72)).astype(np.uint8)).save(f'{OUT}/mandokir-raptor_texture.png'); TEX = f'{OUT}/mandokir-raptor_texture.png'      # (rustier than the wild ones)
R_ = [bpy.data.objects[n] for n in ('Raptor_Body', 'Raptor_Head', 'Raptor_Jaw', 'Raptor_Trappings')]
for m in bpy.data.materials:
    if m.name == 'raptor':
        for n in m.node_tree.nodes:
            if n.type == 'TEX_IMAGE': n.image = bpy.data.images.load(TEX)
    if m.name == 'raptor_glow':
        for n in m.node_tree.nodes:
            if n.type == 'BSDF_PRINCIPLED': n.inputs['Base Color'].default_value = n.inputs['Emission Color'].default_value = (0.35, 0.8, 1.0, 1)
SKIN, HAIR, CLOTH, EYE, CLAW, METAL, LEATHER, HEAD, BONE, STEEL, PLUME, TUSK = 1, 3, 4, 5, 6, 7, 8, 9, 12, 13, 14, 15
bh = lambda n: rig.data.bones[n].head_local.copy()
body, head = K.surface([R_[0]]), K.surface([R_[1]])
# ---- His seat, and the two bones he rides on ----
Y0 = -0.95; top = K.hit(body, V((0, Y0, 9)), V((0, 0, -1)))[0]; SEAT = top + V((0, 0, 0.22)); U = 2.35
P = lambda x, y, z: SEAT + V((x, y, z)) * U
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT')
for n, a, b, par in (('Rider', P(0, 0, 0.05), P(0, -0.1, 0.6), 'Torso'), ('RiderArm', P(-0.26, -0.08, 0.7), P(-0.5, -0.2, 0.45), 'Rider')): e = rig.data.edit_bones.new(n); e.head, e.tail, e.parent = a, b, rig.data.edit_bones[par]
bpy.ops.object.mode_set(mode='OBJECT')
bits, hair, arm = Part('bits'), Part('hair'), Part('arm'); parts = []
tg = lambda p, d, L, w, pid, bone, part=bits, **k: K.tongue(part, V(p), V(d), L * U, w * U, pid, bone, **{'sides': 6, 'rings': 6, **k})
import herokit      # (he's the players' own troll, sat up here: herokit.py's `seated`)
body_, J, HC, hsz = herokit.seated('knight_troll', P(0, 0.05, 0.1), U, dict(skin=HEAD, hair=HAIR, eyes=EYE, body=CLOTH, legs=CLOTH), ('Rider', 'RiderArm', 'Rider')); parts += body_
hs = hsz.x; H = lambda x, y, z: HC + V((x, y, z)) * hs * U
for i in range(3):
    for k in range(7): u = (k - 3) / 3; a = -0.35 + 0.7 * i; tg(H(0.06 * u, -0.02 + 0.07 * i, 0.13 - 0.03 * i), (0.7 * u, -0.45 + 0.6 * i, 1.1 - 0.25 * i), 0.24 - 0.03 * abs(u), 0.045, HAIR, 'Rider', hair, bend=V((0, 0.6, -0.4)), bendk=0.5, flat=0.6)
ball = lambda p, r, pid, bone, part=bits, g=0.6, rot=None: K.ellipsoid(part, V(p), tuple(q * U for q in r), pid, bone, rot=rot, seg=12, rings=7, g=g)
q_ = lambda a: O.rot((0, 1, 0), a)
for s, b in ((1, 'Rider'), (-1, 'RiderArm')):
    sh, e, ha, kn, an = (J[s][k] for k in ('sh', 'el', 'ha', 'kn', 'an'))
    for i in range(3): ball(sh + V(((0.02 + 0.06 * i) * s, 0, 0.06 - 0.06 * i)) * U, (0.17 - 0.012 * i, 0.18 - 0.01 * i, 0.08), CLOTH if i % 2 == 0 else METAL, b, rot=q_(0.5 * s + 0.12 * i * s), g=0.8 - 0.2 * i)
    a, c = e.lerp(ha, 0.05), e.lerp(ha, 0.7); K.lathe(bits, a, c - a, [(0, 0.1 * U), (0, 0.15 * U), ((c - a).length, 0.12 * U), ((c - a).length, 0.08 * U)], METAL, b, sides=12)
    ball(kn, (0.13, 0.12, 0.12), METAL, 'Rider', g=0.9); a, c = kn.lerp(an, 0.2), an; K.lathe(bits, a, c - a, [(0, 0.1 * U), (0, 0.15 * U), ((c - a).length, 0.13 * U), ((c - a).length, 0.09 * U)], CLOTH, 'Rider', sides=12); N.ring(bits, c, c - a, 0.12 * U, 0.05 * U, 0.025 * U, METAL, 'Rider', sides=12)
K.lathe(bits, P(0, -0.02, 0.13), V((0, -0.1, 1)), [(0, 0.15 * U), (0, 0.265 * U), (0.07 * U, 0.265 * U), (0.07 * U, 0.15 * U)], METAL, 'Rider', sides=16)
for a in (-0.9, 0, 0.9): ball(P(0.11 * a, -0.27 + 0.03 * abs(a), 0.52), (0.055, 0.03, 0.075), METAL, 'Rider')
# his blade: a long pale edge on a red haft, held out over the raptor's shoulder
hnd = J[-1]['ha']; d = V((-0.28, -0.35, 1)).normalized(); a0, a1 = hnd - d * 0.5 * U, hnd + d * 0.45 * U; K.lathe(arm, a0, d, [(0, 0), (0, 0.026 * U), ((a1 - a0).length, 0.026 * U), ((a1 - a0).length, 0)], CLOTH, 'RiderArm', sides=7)
tg(hnd + d * 0.42 * U, d, 0.95, 0.13, STEEL, 'RiderArm', arm, flat=0.18, bend=V((0, 1, 0)), bendk=0.45, rings=9, profile=lambda t: (0.75 + 0.6 * t) * (1 - t ** 3)); tg(hnd + d * 0.45 * U, d + V((0, 1.2, 0)), 0.26, 0.06, STEEL, 'RiderArm', arm, flat=0.3); K.ellipsoid(arm, hnd + d * 0.43 * U, (0.06 * U,) * 3, METAL, 'RiderArm', seg=9, rings=6, g=0.7)

# ---- The raptor's armour: shells raised off its own skin ----
def shell(src, name, cond, off, pid):
    """A plate cut from src's own surface where cond(co, normal, bone), standing `off` proud, its rim turned in."""
    me = src.data; vg = {g.index: g.name for g in src.vertex_groups}; dom = [vg[max(v.groups, key=lambda g: g.weight).group] if v.groups else '' for v in me.vertices]
    F = [p for p in me.polygons if all(cond(me.vertices[i].co, me.vertices[i].normal, dom[i]) for i in p.vertices)]; ids = sorted({i for p in F for i in p.vertices}); ix = {i: k for k, i in enumerate(ids)}
    if not F: print('EMPTY', name); return
    n = len(ids); vs = [me.vertices[i].co + me.vertices[i].normal * off for i in ids] + [me.vertices[i].co - me.vertices[i].normal * 0.02 for i in ids]; fs = [tuple(ix[i] for i in p.vertices) for p in F]; E = {}
    for f in fs:
        for j in range(len(f)): k = (f[j], f[(j + 1) % len(f)]); E[k] = E.get(k, 0) + 1
    fs += [(b, a, a + n, b + n) for a, b in list(E) if (b, a) not in E]
    m2 = bpy.data.meshes.new(name); m2.from_pydata(vs, [], fs); o = bpy.data.objects.new(name, m2); K.scene.collection.objects.link(o); o.parent = rig
    for k, i in enumerate(ids):
        for g in me.vertices[i].groups: (o.vertex_groups.get(vg[g.group]) or o.vertex_groups.new(name=vg[g.group])).add([k, k + n], g.weight, 'REPLACE')
    a = m2.attributes.new('pid', 'FLOAT', 'POINT'); [setattr(x, 'value', pid) for x in a.data]; g_ = m2.attributes.new('grad', 'FLOAT', 'POINT'); [setattr(x, 'value', 1.0 if k < n else 0.0) for k, x in enumerate(g_.data)]
    for p in m2.polygons: p.use_smooth = True
    parts.append(o); return o
HB = bh('Head')
zs = [v.co.z for v in R_[1].data.vertices]; ys = [v.co.y for v in R_[1].data.vertices]; print('HEAD z', min(zs), max(zs), 'y', min(ys), max(ys))
ZE = np.percentile(zs, 45)
shell(R_[1], 'mask', lambda c, n, b: c.z > ZE - 0.12 and abs(c.x) < 2 and c.y > min(ys) + 0.4 and not (abs(c.x) > 0.22 and -4.35 < c.y < -3.95 and c.z < ZE + 0.42), 0.09, BONE)
nose = min(ys) + 0.35; nt = K.hit(head, V((0, nose, 9)), V((0, 0, -1)))[0] or V((0, nose, 5.9)); K.tongue(bits, nt - V((0, 0, 0.12)), V((0, -0.15, 1)), 1.0, 0.24, METAL, 'Head', bend=V((0, 1, 0.2)), bendk=0.55, sides=8, rings=8); N.ring(bits, nt + V((0, 0, 0.1)), V((0, -0.1, 1)), 0.2, 0.14, 0.06, BONE, 'Head', sides=10)
bk = K.hit(head, V((0, -3.15, 9)), V((0, 0, -1)))[0] or HB
for i in range(2):
    for k in range(6): u = (k - 2.5) / 2.5; K.tongue(hair, bk + V((0.42 * u, 0.12 * i, -0.12 - 0.35 * u * u - 0.1 * i)), V((0.75 * u, 1.0, 0.55 - 0.45 * abs(u) - 0.25 * i)), 1.75 - 0.35 * abs(u), 0.2, PLUME, 'Head', bend=V((0, 0, -1)), bendk=0.3, flat=0.22, sides=6, rings=6, profile=lambda t: (0.5 + 0.9 * t) * (1 - t ** 5))
for sd in 'LR':
    shell(R_[0], 'thigh' + sd, lambda c, n, b, sd=sd: b == f'BackUpLeg.{sd}' and 1.55 < c.z < 2.75, 0.1, METAL); shell(R_[0], 'shin' + sd, lambda c, n, b, sd=sd: b in (f'BackLowLeg.{sd}', f'BackUpLeg.{sd}') and 0.75 < c.z < 1.2, 0.09, METAL)
for i, y in enumerate((0.55, 1.35, 2.15, 2.95)): shell(R_[0], f'tail{i}', lambda c, n, b, y=y: y - 0.42 < c.y < y + 0.42 and n.z > -0.1, 0.1, METAL); t = K.hit(body, V((0, y, 9)), V((0, 0, -1)))[0]; t and K.tongue(bits, t, V((0, 0.5, 1)), 0.42, 0.13, BONE, 'Tail1' if y < 1.7 else 'Tail2', bend=V((0, 1, 0)), bendk=0.5, sides=6, rings=5)
shell(R_[0], 'saddle', lambda c, n, b: -2.15 < c.y < -0.35 and n.z > 0.05 and c.z > 3.2, 0.16, LEATHER); ball(SEAT + V((0, 0.62, 0.12)), (0.2, 0.09, 0.14), LEATHER, 'Torso', rot=O.rot((1, 0, 0), -0.4)); ball(SEAT + V((0, -0.72, 0.14)), (0.1, 0.07, 0.12), METAL, 'Torso')
shell(R_[0], 'girth', lambda c, n, b: abs(c.y + 1.3) < 0.24 and 'Leg' not in b and 'Foot' not in b, 0.12, LEATHER)
def curve_(ps, t):
    q = [ps[0] * 2 - ps[1]] + ps + [ps[-1] * 2 - ps[-2]]; t = t * (len(ps) - 1); i = min(int(t), len(ps) - 2); t -= i; a, b, c, d = q[i:i + 4]; return (b * 2 + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * t * t + (b * 3 - a - c * 3 + d) * t ** 3) * 0.5
def pipe_(part, P, r, pid, bones, sides=6):
    vs, fs, n = [], [], len(P); nn = V((1, 0, 0))
    for i, p in enumerate(P):
        d = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized(); u = nn = (nn - d * nn.dot(d)).normalized(); w = d.cross(u); vs += [p + (u * math.cos(math.tau * k / sides) + w * math.sin(math.tau * k / sides)) * r for k in range(sides)]
    fs = [(i * sides + k, i * sides + (k + 1) % sides, (i + 1) * sides + (k + 1) % sides, (i + 1) * sides + k) for i in range(n - 1) for k in range(sides)]; part.add(vs, fs, pid, 0.5, [bones[i] for i in range(n) for _ in range(sides)])
# reins: from the jaw's hinge down and back to his left hand
for s in (1, -1):
    p0 = V((0.36 * s, -4.5, 5.25)); p3 = P(0.17, -0.6, 0.34); pts = [p0, p0 + V((0.35 * s, 0.35, -0.9)), V((0.75 * s, -3.3, 4.35)), V((0.6 * s, -2.7, 4.7)), p3]
    pipe_(bits, [curve_(pts, i / 17) for i in range(18)], 0.055, LEATHER, ['Head'] * 6 + ['Shoulders'] * 5 + ['Rider'] * 7)

O.key('Bite', lambda t: {'RiderArm': ((1, 0, 0), -45 * float(ss(0.0, 0.28, t)) + 100 * float(ss(0.28, 0.46, t)) - 55 * float(ss(0.55, 1, t))), 'Rider': ((1, 0, 0), -10 * float(ss(0, 0.25, t)) + 26 * float(ss(0.28, 0.45, t)) - 16 * float(ss(0.55, 1, t)))}, 1)
O.key('Idle', lambda t: {'Rider': ((1, 0, 0), 2 * O.S(t)), 'RiderArm': ((1, 0, 0), 4 * O.S(t, 1, 0.2))}); O.key('Run', lambda t: {'Rider': ((1, 0, 0), 5 + 4 * O.S(t)), 'RiderArm': ((1, 0, 0), 6 * O.S(t, 1, 0.2))}, 1); O.key('Hit', lambda t: {'Rider': ((1, 0, 0), -14 * O.S(t, 0.5))}, 2); O.key('Death', lambda t: {'Rider': ((0, 1, 0), 34 * float(ss(0.1, 0.8, t))), 'RiderArm': ((1, 0, 0), 30 * float(ss(0.1, 0.8, t)))})
def paint(b):
    one = np.ones_like(b.g); S_ = 1 / 2.6
    red = b.hide(rgb(66, 6, 8), rgb(168, 24, 20), rgb(236, 84, 56), 2.2) * b.occ; gold = b.metal(rgb(96, 34, 20), rgb(236, 128, 64)); red = mix(red, rgb(240, 130, 70), ss(0.85, 0.97, np.sin(b.z * 7)) * 0.4); sk = b.hide(rgb(46, 84, 118), rgb(104, 160, 192), rgb(176, 220, 232), 2.0) * b.occ
    hd = mix(sk, rgb(12, 20, 34), 0 * np.exp(-(((b.ax / U - 0.046) / 0.03) ** 2 + ((b.z - H(0, 0, 0.012).z) / U / 0.02) ** 2)) * ss(0.1, 0.5, b.front) * 0.85)
    bone = b.horn(rgb(120, 112, 96), rgb(188, 176, 150), rgb(232, 222, 196)); stripe = ss(0.55, 0.7, np.sin((b.z * 4.2 + b.y * 3.0))); msk = mix(bone, rgb(48, 50, 58), stripe * 0.85); iron = b.metal(rgb(40, 44, 54), rgb(168, 176, 190)); zig = ss(0.02, -0.02, (b.z - 1.95) - 0.16 * np.abs(np.mod(b.y * 3.2 + b.x * 2, 2) - 1)) * ss(1.62, 1.66, b.z); arm_ = b.z < 3.9
    ir = np.where((b.y > -1.0) & (b.z < 2.8) & (b.z > 1.4), mix(iron, bone, zig), iron); ir = np.where((b.z > SEAT.z - 0.6) & (b.y < 0.1), np.where(b.y < -3.4, iron, gold), ir)
    return b.layer(red, ((CLOTH, red), (HEAD, hd), (SKIN, sk), (HAIR, b.fur(rgb(120, 6, 6), rgb(226, 30, 20), rgb(255, 120, 70))), (METAL, ir), (LEATHER, b.hide(rgb(24, 20, 22), rgb(72, 60, 60), rgb(130, 112, 104), 2.0) * b.occ), (BONE, msk), (STEEL, b.metal(rgb(150, 156, 170), rgb(255, 255, 255))), (PLUME, b.fur(rgb(6, 14, 14), rgb(24, 44, 42), rgb(72, 110, 100))), (TUSK, bone), (EYE, rgb(255, 220, 90) * one)))
parts += [p.build() for p in (bits, hair, arm)]; Br = N.Brush(K.bake(parts)); K.save_tex(paint(Br), f'{OUT}/mandokir_texture.png'); K.materials('mandokir', parts, f'{OUT}/mandokir_texture.png', {'': ([i for i in range(1, 16) if i != EYE], 0, None), '_glow': ([EYE], 0.7, None)}); K.strip_attrs(parts); print('TRIS', sum(K.tris(o) for o in parts), sum(K.tris(o) for o in R_))
rig.data.pose_position = 'POSE'
for o in parts: K.bind(o)
rig.scale = (0.3,) * 3; bpy.context.view_layer.update()
o = K.join(R_ + parts, 'Mandokir'); bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/mandokir.blend'); bpy.ops.object.select_all(action='DESELECT'); rig.select_set(True); o.select_set(True)
bpy.ops.export_scene.gltf(filepath=f'{OUT}/mandokir.glb', export_format='GLB', use_selection=True, export_animations=True, export_animation_mode='ACTIONS', export_skins=True, export_image_format='AUTO', export_force_sampling=True)
