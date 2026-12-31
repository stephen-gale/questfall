"""The outdoor zones' landmarks brought in step with each set's marks.txt, in src/engine/maps/ as it stands (no $WOW_MAPS needed):
what each place is changes where it is; a place new to marks.txt (its spot given in map %) goes where the zone's others say
that % falls, or the nearest open ground clear of the towns (both sides'), the lair and the other landmarks; one gone from marks.txt goes. To move a place, change its % there and name it: `move=<zone>:<place>,...`.
A place whose spot is mostly water (a lake named at its middle) moves to the nearest shore.
    python3 scripts/wow-maps/marks.py"""
import json,re,os,sys
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
MAPS=HERE+'../../src/engine/maps/'
SETS=[('marks.txt','data.ts'),('outland/marks.txt','outland.ts'),('northrend/marks.txt','northrend.ts')]+[('newlands/marks.txt','newlands.ts')]*any('move=' in a for a in sys.argv)  # (the Blood Elves' and Draenei's keep their own spots: pack.py)
MOVE={tuple(q.split(':',1)) for a in sys.argv[1:] if a[:5]=='move=' for q in a[5:].split(',')}  # (zone, place): stood afresh
NEAR={'town':13,'lair':8,'mark':8}  # cells (4 m) a landmark keeps from each
src=open(HERE+'pack.py').read()
ID=eval(re.search(r'^ID=(dict\(.*\))$',src,re.M).group(1))
def places(table):
    Z={};z=None
    for l in open(HERE+table):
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
def room(o,g,away):
    """the nearest open, dry ground to where a new landmark falls, clear of the zone's edge, its roads (but a gate) and of `away`, and open before it, the way you see it from"""
    H,W=len(g),len(g[0]);x0,y0=o[2],o[3]
    def ok(i,j):
        c=[g[b][a] for b in range(j-3,j+4) for a in range(i-3,i+4)]
        return g[j][i] not in '#~vl' and ('gate' in o[1] or '=' not in c) and sum(q=='#' for q in c)<=10 and sum(q in '~v' for q in c)<=5 and not any(g[b][a] in '#~v' for b in range(j+1,j+6) for a in range(i-1,i+2) if b<H) and all((i+.5-x)**2+(j+.5-y)**2>=r*r for x,y,r in away)
    best=min((((i+.5-x0)**2+(j+.5-y0)**2,i,j) for j in range(5,H-5) for i in range(5,W-5) if ok(i,j)),default=None)
    return best and [o[0],o[1],best[1]+.5,best[2]+.5]
def rivals():
    """where the other side's towns stand (pact.ts): a place's name, or cells"""
    s=open(MAPS+'pact.ts').read();T={}
    for z,a in re.findall(r"(\w+): \{ at: ('[^']+'|\"[^\"]+\"|\[[\d, ]+\])",s):T.setdefault(z,[]).append(json.loads(a) if a[0]=='[' else a[1:-1])
    return T
RIVALS=rivals()
def step(table,data):
  DATA=MAPS+data;out=open(DATA).read()
  for key,want in places(table).items():
      zid=ID.get(key,key)
      at=re.search(r"^  '?%s'?: \{$"%re.escape(zid),out,re.M)
      if not at:print('no zone',key);continue
      m=re.compile(r'^    marks: (.*),$',re.M).search(out,at.end());old=json.loads(m.group(1));have={o[0]:o for o in old};was={**have};have={n:o for n,o in have.items() if (key,n) not in MOVE}
      new=[];line=None;fresh=set()
      for n,k,xy in want:
          if n in have:
              o=have[n]
              if o[1]!=k:print(key,n,o[1] or '-','->',k or '-')
              new.append([n,k,o[2],o[3]]);continue
          if not xy:print('NEEDS A SPOT',key,n);continue
          if not line:line=fit([(*p,*have[q][2:]) for q,_,p in want if p and q in have])
          (a,b),(c,d)=line;o=[n,k,round(float(a*xy[0]+b),1),round(float(c*xy[1]+d),1)];new.append(o);fresh.add(n)
      new+=[o for n,o in have.items() if o[1]=='outpost']  # (outposts.txt's own: outposts.mjs)
      for n in have:
          if n not in [w[0] for w in want] and have[n][1]!='outpost':print(key,'gone',n)
      zone=out[at.end():out.index('\n  },',at.end())];spot=lambda f:json.loads(re.search(r'^    %s: (\[[\d.,]+\])'%f,zone,re.M).group(1))
      g=[''.join(c*int(n or 1) for n,c in re.findall(r'(\d*)(\D)',r)) for r in re.search(r'^    rows: "([^"]*)"',zone,re.M).group(1).split('|')]
      towns=[(*spot('settle'),NEAR['town'])]+[(*(a if isinstance(a,list) else next(q[2:] for q in new if q[0]==a)),NEAR['town']) for a in RIVALS.get(zid,[])]
      for i,o in enumerate(new):
          away=towns+[(*spot('lair'),NEAR['lair'])]+[(q[2],q[3],NEAR['mark']) for q in new if q is not o and q[1] and not (q[0] in fresh and new.index(q)>i)]
          if o[0] in fresh and o[1]:
            new[i]=room(o,g,away) or o;print(key,'new',new[i],'(%.0f cells from its map %%)'%(((new[i][2]-o[2])**2+(new[i][3]-o[3])**2)**.5) if new[i] is not o else 'NO ROOM');continue
          s=ashore(o,g,[a for a in away if tuple(a[:2])!=(o[2],o[3])])
          if s is not o:print(key,'ashore',o,'->',s[2:]);new[i]=s
      if new!=old:out=out[:m.start(1)]+json.dumps(new,ensure_ascii=False,separators=(',',':'))+out[m.end(1):]
  open(DATA,'w').write(out)
if __name__=="__main__":
  for t in SETS:step(*t)
