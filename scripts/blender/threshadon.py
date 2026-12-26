# Builds the Young Threshadon (models/threshadon source GLB) in Blender, headless, on scripts/blender/dragonkit.py's
# lofting, baking and painting, the crocolisk's road (crocolisk.py): no pack has a long-necked swimmer, so the rig and
# clips are made here.
#
# Classic's threshers and threshadons (Darkshore, Dustwallow, Loch Modan, Lake Everstill): a deep-chested body on four
# stout webbed legs, a long ringed neck held up in a swan's curve, a small narrow head with a bright crest standing off
# the back of it and a mouth of fine teeth, two tall fins on the back, a long tapering tail; a pale ribbed throat and
# belly. One smooth body from the tail's tip to the snout, the lower jaw its own piece on the jaw bone.
#
#   python scripts/blender/threshadon.py <out dir> [variant]      (variant: teal (default), murk, green)
#
# Writes <out>/threshadon.glb (Idle, Run, Bite, Hit, Death), <out>/threshadon.blend and <out>/Threshadon_texture.png.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import numpy as np
from mathutils import Matrix
from dragonkit import (Part, loft, cone, resample, build_part, join, eyes, bake_maps, blotch, rgb, ss,
                       finish_material, glow_material, Poser, key_clip, merge, export, sm, V, TAU,
                       R_TRUNK, R_LIMB, R_JAW, R_TOOTH, R_HORN, R_MEMBRANE, R_SPIKE)

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT = args[0]; VARIANT = args[1] if len(args) > 1 else 'teal'
NAME = 'Threshadon'
rad = math.radians
X_, Y_, Z_ = (1, 0, 0), (0, 1, 0), (0, 0, 1)

# ---------------------------------------------------------------- the joints (front is -Y, up Z, metres)
# the spine from the tail's tip to the snout, with the body's (half-width, half-height) at each
SPINE_R = [((0, 3.0, 0.22), (0.02, 0.03)), ((0, 2.4, 0.34), (0.08, 0.1)), ((0, 1.75, 0.54), (0.17, 0.2)),
           ((0, 1.15, 0.76), (0.3, 0.33)), ((0, 0.62, 0.92), (0.46, 0.46)), ((0, 0.05, 0.98), (0.55, 0.53)),
           ((0, -0.45, 1.04), (0.52, 0.51)), ((0, -0.86, 1.25), (0.37, 0.39)), ((0, -1.12, 1.6), (0.255, 0.28)),
           ((0, -1.24, 2.0), (0.2, 0.22)), ((0, -1.32, 2.4), (0.17, 0.185)), ((0, -1.45, 2.72), (0.155, 0.17)),
           ((0, -1.68, 2.93), (0.19, 0.165)), ((0, -1.92, 2.95), (0.2, 0.145)), ((0, -2.15, 2.88), (0.135, 0.095)),
           ((0, -2.34, 2.81), (0.105, 0.07)), ((0, -2.43, 2.775), (0.03, 0.02))]
SPINE = [p for p, _ in SPINE_R]
TAIL = [SPINE[4], SPINE[3], SPINE[2], SPINE[1], SPINE[0]]
HIPS, MID, CHEST = V(SPINE[4]), V(SPINE[5]), V(SPINE[6])
NECK = [SPINE[6], SPINE[7], SPINE[8], SPINE[9], SPINE[10], SPINE[11]]
HEAD = (V(0, -1.55, 2.82), V(0, -2.4, 2.8))
JAW = (V(0, -1.68, 2.8), V(0, -2.32, 2.7))
EYE_C = V(0.165, -1.93, 3.0)
LEGS = {
    'front': ('chest', ['upperarm', 'forearm', 'hand', 'fingers'],
              [(0.36, -0.42, 0.92), (0.54, -0.42, 0.52), (0.6, -0.44, 0.16), (0.64, -0.58, 0.06), (0.68, -0.8, 0.045)], 1.0),
    'back': ('hips', ['thigh', 'shin', 'foot', 'toe'],
             [(0.32, 0.6, 0.86), (0.52, 0.52, 0.5), (0.56, 0.68, 0.16), (0.59, 0.54, 0.06), (0.62, 0.33, 0.045)], 1.05),
}
nN, nT = len(NECK) - 1, len(TAIL) - 1

def make_rig(name):
    arm = bpy.data.armatures.new(name)
    rig = bpy.data.objects.new(name, arm)
    bpy.context.scene.collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm.edit_bones
    def bone(n, h, t, parent=None):
        b = eb.new(n); b.head = V(h); b.tail = V(t); b.use_connect = False
        if parent: b.parent = eb[parent]
    bone('root', (0, 0, 0), (0, 0.3, 0))
    bone('hips', HIPS, MID, 'root')
    bone('chest', MID, CHEST, 'hips')
    prev = 'chest'
    for i in range(nN):
        bone(f'neck_{i}', NECK[i], NECK[i + 1], prev); prev = f'neck_{i}'
    bone('head', HEAD[0], HEAD[1], prev)
    bone('jaw', JAW[0], JAW[1], 'head')
    prev = 'hips'
    for i in range(nT):
        bone(f'tail_{i}', TAIL[i], TAIL[i + 1], prev); prev = f'tail_{i}'
    for s, X in (('L', 1), ('R', -1)):
        for parent, names, J, _ in LEGS.values():
            prev = parent
            for i, n in enumerate(names):
                bone(f'{n}.{s}', (J[i][0] * X, *J[i][1:]), (J[i + 1][0] * X, *J[i + 1][1:]), prev); prev = f'{n}.{s}'
    bpy.ops.object.mode_set(mode='OBJECT')
    rig.data.display_type = 'STICK'
    return rig

TAIL_B, NECK_B = [f'tail_{i}' for i in range(nT)], [f'neck_{i}' for i in range(nN)]
N = 62
PATH, _ = resample(SPINE, N)
def near(p): return min(range(N), key=lambda k: (PATH[k] - V(p)).length)
KEYS = [near(p) for p in SPINE]
RADS = [tuple(float(np.interp(i, KEYS, [r[a] for _, r in SPINE_R])) for a in (0, 1)) for i in range(N)]
def back_at(y):
    """The top of the back at y (the body only, not the neck)."""
    i = min(range(near(SPINE[7])), key=lambda k: abs(PATH[k].y - y))
    return PATH[i].z + RADS[i][1]

def make_parts():
    skin = Part('Trunk', smooth=True, subdiv=True)
    head_i = near(SPINE[12])
    def shape(i, th):
        if i < head_i: return 1.0
        c = math.cos(th); h = sm((i - head_i) / 4)      # the head: flat underneath (the mouth), squarer at the lip
        return 1 - h * (0.42 * max(0, -c) ** 2 - 0.1 * abs(math.sin(2 * th)))
    loft(skin, PATH, RADS, R_TRUNK, ['hips', 'chest', 'head'] + NECK_B + TAIL_B, sides=14, bulge=shape)
    # heavy brows over small eyes, and the knobs the crest stands on
    head = Part('Head', smooth=True, subdiv=True)
    en = V(0.9, -0.25, 0.3).normalized()
    loft(head, [EYE_C + V(-0.07, 0.13, 0.03), EYE_C + V(-0.035, 0.04, 0.05), EYE_C + V(-0.03, -0.04, 0.045), EYE_C + V(-0.06, -0.13, 0.0)],
         [(0.04, 0.03), (0.07, 0.034), (0.062, 0.032), (0.025, 0.014)], R_LIMB, ['head'], sides=8)
    ax_l = V(0, -1, -0.1).normalized(); ax_h = en.cross(ax_l).normalized()
    if ax_h.z < 0: ax_h = -ax_h
    ax_l = ax_h.cross(en).normalized()
    eye = (tuple(EYE_C), (0.028, 0.038, 0.028), 0.0, Matrix((en, ax_l, ax_h)).transposed())
    # the lower jaw: long and narrow, close under the head
    jaw = Part('Jaw', smooth=True, subdiv=True)
    jp = [JAW[0].lerp(JAW[1], t) for t in (0, 0.25, 0.5, 0.75, 0.95, 1.03)]
    loft(jaw, jp, [(0.14, 0.09), (0.155, 0.075), (0.125, 0.06), (0.1, 0.05), (0.085, 0.04), (0.03, 0.02)], R_JAW, ['jaw'], sides=12,
         bulge=lambda i, th: 1 - 0.35 * max(0, math.cos(th)) ** 2)
    # fine pointed teeth, both jaws
    sharp = Part('Teeth')
    for k in range(7):
        t = 0.36 + 0.095 * k; c = JAW[0].lerp(JAW[1], t); w = float(np.interp(t, [0.25, 0.5, 0.75, 1.0], [0.15, 0.12, 0.095, 0.075]))
        ln = 0.055 + 0.035 * (k % 2)
        for X in (1, -1):
            r = c + V(X * w * 0.97, 0, 0.02)
            cone(sharp, r, r + V(X * 0.025, -0.01, ln), 0.018, ['jaw'], region=R_TOOTH, sides=5, n=3)
            r = c + V(X * w * 1.0, -0.03, 0.075)
            cone(sharp, r, r + V(X * 0.02, -0.01, -ln * 0.9), 0.018, ['head'], region=R_TOOTH, sides=5, n=3)
    # the crest: one tall leaf standing on the back of the skull (2026-12-26: WoW's has the one, never a comb of spikes)
    crest = Part('Crest', smooth=True)
    cone(crest, (0, -1.80, 3.0), (0, -1.60, 3.60), 0.24, ['head'], region=R_MEMBRANE, sides=10, n=9, flat=0.22,
         up=(0, 1, 0), bend=V(0, 0.10, 0.04))
    # the back fins: two, one behind the shoulders and one over the hips, leaning back
    fins = Part('Fins', smooth=True)
    for y, h, r, lean in ((-0.10, 0.72, 0.44, 0.34), (0.66, 0.66, 0.42, 0.38)):
        z = back_at(y)
        cone(fins, (0, y, z - 0.12), (0, y + lean, z + h), r, ['chest', 'hips'] + TAIL_B[:2], region=R_SPIKE, sides=10, n=7, flat=0.24,
             up=(0, 1, 0), bend=V(0, -0.05, 0.02))
    # the legs: stout, a fold at the elbow, broad webbed feet with three claws
    limbs = Part('Limbs', smooth=True, subdiv=True)
    claws = Part('Claws')
    for parent, names, J, k in LEGS.values():
        bones = [parent] + [f'{n}.L' for n in names]
        loft(limbs, [V(J[0]) - V(0.1, 0, -0.08)] + [V(p) for p in J[:3]] + [V(J[2]) - V(0, 0, 0.12)],
             [(0.2 * k, 0.24 * k), (0.21 * k, 0.24 * k), (0.15 * k, 0.17 * k), (0.115 * k, 0.13 * k), (0.12 * k, 0.13 * k)],
             R_LIMB, bones, sides=10, up=(0, -1, 0))
        toe, ball = V(J[4]), V(J[3])
        fwd = toe - ball; fwd.z = 0; fwd.normalize(); side = V(-fwd.y, fwd.x, 0)
        heel = V(J[2][0], J[2][1], 0.075) - fwd * 0.14
        loft(limbs, [heel, heel.lerp(toe, 0.3), heel.lerp(toe, 0.65), toe, toe + fwd * 0.06],     # (the webbed foot, flat and spreading)
             [(0.09 * k, 0.05), (0.15 * k, 0.085), (0.2 * k, 0.07), (0.23 * k, 0.045), (0.2 * k, 0.025)], R_LIMB, bones[-2:], sides=10)
        for j in (-1, 0, 1):
            root = toe - fwd * 0.04 + side * j * 0.12 * k + V(0, 0, 0.015)
            cone(claws, root, root + (fwd + side * j * 0.25) * 0.2 - V(0, 0, 0.04), 0.05, [bones[-1]], region=R_HORN, sides=6, n=4, bend=V(0, 0, 0.03))
    claws.fixed = [{c[0]: 1.0} for c in claws.cand]
    # a short deep muzzle, not a gharial's: everything ahead of the eyes drawn in and thickened
    def short(p):
        if p.z < 2.4 or p.y > -1.8: return p
        k = min(1.0, (-1.8 - p.y) / 0.3)
        return V(p.x * (1 + 0.22 * k), -1.8 + (p.y + 1.8) * 0.72, 2.84 + (p.z - 2.84) * (1 + 0.25 * k))
    for part in (skin, sharp, jaw): part.verts = [short(V(p)) for p in part.verts]
    for part in (head, sharp, jaw, crest): part.fixed = [{c[0]: 1.0} for c in part.cand]
    return [(skin, False), (head, True), (jaw, False), (sharp, False), (crest, False), (fins, False), (limbs, True), (claws, True)], eye

# ---------------------------------------------------------------- the paint
COMMON = dict(claw=rgb(236, 226, 200), claw_d=rgb(70, 60, 48), tooth=rgb(250, 242, 218), tooth_d=rgb(180, 160, 110), mouth=rgb(176, 56, 70))
PALETTES = {
    # Darkshore's: teal, a warm tan belly, an orange crest
    'teal': dict(COMMON, skin=rgb(48, 176, 172), skin_d=rgb(14, 84, 100), skin_l=rgb(130, 226, 196), belly=rgb(226, 186, 128), belly_d=rgb(150, 100, 66),
                 crest=rgb(250, 134, 40), crest_d=rgb(170, 40, 30), eye=(1.0, 0.75, 0.2)),
    # Dustwallow's (the murk threshers): olive and mud, a rust crest
    'murk': dict(COMMON, skin=rgb(146, 138, 82), skin_d=rgb(70, 66, 44), skin_l=rgb(202, 190, 126), belly=rgb(222, 204, 156), belly_d=rgb(140, 118, 82),
                 crest=rgb(206, 84, 48), crest_d=rgb(110, 34, 30), eye=(1.0, 0.7, 0.2)),
    # Loch Modan's: leaf green, a violet crest
    'green': dict(COMMON, skin=rgb(116, 178, 74), skin_d=rgb(44, 92, 50), skin_l=rgb(196, 222, 126), belly=rgb(238, 214, 150), belly_d=rgb(168, 130, 80),
                  crest=rgb(140, 74, 190), crest_d=rgb(66, 28, 110), eye=(1.0, 0.8, 0.25)),
}

def paint(maps, C):
    pos, nor, par, ao = (maps[k] for k in ('pos', 'nor', 'par', 'ao'))
    H, W = pos.shape[:2]
    reg = np.floor(par[..., 2] * 16).astype(int)
    s, t = par[..., 0], par[..., 1]
    px, py, pz = pos[..., 0], pos[..., 1], pos[..., 2]
    nz = nor[..., 2]
    def mx(a, b, k):
        k = np.asarray(k, dtype=np.float32)
        return a * (1 - k[..., None]) + b * k[..., None]
    rng = np.random.default_rng(11)
    under = np.clip(1 - np.abs(t - 0.5) * 2, 0, 1)      # 1 along the belly and throat, 0 along the back
    idx = s * (N - 1)                                   # how far along the body
    # rings: the folds of skin round the neck, closer up it, fading out over the body
    neck_k = ss(KEYS[6], KEYS[8], idx) * (1 - ss(KEYS[11], KEYS[12], idx))
    fold = (idx * 0.8 + 0.3 * np.sin(t * TAU)) % 1.0
    crease = np.exp(-((fold - 0.5) / 0.11) ** 2)
    lit = np.exp(-((fold - 0.75) / 0.12) ** 2)
    skin = mx(C['skin'], C['skin_d'], (1 - ss(0.02, 0.3, under)) * 0.75)
    mott = np.sin(py * 9 + np.sin(pz * 7) * 2) * np.sin(pz * 8 + px * 10 + np.sin(py * 5))
    skin = mx(skin, C['skin_l'], ss(0.25, 0.7, mott) * 0.4 * ss(0.1, 0.4, under))
    skin = mx(skin, C['skin_d'], ss(0.4, 0.8, -mott) * 0.35)
    skin = mx(skin, C['skin_d'], crease * (0.25 + 0.55 * neck_k))
    skin = mx(skin, C['skin_l'], lit * 0.45 * neck_k)
    plates = mx(C['belly'], C['belly_d'], crease * 0.65)
    skin = mx(skin, plates, ss(0.62, 0.74, under))
    # the head: a pale lip, a dark mask round the eye
    headk = ss(KEYS[11], KEYS[12], idx)
    lip = headk * np.exp(-((under - 0.55) / 0.09) ** 2)
    skin = mx(skin, C['skin_l'], lip * 0.6)
    skin = mx(skin, C['mouth'] * 0.8, headk * ss(0.76, 0.86, under))
    P3 = pos[..., :3]
    for X in (1, -1):
        for c, r0, r1, k in ((np.array([EYE_C.x * X, EYE_C.y, EYE_C.z]), 0.05, 0.12, 0.8), (np.array([0.06 * X, -2.33, 2.875]), 0.014, 0.03, 0.9)):
            dd = np.linalg.norm(P3 - c.astype(np.float32), axis=2)
            skin = mx(skin, C['skin_d'] * 0.45, (1 - ss(r0, r1, dd)) * k)
    leg = mx(C['skin'], C['skin_d'], ss(0.35, 0.05, pz) * 0.7)
    leg = mx(leg, C['skin_l'], ss(0.25, 0.7, mott) * 0.4)
    leg = mx(leg, C['belly'], ss(0.05, -0.75, nor[..., 1]) * ss(0.12, 0.3, pz) * 0.0)
    leg = mx(leg, C['skin_d'], np.exp(-(((s * 9) % 1.0 - 0.5) / 0.12) ** 2) * 0.35)
    col = np.broadcast_to(C['skin'], (H, W, 3)).copy()
    put = lambda r, c: np.where((reg == r)[..., None], c, col)
    col = put(R_TRUNK, skin); col = put(R_LIMB, leg)
    jawc = mx(mx(C['skin'], C['belly'], ss(0.45, 0.7, under)), C['mouth'], ss(0.2, 0.08, under) * 0.95)
    col = put(R_JAW, jawc)
    ray = 0.5 + 0.5 * np.cos(t * TAU * 5)
    crestc = mx(C['crest_d'], C['crest'], ss(0.05, 0.75, s)) * (0.85 + 0.2 * ray)[..., None]
    col = put(R_MEMBRANE, crestc)
    fin = mx(mx(C['skin'], C['skin_d'], 0.35 * ss(0.0, 0.3, 1 - s)), C['skin_l'], ss(0.5, 1.0, s) * 0.8)
    fin = mx(fin, C['skin_d'], (1 - ss(0.0, 0.25, ray)) * 0.45)
    col = put(R_SPIKE, fin)
    col = put(R_HORN, mx(C['claw_d'], C['claw'], ss(0.1, 0.6, s)))
    col = put(R_TOOTH, mx(C['tooth_d'], C['tooth'], ss(0.0, 0.5, s)))
    light = 0.8 + 0.28 * np.clip(nz, -1, 1)
    occ = 0.45 + 0.55 * np.clip(ao[..., 0], 0, 1) ** 1.2
    col = col * (light * occ)[..., None] * blotch(H, W, rng, cells=(16, 16), amt=0.05)[..., None]
    return np.clip(col, 0, 1)

# ---------------------------------------------------------------- the clips
def clips(rig):
    poser = Poser(rig)
    def tail(amp, ph, lift=0.0, curl=0.0):
        return {f'tail_{i}': ([(Z_, rad(amp) * (0.5 + 0.25 * i) * math.sin(ph - i * 0.8) + rad(curl)), (X_, rad(lift))], None) for i in range(nT)}
    def neck(low, high, yaw=0.0):
        """The neck pitched `low` degrees over its lower half and `high` over its upper (positive: down and forward)."""
        half = nN // 2
        return {f'neck_{i}': ([(X_, rad(low / half if i < half else high / (nN - half))), (Z_, rad(yaw / nN))], None) for i in range(nN)}
    # Idle: breathing, the neck swaying like a swan's, the head level, the tail easing
    def idle(t):
        ph = TAU * t
        return merge(tail(5, ph), neck(2.5 * math.sin(ph), -4 * math.sin(ph), 16 * math.sin(ph)),
                     {'head': ([(X_, rad(3 * math.sin(ph))), (Z_, rad(-9 * math.sin(ph)))], None), 'jaw': ([(X_, rad(5 + 4 * math.sin(ph + 1)))], None),
                      'chest': ([(X_, rad(-1.2 * math.sin(ph)))], None), 'hips': ([], (0, 0, 0.015 * math.sin(ph)))})
    key_clip(rig, 'Idle', 48, idle, poser)
    # Run: a heavy waddling trot, the shoulders rolling, the neck leaning into it
    def run(t):
        ph = TAU * t; d = {}
        for s_, ofs in (('L', 0.0), ('R', math.pi)):
            pb, pf = ph + ofs, ph + ofs + math.pi
            d[f'thigh.{s_}'] = ([(X_, rad(-26) * math.sin(pb))], None)
            d[f'shin.{s_}'] = ([(X_, rad(28) * max(0, math.sin(pb + 1.2)))], None)
            d[f'upperarm.{s_}'] = ([(X_, rad(-28) * math.sin(pf))], None)
            d[f'forearm.{s_}'] = ([(X_, rad(-34) * max(0, math.sin(pf + 1.3)))], None)
        return merge(d, tail(12, ph + 0.6), neck(12 + 3 * math.cos(2 * ph), -4 - 4 * math.cos(2 * ph)),
                     {'hips': ([(Y_, rad(4) * math.sin(ph))], (0, 0, 0.04 * math.cos(2 * ph))), 'head': ([(X_, rad(-8))], None),
                      'jaw': ([(X_, rad(6))], None)})
    key_clip(rig, 'Run', 20, run, poser)
    # Bite: the neck draws back in an S with the jaws gaping (to 45%), then whips down and forward to snap (55%)
    def bite(t):
        wind = sm(t / 0.43) * (1 - sm((t - 0.45) / 0.1)); hit = sm((t - 0.45) / 0.1) * (1 - sm((t - 0.66) / 0.34))
        gape = sm(t / 0.4) * (1 - sm((t - 0.51) / 0.05))
        return merge(neck(-26 * wind + 58 * hit, 22 * wind + 4 * hit), tail(8, TAU * t),
                     {'head': ([(X_, rad(-10 * wind - 22 * hit))], None), 'jaw': ([(X_, rad(36) * gape + rad(3))], None),
                      'chest': ([(X_, rad(-6 * wind + 8 * hit))], None), 'hips': ([], (0, 0.14 * wind - 0.3 * hit, -0.02 * hit))})
    key_clip(rig, 'Bite', 24, bite, poser)
    # Hit: the neck thrown back and aside, the jaw open
    def hit(t):
        e = math.sin(math.pi * sm(t)) * (1 - 0.3 * t)
        return merge(neck(-14 * e, -14 * e, 34 * e), tail(14 * e, 1.0), {'jaw': ([(X_, rad(24 * e))], None), 'hips': ([], (0, 0.12 * e, 0)),
                                                                        'chest': ([(Z_, rad(-5 * e))], None)})
    key_clip(rig, 'Hit', 12, hit, poser)
    # Death: the legs fold, the body drops on its belly, the neck sways up and then falls full length to the ground
    def death(t):
        k = sm(t / 0.45); up = sm(t / 0.25) * (1 - sm((t - 0.25) / 0.3)); fall = sm((t - 0.28) / 0.5) ** 1.3
        d = {}
        for s_, X in (('L', 1), ('R', -1)):
            d[f'upperarm.{s_}'] = ([(X_, rad(-34) * k), (Y_, -X * rad(26) * k)], None); d[f'forearm.{s_}'] = ([(Y_, -X * rad(34) * k)], None)
            d[f'thigh.{s_}'] = ([(X_, rad(24) * k), (Y_, -X * rad(26) * k)], None); d[f'shin.{s_}'] = ([(Y_, -X * rad(34) * k)], None)
            for b in ('hand', 'foot'): d[f'{b}.{s_}'] = ([(Y_, X * rad(56) * k)], None)      # (the feet lie flat)
        return merge(d, neck(-20 * up + 70 * fall, -14 * up + 4 * fall, 40 * fall), tail(4, 1.0, -3 * k, 7 * fall),
                     {'hips': ([(Y_, rad(7) * fall)], (0, 0, -0.42 * k)), 'head': ([(X_, rad(-46) * fall), (Y_, rad(24) * fall)], None),
                      'jaw': ([(X_, rad(20) * k)], None)})
    key_clip(rig, 'Death', 32, death, poser)
    rig.animation_data.action = None
    for pb in rig.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0)

# ---------------------------------------------------------------- the build
def build(out_dir, C, res=1024):
    os.makedirs(out_dir, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    rig = make_rig(f'{NAME}_Rig')
    segs = {b.name: (b.head_local.copy(), b.tail_local.copy()) for b in rig.data.bones}
    tmp = bpy.data.materials.new('tmp')
    parts, eye = make_parts()
    obs = []
    for part, both in parts:
        obs.append(build_part(part, rig, segs, tmp, False))
        if both: obs.append(build_part(part, rig, segs, tmp, True))
    body = join(obs, f'{NAME}_Body')
    mat = finish_material(NAME, paint(bake_maps(body, res), C), res, out_dir)
    body.data.materials.clear(); body.data.materials.append(mat)
    for n in ('par', 'reg'): body.data.uv_layers.remove(body.data.uv_layers[n])
    eyes_ob = eyes(NAME, {'eye': eye}, rig, glow_material(NAME, C['eye'], 0.6), segs)
    for ob in (body, eyes_ob):
        ob.parent = rig
        ob.modifiers.new('Armature', 'ARMATURE').object = rig
    print(NAME.upper(), 'triangles', sum(len(p.vertices) - 2 for o in (body, eyes_ob) for p in o.data.polygons), 'bones', len(rig.data.bones))
    clips(rig)
    bpy.ops.wm.save_as_mainfile(filepath=f'{out_dir}/threshadon.blend')
    export(rig, [body, eyes_ob], f'{out_dir}/threshadon.glb')

if __name__ == '__main__':
    build(os.path.abspath(OUT), PALETTES[VARIANT])
