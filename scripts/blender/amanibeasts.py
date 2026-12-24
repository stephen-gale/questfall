# Zul'Aman's two beasts, on bodies already built:
#
#   lynx      the lions' big cat (bigcat.py, CAT=lion, the 'lynx' palette) with a shaggy rust ruff standing over neck and shoulders,
#             long ears swept back, a white beard under the chin and a brow of rust.
#   warbear   the bear in a black coat, in the Amani's war gear: a red saddle cloth edged in green, green shields, long tusks along
#             both flanks, a horned shell over the withers, a masked brow, a shrunken head at the neck, and a burning brazier behind.
#
#   CAT=lion python scripts/blender/bigcat.py <Wolf.gltf> <cat dir>
#   python scripts/blender/amanibeasts.py <cat dir | bear dir> <out dir> lynx|warbear
import bpy, bmesh, math, random, sys, os
import numpy as np
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
from PIL import Image

SRC, OUT, FORM = [os.path.abspath(a) for a in sys.argv[1:3]] + [sys.argv[3]]
os.makedirs(OUT, exist_ok=True)
R = random.Random(5)
BASE = 'bigcat' if FORM == 'lynx' else 'bear'
bpy.ops.wm.open_mainfile(filepath=f'{SRC}/{BASE}.blend')
scene = bpy.context.scene
rig = bpy.data.objects['AnimalArmature']
body = bpy.data.objects[f'{BASE}_body']
parts = [o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith(BASE + '_')]
rig.data.pose_position = 'REST'; bpy.context.view_layer.update()
B = {b.name: (rig.matrix_world @ b.head_local, rig.matrix_world @ b.tail_local) for b in rig.data.bones}
bm = bmesh.new(); bm.from_mesh(body.data); bm.faces.ensure_lookup_table(); tree = BVHTree.FromBMesh(bm)
names = {g.index: g.name for g in body.vertex_groups}


def lent(p):  # the body's own weights at the nearest point of its skin
    hit, n, fi, _ = tree.find_nearest(p); acc = {}
    for v in bm.faces[fi].verts:
        d = max(1e-4, (v.co - hit).length)
        for g in body.data.vertices[v.index].groups: acc[g.group] = acc.get(g.group, 0) + g.weight / d
    best = sorted(acc.items(), key=lambda kv: -kv[1])[:4]; tot = sum(w for _, w in best)
    return [(names[g], w / tot) for g, w in best]


def skin(x, y, z0=3.0, d=(0, 0, -1)):  # where a ray meets the body
    h = tree.ray_cast(V((x, y, z0)), V(d)); return (h[0], h[1]) if h[0] else (None, None)


# The atlas: columns of colour, dark at the foot of each part and light at its tip.
SW = {}
def swatch(name, *stops): SW[name] = (len(SW), stops)
class Kit:
    def __init__(self): self.v = []; self.f = []; self.uv = []; self.w = []
    def add(self, p, sw, t, w): self.v.append(V(p)); self.uv.append((sw, t)); self.w.append(w if isinstance(w, list) else [(w, 1.0)] if w else lent(V(p))); return len(self.v) - 1
    def tube(self, P, r, sw, bone=None, sides=6, flat=1.0, up=None, t0=0.0, t1=1.0):
        """A tube along the points P, its radii r, closed at both ends; `flat` squeezes it across `up`."""
        P = [V(p) for p in P]; rings = []; n = len(P); up = V(up) if up else V((0, 0, 1))
        for i, p in enumerate(P):
            d = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized(); s = d.cross(up)
            s = s.normalized() if s.length > 1e-3 else d.cross(V((1, 0, 0))).normalized()
            u = s.cross(d).normalized(); rad = r[i] if isinstance(r, (list, tuple)) else r; t = t0 + (t1 - t0) * i / (n - 1)
            rings.append([self.add(p + s * math.cos(a) * rad + u * math.sin(a) * rad * flat, sw, t, bone) for a in (k * 2 * math.pi / sides for k in range(sides))])
        for a, b in zip(rings, rings[1:]):
            for k in range(sides): j = (k + 1) % sides; self.f.append((a[k], b[k], b[j], a[j]))
        self.f.append(tuple(rings[0])); self.f.append(tuple(reversed(rings[-1])))
    def sheet(self, G, sw, thick, bone=None):
        """A sheet of points G[i][j], given thickness along its own normal. `sw` may be a function of (i, j)."""
        m, n = len(G), len(G[0]); G = [[V(p) for p in row] for row in G]; ids = []
        for side in (1, 0):
            row = []
            for i in range(m):
                r = []
                for j in range(n):
                    a = G[min(i + 1, m - 1)][j] - G[max(i - 1, 0)][j]; b = G[i][min(j + 1, n - 1)] - G[i][max(j - 1, 0)]
                    nn = a.cross(b).normalized(); s, t = (sw(i / (m - 1), j / (n - 1)) if callable(sw) else (sw, 0.3 + 0.6 * i / (m - 1)))
                    r.append(self.add(G[i][j] + nn * thick * (0.5 if side else -0.5), s, t, bone))
                row.append(r)
            ids.append(row)
        A, C = ids
        for i in range(m - 1):
            for j in range(n - 1):
                self.f.append((A[i][j], A[i + 1][j], A[i + 1][j + 1], A[i][j + 1])); self.f.append((C[i][j], C[i][j + 1], C[i + 1][j + 1], C[i + 1][j]))
        edge = [(i, 0) for i in range(m)] + [(m - 1, j) for j in range(1, n)] + [(i, n - 1) for i in range(m - 2, -1, -1)] + [(0, j) for j in range(n - 2, 0, -1)]
        for a, b in zip(edge, edge[1:] + edge[:1]): self.f.append((A[a[0]][a[1]], C[a[0]][a[1]], C[b[0]][b[1]], A[b[0]][b[1]]))
    def build(self, name):
        me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in self.v], [], self.f)
        uv = me.uv_layers.new(name='UVMap'); n = len(SW)
        for li, l in enumerate(me.loops): s, t = self.uv[l.vertex_index]; uv.data[li].uv = ((SW[s][0] + 0.5) / n, 0.03 + 0.94 * min(1, max(0, t)))
        o = bpy.data.objects.new(name, me); scene.collection.objects.link(o)
        for i, ws in enumerate(self.w):
            for g, w in ws: (o.vertex_groups.get(g) or o.vertex_groups.new(name=g)).add([i], w, 'REPLACE')
        b2 = bmesh.new(); b2.from_mesh(me); bmesh.ops.recalc_face_normals(b2, faces=b2.faces); b2.to_mesh(me); b2.free()
        for p in me.polygons: p.use_smooth = True
        n = len(SW); H = 128; img = np.zeros((H, n * 8, 3))
        for s, (c, st) in SW.items():
            xs = np.linspace(0, 1, len(st))
            for k in range(3): img[:, c * 8:(c + 1) * 8, k] = np.interp(np.linspace(0, 1, H), xs, [q[k] for q in st])[:, None]
        Image.fromarray(np.flipud(img).astype(np.uint8)).save(f'{OUT}/{FORM}_kit.png')
        mt = bpy.data.materials.new(name); mt.use_nodes = True; nt = mt.node_tree; nt.nodes.clear()
        bs = nt.nodes.new('ShaderNodeBsdfPrincipled'); bs.inputs['Roughness'].default_value = 0.85; bs.inputs['Specular IOR Level'].default_value = 0.2
        it = nt.nodes.new('ShaderNodeTexImage'); it.image = bpy.data.images.load(f'{OUT}/{FORM}_kit.png')
        nt.links.new(it.outputs['Color'], bs.inputs['Base Color']); nt.links.new(bs.outputs[0], nt.nodes.new('ShaderNodeOutputMaterial').inputs['Surface'])
        me.materials.append(mt); m = o.modifiers.new('Armature', 'ARMATURE'); m.object = rig; o.parent = rig; parts.append(o)
K = Kit()


def lock(p, d, n, L, w, sw, bone=None, droop=0.3, thick=0.5, lo=0.0, hi=1.0):  # a pointed clump of fur
    p, d, n = V(p), V(d).normalized(), V(n)
    P = [p + (d + V((0, 0.2, -1)) * droop * t * t).normalized() * L * t for t in (0, 0.4, 0.75, 1)]
    K.tube(P, [w, w * 0.85, w * 0.45, 0.004], sw, bone if bone else lent(p), sides=5, flat=thick, up=n, t0=lo, t1=hi)


if FORM == 'lynx':
    for n, a, b, c in (('rust1', (112, 48, 24), (158, 74, 36), (190, 102, 54)), ('rust2', (120, 54, 28), (172, 86, 42), (206, 124, 72)), ('rust3', (104, 44, 24), (146, 66, 34), (176, 92, 50)),
                       ('cream', (206, 178, 142), (246, 236, 216), (255, 252, 244)), ('ear', (150, 82, 50), (188, 122, 88), (120, 64, 50)), ('earin', (96, 62, 66), (158, 112, 118), (134, 92, 94)), ('tusk', (206, 190, 150), (246, 242, 226), (252, 250, 240))):
        swatch(n, a, b, c)
    H, HT = B['Head']; F = (HT - H).normalized(); up = F.cross(V((1, 0, 0))).normalized(); up = -up if up.z < 0 else up
    hp = lambda f, x, u: H + (F * f + V((x, 0, 0)) + up * u) * 1.15
    # the ruff: rows of locks from behind the ears to the middle of the back, highest over the withers
    y0, y1 = H.y - 0.02, -0.18
    for i in range(12):
        k = i / 11; y = y0 + (y1 - y0) * k; half = 0.44 * math.sin(math.pi * (0.24 + 0.62 * k)) + 0.05
        for j in range(-3, 4):
            a = j / 3; x = a * half + R.uniform(-0.03, 0.03) + (0.06 if i % 2 else 0); p, n = skin(x, y + R.uniform(-0.04, 0.04))
            if not p or n.z < 0.05 or p.z < 1.3: continue
            L = (0.46 - 0.2 * k + R.uniform(-0.05, 0.05)) * (1 - 0.25 * abs(a))
            lock(p - n * 0.05, V((a * 0.35, 1, 0)) + n * (0.5 + 0.35 * (j == 0) - 0.25 * abs(a) - 0.15 * k), n, L * 1.2, 0.125, R.choice(('rust1', 'rust2', 'rust3')), droop=0.1 + 0.25 * abs(a), thick=0.32)
    # cheek ruff in cream, down and back
    for s in (1, -1):
        for f, x, u, L in ((0.04, 0.27, -0.02, 0.3), (0.08, 0.26, -0.14, 0.34), (0.1, 0.2, -0.24, 0.3), (-0.08, 0.27, -0.18, 0.32)):
            lock(hp(f, x * s, u), -F * 0.8 + V((s * 0.45, 0, -0.45)), V((s, 0, 0.2)), L, 0.09, 'cream', 'Head', 0.15)
        # a brow of rust over each eye
        lock(hp(0.34, 0.07 * s, 0.15), -F + V((s * 0.55, 0, 0)) + up * 0.25, up, 0.36, 0.055, 'rust1', 'Head', 0, 0.5)
        lock(hp(0.2, 0.05 * s, 0.17), -F + V((s * 0.2, 0, 0)) + up * 0.35, up, 0.36, 0.085, 'rust2', 'Head', 0, 0.5)
        # the ears: long, pointed, swept back and out
        e = [hp(-0.03, 0.2 * s, 0.16), hp(-0.12, 0.25 * s, 0.31), hp(-0.36, 0.38 * s, 0.37), hp(-0.72, 0.5 * s, 0.33)]
        K.tube(e, [0.13, 0.17, 0.115, 0.006], 'ear', 'Head', 8, 0.62, V((s * 0.55, -0.3, 0.7)))
        K.tube([p + V((s * 0.05, -0.05, 0.05)) for p in e], [0.05, 0.12, 0.078, 0.004], 'earin', 'Head', 6, 0.32, V((s * 0.55, -0.3, 0.7)))
        # the sabre fangs, longer than the lions'
        K.tube([hp(0.5, 0.1 * s, -0.13), hp(0.5, 0.115 * s, -0.27), hp(0.46, 0.11 * s, -0.4)], [0.034, 0.028, 0.004], 'tusk', 'Head', 6)
    # the beard
    J = 'Head'
    for x, f, L in ((0, 0.46, 0.4), (0.05, 0.42, 0.34), (-0.05, 0.42, 0.34), (0.08, 0.34, 0.26), (-0.08, 0.34, 0.26), (0, 0.34, 0.32)):
        lock(hp(f, x, -0.22), V((x * 2, 0.12, -1)), V((0, -1, 0)), L, 0.06, 'cream', J, 0)
    for o in bpy.data.materials:
        if o.name == 'bigcat': cat = o
    for n in cat.node_tree.nodes:
        if n.type == 'TEX_IMAGE': n.image = bpy.data.images.load(f'{SRC}/lynx_texture.png'); n.image.name = 'lynx_texture'
    K.build('lynx_fur')
else:
    for n, *c in (('red', (112, 34, 18), (178, 64, 34), (214, 98, 58)), ('green', (46, 70, 22), (98, 130, 44), (154, 184, 84)), ('bone', (150, 118, 92), (226, 196, 164), (250, 234, 212)),
                  ('slit', (250, 170, 60), (250, 170, 60)), ('wood', (74, 40, 24), (134, 78, 46), (172, 110, 70)), ('skull', (120, 82, 76), (176, 128, 116), (204, 160, 146)),
                  ('hair', (60, 52, 58), (112, 98, 100), (150, 138, 136)), ('fire', (255, 90, 20), (255, 176, 40), (255, 240, 150)), ('dark', (30, 16, 14), (56, 28, 22), (80, 40, 30)), ('fang', (214, 200, 160), (250, 246, 232))): swatch(n, *c)
    # the cloth: over the back from the withers to the rump, down both flanks, red with a green hem
    ys = [-1.5, -1.25, -1.0, -0.7, -0.4, -0.1, 0.2, 0.5]; G = []
    def off(y, a, h):  # a point of the skin at angle a round the body's middle, pushed out by h
        o = V((0, y, 1.35)); d = V((math.sin(a), 0, math.cos(a))); hit, n, _, _ = tree.ray_cast(o + d * 2.5, -d); return hit + d * h
    for i, y in enumerate(ys): G.append([off(y, a, 0.05) for a in np.linspace(-1.5, 1.5, 15)])
    K.sheet(G, lambda i, j: ('green', 0.6) if j < 0.1 or j > 0.9 or i < 0.05 or i > 0.95 else ('red', 0.35 + 0.6 * math.sin(math.pi * j)), 0.05)
    for i in (0, -1): K.tube(G[i], 0.075, 'green', None, 7, t0=0.3, t1=0.7)
    # the shell over the withers, with two tusks standing on it
    S = [[off(-1.32 + 0.62 * i / 4, a, 0.09 + 0.12 * math.sin(math.pi * (0.15 + 0.7 * i / 4))) for a in np.linspace(-0.85, 0.85, 11)] for i in range(5)]
    K.sheet(S, lambda i, j: ('red', 0.6 + 0.35 * i), 0.07, 'Torso3')
    K.tube(S[0], 0.085, 'green', 'Torso3', 7, t0=0.4, t1=0.9)
    for s in (1, -1):
        p = off(-1.02, 0.4 * s, 0.16); K.tube([p, p + V((0.05 * s, 0, 0.2)), p + V((0.04 * s, -0.05, 0.4)), p + V((-0.02 * s, -0.14, 0.56))], [0.1, 0.085, 0.055, 0.006], 'bone', 'Torso3', 7)
        # the round green shield on the flank, slit in gold, scalloped with bone
        c = off(-0.62, 0.95 * s, 0.2); d = V((math.sin(0.95 * s), 0, math.cos(0.95))); u = V((0, 1, 0)); v = d.cross(u).normalized()
        rings = [[c + d * (0.16 * math.cos(k * math.pi / 2 * 0.95)) + (u * math.cos(a) * 1.15 + v * math.sin(a)) * 0.44 * math.sin(k * math.pi / 2) for a in np.linspace(0, 2 * math.pi, 15)] for k in (0.02, 0.4, 0.75, 1)]
        K.sheet(rings, lambda i, j: ('green', 0.95 - 0.6 * i), 0.05, 'Torso2')
        for a in np.linspace(0, 2 * math.pi, 12, endpoint=False):
            e = u * math.cos(a) * 1.15 + v * math.sin(a); K.tube([c + e * 0.4 - d * 0.02, c + e * 0.56 - d * 0.03], [0.1, 0.075], 'bone', 'Torso2', 6, 0.5, d, 0.3, 0.9)
        for y in (-0.2, 0, 0.2): K.tube([c + u * y + v * -0.2 + d * 0.125, c + u * y * 1.1 + d * 0.17, c + u * y + v * 0.2 + d * 0.125], [0.006, 0.04, 0.006], 'slit', 'Torso2', 5, 0.5, d)
        # the great tusk along the flank, its root bound in green
        x = off(-0.3, 1.35 * s, 0).x + 0.16 * s
        K.tube([(x, 0.42, 1.32), (x + 0.07 * s, 0.05, 1.22), (x + 0.1 * s, -0.4, 1.12), (x + 0.05 * s, -0.9, 1.06), (x - 0.04 * s, -1.35, 1.1), (x - 0.12 * s, -1.75, 1.22)], [0.17, 0.17, 0.155, 0.12, 0.075, 0.008], 'bone', 'Torso2', 8, t0=0.2)
        for y in (0.36, 0.06): K.tube([(x + 0.01 * s, y + 0.1, 1.31 if y > 0.2 else 1.25), (x + 0.05 * s, y - 0.1, 1.26 if y > 0.2 else 1.2)], 0.21, 'green', 'Torso2', 8, t0=0.4, t1=0.8)
        # the strap under the belly and its red buckle
        K.tube([off(0.12, a * s, 0.04) for a in np.linspace(1.3, 3.1, 8)], 0.06, 'red', None, 6, 1.6, (0, 1, 0), 0.2, 0.6)
        # a shrunken head hanging at the neck
        h = B['Neck3'][0] + V((0.68 * s, -0.12, -0.3)); K.tube([h + V((-0.1 * s, 0.1, 0.42)), h + V((0, 0.02, 0.2)), h + V((0, 0, 0.1))], [0.05, 0.07, 0.05], 'hair', 'Neck3', 6)
        K.tube([h + V((0, 0, 0.14)), h + V((0, 0, 0.06)), h + V((0, -0.01, -0.05)), h + V((0, -0.02, -0.15))], [0.05, 0.105, 0.09, 0.045], 'skull', 'Neck3', 8, t0=0.9, t1=0.2)
        K.tube([h + V((0, 0.02, 0.02)), h + V((0.02 * s, 0.17, 0.09))], [0.045, 0.004], 'skull', 'Neck3', 5); K.tube([h + V((0, -0.1, 0)), h + V((0, -0.2, -0.05))], [0.03, 0.01], 'skull', 'Neck3', 5)
    # the brow mask: a red plate edged in green
    H, HT = B['Head']; F = (HT - H).normalized(); up = F.cross(V((1, 0, 0))).normalized(); up = -up if up.z < 0 else up
    def brow(f, a, h):
        o = H + F * f; d = V((math.sin(a), 0, 0)) + up * math.cos(a); objs = tree.ray_cast(o + d * 1.5, -d); q = objs[0] or o + d * 0.3; return q + d * h
    M = [[brow(f, a, 0.1) for a in np.linspace(-0.95, 0.95, 9)] for f in (-0.02, 0.12, 0.26, 0.38)]
    K.sheet(M, lambda i, j: ('red', 0.9 - 0.5 * abs(j - 0.5)), 0.05, 'Head')
    K.tube(M[-1], 0.06, 'green', 'Head', 7, t0=0.5, t1=0.9); K.tube(M[0], 0.05, 'green', 'Head', 7, t0=0.5, t1=0.9)
    for j in (2, 4, 6): K.tube([M[0][j] + (M[1][j] - M[0][j]) * 0.6 + up * 0.03, M[2][j] + up * 0.045, M[3][j] - F * 0.03 + up * 0.03], [0.008, 0.045, 0.008], 'dark', 'Head', 5, 0.5)
    # the saddle's seat, its curled bone horn before and its board behind
    q = off(-0.42, 0, 0.1); K.tube([q + V((0, -0.3, 0.02)), q, q + V((0, 0.4, 0.04))], [0.34, 0.27, 0.36], 'wood', 'Torso2', 10, 0.32)
    c = q + V((0, -0.34, 0.42)); K.tube([q + V((0, -0.3, 0)), q + V((0, -0.42, 0.2))] + [c + V((0, -0.17 * (1 - k / 14) * math.cos(k * 0.75), 0.17 * (1 - k / 14) * math.sin(k * 0.75))) for k in range(0, 11)], [0.12, 0.1] + [0.075 - 0.004 * k for k in range(11)], 'bone', 'Torso2', 7, 1.0, (1, 0, 0), 0.3, 1.0)
    # the brazier over the rump: a red box, a fanged red mouth and the fire in it
    r = off(0.66, 0, 0.0)
    K.sheet([[r + V((x, y, 0.42 - 0.35 * abs(x) ** 2)) for x in np.linspace(-0.42, 0.42, 7)] for y in np.linspace(-0.3, 0.34, 4)], 'red', 0.3, 'Back')
    for s in (1, -1):
        m = r + V((0.24 * s, 0.4, 0.02)); K.tube([m + V((0, -0.24, 0.08)), m, m + V((0, 0.16, -0.05))], [0.17, 0.22, 0.2], 'red', 'Back', 8, t0=0.1, t1=0.6)
        for a in range(5): e = V((math.cos(a * 1.256), 0, math.sin(a * 1.256))) * 0.17; K.tube([m + V((0, 0.13, -0.05)) + e, m + V((0, 0.29, -0.07)) + e * 0.75], [0.04, 0.004], 'fang', 'Back', 5)
        for a in range(3): e = V((R.uniform(-0.08, 0.08), 0.1, R.uniform(-0.04, 0.06))); K.tube([m + e, m + e + V((0, 0.16, 0.1)), m + e * 1.4 + V((0, 0.26, 0.34 + 0.08 * a))], [0.1, 0.09, 0.005], 'fire', 'Back', 6)
    # the coat, near black: the atlas made over by its lightness (the mouth's red and the teeth kept)
    im = np.asarray(Image.open(f'{SRC}/bear_texture.png').convert('RGB')).astype(np.float32) / 255; L = im @ np.array([0.3, 0.59, 0.11], np.float32)
    keep = np.clip((im[..., 0] - im[..., 1] * 2.2) * 8, 0, 1) * (L > 0.12); keep = np.maximum(keep, np.clip((L - 0.8) * 9, 0, 1))[..., None]
    dk = np.stack([L * 0.42 + 0.035, L * 0.36 + 0.032, L * 0.36 + 0.04], -1); Image.fromarray(((dk * (1 - keep) + im * keep) * 255).astype(np.uint8)).save(f'{OUT}/warbear_texture.png')
    for n in bpy.data.materials['bear'].node_tree.nodes:
        if n.type == 'TEX_IMAGE': n.image = bpy.data.images.load(f'{OUT}/warbear_texture.png'); n.image.name = 'warbear_texture'
    K.build('warbear_kit')

rig.data.pose_position = 'POSE'
for o in parts: o.name = o.name.replace(BASE, FORM)
print('TRIS', sum(len(p.vertices) - 2 for o in parts for p in o.data.polygons), 'of them new', sum(len(p.vertices) - 2 for p in parts[-1].data.polygons))
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/{FORM}.blend')
for o in bpy.data.objects: o.select_set(o == rig or o in parts)
bpy.ops.export_scene.gltf(filepath=f'{OUT}/{FORM}.glb', export_format='GLB', use_selection=True, export_animations=True, export_animation_mode='ACTIONS', export_skins=True, export_image_format='AUTO')
print('WROTE', f'{OUT}/{FORM}.glb')
