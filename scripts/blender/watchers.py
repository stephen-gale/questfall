# The four Watchers of the Vault of Archavon, the titans' giants (Man, outkit.py; karafolk.py's kit): broad as they're tall, heads sunk
# between boulder shoulders, a great beard, forearms and boots like barrels. Each his own stuff, on one stance:
#
#   archavon   grey stone cloaked in blue-black rock with blue crystal in it, a beard of tan stone leaves, a belt of carved wooden wheels
#              with stones hung from it, jagged fists, skulls crushed round his feet
#   emalon     bronze-green iron, cracked: a hood, square shoulders with three spikes each, plaited beard to the knee with a weight on
#              its end, a kilt of plate, bell cuffs, blue runes alight at the belt and shins
#   koralon    a furnace: a riveted pot of a helm with a chimney, blue-grey whiskers swept out to the shoulders, a red scaled mantle, a
#              belly of red-hot plate hung with chains, spiked fists, furred boots
#   toravon    two great horns, a beard of ice, a sewn hide mantle, a belt of shields, a cannon of ice on his right arm, a grating
#              strapped to the left shin
#
#   python scripts/blender/watchers.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from karafolk import *
from karafolk import C3, HR3, MT, GEM, FORMS as _K, coated, slab, sym, links, curve_, visage, facepaint, hornat, skullat
from outraids import block
_K.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f


def giant(name, **q):
    return Man(KK, OUT, name, **{**dict(leg=2.95, sh=0.52, arm=1.68, w=1.42, ak=1.55, lk=1.3, hk=2.3, fk=1.35, waist=1.12, belly=0.25, hump=0.5, wide=2.0, spine=1.0, toes=0, fingers=3, bend={'spine': 3, 'chest': 8, 'head': -10}, body_ratio=0.09), **q})
def rock(m, c, r, bone, pid=PLATE, n=6, seed=1, squash=(1, 1, 1)):      # a hewn boulder
    q = random.Random(seed); c = V(c); vs, fs, gs = [], [], []; J = [0.85 + 0.3 * q.random() for _ in range(n)]; A = [math.tau * (k + 0.3 * q.random()) / n + seed for k in range(n)]
    rows = [[c + V((math.cos(a) * w * j * squash[0], math.sin(a) * w * j * squash[1], (z + 0.2 * q.uniform(-1, 1)) * squash[2])) * r for a, j in zip(A, J)] for z, w in ((-0.85, 0.66), (-0.4, 1.0), (0.4, 0.95), (0.85, 0.55))]
    for j in range(3):
        for k in range(n): a, b = rows[j], rows[j + 1]; fs.append(tuple(len(vs) + i for i in range(4))); vs += [a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]]; gs += [0.3 + 0.5 * q.random()] * 4
    for R_, o in ((rows[3], 1), (rows[0], -1)): fs.append(tuple(range(len(vs), len(vs) + n))[::o]); vs += R_; gs += [0.85 if o > 0 else 0.25] * n
    m.bits.add(vs, fs, pid, gs, bone)
def leaves(m, L, w, rows=5, pid=HAIR, wide=1.35, out=0.0):      # a beard of overlapping blades, short at the cheeks and long at the chin
    for i in range(rows):
        n = max(3, 8 - i); f = i / max(1, rows - 1)
        for k in range(n):
            a = (-wide + 2 * wide * k / (n - 1)) * (1 - 0.55 * f); p = m.hp(0.12 * math.sin(a), -0.07 - 0.1 * math.cos(a) - 0.015 * i - out * f, -0.05 - L * 0.55 * f / m.hs)
            m.tg(p, (0.25 * math.sin(a), -0.35, -1), L * (0.42 + 0.2 * math.cos(a)), w, pid, 'head', part=m.hair, flat=0.45, sides=5, rings=4, bend=V((0, 0.3, -1)), bendk=0.4, profile=lambda t: (0.6 + 1.6 * t) if t < 0.25 else 1 - 1.2 * (t - 0.25) ** 1.3)
    for s in (1, -1): m.tg(m.hp(0.015 * s, -0.19, -0.05), (0.9 * s, -0.25, -0.5), 0.34 * m.hs, w * 0.8, pid, 'head', part=m.hair, flat=0.5, bend=V((0.2 * s, 0, -1)), bendk=0.7, rings=6)
def boots(m, pid, k=1.0):
    for s, x in SIDES:
        f = bh(f'foot.{x}'); m.ball((f.x + 0.02 * s, f.y - 0.12, 0.12), (0.24 * k, 0.36 * k, 0.15), pid, f'foot.{x}', g=0.4, seg=14); m.ball((f.x + 0.02 * s, f.y - 0.3, 0.1), (0.21 * k, 0.2 * k, 0.12), pid, f'foot.{x}', g=0.6, seg=12)
def rune(m, c, d, r, bone, mark=1):      # a ring of light with a stroke or two in it
    c, d = V(c), V(d).normalized(); u = d.cross(V((0, 0, 1))).normalized(); v = u.cross(d)
    ring(m.bits, c, d, r, 0.02, r * 0.12, GLOW, bone, sides=18)
    for (a, b), (e, f) in (((-0.45, 0.4), (0.3, 0.45)), ((0.3, 0.45), (-0.2, -0.45)), ((-0.2, -0.45), (0.45, -0.3)))[:2 + mark]: m.tg(c + (u * a + v * b) * r, (u * (e - a) + v * (f - b)), r * math.hypot(e - a, f - b), r * 0.12, GLOW, bone, sides=4, rings=3, profile=lambda t: 1)
def cracks(b, k=5.0, w=0.03): return ss(w, w * 0.3, np.abs(b.noise(k, 3, 5) - 0.5)) + 0.7 * ss(w, w * 0.3, np.abs(b.noise(k * 1.7, 2, 11) - 0.5))
one = lambda b: np.ones((*b.occ.shape[:2], 1))


@form
def stonewatcher():
    m = giant('Stonewatcher'); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.75, at=(0, -0.2, 0.2), brow=1.6, jaw=1.1, eye=(0.026, 0.012, 0.014), nose=1.2); hp = m.hp; leaves(m, 0.62, 0.13, rows=5)
    m.ball(hp(0, 0.05, 0.11), (0.25, 0.25, 0.2), PLATE, 'head', g=0.4); [tg(hp(0.09 * q, 0.02, 0.19), (0.35 * q, 0.1, 1), 0.24, 0.1, PLATE, sides=4, rings=3) for q in (-1, 0.2, 1)]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); q = random.Random(4 + s)
        # the cloak of rock: slabs heaped over the shoulders and down the back, crystal between
        for i, (a, y, z, r) in enumerate(((0.0, 0.0, 0.22, 0.34), (0.22, -0.05, 0.1, 0.28), (-0.2, -0.16, 0.12, 0.26), (-0.12, 0.24, 0.16, 0.34), (0.2, 0.22, 0.02, 0.26), (-0.24, 0.3, -0.18, 0.3))): rock(m, u + V((a * s, y, z)), r, 'chest' if i != 1 else f'upperarm.{x}', seed=i + 9 * s, squash=(1, 0.9, 0.7))
        for a, y, z, L in ((0.06, -0.08, 0.42, 0.34), (0.26, 0.04, 0.3, 0.36), (-0.14, 0.1, 0.4, 0.3)): tg(u + V((a * s, y, z)), (0.5 * s, 0.1, 1), L, 0.09, PLATE, 'chest', sides=5, rings=3)
        for a, y, z in ((0.14, -0.26, 0.2), (0.34, -0.12, 0.02), (-0.06, -0.3, -0.02)): tg(u + V((a * s, y, z)), (0.4 * s, -1, 0.7), 0.15, 0.045, GEM, 'chest', sides=5, rings=3)
        c0, d, r = m.on(f'lowerarm.{x}', 0.3)
        for i in range(9): a = math.tau * i / 5; t = 0.18 + 0.34 * (i // 3); c, d, r = m.on(f'lowerarm.{x}', t); e = d.cross(V((0, 1, 0))).normalized(); w = e * math.cos(a) + d.cross(e) * math.sin(a); rock(m, c + w * (r + 0.02), 0.19, f'lowerarm.{x}', seed=i + 20, squash=(1, 1, 1.1))
        for t, a in ((0.2, 0.3), (0.45, -0.3), (0.7, 0.2), (0.55, 0.9)): c, d, r = m.on(f'lowerarm.{x}', t); tg(c + V((r * s, a * 0.12, 0)), (1 * s, a, 0.15), 0.32, 0.1, PLATE, f'lowerarm.{x}', sides=4, rings=3)
        c, d, r = m.on(f'lowerarm.{x}', 0.05); ring(m.bits, c, d, r + 0.12, 0.05, 0.03, LEATHER, f'lowerarm.{x}', sides=12); tg(c + V((0.05 * s, -r - 0.14, -0.04)), (0, -1, 0.6), 0.12, 0.04, GEM, f'lowerarm.{x}', sides=5, rings=3)
        # legs of stone: a slab at the thigh, boulders round the shin, crushed skulls under foot
        k = bh(f'lowerleg.{x}'); f = bh(f'foot.{x}'); rock(m, bh(f'upperleg.{x}').lerp(k, 0.55) + V((0.05 * s, -0.12, 0)), 0.26, f'upperleg.{x}', HEAD, seed=3, squash=(1, 0.8, 1.2))
        for i in range(7): a = math.tau * i / 7; rock(m, V((k.x + 0.17 * math.cos(a), k.y + 0.17 * math.sin(a), k.z * (0.95 if i % 2 else 0.55))), 0.2, f'lowerleg.{x}', seed=i + 40)
        ring(m.bits, V((k.x, k.y, k.z * 0.7)), V((0, 0.1, 1)), 0.33, 0.05, 0.035, LEATHER, f'lowerleg.{x}', sides=12); tg(V((k.x + 0.05 * s, k.y - 0.34, k.z * 0.8)), (0.2 * s, -1, 0.5), 0.13, 0.045, GEM, f'lowerleg.{x}', sides=5, rings=3)
        rock(m, V((f.x + 0.02 * s, f.y - 0.12, 0.12)), 0.36, f'foot.{x}', seed=60, squash=(0.9, 1.15, 0.4), n=8)
        for i in range(3): tg(V((f.x + (0.14 * i - 0.12) * s, f.y - 0.36, 0.16)), (0.2 * (i - 1) * s, -0.8, 0.8), 0.2, 0.08, PLATE, f'foot.{x}', sides=4, rings=3)
        for i in range(7): a = -0.2 - math.pi * i / 6 * 0.9; c = V((f.x + 0.02 * s + 0.34 * math.cos(a), f.y - 0.12 + 0.42 * math.sin(a), 0.07)); m.ball(c, (0.062, 0.07, 0.066), BONE, f'foot.{x}', g=0.7, seg=8, rings=6); [m.ball(c + V((0.026 * q * 1 + 0.045 * math.cos(a), 0.055 * math.sin(a), 0.008)), (0.017, 0.017, 0.02), MOUTH, f'foot.{x}', seg=6, rings=4) for q in (-1, 1)]
    # the belt: wheels of carved wood on red cord, cut stones hung from them
    m.belt(0.02, 0.2, PLATE, th=0.08); m.belt(0.16, 0.06, LEATHER, th=0.1)
    for a, r, dz in ((0.0, 0.25, 0.1), (0.75, 0.15, 0.1), (-0.75, 0.15, 0.08), (0.42, 0.15, 0.34)):
        p, q = m.at(a, HP.z + dz)
        if p is None: continue
        p = p + q * 0.12; ring(m.bits, p, q, r * 0.68, 0.1, r * 0.34, TRIM, 'hips', sides=8); ring(m.bits, p + q * 0.03, q, r * 0.4, 0.08, r * 0.1, LEATHER, 'hips', sides=8); e = V((q.y, -q.x, 0)); [m.tg(p + q * 0.06 + (e * math.cos(b) + V((0, 0, 1)) * math.sin(b)) * r * 0.42, (e * math.cos(b) + V((0, 0, 1)) * math.sin(b)), r * 0.55, r * 0.09, LEATHER, 'hips', sides=4, rings=3, profile=lambda t: 1) for b in np.linspace(0, math.tau, 9)[:-1]]
    for a, L in ((-0.6, 0.3), (-0.15, 0.36), (0.3, 0.46), (0.7, 0.26)):
        p, q = m.at(a, HP.z - 0.02); p = p + q * 0.14 if p is not None else None
        if p is not None: pipe(m, [p, p + V((0, 0, -L * 0.5)), p + V((0, 0, -L))], lambda t: 0.014, LEATHER, 'hips', sides=5); tg(p + V((0, 0, -L + 0.03)), (0, 0, -1), 0.22, 0.07, HEAD, 'hips', sides=5, rings=4, profile=lambda t: 0.5 + 2 * t if t < 0.25 else 1.33 * (1 - t))
    def paint(b):
        cr = cracks(b); st = C3(b, ((64, 60, 60), (142, 136, 130), (206, 200, 190)), 3.0); st = mix(st, rgb(46, 42, 46), np.clip(cr, 0, 1) * 0.7); dk = C3(b, ((18, 20, 34), (52, 56, 80), (112, 120, 150)), 3.0); dk = mix(dk, rgb(14, 14, 24), np.clip(cr, 0, 1) * 0.6); wd = C3(b, ((78, 40, 20), (168, 104, 56), (224, 166, 104)), 6.0)
        bd = C3(b, ((104, 76, 50), (196, 164, 120), (246, 224, 184)), 4.0)
        return b.layer(st, ((LEGS, st), (HEAD, mix(st, facepaint(b, m, st, rgb(90, 80, 74), rgb(120, 90, 80)), 0.7)), (HAIR, bd), (PLATE, dk), (TRIM, wd), (LEATHER, C3(b, ((60, 14, 12), (128, 40, 30), (180, 80, 60)))), (BONE, b.horn(rgb(110, 92, 64), rgb(220, 204, 166), rgb(250, 242, 218))), (MOUTH, rgb(18, 14, 14) * one(b)), (GEM, rgb(70, 120, 255) * one(b)), (EYE, rgb(110, 190, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.74, glow=[EYE, GEM], strength=0.8)


@form
def stormwatcher():
    m = giant('Stormwatcher', arm=1.66, sh=0.47); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.75, at=(0, -0.16, 0.26), brow=1.4, jaw=1.1, eye=(0.026, 0.012, 0.014), nose=1.1); hp = m.hp; leaves(m, 0.34, 0.12, rows=4)
    # the hood; a plait from the chin to the knee, a weight on its end, two lesser beside it
    K.lathe(m.bits, hp(0, 0.07, -0.16), V((0, -0.1, 1)), [(0, 0.3), (0.2, 0.33), (0.42, 0.31), (0.58, 0.2), (0.66, 0.0)], PLATE, 'head', sides=10); [tg(hp(0.13 * q, -0.1, 0.0), (-0.1 * q, -0.15, 1), 0.36, 0.09, PLATE, rings=5, bend=V((-1.0 * q, 0, 0.3)), bendk=1.0) for q in (-1, 1)]
    def plait(P, r, pid=HAIR, bones=('head', 'chest', 'spine', 'hips')):
        n = max(4, int(sum((V(b) - V(a)).length for a, b in zip(P, P[1:])) / (r * 1.05))); Q = [curve_([V(p) for p in P], i / (n - 1)) for i in range(n)]
        for i, c in enumerate(Q[:-1]): bn = bones[min(len(bones) - 1, int(i / n * len(bones)))]; [m.ball(c + V((0.32 * r * q, 0, 0)), (r * 0.78, r * 0.72, r * 0.8), pid, bn, g=0.6, seg=8, rings=6) for q in ((-1, 1) if i % 2 else (1, -1))]
        ring(m.bits, Q[-1], (Q[-1] - Q[-2]).normalized(), r * 0.6, r * 0.9, r * 0.5, LEATHER, bones[-1], sides=8); tg(Q[-1] + V((0, 0, -r * 0.3)), (0, 0, -1), r * 3.6, r * 1.3, METAL, bones[-1], sides=6, rings=5, profile=lambda t: 0.55 + 1.5 * t if t < 0.3 else 1 if t < 0.8 else 1 - 3 * (t - 0.8))
    fr = lambda x, z, o: (m.front(x, z) or V((x, -0.4, z))) + V((0, -o, 0))
    plait([hp(0, -0.2, -0.36), fr(0, CH.z + 0.02, 0.18), fr(0.02, SP.z, 0.2), fr(0.05, HP.z + 0.1, 0.24), fr(0.05, HP.z - 0.2, 0.28)], 0.12)
    for s in (1, -1): plait([hp(0.13 * s, -0.12, -0.22), fr(0.2 * s, CH.z - 0.02, 0.1), fr(0.22 * s, SP.z + 0.05, 0.1)], 0.055, bones=('head', 'chest', 'chest'))
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); X = V((0.86 * s, 0, 0.5)).normalized(); Y = V((0, 1, 0))
        block(m, u + V((0.04 * s, 0, 0.2)), (0.62, 0.62, 0.2), X.cross(Y) * 0 + V((0.9 * s, 0, -0.44)).normalized(), Y, PLATE, 'chest', 0.8); block(m, u + V((0.18 * s, 0, 0.04)), (0.5, 0.66, 0.26), V((0.75 * s, 0, -0.66)).normalized(), Y, PLATE, f'upperarm.{x}', 0.86)
        for i, (a, y) in enumerate(((-0.04, -0.18), (0.08, 0.02), (0.16, 0.2), (0.22, -0.16))): tg(u + V((a * s, y, 0.3 - 0.35 * a)), (0.45 * s + 0.2 * (i - 1) * s, 0.25 * y, 1), 0.4, 0.075, METAL, 'chest', sides=5, rings=4)
        [m.ball(u + V((dx * s, -0.34, dz)), 0.045, METAL, f'upperarm.{x}', g=1, seg=8, rings=6) for dx, dz in ((0.04, 0.1), (0.28, -0.02))]
        # bell cuffs, a blue mark over each
        la, ha = bh(f'lowerarm.{x}'), bh(f'hand.{x}'); d = (ha - la).normalized(); r = m.on(f'lowerarm.{x}', 0.5)[2]; L = (ha - la).length
        K.lathe(m.bits, la + d * 0.02, d, [(0, r + 0.02), (0.0, r + 0.13), (L * 0.16, r + 0.15), (L * 0.18, r + 0.1), (L * 0.72, r + 0.17), (L * 0.74, r + 0.24), (L * 0.98, r + 0.25), (L * 1.0, r + 0.02)], PLATE, f'lowerarm.{x}', sides=10); c, d, r = m.on(f'upperarm.{x}', 0.75); ring(m.bits, c, d, r + 0.02, 0.03, 0.02, GLOW, f'upperarm.{x}', sides=14)
        k = bh(f'lowerleg.{x}'); f = bh(f'foot.{x}'); r = m.on(f'lowerleg.{x}', 0.3)[2]
        K.lathe(m.bits, V((k.x, k.y - 0.02, 0.1)), V((0, 0, 1)), [(0, r), (0, r + 0.14), (k.z * 0.5, r + 0.1), (k.z * 0.86, r + 0.16), (k.z * 1.0, r + 0.2), (k.z * 1.0, r)], PLATE, f'lowerleg.{x}', sides=10); rune(m, V((k.x + 0.03 * s, k.y - r - 0.16, k.z * 0.62)), (0.12 * s, -1, 0.05), 0.12, f'lowerleg.{x}')
    boots(m, PLATE, 1.05)
    # girdle and kilt of plate, the great rune at the belt
    m.belt(0.12, 0.2, PLATE, th=0.07); f = m.front(0, HP.z + 0.12) or HP; yk = f.y - 0.12
    slab(m, sym([(0.0, HP.z - 0.5), (0.18, HP.z - 0.42), (0.36, HP.z - 0.04), (0.3, HP.z + 0.1)]), yk - 0.02, yk + 0.1, PLATE, 'hips', 0.86); slab(m, sym([(0.0, HP.z - 0.24), (0.24, HP.z - 0.16), (0.34, HP.z + 0.04), (0.2, HP.z + 0.24)]), yk - 0.09, yk + 0.02, TRIM, 'hips', 0.86)
    for s, x in SIDES: slab(m, [(s * a, b) for a, b in ((0.28, HP.z + 0.14), (0.56, HP.z + 0.06), (0.62, HP.z - 0.24), (0.4, HP.z - 0.36))][::s], HP.y - 0.24, HP.y + 0.26, TRIM, 'hips', 0.86)
    slab(m, sym([(0.0, HP.z - 0.42), (0.24, HP.z - 0.36), (0.36, HP.z + 0.1)]), HP.y + 0.26, HP.y + 0.38, PLATE, 'hips', 0.86)
    rune(m, V((-0.14, yk - 0.13, HP.z + 0.16)), (-0.1, -1, 0.1), 0.17, 'hips'); [rune(m, V((q, yk - 0.05 + 0.2 * abs(q), HP.z + 0.2)), (q * 1.4, -1, 0.1), 0.075, 'hips', -2) for q in (-0.42, 0.36)]
    def paint(b):
        cr = np.clip(cracks(b, 4.0), 0, 1); ir = MT(b, (62, 56, 22), (214, 196, 104)) * (0.85 + 0.3 * b.noise(6.0, 2, 3)); ir = mix(ir, rgb(236, 220, 130), cr * 0.45); dk = MT(b, (34, 38, 26), (136, 138, 84)); dk = mix(dk, rgb(184, 178, 104), cr * 0.5)
        bd = C3(b, ((104, 92, 44), (196, 184, 118), (246, 240, 188)), 4.0)
        return b.layer(ir, ((LEGS, ir), (HEAD, mix(ir, facepaint(b, m, ir, rgb(110, 92, 36), rgb(130, 90, 50)), 0.7)), (HAIR, bd), (PLATE, dk), (TRIM, MT(b, (60, 58, 26), (190, 182, 104))), (METAL, MT(b, (90, 92, 60), (232, 236, 186))), (LEATHER, C3(b, ((44, 26, 16), (110, 68, 40), (160, 110, 70)))), (GLOW, rgb(30, 190, 255) * one(b)), (EYE, rgb(70, 200, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.62, glow=[EYE, GLOW], strength=0.9)


@form
def flamewatcher():
    m = giant('Flamewatcher', belly=0.45, sh=0.48); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.7, at=(0, -0.2, 0.18), brow=1.4, jaw=1.0, eye=(0.026, 0.012, 0.014), nose=1.2); hp = m.hp
    K.lathe(m.bits, hp(0, 0.02, 0.05), V((0, 0, 1)), [(0, 0.2), (0.0, 0.25), (0.08, 0.255), (0.09, 0.22), (0.2, 0.19), (0.26, 0.1), (0.27, 0.08), (0.44, 0.1), (0.46, 0.13), (0.5, 0.13), (0.5, 0.07)], METAL, 'head', sides=12); [m.ball(hp(0.142 * math.sin(a), 0.01 - 0.142 * math.cos(a), 0.075), 0.022, TRIM, 'head', g=1, seg=6, rings=4) for a in np.linspace(-2, 2, 9)]; m.ball(hp(0, 0.02, 0.33), (0.08, 0.08, 0.03), GLOW, 'head', g=1)
    # whiskers: swept out over the shoulders and up in bound points, a forked beard down over the furnace
    for s in (1, -1):
        for q, (e, L) in enumerate((((1, -0.25, 0.1), 0.62), ((1, -0.3, -0.2), 0.6), ((0.8, -0.4, -0.55), 0.6), ((0.45, -0.4, -1), 0.56))): tg(hp(0.04 * s, -0.18, -0.04 - 0.012 * q), (e[0] * s, e[1], e[2]), L, 0.13, HAIR, part=m.hair, flat=0.6, rings=7, bend=V((0.4 * s, 0.1, -0.6 + 0.4 * (q < 2))), bendk=0.4, profile=lambda t: 0.7 + 0.9 * t if t < 0.35 else 1.02 - 0.75 * (t - 0.35) / 0.65)
        u = bh(f"upperarm.{'l' if s > 0 else 'r'}"); P = [u + V((0.1 * s, -0.3, 0.12)), u + V((0.32 * s, -0.28, 0.1)), u + V((0.44 * s, -0.22, 0.3)), u + V((0.42 * s, -0.2, 0.55))]; pipe(m, [curve_(P, i / 11) for i in range(12)], lambda t: 0.1 * (1 - 0.35 * t), LEATHER, 'chest', sides=8); tg(P[-1], (0, 0, 1), 0.2, 0.09, HAIR, 'chest', sides=6, rings=4, profile=lambda t: 0.8 + 0.8 * t if t < 0.5 else 1.2 - 0.5 * t)
        p = [hp(0.05 * s, -0.2, -0.24), (m.front(0.12 * s, SP.z + 0.1) or SP) + V((0, -0.14, 0)), (m.front(0.18 * s, HP.z + 0.16) or HP) + V((0, -0.14, 0))]; pipe(m, [curve_([V(q) for q in p], i / 11) for i in range(12)], lambda t: 0.1 - 0.02 * math.sin(6 * t), HAIR, ['head', 'chest', 'spine'], sides=8); c = curve_([V(q) for q in p], 0.45); ring(m.bits, c, V((0.1 * s, 0, 1)), 0.09, 0.1, 0.04, METAL, 'chest', sides=8); tg(V(p[-1]), (0.15 * s, -0.1, -1), 0.24, 0.1, HAIR, 'spine', sides=6, rings=4)
    # the furnace: a bucket of hot plate with a bar across it, light at its mouth, chains slung round
    z0, z1 = HP.z - 0.12, SP.z + 0.2; f = m.front(0, SP.z) or SP; y = f.y - 0.06
    K.lathe(m.bits, V((0, y + 0.3, z0 - 0.2)), V((0, -0.05, 1)), [(0, 0.0), (0.0, 0.2), (0.24, 0.34), (z1 - z0 + 0.1, 0.44), (z1 - z0 + 0.2, 0.47), (z1 - z0 + 0.2, 0.4)], PLATE, 'spine', sides=12); m.ball((0, y + 0.26, z1 + 0.0), (0.38, 0.36, 0.06), GLOW, 'spine', g=1, seg=16)
    for z, r in ((z1 - 0.02, 0.47), (z0 + 0.16, 0.4)): ring(m.bits, V((0, y + 0.3, z)), V((0, -0.05, 1)), r, 0.05, 0.035, METAL, 'spine', sides=14)
    slab(m, sym([(0.0, z1 - 0.26), (0.1, z1 - 0.2), (0.1, z1 + 0.0)]), y - 0.24, y - 0.1, METAL, 'spine', 0.8); [m.ball((q * 0.22, y - 0.09, z1 - 0.1), 0.04, METAL, 'spine', g=1, seg=8, rings=5) for q in (-1, 1)]
    for dz, sag in ((0.12, 0.14), (-0.02, 0.24)): links(m, [V((x_, y + 0.34 - 0.5 * math.cos(x_ * 2.6), HP.z + dz - sag * (1 - (x_ / 0.52) ** 2))) for x_ in np.linspace(-0.52, 0.52, 7)], 'hips', 0.06)
    block(m, V((0, y - 0.21, HP.z - 0.0)), (0.2, 0.05, 0.1), V((1, 0, 0)), V((0, 1, 0)), METAL, 'hips')
    for s, x in SIDES:
        # the mantle of red scale, thick over the shoulders and hung down either side
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.0, 0.02, 0.08), (0.4, 0.42, 0.26), CLOTH, 0.4, 0.5, bone='chest'); m.shell(s, x, (0.12, 0.02, -0.04), (0.33, 0.36, 0.24), CLOTH, 0.5, 0.5)
        P = [u + V((-0.12 * s, -0.36, 0.0)), V((0.44 * s, y + 0.06, SP.z + 0.1)), V((0.46 * s, y + 0.02, HP.z)), V((0.4 * s, y + 0.0, HP.z - 0.36))]; N.panel(m.bits, [curve_(P, i / 9) for i in range(10)], 0.24, 0.07, CLOTH, ['chest'] * 4 + ['spine'] * 3 + ['hips'] * 4, taper=0.8)
        for i in range(3): tg(V(((0.33 + 0.07 * i) * s, y + 0.0, HP.z - 0.32)), (0, -0.1, -1), 0.2, 0.06, CLOTH, 'hips', flat=0.5, rings=4)
        m.ball(u + V((0.24 * s, -0.12, -0.12)), (0.18, 0.2, 0.2), TRIM, f'upperarm.{x}', g=0.6)
        m.cuff(f'lowerarm.{x}', 0.1, 0.9, 0.07, 0.07, LEATHER, th=0.05, sides=10)
        for t in (0.2, 0.45, 0.68): c, d, r = m.on(f'lowerarm.{x}', t); e = d.cross(V((0, 1, 0))).normalized(); w = d.cross(e); links(m, [c + (e * math.cos(a) + w * math.sin(a)) * (r + 0.12) for a in np.linspace(0, math.tau * 0.96, 9)], f'lowerarm.{x}', 0.055)
        h = bh(f'hand.{x}'); [tg(h + V((0.16 * s, 0.12 * q, 0.02)), (1 * s, 0.3 * q, -0.35), 0.24, 0.1, METAL, f'hand.{x}', sides=4, rings=3) for q in (-1, 0, 1)]
        k = bh(f'lowerleg.{x}'); r = m.on(f'lowerleg.{x}', 0.3)[2]; m.cuff(f'lowerleg.{x}', -0.1, 0.35, 0.1, 0.08, LEATHER, th=0.06, sides=12)
        for row, (z, L) in enumerate(((k.z * 0.8, 0.3), (k.z * 0.6, 0.28))):
            for i in range(11): a = math.tau * (i + 0.5 * row) / 11; tg(V((k.x + (r + 0.06) * math.cos(a), k.y + (r + 0.06) * math.sin(a), z)), (0.4 * math.cos(a), 0.4 * math.sin(a), -1), L, 0.1, FUR, f'lowerleg.{x}', flat=0.5, rings=4, profile=lambda t: 1 - 0.85 * t ** 2)
        links(m, [V((k.x + (r + 0.14) * math.cos(a), k.y + (r + 0.14) * math.sin(a), k.z * 0.86)) for a in np.linspace(0.3, 2 * math.pi, 9)], f'lowerleg.{x}', 0.05)
        f_ = bh(f'foot.{x}'); [tg(V((f_.x + 0.14 * q + 0.02 * s, f_.y - 0.32 - 0.05 * (q == 0), 0.2)), (0.6 * q, -0.9, 0.3), 0.24, 0.11, METAL if q else TRIM, f'foot.{x}', sides=4, rings=3) for q in (-1, 0, 1)]
    boots(m, LEATHER, 1.0)
    def paint(b):
        sk = C3(b, ((52, 32, 30), (118, 78, 70), (176, 130, 114)), 3.0); lt = C3(b, ((30, 20, 16), (78, 56, 44), (130, 100, 80))); sc = np.abs(np.sin(b.z * 17 + b.x * 9) * np.sin(b.z * 17 - b.x * 9)); cl = C3(b, ((66, 8, 6), (178, 38, 20), (244, 104, 54)), 4.0) * (0.62 + 0.55 * sc)
        hot = ss(z0 - 0.1, z1 + 0.1, b.z); pl = mix(MT(b, (72, 34, 32), (214, 140, 124)), rgb(255, 110, 40), hot ** 3 * 0.75); ir = MT(b, (36, 38, 46), (170, 176, 194))
        body = mix(sk, C3(b, ((20, 18, 20), (56, 50, 54), (112, 104, 108))), ss(bh('hand.l').x - 0.12, bh('hand.l').x - 0.04, np.abs(b.x)))      # (hands black from the forge)
        return b.layer(body, ((LEGS, lt), (HEAD, facepaint(b, m, sk, rgb(70, 30, 24), rgb(110, 50, 40))), (HAIR, HR3(b, ((50, 56, 76), (122, 134, 164), (200, 212, 236)))), (PLATE, pl), (CLOTH, cl), (METAL, ir), (TRIM, MT(b, (96, 62, 52), (222, 170, 140))), (LEATHER, lt), (FUR, HR3(b, ((62, 46, 36), (142, 114, 92), (206, 182, 154)))), (GLOW, rgb(255, 120, 30) * one(b)), (EYE, rgb(255, 160, 40) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.72, glow=[EYE, GLOW], strength=0.9)


@form
def icewatcher():
    m = giant('Icewatcher', belly=0.35); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.65, at=(0, -0.22, 0.2), brow=1.5, jaw=1.0, eye=(0.026, 0.012, 0.014), nose=1.2); hp = m.hp; leaves(m, 0.78, 0.13, rows=6, out=0.04)
    m.ball(hp(0, 0.04, 0.09), (0.23, 0.24, 0.2), LEATHER, 'head', g=0.4)
    for s in (1, -1):
        P = [hp(0.06 * s, 0.0, 0.14), hp(0.2 * s, 0.02, 0.24), hp(0.36 * s, 0.02, 0.42), hp(0.4 * s, 0.0, 0.7)]; Q = [curve_(P, i / 13) for i in range(14)]; pipe(m, Q, lambda t: 0.13 * (1 - 0.92 * t ** 1.7), BONE, 'head', sides=9); [ring(m.bits, Q[i], (Q[i + 1] - Q[i - 1]).normalized(), 0.13, 0.05, 0.022, LEATHER, 'head', sides=9) for i in (2, 4)]
        [tg(Q[i] + V((0, 0, -0.05)), (0.1 * s, 0, -1), 0.26 - 0.03 * j, 0.04, HAIR, 'head', sides=5, rings=4) for j, i in enumerate((6, 8, 10))]
    for s, x in SIDES:
        # the mantle: hides sewn together, a roll of fur at its edge with ice hung in it
        u = bh(f'upperarm.{x}'); m.shell(s, x, (-0.04, 0.04, 0.1), (0.42, 0.44, 0.28), CLOTH, 0.35, 0.5, bone='chest'); m.shell(s, x, (0.1, 0.02, 0.0), (0.36, 0.38, 0.26), CLOTH, 0.5, 0.5)
        for i in range(13): a = -2.2 + 4.4 * i / 12; p = u + V(((0.12 + 0.34 * math.cos(a)) * s, 0.38 * math.sin(a), -0.02 - 0.16 * math.cos(a))); tg(p, (0.7 * math.cos(a) * s, 0.7 * math.sin(a), -1), 0.22, 0.12, FUR, f'upperarm.{x}', rings=4, flat=0.6); i % 3 == 0 and tg(p + V((0, 0, -0.12)), (0.1 * s, 0, -1), 0.3, 0.05, HAIR, f'upperarm.{x}', sides=5, rings=3)
        for i in range(3): c, d, r = m.on(f'upperarm.{x}', 0.5 + 0.2 * i); ring(m.bits, c, d, r + 0.03, 0.13, 0.05, LEATHER, f'upperarm.{x}', sides=11)
        m.cuff(f'lowerarm.{x}', 0.05, 0.95, 0.06, 0.09, LEATHER, th=0.05, sides=11)
        for t in (0.25, 0.5): c, d, r = m.on(f'lowerarm.{x}', t); e = d.cross(V((0, 1, 0))).normalized(); w = d.cross(e); links(m, [c + (e * math.cos(a) + w * math.sin(a)) * (r + 0.12) for a in np.linspace(0, math.tau * 0.96, 9)], f'lowerarm.{x}', 0.052)
        k = bh(f'lowerleg.{x}'); r = m.on(f'lowerleg.{x}', 0.3)[2]; m.cuff(f'lowerleg.{x}', -0.12, 0.3, 0.1, 0.1, LEATHER, th=0.07, sides=12); f_ = bh(f'foot.{x}')
        for i in range(9): a = math.tau * i / 9; tg(V((k.x + (r + 0.05) * math.cos(a), k.y + (r + 0.05) * math.sin(a), k.z * 0.6)), (0.35 * math.cos(a), 0.35 * math.sin(a), -1), 0.32, 0.11, FUR, f'lowerleg.{x}', flat=0.5, rings=4, profile=lambda t: 1 - 0.8 * t ** 2)
        [tg(V((f_.x + 0.1 * q + 0.02 * s, f_.y - 0.36, 0.2)), (0.35 * q, -0.8, -0.35), 0.24, 0.05, HAIR, f'foot.{x}', sides=5, rings=3) for q in (-1.4, -0.5, 0.5, 1.4)]
    boots(m, TRIM, 1.05)
    # left shin: an iron grating, strapped on; right: a round shield at the knee
    k = bh('lowerleg.l'); r = m.on('lowerleg.l', 0.3)[2]; y = k.y - r - 0.13
    for i in range(5): block(m, V((k.x + 0.115 * (i - 2), y + 0.02 * (i - 2) ** 2, k.z * 0.72)), (0.055, 0.05, k.z * 1.1), V((1, 0, 0)), V((0, 1, 0)), METAL, 'lowerleg.l')
    for i in range(5): block(m, V((k.x, y - 0.02, k.z * (0.28 + 0.24 * i))), (0.62, 0.05, 0.05), V((1, 0, 0)), V((0, 1, 0)), METAL, 'lowerleg.l')
    def shield(p, q, r, bone='hips'):
        q = V(q).normalized(); K.lathe(m.bits, V(p), q, [(0, r), (0.03, r), (0.05, r * 0.86), (0.035, r * 0.84), (0.07, r * 0.4), (0.075, r * 0.3), (0.12, r * 0.2), (0.13, 0.0)], METAL, bone, sides=14); ring(m.bits, V(p) + q * 0.03, q, r * 0.93, 0.04, r * 0.09, TRIM, bone, sides=14)
    k = bh('lowerleg.r'); shield((k.x - 0.1, k.y - m.on('lowerleg.r', 0.1)[2] - 0.08, k.z * 0.9), (-0.4, -1, 0), 0.19, 'lowerleg.r')
    m.belt(0.1, 0.24, LEATHER, th=0.08)
    for a, dz, r in ((0, 0.12, 0.25), (0.62, 0.16, 0.16), (-0.62, 0.16, 0.16), (1.1, 0.14, 0.15), (-1.1, 0.14, 0.15), (0.34, -0.12, 0.15), (-0.34, -0.12, 0.15), (0, -0.24, 0.15), (0.75, -0.1, 0.14), (-0.75, -0.1, 0.14)):
        p, q = m.at(a, HP.z + max(dz, 0.0)); p is not None and shield(p + q * (0.1 if dz > 0 else 0.13) + V((0, 0, min(dz, 0))), q, r)
    # the right arm: a cannon hewn of ice, hooped with iron, timbered at the mouth
    la, ha = bh('lowerarm.r'), bh('hand.r'); d = (ha - la).normalized(); L = (ha - la).length
    K.lathe(m.bits, ha - d * 0.12, d, [(0, 0.1), (0.0, 0.18), (0.18, 0.25), (0.2, 0.2), (0.42, 0.23), (0.62, 0.31), (0.66, 0.34), (0.8, 0.34), (0.8, 0.24), (0.55, 0.2), (0.5, 0.0)], HAIR, 'hand.r', sides=9)
    for t, r in ((0.1, 0.245), (0.6, 0.34)): ring(m.bits, ha - d * 0.12 + d * t, d, r, 0.07, 0.035, METAL, 'hand.r', sides=12)
    e = d.cross(V((0, 1, 0))).normalized(); w = d.cross(e); [tg(ha + d * (0.12 + 0.16 * (i % 2)) + (e * math.cos(a) + w * math.sin(a)) * 0.2, (e * math.cos(a) + w * math.sin(a)) - d * 0.3, 0.3, 0.1, HAIR, 'hand.r', sides=4, rings=3) for i, a in enumerate(np.linspace(0, math.tau, 6)[:-1])]
    def paint(b):
        sk = C3(b, ((40, 38, 34), (92, 86, 74), (142, 134, 116)), 3.0); fc = np.abs(b.noise(7.0, 2, 4) - 0.5); ice = mix(rgb(16, 110, 88), rgb(120, 236, 196), np.clip(0.25 + 0.75 * b.g + 0.5 * fc, 0, 1)) * (0.7 + 0.3 * b.occ); hd = C3(b, ((34, 28, 18), (76, 64, 42), (114, 98, 66)), 4.0); hd = mix(hd, rgb(40, 28, 20), ss(0.012, 0.004, np.abs(np.mod(b.z * 1.0 + 0.3 * b.x, 0.22) - 0.11)) * 0.7); hd = mix(hd, rgb(214, 232, 240), ss(0.5, 0.95, b.up) * 0.45)
        lt = C3(b, ((36, 28, 22), (92, 74, 56), (144, 122, 94)))
        return b.layer(sk, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(60, 60, 76), rgb(80, 80, 100))), (HAIR, ice), (CLOTH, hd), (LEATHER, lt), (FUR, HR3(b, ((52, 44, 28), (116, 100, 66), (176, 160, 116)))), (BONE, b.horn(rgb(56, 46, 32), rgb(150, 128, 92), rgb(222, 206, 168))), (METAL, MT(b, (62, 62, 52), (206, 206, 176))), (TRIM, MT(b, (74, 48, 26), (190, 140, 84))), (EYE, rgb(90, 220, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.85, glow=[EYE], strength=0.9)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
