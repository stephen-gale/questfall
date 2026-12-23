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
CLOTH, TRIM, LEATHER, METAL, DARK, GEM, FLEECE = range(7); NCOL = 8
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
    for _ in range(6 if FORM == 'ram' else 0): Q = [(q if i in (0, n) else ((Q[i - 1][0] + q[0] + Q[i + 1][0]) / 3, (Q[i - 1][1] + q[1] + Q[i + 1][1]).normalized(), q[2])) for i, q in enumerate(Q)]  # (over the wool, not into it)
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
def boss(part, p, n, r, w, rays=0, gemr=0.42, turn=0.0, long=0.22):
    """A round shield of plate, its rim gilt, a gem at its middle; rays: points round it."""
    n = n.normalized(); wob = (lambda a, j: 1 + long * max(0, math.cos(a * rays + turn)) ** 3) if rays else None
    K.lathe(part, p - n * r * 0.1, n, [(0, r * 0.98), (r * 0.12, r * 1.02), (r * 0.2, r * 0.9)], TRIM, w, sides=max(16, rays * 4), wob=wob, g=lambda j, k: (0.15, 0.9, 0.7)[j])
    K.lathe(part, p - n * r * 0.1, n, [(r * 0.16, r * 0.92), (r * 0.26, r * 0.7), (r * 0.34, r * 0.35), (r * 0.35, 0.001)], METAL, w, sides=16, wob=wob, g=lambda j, k: (0.35, 0.7, 0.85, 0.9)[j])
    gem(part, p + n * r * 0.3, n, r * gemr, w)
def spike(part, p, d, ln, r, w, pid=METAL, curl=V((0, 0, 0)), sides=7, ring=True):
    path(part, curve(p, d, ln, curl, 5), [r, r * 0.82, r * 0.58, r * 0.3, 0.0], X if abs(d.normalized().x) < 0.9 else Y, pid, w, sides=sides, g0=0.35, g1=1.0)
    if ring: K.lathe(part, p - d.normalized() * r * 0.2, d, [(0, r * 1.05), (r * 0.15, r * 1.35), (r * 0.5, r * 1.3), (r * 0.6, r * 0.9)], TRIM, w, sides=8, g=lambda j, k: (0.2, 0.8, 0.9, 0.4)[j])

# ---- Each beast's measures: U its scale; the back's axis under the saddle (front, back), how the seat and cloths lie on
# it; the neck's and head's axes; the chest; the legs to be greaved ----
def head_frame():
    if 'head' in rig: h = list(rig['head']); return V(h[0:3]), V(h[3:6]), V(h[6:9]), h[9]
C = dict(
  horse=dict(U=1.0, axis=((0, -0.95, 2.62), (0, 1.5, 2.72)), seat=(0.12, 0.5), cloth=(0.05, 0.6), girth=0.13, neck=((0, -1.3, 2.9), (0, -2.3, 4.0)), chest=((0, -0.95, 3.0), (0, -0.95, 2.05)), rump=(0.6, 1.12)),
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
def saddle(part, high, seat=LEATHER, edge=DARK):
    wide = 62 if not MECH else 48
    def lift(s, t):
        mid = math.cos(math.pi / 2 * clamp(abs(2 * t - 1) * 1.35)); pom = sm((0.24 - s) / 0.24); can = sm((s - 0.68) / 0.32)
        return U * (0.1 + mid ** 0.6 * (0.1 + (0.2 + 0.1 * high) * pom + (0.24 + 0.14 * high) * can))
    shell(part, skin, back(s0, s1, lambda s: wide * (0.72 + 0.28 * math.sin(math.pi * clamp(s * 0.9 + 0.12)))), 10, 14, lift, U * 0.07, seat, g=lambda s, t: 0.45 + 0.35 * max(sm((0.2 - s) / 0.2), sm((s - 0.75) / 0.25)), rim=edge, rw=U * (0.1 if edge == FLEECE else 0.07))
    # its flaps, and the stirrups hanging from them
    for sd in (1, -1):
        sm_ = (s0 + s1) / 2 - 0.06; p0 = on(sm_, 50 * sd); p1 = on(sm_, (92 if not MECH else 74) * sd)
        strap(part, [p0[0], on(sm_, 72 * sd)[0], p1[0]], U * 0.12, DARK, U * 0.035, U * 0.1, 8)
        c = p1[0] + p1[1] * U * 0.14; r = U * 0.15; ring = [c + V((0, math.sin(q) * r, -r - math.cos(q) * -r * 1.25 - 0.0)) for q in [TAU * k / 10 for k in range(11)]]
        path(part, ring, [U * 0.03] * 11, X, METAL, p1[2], sides=6, g0=0.7, g1=0.7, cap=False)
    girth = C['girth']
    if not MECH: shell(part, skin, back(girth, girth + 0.15 * U / ALEN * 1.0, 180), 2, 28, U * 0.05, U * 0.04, LEATHER, g=0.5, closed=True)
EDGE = FLEECE if FORM in ('horse', 'ram') else DARK
saddle(plain, 0, CLOTH if FORM == 'wolf' else LEATHER, EDGE); saddle(epic, 1.5 if FORM in ('sabre', 'wolf', 'ram') else 0.4, LEATHER, TRIM if FORM in ('sabre', 'ram') else EDGE)
# ---- What's under it, as each kind has it: the horse's and ram's square cloth with a gilt border, the cat's ragged one,
# the wolf's pelt; nothing under the raptor's or the machine's ----
pts_ = lambda s, n=3: abs(math.sin(math.pi * n * s))
under = lambda part, A, pid=CLOTH, rim=TRIM, a=c0, b=c1, n=12: shell(part, skin, back(a, b, A), n, 26, U * 0.055, U * 0.035, pid, g=lambda s, t: 0.62 - 0.3 * abs(2 * t - 1) + 0.06 * math.sin(s * 25), rim=rim, rw=U * 0.055)
ragged = lambda A, n=4, k=0.2: lambda s: A * (1 - k + k * abs(2 * ((s * n) % 1) - 1))
if FORM in ('horse', 'ram'): under(plain, 100); under(epic, 100)
elif FORM == 'sabre': under(plain, ragged(92, 5), CLOTH, None, n=20); under(epic, 78)
elif FORM == 'wolf': under(plain, ragged(84, 5, 0.3), FLEECE, None, n=20); under(epic, ragged(98, 5, 0.25), FLEECE, None, n=20)
elif FORM == 'raptor': under(epic, 70)

# ---- Bridle and reins: the horse, the ram and the raptor are bridled; the cats and wolves are ridden without ----
hf = head_frame()
if FORM in ('sabre', 'wolf'):
    a, b = bone('Head'); HF = (b - a).normalized(); UP = HF.cross(X); UP = UP if UP.z > 0 else -UP; hf = (a, HF, UP, 0.62 if FORM == 'sabre' else 0.66)
elif FORM == 'raptor': a, b = bone('Head'); HF = V((0, -0.98, -0.12)).normalized(); UP = HF.cross(X); UP = UP if UP.z > 0 else -UP; hf = (a, HF, UP, 0.36)
elif FORM == 'strider': hf = (V((0, -0.62, 2.34)), V((0, -1, -0.06)).normalized(), Z, 0.34)
H, HF, UP, HS = hf; HW = [('head' if MECH else 'Head', 1.0)]
hp = lambda f, x, u: H + (HF * f + X * x + UP * u) * HS
def bit(f): h = skin.cast(hp(f, 1.6, -0.12), -X, 3 * HS); return h[0] if h else hp(f, 0.2, -0.12)
nk0, nk1 = V(C['neck'][0]), V(C['neck'][1])
if FORM in ('horse', 'ram', 'raptor'):
    fb, fe = {'horse': (0.78, 0.12), 'ram': (0.68, 0.14), 'raptor': (0.72, 0.1)}[FORM]
    def ringstrap(part, f, wide, pid=LEATHER, u0=-0.08):
        shell(part, skin, round_(hp(f - wide / 2, 0, u0), hp(f + wide / 2, 0, u0), 180, up=UP), 1, 18, U * 0.02, U * 0.02, pid, g=0.55, closed=True, far=1.2 * HS)
    ringstrap(both, fb, 0.09)
    if FORM != 'raptor': ringstrap(plain, fe, 0.09)
    for s in (1, -1):
        b0 = bit(fb); b0 = V((abs(b0.x) * s, b0.y, b0.z)); e0 = bit(fe); e0 = V((abs(e0.x) * s, e0.y, e0.z))
        strap(both, [b0, b0.lerp(e0, 0.5) + X * 0.05 * s, e0], 0.075 * HS, LEATHER, U * 0.02, U * 0.005, 8)
        ball(both, b0 + X * s * U * 0.03, U * 0.075, METAL, HW, (0.5, 1, 1), g=0.85)
    # from the bit back along the neck to the pommel; the raptor's stand out before its chest in a great stiff loop
    pom = on(s0 + 0.03, 0); pomp = pom[0] + pom[1] * U * 0.42
    for s in (1, -1):
        b0 = bit(fb); b0 = V((abs(b0.x) * s, b0.y, b0.z)) + X * s * U * 0.05; mid = []
        for t in (0.75, 0.2):
            c = nk0.lerp(nk1, t); d = (X * s + UPB * 0.25).normalized(); h = skin.cast(c + d * 3, -d, 3) or skin.near(c); mid.append(h[0] + d * U * (0.1 if FORM == 'horse' else 0.42 if t > 0.5 else 0.3))
        if FORM == 'raptor': mid = [b0 + V((0.09 * s, 0.03, -0.22)), b0 + V((0.12 * s, 0.24, -0.3))]
        ctrl = [b0] + mid + [pomp + X * s * U * 0.1]; P, W = [], []; n = 9
        for i in range(n + 1):
            q = i / n * 3; k = min(int(q), 2); t = q - k; g = lambda j: ctrl[clamp(j, 0, 3)]
            a, b, c, d = g(k - 1), g(k), g(k + 1), g(k + 2); p = 0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3); P.append(p)
            W.append((HW if i < 4 else skin.near(p)[2]) if FORM == 'raptor' and i < n else HW if i == 0 else pom[2] if i == n else skin.near(p)[2])
        path(both, P, [U * (0.028 if FORM != 'raptor' else 0.045)] * (n + 1), X, LEATHER, W, sides=5, g0=0.6, g1=0.6)

# ---- Straps round the chest ----
ch0, ch1 = V(C['chest'][0]), V(C['chest'][1])
def cheststrap(part, t, wide=0.13, pid=LEATHER, off=0.02, buckle=(15,), s_=None):
    q = ch0.lerp(ch1, t); L = []
    for a in (-88, -60, -30, 0, 30, 60, 88):
        d = V((math.sin(rad(a)), -math.cos(rad(a)), 0.0)); h = skin.cast(q, d, 3) if FORM == 'ram' else skin.cast(q + d * 3, -d, 3); L.append(h[0] if h else skin.near(q + d)[0])
    s_ = s0 + 0.05 if s_ is None else s_; strap(part, [on(s_, -58)[0]] + L + [on(s_, 58)[0]], U * wide, pid, U * 0.03, U * off, 30, buckle=buckle)
if FORM in ('horse', 'ram', 'raptor'): cheststrap(plain, 0.5, 0.13, LEATHER, 0.26 if FORM == 'ram' else 0.02)
if FORM == 'raptor':  # the horn on its nose, long, dark and swept up and forward
    p = hp(0.7, 0, 0.24); path(both, curve(p, HF * 0.7 + UP * 0.75, 0.42, UP * 0.1, 7), [0.12, 0.1, 0.056, 0.045, 0.032, 0.017, 0.0], X, DARK, HW, sides=8, g0=0.5, g1=0.95)

# ---- The swift ones' armour: each kind's own (mobs/mount_*/reference-brief.md on the models branch) ----
G = lambda s, t: 0.72 - 0.38 * abs(2 * t - 1) ** 1.3
r0, r1 = C['rump']
def neckplates(n, A, off=0.1, lo=0.0, hi=1.0, pid=METAL, rim=METAL, rise=0.06, lap=1.3, edge=0.055):
    for k in range(n):
        a, b = lo + (hi - lo) * k / n, lo + (hi - lo) * (k + lap) / n
        shell(epic, skin, round_(nk0 + (nk1 - nk0) * a, nk0 + (nk1 - nk0) * b, lambda s: A * (0.88 + 0.12 * math.sin(math.pi * s))), 3, 14, lambda s, t, k=k: U * (off + rise * s), U * 0.045, pid, g=G, rim=rim, rw=U * edge)
def face(f0, f1, A, u0=-0.15, off=0.045, narrow=0.45, rows=9, pid=METAL, rim=METAL, notch=0.35, eye=0.42):
    """The face plate, down the brow and nose, cut away round the eyes."""
    def wide(s): return A * (1 - narrow * sm((s - 0.25) / 0.5)) * (1 - notch * math.exp(-((s - eye) / 0.12) ** 2))
    shell(epic, skin, round_(hp(f0, 0, u0), hp(f1, 0, u0), wide, up=UP), rows, 14, HS * off, HS * 0.04, pid, g=G, rim=rim, rw=HS * 0.05, far=1.5 * HS)
def top(f): h = skin.cast(hp(f, 0, 2), -UP, 3 * HS); return (h[0], h[1]) if h else (hp(f, 0, 0.3), UP)
LEGS = [(up_, s, n) for up_ in ('FrontLowerLeg', 'BackLowerLeg') for s, n in ((1, 'L'), (-1, 'R'))]
def leg(up_, n, t0, t1, A, off, pid, g, rim=None, far=0.55, closed=False, rows=4, front=-Y):
    a, b = bone(f'{up_}.{n}'); shell(epic, skin, round_(a.lerp(b, t0), a.lerp(b, t1), A, up=front), rows, 12, U * off, U * 0.04, pid, g=g, rim=rim, rw=U * 0.05, far=far * U, closed=closed)
bands = lambda n: (lambda s, t: 0.62 if int(s * n * 2 + 0.01) % 2 else 0.4)

if FORM == 'horse':
    # Steel down the face and in laps along the neck, a gem at the brow; bordered cloths over chest and rump; steel knees,
    # the legs bound in cloth, and steel over the hooves.
    neckplates(5, 72, 0.2, 0.12, 0.98); face(-0.05, 0.98, 88); p, n = top(0.22); gem(epic, p + n * 0.05, n, 0.1, HW)
    under(epic, lambda s: 78 - 10 * s, CLOTH, TRIM, r0 - 0.03, r1 - 0.12)
    shell(epic, skin, round_(ch0, ch1, 108, up=-Y, S=lambda t: (0.3, 0.86 - 0.12 * abs(2 * t - 1))), 7, 20, U * 0.1, U * 0.05, CLOTH, g=lambda s, t: 0.66 - 0.3 * s, rim=TRIM, rw=U * 0.055, far=3.0, out=True); cheststrap(epic, 0.62, 0.12, LEATHER, 0.17)
    for up_, y0, y1, z0, foot in (('FrontLowerLeg', -1.4, -1.35, 1.12, -1.47), ('BackLowerLeg', 1.85, 1.8, 1.3, 1.67)):
        for s, n in ((1, 'L'), (-1, 'R')):
            low, high = V((0.42 * s, y1, 0.42)), V((0.42 * s, y0, z0)); at = lambda z: low.lerp(high, (z - 0.42) / (z0 - 0.42))
            shell(epic, skin, round_(at(z0 - 0.02), at(0.4), 180, up=-Y), 12, 12, 0.065, 0.05, CLOTH, g=bands(6), closed=True, far=0.55)
            shell(epic, skin, round_(at(z0 + 0.3), at(z0 - 0.14), lambda s: 118 - 34 * s, up=-Y), 6, 12, lambda s, t: 0.07 + 0.05 * math.sin(math.pi * s), 0.05, METAL, g=lambda s, t: 0.9 - 0.45 * abs(2 * s - 1), rim=METAL, rw=0.05, far=0.55)
            w = [('FF.' + n if up_[0] == 'F' else 'FFB.' + n, 1.0)]; w = w if w[0][0] in rig.data.bones else [(f'{up_}.{n}', 1.0)]; c = V((0.42 * s, foot, 0))
            for b0, b1, ra, rb in ((0.2, 0.5, 0.36, 0.28), (0.05, 0.27, 0.4, 0.34)): K.lathe(epic, c + Z * b0, Z, [(0, ra - 0.05), (0, ra), (0.05, ra + 0.01), (b1 - b0 - 0.03, rb + 0.02), (b1 - b0, rb), (b1 - b0, rb - 0.05)], METAL, w, sides=14, g=lambda j, k: (0.1, 0.5, 0.95, 0.6, 0.8, 0.2)[j])
elif FORM == 'ram':
    # A crest of lapped, gilt-edged plates in its rider's colour, from the brow over the neck to the saddle, standing high
    # behind the horns; a jewelled brow plate; dark harness with great buckles. The legs are left bare.
    neckplates(1, 88, 0.26, -0.38, 0.84, CLOTH, None, 0.0, 1.0); neckplates(3, 92, 0.3, -0.38, 0.84, CLOTH, TRIM, 0.13, 1.1, 0.04); face(-0.02, 0.6, 66, -0.1, 0.06, 0.35, pid=CLOTH, rim=TRIM); p, n = top(0.24); gem(epic, p + n * 0.09, n, 0.15, HW)
    cheststrap(epic, 0.3, 0.15, DARK, 0.3, (8, 15, 22)); cheststrap(epic, 0.72, 0.15, DARK, 0.3, (8, 22), s0 + 0.2)
elif FORM == 'sabre':
    # A helm with a jewel at the brow and points swept back past the ears, a curved plate over the shoulders and on each a
    # great pointed shield with a long jewel; the saddle's ends winged. Back, flanks and legs are left bare.
    face(-0.25, 0.5, 66, -0.1, 0.06, 0.42, rim=TRIM); p, n = top(0.04); gem(epic, p + n * 0.05, n, 0.095, HW)
    shell(epic, skin, back(-0.26, 0.1, lambda s: 74 * (0.8 + 0.2 * math.sin(math.pi * s))), 5, 18, lambda s, t: U * (0.14 + 0.06 * s), U * 0.05, METAL, g=G, rim=TRIM, rw=U * 0.055)
    for sd in (1, -1):
        h = on(-0.1, 68 * sd); n = (h[1] * 0.4 + X * sd * 0.8 + UPB * 0.2).normalized(); boss(epic, h[0] + n * U * 0.2, n, U * 0.52, h[2], 2, 0.42, math.pi, 0.42)
        for f, ln, u in ((-0.12, 0.4, 0.62), (-0.3, 0.5, 0.4)): h = skin.cast(hp(f, 1.2 * sd, u - 0.05), -X * sd - UP * 0.35, 3); h and spike(epic, h[0], X * sd * 0.7 + UP * 0.7 - HF * 0.9, ln, 0.065, HW, curl=UP * 0.18)
    cheststrap(epic, 0.4, 0.14, DARK, 0.03, ())
elif FORM == 'wolf':
    # An iron mask over brow and muzzle, tusks at the jaw, a wide collar of spikes behind the ears; the shins bound.
    face(-0.22, 0.98, 80, -0.12, 0.05, 0.25, 14, notch=0.78, eye=0.55)
    for k, f in enumerate((0.0, 0.2, 0.4)): p, n = top(f); spike(epic, p, n * 0.9 - HF * 0.7, (0.24, 0.2, 0.15)[k], 0.045, HW, ring=False)
    for s in (1, -1):
        h = skin.cast(hp(0.78, 1.2 * s, -0.2), -X * s, 3); p = h[0] if h else hp(0.78, 0.16 * s, -0.2); path(epic, curve(p - X * s * 0.03, UP * 0.55 + HF * 0.45 + X * s * 0.5, 0.44, UP * 0.2 - X * s * 0.12, 6), [0.066, 0.07, 0.062, 0.048, 0.028, 0.0], X, FLEECE, HW, sides=7, g0=0.35, g1=0.95)
        h = skin.cast(hp(0.12, 1.2 * s, 0.05), -X * s, 3); h and spike(epic, h[0], X * s + UP * 0.35 - HF * 0.6, 0.26, 0.05, HW, ring=False)
    W_ = [('Head', 0.6), ('Neck1', 0.4)] if 'Neck1' in rig.data.bones else HW; ad = (nk1 - nk0).normalized(); c0_ = nk0.lerp(nk1, 0.78); R_ = 0.6
    K.lathe(epic, c0_ - ad * 0.1, ad, [(0, R_), (0.03, R_ + 0.05), (0.17, R_ - 0.03), (0.2, R_ - 0.09), (0.09, R_ - 0.07), (0, R_)], METAL, W_, sides=22, g=lambda j, k: (0.25, 0.85, 0.75, 0.45, 0.1, 0.25)[j])
    uu, ww = K.frame(ad)
    for k in range(10): a = TAU * (k + 0.5) / 10; d = uu * math.cos(a) + ww * math.sin(a); spike(epic, c0_ + d * (R_ - 0.02), d + ad * 0.1, 0.44, 0.09, W_, METAL, ring=False)
    for up_, s, n in LEGS: leg(up_, n, *((0.75, 1.35) if up_[0] == 'F' else (0.2, 0.7)), 180, 0.03, LEATHER, bands(4), closed=True, rows=8)
    cheststrap(epic, 0.5, 0.14, LEATHER, 0.12)
elif FORM == 'raptor':
    # Hide armour in its tribe's colour, stitched and edged in bone: a mask with a great fan of feathers behind it, lapped
    # plates down the back past the saddle on to the tail, toothed guards on the thighs, the shins bound.
    face(-0.2, 0.66, 96, -0.05, 0.06, 0.4, pid=CLOTH, rim=FLEECE)
    for k in range(9):
        a = (k - 4) / 4; d = (UP * (0.55 - 0.3 * abs(a)) - HF * 1.0 + X * a * 0.75).normalized(); path(epic, curve(hp(-0.16, 0.2 * a, 0.22 - 0.1 * abs(a)), d, 0.5 - 0.12 * abs(a), UP * 0.1, 6), [0.014, 0.034, 0.05, 0.052, 0.034, 0.0], d.cross(X * math.cos(a) + UP * -math.sin(a)), TRIM, HW, flat=0.25, sides=6, g0=0.25, g1=0.9)
    TB = [bone(f'Tail{i}')[0] for i in range(1, 9) if f'Tail{i}' in rig.data.bones]; P_ = [A0 + (A1 - A0) * 0.72] + TB[:4]; L_ = [0]
    for a, b in zip(P_, P_[1:]): L_.append(L_[-1] + (b - a).length)
    def along(d): k = max(j for j in range(len(L_)) if L_[j] <= d + 1e-9); k = min(k, len(P_) - 2); return P_[k].lerp(P_[k + 1], (d - L_[k]) / (L_[k + 1] - L_[k]))
    for k in range(6):
        ln = min(L_[-1], 0.95) / 6; shell(epic, skin, round_(along(ln * k), along(min(L_[-1], ln * (k + 1.35))), lambda s, k=k: (74 - 4 * k) * (1 - 0.35 * s)), 4, 12, lambda s, t: U * (0.07 + 0.13 * s), U * 0.05, CLOTH, g=G, rim=FLEECE, rw=U * 0.06, far=0.8)
    for s, n in ((1, 'L'), (-1, 'R')):
        a, b = bone(f'BackUpLeg.{n}'); out = X * s
        tooth = lambda t: abs(2 * ((t * 4) % 1) - 1); shell(epic, skin, round_(a, b, 84, up=out, S=lambda t: (-0.22, 0.4 + 0.1 * tooth(t))), 5, 24, U * 0.09, U * 0.05, CLOTH, g=lambda s, t: 0.7 - 0.25 * s, rim=FLEECE, rw=U * 0.05, far=0.42)
        leg('BackLowLeg', n, 0.15, 0.8, 180, 0.03, LEATHER, bands(4), closed=True, rows=8, far=0.5)
    cheststrap(epic, 0.45, 0.16, LEATHER, 0.04, ())
else:
    # The machine's: long curved fins swept from the prow back past the saddle, tall fins on the head, and a bank of great
    # perforated exhausts either side, alight inside.
    hw = [('hips', 1.0)]
    def fin(P, w, wt, pid, nref, sides=8): path(epic, P, [w * k for k in (0.25, 0.75, 1.0, 1.0, 0.8, 0.45, 0.0)], nref, pid, wt, flat=0.16, sides=sides, g0=0.45, g1=0.95)
    def bez(a, b, c, d, n=7): return [a * (1 - t) ** 3 + b * 3 * t * (1 - t) ** 2 + c * 3 * t * t * (1 - t) + d * t ** 3 for t in (i / (n - 1) for i in range(n))]
    for sd in (1, -1):
        m = lambda x, y, z: V((x * sd, y, z))
        fin(bez(m(0.2, -0.62, 1.24), m(0.62, -0.4, 1.16), m(0.66, 0.3, 1.3), m(0.72, 0.95, 1.86)), 0.17, hw, CLOTH, X * sd * 0.8 - Z * 0.6)
        fin(bez(m(0.26, -0.5, 1.56), m(0.55, -0.25, 1.56), m(0.5, 0.35, 1.74), m(0.5, 0.95, 2.2)), 0.12, hw, TRIM, X * sd * 0.8 + Z * 0.5)
        for y, z, ln, r in ((0.14, 1.64, 0.9, 0.125), (0.12, 1.38, 0.78, 0.11)):
            a = V((0.46 * sd, y, z)); d = V((0.4 * sd, 0.9, 0.22)).normalized(); K.lathe(epic, a, d, [(-0.02, 0.001), (0, r * 0.7), (0.05, r * 0.85), (ln, r * 1.35), (ln, r * 1.12), (ln * 0.7, r * 0.9), (ln * 0.7, 0.001)], METAL, hw, sides=12, g=lambda j, k: (0.2, 0.4, 0.7, 0.95, 0.2, 0.05, 0.0)[j]); uu, ww = K.frame(d)
            ball(epic, a + d * ln * 0.8, r * 0.98, GEM, hw, (1, 1, 1), None, 8, 5, 0.9)
            for j in range(4):
                for k in range(5): q = TAU * (k + 0.5 * (j % 2)) / 5; t = 0.22 + 0.2 * j; ball(epic, a + d * ln * t + (uu * math.cos(q) + ww * math.sin(q)) * r * (0.83 + 0.5 * t), 0.02, DARK, hw, (1, 1, 1), None, 4, 3, 0.1)
        fin(bez(hp(-0.05, 0.34 * sd, 0.6), hp(-0.2, 0.5 * sd, 1.0), hp(-0.5, 0.55 * sd, 1.35), hp(-1.1, 0.6 * sd, 1.6)), 0.085, HW, CLOTH, X * sd)
        n = 'L' if sd > 0 else 'R'; k_ = bone(f'shin.{n}')[0]; fin(bez(k_ + m(0.05, -0.16, -0.1), k_ + m(0.05, -0.24, 0.1), k_ + m(0.05, -0.2, 0.26), k_ + m(0.05, -0.05, 0.42)), 0.075, [(f'thigh.{n}', 1.0)], CLOTH, Y)
    fin(bez(hp(0.35, 0, 0.72), hp(0.1, 0, 1.1), hp(-0.25, 0, 1.5), hp(-0.95, 0, 1.85)), 0.1, HW, CLOTH, X)
    h = skin.cast(V((0, -3, 1.34)), Y); gem(epic, h[0] - Y * 0.03, -Y, 0.07, hw)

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
    cols = [((20, 30, 90), (60, 90, 200)), ((90, 50, 14), (255, 214, 110)), ((44, 24, 14), (176, 110, 64)), ((40, 46, 60), (222, 228, 238)), ((14, 14, 20), (96, 96, 112)), ((60, 160, 255), (200, 240, 255)), ((110, 92, 66), (246, 234, 208)), ((128, 128, 128), (128, 128, 128))]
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
for o in coat + sets: K.bind(o)  # (which puts them in the rig's own measure: the raptor's is drawn at 0.3)
h = on((s0 + s1) / 2, 0); print('SEAT', FORM, tuple(round(v, 3) for v in h[0]))
rig.data.pose_position = 'POSE'
bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/mount_{FORM}.blend')
def export(name, objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in [rig] + objs: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=f'{OUT}/{name}.glb', export_format='GLB', use_selection=True, export_animation_mode='ACTIONS', export_skins=True)
export(f'mount_{FORM}', coat + sets)
if os.environ.get('CHECK'): export(f'check_{FORM}_plain', coat + [sets[0], sets[2]]); export(f'check_{FORM}_epic', coat + sets[1:])
