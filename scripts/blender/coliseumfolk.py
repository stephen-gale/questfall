# The Trial of the Crusader's (Man, outkit.py; templefolk.py's and ulduarfolk.py's kit), each off its own WoW picture:
#
#   icehowl       a frost beast on his knuckles: two ram's horns as thick as his arms sweeping out and down to iron-bound tips, a
#                 white beard, white shag to the elbow over blue hide
#   jaraxxus      an eredar lord: red and bare-chested, bronze plates on his shoulders, a belt of gold rings over a brown kilt, red
#                 bracers and greaves, a mace like a wheel with a fire in its hub
#   fjola, eydis  the twin Val'kyr: hovering women in winged helms, two crescents of feathers curling up behind them; Fjola pale and
#                 blue-lit with a hammer, Eydis dusky with a curved sword
#   snobold       a kobold of the ice: a great snout with whiskers and a beard, a bowl of meat on his back, boards on his feet
#   gorgrim       an orc death knight, all in blue-black plate, horned shoulders and collar, a red-bladed axe
#   champwarrior  an oxkin in tan and bronze plate: a helm with long level horns, shoulders like barrels with a spike each
#   champwarlock  an orc in a purple robe, a spiked hood and two tall horned shoulders
#   champpaladin  an elf in red and gold plate, a crested helm, a blade of green light
#   champrogue    a troll in red and black leather, a spiked helm, shoulders tipped with yellow light, two knives
#   champpriest   a dead man in a long blue and orange robe, a bone mask, a horned hood, long pale claws
#
#   python scripts/blender/coliseumfolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: mobs/<form>/reference-brief.md, models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ulduarfolk import *
from ulduarfolk import FORMS as _U
from gurubfolk import trollface, ears as trollears
from outraids import orcface
from tempestfolk import casque, plated, armour, longears, filigree
_U.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
def tube(m, P, r, pid, bone, n=14, **k): pipe(m, [curve_([V(p) for p in P], i / (n - 1)) for i in range(n)], r if callable(r) else (lambda t: r), pid, bone, **{'sides': 8, **k})
def unpack(m): return m.tg, m.HP, m.SP, m.CH, m.HD


@form
def icehowl():
    m = giant('Icehowl', leg=2.0, sh=0.6, arm=2.45, w=1.6, ak=2.1, lk=1.3, hk=2.8, fk=1.5, wide=1.9, belly=0.5, hump=1.0, spine=1.05, fingers=0, bend={'spine': 10, 'chest': 24, 'head': -32}); tg, HP, SP, CH, HD = unpack(m)
    def sculpt(hb):
        hb(0, 0.03, 0.05, 0.16, 1.1, 1.1, 1.0); hb(0, -0.09, -0.03, 0.12, 1.25, 0.95, 0.95); hb(0, -0.15, 0.055, 0.06, 2.3, 0.8, 0.5); hb(0, -0.2, -0.015, 0.045, 1.2, 0.9, 1.0); hb(0, -0.15, -0.12, 0.085, 1.5, 0.9, 0.7)
        for s in (1, -1): hb(0.065 * s, -0.17, 0.015, 0.03, 1.2, 0.8, 0.7, neg=True)
    m.head((0, -0.26, 0.22), sculpt, 1.7); hp = m.hp; m.eyes(0.068, 0.02, (0.034, 0.016, 0.018), -0.25)
    for s in (1, -1):
        # the horns: out of the crown, over and down outside the arms, ridged, iron and hide about the ends
        P = [hp(0.08 * s, 0.0, 0.13), hp(0.28 * s, -0.02, 0.4), hp(0.6 * s, -0.08, 0.36), hp(0.74 * s, -0.16, 0.0), hp(0.74 * s, -0.3, -0.34), hp(0.98 * s, -0.42, -0.46)]
        tube(m, P, lambda t: (0.235 * (1 - 0.62 * t ** 1.3) + 0.012 * math.sin(75 * t)), BONE, 'head', n=30, sides=11); c = lambda t: curve_([V(p) for p in P], t)
        for t, h, r_ in ((0.8, 0.26, 0.17), (0.96, 0.12, 0.125)): d = (c(min(1, t + 0.03)) - c(t - 0.03)).normalized(); ring(m.bits, c(t), d, r_, h, 0.03, LEATHER if t < 0.9 else METAL, 'head', sides=12)
        tg(hp(0.17 * s, -0.02, 0.0), (1 * s, 0.35, 0.2), 0.36, 0.09, HEAD, flat=0.35)
    lathe(m, hp(0, 0.09, 0.14), (0, 0.5, 1), [(0, 0.17), (0.02, 0.2), (0.14, 0.17), (0.2, 0.08), (0.21, 0)], METAL, 'head', 10)       # an iron cap between them
    leaves(m, 0.62, 0.15, rows=5, wide=1.25)
    def shag(tree, c, r, n, L, w, bone, d=(0, 0, -1), out=0.4):
        for i in range(n): a = math.tau * i / n; q = V((math.cos(a) * r, math.sin(a) * r, 0)); tg(V(c) + q, V((math.cos(a) * out, math.sin(a) * out, 0)) + V(d), L, w, FUR, bone, part=m.hair, flat=0.45, rings=5, bend=V((0, 0, -1)), bendk=0.5, profile=lambda t: 1 - 0.9 * t ** 2.2)
    for j in range(4):      # the ruff on shoulders and back
        n = 16
        for i in range(n): a = math.tau * (i + 0.5 * (j % 2)) / n; loc, q = m.at(a, CH.z + 0.34 - 0.16 * j, far=2.4, c=(0, CH.y)); loc is not None and abs(loc.x) < 0.95 and tg(loc - q * 0.08, q * 0.35 + V((0, 0, -1)), 0.42, 0.17, FUR, 'chest' if j < 3 else 'spine', part=m.hair, flat=0.45, rings=5, bend=V((0, 0, -1)), bendk=0.5, profile=lambda t: 1 - 0.9 * t ** 2.2)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); [tg(u + V((0.05 * i * s, -0.3 + 0.15 * k, 0.2 - 0.05 * i)), (1 * s, 0.4 * (k - 2) * 0.5, 0.1), 0.42, 0.18, FUR, 'chest' if i < 2 else f'upperarm.{x}', part=m.hair, flat=0.45, bend=V((0, 0, -1)), bendk=1.2) for i in range(0, 5, 2) for k in range(5)]
        for bone, ts in ((f'upperarm.{x}', (0.2, 0.55, 0.9)), (f'lowerarm.{x}', (0.12, 0.38))):
            for t in ts:
                c, d, r = m.on(bone, t); e1 = d.cross(V((0, 1, 0))).normalized(); e2 = d.cross(e1).normalized()
                for i in range(11): a = math.tau * i / 11; q = e1 * math.cos(a) + e2 * math.sin(a); tg(c + q * (min(r, 0.34) - 0.06), q * 0.4 + d * 0.8 + V((0, 0, -0.6)), 0.6, 0.21, FUR, bone, part=m.hair, flat=0.45, rings=5, bend=V((0, 0, -1)), bendk=0.6, profile=lambda t: 1 - 0.9 * t ** 2.2)
        c, d, r = m.on(f'lowerarm.{x}', 0.86); ring(m.bits, c, d, r + 0.03, 0.12, 0.05, LEATHER, f'lowerarm.{x}', sides=13)
        c, d, r = m.on(f'upperleg.{x}', 0.4); shag(None, c, r - 0.04, 11, 0.36, 0.15, f'upperleg.{x}')
    m.claws(0.24, 0.1, n=4, spread=0.24, droop=0.6); m.toeclaws(0.2, 0.09, 3)
    def paint(b):
        bl = muscle(b, m, C3(b, ((14, 38, 84), (38, 92, 160), (96, 156, 212)), 3.0), rgb(12, 34, 76), 0.4); fur = b.fur(rgb(168, 158, 136), rgb(238, 230, 208), rgb(255, 253, 244)); bel = mix(bl, fur * 0.8, ss(0.25, 0.7, b.front) * ss(0.6, 0.3, b.ax) * (b.z < SP.z + 0.1))
        rid = 0.82 + 0.2 * np.sin(b.z * 60) * np.cos(b.x * 40)
        return b.layer(bel, ((LEGS, bl), (HEAD, mix(bl, rgb(200, 206, 214), ss(0.2, 0.3, (b.z - m.HC.z) / m.hs) * 0.8)), (HAIR, HR3(b, ((150, 150, 150), (232, 228, 214), (255, 255, 250)))), (FUR, fur), (BONE, C3(b, ((166, 134, 80), (232, 208, 148), (255, 244, 200)), 5.0) * rid), (LEATHER, C3(b, ((40, 18, 12), (94, 48, 32), (146, 88, 62)))), (METAL, MT(b, (40, 52, 70), (140, 164, 190))), (CLAW, b.horn(rgb(20, 24, 40), rgb(60, 70, 96), rgb(130, 142, 170))), (EYE, rgb(255, 214, 80) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.84, glow=[EYE], strength=0.7)


@form
def jaraxxus():
    m = Man(KK, OUT, 'Jaraxxus', leg=3.75, sh=0.43, arm=1.6, w=1.18, ak=1.1, lk=1.05, hk=1.3, fk=1.1, waist=0.78, toes=0, fingers=3, wide=1.5, bend={'chest': 4, 'head': -6}, body_ratio=0.085); tg, HP, SP, CH, HD = unpack(m)
    visage(m, 1.35, at=(0, -0.05, 0.25), brow=1.1, jaw=1.05, eye=(0.026, 0.01, 0.013)); hp = m.hp
    for k in (-1, 0, 1): tg(hp(0.05 * k, -0.08, 0.14), (0.18 * k, 0.25, 1), 0.2 if k else 0.27, 0.07, HEAD, flat=0.5)
    for s in (1, -1): tg(hp(0.12 * s, 0.02, 0.01), (0.6 * s, 0.6, 0.7), 0.26, 0.07, HEAD, flat=0.35, rings=7); tube(m, [hp(0.05 * s, -0.13, -0.13), hp(0.07 * s, -0.17, -0.22), hp(0.05 * s, -0.17, -0.33)], lambda t: 0.024 * (1 - 0.6 * t), HEAD, 'head', n=7, sides=6)
    tube(m, [hp(0, -0.14, -0.14), hp(0, -0.18, -0.26), hp(0, -0.17, -0.38)], lambda t: 0.028 * (1 - 0.6 * t), HEAD, 'head', n=7, sides=6)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')      # broad plates of bronze, rolled at the edge, a boss on each
        for i in range(3): m.shell(s, x, (-0.1 + 0.17 * i, 0, 0.12 - 0.05 * i), (0.25, 0.34 - 0.03 * i, 0.1), PLATE, 0.08 + 0.28 * i, 0.7, bone='chest' if i < 2 else f'upperarm.{x}')
        slab(m, [(u.x + a * s, u.z + c) for a, c in ((-0.16, 0.06), (0.16, 0.0), (0.44, 0.1), (0.5, 0.2), (0.16, 0.22), (-0.1, 0.24))][::s], u.y - 0.2, u.y + 0.24, PLATE, 'chest', 0.8); lathe(m, u + V((0.04 * s, -0.25, 0.12)), (0.1 * s, -1, 0.1), [(0, 0.13), (0.03, 0.13), (0.05, 0.08), (0.04, 0.05), (0.08, 0.0)], TRIM, 'chest', 12)
        m.cuff(f'lowerarm.{x}', 0.1, 1.0, 0.05, 0.06, FIN, th=0.045, sides=13); rings(m, f'lowerarm.{x}', (0.12, 0.55, 0.96), 0.055, 0.05, 0.03, PLATE, 13); c, d, r = m.on(f'lowerarm.{x}', 0.2); tg(c + V((0.02 * s, 0.03, r)), (-0.6 * s, 0.3, 1), 0.36, 0.13, FIN, f'lowerarm.{x}', flat=0.4)
        k = bh(f'lowerleg.{x}'); m.cuff(f'lowerleg.{x}', -0.02, 0.98, 0.06, 0.06, FIN, th=0.05, sides=13); rings(m, f'lowerleg.{x}', (0.05, 0.5, 0.95), 0.065, 0.05, 0.03, PLATE, 13); m.ball(k + V((0, -0.17, 0.04)), (0.13, 0.07, 0.16), FIN, f'lowerleg.{x}', g=0.8); tg(k + V((0, -0.19, 0.1)), (0, -0.15, 1), 0.22, 0.09, PLATE, f'lowerleg.{x}', flat=0.4); m.cuff(f'upperleg.{x}', 0.62, 1.0, 0.03, 0.06, FIN, th=0.04, sides=13)
    boots(m, FIN, 0.72)
    # the belt: gold rings laid over one another, two chains swinging under it, a brown kilt in ragged panels
    m.belt(0.1, 0.12, LEATHER, th=0.05)
    for i in range(12): p, q = m.at(math.tau * i / 12, HP.z + 0.1); p is not None and ring(m.bits, p + q * 0.07, q, 0.075, 0.03, 0.022, TRIM, 'hips', sides=12)
    for z_, L in ((0.0, 0.14), (-0.08, 0.2)):
        for a0, a1 in ((-0.9, 0.0), (0.0, 0.9)): A = [m.at(a0 + (a1 - a0) * t, HP.z + z_)[0] for t in (0, 1)]; all(p is not None for p in A) and tube(m, [A[0] + V((0, -0.08, 0)), A[0].lerp(A[1], 0.5) + V((0, -0.14, -L)), A[1] + V((0, -0.08, 0))], lambda t: 0.024 * (0.7 + 0.5 * abs(math.sin(t * 30))), TRIM, 'hips', n=20, sides=6)
    for k in range(9): a = -2.6 + 5.2 * k / 8; p, q = m.at(a, HP.z + 0.02); p is not None and N.panel(m.bits, [p + q * (0.045 + 0.1 * t) + V((0, 0, -0.02 - (0.46 + 0.08 * (k % 2)) * t)) for t in np.linspace(0, 1, 5)], 0.24, 0.03, CLOTH, 'hips' if abs(a) < 0.5 or abs(a) > 2.4 else f"upperleg.{'l' if a > 0 else 'r'}", taper=0.35)
    # the mace: a wheel, white-rimmed and red, notched, a pale hub with a fire through it
    hl = m.staff(-0.45, 0.95, 0.045, FIN); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); X = (hl(0, 0, 1) - hl(0, 0, 0)).normalized(); E = X.cross(d); c = hl(0, 1.12, 0)
    lathe(m, c - X * 0.07, X, [(0, 0.12), (0.0, 0.34), (0.04, 0.38), (0.1, 0.38), (0.14, 0.34), (0.14, 0.12)], GEM, 'hand.r', 18); m.ball(c, (0.15, 0.15, 0.15), BONE, 'hand.r', g=1)
    for i in range(9): a = math.tau * i / 9; q = d * math.cos(a) + E * math.sin(a); a != 0 and block(m, c + q * 0.4, (0.13, 0.13, 0.17), q, X, BONE, 'hand.r', 0.8)
    for q, L in ((X, 0.3), (X * -1, 0.3), (d, 0.62)): tg(c + q * 0.1, q, L, 0.085, GLOW, 'hand.r', rings=6)
    tg(c + d * 0.34 + E * 0.1, d + E * 0.7, 0.3, 0.12, GEM, 'hand.r', flat=0.3); tg(c + d * 0.34 - E * 0.1, d - E * 0.7, 0.3, 0.12, GEM, 'hand.r', flat=0.3)
    def paint(b):
        sk = muscle(b, m, C3(b, ((92, 12, 6), (196, 42, 22), (240, 96, 60)), 3.0), rgb(92, 10, 6), 0.55); br = MT(b, (48, 36, 32), (176, 146, 122)); rd = MT(b, (70, 12, 12), (180, 62, 48)); rd = mix(rd, br, np.maximum(filigree(b, 5.0) * 0.5, ss(0.1, 0.04, b.g) * 0.7))
        return b.layer(sk, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(80, 8, 6), rgb(110, 20, 14))), (PLATE, br), (TRIM, MT(b, (110, 66, 18), (246, 200, 98))), (FIN, rd), (CLOTH, C3(b, ((30, 20, 10), (84, 60, 32), (136, 104, 62)))), (LEATHER, C3(b, ((30, 18, 10), (80, 52, 32), (130, 92, 60)))), (GEM, MT(b, (90, 4, 10), (226, 36, 44))), (BONE, C3(b, ((150, 110, 106), (228, 204, 196), (255, 246, 240)))), (GLOW, mix(rgb(255, 90, 10), rgb(255, 220, 90), b.g)), (EYE, rgb(200, 255, 90) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.86, glow=[EYE, GLOW], strength=0.7)


def twin(name, dark):
    def bones(eb):
        for s, x in SIDES: c = eb['chest'].head.copy(); a = eb.new(f'wing.{x}'); a.head = c + V((0.08 * s, 0.14, 0.2)); a.tail = c + V((0.7 * s, 0.3, 0.8)); a.parent = eb['chest']
    m = Man(KK, OUT, name, leg=2.75, lift=0.5, sh=0.225, arm=1.3, w=0.8, ak=0.68, lk=0.8, hk=0.85, fk=0.8, female=True, more=trunk, toes=0, fingers=3, waist=0.84, body_ratio=0.1, bend={'chest': 2, 'head': -2}, bones=bones); tg, HP, SP, CH, HD = unpack(m)
    visage(m, 1.05, female=True, brow=0.6, jaw=0.85, eye=(0.02, 0.008, 0.011)); hp = m.hp
    # the helm: a bowl down over the eyes to the nose, a feathered wing at each temple
    lathe(m, hp(0, 0.02, 0.0), (0, 0.1, 1), [(0, 0.12), (0, 0.158), (0.12, 0.162), (0.22, 0.13), (0.29, 0.05), (0.3, 0)], METAL, 'head', 16); slab(m, [(hp(a, 0, 0).x, hp(0, 0, c).z) for a, c in ((-0.12, 0.08), (0.12, 0.08), (0.12, -0.01), (0.03, -0.005), (0, -0.06), (-0.03, -0.005), (-0.12, -0.01))], hp(0, -0.17, 0).y, hp(0, -0.08, 0).y, METAL, 'head', 0.9)
    for s in (1, -1):
        for i in range(4): tg(hp(0.14 * s, 0.0 + 0.03 * i, 0.06 - 0.02 * i), (0.35 * s + 0.1 * i * s, 0.25 + 0.15 * i, 1 - 0.18 * i), 0.4 - 0.06 * i, 0.055, WING, flat=0.35)
        for i in range(3): tg(hp(0.07 * s, 0.09, -0.05), (0.3 * s * i, 0.4, -1), 0.42, 0.05, HAIR, part=m.hair, bend=V((0, 0.2, -1)), bendk=0.6, rings=7)
    # a breastplate cut low, a skull-buckled belt, a short ragged kilt, bands at the thigh
    N.girdle(m.bits, m.btree, CH.z + 0.02, 0.0, 0.2, 0.025, PLATE, 'chest', far=0.5); f = m.front(0, CH.z + 0.04) or CH
    for s in (1, -1): slab(m, [(a * s, CH.z + c) for a, c in ((0.0, -0.12), (0.17, -0.06), (0.22, 0.12), (0.12, 0.17), (0.0, 0.08))][::s], f.y - 0.06, f.y + 0.03, PLATE, 'chest', 0.84)
    m.belt(0.12, 0.13, LEATHER, th=0.035); f = m.front(0, HP.z + 0.12) or HP; m.ball(f + V((0, -0.05, 0)), (0.06, 0.03, 0.065), TRIM, 'hips', g=1); [m.ball(f + V((0.022 * s, -0.08, 0.01)), (0.014, 0.008, 0.016), MOUTH, 'hips', g=0) for s in (1, -1)]
    for k in range(9): a = -2.5 + 5.0 * k / 8; p, q = m.at(a, HP.z + 0.04); p is not None and tg(p + q * 0.02, q * 0.35 + V((0, 0, -1)), 0.24 if abs(a) > 0.7 else 0.17, 0.1, CLOTH, 'hips', flat=0.25, rings=4)
    for s, x in SIDES:
        m.shell(s, x, (0.02, 0, 0.03), (0.12, 0.13, 0.07), PLATE, 0.4); m.cuff(f'lowerarm.{x}', 0.1, 0.95, 0.015, 0.045, PLATE, th=0.025); rings(m, f'upperleg.{x}', (0.5,), 0.008, 0.06, 0.02, LEATHER); m.cuff(f'lowerleg.{x}', 0.1, 0.98, 0.02, 0.02, PLATE, th=0.025); k = bh(f'lowerleg.{x}'); tg(k + V((0, -0.1, -0.02)), (0, -0.12, 1), 0.2, 0.08, PLATE, f'lowerleg.{x}', flat=0.4)
        for bone in (f'hand.{x}', f'foot.{x}'): c = bh(bone).lerp(bt(bone), 0.6); [tg(c + V((0.03 * math.cos(a), 0.03 * math.sin(a), 0)), (0.4 * math.cos(a), 0.4 * math.sin(a), 1 if 'hand' in bone else -1), 0.2, 0.06, GLOW, bone, rings=4, bend=V((0, 0.3, 0.5)), bendk=0.4) for a in (0.4, 2.5, 4.6)]
        # a wing: a crescent of bone out of the back, up past the helm and over at the tip, feathers down its outer edge
        o = CH + V((0.08 * s, 0.17, 0.12)); P = [o, o + V((0.34 * s, 0.14, 0.12)), o + V((0.62 * s, 0.18, 0.5)), o + V((0.64 * s, 0.1, 0.96)), o + V((0.4 * s, 0.02, 1.24))]; cv = lambda t: curve_(P, t); tube(m, P, lambda t: 0.075 * (1 - 0.75 * t), WING, f'wing.{x}', n=16, sides=7, flat=0.7)
        for i in range(8):      # the wing's own sheet behind the feathers, in broad scalloped vanes
            t0, t1 = 0.12 + 0.86 * i / 8, 0.12 + 0.86 * (i + 1) / 8; p, q = cv(t0), cv(t1); dr = (q - p).normalized(); w_ = V((dr.z * s, 0, -dr.x * s)); w_ = (w_ if w_.x * s > 0 or t0 < 0.35 else w_) * 0.8 + V((0.1 * s, 0, -0.35)); L = 0.52 * (0.6 + 0.6 * math.sin(math.pi * min(1, t0 + 0.1)))
            a_, b_ = p + w_ * L * 1.1, q + w_ * L * 0.92; slab(m, [(v.x, v.z) for v in (p, q, b_, a_)][::-s], p.y + 0.02, p.y + 0.055, FIN if i % 2 else WING, f'wing.{x}', 0.96)
        n = 15
        for row, (L, w, off) in enumerate(((0.5, 0.2, 0.03), (0.3, 0.17, -0.03))):
            for i in range(n):
                t = (i + 0.5 + 0.4 * row) / (n + 0.4); p = cv(min(1, t)); dr = (cv(min(1, t + 0.04)) - cv(max(0, t - 0.04))).normalized(); w_ = V((dr.z * s, 0.05, -dr.x * s)); w_ = w_ if w_.x * s > 0 or t < 0.35 else w_; tg(p + V((0, off, 0)), w_ * 0.8 + V((0.1 * s, 0.1, -0.35)) - dr * 0.25, L * (0.6 + 0.6 * math.sin(math.pi * min(1, t * 1.05 + 0.05))), w, FIN if row == 0 else WING, f'wing.{x}', flat=0.13, rings=6, bend=V((0, 1, 0)), bendk=0.25, profile=lambda q: (0.6 + 0.6 * q) * (1 - q ** 5))
    hl = N.slot('r')
    if dark:       # a curved sword, green at the hilt
        N.haft(m.bits, hl, -0.14, 0.12, 0.024, LEATHER, 'hand.r'); m.ball(hl(0, 0.13, 0), (0.05, 0.05, 0.05), GEM, 'hand.r', g=1); m.blade(hl, [(-0.05, 0.04, 0.13), (-0.03, 0.08, 0.32), (0.0, 0.13, 0.56), (0.07, 0.19, 0.78), (0.19, 0.22, 1.0)], METAL, th=0.024); [tg(hl(0, 0.12, 0), hl(q, 0.3, 0) - hl(0, 0, 0), 0.16, 0.045, TRIM, 'hand.r') for q in (1, -1)]
    else:          # a hammer, white with light
        N.haft(m.bits, hl, -0.3, 0.72, 0.026, LEATHER, 'hand.r'); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); X = (hl(0, 0, 1) - hl(0, 0, 0)).normalized(); c = hl(0, 0.76, 0); block(m, c, (0.36, 0.2, 0.2), X, d, GEM, 'hand.r', 0.86); [block(m, c + X * q, (0.07, 0.24, 0.24), X, d, METAL, 'hand.r', 0.86) for q in (0.16, -0.16)]
    for c, a, k in (('Idle', 9, 1), ('Running_A', 15, 1), ('1H_Melee_Attack_Chop', 20, 1), ('Hit_A', 14, 0.5), ('Death_A', -34, 0.25)): O.key(c, lambda t, a=a, k=k: {f'wing.{x}': ((0, 0, 1), s * a * O.S(t, k, 0)) for s, x in SIDES})
    def paint(b):
        sk = C3(b, ((44, 44, 66), (94, 92, 128), (156, 152, 186)) if dark else ((30, 96, 132), (92, 178, 210), (186, 236, 248)), 4.0); mt = MT(b, (34, 38, 52), (152, 164, 186)) if dark else MT(b, (54, 72, 88), (206, 226, 236)); lt = C3(b, ((22, 16, 18), (62, 46, 44), (108, 84, 76)))
        wg = b.fur(*((rgb(24, 28, 52), rgb(74, 86, 128), rgb(164, 180, 214)) if dark else (rgb(70, 110, 136), rgb(158, 204, 222), rgb(240, 252, 255)))); w2 = wg * 0.8
        lg = np.where(b.z > bh('lowerleg.l').z + 0.02, sk, lt)
        return b.layer(sk, ((LEGS, lg), (HEAD, facepaint(b, m, sk, rgb(24, 26, 44), rgb(70, 60, 90))), (HAIR, HR3(b, ((60, 62, 80), (140, 146, 170), (226, 232, 244)) if dark else ((120, 110, 90), (206, 198, 176), (252, 250, 240)))), (METAL, mt), (PLATE, mt * 0.8), (LEATHER, lt), (CLOTH, C3(b, ((18, 26, 26), (44, 60, 58), (84, 104, 98)))), (TRIM, MT(b, (60, 60, 70), (214, 214, 222))), (WING, wg), (FIN, w2), (MOUTH, rgb(8, 8, 14) * one(b)), (GEM, mix(rgb(30, 190, 120), rgb(190, 255, 220), b.g) if dark else mix(rgb(150, 214, 255), rgb(255, 255, 255), b.g)), (GLOW, mix(rgb(150, 70, 220), rgb(240, 190, 255), b.g) if dark else mix(rgb(90, 190, 255), rgb(236, 252, 255), b.g)), (EYE, rgb(190, 230, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.88, glow=[EYE, GLOW, GEM], strength=0.7)
@form
def fjola(): twin('Fjola', False)
@form
def eydis(): twin('Eydis', True)


@form
def snobold():
    m = Man(KK, OUT, 'Snobold', leg=1.15, sh=0.27, arm=1.3, w=0.94, ak=0.85, lk=0.8, hk=1.25, fk=1.0, wide=1.6, belly=0.35, hump=0.5, waist=1.05, toes=0, fingers=3, bend={'spine': 16, 'chest': 22, 'head': -34}); tg, HP, SP, CH, HD = unpack(m)
    def sculpt(hb):      # a long head, broadest at the end of its square snout
        hb(0, 0.05, 0.05, 0.16, 0.95, 1.1, 0.95); hb(0, -0.1, 0.02, 0.125, 1.0, 1.2, 0.9); hb(0, -0.25, -0.03, 0.105, 1.1, 1.0, 0.95); hb(0, -0.31, 0.0, 0.07, 1.4, 0.8, 0.9); hb(0, -0.18, -0.12, 0.08, 1.25, 1.5, 0.6)
        for s in (1, -1): hb(0.075 * s, -0.03, 0.12, 0.045, 1.4, 1.2, 0.7); hb(0.05 * s, -0.375, 0.0, 0.026, 0.8, 1, 1, neg=True)
    m.head((0, -0.14, 0.1), sculpt, 1.55, ratio=0.17); hp = m.hp
    for s in (1, -1):
        m.ball(hp(0.092 * s, -0.17, 0.1), (0.045, 0.04, 0.036), MOUTH, 'head', g=0); m.ball(hp(0.098 * s, -0.195, 0.102), (0.032, 0.03, 0.024), EYE, 'head', g=1); tg(hp(0.03 * s, -0.215, 0.125), (0.9 * s, 0.25, 0.42), 0.17, 0.034, HAIR, rings=4); m.ball(hp(0.05 * s, -0.372, 0.0), (0.03, 0.02, 0.022), MOUTH, 'head', g=0)
        tg(hp(0.13 * s, 0.05, 0.08), (1 * s, 0.35, 0.35), 0.34, 0.14, HEAD, flat=0.35, rings=6, profile=lambda t: 0.6 + 1.5 * t - 2.1 * t ** 2.6)
        for i in range(4): tg(hp(0.1 * s, -0.27, -0.02 - 0.02 * i), (1 * s, 0.15 - 0.25 * i, 0.25 - 0.22 * i), 0.5, 0.012, HAIR, sides=4, rings=5, bend=V((0, 0.3, -0.6)), bendk=0.4)
        tg(hp(0.075 * s, -0.3, -0.12), (0.1 * s, 0, -1), 0.2, 0.03, GEM)       # ice in the beard
    for k in range(5): tg(hp(0.03 * (k - 2), -0.33, -0.1), (0, -0.1, -1), 0.06, 0.028, BONE, rings=3)
    for i in range(3):
        for k in range(6 - i): q = (k - (5 - i) / 2) / 2.5; tg(hp(0.12 * q, -0.24 + 0.08 * i, -0.13), (0.3 * q, -0.2, -1), 0.32 - 0.04 * i, 0.075, HAIR, part=m.hair, flat=0.5, bend=V((0, 0.3, -1)), bendk=0.4)
    [tg(hp(0.03 * k, 0.02 + 0.05 * abs(k), 0.18), (0.3 * k, 0.9, 0.7), 0.24, 0.06, HAIR, part=m.hair) for k in (-1, 0, 1)]
    # the pack: a roll of hide and a wide clay bowl on top, meat in it, ice round its lip
    o = CH + V((0, 0.36, 0.3)); block(m, o + V((0, 0.04, -0.1)), (0.52, 0.34, 0.42), V((1, 0, 0)), V((0, 1, 0)), CLOTH, 'chest', 0.86); c = o + V((0, 0.0, 0.14)); lathe(m, c, (0, 0.08, 1), [(0, 0.1), (0.02, 0.22), (0.17, 0.46), (0.2, 0.47), (0.19, 0.42), (0.08, 0.2), (0.06, 0.0)], PLATE, 'chest', 14)
    for i, (x, y, a) in enumerate(((0.0, -0.05, 0.3), (0.17, 0.1, 1.4), (-0.18, 0.06, 2.4), (0.02, 0.2, 0.9), (-0.08, -0.2, 2.0), (0.14, -0.18, 0.2))): m.ball(c + V((x, y, 0.17)), (0.15, 0.08, 0.08), FIN, 'chest', rot((0, 0, 1), a), 0.3 + 0.12 * i, 9, 6)
    for i in range(9): a = math.tau * i / 9 + 0.3; tg(c + V((0.45 * math.sin(a), -0.45 * math.cos(a), 0.18)), (0, 0, -1), 0.14 + 0.09 * (i % 3), 0.032, GEM, 'chest', rings=4)
    for s in (1, -1): A = [m.at(q * s, z)[0] for q, z in ((2.2, CH.z + 0.1), (0.75, CH.z + 0.1), (0.6, SP.z), (1.7, HP.z + 0.1))]; all(p is not None for p in A) and tube(m, [p + V((0, -0.015, 0)) for p in A], 0.035, LEATHER, 'chest', n=10, sides=6, flat=0.5)
    f = m.front(0.15, CH.z) or CH; ring(m.bits, f + V((0, -0.05, 0)), V((0, -1, 0)), 0.055, 0.025, 0.018, METAL, 'chest', sides=4)
    m.band(CH.z - 0.12, 0.3, CLOTH, 'spine', th=0.03); m.belt(0.05, 0.1, LEATHER, th=0.04); m.skirt(HP.z + 0.04, HP.z - 0.22, 0.25, 0.32, CLOTH, wave=0.08, folds=8, legs=0.8, rows=4, n=20)
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.1, 0.95, 0.03, 0.06, LEATHER, th=0.03, sides=11); rings(m, f'lowerarm.{x}', (0.5,), 0.05, 0.05, 0.03, TRIM, 11); f_ = bh(f'foot.{x}')
        slab(m, [(f_.x - 0.17, 0.0), (f_.x + 0.17, 0.0), (f_.x + 0.17, 0.07), (f_.x - 0.17, 0.07)], f_.y - 0.52, f_.y + 0.26, TRIM, f'foot.{x}', 0.8); [ring(m.bits, V((f_.x, f_.y - y, 0.1)), V((0, 1, 0)), 0.13, 0.06, 0.025, LEATHER, f'foot.{x}', sides=10) for y in (0.06, 0.2)]
    T = [HP + V((0, 0.2, 0)), HP + V((0, 0.42, -0.1)), HP + V((0.12, 0.6, 0.15)), HP + V((0.14, 0.72, 0.5))]; tube(m, T, lambda t: 0.05 * (1 - 0.8 * t), HEAD, 'hips', n=12, sides=7)
    hl = m.staff(-0.3, 0.62, 0.035, TRIM); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); X = (hl(0, 0, 1) - hl(0, 0, 0)).normalized(); [tg(hl(0, 0.56, 0), X * q + d * 0.05, 0.42, 0.065, METAL, 'hand.r', bend=d * -1, bendk=0.7, flat=0.6) for q in (1, -1)]; block(m, hl(0, 0.56, 0), (0.12, 0.13, 0.13), X, d, METAL, 'hand.r', 0.9)
    def paint(b):
        sk = C3(b, ((52, 36, 58), (118, 84, 112), (186, 146, 166)), 4.0); hd = mix(sk, rgb(226, 140, 146), ss(-0.25, -0.38, (b.y - m.HC.y) / m.hs) * 0.8); fr = ss(0.55, 0.8, b.up) * ss(0.45, 0.6, b.noise(9.0, 2, 4)) * 0.8; fz = lambda c: mix(c, rgb(214, 236, 246), fr)
        return b.layer(sk, ((LEGS, sk), (MOUTH, rgb(26, 12, 18) * one(b)), (HEAD, hd), (HAIR, HR3(b, ((44, 28, 40), (104, 72, 88), (182, 150, 160)))), (CLOTH, fz(C3(b, ((40, 46, 24), (92, 100, 54), (146, 152, 96))))), (LEATHER, fz(C3(b, ((30, 24, 34), (76, 62, 76), (122, 106, 116))))), (TRIM, fz(C3(b, ((44, 24, 14), (104, 62, 38), (158, 108, 70))))), (PLATE, fz(C3(b, ((70, 60, 58), (150, 136, 128), (206, 194, 184))))), (FIN, C3(b, ((70, 10, 10), (170, 44, 32), (232, 112, 76)))), (METAL, MT(b, (54, 60, 76), (198, 208, 222))), (BONE, C3(b, ((150, 130, 90), (224, 208, 164), (250, 244, 214)))), (GEM, mix(rgb(110, 184, 226), rgb(236, 250, 255), b.g)), (EYE, rgb(70, 200, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.9, glow=[EYE], strength=0.7)


# ---- The Horde's champions ----
def horned(m, s, x, pid, tip, k=1.0):      # Gorgrim's shoulders: a dome, a tall flange by the neck, two horns off the point
    u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.08), (0.25 * k, 0.27 * k, 0.17 * k), pid, 0.3, 0.6, bone='chest'); m.shell(s, x, (0.13, 0, -0.02), (0.2 * k, 0.24 * k, 0.12 * k), pid, 0.65, 0.6)
    slab(m, [(u.x + a * s * k, u.z + c * k) for a, c in ((-0.2, 0.05), (-0.04, 0.05), (-0.04, 0.36), (-0.14, 0.42), (-0.2, 0.32))][::s], u.y - 0.24 * k, u.y + 0.2 * k, pid, 'chest', 0.82)
    for (dx, dz), (ex, ez), L in (((0.1, 0.16), (0.8, 1), 0.36), ((0.24, 0.0), (1, 0.25), 0.3)): tg = m.tg; tg(u + V((dx * s * k, -0.04, dz * k)), (ex * s, 0, ez), L * k, 0.11 * k, tip, 'chest' if dz > 0.1 else f'upperarm.{x}', rings=5, bend=V((0, 0, 1)), bendk=0.3)


@form
def gorgrim():
    m = plated('Gorgrim', leg=2.75, sh=0.4, arm=1.5, w=1.12, ak=1.0, lk=0.95, hk=1.15, fk=1.15, wide=1.45, waist=1.0, hump=0.3); tg, HP, SP, CH, HD = unpack(m); casque(m, 1.12, PLATE, (0.1, 0.02), 0.03); hp = m.hp
    [m.ball(hp(0.055 * s, -0.17, 0.03), (0.026, 0.012, 0.012), EYE, 'head', g=1) for s in (1, -1)]; tg(hp(0, -0.12, 0.12), (0, 0.35, 1), 0.3, 0.09, TRIM, flat=0.4); slab(m, [(hp(a, 0, 0).x, hp(0, 0, c).z) for a, c in ((-0.1, -0.01), (0.1, -0.01), (0.08, -0.16), (0, -0.24), (-0.08, -0.16))], hp(0, -0.21, 0).y, hp(0, -0.12, 0).y, PLATE, 'head', 0.85)
    for s, x in SIDES: horned(m, s, x, PLATE, TRIM, 1.35)
    armour(m, PLATE, TRIM, LEATHER); boots(m, PLATE, 0.62); m.belt(0.07, 0.14, PLATE, th=0.06); f = m.front(0, HP.z + 0.07) or HP; m.ball(f + V((0, -0.08, 0)), (0.09, 0.03, 0.08), TRIM, 'hips', g=0.9); N.panel(m.bits, [f + V((0, -0.08 - 0.05 * t, -0.05 - 0.62 * t)) for t in np.linspace(0, 1, 6)], 0.24, 0.025, CLOTH, 'hips', taper=0.1); m.skirt(HP.z + 0.03, HP.z - 0.26, 0.3, 0.38, PLATE, wave=0.03, folds=6, legs=0.85, rows=4, gap=0.4)
    hl = m.staff(-0.5, 0.86, 0.036, LEATHER); m.blade(hl, [(0.03, 0.12, 0.34), (0.03, 0.38, 0.28), (0.03, 0.46, 0.55), (0.03, 0.4, 0.86), (0.03, 0.14, 0.76)], METAL, th=0.05); m.blade(hl, [(0.38, 0.45, 0.28), (0.46, 0.54, 0.55), (0.4, 0.46, 0.88)], GEM, th=0.02); tg(hl(-0.02, 0.6, 0), hl(-1, 0.75, 0) - hl(0, 0, 0), 0.26, 0.09, METAL, 'hand.r'); tg(hl(0, 0.84, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.24, 0.05, METAL, 'hand.r')
    def paint(b):
        pl = MT(b, (14, 20, 34), (88, 108, 138)); lt = C3(b, ((14, 14, 20), (42, 42, 54), (84, 86, 100))); return b.layer(lt, ((LEGS, lt), (HEAD, pl), (PLATE, mix(pl, rgb(150, 178, 210), ss(0.12, 0.05, b.g) * 0.4)), (TRIM, MT(b, (40, 46, 58), (166, 178, 194))), (CLOTH, C3(b, ((50, 14, 8), (120, 42, 22), (180, 86, 52)))), (LEATHER, lt), (METAL, MT(b, (60, 10, 12), (190, 60, 56))), (GEM, MT(b, (120, 100, 100), (240, 226, 222))), (MOUTH, rgb(4, 6, 10) * one(b)), (EYE, rgb(110, 210, 255) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.95, glow=[EYE], strength=0.7)


@form
def champwarrior():
    m = Man(KK, OUT, 'Champwarrior', leg=2.75, sh=0.43, arm=1.62, w=1.16, ak=1.15, lk=1.1, hk=1.55, fk=1.0, wide=1.6, waist=1.05, belly=0.3, hump=0.9, fingers=3, toes=0, bend={'spine': 6, 'chest': 14, 'head': -18}, digi=0.5); tg, HP, SP, CH, HD = unpack(m)
    def sculpt(hb): hb(0, 0.02, 0.05, 0.14, 1.05, 1.05, 1.0); hb(0, -0.12, -0.05, 0.11, 1.05, 1.2, 1.1); hb(0, -0.2, -0.12, 0.085, 1.25, 1, 0.9)
    m.head((0, -0.2, 0.14), sculpt, 1.35, ratio=0.18); hp = m.hp; m.eyes(0.075, 0.03, (0.024, 0.012, 0.013), -0.2)
    lathe(m, hp(0, 0.0, 0.055), (0, -0.12, 1), [(0, 0.12), (0, 0.19), (0.05, 0.2), (0.15, 0.17), (0.25, 0.08), (0.42, 0.0)], METAL, 'head', 12); m.ball(hp(0, -0.185, 0.13), (0.035, 0.02, 0.045), GEM, 'head', g=1); ring(m.bits, hp(0, 0, 0.065), V((0, -0.12, 1)), 0.195, 0.05, 0.03, PLATE, 'head', sides=14)
    slab(m, [(hp(a, 0, 0).x, hp(0, 0, c).z) for a, c in ((-0.13, 0.0), (0.13, 0.0), (0.12, -0.2), (0.05, -0.32), (-0.05, -0.32), (-0.12, -0.2))], hp(0, -0.34, 0).y, hp(0, -0.2, 0).y, PLATE, 'head', 0.8); [tg(hp(0.08 * s, -0.33, -0.06 - 0.09 * i), (0.4 * s, -1, 0), 0.08, 0.05, METAL, rings=3) for s in (1, -1) for i in range(3)]
    for s in (1, -1): hornat(m, [hp(0.14 * s, 0, 0.08), hp(0.46 * s, -0.08, 0.02), hp(0.78 * s, -0.14, 0.06), hp(0.94 * s, -0.16, 0.18)], 0.095, pid=BONE); ring(m.bits, hp(0.2 * s, 0, 0.07), V((s, 0, -0.1)), 0.085, 0.06, 0.02, METAL, 'head', sides=10); tube(m, [hp(0.12 * s, -0.1, -0.14), hp(0.17 * s, -0.16, -0.36), hp(0.16 * s, -0.2, -0.54)], lambda t: 0.045 * (1 - 0.5 * t), HAIR if s < 0 else CLOTH, 'head', n=9, sides=6)
    [tg(hp(0.05 * k, 0.12, 0.12), (0.3 * k, 1, 0.3), 0.42, 0.09, HAIR, part=m.hair, bend=V((0, 0.3, -1)), bendk=1.0) for k in (-2, -1, 0, 1, 2)]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')      # a barrel of a shoulder: a rimmed drum standing by the neck, an orange plate, one great spike out
        slab(m, [(u.x + a * s, u.z + c) for a, c in ((-0.3, -0.05), (-0.1, -0.02), (-0.08, 0.46), (-0.18, 0.56), (-0.3, 0.42))][::s], u.y - 0.32, u.y + 0.3, PLATE, 'chest', 0.86); [m.ball(u + V((-0.19 * s, -0.32, 0.06 + 0.16 * i)), 0.045, METAL, 'chest', g=1, seg=8, rings=5) for i in range(3)]
        m.shell(s, x, (0.06, 0, 0.2), (0.34, 0.36, 0.28), PLATE, 0.3, 0.6, bone='chest', seg=16); m.shell(s, x, (0.08, -0.16, 0.2), (0.2, 0.22, 0.17), TRIM, 0.4, 0.8, bone='chest'); m.shell(s, x, (0.2, 0, -0.04), (0.26, 0.3, 0.14), METAL, 0.7, 0.6)
        lathe(m, u + V((0.22 * s, -0.02, 0.24)), (0.85 * s, 0, 0.6), [(0, 0.16), (0.06, 0.15), (0.24, 0.08), (0.46, 0.0)], METAL, 'chest', 9); [tg(u + V((0.3 * s, -0.12 + 0.2 * i, -0.04)), (1 * s, 0.2 * (2 * i - 1), -0.05), 0.24, 0.1, METAL, f'upperarm.{x}', rings=4) for i in (0, 1)]
        for i in range(9): a = math.tau * i / 9; c, d, r = m.on(f'upperarm.{x}', 0.6); tg(c + V((0, math.sin(a) * r, math.cos(a) * r)), (0.5 * s, math.sin(a) * 0.4, math.cos(a) * 0.4 - 0.7), 0.2, 0.09, FUR, f'upperarm.{x}', part=m.hair, rings=4)
        m.cuff(f'lowerarm.{x}', 0.0, 0.8, 0.05, 0.08, PLATE, th=0.05, sides=12); rings(m, f'lowerarm.{x}', (0.02, 0.78), 0.08, 0.08, 0.035, METAL, 12); c, d, r = m.on(f'lowerarm.{x}', 0.4); m.ball(c + V((0, -r - 0.06, 0.02)), (0.13, 0.05, 0.1), TRIM, f'lowerarm.{x}', g=0.8)
        m.cuff(f'upperleg.{x}', 0.1, 0.95, 0.03, 0.05, LEATHER, sides=13); m.cuff(f'lowerleg.{x}', -0.05, 0.42, 0.08, 0.06, PLATE, th=0.05, sides=12); k = bh(f'lowerleg.{x}'); m.ball(k + V((0, -0.2, 0.0)), (0.12, 0.07, 0.13), METAL, f'lowerleg.{x}', g=0.8)
        c, d, r = m.on(f'lowerleg.{x}', 0.6); [tg(c + V((math.cos(a) * r, math.sin(a) * r, 0)), (math.cos(a) * 0.45, math.sin(a) * 0.45, -1), 0.3, 0.12, FUR, f'lowerleg.{x}', part=m.hair, rings=4) for a in np.linspace(0, 6.28, 10)[:-1]]
    hooves(m, 1.8, FUR); N.girdle(m.bits, m.btree, CH.z, 0.0, 0.4, 0.04, PLATE, 'chest', far=0.7); N.girdle(m.bits, m.btree, SP.z + 0.05, 0.0, 0.3, 0.035, METAL, 'spine', far=0.7); m.belt(0.06, 0.18, PLATE, th=0.07); f = m.front(0, HP.z + 0.08) or HP; lathe(m, f + V((0, -0.06, 0)), (0, -1, 0), [(0, 0.16), (0.03, 0.16), (0.05, 0.1), (0.04, 0.07), (0.07, 0.0)], METAL, 'hips', 14)
    for k in range(7): a = -1.9 + 3.8 * k / 6; p, q = m.at(a, HP.z + 0.0); p is not None and N.panel(m.bits, [p + q * (0.06 + 0.1 * t) + V((0, 0, -0.02 - 0.42 * t)) for t in np.linspace(0, 1, 4)], 0.24, 0.035, LEATHER if k % 2 else PLATE, 'hips' if abs(a) < 0.5 else f"upperleg.{'l' if a > 0 else 'r'}", taper=0.25)
    hl = m.staff(-0.6, 1.0, 0.045, LEATHER); [m.blade(hl, [(0.04 * q, 0.14 * q, 0.62), (0.04 * q, 0.42 * q, 0.52), (0.04 * q, 0.5 * q, 0.78), (0.04 * q, 0.4 * q, 1.06), (0.04 * q, 0.14 * q, 0.94)][::1] if q > 0 else [(-0.14, -0.04, 0.62), (-0.42, -0.04, 0.52), (-0.5, -0.04, 0.78), (-0.4, -0.04, 1.06), (-0.14, -0.04, 0.94)], METAL, th=0.05) for q in (1, -1)]
    def paint(b):
        fu = b.fur(rgb(110, 104, 92), rgb(206, 200, 184), rgb(248, 246, 236)); pl = MT(b, (58, 40, 26), (190, 152, 112)); pl = mix(pl, rgb(214, 190, 150), ss(0.12, 0.05, b.g) * 0.6); return b.layer(fu, ((LEGS, fu), (HEAD, fu * 0.7), (HAIR, HR3(b, ((96, 84, 56), (180, 166, 122), (232, 222, 184)))), (FUR, fu), (PLATE, pl), (METAL, MT(b, (48, 46, 46), (168, 160, 150))), (TRIM, mix(MT(b, (110, 36, 8), (240, 120, 44)), pl, ss(0.12, 0.05, b.g) * 0.8)), (LEATHER, C3(b, ((36, 16, 8), (90, 44, 24), (140, 80, 48)))), (CLOTH, C3(b, ((80, 6, 8), (170, 24, 24), (224, 80, 66)))), (BONE, b.horn(rgb(70, 48, 28), rgb(160, 122, 80), rgb(226, 200, 156))), (GEM, mix(rgb(20, 170, 130), rgb(180, 255, 226), b.g)), (EYE, rgb(255, 200, 110) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.88, glow=[EYE, GEM], strength=0.5)


def spire(m, s, x, k, pid, rib, gem):      # the warlock's shoulder: a plate standing up into a horn as high as his hood, ribbed inside, a jewel at its foot
    u = bh(f'upperarm.{x}'); P = ((-0.06, 0.0), (0.2, -0.06), (0.36, 0.06), (0.42, 0.3), (0.34, 0.66), (0.29, 0.86), (0.2, 0.56), (0.06, 0.34), (-0.08, 0.2)); slab(m, [(u.x + a * s * k, u.z + c * k) for a, c in P][::s], u.y - 0.08 * k, u.y + 0.1 * k, pid, 'chest', 0.86)
    slab(m, [(u.x + a * s * k, u.z + c * k) for a, c in ((0.02, 0.06), (0.28, 0.06), (0.34, 0.28), (0.29, 0.6), (0.2, 0.4), (0.06, 0.24))][::s], u.y - 0.14 * k, u.y, rib, 'chest', 0.82); m.shell(s, x, (0.04, 0, 0.03), (0.2 * k, 0.24 * k, 0.12 * k), pid, 0.4, 0.6)
    lathe(m, u + V((0.08 * s * k, -0.2 * k, 0.0)), (0.1 * s, -1, 0.05), [(0, 0.1 * k), (0.03, 0.1 * k), (0.05, 0.06 * k)], METAL, 'chest', 10); m.ball(u + V((0.085 * s * k, -0.25 * k, 0.0)), 0.055 * k, gem, 'chest', g=1)
    for i in range(4): m.tg(u + V(((0.3 + 0.03 * i) * s * k, -0.02, (0.02 - 0.05 * i) * k)), (0.9 * s, 0, -0.5 - 0.2 * i), 0.24 * k, 0.07, METAL, f'upperarm.{x}', flat=0.4, rings=4)


def gown(m, col, z1=0.05, r=0.5):
    HP = m.HP; m.skirt(HP.z + 0.12, z1, 0.25, r, CLOTH, wave=0.05, folds=6, legs=0.5, n=28, rows=7); m.belt(0.13, 0.15, LEATHER, th=0.045); f = m.front(0, HP.z + 0.13) or HP; m.ball(f + V((0, -0.06, 0)), (0.075, 0.03, 0.065), TRIM, 'hips', g=0.9)
    g = HP.z + 0.12 - z1; N.panel(m.bits, [V((0, m.HP.y - (0.25 + (r - 0.25) * t) - 0.085, HP.z + 0.04 - (g - 0.08) * t)) for t in np.linspace(0, 1, 7)], 0.2, 0.025, FIN, 'hips', taper=-0.5)


@form
def champwarlock():
    m = robed('Champwarlock', leg=2.5, sh=0.36, arm=1.45, w=1.06, ak=0.95, hk=1.25, waist=1.0, hump=0.3); tg, HP, SP, CH, HD = unpack(m); orcface(m, 1.18); hp = m.hp
    lathe(m, hp(0, 0.06, -0.14), (0, 0.02, 1), [(0, 0.2), (0.08, 0.19), (0.26, 0.18), (0.4, 0.1), (0.5, 0.0)], CLOTH, 'head', 14); [tube(m, [hp(0.13 * s, -0.1, -0.14), hp(0.15 * s, -0.12, 0.08), hp(0.0, -0.11, 0.28)], 0.04, CLOTH, 'head', n=9, sides=7) for s in (1, -1)]; tg(hp(0, -0.12, 0.24), (0, -0.2, 1), 0.2, 0.06, METAL)
    for s in (1, -1): hornat(m, [hp(0.17 * s, -0.08, -0.16), hp(0.25 * s, -0.12, 0.02), hp(0.21 * s, -0.12, 0.26)], 0.045, pid=METAL); [tg(hp(0.05 * s + 0.05 * s * i, -0.16, -0.17), (0.4 * s * i, -0.5, -0.9 + 0.3 * i), 0.15, 0.05, METAL, 'chest', rings=4) for i in range(3)]
    ring(m.bits, HD + V((0, 0, 0.0)), m.up, 0.2, 0.16, 0.05, CLOTH, 'chest', sides=16); N.girdle(m.bits, m.btree, CH.z - 0.02, 0.0, 0.36, 0.03, CLOTH, 'chest', far=0.6)
    for s, x in SIDES: spire(m, s, x, 1.08, PLATE, FIN, GEM); m.cuff(f'upperarm.{x}', 0.2, 1.0, 0.02, 0.03, LEATHER); m.cuff(f'lowerarm.{x}', 0.0, 0.95, 0.04, 0.1, PLATE, th=0.035, sides=12); rings(m, f'lowerarm.{x}', (0.05, 0.92), 0.075, 0.05, 0.03, METAL, 12)
    m.claws(0.1, 0.045, n=3, spread=0.09); gown(m, None); shoes(m, LEATHER, 1.3)
    hl = m.staff(-0.75, 1.0, 0.03, LEATHER); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); m.ball(hl(0, 1.12, 0), 0.1, GLOW, 'hand.r', g=0.8); [tg(hl(0, 0.94, 0), hl(q, 1.2 if abs(q) < 1 else 0.6, r) - hl(0, 0, 0), 0.4, 0.06, METAL, 'hand.r', bend=d, bendk=1.4) for q, r in ((0.9, 0), (-0.9, 0), (0, 0.9), (0, -0.9))]
    def paint(b):
        pu = C3(b, ((22, 10, 34), (58, 32, 78), (108, 74, 130))); mr = C3(b, ((44, 14, 26), (98, 44, 58), (150, 90, 98))); gr = C3(b, ((60, 74, 10), (150, 172, 40), (210, 222, 92))); hd = b.ax > abs(bh('hand.l').x) + 0.06
        return b.layer(np.where(hd, pu, pu), ((LEGS, mr), (HEAD, facepaint(b, m, gr, rgb(50, 60, 10), rgb(90, 80, 30))), (CLOTH, mix(mix(pu, mr, ss(0.4, 0.6, b.noise(3.0, 2, 3)) * 0.6), rgb(170, 130, 120), np.exp(-((b.z - 0.2) / 0.035) ** 2) * 0.8)), (PLATE, mix(MT(b, (36, 14, 50), (140, 90, 160)), rgb(210, 90, 150), ss(0.7, 1, b.up) * 0.3)), (FIN, mr), (LEATHER, C3(b, ((40, 24, 26), (92, 66, 64), (142, 114, 108)))), (METAL, MT(b, (54, 50, 58), (190, 184, 194))), (TRIM, MT(b, (60, 48, 50), (190, 170, 166))), (BONE, C3(b, ((150, 130, 80), (224, 210, 150), (250, 244, 214)))), (CLAW, gr), (GEM, mix(rgb(150, 6, 10), rgb(230, 50, 40), b.g)), (GLOW, mix(rgb(150, 40, 220), rgb(236, 170, 255), b.g)), (EYE, rgb(255, 90, 50) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.95, glow=[EYE, GLOW, GEM], strength=0.6)


@form
def champpriest():
    m = robed('Champpriest', leg=2.65, sh=0.28, arm=1.42, w=0.82, ak=0.66, hk=0.9, waist=0.8, fingers=0, hump=0.5, bend={'spine': 5, 'chest': 12, 'head': -14}); tg, HP, SP, CH, HD = unpack(m)
    def sculpt(hb): hb(0, 0.02, 0.05, 0.13, 0.95, 1.05, 1.05); hb(0, -0.07, -0.04, 0.09, 0.95, 0.95, 1.4)
    m.head((0, -0.06, 0.17), sculpt, 1.1); hp = m.hp; [m.ball(hp(0.05 * s, -0.135, 0.02), (0.042, 0.02, 0.026), MOUTH, 'head', rot((0, 1, 0), 0.3 * s), 0) for s in (1, -1)]; [m.ball(hp(0.05 * s, -0.15, 0.02), (0.018, 0.01, 0.011), EYE, 'head', g=1) for s in (1, -1)]
    slab(m, [(hp(a, 0, 0).x, hp(0, 0, c).z) for a, c in ((-0.09, -0.04), (0, 0.0), (0.09, -0.04), (0.08, -0.2), (0.0, -0.32), (-0.08, -0.2))], hp(0, -0.21, 0).y, hp(0, -0.11, 0).y, METAL, 'head', 0.8)
    lathe(m, hp(0, 0.06, -0.12), (0, 0.02, 1), [(0, 0.19), (0.08, 0.185), (0.26, 0.18), (0.4, 0.11), (0.5, 0.0)], CLOTH, 'head', 14); tube(m, [hp(-0.14, -0.09, -0.1), hp(-0.12, -0.11, 0.14), hp(0, -0.11, 0.27), hp(0.12, -0.11, 0.14), hp(0.14, -0.09, -0.1)], 0.036, CLOTH, 'head', n=14, sides=7); tg(hp(0, -0.12, 0.24), (0, -0.15, 1), 0.2, 0.06, METAL)
    for s in (1, -1): hornat(m, [hp(0.18 * s, -0.07, -0.1), hp(0.27 * s, -0.1, 0.1), hp(0.22 * s, -0.1, 0.36)], 0.05, pid=METAL)
    m.ball(HD + V((0, -0.03, -0.02)), (0.24, 0.22, 0.13), CLOTH, 'chest', g=0.4); N.girdle(m.bits, m.btree, CH.z - 0.02, 0.0, 0.34, 0.025, CLOTH, 'chest', far=0.6)
    for s, x in SIDES:
        spire(m, s, x, 0.82, PLATE, FIN, TRIM); m.cuff(f'lowerarm.{x}', 0.15, 0.95, 0.03, 0.12, PLATE, th=0.03, sides=12); rings(m, f'lowerarm.{x}', (0.18, 0.92), 0.1, 0.05, 0.03, TRIM, 12); f_ = bh(f'foot.{x}'); [tg((f_.x + 0.05 * q, f_.y - 0.2, 0.05), (0.2 * q, -1, 0), 0.2, 0.035, BONE, f'toes.{x}') for q in (-1, 0, 1)]
    m.claws(0.26, 0.036, n=4, spread=0.075, pid=BONE); gown(m, None, 0.09, 0.56); shoes(m, BONE, 0.8)
    def paint(b):
        nv = C3(b, ((14, 14, 30), (44, 46, 76), (92, 96, 130))); pl = C3(b, ((36, 26, 34), (84, 66, 76), (134, 114, 120))); og = C3(b, ((90, 44, 8), (190, 112, 30), (240, 176, 84))); a = np.arctan2(b.x, -b.y); hem = np.clip(np.exp(-((b.z - 0.32 - 0.05 * np.sin(a * 6)) / 0.055) ** 2) + ss(0.14, 0.1, b.z), 0, 1); fr = ss(0.5, 0.35, np.abs(a)); cl = mix(mix(nv, pl, fr), og, hem * 0.85); bn = C3(b, ((120, 108, 74), (206, 194, 150), (246, 240, 214)))
        return b.layer(nv, ((LEGS, bn), (HEAD, C3(b, ((150, 146, 130), (224, 222, 210), (255, 255, 250)))), (CLOTH, np.where(b.z < HP.z + 0.1, cl, nv)), (FIN, mix(pl, og, ss(0.75, 0.95, np.mod(b.z * 5 + b.ax * 4, 1)) * 0.8)), (PLATE, mix(MT(b, (24, 22, 40), (110, 106, 140)), og, ss(0.12, 0.05, b.g) * 0.6)), (LEATHER, pl), (TRIM, MT(b, (120, 70, 14), (244, 190, 84))), (METAL, MT(b, (52, 46, 50), (176, 164, 160))), (BONE, bn), (MOUTH, rgb(10, 8, 12) * one(b)), (EYE, rgb(255, 230, 120) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.95, glow=[EYE], strength=0.6)


@form
def champpaladin():
    m = plated('Champpaladin', leg=3.2, sh=0.28, w=0.86); tg, HP, SP, CH, HD = unpack(m); visage(m, 1.05, brow=0.7, jaw=0.95, eye=(0.022, 0.009, 0.012)); hp = m.hp; longears(m, 0.9)
    lathe(m, hp(0, 0.02, 0.05), (0, 0.04, 1), [(0, 0.13), (0, 0.17), (0.1, 0.17), (0.2, 0.12), (0.26, 0.0)], TRIM, 'head', 14); ring(m.bits, hp(0, 0.015, 0.06), V((0, 0.04, 1)), 0.172, 0.05, 0.02, TRIM, 'head', sides=16); tg(hp(0, -0.12, 0.14), (0, 0.6, 1), 0.34, 0.1, TRIM, flat=0.3, bend=V((0, 1, 0)), bendk=0.8)
    for s in (1, -1): slab(m, [(hp(a * s, 0, 0).x, hp(0, 0, c).z) for a, c in ((0.075, 0.08), (0.16, 0.08), (0.14, -0.13), (0.06, -0.17), (0.09, -0.05))][::s], hp(0, -0.15, 0).y, hp(0, 0.0, 0).y, TRIM, 'head', 0.88); tg(hp(0.16 * s, -0.02, 0.1), (0.9 * s, 0.1, 0.8), 0.14, 0.05, METAL)
    mane(m, 0.3, 0.05, n=9, a0=1.7, cap=(0.12, 0.13, 0.12)); armour(m, FIN, TRIM, CLOTH)
    f = m.front(0, CH.z) or CH; slab(m, sym([(0, CH.z - 0.2), (0.1, CH.z - 0.02), (0.2, CH.z + 0.1), (0.06, CH.z + 0.14), (0, CH.z + 0.06)]), f.y - 0.1, f.y - 0.04, BONE, 'chest', 0.8)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.09), (0.22, 0.25, 0.16), TRIM, 0.3, 0.6, bone='chest'); m.shell(s, x, (0.12, 0, 0.0), (0.18, 0.21, 0.11), FIN, 0.65, 0.6); slab(m, [(u.x + a * s, u.z + c) for a, c in ((-0.13, 0.05), (-0.02, 0.04), (0.0, 0.32), (-0.08, 0.36), (-0.14, 0.26))][::s], u.y - 0.2, u.y + 0.18, TRIM, 'chest', 0.84); ring(m.bits, u + V((0.07 * s, -0.2, 0.1)), V((0.2 * s, -1, 0.2)), 0.075, 0.04, 0.03, METAL, 'chest', sides=6)
        for (a, c), d_, L in (((0.14, 0.16), (1, 0, 0.8), 0.32), ((0.2, 0.04), (1, 0, 0.1), 0.34), ((0.16, -0.06), (1, 0, -0.5), 0.24)): tg(u + V((a * s, 0, c)), (d_[0] * s, 0, d_[2]), L, 0.085, METAL, f'upperarm.{x}', rings=4)
        rings(m, f'upperarm.{x}', (0.75, 0.95), 0.01, 0.05, 0.02, CLOTH)
    m.belt(0.08, 0.12, TRIM, th=0.05); f = m.front(0, HP.z + 0.08) or HP; m.ball(f + V((0, -0.07, 0)), (0.07, 0.03, 0.08), BONE, 'hips', g=1); [N.panel(m.bits, [p + q * (0.05 + 0.08 * t) + V((0, 0, -0.03 - L * t)) for t in np.linspace(0, 1, 5)], 0.17, 0.022, CLOTH, 'hips' if abs(a) < 0.3 else f"upperleg.{'l' if a > 0 else 'r'}", taper=0.1) for a, L in ((-1.3, 0.42), (1.3, 0.42), (3.1, 0.62)) for p, q in (m.at(a, HP.z + 0.06),) if p is not None]
    hl = N.slot('r'); N.haft(m.bits, hl, -0.16, 0.14, 0.026, LEATHER, 'hand.r'); [tg(hl(0, 0.13, 0), hl(q, 0.35, 0) - hl(0, 0, 0), 0.24, 0.055, TRIM, 'hand.r', bend=hl(0, 1, 0) - hl(0, 0, 0), bendk=0.8) for q in (1, -1)]; m.blade(hl, [(-0.04, 0.05, 0.14), (-0.05, 0.09, 0.4), (-0.02, 0.17, 0.72), (0.08, 0.28, 0.96), (0.3, 0.34, 1.16)], GEM, th=0.028); m.blade(hl, [(-0.12, -0.04, 0.5), (-0.2, -0.05, 0.62), (-0.1, -0.03, 0.72)], GEM, th=0.02)
    def paint(b):
        rd = MT(b, (96, 10, 8), (226, 62, 42)); gd = MT(b, (112, 74, 26), (250, 214, 130)); sk = C3(b, ((140, 78, 56), (232, 172, 138), (254, 218, 192)), 5.0); lt = C3(b, ((30, 18, 14), (74, 50, 38), (122, 90, 70)))
        pb = mix(rd, gd, np.maximum(filigree(b, 4.0) * 0.9, ss(0.4, 0.55, np.abs(np.mod(b.z * 2.6, 1) - 0.5) * 2) * 0.35)); return b.layer(np.where(b.ax > abs(bh('hand.l').x) - 0.02, sk, pb), ((LEGS, pb), (HEAD, facepaint(b, m, sk, rgb(110, 60, 40), rgb(180, 90, 80))), (HAIR, HR3(b, ((110, 72, 20), (212, 162, 70), (252, 226, 140)))), (FIN, mix(rd, gd, np.maximum(filigree(b, 5.0) * 0.8, ss(0.12, 0.05, b.g) * 0.7))), (TRIM, gd), (BONE, MT(b, (160, 140, 110), (255, 246, 220))), (METAL, MT(b, (60, 54, 50), (180, 170, 158))), (CLOTH, mix(C3(b, ((90, 6, 10), (176, 26, 30), (226, 84, 72))), gd, ss(0.1, 0.05, b.g) * 0.8)), (LEATHER, lt), (GEM, mix(rgb(70, 220, 20), rgb(226, 255, 130), b.g)), (MOUTH, rgb(8, 6, 4) * one(b)), (EYE, rgb(120, 255, 130) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.95, glow=[EYE, GEM], strength=0.6)


@form
def champrogue():
    m = Man(KK, OUT, 'Champrogue', leg=3.2, sh=0.26, arm=1.42, w=0.8, ak=0.66, lk=0.7, hk=1.0, fk=1.3, waist=0.74, wide=1.3, toes=2, fingers=3, hump=0.4, bend={'spine': 4, 'chest': 10, 'head': -13}); tg, HP, SP, CH, HD = unpack(m)
    trollface(m, 1.02, (0, -0.07, 0.17)); hp = m.hp; [tg(hp(0.12 * s, 0.03, 0.0), (0.9 * s, 0.35, 0.35), 0.26, 0.06, HEAD, flat=0.35) for s in (1, -1)]
    lathe(m, hp(0, 0.03, -0.1), (0, 0.02, 1), [(0, 0.15), (0, 0.175), (0.16, 0.18), (0.28, 0.13), (0.34, 0.05), (0.35, 0.0)], CLOTH, 'head', 14); m.ball(hp(0, -0.125, -0.005), (0.075, 0.05, 0.11), MOUTH, 'head', g=0); [m.ball(hp(0.045 * s, -0.17, 0.03), (0.022, 0.01, 0.011), EYE, 'head', rot((0, 1, 0), -0.3 * s), 1) for s in (1, -1)]
    for s in (1, -1): slab(m, [(hp(a * s, 0, 0).x, hp(0, 0, c).z) for a, c in ((0.05, 0.1), (0.16, 0.12), (0.17, -0.12), (0.06, -0.22), (0.075, -0.04))][::s], hp(0, -0.18, 0).y, hp(0, -0.02, 0).y, PLATE, 'head', 0.88); tg(hp(0.09 * s, -0.16, 0.1), (0.5 * s, -0.1, 0.6), 0.13, 0.05, METAL, flat=0.5)
    ring(m.bits, hp(0, 0.02, 0.1), V((0, 0.05, 1)), 0.18, 0.05, 0.02, PLATE, 'head', sides=16); lathe(m, hp(0, 0.03, 0.22), (0, 0, 1), [(0, 0.05), (0.04, 0.035), (0.16, 0.0)], METAL, 'head', 8)
    N.girdle(m.bits, m.btree, CH.z - 0.02, 0.0, 0.34, 0.025, CLOTH, 'chest', far=0.5); f = m.front(0, CH.z + 0.04) or CH; slab(m, sym([(0, CH.z - 0.14), (0.1, CH.z - 0.08), (0.22, CH.z + 0.08), (0.19, CH.z + 0.16), (0, CH.z + 0.1)]), f.y - 0.06, f.y + 0.03, PLATE, 'chest', 0.84); tg(f + V((0, -0.07, -0.05)), (0, -0.05, 1), 0.15, 0.05, TRIM, 'chest', flat=0.4)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.03, 0, 0.07), (0.17, 0.2, 0.1), PLATE, 0.3, 0.6, bone='chest'); m.shell(s, x, (0.1, 0, 0.0), (0.15, 0.18, 0.08), CLOTH, 0.6, 0.6)
        for i in range(4): tg(u + V((0.05 * s + 0.05 * i * s, -0.1 + 0.02 * i, 0.12 - 0.05 * i)), ((0.45 + 0.25 * i) * s, -0.1, 1 - 0.25 * i), 0.36 - 0.03 * i, 0.075, BONE, 'chest' if i < 2 else f'upperarm.{x}', flat=0.5); i < 2 and [tg(u + V(((0.14 + 0.08 * i) * s, y, 0.3 - 0.08 * i)), (0.4 * s, 0, 1), 0.17, 0.05, GLOW, 'chest', rings=4) for y in (-0.08, 0.06)]
        [tg(u + V((0.13 * s, -0.12 + 0.08 * i, -0.04)), (0.8 * s, 0, -1), 0.2, 0.06, FUR, f'upperarm.{x}', part=m.hair, rings=4) for i in range(4)]
        m.cuff(f'upperarm.{x}', 0.35, 1.0, 0.012, 0.015, CLOTH); m.cuff(f'lowerarm.{x}', 0.0, 0.9, 0.03, 0.06, PLATE, th=0.03, sides=11); c, d, r = m.on(f'lowerarm.{x}', 0.2); [tg(c + V((0, -0.06 + 0.06 * i, r + 0.02)), (-0.5 * s, 0.2 * (i - 1), 1), 0.17, 0.05, METAL, f'lowerarm.{x}', rings=4) for i in range(3)]
        m.cuff(f'upperleg.{x}', 0.05, 1.0, 0.012, 0.02, CLOTH, sides=14); m.cuff(f'lowerleg.{x}', 0.0, 0.9, 0.03, 0.03, PLATE, th=0.03, sides=12); k = bh(f'lowerleg.{x}'); tg(k + V((0, -0.11, -0.06)), (0, -0.15, 1), 0.24, 0.1, METAL, f'lowerleg.{x}', flat=0.4)
        hl = N.slot(x); N.haft(m.bits, hl, -0.12, 0.1, 0.022, LEATHER, f'hand.{x}'); tg(hl(0, 0.09, 0), hl(1, 0.2, 0) - hl(0, 0, 0), 0.12, 0.04, TRIM, f'hand.{x}'); m.blade(hl, [(-0.05, 0.05, 0.1), (-0.06, 0.07, 0.24), (-0.02, 0.09, 0.44), (0.06, 0.07, 0.64)], METAL, side=x, th=0.022)
    m.toeclaws(0.06, 0.06, 2, pid=BONE); m.belt(0.1, 0.12, PLATE, th=0.045); f = m.front(0, HP.z + 0.1) or HP; m.ball(f + V((0, -0.06, 0)), (0.085, 0.03, 0.05), BONE, 'hips', g=0.9); [N.panel(m.bits, [p + q * (0.04 + 0.08 * t) + V((0, 0, -0.03 - 0.34 * t)) for t in np.linspace(0, 1, 4)], 0.19, 0.022, PLATE, f"upperleg.{'l' if a > 0 else 'r'}", taper=0.5) for a in (-1.4, -0.8, 0.8, 1.4) for p, q in (m.at(a, HP.z + 0.06),) if p is not None]
    def paint(b):
        rd = C3(b, ((66, 8, 6), (148, 32, 24), (206, 84, 62))); bk = C3(b, ((14, 14, 18), (44, 42, 50), (92, 88, 96))); vi = C3(b, ((70, 66, 124), (142, 138, 206), (206, 202, 244)), 5.0); st = mix(bk, rd, np.maximum(ss(0.16, 0.1, np.abs(np.mod(b.x * 4.2 + 0.25, 1) - 0.5)), ss(0.12, 0.06, np.abs(np.mod(b.z * 3.1, 1) - 0.5))) * 0.9); h = b.ax > abs(bh('hand.l').x) - 0.02
        return b.layer(np.where(h, vi, st), ((LEGS, np.where(b.z < 0.16, vi, st)), (HEAD, vi), (CLOTH, st), (PLATE, mix(bk, rgb(180, 172, 160), ss(0.1, 0.04, b.g) * 0.6)), (FUR, HR3(b, ((50, 34, 24), (120, 92, 66), (186, 156, 118)))), (BONE, MT(b, (120, 110, 90), (246, 236, 208))), (METAL, MT(b, (60, 60, 70), (206, 206, 214))), (TRIM, MT(b, (150, 70, 10), (255, 190, 70))), (LEATHER, bk), (GLOW, mix(rgb(240, 130, 0), rgb(255, 214, 70), b.g)), (MOUTH, rgb(8, 6, 8) * one(b)), (EYE, rgb(255, 170, 40) * one(b))))
    m.paint(FORM, lambda b: paint(b) * 0.95, glow=[EYE, GLOW], strength=0.6)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
