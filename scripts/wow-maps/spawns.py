"""WoW's own spawns out of a cmangos table (classic-db, tbc-db or wotlk-db, unzipped as db.sql in its folder) -> sp.json beside it, for spots.py: every instance's
creatures [name, x, y, z, type, rank, entry, mask, family, npc flags, loot], objects and ways in.   python3 spawns.py <folder>"""
import re,json,sys
from collections import defaultdict
want={'creature_template','creature','creature_spawn_entry','spawn_group_entry','spawn_group_spawn','game_event_creature','areatrigger_teleport','gameobject','gameobject_template'}
TOK=re.compile(r"'((?:[^'\\]|\\.|'')*)'|([^,()']+)|([(),])")
def load(f):
    T={k:[] for k in want};cols={};at=None
    for l in open(f,encoding='utf8',errors='replace'):
        if l.startswith('CREATE TABLE'):at=re.match(r'CREATE TABLE `(\w+)`',l)[1];cols[at]=[]
        elif at and l.startswith('  `'):cols[at].append(re.match(r'  `([^`]+)`',l)[1])
        elif l[:1]==')':at=None
        m=re.match(r'insert +into `(\w+)`\s*(?:\(([^)]*)\))? *values',l[:3000],re.I)
        if not m or m[1] not in want:continue
        q=re.findall(r'`(\w+)`',m[2]) if m[2] else cols[m[1]];cur=v=None
        for t in TOK.finditer(l,m.end()):
            s,b,p=t.groups()
            if p=='(':cur=[];v=None
            elif p==',':
                if cur is not None:cur.append(v);v=None
            elif p==')':cur.append(v);T[m[1]].append(dict(zip(q,cur)));cur=None
            elif s is not None:v=s.replace("\\'","'")
            elif cur is not None:v=b.strip()
    alt=defaultdict(list);ge=defaultdict(list)
    for r in T['creature_spawn_entry']:alt[r['guid']].append(r['entry'])
    for r in T['spawn_group_entry']:ge[r['Id']].append(r['Entry'])
    for r in T['spawn_group_spawn']:alt[r['Guid']]+=ge.get(r['Id'],[])
    ct={r['Entry']:r for r in T['creature_template']};gt={r['entry']:r for r in T['gameobject_template']};O=defaultdict(list);G=defaultdict(list);P=defaultdict(list)
    for r in T['creature']:
        m=int(r['map'])
        if m in(0,1,530,571):continue
        e=r['id'] if r['id']!='0' else (alt.get(r['guid']) or ['0'])[0]
        c=ct.get(e)
        if not c:continue
        O[m].append([c['Name'],float(r['position_x']),float(r['position_y']),float(r['position_z']),int(c['CreatureType']),int(c['Rank']),int(e),int(r['spawnMask']),int(c['Family']),c['NpcFlags'],int(c['LootId'])])
    for r in T['gameobject']:
        m=int(r['map'])
        if m in(0,1,530,571) or r['id'] not in gt:continue
        G[m].append([gt[r['id']]['name'],float(r['position_x']),float(r['position_y']),float(r['position_z']),int(gt[r['id']]['type'])])
    for r in T['areatrigger_teleport']:P[int(r['target_map'])].append([r['name'],*(float(r['target_position_'+a]) for a in 'xyz')])
    names={c['Name']:int(c['Entry']) for c in T['creature_template']}
    return dict(c=O,g=G,t=P,names=names)
d=sys.argv[1];json.dump(load(d+'/db.sql'),open(d+'/sp.json','w'))
