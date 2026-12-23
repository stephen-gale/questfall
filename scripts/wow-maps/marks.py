"""The outdoor zones' landmarks brought in step with marks.txt, in src/engine/maps/data.ts as it stands (no $WOW_MAPS needed):
what each place is changes where it is; a place new to marks.txt (its spot given in map %) goes where the zone's others say
that % falls; one gone from marks.txt goes. Moving a place still takes the whole build (README.md).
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
    if new!=old:out=out[:m.start(1)]+json.dumps(new,ensure_ascii=False,separators=(',',':'))+out[m.end(1):]
open(DATA,'w').write(out)
