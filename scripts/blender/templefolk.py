# The Black Temple's bosses on KayKit's Barbarian rig (outkit.py, karafolk.py's and tempestfolk.py's kit):
#
#   najentus   a red naga lord: a pale conch as tall as his head on one shoulder, broken shell on the other, a face lit like a coal
#              under a white shell cap, long black braids in gilt bands, a lilac sash.
#   akama      a Broken elder: two green domes at the shoulder, red wraps, feelers for a beard, a hooked blade in each hand.
#              Coat: shade (all violet dark).
#   teron      a dead knight in a red hood: dark bronze plate, two thorned shoulders set with blue stones, a flanged mace of coals.
#   gurtogg    a fel orc grown out of all measure: spiked casks of black timber on his shoulders, gauntlets and boots like barrels.
#   gathios    a Sunfury champion: auburn hair, a crown of light, gilt thorned shoulders, a mace of violet crystal.
#   zerevor    silver-white robes to the floor, a tall horned mitre.
#   malande    a blue-black cowl pointed like a bird's beak, a long dress of black and crimson cut with ice blue.
#   veras      bare-chested under a dark blue coat, a black topknot, a red and blue skirt, two daggers.
#   illidan    horns, hooves and wings, green brands on bare grey skin, a blindfold with fire behind it, two warglaives.
#   reliquary  a stone head with four faces in the middle of a turning wheel of ice (a rig of its own).
#   supremus   an abyssal: boulders held in the air round a fire, a mouth where its chest is, fists and feet of glowing claws.
#              Coat: doomfire (black rock and orange fire, the Sunwell's destroyers).
#
#   python scripts/blender/templefolk.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png, the coats as <form>-<coat>_texture.png. (Briefs: models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tempestfolk import *
from tempestfolk import FORMS as _T, _K as _unused
from outhalls import wings, flap
from northbosses import wingbones
from outraids import orcface
import outkit as O
from kinds import stand
from herokit import Hero
_T.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
def lathe(m, p, d, prof, pid, bone, n=14): K.lathe(m.bits, V(p), V(d), prof, pid, bone, sides=n)
def rings(m, bone, ts, out, h, th, pid, n=14): [ring(m.bits, *m.on(bone, t)[:2], m.on(bone, t)[2] + out, h, th, pid, bone, sides=n) for t in ts]


@form
def najentus():
    TL = [(0, 0.0, 1.05), (0, 0.02, 0.62), (0, -0.05, 0.24), (0, 0.42, 0.17), (0, 1.0, 0.15), (0, 1.5, 0.13), (0.1, 1.95, 0.1)]
    def bones(eb):
        h = eb['hips'].head.copy(); par = eb['hips']
        for i in range(6): a = eb.new(f'tail_{i}'); a.head = V((h.x + TL[i][0], h.y + TL[i][1], TL[i][2] / 1.05 * h.z)); a.tail = V((h.x + TL[i + 1][0], h.y + TL[i + 1][1], TL[i + 1][2] / 1.05 * h.z)); a.parent = par; par = a
    m = stand('naga', 'Najentus', bones=bones); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.02, 0.03, 0.14, 0.95, 1.05, 1.0); hb(0, -0.1, -0.03, 0.1, 1.1, 1.0, 0.9); hb(0, -0.17, -0.07, 0.07, 1.25, 1.0, 0.6)
        for s in (1, -1): hb(0.06 * s, -0.12, 0.05, 0.04, 1.3, 1, 0.6)
    m.head((0, -0.12, 0.16), sculpt, 1.25); hp = m.hp; m.eyes(0.055, 0.02, (0.03, 0.014, 0.014), -0.3); m.ball(hp(0, -0.2, -0.07), (0.075, 0.03, 0.03), MOUTH, 'head', g=0); [tg(hp(0.03 * k, -0.215, -0.045), (0, -0.05, -1), 0.06, 0.018, BONE, rings=3) for k in (-1.5, -0.5, 0.5, 1.5)]
    # the cap: a white shell pulled down over the brow, ridged, a point either side; fire at its rim
    lathe(m, hp(0, -0.02, 0.08), (0, -0.12, 1), [(0, 0.12), (0.0, 0.175), (0.07, 0.17), (0.09, 0.145), (0.16, 0.13), (0.18, 0.1), (0.25, 0.07), (0.27, 0.0)], BONE, 'head'); ring(m.bits, hp(0, -0.03, 0.075), V((0, -0.12, 1)), 0.172, 0.03, 0.02, GLOW, 'head', sides=16)
    for s in (1, -1):
        tg(hp(0.14 * s, -0.02, 0.1), (0.8 * s, 0.1, 0.8), 0.26, 0.07, FIN, flat=0.4); tg(hp(0.15 * s, 0.02, 0.02), (1 * s, 0.3, 0.25), 0.3, 0.08, FIN, flat=0.35)
        for dx, dy, L, r in ((0.075, -0.15, 1.15, 0.042), (0.14, -0.05, 0.95, 0.036)):      # the braids, in gilt bands
            P = [hp(dx * s, dy, -0.05), hp((dx + 0.05) * s, dy - 0.1, -0.28), hp((dx + 0.05) * s, dy - 0.12, -0.28 - 0.4 * L), hp((dx + 0.02) * s, dy - 0.1, -0.1 - 0.75 * L)]; Q = [curve_(P, i / 11) for i in range(12)]; pipe(m, Q, lambda t, r=r: r * (1 - 0.55 * t) * (1 + 0.12 * math.sin(40 * t)), HAIR, 'head', sides=7)
            for i in (3, 9): ring(m.bits, Q[i], (Q[i + 1] - Q[i - 1]).normalized(), r, 0.06, 0.016, TRIM, 'head', sides=9)
    tg(hp(0, -0.17, -0.13), (0, -0.25, -1), 0.4, 0.05, HAIR)
    # the conch on his right shoulder, whorl on whorl, leaning out; broken shell on the left
    u = bh('upperarm.r'); d = V((-0.22, 0.05, 1)).normalized(); prof = [(0.0, 0.1), (0.0, 0.3)]
    for i in range(7): r0 = 0.35 * (1 - i / 7.4); z0 = 0.03 + 0.155 * i; prof += [(z0 + 0.05, r0), (z0 + 0.13, r0 * 0.86), (z0 + 0.15, r0 * 0.74)]
    lathe(m, u + V((-0.02, 0.02, -0.04)), d, prof + [(1.2, 0.0)], PLATE, 'chest', 13); [tg(u + d * (0.12 + 0.155 * i) + V((0.3 * (1 - i / 7) * math.sin(i * 2.4), -0.3 * (1 - i / 7) * abs(math.cos(i * 2.4)), 0)), (math.sin(i * 2.4), -abs(math.cos(i * 2.4)), 0.2), 0.12, 0.05, PLATE, 'chest', rings=3) for i in range(6)]
    u = bh('upperarm.l')
    for i in range(3): m.shell(1, 'l', (-0.02 + 0.13 * i, 0, 0.14 - 0.08 * i), (0.27 - 0.02 * i, 0.32 - 0.03 * i, 0.12), PLATE, 0.25 + 0.3 * i, 0.55, bone='chest')
    [tg(u + V((dx, dy, dz)), (ex, ey, ez), 0.4, 0.17, PLATE, 'chest', flat=0.45, rings=5) for dx, dy, dz, ex, ey, ez in ((0.05, -0.15, 0.22, 0.4, -0.4, 1), (0.1, 0.12, 0.22, 0.6, 0.3, 1), (0.28, -0.05, 0.1, 1, -0.2, 0.5), (0.3, 0.15, 0.02, 1, 0.3, 0.1))]
    for k in range(9): a = 6.283 * k / 9; tg(u + V((0.17, 0.24 * math.sin(a), 0.0 + 0.1 * math.cos(a))), (0.55, 0.4 * math.sin(a), -1), 0.32, 0.06, CLOTH, 'upperarm.l', rings=4)
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.62, 1.0, 0.03, 0.04, FUR); rings(m, f'lowerarm.{x}', (0.6, 0.98), 0.03, 0.04, 0.02, TRIM); m.cuff(f'upperarm.{x}', 0.62, 0.74, 0.015, 0.015, FUR); c, d, r = m.on(f'lowerarm.{x}', 0.35); tg(c + V((0, 0.05, r)), (-0.2 * s, 0.8, 0.9), 0.38, 0.14, FIN, f'lowerarm.{x}', flat=0.2)
    m.claws(0.17, 0.045, n=3, spread=0.12); f = m.front(0, HP.z + 0.2) or HP
    ring(m.bits, HP + V((0, 0.0, 0.2)), V((0, -0.1, 1)), 0.34, 0.1, 0.035, TRIM, 'hips', sides=20); ring(m.bits, HP + V((0, 0.0, 0.12)), V((0, -0.1, 1)), 0.36, 0.05, 0.03, FUR, 'hips', sides=20)
    links_ = [V((-0.3, -0.26, CH.z + 0.28)), V((-0.02, -0.38, CH.z + 0.02)), V((0.25, -0.34, SP.z + 0.1)), V((0.38, -0.12, HP.z + 0.24))]; pipe(m, [curve_(links_, i / 11) for i in range(12)], lambda t: 0.12 * (0.8 + 0.25 * math.sin(9 * t)), CLOTH, 'chest', sides=8, flat=0.35); tg(f + V((0.26, 0.0, 0.0)), (0.25, -0.12, -1), 0.6, 0.22, CLOTH, 'hips', flat=0.2)
    k_ = HP.z / 1.05; P0 = [HP + V((0, 0.02, 0.12))] + [V((HP.x + q[0], HP.y + q[1], q[2] * k_)) for q in TL[1:]]; n = 24; P = [curve_(P0, i / (n - 1)) for i in range(n)]; P = [V((p.x, p.y, max(p.z, 0.27 * (1 - i / (n - 1)) ** 0.7 + 0.01))) if i > 7 else p for i, p in enumerate(P)]
    pipe(m, P, lambda t: float(np.interp(t, [0, 0.12, 0.3, 0.45, 0.6, 0.8, 1], [0.27, 0.31, 0.32, 0.28, 0.2, 0.11, 0.015])), LEGS, ['hips'] + [f'tail_{i}' for i in range(6)], sides=14)
    for i in range(8, 22, 2): tg(P[i] + V((0, 0, 0.12 * (1 - i / 24))), (0, 0.6, 1), 0.42 - 0.012 * i, 0.11, FIN, f'tail_{min(5, i * 7 // 24 - 1)}', flat=0.2, rings=5)
    for c, a, k in (('Idle', 5, 1), ('Running_A', 13, 1), ('1H_Melee_Attack_Chop', 6, 1), ('Hit_A', 8, 0.5), ('Death_A', 5, 0.5)): O.key(c, lambda t, a=a, k=k: {f'tail_{i}': ((0, 0, 1), a * (0.4 + 0.25 * i) * O.S(t, k, -0.13 * i)) for i in range(1, 6)})
    def paint(b):
        rd = C3(b, ((92, 10, 8), (192, 40, 24), (240, 110, 70)), 3.5); rd = muscle(b, m, rd, rgb(96, 12, 8), 0.35); bel = mix(rgb(150, 96, 70), rgb(246, 220, 184), ss(0.0, 0.6, np.mod(b.z * 9 + 3.6 * b.ax, 1.0))) * b.occ; bk = C3(b, ((70, 18, 12), (142, 58, 38), (206, 120, 80)), 4.0); tail = mix(bk, bel, ss(0.3, 0.6, b.front) * (b.z > 0.05)); body = mix(rd, bel, ss(0.2, 0.6, b.front) * ss(0.16, 0.1, b.ax) * (b.z < HD.z - 0.05) * 0.8)
        return b.layer(body, ((LEGS, tail), (HEAD, rd), (PLATE, b.horn(rgb(124, 96, 84), rgb(222, 204, 184), rgb(255, 250, 236))), (BONE, b.horn(rgb(150, 116, 100), rgb(236, 222, 206), rgb(255, 252, 244))), (HAIR, HR3(b, ((12, 8, 8), (40, 28, 26), (98, 76, 70)))), (TRIM, MT(b, (120, 70, 14), (255, 206, 96))), (CLOTH, C3(b, ((92, 74, 112), (166, 146, 186), (222, 208, 236)))), (FUR, C3(b, ((40, 22, 16), (110, 70, 48), (170, 122, 88)))), (FIN, mix(rgb(90, 20, 12), rgb(240, 130, 60), b.g) * b.occ), (CLAW, b.horn(rgb(30, 14, 12), rgb(96, 62, 50), rgb(200, 170, 146))), (MOUTH, rgb(255, 150, 60) * one(b)), (GLOW, rgb(255, 90, 30) * one(b)), (EYE, rgb(255, 220, 120) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW, MOUTH], strength=0.7)


@form
def akama():
    m = stand('broken', 'Akama'); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.03, 0.06, 0.16, 0.92, 1.1, 1.05); hb(0, -0.06, -0.07, 0.115, 1.0, 1.0, 1.05); hb(0, -0.17, 0.0, 0.03, 1, 1, 1.7); hb(0, -0.1, 0.13, 0.08, 1.15, 0.7, 1.2)
        for s in (1, -1): hb(0.065 * s, -0.15, 0.06, 0.042, 1.5, 0.9, 0.6, rot=rot((0, 1, 0), 0.25 * s)); hb(0.07 * s, -0.19, 0.015, 0.033, neg=True, stiff=3)
    m.head((0, -0.1, 0.15), sculpt, 1.12); hp = m.hp; m.eyes(0.07, 0.014, (0.024, 0.012, 0.014), -0.2)
    for s in (1, -1):
        tg(hp(0.16 * s, 0.03, 0.02), (1 * s, 0.35, 0.0), 0.2, 0.045, HEAD, flat=0.4)
        for x, y, L in ((0.03, -0.14, 0.42), (0.085, -0.1, 0.46), (0.135, -0.03, 0.36)): tg(hp(x * s, y, -0.12), (0.12 * s, -0.25, -1), L, 0.036, HEAD, bend=V((0.15 * s, -0.4, 0.2)), bendk=0.7, rings=8, profile=lambda t: 1 - 0.7 * t)
    lathe(m, HD + V((0, -0.05, -0.08)), (0, -0.35, 1), [(0, 0.3), (0.08, 0.3), (0.16, 0.24), (0.14, 0.16)], CLOTH, 'chest'); tg(HD + V((0, -0.3, -0.05)), (0, -0.2, -1), 0.4, 0.2, CLOTH, 'chest', flat=0.3)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.ball(u + V((0.05 * s, 0, 0.1)), (0.27, 0.28, 0.2), PLATE, 'chest', rot((0, 1, 0), 0.35 * s), 0.55, 16); ring(m.bits, u + V((0.09 * s, 0, 0.03)), V((0.4 * s, 0, 1)), 0.262, 0.05, 0.03, TRIM, 'chest', sides=18); [m.ball(u + V((0.05 * s + 0.2 * math.sin(a), 0.21 * math.cos(a), 0.2)), 0.03, TRIM, 'chest', g=1, seg=6, rings=4) for a in np.linspace(0, 6.28, 7)[:-1]]
        m.cuff(f'upperarm.{x}', 0.42, 1.0, 0.03, 0.05, FIN); m.cuff(f'lowerarm.{x}', 0.05, 0.5, 0.03, 0.03, LEATHER); m.cuff(f'lowerarm.{x}', 0.45, 1.0, 0.05, 0.05, METAL); rings(m, f'lowerarm.{x}', (0.47, 0.97), 0.05, 0.035, 0.02, TRIM); m.cuff(f'lowerleg.{x}', 0.0, 0.5, 0.04, 0.04, FIN); m.cuff(f'lowerleg.{x}', 0.45, 0.95, 0.06, 0.07, METAL); m.cuff(f'upperleg.{x}', 0.1, 0.95, 0.03, 0.05, FUR)
        hl = N.slot(x); N.haft(m.bits, hl, -0.34, 0.3, 0.032, LEATHER, f'hand.{x}'); m.blade(hl, [(-0.06, 0.07, 0.24), (-0.1, 0.16, 0.34), (-0.02, 0.36, 0.52), (0.18, 0.5, 0.74), (0.42, 0.56, 0.96)], METAL, side=x, th=0.03); ring(m.bits, hl(0, 0.26, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.05, 0.08, 0.02, TRIM, f'hand.{x}', sides=10)
    hooves(m, 1.0); m.belt(0.12, 0.13, LEATHER, th=0.05); m.skirt(HP.z + 0.1, HP.z - 0.3, 0.32, 0.38, FUR, wave=0.04, folds=8, legs=0.85, rows=4, gap=0.1); f = m.front(0, HP.z + 0.1) or HP; m.ball(f + V((0, -0.06, 0)), (0.09, 0.035, 0.07), TRIM, 'hips', g=0.9); a = HP + V((0, 0.22, 0.03)); tg(a, (0, 0.7, -1), 0.5, 0.075, HEAD, 'hips', bend=V((0, 0.8, 0)), bendk=0.7, rings=8)
    COATS = {'akama': (((58, 46, 42), (132, 110, 96), (186, 164, 146)), ((16, 62, 30), (90, 170, 90)), ((110, 10, 12), (196, 36, 34), (240, 96, 84)), ((96, 70, 22), (232, 196, 112)), ((44, 36, 32), (104, 90, 78), (158, 142, 126)), (255, 220, 90)), 'shade': (((18, 8, 34), (58, 34, 92), (124, 84, 170)), ((14, 6, 30), (92, 54, 146)), ((40, 6, 60), (106, 30, 146), (180, 90, 226)), ((50, 30, 86), (170, 130, 230)), ((16, 10, 28), (52, 38, 80), (104, 84, 146)), (255, 120, 255))}
    def paint(b, C):
        sk = C3(b, C[0], 5.0); return b.layer(sk, ((LEGS, sk), (HEAD, sk), (PLATE, mix(MT(b, *C[1]), C3(b, C[4]), ss(0.03, 0.012, np.abs(np.mod(b.x * 4, 1) - 0.5) * 0.25) * 0.5)), (FIN, C3(b, C[2])), (CLOTH, mix(C3(b, C[4]), MT(b, *C[1]), 0.75)), (TRIM, MT(b, *C[3])), (FUR, C3(b, C[4])), (LEATHER, C3(b, C[4]) * 0.6), (METAL, mix(MT(b, (70, 72, 78), (222, 226, 232)), MT(b, *C[1]), 0.6 if C[5][2] > 200 else 0.05)), (CLAW, b.horn(rgb(50, 44, 44), rgb(130, 118, 112), rgb(220, 210, 200)) * (0.45 if C[5][2] > 200 else 1)), (EYE, rgb(*C[5]) * one(b))))
    coated(m, paint, COATS, 'akama', glow=[EYE], strength=0.7)


def brokenface(m, k=1.12):      # a Broken's long face and the feelers of its beard, as Akama's
    def sculpt(hb):
        hb(0, 0.03, 0.06, 0.16, 0.92, 1.1, 1.05); hb(0, -0.06, -0.07, 0.115, 1.0, 1.0, 1.05); hb(0, -0.17, 0.0, 0.03, 1, 1, 1.7); hb(0, -0.1, 0.13, 0.08, 1.15, 0.7, 1.2)
        for s in (1, -1): hb(0.065 * s, -0.15, 0.06, 0.042, 1.5, 0.9, 0.6, rot=rot((0, 1, 0), 0.25 * s)); hb(0.07 * s, -0.19, 0.015, 0.033, neg=True, stiff=3)
    m.head((0, -0.1, 0.15), sculpt, k); m.eyes(0.07, 0.016, (0.028, 0.013, 0.016), -0.2)
    for s in (1, -1):
        m.tg(m.hp(0.16 * s, 0.03, 0.04), (1 * s, 0.3, 0.45), 0.24, 0.05, HEAD, flat=0.4)
        for x, y, L in ((0.03, -0.14, 0.2), (0.135, -0.03, 0.66)): m.tg(m.hp(x * s, y, -0.12), (0.12 * s, -0.25, -1), L, 0.032, HEAD, bend=V((0.15 * s, -0.4, 0.2)), bendk=0.5, rings=8, profile=lambda t: 1 - 0.7 * t)
        ring(m.bits, m.hp(0.15 * s, -0.09, -0.26), V((0.1 * s, -0.2, -1)), 0.036, 0.035, 0.012, TRIM, 'head', sides=8)
    a = m.HP + V((0, 0.22, 0.03)); m.tg(a, (0, 0.7, -1), 0.5, 0.075, HEAD, 'hips', bend=V((0, 0.8, 0)), bendk=0.7, rings=8)
@form
def mennu():      # Mennu the Betrayer: a red hood, a brown leather vest, a long red kilt, dark fins at the shoulders and dark gauntlets
    m = stand('broken', 'Mennu'); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; brokenface(m)
    k = m.hs * 0.24
    lathe(m, m.hp(0, 0.05, -0.2), (0, 0.12, 1), [(0, 1.25 * k), (0.1 * m.hs, 1.12 * k), (0.24 * m.hs, 1.06 * k), (0.36 * m.hs, 0.9 * k), (0.45 * m.hs, 0.5 * k), (0.49 * m.hs, 0.0)], FIN, 'head', 18); lim = m.hp(0, -0.02, 0).y; top = m.hp(0, 0, 0.17).z
    m.bits.faces = [f for f in m.bits.faces if not (m.bits.pid[f[0]] == FIN and m.bits.bone[f[0]] == 'head' and (lambda q: q.y < lim and abs(q.x) < 0.17 * m.hs and q.z < top)(sum((V(m.bits.verts[i]) for i in f), V((0, 0, 0))) / len(f)))]
    lathe(m, HD + V((0, 0.0, -0.2)), (0, -0.2, 1), [(0, 0.37), (0.1, 0.33), (0.2, 0.25)], FIN, 'chest')
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.ball(u + V((0.05 * s, 0, 0.08)), (0.21, 0.24, 0.17), PLATE, 'chest', rot((0, 1, 0), 0.35 * s), 0.5, 14)
        [tg(u + V((0.08 * s, 0.12 * j, 0.06 + dz)), (1 * s, 0.5 * j, rise), L, 0.16, PLATE, 'chest', flat=0.3, rings=6, bend=V((0, 0, 1)), bendk=0.5) for j, dz, rise, L in ((0, 0.12, 0.8, 0.42), (-1, 0.02, 0.3, 0.36), (1, 0.02, 0.3, 0.36), (0, -0.04, -0.1, 0.32))]
        m.cuff(f'lowerarm.{x}', 0.05, 1.05, 0.05, 0.06, PLATE); m.cuff(f'lowerarm.{x}', -0.02, 0.16, 0.09, 0.08, CLOTH); rings(m, f'lowerarm.{x}', (0.3, 0.62), 0.07, 0.035, 0.02, FIN)
    hooves(m, 1.0); m.belt(0.1, 0.11, TRIM, th=0.05); f = m.front(0, HP.z + 0.1) or HP; m.ball(f + V((0, -0.05, 0)), (0.12, 0.04, 0.08), TRIM, 'hips', g=0.8); m.skirt(HP.z + 0.08, HP.z - 0.62, 0.38, 0.5, FUR, wave=0.03, folds=9, legs=0.85, rows=6, gap=0.02)
    hl = N.slot('r'); N.haft(m.bits, hl, -0.8, 0.95, 0.034, LEATHER, 'hand.r'); [ring(m.bits, hl(0, q, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.045, 0.06, 0.02, FIN, 'hand.r', sides=10) for q in (0.55, 0.72)]; [tg(hl(0, 0.92, 0), tuple(hl(a, 0.7, c) - hl(0, 0, 0)), 0.26, 0.07, CLAW, 'hand.r', rings=6) for a, c in ((0.6, 0), (-0.6, 0), (0, 0.6), (0, -0.6))]; m.ball(hl(0, 0.99, 0), 0.075, EYE, 'hand.r', g=1)
    COATS = {'mennu': None}
    def paint(b, C):
        sk = C3(b, ((78, 44, 104), (152, 104, 184), (208, 170, 232)), 5.0); vest = mix(C3(b, ((48, 28, 20), (120, 80, 60), (180, 134, 106)), 3.0), C3(b, ((60, 24, 18), (146, 70, 50), (196, 116, 88)), 3.0), ss(0.35, 0.6, 0.5 + 0.5 * np.sin(b.z * 26)) * 0.8); torso = (b.z > HP.z + 0.05) & (b.z < CH.z + 0.24) & (np.abs(b.x) < 0.34)
        kilt = mix(C3(b, ((74, 8, 10), (168, 30, 28), (222, 84, 70)), 4.0), C3(b, ((20, 8, 10), (52, 20, 22), (96, 44, 42))), ss(HP.z - 0.42, HP.z - 0.46, b.z) * ss(0.2, 0.5, 0.5 + 0.5 * np.sin(b.z * 60)))
        dark = C3(b, ((14, 14, 18), (46, 46, 52), (98, 98, 104))); return b.layer(np.where(torso[..., None] if torso.ndim < sk.ndim else torso, vest, sk), ((LEGS, sk), (HEAD, sk), (PLATE, mix(dark, C3(b, ((60, 10, 12), (140, 34, 36), (190, 80, 74))), ss(0.55, 0.8, 0.5 + 0.5 * np.sin(b.z * 34 + b.x * 12)) * 0.35)), (FIN, C3(b, ((84, 8, 12), (184, 26, 32), (238, 88, 80)))), (CLOTH, C3(b, ((90, 30, 12), (178, 74, 34), (228, 134, 76)))), (TRIM, C3(b, ((84, 62, 32), (168, 136, 86), (228, 202, 148)))), (FUR, kilt), (LEATHER, C3(b, ((30, 26, 22), (78, 70, 58), (134, 122, 104)))), (CLAW, b.horn(rgb(50, 44, 44), rgb(130, 118, 112), rgb(220, 210, 200))), (EYE, rgb(90, 220, 255) * one(b))))
    coated(m, paint, COATS, 'mennu', glow=[EYE], strength=0.7)
@form
def muselek():      # Swamplord Musel'ek: an open vest tooled in gold, gold spiked shoulders, long gauntlets and boots topped with fur
    m = stand('broken', 'Muselek'); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; brokenface(m)
    lathe(m, HD + V((0, 0.02, -0.16)), (0, -0.25, 1), [(0, 0.3), (0.12, 0.29), (0.24, 0.25), (0.22, 0.2)], CLOTH, 'chest'); m.bits.faces = [f for f in m.bits.faces if not (m.bits.pid[f[0]] == CLOTH and (lambda q: q.y < HD.y - 0.1 and abs(q.x) < 0.17)(sum((V(m.bits.verts[i]) for i in f), V((0, 0, 0))) / len(f)))]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.ball(u + V((0.05 * s, 0, 0.08)), (0.23, 0.25, 0.18), PLATE, 'chest', rot((0, 1, 0), 0.35 * s), 0.5, 14); tg(u + V((0.03 * s, 0, 0.22)), (0.05 * s, 0, 1), 0.24, 0.08, CLAW, 'chest', rings=5)
        [tg(u + V((0.1 * s, 0.13 * j, 0.06)), (1 * s, 0.4 * j, 0.25 - 0.3 * abs(j)), 0.36, 0.17, PLATE, 'chest', flat=0.35, rings=6, bend=V((0, 0, 1)), bendk=0.3) for j in (-1, 0, 1)]
        m.cuff(f'upperarm.{x}', 0.55, 0.9, 0.03, 0.03, FIN); m.cuff(f'lowerarm.{x}', 0.05, 1.05, 0.05, 0.05, PLATE); m.cuff(f'lowerarm.{x}', -0.1, 0.22, 0.11, 0.09, FUR); m.cuff(f'lowerarm.{x}', 0.5, 0.68, 0.09, 0.08, FUR); m.cuff(f'lowerleg.{x}', 0.1, 1.0, 0.05, 0.05, PLATE); m.cuff(f'lowerleg.{x}', 0.0, 0.22, 0.075, 0.075, FUR, th=0.05); m.cuff(f'lowerleg.{x}', 0.55, 0.72, 0.075, 0.075, FUR, th=0.05)
        c = [(m.front(a * s, z) or CH) + V((0, -0.03, 0)) for a, z in ((0.17, CH.z + 0.18), (0.11, CH.z + 0.0), (0.05, SP.z + 0.1), (0.02, HP.z + 0.2))]; [tg(p0, tuple(p1 - p0), (p1 - p0).length * 1.15, 0.03, CLOTH, 'chest', rings=4, profile=lambda t: 1.0) for p0, p1 in zip(c, c[1:])]
    hooves(m, 1.0); m.belt(0.12, 0.12, FIN, th=0.05); f = m.front(0, HP.z + 0.12) or HP; ring(m.bits, f + V((0, -0.05, 0)), V((0, -1, 0)), 0.085, 0.03, 0.024, METAL, 'hips', sides=4); m.skirt(HP.z + 0.06, HP.z - 0.2, 0.37, 0.41, LEATHER, wave=0.03, folds=7, legs=0.85, rows=4, gap=0.02)
    hl = N.slot('r'); N.haft(m.bits, hl, -0.45, 0.7, 0.034, LEATHER, 'hand.r'); m.blade(hl, [(0.02, 0.36, 0.72), (0.18, 0.34, 0.8), (0.32, 0.3, 0.88)], METAL, side='r', th=0.03); tg(hl(0, 0.68, 0), tuple(hl(0, 1, 0) - hl(0, 0, 0)), 0.2, 0.06, CLAW, 'hand.r', rings=5)
    GOLD = ((58, 38, 8), (150, 106, 28), (226, 180, 78)); COATS = {'muselek': None}
    def paint(b, C):
        sk = C3(b, ((78, 44, 104), (152, 104, 184), (208, 170, 232)), 5.0); hide = mix(C3(b, ((22, 14, 8), (62, 40, 20), (112, 78, 42)), 3.0), C3(b, GOLD), ss(0.82, 0.93, 0.5 + 0.5 * np.sin(b.x * 40 + 2.5 * np.sin(b.z * 30))) * 0.8)
        open_ = 0.02 + 0.17 * np.clip((b.z - HP.z - 0.18) / (CH.z + 0.18 - HP.z - 0.18), 0, 1); torso = (b.z > HP.z + 0.05) & (b.z < CH.z + 0.24) & (np.abs(b.x) < 0.34) & ~((np.abs(b.x) < open_) & (b.front > 0))
        return b.layer(np.where(torso[..., None] if torso.ndim < sk.ndim else torso, hide, sk), ((LEGS, sk), (HEAD, sk), (PLATE, C3(b, GOLD, 4.0)), (FIN, C3(b, ((12, 10, 12), (38, 34, 36), (84, 78, 80)))), (CLOTH, C3(b, ((40, 24, 8), (112, 76, 26), (190, 142, 66)))), (TRIM, C3(b, ((30, 90, 90), (90, 176, 170), (180, 236, 228)))), (FUR, C3(b, ((92, 66, 30), (190, 152, 96), (250, 228, 180)), 9.0)), (LEATHER, C3(b, ((70, 26, 8), (156, 74, 26), (208, 126, 62)))), (METAL, C3(b, ((84, 80, 70), (176, 172, 158), (240, 236, 222)))), (CLAW, b.horn(rgb(90, 80, 60), rgb(180, 168, 140), rgb(244, 238, 220))), (EYE, rgb(90, 220, 255) * one(b))))
    coated(m, paint, COATS, 'muselek', glow=[EYE], strength=0.7)


@form
def teron():
    m = Hero(KK, OUT, 'Teron', 'knight', 'deathless', dye=dict(skin=(rgb(28, 28, 36), rgb(112, 112, 124)), hair=(rgb(12, 12, 16), rgb(84, 84, 98)))); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.05, at=(0, -0.03, 0.2), brow=0.8, jaw=0.95, eye=(0.02, 0.009, 0.012)); hp = m.hp
    lathe(m, hp(0, 0.035, -0.16), (0, 0.06, 1), [(0, 0.2), (0.1, 0.175), (0.24, 0.17), (0.34, 0.135), (0.41, 0.07), (0.44, 0.0)], CLOTH, 'head', 18); [pipe(m, [curve_([hp(0.15 * s, -0.09, -0.12), hp(0.148 * s, -0.115, 0.08), hp(0.0, -0.11, 0.245)], i / 9) for i in range(10)], lambda t: 0.036, CLOTH, 'head', sides=7) for s in (1, -1)]
    m.ball(HD + V((0, 0.02, 0.0)), (0.23, 0.2, 0.12), CLOTH, 'chest', g=0.4); m.ball(hp(0, -0.075, 0.005), (0.085, 0.05, 0.12), HEAD, 'head', g=0.5) if 0 else None
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.ball(u + V((0.05 * s, 0, 0.13)), (0.25, 0.25, 0.19), FIN, 'chest', rot((0, 1, 0), 0.3 * s), 0.6, 14); m.ball(u + V((0.08 * s, -0.22, 0.11)), (0.085, 0.05, 0.1), GEM, 'chest', g=1); ring(m.bits, u + V((0.08 * s, -0.23, 0.11)), V((0.1 * s, -1, 0.1)), 0.09, 0.04, 0.025, METAL, 'chest', sides=12)
        for a, e in [(6.283 * k / 7, 0.45) for k in range(7)] + [(6.283 * k / 4 + 0.4, 1.0) for k in range(4)]: d = V((0.35 * s + math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))); tg(u + V((0.05 * s, 0, 0.13)) + V((d.x * 0.2, d.y * 0.21, d.z * 0.15)), d, 0.22, 0.06, FIN, 'chest', rings=4, sides=5)
        m.shell(s, x, (0.16, 0, -0.06), (0.15, 0.18, 0.1), PLATE, 0.7, 0.6); [tg(CH + V((0.18 * s, 0.24, 0.2)), (0.5 * s, 0.3 + 0.1 * k, 1 - 0.2 * k), 0.62 - 0.14 * k, 0.1, PLATE, 'chest', flat=0.3, bend=V((0.3 * s, 0, 0.8)), bendk=0.4) for k in (0, 1)]
    armour(m, PLATE, METAL, LEATHER); f = m.front(0, CH.z + 0.02) or CH; [tg(f + V((0.02 * s, -0.05, -0.12)), (0.75 * s, -0.05, 0.8), 0.3, 0.06, METAL, 'chest', flat=0.4, bend=V((-0.2 * s, 0, 1)), bendk=0.6) for s in (1, -1)]; m.belt(0.08, 0.13, METAL, th=0.055); f = m.front(0, HP.z + 0.08) or HP; m.ball(f + V((0, -0.07, 0.01)), (0.075, 0.03, 0.06), GEM, 'hips', g=1); m.skirt(HP.z + 0.04, HP.z - 0.55, 0.28, 0.42, CLOTH, wave=0.03, folds=6, legs=0.85, rows=5, gap=0.55)
    N.panel(m.bits, [f + V((0, -0.06 - 0.05 * t, -0.05 - 0.6 * t)) for t in np.linspace(0, 1, 6)], 0.13, 0.02, PLATE, 'hips', taper=0.0)
    hl = m.staff(-0.3, 0.5, 0.028, LEATHER); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); m.ball(hl(0, 0.62, 0), 0.13, GLOW, 'hand.r', g=0.8)
    for k in range(5): a = 6.283 * k / 5; w = (hl(math.cos(a), 0, math.sin(a)) - hl(0, 0, 0)).normalized(); tg(hl(0, 0.42, 0) + w * 0.04, w * 0.9 + d * 0.8, 0.44, 0.07, METAL, 'hand.r', bend=d * 1.0 - w * 0.8, bendk=0.9, flat=0.5, rings=7); tg(hl(0, 0.52, 0) + w * 0.13, w + d * 0.2, 0.2, 0.05, METAL, 'hand.r', rings=4)
    def paint(b):
        br = MT(b, (24, 18, 20), (100, 80, 76)); gd = MT(b, (66, 34, 24), (164, 102, 72)); rd = C3(b, ((40, 6, 6), (100, 24, 20), (158, 62, 46))); sk = C3(b, ((28, 28, 36), (72, 72, 84), (112, 112, 124)), 6.0); lt = C3(b, ((18, 12, 16), (50, 36, 38), (86, 66, 62)))
        return b.layer(lt, ((LEGS, lt), (HEAD, facepaint(b, m, sk, rgb(26, 24, 34), rgb(80, 60, 70))), (CLOTH, rd), (PLATE, mix(br, gd, np.maximum(filigree(b, 5.0) * 0.6, ss(0.12, 0.05, b.g) * 0.6))), (METAL, gd), (FIN, mix(MT(b, (44, 16, 12), (134, 62, 46)), gd, ss(0.7, 1, b.g) * 0.5)), (LEATHER, lt), (GEM, mix(rgb(6, 16, 120), rgb(40, 90, 250), b.g)), (GLOW, mix(rgb(230, 50, 6), rgb(255, 160, 40), b.g)), (EYE, rgb(130, 190, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.6)


@form
def gurtogg():
    m = Hero(KK, OUT, 'Gurtogg', 'knight', 'orc', dye=dict(skin=(rgb(84, 16, 14), rgb(224, 92, 70)), hair=(rgb(70, 46, 20), rgb(222, 184, 120))), pad=0.5, grip=0.7); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    orcface(m, 1.75, at=(0, -0.3, 0.1), brow=1.2); hp = m.hp; m.ball(hp(0, -0.15, -0.1), (0.075, 0.03, 0.045), MOUTH, 'head', g=0); [tg(hp(0.018 * k, -0.175, -0.06), (0, -0.05, -1), 0.05, 0.014, BONE, rings=3) for k in range(-3, 4)]; [tg(hp(0.14 * s, 0.0, 0.03), (1 * s, 0.25, 0.4), 0.34, 0.09, HEAD, flat=0.35) for s in (1, -1)]
    [tg(hp(0.025 * k, 0.04, 0.17), (0.12 * k, 0.35, 1), 0.36, 0.07, HAIR, part=m.hair) for k in (-1, 0, 1)]; ring(m.bits, hp(0, 0.06, 0.19), V((0, 0.3, 1)), 0.06, 0.07, 0.03, METAL, 'head', sides=10)
    lathe(m, HD + V((0, 0.02, -0.2)), (0, -0.15, 1), [(0, 0.44), (0.1, 0.38), (0.14, 0.32), (0.12, 0.24)], LEATHER, 'chest', 18)
    for s, x in SIDES:
        # a cask of tarred staves laid on its side over the shoulder, its lid outward, hooped and spiked
        ax = V((1.0 * s, -0.1, -0.42)).normalized(); c0 = bh(f'upperarm.{x}') + V((0.1 * s, 0.06, 0.1)); up = V((0.42 * s, 0, 1)).normalized(); fw = V((0, -1, 0))
        K.lathe(m.bits, c0, ax, [(0, 0.0), (0.0, 0.4), (0.12, 0.45), (0.36, 0.48), (0.6, 0.44), (0.72, 0.38), (0.72, 0.0)], PLATE, 'chest', sides=12)
        for t, r in ((0.03, 0.43), (0.7, 0.41)): ring(m.bits, c0 + ax * t, ax, r + 0.02, 0.1, 0.045, METAL, 'chest', sides=12)
        for t, a, L in ((0.05, 0.0, 0.36), (0.05, 0.9, 0.24), (0.05, -0.9, 0.24), (0.38, 0.35, 0.4), (0.38, -0.6, 0.3), (0.38, 1.25, 0.26), (0.7, 0.0, 0.34), (0.7, 0.8, 0.28), (0.7, -0.8, 0.28), (0.7, 1.6, 0.26)): w = up * math.cos(a) + fw * math.sin(a); tg(c0 + ax * t + w * (0.46 if t == 0.38 else 0.42), w + ax * (0.5 if t > 0.5 else 0.0), L, 0.075, METAL, 'chest', rings=4, sides=5)
        [tg(c0 + ax * 0.7 + fw * q * 0.2 + up * z, ax, 0.24, 0.075, METAL, 'chest', rings=4, sides=5) for q, z in ((0.8, -0.1), (-0.8, -0.1), (0, 0.15))]
        # timbered forearms ending in iron mitts
        m.cuff(f'lowerarm.{x}', -0.05, 0.7, 0.08, 0.13, PLATE, th=0.06, sides=10); m.cuff(f'lowerarm.{x}', 0.62, 1.06, 0.13, 0.19, FIN, th=0.07, sides=10); rings(m, f'lowerarm.{x}', (0.0, 0.34), 0.12, 0.08, 0.04, METAL, 10); h = bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.5); m.ball(h + V((0, 0, 0.05)), (0.22, 0.24, 0.14), FIN, f'hand.{x}', g=0.6); c, d2, r = m.on(f'lowerarm.{x}', 0.4); [tg(c + V((0.13 * k * s, 0, r + 0.1)), (0.1 * s, 0.2, 1), 0.28, 0.08, METAL, f'lowerarm.{x}', rings=4, sides=5) for k in (-1, 0, 1)]; tg(c + V((0, -r - 0.1, 0)), (0, -1, 0.2), 0.24, 0.08, METAL, f'lowerarm.{x}', rings=4, sides=5)
        # iron boots in one piece, flared at the knee, pointed at the toe
        k0, k1 = bh(f'lowerleg.{x}'), bt(f'lowerleg.{x}'); d = (k1 - k0); L = d.length; lathe(m, k0 - d * 0.12, d, [(0, 0.1), (0.0, 0.29), (0.1, 0.31), (0.11, 0.26), (L * 0.55, 0.235), (L * 0.56, 0.275), (L * 0.66, 0.275), (L * 0.68, 0.24), (L * 1.12, 0.3), (L * 1.12, 0.05)], FIN, f'lowerleg.{x}', 10)
        f = bh(f'foot.{x}'); lathe(m, V((f.x, f.y + 0.24, 0.15)), (0.12 * s, -1, -0.06), [(0, 0.0), (0.02, 0.17), (0.2, 0.25), (0.42, 0.24), (0.43, 0.27), (0.5, 0.26), (0.52, 0.22), (0.72, 0.16), (0.95, 0.0)], FIN, f'foot.{x}', 9)
    m.belt(0.0, 0.2, LEATHER, th=0.08); m.skirt(HP.z, HP.z - 0.36, 0.42, 0.47, CLOTH, wave=0.03, folds=7, legs=0.85, rows=4, gap=0.2); f = m.front(0, HP.z) or HP; m.ball(f + V((0, -0.1, 0)), (0.14, 0.05, 0.12), METAL, 'hips', g=0.9); m.claws(0.2, 0.06, n=3, spread=0.15, pid=METAL)
    def paint(b):
        c = ((112, 14, 6), (214, 58, 26), (252, 134, 80)); sk = C3(b, c, 4.0); sk = muscle(b, m, sk, rgb(*c[0]), 0.4); pk = C3(b, ((16, 12, 10), (56, 44, 34), (104, 86, 66)), 6.0) * (0.85 + 0.2 * np.sin(b.x * 60 + b.y * 50)); st = MT(b, (52, 46, 42), (206, 194, 180)); ir = mix(MT(b, (40, 34, 30), (150, 132, 114)), rgb(120, 60, 34) * b.occ, ss(0.5, 0.75, b.noise(3.0, 2, 4)) * 0.4); lt = C3(b, ((30, 18, 12), (86, 58, 40), (140, 104, 74)))
        hd = mix(sk, rgb(90, 8, 6), gauss(b.ax - 0.052 * m.hs, 0.03 * m.hs) * gauss(b.z - m.HC.z - 0.02 * m.hs, 0.022 * m.hs) * (b.front > 0) * 0.8); body = np.where(b.z > HD.z - 0.1, sk, np.where(b.ax < 0.5, lt, sk))
        body = np.where(b.ax > abs(bh('hand.l').x) - 0.05, ir, body)      # (his mitts)
        return b.layer(body, ((LEGS, lt), (HEAD, hd), (HAIR, HR3(b, ((70, 46, 20), (164, 120, 66), (222, 184, 120)))), (PLATE, pk), (METAL, st), (FIN, ir), (LEATHER, lt), (CLOTH, C3(b, ((62, 12, 10), (124, 32, 26), (176, 72, 56)))), (MOUTH, rgb(60, 6, 6) * one(b)), (BONE, b.horn(rgb(150, 124, 80), rgb(232, 214, 170), rgb(255, 250, 226))), (EYE, rgb(255, 230, 90) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.7)


@form
def gathios():
    m = Hero(KK, OUT, 'Gathios', 'knight', 'bloodelf', dye=dict(skin=(rgb(132, 84, 64), rgb(254, 224, 204)), hair=(rgb(60, 14, 8), rgb(206, 98, 58)))); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; visage(m, 1.05, brow=0.7, jaw=1.0, eye=(0.022, 0.009, 0.012)); hp = m.hp; longears(m); mane(m, 0.55, 0.065, n=13, a0=1.0, cap=(0.138, 0.152, 0.148)); [tg(hp(0.1 * s, -0.12, 0.02), (0.1 * s, -0.25, -1), 0.5, 0.05, HAIR, part=m.hair) for s in (1, -1)]
    ring(m.bits, hp(0, 0.0, 0.245), V((0, 0, 1)), 0.115, 0.045, 0.02, GLOW, 'head', sides=16); [tg(hp(0.12 * math.sin(a), 0.12 * math.cos(a), 0.255), (0.3 * math.sin(a), 0.3 * math.cos(a), 1), 0.13, 0.04, GLOW, rings=3) for a in np.linspace(0, 6.28, 8)[:-1]]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); [m.shell(s, x, (-0.03 + 0.1 * i, 0, 0.13 - 0.07 * i), (0.21 - 0.01 * i, 0.23, 0.09), TRIM, 0.2 + 0.3 * i, 0.65, bone='chest' if i < 1 else f'upperarm.{x}') for i in range(3)]; [tg(u + V((dx * s, dy, dz)), (ex * s, ey, ez), L, 0.09, TRIM, 'chest' if dz > 0.16 else f'upperarm.{x}', flat=0.4) for dx, dy, dz, ex, ey, ez, L in ((-0.04, 0.0, 0.2, 0.2, 0, 1, 0.4), (0.05, -0.1, 0.18, 0.6, -0.4, 1, 0.34), (0.05, 0.12, 0.18, 0.6, 0.4, 1, 0.34), (0.16, 0.0, 0.1, 1, 0, 0.6, 0.38), (0.2, 0.1, 0.03, 1, 0.3, 0.1, 0.32), (0.2, -0.1, 0.03, 1, -0.3, 0.1, 0.32))]
    armour(m, PLATE, TRIM, LEATHER); m.belt(0.08, 0.1, TRIM, th=0.05); f = m.front(0, HP.z + 0.08) or HP; m.ball(f + V((0, -0.06, 0)), (0.06, 0.03, 0.05), GEM, 'hips', g=1); m.skirt(HP.z + 0.05, HP.z - 0.22, 0.27, 0.31, CLOTH, wave=0.02, folds=6, legs=0.85, rows=3, gap=0.0); [N.panel(m.bits, [f + V((0, -0.05 if q else 0.42, 0)), f + V((0, -0.11 if q else 0.47, -0.3)), f + V((0, -0.08 if q else 0.45, -0.62))], 0.13, 0.016, CLOTH, 'hips', taper=-0.15) for q in (0, 1)]
    hl = m.staff(-0.25, 0.4, 0.026, METAL); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); lathe(m, hl(0, 0.28, 0), d, [(0, 0.04), (0.05, 0.16), (0.22, 0.27), (0.52, 0.25), (0.84, 0.13), (0.96, 0.0)], GEM, 'hand.r', 6); [tg(hl(0, 0.36, 0), (hl(math.cos(a), 0, math.sin(a)) - hl(0, 0, 0)) + d * 0.9, 0.4, 0.09, GEM, 'hand.r', sides=5, rings=4) for a in (0.3, 2.4, 4.4)]
    def paint(b):
        sk = C3(b, ((132, 84, 64), (228, 184, 156), (254, 224, 204)), 6.0); gd = MT(b, (150, 104, 10), (255, 236, 110)); dk = MT(b, (54, 40, 46), (176, 146, 140)); mr = C3(b, ((50, 6, 18), (110, 22, 44), (164, 62, 80)))
        return b.layer(np.where(b.z > HD.z - 0.03, sk, mr), ((LEGS, mr), (HEAD, facepaint(b, m, sk, rgb(96, 40, 20), rgb(180, 100, 90))), (HAIR, HR3(b, ((60, 14, 8), (138, 44, 24), (206, 98, 58)))), (PLATE, mix(dk, gd, ss(0.12, 0.04, b.g) * 0.8)), (TRIM, gd), (METAL, dk), (LEATHER, mr), (CLOTH, mix(mr, gd, ss(0.06, 0.03, b.g) * 0.8)), (GEM, mix(rgb(84, 30, 170), rgb(176, 120, 240), b.g)), (GLOW, rgb(255, 220, 60) * one(b)), (EYE, rgb(120, 255, 120) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW, GEM], strength=0.55)


@form
def zerevor():
    m = Hero(KK, OUT, 'Zerevor', 'knight', 'bloodelf', dye=dict(skin=(rgb(140, 86, 60), rgb(254, 222, 196)))); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; visage(m, 1.05, brow=0.6, jaw=0.95, eye=(0.022, 0.009, 0.012)); hp = m.hp; longears(m); mane(m, 0.3, 0.055, n=11, a0=1.1, cap=(0.138, 0.152, 0.13))
    lathe(m, hp(0, 0.0, 0.08), (0, -0.05, 1), [(0, 0.12), (0, 0.16), (0.07, 0.165), (0.09, 0.13), (0.1, 0.0)], TRIM, 'head'); [tg(hp(0.12 * s, -0.04, 0.13), (0.45 * s, -0.05, 1), 0.44, 0.08, TRIM, flat=0.4, bend=V((-0.5 * s, 0, 1)), bendk=0.5) for s in (1, -1)]; tg(hp(0, -0.12, 0.12), (0, 0.12, 1), 0.52, 0.11, TRIM, flat=0.35); tg(hp(0, 0.1, 0.12), (0, 0.0, 1), 0.44, 0.1, CLOTH, flat=0.35); m.ball(hp(0, -0.16, 0.15), (0.03, 0.02, 0.045), GEM, 'head', g=1)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); fl = lambda P: [(s * (abs(u.x) + a), u.z + b_) for a, b_ in P][::s]; slab(m, fl([(-0.12, 0.04), (-0.1, 0.18), (0.08, 0.2), (0.42, 0.32), (0.32, 0.1), (0.1, -0.03)]), -0.16, 0.16, TRIM, f'upperarm.{x}', 0.75); slab(m, fl([(-0.08, 0.14), (0.02, 0.27), (0.3, 0.46), (0.22, 0.24)]), -0.1, 0.1, METAL, f'upperarm.{x}', 0.7)
        m.cuff(f'upperarm.{x}', 0.2, 1.02, 0.03, 0.04, CLOTH); m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.03, 0.1, CLOTH, sides=14); rings(m, f'lowerarm.{x}', (0.97,), 0.09, 0.05, 0.02, TRIM)
    m.skirt(HP.z + 0.16, 0.03, 0.25, 0.5, CLOTH, wave=0.03, folds=8, legs=0.5, n=28, rows=7); m.belt(0.16, 0.09, METAL, th=0.03); f = m.front(0, HP.z + 0.16) or HP; m.ball(f + V((0, -0.045, 0)), (0.045, 0.022, 0.04), GEM, 'hips', g=1); [N.panel(m.bits, [f + V((0, -0.05 - 0.14 * t - 0.012 * k, 0.0 - (0.5 + 0.2 * k) * t)) for t in np.linspace(0, 1, 6)], 0.24 - 0.06 * k, 0.018, TRIM if k else CLOTH, 'hips', taper=0.6) for k in (0, 1)]
    g_ = m.front(0, CH.z) or CH; [tg(g_ + V((0.0, -0.01, -0.14)), (0.6 * s, -0.05, 1), 0.36, 0.06, TRIM, 'chest', flat=0.35) for s in (1, -1)]
    def paint(b):
        sk = C3(b, ((140, 86, 60), (232, 180, 144), (254, 222, 196)), 6.0); si = C3(b, ((88, 74, 80), (170, 156, 158), (224, 214, 214)), 3.5); a = np.arctan2(b.x, -b.y); ch = np.abs(np.mod(b.z * 3.2 - np.abs(np.mod(a * 1.6 + 0.8, 1.6) - 0.8) * 0.7, 1) - 0.5); cl = mix(si, rgb(98, 84, 84) * b.occ, ss(0.08, 0.03, ch) * 0.7); mt = MT(b, (112, 100, 104), (255, 250, 246)); knot = ss(0.03, 0.012, np.abs(np.sin(a * 9) * np.sin(b.z * 26)) * 0.12) * (b.z < 0.42); cl = mix(cl, rgb(74, 66, 72) * b.occ, knot * 0.8)
        return b.layer(np.where(b.z > HD.z - 0.03, sk, si), ((LEGS, si), (HEAD, facepaint(b, m, sk, rgb(150, 110, 70), rgb(190, 110, 90))), (HAIR, HR3(b, ((130, 96, 50), (222, 190, 120), (255, 240, 190)))), (CLOTH, cl), (TRIM, mt), (METAL, MT(b, (120, 92, 80), (240, 214, 196))), (GEM, rgb(230, 130, 200) * one(b)), (EYE, rgb(120, 255, 130) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM], strength=0.6)


@form
def malande():
    m = Hero(KK, OUT, 'Malande', 'mage', 'bloodelf', dye=dict(skin=(rgb(140, 88, 72), rgb(254, 226, 208))), without=('Hair',)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; visage(m, 1.03, female=True, brow=0.4, jaw=0.75, eye=(0.02, 0.008, 0.01)); hp = m.hp
    lathe(m, hp(0, 0.035, -0.14), (0, 0.04, 1), [(0, 0.17), (0.1, 0.165), (0.24, 0.168), (0.34, 0.14), (0.41, 0.07), (0.44, 0.0)], CLOTH, 'head', 18); tg(hp(0, -0.1, 0.26), (0, -0.55, -1), 0.26, 0.17, METAL, flat=0.4, rings=6, profile=lambda t: 0.9 + 0.3 * t - 1.2 * t ** 2.5); [tg(hp(0.11 * s, 0.0, 0.22), (0.4 * s, 0.1, 1), 0.2, 0.06, METAL, flat=0.4) for s in (1, -1)]; [pipe(m, [hp(0.15 * s, -0.08, -0.12), hp(0.152 * s, -0.1, 0.05), hp(0.1 * s, -0.11, 0.2)], lambda t: 0.03, CLOTH, 'head', sides=6) for s in (1, -1)]
    for s, x in SIDES:
        [m.shell(s, x, (-0.01 + 0.09 * i, 0, 0.09 - 0.05 * i), (0.17, 0.18, 0.08), CLOTH if i else METAL, 0.3 + 0.3 * i, 0.6) for i in range(2)]; spikes(m, x, s, [((0.02, 0.05, 0.12), (0.3, 0.2, 1), 0.24, 0.09), ((0.09, 0, 0.1), (0.8, 0, 0.8), 0.24, 0.09), ((0.14, 0.03, 0.03), (1, 0.1, 0.2), 0.2, 0.08)], METAL)
        m.cuff(f'upperarm.{x}', 0.3, 1.02, 0.02, 0.025, TUNIC); m.cuff(f'lowerarm.{x}', 0.0, 0.98, 0.022, 0.04, TUNIC); rings(m, f'lowerarm.{x}', (0.9,), 0.035, 0.09, 0.02, TRIM)
    m.skirt(HP.z + 0.15, 0.03, 0.24, 0.46, CLOTH, wave=0.035, folds=8, legs=0.5, n=28, rows=7); m.belt(0.16, 0.09, TRIM, th=0.03); f = m.front(0, HP.z + 0.16) or HP; N.panel(m.bits, [f + V((0, -0.05 - 0.14 * t, 0.02 - 0.62 * t)) for t in np.linspace(0, 1, 7)], 0.21, 0.02, TUNIC, 'hips', taper=0.35); [m.ball(f + V((0, -0.08 - 0.15 * t, 0.02 - (HP.z + 0.05) * t)), (0.055, 0.02, 0.06), GEM, 'hips', g=1) for t in (0.0, 0.55, 0.9)]; K.lathe(m.bits, HD + V((0, 0, -0.05)), V((0, -0.05, 1)), [(0, 0.14), (0.07, 0.1), (0.13, 0.1), (0.12, 0.07)], TUNIC, 'chest', sides=13)
    hl = m.staff(-0.12, 0.1, 0.02, LEATHER); m.blade(hl, [(-0.03, 0.03, 0.1), (-0.05, 0.05, 0.2), (-0.03, 0.03, 0.5), (0, 0, 0.6)], TRIM, th=0.02)
    def paint(b):
        sk = C3(b, ((140, 88, 72), (232, 186, 160), (254, 226, 208)), 6.0); bk = C3(b, ((8, 10, 22), (34, 38, 62), (84, 92, 126))); rd = C3(b, ((54, 6, 12), (126, 24, 32), (190, 70, 66))); a = np.arctan2(b.x, -b.y); ic = MT(b, (28, 100, 130), (170, 236, 250)); cl = mix(bk, rd, ss(0.45, 0.55, np.mod(a * 1.5 + 0.25, 1)) * (b.z < HP.z)); cl = mix(cl, ic, np.maximum(ss(0.05, 0.02, np.abs(np.mod(a * 1.5 + 0.25, 1) - 0.5)), ss(0.05, 0.03, b.z)) * 0.8 * (b.z < HP.z))
        return b.layer(bk, ((LEGS, bk), (HEAD, facepaint(b, m, sk, rgb(60, 40, 60), rgb(176, 60, 70))), (CLOTH, cl), (TUNIC, mix(bk, ic, ss(0.03, 0.014, np.abs(np.mod(b.z * 7, 1) - 0.5) * 0.2) * 0.4)), (METAL, mix(bk * 1.4, rgb(200, 206, 224) * b.occ, ss(0.4, 1, b.g) * 0.7)), (TRIM, ic), (LEATHER, bk), (GEM, rgb(110, 230, 255) * one(b)), (EYE, rgb(130, 220, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM], strength=0.6)


@form
def veras():
    m = Hero(KK, OUT, 'Veras', 'knight', 'bloodelf', dye=dict(skin=(rgb(134, 84, 66), rgb(252, 222, 200)), hair=(rgb(8, 8, 16), rgb(86, 84, 112))), bare=True, keep=(HAIR,)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.05, brow=0.7, jaw=1.0, eye=(0.022, 0.009, 0.012)); hp = m.hp; longears(m); tg(hp(0, 0.06, 0.2), (0, 0.6, 1), 0.36, 0.09, HAIR, part=m.hair, bend=V((0, 0.8, -1)), bendk=1.1); beard(m, 0.14, 0.04, wide=0.7)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); [m.shell(s, x, (0.0 + 0.1 * i, 0, 0.09 - 0.06 * i), (0.18, 0.19, 0.08), CLOTH if i else FIN, 0.3 + 0.3 * i, 0.6) for i in range(2)]; spikes(m, x, s, [((0.02, 0.0, 0.13), (0.4, 0.1, 1), 0.3, 0.09), ((0.1, 0.0, 0.09), (0.9, 0, 0.7), 0.3, 0.09)], TRIM)
        m.cuff(f'upperarm.{x}', 0.2, 1.02, 0.02, 0.03, CLOTH); m.cuff(f'lowerarm.{x}', 0.0, 1.0, 0.025, 0.04, FIN); rings(m, f'lowerarm.{x}', (0.1, 0.95), 0.035, 0.04, 0.02, TRIM); P = [m.at(a * s, z)[0] for a, z in ((0.9, CH.z + 0.14), (0.7, CH.z - 0.05), (0.6, SP.z + 0.08), (0.5, HP.z + 0.16))]; all(p is not None for p in P) and pipe(m, [curve_([p + V((0, -0.015, 0)) for p in P], i / 9) for i in range(10)], lambda t: 0.055, CLOTH, 'chest', sides=6, flat=0.5)
        hl = N.slot(x); N.haft(m.bits, hl, -0.12, 0.1, 0.022, LEATHER, f'hand.{x}'); m.blade(hl, [(-0.05, 0.05, 0.1), (-0.03, 0.05, 0.25), (0.0, 0.08, 0.45), (0.08, 0.1, 0.62)], METAL, side=x, th=0.022)
    m.skirt(HP.z + 0.14, 0.04, 0.25, 0.5, CLOTH, wave=0.04, folds=7, legs=0.5, n=28, rows=7); m.belt(0.14, 0.13, FIN, th=0.04); f = m.front(0, HP.z + 0.14) or HP; m.ball(f + V((0, -0.05, 0)), (0.06, 0.025, 0.055), TRIM, 'hips', g=0.9); N.panel(m.bits, [f + V((0, -0.05 - 0.16 * t, -0.04 - 0.75 * t)) for t in np.linspace(0, 1, 6)], 0.16, 0.02, FIN, 'hips', taper=-0.2)
    def paint(b):
        sk = C3(b, ((134, 84, 66), (228, 182, 152), (252, 222, 200)), 6.0); sk = muscle(b, m, sk, rgb(150, 98, 80), 0.45); bl = C3(b, ((8, 10, 40), (30, 38, 104), (80, 92, 176))); rd = C3(b, ((60, 6, 18), (138, 24, 44), (204, 74, 84))); a = np.arctan2(b.x, -b.y); cl = mix(bl, rd, ss(0.25, 0.32, np.abs(np.mod(a * 1.1 + b.z * 0.6, 1) - 0.5))); gd = MT(b, (112, 74, 30), (240, 200, 130)); cl = mix(cl, gd, ss(0.03, 0.012, np.abs(np.abs(np.mod(a * 1.1 + b.z * 0.6, 1) - 0.5) - 0.285)) * 0.8)
        return b.layer(sk, ((LEGS, bl), (HEAD, facepaint(b, m, sk, rgb(40, 26, 36), rgb(170, 100, 90))), (HAIR, HR3(b, ((8, 8, 16), (30, 28, 44), (86, 84, 112)))), (CLOTH, cl), (FIN, rd), (TRIM, gd), (LEATHER, bl), (METAL, MT(b, (70, 74, 100), (220, 226, 246))), (EYE, rgb(130, 255, 130) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.7)


@form
def illidan():
    m = Man(KK, OUT, 'Illidan', leg=2.9, sh=0.44, arm=1.55, w=1.12, ak=1.05, lk=1.0, hk=1.25, fk=0.8, waist=0.78, toes=0, fingers=4, wide=1.6, digi=0.9, hump=0.4, spine=1.08, bend={'spine': 4, 'chest': 8, 'head': -11}, body_ratio=0.08, bones=wingbones(0.95)); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    visage(m, 1.22, at=(0, -0.06, 0.2), brow=0.9, jaw=1.1, eye=(0.03, 0.012, 0.014)); hp = m.hp; [tg(hp(0.12 * s, 0.0, 0.0), (1 * s, 0.45, 0.4), 0.38, 0.06, HEAD, flat=0.35) for s in (1, -1)]
    m.ball(hp(0, -0.018, 0.022), (0.137, 0.14, 0.034), LEATHER, 'head', g=0.3, seg=18); [m.ball(hp(0.052 * s, -0.152, 0.02), (0.034, 0.016, 0.017), EYE, 'head', g=1) for s in (1, -1)]
    mane(m, 0.8, 0.075, n=13, a0=1.35, cap=(0.138, 0.152, 0.148)); tg(hp(0, 0.08, 0.2), (0, 0.75, 0.9), 0.32, 0.09, HAIR, part=m.hair, bend=V((0, 0.6, -1)), bendk=1.2); [tg(hp(0.03 * k, -0.12, -0.13), (0.08 * k, -0.2, -1), 0.14, 0.03, HAIR, part=m.hair) for k in (-1, 0, 1)]
    for s, x in SIDES:
        # horns: out from the brow, down and round, the tips turned up again
        hornat(m, [hp(0.08 * s, -0.06, 0.14), hp(0.34 * s, -0.1, 0.24), hp(0.5 * s, -0.12, 0.0), hp(0.3 * s, -0.24, -0.1)], 0.085, pid=CLAW, sides=9) if 0 else pipe(m, [curve_([hp(0.07 * s, -0.05, 0.14), hp(0.28 * s, -0.02, 0.3), hp(0.52 * s, -0.04, 0.24), hp(0.58 * s, -0.12, 0.0), hp(0.42 * s, -0.22, -0.1), hp(0.34 * s, -0.28, 0.0)], i / 17) for i in range(18)], lambda t: 0.08 * (1 - 0.9 * t ** 1.6) * (1 + 0.05 * math.sin(60 * t)), CLAW, 'head', sides=9)
        wings(m, s, x, [(1.5, 0.12, 0.42), (1.75, 0.16, -0.45), (1.35, 0.2, -1.15), (0.75, 0.22, -1.55), (0.2, 0.22, -1.6)], (0.04, 0.08, -0.6), arm=FUR, r=0.09, claw=CLAW)
        m.cuff(f'lowerarm.{x}', 0.45, 1.0, 0.025, 0.035, LEATHER); rings(m, f'lowerarm.{x}', (0.45, 0.72, 0.98), 0.03, 0.045, 0.02, TRIM); m.cuff(f'upperleg.{x}', 0.05, 1.0, 0.035, 0.06, CLOTH, sides=15); m.cuff(f'lowerleg.{x}', -0.05, 0.4, 0.07, 0.04, CLOTH, sides=15); rings(m, f'lowerleg.{x}', (0.12, 0.42), 0.05, 0.05, 0.025, TRIM); m.cuff(f'lowerleg.{x}', 0.5, 0.96, 0.05, 0.1, FIN, sides=15)
        c, d, r = m.on(f'lowerleg.{x}', 0.8); [tg(c + V((r * 0.9 * math.sin(a), r * 0.9 * math.cos(a), 0)), (0.5 * math.sin(a), 0.5 * math.cos(a), -1), 0.24, 0.08, FIN, f'lowerleg.{x}', flat=0.5, rings=4) for a in np.linspace(0, 6.28, 9)[:-1]]
        # a warglaive: two curved blades back to back about the grip, green fire along the edge
        hl = N.slot(x); N.haft(m.bits, hl, -0.18, 0.18, 0.03, LEATHER, f'hand.{x}'); m.ball(hl(-0.05, 0, 0), (0.06, 0.06, 0.06), TRIM, f'hand.{x}', g=1)
        for q in (1, -1):
            B = [(-0.05 * q, 0.2 * q, 0.13 * q), (-0.02 * q, 0.32 * q, 0.34 * q), (0.06 * q, 0.42 * q, 0.6 * q), (0.24 * q, 0.52 * q, 0.86 * q), (0.56 * q, 0.62 * q, 1.06 * q)]; m.blade(hl, B, METAL, side=x, th=0.028); m.blade(hl, [((a + b_) / 2 + 0.03 * q, b_ + 0.045 * q, y) for a, b_, y in B[:-1]] + [(B[-1][0], B[-1][1] + 0.05 * q, B[-1][2] + 0.03 * q)], GEM, side=x, th=0.036)
    hooves(m, 1.2); m.belt(0.1, 0.13, LEATHER, th=0.05); f = m.front(0, HP.z + 0.1) or HP; m.ball(f + V((0, -0.06, 0)), (0.1, 0.04, 0.085), TRIM, 'hips', g=0.9); N.panel(m.bits, [f + V((0, -0.07 - 0.06 * t, -0.04 - 0.62 * t)) for t in np.linspace(0, 1, 6)], 0.2, 0.025, TUNIC, 'hips', taper=0.15); [N.panel(m.bits, [p + q * (0.04 + 0.08 * t) + V((0, 0, -0.42 * t)) for t in np.linspace(0, 1, 5)], 0.17, 0.022, TUNIC, 'hips', taper=0.3) for p, q in (m.at(a, HP.z + 0.08) for a in (-1.5, 1.5, 3.1)) if p is not None]
    flap(m, idle=4, run=9, hit=12, chop=16, fall=40)
    def paint(b):
        c = ((38, 32, 52), (92, 82, 112), (146, 134, 164)); sk = C3(b, c, 5.0); sk = muscle(b, m, sk, rgb(*c[0]), 0.5); w = (b.z > SP.z) & (b.z < HD.z) & (b.front > -0.1); u = b.z - CH.z
        ink = np.maximum(gauss(np.abs(b.ax - 0.13 - 0.1 * np.sin(u * 9 + 1.2)), 0.02) * w, gauss(np.abs(b.ax - 0.3 - 0.07 * np.sin(u * 14)), 0.018) * w); ink = np.maximum(ink, gauss(np.abs(np.mod(b.ax * 3.4 + 0.9 * u, 1) - 0.5), 0.07) * (b.ax > 0.42) * (b.ax < 0.95)); sk = mix(sk, rgb(70, 255, 60), np.clip(ink * 1.3, 0, 1) * 0.95)
        web = mix(rgb(30, 8, 22), rgb(140, 28, 54), ss(0.0, 0.9, b.g)) * (0.75 + 0.35 * b.noise(5.0)) * b.occ; tr = C3(b, ((34, 16, 20), (88, 46, 46), (140, 86, 76)), 3.5); gd = MT(b, (110, 66, 20), (244, 190, 92))
        return b.layer(sk, ((LEGS, np.where(b.z > bh('lowerleg.l').z - 0.18, tr, sk)), (HEAD, facepaint(b, m, sk, rgb(50, 36, 70), rgb(90, 60, 100))), (HAIR, HR3(b, ((8, 8, 18), (30, 28, 50), (84, 82, 120)))), (LEATHER, C3(b, ((24, 14, 18), (66, 42, 44), (116, 84, 78)))), (CLOTH, tr), (TUNIC, mix(C3(b, ((70, 30, 14), (156, 86, 40), (216, 150, 84))), gd, ss(0.1, 0.05, b.g) * 0.8)), (TRIM, gd), (FIN, b.fur(rgb(70, 56, 52), rgb(162, 144, 134), rgb(232, 220, 208))), (FUR, C3(b, ((40, 34, 48), (104, 94, 116), (170, 160, 182)))), (WING, web), (CLAW, b.horn(rgb(30, 26, 30), rgb(96, 86, 84), rgb(180, 168, 156))), (METAL, mix(MT(b, (24, 60, 40), (120, 200, 130)), rgb(90, 255, 80), 0.25)), (GEM, mix(rgb(40, 230, 40), rgb(190, 255, 130), b.g)), (EYE, rgb(130, 255, 90) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM], strength=0.8)


@form
def supremus():
    m = Man(KK, OUT, 'Supremus', leg=2.0, sh=0.8, arm=1.8, w=1.0, ak=0.8, lk=0.8, hk=1.0, fk=1.0, bend={'chest': 10, 'head': -8}, wide=2.4, spine=1.2); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD; rng = np.random.default_rng(5)
    def rock(c, r, bone, pid=METAL, seed=0, cut=0.16, n=10):      # a boulder: a ball with its sides knocked flat
        r_ = np.random.default_rng(seed); vs, fs = [], []; P = [r_.normal(size=3) for _ in range(9)]; P = [p / np.linalg.norm(p) for p in P]; rows = 7
        for i in range(rows + 1):
            e = -math.pi / 2 + math.pi * i / rows
            for j in range(n): a = 6.283 * (j + 0.5 * (i % 2)) / n; d = np.array((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))); k = min([1.0] + [(1 - cut) / max(float(d @ p), 0.01) for p in P if d @ p > 1 - cut]); vs.append(V(c) + V((d[0] * r[0] * k, d[1] * r[1] * k, d[2] * r[2] * k)))
        for i in range(rows):
            for j in range(n): o = i % 2; A, B_, C, D = i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j; fs += [(A, B_, D), (B_, C, D)] if not o else [(A, B_, C), (A, C, D)]
        m.bits.add(vs, fs, pid, [0.5 + 0.5 * i / rows for i in range(rows + 1) for _ in range(n)], bone)
    z = CH.z
    # no head: a brow of stone low between the shoulders, two eyes, a mouth of fire torn across the breast
    rock((0, 0.08, z + 0.12), (0.62, 0.46, 0.46), 'chest', seed=1); rock((0, -0.3, z + 0.34), (0.34, 0.2, 0.14), 'head', PLATE, 2); [rock((0.34 * s, -0.1, z + 0.36), (0.3, 0.34, 0.24), 'chest', PLATE, 3 + s) for s in (1, -1)]; [m.ball((0.11 * s, -0.46, z + 0.24), (0.06, 0.04, 0.032), EYE, 'head', rot((0, 1, 0), 0.35 * s), 1) for s in (1, -1)]
    m.ball((0, -0.36, z + 0.0), (0.27, 0.12, 0.13), GLOW, 'chest', g=1); [tg((0.075 * k, -0.45, z + 0.13), (0, 0, -1), 0.16, 0.05, PLATE, 'chest', sides=5, rings=3) for k in (-2.5, -1.5, -0.5, 0.5, 1.5, 2.5)]; [tg((0.08 * k, -0.44, z - 0.13), (0, 0, 1), 0.14, 0.05, PLATE, 'chest', sides=5, rings=3) for k in (-2, -1, 0, 1, 2)]; rock((0, -0.26, z - 0.22), (0.36, 0.2, 0.13), 'chest', PLATE, 7)
    # the fire that holds it, and what hangs in it
    c = V((0, 0.02, SP.z - 0.02)); [tg(c + V((0.12 * math.sin(a), 0.1 * math.cos(a), 0.0)), (0.2 * math.sin(a), 0.2 * math.cos(a), 1), 0.5, 0.15, GLOW, 'spine', rings=5) for a in np.linspace(0, 6.28, 6)[:-1]]; rock((0, 0, HP.z + 0.1), (0.34, 0.28, 0.2), 'hips', seed=8); [rock((0.2 * s, 0.05, SP.z + 0.08), (0.12, 0.12, 0.1), 'spine', PLATE, 9 + s) for s in (1, -1)]
    for s, x in SIDES:
        ua, ue, la, ha, he = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'), bh(f'lowerarm.{x}'), bh(f'hand.{x}'), bt(f'hand.{x}'); ul, ll, f = bh(f'upperleg.{x}'), bh(f'lowerleg.{x}'), bh(f'foot.{x}')
        rock(ua + V((0.06 * s, 0.04, 0.22)), (0.44, 0.44, 0.36), 'chest', PLATE, 20 + s); [tg(ua + V((dx * s, dy, 0.42)), (0.5 * s, dy, 1), L, 0.17, PLATE, 'chest', sides=5, rings=4) for dx, dy, L in ((0.0, 0.0, 0.5), (0.22, 0.12, 0.42), (0.1, -0.2, 0.36))]; tg(ua + V((0.12 * s, 0, -0.02)), (s, 0, 0), 0.6, 0.12, GLOW, f'upperarm.{x}', sides=6, rings=5, profile=lambda t: 1 - 0.3 * abs(2 * t - 1)); rock(ua.lerp(ue, 0.62), (0.21, 0.21, 0.2), f'upperarm.{x}', seed=24 + s)
        mid = la.lerp(ha, 0.55); rock(mid, (0.36, 0.33, 0.31), f'lowerarm.{x}', seed=30 + s); [tg(mid + V((0.1 * k * s, 0.12, 0.2)), (-0.2 * s, 0.5, 1), 0.34, 0.13, PLATE, f'lowerarm.{x}', sides=5, rings=4) for k in (-1, 1)]; ring(m.bits, la.lerp(ha, 0.98), V((s, 0, 0)), 0.2, 0.1, 0.07, GLOW, f'lowerarm.{x}', sides=10)
        rock(ha.lerp(he, 0.6), (0.27, 0.31, 0.21), f'hand.{x}', PLATE, 34 + s); [tg(he + V((0.12 * s, 0.17 * (k - 1), -0.02)), (s, 0.1 * (k - 1), -0.45), 0.46, 0.15, CLAW, f'hand.{x}', sides=6, rings=5) for k in range(3)]; tg(ha.lerp(he, 0.6) + V((0, -0.28, -0.05)), (0.6 * s, -0.7, -0.4), 0.36, 0.13, CLAW, f'hand.{x}', sides=6, rings=5)
        rock(ul.lerp(ll, 0.5), (0.25, 0.27, 0.28), f'upperleg.{x}', seed=40 + s); tg(ll + V((0, 0, 0.12)), (0, 0, -1), 0.34, 0.14, GLOW, f'lowerleg.{x}', sides=6, rings=4, profile=lambda t: 1); rock(V((ll.x, ll.y + 0.02, ll.z * 0.5 + 0.06)), (0.32, 0.33, 0.34), f'lowerleg.{x}', PLATE, 44 + s); rock(V((f.x, f.y - 0.1, 0.13)), (0.33, 0.36, 0.17), f'foot.{x}', seed=48 + s); [tg((f.x + 0.19 * (k - 1), f.y - 0.36, 0.14), (0.12 * (k - 1), -1, -0.18), 0.34, 0.15, CLAW, f'toes.{x}', sides=6, rings=4) for k in range(3)]
    COATS = {'supremus': (((4, 10, 18), (24, 42, 56), (72, 98, 110)), ((230, 150, 50), (70, 190, 190)), ((16, 120, 130), (240, 210, 130)), (190, 255, 250)), 'doomfire': (((16, 8, 8), (62, 40, 36), (120, 88, 76)), ((255, 90, 10), (255, 214, 70)), ((255, 90, 10), (255, 236, 120)), (255, 236, 90))}
    def paint(b, C):
        rk = b.hide(rgb(*C[0][0]), rgb(*C[0][1]), rgb(*C[0][2]), 2.6) * b.occ; v = np.maximum(ss(0.024, 0.008, np.abs(b.noise(2.3, 2, 8) - 0.5)), ss(0.014, 0.005, np.abs(b.noise(3.6, 2, 5) - 0.5)) * 0.8); lava = mix(rgb(*C[1][0]), rgb(*C[1][1]), b.noise(1.6, 2, 3)); st = mix(rk, lava, v); gl = mix(rgb(*C[1][0]), rgb(*C[1][1]), b.g); return b.layer(st, ((METAL, st), (PLATE, mix(rk * 0.9, lava, v * 0.7)), (CLAW, mix(rgb(*C[2][0]), rgb(*C[2][1]), ss(0.1, 0.9, b.g))), (GLOW, gl), (EYE, rgb(*C[3]) * one(b))))
    def every(b): K.save_tex(paint(b, COATS['doomfire']), f'{OUT}/{FORM}-doomfire_texture.png'); return paint(b, COATS['supremus'])
    N.finish(FORM, [m.bits.build(smooth=False)], every, glow=[EYE, GLOW, CLAW], strength=0.5)

@form
def reliquary():
    # a stone head with four faces hung in the middle of a wheel of ice: on its own rig, the wheel turned by `ring`
    import outfliers as OF; from outfliers import Own, merge, sm, rot; OF.OUT = OUT; done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k))      # (the clips are keyed before the export)
    C = V((0, 0, 1.95)); B = [('hips', C - V((0, 0, 0.3)), C, 'root'), ('head', C, C + V((0, 0, 0.6)), 'hips'), ('ring', C + V((0, 0.05, 0)), C + V((0, 0.6, 0)), 'hips')]
    KH = 1.35; turn = lambda q, p: C + KH * V((p[0] * math.cos(q) - p[1] * math.sin(q), p[0] * math.sin(q) + p[1] * math.cos(q), p[2])); Q = [math.pi / 2 * k + 0.5 for k in range(4)]
    def flesh(bl_, tb):
        bl = lambda c, r, *a, **k: bl_(c, r * KH, *a, **k)
        bl(C, 0.5, 1.05, 1.05, 1.0)
        for q in Q:
            f = lambda *p: turn(q, p); r = rot((0, 0, 1), q)
            bl(f(0, -0.4, 0.3), 0.2, 1.7, 0.75, 0.9, rot=r); bl(f(0, -0.52, 0.17), 0.09, 2.9, 0.8, 0.75, rot=r); bl(f(0, -0.62, 0.0), 0.075, 0.95, 1.2, 1.9, rot=r); bl(f(0, -0.66, -0.07), 0.075, 1.35, 1, 0.8, rot=r); bl(f(0, -0.46, -0.42), 0.16, 1.35, 0.95, 0.9, rot=r)
            for s in (1, -1): bl(f(0.24 * s, -0.47, -0.06), 0.13, 1.1, 0.8, 0.95, rot=r); bl(f(0.15 * s, -0.6, 0.08), 0.085, 1.2, 0.9, 0.6, rot=r, neg=True, stiff=4)
            bl(f(0, -0.6, -0.25), 0.115, 1.7, 0.9, 0.85, rot=r, neg=True, stiff=4)
    o = Own('reliquary', B, flesh, soft=['head'], pos=0.1, voxel=0.03, ratio=0.12, ao=0.4); tg = o.tg
    for q in Q:
        f = lambda *p: turn(q, p); r = rot((0, 0, 1), q); o.ball(f(0, -0.44, -0.25), (0.23, 0.135, 0.15), MOUTH, 'head', r, 0, 12, 8)
        [tg(f(0.05 * k, -0.555 + 0.012 * k * k, -0.17 if j else -0.34), (0, 0, -1 if j else 1), 0.088, 0.046, BONE, 'head', rings=3, sides=5) for k in range(-3, 4) for j in (0, 1)]
        for s in (1, -1): o.ball(f(0.15 * s, -0.5, 0.075), (0.084, 0.068, 0.04), EYE, 'head', r, 1, 10, 6)
        for i in range(4):        # locks of stone hair where two faces meet
            for j in range(3): p = f(0.44 + 0.03 * j, -0.44 + 0.07 * (j - 1), 0.46 - 0.24 * i); tg(p, (0.12 * (j - 1), 0.1, -1), 0.48, 0.115, HAIR, 'head', rings=5, sides=6, bend=turn(q, (1, -1, 0)) - C, bendk=0.5)
    rnd = np.random.default_rng(5); n = 17
    for k in range(n):
        a = math.tau * k / n + 0.1; y = 0.12 * (-1) ** k + 0.1; L = 1.5 + 0.28 * rnd.random() + 0.12 * (k % 3 == 0); w = 0.13 + 0.05 * (k % 3 == 0); d = V((math.cos(a), 0, math.sin(a))); e = V((-math.sin(a), 0, math.cos(a))); bd = 0.3 * (rnd.random() - 0.4)
        P = [C + V((0, y, 0)) + d * (0.5 + (L * 0.95 - 0.5) * t) + e * bd * t * t + V((0, -0.22 * t * t * (1 if k % 2 else -0.4), 0)) for t in np.linspace(0, 1, 6)]; o.path(P, [w * 0.6, w * 0.8, w * 0.95, w, w * 1.02, w * 0.95], GEM, 'ring', sides=6)
        dd = (P[-1] - P[-2]).normalized(); K.lathe(o.bits, P[-1] - dd * 0.03, dd, [(0, w * 0.9), (0.02, w * 1.18), (0.16, w * 1.1), (0.3 + 0.1 * (k % 2), 0.0)], FIN, 'ring', sides=6)
    for k in range(14): a = math.tau * k / 14; d = V((math.cos(a), 0, math.sin(a))); tg(C + V((0, 0.16, 0)) + d * 0.55, d, 0.62 + 0.14 * (k % 2), 0.2, GLOW, 'ring', rings=4, flat=0.4)
    def paint(p):
        st = p.hide(rgb(4, 9, 14), rgb(20, 38, 48), rgb(66, 96, 104), 5.0) * p.occ; st = mix(st, rgb(10, 20, 30), ss(0.62, 0.7, p.noise(9.0, 2, 6)) * 0.5); ice = mix(rgb(8, 40, 130), rgb(28, 116, 214), p.noise(5.0, 2, 3)); ice = mix(ice, rgb(110, 200, 250), ss(0.6, 0.66, p.noise(12.0, 2, 5)) * 0.5)
        return p.layer(st, ((HAIR, mix(rgb(8, 18, 24), rgb(56, 92, 98), p.g)), (MOUTH, rgb(4, 8, 12) * one(p)), (BONE, p.horn(rgb(50, 90, 100), rgb(140, 180, 180), rgb(210, 236, 232))), (GEM, ice), (FIN, mix(p.metal(rgb(44, 66, 84), rgb(206, 232, 236)), rgb(110, 210, 255), ss(0.6, 0.2, p.g) * 0.5)), (GLOW, mix(rgb(70, 190, 255), rgb(214, 246, 255), p.g) * one(p)), (EYE, rgb(130, 230, 255) * one(p))))
    o.paint(paint, glow=(GLOW, EYE, GEM), strength=0.5)
    spin = lambda t, k=1, off=0.0: {'ring': ([((0, 1, 0), math.radians(360.0 / n * 2 * t * k + off))], None)}
    idle = lambda t: merge(spin(t), {'hips': ([], (0, 0, 0.07 * math.sin(math.tau * t))), 'head': ([((0, 0, 1), math.radians(90 * t))], None)})
    run = lambda t: merge(spin(t, 3), {'hips': ([((1, 0, 0), math.radians(8))], (0, 0, 0.06 * math.sin(math.tau * t))), 'head': ([((0, 0, 1), math.radians(90 * t))], None)})
    def bite(t): w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge(spin(t, 2, 50 * h), {'hips': ([((1, 0, 0), math.radians(-14 * w + 18 * h))], (0, 0.25 * w - 0.5 * h, 0.12 * w)), 'head': ([((1, 0, 0), math.radians(-12 * w + 16 * h))], None)})
    hit = lambda t: merge(spin(t, 0, -18 * math.sin(math.pi * sm(t))), {'hips': ([((1, 0, 0), math.radians(-12 * math.sin(math.pi * sm(t))))], (0, 0.16 * math.sin(math.pi * sm(t)), 0))})
    def death(t): k = sm(t / 0.7) ** 1.6; return merge(spin(t, 1, 0), {'hips': ([((1, 0, 0), math.radians(-78 * k))], (0, 0, -1.6 * k)), 'head': ([((0, 0, 1), math.radians(40 * k))], None)})
    o.clips(idle, run, bite, hit, death); N.finish = fin; [fin(*a, **k) for a, k in done]



if __name__ == '__main__': FORMS[sys.argv[-1]]()
