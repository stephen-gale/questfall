from paths import W,HERE
from build import *
import math,heapq
MR=json.load(open(W+'markr.json'));T=json.load(open(W+'types.json'))
NAMES=defaultdict(str,T['names'])
if SET:
    for k,v in FARK.UNTIL.items():NAMES[k]=NAMES.get(k) or k.title()
OPP={'n':'s','s':'n','e':'w','w':'e'}
# where a zone's guardian waits, if not the far end of it (squares; the nearest clear ground is taken): Hogger by his Hollow
LAIR={'elwynn':(24,108)}
WOODY={'plains','haunted','jungle','moonwood','felwood','forest'}
WATERK={'murloc','naga','makrura','crab','turtle','crocolisk','waterelemental','gorloc'}
LONERS={'threshadon','eagle','ram','frostwyrm','stag','zhevra','kodo','strider','bear','boar','wolf','vulture','owl','crab','turtle','crocolisk','tiger','raptor','panther','lioness','hyena','canyonwolf','gorilla','thunderlizard','frostsaber','spiderlurker','snake','basilisk','bat','plaguehound','plaguebear','windserpent','scorpid','velociraptor','pterrordax','hippogryph','chimaera','ooze','sailback','fencreeper','worg','mammoth','rhino','shoveltusk','jormungar','sapphirewasp','magnataur','protodrake'}
def flood(ok,s):
    l,n=nd.label(ok);v=l[int(s[1]),int(s[0])];return l==v if v else np.zeros_like(ok)
def walkd(cost,s):
    H,W=cost.shape;D_=np.full((H,W),np.inf);q=[(0,int(s[1]),int(s[0]))];D_[q[0][1],q[0][2]]=0
    while q:
        d,y,x=heapq.heappop(q)
        if d>D_[y,x]:continue
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            Y,X=y+a,x+b
            if 0<=Y<H and 0<=X<W and cost[Y,X]<9e8 and d+cost[Y,X]<D_[Y,X]:D_[Y,X]=d+cost[Y,X];heapq.heappush(q,(D_[Y,X],Y,X))
    return D_
def finish(z,b,hs,ch,exits,npock=None,indoor=False,settR=9):
    W,H,walk,lake,sea,lava,road,sx,sy,marks,look,seed=[b[k] for k in('W','H','walk','lake','sea','lava','road','sx','sy','marks','look','seed')]
    yy,xx=np.mgrid[0:H,0:W];disc=lambda x,y,r:(xx+.5-x)**2+(yy+.5-y)**2<=r*r
    if not indoor:
        while walk.sum()<11500:walk=nd.binary_dilation(walk)
    dead=sea|lava
    dr=nd.distance_transform_edt(~road)
    keep=np.zeros((H,W),bool)
    rect=(abs(xx+.5-sx)<9)&(abs(yy+.5-sy)<8)
    M=[]
    for n,k,x,y in marks:
        r=(MR.get(k,0)/4+1.5) if k!='-' else 2
        x=min(max(x,r+2),W-r-3);y=min(max(y,r+2),H-r-3)
        # clear of the settlement and of the marks before it
        for _ in range(60):
            mv=False
            dx,dy=x-sx,y-sy
            if k!='-' and abs(dx)<10+r and abs(dy)<9+r:
                if 10+r-abs(dx)<9+r-abs(dy):x+=1 if dx>=0 else -1
                else:y+=1 if dy>=0 else -1
                mv=True
            for m in M:
                if k=='-' or m[1]=='-':continue
                d=math.hypot(x-m[2],y-m[3]);R=r+MR[m[1]]/4+3
                if d<R:x+=(x-m[2])/(d or 1);y+=(y-m[3])/(d or 1)+(.1 if d==0 else 0);mv=True
            x=min(max(x,r+2),W-r-3);y=min(max(y,r+2),H-r-3)
            if not mv:break
        else:print(z,'mark crowded',n)
        M.append((n,k,x,y))
        if k!='-':keep|=disc(x,y,r+.5)
    keep|=rect
    walk=walk|keep;dead&=~keep&~(dr<=2)
    # passes: a corridor from the pass out to the edge
    EX=[]
    corr=np.zeros((H,W),bool)
    for to,side,px,py in exits:
        gx=int(min(max(px,4),W-5));gy=int(min(max(py,4),H-5))
        # (apart from another pass on the same side)
        if side in 'ns':
            for e in EX:
                if e['side']==side and abs(e['at']-gx)<14:gx=e['at']+(14 if gx>=e['at'] else -14)
            y0,y1=(0,gy+2) if side=='n' else (gy-1,H);corr[max(0,y0):y1,gx-1:gx+2]=True;EX.append(dict(to=to,side=side,at=gx))
        else:
            for e in EX:
                if e['side']==side and abs(e['at']-gy)<14:gy=e['at']+(14 if gy>=e['at'] else -14)
            x0,x1=(0,gx+2) if side=='w' else (gx-1,W);corr[gy-1:gy+2,max(0,x0):x1]=True;EX.append(dict(to=to,side=side,at=gy))
    fat=nd.binary_dilation(corr,iterations=1)
    walk|=fat;dead&=~fat
    # clumps: thickets in the wooded zones, outcrops in the bare
    woods=np.zeros((H,W),bool)
    free=(dr>3.5)&~nd.binary_dilation(keep,iterations=2)&~nd.binary_dilation(fat,iterations=2)&~lake
    n1=noise(seed+1,W,H,9)*.7+noise(seed+2,W,H,4)*.3
    if not indoor:
        v=n1[walk&~dead];
        if look in WOODY:woods=free&walk&~dead&(n1>np.quantile(v,.74))
        else:
            rk=free&walk&~dead&(n1>np.quantile(v,.93));walk&=~rk
    rim=np.ones((H,W),bool);rim[1:-1,1:-1]=False
    rim2=np.ones((H,W),bool);rim2[2:-2,2:-2]=False
    walk&=~(rim2&~fat)
    ok=walk&~dead
    # tidy
    n8=nd.convolve((~ok).astype(int),np.ones((3,3),int),mode='constant',cval=1)
    ok=np.where(ok,n8<7,n8<=2)&~dead|(fat|keep|road)&~(rim2&~fat)
    # join what the settlement can't reach by the roads' own ends
    r=flood(ok,(sx,sy))
    for n,k,x,y in M:
        if not r[int(y),int(x)]:
            d,(iy,ix)=nd.distance_transform_edt(~r,return_indices=True);ty,tx=iy[int(y),int(x)],ix[int(y),int(x)]
            N=int(max(abs(tx-x),abs(ty-y)))+1
            for t in range(N+1):
                qx,qy=int(x+(tx-x)*t/N),int(y+(ty-y)*t/N);ok[max(2,qy-1):qy+2,max(2,qx-1):qx+2]=True;dead[max(2,qy-1):qy+2,max(2,qx-1):qx+2]=False
            r=flood(ok,(sx,sy))
    for e in EX:
        p={'n':(e['at'],1),'s':(e['at'],H-2),'w':(1,e['at']),'e':(W-2,e['at'])}[e['side']]
        if not r[p[1],p[0]]:
            d,(iy,ix)=nd.distance_transform_edt(~r,return_indices=True);ty,tx=iy[p[1],p[0]],ix[p[1],p[0]]
            q0={'n':(e['at'],3),'s':(e['at'],H-4),'w':(3,e['at']),'e':(W-4,e['at'])}[e['side']]
            N=int(max(abs(tx-q0[0]),abs(ty-q0[1])))+1
            for t in range(N+1):
                qx,qy=int(q0[0]+(tx-q0[0])*t/N),int(q0[1]+(ty-q0[1])*t/N);ok[max(2,qy-1):qy+2,max(2,qx-1):qx+2]=True;dead[max(2,qy-1):qy+2,max(2,qx-1):qx+2]=False
            r=flood(ok,(sx,sy))
            if not r[p[1],p[0]]:print(z,'EXIT CUT OFF',e)
    ok=r;woods&=ok;water=lake&ok&~keep;road=road&ok
    # how far from the settlement
    cost=np.where(ok,1.0,1e9);wd=walkd(cost,(sx,sy))
    dro=nd.distance_transform_edt(~road);rockd=nd.distance_transform_edt(ok&~water)
    # the lair: far off, room round it
    c=ok&(rockd>=(4 if not indoor else 3.2))&(dro>5 if not indoor else ok)
    for n,k,x,y in M:
        if k!='-':c&=~disc(x,y,MR[k]/4+7)
    for e in EX:
        p={'n':(e['at'],0),'s':(e['at'],H),'w':(0,e['at']),'e':(W,e['at'])}[e['side']];c&=~disc(p[0],p[1],20)
    c&=~disc(sx,sy,30 if not indoor else 14)
    c[:7]=c[-7:]=False;c[:,:7]=c[:,-7:]=False
    s=np.where(c,wd,-1)
    if b.get('lair'):
        lx,ly=b['lair'];s=np.where(c,1e4-np.hypot(xx+.5-lx,yy+.5-ly),-1)
    if s.max()<0:print(z,'NO LAIR');lair=(int(M[-1][2]),int(M[-1][3])+8)
    else:i=np.unravel_index(np.argmax(s),s.shape);lair=(int(i[1]),int(i[0]))
    # pockets
    P=[h for h in hs if 0<=h[0]<W and 0<=h[1]<H]
    good=ok&(dro>1.8)&~water;goodw=ok&(dro>1.8)
    for n,k,x,y in M:
        if k!='-':good&=~disc(x,y,MR[k]/4+.6);goodw&=~disc(x,y,MR[k]/4+.6)
    nog=disc(sx,sy,17 if not indoor else 9)|disc(lair[0]+.5,lair[1]+.5,7)
    for e in EX:
        p={'n':(e['at'],0),'s':(e['at'],H),'w':(0,e['at']),'e':(W,e['at'])}[e['side']];nog|=disc(p[0],p[1],10)
    good&=~nog;goodw&=~nog
    shore=ok&(nd.distance_transform_edt(~(water|(sea&dead)))<=3)&goodw
    lv=np.array([h[4] for h in P]);pct_=lambda l:(lv<l).mean()+(lv==l).mean()/2
    by=defaultdict(list)
    for h in P:by[h[2]].append(h)
    A=ok.sum();N=npock or int(round(min(26,max(17,A/560))));gap=13 if not indoor else 9
    D8={}
    for k,L in by.items():
        g=np.zeros((H,W));
        for h in L:g[int(h[1]),int(h[0])]+=1
        D8[k]=nd.gaussian_filter(np.minimum(g,3),4.5)
    icon=getattr(FARK,'ICON',{}).get(z,()) if SET else ()   # (the kinds a zone is known for, placed ahead of its crowds)
    PK=[];used=Counter();blocked=np.zeros((H,W),bool)
    room=nd.uniform_filter(good.astype(float),13)*169
    while len(PK)<N:
        best=(0,)
        for k,g in D8.items():
            if len(by[k])<4 or used[k]>=(3 if not indoor else 5):continue
            w=(shore if k in('murloc',) else goodw if k in WATERK else good)
            f=np.where(w&~blocked&(room>45 if k!='murloc' else ok),np.sqrt(g+1e-9),0)
            v=f.max()/(1+used[k]*1.1)*(1 if k not in LONERS else .8)*(2.5 if k in icon else 1)
            if v>best[0]:i=np.unravel_index(np.argmax(f),f.shape);best=(v,k,i[1],i[0])
        if best[0]<=.02:
            if gap>10:gap-=1;blocked[:]=False;[blocked.__ior__(disc(p['x'],p['y'],gap)) for p in PK];continue
            break
        _,k,x,y=best;used[k]+=1;blocked|=disc(x+.5,y+.5,gap);PK.append(dict(mob=k,x=int(x),y=int(y)))
    # lone wildlife on the quiet ground between
    lone=[];bl=np.zeros((H,W),bool)
    for p in PK:bl|=disc(p['x'],p['y'],12)
    if not indoor:
        for _ in range(max(6,int(A/1500))):
            best=(0,)
            for k,g in D8.items():
                if k not in LONERS or len(by[k])<3:continue
                w=goodw if k in WATERK else good
                f=np.where(w&~bl&(room>45),g,0);v=f.max()/(1+used[k]*.4)
                if v>best[0]:i=np.unravel_index(np.argmax(f),f.shape);best=(v,k,i[1],i[0])
            if best[0]<=1e-5:break
            _,k,x,y=best;used[k]+=.6;bl|=disc(x,y,13);lone.append(dict(mob=k,x=int(x),y=int(y),lone=1))
    mx=np.nanmax(np.where(np.isfinite(wd),wd,np.nan))
    for p in PK+lone:
        near=[h for h in by[p['mob']] if math.hypot(h[0]-p['x'],h[1]-p['y'])<11] or [min(by[p['mob']],key=lambda h:math.hypot(h[0]-p['x'],h[1]-p['y']))]
        L=float(np.median([h[4] for h in near]));t=.6*pct_(L)+.4*(np.nan_to_num(wd[p['y'],p['x']],posinf=mx)/mx)
        p['_t']=t;p['_wow']=Counter(h[3] for h in near).most_common(1)[0][0]
        w=shore if p['mob']=='murloc' else goodw if p['mob'] in WATERK else good
        spots=[(p['x'],p['y'])]
        for h in sorted(near,key=lambda h:-min(math.hypot(h[0]-a,h[1]-c_) for a,c_ in spots)):
            a,c_=int(h[0]),int(h[1])
            if len(spots)<4 and w[c_,a] and min(math.hypot(a-q,c_-e) for q,e in spots)>=4 and math.hypot(a-p['x'],c_-p['y'])<9 :spots.append((a,c_))
        # (open ground beside it where WoW's own spots are too few)
        cand=np.argwhere(w&disc(p['x']+.5,p['y']+.5,8))
        while len(spots)<4 and len(cand):
            dd=np.min([np.hypot(cand[:,1]-q,cand[:,0]-e) for q,e in spots],axis=0);i=int(np.argmax(dd))
            if dd[i]<3.5:break
            spots.append((int(cand[i][1]),int(cand[i][0])))
        p['homes']=spots
    ts=sorted(p['_t'] for p in PK)
    for p in PK+lone:q=sum(t<p['_t'] for t in ts)/max(1,len(ts));p['tier']=min(3,int(q*4))
    # chests
    CH=[];cb=good&(dro>3)&(~woods)
    C=[(int(x),int(y)) for x,y,_ in ch if 0<=x<W and 0<=y<H and cb[int(y),int(x)]]
    cand=C+[(p['x'],p['y']) for p in PK if cb[p['y'],p['x']]]
    wow=set(C)
    while cand and len(CH)<(10 if not indoor else 6):
        q=max(cand,key=lambda c:(min([math.hypot(c[0]-a,c[1]-d) for a,d in CH] or [99]))*(1.6 if c in wow else 1))
        if CH and min(math.hypot(q[0]-a,q[1]-d) for a,d in CH)<12:break
        CH.append(q);cand.remove(q)
    g=np.full((H,W),'#');g[ok]='.';g[woods]='w';g[water]='~';g[road]='=';g[road&water]='%';g[dead&~ok&sea]='v';g[dead&~ok&lava]='l'
    # (the sea runs on to the edge where it meets it)
    out=dict(key=z,w=W,h=H,look=look,rows=[''.join(r_) for r_ in g],settle=[round(sx,1),round(sy,1)],marks=[dict(name=n,kind=k,x=round(x,1),y=round(y,1)) for n,k,x,y in M],exits=EX,lair=lair,pockets=[{k:v for k,v in p.items() if k!='_t'} for p in PK+lone],chests=CH,open=int(ok.sum()))
    return out
def zone_(z):
    b=build(z);X,Y=b['X'],b['Y']
    if z in LAIR:b['lair']=LAIR[z]
    if SET and z in FARK.LAIR:b['lair']=(X(FARK.LAIR[z][0]),Y(FARK.LAIR[z][1]))
    hs=[(X(h[0]),Y(h[1]))+h[2:] for h in hostiles(z)];ch=[(X(c[0]),Y(c[1]),c[2]) for c in chests(z)]
    ex=[(t,s,X(p[0]),Y(p[1])) for t,s,p in PASS[z]]
    if z=='elwynn':ex.append(('town','w',X(32.5),Y(49)))
    o=finish(z,b,hs,ch,ex);o['crop']=[b['x0'],b['y0'],b['x1'],b['y1']];o['name']=MK[z]['name'];o['sett']=MK[z]['sett']
    json.dump(o,open(OUTD+z+'.json','w'),default=float);return o
if __name__=='__main__':
    from multiprocessing import Pool
    L=sys.argv[1:] or list(Z)
    with Pool(4) as p:
        for o in p.imap(zone_,L):
            pk=[p for p in o['pockets'] if 'lone' not in p]
            print(o['key'],o['w'],o['h'],'open',o['open'],'road',sum(r.count('=')+r.count('%') for r in o['rows']),'water',sum(r.count('~') for r in o['rows']),'pock',len(pk),'lone',len(o['pockets'])-len(pk),'chests',len(o['chests']),'lair',o['lair'],dict(Counter(p['mob'] for p in pk)))
