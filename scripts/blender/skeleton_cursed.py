# Builds the Cursed Mage of the Eastern Plaguelands (WoW display 11397; Steve, 2026-12-30: "Yes, all of them") on the bare skeleton
# (skeleton.blend, from skeleton.py), after WoW's own model, part by part:
#   - blue-white bones, a dark blue skull under a wisp of teal fire, teal light in its sockets;
#   - three dark steel plates lapped on each shoulder, the top one drawn out to a point, silver scrolls engraved on them;
#   - half a bronze breastplate edged in gold, rotted to strips, crimson rags under it, the ribs and spine bare below;
#   - a great engraved steel girdle coming down to a point, torn brown leather at the hips;
#   - a crimson cloth before him and a torn cloak behind, its collar standing up at the back of his skull;
#   - flared engraved cuffs over brown gloves laced in gold, brown boots under thick tan bindings.
# He holds nothing: he casts.
#
#   python scripts/blender/skeleton_cursed.py <dir with skeleton.blend> <out dir>
import bpy, math, sys, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gnollkit as K
from gnollkit import V, Part, rgb, ss, mix, paint, tube, ball, blade_geo, swatch_uv
import skelkit as S

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT = args[0], args[1]
os.makedirs(OUT, exist_ok=True)
NAME = 'skelmage_cursed'
rig, mat, B = S.open_skeleton(f'{SRC}/skeleton.blend', NAME, hide=['Skeleton_Sword', 'Skeleton_Loincloth'])
SW, SH = K.SW, K.SH
blotch = lambda amt=0.06: K.blotch(SH, SW, amt=amt)
W = lambda b: {b: 1.0}
lo, hi = S.bounds('Skeleton_Skull'); hc, hr = (lo + hi) / 2, (hi - lo) / 2

# ---- Bones gone blue, the skull darker ----
g = K.px[..., :3].mean(-1, keepdims=True); K.px[..., :3] = np.clip(g * np.array([0.84, 1.02, 1.14], np.float32) * 0.95, 0, 1)
for sw in ((1, 1),): r = K.rect(*sw); K.px[r[0], r[1], :3] *= np.array([0.42, 0.52, 0.6], np.float32)      # (the skull)
glow = K.glow(NAME + '_glow', (0.04, 0.62, 0.74), 0.75)
bpy.data.objects['Skeleton_Eyes'].data.materials[0] = glow

# ---- Swatches ----
PLATE, EDGE, RED, BRONZE, GOLD, HIDE, TAN = (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (2, 6), (2, 7)
ST_D, ST, ST_L = rgb(20, 27, 37), rgb(62, 76, 94), rgb(196, 210, 222)
def scrolls(u, v):      # silver scrolls: two curls turned to each other under a pointed arch
    k = np.zeros_like(u + v)
    for cx, s in ((0.3, 1), (0.7, -1)):
        dx, dy = (u - cx) * s, v - 0.45; r = np.hypot(dx, dy); th = np.arctan2(dy, dx)
        k = np.maximum(k, ss(0.2, 0.1, np.abs(np.mod(r / 0.13 - th / math.tau, 1) - 0.5)) * ss(0.23, 0.2, r))
    k = np.maximum(k, ss(0.035, 0.015, np.abs(v - (0.86 - 0.9 * np.abs(u - 0.5) ** 1.5))))
    return np.maximum(k, ss(0.03, 0.012, np.abs(u - 0.5)) * (v < 0.35))
def plate(u, v):
    k = scrolls(u, v); lit = mix(ST_D, ST, ss(0.0, 0.9, v)); lit = lit * (1 - 0.6 * scrolls(u + 0.015, v - 0.03) * (1 - k))
    return mix(lit, ST_L, k * 0.85) * blotch(0.08)
paint(PLATE, plate)
paint(EDGE, lambda u, v: mix(ST, rgb(222, 232, 240), ss(0.1, 0.8, v)) * blotch(0.06))
def red(u, v):
    fold = 0.5 + 0.5 * np.sin(u * 19 + 1.6 * np.sin(v * 5)); col = mix(rgb(96, 12, 38), rgb(190, 44, 82), fold); col = mix(col, rgb(232, 92, 122), ss(0.86, 1.0, fold) * 0.6)
    return mix(col, rgb(44, 4, 14), ss(0.3, 0.0, v) * 0.85) * blotch(0.1)
paint(RED, red)
def bronze(u, v):      # brown bronze, a gold line looped along its top and strips of gold hanging from it
    col = mix(rgb(44, 28, 26), rgb(122, 86, 70), ss(0.0, 0.9, v)) * (0.85 + 0.15 * np.sin(u * 60)); arch = 0.72 - 0.12 * np.abs(np.sin(u * math.pi * 3))
    k = np.maximum(ss(0.05, 0.02, np.abs(v - arch)), ss(0.04, 0.015, np.abs(v - 0.93))); k = np.maximum(k, ss(0.06, 0.02, np.abs(np.mod(u * 9, 1) - 0.5)) * (v < arch) * (v > 0.12) * 0.7)
    return mix(col, rgb(222, 184, 112), k * 0.9) * blotch(0.08)
paint(BRONZE, bronze)
paint(GOLD, lambda u, v: mix(rgb(120, 84, 40), rgb(238, 206, 140), ss(0.0, 0.9, v)) * blotch(0.07))
def hide(u, v):
    col = mix(rgb(40, 24, 26), rgb(112, 74, 68), ss(0.0, 0.9, v)); k = ss(0.05, 0.02, np.abs(np.abs(u - 0.5) - 0.3 * v)); return mix(col, rgb(206, 166, 96), k * 0.75) * blotch(0.1)
paint(HIDE, hide)
paint(TAN, lambda u, v: mix(rgb(86, 62, 36), rgb(206, 170, 112), ss(0.0, 0.9, v)) * (0.88 + 0.12 * np.sin(u * 40 + v * 12)) * blotch(0.08))

def sheet(part, sw, rows, bones, t=0.022, out=None, rim=None):      # a plate or a cloth: rows of points, top first, given a back `t` behind; `rim`: its lower edge corded
    n, c = len(rows), len(rows[0]); P = [V(*p) for r in rows for p in r]; mid = sum(P, V(0, 0, 0)) / len(P); O = V(*out) if out else None
    N = []
    for i in range(n):
        for j in range(c):
            a = P[min(i + 1, n - 1) * c + j] - P[max(i - 1, 0) * c + j]; b = P[i * c + min(j + 1, c - 1)] - P[i * c + max(j - 1, 0)]; q = a.cross(b); q = q.normalized() if q.length > 1e-6 else V(0, 0, 1); N.append(q)
    want = [(O if O else (p - mid)) for p in P]; flip = sum(a.dot(b) for a, b in zip(N, want)) < 0
    if flip: N = [-q for q in N]
    vs = P + [p - q * t for p, q in zip(P, N)]; m = n * c; F, U = [], []
    uv = lambda i, j: swatch_uv(sw, 0.03 + 0.94 * j / (c - 1), 0.97 - 0.94 * i / (n - 1))
    def add(ix, us): F.append(tuple(ix)); U.append(us)
    for i in range(n - 1):
        for j in range(c - 1):
            f = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; f = f[::-1] if flip else f
            add([a * c + b for a, b in f], [uv(a, b) for a, b in f]); add([m + a * c + b for a, b in f[::-1]], [swatch_uv(sw, 0.5, 0.05)] * 4)
    loop = [(0, j) for j in range(c)] + [(i, c - 1) for i in range(1, n)] + [(n - 1, j) for j in range(c - 2, -1, -1)] + [(i, 0) for i in range(n - 2, 0, -1)]
    for (a, b), (d, e) in zip(loop, loop[1:] + loop[:1]):
        f = [a * c + b, d * c + e, m + d * c + e, m + a * c + b]; add(f[::-1] if not flip else f, [uv(a, b)] * 4)
    part.add(vs, F, U, bones)
    if rim: tube(part, rim[0], [tuple(rows[-1][j]) for j in range(c)], [rim[1]] * c, bones, sides=5)
lin = np.linspace

# ---- The wisp of teal fire on his skull ----
fire = Part('Skeleton_C_Fire', glow)
for a, h, w in ((0.0, 0.34, 0.1), (1.3, 0.22, 0.08), (2.6, 0.26, 0.08), (3.7, 0.27, 0.08), (5.0, 0.2, 0.08)):
    base = (hc.x + math.sin(a) * hr.x * 0.45, hc.y + 0.05 - math.cos(a) * hr.y * 0.4, hi.z - 0.05)
    blade_geo(fire, (3, 7), base, V(math.sin(a) * 0.35, 0.35, 1), V(math.cos(a), math.sin(a), 0), h, w, t=0.045, bones=W('head'), bend=V(math.sin(a * 2) * 0.07, 0.12, 0))

# ---- Shoulders: three plates lapped, the top one drawn out and up to a point ----
pauld = Part('Skeleton_C_Pauldron_L'); sh = B['upperarm.l'][0]; PC = V(sh.x + 0.0, 0.0, sh.z + 0.0); PW = {'upperarm.l': 0.65, 'chest': 0.35}
for k, (r, z0, drop, reach, ry) in enumerate(((0.2, -0.09, 0.2, 0.35, 0.2), (0.2, -0.02, 0.13, 0.4, 0.22), (0.19, 0.05, 0.1, 0.5, 0.22))):      # (lowest first)
    rows = []
    for i in range(5):
        t = i / 4; row = []
        for j in range(9):
            u = j / 8 * 2 - 1; x = PC.x - 0.1 + reach * t * (1.0 - (0.62 if k == 2 else 0.32) * abs(u) ** 1.2) + 0.03 * k; y = u * ry * (0.75 + 0.3 * math.sin(t * math.pi * 0.7))
            z = PC.z + 0.1 + z0 + 0.05 * math.sin(t * math.pi) - (drop * t ** 1.6 if k < 2 else -0.1 * t ** 1.6 * (1 - abs(u)) + 0.1 * t * abs(u)) - 0.13 * abs(u) ** 2.2; row.append((x, y, z))
        rows.append(row)
    sheet(pauld, PLATE, rows, PW, t=0.026, out=(0.25, 0, 1), rim=(EDGE, 0.017))

# ---- The breast: half a bronze plate rotted to strips, rags under it, a mail collar ----
arm = Part('Skeleton_C_Armour'); clo, chi = V(0, 0, 1.44), V(0, 0, 1.73)
def chest(a, z, o=0.0): r = 0.235 + 0.03 * math.sin((z - 1.4) * 8) + o; return (math.sin(a) * r, -math.cos(a) * r * 0.74 - 0.015, z)
RAG = [0.0, 0.05, -0.01, 0.07, 0.02, 0.0, 0.06, 0.01, 0.05, -0.02, 0.06, 0.0, 0.04]
for flipb in (0, math.pi):
    A = lin(-1.52, 1.52, 13) + flipb
    sheet(arm, BRONZE, [[chest(a, 1.725 - 0.03 * math.cos((a - flipb) * 2) * (f == 0) - (1.725 - 1.50 - RAG[j] * 0.8) * f, 0.012) for j, a in enumerate(A)] for f in (0, 0.35, 0.7, 1.0)], W('chest'), t=0.03, out=(0, -1 if not flipb else 1, 0))
tube(arm, GOLD, [chest(a, 1.735, 0.012) for a in lin(-math.pi, math.pi, 21)], [0.02] * 21, W('chest'), sides=5, cap_end=False)
for a, L, w in ((-1.15, 0.36, 0.1), (-0.75, 0.24, 0.08), (0.72, 0.27, 0.08), (1.15, 0.36, 0.1), (2.3, 0.34, 0.13), (3.14, 0.3, 0.16), (-2.3, 0.34, 0.13)):      # the crimson rags hanging out from under it, the spine bare between
    p = chest(a, 1.56, -0.012); S.flap(arm, RED, p, V(-math.sin(a) * 0.12, math.cos(a) * 0.1, -1), V(math.cos(a), math.sin(a), 0), L, w, {'spine': 0.6, 'chest': 0.4}, t=0.016)

# ---- The girdle: a deep engraved plate before and behind, its foot drawn down to a point ----
def waist(a, z, o=0.0): r = 0.2 + o + 0.25 * max(0, 1.2 - z) * 0.35 + 0.3 * max(0, z - 1.2); return (math.sin(a) * r, -math.cos(a) * r * 0.82 + 0.01, z)
for flipb, dip in ((0, 0.17), (math.pi, 0.08)):
    A = lin(-1.56, 1.56, 13)
    top = lambda a: 1.25 + 0.045 * abs(a) / 1.56 - 0.02; bot = lambda a: 1.07 - dip * max(0, 1 - abs(a) / 1.1)
    sheet(arm, PLATE, [[waist(a + flipb, top(a) + (bot(a) - top(a)) * f, 0.05 + 0.045 * math.cos(a)) for a in A] for f in (0, 0.33, 0.66, 1)], W('hips'), t=0.03, out=(0, -1 if not flipb else 1, 0), rim=(EDGE, 0.018))
    tube(arm, EDGE, [waist(a + flipb, top(a), 0.05 + 0.045 * math.cos(a)) for a in A], [0.019] * 13, W('hips'), sides=5)
for s in (1, -1):      # torn leather at each hip, edged in gold
    rows = [[(s * (0.245 + 0.05 * f + 0.02 * math.cos(u * 1.4)), 0.0 + u * (0.13 + 0.03 * f), 1.13 - 0.25 * f - (0.05 if j % 2 else -0.02) * (f == 1)) for j, u in enumerate(lin(-1, 1, 6))] for f in (0, 0.5, 1)]
    sheet(arm, HIDE, rows, {'hips': 0.7, 'upperleg.l' if s > 0 else 'upperleg.r': 0.3}, t=0.022, out=(s, 0, 0), rim=(GOLD, 0.01))

# ---- The cloth before him, and the cloak: a collar standing behind his skull, torn at its foot and blown to one side ----
hem = lambda j, n, k: (0.1 if j % 2 else 0.0) + 0.05 * math.sin(j * 2.7 + k)
rows = [[(u * (0.14 + 0.04 * f) + 0.0, -0.19 - 0.075 * f - 0.022 * math.cos(u * 5) , 1.05 - 0.86 * f + (hem(j, 9, 0) if f == 1 else 0)) for j, u in enumerate(lin(-1, 1, 9))] for f in (0, 0.25, 0.5, 0.75, 1)]
sheet(arm, RED, rows, W('hips'), t=0.018, out=(0, -1, 0))
cloak = Part('Skeleton_C_Cloak')
rows = []
for f in (0, 0.2, 0.45, 0.7, 1):
    rows.append([(u * (0.2 + 0.17 * f) + 0.1 * f * f, 0.215 + 0.2 * f + 0.07 * math.sin(f * math.pi) - 0.05 * u * u * (1 - f) + 0.028 * math.cos(u * 8 + f * 2), 1.72 - 1.32 * f + (hem(j, 11, 1) * 1.5 if f == 1 else 0)) for j, u in enumerate(lin(-1, 1, 11))])
for r0, r1, b in ((rows[0:3], None, {'chest': 0.7, 'spine': 0.3}), (rows[2:5], None, W('hips'))): sheet(cloak, RED, r0, b, t=0.018, out=(0, 1, 0))
A = lin(-1.9, 1.9, 11); hz = hc.z
sheet(cloak, RED, [[(math.sin(a) * (hr.x * r), hc.y + math.cos(a) * (hr.y * r) * 0.95 + 0.03, z + (0.07 * (j % 2) - 0.12 * abs(a) / 1.9 if k == 0 else 0)) for j, a in enumerate(A)] for k, (r, z) in enumerate(((1.5, hz + 0.2), (1.34, hz + 0.02), (1.12, 1.74)))], {'chest': 1.0}, t=0.018, out=(0, 1, 0))

# ---- Gauntlets and boots ----
limb = Part('Skeleton_C_Limbs_L'); el, wr = B['lowerarm.l'][0], B['wrist.l'][0]; hb = B['hand.l']
L = wr.x - el.x
def round_(part, sw, axis, at, spec, bones, n=11, tip=0.0, ax2=None, t=0.02, rim=None):      # a cuff about a limb: (how far, how wide) from its flared end
    rows = []
    for k, (d, r) in enumerate(spec):
        rows.append([])
        for j in range(n):
            a = math.tau * j / (n - 1); q = d - (tip * max(0, math.cos(a)) ** 2 if k == len(spec) - 1 else 0)
            rows[-1].append((at.x + q, at.y - math.cos(a) * r, at.z + math.sin(a) * r) if axis == 'x' else (at.x + math.sin(a) * r, at.y - math.cos(a) * r, at.z + q))
    sheet(part, sw, rows, bones, t=t, rim=rim)
round_(limb, PLATE, 'x', V(wr.x, wr.y, wr.z), [(0.03, 0.075), (-0.09, 0.1), (-0.21, 0.15)], W('lowerarm.l'), tip=-0.0, rim=(EDGE, 0.014))
for a in (0.0, 1.57, 3.14, 4.71):      # the cuff's four points
    blade_geo(limb, EDGE, (wr.x - 0.17, wr.y - math.cos(a) * 0.143, wr.z + math.sin(a) * 0.143), V(-1, -math.cos(a) * 0.35, math.sin(a) * 0.35), V(0, math.sin(a), math.cos(a)), 0.13, 0.11, t=0.02, bones=W('lowerarm.l'), bend=V(0, 0, 0))
h0, h1 = hb[0], hb[1]
ball(limb, HIDE, tuple(h0 + (h1 - h0) * 1.15), (0.15, 0.095, 0.085), W('hand.l'), rings=6, sides=9)
tube(limb, GOLD, [(wr.x + 0.03, wr.y - math.cos(a) * 0.06, wr.z + math.sin(a) * 0.058) for a in lin(0, math.tau, 11)], [0.014] * 11, W('hand.l'), sides=5, cap_end=False)
kn, an, to = B['lowerleg.l'][0], B['foot.l'][0], B['toes.l'][0]; top = an.z + (kn.z - an.z) * 0.62
tube(limb, HIDE, [(kn.x, an.y, top), (an.x, an.y, an.z + 0.12), (an.x, an.y, an.z - 0.01)], [0.105, 0.095, 0.105], W('lowerleg.l'), sides=10)
for dz, r in ((0.0, 0.14), (-0.05, 0.148), (-0.1, 0.135)):      # the thick tan bindings round their tops
    tube(limb, TAN, [(kn.x + math.sin(a) * r * 0.9, an.y - math.cos(a) * r, top + dz + 0.018 * math.cos(a)) for a in lin(0, math.tau, 13)], [0.036] * 13, W('lowerleg.l'), sides=6, cap_end=False)
for z in (0.14, 0.19): tube(limb, GOLD, [(an.x + x, an.y - 0.105 + 0.02 * abs(x) / 0.05, z + abs(x) * 0.7) for x in (-0.055, 0, 0.055)], [0.011] * 3, W('lowerleg.l'), sides=5)
ball(limb, HIDE, (an.x, an.y - 0.13, 0.07), (0.13, 0.27, 0.1), W('foot.l'), rings=6, sides=10); ball(limb, PLATE, (an.x, an.y - 0.15, 0.125), (0.07, 0.1, 0.05), W('foot.l'), rings=5, sides=8)

for p in (fire, pauld, arm, cloak, limb): p.build()
pauld.build(mirror=True); limb.build(mirror=True)
K.finish_atlas(NAME + '_texture', f'{OUT}/{NAME}_texture.png')
K.export('Skeleton', OUT, NAME)
