# Naxxramas's beasts and riders, on rigs of their own (outfliers.py's `Own`, outdens.py's clips), one painted atlas each:
#
#   gluth      a hound as big as a hut: brown hide patched in stitched green, a pale flat face shut in an iron muzzle, his ribs laid open,
#              yellow claws like ploughshares, bone knobs down the back.
#   maexxna    the spider queen: a black belly slashed with red, stood high on eight thorned legs whose shins are yellow bone, red claws.
#   unholyaxe  an axe with nobody holding it: a white barbed head on a black haft, two long spikes, a red burning behind.
#   the riders on their dead chargers (a horned skull, barding, skulls at the shoulders, hooves alight):
#     horsemankor  a dwarf, orange-bearded, a mace; green.       horsemanbla  a woman hooded in blue, a skull-headed rod.
#     horsemanzel  a man in white plate, a winged helm.          horsemanriv  the baron: a masked helm, white hair, a long sword; ice blue.
#
#   python scripts/blender/naxxbeasts.py x <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outdens import *
from outdens import Own, curve, line, rt, flyer, crawler, S, TAU, SIDES, X_, Y_, Z_, rad, rot, one, merge, sm, FORMS as _F
_F.clear(); FORMS = _F; OUT = F.OUT = os.path.abspath(sys.argv[-2])
def form(f): FORMS[f.__name__] = f; return f
CLAW, HIDE2, METAL, HAIR, CLOTH, GEM, BONE, FLESH, PLATE, SKIN = 19, 20, 21, 22, 23, 24, 25, 26, 27, 28
gauss = lambda x, w: np.exp(-(x / w) ** 2)
def skullat(o, c, r, bone, d=(0, -1, 0)):
    c, d = V(c), V(d).normalized(); s_ = d.cross(V((0, 0, 1))).normalized(); o.ball(c, r, BONE, bone, g=0.7, seg=10, rings=7); o.ball(c + d * r * 0.3 - V((0, 0, r * 0.85)), (r * 0.62, r * 0.6, r * 0.5), BONE, bone, g=0.45, seg=8, rings=5); [o.ball(c + d * r * 0.8 + s_ * s * r * 0.4, r * 0.27, MOUTH, bone, g=0, seg=7, rings=4) for s in (1, -1)]
def hoop(o, c, d, r, h, th, pid, bone, sides=14): N.ring(o.bits, V(c), V(d), r, h, th, pid, bone, sides=sides)
def lathe(o, c, d, prof, pid, bone, sides=12): K.lathe(o.bits, V(c), V(d), prof, pid, bone, sides=sides)


@form
def gluth():
    LF, LB = ((0.62, -0.75, 1.35), (0.72, -0.9, 0.72), (0.74, -1.02, 0.0)), ((0.46, 0.95, 1.2), (0.56, 1.05, 0.68), (0.58, 1.12, 0.0))
    B = [('hips', (0, 0.4, 1.6), (0, -0.4, 1.75), 'root'), ('head', (0, -1.0, 1.75), (0, -1.9, 1.5), 'hips')] + [q for n, L in (('f', LF), ('b', LB)) for q in ((f'leg{n}.*', L[0], L[1], 'hips'), (f'toe{n}.*', L[1], L[2], f'leg{n}.*'))] + [('tail', (0, 1.2, 1.5), (0, 1.7, 1.3), 'hips')]
    def flesh(bl, tb):
        bl((0, -0.62, 1.78), 0.72, 1.15, 0.95, 1.05); bl((0, -0.15, 1.92), 0.62, 1.1, 1.1, 0.9); bl((0, 0.4, 1.68), 0.5, 1.05, 1.2, 0.85); bl((0, 0.92, 1.42), 0.5, 1.05, 0.95, 0.95); tb((0, 1.25, 1.5), (0, 1.72, 1.28), 0.16, 0.05)
        bl((0, -1.35, 1.72), 0.5, 1.05, 0.9, 0.95); bl((0, -1.68, 1.72), 0.44, 1.02, 0.85, 0.95); bl((0, -1.88, 1.55), 0.34, 1.15, 0.9, 0.95); bl((0, -1.9, 1.92), 0.2, 2.0, 0.8, 0.7)
        for s in (1, -1):
            bl((0.58 * s, -0.75, 1.55), 0.42, 0.9, 1.05, 1.2); tb((0.68 * s, -0.8, 1.2), (0.74 * s, -0.95, 0.5), 0.3, 0.26); tb((0.74 * s, -0.95, 0.5), (0.76 * s, -1.05, 0.2), 0.32, 0.42); bl((0.76 * s, -1.18, 0.19), 0.44, 1.1, 1.2, 0.55)
            bl((0.42 * s, 0.98, 1.2), 0.38, 0.9, 1.0, 1.15); tb((0.52 * s, 1.0, 0.95), (0.57 * s, 1.08, 0.45), 0.24, 0.2); bl((0.58 * s, 0.98, 0.15), 0.27, 1.05, 1.3, 0.55)
    o = Own('gluth', B, flesh, soft=['hips', 'head', 'tail'] + [f'{a}{n}.{x}' for a in ('leg', 'toe') for n in 'fb' for x in 'LR'], voxel=0.03, ratio=0.13, ao=0.35, bias={'head': 1.3}); tg = o.tg; bt_ = o.bt
    for s, x in SIDES:
        for k in range(3): u = k - 1; tg((0.76 * s + 0.32 * u, -1.42 + 0.16 * abs(u), 0.22), (0.55 * u, -1, 0.05), 0.62, 0.215, CLAW, f'toef.{x}', bend=V((0, 0, -1)), bendk=0.5, sides=7); tg((0.58 * s + 0.16 * u, 0.7 + 0.05 * abs(u), 0.16), (0.25 * u, -1, 0.05), 0.42, 0.14, CLAW, f'toeb.{x}', bend=V((0, 0, -1)), bendk=0.5, sides=7)
        o.ball((0.27 * s, -2.02, 1.8), (0.075, 0.05, 0.05), EYE, 'head', g=1); tg((0.3 * s, -1.5, 2.12), (0.75 * s, 0.35, 0.5), 0.32, 0.16, HIDE2, 'head', flat=0.4, bend=V((0, 0.3, -1)), bendk=1.2); tg((0.12 * s, -2.02, 1.96), (0.9 * s, 0.05, 0.42), 0.36, 0.075, HIDE2, 'head', flat=0.6, rings=5)
        # his ribs, standing out of the open belly like hooks
        for k in range(5): y = -0.25 + 0.21 * k; P = [(0.42 * s, y, 1.62), (0.56 * s, y - 0.02, 1.36), (0.5 * s, y - 0.05, 1.02), (0.3 * s, y - 0.08, 0.84 + 0.02 * k)]; o.path(curve(P, 8), [0.06, 0.066, 0.064, 0.058, 0.05, 0.04, 0.026, 0.006], BONE, 'hips', sides=6)
        for y, z in ((-0.2, 1.95), (0.2, 1.9), (0.8, 1.6)): q = K.hit(bt_, V((2 * s, y, z)), V((-s, 0, 0)))[0]; q and [o.path([q + V((0.012 * s, -0.17 + 0.085 * i, 0.09)), q + V((0.05 * s, -0.17 + 0.085 * i, 0.0)), q + V((0.012 * s, -0.17 + 0.085 * i, -0.09))], [0.016] * 3, METAL, 'hips', sides=4) for i in range(5)]
    o.ball((0, 0.2, 1.42), (0.42, 0.72, 0.22), FLESH, 'hips', g=0.2)
    # the muzzle: a box of iron plates bolted over the jaw, a bar beneath, the red nose above it
    c = V((0, -2.02, 1.38)); vs = [c + V((x * 0.44 * k, y * 0.3, z * 0.33)) for y, k in ((1.3, 1.08), (-0.4, 1.0), (-0.95, 0.72)) for x, z in ((-1, -0.7), (-0.6, -1), (0.6, -1), (1, -0.7), (1, 0.55), (0.6, 0.85), (-0.6, 0.85), (-1, 0.55))]; o.bits.add(vs, [tuple(range(16, 24))[::-1], tuple(range(8))] + [(i * 8 + (j + 1) % 8, i * 8 + j, i * 8 + 8 + j, i * 8 + 8 + (j + 1) % 8) for i in (0, 1) for j in range(8)], METAL, [0.3] * 8 + [0.7] * 8 + [1.0] * 8, 'head')
    [o.ball(c + V((x, y, z)), 0.045, METAL, 'head', g=1, seg=8, rings=5) for x, y, z in ((0.45, -0.02, 0.12), (-0.45, -0.02, 0.12), (0.45, -0.02, -0.14), (-0.45, -0.02, -0.14), (0.2, -0.29, 0.15), (-0.2, -0.29, 0.15))]; o.ball((0, -2.24, 1.74), (0.13, 0.1, 0.1), GEM, 'head', g=0.6); [tg((x, -2.0, 1.1), (0.1 * x, -0.1, -1), 0.24, 0.07, CLAW, 'head') for x in (-0.3, -0.1, 0.1, 0.3)]
    for i in range(6): y = -0.75 + 0.3 * i; q = K.hit(bt_, V((0, y, 4)), V((0, 0, -1)))[0]; q and tg(q - V((0, 0, 0.04)), (0, 0.35, 1), 0.24 - 0.02 * i, 0.12, BONE, 'hips', rings=4)
    def paint(p):
        br = p.hide(rgb(64, 34, 12), rgb(160, 96, 42), rgb(214, 152, 84), 2.2) * p.occ; gr = p.hide(rgb(70, 86, 30), rgb(156, 172, 84), rgb(214, 222, 144), 2.6) * p.occ; pale = p.hide(rgb(120, 92, 54), rgb(222, 198, 146), rgb(252, 238, 200), 3.0) * p.occ; n = p.noise(1.15, 2, 9); w = ss(0.55, 0.575, n); hd = mix(br, gr, w); hd = mix(hd, rgb(60, 30, 16), ss(0.03, 0.012, np.abs(n - 0.562)) * 0.8)
        face = ss(-1.52, -1.66, p.y + 0.12 * np.sin(p.z * 9)); hd = mix(hd, pale, face); hd = mix(hd, rgb(40, 24, 16), gauss(p.ax - 0.27, 0.12) * gauss(p.z - 1.81, 0.075) * ss(-1.7, -1.85, p.y) * 0.95); hd = mix(hd, rgb(50, 32, 22), (p.z < 0.45) * 0.25)
        return p.layer(hd, ((HIDE2, pale * 0.9), (CLAW, p.horn(rgb(120, 84, 24), rgb(214, 172, 74), rgb(252, 232, 160))), (BONE, p.horn(rgb(140, 116, 80), rgb(224, 206, 168), rgb(252, 244, 222))), (FLESH, mix(rgb(70, 8, 8), rgb(176, 40, 34), p.noise(6.0)) * p.occ), (METAL, p.metal(rgb(70, 76, 84), rgb(196, 202, 208))), (GEM, rgb(170, 26, 22) * one(p)), (EYE, rgb(255, 150, 60) * one(p))))
    o.paint(paint, strength=0.5); crawler(o, [('legf', 1, 0), ('toef', -0.45, 0.1), ('legb', -1, 0), ('toeb', 0.4, 0.1)], ['tail'], idle=1.5, swing=26, bob=0.05, fall=0.62, lie=6, roll=34, spread=22, rear=12, lunge=0.55, sway=2)


@form
def maexxna():
    L = {'a': ((0.3, -0.5, 1.55), (1.0, -1.35, 2.35), (1.5, -2.15, 0.0)), 'b': ((0.36, -0.25, 1.55), (1.45, -0.6, 2.5), (2.35, -0.95, 0.0)), 'c': ((0.36, 0.02, 1.55), (1.5, 0.35, 2.5), (2.4, 0.7, 0.0)), 'd': ((0.3, 0.25, 1.55), (1.15, 1.15, 2.4), (1.75, 1.95, 0.0))}
    B = [('hips', (0, 0.1, 1.6), (0, -0.4, 1.6), 'root'), ('head', (0, -0.55, 1.55), (0, -1.0, 1.35), 'hips'), ('tail', (0, 0.35, 1.75), (0, 1.3, 2.3), 'hips')] + [(f'leg{n}.*', h, k, 'hips') for n, (h, k, f) in L.items()] + [(f'toe{n}.*', k, f, f'leg{n}.*') for n, (h, k, f) in L.items()]
    def flesh(bl, tb): bl((0, -0.12, 1.6), 0.4, 1.0, 1.25, 0.75); bl((0, -0.72, 1.48), 0.26, 1.05, 1.0, 0.9); tb((0, 0.2, 1.68), (0, 0.55, 1.9), 0.18, 0.22); bl((0, 0.95, 2.15), 0.62, 0.95, 1.2, 0.95, rot=rot(X_, 0.45)); bl((0, 1.4, 2.35), 0.36, 0.9, 1.2, 0.9)
    o = Own('maexxna', B, flesh, soft=['hips', 'head', 'tail'], voxel=0.024, ratio=0.13, ao=0.3); tg = o.tg
    for s, x in SIDES:
        for n, (h, k, f) in L.items():
            a, b, c = (V((q[0] * s, q[1], q[2])) for q in (h, k, f)); m1 = b.lerp(c, 0.24); d = (b - a).normalized(); out = V((b.x - a.x, b.y - a.y, 0)).normalized()
            o.path(curve([a, a.lerp(b, 0.5) + V((0, 0, 0.12)), b], 8), [0.12, 0.13, 0.12, 0.105, 0.1, 0.1, 0.12, 0.13], LEG, f'leg{n}.{x}', sides=8); tg(b, d * 0.6 + V((0, 0, 1)), 0.5, 0.1, LEG, f'toe{n}.{x}', bend=out, bendk=0.7); tg(a.lerp(b, 0.62) + V((0, 0, 0.12)), out * 0.2 + V((0, 0, 1)), 0.34, 0.075, LEG, f'leg{n}.{x}', bend=-out, bendk=0.6)
            o.path(curve([b, m1 + out * 0.05, b.lerp(c, 0.42)], 6), [0.13, 0.135, 0.13, 0.13, 0.15, 0.13], LEG, f'toe{n}.{x}', sides=8); tg(m1, out + V((0, 0, 0.7)), 0.4, 0.085, SHELL, f'toe{n}.{x}', bend=V((0, 0, 1)), bendk=0.8)
            o.path([b.lerp(c, t) for t in (0.4, 0.44, 0.6, 0.78, 0.82)], [0.09, 0.075, 0.06, 0.07, 0.085], BONE, f'toe{n}.{x}', sides=7); e = b.lerp(c, 0.8); o.path(curve([e, e.lerp(c, 0.45) + out * 0.06, c], 7), [0.1, 0.125, 0.12, 0.1, 0.075, 0.045, 0.004], SHELL, f'toe{n}.{x}', sides=7); tg(e, out * 0.8 + V((0, 0, 0.8)), 0.3, 0.075, SHELL, f'toe{n}.{x}', bend=V((0, 0, 1)), bendk=0.6)
        for i in range(3): o.ball((0.07 * s + 0.06 * i * s, -0.93 + 0.045 * i, 1.62 - 0.05 * (i % 2)), 0.036 - 0.005 * i, EYE, 'head', g=1, seg=8, rings=6)
        o.path(curve([(0.1 * s, -0.88, 1.4), (0.22 * s, -1.06, 1.3), (0.2 * s, -1.12, 1.1), (0.08 * s, -1.08, 0.92)], 9), [0.07, 0.085, 0.09, 0.085, 0.07, 0.055, 0.04, 0.02, 0.003], SHELL, 'head', sides=7); o.path(curve([(0.2 * s, -0.75, 1.45), (0.42 * s, -1.05, 1.55), (0.4 * s, -1.3, 1.2)], 8), [0.05, 0.055, 0.05, 0.05, 0.045, 0.04, 0.03, 0.004], LEG, 'head', sides=6)
        tg((0.2 * s, 1.35, 2.55), (0.5 * s, 0.5, 1), 0.42, 0.1, SHELL, 'tail', bend=V((0, -1, 0.3)), bendk=0.5); tg((0.36 * s, 0.75, 2.5), (0.7 * s, -0.1, 1), 0.3, 0.09, SHELL, 'tail'); tg((0.42 * s, 1.2, 2.0), (1 * s, 0.4, 0.1), 0.3, 0.09, SHELL, 'tail')
    tg((0, 1.7, 2.4), (0, 1, 0.1), 0.35, 0.12, SHELL, 'tail', bend=V((0, 0, -1)), bendk=0.8)
    def paint(p):
        bk = p.hide(rgb(16, 10, 16), rgb(54, 40, 52), rgb(116, 96, 110), 3.0) * p.occ; rd = p.hide(rgb(110, 14, 8), rgb(222, 60, 30), rgb(255, 146, 92), 3.0) * p.occ; a = np.arctan2(p.ax, p.z - 2.1 - 0.45 * (p.y - 0.95)); on = ss(0.45, 0.6, p.y); c = np.mod((p.y + 0.5 * p.z) * 2.1, 1); m = ss(0.12, 0.2, np.abs(a - 0.62)) * ss(0.1, 0.18, c) * ss(0.98, 0.9, c) * (a < 1.7); body = mix(bk, rd, m * on)
        lg = mix(bk, rd, ss(0.8, 1.0, p.g) * 0.35); return p.layer(body, ((LEG, lg), (SHELL, mix(p.horn(rgb(120, 14, 10), rgb(214, 56, 34), rgb(255, 150, 104)), bk, ss(0.3, 0.0, p.g) * 0.7)), (BONE, p.horn(rgb(140, 92, 30), rgb(226, 176, 88), rgb(255, 230, 160))), (EYE, rgb(255, 90, 40) * one(p))))
    o.paint(paint, strength=0.8); crawler(o, [('lega', 1, 0), ('toea', -0.6, 0.12), ('legb', -0.9, 0), ('toeb', 0.45, 0.12), ('legc', 0.9, 0), ('toec', -0.45, 0.12), ('legd', -1, 0), ('toed', 0.5, 0.12)], ['tail'], idle=2, swing=17, bob=0.05, fall=0.85, lie=0, roll=12, spread=16, rear=20, lunge=0.6, tamp=5)


@form
def unholyaxe():
    B = [('hips', (0, 0, 1.4), (0, 0, 2.0), 'root'), ('head', (0, 0, 2.0), (0, 0, 2.6), 'hips'), ('tail', (0, 0.15, 1.7), (0, 0.9, 1.6), 'hips')]
    def flesh(bl, tb): tb((0, 0, 0.55), (0, 0, 2.15), 0.055, 0.06, 14); [bl((0, 0, z), 0.085, 1, 1, 0.6) for z in (0.55, 0.95, 1.25, 1.55)]
    o = Own('unholyaxe', B, flesh, soft=['hips'], voxel=0.016, ratio=0.2, ao=0.25); tg = o.tg
    def plate(pts, th, pid, bone='head', g=(1.0, 0.3)):        # a slab in the plane x = 0, thinned to its outline
        c = V((0, sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))); n = len(pts); R = [V((0, y, z)) for y, z in pts]; I = [c.lerp(r, 0.72) for r in R]; vs = R + [i + V((th, 0, 0)) for i in I] + [i - V((th, 0, 0)) for i in I]
        o.bits.add(vs, [f for j in range(n) for f in ((j, (j + 1) % n, n + (j + 1) % n, n + j), ((j + 1) % n, j, 2 * n + j, 2 * n + (j + 1) % n))] + [tuple(range(n, 2 * n)), tuple(range(2 * n, 3 * n))[::-1]], pid, [g[0]] * n + [g[1]] * 2 * n, bone)
    # the great barbed blade before the haft, a hooked one behind, two spikes above
    plate([(-0.02, 2.0), (-0.34, 2.1), (-0.66, 2.5), (-0.74, 2.18), (-0.98, 2.22), (-0.86, 1.92), (-1.08, 1.72), (-0.84, 1.62), (-0.86, 1.28), (-0.6, 1.5), (-0.36, 1.66), (-0.02, 1.66)], 0.05, METAL); plate([(0.02, 1.98), (0.3, 2.02), (0.56, 2.3), (0.5, 1.92), (0.66, 1.6), (0.36, 1.72), (0.02, 1.7)], 0.045, METAL)
    [tg((0, y, 2.05), (0, d, 1), L, 0.085, METAL, 'head', flat=0.5, rings=6) for y, d, L in ((-0.1, -0.1, 1.05), (0.1, 0.12, 0.9))]; o.ball((0, 0, 1.86), (0.12, 0.15, 0.2), HIDE2, 'head', g=0.5); tg((0, 0, 0.55), (0, 0, -1), 0.3, 0.075, METAL, 'hips'); [o.ball((0.085 * s, -0.03, 1.9), (0.03, 0.045, 0.045), EYE, 'head', g=1) for s in (1, -1)]
    for i, (y, z) in enumerate(((-0.45, 2.02), (-0.62, 1.85), (-0.5, 1.7), (-0.32, 1.88))): [o.path([V((0.058 * s, y, z)), V((0.064 * s, y - 0.06, z + 0.07)), V((0.058 * s, y - 0.1, z - 0.03))], [0.016] * 3, GEM, 'head', sides=4) for s in (1, -1)]
    for k in range(7): u = (k - 3) / 3; tg((0.03 * (k % 3 - 1), 0.12, 1.7 + 0.16 * u), (0.25 * (k % 3 - 1), 1, 0.25 * u), 0.75 - 0.2 * abs(u), 0.13, FLESH, 'tail', bend=V((0.3 * (k % 2 - 0.5), 0, 0.6)), bendk=0.8, rings=7)
    def paint(p): return p.layer(p.hide(rgb(16, 12, 18), rgb(56, 44, 56), rgb(110, 92, 106), 6.0) * p.occ, ((METAL, mix(p.metal(rgb(96, 92, 104), rgb(240, 238, 244)), rgb(120, 110, 150), ss(0.35, 0.2, p.g) * 0.5)), (HIDE2, p.metal(rgb(60, 22, 34), rgb(190, 90, 96))), (GEM, rgb(150, 70, 255) * one(p)), (FLESH, mix(rgb(255, 214, 130), rgb(230, 30, 10), ss(0.0, 0.7, p.g))), (EYE, rgb(255, 120, 70) * one(p))))
    o.paint(paint, glow=(EYE, GEM, FLESH), strength=0.7)
    def swing(a, t): return {'tail': ([(Z_, rad(a * S(t))), (X_, rad(8 * S(t, 2)))], None)}
    idle = lambda t: merge(swing(12, t), {'hips': ([(X_, rad(6 * S(t))), (Z_, rad(12 * S(t, 1, 0.25)))], (0, 0, 0.09 * S(t)))}); run = lambda t: merge(swing(20, t), {'hips': ([(X_, rad(26 + 6 * S(t))), (Y_, rad(8 * S(t)))], (0, 0, 0.08 * S(t, 2)))})
    def bite(t): w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge(swing(10, t), {'hips': ([(X_, rad(-62 * w + 92 * h))], (0, 0.3 * w - 0.6 * h, 0.35 * w - 0.25 * h))})
    hit = lambda t: merge(swing(30, t), {'hips': ([(X_, rad(-24 * math.sin(math.pi * sm(t)))), (Z_, rad(40 * math.sin(math.pi * sm(t))))], (0, 0.2 * math.sin(math.pi * sm(t)), 0))}); death = lambda t: (lambda k: merge(swing(10 * (1 - k), t), {'hips': ([(X_, rad(88 * k)), (Z_, rad(50 * k))], (0, 0, -1.28 * k)), 'head': ([], None)}))(sm(t / 0.6) ** 1.6)
    o.clips(idle, run, bite, hit, death)


# ---- The four horsemen: one steed, four riders ----
RIDERS = {
    'horsemankor': dict(cloth=((28, 44, 10), (84, 116, 36), (156, 184, 84)), plate=((96, 54, 26), (214, 140, 84)), armour=((94, 44, 20), (206, 112, 56)), hair=((130, 54, 14), (226, 128, 46), (255, 196, 116)), fire=(150, 255, 40), gem=(40, 170, 60), skin=((130, 78, 60), (222, 160, 132), (250, 208, 180))),
    'horsemanbla': dict(cloth=((8, 26, 74), (30, 82, 170), (92, 150, 226)), plate=((62, 46, 76), (176, 146, 176)), armour=((40, 48, 70), (150, 164, 192)), hair=((20, 18, 30), (60, 56, 80), (116, 110, 140)), fire=(236, 120, 255), gem=(190, 50, 220), skin=((116, 74, 72), (208, 152, 140), (240, 200, 188))),
    'horsemanzel': dict(cloth=((80, 30, 18), (170, 86, 52), (226, 150, 104)), plate=((128, 84, 58), (246, 198, 156)), armour=((130, 118, 112), (250, 240, 230)), hair=((36, 22, 16), (90, 58, 42), (150, 106, 80)), fire=(190, 140, 255), gem=(110, 60, 200), skin=((130, 84, 66), (226, 172, 144), (252, 216, 192))),
    'horsemanriv': dict(cloth=((10, 14, 40), (44, 54, 112), (100, 116, 186)), plate=((58, 62, 90), (178, 186, 216)), armour=((34, 38, 62), (138, 148, 186)), hair=((120, 124, 144), (210, 214, 228), (252, 254, 255)), fire=(150, 220, 255), gem=(40, 190, 180), skin=((70, 74, 96), (150, 156, 180), (206, 212, 230))),
    'rivendere': dict(cloth=((26, 18, 44), (76, 60, 112), (138, 118, 172)), plate=((92, 62, 84), (226, 186, 206)), armour=((62, 46, 64), (182, 154, 176)), hair=((60, 58, 66), (122, 118, 126), (184, 180, 186)), fire=(255, 130, 190), gem=(40, 150, 150), skin=((84, 76, 88), (166, 156, 166), (220, 210, 216))),   # (the same rider, at Stratholme)
    'cavalier': dict(cloth=((30, 10, 10), (74, 26, 22), (122, 56, 44)), plate=((22, 22, 32), (92, 88, 104)), armour=((26, 24, 32), (112, 102, 110)), hair=((120, 100, 84), (212, 196, 176), (250, 240, 224)), fire=(214, 244, 255), gem=(210, 40, 30), skin=((70, 74, 96), (150, 156, 180), (206, 212, 230))),
    'attumen': dict(cloth=((84, 6, 8), (186, 24, 22), (240, 82, 60)), plate=((92, 50, 34), (224, 158, 116)), armour=((88, 48, 34), (218, 156, 118)), hair=((26, 24, 18), (62, 58, 40), (110, 104, 74)), fire=(214, 255, 70), gem=(210, 40, 30), skin=((70, 74, 96), (150, 156, 180), (206, 212, 230)))}   # (Karazhan's huntsman on Midnight)
def horseman(kind):
    C = {k: ([rgb(*c) for c in v] if isinstance(v[0], tuple) else rgb(*v)) for k, v in RIDERS[kind].items()}; KOR, BLA, ZEL, RIV = (kind == f'horseman{n}' for n in ('kor', 'bla', 'zel', 'riv')); CAV = kind in ('cavalier', 'attumen'); ATT = kind == 'attumen'; SK = PLATE if CAV else BONE   # (the Death Knight Cavalier's charger: a dark skull with no horns, a pale crest down its neck, its feet burning white)
    LF, LB = ((0.24, -0.72, 1.5), (0.26, -0.78, 0.85), (0.26, -0.74, 0.0)), ((0.26, 0.82, 1.5), (0.28, 0.98, 0.88), (0.28, 0.9, 0.0)); SEAT = V((0, 0.05, 1.98)); u = 0.86 if KOR else 0.92 if BLA else 1.0
    P = lambda x, y, z: SEAT + V((x, y, z)) * u
    B = [('hips', (0, 0.3, 1.6), (0, -0.4, 1.7), 'root'), ('head', (0, -0.95, 1.95), (0, -1.7, 2.3), 'hips'), ('tail', (0, 1.2, 1.75), (0, 1.7, 1.0), 'hips'), ('rider', P(0, 0, 0.05), P(0, 0, 0.7), 'hips'), ('riderarm', P(-0.3, 0, 0.72), P(-0.5, -0.2, 0.4), 'rider')] + [q for n, L in (('f', LF), ('b', LB)) for q in ((f'leg{n}.*', L[0], L[1], 'hips'), (f'toe{n}.*', L[1], L[2], f'leg{n}.*'))]
    def flesh(bl, tb):        # the horse alone; the rider is his own
        bl((0, -0.55, 1.62), 0.42, 0.95, 1.05, 1.1); bl((0, 0.0, 1.6), 0.4, 1.0, 1.3, 1.0); bl((0, 0.62, 1.66), 0.42, 1.0, 1.1, 1.0); tb((0, -0.8, 1.8), (0, -1.38, 2.45), 0.32, 0.17, 8, sx=0.8); tb((0, 1.0, 1.8), (0, 1.5, 1.5), 0.08, 0.06)
        for s in (1, -1): bl((0.2 * s, -0.68, 1.4), 0.24, 0.9, 1, 1.4); tb((0.25 * s, -0.75, 1.2), (0.26 * s, -0.78, 0.8), 0.13, 0.09); tb((0.26 * s, -0.78, 0.8), (0.26 * s, -0.74, 0.18), 0.08, 0.085); bl((0.24 * s, 0.75, 1.4), 0.28, 0.85, 1.05, 1.35); tb((0.27 * s, 0.85, 1.15), (0.28 * s, 1.0, 0.85), 0.15, 0.09); tb((0.28 * s, 1.0, 0.85), (0.28 * s, 0.9, 0.18), 0.085, 0.085)
    o = Own(kind, B, flesh, soft=['hips', 'head', 'tail'] + [f'{a}{n}.{x}' for a in ('leg', 'toe') for n in 'fb' for x in 'LR'], voxel=0.024, ratio=0.1, ao=0.3); tg = o.tg
    # the horse's skull: long and bare, two ringed horns sweeping up and back from the brow; a black mane
    H = V((0, -1.48, 2.42)); o.ball(H, (0.17, 0.22, 0.17), SK, 'head', g=0.7); o.path(curve([H + V((0, -0.05, 0.02)), H + V((0, -0.3, -0.18)), H + V((0, -0.5, -0.45)), H + V((0, -0.58, -0.62))], 9), [0.165, 0.165, 0.155, 0.14, 0.125, 0.11, 0.1, 0.09, 0.05], SK, 'head', sides=9, g0=0.8, g1=0.6); o.path(curve([H + V((0, 0.0, -0.15)), H + V((0, -0.2, -0.38)), H + V((0, -0.42, -0.68))], 7), [0.1, 0.1, 0.085, 0.075, 0.07, 0.06, 0.03], SK, 'head', sides=7, g0=0.3, g1=0.6)
    for s, x in SIDES:
        o.ball(H + V((0.13 * s, -0.17, -0.02)), (0.05, 0.075, 0.065), MOUTH, 'head', g=0); o.ball(H + V((0.15 * s, -0.18, -0.02)), (0.025, 0.035, 0.03), EYE, 'head', g=1); (not CAV) and o.path(curve([H + V((0.09 * s, -0.02, 0.12)), H + V((0.2 * s, 0.02, 0.42)), H + V((0.27 * s, 0.14, 0.78)), H + V((0.17 * s, 0.18, 1.12))], 16), [0.075 * (1 - 0.9 * (i / 15) ** 1.7) * (1 + 0.12 * (i % 2)) for i in range(16)], HORN_, 'head', sides=8); CAV and tg(H + V((0.1 * s, 0.05, 0.1)), (0.25 * s, 0.35, 1), 0.26, 0.07, SK, 'head')
        # barding: a deep cloth to the knee, over it plates; a horned skull on each shoulder and hip; hooves alight
        for y0, y1, z1 in ((0.2, 1.1, 1.25),) if CAV else ((-0.62, -0.08, 0.78), (0.2, 1.12, 0.72)):
            n, m_ = 9, 6; vs, gs, fs = [], [], []
            for i in range(n + 1):
                y = y0 + (y1 - y0) * i / n
                for j in range(m_ + 1): t = j / m_; z = 1.98 + (z1 + 0.09 * (i % 2) - 1.98) * t; vs.append(V(((0.16 + 0.34 * math.sin(min(1, t * 2.2) * math.pi / 2) + 0.05 * t + 0.02 * math.sin(i * 2.1) * t) * s, y, z))); gs.append(1 - t)
            k0 = len(vs); vs += [v - V((0.025 * s, 0, 0)) for v in vs]; gs += gs[:k0]; q_ = lambda i, j, s_=0: s_ * k0 + i * (m_ + 1) + j
            fs = [(q_(i, j), q_(i + 1, j), q_(i + 1, j + 1), q_(i, j + 1))[::s] for i in range(n) for j in range(m_)] + [(q_(i, j, 1), q_(i, j + 1, 1), q_(i + 1, j + 1, 1), q_(i + 1, j, 1))[::s] for i in range(n) for j in range(m_)]; o.bits.add(vs, fs, CLOTH, gs, 'hips')
        for y, w, L in ((-0.62, 0.34, 1.12), (0.42, 0.26, 0.6), (0.9, 0.26, 0.66)): tg((0.42 * s, y, 1.98), (0.2 * s, 0, -1), L, w, PLATE, 'hips', flat=0.25, rings=6, sides=8, profile=lambda t: 0.85 + 0.35 * t - 1.2 * t ** 4)
        for y, z, r in ((-0.74, 1.12, 0.17), (1.02, 1.4, 0.13)): c = V((0.65 * s, y, z)); ATT or skullat(o, c, r, 'hips', (0.8 * s, -0.6, 0)); [tg(c + V((0.02 * s, 0.09 * q, 0.07)), (0.4 * s, 0.8 * q, 0.6), 0.42, 0.075, BONE, 'hips', bend=V((0, 0, 1)), bendk=0.9) for q in (() if CAV else (1, -1))]
        for n, L in (('f', LF), ('b', LB)):
            c = V((L[2][0] * s, L[2][1], 0)); ATT and [tg(c + V((0.09 * math.cos(a), 0.09 * math.sin(a), 0.2)), (0.25 * math.cos(a), 0.25 * math.sin(a) + 0.2, 1), 0.42 + 0.1 * (k % 2), 0.1, FLESH, f'toe{n}.{x}', rings=5) for k, a in enumerate(np.linspace(0, TAU, 6)[:-1])]; lathe(o, c, (0, 0, 1), [(0, 0.02), (0.0, 0.2), (0.1, 0.23), (0.3, 0.13), (0.42, 0.11), (0.44, 0.05)] if ATT else [(0, 0.02), (0.0, 0.2), (0.1, 0.23), (0.3, 0.14), (0.72, 0.1), (0.78, 0.05)] if CAV else [(0, 0.02), (0.0, 0.23), (0.1, 0.215), (0.27, 0.13), (0.34, 0.1)], FLESH if CAV else CLAW, f'toe{n}.{x}', 9); CAV or o.ball(c + V((0, -0.17, 0.15)), (0.075, 0.05, 0.1), GEM, f'toe{n}.{x}', g=0.8); CAV or hoop(o, c + V((0, 0, 0.36)), (0, 0, 1), 0.1, 0.12, 0.045, PLATE, f'toe{n}.{x}', 9); [tg(c + V((0.17 * math.cos(a), 0.17 * math.sin(a), 0.16)), (0.5 * math.cos(a), 0.5 * math.sin(a) + 0.4, 1), (0.3 if CAV else 0.24) + 0.07 * (i % 2), 0.055, FLESH, f'toe{n}.{x}', rings=5) for i, a in enumerate(() if CAV else np.linspace(0, TAU, 6)[:-1])]
        o.path(curve([(0.13 * s, -1.75, 1.98), (0.32 * s, -1.0, 1.78), P(0.12 * s if not (BLA and False) else 0, -0.5, 0.35)], 12), [0.024] * 12, HIDE2, ['head', 'head', 'hips'], sides=5)
    lathe(o, (0, -0.98, 1.62), (0, -1, 0.15), [(-0.12, 0.5), (0.0, 0.42), (0.1, 0.2), (0.12, 0.0)], PLATE, 'hips', 10); tg((0, -1.04, 1.78), (0, -0.05, -1), 1.12, 0.42, PLATE, 'hips', flat=0.35, rings=6, profile=lambda t: 1 - t ** 3); o.ball((0, -1.17, 1.6), (0.075, 0.05, 0.11), GEM, 'hips', g=0.8)
    if ATT:      # Midnight: a horn on his brow and one on his nose, black hoops up the neck, the barding's red edge in long tatters, lit eyes
        tg(H + V((0, -0.2, 0.12)), (0, -0.75, 0.75), 0.55, 0.075, ARM_, 'head'); tg(H + V((0, -0.42, -0.1)), (0, -0.75, 0.5), 0.26, 0.06, ARM_, 'head'); [hoop(o, V((0, -0.9, 1.93)).lerp(V((0, -1.3, 2.36)), t), (0, -0.62, 0.72), 0.3 - 0.1 * t, 0.12, 0.05, HIDE2, 'head' if t > 0.4 else 'hips', 14) for t in (0.1, 0.5, 0.9)]
        for s, x in SIDES: o.ball(H + V((0.15 * s, -0.17, 0.0)), (0.045, 0.075, 0.06), EYE, 'head', g=1); [tg((0.46 * s, y, 1.42), (0.1 * s, 0, -1), 0.75 if k % 2 else 0.5, 0.12, CLOTH, 'hips', flat=0.25, rings=4) for k, y in enumerate(np.linspace(-0.95, 1.15, 13))]
        [tg((0.13 * k, -1.05 + 0.05 * abs(k), 1.4), (0, 0, -1), 0.8 - 0.14 * abs(k), 0.13, CLOTH, 'hips', flat=0.25, rings=4) for k in (-2, -1, 0, 1, 2)]
    if CAV: [tg(V((0, -0.66, 2.0)).lerp(V((0, -1.34, 2.66)), k / 7), (0, 0.62, 0.8), 0.46 + 0.1 * math.sin(math.pi * k / 7), 0.15, HAIR, 'head' if k > 2 else 'hips', flat=0.35, rings=6, profile=lambda t: 1 - t ** 5) for k in range(8)]
    for i in range(0 if CAV else 9): t = i / 8; c = V((0, -0.72, 2.02)).lerp(V((0, -1.36, 2.62)), t); [tg(c, (0.75 * q, 0.35, -0.5 + 0.2 * t), 0.52, 0.1, MANE_, 'head', flat=0.4, rings=6, bend=V((0, 0, -1)), bendk=0.7) for q in (1, -1)]
    for a in np.linspace(-0.5, 0.5, 5): tg((0.1 * a, 1.45, 1.55), (0.3 * a, 0.45, -1), 0.95, 0.11, MANE_, 'tail', flat=0.6, rings=6)
    o.ball((0, 0.4, 2.02), (0.27, 0.1, 0.24), HIDE2, 'hips', g=0.6); o.ball((0, -0.28, 2.04), (0.13, 0.09, 0.16), HIDE2, 'hips', g=0.6); o.ball((0, 0.06, 1.98), (0.3, 0.36, 0.09), HIDE2, 'hips', g=0.4)
    # ---- the rider ----
    def meta(name, fn, bone, pid, ratio=0.14, voxel=0.018):
        mb, mo = K.family(name, 0.022); fn(lambda c, r, *a, **k: K.blob(mb, P(*c), r * u, *a, **k), lambda a, b, r0, r1: K.tube(mb, P(*a), P(*b), r0 * u, r1 * u, 7)); q = K.to_mesh(mo, name, voxel=voxel, ratio=ratio, smooth_it=3)
        for v in q.data.attributes['pid'].data: v.value = pid
        K.rigid(q, bone); o.extra.append(q); return q
    fat = 1.28 if KOR else 0.76 if BLA else 1.0; HC = (0, -0.05, 1.02 if not KOR else 0.92)
    def trunk(bl, tb):
        bl((0, 0, 0.12), 0.19, 1.1 * fat, 0.95, 0.9); bl((0, 0, 0.36), 0.18, 1.05 * fat, 0.85, 1.2); bl((0, -0.01, 0.6), 0.2, 1.2 * fat, 0.85, 0.95); tb((0, -0.02, 0.7), (0, -0.04, 0.9), 0.08, 0.075); BLA and [bl((0.075 * s, -0.13, 0.58), 0.09) for s in (1, -1)]
        for s in (1, -1): bl((0.24 * s * fat ** 0.6, 0, 0.7), 0.11); tb((0.12 * s, 0, 0.1), (0.42 * s, -0.32, 0.0), 0.125, 0.105); tb((0.42 * s, -0.32, 0.0), (0.47 * s, -0.16, -0.5), 0.1, 0.085); bl((0.47 * s, -0.25, -0.55), 0.09, 0.9, 1.6, 0.6)
        tb((0.28 * fat ** 0.6, -0.02, 0.68), (0.42, -0.14, 0.42), 0.08, 0.068); tb((0.42, -0.14, 0.42), (0.14, -0.44, 0.36), 0.068, 0.055); bl((0.12, -0.49, 0.36), 0.07)
    meta('trunk', trunk, 'rider', LEG); aA, aB, aC = (-0.28 * fat ** 0.6, -0.02, 0.68), (-0.47, -0.08, 0.44), (-0.52, -0.38, 0.5); meta('arm', lambda bl, tb: (tb(aA, aB, 0.08, 0.068), tb(aB, aC, 0.068, 0.055), bl((-0.525, -0.44, 0.51), 0.072)), 'riderarm', LEG)
    hs = 1.12 if KOR else 0.98 if BLA else 1.05; h = lambda x, y, z: P(HC[0] + x * hs, HC[1] + y * hs, HC[2] + z * hs)
    def face(bl, tb):
        q = lambda x, y, z, r, *a, **k: bl((HC[0] + x * hs, HC[1] + y * hs, HC[2] + z * hs), r * hs, *a, **k); q(0, 0.02, 0.05, 0.125, 0.92, 1.05, 1.05); q(0, -0.05, -0.03, 0.095, 0.95, 0.95, 1.2); q(0, -0.075, -0.105, 0.05, 1.3, 0.95, 0.9); q(0, -0.12, 0.045, 0.04, 1.8, 0.7, 0.5); q(0, -0.145, -0.005, 0.024, 0.9, 1.1, 1.8)
        for s in (1, -1): q(0.047 * s, -0.135, 0.02, 0.026, 1.15, 0.8, 0.75, neg=True)
    fm = meta('face', face, 'rider', SKIN, ratio=0.24, voxel=0.0105); ft = K.surface([fm])
    for s in (1, -1): l = K.hit(ft, h(0.047 * s, -3, 0.018), V((0, 1, 0)))[0]; l and o.ball(l, (0.02, 0.01, 0.011), EYE, 'rider', g=1, seg=8, rings=5)
    for s, b in ((1, 'rider'), (-1, 'riderarm')):
        for i in range(2): o.ball(P((0.27 + 0.09 * i) * s * fat ** 0.5, 0, 0.76 - 0.07 * i), ((0.15 - 0.01 * i) * u, 0.17 * u, 0.08 * u), ARM_, b, turn=rot(Y_, (0.35 + 0.35 * i) * s), g=0.8 - 0.3 * i)
        ATT or skullat(o, P(0.34 * s * fat ** 0.5, -0.05, 0.86), (0.13 if KOR else 0.095) * u, b, (0.3 * s, -1, 0)); ATT or [tg(P((0.3 + 0.08 * q) * s, 0.02, 0.9), (0.3 * q * s + 0.3 * s, 0.1, 1), 0.26 * u, 0.05 * u, BONE, b, bend=V((0, 0, 1)), bendk=0.4) for q in (-1, 1)]
        a_, c_ = (P(0.42, -0.14, 0.42), P(0.17, -0.42, 0.36)) if s > 0 else (P(*aB), P(*aC)); lathe(o, a_, c_ - a_, [(0, 0.1 * u), (0, 0.13 * u), ((c_ - a_).length * 0.85, 0.085 * u), ((c_ - a_).length * 0.85, 0.06 * u)], ARM_, b, 10); a_, c_ = P(0.42 * s, -0.32, 0.04), P(0.47 * s, -0.17, -0.48); lathe(o, a_, c_ - a_, [(0, 0.09 * u), (-0.05, 0.14 * u), ((c_ - a_).length, 0.11 * u), ((c_ - a_).length, 0.08 * u)], ARM_, 'hips', 10); o.ball(P(0.47 * s, -0.26, -0.55), (0.09 * u, 0.17 * u, 0.07 * u), ARM_, 'hips')
        tg(P(0.16 * s, -0.12, 0.12), (0.7 * s, -0.55, -0.35), 0.4 * u, 0.15 * u, CLOTH, 'rider', flat=0.25, rings=5, profile=lambda t: 1 - t ** 4)
    lathe(o, P(0, 0, 0.2), (0, 0, 1), [(0, 0.17 * fat * u), (0, 0.225 * fat * u), (0.07, 0.225 * fat * u), (0.07, 0.17 * fat * u)], ARM_, 'rider', 14); (not BLA) and o.ball(P(0, -0.06, 0.58), (0.24 * fat * u, 0.17 * u, 0.2 * u), ARM_, 'rider', g=0.6, seg=14)
    for k in range(5): q = (k - 2) / 2; tg(P(0.13 * q, 0.17, 0.78), (0.22 * q, 0.42, -1), 1.05 * u, 0.15 * u, CLOTH, 'rider', flat=0.2, rings=7, bend=V((0, 0.8, 0)), bendk=0.5, profile=lambda t: 0.7 + 0.5 * t - 0.5 * t ** 5)
    hnd = P(-0.525, -0.44, 0.51); d = V((-0.22, -0.3, 1)).normalized(); haft = lambda a, b_, r: o.path([hnd + d * a, hnd + d * b_], [r, r], HIDE2, 'riderarm', sides=7)
    if KOR:
        o.ball(h(0, 0.02, 0.07), tuple(0.15 * hs * u * q for q in (1, 1.1, 1.05)), HAIR, 'rider', g=0.4, seg=14, rings=9); [tg(h(0.06 * q, -0.02, 0.18), (0.55 * q, 0.2, 1), 0.24, 0.05, HAIR, 'rider') for q in (-1.5, -0.7, 0, 0.7, 1.5)]
        for i in range(3): [tg(h(0.1 * math.sin(a), -0.05 - 0.085 * math.cos(a), -0.06 - 0.03 * i), (0.35 * math.sin(a), -0.45, -1), 0.5 * (0.6 + 0.4 * math.cos(a)), 0.085, HAIR, 'rider', flat=0.6, bend=V((0, 0.3, -1)), bendk=0.4) for a in np.linspace(-1.2, 1.2, 7)]
        haft(-0.2, 0.72, 0.03); c = hnd + d * 0.85; o.ball(c, (0.16, 0.16, 0.19), BONE, 'riderarm', g=0.6); [tg(c + V((math.cos(a), math.sin(a), 0)) * 0.1, (math.cos(a), math.sin(a), 0.2), 0.16, 0.055, METAL, 'riderarm', rings=4) for a in np.linspace(0, TAU, 7)[:-1]]
    elif BLA:
        o.ball(h(0, 0.03, 0.05), tuple(0.158 * hs * u * q for q in (1, 1.08, 1.12)), CLOTH, 'rider', g=0.4, seg=16, rings=10); o.ball(h(0, -0.085, -0.055), (0.095 * u, 0.075 * u, 0.055 * u), CLOTH, 'rider', g=0.7); o.ball(h(0, -0.1, 0.022), (0.1 * u, 0.056 * u, 0.024 * u), SKIN, 'rider', g=0.6); [o.ball(h(0.045 * s, -0.15, 0.022), 0.014, EYE, 'rider', g=1, seg=7, rings=4) for s in (1, -1)]
        [tg(h(0.1 * s, 0.02, 0.14), (0.8 * s, 0.1, 0.75), 0.24, 0.05, METAL, 'rider', bend=V((0, 0, 1)), bendk=0.8) for s in (1, -1)]; tg(h(0, 0.0, 0.18), (0, 0.2, 1), 0.3, 0.1, BONE, 'rider', flat=0.5, bend=V((0, 1, 0)), bendk=0.4); hoop(o, h(0, 0.02, 0.1), (0, 0.15, 1), 0.15 * u, 0.045, 0.02, METAL, 'rider', 16); haft(-0.35, 0.5, 0.024); skullat(o, hnd + d * 0.58, 0.085, 'riderarm'); [tg(hnd + d * 0.6 + V((0.07 * q, 0, 0)), (0.8 * q, 0, 0.6), 0.22, 0.04, METAL, 'riderarm', bend=V((0, 0, 1)), bendk=1.0) for q in (1, -1)]
    elif ZEL:
        o.ball(h(0, 0.03, 0.08), tuple(0.146 * hs * u * q for q in (1, 1.1, 1)), HAIR, 'rider', g=0.4, seg=14, rings=9); [tg(h(0.1 * math.sin(a), 0.03 - 0.1 * math.cos(a), 0.0), (0.2 * math.sin(a), 0.1, -1), 0.3, 0.07, HAIR, 'rider', flat=0.6) for a in np.linspace(1.1, TAU - 1.1, 9)]; hoop(o, h(0, 0.02, 0.1), (0, 0.15, 1), 0.142 * u, 0.055, 0.022, ARM_, 'rider', 16)
        for s in (1, -1): [tg(h(0.13 * s, 0.0 + 0.045 * k, 0.1), (0.35 * s, 0.25 + 0.35 * k, 1), 0.52 - 0.1 * k, 0.065, ARM_, 'rider', flat=0.3, rings=6) for k in range(4)]
        haft(-0.3, 0.62, 0.026); c = hnd + d * 0.7; skullat(o, c, 0.1, 'riderarm'); [tg(c + V((0.08 * q, 0, 0.03)), (0.9 * q, 0, 0.5), 0.26, 0.05, METAL, 'riderarm', bend=V((0, 0, 1)), bendk=1.0) for q in (1, -1)]; tg(c + d * 0.08, d, 0.3, 0.05, METAL, 'riderarm')
    elif ATT:    # a bronze helm with horns out and up, a black crest with a skull on it, all below the eyes in a red scarf that falls over his breast
        o.ball(h(0, 0.02, 0.06), tuple(0.158 * hs * u * q for q in (1, 1.1, 1.1)), ARM_, 'rider', g=0.6, seg=16, rings=10); o.ball(h(0, -0.1, 0.018), (0.115 * u, 0.066 * u, 0.034 * u), MOUTH, 'rider', g=0); [o.ball(h(0.05 * s, -0.165, 0.02), (0.03, 0.012, 0.014), EYE, 'rider', g=1, seg=8, rings=5) for s in (1, -1)]; o.ball(h(0, -0.055, -0.07), (0.135 * u, 0.12 * u, 0.09 * u), CLOTH, 'rider', g=0.6); hoop(o, h(0, 0.02, 0.09), (0, 0.12, 1), 0.165 * u, 0.05, 0.02, CLOTH, 'rider', 16)
        lathe(o, h(0, 0.02, -0.1), (0, -0.12, -1), [(0, 0.12 * u), (0.05, 0.18 * u), (0.18, 0.25 * u), (0.26, 0.2 * u)], CLOTH, 'rider', 16); tg(h(0, -0.13, -0.16), (0, -0.2, -1), 0.46, 0.34, CLOTH, 'rider', flat=0.25, rings=6, profile=lambda t: 1 - t ** 3); [tg(h(0.14 * s, 0.02, 0.09), (1.0 * s, 0, 0.1), 0.42, 0.08, ARM_, 'rider', bend=V((0, 0, 1)), bendk=1.1) for s in (1, -1)]; tg(h(0, 0.01, 0.17), (0, 0.1, 1), 0.3, 0.12, HIDE2, 'rider', flat=0.5, rings=6, profile=lambda t: 1 - 0.5 * t if t < 0.8 else 3 * (1 - t)); skullat(o, h(0, -0.06, 0.26), 0.05 * u, 'rider')
        haft(-0.4, 0.75, 0.026); [tg(hnd + d * 0.6 + V((0, 0, 0)), (0.9 * q, -0.2 * q, 0.35), 0.4, 0.17, METAL, 'riderarm', flat=0.25, bend=d, bendk=0.3) for q in (1, -1)]; tg(hnd + d * 0.7, d, 0.42, 0.07, METAL, 'riderarm', flat=0.4)
    elif kind == 'rivendere':    # bareheaded: cropped pale hair, a dark band at the brow, a scarf to the nose; a broad pale blade cut with red
        o.ball(h(0, 0.035, 0.075), tuple(0.138 * hs * u * q for q in (1, 1.1, 1.05)), HAIR, 'rider', g=0.5, seg=14, rings=9); hoop(o, h(0, 0.01, 0.09), (0, 0.1, 1), 0.142 * u, 0.03, 0.014, HIDE2, 'rider', 16); o.ball(h(0, -0.075, -0.085), (0.115 * u, 0.1 * u, 0.075 * u), CLOTH, 'rider', g=0.5); lathe(o, h(0, 0.02, -0.12), (0, -0.05, -1), [(0, 0.11 * u), (0.05, 0.16 * u), (0.14, 0.2 * u), (0.18, 0.15 * u)], CLOTH, 'rider', 14)
        haft(-0.24, 0.1, 0.03); tg(hnd + d * 0.08, d, 1.6, 0.13, METAL, 'riderarm', flat=0.22, rings=9, profile=lambda t: (1.15 if t < 0.12 else 0.85 - 0.1 * t if t < 0.75 else 3.1 * (1 - t))); [o.ball(hnd + d * (0.35 + 0.2 * k), (0.026, 0.045, 0.07), FLESH, 'riderarm', g=0.8) for k in range(4)]; [tg(hnd + d * 0.12, (q, 0, 0.4), 0.26, 0.055, METAL, 'riderarm', bend=V((0, 0, 1)), bendk=0.6) for q in (1, -1)]; o.ball(hnd - d * 0.26, 0.055, BONE, 'riderarm')
    else:
        o.ball(h(0, 0.02, 0.07), tuple(0.156 * hs * u * q for q in (1, 1.1, 1.05)), ARM_, 'rider', g=0.6, seg=16, rings=10); o.ball(h(0, -0.09, -0.06), (0.1 * u, 0.08 * u, 0.085 * u), CLOTH, 'rider', g=0.4); CAV and skullat(o, h(0, -0.03, 0.05), 0.15 * u, 'rider'); [tg(h(0.13 * s, 0.03, 0.1), (0.7 * s, 0.2, 0.8), 0.46 if CAV else 0.22, 0.075 if CAV else 0.045, HORN_ if CAV else METAL, 'rider', bend=V((0, 0, 1)), bendk=0.8) for s in (1, -1)]; CAV or [tg(h(0.11 * math.sin(a), 0.03 - 0.11 * math.cos(a), -0.02), (0.25 * math.sin(a), 0.25, -1), 0.5, 0.075, HAIR, 'rider', flat=0.6) for a in np.linspace(1.2, TAU - 1.2, 9)]
        haft(-0.22, 0.1, 0.026); tg(hnd + d * 0.08, d, 1.45, 0.075, METAL, 'riderarm', flat=0.25, rings=8, profile=lambda t: 1 - 0.35 * t if t < 0.9 else 0.68 * (1 - t) / 0.1); [tg(hnd + d * 0.1, (q, 0, 0.3), 0.2, 0.045, BONE, 'riderarm') for q in (1, -1)]; o.ball(hnd - d * 0.24, 0.05, BONE, 'riderarm')
    def paint(p):
        hide = p.fur(rgb(18, 18, 10), rgb(62, 58, 40), rgb(118, 112, 82)) if ATT else p.fur(rgb(10, 10, 16), rgb(44, 42, 56), rgb(96, 94, 112)); cl = p.hide(*C['cloth'], 4.0) * p.occ; cl = mix(cl, C['plate'][1], ss(0.14, 0.08, p.g) * 0.7); pl = p.metal(*C['plate']); pl = mix(pl, C['plate'][0] * 0.6, ss(0.04, 0.012, np.abs(0.5 + 0.5 * np.sin(p.noise(3.0, 2, 4) * 24) - 0.5)) * 0.5); ar = p.metal(*C['armour']); bn = p.horn(rgb(124, 104, 92), rgb(222, 206, 190), rgb(255, 250, 240)) if kind != 'rivendere' else p.horn(rgb(110, 78, 90), rgb(206, 172, 178), rgb(248, 226, 226)); fc = p.hide(*C['skin'], 6.0) * p.occ; f = ss(0.1, 0.5, p.front); e = h(0.047, 0, 0.022); fc = mix(fc, C['skin'][0] * 0.4, gauss(p.ax - e.x, 0.034 * u) * gauss(p.z - e.z, 0.022 * u) * f * 0.8)
        return p.layer(hide, ((LEG, ar * 0.62), (CLOTH, cl), (PLATE, pl), (ARM_, ar), (BONE, bn), (HORN_, p.horn(rgb(52, 40, 44), rgb(134, 112, 104), rgb(214, 194, 176), 70)), (MANE_, p.fur(rgb(8, 10, 14), rgb(34, 40, 46), rgb(82, 94, 100))), (HAIR, p.fur(*C['hair'])), (SKIN, fc), (HIDE2, p.hide(rgb(12, 10, 12), rgb(38, 32, 36), rgb(88, 78, 82)) * p.occ if ATT else p.hide(rgb(28, 18, 16), rgb(86, 58, 46), rgb(140, 104, 82)) * p.occ), (CLAW, p.horn(rgb(120, 100, 100), rgb(210, 194, 190), rgb(250, 244, 240))), (METAL, p.metal(rgb(70, 74, 88), rgb(216, 220, 232))), (MOUTH, rgb(18, 12, 18) * one(p)), (GEM, mix(C['gem'] * 0.5, np.minimum(C['gem'] * 1.5, 1), p.g)), (FLESH, mix(np.minimum(C['fire'] * 1.0 + 0.25, 1), C['fire'], ss(0.0, 0.6, p.g))), (EYE, np.minimum(C['fire'] + 0.2, 1) * one(p))))
    o.paint(paint, glow=(EYE, FLESH), strength=0.75); R = [('legf', 1, 0), ('toef', -0.6, 0.14), ('legb', -1, 0), ('toeb', 0.6, 0.14)]
    crawler(o, R, ['tail'], idle=1.5, swing=30, bob=0.06, fall=1.0, lie=0, roll=62, spread=0, rear=24, lunge=0.45, sway=1.5, tamp=9)
    # (his own swing over the horse's plunge)
    OB.key('Bite', lambda t: {'riderarm': (X_, -58 * float(ss(0.0, 0.3, t)) + 118 * float(ss(0.3, 0.46, t)) - 60 * float(ss(0.55, 1, t))), 'rider': (X_, 16 * float(ss(0.28, 0.45, t)) - 16 * float(ss(0.55, 1, t)))}, 1); OB.key('Idle', lambda t: {'riderarm': (X_, 5 * S(t)), 'rider': (X_, 2 * S(t, 1, 0.2))}); OB.key('Run', lambda t: {'riderarm': (X_, 9 * S(t, 2)), 'rider': (X_, 8 + 3 * S(t, 2))}, 1)
HORN_, MANE_, ARM_ = 29, 30, 31
import outkit as OB
for _n in RIDERS: FORMS[_n] = (lambda n: lambda: horseman(n))(_n)


if __name__ == '__main__':      # (the clips are keyed before the export, so finish() waits for them)
    done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k)); FORMS[sys.argv[-1]](); N.finish = fin; [fin(*a, **k) for a, k in done]
