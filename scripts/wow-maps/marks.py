"""The outdoor zones' landmarks brought in step with marks.txt, in src/engine/maps/data.ts as it stands (no $WOW_MAPS needed):
what each place is changes where it is; a place new to marks.txt (its spot given in map %) goes where the zone's others say
that % falls; one gone from marks.txt goes. Moving a place still takes the whole build (README.md).
A place whose spot is mostly water (a lake named at its middle) moves to the nearest shore.
    python3 scripts/wow-maps/marks.py"""
import json,re,os
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
DATA=HERE+'../../src/engine/maps/data.ts'
src=open(HERE+'pack.py').read()
ID=eval(re.search(r'^ID=(dict\(.*\))$',src,re.M).group(1))
def places():
    Z={};z=None
    for l in open(HERE+'marks.txt'):
        l=l.rstrip('\n')
        if not l:continue
        if l[0]=='@':z=Z.setdefault(l[1:].split('|')[0],[]);continue
        n,k,p=l.split('|');xy=tuple(map(float,p.split(','))) if re.match(r'^[\d.]+,[\d.]+$',p) else None
        z.append((n,'' if k=='-' else k,xy))
    return Z
def fit(P):
    """map % -> cells, from the places whose % is known: the middle one of the slopes between them, so one nudged clear of its neighbours doesn't pull it"""
    P=np.array(P)
    def line(a,b):
        s=[(b[j]-b[i])/(a[j]-a[i]) for i in range(len(a)) for j in range(i) if abs(a[j]-a[i])>8]
        m=np.median(s);return m,np.median(b-m*a)
    return line(P[:,0],P[:,2]),line(P[:,1],P[:,3])
def ashore(o,g,away):
    """the nearest dry spot to a landmark standing in water, clear of rock and of `away` (x, y, cells to keep)"""
    H,W=len(g),len(g[0]);x0,y0=int(o[2]),int(o[3])
    near=lambda x,y,r:[g[j][i] if 0<=j<H and 0<=i<W else '#' for j in range(y-r,y+r+1) for i in range(x-r,x+r+1)]
    wet=lambda x,y:sum(c in '~v' for c in near(x,y,3))/49
    if wet(x0,y0)<=.25:return o
    best=min(((i-x0)**2+(j-y0)**2,i,j) for j in range(4,H-4) for i in range(4,W-4)
        if g[j][i] not in '~vl' and '#' not in near(i,j,3) and wet(i,j)<=.1 and all((i-x)**2+(j-y)**2>=r*r for x,y,r in away))
    return [o[0],o[1],best[1]+.5,best[2]+.5]
out=open(DATA).read()
for key,want in places().items():
    zid=ID.get(key,key)
    at=re.search(r"^  '?%s'?: \{$"%re.escape(zid),out,re.M)
    if not at:print('no zone',key);continue
    m=re.compile(r'^    marks: (.*),$',re.M).search(out,at.end());old=json.loads(m.group(1));have={o[0]:o for o in old}
    new=[];line=None
    for n,k,xy in want:
        if n in have:
            o=have[n]
            if o[1]!=k:print(key,n,o[1] or '-','->',k or '-')
            new.append([n,k,o[2],o[3]]);continue
        if not xy:print('NEEDS A SPOT',key,n);continue
        if not line:line=fit([(*p,*have[q][2:]) for q,_,p in want if p and q in have])
        (a,b),(c,d)=line;o=[n,k,round(float(a*xy[0]+b),1),round(float(c*xy[1]+d),1)];new.append(o);print(key,'new',o)
    for n in have:
        if n not in [w[0] for w in want]:print(key,'gone',n)
    zone=out[at.end():out.index('\n  },',at.end())];spot=lambda f:json.loads(re.search(r'^    %s: (\[[\d.,]+\])'%f,zone,re.M).group(1))
    g=[''.join(c*int(n or 1) for n,c in re.findall(r'(\d*)(\D)',r)) for r in re.search(r'^    rows: "([^"]*)"',zone,re.M).group(1).split('|')]
    for i,o in enumerate(new):
        s=ashore(o,g,[(*spot('settle'),13),(*spot('lair'),8)]+[(q[2],q[3],8) for q in new if q is not o])
        if s is not o:print(key,'ashore',o,'->',s[2:]);new[i]=s
    if new!=old:out=out[:m.start(1)]+json.dumps(new,ensure_ascii=False,separators=(',',':'))+out[m.end(1):]
open(DATA,'w').write(out)
