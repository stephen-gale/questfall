"""Every crowd of mobs WoW has in each dungeon and raid against ours -> crowds.txt (Steve 2026-12-28: "For any review make sure you do zones and
dungeons. They are essentially the same"; groups.py does the zones). Needs both of cmangos's tables unzipped: the old world's as $WOW_MAPS/db.sql,
WotLK's as $WOW_FAR/db.sql (/tmp/wkn), and ours.json from dump.ts.   python3 crowds.py && python3 camps.py
A line is a kind: its mark, our mob, how many WoW has there and its names for them. `=` a room of ours is theirs already, `+` camps for them set by camps.py
(after the bar, each camp's tier and its spots, in the map's cells), `-` left out, too few to be a crowd (LEAST). `:` is every kind that may stand there: a room's
mob brings others of its kind along (VARIANTS, tuning.ts), but only those WoW has in that place."""
import re,json,math,os,sys,importlib.util as iu
from collections import Counter,defaultdict
import numpy as np
from scipy.signal import fftconvolve
from scipy import ndimage as nd
from paths import W,HERE
from crowdkinds import NORTH, MAP,IS,OUT,ROOM,wing,NOT
OURS=json.load(open(W+'ours.json'));FAR=os.environ.get('WOW_FAR','/tmp/wkn').rstrip('/')+'/'
def table(p):
    m=iu.module_from_spec(iu.spec_from_file_location('k'+p[:2],HERE+p));m.__spec__.loader.exec_module(m);return m.kind
KINDS=dict(old=table('kinds.py'),outland=table('outland/kinds.py'),northrend=table('northrend/kinds.py'))
KIN,NAMES,LOCAL=OURS['kin'],OURS['names'],OURS['local'];kin=lambda k:KIN.get(k,k)
LEAST=3                   # the fewest that make a crowd
CAMPS=((40,3),(12,2),(0,1)) # how many camps a crowd of so many gets
OLD={33,34,36,43,47,48,70,90,109,129,189,209,229,230,249,289,309,329,349,389,409,429,469,509,531,533} # (the maps the old world's tables are for)
TOK=re.compile(r"'((?:[^'\\]|\\.|'')*)'|([^,()']+)|([(),])")
LOOT=defaultdict(bool)    # (whether there's anything to be had from it: whatever has is meant to be fought)
def load(f):
    """the instances' creatures out of an emulator's tables: {map: [name, x, y, z, type, family]}"""
    want={'creature_template','creature','creature_spawn_entry','spawn_group_entry','spawn_group_spawn','game_event_creature'};T={k:[] for k in want};cols={};at=None
    for l in open(f,encoding='utf8',errors='replace'):
        m=re.match(r'CREATE TABLE `(\w+)`',l);c=re.match(r'  `(\w+)`',l)
        if m:at=m[1];cols[at]=[]
        elif at and c:cols[at].append(c[1])
        elif l[0]==')':at=None
        m=re.match(r'insert +into `(\w+)`\s*(?:\(([^)]*)\))? *values',l,re.I)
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
    event={r['guid'] for r in T['game_event_creature'] if int(r['event'])>0};ct={r['Entry']:r for r in T['creature_template']};O=defaultdict(list)
    for r in T['creature']:
        c=ct.get(r['id'] if r['id']!='0' else (alt.get(r['guid']) or ['0'])[0])
        if not c or r['guid'] in event or not int(r['spawnMask'])&15 or c['CreatureType']=='8' or c['NpcFlags']!='0' or NOT.search(c['Name']):continue
        O[int(r['map'])].append((c['Name'],float(r['position_x']),float(r['position_y']),float(r['position_z']),int(c['CreatureType']),int(c['Family'])));LOOT[c['Name']]|=int(c['LootId'])>0
    return O
BY={}
for r in list(LOCAL.values())+[NAMES]:
    for k,n in r.items():BY.setdefault(n.lower(),Counter())[k]+=1
def kindof(z,n,type_=0,fam=0):
    """which of our mobs a creature is: by crowdkinds.py's table, else by the name ours goes by, else as the zones' tables have it (a lone one is told by its name alone)"""
    c=dict(name=n,type=type_,fam=fam,rank=1,npc=0,hi=60,lo=60,sub='',fac=0);full=n;n=n.lower()
    for r,k in IS.get(z,[]):
        if re.search(r,n):
            if k:return k
            break
    here=next((k for k,m in LOCAL.get(z,{}).items() if m.lower()==n),None)
    if here or n in BY:return here or BY[n].most_common(1)[0][0]
    return KINDS['old'](full,c,z) if MAP[z] in OLD else KINDS['northrend' if z in NORTH else 'outland'](full,c)
def ground(m):
    return np.array([list(''.join(c*int(n or 1) for n,c in re.findall(r'(\d*)(\D)',r))) for r in m['rows'].split('|')])
def fit(P,floor):
    """WoW's yards to our cells (x=-y*s+a, y=-x*s+b), where most spawns stand on our floor and most of our floor has some by it. A place of several floors has no one fit."""
    U,V=-P[:,1],-P[:,0];H,W_=floor.shape;best=(-9,);wide=np.pad(nd.binary_dilation(floor).astype(float),6);near=np.pad(floor.astype(float),11);tot=floor.sum()
    for s in min(W_/max(np.ptp(U),1),H/max(np.ptp(V),1))*np.arange(.35,1.35,.025):
        u,v=((U-U.min())*s).astype(int),((V-V.min())*s).astype(int);im=np.zeros((v.max()+1,u.max()+1));im[v,u]=1
        if im.shape[0]>wide.shape[0] or im.shape[1]>wide.shape[1]:continue
        by=nd.binary_dilation(np.pad(im,5),iterations=5).astype(float)
        sc=fftconvolve(wide,im[::-1,::-1],'valid')/im.sum()+.9*fftconvolve(near,by[::-1,::-1],'valid')/tot;j=np.unravel_index(np.argmax(sc),sc.shape)
        if sc[j]>best[0]:best=(sc[j],s,j[1]-6-U.min()*s,j[0]-6-V.min()*s)
    return best
UNSAID=Counter()          # (what neither crowdkinds.py nor the zones' tables know)
FITS=1.4                  # how good a fit is trusted
def spots():
    """spots.txt's crowds in our cells, the biggest first: {zone: {kind: [(how many, x, y)]}}"""
    L=json.load(open(HERE+'laid.json')) if os.path.exists(HERE+'laid.json') else {};out={}
    for l in open(HERE+'spots.txt') if L else ():
        t=l.split()
        if l[0]=='@':z=l[1:].strip();out[z]={}
        elif t[0]=='m' and z in L:
            S,x0,y0=L[z];out[z][t[1]]=sorted(((int((s.split('*')+['1'])[1]),*((float(v)-o)*S+14 for v,o in zip(s.split('*')[0].split(','),(x0,y0)))) for s in t[3:]),reverse=True)
    return out
SPOT=spots()
def crowds(z,S):
    m=OURS['maps'][z];P=[p for p in m['pockets']];have={kin(p[0]) for p in P};boss={b[0]:b[1:] for b in m.get('bosses',[])};boss[m['last']]=m['lair'];C=defaultdict(list)
    for s in S:
        k=kindof(z,s[0],*s[4:])
        if k is None:UNSAID[z,s[0]]+=1
        if k and k!='-' and k not in boss:C[k].append(s)
    L=[];floor=~np.isin(ground(m),list('#wvl'));sc,s,a,b=fit(np.array([q[1:3] for q in S]),floor) if len(S)>9 else (0,1,0,0)
    # where a crowd goes when there's no fit: the room of ours whose mobs, and its neighbours', WoW has nearest to it
    rooms=[(kin(p[0]),np.mean(p[3],0)) for p in P]+[(k,np.array(c,float)) for k,c in boss.items()]
    where=defaultdict(list)
    for q in S:
        k=kindof(z,q[0],*q[4:]);n=[b_ for b_ in boss if NAMES[b_].lower()==q[0].lower()]
        where[n[0] if n else kin(k)].append(q[1:4]) if n or k else None
    def room(c):
        cost=[]
        for k,p in rooms:
            near=sorted(rooms,key=lambda r:math.hypot(*(r[1]-p)))[:3]
            cost.append(sum(w*min((math.dist((c[0],c[1],2*c[2]),(q[0],q[1],2*q[2])) for q in where[r[0]]),default=400) for w,r in zip((1,.5,.4),near)))
        return min(zip(cost,range(len(rooms))))[1]
    for k,g in sorted(C.items(),key=lambda t:(-len(t[1]),t[0])):
        l=dict(mark='=' if kin(k) in have else '-' if len(g)<LEAST or (z,k) in OUT else '+',kind=k,n=len(g),names=[n for n,_ in Counter(q[0] for q in g).most_common(3)],camps=[]);L.append(l)
        if l['mark']!='+':continue
        G=np.array([q[1:4] for q in g])*(1,1,2);many=next(c for n,c in CAMPS if len(g)>=n);mid=[int(np.argmax((np.hypot(*(G[:,None,:2]-G[None,:,:2]).transpose(2,0,1))<25).sum(1)))]
        while len(mid)<many:
            d=np.min([np.linalg.norm(G-G[i],axis=1) for i in mid],0)
            if d.max()<30:break
            mid.append(int(np.argmax(d)))
        sp=SPOT.get(z,{}).get(k) # (WoW's own places for them on our floors: spots.py)
        if sp:
            mid=[0]
            while len(mid)<min(many,len(sp)):
                d=[min(math.dist(p[1:],sp[i][1:]) for i in mid)*(1+.1*min(p[0],5)) for p in sp]
                if max(d)<8:break
                mid.append(int(np.argmax(d)))
        used=[];named=ROOM.get((z,k));at={q[0]:q[2:] for q in m['marks']}
        for i in range(len(named)) if named else mid:
            c=G[min(i,len(G)-1)]/(1,1,2)
            if named:x,y=at[named[i]]
            elif sp:x,y=sp[i][1:]
            elif sc>=FITS:x,y=-c[1]*s+a,-c[0]*s+b
            else:x,y=rooms[room(c)][1]
            # (two or three packs a camp, on open floor, a little apart, clear of the bosses and of one another)
            yy,xx=np.nonzero(floor&(nd.distance_transform_edt(floor)>=1.5));ok=np.ones(len(xx),bool)
            for bx,by in boss.values():ok&=np.hypot(xx-bx,yy-by)>5
            ok&=~((abs(xx+.5-m['settle'][0])<12)&(abs(yy+.5-m['settle'][1])<10));spots=[]
            for _ in range(2):
                f=ok.copy()
                for u in used:f&=np.hypot(xx-u[0],yy-u[1])>3.4
                d=np.where(f,np.hypot(xx+.5-x,yy+.5-y),1e9);j=int(np.argmin(d));spots.append((int(xx[j]),int(yy[j])));used.append(spots[-1])
            far=[math.dist(p,m['settle']) for r in P for p in r[3]];l['camps'].append((min(3,int(4*np.mean([f<math.dist(spots[0],m['settle']) for f in far]))),spots))
    # who may stand there: WoW's, and what the scripts send in (the rooms' own mobs, and any we've given WoW's name for there)
    kinds=sorted({k for k in C if len(C[k])>=LEAST}|{p[0] for p in P}|set(LOCAL.get(z,{})));return L,kinds,sc
if __name__=='__main__':
    S={'old':load(W+'db.sql'),'far':load(FAR+'db.sql')};O=['# Every crowd of mobs WoW has in each dungeon and raid and whether ours has it: made by crowds.py (what the marks mean), never by hand.'];tot=Counter()
    for z,i in MAP.items():
        L,kinds,sc=crowds(z,[q for q in S['old' if i in OLD else 'far'][i] if wing(z,*q[:4])]);n=Counter(l['mark'] for l in L);tot+=n
        O+=['','@'+z,': '+' '.join(kinds)]
        for l in L:O.append('%s %s %d %s'%(l['mark'],l['kind'],l['n'],', '.join(l['names']))+''.join(' | %d %s'%(t,' '.join('%d,%d'%p for p in sp)) for t,sp in l['camps']))
        if n['+']:print('%-18s fit %.2f'%(z,sc),', '.join('%s %d in %d'%(l['kind'],l['n'],len(l['camps'])) for l in L if l['mark']=='+'))
    if new:=[(*k,n) for k,n in UNSAID.items() if n>=LEAST and LOOT[k[1]]]:sys.exit('\n'.join(['Nothing knows these: a row in crowdkinds.py for each, by its picture.']+['  %s: %s %d'%k for k in new]))
    open(HERE+'crowds.txt','w').write('\n'.join(O)+'\n');print(dict(tot))
