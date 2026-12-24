# The old world's trolls, made again to WoW's own proportions, each tribe its own people and no longer one body in four coats (Steve,
# 2026-12-23: every older mob held against a large picture of its own). Jungle and sand trolls are long and lean, forest and ice
# trolls broad and heavy; all stoop, bare two-toed feet, long hands, tusks, ears swept up.
#
#   troll            Skullsplitter / Bloodscalp Warrior: a fan of red hair, tan vest, dark breeches, a stone club, a planked shield
#   trollaxe         Bloodscalp Axe Thrower: a bound topknot, maroon vest, torn red breeches, wrapped shins, a hatchet
#   trollhexer       Bloodscalp Witch Doctor: the tall bristled mask, red hair behind, a red skirt hemmed with fur
#   foresttroll      Witherbark Troll: pale green, bald, white beard, dark studded vest, buckled breeches, heavy bracers
#   foresttrollaxe   Mossflayer Scout / Witherbark Axe Thrower: a green crest, orange shoulders, a hatchet
#   foresttrollhexer Witherbark Witch Doctor: the mask with a green plume, studded collar, a great tan bell of a skirt
#   sandtroll        Sandfury Executioner: pinkish tan, masked and hooded, wide leather shoulders, a great curved blade
#   sandtrollhexer   Sandfury Shadowcaster: a woman, blue plaits, a headband, a lavender skirt split over a hide apron
#   icetroll         Frostmane Troll / Headhunter: bright blue, a tall blue crest, dark vest, torn breeches, an ice axe
#   icetrollhexer    Frostmane Seer: broad and blue, a great crest, teal-toothed bands, a dark gown
#   mossflayer       Mossflayer Zombie: a dead forest troll, bandaged from chest to shin, one fur shoulder
#   mosscannibal     Mossflayer Cannibal: moss green, red crest, orange fur-edged shoulders, black and white bracers
#
#   python scripts/blender/oldtrolls.py <KayKit Adventurers dir> <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oldfolk import *
from oldfolk import FORMS as _C, gown_, boots, laces, buckle, shield, stave
from herokit import Hero
_C.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f

LEAN = dict(leg=3.0, sh=0.32, arm=1.62, w=0.88, ak=0.76, lk=0.66, hk=1.2, fk=1.4, waist=0.74, wide=1.45, toes=2, fingers=3, hump=0.45, bend={'spine': 6, 'chest': 15, 'head': -17})
BROAD = dict(leg=2.5, sh=0.42, arm=1.55, w=1.14, ak=1.12, lk=0.92, hk=1.35, fk=1.5, waist=0.92, wide=1.65, toes=2, fingers=3, hump=0.55, bend={'spine': 5, 'chest': 13, 'head': -15})
TEAL, BONE2, HIDE = CLOTH2, TUNIC2, FIN

def face(m, k=1.12, at=(0, -0.13, 0.12), female=False, tusk=0.26, ear=0.42, up=0.5):      # a long jaw and nose under a sloped brow, tusks, ears swept up
    def sculpt(hb):
        if female: hb(0, 0.03, 0.04, 0.12, 0.92, 1.1, 1.05); hb(0, -0.055, -0.05, 0.08, 0.95, 0.95, 1.15); hb(0, -0.085, -0.135, 0.04, 1, 0.95, 0.8); hb(0, -0.125, -0.01, 0.017, 0.85, 1.1, 1.7); hb(0, -0.115, -0.085, 0.024, 1.4, 0.8, 0.7); [(hb(0.045 * s, -0.12, 0.01, 0.024, 1.2, 0.9, 0.7, neg=True), hb(0.06 * s, -0.07, -0.03, 0.035)) for s in (1, -1)]; return
        hb(0, 0.05, 0.05, 0.13, 0.9, 1.15, 0.95); hb(0, -0.05, -0.05, 0.098, 0.95, 1.05, 1.15); hb(0, -0.1, -0.155, 0.06, 1.15, 1.05, 0.85); hb(0, -0.12, 0.05, 0.045, 1.9, 0.9, 0.6); hb(0, -0.165, 0.0, 0.026, 0.9, 1.1, 1.8); hb(0, -0.195, -0.045, 0.03, 0.9, 1.3, 0.85)
        for s in (1, -1): hb(0.052 * s, -0.145, 0.012, 0.03, 1.15, 0.9, 0.75, neg=True); hb(0.08 * s, -0.08, -0.05, 0.04)
    m.head(at, sculpt, k, ratio=0.2, smooth=2); m.eyes(0.048, 0.014, (0.02, 0.01, 0.011), -0.25); hp = m.hp
    for s in (1, -1): m.tg(hp(0.11 * s, 0.05, 0.02), (0.7 * s, 0.35, up), ear, 0.07, HEAD, flat=0.32, bend=V((0.1 * s, 0.2, 0.5)), bendk=0.5, sides=8, rings=8, profile=lambda t: 0.6 + 0.9 * t - 1.5 * t ** 2.2); tusk and m.tg(hp(0.055 * s, -0.14, -0.12), (0.75 * s, -0.65, 0.1), tusk, 0.04, BONE, bend=V((0, -0.1, 1)), bendk=1.5, rings=8); m.tg(hp(0.012 * s, -0.16, 0.058), (1 * s, 0.1, 0.35), 0.085, 0.022, HAIR, sides=5, rings=4)
def crest(m, L=0.42, n=13, w=0.075, z=0.13):      # hair stood up in a fan from brow to nape
    for i in range(n): t = i / (n - 1); a = -0.75 + 2.1 * t; [m.tg(m.hp(0.018 * j, 0.03 - 0.1 * math.cos(a) * (1 if t < 0.5 else 1.1), z - 0.12 * t * t + 0.02), (0.2 * j + 0.1 * math.sin(i * 2.2), math.sin(a) * 0.75, math.cos(a * 0.75)), L * (0.8 + 0.3 * math.sin(math.pi * min(1, t * 1.3)) + 0.06 * math.sin(i * 3)), w, HAIR, part=m.hair, flat=0.5, rings=5) for j in (-1, 1)]
def stalk(m, L=0.3):      # a topknot bound up into a stalk, a tuft at its end
    a, b = m.hp(0, 0.04, 0.15), m.hp(0, 0.07, 0.15 + L); m.ball(m.hp(0, 0.03, 0.08), (0.118, 0.14, 0.11), HAIR, 'head', g=0.3); tube(m, [a, a.lerp(b, 0.5), b], 0.036, HAIR, 'head', n=6, sides=8); [ring(m.bits, a.lerp(b, t), b - a, 0.036, 0.03, 0.014, CLOTH, 'head', sides=9) for t in (0.15, 0.4, 0.65, 0.9)]; [m.tg(b, (0.5 * math.sin(q), 0.5 * math.cos(q), 1), 0.16, 0.05, HAIR, part=m.hair, rings=4) for q in np.linspace(0, 6.28, 8)[:-1]]
def beard(m, L=0.2, n=5): [m.tg(m.hp(0.03 * j, -0.13, -0.19), (0.1 * j, -0.3, -1), L * (1 - 0.13 * abs(j)), 0.055, HAIR, part=m.hair, rings=6) for j in np.arange(n) - (n - 1) / 2]
def mask(m, plume=None, tusk=0):      # the witch doctor's: a skull's face under a board of white bristles as tall again, framed in dark wood
    hp = m.hp; m.ball(hp(0, -0.14, -0.035), (0.125, 0.075, 0.15), BONE, 'head', g=0.6, seg=14); [m.ball(hp(0.05 * s, -0.2, 0.0), (0.036, 0.028, 0.026), MOUTH, 'head', g=0) for s in (1, -1)]; [m.ball(hp(0.05 * s, -0.222, 0.0), (0.014, 0.01, 0.012), EYE, 'head', g=1) for s in (1, -1)]; m.tg(hp(0, -0.21, -0.02), (0, -0.3, -1), 0.09, 0.022, BONE, rings=4); [m.tg(hp(0.024 * j, -0.2 + 0.008 * j * j, -0.11), (0, -0.1, -1), 0.08, 0.02, BONE, rings=3, sides=5) for j in (-2, -1, 0, 1, 2)]
    ax = V((0, 0.12, 1)).normalized(); o = hp(0, -0.15, 0.07); H = 0.46 * m.hs
    N.panel(m.bits, [o + V((0, 0.03, 0)), o + ax * H * 0.5 + V((0, 0.03, 0)), o + ax * H * 1.0 + V((0, 0.03, 0))], 0.27, 0.045, LEATHER, 'head', taper=-0.2)
    for j in range(7): u = (j - 3) / 3; m.tg(o + V((0.112 * u, -0.02, 0.0)), (0.11 * u, 0.12, 1), H * 1.05 - 0.03 * abs(u), 0.056, BONE2, 'head', flat=0.6, rings=5, profile=lambda t: 0.8 + 0.3 * t if t < 0.95 else 0.7)
    [m.tg(o + V((0.142 * s, 0.0, -0.03)), (0.12 * s, 0.12, 1), H * 1.1, 0.045, LEATHER, 'head', flat=0.7, rings=5, profile=lambda t: 1 - 0.5 * t) for s in (1, -1)]; tusk and [m.tg(hp(0.07 * s, -0.17, -0.12), (0.35 * s, -0.45, -1), tusk, 0.045, BONE, bend=V((0.2 * s, -1, 0.6)), bendk=1.3, rings=9) for s in (1, -1)]; plume and [m.tg(o + ax * H * 0.9 + V((0.02 * j, 0.04, 0)), (0.25 * j, 0.1, 1), 0.26, 0.05, plume, 'head', flat=0.4, rings=5) for j in (-1, 0, 1)]
def vest(m, pid, far=0.6, h=0.42):      # open down the breast, its edges rolled
    HD, CH = m.HD, m.CH
    for s in (1, -1): cord(m, [HD + V((0.06 * s, 0.16, -0.02)), HD + V((0.2 * s * m_w(m), 0.02, -0.02)), (m.front(0.15 * s * m_w(m), CH.z + 0.08) or CH) + V((0, -0.015, 0)), (m.front(0.1 * s * m_w(m), CH.z - 0.12) or CH) + V((0, -0.015, 0)), (m.front(0.07 * s, m.SP.z + 0.08) or CH) + V((0, -0.015, 0))], 0.038, pid, 'chest', n=16, sides=6, flat=0.6)
def m_w(m): return m.w_
def make(name, base, **q): m = Man(KK, OUT, name, **{**base, **q}); m.w_ = {**base, **q}['w']; return m
def wraps(m, bone, t0, t1, n, pid, out=0.012, h=0.075): [ring(m.bits, c, (d + V((0.14 * (-1) ** i, 0.12, 0.06))).normalized(), r + out, h, 0.018, pid, bone, sides=12, bulge=0.008) for i, t in enumerate(np.linspace(t0, t1, n)) for c, d, r in (m.on(bone, t),)]
def pauldron(m, s, x, pid, rim, k=1.0):      # two lapped plates of hide sloping off the shoulder, their edges rolled
    u = bh(f'upperarm.{x}'); y = 0.25 * k
    for i, (a, b, zt) in enumerate(((-0.16, 0.2, 0.3), (0.06, 0.38, 0.17))):
        a, b = a * k, b * k; pr = [(a, zt - 0.02), (a + 0.02, zt + 0.045), ((a + b) / 2, zt + 0.02), (b, zt - 0.17 * k), (b - 0.03, zt - 0.2 * k), ((a + b) / 2, zt - 0.06)]; slab(m, [(u.x + q * s, u.z + z) for q, z in pr][::s], u.y - y * (1 - 0.1 * i), u.y + y * (1 - 0.1 * i), pid, 'chest', 0.8); cord(m, [u + V(((b - 0.01) * s, t * y * 0.85 * (1 - 0.1 * i), zt - 0.17 * k + 0.045 * (1 - t * t))) for t in (-1, -0.5, 0, 0.5, 1)], 0.024 * k, rim, 'chest', n=10, sides=6)
def tatters(m, pid, t=0.4, bone='lowerleg', n=8, L=0.14):      # breeches torn off at the shin
    for s, x in SIDES: c, d, r = m.on(f'{bone}.{x}', t); m.cuff(f'{bone}.{x}', t - 0.25, t, 0.012, 0.03, pid, th=0.02, sides=12); [m.tg(c + V((math.sin(a) * (r + 0.02), -math.cos(a) * (r + 0.02), 0.02)), (0.25 * math.sin(a), -0.25 * math.cos(a), -1), L * (0.7 + 0.5 * (i % 2)), 0.06, pid, f'{bone}.{x}', flat=0.3, rings=3) for i, a in enumerate(np.linspace(0, 6.28, n + 1)[:-1])]
def club(m):
    hl = m.staff(-0.2, 0.68, 0.034, LEATHER, wob=0.02); d = hl(1, 0, 0) - hl(0, 0, 0); lathe(m, hl(-0.17, 0.62, 0), d, [(0, 0.0), (0.03, 0.09), (0.12, 0.13), (0.3, 0.115), (0.44, 0.07), (0.5, 0.0)], METAL, 'hand.r', 9); [ring(m.bits, hl(x, 0.62, 0), d, 0.128, 0.035, 0.016, CORD, 'hand.r', sides=10) for x in (-0.03, 0.02)]
def hatchet(m, k=1.0, side='r'):
    hl = m.staff(-0.2, 0.62, 0.028, LEATHER, side=side); m.blade(hl, [(0.0, 0.1 * k, 0.36), (0.0, 0.3 * k, 0.28), (0.0, 0.34 * k, 0.48), (0.0, 0.3 * k, 0.7), (0.0, 0.08 * k, 0.6)], METAL, side=side, th=0.03); m.blade(hl, [(-0.05, 0.0, 0.42), (-0.2 * k, 0.0, 0.48), (-0.05, 0.0, 0.56)], METAL, side=side, th=0.03); [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.03, 0.05, 0.014, CORD, f'hand.{side}', sides=9) for y in (0.32, 0.62)]
CORD = 34
def tskin(b, m, c, deep=(20, 30, 50)): q = getattr(K, 'SKIN', None); return muscle(b, m, b.hide(*q) if q else C3(b, c, 4.0), rgb(*deep), 0.55)      # (a player's figure (herokit.py): his own, dyed to his tribe's)
def skull(b, m, sk, dark, paint=None):      # the face: sockets dark; a stripe of war paint if any
    hd = facepaint(b, m, sk, dark, dark * 1.4); HC, k = m.HC, m.hs
    if paint is not None: hd = mix(hd, paint, ss(0.075 * k, 0.05 * k, np.abs(b.z - HC.z + 0.03 * k)) * ss(0.02, 0.05, b.ax) * ss(0.1, 0.4, b.front) * 0.75)
    return hd
def zones(b, m, sk, vest_, legs, deep=0.62, sleeve=0.24, bare=True):      # skin, a vest open in a V, breeches from the hip
    CH, HP = m.CH, m.HP; w = m.w_; v = np.where((b.ax < sleeve * w) & (b.z > HP.z + 0.05), 1, 0); op = (b.ax < 0.07 + deep * 0.45 * np.clip(b.z - m.SP.z - 0.08, 0, 1)) & (b.y < m.CH.y - 0.02); body = np.where((v == 1) & ~op, vest_, sk); body = np.where(b.z > m.HD.z - 0.02, sk, body); return np.where(b.z < HP.z + 0.06, legs, body)
def pal(b, m, sk, **q):
    d = dict(HAIR=HR3(b, q['hair']), CLOTH=q['vest'], HIDE=q.get('hide', q['vest']), TEAL=q.get('teal', q['vest']), LEATHER=C3(b, q.get('leather', ((40, 24, 14), (104, 68, 42), (166, 118, 80)))), METAL=MT(b, *q.get('metal', ((92, 94, 100), (220, 222, 224)))), BONE=C3(b, ((150, 130, 88), (228, 214, 172), (255, 250, 230))), BONE2=C3(b, ((130, 134, 140), (218, 222, 226), (255, 255, 255))), CORD=C3(b, ((60, 38, 22), (138, 98, 60), (200, 156, 108))), CLAW=C3(b, q.get('claw', ((50, 14, 26), (124, 44, 62), (184, 96, 110)))), TRIM=q.get('trim', MT(b, (96, 90, 60), (214, 204, 150))), FUR=HR3(b, q.get('fur', ((92, 70, 48), (190, 164, 128), (244, 226, 196)))))
    return b.layer(q['body'], ((LEGS, q['legs']), (HEAD, q['head'])) + tuple((globals()[k], v) for k, v in d.items()) + ((MOUTH, rgb(16, 8, 10) * one(b)), (EYE, rgb(*q.get('eye', (255, 190, 70))) * one(b))))
def shins(b, sk, cl, z): return np.where(b.z < z, sk, cl)


@form
def troll():
    m = Hero(KK, OUT, 'Troll', 'knight', 'troll', dye=dict(skin=(rgb(34, 66, 112), rgb(150, 198, 232)), hair=(rgb(92, 8, 6), rgb(250, 92, 64))), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m); crest(m, 0.46); vest(m, CLOTH); m.belt(0.05, 0.08, LEATHER, th=0.035); cord(m, [(m.front(-0.07, CH.z - 0.1) or CH) + V((0, -0.03, 0)), (m.front(0, CH.z - 0.13) or CH) + V((0, -0.05, 0)), (m.front(0.07, CH.z - 0.1) or CH) + V((0, -0.03, 0))], 0.013, TRIM, 'chest', n=6, sides=5)
    for s, x in SIDES: wraps(m, f'lowerarm.{x}', 0.5, 0.95, 4, LEATHER); wraps(m, f'lowerleg.{x}', 0.55, 0.92, 4, LEATHER); c, d, r = m.on(f'upperleg.{x}', 0.75); ring(m.bits, c, d, r + 0.006, 0.09, 0.02, TEAL, f'upperleg.{x}', sides=13)
    tatters(m, HIDE, 0.18); m.toeclaws(0.05, 0.05, 2); club(m); shield(m, [(-0.26, 0.4), (0.26, 0.4), (0.33, 0.22), (0.33, -0.22), (0.26, -0.4), (-0.26, -0.4), (-0.33, -0.22), (-0.33, 0.22)], WOOD, TRIM, boss=False)
    def paint(b):
        sk = tskin(b, m, ((34, 66, 112), (82, 134, 186), (150, 198, 232))); dk = C3(b, ((22, 20, 24), (54, 50, 56), (104, 98, 104)), 3.0); wo = C3(b, ((96, 60, 20), (190, 140, 66), (240, 200, 120)), 7.0); wo = mix(wo, rgb(90, 56, 20), ss(0.06, 0.03, np.abs(np.mod(b.z * 7, 1) - 0.5))); ve = C3(b, ((72, 48, 34), (154, 110, 82), (208, 166, 132)), 3.0); lg = shins(b, sk, dk, bh('lowerleg.l').z - 0.12); return np.where((b.pid == WOOD)[..., None], wo, pal(b, m, sk, hair=((92, 8, 6), (196, 26, 18), (250, 92, 64)), vest=ve, hide=dk, teal=C3(b, ((70, 6, 8), (150, 22, 24), (214, 72, 64))), legs=lg, head=skull(b, m, sk, rgb(20, 26, 50), rgb(230, 236, 240)), body=zones(b, m, sk, ve, dk), trim=MT(b, (84, 62, 58), (178, 150, 140))))
    m.paint(FORM, paint, glow=[EYE], strength=0.4)
WOOD = 35


@form
def trollaxe():
    m = Hero(KK, OUT, 'Trollaxe', 'knight', 'troll', dye=dict(skin=(rgb(46, 76, 118), rgb(172, 208, 236)), hair=(rgb(60, 6, 8), rgb(226, 72, 56))), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m, tusk=0.16); stalk(m); vest(m, CLOTH); m.belt(0.05, 0.09, LEATHER, th=0.035)
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.45, 1.0, 0.03, 0.03, CLOTH, th=0.02); rings(m, f'lowerarm.{x}', (0.48, 0.95), 0.03, 0.035, 0.016, TRIM, 12); wraps(m, f'upperarm.{x}', 0.72, 1.0, 3, LEATHER)
    m.cuff('lowerleg.r', 0.35, 0.95, 0.025, 0.02, CLOTH, th=0.02); m.cuff('lowerleg.l', 0.35, 0.95, 0.025, 0.02, CLOTH, th=0.02); tatters(m, HIDE, 0.12); m.toeclaws(0.05, 0.05, 2); hatchet(m)
    def paint(b):
        sk = tskin(b, m, ((46, 76, 118), (104, 150, 196), (172, 208, 236))); rd = C3(b, ((66, 8, 6), (142, 26, 20), (206, 78, 62)), 3.0); ma = C3(b, ((44, 16, 22), (104, 44, 52), (160, 90, 94)), 3.0); return pal(b, m, sk, hair=((60, 6, 8), (150, 22, 20), (226, 72, 56)), vest=ma, hide=rd, legs=shins(b, sk, rd, bh('lowerleg.l').z - 0.08), head=skull(b, m, sk, rgb(30, 30, 50), rgb(238, 236, 232)), body=zones(b, m, sk, ma, rd))
    m.paint(FORM, paint, glow=[EYE], strength=0.4)


def fringe(m, pid, z=0.36, n=26, L=0.3, r=None, w=0.06):      # a hem of fur or grass hung round a skirt
    t = [K.surface([e]) for e in m.extra]
    for i in range(n):
        a = math.tau * i / n; q = V((math.sin(a), -math.cos(a), 0)); hit = [h for h in (K.hit(k, V((0, 0, z)) + q * 3, -q)[0] for k in t) if h]
        if hit: p = max(hit, key=lambda h: (h - V((0, 0, z))).length); m.tg(p + q * 0.005, q * 0.12 + V((0, 0, -1)), L * (0.85 + 0.25 * ((i * 7) % 4) / 3), w, pid, 'hips' if False else ('upperleg.l' if p.x > 0 else 'upperleg.r'), flat=0.4, rings=3)


@form
def trollhexer():
    m = Hero(KK, OUT, 'Trollhexer', 'knight', 'troll', dye=dict(skin=(rgb(52, 92, 126), rgb(182, 224, 240)), hair=(rgb(120, 20, 6), rgb(255, 140, 76))), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m, ear=0.4, tusk=0); mask(m, tusk=0.4); [tg(m.hp(0.09 * math.sin(a), 0.1 - 0.05 * math.cos(a), 0.08 - 0.12 * abs(math.sin(a * 0.5))), (0.9 * math.sin(a), 0.7, 0.1 - 0.6 * (i % 2)), 0.34, 0.075, HAIR, part=m.hair, flat=0.5, bend=V((0, 0, -1)), bendk=0.9) for i, a in enumerate(np.linspace(-2.4, 2.4, 13))]
    vest(m, CLOTH); [m.belt(dz, 0.06, LEATHER, off=0.01, th=0.04) for dz in (0.06, 0.14)]
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.5, 0.92, 0.03, 0.04, HIDE, th=0.02); [tg(c + V((math.sin(a) * r, 0, math.cos(a) * r)) if False else c + V((0, -math.sin(a) * r, math.cos(a) * r)), V((0.35 * s, -0.8 * math.sin(a), 0.8 * math.cos(a))), 0.12, 0.05, FUR, f'lowerarm.{x}', flat=0.5, rings=3) for t in (0.5, 0.92) for c, d, r in (m.on(f'lowerarm.{x}', t),) for a in np.linspace(0, 6.28, 10)[:-1]]; wraps(m, f'upperarm.{x}', 0.8, 0.95, 2, TRIM)
    gown_(m, 0.42, 0.42, w=0.06, folds=6, r0=0.23); fringe(m, FUR, 0.56, 34, 0.4, w=0.11); shoes2(m); stave(m, -0.35, 0.5, 0.035); hl = N.slot('r'); m.blade(hl, [(-0.05, 0.05, 0.48), (-0.1, 0.12, 0.6), (-0.06, 0.13, 0.74), (0.0, 0.06, 0.86)], CORD, th=0.04)
    def paint(b):
        sk = tskin(b, m, ((52, 92, 126), (112, 172, 204), (182, 224, 240))); rd = C3(b, ((90, 8, 14), (184, 32, 40), (238, 92, 88)), 3.0); ve = C3(b, ((52, 30, 20), (112, 74, 50), (168, 124, 92)), 3.0); return pal(b, m, sk, hair=((120, 20, 6), (226, 62, 24), (255, 140, 76)), vest=np.where(b.z < HP.z + 0.12, rd, ve), hide=C3(b, ((90, 32, 12), (178, 82, 36), (226, 138, 82))), legs=sk, head=skull(b, m, sk, rgb(20, 30, 50)), body=zones(b, m, sk, ve, rd))
    m.paint(FORM, paint, glow=[EYE], strength=0.4)
def shoes2(m):      # bare two-toed feet under a skirt, the legs being gone
    for s, x in SIDES: f = bh(f'foot.{x}'); m.ball((f.x, f.y - 0.05, 0.09), (0.12, 0.2, 0.1), HEAD, f'foot.{x}', g=0.6); [m.ball((f.x + 0.065 * j, f.y - 0.24, 0.07), (0.068, 0.12, 0.068), HEAD, f'toes.{x}', g=0.7) for j in (-1, 1)]; [m.ball((f.x + 0.065 * j, f.y - 0.33, 0.085), (0.04, 0.04, 0.035), CLAW, f'toes.{x}', g=0.7) for j in (-1, 1)]


@form
def foresttroll():
    m = Hero(KK, OUT, 'Foresttroll', 'knight', 'troll', dye=dict(skin=(rgb(74, 104, 86), rgb(216, 232, 214)), hair=(rgb(150, 158, 160), rgb(255, 255, 255))), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m, 1.15, tusk=0.14, ear=0.34, up=0.9); beard(m, 0.24, 5); vest(m, CLOTH); buckle(m, 0.05, 0.1)
    [m.ball(p + q * 0.012, (0.024, 0.024, 0.024), METAL, 'chest', g=1, seg=7, rings=5) for z in (CH.z + 0.06, CH.z - 0.08, CH.z - 0.2) for a in (-0.75, -0.5, 0.5, 0.75) for p, q in (m.at(a, z),) if p is not None]
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.2, 0.85, 0.04, 0.05, LEATHER, th=0.03); rings(m, f'lowerarm.{x}', (0.24, 0.8), 0.05, 0.07, 0.022, CLOTH, 13); [m.ball(c + V((0, -r - 0.07, 0)), (0.05, 0.02, 0.05), METAL, f'lowerarm.{x}', g=1) for c, d, r in (m.on(f'lowerarm.{x}', 0.52),)]; h = bh(f'hand.{x}'); m.cuff(f'hand.{x}', -0.1, 0.55, 0.015, 0.015, HIDE, th=0.02)
        for t in (0.35, 0.7): c, d, r = m.on(f'upperleg.{x}', t); ring(m.bits, c, d, r + 0.01, 0.05, 0.02, LEATHER, f'upperleg.{x}', sides=13); m.ball(c + V((0.03 * s, -r - 0.03, 0)), (0.05, 0.016, 0.045), METAL, f'upperleg.{x}', g=1)
        m.cuff(f'lowerleg.{x}', 0.3, 0.95, 0.03, 0.03, LEATHER, th=0.03); k = bh(f'lowerleg.{x}'); m.ball(k + V((0, -0.13, 0.02)), (0.1, 0.05, 0.1), LEATHER, f'lowerleg.{x}', g=0.7)
    m.toeclaws(0.06, 0.06, 2); club(m)
    def paint(b):
        sk = tskin(b, m, ((74, 104, 86), (146, 178, 152), (216, 232, 214)), (40, 60, 60)); dk = C3(b, ((20, 18, 22), (50, 46, 54), (100, 94, 104)), 3.0); lg = np.where(b.z < bt('lowerleg.l').z + 0.12, C3(b, ((50, 60, 110), (96, 110, 164), (152, 166, 208))), dk); return pal(b, m, sk, hair=((150, 158, 160), (218, 224, 226), (255, 255, 255)), vest=C3(b, ((28, 22, 44), (68, 58, 92), (120, 108, 150)), 3.0) * 0.8, hide=C3(b, ((60, 44, 10), (130, 106, 40), (186, 162, 88))), legs=lg, head=skull(b, m, sk, rgb(40, 50, 60), rgb(240, 244, 240)), body=zones(b, m, sk, dk, dk, 0.9), leather=((26, 22, 20), (68, 58, 52), (122, 108, 96)), metal=((110, 110, 90), (228, 226, 200)), claw=((90, 74, 60), (170, 150, 126), (220, 204, 180)))
    m.paint(FORM, paint, glow=[EYE], strength=0.35)


@form
def foresttrollaxe():
    m = Hero(KK, OUT, 'Foresttrollaxe', 'knight', 'troll', dye=dict(skin=(rgb(78, 96, 20), rgb(222, 226, 128)), hair=(rgb(4, 40, 30), rgb(70, 170, 130))), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m, 1.15, tusk=0.24, ear=0.36, up=0.9); crest(m, 0.26, 9, 0.05); vest(m, CLOTH); buckle(m, 0.05, 0.1); [m.belt(dz, 0.05, LEATHER, th=0.03) for dz in (0.17, 0.24)]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); pauldron(m, s, x, TEAL, CLOTH)
        m.cuff(f'lowerarm.{x}', 0.1, 0.95, 0.04, 0.05, LEATHER, th=0.03); [m.ball(c + V((0, -r - 0.07, 0)), (0.045, 0.02, 0.055), METAL, f'lowerarm.{x}', g=1) for t in (0.3, 0.7) for c, d, r in (m.on(f'lowerarm.{x}', t),)]; m.cuff(f'lowerleg.{x}', 0.05, 0.95, 0.045, 0.045, LEATHER, th=0.03); rings(m, f'lowerleg.{x}', (0.1, 0.5, 0.9), 0.05, 0.05, 0.024, HIDE, 13)
    m.toeclaws(0.06, 0.06, 2); hatchet(m, 1.1)
    def paint(b):
        sk = tskin(b, m, ((78, 96, 20), (156, 174, 58), (222, 226, 128)), (40, 60, 20)); lg = C3(b, ((60, 62, 8), (142, 132, 30), (206, 190, 82)), 3.0); lg = mix(lg, C3(b, ((20, 56, 8), (56, 112, 24), (112, 164, 66))), ss(0.09, 0.03, np.abs(b.ax - 0.17)) * (b.y < 0.1)); bl = C3(b, ((18, 20, 60), (46, 50, 120), (98, 102, 176)), 3.0); return pal(b, m, sk, hair=((4, 40, 30), (18, 104, 76), (70, 170, 130)), vest=C3(b, ((60, 46, 20), (128, 104, 56), (186, 160, 104))), teal=C3(b, ((110, 40, 14), (206, 96, 46), (246, 158, 102)), 3.0), hide=C3(b, ((50, 40, 34), (110, 94, 80), (168, 150, 130))), legs=np.where(b.z < 0.2, sk, lg), head=skull(b, m, sk, rgb(40, 50, 40), rgb(244, 240, 200)), body=zones(b, m, sk, bl, lg, 0.7), leather=((40, 26, 18), (98, 70, 50), (154, 120, 92)))
    m.paint(FORM, paint, glow=[EYE], strength=0.35)


@form
def foresttrollhexer():
    m = Hero(KK, OUT, 'Foresttrollhexer', 'knight', 'troll', dye=dict(skin=(rgb(62, 96, 18), rgb(206, 226, 124)), hair=(rgb(14, 70, 6), rgb(140, 226, 84))), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m, 1.15, ear=0.34, tusk=0); mask(m, HAIR); [tg(m.hp(0.1 * s, -0.16, -0.08), (0.9 * s, -0.2, -0.3 - 0.3 * j), 0.18, 0.05, HAIR, part=m.hair, flat=0.5, rings=4) for s in (1, -1) for j in range(3)]
    lathe(m, HD + V((0, 0.0, -0.16)), V((0, -0.3, 1)), [(0, 0.34), (0.1, 0.29), (0.13, 0.25), (0.05, 0.27)], CLOTH, 'chest', 18); [tg(HD + V((0.27 * math.sin(a), -0.02 - 0.27 * math.cos(a), -0.17 + 0.06 * (1 - math.cos(a)) - 0.05)), (0.5 * math.sin(a), -0.6 * math.cos(a), -0.6), 0.12, 0.04, BONE, 'chest', rings=4) for a in np.linspace(-1.3, 1.3, 9)]
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.2, 0.9, 0.04, 0.05, LEATHER, th=0.03); rings(m, f'lowerarm.{x}', (0.24, 0.86), 0.05, 0.05, 0.02, TRIM, 13); [m.ball(c + V((0, -r - 0.07, 0)), (0.025, 0.02, 0.03), BONE, f'lowerarm.{x}', g=1) for t in (0.4, 0.55, 0.7) for c, d, r in (m.on(f'lowerarm.{x}', t),)]; [tg(m.on(f'upperarm.{x}', 0.75)[0] + V((0.03 * j, -m.on(f'upperarm.{x}', 0.75)[2] - 0.01, 0.05)), (0.1 * j, -0.3, -1), 0.13, 0.04, BONE2, f'upperarm.{x}', flat=0.4, rings=4) for j in (-1, 0, 1)]; wraps(m, f'upperarm.{x}', 0.72, 0.8, 2, TEAL)
    [m.belt(dz, 0.07, LEATHER, off=0.01, th=0.045) for dz in (0.06, 0.15)]; gown_(m, 0.1, 0.72, w=0.05, folds=7, r0=0.3); shoes2(m); stave(m, -0.35, 0.5, 0.035); hl = N.slot('r'); m.blade(hl, [(-0.05, 0.05, 0.48), (-0.1, 0.12, 0.6), (-0.06, 0.13, 0.74), (0.0, 0.06, 0.86)], CORD, th=0.04)
    def paint(b):
        sk = tskin(b, m, ((62, 96, 18), (138, 176, 56), (206, 226, 124)), (30, 60, 20)); tn = C3(b, ((78, 58, 34), (156, 128, 88), (210, 184, 140)), 2.5); br = C3(b, ((44, 20, 10), (104, 56, 32), (160, 102, 70))); d = HP.z + 0.1 - b.z; a = np.arctan2(b.x, -b.y); zig = np.abs(np.mod(a * 2.2, 1) - 0.5) * 2; bl = C3(b, ((20, 40, 90), (56, 92, 166), (120, 156, 214))); cl = mix(tn, bl, ss(0.02, -0.01, d - 0.18 - 0.3 * np.exp(-(a / 0.3) ** 2) - 0.12 * zig) * (d > 0)); cl = mix(cl, br, ss(0.02, -0.01, d - 0.1 - 0.3 * np.exp(-(a / 0.22) ** 2) - 0.08 * zig)); cl = np.where(b.z < 0.32, mix(br, br * 0.5, ss(0.3, 0.8, np.sin(a * 40))), cl); dk = C3(b, ((44, 32, 24), (98, 76, 58), (152, 126, 102)), 3.0)
        return pal(b, m, sk, hair=((14, 70, 6), (60, 160, 26), (140, 226, 84)), vest=np.where(b.z < HP.z + 0.1, cl, dk), teal=bl, legs=sk, head=skull(b, m, sk, rgb(30, 50, 30)), body=zones(b, m, sk, dk, tn, 0.0), claw=((90, 74, 60), (170, 150, 126), (220, 204, 180)))
    m.paint(FORM, paint, glow=[EYE], strength=0.4)


@form
def sandtroll():
    m = Hero(KK, OUT, 'Sandtroll', 'knight', 'troll', dye=dict(skin=(rgb(96, 62, 48), rgb(226, 192, 170)), hair=(rgb(14, 14, 20), rgb(90, 90, 108))), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m, tusk=0, ear=0.36); hp = m.hp; m.ball(hp(0, 0.03, 0.06), (0.135, 0.15, 0.13), CLOTH, 'head', g=0.4, seg=16, rings=10); m.ball(hp(0, -0.1, -0.13), (0.13, 0.145, 0.1), CLOTH, 'head', g=0.5, seg=14); m.tg(hp(0, -0.12, -0.09), (0, -1, -0.25), 0.15, 0.13, CLOTH, sides=10, rings=6); ring(m.bits, hp(0, 0.02, -0.03), V((0, 0.2, 1)), 0.14, 0.09, 0.02, CLOTH, 'head', sides=16); lathe(m, HD + V((0, -0.05, -0.14)), V((0, -0.35, 1)), [(0, 0.24), (0.08, 0.21), (0.16, 0.16)], CLOTH, 'chest', 14); 0
    for s, x in SIDES:       # shoulders of dark leather, wide as his arms are long, tipped with brass
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.03, 0, 0.06), (0.24, 0.24, 0.12), HIDE, 0.3, 0.6, bone='chest'); slab(m, [(u.x + a * s, u.z + c) for a, c in ((-0.18, 0.1), (0.26, -0.1), (0.42, -0.06), (0.32, 0.16), (-0.12, 0.3))][::s], u.y - 0.2, u.y + 0.2, HIDE, 'chest', 0.86); tg(u + V((0.3 * s, 0, 0.0)), (1 * s, 0, 0.05), 0.24, 0.12, TRIM, 'chest', flat=0.6, rings=5); cord(m, [HD + V((0.08 * s, -0.16, -0.06)), (m.front(0.12 * s, CH.z) or CH) + V((0, -0.02, 0)), (m.front(0.16 * s, SP.z + 0.1) or CH) + V((0, -0.02, 0))], 0.04, HIDE, 'chest', n=10, sides=6, flat=0.5)
        wraps(m, f'lowerarm.{x}', 0.4, 0.95, 5, CLOTH); [m.ball(c + V((0, -r - 0.045, 0)), 0.024, TRIM, f'lowerarm.{x}', g=1, seg=7, rings=5) for t in (0.6, 0.75) for c, d, r in (m.on(f'lowerarm.{x}', t),)]; wraps(m, f'upperarm.{x}', 0.86, 0.96, 1, HIDE); c, d, r = m.on(f'upperleg.{x}', 0.6); ring(m.bits, c, d + V((0.2 * s, 0, 0.2)), r + 0.012, 0.05, 0.018, LEATHER, f'upperleg.{x}', sides=13)
    N.girdle(m.bits, m.btree, SP.z + 0.1, 0.0, 0.1, 0.03, LEATHER, 'spine', far=0.5); buckle(m, 0.03, 0.09); tatters(m, HIDE, 0.55); m.toeclaws(0.05, 0.05, 2)
    hl = m.staff(-0.2, 0.2, 0.03, LEATHER); m.blade(hl, [(-0.06, 0.08, 0.2), (-0.06, 0.12, 0.36), (-0.02, 0.18, 0.55), (0.02, 0.22, 0.75), (0.0, 0.24, 0.95), (-0.1, 0.16, 1.12), (-0.2, -0.17, 1.2)], METAL, th=0.035); m.blade(hl, [(-0.12, 0.13, 0.16), (-0.1, 0.12, 0.24)], TRIM, th=0.05)
    def paint(b):
        sk = tskin(b, m, ((96, 62, 48), (178, 134, 112), (226, 192, 170)), (70, 40, 40)); dk = C3(b, ((22, 18, 26), (58, 50, 66), (108, 98, 118)), 3.0); gr = C3(b, ((18, 24, 34), (48, 60, 76), (96, 112, 130)), 3.0); br = MT(b, (100, 90, 30), (218, 206, 120)); return pal(b, m, sk, hair=((14, 14, 20), (40, 40, 52), (90, 90, 108)), vest=gr, hide=dk, trim=br, legs=shins(b, sk, dk, bt('lowerleg.l').z + 0.3), head=skull(b, m, sk, rgb(30, 20, 30), rgb(240, 236, 230)), body=zones(b, m, sk, sk, dk), metal=((86, 92, 116), (232, 236, 250)), claw=((60, 24, 28), (130, 70, 72), (180, 120, 118)), leather=((40, 36, 16), (92, 84, 48), (146, 138, 94)))
    m.paint(FORM, paint, glow=[], strength=0)


@form
def sandtrollhexer():
    m = Hero(KK, OUT, 'Sandtrollhexer', 'mage', 'troll', dye=dict(skin=(rgb(92, 88, 66), rgb(226, 220, 192)), hair=(rgb(14, 16, 60), rgb(96, 104, 180))), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m, 1.05, (0, -0.06, 0.18), female=True, tusk=0.07, ear=0.26, up=0.35); hp = m.hp; m.ball(hp(0, 0.045, 0.075), (0.122, 0.145, 0.12), HAIR, 'head', g=0.3, seg=14); ring(m.bits, hp(0, 0.0, 0.085), V((0, -0.12, 1)), 0.142, 0.065, 0.018, TEAL, 'head', sides=16); [ring(m.bits, hp(0.16 * s, 0.06, -0.05), V((1, 0, 0)), 0.035, 0.014, 0.008, TRIM, 'head', sides=10) for s in (1, -1)]
    for s in (1, -1): P = [hp(0.11 * s, 0.05, -0.05), CH + V((0.18 * s, -0.12, 0.2)), CH + V((0.17 * s, -0.22, -0.04)), SP + V((0.16 * s, -0.2, 0.14))]; Q = [curve_(P, i / 10) for i in range(11)]; [m.ball(c, (0.045, 0.042, 0.055), HAIR, 'chest', g=0.6, seg=8, rings=6) for c in Q]; [ring(m.bits, Q[i], V((0, 0, 1)), 0.048, 0.05, 0.016, CORD, 'chest', sides=9) for i in (5, 9)]
    vest(m, CLOTH); cord(m, [(m.front(-0.05, CH.z - 0.14) or CH) + V((0, -0.03, 0)), (m.front(0.05, CH.z - 0.14) or CH) + V((0, -0.03, 0))], 0.014, TRIM, 'chest', n=4, sides=5); buckle(m, 0.05, 0.1)
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.45, 1.02, 0.02, 0.02, HIDE, th=0.02); rings(m, f'lowerarm.{x}', (0.45,), 0.025, 0.05, 0.02, CORD, 12); wraps(m, f'upperarm.{x}', 0.62, 0.72, 2, CLOTH); h = bh(f'hand.{x}'); m.cuff(f'hand.{x}', -0.2, 0.7, 0.012, 0.012, HIDE, th=0.015)
    gown_(m, 0.24, 0.4, w=0.03, r0=0.25); fringe(m, BONE2, 0.44, 24, 0.3, w=0.05); shoes2(m); stave(m, -0.7, 0.55, 0.03, CORD); hl = N.slot('r'); m.blade(hl, [(-0.03, 0.04, 0.5), (-0.03, 0.12, 0.62), (0.02, 0.2, 0.7), (0.12, 0.2, 0.76)], CORD, th=0.04)
    def paint(b):
        sk = tskin(b, m, ((92, 88, 66), (172, 166, 134), (226, 220, 192)), (70, 60, 50)); la = C3(b, ((64, 46, 78), (134, 108, 150), (190, 168, 204)), 3.0); hd = C3(b, ((22, 22, 16), (66, 66, 52), (126, 124, 102)), 5.0); d = HP.z + 0.1 - b.z; cl = np.where((b.y < 0) & (b.ax < 0.04 + 0.17 * d), hd, la); cl = np.where((b.y < 0) & (np.abs(b.ax - 0.055) < 0.016) & (d > 0.4), rgb(206, 198, 160) * one(b), cl); cl = np.where((b.z < 0.42), hd * 0.7, cl); dk = C3(b, ((28, 20, 36), (70, 54, 82), (122, 102, 136)), 3.0)
        return pal(b, m, sk, hair=((14, 16, 60), (40, 46, 122), (96, 104, 180)), vest=np.where(b.z < HP.z + 0.1, cl, dk), hide=C3(b, ((22, 24, 32), (58, 62, 76), (110, 114, 130))), teal=C3(b, ((40, 24, 84), (92, 66, 156), (150, 126, 206))), legs=sk, head=skull(b, m, sk, rgb(40, 30, 40)), body=zones(b, m, sk, dk, la, 0.5, 0.2), trim=MT(b, (130, 90, 30), (240, 206, 120)))
    m.paint(FORM, paint, glow=[], strength=0)


def frosty(b, m): return tskin(b, m, ((10, 42, 116), (38, 106, 198), (116, 184, 246)), (10, 20, 90))
@form
def icetroll():
    m = Hero(KK, OUT, 'Icetroll', 'knight', 'troll', dye=dict(skin=(rgb(10, 42, 116), rgb(116, 184, 246)), hair=(rgb(6, 14, 70), rgb(84, 126, 232))), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m, 1.15, tusk=0.3, ear=0.38, up=0.8); crest(m, 0.52, 11, 0.08); beard(m, 0.12, 3); vest(m, CLOTH); m.belt(0.05, 0.08, LEATHER, th=0.04); m.ball((m.front(0, HP.z + 0.09) or HP) + V((0, -0.045, 0)), (0.08, 0.02, 0.03), BONE, 'hips', g=1)
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.35, 1.0, 0.035, 0.035, LEATHER, th=0.03); rings(m, f'lowerarm.{x}', (0.4, 0.62), 0.04, 0.06, 0.02, HIDE, 13); [m.ball(c + V((0, -r - 0.065, 0)), 0.03, TEAL, f'lowerarm.{x}', g=1, seg=8, rings=5) for c, d, r in (m.on(f'lowerarm.{x}', 0.8),)]; [tg(m.on(f'upperarm.{x}', 0.8)[0] + V((0.04 * j, -m.on(f'upperarm.{x}', 0.8)[2] - 0.01, 0.06)), (0.1 * j, -0.3, -1), 0.14, 0.045, BONE, f'upperarm.{x}', flat=0.4, rings=4) for j in (-1, 0, 1)]; wraps(m, f'upperarm.{x}', 0.76, 0.8, 1, TEAL)
    wraps(m, 'lowerleg.l', 0.2, 0.9, 6, LEATHER); tatters(m, HIDE, 0.1); [m.tg(p + V((0, -0.004, 0)), (0.6 * (-1) ** i, -0.05, 0.4), 0.08, 0.016, CORD, f"upperleg.{'l' if s > 0 else 'r'}", rings=3) for s in (1, -1) for i in range(5) for p in (m.front(bh('upperleg.l').x * s * (1 + 0.1 * i), HP.z - 0.14 - 0.06 * i, m.wtree),) if p]; m.toeclaws(0.06, 0.06, 2); hatchet(m, 1.1)
    def paint(b):
        sk = frosty(b, m); dk = C3(b, ((24, 14, 38), (60, 42, 82), (108, 88, 138)), 3.0); gn = C3(b, ((14, 18, 44), (40, 48, 92), (86, 98, 150)), 3.0); return pal(b, m, sk, hair=((6, 14, 70), (22, 52, 164), (84, 126, 232)), vest=dk, hide=gn, teal=C3(b, ((20, 110, 120), (70, 196, 196), (170, 240, 232))), legs=shins(b, sk, gn, bh('lowerleg.l').z - 0.05), head=skull(b, m, sk, rgb(8, 16, 60)), body=zones(b, m, sk, dk, gn, 0.85), leather=((26, 28, 30), (70, 72, 70), (122, 124, 118)), metal=((40, 130, 140), (190, 250, 240)), claw=((30, 20, 70), (74, 60, 130), (130, 116, 184)))
    m.paint(FORM, paint, glow=[EYE], strength=0.35)


@form
def icetrollhexer():
    m = Hero(KK, OUT, 'Icetrollhexer', 'knight', 'troll', dye=dict(skin=(rgb(10, 42, 116), rgb(116, 184, 246)), hair=(rgb(6, 14, 70), rgb(84, 126, 232))), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m, 1.15, tusk=0.28, ear=0.4, up=0.7); crest(m, 0.56, 13, 0.09); [tg(m.hp(0.12 * s, 0.03, 0.05), (0.2 * s, -0.1, -1), 0.42, 0.06, HAIR, part=m.hair, flat=0.55, rings=7) for s in (1, -1)]; [m.belt(dz, 0.07, LEATHER, off=0.01, th=0.045) for dz in (0.06, 0.15)]; vest(m, CLOTH)
    teeth = lambda bone, t, n, out: [tg(c + V((0, -math.sin(a) * (r + out), math.cos(a) * (r + out))), (0.9 * (1 if c.x > 0 else -1), 0, 0), 0.09, 0.055, TEAL, bone, flat=0.35, rings=3) for c, d, r in (m.on(bone, t),) for a in np.linspace(0, 6.28, n + 1)[:-1]]
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.4, 0.95, 0.03, 0.035, LEATHER, th=0.03); rings(m, f'lowerarm.{x}', (0.42, 0.93), 0.035, 0.04, 0.022, CORD, 13); teeth(f'lowerarm.{x}', 0.5, 9, 0.045); wraps(m, f'upperarm.{x}', 0.7, 0.82, 2, LEATHER); teeth(f'upperarm.{x}', 0.72, 9, 0.03)
    [tg(HD + V((0.24 * math.sin(a), -0.05 - 0.24 * math.cos(a), -0.12)), (0.4 * math.sin(a), -0.4 * math.cos(a), -1), 0.13, 0.07, TEAL, 'chest', flat=0.35, rings=3) for a in np.linspace(-1.2, 1.2, 7)]; tg(CH + V((0, -0.32, 0.0)), (0, -0.2, -1), 0.13, 0.06, HAIR, 'chest', rings=4)
    gown_(m, 0.1, 0.66, w=0.03, folds=7, r0=0.3); shoes2(m); stave(m, -0.35, 0.5, 0.035); hl = N.slot('r'); m.blade(hl, [(-0.05, 0.05, 0.48), (-0.1, 0.12, 0.6), (-0.06, 0.13, 0.74), (0.0, 0.06, 0.86)], METAL, th=0.04)
    def paint(b):
        sk = frosty(b, m); gy = C3(b, ((26, 26, 34), (70, 68, 82), (124, 120, 138)), 2.5); mr = C3(b, ((50, 12, 30), (112, 40, 62), (170, 88, 108))); te = C3(b, ((16, 100, 116), (60, 184, 190), (160, 240, 234))); a = np.arctan2(b.x, -b.y); d = HP.z + 0.1 - b.z; zig = np.abs(np.mod(a * 2.6, 1) - 0.5) * 2; cl = mix(gy, te, ss(0.02, -0.01, d - 0.12 - 0.3 * np.exp(-(a / 0.35) ** 2) - 0.14 * zig)); cl = mix(cl, mr, ss(0.02, -0.01, d - 0.06 - 0.28 * np.exp(-(a / 0.28) ** 2) - 0.1 * zig)); cl = np.where(b.z < 0.3, mix(mr, mr * 0.4, ss(0.2, 0.7, np.sin(a * 34))), cl)
        return pal(b, m, sk, hair=((6, 14, 70), (22, 52, 164), (84, 126, 232)), vest=np.where(b.z < HP.z + 0.1, cl, mr), teal=te, legs=sk, head=skull(b, m, sk, rgb(8, 16, 60)), body=zones(b, m, sk, sk, gy), leather=((40, 26, 34), (94, 68, 80), (150, 118, 130)), metal=((40, 110, 70), (170, 230, 180)), claw=((30, 20, 70), (74, 60, 130), (130, 116, 184)))
    m.paint(FORM, paint, glow=[EYE], strength=0.4)


@form
def mossflayer():
    m = Hero(KK, OUT, 'Mossflayer', 'knight', 'troll', dye=dict(skin=(rgb(110, 98, 72), rgb(246, 236, 208)), hair=(rgb(150, 144, 128), rgb(255, 255, 246))), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m, 1.15, tusk=0.1, ear=0.36, up=0.8); crest(m, 0.22, 7, 0.05); beard(m, 0.14, 5); vest(m, CLOTH); m.belt(0.12, 0.1, BONE2, th=0.045)
    for s, x in SIDES: wraps(m, f'upperleg.{x}', 0.15, 0.92, 7, BONE2, 0.0, 0.085); wraps(m, f'lowerleg.{x}', 0.05, 0.6, 5, BONE2, 0.0, 0.085); wraps(m, f'upperarm.{x}', 0.45, 0.95, 4, BONE2, 0.0, 0.08); m.cuff(f'lowerarm.{x}', 0.3, 0.72, 0.035, 0.035, LEATHER, th=0.03); rings(m, f'lowerarm.{x}', (0.36, 0.66), 0.04, 0.03, 0.02, TRIM, 13); wraps(m, f'lowerarm.{x}', 0.82, 1.0, 2, CLOTH)
    pauldron(m, 1, 'l', CLOTH, LEATHER); u = bh('upperarm.l'); [tg(u + V((0.1 + 0.2 * math.cos(a) * 0.6, 0.26 * math.sin(a), 0.03)), (0.9 * math.cos(a), 0.5 * math.sin(a), -0.7), 0.18, 0.07, FUR, 'chest', flat=0.5, rings=4) for a in np.linspace(-1.7, 1.7, 13)]; [m.belt(dz, 0.07, BONE2, th=0.02) for dz in (0.0, 0.2, 0.27)]; m.claws(0.09, 0.05, n=3); m.toeclaws(0.07, 0.06, 2)
    def paint(b):
        sk = tskin(b, m, ((110, 98, 72), (196, 182, 146), (246, 236, 208)), (90, 70, 50)); wr = C3(b, ((84, 68, 56), (158, 138, 118), (216, 200, 180)), 5.0); wr = mix(wr, rgb(116, 48, 30), ss(0.58, 0.8, b.noise(2.2, 3, 5)) * 0.7); wr = mix(wr, wr * 0.5, ss(0.35, 0.9, np.sin(b.z * 44 + b.x * 6)) * 0.5); mr = C3(b, ((44, 24, 26), (96, 60, 60), (150, 108, 104)), 3.0); gn = C3(b, ((44, 50, 14), (104, 112, 46), (164, 170, 96))); out = pal(b, m, sk, hair=((150, 144, 128), (222, 216, 200), (255, 255, 246)), vest=mr, legs=np.where(b.z < 0.3, gn, wr), head=skull(b, m, sk, rgb(60, 50, 40), rgb(250, 244, 226)), body=zones(b, m, sk, mr, wr, 0.8), leather=((40, 22, 16), (88, 56, 42), (140, 100, 78)), claw=((40, 36, 20), (96, 90, 60), (150, 144, 104)), eye=(190, 255, 120)); return np.where((b.pid == BONE2)[..., None], wr, out)
    m.paint(FORM, paint, glow=[EYE], strength=0.45)


@form
def mosscannibal():
    m = Hero(KK, OUT, 'Mosscannibal', 'knight', 'troll', dye=dict(skin=(rgb(44, 66, 12), rgb(176, 200, 88)), hair=(rgb(96, 6, 8), rgb(255, 96, 76))), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m, 1.15, tusk=0.14, ear=0.36, up=0.9); crest(m, 0.48, 11, 0.08); vest(m, HIDE); [m.belt(dz, 0.08, LEATHER, th=0.045) for dz in (0.06, 0.16)]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); pauldron(m, s, x, CLOTH, LEATHER, 1.05); [tg(u + V((s * (0.1 + 0.16 * math.cos(a)), 0.28 * math.sin(a), 0.03)), (0.9 * s * math.cos(a), 0.5 * math.sin(a), -0.6), 0.2, 0.08, FUR, 'chest', flat=0.5, rings=4) for a in np.linspace(-1.8, 1.8, 14)]
        for bone, a0, a1 in ((f'lowerarm.{x}', 0.1, 0.8), (f'lowerleg.{x}', 0.25, 0.85)): m.cuff(bone, a0, a1, 0.04, 0.04, TEAL, th=0.03); c, d, r = m.on(bone, a0); up = V((1, 0, 0)) if 'arm' in bone else V((0, 0, 1)); [tg(c + (V((0, -math.sin(q), math.cos(q))) if 'arm' in bone else V((math.sin(q), -math.cos(q), 0))) * (r + 0.02), (V((-0.6 * s, -math.sin(q), math.cos(q))) if 'arm' in bone else V((math.sin(q), -math.cos(q), 0.6))), 0.15, 0.075, FUR, bone, flat=0.5, rings=3) for q in np.linspace(0, 6.28, 12)[:-1]]
    [N.panel(m.bits, [p + q * (0.05 + 0.05 * t) + V((0, 0, -0.34 * t)) for t in np.linspace(0, 1, 4)], 0.18, 0.025, HIDE, f"upperleg.{'l' if a > 0 else 'r'}", taper=0.6) for a in (-0.55, 0.55, -1.2, 1.2) for p, q in (m.at(a, HP.z + 0.05),) if p is not None]; [tg((m.front(0.04 * j, HP.z + 0.03) or HP) + V((0, -0.03, 0)), (0.1 * j, -0.2, -1), 0.22, 0.07, FUR, 'hips', flat=0.5, rings=4) for j in (-1, 0, 1)]; m.toeclaws(0.06, 0.06, 2)
    hl = m.staff(-0.12, 0.12, 0.03, LEATHER); m.blade(hl, [(-0.06, 0.06, 0.12), (-0.05, 0.1, 0.2), (-0.03, 0.11, 0.38), (0.02, 0.08, 0.52), (0.07, 0.075, 0.62)], METAL, th=0.03)
    def paint(b):
        sk = tskin(b, m, ((44, 66, 12), (104, 136, 36), (176, 200, 88)), (24, 44, 10)); og = C3(b, ((96, 40, 10), (188, 98, 38), (240, 160, 92)), 3.0); ol = C3(b, ((78, 48, 10), (160, 114, 34), (216, 172, 88)), 3.0); a = np.arctan2(b.y, b.z); tri = np.where(np.mod(b.z * 9, 1) > np.abs(np.mod((b.x + b.y) * 9, 1) - 0.5) * 2, 1.0, 0.0); bw = mix(rgb(34, 26, 24) * one(b), rgb(226, 214, 194), tri) * b.occ; return pal(b, m, sk, hair=((96, 6, 8), (206, 24, 22), (255, 96, 76)), vest=og, hide=ol, teal=bw, legs=sk, head=skull(b, m, sk, rgb(30, 40, 10), rgb(244, 230, 180)), body=zones(b, m, sk, ol, sk, 0.8), claw=((90, 74, 50), (170, 150, 110), (220, 204, 160)))
    m.paint(FORM, paint, glow=[EYE], strength=0.4)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
