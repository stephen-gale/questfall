"""Every mob WoW has out in each outdoor zone, where it stands (map %) and which of ours it is -> /tmp/wkv/sp_<set>.json, for zonespots.py.
    python3 zonespawns.py; WOW_SET=outland python3 zonespawns.py ...
The old world's from Classic's own spawn tables (/tmp/wk/db.sql), by each map's corners in the world (rects.json: left, right, top, bottom in yards, and which continent); the rest from /tmp/wkn, as groups.py. types.json: dump.ts."""
import os,sys,json,pickle,re
from collections import defaultdict
SET=os.environ.get('WOW_SET','')
HERE=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[HERE]
if not SET:
    if not os.path.exists('/tmp/wkv/d.pkl'):
        os.makedirs('/tmp/wkv',exist_ok=True)
        import shutil;shutil.copy('/tmp/wkn/types.json','/tmp/wkv/')
        for f in('markr.json','floorsizes.json'):
            if os.path.exists('/tmp/wkn/'+f):shutil.copy('/tmp/wkn/'+f,'/tmp/wkv/')
        R=json.load(open(HERE+'rects.json'))
        N={};sql=open('/tmp/wk/db.sql',encoding='utf8',errors='replace')
        TOK=re.compile(r"'((?:[^'\\]|\\.|'')*)'|([^,()']+)|([(),])")
        cols=[];cur=None;C=[];ALT=defaultdict(list);GE=defaultdict(list);GS=[]
        for l in sql:
            q=re.match(r'CREATE TABLE `(\w+)`',l)
            if q:cur=q[1];cols=[];continue
            if cur=='creature_template' and l.startswith('  `'):cols.append(re.match(r'  `(\w+)`',l)[1])
            if l.startswith('INSERT INTO `creature` '):
                C+=[(int(a),int(b),float(c),float(e),g_) for g_,a,b,c,e in re.findall(r'\((\d+),(\d+),(\d+),\d+,([-\d.e]+),([-\d.e]+),',l)]
            for q_ in ('creature_spawn_entry','spawn_group_entry','spawn_group_spawn'):
                if l.startswith('INSERT INTO `%s` '%q_):
                    for a,b in re.findall(r'\((\d+),(\d+)',l):
                        ALT[a].append(int(b)) if q_=='creature_spawn_entry' else GE[a].append(int(b)) if q_=='spawn_group_entry' else GS.append((a,b))
            if l.startswith('INSERT INTO `creature_template` '):
                row=None;v=None
                for t in TOK.finditer(l,l.index('VALUES')+6):
                    s,b,p=t.groups()
                    if p=='(':row=[];v=None
                    elif p==',':
                        if row is not None:row.append(v);v=None
                    elif p==')':
                        row.append(v);r=dict(zip(cols,row));row=None;N[int(r[cols[0]])]=r
                    elif s is not None:v=s.replace("\\'","'")
                    elif row is not None:v=b.strip()
        print(cols[:60]);g=lambda r,*k:next(r[a] for a in k if a in r)
        ct={e:dict(name=g(r,'Name','name'),sub='',lo=int(g(r,'MinLevel','minlevel')),hi=int(g(r,'MaxLevel','maxlevel')),fac=0,fam=int(g(r,'Family','family')),type=int(g(r,'CreatureType','type')),npc=int(g(r,'NpcFlags','npcflag')),rank=int(g(r,'Rank','rank')),loot=int(g(r,'LootId','lootid'))) for e,r in N.items()}
        un={}
        for a,b in GS:ALT[b]+=GE.get(a,[])
        for e,mp,x,y,g_ in C:
            for e in ([e] if e else [])+ALT.get(g_,[]):
             if e not in ct:continue
             for z,(l,rr,t,b,mm,*_) in R.items():
                 if mm==mp and rr<=y<=l and b<=x<=t:un.setdefault(e,dict(c=[],fac=None))['c'].append(((l-y)/(l-rr)*100,(t-x)/(t-b)*100,z))
        pickle.dump(dict(ct=ct,un=un,gt={},cr=[],mv={},at=[],zs={},zn={},ob={},obn={},unn={k:v['name'] for k,v in ct.items()}),open('/tmp/wkv/d.pkl','wb'));print(len(C),len(ct),len(un))
    os.environ['WOW_MAPS']='/tmp/wkv'
else:os.environ['WOW_MAPS']='/tmp/wkn'
import groups as G
O=defaultdict(list)
inv={v:k for k,v in G.Z.items()} if SET else None
for e,u in G.D['un'].items():
    c=G.D['ct'].get(e)
    if not c or c['type']==8:continue
    for p in u['c']:
        z=p[2] if not SET else inv.get(p[2])
        if z is None:continue
        try:k=G.which(c['name'],c,z)
        except Exception as x:k=None
        O[z].append([round(p[0],2),round(p[1],2),G.kin(k) if k else None,c['name'],c['npc'],c['rank']])
json.dump(O,open('/tmp/wkv/sp_%s.json'%(SET or 'vanilla'),'w'));print(SET,{z:len(v) for z,v in O.items()})
