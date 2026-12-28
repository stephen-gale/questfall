# The raids' missing men (Steve, 2026-12-28: gap 3 of "What Questfall is still missing from WoW"): Wushoolay of the Edge of Madness and
# Muradin Bronzebeard of the Skybreaker, each a player's figure in his own WoW outfit, on dungeonmen.py's kit. Census: docs/raid-encounters.md.
#
#   HEROES=<models branch>/mobs python scripts/blender/raidmen.py - <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dungeonmen as D_
from dungeonmen import *
from dungeonmen import FORMS
FORMS.clear()

# Wushoolay: shoulders of lapped lames, dark plum and green; plum breeches and long gauntlets cuffed in green; a crest and a full
# beard of green, a shaman's mace.
PLUM = banded(((26, 12, 34), (74, 42, 84), (120, 78, 130)), ((14, 40, 34), (56, 112, 90)), 15.0, 0.72)
HIDE = scroll(((44, 26, 14), (106, 68, 36), (166, 120, 66)), (190, 140, 60), 12.0, 0.1)
def _(m):
    crest(m, 0.29, 13, 0.08); ruff(m, 0.13); beard(m, 0.15, HAIR, 0.06); ring(m.bits, m.hp(0, 0.0, 0.09), V((0, 0.05, 1)), 0.162, 0.05, 0.018, STRAP, 'head', sides=16)
    vest(m, VEST); beads(m, BONE, 0.17); bones(m, BONE, 2, 0.1); clasp(m, STRAP, 0.17, 0.12, METAL)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')      # (four lames down over the arm, by turns plum and green, a green plate at the neck)
        for i, (dx, dz, r) in enumerate(((0.02, 0.13, 0.25), (0.1, 0.09, 0.27), (0.18, 0.02, 0.27), (0.25, -0.07, 0.25))): m.shell(s, x, (dx, 0, dz), (r * 0.8, r * 1.15, r * 0.62), (SOLE, FIN, SOLE, FIN)[i], 0.35 + 0.18 * i, 0.6, bone='chest' if i < 3 else None)
        slab(m, [(u.x + a * s, u.z + c) for a, c in ((-0.13, 0.05), (0.0, 0.1), (0.02, 0.33), (-0.07, 0.37))][::s], u.y - 0.12, u.y + 0.12, FIN, 'chest', 0.7)
        m.cuff(f'lowerarm.{x}', 0.12, 1.0, 0.06, 0.025, CUFF, th=0.03); m.cuff(f'lowerarm.{x}', 0.04, 0.22, 0.13, 0.05, FIN, th=0.035); rings(m, f'lowerarm.{x}', (0.92,), 0.035, 0.07, 0.03, FIN, 13)
        rings(m, f'upperarm.{x}', (0.72, 0.86), 0.012, 0.035, 0.018, BONE, 13)
        furry(m, f'lowerleg.{x}', 0.2, 0.15, 11, 0.07, 0.3); rings(m, f'lowerleg.{x}', (0.35, 0.85), 0.03, 0.06, 0.028, TRIM, 13); m.cuff(f'lowerleg.{x}', 0.35, 0.85, 0.02, 0.02, STRAP, th=0.025)
    bigmaul(m, 0.85, -0.35, 0.62)
def breeches(b, m, o): return np.where((((b.pid[..., None] == LEGS) | ((b.pid[..., None] == 1) & (b.z < m.HP.z + 0.19))) & (b.z > 0.13) & (b.ax < 0.42)), cloth(b, PLUM), o)      # (up to his belt)
man('wushoolay', 'troll', 'knight', _, (None, HIDE, None, PLUM), split=0.13, last=breeches, barefoot=True, bare=True, light=(0.6, 1.0, 0.7), dye=dict(skin=((62, 84, 84), (168, 198, 196)), hair=((14, 74, 10), (96, 200, 40))),
    HAIR=((12, 66, 10), (46, 146, 24), (150, 220, 56)), VEST=((44, 26, 14), (106, 68, 36), (166, 120, 66)), STRAP=((18, 14, 18), (52, 42, 48), (92, 78, 84)), SOLE=((30, 14, 42), (76, 44, 92), (128, 88, 146)), FIN=((14, 52, 34), (44, 112, 74), (110, 176, 128)),
    CUFF=PLUM, FUR=((10, 60, 48), (60, 138, 108), (150, 206, 176)), METAL=((20, 74, 40), (120, 214, 140)), TRIM=((96, 62, 14), (214, 166, 66)), WOOD=((44, 30, 20), (104, 74, 48), (156, 118, 82)))

# Muradin Bronzebeard: the Lich King's war's plate, dark slate cut with lit blue runes; a shut helm with a crest between down-curled
# horns; the beard bound in a plait of copper rings to his belt; a silver hammer banded in gold, and an axe that burns blue.
SLATE = ((22, 26, 44), (68, 76, 104), (128, 140, 170))
def runes(base, k=13.0): return lambda b: mix(cloth(b, base), rgb(70, 190, 226) * one(b), 0.85 * ss(0.1, 0.03, np.abs(np.sin(b.x * k + 1.6 * np.sin(b.z * k * 0.8)) * np.sin(b.z * k + 1.3 * np.sin(b.y * k)))) * ss(-0.2, 0.3, np.sin(b.x * 9 + b.z * 7)))
def _(m):
    hp = m.hp; bowl(m, FIN, 0.94, True, METAL); m.tg(hp(0, -0.02, 0.32), (0, -0.1, 1), 0.07, 0.06, METAL, 'head', rings=4)
    slab(m, [(hp(a, 0, 0).x, hp(0, 0, c).z) for a, c in ((-0.055, 0.16), (0.0, 0.23), (0.055, 0.16), (0.0, 0.07))], hp(0, -0.19, 0).y, hp(0, -0.12, 0).y, SASH, 'head', 0.8)      # (the crest on his brow)
    for s in (1, -1):
        N.panel(m.bits, [hp(0.15 * s, -0.1, 0.06), hp(0.15 * s, -0.13, -0.08), hp(0.11 * s, -0.15, -0.17)], 0.12, 0.03, FIN, 'head', taper=0.35)      # (cheeks)
        ring(m.bits, hp(0.19 * s, 0.0, 0.1), V((1 * s, 0, 0.1)), 0.058, 0.06, 0.024, METAL, 'head', sides=12); m.tg(hp(0.2 * s, 0.0, 0.1), (1 * s, 0.0, 0.3), 0.36, 0.1, BONE, 'head', rings=11, bend=V((-0.5 * s, -0.55, -1)), bendk=2.0)      # (a horn out, down and forward)
        m.tg(hp(0.045 * s, -0.2, -0.09), (0.75 * s, -0.25, -0.65), 0.26, 0.085, HAIR, part=m.hair, flat=0.6, rings=6, bend=V((0, 0, -1)), bendk=0.9); q = hp(0.17 * s, -0.24, -0.29); ring(m.bits, q, V((0, 0, 1)), 0.03, 0.04, 0.016, TRIM, 'head', sides=9); m.tg(q, (0.1 * s, -0.1, -1), 0.1, 0.06, HAIR, part=m.hair, rings=4)
    beard(m, 0.24, HAIR, 0.1); a = hp(0, -0.25, -0.22); z = (m.front(0, m.HP.z + 0.02) or m.HP) + V((0, -0.1, -0.02)); P = [a.lerp(z, t) + V((0, -0.05 * math.sin(math.pi * t), 0)) for t in np.linspace(0, 1, 7)]      # (the plait)
    tube(m, P, lambda t: 0.055 + 0.012 * math.sin(t * 30), HAIR, 'chest', n=22, sides=9); [ring(m.bits, P[i], P[i] - P[i - 1], 0.056, 0.06, 0.018, TRIM, 'chest', sides=11) for i in (1, 2, 5)]; m.ball(P[6] + V((0, -0.03, 0.02)), (0.085, 0.05, 0.085), TRIM, 'hips', g=0.9); m.tg(P[6], (0, 0, -1), 0.17, 0.09, HAIR, 'hips', rings=4)
    limbs(m, FIN, METAL); m.belt(0.03, 0.12, SASH, th=0.05); tassets(m, FIN, 0.24, (-0.95, -0.45, 0.45, 0.95), 0.18); shoes(m, SOLE, 1.08); m.cuff('lowerarm.l', 0.1, 0.62, 0.08, 0.06, SASH, th=0.035); m.cuff('lowerarm.r', 0.1, 0.62, 0.08, 0.06, SASH, th=0.035); front_panel(m, CLOTH, 0.12, 0.42)
    for s, x in SIDES:      # a slab of a shoulder edged in steel, and a squared stump of a horn at its corner turned up
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.08, 0, 0.08), (0.46, 0.44, 0.34), SASH, 0.45, 0.6, bone='chest'); m.shell(s, x, (0.17, 0, -0.05), (0.38, 0.4, 0.2), FIN, 0.75, 0.5); ring(m.bits, u + V((0.1 * s, 0, 0.08)), V((0.6 * s, 0, 1)), 0.43, 0.06, 0.035, METAL, 'chest', sides=16)
        m.tg(u + V((0.38 * s, 0, 0.2)), (1 * s, 0, 0.25), 0.42, 0.2, FIN, 'chest', rings=6, bend=V((0, 0, 1)), bendk=1.0); m.ball(u + V((0.2 * s, -0.3, 0.22)), (0.08, 0.05, 0.05), GLOW, 'chest', g=1, seg=9, rings=6)
    hl = m.staff(-0.2, 0.52, 0.03, LEATHER); a, w, d = 0.23, 0.135, 0.13      # the hammer: a long silver head, a gilt band at either end
    for x0, x1, k, pid in ((-1, 1, 1.0, METAL), (-1.06, -0.72, 1.12, TRIM), (0.72, 1.06, 1.12, TRIM)):
        vs = [hl(x * a, 0.6 + z * w * k, u * d * k) for x in (x0, x1) for z, u in ((-1, -1), (-1, 1), (1, 1), (1, -1))]; m.bits.add(vs, [(j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j) for j in range(4)] + [(3, 2, 1, 0), (4, 5, 6, 7)], pid, 0.75, 'hand.r')
    [m.ball(hl(q * a * 0.9, 0.6 + 0.135 * 1.12 * e, 0), (0.03, 0.03, 0.03), CORD, 'hand.r', g=1, seg=7, rings=5) for q in (-1, 1) for e in (1, -1)]
    hl = N.slot('l'); N.haft(m.bits, hl, -0.35, 0.5, 0.028, LEATHER, 'hand.l')      # the axe: two blue-set blades, a point, the light at its heart
    for s in (1, -1): m.blade(hl, [(s * u, 0.3 + v) for u, v in ((0.02, 0.07), (0.16, 0.13), (0.27, 0.27), (0.31, 0.05), (0.27, -0.2), (0.15, -0.09), (0.02, -0.07))][::s] and [(s * u if s > 0 else -w_, s * w_ if s > 0 else -u, 0.3 + v) for u, w_, v in ((0.02, 0.17, 0.13), (0.02, 0.27, 0.25), (0.02, 0.31, 0.05), (0.02, 0.27, -0.2), (0.02, 0.14, -0.1))], METAL, side='l', th=0.035)
    m.ball(hl(0, 0.3, 0), (0.06, 0.06, 0.06), GLOW, 'hand.l', g=1); m.tg(hl(0, 0.46, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.2, 0.06, METAL, 'hand.l', rings=4); [m.ball(hl(0.12 * s, 0.3, 0.0), (0.05, 0.03, 0.05), VEST, 'hand.l', g=0.8) for s in (1, -1)]
man('muradin', 'dwarf', 'knight', _, (SLATE, runes(SLATE), SLATE, ((26, 24, 34), (70, 66, 84), (112, 108, 128))), light=(1.0, 0.78, 0.35), without=('Hair', 'Beard'), glow=(GLOW,), dye=dict(skin=((120, 78, 58), (236, 188, 156)), hair=((120, 50, 6), (240, 150, 40))),
    HAIR=((112, 44, 4), (212, 112, 18), (255, 176, 66)), FIN=((40, 44, 66), (104, 112, 144), (172, 182, 208)), SASH=runes(((34, 40, 66), (92, 104, 140), (156, 170, 204)), 17.0), METAL=((96, 106, 130), (236, 242, 252)), TRIM=((120, 66, 20), (240, 176, 84)), BONE=((44, 36, 34), (104, 90, 80), (166, 150, 134)),
    SOLE=((22, 22, 34), (62, 64, 88), (108, 112, 142)), CLOTH=((14, 34, 90), (36, 84, 168), (92, 146, 220)), VEST=((14, 40, 110), (50, 104, 200), (120, 170, 240)), GLOW=((60, 170, 220), (130, 230, 250), (225, 252, 255)), CORD=((200, 170, 90), (255, 232, 160)))

if __name__ == '__main__':
    for f in (sys.argv[-1].split(',') if sys.argv[-1] != 'all' else FORMS): D_.FORM = f; FORMS[f]()
