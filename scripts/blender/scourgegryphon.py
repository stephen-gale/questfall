# The Death Knights' flight master's beast (Death's Breach, the Scarlet Enclave): WoW's Scourge Gryphon, the wild gryphon's
# bones and nothing else, on that gryphon's own rig and clips (gryphon.py). Long bare wing bones thrown up in a V with black claws at
# every joint, a dark steel helm with spikes over its beaked skull, cold eyes, a saddle and a skull on its breastplate.
#
#   python scripts/blender/scourgegryphon.py <gryphon.glb> <out dir>
# writes <out>/scourgegryphon.glb. (Picture: Scourge_Gryphon.jpg, warcraft.wiki.gg.)
import bpy, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import Part, V, tube, ball, rgb, ss
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT = args[0], args[1]
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)
rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
for o in [o for o in bpy.data.objects if o.type == 'MESH']: bpy.data.objects.remove(o)
if rig.animation_data: rig.animation_data.action = None
for b in rig.pose.bones: b.location = (0, 0, 0); b.rotation_quaternion = (1, 0, 0, 0); b.scale = (1, 1, 1)
bpy.context.view_layer.update()

img = bpy.data.images.new('scourgegryphon', 512, 512)
def material(name, glow=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 0.85
    if glow: b.inputs['Base Color'].default_value = (*glow, 1); b.inputs['Emission Color'].default_value = (*glow, 1); b.inputs['Emission Strength'].default_value = 1.4; return m
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = img; nt.links.new(t.outputs['Color'], b.inputs['Base Color']); return m
mat = material('scourgegryphon'); cold = material('scourgegryphon_glow', (0.12, 0.45, 1.0))
K.setup(rig, img, mat)
BONE, CLAW, STEEL, EDGE, CLOTH, WINE, GLOW, DARK = [(0, c) for c in range(8)]
def grain(c0, c1, k=5.0):
    c0, c1 = rgb(*c0), rgb(*c1)
    return lambda u, v: c0 * (1 - (t := np.clip(0.55 + 0.3 * np.sin(v * 5 + 2 * np.sin(u * 7)) * np.sin(u * math.tau) + 0.07 * np.sin(v * k * 11 + u * 5), 0, 1))) + c1 * t
for sw, a, b in ((BONE, (132, 122, 84), (222, 212, 168)), (CLAW, (24, 20, 18), (84, 70, 56)), (STEEL, (30, 36, 52), (78, 92, 122)), (EDGE, (92, 98, 116), (178, 184, 200)), (CLOTH, (26, 30, 52), (58, 66, 104)), (WINE, (58, 20, 22), (124, 48, 44)), (DARK, (10, 9, 12), (22, 20, 26))): K.paint(sw, grain(a, b))
K.paint(GLOW, lambda u, v: rgb(90, 170, 255) * np.ones_like(u))
try: K.commit()
except AttributeError: img.pixels[:] = K.px.ravel()
img.pack()

P, G = Part('ScourgeGryphon', mat), Part('ScourgeGryphon_Glow', cold)
def shaft(a, b, r, w, knob=1.7, sw=BONE, n=6):
    """A long bone: a waisted shaft with a knuckle at each end."""
    a, b = V(*a), V(*b); d = b - a
    tube(P, sw, [a, a + d * 0.1, a + d * 0.24, a + d * 0.76, a + d * 0.9, b], [r * 0.7, r * knob, r, r, r * knob, r * 0.7], w, sides=n)
def spike(a, d, L, r, w, sw=CLAW, bend=(0, 0, 0), n=5):
    a, d, bend = V(*a), V(*d).normalized(), V(*bend)
    tube(P, sw, [a - d * r * 0.4, a + d * L * 0.4 + bend * L * 0.12, a + d * L * 0.75 + bend * L * 0.45, a + d * L + bend * L * 0.8], [r, r * 0.85, r * 0.45, 0.0], w, sides=n)
one = lambda b: {b: 1.0}

# ── The spine, from the tail's tip to the skull ──
SP = [((0, 0.6, 1.02), 'hips'), ((0, 0.42, 1.12), 'hips'), ((0, 0.2, 1.17), 'hips'), ((0, 0.0, 1.2), 'hips'), ((0, -0.2, 1.27), 'chest'), ((0, -0.4, 1.36), 'chest'), ((0, -0.55, 1.5), 'neck_0'), ((0, -0.66, 1.66), 'neck_1'), ((0, -0.75, 1.82), 'neck_2'), ((0, -0.8, 1.95), 'head')]
tube(P, BONE, [V(*p) for p, _ in SP], [0.05] * len(SP), [one(b) for _, b in SP], sides=6)
for (p, b), (q, _) in zip(SP, SP[1:]):
    for t in (0.0, 0.5):
        c = V(*p).lerp(V(*q), t); ball(P, BONE, c, (0.085, 0.075, 0.085), one(b), rings=4, sides=6); spike(c + V(0, 0.02, 0.05), (0, 0.55, 1), 0.17, 0.035, one(b), BONE, n=4)
T = [(0, 0.6, 1.02), (0, 0.88, 0.9), (0, 1.14, 0.7), (0, 1.38, 0.54), (0, 1.62, 0.47), (0, 1.84, 0.5)]
for i in range(5):
    a, c = V(*T[i]), V(*T[i + 1]); shaft(a, c, 0.042 - 0.006 * i, one(f'tail_{i}'), 1.8, n=5)
    spike(a.lerp(c, 0.5), (0, 0.4, 1), 0.12 - 0.015 * i, 0.026, one(f'tail_{i}'), BONE, n=4)
spike(T[5], (0, 1, 0.3), 0.3, 0.07, one('tail_4'), CLAW)
# ── Ribs, the keel, the hips' blades and the shoulders' ──
for i, (y, z, w, h, b) in enumerate(((0.12, 1.16, 0.2, 0.3, 'hips'), (-0.04, 1.2, 0.25, 0.4, 'hips'), (-0.2, 1.26, 0.29, 0.5, 'chest'), (-0.35, 1.32, 0.3, 0.55, 'chest'), (-0.48, 1.42, 0.26, 0.58, 'chest'))):
    for s in (1, -1): tube(P, BONE, [V(0.03 * s, y, z), V(w * 0.8 * s, y - 0.02, z - 0.05), V(w * s, y - 0.06, z - h * 0.45), V(w * 0.72 * s, y - 0.12, z - h * 0.82), V(0.05 * s, y - 0.16, z - h)], [0.03, 0.036, 0.034, 0.03, 0.022], one(b), sides=5)
tube(P, BONE, [V(0, 0.0, 0.8), V(0, -0.25, 0.74), V(0, -0.5, 0.78), V(0, -0.68, 0.9)], [0.03, 0.05, 0.055, 0.03], one('chest'), sides=6)
ball(P, DARK, (0, -0.22, 1.02), (0.13, 0.32, 0.16), one('chest'), rings=5, sides=8)
for s in (1, -1):
    tube(P, BONE, [V(0.05 * s, 0.38, 1.12), V(0.2 * s, 0.42, 1.14), V(0.27 * s, 0.55, 0.98), V(0.16 * s, 0.7, 0.9)], [0.05, 0.085, 0.09, 0.03], one('hips'), sides=6, squash=(1, 0.6))
    tube(P, BONE, [V(0.1 * s, -0.36, 1.42), V(0.24 * s, -0.42, 1.24), V(0.27 * s, -0.52, 1.04)], [0.09, 0.075, 0.06], one('chest'), sides=6, squash=(1, 0.6))
# ── Legs: an eagle's in front, a lion's behind, every one ending in great black talons ──
for S, s in (('L', 1), ('R', -1)):
    m = lambda p: (p[0] * s, p[1], p[2])
    B = [(0.26, 0.55, 0.95), (0.3, 0.3, 0.55), (0.31, 0.6, 0.24), (0.31, 0.52, 0.06), (0.31, 0.36, 0.05)]; F = [(0.25, -0.52, 1.02), (0.3, -0.4, 0.62), (0.31, -0.58, 0.18), (0.31, -0.66, 0.06), (0.31, -0.84, 0.04)]
    for L, (u, l, h, t), r in ((B, ('thigh', 'shin', 'foot', 'toe'), 0.056), (F, ('upperarm', 'forearm', 'hand', 'fingers'), 0.05)):
        shaft(m(L[0]), m(L[1]), r, one(f'{u}.{S}')); shaft(m(L[1]), m(L[2]), r * 0.85, one(f'{l}.{S}')); tube(P, BONE, [V(*m(L[1])) + V(0.05 * s, 0.03, 0), V(*m(L[2])) + V(0.05 * s, 0.03, 0.03)], [0.026, 0.02], one(f'{l}.{S}'), sides=5)
        shaft(m(L[2]), m(L[3]), r * 0.85, one(f'{h}.{S}')); y0 = L[3][1]
        for dx in (-0.13, 0.0, 0.13):
            a, k1, k2 = V(*m(L[3])), V(L[3][0] * s + dx * 0.7, y0 - 0.12, 0.13), V(L[3][0] * s + dx * 1.25, y0 - 0.24, 0.07)
            shaft(a, k1, 0.032, one(f'{t}.{S}'), 1.5, n=5); shaft(k1, k2, 0.028, one(f'{t}.{S}'), 1.5, n=5); spike(k2, (dx * 0.7, -1, 0.15), 0.26, 0.05, one(f'{t}.{S}'), CLAW, (0, 0, -0.5))
        spike((L[3][0] * s, y0 + 0.05, 0.08), (0, 1, 0), 0.2, 0.045, one(f'{h}.{S}'), CLAW, (0, 0, -0.4))
    # The wing: two long bones and a hand, a claw at every joint, the bare finger bones trailing where the feathers were.
    W = [V(*m(p)) for p in ((0.2, -0.4, 1.5), (0.62, -0.28, 1.74), (1.1, -0.18, 1.86), (1.78, 0.0, 1.9))]
    w1, w2, w3 = one(f'wing1.{S}'), one(f'wing2.{S}'), one(f'wing3.{S}')
    shaft(W[0], W[1], 0.062, w1); shaft(W[1], W[2], 0.05, w2); shaft(W[1] + V(0, 0.09, -0.03), W[2] + V(0, 0.06, -0.03), 0.032, w2); shaft(W[2], W[3], 0.042, w3)
    spike(W[1], (0.3 * s, -0.7, 0.5), 0.34, 0.075, w2); spike(W[2], (0.4 * s, -0.8, 0.5), 0.42, 0.085, w3); spike(W[3], (1 * s, 0.35, 0.1), 0.5, 0.085, w3, bend=(0, 0.6, -0.3))
    for t, L, w, (a, b) in ((0.55, 0.42, w1, (0, 1)), (0.4, 0.62, w2, (1, 2)), (0.95, 0.8, w2, (1, 2)), (0.45, 0.95, w3, (2, 3)), (0.9, 0.9, w3, (2, 3))):
        o = W[a].lerp(W[b], t); d = V((0.12 + 0.3 * a) * s, 1, -0.05).normalized(); mid = o + d * L * 0.55 + V(0, 0, 0.03); shaft(o, mid, 0.026, w, 1.6, n=5); spike(mid, d, L * 0.5, 0.036, w, CLAW, (0, 0.2, -0.25))
# ── The skull under its helm ──
H = V(0, -0.9, 1.97); hd = one('head')
ball(P, BONE, H, (0.15, 0.2, 0.15), hd, rings=6, sides=9)
tube(P, BONE, [H + V(0, -0.1, 0.0), H + V(0, -0.28, 0.0), H + V(0, -0.42, -0.06), H + V(0, -0.47, -0.2), H + V(0, -0.43, -0.3)], [0.12, 0.105, 0.075, 0.04, 0.0], hd, sides=8)
tube(P, BONE, [H + V(0, -0.02, -0.12), H + V(0, -0.22, -0.17), H + V(0, -0.34, -0.21)], [0.085, 0.06, 0.0], one('jaw'), sides=7, squash=(1, 0.6))
tube(P, STEEL, [H + V(0, 0.2, 0.02), H + V(0, 0.14, 0.05), H + V(0, 0.0, 0.07), H + V(0, -0.16, 0.05), H + V(0, -0.3, 0.02), H + V(0, -0.42, -0.02)], [0.05, 0.17, 0.2, 0.17, 0.1, 0.0], hd, sides=9)
tube(P, EDGE, [H + V(0, -0.1, 0.27), H + V(0, -0.28, 0.13), H + V(0, -0.44, -0.0)], [0.02, 0.03, 0.0], hd, sides=4)
for k, x in enumerate((-0.13, 0.0, 0.13)): spike(H + V(x, 0.04 - 0.06 * (x == 0), 0.22), (x * 1.4, 0.25, 1), 0.3 + 0.08 * (x == 0), 0.045, hd, EDGE)
for s in (1, -1):
    ball(P, DARK, H + V(0.135 * s, -0.14, 0.01), (0.05, 0.07, 0.055), hd, rings=4, sides=7); ball(G, GLOW, H + V(0.165 * s, -0.16, 0.012), (0.03, 0.045, 0.03), hd, rings=4, sides=6)
    tube(P, EDGE, [H + V(0.15 * s, -0.02, 0.12), H + V(0.18 * s, -0.16, 0.085), H + V(0.11 * s, -0.27, 0.05)], [0.02, 0.032, 0.012], hd, sides=5)
    spike(H + V(0.14 * s, 0.12, 0.0), (0.5 * s, 1, 0.15), 0.26, 0.05, hd, BONE, (0, 0, 0.5))
# ── The tack: a saddle between the wings, straps, and a skull on the plate at its breast ──
ch = one('chest'); hp = one('hips')
tube(P, CLOTH, [V(0, 0.26, 1.27), V(0, 0.1, 1.31), V(0, -0.1, 1.36), V(0, -0.24, 1.43)], [0.17, 0.25, 0.25, 0.17], hp, sides=9, squash=(1, 0.35))
tube(P, STEEL, [V(-0.18, 0.28, 1.28), V(0, 0.32, 1.52), V(0.18, 0.28, 1.28)], [0.05, 0.075, 0.05], hp, sides=5); tube(P, STEEL, [V(-0.13, -0.22, 1.42), V(0, -0.26, 1.6), V(0.13, -0.22, 1.42)], [0.045, 0.06, 0.045], ch, sides=5)
for s in (1, -1):
    tube(P, CLOTH, [V(0.2 * s, 0.06, 1.28), V(0.31 * s, 0.02, 1.1), V(0.33 * s, -0.02, 0.86), V(0.3 * s, -0.04, 0.7)], [0.1, 0.17, 0.15, 0.0], hp, sides=6, squash=(0.3, 1))
    tube(P, WINE, [V(0.24 * s, -0.3, 1.3), V(0.31 * s, -0.5, 1.1), V(0.22 * s, -0.78, 0.96), V(0.0, -0.86, 0.92)], [0.035, 0.04, 0.04, 0.04], ch, sides=5)
    for k in range(2): tube(P, WINE, [V((0.12 + 0.1 * k) * s, -0.82 + 0.06 * k, 0.86), V((0.13 + 0.1 * k) * s, -0.84 + 0.06 * k, 0.62 + 0.08 * k), V((0.12 + 0.1 * k) * s, -0.82 + 0.06 * k, 0.5 + 0.1 * k)], [0.035, 0.04, 0.0], ch, sides=4)
tube(P, STEEL, [V(0, -0.74, 1.16), V(0, -0.83, 1.08), V(0, -0.86, 0.92), V(0, -0.82, 0.76), V(0, -0.78, 0.66)], [0.06, 0.24, 0.25, 0.16, 0.0], ch, sides=9, squash=(1, 0.32))
ball(P, BONE, (0, -0.95, 0.97), (0.105, 0.07, 0.1), ch, rings=5, sides=8); tube(P, BONE, [V(0, -0.95, 0.92), V(0, -0.96, 0.83)], [0.06, 0.05], ch, sides=6, squash=(1, 0.7))
for s in (1, -1): ball(G, GLOW, (0.043 * s, -1.01, 0.975), (0.026, 0.02, 0.026), ch, rings=4, sides=5)
obs = [P.build(smooth=True), G.build(smooth=True)]
print('triangles', sum(len(p.vertices) - 2 for o in obs for p in o.data.polygons))
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'scourgegryphon.glb'), export_format='GLB', export_yup=True, export_animations=True, export_animation_mode='ACTIONS')
