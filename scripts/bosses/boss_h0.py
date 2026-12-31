from mould import *
from boss_c0 import *
from boss_c0 import spike as cspike
# What the titans' watchers and the vrykul lords share: a big man's (or woman's) body on the KayKit rig, boots, rings, belts and hems that go right round, pads made as they lie when the arm hangs, locks and beards, bands of worked cloth. No boss of its own.
HANG=50
def one(m,f,way=None,edge=False):
    """what f() lays, with only its outer face (its inner never seen): half the triangles. `way`: which way is out, for a flat one"""
    k=len(m.hard);f()
    for h in m.hard[k:]:
        v,F=h['v'],h['f'];o=len(v)//2;a=(F<o).all(1);b=(F>=o).all(1);t=v[F[a]];n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);w=(t.mean(1)-v.mean(0)) if way is None else np.tile(V(*way)*((np.sign(v.mean(0)[0]) or 1) if len(way)==3 and abs(way[0])>.9 else 1,1,1),(len(t),1));h['f']=F[(a if (n*w).sum()>0 else b)|(~a&~b if edge else a&False)]
def hung(m,q=HANG):
    """f(x,y,z): a place by his shoulder joint as it is with his arm hanging (x out, y up, z before), given in the rest pose, where the arm lies straight out"""
    S=rig(m).S;c,s=np.cos(np.radians(q)),np.sin(np.radians(q));return lambda x,y,z:S+V(x*c-y*s,x*s+y*c,z)
def legs(m,s='skin',shin=None,k=1.,ck=1.,top=.27):
    r=rig(m);T,K,F=r.T,r.K,r.F;w=r.w*k;x=T[0];sh=shin or s;an=V(x,F[1]+.04,-.02)
    m.run('upperleg.*',s,[T+(-.05,-.14,0),(x,(T[1]+K[1])*.5,.02),K+(0,.0,.03)],[w*top,w*top*1.1,w*.27]);m.ell('upperleg.*',s,(x,(T[1]*.65+K[1]*.35),-w*.12),(w*top*.9,.18,w*.3))
    m.run('lowerleg.*',sh,[K+(0,0,.02),(x,K[1]*.68+F[1]*.32,-.03),an],[w*.28,w*.31*ck,w*.2]);m.ell('lowerleg.*',sh,K+(0,.0,w*.16),(w*.2,w*.2,w*.17));return NS(knee=K,x=x,an=an,w=w)
def shoe(m,mat,k=1.,toe=.3,w=.13,ank='foot.*'):
    """a foot or boot: heel, instep, a broad toe"""
    r=rig(m);x=r.F[0];m.cap(ank,mat,(x,.2,-.02),(x,.11,-.03),w*.95*k,w*1.02*k);m.ell('foot.*',mat,(x,.07,.04*k),(w*k,.085,(.17+toe*.2)*k));m.ell('toes.*',mat,(x+.01,.065,toe*.62*k),(w*1.06*k,.075,.15*k))
def toes5(m,mat,k=1.,z=.3,x0=None,w=.13):
    x=rig(m).F[0] if x0 is None else x0
    for i,(d,q) in enumerate(((-.085,.05),(-.03,.036),(.012,.034),(.05,.031),(.085,.028))):m.ell('toes.*',mat,(x+.01+d*k,.05,z-.1*max(0,d)*3*k),(q*k*.92,.042*k,.06*k))
def round_(m,b,mat,rows,step=(24,3),thick=.03,rim=None,a0=-180,a1=180,at=(0,0),n=25,both=False,two=False,edge=False,**k):
    """a sheet round a body: rows of (y, rx, rz) or (f(a) -> y, rx, rz), `a` in degrees from before him; u 0.5 is his front"""
    A=np.linspace(a0,a1,n);f=lambda v,a:v(a) if callable(v) else v
    g=lambda:m.sheet(b,mat,[[(at[0]+np.sin(np.radians(a))*f(rx,a),f(y,a),at[1]+np.cos(np.radians(a))*f(rz,a)) for a in A] for y,rx,rz in rows],both=both,step=step,thick=thick,rim=rim,**k)
    g() if two else one(m,g,edge=edge)
def hoop(m,b,mat,y,rx,rz,r,at=(0,0),n=3,seg=16,flat=1.,a0=-180,a1=180,both=False):
    """a tube round a body at y (or y(a))"""
    f=lambda v,a:v(a) if callable(v) else v;m.tube(b,mat,[(at[0]+np.sin(np.radians(a))*f(rx,a),f(y,a),at[1]+np.cos(np.radians(a))*f(rz,a)) for a in np.linspace(a0,a1,seg+1)],r,n=n,smooth=1,cap=False,flat=flat,up=(0,1,0) if flat!=1 else(0,1,.01),both=both)
def armring(m,b,mat,x,r,q,n=3,seg=8,wave=None,y=None,z=None,flat=1.):
    """a ring round an arm as it lies along x"""
    c=rig(m).S if y is None else V(0,y,z);W=wave or(lambda a:0);m.tube(b,mat,[(x+W(a),c[1]+np.cos(a)*r,c[2]+np.sin(a)*r) for a in np.linspace(0,2*PI,seg+1)],q,n=n,smooth=1,cap=False,flat=flat,up=(1,0,0))
def bump(w=30,k=1.):return lambda a:k*np.exp(-(((a+180)%360-180)/w)**2)
def worked(field,edge,dark,scroll=None,foot=None,lines=1,k=5,side=.16,n=1.):
    """a band of worked cloth hanging down: a bright metal edge, a line within it, scrolls down its middle, a chased plaque for a `foot` (share of its length)"""
    F,E_,D_=map(rgb,(field,edge,dark));Q=E_ if scroll is None else rgb(scroll)
    def f(c):
        u,v=c.uv.T;U=abs(u*2-1);g=fbm(c.P/c.S*V(40,12,40),2);m_=fbm(c.P/c.S*7,3);o=F[None]*(.72+.55*m_)[:,None]*(.85+.3*g)[:,None];s=np.sin(v*PI*k*2);x=(u*2-1)/.42
        w=abs(x-.62*np.sin(v*PI*k*2));r=np.hypot((x+.55*np.sign(np.cos(v*PI*k*2)))/.8,(((v*k*2)%1)-.5)*1.9);cur=np.maximum(sm(.2,.08,w)*sm(1.02,.95,abs(x)),np.maximum(sm(.1,.04,abs(r-.52)),sm(.16,.1,r)));o=mix(o,D_[None],np.maximum(sm(.36,.15,w),sm(.2,.1,abs(r-.52)))*sm(1.25,1.,abs(x))*.6);o=mix(o,Q[None]*(.75+.4*g)[:,None],cur*(U<.5))
        o=mix(o,D_[None]*.6,sm(.52,.55,U)*sm(.63,.6,U));o=mix(o,E_[None]*(.7+.4*g)[:,None],sm(.55,.575,U)*sm(.62,.6,U)*lines)
        o=mix(o,D_[None]*.45,sm(1-side*1.35,1-side*1.1,U));o=mix(o,E_[None]*(.65+.5*g+.25*sm(1-side*.7,1-side*.4,U)*sm(1,1-side*.3,U))[:,None],sm(1-side,1-side*.85,U))
        if foot:
            z=(v-(1-foot))/foot;on=sm(0,.05,z);p=E_[None]*(.45+.5*g)[:,None];ci=np.hypot(((u*3)%1-.5)*1.,(z-.5)*.9);p=mix(p,E_[None]*1.25,np.maximum(sm(.06,.02,abs(ci-.32)),sm(.13,.08,ci))*.9);p=mix(p,D_[None]*.5,np.maximum(sm(.05,.02,abs(ci-.4)),sm(.04,.02,abs(ci-.22)))*.8);p=mix(p,E_[None]*1.3,sm(.12,.05,np.minimum(z,1-z)));o=mix(o,p,on)
        return clip(o,0,1)
    return f
def orb(hot='d8ffff',mid='38c0e8',edge='0c5878',dark=None):
    """a light set in metal: white in the middle, its colour to the rim (a `ball`, looking out)"""
    h,a,e=map(rgb,(hot,mid,edge))
    def f(c):r=np.hypot(c.L[:,0],c.L[:,1]);o=mix(h[None],a[None],sm(.35,.8,r));return mix(o,e[None],sm(.8,1,r))
    return f
def banded_(rows,g=.0):
    """paint in bands down a sheet: [(how far down it ends, a paint or colour), ...]; a dark line at each join"""
    L=[(e,p if callable(p) else flat(p)) for e,p in rows]
    def f(c):
        v=c.uv[:,1];o=np.zeros((len(v),3));a=0.
        for e,p in L:
            m=(v>=a)&(v<=e+1e-6)
            if m.any():o[m]=p(C(**{k:(b[m] if isinstance(b,np.ndarray) and len(b)==len(v) else b) for k,b in c.__dict__.items()}))
            if e<1:o=mix(o,o*.3,sm(.014,.004,abs(v-e)))
            a=e
        return o
    return f
def ridge(a,dark):
    """a raised band of bright metal, chipped"""
    a,d=rgb(a),rgb(dark);return lambda c:mix(a[None]*1.25,d[None],sm(.35,.7,fbm(c.P/c.S*V(60,20,60),2)*.7+.35*(1-c.N[:,1]*.8)*.6))
def lit(c,col,at,r,hue,k=.5):
    """light falling on what's by a glowing thing"""
    d=np.linalg.norm(c.P-V(*at),axis=1);q=c.P*V(-1,1,1);d=np.minimum(d,np.linalg.norm(q-V(*at),axis=1));return clip(col+rgb(hue)[None]*(k*np.exp(-(d/r)**2))[:,None],0,1)
def torn(c,col,mat,t,at,way,hue,l=.05,n=9,ang=None,k=.9):
    """a ragged edge of coloured cloth or stain past `at` along the measure `t`, `way` 1 or -1"""
    a=ang if ang is not None else np.arctan2(c.P[:,0],c.P[:,2]);z=.5+.5*np.sin(a*n)*np.cos(a*n*.37+1)+.35*(fbm(c.P*22,2)-.5);d=(t-at)*way;w=c.m(mat) if isinstance(mat,str) else c.m(*mat);h=rgb(hue)[None]*(.7+.5*fbm(c.P*30,2))[:,None];return mix(col,h,w*sm(l*(.35+.9*z),l*(.2+.9*z),d)*(d>-.09)*k)
def strands(a,dark,lite,n=9,twist=0.):
    """hair on a tube or sheet: fine locks lying along it, dark between"""
    a,d,l=map(rgb,(a,dark,lite))
    def f(c):
        u,v=c.uv.T;s=u*n+twist*v+.6*np.sin(v*3);q=abs(s-np.floor(s)-.5)*2;g=fbm(np.stack([u*n*5,v*3,u*0],-1),2);o=mix(a[None],l[None],sm(.5,.0,q)*(.3+.9*g));o=mix(o,d[None],sm(.72,1.,q)*.9);return o*(.7+.5*sm(0,.25,v)*(1-.25*sm(.7,1,v))+.2*(g-.5))[:,None]
    return f
def lock(m,b,mat,pts,w,n=3,flat=.55,both=False,sm_=2,tip=.12,up=(0,0,1)):
    L=len(pts);R=[w*(.75+.5*np.sin(min(1,i/(L-1)*1.4)*PI*.6)) for i in range(L)];R[-1]=w*tip;m.tube(b,mat,pts,R,n=n,flat=flat,both=both,smooth=sm_,up=up)
def plait(m,b,mat,pts,r,band=None,at=(.7,),both=False,n=5,tail=True):
    """a braid down through the points, its bands"""
    P=curve(np.array(pts,float),3);L=len(P);R=[r*(1-.35*i/(L-1))*(1+.16*np.cos(i*PI)) for i in range(L)]
    if tail:R[-1]=r*.1;R[-2]=r*.6
    m.tube(b,mat,P,R,n=n,smooth=1,both=both)
    for t in at:
        i=min(L-2,int(t*(L-1)));d=nrm(P[i+1]-P[i])
        if band:m.tube(b,band,[P[i]-d*r*.4,P[i]+d*r*.4],[R[i]*1.25,R[i]*1.25],n=n,smooth=1,both=both)
def helmhead(p,s):return lambda x,y,z:p(x,y,z)
def count_(m,show=False):
    d=sum(len(h['f']) for h in m.hard);print(m.name,'hard',d,'soft',m.tris,'all',d+m.tris);L={}
    for h in m.hard:L.setdefault((h['part'].replace('.R','.*').replace('.L','.*').replace('.l','.*').replace('.r','.*'),h['m']),[]).append(len(h['f']))
    if show or os.environ.get('CT'):print(' '.join(f'{a}/{b}:{sum(v)}x{len(v)}' for (a,b),v in sorted(L.items(),key=lambda x:-sum(x[1]))))
def steelhue(c,col,mats,hue,k=.3):return mix(col,col*rgb(hue)[None]*2,c.m(*mats)*k)
