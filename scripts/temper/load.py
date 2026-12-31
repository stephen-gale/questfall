"""WoW's own tables for temper.py and sizes.py -> <dir>/wow.json: every creature's faction, scale, display and how many stand in the world.
    python3 load.py <dir> ClassicDB*.sql.gz WoTLKDB*.sql.gz creature_template.sql
The first two are cmangos's (github: cmangos/classic-db and wotlk-db, Full_DB), the last AzerothCore's (data/sql/base/db_world), a second opinion."""
import re,gzip,sys,json
from collections import Counter,defaultdict
TOK=re.compile(r"'((?:[^'\\]|\\.|'')*)'|([^,()']+)|([(),])")
def tables(f,want):
    T=defaultdict(list);cols={};at=None;q=None
    for l in (gzip.open(f,'rt',encoding='utf8',errors='replace') if f.endswith('.gz') else open(f,encoding='utf8')):
        if l.startswith('CREATE TABLE'):at=re.match(r'CREATE TABLE `(\w+)`',l)[1];cols[at]=[];q=None
        elif at and l.startswith('  `'):cols[at].append(re.match(r'  `([^`]+)`',l)[1])
        elif l[:1]==')':at=None
        m=re.match(r'insert +into `(\w+)`\s*(?:\(([^)]*)\))? *values',l[:3000],re.I)
        if m:q=m[1] if m[1] in want else None
        if not q or not m and l[:1]!='(':continue
        cur=v=None
        for t in TOK.finditer(l,m.end() if m else 0):
            s,b,p=t.groups()
            if p=='(':cur=[];v=None
            elif p==',':
                if cur is not None:cur.append(v);v=None
            elif p==')':
                if cur is not None:cur.append(v);T[q].append(dict(zip(cols[q],cur)))
                cur=None
            elif s is not None:v=s.replace("\\'","'").replace("''","'")
            elif cur is not None:v=b.strip()
    return T
if __name__=='__main__':
    d,cl,wl,ac=sys.argv[1:5];out=[]
    for w,f in(('classic',cl),('wotlk',wl)):
        T=tables(f,{'creature_template','creature','creature_spawn_entry','spawn_group_entry','spawn_group_spawn'});n=Counter(r['id'] for r in T['creature'])
        n.update(r['entry'] for r in T['creature_spawn_entry']);ge=defaultdict(list)
        for r in T['spawn_group_entry']:ge[r['Id']].append(r['Entry'])
        for r in T['spawn_group_spawn']:n.update(ge[r['Id']])
        for r in T['creature_template']:
            out.append(dict(w=w,e=int(r['Entry']),name=r['Name'],faction=int(r['Faction']),scale=float(r['Scale']),display=[int(r[k]) for k in(('ModelId%d' if w=='classic' else 'DisplayId%d')%i for i in(1,2,3,4)) if int(r[k])],rank=int(r['Rank']),n=n[r['Entry']]))
    A={int(r['entry']):int(r['faction']) for r in tables(ac,{'creature_template'})['creature_template']}
    json.dump(dict(all=out,ac=A),open(d+'/wow.json','w'));print(len(out),len(A))
