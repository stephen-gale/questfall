"""WoW's grey things that aren't gear, and every creature that leaves one, by body and by pocket, to Wrath -> $WORK/loot.json.
$WORK holds classic.db, tbc.db and wotlk.db: cmangos's databases (github.com/cmangos/<era>-db, Full_DB) put into sqlite, as scripts/wow-maps does."""
import sqlite3, json, os
from collections import Counter, defaultdict
W = os.environ['WORK'] + '/'; items = {}; left = dict(body=defaultdict(dict), pocket=defaultdict(dict)); who = {}
for era in ('classic', 'tbc', 'wotlk'):
    d = sqlite3.connect(f'{W}{era}.db')
    for i, n, cls, disp in d.execute('select entry,name,class,displayid from item_template where Quality=0'): items[i] = (n, cls, disp)
    for e, n, a, b, t in d.execute('select Entry,Name,MinLevel,MaxLevel,CreatureType from creature_template'): who[e] = (n, (a + b) / 2, t)
    def table(t):
        out = defaultdict(list)
        for e, *r in d.execute(f'select entry,item,ChanceOrQuestChance,groupid,mincountOrRef from {t}'): out[e].append(r)
        return out
    ref, memo = table('reference_loot_template'), {}
    def odds(rows):  # (a row with no chance of its own has an even share of what its group leaves over)
        out = defaultdict(float)
        for i, c, g, m in rows:
            c = abs(c) or max(0, 100 - sum(abs(r[1]) for r in rows if r[2] == g)) / sum(1 for r in rows if r[2] == g and not r[1])
            if m >= 0: out[i] += c; continue
            if -m not in memo: memo[-m] = {}; memo[-m] = odds(ref.get(-m, []))
            for k, v in memo[-m].items(): out[k] += v * c / 100
        return out
    col = {c[1].lower(): c[1] for c in d.execute('pragma table_info(creature_template)')}
    for how, t, key in (('body', 'creature_loot_template', 'lootid'), ('pocket', 'pickpocketing_loot_template', next(k for k in col if 'pickpocket' in k))):
        tab = table(t)
        for c, l in d.execute(f'select Entry,{col[key]} from creature_template'):
            for k, v in odds(tab.get(l, [])).items():
                if v >= .05: left[how][c][k] = v  # (the later expansion's word goes)
for h in left: left[h] = {c: g for c, r in left[h].items() if (g := {k: v for k, v in r.items() if k in items})}  # (some are grey only from a later expansion on)
json.dump(dict(items=items, who=who, **left), open(W + 'loot.json', 'w'))
j = [k for k in items if items[k][1] not in (2, 4)]; print(len(j), 'greys that are no gear;', *(f'{sum(any(k in c for c in left[h].values()) for k in j)} by {h}' for h in left))
