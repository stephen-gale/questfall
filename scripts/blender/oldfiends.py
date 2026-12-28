# The last of the old world's men made again to WoW's own proportions, each beside large pictures of WoW's (Steve, 2026-12-23):
#
#   drakonid        Chromatic Drakonid: a red dragon stood up on great clawed legs, grey plate over deep red, a red apron, a tail. Coat: black
#   drakonidcaster  Rage Talon Flamescale: the same folk in a caster's collar and long apron, a fire on a staff. Coat: black
#   worgen          Nightbane Worgen: a lean wolf-man, his head slung low and forward, long arms bound in ochre to huge dark claws. Blue-grey
#   worgencaster    Nightbane Shadow Weaver: brown, a collar of bones, a green light in each hand
#   anubisath       Anubisath Guardian: a tall jackal-headed man of black stone, a white and gold stole, a short skirt, sandals, a gold mace
#   lostone         Lost One: tan and stooped, a hood, bound arms, great two-toed hooves, a club
#   tuuremhunter    Tuurem Hunter: the same, near black, in violet wraps under layered violet shoulders, three skulls on his chest, a quiver
#   shocktrooper    Illidari Shocktrooper: the felguard with a blue hide and an axe of blue crystal
#   shadowsworn     Shadowsworn Drakonid: a black drakonid in white plate, a white helm, teal horns, tan-spiked shoulders
#   dreadlord       Dreadlord: tall on goat's legs, green plate edged in gold, wings hanging to the ground like a cloak
#   felguard        Felguard: broad and bare-chested, a small head sunk under a crown of black blades, long legs all in plate
#
#   python scripts/blender/oldfiends.py <KayKit Adventurers dir> <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oldhides import *
from oldhides import FORMS as _E, make, teeth, locks, backline, unpack, muscle, coated, tailbones, one_, IV, NOSE, TOOTH, shank, hooves, skirt_
from northhalls import slab
from outhalls import wings
from kinds import stand
_E.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
PLATE, STOLE, GOLDW, HOOF, PELT = 60, 61, 62, 63, 64
def horn(m, P, r, bone='head', pid=BONE, n=16, p=1.6): pipe(m, [curve_([V(q) for q in P], i / (n - 1)) for i in range(n)], lambda t: r * (1 - 0.94 * t ** p), pid, bone, sides=8)

def apron(m, y, z, L, w, pid, tip=0.35, th=0.02, bone='hips'):      # a cloth hung flat before or behind: w half its breadth, narrowing to a point
    slab(m, [(-w * 0.8, z), (-w, z - L * 0.45), (-w * tip * 1.6, z - L * 0.85), (0, z - L), (w * tip * 1.6, z - L * 0.85), (w, z - L * 0.45), (w * 0.8, z)], y - th, y + th, pid, bone)


# ---- Drakonids ----
RED = dict(hide=((40, 8, 8), (104, 24, 20), (168, 62, 44)), belly=((96, 46, 26), (180, 116, 70), (226, 176, 124)), eye=(255, 190, 60))
BLK = dict(hide=((16, 14, 18), (52, 46, 54), (104, 94, 104)), belly=((104, 46, 14), (186, 104, 44), (236, 170, 96)), eye=(255, 150, 40))
WHITE, TEAL, TAN, RUNE = 81, 82, 83, 84
def drakonid_(name, caster, sworn=False):
    TL = [(0, 0.14, 1.0), (0, 0.6, 0.8), (0, 1.1, 0.62), (0, 1.62, 0.54), (0, 2.2, 0.56)]
    m = stand('drakonid', name, bones=tailbones(TL)); m.w_ = 1.28; tg, HP, SP, CH, HD = unpack(m); HP_ = lambda q: V((q[0], q[1], q[2] * HP.z))
    def sculpt(hb):      # a dragon's face, short and broad: heavy brows, a blunt snout, a grin of teeth
        hb(0, 0.02, 0.05, 0.14, 1.0, 1.15, 0.95); hb(0, -0.13, 0.0, 0.1, 1.0, 1.35, 0.8); hb(0, -0.27, -0.03, 0.07, 1.15, 1.05, 0.8); hb(0, -0.15, -0.12, 0.072, 1.1, 1.7, 0.5); hb(0, 0.06, -0.12, 0.13, 1, 1, 1.2)
        for s in (1, -1): hb(0.072 * s, -0.12, 0.085, 0.045, 1.1, 1.5, 0.7); hb(0.065 * s, -0.19, 0.04, 0.03, 1.2, 1.1, 0.7, neg=True); hb(0.038 * s, -0.33, 0.0, 0.026); hb(0.1 * s, -0.03, -0.06, 0.065, 0.8, 1.2, 1.1)
        hb(0, -0.24, -0.082, 0.05, 2.0, 1.7, 0.24, neg=True)
    m.head((0, -0.16, 0.1), sculpt, 1.4); hp = m.hp; m.eyes(0.066, 0.047, (0.03, 0.016, 0.016), -0.45)
    for s, x in SIDES:
        horn(m, [hp(*p) for p in ((0.08 * s, 0.0, 0.13), (0.16 * s, 0.07, 0.27), (0.23 * s, 0.13, 0.42), (0.25 * s, 0.1, 0.58))], 0.08)
        for k in range(4): tg(hp(0.1 * s, 0.03, 0.09 - 0.065 * k), (0.95 * s, 0.6, 0.6 - 0.45 * k), 0.36 - 0.04 * k, 0.06, HEAD, flat=0.32, rings=5)
        for k in range(4): tg(hp(0.06 * s, -0.31 + 0.065 * k, -0.045), (0.1 * s, -0.05, -1), 0.07 + 0.035 * (k == 0), 0.018, TOOTH, sides=4, rings=3); tg(hp(0.05 * s, -0.28 + 0.065 * k, -0.108), (0.1 * s, -0.05, 1), 0.06, 0.016, TOOTH, sides=4, rings=3)
        for k, L in enumerate((0.3, 0.4)): tg(hp((0.03 + 0.045 * k) * s, -0.22 + 0.09 * k, -0.14), (0.12 * s, 0.02, -1), L, 0.03, HAIR, bend=V((0.4 * s, -0.3, 0)), bendk=0.5, rings=6)
        u = bh(f'upperarm.{x}')
        if sworn:      # one great white shell with a tan face, two spikes on it and one before; teal bands; a white guard flaring over the elbow
            for dz, dx, q, a, p_ in ((-0.06, 0.18, 0.34, 0.8, PLATE), (0.06, 0.1, 0.36, 0.5, WHITE), (0.13, 0.06, 0.29, 0.4, TAN)): m.shell(s, x, (dx, 0.0, dz), (q * 1.1, q * 1.2, 0.17), p_, a, 0.5)
            for dx, dy, dz, ex, ey, L in ((0.06, -0.14, 0.24, 0.25, -0.25, 0.42), (0.18, 0.04, 0.24, 0.6, 0.0, 0.46), (-0.02, 0.16, 0.24, 0.1, 0.4, 0.4)): tg(u + V((dx * s, dy, dz)), (ex * s, ey, 1), L, 0.105, TAN, 'chest', rings=6, bend=V((-0.4 * s, 0, 0.6)), bendk=0.5); c = u + V((dx * s, dy, dz)); ring(m.bits, c + V((0, 0, 0.05)), V((ex * s, ey, 1)).normalized(), 0.085, 0.05, 0.025, RUNE, 'chest', sides=9)
            for t in (0.62, 0.8): c, d, r = m.on(f'upperarm.{x}', t); ring(m.bits, c, d, r + 0.01, 0.08, 0.03, TEAL, f'upperarm.{x}', sides=12)
            m.cuff(f'lowerarm.{x}', -0.12, 0.62, 0.16, 0.05, WHITE, sides=9); m.cuff(f'lowerarm.{x}', 0.6, 0.98, 0.05, 0.06, PLATE, sides=9); c, d, r = m.on(f'lowerarm.{x}', 0.6); ring(m.bits, c, d, r + 0.05, 0.05, 0.03, RUNE, f'lowerarm.{x}', sides=9); c, d, r = m.on(f'lowerarm.{x}', 0.02); tg(c + V((0, 0.05, r + 0.08)), (-0.5 * s, 0.1, 1), 0.26, 0.17, WHITE, f'lowerarm.{x}', flat=0.4, rings=5)
            for t in (0.5, 0.66): c, d, r = m.on(f'upperleg.{x}', t); ring(m.bits, c, d, r + 0.012, 0.09, 0.03, TEAL, f'upperleg.{x}', sides=13)
            m.cuff(f'lowerleg.{x}', 0.12, 0.85, 0.06, 0.05, PLATE, sides=11); c, d, r = m.on(f'lowerleg.{x}', 0.4); [m.ball(c + V((0, -r - 0.06, 0)), (q, 0.03, q * 1.2), p_, f'lowerleg.{x}', g=0.8) for q, p_ in ((0.1, WHITE), (0.055, PLATE))]; tg(c + V((0, -r * 0.9, 0.12)), (0, -0.35, 1), 0.26, 0.12, WHITE, f'lowerleg.{x}', flat=0.35, rings=5)
        elif not caster:      # three grey lames over deep red, the lowest flared; the left with a horned plate standing off it
            for dz, dx, q, a in ((-0.03, 0.2, 0.31, 0.85), (0.1, 0.1, 0.33, 0.5), (0.22, -0.03, 0.31, 0.2)): m.shell(s, x, (dx, 0.0, dz - 0.05), (q * 1.05, q * 1.12, 0.12), PLATE, a, 0.6); m.shell(s, x, (dx + 0.02, 0.0, dz), (q * 0.8, q * 0.86, 0.12), CLOTH, a, 0.5)
            tg(u + V((0.0, 0.06, 0.3)), (0.35 * s, 0.35, 1), 0.62 if s > 0 else 0.36, 0.17 if s > 0 else 0.11, BONE, 'chest', flat=0.5, rings=8, bend=V((-0.3 * s, 0, 0.5)), bendk=0.5)
            m.cuff(f'lowerarm.{x}', 0.02, 0.92, 0.09, 0.05, CLOTH, sides=11)
            for t in (0.06, 0.48, 0.9): c, d, r = m.on(f'lowerarm.{x}', t); ring(m.bits, c, d, r + 0.085 - 0.03 * t, 0.075, 0.03, PLATE, f'lowerarm.{x}', sides=11)
            c, d, r = m.on(f'lowerarm.{x}', 0.12); tg(c + V((0, 0, r + 0.06)), (-0.45 * s, 0.1, 1), 0.24, 0.13, PLATE, f'lowerarm.{x}', flat=0.4, rings=5); m.cuff(f'upperarm.{x}', 0.66, 0.86, 0.035, 0.035, LEATHER)
        else:
            m.shell(s, x, (0.04, 0.0, 0.0), (0.27, 0.3, 0.13), CLOTH, 0.4, 0.5); m.shell(s, x, (0.0, 0.0, 0.05), (0.2, 0.24, 0.13), PLATE, 0.35, 0.6)
            for t0, t1, o0, o1 in ((-0.05, 0.4, 0.03, 0.06), (0.35, 0.98, 0.035, 0.15)): m.cuff(f'lowerarm.{x}', t0, t1, o0, o1, CLOTH, th=0.03, sides=14)
            c, d, r = m.on(f'lowerarm.{x}', 0.95); ring(m.bits, c, d, r + 0.135, 0.05, 0.022, PLATE, f'lowerarm.{x}', sides=14)
        m.cuff(f'upperleg.{x}', 0.66, 0.8, 0.03, 0.03, LEATHER); c, d, r = m.on(f'lowerleg.{x}', 0.05); tg(c + V((0.05 * s, -r * 0.8, 0.02)), (0.1 * s, -1, -0.5), 0.16, 0.05, CLAW, f'lowerleg.{x}')
    if sworn:      # the helm: a smooth white dome come to a point between the eyes, a cheek to each side
        m.ball(hp(0, 0.0, 0.1), (0.25, 0.27, 0.2), WHITE, 'head', g=0.8); tg(hp(0, -0.12, 0.17), (0, -1, -0.42), 0.38, 0.12, WHITE, 'head', flat=0.45, rings=6)
        for s in (1, -1): m.ball(hp(0.115 * s, -0.06, 0.02), (0.05, 0.13, 0.14), WHITE, 'head', g=0.5); tg(hp(0.115 * s, -0.11, -0.03), (0.0, -0.3, -1), 0.2, 0.06, WHITE, 'head', flat=0.4, rings=4)
    else: tg(hp(0, -0.27, 0.05), (0, -0.25, 1), 0.2, 0.045, BONE, rings=5)
    if 1: pass; m.claws(0.19, 0.05, n=4, spread=0.13); m.toeclaws(0.3, 0.085)
    if sworn:      # a white breastplate down to the waist, a fanged face let into it
        for z_, h_ in ((CH.z + 0.04, 0.22), (CH.z - 0.14, 0.18), (CH.z - 0.3, 0.14)): m.band(z_, h_, WHITE, 'chest', most=0.62)
        [m.ball((m.front(0.18 * s, CH.z + 0.04) or CH) + V((0, 0.02, 0)), (0.2, 0.08, 0.17), WHITE, 'chest', g=0.8) for s in (1, -1)]; f = (m.front(0, CH.z - 0.08) or CH) + V((0, -0.06, 0)); m.ball(f, (0.12, 0.05, 0.13), RUNE, 'chest', g=0.7); m.ball(f + V((0, -0.03, -0.05)), (0.07, 0.04, 0.04), MOUTH, 'chest', g=0)
        for s in (1, -1): m.ball(f + V((0.05 * s, -0.045, 0.045)), 0.022, WHITE, 'chest'); tg(f + V((0.05 * s, -0.05, -0.04)), (0.1 * s, -0.2, -1), 0.16, 0.024, TOOTH, 'chest', rings=4); tg(f + V((0.1 * s, -0.01, 0.06)), (0.7 * s, -0.1, 0.9), 0.2, 0.045, RUNE, 'chest', rings=5)
        ring(m.bits, HD + V((0, -0.06, -0.14)), V((0, -0.35, 1)), 0.2, 0.09, 0.035, RUNE, 'chest', sides=16)
    elif not caster:      # a breastplate over the top of the belly, chased edges
        m.band(CH.z - 0.02, 0.14, PLATE, 'chest', most=0.62); [m.ball((m.front(0.18 * s, CH.z + 0.02) or CH) + V((0, 0.02, 0)), (0.2, 0.06, 0.16), PLATE, 'chest', g=0.7) for s in (1, -1)]; f = m.front(0, CH.z - 0.02) or CH; tg(f + V((0, -0.05, 0.08)), (0, -0.1, -1), 0.3, 0.12, PLATE, 'chest', flat=0.4, rings=5)
    else: K.lathe(m.bits, HD + V((0, 0.02, -0.2)), V((0, -0.42, 1)), [(0, 0.36), (0.1, 0.33), (0.2, 0.36), (0.2, 0.31), (0.08, 0.27)], CLOTH, 'chest', sides=18); cord(m, [(m.front(0.0, z) or CH) + V((0, -0.03, 0)) for z in (CH.z + 0.08, CH.z - 0.06, SP.z + 0.1)], 0.045, PLATE, 'chest')
    m.belt(0.08, 0.15, CLOTH, th=0.05); m.belt(0.15, 0.03, LEATHER, th=0.062); f = m.front(0, HP.z + 0.08) or HP; w = 0.17 if not caster else 0.22
    N.panel(m.bits, [V((0, f.y - 0.07 - 0.05 * t, HP.z + 0.12 - (HP.z - 0.12) * t)) for t in np.linspace(0, 1, 8)], w, 0.025, CLOTH, 'hips', taper=0.1); N.panel(m.bits, [V((0, HP.y + 0.32 + 0.06 * t, HP.z + 0.08 - 0.5 * t)) for t in np.linspace(0, 1, 6)], 0.18, 0.025, CLOTH, 'hips', taper=0.2); m.ball(f + V((0, -0.09, 0.0)), (0.09, 0.03, 0.07), PLATE, 'hips', g=0.9)
    P = [curve_([HP + V((0, 0.0, 0.04))] + [HP_(q) for q in TL], i / 19) for i in range(20)]; pipe(m, P, lambda t: 0.27 * (1 - t) ** 0.8 + 0.012, LEGS, ['hips'] + [f'tail_{i}' for i in range(4)], sides=12)
    for i in range(3, 19): tg(P[i] + V((0, 0, 0.24 * (1 - i / 19) ** 0.8)), (0, 0.8, 1), 0.18 * (1 - 0.5 * i / 19), 0.055, BONE, f'tail_{min(3, i * 5 // 20)}', sides=4, rings=3)
    for k in range(4): p = K.hit(m.btree, V((0, 4, CH.z + 0.2 - 0.2 * k)), V((0, -1, 0)))[0]; p and tg(p, (0, 1, 0.8), 0.24, 0.07, BONE, 'chest' if k < 2 else 'spine', sides=4, rings=3)
    for c, a, k in (('Idle', 5, 1), ('2H_Melee_Idle', 5, 1), ('Running_A', 12, 1), ('2H_Melee_Attack_Chop', 8, 1), ('Spellcast_Shoot', 6, 1), ('Hit_A', 8, 0.5), ('Death_A', 5, 0.5)): O.key(c, lambda t, a=a, k=k: {f'tail_{i}': ((0, 0, 1), a * (0.5 + 0.25 * i) * O.S(t, k, -0.12 * i)) for i in range(4)})
    hl = m.staff(-0.6, 0.6, 0.036, LEATHER); d = hl(0, 1, 0) - hl(0, 0, 0)
    if caster: ring(m.bits, hl(0, 0.6, 0), d, 0.03, 0.1, 0.03, PLATE, 'hand.r', sides=8); m.ball(hl(0, 0.78, 0), (0.13, 0.13, 0.13), GLOW, 'hand.r', g=0.7); [tg(hl(0.02 * math.cos(a), 0.6, 0.02 * math.sin(a)), hl(math.cos(a), 0.9, math.sin(a)) - hl(0, 0, 0), 0.36, 0.05, BONE, 'hand.r', bend=d, bendk=1.4, rings=6) for a in (0.3, 1.87, 3.44, 5.0)]
    elif sworn: m.blade(hl, [(-0.03, 0.05, 0.55), (-0.14, 0.12, 0.72), (-0.05, 0.22, 0.95), (0.0, 0.2, 1.2), (0.1, 0.16, 1.45)], GLOW, th=0.03); m.blade(hl, [(-0.05, 0.05, 0.5), (-0.09, 0.09, 0.62), (-0.04, 0.1, 0.8)], RUNE, th=0.05)
    else: ring(m.bits, hl(0, 0.6, 0), d, 0.03, 0.08, 0.05, PLATE, 'hand.r', sides=8); m.blade(hl, [(-0.05, 0.05, 0.6), (-0.08, 0.1, 0.8), (-0.07, 0.17, 1.05), (0.0, 0.24, 1.3), (0.2, 0.27, 1.52)], METAL, th=0.024)
    def paint(b, C):
        sk = C3(b, C['hide'], 5.0) * (0.85 + 0.3 * b.noise(7.0, 2, 6)); be = C3(b, C['belly']); saw = np.mod(b.z * 8 - 1.4 * b.ax, 1); be = mix(be, rgb(*C['belly'][0]) * b.occ, ss(0.25, 0.0, saw) * 0.7); body = mix(sk, be, ss(0.34, 0.27, b.ax) * ss(0.0, 0.25, b.front) * ss(CH.z + 0.25, CH.z + 0.1, b.z))
        HC = m.HC; hd = mix(sk * 1.05, be, ss(HC.z - 0.06, HC.z - 0.16, b.z) * 0.8); hd = mix(hd, rgb(*C['hide'][0]) * 0.6, np.exp(-(((b.ax - 0.092) / 0.05) ** 2 + ((b.z - HC.z - 0.06) / 0.04) ** 2)) * (b.front > 0) * 0.8); gr = MT(b, (58, 60, 70), (214, 216, 226)); gr = mix(gr, rgb(30, 28, 36), ss(0.62, 0.72, np.sin(b.noise(2.6, 2, 4) * 34)) * 0.45)
        cl = C3(b, ((52, 8, 10), (128, 28, 26), (186, 70, 58)), 3.0) * (0.92 + 0.08 * np.sin(b.x * 60))
        if sworn:
            wh = C3(b, ((104, 100, 112), (206, 204, 212), (255, 255, 252)), 3.0); ed_ = ss(0.7, 0.95, b.g); st = C3(b, ((44, 44, 60), (108, 110, 136), (190, 194, 214)), 3.0); gr = mix(st, rgb(238, 240, 250), 0.5 * ed_); cl = C3(b, ((36, 34, 42), (92, 90, 102), (150, 150, 160)), 3.0) * (0.85 + 0.15 * np.sin(b.x * 60)); teal = C3(b, ((6, 58, 56), (24, 138, 124), (104, 214, 190)), 3.0); rib = 0.75 + 0.25 * np.sin(b.g * 50)
            body = mix(body, C3(b, ((16, 20, 22), (52, 62, 62), (104, 120, 114)), 5.0), ss(0.2, 0.3, b.ax)); hd = mix(hd, C3(b, ((14, 16, 20), (46, 50, 58), (100, 108, 112)), 5.0), 0.9)
        return b.layer(body, ((LEGS, mix(sk, rgb(*C['hide'][0]) * 1.3 * b.occ, 0.45)), (HEAD, hd), (BONE, mix(b.horn(rgb(24, 20, 24), rgb(78, 68, 72), rgb(176, 162, 156)), rgb(24, 20, 24), ss(0.3, 0.8, np.sin(b.g * 44)) * 0.25)), (HAIR, C3(b, ((20, 14, 18), (60, 46, 50), (110, 92, 90)))), (PLATE, gr), (CLOTH, cl), (LEATHER, C3(b, ((60, 30, 12), (140, 84, 40), (206, 146, 84)))), (METAL, MT(b, (90, 88, 98), (240, 238, 236))), (TOOTH, IV(b)), (CLAW, b.horn(rgb(60, 48, 46), rgb(190, 172, 152), rgb(248, 240, 224))), *(((BONE, teal * rib), (WHITE, mix(wh, rgb(96, 84, 110), 0.5 * ss(0.25, 0.0, b.g))), (TEAL, teal), (TAN, b.horn(rgb(120, 84, 48), rgb(204, 172, 120), rgb(250, 236, 200))), (RUNE, C3(b, ((92, 34, 10), (190, 92, 30), (244, 168, 84)), 3.0)), (MOUTH, one_(b, 40, 10, 10))) if sworn else ()), (GLOW, mix(rgb(120, 60, 220), rgb(250, 240, 255), b.g) if sworn else mix(rgb(255, 120, 20), rgb(255, 232, 140), b.g)), (EYE, one_(b, *C['eye']))))
    coated(m, paint, {'base': dict(BLK, belly=BLK['hide'], eye=(255, 230, 90))} if sworn else {'base': RED, 'black': BLK}, 'base', glow=[EYE] + ([GLOW] if caster or sworn else []), strength=0.55)
@form
def drakonid(): drakonid_('Drakonid', False)
@form
def shadowsworn(): drakonid_('Shadowsworn', False, True)
@form
def drakonidcaster(): drakonid_('Drakonidcaster', True)


# ---- Worgen ----
WG = dict(leg=2.6, spine=1.12, sh=0.42, arm=2.15, w=1.06, ak=0.86, lk=0.74, hk=1.6, fk=1.5, waist=0.66, wide=1.6, digi=1.3, hump=1.1, fingers=4, toes=4, bend={'spine': 14, 'chest': 32, 'head': -34})
def worgen_(name, C, caster):
    m = make(name, WG); m.digi_ = WG['digi']; tg, HP, SP, CH, HD = unpack(m); k = 1.36
    def sculpt(hb):      # a wolf's, short and heavy in the jaw: a broad brow, wide cheeks, the muzzle square
        hb(0, 0.05, 0.05, 0.14, 1.05, 1.1, 0.95); hb(0, -0.09, 0.0, 0.09, 1.05, 1.2, 0.9); hb(0, -0.2, -0.02, 0.066, 1.05, 1.25, 0.85); hb(0, -0.27, -0.015, 0.05, 1.15, 0.9, 0.85); hb(0, -0.15, -0.125, 0.064, 1.1, 1.6, 0.55); hb(0, 0.03, -0.1, 0.11, 1.1, 1, 1)
        for s in (1, -1): hb(0.06 * s, -0.09, 0.08, 0.04, 1.4, 1, 0.65, rot=rot((0, 1, 0), 0.3 * s)); hb(0.062 * s, -0.14, 0.04, 0.024, 1.1, 0.9, 0.8, neg=True); hb(0.11 * s, 0.0, -0.04, 0.07, 0.9, 1.1, 1.1)
        hb(0, -0.23, -0.075, 0.055, 1.4, 1.5, 0.35, neg=True, stiff=4)
    m.head((0, -0.36, -0.06), sculpt, k, ratio=0.2, smooth=2); hp = m.hp; m.eyes(0.06, 0.042, (0.022, 0.011, 0.012), -0.45); m.ball(hp(0, -0.318, 0.004), tuple(q * k for q in (0.034, 0.026, 0.024)), NOSE, 'head', g=0.7); m.ball(hp(0, -0.17, -0.075), tuple(q * k for q in (0.056, 0.095, 0.02)), MOUTH, 'head', g=0)
    teeth(m, 0.06, -0.275, -0.048, 8, 0.045, 0.02, False, 0.9); teeth(m, 0.056, -0.26, -0.112, 7, 0.045, 0.02, True, 0.9); [tg(hp(0.05 * s, -0.26, -0.105), (0.25 * s, -0.25, 1), 0.13 * k, 0.026 * k, TOOTH, rings=5) for s in (1, -1)]
    for s, x in SIDES:
        tg(hp(0.09 * s, 0.06, 0.12), (0.5 * s, 0.45, 0.8), 0.23 * k, 0.075 * k, HEAD, flat=0.4, rings=7, sides=8, profile=lambda t: 0.85 + 0.45 * t - 1.25 * t ** 2.3)
        [tg(hp(0.12 * s, -0.02 + 0.05 * i, -0.02 - 0.06 * i), (0.7 * s, 0.5, -0.7), 0.17 * k, 0.07 * k, FUR, part=m.hair, flat=0.5, rings=5) for i in range(3)]
        m.cuff(f'lowerarm.{x}', 0.02, 0.66, 0.035, 0.035, CLOTH, th=0.03, sides=14)
        for i, t in enumerate((0.04, 0.19, 0.34, 0.49, 0.63)): c, d, r = m.on(f'lowerarm.{x}', t); ring(m.bits, c, (d + V((0.16 * (-1) ** i, 0.12, 0.06))).normalized(), r + 0.04, 0.085, 0.028, CLOTH, f'lowerarm.{x}', sides=13, bulge=0.012)
        c, d, r = m.on(f'lowerarm.{x}', 0.02); tg(c + V((0, 0.02, r * 0.6)), (-0.1 * s, 0.35, 1), 0.36, 0.075, TOOTH, f'lowerarm.{x}', rings=6); locks(m, f'upperarm.{x}', (0.35, 0.7), 0.2, 0.11, n=8, out=0.25, down=0.97)
        for i, t in enumerate((0.42, 0.56, 0.7)): c, d = shank(m, x, t)[:2]; r = shank(m, x, t)[2]; ring(m.bits, c, (d + V((0.14 * (-1) ** i, 0.1, 0.05))).normalized(), r - 0.012, 0.085, 0.026, CLOTH, f'lowerleg.{x}', sides=13, bulge=0.012)
        locks(m, f'upperleg.{x}', (0.8,), 0.18, 0.1, n=8, out=0.3, down=0.95); locks(m, f'lowerleg.{x}', (0.85,), 0.18, 0.1, n=8, out=0.4, down=0.9)
    m.claws(0.62, 0.06, n=4, spread=0.17, droop=0.8); m.toeclaws(0.2, 0.06, 4)
    # the mane: a stiff crest from the brow over the hump, shag at its sides
    for i in range(5): [tg(hp(0.035 * j, -0.06 + 0.06 * i, 0.17 - 0.012 * abs(j)), (0.25 * j, 0.55 + 0.15 * i, 0.75), (0.2 + 0.02 * i) * k, 0.045 * k, HAIR, part=m.hair, flat=0.5, rings=5) for j in (-1, 0, 1)]
    for i, (p, d) in enumerate(backline(m, 9, 0.0, 0.95)): [tg(p + V((0.08 * j, 0, -0.03)), d + V((0.3 * j, 0.5, 0.0)), 0.3 - 0.015 * i, 0.09, HAIR, 'chest' if i < 6 else 'spine', part=m.hair, flat=0.5, rings=5) for j in (-1, 0, 1)]
    for z, L in ((CH.z - 0.14, 0.24),): [tg(p - q * 0.03, q * 0.3 + V((0, 0, -1)), L, 0.13, FUR, 'chest', part=m.hair, flat=0.4, rings=4) for i in range(14) for p, q in (m.at(math.tau * i / 14, z),) if p is not None and abs(p.x) < 0.42]
    # an ochre loincloth on three turns of cloth
    [m.belt(dz, 0.075, CLOTH, th=0.04 - 0.004 * i) for i, dz in enumerate((-0.02, 0.05, 0.12))]
    f = m.front(0, HP.z + 0.05) or HP
    apron(m, f.y - 0.07, HP.z + 0.1, 0.85, 0.17, CLOTH); apron(m, HP.y + 0.27, HP.z + 0.1, 0.8, 0.17, CLOTH)
    if caster:
        pts = [m.at(a, HD.z - 0.2 - 0.18 * math.cos(a)) for a in np.linspace(-1.0, 1.0, 9)]; pts = [p + q * 0.05 for p, q in pts if p is not None and abs(p.x) < 0.4]; cord(m, pts, 0.022, LEATHER, 'chest'); [tg(p, (0.15 * p.x, -0.35, -1), 0.2 + 0.05 * (i % 2), 0.045, TOOTH, 'chest', rings=5) for i, p in enumerate(pts)]
        for s, x in SIDES: h = bt(f'hand.{x}'); m.ball(h + V((0.1 * s, -0.05, -0.12)), 0.1, GLOW, f'hand.{x}', g=0.8)
    def paint(b):
        fr = HR3(b, C['fur']); lt = HR3(b, C['light']); dk = HR3(b, ((10, 10, 14), (34, 32, 42), (76, 72, 86))); hx = bh('hand.l').x
        f = mix(fr, lt, ss(0.24, 0.1, b.ax) * ss(0.2, 0.7, b.front) * (b.z < HD.z) * 0.5); f = muscle(b, m, f, rgb(*C['fur'][0]), 0.4); f = mix(f, dk, ss(hx - 0.3, hx - 0.05, b.ax)); HC = m.HC
        hd = mix(fr, lt, np.clip(ss(HC.y - 0.1 * k, HC.y - 0.2 * k, b.y) * 0.5 + ss(0.0, -0.1, b.z - HC.z) * 0.5, 0, 1)); hd = mix(hd, dk, np.exp(-(((b.ax - 0.062 * k) / 0.05) ** 2 + ((b.z - HC.z - 0.045 * k) / 0.035) ** 2)) * (b.front > 0) * 0.9); hd = mix(hd, dk, ss(HC.y - 0.24 * k, HC.y - 0.3 * k, b.y) * 0.6)
        yl = C3(b, ((96, 58, 8), (190, 132, 34), (238, 194, 90)), 3.5) * (0.92 + 0.1 * np.sin(b.z * 60 + b.x * 12)); bl = mix(yl, rgb(104, 60, 14) * b.occ, ss(0.012, 0.004, np.abs(np.abs(b.x) - 0.055 - 0.05 * np.sin(b.z * 12))) * (b.z < HP.z) * (b.z > HP.z - 0.6) * (b.ax < 0.2) * 0.8)
        return b.layer(f, ((LEGS, mix(fr, dk, ss(0.5, 0.2, b.z))), (HEAD, hd), (FUR, mix(fr, lt, ss(0.6, 1, b.g) * 0.3)), (HAIR, mix(HR3(b, C['mane']), rgb(*C['light'][1]), ss(0.8, 1, b.g) * 0.3)), (CLOTH, bl), (LEATHER, C3(b, ((40, 24, 14), (94, 60, 36), (150, 104, 66)))), (TOOTH, IV(b)), (CLAW, b.horn(rgb(26, 22, 26), rgb(118, 104, 92), rgb(236, 222, 196))), (NOSE, one_(b, 16, 14, 18)), (MOUTH, one_(b, 120, 22, 24)), (GLOW, mix(rgb(40, 150, 30), rgb(170, 255, 110), b.g)), (EYE, one_(b, 255, 40, 24))))
    m.paint(FORM, paint, glow=[EYE] + ([GLOW] if caster else []), strength=0.6)
@form
def worgen(): worgen_('Worgen', dict(fur=((20, 24, 40), (62, 72, 100), (120, 132, 164)), light=((70, 76, 98), (140, 148, 172), (200, 206, 222)), mane=((60, 64, 82), (138, 144, 164), (206, 210, 222))), False)
@form
def worgencaster(): worgen_('Worgencaster', dict(fur=((40, 24, 16), (98, 66, 46), (156, 118, 88)), light=((78, 54, 38), (150, 114, 84), (204, 172, 138)), mane=((34, 22, 18), (92, 70, 58), (156, 132, 116))), True)


# ---- The Anubisath ----
@form
def anubisath():
    m = make('Anubisath', dict(leg=2.6, spine=1.15, sh=0.4, arm=1.55, w=1.08, ak=1.0, lk=0.74, hk=1.25, fk=1.15, waist=0.78, wide=1.45, fingers=4, toes=0, bend={'spine': 2, 'chest': 6, 'head': -4})); tg, HP, SP, CH, HD = unpack(m); k = 1.18
    def sculpt(hb):      # a jackal's: a narrow skull and a long, fine, downward muzzle
        hb(0, 0.03, 0.06, 0.12, 0.95, 1.1, 0.95); hb(0, -0.1, 0.01, 0.08, 0.95, 1.2, 0.9); hb(0, -0.21, -0.045, 0.052, 0.95, 1.5, 0.85, rot=rot((1, 0, 0), 0.3)); hb(0, -0.3, -0.085, 0.036, 1.0, 1.2, 0.9); hb(0, -0.18, -0.105, 0.036, 1.0, 2.2, 0.6, rot=rot((1, 0, 0), 0.3)); hb(0, 0.05, -0.1, 0.1, 0.95, 1, 1.4)
        for s in (1, -1): hb(0.05 * s, -0.09, 0.075, 0.034, 1.2, 1.2, 0.6)
    m.head((0, -0.1, 0.2), sculpt, k, ratio=0.22, smooth=2); hp = m.hp; m.eyes(0.055, 0.035, (0.026, 0.01, 0.01), -0.4)
    for s, x in SIDES:
        tg(hp(0.07 * s, 0.03, 0.14), (0.16 * s, 0.05, 1), 0.46 * k, 0.06 * k, HEAD, flat=0.5, rings=8, sides=8, profile=lambda t: 0.75 + 0.75 * t - 1.45 * t ** 2.2)
        # the headcloth's lappets, then the stole: white, gold-worked at its inner edge, over each shoulder and down before and behind
        o = lambda a_, z, d=0.035: (lambda q: (q[0] + q[1] * d) if q[0] is not None else None)(m.at(a_, z))
        for a0, back in ((0.62, False), (2.5, True)):
            pts = [HD + V((0.21 * s, 0.06, 0.12)), HD + V((0.24 * s, (-0.12 if not back else 0.2), 0.06))] + [q for q in (o(a0 * s, z, 0.05) for z in np.linspace(CH.z + 0.1, HP.z + 0.32, 6)) if q is not None]; pts = pts[:2] + [V((min(0.27, max(0.2, abs(q.x))) * s, q.y - (0.03 if not back else -0.03), q.z)) for q in pts[2:]]
            N.panel(m.bits, pts, 0.125, 0.05, STOLE, 'chest', taper=0.0); q2 = [p + V((-0.115 * s, -0.012 if not back else 0.022, 0)) for p in pts]; N.panel(m.bits, q2, 0.034, 0.055, GOLDW, 'chest', taper=0.0)
        c, d, r = m.on(f'upperarm.{x}', 0.72); ring(m.bits, c, d, r + 0.03, 0.1, 0.03, GOLDW, f'upperarm.{x}', sides=15); ring(m.bits, c, d, r + 0.036, 0.05, 0.03, TEAL, f'upperarm.{x}', sides=15); c, d, r = m.on(f'lowerarm.{x}', 0.9); ring(m.bits, c, d, r + 0.03, 0.11, 0.03, GOLDW, f'lowerarm.{x}', sides=15); ring(m.bits, c, d, r + 0.036, 0.05, 0.03, TEAL, f'lowerarm.{x}', sides=15)
        # gold bands crossed down the shins, a wide one under the knee
        for i, t in enumerate((0.02, 0.2, 0.34, 0.5, 0.64, 0.8)): c, d, r = m.on(f'lowerleg.{x}', t); ring(m.bits, c, (d + V((0.0, 0, 0)) + (V((0.32 * (-1) ** i, 0.1, 0)) if i else V((0, 0, 0)))).normalized(), r + (0.045 if i == 0 else 0.02), 0.13 if i == 0 else 0.05, 0.03, GOLDW, f'lowerleg.{x}', sides=14)
        f = bh(f'foot.{x}'); slab_ = [(-0.13, 0.0), (0.13, 0.0), (0.13, 0.05), (-0.13, 0.05)]; m.ball(V((f.x, f.y - 0.1, 0.02)), (0.16, 0.29, 0.03), GOLDW, f'foot.{x}', g=0.3); [ring(m.bits, V((f.x, f.y - 0.02 - 0.12 * i, 0.09 - 0.012 * i)), V((0, 1, 0.35 - 0.2 * i)), 0.13 - 0.008 * i, 0.05, 0.02, GOLDW, f'foot.{x}', sides=12) for i in range(3)]
    m.ball(hp(0, 0.1, 0.02), tuple(q * k for q in (0.125, 0.11, 0.17)), STOLE, 'head', g=0.5); m.ball(hp(0, 0.13, -0.14), tuple(q * k for q in (0.17, 0.1, 0.14)), STOLE, 'head', g=0.5)
    # a gold collar with a green stone, a green belt, a short white skirt, a gold and green apron
    f = m.front(0, CH.z + 0.08) or CH; m.ball(f + V((0, 0.0, 0.03)), (0.2, 0.05, 0.11), GOLDW, 'chest', g=0.8); m.ball(f + V((0, -0.045, 0.02)), (0.07, 0.03, 0.045), GLOW, 'chest', g=0.8)
    skirt_(m, 0.47, 0.16, 0.36, z1=HP.z - 0.42, pid=STOLE, wave=0.05, folds=9); m.belt(0.13, 0.17, TEAL, th=0.05); [m.belt(dz, 0.035, GOLDW, th=0.06) for dz in (0.05, 0.21)]
    fb = m.front(0, HP.z + 0.1) or HP; apron(m, fb.y - 0.27, HP.z + 0.08, 0.68, 0.17, GOLDW, 0.5); apron(m, fb.y - 0.305, HP.z + 0.08, 0.58, 0.115, TEAL, 0.5)
    hl = m.staff(-0.3, 0.5, 0.035, GOLDW); m.ball(hl(0, 0.58, 0), (0.17, 0.17, 0.2), METAL, 'hand.r', g=0.8, seg=8, rings=6); [tg(hl(0.1 * math.cos(a), 0.58, 0.1 * math.sin(a)), hl(math.cos(a), 0.0, math.sin(a)) - hl(0, 0, 0), 0.16, 0.09, METAL, 'hand.r', sides=4, rings=3) for a in np.linspace(0, 6.28, 6)[:-1]]
    def paint(b):
        bk = C3(b, ((6, 8, 14), (24, 27, 38), (70, 76, 94)), 4.0); bk = muscle(b, m, bk, rgb(6, 7, 12), 0.5); u = bh('upperarm.l'); ln = ss(0.05, 0.015, np.abs(np.sin(np.arctan2(b.z - u.z, b.y - u.y) * 2 + np.sin(b.ax * 11) * 0.8)))
        bk = mix(bk, rgb(120, 140, 150) * b.occ, ln * (b.ax > 0.45) * (b.pid == 1)[..., None] * 0.6); wh = C3(b, ((128, 122, 134), (214, 208, 206), (252, 248, 240)), 3.0) * (0.88 + 0.14 * np.sin(b.x * 70)); gd = MT(b, (112, 66, 14), (246, 200, 96)); gd = mix(gd, rgb(96, 50, 10), ss(0.5, 0.75, np.sin(b.z * 60) * np.sin(b.x * 60 + b.y * 40)) * 0.6); gn = C3(b, ((14, 40, 26), (50, 104, 66), (132, 168, 104)))
        lg = mix(bk, C3(b, ((50, 44, 40), (120, 108, 92), (182, 168, 146))), ss(bt('upperleg.l').z + 0.12, bt('upperleg.l').z, b.z)); hd = mix(bk, rgb(110, 124, 140) * b.occ, ss(0.012, 0.004, np.abs(b.ax - 0.035 - 0.25 * np.maximum(0, b.z - m.HC.z))) * (b.front > 0) * 0.7)
        return b.layer(bk, ((LEGS, lg), (HEAD, hd), (STOLE, wh), (GOLDW, gd), (METAL, MT(b, (130, 90, 30), (252, 226, 140))), (TEAL, gn), (GLOW, mix(rgb(10, 130, 90), rgb(130, 255, 200), b.g)), (EYE, one_(b, 70, 255, 170))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.45)


# ---- The Lost Ones ----
@form
def lostone(hunter=False):      # (hunter: see tuuremhunter)
    m = make('Tuuremhunter' if hunter else 'Lostone', dict(leg=2.35, spine=1.12, sh=0.36, arm=1.72, w=0.98, ak=0.9, lk=0.88, hk=1.35, fk=1.0, waist=0.95, toes=0, fingers=3, wide=1.5, digi=0.8, hump=0.85, belly=0.8, bend={'spine': 6, 'chest': 18, 'head': -20})); tg, HP, SP, CH, HD = unpack(m); k = 1.3
    def sculpt(hb):      # a draenei's face gone slack: a long heavy face, a flat nose, the mouth hanging
        hb(0, 0.03, 0.06, 0.13, 0.95, 1.1, 1.05); hb(0, -0.07, -0.05, 0.1, 0.95, 1.05, 1.2); hb(0, -0.1, -0.16, 0.07, 1.0, 1.0, 0.8); hb(0, -0.12, 0.055, 0.045, 1.9, 0.85, 0.6); hb(0, -0.16, -0.02, 0.034, 0.95, 0.9, 1.7)
        for s in (1, -1): hb(0.05 * s, -0.155, 0.018, 0.028, 1.15, 0.85, 0.7, neg=True); hb(0.08 * s, -0.08, -0.03, 0.045)
        hb(0, -0.18, -0.11, 0.042, 1.3, 1.1, 0.7, neg=True, stiff=4)
    m.head((0, -0.24, 0.02), sculpt, k, ratio=0.22, smooth=2); hp = m.hp; m.eyes(0.052, 0.018, (0.022, 0.011, 0.011), -0.15); m.ball(hp(0, -0.135, -0.11), tuple(q * k for q in (0.048, 0.04, 0.028)), MOUTH, 'head', g=0); teeth(m, 0.045, -0.168, -0.128, 5, 0.024, 0.018, True, 0.6)
    # the hood drawn up round the face and lying on the shoulders; feelers either side of the mouth
    vs, gs, fs = [], [], []
    for r_ in (1.0, 0.9):
        for i, (z, r) in enumerate(((-0.17, 0.17), (-0.1, 0.178), (0.0, 0.178), (0.1, 0.165), (0.17, 0.125), (0.215, 0.05))):
            for j in range(15): a = 0.55 * (1 - 0.35 * max(0, i - 3)) + (math.tau - 2 * 0.55 * (1 - 0.35 * max(0, i - 3))) * j / 14; vs.append(hp(math.sin(a) * r * r_, 0.02 - math.cos(a) * r * r_ * 1.12, z * (1 if r_ == 1 else 0.96))); gs.append(0.5 + 0.5 * (j in (0, 14)))
    q = 15 * 6
    for i in range(5):
        for j in range(14): a, b_ = i * 15 + j, (i + 1) * 15 + j; fs += [(a, a + 1, b_ + 1, b_), (q + a, q + b_, q + b_ + 1, q + a + 1)]
        for j in (0, 14): a, b_ = i * 15 + j, (i + 1) * 15 + j; fs.append((a, b_, q + b_, q + a))
    for j in range(14): fs += [(j + 1, j, q + j, q + j + 1), (75 + j, 76 + j, q + 76 + j, q + 75 + j)]
    m.bits.add(vs, fs, CLOTH, gs, 'head'); K.lathe(m.bits, HD + V((0, -0.05, -0.1)), V((0, -0.45, 1)), [(0, 0.47), (0.04, 0.44), (0.14, 0.33), (0.24, 0.25), (0.24, 0.2)], CLOTH, 'chest', sides=20)
    for s, x in SIDES:
        [tg(hp((0.06 + 0.022 * i) * s, -0.15 + 0.03 * i, -0.1 - 0.01 * i), (0.25 * s, -0.2, -1), (0.2 - 0.03 * i) * k, 0.026 * k, HEAD, rings=6, bend=V((0.3 * s, -0.5, 0)), bendk=0.6) for i in range(3)]
        for i, t in enumerate((0.45, 0.62, 0.8)): c, d, r = m.on(f'upperarm.{x}', t); ring(m.bits, c, (d + V((0.14 * (-1) ** i, 0.12, 0.05))).normalized(), r + 0.02, 0.1, 0.025, LEATHER, f'upperarm.{x}', sides=13, bulge=0.012)
        for i, t in enumerate((0.05, 0.22, 0.4, 0.58)): c, d, r = m.on(f'lowerarm.{x}', t); ring(m.bits, c, (d + V((0.14 * (-1) ** i, 0.12, 0.05))).normalized(), r + 0.02, 0.1, 0.025, LEATHER, f'lowerarm.{x}', sides=13, bulge=0.012)
        f = bh(f'foot.{x}'); K.lathe(m.bits, V((f.x, f.y - 0.05, 0.02)), V((0, 0.1, 1)), [(0, 0.21), (0.1, 0.2), (0.24, 0.13), (0.24, 0.05)], LEGS, f'foot.{x}', sides=14); [tg(V((f.x + 0.09 * j, f.y - 0.12, 0.12)), (0.32 * j, -1, -0.28), 0.3, 0.125, HOOF, f'toes.{x}', rings=6, sides=8, flat=0.85, profile=lambda t: 1.0 - 0.75 * t ** 1.5) for j in (-1, 1)]
    m.belt(0.06, 0.1, CORD, th=0.045); apron(m, HP.y + 0.3, HP.z + 0.06, 0.5, 0.2, CORD); [tg(p + q * 0.03, q * 0.2 + V((0, 0, -1)), 0.32, 0.2, CORD, f'upperleg.{"l" if a > 0 else "r"}', flat=0.2, rings=5, sides=8, profile=lambda t: 1.0 - 0.7 * t ** 2.5) for a in (0.9, 1.5, 2.2, -0.9, -1.5, -2.2) for p, q in (m.at(a, HP.z + 0.08, m.wtree),) if p is not None]; fb = m.front(0, HP.z + 0.05) or HP; apron(m, fb.y - 0.19, HP.z + 0.05, 0.6, 0.17, CORD); m.ball(fb + V((-0.26, 0.05, -0.06)), (0.11, 0.08, 0.12), LEATHER, 'hips', g=0.5)
    if hunter:      # violet wraps to the elbow, lapped violet shoulders with a horn curving off the left, three skulls on a cord, a quiver, a dark blade behind
        for s, x in SIDES:
            for dz, dx, q, a in ((-0.04, 0.15, 0.2, 0.9), (0.05, 0.08, 0.215, 0.6), (0.11, 0.01, 0.2, 0.3)): m.shell(s, x, (dx, 0.0, dz), (q, q * 1.1, 0.1), CORD, a, 0.6); m.shell(s, x, (dx + 0.01, 0.0, dz + 0.015), (q * 0.82, q * 0.9, 0.1), LEATHER, a, 0.5)
            m.cuff(f'lowerleg.{x}', 0.1, 0.6, 0.03, 0.03, LEATHER, sides=12); c, d, r = m.on(f'lowerleg.{x}', 0.15); tg(c + V((0, -r, 0)), (0, -0.4, 1), 0.2, 0.08, LEATHER, f'lowerleg.{x}', flat=0.4, rings=4)
        u = bh('upperarm.l'); tg(u + V((0.02, 0.05, 0.2)), (0.7, 0.2, 0.9), 0.62, 0.075, BONE, 'chest', rings=9, bend=V((1, 0, -0.15)), bendk=1.0)
        f = m.front(0, HD.z - 0.52) or CH
        for x_, r_ in ((0, 0.135), (0.21, 0.085), (-0.21, 0.085)):
            c = (m.front(x_, HD.z - 0.52 + 0.05 * (x_ != 0)) or f) + V((0, -0.05, 0)); m.ball(c, (r_, r_ * 0.8, r_), PELT, 'chest', g=0.8); m.ball(c + V((0, -0.02, -r_ * 0.95)), (r_ * 0.62, r_ * 0.55, r_ * 0.5), PELT, 'chest', g=0.6); [m.ball(c + V((r_ * 0.4 * q, -r_ * 0.68, -r_ * 0.05)), (r_ * 0.27, r_ * 0.2, r_ * 0.26), MOUTH, 'chest', g=0) for q in (-1, 1)]; m.ball(c + V((0, -r_ * 0.78, -r_ * 0.42)), (r_ * 0.11, r_ * 0.12, r_ * 0.16), MOUTH, 'chest', g=0)
        cord(m, [HD + V((-0.24, -0.1, -0.08)), (m.front(-0.2, HD.z - 0.3) or CH) + V((0, -0.03, 0)), f + V((0, -0.04, 0.05)), (m.front(0.2, HD.z - 0.3) or CH) + V((0, -0.03, 0)), HD + V((0.24, -0.1, -0.08))], 0.016, HAIR, 'chest')
        qa, qb = CH + V((0.12, 0.42, -0.35)), CH + V((-0.26, 0.34, 0.4)); qd = (qb - qa).normalized(); K.lathe(m.bits, qa, qd, [(0, 0.0), (0, 0.085), ((qb - qa).length, 0.11), ((qb - qa).length, 0.09)], CLOTH, 'chest', sides=10); [ring(m.bits, qa.lerp(qb, t), qd, 0.09, 0.05, 0.02, LEATHER, 'chest', sides=10) for t in (0.2, 0.9)]
        for i in range(5): o_ = V((0.045 * math.cos(i * 1.3), 0.045 * math.sin(i * 1.3), 0)); K.tongue(m.bits, qb + o_ - qd * 0.1, qd, 0.34, 0.012, HAIR, 'chest', sides=5, rings=3, profile=lambda t: 1.0); tg(qb + o_ + qd * 0.12, qd, 0.14, 0.045, FUR, 'chest', flat=0.2, rings=4, profile=lambda t: 1 - 0.3 * t)
    pts = [] if hunter else [m.at(a, HD.z - 0.3 - 0.16 * math.cos(a)) for a in np.linspace(-0.8, 0.8, 7)]; pts = [p + q_ * 0.03 for p, q_ in pts if p is not None and abs(p.x) < 0.34]; hunter or cord(m, pts, 0.018, HAIR, 'chest'); [tg(p + V((0, -0.02, 0)), (0.3 * p.x, -0.3, -1), 0.16 + 0.07 * (i == 3), 0.04, BONE, 'chest', rings=5) for i, p in enumerate(pts) if 0 < i < 6]
    hunter or tg(CH + V((0.2, 0.28, 0.1)), (0.55, 0.4, 0.9), 0.5, 0.07, HOOF, 'chest', rings=6, bend=V((0.5, 0, 0)), bendk=0.8)
    if not hunter: hl = m.staff(-0.18, 0.7, 0.045, CORD, r1=0.095, wob=0.03); y = hl(0, 1, 0) - hl(0, 0, 0); [tg(hl(0, 0.35 + 0.11 * i, 0), hl(math.cos(i * 2.2), 0.3, math.sin(i * 2.2)) - hl(0, 0, 0), 0.17, 0.035, BONE, 'hand.r', rings=4) for i in range(4)]; [ring(m.bits, hl(0, q_, 0), y, 0.075, 0.05, 0.02, LEATHER, 'hand.r') for q_ in (0.3, 0.52)]
    def paint(b):
        T = ((78, 62, 36), (166, 142, 94), (218, 198, 148)) if not hunter else ((18, 18, 19), (58, 56, 54), (112, 108, 102)); sk = C3(b, T, 3.5); sk = muscle(b, m, sk, rgb(*T[0]), 0.45); sk = mix(sk, rgb(96, 78, 44) * b.occ, ss(0.58, 0.66, b.noise(4.0, 2, 3)) * 0.35); sk = mix(sk, rgb(232, 214, 166) * b.occ, ss(0.24, 0.08, b.ax) * ss(0.2, 0.6, b.front) * (b.z < CH.z) * 0.45)
        HC = m.HC; hd = mix(facepaint(b, m, sk, rgb(*T[0]) * 0.7, rgb(*T[0])), rgb(*T[0]) * b.occ, ss(0.4, 0.8, np.sin(b.z * 120)) * (b.z < HC.z - 0.02) * 0.25)
        if hunter: vi = C3(b, ((28, 22, 62), (76, 66, 128), (136, 126, 186)), 3.0); gy = C3(b, ((40, 38, 54), (104, 100, 124), (170, 168, 188)), 3.0); return b.layer(mix(sk, C3(b, T, 3.0), 0.7), ((LEGS, sk), (HEAD, hd), (CLOTH, C3(b, ((16, 14, 22), (46, 42, 56), (88, 82, 100)), 3.0)), (LEATHER, vi), (CORD, mix(gy, vi, 0.45)), (HAIR, C3(b, ((20, 14, 14), (56, 42, 40), (96, 80, 74)))), (HOOF, b.horn(rgb(22, 18, 18), rgb(60, 50, 48), rgb(120, 106, 100))), (BONE, b.horn(rgb(96, 100, 104), rgb(200, 206, 204), rgb(250, 252, 246))), (PELT, C3(b, ((120, 70, 40), (206, 158, 112), (250, 220, 178)), 4.0)), (NOSE, MT(b, (50, 50, 66), (190, 194, 214))), (FUR, C3(b, ((60, 20, 90), (130, 70, 170), (196, 140, 226)))), (TOOTH, IV(b)), (MOUTH, one_(b, 30, 14, 14)), (EYE, one_(b, 90, 170, 255))))
        return b.layer(sk, ((LEGS, sk), (HEAD, hd), (CLOTH, C3(b, ((44, 26, 16), (104, 70, 46), (160, 118, 82)))), (LEATHER, C3(b, ((94, 48, 16), (180, 112, 54), (230, 172, 104)))), (CORD, C3(b, ((66, 32, 10), (140, 78, 32), (196, 130, 72)), 3.0)), (HAIR, C3(b, ((30, 20, 14), (76, 54, 38), (120, 92, 66)))), (HOOF, b.horn(rgb(96, 50, 36), rgb(196, 156, 124), rgb(246, 224, 190))), (BONE, MT(b, (120, 78, 50), (226, 190, 146))), (TOOTH, IV(b)), (MOUTH, one_(b, 70, 26, 24)), (EYE, one_(b, 255, 236, 80))))
    m.paint(FORM, paint, glow=[EYE], strength=0.55)


@form
def tuuremhunter(): lostone(True)


# ---- Demons ----
@form
def dreadlord():
    def bones(eb):
        for s, x in SIDES: c = eb['chest'].head.copy(); a = eb.new(f'wing.{x}'); a.head = c + V((0.1 * s, 0.2, 0.2)); a.tail = c + V((0.72 * s, 0.5, 0.98)); a.parent = eb['chest']
    m = stand('dreadlord', 'Dreadlord', bones=bones); m.w_ = 1.02; m.digi_ = 1.0; tg, HP, SP, CH, HD = unpack(m); k = 1.14
    def sculpt(hb):      # a long, gaunt, cruel face: a high brow, sharp cheeks, a pointed chin
        hb(0, 0.03, 0.08, 0.125, 0.95, 1.1, 1.1); hb(0, -0.07, -0.03, 0.095, 0.95, 1.0, 1.2); hb(0, -0.12, 0.06, 0.038, 2.0, 0.8, 0.55); hb(0, -0.15, -0.0, 0.028, 0.8, 1.0, 1.8); hb(0, -0.115, -0.135, 0.046, 0.95, 1.0, 1.1)
        for s in (1, -1): hb(0.048 * s, -0.15, 0.025, 0.026, 1.2, 0.8, 0.7, neg=True); hb(0.078 * s, -0.09, -0.015, 0.036); hb(0.07 * s, -0.12, -0.085, 0.026, 0.8, 1, 1.4, neg=True)
    m.head((0, -0.06, 0.17), sculpt, k); hp = m.hp; m.eyes(0.05, 0.024, (0.026, 0.011, 0.012), -0.4); m.ball(hp(0, -0.148, -0.088), (0.045, 0.018, 0.009), MOUTH, 'head', g=0); [tg(hp(0.025 * s, -0.155, -0.088), (0, -0.1, -1), 0.05, 0.012, TOOTH, rings=3, sides=5) for s in (1, -1)]
    for s, x in SIDES:
        horn(m, [hp(*p) for p in ((0.08 * s, -0.02, 0.15), (0.2 * s, -0.04, 0.27), (0.24 * s, 0.0, 0.46), (0.13 * s, 0.03, 0.62))], 0.062); tg(hp(0.05 * s, -0.04, 0.17), (0.12 * s, -0.1, 1), 0.3, 0.04, BONE, rings=6); tg(hp(0.1 * s, 0.0, 0.02), (1 * s, 0.35, 0.45), 0.27, 0.05, HEAD, flat=0.4, rings=6); [tg(hp((0.02 + 0.018 * i) * s, -0.12 + 0.03 * i, -0.165 + 0.01 * i), (0.15 * s, -0.15, -1), 0.2 - 0.04 * i, 0.026, HAIR, rings=5) for i in range(2)]
        wings(m, s, x, [(0.95, 0.12, -0.5), (0.85, 0.06, -1.45), (0.42, 0.06, -2.2), (-0.1, 0.12, -2.3)], (0.02, 0.06, -0.75), pid=WING, arm=BONE, claw=BONE, r=0.07)
        # spiked shoulders: three plates like feathers, thorns along the crest
        for i, (dx, dz, a, q) in enumerate(((0.17, -0.05, 0.75, 0.9), (0.07, 0.05, 0.42, 1.0), (-0.03, 0.13, 0.12, 0.9))): m.shell(s, x, (dx, 0, dz - 0.02), (0.216 * q, 0.236 * q, 0.095), TRIM, a, 0.7); m.shell(s, x, (dx + 0.008, 0, dz), (0.205 * q, 0.225 * q, 0.105), PLATE, a, 0.6)
        u = bh(f'upperarm.{x}'); [tg(u + V(((0.02 + 0.11 * i) * s, 0.09 * j, 0.23 - 0.07 * i)), (0.75 * s, 0.35 * j, 0.75 - 0.2 * i), 0.27 - 0.03 * i, 0.05, TRIM, f'upperarm.{x}', rings=5, bend=V((0, 0, 1)), bendk=0.6) for i in range(3) for j in (-1, 1)]
        m.cuff(f'lowerarm.{x}', 0.08, 0.95, 0.045, 0.045, PLATE, sides=12); c, d, r = m.on(f'lowerarm.{x}', 0.25); [tg(c + d * 0.14 * i + V((0, 0, r + 0.03)), (-0.55 * s, 0.1, 1), 0.2, 0.045, TRIM, f'lowerarm.{x}', rings=4) for i in range(3)]
        for t in (0.08, 0.94): c, d, r = m.on(f'lowerarm.{x}', t); ring(m.bits, c, d, r + 0.045, 0.045, 0.02, TRIM, f'lowerarm.{x}', sides=13)
        m.cuff(f'upperleg.{x}', 0.18, 0.78, 0.03, 0.03, PLATE, sides=13); c, d, r = m.on(f'upperleg.{x}', 0.78); ring(m.bits, c, d, r + 0.04, 0.05, 0.022, TRIM, f'upperleg.{x}', sides=13); c, d, r = m.on(f'lowerleg.{x}', 0.02); m.ball(c + V((0, -r - 0.02, 0.03)), (0.11, 0.07, 0.14), PLATE, f'lowerleg.{x}', g=0.7); tg(c + V((0, -r - 0.04, 0.08)), (0.1 * s, -0.5, 1), 0.22, 0.06, TRIM, f'lowerleg.{x}', rings=4)
        c, d, r = shank(m, x, 0.3); ring(m.bits, c, d, r + 0.025, 0.3, 0.03, PLATE, f'lowerleg.{x}', sides=13); c, d, r = shank(m, x, 0.52); ring(m.bits, c, d, r + 0.035, 0.05, 0.025, TRIM, f'lowerleg.{x}', sides=13); locks(m, f'lowerleg.{x}', (0.6, 0.78, 0.92), 0.26, 0.11, PELT, n=9, out=0.35, down=0.93)
    hooves(m, 1.45, HOOF)
    # the breastplate: a green shell with gold drawn over it, a ridge down the middle
    for s in (1, -1): f = m.front(0.13 * s, CH.z + 0.02) or CH; m.ball(f + V((0, 0.025, 0.0)), (0.165, 0.07, 0.14), PLATE, 'chest', g=0.6); cord(m, [f + V((0.13 * s, 0.03, 0.12)), f + V((0.03 * s, -0.06, 0.1)), f + V((-0.09 * s, -0.045, -0.07)), f + V((0.06 * s, -0.055, -0.12)), f + V((0.16 * s, 0.04, -0.03))], 0.016, TRIM, 'chest')
    for i, z in enumerate((SP.z + 0.24, SP.z + 0.14, SP.z + 0.04)): m.band(z, 0.1, PLATE, 'spine', most=0.3); f = m.front(0, z) or SP; tg(f + V((0, -0.02, 0.05)), (0, -0.05, -1), 0.13, 0.055, TRIM, 'spine', flat=0.4, rings=4)
    m.belt(0.08, 0.11, PLATE, th=0.05); [m.belt(dz, 0.025, TRIM, th=0.06) for dz in (0.03, 0.13)]; fb = m.front(0, HP.z + 0.05) or HP; N.panel(m.bits, [V((0, fb.y - 0.05 - 0.1 * t, HP.z + 0.04 - 0.95 * t)) for t in np.linspace(0, 1, 8)], 0.15, 0.02, CLOTH, 'hips', taper=0.12); m.ball(V((0, fb.y - 0.115, HP.z - 0.5)), (0.08, 0.016, 0.09), TRIM, 'hips', g=0.9); m.ball(fb + V((0, -0.06, 0.02)), (0.09, 0.035, 0.07), TRIM, 'hips', g=0.9)
    for s in (1, -1):
        for a in (0.75, 1.3): loc, q = m.at(s * a, HP.z + 0.04, m.wtree); loc and tg(loc + q * 0.02, (q.x * 0.35, q.y * 0.35, -1), 0.4, 0.13, PLATE, f'upperleg.{"l" if s > 0 else "r"}', flat=0.3, rings=6)
    m.claws(0.24, 0.036, n=4, spread=0.1)
    for c, k_, a in (('Idle', 1, 4), ('Running_A', 1, 8), ('Hit_A', 0.5, 12)): O.key(c, lambda t, k_=k_, a=a: {f'wing.{x}': ((0, 1, 0), s * a * O.S(t, k_)) for s, x in SIDES})
    O.key('Dualwield_Melee_Attack_Slice', lambda t: {f'wing.{x}': ((0, 1, 0), -s * 26 * O.S(min(1, t * 1.2), 0.5)) for s, x in SIDES}); O.key('Death_A', lambda t: {f'wing.{x}': ((0, 1, 0), s * 26 * float(ss(0.1, 0.8, t))) for s, x in SIDES})
    def paint(b):
        T = ((66, 50, 78), (124, 104, 138), (186, 166, 194)); sk = C3(b, T, 4.0); sk = muscle(b, m, sk, rgb(*T[0]), 0.55); hd = facepaint(b, m, sk, rgb(44, 26, 52), rgb(90, 40, 74)); gr = MT(b, (8, 30, 30), (62, 128, 112)); gr = gr * (0.55 + 0.45 * b.occ); gd = MT(b, (104, 66, 20), (240, 200, 118)); z = 0.5 + 0.5 * np.sin(b.g * 30)
        web = mix(rgb(44, 12, 62), rgb(134, 56, 150), ss(0.05, 0.95, b.g)) * (0.72 + 0.4 * b.noise(4.0)) * b.occ
        return b.layer(sk, ((LEGS, mix(HR3(b, ((26, 16, 12), (74, 50, 38), (124, 92, 72))), gr, ss(bt('upperleg.l').z + 0.1, bt('upperleg.l').z + 0.2, b.z))), (HEAD, hd), (HAIR, HR3(b, ((16, 10, 16), (52, 36, 46), (104, 82, 92)))), (PLATE, gr), (TRIM, gd), (WING, web), (CLOTH, mix(C3(b, ((48, 12, 74), (112, 44, 150), (170, 100, 206)), 3.0), gd, ss(0.095, 0.105, b.ax))), (PELT, HR3(b, ((26, 16, 12), (84, 58, 42), (144, 108, 82)))), (HOOF, b.horn(rgb(26, 18, 18), rgb(78, 58, 50), rgb(140, 114, 98))), (BONE, mix(b.horn(rgb(22, 18, 24), rgb(66, 54, 62), rgb(140, 122, 126)), rgb(16, 12, 18), ss(0.3, 0.9, np.sin(b.g * 46)) * 0.3)), (CLAW, b.horn(rgb(26, 20, 26), rgb(96, 80, 90), rgb(206, 190, 190))), (TOOTH, IV(b)), (MOUTH, one_(b, 60, 16, 30)), (EYE, one_(b, 150, 255, 110))))
    m.paint(FORM, paint, glow=[EYE], strength=0.5)


def felguard_(name, boss=None, coat=None):      # boss, coat: as doomguard_'s (outhalls.py)
    m = make(name, dict(leg=2.45, spine=1.1, sh=0.48, arm=1.55, w=1.3, ak=1.22, lk=0.98, hk=1.4, fk=1.3, waist=0.72, wide=1.45, fingers=4, toes=0, hump=0.6, bend={'spine': 3, 'chest': 12, 'head': -8})); tg, HP, SP, CH, HD = unpack(m); k = 1.0
    def sculpt(hb):      # small and square, sunk between the shoulders: a shelf of brow, a wide snarl, a jutting jaw
        hb(0, 0.03, 0.05, 0.13, 1.0, 1.05, 0.95); hb(0, -0.07, -0.04, 0.1, 1.15, 1.0, 1.0); hb(0, -0.12, 0.05, 0.042, 2.2, 0.85, 0.7); hb(0, -0.15, -0.005, 0.032, 1.2, 0.9, 1.1); hb(0, -0.12, -0.115, 0.07, 1.35, 1.0, 0.75)
        for s in (1, -1): hb(0.05 * s, -0.15, 0.015, 0.024, 1.2, 0.8, 0.65, neg=True); hb(0.09 * s, -0.08, -0.05, 0.05)
        hb(0, -0.18, -0.075, 0.034, 1.9, 1.0, 0.4, neg=True, stiff=4)
    m.head((0, -0.17, 0.06), sculpt, k * 1.1); hp = m.hp; m.eyes(0.05, 0.016, (0.026, 0.012, 0.011), -0.35); m.ball(hp(0, -0.14, -0.075), (0.075, 0.035, 0.014), MOUTH, 'head', g=0); teeth(m, 0.062, -0.175, -0.066, 7, 0.026, 0.016, False, 0.5); teeth(m, 0.062, -0.18, -0.088, 6, 0.034, 0.018, True, 0.5)
    # the crown: a studded brow band, a tall black blade off the crown and lesser ones beside it, two more behind each shoulder
    K.lathe(m.bits, hp(0, 0.03, 0.06), V((0, 0.2, 1)), [(0, 0.15), (0, 0.175), (0.07, 0.165), (0.1, 0.09), (0.1, 0.05)], PLATE, 'head', sides=14)
    for x_, dx, L, w in ((0.0, 0.03, 0.95, 0.075), (0.09, 0.3, 0.5, 0.055), (-0.09, -0.3, 0.5, 0.055)): tg(hp(x_, 0.02, 0.14), (dx, 0.18, 1), L, w, BONE, flat=0.6, rings=8, bend=V((0, -0.35, 0.6)), bendk=0.4)
    for s, x in SIDES:
        tg(hp(0.1 * s, 0.0, -0.01), (1 * s, 0.25, 0.3), 0.16, 0.045, HEAD, flat=0.4, rings=5); tg(CH + V((0.24 * s, 0.24, 0.3)), (0.22 * s, 0.15, 1), 0.72, 0.07, BONE, 'chest', flat=0.6, rings=8, bend=V((0.1 * s, -0.3, 0.6)), bendk=0.4)
        if s < 0:      # the right shoulder's plates, standing up beside the head; the left is bare
            for i, (dx, dz, a, q) in enumerate(((0.16, -0.02, 0.8, 1.0), (0.05, 0.1, 0.4, 1.08))): m.shell(s, x, (dx, 0, dz - 0.03), (0.3 * q, 0.33 * q, 0.13), METAL, a, 0.8); m.shell(s, x, (dx + 0.01, 0, dz), (0.25 * q, 0.28 * q, 0.135), PLATE, a, 0.5)
            u = bh(f'upperarm.{x}'); tg(u + V((0.0, 0.0, 0.2)), (0.3 * s, 0.1, 1), 0.5, 0.24, PLATE, f'upperarm.{x}', flat=0.35, rings=7, sides=8); m.cuff(f'upperarm.{x}', 0.45, 0.95, 0.035, 0.04, PLATE, sides=13)
        for t0, t1, o0, o1, p in ((0.0, 0.3, 0.13, 0.08, METAL), (0.05, 0.95, 0.07, 0.06, PLATE), (0.8, 1.0, 0.075, 0.1, METAL)): m.cuff(f'lowerarm.{x}', t0, t1, o0, o1, p, sides=11)
        c, d, r = m.on(f'lowerarm.{x}', 0.08); [tg(c + V((0, 0.12 * j, r + 0.05)), (-0.8 * s, 0.5 * j, 0.8), 0.26, 0.08, METAL, f'lowerarm.{x}', flat=0.4, rings=5) for j in (-1, 1)]
        # legs all in plate, pointed lames at thigh, knee and shin; heavy boots
        m.cuff(f'upperleg.{x}', 0.12, 1.0, 0.035, 0.045, PLATE, sides=13); m.cuff(f'lowerleg.{x}', 0.0, 0.98, 0.05, 0.075, PLATE, sides=13)
        for bn, t, o in ((f'upperleg.{x}', 0.55, 0.045), (f'lowerleg.{x}', 0.05, 0.06), (f'lowerleg.{x}', 0.55, 0.07)):
            c, d, r = m.on(bn, t); [tg(c + V((math.sin(a) * (r + o), -math.cos(a) * (r + o), 0.1)), (0.25 * math.sin(a), -0.25 * math.cos(a), -1 if j else 1), 0.2 if j else 0.16, 0.085, METAL, bn, flat=0.3, rings=5) for a in (-0.8, 0.0, 0.8) for j in ((0, 1) if a == 0 else (0,))]
        f = bh(f'foot.{x}'); K.lathe(m.bits, V((f.x, f.y - 0.02, 0.0)), V((0, 0.05, 1)), [(0, 0.05), (0, 0.2), (0.1, 0.2), (0.3, 0.17), (0.3, 0.1)], PLATE, f'foot.{x}', sides=13); m.ball(V((f.x, f.y - 0.2, 0.08)), (0.15, 0.23, 0.11), PLATE, f'foot.{x}', g=0.6); m.ball(V((f.x, f.y - 0.2, 0.02)), (0.165, 0.25, 0.04), METAL, f'foot.{x}', g=0.4); tg(V((f.x, f.y - 0.38, 0.08)), (0, -1, 0.35), 0.16, 0.07, METAL, f'toes.{x}', rings=4)
    m.belt(0.1, 0.17, PLATE, th=0.05); fb = m.front(0, HP.z + 0.1) or HP; [tg(V((0.13 * j, fb.y - 0.03 + 0.05 * abs(j), HP.z + 0.1)), (0.12 * j, -0.1, 1), 0.24 - 0.03 * abs(j), 0.09, METAL, 'hips', flat=0.3, rings=5) for j in (-2, -1, 0, 1, 2)]; [tg(V((0.14 * j, fb.y - 0.05 + 0.05 * abs(j), HP.z + 0.08)), (0.1 * j, -0.08, -1), 0.28, 0.1, METAL if j == 0 else PLATE, 'hips', flat=0.25, rings=5) for j in (-1, 0, 1)]
    [tg(p + q * 0.03, q * 0.25 + V((0, 0, -1)), 0.3, 0.15, PLATE, f'upperleg.{"l" if a > 0 else "r"}', flat=0.25, rings=5) for a in (1.3, 2.0, -1.3, -2.0) for p, q in (m.at(a, HP.z + 0.06, m.wtree),) if p is not None]
    m.claws(0.1, 0.045, n=4, spread=0.13)
    # a great axe: one broad crescent, a spike behind, runes along it
    if boss: boss(m)
    else: hl = m.staff(-0.7, 0.85, 0.036, LEATHER); d = hl(0, 1, 0) - hl(0, 0, 0); [ring(m.bits, hl(0, q, 0), d, 0.035, 0.06, 0.025, METAL, 'hand.r', sides=9) for q in (-0.7, 0.34, 0.8)]; m.blade(hl, [(0.0, 0.16, 0.36), (0.0, 0.46, 0.24), (0.0, 0.54, 0.44), (0.0, 0.55, 0.62), (0.0, 0.46, 0.84), (0.0, 0.16, 0.72)], NOSE, th=0.032); tg(hl(-0.02, 0.55, 0), hl(-1, 0, 0) - hl(0, 0, 0), 0.32, 0.08, METAL, 'hand.r', flat=0.5, rings=5); tg(hl(0, 0.83, 0), d, 0.32, 0.055, BONE, 'hand.r', rings=5); [m.ball(hl(0.26, q, 0), (0.035, 0.045, 0.045), GLOW, 'hand.r', g=0.8, seg=6, rings=5) for q in (0.44, 0.6)]
    def paint(b):
        T = ((16, 22, 66), (42, 60, 134), (96, 118, 192)); sk = C3(b, T, 4.0); sk = muscle(b, m, sk, rgb(*T[0]), 0.6); hd = facepaint(b, m, sk, rgb(12, 14, 52), rgb(16, 18, 60)); pl = MT(b, (40, 8, 10), (118, 34, 32)); pl = pl * (0.6 + 0.4 * b.occ); st = MT(b, (74, 74, 86), (222, 220, 226)) * (0.6 + 0.4 * b.occ)
        return b.layer(sk, ((LEGS, pl), (HEAD, hd), (PLATE, pl), (METAL, st), (BONE, mix(b.horn(rgb(12, 10, 14), rgb(44, 34, 40), rgb(110, 62, 58)), rgb(150, 40, 30), ss(0.7, 1, b.g) * 0.4)), (LEATHER, C3(b, ((26, 16, 14), (70, 46, 38), (120, 88, 72)))), (CLAW, b.horn(rgb(18, 16, 24), rgb(70, 62, 78), rgb(170, 160, 172))), (TOOTH, IV(b)), (NOSE, st * rgb(108, 104, 128)), (MOUTH, one_(b, 40, 10, 22)), (GLOW, mix(rgb(60, 190, 30), rgb(190, 255, 110), b.g)), (EYE, one_(b, 255, 210, 70))))
    m.paint(FORM, (lambda b: coat(b, paint(b), m)) if coat else paint, glow=[EYE, GLOW], strength=0.55)
@form
def felguard(): felguard_('Felguard')
@form
def shocktrooper():
    def axe(m):      # blue crystal: a long hooked head low and high, a white edge, a point past it
        hl = m.staff(-0.6, 0.8, 0.036, LEATHER); d = hl(0, 1, 0) - hl(0, 0, 0); [ring(m.bits, hl(0, q, 0), d, 0.035, 0.06, 0.025, METAL, 'hand.r', sides=9) for q in (-0.6, 0.3)]
        m.blade(hl, [(-0.04, 0.12, 0.42), (-0.1, 0.4, 0.3), (-0.12, 0.5, 0.5), (-0.1, 0.36, 0.72), (-0.08, 0.42, 0.95), (-0.02, 0.24, 1.2), (0.0, 0.06, 1.42)], NOSE, th=0.05); m.blade(hl, [(0.0, 0.08, 0.5), (0.0, 0.2, 0.6), (0.02, 0.12, 0.9), (0.04, 0.09, 1.1)], GLOW, th=0.075); tg_ = hl(-1, 0.3, 0) - hl(0, 0, 0); m.tg(hl(-0.06, 0.55, 0), tg_, 0.3, 0.09, NOSE, 'hand.r', flat=0.4, rings=5)
        f = (m.front(0, m.HP.z + 0.12) or m.HP) + V((0, -0.09, 0)); m.ball(f, (0.12, 0.05, 0.13), PLATE, 'hips', g=0.8); [m.ball(f + V((0.05 * s, -0.045, 0.03)), (0.026, 0.014, 0.014), GOLDW, 'hips', rot((0, 1, 0), 0.4 * s)) for s in (1, -1)]; [m.tg(f + V((0.09 * s, 0, 0.07)), (0.6 * s, -0.1, 1), 0.22, 0.045, METAL, 'hips', rings=5) for s in (1, -1)]; [m.tg(f + V((0.035 * s, -0.04, -0.06)), (0.1 * s, -0.1, -1), 0.1, 0.02, METAL, 'hips', rings=4) for s in (1, -1)]
    def coat(b, o, m):
        T = ((14, 46, 70), (46, 104, 134), (112, 174, 188)); sk = muscle(b, m, C3(b, T, 3.0), rgb(*T[0]), 0.6); hd = facepaint(b, m, sk, rgb(14, 30, 60), rgb(20, 40, 80)); rd = C3(b, ((40, 6, 6), (108, 18, 14), (178, 58, 40)), 3.0); bn = C3(b, ((104, 74, 50), (204, 172, 128), (252, 236, 200)), 3.0)
        o = np.where((b.pid == 1)[..., None], sk, o)
        for p_, c_ in ((HEAD, hd), (PLATE, rd), (LEGS, rd), (METAL, bn), (BONE, mix(rd * 0.9, rgb(250, 190, 150), 0.6 * ss(0.75, 1, b.g))), (NOSE, mix(rgb(48, 96, 190) * one(b), rgb(196, 232, 255), ss(0.2, 0.95, b.g)) * (0.6 + 0.4 * b.occ)), (GLOW, one_(b, 150, 220, 255)), (GOLDW, one_(b, 255, 214, 90))): o = np.where((b.pid == p_)[..., None], c_, o)
        return o
    felguard_('Shocktrooper', axe, coat)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
