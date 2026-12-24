from paths import W,HERE,SET,TAB
import paths
"""The dungeons, from our own plans of them (dungeons.txt, in % of the Atlas map) -> zones/<key>.json in the same shape as the outdoor ones."""
from build2 import *
from draw import *
SUB={'druidx':'nightelfdruid','dragonx':'drake'}
def loadd():
    out={};k=None;sh=(0,0);sc=(1,1)
    mv=lambda t:tuple(v*sc[i]+sh[i] if i<2 else v for i,v in enumerate(map(float,t.split(','))))
    for l in open(TAB+'dungeons.txt'):
        l=l.rstrip('\n')
        if not l or l[0]=='#':continue
        if l[0]=='@':
            k,n,s,look,style,img,src=l[1:].split('|');out[k]=dict(key=k,name=n,sett=s,look=look,style=style,img=img,src=src,rooms=[],cor=[],lava=[],water=[],floors=[(img,(0,0),(1,1))]);sh=(0,0);sc=(1,1);continue
        t=l.split(' ',2);D_=out[k]
        if t[0]=='f': # (another floor's map, moved on by so much, and drawn in to so much of its size across and down: its places, not its rooms' sizes)
            q=tuple(map(float,t[2].split(',')));sh=q[:2];sc=q[2:] or (1,1);D_['floors']=[f for f in D_['floors'] if f[0]!=t[1]]+[(t[1],sh,sc)];continue
        if t[0]=='wide':D_['wide']=float(t[1]);continue # (a raid too big for the usual size of map)
        if t[0]=='last':D_['last']=t[1];continue
        if t[0]=='camp':D_['camp']=mv(t[1])
        elif t[0]=='boss':D_['boss']=mv(t[1])
        elif t[0]=='b':D_.setdefault('bosses',[]).append((t[2],)+mv(t[1])) # (a raid's boss, in his own room)
        elif t[0]=='c':D_['cor'].append((float(t[1]),[mv(p) for p in t[2].split()]))
        elif t[0] in'lw':D_['lava' if t[0]=='l' else 'water'].append(mv(t[1]))
        else:
            p=t[2].split('|');D_['rooms'].append(dict(sh=t[0],at=mv(t[1]),mob=SUB.get(p[0],p[0]),name=p[1],mark=p[2] if len(p)>2 else '-',behind=p[3] if len(p)>3 else None)) # (`behind`: the raid boss its set piece stands behind)
    return out
MR=defaultdict(lambda:5,MR) # (a set piece not built yet)
DUN=loadd()
OPEND=6600
def geom(d):
    P=[(r['at'][0]+s*(r['at'][2]+1),r['at'][1]+q*(r['at'][3]+1)) for r in d['rooms'] for s in(-1,1) for q in(-1,1)]+[p for w,c in d['cor'] for p in c]+[d['camp']]
    x0,x1=min(p[0] for p in P),max(p[0] for p in P);y0,y1=min(p[1] for p in P),max(p[1] for p in P);return x0,y0,x1,y1
def rast(d,S,shapes=None):
    x0,y0,x1,y1=geom(d);M_=14
    W=int((x1-x0)*S)+2*M_;H=int((y1-y0)*S)+2*M_;W+=W%2;H+=H%2
    X=lambda x:(x-x0)*S+M_;Y=lambda y:(y-y0)*S+M_;Q=4
    im=Image.new('L',(W*Q,H*Q));dr=ImageDraw.Draw(im)
    def poly(r):
        cx,cy,a,b=r['at'][:4];an=math.radians(r['at'][4]) if len(r['at'])>4 else 0
        if r['sh']=='o':return [(X(cx+math.cos(t/24*math.pi)*a)*Q,Y(cy+math.sin(t/24*math.pi)*b)*Q) for t in range(48)]
        return [(X(cx+math.cos(an)*u*a-math.sin(an)*v*b)*Q,Y(cy+math.sin(an)*u*a+math.cos(an)*v*b)*Q) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))]
    for r in d['rooms']:dr.polygon(poly(r),fill=255)
    for w,c in d['cor']:
        L=[(X(p[0])*Q,Y(p[1])*Q) for p in c];wd=max(5,w*S*.92)*Q;dr.line(L,fill=255,width=int(wd))
        for p in L:dr.ellipse([p[0]-wd/2,p[1]-wd/2,p[0]+wd/2,p[1]+wd/2],fill=255)
    walk=np.array(im.resize((W,H),Image.BOX))>115
    def ell(L):
        im=Image.new('L',(W*Q,H*Q));dr=ImageDraw.Draw(im)
        for cx,cy,a,b in L:dr.ellipse([X(cx-a)*Q,Y(cy-b)*Q,X(cx+a)*Q,Y(cy+b)*Q],fill=255)
        return np.array(im.resize((W,H),Image.BOX))>120
    return walk,ell(d['lava']),ell(d['water']),X,Y,W,H,poly
def builddun(k):
    d=DUN[k];x0,y0,x1,y1=geom(d)
    lim=d.get('wide',172)-28;S=min(1.9,lim/(x1-x0),lim/(y1-y0))
    while True:
        walk,lava,water,X,Y,W,H,poly=rast(d,S);a=walk.sum()-lava.sum()
        if a<OPEND*1.15 or S<1:break
        S*=.97
    # ('organic' looks: ragged walls)
    seed=sum(map(ord,k))*13
    if not d['style'] or d['style'][0]=='~': # (~: built halls in a ragged ruin)
        n=noise(seed,W,H,5);D1=nd.distance_transform_edt(~walk);D2=nd.distance_transform_edt(walk);walk=(walk&~((D2<=1.3)&(n<.36)))|(~walk&(D1<=1.6)&(n>.6))
    road=np.zeros((H,W),bool)
    sx,sy=X(d['camp'][0]),Y(d['camp'][1]);sx=min(max(sx,13),W-13);sy=min(max(sy,12),H-12)
    yy,xx=np.mgrid[0:H,0:W];walk|=(abs(xx+.5-sx)<=10.5)&(abs(yy+.5-sy)<=8.5)
    marks=[]
    for r in d['rooms']:marks.append((r['name'],'-',X(r['at'][0]),Y(r['at'][1])))
    b=dict(W=W,H=H,walk=walk,lake=water,sea=np.zeros((H,W),bool),lava=lava,road=road,sx=sx,sy=sy,marks=[],look=d['look'],seed=seed,X=X,Y=Y)
    ok=walk&~lava
    ok[:2]=ok[-2:]=False;ok[:,:2]=ok[:,-2:]=False
    # marks: in the room, against its back (off its middle), not in lava
    M=[]
    dl=nd.distance_transform_edt(ok);dw=nd.distance_transform_edt(~(water|lava))
    boss=(X(d['boss'][0]),Y(d['boss'][1]))
    rm={}
    for i,r in enumerate(d['rooms']):
        im=Image.new('L',(W*4,H*4));ImageDraw.Draw(im).polygon(poly(r),fill=255);inr=(np.array(im.resize((W,H),Image.BOX))>120)&ok;rm[i]=inr
        cx,cy=X(r['at'][0]),Y(r['at'][1]);mk=r['mark'];R=MR.get(mk,0)/4
        if mk!='-':
            f=inr&(np.hypot(xx+.5-boss[0],yy+.5-boss[1])>R+4.5)&(np.hypot((xx+.5-sx)*.8,yy+.5-sy)>R+10)
            for m in M:
                if m[1]!='-':f&=np.hypot(xx+.5-m[2],yy+.5-m[3])>R+MR[m[1]]/4+2.5
            if not f.any():print(k,'no room for mark',mk,r['name']);r=dict(r,mark='-')
            else:
                sc=np.where(f,np.minimum(dl,R+1.5)*3+np.minimum(dw,R+1)*1.5-np.hypot(xx+.5-cx,yy+.5-cy)*.15,-99);i2=np.unravel_index(np.argmax(sc),sc.shape);cx,cy=i2[1]+.5,i2[0]+.5
        if r.get('behind'):bx,by=next(b[1:3] for b in d['bosses'] if b[0]==r['behind']);cx,cy=X(bx),Y(by)-5.5
        M.append((r['name'],r['mark'],cx,cy))
    keep=np.zeros((H,W),bool)
    for n,mk,x,y in M:
        if mk!='-':keep|=(np.hypot(xx+.5-x,yy+.5-y)<=MR[mk]/4+1)
    keep&=(xx>2)&(yy>2)&(xx<W-3)&(yy<H-3)
    ok|=keep;lava&=~keep;water=water&ok&~keep
    fl=flood(ok,(sx,sy))
    for _ in range(12):
        l,n=nd.label(ok&~fl);sz=nd.sum(ok&~fl,l,range(1,n+1)) if n else []
        if not n or max(sz)<30:break
        me=l==1+int(np.argmax(sz));d2,(iy,ix)=nd.distance_transform_edt(~fl,return_indices=True);q=np.where(me,d2,1e9);a,b_=np.unravel_index(np.argmin(q),q.shape);ty,tx=iy[a,b_],ix[a,b_];N=int(max(abs(ty-a),abs(tx-b_)))+2
        if d2[a,b_]>12:print(k,'long join',round(d2[a,b_]),[M[i][0] for i in rm if (rm[i]&me).any()][:3])
        for t in range(-2,N+3):
            y,x=int(round(a+(ty-a)*t/N)),int(round(b_+(tx-b_)*t/N));ok[max(2,y-2):min(H-2,y+3),max(2,x-2):min(W-2,x+3)]=True;lava[max(2,y-2):y+3,max(2,x-2):x+3]=False
        fl=flood(ok,(sx,sy))
    if (ok&~fl).sum()>30:print(k,'CUT OFF',int((ok&~fl).sum()),[M[i][0] for i in rm if not (rm[i]&fl).any()])
    ok=fl
    wd=walkd(np.where(ok,1.,1e9),(sx,sy));bx,by=boss
    c=ok&~water;di=np.where(c,np.hypot(xx+.5-bx,yy+.5-by),1e9)
    for n,mk,x,y in M:
        if mk!='-':di=np.where(np.hypot(xx+.5-x,yy+.5-y)<MR[mk]/4+2.5,1e8+di,di)
    i=np.unravel_index(np.argmin(di),di.shape);lair=(int(i[1]),int(i[0]))
    BS=[]
    for n,x,y in d.get('bosses',[]): # (each on the nearest open ground, off the set pieces and the others)
        q=np.where(c&(dl>=2),np.hypot(xx+.5-X(x),yy+.5-Y(y)),1e9)
        for _,mk,mx,my in M:
            if mk!='-':q=np.where(np.hypot(xx+.5-mx,yy+.5-my)<MR[mk]/4+2.5,1e8+q,q)
        for o_ in BS:q=np.where(np.hypot(xx+.5-o_[1],yy+.5-o_[2])<4,1e8+q,q)
        i=np.unravel_index(np.argmin(q),q.shape)
        if q[i]>4:print(k,'boss moved',n,round(q[i],1))
        BS.append((n,int(i[1]),int(i[0])))
    if 'last' in d: # (a raid)
        BS.append((d['last'],)+lair)
    PK=[];good=ok&~water&~keep&(np.hypot(xx+.5-lair[0],yy+.5-lair[1])>4)&~((abs(xx+.5-sx)<11)&(abs(yy+.5-sy)<9))
    for _,x,y in BS:good&=np.hypot(xx+.5-x,yy+.5-y)>4
    dd=np.array([np.nan_to_num(wd[int(min(max(m[3],0),H-1)),int(min(max(m[2],0),W-1))],posinf=0) for m in M]);order=dd.argsort().argsort()/max(1,len(dd)-1)
    for i,r in enumerate(d['rooms']):
        if r['mob']=='-':continue
        kinds=r['mob'].split('+') # (`a+b`: two bands share the room)
        assert all(m in NAMES for m in kinds),r['mob']
        g=rm[i]&good
        if r['mob']=='murloc':g=rm[i]&good
        c=np.argwhere(g)
        if len(c)<8:print(k,'no room for pocket',r['name']);continue
        mid=c.mean(0);s0=c[np.argmin(np.hypot(c[:,0]-mid[0],c[:,1]-mid[1]))];sp=[(int(s0[1]),int(s0[0]))]
        while len(sp)<5*len(kinds):
            q=np.min([np.hypot(c[:,1]-a,c[:,0]-b_) for a,b_ in sp],axis=0);j=int(np.argmax(np.where(nd.distance_transform_edt(g)[c[:,0],c[:,1]]>1,q,0)))
            if q[j]<3.5:break
            sp.append((int(c[j][1]),int(c[j][0])))
        for n,m in enumerate(kinds):h=sp[n::len(kinds)];PK.append(dict(mob=m,x=h[0][0],y=h[0][1],_wow=r['name'],homes=h,tier=min(3,int(order[i]*4))))
    CH=[];cg=ok&~water&(nd.distance_transform_edt(ok)>=1.2)&(nd.distance_transform_edt(ok)<=3)&good
    c=np.argwhere(cg);rs=np.random.RandomState(seed)
    if len(c):
        far=[c[np.argmax([wd[a,b_] for a,b_ in c])]]
        while len(far)<8:
            q=np.min([np.hypot(c[:,0]-f[0],c[:,1]-f[1]) for f in far],axis=0)
            if q.max()<13:break
            far.append(c[int(np.argmax(q))])
        CH=[(int(b_),int(a)) for a,b_ in far]
    g=np.full((H,W),'#');g[ok]='.';g[water]='~';g[lava&~ok]='l'
    o=dict(key=k,w=W,h=H,look=d['look'],hall=d['style'].lstrip('~'),dungeon=1,rows=[''.join(r_) for r_ in g],settle=[round(sx,1),round(sy,1)],marks=[dict(name=n,kind=mk,x=round(x,1),y=round(y,1)) for n,mk,x,y in M],exits=[],lair=lair,pockets=PK,chests=CH,open=int(ok.sum()),name=d['name'],sett=d['sett'],S=S,g0=[geom(d)[0],geom(d)[1]])
    if BS:o['bosses']=BS
    json.dump(o,open(OUTD+k+'.json','w'),default=float);return o
def floors(d,f):
    """Its floors' maps (W/dun/m_<map>.jpg, 150 across by 100 down) side by side as the plan has them, moved to start at 0,0."""
    x0,y0,x1,y1=geom(d);x0-=8;y0-=8;x1+=8;y1+=8;im=Image.new('RGB',(int((x1-x0)*f),int((y1-y0)*f)),(70,50,28))
    for n,(dx,dy),(fx,fy) in d['floors']:
        m=Image.open(W+'dun/m_%s.jpg'%n).convert('RGB').resize((int(150*f*fx),int(100*f*fy)),Image.LANCZOS);a=np.array(m.convert('L').resize((150,100)),float)
        im.paste(m,(int((dx-x0)*f),int((dy-y0)*f)))
    d['o']=(x0,y0);return im
def annd(k):
    d=DUN[k];o=builddun(k);s=2.6
    if paths.SET:im=floors(d,512*s/100)
    else:im=Image.open(W+'maps/dungeons/%s.png'%d['img']).convert('RGB').resize((int(512*s),int(512*s)),Image.LANCZOS)
    im=Image.blend(im,Image.new('RGB',im.size),.18);dr=ImageDraw.Draw(im,'RGBA')
    f=512*s/100;ox,oy=d.get('o',(0,0))
    for w,c in d['cor']:dr.line([((p[0]-ox)*f,(p[1]-oy)*f) for p in c],fill=ICOL['road']+(190,),width=3)
    px=lambda x:((x-14)/o['S']+o['g0'][0]-ox)*f;py=lambda y:((y-14)/o['S']+o['g0'][1]-oy)*f
    notes(im,o,px,py,1.25);im=strip(im,1.3);legend(im,o,1.3,'from '+d['src'])
    im.save(A1+'d_'+k+'.jpg',quality=88);redrawn(o,dun=bool(d['style'].lstrip('~'))).save(A2+'d_'+k+'.jpg',quality=85)
    print(k,o['w'],o['h'],'open',o['open'],'S %.2f'%o['S'],'pock',len(o['pockets']),'marks',sum(m['kind']!='-' for m in o['marks']),'chests',len(o['chests']))
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:p.map(annd,sys.argv[1:] or list(DUN))
