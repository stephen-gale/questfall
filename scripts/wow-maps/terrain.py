"""Where WoW's own ground can be walked in each outdoor zone, on our cells -> terrain.txt (Steve 2026-12-30, of Gnomeregan in open snow: "Yes, every zone" to redrawing the mountains from the real terrain).
Our outlines were traced off WoW's painted maps, which only hint at its mountains; this puts them into src/engine/maps/ as it stands, and is safe to run again. Its client data has the ground's height every 4 yards: ground too steep to climb (over 50 degrees) is a cliff, and what the
cliffs cut off from everywhere anyone stands is a mountain's top. A cell is `#` where most of it is either, `.` where most can be walked, `?` where the land is another zone's or the sea's.
    python3 -I scripts/wow-maps/terrain.py <AzerothCore's data.zip> [zone ...]      (townbuildings.py says where it's from; never commit any of it)"""
import json,re,struct,sys,zipfile,collections
import numpy as np
from scipy import ndimage as nd
ROOT=__file__.rsplit('/',3)[0] if __file__.count('/')>2 else '.'
Z=zipfile.ZipFile(sys.argv[1]);ONLY=sys.argv[2:];sys.argv=sys.argv[:1];sys.path.insert(0,ROOT+'/scripts/wow-maps')
from marks import HERE,MAPS,ID,fit,places
NAMES={n.split('/')[-1]:n for n in Z.namelist()};TILE=533.33333;MID=32*TILE;N=128;STEP=TILE/N
BEHIND=1.6;DEPTH=4  # cells from a cave's middle to the rock behind it, and how deep that is
ROOM=8  # cells kept open round a town's middle
FAR=8  # cells a camp may be moved out of rock
CLIFF=1.19;PLAYED=3;OPEN=.5  # the steepest anyone walks (tan 50); how many stand on ground for it to be part of the zone; how much of a cell can be walked for it to be open
key=lambda s:re.sub(r'[^a-z]','',re.sub(r'^the ','',s.strip().lower()))
def dbc(f):
    b=Z.read(NAMES[f]);n,k,s,_=struct.unpack_from('<4I',b,4);t=b[20+n*s:]
    return [struct.unpack_from('<%dI'%k,b,20+i*s) for i in range(n)],lambda o:t[o:t.index(b'\0',o)].decode('latin1')
F=lambda i:struct.unpack('<f',struct.pack('<I',i))[0]
A,T_=dbc('AreaTable.dbc');NAME={r[0]:key(T_(r[11])) for r in A};UP={r[0]:r[2] or r[0] for r in A}
WIN={NAME[r[2]]:(r[1],r[2],*map(F,r[4:8])) for r in dbc('WorldMapArea.dbc')[0] if r[1] in (0,1,530,571,609) and r[2]}
tiles={}
def tile(m,i,j):
    """a square's heights (129 x 129), the zone each 33 yards of it is in, and the water's height over it (none: -9999)"""
    k='%03d%02d%02d.map'%(m,i,j)
    if k not in tiles:
        if k not in NAMES:tiles[k]=None
        else:
            d=Z.read(NAMES[k]);h=struct.unpack_from('<11I',d);_,flat,one=struct.unpack_from('<4sHH',d,h[3])
            zone=np.full((16,16),UP.get(one,0)) if flat&1 else np.array([UP.get(a,0) for a in struct.unpack_from('<256H',d,h[3]+8)]).reshape(16,16)
            _,fl,lo,hi=struct.unpack_from('<4sIff',d,h[5]);p=h[5]+16;n=129*129
            v=np.full(n,lo) if fl&1 else np.frombuffer(d,'<u2',n,p)*((hi-lo)/65535)+lo if fl&2 else np.frombuffer(d,'u1',n,p)*((hi-lo)/255)+lo if fl&4 else np.frombuffer(d,'<f4',n,p)
            wet=np.full((129,129),-9999.)
            if h[7]:
                _,wf,_,_,ox,oy,ww,wh,lvl=struct.unpack_from('<4sBBHBBBBf',d,h[7]);q=h[7]+16
                if not wf&1:q+=256*2+256
                wet[oy:oy+wh,ox:ox+ww]=lvl if wf&2 else np.frombuffer(d,'<f4',ww*wh,q).reshape(wh,ww)
            tiles[k]=(v.reshape(129,129).astype(float),zone,wet)
    return tiles[k]
def land(m,L,R,T,B):
    """a map's window: heights, zones and water, a row north to south, a column west to east"""
    x0,x1=int((MID-T)/STEP),int((MID-B)/STEP)+1;y0,y1=int((MID-L)/STEP),int((MID-R)/STEP)+1
    H=np.full((x1-x0,y1-y0),np.nan);O=np.zeros(H.shape,int);WET=np.full(H.shape,-9999.)
    for i in range(x0//N,x1//N+1):
        for j in range(y0//N,y1//N+1):
            t=tile(m,i,j)
            if t is None:continue
            a,b=max(x0,i*N),min(x1,(i+1)*N);c,d=max(y0,j*N),min(y1,(j+1)*N)
            if a>=b or c>=d:continue
            s=(slice(a-x0,b-x0),slice(c-y0,d-y0));u=(slice(a-i*N,b-i*N),slice(c-j*N,d-j*N))
            H[s]=t[0][u];WET[s]=t[2][u];O[s]=np.repeat(np.repeat(t[1],8,0),8,1)[u]
    return H,O,WET,x0,y0
SPOTS={};z=None
for l in open(HERE+'zonespots.txt'):
    if l[0]=='@':z=SPOTS.setdefault(l[1:].strip(),[])
    elif l[:2]=='m ':z+=[tuple(map(float,p.split(','))) for p in l.split()[2:]]
SHIFT={'epl':(6.1,9.8,8.4,6.9)}  # cells our map's west, east, north and south edges lie over from the client's: Wrath drew the Eastern Plaguelands' on another window (areas.py)
MOUTH=dict(re.findall(r"(\w+): '([^']+)'",(q:=open(MAPS+'index.ts').read())[(i:=q.index('export const MOUTHS')):q.index('};',i)]))  # landmarks that go into the rock
POSTS=collections.defaultdict(list);z=None  # the lone buildings, camps and caves (outposts.txt), at WoW's own spots: a cave needs its rock, the rest their ground
for l in open(HERE+'outposts.txt'):
    if l[0]=='@':z=l[1:].strip()
    elif q:=re.match(r'([\d.]+),([\d.]+) ~?(.+?) \| =?(\S+)',l):POSTS[z].append([q[3],'a cave' if re.search('cave|titandoor|skulltunnel|slabden|goodden',q[4]) else 'a post',float(q[1]),float(q[2])])
MOUTH['a cave']='*'
PACT=collections.defaultdict(list)  # where the other side lands, by a place's name or its cells (maps/pact.ts)
for k,a in re.findall(r"(\w+): \{ at: ('[^']+'|\"[^\"]+\"|\[\d+, \d+\])",open(MAPS+'pact.ts').read()):PACT[k].append(json.loads(a) if a[0]=='[' else a[1:-1])
def afresh():  # (each worker its own)
    global Z;Z=zipfile.ZipFile(Z.filename)
def zones():
    for d,data in(('','data'),('outland/','outland'),('northrend/','northrend'),('newlands/','newlands')):
        src=open(MAPS+data+'.ts').read();label={l[1:].split('|')[0]:key(l.split('|')[1]) for l in open(HERE+d+'marks.txt') if l[0]=='@'}
        for z,P in places(d+'marks.txt').items():
            k=ID.get(z,z);at=re.search(r"^  '?%s'?: \{$"%re.escape(k),src,re.M).end();part=src[at:src.index('\n  },',at)]
            get=lambda f:json.loads(q[1]) if (q:=re.search(r'^    %s: (.*),$'%f,part,re.M)) else None
            have={q[0]:q for q in get('marks') if q[1]!='outpost'};rows=[re.sub(r'(\d+)(\D)',lambda q:q[2]*int(q[1]),r) for r in get('rows').split('|')]
            yield k,label[z],fit([(*p,*have[n][2:]) for n,_,p in P if p and n in have]),rows,get
def ground(k,label,at,rows,get):
    wo,eo,no,so=SHIFT.get(k,(0,0,0,0));back=lambda v,lo,hi,n:(v-lo)/(1+(hi-lo)/n)
    w=WIN.get(label) or WIN[next(q for q in WIN if label in q or q in label)];m,zid,L,R,T,B=w;(a,b),(c,e)=at
    H,O,WET,x0,y0=land(m,L,R,T,B);h,wd=len(rows),len(rows[0])
    # our cells' corners, in its squares
    cx=lambda x:(MID-(L-(L-R)*(back(x,wo,eo,len(rows[0]))-b)/a/100))/STEP-y0;cy=lambda y:(MID-(T-(T-B)*(back(y,no,so,len(rows))-e)/c/100))/STEP-x0
    gy,gx=np.gradient(np.nan_to_num(H,nan=-500),STEP);deep=(WET-np.nan_to_num(H,nan=-500))>3
    walk=((np.hypot(gx,gy)<CLIFF)|deep)&~np.isnan(H);lab,n=nd.label(walk)
    stood=collections.Counter()
    for x,y in SPOTS.get(k,[]):
        i,j=int(cy(y+.5)),int(cx(x+.5))
        if 0<=i<lab.shape[0] and 0<=j<lab.shape[1] and lab[i,j]:stood[lab[i,j]]+=1
    for q in [get('settle')]+[o[2:] for o in get('marks')]:
        i,j=int(cy(q[1])),int(cx(q[0]));w_=lab[max(0,i-3):i+4,max(0,j-3):j+4]
        if w_.any():stood[np.bincount(w_[w_>0]).argmax()]+=PLAYED
    for y in range(h):
        for x in range(wd):
            if rows[y][x] in '=%':
                i,j=int(cy(y+.5)),int(cx(x+.5))
                if 0<=i<lab.shape[0] and 0<=j<lab.shape[1] and lab[i,j]:stood[lab[i,j]]+=.25
    size=np.bincount(lab.ravel(),minlength=n+1);live=np.zeros(n+1,bool)
    for q,v in stood.items():
        if v>=PLAYED and size[q]>60:
            t=np.round(H[lab==q]);live[q]=t.max()-t.min()>12 or size[q]<4000  # (never the flat floor laid under a zone that floats in the void)
            c_=np.unique(t,return_counts=True);live[q]&=c_[1].max()<.5*size[q] or size[q]<4000
    can=live[lab]&~deep;mine=O==zid
    out=np.full((h,wd),'?');share=np.zeros((h,wd))
    for y in range(h):
        i0,i1=int(cy(y)),max(int(cy(y))+1,int(cy(y+1)))
        for x in range(wd):
            j0,j1=int(cx(x)),max(int(cx(x))+1,int(cx(x+1)))
            if i0<0 or j0<0 or i1>H.shape[0] or j1>H.shape[1]:continue
            s=(slice(i0,i1),slice(j0,j1));share[y,x]=can[s].mean()
            if deep[s].mean()>.4:continue
            out[y,x]=('#' if walk[s].mean()<.6 else '^') if share[y,x]<OPEN else '.' if mine[s].mean()>.6 else '?'
    return out,share,dict(yards=(L-R)/100/a,live=int(live.sum()))

def lay(k,g,share,rows,get,also=()):
    """our rows with WoW's rock in them: what it can't walk closed, what it can opened where anyone stands near or our own ground came right up to it; roads, water and what's round towns and places left alone"""
    r=np.array([list(q) for q in rows]);h,w=r.shape;yy,xx=np.mgrid[0:h,0:w];disc=lambda x,y,q:(xx+.5-x)**2+(yy+.5-y)**2<=q*q
    way=np.isin(r,list('=%'));wet=np.isin(r,list('~vl'));was=np.isin(r,list('.w,'));rock=np.isin(g,list('#^'));wow=g=='.'
    stands=np.zeros((h,w),bool)
    pts=[(int(x),int(y)) for x,y in SPOTS.get(k,[]) if 0<=x<w and 0<=y<h];n_=np.zeros((h,w))
    for x,y in pts:n_[y,x]+=1
    n_=nd.uniform_filter(n_,9)*81;stands|=[[False]*w]*h
    for x,y in pts:stands[y,x]=n_[y,x]>2.5 or was[y,x]
    for x,y in [o[2:] for o in get('marks')]+[get('settle')]:
        if 0<=x<w and 0<=y<h:stands[int(y),int(x)]=True
    near=nd.binary_dilation(stands&wow,iterations=7,mask=wow)|nd.binary_dilation(was&wow,iterations=3,mask=wow)
    ok=(was&~rock)|(near&wow);road=nd.binary_dilation(way,np.ones((3,3)));ok|=road&(was|way)
    dry=ok&~wet;body=ok|wet
    # no lanes one cell wide, no lone rocks of a cell or two
    lab,n=nd.label(~body,np.ones((3,3)));body|=(np.bincount(lab.ravel())[lab]<4)&~wet
    met=nd.binary_dilation(stands|way,iterations=5);body=nd.binary_opening(body,np.ones((2,2)))&(met|nd.binary_opening(body,np.ones((4,4))))|way|wet  # (and off where anyone stands, only ground with some room to it: not the threads of a slope just gentle enough to climb)
    lab,n=nd.label(~body,np.ones((3,3)));body|=(np.bincount(lab.ravel())[lab]<4)&~wet
    # what WoW can walk between and our cells are too coarse for: a way through, by the likeliest cells
    sx,sy=get('settle')
    for x,y in [(sx,sy)]+[a if isinstance(a,list) else next(o[2:] for o in get('marks') if o[0]==a) for a in PACT.get(k,[])]:body|=disc(x,y,ROOM)&~wet
    woods=r=='w';walkable=lambda b:b&~np.isin(r,list('vl'))&~woods;cost=np.where(np.isin(r,list('vl')),200.,np.where(woods&body,2.5,1+(1-share)*12))
    # a cave, a mine or a door that WoW has in a hillside too gentle for a cliff: its own hill, on to the rock behind it if that's near
    hill=np.zeros((h,w),bool);busy=way|wet
    for x,y in [(sx,sy)]+[a if isinstance(a,list) else next(o[2:] for o in get('marks') if o[0]==a) for a in PACT.get(k,[])]:busy|=disc(x,y,ROOM)
    for o in get('marks'):
        if o[1] and (MOUTH.get(o[1])=='*' or k in MOUTH.get(o[1],'').split()):continue
        if o[1]:busy|=disc(o[2],o[3],3.5)
    for n,kind,x,y in get('marks'):
        if not(MOUTH.get(kind)=='*' or k in MOUTH.get(kind,'').split()):continue
        top=y-BEHIND;far=next((q for q in range(1,9) if 0<=int(top-q)<h and not body[int(top-q),int(x)]),0)
        hill|=((xx+.5-x)/3.6)**2+((yy+.5-(top-DEPTH/2))/(DEPTH/2+.4))**2<=1
        if far:hill|=(abs(xx+.5-x)<=2.6)&(yy+.5<=top-DEPTH/2)&(yy+.5>=top-far-1)
    hill&=~busy;body&=~hill;cost=np.where(hill&(cost<200),60.,cost)
    keep=[(int(o[2]),int(o[3])) for o in get('marks') if o[1]]+[(int(x),int(y)) for x,y in also]
    for x,y in keep:q=disc(x+.5,y+.5,2.5)&~wet&~hill;body|=q;woods&=~q
    import heapq
    while True:
        lab,n=nd.label(walkable(body));main=lab[int(sy),int(sx)];size=np.bincount(lab.ravel());size[0]=size[main]=0
        big=[i for i in range(1,n+1) if size[i]>=25 and (stands&(lab==i)).any() or i in {lab[y,x] for x,y in keep if 0<=x<w and 0<=y<h} and size[i]]
        if not big:break
        # from all of the main ground out to the nearest of the rest
        D=np.full((h,w),np.inf);P={};q=[]
        for y,x in np.argwhere((lab==main)&nd.binary_dilation(lab!=main)):D[y,x]=0;q.append((0.,int(y),int(x)))
        heapq.heapify(q);left=set(big);end=None
        while q:
            d,y,x=heapq.heappop(q)
            if d>D[y,x]:continue
            if lab[y,x] in left:end=(y,x);break
            for a,b in((1,0),(-1,0),(0,1),(0,-1)):
                Y,X=y+a,x+b
                if 2<=Y<h-2 and 2<=X<w-2 and d+cost[Y,X]<D[Y,X] and lab[Y,X]!=main:D[Y,X]=d+cost[Y,X];P[Y,X]=(y,x);heapq.heappush(q,(D[Y,X],Y,X))
        if end is None:break
        c=end;n0=walkable(body).sum()
        while c in P:
            body[max(2,c[0]-1):c[0]+2,max(2,c[1]-1):c[1]+2]|=~np.isin(r,list('vl'))[max(2,c[0]-1):c[0]+2,max(2,c[1]-1):c[1]+2];woods[max(2,c[0]-1):c[0]+2,max(2,c[1]-1):c[1]+2]=False;c=P[c]
        if r[end] in 'vl' or walkable(body).sum()==n0:  # (over deep water: a bridge's or a dock's business, or it's closed)
            for i in left:
                if lab[end]==i:body&=~(lab==i)
    lab,n=nd.label(walkable(body));main=lab==lab[int(sy),int(sx)];lab,n=nd.label(woods&body);edge=np.unique(lab[nd.binary_dilation(main)]);body&=main|wet|np.isin(lab,edge[edge>0])
    out=r.copy();out[(r=='w')&~woods]='.';out[~body&~wet&~way]='#';new=body&(r=='#');out[new]='.'
    return out

def pack(r):return re.sub(r'(.)\1*',lambda m:(str(len(m[0])) if len(m[0])>1 else '')+m[1],r)
KINDS={};z=None
for l in open(HERE+'zonespots.txt'):
    if l[0]=='@':z=KINDS.setdefault(l[1:].strip(),{})
    elif l[:2]=='m ':q=l.split();z[q[1]]=[tuple(map(float,p.split(','))) for p in q[2:]]
def one(z):
    """one zone's new ground, and whoever stood where there's rock now, moved: (what it's called, its mask, its fields, a line to print)"""
    k,label,at,rows,F=z;get=lambda f:[q for q in json.loads(F[f]) if q[1]!='outpost']+POSTS[k] if f=='marks' else json.loads(F[f]) if F.get(f) else None
    g,share,_=ground(k,label,at,rows,get);mask='|'.join(pack(''.join(r).replace('^','#')) for r in g)
    also=[]  # (this once: n_ is the last turn's)
    for turn in range(4):  # (whoever'd have to go too far from where WoW has them keeps their ground, open and joined up: a cave's mouth, a ledge)
        left=len(also);new=lay(k,g,share,rows,get,also)
        h,w=new.shape;solid=np.isin(new,list('#vl'));wet=np.isin(new,list('~%'));room=nd.distance_transform_edt(~np.pad(solid,1,constant_values=True))[1:-1,1:-1];yy,xx=np.mgrid[0:h,0:w];n_=0
        P,B,C=(get(f) or [] for f in('pockets','bands','chests'));homes=[q for p in P for q in p[3]]+[q for b in B for q in b[2]];away=[o[2:] for o in get('marks') if o[1]]+[get('settle')]
        def go(q,kind,least):
            nonlocal n_
            x,y=int(q[0]),int(q[1])
            if room[y,x]>=1:return q
            n_+=1;homes.remove(q) if q in homes else None
            free=(room>=least)&((wet[y,x]|(rows[y][x] in '~%'))==wet)&(new!='=');free&=np.min([np.hypot(xx-a,yy-b) for a,b in homes]+[np.full((h,w),99.)],0)>=3;free&=np.min([np.hypot(xx-a,yy-b) for a,b in away],0)>=5
            D=np.where(free,np.hypot(xx-x,yy-y),1e9)
            own=np.full((h,w),1e9)
            for a,b in KINDS.get(k,{}).get(kind,[]):
                a,b=int(a),int(b)
                if 0<=a<w and 0<=b<h and D[b,a]<=14:own[b,a]=D[b,a]
            D=own if own.min()<1e9 else D;b,a=np.unravel_index(D.argmin(),D.shape);t=[int(a),int(b)]
            if kind and np.hypot(a-x,b-y)>FAR:also.append(q);t=q
            homes.append(t);return t
        for p in P:p[3]=[go(q,p[0],1.9) for q in p[3]]
        for b in B:b[2]=[go(q,b[0],1.9) for q in b[2]]
        C=[go(q,'',1.9) for q in C];L_=get('lair');x,y=int(L_[0]),int(L_[1]);lair=L_
        if room[y,x]<4:D=np.where((room>=4.5)&(np.min([np.hypot(xx-a,yy-b) for a,b in away],0)>=9),np.hypot(xx-x,yy-y),1e9);b,a=np.unravel_index(D.argmin(),D.shape);lair=[int(a),int(b)] if D.min()<30 else L_
        if len(also)==left:break
    r=np.array([list(q) for q in rows])
    return k,mask,(('rows','|'.join(pack(''.join(q)) for q in new)),('pockets',P),('bands',B),('chests',C),('lair',lair)),'%-16s closed %d opened %d, %d camps and chests moved%s'%(k,((new=='#')&(r!='#')).sum(),((new!='#')&(r=='#')).sum(),n_,', lair %s -> %s'%(L_,lair) if lair is not L_ else '')
def main():
    from multiprocessing import Pool
    out={d:open(MAPS+d+'.ts').read() for d in('data','outland','northrend','newlands')}
    was=dict(l.rstrip('\n').split(' ',1) for l in open(HERE+'terrain.txt') if l[0]!='#') if ONLY else {}
    jobs=[(k,label,at,rows,{f:json.dumps(v) for f in('marks','settle','pockets','bands','chests','lair') if (v:=get(f)) is not None}) for k,label,at,rows,get in zones() if not ONLY or k in ONLY]
    with Pool(4,afresh) as p:
        for k,mask,fields,said in p.imap(one,jobs):
            was[k]=mask;f,m=next((f,m) for f in out if (m:=re.search(r"^  '?%s'?: \{$"%re.escape(k),out[f],re.M)));src=out[f];i=m.end();j=src.index('\n  },',i);part=src[i:j]
            for name,v in fields:
                if v:part=re.sub(r'^    %s: .*,$'%name,lambda _:'    %s: %s,'%(name,json.dumps(v,ensure_ascii=False,separators=(',',':'))),part,flags=re.M)
            out[f]=src[:i]+part+src[j:];print(said)
    for f in out:open(MAPS+f+'.ts','w').write(out[f])
    open(HERE+'terrain.txt','w').write("# Where WoW's own ground can be walked in each outdoor zone, on our cells: made by terrain.py, never by hand. `#` too steep, or cut off by what is; `.` walked; `?` another zone's, or the sea.\n"+''.join('%s %s\n'%q for q in was.items()))
if __name__=='__main__' and not globals().get('LOOK'):main()
