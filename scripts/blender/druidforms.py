# The Druid's Bear and Cat Forms (Steve 2026-12-30), each race's own as WoW 3.2 redrew them, and each in WoW's five coats, which one worn going by
# the Night Elf's hair and the Tauren's hide (src/ui/druidForms.ts). On the bones of Quaternius's Wolf, every clip kept, as mountbeasts.py's great cat is:
#   nebear   the Night Elves': a mountain of fur highest at the rump, a long snout with every tooth bared, a crest from its crown to the middle of its
#            back, tassels of hair before long pointed ears, a ring over a crescent on each shoulder, a disc and a fan of feathers on each arm, an acorn
#            between two leaves on a cord
#   tabear   the Tauren's: the same bear, with horns bound at the root, a bull's ears, a winged stone hung from each, bristles on its chin, a cloth
#            round each arm with a stone set in it, and a bird's skull on a beaded cord
#   necat    the Night Elves': sabre teeth in a white ruff, a crest swept back from the brow, long ears laid flat, a beard, a studded cuff on each
#            foreleg, three glowing stones on a collar, a crescent on each shoulder
#   tacat    the Tauren's: a dark mane all round its face and under its throat, bull's horns and ears, a ring in its nose, two bound braids, a tasselled tail
#
#   python scripts/blender/druidforms.py <Wolf.gltf> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>[-<coat>].png. What each shows, part by part: docs/druid-forms.md.
import bpy, math, sys, os, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K
from mathutils import Matrix, Quaternion
from elemkit import rgb, mix, ss, fbm, blob
from mountkit import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SRC, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]; CAT = FORM.endswith('cat'); ELF = FORM.startswith('ne')
R = random.Random(11); K.NPART = 64.0; rad = math.radians
rig = K.adopt(SRC, OUT, f'{FORM}_Rig', 'AnimalArmature')
FUR, HAIR, CLAW, FANG, EYE, SHINE, EAR, NOSE, GUM, RUFF, HORN, WRAP, BAND, STUD, GEM, METAL, SKULL, LEAF, ACORN, FEATHER, CORD, RING, PUPIL, BEAD = range(1, 25)

# ---- The rig drawn out to its shape (as mountbeasts.py) ----
BACK_, FORE, WIDE = (0.36, -0.12, 0.12) if CAT else (0.12, -0.12, 0.24)
JOINTS = ((-1.2, 1.64), (-1.4, 1.6), (-1.6, 1.56), (-1.82, 1.52)) if CAT else ((-1.05, 1.8), (-1.3, 1.74), (-1.5, 1.68), (-1.72, 1.6))
HF = V((0, -0.96, -0.28)).normalized() if CAT else V((0, -0.985, -0.17)).normalized()
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT'); E = rig.data.edit_bones
for b in E: b.use_connect = False
H = V((0, *JOINTS[3])); by = H - E['Head'].head
for b in E:
    n = b.name; d = V((0, 0, 0)); s = 1 if n.endswith('L') else -1
    if n.startswith(('BackShoulder', 'BackLeg', 'BackUpper', 'BackLower', 'IKBack', 'FFB')): d = V((WIDE * s, BACK_, 0))
    elif n.startswith(('Front', 'IKFront', 'FF.')): d = V((WIDE * s, FORE, 0))
    elif n.startswith('Tail') or n == 'Back': d = V((0, BACK_, 0))
    elif n.startswith('Ear'): d = by
    if d.length: b.head += d; b.tail += d
E['Torso'].head = E['Back'].head.lerp(E['Torso2'].head, 0.45); E['Torso'].tail = E['Torso2'].head
for i, n in enumerate(('Neck1', 'Neck2', 'Neck3')): E[n].head, E[n].tail = V((0, *JOINTS[i])), V((0, *JOINTS[i + 1]))
E['Head'].head = H; E['Head'].tail = H + HF * 0.33
bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update(); settle(('Neck1', 'Neck2', 'Neck3', 'Head'))
UP = HF.cross(X).normalized(); UP = UP if UP.z > 0 else -UP; HS = 1.3 if CAT else 1.25
hp = lambda f, x, u: H + (HF * f + X * x + UP * u) * HS
HQ = Y.rotation_difference(HF); HW = [('Head', 1.0)]
def tube(mb, a, b, ra, rb, n=6, sx=1.0):
    a, b = V(a), V(b); n = max(n, math.ceil((b - a).length / (min(ra, rb) * 0.5)) + 1)
    for i in range(n): t = i / (n - 1); blob(mb, a.lerp(b, t), ra + (rb - ra) * t, sx, 1, 1)
mb, mbo = K.family(f'{FORM}_body', 0.03)
B = lambda c, r, *a: blob(mb, V(c), r, *a)
hair, bits = Part(f'{FORM}_hair'), Part(f'{FORM}_bits')
TB = [f'Tail{i}' for i in range(1, 9)]
if CAT:
    LX, FY, BY = 0.45, -1.42, 1.1; TOES = (-0.215, -0.072, 0.072, 0.215); TK = 1.0
    B((0, 1.12, 1.5), 0.46, 0.95, 1.05, 0.95); B((0, 0.6, 1.42), 0.44, 1.0, 1.25, 0.95); B((0, 0.05, 1.32), 0.45, 1.0, 1.2, 0.98)
    B((0, -0.5, 1.4), 0.53, 1.0, 1.1, 1.0); B((0, -0.98, 1.4), 0.52, 1.0, 0.95, 1.0); tube(mb, (0, -1.0, 1.52), (0, -1.75, 1.5), 0.5, 0.4, 5, 0.95)
    for s in (1, -1):
        B((0.24 * s, -0.7, 1.95), 0.32, 0.65, 1.45, 0.95); B((0.46 * s, -0.95, 1.32), 0.42, 0.72, 1.0, 1.4)
        tube(mb, (0.47 * s, -0.98, 0.98), (LX * s, -1.02, 0.5), 0.27, 0.2); tube(mb, (LX * s, -1.02, 0.48), (LX * s, -1.16, 0.22), 0.2, 0.21)
        B((LX * s, FY + 0.04, 0.16), 0.27, 1.02, 1.15, 0.6); [B((LX * s + q, FY - 0.2 + abs(q) * 0.35, 0.13), 0.14, 0.9, 1.35, 0.95) for q in TOES]
        B((0.4 * s, 1.02, 1.32), 0.42, 0.72, 1.15, 1.2); tube(mb, (0.44 * s, 0.98, 0.98), (0.45 * s, 1.52, 0.78), 0.28, 0.165); tube(mb, (0.45 * s, 1.55, 0.74), (LX * s, 1.3, 0.24), 0.155, 0.17)
        B((LX * s, BY + 0.06, 0.16), 0.25, 1.0, 1.15, 0.62); [B((LX * s + q * 0.8, BY - 0.16 + abs(q) * 0.3, 0.12), 0.115, 0.9, 1.35, 0.95) for q in TOES]
        B(hp(0.06, 0.26 * s, -0.12), 0.27 * HS, 0.7, 0.95, 1.1, HQ); B(hp(0.37, 0.15 * s, 0.14), 0.115 * HS, 1.2, 1.2, 0.6, HQ); B(hp(0.56, 0.085 * s, -0.12), 0.13 * HS, 1.0, 1.05, 0.95, HQ)
    B(hp(0.02, 0, 0.02), 0.34 * HS, 1.08, 1.1, 0.86, HQ); B(hp(0.22, 0, 0.06), 0.28 * HS, 1.1, 1.0, 0.8, HQ); B(hp(0.44, 0, 0.02), 0.155 * HS, 1.05, 1.6, 0.85, HQ); B(hp(0.6, 0, -0.02), 0.12 * HS, 1.1, 0.85, 0.8, HQ)
    tube(mb, hp(0.08, 0, -0.37), hp(0.42, 0, -0.45), 0.16 * HS, 0.1 * HS, 6, 1.15)   # (the jaw, a little dropped)
    TP = [K.seg(b)[0] for b in TB] + [K.seg('Tail8')[1]]; TP = [V((0, p.y + 0.02 + 0.03 * i, 1.6 + 0.0 * i + 0.012 * i * i)) for i, p in enumerate(TP)]
    for a, b, r in zip(TP, TP[1:], (0.19, 0.16, 0.14, 0.13, 0.12, 0.115, 0.11, 0.1)): tube(mb, a, b, r, r * 0.97, 4)
    RATIO = 0.05
else:
    LX, FY, BY = 0.57, -1.44, 0.86; TOES = (-0.27, -0.135, 0.0, 0.135, 0.27); TK = 1.45
    B((0, 0.74, 1.92), 0.66, 1.04, 0.92, 1.02); B((0, 0.3, 1.66), 0.72, 1.06, 1.15, 0.95); B((0, -0.3, 1.52), 0.72, 1.08, 1.15, 0.98)   # (highest at the rump, the belly slung low)
    B((0, -0.75, 1.55), 0.72, 1.1, 0.95, 0.95); B((0, -0.55, 1.86), 0.46, 1.0, 1.3, 0.8); tube(mb, (0, -0.95, 1.52), (0, -1.65, 1.46), 0.64, 0.47, 5, 1.02)
    B((0, -1.25, 1.18), 0.42, 1.0, 1.0, 0.8); B((0, 1.36, 1.72), 0.14, 1, 1, 1.1)                                                    # (its throat; the stub of a tail)
    for s in (1, -1):
        B((0.52 * s, -0.95, 1.38), 0.46, 0.75, 1.0, 1.3); tube(mb, (0.6 * s, -0.98, 0.98), (LX * s, -1.06, 0.46), 0.33, 0.3); B((LX * s, -1.05, 0.56), 0.35, 1.0, 1.0, 1.1); tube(mb, (LX * s, -1.08, 0.44), (LX * s, -1.22, 0.2), 0.3, 0.28)
        B((LX * s, FY + 0.05, 0.18), 0.38, 1.05, 1.05, 0.55); [B((LX * s + q, FY - 0.23 + abs(q) * 0.4, 0.14), 0.145, 0.95, 1.3, 0.95) for q in TOES]
        B((0.45 * s, 0.75, 1.5), 0.55, 0.75, 1.0, 1.3); tube(mb, (0.53 * s, 0.72, 1.0), (0.56 * s, 1.05, 0.6), 0.4, 0.29); tube(mb, (0.56 * s, 1.06, 0.58), (LX * s, 1.0, 0.22), 0.28, 0.26)
        B((LX * s, BY + 0.04, 0.17), 0.33, 1.05, 1.1, 0.55); [B((LX * s + q * 0.88, BY - 0.2 + abs(q) * 0.4, 0.13), 0.13, 0.95, 1.3, 0.95) for q in TOES]
        B(hp(0.06, 0.27 * s, -0.14), 0.29 * HS, 0.8, 1.0, 1.05, HQ); B(hp(0.36, 0.17 * s, 0.13), 0.12 * HS, 1.1, 1.35, 0.7, HQ); B(hp(0.68, 0.15 * s, -0.08), 0.135 * HS, 0.95, 1.9, 0.95, HQ)
    B(hp(-0.02, 0, 0.0), 0.38 * HS, 1.1, 1.1, 0.88, HQ); B(hp(0.28, 0, 0.03), 0.27 * HS, 1.1, 1.2, 0.85, HQ); tube(mb, hp(0.45, 0, 0.02), hp(0.96, 0, -0.005), 0.2 * HS, 0.16 * HS, 6, 1.16)
    tube(mb, hp(0.02, 0, -0.44), hp(0.72, 0, -0.55), 0.23 * HS, 0.145 * HS, 7, 1.45)   # (the jaw, dropped)
    RATIO = 0.045
if FORM == 'tacat':   # (a bull's broad square muzzle and nose)
    for s in (1, -1): B(hp(0.52, 0.105 * s, -0.11), 0.145 * HS, 1.0, 1.05, 1.0, HQ)
    B(hp(0.3, 0, 0.03), 0.2 * HS, 1.05, 1.5, 0.9, HQ)
if CAT:   # (the tail's bones laid down the middle of the tail)
    bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT')
    for i, n in enumerate(TB): rig.data.edit_bones[n].head, rig.data.edit_bones[n].tail = TP[i], TP[i + 1]
    bpy.ops.object.mode_set(mode='OBJECT'); bpy.context.view_layer.update(); settle(TB)
body = K.to_mesh(mbo, f'{FORM}_body', 0.028, RATIO, 3); print('BODY', K.tris(body))
NODEF = [b for b in rig.data.bones if b.name.startswith(('PoleTarget', 'IK', 'Ear')) or not CAT and b.name.startswith('Tail') and b.name != 'Tail1']
for b in NODEF: b.use_deform = False
bpy.ops.object.select_all(action='DESELECT'); body.select_set(True); rig.select_set(True); bpy.context.view_layer.objects.active = rig
bpy.ops.object.parent_set(type='ARMATURE_AUTO')
for b in NODEF: b.use_deform = True
if not body.vertex_groups: raise SystemExit('bone heat failed')
bpy.context.view_layer.objects.active = body
bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL', limit=4); bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL', lock_active=False)
body.modifiers.clear(); body.parent = None
skin = Skin([body])
class Near:
    """The skin within `lim` of whatever's asked: a limb's own, never what stands behind it."""
    def __init__(s, lim): s.lim = lim; s.near = skin.near
    def cast(s, o, d, far=9): return skin.cast(o, d, s.lim) or (o + d.normalized() * s.lim, d.normalized(), skin.near(o + d.normalized() * s.lim)[2])

# ---- What's laid on it ----
def hang(o, d, ln, r, along, out=0.05, w=None, pid=HAIR, flat=0.32, bend=0.15, far=4):
    h = skin.cast(V(o), V(d), far) or skin.near(V(o)); n = h[1]
    if w is HW and (h[0] - hp(0.0, 0, -0.1)).length > 0.95 or h[0].z < 0.78 and abs(h[0].x) > 0.3: return
    along = V(along); t = along - n * along.dot(n); t = t.normalized() if t.length > 0.2 else along.normalized(); ln *= R.uniform(0.8, 1.2); r *= R.uniform(0.85, 1.15)
    path(hair, curve(h[0] - t * r * 1.3 - n * r * 0.1, t + n * out, ln, -n * 0.03 + (along.normalized() - t) * bend, 4), [r * 0.7, r, r * 0.62, 0.0], n, pid, w or h[2], flat, 4 if pid == RUFF else 5, 0.0, 1.0)
def tooth(p, d, ln, r, curl=V((0, 0, 0)), sides=6): path(bits, curve(p, d, ln, curl, 5), [r, r * 0.95, r * 0.75, r * 0.42, 0.0], X, FANG, HW, sides=sides)
def horn(pts, radii, w=HW, pid=HORN, sides=9): path(bits, pts, radii, X, pid, w, sides=sides)
def claws():
    for y0, f, k in ((FY, 'FF', 1.0), (BY, 'FFB', 0.85)):
        for s, n in ((1, 'L'), (-1, 'R')):
            for q in TOES:
                tip = V((LX * s + q * (k if CAT else 0.94 if k < 1 else 1), y0 - 0.33 * k + abs(q) * 0.35, 0.15)); path(bits, curve(tip, V((q * 0.5, -1, 0.1)), (0.26 if CAT else 0.33) * k, V((0, 0, -0.15 if CAT else -0.2)), 5), [r * TK * k for r in (0.045, 0.052, 0.042, 0.024, 0.0)], X, CLAW, [(f'{f}.{n}', 1.0)], sides=6)
def crest(p0, p1, n, hts, back, w=0.1, rows=3):
    """A mane standing along the spine from p0 to p1 (their y): locks `hts(t)` tall, swept back, the outer rows lower."""
    for k in range(n):
        t = k / (n - 1); y = p0 + (p1 - p0) * t
        for j in range(rows):
            x = (j - (rows - 1) / 2) * 0.075 + R.uniform(-0.02, 0.02); h = skin.cast(V((x, y + R.uniform(-0.03, 0.03), 6)), -Z); ln = hts(t) * (1 if j == (rows - 1) / 2 else 0.75) * R.uniform(0.85, 1.15)
            path(hair, curve(h[0] - Z * 0.06, (Z * (1 - back(t)) + Y * back(t) + X * (x * 3.2 + R.uniform(-0.12, 0.12))), ln, Y * 0.3 - Z * 0.05, 4), [w * 0.8, w, w * 0.6, 0.0], X, HAIR, h[2], 0.4, 5, 0.0, 1.0)
def ringed(c, ax, u, lim, h, off, th, pid, rim=None, n=26, ns=2, rw=0.03, g=0.5, prt=None):
    """A band round a limb: an axis point, its direction, one way out from it, how far along it runs, off the skin."""
    c, ax, u = V(c), V(ax).normalized(), V(u); u = (u - ax * u.dot(ax)).normalized(); v = ax.cross(u)
    at = lambda s, t: (c + ax * (s - 0.5) * h, u * math.cos(TAU * t) + v * math.sin(TAU * t))
    shell(prt or bits, Near(lim), at, ns, n, off, th, pid, g=g, rim=rim, closed=True, out=True, far=2.0, rw=None); at.lim = lim; return at
def on(at, t, s=0.5):
    o, d = at(s, t); h = Near(at.lim).cast(o, d); return h[0], d, h[2]
def orb(c, r, w, pid=GEM, setting=STUD): ball(bits, c, r, pid, w, seg=12, rings=8); ball(bits, c + Y * r * 0.45, r * 1.22, setting, w, (1, 0.62, 1), seg=12, rings=6)
def strand(pts, r, pid, w, n=None, flat=1.0): path(bits, [V(p) for p in pts], [r] * len(pts), Y if n is None else n, pid, w, flat, 6)
claws()
EYES = []
ef, ex, eu = (0.3, 0.135, 0.07) if CAT else (0.36, 0.165, 0.09)
for s in (1, -1):
    d = (X * s * 0.42 + HF * 0.8 + UP * 0.32).normalized(); h = skin.cast(hp(ef, ex * s, eu) + d * 0.8, -d); en = (h[1] * 0.5 + d * 0.5).normalized(); c = h[0] - en * 0.03; EYES.append(h[0])
    er = (UP.cross(en) * s).normalized(); er = er if er.dot(X * s) > 0 else -er; eu_ = en.cross(er); eu_ = eu_ if eu_.dot(UP) > 0 else -eu_   # (out along the cheek, and up)
    q = Matrix((er, eu_, er.cross(eu_))).transposed().to_quaternion(); q = q @ Quaternion((0, 0, 1), 0.3 if er.cross(eu_).dot(en) > 0 or True else 0)
    ball(bits, c, 0.078, EYE, HW, (1.25 if CAT else 1.0, 0.72 if CAT else 0.85, 0.75), q, 12, 7)
    if not ELF: ball(bits, c + en * 0.045, 0.034, PUPIL, HW, (0.8, 1.0, 0.5), q, 8, 5)
    ball(bits, c + en * 0.058 + eu_ * 0.018, 0.013, SHINE, HW, seg=6, rings=4)
    path(bits, [c + er * a * 0.115 + eu_ * (0.05 + 0.022 * a) + en * (0.03 - 0.02 * a * a) for a in (-1.35, -0.7, 0.0, 0.7, 1.4)], [0.02, 0.042, 0.046, 0.04, 0.012], en, FUR, HW, sides=6, g0=0.1, g1=0.1)   # its brow, drawn down over it towards the nose
nf, nu = (0.695, 0.0) if CAT else (1.1, 0.05); ball(bits, hp(nf, 0, nu), 0.085 if CAT else 0.115, NOSE, HW, (1.75 if FORM == 'tacat' else 1.3, 0.6, 0.8), HQ, 12, 7)

if CAT:
    # Its mouth: the gums, a fang each side as long as its chin is deep, small teeth between and behind.
    ball(bits, hp(0.33, 0, -0.28), 0.17, GUM, HW, (0.98, 1.6, 0.75), HQ, 12, 8, 0.2); path(bits, [hp(f, 0, u) for f, u in ((0.12, -0.33), (0.3, -0.35), (0.44, -0.355), (0.52, -0.37))], [0.07, 0.085, 0.07, 0.0], UP, GUM, HW, flat=0.4, sides=8, g0=0.8, g1=1.0)
    L = 0.42 if ELF else 0.17
    for s in (1, -1):
        tooth(hp(0.57, 0.115 * s, -0.19), -UP * 0.98 + HF * 0.12 + X * s * 0.04, L, 0.052, -HF * 0.15, 7); tooth(hp(0.47, 0.09 * s, -0.36), UP + X * s * 0.1, 0.16 if ELF else 0.2, 0.034)
        [tooth(hp(0.63, x * s, -0.18), -UP, 0.07, 0.022, sides=5) for x in (0.025, 0.07)]; [tooth(hp(f, 0.13 * s, -0.2), -UP, 0.09, 0.028, sides=5) for f in (0.46, 0.36)]; [tooth(hp(f, 0.11 * s, -0.37), UP, 0.08, 0.025, sides=5) for f in (0.38, 0.29)]
    for i, x in enumerate((0, 0.075, -0.075, 0.04, -0.04, 0.11, -0.11)): lock(hair, hp(0.43 - 0.02 * (i % 3), x, -0.5), -UP * 0.95 - HF * 0.05 + X * x * 0.8, (0.34 if ELF else 0.44) * (1 - abs(x) * 2.2), 0.06, -HF * 0.12, RUFF if ELF else HAIR, HW, nref=HF)   # its beard
    if ELF:
        # The ruff: fur in layers fanned out from its cheeks, back and down, jagged at the edge.
        for k in range(3):
            for i in range(17):
                a = rad(-30 + i * 9.6 + 3 * k); f = 0.12 - 0.13 * k
                for s in (1, -1):
                    dr = X * s * math.cos(a) - UP * math.sin(a); o = hp(f, 0, -0.1) + dr * 1.0; hang(o, -dr, 0.32 + 0.05 * k, 0.056, -HF * 0.7 + dr * 0.8, 0.4, HW, RUFF, 0.35)
        for s in (1, -1):   # long ears laid back, their insides turned out; a tuft before each
            path(bits, curve(hp(0.02, 0.27 * s, 0.17), -HF * 0.8 + X * s * 0.52 + UP * 0.34, 0.74, V((0, 0, 0)), 7), [0.08, 0.14, 0.145, 0.12, 0.08, 0.04, 0.0], (X * s * 0.7 + UP * 0.75).normalized(), EAR, HW, flat=0.3, sides=8)
            for k in range(4): hang(hp(0.12 - 0.05 * k, 0.6 * s, 0.35), (-X * s - UP * 0.4).normalized(), 0.34, 0.06, -HF + UP * 0.25 + X * s * 0.2, 0.3, HW, RUFF)
        crest(-1.95, -0.72, 17, lambda t: 0.72 - 0.34 * t if t > 0.12 else 0.42, lambda t: 0.45 + 0.2 * t, 0.085)
        for i in range(5): hang(hp(0.34 - 0.03 * i, 0.03 * ((i % 3) - 1), 0.9), -UP, 0.3, 0.075, -HF + UP * 0.1, 0.25, HW, HAIR)
        # The collar, close under the throat, and its three stones.
        at = ringed((0, -1.42, 1.45), (0, -0.86, 0.42), X, 0.75, 0.13, 0.02, 0.035, BAND, None, 26); w = skin.near(V((0, -1.3, 1.0)))[2]
        o = skin.cast(V((0, -1.42, 1.45)), -Z, 2)[0]
        for x, ln, r in ((0.0, 0.52, 0.1), (0.17, 0.24, 0.068), (-0.17, 0.2, 0.068)):
            p = o + V((x, -0.05 - abs(x) * 0.2, 0.06 + abs(x) * 0.35)); path(bits, [p, p - Z * ln * 0.5, p - Z * ln], [0.045 if not x else 0.03] * 3, Y, BAND, w, 0.35, 6); orb(p - Z * (ln + r * 0.8), r, w)
    else:
        # The mane: from the crown round behind the ears and down under the throat to its breast, laid back in three layers.
        for k in range(4):
            for i in range(-1, 17):
                a = rad(-62 + i * 10.2 + 5 * (k % 2)); f = 0.16 - 0.19 * k
                for s in (1, -1):
                    dr = X * s * math.cos(a) - UP * math.sin(a); o = hp(f, 0, -0.08) + dr * 1.3; hang(o, -dr, 0.42 + 0.08 * k, 0.078, -HF * 0.8 + dr * 0.3 - Z * (0.2 + 0.3 * math.cos(a)), 0.3, HW, HAIR, 0.36)
        for y in (-1.72, -1.58, -1.44, -1.3):
            for x in (-0.24, -0.08, 0.08, 0.24): hang((x + R.uniform(-0.04, 0.04), y, 0.7), Z, 0.5, 0.085, -Z * 0.9 + Y * 0.4, 0.6, None, HAIR)
        crest(-1.9, -0.62, 16, lambda t: 0.62 - 0.3 * t, lambda t: 0.48 + 0.2 * t, 0.095)
        for i in range(6): hang(hp(0.3 - 0.02 * i, 0.05 * ((i % 3) - 1), 0.9), -UP, 0.34, 0.085, -HF + UP * 0.1, 0.25, HW, HAIR)
        for s in (1, -1):
            b = hp(0.02, 0.27 * s, 0.17); horn(bezier(b, b + X * s * 0.4 - UP * 0.04, b + X * s * 0.68 + UP * 0.12, b + X * s * 0.66 + UP * 0.78 + HF * 0.06, 10), [0.14, 0.14, 0.136, 0.126, 0.112, 0.096, 0.076, 0.054, 0.028, 0.0])
            path(bits, curve(hp(0.12, 0.3 * s, 0.05), X * s * 0.95 - UP * 0.1 + HF * 0.1, 0.52, V((0, 0, -0.1)), 6), [0.05, 0.1, 0.115, 0.09, 0.05, 0.0], HF, EAR, HW, flat=0.35, sides=8)
            c = hp(0.1, 0.27 * s, -0.36); pts = [c - UP * 0.11 * i + X * s * 0.012 * i for i in range(8)]   # the braids, bound twice
            path(bits, pts, [0.05, 0.06, 0.055, 0.06, 0.052, 0.055, 0.045, 0.0], Y, HAIR, HW, sides=7); [path(bits, [pts[i] + UP * 0.03, pts[i], pts[i + 1], pts[i + 1] - UP * 0.02], [0.058, 0.07, 0.07, 0.056], Y, WRAP, HW, sides=8) for i in (3,)]
            for q in (-0.03, 0.0, 0.03): lock(hair, pts[6] + X * q, -UP + X * q * 5, 0.24, 0.045, V((0, 0, 0)), HAIR, HW)
        # the ring through its nose
        path(bits, [hp(0.745 + 0.03 * math.sin(a), 0.085 * math.cos(a), -0.075 + 0.1 * math.sin(a)) for a in (rad(35 - 250 * i / 11) for i in range(12))], [0.022] * 12, HF, RING, HW, sides=6)
        for k in range(12): a = TAU * k / 12; d = V((math.cos(a), 0.0, math.sin(a))); path(hair, curve(TP[7] + d * 0.05 - Y * 0.1, Y + d * 0.35, 0.5, V((0, 0, -0.12)), 5), [0.06, 0.1, 0.09, 0.05, 0.0], d, HAIR, [('Tail8', 1.0)], 0.6, 6, 0.0, 1.0)   # the tail's tassel
    for s, n in ((1, 'L'), (-1, 'R')):   # the cuffs, over the wrists, studded
        at = ringed((LX * s, -1.06, 0.45), (0, -0.2, 1), X, 0.3, 0.16, 0.018, 0.04, BAND, None, 18)
        for t in (0.0, 0.17, 0.33, 0.5, 0.67, 0.83): p, d, w = on(at, t); ball(bits, p + d * 0.045, 0.034, STUD, w, seg=8, rings=5)
else:
    # Every tooth bared: a row along each lip, a long one at each corner in front.
    ball(bits, hp(0.5, 0, -0.3), 0.21, GUM, HW, (1.2, 2.15, 0.72), HQ, 14, 8, 0.2); path(bits, [hp(f, 0, u) for f, u in ((0.12, -0.36), (0.45, -0.41), (0.72, -0.42), (0.82, -0.43))], [0.08, 0.095, 0.08, 0.0], UP, GUM, HW, flat=0.4, sides=8, g0=0.8, g1=1.0)
    def row(c, n, r0, r1, up, L0):
        """A row of blunt teeth round the front of a jaw: c the middle of its bend, r0 across, r1 forward; then back along its side."""
        for i in range(n):
            q = i / (n - 1); a = q * 1.6
            f, x_ = (c + r1 * math.cos(a / 1.6 * 1.57 * 2), r0 * math.sin(a / 1.6 * 1.57 * 2)) if q <= 0.5 else (c - (q - 0.5) * 0.85, r0 * (1 + (q - 0.5) * 0.35))
            big = 1.75 if abs(q - 0.36) < 0.5 / (n - 1) else 1.0
            for s in (1, -1): p = hp(f, x_ * s, L0); d = (UP if up else -UP) + X * s * 0.08; path(bits, curve(p, d, 0.125 * big, V((0, 0, 0)), 4), [0.036, 0.04, 0.032, 0.0] if big > 1 else [0.034, 0.038, 0.034, 0.02], X, FANG, HW, sides=5)
    row(0.84, 11, 0.195, 0.15, False, -0.15); row(0.68, 10, 0.18, 0.13, True, -0.45)
    crest(-1.92, -0.05, 27, lambda t: 0.6 - 0.24 * t if t > 0.1 else 0.42, lambda t: 0.42 + 0.16 * t, 0.085)
    for i in range(6): hang(hp(0.24 - 0.04 * i, 0.05 * ((i % 3) - 1), 0.9), -UP, 0.32, 0.08, -HF + UP * 0.1, 0.25, HW, HAIR)
    # The cord round its neck.
    at = ringed((0, -1.32, 1.5), (0, -0.9, 0.36), X, 1.1, 0.1, 0.014, 0.03, CORD, None, 34, 1); o = skin.cast(V((0, -1.36, 1.5)), -Z, 3); w = skin.near(V((0, -1.3, 0.8)))[2]; o = o[0] + V((0, -0.02, -0.02))
    if ELF:
        ball(bits, o - Z * 0.2, 0.115, ACORN, w, (1, 1, 1.25), seg=12, rings=8, g=0.2); ball(bits, o - Z * 0.09, 0.14, ACORN, w, (1, 1, 0.62), seg=12, rings=6, g=0.9); path(bits, [o - Z * 0.32, o - Z * 0.38], [0.03, 0.0], X, ACORN, w, sides=6)
        for s in (1, -1): path(bits, curve(o + X * s * 0.06 - Z * 0.02, X * s * 0.75 - Z * 0.75 - Y * 0.2, 0.42, V((0, 0, -0.2)), 6), [0.02, 0.09, 0.115, 0.09, 0.045, 0.0], (Y + X * s * 0.3).normalized(), LEAF, w, 0.16, 6)
        for s in (1, -1):
            path(bits, curve(hp(0.04, 0.34 * s, 0.1), -HF * 0.62 + X * s * 0.78 + UP * 0.06, 1.0, V((0, 0, 0)), 7), [0.09, 0.14, 0.145, 0.125, 0.09, 0.045, 0.0], (HF * 0.6 + X * s * 0.3 + UP * 0.45).normalized(), EAR, HW, flat=0.32, sides=8)
            for k in range(9): hang(hp(0.22 - 0.022 * k, 0.9 * s, 0.13 - 0.012 * k), -X * s, 0.56 * (0.8 + 0.05 * k), 0.042, -UP * 0.95 - HF * (0.05 + 0.075 * k), 0.3, HW, HAIR, 0.5, 0.3)   # the tassels before them
    else:
        def winged(q, ln, w):
            strand([q, q - Z * ln * 0.5, q - Z * ln], 0.024, WRAP, w); q = q - Z * (ln + 0.05); orb(q - Y * 0.045, 0.05, w)
            for e in (1, -1): path(bits, curve(q, X * e * 0.95 + Z * 0.05, 0.27, V((0, 0, 0.4)), 5), [0.07, 0.072, 0.056, 0.034, 0.0], Y, METAL, w, 0.25, 6)
        winged(o + V((-0.3, -0.02, 0.1)), 0.32, w)
        for i in range(-2, 3):   # beads each side of the bird's skull
            if i: p = o + V((0.13 * i, 0.03, 0.05 * abs(i))); ball(bits, p, 0.05, BEAD, w, seg=8, rings=6)
        c = o - Z * 0.17 - Y * 0.03; ball(bits, c, 0.15, SKULL, w, (0.95, 0.85, 1.0), seg=14, rings=9, g=0.5); path(bits, curve(c - Z * 0.09 - Y * 0.06, -Z * 0.95 - Y * 0.3, 0.3, V((0, 0.1, 0)), 5), [0.085, 0.07, 0.05, 0.028, 0.0], Y, SKULL, w, sides=8, g0=0.5, g1=0.9)
        for s in (1, -1): ball(bits, c + V((0.062 * s, -0.115, 0.0)), 0.042, PUPIL, w, (1.1, 0.5, 0.8), seg=8, rings=5)
        for s in (1, -1):
            b = hp(0.04, 0.31 * s, 0.17); pts = bezier(b, b + X * s * 0.26 + UP * 0.05, b + X * s * 0.36 + UP * 0.22, b + X * s * 0.26 + UP * 0.8 + HF * 0.12, 11); rr = [0.13, 0.13, 0.126, 0.12, 0.11, 0.1, 0.088, 0.072, 0.052, 0.028, 0.0]; horn(pts, rr); horn(pts[1:5], [0.142, 0.152, 0.148, 0.132], pid=WRAP)
            ear = hp(0.06, 0.34 * s, 0.03); path(bits, curve(ear, X * s * 0.95 - UP * 0.05 + HF * 0.1, 0.64, V((0, 0, -0.12)), 6), [0.06, 0.12, 0.14, 0.11, 0.06, 0.0], HF, EAR, HW, flat=0.35, sides=8)
            winged(ear + X * s * 0.42 - UP * 0.1, 0.3, HW)   # the winged stone hung from it
        for i in range(26): f = 0.62 - 0.13 * (i % 5); x = (R.random() * 2 - 1) * (0.2 - 0.12 * f / 0.62); hang(hp(f, x, -1.5), UP, 0.4, 0.062, -HF * 0.6 - UP * 0.35, 0.6, HW, HAIR, 0.4)   # the bristles of its chin
    for s, n in ((1, 'L'), (-1, 'R')):   # a band round each arm above the elbow, and what's set in it
        at = ringed((0.6 * s, -1.0, 0.74), (0, -0.05, 1), X * s, 0.42, 0.2 if ELF else 0.3, 0.022, 0.045, BAND, None, 22, 2); p, d, w = on(at, 0.0); d = (d + V((0, -0.35, 0))).normalized(); q = Z.rotation_difference(d); c = p + d * 0.06
        ball(bits, c, 0.13, METAL, w, (1.15, 0.9, 0.35), q, 16, 6); ball(bits, c + d * 0.03, 0.085, GEM, w, (1.15, 0.9, 0.45), q, 14, 6)
        if ELF:
            for k in range(7): a = (k - 3) / 3; path(bits, curve(c - d * 0.02 + Y * 0.06, Y * 0.85 + Z * a * 0.75 + X * s * (0.5 - 0.1 * abs(a)), 0.66 - 0.07 * abs(a), V((0, 0, 0)), 7), [0.03, 0.055, 0.08, 0.095, 0.09, 0.06, 0.0], (X * s * 0.85 - Y * 0.5).normalized(), FEATHER, w, 0.18, 6)
            for t in (0.12, 0.22, 0.78, 0.88): p, d, w = on(at, t); ball(bits, p + d * 0.05, 0.03, STUD, w, (1, 1, 0.8), seg=8, rings=5)
parts = [body, hair.build(), bits.build()]; print('TRIS', [K.tris(o) for o in parts])

# ---- Paint -----------------------------------------------------------------------------------------------------------
K.POS = 0.095; K.RES = 1024; K.AO_DIST = 0.4
Bk = K.bake(parts); pid, tip, pos, nrm, ao = Bk['pid'], Bk['grad'][..., None], Bk['pos'], Bk['nrm'], Bk['ao'][..., None]
x, y, z = pos[..., 0:1], pos[..., 1:2], pos[..., 2:3]; up = nrm[..., 2:3]; ax_ = np.abs(x)
A = lambda *v: np.array(v, np.float32)
n1 = fbm(pos, 1.6, 3, 1)[..., None]; n2 = fbm(pos * A(3, 0.9, 3), 4.5, 3, 2)[..., None]; st = np.clip((n2 - 0.5) * 2.4, -1, 1)
Hn, hf, hu = (A(*v) for v in (H, HF, UP)); f = ((pos - Hn) @ hf)[..., None] / HS; u = ((pos - Hn) @ hu)[..., None] / HS; hx = ax_ / HS
head = ss(-0.2, 0.05, f); eyes = np.max([ss(0.17, 0.07, np.linalg.norm(pos - A(*e), axis=-1)) for e in EYES], 0)[..., None]
onleg = ss(0.95, 0.7, z) * (1 - head)
def strokes(al, wide=19.0, long_=2.0, sd=30):   # fur lying along `al`: noise drawn out that way, bent a little as it goes
    al = np.array(al, np.float32); al /= np.linalg.norm(al); e1 = np.cross(al, A(1, 0, 0)); e1 /= np.linalg.norm(e1); e2 = np.cross(al, e1); wv = fbm(pos, 1.7, 2, sd + 5) - 0.5
    q = np.stack([(pos @ al) * long_, (pos @ e1) * wide + wv * 7, (pos @ e2) * wide + wv * 4.0], -1); return np.clip((fbm(q, 1.0, 3, sd)[..., None] - 0.5) * 3.6, -1, 1)
onback = ss(0.55, 0.85, up) * (1 - head)
fur_ = strokes((0, 0.8, -0.6)); fur_ = fur_ + (strokes((0, 1, 0.0), sd=41) - fur_) * onback; fur_ = fur_ + (strokes((0, 0.15, -1), sd=52) - fur_) * onleg; fur_ = fur_ + (strokes(-hf - hu * 0.2, 24, 3.2, 63) - fur_) * head; strand_ = 0.5 + 0.5 * fur_; paw = ss(0.42, 0.24, z + 0.06 * st) * (1 - head); ragged = (fbm(pos, 9, 2, 9)[..., None] - 0.5)
belly = ss(-0.2, -0.75, up) * (1 - onleg)
# The marks on its shoulders: a crescent like a cup, and on a bear a ring with its middle over it.
sy, sz_ = (-0.72, 1.98) if CAT else (-0.84, 1.62); side = ss(0.25, 0.5, np.abs(nrm[..., 0:1])) if not CAT else ss(0.12, 0.3, ax_)
dy, dz = y - sy, z - sz_; rr = np.sqrt(dy ** 2 + dz ** 2) + ragged * 0.035; an = np.abs(np.arctan2(dy + (0.0 if CAT else -0.15) * 0, -dz))
if CAT: cup = ss(0.085, 0.06, np.abs(np.sqrt(dy ** 2 + (dz - 0.16) ** 2) + ragged * 0.05 - 0.34) + 0.06 * np.clip(an / 1.35, 0, 2) ** 2) * side; ring = np.zeros_like(cup)
else: cup = ss(0.075, 0.05, np.abs(np.sqrt((dy - 0.02) ** 2 + (dz + 0.0) ** 2) + ragged * 0.05 - 0.4) + 0.06 * np.clip(an / 1.15, 0, 3) ** 2) * side; ring = ss(0.05, 0.03, np.abs(rr - 0.17)) * side; dot = ss(0.075, 0.05, rr) * side
offeye = lambda F, U: (f - F, u - U)
if FORM == 'necat': face = ss(0.058, 0.044, np.abs(f - 0.36 + 0.028 * np.sin((u + 0.02) * 26) - (u + 0.1) * 0.3) + 0.05 * ss(-0.12, -0.3, u) ) * ss(0.06, 0.03, u) * ss(-0.31, -0.27, u) * ss(0.12, 0.16, hx) + ss(0.018, 0.01, np.abs(np.sqrt((hx - 0.1) ** 2 + (f - 0.24) ** 2) - 0.055)) * ss(0.1, 0.16, u) * ss(0.24, 0.27, f + 0.0)
elif FORM == 'tacat': face = np.max([ss(0.016, 0.009, np.abs((f - F) + (u + 0.08) * 0.45)) for F in (0.4, 0.46, 0.52)], 0) * ss(0.1, 0.13, hx) * ss(0.02, -0.01, u) * ss(-0.22, -0.17, u)
elif FORM == 'nebear': face = np.maximum(ss(0.055, 0.035, np.abs((f - 0.33) + 0.03 * np.sin(u * 26)) + 0.05 * ss(-0.15, -0.35, u)) * ss(0.0, -0.05, u) * ss(-0.42, -0.34, u), ss(0.03, 0.018, np.abs(u + 0.13 - (f - 0.25) * 0.4)) * ss(0.12, 0.16, f) * ss(0.36, 0.33, f)) * ss(0.12, 0.17, hx)
else: face = np.max([ss(0.022, 0.013, np.abs(f - F)) for F in (0.62, 0.7, 0.78)], 0) * ss(0.08, 0.13, u) * ss(0.13, 0.1, hx) + ss(0.05, 0.03, np.sqrt((f - 0.92) ** 2 + hx ** 2)) * ss(0.05, 0.1, u)
face = np.clip(face, 0, 1) * head
spine = ss(0.16, 0.09, ax_ + ragged * 0.08) * ss(0.35, 0.6, up) * (ss(-2.1, -1.95, y) * ss(-0.45, -0.62, y) if CAT else ss(0.15, -0.1, y) * ss(-2.1, -1.95, y))   # its hide dark under the crest
W = rgb(255, 255, 255)
def C(**k): return k
NEB = C(claw=(rgb(40, 32, 34), rgb(120, 104, 92)), fang=(rgb(150, 124, 84), rgb(238, 230, 206)), gumc=rgb(120, 60, 92), feather=(rgb(12, 22, 24), rgb(20, 116, 78), rgb(40, 34, 70)), acorn=(rgb(168, 128, 58), rgb(92, 58, 34)), metal=rgb(176, 170, 140), stud=rgb(206, 178, 90), earin=rgb(232, 220, 200), eartip=rgb(142, 92, 52))
TAB = C(claw=(rgb(34, 32, 40), rgb(110, 104, 106)), fang=(rgb(150, 124, 84), rgb(238, 230, 206)), gumc=rgb(130, 72, 96), skull=rgb(214, 206, 172), metal=rgb(150, 154, 150), stud=rgb(200, 160, 80), horn=(rgb(64, 52, 60), rgb(30, 24, 34)), eye=rgb(214, 160, 60))
NEC = C(claw=(rgb(40, 32, 34), rgb(110, 90, 84)), fang=(rgb(150, 110, 50), rgb(236, 206, 130)), gumc=rgb(108, 46, 44), metal=rgb(120, 104, 100))
TAC = C(claw=(rgb(40, 34, 34), rgb(120, 104, 90)), fang=(rgb(160, 126, 66), rgb(236, 212, 146)), gumc=rgb(110, 50, 60), metal=rgb(120, 116, 104), muzzle=rgb(224, 212, 176), ringc=rgb(196, 124, 66))
COATS = {
 'nebear': {   # (WoW's displays 29413 to 29417)
  '29413': C(back=rgb(104, 44, 84), coat=rgb(150, 82, 122), pale=rgb(192, 162, 184), leg=rgb(88, 36, 70), snout=rgb(214, 150, 184), hair=(rgb(16, 40, 44), rgb(74, 146, 138)), mark=rgb(48, 52, 82), eye=rgb(190, 248, 255), leaf=rgb(96, 142, 44), gem=rgb(236, 176, 120), band=rgb(36, 56, 58), nose=rgb(56, 28, 44)),
  '29414': C(back=rgb(30, 42, 50), coat=rgb(58, 74, 82), pale=rgb(116, 130, 136), leg=rgb(22, 32, 40), snout=rgb(62, 66, 80), hair=(rgb(104, 114, 122), rgb(244, 248, 250)), mark=rgb(202, 200, 164), eye=rgb(170, 240, 255), leaf=rgb(176, 138, 46), gem=rgb(214, 226, 246), band=rgb(86, 62, 44), nose=rgb(20, 22, 28)),
  '29415': C(back=rgb(74, 68, 104), coat=rgb(118, 110, 144), pale=rgb(184, 174, 180), leg=rgb(62, 58, 92), snout=rgb(178, 172, 210), hair=(rgb(38, 30, 26), rgb(126, 106, 88)), mark=rgb(70, 40, 74), eye=rgb(255, 206, 70), leaf=rgb(96, 142, 44), gem=rgb(236, 224, 170), band=rgb(88, 56, 46), nose=rgb(46, 38, 60)),
  '29416': C(back=rgb(150, 146, 118), coat=rgb(194, 196, 168), pale=rgb(214, 218, 214), leg=rgb(146, 136, 110), snout=rgb(232, 206, 190), hair=(rgb(24, 32, 40), rgb(112, 136, 144)), mark=rgb(92, 48, 76), eye=rgb(255, 196, 60), leaf=rgb(92, 66, 110), gem=rgb(240, 190, 160), band=rgb(36, 48, 60), nose=rgb(84, 80, 62)),
  '29417': C(back=rgb(112, 66, 50), coat=rgb(162, 114, 86), pale=rgb(206, 188, 176), leg=rgb(104, 58, 46), snout=rgb(226, 170, 160), hair=(rgb(28, 30, 52), rgb(104, 112, 156)), mark=rgb(78, 76, 46), eye=rgb(255, 206, 70), leaf=rgb(96, 82, 116), gem=rgb(230, 224, 170), band=rgb(74, 76, 58), nose=rgb(76, 54, 46))},
 'tabear': {   # (2289 and 29418 to 29421)
  '29418': C(back=rgb(38, 40, 46), coat=rgb(66, 68, 74), pale=rgb(158, 136, 106), leg=rgb(50, 26, 26), snout=rgb(90, 76, 80), hair=(rgb(44, 32, 24), rgb(142, 112, 86)), mark=rgb(230, 224, 200), mark2=rgb(206, 138, 40), face=rgb(236, 236, 232), leaf=0, gem=rgb(255, 120, 50), band=rgb(178, 164, 164), nose=rgb(28, 22, 26)),
  '29419': C(back=rgb(142, 134, 126), coat=rgb(180, 174, 164), pale=rgb(208, 194, 182), leg=rgb(96, 94, 106), snout=rgb(226, 214, 202), hair=(rgb(38, 46, 56), rgb(150, 170, 180)), mark=rgb(54, 46, 60), mark2=rgb(120, 122, 214), face=rgb(50, 46, 58), gem=rgb(250, 170, 70), band=rgb(130, 94, 56), nose=rgb(60, 46, 50)),
  '29420': C(back=rgb(150, 106, 54), coat=rgb(198, 154, 92), pale=rgb(224, 206, 150), leg=rgb(122, 78, 44), snout=rgb(236, 204, 160), hair=(rgb(20, 20, 20), rgb(92, 88, 76)), mark=rgb(76, 76, 98), mark2=rgb(24, 132, 172), face=rgb(28, 116, 156), gem=rgb(196, 150, 230), band=rgb(56, 66, 40), nose=rgb(70, 46, 40), horn=(rgb(120, 84, 62), rgb(64, 42, 34)), eye=rgb(120, 200, 110)),
  '29421': C(back=rgb(188, 184, 170), coat=rgb(222, 218, 202), pale=rgb(232, 226, 212), leg=rgb(162, 156, 150), snout=rgb(236, 222, 208), hair=(rgb(60, 54, 48), rgb(196, 190, 176)), mark=rgb(108, 40, 56), mark2=rgb(168, 148, 66), face=rgb(120, 56, 64), gem=rgb(150, 206, 110), band=rgb(116, 38, 56), nose=rgb(76, 52, 48)),
  '2289': C(back=rgb(120, 74, 44), coat=rgb(170, 118, 74), pale=rgb(190, 178, 168), leg=rgb(94, 56, 36), snout=rgb(228, 190, 160), hair=(rgb(24, 24, 26), rgb(118, 112, 108)), mark=rgb(236, 228, 204), mark2=rgb(184, 48, 36), face=rgb(240, 232, 216), gem=rgb(60, 236, 214), band=rgb(156, 38, 40), nose=rgb(56, 38, 38))},
 'necat': {   # (892 and 29405 to 29408)
  '892': C(back=rgb(24, 20, 42), coat=rgb(48, 44, 70), pale=rgb(86, 92, 112), leg=rgb(70, 72, 90), snout=rgb(112, 98, 124), ruff=(rgb(96, 100, 120), rgb(206, 220, 224)), hair=(rgb(16, 60, 62), rgb(70, 160, 150)), mark=rgb(128, 158, 168), face=rgb(140, 172, 184), eye=rgb(255, 220, 240), gem=rgb(255, 110, 190), band=rgb(128, 76, 40), stud=rgb(220, 180, 100), nose=rgb(120, 76, 84)),
  '29405': C(back=rgb(92, 34, 76), coat=rgb(134, 62, 108), pale=rgb(196, 144, 172), leg=rgb(160, 98, 132), snout=rgb(210, 150, 168), ruff=(rgb(190, 140, 160), rgb(252, 238, 238)), hair=(rgb(72, 12, 72), rgb(176, 50, 160)), mark=rgb(176, 204, 178), face=rgb(28, 98, 70), eye=rgb(226, 255, 190), gem=rgb(206, 255, 70), band=rgb(48, 36, 52), stud=rgb(200, 180, 200), nose=rgb(130, 82, 78)),
  '29406': C(back=rgb(56, 34, 92), coat=rgb(88, 66, 130), pale=rgb(158, 160, 194), leg=rgb(158, 154, 186), snout=rgb(160, 146, 190), ruff=(rgb(150, 142, 184), rgb(236, 236, 248)), hair=(rgb(92, 92, 134), rgb(196, 200, 232)), mark=rgb(140, 150, 196), face=rgb(74, 70, 126), eye=rgb(236, 240, 255), gem=rgb(100, 236, 255), band=rgb(124, 98, 40), stud=rgb(226, 206, 120), nose=rgb(110, 84, 110)),
  '29407': C(back=rgb(34, 40, 104), coat=rgb(56, 68, 144), pale=rgb(128, 186, 188), leg=rgb(128, 164, 176), snout=rgb(156, 156, 204), ruff=(rgb(140, 150, 200), rgb(236, 240, 250)), hair=(rgb(20, 38, 110), rgb(66, 110, 206)), mark=rgb(186, 172, 208), face=rgb(66, 40, 108), eye=rgb(224, 255, 250), gem=rgb(90, 255, 170), band=rgb(60, 58, 48), stud=rgb(190, 180, 140), nose=rgb(104, 86, 118)),
  '29408': C(back=rgb(128, 122, 164), coat=rgb(172, 168, 198), pale=rgb(238, 234, 230), leg=rgb(232, 228, 224), snout=rgb(234, 224, 228), ruff=(rgb(222, 196, 214), rgb(255, 246, 252)), hair=(rgb(132, 74, 128), rgb(226, 156, 206)), mark=rgb(30, 92, 128), face=rgb(28, 88, 124), eye=rgb(255, 250, 206), gem=rgb(150, 100, 255), band=rgb(62, 56, 84), stud=rgb(196, 200, 240), nose=rgb(92, 86, 120), claw=(rgb(24, 52, 56), rgb(110, 130, 132)))},
 'tacat': {   # (8571 and 29409 to 29412)
  '29409': C(back=rgb(178, 170, 140), coat=rgb(210, 204, 178), pale=rgb(222, 206, 200), leg=rgb(188, 180, 164), snout=rgb(236, 226, 190), hair=(rgb(34, 26, 34), rgb(112, 98, 106)), mark=rgb(20, 122, 160), face=rgb(24, 128, 170), eye=rgb(150, 210, 230), band=rgb(76, 52, 60), stud=rgb(200, 180, 170), horn=(rgb(166, 150, 140), rgb(52, 42, 42)), wrap=rgb(108, 66, 60), nose=rgb(120, 76, 66)),
  '29410': C(back=rgb(150, 106, 38), coat=rgb(196, 148, 66), pale=rgb(224, 184, 142), leg=rgb(150, 100, 50), snout=rgb(232, 196, 120), hair=(rgb(48, 26, 14), rgb(130, 82, 48)), mark=rgb(180, 80, 38), face=rgb(176, 72, 36), eye=rgb(150, 220, 110), band=rgb(100, 56, 40), stud=rgb(220, 176, 110), horn=(rgb(120, 96, 90), rgb(44, 34, 40)), wrap=rgb(120, 66, 40), nose=rgb(112, 72, 56)),
  '29411': C(back=rgb(134, 62, 26), coat=rgb(180, 94, 44), pale=rgb(220, 154, 122), leg=rgb(122, 54, 26), snout=rgb(206, 136, 76), hair=(rgb(30, 18, 18), rgb(98, 70, 62)), mark=rgb(226, 214, 176), face=rgb(236, 222, 190), eye=rgb(90, 200, 120), band=rgb(84, 88, 74), stud=rgb(206, 160, 130), horn=(rgb(206, 190, 186), rgb(96, 78, 40)), wrap=rgb(98, 100, 76), nose=rgb(92, 62, 58)),
  '29412': C(back=rgb(26, 28, 40), coat=rgb(50, 54, 70), pale=rgb(82, 90, 106), leg=rgb(34, 36, 48), snout=rgb(66, 62, 80), hair=(rgb(84, 82, 92), rgb(214, 210, 214)), mark=rgb(182, 34, 34), face=rgb(190, 36, 36), eye=rgb(236, 200, 110), band=rgb(118, 54, 34), stud=rgb(220, 170, 110), horn=(rgb(110, 84, 88), rgb(44, 32, 42)), wrap=rgb(150, 44, 40), muzzle=rgb(196, 188, 168), nose=rgb(80, 60, 66)),
  '8571': C(back=rgb(94, 62, 26), coat=rgb(136, 96, 46), pale=rgb(178, 136, 122), leg=rgb(74, 46, 28), snout=rgb(142, 106, 64), hair=(rgb(136, 100, 52), rgb(232, 200, 136)), mark=rgb(66, 40, 22), face=rgb(82, 44, 26), eye=rgb(196, 150, 230), band=rgb(72, 46, 50), stud=rgb(180, 150, 130), horn=(rgb(70, 58, 64), rgb(28, 24, 34)), wrap=rgb(110, 50, 42), muzzle=rgb(186, 172, 146), ringc=rgb(40, 124, 110), nose=rgb(70, 56, 62))}}[FORM]
SHARED = dict(nebear=NEB, tabear=TAB, necat=NEC, tacat=TAC)[FORM]
def paint(P):
    P = {**SHARED, **P}; h0, h1 = P['hair']
    coat = mix(P['coat'], P['back'], np.clip(ss(0.15, 0.95, up + (n1 - 0.5) * 0.7) * 0.8 + (0 if CAT else ss(0.1, 0.9, y) * 0.35), 0, 1))
    coat = mix(coat, P['leg'], np.clip(onleg * 0.75 + paw * 0.35 + (n1 - 0.5) * 0.3 * onleg, 0, 1)); coat = mix(coat, P['pale'], np.clip(belly + (n1 - 0.5) * 0.25 * (belly > 0.05), 0, 1) * 0.9)
    lite = 0.13 if not CAT else 0.08; coat = coat * (1 + lite * 0.5 * st + (0.62 if not CAT else 0.5) * (strand_ - 0.5)) + (0.06 if not CAT else 0.025) * ss(0.7, 1.0, strand_)   # the fur's locks, their edges caught by the light
    coat = mix(coat, P['snout'] * (1 + 0.08 * st), np.clip(head * ((ss(0.7, 1.05, f) * 0.7 + ss(0.13, 0.1, hx) * ss(0.05, 0.12, u) * ss(0.3, 0.6, f) * 0.35) * 1.0 + (0.0 if not CAT else ss(0.3, 0.5, f) * 0.5) + (0.55 if FORM == 'necat' else 0)), 0, 1))
    if FORM == 'tacat': coat = mix(coat, P['muzzle'], head * ss(0.5, 0.62, f) * ss(0.02, -0.05, u)); coat = mix(coat, h0 * 1.4, head * ss(0.3, 0.15, f) * 0.85)
    if FORM == 'necat':
        coat = mix(coat, P['ruff'][1], head * ss(0.12, 0.2, hx) * ss(-0.05, -0.2, u) * 0.6)
        band_ = ss(0.3, 0.26, ax_ + ragged * 0.05) * ss(0.12, 0.16, ax_) * ss(0.2, 0.5, up) * ss(-1.95, -1.8, y) * ss(-0.55, -0.7, y); coat = mix(coat, mix(P['ruff'][0], P['coat'], 0.35), band_ * 0.8)   # the paler fur that edges its crest
    coat = mix(coat, h0 * 1.15 * (0.85 + 0.3 * strand_), spine)
    coat = mix(coat, P['mark'], cup * 0.94)
    if not CAT: coat = mix(coat, P.get('mark2', P['mark']), ring * 0.94); coat = mix(coat, P['mark'], dot * 0.94)
    coat = mix(coat, P.get('face', P['mark']), face * 0.95)
    coat = mix(coat, P['back'] * 0.3, eyes * 0.75); coat = np.where((pid == FUR)[..., None] & (np.abs(tip - 0.1) < 0.04), mix(P['coat'], P['snout'], 0.35) * (0.8 + 0.4 * ss(-0.2, 0.9, up)), coat)
    lips = head * ss(0.05, 0.0, np.abs(u + (0.2 if CAT else 0.16))) * ss(0.35, 0.5, f); coat = mix(coat, P['gumc'] * 0.7, lips * (0.55 if CAT else 0.7))
    hk = np.clip(tip * 0.75 + (fbm(pos * A(6, 2, 2), 5, 2, 12)[..., None] - 0.5) * 1.1 + 0.12, 0, 1); hairc = mix(h0, h1, hk) * (0.86 + 0.28 * strand_)
    ruff = mix(P['ruff'][0], P['ruff'][1], np.clip(tip * 0.9 + st * 0.15, 0, 1)) if 'ruff' in P else hairc
    fnt = ss(0.0, 0.5, (nrm @ hf)[..., None] if FORM in ('tabear', 'tacat') else np.abs(nrm[..., 0:1]))
    ear = mix(P['coat'], P.get('earin', mix(P['pale'], rgb(226, 170, 150), 0.4)), fnt * ss(0.95, 0.7, tip)); ear = mix(ear, P.get('eartip', P['back']), ss(0.72, 0.8, tip) * (1 if FORM == 'nebear' else 0.6))
    c0, c1 = P['claw']; claw = mix(c1, c0, ss(0.15, 0.75, tip)) * (1 + 0.25 * ss(0.3, 0.9, up)); fang = mix(P['fang'][0], P['fang'][1], ss(0.0, 0.5, tip)) * (1 + 0.06 * st)
    gum = mix(rgb(50, 16, 24), P['gumc'], ss(0.3, 0.9, tip)); grain = fbm(pos, 14, 2, 21)[..., None] - 0.5; edge_ = 1 + 0.45 * grain
    horn_ = mix(P.get('horn', (W, W))[0], P.get('horn', (W, W))[1], ss(0.1, 0.8, tip)) * (0.9 + 0.2 * (np.sin(tip * 60) > 0.6)) * edge_
    band = P['band'] * edge_ * (1 + 0.35 * up) * mix(0.72, 1.12, ss(0.3, 0.6, tip)); band = mix(band, P['stud'] * 0.9, (np.sin(z * 58 + 0.6) > 0.86) * (0.75 if FORM == 'tabear' else 0.0)); metal = P['metal'] * edge_ * (0.75 + 0.5 * ss(-0.3, 0.9, up))
    gem = mix(P.get('gem', W) * 0.85, W, ss(0.75, 1.0, (nrm @ A(0.25, -0.7, 0.67))[..., None]) * 0.8); wrap = P.get('wrap', P['band']) * edge_ * (0.7 + 0.45 * (np.sin((z * 1.0 + ax_ * 0.5) * 62) > -0.3))
    skull = P.get('skull', W) * edge_ * (1 - 0.35 * ss(0.6, 0.95, tip)); skull = mix(skull, P['band'], ss(0.03, 0.02, np.abs(ax_ - 0.05)) * ss(-0.2, 0.2, up) * 0.8)
    leaf = (P['leaf'] if 'leaf' in P and not isinstance(P['leaf'], int) else W) * (0.75 + 0.5 * tip) * edge_; ac = P.get('acorn', (W, W)); acorn = np.where(tip > 0.6, ac[1] * (0.7 + 0.6 * (np.sin(x * 90) * np.sin(z * 90 + y * 50) > 0)), ac[0] * (0.8 + 0.4 * up))
    fe = P.get('feather', (W, W, W)); feather = mix(mix(fe[0], fe[1], ss(0.35, 0.6, tip)), fe[2], ss(0.75, 0.95, tip)) * (0.75 + 0.5 * (np.sin((z + y) * 85) > 0))
    cord = np.where(np.sin(np.arctan2(x, z - 1.5) * 26) > -0.6, P['band'] * (0.8 + 0.4 * edge_ * tip), P['coat'] * 0.8); ringc = P.get('ringc', W) * (0.75 + 0.6 * ss(0, 0.9, up)); col = coat
    for k, c in ((HAIR, hairc), (RUFF, ruff), (CLAW, claw), (FANG, fang), (EYE, P['eye']), (SHINE, W), (EAR, ear), (NOSE, P['nose'] * (0.8 + 0.5 * ss(0, 0.9, up))), (GUM, gum), (HORN, horn_), (WRAP, wrap), (BAND, band), (STUD, P.get('stud', W) * (0.75 + 0.5 * ss(-0.2, 0.9, up))),
                 (GEM, gem), (METAL, metal), (SKULL, skull), (LEAF, leaf), (ACORN, acorn), (FEATHER, feather), (CORD, cord), (RING, ringc), (PUPIL, rgb(10, 8, 10)), (BEAD, mix(P['band'], P['stud'], 0.6) if 'stud' in P else W)): col = np.where((pid == k)[..., None], c * np.ones_like(col), col)
    bright = (pid == EYE) | (pid == GEM) | (pid == SHINE); lit = (0.42 + 0.58 * np.clip(ao, 0, 1)) * (0.93 + 0.12 * up); grey = (col @ A(0.3, 0.59, 0.11))[..., None]; col = np.where(bright[..., None], col, (grey + (col - grey) * 0.72) * 0.92)   # (the game's own light brings the colour up again)
    return np.clip(col * np.where(bright[..., None], 1.0, lit), 0, 1)
name = lambda k: f'{OUT}/{FORM}-{k}.png'
for k, P in COATS.items(): K.save_tex(paint(P), name(k), 768)
FIRST = next(iter(COATS)); glow = [EYE, GEM, SHINE] if ELF else [GEM, SHINE]
K.materials(FORM, parts, name(FIRST), {'': ([i for i in range(1, 25) if i not in glow], 0, None), '_glow': (glow, 0.55, None)}); K.strip_attrs(parts); fell(parts[1], skin, 0.55)
o = K.join(parts, FORM); print('TOTAL', K.tris(o)); K.export([o], FORM)
