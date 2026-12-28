"""Creatures most of whose spawns are an event's, or another phase's (Northrend's), from the emulator's db.sql in $WOW_MAPS -> event[_<set>].json: groups.py leaves
them out, as they're not there day to day. Once for each source (the old world's; WOW_SET=northrend's does for outland and newlands too)."""
from paths import W,SET
import re,json
from collections import Counter
TOK=re.compile(r"\(((?:[^()']|'(?:[^'\\]|\\.)*')*)\)")
T={k:[] for k in('creature','game_event_creature','creature_spawn_entry')}
for l in open(W+'db.sql',encoding='utf8',errors='replace'):
    m=re.match(r'insert +into `(\w+)`(?:\s*\([^)]*\))? *values',l,re.I)
    if m and m[1] in T:T[m[1]]+=[r.split(',') for r in TOK.findall(l,m.end())]
event={int(r[0]):int(r[1]) for r in T['game_event_creature']};alt={}
for r in T['creature_spawn_entry']:alt.setdefault(int(r[0]),[]).append(int(r[1]))
n=Counter();away=Counter()
for r in T['creature']:
    g=int(r[0]);gone=event.get(g,0)>0 or bool(SET) and not int(r[4])&1
    for e in [int(r[1])] if int(r[1]) else alt.get(g,[]):n[e]+=1;away[e]+=gone
out=sorted(e for e in n if away[e]/n[e]>.6)
for s in(['_outland','_northrend','_newlands'] if SET else ['']):json.dump(out,open(W+'event%s.json'%s,'w'))
print(len(out),'of',len(n))
