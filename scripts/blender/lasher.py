# Builds the lashers (models/lasher source GLB) in Blender, headless: the old world's walking man-eating orchid, the
# bloodpetals of Un'Goro and the vines of Maraudon, Dire Maul and the Wailing Caverns.
#
# Neither pack has one (KayKit has no plant creature; Quaternius's are pot plants), so this is new geometry on a small
# rig of its own: a stem of four bones to the head, two vine arms of four, four petals and a ring of roots, with its own
# five clips. The elementals' kit (scripts/blender/elemkit.py) makes the parts, the bake and the materials.
#
# What makes it read at phone distance (reference brief: mobs/lasher/reference-brief.md on the models branch; all twelve
# of the census's lashers share this one look):
#   - a stem that flares at the foot into a skirt, split into long pointed roots splayed flat along the ground;
#   - two long, thin vine arms held out sideways and hooked at the ends, set with pale thorns;
#   - for a head an orchid: two tall petals up like ears, two short ones down like jowls, cupped forward;
#   - at the flower's heart a burst of bright spikes, a pale fan of stamens and two curling feelers above;
#   - ribbed stalk in one strong colour, the petals a second, their edges and the roots' tips dark.
#
#   python scripts/blender/lasher.py <out dir>
#
# Writes <out>/lasher.glb (Idle, Creep, Lash, Hit, Death), <out>/lasher.blend, <out>/lasher_texture.png (Un'Goro's
# crimson and magenta) and the other palettes on the same layout: lasher-green, lasher-gold and lasher-ash (_texture.png).
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np
from mathutils import Vector, Quaternion
import elemkit as ek
from elemkit import Part, tongue, ellipsoid, bake, materials, save_tex, fbm, rgb, mix, ss, tris, frame
from dragonkit import Poser

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = os.path.abspath(args[0]); os.makedirs(OUT, exist_ok=True)
V = lambda *a: Vector(a[0]) if len(a) == 1 else Vector(a)
rad = math.radians; R = random.Random(4)
STEM, ROOT, THORN, PETAL, INNER, SPIKE, FAN, ARM = range(1, 9)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
ek.scene = scene; ek.OUT = OUT
X, Z = V(1, 0, 0), V(0, 0, 1)

# ---------------------------------------------------------------- the stem (front -Y, up Z, origin on the ground)
# (y, z, radius): a wide skirt drawn in to a waist, a slim stalk leaning back, then nodding forward to the flower.
KEYS = [(0.0, 0.05, 0.56), (0.0, 0.2, 0.42), (0.02, 0.42, 0.3), (0.05, 0.72, 0.215), (0.08, 1.05, 0.165), (0.1, 1.4, 0.15), (0.06, 1.7, 0.14), (-0.05, 1.93, 0.125), (-0.15, 2.05, 0.1)]


def catmull(P, n):
    out = []; Q = [P[0]] + P + [P[-1]]
    for i in range(1, len(Q) - 2):
        a, b, c, d = (np.array(x, float) for x in Q[i - 1:i + 3])
        for k in range(n):
            t = k / n; out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [np.array(P[-1], float)])


FINE = catmull(KEYS, 6); NR = len(FINE); LOBES, SIDES = 7, 28


def swept(part, pts, radii, pid, bones, sides=8, ribs=0, rib=0.0, g0=0.0, g1=1.0, cap=True):
    """A tube along pts; bones: per point, [(bone, weight)]. Kept for weights by hand (WTS: vertex -> weights)."""
    verts, faces, gs = [], [], []; n = len(pts); ref = X
    for i, p in enumerate(pts):
        t = (pts[min(n - 1, i + 1)] - pts[max(0, i - 1)]).normalized(); u = (ref - t * ref.dot(t)).normalized(); w = t.cross(u); ref = u
        for k in range(sides):
            a = 2 * math.pi * k / sides; m = 1 + rib * math.cos(ribs * a) if ribs else 1.0
            verts.append(p + (u * math.cos(a) + w * math.sin(a)) * radii[i] * m)
            gs.append(g0 + (g1 - g0) * i / (n - 1) if not ribs else 0.5 + 0.5 * math.cos(ribs * a)); WTS.setdefault(part.name, []).append(bones[i])
    for i in range(n - 1):
        for k in range(sides): a, b = i * sides + k, i * sides + (k + 1) % sides; faces.append((a, b, b + sides, a + sides))
    if cap:
        verts += [pts[0], pts[-1] + (pts[-1] - pts[-2]) * 0.4]; gs += [g0, g1]; WTS[part.name] += [bones[0], bones[-1]]
        for k in range(sides): faces.append(((k + 1) % sides, k, n * sides)); b = (n - 1) * sides; faces.append((b + k, b + (k + 1) % sides, n * sides + 1))
    part.add(verts, faces, pid, gs, None)


WTS = {}


def between(names, cuts, x):
    """Two neighbouring bones' weights at x, blended smoothly between their middles."""
    if x <= cuts[0]: return [(names[0], 1.0)]
    for (na, ca), (nb, cb) in zip(zip(names, cuts), zip(names[1:], cuts[1:])):
        if x <= cb: t = (x - ca) / (cb - ca); t = t * t * (3 - 2 * t); return [(na, 1 - t), (nb, t)]
    return [(names[-1], 1.0)]


stem = Part('Lasher_Stem')
pts = [V(0, y, z) for y, z, _ in FINE]
sw = [between(['root', 'stem0', 'stem1', 'stem2', 'head'], [0.18, 0.55, 1.05, 1.55, 1.95], z) for _, z, _ in FINE]
swept(stem, pts, [r for *_, r in FINE], STEM, sw, sides=SIDES, ribs=LOBES, rib=0.13)

# The roots: the skirt's seven ribs run on into long pointed roots, splayed flat, their tips turned up a little.
roots = []
rp = Part('Lasher_Roots')
for k in range(LOBES):
    a = 2 * math.pi * k / LOBES + math.pi / 2 / LOBES; out = V(math.cos(a), math.sin(a), 0); ln = R.uniform(0.78, 1.0) * (0.85 if out.y < -0.5 else 1.05)
    side = V(-out.y, out.x, 0); sway = R.uniform(-0.16, 0.16)
    P = [out * (0.17 + (ln + 0.05) * t) + side * sway * t * t + Z * (0.62 * (1 - t) ** 3 + 0.045 + 0.13 * t ** 5) for t in (i / 8 for i in range(9))]
    rad_ = [0.05, 0.125, 0.15, 0.135, 0.115, 0.092, 0.066, 0.038, 0.008]; b = f'root{k}'
    roots.append((b, P[1], P[-1]))
    swept(rp, P, rad_, ROOT, [[('root', 1.0)], [('root', 0.75), (b, 0.25)], [('root', 0.35), (b, 0.65)]] + [[(b, 1.0)]] * 6, sides=8)

# ---------------------------------------------------------------- the vine arms
arms = Part('Lasher_Arms'); thorns = Part('Lasher_Thorns'); ARMJ = {}
APTS = [(0.06, 1.3, 0.1), (0.3, 1.2, 0.04), (0.58, 1.17, -0.06), (0.86, 1.2, -0.2), (1.12, 1.3, -0.36), (1.32, 1.45, -0.52), (1.4, 1.62, -0.68), (1.34, 1.76, -0.82), (1.2, 1.8, -0.93)]
for s, S_ in ((1, 'L'), (-1, 'R')):
    F = catmull([(x, z, y) for x, z, y in APTS], 3); n = len(F); P = [V(s * x, y, z + (0.0 if s > 0 else -0.05 * x)) for x, z, y in F]
    rr = [0.085 * (1 - i / (n - 1)) ** 0.7 + 0.024 * (1 - i / (n - 1)) + 0.006 for i in range(n)]
    names = ['stem1'] + [f'arm{S_}{k}' for k in range(4)]
    bw = [between(names, [0.0, 0.1, 0.38, 0.62, 0.86], i / (n - 1)) for i in range(n)]
    swept(arms, P, rr, ARM, bw, sides=8)
    ARMJ[S_] = [P[0], P[round(n * 0.25)], P[round(n * 0.5)], P[round(n * 0.75)], P[-1]]
    for q in range(8):                               # pale thorns, up and forward along each vine
        i = 4 + round(q * (n - 7) / 7.5); t = (P[i + 1] - P[i - 1]).normalized(); u, w = frame(t); a = q * 2.3 + (0 if s > 0 else 1)
        o = (u * math.cos(a) + w * math.sin(a)); o.z = abs(o.z); o = (o + t * 0.25).normalized()
        k0 = len(thorns.verts); tongue(thorns, P[i] + o * rr[i] * 0.6, o, 0.13, 0.034, THORN, None, sides=6, rings=4)
        WTS.setdefault('Lasher_Thorns', []).extend([bw[i]] * (len(thorns.verts) - k0))

# ---------------------------------------------------------------- the flower
HC = V(0, -0.16, 2.05); HF = V(0, -0.96, 0.02).normalized(); HU = V(0, 0.02, 0.96).normalized()
def hp(f, x, u): return HC + HF * f + X * x + HU * u


def petal(part, bone, root, d, length, width, curl, cup, pid=PETAL, nu=10, nv=7, th=0.02):
    """A thick, cupped petal from root along d, opening toward the front; curl bends its tip back (-) or forward (+)."""
    d = d.normalized(); nrm = (HF - d * HF.dot(d)).normalized(); side = d.cross(nrm).normalized(); verts, faces, gs, pids = [], [], [], []
    for face in (1, -1):
        for i in range(nu):
            t = i / (nu - 1); c = root + d * length * t + nrm * curl * length * t * t
            w = width * max(0.012, (0.3 + 1.25 * t) * (1 - t ** 2.6) * 1.12)
            for j in range(nv):
                q = 2 * j / (nv - 1) - 1; e = (1 - abs(q) ** 3) * (1 - t ** 8)
                verts.append(c + side * q * w + nrm * (cup * w * (q * q) + 0.035 * length * (1 - abs(q)) ** 2 * -1 + face * th * (0.12 + 0.88 * e)))
                gs.append(max(abs(q) ** 2 * 0.9, t ** 1.6)); pids.append(INNER if face > 0 else pid)
    n = nu * nv
    for off, fl in ((0, 0), (n, 1)):
        for i in range(nu - 1):
            for j in range(nv - 1): a = off + i * nv + j; f = (a, a + 1, a + nv + 1, a + nv); faces.append(f if not fl else f[::-1])
    rim = [i * nv for i in range(nu)] + [(nu - 1) * nv + j for j in range(1, nv)] + [i * nv + nv - 1 for i in range(nu - 2, -1, -1)] + list(range(nv - 2, 0, -1))
    for a, b in zip(rim, rim[1:] + rim[:1]): faces.append((a, b, b + n, a + n))
    part.add(verts, faces, pids, gs, bone)


fl = Part('Lasher_Flower'); PJ = {}
for s, S_ in ((1, 'L'), (-1, 'R')):
    for nm, root, d, ln, wd, curl, cup in (('up', hp(0.02, 0.07 * s, 0.05), X * s * 0.5 + Z * 0.95, 0.88, 0.25, 0.1, 0.55),
                                           ('dn', hp(0.02, 0.06 * s, -0.04), X * s * 0.52 - Z * 0.85, 0.52, 0.2, 0.22, 0.6)):
        petal(fl, nm + S_, root, d + HF * 0.12, ln, wd, curl, cup); PJ[nm + S_] = (root, root + d.normalized() * ln)
# The heart: a green cup behind, a knot of seeds, a burst of bright spikes, a pale fan of stamens above, two feelers.
ellipsoid(fl, hp(-0.03, 0, 0), (0.14, 0.13, 0.14), STEM, 'head', seg=12, rings=8, g=0.4)
ellipsoid(fl, hp(0.1, 0, 0), (0.085, 0.07, 0.085), SPIKE, 'head', seg=10, rings=7, g=0.0)
for k in range(11):
    a = 2 * math.pi * k / 11 + 0.2; lp = 0.27 if k % 2 else 0.19
    tongue(fl, hp(0.12, 0.03 * math.cos(a), 0.03 * math.sin(a)), HF * 0.62 + (X * math.cos(a) + HU * math.sin(a)) * 0.85, lp, 0.03, SPIKE, 'head', sides=5, rings=4)
for k in range(5):
    x = (k - 2) / 2
    tongue(fl, hp(0.07, 0.045 * x, 0.08), HU + X * x * 0.42 + HF * 0.28, 0.4 - 0.09 * abs(x), 0.036, FAN, 'head', sides=5, rings=5, bend=HF, bendk=0.5)
for s in (1, -1):
    tongue(fl, hp(0.05, 0.05 * s, 0.09), HU * 0.9 + X * s * 0.4 + HF * 0.25, 0.92, 0.02, FAN, 'upL' if s > 0 else 'upR', sides=5, rings=11, bend=X * s + HF * 0.4 - HU * 0.75, bendk=2.3, profile=lambda t: 1.0 - 0.5 * t)
    ellipsoid(fl, V(fl.verts[-2]), (0.03, 0.03, 0.03), SPIKE, 'upL' if s > 0 else 'upR', seg=7, rings=5, g=0.6)

parts = [p.build() for p in (stem, rp, arms, thorns, fl)]

# ---------------------------------------------------------------- the rig
J = dict(root=(V(0, 0, 0), V(0, 0, 0.3)), stem0=(V(0, 0.02, 0.3), V(0, 0.06, 0.8)), stem1=(V(0, 0.06, 0.8), V(0, 0.1, 1.35)), stem2=(V(0, 0.1, 1.35), V(0, 0, 1.84)), head=(V(0, 0, 1.84), HC + HF * 0.3))
PARENT = dict(stem0='root', stem1='stem0', stem2='stem1', head='stem2')
for S_, js in ARMJ.items():
    for k in range(4): J[f'arm{S_}{k}'] = (js[k], js[k + 1]); PARENT[f'arm{S_}{k}'] = f'arm{S_}{k - 1}' if k else 'stem1'
for n, (a, b) in PJ.items(): J[n] = (a, b); PARENT[n] = 'head'
for n, a, b in roots: J[n] = (a, b); PARENT[n] = 'root'
arm = bpy.data.armatures.new('Lasher_Rig'); rig = bpy.data.objects.new('Lasher_Rig', arm)
scene.collection.objects.link(rig); bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='EDIT')
for n, (h, t) in J.items(): b = arm.edit_bones.new(n); b.head = h; b.tail = t
for n, p in PARENT.items(): arm.edit_bones[n].parent = arm.edit_bones[p]
bpy.ops.object.mode_set(mode='OBJECT'); ek.rig = rig
for o in parts:
    for i, ws in enumerate(WTS.get(o.name, [])):
        for n, w in ws: (o.vertex_groups.get(n) or o.vertex_groups.new(name=n)).add([i], w, 'REPLACE')
print('triangles', {o.name: tris(o) for o in parts}, sum(tris(o) for o in parts))

# ---------------------------------------------------------------- paint
maps = bake(parts, ao=True, ao_samples=48)
pid, grad, pos, nrm, ao = maps['pid'], maps['grad'], maps['pos'], maps['nrm'], maps['ao']
mott, fine = fbm(pos, 3.5, 3, seed=5), fbm(pos, 11.0, 2, seed=9); z = pos[..., 2]; up = np.clip(nrm[..., 2], -1, 1)
rd = np.hypot(pos[..., 0], pos[..., 1]); ang = np.arctan2(pos[..., 2] - HC.z, pos[..., 0]); fr = np.hypot(pos[..., 2] - HC.z, pos[..., 0])


def paint(P):
    vein = ss(0.35, 0.9, np.sin(z * 9 + fine * 5) * 0.2 + grad)                   # lit ribs, dark furrows
    st = mix(P['stemdark'], P['stem'], np.clip(vein * 0.8 + 0.3 * (mott - 0.4) + 0.2 * up, 0, 1)[..., None])
    st = mix(st, P['stemlight'], (ss(0.75, 1.0, vein) * ss(0.45, 0.7, mott + 0.12) * 0.75)[..., None])
    st = mix(st, P['foot'], (ss(0.55, 0.12, z) * 0.75)[..., None])
    ro = mix(P['foot'], P['stemlight'], (ss(0.35, 0.95, up) * 0.4 * ss(0.7, 0.35, grad))[..., None])
    ro = mix(ro, P['tip'], ss(0.45, 0.92, grad + (mott - 0.5) * 0.3)[..., None])
    ro = mix(ro, P['stem'], (ss(0.26, 0.55, z) * 0.9)[..., None])
    ar = mix(P['stemdark'], P['stem'], np.clip(0.5 + 0.5 * up + 0.5 * (mott - 0.5), 0, 1)[..., None])
    ar = mix(ar, P['stemlight'], (ss(0.5, 0.95, up) * 0.45)[..., None]); ar = mix(ar, P['tip'], (ss(0.8, 1.0, grad) * 0.8)[..., None])
    streak = 0.5 + 0.5 * np.sin(ang * 38 + fine * 3)
    pe = mix(P['petal'], P['petallight'], np.clip(ss(0.55, 0.05, grad) * 0.55 + streak * 0.22 + 0.4 * (mott - 0.5), 0, 1)[..., None])
    inn = mix(pe, P['heart'], (ss(0.42, 0.1, fr) * 0.75)[..., None])
    inn = mix(inn, P['petaledge'], (ss(0.55, 1.0, grad) * 0.85)[..., None])
    bk = mix(pe * 0.82, P['petaledge'], (ss(0.45, 1.0, grad) * 0.8)[..., None])
    sp = mix(P['spike'], P['spiketip'], ss(0.1, 0.9, grad)[..., None]); fa = mix(P['heart'], P['fan'], ss(0.0, 0.5, grad)[..., None])
    th = mix(P['stemlight'], P['thorn'], ss(0.05, 0.5, grad)[..., None])
    col = np.zeros(pid.shape + (3,), np.float32)
    for k, c in ((STEM, st), (ROOT, ro), (ARM, ar), (PETAL, bk), (INNER, inn), (SPIKE, sp), (FAN, fa), (THORN, th)): m = pid == k; col[m] = c[m]
    return col * np.where((pid == SPIKE) | (pid == FAN), 1.0, 0.5 + 0.5 * ao)[..., None]


PALS = {
    # Un'Goro's bloodpetals (and Dire Maul's): a red-brown stalk, magenta petals edged in violet, a hot pink heart.
    'lasher': dict(stem=rgb(168, 50, 44), stemdark=rgb(82, 20, 32), stemlight=rgb(228, 116, 84), foot=rgb(160, 44, 100), tip=rgb(48, 14, 40), petal=rgb(206, 36, 138), petallight=rgb(250, 118, 190),
                   petaledge=rgb(82, 20, 98), heart=rgb(255, 176, 200), spike=rgb(255, 70, 110), spiketip=rgb(255, 214, 224), fan=rgb(250, 244, 196), thorn=rgb(250, 214, 190)),
    # The Wailing Caverns' Deviate Lashers: leaf green, dusky violet petals, a yellow heart, aqua stamens.
    'lasher-green': dict(stem=rgb(84, 172, 44), stemdark=rgb(28, 80, 26), stemlight=rgb(176, 230, 88), foot=rgb(96, 88, 112), tip=rgb(58, 26, 52), petal=rgb(120, 92, 150), petallight=rgb(184, 170, 208),
                         petaledge=rgb(60, 104, 44), heart=rgb(214, 240, 150), spike=rgb(255, 200, 30), spiketip=rgb(255, 246, 160), fan=rgb(110, 244, 226), thorn=rgb(236, 246, 190)),
    # Maraudon's Constrictor Vines: olive gold, petals from violet to straw, an orange heart.
    'lasher-gold': dict(stem=rgb(168, 150, 40), stemdark=rgb(78, 66, 20), stemlight=rgb(226, 212, 92), foot=rgb(140, 122, 34), tip=rgb(60, 40, 20), petal=rgb(166, 140, 140), petallight=rgb(226, 210, 170),
                        petaledge=rgb(110, 84, 30), heart=rgb(255, 224, 120), spike=rgb(255, 140, 24), spiketip=rgb(255, 232, 130), fan=rgb(246, 240, 190), thorn=rgb(244, 234, 180)),
    # Dire Maul's Phase Lashers: slate and bone.
    'lasher-ash': dict(stem=rgb(84, 98, 112), stemdark=rgb(32, 38, 48), stemlight=rgb(154, 168, 178), foot=rgb(70, 80, 92), tip=rgb(22, 24, 30), petal=rgb(120, 122, 112), petallight=rgb(214, 210, 184),
                       petaledge=rgb(40, 44, 50), heart=rgb(236, 230, 196), spike=rgb(240, 214, 120), spiketip=rgb(255, 250, 220), fan=rgb(250, 246, 226), thorn=rgb(226, 226, 214)),
}
for name, P in PALS.items(): save_tex(paint(P), f'{OUT}/{name}_texture.png')
materials('lasher', parts, f'{OUT}/lasher_texture.png', {'': ([STEM, ROOT, THORN, PETAL, INNER, ARM], 0, None), '_glow': ([SPIKE, FAN], 0.35, None)})
ek.strip_attrs(parts); whole = ek.join(parts, 'Lasher')

# ---------------------------------------------------------------- clips
poser = Poser(rig); X_, Y_, Z_ = (1, 0, 0), (0, 1, 0), (0, 0, 1)   # (+X bows the stem forward, -X leans it back)
S = math.sin; TAU = 2 * math.pi; ST = ['stem0', 'stem1', 'stem2']
def sm(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def key(name, frames, fn):
    """fn(t) -> {bone: (rots [(world axis, deg)], offset or None)}, keyed on every frame."""
    act = bpy.data.actions.new(name); act.use_fake_user = True; rig.animation_data_create(); rig.animation_data.action = act
    for f in range(frames + 1):
        pose = fn(f / frames)
        for pb in rig.pose.bones:
            pb.rotation_mode = 'QUATERNION'; rots, off = pose.get(pb.name, ([], None))
            pb.rotation_quaternion = poser.q(pb.name, [(a, rad(d)) for a, d in rots]) if rots else Quaternion()
            pb.location = poser.loc(pb.name, off) if off is not None else V(0, 0, 0)
            pb.keyframe_insert('rotation_quaternion', frame=f)
            if pb.name == 'root': pb.keyframe_insert('location', frame=f)


def petals(p, o):
    """The flower opens (+) or shuts (-): each petal away from the middle, about the front axis."""
    for S_, s in (('L', 1), ('R', -1)): p['up' + S_] = ([(Y_, s * o), (X_, -o * 0.4)], None); p['dn' + S_] = ([(Y_, -s * o), (X_, o * 0.4)], None)


def wave(p, a, amp):
    for S_, s in (('L', 1), ('R', -1)):
        for k in range(4): p[f'arm{S_}{k}'] = ([(Y_, -s * amp * S(a - k * 0.9 + (0 if s > 0 else 1.3))), (Z_, s * amp * 0.6 * S(a - k * 0.8 + 0.7))], None)


def feet(p, a, amp):
    for k, (n, q, w) in enumerate(roots):
        d = (w - q).normalized(); ax = (-d.y, d.x, 0); p[n] = ([(ax, -amp * max(0, S(a + k * TAU * 3 / LOBES))), (Z_, amp * 0.7 * S(a + k * TAU * 3 / LOBES + 1.6))], None)


def idle(t):
    a = TAU * t; p = {b: ([(X_, 2.2 * S(a - k * 0.6)), (Y_, 3 * S(a - k * 0.7 + 1))], None) for k, b in enumerate(ST)}
    p['head'] = ([(X_, 4 * S(a + 1.2)), (Y_, 5 * S(a - 1))], None); petals(p, 4 * S(a)); wave(p, a, 7); feet(p, a, 2); return p


def creep(t):
    # It crawls on its roots, each lifting and reaching in turn, the stalk swaying, the vines trailing.
    a = TAU * t; p = {b: ([(X_, 4 + 3 * S(2 * a - k * 0.6)), (Y_, 6 * S(a - k * 0.7))], None) for k, b in enumerate(ST)}
    p['root'] = ([(Y_, -3 * S(a))], (0, 0, 0.03 + 0.03 * S(2 * a))); p['head'] = ([(X_, -10), (Y_, -8 * S(a - 1.6))], None); petals(p, 2 * S(2 * a)); wave(p, a, 12); feet(p, a, 17); return p


def lash(t):
    # Rears back, petals wide and both vines drawn up behind (to 0.42), then whips them over and down in front (0.54).
    up = sm(t / 0.42) * (1 - sm((t - 0.42) / 0.12)); hit = sm((t - 0.42) / 0.12) * (1 - sm((t - 0.66) / 0.34))
    p = {b: ([(X_, -11 * up + 15 * hit)], None) for b in ST}; p['head'] = ([(X_, -8 * up - 16 * hit)], None); petals(p, 14 * up - 10 * hit)
    for S_, s in (('L', 1), ('R', -1)):
        for k in range(4): p[f'arm{S_}{k}'] = ([(Y_, -s * [42, 20, 12, 8][k] * up), (X_, -[20, 14, 10, 8][k] * up + [18, 10, 6, 2][k] * hit), (Z_, -s * [44, 16, 6, 0][k] * hit)], None)
    return p


def hurt(t):
    k = math.exp(-4.5 * t) * S(t * TAU * 1.4); p = {b: ([(X_, -9 * k), (Y_, 4 * k)], None) for b in ST}
    p['head'] = ([(X_, -14 * k)], None); petals(p, -16 * abs(k)); wave(p, 1.2, 16 * k); return p


def death(t):
    # Wilts: the stalk folds over sideways to the ground, the petals close, the vines and roots go slack.
    c = sm((t - 0.08) / 0.72); w = S(t * TAU * 2.5) * (1 - sm(t / 0.5)) * 6
    p = {b: ([(Y_, d * c + w), (X_, 6 * c)], None) for b, d in zip(ST, (52, 34, 14))}
    p['head'] = ([(Y_, 8 * c), (X_, 14 * c)], None); petals(p, -20 * c)
    for S_, s in (('L', 1), ('R', -1)):
        for k in range(4): p[f'arm{S_}{k}'] = ([(Y_, ([-34, -22, -8, 0] if s > 0 else [-64, -30, -14, -6])[k] * c), (Z_, -s * [10, 14, 14, 10][k] * c)], None)
    return p


for nm, fr, fn in [('Idle', 48, idle), ('Creep', 28, creep), ('Lash', 30, lash), ('Hit', 12, hurt), ('Death', 32, death)]: key(nm, fr, fn)
rig.animation_data.action = bpy.data.actions['Idle']
for pb in rig.pose.bones: pb.rotation_quaternion = Quaternion(); pb.location = (0, 0, 0)
ek.export([whole], 'lasher')
