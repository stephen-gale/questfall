# What Northrend's later mobs share (magnataur.py, nerubian.py, northfolk.py, protodrake.py), on top of elemkit.py:
# bands and fur ruffs measured off the body, weapons in the hand's slot, and the painter's brushes.
import math, random
import numpy as np
import elemkit as K
from elemkit import V, rgb, mix, ss, fbm

R = random.Random(11)
bh = lambda n: K.rig.matrix_world @ K.rig.data.bones[n].head_local
bt = lambda n: K.rig.matrix_world @ K.rig.data.bones[n].tail_local
line = lambda d, w: ss(w, w * 0.45, np.abs(d))


def edit(fn):
    """The rest pose changed: fn(edit bones)."""
    import bpy
    bpy.context.view_layer.objects.active = K.rig; bpy.ops.object.mode_set(mode='EDIT'); fn(K.rig.data.edit_bones)
    bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update()


def stoop(turns):
    """The rest pose bent: {bone: degrees}, positive forwards (towards -Y), and kept as the new rest."""
    import bpy
    from mathutils import Quaternion
    rig = K.rig; rig.data.pose_position = 'POSE'
    for n, deg in turns.items():
        pb = rig.pose.bones[n]; q = (rig.matrix_world.to_3x3() @ rig.data.bones[n].matrix_local.to_3x3()).normalized().to_quaternion()
        pb.rotation_quaternion = q.inverted() @ Quaternion(V((1, 0, 0)), math.radians(deg)) @ q
    bpy.context.view_layer.update(); bpy.context.view_layer.objects.active = rig; rig.select_set(True)
    bpy.ops.object.mode_set(mode='POSE'); bpy.ops.pose.select_all(action='SELECT'); bpy.ops.pose.armature_apply(selected=False)
    bpy.ops.object.mode_set(mode='OBJECT')
    for pb in rig.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0)
    rig.data.pose_position = 'REST'; bpy.context.view_layer.update()


def around(tree, bone, t, far=0.7):
    """A limb measured: the point t along it, its direction and its radius there."""
    a, b = bh(bone), bt(bone); c = a.lerp(b, t); d = (b - a).normalized(); u, w = K.frame(d); rs = []
    for k in range(8):
        q = u * math.cos(k * math.pi / 4) + w * math.sin(k * math.pi / 4); loc, _ = K.hit(tree, c + q * far, -q)
        if loc: rs.append((loc - c).length)
    return c, d, sorted(rs)[len(rs) // 2 + 1] if len(rs) > 2 else 0.12


def ring(part, c, axis, r0, h, th, pid, bone, sides=14, bulge=0.0):
    a = axis.normalized(); K.lathe(part, c - a * h / 2, a, [(0, r0), (0, r0 + th), (h * 0.5, r0 + th + bulge), (h, r0 + th), (h, r0)], pid, bone, sides=sides)


def tufts(part, c, axis, r, n, L, w, pid, bone, out=0.55, jag=0.3, flat=0.5, a0=0.0, a1=math.tau, bend=None):
    """A ruff of thick locks lying along `axis` round c."""
    u, v = K.frame(axis); ax = axis.normalized()
    for k in range(n):
        a = a0 + (a1 - a0) * k / n; q = u * math.cos(a) + v * math.sin(a)
        K.tongue(part, c + q * r, q * out + ax, L * (1 + jag * R.uniform(-1, 1)), w, pid, bone, bend=bend or ax, bendk=0.6, sides=6, rings=5, flat=flat, profile=lambda t: 1 - t ** 1.7)


def girdle(part, tree, z, off, h, th, pid, bone, n=24, cx=0.0, cy=0.0, far=0.8):
    """A belt laid round the body at height z."""
    vs, fs = [], []
    for k in range(n):
        a = math.tau * k / n; q = V((math.sin(a), -math.cos(a), 0)); o = V((cx, cy, z)); loc, _ = K.hit(tree, o + q * far, -q); r = ((loc - o).length if loc else 0.26) + off
        for dz, dr in ((-h / 2, 0), (-h / 2, th), (h / 2, th), (h / 2, 0)): vs.append(o + V((0, 0, dz)) + q * (r + dr))
    for k in range(n):
        for j in range(4): fs.append((k * 4 + j, k * 4 + (j + 1) % 4, ((k + 1) % n) * 4 + (j + 1) % 4, ((k + 1) % n) * 4 + j))
    part.add(vs, fs, pid, 0.5, bone)


def panel(part, pts, w, th, pid, bone, taper=0.0):
    """A strip of cloth or hide through `pts` (top to bottom), hanging, `w` half wide; pts may carry a bone each."""
    vs, fs, gs, bn = [], [], [], []; n = len(pts); pts = [V(p) for p in pts]
    if min(p.z for p in pts) < 0.06:        # (cut for longer legs than these: down to just off the ground, evenly)
        z0, z1 = pts[0].z, max(0.1, pts[-1].z); pts = [V((p.x, p.y, z0 + (z1 - z0) * i / (n - 1))) for i, p in enumerate(pts)]
    for i, p in enumerate(pts):
        t = i / (n - 1); W = w * (1 - taper * t)
        for sx, dy in ((-1, th), (-0.5, -th * 0.4), (0, -th), (0.5, -th * 0.4), (1, th), (0, th * 1.6)): vs.append(V(p) + V((W * sx, dy, 0))); gs.append(1 - t); bn.append(bone if isinstance(bone, str) else bone[i])
    for i in range(n - 1):
        for j in range(6): fs.append((i * 6 + j, i * 6 + (j + 1) % 6, i * 6 + 6 + (j + 1) % 6, i * 6 + 6 + j))
    fs += [tuple(range(6)), tuple(n * 6 - 1 - j for j in range(6))]; part.add(vs, fs, pid, gs, bn)


def skirt(tree, z, L, r1, pid, n=30, rows=7, off=0.02):
    """Cloth hung from the waist, inside and out: L long, r1 across at the hem; weighted between the hips and both legs."""
    vs, fs, gs, bn = [], [], [], []
    base = []
    for k in range(n):
        a = 2 * math.pi * k / n; q = V((math.sin(a), -math.cos(a), 0)); loc, _ = K.hit(tree, V((0, 0, z)) + q * 0.6, -q); base.append((a, q, (loc - V((0, 0, z))).length + off if loc else 0.26))
    for under in (0, 1):
        for j in range(rows):
            t = j / (rows - 1)
            for a, q, r in base:
                fold = 1 + 0.05 * t * math.sin(a * 7) + 0.03 * t * math.sin(a * 3 + 1)
                rr = (r + (r1 - r) * t ** 0.55) * fold - 0.02 * under
                vs.append(V((q.x * rr, q.y * rr, z - L * t))); gs.append(1 - t)
                s = 'l' if q.x > 0 else 'r'
                bn.append((t, s, abs(q.x)))
    for under in (0, 1):
        o = under * n * rows
        for j in range(rows - 1):
            for k in range(n): fs.append((o + j * n + k, o + j * n + (k + 1) % n, o + (j + 1) * n + (k + 1) % n, o + (j + 1) * n + k))
    o = n * rows
    for j in (0, rows - 1):
        for k in range(n): fs.append((j * n + k, j * n + (k + 1) % n, o + j * n + (k + 1) % n, o + j * n + k))
    p = K.Part('skirt'); p.add(vs, fs, pid, gs, None); ob = p.build()
    for i, (t, s, ax) in enumerate(bn):       # hips at the top, the nearer thigh and shin further down, both legs at the middle
        w_leg = min(0.8, t * 1.3); lo = ss(0.55, 0.95, t) * 0.45; near = 0.5 + 0.5 * min(1, ax * 1.8); other = 'r' if s == 'l' else 'l'
        for g, w in (('hips', 1 - w_leg), (f'upperleg.{s}', w_leg * near * (1 - lo)), (f'upperleg.{other}', w_leg * (1 - near) * (1 - lo)), (f'lowerleg.{s}', w_leg * near * lo), (f'lowerleg.{other}', w_leg * (1 - near) * lo)):
            if w > 0.001: (ob.vertex_groups.get(g) or ob.vertex_groups.new(name=g)).add([i], w, 'REPLACE')
    return ob


def slot(side='r'):
    """Points in the hand's slot, y along the haft."""
    M = K.rig.matrix_world @ K.rig.data.bones[f'handslot.{side}'].matrix_local; return lambda x, y, z: M @ V((x, y, z))


def haft(part, hl, y0, y1, r, pid, bone, r1=None, n=7, rows=4, wob=0.0):
    vs, fs = [], []; r1 = r1 or r
    for j in range(rows):
        y = y0 + (y1 - y0) * j / (rows - 1); q = r + (r1 - r) * j / (rows - 1); ox, oz = R.uniform(-wob, wob), R.uniform(-wob, wob)
        for k in range(n): a = math.tau * k / n; vs.append(hl(math.cos(a) * q + ox, y, math.sin(a) * q + oz))
    for j in range(rows - 1):
        for k in range(n): fs.append((j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k))
    fs += [tuple(range(n))[::-1], tuple(range((rows - 1) * n, rows * n))]; part.add(vs, fs, pid, 0.5, bone)


# ---- The painter's brushes: maps the size of the texture, colours broadcast over them ----
class Brush:
    def __init__(self, bake):
        self.pid, self.g, self.pos, self.nrm, ao = bake['pid'], bake['grad'][..., None], bake['pos'], bake['nrm'], bake['ao'][..., None]
        self.ao = ao; self.x, self.y, self.z = (self.pos[..., i:i + 1] for i in range(3)); self.ax = np.abs(self.x); self.up = self.nrm[..., 2:3]; self.front = -self.nrm[..., 1:2]
        self.occ = 0.5 + 0.5 * ss(0.1, 0.85, ao)
    def noise(self, scale, octaves=3, seed=1): return fbm(self.pos, scale, octaves, seed)[..., None]
    def strands(self, scale=16.0, seed=9, squash=(1, 1, 0.14), k=30): return 0.5 + 0.5 * np.sin(fbm(self.pos * np.array(squash, np.float32), scale, 2, seed)[..., None] * k)
    def fur(self, d, m, l, scale=16.0, seed=9, squash=(1, 1, 0.14)):
        """Painted fur: dark in the creases, strands, light on top and at the locks' tips."""
        s = self.strands(scale, seed, squash); c = mix(d, m, ss(0.05, 0.7, self.ao) * 0.7 + 0.3 * s); return mix(c, l, (0.2 + 0.5 * s) * ss(0.1, 0.9, self.up * 0.5 + 0.5 * self.g + 0.2) * ss(0.2, 0.7, self.ao))
    def hide(self, d, m, l, scale=5.0, seed=3):
        """Skin or chitin: a broad mottle, lit above, dark in the creases."""
        n = self.noise(scale, 3, seed); c = mix(m, l, 0.35 * n + 0.5 * np.clip(self.up, 0, 1)); return mix(c, d, ss(0.65, 0.1, self.ao) * 0.8 + 0.2 * ss(0.2, -0.8, self.up))
    def horn(self, d, m, l, rings=0.0):
        c = mix(d, m, ss(0.0, 0.45, self.g)); c = mix(c, l, ss(0.45, 1.0, self.g)); 
        if rings: c = c * (1 - 0.18 * ss(0.3, 0.9, np.sin(self.g * rings)))
        return c * self.occ
    def metal(self, d, m): return mix(d, m, self.g * 0.6 + ss(-0.4, 0.8, self.up) * 0.4) * (0.85 + 0.3 * self.noise(9.0)) * self.occ
    def layer(self, base, layers):
        col = base
        for k, c in layers: col = np.where((self.pid == k)[..., None], c, col)
        return col


def grow(parts, bone, pivot, k, move=(0, 0, 0)):
    """One bone's flesh and all it wears scaled about a point (as far as each corner follows that bone), then moved."""
    k, move = V(k), V(move)
    for o in parts:
        g = o.vertex_groups.get(bone)
        if not g: continue
        for v in o.data.vertices:
            w = next((q.weight for q in v.groups if q.group == g.index), 0)
            if w: d = v.co - pivot; v.co += (V((d.x * (k.x - 1), d.y * (k.y - 1), d.z * (k.z - 1))) + move) * w


def reshape(parts, fn):
    """The finished body and its bones bent alike: fn(point) gives where each goes."""
    for o in parts:
        for v in o.data.vertices: v.co = fn(v.co.copy())
    def eb(bones):
        new = [(b, fn(b.head.copy()), fn(b.tail.copy())) for b in bones]
        for b in bones: b.use_connect = False
        for b, h, t in new: b.head, b.tail = h, t
    edit(eb)


def finish(form, parts, painter, glow=(), strength=0.6, lit=None, warp=None):
    """(warp: called on the parts once painted, for a last change of proportions; see `reshape`.)"""
    K.save_tex(painter(Brush(K.bake(parts))), f'{K.OUT}/{form}_texture.png')
    if warp: warp(parts)
    kinds = {'': ([i for i in range(1, 16) if i not in glow], 0, None)}
    if glow: kinds['_glow'] = (list(glow), strength, None)
    K.materials(form, parts, f'{K.OUT}/{form}_texture.png', kinds); K.strip_attrs(parts)
    print('TRIS', sum(K.tris(o) for o in parts)); K.export([K.join(parts, form.capitalize())], form)
