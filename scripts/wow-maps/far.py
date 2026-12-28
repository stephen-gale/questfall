"""A far continent's spawns (WOW_SET: northrend or outland) out of cmangos's WotLK tables ($WOW_MAPS/db.sql: wotlk-db's Full_DB,
unzipped), each given to the zone whose country (zones.txt) it stands in, as map % -> $WOW_MAPS/d_<set>.pkl, shaped as parse.py's."""
import os,pickle,re,sys
from collections import defaultdict
SET=os.environ['WOW_SET'];MAP={'northrend':'571','outland':'530','newlands':'530'}[SET]
OWN={'enclave':'609'}   # (a zone on a map of its own)
HERE=os.path.dirname(os.path.abspath(__file__))+'/'+SET+'/'
W=os.environ.get('WOW_MAPS','/tmp/wk').rstrip('/')+'/'
WANT={'creature_template','creature','gameobject','gameobject_template','creature_spawn_entry','spawn_group_entry','spawn_group_spawn'}
TOK=re.compile(r"'((?:[^'\\]|\\.|'')*)'|([^,()']+)|([(),])")
T={k:[] for k in WANT}
for l in open(W+'db.sql',encoding='utf8',errors='replace'):
    m=re.match(r'insert +into `(\w+)`\(([^)]*)\) values ',l,re.I)
    if not m or m[1] not in WANT:continue
    cols=re.findall(r'`(\w+)`',m[2]);cur=None;v=None
    for t in TOK.finditer(l,m.end()):
        s,b,p=t.groups()
        if p=='(':cur=[];v=None
        elif p==',':
            if cur is not None:cur.append(v);v=None
        elif p==')':cur.append(v);T[m[1]].append(dict(zip(cols,cur)));cur=None
        elif s is not None:v=s.replace("\\'","'")
        elif cur is not None:v=b.strip()
Z={}
for l in open(HERE+'zones.txt'):
    if l[0] in '#\n':continue
    if l[0]!=' ':z,i,*r=l.split();Z[z]=(int(i),tuple(map(float,r)),[])
    else:Z[z][2].append([tuple(map(float,p.split(','))) for p in l.split()])
def inside(p,x,y):
    c=False
    for i in range(len(p)):
        (a,b),(d,e)=p[i],p[i-1]
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a:c=not c
    return c
def where(r):
    x,y=float(r['position_x']),float(r['position_y'])
    for z,(i,(l,rr,t,b),P) in Z.items():
        if r['map']!=OWN.get(z,MAP):continue
        px,py=(l-y)/(l-rr)*100,(t-x)/(t-b)*100
        if any(inside(p,px,py) for p in P):return px,py,i
alt=defaultdict(list)
for r in T['creature_spawn_entry']:alt[r['guid']].append(int(r['entry']))
ge=defaultdict(list)
for r in T['spawn_group_entry']:ge[r['Id']].append(int(r['Entry']))
for r in T['spawn_group_spawn']:alt[r['Guid']]+=ge.get(r['Id'],[])
D=dict(ct={int(r['Entry']):dict(name=r['Name'],sub=r['SubName'],lo=int(r['MinLevel']),hi=int(r['MaxLevel']),fac=int(r['Faction']),fam=int(r['Family']),type=int(r['CreatureType']),npc=int(r['NpcFlags']),rank=int(r['Rank']),loot=int(r['LootId'])) for r in T['creature_template']},
 gt={int(r['entry']):(int(r['type']),r['name']) for r in T['gameobject_template']},cr=[],mv={},at=[],zs={},zn={},un={},ob={})
D['obn']={k:v[1] for k,v in D['gt'].items()};D['unn']={k:v['name'] for k,v in D['ct'].items()}
for t,o in(('creature','un'),('gameobject','ob')):
    for r in T[t]:
        if r['map']!=MAP and r['map'] not in OWN.values():continue
        e=int(r['id']) or (alt.get(r['guid']) or [0])[0];w=where(r)
        if w:D[o].setdefault(e,dict(c=[],fac=None))['c'].append(w)
pickle.dump(D,open(W+f'd_{SET}.pkl','wb'));print({k:len(v) for k,v in D.items()})
