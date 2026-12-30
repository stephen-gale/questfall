"""Whether every outdoor landmark of ours stands in the place WoW gives its name to (Steve 2026-12-30: "Don't guess where these new towns etc go. Ensure they match the zone maps").
WoW's land says, every 33 m, which place it belongs to; a name read off a wiki's map or put where there was room can be a whole zone out (Wintergrasp's towers, the Temple of Wisdom).
    python3 scripts/wow-maps/areas.py <data.zip> [cells]
<data.zip> is AzerothCore's client data (github.com/wowgaming/client-data, release v19), read here and never committed. Prints each landmark further than `cells` (4: 16 m) from its own place, where that place's
middle is on our map, and its % for marks.txt; then `marks.py move=<zone>:<place>`, and its `p` line in zonespots.txt. A building's own spot in WoW beats the middle of its place."""
import re,struct,sys,zipfile
Z=zipfile.ZipFile(sys.argv[1]);LIM=float(sys.argv[2]) if len(sys.argv)>2 else 4;sys.argv=sys.argv[:1]
from marks import HERE,MAPS,ID,SETS,places,fit
import json
from statistics import median
S=lambda q:(lambda l:sum(l)/len(l))(list(q))
def dbc(name):
    b=Z.read('dbc/%s.dbc'%name);n,f,s,_=struct.unpack_from('<4I',b,4);t=b[20+n*s:]
    return [struct.unpack_from('<%dI'%f,b,20+i*s) for i in range(n)],lambda o:t[o:t.index(b'\0',o)].decode('utf8')
F=lambda i:struct.unpack('<f',struct.pack('<I',i))[0];G=1600/3
key=lambda s:re.sub(r'[^a-z]','',re.sub(r'^the ','',s.strip().lower()))
A,T_=dbc('AreaTable');NAME={r[0]:key(T_(r[11])) for r in A};tiles={}
def chunk(m,X,Y):
    gx,ix=divmod(X,16);gy,iy=divmod(Y,16);k=(m,gx,gy)
    if k not in tiles:
        try:b=Z.read('maps/%03d%02d%02d.map'%k);o=struct.unpack_from('<11I',b)[3];f,a=struct.unpack_from('<HH',b,o+4);tiles[k]=[a]*256 if f&1 else struct.unpack_from('<256H',b,o+8)
        except KeyError:tiles[k]=None
    return tiles[k] and NAME.get(tiles[k][ix*16+iy])
LAND={}  # zone -> place -> its squares, in map %
for r in dbc('WorldMapArea')[0]:
    L,R,T,B=map(F,r[4:8])
    if r[1] not in (0,1,530,571) or not r[2] or L==R:continue
    P=LAND.setdefault(NAME.get(r[2]),{})
    for X in range(int((32-T/G)*16)-1,int((32-B/G)*16)+2):
        for Y in range(int((32-L/G)*16)-1,int((32-R/G)*16)+2):
            if n:=chunk(r[1],X,Y):P.setdefault(n,[]).append(((L-(32-(Y+.5)/16)*G)/(L-R)*100,(T-(32-(X+.5)/16)*G)/(T-B)*100))
seen=far=0
for table,data in dict(SETS+[('newlands/marks.txt','newlands.ts')]).items():
    src=open(MAPS+data).read();label={l[1:].split('|')[0]:l.split('|')[1] for l in open(HERE+table) if l[0]=='@'}
    for z,want in places(table).items():
        at=re.search(r"^  '?%s'?: \{$"%re.escape(ID.get(z,z)),src,re.M).end();ours={o[0]:o for o in json.loads(re.search(r'^    marks: (.*),$',src[at:],re.M).group(1))};P=LAND.get(key(label[z]),{})
        (a,b),(c,d)=fit([(*p,*ours[n][2:]) for n,_,p in want if p and n in ours])
        D=[(a*S(q[0] for q in P[key(n)])+b-o[2],c*S(q[1] for q in P[key(n)])+d-o[3]) for n,o in ours.items() if len(P.get(key(n),()))in range(1,151)]
        if len(D)>4:b-=median(q[0] for q in D);d-=median(q[1] for q in D)  # (Wrath drew some zones' maps on another window: all the Eastern Plaguelands lie 28 m out by it)
        for n,o in ours.items():
            if not o[1] or key(n) not in P:continue
            C=P[key(n)];off=min(((a*x+b-o[2])**2+(c*y+d-o[3])**2)**.5 for x,y in C);seen+=1
            if off>LIM:mx,my=(sum(q[i] for q in C)/len(C) for i in (0,1));far+=1;print('%s:%s is %.0f cells out, at %g,%g; its middle %.0f,%.0f (%.1f,%.1f%%)'%(z,n,off,*o[2:],a*mx+b,c*my+d,mx,my))
print(seen,'looked up,',far,'out')
