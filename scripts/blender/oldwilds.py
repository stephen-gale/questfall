# The old world's wild folk, made again to WoW's own proportions (Steve, 2026-12-23: every older mob held against a large picture of
# its own). oldhoof.py has those on four legs.
#
#   satyr            Bleakheart Satyr: red, brown pelt over shoulders and goat legs, a beard to the breastbone, ringed horns swept back
#   satyrcaster      Xavian Hellcaller: grey-white, a violet pelt, a red belt set with steel, an olive cloth
#   satyrrogue       Bleakheart Trickster: white, a magenta pelt, a yellow belt, a red cloth
#   succubus         Succubus: a dark bob, small ringed horns, bat's wings, a carved corset, plated shins on hooves, a whip
#   nagacaster       Wrathtail Sorceress: slim and teal, an orange fin on spines from brow to tail, a banded tail, a short staff
#   banshee          Wailing Banshee: green hair blown up and back, hanging sleeves, a jewelled belt, a wide pale gown to nothing
#   nightelf         Teldrassil / Darnassus Sentinel: silver breastplate and shoulders, violet leggings, a three-bladed glaive
#   nightelfdruid    a druid of the Cenarion Circle: green hair to the waist under a brown hood, a brown robe, a leafed staff
#   harpy            Witchwing Harpy: pale, black feathers on wings, crest, tail and shins, long black talons
#   harpycaster      Windfury Wind Witch / Witchwing Windcaller: blue and teal wings raised, a gold collar, belt and anklets
#
#   python scripts/blender/oldwilds.py <KayKit Adventurers dir> <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oldfolk import *
from oldfolk import FORMS as _C, gown_, boots, laces, buckle, stave, hoodcap, sleeves, front_panel, collar
from karafolk import goatlegs, muscle
from ulduarfolk import LADY
from outhalls import hooves, wings
import bpy
_C.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
QUILL, COVERT, SHANK, SCALE = 34, 35, 36, 37

def lady(name, **q): m = Man(KK, OUT, name, **{**LADY, **q}); m.w_ = {**LADY, **q}['w']; return m
def rekey(clip, fn, step=2):      # these bones' own turns in the clip taken out and fn's put in
    act = bpy.data.actions[clip]; bag = act.layers[0].strips[0].channelbags[0]; names = set(fn(0.3))
    for fc in [fc for fc in bag.fcurves if fc.data_path.endswith('rotation_quaternion') and any(f'"{n}"' in fc.data_path for n in names)]: bag.fcurves.remove(fc)
    O.key(clip, fn, step)
def ghost(m, painter, glow=(EYE,), strength=0.8):      # the whole of it seen through, but what glows
    parts = [m.body, m.headm] + m.legs + m.extra + [p.build() for p in (m.bits, m.hair) if p.verts]; tex = f'{K.OUT}/{FORM}_texture.png'
    K.save_tex(painter(N.Brush(K.bake(parts))), tex); K.materials(FORM, parts, tex, {'_ghost': ([i for i in range(1, 60) if i not in glow], 0, 0.85), '_glow': (list(glow), strength, None)}); K.strip_attrs(parts); print('TRIS', sum(K.tris(o) for o in parts)); K.export([K.join(parts, FORM.capitalize())], FORM)
def tailbones(TL, name='tail', par='hips'):
    def bones(eb):
        p = eb[par]; h = p.head.copy()
        for i in range(len(TL) - 1): a = eb.new(f'{name}_{i}'); a.head = V((h.x + TL[i][0], h.y + TL[i][1], TL[i][2] * h.z)); a.tail = V((h.x + TL[i + 1][0], h.y + TL[i + 1][1], TL[i + 1][2] * h.z)); a.parent = p; p = a
    return bones
def quill(m, p, d, L, w, pid, bone, n=(0, 1, 0), th=0.011, blunt=0.8, g=1.0):      # one feather: flat, with a rib, its tip the paler end
    p, d, n = V(p), V(d).normalized(), V(n).normalized(); q = d.cross(n).normalized(); P = [(0, 0.16), (0.25, 0.42), (blunt, 0.5), (0.95, 0.24)]
    vs = [p + d * L * t + q * w * e for t, e in P] + [p + d * L] + [p + d * L * t - q * w * e for t, e in P[::-1]]; k = len(vs); mid = [p + d * L * 0.3, p + d * L * 0.75]
    gs = [t for t, _ in P] + [1] + [t for t, _ in P[::-1]]; m.bits.add(vs + [mid[0] + n * th, mid[1] + n * th, mid[0] - n * th, mid[1] - n * th], [f for a, b, fl in ((k, k + 1, 0), (k + 2, k + 3, 1)) for f in (lambda F: [x[::-1] for x in F] if fl else F)([(0, 1, a), (1, 2, b, a), (2, 3, b), (3, 4, b), (4, 5, b), (5, 6, b), (6, 7, a, b), (7, 8, a), (8, 0, a)])], pid, [q_ * g for q_ in gs] + [0.35, 0.7, 0.35, 0.7], bone)
def elf(m, k=1.08, eye=(0.026, 0.011, 0.014), ear=1.0, **q): visage(m, k, female=True, **{'brow': 0.55, 'jaw': 0.82, 'eye': eye, **q}); [m.tg(m.hp(0.12 * s, 0.0, 0.01), (0.8 * s, 0.45, 0.8), 0.36 * ear, 0.06, HEAD, flat=0.32, rings=7, sides=7, profile=lambda t: 0.6 + 0.9 * t - 1.5 * t ** 2.2) for s in (1, -1)]
def waist(b, m, sk, dark, k=0.5):      # the skin of a trunk: darker round its sides and under the breast, a line down the middle, the navel
    z = b.z; on = (z < m.CH.z + 0.05) & (z > m.HP.z - 0.05); l = np.clip(ss(0.09, 0.19, b.ax) * 0.8 + ss(0.016, 0.004, b.ax) * 0.4 + ss(0.1, 0.0, m.CH.z - 0.02 - z) * 0.7 + ss(0.024, 0.01, np.hypot(b.x, z - m.HP.z - 0.24)) * (b.y < 0), 0, 1); return mix(sk, dark * b.occ, l * k * on)
def cups(m, pid, r=(0.112, 0.075, 0.1)): f = m.front(0, m.CH.z + 0.06) or m.CH; [m.ball(f + V((0.092 * s, 0.03, 0.0)), r, pid, 'chest', g=0.7) for s in (1, -1)]; N.girdle(m.bits, m.btree, m.CH.z - 0.02, 0.0, 0.05, 0.018, pid, 'chest', far=0.4)


# ---- Satyrs ----
def satyr_(name, sk, fu, belt, cloth, face, horn=((40, 34, 66), (104, 94, 140), (178, 170, 208)), eye=(255, 220, 90), big=1.0):
    TL = [(0, 0.14, 1.04), (-0.12, 0.42, 0.86), (-0.32, 0.55, 0.52), (-0.5, 0.7, 0.4), (-0.72, 0.8, 0.46)]
    m = Man(KK, OUT, name, leg=3.4, sh=0.42, arm=1.62, w=1.1 * big, ak=0.98, lk=1.02, hk=1.5, fk=0.72, waist=0.74, toes=0, fingers=3, wide=1.5, digi=0.9, hump=0.5, bend={'spine': 4, 'chest': 8, 'head': -12}, bones=tailbones(TL)); m.w_ = 1.1; tg, HP, SP, CH, HD = unpack(m); hp = None
    visage(m, 1.2, at=(0, -0.08, 0.17), brow=1.05, jaw=1.0, eye=(0.024, 0.009, 0.013), nose=1.1); hp = m.hp
    mane(m, 0.42, 0.075, n=11, a0=1.1, cap=(0.134, 0.15, 0.14)); [tg(hp(0.045 * j, -0.13 + 0.012 * abs(j), -0.1 - 0.01 * i), (0.16 * j, -0.32 + 0.08 * i, -1), 0.56 - 0.1 * abs(j) - 0.1 * i, 0.085, HAIR, part=m.hair, flat=0.5, rings=7, bend=V((0, 0.3, -0.3)), bendk=0.4) for i in (0, 1) for j in (-2, -1, 0, 1, 2)]
    [tg(hp(0.03 * s, -0.16, -0.055), (0.8 * s, -0.2, -0.7), 0.16, 0.04, HAIR, part=m.hair, flat=0.6) for s in (1, -1)]
    for s, x in SIDES:
        P = [hp(0.055 * s, -0.05, 0.12), hp(0.075 * s, -0.08, 0.27), hp(0.12 * s, -0.03, 0.4), hp(0.25 * s, 0.1, 0.5), hp(0.42 * s, 0.22, 0.5), hp(0.52 * s, 0.28, 0.44)]; pipe(m, [curve_(P, i / 35) for i in range(36)], lambda t: 0.064 * (1 - 0.85 * t ** 1.7) * (0.86 + 0.34 * (1 - (t * 7) % 1)), CLAW, 'head', sides=8)
        tg(hp(0.12 * s, 0.0, 0.0), (1.0 * s, 0.35, 0.55), 0.36, 0.08, HEAD, flat=0.35, rings=7, profile=lambda t: 0.6 + 0.9 * t - 1.5 * t ** 2.2)
        u = bh(f'upperarm.{x}')      # the pelt over his shoulders, a fringe of it hanging behind each arm to the wrist
        for i in range(3):
            for j in range(7): a = -1.5 + 3.0 * j / 6; tg(u + V((s * (-0.1 + 0.1 * i), 0.18 * math.sin(a), 0.2 * math.cos(a) - 0.03 * i)), (0.85 * s, 0.5 * math.sin(a), 0.3 - 0.45 * i), 0.24, 0.12, FUR, 'chest' if i == 0 else f'upperarm.{x}', part=m.hair, flat=0.45, rings=5, bend=V((0, 0, -1)), bendk=0.8)
        for bn, ts in ((f'upperarm.{x}', (0.55, 0.8)), (f'lowerarm.{x}', (0.05, 0.25, 0.45, 0.65))):
            for t in ts: c, d, r = m.on(bn, t); [tg(c + V((0, math.sin(a), math.cos(a))) * r * 0.85, d * 0.7 + V((0, math.sin(a), math.cos(a))) * 0.75, 0.26, 0.085, FUR, bn, part=m.hair, flat=0.45, rings=4) for a in (0.0, 0.7, 1.5)]
    for k in range(9): a = -1.3 + 2.6 * k / 8; p = m.at(a, HD.z - 0.06)[0]; p is not None and tg(p, (0.8 * math.sin(a), -0.3, -1), 0.2, 0.11, FUR, 'chest', part=m.hair, flat=0.45, rings=5)
    goatlegs(m, 1.05); hooves(m, 1.25); m.claws(0.13, 0.036, n=3, spread=0.15); m.belt(0.05, 0.12, LEATHER, th=0.035)
    for k in (-1, 1, -2.6, 2.6): p, q = m.at(0.42 * k, HP.z + 0.11); p is not None and (m.ball(p + q * 0.05, (0.062, 0.03, 0.07) if abs(k) < 2 else (0.05, 0.035, 0.065), METAL, 'hips', rot((0, 0, 1), 0.42 * k), 0.8, 6, 5), m.ball(p + q * 0.075, 0.026, LEATHER, 'hips', g=1))
    f = m.front(0, HP.z + 0.04) or HP; N.panel(m.bits, [f + V((0, -0.05 - 0.05 * t, 0.03 - 0.34 * t)) for t in np.linspace(0, 1, 6)], 0.16, 0.02, CLOTH, 'hips', taper=0.3)
    P = [HP + V((TL[i][0], TL[i][1], (TL[i][2] - 1) * HP.z)) for i in range(5)]; pipe(m, [curve_(P, i / 15) for i in range(16)], lambda t: 0.055 * (1 - 0.5 * t), FUR, [f'tail_{i}' for i in range(4)], sides=7); [tg(P[-1], (-1, 0.5 * math.sin(a), 0.5 * math.cos(a)), 0.2, 0.07, FUR, 'tail_3', part=m.hair) for a in np.linspace(0, 6.28, 6)[:-1]]
    for c, a, k in (('Idle', 9, 1), ('Running_A', 14, 1), ('Hit_A', 14, 0.5), ('Death_A', 6, 0.5)): O.key(c, lambda t, a=a, k=k: {f'tail_{i}': ((0, 0, 1), a * (0.5 + 0.3 * i) * O.S(t, k, -0.12 * i)) for i in range(4)})
    def paint(b):
        rd = muscle(b, m, C3(b, sk, 3.0), rgb(*sk[0]), 0.42); fr = HR3(b, fu)
        return b.layer(rd, ((LEGS, fr), (HEAD, facepaint(b, m, rd, rgb(*face), rgb(*sk[0]))), (HAIR, fr), (FUR, fr), (LEATHER, C3(b, belt)), (CLOTH, mix(C3(b, cloth), rgb(*cloth[0]), ss(0.03, 0.01, np.abs(np.abs(b.x) - 0.03)) * 0.6)), (METAL, MT(b, (70, 68, 96), (196, 196, 220))), (CLAW, b.horn(*[rgb(*c) for c in horn])), (EYE, rgb(*eye) * one(b))))
    m.paint(FORM, paint, strength=0.6)
@form
def satyr(): satyr_('Satyr', ((104, 12, 26), (204, 44, 62), (248, 116, 118)), ((36, 18, 10), (98, 60, 34), (160, 112, 70)), ((66, 44, 20), (140, 104, 52), (200, 168, 100)), ((84, 74, 58), (164, 150, 122), (212, 202, 176)), (110, 4, 14))
@form
def satyrcaster(): satyr_('Satyrcaster', ((70, 60, 96), (146, 136, 168), (206, 200, 222)), ((34, 12, 84), (88, 42, 178), (146, 96, 234)), ((62, 14, 10), (142, 44, 28), (204, 96, 66)), ((54, 46, 12), (122, 106, 34), (178, 162, 74)), (74, 54, 124))
@form
def satyrrogue(): satyr_('Satyrrogue', ((84, 64, 96), (164, 142, 172), (220, 204, 224)), ((94, 6, 50), (194, 18, 112), (246, 78, 168)), ((84, 60, 14), (178, 142, 40), (232, 204, 96)), ((66, 14, 6), (146, 48, 24), (204, 100, 62)), (130, 20, 74), big=0.96)


# ---- The succubus ----
@form
def succubus():
    TL = [(0, 0.1, 1.04), (0.05, 0.35, 0.85), (0.12, 0.5, 0.45), (0.2, 0.75, 0.16), (0.3, 1.1, 0.14)]; tb = tailbones(TL)
    def bones(eb):
        tb(eb)
        for s, x in SIDES: c = eb['chest'].head.copy(); a = eb.new(f'wing.{x}'); a.head = c + V((0.07 * s, 0.15, 0.2)); a.tail = c + V((0.42 * s, 0.36, 0.72)); a.parent = eb['chest']
    m = lady('Succubus', leg=3.4, digi=0.62, fk=0.62, lk=0.72, w=0.76, wide=1.15, bones=bones); tg, HP, SP, CH, HD = unpack(m)
    elf(m, 1.06, eye=(0.024, 0.01, 0.013), ear=0.55); hp = m.hp; mane(m, 0.24, 0.085, n=11, a0=0.95, cap=(0.142, 0.152, 0.142)); [tg(hp(0.125 * s, -0.075 + 0.05 * j, 0.03), (0.1 * s, -0.1, -1), 0.31, 0.085, HAIR, part=m.hair, flat=0.5, rings=6, profile=lambda t: 0.8 + 0.3 * t if t < 0.8 else 1.6 - t) for s in (1, -1) for j in (0, 1)]
    for s, x in SIDES:
        P = [hp(0.07 * s, -0.07, 0.12), hp(0.1 * s, -0.1, 0.22), hp(0.09 * s, -0.04, 0.33), hp(0.06 * s, 0.03, 0.4)]; pipe(m, [curve_(P, i / 15) for i in range(16)], lambda t: 0.038 * (1 - 0.75 * t) * (1 + 0.16 * abs(math.sin(t * 22))), CLAW, 'head', sides=8)
        wings(m, s, x, [(0.55, 0.06, 0.2), (0.78, 0.09, -0.26), (0.56, 0.07, -0.66), (0.26, 0.04, -0.82)], (0.04, 0.02, -0.34), pid=WING, arm=BONE, r=0.05, claw=CLAW)
        m.cuff(f'lowerarm.{x}', 0.2, 0.95, 0.014, 0.034, LEATHER, sides=12); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.022, 0.03, 0.018, TRIM, f'lowerarm.{x}', sides=12) for t in (0.22, 0.55, 0.92)]; m.shell(s, x, (0.0, 0, 0.0), (0.09, 0.1, 0.05), LEATHER, 0.45)
        [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.012, 0.13, 0.024, SHANK, f'lowerleg.{x}', sides=11, bulge=0.014) for t in np.linspace(0.1, 0.92, 6)]; c, d, r = m.on(f'upperleg.{x}', 0.86); ring(m.bits, c, d, r + 0.008, 0.16, 0.022, SHANK, f'upperleg.{x}', sides=12)
    cups(m, LEATHER, (0.122, 0.082, 0.115)); [cord(m, [m.front(0.0, CH.z - 0.04 + 0.0) or CH, (m.front(0.12 * s, CH.z - 0.03) or CH) + V((0, -0.02, 0)), (m.front(0.17 * s, CH.z + 0.13) or CH) + V((0, -0.01, 0))], 0.018, TRIM, 'chest', n=9, sides=5) for s in (1, -1)]
    hooves(m, 0.82); m.claws(0.1, 0.022, n=3, spread=0.07); m.belt(0.02, 0.05, TRIM, th=0.024)
    P = [HP + V((TL[i][0], TL[i][1], (TL[i][2] - 1) * HP.z)) for i in range(5)]; Q = [curve_(P, i / 19) for i in range(20)]; pipe(m, Q, lambda t: 0.05 * (1 - 0.75 * t), SHANK, [f'tail_{i}' for i in range(4)], sides=7); [tg(Q[i], (0, 0.5, 0.9), 0.1, 0.03, CLAW, f'tail_{min(3, i // 5)}', rings=3) for i in range(3, 18, 2)]; tg(Q[-1], (0.2, 1, 0.1), 0.16, 0.08, SHANK, 'tail_3', flat=0.35, profile=lambda t: 1 - t)
    hl = m.staff(-0.12, 0.16, 0.022, LEATHER); W = [hl(0, 0.14, 0), hl(0.02, 0.4, 0.03), hl(0.15, 0.6, 0.14), hl(0.34, 0.5, 0.3), hl(0.36, 0.2, 0.42), hl(0.2, -0.05, 0.44), hl(0.02, 0.0, 0.4)]; pipe(m, [curve_(W, i / 23) for i in range(24)], lambda t: 0.02 * (1 - 0.7 * t), LEATHER, 'hand.r', sides=6)
    fl = lambda t, a, k: {f'wing.{x}': ((0, 0, 1), s * a * O.S(t, k)) for s, x in SIDES}
    for c, a, k in (('Idle', 7, 1), ('Running_A', 13, 1), ('1H_Melee_Attack_Slice_Diagonal', 22, 0.5), ('Hit_A', 14, 0.5), ('Death_A', 24, 0.25)): O.key(c, lambda t, a=a, k=k: {**fl(t, a, k), **{f'tail_{i}': ((0, 0, 1), a * (0.6 + 0.3 * i) * O.S(t, k, -0.13 * i)) for i in range(4)}})
    def paint(b):
        sk = C3(b, ((92, 34, 84), (178, 104, 158), (232, 172, 212)), 5.0); lt = C3(b, ((22, 14, 26), (62, 44, 64), (118, 92, 112))); a = np.arctan2(b.x, -b.y)
        cor = mix(lt, rgb(150, 116, 84), np.clip(ss(0.02, 0.006, np.abs(np.abs(b.x) - 0.075 - 0.22 * np.abs(b.z - SP.z - 0.05))) * ss(0.2, 0.5, b.front), 0, 1) * 0.8); body = np.where((b.z < CH.z + 0.12) & (b.ax < 0.34), cor, sk); leg = np.where(b.z > HP.z - 0.13 + 0.25 * b.ax, lt, mix(sk, rgb(96, 22, 30) * b.occ, ss(HP.z - 0.45, HP.z - 0.85, b.z)))
        return b.layer(body, ((LEGS, leg), (HEAD, facepaint(b, m, sk, rgb(70, 26, 70), rgb(140, 20, 50))), (HAIR, HR3(b, ((14, 8, 12), (44, 26, 34), (98, 66, 78)))), (LEATHER, lt), (TRIM, MT(b, (84, 56, 40), (206, 164, 116))), (SHANK, C3(b, ((38, 14, 20), (98, 42, 46), (168, 98, 88)))), (WING, mix(C3(b, ((50, 20, 24), (112, 54, 50), (162, 96, 80)), 4.0), rgb(40, 16, 24), 0.25 * (1 - b.g))), (BONE, C3(b, ((44, 20, 24), (96, 48, 46), (156, 98, 84)))), (CLAW, b.horn(rgb(40, 34, 40), rgb(120, 106, 104), rgb(206, 194, 180))), (EYE, rgb(170, 255, 120) * one(b))))
    m.paint(FORM, paint, strength=0.7)


# ---- The naga siren ----
@form
def nagacaster():
    TL = [(0, 0.0, 1.0), (0, 0.0, 0.6), (0, -0.08, 0.22), (0, 0.4, 0.13), (0.05, 0.9, 0.11), (0.25, 1.35, 0.1), (0.6, 1.6, 0.09)]
    m = lady('Nagacaster', leg=2.75, arm=1.5, ak=0.62, lk=0.12, fk=0.12, hk=1.25, w=0.74, waist=0.7, spine=1.12, bend={'spine': 2, 'chest': 4, 'head': -6}, bones=tailbones(TL)); tg, HP, SP, CH, HD = unpack(m)
    visage(m, 1.1, female=True, at=(0, -0.05, 0.22), brow=0.6, jaw=0.75, eye=(0.03, 0.012, 0.016)); hp = m.hp; m.ball(hp(0, 0.04, 0.07), (0.135, 0.155, 0.15), LEGS, 'head', g=0.3, seg=14)
    k_ = HP.z; P0 = [HP + V((0, 0.02, 0.12))] + [V((HP.x + q[0], HP.y + q[1], q[2] * k_)) for q in TL[1:]]; n = 26; P = [curve_(P0, i / (n - 1)) for i in range(n)]; Rr = lambda t: float(np.interp(t, [0, 0.1, 0.25, 0.4, 0.6, 0.8, 1], [0.16, 0.2, 0.225, 0.215, 0.15, 0.085, 0.012])); P = [V((p.x, p.y, max(p.z, Rr(i / (n - 1)) + 0.01))) if i > 7 else p for i, p in enumerate(P)]
    pipe(m, P, Rr, SCALE, ['hips'] + [f'tail_{i}' for i in range(6)], sides=16); [tg(P[-1 - 2 * j], (0.6 + 0.3 * q, 0.6, 0.5 * q + 0.2), 0.34, 0.1, FIN, 'tail_5', flat=0.25) for j in (0, 1) for q in (-1, 0, 1)]
    # the fin: spines out of brow, crown, nape and back, the web between them drawn in at its edge
    S_ = [(hp(0, -0.11, 0.14), (0, -0.1, 1), 0.52, 'head'), (hp(0, -0.02, 0.2), (0, 0.42, 1), 0.72, 'head'), (hp(0, 0.09, 0.18), (0, 0.85, 0.62), 0.66, 'head'), (hp(0, 0.16, 0.06), (0, 1, 0.32), 0.66, 'head'), (CH + V((0, 0.12, 0.26)), (0, 1, 0.22), 0.74, 'chest'), (CH + V((0, 0.13, 0.05)), (0, 1, 0.06), 0.74, 'chest'), (SP + V((0, 0.13, 0.05)), (0, 1, -0.05), 0.7, 'spine'), (HP + V((0, 0.17, 0.0)), (0, 1, -0.12), 0.62, 'hips'), (HP + V((0, 0.2, -0.3)), (0, 1, -0.2), 0.5, 'tail_0')]
    tips = [p + V(d).normalized() * L for p, d, L, _ in S_]; [tg(p, d, L * 1.04, 0.036, LEGS, bn, rings=5) for p, d, L, bn in S_]
    for i in range(len(S_) - 1):
        a, b_, e, f = S_[i][0], S_[i + 1][0], tips[i + 1], tips[i]; c = f.lerp(e, 0.5).lerp(a.lerp(b_, 0.5), 0.36); q = [a, b_, a.lerp(b_, 0.5).lerp(c, 0.55), b_.lerp(e, 0.93), c, a.lerp(f, 0.93)]; o = V((0.012, 0, 0)); F = [(0, 1, 2), (1, 3, 2), (3, 4, 2), (4, 5, 2), (5, 0, 2)]
        m.bits.add([v + o for v in q] + [v - o for v in q], F + [tuple(6 + j for j in t[::-1]) for t in F] + [(u, w, 6 + w, 6 + u) for u, w in ((1, 0), (3, 1), (4, 3), (5, 4), (0, 5))], FIN, [0.05, 0.05, 0.5, 1, 0.9, 1] * 2, S_[i + 1][3] if i != 3 else 'head')
    for s, x in SIDES:      # side fins for ears, one web between three spines
        for j, (d, L) in enumerate((((1, 0.35, 0.75), 0.36), ((1, 0.5, 0.25), 0.4), ((1, 0.6, -0.25), 0.3))): tg(hp(0.12 * s, 0.01, 0.03 - 0.03 * j), (d[0] * s, d[1], d[2]), L, 0.028, LEGS, rings=4); tg(hp(0.11 * s, 0.02, 0.02 - 0.03 * j), (d[0] * s, d[1], d[2] - 0.2), L * 0.75, 0.16, FIN, flat=0.12, rings=5, profile=lambda t: 0.5 + 0.7 * t if t < 0.8 else 2.6 - 2 * t - 0.4)
        wraps_(m, f'upperarm.{x}', 0.62, 0.95, 4, CLOTH); wraps_(m, f'lowerarm.{x}', 0.1, 0.3, 3, CLOTH) if s < 0 else None; [tg(m.on(f'lowerarm.{x}', t)[0] + V((0, 0.06, 0)), (0.6 * s, 1, 0.1), 0.24, 0.09, FIN, f'lowerarm.{x}', flat=0.2) for t in (0.35, 0.65)]
    cups(m, COVERT, (0.105, 0.07, 0.095)); m.claws(0.17, 0.03, n=3, spread=0.12); hl = m.staff(-0.5, 0.45, 0.026, LEATHER); [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.028, 0.035, 0.012, CLOTH, 'hand.r', sides=8) for y in (0.1, 0.16, 0.22, -0.3)]; tg(hl(0, 0.42, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.14, 0.05, GEM, 'hand.r', rings=4)
    for c, a, k in (('Idle', 5, 1), ('Running_A', 13, 1), ('Spellcast_Shoot', 6, 1), ('Hit_A', 8, 0.5), ('Death_A', 5, 0.5)): O.key(c, lambda t, a=a, k=k: {f'tail_{i}': ((0, 0, 1), a * (0.4 + 0.25 * i) * O.S(t, k, -0.13 * i)) for i in range(1, 6)})
    def paint(b):
        sk = C3(b, ((8, 84, 78), (30, 168, 142), (112, 226, 190)), 4.0); a = np.arctan2(b.x, -b.y); seg = np.mod(b.z * 7.5 - 0.55 * np.abs(a) , 1); sc = C3(b, ((8, 74, 92), (22, 152, 176), (92, 220, 220)), 4.0); bel = mix(rgb(18, 150, 166), rgb(150, 250, 200), ss(0.15, 0.8, seg)) * b.occ; bel = mix(bel, rgb(8, 84, 108), ss(0.9, 1.0, seg) * 0.8); tl = mix(sc * (0.82 + 0.3 * np.abs(np.sin(b.z * 26 + a * 7) * np.sin(b.z * 26 - a * 7))), bel, ss(-0.05, 0.3, b.front) * (b.z > 0.12)); tl = mix(tl, sk, ss(HP.z + 0.14, HP.z + 0.2, b.z + 0.25 * np.maximum(0, 0.12 - b.ax)))
        return b.layer(waist(b, m, tl, rgb(8, 84, 78), 0.5), ((LEGS, sk), (SCALE, tl), (HEAD, facepaint(b, m, sk, rgb(10, 80, 90), rgb(120, 30, 40))), (FIN, mix(mix(rgb(206, 40, 10), rgb(250, 128, 20), ss(0.0, 0.5, b.g)), rgb(255, 226, 90), ss(0.55, 1.0, b.g)) * b.occ * (0.86 + 0.18 * b.noise(9.0, 2, 3))), (COVERT, C3(b, ((8, 80, 104), (30, 150, 176), (130, 226, 230)))), (CLOTH, C3(b, ((104, 84, 70), (196, 172, 146), (240, 226, 204)))), (LEATHER, C3(b, ((50, 18, 14), (116, 48, 34), (176, 96, 66)))), (CLAW, b.horn(rgb(10, 90, 84), rgb(60, 190, 160), rgb(180, 255, 220))), (GEM, rgb(60, 230, 255) * one(b)), (EYE, rgb(255, 214, 60) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM], strength=0.6)
def wraps_(m, bone, t0, t1, n, pid): [ring(m.bits, c, (d + V((0.1 * (-1) ** i, 0.1, 0.05))).normalized(), r + 0.01, 0.045, 0.016, pid, bone, sides=11) for i, t in enumerate(np.linspace(t0, t1, n)) for c, d, r in (m.on(bone, t),)]


# ---- The banshee ----
def wind(m, L, w, back, n=5):      # hair blown up and back off the brow, in locks
    hp = m.hp; m.ball(hp(0, 0.035, 0.05), (0.14, 0.155, 0.145), HAIR, 'head', g=0.3, seg=14)
    for i in range(n):
        for j in range(-4, 5):
            u, t = j / 4, i / (n - 1); a = 1.25 * u; p = hp(0.12 * math.sin(a), -0.1 + 0.22 * t, 0.06 + 0.12 * math.cos(a) - 0.05 * t); m.tg(p, (0.8 * math.sin(a), back * (0.5 + 0.8 * t), 1.05 * math.cos(a) + 0.25 - 0.5 * t), L * (0.75 + 0.25 * math.sin(3.1 * j + 1.7 * i) + 0.12 * math.cos(a)), w, HAIR, part=m.hair, flat=0.55, rings=6, sides=5, bend=V((0.4 * math.sin(2.3 * i + j), 0.5, 0.3)), bendk=0.5)
def skirtghost(m, z1, r1, pid, folds, wave, flare=1.0, ragged=True):
    m.skirt(m.HP.z + 0.14, z1, 0.19, r1, pid, wave=wave, folds=folds, legs=0.22, rows=9, n=40, flare=flare); m.legs = []      # (nothing walks under it)
@form
def banshee():
    m = lady('Banshee', leg=2.95, arm=1.42, ak=0.6, hk=1.05, w=0.8, lk=0.4); tg, HP, SP, CH, HD = unpack(m); elf(m, 1.12, eye=(0.03, 0.014, 0.016), jaw=0.9, ear=0.75); hp = m.hp; m.ball(hp(0, -0.155, -0.08), (0.032, 0.03, 0.036), MOUTH, 'head', g=0); wind(m, 0.5, 0.055, 0.75, 6)
    skirtghost(m, 0.12, 0.74, CLOTH, 11, 0.1, 1.15)
    for k in range(20): a = math.tau * k / 20; q = V((math.sin(a), -math.cos(a), 0)); tg(q * 0.7 + V((0, 0, 0.2)), q * 0.55 + V((0, 0.06, -0.85)), 0.2 + 0.12 * (k % 3), 0.13, CLOTH, 'hips', flat=0.2, rings=4, g0=0) if False else tg(q * 0.7 + V((0, 0, 0.22)), q * 0.55 + V((0, 0.06, -0.85)), 0.2 + 0.1 * (k % 3), 0.13, CLOTH, 'hips', flat=0.2, rings=4)
    m.belt(0.1, 0.13, LEATHER, th=0.04); f = m.front(0, HP.z + 0.17) or HP; m.ball(f + V((0, -0.05, 0)), (0.075, 0.03, 0.065), TRIM, 'hips', g=0.8); m.ball(f + V((0, -0.075, 0)), (0.042, 0.026, 0.04), GEM, 'hips', g=1)
    for s, x in SIDES:      # sleeves off the shoulder, hanging open in rags
        m.cuff(f'upperarm.{x}', 0.25, 1.0, 0.02, 0.05, CLOTH, sides=12); m.cuff(f'lowerarm.{x}', 0.0, 0.75, 0.05, 0.12, CLOTH, sides=13)
        for t in (0.2, 0.4, 0.6, 0.78): c, d, r = m.on(f'lowerarm.{x}', t); tg(c + V((0, 0.04, -0.05)), (0.25 * s, 0.25, -1), 0.3 + 0.25 * t, 0.12, CLOTH, f'lowerarm.{x}', flat=0.2, rings=5)
        c, d, r = m.on(f'upperarm.{x}', 0.2); ring(m.bits, c, d, r + 0.016, 0.05, 0.02, TRIM, f'upperarm.{x}', sides=12)
    m.claws(0.13, 0.024, n=3, spread=0.09, pid=1); collar_(m, TRIM); p = m.front(0, CH.z + 0.18) or CH; m.ball(p + V((0, -0.02, 0)), (0.03, 0.018, 0.04), GEM, 'chest', g=1)
    def paint(b):
        sk = C3(b, ((86, 82, 110), (156, 156, 182), (214, 216, 234)), 4.0); cl = C3(b, ((96, 82, 104), (188, 172, 190), (240, 230, 240)), 3.0); cl = mix(cl, rgb(112, 84, 116) * b.occ, ss(0.4, 0.95, np.sin(np.arctan2(b.x, -b.y) * 15 + b.z * 2)) * 0.35); cl = mix(cl, rgb(206, 226, 246), ss(0.6, 0.0, b.z) * 0.5); body = np.where((b.z < CH.z + 0.14) & (b.ax < 0.32), cl, sk)
        return b.layer(body, ((HEAD, facepaint(b, m, sk, rgb(120, 116, 148), rgb(90, 60, 90))), (HAIR, HR3(b, ((10, 40, 22), (36, 104, 56), (104, 184, 116)))), (CLOTH, cl), (LEATHER, C3(b, ((30, 26, 48), (74, 70, 106), (134, 130, 168)))), (TRIM, MT(b, (92, 80, 66), (220, 204, 170))), (GEM, rgb(60, 110, 255) * one(b)), (MOUTH, rgb(30, 16, 34) * one(b)), (EYE, rgb(235, 250, 255) * one(b))))
    ghost(m, paint, (EYE, GEM))
def collar_(m, pid): K.lathe(m.bits, m.HD + V((0, 0, -0.06)), V((0, -0.1, 1)), [(0, 0.125), (0.035, 0.1), (0.07, 0.085)], pid, 'chest', sides=14)


# ---- Night elves ----
@form
def nightelf():
    m = lady('Nightelf', leg=3.4, arm=1.4, fk=0.86, w=0.77, lk=0.7); tg, HP, SP, CH, HD = unpack(m); elf(m, 1.06, ear=1.25); hp = m.hp; longhair(m, 0.4); [tg(hp(0.13 * s, -0.08, 0.03), (0.08 * s, -0.2, -1), 0.44, 0.06, HAIR, part=m.hair, flat=0.5, rings=7) for s in (1, -1)]
    m.ball(hp(0, -0.02, 0.065), (0.142, 0.148, 0.026), METAL, 'head', g=0.7, seg=18); tg(hp(0, -0.17, 0.05), (0, -0.05, 1), 0.13, 0.04, METAL, flat=0.4); [tg(hp(0.04 * s, -0.16, 0.06), (0.6 * s, 0.1, 1), 0.1, 0.03, METAL, flat=0.4) for s in (1, -1)]
    cups(m, METAL, (0.122, 0.085, 0.112)); N.girdle(m.bits, m.btree, CH.z - 0.2, 0.0, 0.2, 0.02, METAL, 'chest', far=0.4); [cord(m, [(m.front(0.03 * s, CH.z - 0.2) or CH) + V((0, -0.02, 0)), (m.front(0.12 * s, CH.z - 0.06) or CH) + V((0, -0.025, 0)), (m.front(0.19 * s, CH.z + 0.1) or CH) + V((0, -0.015, 0))], 0.018, TRIM, 'chest', n=9, sides=5) for s in (1, -1)]
    f = m.front(0, HP.z + 0.05) or HP; m.belt(0.03, 0.08, METAL, th=0.03); N.panel(m.bits, [f + V((0, -0.04, 0.05)), f + V((0, -0.05, -0.08)), f + V((0, -0.03, -0.2))], 0.16, 0.025, METAL, 'hips', taper=0.8)
    for s, x in SIDES:
        [m.shell(s, x, c, r, METAL, tn, 0.75) for c, r, tn in (((0.02, 0, 0.07), (0.16, 0.16, 0.075), 0.25), ((0.1, 0, 0.0), (0.12, 0.14, 0.06), 0.6))]; [tg(bh(f'upperarm.{x}') + V((0.03 * s, 0.1 * q, 0.15)), (0.5 * s, 0.25 * q, 1), 0.15, 0.05, METAL, f'upperarm.{x}', flat=0.5) for q in (-1, 0, 1)]
        m.cuff(f'lowerarm.{x}', 0.12, 0.95, 0.016, 0.03, CLOTH, sides=12); m.cuff(f'lowerarm.{x}', 0.02, 0.3, 0.06, 0.045, FUR, th=0.035, sides=12); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + 0.028, 0.03, 0.016, METAL, f'lowerarm.{x}', sides=12) for t in (0.42, 0.92)]
        m.cuff(f'lowerleg.{x}', 0.12, 0.95, 0.024, 0.014, CLOTH2, sides=13); m.cuff(f'lowerleg.{x}', 0.02, 0.2, 0.05, 0.03, METAL, th=0.03, sides=13); [ring(m.bits, *m.on(f'lowerleg.{x}', t)[:2], m.on(f'lowerleg.{x}', t)[2] + 0.028, 0.045, 0.016, LEATHER, f'lowerleg.{x}', sides=12) for t in (0.4, 0.6, 0.8)]; c, d, r = m.on(f'lowerleg.{x}', 0.05); tg(c + V((0, -r - 0.02, -0.04)), (0, -0.2, 1), 0.2, 0.08, METAL, f'lowerleg.{x}', flat=0.4)
    shoes(m, CLOTH2); hl = m.staff(-0.16, 0.16, 0.024, TRIM)      # the glaive: two curved white blades off a gilt grip
    for q in (1, -1): m.blade(hl, [((-0.05, 0.05, 0.13), (-0.05, 0.13, 0.26), (-0.01, 0.22, 0.42), (-0.03, 0.17, 0.6), (-0.1, 0.04, 0.78), (-0.15, -0.14, 0.92)), ((0.05, -0.05, -0.13), (0.13, -0.05, -0.26), (0.22, -0.01, -0.42), (0.17, -0.03, -0.6), (0.04, -0.1, -0.78), (-0.14, -0.15, -0.92))][q < 0], BLADE, th=0.02); tg(hl(0.02, 0.34 * q, 0), hl(1, 0.4 * q, 0) - hl(0, 0, 0), 0.2, 0.05, BLADE, 'hand.r', flat=0.4)
    def paint(b):
        sk = C3(b, ((104, 44, 120), (184, 110, 186), (232, 176, 228)), 5.0); vi = C3(b, ((34, 12, 70), (90, 44, 146), (150, 102, 206)), 3.0); dk = C3(b, ((22, 14, 44), (56, 38, 92), (104, 82, 150))); a = np.arctan2(b.y - HP.y, np.where(b.x > 0, b.x - 0.13, -(b.x + 0.13))); lg = mix(vi, dk, ss(0.2, 0.5, np.sin(a * 3 + b.z * 5)) * 0.95);
        bd = np.where((b.z < HP.z + 0.12), dk, waist(b, m, sk, rgb(104, 44, 120), 0.6))
        return b.layer(bd, ((LEGS, lg), (HEAD, facepaint(b, m, sk, rgb(104, 30, 130), rgb(150, 60, 140))), (HAIR, HR3(b, ((92, 100, 156), (170, 180, 230), (234, 240, 255)))), (METAL, MT(b, (84, 76, 100), (206, 198, 214))), (TRIM, MT(b, (120, 74, 20), (240, 190, 90))), (CLOTH, vi), (CLOTH2, vi), (LEATHER, dk), (FUR, C3(b, ((130, 120, 150), (214, 206, 226), (252, 250, 255)))), (BLADE, mix(MT(b, (150, 146, 160), (255, 252, 246)), rgb(255, 255, 250), ss(0.7, 1, b.g) * 0.6)), (EYE, rgb(236, 250, 255) * one(b))))
    m.paint(FORM, paint, strength=0.7)
@form
def nightelfdruid():
    m = lady('Nightelfdruid', leg=3.1, arm=1.4, w=0.86); tg, HP, SP, CH, HD = unpack(m); elf(m, 1.06, ear=1.35); hp = m.hp; hoodcap(m, CLOTH, 0.16); m.ball(hp(0, -0.05, 0.12), (0.112, 0.09, 0.06), HAIR, 'head', g=0.5)
    [tg(hp(0.1 * s + 0.02 * s * j, -0.11 + 0.025 * j, 0.02), (0.12 * s, -0.34 + 0.12 * j, -1), 0.8 - 0.08 * j, 0.075, HAIR, part=m.hair, flat=0.5, rings=9, bend=V((0, 0.35, -0.3)), bendk=0.45) for s in (1, -1) for j in (0, 1, 2)]
    gown_(m, 0.07, 0.42, CLOTH, 0.05, 9); sleeves(m, CLOTH, TRIM, 0.13); m.belt(0.03, 0.1, LEATHER, th=0.035); f = m.front(0, HP.z + 0.08) or HP; m.ball(f + V((0, -0.055, 0)), (0.05, 0.022, 0.05), GEM, 'hips', g=1)
    for s, x in SIDES:      # a leaf for each shoulder, two more behind it
        u = bh(f'upperarm.{x}'); [quill(m, u + V(((-0.04 + 0.05 * i) * s, 0.1 * q, 0.15 - 0.03 * i)), (0.9 * s, 0.5 * q, 0.15 - 0.4 * i), 0.3, 0.17, FIN, f'upperarm.{x}', (-0.3 * s, 0, 1), 0.02, 0.55) for i in (0, 1) for q in (-1, 0, 1)]
    hl = stave(m, -0.95, 0.85, 0.028, LEATHER); [tube(m, [hl(0, 0.8, 0), hl(0.12 * q, 0.95, 0), hl(0.15 * q, 1.12, 0), hl(0.03 * q, 1.24, 0)], lambda t: 0.028 * (1 - 0.6 * t), LEATHER, 'hand.r', n=10, sides=6) for q in (1, -1)]; m.ball(hl(0, 1.03, 0), (0.06, 0.06, 0.075), GEM, 'hand.r', g=1); [quill(m, hl(0.13 * q, y, 0), hl(q, 0.5, 0.2) - hl(0, 0, 0), 0.17, 0.09, FIN, 'hand.r', hl(0, 0, 1) - hl(0, 0, 0), 0.012, 0.55) for q in (1, -1) for y in (0.88, 1.0, 1.15)]
    shoes(m, LEATHER)
    def paint(b):
        sk = C3(b, ((96, 46, 126), (170, 108, 188), (226, 176, 228)), 5.0); br = C3(b, ((54, 32, 18), (124, 82, 48), (188, 142, 94)), 3.0); gr = C3(b, ((26, 56, 20), (74, 122, 48), (146, 190, 92)))
        return b.layer(br, ((LEGS, br), (HEAD, facepaint(b, m, sk, rgb(50, 110, 60), rgb(130, 60, 130))), (HAIR, HR3(b, ((8, 70, 34), (34, 152, 74), (120, 224, 132)))), (CLOTH, np.where((b.z < HP.z + 0.03) & (b.ax < 0.13) & (b.y < 0), mix(gr, rgb(214, 180, 84) * b.occ, ss(0.028, 0.014, np.abs(b.ax - 0.105))), mix(br, gr, ss(0.18, 0.12, b.z)))), (TRIM, C3(b, ((104, 78, 24), (190, 154, 66), (240, 214, 130)))), (LEATHER, C3(b, ((44, 24, 14), (100, 62, 36), (160, 112, 72)))), (FIN, gr), (GEM, rgb(80, 240, 220) * one(b)), (EYE, rgb(255, 246, 200) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM], strength=0.6)


# ---- Harpies ----
def harpy_(name, sk, fe, shank, trim, gem, up, shins, plume):
    TL = [(0, 0.1, 1.0), (0, 0.22, 0.72)]
    def bones(eb):
        tailbones(TL)(eb)
    m = lady(name, leg=3.2, lift=0.36, arm=1.45, ak=0.6, hk=0.95, lk=0.74, fk=0.7, wide=0.85, w=0.78, bones=bones); tg, HP, SP, CH, HD = unpack(m); elf(m, 1.06, eye=(0.026, 0.01, 0.013), ear=0.8); hp = m.hp
    m.ball(hp(0, 0.03, 0.06), (0.135, 0.15, 0.135), COVERT, 'head', g=0.2, seg=14)
    for i in range(4):      # a crest of short feathers, longest at the crown, and a fall of them down her back
        for j in range(-3, 4): a = 0.42 * j; quill(m, hp(0.12 * math.sin(a), -0.1 + 0.075 * i, 0.12 + 0.05 * math.cos(a) - 0.03 * i), (0.55 * math.sin(a), 0.05 + 0.4 * i, 1.0 - 0.32 * i), (0.2 + plume * (1 - abs(j) / 4) * (1.2 - 0.2 * i)), 0.075, QUILL, 'head', (0, 1, -0.3 * i), 0.01, 0.6)
    for i in range(5):
        for j in range(-2, 3): quill(m, HD + V((0.055 * j, 0.14 + 0.02 * i, 0.12 - 0.13 * i)), (0.16 * j, 0.3, -1), 0.34, 0.1, QUILL if i % 2 else COVERT, 'head' if i == 0 else 'chest', (0, 1, 0.3), 0.012, 0.65)
    for s, x in SIDES:
        # the wing, on the forearm: coverts lapped along it, then the long quills fanning from below the elbow to out past the claws
        e, h = bh(f'lowerarm.{x}'), bt(f'hand.{x}'); L = (h - e).length; bn = f'lowerarm.{x}'; n = 15
        for i in range(n):
            t = i / (n - 1); p = e + V((L * (0.05 + 0.8 * t) * s, 0.05 + 0.008 * i, -0.02)); a = math.radians(-74 + (up + 74) * t ** 0.85); quill(m, p, (math.cos(a) * s, 0.06, math.sin(a)), 0.42 + 0.98 * math.sin(0.5 * math.pi * t ** 0.9) - 0.12 * max(0, t - 0.8) * 5 * 0.5, 0.17, QUILL, bn, (0, 1, 0), 0.012, 0.82)
        for r_, (l0, l1, w, pid) in enumerate(((0.3, 0.72, 0.16, COVERT), (0.18, 0.4, 0.14, COVERT))):
            for i in range(11): t = i / 10; p = e + V((L * (0.0 + 0.86 * t) * s, 0.03 - 0.025 * r_, 0.02 + 0.02 * r_)); a = math.radians(-78 + (up + 72) * t); quill(m, p, (math.cos(a) * s, 0.03, math.sin(a)), l0 + (l1 - l0) * t, w, pid, bn, (0, 1, 0), 0.02, 0.7, 0.8)
        m.cuff(f'upperarm.{x}', 0.6, 0.85, 0.01, 0.014, TRIM, sides=11)
        # her shins feathered or scaled, and feet that are all talon, hanging
        c0, d0, r0 = m.on(f'lowerleg.{x}', 0.8); ring(m.bits, c0, d0 + V((0.1 * s, 0.1, 0)), r0 + 0.02, 0.045, 0.025, TRIM, f'lowerleg.{x}', sides=12); f_ = bh(f'foot.{x}')
        for t in np.linspace(0.05, 0.55, 4) if shins else (): c, d, r = m.on(f'lowerleg.{x}', t); [quill(m, c + V((math.sin(a), -math.cos(a), 0)) * r * 0.9, V((0.25 * math.sin(a), -0.25 * math.cos(a), -1)), 0.24, 0.1, COVERT, f'lowerleg.{x}', (math.sin(a), -math.cos(a), 0.2), 0.014, 0.65) for a in np.linspace(0, 6.28, 8)[:-1]]
        o = f_ + V((0, -0.05, -0.1))
        for q in (-1, 0, 1): d = V((0.42 * q, -0.55, -1)).normalized(); tg(o, d, 0.27, 0.055, SHANK, f'foot.{x}', rings=4, profile=lambda t: 1 - 0.25 * t); tg(o + d * 0.24, d + V((0, -0.12, 0)), 0.2, 0.046, CLAW, f'foot.{x}', bend=V((0, 0.4, -1)), bendk=0.6)
        tg(o + V((0, 0.05, 0.02)), (0, 0.6, -0.8), 0.24, 0.045, CLAW, f'foot.{x}', bend=V((0, -0.3, -1)), bendk=0.6)
    for i in range(3):
        for j in range(-3, 4): quill(m, HP + V((0.045 * j, 0.15 + 0.03 * i, 0.03 - 0.1 * i)), (0.24 * j, 0.42, -1), 0.5 + 0.12 * i - 0.05 * abs(j), 0.13, QUILL if i else COVERT, 'tail_0', (0, 1, 0.4), 0.014, 0.7)
    cups(m, COVERT, (0.12, 0.082, 0.112)); [quill(m, (m.front(0.09 * s + 0.04 * j, CH.z + 0.03) or CH) + V((0, -0.05, 0)), (0.3 * s * 0.4 + 0.5 * j, -0.1, 1), 0.17, 0.09, QUILL, 'chest', (0, -1, 0.1), 0.01, 0.5) for s in (1, -1) for j in (-1, 0, 1)]
    m.belt(-0.0, 0.07, TRIM, th=0.03); f = m.front(0, HP.z + 0.03) or HP; m.ball(f + V((0, -0.05, 0)), (0.05, 0.025, 0.05), GEM, 'hips', g=1)
    for k in range(9): a = -2.0 + 4.0 * k / 8; p, q = m.at(a, HP.z + 0.0); p is not None and quill(m, p + q * 0.03, V((q.x * 0.35, q.y * 0.35, -1)), 0.15 if abs(a) > 0.3 else 0.24, 0.17, COVERT, 'hips', q, 0.014, 0.6)
    collar_(m, TRIM); m.claws(0.13, 0.028, n=3, spread=0.08)
    # arms out and wings beating, slowly as she hangs there, hard as she strikes; legs together, trailing as she flies
    def arms(lift, bend, fwd=0): return {**{f'upperarm.{x}': ((0, 1, 0), -s * lift) for s, x in SIDES}, **{f'lowerarm.{x}': ((0, 1, 0), -s * bend) for s, x in SIDES}, **{f'hand.{x}': ((0, 1, 0), -s * 14) for s, x in SIDES}}
    def legs(a, k, t): return {n: v for s, x in SIDES for n, v in ((f'upperleg.{x}', ((1, 0, 0), a + 3 * O.S(t, 1, 0.2 * s))), (f'lowerleg.{x}', ((1, 0, 0), k + 3 * O.S(t, 1, 0.2 * s + 0.2))), (f'foot.{x}', ((1, 0, 0), 8)))}
    hi = 10 if name.endswith('caster') else 0
    rekey('Idle', lambda t: {**arms(4 + 1.6 * hi + 12 * O.S(t), 14 + hi + 8 * O.S(t, 1, -0.12)), **legs(4, 10, t), 'tail_0': ((1, 0, 0), 5 * O.S(t))}); rekey('Running_A', lambda t: {**arms(6 + 24 * O.S(t), 14 + 18 * O.S(t, 1, -0.12)), **legs(30, 24, t), 'tail_0': ((1, 0, 0), 14 + 6 * O.S(t))})
    st = lambda t: float(ss(0, 0.35, t) - 2.1 * ss(0.38, 0.55, t) + 1.1 * ss(0.6, 1, t)); rekey('2H_Melee_Attack_Chop' if not hi else 'Spellcast_Shoot', lambda t: {**arms(10 + 42 * st(t), 20 + 22 * st(t)), **legs(-10 * st(t), 14 + 10 * st(t), t)}); rekey('Hit_A', lambda t: {**arms(8 - 30 * math.sin(math.pi * t), 22), **legs(4 - 14 * math.sin(math.pi * t), 12, t)})
    def paint(b):
        skn = C3(b, sk, 5.0); q = mix(mix(rgb(*fe[0]), rgb(*fe[1]), ss(0.0, 0.5, b.g)), rgb(*fe[2]), ss(0.55, 1.0, b.g)) * (0.55 + 0.45 * b.occ) * (0.88 + 0.2 * b.noise(14.0, 2, 3)); cv = mix(rgb(*fe[3]), rgb(*fe[4]), ss(0.2, 0.9, b.g)) * (0.55 + 0.45 * b.occ) * (0.88 + 0.2 * b.noise(14.0, 2, 3)); sh = C3(b, shank); sh = sh * (0.78 + 0.3 * ss(0.2, 0.7, np.mod(b.z * 13, 1))); leg = mix(skn, sh, ss(HP.z - 0.55, HP.z - 0.72, b.z)); bot = np.where(b.z > HP.z - 0.14 + 0.3 * b.ax, cv, leg); body = np.where((b.z < HP.z + 0.03), cv, waist(b, m, skn, rgb(*sk[0]), 0.65))
        return b.layer(body, ((LEGS, bot), (HEAD, facepaint(b, m, skn, rgb(*fe[0]), rgb(110, 40, 90))), (QUILL, q), (COVERT, cv), (SHANK, sh), (TRIM, MT(b, *trim)), (GEM, rgb(*gem) * one(b)), (CLAW, b.horn(rgb(12, 12, 18), rgb(48, 48, 60), rgb(206, 208, 218))), (EYE, rgb(236, 250, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GEM], strength=0.6)
@form
def harpy(): harpy_('Harpy', ((72, 82, 108), (148, 160, 178), (208, 216, 226)), ((14, 12, 26), (42, 38, 66), (104, 98, 140), (18, 16, 34), (72, 66, 104)), ((14, 18, 36), (42, 54, 88), (96, 112, 150)), ((92, 54, 24), (214, 158, 86)), (190, 60, 220), 4, True, 0.05)
@form
def harpycaster(): harpy_('Harpycaster', ((58, 92, 130), (132, 168, 200), (204, 228, 242)), ((6, 62, 100), (18, 142, 180), (126, 236, 232), (8, 90, 120), (64, 206, 210)), ((8, 84, 120), (28, 160, 190), (120, 226, 226)), ((140, 84, 10), (255, 214, 90)), (60, 230, 220), 16, True, 0.2)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
