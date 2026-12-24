# Northrend's Drakkari and iron dwarves, stood on the players' own troll and dwarf (Steve, 2026-12-24: one body for each kind; herokit.py).
# They were northmen.py's, on bodies of their own; the frost giant is still there.
#
#   drakkari        Drakkari Warrior: sky blue, an indigo crest, violet guards and belt, a flanged mace, a pale round shield in bronze
#   drakkarioracle  Drakkari Oracle: an orange crest, a blue tunic with a zigzag hem over a long tan robe, tan and bronze guards
#   irondwarf       Iron Rune-Smith: iron skin and a beard of iron slabs, studded brown leather, runes of cold light, a light-cored mace
#   ironrunner      Iron Rune-Shaper: the same in copper hair, bare hands full of light
#
#   python scripts/blender/northkin.py <KayKit Adventurers dir> <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oldtrolls import *
from oldtrolls import FORMS as _T, unpack
from oldkin import boot, FORMS as _K
from herokit import Hero
_T.clear(); _K.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
WOOD2, RUNE = 60, 61


def drakkari_(name, oracle):
    hair = (rgb(84, 26, 6), rgb(255, 150, 60)) if oracle else (rgb(16, 12, 70), rgb(96, 100, 226))
    m = Hero(KK, OUT, name, 'knight', 'troll', dye=dict(skin=(rgb(12, 56, 92), rgb(120, 200, 246)), hair=hair), bare=True); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); face(m, 1.15, tusk=0.3); crest(m, 0.46, 13, 0.075); beard(m, 0.13, 3); m.toeclaws(0.06, 0.06, 2)
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.5 if oracle else 0.25, 0.95, 0.03, 0.05, LEATHER, th=0.03, sides=13); rings(m, f'lowerarm.{x}', (0.5 if oracle else 0.27, 0.93), 0.05, 0.045, 0.024, TRIM, 13); rings(m, f'upperarm.{x}', (0.7, 0.92), 0.012, 0.05, 0.02, TRIM, 13); m.cuff(f'upperarm.{x}', 0.72, 0.9, 0.012, 0.015, LEATHER, th=0.02, sides=13)
        if oracle: c, d, r = m.on(f'upperarm.{x}', 0.7); [tg(c + V((0, math.cos(a) * r, math.sin(a) * r)), (-s, 0.1 * math.cos(a), 0.1 * math.sin(a)), 0.1, 0.05, TRIM, f'upperarm.{x}', flat=0.4, rings=3) for a in np.linspace(0, 6.28, 8)[:-1]]
        else: m.cuff(f'lowerleg.{x}', 0.1, 0.92, 0.03, 0.035, LEATHER, th=0.03, sides=13); rings(m, f'lowerleg.{x}', (0.12, 0.9), 0.045, 0.045, 0.022, TRIM, 13)
        cord(m, [(m.front((0.17 - 0.03 * t) * s, z) or CH) + V((0, -0.02, 0)) for t, z in ((0, CH.z + 0.14), (1, CH.z), (2, CH.z - 0.14), (3, SP.z + 0.06))], 0.024, TRIM, 'chest')
    if oracle:
        N.girdle(m.bits, m.btree, CH.z - 0.08, 0.0, 0.34, 0.02, CLOTH, 'chest', far=0.5); N.girdle(m.bits, m.btree, SP.z + 0.08, 0.0, 0.26, 0.02, CLOTH, 'spine', far=0.6)
        gown_(m, 0.1, 0.5, w=0.04, folds=8, r0=0.29); m.belt(0.1, 0.1, TRIM, th=0.045); m.ball((m.front(0, HP.z + 0.1) or HP) + V((0, -0.07, 0)), (0.075, 0.03, 0.055), LEATHER, 'hips', g=0.8)
        [tg(p + q * 0.06, (q.x * 0.35, q.y * 0.35, -1), 0.3 if k % 2 else 0.2, 0.11, TRIM if k % 2 else CLOTH, 'hips', flat=0.25, rings=4, profile=lambda t: 1 - t) for k in range(15) for p, q in (m.at(math.tau * k / 15 - math.pi, HP.z + 0.05),) if p is not None]
        shoes2(m)
    else:
        m.belt(0.07, 0.12, LEATHER, th=0.045); m.belt(0.12, 0.035, TRIM, off=0.02, th=0.045); f = m.front(0, HP.z + 0.05) or HP; N.panel(m.bits, [f + V((0, -0.05 - 0.02 * i, 0.02 - 0.09 * i)) for i in range(5)], 0.15, 0.02, HIDE, 'hips', taper=0.3)
        [N.panel(m.bits, [p + q * (0.04 + 0.05 * t) + V((0, 0, -0.3 * t)) for t in np.linspace(0, 1, 4)], 0.17, 0.028, LEATHER, f"upperleg.{'l' if a > 0 else 'r'}", taper=0.15) for a in (-1.8, -1.3, 1.3, 1.8) for p, q in (m.at(a, HP.z + 0.04),) if p is not None]
        hl = m.staff(-0.2, 0.62, 0.03, WOOD2); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); c = hl(0, 0.7, 0); m.ball(c, 0.12, METAL, 'hand.r', g=0.6); u, w = K.frame(d)
        for j in (-1, 0, 1):
            for k in range(6): a = math.tau * (k + 0.5 * j) / 6; q = u * math.cos(a) + w * math.sin(a); tg(c + d * 0.06 * j + q * 0.08, q + d * 0.55 * j, 0.16, 0.05, METAL, 'hand.r', sides=4, rings=3)
        tg(c + d * 0.08, d, 0.18, 0.06, METAL, 'hand.r', sides=4, rings=3); shield(m, [(0.36 * math.cos(a), 0.36 * math.sin(a)) for a in np.linspace(0, 6.28, 19)[:-1]], WOOD2, TRIM)
    def paint(b):
        sk = tskin(b, m, ((12, 56, 92), (52, 134, 190), (120, 200, 246)), (12, 32, 76)); vi = C3(b, ((22, 14, 60), (66, 50, 134), (124, 106, 196)), 3.0); tn = C3(b, ((96, 70, 38), (186, 152, 98), (236, 212, 160)), 3.0); bl = C3(b, ((14, 32, 92), (40, 78, 170), (96, 140, 220)), 3.0); pale_ = C3(b, ((120, 116, 128), (198, 194, 206), (246, 242, 248)), 3.0)
        q = pal(b, m, sk, hair=((84, 26, 6), (214, 88, 24), (255, 150, 60)) if oracle else ((16, 12, 70), (46, 42, 150), (96, 100, 226)), vest=bl, hide=pale_, leather=((90, 58, 26), (176, 128, 70), (228, 184, 122)) if oracle else ((22, 14, 60), (66, 50, 134), (124, 106, 196)), legs=sk, head=skull(b, m, sk, rgb(12, 20, 70)), body=sk if oracle else np.where((b.z < HP.z + 0.1), vi, sk), metal=((66, 62, 66), (206, 200, 196)), claw=((60, 52, 60), (150, 140, 140), (226, 216, 204)))
        return b.layer(q, ((TRIM, MT(b, (104, 62, 22), (232, 178, 96))), (WOOD2, C3(b, ((104, 84, 56), (184, 158, 116), (234, 214, 176)), 3.0)), *(((CLOTH, np.where(b.z < HP.z + 0.02, mix(tn, C3(b, ((70, 34, 14), (134, 74, 36), (186, 122, 72)), 3.0), ss(0.24, 0.16, b.z)), bl)),) if oracle else ())))
    m.paint(FORM, paint, glow=[EYE], strength=0.35)
@form
def drakkari(): drakkari_('Drakkari', False)
@form
def drakkarioracle(): drakkari_('Drakkarioracle', True)


def slab_(m, o, d, L, r, pid=HAIR, bend=V((0, 0, -1)), k=0.5): m.tg(o, d, L, r, pid, part=m.hair, flat=0.55, sides=5, rings=5, bend=bend, bendk=k, profile=lambda t: 1 if t < 0.8 else 0.75)      # a lock of iron, square at its end
def iron_(name, runner):
    m = Hero(KK, OUT, name, 'knight', 'dwarf', dye=dict(skin=(rgb(40, 40, 46), rgb(166, 162, 164)), hair=(rgb(74, 36, 16), rgb(206, 132, 78)) if runner else (rgb(48, 48, 54), rgb(178, 176, 178)), eyes=(rgb(90, 230, 255), rgb(170, 250, 255))), keep=(HAIR,)); m.w_ = 1.0; tg, HP, SP, CH, HD = unpack(m); m.head((0, -0.03, 0.19), None, 1.3); hp = m.hp
    for j, (n, z, L, o) in enumerate(((7, -0.1, 0.42, 0.0), (6, -0.13, 0.5, 0.05), (3, -0.13, 0.42, 0.1))):
        for i in range(n): u = 2 * i / (n - 1) - 1; slab_(m, hp(0.14 * u, -0.15 - o + 0.07 * u * u, z), (0.3 * u, -0.42, -1), L * (1 - 0.3 * abs(u)), 0.075, k=0.6)
    for s in (1, -1): slab_(m, hp(0.03 * s, -0.22, -0.06), (s, -0.3, -0.45), 0.28, 0.045, k=1.0)
    N.girdle(m.bits, m.btree, CH.z - 0.1, 0.0, 0.5, 0.02, LEATHER, 'chest', far=0.7)
    m.belt(0.07, 0.16, LEATHER, th=0.06); f = (m.front(0, HP.z + 0.08) or HP) + V((0, -0.07, 0)); m.ball(f, (0.17, 0.05, 0.12), METAL, 'hips', g=0.4)
    for P in ([(-0.08, -0.06), (-0.08, 0.06), (0, 0), (0.08, 0.06), (0.08, -0.06)], [(-0.08, -0.06), (0, 0.02), (0.08, -0.06)]): cord(m, [f + V((a, -0.055, c)) for a, c in P], 0.013, RUNE, 'hips')
    [N.panel(m.bits, [p + q * (0.05 + 0.08 * t) + V((0, 0, -0.03 - 0.24 * t)) for t in np.linspace(0, 1, 4)], 0.19, 0.028, LEATHER, f"upperleg.{'l' if a > 0 else 'r'}", taper=0.15) for a in (-2.2, -1.5, -0.8, 0.8, 1.5, 2.2) for p, q in (m.at(a, HP.z + 0.04),) if p is not None]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.07), (0.24, 0.26, 0.17), LEATHER, 0.35, 0.6); [m.ball(u + V((0.19 * s, 0.23 * math.sin(a), 0.03 + 0.16 * math.cos(a))), 0.026, METAL, f'upperarm.{x}', g=1, seg=6, rings=4) for a in np.linspace(-1.2, 1.2, 5)]
        m.cuff(f'lowerarm.{x}', 0.35, 1.05, 0.05, 0.07, LEATHER, th=0.035, sides=13); rings(m, f'lowerarm.{x}', (0.4, 0.98), 0.07, 0.05, 0.025, METAL, 13); m.cuff(f'lowerleg.{x}', -0.05, 0.6, 0.05, 0.05, LEATHER, th=0.035, sides=13); m.ball(bh(f'lowerleg.{x}') + V((0, -0.19, 0.02)), (0.09, 0.045, 0.1), METAL, f'lowerleg.{x}', g=0.5)
        c, d, r = m.on(f'upperarm.{x}', 0.75)      # runes of cold light on each arm, a ring of it on the gauntlet
        for P in (((-0.07, 0.9), (-0.02, 0.2), (0.03, 0.8), (0.08, 0.1)), ((-0.05, 1.5), (0.04, 1.3))): cord(m, [c + V((a * s, -math.cos(q) * (r + 0.008), math.sin(q) * (r + 0.008))) for a, q in P], 0.012, RUNE, f'upperarm.{x}')
        c, d, r = m.on(f'lowerarm.{x}', 0.7); cord(m, [c + V((0.075 * math.cos(a) * s, -(r + 0.085), 0.075 * math.sin(a))) for a in np.linspace(0, 6.28, 9)], 0.014, RUNE, f'lowerarm.{x}')
        if runner: h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); [tg(h.lerp(e, 0.8) + V((0, 0.13 * math.cos(a), 0.12 * math.sin(a))), (0.6 * s, 0.6 * math.cos(a), 0.8 + 0.5 * math.sin(a)), 0.24 + 0.08 * (k % 2), 0.034, RUNE, f'hand.{x}', bend=V((0, 0.3, 1)), bendk=1.4, rings=5) for k, a in enumerate(np.linspace(0, 6.28, 7)[:-1])]
    boot(m, LEATHER, LEATHER, 0.5, METAL)
    if not runner:
        hl = m.staff(-0.2, 0.42, 0.034, METAL); d = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); lathe(m, hl(0, 0.38, 0), d, [(0, 0.03), (0.02, 0.08), (0.44, 0.09), (0.47, 0.0)], RUNE, 'hand.r', 10); u, w = K.frame(d); ring(m.bits, hl(0, 0.4, 0), d, 0.03, 0.06, 0.07, METAL, 'hand.r', sides=10)
        [tg(hl(0, y, 0) + q * 0.07, q + d * 0.7, 0.19, 0.055, METAL, 'hand.r', sides=4, rings=4) for k in range(6) for q in (u * math.cos(math.tau * k / 6) + w * math.sin(math.tau * k / 6),) for y in (0.42, 0.58, 0.74)]
    def paint(b):
        sk = C3(b, [q * 255 for q in K.SKIN], 5.0); lt = C3(b, ((38, 24, 16), (92, 62, 42), (148, 108, 76)), 3.0); body = np.where(b.z < HP.z + 0.1, lt, sk)
        return b.layer(body, ((LEGS, lt), (HEAD, sk), (HAIR, HR3(b, ((74, 36, 16), (146, 84, 46), (206, 132, 78)) if runner else ((48, 48, 54), (112, 110, 114), (186, 184, 188)))), (LEATHER, lt), (METAL, MT(b, (52, 52, 58), (186, 186, 192))), (RUNE, mix(rgb(60, 180, 240), rgb(210, 250, 255), b.g))))
    m.paint(FORM, paint, glow=[RUNE], strength=0.9)
@form
def irondwarf(): iron_('Irondwarf', False)
@form
def ironrunner(): iron_('Ironrunner', True)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
