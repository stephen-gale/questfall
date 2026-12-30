"""Mountains our maps were missing (cliffs.txt), put into src/engine/maps/ as it stands: every cell inside an outline becomes rock, and a camp or chest left in it moves to the nearest of its kind's own spots
in WoW (zonespots.txt) on open ground, or to the nearest open ground if there's none near. Run marks.py's `move=` first for a landmark that goes with it; one whose back is in the rock is in `SEATED` (src/engine/maps/index.ts).
    python3 scripts/wow-maps/cliffs.py [zone ...]"""
import json,re,os,sys
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
MAPS=HERE+'../../src/engine/maps/'
FAR=14  # cells a camp may go to one of its kind's own spots before any open ground will do
def inside(x,y,P):
    c=False
    for (ax,ay),(bx,by) in zip(P,P[1:]+P[:1]):
        if (ay>y)!=(by>y) and x<(bx-ax)*(y-ay)/(by-ay)+ax:c=not c
    return c
def pack(r):return re.sub(r'(.)\1*',lambda m:(str(len(m[0])) if len(m[0])>1 else '')+m[1],r)
SPOTS={};z=None
for l in open(HERE+'zonespots.txt'):
    if l[0]=='@':z=SPOTS.setdefault(l[1:].strip(),{})
    elif l[:2]=='m ':q=l.split();z[q[1]]=[tuple(map(float,p.split(','))) for p in q[2:]]
def lay(zone,P,src):
    at=re.search(r"^  '?%s'?: \{$"%re.escape(zone),src,re.M).end();end=src.index('\n  },',at);part=src[at:end]
    get=lambda f:json.loads(m.group(1)) if (m:=re.search(r'^    %s: (.*),$'%f,part,re.M)) else []
    g=[list(re.sub(r'(\d+)(\D)',lambda m:m[2]*int(m[1]),r)) for r in get('rows').split('|')];n=0
    for y,r in enumerate(g):
        for x in range(len(r)):
            if r[x]!='#' and inside(x+.5,y+.5,P):r[x]='#';n+=1
    marks=[(m[2],m[3]) for m in get('marks') if m[1]]+[tuple(get('settle'))];pockets,bands,chests=get('pockets'),get('bands'),get('chests')
    taken=[h for p in pockets for h in p[3]]+[h for b in bands for h in b[2]]
    free=lambda x,y,keep:0<=y<len(g) and 0<=x<len(g[0]) and all(0<=y+j<len(g) and 0<=x+i<len(g[0]) and g[y+j][x+i] not in '#~' for i in(-1,0,1) for j in(-1,0,1)) and all((x-a)**2+(y-b)**2>=keep**2 for a,b in taken) and all((x-a)**2+(y-b)**2>=25 for a,b in marks)
    def move(h,kind):
        if not inside(h[0]+.5,h[1]+.5,P):return h
        taken.remove(h);d=lambda s:(s[0]-h[0])**2+(s[1]-h[1])**2
        own=sorted((s for s in ((int(a),int(b)) for a,b in SPOTS.get(zone,{}).get(kind,[])) if d(s)<=FAR**2 and free(*s,3)),key=d)
        new=list(own[0] if own else min(((x,y) for y in range(len(g)) for x in range(len(g[0])) if free(x,y,3)),key=d));taken.append(new);print(' ',kind or 'chest',h,'->',new,'' if own else '(open ground)');return new
    for p in pockets:p[3]=[move(h,p[0]) for h in p[3]]
    for b in bands:
        b[2]=[h for i,h in enumerate(b[2]) if i<2 or not inside(h[0]+.5,h[1]+.5,P)]  # (what stood in rooms under the mountain is two camps before its door, not five)
        b[2]=[move(h,b[0]) for h in b[2]]
    for c in chests:taken.append(c)
    chests=[move(c,'') for c in chests]
    print(zone,n,'cells to rock')
    for f,v in(('rows','|'.join(pack(''.join(r)) for r in g)),('pockets',pockets),('bands',bands),('chests',chests)):
        if v:part=re.sub(r'^    %s: .*,$'%f,lambda _:'    %s: %s,'%(f,json.dumps(v,ensure_ascii=False,separators=(',',':'))),part,flags=re.M)
    return src[:at]+part+src[end:]
for f in('data.ts','outland.ts','northrend.ts','newlands.ts'):
    src=was=open(MAPS+f).read()
    for l in open(HERE+'cliffs.txt'):
        if l[0]=='#' or '|' not in l:continue
        zone,_,P=l.strip().split('|')
        if (not sys.argv[1:] or zone in sys.argv[1:]) and re.search(r"^  '?%s'?: \{$"%re.escape(zone),src,re.M):src=lay(zone,[tuple(map(float,p.split(','))) for p in P.split()],src)
    if src!=was:open(MAPS+f,'w').write(src)
