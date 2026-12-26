from paths import W,TAB,SET
"""Each zone's grid, marks, mob pockets, chests, out of WoW's own map and spawns -> /tmp/wk/zones/<key>.json"""
import json,sys,os
from collections import Counter,defaultdict
from layout import *
from kinds import kind,EXTRA
if SET:
    sys.path.insert(0,TAB)
    import importlib.util as iu
    _s=iu.spec_from_file_location('far',TAB+'kinds.py');FARK=iu.module_from_spec(_s);_s.loader.exec_module(FARK)
    EXTRA=FARK.EXTRA;kind=lambda n,c,z:FARK.kind(n,c)
OUTD=W+'zones/';os.makedirs(OUTD,exist_ok=True)
WAT={};z_=None
for l in open(TAB+'water.txt'):
    if l[0]!=' ':z_=l.strip();WAT[z_]=[]
    else:
        t=l.split();k=t[0]
        if k in('river','lavariver','landway','scar'):WAT[z_].append((k,float(t[1]),[tuple(map(float,p.split(','))) for p in t[2:]]))
        elif k in('sea','lakepoly','coast','country'):WAT[z_].append((k,0,[tuple(map(float,p.split(','))) for p in t[1:]]))
        else:WAT[z_].append((k,0,[tuple(map(float,p.split(','))) for p in t[1:]]))
def noise(seed,W,H,g):
    r=np.random.RandomState(seed);a=r.rand(H//g+3,W//g+3)
    return nd.zoom(a,g,order=3)[:H,:W]
LIFE={'stag','kodo','strider'}
def hostiles(z):
    out=[]
    for e,u in D['un'].items():
        c=D['ct'].get(e)
        if not c or c['type'] in(8,) or c['npc'] or u['fac']:continue
        k=kind(c['name'],c,z)
        if not k:continue
        for p in u['c']:
            if p[2]==Z[z]:out.append((p[0],p[1],k,c['name'],c['hi'],c['rank']))
    for k,x,y in EXTRA.get(z,[]):
        for d in range(6):out.append((x+(d%3-1)*1.2,y+(d//3)*1.5,k,'(ours)',55,0))
    return out
def chests(z):
    out=[]
    for o,u in D['ob'].items():
        n=D['obn'].get(o,'')
        if not re.search(r'\b(chest|footlocker|lockbox|strongbox|coffer|crate)\b',n.lower()) or re.search('trap|food|water barrel',n.lower()):continue
        if D['gt'].get(o,(0,))[0]!=3:continue
        for p in u['c']:
            if p[2]==Z[z]:out.append((p[0],p[1],n))
    return out
def build(z):
    (x0,y0,x1,y1),W,H,cw,ch=size(z)
    X=lambda x:(x-x0)/(x1-x0)*(W-4)+2;Y=lambda y:(y-y0)/(y1-y0)*(H-4)+2
    def raster(shapes):
        S=4;im=Image.new('L',(W*S,H*S));d=ImageDraw.Draw(im)
        for k,w,P in shapes:
            q=[(X(p[0])*S,Y(p[1])*S) for p in P]
            if w:
                r=w/2/(x1-x0)*W*S;r=max(r,S*1.2)
                d.line(q,fill=255,width=int(2*r))
                for a in q:d.ellipse([a[0]-r,a[1]-r,a[0]+r,a[1]+r],fill=255)
            elif len(P)==2:
                rx=P[1][0]/(x1-x0)*W*S;ry=P[1][1]/(y1-y0)*H*S;d.ellipse([q[0][0]-rx,q[0][1]-ry,q[0][0]+rx,q[0][1]+ry],fill=255)
            else:d.polygon(q,fill=255)
        return np.array(im.resize((W,H),Image.BOX))>110
    sh=WAT.get(z,[]);pick=lambda *n:raster([s for s in sh if s[0] in n])
    m=mask(z)
    gx=np.clip(((np.arange(W)-2)/(W-4)*(x1-x0)+x0)/100*IW,0,IW-1).astype(int);gy=np.clip(((np.arange(H)-2)/(H-4)*(y1-y0)+y0)/100*IH,0,IH-1).astype(int)
    walk=m[np.ix_(gy,gx)]
    land=pick('land','landway');coast=pick('coast');sea=(pick('sea')|(~coast if coast.any() else False))&~land;lake=pick('lake','lakepoly','river')&~land;lava=pick('lava','lavariver');rock=pick('rock')
    alt=pick('scar','country') # (ground of the zone's second country: the Dead Scar)
    walk|=land|pick('landway')
    # roads as WoW drew them
    R=ROADS[z];road=raster([('r',0.01,r) for r in R])
    dr=nd.distance_transform_edt(~road)
    walk|=dr<=3.2
    yy,xx=np.mgrid[0:H,0:W]
    disc=lambda x,y,r:(xx+.5-x)**2+(yy+.5-y)**2<=r*r
    sx,sy=X(SETT[z][0]),Y(SETT[z][1])
    marks=[(n,k,X(p[0]),Y(p[1])) for n,k,p in MK[z]['places']]
    # a wavy rim, rock let into the open country
    seed=abs(hash(z))%1000 if 0 else sum(map(ord,z))*7
    n1=noise(seed,W,H,6)
    look=MK[z]['look']
    walk&=~(rock&(dr>2))
    d_in=nd.distance_transform_edt(walk)
    walk&=~((d_in<=1.2)&(n1<0.45)&(dr>3))
    return locals()
if __name__=='__main__':
    pass
