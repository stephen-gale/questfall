# Which beasts WoW (3.3.5) lets a Hunter tame, and which of its 32 pet families each belongs to: scripts/pets/tameable.txt, which
# src/ui/petLooks.test.ts holds our own beasts to. From AzerothCore's own tables (data/sql/base/db_world/creature_template.sql):
#   python3 -I scripts/pets/census.py <creature_template.sql>
# A beast is tameable by the first bit of its `type_flags`; an exotic one (Beast Mastery's, from level 60) by 0x10000.
import collections, os, sys
FAMILY = {1: 'wolf', 2: 'cat', 3: 'spider', 4: 'bear', 5: 'boar', 6: 'crocolisk', 7: 'carrion', 8: 'crab', 9: 'gorilla', 11: 'raptor', 12: 'tallstrider', 20: 'scorpid', 21: 'turtle', 24: 'bat', 25: 'hyena',
          26: 'birdofprey', 27: 'windserpent', 30: 'dragonhawk', 31: 'ravager', 32: 'warpstalker', 33: 'sporebat', 34: 'netherray', 35: 'serpent', 37: 'moth', 38: 'chimaera', 39: 'devilsaur', 41: 'silithid', 42: 'worm',
          43: 'rhino', 44: 'wasp', 45: 'corehound', 46: 'spiritbeast'}
NAME, KIND, TYPE, FLAGS = 6, 31, 32, 33

def fields(l):
    out, cur, quoted, i = [], '', False, 1
    while i < len(l):
        c = l[i]
        if quoted:
            if c == '\\': cur += l[i + 1]; i += 2; continue
            if c == "'":
                if l[i + 1:i + 2] == "'": cur += "'"; i += 2; continue
                quoted = False
            else: cur += c
        elif c == "'": quoted = True
        elif c in ',)':
            out.append(cur.strip()); cur = ''
            if c == ')': break
        else: cur += c
        i += 1
    return out

names, exotic = collections.defaultdict(set), set()
for l in open(sys.argv[1], encoding='utf8'):
    if not l.startswith('('): continue
    f = fields(l.strip())
    if len(f) < 36 or f[TYPE] != '1' or not int(f[FLAGS]) & 1 or int(f[KIND]) not in FAMILY: continue
    names[FAMILY[int(f[KIND])]].add(f[NAME])
    if int(f[FLAGS]) & 0x10000: exotic.add(FAMILY[int(f[KIND])])
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tameable.txt'), 'w') as o:
    o.write('# Every beast WoW (3.3.5) lets a Hunter tame, by family (`*` exotic: from level 60). Made by scripts/pets/census.py: never by hand.\n')
    for f in FAMILY.values(): o.write(f"{f}{'*' if f in exotic else ''}: {'; '.join(sorted(names[f]))}\n")
print(len(names), sum(map(len, names.values())), sorted(exotic))
