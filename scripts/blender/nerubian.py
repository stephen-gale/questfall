# The nerubian, the spider-folk under Northrend, on our crypt fiend's finished rig and clips (cryptfiend.py: Quaternius's
# spider, its front legs already arms): a heavy plated abdomen, six long thin jointed legs arching high over it, an
# upright armoured torso, two small clawed arms, and a small crested head with mandibles and four burning eyes.
#   python scripts/blender/nerubian.py <dir with cryptfiend.glb> <out dir> nerubian
# writes <out>/nerubian.glb, .blend and _texture.png. (Brief: mobs/nerubian/reference-brief.md, models branch.)
import bpy, math, sys, os
import numpy as np
from mathutils import Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K, northkit as N
from elemkit import V, Part, EYE, rgb, mix, ss
from northkit import R, bh, line
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
FORM = 'nerubian'
rig = K.adopt(f'{args[0]}/cryptfiend.glb', os.path.abspath(args[1]), 'Nerubian_Rig', 'cryptfiend_rig')      # (the .glb: the .blend kept no Hit)
for a in bpy.data.actions: a.name = a.name.replace('Cryptfiend', 'Nerubian')
K.POS, K.AO_DIST = 0.13, 0.35
ABD, SHELL, LEGC, SPIKE, SKIN, GOLD, HEAD, FANG, CLOTH = 1, 2, 3, 4, 6, 7, 8, 9, 10
B = K.blob
# ---- The abdomen: a great egg slung behind, plated ----
am, ao = K.family('abdomen', 0.04)
for y, z, r in ((0.55, 1.0, 0.5), (1.0, 1.12, 0.66), (1.5, 1.15, 0.62), (1.95, 1.0, 0.42)): B(am, V((0, y, z)), r, 1.05, 1, 0.92)
abd = K.to_mesh(ao, 'abdomen', voxel=0.035, ratio=0.12, smooth_it=4); K.rigid(abd, 'Abdomen')
# ---- The trunk rising out of it ----
C = [V((0, 0.3, 0.95)), V((0, -0.05, 1.05)), V((0, -0.32, 1.35)), V((0, -0.42, 1.75)), V((0, -0.45, 2.1)), V((0, -0.52, 2.35))]
tm, to = K.family('trunk', 0.035)
for p, r, sx in zip(C, (0.4, 0.4, 0.3, 0.26, 0.31, 0.2), (1.05, 1.1, 1.0, 1.05, 1.3, 1.0)): B(tm, p, r, sx, 0.95, 1.0)
for a, b in zip(C, C[1:]): B(tm, a.lerp(b, 0.5), 0.27, 1.05, 0.95, 1.0)
for s in (1, -1): B(tm, V((0.36 * s, -0.5, 2.3)), 0.19, 1.15, 1, 0.9)
trunk = K.to_mesh(to, 'trunk', voxel=0.028, ratio=0.12, smooth_it=4)
for a in trunk.data.attributes['pid'].data: a.value = SKIN
K.rigid(trunk, 'Body')
btree, atree = K.surface([trunk]), K.surface([abd])
bits, limbs = Part('bits'), Part('limbs')
# ---- Plates: over the abdomen's back, down the torso's front and back ----
def plate(part, c, n, up, w, h, th, pid, bone, tip=0.0, seg=8, rows=5, curve=0.5):
    """A curved shield of chitin, its lower edge drawn to a point."""
    n = n.normalized(); up = (up - n * up.dot(n)).normalized(); x = up.cross(n).normalized(); vs, fs, gs = [], [], []
    for side in (0, 1):
        for j in range(rows):
            t = j / (rows - 1)
            for i in range(seg + 1):
                u = i / seg * 2 - 1; W = w * (math.sin(math.pi * (0.25 + 0.55 * t)) ** 0.6); y = h * (0.5 - t) - tip * (1 - abs(u)) * t * t
                vs.append(c + x * (u * W) + up * y - n * (curve * w * u * u + 0.10 * h * (1 - t) ** 2 + side * th)); gs.append(t)
    m = rows * (seg + 1)
    for side in (0, 1):
        for j in range(rows - 1):
            for i in range(seg): a = side * m + j * (seg + 1) + i; fs.append((a, a + 1, a + seg + 2, a + seg + 1))
    edge = [i for i in range(seg + 1)] + [(j + 1) * (seg + 1) - 1 for j in range(1, rows)] + [(rows - 1) * (seg + 1) + i for i in range(seg - 1, -1, -1)] + [j * (seg + 1) for j in range(rows - 2, 0, -1)]
    for a, b in zip(edge, edge[1:] + edge[:1]): fs.append((a, b, b + m, a + m))
    part.add(vs, fs, pid, gs, bone)
for i, (y, w) in enumerate(((0.72, 0.5), (1.12, 0.62), (1.55, 0.58), (1.95, 0.42))):
    loc, n = K.hit(atree, V((0, y, 4)), V((0, 0, -1)))
    if loc: n = V((0, n.y, abs(n.z))); plate(bits, loc + n * 0.05, n, V((0, -1, 0.0)), w, 0.62, 0.05, SHELL, 'Abdomen', tip=0.16, curve=0.42)
    if loc and i: K.tongue(bits, loc + V((0, 0.12, 0.02)), V((0, 0.7, 1)), 0.3 - 0.04 * i, 0.07, SPIKE, 'Abdomen', bend=V((0, 1, 0)), bendk=0.7, sides=6, rings=5)
for i, z in enumerate((2.2, 1.95, 1.72, 1.5, 1.3)):
    loc, n = K.hit(btree, V((0, -3, z)), V((0, 1, 0)))
    if loc: plate(bits, loc + V((0, -0.02, 0)), V((0, -1, 0.12)), V((0, 0, 1)), 0.27 - 0.022 * i, 0.27, 0.04, SHELL if i else GOLD, 'Body', tip=0.07, curve=0.5)
for i, z in enumerate((2.25, 1.95, 1.65)):
    loc, n = K.hit(btree, V((0, 3, z)), V((0, -1, 0)))
    if loc: plate(bits, loc + V((0, 0.03, 0)), V((0, 1, 0.3)), V((0, 0, 1)), 0.36 - 0.04 * i, 0.36, 0.045, SHELL, 'Body', tip=0.1, curve=0.45); K.tongue(bits, loc + V((0, 0.03, 0)), V((0, 1, 0.5)), 0.24, 0.05, SPIKE, 'Body', bend=V((0, 0, 1)), bendk=0.7, sides=6, rings=5)
# ---- The legs: each three thin tapering spans, the first arching well above the back ----
def span(a, b, r0, r1, bone, bow=0.0, pid=LEGC, swell=0.35):
    d = b - a; L = d.length; mid = V((0, 0, 1)) * bow; n = 7; sides = 7; vs, fs, gs = [], [], []; u, w = K.frame(d)
    for j in range(n):
        t = j / (n - 1); p = a.lerp(b, t) + mid * math.sin(t * math.pi); r = (r0 + (r1 - r0) * t) * (1 + swell * math.sin(math.pi * min(1, t * 1.6)) * (t < 0.62))
        for k in range(sides): q = math.tau * k / sides; vs.append(p + u * math.cos(q) * r + w * math.sin(q) * r); gs.append(t)
    for j in range(n - 1):
        for k in range(sides): fs.append((j * sides + k, j * sides + (k + 1) % sides, (j + 1) * sides + (k + 1) % sides, (j + 1) * sides + k))
    fs += [tuple(range(sides))[::-1], tuple(range((n - 1) * sides, n * sides))]; limbs.add(vs, fs, pid, gs, bone)
FOOT = {'MidFront': 'MidFrontFoot', 'MidBack': 'MidBackFoot', 'Back': 'BackFoot'}
for sd, s in (('L', 1), ('R', -1)):
    for q, lift in (('MidFront', 0.55), ('MidBack', 0.72), ('Back', 0.72)):
        a, b, c, d = bh(f'{q}Leg.{sd}'), bh(f'{q}Leg2.{sd}'), bh(f'{q}Leg3.{sd}'), bh(f'{FOOT[q]}.{sd}'); up = V((0, 0, lift)); a = a + V((0, 0, 0.35)); b = b + up; c = c + up * 0.45
        span(a, b, 0.15, 0.085, f'{q}Leg.{sd}'); span(b, c, 0.1, 0.06, f'{q}Leg2.{sd}'); span(c, d, 0.08, 0.018, f'{q}Leg3.{sd}', bow=0.04)
        K.ellipsoid(limbs, b, (0.1, 0.1, 0.1), LEGC, f'{q}Leg2.{sd}', seg=8, rings=6, g=0.9); K.ellipsoid(limbs, c, (0.075, 0.075, 0.075), LEGC, f'{q}Leg3.{sd}', seg=8, rings=6, g=0.9)
        o = V((b.x - a.x, b.y - a.y, 0)).normalized()
        K.tongue(bits, b + V((0, 0, 0.04)), o * 0.6 + V((0, 0, 1)), 0.26, 0.055, SPIKE, f'{q}Leg2.{sd}', bend=o, bendk=0.5, sides=6, rings=5)
        plate(bits, a.lerp(b, 0.55) + V((0, 0, 0.12)), V((0, 0, 1)) + o * 0.2, (b - a), 0.15, 0.5, 0.03, SHELL, f'{q}Leg.{sd}', tip=0.1, curve=0.7, seg=6, rows=4)
        plate(bits, b.lerp(c, 0.42) + o * 0.04 + V((0, 0, 0.08)), V((0, 0, 1)) + o, (c - b), 0.11, 0.4, 0.025, SHELL, f'{q}Leg2.{sd}', tip=0.08, curve=0.7, seg=6, rows=4)
    # The arms, small, bent at the chest, three claws each; a spiked plate over each shoulder
    a, b, c = bh(f'FrontLeg.{sd}'), bh(f'FrontLeg2.{sd}'), bh(f'FrontLeg3.{sd}'); a = V((0.44 * s, -0.52, 2.32))
    span(a, b, 0.1, 0.07, f'FrontLeg.{sd}', pid=SKIN); span(b, c, 0.085, 0.055, f'FrontLeg2.{sd}', pid=SKIN); K.ellipsoid(limbs, b, (0.085, 0.085, 0.085), LEGC, f'FrontLeg2.{sd}', seg=8, rings=6, g=0.9)
    N.ring(bits, b.lerp(c, 0.62), c - b, 0.045, 0.3, 0.045, GOLD, f'FrontLeg2.{sd}', sides=9, bulge=0.015)
    d = (c - b).normalized(); K.ellipsoid(limbs, c + d * 0.05, (0.085, 0.1, 0.07), SKIN, f'FrontLeg3.{sd}', seg=8, rings=6, g=0.5)
    for k in (-1, 0, 1): K.tongue(bits, c + d * 0.09 + V((0.05 * k, 0, 0)), d + V((0.3 * k, 0, 0.15)), 0.26, 0.032, SPIKE, f'FrontLeg3.{sd}', bend=V((0, 0, -1)), bendk=1.1, sides=6, rings=6)
    plate(bits, a + V((0.1 * s, 0, 0.17)), V((0.75 * s, 0, 1)), V((-1 * s, 0, 0.6)), 0.24, 0.42, 0.05, SHELL, 'Body', tip=0.12, curve=0.55)
    for y, l in ((-0.12, 0.28), (0.04, 0.4), (0.18, 0.28)): K.tongue(bits, a + V((0.08 * s, y, 0.17)), V((0.7 * s, y * 0.8, 1)), l, 0.055, SPIKE, 'Body', bend=V((-0.4 * s, 0, 1)), bendk=0.8, sides=6, rings=5)
# ---- The head: a long crested skull thrust forward, mandibles, four eyes ----
HC = V((0, -0.78, 2.62)); hp = lambda x, y, z: HC + V((x, y, z)); hm, ho = K.family('head', 0.02); hb = lambda x, y, z, r, *a, **k: B(hm, hp(x, y, z), r, *a, **k)
B(hm, V((0, -0.58, 2.42)), 0.17); hb(0, 0.14, 0.05, 0.22, 0.95, 1.15, 0.95); hb(0, -0.06, -0.02, 0.17, 1.0, 1.1, 0.95); hb(0, -0.2, -0.09, 0.1, 1.1, 1, 0.8)
for s in (1, -1): hb(0.1 * s, -0.1, 0.07, 0.06, 1.2, 1.2, 0.8); hb(0.11 * s, -0.12, -0.09, 0.075)
head = K.to_mesh(ho, 'head', voxel=0.018, ratio=0.16, smooth_it=3)
for a in head.data.attributes['pid'].data: a.value = HEAD
K.rigid(head, 'Body'); htree = K.surface([head])
for s in (1, -1):
    for x, z, r in ((0.075, 0.045, 0.042), (0.13, -0.01, 0.028)):
        loc, _ = K.hit(htree, hp(x * s, -2, z), V((0, 1, 0)))
        if loc: K.ellipsoid(bits, loc, (r, r * 0.6, r * 0.75), EYE, 'Body', rot=Quaternion(V((0, 1, 0)), 0.3 * s), seg=8, rings=6, g=1)
    K.tongue(bits, hp(0.1 * s, -0.17, -0.12), V((0.75 * s, -0.7, -0.5)), 0.36, 0.05, FANG, 'Body', bend=V((-1.0 * s, -0.25, -0.35)), bendk=2.0, sides=7, rings=8)       # the mandibles, closing
    K.tongue(bits, hp(0.05 * s, -0.24, -0.14), V((0.2 * s, -0.3, -1)), 0.16, 0.028, FANG, 'Body', bend=V((-0.4 * s, 0.3, 0)), bendk=0.8, sides=6, rings=5)
    for y, z, l, o in ((-0.02, 0.2, 0.3, 0.45), (0.16, 0.2, 0.38, 0.55), (0.3, 0.12, 0.32, 0.8)): K.tongue(bits, hp(0.1 * s, y, z - 0.03), V((o * s, 0.5, 1)), l, 0.045, SPIKE, 'Body', bend=V((0, 1, 0.2)), bendk=0.8, sides=6, rings=6)      # the crest
K.tongue(bits, hp(0, 0.0, 0.2), V((0, 0.4, 1)), 0.36, 0.055, SPIKE, 'Body', bend=V((0, 1, 0)), bendk=0.8, sides=6, rings=6)
# Tattered cloth of old kingdoms, hanging from the waist
for x, w, L in ((0, 0.24, 0.62),):
    loc, _ = K.hit(btree, V((x, -3, 1.22)), V((0, 1, 0))); y = loc.y if loc else -0.4
    N.panel(bits, [(x, y - 0.05, 1.27), (x * 1.05, y - 0.1, 1.27 - L * 0.4), (x * 1.1, y - 0.06, 1.27 - L * 0.75), (x * 1.1, y + 0.0, 1.27 - L)], w, 0.018, CLOTH, 'Body', taper=0.45)
N.girdle(bits, btree, 1.28, -0.01, 0.1, 0.045, GOLD, 'Body', cy=-0.28)
parts = [abd, trunk, head, limbs.build(), bits.build()]
def paint(b):
    n = b.noise(5.0); fine = b.noise(16.0, 2, 7)
    dark, midc, lite = rgb(30, 22, 34), rgb(96, 62, 58), rgb(168, 116, 88)
    skin = b.hide(dark, midc, lite, 7.0); segs = ss(0.5, 0.95, np.sin(b.z * 30)); skin = skin * (1 - 0.18 * segs)
    belly = b.hide(rgb(58, 30, 30), rgb(150, 92, 72), rgb(214, 158, 118), 4.0); belly = mix(belly, rgb(70, 34, 38), ss(0.6, 0.75, fine) * 0.35)
    sh = b.hide(rgb(16, 22, 30), rgb(42, 72, 74), rgb(98, 146, 132), 5.0, 4); edge = ss(0.8, 0.98, b.g); sh = mix(sh, rgb(176, 196, 152), edge * 0.75); sh = mix(sh, rgb(20, 30, 36), line(b.x, 0.012) * 0.7 * (b.g < 0.8)); sh = sh * (1 - 0.12 * ss(0.3, 0.9, np.sin(b.g * 34)))
    leg = b.hide(rgb(14, 12, 20), rgb(56, 42, 48), rgb(120, 92, 82), 8.0); leg = mix(leg, rgb(16, 12, 18), ss(0.75, 1.0, b.g) * 0.6)
    spike = b.horn(rgb(44, 30, 34), rgb(156, 118, 90), rgb(238, 214, 172)); hd = b.hide(dark, rgb(112, 74, 62), rgb(192, 142, 104), 8.0)
    hz, hx = b.z - HC.z, b.ax; hd = mix(hd, rgb(24, 12, 20), np.exp(-(((hx - 0.09) / 0.07) ** 2 + ((hz - 0.03) / 0.045) ** 2)) * ss(0.0, 0.5, b.front) * 0.85); hd = mix(hd, rgb(60, 104, 100), ss(0.06, 0.16, hz) * 0.7)
    gold = b.metal(rgb(92, 56, 24), rgb(224, 168, 78)); cloth = mix(rgb(34, 18, 44), rgb(86, 50, 104), 0.3 * n + 0.7 * ss(-0.2, 0.8, b.up + b.front * 0.6)) * b.occ
    return b.layer(belly, ((SKIN, skin), (SHELL, sh), (LEGC, leg), (SPIKE, spike), (GOLD, gold), (HEAD, hd), (FANG, b.horn(rgb(70, 40, 36), rgb(200, 160, 116), rgb(248, 230, 196))), (CLOTH, cloth), (EYE, rgb(120, 255, 150) * np.ones_like(belly))))
N.finish(FORM, parts, paint, glow=[EYE], strength=0.6)
