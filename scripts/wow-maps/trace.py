"""Each dungeon's and raid's floor as its own WoW map draws it, traced -> traces/<key>.png (a pixel's value: 0 rock, 1 floor, 2 paved, 3 soft
ground, 4 shallows, 5 lava), which dun.py lays out in place of dungeons.txt's plain rectangles and ellipses (those then only say
which room is which). In dungeons.txt, under a dungeon:
    - <r|o> x,y,a,b[,turn]    not floor, though the map shows it (a roof, a picture's label)
    + <r|o> x,y,a,b[,turn]    floor the tracing missed
    + <breadth> x,y x,y ...  floor along a way; + p x,y x,y ... a patch by its corners (- too)
    = / , / ~ / ! <r|o> ...   paved, soft ground (grass or earth inside built halls), shallows, lava, where it's floor
    | x,y x,y ...             a wall along those points, through what the tracing ran together
    ink <word ...>            how to read this map (`lava`: its orange is lava; `water`: its blue is shallows; `grass`: its green is soft;
                              `keep`: the small holes are pillars, not labels; `wide <n>`: look so far (%) round the rooms; `plain`: no tracing, only `+`; `pale <n>`: floor is what's lighter than n and its rocks aren't)
    python3 trace.py [zone ...]   (WOW_SET as everywhere; the maps in $WOW_MAPS/maps/dungeons and $WOW_MAPS/dun; look at $WOW_MAPS/traced/)"""
import os,sys
import numpy as np,cv2
from paths import W,HERE
from dunplan import DUN,F as PX,shape,extent,TR
SHOW=W+'traced/'
def source(d):
    """The map (BGR) at PX pixels a unit, and where its corner lies."""
    x0,y0,x1,y1=extent(d);w,h=int((x1-x0)*PX),int((y1-y0)*PX);out=np.zeros((h,w,3),np.uint8);on=np.zeros((h,w),bool)
    for n,(dx,dy),(fx,fy) in d['floors']:
        old=os.path.exists(W+'maps/dungeons/%s.png'%n);m=cv2.imread(W+('maps/dungeons/%s.png' if old else 'dun/m_%s.jpg')%n)
        m=cv2.resize(m,(int((100 if old else 150)*fx*PX),int(100*fy*PX)),interpolation=cv2.INTER_AREA)
        a,b=int((dx-x0)*PX),int((dy-y0)*PX);sx,sy=max(0,-a),max(0,-b);m=m[sy:h-b if b+m.shape[0]>h else None,sx:w-a if a+m.shape[1]>w else None];a,b=max(a,0),max(b,0)
        out[b:b+m.shape[0],a:a+m.shape[1]]=m;on[b:b+m.shape[0],a:a+m.shape[1]]=True
    return out,on,x0,y0
def fill(d,o,sh,shapes,grow=0,cor=0):
    m=np.zeros(sh,np.uint8)
    for s,a in shapes:cv2.fillPoly(m,[np.round((np.array(shape(s,a,grow))-o)*PX).astype(np.int32)],1)
    if cor:
        for w,c in d['cor']:cv2.polylines(m,[np.round((np.array(c)-o)*PX).astype(np.int32)],False,1,max(2,int((w*cor+grow*2)*PX)))
    return m>0
def trace(k):
    cv2.setRNGSeed(7) # (the same every time)
    d=DUN[k];im,on,x0,y0=source(d);o=np.array([x0,y0]);sh=im.shape[:2];ink=d['ink'];rooms=[(r['sh'],r['at']) for r in d['rooms']]
    if 'plain' in ink:M=np.zeros(sh,np.uint8)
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
    if 'pale' in ink: # (sand among brown rocks)
        q=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(n*PX)|1,int(n*PX)|1));M=((cv2.GaussianBlur(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(0,0),1.2)>float(ink[ink.index('pale')+1]))&on).astype(np.uint8);M=cv2.morphologyEx(cv2.morphologyEx(M,cv2.MORPH_CLOSE,q(1.2)),cv2.MORPH_OPEN,q(1.2))
    M[fill(d,o,sh,d['add'])]=1;M[fill(d,o,sh,d['cut'])]=0
    n,l,st,_=cv2.connectedComponentsWithStats(M);keep=np.unique(l[fill(d,o,sh,rooms,-1)]);M=np.isin(l,keep[keep>0]).astype(np.uint8)
    hsv=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),1.2),cv2.COLOR_BGR2HSV);h_,s_,v_=[hsv[...,i].astype(int) for i in(0,1,2)];C=M.copy()
    if 'grass' in ink:C[(M>0)&(h_>28)&(h_<75)&(s_>70)]=3
    if 'water' in ink:C[(M>0)&(h_>88)&(h_<125)&(s_>90)]=4
    if 'lava' in ink:C[(M>0)&(h_<20)&(s_>190)&(v_>170)]=5
    for c,s,a in d['paint']:C[fill(d,o,sh,[(s,a)])&(M>0)]={'=':2,',':3,'~':4,'!':5}[c]
    cv2.imwrite(TR+k+'.png',C);os.makedirs(SHOW,exist_ok=True)
    v=im.copy();COL={2:(200,120,255),3:(80,220,80),4:(255,160,60),5:(0,90,255)}
    for i,c in COL.items():v[C==i]=(v[C==i]*.45+np.array(c)*.55).astype(np.uint8)
    v=cv2.resize(v,None,fx=2,fy=2);cs,_=cv2.findContours(cv2.resize(M,None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);cv2.drawContours(v,cs,-1,(255,255,0),2)
    for r in d['rooms']:
        p=tuple(int(t) for t in (np.array(r['at'][:2])-o)*PX*2);cv2.putText(v,r['name'],(p[0]-4*len(r['name']),p[1]),0,.45,(0,0,0),3);cv2.putText(v,r['name'],(p[0]-4*len(r['name']),p[1]),0,.45,(255,255,255),1)
    p=tuple(int(t) for t in (np.array(d['camp'])-o)*PX*2);cv2.circle(v,p,9,(0,255,0),-1);cv2.imwrite(SHOW+k+'.png',v);return k
if __name__=='__main__':
    from multiprocessing import Pool
    os.makedirs(TR,exist_ok=True);cv2.setNumThreads(1)
    with Pool(4) as p:print(*p.imap_unordered(trace,[a for a in sys.argv[1:]] or list(DUN)))
