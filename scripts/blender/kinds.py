"""One body for each kind that players can't be (Steve, 2026-12-24: "If a centaur boss uses the standard centaur model, ours should too").

BODY holds each kind's build, and `stand(kind, name)` (`stand(kind, name, bones=...)` for one with a tail or wings) raises a figure on it: the ordinary mob and
every boss of the kind alike, who then differ only in what they wear, hold and are painted. Never give one of them a build of its own: change BODY here and
build everyone on it again (`node scripts/kin.mjs` names them). The kinds that players can be stand on the players' own figures instead (herokit.py).
"""
import os, sys
from outkit import *

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
BODY = {
    'elf': dict(leg=3.15, sh=0.3, arm=1.4, w=0.87, ak=0.74, lk=0.7, hk=0.9, fk=0.94, waist=0.82, toes=0, fingers=3, wide=1.12, bend={'chest': 4, 'head': -4}),
    'elfwoman': dict(leg=3.05, sh=0.215, arm=1.37, w=0.78, ak=0.63, lk=0.6, hk=0.82, fk=0.9, waist=0.86, toes=0, fingers=3, female=True, body_ratio=0.1, bend={'chest': 4, 'head': -4}),
    'vrykul': dict(leg=3.0, sh=0.36, arm=1.32, w=1.1, ak=1.08, lk=0.95, hk=1.12, fk=1.1, bend={'spine': 4, 'chest': 10, 'head': -12}, wide=1.25, waist=0.86, fingers=4, toes=4),      # (vrykul.py, the warrior and the seer, has the same bones: LEG and its neighbours there)
    'doomguard': dict(leg=2.6, sh=0.4, arm=1.45, w=1.15, ak=1.05, lk=1.05, hk=1.15, fk=0.8, bend={'spine': 10, 'chest': 20, 'head': -26}, hump=0.9, wide=1.75, fingers=3, toes=0, waist=0.85, digi=0.9),
    'dreadlord': dict(leg=2.9, spine=1.15, sh=0.36, arm=1.55, w=1.02, ak=0.94, lk=0.86, hk=1.2, fk=0.8, waist=0.72, wide=1.4, digi=1.0, fingers=4, toes=0, bend={'spine': 2, 'chest': 8, 'head': -6}),
    'satyr': dict(leg=3.4, sh=0.42, arm=1.62, w=1.1, ak=0.98, lk=1.02, hk=1.5, fk=0.72, waist=0.74, toes=0, fingers=3, wide=1.5, digi=0.9, hump=0.5, bend={'spine': 4, 'chest': 8, 'head': -12}),
    'naga': dict(leg=2.0, sh=0.44, arm=1.45, w=1.1, ak=0.98, lk=0.3, hk=1.1, fk=0.3, bend={'spine': 6, 'chest': 14, 'head': -20}, hump=0.6, waist=0.95, fingers=3, toes=0),
    'draenei': dict(leg=2.3, sh=0.33, arm=1.35, w=1.02, ak=0.95, lk=0.5, hk=1.1, fk=1.0, bend={'spine': 3, 'chest': 8, 'head': -8}, fingers=3, toes=0, waist=0.95, hump=0.3),
    'broken': dict(leg=1.6, sh=0.33, arm=1.35, w=1.04, ak=1.05, lk=0.9, hk=1.15, fk=1.0, bend={'spine': 8, 'chest': 18, 'head': -20}, fingers=3, toes=2, digi=0.8, hump=0.7),
    'ethereal': dict(leg=1.95, sh=0.26, arm=1.15, w=0.84, ak=0.72, lk=0.67, hk=0.8, fk=0.85, waist=0.8, fingers=4, bend={'spine': 4, 'chest': 8, 'head': -8}),
    'arakkoa': dict(leg=1.3, sh=0.27, arm=1.3, w=0.92, ak=0.62, lk=0.6, hk=0.85, fk=0.9, bend={'spine': 20, 'chest': 26, 'head': -30}, hump=1.0),
    'valkyr': dict(leg=2.4, lift=0.46, sh=0.225, arm=1.2, w=0.76, ak=0.64, lk=0.77, hk=0.76, fk=0.8, female=True, toes=0, fingers=3, waist=0.84, body_ratio=0.1),      # (the ordinary one's build is northfolk.py's P: keep them the same)
    'drakonid': dict(leg=2.85, spine=1.06, sh=0.45, arm=1.5, w=1.28, ak=1.22, lk=1.05, hk=1.45, fk=1.7, wide=1.7, waist=0.9, hump=0.7, digi=1.4, fingers=4, toes=3, bend={'spine': 6, 'chest': 14, 'head': -14}),
}
def _waist(m, bl): [bl(m.HP.lerp(m.CH, t), r, 1.15, 0.85, 1) for t, r in ((0.1, 0.19), (0.3, 0.165), (0.5, 0.15), (0.7, 0.155), (0.9, 0.165))]      # a woman's waist, whole from hip to breast
def stand(kind, name, **own):
    assert set(own) <= {'bones'}, f'{name}: a build of its own; change BODY'
    return Man(args[0], os.path.abspath(args[1]), name, **{**BODY[kind], **({'more': _waist} if BODY[kind].get('female') else {}), **own})
