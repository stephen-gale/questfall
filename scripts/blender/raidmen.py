# Wushoolay of the Edge of Madness (Steve, 2026-12-28: gap 3 of "What Questfall is still missing from WoW") as a model of his own, for his clips
# alone: he's drawn dressed on the players' figure (`BOSS_PEOPLE`, src/ui/foePeople.ts; scripts/suits/suits_people_j.py). Census: docs/raid-encounters.md.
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


if __name__ == '__main__':
    for f in (sys.argv[-1].split(',') if sys.argv[-1] != 'all' else FORMS): D_.FORM = f; FORMS[f]()
