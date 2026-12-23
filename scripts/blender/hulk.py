# Three big bare-bodied brutes on KayKit's Barbarian rig (scripts/blender/elemkit.py does the rig, the part builders, the
# bake and the export), so they play the Adventurers' own clips. All are the same road: a heavily muscled body in
# metaballs, voxel remeshed and skinned by distance; a head sculpted the same way, finer; a beard of thick locks; a
# great hammer in the right hand; everything painted in numpy over the baked position, normal and occlusion.
#
#   earthen    the Vaultborn Mason (mobs/earthen): Uldaman's Earthen, a living statue of a dwarf: grey stone with fine
#              cracks, short thick legs, a bald crown with a blue gem at the brow, a rust beard, carved bracers with
#              blue gems, a carved belt round stone trunks, blue-lit eyes, a white stone maul bound in green cord.
#   seagiant   the Tidewrack Giant (mobs/seagiant): Classic's sea giants (Azshara's Striders, Feralas's Shore and Wave
#              Striders, the Deepstriders): a hunched blue-green colossus, finned ears, a long beard of kelp, scallop
#              shells for shoulder plates, kelp cord wound round the forearms, an ochre sash under a belt of rings with
#              weed hanging from it, a bronze-bound hammer.
#
#   lostone    the Mirebound Outcast (mobs/lostone): the Swamp of Sorrows' Lost Ones: a stooping, pot-bellied, lavender
#              outcast on long legs with great cloven feet, a long drooping face ending in stubby feelers, lit eyes
#              under a leather hood with one swept-back horn, bandaged forearms, a loincloth, a bone charm, a club.
#
#   python scripts/blender/hulk.py <KayKit Adventurers dir> <out dir> earthen|seagiant|lostone
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import bpy, math, sys, os, random
import numpy as np
from mathutils import Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from elemkit import V, Part, BODY, EYE, rgb, mix, ss, fbm

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]
assert FORM in ('earthen', 'seagiant', 'lostone')
SEA, LOST = FORM == 'seagiant', FORM == 'lostone'
HEAD, BEARD, GEM, CARVED, WOOD, METAL, CORD, SHELL, SASH, WEED, NAIL = 13, 14, 4, 3, 6, 7, 8, 10, 11, 12, 9   # part ids
R = random.Random(4)
rig = K.load(KK, OUT, 'Hulk_Rig')
B = K.blob

# ---- The rest pose: the sea giant hunched, both with the legs a little apart ----
if LOST:      # longer legs, everything above them raised to match
    LEG = 1.5; bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT'); eb = rig.data.edit_bones
    z0, z1 = eb['foot.l'].head.z, eb['upperleg.l'].head.z; lift = (z1 - z0) * (LEG - 1)
    for b in eb:
        n = b.name.split('.')[0]
        if n in ('foot', 'toes', 'heelIK', 'toeIK', 'IK-foot', 'IK-toe', 'control-foot', 'control-toe', 'control-heel', 'root', 'Rig') or 'foot' in n or 'toe' in n or 'heel' in n: continue
        for p in (b.head, b.tail) if n not in ('lowerleg',) else (b.head, b.tail):
            p.z = z0 + (p.z - z0) * LEG if n in ('upperleg', 'lowerleg', 'kneeIK') else p.z + lift
    bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update()
if SEA or LOST:
    rig.data.pose_position = 'POSE'
    def bend(n, deg): rig.pose.bones[n].rotation_quaternion = Quaternion(V((1, 0, 0)), math.radians(deg))
    bend('spine', 10); bpy.context.view_layer.update()
    sgn = 1 if (rig.matrix_world @ rig.pose.bones['spine'].tail).y < 0 else -1
    bend('spine', 7 * sgn); bend('chest', (11 if SEA else 20) * sgn); bend('head', (-18 if SEA else -26) * sgn)
    bpy.context.view_layer.update(); bpy.context.view_layer.objects.active = rig; rig.select_set(True)
    bpy.ops.object.mode_set(mode='POSE'); bpy.ops.pose.select_all(action='SELECT'); bpy.ops.pose.armature_apply(selected=False)
    bpy.ops.object.mode_set(mode='OBJECT')
    for pb in rig.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0)
    rig.data.pose_position = 'REST'; bpy.context.view_layer.update()
bh = lambda n: rig.matrix_world @ rig.data.bones[n].head_local
bt = lambda n: rig.matrix_world @ rig.data.bones[n].tail_local
CH, CT, SP, HP, HD, HT = bh('chest'), bt('chest'), bh('spine'), bh('hips'), bh('head'), bt('head')
print('BONES', {n: tuple(round(x, 2) for x in bh(n)) for n in ('hips', 'spine', 'chest', 'head', 'upperarm.l', 'lowerarm.l', 'hand.l', 'upperleg.l', 'lowerleg.l', 'foot.l')}, 'HT', tuple(round(x, 2) for x in HT))
side = lambda s: 'l' if s > 0 else 'r'

# ---- The body: chest, belly and arms one mass, the muscles standing out ----
mb, mbo = K.family('body', 0.02)
mid = CH.lerp(HD, 0.5)
if LOST: B(mb, SP.lerp(CH, 0.12) + V((0, -0.13, 0.0)), 0.25, 1.05, 1.0, 1.0)      # a pot belly
for s in (1, -1):
    B(mb, mid + V((0.15 * s, -0.13, -0.02)), 0.185, 1.15, 0.8, 0.85)          # the chest
    B(mb, mid + V((0.17 * s, 0.07, -0.02)), 0.21, 1.0, 1.0, 1.15)             # the back
    B(mb, SP.lerp(CH, 0.75) + V((0.2 * s, 0.02, 0.0)), 0.16, 0.85, 1.0, 1.25)  # the flanks
    B(mb, HD + V((0.15 * s, 0.05, -0.03)), 0.13, 1.35, 1.0, 0.75)              # the yoke of the neck
    for k, z in enumerate(() if LOST else (0.72, 0.42, 0.12)):                                # the belly's six
        B(mb, SP.lerp(CH, z) + V((0.065 * s, -0.215 + 0.01 * k, 0)), 0.075, 1.0, 0.8, 0.95)
B(mb, SP.lerp(CH, 0.35), 0.24, 1.1, 0.9, 1.1)
B(mb, HP + V((0, 0, 0.05)), 0.24, 1.15, 0.92, 0.85)
B(mb, HD + V((0, 0.01, 0.02)), 0.14, 1.1, 1.0, 1.0)
for s in (1, -1):
    x = side(s)
    ua, ue, la, le, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}')
    B(mb, ua + V((0.06 * s, 0, 0.05)), 0.2, 1.0, 1.0, 1.0)                    # the shoulder
    K.tube(mb, ua, ue, 0.13, 0.115, 5)
    B(mb, ua.lerp(ue, 0.62) + V((0, -0.045, 0.02)), 0.12, 1.25, 0.9, 0.95)    # the upper arm, front and back
    B(mb, ua.lerp(ue, 0.62) + V((0, 0.065, -0.01)), 0.11, 1.25, 0.9, 0.95)
    K.tube(mb, la, le, 0.125, 0.105 if not SEA else 0.13, 5)
    B(mb, la.lerp(le, 0.35) + V((0, 0, 0.03)), 0.15 if not SEA else 0.17, 1.25, 1.0, 0.95)    # the forearm
    fc = ha.lerp(he, 0.6); k = 1.0 if not SEA else 1.12
    B(mb, fc, 0.125 * k, 1.15, 1.1, 0.95, stiff=3)                            # the fist, fingers curled under, a thumb
    for dy in (-0.1, -0.033, 0.033, 0.1):
        r = he + V((0.0, dy * k, 0.02))
        B(mb, r + V((0.03 * s, 0, 0)), 0.045 * k); B(mb, r + V((0.05 * s, 0, -0.07)), 0.042 * k)
    B(mb, ha.lerp(he, 0.45) + V((0.03 * s, -0.13 * k, -0.05)), 0.05 * k, 1.3, 1, 1)
body = K.to_mesh(mbo, 'body', voxel=0.015, ratio=0.085, smooth_it=4)
K.soft_weights(body, ['hips', 'spine', 'chest', 'head'] + [f'{n}.{x}' for n in ('upperarm', 'lowerarm', 'hand') for x in 'lr'],
               t0={'upperarm.l': 0.3, 'upperarm.r': 0.3}, bias={'head': 1.7})
legs = []
for s in (1, -1):
    x = side(s)
    ua, ue, la, le, fa = bh(f'upperleg.{x}'), bt(f'upperleg.{x}'), bh(f'lowerleg.{x}'), bt(f'lowerleg.{x}'), bh(f'foot.{x}')
    lm, lo = K.family(f'leg.{x}', 0.018)
    K.tube(lm, ua, ue, 0.18 if not LOST else 0.165, 0.13, 6); B(lm, ua.lerp(ue, 0.45) + V((0.03 * s, -0.05, 0)), 0.14, 1, 0.9, 1.2)
    B(lm, ue + V((0, -0.06 if not LOST else -0.085, 0)), 0.09); K.tube(lm, la, le, 0.125 if not LOST else 0.1, 0.1 if not LOST else 0.075, 4)
    B(lm, la.lerp(le, 0.4) + V((0.01 * s, 0.05, 0)), 0.12 if not LOST else 0.1, 1, 0.9, 1.2)
    if LOST:      # a shin flaring over a great cloven foot: two wide wedges
        K.tube(lm, la.lerp(le, 0.75), le + V((0, -0.02, 0)), 0.085, 0.12, 3)
        for t in (1, -1):
            B(lm, V((fa.x + 0.07 * t, fa.y - 0.13, 0.075)), 0.09, 1.0, 1.75, 0.9); B(lm, V((fa.x + 0.09 * t, fa.y - 0.27, 0.05)), 0.07, 1.0, 1.3, 0.8)
    else: B(lm, V((fa.x, fa.y - 0.07, 0.065)), 0.115, 1.1, 1.65, 0.62)
    for k in range(4 if not LOST else 0): B(lm, V((fa.x + (k - 1.5) * 0.062, fa.y - 0.245 + 0.012 * abs(k - 1) , 0.045)), 0.042 + 0.008 * ((k == 0) == (s > 0) and k in (0, 3)), 1, 1.35, 0.95)
    leg = K.to_mesh(lo, f'leg.{x}', voxel=0.015, ratio=0.12, smooth_it=4)
    K.soft_weights(leg, ['hips', f'upperleg.{x}', f'lowerleg.{x}', f'foot.{x}', f'toes.{x}'], t0={f'upperleg.{x}': 0.15})
    legs.append(leg)

# ---- The head: a broad skull, a heavy scowling brow over deep sockets, a big blunt nose, cheekbones, a square jaw ----
hs = 1.0 if SEA else 1.05 if LOST else 1.16
HC = HD + V((0, -0.05 if FORM == 'earthen' else -0.12 if SEA else -0.17, 0.2 * hs if not LOST else 0.12))
hp_ = lambda x, y, z: HC + V((x, y, z)) * hs
hm, ho = K.family('head', 0.013)
hb = lambda x, y, z, r, *a, **k: B(hm, hp_(x, y, z), r * hs, *a, **k)
hb(0, 0.02, 0.04, 0.185, 0.95, 1.08, 0.98); hb(0, -0.06, -0.1, 0.13, 1.08, 1.0, 0.95)
for s in (1, -1):
    hb(0.07 * s, -0.165, 0.045, 0.045, 1.5, 0.85, 0.62, rot=Quaternion(V((0, 1, 0)), 0.3 * s))   # the brow, drawn down at the middle
    hb(0.075 * s, -0.195, -0.012, 0.038, 1.1, 0.9, 0.8, neg=True, stiff=3)                       # the socket
    hb(0.105 * s, -0.135, -0.065, 0.05, 1.0, 0.9, 0.85)                                          # the cheekbone
    if not LOST: hb(0.035 * s, -0.205, -0.085, 0.026)                                                        # the nostrils
    if FORM == 'earthen':
        hb(0.185 * s, 0.01, 0.0, 0.042, 0.55, 1.0, 1.35)                                         # a round ear
if not LOST: hb(0, -0.195, -0.02, 0.028, 0.9, 1, 1.7); hb(0, -0.225, -0.075, 0.036)
else:         # a long drooping muzzle in rolls, a heavy lip
    for k, (yy, zz, rr) in enumerate(((-0.2, 0.01, 0.042), (-0.24, -0.05, 0.055), (-0.27, -0.115, 0.066), (-0.275, -0.185, 0.074))): hb(0, yy, zz, rr, 1.05, 1.1, 0.8, stiff=3)
    hb(0, -0.18, -0.23, 0.08, 1.2, 1.15, 0.7)
    for s in (1, -1): hb(0.09 * s, -0.15, -0.13, 0.05, 0.8, 1, 1.6)
if SEA: hb(0, -0.02, 0.17, 0.07, 0.5, 1.9, 0.6)                                                  # a ridge along the crown
head = K.to_mesh(ho, 'head', voxel=0.011, ratio=0.13, smooth_it=3)
for a in head.data.attributes['pid'].data: a.value = HEAD
K.rigid(head, 'head')
htree, btree, wtree = K.surface([head]), K.surface([body]), K.surface([body] + legs)     # (wtree: the hips with the thighs)

# ---- The small parts ----
bits, hair = Part('bits'), Part('beard')
for s in (1, -1):
    loc, _ = K.hit(htree, hp_(0.075 * s, -2, -0.014), V((0, 1, 0)))
    K.ellipsoid(bits, loc + V((0, 0.004, 0)), (0.034 * hs, 0.016 * hs, 0.017 * hs), EYE, 'head', rot=Quaternion(V((0, 1, 0)), 0.22 * s), seg=10, rings=6, g=1.0)
    if SEA:       # finned ears: three webbed points
        for k, (a, L) in enumerate(((0.75, 0.24), (0.3, 0.27), (-0.15, 0.2))):
            K.tongue(bits, hp_(0.15 * s, 0.0 + 0.02 * k, -0.02 - 0.02 * k), V((s * math.cos(a), 0.35, math.sin(a))), L, 0.055, HEAD, 'head', flat=0.4, sides=6, rings=5)
# The beard: rows of thick locks from the cheeks and under the nose, longest at the middle, lying down the chest.
def lock(x, z, L, w, spread, out=0.0):
    loc, n = K.hit(htree, hp_(x, -2, z), V((0, 1, 0)))
    if not loc: return
    d = V((x * spread, -0.42 - out, -1)).normalized()
    K.tongue(hair, loc + V((0, 0.035, 0.02)), d, L * hs, w * hs, BEARD, 'head', bend=V((-x * 0.9, 0.38, -0.5)), bendk=0.75, sides=7, rings=8, flat=0.75, g0=0.0, g1=1.0,
             twist=R.uniform(-0.5, 0.5), profile=lambda t: (1 - t ** 2.2) * (0.85 + 0.25 * math.sin(t * 9)))
if LOST:       # stubby feelers round the chin
    for i in range(7):
        u = (i - 3) / 3; K.tongue(hair, hp_(0.09 * u, -0.24 + 0.05 * abs(u), -0.24), V((0.5 * u, -0.25, -1)), 0.19 - 0.04 * abs(u) + R.uniform(-0.02, 0.02), 0.03, BEARD, 'head', bend=V((0, -0.6, -0.4)), bendk=0.9, sides=6, rings=6)
else:
    LB = 0.62 if SEA else 0.42
    for i in range(9):
        u = (i - 4) / 4; lock(0.155 * u, -0.12 - 0.02 * (1 - abs(u)), LB * (1 - 0.42 * abs(u)) + R.uniform(-0.03, 0.03), 0.052, 1.0)
    for i in range(6):
        u = (i - 2.5) / 2.5; lock(0.12 * u, -0.145, LB * (0.86 - 0.3 * abs(u)), 0.05, 0.8, 0.22)
    for s in (1, -1):         # the moustache
        K.tongue(hair, hp_(0.02 * s, -0.225, -0.105), V((s, -0.25, -0.35)), 0.24 * hs, 0.036 * hs, BEARD, 'head', bend=V((0.1 * s, 0.1, -1)), bendk=1.5, sides=7, rings=7, g0=0, g1=0.8)
        for k in range(3):    # the sides, up to the ears
            lock(0.165 * s, -0.03 - 0.045 * k, 0.2 + 0.05 * k, 0.04, 1.6)

def ring(part, c, axis, r0, h, th, pid, bone, sides=18, bulge=0.0, wob=None):
    """A band round a limb: h along it, th thick, open ends."""
    a = axis.normalized()
    K.lathe(part, c - a * h / 2, a, [(0, r0), (0, r0 + th), (h * 0.5, r0 + th + bulge), (h, r0 + th), (h, r0)], pid, bone, sides=sides, wob=wob)
def around(bone, t):    # a limb's middle and radius there
    a, b = bh(bone), bt(bone); c = a.lerp(b, t); d = (b - a).normalized(); u, w = K.frame(d); rs = []
    for k in range(8):
        q = u * math.cos(k * math.pi / 4) + w * math.sin(k * math.pi / 4)
        loc, _ = K.hit(btree, c + q * 0.6, -q)
        if loc: rs.append((loc - c).length)
    return c, d, sorted(rs)[len(rs) // 2 + 1] if rs else 0.15
# The belt, laid round the hips.
def waist(z, off, h, th, pid, bone='hips', n=28):
    verts, faces = [], []
    for k in range(n):
        a = 2 * math.pi * k / n; q = V((math.sin(a), -math.cos(a), 0))
        loc, _ = K.hit(wtree, V((0, 0, z)) + q * 0.6, -q); r = ((loc - V((0, 0, z))).length if loc else 0.28) + off
        for dz, dr in ((-h / 2, 0), (-h / 2, th), (h / 2, th), (h / 2, 0)): verts.append(V((0, 0, z + dz)) + q * (r + dr))
    for k in range(n):
        for j in range(4):
            a, b = k * 4 + j, k * 4 + (j + 1) % 4; c, d = ((k + 1) % n) * 4 + (j + 1) % 4, ((k + 1) % n) * 4 + j
            faces.append((a, b, c, d))
    bits.add(verts, faces, pid, 0.5, bone)
WZ = HP.z + 0.1
front = lambda z: K.hit(wtree, V((0, -2, z)), V((0, 1, 0)))[0]
M = rig.matrix_world @ rig.data.bones['handslot.r'].matrix_local
hl = lambda x, y, z: M @ V((x, y, z))
def box(c0, c1, pid, g=0.5, bev=0.03):
    """A bevelled block in the hand slot's frame (+Y up the haft)."""
    (x0, y0, z0), (x1, y1, z1) = c0, c1; vs, fs = [], []
    rows = [(x0, bev), (x0 + bev, 0), (x1 - bev, 0), (x1, bev)]
    for x, b in rows:
        for y, z in ((y0 + b + bev, z0 + b), (y1 - b - bev, z0 + b), (y1 - b, z0 + b + bev), (y1 - b, z1 - b - bev), (y1 - b - bev, z1 - b), (y0 + b + bev, z1 - b), (y0 + b, z1 - b - bev), (y0 + b, z0 + b + bev)): vs.append(hl(x, y, z))
    for i in range(3):
        for k in range(8): fs.append((i * 8 + k, i * 8 + (k + 1) % 8, (i + 1) * 8 + (k + 1) % 8, (i + 1) * 8 + k))
    fs += [tuple(range(8))[::-1], tuple(range(24, 32))]
    bits.add(vs, fs, pid, g, 'hand.r')
def haft(y0, y1, r, pid):
    n = 8; vs, fs = [], []
    for j in range(5):
        y = y0 + (y1 - y0) * j / 4
        for k in range(n): a = 2 * math.pi * k / n; vs.append(hl(math.cos(a) * r, y, math.sin(a) * r))
    for j in range(4):
        for k in range(n): fs.append((j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k))
    fs += [tuple(range(n))[::-1], tuple(range(4 * n, 5 * n))]
    bits.add(vs, fs, pid, 0.5, 'hand.r')

if LOST:
    # A leather loincloth on a cord, bandaged forearms and shins, a hood with one horn, a shoulder pad, a bone charm, a club.
    waist(WZ, -0.005, 0.07, 0.03, CORD)
    f = front(WZ); bk = K.hit(wtree, V((0, 2, WZ)), V((0, -1, 0)))[0]
    for c, yy in ((f, -1), (bk, 1)):
        vs, fs, gs = [], [], []; nu, nv = 9, 6                       # a hide flap, ragged at the foot
        for under in (0, 1):
            for j in range(nv):
                for i in range(nu):
                    u = i / (nu - 1) * 2 - 1; t = j / (nv - 1); L = 0.36 - 0.1 * u * u - 0.045 * (i % 2)
                    vs.append(c + V((u * 0.19 * (1 - 0.15 * t), yy * (0.02 + 0.07 * t - 0.022 * under - 0.045 * u * u + 0.012 * math.sin(u * 7)), 0.02 - L * t))); gs.append(1 - t)
        o = nu * nv
        for j in range(nv - 1):
            for i in range(nu - 1): k = j * nu + i; q = (k, k + 1, k + nu + 1, k + nu); fs += [q, tuple(o + z for z in reversed(q))]
        ed = [i for i in range(nu)] + [j * nu + nu - 1 for j in range(1, nv)] + [(nv - 1) * nu + i for i in range(nu - 2, -1, -1)] + [j * nu for j in range(nv - 2, 0, -1)]
        for a, b in zip(ed, ed[1:] + ed[:1]): fs.append((a, b, o + b, o + a))
        bits.add(vs, fs, SASH, gs, 'hips')
    K.ellipsoid(bits, f + V((0.27, 0.16, -0.06)), (0.085, 0.07, 0.095), SHELL, 'hips', seg=10, rings=7, g=0.4)
    for s in (1, -1):
        x = side(s)
        for t in (0.12, 0.3, 0.48, 0.66, 0.84):
            c, d, r = around(f'lowerarm.{x}', t); ring(bits, c, (d + V((0, 0.12 if int(t * 100) % 4 else -0.15, 0))).normalized(), r - 0.012, 0.085, 0.024, CARVED, f'lowerarm.{x}', sides=14, bulge=0.008)
    vs, fs, gs = [], [], []; nu, nv = 18, 9           # the hood: a shell drawn off the skull, open at the face, down over the nape
    htop = hp_(0, 0.03, 0.02)
    for j in range(nv):
        for i in range(nu + 1):
            e = 1.5 - 2.3 * j / (nv - 1); gape = 2.55 if e > 0.55 else 2.2; a = -gape + 2 * gape * i / nu
            q = V((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))).normalized()
            loc, _ = K.hit(htree, htop + q * 0.7, -q); rr = (loc - htop).length if loc else 0.2
            vs.append(htop + q * (max(rr, 0.17) + 0.03 + 0.018 * (abs(a) > 1.95) + 0.05 * max(0, j - 5) / 3)); gs.append(0.2 + 0.7 * (j / nv))
    for j in range(nv - 1):
        for i in range(nu): k = j * (nu + 1) + i; fs.append((k, k + 1, k + nu + 2, k + nu + 1))
    fs.append(tuple(range(nu, -1, -1)))
    n0 = len(vs); vs += [htop + (v - htop) * 0.9 for v in vs]; gs += [0.0] * n0; fs += [tuple(n0 + k for k in reversed(q)) for q in fs]
    rim = [j * (nu + 1) for j in range(nv)], [j * (nu + 1) + nu for j in range(nv)], [(nv - 1) * (nu + 1) + i for i in range(nu + 1)]
    for e in rim:
        for a, b in zip(e, e[1:]): fs.append((a, b, n0 + b, n0 + a))
    bits.add(vs, fs, SHELL, gs, 'head')
    K.tongue(bits, hp_(0.13, 0.05, 0.13), V((1, 0.25, 0.15)), 0.36, 0.055, NAIL, 'head', bend=V((0.1, 0.5, 1)), bendk=1.6, sides=8, rings=8)      # one swept horn, the other a stump
    K.tongue(bits, hp_(-0.13, 0.05, 0.13), V((-1, 0.2, 0.2)), 0.1, 0.055, NAIL, 'head', sides=8, rings=4, profile=lambda t: 1 - 0.35 * t)
    ua = bh('upperarm.l')
    K.ellipsoid(bits, ua + V((0.07, 0.0, 0.13)), (0.23, 0.22, 0.15), SHELL, 'upperarm.l', seg=14, rings=8, g=0.6)
    K.ellipsoid(bits, ua + V((0.12, 0.0, 0.045)), (0.24, 0.225, 0.13), SHELL, 'upperarm.l', seg=14, rings=8, g=0.3)
    c = K.hit(btree, V((0, -2, CH.z - 0.06)), V((0, 1, 0)))[0]       # the charm: a little horned skull on a cord
    K.ellipsoid(bits, c + V((0, -0.03, 0)), (0.08, 0.045, 0.07), METAL, 'chest', seg=10, rings=7, g=0.9); K.ellipsoid(bits, c + V((0, -0.04, -0.07)), (0.045, 0.035, 0.05), METAL, 'chest', seg=8, rings=5, g=0.7)
    for s in (1, -1):
        K.tongue(bits, c + V((0.045 * s, -0.03, 0.02)), V((s, 0, 0.3)), 0.1, 0.028, METAL, 'chest', bend=V((0, 0, 1)), bendk=1.0, sides=6, rings=4)
        e = K.hit(btree, V((0.2 * s, -2, HD.z - 0.02)), V((0, 1, 0)))[0] or HD + V((0.2 * s, -0.15, 0)); p = c + V((0.04 * s, -0.012, 0.03)); K.tongue(bits, p, e - p, (e - p).length, 0.014, CORD, 'chest', sides=5, rings=4, profile=lambda t: 1)
    haft(-0.2, 0.3, 0.034, WOOD); n = 9; vs, fs = [], []                 # a club, thick and knotted, bound at the grip
    prof = ((0.28, 0.036), (0.42, 0.06), (0.6, 0.088), (0.78, 0.105), (0.9, 0.095), (0.97, 0.05))
    for j, (y, rr) in enumerate(prof):
        for k in range(n): a = 2 * math.pi * k / n; w = rr * (1 + 0.12 * math.sin(3 * a + j * 1.3)); vs.append(hl(math.cos(a) * w, y, math.sin(a) * w))
    for j in range(len(prof) - 1):
        for k in range(n): fs.append((j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k))
    fs += [tuple(range(n))[::-1], tuple(range((len(prof) - 1) * n, len(prof) * n))]; bits.add(vs, fs, WOOD, 0.5, 'hand.r')
    for y, a in ((0.55, 0.4), (0.7, 2.2), (0.82, 3.9), (0.66, 5.2)): b = hl(math.cos(a) * 0.07, y, math.sin(a) * 0.07); K.tongue(bits, b, hl(math.cos(a), y, math.sin(a)) - hl(0, y, 0), 0.12, 0.028, METAL, 'hand.r', sides=6, rings=4)
elif not SEA:
    # Carved trunks: a band at the waist and one round each thigh; the oval boss of the belt; gems.
    waist(WZ, -0.012, 0.13, 0.04, CARVED)
    f = front(WZ)
    K.ellipsoid(bits, f + V((0, -0.035, 0)), (0.085, 0.035, 0.085), CARVED, 'hips', seg=14, rings=8, g=0.9)
    K.ellipsoid(bits, f + V((0, -0.062, 0)), (0.045, 0.02, 0.045), GEM, 'hips', seg=10, rings=6, g=1.0)
    for s in (1, -1):
        x = side(s)
        for t, h in ((0.32, 0.09), (0.86, 0.09)):
            c, d, r = around(f'lowerarm.{x}', t); ring(bits, c, d, r - 0.012, h, 0.035, CARVED, f'lowerarm.{x}', bulge=0.012)
        c, d, r = around(f'lowerarm.{x}', 0.6)
        ring(bits, c, d, r - 0.02, 0.16, 0.025, CARVED, f'lowerarm.{x}')
        K.ellipsoid(bits, c + V((0, -0.35, 0.9)).normalized() * (r + 0.015), (0.05, 0.035, 0.05), GEM, f'lowerarm.{x}', seg=10, rings=6, g=1.0)
    loc, _ = K.hit(htree, hp_(0, -2, 0.115), V((0, 1, 0)))
    K.ellipsoid(bits, loc, (0.036, 0.024, 0.045), GEM, 'head', seg=8, rings=6, g=1.0)
    haft(-0.32, 0.86, 0.036, WOOD); box((-0.3, 0.66, -0.15), (0.3, 0.98, 0.15), METAL, 0.8, 0.05)
    for y in (0.72, 0.92):        # (green cord round the head)
        box((-0.05, y - 0.03, -0.165), (0.05, y + 0.03, 0.165), CORD, 0.5, 0.012)
    box((-0.045, 0.62, -0.17), (0.045, 1.02, 0.17), CORD, 0.5, 0.015)
else:
    waist(WZ + 0.015, -0.005, 0.17, 0.045, SASH); waist(WZ + 0.02, 0.03, 0.05, 0.025, CORD)
    f = front(WZ)
    K.lathe(bits, f + V((0, -0.115, 0.02)), V((0, 1, 0)), [(0, 0.055), (0, 0.095), (0.04, 0.095), (0.04, 0.055), (0, 0.055)], METAL, 'hips', sides=14)
    for k in range(16):           # the sash's hanging folds and the weed over them
        a = 2 * math.pi * (k + 0.5) / 16; q = V((math.sin(a), -math.cos(a), 0)); weed = k % 2
        loc, _ = K.hit(wtree, V((0, 0, WZ - 0.03)) + q * 0.6, -q)
        if loc: K.tongue(bits, loc + q * (0.02 + 0.02 * weed) + V((0, 0, 0.02)), V((q.x * 0.35, q.y * 0.35, -1)), R.uniform(0.26, 0.4) if weed else R.uniform(0.2, 0.27), 0.05 if weed else 0.115,
                         WEED if weed else SASH, 'hips', bend=V((0, 0, -1)), bendk=0.4, sides=6, rings=5, flat=0.4 if weed else 0.22, profile=(lambda t: 1 - t ** 3) if weed else (lambda t: 1 - 0.35 * t))
    for s in (1, -1):
        x = side(s)
        for t in (0.2, 0.42, 0.64, 0.86):       # kelp cord wound up the forearms
            c, d, r = around(f'lowerarm.{x}', t); d2 = (d + V((0, 0.35 if int(t * 10) % 4 else -0.35, 0))).normalized()
            ring(bits, c, d2, r - 0.008, 0.035, 0.022, CORD, f'lowerarm.{x}', sides=14)
        ua = bh(f'upperarm.{x}')                # three scallop shells over each shoulder
        for ox, oy, oz, tx, sz in ((0.0, -0.02, 0.2, 0.15, 1.0), (0.12, -0.05, 0.13, 0.65, 0.92), (0.03, 0.14, 0.13, 0.2, 0.9)):
            c = ua + V((ox * s, oy, oz)); up = V((math.sin(tx) * s, -0.12 if oy < 0.1 else 0.8, math.cos(tx))).normalized()
            hinge = (V((-s, 0.1, 0.35)) - up * V((-s, 0.1, 0.35)).dot(up)).normalized(); wd = up.cross(hinge)
            vs, fs, gs = [], [], []; nu, nr = 15, 5; rad_ = 0.27 * sz
            for under in (0, 1):
                for j in range(nr):
                    for i in range(nu):
                        a = (i / (nu - 1) - 0.5) * 2.5; rib = 0.5 + 0.5 * math.cos(a * 2 * math.pi / 2.5 * 7); q = (j + 0.25) / (nr - 0.75)
                        rr = rad_ * q * (1 + 0.07 * rib * q); dome = 0.1 * sz * math.sin(min(1, q) * 2.4) + 0.016 * rib * q
                        vs.append(c + hinge * (0.13 * sz) - hinge * math.cos(a) * rr + wd * math.sin(a) * rr + up * (dome - 0.022 * under)); gs.append(rib * 0.35 + q * 0.65)
            for under in (0, 1):
                o = under * nu * nr
                for j in range(nr - 1):
                    for i in range(nu - 1):
                        a = o + j * nu + i; fs.append((a, a + 1, a + nu + 1, a + nu))
            o = nu * nr
            for i in range(nu - 1): fs.append(((nr - 1) * nu + i, (nr - 1) * nu + i + 1, o + (nr - 1) * nu + i + 1, o + (nr - 1) * nu + i))
            for j in range(nr - 1):
                for i in (0, nu - 1): fs.append((j * nu + i, (j + 1) * nu + i, o + (j + 1) * nu + i, o + j * nu + i))
            bits.add(vs, fs, SHELL, gs, f'upperarm.{x}')
        for k in range(3):                      # weed hanging from the shells and the knees
            K.tongue(bits, ua + V(((0.05 + 0.07 * k) * s, -0.16, 0.12)), V((0.1 * s, -0.3, -1)), 0.24 + 0.05 * k, 0.03, WEED, f'upperarm.{x}', bend=V((0, 0.4, -1)), bendk=0.5, sides=5, rings=5, flat=0.5)
    haft(-0.36, 0.86, 0.045, WOOD); box((-0.32, 0.64, -0.17), (0.32, 1.0, 0.17), METAL, 0.45, 0.045)
    for xx in (-0.27, 0.0, 0.27): box((xx - 0.035, 0.625, -0.185), (xx + 0.035, 1.015, 0.185), METAL, 0.95, 0.014)
for s in (1, -1):        # toenails
    fa = bh(f'foot.{side(s)}')
    if LOST:
        for t in (1, -1): K.ellipsoid(bits, V((fa.x + 0.095 * t, fa.y - 0.31, 0.055)), (0.078, 0.11, 0.058), NAIL, f'foot.{side(s)}', seg=10, rings=6, g=0.4)
    if SEA:
        for k in range(4): K.ellipsoid(bits, V((fa.x + (k - 1.5) * 0.062, fa.y - 0.292 + 0.012 * abs(k - 1), 0.055)), (0.024, 0.022, 0.016), NAIL, f'foot.{side(s)}', seg=6, rings=4, g=0.8)
bits, hair = bits.build(), hair.build()
parts = [body] + legs + [head, hair, bits]
print('TRIS', {o.name: K.tris(o) for o in parts}, sum(K.tris(o) for o in parts))

# ---- Paint ----
C = dict(skin=rgb(110, 114, 118), light=rgb(168, 172, 170), dark=rgb(66, 68, 72), deep=rgb(50, 46, 46), beard=rgb(150, 66, 30), beard_l=rgb(226, 128, 62), beard_d=rgb(74, 26, 14),
         carved=rgb(122, 104, 84), wood=rgb(120, 78, 44), metal=rgb(232, 230, 214), metal_d=rgb(150, 150, 136), cord=rgb(74, 142, 58), gem=rgb(70, 160, 250), eye=rgb(150, 220, 255)) if not SEA else \
    dict(skin=rgb(46, 150, 156), light=rgb(128, 226, 206), dark=rgb(20, 78, 104), deep=rgb(12, 44, 70), beard=rgb(56, 126, 34), beard_l=rgb(140, 206, 62), beard_d=rgb(20, 58, 24),
         carved=rgb(0, 0, 0), wood=rgb(96, 60, 40), metal=rgb(206, 134, 84), metal_d=rgb(104, 58, 44), cord=rgb(158, 126, 60), gem=rgb(0, 0, 0), eye=rgb(250, 236, 150))

if LOST: C = dict(skin=rgb(112, 94, 134), light=rgb(164, 144, 178), dark=rgb(68, 50, 94), deep=rgb(48, 34, 66), beard=rgb(134, 110, 150), beard_l=rgb(196, 176, 200), beard_d=rgb(74, 52, 92),
                  carved=rgb(166, 132, 92), wood=rgb(112, 80, 50), metal=rgb(236, 224, 190), metal_d=rgb(150, 128, 92), cord=rgb(92, 58, 36), gem=rgb(0, 0, 0), eye=rgb(255, 238, 130))

def cells(pos, scale, seed):
    """Distance to the nearest border of a 3D Voronoi's cells (cracks in stone, the edges of scales)."""
    P = pos * scale; ip = np.floor(P).astype(np.int32); lat = np.random.default_rng(seed).random((16, 16, 16, 3)).astype(np.float32)
    f1 = np.full(P.shape[:2], 9.0, np.float32); f2 = f1.copy()
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for dz in (-1, 0, 1):
                c = ip + np.array([dx, dy, dz], np.int32)
                d = np.sqrt(((c + lat[c[..., 0] % 16, c[..., 1] % 16, c[..., 2] % 16] - P) ** 2).sum(-1))
                f2 = np.where(d < f1, f1, np.minimum(f2, d)); f1 = np.minimum(f1, d)
    return ((f2 - f1) / scale)[..., None]

def paint(P):
    pid, g, pos, nrm, ao = P['pid'], P['grad'][..., None], P['pos'], P['nrm'], P['ao'][..., None]
    x, y, z = pos[..., 0:1], pos[..., 1:2], pos[..., 2:3]; ax = np.abs(x); up = nrm[..., 2:3]
    n1, n2 = fbm(pos, 3.0, 3, 3)[..., None], fbm(pos, 9.0, 3, 4)[..., None]
    occ = 0.4 + 0.6 * ss(0.15, 0.95, ao)
    base = mix(C['skin'], C['light'], np.clip(up, 0, 1) * 0.5 + (n1 - 0.5) * 0.5)
    base = mix(base, C['dark'], np.clip(-up, 0, 1) * 0.5 + ss(0.55, 0.8, n2) * 0.25)
    if SEA:
        e = cells(pos, 13.0, 5); scaly = ss(0.42, 0.62, n1 + 0.12 * (ax > 0.5))
        base = mix(base, C['dark'], ss(0.012, 0.003, e) * scaly * 0.55); base = mix(base, C['light'], ss(0.02, 0.035, e) * scaly * 0.35)
        base = mix(base, C['light'], ss(-0.1, -0.24, y) * ss(HP.z, CH.z, z) * ss(0.3, 0.1, ax) * 0.35)      # a paler chest and belly
        base = mix(base, C['dark'], ss(0.75, 0.95, ax) * 0.35)                                             # hands and feet deeper blue
        base = mix(base, C['dark'], ss(0.35, 0.05, z) * 0.35)
        base = mix(base, C['beard'], ss(0.6, 0.68, fbm(pos * np.array([1, 1, 0.35], np.float32), 7.0, 2, 8)[..., None]) * ss(0.2, 0.7, up + 0.3) * 0.55)   # weed grown on him
    elif LOST:
        base = mix(base, C['light'], ss(-0.08, -0.3, y) * ss(HP.z - 0.05, SP.z, z) * ss(0.32, 0.08, ax) * 0.45)      # a pale belly, dark blotches over the back
        base = mix(base, C['dark'], ss(0.5, 0.62, n1) * ss(-0.05, 0.15, y) * 0.5); base = mix(base, C['light'], ss(0.3, 0.05, z) * 0.5)
    else:
        e = cells(pos + (fbm(pos, 6.0, 2, 2)[..., None] - 0.5) * 0.12, 3.0, 7); some = ss(0.45, 0.55, n1)
        base = mix(base, C['deep'], ss(0.006, 0.001, e) * some * 0.75); base = mix(base, C['light'], ss(0.006, 0.011, e) * ss(0.02, 0.012, e) * some * 0.45)
        speck = fbm(pos, 40.0, 1, 6)[..., None]; base = mix(base, C['dark'], ss(0.72, 0.85, speck) * 0.35)
    # The muscles, painted: the chest's lower edge and middle, the belly's rows, the shoulder's and the arm's lines.
    line = lambda d, w: np.exp(-(d / w) ** 2)
    zz = z - CH.z; fr = ss(0.02, -0.06, y - CH.y) * (pid == BODY)[..., None]
    pec = line(zz + 0.03 - 0.9 * np.clip(ax - 0.13, 0, 1) ** 1.6 - 0.05 * np.clip(0.06 - ax, 0, 1), 0.022) * ss(0.36, 0.3, ax)
    mid_ = line(x, 0.014) * ss(0.24, 0.16, zz) * ss(HP.z + 0.16 - CH.z, HP.z + 0.24 - CH.z, zz)
    rows = sum(line(zz - k, 0.014) for k in (-0.13, -0.225, -0.32)) * ss(0.14, 0.11, ax)
    edge = line(ax - 0.145, 0.016) * ss(-0.05, -0.09, zz) * ss(-0.4, -0.33, zz)
    delt = line(ax - 0.5 + 0.35 * np.abs(z - bh('upperarm.l').z), 0.016) * ss(-0.2, 0.2, up + 0.3)
    mus = np.clip(np.maximum.reduce([pec, mid_, rows, edge]) * fr + delt * (pid == BODY)[..., None], 0, 1)
    if LOST: mus = mus * ss(-0.08, -0.05, zz) * 0.6
    base = mix(base, C['dark'], mus * 0.62)
    base = mix(base, C['light'], fr * line(zz - 0.075, 0.06) * line(ax - 0.17, 0.1) * 0.45)
    base = mix(base, C['deep'], (1 - ss(0.2, 0.75, ao)) * 0.6) * occ
    head_c = mix(base, C['light'], ss(0.2, 0.9, -nrm[..., 1:2]) * 0.18)
    hz = (z - HC.z) / hs; hx = ax / hs
    head_c = mix(head_c, C['deep'], np.exp(-(((hx - 0.075) / 0.055) ** 2 + ((hz + 0.012) / 0.03) ** 2)) * ss(-0.02, -0.12, y - HC.y) * 0.8)        # dark sockets
    browline = np.exp(-((hz - 0.052 - 0.22 * (hx - 0.05)) / 0.013) ** 2) * ss(0.012, 0.03, hx) * ss(0.15, 0.125, hx) * ss(-0.05, -0.12, y - HC.y)
    if not LOST: head_c = mix(head_c, C['beard_d'], browline * 0.95)
    else: head_c = mix(head_c, C['deep'], (0.5 + 0.5 * np.cos((hz + 0.018) / 0.066 * 2 * np.pi)) ** 5 * ss(0.0, -0.03, hz) * ss(0.075, 0.045, hx) * ss(-0.1, -0.16, y - HC.y) * 0.4)     # the muzzle's rolls
    strand = 0.5 + 0.5 * np.sin(fbm(pos * np.array([1, 1, 0.12], np.float32), 16.0, 2, 9)[..., None] * 34)
    beard = mix(C['beard_d'], C['beard'], ss(0.1, 0.7, ao) * 0.7 + 0.3 * strand); beard = mix(beard, C['beard_l'], strand * ss(0.1, 0.9, 1 - np.abs(g - 0.45)) * 0.5 * ss(0.3, 0.8, ao))
    grain = 0.5 + 0.5 * np.sin(n2 * 40)
    stone = lambda c: mix(c * 0.55, c, ss(0.15, 0.8, ao)) * (0.85 + 0.25 * np.clip(up, 0, 1))
    metal = mix(C['metal_d'], C['metal'], g * 0.6 + ss(-0.4, 0.8, up) * 0.4) * (0.8 + 0.35 * n1) * (0.55 + 0.45 * ss(0.1, 0.8, ao))
    if not SEA: metal = mix(metal, C['metal_d'] * 0.7, ss(0.62, 0.75, n2) * 0.5)
    carve = 0.5 + 0.5 * np.sign(np.sin(np.arctan2(x, -y) * 14) * np.sin(z * 120))
    carved = stone(C['carved']) * (0.82 + 0.25 * carve)
    shell = mix(rgb(84, 36, 46), rgb(206, 116, 98), ss(0.1, 0.9, g)); shell = mix(shell, rgb(246, 206, 176), ss(0.8, 1.0, g) * 0.7) * (0.6 + 0.4 * ss(0.1, 0.8, ao))
    if LOST: shell = mix(rgb(58, 34, 22), rgb(148, 98, 62), g * 0.6 + 0.4 * n1) * (0.55 + 0.45 * ss(0.1, 0.8, ao)); carved = mix(rgb(96, 66, 42), rgb(196, 160, 112), ss(0.2, 0.9, ao) * 0.7 + 0.3 * n1)
    sash = mix(rgb(122, 78, 18) if not LOST else rgb(74, 40, 24), rgb(226, 168, 54) if not LOST else rgb(150, 92, 58), ss(0.1, 0.8, ao) * 0.7 + 0.3 * n1); weed = mix(C['beard_d'], C['beard_l'], 0.25 + 0.6 * g) * occ
    col = base
    for k, c in ((HEAD, head_c), (BEARD, beard), (CARVED, carved), (WOOD, mix(C['wood'] * 0.6, C['wood'] * 1.25, grain) * occ), (METAL, metal), (CORD, stone(C['cord']) * (0.8 + 0.4 * grain)),
                 (SHELL, shell), (SASH, sash), (WEED, weed), (NAIL, (rgb(214, 226, 190) if not LOST else mix(rgb(70, 48, 40), rgb(214, 190, 150), ss(0.1, 0.9, g))) * occ), (GEM, mix(C['gem'] * 0.6, C['gem'] * 1.4, ss(-0.2, 0.9, up))), (EYE, C['eye'] * np.ones_like(base))):
        col = np.where((pid == k)[..., None], c, col)
    return col

K.save_tex(paint(K.bake(parts)), f'{OUT}/{FORM}_texture.png')
K.materials(FORM, parts, f'{OUT}/{FORM}_texture.png', {'': ([i for i in range(1, 16) if i not in (EYE, GEM)], 0, None), '_glow': ([EYE, GEM], 0.6, None)})
K.strip_attrs(parts)
K.export([K.join(parts, FORM.capitalize())], FORM)
