# The mounts: six beasts to ride, after vanilla WoW's (the human's horse, the dwarf's ram, the night elf's sabre, the
# gnome's mechanostrider, the orc's wolf, the troll's raptor), each with two sets of tack on the one model: a saddle,
# cloth and bridle for the ordinary ones, and for the epic ones of level 60 a full suit of armour: a face plate, a
# plated neck, a breastplate, a plated rump over a long cloth, greaves, gems that glow, and each kind's own flourish.
# The game shows one set or the other, and paints the tack from a few colours a mount (src/ui/mounts.ts), so its
# corners' place in the texture is only which part (across) and how light (up): no picture of its own.
# Laid over the body by mountkit's `shell`, so it follows the back and bends with it. Horse and ram: mountbodies.py;
# the cat, wolf, raptor and strider are the mobs' own (bigcat.py, wolf.py, raptor.py, gnomebots.py; models branch).
#
#   python scripts/blender/mounts.py <body .blend> <out dir> horse|ram|sabre|wolf|raptor|strider
# writes <out>/mount_<form>.glb and .blend
import bpy, math, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from mountkit import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(SRC)); scene = K.scene = bpy.context.scene; K.OUT = OUT
rig = K.rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
if rig.animation_data: rig.animation_data.action = None
for pb in rig.pose.bones: pb.location = (0, 0, 0); pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0); pb.scale = (1, 1, 1)
rig.data.pose_position = 'REST'; bpy.context.view_layer.update()
gone = bpy.data.collections.get('removed-original-parts')
coat = [o for o in bpy.data.objects if o.type == 'MESH' and not (gone and o.name in gone.objects) and not o.name.startswith('Icosphere')]
for im in bpy.data.images:  # (an atlas kept beside its .blend, not in it)
    p = os.path.join(os.path.dirname(os.path.abspath(SRC)), f'{FORM}_texture.png')
    if im.source == 'FILE' and not im.packed_file and not os.path.exists(bpy.path.abspath(im.filepath)) and os.path.exists(p): im.filepath = p; im.reload()
for o in coat: w = o.matrix_world.copy(); o.parent = None; o.data.transform(w); o.matrix_world.identity(); [o.modifiers.remove(m) for m in list(o.modifiers) if m.type == 'ARMATURE']
skin = Skin([o for o in coat if 'fur' not in o.name and 'Trappings' not in o.name])
CLOTH, TRIM, LEATHER, METAL, DARK, GEM, WOOD = range(7); NCOL = 8
plain, epic, both = Part('tack_plain'), Part('tack_epic'), Part('tack_both')
bone = lambda n: K.seg(n)
rad = math.radians

def round_(p0, p1, A, up=None, S=None):
    """The way out from an axis p0 to p1 at each (s, t): t swings A (degrees either side of up; f(s)), s runs S(t)."""
    p0, p1 = V(p0), V(p1); ax = (p1 - p0).normalized(); u = V(up) if up is not None else X.cross(ax); u = (u - ax * u.dot(ax)).normalized(); u = u if up is not None or u.z > 0 else -u; side = u.cross(ax).normalized()
    side = side if side.x > 0 or up is not None else -side
    def at(s, t):
        a = A(s) if callable(A) else A
        if S: lo, hi = S(t); s = lo + (hi - lo) * s
        q = rad(a * (2 * t - 1)); return p0.lerp(p1, s), u * math.cos(q) + side * math.sin(q)
    return at
def strap(part, pts, wide, pid=LEATHER, thick=0.02, off=0.01, n=24, buckle=()):
    """A flat strap along the skin through the points."""
    pts = [V(p) for p in pts]; L = [0]
    for a, b in zip(pts, pts[1:]): L.append(L[-1] + (b - a).length)
    vs, ws, gs = [], [], []; Q = []
    for i in range(n + 1):
        d = L[-1] * i / n; k = max(j for j in range(len(L)) if L[j] <= d + 1e-9); k = min(k, len(pts) - 2); p = pts[k].lerp(pts[k + 1], (d - L[k]) / (L[k + 1] - L[k])); h = skin.near(p); Q.append((h[0], h[1], h[2]))
    for i, (p, nn, w) in enumerate(Q):
        t = (Q[min(i + 1, n)][0] - Q[max(i - 1, 0)][0]).normalized(); sd = nn.cross(t).normalized()
        for a, b, g in ((-1, 0, 0.2), (-1, 1, 0.75), (1, 1, 0.75), (1, 0, 0.2)): vs.append(p + sd * wide / 2 * a + nn * (off + thick * b)); ws.append(w); gs.append(g)
        if i in buckle: ball(both if part is both else part, p + nn * (off + thick), wide * 0.5, METAL, w, (1, 1, 0.5), Z.rotation_difference(nn), 8, 5, 0.8)
    fs = [(i * 4 + a, i * 4 + (a + 1) % 4, i * 4 + 4 + (a + 1) % 4, i * 4 + 4 + a) for i in range(n) for a in range(4)]
    part.add(vs, fs, pid, gs, ws)
def gem(part, p, n, r, w, setting=True):
    q = Z.rotation_difference(n.normalized())
    if setting: K.lathe(part, p - n.normalized() * r * 0.3, n, [(0, r * 1.45), (r * 0.45, r * 1.4), (r * 0.6, r * 1.15), (r * 0.5, r * 0.9)], TRIM, w, sides=12, g=lambda j, k: (0.3, 0.75, 1.0, 0.5)[j])
    ball(part, p + n.normalized() * r * 0.12, r, GEM, w, (1, 1, 0.6), q, 10, 7, lambda v: 0.65)
def boss(part, p, n, r, w, rays=0, gemr=0.42, sq=1.0):
    """A round shield of plate, its rim gilt, a gem at its middle; rays: points round it."""
    n = n.normalized(); wob = (lambda a, j: 1 + (0.22 if j < 3 else 0) * max(0, math.cos(a * rays)) ** 3) if rays else None
    K.lathe(part, p - n * r * 0.1, n, [(0, r * 0.98), (r * 0.12, r * 1.02), (r * 0.2, r * 0.9)], TRIM, w, sides=max(16, rays * 4), wob=wob, g=lambda j, k: (0.15, 0.9, 0.7)[j])
    K.lathe(part, p - n * r * 0.1, n, [(r * 0.16, r * 0.92), (r * 0.26, r * 0.7), (r * 0.34, r * 0.35), (r * 0.35, 0.001)], METAL, w, sides=16, g=lambda j, k: (0.35, 0.7, 0.85, 0.9)[j])
    gem(part, p + n * r * 0.3, n, r * gemr, w)
def spike(part, p, d, ln, r, w, pid=METAL, curl=V((0, 0, 0)), sides=7, ring=True):
    path(part, curve(p, d, ln, curl, 5), [r, r * 0.82, r * 0.58, r * 0.3, 0.0], X if abs(d.normalized().x) < 0.9 else Y, pid, w, sides=sides, g0=0.35, g1=1.0)
    if ring: K.lathe(part, p - d.normalized() * r * 0.2, d, [(0, r * 1.05), (r * 0.15, r * 1.35), (r * 0.5, r * 1.3), (r * 0.6, r * 0.9)], TRIM, w, sides=8, g=lambda j, k: (0.2, 0.8, 0.9, 0.4)[j])

# ---- Each beast's measures: U its scale; the back's axis under the saddle (front, back), how the seat and cloths lie on
# it; the neck's and head's axes; the chest; the legs to be greaved ----
def head_frame():
    if 'head' in rig: h = list(rig['head']); return V(h[0:3]), V(h[3:6]), V(h[6:9]), h[9]
C = dict(
  horse=dict(U=1.0, axis=((0, -0.95, 2.62), (0, 1.5, 2.72)), seat=(0.12, 0.5), cloth=(0.05, 0.6), girth=0.13, neck=((0, -1.45, 2.98), (0, -2.3, 3.98)), chest=((0, -0.95, 3.0), (0, -0.95, 2.05)), rump=(0.6, 1.12)),
  ram=dict(U=1.45, axis=((0, -1.35, 2.9), (0, 2.2, 3.0)), seat=(0.14, 0.52), cloth=(0.08, 0.62), girth=0.16, neck=((0, -2.2, 3.25), (0, -3.1, 3.65)), chest=((0, -1.5, 3.1), (0, -1.5, 1.95)), rump=(0.62, 1.06)),
  sabre=dict(U=0.68, axis=((0, -0.75, 1.5), (0, 0.85, 1.5)), seat=(0.22, 0.62), cloth=(0.16, 0.72), girth=0.24, neck=((0, -0.95, 1.6), (0, -1.55, 1.5)), chest=((0, -0.6, 1.62), (0, -0.6, 0.95)), rump=(0.72, 1.12)),
  wolf=dict(U=0.68, axis=((0, -0.55, 1.6), (0, 0.85, 1.62)), seat=(0.12, 0.62), cloth=(0.05, 0.72), girth=0.16, neck=((0, -1.0, 1.75), (0, -1.6, 1.9)), chest=((0, -0.6, 1.7), (0, -0.6, 1.02)), rump=(0.72, 1.12)),
  raptor=dict(U=0.4, axis=((0, -0.72, 1.14), (0, 0.3, 0.86)), seat=(0.14, 0.62), cloth=(0.05, 0.74), girth=0.2, neck=((0, -0.86, 1.36), (0, -0.95, 1.62)), chest=((0, -0.45, 1.3), (0, -0.3, 0.75)), rump=(0.74, 1.2)),
  strider=dict(U=0.42, axis=((0, -0.42, 1.46), (0, 0.5, 1.36)), seat=(0.2, 0.75), cloth=(0.12, 0.84), girth=0.5, neck=((0, -0.5, 1.6), (0, -0.63, 1.9)), chest=((0, -0.1, 1.75), (0, -0.1, 1.15)), rump=(0.8, 1.05)),
)[FORM]
U = C['U']; A0, A1 = V(C['axis'][0]), V(C['axis'][1]); ALEN = (A1 - A0).length; AX = (A1 - A0).normalized(); UPB = X.cross(AX); UPB = UPB if UPB.z > 0 else -UPB
back = lambda lo, hi, A, S=None: round_(A0.lerp(A1, lo) if hi != lo else A0, A0 + (A1 - A0) * hi, A, S=S)
def on(s, a):
    """The skin on the back's axis at s, a degrees round from the top (left positive)."""
    o = A0 + (A1 - A0) * s; d = UPB * math.cos(rad(a)) + X * math.sin(rad(a)); h = skin.cast(o + d * 3, -d, 3) or skin.near(o + d); return h
s0, s1 = C['seat']; c0, c1 = C['cloth']
MECH = FORM == 'strider'

# ---- The saddle: a seat rising to a pommel in front and a cantle behind, on flaps ----
def saddle(part, high):
    wide = 62 if not MECH else 48
    def lift(s, t):
        mid = math.cos(math.pi / 2 * clamp(abs(2 * t - 1) * 1.35)); pom = sm((0.24 - s) / 0.24); can = sm((s - 0.68) / 0.32)
        return U * (0.1 + mid ** 0.6 * (0.1 + (0.2 + 0.1 * high) * pom + (0.24 + 0.14 * high) * can))
    shell(part, skin, back(s0, s1, lambda s: wide * (0.72 + 0.28 * math.sin(math.pi * clamp(s * 0.9 + 0.12)))), 10, 14, lift, U * 0.07, LEATHER, g=lambda s, t: 0.45 + 0.35 * max(sm((0.2 - s) / 0.2), sm((s - 0.75) / 0.25)), rim=TRIM if high else DARK, rw=U * 0.07)
    # its flaps, and the stirrups hanging from them
    for sd in (1, -1):
        sm_ = (s0 + s1) / 2 - 0.06; p0 = on(sm_, 50 * sd); p1 = on(sm_, (92 if not MECH else 74) * sd)
        strap(part, [p0[0], on(sm_, 72 * sd)[0], p1[0]], U * 0.12, DARK, U * 0.035, U * 0.1, 8)
        c = p1[0] + p1[1] * U * 0.14; r = U * 0.15; ring = [c + V((0, math.sin(q) * r, -r - math.cos(q) * -r * 1.25 - 0.0)) for q in [TAU * k / 10 for k in range(11)]]
        path(part, ring, [U * 0.03] * 11, X, METAL, p1[2], sides=6, g0=0.7, g1=0.7, cap=False)
    girth = C['girth']
    if not MECH: shell(part, skin, back(girth, girth + 0.15 * U / ALEN * 1.0, 180), 2, 28, U * 0.05, U * 0.04, LEATHER, g=0.5, closed=True)
saddle(plain, 0); saddle(epic, 1)
# ---- The cloth under it: a square one with a gilt border; the epic's longer, in points ----
drop = 100 if not MECH else 78
shell(plain, skin, back(c0, c1, drop), 12, 26, U * 0.055, U * 0.035, CLOTH, g=lambda s, t: 0.62 - 0.3 * abs(2 * t - 1) + 0.06 * math.sin(s * 25), rim=TRIM, rw=U * 0.055)
pts_ = lambda s, n=3: abs(math.sin(math.pi * n * s))
shell(epic, skin, back(c0, c1, lambda s: drop * (0.98 + 0.18 * pts_(s, 2))), 16, 28, U * 0.055, U * 0.035, CLOTH, g=lambda s, t: 0.62 - 0.32 * abs(2 * t - 1), rim=TRIM, rw=U * 0.055)

# ---- Bridle and reins ----
hf = head_frame()
if FORM in ('sabre', 'wolf'):
    a, b = bone('Head'); HF = (b - a).normalized(); UP = HF.cross(X); UP = UP if UP.z > 0 else -UP; hf = (a, HF, UP, 0.62 if FORM == 'sabre' else 0.66)
elif FORM == 'raptor': a, b = bone('Head'); HF = V((0, -0.98, -0.12)).normalized(); UP = HF.cross(X); UP = UP if UP.z > 0 else -UP; hf = (a + V((0, 0, 0.0)), HF, UP, 0.36)
elif FORM == 'strider': hf = (V((0, -0.62, 2.34)), V((0, -1, -0.06)).normalized(), Z, 0.34)
H, HF, UP, HS = hf; HW = [('head' if MECH else 'Head', 1.0)]
hp = lambda f, x, u: H + (HF * f + X * x + UP * u) * HS
def bit(f): h = skin.cast(hp(f, 1.6, -0.12), -X, 3 * HS); return h[0] if h else hp(f, 0.2, -0.12)
fb, fe = {'horse': (0.78, 0.12), 'ram': (0.68, 0.14), 'sabre': (0.62, 0.0), 'wolf': (0.72, 0.05), 'raptor': (0.72, 0.1), 'strider': (0.55, 0.05)}[FORM]
def ringstrap(part, f, wide, pid=LEATHER, u0=-0.08):
    shell(part, skin, round_(hp(f - wide / 2, 0, u0), hp(f + wide / 2, 0, u0), 180, up=UP), 1, 18, U * 0.02, U * 0.02, pid, g=0.55, closed=True, far=1.2 * HS)
if not MECH:
    ringstrap(both, fb, 0.09)
    if FORM not in ('raptor',): ringstrap(plain, fe, 0.09)
    for s in (1, -1):
        b0 = bit(fb); b0 = V((abs(b0.x) * s, b0.y, b0.z)); e0 = bit(fe); e0 = V((abs(e0.x) * s, e0.y, e0.z))
        strap(both, [b0, b0.lerp(e0, 0.5) + X * 0.05 * s, e0], 0.075 * HS, LEATHER, U * 0.02, U * 0.005, 8)
        ball(both, b0 + X * s * U * 0.03, U * 0.075, METAL, HW, (0.5, 1, 1), g=0.85)
# the reins: from the bit back along the neck to the pommel
pom = on(s0 + 0.03, 0); pomp = pom[0] + pom[1] * U * 0.42
nk0, nk1 = V(C['neck'][0]), V(C['neck'][1])
for s in (1, -1):
    if MECH: b0 = hp(0.3, 0.42 * s, 0)
    else: b0 = bit(fb); b0 = V((abs(b0.x) * s, b0.y, b0.z)) + X * s * U * 0.05
    P, W = [], []; n = 9; mid = []
    for t in (0.75, 0.2):
        c = nk0.lerp(nk1, t); d = (X * s + UPB * 0.25).normalized(); h = skin.cast(c + d * 3, -d, 3) or skin.near(c); mid.append(h[0] + d * U * (0.1 if FORM not in ('wolf', 'ram') else 0.32))
    ctrl = [b0] + mid + [pomp + X * s * U * 0.1]
    for i in range(n + 1):
        q = i / n * 3; k = min(int(q), 2); t = q - k; g = lambda j: ctrl[clamp(j, 0, 3)]
        a, b, c, d = g(k - 1), g(k), g(k + 1), g(k + 2); p = 0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3); P.append(p)
        W.append(HW if i == 0 else pom[2] if i == n else skin.near(p)[2])
    path(both, P, [U * 0.028] * (n + 1), X, LEATHER, W, sides=5, g0=0.6, g1=0.6)

# ---- The ordinary ones: a breast strap, a bedroll behind the saddle ----
ch0, ch1 = V(C['chest'][0]), V(C['chest'][1])
if not MECH:
    q = ch0.lerp(ch1, 0.5); L = []
    for a in (-88, -60, -30, 0, 30, 60, 88):
        d = V((math.sin(rad(a)), -math.cos(rad(a)), 0.0)); h = skin.cast(q + d * 3, -d, 3); L.append(h[0] if h else skin.near(q + d)[0])
    strap(plain, [on(s0 + 0.05, -58)[0]] + L + [on(s0 + 0.05, 58)[0]], U * 0.13, LEATHER, U * 0.03, U * 0.02 if FORM not in ('ram', 'wolf') else U * 0.14, 30, buckle=(15,))
r = on(s1 + 0.1 * U / ALEN * 1.6, 0); rc = r[0] + r[1] * U * 0.17
path(plain, [rc + X * k * U * 0.5 for k in (-1, -0.96, -0.5, 0, 0.5, 0.96, 1)], [U * 0.1] + [U * 0.17] * 5 + [U * 0.1], Z, CLOTH, r[2], sides=10, g0=0.6, g1=0.6)
for k in (-0.3, 0.3): path(plain, [rc + X * (k - 0.04) * U, rc + X * (k + 0.04) * U], [U * 0.185] * 2, Z, LEATHER, r[2], sides=10, g0=0.55, g1=0.55)

# ---- The epic ones' armour ----
G = lambda s, t: 0.72 - 0.38 * abs(2 * t - 1) ** 1.3
r0, r1 = C['rump']
def rump(A, plates=3, cloth=True, cA=118):
    if cloth: shell(epic, skin, back(r0 - 0.02, r1, lambda s: cA * (1 + 0.1 * pts_(s, 2))), 12, 26, U * 0.05, U * 0.035, CLOTH, g=lambda s, t: 0.6 - 0.32 * abs(2 * t - 1), rim=TRIM, rw=U * 0.055)
    for k in range(plates):  # lapped, each over the one behind it
        a, b = r0 + (r1 - r0) * 0.86 * k / plates, r0 + (r1 - r0) * 0.86 * (k + 1.25) / plates
        shell(epic, skin, back(a, b, lambda s, k=k: A * (1 - 0.1 * k) * (0.86 + 0.14 * math.sin(math.pi * s))), 4, 18, lambda s, t, k=k: U * (0.16 - 0.03 * k + 0.05 * (1 - s)), U * 0.05, METAL, g=G, rim=TRIM, rw=U * 0.055)
def neckplates(n, A, off=0.1, lo=0.0, hi=1.0, taper=0.0):
    p0, p1 = nk0, nk1
    for k in range(n):
        a, b = lo + (hi - lo) * k / n, lo + (hi - lo) * (k + 1.3) / n
        shell(epic, skin, round_(p0 + (p1 - p0) * a, p0 + (p1 - p0) * b, lambda s, k=k: A * (1 - taper * k / n) * (0.88 + 0.12 * math.sin(math.pi * s))), 3, 14, lambda s, t, k=k: U * (off + 0.05 * s), U * 0.045, METAL if k % 2 == 0 else DARK if FORM == 'wolf' else METAL, g=G, rim=TRIM, rw=U * 0.055)
def breast(A=100, lo=0.0, hi=1.0, off=0.12, point=0.35, gemr=0.16, far=3.0):
    at = round_(ch0, ch1, A, up=-Y, S=lambda t: (lo + 0.12 * (1 - abs(2 * t - 1)), hi - point * abs(2 * t - 1) ** 1.2 * (hi - lo)))
    shell(epic, skin, at, 9, 20, U * off, U * 0.05, METAL, g=lambda s, t: 0.72 - 0.35 * s, rim=TRIM, rw=U * 0.055, far=far, out=True)
    d = -Y; c = ch0.lerp(ch1, (lo + hi) / 2 - 0.05); h = skin.cast(c, d, far) or skin.near(c + d); gem(epic, h[0] + d * U * (off + 0.06), d + Z * 0.2, U * gemr, h[2])
def face(f0, f1, A, u0=-0.15, off=0.045, narrow=0.45, rows=9):
    """The face plate, down the brow and nose, cut away round the eyes."""
    def wide(s): return A * (1 - narrow * sm((s - 0.25) / 0.5)) * (1 - 0.35 * math.exp(-((s - 0.42) / 0.12) ** 2))
    shell(epic, skin, round_(hp(f0, 0, u0), hp(f1, 0, u0), wide, up=UP), rows, 14, HS * off, HS * 0.04, METAL, g=G, rim=TRIM, rw=HS * 0.05, far=1.5 * HS)
def top(f): h = skin.cast(hp(f, 0, 2), -UP, 3 * HS); return (h[0], h[1]) if h else (hp(f, 0, 0.3), UP)
def greaves(list_, wide=1.0):
    for up_, lo_, t0, t1 in list_:
        for s, n in ((1, 'L'), (-1, 'R')):
            a, b = bone(f'{up_}.{n}')
            shell(epic, skin, round_(a.lerp(b, t0), a.lerp(b, t1), 115, up=-Y), 4, 10, U * 0.05, U * 0.04, METAL, g=lambda s, t: 0.75 - 0.3 * s, rim=TRIM, rw=U * 0.055, far=0.55 * U * wide)
def flank(s, a, r, rays=0, off=0.1):
    for sd in (1, -1): h = on(s, a * sd); n = (h[1] * 0.5 + X * sd * 0.6 + UPB * 0.2).normalized(); boss(epic, h[0] + n * U * off, n, U * r, h[2], rays)

if FORM == 'horse':
    rump(88); neckplates(4, 78, 0.16, 0.12, 0.92); breast(112, 0.08, 1.05); face(-0.05, 0.98, 88)
    flank(0.0, 78, 0.34, 0, 0.16); flank(0.86, 74, 0.27, 0, 0.2)
    p, n = top(0.16); gem(epic, p + n * 0.06, n, 0.09, HW); spike(epic, top(0.0)[0] - UP * 0.02, UP * 0.9 + HF * 0.55, 0.62, 0.085, HW, TRIM)
    for s in (1, -1): spike(epic, hp(0.0, 0.17 * s, 0.17), UP * 0.6 + X * s * 0.7 - HF * 0.3, 0.3, 0.05, HW)
    greaves([('FrontLowerLeg', '', 0.02, 0.5), ('BackLowerLeg', '', 0.0, 0.5)])
elif FORM == 'ram':
    rump(82, 3, True, 100); breast(100, -0.05, 1.0, 0.36, far=2.2); face(0.05, 0.86, 80, -0.1)
    flank(0.03, 74, 0.34, 0, 0.2); flank(0.86, 70, 0.27, 0, 0.2); neckplates(3, 62, 0.16, 0.0, 0.8)
    p, n = top(0.26); gem(epic, p + n * 0.07, n, 0.1, HW)
    # bands and caps of metal on the horns
    H_ = lambda t: (lambda a, r: H + V((0, 0.42, -0.02)) + V((0, -0.05 * t, -0.05 * t)) + V((0.3 + 0.42 * sm(t / 0.3) + 0.85 * t * t, -math.cos(a) * r, math.sin(a) * r)))(rad(118 - 455 * t), 0.86 * (1 - 0.3 * t))
    for s in (1, -1):
        m = lambda v: V((v.x * s, v.y, v.z))
        for t in (0.2, 0.42, 0.64): p0, p1 = m(H_(t - 0.017)), m(H_(t + 0.017)); r = 0.31 * (1 - t) ** 0.55 * 1.18; path(epic, [p0, p0.lerp(p1, 0.15), p0.lerp(p1, 0.85), p1], [r * 0.9, r, r, r * 0.9], X, TRIM, HW, sides=12, g0=0.6, g1=0.85)
        path(epic, [m(H_(t)) for t in (0.86, 0.88, 0.92, 0.96, 1.0)] + [m(H_(1.0) + (H_(1.0) - H_(0.97)) * 1.6)], [0.13, 0.145, 0.125, 0.1, 0.07, 0.0], X, METAL, HW, sides=9, g0=0.5, g1=1.0)
    greaves([('FrontLowerLeg', '', 0.05, 0.42), ('BackLowerLeg', '', 0.0, 0.42)], 1.2)
elif FORM == 'sabre':
    rump(80); neckplates(3, 88, 0.12, 0.05, 0.95); breast(95, 0.0, 0.95, 0.14, far=1.2); face(-0.2, 0.42, 58, -0.1, 0.05, 0.45)
    flank(0.02, 72, 0.5, 0, 0.14); flank(0.86, 70, 0.34, 0, 0.18)
    p, n = top(0.02); gem(epic, p + n * 0.05, n, 0.075, HW)
    for s in (1, -1):
        for k, (f, ln) in enumerate(((-0.1, 0.34), (-0.28, 0.42))): h = skin.cast(hp(f, 1.2 * s, 0.55), -X * s - UP * 0.35, 3); h and spike(epic, h[0], X * s * 0.8 + UP * 0.6 - HF * 0.9, ln, 0.05, HW, curl=UP * 0.15)
    greaves([('FrontLowerLeg', '', 0.0, 0.85), ('BackLowerLeg', '', 0.1, 0.6)], 1.0)
elif FORM == 'wolf':
    rump(82); breast(92, 0.0, 0.95, 0.3, far=1.2); face(-0.25, 0.7, 58, -0.12, 0.06, 0.5)
    flank(0.06, 70, 0.4, 8, 0.24); flank(0.86, 70, 0.32, 8, 0.18)
    # the spiked war collar over the ruff
    c0_ = nk0.lerp(nk1, 0.25); ad = (nk1 - nk0).normalized(); R_ = 0.86
    K.lathe(epic, c0_ - ad * 0.13, ad, [(0, R_), (0.03, R_ + 0.05), (0.2, R_ - 0.0), (0.23, R_ - 0.06), (0.1, R_ - 0.05), (0, R_)], DARK, [('Neck1', 0.6), ('Torso3', 0.4)], sides=22, g=lambda j, k: (0.2, 0.7, 0.75, 0.4, 0.1, 0.2)[j])
    uu, ww = K.frame(ad)
    for k in range(11): a = TAU * k / 11; d = uu * math.cos(a) + ww * math.sin(a); spike(epic, c0_ + d * (R_ - 0.01), d + ad * 0.35, 0.44, 0.075, [('Neck1', 0.6), ('Torso3', 0.4)], METAL)
    p, n = top(-0.02); gem(epic, p + n * 0.05, n, 0.07, HW)
    for k, f in enumerate((-0.2, 0.16, 0.34)): p, n = top(f); spike(epic, p, n * 0.9 - HF * 0.6, (0.42, 0.28, 0.2)[k], 0.05, HW)
    for s in (1, -1): h = skin.cast(hp(0.0, 1.2 * s, 0.05), -X * s, 3); h and spike(epic, h[0], X * s + UP * 0.35 - HF * 0.6, 0.36, 0.06, HW)
    greaves([('FrontLowerLeg', '', 0.0, 0.85), ('BackLowerLeg', '', 0.1, 0.6)], 1.0)
elif FORM == 'raptor':
    rump(84, 3, True, 96); neckplates(3, 95, 0.1, -0.1, 0.9); breast(58, 0.0, 0.75, 0.14); face(-0.15, 0.62, 80, -0.05, 0.05, 0.5)
    flank(0.1, 76, 0.42, 0, 0.16)
    p, n = top(-0.05); gem(epic, p + n * 0.02, n, 0.036, HW)
    for k in range(7):  # a war crest of long feathers fanned over the back of the head
        a = (k - 3) / 3; d = (UP * (1.0 - 0.35 * abs(a)) - HF * 0.75 + X * a * 0.95).normalized(); b0 = hp(-0.12, 0.1 * a, 0.3); path(epic, curve(b0, d, 0.36 - 0.07 * abs(a), -HF * 0.12, 6), [0.012, 0.03, 0.043, 0.045, 0.03, 0.0], d.cross(X * math.cos(a) + UP * -math.sin(a)), CLOTH if k % 2 else TRIM, HW, flat=0.25, sides=6, g0=0.35, g1=0.95)
    for s in (1, -1): spike(epic, hp(0.02, 0.26 * s, 0.22), UP * 0.6 + X * s * 0.8 - HF * 0.7, 0.17, 0.028, HW)
    greaves([('BackLowLeg', '', 0.1, 0.8)], 0.8)
else:
    # The strider's: broad plates bolted over its hull, a bank of great side exhausts, a horned prow, finned hocks.
    hw = [('hips', 1.0)]
    for sd in (1, -1):
        for k, (y, z, ln, r) in enumerate(((0.12, 1.6, 0.86, 0.1), (0.1, 1.42, 0.74, 0.085), (0.16, 1.26, 0.58, 0.07))):
            a = V((0.42 * sd, y, z)); d = V((0.42 * sd, 0.85, 0.3 - 0.1 * k)).normalized(); K.lathe(epic, a, d, [(-0.02, 0.001), (0, r * 0.95), (0.06, r * 1.1), (0.1, r), (ln * 0.8, r * 1.02), (ln * 0.82, r * 1.25), (ln, r * 1.3), (ln - 0.02, r * 1.0), (ln * 0.75, r * 0.85), (ln * 0.75, 0.001)], METAL, hw, sides=12, g=lambda j, k: (0.2, 0.4, 0.9, 0.6, 0.7, 0.85, 0.95, 0.15, 0.02, 0.0)[j])
            for q in (0.3, 0.6): K.lathe(epic, a, d, [(ln * q, r * 1.02), (ln * q + 0.01, r * 1.16), (ln * q + 0.045, r * 1.16), (ln * q + 0.055, r * 1.02)], TRIM, hw, sides=12, g=lambda j, k: (0.3, 0.9, 0.9, 0.3)[j])
        for k in range(3): p = V((0.33 * sd, -0.3 + 0.16 * k, 1.75 - 0.03 * k)); spike(epic, p, X * sd * 0.8 + Z * 0.75 + Y * 0.8, 0.3 - 0.04 * k, 0.05, hw, METAL)
        n = 'L' if sd > 0 else 'R'; a, b = bone(f'thigh.{n}'); boss(epic, a + X * sd * 0.2, X * sd, 0.21, [(f'thigh.{n}', 1.0)], 0, 0.45)
        k_ = bone(f'shin.{n}')[0]; spike(epic, k_ - Y * 0.08, -Y * 0.9 + Z * 0.75, 0.27, 0.075, [(f'shin.{n}', 1.0)], METAL); q = bone(f'foot.{n}')[0]; spike(epic, q + Y * 0.07, Y * 0.9 + Z * 0.8, 0.3, 0.06, [(f'foot.{n}', 1.0)], METAL)
        spike(epic, hp(-0.35, 0.44 * sd, 0.5), UP * 0.6 - HF * 0.9 + X * sd * 0.5, 0.36, 0.05, HW, METAL)
    shell(epic, skin, round_(ch0, ch1, 92, up=-Y, S=lambda t: (0.12, 0.95 - 0.3 * abs(2 * t - 1))), 8, 18, U * 0.12, U * 0.05, METAL, g=lambda s, t: 0.75 - 0.35 * s, rim=TRIM, rw=U * 0.055)
    h = skin.cast(V((0, -3, 1.42)), Y); gem(epic, h[0] - Y * 0.07, -Y, 0.075, hw)
    for k in range(4): K_ = V((0, -0.76 + 0.12 * k, 2.52 - 0.015 * k)); spike(epic, K_, Z + Y * (0.5 + 0.15 * k), 0.36 - 0.05 * k, 0.045, HW, METAL if k % 2 else TRIM)

# ---- Shade: each corner's light dimmed by how closed in it is (rays out at the beast and all the tack), then laid out in
# the texture as (which part, how light) ----
def occlusion(part, others):
    vs, fs = list(skin.v), list(skin.f)
    for q in others: b = len(vs); vs += [V(v) for v in q.verts]; fs += [tuple(i + b for i in f) for f in q.faces]
    tree = BVHTree.FromPolygons(vs, fs); R = random.Random(3); out = [0.0] * len(part.verts); nrm = [V((0, 0, 0)) for _ in part.verts]
    o = part.build(); me = o.data; me.update()
    for i, v in enumerate(me.vertices): nrm[i] = v.normal.copy()
    dirs = [V((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized() for _ in range(28)]
    for i, v in enumerate(me.vertices):
        n = nrm[i]; hitn = tot = 0
        for d in dirs:
            c = d.dot(n)
            if c <= 0.05: continue
            tot += c; h = tree.ray_cast(v.co + n * 0.02 * U, d, 0.5 * U)
            if h[0] is not None: hitn += c * (1 - h[3] / (0.5 * U)) ** 0.5
        out[i] = 1 - hitn / max(tot, 1e-6)
    pid, g = [round(a.value) for a in me.attributes['pid'].data], [a.value for a in me.attributes['grad'].data]
    uv = me.uv_layers.new(name='UVMap'); ups = [0.5 + 0.5 * n.z for n in nrm]
    for l in me.loops:
        i = l.vertex_index; k = clamp(g[i] * (0.35 + 0.65 * out[i]) + 0.1 * (ups[i] - 0.5), 0.03, 0.97); uv.data[l.index].uv = ((pid[i] + 0.5) / NCOL, k)
    mats = []
    for nme, glow in (('mount_tack', 0), ('mount_tack_glow', 1)):
        m = bpy.data.materials.get(nme)
        if not m:
            m = bpy.data.materials.new(nme); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes['Principled BSDF']; bs.inputs['Roughness'].default_value = 0.8; t = nt.nodes.new('ShaderNodeTexImage'); t.image = palette(); t.interpolation = 'Linear'; nt.links.new(t.outputs['Color'], bs.inputs['Base Color'])
            if glow: nt.links.new(t.outputs['Color'], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = 1.0
        mats.append(m); me.materials.append(m)
    for p in me.polygons: p.material_index = 1 if pid[p.vertices[0]] == GEM else 0
    K.strip_attrs([o]); return o
def palette():
    """Stand-in colours, for the renders (the game paints its own)."""
    im = bpy.data.images.get('mount_tack')
    if im: return im
    cols = [((20, 30, 90), (60, 90, 200)), ((90, 50, 14), (255, 214, 110)), ((44, 24, 14), (176, 110, 64)), ((40, 46, 60), (222, 228, 238)), ((14, 14, 20), (96, 96, 112)), ((60, 160, 255), (200, 240, 255)), ((50, 30, 18), (160, 110, 70)), ((128, 128, 128), (128, 128, 128))]
    w, h = NCOL * 8, 64; px = []
    for y in range(h):
        for x in range(w): a, b = cols[x // 8]; t = y / (h - 1); px += [(a[i] + (b[i] - a[i]) * t) / 255 for i in range(3)] + [1]
    im = bpy.data.images.new('mount_tack', w, h); im.pixels = px; im.pack(); return im
sets = [occlusion(plain, [plain, both]), occlusion(epic, [epic, both]), occlusion(both, [both, plain])]
print('TACK tris', [(o.name, K.tris(o)) for o in sets], 'coat', sum(K.tris(o) for o in coat))
RUN = {'raptor': 'Run', 'strider': 'Run'}.get(FORM, 'Gallop')
for a in list(bpy.data.actions):
    if a.name not in ('Idle', RUN): bpy.data.actions.remove(a)
if len(coat) > 1: coat = [K.join(coat, f'{FORM}_coat')]
coat[0].name = 'coat'; coat[0].data.name = 'coat'
for o in coat + sets: o.data.transform(rig.matrix_world.inverted()); K.bind(o)  # (into the rig's own measure: the raptor's is drawn at 0.3)
h = on((s0 + s1) / 2, 0); print('SEAT', FORM, tuple(round(v, 3) for v in h[0]))
rig.data.pose_position = 'POSE'
bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/mount_{FORM}.blend')
def export(name, objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in [rig] + objs: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=f'{OUT}/{name}.glb', export_format='GLB', use_selection=True, export_animation_mode='ACTIONS', export_skins=True)
export(f'mount_{FORM}', coat + sets)
if os.environ.get('CHECK'): export(f'check_{FORM}_plain', coat + [sets[0], sets[2]]); export(f'check_{FORM}_epic', coat + sets[1:])
