# Builds the Twilight's Hammer, our doomsday cult (Classic WoW's Twilight's Hammer: Silithus's camps, Blackrock Depths,
# Searing Gorge, Blackfathom; reference brief: mobs/duskhammer/reference-brief.md on the models branch), on top of the
# Defias Cutpurse: it opens the human.blend that scripts/blender/human.py writes, so any change to his body, face and
# head carries over. Both wear the cult's maroon vest, its pink scrollwork and its broad belt of gold rings:
#
#   zealot     the Twilight Avenger (mobs/dusk_zealot): a closed steel helm with a dark slit, stepped maroon
#              pauldrons spiked in steel, crimson plate gauntlets and greaves over midnight blue, a square-headed maul.
#   doomsayer  the Twilight Geomancer (mobs/dusk_doomsayer): a deep violet hood over a dark beard, a black-brown
#              robe with pink seams sweeping down it, tall violet and silver shoulders flaring up into points, a knotted
#              staff with a pale stone at its head, and fire in his left hand. He keeps back and throws it.
#
#   python scripts/blender/duskhammer.py <dir holding human.blend> <out dir> zealot|doomsayer
#
# Writes <out>/dusk_<form>.glb (every clip), .blend and _texture.png.
import bpy, math, sys, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import V, Part, rgb, ss, mix, paint, recolour, blade_geo, tube, ball, slab, swatch_uv
import humankit as H

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT, FORM = args[0], args[1], args[2]
assert FORM in ('zealot', 'doomsayer')
NAME = f'dusk_{FORM}'
os.makedirs(OUT, exist_ok=True)
hide = ['Human_Sword', 'Human_Mask', 'Human_MaskTie'] + (['Human_Pauldron_L', 'Human_Pauldron_R'] if FORM == 'doomsayer' else [])
mat = K.open_parent(f'{SRC}/human.blend', NAME, hide=hide, rig_name='Human_Rig', base_mat='human')
rig = K.rig
slot = rig.matrix_world @ rig.data.bones['handslot.r'].matrix_local
BODY, HEAD = bpy.data.objects['Human_Body'], bpy.data.objects['Human_Head']
joint = lambda b: rig.matrix_world @ rig.data.bones[b].head_local
neck = joint('head')

# ---- The palette (the census: maroon and pink, black-brown, gold rings, silver points) ----
MAR_D, MAR, MAR_L = rgb(56, 10, 26), rgb(134, 28, 58), rgb(204, 72, 104)
PINK = rgb(232, 92, 150)
BLK_D, BLK, BLK_L = rgb(20, 14, 16), rgb(62, 46, 44), rgb(112, 88, 84)
VIO_D, VIO, VIO_L = rgb(40, 22, 66), rgb(98, 60, 142), rgb(178, 140, 214)
STEEL_D, STEEL, STEEL_L = rgb(62, 62, 74), rgb(158, 156, 170), rgb(244, 244, 252)
CRIM_D, CRIM, CRIM_L = rgb(84, 10, 18), rgb(176, 34, 40), rgb(240, 110, 96)
GOLD_D, GOLD = rgb(120, 78, 20), rgb(244, 200, 92)
NAVY_D, NAVY = rgb(18, 20, 44), rgb(52, 56, 104)
blot = lambda a=0.05: K.blotch(K.SH, K.SW, amt=a)
S_VEST, S_ROBE, S_HOOD, S_SILVER = (3, 6), (3, 7), (1, 4), (1, 2)
S_WOOD, S_FIRE, S_STEEL, S_PLATE, S_BELT = (1, 3), (1, 5), (3, 3), (3, 2), (3, 5)

recolour(0, 1, rgb(14, 10, 12), rgb(62, 46, 42))      # near-black hair and beard
recolour(0, 4, MAR_D, MAR, 0.03)                      # hems and cuffs
recolour(0, 3, GOLD_D, GOLD)                          # buttons and buckle
recolour(0, 5, BLK_D, BLK, 0.04)                      # the belt
recolour(2, 2, BLK_D, BLK, 0.04)                      # the pouch
recolour(2, 3, BLK_D, BLK, 0.04)                      # boots
if FORM == 'zealot':
    recolour(1, 0, MAR_D, MAR, 0.06)                  # the vest's maroon all round
    recolour(1, 7, NAVY_D, NAVY, 0.05)                # midnight blue trousers
    paint((2, 4), lambda u, v: mix(MAR_D, MAR_L, ss(0.1, 1.0, v)) * blot(0.04))
    paint((3, 4), lambda u, v: mix(STEEL_D, STEEL_L, ss(0, 0.8, v)))
else:
    recolour(1, 0, BLK_D, BLK_L, 0.06)                # the robe's sleeves
    recolour(1, 7, BLK_D, BLK, 0.04)
paint((3, 1), lambda u, v: mix(BLK_D, BLK, ss(0.0, 0.9, v)) * blot(0.05))

def scroll(u, v):
    """The vest's scrollwork: two curling horns either side of its laced opening."""
    m = np.zeros(np.broadcast(u, v).shape)
    for s in (-1, 1):
        x, y = (u - 0.5) * s, v
        for cx, cy, r in ((0.25, 0.70, 0.13), (0.23, 0.36, 0.10)):
            d = np.hypot(x - cx, (y - cy) * 0.9); a = np.arctan2(y - cy, x - cx)
            m = np.maximum(m, (np.abs(d - r * (0.62 + 0.38 * a / math.pi)) < 0.024) * 1.0)
        m = np.maximum(m, (np.abs(x - 0.07 - 0.03 * np.cos(y * 9)) < 0.014) * 1.0)
    return m
def vest(u, v):
    col = mix(MAR_D, MAR, ss(-0.1, 0.9, v)) * blot(0.05)
    col = mix(col, PINK * np.ones_like(col), scroll(u, v) * 0.85)
    col = mix(col, BLK_D * np.ones_like(col), (np.abs(u - 0.5) < 0.035) * 1.0)
    lace = (np.abs(u - 0.5) < 0.06) & (np.abs(((v * 7) % 1) - 0.5) < 0.14)
    col = mix(col, GOLD * np.ones_like(col), lace * 1.0)
    return mix(col, BLK * np.ones_like(col), ss(0.44, 0.47, np.abs(u - 0.5)))
paint(S_VEST, vest)
paint(S_STEEL, lambda u, v: mix(STEEL_D, STEEL, ss(0, 0.7, v)) * blot(0.03) + (STEEL_L - STEEL)[None, None] * ss(0.82, 0.97, np.abs(u - 0.5) * 2))
paint(S_SILVER, lambda u, v: mix(VIO, STEEL_L, ss(0.15, 0.8, v)) * blot(0.03))
paint(S_WOOD, lambda u, v: mix(rgb(52, 28, 20), rgb(150, 96, 62), 0.5 + 0.5 * np.sin(u * 9 + np.sin(v * 7) * 2)) * (0.75 + 0.25 * ss(0, 0.6, v)))
paint(S_FIRE, lambda u, v: mix(rgb(255, 84, 16), rgb(255, 190, 70), ss(0.2, 1.0, v)))
paint(S_BELT, lambda u, v: mix(GOLD_D, GOLD, ss(0, 0.8, v)))
if FORM == 'zealot':
    paint(S_PLATE, lambda u, v: mix(CRIM_D, CRIM, ss(0.0, 0.8, v)) * blot(0.04) + (CRIM_L - CRIM)[None, None] * (np.abs(v - 0.9) < 0.06) * 0.8)
    def helm(u, v):
        """Steel, a riveted band round the brow, and at the face (u = 0) a dark T: the eye slit and the breath below."""
        f = np.minimum(u, 1 - u)
        col = mix(STEEL_D, STEEL, ss(0.0, 0.8, v)) * blot(0.04) + (STEEL_L - STEEL)[None, None] * 0.7 * ss(0.03, 0.0, np.abs(f - 0.0)) * (v > 0.52)
        band = np.abs(v - 0.55) < 0.035
        col = mix(col, STEEL_L * np.ones_like(col), band * 0.75)
        slit = (f < 0.135) & (np.abs(v - 0.43) < 0.05 - f * 0.12)
        breath = (f < 0.014) & (v < 0.43)
        holes = (np.abs(((f * 34) % 1) - 0.5) < 0.22) & (np.abs(((v * 16) % 1) - 0.5) < 0.24) & (f > 0.03) & (f < 0.11) & (v < 0.27) & (v > 0.07)
        return mix(col, rgb(12, 8, 14) * np.ones_like(col), (slit | breath | holes) * 1.0)
    paint(S_HOOD, helm)
else:
    paint(S_PLATE, lambda u, v: mix(VIO_D, VIO_L, ss(0.0, 1.0, v)) * blot(0.04))
    paint(S_HOOD, lambda u, v: mix(VIO_D, VIO, ss(0.0, 0.9, v)) * blot(0.06) * (1 - 0.15 * (0.5 + 0.5 * np.cos(u * math.pi * 18)))
          + (PINK - VIO)[None, None] * 0.6 * ((v < 0.07) * 1.0))
    def robe(u, v):
        """Black-brown, darker down its folds; pink seams sweep down either side of the front and round above the hem."""
        col = mix(BLK_D, BLK, ss(0.0, 0.9, v)) * blot(0.07) * (1 - 0.3 * (0.5 + 0.5 * np.cos(u * math.pi * 32)) * ss(0.8, 0.2, v))
        f = np.minimum(u, 1 - u)
        front = f < 0.055 + 0.05 * (1 - v)
        col = mix(col, mix(MAR_D, MAR, ss(0, 0.9, v)), front * 1.0)
        seam = (np.abs(f - (0.055 + 0.05 * (1 - v))) < 0.007) | (np.abs(f - (0.17 + 0.09 * (1 - v) ** 2)) < 0.005) | (np.abs(f - (0.36 - 0.06 * (1 - v) ** 2)) < 0.005)
        hem = np.abs(v - 0.13 - 0.03 * np.cos(u * math.pi * 12)) < 0.014
        return mix(col, PINK * 0.9 * np.ones_like(col), (seam | hem) * 0.9)
    paint(S_ROBE, robe)
K.finish_atlas(f'{NAME}_texture', f'{OUT}/{NAME}_texture.png')

def hl(x, y, z): return tuple(slot @ V(x, y, z))
RH, CB = {'hand.r': 1.0}, {'chest': 1.0}

# ---- The vest, front and back, from the collar to the belt ----
ve = Part('Human_Vest')
rows = [(1.26, CB), (1.12, CB), (0.98, {'chest': 0.6, 'hips': 0.4}), (0.86, {'hips': 1.0})]
H.tabard(ve, S_VEST, BODY, rows, [0.17, 0.2, 0.2, 0.2], front=True)
H.tabard(ve, S_VEST, BODY, rows, [0.17, 0.2, 0.2, 0.2], front=False)
ve.build()

# ---- The belt's rings: a big one at the front, a smaller each side ----
front_y = min((BODY.matrix_world @ v.co).y for v in BODY.data.vertices if abs((BODY.matrix_world @ v.co).z - 0.85) < 0.08)
bl = Part('Human_Rings')
for x, r in ((0.0, 0.085), (-0.15, 0.055), (0.15, 0.055)):
    ring = [(x + r * math.sin(a), front_y - 0.055 + abs(x) * 0.2, 0.85 + r * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 11)]
    tube(bl, S_BELT, ring, [0.02] * 11, {'hips': 1.0}, sides=5, cap_end=False)
bl.build(smooth=True)

if FORM == 'zealot':
    # ---- The helm: steel laid close over the whole head, a ridge over the crown ----
    hm = Part('Human_Helm')
    hz = [(HEAD.matrix_world @ v.co).z for v in HEAD.data.vertices]
    c = (0, neck.y, (min(hz) + max(hz)) / 2)
    at = H.head_cap(hm, S_HOOD, HEAD, c, 128, 118, {'head': 1.0}, off=0.065, na=32, nt=9)
    ridge = [at(0, 0.5)[0], at(0, 0.32)[0], at(0, 0.12)[0], at(math.pi, 0.12)[0], at(math.pi, 0.4)[0], at(math.pi, 0.7)[0]]
    tube(hm, S_STEEL, [tuple(p) for p in ridge], [0.012, 0.03, 0.036, 0.036, 0.03, 0.012], {'head': 1.0}, sides=5)
    hm.build(smooth=True)

    # ---- Steel points standing out of the pauldrons ----
    sp = Part('Human_Spikes_L')
    for c, bones in ((V(0.25, 0.0, 1.24), {'chest': 0.35, 'upperarm.l': 0.65}), (V(0.37, 0.0, 1.18), {'upperarm.l': 1.0})):
        for dy in (-0.08, 0.08):
            b = c + V(0.0, dy, 0.04)
            tube(sp, S_SILVER, [tuple(b), tuple(b + V(0.05, dy * 0.4, 0.11)), tuple(b + V(0.07, dy * 0.7, 0.24))], [0.042, 0.028, 0.0], bones, sides=6)
    sp.build(); sp.build(mirror=True)

    # ---- Gauntlets and greaves: crimson plate, flared at the cuff, a steel lip ----
    gv = Part('Human_Plate_L')
    for bone, end, r0, r1 in (('lowerarm.l', 'hand.l', 0.12, 0.09), ('lowerleg.l', 'foot.l', 0.13, 0.115)):
        a, b = joint(bone), joint(end)
        pts = [a.lerp(b, t) for t in (0.12, 0.2, 0.6, 1.0)]
        tube(gv, S_PLATE, [tuple(p) for p in pts], [r0, r0 * 0.98, (r0 + r1) / 2, r1], {bone: 1.0}, sides=10)
        d = (b - a).normalized(); e1 = d.orthogonal().normalized(); e2 = d.cross(e1)
        tube(gv, S_STEEL, [tuple(pts[0] + (e1 * math.cos(k) + e2 * math.sin(k)) * r0) for k in np.linspace(0, 2 * math.pi, 11)], [0.016] * 11, {bone: 1.0}, sides=5, cap_end=False)
    gv.build(smooth=True); gv.build(mirror=True, smooth=True)

    # ---- The maul, in his right hand's slot (+Y along it): a square steel head bound in maroon ----
    ml = Part('Human_Maul')
    tube(ml, S_WOOD, [hl(0, -0.3, 0), hl(0, 0.2, 0), hl(0, 0.78, 0)], [0.036, 0.036, 0.036], RH, sides=7)
    ball(ml, S_BELT, hl(0, -0.32, 0), 0.055, RH, rings=4, sides=6)
    def block(sw, y0, y1, hx, hz):
        c = [V(*hl(x, y, z)) for y in (y0, y1) for x, z in ((-hx, -hz), (hx, -hz), (hx, hz), (-hx, hz))]
        q = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
        ml.add([tuple(p) for p in c], q, [[swatch_uv(sw, *p) for p in ((0.02, 0.1), (0.98, 0.1), (0.98, 0.95), (0.02, 0.95))]] * 6, RH)
    block(S_STEEL, 0.62, 0.86, 0.23, 0.115)
    for s in (-1, 1):  # (the two faces, broader than the neck)
        c0 = s * 0.23
        cc = [V(*hl(x, y, z)) for x in (min(c0, c0 + s * 0.06), max(c0, c0 + s * 0.06)) for y, z in ((0.585, -0.145), (0.895, -0.145), (0.895, 0.145), (0.585, 0.145))]
        q = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        ml.add([tuple(p) for p in cc], q, [[swatch_uv(S_STEEL, *p) for p in ((0.02, 0.2), (0.98, 0.2), (0.98, 1.0), (0.02, 1.0))]] * 6, RH)
    block(S_PLATE, 0.6, 0.88, 0.06, 0.13)
    tube(ml, S_SILVER, [hl(0, 0.86, 0), hl(0, 1.04, 0)], [0.05, 0.0], RH, sides=6)
    ml.build()
else:
    GLOW = K.glow(f'{NAME}_glow', (1.0, 0.42, 0.08), 0.6)
    # ---- The skirt: from the belt to the ground, its lower rings following the legs ----
    skirt = Part('Human_Robe')
    NS, ZS, RX = 20, [0.84, 0.62, 0.42, 0.22, 0.04], [0.25, 0.32, 0.37, 0.41, 0.45]
    verts, faces, fuv, ws = [], [], [], []
    for inner in (1.0, 0.94):
        for i, z in enumerate(ZS):
            t = i / (len(ZS) - 1)
            for k in range(NS + 1):
                a = 2 * math.pi * k / NS
                x = math.sin(a) * RX[i] * inner; verts.append((x, -math.cos(a) * (RX[i] - 0.02) * inner, z))
                wl = min(1, max(0, 0.5 + x / 0.3)); leg = 0.6 * t
                ws.append({'hips': 1 - leg, 'upperleg.l': leg * wl, 'upperleg.r': leg * (1 - wl)})
    n0, vv = len(ZS) * (NS + 1), lambda j: 1 - j / (len(ZS) - 1)
    for i in range(len(ZS) - 1):
        for k in range(NS):
            a, b = i * (NS + 1) + k, (i + 1) * (NS + 1) + k
            faces.append((a, a + 1, b + 1, b))
            fuv.append([swatch_uv(S_ROBE, k / NS, vv(i)), swatch_uv(S_ROBE, (k + 1) / NS, vv(i)), swatch_uv(S_ROBE, (k + 1) / NS, vv(i + 1)), swatch_uv(S_ROBE, k / NS, vv(i + 1))])
            faces.append((n0 + a, n0 + b, n0 + b + 1, n0 + a + 1)); fuv.append([swatch_uv(S_ROBE, 0.3, 0.3)] * 4)
    for k in range(NS):
        a = (len(ZS) - 1) * (NS + 1) + k
        faces.append((a, n0 + a, n0 + a + 1, a + 1)); fuv.append([swatch_uv(S_ROBE, 0.3, 0.03)] * 4)
    skirt.add(verts, faces, fuv, ws); skirt.build(smooth=True)

    # ---- The hood: close over the head to the brow, down past the ears to the nape ----
    hd = Part('Human_Hood')
    hz = [(HEAD.matrix_world @ v.co).z for v in HEAD.data.vertices]
    H.head_cap(hd, S_HOOD, HEAD, (0, neck.y + 0.05, (min(hz) + max(hz)) / 2), 64, 142, {'head': 1.0}, off=0.055, na=48, nt=9, face_deg=40)
    drape = [(0.27 * math.sin(a), 0.02 - 0.24 * math.cos(a), 1.26 + 0.05 * math.cos(a + math.pi)) for a in np.linspace(0, 2 * math.pi, 17)]
    tube(hd, S_HOOD, drape, [0.075] * 17, CB, sides=7, cap_end=False)
    hd.build(smooth=True)

    # ---- The beard: full, to a point on his chest ----
    face = min((HEAD.matrix_world @ v.co for v in HEAD.data.vertices if abs((HEAD.matrix_world @ v.co).x) < 0.12 and neck.z + 0.02 < (HEAD.matrix_world @ v.co).z < neck.z + 0.09), key=lambda p: p.y)
    chin = V(0, face.y + 0.01, neck.z + 0.09)
    bd = Part('Human_Beard')
    tube(bd, (0, 1), [tuple(chin + V(0, 0.05, 0.04)), tuple(chin + V(0, -0.02, -0.03)), tuple(chin + V(0, -0.02, -0.13)), tuple(chin + V(0, 0.0, -0.24))],
         [0.15, 0.16, 0.11, 0.0], {'head': 1.0}, sides=9, squash=(0.55, 1.0))
    bd.build(smooth=True)

    # ---- The shoulders: a violet dome each, and three broad silver-tipped leaves flaring up and out of it ----
    pa = Part('Human_Pauldron_L')
    PB, PC = {'chest': 0.35, 'upperarm.l': 0.65}, V(0.31, 0.0, 1.2)
    ball(pa, S_PLATE, tuple(PC), (0.22, 0.23, 0.13), PB, rings=6, sides=12)
    tube(pa, S_BELT, [tuple(PC + V(0.2 * math.cos(a), 0.21 * math.sin(a), -0.02)) for a in np.linspace(-1.5, 1.5, 9)], [0.022] * 9, PB, sides=5)
    for dy, L, tilt in ((-0.12, 0.38, -0.4), (0.0, 0.5, 0.0), (0.12, 0.38, 0.4)):
        blade_geo(pa, S_SILVER, tuple(PC + V(0.06, dy, 0.05)), V(0.75, tilt, 0.8), V(-0.2, 1, 0.1), L, 0.17, t=0.05, bones=PB,
                  bend=V(-0.07, 0, 0.1), profile=(0.8, 1.0, 0.85, 0.5, 0.0))
    pa.build(); pa.build(mirror=True)

    # ---- The staff: a knotted stave, a pale stone clawed at its head ----
    st = Part('Human_Staff')
    tube(st, S_WOOD, [hl(0, -0.75, 0), hl(0.02, -0.3, 0), hl(-0.02, 0.3, 0), hl(0.02, 0.85, 0), hl(0, 1.1, 0)], [0.03, 0.04, 0.034, 0.042, 0.055], RH, sides=6)
    ball(st, S_SILVER, hl(0, 1.22, 0), (0.12, 0.13, 0.12), RH, rings=5, sides=8)
    for k in range(4):
        a = math.pi / 2 * k + 0.4; x, z = math.cos(a), math.sin(a)
        tube(st, S_WOOD, [hl(x * 0.03, 1.05, z * 0.03), hl(x * 0.13, 1.14, z * 0.13), hl(x * 0.12, 1.28, z * 0.12)], [0.035, 0.026, 0.0], RH, sides=5)
    st.build()

    # ---- Fire in his left hand ----
    fl = Part('Human_Fire', GLOW)
    HL, LH = joint('hand.l') + V(0.2, -0.02, 0.0), {'hand.l': 1.0}
    ball(fl, S_FIRE, tuple(HL), 0.1, LH, rings=4, sides=8)
    for k, (dx, dy) in enumerate([(0.03, 0.0), (-0.03, 0.03), (0.0, -0.035)]):
        tube(fl, S_FIRE, [tuple(HL + V(dx, dy, 0.03)), tuple(HL + V(dx * 1.6, dy * 1.6, 0.14)), tuple(HL + V(dx * 0.6, dy * 0.6, 0.26 - 0.04 * k))], [0.05, 0.03, 0.0], LH, sides=5)
    fl.build(smooth=True)

K.export('Human', OUT, NAME)
