# The warlocks' mounts, after WoW's own (rebuilt 2026-12-25, set beside large pictures of each): one lean, muscled horse on
# Quaternius's rig, every clip kept, and over it what makes it either.
#   Felsteed   bare, black-brown and veined; a ragged mane swept back, a long tail; hooves alight, fire streaking up its
#              shins, in its eyes and at its nostrils
#   Dreadsteed a demon: its head lapped in scales like a dragon's, two tall horns at the brow, a heavy one curling from
#              behind each jaw, spikes down its face, a burning beard; plates like cooling lava over its neck and croup, one
#              red one at its breast, a great horn swept back from either shoulder; cloven hooves, its mane all fire
# Everything's painted on one atlas, once for each (the same layout: the game swaps it, MOUNT_COATS in models.ts). What burns
# has a material of its own (`_glow`), lit by its own paint; the flames round it are the game's (`FIRES` in src/ui/mounts.ts).
#
#   python scripts/blender/felsteed.py <Horse.gltf> <out dir>
# writes <out>/mount_fel.glb and .blend, mount-fel_texture.png and mount-fel-dread_texture.png, and <out>/rarefelsteed.glb: the
# Felsteed again with a mob's clips, for the rare of its kind, Shleipnarr (scripts/rares/rares.txt)
import bpy, math, sys, os, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from elemkit import rgb, mix, ss, fbm, blob
from mountkit import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT = args[0], os.path.abspath(args[1])
R = random.Random(7)
rig = K.adopt(SRC, OUT, 'fel_Rig', 'AnimalArmature')
FUR, HAIR, HORN, FIRE, EAR, LEG, PLATE, RIM, SCALE, BREAST, TAIL, HOOF = range(1, 13)
B = lambda n: K.seg(n)
rad = math.radians
bez = lambda a, b, c, d, n=9: [a * (1 - t) ** 3 + b * 3 * t * (1 - t) ** 2 + c * 3 * t * t * (1 - t) + d * t ** 3 for t in (i / (n - 1) for i in range(n))]
def tube(mb, a, b, ra, rb, n=6, sx=1.0):
    a, b = V(a), V(b); n = max(n, math.ceil((b - a).length / (min(ra, rb) * 0.5)) + 1)
    for i in range(n): t = i / (n - 1); blob(mb, a.lerp(b, t), ra + (rb - ra) * t, sx, 1, 1)

# ---- The body: long-necked and lean, hollow at the flank, the muscle standing out at shoulder, breast and haunch ----
mb, mbo = K.family('fel_body', 0.035)
H = B('Head')[0]; HF = V((0, -0.6, -0.8)).normalized(); UP = HF.cross(X).normalized(); UP = UP if UP.z > 0 else -UP; HS = 1.2
hp = lambda f, x, u: H + (HF * f + X * x + UP * u) * HS
HQ = Y.rotation_difference(HF)
blob(mb, V((0, 1.2, 2.9)), 0.58, 1.02, 1.0, 0.95); blob(mb, V((0, 0.62, 2.8)), 0.55, 1.0, 1.2, 0.95); blob(mb, V((0, 0.0, 2.74)), 0.58, 1.0, 1.2, 1.0)
blob(mb, V((0, -0.65, 2.7)), 0.64, 0.98, 1.05, 1.1); blob(mb, V((0, -1.1, 2.72)), 0.6, 0.98, 0.95, 1.12); blob(mb, V((0, -1.02, 3.14)), 0.3, 0.8, 1.7, 0.8); blob(mb, V((0, -1.5, 2.52)), 0.42, 1.12, 0.85, 1.1)
tube(mb, (0, -1.35, 2.98), (0, -2.4, 4.16), 0.5, 0.27, 8, 0.7); blob(mb, V((0, -1.75, 3.72)), 0.3, 0.55, 1.0, 1.0)
for s in (1, -1):
    blob(mb, V((0.34 * s, -1.2, 2.62)), 0.42, 0.72, 0.95, 1.5); blob(mb, V((0.2 * s, -1.66, 2.42)), 0.27, 1, 0.9, 1.2)
    tube(mb, (0.4 * s, -1.33, 2.15), (0.42 * s, -1.4, 1.35), 0.235, 0.135); blob(mb, V((0.42 * s, -1.42, 1.24)), 0.155)
    tube(mb, (0.42 * s, -1.4, 1.12), (0.42 * s, -1.34, 0.4), 0.112, 0.118); blob(mb, V((0.42 * s, -1.38, 0.34)), 0.145)
    blob(mb, V((0.34 * s, 1.12, 2.66)), 0.52, 0.74, 1.1, 1.3); blob(mb, V((0.36 * s, 1.42, 2.3)), 0.36, 0.72, 1.0, 1.2)
    tube(mb, (0.42 * s, 1.12, 2.1), (0.42 * s, 1.8, 1.48), 0.3, 0.145); blob(mb, V((0.42 * s, 1.86, 1.4)), 0.15, 1, 1.2, 1.15)
    tube(mb, (0.42 * s, 1.84, 1.3), (0.42 * s, 1.8, 0.42), 0.115, 0.12); blob(mb, V((0.42 * s, 1.76, 0.34)), 0.145)
    blob(mb, hp(0.2, 0.09 * s, -0.17), 0.21 * HS, 0.62, 1.15, 1.0, HQ)
    blob(mb, hp(0.3, 0.13 * s, 0.13), 0.09 * HS, 0.8, 1.6, 0.8, HQ)   # (the brow over each eye)
    blob(mb, hp(1.03, 0.09 * s, 0.03), 0.085 * HS, 0.9, 1.3, 0.9, HQ)  # (its nostrils, flared)
blob(mb, hp(0.02, 0, 0), 0.24 * HS, 0.85, 1.15, 0.95, HQ); blob(mb, hp(0.3, 0, 0.05), 0.2 * HS, 0.9, 1.5, 0.95, HQ); blob(mb, hp(0.66, 0, 0.0), 0.145 * HS, 0.88, 2.2, 1.0, HQ)
blob(mb, hp(1.02, 0, -0.04), 0.15 * HS, 1.0, 1.05, 1.0, HQ); blob(mb, hp(0.6, 0, -0.17), 0.1 * HS, 0.85, 2.6, 0.85, HQ); blob(mb, hp(0.98, 0, -0.18), 0.095 * HS, 1, 1.1, 0.9, HQ)
bpy.context.view_layer.update()
body = K.to_mesh(mbo, 'fel_body', 0.03, 0.055, 3)
print('BODY', K.tris(body))
NODEF = [b for b in rig.data.bones if b.name.startswith(('PoleTarget', 'IK'))]
for b in NODEF: b.use_deform = False
bpy.ops.object.select_all(action='DESELECT'); body.select_set(True); rig.select_set(True); bpy.context.view_layer.objects.active = rig
bpy.ops.object.parent_set(type='ARMATURE_AUTO')
for b in NODEF: b.use_deform = True
if not body.vertex_groups: raise SystemExit('bone heat failed')
bpy.context.view_layer.objects.active = body
bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL', limit=4); bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
body.modifiers.clear(); body.parent = None
skin = Skin([body], 'Tail'); HW = [('Head', 1.0)]; BONES = {b.name for b in rig.data.bones}
plain, epic, both = Part('tack_plain'), Part('tack_epic'), Part('fel_both')
LEGS = [(x * s, y, f'{f}.{n}', f'{l}.{n}') for x, y, f, l in ((0.42, -1.42, 'FF', 'FrontLowerLeg'), (0.42, 1.7, 'FFB', 'BackLowerLeg')) for s, n in ((1, 'L'), (-1, 'R'))]

def tongue(part, c, d, ln, wide, w, bend=V((0, 0, 0)), pid=FIRE, thin=0.4, g0=0.0, g1=1.0, nref=None, sides=6):
    """A tongue of fire (or a tuft): broad and flat at the root, licking to a point."""
    path(part, curve(c, d, ln, bend, 5), [wide * k for k in (0.8, 1.0, 0.72, 0.36, 0.0)], nref or (X if abs(d.normalized().x) < 0.7 else Y), pid, w, thin, sides, g0, g1)
def horn(part, pts, r, w=None, sides=8, power=0.7):
    n = len(pts); path(part, pts, [r * (1 - i / (n - 1)) ** power * (1.07 if i % 2 else 0.95) + 0.004 for i in range(n - 1)] + [0.0], X, HORN, w or HW, sides=sides, g0=0.0, g1=1.0)
def round_(p0, p1, A, up=None):
    p0, p1 = V(p0), V(p1); ax = (p1 - p0).normalized(); u = V(up) if up is not None else X.cross(ax); u = (u - ax * u.dot(ax)).normalized(); u = u if up is not None or u.z > 0 else -u; side = u.cross(ax).normalized(); side = side if side.x > 0 or up is not None else -side
    def at(s, t): q = rad((A(s, t) if callable(A) else A) * (2 * t - 1)); return p0.lerp(p1, s), u * math.cos(q) + side * math.sin(q)
    return at

# ---- What both have: fire at the eyes and nostrils, licking round the fetlocks ----
for s in (1, -1):
    d = (X * s * 0.9 + UP * 0.2).normalized(); h = skin.cast(hp(0.34, 0.1 * s, 0.05) + d * 0.9, -d)
    ball(both, h[0] - h[1] * 0.01, 0.1, FIRE, HW, (0.5, 1.35, 0.75), HQ, 10, 6, 0.15)
    d = (X * s * 0.75 + HF * 0.6 + UP * 0.2).normalized(); h = skin.cast(hp(1.04, 0.05 * s, 0.03) + d * 0.7, -d)
    ball(both, h[0] - h[1] * 0.03, 0.06, FIRE, HW, (0.65, 1.3, 0.75), HQ, 8, 5, 0.42)
for q, (x, y, f, l) in enumerate(LEGS):
    for k in range(7):
        a = TAU * (k + 0.6 * R.random()) / 7; d = V((math.cos(a), math.sin(a), 0)); c = V((x, y + 0.05, 0.3)) + d * 0.15
        tongue(both, c, Z + d * 0.1 + Y * 0.14, R.uniform(0.3, 0.8), 0.062, [(l, 0.7), (f, 0.3)], -d * 0.1 + Y * 0.08, thin=0.4, g0=0.05, g1=0.85, nref=d)

# ---- The Felsteed's own ----
CREST = [hp(-0.02, 0, 0.2), V((0, -2.12, 4.28)), V((0, -1.78, 4.0)), V((0, -1.42, 3.62)), V((0, -1.02, 3.38))]
def crest(t): t *= len(CREST) - 1; i = min(int(t), len(CREST) - 2); return CREST[i].lerp(CREST[i + 1], t - i)
for row, (m, side, ln) in enumerate(((15, 0.0, 0.62), (14, 0.55, 0.66), (14, -0.55, 0.66))):   # the mane: ragged, swept back off the crest
    for k in range(m):
        t = (k + 0.5 * (row > 0)) / m; p, _, w = skin.near(crest(t)); q = (crest(min(1, t + 0.04)) - crest(max(0, t - 0.04))).normalized(); out = q.cross(X); out = out if out.z > 0 else -out
        z = 0.6 + 0.4 * math.sin(math.pi * min(1, 0.15 + t)); tongue(plain, p - out * 0.07, out * (0.85 - 0.45 * abs(side)) + X * side + q * R.uniform(0.6, 1.0), ln * z * R.uniform(0.85, 1.2), 0.13, w, -Z * 0.22 + q * 0.1, HAIR, 0.4, nref=X if not side else (X * (1 if side > 0 else -1) + out * 0.6))
for x in (0.0, 0.07, -0.07): tongue(plain, hp(-0.04, x, 0.2), HF * 0.8 + UP * 0.4 + X * x * 2, 0.42, 0.08, HW, -UP * 0.35, HAIR, 0.4, nref=UP)
TB = [f'Tail{i}' for i in range(1, 8)]; tp = [B(b)[0] for b in TB] + [B('Tail7')[1]]
tw = lambda i: [(TB[max(0, i - 1)], 0.5), (TB[min(i, 6)], 0.5)] if i else [(TB[0], 1.0)]
path(plain, tp[:8] + [tp[7] + V((0, 0.05, -0.5))], [0.1, 0.12, 0.16, 0.2, 0.22, 0.2, 0.15, 0.08, 0.0], Y, HAIR, [tw(min(i, 7)) for i in range(9)], flat=0.75, sides=8)
for i in range(26):   # (its long ragged ends, falling almost to the ground)
    k = 2 + i % 6; a = i * 2.4; tongue(plain, tp[k] + V((0.11 * math.cos(a), 0.09 * math.sin(a), 0)), -Z + Y * R.uniform(0.0, 0.35) + X * 0.18 * math.cos(a), R.uniform(0.6, 0.85), 0.085, tw(min(k, 7)), Y * 0.1, HAIR, 0.45, g0=0.2)
for s in (1, -1): path(plain, curve(hp(-0.03, 0.12 * s, 0.17), X * s * 0.25 + Z * 0.97, 0.36, V((0, 0, 0)), 6), [0.045, 0.08, 0.09, 0.075, 0.04, 0.0], HF, EAR, HW, flat=0.45, sides=8)
for s in (1, -1):   # its eyes' fire, up over the brow
    d = (X * s * 0.9 + UP * 0.2).normalized(); h = skin.cast(hp(0.34, 0.1 * s, 0.05) + d * 0.9, -d)
    for a, ln in ((0.0, 0.46), (0.35, 0.3), (-0.3, 0.26)): tongue(plain, h[0] + d * 0.02, UP * 0.55 - HF * (0.85 + a) + X * s * 0.16, ln, 0.06, HW, V((0, 0, 0.05)), thin=0.5, g0=0.05, g1=0.9)
for (x, y, f, l) in LEGS:   # hooves broad at the ground, white-hot
    c = V((x, y, 0)); w = [(f, 1.0)]
    rings = [(0.36, 0.135, 0.02), (0.27, 0.175, 0.0), (0.13, 0.225, -0.05), (0.0, 0.275, -0.1)]; vs, gs, n = [], [], 14
    for i, (z, r, dy) in enumerate(rings):
        for j in range(n): a = TAU * j / n; vs.append(c + V((math.sin(a) * r, -math.cos(a) * r * (1.22 if math.cos(a) > 0 else 0.95) + dy, z + (0.09 * (j % 2) if i == 0 else 0)))); gs.append((0.42, 0.25, 0.08, 0.0)[i])
    plain.add(vs, [(i * n + j, i * n + (j + 1) % n, i * n + n + (j + 1) % n, i * n + n + j) for i in range(3) for j in range(n)] + [tuple(range(3 * n, 4 * n))], FIRE, gs, w)

# ---- The Dreadsteed's own ----
for (x, y, f, l) in LEGS:   # cloven: two toes, long and sharp, a cleft between
    w = [(f, 1.0)]
    K.lathe(epic, V((x, y + 0.02, 0.16)), Z, [(0, 0.2), (0.1, 0.185), (0.2, 0.15), (0.24, 0.1)], FIRE, w, sides=12, g=lambda j, k: (0.1, 0.28, 0.42, 0.5)[j])
    for s in (1, -1):
        out, L_ = V((0.16 * s, -1, 0)).normalized(), 0.62; n = 6; vs, gs, fs = [], [], []; side = V((-out.y, out.x, 0)) * (-1 if s < 0 else 1)
        if side.x * s < 0: side = -side
        for i in range(n):   # (rings along the toe: a wedge, steep outside, sheer at the cleft)
            t = i / (n - 1); c = V((x + 0.012 * s, y + 0.2, 0)) + out * L_ * t; hgt = 0.27 * (1 - t) ** 0.6 + 0.012; wd = 0.25 * (math.sin(math.pi * (0.32 + 0.66 * t))) + 0.004
            for a, b, g in ((0, 0, 0.0), (1, 0, 0.0), (0.72, 0.6, 0.12), (0.2, 1.0, 0.3), (0.0, 0.85, 0.3)): vs.append(c + side * wd * a + Z * hgt * b); gs.append(g * (1 - 0.6 * t))
        fs = [(i * 5 + j, i * 5 + (j + 1) % 5, i * 5 + 5 + (j + 1) % 5, i * 5 + 5 + j) for i in range(n - 1) for j in range(5)] + [tuple(range(5)), tuple(range(5 * n - 5, 5 * n))]
        epic.add(vs, fs, FIRE, gs, w)
def scale(o, d, back, ln, wd, lift, w, off=0.0, pid=SCALE):
    """One scale on the head: a thick kite, its root forward, its point lifted off the skin behind it."""
    h = skin.cast(o + d * 1.4, -d, 1.6)
    if not h: return
    p, nn = h[0] + h[1] * off, (h[1] * 0.6 + d * 0.4).normalized(); t = (back - nn * back.dot(nn)).normalized(); sd = nn.cross(t).normalized(); vs, gs = [], []
    P = [(-0.35, 0.0, 0.0, 0.1), (0.0, 0.5, 0.015, 0.35), (0.4, 0.42, lift * 0.55, 0.7), (0.4, -0.42, lift * 0.55, 0.7), (0.0, -0.5, 0.015, 0.35), (1.0, 0.0, lift, 1.0), (0.25, 0.0, lift * 0.5 + 0.05, 0.75)]
    for a, b, c, g in P: vs.append(p + t * ln * a + sd * wd * b + nn * (c + 0.02)); gs.append(g)
    for a, b, c, g in P[:6]: vs.append(p + t * ln * a * 0.98 + sd * wd * b * 0.96 + nn * (c - 0.045)); gs.append(0.05)
    ring = (0, 1, 2, 5, 3, 4); fs = [(ring[i], ring[(i + 1) % 6], 6) for i in range(6)] + [(ring[(i + 1) % 6], ring[i], ring[i] + 7, ring[(i + 1) % 6] + 7) for i in range(6)] + [tuple(i + 7 for i in ring[::-1])]
    epic.add(vs, fs, pid, gs, w)
for i, f in enumerate((0.98, 0.84, 0.7, 0.55, 0.39, 0.22, 0.05)):   # lapped from its nose to its poll
    fs_ = (0, 48, 92, 132) if i % 2 == 0 else (24, 70, 113, 150)
    for a in fs_:
        for s in ((1, -1) if a else (1,)):
            if a in (48, 70) and f in (0.39, 0.22) and a == (48 if f == 0.39 else 70): continue   # (clear of its eyes)
            d = (UP * math.cos(rad(a)) + X * s * math.sin(rad(a))).normalized(); z = 0.82 + 0.5 * (1 - f); scale(hp(f, 0, -0.03), d, -HF, 0.3 * z, 0.27 * z, 0.1 * z, HW)
for s in (1, -1):
    horn(epic, bez(hp(0.08, 0.13 * s, 0.16), hp(-0.1, 0.17 * s, 0.6), hp(-0.42, 0.26 * s, 0.85), hp(-0.8, 0.27 * s, 1.0), 12), 0.125)          # tall, at the brow
    horn(epic, bez(hp(0.02, 0.2 * s, -0.12), hp(-0.2, 0.55 * s, 0.0), hp(-0.6, 0.72 * s, 0.05), hp(-0.42, 0.84 * s, -0.5), 13), 0.185, power=0.5)  # heavy, curling from behind the jaw
    horn(epic, bez(hp(0.3, 0.17 * s, 0.13), hp(0.26, 0.28 * s, 0.32), hp(0.2, 0.38 * s, 0.5), hp(0.1, 0.44 * s, 0.68), 8), 0.075)
    horn(epic, bez(hp(0.5, 0.15 * s, -0.02), hp(0.52, 0.3 * s, 0.04), hp(0.48, 0.42 * s, 0.14), hp(0.38, 0.52 * s, 0.24), 8), 0.065)
for f, ln in ((0.3, 0.52), (0.52, 0.4), (0.74, 0.27)):   # spikes down its face, thrust out
    h = skin.cast(hp(f, 0, 2), -UP, 4); horn(epic, curve(h[0], UP * 0.9 + HF * 0.42, ln, -HF * 0.1, 7), 0.075)
for i in range(9): x = (i % 3 - 1) * 0.07; h = hp(0.98 - 0.16 * (i // 3), x, -0.24); tongue(epic, h, -UP * 0.6 - Z * 0.7 + Y * 0.12 + X * x, R.uniform(0.32, 0.52), 0.05, HW, Y * 0.1, TAIL, 0.6, g0=0.35)   # the beard
for s in (1, -1): path(epic, [hp(f, x * s, u) for f, x, u in ((1.1, 0.0, -0.13), (1.1, 0.1, -0.12), (0.98, 0.145, -0.11), (0.82, 0.135, -0.1), (0.72, 0.1, -0.09))], [0.022, 0.03, 0.03, 0.022, 0.0], UP, FIRE, HW, sides=6, g0=0.3, g1=0.7)   # its mouth, alight inside
G = lambda s, t: 0.75 - 0.4 * abs(2 * t - 1) ** 1.4
nk0, nk1 = V((0, -1.15, 2.95)), V((0, -2.33, 4.12))
def plate(p0, p1, A, lift, rim=RIM, rows=5, base=0.05):   # (cut round at the sides, its hind edge standing off the one behind)
    shell(epic, skin, round_(p0, p1, lambda s, t: A * (0.8 + 0.2 * math.sin(math.pi * clamp(s * 0.8 + 0.15)))), rows, 16, lambda s, t: base + lift * (1 - s), 0.06, PLATE, g=G, rim=rim, rw=0.055)
for a, b, A in ((0.0, 0.42, 104), (0.3, 0.68, 108), (0.6, 0.95, 112)): plate(nk0.lerp(nk1, a), nk0.lerp(nk1, b), A, 0.17)
bk = lambda y: V((0, y, 2.72))
plate(bk(1.08), bk(0.42), 88, 0.16); plate(bk(1.72), bk(0.92), 84, 0.16)
shell(epic, skin, lambda s, t: (V((0, -1.0, 2.95 - 0.9 * s)), V((math.sin(rad(42 * (2 * t - 1) * (1 - 0.8 * s ** 1.6))), -math.cos(rad(42 * (2 * t - 1) * (1 - 0.8 * s ** 1.6))), 0.0))), 7, 12, lambda s, t: 0.06, 0.05, BREAST, g=lambda s, t: 0.9 - 0.7 * s, rim=RIM, rw=0.06)
for s in (1, -1):
    h = skin.cast(V((3 * s, -1.18, 2.92)), -X * s); w = h[2]; p = h[0] - X * s * 0.1
    horn(epic, bez(p, p + V((0.42 * s, 0.02, 0.05)), p + V((0.72 * s, 0.42, 0.62)), p + V((0.86 * s, 0.95, 1.38)), 13), 0.2, w, 9, 0.62)
    h = skin.cast(V((3 * s, -1.42, 2.62)), -X * s); p = h[0] - X * s * 0.06; horn(epic, bez(p, p + V((0.22 * s, -0.12, 0.0)), p + V((0.42 * s, -0.22, 0.12)), p + V((0.52 * s, -0.34, 0.42)), 8), 0.1, h[2])
    h = skin.cast(V((3 * s, 1.5, 2.98)), -X * s); p = h[0] - X * s * 0.06; horn(epic, bez(p, p + V((0.12 * s, 0.1, 0.06)), p + V((0.2 * s, 0.28, 0.16)), p + V((0.22 * s, 0.5, 0.38)), 7), 0.085, h[2])
for k in range(20):   # its mane: fire off the crest, blown back
    t = (k + 0.5) / 20; p, _, w = skin.near(crest(t)); q = (crest(min(1, t + 0.04)) - crest(max(0, t - 0.04))).normalized(); out = q.cross(X); out = out if out.z > 0 else -out
    tongue(epic, p + out * 0.05 + X * 0.06 * (k % 3 - 1), out + q * R.uniform(0.1, 0.5), R.uniform(0.4, 0.95), R.uniform(0.09, 0.15), w, q * R.uniform(0.2, 0.5) + X * R.uniform(-0.12, 0.12), thin=0.6, g0=0.05, g1=1.0)
path(epic, tp[:7], [0.09, 0.105, 0.12, 0.12, 0.1, 0.07, 0.0], Y, TAIL, [tw(i) for i in range(7)], flat=0.75, sides=8, g0=0.0, g1=0.6)
for i in range(20):
    k = 2 + i % 4; a = i * 2.4; tongue(epic, tp[k] + V((0.06 * math.cos(a), 0.06 * math.sin(a), 0)), -Z + Y * R.uniform(0.1, 0.4) + X * 0.2 * math.cos(a), R.uniform(0.5, 0.72), 0.06, tw(k), Y * 0.08, TAIL, 0.5, g0=0.12 * k - 0.1, g1=1.0)

# ---- Paint: one layout, each its own atlas ----
objs = dict(body=body, both=both.build(), plain=plain.build(), epic=epic.build())
parts = list(objs.values()); print('TRIS', {k: K.tris(o) for k, o in objs.items()})
K.AO_DIST = 0.4; K.POS = 0.095; K.RES = 1024
Bk = K.bake(parts, ao=False)
def shade_of(with_, without):   # (each one's own shadows: the plates' aren't on the Felsteed's back)
    without.hide_render = True; im = bpy.data.images.new('_ao', K.RES, K.RES, float_buffer=True); im.colorspace_settings.name = 'Non-Color'
    mat = bpy.data.materials.new('_ao'); mat.use_nodes = True; t = mat.node_tree.nodes.new('ShaderNodeTexImage'); t.image = im; mat.node_tree.nodes.active = t; bpy.ops.object.select_all(action='DESELECT')
    for o in with_: o.data.materials.clear(); o.data.materials.append(mat); o.select_set(True)
    bpy.context.view_layer.objects.active = with_[0]; K.scene.world = K.scene.world or bpy.data.worlds.new('_w'); K.scene.world.light_settings.distance = K.AO_DIST; K.scene.cycles.samples = 32
    bpy.ops.object.bake(type='AO'); without.hide_render = False; a = np.array(im.pixels[:], np.float32).reshape(K.RES, K.RES, 4)[..., 0]; bpy.data.materials.remove(mat); return K.box(a, 3)[..., None]
AO = {'mount-fel': shade_of([body, objs['both'], objs['plain']], objs['epic']), 'mount-fel-dread': shade_of([body, objs['both'], objs['epic']], objs['plain'])}
for v in body.data.vertices:   # (its shins take the burning material; marked after the bake, which would blend the two ids where they meet)
    if v.co.z < 1.9: body.data.attributes['pid'].data[v.index].value = LEG
pid, tip, pos, nrm = Bk['pid'], Bk['grad'][..., None], Bk['pos'], Bk['nrm']
z, up = pos[..., 2:3], nrm[..., 2:3]; onleg = (pid == FUR)[..., None] & (z < 1.9)
n1 = fbm(pos + 9.0, 1.3, 3, 1)[..., None]; n2 = fbm(pos * np.array([3, 0.9, 3], np.float32), 3.0, 3, 2)[..., None]; n3 = fbm(pos * np.array([1, 0.6, 1], np.float32), 3.4, 3, 5)[..., None]
streak = fbm(pos * np.array([1.0, 1.0, 0.05], np.float32) + 3.0, 13.0, 2, 3)[..., None]   # (long tongues up the shin)
cell = K.cells(pos, 5.0, 4)
ax_ = np.concatenate([np.abs(pos[..., 0:1]), pos[..., 1:3]], -1); near_ = lambda c, r: ss(r, 0.1 * r, np.linalg.norm((ax_ - np.array(c, np.float32)) * np.array([0.5, 1, 1], np.float32), axis=-1))[..., None]
muscle = np.max([near_((0.6, -1.22, 2.78), 0.5), near_((0.6, 1.3, 2.75), 0.55), near_((0.6, -0.15, 2.85), 0.5), near_((0.3, -1.95, 3.45), 0.5), near_((0.5, -1.35, 2.0), 0.3), near_((0.5, 1.3, 2.05), 0.34)], 0)
hollow = np.max([near_((0.6, -0.72, 2.6), 0.3), near_((0.5, 0.72, 2.5), 0.36), near_((0.3, -1.5, 3.05), 0.3)], 0)
def tongues(top):   # fire up each shin: pointed tongues side by side round it, each its own height
    yc = np.where(pos[..., 1] < 0.4, np.interp(z[..., 0], (0.4, 1.12, 1.35, 2.1), (-1.34, -1.4, -1.4, -1.33)), np.interp(z[..., 0], (0.42, 1.3, 1.48, 2.1), (1.8, 1.84, 1.8, 1.12)))
    a = np.arctan2(pos[..., 1] - yc, np.abs(pos[..., 0]) - 0.42) / TAU * 7 + 0.3 * np.sin(z[..., 0] * 7) + 40; k = np.floor(a).astype(int); u = np.abs(a - k - 0.5) * 2
    lat = np.random.default_rng(3).random(256); high = lat[(k % 7 + 7 * (pos[..., 0] > 0) + 14 * (pos[..., 1] > 0.4)) % 256] * 0.62 + 0.38
    return ((1 - np.clip((z[..., 0] - 0.42) / ((top - 0.42) * high), 0, 1)) ** 0.75 * 1.12 - u)[..., None]
def ramp(t, stops):
    out = np.ones(t.shape[:-1] + (3,), np.float32) * stops[0][1]
    for (a, ca), (b, cb) in zip(stops, stops[1:]): out = np.where(t > a, mix(ca, cb, np.clip((t - a) / (b - a), 0, 1)), out)
    return out
HOT = [(0.0, rgb(255, 244, 190)), (0.22, rgb(255, 214, 92)), (0.5, rgb(255, 142, 26)), (0.78, rgb(226, 62, 10)), (1.0, rgb(120, 18, 6))]
def paint(P, ao):
    st = np.clip((n2 - 0.5) * 2.4, -1, 1); lit = ss(-0.75, 0.75, up + (n1 - 0.5) * 0.9)
    fur = mix(P['dark'], P['coat'], lit) * (1 + 0.14 * st); fur = mix(fur, P['lit'], ss(0.45, 1.0, up + (n1 - 0.5) * 1.3) * 0.55)
    fur = mix(fur, P['lit'], muscle * 0.5) * (1 - 0.3 * hollow)
    if P['scaly']: fur = fur * (0.32 + 0.9 * ss(0.0, 0.1, cell)) + P['lit'] * 0.16 * ss(0.05, 0.16, cell) * lit
    else: fur = mix(fur, P['vein'], ss(0.012, 0.002, np.abs(n3 - 0.5)) * 0.34 * ss(0.5, 0.62, n1))   # (veins under the hide)
    top = P['high']; hgt = np.clip((z - 0.34) / (top - 0.34), 0, 1); burn = ss(-0.05, 0.07, tongues(top))   # (solid at the fetlock, thinning to tongues)
    leg = mix(fur * (1 - 0.35 * ss(0.8, 0.2, hgt)), ramp(np.clip(hgt * 1.05 + 0.06, 0, 1), HOT), burn); leg = np.where(burn > 0.05, leg, mix(leg, rgb(120, 26, 8), ss(0.95, 0.2, hgt) * 0.4))
    strand = 0.5 + 0.5 * np.sin(fbm(pos, 9.0, 2, 8)[..., None] * 30)
    hair = mix(P['hair'][0], P['hair'][1], np.clip(tip * 0.7 + st * 0.3 + up * 0.2 + strand * 0.12, 0, 1))
    ring = 0.5 + 0.5 * np.sin(tip * 34); hrn = mix(rgb(44, 34, 36), rgb(176, 158, 150), np.clip(tip * 0.95 + 0.12 * st, 0, 1)) * (0.72 + 0.36 * ring)
    # plates of cooling lava: molten orange, scorched dark in broken strokes inside the border
    mol = mix(rgb(140, 30, 8), rgb(250, 104, 18), np.clip(tip * 1.1 + (n1 - 0.5) * 0.9, 0, 1)); mol = mix(mol, rgb(255, 150, 40), ss(0.62, 0.9, tip + (n1 - 0.5) * 0.8) * 0.5); scorch = ss(0.585, 0.63, fbm(pos * np.array([1, 2.2, 0.8], np.float32), 5.5, 2, 12)[..., None]); mol = mix(mol, rgb(58, 16, 12), scorch * 0.75)
    rim = mix(rgb(120, 40, 10), rgb(246, 142, 38), np.clip(up * 0.5 + 0.55 + 0.2 * st, 0, 1))
    red = mix(rgb(44, 8, 8), rgb(178, 30, 14), np.clip(tip * 1.1 + (streak - 0.5) * 0.9, 0, 1))
    scl = mix(rgb(34, 20, 26), rgb(116, 78, 84), np.clip(tip * 0.8 + up * 0.22 + 0.12 * st, 0, 1))
    tail = ramp(np.clip(tip + (strand - 0.5) * 0.25, 0, 1), [(0.0, rgb(30, 14, 16)), (0.35, rgb(74, 18, 12)), (0.6, rgb(190, 40, 10)), (0.85, rgb(248, 118, 22)), (1.0, rgb(255, 190, 70))])
    col = fur
    col = np.where(onleg, leg, col)
    for k, c in ((HAIR, hair), (HORN, hrn), (FIRE, ramp(np.clip(tip + (streak - 0.5) * 0.35, 0, 1), HOT)), (EAR, mix(P['coat'], P['dark'], tip * 0.6)), (PLATE, mol), (RIM, rim), (SCALE, scl), (BREAST, red), (TAIL, tail)): col = np.where((pid == k)[..., None], c * np.ones_like(col), col)
    hot = (pid == FIRE)[..., None] | (onleg & (burn > 0.5)); shade = (0.45 + 0.55 * np.clip(ao, 0, 1)) * (0.95 + 0.08 * up)
    return np.clip(col * np.where(hot, 1.0, shade), 0, 1)
FELS = {'mount-fel': dict(dark=rgb(20, 13, 12), coat=rgb(44, 29, 23), lit=rgb(88, 62, 46), vein=rgb(116, 84, 64), hair=(rgb(8, 7, 9), rgb(62, 54, 56)), high=1.75, scaly=False),
        'mount-fel-dread': dict(dark=rgb(22, 11, 15), coat=rgb(84, 42, 46), lit=rgb(150, 92, 92), vein=rgb(0, 0, 0), hair=(rgb(8, 7, 9), rgb(62, 54, 56)), high=1.95, scaly=True)}
FELS['mount-fel-wild'] = {**FELS['mount-fel'], 'dark': rgb(30, 20, 17), 'coat': rgb(66, 46, 36), 'lit': rgb(124, 92, 70), 'hair': (rgb(12, 11, 13), rgb(80, 72, 74))}   # (Shleipnarr's: a shade lighter, to be seen by the lava's light)
for k, P in FELS.items(): K.save_tex(paint(P, AO['mount-fel' if k == 'mount-fel-wild' else k]), f'{OUT}/{k}_texture.png', 1024)
kinds = {'': ([k for k in range(16) if k not in (FIRE, LEG)], 0, None), '_glow': ([FIRE, LEG], 0.6, None)}
def finish(atlas): K.materials('mount_fel', parts, f'{OUT}/{atlas}_texture.png', kinds)
finish('mount-fel'); fire2 = objs['both']
K.strip_attrs(parts); coat = K.join([body, fire2], 'coat')
for o in (coat, objs['plain'], objs['epic']): K.bind(o)
WILD = ('Idle', 'Walk', 'Gallop', 'Attack_Headbutt', 'Idle_HitReact_Left', 'Death')
for a in list(bpy.data.actions):
    if a.name not in WILD: bpy.data.actions.remove(a)
top_ = skin.cast(V((0, 0.223, 6)), -Z); print('SEAT', tuple(round(v, 3) for v in top_[0]))
rig.data.pose_position = 'POSE'
rig.animation_data.action = None
bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/mount_fel.blend')
def export(name, sel, atlas=None):
    if atlas:
        im = next(i for i in bpy.data.images if i.name.startswith('mount_fel_texture')); im.filepath = f'{OUT}/{atlas}_texture.png'; im.reload()
    bpy.ops.object.select_all(action='DESELECT')
    for o in [rig] + sel: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=f'{OUT}/{name}.glb', export_format='GLB', use_selection=True, export_animation_mode='ACTIONS', export_skins=True)
objs['plain'].name = objs['plain'].data.name = 'hair'   # (the game hides whatever's called tack until it's ridden)
export('rarefelsteed', [coat, objs['plain']], 'mount-fel-wild'); objs['plain'].name = objs['plain'].data.name = 'tack_plain'
for a in list(bpy.data.actions):
    if a.name not in ('Idle', 'Gallop'): bpy.data.actions.remove(a)
export('mount_fel', [coat, objs['plain'], objs['epic']], 'mount-fel')
if os.environ.get('CHECK'): export('check_fel', [coat, objs['plain']]); export('check_dread', [coat, objs['epic']], 'mount-fel-dread')
