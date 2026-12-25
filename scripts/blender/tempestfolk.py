# The bosses of Serpentshrine, the Eye and Hyjal who go on KayKit's Barbarian rig (outkit.py, karafolk.py's kit):
#
#   vashj       a naga queen: six arms, a head of thick dark snakes in gilt rings, a white serpent's coil banded in gold.
#   leotheras   a blindfolded elf, bare to the waist and inked, a long black skirt, a warglaive in each hand.
#   solarian    an astromancer with no face, only light under a crest of violet horn; a long dark robe chased with silver.
#   capernian   an elf with grey-violet hair in a red and black gown, barbed shoulders set with blue stones, a globe of fire.
#   sanguinar   black plate edged red, a helm between two tall red blades, a mace of rose crystal, a shield.
#   thaladred   dark plate chased with bronze, great horns, shoulders falling in feathers of iron, an axe alight.
#   telonicus   black plate, a shut helm with yellow eyes, one shoulder of burning spikes, wide breeches.
#   karathress  a naga lord, kalithresh's kin (outbosses.py): black plate, shoulders of orange crab's claw, a spiked shell for a mace.
#   archimonde  a giant of an eredar: pale violet, bronze saddles at the shoulder, bronze greaves over dark hooves.
#
#   python scripts/blender/tempestfolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Briefs: models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from karafolk import *
from karafolk import C3, HR3, MT, PALE, FAIR, TUNIC, BARE, GEM, FORMS as _K, coated, spikes, gauss, slab, sym, links, curve_, visage, facepaint, trunk, hooves, mane, beard, hornat, shoes, muscle, robed, wide_sleeves
from outraids import block
import outkit as O
from herokit import Hero
from kinds import stand
FLESH = 27
_K.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
def longears(m, k=1.0):
    for s in (1, -1): m.tg(m.hp(0.125 * s, 0.0, 0.01), (0.75 * s, 0.6, 0.85), 0.36 * k, 0.055, HEAD, flat=0.35, rings=6)
def filigree(b, n=5.0, w=0.02): return ss(w, w * 0.4, np.abs(np.abs(np.sin(b.z * n * 2.3 + 2.2 * np.sin(b.ax * n * 3))) * 0.16 - 0.08 + 0.5 * np.abs(np.mod(b.ax * n * 0.6, 0.3) - 0.15)))


@form
def vashj():
    TL = [(0, 0.0, 1.05), (0, 0.0, 0.62), (0, -0.1, 0.24), (0, 0.4, 0.15), (0.05, 0.95, 0.13), (0.2, 1.45, 0.11), (0.5, 1.8, 0.08)]
    X2 = ((0.2, 0.3), (0.17, 0.12))      # (the lower two pairs of shoulders: out, up from the chest bone's foot)
    def bones(eb):
        h = eb['hips'].head.copy(); par = eb['hips']
        for i in range(6): a = eb.new(f'tail_{i}'); a.head = V((h.x + TL[i][0], h.y + TL[i][1], TL[i][2] / 1.05 * h.z)); a.tail = V((h.x + TL[i + 1][0], h.y + TL[i + 1][1], TL[i + 1][2] / 1.05 * h.z)); a.parent = par; par = a
        c = eb['chest'].head
        for i, (ox, oz) in enumerate(X2):
            for s, x in SIDES: a = eb.new(f'low{i}{x}'); a.head = V((ox * s, c.y, c.z + oz - 0.12)); a.tail = a.head + V((0.35 * s, 0, -0.4)); a.parent = eb['spine' if i else 'chest']
    m = Man(KK, OUT, 'Vashj', leg=2.5, sh=0.25, arm=1.5, w=0.84, ak=0.62, lk=0.12, hk=0.9, fk=0.12, waist=0.8, toes=0, fingers=3, female=True, more=trunk, spine=1.12, bend={'spine': 2, 'chest': 4, 'head': -6}, body_ratio=0.1, bones=bones); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.12, female=True, at=(0, -0.05, 0.22), brow=0.5, jaw=0.75, eye=(0.026, 0.011, 0.015)); hp = m.hp; m.ball(hp(0, 0.045, 0.09), (0.15, 0.165, 0.17), HAIR, 'head', g=0.3, seg=14)
    [tg(hp(0.035 * k, 0.02, 0.2), (0.18 * k, 0.55, 1), 0.24 - 0.03 * abs(k), 0.06, HAIR, part=m.hair) for k in (-2, -1, 0, 1, 2)]
    # her hair: snakes as thick as her wrist, out to each side and down over the breast, gilt rings on them
    for s in (1, -1):
        tg(hp(0.13 * s, -0.02, 0.09), (0.85 * s, 0.2, 0.8), 0.26, 0.1, TRIM, flat=0.4, rings=5); tg(hp(0.13 * s, 0.0, 0.03), (1.0 * s, 0.3, 0.2), 0.24, 0.09, TRIM, flat=0.4, rings=5)
        for j, P in enumerate((((0.12, 0.05, 0.14), (0.42, 0.12, 0.34), (0.78, 0.1, 0.2), (1.02, 0.02, 0.3)), ((0.13, 0.08, 0.08), (0.45, 0.2, 0.08), (0.8, 0.18, -0.1), (1.08, 0.08, 0.06)), ((0.12, 0.1, 0.0), (0.38, 0.24, -0.16), (0.7, 0.24, -0.36), (0.92, 0.12, -0.28)), ((0.12, -0.02, 0.0), (0.2, -0.13, -0.18), (0.17, -0.24, -0.42), (0.22, -0.26, -0.66)))):
            Q = [curve_([hp(a * s, y, z) for a, y, z in P], i / 13) for i in range(14)]; pipe(m, Q, lambda t: 0.052 * (1 - 0.45 * t) + 0.012 * ss(0.85, 0.95, t), HAIR, 'head', sides=7)
            for i in (5, 10): ring(m.bits, Q[i], (Q[i + 1] - Q[i - 1]).normalized(), 0.05 - 0.002 * i, 0.045, 0.018, TRIM, 'head', sides=9)
    # gilt cups and collar, jewelled shoulders with barbs, gilt from elbow to wrist
    f = m.front(0, CH.z + 0.05) or CH; [m.ball(f + V((0.095 * s, 0.02, -0.01)), (0.105, 0.075, 0.095), TRIM, 'chest', g=0.7) for s in (1, -1)]; tg(f + V((0, 0, -0.06)), (0, -0.15, 1), 0.2, 0.07, TRIM, 'chest', flat=0.4); N.girdle(m.bits, m.btree, CH.z - 0.03, 0.0, 0.05, 0.02, TRIM, 'chest', far=0.4); K.lathe(m.bits, HD + V((0, 0, -0.05)), V((0, -0.1, 1)), [(0, 0.13), (0.05, 0.1), (0.07, 0.085)], FIN, 'chest', sides=14)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.0, 0, 0.06), (0.16, 0.17, 0.08), TRIM, 0.3, 0.7); m.ball(u + V((0.03 * s, -0.12, 0.08)), (0.055, 0.04, 0.055), GEM, f'upperarm.{x}', g=1); spikes(m, x, s, [((0.02, 0.02, 0.1), (0.7, 0.1, 1), 0.34, 0.12), ((0.08, 0.05, 0.05), (1, 0.2, 0.5), 0.3, 0.11), ((-0.06, 0.06, 0.12), (0.25, 0.3, 1), 0.3, 0.1)], TRIM)
        c, d, r = m.on(f'upperarm.{x}', 0.62); ring(m.bits, c, d, r + 0.006, 0.09, 0.022, TRIM, f'upperarm.{x}', sides=12); m.cuff(f'lowerarm.{x}', 0.2, 0.98, 0.02, 0.045, TRIM, sides=13)
        for i, (ox, oz) in enumerate(X2):
            z0 = CH.z + oz - 0.12; A = [V((ox * s * 0.8, CH.y, z0)), V(((ox + 0.2) * s, CH.y + 0.04, z0 - 0.12)), V(((ox + 0.3 - 0.06 * i) * s, CH.y + 0.0, z0 - 0.42)), V(((ox + 0.36 - 0.1 * i) * s, CH.y - 0.16, z0 - 0.72))]; bn = f'low{i}{x}'; Q = [curve_(A, q / 13) for q in range(14)]
            pipe(m, Q, lambda t: float(np.interp(t, [0, 0.15, 0.45, 0.6, 0.95, 1], [0.05, 0.075, 0.055, 0.06, 0.036, 0.03])), LEGS, bn, sides=9); ring(m.bits, Q[4], (Q[5] - Q[3]).normalized(), 0.066, 0.07, 0.02, TRIM, bn, sides=11); ring(m.bits, Q[10], (Q[11] - Q[9]).normalized(), 0.052, 0.12, 0.022, TRIM, bn, sides=11)
            h = Q[-1]; m.ball(h, (0.055, 0.045, 0.07), LEGS, bn, g=0.5); [tg(h + V((0.03 * q * s, -0.02, -0.03)), (0.3 * q * s, -0.25, -1), 0.17, 0.03, LEGS, bn, rings=4) for q in (-1, 0, 1)]; [tg(h + V((0.07 * q * s, -0.055, -0.17)), (0.3 * q * s, -0.3, -1), 0.17, 0.034, TRIM, bn, rings=4) for q in (-1, 0, 1)]
    m.claws(0.17, 0.03, n=3, spread=0.12, pid=TRIM)
    m.belt(0.15, 0.08, TRIM, th=0.035); [tg(p + q * 0.03, V((q.x * 0.5, q.y * 0.5, -1)), 0.3 if abs(a) > 0.6 else 0.2, 0.15, CLOTH, 'hips', flat=0.2, rings=5, profile=lambda t: 1 - t ** 3) for a, (p, q) in ((a, m.at(a, HP.z + 0.14)) for a in (-2.4, -1.6, -1.0, 1.0, 1.6, 2.4)) if p is not None]
    k_ = HP.z / 1.05; P0 = [HP + V((0, 0.02, 0.14))] + [V((HP.x + q[0], HP.y + q[1], q[2] * k_)) for q in TL[1:]]; n = 26; P = [curve_(P0, i / (n - 1)) for i in range(n)]; R = lambda t: float(np.interp(t, [0, 0.1, 0.28, 0.42, 0.6, 0.8, 1], [0.2, 0.25, 0.26, 0.24, 0.18, 0.1, 0.012])); P = [V((p.x, p.y, max(p.z, R(i / (n - 1)) + 0.01))) if i > 8 else p for i, p in enumerate(P)]
    pipe(m, P, R, FLESH, ['hips'] + [f'tail_{i}' for i in range(6)], sides=14); j = 8; ring(m.bits, P[j], (P[j + 1] - P[j - 1]).normalized(), R(j / 25) + 0.01, 0.13, 0.035, TRIM, 'tail_1', sides=18); ring(m.bits, P[j], (P[j + 1] - P[j - 1]).normalized(), R(j / 25) + 0.03, 0.05, 0.03, FIN, 'tail_1', sides=18)
    for c, a, k in (('Idle', 5, 1), ('Running_A', 13, 1), ('1H_Melee_Attack_Chop', 6, 1), ('Spellcast_Shoot', 6, 1), ('Hit_A', 8, 0.5), ('Death_A', 5, 0.5)):
        O.key(c, lambda t, a=a, k=k: {**{f'tail_{i}': ((0, 0, 1), a * (0.4 + 0.25 * i) * O.S(t, k, -0.13 * i)) for i in range(1, 6)}, **{f'low{i}{x}': ((1, 0, 0), (a + 4) * O.S(t, k, 0.2 * i + 0.12 * s)) for i in (0, 1) for s, x in SIDES}})
    hl = m.staff(-0.14, 0.1, 0.024, FIN); m.blade(hl, [(-0.04, 0.04, 0.1), (-0.1, 0.02, 0.28), (-0.12, 0.05, 0.5), (-0.02, 0.16, 0.72), (0.16, 0.24, 0.9)], METAL, th=0.024); [tg(hl(0.02 * q, -0.13, 0), hl(0.25 * q, -1, 0) - hl(0, 0, 0), 0.4, 0.05, FIN, 'hand.r', flat=0.3) for q in (-1, 1)]
    def paint(b):
        sk = C3(b, ((92, 92, 138), (190, 194, 226), (244, 246, 255)), 6.0); a = np.arctan2(b.x, -b.y); sk = mix(sk, rgb(96, 84, 160) * b.occ, ss(0.5, 0.75, b.noise(5.0, 2, 3)) * 0.45 * (b.z < CH.z)); bel = C3(b, ((120, 112, 156), (214, 210, 232), (255, 252, 255)), 4.0); seg = np.mod(b.z * 6.5 + 0.35 * np.cos(a * 2), 1); bel = mix(bel, rgb(118, 96, 156) * b.occ, ss(0.82, 0.96, seg) * 0.8)
        bk = C3(b, ((30, 30, 62), (92, 96, 146), (166, 172, 210)), 4.0); bk = bk * (0.8 + 0.3 * np.abs(np.sin(b.z * 26 + a * 7) * np.sin(b.z * 26 - a * 7))); tail = mix(bk, bel, ss(0.0, 0.45, b.front) * (b.z > 0.12)); tail = mix(tail, sk, ss(HP.z - 0.1, HP.z + 0.1, b.z)); gd = MT(b, (132, 44, 8), (255, 176, 66))
        return b.layer(sk, ((LEGS, sk), (FLESH, tail), (HEAD, facepaint(b, m, sk, rgb(70, 40, 96), rgb(90, 40, 110))), (HAIR, C3(b, ((10, 12, 30), (42, 46, 82), (100, 104, 150)))), (TRIM, gd), (FIN, C3(b, ((90, 10, 14), (190, 36, 30), (250, 110, 80)))), (GEM, rgb(230, 30, 80) * one(b)), (CLOTH, C3(b, ((110, 70, 130), (206, 150, 210), (250, 214, 246)))), (METAL, mix(MT(b, (130, 30, 14), (255, 160, 80)), rgb(255, 230, 190), ss(0.4, 0.2, b.g) * 0.6)), (EYE, rgb(255, 60, 120) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM], strength=0.6)


@form
def leotheras():
    m = Hero(KK, OUT, 'Leotheras', 'knight', 'bloodelf', dye=dict(skin=(rgb(130, 82, 72), rgb(252, 222, 208)), hair=(rgb(8, 8, 16), rgb(84, 82, 116))), bare=True); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.08, at=(0, -0.03, 0.2), brow=0.7, jaw=1.05, eye=(0.012, 0.005, 0.006), nose=0.9); hp = m.hp; longears(m); mane(m, 0.62, 0.065, n=13, a0=1.25, cap=(0.138, 0.152, 0.148)); tg(hp(0, 0.1, 0.18), (0, 0.8, 0.7), 0.12, 0.06, HAIR, part=m.hair)
    m.ball(hp(0, -0.02, 0.012), (0.164, 0.172, 0.056), LEATHER, 'head', g=0.3, seg=18); [tg(hp(0.05 * q, 0.16, 0.02), (0.3 * q, 0.6, -1), 0.26, 0.04, LEATHER, flat=0.25) for q in (-1, 1)]
    [pipe(m, [hp(0.12 * s, -0.09, 0.06), hp(0.145 * s, -0.13, -0.1), hp(0.13 * s, -0.17, -0.3), hp(0.1 * s, -0.2, -0.46)], lambda t: 0.034 * (1 - 0.8 * t), HAIR, 'head', sides=6, flat=0.5) for s in (1, -1)]
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.2, 1.0, 0.022, 0.03, FUR, sides=13); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.02, 0.04, 0.02, LEATHER, f'lowerarm.{x}', sides=13) for t in (0.25, 0.6, 0.95)]
        # a warglaive: two long hooked blades back to back, the grip between
        hl = N.slot(x); N.haft(m.bits, hl, -0.16, 0.16, 0.024, LEATHER, f'hand.{x}'); m.ball(hl(0.05, 0.12, 0), (0.05, 0.05, 0.05), GEM, f'hand.{x}', g=1)
        for q in (1, -1): m.blade(hl, [(-0.03 * q, 0.16 * q, 0.12 * q), (0.0, 0.28 * q, 0.28 * q), (0.05 * q, 0.38 * q, 0.5 * q), (0.24 * q, 0.5 * q, 0.7 * q), (0.56 * q, 0.6 * q, 0.84 * q)], METAL, side=x, th=0.026)
    m.skirt(HP.z + 0.13, 0.05, 0.25, 0.46, CLOTH, wave=0.035, folds=7, legs=0.5, ry=1.0, n=28, rows=7); m.belt(0.13, 0.13, LEATHER, th=0.04); f = m.front(0, HP.z + 0.13) or HP; m.ball(f + V((0, -0.045, 0)), (0.06, 0.02, 0.055), FUR, 'hips', g=0.9)
    def paint(b):
        sk = C3(b, ((130, 82, 72), (224, 178, 160), (252, 222, 208)), 6.0); sk = muscle(b, m, sk, rgb(150, 98, 88), 0.4); ink = np.maximum(gauss(np.abs(b.ax - 0.13 - 0.06 * np.sin(b.z * 13)), 0.03) * (b.z > SP.z + 0.05) * (b.z < HD.z - 0.05), gauss(np.abs(np.mod(b.z * 5 + b.ax * 2.5, 1) - 0.5), 0.14) * (b.ax > 0.3) * (b.ax < 0.62)); sk = mix(sk, rgb(26, 24, 34), np.clip(ink * 1.2, 0, 1) * 0.9)
        cl = C3(b, ((4, 4, 10), (18, 16, 30), (56, 50, 80)), 3.0); a = np.arctan2(b.x, -b.y); cl = mix(cl, rgb(86, 62, 118), ss(0.05, 0.02, np.abs(np.sin(a * 4 + b.z * 5)) * 0.4) * 0.35); lt = C3(b, ((14, 14, 24), (54, 54, 74), (108, 108, 132)))
        return b.layer(sk, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(120, 76, 70), rgb(170, 110, 100))), (HAIR, HR3(b, ((8, 8, 16), (30, 28, 46), (84, 82, 116)))), (CLOTH, cl), (LEATHER, lt), (FUR, C3(b, ((60, 26, 12), (136, 74, 40), (198, 130, 84)))), (METAL, mix(MT(b, (112, 72, 96), (240, 212, 206)), rgb(255, 120, 40), ss(0.5, 0.25, b.g) * 0.75)), (GEM, rgb(255, 90, 30) * one(b)), (EYE, rgb(30, 30, 40) * one(b))))
    m.paint(FORM, paint, glow=[GEM], strength=0.6)


@form
def solarian():
    m = Hero(KK, OUT, 'Solarian', 'mage', 'bloodelf', dye=dict(skin=(rgb(30, 24, 70), rgb(110, 96, 170))), bald=True, without=('Hair', 'Brow')); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb): hb(0, 0.0, 0.03, 0.115, 0.95, 1.0, 1.25)
    m.head((0, -0.02, 0.2), sculpt, 1.05, ratio=0.2); hp = m.hp; m.ball(hp(0, -0.075, 0.02), (0.075, 0.062, 0.115), GLOW, 'head', g=0.7); K.lathe(m.bits, hp(0, 0.03, -0.14), V((0, -0.02, 1)), [(0, 0.14), (0.1, 0.135), (0.22, 0.14), (0.3, 0.11), (0.34, 0.0)], TUNIC, 'head', sides=16) if False else m.ball(hp(0, 0.045, 0.05), (0.145, 0.13, 0.18), TUNIC, 'head', g=0.5, seg=14)
    for s in (1, -1):      # the crest: horns up from brow and temple, a cheek piece down each side
        hornat(m, [hp(0.07 * s, -0.08, 0.14), hp(0.12 * s, -0.08, 0.28), hp(0.1 * s, -0.04, 0.42), hp(0.16 * s, 0.0, 0.52)], 0.04, pid=TRIM); hornat(m, [hp(0.13 * s, 0.0, 0.08), hp(0.24 * s, 0.02, 0.2), hp(0.24 * s, 0.04, 0.34), hp(0.33 * s, 0.06, 0.44)], 0.036, pid=TRIM); tg(hp(0.105 * s, -0.07, 0.06), (0.05 * s, -0.12, -1), 0.24, 0.06, TRIM, flat=0.35)
    tg(hp(0, -0.12, 0.13), (0, 0.05, 1), 0.3, 0.07, TRIM, flat=0.4)
    for s, x in SIDES:      # shoulders all curl and thorn
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.02, 0, 0.07), (0.17, 0.17, 0.08), TUNIC, 0.35, 0.6); [pipe(m, [curve_([u + V((0.02 * s, dy, 0.1)), u + V((0.16 * s, dy * 1.5, 0.28)), u + V((0.34 * s, dy * 1.6, 0.26)), u + V((0.36 * s, dy * 1.2, 0.12))], i / 9) for i in range(10)], lambda t: 0.034 * (1 - 0.75 * t), TRIM, f'upperarm.{x}', sides=6) for dy in (-0.09, 0.09)]; spikes(m, x, s, [((0.06, 0.0, 0.1), (0.8, 0, 1), 0.42, 0.1), ((-0.05, 0.05, 0.12), (0.15, 0.2, 1), 0.36, 0.09)], TRIM)
        m.cuff(f'upperarm.{x}', 0.25, 1.02, 0.03, 0.04, CLOTH, sides=13); m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.03, 0.06, CLOTH, sides=14); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.03 + 0.03 * t, 0.045, 0.022, TRIM, f'lowerarm.{x}', sides=14) for t in (0.08, 0.95)]
    m.skirt(HP.z + 0.15, 0.03, 0.25, 0.48, CLOTH, wave=0.035, folds=8, legs=0.5, ry=1.0, n=28, rows=7); m.belt(0.15, 0.08, TRIM, th=0.03); f = m.front(0, HP.z + 0.15) or HP; N.panel(m.bits, [f + V((0, -0.05 - 0.13 * t, 0.03 - (HP.z - 0.05) * t)) for t in np.linspace(0, 1, 7)], 0.17, 0.022, TUNIC, 'hips', taper=-0.25); g_ = m.front(0, CH.z + 0.04) or CH; tg(g_ + V((0, 0, -0.1)), (0, -0.06, 1), 0.26, 0.12, TRIM, 'chest', flat=0.25); m.ball(g_ + V((0, -0.05, 0.04)), (0.035, 0.03, 0.05), GEM, 'chest', g=1)
    hl = m.staff(-0.1, 0.08, 0.02, TRIM); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); tg(hl(0, 0.05, 0), d, 0.42, 0.13, GEM, 'hand.r', sides=5, rings=4, profile=lambda t: 0.55 + 1.6 * t if t < 0.3 else 1.45 * (1 - t)); [tg(hl(0.05 * q, 0.05, 0), hl(0.5 * q, 1, 0) - hl(0, 0, 0), 0.22, 0.06, GEM, 'hand.r', sides=5, rings=4) for q in (-1, 1)]
    def paint(b):
        vi = C3(b, ((12, 6, 30), (42, 28, 74), (84, 68, 124)), 4.0); si = MT(b, (74, 70, 112), (214, 210, 240)); a = np.arctan2(b.x, -b.y); fg = ss(0.05, 0.02, np.abs(np.sin(a * 5 + 1.4 * np.sin(b.z * 11))) * 0.22) * ss(0.95, 0.6, np.mod(b.z * 2.2, 1)); cl = mix(vi, si, np.maximum(fg * 0.9, ss(0.03, 0.015, np.abs(b.z - 0.1)))); body = mix(vi, si, filigree(b, 4.0) * 0.5)
        return b.layer(body, ((LEGS, body), (HEAD, vi * 0.6), (CLOTH, cl), (TUNIC, mix(vi * 0.8, si, filigree(b, 5.0) * 0.6)), (TRIM, mix(si, rgb(120, 90, 190), 0.25)), (GEM, mix(rgb(150, 90, 255), rgb(236, 206, 255), b.g)), (GLOW, mix(rgb(20, 20, 220), rgb(90, 110, 255), b.g) * one(b))))
    m.paint(FORM, paint, glow=[GLOW, GEM], strength=0.8)


@form
def capernian():
    m = Hero(KK, OUT, 'Capernian', 'mage', 'bloodelf', dye=dict(skin=(rgb(116, 78, 82), rgb(250, 224, 216)), hair=(rgb(62, 54, 84), rgb(216, 208, 232)))); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.05, female=True, brow=0.5, jaw=0.75, eye=(0.022, 0.009, 0.012)); hp = m.hp; longears(m, 0.95); mane(m, 0.4, 0.06, n=12, a0=0.95, cap=(0.14, 0.153, 0.145)); tg(hp(0, -0.1, 0.17), (0.6, -0.3, -0.5), 0.2, 0.06, HAIR, part=m.hair, bend=V((0, 0, -1)), bendk=0.8)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for i in range(2): m.shell(s, x, (0.0 + 0.1 * i, 0, 0.08 - 0.05 * i), (0.17, 0.18, 0.07), TUNIC if i == 0 else CLOTH, 0.3 + 0.3 * i, 0.6)
        m.ball(u + V((0.05 * s, -0.13, 0.1)), (0.05, 0.035, 0.05), GEM, f'upperarm.{x}', g=1); spikes(m, x, s, [((0.0, 0.05, 0.11), (0.35, 0.15, 1), 0.34, 0.1), ((0.08, 0.0, 0.1), (0.8, 0, 0.9), 0.36, 0.1), ((0.13, 0.03, 0.04), (1, 0.1, 0.35), 0.28, 0.09), ((-0.02, -0.1, 0.1), (0.4, -0.7, 0.8), 0.2, 0.08)], METAL)
        m.cuff(f'upperarm.{x}', 0.3, 1.02, 0.025, 0.03, TUNIC, sides=13); m.cuff(f'lowerarm.{x}', 0.0, 0.98, 0.025, 0.09, TUNIC, sides=14); c, d, r = m.on(f'lowerarm.{x}', 0.96); ring(m.bits, c, d, r + 0.08, 0.05, 0.022, CLOTH, f'lowerarm.{x}', sides=14)
    m.skirt(HP.z + 0.15, 0.03, 0.25, 0.5, CLOTH, wave=0.04, folds=8, legs=0.5, ry=1.0, n=28, rows=7); m.belt(0.17, 0.09, TUNIC, th=0.03); f = m.front(0, HP.z + 0.17) or HP; m.ball(f + V((0, -0.045, 0)), (0.05, 0.025, 0.035), GEM, 'hips', g=1); g_ = m.front(0, CH.z - 0.02) or CH; [tg(g_ + V((0.03 * s, 0, -0.12)), (0.45 * s, -0.12, 1), 0.3, 0.06, METAL, 'chest', flat=0.3) for s in (1, -1)]
    hl = m.staff(-0.02, 0.02, 0.015, TUNIC); c = hl(0, 0.17, 0); m.ball(c, 0.12, GLOW, 'hand.r', g=0.7, seg=14); [ring(m.bits, c, V(d), 0.155, 0.02, 0.012, FIN, 'hand.r', sides=18) for d in ((0, 0.3, 1), (1, 0.3, 0.2))]
    def paint(b):
        sk = C3(b, ((116, 78, 82), (216, 176, 172), (250, 224, 216)), 6.0); rd = C3(b, ((46, 4, 10), (142, 16, 26), (214, 62, 56)), 3.5); bk = C3(b, ((12, 8, 16), (46, 36, 52), (100, 86, 110))); a = np.arctan2(b.x, -b.y); mid = ss(0.5, 0.42, np.abs(a)); skt = mix(bk, rd, mid); skt = mix(skt, rgb(96, 12, 30) * b.occ, mid * ss(0.05, 0.02, np.abs(np.abs(np.sin(b.z * 13)) * 0.3 - np.abs(a) * 0.6))); skt = mix(skt, rgb(110, 70, 220), ss(0.02, 0.01, np.abs(b.z - 0.22)) * (np.abs(a) < 0.4)); skt = mix(skt, bk, ss(0.34, 0.3, b.z) * 0.7)
        nk = CH.z - 0.06 + 1.1 * np.clip(b.ax - 0.02, 0, 1); body = np.where((b.z > nk) & (b.front > -0.2) & (b.ax < 0.2) | (b.z > HD.z - 0.02), sk, np.where(b.ax > abs(bh('hand.l').x) - 0.02, sk, mix(rd, bk, ss(0.08, 0.14, b.ax) * (b.z < CH.z + 0.1))))
        return b.layer(body, ((LEGS, bk), (HEAD, facepaint(b, m, sk, rgb(70, 40, 60), rgb(170, 60, 70))), (HAIR, HR3(b, ((62, 54, 84), (146, 136, 172), (216, 208, 232)))), (CLOTH, skt), (TUNIC, bk), (METAL, MT(b, (50, 44, 60), (190, 184, 206))), (GEM, rgb(70, 110, 255) * one(b)), (GLOW, mix(rgb(240, 50, 30), rgb(255, 200, 150), b.g)), (FIN, rgb(255, 130, 90) * one(b)), (EYE, rgb(110, 255, 120) * one(b))))
    m.paint(FORM, paint, glow=[GLOW, GEM, EYE, FIN], strength=0.6)


def plated(name, **q): return Man(KK, OUT, name, **{**dict(leg=3.3, sh=0.3, arm=1.4, w=0.86, ak=0.74, lk=0.7, hk=0.9, fk=0.95, waist=0.82, toes=0, fingers=3, wide=1.1, bend={'chest': 4, 'head': -4}), **q})
def casque(m, k, pid, slit=(0.1, 0.02), z=0.02):      # a shut helm: the bowl, a keel, a slot
    def sculpt(hb): hb(0, 0.02, 0.04, 0.12, 1, 1.05, 1.1)
    m.head((0, -0.03, 0.2), sculpt, k, ratio=0.2); hp = m.hp; K.lathe(m.bits, hp(0, 0.01, -0.13), V((0, -0.03, 1)), [(0, 0.12), (0.0, 0.145), (0.12, 0.165), (0.24, 0.165), (0.33, 0.13), (0.4, 0.07), (0.42, 0.0)], pid, 'head', sides=16); m.ball(hp(0, -0.14, z), (slit[0], 0.04, slit[1]), MOUTH, 'head', g=0)
def armour(m, plate, trim, under, knee=0.13):      # breast, greaves, sabatons and gauntlets, each edged
    HP, SP, CH = m.HP, m.SP, m.CH; N.girdle(m.bits, m.btree, CH.z - 0.0, 0.0, 0.34, 0.03, plate, 'chest', far=0.55); N.girdle(m.bits, m.btree, SP.z + 0.05, 0.0, 0.26, 0.022, plate, 'spine', far=0.55); f = m.front(0, CH.z) or CH; slab(m, sym([(0.0, CH.z - 0.26), (0.09, CH.z - 0.1), (0.2, CH.z + 0.12), (0.08, CH.z + 0.1), (0.0, CH.z + 0.02)]), f.y - 0.075, f.y - 0.02, trim, 'chest', 0.85)
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.1, 1.0, 0.045, 0.045, plate, th=0.035, sides=13); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.05, 0.035, 0.022, trim, f'lowerarm.{x}', sides=13) for t in (0.1, 0.97)]; h = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.35); m.ball(h + V((0, 0, 0.03)), (0.11, 0.09, 0.055), plate, f'hand.{x}', g=0.7)
        m.cuff(f'lowerleg.{x}', 0.05, 1.0, 0.045, 0.03, plate, th=0.035, sides=14); k = bh(f'lowerleg.{x}'); m.tg(k + V((0, -knee, -0.1)), (0, -0.1, 1), 0.3, 0.12, trim, f'lowerleg.{x}', flat=0.4, rings=5); ring(m.bits, *m.on(f'lowerleg.{x}', 0.93)[:2], m.on(f'lowerleg.{x}', 0.93)[2] + 0.04, 0.04, 0.022, trim, f'lowerleg.{x}', sides=14)
        f_ = bh(f'foot.{x}'); m.ball((f_.x, f_.y - 0.13, 0.08), (0.13, 0.27, 0.1), plate, f'toes.{x}', g=0.6); m.cuff(f'upperleg.{x}', 0.1, 0.95, 0.02, 0.03, under, sides=14)


@form
def sanguinar():
    m = Hero(KK, OUT, 'Sanguinar', 'knight', 'bloodelf', bald=True, keep=(EYE,), without=('Hair', 'Brow')); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; casque(m, 1.05, PLATE, (0.012, 0.09), -0.02); hp = m.hp; [m.ball(hp(0.055 * s, -0.152, 0.035), (0.026, 0.012, 0.012), EYE, 'head', g=1) for s in (1, -1)]; tg(hp(0, -0.13, 0.1), (0, 0.2, 1), 0.36, 0.08, FIN, flat=0.4); [tg(hp(0.05 * s, -0.15, -0.01), (0.03 * s, -0.05, -1), 0.17, 0.06, FIN, flat=0.35) for s in (1, -1)]
    for s, x in SIDES:
        # the two tall blades that stand by his helm, curling in at the top
        P = [HD + V((a * s, 0.1, z)) for a, z in ((0.2, -0.05), (0.42, 0.2), (0.4, 0.52), (0.2, 0.74))]; Q = [curve_(P, i / 11) for i in range(12)]; pipe(m, Q, lambda t: 0.1 * (1 - 0.92 * t ** 1.8), FIN, 'chest', sides=6, flat=0.4); pipe(m, [q + V((0.03 * s, 0.05, -0.02)) for q in Q], lambda t: 0.1 * (1 - 0.92 * t ** 1.8), PLATE, 'chest', sides=6, flat=0.4)
        u = bh(f'upperarm.{x}'); fl = lambda P: [(s * (abs(u.x) + a), u.z + b_) for a, b_ in P][::s]; slab(m, fl([(-0.14, 0.02), (-0.12, 0.2), (0.1, 0.22), (0.5, 0.34), (0.3, 0.06), (0.1, -0.04)]), -0.17, 0.17, FIN, 'chest', 0.75); slab(m, fl([(-0.12, 0.07), (-0.1, 0.24), (0.06, 0.26), (0.36, 0.3), (0.2, 0.1)]), -0.2, 0.2, PLATE, 'chest', 0.7); m.shell(s, x, (0.08, 0, -0.02), (0.16, 0.18, 0.1), PLATE, 0.6, 0.6); tg(u + V((0.1 * s, 0, 0.02)), (1 * s, 0, 0.15), 0.34, 0.12, FIN, f'upperarm.{x}', flat=0.4)
    armour(m, PLATE, FIN, LEATHER); m.belt(0.08, 0.1, FIN, th=0.05); f = m.front(0, HP.z + 0.08) or HP; m.ball(f + V((0, -0.06, 0)), (0.06, 0.03, 0.035), GEM, 'hips', g=1); m.skirt(HP.z + 0.05, HP.z - 0.42, 0.25, 0.36, CLOTH, wave=0.02, folds=5, legs=0.85, rows=5, gap=0.55)
    hl = m.staff(-0.25, 0.4, 0.026, PLATE); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); K.lathe(m.bits, hl(0, 0.3, 0), d, [(0, 0.03), (0.02, 0.09), (0.1, 0.15), (0.24, 0.17), (0.36, 0.12), (0.42, 0.0)], GEM, 'hand.r', sides=6); [tg(hl(0, 0.44, 0), hl(math.cos(a), 0.3, math.sin(a)) - hl(0, 0, 0), 0.26, 0.09, GEM, 'hand.r', sides=5, rings=4) for a in np.linspace(0, 6.28, 6)[:-1]]
    a_ = bh('lowerarm.l').lerp(bh('hand.l'), 0.6) + V((0.0, -0.13, 0.0)); K.lathe(m.bits, a_, V((0.15, -1, 0)), [(0, 0.0), (0.0, 0.3), (0.04, 0.3), (0.08, 0.2), (0.12, 0.0)], TRIM, 'lowerarm.l', sides=16); [tg(a_ + V((0.27 * math.sin(a), 0, 0.27 * math.cos(a))), (math.sin(a), -0.1, math.cos(a)), 0.17, 0.07, TRIM, 'lowerarm.l', flat=0.4, rings=4) for a in np.linspace(0, 6.28, 9)[:-1]]; tg(a_ + V((0.01, -0.08, 0)), (0.1, -1, 0), 0.2, 0.06, METAL, 'lowerarm.l')
    def paint(b):
        bk = MT(b, (14, 10, 16), (92, 82, 98)); rd = MT(b, (100, 4, 10), (240, 44, 40)); lt = C3(b, ((12, 8, 14), (42, 32, 44), (90, 76, 92))); return b.layer(lt, ((LEGS, lt), (HEAD, bk), (PLATE, mix(bk, rd, ss(0.03, 0.015, np.abs(np.mod(b.z * 1.0 + 0.5 * b.ax, 0.16) - 0.08) * 1.0) * 0.55)), (FIN, rd), (LEATHER, lt), (CLOTH, mix(C3(b, ((20, 6, 12), (54, 22, 32), (96, 56, 66))), rd, ss(0.08, 0.04, b.g) * 0.8)), (GEM, mix(rgb(240, 70, 70), rgb(255, 210, 200), b.g)), (TRIM, MT(b, (112, 66, 22), (236, 184, 96))), (METAL, MT(b, (90, 88, 100), (230, 228, 234))), (MOUTH, rgb(8, 4, 8) * one(b)), (EYE, rgb(255, 220, 120) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM], strength=0.5)


@form
def thaladred():
    m = Hero(KK, OUT, 'Thaladred', 'knight', 'bloodelf', bald=True, keep=(EYE,), without=('Hair', 'Brow')); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; casque(m, 1.1, PLATE, (0.09, 0.02), 0.035); hp = m.hp; [m.ball(hp(0.055 * s, -0.165, 0.035), (0.026, 0.012, 0.012), EYE, 'head', g=1) for s in (1, -1)]
    [tg(hp(0.035 * k, -0.14, -0.03), (0.12 * k, -0.18, -1), 0.3 - 0.04 * abs(k), 0.06, TRIM, flat=0.4) for k in (-2, -1, 0, 1, 2)]; tg(hp(0, -0.15, 0.1), (0, 0.15, 1), 0.3, 0.08, TRIM, flat=0.4)
    for s, x in SIDES:
        hornat(m, [hp(0.12 * s, 0.0, 0.12), hp(0.34 * s, 0.02, 0.18), hp(0.42 * s, 0.0, 0.4), hp(0.28 * s, -0.02, 0.62)], 0.075, pid=CLAW); ring(m.bits, hp(0.17 * s, 0.0, 0.135), V((1 * s, 0, 0.25)), 0.075, 0.05, 0.02, TRIM, 'head', sides=10)
        u = bh(f'upperarm.{x}')      # feathers of iron, row on row, off a high collar and down past the elbow
        m.ball(u + V((0.0, 0, 0.13)), (0.25, 0.25, 0.15), PLATE, 'chest', g=0.6)
        for r_, (n, L, z) in enumerate(((4, 0.34, 0.24), (5, 0.5, 0.14), (5, 0.66, 0.02))):
            for k in range(n): q = (k - (n - 1) / 2) / ((n - 1) / 2); tg(u + V(((0.02 + 0.09 * r_) * s, 0.17 * q, z)), ((1.05 - 0.28 * r_) * s, 0.45 * q, 0.35 - 0.6 * r_), L, 0.13, PLATE if r_ % 2 else TRIM, 'chest' if r_ < 2 else f'upperarm.{x}', flat=0.28, rings=6, bend=V((0, 0, -1)), bendk=0.35, profile=lambda t: 0.8 + 0.4 * t - 1.2 * t ** 3)
    armour(m, PLATE, TRIM, FUR); m.belt(0.06, 0.12, TRIM, th=0.055); m.skirt(HP.z + 0.03, HP.z - 0.36, 0.3, 0.4, LEATHER, wave=0.03, folds=6, legs=0.85, rows=4, gap=0.4); f = m.front(0, HP.z + 0.04) or HP; m.ball(f + V((0, -0.07, 0)), (0.085, 0.035, 0.075), PLATE, 'hips', g=0.9)
    hl = m.staff(-0.55, 0.75, 0.03, LEATHER); [m.blade(hl, [(0.03 * q, 0.1 * q, 0.38), (0.03 * q, 0.34 * q, 0.24), (0.05 * q, 0.44 * q, 0.5), (0.03 * q, 0.36 * q, 0.78), (0.03 * q, 0.12 * q, 0.68)] if q > 0 else [(-0.1, -0.03, 0.42), (-0.3, -0.03, 0.4), (-0.22, -0.03, 0.62), (-0.1, -0.03, 0.66)], METAL, th=0.035) for q in (1, -1)]; tg(hl(0, 0.72, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.3, 0.07, METAL, 'hand.r', flat=0.4); [tg(hl(0.3, 0.3 + 0.13 * k, 0), hl(0.7, 0.8, 0.2 * (k - 1)) - hl(0, 0, 0), 0.26, 0.08, GLOW, 'hand.r', rings=4) for k in range(4)]
    def paint(b):
        dk = MT(b, (30, 14, 14), (128, 78, 62)); br = MT(b, (140, 36, 6), (255, 140, 52)); hot = ss(0.32, 0.1, b.ax) * ss(0.0, 0.5, b.front) * (b.z > m.SP.z) * (b.z < m.HD.z); fu = b.fur(rgb(20, 14, 14), rgb(66, 46, 40), rgb(118, 90, 76)); ed = ss(0.03, 0.012, np.abs(np.sin(b.z * 17 + 3 * np.sin(b.ax * 13))) * 0.14)
        return b.layer(fu, ((LEGS, fu), (HEAD, dk), (PLATE, mix(dk, br, np.maximum(ed * 0.55, np.maximum(ss(0.12, 0.05, b.g) * 0.7, hot * 0.85)))), (TRIM, br), (FUR, fu), (LEATHER, C3(b, ((22, 14, 12), (72, 48, 38), (124, 92, 74)))), (CLAW, b.horn(rgb(150, 100, 60), rgb(64, 40, 34), rgb(26, 18, 22))), (METAL, mix(MT(b, (60, 40, 40), (210, 180, 170)), rgb(255, 110, 30), ss(0.7, 0.95, b.g) * 0.7)), (GLOW, mix(rgb(255, 90, 20), rgb(255, 210, 90), b.g)), (MOUTH, rgb(10, 4, 4) * one(b)), (EYE, rgb(255, 210, 120) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.6)


@form
def telonicus():
    m = Hero(KK, OUT, 'Telonicus', 'knight', 'bloodelf', bald=True, keep=(EYE,), without=('Hair', 'Brow')); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; casque(m, 1.05, PLATE, (0.085, 0.022), 0.03); hp = m.hp; [m.ball(hp(0.052 * s, -0.158, 0.03), (0.036, 0.014, 0.014), EYE, 'head', g=1) for s in (1, -1)]; tg(hp(0, -0.15, 0.0), (0, -0.12, -1), 0.24, 0.12, PLATE, flat=0.35)
    for s in (1, -1): hornat(m, [hp(0.13 * s, 0.02, 0.1), hp(0.25 * s, 0.04, 0.18), hp(0.27 * s, 0.04, 0.34), hp(0.2 * s, 0.02, 0.46)], 0.05, pid=PLATE); tg(hp(0.08 * s, 0.02, 0.2), (0.25 * s, 0.35, 1), 0.2, 0.06, PLATE)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for i in range(3): m.shell(s, x, (-0.04 + 0.1 * i, 0, 0.14 - 0.07 * i), (0.22 - 0.02 * i, 0.24 - 0.02 * i, 0.1), PLATE if i != 1 else METAL, 0.15 + 0.3 * i, 0.65, bone='chest' if i == 0 else f'upperarm.{x}')
        if s > 0: [tg(u + V((0.05 * k * s, 0.09 * q, 0.2 - 0.04 * k)), ((0.3 + 0.25 * k) * s, 0.25 * q, 1 - 0.15 * k), 0.3, 0.07, GLOW, 'chest' if k < 1 else f'upperarm.{x}', flat=0.6, rings=5) for k in range(4) for q in (-1, 1)]
        else: m.ball(u + V((0.05 * s, -0.17, 0.12)), (0.07, 0.03, 0.07), TRIM, f'upperarm.{x}', g=0.9); tg(u + V((0.05 * s, 0, 0.2)), (0.6 * s, 0, 1), 0.24, 0.1, PLATE, f'upperarm.{x}', flat=0.5)
    armour(m, PLATE, METAL, CLOTH); [m.cuff(f'upperleg.{x}', 0.15, 1.02, 0.03, 0.07, CLOTH, sides=15) for s, x in SIDES]; [m.cuff(f'lowerleg.{x}', -0.05, 0.36, 0.1, 0.05, CLOTH, sides=15) for s, x in SIDES]; m.belt(0.08, 0.11, LEATHER, th=0.045); f = m.front(0, HP.z + 0.08) or HP; m.ball(f + V((0, -0.05, 0)), (0.06, 0.025, 0.05), TRIM, 'hips', g=0.9); [m.ball(p + q * 0.06, (0.05, 0.04, 0.06), LEATHER, 'hips', g=0.6) for p, q in (m.at(a, HP.z + 0.05) for a in (-1.2, -0.75, 0.75, 1.2)) if p is not None]
    hl = m.staff(-0.12, 0.1, 0.026, LEATHER); m.blade(hl, [(-0.06, 0.06, 0.1), (-0.05, 0.05, 0.3), (-0.07, 0.07, 0.6), (-0.03, 0.03, 0.85), (0, 0, 0.98)], GEM, th=0.028); [tg(hl(0, 0.1, 0), hl(q, 0.25, 0) - hl(0, 0, 0), 0.17, 0.05, METAL, 'hand.r') for q in (1, -1)]
    def paint(b):
        bk = MT(b, (18, 13, 10), (98, 78, 60)); gm = MT(b, (62, 40, 26), (196, 146, 100)); vein = ss(0.03, 0.012, np.abs(np.sin(b.z * 15 + 3 * np.sin(b.ax * 14))) * 0.14); cl = C3(b, ((18, 13, 10), (52, 40, 32), (100, 80, 62)))
        return b.layer(cl, ((LEGS, cl), (HEAD, bk), (PLATE, mix(bk, gm, np.maximum(ss(0.12, 0.05, b.g) * 0.8, vein * 0.6))), (METAL, gm), (CLOTH, cl), (LEATHER, C3(b, ((26, 18, 12), (82, 58, 38), (134, 102, 72)))), (TRIM, MT(b, (110, 90, 30), (236, 210, 110))), (GEM, mix(rgb(230, 40, 40), rgb(255, 170, 150), b.g)), (GLOW, mix(rgb(255, 130, 0), rgb(255, 236, 60), b.g)), (MOUTH, rgb(6, 6, 4) * one(b)), (EYE, rgb(230, 255, 60) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW, GEM], strength=0.6)


@form
def archimonde():
    m = Man(KK, OUT, 'Archimonde', leg=4.1, sh=0.47, arm=1.75, w=1.28, ak=1.15, lk=1.0, hk=1.35, fk=0.7, waist=0.78, toes=0, fingers=3, wide=1.25, digi=0.7, hump=0.5, spine=1.15, bend={'spine': 2, 'chest': 5, 'head': -8}, body_ratio=0.07); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.5, at=(0, -0.07, 0.27), brow=1.1, jaw=1.1, eye=(0.028, 0.01, 0.014)); hp = m.hp; m.ball(hp(0, 0.03, 0.12), (0.125, 0.15, 0.13), HEAD, 'head', g=0.6, seg=14); [tg(hp(0.055 * k, -0.07 - 0.02 * (k == 0), 0.13), (0.22 * k, 0.35, 1), 0.2 if k else 0.26, 0.07, HEAD, flat=0.5) for k in (-1, 0, 1)]
    for s in (1, -1): tg(hp(0.12 * s, 0.02, 0.0), (0.7 * s, 0.4, 0.9), 0.34, 0.075, HEAD, flat=0.35, rings=7); pipe(m, [curve_([hp(0.07 * s, -0.12, -0.13), hp(0.1 * s, -0.17, -0.27), hp(0.08 * s, -0.19, -0.42)], i / 7) for i in range(8)], lambda t: 0.03 * (1 - 0.7 * t), HEAD, 'head', sides=6)
    pipe(m, [hp(0, -0.13, -0.15), hp(0, -0.18, -0.26), hp(0, -0.19, -0.36)], lambda t: 0.03 * (1 - 0.7 * t), HEAD, 'head', sides=6)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')      # the saddles: broad plates laid like petals, their points turned up and back
        for i in range(3): m.shell(s, x, (-0.14 + 0.19 * i, 0, 0.15 - 0.04 * i), (0.22, 0.29 - 0.02 * i, 0.07), TRIM if i != 1 else PLATE, 0.05 + 0.3 * i, 0.7, bone='chest' if i < 2 else f'upperarm.{x}')
        [tg(u + V((dx * s, dy, dz)), (ex * s, ey, ez), L, 0.17, TRIM, 'chest', flat=0.35, rings=6, bend=V((0, 0.4, 1)), bendk=0.4) for dx, dy, dz, ex, ey, ez, L in ((0.18, 0.12, 0.16, 1, 0.35, 0.35, 0.52), (0.1, -0.2, 0.14, 0.8, -0.7, 0.3, 0.42), (-0.05, 0.24, 0.2, 0.5, 0.8, 0.7, 0.5), (0.28, -0.05, 0.06, 1, -0.1, 0.1, 0.5), (-0.12, -0.16, 0.14, 0.35, -0.5, 1, 0.36), (-0.12, 0.1, 0.16, 0.3, 0.3, 1, 0.42), (0.2, 0.0, 0.14, 1, 0.1, 0.55, 0.5))]; [m.ball(u + V((dx * s, -0.29, 0.12)), 0.045, PLATE, 'chest', g=1, seg=8, rings=5) for dx in (-0.15, 0.02)]
        m.cuff(f'lowerarm.{x}', 0.1, 1.0, 0.06, 0.05, TRIM, th=0.045, sides=14); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.06, 0.05, 0.03, PLATE, f'lowerarm.{x}', sides=14) for t in (0.12, 0.55, 0.97)]
        k = bh(f'lowerleg.{x}'); m.cuff(f'lowerleg.{x}', -0.02, 0.88, 0.09, 0.05, TRIM, th=0.05, sides=14); tg(k + V((0, -0.2, -0.22)), (0, -0.12, 1), 0.62, 0.2, TRIM, f'lowerleg.{x}', flat=0.4, rings=6); m.ball(k + V((0, -0.25, 0.02)), (0.08, 0.04, 0.09), PLATE, f'lowerleg.{x}', g=1); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.08, 0.05, 0.03, PLATE, f'lowerleg.{x}', sides=14) for t in (0.1, 0.8)]
    hooves(m, 1.5); m.belt(0.08, 0.26, PLATE, th=0.07); m.belt(0.2, 0.06, TRIM, th=0.09); m.belt(-0.03, 0.05, TRIM, th=0.09); f = m.front(0, HP.z + 0.08) or HP; m.ball(f + V((0, -0.1, 0.02)), (0.16, 0.05, 0.16), TRIM, 'hips', g=0.9); m.ball(f + V((0, -0.14, 0.02)), (0.07, 0.03, 0.07), GEM, 'hips', g=1)
    # aprons of bronze-bound hide all the way round, a deep one before and one behind
    for k in range(10): a = -2.7 + 5.4 * k / 9; q0 = 0.27 + 0.1 * (k % 2); p, q = m.at(a, HP.z + 0.0); p is not None and N.panel(m.bits, [p + q * (0.05 + 0.1 * t) + V((0, 0, -0.02 - q0 * t)) for t in np.linspace(0, 1, 5)], 0.2, 0.03, CLOTH, 'hips' if abs(a) < 0.5 or abs(a) > 2.4 else f"upperleg.{'l' if a > 0 else 'r'}", taper=0.5)
    N.panel(m.bits, [f + V((0, -0.1 - 0.07 * t, -0.08 - 0.68 * t)) for t in np.linspace(0, 1, 6)], 0.27, 0.035, CLOTH, 'hips', taper=0.35); N.panel(m.bits, [f + V((0, -0.135 - 0.07 * t, -0.1 - 0.5 * t)) for t in np.linspace(0, 1, 5)], 0.17, 0.03, TRIM, 'hips', taper=0.4)
    tb_ = [HP + V((0, 0.2, 0.0)), HP + V((0, 0.42, -0.25)), HP + V((0.05, 0.6, -0.62)), HP + V((0.1, 0.8, -0.72))]; pipe(m, [curve_(tb_, i / 11) for i in range(12)], lambda t: 0.12 * (1 - 0.85 * t), LEGS, 'hips', sides=9)
    def paint(b):
        c = ((58, 62, 110), (134, 144, 196), (210, 220, 246)); sk = C3(b, c, 2.4); sk = muscle(b, m, sk, rgb(*c[0]), 0.5); br = MT(b, (74, 40, 14), (255, 190, 96)); dk = MT(b, (54, 28, 10), (214, 142, 66)); pat = ss(0.03, 0.012, np.abs(np.sin(b.z * 13 + 2.6 * np.sin(b.ax * 9))) * 0.13); cl = C3(b, ((34, 20, 12), (98, 62, 36), (156, 108, 66)))
        return b.layer(sk, ((LEGS, sk), (HEAD, facepaint(b, m, sk, rgb(54, 50, 104), rgb(84, 74, 136))), (TRIM, mix(br, dk * 0.6, pat * 0.6)), (PLATE, dk), (CLOTH, mix(cl, br, np.maximum(ss(0.14, 0.06, b.g), pat * 0.5))), (CLAW, b.horn(rgb(14, 16, 44), rgb(40, 44, 90), rgb(96, 102, 160))), (GEM, rgb(255, 214, 110) * one(b)), (EYE, rgb(170, 255, 90) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.9)


@form
def karathress():
    TL = [(0, 0.0, 1.05), (0, 0.02, 0.62), (0, -0.05, 0.24), (0, 0.42, 0.17), (0, 1.0, 0.15), (0, 1.5, 0.13), (0.1, 1.95, 0.1)]
    def bones(eb):
        h = eb['hips'].head.copy(); par = eb['hips']
        for i in range(6):
            a = eb.new(f'tail_{i}'); a.head = V((h.x + TL[i][0], h.y + TL[i][1], TL[i][2] / 1.05 * h.z)); a.tail = V((h.x + TL[i + 1][0], h.y + TL[i + 1][1], TL[i + 1][2] / 1.05 * h.z)); a.parent = par; par = a
    m = stand('naga', 'Karathress', bones=bones); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.02, 0.04, 0.15, 0.95, 1.1, 0.9); hb(0, -0.13, -0.0, 0.11, 1.05, 1.2, 0.75); hb(0, -0.25, -0.02, 0.085, 1.15, 1.1, 0.65); hb(0, -0.2, -0.1, 0.08, 1.15, 1.3, 0.45)
        for s in (1, -1): hb(0.07 * s, -0.09, 0.075, 0.045, 1.2, 1.3, 0.8)
    m.head((0, -0.14, 0.14), sculpt, 1.3); hp = m.hp; m.eyes(0.085, 0.05, (0.024, 0.014, 0.02), -0.3)
    for k in range(5):
        for s in (1, -1): tg(hp(0.02 + 0.075 * s * 1, -0.3 + 0.05 * k, -0.04), (0.1 * s, -0.1, -1), 0.075, 0.018, BONE, rings=3); tg(hp(0.065 * s, -0.27 + 0.05 * k, -0.09), (0.1 * s, -0.1, 1), 0.06, 0.016, BONE, rings=3)
    # the frill: long spines with webs lit orange, a wheel of them behind the skull; feelers hung from the jaw with rings
    for k in range(13):
        a = -1.75 + 3.5 * k / 12; d = V((math.sin(a), 0.4, math.cos(a))); tg(hp(0.1 * math.sin(a), 0.08, 0.04 + 0.1 * math.cos(a)), d, 0.5 + 0.16 * math.cos(a), 0.03, FIN, rings=5, sides=5); tg(hp(0.09 * math.sin(a), 0.07, 0.04 + 0.09 * math.cos(a)), d, 0.32 + 0.08 * math.cos(a), 0.11, WING, flat=0.2, rings=5, profile=lambda t: 0.8 + 0.5 * t - 1.25 * t ** 3)
    for s, x in SIDES:
        for dx, dy, L in ((0.1, -0.24, 0.95), (0.13, -0.14, 0.8), (0.14, -0.04, 0.6)): p = hp(dx * s, dy, -0.12); d = V((0.28 * s, -0.12, -1)).normalized(); tg(p, d, L, 0.038, HEAD, bend=V((0.1 * s, 0.1, -1)), bendk=0.4, rings=8, profile=lambda t: 1 - 0.7 * t); ring(m.bits, p + d * L * 0.4, d, 0.028, 0.045, 0.014, BONE, 'head', sides=9)
        u = bh(f'upperarm.{x}')
        for i, (ox, oz, q) in enumerate(((0.05, 0.08, 1.0), (0.19, 0.0, 1.0), (0.3, -0.12, 0.85))): m.shell(s, x, (ox, 0, oz), (0.25 * q, 0.32 * q, 0.13 * q), PLATE, 0.25 + 0.32 * i, 0.55, bone='chest'); tg(u + V(((0.22 + 0.1 * i) * s, 0, 0.12 - 0.12 * i)), (1 * s, 0, 0.35 - 0.3 * i), 0.3, 0.15, PLATE, 'chest', flat=0.35, rings=5)
        [tg(u + V((dx * s, dy, dz)), (ex * s, ey, ez), 0.5, 0.17, GLOW, 'chest', flat=0.7, rings=8, bend=V((-1 * s, 0, 0.5)), bendk=1.0) for dx, dy, dz, ex, ey, ez in ((0.3, -0.12, 0.08, 1, -0.3, 0.5), (0.3, 0.14, 0.08, 1, 0.3, 0.5))]; [tg(u + V((dx * s, dy, 0.2)), (0.4 * s, dy, 1), 0.24, 0.07, GLOW, 'chest', rings=4) for dx, dy in ((0.0, -0.12), (0.0, 0.12), (0.14, 0))]
        m.cuff(f'upperarm.{x}', 0.45, 1.0, 0.03, 0.05, CLOTH); m.cuff(f'lowerarm.{x}', 0.05, 0.98, 0.06, 0.08, METAL); c, d, r = m.on(f'lowerarm.{x}', 0.5); [tg(c + d * (0.14 * k) + V((0, 0.03, r + 0.04)), (-0.5 * s, 0.4, 1), 0.2, 0.07, PLATE, f'lowerarm.{x}', flat=0.5) for k in (-1, 0, 1)]
    f = m.front(0, CH.z + 0.05); m.ball(f + V((0, 0.03, 0)), (0.3, 0.1, 0.24), METAL, 'chest', g=0.6); [tg(f + V((0.1 * s, -0.04, 0.02)), (0.7 * s, -0.1, 1), 0.26, 0.05, PLATE, 'chest') for s in (1, -1)]
    [m.belt(0.16 + 0.12 * k, 0.1, METAL if k % 2 else PLATE, th=0.045 + 0.012 * k) for k in range(3)]
    # the coil: one long tube down from the hips, round under him and away
    k_ = HP.z / 1.05; P0 = [HP + V((0, 0.02, 0.12))] + [V((HP.x + q[0], HP.y + q[1], q[2] * k_)) for q in TL[1:]]; n = 24; P = [curve_(P0, i / (n - 1)) for i in range(n)]; P = [V((p.x, p.y, max(p.z, 0.27 * (1 - i / (n - 1)) ** 0.7 + 0.01))) if i > 7 else p for i, p in enumerate(P)]
    pipe(m, P, lambda t: float(np.interp(t, [0, 0.12, 0.3, 0.45, 0.6, 0.8, 1], [0.27, 0.3, 0.31, 0.27, 0.2, 0.11, 0.015])), LEGS, ['hips'] + [f'tail_{i}' for i in range(6)], sides=14)
    for i in range(9, 22, 2): tg(P[i] + V((0, 0, 0.12 * (1 - i / 24))), (0, 0.5, 1), 0.42 - 0.012 * i, 0.09, WING, f'tail_{min(5, i * 7 // 24 - 1)}', flat=0.2, rings=5); tg(P[i] + V((0, 0, 0.12 * (1 - i / 24))), (0, 0.4, 1), 0.52 - 0.014 * i, 0.028, FIN, f'tail_{min(5, i * 7 // 24 - 1)}', rings=4)
    for c, a, k in (('Idle', 5, 1), ('Running_A', 13, 1), ('1H_Melee_Attack_Chop', 6, 1), ('Hit_A', 8, 0.5), ('Death_A', 5, 0.5)): O.key(c, lambda t, a=a, k=k: {f'tail_{i}': ((0, 0, 1), a * (0.4 + 0.25 * i) * O.S(t, k, -0.13 * i)) for i in range(1, 6)})
    hl = m.staff(-0.3, 0.5, 0.035, LEATHER); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); c = hl(0, 0.72, 0); m.ball(c, (0.2, 0.2, 0.2), BONE, 'hand.r', g=0.7, seg=12); [tg(c + v * 0.16, v, 0.2, 0.075, BONE, 'hand.r', sides=4, rings=3) for v in [V((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))) for e, n in ((-0.9, 4), (0, 7), (0.9, 4)) for a in [6.283 * j / n + e for j in range(n)]] + [d]]
    def paint(b):
        te = b.hide(rgb(44, 34, 30), rgb(120, 96, 76), rgb(194, 172, 142), 4.0) * b.occ; bel = mix(rgb(140, 96, 50), rgb(238, 208, 144), ss(0.0, 0.6, np.mod(b.z * 9 + 1.2 * b.ax * 3, 1.0))) * b.occ; bel = mix(bel, rgb(120, 78, 40), ss(0.85, 1, np.mod(b.z * 9 + 3.6 * b.ax, 1.0)) * 0.6); gold = b.metal(rgb(70, 40, 34), rgb(190, 130, 104)); sil = b.metal(rgb(24, 20, 26), rgb(116, 104, 112)); br = b.hide(rgb(56, 34, 24), rgb(132, 86, 60), rgb(196, 146, 108), 4.0) * b.occ
        body = np.where(b.ax > 0.42, te, mix(sil, gold, bands(np.mod(b.z, 0.14), (0.07,), 0.03))); body = np.where((b.z > HD.z), te, body); bel = mix(rgb(70, 86, 110), rgb(176, 202, 216), ss(0.0, 0.6, np.mod(b.z * 9 + 3.6 * b.ax, 1.0))) * b.occ; tail = mix(br, bel, ss(0.35, 0.6, b.front) * (b.z > 0.05)); sc = b.scales(20.0, 20.0) if hasattr(b, 'scales') else 0; orange = mix(rgb(14, 70, 88), rgb(80, 190, 196), ss(0.1, 0.9, b.g)); pl = mix(gold, sil, ss(0.85, 0.6, b.g) * 0.9 * (b.z > CH.z + 0.05))
        return b.layer(body, ((LEGS, tail), (HEAD, mix(te, rgb(40, 30, 28), bands(np.mod(b.z, 0.07), (0.035,), 0.02) * 0.35)), (PLATE, pl), (METAL, mix(sil, gold, ss(0.02, 0.0, np.abs(np.mod(b.ax * 1.0 - 0.28 * (b.z - CH.z), 0.17) - 0.085) - 0.045) * 0 + (np.abs(np.mod(b.ax - 0.28 * (b.z - CH.z), 0.17) - 0.085) > 0.045) * (b.z > CH.z + 0.45))), (CLOTH, b.hide(rgb(60, 6, 10), rgb(140, 24, 26), rgb(200, 70, 56)) * b.occ), (WING, orange), (FIN, b.horn(rgb(10, 60, 66), rgb(30, 130, 126), rgb(170, 240, 220))), (BONE, b.horn(rgb(120, 60, 24), rgb(224, 136, 62), rgb(255, 206, 130))), (LEATHER, b.hide(rgb(30, 14, 10), rgb(96, 48, 34), rgb(150, 90, 66)) * b.occ), (MOUTH, rgb(20, 8, 10) * one(b)), (GLOW, mix(rgb(176, 36, 14), rgb(255, 130, 60), b.g) * b.occ * one(b)), (EYE, rgb(255, 200, 60) * one(b))))
    parts = [m.body, m.headm] + m.extra + [m.bits.build()]; N.finish(FORM, parts, paint, glow=[EYE], strength=0.5)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
