# The two armoured skeletons WoW has besides the bare one, built on our bare skeleton (skeleton.blend: his bones, clips and rusty sword kept):
#   guard  (`skeletalwarrior`/`undeaddeathguard`: Skeletal Warrior, Rattlecage Soldier, Skeletal Frostweaver's guards...): a small horned iron cap with a coif of
#          mail to the shoulders, two deep plates over each shoulder with a tall collar standing by the neck, a torn green tunic with the ribs showing through, a broad
#          black belt, a ragged skirt, a black hide hung in front with a skull's face on it and three braids, white-banded gauntlets with flared cuffs, white-banded
#          boots under shaggy fur.
#   north_a .. north_d (`northrendskeleton`): stooped, with a deep cage of ribs, a gaping jaw, big clawed hands, a laced hide belt, buckled straps and great boots;
#          a: riveted shoulder shells, bracers and a cape; b: small layered plates; c: the Vrykul's horned helm and carved plates; d: only boots of hide.
#
#   python scripts/blender/deadguard.py <dir with skeleton.blend> <out dir>      (which one is the out dir's name: skelguard, bonesoldier_a ...)
import bpy, math, sys, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import V, Part, rgb, ss, mix, paint, tube, ball, slab, blade_geo, swatch_uv
import skelkit as S

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT = args[0], args[1]
os.makedirs(OUT, exist_ok=True)
NAME = os.path.basename(OUT.rstrip('/'))
KIND = NAME[-1] if NAME.startswith('bonesoldier') else ''
rig, mat, B = S.open_skeleton(f'{SRC}/skeleton.blend', NAME, hide=['Skeleton_Loincloth'])
SW, SH = K.SW, K.SH
blotch = lambda amt=0.06: K.blotch(SH, SW, amt=amt)
W = lambda b: {b: 1.0}


def shape(name, f):
    o = bpy.data.objects[name]; mw, mi = o.matrix_world.copy(), o.matrix_world.inverted()
    for v in o.data.vertices: v.co = mi @ f(mw @ v.co)
    o.data.update()


# The skull smaller on the body than the bare skeleton's; the northern one's jaw hangs open.
NECK = B['head'][0]
k = 0.86 if not KIND else 0.84
for n in ('Skeleton_Skull', 'Skeleton_Jaw', 'Skeleton_Eyes'):
    shape(n, lambda p, n=n: NECK + V((p.x - NECK.x) * k * (0.94 if KIND else 0.92), (p.y - NECK.y) * k * (1.06 if KIND else 1.0), (p.z - NECK.z) * k)
          + (V(0, -0.015, -0.055) if KIND and n == 'Skeleton_Jaw' else V(0, 0, 0)))


eo = bpy.data.objects['Skeleton_Eyes']
for s in (1, -1):  # (his embers burn larger than the bare skeleton's)
    vs = [v for v in eo.data.vertices if (eo.matrix_world @ v.co).x * s > 0]; c = sum((eo.matrix_world @ v.co for v in vs), V(0, 0, 0)) / len(vs)
    for v in vs: v.co = eo.matrix_world.inverted() @ (c + (eo.matrix_world @ v.co - c) * 1.45 + V(0, -0.014, 0))


def cage(p):  # (a deeper, broader cage of ribs)
    q = float(ss(1.28, 1.42, p.z) * (1 - ss(1.72, 1.78, p.z)))
    return V(p.x * (1 + 0.16 * q), p.y * (1 + (0.35 if KIND else 0.15) * q), p.z)


shape('Skeleton_Bones', cage)
lo, hi = S.bounds('Skeleton_Skull'); eyes = S.bounds('Skeleton_Eyes'); BROW = eyes[1].z + 0.01
hc, hr = (lo + hi) / 2, (hi - lo) / 2
sh, el, wr, hd = (B[f'{n}.l'][0] for n in ('upperarm', 'lowerarm', 'wrist', 'hand'))
ul, kn, an, to = (B[f'{n}.l'][0] for n in ('upperleg', 'lowerleg', 'foot', 'toes'))

S_STEEL, S_RIM, S_CLOTH, S_FUR, S_HORN, S_GEM, S_HIDE, S_BAND, S_GLOVE, S_MAIL, S_SKIRT, S_FACE, S_CAPE, S_RUNE = \
    (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7)


def tones(sw, d, m, l, amt=0.07, hi_=0.4):
    d, m, l = rgb(*d), rgb(*m), rgb(*l)
    paint(sw, lambda u, v: (mix(mix(d, m, ss(0.0, 0.6, v)), l, ss(0.86, 1.0, v) * hi_ + (1 - ss(0.0, 0.1, np.abs(u - 0.32))) * hi_ * 0.6)) * blotch(amt))


if not KIND:
    tones(S_STEEL, (54, 56, 62), (126, 128, 136), (206, 208, 214)); tones(S_RIM, (92, 94, 100), (176, 178, 186), (238, 238, 244))
    tones(S_CLOTH, (8, 26, 28), (18, 72, 70), (46, 116, 108), 0.12); tones(S_SKIRT, (6, 18, 26), (16, 48, 66), (30, 72, 92), 0.12, 0.1)
    tones(S_HIDE, (10, 14, 18), (30, 40, 48), (92, 116, 126), 0.12, 0.7); tones(S_GLOVE, (8, 10, 18), (24, 32, 50), (74, 88, 112))
    tones(S_FACE, (40, 60, 60), (176, 196, 190), (240, 250, 246)); tones(S_FUR, (44, 26, 12), (112, 72, 34), (186, 138, 78), 0.12, 0.7)
    paint(S_BAND, lambda u, v: mix(rgb(24, 24, 34), rgb(222, 218, 230), ss(0.1, 0.3, np.abs((v * 6 + np.abs(u * 4 % 1 - 0.5) * 0.3) % 1 - 0.5) * 2)) * blotch(0.05))
    paint(S_MAIL, lambda u, v: rgb(16, 18, 24) + (rgb(92, 96, 106) - rgb(16, 18, 24)) * ss(0.2, 0.9, np.abs(np.sin(u * 44 + (np.floor(v * 16) % 2) * 1.57)) * np.abs(np.sin(v * 50)))[..., :1])
    tones(S_GEM, (6, 6, 10), (34, 34, 46), (190, 190, 210)); tones(S_HORN, (62, 48, 18), (178, 158, 88), (236, 222, 160)); tones(S_RUNE, (6, 6, 10), (26, 26, 34), (120, 122, 134))
else:
    bone = ((82, 70, 24), (176, 158, 76), (226, 212, 128))
    for sw in ((0, 0), (1, 1), (0, 2)): tones(sw, *bone, 0.07, 0.6)
    for sw in ((0, 1), (0, 3)): tones(sw, (74, 62, 20), (168, 150, 64), (222, 206, 116))
    tones(S_HIDE, (34, 18, 14), (92, 58, 42), (150, 108, 80), 0.1); tones(S_FUR, (28, 14, 12), (74, 42, 34), (122, 82, 66), 0.1)
    tones(S_RIM, (44, 24, 20), (104, 66, 54), (170, 128, 108)); tones(S_GEM, (60, 60, 66), (190, 190, 198), (255, 255, 255))
    tones(S_GLOVE, (40, 34, 14), (108, 84, 40), (176, 146, 80)); tones(S_HORN, (40, 22, 16), (116, 74, 50), (190, 150, 110))
    if KIND == 'c':
        tones(S_STEEL, (30, 30, 50), (82, 80, 112), (150, 150, 184)); tones(S_RIM, (24, 22, 40), (60, 58, 86), (124, 122, 158))
        tones(S_FUR, (24, 22, 40), (58, 54, 84), (110, 106, 142), 0.1)
    elif KIND == 'd': tones(S_STEEL, (48, 38, 18), (104, 86, 46), (164, 142, 88), 0.12); tones(S_FUR, (46, 36, 16), (108, 88, 46), (168, 146, 90), 0.12)
    else: tones(S_STEEL, (52, 52, 66), (120, 122, 142), (206, 210, 224))
    paint(S_RUNE, lambda u, v: mix(rgb(20, 40, 70), rgb(70, 190, 240), ss(0.2, 0.9, v)))

    def cape(u, v):  # a pale field dimming to blue-black at the foot, dark borders with pale lozenges, a violet stone at the foot
        col = mix(rgb(40, 40, 66), rgb(150, 136, 130), ss(0.05, 0.6, v)) * (0.86 + 0.14 * np.sin(u * 26)[..., None] if np.ndim(u) == 2 else 1)
        e = np.minimum(u, 1 - u); edge = 1 - ss(0.13, 0.15, e)
        col = mix(col, rgb(28, 32, 40)[None, None] * np.ones_like(col), edge)
        col = mix(col, rgb(128, 132, 132)[None, None] * np.ones_like(col), edge * (np.abs(e - 0.075) / 0.035 + np.abs((v * 9) % 1 - 0.5) / 0.32 < 1))
        col = mix(col, rgb(52, 24, 78)[None, None] * np.ones_like(col), (np.abs(v - 0.09) < 0.035) * 1.0)
        col = mix(col, rgb(74, 60, 200)[None, None] * np.ones_like(col), (np.abs(u - 0.5) / 0.07 + np.abs(v - 0.17) / 0.12 < 1) * 1.0)
        return mix(col, rgb(168, 92, 36)[None, None] * np.ones_like(col), (v > 0.62 + np.abs(u - 0.5) * 0.24) * 1.0)
    paint(S_CAPE, cape); tones(S_CLOTH, (36, 16, 52), (88, 48, 120), (150, 104, 184))


def plate(part, sw, G, bones, t=0.02, inner=None, flip=False):
    """A curved plate through a grid of points G[row][col] (v runs up the rows from the last to the first): two skins `t` apart, closed round its edge."""
    G = [[V(*p) for p in r] for r in G]; R, C = len(G), len(G[0])
    vs, uv = [], []
    for s in (0, 1):
        for i in range(R):
            for j in range(C):
                a = G[min(i + 1, R - 1)][j] - G[max(i - 1, 0)][j]; b = G[i][min(j + 1, C - 1)] - G[i][max(j - 1, 0)]
                n = a.cross(b); n = n.normalized() if n.length > 1e-9 else V(0, 0, 1)
                if flip: n = -n
                vs.append(G[i][j] - n * t * s); uv.append(swatch_uv(sw if not s or inner is None else inner, j / (C - 1), 1 - i / (R - 1)))
    ix = lambda s, i, j: s * R * C + i * C + j
    fs = []
    for i in range(R - 1):
        for j in range(C - 1):
            fs.append((ix(0, i, j), ix(0, i + 1, j), ix(0, i + 1, j + 1), ix(0, i, j + 1))); fs.append((ix(1, i, j), ix(1, i, j + 1), ix(1, i + 1, j + 1), ix(1, i + 1, j)))
    for i in range(R - 1):
        for j in (0, C - 1):
            q = (ix(0, i, j), ix(1, i, j), ix(1, i + 1, j), ix(0, i + 1, j)); fs.append(q if j == 0 else q[::-1])
    for j in range(C - 1):
        for i in (0, R - 1):
            q = (ix(0, i, j), ix(0, i, j + 1), ix(1, i, j + 1), ix(1, i, j)); fs.append(q if i == 0 else q[::-1])
    if flip: fs = [f[::-1] for f in fs]
    if isinstance(bones, list): bones = [b for _ in (0, 1) for b in bones]
    part.add(vs, fs, [[uv[i] for i in f] for f in fs], bones)


def arch(rows, n=7, sweep=78):
    """A shoulder plate's grid: rows of (x, z, half-width, drop), each an arch from front to back over the arm."""
    return [[(x, w * math.sin(math.radians(a)) * 1.02, z - d * (1 - math.cos(math.radians(a)))) for a in np.linspace(-sweep, sweep, n)] for x, z, w, d in rows]


def round_(part, sw, z, rx, ry, r, bones, n=17, y=0.0, sq=(1, 1), dip=0.0):
    tube(part, sw, [(math.sin(a) * rx, y - math.cos(a) * ry, z - dip * math.cos(a)) for a in np.linspace(0, 2 * math.pi, n)], [r] * n, bones, sides=6, cap_end=False, squash=sq)


HB, CB, PB = W('head'), W('chest'), W('hips')
helm, pauld, cloth, limb = Part('Skeleton_Helm'), Part('Skeleton_Pauldron_L'), Part('Skeleton_Cloth'), Part('Skeleton_Gear_L')
PW = {'upperarm.l': 0.55, 'chest': 0.45}
LEGS = [bpy.data.objects[n] for n in ('Skeleton_Limbs_L', 'Skeleton_Limbs_R')]


def boot(top, r0, r1, sw_shank, sw_foot, sw_cuff, cuff=0.02):
    """A shank from under the knee to the ankle, a cuff rolled round its top, a long foot with a sole."""
    x, y = kn.x, (kn.y + an.y) / 2; zs = np.linspace(top, an.z - 0.0, 5)
    tube(limb, sw_shank, [(kn.x + (an.x - kn.x) * i / 4, kn.y + (an.y - kn.y) * i / 4 + 0.005, z) for i, z in enumerate(zs)], [r0 + (r1 - r0) * i / 4 for i in range(5)], W('lowerleg.l'), sides=9)
    if cuff:
        ring = [(kn.x + math.cos(a) * (r0 + 0.006), kn.y + math.sin(a) * (r0 + 0.006), top) for a in np.linspace(0, 2 * math.pi, 13)]
        tube(limb, sw_cuff, ring, [cuff] * 13, W('lowerleg.l'), sides=6, cap_end=False, squash=None)
    ball(limb, sw_foot, (an.x, an.y - 0.01, 0.075), (r1 * 1.02, 0.13, 0.088), W('foot.l'), rings=5, sides=10)
    ball(limb, sw_foot, (to.x + 0.005, to.y - 0.04, 0.052), (r1 * 1.02, 0.17, 0.062), W('toes.l'), rings=5, sides=10)
    ball(limb, S_RIM, (an.x, an.y - 0.01, 0.016), (r1 * 1.12, 0.145, 0.016), W('foot.l'), rings=3, sides=10)
    ball(limb, S_RIM, (to.x + 0.005, to.y - 0.04, 0.014), (r1 * 1.12, 0.185, 0.014), W('toes.l'), rings=3, sides=10)


if not KIND:
    # ---- The cap: low and plain with a studded band and a nose guard; two horns straight out; a coif of mail behind and beside the face ----
    cy = hc.y + 0.008
    S.dome(helm, S_STEEL, (0, cy, BROW), (hr.x * 1.16, hr.y * 1.16, hi.z - BROW + 0.03), HB, rings=5, sides=14, cut=0.5, flare=1.02)
    rim = [(math.cos(a) * hr.x * 1.2, cy + math.sin(a) * hr.y * 1.2, BROW + 0.008) for a in np.linspace(0, 2 * math.pi, 19)]
    tube(helm, S_RIM, rim, [0.02] * 19, HB, sides=6, cap_end=False)
    for a in np.linspace(math.pi * 1.1, math.pi * 1.9, 7): ball(helm, S_STEEL, (math.cos(a) * hr.x * 1.32, cy + math.sin(a) * hr.y * 1.32, BROW + 0.01), 0.011, HB, rings=3, sides=5)
    tube(helm, S_RIM, [(0, lo.y - 0.02, BROW + 0.02), (0, lo.y - 0.03, BROW - 0.05), (0, lo.y - 0.03, BROW - 0.095)], [0.018, 0.022, 0.012], HB, sides=5)
    for s in (1, -1):
        x0, z0 = s * hr.x * 1.12, BROW + 0.055
        tube(helm, S_RIM, [(x0 - s * 0.01, cy - 0.02, z0), (x0 + s * 0.04, cy - 0.02, z0)], [0.055, 0.047], HB, sides=8)
        tube(helm, S_HORN, [(x0, cy - 0.02, z0), (x0 + s * 0.09, cy - 0.035, z0 + 0.012), (x0 + s * 0.18, cy - 0.06, z0 + 0.012), (x0 + s * 0.27, cy - 0.1, z0 - 0.004)], [0.046, 0.041, 0.027, 0.0], HB, sides=8)
    G = []
    for i, (z, gx, gy) in enumerate(((BROW + 0.01, 1.17, 1.17), (BROW - 0.09, 1.2, 1.14), (BROW - 0.18, 1.22, 1.08), (BROW - 0.27, 1.5, 1.2))):
        G.append([(math.sin(a) * hr.x * gx, cy + math.cos(a) * hr.y * gy, z) for a in np.linspace(-2.05, 2.05, 13)])
    plate(helm, S_MAIL, G, HB, t=0.018, flip=True)
    # ---- Shoulders: a collar plate standing by the neck, a deep upper plate, a longer lower one, each with a bright edge ----
    up = arch([(sh.x - 0.10, sh.z + 0.27, 0.15, 0.07), (sh.x - 0.045, sh.z + 0.18, 0.18, 0.09), (sh.x + 0.08, sh.z + 0.18, 0.2, 0.11), (sh.x + 0.22, sh.z + 0.1, 0.215, 0.13)])
    dn = arch([(sh.x + 0.03, sh.z + 0.09, 0.185, 0.13), (sh.x + 0.13, sh.z + 0.05, 0.205, 0.15), (sh.x + 0.215, sh.z - 0.045, 0.215, 0.16)])
    for G in (dn, up):
        plate(pauld, S_STEEL, G, PW, t=0.028, inner=S_MAIL)
        tube(pauld, S_RIM, G[-1], [0.014] * len(G[-1]), PW, sides=5); tube(pauld, S_RIM, [r[0] for r in G], [0.012] * len(G), PW, sides=4); tube(pauld, S_RIM, [r[-1] for r in G], [0.012] * len(G), PW, sides=4)
    tube(pauld, S_RIM, up[0], [0.013] * 7, PW, sides=5)
    # ---- The tunic, in torn strips with the ribs between them, whole across the shoulders; two panels behind, the backbone bare ----
    for i, a in enumerate(np.linspace(-1.35, 1.35, 8)):
        L = (0.24, 0.3, 0.27, 0.42, 0.36, 0.28, 0.32, 0.24)[i]
        S.flap(cloth, S_CLOTH, (math.sin(a) * 0.235, -math.cos(a) * 0.185 - 0.01, 1.70), V(math.sin(a) * 0.24, -0.13 * math.cos(a), -1), V(math.cos(a), math.sin(a), 0), L, 0.088, CB, t=0.03, bend=V(-math.sin(a) * 0.03, 0.01, 0))
    G = [[(math.sin(a) * rx, -math.cos(a) * ry, z) for a in np.linspace(-1.5, 1.5, 11)] for z, rx, ry in ((1.755, 0.12, 0.1), (1.70, 0.225, 0.152), (1.655, 0.245, 0.182))]
    plate(cloth, S_CLOTH, G, CB, t=0.015)
    for s in (1, -1):
        G = [[(s * (0.05 + (rx - 0.05) * f), 0.02 + ry * math.cos(f * 1.35), z - 0.03 * ((j * 2) % 3 if i == 3 else 0)) for j, f in enumerate(np.linspace(0, 1, 6))] for i, (z, rx, ry) in enumerate(((1.755, 0.15, 0.1), (1.66, 0.27, 0.165), (1.56, 0.292, 0.185), (1.46, 0.285, 0.18)))]
        plate(cloth, S_CLOTH, G, CB, t=0.015, flip=s > 0)
    # ---- The belt: three bands, silver ridged, a skull clasp; the skirt torn all round; the hide hung in front ----
    round_(cloth, S_RUNE, 1.17, 0.215, 0.165, 0.045, PB, y=0.005); round_(cloth, S_RIM, 1.215, 0.205, 0.158, 0.014, PB, y=0.005); round_(cloth, S_RIM, 1.115, 0.235, 0.182, 0.014, PB, y=0.005); round_(cloth, S_RUNE, 1.09, 0.232, 0.18, 0.03, PB, y=0.005)
    for s in (1, -1): ball(cloth, S_RIM, (s * 0.17, -0.14, 1.165), (0.035, 0.022, 0.026), PB, rings=4, sides=7)
    ball(cloth, S_RIM, (0, -0.205, 1.165), (0.055, 0.025, 0.05), PB, rings=4, sides=9); ball(cloth, S_GEM, (0, -0.225, 1.165), (0.03, 0.016, 0.03), PB, rings=4, sides=7)
    for i in range(15):
        a = 0.42 + (2 * math.pi - 0.84) * i / 14
        S.flap(cloth, S_SKIRT, (math.sin(a) * 0.205, 0.005 - math.cos(a) * 0.155, 1.1), V(math.sin(a) * 0.44, -math.cos(a) * 0.34, -1), V(math.cos(a), math.sin(a), 0), 0.37 + 0.06 * ((i * 5) % 3), 0.135, PB, t=0.02, bend=V(math.sin(a) * -0.02, 0, 0))
    TB = PB
    for i, (dx, L, w) in enumerate(((-0.09, 0.46, 0.1), (0.09, 0.46, 0.1), (-0.05, 0.6, 0.12), (0.05, 0.6, 0.12), (0, 0.55, 0.16), (-0.125, 0.3, 0.07), (0.125, 0.3, 0.07))):
        S.flap(cloth, S_HIDE, (dx, -0.185 - 0.012 * (i % 3), 1.12), V(dx * 0.25, -0.13, -1), V(1, 0, 0), L, w, TB, t=0.03)
    F = V(0, -0.262, 0.83)  # the skull's face on the hide
    n0 = len(cloth.verts)
    ball(cloth, S_FACE, tuple(F + V(0, 0, 0.055)), (0.075, 0.028, 0.075), TB, rings=5, sides=10)
    ball(cloth, S_FACE, tuple(F + V(0, 0, -0.035)), (0.045, 0.026, 0.06), TB, rings=4, sides=8)
    for s in (1, -1):
        ball(cloth, S_RUNE, tuple(F + V(s * 0.034, -0.024, 0.04)), (0.024, 0.012, 0.02), TB, rings=3, sides=6)
        tube(cloth, S_FACE, [tuple(F + V(s * 0.012, -0.03, 0.055)), tuple(F + V(s * 0.065, -0.022, 0.088))], [0.014, 0.008], TB, sides=5)
        S.spike(cloth, S_FACE, tuple(F + V(s * 0.026, -0.02, -0.07)), tuple(F + V(s * 0.03, -0.025, -0.13)), 0.012, TB)
    ball(cloth, S_RUNE, tuple(F + V(0, -0.026, -0.0)), (0.012, 0.01, 0.018), TB, rings=3, sides=5); ball(cloth, S_RUNE, tuple(F + V(0, -0.022, -0.055)), (0.03, 0.01, 0.01), TB, rings=3, sides=6)
    for i in range(n0, len(cloth.verts)): cloth.verts[i] = F + (cloth.verts[i] - F) * 1.4
    for dx, L in ((-0.06, 0.2), (0, 0.25), (0.06, 0.2)):
        p = V(dx, -0.25, 0.63)
        tube(cloth, S_HIDE, [tuple(p + V(0, 0, 0.06)), tuple(p + V(0, -0.005, -L * 0.5))], [0.014, 0.012], TB, sides=5)
        for q in (0.0, 0.35): ball(cloth, S_CLOTH, tuple(p + V(0, -0.003, -L * q)), 0.021, TB, rings=3, sides=6)
        for s in (-1, 0, 1): S.flap(cloth, S_HIDE, tuple(p + V(0, 0, -L * 0.5)), V(s * 0.35, 0, -1), V(1, 0, 0), L * 0.55, 0.035, TB, t=0.014)
    # ---- Gauntlets banded white with flared cuffs, dark gloves; boots banded white under shaggy fur ----
    tube(limb, S_BAND, [(el.x + 0.055, 0, el.z), (el.x + 0.12, 0, el.z), (wr.x - 0.02, 0, wr.z), (wr.x + 0.06, 0, wr.z)], [0.085, 0.078, 0.066, 0.07], W('lowerarm.l'), sides=9)
    ring = lambda x, r, q: tube(limb, S_RIM if q < 0.02 else S_STEEL, [(x, math.cos(a) * r, el.z + math.sin(a) * r) for a in np.linspace(0, 2 * math.pi, 13)], [q] * 13, W('lowerarm.l'), sides=6, cap_end=False)
    tube(limb, S_STEEL, [(el.x + 0.02, 0, el.z), (el.x + 0.1, 0, el.z)], [0.108, 0.085], W('lowerarm.l'), sides=9); ring(el.x + 0.02, 0.103, 0.016)
    ball(limb, S_GEM, (el.x + 0.06, 0, el.z + 0.092), (0.034, 0.034, 0.02), W('lowerarm.l'), rings=4, sides=7); ball(limb, S_GEM, (el.x + 0.06, -0.09, el.z), (0.03, 0.018, 0.03), W('lowerarm.l'), rings=4, sides=7)
    ball(limb, S_GLOVE, (hd.x + 0.015, 0, wr.z), (0.085, 0.075, 0.052), W('hand.l'), rings=5, sides=9)
    for o in LEGS: K.move_faces(o, lambda b, rc: S_GLOVE if b.startswith(('hand', 'wrist')) else None)
    boot(kn.z - 0.13, 0.092, 0.086, S_BAND, S_GLOVE, S_FUR, 0)
    for ring_, (z, L, r) in enumerate(((kn.z - 0.02, 0.17, 0.075), (kn.z - 0.055, 0.19, 0.09))):
        for i in range(11):
            a = 2 * math.pi * (i + ring_ * 0.5) / 11
            S.flap(limb, S_FUR, (kn.x + math.cos(a) * r * 0.75, kn.y + math.sin(a) * r * 0.75, z), V(math.cos(a) * 0.5, math.sin(a) * 0.5, -1), V(-math.sin(a), math.cos(a), 0), L + 0.025 * (i % 3), 0.075, W('lowerleg.l'), t=0.03, bend=V(-math.cos(a) * 0.035, -math.sin(a) * 0.035, 0))
else:
    # ---- A hide belt laced behind, a broad buckle; straps with square buckles above one elbow and one knee; claws ----
    G = [[(math.sin(a) * rx, 0.005 - math.cos(a) * ry, z - 0.035 * abs(math.sin(a))) for a in np.linspace(-math.pi, math.pi, 19)] for z, rx, ry in ((1.205, 0.205, 0.15), (1.15, 0.225, 0.17), (1.06, 0.22, 0.165))]
    plate(cloth, S_GLOVE, G, PB, t=0.02)
    round_(cloth, S_HIDE, 1.2, 0.215, 0.16, 0.017, PB, y=0.005)
    for k_ in (-1, 1): tube(cloth, S_GEM, [(k_ * 0.045 + 0.05, -0.18, 1.18), (k_ * 0.045 + 0.05, -0.185, 1.09)], [0.011, 0.011], PB, sides=4)
    for z in (1.18, 1.09): tube(cloth, S_GEM, [(0.0, -0.185, z), (0.1, -0.185, z)], [0.011, 0.011], PB, sides=4)
    for i in range(4): tube(cloth, S_FUR, [(-0.075 + 0.04 * i, 0.188, 1.17), (-0.055 + 0.04 * i, 0.19, 1.07)], [0.009, 0.009], PB, sides=4); tube(cloth, S_FUR, [(-0.055 + 0.04 * i, 0.188, 1.17), (-0.075 + 0.04 * i, 0.19, 1.07)], [0.009, 0.009], PB, sides=4)
    G = [[(math.sin(a) * 0.13, 0.0 - math.cos(a) * 0.13, 1.06 - 0.12 * abs(math.cos(a)) ** 3), (math.sin(a) * 0.05, -math.cos(a) * 0.1, 0.93)] for a in np.linspace(0, 2 * math.pi, 13)]
    plate(cloth, S_GLOVE, G, PB, t=0.015, flip=True)
    strap = Part('Skeleton_Straps')
    for bn, c, ax, r in (('upperarm.r', V(-(sh.x + 0.17), 0, sh.z), 'x', 0.056), ('upperleg.l', V(kn.x, kn.y, kn.z + 0.12), 'z', 0.066)):
        pts = [c + (V(0, math.cos(a), math.sin(a)) if ax == 'x' else V(math.cos(a), math.sin(a), 0)) * r for a in np.linspace(0, 2 * math.pi, 11)]
        tube(strap, S_HIDE, [tuple(p) for p in pts], [0.02] * 11, W(bn), sides=6, cap_end=False)
        f = c + V(0, -r - 0.018, 0); q = [f + V(x, 0, z) for x, z in ((-0.03, -0.03), (0.03, -0.03), (0.03, 0.03), (-0.03, 0.03), (-0.03, -0.03))]
        tube(strap, S_GEM, [tuple(p) for p in q], [0.009] * 5, W(bn), sides=4)
    strap.build()
    for i, dy in enumerate((-0.05, -0.016, 0.018, 0.05)): tube(limb, (0, 1), [(hd.x + 0.14, dy * 1.1, wr.z - 0.11), (hd.x + 0.155, dy * 1.15, wr.z - 0.16), (hd.x + 0.12, dy * 1.15, wr.z - 0.215)], [0.02, 0.014, 0.0], W('hand.l'), sides=5)
    ball(limb, (0, 1), (kn.x, kn.y - 0.045, kn.z + 0.02), (0.062, 0.05, 0.062), W('lowerleg.l'), rings=4, sides=8)
    # ---- Boots: tall, wide at the top, a rolled cuff, a strap at the ankle, a plate down the shin ----
    boot(kn.z - 0.12, 0.125, 0.092, S_FUR if KIND != 'd' else S_STEEL, S_STEEL if KIND in 'ac' else S_FUR, S_RIM if KIND != 'd' else S_FUR, 0.026)
    ring = [(an.x + math.cos(a) * 0.1, an.y + math.sin(a) * 0.1, an.z + 0.06) for a in np.linspace(0, 2 * math.pi, 13)]
    tube(limb, S_HIDE, ring, [0.022] * 13, W('lowerleg.l'), sides=6, cap_end=False)
    zt, zb = kn.z - 0.14, an.z + 0.09
    if KIND != 'd':
        def shin(f0, f1, rx, t): return [[(kn.x + math.sin(a) * (0.13 - 0.03 * f) * rx, kn.y + (an.y - kn.y) * f - math.cos(a) * (0.137 - 0.03 * f), zt + (zb - zt) * f - 0.02 * math.cos(a * 2)) for a in np.linspace(-1.0, 1.0, 7)] for f in np.linspace(f0, f1, 4)]
        G = shin(0.0, 1.0, 1.0, 0); plate(limb, S_STEEL, G, W('lowerleg.l'), t=0.02)
        for r in ([g[0] for g in G], [g[-1] for g in G], G[0], G[-1]): tube(limb, S_RIM, r, [0.012] * len(r), W('lowerleg.l'), sides=4)
        c = V(kn.x, kn.y + (an.y - kn.y) * 0.4 - 0.14, zt + (zb - zt) * 0.4)
        if KIND == 'a': tube(limb, S_RIM, [tuple(c + V(-0.06, 0.02, 0.09)), tuple(c + V(0, -0.01, 0.0)), tuple(c + V(0.06, 0.02, 0.09))], [0.011] * 3, W('lowerleg.l'), sides=4); tube(limb, S_RIM, [tuple(c), tuple(c + V(0, 0.03, -0.12))], [0.011] * 2, W('lowerleg.l'), sides=4)
        if KIND == 'c':
            for q in ([(-0.05, 0.06), (0, 0.085), (0.05, 0.06), (0.04, -0.03), (0, -0.07), (-0.04, -0.03), (-0.05, 0.06)], [(-0.025, 0.02), (0.0, -0.02), (0.025, 0.02)]): tube(limb, S_RUNE, [tuple(c + V(x, 0.01 + abs(x) * 0.3 - z * 0.05, z)) for x, z in q], [0.007] * len(q), W('lowerleg.l'), sides=4)
    else:
        for z, r in ((kn.z - 0.16, 0.135), (kn.z - 0.25, 0.122)):
            tube(limb, S_HIDE, [(kn.x + math.cos(a) * r, kn.y + math.sin(a) * r, z) for a in np.linspace(0, 2 * math.pi, 13)], [0.02] * 13, W('lowerleg.l'), sides=6, cap_end=False)
        c = V(kn.x, kn.y - 0.155, kn.z - 0.16); tube(limb, S_GEM, [tuple(c + V(x, 0, z)) for x, z in ((-0.035, -0.035), (0.035, -0.035), (0.035, 0.035), (-0.035, 0.035), (-0.035, -0.035))], [0.01] * 5, W('lowerleg.l'), sides=4)
        for a in np.linspace(0, 2 * math.pi, 7)[:-1]: S.spike(limb, S_GEM, (kn.x + math.cos(a) * 0.14, kn.y + math.sin(a) * 0.14, kn.z - 0.12), (kn.x + math.cos(a) * 0.185, kn.y + math.sin(a) * 0.185, kn.z - 0.105), 0.014, W('lowerleg.l'))
    if KIND != 'd':
        # ---- Bracers: a plate over the forearm, a rolled edge at each end ----
        G = [[(el.x + 0.05 + (wr.x - el.x - 0.05) * f, math.sin(a) * (0.108 - 0.028 * f), el.z + math.cos(a) * (0.108 - 0.028 * f)) for a in np.linspace(-2.0, 2.0, 9)] for f in np.linspace(0, 1, 4)]
        plate(limb, S_STEEL, G, W('lowerarm.l'), t=0.02, inner=S_HIDE)
        tube(limb, S_HIDE, [(el.x + 0.07, 0, el.z), (wr.x - 0.01, 0, wr.z)], [0.088, 0.066], W('lowerarm.l'), sides=8)
        for r in (G[0], G[-1], [g[0] for g in G], [g[-1] for g in G]): tube(limb, S_RIM, r, [0.015] * len(r), W('lowerarm.l'), sides=5)
        for f in (1, 2):
            for a in (-1.2, 0, 1.2):
                p = V(*G[f][4]); r = 0.108 - 0.028 * f / 3
                if KIND == 'c': continue
                ball(limb, S_GEM, (p.x, math.sin(a) * (r + 0.005), el.z + math.cos(a) * (r + 0.005)), 0.012, W('lowerarm.l'), rings=3, sides=5)
        if KIND == 'c':
            for a in (-1.1, 0.0, 1.1):
                q = [(0.1, a - 0.35), (0.35, a), (0.6, a - 0.3), (0.85, a + 0.1)]
                tube(limb, S_RUNE, [(el.x + 0.05 + (wr.x - el.x - 0.05) * f, math.sin(b) * (0.113 - 0.028 * f), el.z + math.cos(b) * (0.113 - 0.028 * f)) for f, b in q], [0.007] * 4, W('lowerarm.l'), sides=4)
        # ---- Shoulders ----
        if KIND == 'a':
            G = arch([(sh.x - 0.03, sh.z + 0.115, 0.13, 0.11), (sh.x + 0.045, sh.z + 0.14, 0.165, 0.14), (sh.x + 0.13, sh.z + 0.1, 0.175, 0.15), (sh.x + 0.19, sh.z + 0.02, 0.17, 0.14), (sh.x + 0.225, sh.z - 0.07, 0.155, 0.12)], sweep=88)
            plate(pauld, S_STEEL, G, PW, t=0.022, inner=S_HIDE)
            for r in (G[0], G[-1], [g[0] for g in G], [g[-1] for g in G]): tube(pauld, S_RIM, r, [0.017] * len(r), PW, sides=5)
            tube(pauld, S_HIDE, [V(*p) + V(-0.0, 0, 0.004) for p in G[1]], [0.016] * 7, PW, sides=5)
            for r in (2, 3):
                for j in (1, 2, 4, 5): ball(pauld, S_GEM, G[r][j], 0.014, PW, rings=3, sides=5)
        if KIND == 'b':
            for i, (x, z, L) in enumerate(((0.0, 0.1, 0.13), (0.07, 0.095, 0.135), (0.14, 0.07, 0.13))):
                G = arch([(sh.x + x - 0.03, sh.z + z, L * 0.95, 0.09), (sh.x + x + 0.03, sh.z + z + 0.012, L, 0.1), (sh.x + x + 0.075, sh.z + z - 0.025, L, 0.1)])
                plate(pauld, S_STEEL, G, PW, t=0.022, inner=S_HIDE); tube(pauld, S_RIM if i == 2 else S_STEEL, G[-1], [0.013] * 7, PW, sides=5)
            tube(pauld, S_HIDE, [(sh.x + 0.05, -0.16, sh.z - 0.06), (sh.x + 0.09, -0.06, sh.z - 0.07), (sh.x + 0.09, 0.06, sh.z - 0.07), (sh.x + 0.05, 0.16, sh.z - 0.06)], [0.02] * 4, PW, sides=5)
        if KIND == 'c':
            G = arch([(sh.x - 0.05, sh.z + 0.2, 0.15, 0.12), (sh.x + 0.05, sh.z + 0.225, 0.2, 0.17), (sh.x + 0.17, sh.z + 0.15, 0.215, 0.19), (sh.x + 0.25, sh.z + 0.0, 0.2, 0.17), (sh.x + 0.26, sh.z - 0.13, 0.17, 0.13)], sweep=88)
            plate(pauld, S_STEEL, G, PW, t=0.025, inner=S_HIDE)
            for r in (G[0], G[-1], [g[0] for g in G], [g[-1] for g in G]): tube(pauld, S_RIM, r, [0.02] * len(r), PW, sides=5)
            for s in (-1, 1):  # the carved curl
                c = V(sh.x + 0.18, s * 0.165, sh.z + 0.085); q = [c + V(math.cos(t) * r * 0.5, s * 0.035 - s * 0.55 * math.sin(t) * r, math.sin(t) * r) for t, r in zip(np.linspace(0, 9, 12), np.linspace(0.075, 0.014, 12))]
                tube(pauld, S_RUNE, [tuple(p) for p in q], [0.007] * 12, PW, sides=4)
            # a boar's head thrust out of the plate: snout, tusks curling up, lit eyes and nostrils
            c = V(sh.x + 0.23, 0, sh.z + 0.10)
            tube(pauld, S_RIM, [tuple(c + V(-0.03, 0, 0)), tuple(c + V(0.05, 0, 0.005)), tuple(c + V(0.12, 0, -0.01)), tuple(c + V(0.175, 0, -0.02))], [0.10, 0.092, 0.062, 0.052], PW, sides=8)
            ball(pauld, S_STEEL, tuple(c + V(0.178, 0, -0.018)), (0.018, 0.058, 0.05), PW, rings=4, sides=8)
            for s in (1, -1):
                ball(pauld, S_RUNE, tuple(c + V(0.196, s * 0.022, -0.012)), (0.008, 0.013, 0.017), PW, rings=3, sides=5)
                ball(pauld, S_RUNE, tuple(c + V(0.085, s * 0.062, 0.045)), (0.03, 0.018, 0.016), PW, rings=3, sides=6)
                S.spike(pauld, S_STEEL, tuple(c + V(-0.01, s * 0.075, 0.07)), tuple(c + V(-0.04, s * 0.115, 0.17)), 0.035, PW)
                tube(pauld, S_STEEL, [tuple(c + V(0.12, s * 0.05, -0.05)), tuple(c + V(0.145, s * 0.105, -0.05)), tuple(c + V(0.15, s * 0.135, 0.01)), tuple(c + V(0.135, s * 0.13, 0.085))], [0.024, 0.022, 0.016, 0.0], PW, sides=6)
    if KIND == 'a':  # ---- The cape: a purple collar, a pointed yoke, dark borders; a medal on each breast ----
        rows = [(1.78, 0.13, 0.1), (1.72, 0.225, 0.2), (1.5, 0.27, 0.275), (1.2, 0.29, 0.31), (0.9, 0.315, 0.345), (0.62, 0.34, 0.40)]
        G = [[(x * w, y - 0.09 * abs(x) ** 2.5 * (1.4 if i < 2 else 1) + 0.014 * math.cos(x * 9) * (i > 1), z) for x in np.linspace(-1, 1, 11)] for i, (z, w, y) in enumerate(rows)]
        w = [{'chest': 1.0} if i < 3 else {'chest': 0.6, 'hips': 0.4} if i == 3 else {'hips': 1.0} for i in range(6) for _ in range(11)]
        plate(cloth, S_CAPE, G, w, t=0.02, inner=S_RUNE if False else S_FUR, flip=True)
        G = [[(math.sin(a) * rx, 0.03 - math.cos(a) * ry, z) for a in np.linspace(0.9, 2 * math.pi - 0.9, 13)] for z, rx, ry in ((1.9, 0.155, 0.13), (1.8, 0.145, 0.12), (1.71, 0.2, 0.16))]
        plate(cloth, S_CLOTH, G, CB, t=0.02)
        for s in (1, -1): ball(cloth, S_HIDE, (s * 0.15, -0.13, 1.71), (0.045, 0.022, 0.045), CB, rings=4, sides=9); ball(cloth, S_GEM, (s * 0.15, -0.15, 1.71), (0.022, 0.012, 0.022), CB, rings=3, sides=6)
    if KIND == 'c':  # ---- The Vrykul's helm: a deep face-hugging cap, a brow ridge and nose guard, cheek plates, two horns standing up ----
        cy = hc.y + 0.008
        S.dome(helm, S_HIDE, (0, cy, BROW), (hr.x * 1.16, hr.y * 1.16, hi.z - BROW + 0.03), HB, rings=5, sides=14, cut=0.5, flare=1.03)
        tube(helm, S_GLOVE, [(math.cos(a) * hr.x * 1.2, cy + math.sin(a) * hr.y * 1.2, BROW + 0.005) for a in np.linspace(0, 2 * math.pi, 17)], [0.02] * 17, HB, sides=5, cap_end=False)
        tube(helm, S_GLOVE, [(0, cy + 0.1, hi.z + 0.02), (0, lo.y - 0.02, BROW + 0.07), (0, lo.y - 0.085, BROW - 0.03), (0, lo.y - 0.095, BROW - 0.14)], [0.02, 0.034, 0.036, 0.0], HB, sides=5)
        for s in (1, -1):
            G = [[(s * math.sin(a) * hr.x * g, cy - math.cos(a) * hr.y * g, z) for a in np.linspace(0.75, 2.2, 6)] for z, g in ((BROW, 1.17), (BROW - 0.09, 1.17), (BROW - 0.17, 1.1))]
            plate(helm, S_HIDE, G, HB, t=0.018, flip=s < 0)
            x0, z0 = s * hr.x * 0.95, BROW + 0.1
            tube(helm, S_HORN, [(x0, cy, z0), (x0 + s * 0.1, cy, z0 + 0.03), (x0 + s * 0.15, cy - 0.01, z0 + 0.12), (x0 + s * 0.13, cy - 0.02, z0 + 0.24), (x0 + s * 0.09, cy - 0.03, z0 + 0.33)], [0.055, 0.05, 0.04, 0.026, 0.0], HB, sides=8)
            for f, r in ((0.05, 0.058), (0.1, 0.052)): tube(helm, S_GLOVE, [(x0 + s * f, cy, z0 + f * 0.25), (x0 + s * (f + 0.018), cy, z0 + f * 0.25 + 0.008)], [r, r], HB, sides=8)

for p in (helm, cloth):
    if p.verts if hasattr(p, 'verts') else True:
        try: p.build()
        except Exception as e: print('EMPTY', p.name, e)
if not (KIND == 'd'):
    pauld.build(); pauld.name = 'Skeleton_Pauldron_R'; pauld.build(mirror=True)
limb.build(); limb.name = 'Skeleton_Gear_R'; limb.build(mirror=True)
for o in bpy.data.objects:
    if o.type == 'MESH' and o.name.endswith('_R'): o.data.name = o.name
# The eyes: red embers under the horned cap, pale green in the north.
for m in bpy.data.materials:
    if 'glow' in m.name and m.node_tree:
        for n in m.node_tree.nodes:
            for i in n.inputs:
                if i.name in ('Emission Strength', 'Strength'): i.default_value = 1.1
                if i.name in ('Emission Color', 'Base Color', 'Color') and i.type == 'RGBA' and not i.is_linked: i.default_value = (0.2, 1.0, 0.7, 1) if KIND else (1.0, 0.03, 0.02, 1)
K.finish_atlas(f'{NAME}_texture', f'{OUT}/{NAME}_texture.png')
if KIND:
    K.keep_rest(['hips', 'spine', 'chest', 'head', 'upperarm.l', 'upperarm.r', 'hand.l', 'hand.r', 'handslot.l', 'handslot.r'])
    K.rest_pose_apply('Skeleton', {'spine': 16, 'chest': 30, 'head': -40})
K.export('Skeleton', OUT, NAME)
