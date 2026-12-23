from paths import W
import pickle,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
from zones import D,Z,KAL,SET,TABLES,rect
R={z:rect(z) for z in Z} if SET else pickle.load(open(W+'rect.pkl','rb'))
if not SET:R['deadwind']=(0,-100/2500,-833.333*100/2500,-100/1666.67,-9866.67*100/1666.67,9)
IW,IH=1002,668
def pct(z,x,y):
    _,kx,bx,ky,by,_n=R[z];return kx*y+bx,ky*x+by
def w_of(z):return -100/R[z][1],-100/R[z][3]
# which spawns belong to the zone: pfQuest says (zone id); others in the rectangle count only if nearest pf point belongs
def own(z):
    """pf points in the zone, in %"""
    zid=Z[z];return np.array([c[:2] for t in ('un','ob') for u in D[t].values() for c in u['c'] if c[2]==zid])
def patrols(z):
    mp=R[z][0];out=[];P=own(z)
    from scipy.spatial import cKDTree
    t=cKDTree(P)
    for g,e,m,x,y,zz,o in D['cr']:
        if m!=mp or g not in D['mv']:continue
        L=[pct(z,a,b) for a,b,c in D['mv'][g]]
        L=[p for p in L if -2<p[0]<102 and -2<p[1]<102]
        if not L:continue
        d,_=t.query(L);
        if np.median(d)<1.5:out.append((e,L))
    return out
def mask(z,rad=55):
    if SET:
        im=Image.new('L',(IW,IH));d=ImageDraw.Draw(im)
        for p in TABLES[z][1]:d.polygon([(x/100*IW,y/100*IH) for x,y in p],fill=1)
        return np.array(im)>0
    w,h=w_of(z);m=np.ones((IH,IW),bool)
    P=[tuple(p) for p in own(z)]
    for e,L in patrols(z):
        for a,b in zip(L,L[1:]):
            n=max(1,int(np.hypot((a[0]-b[0])*w,(a[1]-b[1])*h)/1000));P+= [(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n) for k in range(n+1)]
    for x,y in P:
        i=int(y/100*IH);j=int(x/100*IW)
        if 0<=i<IH and 0<=j<IW:m[i,j]=False
    ypp=w/IW
    d=nd.distance_transform_edt(m)*ypp
    k=d<=rad
    k=nd.binary_closing(np.pad(k,60),iterations=int(45/ypp)+1)[60:-60,60:-60]
    k=nd.binary_fill_holes(k) if False else k
    l,n=nd.label(k)
    if n>1:
        s=nd.sum(k,l,range(1,n+1));k=l==1+int(np.argmax(s))
    return k
def font(s):
    return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
def subs(z):
    zid=Z[z];return [(D['zn'].get(i,'?'),)+t[1:] for i,t in D['zs'].items() if t[0]==zid]
