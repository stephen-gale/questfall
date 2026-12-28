# The magnataur, Northrend's mammoth-centaur, on the centaur's finished rig and clips (centaur.py: KayKit's Barbarian
# above, four legs solved by IK below): an ogre's broad bare torso standing out of a short, shaggy, stone-footed body,
# two great tusks curling from the jaw, a pale mane down the back, iron-spiked bracers, a hide loincloth and a maul.
#   python scripts/blender/magnataur.py <dir with centaur.blend> <out dir> magnataur|gormok|gortok
# (gortok: Gortok Palehoof, grey all over and shaggier, small tusks, a thick mantle, spiked guards banded in red on both arms, his fists for weapons)
# writes <out>/<form>.glb, .blend and _texture.png. (Brief: mobs/magnataur/reference-brief.md, models branch.)
import bpy, math, sys, os
from mathutils import Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import elemkit as K, northkit as N
from elemkit import V, Part, EYE, rgb, mix, ss
from northkit import R, bh, bt, ring, tufts, line
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
FORM = args[2] if len(args) > 2 else 'magnataur'; GOR = FORM == 'gormok'; PALE = FORM == 'gortok'      # (Gormok the Impaler: tawny, grey-maned, his tusks curling down and forward, spiked guards on his arms, a jagged spear)
rig = K.reopen(f'{args[0]}/centaur.blend', os.path.abspath(args[1]), 'Magnataur_Rig', 'Centaur_Rig')
K.POS, K.AO_DIST = 0.18, 0.3
SKIN, LEG, HAIR, IVORY, IRON, HIDE, WOOD, STONE, NAIL, HEAD, TRIM, MOUTH = 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13
B = K.blob
def shape(eb):       # the legs set wider, the arms out and longer, the whole man raised a little and brought forward
    for b in eb:
        n = b.name; s = 1 if n.endswith('.l') or '_fl' in n or '_hl' in n else -1
        if n.startswith('leg_'):
            for p in (b.head, b.tail): p.x += 0.13 * s
        elif n.startswith(('upperarm', 'lowerarm', 'wrist', 'hand', 'elbowIK')):
            for p in (b.head, b.tail): p.x = s * 0.4 + (p.x - s * 0.21) * 1.42; p.z += 0.1
        elif n in ('chest', 'head'):
            b.head.z += 0.1; b.tail.z += 0.1
        elif n == 'spine': b.tail.z += 0.1
N.edit(shape)
CH, SP, HP, HD = bh('chest'), bh('spine'), bh('hips'), bh('head')
# ---- The body ----
mb, mbo = K.family('body', 0.028)
for y, z, r, sx, sy, sz in ((-0.02, 1.02, 0.36, 1.05, 0.9, 1.05), (0.35, 1.05, 0.37, 1.05, 1.1, 0.95), (0.75, 1.08, 0.38, 1.05, 1.0, 0.95), (1.05, 1.08, 0.36, 1.08, 0.9, 1.0), (0.5, 0.88, 0.33, 1.05, 1.7, 0.75)): B(mb, V((0, y, z)), r, sx, sy, sz)
B(mb, V((0, -0.02, 1.42)), 0.33, 1.1, 0.92, 0.95); B(mb, V((0, -0.06, 1.62)), 0.34, 1.15, 0.95, 0.9)   # the belly
B(mb, V((0, 0.05, 1.98)), 0.33, 1.25, 0.9, 1.0); B(mb, V((0, 0.12, 2.18)), 0.26, 1.3, 1.0, 0.8)           # the back and its hump
for s in (1, -1):
    x = 'l' if s > 0 else 'r'
    B(mb, V((0.17 * s, -0.17, 1.93)), 0.2, 1.15, 0.75, 0.85); B(mb, V((0.27 * s, 0.03, 1.8)), 0.18, 0.8, 1, 1.3)
    ua, ue, la, le, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}')
    B(mb, ua + V((0.0, 0, 0.0)), 0.215); K.tube(mb, ua, ue, 0.155, 0.13, 5); B(mb, ua.lerp(ue, 0.6) + V((0, -0.05, 0.02)), 0.14, 1.3, 0.9, 1); B(mb, ua.lerp(ue, 0.6) + V((0, 0.06, 0)), 0.13, 1.3, 0.9, 1)
    K.tube(mb, la, le, 0.14, 0.12, 5); B(mb, la.lerp(le, 0.35) + V((0, 0, 0.02)), 0.16, 1.3, 1, 0.95)
    B(mb, ha.lerp(he, 0.55), 0.145, 1.1, 1.1, 0.95, stiff=3)
    for dy in (-0.12, -0.04, 0.04, 0.12): B(mb, he + V((0.03 * s, dy, 0.02)), 0.055); B(mb, he + V((0.05 * s, dy, -0.07)), 0.05)
    B(mb, ha.lerp(he, 0.45) + V((0.03 * s, -0.16, -0.05)), 0.06, 1.3, 1, 1)
    B(mb, V((0.3 * s, -0.08, 0.98)), 0.235, 0.85, 1, 1.2); B(mb, V((0.31 * s, 1.1, 1.0)), 0.25, 0.85, 1.05, 1.15)
# (a mountain of a man: a barrel of a chest running out into his shoulders, a heavy belly)
B(mb, V((0, 0.0, 2.02)), 0.42, 1.45, 0.95, 0.85); B(mb, V((0, -0.1, 1.62)), 0.44, 1.2, 1.0, 1.0); B(mb, V((0, 0.02, 2.3)), 0.24, 1.3, 1.1, 0.9)
for s in (1, -1): B(mb, V((0.27 * s, 0.03, 2.2)), 0.25, 1.3, 1.0, 0.85); B(mb, V((0.42 * s, 0.03, 2.1)), 0.24, 1.0, 1.05, 1.1); B(mb, V((0.38 * s, 0.06, 1.85)), 0.22, 0.8, 1.0, 1.4)
body = K.to_mesh(mbo, 'body', voxel=0.02, ratio=0.075, smooth_it=4)
arms = [f'{n}.{x}' for n in ('upperarm', 'lowerarm', 'hand') for x in 'lr']
K.soft_weights(body, ['barrel', 'hips', 'spine', 'chest', 'head'] + arms, t0={'upperarm.l': 0.25, 'upperarm.r': 0.25}, bias={'head': 2.0})
g = {n: body.vertex_groups[n] for n in ['barrel', 'hips', 'spine', 'chest', 'head'] + arms}      # (the barrel below, the man above, eased between)
for v in body.data.vertices:
    k = float(ss(1.18, 1.5, v.co.z)) if v.co.y < 0.45 else float(ss(1.35, 1.8, v.co.z))
    if k < 1:
        for n, vg in g.items():
            try: w = vg.weight(v.index)
            except RuntimeError: w = 0
            vg.add([v.index], w * k + (1 - k if n == 'barrel' else 0), 'REPLACE')
legs = []
for q in ('fl', 'fr', 'hl', 'hr'):
    J = [bh(f'leg_{q}_0')] + [bt(f'leg_{q}_{i}') for i in range(3)]; hind = q[0] == 'h'
    lm, lo = K.family(f'leg_{q}', 0.024)
    K.tube(lm, J[0] + V((0, 0, 0.05)), J[1], 0.215 if hind else 0.2, 0.155, 6); K.tube(lm, J[1], J[2], 0.15, 0.14, 4); B(lm, V((J[3].x, J[2].y - 0.02, 0.09)), 0.175, 1, 1.12, 0.62)
    leg = K.to_mesh(lo, f'leg_{q}', voxel=0.02, ratio=0.11, smooth_it=3)
    for a in leg.data.attributes['pid'].data: a.value = LEG
    K.soft_weights(leg, ['barrel'] + [f'leg_{q}_{i}' for i in range(3)], t0={f'leg_{q}_0': 0.12}); legs.append((q, J, leg))
btree = K.surface([body]); wtree = K.surface([body] + [l for _, _, l in legs])
hair, bits = Part('hair'), Part('bits')
for q, J, leg in legs:
    lt = K.surface([leg]); s = 1 if J[0].x > 0 else -1
    for i, t, n, L, w, o in ((0, 0.35, 11, 0.27, 0.075, 0.28), (0, 0.8, 11, 0.27, 0.075, 0.34), (1, 0.45, 12, 0.3, 0.08, 0.4), (2, 0.0, 12, 0.19, 0.075, 0.45)):      # shag in three tiers down each leg
        c, d, r = N.around(lt, f'leg_{q}_{i}', t); tufts(hair, c, V((0, 0, -1)), r - 0.035, n, L, w, LEG, f'leg_{q}_{i}', out=o)
    for k in (-1, 0, 1): K.ellipsoid(bits, V((J[3].x + 0.075 * k, J[2].y - 0.19 + 0.02 * abs(k), 0.05)), (0.04, 0.035, 0.05), NAIL, f'leg_{q}_2', seg=8, rings=5, g=0.7)
for row, (z, y0, y1) in enumerate(((0.83, 0.1, 1.15), (1.0, 0.25, 1.35))):        # a skirt of shag along the flanks and over the rump
    for s in (1, -1):
        for k in range(8):
            y = y0 + (y1 - y0) * k / 7; loc, n = K.hit(btree, V((s * 1.2, y, z)), V((-s, 0, 0)))
            if loc: K.tongue(hair, loc - V((0.03 * s, 0, 0)), V((0.28 * s, 0.12, -1)), 0.24 + 0.05 * R.random(), 0.08, LEG, 'barrel', bend=V((0, 0, -1)), bendk=0.6, sides=6, rings=5, flat=0.5, profile=lambda t: 1 - t ** 1.7)
for k in range(7):
    a = (k - 3) * 0.4; loc, n = K.hit(btree, V((math.sin(a) * 1.0, 1.0 + math.cos(a), 1.05)), V((-math.sin(a), -math.cos(a), 0)))
    if loc: K.tongue(hair, loc - n * 0.03, n * 0.3 + V((0, 0, -1)), 0.3, 0.085, LEG, 'barrel', bend=V((0, 0, -1)), bendk=0.6, sides=6, rings=5, flat=0.5, profile=lambda t: 1 - t ** 1.7)
t0, t1 = bh('tail_0'), bt('tail_1')
tufts(hair, t0 + V((0, 0.0, -0.05)), V((0, 0.6, -1)), 0.03, 7, 0.42, 0.06, HAIR, 'tail_0', out=0.2)

# ---- The head: small-eyed, broad-jawed, set low and forward ----
HC = HD + V((0, -0.17, 0.12)); hp = lambda x, y, z: HC + V((x, y, z)); hm, ho = K.family('head', 0.016); hb = lambda x, y, z, r, *a, **k: B(hm, hp(x, y, z), r, *a, **k)
hb(0, 0.05, 0.06, 0.185, 0.95, 1.15, 0.95); hb(0, -0.05, -0.08, 0.17, 1.15, 1.0, 0.85); hb(0, -0.12, -0.15, 0.1, 1.25, 0.9, 0.7); hb(0, 0.15, -0.08, 0.17, 1.1, 1, 1)
for s in (1, -1):
    hb(0.08 * s, -0.14, 0.065, 0.055, 1.5, 0.9, 0.65, rot=Quaternion(V((0, 1, 0)), 0.25 * s)); hb(0.08 * s, -0.19, 0.01, 0.038, 1.1, 0.9, 0.8, neg=True, stiff=3); hb(0.15 * s, -0.09, -0.085, 0.085, 0.95, 1, 0.9); hb(0.035 * s, -0.215, -0.05, 0.028)
hb(0, -0.2, -0.005, 0.034, 1, 1, 1.5); hb(0, -0.22, -0.045, 0.042, 1.1, 0.9, 0.9)
head = K.to_mesh(ho, 'head', voxel=0.013, ratio=0.13, smooth_it=3)
for a in head.data.attributes['pid'].data: a.value = HEAD
K.rigid(head, 'head'); htree = K.surface([head])
for s in (1, -1):
    loc, _ = K.hit(htree, hp(0.08 * s, -2, 0.008), V((0, 1, 0))); K.ellipsoid(bits, loc, (0.028, 0.016, 0.018), EYE, 'head', seg=8, rings=6, g=1)
    # the tusks: thick, down over the chest, the points curling out and up past the shoulders
    K.tongue(bits, hp(0.13 * s, -0.12, -0.12), V((0.3 * s, -0.42, -1)), 1.1, 0.12, IVORY, 'head', bend=V((0.85 * s, -0.35, 0.8)), bendk=1.35, sides=9, rings=15, profile=lambda t: (1 - t ** 2.4) * 0.97 + 0.03)
    GOR and ring(bits, hp(0.13 * s, -0.12, -0.11) + V((0.3 * s, -0.42, -1)).normalized() * 0.13, V((0.3 * s, -0.42, -1)), 0.09, 0.05, 0.026, IRON, 'head', sides=10)
    K.tongue(bits, hp(0.17 * s, 0.05, 0.05), V((1.0 * s, 0.25, 0.1)), 0.2, 0.06, HEAD, 'head', bend=V((0, 0.3, -0.4)), bendk=0.6, sides=7, rings=5, flat=0.4)
for k in range(5): u = (k - 2) / 2; K.tongue(bits, hp(0.09 * u, -0.215 + 0.03 * abs(u), -0.135), V((0, -0.2, 1 if k % 2 else -1)), 0.05, 0.015, IVORY, 'head', sides=5, rings=4)
def lock(p, d, L, w, bone, pid=HAIR, bend=V((0, 0, -1)), k=1.4): K.tongue(hair, p, d, L, w, pid, bone, bend=bend, bendk=k, sides=6, rings=6, flat=0.6, profile=lambda t: (1 - t ** 2.2) * (0.9 + 0.2 * math.sin(t * 9)))
for i in range(9): u = (i - 4) / 4; lock(hp(0.13 * u, -0.13 + 0.06 * abs(u), -0.185), V((0.35 * u, -0.45, -1)), 0.4 * (1 - 0.4 * abs(u)), 0.05, 'head', bend=V((0, 0.4, -1)), k=0.8)     # beard
for j, z in enumerate((0.2, 0.12, 0.02)):        # a mane from the brow down the back
    for i in range(7): u = (i - 3) / 3; lock(hp(0.15 * u, 0.05 + 0.06 * j, z), V((0.7 * u, 0.9, 0.55 - 0.25 * j)), 0.46 - 0.08 * abs(u), 0.065, 'head', k=1.7)
for j in range(4):
    for i in range(6):
        u = (i - 2.5) / 2.5; z = 2.26 - 0.17 * j; loc, n = K.hit(btree, V((0.32 * u * (1 - 0.1 * j), 2, z)), V((0, -1, 0)))
        if loc: lock(loc - n * 0.03, V((0.3 * u, 0.6, -0.7)), 0.36, 0.08, 'chest', k=0.8)
for j, z in enumerate((2.2, 2.1, 2.0, 1.9, 1.8)):        # the mantle of fur over chest and collar, running to a point
    n_ = 9 - 2 * j
    for i in range(n_):
        u = (i - (n_ - 1) / 2) / 4; loc, n = K.hit(btree, V((0.36 * u, -2, z)), V((0, 1, 0)))
        if loc: lock(loc - n * 0.05, V((0.3 * u, -0.12, -1)) + n * 0.1, 0.24, 0.085, 'chest', pid=LEG, k=0.5)
for s in (1, -1):
    x = 'l' if s > 0 else 'r'; ua = bh(f'upperarm.{x}'); tufts(hair, ua + V((0.02 * s, 0.03, 0.09)), V((0.75 * s, 0.1, -0.5)), 0.17, 12, 0.24, 0.08, LEG, f'upperarm.{x}', out=0.6)
    c, d, r = N.around(btree, f'upperarm.{x}', 0.1); tufts(hair, c, d, r - 0.04, 13, 0.3, 0.085, LEG, f'upperarm.{x}', out=0.2)
if True:      # a mantle of long shag from the neck out over both shoulders; great guards on his forearms, banded, spiked all round
    for s in (1, -1):
        x = 'l' if s > 0 else 'r'
        for j in range(6):
            for i in range(9 if j < 4 else 7):
                a = -1.5 + 3.0 * i / 8; K.tongue(hair, V(((0.12 + 0.15 * j) * s, 0.05 + 0.24 * math.sin(a), 2.5 - 0.055 * j)), V((s * (0.7 + 0.15 * j), 0.75 * math.sin(a), -0.45)), 0.5, 0.12, LEG, 'chest' if j < 2 else f'chest+upperarm.{x}' if j < 4 else f'upperarm.{x}', bend=V((0.1 * s, 0, -1)), bendk=1.0, sides=6, rings=6, flat=0.5, profile=lambda t: 1 - t ** 1.9)
        la, le = bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'); c, d, r = N.around(btree, f'lowerarm.{x}', 0.6); u, w = K.frame(d); ring(bits, c, d, r + 0.015, 0.4, 0.05, STONE, f'lowerarm.{x}', bulge=0.02)
        for t, h, pid in ((0.18, 0.06, TRIM), (0.42, 0.055, TRIM), (0.78, 0.055, TRIM), (1.0, 0.06, TRIM)): ring(bits, la.lerp(le, t), d, r + 0.045, h, 0.05, pid, f'lowerarm.{x}')
        for t in (0.25, 0.6, 0.95):
            for k in range(7): a = math.tau * (k + 0.5 * (t == 0.6)) / 7; q = u * math.cos(a) + w * math.sin(a); K.tongue(bits, la.lerp(le, t) + q * (r + 0.05), q - d * 0.35, 0.26, 0.06, IRON, f'lowerarm.{x}', sides=6, rings=4, profile=lambda t: 1 - t)
# The belt, where man meets beast, a carved boss, and the long loincloth down the chest of the beast
WZ = 1.33; N.girdle(bits, btree, WZ, -0.012, 0.12, 0.045, HIDE, 'hips'); f = K.hit(btree, V((0, -2, WZ)), V((0, 1, 0)))[0]
K.ellipsoid(bits, f + V((0, -0.05, 0)), (0.11, 0.045, 0.1), TRIM, 'hips', seg=12, rings=7, g=0.9)
for s in (1, -1): K.tongue(bits, f + V((0.07 * s, -0.06, 0.03)), V((s, -0.3, 0.3)), 0.2, 0.035, IVORY, 'hips', bend=V((0, 0, 1)), bendk=1.4, sides=6, rings=6)
pts = []
for i in range(6): z = WZ - 0.03 - 0.17 * i; loc, _ = K.hit(btree, V((0, -2, z)), V((0, 1, 0))); y = (loc.y if loc else pts[-1][1]) - 0.045; pts.append((0, min(y, pts[-1][1] + 0.05) if pts else y, z))
N.panel(bits, pts, 0.17, 0.02, HIDE, ['hips', 'hips', 'barrel', 'barrel', 'barrel', 'barrel'], taper=0.25); N.panel(bits, [(p[0], p[1] - 0.028, p[2]) for p in pts[:5]], 0.09, 0.015, TRIM, ['hips', 'hips', 'barrel', 'barrel', 'barrel'], taper=0.35)
# The maul: a boulder bound to a tree
had = (len(bits.verts), len(bits.faces))
hl = N.slot('r'); N.haft(bits, hl, -0.55, 1.0, 0.045, WOOD, 'hand.r', r1=0.06, wob=0.008); c = hl(0, 1.06, 0); up = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); sd = (hl(1, 0, 0) - hl(0, 0, 0)).normalized()
rot = V((0, 0, 1)).rotation_difference(sd)
if GOR:      # his is a jagged iron head, all spikes, one long point up through it
    K.ellipsoid(bits, c, (0.16, 0.16, 0.24), IRON, 'hand.r', rot=rot, seg=7, rings=5, g=0.4, lump=0.2, seed=2)
    for k, (a, e, L) in enumerate(((0, 1, 0.75), (0.5, 0.75, 0.42), (-0.5, 0.75, 0.42), (1, 0.35, 0.46), (-1, 0.35, 0.46), (1, -0.3, 0.4), (-1, -0.3, 0.4), (0.6, -0.9, 0.3), (-0.6, -0.9, 0.3))): K.tongue(bits, c + sd * a * 0.12 + up * e * 0.08, sd * a + up * e, L, 0.09, IRON, 'hand.r', sides=5, rings=4, flat=0.5, profile=lambda t: (1 - t) * (1.15 if int(t * 8) % 2 else 0.85))
else: K.ellipsoid(bits, c, (0.19, 0.19, 0.31), STONE, 'hand.r', rot=rot, seg=9, rings=6, g=0.5, lump=0.1, seed=4)
for dx in (-0.13, 0.13): ring(bits, c + sd * dx, sd, 0.165, 0.05, 0.035, IRON, 'hand.r', sides=10)
for s in (1, -1):
    for k in range(5): a = math.tau * k / 5; u, w = K.frame(sd); q = u * math.cos(a) + w * math.sin(a); K.tongue(bits, c + sd * s * 0.23 + q * 0.09, sd * s + q * 0.5, 0.17, 0.035, IRON, 'hand.r', sides=5, rings=4, profile=lambda t: 1 - t)

if PALE:      # (he fights with his fists)
    for a in ('verts', 'pid', 'g', 'bone'): setattr(bits, a, getattr(bits, a)[:had[0]])
    bits.faces = bits.faces[:had[1]]
parts = [body, head] + [l for _, _, l in legs] + [hair.build(), bits.build()]
def paint(b):
    n = b.noise(4.0); fine = b.noise(14.0, 2, 5)
    skin = b.hide(rgb(18, 50, 66), rgb(54, 118, 122), rgb(132, 186, 182)); skin = mix(skin, rgb(40, 62, 104), ss(1.75, 1.45, b.z) * 0.6)      # teal, bluer down his belly
    z, x, y, ax = b.z, b.x, b.y, b.ax; fr = ss(0.1, 0.4, b.front)
    for c0, w in ((1.83, 0.018), (1.7, 0.014), (1.57, 0.014)): skin = mix(skin, rgb(84, 66, 66), line(z - c0 - 0.25 * ax * (1 if c0 > 1.8 else -0.3), w) * fr * ss(0.3, 0.22, ax) * (0.6 if c0 > 1.8 else 0.3))
    skin = mix(skin, rgb(84, 66, 66), line(ax, 0.012) * fr * ss(1.5, 1.6, z) * ss(2.05, 1.98, z) * 0.6)
    if GOR: skin = b.hide(rgb(66, 34, 20), rgb(150, 88, 52), rgb(204, 146, 98)); skin = mix(skin, rgb(74, 78, 88), ss(0.2, -0.3, -b.nrm[..., 1:2]) * 0.75)
    if PALE: skin = b.hide(rgb(40, 44, 54), rgb(98, 104, 118), rgb(158, 164, 178)); skin = mix(skin, rgb(74, 82, 100), ss(0.55, 0.75, b.noise(3.0, 3, 9)) * 0.6)
    war = 0 * line(np.mod(z * 1.0 + 0.6 * ax, 0.11) - 0.055, 0.016) * ss(0.16, 0.2, ax) * ss(0.36, 0.3, ax) * ss(1.82, 1.86, z) * ss(2.08, 2.02, z) * fr; skin = mix(skin, rgb(130, 44, 40), war * 0.8)
    fur = mix(b.fur(rgb(30, 44, 58), rgb(78, 98, 116), rgb(150, 168, 178), 13.0, squash=(1, 1, 0.12)), b.fur(rgb(96, 100, 104), rgb(166, 170, 170), rgb(228, 230, 226), 13.0, squash=(1, 1, 0.12)), ss(0.7, 1.5, z))
    if GOR: fur = mix(b.fur(rgb(40, 26, 18), rgb(98, 62, 38), rgb(158, 108, 72), 13.0, squash=(1, 1, 0.12)), b.fur(rgb(26, 28, 32), rgb(60, 62, 66), rgb(116, 118, 120), 13.0, squash=(1, 1, 0.12)), ss(1.35, 1.6, z))
    if PALE: fur = b.fur(rgb(30, 34, 42), rgb(78, 84, 96), rgb(146, 152, 164), 13.0, squash=(1, 1, 0.12))
    base = mix(fur, skin * b.occ, ss(1.3, 1.42, z + 0.05 * (n - 0.5) - 0.35 * ss(0.05, 0.4, y)))
    base = mix(base, fur, ss(0.02, -0.03, 0.9 * ax - (z - 1.72) + 0.06 * (n - 0.5)) * (z > 1.5))
    leg = mix(fur, rgb(46, 48, 62) * b.occ, ss(0.16, 0.1, z) * (b.g * 0 + 1))
    hz, hy = z - HC.z, y - HC.y; face = ss(0.05, -0.05, hy); hd = mix(skin, rgb(166, 172, 184) if PALE else rgb(196, 150, 128) if GOR else rgb(120, 190, 200), face * 0.35) * b.occ
    hd = mix(hd, rgb(38, 30, 38), np.exp(-(((ax - 0.08) / 0.05) ** 2 + ((hz - 0.01) / 0.028) ** 2)) * face * 0.85); hd = mix(hd, rgb(60, 24, 26), np.exp(-((ax / 0.12) ** 4 + ((hz + 0.128) / 0.018) ** 2)) * ss(-0.1, -0.15, hy) * 0.9)
    hair = b.fur(rgb(94, 104, 112), rgb(170, 182, 184), rgb(234, 238, 234), 12.0)
    if GOR: hair = b.fur(rgb(48, 50, 58), rgb(106, 108, 116), rgb(176, 178, 184), 12.0)
    if PALE: hair = b.fur(rgb(50, 54, 62), rgb(112, 118, 128), rgb(184, 188, 198), 12.0)
    ivory = b.horn(*((rgb(60, 60, 34), rgb(136, 132, 84), rgb(200, 194, 144), 46.0) if GOR else (rgb(44, 46, 58), rgb(104, 104, 114), rgb(176, 172, 172), 46.0))); iron = b.metal(rgb(40, 40, 48), rgb(140, 142, 152)); hide = b.hide(rgb(48, 26, 22), rgb(116, 62, 44), rgb(160, 96, 66), 8.0)
    trim = b.metal(rgb(112, 74, 30), rgb(232, 180, 84))
    if PALE: hide = b.hide(rgb(34, 14, 14), rgb(88, 34, 32), rgb(136, 72, 62), 8.0); trim = b.metal(rgb(84, 34, 14), rgb(206, 92, 34))
    wood = mix(rgb(58, 40, 28), rgb(120, 86, 56), b.strands(10.0, 4)) * b.occ
    stone = b.hide(rgb(56, 62, 76), rgb(120, 130, 146), rgb(180, 192, 204), 7.0); stone = mix(stone, rgb(60, 66, 80), ss(0.52, 0.5, np.abs(fine - 0.5) + 0.47) * 0.6)
    return b.layer(base, ((LEG, leg), (HEAD, hd), (HAIR, hair), (IVORY, ivory), (IRON, iron), (HIDE, hide), (TRIM, trim), (WOOD, wood), (STONE, stone), (NAIL, b.horn(rgb(60, 44, 80), rgb(140, 118, 168), rgb(200, 186, 220)) if GOR else b.horn(rgb(40, 40, 50), rgb(120, 122, 136), rgb(176, 178, 190))), (EYE, rgb(255, 196, 70) * np.ones_like(base))))
def tall(p):         # long in the leg and the trunk, his small head up between the shoulders
    z = p.z; p.z += 0.46 * min(1, z / 0.95) + 0.2 * min(1, max(0, (z - 1.4) / 0.5)); return p
N.finish(FORM, parts, paint, glow=[EYE], strength=0.5, warp=lambda ps: (N.grow(ps, 'head', HD, (0.85, 0.85, 0.88) if GOR else (0.8, 0.8, 0.84), (0, 0.02, 0.15)), N.reshape(ps, tall)))
