"""Each dungeon's and raid's floor as its own WoW map draws it, traced -> traces/<key>.png (a pixel's value: 0 rock, 1 floor, 2 paved, 3 soft
ground, 4 shallows, 5 lava, 6 deep water), which dun.py lays out in place of dungeons.txt's plain rectangles and ellipses (those then only say
which room is which). In dungeons.txt, under a dungeon:
    - <r|o> x,y,a,b[,turn]    not floor, though the map shows it (a roof, a picture's label)
    + <r|o> x,y,a,b[,turn]    floor the tracing missed
    + <breadth> x,y x,y ...  floor along a way; + p x,y x,y ... a patch by its corners (- too)
    x ...                     cut out last of all, through what `+` and the rooms add (on parchment `-` only clears what the map shows, before those)
    = / , / ~ / ! / v / . <r|o> ...   paved, soft ground (grass or earth inside built halls), shallows, lava, deep water, plain floor again, where it's floor (each over the ones before it)
    | x,y x,y ...             a wall along those points, through what the tracing ran together
    ink <word ...>            how to read this map (`lava`: its orange is lava; `water`: its blue is shallows; `grass`: its green is soft;
                              `keep`: the small holes are pillars, not labels; `wide <n>`: look so far (%) round the rooms; `walls`: the dark between rooms drawn close together is rock, which the tracing would run together; `plain`: no tracing, only `+`; `drawn`: no tracing, the rooms and ways as written, `+` and `-`; `tight`: the parchment itself leaks in, so take less; `pale <n>`: floor is what's lighter than n and its rocks aren't)
    python3 trace.py --again <zone ...>   only its `+` and `x` lines put on to the trace it has (a room added or a wall cut later), with no need of the maps
    python3 trace.py [zone ...]   (WOW_SET as everywhere; the maps in $WOW_MAPS/maps/dungeons and $WOW_MAPS/dun; look at $WOW_MAPS/traced/)"""
import os,sys
import numpy as np,cv2
from paths import W,HERE,SET
from dunplan import DUN,F as PX,shape,extent,TR
SHOW=W+'traced/'
MISS={}
def parchment(m,at,tight=False):
    """WoW's later maps are drawn on parchment, each place's rock and walls darker than it, its floors as light: the light patches where a room or way is known to be (`at`, points in hundredths across and down)."""
    m=cv2.resize(m,(1002,668),interpolation=cv2.INTER_AREA);ink=(cv2.cvtColor(m,cv2.COLOR_BGR2GRAY)<34).astype(np.uint8);ink[:40]=ink[-40:]=0;ink[:,:40]=ink[:,-40:]=0
    if ink.mean()<.03:m=cv2.inpaint(m,cv2.dilate(ink,np.ones((5,5),np.uint8)),5,cv2.INPAINT_TELEA) # (our own notes on some copies)
    l=cv2.cvtColor(cv2.GaussianBlur(m,(0,0),1),cv2.COLOR_BGR2LAB)[...,0].astype(np.float32)
    dl=cv2.GaussianBlur(l,(0,0),45)-l;q=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n));tries=[]
    at=[(int(a*10.02),int(b*6.68)) for a,b in at];at=[p for p in at if 0<=p[0]<1002 and 0<=p[1]<668]
    for t in(5,7,9,11,13,16): # (how dark a line is, and how wide a gap in it to close, whichever finds the most of the places without running out on to the parchment)
        dark=(dl>t).astype(np.uint8);n,k,st,_=cv2.connectedComponentsWithStats(dark);dark=np.isin(k,[i for i in range(1,n) if st[i,4]>500]).astype(np.uint8) # (not the skulls, labels and dust)
        for g in(1,3,5,7,9):
            n,k,st,_=cv2.connectedComponentsWithStats(1-cv2.dilate(dark,q(g)),connectivity=4)
            e=np.concatenate([k[45,60:-60],k[-35,60:-60],k[60:-60,35],k[60:-60,-35]]);out={i for i in range(1,n) if (e==i).sum()>400}|{0}
            found=[{i for i in np.unique(k[max(0,y-7):y+8,max(0,x-7):x+8]) if i not in out} for x,y in at];keep=set().union(*found) if found else set()
            M=np.isin(k,list(keep)).astype(np.uint8);tries.append((sum(map(bool,found))-M.sum()/(9000 if tight else 40000)-g*.12,g,k,found,M,st))
    if not tries:return np.zeros((668,1002),np.uint8)
    tries.sort(key=lambda t:-t[0]);_,g,k,found,M,st=tries[0];grow=lambda M,g:cv2.dilate(M,q(g)) if g>1 else M;F=grow(M,g)
    for j in range(len(at)): # (a place only another try finds)
        if not found[j]:
            for _,g,k,f,_,st in tries:
                if f[j] and sum(st[i,4] for i in f[j])<(5000 if tight else 14000):F|=grow(np.isin(k,list(f[j])).astype(np.uint8),g);break
    F=cv2.morphologyEx(F,cv2.MORPH_CLOSE,q(7));n,k,st,_=cv2.connectedComponentsWithStats(1-F,connectivity=4)
    F[np.isin(k,[i for i in range(1,n) if st[i,4]<500])]=1 # (what's marked on the floor)
    return F
def source(d,parch=False):
    ink=d['ink']
    """The map (BGR) at PX pixels a unit, and where its corner lies; `parch`: with it, what's floor on each parchment."""
    x0,y0,x1,y1=extent(d);w,h=int((x1-x0)*PX),int((y1-y0)*PX);out=np.zeros((h,w,3),np.uint8);on=np.zeros((h,w),bool);F=np.zeros((h,w),np.uint8)
    for n,(dx,dy),(fx,fy) in d['floors']:
        old=not SET and os.path.exists(W+'maps/dungeons/%s.png'%n);m=cv2.imread(W+('maps/dungeons/%s.png' if old else 'dun/m_%s.jpg')%n)
        f=parchment(m,[((x-dx)/1.5/fx,(y-dy)/fy) for l,x,y in d['on'] if l==n],'tight' in ink) if parch else None
        m=cv2.resize(m,(int((100 if old else 150)*fx*PX),int(100*fy*PX)),interpolation=cv2.INTER_AREA);f=cv2.resize(f*255,m.shape[1::-1],interpolation=cv2.INTER_AREA)>110 if parch else None
        a,b=int((dx-x0)*PX),int((dy-y0)*PX);sx,sy=max(0,-a),max(0,-b);cl=lambda m:m[sy:h-b if b+m.shape[0]>h else None,sx:w-a if a+m.shape[1]>w else None];m=cl(m);f=cl(f) if parch else f;a,b=max(a,0),max(b,0)
        out[b:b+m.shape[0],a:a+m.shape[1]]=m;on[b:b+m.shape[0],a:a+m.shape[1]]=True
        if parch:F[b:b+m.shape[0],a:a+m.shape[1]]|=f
    return out,on,x0,y0,F
def fill(d,o,sh,shapes,grow=0,cor=0):
    m=np.zeros(sh,np.uint8)
    for s,a in shapes:cv2.fillPoly(m,[np.round((np.array(shape(s,a,grow))-o)*PX).astype(np.int32)],1)
    if cor:
        for w,c in d['cor']:cv2.polylines(m,[np.round((np.array(c)-o)*PX).astype(np.int32)],False,1,max(2,int((w*cor+grow*2)*PX)))
    return m>0
def trace(k):
    cv2.setRNGSeed(7) # (the same every time)
    d=DUN[k];parch=bool(SET) and 'atlas' not in d['ink'] and 'plain' not in d['ink'] and 'drawn' not in d['ink'];im,on,x0,y0,P=source(d,parch);o=np.array([x0,y0]);sh=im.shape[:2];ink=d['ink'];rooms=[(r['sh'],r['at']) for r in d['rooms']]
    if 'plain' in ink:M=np.zeros(sh,np.uint8)
    elif 'drawn' in ink:
        M=np.zeros(sh,np.uint8);M[fill(d,o,sh,rooms)]=1
        for w,c in d['cor']:cv2.polylines(M,[np.round((np.array(c)-o)*PX).astype(np.int32)],False,1,max(2,int(w*PX)))
    elif parch: # (a room or way it doesn't show, or not clearly, as dungeons.txt has it)
        M=P.copy();M[fill(d,o,sh,d['cut'])]=0;miss=[r for r in rooms if not M[fill(d,o,sh,[r],-1)].mean()>.25];MISS[k]=[r['name'] for r in d['rooms'] if (r['sh'],r['at']) in miss]
        M[fill(d,o,sh,miss)]=1
        for w,c in d['cor']:
            for a,b in zip(c,c[1:]):
                g=np.zeros(sh,np.uint8);cv2.line(g,*[tuple(int(t) for t in (np.array(e)-o)*PX) for e in(a,b)],1,max(2,int(w*.6*PX)));M[g>0]=1
    else:
        lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32);g=lab[...,0];s=PX/2.56
        tex=cv2.GaussianBlur(np.abs(g-cv2.GaussianBlur(g,(0,0),1.5*s)),(0,0),1.5*s)
        feat=np.dstack([g,np.clip(tex*14,0,255),lab[...,2]]).clip(0,255).astype(np.uint8)
        wide=float(ink[ink.index('wide')+1]) if 'wide' in ink else 6
        m=np.full(sh,cv2.GC_PR_BGD,np.uint8);out=fill(d,o,sh,rooms,wide,1);inn=fill(d,o,sh,rooms,-1.5,.6);m[~out|~on]=cv2.GC_BGD;m[inn&on]=cv2.GC_PR_FGD
        m[fill(d,o,sh,d['cut'])]=cv2.GC_BGD;m[fill(d,o,sh,d['add'])&on]=cv2.GC_FGD
        cv2.grabCut(feat,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);M=((m==1)|(m==3)).astype(np.uint8)
        q=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(n*s)|1,int(n*s)|1))
        M=cv2.morphologyEx(cv2.morphologyEx(M,cv2.MORPH_CLOSE,q(3)),cv2.MORPH_OPEN,q(2))
        # (small holes are the map's numbers, not pillars)
        n,l,st,_=cv2.connectedComponentsWithStats(1-M,connectivity=4)
        for i in range(1,n):
            if st[i,4]<(1 if 'keep' in ink else 5)*PX*PX:M[l==i]=1
    if 'walls' in ink: # (the dark between two rooms is rock, however close the map draws them: what's far darker than the floor, but for the ways through it)
        q=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(n*PX)|1,int(n*PX)|1));g=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),.25*PX),cv2.COLOR_BGR2HSV)[...,2];t=min(62,.5*np.median(g[M>0]));V=cv2.morphologyEx(((g<t)&(M>0)).astype(np.uint8),cv2.MORPH_OPEN,q(1.1));old=M.copy()
        n,l,st,_=cv2.connectedComponentsWithStats(V);V=np.isin(l,[i for i in range(1,n) if st[i,4]>(4 if 'keep' in ink else 9)*PX*PX]);M[V]=0
        for w,c in d['cor']:cv2.polylines(M,[np.round((np.array(c)-o)*PX).astype(np.int32)],False,1,max(2,int(min(w,3.4)*PX)))
        M&=old
    if 'pale' in ink: # (sand among brown rocks)
        q=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(n*PX)|1,int(n*PX)|1));M=((cv2.GaussianBlur(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(0,0),1.2)>float(ink[ink.index('pale')+1]))&on).astype(np.uint8);M=cv2.morphologyEx(cv2.morphologyEx(M,cv2.MORPH_CLOSE,q(1.2)),cv2.MORPH_OPEN,q(1.2))
    M[fill(d,o,sh,d['add'])]=1;M[fill(d,o,sh,d['cut'])&(not parch)]=0;M[fill(d,o,sh,d['hole'])]=0
    n,l,st,_=cv2.connectedComponentsWithStats(M);keep=np.unique(l[fill(d,o,sh,rooms,-1)]);M=np.isin(l,keep[keep>0]).astype(np.uint8)
    hsv=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),1.2),cv2.COLOR_BGR2HSV);h_,s_,v_=[hsv[...,i].astype(int) for i in(0,1,2)];C=M.copy()
    if 'grass' in ink:C[(M>0)&(h_>28)&(h_<75)&(s_>70)]=3
    if 'water' in ink:C[(M>0)&(h_>88)&(h_<125)&(s_>90)]=4
    if 'lava' in ink:C[(M>0)&(h_<20)&(s_>190)&(v_>170)]=5
    for c,s,a in d['paint']:C[fill(d,o,sh,[(s,a)])&(M>0)]={'=':2,',':3,'~':4,'!':5,'v':6,'.':1}[c]
    cv2.imwrite(TR+k+'.png',C);os.makedirs(SHOW,exist_ok=True)
    v=im.copy();COL={2:(200,120,255),3:(80,220,80),4:(255,160,60),5:(0,90,255),6:(120,60,0)}
    for i,c in COL.items():v[C==i]=(v[C==i]*.45+np.array(c)*.55).astype(np.uint8)
    v=cv2.resize(v,None,fx=2,fy=2);cs,_=cv2.findContours(cv2.resize(M,None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);cv2.drawContours(v,cs,-1,(255,255,0),2)
    for r in d['rooms']:
        p=tuple(int(t) for t in (np.array(r['at'][:2])-o)*PX*2);cv2.putText(v,r['name'],(p[0]-4*len(r['name']),p[1]),0,.45,(0,0,0),3);cv2.putText(v,r['name'],(p[0]-4*len(r['name']),p[1]),0,.45,(255,255,255),1)
    p=tuple(int(t) for t in (np.array(d['camp'])-o)*PX*2);cv2.circle(v,p,9,(0,255,0),-1);cv2.imwrite(SHOW+k+'.png',v);return k+(' (drawn: %s)'%', '.join(MISS[k]) if MISS.get(k) else '')
def again(k):
    d=DUN[k];C=cv2.imread(TR+k+'.png',0);x0,y0,x1,y1=extent(d);o=np.array([x0,y0]);assert C.shape==(int((y1-y0)*PX),int((x1-x0)*PX)),k+': its rooms reach further than its trace'
    C[fill(d,o,C.shape,d['add'])&(C==0)]=1;C[fill(d,o,C.shape,d['hole'])]=0;cv2.imwrite(TR+k+'.png',C);return k
if __name__=='__main__':
    if '--again' in sys.argv:print(*map(again,[a for a in sys.argv[1:] if a[0]!='-']),sep='\n');sys.exit()
    from multiprocessing import Pool
    os.makedirs(TR,exist_ok=True);cv2.setNumThreads(1)
    with Pool(4) as p:print(*p.imap_unordered(trace,[a for a in sys.argv[1:]] or list(DUN)),sep='\n')
