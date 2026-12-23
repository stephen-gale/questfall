# Builds the Deepforge Golem (Classic's war golems: the Blackrock dwarves' stone and iron walkers) in Blender, headless,
# on KayKit's Barbarian rig (elemkit), so it plays the Adventurers' own clips. Every piece is a bevelled block, riding
# one bone rigidly: a machine of cut stone, not a body.
#
# What makes one at phone distance (reference brief: mobs/wargolem/reference-brief.md on the models branch): a carved
# dwarf king's face sunk between the shoulders with a stepped slab of a beard, a banded helm, straight carved locks
# either side; bell shoulders, forearms that flare into huge blocky hands; a wide belt with three bosses; heavy
# thick-soled riveted boots; glowing rune bands on helm, shoulders, elbows, cuffs, knees and ankles.
#
#   python scripts/blender/wargolem.py <KayKit Adventurers dir> <out dir>
# writes wargolem.glb, .blend and four textures: wargolem_texture.png (copper, rose runes), wargolem-iron (blue-black iron,
# teal runes), -stone (pale stone, teal-green runes), -black (black iron, amber runes).
import bpy, bmesh, math, sys, os
import numpy as np
from mathutils import Vector as V
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from elemkit import rgb, mix, ss, fbm

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT = args[0], os.path.abspath(args[1])
K.SHOULDER, K.ARM_K = 0.37, 1.12
rig = K.load(KK, OUT, 'WarGolem_Rig')
LEG = 0.225  # (the legs moved out from 0.17, to stand wide)
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='EDIT')
for eb in rig.data.edit_bones:
    if eb.name.endswith(('.l', '.r')) and eb.name.startswith(('upperleg', 'lowerleg', 'foot', 'toes', 'kneeIK', 'heelIK', 'control-')):
        d = (LEG - 0.17) * (1 if eb.name.endswith('.l') else -1)
        eb.head.x += d; eb.tail.x += d
bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update()

STONE, FACE, DARK, RUNE, SOLE, BOSS, EYE = 1, 2, 3, 4, 5, 6, 7


class Blocks:
    """Bevelled convex blocks in one mesh: a part id a block, and per corner grad = 1 on the bevels and, for bands
    (runes, rivets), where along the band and across it the corner is."""
    def __init__(self): self.v, self.f, self.pid, self.g, self.bone, self.run = [], [], [], [], [], []

    def add(self, pts, pid, bone, bev=0.012, band=None, mirror=False):
        for s in ((1, -1) if mirror else (1,)):
            bm = bmesh.new()
            for p in pts: bm.verts.new(V((p[0] * s, p[1], p[2])))
            r = bmesh.ops.convex_hull(bm, input=bm.verts[:])
            for v in [v for v in bm.verts if not v.link_faces]: bm.verts.remove(v)
            bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(3), verts=bm.verts[:], edges=bm.edges[:])
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
            edge = set()
            if bev:
                r = bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=1, affect='EDGES', profile=0.5, clamp_overlap=True)
                edge = set(r['faces'])
            bm.normal_update()
            b = bone.replace('.l', '.r') if s < 0 else bone
            i0 = len(self.v); bm.verts.index_update()
            self.v += [v.co.copy() for v in bm.verts]
            self.pid += [pid] * len(bm.verts); self.bone += [b] * len(bm.verts)
            for f in bm.faces:
                is_edge = f in edge
                run = [(0.0, 0.0, 0.0)] * len(f.verts)
                if band and not is_edge:
                    ax = V(band).normalized(); ax = V((ax.x * s, ax.y, ax.z))
                    if abs(f.normal.dot(ax)) < 0.6:
                        t = ax.cross(f.normal).normalized()
                        us = [v.co.dot(t) for v in f.verts]; vs = [v.co.dot(ax) for v in f.verts]
                        um, lo, hi = (min(us) + max(us)) / 2, min(vs), max(vs)
                        run = [((u - um) / (hi - lo), (w - lo) / (hi - lo), 1.0) for u, w in zip(us, vs)]
                self.f.append(tuple(i0 + v.index for v in f.verts))
                self.g += [1.0 if is_edge else 0.0] * len(f.verts); self.run += run
            bm.free()

    def build(self, name):
        me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in self.v], [], self.f); me.update()
        o = K.link(bpy.data.objects.new(name, me))
        me.attributes.new('pid', 'FLOAT', 'POINT').data.foreach_set('value', [float(x) for x in self.pid])
        me.attributes.new('grad', 'FLOAT', 'CORNER').data.foreach_set('value', self.g)
        ru = me.color_attributes.new('run', 'FLOAT_COLOR', 'CORNER')
        ru.data.foreach_set('color', [x for u, w, k in self.run for x in (u / 16 + 0.5, w, k, 1.0)])
        for n in set(self.bone):
            vg = o.vertex_groups.new(name=n); vg.add([i for i, b in enumerate(self.bone) if b == n], 1.0, 'REPLACE')
        return o


def mask_attr(o, extra=None):  # (elemkit's, with grad a corner)
    m = o.data; pa = [d.value for d in m.attributes['pid'].data]; ga = [d.value for d in m.attributes['grad'].data]
    at = m.color_attributes.new('mask', 'FLOAT_COLOR', 'CORNER')
    at.data.foreach_set('color', [x for i, l in enumerate(m.loops) for x in (pa[l.vertex_index] / K.NPART, ga[i], 0.0, 1.0)])


K.mask_attr = mask_attr
B = Blocks()


class Sunk:
    """The head's blocks, laid out upright and then sunk forward between the shoulders."""
    def add(self, pts, *a, **k): B.add([(x, y - 0.06, z - 0.15) for x, y, z in pts], *a, **k)


H = Sunk()


def frustum(a, b, ra, rb, n=8, sq=(1, 1), sqb=None, turn=0.5):
    """An n-sided drum from a to b, radii ra and rb, squashed by sq across (sqb at the b end)."""
    a, b = V(a), V(b); d = (b - a).normalized()
    if abs(d.x) > 0.7: u, w = V((0, 1, 0)), V((0, 0, 1))
    elif abs(d.y) > 0.7: u, w = V((1, 0, 0)), V((0, 0, 1))
    else: u, w = V((1, 0, 0)), V((0, 1, 0))
    sqb = sqb or sq
    return [c + u * math.cos(2 * math.pi * (k + turn) / n) * r * q[0] + w * math.sin(2 * math.pi * (k + turn) / n) * r * q[1]
            for c, r, q in ((a, ra, sq), (b, rb, sqb)) for k in range(n)]


def slab(z0, z1, x0, x1, y0, y1, xt=None, yt=None):
    """A slab from z0 to z1 with x0..x1 and y0..y1 at the foot, xt and yt at the top."""
    xt = xt or (x0, x1); yt = yt or (y0, y1)
    return [(x, y, z0) for x in (x0, x1) for y in (y0, y1)] + [(x, y, z1) for x in xt for y in yt]


X, Z = (1, 0, 0), (0, 0, 1)
# ---- The trunk ----
B.add(frustum((0, 0.02, 0.42), (0, 0.02, 0.6), 0.25, 0.3, sq=(1.05, 0.72)), DARK, 'hips', 0.015)
B.add(frustum((0, 0.01, 0.57), (0, 0.01, 0.72), 0.335, 0.345, sq=(1.05, 0.82)), SOLE, 'spine', 0.016, band=Z)
B.add(frustum((0, 0.02, 0.7), (0, 0.02, 0.96), 0.27, 0.40, sq=(1.05, 0.72), sqb=(1.08, 0.72)), STONE, 'spine', 0.02)
B.add([(x * 1.0, y, z) for x, y, z in ((-0.42, -0.24, 0.92), (0.42, -0.24, 0.92), (-0.42, 0.27, 0.92), (0.42, 0.27, 0.92),
      (-0.45, -0.22, 1.2), (0.45, -0.22, 1.2), (-0.45, 0.27, 1.2), (0.45, 0.27, 1.2),
      (-0.24, -0.12, 1.45), (0.24, -0.12, 1.45), (-0.24, 0.24, 1.45), (0.24, 0.24, 1.45))], STONE, 'chest', 0.028)
# the belt's three bosses, and the flap under it
for x, r in ((0, 0.085), (0.18, 0.052), (-0.18, 0.052)):
    y = -0.275 if x == 0 else -0.245
    B.add(frustum((x, y + 0.04, 0.645), (x, y - 0.03, 0.645), r, r * 0.72, n=8), BOSS, 'spine', 0.01)
B.add(slab(0.36, 0.58, -0.1, 0.1, -0.25, -0.19, (-0.13, 0.13), (-0.27, -0.2)), STONE, 'hips', 0.012)
B.add(slab(0.4, 0.58, -0.1, 0.1, 0.2, 0.26, (-0.13, 0.13), (0.2, 0.27)), STONE, 'hips', 0.012)
# a spine of three plates down the back
for z, w in ((1.36, 0.1), (1.18, 0.13), (1.0, 0.11)):
    B.add(slab(z - 0.09, z + 0.08, -w, w, 0.2, 0.32, (-w * 0.8, w * 0.8), (0.18, 0.3)), DARK, 'chest', 0.014)

# ---- The head: a helm with a rune band, a carved face under it, locks at the sides, a stepped beard ----
H.add(slab(1.3, 1.56, -0.14, 0.14, -0.33, 0.06), FACE, 'head', 0.016)
H.add(frustum((0, -0.13, 1.6), (0, -0.11, 1.7), 0.205, 0.175, sq=(0.92, 1.12)), STONE, 'head', 0.012)
H.add(frustum((0, -0.11, 1.69), (0, -0.09, 1.76), 0.172, 0.09, sq=(0.92, 1.12)), STONE, 'head', 0.012)
H.add(frustum((0, -0.13, 1.535), (0, -0.13, 1.625), 0.222, 0.222, sq=(0.92, 1.16)), RUNE, 'head', 0.01, band=Z)
H.add(slab(1.62, 1.79, -0.034, 0.034, -0.385, 0.1, (-0.03, 0.03), (-0.24, 0.04)), BOSS, 'head', 0.01)  # the helm's ridge
H.add(slab(1.4, 1.535, -0.032, 0.032, -0.41, -0.3, (-0.018, 0.018), (-0.36, -0.3)), FACE, 'head', 0.008)  # nose
H.add(slab(1.4, 1.46, 0.045, 0.135, -0.365, -0.3, (0.05, 0.14), (-0.345, -0.3)), FACE, 'head', 0.01, mirror=True)  # cheeks
H.add(slab(1.475, 1.535, 0.03, 0.128, -0.336, -0.3), DARK, 'head', 0.004, mirror=True)  # sockets
H.add(slab(1.483, 1.513, 0.045, 0.11, -0.35, -0.32, (0.04, 0.118)), EYE, 'head', 0.004, mirror=True)
H.add([(0.004, -0.40, 1.39), (0.004, -0.40, 1.345), (0.15, -0.37, 1.35), (0.165, -0.36, 1.25), (0.12, -0.37, 1.25),
       (0.004, -0.31, 1.39), (0.165, -0.3, 1.25), (0.15, -0.3, 1.36)], BOSS, 'head', 0.008, mirror=True)  # moustache
# the beard: a wide slab, a narrower one, then a square tile, each a step prouder
H.add(slab(1.09, 1.32, -0.13, 0.13, -0.335, -0.2, (-0.15, 0.15), (-0.35, -0.2)), FACE, 'chest', 0.012)
H.add(slab(1.0, 1.27, -0.075, 0.075, -0.375, -0.2, (-0.085, 0.085), (-0.385, -0.2)), BOSS, 'chest', 0.012)
H.add(slab(0.94, 1.08, -0.045, 0.045, -0.36, -0.2, (-0.055, 0.055), (-0.4, -0.2)), FACE, 'chest', 0.01)
# the locks: two straight carved slabs each side, stepping back to the shoulder
B.add(slab(0.96, 1.5, 0.17, 0.27, -0.35, -0.05, (0.17, 0.255), (-0.3, -0.02)), STONE, 'chest', 0.014, mirror=True)
B.add(slab(1.0, 1.44, 0.285, 0.385, -0.31, -0.05, (0.27, 0.36), (-0.25, -0.02)), DARK, 'chest', 0.014, mirror=True)

# ---- Arms ----
EL, WR, HD = K.seg('lowerarm.l')[0].x, K.seg('wrist.l')[0].x, K.seg('hand.l')[0].x
z = K.seg('lowerarm.l')[0].z
B.add(frustum((0.33, 0, z + 0.02), (0.54, 0, z + 0.01), 0.17, 0.225, sq=(1.05, 1)), STONE, 'upperarm.l', 0.018, mirror=True)
B.add(frustum((0.51, 0, z + 0.01), (0.59, 0, z + 0.01), 0.236, 0.25, sq=(1.05, 1)), RUNE, 'upperarm.l', 0.01, band=X, mirror=True)
B.add(frustum((0.5, 0, z), (EL + 0.05, 0, z), 0.125, 0.115), DARK, 'upperarm.l', 0.014, mirror=True)
B.add(frustum((EL + 0.0, 0, z), (EL + 0.08, 0, z), 0.165, 0.175), RUNE, 'lowerarm.l', 0.01, band=X, mirror=True)
B.add(frustum((EL + 0.06, 0, z), (WR - 0.02, 0, z), 0.15, 0.225), STONE, 'lowerarm.l', 0.018, mirror=True)
B.add(frustum((WR - 0.05, 0, z), (WR + 0.05, 0, z), 0.262, 0.262), RUNE, 'lowerarm.l', 0.012, band=X, mirror=True)
# the hands: a broad palm, four square fingers curled at the knuckle, a thumb
B.add([(x, y * k, z + dz) for x, k, d0, d1 in ((WR + 0.03, 1, -0.17, 0.17), (WR + 0.19, 1.06, -0.12, 0.16)) for y in (-0.18, 0.18) for dz in (d0, d1)], DARK, 'hand.l', 0.022, mirror=True)
for i, y in enumerate((-0.147, -0.049, 0.049, 0.147)):
    L = (0.13, 0.155, 0.15, 0.12)[i]; x0 = WR + 0.17
    B.add([(x, y + dy, zz) for dy in (-0.043, 0.043) for x, zz in ((x0, z + 0.15), (x0 + L, z + 0.105), (x0 + L, z - 0.0), (x0, z + 0.03))], STONE, 'hand.l', 0.012, mirror=True)
    B.add([(x, y + dy, zz) for dy in (-0.038, 0.038) for x, zz in ((x0 + L - 0.07, z + 0.05), (x0 + L + 0.02, z + 0.06), (x0 + L - 0.02, z - 0.15), (x0 + L - 0.09, z - 0.14))], DARK, 'hand.l', 0.012, mirror=True)
B.add([(WR + 0.06, -0.16, z - 0.02), (WR + 0.06, -0.16, z - 0.14), (WR + 0.17, -0.17, z - 0.02), (WR + 0.17, -0.17, z - 0.14),
       (WR + 0.15, -0.27, z - 0.05), (WR + 0.15, -0.27, z - 0.17), (WR + 0.25, -0.24, z - 0.08), (WR + 0.25, -0.24, z - 0.18)], STONE, 'hand.l', 0.012, mirror=True)

# ---- Legs ----
G = LEG
B.add(frustum((G - 0.02, 0.0, 0.55), (G, 0.0, 0.3), 0.15, 0.165, sq=(1, 1.05)), STONE, 'upperleg.l', 0.018, mirror=True)
B.add(frustum((G, 0.0, 0.27), (G, 0.0, 0.345), 0.198, 0.205, sq=(1, 1.05)), RUNE, 'lowerleg.l', 0.01, band=Z, mirror=True)
B.add(frustum((G, 0.0, 0.1), (G, 0.0, 0.29), 0.19, 0.165, sq=(1, 1.1)), STONE, 'lowerleg.l', 0.014, mirror=True)
B.add(slab(0.06, 0.19, G - 0.16, G + 0.16, -0.38, 0.17, (G - 0.12, G + 0.12), (-0.18, 0.13)), DARK, 'foot.l', 0.02, mirror=True)
for dx in (-0.095, 0.0, 0.095):  # three carved toes
    B.add(slab(0.06, 0.145, G + dx - 0.043, G + dx + 0.043, -0.405, -0.22, (G + dx * 0.9 - 0.038, G + dx * 0.9 + 0.038), (-0.35, -0.22)), STONE, 'foot.l', 0.012, mirror=True)
B.add([(G + x, y, zz) for zz in (0.0, 0.08) for x, y in ((-0.175, 0.19), (0.175, 0.19), (-0.185, -0.3), (0.185, -0.3), (-0.11, -0.43), (0.11, -0.43))], SOLE, 'foot.l', 0.012, band=Z, mirror=True)

obj = B.build('WarGolem')
print('TRIS', K.tris(obj))
P = K.bake([obj], ao=True)


def bake_run(o):
    """Where on its band each texel is (the 'run' attribute), on the same UVs."""
    m = bpy.data.materials.new('_run'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new
    im = bpy.data.images.new('_run', K.RES, K.RES, float_buffer=True); im.colorspace_settings.name = 'Non-Color'
    a = N('ShaderNodeAttribute'); a.attribute_name = 'run'; em = N('ShaderNodeEmission')
    L(a.outputs['Color'], em.inputs[0]); L(em.outputs[0], N('ShaderNodeOutputMaterial').inputs['Surface'])
    t = N('ShaderNodeTexImage'); t.image = im; nt.nodes.active = t
    o.data.materials.clear(); o.data.materials.append(m)
    K.scene.cycles.samples = 1
    bpy.ops.object.bake(type='EMIT')
    return np.array(im.pixels[:], dtype=np.float32).reshape(K.RES, K.RES, 4)


RUN = bake_run(obj)


def runes(u, v):
    """Our own runes along a band, one a square: a ring with a dot, a barred stave, a chevron, a split diamond."""
    k = np.floor(u + 0.5).astype(int); x = (u - k) * 2; y = (v - 0.5) * 2 * 1.02
    def seg(ax, ay, bx, by, w=0.15):
        dx, dy = bx - ax, by - ay
        t = np.clip(((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy), 0, 1)
        return 1 - ss(w * 0.75, w * 1.25, np.hypot(x - ax - t * dx, y - ay - t * dy))
    r = np.hypot(x, y)
    ring = np.maximum(1 - ss(0.1, 0.17, np.abs(r - 0.45)), 1 - ss(0.1, 0.18, r))
    stave = np.maximum.reduce([seg(-0.3, -0.62, -0.3, 0.62), seg(-0.3, 0.55, 0.35, 0.15), seg(-0.3, 0.0, 0.35, -0.45)])
    chev = np.maximum.reduce([seg(-0.45, -0.5, 0, 0.1), seg(0.45, -0.5, 0, 0.1), seg(-0.45, 0.0, 0, 0.6), seg(0.45, 0.0, 0, 0.6)])
    diam = np.maximum.reduce([seg(-0.5, 0, 0, 0.6), seg(0, 0.6, 0.5, 0), seg(0.5, 0, 0, -0.6), seg(0, -0.6, -0.5, 0), seg(-0.2, 0, 0.2, 0)])
    return np.choose(np.mod(k * 1 + 40, 4), [ring, stave, diam, chev])


PALETTES = {
    '': dict(stone=((44, 14, 14), (150, 62, 32), (255, 172, 96)), face=((58, 22, 18), (186, 92, 50), (255, 206, 136)),
             dark=((28, 12, 16), (88, 40, 34), (196, 110, 76)), band=(52, 18, 32), rune=(255, 70, 150), boss=((96, 50, 20), (224, 156, 66), (255, 232, 150)), eye=(255, 190, 90)),
    '-iron': dict(stone=((20, 28, 42), (66, 88, 112), (160, 196, 208)), face=((26, 36, 50), (92, 116, 136), (196, 222, 226)),
                  dark=((14, 18, 30), (46, 56, 80), (120, 146, 168)), band=(14, 26, 40), rune=(50, 240, 200), boss=((36, 46, 56), (134, 158, 166), (232, 246, 240)), eye=(150, 255, 230)),
    '-stone': dict(stone=((58, 58, 54), (136, 134, 124), (214, 210, 192)), face=((66, 66, 60), (160, 157, 144), (232, 228, 210)),
                   dark=((40, 42, 42), (98, 100, 96), (172, 172, 160)), band=(38, 50, 44), rune=(90, 235, 120), boss=((74, 70, 58), (178, 168, 138), (244, 236, 206)), eye=(170, 255, 150)),
    '-black': dict(stone=((20, 17, 16), (66, 58, 52), (168, 146, 118)), face=((28, 24, 20), (90, 80, 68), (200, 178, 144)),
                   dark=((14, 12, 12), (46, 40, 38), (126, 108, 88)), band=(26, 18, 10), rune=(255, 178, 40), boss=((50, 40, 28), (140, 118, 82), (240, 214, 160)), eye=(255, 210, 90)),
}


def paint(T):
    pid, g, pos, nrm, ao = P['pid'], P['grad'], P['pos'], P['nrm'], P['ao']
    c = lambda t: rgb(*t)
    # brush strokes: noise drawn out along the height, so the metal looks hammered and rubbed downwards
    st = fbm(pos * np.array([3.2, 3.2, 0.8], np.float32), 4.0, 3, 5)
    blot = fbm(pos, 3.0, 3, 9)
    lit = 0.44 + 0.2 * nrm[..., 2] - 0.1 * nrm[..., 1] + 0.12 * ss(0.3, 1.5, pos[..., 2])
    t = np.clip(lit - 0.06 + (st - 0.5) * 1.25 + (blot - 0.5) * 0.6, 0, 1)
    t = t * (0.45 + 0.55 * ao)
    col = np.zeros((*pid.shape, 3), np.float32)
    def ramp(D, M, L, t): return np.where((t < 0.5)[..., None], mix(D, M, ss(0, 0.5, t)[..., None]), mix(M, L, ss(0.5, 1.05, t)[..., None]))
    for i, k in ((STONE, 'stone'), (FACE, 'face'), (DARK, 'dark'), (SOLE, 'dark'), (BOSS, 'boss')):
        D, M, L = (c(x) for x in T[k])
        a = ramp(D, M, L, t)
        e = (g > 0.5) * (0.35 + 0.65 * ss(0.3, 0.6, st)) * (0.4 + 0.6 * ss(-0.5, 0.6, nrm[..., 2] - nrm[..., 1] * 0.4))  # worn bright edges
        col[pid == i] = mix(a, L, (e * np.where(i == FACE, 0.6, 0.42))[..., None])[pid == i]
    u, v, on = (RUN[..., 0] - 0.5) * 16, RUN[..., 1], RUN[..., 2] > 0.5
    # rune bands: a dark inset strip, a metal lip, runes with a soft halo
    D, M, L = (c(x) for x in T['stone'])
    lip = ramp(D, M, L, np.clip(t + 0.12, 0, 1))
    lip = mix(lip, L, ((g > 0.5) * 0.6)[..., None])
    r = runes(u, v) * ((v > 0.14) & (v < 0.86))
    inset = c(T['band']) * (0.7 + 0.6 * blot)[..., None]
    halo = np.clip(1 - np.abs(v - 0.5) * 2.2, 0, 1) * 0.22
    band = mix(inset, c(T['rune']) * 0.8, halo[..., None])
    band = mix(band, c(T['rune']), r[..., None]); band = mix(band, np.ones(3, np.float32), (r * r * 0.25)[..., None])
    m = pid == RUNE
    col[m] = np.where((on & (v > 0.13) & (v < 0.87))[..., None], band, lip)[m]
    # rivets round the soles and the belt
    m = (pid == SOLE) & on
    x = u * 1.6; dx = (x - np.floor(x) - 0.5) / 1.6; dr = np.hypot(dx, v - 0.5)
    riv = 1 - ss(0.1, 0.15, dr); ring = (1 - ss(0.15, 0.24, dr)) * (1 - riv)
    s = mix(col, D * 0.6, (ring * 0.8)[..., None]); s = mix(s, L, riv[..., None])
    col[m] = s[m]
    col[pid == EYE] = c(T['eye'])
    return col


for suf, T in PALETTES.items(): K.save_tex(paint(T), f'{OUT}/wargolem{suf}_texture.png')
K.materials('wargolem', [obj], f'{OUT}/wargolem_texture.png', {'': ([STONE, FACE, DARK, SOLE, BOSS], 0, None), '_lit': ([RUNE, EYE], 0.75, None)})
obj.data.color_attributes.remove(obj.data.color_attributes['run'])
K.strip_attrs([obj])
K.export([obj], 'wargolem')
