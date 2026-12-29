"""Islands and mountain spots WoW's maps have and ours had as sea or rock, from isles.txt, put into src/engine/maps/ as it stands:
`isle x,y rx,ry` land (its shore worn uneven) in a ring of shallows; `bar x,y x,y ...` shallows you wade to it by; `cut r x,y x,y ...` open ground through rock;
`mark name x,y` a landmark's own spot; `home kind x,y > x,y` one of a camp's homes (with no `x,y >`, one more); `band kind tier x,y ...` a small camp. Running it again changes nothing. After it: zonespots.py, plans.py.
    python3 scripts/wow-maps/isles.py"""
import json,math,re,sys
from itertools import groupby
sys.argv=sys.argv[:1]
from marks import HERE,MAPS
F=['data.ts','outland.ts','northrend.ts','newlands.ts']
xy=lambda s:tuple(map(float,s.split(',')))
def line(P,r):
    """the cells within r of a line through P"""
    for (ax,ay),(bx,by) in zip(P,P[1:]) if len(P)>1 else [(P[0],P[0])]:
        dx,dy=bx-ax,by-ay;L=dx*dx+dy*dy or 1
        for y in range(int(min(ay,by)-r)-1,int(max(ay,by)+r)+2):
            for x in range(int(min(ax,bx)-r)-1,int(max(ax,bx)+r)+2):
                t=max(0,min(1,((x+.5-ax)*dx+(y+.5-ay)*dy)/L))
                if math.hypot(x+.5-ax-dx*t,y+.5-ay-dy*t)<=r:yield x,y
def isle(c,r,grow=0):
    for y in range(int(c[1]-r[1]-grow)-1,int(c[1]+r[1]+grow)+2):
        for x in range(int(c[0]-r[0]-grow)-1,int(c[0]+r[0]+grow)+2):
            a=math.atan2(y+.5-c[1],x+.5-c[0]);w=1+.09*math.sin(3*a+c[0])+.06*math.sin(5*a+c[1])
            if math.hypot((x+.5-c[0])/(r[0]*w+grow),(y+.5-c[1])/(r[1]*w+grow))<=1:yield x,y
Z={}
for l in open(HERE+'isles.txt'):
    if l[0]=='@':z=Z.setdefault(l[1:].strip(),[])
    elif l[0]!='#' and l.strip():z.append(l.split())
for f in F:
    out=open(MAPS+f).read()
    for z,T in Z.items():
        at=re.search(r"^  '?%s'?: \{$"%re.escape(z),out,re.M)
        if not at:continue
        at=at.end();zone=out[at:out.index('\n  },',at)];was=zone
        m=re.search(r'^    rows: "([^"]*)"',zone,re.M);g=[list(''.join(k*int(n or 1) for n,k in re.findall(r'(\d*)(\D)',r))) for r in m.group(1).split('|')];H,W=len(g),len(g[0])
        def put(cells,over,by):
            for x,y in cells:
                if 1<x<W-2 and 1<y<H-2 and g[y][x] in over:g[y][x]=by
        for t in T:
            if t[0]=='isle':put(isle(xy(t[1]),xy(t[2])),'v~','.')
        for t in T:
            if t[0]=='isle':put(isle(xy(t[1]),xy(t[2]),1.6),'v','~')
            if t[0]=='bar':put(line([xy(p) for p in t[1:]],2),'v','~')
            if t[0]=='cut':put(line([xy(p) for p in t[2:]],float(t[1])),'#','.')
        zone=zone.replace(m.group(1),'|'.join(''.join((str(n) if n>1 else '')+k for k,n in ((k,len(list(q))) for k,q in groupby(r))) for r in g))
        def field(name,change):
            global zone
            q=re.search(r'^    %s: (.*),$'%name,zone,re.M);v=json.loads(q.group(1));change(v);zone=zone.replace(q.group(1),json.dumps(v,ensure_ascii=False,separators=(',',':')))
        num=lambda s:[int(v) if v==int(v) else v for v in xy(s)]
        for t in T:
            if t[0]=='mark':
                def move(v,n=' '.join(t[1:-1]),p=num(t[-1])):
                    q=next(q for q in v if q[0]==n);q[2:4]=p
                field('marks',move)
            if t[0]=='home':
                done=[]
                def home(v,i):
                    for c in v:
                        if c[0]!=t[1] or done:continue
                        to=num(t[-1]);L=c[i]
                        if to in L:done.append(1)
                        elif t[2]=='>':L.append(to);done.append(1)
                        elif num(t[2]) in L:L[L.index(num(t[2]))]=to;done.append(1)
                field('pockets',lambda v:home(v,3))
                if not done:field('bands',lambda v:home(v,2))
                assert done,(z,t)
            if t[0]=='band':
                b=[t[1],int(t[2]),[num(p) for p in t[3:]]];field('bands',lambda v:None if b in v else v.append(b))
        out=out[:at]+zone+out[at+len(was):];print(z,'done')
    open(MAPS+f,'w').write(out)
