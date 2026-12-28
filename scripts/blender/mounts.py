# The mounts: six beasts to ride, after vanilla WoW's (the human's horse, the dwarf's ram, the night elf's sabre, the
# gnome's mechanostrider, the orc's wolf, the troll's raptor), each with two sets of tack on the one model: a saddle,
# cloth and bridle for the ordinary ones, and for the epic ones of level 60 a full suit of armour: a face plate, a
# plated neck, a breastplate, a plated rump over a long cloth, greaves, gems that glow, and each kind's own flourish.
# The game shows one set or the other, and paints the tack from a few colours a mount (src/ui/mounts.ts), so its
# corners' place in the texture is only which part (across) and how light (up): no picture of its own.
# Laid over the body by mountkit's `shell`, so it follows the back and bends with it. Horse and ram: mountbodies.py;
# sabre and wolf: mountbeasts.py; the raptor and strider are the mobs' own (raptor.py, gnomebots.py; models branch).
#
# The rare ones, dropped by their own mobs (2026-12-23), are more forms of the same: `charger` (the horse in a long skirt of
# cloth: steel for the Warhorse, gold for the Charger), `kodo` (the plains' kodo in spiked war plate), and `bones` and `tank` (rarebodies.py). The warlocks' two are felsteed.py's.
#
#   python scripts/blender/mounts.py <body .blend> <out dir> horse|ram|sabre|wolf|raptor|strider|charger|bones|kodo|tank [coat.png]
# writes <out>/mount_<form>.glb and .blend
import bpy, math, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from mountkit import *
import mountfar
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]; BEAST = 'horse' if FORM in ('charger', 'bones') else FORM; FAR = FORM in mountfar.MEASURES; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(SRC)); scene = K.scene = bpy.context.scene; K.OUT = OUT
rig = K.rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
if rig.animation_data: rig.animation_data.action = None
for pb in rig.pose.bones: pb.location = (0, 0, 0); pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = (1, 0, 0, 0); pb.scale = (1, 1, 1)
rig.data.pose_position = 'REST'; bpy.context.view_layer.update()
gone = bpy.data.collections.get('removed-original-parts')
coat = [o for o in bpy.data.objects if o.type == 'MESH' and not (gone and o.name in gone.objects) and not o.name.startswith('Icosphere')]
if FAR: coat = mountfar.body(FORM, rig, coat)
for im in bpy.data.images:  # (an atlas kept beside its .blend, not in it)
    p = os.path.join(os.path.dirname(os.path.abspath(SRC)), f'{FORM}_texture.png')
    if im.source == 'FILE' and not im.packed_file and not os.path.exists(bpy.path.abspath(im.filepath)) and os.path.exists(p): im.filepath = p; im.reload()
if FORM in ('bones', 'tank'):  # (a body of its own, in the tack's colours)
    import rarebodies
    for o in coat: bpy.data.objects.remove(o)
    body, HEADF = getattr(rarebodies, FORM)(rig); coat = [body.build()]
import farbodies
OWNED = FORM in farbodies.BUILDS
if OWNED:   # (a body of its own, on a strip of its own colours: farbodies.py)
    for o in coat: bpy.data.objects.remove(o)
    body, HEADF = farbodies.BUILDS[FORM](rig); coat = [body.build()]; bare = Part('hide'); nv, nf = body.core; bare.add(body.verts[:nv], body.faces[:nf], 0, 0.5, body.bone[:nv]); bare = bare.build()
if len(args) > 3:  # (another of its coats, in place of the body's own)
    im = bpy.data.images.load(os.path.abspath(args[3])); im.pack()
    for o in coat:
        for m in o.data.materials:
            for n in (m.node_tree.nodes if m and m.node_tree else ()):
                if n.type == 'TEX_IMAGE': n.image = im
for o in coat + ([bare] if OWNED else []): w = o.matrix_world.copy(); o.parent = None; o.data.transform(w); o.matrix_world.identity(); [o.modifiers.remove(m) for m in list(o.modifiers) if m.type == 'ARMATURE']
if FORM == 'charger':   # (its mane's all under the plate: only the tail's kept)
    import bmesh
    for o in coat:
        if 'mane' in o.name:
            b_ = bmesh.new(); b_.from_mesh(o.data); bmesh.ops.delete(b_, geom=[v for v in b_.verts if v.co.y < 0.9], context='VERTS'); b_.to_mesh(o.data); b_.free()
if FORM == 'raptor':    # (none of the wild one's beads, wraps and feathers)
    for o in [o for o in coat if 'Trappings' in o.name or 'original' in o.name]: coat.remove(o); bpy.data.objects.remove(o)
skin = Skin([o for o in coat if 'fur' not in o.name and 'Trappings' not in o.name], mountfar.LOOSE.get(FORM, mountfar.LOOSE['']) if FAR else 'Tail' if BEAST in ('horse', 'ram', 'sabre', 'wolf') else None)
if OWNED: skin = Skin([bare]); bpy.data.objects.remove(bare)
CLOTH, TRIM, LEATHER, METAL, DARK, GEM, FLEECE = range(7); NCOL = 8
plain, epic, both, battle = Part('tack_plain'), Part('tack_epic'), Part('tack_both'), Part('tack_battle')  # (battle: what only the Black Battlestrider has over the swift ones')
more = {}   # (any other set, by name: what only some of a kind wear)
tset = lambda n: {'plain': plain, 'epic': epic, 'both': both, 'battle': battle}.get(n) or more.setdefault(n, Part(f'tack_{n}'))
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
C = mountfar.MEASURES[FORM] if FAR else dict(
  horse=dict(U=1.0, axis=((0, -0.95, 2.62), (0, 1.5, 2.72)), seat=(0.12, 0.5), cloth=(0.05, 0.6), girth=0.13, neck=((0, -1.25, 2.9), (0, -2.15, 4.0)), chest=((0, -0.95, 3.0), (0, -0.95, 2.05)), rump=(0.6, 1.12)),
  ram=dict(U=1.08, axis=((0, -0.8, 2.7), (0, 1.55, 2.75)), seat=(0.24, 0.62), cloth=(0.18, 0.76), girth=0.3, neck=((0, -0.85, 3.1), (0, -2.1, 3.35)), chest=((0, -1.0, 3.0), (0, -1.0, 2.2)), rump=(0.7, 1.12)),
  sabre=dict(U=0.74, axis=((0, -0.6, 1.42), (0, 1.35, 1.46)), seat=(0.18, 0.56), cloth=(0.1, 0.66), girth=0.22, neck=((0, -0.85, 1.6), (0, -1.75, 1.55)), chest=((0, -0.7, 1.5), (0, -0.7, 0.85)), rump=(0.62, 1.05)),
  wolf=dict(U=0.72, axis=((0, -0.6, 1.62), (0, 0.85, 1.66)), seat=(0.3, 0.78), cloth=(0.24, 0.86), girth=0.42, neck=((0, -0.9, 1.7), (0, -1.75, 1.9)), chest=((0, -0.6, 1.7), (0, -0.6, 1.02)), rump=(0.72, 1.12)),
  raptor=dict(U=0.4, axis=((0, -0.72, 1.14), (0, 0.3, 0.86)), seat=(0.14, 0.62), cloth=(0.05, 0.74), girth=0.2, neck=((0, -0.86, 1.36), (0, -0.95, 1.62)), chest=((0, -0.45, 1.3), (0, -0.3, 0.75)), rump=(0.74, 1.2)),
  strider=dict(U=0.42, axis=((0, -0.42, 1.46), (0, 0.5, 1.36)), seat=(0.2, 0.75), cloth=(0.12, 0.84), girth=0.5, neck=((0, -0.5, 1.6), (0, -0.63, 1.9)), chest=((0, -0.1, 1.75), (0, -0.1, 1.15)), rump=(0.8, 1.05)),
  kodo=dict(U=1.1, axis=((0, -1.6, 3.2), (0, 2.4, 2.8)), seat=(0.13, 0.4), cloth=(0.08, 0.5), girth=0.2, neck=((0, -2.0, 3.0), (0, -3.5, 1.7)), chest=((0, -1.6, 3.2), (0, -1.6, 1.6)), rump=(0.62, 0.98)),
  tank=dict(U=0.43, axis=((0, -0.35, 1.1), (0, 0.9, 1.15)), seat=(0.0, 0.42), cloth=(-0.05, 0.46), girth=0.2, neck=((0, -0.2, 1.16), (0, -1.18, 0.84)), chest=((0, -0.3, 1.3), (0, -0.3, 0.8)), rump=(0.7, 1.0)),
)[BEAST]
U = C['U']; A0, A1 = V(C['axis'][0]), V(C['axis'][1]); ALEN = (A1 - A0).length; AX = (A1 - A0).normalized(); UPB = X.cross(AX); UPB = UPB if UPB.z > 0 else -UPB
back = lambda lo, hi, A, S=None: round_(A0.lerp(A1, lo) if hi != lo else A0, A0 + (A1 - A0) * hi, A, S=S)
def on(s, a):
    """The skin on the back's axis at s, a degrees round from the top (left positive)."""
    o = A0 + (A1 - A0) * s; d = UPB * math.cos(rad(a)) + X * math.sin(rad(a)); h = skin.cast(o + d * 3, -d, 3) or skin.near(o + d); return h
s0, s1 = C['seat']; c0, c1 = C['cloth']
PLAIN = ('horse', 'ram', 'sabre', 'wolf', 'raptor', 'strider', 'charger')  # (the others are only ever armoured)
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
EDGE = FLEECE if BEAST in ('horse', 'ram') and FORM != 'bones' else DARK
if FORM in PLAIN: saddle(plain, 0, CLOTH if FORM == 'wolf' else LEATHER, EDGE)
if not FAR: saddle(epic, 1.5 if FORM in ('sabre', 'wolf', 'ram') else -0.55 if FORM == 'kodo' else 0.4, CLOTH if FORM == 'kodo' else LEATHER, TRIM if FORM in ('sabre', 'ram', 'charger', 'bones', 'kodo', 'tank') else DARK if FORM == 'horse' else EDGE)
# ---- What's under it, as each kind has it: the horse's and ram's square cloth with a gilt border, the cat's ragged one,
# the wolf's pelt; nothing under the raptor's or the machine's ----
pts_ = lambda s, n=3: abs(math.sin(math.pi * n * s))
under = lambda part, A, pid=CLOTH, rim=TRIM, a=c0, b=c1, n=12: shell(part, skin, back(a, b, A), n, 26, U * 0.055, U * 0.035, pid, g=lambda s, t: 0.62 - 0.3 * abs(2 * t - 1) + 0.06 * math.sin(s * 25), rim=rim, rw=U * 0.055)
ragged = lambda A, n=4, k=0.2: lambda s: A * (1 - k + k * abs(2 * ((s * n) % 1) - 1))
if FORM in ('horse', 'ram', 'charger'): under(plain, 86 if FORM == 'ram' else 100); under(epic, 86 if FORM == 'ram' else 100)
elif FORM in ('bones', 'kodo'): under(epic, 104)
elif FORM == 'tank': under(epic, 62, LEATHER)
elif FORM == 'sabre': under(plain, ragged(92, 5), CLOTH, None, n=20); under(epic, 78)
elif FORM == 'wolf': under(plain, ragged(84, 5, 0.3), FLEECE, None, n=20); under(epic, ragged(98, 5, 0.25), FLEECE, None, n=20)
elif FORM == 'raptor': under(epic, 70)

# ---- Bridle and reins: the horse, the ram and the raptor are bridled; the cats and wolves are ridden without ----
hf = (mountfar.head(FORM) if FAR else None) or head_frame()
if FORM == 'raptor': a, b = bone('Head'); HF = V((0, -0.98, -0.12)).normalized(); UP = HF.cross(X); UP = UP if UP.z > 0 else -UP; hf = (a, HF, UP, 0.36)
elif FORM == 'kodo': HF = V((0, -0.98, -0.2)).normalized(); hf = (V((0, -3.5, 1.5)), HF, X.cross(HF) if X.cross(HF).z > 0 else -X.cross(HF), 1.45)
elif FORM in ('bones', 'tank'): hf = HEADF
elif FORM == 'strider': hf = (V((0, -0.62, 2.34)), V((0, -1, -0.06)).normalized(), Z, 0.34)
H, HF, UP, HS = hf; HW = [('Head' if 'Head' in rig.data.bones else 'head', 1.0)]
hp = lambda f, x, u: H + (HF * f + X * x + UP * u) * HS
def bit(f): h = skin.cast(hp(f, 1.6, -0.12), -X, 3 * HS); return h[0] if h else hp(f, 0.2, -0.12)
nk0, nk1 = V(C['neck'][0]), V(C['neck'][1])
if FORM in ('horse', 'ram', 'raptor', 'charger', 'bones'):
    fb, fe = {'horse': (0.78, 0.12), 'ram': (0.68, 0.14), 'raptor': (0.72, 0.1)}[BEAST]
    def ringstrap(part, f, wide, pid=LEATHER, u0=-0.08):
        shell(part, skin, round_(hp(f - wide / 2, 0, u0), hp(f + wide / 2, 0, u0), 180, up=UP), 1, 18, U * 0.02, U * 0.02, pid, g=0.55, closed=True, far=1.2 * HS)
    ringstrap(both, fb, 0.09)
    if FORM not in ('raptor', 'bones'): ringstrap(plain, fe, 0.09)
    for s in (1, -1):
        b0 = bit(fb); b0 = V((abs(b0.x) * s, b0.y, b0.z)); e0 = bit(fe); e0 = V((abs(e0.x) * s, e0.y, e0.z))
        strap(both, [b0, b0.lerp(e0, 0.5) + X * 0.05 * s, e0], 0.075 * HS, LEATHER, U * 0.02, U * 0.005, 8)
        ball(both, b0 + X * s * U * 0.03, U * 0.075, METAL, HW, (0.5, 1, 1), g=0.85)
    # from the bit back along the neck to the pommel; the raptor's stand out before its chest in a great stiff loop
    pom = on(s0 + 0.03, 0); pomp = pom[0] + pom[1] * U * 0.42
    for s in (1, -1):
        b0 = bit(fb); b0 = V((abs(b0.x) * s, b0.y, b0.z)) + X * s * U * 0.05; mid = []
        for t in (0.75, 0.2):
            c = nk0.lerp(nk1, t); d = (X * s + UPB * 0.25).normalized(); h = skin.cast(c + d * 3, -d, 3) or skin.near(c); mid.append(h[0] + d * U * (0.2 if FORM in ('horse', 'charger') else 0.1 if BEAST in ('horse', 'ram') else 0.42 if t > 0.5 else 0.3))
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
        d = V((math.sin(rad(a)), -math.cos(rad(a)), 0.0)); h = skin.cast(q, d, 3) if FORM in ('ram', 'sabre', 'wolf') else skin.cast(q + d * 3, -d, 3); L.append(h[0] if h else skin.near(q + d)[0])
    s_ = s0 + 0.05 if s_ is None else s_; strap(part, [on(s_, -58)[0]] + L + [on(s_, 58)[0]], U * wide, pid, U * 0.03, U * off, 30, buckle=buckle)
if FORM in ('horse', 'ram', 'raptor', 'charger'): cheststrap(plain, 0.5, 0.13, LEATHER, 0.26 if FORM == 'ram' else 0.02)
if FORM == 'raptor':  # the horn on its nose, long, dark and swept up and forward
    p = hp(0.66, 0, 0.2); path(both, curve(p, HF * 0.75 + UP * 0.7, 0.5, UP * 0.2, 8), [0.09, 0.088, 0.078, 0.064, 0.048, 0.032, 0.016, 0.0], X, DARK, HW, sides=8, g0=0.5, g1=0.95)
    hd_ = next(o for o in coat if 'Head' in o.name); b_ = __import__('bmesh').new(); b_.from_mesh(hd_.data); left = set(b_.verts)      # (in place of the wild one's own)
    while left:
        q = [left.pop()]; isle = []
        while q: v = q.pop(); isle.append(v); [(left.discard(w), q.append(w)) for e in v.link_edges for w in (e.other_vert(v),) if w in left]
        c = sum((v.co for v in isle), V((0, 0, 0))) / len(isle); f_, u_ = (c - H).dot(HF) / HS, (c - H).dot(UP) / HS
        if len(isle) < 300 and abs(c.x) < 0.02: print('ISLE', len(isle), round(f_, 2), round(u_, 2))
        if abs(c.x) < 0.02 and f_ > 0.5 and u_ > 0.22 and len(isle) < 300: __import__('bmesh').ops.delete(b_, geom=isle, context='VERTS')
    b_.to_mesh(hd_.data); b_.free()
    # the spines down its back, neck to tail, in the hide's own second colour: a corner of the atlas where its stripes are
    import bmesh, numpy as np
    body = next(o for o in coat if 'Body' in o.name); im = next(n.image for m in body.data.materials for n in m.node_tree.nodes if n.type == 'TEX_IMAGE'); w_, h_ = im.size; px = np.array(im.pixels[:], np.float32).reshape(h_, w_, 4)
    uvl = body.data.uv_layers.active; uvs = [tuple(d.uv) for d in uvl.data]; tex = np.array([px[int(v % 1 * h_) % h_, int(u % 1 * w_) % w_, :3] for u, v in uvs]); far_ = tex[:, 2] + tex[:, 1] * 1.5 - tex[:, 0] * 2 - 1.5 * np.abs(tex[:, 1] * 1.25 - tex[:, 2]); stripe = uvs[int(np.argsort(far_)[-len(far_) // 40])]
    print('STRIPE', stripe, tex[int(np.argsort(far_)[-len(far_) // 40])])
    P = []; ys = [-0.86 + 0.13 * i for i in range(24)]
    for i, y in enumerate(ys):
        h = skin.cast(V((0, y, 6)), -Z, 12)
        if h and not s0 - 0.12 < (h[0] - A0).dot(AX) / ALEN < s1 + 0.12: P.append((h, y))
    me = bpy.data.meshes.new('spines'); vs, fs, wts = [], [], []
    for k, (h, y) in enumerate(P):
        t = k / max(len(P) - 1, 1); H_ = (0.09 + 0.06 * math.sin(math.pi * min(1, t * 1.4))) * (1 - 0.55 * max(0, t - 0.4) / 0.6); n_ = h[1]; f_ = (Y - n_ * n_.dot(Y)).normalized(); b = h[0] - n_ * 0.03; q = len(vs)
        vs += [b - f_ * H_ * 0.62, b + X * 0.026, b + f_ * H_ * 0.45, b - X * 0.026, b + n_ * (H_ + 0.03) + f_ * H_ * 0.75]; fs += [(q, q + 1, q + 4), (q + 1, q + 2, q + 4), (q + 2, q + 3, q + 4), (q + 3, q, q + 4)]; wts.append(h[2])
    me.from_pydata([tuple(v) for v in vs], [], fs); me.update(); b_ = bmesh.new(); b_.from_mesh(me); bmesh.ops.recalc_face_normals(b_, faces=b_.faces); b_.to_mesh(me); b_.free(); sp = bpy.data.objects.new('Raptor_spines', me); scene.collection.objects.link(sp); me.materials.append(body.data.materials[0]); uv = me.uv_layers.new(name=uvl.name)
    for d in uv.data: d.uv = stripe
    for k, w in enumerate(wts):
        for b, x in w: g = sp.vertex_groups.get(b) or sp.vertex_groups.new(name=b); g.add(range(k * 5, k * 5 + 5), x, 'REPLACE')
    coat.append(sp)

# ---- The swift ones' armour: each kind's own (mobs/mount_*/reference-brief.md on the models branch) ----
G = lambda s, t: 0.72 - 0.38 * abs(2 * t - 1) ** 1.3
r0, r1 = C['rump']
def neckplates(n, A, off=0.1, lo=0.0, hi=1.0, pid=METAL, rim=METAL, rise=0.06, lap=1.3, edge=0.055, part=None):
    for k in range(n):
        a, b = lo + (hi - lo) * k / n, lo + (hi - lo) * (k + lap) / n
        shell(part or epic, skin, round_(nk0 + (nk1 - nk0) * a, nk0 + (nk1 - nk0) * b, lambda s: A * (0.88 + 0.12 * math.sin(math.pi * s))), 3, 14, lambda s, t, k=k: U * (off + rise * s), U * 0.045, pid, g=G, rim=rim, rw=U * edge)
def face(f0, f1, A, u0=-0.15, off=0.045, narrow=0.45, rows=9, pid=METAL, rim=METAL, notch=0.35, eye=0.42, part=None):
    """The face plate, down the brow and nose, cut away round the eyes."""
    def wide(s): return A * (1 - narrow * sm((s - 0.25) / 0.5)) * (1 - notch * math.exp(-((s - eye) / 0.12) ** 2))
    shell(part or epic, skin, round_(hp(f0, 0, u0), hp(f1, 0, u0), wide, up=UP), rows, 14, HS * off, HS * 0.04, pid, g=G, rim=rim, rw=HS * 0.05, far=1.5 * HS)
def top(f): h = skin.cast(hp(f, 0, 2), -UP, 3 * HS); return (h[0], h[1]) if h else (hp(f, 0, 0.3), UP)
LEGS = [(up_, s, n) for up_ in ('FrontLowerLeg', 'BackLowerLeg') for s, n in ((1, 'L'), (-1, 'R'))]
def leg(up_, n, t0, t1, A, off, pid, g, rim=None, far=0.55, closed=False, rows=4, front=-Y, part=None):
    a, b = bone(f'{up_}.{n}'); shell(part or epic, skin, round_(a.lerp(b, t0), a.lerp(b, t1), A, up=front), rows, 12, U * off, U * 0.04, pid, g=g, rim=rim, rw=U * 0.05, far=far * U, closed=closed)
bands = lambda n: (lambda s, t: 0.62 if int(s * n * 2 + 0.01) % 2 else 0.4)

def skirt(part, top, foot, pid=CLOTH, rim=TRIM, flare=0.2, points=22, cut=0.14, off=0.12, folds=16, stiff=0.3, ragged_=0.0, n=66):
    """A long cloth hung all round the beast from under its saddlecloth: folds down it, its hem cut in points, bordered. It
    goes with the trunk, and a little with the legs behind it, so a gallop parts it."""
    c0_, c1_ = V((0, -1.15, 0)), V((0, 1.0, 0)); R_ = random.Random(4); P_, N_, W_, U1 = [], [], [], []
    for j in range(n):  # (round the outline: the breast, the off flank, the rump, the near flank)
        a = TAU * j / n; d = V((math.sin(a), -math.cos(a), 0)); o = c0_.lerp(c1_, sm(0.5 - 0.62 * math.cos(a))) + Z * top
        h = skin.cast(o + d * 4, -d, 4) or skin.near(o + d); k = skin.cast(o + Z * 0.4 + d * 4, -d, 4) or h; U1.append(k[0]); P_.append(h[0]); N_.append(d); ws = [(b, w) for b, w in h[2] if b in ('Back', 'Torso', 'Torso2', 'Torso3')] or [('Torso2' if P_[-1].y < 0 else 'Back', 1.0)]; t = sum(w for _, w in ws); W_.append([(b, w / t) for b, w in ws])
    for _ in range(4): P_, U1 = ([(q[j - 1] + q[j] * 2 + q[(j + 1) % n]) / 4 for j in range(n)] for q in (P_, U1))
    at_ = lambda j, t, o=0.03: (lambda q: V((q.x, q.y, top - (top - foot) * t)))(P_[j % n] + N_[j % n] * (off + flare * t + 0.05 * math.sin(TAU * folds * j / n) * t + o))
    rows = [-1, 0, 0.12, 0.3, 0.5, 0.7, 0.86, 0.93, 1.0]; m = len(rows)
    for face in (0, 1):
        vs, gs, ws, pids = [], [], [], []
        for i, t in enumerate(rows):
            for j in range(n):
                f = math.sin(TAU * folds * j / n); up_ = t < 0; t = max(t, 0)
                hem = cut * abs(2 * ((points * j / n) % 1) - 1) + ragged_ * R_.random(); z = top - (top - foot + hem) * t; q = P_[j] + N_[j] * (off + flare * t + 0.05 * f * t - 0.035 * face); q, z = (U1[j] + N_[j] * (0.07 - 0.035 * face), top + 0.36) if up_ else (q, z); vs.append(V((q.x, q.y, z)))
                gs.append((0.6 + 0.2 * f * t) if not face else 0.15); pids.append(rim if rim is not None and i >= m - 2 else pid)
                leg_ = ('FrontUpperLeg' if q.y < 0 else 'BackUpperLeg') + ('.L' if q.x > 0 else '.R'); k = stiff * t * clamp(abs(q.x) / 0.4) * clamp(abs(q.y - 0.15) / 0.8); ws.append([(b, w * (1 - k)) for b, w in W_[j]] + ([(leg_, k)] if k > 0.01 else []))
        fs = [(i * n + j, i * n + (j + 1) % n, i * n + n + (j + 1) % n, i * n + n + j) for i in range(m - 1) for j in range(n)]; part.add(vs, fs if not face else [f[::-1] for f in fs], pids, gs, ws)
    return at_, N_, W_, n
def flames(part, c, d, ln, r, w, n=1, spread=0.0, seed=1, pid=GEM):
    """Tongues of fire from a point: bright at the root, swept to a tip."""
    R_ = random.Random(seed)
    for _ in range(n): e = (d.normalized() + V((R_.uniform(-1, 1), R_.uniform(-1, 1), R_.uniform(-0.5, 0.5))) * spread).normalized(); l = ln * R_.uniform(0.7, 1.2); path(part, curve(c, e, l, Y * 0.25 * l + X * R_.uniform(-0.15, 0.15) * l, 6), [r * k for k in (0.6, 1.0, 0.85, 0.55, 0.28, 0.0)], X if abs(e.x) < 0.7 else Y, pid, w, flat=0.5, sides=6, g0=1.0, g1=0.42)
def horn(part, pts, r, pid=DARK, w=None, rings=True, g0=0.45, g1=1.0, sides=8):
    n = len(pts); path(part, pts, [r * (1 - i / (n - 1)) ** 0.75 * (1.1 if rings and i % 2 else 0.95) + 0.003 for i in range(n - 1)] + [0.0], X, pid, w or HW, sides=sides, g0=g0, g1=g1)
HOOFS = [(x * s, y, f'{f}.{n}', f'{l}.{n}') for x, y, f, l in ((0.42, -1.47, 'FF', 'FrontLowerLeg'), (0.42, 1.67, 'FFB', 'BackLowerLeg')) for s, n in ((1, 'L'), (-1, 'R'))]

def side(p0, p1, a0, a1, s, up=None):
    """The way out from an axis on one side only: t swings from a0 to a1 degrees down from the top."""
    p0, p1 = V(p0), V(p1); ax = (p1 - p0).normalized(); u = V(up) if up is not None else X.cross(ax); u = (u - ax * u.dot(ax)).normalized(); u = u if up is not None or u.z > 0 else -u; sd = u.cross(ax).normalized(); sd = sd if sd.x * s > 0 else -sd
    return lambda q, t: (lambda a: (p0.lerp(p1, q(t) if callable(q) else q), u * math.cos(a) + sd * math.sin(a)))(rad(a0 + (a1 - a0) * t))
def shield(part, c, nn, down, ln, wd, w, NI=9, NJ=8, thick=0.07, belly=0.2, waist=0.0, knob=0.09, swirl=True):
    """A long shield hung from c: broad above, a point at the foot, a ridge down it, rimmed, a stud or two and a scroll on it."""
    nn = V(nn).normalized(); down = V(down); down = (down - nn * down.dot(nn)).normalized(); sd = nn.cross(down).normalized(); vs, gs, pids, fs = [], [], [], []; m = NJ + 1; cnt = (NI + 1) * m
    def surf(t, v):
        half = wd * (0.86 + 0.14 * math.sin(math.pi * min(1, t * 1.15 + 0.1)) - waist * math.sin(math.pi * clamp(t * 2.2))) * (1 - max(0, (t - 0.45) / 0.55) ** 1.9); return c + down * (t * ln + (0.1 * (1 - abs(v)) if t < 0.05 else 0)) + sd * half * v + nn * (belly * (1 - v * v) + 0.05 * (1 - abs(v)) + 0.1 * math.sin(math.pi * t))
    for f_ in (1, 0):
        for i in range(NI + 1):
            for j in range(m): t, v = i / NI, 2 * j / NJ - 1; edge = j in (0, NJ) or i in (0, NI); vs.append(surf(t, v) + nn * ((0.035 if edge else 0) if f_ else -thick)); gs.append((0.95 if edge else 0.55 + 0.4 * (1 - abs(v)) - 0.15 * t) if f_ else 0.1); pids.append(TRIM if edge else METAL)
    for i in range(NI):
        for j in range(NJ): q = (i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j); fs += [q, tuple(k + cnt for k in q[::-1])]
    ring = list(range(m)) + [i * m + NJ for i in range(1, NI + 1)] + [i * m for i in range(NI, 0, -1)]; fs += [(a, b, b + cnt, a + cnt) for a, b in zip(ring, ring[1:] + ring[:1]) if a != b]
    part.add(vs, fs, pids, gs, w)
    if swirl:
        for e in (1, -1): path(part, [surf(0.16 + 0.5 * k, e * (0.62 - 0.45 * k ** 2)) + nn * 0.03 for k in (i / 7 for i in range(8))], [0.0, 0.03, 0.04, 0.045, 0.04, 0.035, 0.025, 0.0], nn, TRIM, w, sides=5, g0=0.7, g1=0.9)
    for e in ((0.45, -0.45) if knob else ()): gem(part, surf(0.42, e) + nn * 0.03, nn, knob, w)
    return surf, nn
def rivets(part, pts, r=0.045, pid=TRIM):
    for h in pts: h and ball(part, h[0] + h[1] * (h[3] if len(h) > 3 else 0.1), r, pid, h[2], (1, 1, 0.6), Z.rotation_difference(h[1]), 7, 5, 0.9)
def sideneck(part, n, a0, a1, off, lo, hi, lap=1.35, skew=0.22, rise=0.08):
    """Laps of plate down each side of the neck, under the mane: their feet swept back to a corner, studded along the foot."""
    for s in (1, -1):
        for k in range(n):
            a, b = lo + (hi - lo) * k / n, lo + (hi - lo) * (k + lap) / n; at = side(nk0 + (nk1 - nk0) * a, nk0 + (nk1 - nk0) * b, a0, a1 * (0.86 + 0.14 * (1 - k / n)), s, NUP)
            f = lambda q, t, at=at: at(q - skew * abs(2 * t - 1.0) ** 1.5 * (1 if t > 0.5 else -0.6), t)
            shell(part, skin, f, 4, 8, lambda q, t, k=k: U * (off + rise * q), U * 0.05, METAL, g=lambda q, t: 0.88 - 0.4 * t - 0.12 * q, rim=METAL, rw=U * 0.035)
            for t in (0.8,): o, d = f(0.55, t); h = skin.cast(o + d * 3, -d, 3); rivets(part, [h and (*h, U * (off + 0.1))], 0.05)
NUP = X.cross((nk1 - nk0).normalized()); NUP = NUP if NUP.z > 0 else -NUP
def fatrein(part, r, pid, studs=0, sagz=2.62, sagy=-2.0, ringed=False):
    """A broad rein slung from the bit down before the chest and back up to the saddle."""
    for s in (1, -1):
        b0 = bit(0.78); b0 = V((abs(b0.x) * s, b0.y, b0.z)) + X * s * 0.08; ctrl = [b0, V((0.52 * s, sagy - 0.25, (b0.z + sagz) / 2 - 0.12)), V((0.72 * s, sagy + 0.3, sagz)), V((0.98 * s, -1.05, sagz + 0.25)), on(s0 + 0.02, 34 * s)[0] + V((0.14 * s, 0, 0.1))]; P, W = [], []; n = 16 if not ringed else 26
        for i in range(n + 1):
            q = i / n * 4; k = min(int(q), 3); t = q - k; g = lambda j: ctrl[clamp(j, 0, 4)]; a, b, c, d = g(k - 1), g(k), g(k + 1), g(k + 2); p = 0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
            h = skin.near(p); p = p if (p - h[0]).dot(h[1]) > r * 1.6 else h[0] + h[1] * r * 1.6; P.append(p); u = i / n; tw = [('Torso2', 1.0)]; W.append(HW if u < 0.05 else [('Head', 1 - u / 0.4), ('Neck1', u / 0.4)] if u < 0.4 else [('Neck1', (0.6 - u) / 0.2), ('Torso2', 1 - (0.6 - u) / 0.2)] if u < 0.6 else tw)
        path(part, P, [r * (1.35 if ringed and i % 5 == 0 else 1) for i in range(n + 1)], X, pid, W, flat=0.45 if not ringed else 1.0, sides=8, g0=0.75, g1=0.75)
        if studs: [ball(part, P[i] + X * s * r * 0.45, r * 0.55, TRIM, W[i], (0.6, 1, 1), g=0.95) for i in range(1, n, studs)]
def eyes(part, r=0.075):
    for s in (1, -1): h = skin.cast(hp(0.34, 1.5 * s, 0.07), -X * s, 3 * HS); h and ball(part, h[0] + X * s * 0.045, r, GEM, HW, (0.6, 1.3, 1.0), Y.rotation_difference(HF), 10, 7, 0.95)
_u, _w = K.frame(Z); TOE = math.atan2(-_w.y, -_u.y)
def sabatons(part, pid=METAL):
    """Steel over the hooves, lap over lap, flaring to the ground and drawn to a toe, bolted at the side."""
    for x, y, f, l in HOOFS:
        for k, (b0, b1, ra, rb) in enumerate(((0.04, 0.26, 0.45, 0.36), (0.2, 0.42, 0.39, 0.31), (0.36, 0.62, 0.4, 0.31))):
            w = [(f, 1.0)] if k < 2 and f in rig.data.bones else [(l, 1.0)]; K.lathe(part, V((x, y + 0.05 * k, b0)), Z, [(0, ra - 0.05), (0, ra), (0.05, ra + 0.015), (b1 - b0 - 0.03, rb + 0.02), (b1 - b0, rb), (b1 - b0, rb - 0.05)], pid, w, sides=14, wob=lambda a, j: 1 + 0.2 * max(0, math.cos(a - TOE)) ** 6 * (j < 3), g=lambda j, k: (0.1, 0.5, 0.98, 0.6, 0.8, 0.2)[j])
            if k < 2: [ball(part, V((x + e * (ra + rb) / 2, y + 0.05 * k + 0.05, b0 + 0.1)), 0.05, TRIM, w, (0.6, 1, 1), g=0.95) for e in (1, -1)]

if FORM == 'charger':
    # The paladins'. The Warhorse in pale steel: laps from the withers to the ears, a mask with two short horns, a round
    # shoulder plate over a long one, a strap round a deep blue skirt with silver darts sewn down it. The Charger all in gold:
    # three horns up the brow, bands over the nose, a great shield at the breast and one at either shoulder.
    for part in (plain, epic):
        neckplates(8, 138, 0.18, -0.08, 1.12, part=part, rise=0.09, lap=1.4, edge=0.04); face(-0.06, 0.62, 100, part=part, notch=0.3, eye=0.38)
        for q in ((0.56, 0.7, 0.84) if part is epic else (0.6, 0.78)): shell(part, skin, round_(hp(q, 0, -0.08), hp(q + 0.13, 0, -0.08), 128, up=UP), 3, 14, HS * 0.05, HS * 0.035, METAL, g=G, rim=TRIM, rw=HS * 0.03, far=1.4 * HS)
        at_, N_, W_, n = skirt(part, 2.62, 1.0, folds=12, points=18, cut=0.2, flare=0.24); under(part, 88, CLOTH, TRIM, r0 - 0.03, r1 - 0.08)
        shell(part, skin, round_(ch0 + Z * 0.05, ch1, 112, up=-Y, S=lambda t: (0.16, 0.7)), 5, 20, U * 0.16, U * 0.05, CLOTH, g=lambda s, t: 0.6 - 0.15 * s, rim=TRIM, rw=U * 0.055, far=3.0, out=True)
        for i in range(18):   # the darts: a line down the cloth, a lozenge on it
            j = round((i + 0.5) * n / 18); P = [at_(j, t, 0.045) for t in (0.3, 0.45, 0.58, 0.64, 0.7, 0.76, 0.86)]; path(part, P, [0.0, 0.022, 0.03, 0.075, 0.03, 0.022, 0.0], N_[j % n], FLEECE, W_[j % n], flat=0.35, sides=6, g0=0.95, g1=0.85)
        P = [at_(j, 0.13, 0.05) for j in range(n + 1)]; path(part, P, [0.075] * (n + 1), Z, LEATHER, [W_[j % n] for j in range(n + 1)], flat=1.0, sides=6, g0=0.8, g1=0.8, cap=False)
        for j in range(0, n, 6): ball(part, at_(j, 0.13, 0.1), 0.085, TRIM, W_[j], (1, 1, 1), g=0.9)
        for s in (1, -1):   # plate over the haunch, bolted
            at = side(A0.lerp(A1, r0 + 0.12), A0.lerp(A1, r1 - 0.02), 16, 78, s); shell(part, skin, at, 6, 7, lambda q, t: U * (0.15 + 0.05 * math.sin(math.pi * q)), U * 0.05, METAL, g=lambda q, t: 0.9 - 0.4 * t, rim=TRIM, rw=U * 0.06)
            rivets(part, [(*skin.cast((lambda o, d: o + d * 3)(*at(q, t)), -at(q, t)[1], 3), 0.2) for q in (0.25, 0.7) for t in (0.3, 0.7)])
    TW = [('Torso2', 1.0)]
    brow = tset('horns')
    for s in (1, -1):
        shield(plain, V((0.8 * s, -1.42, 2.62)), (s, -0.75, 0.05), -Z, 1.25, 0.36, TW, belly=0.12, knob=0, swirl=False)   # the Warhorse's: a long plate, a round one over it
        c, nn = V((0.9 * s, -1.2, 2.85)), V((s, -0.5, 0.25)).normalized(); boss(plain, c, nn, 0.52, TW, gemr=0.0001); ball(plain, c + nn * 0.08, 0.3, METAL, TW, (1, 1, 0.55), Z.rotation_difference(nn), 14, 8, 0.85)
        p, n = top(0.06); spike(brow, p + X * s * 0.13, UP * 0.9 + X * s * 0.35 - HF * 0.25, 0.55, 0.085, HW, FLEECE, HF * 0.1)
        shield(epic, V((0.92 * s, -1.02, 3.0)), (s, -0.45, 0.1), (0.1 * s, 0, -1), 1.75, 0.6, TW, belly=0.18)
    shield(plain, V((0, -2.1, 2.74)), (0, -1, 0.1), (0, -0.05, -1), 1.35, 0.42, TW, belly=0.12, knob=0, swirl=False)
    shield(epic, V((0, -2.02, 2.95)), (0, -1, 0.12), (0, -0.1, -1), 2.05, 0.72, TW, belly=0.26, knob=0.1)
    for f, ln, r, d, c in ((0.24, 1.15, 0.13, UP * 0.95 + HF * 0.35, -HF * 0.32), (0.04, 0.72, 0.1, UP - HF * 0.05, -HF * 0.2), (-0.12, 0.45, 0.075, UP - HF * 0.3, -HF * 0.12)): p, n = top(f); spike(epic, p, d, ln, r, HW, METAL, c, sides=9)
    eyes(epic); fatrein(epic, 0.07, LEATHER, 0, 2.95, -2.1); sabatons(epic)
    for up_, y0, y1, z0 in (('FrontLowerLeg', -1.4, -1.35, 1.2), ('BackLowerLeg', 1.85, 1.8, 1.4)):
        for s, n in ((1, 'L'), (-1, 'R')): shell(epic, skin, round_((0.42 * s, y0, z0), (0.42 * s, y1, 0.42), 180, up=-Y), 12, 12, 0.05, 0.05, DARK, g=bands(6), closed=True, far=0.55)
    # The Crusader's: a pole behind the saddle, its banner hanging from a crossbar, a sun over a spear on it.
    ba = tset('banner'); h = on(s1 + 0.14, 0); foot = h[0] - h[1] * 0.05; top_ = foot + V((0, 0.42, 2.75)); w = h[2]; path(ba, [foot, foot.lerp(top_, 0.5), top_], [0.05, 0.045, 0.035], X, SPARE, w, sides=8, g0=0.4, g1=0.7)
    ball(ba, foot + V((0, 0.02, 0.12)), 0.11, METAL, w); horn(ba, [top_, top_ + Z * 0.16, top_ + Z * 0.34], 0.075, METAL, w, False); bar = top_ - Z * 0.22 + Y * 0.06; path(ba, [bar - X * 0.52, bar, bar + X * 0.52], [0.035] * 3, Z, SPARE, w, sides=7, g0=0.5, g1=0.7)
    for s in (1, -1): ball(ba, bar + X * 0.54 * s, 0.06, METAL, w, seg=8, rings=5)
    drop = [bar + V((0, 0.05 + 0.1 * math.sin(k * 1.1), -0.02 - 0.17 * k)) for k in range(9)]; path(ba, drop, [0.44, 0.45, 0.44, 0.43, 0.44, 0.43, 0.42, 0.36, 0.1], Y, DARK, w, flat=0.05, sides=12, g0=0.75, g1=0.45)
    path(ba, [p + V((0, 0, -0.03)) for p in drop], [0.49, 0.5, 0.49, 0.48, 0.49, 0.48, 0.47, 0.41, 0.14], Y, METAL, w, flat=0.025, sides=12, g0=0.7, g1=0.5)
    for e in (1, -1):
        c = drop[3] + V((0, 0.045 * e, 0)); path(ba, [c + Z * 0.36, c, c - Z * 0.44], [0.0, 0.035, 0.012], Y, FLEECE, w, flat=0.4, sides=6, g0=0.9, g1=0.8); ball(ba, c + Z * 0.06, 0.13, FLEECE, w, (1, 0.2, 1), g=0.85)
        for k in range(8): d = V((math.cos(k * TAU / 8 + 0.39), 0, math.sin(k * TAU / 8 + 0.39))); path(ba, [c + Z * 0.06 + d * 0.14, c + Z * 0.06 + d * 0.27], [0.04, 0.0], Y, FLEECE, w, flat=0.3, sides=5, g0=0.8, g1=0.8)
elif FORM == 'bones':
    rarebodies.horns(epic); mountfar.bareback(globals())
    # The undead's: a collar of studded pads at the foot of a bare neck, a ringed bar for a rein; plate on the breast; at either
    # shoulder a long shield with a horned skull hung on it; a tattered cloth, held by a band, to its fetlocks.
    at_, N_, W_, n = skirt(epic, 2.6, 0.98, CLOTH, None, 0.32, 13, 0.34, 0.14, 12, 0.3, 0.12)
    under(epic, 88, CLOTH, LEATHER, r0 - 0.03, r1 - 0.08); path(epic, [at_(j, 0.1, 0.05) for j in range(n + 1)], [0.085 * (1.3 if j % 8 == 0 else 1) for j in range(n + 1)], Z, METAL, [W_[j % n] for j in range(n + 1)], sides=6, g0=0.7, g1=0.7, cap=False)
    for a in range(-100, 101, 25):   # the collar's pads
        o = nk0.lerp(nk1, 0.12); ad = (nk1 - nk0).normalized(); d = NUP * math.cos(rad(a)) + X * math.sin(rad(a)); h = skin.cast(o + d * 3, -d, 3)
        if not h: continue
        t = ad.cross(d).normalized(); c = h[0] + d * 0.16; vs = [c + t * (0.19 * i) + ad * (0.2 * j) + d * k for k, m in ((-0.08, 1.0), (0.06, 1.0), (0.1, 0.78)) for i, j in ((-m, -m), (m, -m), (m, m), (-m, m))]
        fs = [(b + i, b + (i + 1) % 4, b + 4 + (i + 1) % 4, b + 4 + i) for b in (0, 4) for i in range(4)] + [(8, 9, 10, 11), (3, 2, 1, 0)]; epic.add(vs, fs, [LEATHER] * 4 + [METAL] * 4 + [LEATHER] * 4, [0.2] * 4 + [0.9] * 4 + [0.55] * 4, h[2]); gem(epic, c + d * 0.11, d, 0.05, h[2])
    shell(epic, skin, round_(ch0 + Z * 0.05, ch1, 62, up=-Y, S=lambda t: (0.06, 1.3 - 0.75 * abs(2 * t - 1) ** 1.3)), 9, 14, lambda s, t: U * (0.2 + 0.1 * (1 - abs(2 * t - 1))), U * 0.06, METAL, g=lambda s, t: 0.8 - 0.35 * abs(2 * t - 1), rim=TRIM, rw=U * 0.07, far=3.0, out=True)
    h = skin.cast(ch0.lerp(ch1, 0.42), -Y, 3); gem(epic, h[0] - Y * 0.36, -Y, 0.15, h[2]); fatrein(epic, 0.075, LEATHER, 0, 2.75, -2.05, True)
    for s in (1, -1):
        w = [('Torso2', 1.0)]; surf, fw = shield(epic, V((0.93 * s, -1.0, 2.95)), (s, -0.25, 0.08), (0.05 * s, 0, -1), 1.85, 0.52, w, belly=0.14, knob=0, swirl=False)
        for y, l in ((1.2, 0.55), (0.75, 0.4)): h = on((y + 0.95) / 2.45, 30 * s); spike(epic, h[0] + h[1] * 0.05, h[1] + Y * 0.5, l, 0.17, h[2], FLEECE, ring=False)   # shards of bone at the hip
        c = surf(0.36, 0) + fw * 0.06; sd = Z.cross(fw).normalized(); at = lambda f, x, u: c + fw * f + sd * x + Z * u; q = Y.rotation_difference(fw)
        ball(epic, at(0.06, 0, 0.1), 0.29, FLEECE, w, (1.05, 0.62, 0.9), q, 14, 10, 0.88); ball(epic, at(0.1, 0, -0.2), 0.2, FLEECE, w, (0.85, 0.7, 1.35), q, 12, 8, 0.82)
        for e in (1, -1):
            ball(epic, at(0.2, 0.12 * e, 0.02), 0.085, DARK, w, (1.15, 0.7, 0.75), q, 9, 6, 0.05); horn(epic, bezier(at(0.05, 0.22 * e, 0.14), at(0.08, 0.5 * e, 0.06), at(0.12, 0.66 * e, 0.14), at(0.16, 0.74 * e, 0.44), 9), 0.12, FLEECE, w, False, 0.75, 1.0)
        ball(epic, at(0.24, 0, -0.14), 0.045, DARK, w, (0.7, 0.7, 1.2), q, 6, 5, 0.05); ball(epic, at(0.17, 0, -0.36), 0.12, DARK, w, (1.0, 0.6, 0.45), q, 8, 5, 0.05)
        for k in range(5): p = at(0.25 - 0.02 * abs(k - 2), 0.045 * (k - 2), -0.3); path(epic, [p, p - Z * 0.14], [0.028, 0.018], X, FLEECE, w, sides=5, g0=0.95, g1=0.75)
elif FORM == 'kodo':
    mountfar.kodostraps(globals())
    # War plate the colour of old bronze, every piece spiked: a mask, laps down the neck to a crest on the hump, a shield to
    # each shoulder and haunch, bands at the ankles; chains from the jaw to the shoulders.
    whole = skin; skin = Skin([o for o in coat if 'body' in o.name]); face(0.0, 1.62, 100, -0.1, 0.06, 0.2, 16, notch=0.45, eye=0.25); skin = whole      # (over the skin alone: its horns come up through it)
    for s in (1, -1):       # its eyes alight, and rivets along the cheek
        ball(epic, V((1.0 * s, -4.35, 1.5)), 0.13, GEM, HW, (0.55, 1, 0.8), None, 9, 6, 0.8)
        for k in range(4): h = skin.cast(hp(0.5 + 0.25 * k, 2.0 * s, 0.25), -X * s, 5); h and ball(epic, h[0] + X * s * 0.09, 0.06, FLEECE, HW, (0.6, 1, 1), None, 8, 5, 0.85)
    neckplates(4, 78, 0.12, -0.12, 0.92, METAL, TRIM, 0.16, 1.25, 0.07)
    for k in range(4):
        t = -0.05 + 0.27 * k; o = nk0.lerp(nk1, t); ad = (nk1 - nk0).normalized(); u = X.cross(ad); u = u if u.z > 0 else -u
        for a in (-50, 0, 50): d = u * math.cos(rad(a)) + X * math.sin(rad(a)); h = skin.cast(o + d * 4, -d, 4); h and spike(epic, h[0] + d * 0.18, d - ad * 0.5, 0.5 if a else 0.62, 0.14, h[2], METAL, ring=False)
    def crown(q, n=3): x = q * n; return (1 - abs(2 * (x % 1) - 1)) ** 0.9 * (1.0 if int(min(x, n - 1e-6)) == n // 2 else 0.6)      # (its top edge: three points, the middle one tallest)
    def plate(s, y, z, ln, wd, H_, o):
        shell(epic, skin, lambda q, t: (V((0, y - wd * (1 - 0.3 * t) + 2 * wd * (1 - 0.3 * t) * q, z + H_ * crown(q) * (1 - t) ** 2 - ln * t * (1 - 0.35 * abs(2 * q - 1) ** 2))), X * s), 12, 5, lambda q, t: o + 0.16 * math.sin(math.pi * q) * math.sin(math.pi * clamp(t + 0.1)) + 0.5 * crown(q) * (1 - t) ** 2, 0.09, METAL, g=lambda q, t: 0.5 + 0.45 * crown(q) * (1 - t) + 0.2 * (1 - abs(2 * q - 1)), rim=TRIM, rw=0.07, far=4)
        for q in (-0.6, 0.0, 0.6): h = skin.cast(V((5 * s, y + wd * q * 0.8, z - ln * (0.72 - 0.12 * abs(q)))), -X * s, 6); h and ball(epic, h[0] + X * s * (o + 0.16), 0.085, FLEECE, h[2], (0.6, 1, 1), None, 8, 5, 0.85)
    for s in (1, -1):
        plate(s, -1.95, 3.0, 1.0, 0.85, 0.75, 0.3); plate(s, -1.95, 2.45, 1.0, 0.72, 0.5, 0.16); plate(s, 1.75, 2.6, 0.9, 0.85, 0.6, 0.28); plate(s, 1.75, 2.15, 0.8, 0.7, 0.4, 0.14)
        # chains: links turned by turns, slack between jaw and shoulder
        for a, b, sag, n in ((hp(0.35, 0.42 * s, -0.12), V((1.25 * s, -2.2, 2.6)), 0.35, 14), (hp(0.2, 0.3 * s, 0.35), V((0.8 * s, -2.3, 3.6)), 0.0, 11)):
            for i in range(n):
                t = i / (n - 1); p = a.lerp(b, t) - Z * sag * math.sin(math.pi * t); h = skin.near(p); p = h[0] + h[1] * 0.3; d = (b - a).normalized(); e = h[1].cross(d).normalized() if i % 2 else h[1]
                path(epic, [p + d * math.cos(q) * 0.16 + e * math.sin(q) * 0.1 for q in [TAU * k / 7 for k in range(8)]], [0.038] * 8, h[1] if i % 2 else e.cross(d), LEATHER, h[2], sides=3, g0=0.85, g1=0.85, cap=False)
    for x, y, l, f in ((0.61, -1.9, 'FrontLowerLeg', 'FF'), (0.57, 2.35, 'BackLowerLeg', 'FFB')):
        for s, n in ((1, 'L'), (-1, 'R')):
            lo, hi = V((x * s, y, 0.3)), V((x * s, y, 1.15)); shell(epic, skin, round_(hi, lo, 180, up=-Y), 5, 16, lambda q, t: 0.07 + 0.07 * q, 0.08, METAL, g=lambda q, t: 0.85 - 0.45 * abs(2 * q - 1), rim=TRIM, rw=0.08, closed=True, far=0.95)
            for a in (-60, 0, 60): d = -Y * math.cos(rad(a)) + X * math.sin(rad(a)); h = skin.cast(lo.lerp(hi, 0.55) + d * 1.0, -d, 1.0); h and spike(epic, h[0] + d * 0.08, d + Z * 0.7, 0.34, 0.11, [(f'{l}.{n}', 1.0)], METAL, ring=False)
    under(epic, 70, CLOTH, TRIM, 0.5, 0.78); cheststrap(epic, 0.35, 0.16, DARK, 0.03, ())
    for k in range(7):   # white tassels off the back of the cloth
        a = (k - 3) * 20; h = on(0.79, a); lock(epic, h[0] + h[1] * 0.1, Y + h[1] * 0.35, 0.6, 0.08, -Z * 0.4, FLEECE, h[2], nref=h[1])
elif FORM == 'tank': pass  # (its armour's its own shell)
elif FAR: mountfar.dress(FORM, globals())   # (Outland's, Northrend's and the rest: mountfar.py)
elif FORM == 'horse':
    # Vanilla's swift steeds and the Black War Steed, one suit in each one's metal: laps of plate down each side of the neck
    # under a wild mane, a mask with lights for eyes; a long bordered cloth with gold leafwork; steel at the hip and shoulder,
    # a cloth breast band flaring from it, a broad studded rein; flared plate over gilt knees, bound shins, steel hooves.
    sideneck(epic, 4, 16, 114, 0.17, 0.02, 1.0); face(-0.05, 0.9, 104, notch=0.25, eye=0.36, narrow=0.3); eyes(epic, 0.085)
    path(epic, [top(f)[0] + top(f)[1] * 0.06 for f in (0.02, 0.2, 0.4, 0.6, 0.86)], [0.0, 0.07, 0.06, 0.045, 0.0], X, METAL, HW, sides=6, g0=0.95, g1=0.95)
    for s in (1, -1):
        h = skin.cast(hp(0.6, 1.5 * s, -0.02), -X * s, 3 * HS); h and rivets(epic, [(h[0], h[1], HW, 0.08)], 0.07); spike(epic, hp(0.02, 0.17 * s, 0.16), UP * 0.6 + X * s * 0.5 - HF * 0.6, 0.3, 0.07, HW, METAL, ring=False)
    under(epic, 112, CLOTH, TRIM, 0.02, 0.72, 14)
    def at(q, a): h = on(q, a); return h[0] + h[1] * U * 0.085, h[2]
    for s in (1, -1):   # the leafwork: a stem winding along the cloth's edges, leaves off it by turns
        L = [(0.075, a) for a in range(40, 100, 5)] + [(0.075 + 0.59 * k / 16, 100) for k in range(17)] + [(0.665, a) for a in range(95, 39, -5)]; Q = []
        for k, (q, a) in enumerate(L): wv = math.sin(k * 1.25); Q.append(at(q + (0.012 * wv if a != 100 or k in (12, 28) else 0), (a + (3.0 * wv if a == 100 else 0)) * s))
        path(epic, [q[0] for q in Q], [0.022] * len(Q), X, TRIM, [q[1] for q in Q], sides=5, g0=0.95, g1=0.95)
        for k in range(1, len(Q) - 1, 2):
            d = (Q[k + 1][0] - Q[k - 1][0]).normalized(); n = X * s; e = d.cross(n).normalized() * (1 if (k // 2) % 2 else -1); path(epic, [Q[k][0], Q[k][0] + (d + e) * 0.06, Q[k][0] + (d + e) * 0.12], [0.012, 0.035, 0.0], n, TRIM, Q[k][1], flat=0.5, sides=5, g0=0.95, g1=0.9)
        plate = side(A0.lerp(A1, 0.76), A0.lerp(A1, 1.1), 8, 70, s); skew = lambda q, t, f=plate: f(q + 0.25 * (t - 0.5) * (q > 0.5), t)   # hip
        shell(epic, skin, skew, 6, 7, lambda q, t: U * (0.13 + 0.06 * math.sin(math.pi * q)), U * 0.06, METAL, g=lambda q, t: 0.95 - 0.45 * t, rim=METAL, rw=U * 0.06)
        rivets(epic, [(*skin.cast(skew(q, t)[0] + skew(q, t)[1] * 3, -skew(q, t)[1], 3), 0.2) for q, t in ((0.3, 0.3), (0.3, 0.75), (0.75, 0.75))], 0.06)
        w = [('Torso2', 1.0)]; c = V((0.0, -1.05, 2.62))   # shoulder: a five-sided plate, bolted, where the breast band's sewn
        sh = lambda q, t, s=s: (c + Z * (0.34 - 0.62 * t) + Y * 0.0, (X * s * math.cos(rad(6 + 40 * q)) - Y * math.sin(rad(6 + 40 * q))).normalized())
        shell(epic, skin, sh, 6, 6, lambda q, t: U * (0.17 + 0.05 * math.sin(math.pi * t)), U * 0.06, METAL, g=lambda q, t: 0.95 - 0.35 * t, rim=METAL, rw=U * 0.06)
        rivets(epic, [(*skin.cast(sh(q, t)[0] + sh(q, t)[1] * 3, -sh(q, t)[1], 3), 0.25) for q, t in ((0.3, 0.25), (0.3, 0.75))], 0.065)
    for z0, z1, off, lift in ((2.92, 2.5, 0.1, 0.12), (2.6, 2.12, 0.08, 0.06)):   # the breast band: two cloths, the upper over the lower, standing out along the foot
        shell(epic, skin, round_(V((0, -1.05, z0)), V((0, -1.05, z1)), 68, up=-Y), 5, 18, lambda q, t, off=off, lift=lift: U * (off + lift * q), U * 0.05, CLOTH, g=lambda q, t: 0.75 - 0.3 * q, rim=METAL if z0 > 2.7 else TRIM, rw=U * 0.06, far=3.0, out=True)
    fatrein(epic, 0.095, LEATHER, 2, 2.72, -2.0); sabatons(epic)
    for up_, y0, y1, z0 in (('FrontLowerLeg', -1.4, -1.35, 1.12), ('BackLowerLeg', 1.85, 1.8, 1.3)):
        for s, n in ((1, 'L'), (-1, 'R')):
            low, high = V((0.42 * s, y1, 0.42)), V((0.42 * s, y0, z0)); at_ = lambda z: low.lerp(high, (z - 0.42) / (z0 - 0.42)); w = [(f'{up_}.{n}', 1.0)]
            shell(epic, skin, round_(at_(z0 + 0.02), at_(0.5), 180, up=-Y), 12, 12, 0.055, 0.05, CLOTH, g=bands(6), closed=True, far=0.55)
            for lo_, hi_, o0, o1, A in ((0.12, 0.66, 0.05, 0.13, 112), (0.0, 0.28, 0.08, 0.12, 104)): shell(epic, skin, round_(at_(z0 + lo_), at_(z0 + hi_), lambda q, A=A: A - 30 * q, up=(0.55 * s, -1, 0)), 5, 12, lambda q, t, o0=o0, o1=o1: o0 + (o1 - o0) * q + 0.05 * (1 - abs(2 * t - 1)), 0.05, METAL, g=lambda q, t: 0.95 - 0.5 * abs(2 * t - 1), rim=METAL, rw=0.05, far=0.7)
            k0 = skin.cast(at_(z0 + 0.06) - Y * 0.8, Y, 1.2); c = (k0[0] if k0 else at_(z0 + 0.06)) - Y * 0.1   # the gilt cop at the knee, a scroll on it
            ball(epic, c, 0.19, TRIM, w, (1.0, 0.6, 1.15), None, 12, 8, 0.7); path(epic, [c + V((math.cos(q) * r_, -0.12, math.sin(q) * r_ * 1.1)) for q, r_ in ((i * 0.85, 0.15 - 0.013 * i) for i in range(11))], [0.028] * 10 + [0.0], Y, TRIM, w, sides=5, g0=1.0, g1=0.8)
elif FORM == 'ram':
    # WoW's: a great collar standing in a peak behind the neck, laps of the same down the crest and over the crown to a mask
    # that runs to the nose, a plate on each cheek, all in its rider's colour edged in gilt and studded with silver; a jewel
    # at either temple; a broad cloth over the rump, dark harness round the breast. The legs are left bare.
    n0, n1 = V((0, -0.95, 3.0)), V((0, -2.15, 3.3)); lap = lambda a, b, A: round_(n0.lerp(n1, a), n0.lerp(n1, b), A)
    peak = lambda t, k: max(0.0, 1 - abs(2 * t - 1) * k)
    def collar(s, t): return U * (0.16 + 0.12 * (1 - s) + (0.16 + 0.5 * (1 - s) ** 1.4) * peak(t, 1.15) ** 1.2)
    shell(epic, skin, lap(0.02, 0.5, lambda s: 104 - 26 * s), 7, 22, collar, U * 0.06, CLOTH, g=lambda s, t: 0.8 - 0.4 * abs(2 * t - 1), rim=TRIM, rw=U * 0.07)
    studs = []
    for k, (a, b, A, up_) in enumerate(((0.4, 0.68, 80, 0.12), (0.6, 0.86, 70, 0.1), (0.78, 1.04, 62, 0.08))):
        shell(epic, skin, lap(a, b, lambda s, A=A: A * (0.88 + 0.12 * math.sin(math.pi * s))), 4, 16, lambda s, t, u=up_: U * (0.12 + u * (1 - s) + 0.05 * peak(t, 2.0)), U * 0.05, CLOTH, g=G, rim=TRIM, rw=U * 0.055)
        o = n0.lerp(n1, (a + b) / 2 + 0.02); ax = (n1 - n0).normalized(); u_ = X.cross(ax); u_ = u_ if u_.z > 0 else -u_; studs += [(o, u_ * math.cos(rad(q)) + X * math.sin(rad(q)), 0.19 + up_ * 0.5) for q in (0, 48, -48)]
    for f0, f1, A, lift in ((-0.12, 0.3, 74, 0.1), (0.2, 0.55, 58, 0.075), (0.48, 0.86, 54, 0.05)):   # down its face, lapped to the nose
        shell(epic, skin, round_(hp(f0, 0, -0.05), hp(f1, 0, -0.05), lambda s, A=A: A * (1 - 0.1 * s), up=UP), 4, 12, lambda s, t, l=lift: HS * (0.045 + l * s + 0.03 * peak(t, 2.0)), HS * 0.045, CLOTH, g=G, rim=TRIM, rw=HS * 0.045, far=1.5 * HS); studs.append((hp((f0 + f1) / 2, 0, 0), UP, 0.08 + lift * 0.4))
    for o, d, off in studs: h = skin.cast(o + d * 4, -d, 4); h and ball(epic, h[0] + d * U * off, U * 0.085, METAL, h[2], (1, 1, 0.55), Z.rotation_difference(d), 10, 6, 0.9)
    for s in (1, -1):
        shell(epic, skin, lambda q, t, s=s: (hp(0.02 + 0.42 * q, 0, -0.38 + 0.36 * t * (1 - 0.35 * q)), X * s), 5, 5, HS * 0.05, HS * 0.045, CLOTH, g=lambda q, t: 0.75 - 0.2 * q, rim=TRIM, rw=HS * 0.045, far=1.5 * HS); h = skin.cast(hp(0.22, 1.5 * s, -0.22), -X * s, 3); h and ball(epic, h[0] + X * s * HS * 0.07, 0.09, METAL, HW, (0.55, 1, 1), g=0.9)
        h = skin.cast(hp(0.3, 1.5 * s, 0.17), -X * s, 3); h and gem(epic, h[0] + X * s * 0.03, X * s + UP * 0.3, 0.125, HW)
    pt = lambda t: 0.82 + 0.24 * abs(math.sin(math.pi * 3 * t)); shell(epic, skin, round_(A0, A1, 96, S=lambda t: (0.5, pt(t) + 0.08 * peak(t, 1.0))), 6, 30, U * 0.075, U * 0.035, CLOTH, g=lambda s, t: 0.6 + 0.12 * math.sin(s * 9) * math.cos(t * 40), rim=TRIM, rw=U * 0.05)
    cheststrap(epic, 0.75, 0.15, DARK, 0.3, (8, 15, 22), s0 + 0.12)
elif FORM in ('sabre', 'wolf'):
    n0, n1 = nk0, nk1; lap = lambda a, b, A: round_(n0.lerp(n1, a), n0.lerp(n1, b), A); peak = lambda t, k: max(0.0, 1 - abs(2 * t - 1) * k)
    def fan(a, b, A, base, rise, pid, rim, k=1.1, part=epic, power=1.2, n=6):   # (a sheet over the neck, its hind edge standing in a peak)
        shell(part, skin, lap(a, b, A), n, 20, lambda s, t: U * (base + rise * (1 - s) ** 1.4 * peak(t, k) ** power), U * 0.06, pid, g=lambda s, t: 0.6 - 0.35 * abs(2 * t - 1), rim=rim, rw=U * 0.07)
    if FORM == 'sabre':
        # A helm over brow and nose, two tall plates standing one behind the other at its nape, a jewel on
        # the crown; a great leaf-shaped shield on each shoulder round a long jewel; the saddle walled before and behind.
        fan(0.5, 0.86, 84, 0.1, 0.62, METAL, TRIM); fan(0.78, 1.12, 70, 0.08, 0.5, METAL, TRIM)
        face(-0.12, 0.44, 78, -0.05, 0.05, 0.25, rim=TRIM, notch=0.1, eye=0.9); face(0.36, 0.72, 62, -0.05, 0.045, 0.3, rim=TRIM, notch=0.0)
        p, n = top(0.1); gem(epic, p + n * 0.1, n, 0.1, HW)
        for sd in (1, -1):
            h = skin.cast(V((3 * sd, -0.92, 1.62)), -X * sd); nn = (h[1] * 0.4 + X * sd * 0.8 + Z * 0.2 - Y * 0.1).normalized(); c = h[0] + nn * 0.1; w = h[2]; dn = (-Z - nn * -nn.z).normalized(); si = nn.cross(dn).normalized()
            vs, gs, pids, fs = [], [], [], []; N = 18
            def leaf(a, k): q = math.cos(a); return c + (dn * (q * (0.44 if q < 0 else 0.56) * (1 + 0.12 * max(0, q) ** 6)) + si * math.sin(a) * 0.33 * (1 - 0.25 * max(0, q) ** 2)) * k
            for k, up_, g, pid_ in ((1.0, -0.07, 0.15, TRIM), (1.03, 0.0, 0.5, TRIM), (0.98, 0.05, 0.95, TRIM), (0.86, 0.045, 0.6, TRIM), (0.82, 0.07, 0.45, METAL), (0.5, 0.12, 0.65, METAL)): vs += [leaf(TAU * i / N, k) + nn * up_ for i in range(N)]; gs += [g] * N; pids += [pid_] * N
            for r_ in range(5): fs += [(r_ * N + i, r_ * N + (i + 1) % N, r_ * N + N + (i + 1) % N, r_ * N + N + i) for i in range(N)]
            vs.append(c + nn * 0.13); gs.append(0.9); pids.append(METAL); fs += [(5 * N + i, 5 * N + (i + 1) % N, 6 * N) for i in range(N)]; fs = fs if si.cross(dn).dot(nn) < 0 else [f[::-1] for f in fs]
            epic.add(vs, fs, pids, gs, w); ball(epic, c + nn * 0.1 + dn * 0.02, 0.2, GEM, w, (0.72, 1.15, 0.55), Z.rotation_difference(nn) if abs(nn.z) > 0.99 else __import__('mathutils').Matrix((si, dn, nn)).transposed().to_quaternion(), 14, 9, 0.35)
        for a, b, lean in ((c0 - 0.02, c0 + 0.1, 1), (c1 - 0.12, c1, -1)):   # the saddle's two walls, highest over the thighs
            shell(epic, skin, back(a, b, 88), 3, 24, lambda s, t, l=lean: U * (0.12 + (0.42 if l > 0 else 0.34) * ((1 - s) if l > 0 else s) * (0.45 + 0.55 * math.sin(math.pi * min(1, abs(2 * t - 1) * 1.25)))), U * 0.06, METAL, g=G, rim=TRIM, rw=U * 0.06)
        cheststrap(epic, 0.85, 0.14, DARK, 0.03, ()); cu = tset('cuffs')   # (the Swift Spectral Tiger's: a band of plate at each shin)
        for q in ('FrontLowerLeg.L', 'FrontLowerLeg.R', 'BackLowerLeg.L', 'BackLowerLeg.R'): leg(q[:-2], q[-1], 0.2, 0.8, 180, 0.06, METAL, G, TRIM, 0.6, True, 4, part=cu)
    else:
        # A mask of iron from the crown to the nose, brows over the eyes; a broad collar round its neck set with great spikes;
        # tusks strapped to its jaw; before the rider a tall hide panel standing in a peak, hemmed with pelt; its shins bound.
        fan(0.0, 0.5, 96, 0.16, 0.75, CLOTH, FLEECE, 1.15, n=7)
        face(-0.02, 0.5, 84, -0.05, 0.06, 0.2, 12, notch=0.62, eye=0.82); face(0.5, 0.98, 74, -0.1, 0.055, 0.15, 10, notch=0.0)
        for k in range(4): p, n = top(0.5 + 0.12 * k); shell(epic, skin, round_(hp(0.48 + 0.12 * k, 0, -0.1), hp(0.56 + 0.12 * k, 0, -0.1), 66, up=UP), 2, 10, HS * 0.075, HS * 0.03, METAL, g=0.95, far=1.5 * HS)
        for s in (1, -1):
            a = [hp(f_, x_ * s, 3) for f_, x_ in ((0.02, 0.24), (0.2, 0.2), (0.36, 0.14), (0.5, 0.06))]; P_ = [(skin.cast(q, -UP, 5) or skin.near(q))[0] + UP * 0.09 for q in a]; path(epic, P_, [0.03, 0.065, 0.06, 0.02], UP, METAL, HW, 0.8, 7, 0.95, 0.95)
            h = skin.cast(hp(0.6, 1.2 * s, -0.46), -X * s, 3); p = h[0] if h else hp(0.6, 0.14 * s, -0.46); path(epic, curve(p - X * s * 0.03 - HF * 0.05, UP * 0.6 + HF * 0.5 + X * s * 0.4, 0.62, UP * 0.3 - X * s * 0.12, 7), [0.085, 0.09, 0.084, 0.07, 0.05, 0.028, 0.0], X, FLEECE, HW, sides=8, g0=0.35, g1=0.95)
        W_ = [('Neck3', 0.6), ('Neck2', 0.4)]; ad = (n1 - n0).normalized(); c0_ = n0.lerp(n1, 0.86); rr = 0.0
        ring_ = []
        for k in range(24): a = TAU * k / 24; uu, ww = K.frame(ad); d = uu * math.cos(a) + ww * math.sin(a); h = skin.cast(c0_ + d * 3, -d, 3); ring_.append((h[0] - c0_).length if h else 0.7)
        R_ = sorted(ring_)[14] + 0.03
        K.lathe(epic, c0_ - ad * 0.12, ad, [(0, R_ - 0.03), (0.0, R_ + 0.05), (0.06, R_ + 0.09), (0.22, R_ + 0.03), (0.28, R_ - 0.06), (0.24, R_ - 0.1)], METAL, W_, sides=26, g=lambda j, k: (0.1, 0.5, 0.95, 0.75, 0.6, 0.1)[j])
        for k in range(11): a = TAU * (k + 0.5) / 11; d = uu * math.cos(a) + ww * math.sin(a); spike(epic, c0_ + d * (R_ + 0.02), d + ad * 0.12, 0.46, 0.11, W_, METAL, ring=False)
        for s in (1, -1):
            for a, b in (((0.38, -0.98, 0.76), (0.38, -1.06, 0.4)), ((0.39, 1.2, 0.72), (0.38, 1.1, 0.38))): shell(epic, skin, round_((a[0] * s, *a[1:]), (b[0] * s, *b[1:]), 180, up=-Y), 8, 12, 0.03, 0.03, LEATHER, g=bands(4), closed=True, far=0.35)
elif FORM == 'raptor':
    # Hide armour in its tribe's colour, stitched and edged in bone: a mask with a great fan of feathers behind it, lapped
    # plates down the back past the saddle on to the tail, toothed guards on the thighs, the shins bound.
    face(-0.24, 0.9, 118, -0.05, 0.07, 0.3, 14, pid=CLOTH, rim=FLEECE, notch=0.42, eye=0.36)
    gl = [hd_.data.vertices[v].co.copy() for q in hd_.data.polygons if 'glow' in hd_.data.materials[q.material_index].name for v in q.vertices]       # (its eyes look out through it, ringed in bone)
    for s in (1, -1):
        e = [v for v in gl if v.x * s > 0]; c = sum(e, V((0, 0, 0))) / max(len(e), 1); n_ = (X * s + UP * 0.12 + HF * 0.25).normalized(); o_ = next((V(epic.verts[i]) for i in [max(range(len(epic.verts)), key=lambda i: V(epic.verts[i]).x * s - 6 * (V((0, epic.verts[i][1], epic.verts[i][2])) - V((0, c.y, c.z))).length)]), c); c = V((o_.x, c.y, c.z)); K.lathe(epic, c - n_ * 0.02, n_, [(0, 0.052), (0.02, 0.056), (0.026, 0.038), (0.014, 0.034)], FLEECE, HW, sides=12); ball(epic, c + n_ * 0.002, 0.037, GEM, HW, (1, 1, 0.45), Z.rotation_difference(n_), 9, 6, 0.8)
    for k in range(9):
        a = (k - 4) / 4; d = (UP * (0.55 - 0.3 * abs(a)) - HF * 1.0 + X * a * 0.75).normalized(); path(epic, curve(hp(-0.16, 0.2 * a, 0.22 - 0.1 * abs(a)), d, 0.72 - 0.2 * abs(a), UP * 0.08 - HF * 0.1, 6), [0.016, 0.04, 0.06, 0.062, 0.04, 0.0], d.cross(X * math.cos(a) + UP * -math.sin(a)), TRIM, HW, flat=0.25, sides=6, g0=0.25, g1=0.9)
    TB = [bone(f'Tail{i}')[0] for i in range(1, 9) if f'Tail{i}' in rig.data.bones]; P_ = [A0 + (A1 - A0) * 0.72] + TB[:4]; L_ = [0]
    for a, b in zip(P_, P_[1:]): L_.append(L_[-1] + (b - a).length)
    def along(d): k = max(j for j in range(len(L_)) if L_[j] <= d + 1e-9); k = min(k, len(P_) - 2); return P_[k].lerp(P_[k + 1], (d - L_[k]) / (L_[k + 1] - L_[k]))
    for k in range(6):       # each lap an arch over the spine, its hinder edge raised and bound in bone
        ln = min(L_[-1], 1.05) / 6; a, b = along(ln * k), along(min(L_[-1], ln * (k + 1.3))); d = (b - a).normalized(); u = X.cross(d); u = u if u.z > 0 else -u; vs, gs, pids = [], [], []; NI, NJ = 5, 11
        for face_ in (0, 1):
            for i in range(NI):
                t = i / (NI - 1); c = a.lerp(b, t); h = skin.cast(c + u * 1.5, -u, 2); up_ = (h[0] - c).dot(u) if h else 0.12; hs = skin.cast(c + X * 1.5, -X, 2); wd = (hs[0] - c).dot(X) if hs else 0.12; wd = min(wd, up_ * 1.5); o = 0.02 + 0.055 * t - 0.022 * face_
                for j in range(NJ): q = rad(78 * (2 * j / (NJ - 1) - 1)); vs.append(c + u * math.cos(q) * (up_ + o) + X * math.sin(q) * (wd + o) + d * 0.05 * math.cos(q) * t); gs.append(0.72 - 0.3 * abs(2 * j / (NJ - 1) - 1) if not face_ else 0.12); pids.append(FLEECE if i == NI - 1 or j in (0, NJ - 1) else CLOTH)
        n2 = NI * NJ; quad = [(i * NJ + j, i * NJ + j + 1, (i + 1) * NJ + j + 1, (i + 1) * NJ + j) for i in range(NI - 1) for j in range(NJ - 1)]; ring = [j for j in range(NJ)] + [i * NJ + NJ - 1 for i in range(1, NI)] + [(NI - 1) * NJ + j for j in range(NJ - 2, -1, -1)] + [i * NJ for i in range(NI - 2, 0, -1)]
        epic.add(vs, quad + [tuple(n2 + q for q in f[::-1]) for f in quad] + [(ring[q], ring[(q + 1) % len(ring)], n2 + ring[(q + 1) % len(ring)], n2 + ring[q]) for q in range(len(ring))], pids, gs, skin.near(a.lerp(b, 0.5) + u * 0.2)[2])
    for s, n in ((1, 'L'), (-1, 'R')):
        # a cuff of hide round the thigh, measured off the flesh its bone carries, its foot a band of bone, toothed upward
        gi = body.vertex_groups[f'BackUpLeg.{n}'].index; fl = [v.co.copy() for v in body.data.vertices if any(g.group == gi and g.weight > 0.5 for g in v.groups)]; a, b = bone(f'BackUpLeg.{n}'); d = (b - a).normalized(); pr = sorted((v - a).dot(d) for v in fl); lo, hi = pr[len(pr) // 12], pr[-len(pr) // 12]; C_, R_ = [], []
        for t in (0.25, 0.42, 0.6, 0.78, 0.95):
            q = lo + (hi - lo) * t; sl = [v for v in fl if abs((v - a).dot(d) - q) < (hi - lo) * 0.13]; c = sum(sl, V((0, 0, 0))) / len(sl); C_.append(c); rr = sorted((v - c - d * (v - c).dot(d)).length for v in sl); R_.append(rr[int(len(rr) * 0.8)] + 0.03)
        print('THIGH', n, len(fl), [round(x, 3) for x in R_], [tuple(round(x, 2) for x in c) for c in C_]); w = [(f'BackUpLeg.{n}', 1.0)]; Q = lambda t: (C_[0].lerp(C_[-1], t), R_[min(4, int(t * 4))] * (1 - (t * 4) % 1) + R_[min(4, int(t * 4) + 1)] * ((t * 4) % 1))
        path(epic, C_, R_, X, CLOTH, w, sides=16, g0=0.7, g1=0.45, cap=False); ax = (C_[-1] - C_[0]).normalized(); u_, v_ = K.frame(ax)
        for t in (0.0, 0.86): c, r_ = Q(t); K.lathe(epic, c, ax, [(0, r_ - 0.03), (0, r_ + 0.022), (0.06, r_ + 0.012), (0.06, r_ - 0.03)], FLEECE, w, sides=16, g=lambda j, k: 0.8)
        c, r_ = Q(0.88)
        for k in range(12): e = u_ * math.cos(TAU * k / 12) + v_ * math.sin(TAU * k / 12); path(epic, curve(c + e * (r_ + 0.012), -ax, 0.13, e * 0.05, 3), [0.036, 0.02, 0.0], e, FLEECE, w, flat=0.4, sides=5, g0=0.8, g1=0.8)
        leg('BackLowLeg', n, 0.15, 0.8, 180, 0.03, LEATHER, bands(4), closed=True, rows=8, far=0.5)
    cheststrap(epic, 0.45, 0.16, LEATHER, 0.04, ())
else:
    def slab(part, Q, c, u, v, n, th, pid, w, g0=0.4, g1=0.9):
        """A flat plate: its outline (x along u, y along v) stood off c by its thickness, its edge bevelled."""
        m = len(Q); vs = [c + u * x + v * y - n * 0.01 for x, y in Q] + [c + u * x + v * y + n * th * 0.6 for x, y in Q] + [c + u * x * 0.9 + v * y * 0.93 + n * th for x, y in Q]; hi = max(y for _, y in Q); lo = min(y for _, y in Q)
        fs = [(a + j * m, a + (j + 1) * m, (a + 1) % m + (j + 1) * m, (a + 1) % m + j * m) for j in (0, 1) for a in range(m)] + [tuple(range(2 * m, 3 * m))]
        nn = (u.cross(v)).dot(n); fs = [f if nn < 0 else tuple(reversed(f)) for f in fs[:-1]] + [fs[-1] if nn > 0 else tuple(reversed(fs[-1]))]
        part.add(vs, fs, pid, [0.15] * m + [g1] * m + [g0 + (g1 - g0) * (y - lo) / (hi - lo) for _, y in Q], w)
    def vent(part, c, n, up, wd, ht, w, pid=CLOTH, slats=4, th=0.035, chev=0.12):
        """A louvred plate: wide at the top, drawn in at the foot, its slats bent to a point."""
        n = n.normalized(); v = (up - n * up.dot(n)).normalized(); u = v.cross(n).normalized()
        slab(part, [(-0.36 * wd, 0.5 * ht), (0.36 * wd, 0.5 * ht), (0.5 * wd, 0.36 * ht), (0.36 * wd, -0.38 * ht), (0.24 * wd, -0.5 * ht), (-0.24 * wd, -0.5 * ht), (-0.36 * wd, -0.38 * ht), (-0.5 * wd, 0.36 * ht)], c, u, v, n, th, pid, w)
        slab(part, [(-0.3 * wd, 0.34 * ht), (0.3 * wd, 0.34 * ht), (0.23 * wd, -0.34 * ht), (-0.23 * wd, -0.34 * ht)], c + n * th, u, v, n, 0.004, DARK, w, 0.1, 0.1)
        for k in range(slats):
            y = (0.26 - 0.56 * k / max(slats - 1, 1)) * ht; hw_ = (0.27 - 0.05 * k / slats) * wd; h_ = 0.62 * ht / slats * 0.62
            for sd in (1, -1):
                a, b = c + n * (th + 0.006) + v * y, c + n * (th + 0.006) + v * (y - chev * wd * 0.5) + u * hw_ * sd; vs = [a + v * h_ / 2, b + v * h_ / 2, b - v * h_ / 2 + n * 0.022, a - v * h_ / 2 + n * 0.022]
                part.add(vs, [(0, 1, 2, 3) if (b - a).cross(v).dot(n) < 0 else (3, 2, 1, 0)], METAL, [0.5, 0.45, 0.95, 1.0], w)
        for x, y in ((-0.38, 0.4), (0.38, 0.4), (-0.27, -0.42), (0.27, -0.42)): ball(part, c + n * th + u * x * wd + v * y * ht, 0.013, TRIM if pid != TRIM else METAL, w, (1, 1, 1), None, 5, 3, 0.9)
    def onhull(p, d): h = skin.cast(V(p) - V(d).normalized() * 1.5, V(d).normalized(), 3); return h[0], h[1]
    for sd in (1, -1):   # either side of the neck's foot, and low on the prow
        c, n_ = onhull((0.24 * sd, -0.4, 1.66), (-0.2 * sd, 0.7, -0.7)); print('VENT', c, n_); vent(both, c, n_, Z, 0.23, 0.25, [('hips', 1.0)], DARK, 4)
        c, n_ = onhull((0.2 * sd, -0.42, 1.3), (-0.35 * sd, 0.8, 0.35)); vent(both, c, n_, Z, 0.23, 0.2, [('hips', 1.0)], DARK, 3)
        # the Battlestrider's black louvred plates, lapped down either side of its breast, and over its thighs
        for (y, z, wd, ht, o, out) in ((-0.42, 1.8, 0.27, 0.27, 0.05, 0.3), (-0.46, 1.58, 0.29, 0.29, 0.075, 0.45), (-0.4, 1.33, 0.3, 0.31, 0.06, 0.3)):
            n_ = V((0.62 * sd, -0.75, out - 0.25)).normalized(); vent(battle, V((0.29 * sd, y, z)) + n_ * o, n_, Z, wd, ht, [('hips', 1.0)], CLOTH, 5, 0.045, 0.2)
        n_ = V((0.95 * sd, -0.3, 0.1)).normalized(); vent(battle, V((0.43 * sd, -0.12, 1.5)), n_, Z, 0.34, 0.44, [('hips', 1.0)], CLOTH, 5, 0.045, 0.2)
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
        n = 'L' if sd > 0 else 'R'; k_ = bone(f'shin.{n}')[0]; n_ = V((0.55 * sd, -0.85, 0.12)).normalized(); vent(epic, k_ + m(0.07, -0.15, 0.0), n_, Z, 0.21, 0.34, [(f'thigh.{n}', 1.0)], CLOTH, 5, 0.04, 0.2)
    fin(bez(hp(0.35, 0, 0.72), hp(0.1, 0, 1.1), hp(-0.25, 0, 1.5), hp(-0.95, 0, 1.85)), 0.1, HW, CLOTH, X)
    h = skin.cast(V((0, -3, 1.34)), Y); gem(epic, h[0] - Y * 0.03, -Y, 0.07, hw)
    # the lamp in its bill, a hood over it and a pierced jaw under
    c = V((0, -1.3, 2.345)); K.lathe(epic, c + Y * 0.12, -Y, [(0, 0.07), (0.05, 0.1), (0.13, 0.115), (0.13, 0.09), (0.06, 0.07)], METAL, HW, sides=12, g=lambda j, k: (0.3, 0.6, 1.0, 0.4, 0.2)[j]); ball(epic, c - Y * 0.0, 0.088, GEM, HW, (1, 0.8, 1), None, 10, 7, 0.9)
    slab(epic, [(-0.17, 0.0), (0.17, 0.0), (0.15, 0.42), (0.05, 0.62), (-0.05, 0.62), (-0.15, 0.42)], V((0, -0.72, 2.585)), X, V((0, -1, -0.24)).normalized(), V((0, -0.24, 1)).normalized(), 0.03, CLOTH, HW)
    for sd in (1, -1):
        Q = [(0.0, 0.05), (0.55, 0.05), (0.62, 0.0), (0.5, -0.07), (0.05, -0.05)]; n_ = V((sd, -0.14, 0)).normalized(); u_ = V((-0.14 * sd * sd, -1, 0)); u_ = V((-0.12 * sd, -1, 0)).normalized(); c = V((0.19 * sd, -0.74, 2.225)); slab(epic, Q, c, u_, Z, n_, 0.025, METAL, HW, 0.8, 0.95)
        for k in range(8): ball(epic, c + u_ * (0.07 + 0.065 * k) + Z * (0.018 if k % 2 else -0.022) + n_ * 0.022, 0.016, DARK, HW, (1, 1, 1), None, 5, 3, 0.1)
    slab(epic, [(-0.1, -0.06), (0.1, -0.06), (0.1, 0.05), (-0.1, 0.05)], V((0, -1.36, 2.225)), X, Z, -Y, 0.025, METAL, HW, 0.8, 0.95)
    for k in range(3): ball(epic, V((0.06 * (k - 1), -1.385, 2.22)), 0.016, DARK, HW, (1, 1, 1), None, 5, 3, 0.1)

# ---- Shade: each corner's light dimmed by how closed in it is (rays out at the beast and all the tack), then laid out in
# the texture as (which part, how light) ----
occlusion = lambda part, others: lit(part, others, U, skin)
sets = [occlusion(p_, q_) for p_, q_ in ((plain, [plain, both]), (epic, [epic, both]), (both, [both, plain]), (battle, [battle, epic, both]), *((p_, [p_, both]) for p_ in more.values())) if p_.verts]
if FORM in ('bones', 'tank') or OWNED: [bpy.data.objects.remove(o) for o in coat]; coat = [occlusion(body, [])]; OWNED and farbodies.own_strip(coat[0], FORM)
print('TACK tris', [(o.name, K.tris(o)) for o in sets], 'coat', sum(K.tris(o) for o in coat))
RUN = {'raptor': 'Run', 'strider': 'Run', 'tank': 'Silithid_Walk'}.get(FORM, C.get('run', 'Gallop'))
for a in list(bpy.data.actions):
    if a.name not in ('Idle', 'Silithid_Idle', RUN): bpy.data.actions.remove(a)
if len(coat) > 1: coat = [K.join(coat, f'{FORM}_coat')]
coat[0].name = 'coat'; coat[0].data.name = 'coat'
if FORM in farbodies.LIFT: farbodies.lift(rig, coat + sets, farbodies.LIFT[FORM])
for o in coat + sets: K.bind(o)  # (which puts them in the rig's own measure: the raptor's is drawn at 0.3)
h = on((s0 + s1) / 2, 0); print('SEAT', FORM, tuple(round(v, 3) for v in h[0] + Z * farbodies.LIFT.get(FORM, 0)))
if FAR: mountfar.lean(FORM, rig)
rig.data.pose_position = 'POSE'
bpy.ops.wm.save_as_mainfile(filepath=f'{OUT}/mount_{FORM}.blend')
def export(name, objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in [rig] + objs: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=f'{OUT}/{name}.glb', export_format='GLB', use_selection=True, export_animation_mode='ACTIONS', export_skins=True)
export(f'mount_{FORM}', coat + sets)
if os.environ.get('CHECK'): [export(f'check_{FORM}_{k}', coat + [o for o in sets if o.name.split('.')[0] in (f'tack_{k}', 'tack_both')]) for k in ('plain', 'epic', *more)]
