"""Where WoW has the towns of both sides, in cells of our own maps -> townspots.txt, which src/engine/townspots.test.ts holds ours to (Steve 2026-12-30: "Don't guess where these new towns etc go. Ensure they
match the zone maps"). The middle of what WoW builds in the place of that name, docks and bridges left out; the middle of its ground (`~`) if it builds nothing there, or its flight master's spot.
    python3 -I scripts/wow-maps/townspots.py <AzerothCore's data.zip>      (townbuildings.py says where it's from; never commit any of it)"""
import json,re,struct,sys,zipfile,collections
ROOT=__file__.rsplit('/',3)[0] if __file__.count('/')>2 else '.'
Z=zipfile.ZipFile(sys.argv[1]);sys.argv=sys.argv[:1];sys.path.insert(0,ROOT+'/scripts/wow-maps')
from marks import HERE,MAPS,ID,fit,places
names=Z.namelist();TILE=533.33333;MID=32*TILE;ON=(0,1,530,571)
plain=lambda s:re.sub('[^a-z]','',s.lower().replace('the ',''))
def table(f):
    b=Z.read(next(n for n in names if n.endswith('/'+f)));_,n,_,R,_=struct.unpack_from('<4sIIII',b);t=20+n*R
    return [(b[20+i*R:20+(i+1)*R],lambda o:b[t+o:b.index(b'\0',t+o)].decode('latin1')) for i in range(n)]
AREA={}
for r,s in table('AreaTable.dbc'):q=struct.unpack_from('<12I',r);AREA[q[0]]=plain(s(q[11]))
MAP={}
for r,s in table('WorldMapArea.dbc'):
    q=struct.unpack_from('<4I4f',r)
    if q[2] and q[1] in ON:MAP[plain(s(q[3]))]=(q[1],*q[4:8]);MAP[AREA[q[2]]]=MAP[plain(s(q[3]))]
LAND={};GROUND=collections.defaultdict(list);BUILT=collections.defaultdict(list)
for n in names:
    f=n.split('/')[-1]
    if f.endswith('.map') and int(f[:3]) in ON:
        d=Z.read(n);at=struct.unpack_from('<I',d,12)[0];_,flat,one=struct.unpack_from('<4sHH',d,at);m,i,j=int(f[:3]),int(f[3:5]),int(f[5:7])
        g=LAND[m,i,j]=[one]*256 if flat&1 else struct.unpack_from('<256H',d,at+8)
        for k,a in enumerate(g):GROUND[m,AREA.get(a)].append((MID-(i+(k//16+.5)/16)*TILE,MID-(j+(k%16+.5)/16)*TILE))
FLY=[(r[0],plain(s(r[2]).split(',')[0]),r[1]) for q,s in table('TaxiNodes.dbc') for r in [(struct.unpack_from('<I',q,4)[0],struct.unpack_from('<2f',q,8),struct.unpack_from('<I',q,20)[0])]]
seen=set()
for n in names:
    f=n.split('/')[-1]
    if not n.endswith('.vmtile') or int(f[:3]) not in ON:continue
    d=Z.read(n);m=int(f[:3]);p=12
    for _ in range(struct.unpack_from('<I',d,8)[0]):
        fl,_,i=struct.unpack_from('<IHI',d,p);x,y=struct.unpack_from('<2f',d,p+10);p+=38+(24 if fl&4 else 0);l,=struct.unpack_from('<I',d,p);what=d[p+4:p+4+l].decode('latin1').strip('\0');p+=8+l
        if fl&1 or (m,i) in seen or re.search('dock|bridge|plank|ship|cave|den|mine|wall|gate|road|rockfloat',what,re.I):continue
        seen.add((m,i));a,c=x/TILE,y/TILE;g=LAND.get((m,int(a),int(c)))
        if g:BUILT[m,AREA.get(g[int(a%1*16)*16+int(c%1*16)])].append((MID-x,MID-y))
SAID={'Horde Landing':'Warsong Camp','Valiance Landing Camp':'Valiance Landing Camp'}  # (a camp by the name its flight master's under)
OURS={'redridge':'redridge','wpl':'westernplaguelands','epl':'easternplaguelands','enclave':'scarletenclave','stormpeaks':'stormpeaks'}
pact=open(MAPS+'pact.ts').read();out=['# Where WoW has each side\'s town in each zone, on our maps: made by townspots.py, never by hand. `~`: the middle of its ground, where it builds nothing.']
for d,data in(('','data'),('outland/','outland'),('northrend/','northrend'),('newlands/','newlands')):
    src=open(MAPS+data+'.ts').read()
    for z,P in places(d+'marks.txt').items():
        k=ID.get(z,z);at=re.search(r"^  '?%s'?: \{$"%re.escape(k),src,re.M).end();zone=src[at:src.index('\n  },',at)]
        have={q[0]:q for q in json.loads(re.search(r'^    marks: (.*),$',zone,re.M)[1])};(a,b),(c,e)=fit([(*p,*have[n][2:]) for n,_,p in P if p and n in have])
        w=MAP.get(OURS.get(z,plain(z))) or next((v for q,v in MAP.items() if plain(z) in q),None)
        if not w:print('no map',z);continue
        m,L,R,T,B=w;towns=[json.loads(re.search(r'^    sett: (.*),$',zone,re.M)[1])]
        for body in re.findall(r"\b%s: \{ (at: .*?) \}"%k,pact):
            if 'scouts' in body:continue
            s=re.search(r"""sett: ('([^']*)'|"([^"]*)")""",body) or re.search(r"""at: ('([^']*)'|"([^"]*)")""",body)
            towns.append(s[2] or s[3])
        put=lambda ps:sorted((a*(L-Y)/(L-R)*100+b,c*(T-X)/(T-B)*100+e) for X,Y in ps);mid=lambda v:[sorted(q[i] for q in v)[len(v)//2] for i in(0,1)]
        gap=[[u-v for u,v in zip(have[n][2:],mid(put(GROUND[m,plain(n)])))] for n in have if 0<len(GROUND[m,plain(n)])<200];dx,dy=mid(gap) if len(gap)>7 else (0,0)  # (a zone whose map WoW has redrawn since: Eastern Plaguelands is 7 cells over)
        near=sum(abs(u-dx)<6 and abs(v-dy)<6 for u,v in gap)
        if max(abs(dx),abs(dy))<3 or near<len(gap)*.6:dx=dy=0  # (marks of ours out of place aren't a redrawn map)
        if dx or dy:print('redrawn since:',k,round(dx),round(dy))
        for t in towns:
            cells=lambda ps:[(x+dx,y+dy) for x,y in put(ps)];on=lambda v:-20<v[0]<230 and -20<v[1]<260
            q=[v for v in cells(BUILT[m,plain(t)]) if on(v)];g=[v for v in cells(GROUND[m,plain(t)]) if on(v)];use=q or g or [v for v in cells([xy for f,who,xy in FLY if f==m and who==plain(SAID.get(t,t))]) if on(v)]
            if not use:print('not in WoW by that name:',k,t);continue
            mx,my=(sorted(v[i] for v in use)[len(use)//2] for i in(0,1));out.append('%s %d,%d%s %s'%(k,round(mx),round(my),'' if q else '~',t))
open(HERE+'townspots.txt','w').write('\n'.join(out)+'\n')
