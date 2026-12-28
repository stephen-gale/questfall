# The old world's folk on four legs, made again to WoW's own proportions (Steve, 2026-12-23: every older mob held against a large
# picture of its own): a long lean trunk on a deep-bodied horse as high as its own legs are long, great shaggy fetlocks, a stub of tail.
#
#   centaur        Kolkar Marauder: red leather plates from cap to shin, a round spiked cap, a gilt sword
#   centaurbrute   Galak Mauler: bald and pale, a topknot, blue leather cuirass, bracers and greaves, a maul like a tree stump
#   centaurcaster  Galak / Kolkar Stormer: pale lilac, fair hair in a blue band, feathers, long striped bracers
#   dryad          Dryad: green, red hair and little antlers, a top of autumn leaves, a dappled fawn's body on slim grey legs
#   celebras       Celebras the Cursed (Maraudon): a keeper of the grove gone dark; a stag's black-brown body on tall pale-tufted legs, green
#                  skin, great branching antlers, red-gold bracers, a mane of leaves, one hand grown into claws of root
#
#   python scripts/blender/oldhoof.py <KayKit Adventurers dir> <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oldwilds import *
from oldwilds import FORMS as _C, elf, cups, quill, lady, muscle, waist
from oldtrolls import make, pauldron
import centaurkit as CK
_C.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
HIDE, HOOF, LOCK, SHIN = 38, 39, 40, 41; BONE2_ = 45

HORSE = dict(fx=0.23, hx=0.25, z=1.56, y1=1.32, knee=0.64, fet=0.27, r=0.35, belly=1.24, front=0.2, haunch=0.24, cannon=0.085, lock=True, tail=((0, 1.6, 1.52), (0, 1.8, 1.72), (0, 1.94, 1.8)))
FAWN = dict(fx=0.12, hx=0.145, z=1.42, y1=0.86, knee=0.66, fet=0.17, r=0.225, belly=1.24, front=0.125, haunch=0.175, cannon=0.044, lock=False, tail=((0, 1.13, 1.36), (0, 1.24, 1.44), (0, 1.32, 1.56)))
def steed(q):
    top, k, f = q['z'] - 0.3, q['knee'], q['fet']; L = {'fl': [V((q['fx'], 0.0, top)), V((q['fx'], -0.06, k)), V((q['fx'], -0.02, f)), V((q['fx'], -0.06, 0))], 'hl': [V((q['hx'], q['y1'] - 0.04, top + 0.04)), V((q['hx'], q['y1'] + 0.17, k)), V((q['hx'], q['y1'] + 0.03, f)), V((q['hx'], q['y1'] + 0.0, 0))]}
    for n in ('fl', 'hl'): L[n[0] + 'r'] = [V((-p.x, p.y, p.z)) for p in L[n]]
    return L
def bonesof(q):
    def bones(eb):
        b = eb.new('barrel'); b.head, b.tail = V((0, q['y1'] * 0.42, top_(q))), V((0, q['y1'] * 0.75, top_(q))); b.parent = eb['root']; b.roll = 0; eb['hips'].use_connect = False; eb['hips'].parent = b
        for n, J in steed(q).items():
            p = b
            for i in range(3): a = eb.new(f'leg_{n}_{i}'); a.head, a.tail = J[i], J[i + 1]; a.parent = p; a.use_connect = False; a.align_roll(V((0, -1, 0))); p = a
        p = b
        for i in range(2): a = eb.new(f'tail_{i}'); a.head, a.tail = V(q['tail'][i]), V(q['tail'][i + 1]); a.parent = p; a.align_roll(V((0, 0, 1))); p = a
    return bones
def top_(q): return q['z'] - 0.3
def horse(m, q):
    """The beast from the withers back: barrel, haunches and four legs, each leg weighted to its own bones."""
    m.legs = []; L = steed(q); r, y1, zc = q['r'], q['y1'], q['belly']; mb, mo = K.family('horse', 0.024); bl = lambda c, rr, *a: K.blob(mb, V(c), rr, *a)
    bl((0, 0.02, zc + 0.04), r * 0.92, 0.84, 0.95, 1.12); bl((0, 0.04, zc + r * 0.66), r * 0.64, 0.95, 0.9, 1.0); bl((0, -0.1, zc + 0.03), r * 0.62, 0.9, 0.8, 1.2)
    for i in range(5): t = i / 4; bl((0, 0.2 + (y1 - 0.42) * t, zc - 0.015 * math.sin(math.pi * t)), r * (0.97 - 0.07 * math.sin(math.pi * t)), 0.98, 1, 0.98)
    bl((0, y1 - 0.02, zc + 0.06), r * 1.02, 1.0, 1.05, 1.0)
    for s in (1, -1): bl((q['fx'] * 0.75 * s, -0.04, zc - 0.02), r * 0.62, 0.9, 1, 1.3); bl((q['hx'] * 0.75 * s, y1 + 0.0, zc - 0.02), r * 0.78, 0.85, 1.05, 1.2)
    bl((0, y1 + r * 0.72, zc + 0.12), r * 0.5); h = K.to_mesh(mo, 'horse', voxel=0.02, ratio=0.12, smooth_it=4)
    for a in h.data.attributes['pid'].data: a.value = HIDE
    K.rigid(h, 'barrel'); m.extra.append(h); m.horse = h
    for n, J in L.items():
        front = n[0] == 'f'; lm, lo = K.family(f'l{n}', 0.02); u, c = q['front' if front else 'haunch'], q['cannon']; a, k, f, z = J
        K.tube(lm, a, k, u, c * 1.45, 7); K.blob(lm, k + V((0, 0.0 if front else 0.02, 0)), c * 1.45, 1, 1.05, 1.15); K.tube(lm, k, f, c * 1.2, c, 6); K.blob(lm, f, c * 1.15); K.tube(lm, f, f.lerp(z, 0.75), c, c * 0.95, 3)
        o = K.to_mesh(lo, f'leg_{n}', voxel=0.016, ratio=0.12, smooth_it=3)
        for at in o.data.attributes['pid'].data: at.value = LEGS
        K.soft_weights(o, ['barrel'] + [f'leg_{n}_{i}' for i in range(3)], bias={'barrel': 1.2}); m.extra.append(o); bn = f'leg_{n}_2'
        if q['lock']:
            K.lathe(m.bits, V((z.x, z.y - 0.02, 0)), V((0, 0, 1)), [(0, 0.0), (0, 0.15), (0.05, 0.145), (0.12, 0.11), (0.12, 0.0)], HOOF, bn, sides=12)
            for i, (zz, rr, LL, nn) in enumerate(((0.12, 0.085, 0.32, 10), (0.0, 0.1, 0.24, 11))):
                for j in range(nn): t = math.tau * (j + 0.5 * i) / nn; d = V((math.sin(t), -math.cos(t), 0)); o_ = V((f.x, f.y, f.z + zz + 0.04)) + d * rr; w = 1 + 0.18 * (0.5 - 0.5 * math.cos(t)); m.tg(o_, d * (0.42 + 0.1 * i) + V((0, 0, -1)), LL * w * (0.9 + 0.12 * math.sin(3 * j)), 0.11, LOCK, bn if i else f'leg_{n}_1', part=m.hair, flat=0.5, rings=5, profile=lambda t: 0.7 + 0.5 * t if t < 0.6 else 2.5 * (1 - t))
        else:
            for sx in (-1, 1): m.tg(V((z.x + 0.022 * sx, z.y + 0.03, 0.05)), (0.1 * sx, -1, -0.22), 0.16, 0.062, HOOF, bn, rings=5, profile=lambda t: 1 - 0.55 * t)
    T = [V(p) for p in q['tail']]; tube(m, [T[0] + V((0, -0.1, -0.06)), T[0], T[1]], 0.06 if q['lock'] else 0.045, HIDE, 'tail_0', n=8, sides=8); d = (T[2] - T[1]).normalized()
    for j in range(8): a = math.tau * j / 8; m.tg(T[1] - d * 0.03, d + V((0.5 * math.sin(a), 0.25 * math.cos(a), 0.4 * math.cos(a))), 0.34 if q['lock'] else 0.2, 0.1, FUR, 'tail_1', part=m.hair, flat=0.6, rings=5, bend=V((0, 0.2, -0.6)), bendk=0.5)
def lap(m, bone, a, b, ra, rb, pid, th=0.025, sides=13): K.lathe(m.bits, V(a), V(b) - V(a), [(0, ra - th), (0, ra), ((V(b) - V(a)).length, rb), ((V(b) - V(a)).length, rb - th), (0, ra - th)], pid, bone, sides=sides)
def greaves(m, q, pid, rim, hind=True, n=3):      # lapped plates down each leg, from above the knee to the fetlock
    for nme, J in steed(q).items():
        a, k, f, _ = J; c = q['cannon']; u = q['front' if nme[0] == 'f' else 'haunch']
        lap(m, f'leg_{nme}_0', a.lerp(k, 0.5), a.lerp(k, 0.78), u * 0.72 + 0.05, c * 1.55 + 0.05, pid); lap(m, f'leg_{nme}_0', a.lerp(k, 0.74), a.lerp(k, 1.0), c * 1.5 + 0.06, c * 1.45 + 0.03, pid); m.ball(a.lerp(k, 0.62) + V((0, -u * 0.6 - 0.07, 0)), (0.045, 0.03, 0.05), rim, f'leg_{nme}_0', g=0.9)
        for i in range(n): t0, t1 = i / n * 0.8 + 0.06, (i + 1) / n * 0.8 + 0.09; lap(m, f'leg_{nme}_1', k.lerp(f, t0), k.lerp(f, t1), c * 1.2 + 0.035, c * 1.15 + 0.055, pid)
        lap(m, f'leg_{nme}_1', k.lerp(f, 0.0), k.lerp(f, 0.09), c * 1.45 + 0.04, c * 1.3 + 0.045, rim)
def ruff(m, q, pid, n=18, L=0.24, w=0.11):      # where skin turns to hide
    HP = m.HP
    for i in (0, 1):
        for j in range(n): a = math.tau * (j + 0.5 * i) / n; p, d = m.at(a, HP.z + 0.05 - 0.08 * i); p is not None and m.tg(p - d * 0.02, d * (0.55 + 0.25 * i) + V((0, 0, -1)), L, w, pid, 'hips', part=m.hair, flat=0.5, rings=4)
def gallop(m, q, strike, light=False):
    CK.setup(K.rig); R, S0, bM, sm, T = CK.REST, CK.SOLE, CK.barrel_M, CK.sm, CK.TAU; pv = V((0, q['y1'] * 0.42, top_(q)))
    def idle(fr, t): b = math.sin(T * t); CK.key_pose(fr, bM(V((0, 0, 0.012 * b)), pitch=0.6 * math.sin(T * t + 1), roll=0.7 * math.sin(T * t), pivot=pv), S0, tail=(0.18 * math.sin(T * t), 0.05 * b))
    def run(fr, t):      # a trot: the diagonal pairs together, the body bobbing twice
        stride, duty = (0.72, 0.54) if not light else (0.6, 0.5); Mb = bM(V((0, 0, 0.05 + 0.04 * math.cos(2 * T * t))), pitch=2.0 * math.sin(T * t * 2 + 0.6), roll=1.4 * math.sin(T * t), pivot=pv); so, cu = {}, {}
        for k, ph in (('fl', 0.0), ('hr', 0.0), ('fr', 0.5), ('hl', 0.5)):
            p = (t + ph) % 1.0; s0 = S0[k]
            if p < duty: f = p / duty; so[k] = s0 + V((0, -stride / 2 + stride * f, 0)); cu[k] = 0.0
            else: f = (p - duty) / (1 - duty); so[k] = s0 + V((0, stride / 2 - stride * sm(f), (0.27 if k[0] == 'f' else 0.2) * math.sin(math.pi * f))); cu[k] = math.radians(70 if k[0] == 'f' else 40) * math.sin(math.pi * f)
        CK.key_pose(fr, Mb, so, cu, tail=(0.12 * math.sin(T * t), 0.35 + 0.1 * math.sin(2 * T * t)))
    def rears(k0):
        def f(fr, t):      # up on the hind legs as the arm goes back, down as the blow lands
            rear = k0 * sm(t / 0.3) * (1 - sm((t - 0.32) / 0.18)); st = k0 * math.sin(math.pi * max(0.0, min(1.0, (t - 0.48) / 0.2))); Mb = bM(V((0, -0.06 * rear + 0.03 * st, -0.05 * st)), pitch=15 * rear - 2.5 * st, pivot=CK.PIV_HIND); so, cu = dict(S0), {}
            for k in ('fl', 'fr'): mv = (Mb @ R['barrel'].inverted()) @ S0[k]; so[k] = V((mv.x, mv.y + 0.12 * rear, max(0.0, mv.z - 0.08 * rear) + (0.08 * rear if k == 'fl' else 0.0))); cu[k] = math.radians(85) * rear
            CK.key_pose(fr, Mb, so, cu, tail=(0.1 * math.sin(T * t), 0.3 * rear))
        return f
    def hit(fr, t): e = sm(t / 0.25) * (1 - sm((t - 0.25) / 0.75)); CK.key_pose(fr, bM(V((0, 0.08 * e, 0.03 * e)), pitch=5 * e, roll=-2 * e, pivot=pv), S0, tail=(-0.3 * e, 0.4 * e))
    def death(fr, t):      # the legs give way: the body sinks and rolls onto its right side, the forelegs folding under
        e = sm(t / 0.85); Mb = bM(V((-0.12 * e, 0.0, -(q['belly'] - q['r'] * 0.95) * e)), pitch=-5 * e, roll=22 * e, pivot=V((0, q['y1'] * 0.45, top_(q) - 0.25))); CK.key_pose(fr, Mb, {k: s0 + V(((-0.12 if k[1] == 'r' else -0.02) * e, (0.34 if k[0] == 'f' else -0.24) * e, 0.05 * e)) for k, s0 in S0.items()}, {k: math.radians(40) * e for k in S0}, tail=(0.2 * e, -0.3 * e))
    for c, f, kl, kr in [('Idle', idle, 0.5, 1.0), ('Running_A', run, 0.2, 0.6), ('Hit_A', hit, 0.4, 1.0), ('Death_A', death, 0.0, 0.35)] + [(c, rears(k), 0.3, 1.0) for c, k in strike]: CK.key_clip(c, f); CK.damp_hips(c, kl, kr)
    CK.rest_pose()
def stripes(b, q, base, k=1.0):      # white zigzags painted down each flank and over the rump
    y = b.y / q['y1']; w = np.mod(y * 5.2 + 0.32 * np.abs(np.mod(b.z * 5.5, 1) - 0.5) * 2 + 0.25 * b.noise(3.0, 2, 3), 1); on = ss(0.13, 0.07, np.abs(w - 0.5)) * ss(0.42, 0.62, y) * ss(q['belly'] - 0.12, q['belly'] + 0.02, b.z) * (b.ax > 0.1); return mix(base, rgb(222, 212, 204) * b.occ, on * 0.85 * k)
MANE = ((26, 14, 16), (72, 44, 44), (124, 86, 82))


# ---- Centaurs ----
BRUTE = dict(w=1.06, ak=0.98, hk=1.25, sh=0.4, waist=0.86)      # (Kromzer's too: one body, oldchiefs.py)
TRUNK = dict(leg=4.05, sh=0.36, arm=1.5, w=0.94, ak=0.84, lk=0.5, hk=1.12, fk=0.5, waist=0.8, toes=0, fingers=3, spine=1.12, hump=0.25, bend={'spine': 2, 'chest': 7, 'head': -9}, bones=bonesof(HORSE))
def ears_(m, k=0.3): [m.tg(m.hp(0.125 * s, 0.0, 0.02), (0.85 * s, 0.55, 0.5), k, 0.075, HEAD, flat=0.35, rings=6, profile=lambda t: 0.6 + 0.9 * t - 1.5 * t ** 2.2) for s in (1, -1)]
@form
def centaur():
    q = HORSE; m = make('Centaur', TRUNK); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.16, at=(0, -0.07, 0.17), brow=1.2, jaw=1.25, eye=(0.018, 0.007, 0.009), nose=1.4); hp = m.hp; ears_(m); mane(m, 0.24, 0.06, n=9, a0=1.25, cap=(0.134, 0.146, 0.12)); [tg(hp(0.03 * s, -0.17, -0.06), (0.55 * s, -0.2, -1), 0.17, 0.035, HAIR, part=m.hair) for s in (1, -1)]; tg(hp(0, -0.13, -0.17), (0, -0.3, -1), 0.2, 0.05, HAIR, part=m.hair)
    K.lathe(m.bits, hp(0, 0.01, 0.075), V((0, 0.08, 1)), [(0, 0.16), (-0.03, 0.18), (0.02, 0.185), (0.05, 0.16), (0.14, 0.12), (0.18, 0.05), (0.19, 0)], LEATHER, 'head', sides=16); K.lathe(m.bits, hp(0, 0.01, 0.06), V((0, 0.08, 1)), [(0, 0.17), (0, 0.2), (0.05, 0.198), (0.05, 0.17), (0, 0.17)], FUR, 'head', sides=16); tg(hp(0, 0.02, 0.24), (0, 0.05, 1), 0.16, 0.03, METAL, rings=4)
    for i in range(4): z = SP.z - 0.05 + 0.14 * i; m.band(z, 0.19, LEATHER, 'spine' if i < 2 else 'chest', off=0.012 + 0.008 * i, th=0.03, most=0.4)
    N.girdle(m.bits, m.btree, CH.z + 0.02, 0.0, 0.17, 0.03, LEATHER, 'chest', far=0.36); [m.ball((m.front(0.12 * s, CH.z + 0.1) or CH) + V((0, -0.05, 0)), (0.05, 0.035, 0.05), METAL, 'chest', g=0.9) for s in (1, -1)]; m.belt(0.02, 0.12, FUR, th=0.045); [m.ball(p + d * 0.05, (0.025, 0.025, 0.03), METAL, 'hips', g=0.9) for a in np.linspace(-1.3, 1.3, 7) for p, d in (m.at(a, HP.z + 0.08),) if p is not None]
    for s, x in SIDES:
        pauldron(m, s, x, LEATHER, FUR, 1.02); [tg(bh(f'upperarm.{x}') + V((0.05 * s, 0.1 * i, 0.2)), (0.8 * s, 0.2 * i, 0.8), 0.13, 0.05, METAL, 'chest', rings=4) for i in (-1, 1)]
        [m.cuff(f'upperarm.{x}', t, t + 0.3, 0.03, 0.012, LEATHER, sides=12) for t in (0.45, 0.72)]; [m.cuff(f'lowerarm.{x}', t, t + 0.34, 0.032, 0.012, LEATHER, sides=12) for t in (0.08, 0.36, 0.62)]
    horse(m, q); ruff(m, q, FUR, L=0.26); greaves(m, q, SHIN, METAL); [m.ball(V((0.31 * s, 0.24, q['belly'] + 0.28)), (0.07, 0.24, 0.13), LEATHER, 'barrel', rot((0, 1, 0), 0.5 * s), 0.6) for s in (1, -1)]
    sword(m, 1.2, 0.08, 0.17, TRIM); gallop(m, q, [('1H_Melee_Attack_Chop', 1)])
    def paint(b):
        sk = C3(b, ((92, 48, 34), (186, 116, 84), (232, 172, 136))); re = C3(b, ((72, 14, 10), (160, 50, 32), (220, 108, 74))); re = mix(re, rgb(70, 24, 40) * b.occ, ss(0.55, 0.95, b.noise(5.0, 2, 3)) * 0.4); hd = HR3(b, MANE)
        body = np.where((b.z < HD.z - 0.1) & (b.ax < 0.33), re, sk)
        return b.layer(body, ((LEGS, hd), (HIDE, stripes(b, q, hd)), (HEAD, facepaint(b, m, sk, rgb(70, 26, 16), rgb(120, 50, 40))), (HAIR, HR3(b, ((14, 8, 8), (42, 24, 20), (90, 58, 48)))), (FUR, HR3(b, ((20, 10, 12), (56, 32, 34), (106, 70, 68)))), (LEATHER, re), (SHIN, re), (METAL, MT(b, (74, 70, 76), (214, 210, 212))), (TRIM, MT(b, (150, 116, 56), (255, 238, 178))), (LOCK, HR3(b, ((60, 44, 48), (132, 106, 108), (200, 176, 172)))), (HOOF, C3(b, ((80, 46, 22), (156, 98, 50), (206, 150, 90)))), (EYE, rgb(255, 240, 190) * one(b))))
    m.paint(FORM, paint, strength=0.4)
@form
def centaurbrute():
    q = HORSE; m = make('Centaurbrute', TRUNK, **BRUTE); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.2, at=(0, -0.08, 0.17), brow=1.3, jaw=1.35, eye=(0.018, 0.007, 0.009), nose=1.5); hp = m.hp; ears_(m, 0.32); [m.ball(hp(0.02 * j, 0.04, 0.17), (0.05, 0.05, 0.035), HAIR, 'head') for j in (0,)]; tg(hp(0, 0.04, 0.17), (0, 0.5, 1), 0.3, 0.075, HAIR, part=m.hair, bend=V((0, 1, -0.7)), bendk=0.8, rings=7); ring(m.bits, hp(0, 0.055, 0.21), V((0, 0.5, 1)), 0.04, 0.05, 0.016, LEATHER, 'head', sides=9)
    [tg(hp(0.025 * j, -0.14, -0.17), (0.12 * j, -0.3, -1), 0.24 - 0.05 * abs(j), 0.05, HAIR, part=m.hair) for j in (-1, 0, 1)]; [tg(hp(0.02 * s, -0.17, -0.055), (0.7 * s, -0.15, -0.8), 0.12, 0.03, HAIR, part=m.hair) for s in (1, -1)]
    N.girdle(m.bits, m.btree, SP.z - 0.12, 0.0, CH.z - SP.z + 0.3, 0.03, LEATHER, 'chest', far=0.6); [m.band(SP.z - 0.02 + 0.12 * i, 0.05, METAL if i == 9 else LEATHER, 'spine', off=0.03, th=0.024) for i in range(2)]; m.belt(0.02, 0.12, FUR, th=0.045); [tg(p + d * 0.03, d * 0.4 + V((0, 0, -1)), 0.12, 0.05, METAL, 'hips', rings=3) for a in np.linspace(-1.2, 1.2, 7) for p, d in (m.at(a, HP.z + 0.1),) if p is not None]
    for s, x in SIDES:
        cord(m, [HD + V((0.13 * s, 0.14, -0.02)), HD + V((0.21 * s, 0.0, 0.03)), (m.front(0.17 * s, CH.z + 0.16) or CH) + V((0, -0.02, 0))], 0.045, LEATHER, 'chest', n=10, sides=6, flat=0.6); m.cuff(f'upperarm.{x}', 0.55, 0.75, 0.014, 0.018, LEATHER, sides=12)
        m.cuff(f'lowerarm.{x}', 0.02, 0.3, 0.06, 0.03, LEATHER, sides=13); m.cuff(f'lowerarm.{x}', 0.25, 0.95, 0.035, 0.05, LEATHER, sides=13); [m.ball(m.on(f'lowerarm.{x}', t)[0] + V((0, -0.17, 0.0)), 0.026, METAL, f'lowerarm.{x}', g=0.9) for t in (0.35, 0.6, 0.85)]; m.ball(bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.5) + V((0, 0, 0.045)), (0.1, 0.11, 0.05), LEATHER, f'hand.{x}')
    horse(m, q); ruff(m, q, FUR, L=0.26); greaves(m, q, SHIN, METAL)
    hl = m.staff(-0.45, 1.0, 0.034, METAL); ax = hl(0, 1, 0) - hl(0, 0, 0); u = (hl(1, 0, 0) - hl(0, 0, 0)).normalized(); c = hl(0, 1.12, 0)      # the maul: a stump of red wood across the haft, an iron band with points round its middle
    K.lathe(m.bits, c - u * 0.46, u, [(0, 0.01), (0, 0.24), (0.03, 0.27), (0.43, 0.255), (0.49, 0.255), (0.89, 0.275), (0.92, 0.24), (0.92, 0.01)], BONE, 'hand.r', sides=14, wob=lambda a, t: 1 + 0.03 * math.sin(a * 5)); K.lathe(m.bits, c - u * 0.11, u, [(0, 0.24), (0, 0.29), (0.22, 0.29), (0.22, 0.24), (0, 0.24)], METAL, 'hand.r', sides=14); [tg(c + d * 0.27, d, 0.13, 0.08, METAL, 'hand.r', rings=3, sides=4) for a in np.linspace(0, math.tau, 7)[:-1] for d in (rot(u, a) @ ax.normalized(),)]
    [m.ball(c + u * 0.455 * k, (0.245, 0.245, 0.02), BONE, 'hand.r', V((0, 0, 1)).rotation_difference(u), 0.9, 14, 6) for k in (-1, 1)]
    gallop(m, q, [('2H_Melee_Attack_Chop', 1)])
    def paint(b):
        sk = C3(b, ((94, 62, 62), (178, 136, 124), (224, 190, 174))); bu = C3(b, ((20, 26, 82), (54, 70, 164), (118, 138, 226))); hd = HR3(b, MANE); wd = C3(b, ((84, 34, 26), (160, 84, 66), (218, 152, 124))); wd = wd * (0.86 + 0.2 * np.abs(np.sin(b.noise(8.0, 2, 3) * 12)))
        body = np.where((b.z < HD.z - 0.12) & (b.ax < 0.3), bu, sk)
        return b.layer(body, ((LEGS, hd), (HIDE, stripes(b, q, hd)), (HEAD, facepaint(b, m, sk, rgb(84, 40, 40), rgb(140, 70, 66))), (HAIR, HR3(b, ((14, 10, 12), (40, 28, 32), (88, 68, 74)))), (FUR, HR3(b, ((20, 10, 12), (56, 32, 34), (106, 70, 68)))), (LEATHER, bu), (SHIN, bu), (BONE, wd), (METAL, MT(b, (66, 74, 90), (196, 206, 220))), (LOCK, HR3(b, ((60, 44, 48), (132, 106, 108), (200, 176, 172)))), (HOOF, C3(b, ((80, 46, 22), (156, 98, 50), (206, 150, 90)))), (EYE, rgb(255, 240, 190) * one(b))))
    m.paint(FORM, paint, strength=0.4)
@form
def centaurcaster():
    q = HORSE; m = lady('Centaurcaster', leg=4.05, arm=1.5, w=0.86, ak=0.7, hk=0.95, lk=0.4, fk=0.4, waist=0.86, spine=1.1, bones=bonesof(q)); tg, HP, SP, CH, HD = unpack(m); elf(m, 1.12, eye=(0.022, 0.009, 0.011), ear=0.85); hp = m.hp; longhair(m, 0.42); [tg(hp(0.135 * s, -0.08, 0.02), (0.08 * s, -0.2, -1), 0.42, 0.06, HAIR, part=m.hair, flat=0.5, rings=7) for s in (1, -1)]
    m.ball(hp(0, -0.015, 0.07), (0.146, 0.156, 0.03), LEATHER, 'head', g=0.6, seg=18); [quill(m, hp(0.12, 0.04 + 0.03 * j, 0.09), (0.5 + 0.2 * j, 0.5, 1), 0.42 - 0.06 * j, 0.09, QUILL, 'head', (0.4, 1, 0)) for j in (0, 1)]
    N.girdle(m.bits, m.btree, CH.z - 0.06, 0.0, 0.17, 0.024, LEATHER, 'chest', far=0.4); cups(m, LEATHER, (0.12, 0.08, 0.105)); collar_ = K.lathe(m.bits, HD + V((0, 0, -0.06)), V((0, -0.1, 1)), [(0, 0.125), (0.035, 0.1), (0.07, 0.085)], TRIM, 'chest', sides=14)
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.045, 0.05, LEATHER, sides=13); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.05, 0.09, 0.02, CLOTH, f'lowerarm.{x}', sides=13) for t in (0.25, 0.6)]; [quill(m, m.on(f'lowerarm.{x}', 0.05)[0] + V((-0.02 * s, 0.09, 0.03 * j)), (-0.75 * s, 0.7, 0.3 * j), 0.34, 0.08, QUILL, f'lowerarm.{x}', (0, 0.3, 1)) for j in (-1, 0, 1)]
        c, d, r = m.on(f'upperarm.{x}', 0.45); ring(m.bits, c, d, r + 0.01, 0.05, 0.018, LEATHER, f'upperarm.{x}', sides=12)
    m.claws(0.1, 0.024, n=3, spread=0.08); horse(m, q); ruff(m, q, FUR, L=0.26)
    for nme, J in steed(q).items():
        a, k, f, _ = J; c = q['cannon']; lap(m, f'leg_{nme}_0', a.lerp(k, 0.9), a.lerp(k, 1.0), c * 1.45 + 0.03, c * 1.45 + 0.025, LEATHER); [quill(m, a.lerp(k, 0.95) + V((0.12 * (1 if nme[1] == 'l' else -1), 0.02 * j, 0)), (0.25 * (1 if nme[1] == 'l' else -1), 0.35 * j, -1), 0.32, 0.09, QUILL, f'leg_{nme}_0', (1, 0, 0)) for j in (0, 1)]
    gallop(m, q, [('Spellcast_Shoot', 0.45)])
    def paint(b):
        sk = C3(b, ((82, 66, 130), (158, 142, 204), (216, 206, 242)), 4.0); sw = np.abs(np.sin(b.z * 21 + 2.2 * np.sin(b.ax * 22))); sk2 = mix(sk, rgb(84, 90, 190) * b.occ, ss(0.16, 0.05, sw) * ss(0.02, 0.1, b.ax) * (b.z < CH.z - 0.1) * 0.8); bu = C3(b, ((16, 34, 84), (44, 86, 166), (112, 164, 230))); hd = HR3(b, MANE)
        return b.layer(waist(b, m, sk2, rgb(82, 66, 130), 0.55), ((LEGS, hd), (HIDE, stripes(b, q, hd)), (HEAD, facepaint(b, m, sk, rgb(80, 60, 140), rgb(130, 80, 150))), (HAIR, HR3(b, ((120, 92, 44), (212, 180, 108), (252, 236, 178)))), (FUR, HR3(b, ((20, 10, 12), (56, 32, 34), (106, 70, 68)))), (LEATHER, bu), (CLOTH, C3(b, ((110, 38, 6), (212, 98, 26), (250, 164, 80)))), (QUILL, mix(mix(rgb(230, 236, 240), rgb(70, 140, 200), ss(0.2, 0.6, b.g)), rgb(20, 40, 90), ss(0.75, 1, b.g)) * b.occ), (TRIM, MT(b, (130, 90, 30), (240, 200, 110))), (CLAW, b.horn(rgb(24, 20, 34), rgb(66, 58, 84), rgb(150, 140, 170))), (LOCK, HR3(b, ((60, 44, 48), (132, 106, 108), (200, 176, 172)))), (HOOF, C3(b, ((80, 46, 22), (156, 98, 50), (206, 150, 90)))), (EYE, rgb(200, 220, 255) * one(b))))
    m.paint(FORM, paint, strength=0.6)


@form
def dryad():
    q = FAWN; m = lady('Dryad', leg=3.72, arm=1.5, w=0.84, ak=0.66, hk=0.95, lk=0.36, fk=0.3, waist=0.88, spine=1.05, bones=bonesof(q)); tg, HP, SP, CH, HD = unpack(m); elf(m, 1.1, eye=(0.028, 0.011, 0.015), ear=1.3); hp = m.hp; mane(m, 0.62, 0.075, n=11, a0=1.05, cap=(0.14, 0.152, 0.145))
    [quill(m, hp(0.13 * math.sin(a), -0.13 * math.cos(a) + 0.01, 0.1), (0.7 * math.sin(a), -0.35 * math.cos(a), 1), 0.13, 0.095, FIN, 'head', (math.sin(a), -math.cos(a), 0.2), 0.014, 0.55) for a in np.linspace(-1.9, 1.9, 9)]
    for s, x in SIDES:
        P = [hp(0.07 * s, -0.07, 0.12), hp(0.12 * s, -0.09, 0.22), hp(0.18 * s, -0.05, 0.28), hp(0.18 * s, -0.03, 0.4)]; tube(m, P, lambda t: 0.028 * (1 - 0.6 * t), CLAW, 'head', n=12, sides=7); tg(P[1], (0.6 * s, -0.6, 0.9), 0.13, 0.026, CLAW, rings=4); tg(P[2], (1 * s, 0.1, 0.6), 0.13, 0.024, CLAW, rings=4)
        c, d, r = m.on(f'upperarm.{x}', 0.6); m.cuff(f'upperarm.{x}', 0.45, 0.78, 0.014, 0.02, SHIN, sides=12); [ring(m.bits, *m.on(f'upperarm.{x}', t)[:2], m.on(f'upperarm.{x}', t)[2] + 0.02, 0.035, 0.014, TRIM, f'upperarm.{x}', sides=12) for t in (0.45, 0.78)]
        W = [m.on(f'lowerarm.{x}', t) for t in np.linspace(0.05, 0.95, 9)]; cord(m, [c_ + V((0, math.cos(4.5 * i / 2), math.sin(4.5 * i / 2))) * (r_ + 0.012) for i, (c_, _, r_) in enumerate(W)], 0.014, FIN, f'lowerarm.{x}', n=26, sides=5)
    cups(m, FIN, (0.118, 0.08, 0.108)); [quill(m, (m.front(0.1 * s + 0.05 * j, CH.z + 0.02) or CH) + V((0, -0.05, -0.02)), (0.25 * s + 0.45 * j, -0.12, 1), 0.19, 0.12, FIN, 'chest', (0, -1, 0.15), 0.014, 0.5) for s in (1, -1) for j in (-1, 0, 1)]
    horse(m, q); ruff(m, q, FUR, 14, 0.18, 0.09); [tg(V((0, -0.16, q['belly'] + 0.12 - 0.06 * i)), (0.3 * j, -0.5, -1), 0.17, 0.08, FUR, 'barrel', part=m.hair, flat=0.5, rings=4) for i in range(2) for j in (-1, 0, 1)]
    m.staff(-0.75, 0.95, 0.022, LEATHER, wob=0.02); hl = N.slot('r'); quill(m, hl(0, 0.92, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.38, 0.15, METAL, 'hand.r', hl(0, 0, 1) - hl(0, 0, 0), 0.02, 0.45); [quill(m, hl(0, 0.9, 0), hl(0.8 * i, 0.5, 0) - hl(0, 0, 0), 0.18, 0.08, FIN, 'hand.r', hl(0, 0, 1) - hl(0, 0, 0)) for i in (1, -1)]
    gallop(m, q, [('Throw', 0.6), ('1H_Melee_Attack_Stab', 0.35)], light=True)
    def paint(b):
        sk = C3(b, ((30, 64, 18), (90, 142, 52), (158, 202, 102)), 4.0); hd = HR3(b, ((74, 40, 30), (148, 94, 74), (202, 150, 122))); sp = ss(0.62, 0.72, b.noise(17.0, 1, 7)); hd = mix(hd, rgb(226, 200, 172) * b.occ, sp * 0.7 * ss(q['belly'] - 0.1, q['belly'] + 0.08, b.z)); lg = mix(hd, HR3(b, ((86, 78, 78), (152, 140, 136), (206, 194, 188))), ss(0.95, 0.6, b.z))
        return b.layer(waist(b, m, sk, rgb(30, 64, 18), 0.6), ((LEGS, lg), (HIDE, hd), (HEAD, facepaint(b, m, sk, rgb(56, 74, 30), rgb(150, 60, 50))), (HAIR, HR3(b, ((74, 18, 8), (152, 50, 28), (216, 108, 66)))), (FUR, HR3(b, ((86, 48, 36), (160, 104, 82), (216, 170, 142)))), (FIN, mix(C3(b, ((96, 34, 14), (174, 84, 40), (226, 150, 84))), rgb(214, 160, 70), ss(0.6, 1, b.g) * 0.5)), (SHIN, C3(b, ((12, 70, 70), (40, 138, 132), (120, 208, 196)))), (TRIM, MT(b, (110, 78, 40), (226, 184, 120))), (METAL, MT(b, (120, 92, 30), (248, 218, 120))), (LEATHER, C3(b, ((60, 30, 16), (122, 70, 40), (182, 124, 78)))), (CLAW, b.horn(rgb(44, 28, 22), rgb(98, 70, 54), rgb(170, 138, 110))), (HOOF, C3(b, ((34, 28, 28), (76, 66, 64), (134, 122, 118)))), (EYE, rgb(190, 255, 80) * one(b))))
    m.paint(FORM, paint, strength=0.7)



STAG = dict(FAWN, fx=0.15, hx=0.175, z=1.5, y1=0.98, r=0.27, belly=1.26, front=0.15, haunch=0.21, cannon=0.056)
@form
def celebras():
    q = STAG; m = make('Celebras', dict(leg=3.6, sh=0.34, arm=1.55, w=1.0, ak=0.92, lk=0.4, hk=1.05, fk=0.3, toes=0, fingers=3, waist=0.92, wide=1.35), bones=bonesof(q)); tg, HP, SP, CH, HD = unpack(m); elf(m, 1.12, eye=(0.026, 0.011, 0.014), ear=1.5); hp = m.hp; mane(m, 0.5, 0.07, n=11, a0=1.1, cap=(0.14, 0.152, 0.145))
    [tg(hp(0.03 * j, -0.13, -0.13), (0.1 * j, -0.3, -1), 0.34 - 0.05 * abs(j), 0.06, HAIR, part=m.hair, rings=6) for j in (-2, -1, 0, 1, 2)]
    for s, x in SIDES:
        P = [hp(0.07 * s, -0.04, 0.12), hp(0.2 * s, -0.04, 0.3), hp(0.36 * s, 0.0, 0.42), hp(0.36 * s, 0.02, 0.66), hp(0.46 * s, 0.02, 0.86)]; tube(m, P, lambda t: 0.042 * (1 - 0.65 * t), CLAW, 'head', n=16, sides=7)      # antlers, a tine at each bend
        [tg(P[i], (a * s, b, 1), L, 0.036, CLAW, 'head', rings=5) for i, a, b, L in ((1, -0.35, -0.3, 0.26), (2, 1.0, 0.0, 0.3), (2, 0.5, -0.6, 0.24), (3, -0.5, 0.0, 0.26))]
        m.cuff(f'lowerarm.{x}', 0.15, 0.6, 0.03, 0.04, SHIN, sides=12); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.035, 0.035, 0.016, TRIM, f'lowerarm.{x}', sides=12) for t in (0.17, 0.58)]; [quill(m, bh(f'upperarm.{x}') + V((0.02 * s + 0.05 * i * s, 0.06 * j, 0.1 - 0.03 * i)), ((0.5 + 0.3 * i) * s, 0.35 * j, 0.7 - 0.5 * i), 0.24, 0.12, FIN, 'chest', (0.3 * s, 0, 1), 0.014, 0.5) for i in (0, 1, 2) for j in (-1, 0, 1)]
    c, d, r = m.on('lowerarm.l', 0.95); [tg(c + V((0.02, 0.05 * j, 0.0)), (1, 0.45 * j, -0.12 - 0.12 * abs(j)), 0.62 - 0.08 * abs(j), 0.055, LOCK, 'hand.l', rings=8, bend=V((0, 0, -1)), bendk=0.5) for j in (-2, -1, 0, 1, 2)]; m.cuff('lowerarm.l', 0.55, 1.0, 0.02, 0.05, LOCK, sides=11)      # the left hand all roots
    horse(m, q); ruff(m, q, FUR, 16, 0.24, 0.1); [tg(V((0, -0.18, q['belly'] + 0.14 - 0.07 * i)), (0.35 * j, -0.5, -1), 0.24, 0.09, FUR, 'barrel', part=m.hair, flat=0.5, rings=4) for i in range(3) for j in (-1, 0, 1)]
    for n, J in steed(q).items():      # pale shaggy hair from the knee to the hoof
        k, f = J[1], J[2]; [tg(k.lerp(f, t) + V((math.sin(a), -math.cos(a), 0)) * 0.05, V((0.4 * math.sin(a), -0.4 * math.cos(a), -1)), 0.24, 0.085, BONE2_, f'leg_{n}_{1 if t < 0.75 else 2}', part=m.hair, flat=0.5, rings=4) for t in (0.35, 0.65, 0.95) for a in np.linspace(0, math.tau, 8)[:-1]]
    [quill(m, V((0.1 * j, 0.25 + 0.17 * i, q['belly'] + q['r'] * 0.93)), (0.5 * j, 0.8, 0.45), 0.22, 0.11, FIN, 'barrel', (0, -0.3, 1), 0.014, 0.5) for i in range(5) for j in (-1, 0, 1)]
    gallop(m, q, [('Throw', 0.6), ('1H_Melee_Attack_Stab', 0.35)], light=True)
    def paint(b):
        sk = C3(b, ((20, 54, 34), (66, 118, 78), (134, 184, 124)), 4.0); hd = HR3(b, ((14, 12, 10), (44, 36, 28), (88, 74, 58)))
        return b.layer(waist(b, m, sk, rgb(16, 44, 26), 0.6), ((LEGS, hd), (HIDE, hd), (HEAD, facepaint(b, m, sk, rgb(30, 50, 26), rgb(90, 60, 40))), (HAIR, HR3(b, ((40, 44, 10), (104, 108, 32), (176, 172, 76)))), (FUR, HR3(b, ((22, 34, 14), (60, 80, 36), (112, 130, 70)))), (BONE2_, HR3(b, ((78, 70, 40), (156, 144, 96), (222, 212, 160)))), (FIN, mix(C3(b, ((18, 44, 14), (52, 96, 34), (110, 150, 62))), rgb(150, 120, 40), ss(0.6, 1, b.g) * 0.4)), (SHIN, C3(b, ((84, 26, 10), (170, 70, 30), (226, 130, 76)))), (TRIM, MT(b, (110, 78, 30), (232, 186, 96))), (LOCK, C3(b, ((24, 22, 14), (64, 58, 40), (112, 102, 74)), 6.0)), (CLAW, b.horn(rgb(26, 28, 14), rgb(74, 76, 44), rgb(140, 138, 92))), (HOOF, C3(b, ((20, 22, 26), (52, 56, 62), (100, 104, 110)))), (EYE, rgb(200, 255, 120) * one(b))))
    m.paint(FORM, paint, strength=0.7)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
