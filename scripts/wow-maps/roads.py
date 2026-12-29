"""The outdoor zones' roads drawn again from each set's roads.txt (in WoW's map %), in src/engine/maps/ as it stands (no $WOW_MAPS needed), for the zones named:
the old ones go back to the ground about them (rock, woods, water or open), the new ones are cut through whatever they cross. What becomes of them in the game: layMap (index.ts).
    python3 scripts/wow-maps/roads.py nagrand hellfire ...
    python3 scripts/wow-maps/roads.py + tanaris ...   (only adds what roads.txt has and the map lacks)"""
import json,re,os,sys
from collections import Counter
from itertools import groupby
sys.argv,ARGS=sys.argv[:1],sys.argv[1:]
from marks import HERE,MAPS,ID,fit,places
SETS=[('','data.ts'),('outland/','outland.ts'),('northrend/','northrend.ts'),('newlands/','newlands.ts')]
WIDE=1.05  # cells (4 m) either side of its middle line
def lines(d):
    Z={};z=None
    for l in open(HERE+d+'roads.txt'):
        if l[0]=='#' or not l.strip():continue
        if l[0]!=' ':z=l.split()[0];Z[z]=[];continue
        Z[z].append([tuple(map(float,p.split(','))) for p in l.split()])
    return Z
def lay(g,roads,keep):
    H,W=len(g),len(g[0]);old={(x,y) for y in range(H) for x in range(W) if g[y][x] in '=%'}
    if not keep:
        was=[r[:] for r in g]
        for x,y in old:
            for r in range(2,9):
                near=Counter(was[j][i] for j in range(max(0,y-r),min(H,y+r+1)) for i in range(max(0,x-r),min(W,x+r+1)) if was[j][i] not in '=%')
                if g[y][x]=='%':near=Counter({c:n for c,n in near.items() if c in '~v'})
                if near:break
            g[y][x]=near.most_common(1)[0][0] if near else '.'
    for pts in roads:
        for (ax,ay),(bx,by) in zip(pts,pts[1:]):
            dx,dy=bx-ax,by-ay;L=dx*dx+dy*dy or 1
            for y in range(max(1,int(min(ay,by))-2),min(H-1,int(max(ay,by))+3)):
                for x in range(max(1,int(min(ax,bx))-2),min(W-1,int(max(ax,bx))+3)):
                    t=max(0,min(1,((x+.5-ax)*dx+(y+.5-ay)*dy)/L))
                    if (x+.5-ax-dx*t)**2+(y+.5-ay-dy*t)**2<=WIDE**2:g[y][x]='%' if g[y][x] in '~v%' else '='
if __name__=='__main__':
    keep='+' in ARGS
    for d,data in SETS:
        R,M=lines(d),places(d+'marks.txt');out=open(MAPS+data).read()
        for z in ARGS:
            if z not in R:continue
            at=re.search(r"^  '?%s'?: \{$"%re.escape(ID.get(z,z)),out,re.M).end();end=out.index('\n  },',at);zone=out[at:end]
            have={q[0]:q for q in json.loads(re.search(r'^    marks: (.*),$',zone,re.M).group(1))}
            (a,b),(c,e)=fit([(*p,*have[n][2:]) for n,_,p in M[z] if p and n in have])
            m=re.search(r'^    rows: "([^"]*)"',zone,re.M);g=[list(''.join(k*int(n or 1) for n,k in re.findall(r'(\d*)(\D)',r))) for r in m.group(1).split('|')]
            lay(g,[[(a*x+b,c*y+e) for x,y in l] for l in R[z]],keep)
            rows='|'.join(''.join((str(n) if n>1 else '')+k for k,n in ((k,len(list(q))) for k,q in groupby(r))) for r in g)
            out=out[:at+m.start(1)]+rows+out[at+m.end(1):];print(z,'drawn')
        open(MAPS+data,'w').write(out)
