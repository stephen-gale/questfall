# More of the old world made again to WoW's own proportions (Steve, 2026-12-23), after oldfolk.py and oldtrolls.py: the risen dead,
# the Blackrock orcs, the Dark Iron dwarves and the lepers of the gnomes' city.
#
#   ghoul       Ghoul: bent double, ribs bare, a beak of teeth, lank white hair, long dark red claws, wrapped arms
#   zombie      Wretched Zombie: gaunt green, long black hair, mouth agape, a torn rust vest, ragged shorts, bound shins
#   orc         Blackrock Grunt: grey, harness of red straps, long arms and bare clawed feet, a wood axe
#   orccaster   Blackrock Shadowcaster: grey, topknot, plaited beard, toothed crimson collar, a plum robe, a bone-headed cane
#   ironguard   Anvilrage Guardsman: steel dome helm, burning eyes, a great orange beard, scale and mail, square hammer, round shield
#   firebinder  Dark Iron Geologist: orange mane and beard, a green eyeglass, grey leathers, black boots, a long staff
#   gnome       Leper Gnome: green, bald but for a strip, pale eyes, olive tunic and breeches, a blade and a small steel shield
#   sparkwright Leprous Technician: yellow-green, two tufts of hair, one great lens, moustache, white vest and black braces
#
#   python scripts/blender/oldkin.py <KayKit Adventurers dir> <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oldtrolls import *
from oldtrolls import FORMS as _T, DEAD, bared, corpseface, straggle, CROWNLESS, wraps, tatters, vest, zones, shins, hatchet, tskin, fringe
from outraids import orcface
from herokit import Hero
_T.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f


def base_(b, sk, **q):      # colours by part, each (deep, middle, light) or a painted array
    out = []
    for k, v in q.items(): out.append((globals()[k], v if hasattr(v, 'shape') else C3(b, v, 3.0)))
    return tuple(out)


@form
def ghoul():
    m = make('Ghoul', dict(leg=2.5, sh=0.3, arm=1.85, w=0.86, ak=0.6, lk=0.62, hk=1.25, fk=1.25, toes=0, fingers=0, waist=0.62, wide=1.5, hump=0.7, bend={'spine': 14, 'chest': 26, 'head': -34})); tg, HP, SP, CH, HD = unpack(m)
    def sculpt(hb):
        hb(0, 0.05, 0.06, 0.13, 0.95, 1.2, 0.9); hb(0, -0.06, 0.0, 0.095, 1.0, 1.1, 0.95); hb(0, -0.1, 0.05, 0.045, 2.0, 0.8, 0.6); hb(0, -0.17, -0.04, 0.05, 0.8, 1.2, 1.3); hb(0, -0.12, -0.17, 0.07, 1.15, 1.2, 0.6)
        for s in (1, -1): hb(0.055 * s, -0.15, 0.012, 0.034, 1.1, 0.9, 0.85, neg=True); hb(0.075 * s, -0.06, -0.1, 0.045, 0.7, 1, 1, neg=True)
    m.head((0, -0.12, 0.1), sculpt, 1.35, ratio=0.2, smooth=2); m.eyes(0.055, 0.012, (0.024, 0.014, 0.018), -0.3); hp = m.hp
    [tg(hp(0.018 * j, -0.2 + 0.006 * j * j, -0.145), (0.08 * j, -0.25, 1), 0.1 - 0.008 * abs(j), 0.026, BONE, rings=3, sides=5) for j in range(-3, 4)]; [tg(hp(0.024 * j, -0.2 + 0.006 * j * j, -0.09), (0.05 * j, -0.1, -1), 0.06, 0.022, BONE, rings=3, sides=5) for j in (-2, -1, 1, 2)]; m.ball(hp(0, -0.15, -0.115), (0.07, 0.07, 0.035), MOUTH, 'head', g=0)
    [tg(hp(0.13 * s, 0.03, 0.02), (0.8 * s, 0.6, 0.3), 0.2, 0.06, HEAD, flat=0.35) for s in (1, -1)]; straggle(m, CROWNLESS, 0.62, 0.06); [tg(hp(0.03 * j, 0.02 + 0.03 * abs(j), 0.17), (0.5 * j, 0.7, 0.3), 0.42, 0.06, HAIR, part=m.hair, flat=0.5, rings=7, bend=V((0, 0.2, -1)), bendk=1.2) for j in range(-3, 4)]; [tg(hp(0.1 * math.sin(a), 0.02 - 0.12 * math.cos(a), 0.12), (1.1 * math.sin(a), -0.35 * math.cos(a) + 0.2, 0.25), 0.36, 0.075, HAIR, part=m.hair, flat=0.5, rings=6, bend=V((0, 0, -1)), bendk=1.5) for a in np.linspace(-2.6, 2.6, 13)]
    for s in (1, -1):      # the ribs
        for i in range(5): z = CH.z - 0.02 - 0.075 * i; P = [q for a in np.linspace(0.12, 1.35, 6) for q, d in (m.at(a * s, z - 0.03 * a),) if q is not None]; len(P) > 3 and cord(m, P, 0.018, BONE2, 'chest' if i < 3 else 'spine', n=10, sides=6)
    for i in range(7): b0 = SP.lerp(HD, i / 7); d = m.at(math.pi, b0.z)[0]; d and tg(d, (0, 1, 0.5), 0.1, 0.05, BONE2, 'chest' if i > 2 else 'spine', rings=4)
    m.claws(0.42, 0.06, n=4, spread=0.13, droop=0.5); m.toeclaws(0.2, 0.075, 3); m.belt(0.05, 0.07, LEATHER, th=0.03)
    for s, x in SIDES: wraps(m, f'lowerarm.{x}', 0.35, 0.98, 6, CLOTH); c, d, r = m.on(f'lowerarm.{x}', 0.9); [tg(c + V((0, 0.05 * j, -r)), (0.3 * s, 0.1 * j, -1), 0.3, 0.05, CLOTH, f'lowerarm.{x}', flat=0.25, rings=5) for j in (-1, 1)]; wraps(m, f'lowerleg.{x}', 0.55, 0.95, 4, CLOTH)
    [ring(m.bits, *(lambda c, d, r: (c, d, r + 0.012))(*m.on('upperleg.l', t)), 0.045, 0.02, LEATHER, 'upperleg.l', sides=13) for t in (0.5, 0.75)]; [tg(p + q * 0.03, q * 0.15 + V((0, 0, -1)), 0.32 - 0.05 * (i % 2), 0.1, TUNIC, 'hips', flat=0.25, rings=5) for i, a in enumerate((-0.4, -0.13, 0.13, 0.4, 2.8, 3.14, 3.5)) for p, q in (m.at(a, HP.z + 0.06),) if p is not None]
    def paint(b):
        sk = tskin(b, m, ((78, 84, 78), (160, 166, 152), (222, 224, 210)), (70, 30, 44)); re = C3(b, ((40, 8, 12), (98, 26, 30), (158, 66, 62)), 4.0); f = ss(abs(bh('lowerarm.l').x), abs(bh('hand.l').x), b.ax); body = mix(sk, re, f); lg = mix(re, sk, ss(0.3, 0.75, b.z)); return b.layer(body, ((LEGS, lg), (HEAD, skull(b, m, sk, rgb(60, 10, 26)))) + base_(b, sk, HAIR=HR3(b, ((92, 92, 96), (178, 178, 180), (238, 238, 236))), CLOTH=((62, 48, 40), (132, 112, 96), (194, 176, 156)), LEATHER=((36, 20, 14), (86, 56, 40), (138, 100, 76)), TUNIC=((40, 24, 24), (92, 60, 56), (144, 106, 98)), BONE=((130, 104, 66), (214, 194, 146), (252, 242, 208)), BONE2=((120, 90, 78), (200, 164, 148), (240, 214, 200)), CLAW=((26, 6, 10), (78, 22, 26), (140, 60, 58))) + ((MOUTH, rgb(40, 4, 10) * one(b)), (EYE, rgb(120, 200, 255) * one(b))))
    m.paint(FORM, paint, glow=[EYE], strength=0.7)


@form
def zombie():
    m = make('Zombie', {**DEAD, 'leg': 3.1, 'arm': 1.6, 'toes': 3, 'fk': 1.15, 'hk': 1.15, 'bend': {'spine': 6, 'chest': 12, 'head': -10}}); tg, HP, SP, CH, HD = unpack(m); corpseface(m, 1.2); hp = m.hp; m.ball(hp(0, -0.12, -0.105), (0.06, 0.06, 0.075), MOUTH, 'head', g=0)
    [tg(hp(0.02 * j, -0.175 + 0.006 * j * j, z), (0.0, 0, d), 0.035, 0.018, BONE, rings=3, sides=5) for j in (-2, -1, 0, 1, 2) for z, d in ((-0.05, -1), (-0.165, 1))]; mane(m, 0.62, 0.06, n=11, a0=1.0, cap=(0.13, 0.145, 0.13)); [tg(hp(0.1 * s, -0.1, 0.1), (0.35 * s, -0.12, -1), 0.6, 0.045, HAIR, part=m.hair, flat=0.5, rings=8, bend=V((0, 0, -1)), bendk=0.5) for s in (1, -1)]
    vest(m, CLOTH); m.belt(0.04, 0.09, LEATHER, th=0.035); m.ball((m.front(0, HP.z + 0.09) or HP) + V((0, -0.04, 0)), (0.05, 0.018, 0.035), METAL, 'hips', g=1)
    [tg(p + q * 0.015, q * 0.1 + V((0, 0, -1)), 0.16 + 0.07 * (i % 3), 0.1, CLOTH, 'chest', flat=0.22, rings=4) for i, a in enumerate(np.linspace(-1.5, 1.5, 9)) if abs(a) > 0.3 for p, q in (m.at(a, CH.z - 0.2),) if p is not None]
    for s, x in SIDES: tatters_at(m, x, HIDE, 0.8); wraps(m, f'lowerleg.{x}', 0.3, 0.98, 6, BONE2); bared(m, f'lowerarm.{x}', -0.02, 0.45, 0.035); c, d, r = m.on(f'lowerleg.{x}', 0.08); m.ball(c + V((0, -r, 0.0)), (0.05, 0.035, 0.07), BONE, f'lowerleg.{x}', g=0.8)
    m.claws(0.09, 0.05, n=3); m.toeclaws(0.05, 0.045, 3)
    def paint(b):
        sk = tskin(b, m, ((44, 92, 76), (110, 170, 140), (184, 224, 196)), (30, 50, 60)); sk = mix(sk, rgb(186, 176, 130), ss(0.55, 0.8, b.noise(1.4, 3, 9)) * 0.6); ru = C3(b, ((62, 28, 16), (138, 74, 46), (196, 126, 86)), 3.0); br = C3(b, ((40, 32, 20), (98, 82, 56), (152, 134, 98)), 3.0); wr = C3(b, ((84, 74, 60), (170, 156, 134), (226, 214, 192)), 4.0); out = pal(b, m, sk, hair=((10, 10, 12), (30, 30, 34), (74, 74, 82)), vest=ru, hide=br, legs=np.where(b.z > bh('lowerleg.l').z + 0.2, br, sk), head=skull(b, m, sk, rgb(20, 40, 44)), body=zones(b, m, sk, ru, br, 0.8), leather=((18, 18, 26), (50, 50, 66), (98, 98, 120)), claw=((30, 50, 40), (80, 110, 90), (140, 170, 144)), eye=(255, 90, 50)); return np.where((b.pid == BONE2)[..., None], wr, out)
    m.paint(FORM, paint, glow=[EYE], strength=0.7)
def tatters_at(m, x, pid, t, L=0.24, n=9):      # shorts, torn off above the knee
    c, d, r = m.on(f'upperleg.{x}', t); m.cuff(f'upperleg.{x}', t - 0.4, t, 0.012, 0.03, pid, th=0.02, sides=13); [m.tg(c + V((math.sin(a) * (r + 0.02), -math.cos(a) * (r + 0.02), 0.03)), (0.2 * math.sin(a), -0.2 * math.cos(a), -1), L * (0.6 + 0.6 * ((i * 5) % 3) / 2), 0.075, pid, f'upperleg.{x}', flat=0.3, rings=3) for i, a in enumerate(np.linspace(0, 6.28, n + 1)[:-1])]


ORC = dict(leg=2.65, sh=0.42, arm=1.62, w=1.12, ak=1.08, lk=0.88, hk=1.45, fk=1.3, waist=0.84, wide=1.6, toes=4, fingers=3, hump=0.55, bend={'spine': 5, 'chest': 13, 'head': -14})
GREY = ((52, 56, 58), (118, 124, 124), (186, 192, 188))
@form
def orc():
    m = Hero(KK, OUT, 'Orc', 'knight', 'orc', dye=dict(skin=(rgb(52, 56, 58), rgb(186, 192, 188)), hair=(rgb(44, 16, 10), rgb(168, 90, 64))), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); orcface(m, 1.22, (0, -0.12, 0.14), female='tusk'); [tg(m.hp(0.022 * j, -0.13, -0.15), (0.1 * j, -0.3, -1), 0.16 - 0.015 * abs(j), 0.05, HAIR, part=m.hair, rings=5) for j in range(-3, 4)]
    for s in (1, -1): cord(m, [HD + V((0.2 * s, 0.14, -0.05)), HD + V((0.24 * s, -0.02, -0.04)), (m.front(0.2 * s, CH.z + 0.08) or CH) + V((0, -0.015, 0)), (m.front(0.19 * s, CH.z - 0.1) or CH) + V((0, -0.015, 0)), (m.front(0.15 * s, SP.z + 0.02) or CH) + V((0, -0.015, 0))], 0.04, CLOTH, 'chest', n=16, sides=6, flat=0.5)
    for z, h in ((CH.z - 0.02, 0.09), (CH.z - 0.17, 0.05)): N.girdle(m.bits, m.btree, z, 0.0, h, 0.028, CLOTH, 'chest', far=0.55); [ring(m.bits, (m.front(0.17 * s, z + h / 2) or CH) + V((0, -0.035, 0)), V((0, -1, 0)), 0.04, 0.018, 0.013, METAL, 'chest', sides=10) for s in (1, -1)]
    m.belt(0.04, 0.12, CLOTH, th=0.04)
    for s, x in SIDES: tatters_at(m, x, HIDE, 0.55, 0.16); m.cuff(f'lowerarm.{x}', 0.25, 1.0, 0.03, 0.035, CLOTH, th=0.03); rings(m, f'lowerarm.{x}', (0.28, 0.95), 0.035, 0.05, 0.02, LEATHER, 13); [tg(m.on(f'lowerarm.{x}', 0.25)[0] + V((0, -math.sin(a) * m.on(f'lowerarm.{x}', 0.25)[2], math.cos(a) * m.on(f'lowerarm.{x}', 0.25)[2])), (-1 * s, -0.4 * math.sin(a), 0.4 * math.cos(a)), 0.1, 0.07, CLOTH, f'lowerarm.{x}', flat=0.4, rings=3) for a in np.linspace(0, 6.28, 8)[:-1]]
    m.toeclaws(0.07, 0.06, 4); hl = m.staff(-0.25, 0.62, 0.036, LEATHER); m.blade(hl, [(-0.1, 0.12, 0.36), (-0.1, 0.42, 0.24), (-0.11, 0.45, 0.45), (-0.1, 0.42, 0.68), (-0.1, 0.12, 0.58)], METAL, th=0.05); ring(m.bits, hl(0, 0.33, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.036, 0.06, 0.018, METAL, 'hand.r', sides=9)
    def paint(b):
        sk = tskin(b, m, GREY, (40, 40, 52)); rd = C3(b, ((60, 14, 10), (138, 42, 32), (200, 96, 78)), 3.0); br = C3(b, ((52, 28, 14), (120, 72, 42), (176, 122, 82)), 3.0); return pal(b, m, sk, hair=((44, 16, 10), (110, 46, 30), (168, 90, 64)), vest=rd, hide=br, legs=np.where(b.z > bh('lowerleg.l').z + 0.3, br, sk), head=skull(b, m, sk, rgb(40, 40, 48)), body=np.where(b.z < HP.z + 0.06, br, sk), fur=((140, 120, 90), (226, 210, 176), (255, 250, 230)), leather=((40, 22, 12), (102, 64, 38), (158, 112, 74)), claw=((60, 44, 66), (134, 108, 142), (200, 176, 206)), eye=(255, 80, 50), metal=((98, 94, 90), (228, 222, 214)))
    m.paint(FORM, paint, glow=[EYE], strength=0.4)


@form
def orccaster():
    m = Hero(KK, OUT, 'Orccaster', 'knight', 'orc', dye=dict(skin=(rgb(52, 56, 58), rgb(186, 192, 188)), hair=(rgb(16, 16, 18), rgb(100, 100, 110)))); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); orcface(m, 1.22, (0, -0.12, 0.14), female='tusk'); hp = m.hp; m.ball(hp(0, 0.05, 0.11), (0.09, 0.1, 0.07), HAIR, 'head', g=0.3); ring(m.bits, hp(0, 0.05, 0.2), V((0, 0.1, 1)), 0.03, 0.08, 0.022, TRIM, 'head', sides=10); [tg(hp(0, 0.05, 0.23), (0.6 * math.sin(a), 0.6 * math.cos(a), 1), 0.18, 0.06, HAIR, part=m.hair, rings=4) for a in np.linspace(0, 6.28, 9)[:-1]]
    [m.ball(hp(0, -0.17 - 0.012 * i, -0.2 - 0.065 * i), (0.05 - 0.002 * i, 0.045, 0.045), HAIR, 'head', g=0.6, seg=9, rings=6) for i in range(6)]; ring(m.bits, hp(0, -0.235, -0.57), V((0, 0, 1)), 0.03, 0.04, 0.018, TRIM, 'head', sides=9); [tg(hp(0, -0.24, -0.58), (0.3 * j, 0, -1), 0.14, 0.04, HAIR, part=m.hair, rings=4) for j in (-1, 0, 1)]; [tg(hp(0.05 * s, -0.14, -0.14), (0.3 * s, -0.3, -1), 0.16, 0.05, HAIR, part=m.hair, rings=5) for s in (1, -1)]
    vest(m, CLOTH); [cord(m, [HD + V((0.13 * s, 0.14, -0.02)), HD + V((0.24 * s, 0.0, -0.05)), (m.front(0.2 * s, CH.z + 0.08) or CH) + V((0, -0.03, 0)), (m.front(0.05 * s, CH.z - 0.14) or CH) + V((0, -0.03, 0))], 0.055, TEAL, 'chest', n=14, sides=6, flat=0.5) for s in (1, -1)]; [m.belt(dz, 0.07, CLOTH, th=0.035) for dz in (0.06, 0.14)]
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.3, 0.95, 0.03, 0.035, TEAL, th=0.03); rings(m, f'lowerarm.{x}', (0.32, 0.93), 0.035, 0.05, 0.02, CLOTH, 13); m.ball(m.on(f'lowerarm.{x}', 0.62)[0] + V((0, -m.on(f'lowerarm.{x}', 0.62)[2] - 0.04, 0)), (0.05, 0.02, 0.06), FIN, f'lowerarm.{x}', g=0.9)
    gown_(m, 0.16, 0.42, w=0.05, folds=6, r0=0.31); fringe(m, FUR, 0.3, 30, 0.12, w=0.06)
    for s, x in SIDES: f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.1, 0.09), (0.15, 0.27, 0.1), HEAD, f'toes.{x}', g=0.6); [m.ball((f.x + 0.07 * j, f.y - 0.33, 0.06), (0.042, 0.06, 0.05), HEAD, f'toes.{x}', g=0.7) for j in (-1.5, -0.5, 0.5, 1.5)]
    hl = m.staff(-0.5, 0.62, 0.032, LEATHER, wob=0.02); m.ball(hl(0, 0.66, 0), 0.07, BONE, 'hand.r', g=0.7); [tg(hl(0.05 * s, 0.66, 0), hl(1.0 * s, 0.4, 0) - hl(0, 0, 0), 0.2, 0.06, BONE, 'hand.r', bend=hl(0, 1, 0) - hl(0, 0, 0), bendk=0.7) for s in (1, -1)]; [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.032, 0.07, 0.014, FIN, 'hand.r', sides=9) for y in (-0.05, 0.05)]
    def paint(b):
        sk = tskin(b, m, GREY, (40, 40, 52)); pl = C3(b, ((38, 8, 30), (92, 28, 76), (148, 74, 128)), 2.5); cr = C3(b, ((80, 6, 24), (168, 26, 56), (228, 86, 108)), 3.0); nv = C3(b, ((20, 22, 58), (56, 60, 116), (112, 118, 176)), 3.0); a = np.arctan2(b.x, -b.y); d = HP.z + 0.1 - b.z; cl = np.where((np.abs(a) < 0.5 - 1.1 * d), cr, pl); tri = np.abs(np.mod(b.z * 9 + b.ax * 5, 1) - 0.5) * 2; te = mix(cr, nv, ss(0.45, 0.55, tri)); out = pal(b, m, sk, hair=((16, 16, 18), (48, 48, 54), (100, 100, 110)), vest=np.where(b.z < HP.z + 0.1, cl, cr), teal=te, legs=sk, head=skull(b, m, sk, rgb(40, 40, 48)), body=zones(b, m, sk, cr, pl, 0.35), fur=((14, 14, 34), (40, 40, 74), (84, 86, 128)), leather=((60, 40, 24), (134, 98, 64), (190, 152, 110)), trim=C3(b, ((60, 36, 18), (134, 90, 52), (190, 144, 98))), eye=(255, 80, 50)); return np.where((b.pid == FIN)[..., None], C3(b, ((20, 70, 90), (60, 140, 166), (140, 206, 222))), out)
    m.paint(FORM, paint, glow=[EYE], strength=0.4)


DWARF = dict(leg=1.72, sh=0.42, arm=1.18, w=1.12, ak=1.1, lk=1.15, hk=1.3, fk=1.35, toes=0, fingers=3, waist=1.08, wide=1.55, spine=0.95, bend={'chest': 5, 'head': -5})
def boot(m, pid, top, t=0.45, cap=None):      # stout, to mid shin
    for s, x in SIDES: m.cuff(f'lowerleg.{x}', t, 1.05, 0.04, 0.05, pid, th=0.03, sides=13); m.cuff(f'lowerleg.{x}', t - 0.08, t + 0.18, 0.07, 0.07, top, th=0.03, sides=13); f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.1, 0.09), (0.15, 0.27, 0.115), pid, f'toes.{x}', g=0.6); m.ball((f.x, f.y - 0.1, 0.02), (0.155, 0.275, 0.035), LEATHER, f'toes.{x}', g=0.3); cap and m.ball((f.x, f.y - 0.24, 0.1), (0.13, 0.15, 0.1), cap, f'toes.{x}', g=0.7)
def greatbeard(m, L, wide, n=9):      # laid out in a fan over the breast, plaits at its sides
    hp = m.hp
    for row, (y, z, k) in enumerate(((-0.13, -0.09, 1.0), (-0.17, -0.12, 0.92), (-0.2, -0.1, 0.8))):
        for j in range(n): u = 2 * j / (n - 1) - 1; m.tg(hp(0.13 * u, y + 0.07 * u * u, z), (wide * u, -0.42 - 0.12 * row, -1), L * k * (1 - 0.38 * u * u), 0.1, HAIR, part=m.hair, flat=0.6, rings=8, bend=V((0, 0.35, -1)), bendk=0.9)
    [m.tg(hp(0.014 * s, -0.19, -0.05), (0.8 * s, -0.25, -0.75), 0.3, 0.06, HAIR, part=m.hair, rings=7, bend=V((0, 0, -1)), bendk=0.8) for s in (1, -1)]


@form
def ironguard():
    m = Hero(KK, OUT, 'Ironguard', 'knight', 'dwarf', dye=dict(skin=(rgb(44, 40, 42), rgb(164, 158, 160)), hair=(rgb(110, 34, 6), rgb(240, 124, 44))), tuck=0.84); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.3, at=(0, -0.09, 0.16), brow=0.9, jaw=1.1, eye=(0.024, 0.012, 0.014)); hp = m.hp
    ax = V((0, 0.05, 1)).normalized(); lathe(m, hp(0, 0.01, 0.045), ax, [(0, 0.2), (0.05, 0.208), (0.1, 0.205), (0.2, 0.18), (0.29, 0.125), (0.34, 0.06), (0.355, 0.0)], METAL, 'head', 20); ring(m.bits, hp(0, 0.01, 0.055), ax, 0.2, 0.06, 0.018, METAL, 'head', sides=20); slab(m, [(hp(0, 0, 0).x + a, hp(0, 0, 0).z + c) for a, c in ((-0.035, 0.09), (0.035, 0.09), (0.022, -0.05), (-0.022, -0.05))], hp(0, -0.215, 0).y, hp(0, -0.17, 0).y, METAL, 'head', 0.8)
    for s in (1, -1): N.panel(m.bits, [hp(0.12 * s, -0.085, 0.06), hp(0.12 * s, -0.095, -0.03), hp(0.1 * s, -0.105, -0.12)], 0.13, 0.03, METAL, 'head', taper=0.4)
    greatbeard(m, 0.66, 0.55, 9); [[m.ball(hp(0.19 * s, -0.05 - 0.01 * i, -0.12 - 0.06 * i), (0.045, 0.045, 0.045), HAIR, 'chest', g=0.6, seg=8, rings=6) for i in range(6)] for s in (1, -1)]
    N.girdle(m.bits, m.btree, CH.z - 0.24, 0.0, 0.44, 0.03, CLOTH, 'chest', far=0.7); m.belt(0.05, 0.14, LEATHER, th=0.06); m.ball((m.front(0, HP.z + 0.12) or HP) + V((0, -0.08, 0)), (0.12, 0.03, 0.075), TRIM, 'hips', g=0.9); rows = [ring]; [N.panel(m.bits, [p + q * (0.045 + 0.02 * t) + V((0, 0, -0.2 * t)) for t in np.linspace(0, 1, 4)], 0.2, 0.025, CLOTH2, f"upperleg.{'l' if a > 0 else 'r'}", taper=0.1) for a in (-0.4, 0.4, -1.2, 1.2) for p, q in (m.at(a, HP.z + 0.08),) if p is not None]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.05), (0.23, 0.25, 0.13), FIN, 0.35, 0.6); m.shell(s, x, (0.14, 0, -0.05), (0.19, 0.21, 0.1), FIN, 0.7, 0.6); c, d, r = m.on(f'upperarm.{x}', 0.8); ring(m.bits, c, d, r + 0.015, 0.12, 0.03, CLOTH2, f'upperarm.{x}', sides=14)
        m.cuff(f'lowerarm.{x}', 0.05, 1.0, 0.07, 0.045, METAL2, th=0.035); rings(m, f'lowerarm.{x}', (0.1, 0.92), 0.07, 0.06, 0.022, TRIM, 13); h = bh(f'hand.{x}'); m.cuff(f'hand.{x}', -0.1, 0.5, 0.02, 0.02, LEATHER, th=0.02); [ring(m.bits, *(lambda c, d, r: (c, d, r + 0.015))(*m.on(f'upperleg.{x}', t)), 0.09, 0.03, CLOTH2, f'upperleg.{x}', sides=14) for t in (0.55, 0.8)]; m.cuff(f'lowerleg.{x}', -0.05, 0.5, 0.05, 0.075, CLOTH2, th=0.03)
    boot(m, LEATHER, LEATHER, 0.55, METAL2); hl = m.staff(-0.15, 0.6, 0.032, LEATHER); slab_h(m, hl, 0.62, (0.2, 0.12, 0.13)); shield(m, [(0.36 * math.cos(a), 0.36 * math.sin(a)) for a in np.linspace(0, 6.28, 19)[:-1]], METAL2, TRIM)
    def paint(b):
        sk = C3(b, ((66, 52, 48), (136, 112, 104), (190, 164, 152)), 5.0); sc = np.sin(b.z * 62) * np.sin(b.x * 62 + np.floor(b.z * 20) * 1.57); dm = C3(b, ((22, 28, 26), (62, 72, 66), (120, 132, 120)), 3.0); ml = mix(dm, dm * 0.4, ss(0.1, 0.8, sc)); gd = C3(b, ((60, 48, 34), (138, 116, 84), (204, 184, 148)), 3.0); fi = mix(gd, dm * 0.5, ss(0.3, 0.9, sc)); st = MT(b, (94, 90, 84), (232, 226, 212)); dk = C3(b, ((26, 24, 26), (64, 60, 64), (118, 112, 116)), 3.0)
        return b.layer(np.where(b.z > CH.z - 0.1, dk, ml), ((LEGS, np.where(b.z < 0.24, dk * 0.6, ml)), (HEAD, facepaint(b, m, sk, rgb(40, 20, 20), rgb(120, 60, 50)))) + base_(b, sk, HAIR=HR3(b, ((112, 30, 4), (222, 92, 18), (255, 164, 74))), CLOTH=ml, CLOTH2=ml, FIN=fi, LEATHER=((18, 18, 20), (50, 48, 52), (98, 94, 100)), METAL=st, METAL2=MT(b, (66, 62, 64), (184, 176, 172)), TRIM=MT(b, (104, 66, 24), (226, 178, 98))) + ((EYE, rgb(255, 200, 40) * one(b)),))
    m.paint(FORM, paint, glow=[EYE], strength=1.0)
def slab_h(m, hl, y, r):      # a square hammer's head across the haft
    a, d, w = r; vs = [hl(x * a, y + z * w, q * d) for x in (-1, 1) for z, q in ((-1, -1), (-1, 1), (1, 1), (1, -1))]; vs2 = [hl(x * (a + 0.05), y + z * w * 0.7, q * d * 0.7) for x in (-1, 1) for z, q in ((-1, -1), (-1, 1), (1, 1), (1, -1))]
    f = [(k, (k + 1) % 4, 4 + (k + 1) % 4, 4 + k) for k in range(4)] + [(k, 8 + k, 8 + (k + 1) % 4, (k + 1) % 4) for k in range(4)] + [(4 + k, 4 + (k + 1) % 4, 12 + (k + 1) % 4, 12 + k) for k in range(4)] + [(11, 10, 9, 8), (12, 13, 14, 15)]; m.bits.add(vs + vs2, f, METAL, 0.7, 'hand.r')
METAL2 = 36


@form
def firebinder():
    m = Hero(KK, OUT, 'Firebinder', 'knight', 'dwarf', dye=dict(skin=(rgb(44, 40, 42), rgb(164, 158, 160)), hair=(rgb(110, 34, 6), rgb(240, 124, 44)))); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.3, at=(0, -0.09, 0.16), brow=1.0, jaw=1.1, eye=(0.024, 0.012, 0.014)); hp = m.hp; mane(m, 0.5, 0.09, n=11, a0=1.0, cap=(0.135, 0.15, 0.135)); [tg(hp(0.02 * s, -0.12, 0.17), (1 * s, 0.35, 0.3), 0.3, 0.09, HAIR, part=m.hair, flat=0.5, rings=7, bend=V((0, 0.2, -1)), bendk=1.4) for s in (1, -1)]; brows(m, HAIR, 0.1); greatbeard(m, 0.6, 0.4, 9)
    d = V((-0.3, -1, 0.08)).normalized(); c = hp(-0.055, -0.15, 0.025); lathe(m, c, d, [(0, 0.075), (0.04, 0.085), (0.08, 0.08), (0.085, 0.055)], METAL, 'head', 14); m.ball(c + d * 0.08, (0.055, 0.022, 0.055), GLOW, 'head', d.to_track_quat('-Y', 'Z'), 1); ring(m.bits, hp(0, 0.0, 0.045), V((0.0, 0.05, 1)), 0.148, 0.04, 0.016, LEATHER, 'head', sides=16)
    N.girdle(m.bits, m.btree, CH.z - 0.24, 0.0, 0.42, 0.028, CLOTH, 'chest', far=0.7); buckle(m, 0.05, 0.12)
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.35, 0.95, 0.06, 0.04, FIN, th=0.03); rings(m, f'lowerarm.{x}', (0.38, 0.9), 0.06, 0.05, 0.02, TRIM, 13); m.cuff(f'hand.{x}', -0.15, 0.7, 0.02, 0.02, LEATHER, th=0.02); m.ball(bh(f'lowerleg.{x}') + V((0, -0.16, 0.06)), (0.13, 0.05, 0.13), METAL, f'lowerleg.{x}', g=0.7); N.panel(m.bits, [p + q * (0.05 + 0.05 * t) + V((0, 0, -0.24 * t)) for p, q in (m.at(0.8 * s, HP.z + 0.06),) for t in np.linspace(0, 1, 4)], 0.24, 0.03, CLOTH, f'upperleg.{x}', taper=0.1); c, dd, r = m.on(f'upperarm.{x}', 0.35); ring(m.bits, c, dd, r + 0.012, 0.06, 0.02, LEATHER, f'upperarm.{x}', sides=14)
    boot(m, LEATHER, METAL, 0.3); hl = m.staff(-1.0, 1.0, 0.03, WOOD, wob=0.01); [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.03, 0.1, 0.014, CLAW, 'hand.r', sides=9) for y in (-0.2, 0.25)]
    def paint(b):
        sk = tskin(b, m, ((44, 40, 42), (104, 98, 100), (164, 158, 160)), (40, 20, 30)); gy = C3(b, ((34, 32, 36), (86, 82, 88), (140, 136, 142)), 3.0); ol = C3(b, ((60, 44, 10), (134, 104, 40), (190, 160, 88)), 3.0); br = C3(b, ((46, 26, 14), (108, 68, 42), (164, 118, 82)), 3.0); body = np.where((b.ax < 0.3) & (b.z > HP.z), br, sk); return b.layer(body, ((LEGS, np.where(b.z < 0.3, rgb(44, 42, 46) * b.occ, ol)), (HEAD, facepaint(b, m, sk, rgb(40, 20, 20), rgb(120, 60, 50)))) + base_(b, sk, HAIR=HR3(b, ((112, 34, 4), (224, 100, 22), (255, 172, 82))), CLOTH=gy, FIN=br, LEATHER=((16, 16, 18), (46, 44, 48), (92, 88, 94)), METAL=((56, 58, 66), (124, 128, 140), (190, 194, 206)), TRIM=MT(b, (104, 66, 24), (216, 160, 80)), WOOD=((104, 62, 22), (196, 140, 72), (240, 200, 132)), CLAW=((40, 80, 10), (110, 160, 40), (180, 220, 100))) + ((EYE, rgb(255, 120, 40) * one(b)), (GLOW, rgb(90, 255, 80) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.8)


GNOME = dict(leg=1.2, sh=0.27, arm=1.12, w=0.86, ak=0.8, lk=0.78, hk=1.05, fk=1.0, toes=0, fingers=3, wide=1.35, spine=0.88, waist=1.05, belly=0.45, bend={'chest': 5, 'head': -5})
def bigears(m, L=0.1): [m.ball(m.hp(0.175 * s, 0.03, 0.01), (0.035, 0.09 * L / 0.1, 0.12 * L / 0.1), HEAD, 'head', rot((0, 0, 1), -0.5 * s), g=0.6) for s in (1, -1)]
def shoes3(m, pid):
    for s, x in SIDES: f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.1, 0.08), (0.115, 0.23, 0.095), pid, f'toes.{x}', g=0.6); m.ball((f.x, f.y - 0.1, 0.02), (0.12, 0.235, 0.03), LEATHER, f'toes.{x}', g=0.3); m.cuff(f'lowerleg.{x}', 0.72, 1.1, 0.03, 0.02, pid, th=0.03)


@form
def gnome():
    m = Hero(KK, OUT, 'Gnome', 'knight', 'gnome', dye=dict(skin=(rgb(30, 78, 10), rgb(168, 218, 104)), hair=(rgb(96, 88, 74), rgb(214, 206, 182))), bald=True, keep=(HAIR,)); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.7, at=(0, -0.06, 0.28), brow=0.7, jaw=1.1, eye=(0.022, 0.01, 0.015)); hp = m.hp; bigears(m); [m.ball(hp(0, -0.09 + 0.05 * i, 0.185 + 0.022 * i - 0.008 * i * i), (0.036, 0.045, 0.03), HAIR, 'head', g=0.3) for i in range(6)]; brows(m, HAIR, 0.05); [tg(hp(0.012 * j, -0.13, -0.17), (0.1 * j, -0.2, -1), 0.13, 0.04, HEAD, rings=4) for j in (-1, 0, 1)]
    N.girdle(m.bits, m.btree, SP.z + 0.02, 0.0, CH.z - SP.z + 0.18, 0.02, CLOTH, 'chest', far=0.5); m.belt(0.04, 0.07, TRIM, th=0.03)
    for s, x in SIDES: rings(m, f'upperarm.{x}', (0.75,), 0.015, 0.16, 0.03, CLOTH, 12); m.cuff(f'lowerarm.{x}', 0.4, 0.95, 0.025, 0.025, FIN, th=0.02); c, d, r = m.on(f'lowerleg.{x}', 0.45); m.ball(c, (r + 0.04, r + 0.04, 0.12), TUNIC, f'lowerleg.{x}', g=0.4)
    shoes3(m, FIN); hl = m.staff(-0.08, 0.06, 0.026, LEATHER); m.blade(hl, [(-0.08, 0.08, 0.05), (-0.055, 0.055, 0.08), (-0.05, 0.05, 0.34), (0, 0.004, 0.46)], METAL, th=0.025); shield(m, [(0.24 * math.cos(a), 0.28 * math.sin(a)) for a in np.linspace(0, 6.28, 9)[:-1]], METAL, METAL)
    def paint(b):
        sk = C3(b, ((30, 78, 10), (92, 160, 40), (168, 218, 104)), 5.0); tu = C3(b, ((48, 38, 20), (112, 94, 58), (166, 148, 104)), 2.5); tr = C3(b, ((36, 36, 22), (88, 88, 60), (140, 140, 104)), 2.5); body = np.where(b.ax > abs(bh('lowerarm.l').x) - 0.03, sk, tu); body = np.where((b.z > HD.z + 0.04) & (b.ax < 0.13), sk, body); return b.layer(np.where(b.z < HP.z + 0.05, tr, body), ((LEGS, np.where(b.z < 0.16, rgb(120, 78, 42) * b.occ, tr)), (HEAD, facepaint(b, m, sk, rgb(20, 60, 10), rgb(60, 110, 30)))) + base_(b, sk, HAIR=HR3(b, ((30, 18, 10), (76, 48, 28), (130, 90, 60))), CLOTH=tu, TUNIC=tr, TRIM=((60, 40, 16), (138, 100, 52), (194, 154, 98)), FIN=((66, 38, 16), (148, 98, 54), (204, 154, 102)), LEATHER=((30, 18, 10), (76, 50, 32), (124, 90, 64)), METAL=MT(b, (74, 82, 96), (202, 212, 224))) + ((EYE, rgb(220, 255, 235) * one(b)),))
    m.paint(FORM, paint, glow=[EYE], strength=0.7)


@form
def sparkwright():
    m = Hero(KK, OUT, 'Sparkwright', 'knight', 'gnome', dye=dict(skin=(rgb(78, 92, 10), rgb(222, 232, 122)), hair=(rgb(96, 88, 74), rgb(214, 206, 182))), bald=True, keep=(HAIR,)); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); visage(m, 1.7, at=(0, -0.06, 0.28), brow=0.7, jaw=1.1, eye=(0.022, 0.012, 0.017)); hp = m.hp; bigears(m, 0.125); m.ball(hp(0, 0.03, 0.12), (0.135, 0.15, 0.075), HAIR, 'head', g=0.35)
    for s in (1, -1): [tg(hp(0.055 * s + 0.02 * j, 0.0 + 0.03 * (j % 2), 0.17), (0.35 * s + 0.15 * j, -0.05, 1), 0.3 - 0.03 * abs(j), 0.075, HAIR, part=m.hair, flat=0.6, rings=6) for j in (-1, 0, 1, 2)]; tg(hp(0.01 * s, -0.175, -0.055), (1 * s, 0, -0.25), 0.2, 0.055, HAIR, part=m.hair, rings=7, bend=V((0, 0, 1)), bendk=0.6)
    ring(m.bits, hp(0, 0.0, 0.06), V((0, 0.05, 1)), 0.142, 0.05, 0.016, METAL, 'head', sides=16); d = V((-0.3, -1, 0.05)).normalized(); c = hp(-0.062, -0.13, 0.02); lathe(m, c, d, [(0, 0.1), (0.05, 0.12), (0.09, 0.115), (0.095, 0.08)], METAL, 'head', 14); m.ball(c + d * 0.085, (0.095, 0.04, 0.095), GLOW, 'head', d.to_track_quat('-Y', 'Z'), 1)
    N.girdle(m.bits, m.btree, SP.z + 0.02, 0.0, CH.z - SP.z + 0.16, 0.018, CLOTH, 'chest', far=0.5); m.belt(0.03, 0.12, LEATHER, th=0.04); f = m.front(0, HP.z + 0.09) or HP; m.ball(f + V((0, -0.05, 0)), (0.06, 0.018, 0.045), METAL, 'hips', g=1); m.ball(f + V((0, -0.06, 0)), (0.035, 0.016, 0.024), LEATHER, 'hips', g=0.2)
    for s, x in SIDES:
        cord(m, [HP + V((0.14 * s, 0.24, 0.14)), HD + V((0.13 * s, 0.12, -0.06)), HD + V((0.15 * s, -0.03, -0.04)), (m.front(0.14 * s, CH.z + 0.05) or CH) + V((0, -0.035, 0)), (m.front(0.12 * s, SP.z + 0.12) or CH) + V((0, -0.035, 0)), (m.front(0.11 * s, HP.z + 0.12) or CH) + V((0, -0.035, 0))], 0.036, LEATHER, 'chest', n=18, sides=6, flat=0.5); m.ball((m.front(0.14 * s, CH.z + 0.05) or CH) + V((0, -0.06, 0)), (0.035, 0.014, 0.035), METAL, 'chest', g=1)
        rings(m, f'lowerarm.{x}', (0.5, 0.75), 0.015, 0.06, 0.022, LEATHER, 12); c, d, r = m.on(f'lowerleg.{x}', 0.35); m.ball(c, (r + 0.045, r + 0.045, 0.14), TUNIC, f'lowerleg.{x}', g=0.4); k = m.on(f'upperleg.{x}', 0.95)[0]; slab(m, [(k.x + a, k.z + z) for a, z in ((-0.08, 0.1), (0.08, 0.1), (0.075, -0.1), (-0.075, -0.1))], k.y - m.on(f'upperleg.{x}', 0.95)[2] - 0.035, k.y - 0.05, FIN, f'upperleg.{x}', 0.85)
    shoes3(m, LEATHER); hl = m.staff(-0.1, 0.06, 0.024, METAL); m.blade(hl, [(-0.05, 0.05, 0.05), (-0.03, 0.05, 0.1), (-0.05, 0.03, 0.22), (0, 0.004, 0.36)], METAL, th=0.02)
    def paint(b):
        sk = C3(b, ((78, 92, 10), (164, 184, 44), (222, 232, 122)), 5.0); wh = C3(b, ((146, 134, 124), (226, 218, 208), (255, 252, 246)), 2.5); gy = C3(b, ((40, 34, 36), (104, 94, 96), (170, 160, 160)), 2.5); body = np.where((b.ax < 0.25) & (b.z < HD.z + 0.02) & ~((b.ax < 0.05 + 0.4 * (b.z - CH.z - 0.02)) & (b.z > CH.z) & (b.y < 0)), wh, sk); return b.layer(np.where(b.z < HP.z + 0.05, gy, body), ((LEGS, np.where(b.z < 0.17, rgb(38, 34, 38) * b.occ, gy)), (HEAD, facepaint(b, m, sk, rgb(60, 60, 10), rgb(140, 120, 40)))) + base_(b, sk, HAIR=HR3(b, ((56, 62, 92), (124, 132, 172), (196, 202, 228))), CLOTH=wh, TUNIC=gy, FIN=((30, 26, 30), (76, 70, 76), (126, 120, 126)), LEATHER=((14, 12, 14), (42, 38, 42), (90, 84, 92)), METAL=MT(b, (70, 70, 84), (196, 198, 212))) + ((EYE, rgb(255, 170, 40) * one(b)), (GLOW, rgb(255, 236, 40) * one(b))))
    m.paint(FORM, paint, glow=[EYE, GLOW], strength=0.7)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
