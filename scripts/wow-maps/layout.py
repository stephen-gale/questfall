from paths import W,HERE
from base import *
import re
MAXD=172;OPEN=14500
def load():
    ROADS={};SET={};z=None
    for l in open(HERE+'roads.txt'):
        if l[0]=='#' or not l.strip():continue
        if l[0]!=' ':
            z,p=l.split();SET[z]=tuple(map(float,p.split(',')));ROADS[z]=[]
        else:ROADS[z].append([tuple(map(float,p.split(','))) for p in l.split()])
    PASS={z:[] for z in SET}
    for l in open(HERE+'passes.txt'):
        t=l.split()
        if len(t)<6:continue
        a,sa,pa,b,sb,pb=t;f=lambda s:tuple(map(float,s.split(',')))
        PASS[a].append((b,sa,f(pa)));PASS[b].append((a,sb,f(pb)))
    MK={};z=None
    for l in open(HERE+'marks.txt'):
        l=l.rstrip('\n')
        if l[0]=='@':
            z,name,sett,look=l[1:].split('|');MK[z]=dict(name=name,sett=sett,look=look,places=[]);continue
        n,m,p=l.split('|')
        if re.match(r'^[\d.]+,[\d.]+$',p):xy=tuple(map(float,p.split(',')))
        else:
            s=[t for t in subs(z) if t[0].strip()==p]
            if not s:print('NO SUB',z,p);continue
            xy=(s[0][3],s[0][4])
        MK[z]['places'].append((n,m,xy))
    return ROADS,SET,PASS,MK
ROADS,SET,PASS,MK=load()
def crop(z):
    """the playable bounding box in map %"""
    k=mask(z);ys,xs=np.nonzero(k)
    x0,x1=xs.min()/IW*100,xs.max()/IW*100;y0,y1=ys.min()/IH*100,ys.max()/IH*100
    P=[SET[z]]+[p for r in ROADS[z] for p in r]+[p[2] for p in MK[z]['places']]
    x0=max(0,min(x0,*[p[0]-1.5 for p in P]));x1=min(100,max(x1,*[p[0]+1.5 for p in P]));y0=max(0,min(y0,*[p[1]-1.5 for p in P]));y1=min(100,max(y1,*[p[1]+1.5 for p in P]))
    return x0,y0,x1,y1
CR={ 'feralas':(35,2,96,80),'dustwallow':(26.5,4,74,90),'darkshore':(28,1,66,98.5),'westfall':(26,5,74,88)}
def size(z):
    x0,y0,x1,y1=CR.get(z) or crop(z);w,h=w_of(z);cw,ch=(x1-x0)/100*w,(y1-y0)/100*h
    k=mask(z);f=k[int(y0/100*IH):int(y1/100*IH),int(x0/100*IW):int(x1/100*IW)].mean()
    a=(OPEN/f)**.5;asp=(cw/ch)**.5
    W,H=a*asp,a/asp
    m=max(W,H)
    if m>MAXD: # a long zone: the cap on its long side, the short one up to a quarter over its true shape
        g=min(m/MAXD,1.25)
        if W>H:W,H=MAXD,min(MAXD,H/m*MAXD*g)
        else:W,H=min(MAXD,W/m*MAXD*g),MAXD
    return (x0,y0,x1,y1),int(round(W/2))*2,int(round(H/2))*2,cw,ch
if __name__=='__main__':
    for z in Z:
        c,W,H,cw,ch=size(z);k=mask(z);x0,y0,x1,y1=c
        sub=k[int(y0/100*IH):int(y1/100*IH),int(x0/100*IW):int(x1/100*IW)]
        print(z,'%dx%d yd'%(cw,ch),'%dx%d cells'%(W,H),'m/yd %.2f'%(W*4/cw),'open %.0f%% = %d'%(sub.mean()*100,sub.mean()*W*H))
