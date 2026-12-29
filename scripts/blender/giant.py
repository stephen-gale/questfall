# The mountain giant, built in Blender, headless, on KayKit's Barbarian rig (scripts/blender/elemkit.py does the rig,
# the part builders, the bake and the export), so it plays the Adventurers' own clips.
#
# Classic's mountain giants (Feralas's Cliff Giants and Land Walkers, Azshara's Cliff Thunderers, Desolace and the
# Badlands' sandstone giants): a hulking, hunched body of stone, the head sunk low between a great hump of shoulders,
# a long stone face whose beard runs in ridges down the chest, long arms ending in huge blocky fists, short thick
# legs on broad three-toed feet, moss growing over the shoulders and back, in a V down the chest and belly and in
# patches on the forearms, thighs and shins, tufts of grass standing up off the shoulders. (Reference brief:
# mobs/giant/reference-brief.md on the models branch.)
#
# Smooth, not boulders: the body is metaballs round the bones (one family for the torso and arms, one per leg), voxel
# remeshed, smoothed and decimated, skinned by distance; the face is a sculpted sheet (brow, deep eye sockets, nose,
# mouth and the beard's ridges as displacement), subdivided smooth, rigid on the head. The slabs of stone are
# painted: plates outlined by dark cracks, lit on top, over a smooth surface.
#
# Two coats from one mesh: 'grey' (light grey stone, bright yellow-green moss, as Feralas's Cliff Giants: Steve's pick,
# 2026-12-15, the game's) and 'canyon' (red sandstone, teal moss, the first coat: a spare atlas giant_canyon_texture.png).
#
#   python scripts/blender/giant.py <KayKit Adventurers dir> <out dir> [baelgar]
# (baelgar: Bael'Gar and Magmus, who are the same giant in WoW: molten rock cracked black all over, a shaggy grey hide with a pale
# ruff over his shoulders in the moss's place)
#   python scripts/blender/giant.py <KayKit Adventurers dir> <out dir> runegiant
# (runegiant: Grizzly Hills' Runed Giants and Howling Fjord's Stone Giants (2026-12-29): brown stone cut in pointed plates, chevrons down the belly,
# two dead roots curling down over his face, bushes on his hump and fir trees growing out of his back)
# writes <out>/giant.glb, giant.blend, giant_texture.png and giant_canyon_texture.png.
import bpy, math, sys, os, random
import numpy as np
from mathutils import Vector, Quaternion, Matrix, noise
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from elemkit import V, Part, BODY, EYE, rgb, mix, ss, fbm

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT = args[0], args[1]; LAVA = args[-1] == 'baelgar'; FIR = args[-1] == 'runegiant'

MOSS, FACE, GRASS, NAIL = 13, 14, 15, 9; PLATE, ROOT, NEEDLE, BARK = 6, 7, 10, 11   # (part ids: 9 = CLAW's slot, reused for the toenails and knuckles)

rig = K.load(KK, OUT, 'Giant_Rig')

# ---- The hunch: spine and chest bent forward, the head tipped back up, made the rest pose (so every clip plays
# hunched). No meshes yet, so only the bones move.
def bend(name, deg):
    pb = rig.pose.bones[name]
    pb.rotation_quaternion = Quaternion(V((1, 0, 0)), math.radians(deg))
rig.data.pose_position = 'POSE'
bend('spine', 0); bpy.context.view_layer.update()
# (which way local X tips the bone: check on the spine, flip if its tail went backwards)
rig.pose.bones['spine'].rotation_quaternion = Quaternion(V((1, 0, 0)), math.radians(10)); bpy.context.view_layer.update()
SGN = 1 if (rig.matrix_world @ rig.pose.bones['spine'].tail).y < 0 else -1
bend('spine', 12 * SGN); bend('chest', 16 * SGN); bend('head', -30 * SGN)
bpy.context.view_layer.update()
bpy.context.view_layer.objects.active = rig; rig.select_set(True)
bpy.ops.object.mode_set(mode='POSE'); bpy.ops.pose.select_all(action='SELECT')
bpy.ops.pose.armature_apply(selected=False)
bpy.ops.object.mode_set(mode='OBJECT')
for pb in rig.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
rig.data.pose_position = 'REST'
bpy.context.view_layer.update()


def bh(n): return rig.matrix_world @ rig.data.bones[n].head_local
def bt(n): return rig.matrix_world @ rig.data.bones[n].tail_local


for n in ('hips', 'spine', 'chest', 'head', 'upperarm.l', 'lowerarm.l', 'hand.l', 'upperleg.l', 'lowerleg.l', 'foot.l'):
    print('BONE', n, tuple(round(x, 3) for x in bh(n)), tuple(round(x, 3) for x in bt(n)))

TORSO = ['hips', 'spine', 'chest', 'head', 'upperarm.l', 'lowerarm.l', 'hand.l', 'upperarm.r', 'lowerarm.r', 'hand.r']
T0 = {'upperarm.l': 0.3, 'upperarm.r': 0.3}
B = K.blob
CH = bh('chest'); CT = bt('chest'); SP = bh('spine'); HP = bh('hips'); HD = bh('head'); HT = bt('head')

# ---- The torso and arms: one smooth mass ------------------------------------------------------------------------
mb, mbo = K.family('giant_body', 0.022)
fwd = (CT - CH).normalized()          # (the chest's lean)
B(mb, CH.lerp(CT, 0.45) + V((0, 0.02, 0)), 0.36, 1.5, 0.95, 1.0)          # the chest, barrel-broad
B(mb, CH.lerp(CT, 0.85) + V((0, 0.12, 0.04)), 0.26, 1.7, 1.0, 0.75)        # the hump behind and above the head
B(mb, SP.lerp(CH, 0.5) + V((0, 0.0, 0)), 0.3, 1.25, 0.95, 1.0)            # the belly
if FIR:      # (his hump stands higher than his head, with the wood on it)
    B(mb, CT + V((0, 0.2, 0.12)), 0.27, 1.6, 0.95, 0.85); B(mb, SP.lerp(CH, 0.7), 0.32, 1.35, 0.95, 1.0)
B(mb, HP + V((0, 0.0, 0.08)), 0.26, 1.2, 0.95, 0.85)                      # the hips
B(mb, CH.lerp(CT, 0.55) + V((0, -0.2, -0.04)), 0.2, 1.6, 0.6, 0.9)        # the pecs, forward
B(mb, HD.lerp(HT, 0.45) + V((0, 0.02, 0)), 0.15, 1.1, 1.0, 1.1)            # the head's mass behind the face
for s in (1, -1):
    side = 'l' if s > 0 else 'r'
    ua, ue = bh(f'upperarm.{side}'), bt(f'upperarm.{side}')
    la, le = bh(f'lowerarm.{side}'), bt(f'lowerarm.{side}')
    ha, he = bh(f'hand.{side}'), bt(f'hand.{side}')
    B(mb, ua + V((0.02 * s, 0.03, 0.1)), 0.27, 1.0, 1.0, 1.0)              # the shoulder, a great round boulder
    B(mb, CH.lerp(CT, 0.9) + V((0.26 * s, 0.08, 0.06)), 0.2, 1.2, 1.0, 0.85)   # the trapezius, up into the hump
    K.tube(mb, ua.lerp(ue, 0.3), ue, 0.17, 0.15, 5)                         # upper arm
    K.tube(mb, la, le.lerp(la, 0.05), 0.17, 0.21, 6)                        # forearm, thicker toward the wrist
    B(mb, la.lerp(le, 0.7), 0.21, 1.15, 1.05, 1.0)
    # The fist: a huge block, with three thick fingers curled under and a thumb.
    fc = ha.lerp(he, 0.55) + V((0.0, 0, -0.01))
    B(mb, fc, 0.18, 1.25, 1.05, 1.0, stiff=3.0)
    for k, dy in enumerate((-0.11, 0.0, 0.11)):
        root = he + V((-0.02 * s, dy, 0.02))
        K.tube(mb, root, root + V((0.08 * s, dy * 0.15, -0.07)), 0.075, 0.07, 3)
        B(mb, root + V((0.09 * s, dy * 0.1, -0.13)), 0.065, 1.0, 1.0, 1.0)
    B(mb, ha.lerp(he, 0.3) + V((0.03 * s, -0.16, -0.04)), 0.075, 1.1, 1.0, 1.0)   # the thumb
body = K.to_mesh(mbo, 'giant_body', voxel=0.02, ratio=0.09)
K.soft_weights(body, TORSO, t0=T0)
print('BODY tris', K.tris(body))

# ---- The legs: short and thick, each its own mass (so they never weld together), tucked up under the hips -----
legs = []
for s in (1, -1):
    side = 'l' if s > 0 else 'r'
    ula, ule = bh(f'upperleg.{side}'), bt(f'upperleg.{side}')
    lla, lle = bh(f'lowerleg.{side}'), bt(f'lowerleg.{side}')
    fa, fe = bh(f'foot.{side}'), bt(f'foot.{side}')
    lm, lmo = K.family(f'giant_leg.{side}', 0.02)
    B(lm, ula + V((0.03 * s, 0, 0.0)), 0.19, 1.0, 1.0, 1.0)
    K.tube(lm, ula, ule, 0.19, 0.16, 5)                       # the thigh
    B(lm, ule + V((0, -0.04, 0)), 0.15, 1.05, 1.0, 1.0)       # the knee
    K.tube(lm, lla, lle, 0.15, 0.15, 4)                       # the shin
    B(lm, lle + V((0, 0, -0.02)), 0.14, 1.1, 1.1, 0.8)        # the ankle
    # The foot: a broad flat slab, three blunt toes.
    B(lm, V((fa.x, fa.y - 0.06, 0.07)), 0.14, 1.2, 1.5, 0.6)
    for dx in (-0.08, 0.0, 0.08):
        B(lm, V((fa.x + dx * 1.1, fa.y - 0.22, 0.05)), 0.06, 1.0, 1.25, 0.85)
    leg = K.to_mesh(lmo, f'giant_leg.{side}', voxel=0.018, ratio=0.14)
    K.soft_weights(leg, ['hips', f'upperleg.{side}', f'lowerleg.{side}', f'foot.{side}', f'toes.{side}'],
                   t0={f'upperleg.{side}': 0.15})
    legs.append(leg)

# ---- The face: a long stone mask, the brow overhanging deep sockets, a broad nose, a grim mouth, and the beard's
# ridges running down the chest to a point -------------------------------------------------------------------------
tree0 = K.surface([body])
FTOP = HT.z + 0.08                      # (the crown, just above the head bone's tip)
FBOT = SP.lerp(CH, 0.62).z + (0.2 * (FTOP - SP.lerp(CH, 0.62).z) if FIR else 0)              # (the beard's point, down on the chest)
FH = FTOP - FBOT
def face_w(t):   # half-width along the face, t = 0 at the beard's point, 1 at the crown
    if FIR: return 0.17 + 0.095 * ss(0, 0.22, t) - 0.035 * ss(0.6, 0.85, t)      # (no beard: a long jaw, square at the chin)
    if t < 0.59: return 0.035 + 0.215 * (t / 0.59) ** 0.7                  # the beard, tapering to its point
    if t < 0.86: return 0.25 + 0.008 * math.sin((t - 0.59) / 0.27 * math.pi)  # mouth and cheeks, broad
    return 0.25                                                          # the crown band, square
def face_off(u, t):   # how far the surface stands forward of the base sheet (u = -1..1 across)
    z = t; au = abs(u)
    if FIR:      # a stone skull: furrowed brow, small deep eyes, a flat nose, a scowl with blunt teeth up out of it, and a great jaw cut in chevrons
        g_ = lambda c, w: math.exp(-((z - c) / w) ** 2); d = 0.07 * (1 - u * u) ** 0.5 + 0.075 * ss(0.62, 0.36, z) * (1 - 0.35 * u * u)
        d += 0.058 * g_(0.865 + 0.03 * au, 0.03) * (1 - 0.25 * u * u); d += 0.03 * g_(0.925 - 0.03 * au, 0.018) + 0.02 * g_(0.975 - 0.05 * au, 0.014)      # brow and furrows
        for e in (-0.42, 0.42): d -= 0.085 * math.exp(-((u - e) / 0.2) ** 2 - ((z - 0.79) / 0.03) ** 2); d += 0.04 * math.exp(-((u - e * 1.25) / 0.24) ** 2 - ((z - 0.71) / 0.03) ** 2)      # sockets over cheekbones
        d += 0.09 * math.exp(-(u / 0.2) ** 2) * ss(0.6, 0.64, z) * ss(0.84, 0.76, z); d += 0.03 * math.exp(-(u / 0.32) ** 2 - ((z - 0.645) / 0.02) ** 2)
        m = 0.53 - 0.07 * au ** 1.6; mouth = ss(m - 0.045, m - 0.03, z) * ss(m + 0.045, m + 0.03, z) * ss(0.86, 0.76, au); d -= 0.075 * mouth; d += 0.045 * g_(m + 0.062, 0.018) * ss(1, 0.7, au)
        for e, w in ((-0.55, 0.1), (-0.2, 0.085), (0.2, 0.085), (0.55, 0.1)): d += 0.095 * ss(w, w * 0.5, abs(u - e)) * ss(m - 0.06, m - 0.035, z) * ss(m + 0.045, m + 0.01, z)      # teeth
        for c in (0.4, 0.27, 0.14): q = z - c - 0.13 * au; d += 0.045 * ss(-0.1, 0.0, q) * ss(0.055, 0.0, q)      # the jaw's chevrons, each lip over the next
        return d
    d = 0.06 * (1 - u * u) ** 0.5                                            # rounded across
    # The crown: a square band across the top, standing out, fluted with upright grooves, a shadowed groove under it.
    band = ss(0.875, 0.895, z) * (0 if LAVA else 1)
    d += band * (0.07 - 0.028 * (0.5 + 0.5 * math.cos(u * math.pi * 6.5)) ** 2)
    d -= 0.035 * math.exp(-((z - 0.862) / 0.012) ** 2)
    # The brow: heavy, overhanging the sockets.
    d += 0.07 * math.exp(-((z - 0.84) / 0.018) ** 2) * (1 - 0.3 * u * u)
    for e in (-0.42, 0.42):   # eye sockets, deep under the brow
        d -= 0.08 * math.exp(-((u - e) / 0.18) ** 2 - ((z - 0.8) / 0.026) ** 2)
    # The nose: short and broad, a wedge from the brow down.
    d += 0.1 * math.exp(-(u / 0.19) ** 2) * ss(0.715, 0.735, z) * ss(0.84, 0.8, z) * (0.55 + 0.45 * ss(0.83, 0.73, z))
    d += 0.035 * math.exp(-(u / 0.34) ** 2 - ((z - 0.72) / 0.012) ** 2)        # the nostrils' flare
    # The mouth: a wide grimace, set back between thick lips, a grille of upright teeth across it.
    mouth = ss(0.61, 0.625, z) * ss(0.7, 0.685, z) * ss(0.82, 0.7, au)
    d -= 0.06 * mouth
    d += 0.04 * mouth * abs(math.cos(u * math.pi * 4.5)) ** 0.35
    d += 0.04 * math.exp(-((z - 0.705) / 0.012) ** 2) * ss(0.95, 0.6, au)   # the upper lip
    d += 0.045 * math.exp(-((z - 0.603) / 0.013) ** 2) * ss(0.95, 0.6, au)  # the lower lip
    # The beard: big locks running down from the cheeks to the point, a parting down the middle, standing out
    # more toward the point.
    if z < 0.6:
        k = 1 - z / 0.6
        lock = abs(math.cos((u + 0.12 * u * k) * math.pi * 2.5)) ** 0.5
        d += ss(0.6, 0.55, z) * (0.06 * lock + 0.05 * k * (1 - u * u))
        d -= 0.02 * math.exp(-(u / 0.05) ** 2) * ss(0.6, 0.5, z)
    return d
# The base sheet: curved round the head's front, tilted with the chest below the mouth so the beard lies on it.
face = Part('giant_face')
NU, NT = 29, 64
verts = []; gs = []; bones = []; pids = []
for j in range(NT):
    t = j / (NT - 1)
    zt = FBOT + FH * t
    for i in range(NU):
        u = -1 + 2 * i / (NU - 1)
        hw = face_w(t)
        x = u * hw
        # find the body's front at this height and x, then stand off it
        loc, n = K.hit(tree0, V((x * 0.9, -2, zt)), V((0, 1, 0)))
        yb = loc.y if loc else -0.3
        y = yb + 0.02 - face_off(u, t) - 0.04 * (1 - u * u) - (0.03 * ss(0, 0.5, t) + 0.05 * ss(0.5, 0.62, t))
        rnd = ss(0.8, 1.0, t) if LAVA or FIR else 0; verts.append(V((x * (1 - 0.3 * rnd), y + 0.1 * rnd * rnd, zt - 0.13 * rnd * abs(u) ** 2.5 + 0.05 * rnd))); gs.append(t)      # (his crown is domed)
        bones.append('head' if t > 0.45 else 'chest')
        pids.append(FACE)
faces = []
for j in range(NT - 1):
    for i in range(NU - 1):
        a = j * NU + i; faces.append((a, a + 1, a + 1 + NU, a + NU))
# Close it: the sheet's rim pushed back into the body, joined to one point behind (it's hidden inside the body, so it
# needs no more faces than that).
ring = [i for i in range(NU)] + [j * NU + NU - 1 for j in range(1, NT)] + [(NT - 1) * NU + i for i in range(NU - 2, -1, -1)] + [j * NU for j in range(NT - 2, 0, -1)]
back0 = len(verts)
for k in ring:
    verts.append(verts[k] + V((0, 0.12, 0))); gs.append(gs[k]); bones.append(bones[k]); pids.append(FACE)
cen = len(verts); c = sum((verts[k] for k in ring), V()) / len(ring) + V((0, 0.16, 0))
verts.append(c); gs.append(0.5); bones.append('chest'); pids.append(FACE)
nr = len(ring)
for k in range(nr):
    a0, a1 = ring[k], ring[(k + 1) % nr]; b0, b1 = back0 + k, back0 + (k + 1) % nr
    faces.append((a1, a0, b0, b1)); faces.append((b1, b0, cen))
face.add(verts, faces, pids, gs, bones)
face = face.build()
bpy.context.view_layer.objects.active = face
# (the back wall is flat: dissolve it to a few faces; the front keeps every vertex, so the sculpt stays crisp)
m = face.modifiers.new('D', 'DECIMATE'); m.decimate_type = 'DISSOLVE'; m.angle_limit = math.radians(1.0); bpy.ops.object.modifier_apply(modifier=m.name)
m = face.modifiers.new('T', 'TRIANGULATE'); bpy.ops.object.modifier_apply(modifier=m.name)
# (blend the weights: the beard rides the chest, the face the head)
for v in face.data.vertices:
    t = (v.co.z - FBOT) / FH; w = 1 if FIR else ss(0.38, 0.55, t)
    face.vertex_groups['head'].add([v.index], w, 'REPLACE'); face.vertex_groups['chest'].add([v.index], 1 - w, 'REPLACE')
for p in face.data.polygons: p.use_smooth = True
print('FACE tris', K.tris(face))

# ---- Eyes: small pale points deep in the sockets ----
bits = Part('giant_bits')
ftree = K.surface([face])
for s in (1, -1):
    zt = FBOT + FH * 0.795
    loc, n = K.hit(ftree, V((0.42 * face_w(0.795) * s, -2, zt)), V((0, 1, 0)))
    K.ellipsoid(bits, loc + V((0, 0.006, 0)), (0.034, 0.016, 0.017) if FIR else (0.022, 0.01, 0.01), EYE, 'head', seg=10, rings=6, g=1.0)

# ---- The moss: a thick mantle over the shoulders and back, up round the face like a hood, and grass standing up off
# it ---------------------------------------------------------------------------------------------------------------
tree = K.surface([body])
mm, mmo = K.family('giant_moss', 0.022)
R = random.Random(5)
def onbody(o, d):
    loc, n = K.hit(tree, o, d)
    return loc, n
# The mantle: blobs on the body's upper surface (cast down from above over shoulders, hump and the back).
mantle_pts = []
for ix in range(-9, 10):
    for iy in range(-4, 8):
        x = ix * 0.06; y = iy * 0.06
        if abs(x) > 0.46 - 0.1 * max(0, -y): continue
        loc, n = onbody(V((x, y, 3)), V((0, 0, -1)))
        if not loc or loc.z < CH.z + 0.02: continue
        if y < 0.06 and abs(x) < 0.3: continue                        # (the face's own place: kept clear, so the high camera sees it)
        mantle_pts.append((loc, n))
        B(mm, loc + n * (0.01 + 0.02 * R.random()), 0.05 + 0.04 * R.random(), 1.2, 1.2, 0.7)
for k in range(5):   # the hood's back, rising behind the crown
    x = -0.16 + 0.08 * k
    loc, n = onbody(V((x, 0.14, 3)), V((0, 0, -1)))
    if loc: B(mm, loc + V((0, 0.02, 0.0)), 0.07, 1.0, 1.0, 0.8)
moss = K.to_mesh(mmo, 'giant_moss', voxel=0.02, ratio=0.1, smooth_it=4)
pa = moss.data.attributes['pid'].data
for i in range(len(moss.data.vertices)): pa[i].value = MOSS
K.soft_weights(moss, ['chest', 'head', 'upperarm.l', 'upperarm.r', 'spine'], t0=T0)

# The moss's shaggy fringe: clumps of short, broad, flame-shaped tufts (thick, never thin cards) all over the mantle
# and round the face like a hood, so its outline is ragged as Classic's giants' moss, not a smooth cushion.
grass = Part('giant_grass')
mtree = K.surface([moss])
def tuft(loc, n, out, k=3, L=(0.07, 0.15), w=0.042):
    bones_ = ['chest', 'head'] + (['upperarm.l', 'upperarm.r'] if abs(loc.x) > 0.38 else [])
    bone = min(bones_, key=lambda nm: K.dist_seg(loc, bh(nm), bt(nm)))
    for b in range(k):
        d = (n * 0.8 + out * 0.6 + V((0, 0, 0.35)) + V((R.uniform(-0.35, 0.35), R.uniform(-0.35, 0.35), R.uniform(-0.1, 0.3)))).normalized()
        K.tongue(grass, loc - n * 0.03 + V((R.uniform(-0.035, 0.035), R.uniform(-0.035, 0.035), 0)), d, R.uniform(*L), w,
                 GRASS, bone, bend=out + V((0, 0, -0.4)), bendk=0.7, sides=5, rings=3, flat=0.45, twist=R.uniform(-1, 1), g0=0.0, g1=1.0)
spots = list(mantle_pts); R.shuffle(spots)
spots = [p for p in spots if abs(p[0].x) < 0.38]   # (off the shoulders' ends the arms swing them away from the body)
for loc, n in spots[:70 if LAVA else 52 if FIR else 40]:
    out = V((loc.x, loc.y * 0.6, 0)); out = out.normalized() if out.length > 0.05 else V((0, 0.5, 0))
    ml, mn = K.hit(mtree, V((loc.x, loc.y, 3)), V((0, 0, -1)))   # (on the mantle's surface, not buried in it)
    if ml: tuft(ml + mn * 0.01, mn, out, L=(0.2, 0.36) if LAVA else (0.1, 0.2), w=0.055 if LAVA else 0.05)
# The hood: up both sides of the face and over the crown.
for sd in (1, -1):
    for k in range(4 if FIR else 8):
        t = (0.78 if FIR else 0.5) + 0.07 * k
        zt = FBOT + FH * t
        loc, n = onbody(V(((face_w(t) + 0.03) * sd, -2, zt)), V((0, 1, 0)))
        if loc: tuft(loc + V((0, 0.05, 0)), n, V((sd, 0.3, 0.2)).normalized(), k=3 if LAVA else 2, L=(0.18, 0.32) if LAVA else (0.08, 0.15), w=0.05)
for k in range(5):
    x = -0.18 + 0.09 * k
    ml, mn = K.hit(mtree, V((x, 0.14, 3)), V((0, 0, -1)))
    if ml: tuft(ml, V((0, 0.3, 1)).normalized(), V((x * 2, 0.8, 0.4)).normalized(), k=3, L=(0.1, 0.17), w=0.05)
if FIR:      # bushes: round clumps of small leaves crowding his hump, over his crown and down behind the shoulders
    for cx, cy, rr in ((0, 0.12, 0.13), (-0.17, 0.08, 0.12), (0.18, 0.1, 0.12), (-0.33, 0.12, 0.1), (0.34, 0.12, 0.1), (-0.1, 0.32, 0.12), (0.12, 0.33, 0.12)):
        c = K.hit(mtree, V((cx, cy, 3)), V((0, 0, -1)))[0] or CT
        for i in range(26): a, h = i * 2.4, (i + 0.5) / 26; d = V((math.sqrt(1 - h * h) * math.cos(a), math.sqrt(1 - h * h) * math.sin(a), h)); K.tongue(grass, c + d * rr * 0.7, d + V((R.uniform(-0.4, 0.4), R.uniform(-0.4, 0.4), 0.1)), R.uniform(0.08, 0.13), 0.034, GRASS, 'chest', bend=V((d.x, d.y, -0.5)), bendk=0.6, sides=4, rings=3, flat=0.45, twist=R.uniform(-1, 1), g0=0.1, g1=1.0)
grass = grass.build()

# ---- The Runed Giant's own: plates, roots and trees ----
extra = []
if FIR:
    stone, wood = Part('giant_plates'), Part('giant_trees'); btree = K.surface([body] + legs)
    def cord(part, pts, radii, pid, bone, sides=6, n=None):
        n = n or len(radii); P = [V(p) for p in pts]; P = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]; C = []
        for k in range(n):
            t = k / (n - 1) * (len(P) - 3); i = min(int(t), len(P) - 4); t -= i; a, b, c, d = P[i:i + 4]; C.append((b * 2 + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * t * t + (b * 3 - a - c * 3 + d) * t ** 3) * 0.5)
        vs, gs = [], []
        for i, p in enumerate(C):
            u, w = K.frame(C[min(i + 1, n - 1)] - C[max(i - 1, 0)]); q = i / (n - 1) * (len(radii) - 1); e = min(int(q), len(radii) - 2); rr = radii[e] + (radii[e + 1] - radii[e]) * (q - e)
            for k in range(sides): a = math.tau * k / sides + 0.4 * i; vs.append(p + (u * math.cos(a) + w * math.sin(a)) * rr * (1 + 0.16 * math.sin(3.1 * i + 2 * k))); gs.append(i / (n - 1))
        part.add(vs, [(i * sides + k, i * sides + (k + 1) % sides, (i + 1) * sides + (k + 1) % sides, (i + 1) * sides + k) for i in range(n - 1) for k in range(sides)] + [tuple(range(sides))[::-1], tuple(range((n - 1) * sides, n * sides))], pid, gs, bone); return C
    def slab(c, n, tip, w, L, bone, th=0.06, pid=PLATE):
        """A plate of rock standing off him: five-cornered, its long corner towards `tip`, bevelled, thick."""
        n = n.normalized(); t = (tip - n * tip.dot(n)).normalized(); x = t.cross(n).normalized(); O = [(-0.8, -0.45), (0.8, -0.5), (1.0, 0.25), (0.12, 1.0), (-0.95, 0.3)]
        vs = [c + x * a * w + t * b * L - n * th for a, b in O] + [c + x * a * w + t * b * L + n * th * 0.3 for a, b in O] + [c + x * a * w * 0.74 + t * b * L * 0.74 + n * th for a, b in O]
        stone.add(vs, [tuple(range(5))[::-1], tuple(range(10, 15))] + [(j * 5 + i, j * 5 + (i + 1) % 5, j * 5 + 5 + (i + 1) % 5, j * 5 + 5 + i) for j in (0, 1) for i in range(5)], pid, [0.1] * 5 + [0.6] * 5 + [1.0] * 5, bone)
    for s in (1, -1):
        side = 'l' if s > 0 else 'r'; ua, ue, la, le = bh(f'upperarm.{side}'), bt(f'upperarm.{side}'), bh(f'lowerarm.{side}'), bt(f'lowerarm.{side}'); ax = (le - la).normalized()
        slab(ua + V((0.14 * s, -0.04, 0.33)), V((0.35 * s, -0.25, 1)), V((s, 0, 0.3)), 0.2, 0.24, f'upperarm.{side}', 0.075); slab(ua + V((0.1 * s, -0.25, 0.14)), V((0.3 * s, -1, 0.35)), V((s, 0, 0.45)), 0.17, 0.22, f'upperarm.{side}'); slab(ua + V((0.12 * s, 0.27, 0.16)), V((0.3 * s, 1, 0.4)), V((s, 0, 0.4)), 0.18, 0.22, f'upperarm.{side}')
        for k, t in enumerate((0.1, 0.5, 0.9)):      # the forearm banded in three, each band's corners out past the next
            c = la.lerp(le, t); r0 = 0.2 + 0.035 * k
            for a in (0.2, 1.7, 3.3, 4.8): u, w = K.frame(ax); d = u * math.cos(a) + w * math.sin(a); slab(c + d * r0, d, -ax, 0.13, 0.15, f'lowerarm.{side}', 0.035)
        kb = bt(f'upperleg.{side}'); slab(kb + V((0.01 * s, -0.17, 0.04)), V((0, -1, 0.25)), V((0, 0, 1)), 0.12, 0.17, f'lowerleg.{side}', 0.045); slab(bh(f'lowerleg.{side}').lerp(bt(f'lowerleg.{side}'), 0.6) + V((0.03 * s, -0.14, 0)), V((0.1 * s, -1, 0.1)), V((0, 0, -1)), 0.12, 0.13, f'lowerleg.{side}', 0.035)
        slab(bh(f'upperleg.{side}') + V((0.15 * s, -0.08, -0.05)), V((s, -0.5, 0.1)), V((0.2 * s, 0, -1)), 0.13, 0.17, f'upperleg.{side}', 0.045)
    # the belly's plates: three deep chevrons, one under another, and the pointed one over his loins
    for k, (z, w) in enumerate(((SP.z + 0.14, 0.32), (SP.z - 0.01, 0.31), (HP.z + 0.06, 0.27))):
        for s in (1, -1):
            c = [K.hit(btree, V((x * s, -2, z + 0.42 * x)), V((0, 1, 0)))[0] for x in (0.0, w * 0.5, w)]; c = [q or V((0, -0.3, z)) for q in c]; vs, gs = [], []
            for i, q in enumerate(c): h = 0.1 - 0.02 * i; vs += [q + V((0, 0.03, h)), q + V((0, -0.05, h * 0.6)), q + V((0, -0.075, -h * 0.4)), q + V((0, 0.03, -h))]; gs += [0.2, 0.7, 1.0, 0.1]
            stone.add(vs, [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for i in (0, 1) for j in range(4)] + [(0, 1, 2, 3), (11, 10, 9, 8)], PLATE, gs, 'spine' if k < 2 else 'hips')
    slab(HP + V((0, -0.25, -0.08)), V((0, -1, 0.05)), V((0, 0, -1)), 0.15, 0.2, 'hips', 0.04)
    # the roots: one up out of the hump, over his right brow and down past the jaw to a hooked end; the other short, down his left temple
    F = lambda u, t, d=0.05: (K.hit(K.surface([face]), V((u * face_w(t), -2, FBOT + FH * t)), V((0, 1, 0)))[0] or V((u * 0.25, -0.5, FBOT + FH * t))) + V((0, -d, 0))
    up_ = lambda x, y, z=0.02: (K.hit(K.surface([body, moss]), V((x, y, 4)), V((0, 0, -1)))[0] or CT) + V((0, 0, z))
    a = cord(stone, [up_(-0.12, 0.16), up_(-0.24, 0.0, 0.05), F(-1.0, 0.93, 0.04) + V((-0.07, 0, 0.03)), F(-1.0, 0.72, 0.05) + V((-0.08, 0, 0)), F(-1.0, 0.45, 0.05) + V((-0.05, 0, 0)), F(-0.98, 0.2, 0.07) + V((-0.02, 0, 0)), F(-0.6, 0.06, 0.08)], [0.075, 0.07, 0.062, 0.055, 0.045, 0.034, 0.006], ROOT, 'head', n=16)
    cord(stone, [up_(-0.02, 0.14), up_(-0.05, 0.0, 0.08), F(-0.12, 0.98, 0.07) + V((0, 0, 0.05)), F(-0.2, 0.9, 0.07), F(0.0, 0.8, 0.06)], [0.065, 0.062, 0.055, 0.042, 0.006], ROOT, 'head', n=11)
    cord(stone, [up_(0.2, 0.12), F(1.0, 0.8, 0.02) + V((0.07, 0, 0)), F(1.0, 0.95, 0.06) + V((0.06, 0, 0.06)), F(0.95, 1.0, 0.08) + V((0.05, 0, 0.24))], [0.06, 0.066, 0.05, 0.005], ROOT, 'head', n=9)
    cord(stone, [a[9], a[9] + V((-0.1, -0.05, -0.05)), a[9] + V((-0.12, -0.1, -0.17))], [0.03, 0.022, 0.004], ROOT, 'head', n=4)
    # the firs: a bent trunk, tiers of drooping boughs with ragged ends, a bare spike at the crown
    TR = random.Random(8)
    def fir(root, lean, H, W, tiers, bone='chest'):
        C = cord(wood, [root, root + V((lean.x * 0.15, lean.y * 0.15, H * 0.35)), root + V((lean.x * 0.6, lean.y * 0.6, H * 0.7)), root + V((lean.x, lean.y, H))], [0.075 * H / 1.5, 0.06 * H / 1.5, 0.035, 0.004], BARK, bone, sides=5, n=9)
        for i in range(tiers):
            t = 0.3 + 0.62 * i / (tiers - 1); q = t * 8; e = min(7, int(q)); c = C[e].lerp(C[e + 1], q - e); r = W * (1.05 - t) ** 0.75 * 1.15; nb = 9 if i < tiers - 1 else 6; a0 = TR.random() * 6
            for k in range(nb):
                a = a0 + math.tau * k / nb + TR.uniform(-0.15, 0.15); d = V((math.cos(a), math.sin(a), 0.28)); L = r * TR.uniform(0.82, 1.15); x = V((-math.sin(a), math.cos(a), 0)); vs, gs = [], []
                # one bough: a broad drooping spray, its edges cut into points, thick along the middle
                for j, (tt, ww) in enumerate(((0, 0.06), (0.4, 0.27), (0.5, 0.13), (0.74, 0.24), (0.82, 0.09), (1, 0.0))):
                    m = c + V((d.x, d.y, 0)) * L * tt + V((0, 0, L * (0.22 * tt - 0.85 * tt * tt))); o_ = V((d.x, d.y, -0.7)) * 0.16 * L * (j in (1, 3)); dn = V((0, 0, -0.32 * L * ww))
                    vs += [m + V((0, 0, 0.05 * (1 - tt))), m + x * ww * L + o_ + dn, m - x * ww * L + o_ + dn]; gs += [tt * 0.8, min(1, tt + 0.35), min(1, tt + 0.35)]
                wood.add(vs, [(j * 3 + q, j * 3 + (q + 1) % 3, j * 3 + 3 + (q + 1) % 3, j * 3 + 3 + q) for j in range(5) for q in range(3)], NEEDLE, gs, bone)
    ht = lambda x, y: (K.hit(K.surface([body, moss]), V((x, y, 4)), V((0, 0, -1)))[0] or CT) - V((0, 0, 0.06))
    fir(ht(-0.22, 0.2), V((-0.3, 0.26, 0)), 1.05, 0.56, 4); fir(ht(0.2, 0.22), V((0.22, 0.2, 0)), 1.35, 0.62, 4); fir(ht(-0.42, 0.12), V((-0.3, 0.12, 0)), 0.75, 0.42, 3); fir(ht(0.44, 0.14), V((0.28, 0.1, 0)), 0.62, 0.36, 3)
    extra = [stone.build(smooth=False), wood.build(smooth=False)]

# ---- Knuckle and toe caps: blunt pale stone nails ----
for s in (1, -1):
    side = 'l' if s > 0 else 'r'
    fa = bh(f'foot.{side}')
    for dx in (-0.08, 0.0, 0.08):
        c = V((fa.x + dx * 1.1, fa.y - 0.29, 0.04))
        K.ellipsoid(bits, c + V((0, 0.02, -0.005)), (0.045, 0.028, 0.022), NAIL, f'foot.{side}', seg=8, rings=5, g=0.7)
bits = bits.build()

parts = [body] + legs + [face, moss, grass, bits] + extra
print('TRIS', {o.name: K.tris(o) for o in parts}, sum(K.tris(o) for o in parts))


# ---- Paint ----------------------------------------------------------------------------------------------------------
COATS = {
    'runegiant': dict(rock=rgb(122, 86, 56), light=rgb(184, 150, 104), dark=rgb(70, 42, 26), crack=rgb(40, 26, 20),
                      face=rgb(158, 142, 100), moss=rgb(78, 92, 34), moss_l=rgb(126, 138, 54), moss_d=rgb(36, 46, 18),
                      grass=rgb(58, 84, 30), grass_t=rgb(134, 152, 62), eye=rgb(64, 214, 255), nail=rgb(116, 96, 66)),
    'baelgar': dict(rock=rgb(216, 104, 24), light=rgb(255, 186, 62), dark=rgb(120, 40, 12), crack=rgb(16, 6, 6),
                    face=rgb(150, 26, 8), moss=rgb(92, 82, 72), moss_l=rgb(150, 138, 124), moss_d=rgb(40, 34, 30),
                    grass=rgb(134, 104, 96), grass_t=rgb(236, 206, 196), eye=rgb(255, 220, 90), nail=rgb(110, 24, 10)),
    # Steve (2026-12-15): light grey stone, as Feralas's Cliff Giants, with bright yellow-green moss.
    'grey': dict(rock=rgb(166, 166, 178), light=rgb(220, 220, 230), dark=rgb(92, 92, 110), crack=rgb(72, 72, 90),
                 face=rgb(172, 170, 190), moss=rgb(104, 150, 36), moss_l=rgb(182, 216, 76), moss_d=rgb(38, 74, 18),
                 grass=rgb(130, 186, 40), grass_t=rgb(226, 248, 120), eye=rgb(190, 210, 230), nail=rgb(230, 230, 240)),
    # The first coat: red-orange sandstone, teal-green moss (the Badlands' and Desolace's giants), kept as a spare atlas.
    'canyon': dict(rock=rgb(188, 94, 50), light=rgb(240, 156, 94), dark=rgb(98, 40, 22), crack=rgb(70, 28, 16),
                   face=rgb(214, 128, 74), moss=rgb(34, 128, 104), moss_l=rgb(96, 196, 150), moss_d=rgb(14, 64, 56),
                   grass=rgb(60, 170, 128), grass_t=rgb(170, 230, 180), eye=rgb(255, 214, 140), nail=rgb(240, 200, 160)),
}


def voronoi_edges(pos, scale, seed):
    """Distance to the nearest cell border (F2 - F1) of a 3D Voronoi over object space (the plates' cracks), and a
    random tone per cell (each plate a shade of its own, as faceted stone)."""
    g = np.random.default_rng(seed)
    P = pos * scale
    ip = np.floor(P).astype(np.int32)
    f1 = np.full(P.shape[:2], 9.0, np.float32); f2 = np.full(P.shape[:2], 9.0, np.float32)
    tone = np.zeros(P.shape[:2], np.float32)
    lat = g.random((16, 16, 16, 4)).astype(np.float32)
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for dz in (-1, 0, 1):
                c = ip + np.array([dx, dy, dz], np.int32)
                L = lat[c[..., 0] % 16, c[..., 1] % 16, c[..., 2] % 16]
                d = np.sqrt(((c + L[..., :3] - P) ** 2).sum(-1))
                near = d < f1
                f2 = np.where(near, f1, np.minimum(f2, d)); tone = np.where(near, L[..., 3], tone); f1 = np.minimum(f1, d)
    return (f2 - f1) / scale, tone


def paint(Pt, C):
    pid, g, pos, nrm, ao = Pt['pid'], Pt['grad'][..., None], Pt['pos'], Pt['nrm'], Pt['ao'][..., None]
    x, y, z = pos[..., 0:1], pos[..., 1:2], pos[..., 2:3]
    up = np.clip(nrm[..., 2:3], -1, 1)
    n1 = fbm(pos, 3.0, 3, 3)[..., None]; n2 = fbm(pos, 8.0, 3, 4)[..., None]
    # Stone: lit on top, dark beneath, plates outlined by cracks with a bevel-lit lip.
    rock = mix(C['rock'], C['light'], np.clip(up, 0, 1) * 0.5 + (n1 - 0.5) * 0.4)
    rock = mix(rock, C['dark'], np.clip(-up, 0, 1) * 0.45 + ss(0.6, 0.85, n2) * 0.15)
    e, tone = voronoi_edges(pos, 3.4, 11); e = e[..., None]; tone = tone[..., None]
    rock = mix(rock, C['dark'], np.clip(0.5 - tone, 0, 1) * 0.8); rock = mix(rock, C['light'], np.clip(tone - 0.5, 0, 1) * 0.5)
    rock = mix(rock, C['light'], ss(0.045, 0.015, e) * ss(0.008, 0.015, e) * 0.3)   # the plate's lit lip
    rock = mix(rock, C['crack'], ss(0.024, 0.0, e) * 0.7 if FIR else ss(0.009, 0.002, e) * 0.75)
    if LAVA:      # molten: black crust thick along every crack, broken by finer ones, the slabs glowing hottest in their middles
        e2 = voronoi_edges(pos, 8.0, 5)[0][..., None]; rock = mix(C['dark'], C['rock'], ss(0.0, 0.09, e)); rock = mix(rock, C['light'], ss(0.07, 0.17, e) * ss(0.35, 0.65, n1) * 0.8)
        rock = mix(rock, C['crack'], np.clip(ss(0.05, 0.012, e) + ss(0.016, 0.004, e2) * 0.7 + ss(0.6, 0.72, n2) * 0.75, 0, 1) * 0.92)
    # Moss on the body: a V down the chest and belly, the tops of the forearms, patches on the thighs and shins.
    zc = CH.z
    wv = 0.03 + 0.34 * np.clip((z - HP.z + 0.05) / (zc + 0.3 - HP.z), 0, 1)
    chestV = ss(0.0, -0.08, y) * ss(0.04, -0.04, np.abs(x) - wv) * ss(HP.z - 0.14, HP.z - 0.04, z)
    armtop = ss(0.66, 0.74, np.abs(x)) * ss(1.1, 1.0, np.abs(x)) * ss(0.3, 0.6, up) * ss(0.58, 0.66, n1)
    shoulder = ss(0.56, 0.46, np.abs(x)) * ss(0.3, 0.42, np.abs(x)) * ss(0.1, 0.4, up) * ss(0.4, 0.5, n1)
    back = ss(0.08, 0.18, y) * ss(HP.z + 0.25, zc, z) * ss(0.45, 0.55, n1 + 0.15)
    legp = ss(HP.z + 0.1, HP.z - 0.02, z) * ss(0.1, 0.2, z) * ss(0.56, 0.64, n1)
    shtop = ss(0.3, 0.6, up) * ss(zc - 0.05, zc + 0.08, z) * ss(0.56, 0.46, np.abs(x))
    mossmask = np.clip(chestV + armtop + shoulder + back + legp + shtop, 0, 1)
    n3 = fbm(pos, 22.0, 2, 12)[..., None]
    mossmask = mossmask * ss(0.42, 0.5, n2 * 0.6 + n3 * 0.4 + mossmask * 0.4 - 0.1)   # (a ragged edge)
    mossc = mix(C['moss'], C['moss_l'], np.clip(up, 0, 1) * 0.6 + (n2 - 0.5) * 0.6)
    strands = fbm(pos * np.array([1, 1, 0.25], np.float32), 12.0, 2, 9)[..., None]
    mossc = mix(mossc, C['moss_d'], ss(0.5, 0.8, strands) * 0.55); mossc = mix(mossc, C['moss_l'], ss(0.4, 0.2, strands) * 0.3)
    if FIR: mossmask = np.clip(mossmask * (1 - chestV) + ss(0.4, 0.62, n1 * 0.6 + n3 * 0.4) * ss(-0.3, 0.5, up) * 0.75 + ss(0.8, 1.0, np.abs(x)) * ss(0.36, 0.6, n1 * 0.55 + n3 * 0.45) * 0.85, 0, 1) * 0.9      # (no beard of moss down him: his plates show; green over the fists)
    stone = mix(rock, mossc, mossmask)
    stone = stone * (0.45 + 0.55 * ao)
    # The face: smoother stone, a touch lighter, the sockets and the beard's grooves dark.
    ao_ = ao; ao = np.clip(ao, 0.42, 1) if FIR else ao      # (his jaw's narrow ledges bake speckled else)
    facec = mix(C['face'], C['light'], np.clip(up, 0, 1) * 0.6 + (n1 - 0.5) * 0.25)
    facec = mix(facec, C['dark'], np.clip(-up, 0, 1) * (0.22 if FIR else 0.6))   # (undersides: brow, nose, lips, the beard's locks)
    facec = mix(facec, C['light'], ss(0.6, 0.95, -nrm[..., 1:2]) * ss(0.0, 0.4, up + 0.3) * 0.35)        # (the planes facing out catch the light)
    facec = mix(facec, C['crack'], (1 - ao) ** 0.8 * 0.9)
    facec = facec * (0.35 + 0.65 * ao ** 1.4)
    if FIR: m_ = (z - FBOT) / FH - 0.53 + 0.07 * np.clip(np.abs(x) / 0.265, 0, 1) ** 1.6; facec = facec * (1 - 0.8 * ss(0.036, 0.02, np.abs(m_)) * ss(0.22, 0.19, np.abs(x)) * ss(0.5, 0.2, ao_))
    if FIR: u_ = np.abs(x) / 0.25; facec = mix(facec, rgb(206, 192, 150), np.maximum(ss(0.1, 0.07, np.abs(u_ - 0.55)), ss(0.085, 0.06, np.abs(u_ - 0.2))) * ss(-0.055, -0.04, m_) * ss(0.035, 0.015, m_) * ss(0.2, 0.45, ao_))      # (teeth)
    if FIR: facec = mix(facec, C['dark'], sum(np.exp(-(((z - FBOT) / FH - c - 0.13 * u_ - 0.028) / 0.012) ** 2) for c in (0.4, 0.27, 0.14)) * ss(1.0, 0.8, u_) * 0.55)      # (the cuts between the jaw's chevrons)
    ao = ao_
    if LAVA:      # his face the darkest of him, veins of fire down it and along his beard's grooves
        vein = voronoi_edges(pos * np.array([1, 1, 0.45], np.float32), 9.0, 7)[0][..., None]; facec = mix(rgb(96, 16, 8), rgb(20, 6, 6), ss(0.35, 0.65, n2)) * (0.5 + 0.5 * ao); facec = mix(facec, rgb(255, 122, 26), ss(0.0085, 0.002, vein) * 0.8); facec = mix(facec, rgb(150, 34, 10), ss(0.4, 0.9, up) * 0.6)
        stone = np.maximum(stone, mix(stone, rock, 0.75 * (1 - mossmask)))
    # Moss mantle: deep in the hollows, bright on the tops.
    mm = mix(C['moss_d'], C['moss'], ss(0.2, 0.7, ao))
    mm = mix(mm, C['moss_l'], np.clip(up, 0, 1) * 0.55 * ss(0.4, 0.8, n2 + 0.2))
    mm = mix(mm, C['moss_d'], ss(0.5, 0.8, strands) * 0.5); mm = mix(mm, C['moss_l'], ss(0.4, 0.2, strands) * 0.35)
    grass = mix(C['grass'] * 0.6, C['grass'], ss(0.0, 0.4, g)); grass = mix(grass, C['grass_t'], ss(0.6, 1.0, g))
    if FIR:
        facec = mix(facec, mossc * (0.4 + 0.6 * ao), ss(0.5, 0.66, n1) * ss(0.4, 0.75, np.abs(x) / 0.25 + 0.3 * up) * 0.7)
        pl = mix(C['dark'], rgb(134, 88, 58), ss(0.2, 0.75, g)); pl = mix(pl, C['light'], ss(0.85, 1.0, g) * (0.35 + 0.4 * np.clip(up + 0.4, 0, 1))); pl = mix(pl, rgb(126, 58, 36), ss(0.5, 0.7, n1) * 0.5); pl = mix(pl, C['crack'], ss(0.02, 0.0, voronoi_edges(pos, 5.0, 4)[0][..., None]) * 0.5)
        pl = mix(pl, mossc, ss(0.5, 0.62, n2) * ss(0.0, 0.6, up) * 0.85) * (0.5 + 0.5 * ao); grain = np.sin(pos[..., 2:3] * 60 + 14 * n2)
        root = mix(rgb(30, 25, 24), rgb(86, 74, 66), np.clip(0.4 + 0.5 * up, 0, 1)) * (0.8 + 0.3 * ss(0.2, 0.9, grain)) * (0.5 + 0.5 * ao); bark = mix(rgb(44, 34, 28), rgb(112, 90, 70), ss(0.0, 0.9, grain)) * (0.5 + 0.5 * ao)
        needle = mix(rgb(16, 26, 14), rgb(50, 72, 38), ss(0.0, 0.75, g)); needle = mix(needle, rgb(110, 128, 72), ss(0.8, 1.0, g) * 0.6); needle = needle * (0.75 + 0.5 * ss(0.35, 0.65, fbm(pos, 26.0, 2, 6)[..., None])) * (0.7 + 0.35 * np.clip(up, 0, 1))
    nail = mix(C['rock'], C['light'], 0.5) * (0.6 + 0.4 * ao)
    col = stone
    S = lambda k: (pid == k)[..., None]
    col = np.where(S(FACE), facec, col); col = np.where(S(MOSS), mm, col); col = np.where(S(GRASS), grass, col)
    if FIR:
        for k, c in ((PLATE, pl), (ROOT, root), (BARK, bark), (NEEDLE, needle)): col = np.where(S(k), c, col)
    col = np.where(S(EYE), C['eye'] * np.ones_like(col), col); col = np.where(S(NAIL), nail, col)
    return col


P = K.bake(parts, ao=True)
NAME = 'baelgar' if LAVA else 'runegiant' if FIR else 'giant'
for coat in ((NAME,) if LAVA or FIR else ('grey', 'canyon')):
    K.save_tex(paint(P, COATS[coat]), f'{OUT}/{NAME}{"_canyon" if coat == "canyon" else ""}_texture.png')
for o in parts: o.data.materials.clear()
K.materials(NAME, parts, f'{OUT}/{NAME}_texture.png', {'': ([BODY, FACE, MOSS, GRASS, NAIL, PLATE, ROOT, NEEDLE, BARK], 0, None), '_glow': ([EYE], 0.7 if FIR else 0.35, None)})
K.strip_attrs(parts)
obj = K.join(parts, 'Mountain_Giant')
K.export([obj], NAME)
