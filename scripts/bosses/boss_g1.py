from mould import *
# ---- a boss-maker's bits, shared by boss_g*.py: bases, gems, chains, skulls, hands of bone, trims and curls
import warnings;warnings.filterwarnings('ignore',message='Gimbal')
def E(M):y,p,r=Rot.from_matrix(np.asarray(M)).as_euler('YXZ',degrees=True);return(p,y,r)
def base(y,z=None):
    """a turn (degrees, for `rot`) that lays +Y along `y`, and +Z as near `z` as it goes"""
    y=nrm(V(*y));z=V(0,0,1) if z is None else V(*z);z=z-y*(z@y)
    if np.linalg.norm(z)<1e-3:z=V(1,0,0)-y*y[0]
    z=nrm(z);return E(np.stack([np.cross(y,z),y,z],1))
def pose(m,ways,clips=('Idle','UAL_Idle','Running','Hit','UAL_Hit','Walk'),more=()):
    """where limbs point as it stands: {joint: way} or (way, where its palm (rest -Y) faces); a `*` pair mirrored. Worked out through each clip's own middle, so what the clip does goes on over it"""
    G=m.G;N=G.g['nodes'];order=list(m.at);nb=len(order);A={a['name']:a for a in G.g['animations']};W={}
    for n,w in ways.items():
        w=w if np.ndim(w[0]) else (w,None)
        for nn,k in(((n[:-1]+'l',1),(n[:-1]+'r',-1)) if n[-1]=='*' else((n,1),)):W[m.b(nn)]=(nrm(V(*w[0])*(k,1,1)),None if w[1] is None else nrm(V(*w[1])*(k,1,1)))
    for cn in[c for c in A if c.startswith(tuple(clips)+tuple(more))]:
        q={i:np.array(N[order[i]].get('rotation',[0,0,0,1]),float) for i in range(nb)}
        for c in A[cn]['channels']:
            if c['target']['path']=='rotation' and c['target']['node'] in m.at:
                o=G.acc(A[cn]['samplers'][c['sampler']]['output']).astype(float);o=o*np.sign(o@o[0]+1e-9)[:,None];q[m.at[c['target']['node']]]=nrm(o.mean(0))
        L=[Rot.from_quat(q[i]).as_matrix() for i in range(nb)];R0=[M[:3,:3]/np.linalg.norm(M[:3,:3],axis=0) for M in m.rest];w=[None]*nb
        for i in range(nb):
            p=m.bones[i][2];Wp=w[p] if p>=0 else np.eye(3);w[i]=Wp@L[i]
            for b,R,cl in m.holds:
                if b==i and(cl is None or cn in cl):w[i]=Wp@(R0[p].T@R@R0[p] if p>=0 else R)@Wp.T@w[i]
            if i in W:
                d,pal=W[i];c=m._child(i);x=nrm(m.bones[c][1]-m.bones[i][1]) if c is not None and c<nb else V(np.sign(m.bones[i][1][0]),0,0)
                if m.bones[i][0].lower().startswith(('hand','upperarm','lowerarm','wrist')):x=V(np.sign(m.bones[i][1][0]),0,0)
                up=not m.bones[i][0].lower().startswith(('hand','upperarm','lowerarm','wrist','upperleg','lowerleg','foot'))
                if up:x=V(0,1,0)
                now=w[i]@R0[i].T  # (how far it has turned from its rest)
                if pal is None:D=turn(now@x,d)
                else:
                    B=lambda a,b:np.stack([a,nrm(b-a*(b@a)),np.cross(a,nrm(b-a*(b@a)))],1);D=B(d,pal)@B(now@x,now@(V(0,0,1) if up else V(0,-1,0))).T
                R=(R0[p] if p>=0 else np.eye(3))@Wp.T@D@Wp@(R0[p].T if p>=0 else np.eye(3));m.holds.append((i,R,(cn,)));w[i]=D@w[i]
def slab(m,part,p,c,size,rot=(0,0,0),taper=(1,1),both=False,lean=(0,0)):
    """a plain block, sharp-edged: a quarter of a `box`'s cost"""
    def make():
        X=V(*size);M=eul(rot);v=[];uv=[];f=[]
        for ax in range(3):
            for sg in(1,-1):
                o=[i for i in range(3) if i!=ax];o=o if ax!=0 else o[::-1];q=[]
                for i,j in((-1,-1),(1,-1),(1,1),(-1,1)):w=np.zeros(3);w[ax]=sg;w[o[0]]=i;w[o[1]]=j;q.append(w)
                q=np.array(q);t=(q[:,1]+1)/2;P=q*X;P[:,0]=P[:,0]*(1+(taper[0]-1)*t)+lean[0]*t;P[:,2]=P[:,2]*(1+(taper[1]-1)*t)+lean[1]*t;k=len(v);n=np.cross(P[1]-P[0],P[2]-P[0]);v+=list(P);uv+=[(0,0),(1,0),(1,1),(0,1)];f+=[(k,k+1,k+2),(k,k+2,k+3)] if n[ax]*sg>0 else[(k,k+2,k+1),(k,k+3,k+2)]
        v=np.array(v)@M.T+V(*c);f=np.array(f);return petkit._face(v,petkit._flatn(v,f),f,np.array(uv,float),None,1.,None)
    m._hard(part,p,both,make)
def turn(a,b):
    v=np.cross(a,b);c=a@b
    return Rot.from_rotvec(nrm(v)*np.arctan2(np.linalg.norm(v),c)).as_matrix() if np.linalg.norm(v)>1e-6 else np.eye(3)
def gem(m,b,at,n,s,up=(0,1,0),long=1.3,p='gem',q='gold',both=False,deep=.5,frame=1.45):
    """a cut stone, diamond-shaped, lying on a surface that faces `n`, in its setting"""
    r=base(n,up);sq=(1,long)
    if q:m.lathe(b,q,[(s*frame,-s*.25),(s*frame,s*.1),(s*1.05,s*.22),(s*.9,s*.1)],at,r,4,both,20,sq)
    m.lathe(b,p,[(s*1.02,0),(s*.94,s*.16),(s*.4,s*deep*.85),(0,s*deep)],at,r,4,both,20,sq)
def jewel(m,b,at,n,s,up=(0,1,0),long=1.2,p='gem',q='gold',both=False):
    """a round one"""
    r=base(n,up)
    if q:m.lathe(b,q,[(s*1.4,-s*.3),(s*1.4,s*.12),(s*1.05,s*.3),(s*.9,s*.1)],at,r,10,both,30,(1,long))
    m.lathe(b,p,[(s*1.02,0),(s*.85,s*.35),(s*.45,s*.55),(0,s*.6)],at,r,10,both,40,(1,long))
def links(m,b,pts,s,p='iron',n=3,both=False,every=None,k=None):
    """a chain through places: `s` half a link's length"""
    P=curve(np.array(pts,float),14);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];N=max(2,int(d[-1]/(s*1.85)));t=np.linspace(0,d[-1],N+1);Q=np.stack([np.interp(t,d,P[:,i]) for i in range(3)],1)
    for i in range(N):
        a,e=Q[i],Q[i+1];c=(a+e)/2;x=nrm(e-a);y=nrm(np.cross(x,(0,1,.13) if abs(x[1])<.9 else (0,.1,1)));z=np.cross(x,y);u=nrm(y+z) if i%2 else nrm(y-z);w=np.cross(x,u);bb=b if not callable(b) else b(i/N)
        L=[c+x*s*q[0]+u*s*q[1] for q in((-.95,.5),(.95,.5),(.95,-.5),(-.95,-.5),(-.95,.5))];m.tube(bb,p,L,s*.27,n,up=tuple(w),smooth=1,cap=False,both=both)
def skull(m,C,k,b='head',bone_='bone',pit='pit',eyes='eye',teeth='tooth',jaw=1.,tilt=0,soft=.09,horny=False,fangs=()):
    """a sculpted skull facing +Z, `k` about half its height, its middle at C (a skin of its own: say m.skin before it)"""
    R=eul((tilt,0,0));T=lambda *a:V(*C)+R@(V(*a)*k);e=lambda c,r,rot=(0,0,0),both=False,cut=False,q=bone_:m.ell(b,q,T(*c),V(*r)*k,(rot[0]+tilt,rot[1],rot[2]),both=both,cut=cut)
    e((0,.38,-.12),(.72,.68,.86));e((0,.2,.5),(.62,.17,.24));e((.36,.2,.56),(.26,.12,.2),(0,0,-14),True);e((.47,-.2,.36),(.19,.15,.3),(0,-20,0),True);e((0,-.36,.48),(.35,.28,.34));e((0,-.08,.7),(.1,.2,.12))
    e((0,-.98*jaw,.45),(.34,.17,.28));m.cap(b,bone_,T(.52,-.3,.05),T(.36,-.92*jaw,.35),.12*k,.12*k,both=True)
    e((.27,-.0,.76),(.21,.17,.26),(0,0,-16),True,True,pit);e((0,-.24,.84),(.085,.13,.14),cut=True,q=pit);e((0,-.68*jaw,.72),(.34,.09*jaw,.3),cut=True,q=pit);e((.56,-.36,.36),(.1,.2,.16),(0,0,0),True,True,pit)
    if eyes:m.ball(b,eyes,T(.27,-.01,.62),.11*k,both=True,n=6)
    for i in range(6):
        x=(i-2.5)*.105;z=.8-abs(x)*.55;f=1.6 if i in fangs else 1
        m.tube(b,teeth,[T(x,-.5,z),T(x,-.68*f*(.5+.5*jaw),z+.02)],[.055*k,.03*k],4,smooth=1,cap=False);m.tube(b,teeth,[T(x,-.92*jaw,z-.05),T(x,-.76*jaw,z)],[.055*k,.03*k],4,smooth=1,cap=False)
    return T
def bonehand(m,p,L,b='hand.*',w=None,curl=.25,n=5,spread=.13,r=.022,thumb=True,both=False,bend=.0,claw=1.,down=-1):
    """fingers of bone from the wrist at `p`, along +X: `L` how long they are"""
    p=V(*p);w=L*.2 if w is None else w;m.ball(b,'claw',p+V(L*.12,0,0),(L*.17,r*1.2,w*.95),n=8)
    for i in range(4):
        z=(i-1.5)/1.5;q=1-.12*abs(z-.2);a=p+V(L*.2,0,z*w*.8);e=[a,a+V(L*.27*q,L*.03,z*L*spread*.5),a+V(L*.52*q,-L*curl*.35,z*L*spread*.9),a+V(L*.8*q,-L*curl*claw*1.2,z*L*spread*1.1)]
        m.tube(b,'claw',e,[r,r*.95,r*.75,r*.12],n,smooth=1,both=both)
    if thumb:a=p+V(L*.1,-.01,w);m.tube(b,'claw',[a,a+V(L*.15,-L*.04,L*.14),a+V(L*.34,-L*.16,L*.2)],[r,r*.85,r*.12],n,smooth=1)
def ribcage(m,top,bot,w,d,n=5,b='chest',p='bone',r=.022,z0=0.,open=.25,shape=None):
    """pairs of ribs from the spine round to the breastbone"""
    for i in range(n):
        t=i/(n-1);y=top+(bot-top)*t;k=(.78+.34*np.sin((t*.8+.2)*PI)) if shape is None else shape(t);W=w*k;D=d*k
        a=[(np.sin(q)*W,y-(.10*(bot-top)*-1)*0+(-(top-bot)*.16*(1-np.cos(q))*-.5)-(top-bot)*.13*np.sin(q*.5)**2,z0-np.cos(q)*D) for q in np.linspace(.12,PI-open-(.35 if i==n-1 else 0),5)]
        m.tube(b,p,a,[r,r*1.15,r*1.1,r,r*.75],4,1.,smooth=1,both=True)
def vertebrae(m,pts,r,n,b='spine',p='bone',barbs=.0):
    P=curve(np.array(pts,float),12);t=np.linspace(0,len(P)-1,n).astype(int)
    for i in range(n-1):
        a,e=P[t[i]],P[t[i+1]];bb=b if not callable(b) else b(i/(n-1));rr=r if np.ndim(r)==0 else r[0]+(r[1]-r[0])*i/(n-1);l=np.linalg.norm(e-a);m.lathe(bb,p,[(rr*.7,0),(rr*1.15,l*.2),(rr*.72,l*.6),(rr*1.1,l*.95)],a,base(e-a),6,crease=60)
        if barbs:m.tube(bb,p,[(a+e)/2,(a+e)/2+V(0,-.2*barbs,-barbs)],[rr*.5,.004],4,smooth=1)
def curls(bg,ink,lines,w=.03,k=.95,mirror=True,edge=None):
    """a flat ground (plate, box or sheet, by its uv) with a drawn pattern: `lines` in 0..1, x from the middle out when mirrored"""
    f0=bg if callable(bg) else flat(bg);i=rgb(ink)
    def f(c):
        o=f0(c);x=c.uv[:,0].copy();y=c.uv[:,1]
        if mirror:x=abs(x-.5)*2
        d=np.full(len(x),9.)
        for l in lines:
            P=np.array(l,float);P=curve(P,4) if len(P)>2 else P
            for a,e in zip(P[:-1],P[1:]):ab=e-a;h=clip(((x-a[0])*ab[0]+(y-a[1])*ab[1])/(ab@ab+1e-12),0,1);d=np.minimum(d,np.hypot((x-a[0]-h*ab[0])*(.5 if mirror else 1),y-a[1]-h*ab[1]))
        on=1. if c.flat==0 else (np.minimum(np.minimum(c.uv[:,0],1-c.uv[:,0]),np.minimum(y,1-y))>.004)
        o=mix(o,(i*.25)[None],sm(w*1.7,w*1.1,d)*.8*on);o=mix(o,i[None]*(.75+.5*fbm(c.P/c.S*40,2))[:,None],sm(w*1.05,w*.6,d)*k*on)
        return o if edge is None else mix(o,rgb(edge)[None],sm(.05,.03,np.minimum(np.minimum(c.uv[:,0],1-c.uv[:,0]),np.minimum(y,1-y)))*on)
    return f
def gold(a='8f6c2e',d='32200a',k=.6):
    b=metal(a,d,None,k);A=rgb(a)
    def f(c):
        o=b(c);y=c.N[:,1]*.7+c.N[:,2]*.2+(fbm(c.P/c.S*9,2)-.5)*1.1;o=mix(o,rgb(d)[None],sm(.0,-.9,y)*.55);return mix(o,clip(A*1.5+V(.12,.1,.02),0,1)[None],sm(.35,.95,y)*.55)
    return f
def gilded(a,d,n=9):
    """gold cast in long feathers or folds, dark between"""
    g=gold(a,d,.4);A=rgb(a);D=rgb(d)
    def f(c):q=c.P/c.S;w=abs((np.arctan2(q[:,2],np.abs(q[:,0])-.08+1e-6)*n/PI+1.6*fbm(q*7,2)+q[:,1]*3)%1-.5)*2;o=g(c);o=mix(o,D[None],sm(.62,.98,w)*.75);return mix(o,clip(A*1.5+.1,0,1)[None],sm(.35,.1,w)*.35)
    return f
def cut_stone(a,lit=None):
    """a cut stone's faces, each its own light"""
    a=rgb(a);l=clip(a*1.7+.18,0,1) if lit is None else rgb(lit)
    def f(c):n=c.N;q=sm(-.6,1,n[:,1]*.8+n[:,0]*.5);o=mix((a*.35)[None],a[None]*1.15,q);o=mix(o,l[None],sm(.72,.95,q)*.8);return mix(o,l[None],sm(.62,.7,fbm(c.P/c.S*22,2))*.25)
    return f
def tattered(top,low,trim=None,hem=.14,fold=3.,holes=.45,ink=None,at=(.35,.8)):
    """an old robe's panel (a sheet or a lathe, v down it): dark folds, wearing pale and furry towards its hem, small tears, a gilt hem"""
    a,l=rgb(top),rgb(low);k=a*.25 if ink is None else rgb(ink);t=None if trim is None else rgb(trim)
    def f(c):
        u,v=c.uv.T;q=c.P/c.S;n=fbm(q*V(70,22,70),2);n=.5+(n-.5)*1.5;s=.5+.5*np.sin(u*fold*2*PI+5*fbm(q*V(7,2,7),2)+v*1.5);g=sm(at[0],at[1],v+.25*(n-.5));o=mix(a[None],l[None],g*.9);o=o*(.72+.3*s+.55*(n-.45))[:,None]
        z=np.stack([u*fold*1.6,v*6.5+.37*np.floor(u*fold*1.6)+q[:,0]*0,np.floor(u*fold*1.6)*3.+np.sign(q[:,0])*7+np.sign(q[:,2]+.1)*11],-1);e=np.abs(z-np.floor(z)-.5);e[:,2]=0;h=_T_(np.floor(z));o=mix(o,k[None]*.5,(h>1-holes)*sm(.95,.6,e[:,0]*5.5+e[:,1]*2.2)*sm(.15,.4,v)*sm(1,.9,v));o=mix(o,l[None]*1.25,(h>1-holes)*sm(.22,.05,abs(e[:,0]*5.5+e[:,1]*2.2-1.05))*sm(.15,.4,v)*.5)
        if t is not None:
            w=sm(1-hem-.012,1-hem+.008,v+.004*np.sin(u*40));o=mix(o,k[None]*.5,sm(1-hem-.02,1-hem-.0,v)*.5);o=mix(o,t[None]*(.55+.75*n)[:,None]*(.8+.4*sm(1-hem,1,v))[:,None],w)
        return o
    return f
def _T_(i):return petkit._h(i.astype(int))
def round_(r,y,n,z=0,rz=None,a0=0,a1=2*PI):return[(np.sin(a)*r,y,z+np.cos(a)*(rz or r)) for a in np.linspace(a0,a1,n)]
def skirt(m,b,n,y,r,half,p='robe',a0=0.,tip=.2,step=(8,8),thick=.02,sway=5,name='panel',out=.0):
    """`n` long panels falling from a belt: heights, radii and half widths top to hem; each on two joints of its own that drift"""
    for i in range(n):
        a=a0+i*2*PI/n;o=V(np.sin(a),0,np.cos(a));x=V(np.cos(a),0,-np.sin(a));nm=f'{name}{chr(97+i)}'
        m.chain(nm,[V(0,y[1],0)+o*r[1],V(0,y[2],0)+o*r[2],V(0,y[-1],0)+o*r[-1]],b);[m.sway(f'{nm}{j}',(np.cos(a)*sway,0,-np.sin(a)*sway),1,i*1.7+j*.9) for j in(0,1)]
        rows=[[V(0,yy,0)+x*hw*s+o*(rr-(hw*s)**2*bow) for s in(-1,-.5,0,.5,1)] for yy,rr,hw,bow in zip(y,r,half,[1/max(r[0],.05)*.45,.9,.5,.25,.15,.1])]
        m.sheet(nm+'+',p,rows,rim=lambda u:1-tip*abs(2*u-1),step=step,thick=thick)
        yield a,o,x,nm
# ---- the liches
FIN=[(.15,1.),(.37,.94),(.5,.8),(.49,.64),(.35,.35),(.18,0)]
SWIRL=[[(.0,.42),(.1,.44),(.17,.52),(.1,.6),(0,.62)],[(.0,.3),(.2,.28),(.36,.36),(.33,.47),(.22,.44)],[(.05,.7),(.3,.68),(.55,.62),(.72,.7),(.66,.8),(.5,.78),(.52,.72)],[(0,.93),(.12,.86),(.28,.82),(.4,.88),(.3,.93)],[(.05,.12),(.1,.2),(0,.27)],[(.36,.36),(.55,.5),(.72,.7)]]
def lichrobe(m,q,arm=None):
    for a,o,x,nm in skirt(m,'hips',4,[2.0,1.45,.98,.5,.03],[.19,.235,.34,.68,1.08],[.17,.22,.29,.42,.52],tip=.17,step=(6,7)):
        d=o*.78+V(0,.4,0);g=nrm(o*.56+V(0,.66,0));gem(m,nm+'1',o*.72+V(0,.455,0)+g*.015,g,.12,up=V(0,1,0)-o*.8,long=1.2,p='gem',deep=.6)
    m.lathe('hips','robe',[(.25,1.15),(.225,1.5),(.2,1.98),(.16,2.02)],n=10)
def lift(m,parts,y):
    """all made so far on these joints, and the joints, raised by y"""
    for h in m.hard:
        if h['part'].startswith(parts):h['v']=h['v']+V(0,y,0)
    for g in m.groups:
        for q in g['l']:
            if q['part'].startswith(parts):
                for k in('c','a','b'):
                    if k in q:q[k]=q[k]+V(0,y,0)
    m.shift({parts[0]:(0,y,0)})
@boss('kelthuzadd')
def kelthuzadd():
    m=Mould('kelthuzadd',tris=1100,tex=1024,res=100);m.shift({'hips':(0,.52,0),'head':(0,.08,.04)})
    pose(m,{'hips':((0,1,0),(0,0,1)),'chest':((0,1,-.06),(0,0,1)),'head':((0,1,0),(0,0,1)),'upperarm.*':(.5,-.85,-.1),'lowerarm.*':(.12,.0,1),'hand.*':((.3,.75,.75),(-.2,-.5,.7))})
    H=m.at_('head');lichrobe(m,None)
    # belt: gold and dark, red stones, long gilt plaques on chains; spine and ribs
    m.lathe('hips','band',[(.2,1.97),(.24,1.98),(.255,2.03),(.255,2.15),(.24,2.2),(.17,2.2)],n=8,crease=20)
    for y in(1.99,2.18):m.lathe('hips','gold',[(.245,y-.022),(.27,y),(.245,y+.022)],n=8,crease=20)
    for i in range(6):
        a=i*PI/3;o=V(np.sin(a),0,np.cos(a));gem(m,'hips',o*.248+V(0,2.085,0),o,.075 if i==0 else .042,p='gem',deep=.55)
        if i%1==0:
            y=1.62;c=o*(.262)+V(0,y,0);r_=(6,np.degrees(a),0);slab(m,'hips','plaque',c+o*.012,(.062,.27,.016),r_);links(m,'hips',[o*.26+V(0,1.98,0),o*.27+V(0,1.88,0)],.034)
    vertebrae(m,[(0,2.14,-.02),(0,2.3,-.04),(0,2.46,-.05)],.06,5,'spine',barbs=.09);vertebrae(m,[(0,2.4,-.05),(0,2.6,-.03),(0,2.74,.03)],.045,5,'chest')
    ribcage(m,2.55,2.3,.2,.15,5,r=.021,z0=.03);m.tube('chest','bone',[(0,2.57,.19),(0,2.4,.21)],[.03,.018],6,.6);m.tube('chest','bone',[(.02,2.57,.17),(.17,2.6,.1),(.33,2.56,.0)],[.02,.024,.026],6,both=True);m.sheet('chest','bone',[[(.06,2.58,-.13),(.2,2.6,-.12),(.28,2.57,-.08)],[(.08,2.44,-.16),(.17,2.46,-.16),(.24,2.48,-.12)],[(.14,2.32,-.15),(.155,2.32,-.15),(.17,2.33,-.14)]],both=True,step=(4,4))
    # arms of bone; the lanterns at his shoulders, boards rising behind them; cuffs of gold with mail between
    m.tube('upperarm.*','bone',[(.33,2.52,.01),(.4,2.52,.01),(.62,2.52,.01),(.7,2.53,0)],[.045,.03,.026,.045],6,smooth=1);m.tube('lowerarm.*','bone',[(.7,2.54,.0),(.9,2.55,-.01),(1.12,2.53,.0)],[.036,.024,.034],6,smooth=2);m.tube('lowerarm.*','bone',[(.7,2.51,.03),(.9,2.5,.04),(1.12,2.52,.02)],[.03,.018,.026],5,smooth=2)
    m.tube('lowerarm.*','bone',[(.7,2.53,-.02),(.64,2.56,-.12)],[.035,.004],5,smooth=1)
    for x,r in((.93,.115),(1.13,.15)):m.lathe('lowerarm.*','band',[(r*.72,-.05),(r,-.045),(r*1.08,.035),(r*.8,.045)],(x,2.52,.01),(0,0,-90),6,crease=20);m.lathe('lowerarm.*','gold',[(r*.98,-.05),(r*1.08,-.035),(r*1.0,-.02)],(x,2.52,.01),(0,0,-90),6,crease=20);m.lathe('lowerarm.*','gold',[(r*1.05,.02),(r*1.16,.035),(r*1.02,.05)],(x,2.52,.01),(0,0,-90),6,crease=20)
    m.lathe('lowerarm.*','mail',[(.1,-.09),(.115,0),(.13,.09)],(1.03,2.52,.01),(0,0,-90),8)
    bonehand(m,(1.18,2.52,.01),.62,curl=.07,r=.027,w=.1,spread=.2)
    for s in(1,):
        c=V(.4,2.62,.02);m.lathe('upperarm.*','band',[(.07,-.17),(.12,-.13),(.15,0),(.125,.1),(.05,.14)],c,(0,0,-22),6,crease=20)
        for y,r in((-.13,.125),(0,.157),(.1,.13)):m.lathe('upperarm.*','gold',[(r*.97,y-.018),(r*1.05,y),(r*.97,y+.018)],c,(0,0,-22),6,crease=20)
        M=eul((0,0,-22))
        for i in range(6):a=(i+.5)*PI/3;o=M@V(np.sin(a),.12,np.cos(a));gem(m,'upperarm.*',c+M@V(np.sin(a)*.128,-.065,np.cos(a)*.128),o,.036,q=None,up=M@V(0,1,0),deep=.4)
    gem(m,'chest',(.2,2.62,.2),(.25,.1,1),.062,both=True,deep=.55);m.tube('chest','gold',round_(.13,2.67,13,.03),.028,5,smooth=1,cap=False)
    m.sheet('chest','collar',[[(np.sin(a)*.12,2.7,.03+np.cos(a)*.1) for a in np.linspace(-1.5,1.5,7)],[(np.sin(a)*.24,2.6,.05+np.cos(a)*.17) for a in np.linspace(-1.5,1.5,7)]],step=(12,2),thick=.02)
    for tilt_,l,z in((-52,.62,-.13),(-74,.5,-.05)):
        M=eul((0,0,tilt_));c=V(.24,2.62,z);slab(m,'chest','plank',c+M@V(0,l*.5,0),(.075,l*.5,.022),(0,0,tilt_),both=True,taper=(1.25,1));slab(m,'chest','gold',c+M@V(.085,l*.5,0),(.014,l*.52,.034),(0,0,tilt_),both=True);slab(m,'chest','gold',c+M@V(-.085,l*.5,0),(.014,l*.5,.034),(0,0,tilt_),both=True);slab(m,'chest','band',c+M@V(0,l,0),(.12,.022,.04),(0,0,tilt_),both=True)
    # the great board behind his head
    W,Hh=.9,1.2;O=[(x*W,y*Hh) for x,y in FIN];O=O+[(-x,y) for x,y in O[::-1]];at=V(0,2.34,-.2);rt=(-14,0,0);M=eul(rt);m.plate('chest','board',O,at,rt,thick=.05,bevel=.1)
    F=[at+M@V(x,y,0) for x,y in O];F=F[-1:]+F  # (its frame of gilt segments, dark at each joint)
    for a,e in zip(F[:-1],F[1:]):d=nrm(e-a);l=np.linalg.norm(e-a);slab(m,'chest','gold',(a+e)/2,(.05,l*.5-.01,.055),base(d,M@V(0,0,1)))
    # the head
    m.skin(.012,1,'head');C=H+(0,.21,.1);T=skull(m,C,.165,jaw=1.08,tilt=6)
    m.tube('head','horn',[T(.55,.25,.25),T(1.05,.4,.45),T(1.15,.95,.45),T(.95,1.5,.35)],[.045,.04,.026,.003],6,both=True);m.tube('head','horn',[T(.45,-.6,.1),T(.85,-.75,.3),T(1.0,-.55,.6)],[.025,.018,.002],5,both=True);m.tube('head','horn',[T(0,-1.1,.55),T(0,-1.5,.7)],[.028,.003],5)
    for i,(r,y0,y1) in enumerate(((.15,.02,.085),(.14,.085,.15),(.175,.15,.215))):m.lathe('head','band',[(r*.9,y0),(r,y0+.006),(r*1.04,y1-.006),(r*.9,y1)],C+(0,.06,-.02),(-6,45,0),4,crease=20);m.lathe('head','gold',[(r*1.0,y1-.014),(r*1.1,y1-.004),(r*.98,y1+.006)],C+(0,.06,-.02),(-6,45,0),4,crease=20)
    m.lathe('head','gold',[(.17,.215),(.0,.25)],C+(0,.06,-.02),(-6,45,0),4);gem(m,'head',C+(0,.2,.105),(0,.1,1),.026,deep=.5)
    m.ball('head','glare',T(.27,-.0,.66),.3*.165,both=True,n=8)
    lift(m,('chest','upperarm.','lowerarm.','hand.','head'),.13)
    # chains, crossing on his breast, up and round behind; and a loop slung round his robe
    links(m,'chest',[(-.62,3.1,.1),(-.42,2.86,.28),(-.2,2.62,.31),(0,2.45,.28),(.18,2.3,.26),(.27,2.12,.12),(.2,2.05,-.2)],.055);links(m,'chest',[(.75,3.3,.0),(.55,3.0,.22),(.25,2.68,.32),(0,2.45,.3),(-.18,2.3,.26),(-.27,2.12,.12),(-.2,2.05,-.2)],.055)
    links(m,'chest',[(-.62,3.1,.1),(-.72,3.14,-.15),(-.5,3.2,-.42),(0,3.26,-.52),(.5,3.3,-.42),(.78,3.34,-.2),(.75,3.3,0)],.055)
    links(m,'hips',[(0,2.0,-.29),(-.3,1.75,-.3),(-.52,1.52,.0),(-.38,1.34,.42),(0,1.22,.56),(.4,1.16,.42),(.55,1.3,.0),(.32,1.65,-.3),(0,2.0,-.29)],.07)
    m.coat('kelthuzadd',robe=tattered('2a1545','554868','8f7440',hem=.075),gold=gold(),band=curls(metal('241c38','0c0814',k=.4),'8a6a30',[[(0,.5),(.3,.7),(.5,.4),(.7,.6),(1,.5)]],.05,.8),board=curls(cloth('1c1128','0a0612',fold=.4),'b8904a',SWIRL,.022),plaque=curls('140e20','a8823c',[[(0,.12),(.4,.2),(0,.32),(.4,.44),(0,.56),(.4,.7),(0,.88)],[(.88,.02),(.88,.98)],[(0,.03),(1,.03)],[(0,.97),(1,.97)]],.045),plank=curls(metal('6e4a18','2a1808'),'2a1808',[[(0,.0),(0,1)]],.12,.7),collar=curls('2a1a3a','a8823c',[[(x,.1),(x,.9)] for x in np.linspace(0,1,8)],.03),
      gem=cut_stone('7e0e0c','e8604a'),bone=bonewhite('5f7f92','20303e'),claw=clawed('7894a4','22323e'),tooth=flat('a8bcc0'),pit=flat('0a0c14'),horn=bone('2e5a78','10202e'),eye=flat('ff5030'),glare=flat('701008'),iron=metal('6a6a70','1c1c22'),mail=mail('70707a','15151c'))
    m.kind(eye='glow',glare='halo');m.fine(head=1.7);return m
def bonewhite(a,d,n=9):
    """old bone: grained along, cracked, dark in its hollows"""
    a,d=rgb(a),rgb(d)
    def f(c):
        q=c.P/c.S;m_=fbm(q*n*3,3);g=fbm(q*V(60,14,60),2);o=mix(a[None],d[None],clip(sm(.42,.75,m_)*.8+(g-.45)*.7,0,1));o=mix(o,d[None]*.6,sm(.05,.0,cells(q*n*2.2))*.45);return mix(o,clip(a*1.35+.08,0,1)[None],sm(.35,.9,c.N[:,1]*.8+c.N[:,2]*.3)*.45)
    return f
def clawed(a,d):
    a,d=rgb(a),rgb(d)
    def f(c):
        v=c.uv[:,1];o=mix(a[None]*.8,clip(a*1.35,0,1)[None],sm(0,.7,v));o=mix(o,d[None],sm(.05,.0,np.minimum(abs(v-.36),abs(v-.66)))*.7+.35*sm(.45,.7,fbm(c.P/c.S*V(16,60,60),2)));return o
    return f
def mail(a,d):
    a,d=rgb(a),rgb(d)
    def f(c):x=c.uv[:,0]*26;y=c.uv[:,1]*9;x=x+.5*(np.floor(y)%2);r=np.hypot(x%1-.5,y%1-.5);return mix(d[None],a[None],sm(.18,.12,abs(r-.32)))
    return f
def scaled(m,k,own):
    """everything made so far drawn at `k` of its size (it was written in a bigger body's measures), and the joints of its own from number `own` on"""
    for h in m.hard:h['v']=h['v']*k
    for g in m.groups:
        g['melt']*=k
        for q in g['l']:
            for a in('c','a','b','r','ra','rb','soft'):
                if a in q:q[a]=q[a]*k
    for j in range(own,len(m.bones)):q=m.bones[j];m.bones[j]=(q[0],q[1]*k,q[2])
def horn_(m,b,p,pts,r,n=6,both=False,smooth=2):m.tube(b,p,pts,[r*x for x in np.linspace(1,.0,len(pts))**.75],n,smooth=smooth,both=both)
@boss('amnennar','thelzan','araj','winterchill')
def lich():
    m=Mould('amnennar',tris=1000,tex=1024,res=100);own=len(m.bones);m.shift({'hips':(0,.46,0),'upperarm.*':(.05,0,0),'hand.*':(-.08,0,0)})
    pose(m,{'hips':((0,1,0),(0,0,1)),'chest':((0,1,-.06),(0,0,1)),'head':((0,1,0),(0,0,1)),'upperarm.*':(.45,-.85,-.05),'lowerarm.*':((.1,.02,1),(0,-1,0)),'hand.*':((.25,.8,.6),(-.2,-.5,.7))})
    lichrobe(m,None)
    # belt of gold, crowned with little horns, a jewel in front, prongs hanging
    m.lathe('hips','gold',[(.2,1.98),(.245,2.0),(.285,2.06),(.275,2.13),(.24,2.15),(.17,2.15)],n=12,crease=60)
    for i in range(8):
        a=(i+.5)*PI/4;o=V(np.sin(a),0,np.cos(a));x=V(np.cos(a),0,-np.sin(a));m.tube('hips','gold',[o*.26+V(0,2.1,0),o*.31+V(0,2.17,0),o*.3+x*.03+V(0,2.24,0)],[.045,.028,.003],5,smooth=1);m.tube('hips','gold',[o*.26+V(0,2.05,0),o*.275+V(0,1.95,0),o*.28-x*.035+V(0,1.88,0)],[.04,.022,.003],5,smooth=1)
    jewel(m,'hips',(0,2.07,.275),(0,0,1),.055,long=1.5)
    vertebrae(m,[(0,2.1,-.02),(0,2.3,-.05),(0,2.52,-.06)],.055,6,'spine',barbs=.09);vertebrae(m,[(0,2.52,-.06),(0,2.68,-.04),(0,2.84,.03)],.045,5,'chest')
    ribcage(m,2.68,2.38,.21,.15,6,r=.02,z0=.03);m.tube('chest','bone',[(0,2.68,.17),(0,2.44,.21)],[.03,.018],6,.6);m.tube('chest','bone',[(.02,2.7,.17),(.17,2.72,.1),(.33,2.68,.0)],[.02,.024,.026],6,both=True)
    m.tube('chest','gold',[(0,2.44,.23),(.07,2.5,.22),(.05,2.58,.21)],[.016,.012,.003],4,both=True,smooth=1);jewel(m,'chest',(0,2.44,.235),(0,-.1,1),.03,long=1.3)
    # arms, cuffs of blue and gold, long sleeves hanging from them
    m.tube('upperarm.*','bone',[(.33,2.64,.0),(.42,2.65,.0),(.6,2.65,.0),(.7,2.66,0)],[.045,.03,.026,.045],6,smooth=1);m.tube('lowerarm.*','bone',[(.68,2.67,-.02),(.9,2.67,-.01),(1.22,2.65,.0)],[.038,.024,.045],6,smooth=1);m.tube('lowerarm.*','bone',[(.7,2.63,.03),(.9,2.62,.03),(1.12,2.64,.02)],[.03,.018,.026],5,smooth=1)
    m.lathe('lowerarm.*','teal',[(.06,-.09),(.095,-.085),(.1,.0),(.115,.09),(.07,.1)],(1.06,2.65,.01),(0,0,-90),8,crease=40)
    for x,r in((.98,.1),(1.14,.12)):m.lathe('lowerarm.*','gold',[(r*.95,-.02),(r*1.08,0),(r*.95,.02)],(x,2.65,.01),(0,0,-90),8)
    m.chain('slv*',[(1.0,2.58,.0),(1.0,2.2,.0),(1.02,1.75,0)],'lowerarm.*'.replace('.*','.l') if 0 else 'root');m.bones=[(q[0],q[1],m.b('lowerarm.'+q[0][-1].lower()) if q[0][:4]=='slv0' else q[2]) for q in m.bones];m.sway('slv0*',(5,0,4),1,.4);m.sway('slv1*',(6,0,4),1,1.3)
    m.sheet('slv*+','sleeve',[[(.9,2.62,.085),(1.0,2.6,.1),(1.1,2.62,.085)],[(.86,2.3,.07),(1.0,2.3,.13),(1.14,2.3,.07)],[(.82,1.78,.05),(1.0,1.78,.1),(1.18,1.78,.05)]],rim=lambda u:1-.16*abs(2*u-1),step=(4,6),thick=.015)
    m.sheet('slv*+','sleeve',[[(1.1,2.62,-.075),(1.0,2.6,-.09),(.9,2.62,-.075)],[(1.14,2.3,.06),(1.0,2.3,-.05),(.86,2.3,.06)],[(1.18,1.8,.045),(1.0,1.8,-.03),(.82,1.8,.045)]],rim=lambda u:1-.16*abs(2*u-1),step=(4,5),thick=.015)
    m.ball('hand.*','claw',(1.18,2.65,.01),(.06,.045,.055),n=7);bonehand(m,(1.16,2.65,.01),.6,curl=.07,r=.03,w=.1,spread=.2)
    # gilt shoulders cast as beasts' heads, each with two ringed horns
    m.skin(.02,.45,'pauldron');m.ell('chest','gold',(.42,2.72,.0),(.2,.13,.18),(0,0,-28),both=True);m.ell('chest','gold',(.56,2.62,.03),(.13,.09,.13),(0,0,-38),both=True);m.ell('chest','gold',(.4,2.78,.11),(.07,.05,.06),both=True);m.ell('chest','gold',(.4,2.78,-.1),(.07,.05,.06),both=True)
    m.ell('chest','ember',(.55,2.68,.15),(.075,.035,.04),(0,0,-38),both=True,cut=True);m.ell('chest','ember',(.55,2.68,-.13),(.075,.035,.04),(0,0,-38),both=True,cut=True)
    for i in range(3):m.tube('chest','gold',[(.58,2.62,-.1+i*.1),(.66,2.52,-.12+i*.12),(.68,2.42,-.12+i*.12)],[.05,.03,.004],5,smooth=1,both=True)
    for z,h in((.12,1),(-.13,.86)):horn_(m,'chest','horn',[(.4,2.74,z),(.5,2.86,z*1.5),(.545,3.02*1,z*1.75),(.5,2.86+.36*h,z*1.75),(.41,2.86+.5*h,z*1.55)],.062,both=True)
    # the hood of cloth behind his head, framed in great horns
    M=lambda x,y,z=0:(x*.86,y,-.17-.22*max(0,y-2.4)/1.1+z)
    m.sheet('chest','lining',[[M(x*.05,2.32) for x in(-1,-.5,0,.5,1)],[M(x*.3,2.68,.06*x*x) for x in(-1,-.5,0,.5,1)],[M(x*.36,3.02,.12*x*x) for x in(-1,-.5,0,.5,1)],[M(x*.26,3.32,.08*x*x) for x in(-1,-.5,0,.5,1)],[M(x*.03,3.52) for x in(-1,-.5,0,.5,1)]],step=(8,9),thick=.03)
    m.tube('chest','horn',[M(.0,2.2),M(.2,2.45),M(.36,2.8,.1),M(.385,3.1,.13),M(.27,3.38,.08),M(.0,3.6)],[.062,.065,.06,.052,.042,.03],6,smooth=2,both=True)
    horn_(m,'chest','horn',[M(.35,3.0,.1),M(.37,3.3,.05),M(.31,3.62,.0)],.06,both=True);horn_(m,'chest','horn',[M(.0,2.18,-.03),M(0,2.5,-.09),M(0,2.8,-.08),M(0,3.08,-.0)],.07);m.tube('chest','horn',[M(0,3.0,.03),M(0,3.3,.05),M(0,3.56,.03)],[.02,.03,.04],5,smooth=1);horn_(m,'chest','horn',[M(.14,2.4,-.03),M(.27,2.72,-.06),M(.3,3.0,-.04)],.05,both=True)
    # his head: the skull, a cowl under it, the crown
    m.skin(.012,.55,'head');C=V(0,2.98,.12);T=skull(m,C,.155,tilt=4,fangs=(1,4))
    m.sheet('chest','cowl',[[(np.sin(a)*.17,2.98-.2*max(0,np.cos(a)),.05+np.cos(a)*.17) for a in np.linspace(-2.4,2.4,9)],[(np.sin(a)*.2,2.86-.13*max(0,np.cos(a)),.05+np.cos(a)*.18) for a in np.linspace(-2.4,2.4,9)],[(np.sin(a)*.27,2.72-.09*np.cos(a),.04+np.cos(a)*.2) for a in np.linspace(-2.4,2.4,9)]],step=(12,5),thick=.03)
    R=[(.172,.05),(.182,.06),(.182,.115),(.172,.125),(.14,.13)];m.lathe('head','gold',R,C+(0,.0,-.02),(-4,0,0),12,crease=25,squash=(.88,1));m.lathe('head','lattice',[(.155,.12),(.14,.19),(.07,.225),(0,.23)],C+(0,.0,-.02),(-4,0,0),8,squash=(.88,1));jewel(m,'head',C+(0,.095,.165),(0,.05,1),.032,long=1.5)
    horn_(m,'head','gilt',[C+(0,.14,.14),C+(0,.28,.15),C+(0,.42,.11)],.034,5);horn_(m,'head','gilt',[C+(.1,.12,.09),C+(.12,.26,.09),C+(.1,.42,.06)],.032,5,both=True);horn_(m,'head','gilt',[C+(.14,.1,-.05),C+(.17,.2,-.06),C+(.16,.32,-.08)],.026,5,both=True)
    m.tube('head','teal',[T(.55,-.35,.2),T(.95,-.3,.35)],[.032,.034],6,both=True,smooth=1);horn_(m,'head','gilt',[T(.9,-.3,.32),T(1.45,-.2,.5),T(1.6,.35,.55),T(1.45,.8,.5)],.032,5,both=True)
    m.ball('head','glare',T(.27,-.0,.66),.3*.155,both=True,n=8)
    links(m,'chest',[(-.62,3.2,.1),(-.42,2.98,.28),(-.2,2.74,.31),(0,2.52,.28),(.18,2.33,.26),(.27,2.14,.12),(.2,2.05,-.2)],.055);links(m,'chest',[(.72,3.4,.0),(.52,3.1,.22),(.25,2.8,.32),(0,2.52,.3),(-.18,2.33,.26),(-.27,2.14,.12),(-.2,2.05,-.2)],.055)
    links(m,'chest',[(-.62,3.2,.1),(-.72,3.25,-.2),(-.5,3.34,-.5),(0,3.4,-.6),(.5,3.44,-.48),(.78,3.45,-.2),(.72,3.4,0)],.055)
    links(m,'hips',[(0,2.0,-.29),(-.3,1.75,-.3),(-.52,1.52,.0),(-.38,1.34,.42),(0,1.22,.56),(.4,1.16,.42),(.55,1.3,.0),(.32,1.65,-.3),(0,2.0,-.29)],.07)
    scaled(m,.77,own)
    m.coat('amnennar',robe=tattered('40145e','5c5c7e','8f7440',hem=.075,at=(.45,.9)),sleeve=tattered('40145e','5c5c7e','8f7440',hem=.08,fold=1.5,at=(.3,.9)),gold=gilded('9a7026','3a1a06'),gilt=gold('97702e','4a2c0c'),gem=cut_stone('0c3448','5aa8b8'),bone=bonewhite('75674f','2c2016'),claw=clawed('857662','31261a'),tooth=flat('c8bc98'),pit=flat('120c08'),horn=bone('6e5a40','2c2116',rings=9),
      ember=flat('4a1404','1c0600'),lining=cloth('5a2080','260c38',fold=.8),cowl=cloth('4c2466','200c30',fold=.7),teal=curls(cut_stone('155468','6fb8b8'),'0a2c38',[[(0,.5),(.5,.25),(1,.5)],[(0,.5),(.5,.75),(1,.5)]],.05,.6),lattice=curls('100a16','6a4a20',[[(x,0),(x,1)] for x in np.linspace(0,1,7)]+[[(0,.35),(1,.35)],[(0,.7),(1,.7)]],.03),eye=flat('7ff0ee'),glare=flat('10484c'),iron=metal('6a6a70','1c1c22'))
    for c in('thelzan','araj','winterchill'):m.coat(c)
    m.over(lambda c,o:o*(1+.75*c.m('bone')*sm(.2,.12,np.linalg.norm(c.P-V(0,2.95*.77,.16*.77),axis=1)))[:,None])
    m.kind(eye='glow',glare='halo');m.fine(head=1.9);return m

def deathwhisper_parts():pass
@boss('deathwhisper')
def deathwhisper():
    m=Mould('deathwhisper',tris=1500,tex=1024,res=110);m.shift({'hips':(0,.33,0),'head':(0,.06,.03)})
    pose(m,{'hips':((0,1,0),(0,0,1)),'chest':((0,1,-.02),(0,0,1)),'head':((0,1,0),(0,0,1)),'upperarm.*':(.5,-.85,.05),'lowerarm.*':((.1,-.05,1),(0,-1,0)),'hand.l':((.45,.8,.4),(-.3,-.4,.8)),'hand.r':((.1,-.15,1),(0,-1,0))})
    m.hold('head',(0,0,0))
    # her gown: a dark bell in four long lobes, sea-green at the hem, a violet drop of light on each; pale light showing between
    for i,(a,o,x,nm) in enumerate(skirt(m,'hips',4,[1.72,1.3,.85,.38,.02],[.17,.24,.38,.74,1.38],[.14,.25,.4,.55,.62],p='gown',tip=.16,step=(6,8),thick=.02)):
        g=nrm(o*.5+V(0,.66,0));m.sheet(nm+'1','drop',[[o*.55+V(0,.69,0)+x*s_*.01 for s_ in(-1,0,1)],[o*.665+V(0,.52,0)+x*s_*.14+g*(.03+.02*(s_==0)) for s_ in(-1,0,1)],[o*.80+V(0,.36,0)+x*s_*.19+g*(.03+.02*(s_==0)) for s_ in(-1,0,1)],[o*.93+V(0,.25,0)+x*s_*.1+g*.03 for s_ in(-1,0,1)]],step=(4,5),thick=.01)
        b=a+PI/4;q=V(np.sin(b),0,np.cos(b));w=V(np.cos(b),0,-np.sin(b));m.sheet('hips','pale',[[q*.22+V(0,1.1,0)+w*s_*.03 for s_ in(-1,1)],[q*.42+V(0,.66,0)+w*s_*.06 for s_ in(-1,1)],[q*.8+V(0,.16,0)+w*s_*.12 for s_ in(-1,1)]],step=(1,4),thick=.01)
    m.lathe('hips','gown',[(.3,1.0),(.235,1.4),(.17,1.72),(.12,1.75)],n=10)
    # over it a skirt open in front, silver-edged, from a point at her waist out round her hips
    E_=lambda t:(.03+.47*np.sin(t*PI*.55)**1.1,1.72-1.0*t**1.25)
    rows=[]
    for t in(0,.33,.66,1.):
        w,y=E_(t);w*=1.12;r_=.185+.36*t;row=[]
        for k in np.linspace(0,1,7):an=np.arcsin(min(.97,w/max(r_,w+.01)))*(1-k)+PI*k;row.append((np.sin(an)*r_*1.02,y*(1-k)+k*(1.72-1.15*t),np.cos(an)*r_*(1-.0*k)-.03))
        rows.append(row)
    m.sheet('hips','over',rows,both=True,step=(9,7),thick=.025,rim=lambda u:1-.18*abs(np.sin(u*2*PI)));m.tube('hips','silver',[V(*row[0]) for row in rows],[.018,.026,.03,.014],4,smooth=2,both=True)
    m.lathe('spine','corset',[(.16,1.66),(.19,1.78),(.215,1.9),(.2,2.02),(.17,2.06)],n=12,squash=(1,.85))
    # breast: dark violet plates, drops of light in them; long tabs from her shoulders
    m.skin(.02,.5,'chest');m.ell('chest','plate',(0,2.17,.0),(.24,.2,.17));m.ell('chest','plate',(.1,2.2,.1),(.12,.12,.1),both=True);m.ell('chest','plate',(.22,2.32,-.02),(.14,.09,.13),both=True)
    m.sheet('chest','tab',[[(-.18,2.12,.17),(0,2.14,.22),(.18,2.12,.17)],[(-.15,1.98,.19),(0,1.98,.24),(.15,1.98,.19)],[(-.02,1.82,.22),(0,1.82,.24),(.02,1.82,.22)]],step=(6,4),thick=.03)
    for x,y,z,k in((0,1.99,.255,1.25),(.3,2.1,.2,1.),(-.3,2.1,.2,1.)):tear(m,'chest',(x,y,z),(x*.4,0,1),.055*k)
    m.sheet('chest','tab',[[(.2,2.38,.15),(.3,2.4,.13),(.4,2.38,.08)],[(.2,2.2,.19),(.3,2.2,.19),(.4,2.2,.13)],[(.24,1.96,.19),(.3,1.95,.19),(.37,1.96,.14)]],step=(4,4),thick=.03,both=True)
    # shoulders: petals laid one under another, dark above, sea-green light under, a horn over them
    for i in range(4):
        y=2.46-.12*i;l=.72-.05*i;z=-.1-.03*i
        m.sheet('chest','petal',[[(.2,y,z+.2),(.21,y+.03,z+.04),(.2,y,z-.16)],[(.48,y+.05-.02*i,z+.22),(.5,y+.09-.02*i,z),(.46,y+.04-.02*i,z-.2)],[(l,y-.1-.03*i,z+.08),(l+.04,y-.09-.03*i,z-.03),(l,y-.1-.03*i,z-.12)]],step=(5,4),thick=.03,both=True)
        m.sheet('chest','glim',[[(.22,y-.03,z+.18),(.22,y-.02,z-.12)],[(.48,y+.0-.02*i,z+.19),(.47,y-.0-.02*i,z-.16)],[(l-.03,y-.15-.03*i,z+.08),(l-.03,y-.15-.03*i,z-.1)]],step=(2,3),thick=.01,both=True)
    m.tube('chest','iron',[(.3,2.52,-.1),(.55,2.58,-.12),(.74,2.52,-.12),(.8,2.42,-.12)],[.06,.055,.04,.006],5,both=True)
    # the great collar behind: two shells, silver-lipped, and the pair of hooked horns
    A=np.linspace(-1.75,1.75,11)
    sh=lambda y0,y1,r0,r1,z0,dip,p,lip:(m.sheet('chest',p,[[(np.sin(a)*r0,y0-dip*np.cos(a)*0+.1*abs(np.sin(a)),z0-np.cos(a)*r0*.62) for a in A],[(np.sin(a)*(r0+r1)*.53,(y0+y1)/2-.02,z0-.05-np.cos(a)*(r0+r1)*.36) for a in A],[(np.sin(a)*r1,y1+dip*(1-np.cos(a)),z0-np.cos(a)*r1*.55) for a in A]],step=(12,5),thick=.03),m.tube('chest','silver',[(np.sin(a)*r0,y0+.1*abs(np.sin(a)),z0-np.cos(a)*r0*.62) for a in A],.022,4,smooth=1),m.tube('chest','silver',[(np.sin(a)*r1,y1+dip*(1-np.cos(a)),z0-np.cos(a)*r1*.55) for a in A],.018,4,smooth=1) if lip else 0)
    sh(2.3,1.82,.42,.3,-.1,.3,'shell',True);sh(2.66,2.16,.56,.24,-.08,.26,'shell2',True)
    m.sheet('chest','lilac',[[(np.sin(a)*.27,2.78,-.06-np.cos(a)*.2) for a in np.linspace(-1.9,1.9,9)],[(np.sin(a)*.3,2.55,-.05-np.cos(a)*.2) for a in np.linspace(-1.9,1.9,9)],[(np.sin(a)*.26,2.38,-.03-np.cos(a)*.17) for a in np.linspace(-1.9,1.9,9)]],step=(10,3),thick=.03)
    m.tube('chest','iron',[(.27,2.5,-.06),(.31,2.72,-.14),(.31,2.92,-.18),(.32,3.08,-.12),(.36,3.1,.0),(.39,3.02,.05)],[.06,.05,.04,.036,.03,.005],6,both=True);m.tube('chest','silver',[(.4,2.62,.02),(.3,2.58,.12),(.2,2.42,.2),(.06,2.22,.24)],[.03,.035,.03,.012],5,both=True)
    # hood: tall and red as old wine, folded over at its top; a skull within; the veil in folds down her breast
    H=V(0,2.62,.1);m.skin(.014,.55,'head');T=skull(m,H,.125,tilt=2,fangs=())
    ring=lambda y,rx,rz,z,a0=.0:[(np.sin(a)*rx,y,z+np.cos(a)*rz) for a in np.linspace(a0,2*PI-a0,13)]
    m.sheet('head','hood',[ring(3.16,.15,.12,.02,.0),ring(3.05,.17,.15,.03,.02),ring(2.9,.175,.17,.04,.06),ring(2.78,.18,.18,.04,.5),ring(2.62,.19,.19,.03,.8),ring(2.48,.22,.2,.0,.75),ring(2.34,.26,.2,-.02,.9)],step=(12,9),thick=.03)
    m.lathe('head','hood',[(.15,0),(.1,.03),(0,-.02)],(0,3.15,.02),n=12,squash=(1,.8));m.tube('head','hood',[(-.14,3.13,.1),(0,3.17,.15),(.14,3.13,.1)],[.03,.05,.03],5)
    m.tube('head','silver',[(.03,2.86,.225),(.11,2.79,.2),(.145,2.66,.17),(.13,2.5,.18),(.06,2.4,.2)],.014,4,smooth=2,both=True)
    m.sheet('head','veil',[[(-.12,2.5,.17),(0,2.5,.23),(.12,2.5,.17)],[(-.11,2.36,.2),(0,2.35,.26),(.11,2.36,.2)],[(-.06,2.2,.23),(0,2.18,.26),(.06,2.2,.23)]],step=(6,6),thick=.02);tear(m,'head',(0,2.95,.222),(0,.1,1),.04)
    m.ball('head','glare',T(.27,-.0,.66),.32*.125,both=True,n=8)
    # arms, their sleeves of light, her great green hands
    m.tube('upperarm.*','tab',[(.24,2.3,.01),(.45,2.3,0),(.66,2.3,0)],[.09,.075,.07],7,smooth=1);m.tube('lowerarm.*','hood',[(.64,2.3,0),(.82,2.3,0),(1.0,2.3,.01)],[.075,.095,.12],8,smooth=1);m.tube('lowerarm.*','skin',[(.95,2.3,0),(1.14,2.3,0)],[.05,.045],6,smooth=1)
    pp=m.b('lowerarm.l'),m.b('lowerarm.r');k=len(m.bones);m.chain('slv*',[(.92,2.24,0),(.94,1.95,0),(.96,1.6,0)]);m.bones=[(q[0],q[1],pp[q[0][-1]=='R'] if q[0][:4]=='slv0' else q[2]) for q in m.bones];m.sway('slv0*',(5,0,4),1,.4);m.sway('slv1*',(6,0,4),1,1.3)
    for z in(1,-1):m.sheet('slv*+','sleeve',[[(.86,2.26,.1*z),(.94,2.26,.11*z),(1.03,2.26,.1*z)],[(.82,1.95,.05*z),(.95,1.95,.1*z),(1.08,1.95,.05*z)],[(.86,1.58,.02*z),(.96,1.55,.04*z),(1.06,1.58,.02*z)]],rim=lambda u:.82+.18*abs(np.sin(u*8)),step=(6,3),thick=.012)
    m.skin(.018,.5,'hands');m.ell('hand.*','skin',(1.24,2.3,.01),(.11,.05,.1))
    for i in range(4):
        z=(i-1.5)*.062+.01;q=1-.1*abs(i-1.3);m.run('hand.*','skin',[(1.28,2.31,z),(1.43,2.33,z*1.6),(1.55,2.3,z*2.1)],[.033,.03,.024]);horn_(m,'hand.*','nail',[(1.53,2.31,z*2.05),(1.62,2.27,z*2.4),(1.7*q+.02,2.17,z*2.6)],.03,5)
    m.run('hand.*','skin',[(1.2,2.29,.09),(1.3,2.26,.17),(1.38,2.23,.2)],[.036,.03,.022]);horn_(m,'hand.*','nail',[(1.36,2.24,.195),(1.44,2.2,.215),(1.49,2.11,.215)],.028,5)
    links(m,'chest',[(-.62,2.95,.0),(-.5,2.6,.25),(-.25,2.3,.32),(0,2.13,.32),(.2,1.9,.28),(.26,1.75,.05),(.1,1.68,-.24)],.068);links(m,'chest',[(.72,2.85,.0),(.55,2.45,.27),(.28,2.25,.33),(0,2.13,.33),(-.2,1.9,.28),(-.26,1.75,.05),(-.1,1.68,-.24)],.068)
    links(m,'chest',[(-.62,2.95,.0),(-.68,3.08,-.25),(-.45,3.14,-.52),(0,3.15,-.62),(.45,3.12,-.52),(.75,3.0,-.28),(.72,2.85,.0)],.068)
    links(m,'hips',[(0,1.7,-.2),(-.28,1.4,-.32),(-.55,1.05,.0),(-.42,.88,.45),(0,.86,.62),(.42,.98,.48),(.58,1.08,.0),(.32,1.42,-.3),(0,1.7,-.2)],.075)
    m.coat('deathwhisper',gown=sea('1c2c3a','20565a'),over=sea('1a2840','204858',k=.7),drop=dropped,pale=lambda c:mix(rgb('27324e')[None],rgb('5a68a0')[None],sm(.1,.9,c.uv[:,1])),silver=metal('5c6a7a','1a2028'),corset=folds('3c1a26','14080e',5),plate=twilight('1c1430','3a2456'),tab=twilight('240f22','3a1a40'),tear=dropped,petal=twilight('2c1226','143a48'),glim=flat('2c8294','1a5870'),iron=metal('30343e','0c0e14'),shell=twilight('26102a','341634'),shell2=twilight('3a1230','1c3048'),lilac=flat('5a48a8','3a2c78'),
      hood=twilight('38182e','2c1430'),veil=folds('4a2030','1a0a14'),bone=bonewhite('7a5c30','22160a'),pit=flat('08080a'),tooth=flat('c0b08a'),eye=flat('90e8ff'),glare=flat('104a68'),sleeve=feathery('2c98a8','86d8e0'),skin=skinned('28504e','0c1c20',k=.6),nail=bone('306058','10201f'))
    m.kind(eye='glow',glare='halo',drop='glow',tear='glow',pale='glow');m.fine(head=1.7);return m
def tear(m,b,at,n,s,p='tear',q='silver'):
    """a drop of light hanging point upward in its setting"""
    M=np.array(eul(base(n,(0,1,0))));f=lambda u,v,w:V(*at)+M@V(u*s,w*s,v*s);O=[(0,1.75),(.35,.9),(.8,.15),(.85,-.5),(.45,-1.1),(0,-1.45)]
    m.sheet(b,p,[[f(-x,y,.15),f(0,y,.15+.45*min(1,x+.02)),f(x,y,.15)] for x,y in O],step=(2,6),thick=.001);R=[f(x*1.15,y*1.1,.1) for x,y in O]+[f(-x*1.15,y*1.1,.1) for x,y in O[::-1][1:]]
    if q:m.tube(b,q,R,s*.16,4,smooth=1,cap=False)
def dropped(c):v=c.uv[:,1];o=mix(rgb('d8d8ff')[None],rgb('5448d8')[None],sm(0,.5,v+.3*abs(c.uv[:,0]-.5)));return mix(o,rgb('2c1c90')[None],sm(.7,1,v)*.7)
def sea(a,l,k=1.):
    """a gown dark as deep water, its hem sea-green, wet lights running down it"""
    a,l=rgb(a),rgb(l)
    def f(c):
        u,v=c.uv.T;q=c.P/c.S;n=fbm(q*V(46,10,46),3);w=fbm(np.stack([u*4,v*1.5,u*0+3],-1)*2.2,3);o=mix(a[None],l[None],sm(.4,.86,v+.2*(n-.5))*k);o=o*(.6+.5*sm(.3,.7,w)+.7*(n-.4))[:,None];o=mix(o,rgb('3a1c34')[None],sm(.5,.7,fbm(q*5+8))*sm(.7,.3,v)*.5);e=np.minimum(u,1-u);o=mix(o,(l*1.5+.05)[None],np.maximum(sm(.05,.02,e),sm(.965,.98,v))*.7);return mix(o,(l*1.9+.05)[None],sm(.03,.0,abs(w-.5))*sm(.6,.9,v)*.5)
    return f
def twilight(a,b):
    """old cloth of two colours, wine into sea-green, with worn bright edges"""
    a,b=rgb(a),rgb(b)
    def f(c):
        q=c.P/c.S;n=fbm(q*12,3);v=c.uv[:,1] if c.uv[:,1].any() else fbm(q*4);o=mix(a[None],b[None],sm(.2,.95,v+.35*(n-.5)))*(.7+.7*n)[:,None];e=np.minimum(np.minimum(c.uv[:,0],1-c.uv[:,0]),1-c.uv[:,1]);o=mix(o,rgb('6a7690')[None],sm(.05,.015,e)*.8*(c.uv[:,1]>0));return mix(o,o*.45,sm(.09,.055,e)*sm(.04,.06,e)*(c.uv[:,1]>0))
    return f
def feathery(a,b):
    a,b=rgb(a),rgb(b)
    def f(c):u,v=c.uv.T;n=fbm(np.stack([u*22,v*3.5,u*0],-1),3);return mix(a[None]*(.6+.7*n)[:,None],b[None],sm(.5,.72,n)*.7)
    return f
def folds(a,d,n=7):
    """soft folds hung across, one under another"""
    a,d=rgb(a),rgb(d)
    def f(c):
        u,v=c.uv.T;w=(v*n+.9*(2*abs(u-.5))**2+.5*fbm(c.P/c.S*6,2))%1;o=mix(d[None],a[None]*1.15,sm(.0,.45,w)*sm(1.02,.7,w)+.15);return o*(.8+.4*fbm(c.P/c.S*40,2))[:,None]
    return f
