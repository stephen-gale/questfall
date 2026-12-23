# Builds Northrend's revenants (elemental spirits wearing the armour of what they rule: Dragonblight, the Grizzly Hills,
# the Storm Peaks, Wintergrasp) on KayKit's Barbarian rig (elemkit.py), so they play the Adventurers' clips. None has a
# head or legs of flesh: plates hang in the air round a tail of their element.
#
#   stormrevenant   silver plate: banded cuirass, a spiralled helm coming to a point, winged pauldrons, a great curled
#                   blade for a right hand, a tall shield of long feathers on the left, a tail of wind
#   stonerevenant   blue-white boulders: a slab for each shoulder and for a brow, a riveted stone ball for a fist, a
#                   stone shield, a tail of dust and pebbles
#   flamerevenant   cracked black plates over a body of fire, a burning shield, a long dark cleaver, a head of flame
#   waterrevenant   beaten copper: a small round helm, a barrel of a breastplate, a round shield, a hooked blade, a body
#                   and tail of teal water
#
#   python scripts/blender/revenant.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, .blend and _texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import bpy, math, sys, os, random
import numpy as np
from mathutils import Quaternion
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K, northkit as N
from elemkit import V, Part, rgb, mix, ss
from northkit import bh, bt
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
KK, OUT, FORM = args[0], os.path.abspath(args[1]), args[2]
KIND = FORM.replace('revenant', ''); STORM, STONE, FLAME, WATER = (KIND == k for k in ('storm', 'stone', 'flame', 'water'))
R = random.Random(4)
PLATE, DARK, EYE, GLOW, MIST, TRIM, EDGE = 1, 2, 5, 11, 12, 7, 8
K.SHOULDER, K.ARM_K = {'storm': 0.46, 'stone': 0.44, 'flame': 0.42, 'water': 0.36}[KIND], 1.35; rig = K.load(KK, OUT, f'{KIND.capitalize()}_Rig')
LIFT = 0.42
def shape(eb):
    for b in eb:
        n = b.name.split('.')[0]
        if n in ('root', 'Rig') or 'control' in n: continue
        for p in (b.head, b.tail): p.z += LIFT if 'foot' not in n and 'toe' not in n else 0
N.edit(shape)
CH, SP, HP, HD = bh('chest'), bh('spine'), bh('hips'), bh('head'); SIDES = ((1, 'l'), (-1, 'r')); X, Y, Z = V((1, 0, 0)), V((0, 1, 0)), V((0, 0, 1))
bits, mist = Part('bits'), Part('mist'); objs = []
rot = lambda ax, a: Quaternion(V(ax), a)
def tg(p, d, L, w, pid, bone, part=None, **k): K.tongue(part or bits, V(p), V(d), L, w, pid, bone, **{'sides': 6, 'rings': 6, **k})
def ball(c, r, pid, bone, turn=None, g=0.5, seg=14, rings=9, **k): K.ellipsoid(bits, V(c), r if isinstance(r, tuple) else (r, r, r), pid, bone, rot=turn, seg=seg, rings=rings, g=g, **k)
def shell(z0, z1, prof, pid, bone, ry=0.72, y=0.0, th=0.03, n=20, front=0.0, wob=None):
    """An open band of plate round the body: prof = [(t up it, half width)]; `front` dips its lower rim to a point."""
    vs, gs, fs = [], [], []; m = len(prof)
    for inner in (0, 1):
        for i, (t, r) in enumerate(prof):
            for k in range(n):
                a = math.tau * k / n; c = math.cos(a); q = r - th * inner; q *= wob(a, t) if wob else 1; z = z0 + (z1 - z0) * t - front * (1 - t) * max(0, c) ** 3; vs.append(V((math.sin(a) * q, y - c * q * ry, z))); gs.append(t if not inner else 0.0)
    for i in range(m - 1):
        for k in range(n): a, b = i * n + k, i * n + (k + 1) % n; fs += [(a, b, b + n, a + n), (m * n + a, m * n + a + n, m * n + b + n, m * n + b)]
    for i in (0, m - 1):
        for k in range(n): a, b = i * n + k, i * n + (k + 1) % n; fs.append((a, m * n + a, m * n + b, b))
    bits.add(vs, fs, pid, gs, bone)
def plank(pts, widths, nrm, th, pid, bone, curve=0.0, g=None):
    """A curved plate along pts, `widths` half across, bulging `curve` out along nrm: blades, shields, feathers."""
    vs, gs, fs = [], [], []; n = len(pts); nrm = V(nrm).normalized()
    for i, (p, w) in enumerate(zip(pts, widths)):
        t = (V(pts[min(i + 1, n - 1)]) - V(pts[max(i - 1, 0)])).normalized(); s = nrm.cross(t).normalized()
        for u, o in ((-1, 0), (-0.55, curve * 0.8 + th), (0, curve + th * 1.6), (0.55, curve * 0.8 + th), (1, 0), (0.55, curve * 0.8 - th), (0, curve - th * 1.6), (-0.55, curve * 0.8 - th)): vs.append(V(p) + s * w * u + nrm * o); gs.append(g[i] if g else (1.0 if abs(u) == 1 else 0.45))
    for i in range(n - 1):
        for k in range(8): a, b = i * 8 + k, i * 8 + (k + 1) % 8; fs.append((a, b, b + 8, a + 8))
    fs += [tuple(range(8)), tuple(n * 8 - 1 - k for k in range(8))]; bits.add(vs, fs, pid, gs, bone)
def seg(bone, t0, t1, r0, r1, pid, flare=0.0, sides=12, wob=None): a, b = bh(bone), bt(bone); d = b - a; L = d.length * (t1 - t0); K.lathe(bits, a + d * t0, d, [(0, r0 * 0.7), (0, r0), (L * 0.5, (r0 + r1) / 2 * 1.06), (L, r1 + flare), (L, (r1 + flare) * 0.75), (0, r0 * 0.7)], pid, bone, sides=sides, wob=wob)
hand = {x: bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.5) for _, x in SIDES}; fore = {x: bh(f'lowerarm.{x}') for _, x in SIDES}
low = HP.z - 0.05
def rock(c, r, bone, seed, pid=PLATE, turn=None, chip=0.18, lump=0.2, ratio=0.32): o = K.boulder(f'rock{len(objs)}', V(c), r, bone, pid=pid, rot=turn, lump=lump, seed=seed, chip=chip, ratio=ratio); objs.append(o); return o
def swirl(n, r0, r1, z0, z1, w, pid=MIST, turns=0.7, L=0.8, bone='hips'):
    for k in range(n):
        a = math.tau * k / n; t = k / n; z = z0 + (z1 - z0) * ((k * 0.618) % 1); r = r0 + (r1 - r0) * (z0 - z) / max(1e-3, z0 - z1); tg((math.cos(a) * r, math.sin(a) * r, z), (-math.sin(a), math.cos(a), -0.55), L * R.uniform(0.8, 1.15), w * R.uniform(0.8, 1.2), pid, bone, part=mist, bend=V((-math.cos(a), -math.sin(a), -0.6)), bendk=2.6 * turns, flat=0.4, rings=8, profile=lambda q: math.sin(math.pi * (0.12 + 0.88 * q)) ** 0.7)

def cuirass(z0, z1, r0, r1, rows, n, ry=0.8, stud=0.034, pid=PLATE, notch=0.1):
    """A barrel of plates: a hollow trunk, its rim jagged, with rows of shield-shaped scales lapping down it, a stud in each."""
    shell(z0, z1, [(0, r0 * 0.96), (0.5, (r0 + r1) / 2 * 1.02), (0.96, r1), (1, r1 * 0.97)], DARK, 'chest', ry=ry, th=0.05, wob=lambda a, t: 1 + 0.02 * math.cos(a * n))
    for row in range(rows):
        t = 1 - row / rows; z = z0 + (z1 - z0) * t + 0.03; r = r0 + (r1 - r0) * t; L = (z1 - z0) / rows * 1.45; bone = 'chest' if row < rows - 1 else 'spine'
        for k in range(n):
            a = math.tau * (k + 0.5 * (row % 2)) / n; q = V((math.sin(a), -math.cos(a) * ry, 0)); nq = V((math.sin(a), -math.cos(a) / ry, 0)).normalized(); w = math.pi * r / n * 1.18; o = q * r + V((0, 0, z))
            plank([o + nq * 0.005 + V((0, 0, notch if row == 0 else 0)), o + nq * 0.03 + V((0, 0, -L * 0.25)), o + nq * 0.05 + V((0, 0, -L * 0.6)), o + nq * 0.045 + V((0, 0, -L))], [w * (0.5 if row == 0 else 0.9), w, w * 0.95, w * 0.25], nq, 0.012, pid, bone, curve=0.03, g=[0.3, 0.45, 0.65, 0.95])
            if stud: ball(o + nq * 0.095 + V((0, 0, -L * 0.42)), stud, TRIM, bone, None, 1, 7, 5)
def pot(c, ax, L, r, bone, pid=PLATE):
    """A round-bellied vessel open at the top, its lip turned out."""
    K.lathe(bits, V(c), V(ax), [(0, 0.0), (0.0, r * 0.62), (L * 0.18, r * 0.92), (L * 0.45, r * 1.04), (L * 0.72, r * 0.92), (L * 0.86, r * 0.74), (L * 0.9, r * 0.84), (L, r * 0.88), (L, r * 0.7), (L * 0.8, r * 0.6)], pid, bone, sides=16)

if STORM:
    shell(CH.z + 0.02, HD.z + 0.02, [(0, 0.36), (0.35, 0.48), (0.75, 0.52), (1, 0.4)], PLATE, 'chest', front=0.1); shell(SP.z + 0.0, CH.z + 0.06, [(0, 0.27), (0.5, 0.33), (1, 0.37)], PLATE, 'spine', front=0.07); shell(HP.z - 0.02, SP.z + 0.03, [(0, 0.39), (0.4, 0.31), (1, 0.26)], PLATE, 'hips', front=0.14, wob=lambda a, t: 1 + 0.06 * math.cos(a * 6))
    shell(HD.z - 0.02, HD.z + 0.13, [(0, 0.3), (1, 0.42)], DARK, 'chest', front=-0.12)       # the gorget, its rim flared up
    z = HD.z + 0.1
    for i, r in enumerate((0.18, 0.15, 0.115, 0.08)):       # the helm: a coil winding up to a point
        c = V((0.015 * (-1) ** i, 0.01 * i, z)); q = rot((1, 0.4, 0), 0.22 * (-1) ** i); K.lathe(bits, c, q @ Z, [(0, r * 0.7), (0.0, r), (0.05, r * 1.12), (0.1, r * 0.8), (0.1, r * 0.5), (0, r * 0.7)], PLATE if i % 2 == 0 else DARK, 'head', sides=14); z += 0.085
    tg((0, 0.03, z - 0.03), (0.15, 0.1, 1), 0.28, 0.05, PLATE, 'head', bend=V((0, 1, 0)), bendk=0.6)
    for s in (1, -1): ball((0.055 * s, -0.135, HD.z + 0.14), (0.028, 0.012, 0.014), EYE, 'head', rot((0, 1, 0), -0.4 * s), 1, 8, 5)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); b = f'upperarm.{x}'
        for k in range(3): ball(u + V((0.03 * s + 0.07 * s * k, 0.0, 0.1 - 0.07 * k)), (0.22 - 0.015 * k, 0.27 - 0.02 * k, 0.13), PLATE if k % 2 == 0 else DARK, b, rot((0, 1, 0), (0.25 + 0.3 * k) * s), 0.7)
        for k in range(3): tg(u + V((0.02 * s, 0.1 * (k - 1), 0.15)), (0.5 * s, 0.35 * (k - 1), 1), 0.55 - 0.08 * abs(k - 1), 0.12, PLATE, b, flat=0.3, bend=V((s, 0, 0.1)), bendk=1.1)
        for k in range(3): seg(b, 0.35 + 0.2 * k, 0.53 + 0.2 * k, 0.1, 0.1, DARK if k % 2 else PLATE, 0.02)
        for k in range(4): seg(f'lowerarm.{x}', 0.02 + 0.25 * k, 0.25 + 0.25 * k, 0.14 + 0.02 * k, 0.16 + 0.02 * k, PLATE if k % 2 else DARK, 0.03)
    h = hand['r']; pts, w = [], []       # the curled blade: out, down and round into itself
    for i in range(20): t = i / 19; a = 0.5 + t * 5.6; r = 0.5 * (1 - t) ** 0.75 + 0.07; c = h + V((-0.5, 0, -0.16)); pts.append(c + V((math.cos(a) * r * 1.15, -0.03 * i / 19, math.sin(a) * r))); w.append(0.02 + 0.19 * math.sin(math.pi * min(1, 0.12 + t * 0.9)) ** 0.7)
    plank(pts, w, (0, -1, 0), 0.018, PLATE, 'hand.r'); tg(h + V((0.0, 0, 0.08)), (-0.35, 0, 1), 0.42, 0.09, PLATE, 'hand.r', flat=0.3, bend=V((-1, 0, 0)), bendk=0.9)
    h = hand['l']       # the shield: long steel feathers overlapping from the elbow down
    for k in range(6): o = h + V((-0.42 + 0.05 * abs(k - 1.8), 0.27 - 0.1 * k, 0.2 - 0.022 * abs(k - 2.5))); L = 1.5 - 0.17 * abs(k - 1.6); plank([o + V((L * i / 7, 0.012 * i * (2 - k) * 0.4, 0.07 * math.sin(math.pi * i / 7))) for i in range(8)], [0.06, 0.1, 0.115, 0.115, 0.105, 0.085, 0.055, 0.008], Z, 0.014, PLATE if k % 2 == 0 else DARK, 'lowerarm.l', curve=0.025)
    for k in range(3): ball(h + V((-0.36 + 0.13 * k, 0.02, 0.24)), (0.09, 0.2 - 0.04 * k, 0.05), PLATE, 'lowerarm.l', None, 0.9)
    for k in range(6): a = math.tau * k / 6 + 0.3; tg((math.sin(a) * 0.26, -math.cos(a) * 0.19, HP.z - 0.02), (math.sin(a) * 0.4, -math.cos(a) * 0.4, -1), 0.4, 0.1, PLATE if k % 2 else DARK, 'hips', flat=0.3, bend=V((0, 0, -1)), bendk=0.5)
    for z, r, n in ((CH.z + 0.2, 0.5, 6), (CH.z - 0.08, 0.36, 6), (HP.z + 0.1, 0.33, 5)):       # a lozenge at intervals along the bands
        for k in range(n): a = math.tau * k / n; ball((math.sin(a) * r * 1.01, -math.cos(a) * r * 0.74, z - 0.03), (0.04, 0.03, 0.07), PLATE, 'chest' if z > CH.z - 0.1 else 'hips', rot((0, 0, 1), a), 1, 4, 3)
    swirl(16, 0.14, 0.42, HP.z - 0.05, 0.25, 0.12, L=0.95)
elif STONE:
    cuirass(HP.z + 0.04, CH.z + 0.22, 0.33, 0.42, 3, 7, ry=0.8, stud=0.036); ball(CH + V((0, 0, 0.12)), (0.36, 0.28, 0.1), DARK, 'chest', None, 0.0)
    for s in (1, -1): rock((0.21 * s, -0.04, HP.z - 0.08), (0.11, 0.1, 0.2), 'hips', 75 + s, turn=rot((0, 1, 0), 0.15 * s)); ball((0.21 * s, -0.15, HP.z - 0.02), 0.035, DARK, 'hips', None, 1, 8, 6)
    rock(HD + V((0, 0.0, 0.24)), (0.22, 0.24, 0.13), 'head', 9, turn=rot((1, 0, 0), 0.3), chip=0.25)       # (a flat slab for a brow)
    for s in (1, -1): ball((0.062 * s, HD.y - 0.19, HD.z + 0.13), (0.034, 0.022, 0.024), EYE, 'head', None, 1, 8, 5)
    ball(HD + V((0, -0.05, 0.12)), (0.14, 0.15, 0.13), EDGE, 'head', None, 0.1)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); rock(u + V((0.05 * s, 0.02, 0.2)), (0.44, 0.33, 0.15), f'upperarm.{x}', 11 + s, turn=rot((0, 1, 0), 0.3 * s), chip=0.28, lump=0.12); rock(u.lerp(bt(f'upperarm.{x}'), 0.55), (0.17, 0.16, 0.15), f'upperarm.{x}', 15 + s, DARK); a, b = bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'); [seg(f'lowerarm.{x}', t0, t1, r, r * 1.04, PLATE if t0 < 0.3 else DARK, 0.03, sides=9, wob=lambda a, j: 1 + 0.07 * math.cos(a * 4 + 1)) for t0, t1, r in ((0.0, 0.52, 0.2), (0.5, 1.0, 0.175))]
        for k in range(3): ball(u + V((0.05 * s + 0.2 * s * (k - 1), -0.2 + 0.05 * abs(k - 1), 0.32 - 0.07 * k)), 0.045, DARK, f'upperarm.{x}', None, 0.9, 8, 6)
    h = hand['r'] + V((-0.27, 0, -0.04)); rock(h, (0.36, 0.35, 0.34), 'hand.r', 21, lump=0.08, chip=0.2, ratio=0.5)       # the fist: a studded ball
    for k in range(9): a = k * 2.4; z = 1 - 2 * (k + 0.5) / 9; q = V((math.cos(a) * math.sqrt(1 - z * z), math.sin(a) * math.sqrt(1 - z * z), z)); ball(h + q * 0.31, 0.06, DARK, 'hand.r', None, 1, 8, 6)
    h = hand['l'] + V((0.02, 0, 0.2)); plank([h + V((-0.42 + 0.17 * i, 0, 0.09 * math.sin(math.pi * i / 6))) for i in range(7)], [0.2, 0.33, 0.37, 0.37, 0.33, 0.24, 0.1], Z, 0.05, PLATE, 'lowerarm.l', curve=0.07)
    for k in range(5): plank([h + V((-0.36 + 0.13 * i, 0.26 - 0.13 * k, 0.12 + 0.07 * math.sin(math.pi * i / 6))) for i in range(7)], [0.03, 0.055, 0.06, 0.06, 0.055, 0.045, 0.01], Z, 0.02, PLATE if k % 2 else DARK, 'lowerarm.l', curve=0.02)
    for k in range(6): ball(h + V((-0.3 + 0.15 * k, 0.3 * (-1) ** k * (1 - 0.1 * k), 0.13)), 0.045, DARK, 'lowerarm.l', None, 1, 8, 6)
    for k in range(46):       # the tail: crumbs of earth whirling up out of the snow
        a = k * 2.4; t = k / 46; r = (0.08 + 0.36 * t) * (0.6 + 0.6 * ((k * 0.37) % 1)); q = R.uniform(0.03, 0.07); ball((math.cos(a) * r, math.sin(a) * r, HP.z - 0.06 - 0.92 * t), (q, q * 0.75, q * 0.85), MIST if k % 5 else DARK, 'hips', rot((1, 1, 0), k), 0.5, 5, 4)
elif FLAME:
    mb, mo = K.family('fire', 0.022); B = lambda c, r, *a: K.blob(mb, V(c), r, *a)
    B(CH, 0.3, 1.15, 0.85, 1.0); B(SP, 0.22, 1.1, 0.9, 1.1); B(HP, 0.18); K.tube(mb, HP, V((0, 0.05, 0.3)), 0.17, 0.03, 7)
    for s, x in SIDES: K.tube(mb, CH + V((0.2 * s, 0, 0.08)), bt(f'upperarm.{x}'), 0.14, 0.1, 6); K.tube(mb, bh(f'lowerarm.{x}'), hand[x], 0.1, 0.09, 6)
    B(HD + V((0, 0, 0.08)), 0.13, 0.9, 0.95, 1.15); fire = K.to_mesh(mo, 'fire', voxel=0.02, ratio=0.1)
    for a in fire.data.attributes['pid'].data: a.value = GLOW
    K.soft_weights(fire, ['hips', 'spine', 'chest', 'head'] + [f'{n}.{x}' for n in ('upperarm', 'lowerarm', 'hand') for x in 'lr'], t0={'upperarm.l': 0.3, 'upperarm.r': 0.3}); objs.append(fire)
    cuirass(HP.z + 0.1, CH.z + 0.2, 0.31, 0.36, 4, 7, ry=0.88)
    for s in (1, -1): plank([V((0.2 * s, -0.2, HP.z + 0.06)), V((0.23 * s, -0.24, HP.z - 0.1)), V((0.21 * s, -0.22, HP.z - 0.3))], [0.1, 0.12, 0.05], (0.3 * s, -1, 0), 0.02, PLATE, 'hips', curve=0.03)
    plank([HD + V((0, 0.2 - 0.09 * i, 0.12 + 0.13 * math.sin(math.pi * (0.25 + 0.55 * i / 6)))) for i in range(7)], [0.08, 0.15, 0.19, 0.2, 0.17, 0.11, 0.02], (0, -0.1, 1), 0.025, PLATE, 'head', curve=0.06)       # (a beaked slab for a helm)
    for s in (1, -1): ball((0.05 * s, HD.y - 0.125, HD.z + 0.07), (0.03, 0.02, 0.018), EYE, 'head', rot((0, 1, 0), -0.4 * s), 1, 8, 5); pass
    for k in range(5): a = math.tau * k / 5; tg((0.05 * math.cos(a), 0.05 * math.sin(a) + HD.y + 0.12, HD.z + 0.12), (0.25 * math.cos(a), 1.0, 0.7), 0.4, 0.075, GLOW, 'head', bend=V((0, 0.6, 1)), bendk=0.5)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); b = f'upperarm.{x}'
        for k in range(3): plank([u + V((s * (-0.12 + 0.17 * i), 0.0, 0.24 - 0.075 * k - 0.05 * i + 0.02 * i * (2 - k))) for i in range(4)], [0.26 - 0.02 * k, 0.29 - 0.02 * k, 0.24, 0.08], (0.3 * s, 0, 1), 0.022, PLATE, b, curve=0.05); plank([u + V((s * (0.0 + 0.15 * i), 0.0, 0.18 - 0.05 * i)) for i in range(4)], [0.31, 0.34, 0.3, 0.12], (0.3 * s, 0, 1), 0.02, GLOW, b, curve=0.04, g=[0.1, 0.1, 0.1, 0.2])
        seg(f'lowerarm.{x}', 0.15, 0.95, 0.12, 0.15, PLATE, 0.03, wob=lambda a, j: 1 + 0.06 * math.cos(a * 5))
        for k in range(4): tg(u + V((0.05 * s * k, 0.1, 0.16)), (0.3 * s, 0.7, 1), 0.36, 0.06, GLOW, b, bend=V((0, 0, 1)), bendk=0.8)
    ball(hand['r'], 0.13, PLATE, 'hand.r'); h = hand['r']; plank([h + V((-0.02 - 0.2 * i, -0.05, 0.02 - 0.07 * i - 0.012 * i * i)) for i in range(6)], [0.08, 0.15, 0.18, 0.2, 0.17, 0.01], (0, -1, 0), 0.02, PLATE, 'hand.r')
    ball(hand['l'], 0.13, PLATE, 'hand.l'); h = hand['l']
    for k in range(5): o = h + V((-0.4 + 0.05 * abs(k - 2), 0.24 - 0.12 * k, 0.2)); L = 1.4 - 0.17 * abs(k - 1.6); plank([o + V((L * i / 7, 0.0, 0.08 * math.sin(math.pi * i / 7))) for i in range(8)], [0.09, 0.13, 0.15, 0.15, 0.14, 0.12, 0.08, 0.008], Z, 0.016, GLOW, 'lowerarm.l', curve=0.03, g=[0.0, 0.15, 0.3, 0.45, 0.6, 0.75, 0.9, 1])
    ball(h + V((-0.28, 0, 0.25)), (0.17, 0.19, 0.06), PLATE, 'lowerarm.l')
    swirl(9, 0.12, 0.2, HP.z - 0.05, 0.4, 0.09, pid=GLOW, L=0.7)
else:
    mb, mo = K.family('water', 0.022); B = lambda c, r, *a: K.blob(mb, V(c), r, *a)
    B(CH, 0.24); B(SP, 0.19); B(HP, 0.19); K.tube(mb, HP, V((0, 0.04, 0.55)), 0.18, 0.2, 5); B((0, 0.03, 0.36), 0.3, 1.15, 1.05, 0.9); B((0, 0.04, 0.12), 0.46, 1.25, 1.15, 0.42); B(HD + V((0, 0, 0.02)), 0.12)
    for s, x in SIDES: K.tube(mb, CH + V((0.18 * s, 0, 0.08)), bt(f'upperarm.{x}'), 0.1, 0.075, 6); K.tube(mb, bh(f'lowerarm.{x}'), hand[x], 0.075, 0.075, 6)
    w_ = K.to_mesh(mo, 'water', voxel=0.02, ratio=0.12)
    for a in w_.data.attributes['pid'].data: a.value = MIST
    K.soft_weights(w_, ['hips', 'spine', 'chest', 'head'] + [f'{n}.{x}' for n in ('upperarm', 'lowerarm', 'hand') for x in 'lr'], t0={'upperarm.l': 0.3, 'upperarm.r': 0.3}); objs.append(w_)
    pot(CH + V((0, 0, -0.3)), Z, 0.6, 0.38, 'chest')
    for k in range(10): a = math.tau * k / 10; ball(CH + V((math.sin(a) * 0.385, -math.cos(a) * 0.385, 0.06)), 0.032, TRIM, 'chest', None, 1, 8, 5)
    ball(HD + V((0, 0.02, 0.17)), (0.185, 0.2, 0.19), PLATE, 'head', None, 0.7, 16, 10); ball(HD + V((0, -0.075, 0.1)), (0.13, 0.12, 0.12), EDGE, 'head', None, 0); plank([HD + V((0, -0.19 + 0.055 * i, 0.2 + 0.17 * math.sin(math.pi * (0.1 + 0.8 * i / 7)))) for i in range(8)], [0.03] * 8, (0, 0, 1), 0.02, TRIM, 'head')
    for s in (1, -1): ball((0.055 * s, HD.y - 0.185, HD.z + 0.11), (0.032, 0.02, 0.022), EYE, 'head', None, 1, 8, 5)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); b = f'upperarm.{x}'; ball(u + V((0.05 * s, 0, 0.06)), (0.2, 0.2, 0.15), PLATE, b, rot((0, 1, 0), 0.4 * s), 0.8); ball(u + V((0.06 * s, 0, 0.0)), (0.215, 0.215, 0.05), TRIM, b, rot((0, 1, 0), 0.4 * s), 0.9)
        a_, b_ = bh(f'lowerarm.{x}'), bt(f'lowerarm.{x}'); pot(b_ + (b_ - a_).normalized() * 0.03, a_ - b_, (b_ - a_).length * 1.05, 0.2, f'lowerarm.{x}')
        ball(hand[x], (0.13, 0.12, 0.12), PLATE, f'hand.{x}'); pot((0.24 * s, -0.04, HP.z - 0.5), (0.1 * s, 0, 1), 0.33, 0.17, f'upperleg.{x}')       # (knee guards adrift in the tail)
    h = hand['r']; plank([h + V((-0.05 - 0.15 * i, -0.02, 0.0)) for i in range(5)], [0.05, 0.06, 0.07, 0.09, 0.12], (0, -1, 0), 0.03, PLATE, 'hand.r')       # the great hook: a haft, a fluke curling back, a spur
    pts = [h + V((-0.62 + 0.3 * math.cos(a), -0.02, 0.26 + 0.3 * math.sin(a))) for a in (5.0, 4.5, 4.0, 3.5, 3.0, 2.5, 2.0)]; plank(pts, [0.12, 0.15, 0.17, 0.16, 0.13, 0.08, 0.01], (0, -1, 0), 0.025, PLATE, 'hand.r')
    for k in range(3): tg(h + V((-0.25 - 0.12 * k, -0.02, 0.05)), (-0.2, 0, 1), 0.24 + 0.05 * k, 0.06, PLATE, 'hand.r', flat=0.5, bend=V((-1, 0, 0)), bendk=0.8)
    h = hand['l'] + V((0.05, 0, 0.18)); C_ = lambda t: 0.1 * math.sin(math.pi * t)       # the shield: a broad copper leaf, a hook bitten out of its foot
    plank([h + V((-0.62 + 0.17 * i, 0.0, C_(i / 7))) for i in range(8)], [0.14, 0.34, 0.45, 0.48, 0.46, 0.4, 0.3, 0.2], Z, 0.02, PLATE, 'lowerarm.l', curve=0.09); plank([h + V((0.5 + 0.21 * math.cos(a), 0.14 - 0.21 * math.sin(a) * 1.0, 0.03)) for a in (2.6, 1.9, 1.2, 0.5, -0.2, -0.9)], [0.16, 0.16, 0.14, 0.11, 0.07, 0.01], Z, 0.02, PLATE, 'lowerarm.l', curve=0.03)
    plank([h + V((-0.6 + 0.15 * i, 0.0, C_(i / 8) + 0.115)) for i in range(8)], [0.025, 0.035, 0.035, 0.035, 0.035, 0.03, 0.025, 0.01], Z, 0.012, TRIM, 'lowerarm.l')
    for k in range(5):
        for s in (1, -1): ball(h + V((-0.42 + 0.19 * k, s * (0.3 - 0.02 * abs(k - 2)), 0.1)), 0.032, TRIM, 'lowerarm.l', None, 1, 7, 5)
    swirl(14, 0.3, 0.55, 0.55, 0.12, 0.1, L=0.65)
parts = objs + [bits.build()] + ([mist.build()] if mist.verts else [])

def paint(b):
    one = np.ones_like(b.pos); n = b.noise(5.0, 3, 6); crack = ss(0.94, 0.985, 1 - np.abs(b.noise(4.5, 3, 5) * 2 - 1))
    if STORM:
        def steel(d, m, l): c = mix(d, m, ss(0.0, 0.7, b.g * 0.7 + 0.3 * b.up)); c = mix(c, l, ss(0.75, 1.0, b.g) * 0.8 + ss(0.5, 1, b.up) * 0.3); return c * (0.84 + 0.28 * n) * b.occ
        p, d = steel(rgb(72, 86, 112), rgb(172, 188, 212), rgb(246, 250, 255)), steel(rgb(46, 56, 82), rgb(118, 134, 166), rgb(206, 218, 238)); m = mix(rgb(130, 146, 178), rgb(232, 240, 250), 0.5 + 0.5 * np.sin(b.g * 14)); e = rgb(190, 236, 255) * one; gl = e
    elif STONE:
        r = b.hide(rgb(48, 58, 108), rgb(140, 158, 208), rgb(232, 240, 252), 4.0); r = mix(r, rgb(246, 250, 255), ss(0.35, 0.95, b.up) * 0.55); r = mix(r, rgb(44, 52, 100), crack * 0.28) * b.occ; p = r; d = b.hide(rgb(36, 40, 84), rgb(88, 102, 164), rgb(166, 182, 226), 5.0) * b.occ; m = mix(rgb(86, 62, 44), rgb(158, 124, 92), n) * one; e = rgb(120, 230, 255) * one; gl = e
    elif FLAME:
        r = b.hide(rgb(18, 12, 12), rgb(66, 44, 38), rgb(124, 88, 68), 6.0) * b.occ; p = mix(r, rgb(255, 150, 40), ss(0.955, 0.985, 1 - np.abs(b.noise(5.0, 3, 5) * 2 - 1))); d = p; t = np.where(b.pid[..., None] == GLOW, b.g, 0); nn = b.noise(3.5, 3, 8); gl = mix(rgb(255, 224, 120), rgb(255, 128, 26), ss(0.15, 0.7, t + 0.7 * (nn - 0.3))); gl = mix(gl, rgb(232, 66, 14), ss(0.7, 1.0, t)); m = gl; e = rgb(255, 252, 220) * one
    else:
        r = mix(rgb(70, 22, 16), rgb(176, 74, 44), ss(0.0, 0.8, 0.5 * b.g + 0.5 * (b.up * 0.5 + 0.5))); r = mix(r, rgb(238, 160, 104), ss(0.4, 1, b.up) * 0.5); r = mix(r, rgb(72, 150, 130), ss(0.62, 0.76, n) * 0.5); p = r * (0.85 + 0.25 * n) * b.occ; d = p; m = mix(rgb(22, 110, 124), rgb(96, 222, 206), 0.5 + 0.35 * np.sin(b.z * 20 + n * 9) + 0.2 * b.up); m = mix(m, rgb(222, 255, 246), ss(0.35, 0.08, b.z) * ss(0.45, 0.7, n) * 0.8); e = rgb(170, 255, 236) * one; gl = e
    tr = mix(rgb(110, 60, 26), rgb(236, 170, 84), ss(0, 1, 0.5 + 0.5 * b.up)) * b.occ
    return b.layer(p, ((DARK, d), (MIST, m * (b.occ if STONE else 1)), (GLOW, gl), (EYE, e), (TRIM, tr if not STONE else d * 0.6), (EDGE, rgb(14, 16, 26) * one)))
glow = [EYE, GLOW]; K.save_tex(paint(N.Brush(K.bake(parts))), f'{K.OUT}/{FORM}_texture.png')
K.materials(FORM, parts, f'{K.OUT}/{FORM}_texture.png', {'': ([PLATE, DARK, TRIM, EDGE], 0, None), '_glow': (glow, 0.6, None), **({} if FLAME or STONE else {'_ghost': ([MIST], 0, 0.75)})}); K.strip_attrs(parts); print('TRIS', sum(K.tris(o) for o in parts)); K.export([K.join(parts, FORM.capitalize())], FORM)
