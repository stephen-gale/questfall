from mould import *
# What this family of beasts, naga and sea folk share: hands, claws, teeth, chased metal, belly plates
def sub(c,k):return C(**{a:(b[k] if isinstance(b,np.ndarray) and len(b)==len(c.P) else b) for a,b in c.__dict__.items()})
def chased(a,dark,lit=None,k=5.,n=3.2):
    """metal chased all over with curling lines, worn bright between"""
    a=rgb(a);d=rgb(dark);l=clip(a*1.5+.06,0,1) if lit is None else rgb(lit)
    def f(c):
        q=c.P/c.S*k;w=fbm(q*V(1,1.9,1)*n+3,2);z=abs((w*9)%1-.5)*2;g=fbm(q*V(14,3,14)+5,3);b=fbm(q*1.3+9,2);o=mix(a[None],d[None],clip(sm(.42,.12,z)*.6+(g-.4)*1.3+(b-.5)*1.2,0,1));o=mix(o,l[None],sm(.6,.95,z)*sm(.45,.7,1-g)*.8)
        e=np.minimum(c.uv[:,1],1-c.uv[:,1]);return mix(o,l[None],sm(.1,.03,e)*.7*(c.uv.ptp()>0 if hasattr(c.uv,'ptp') else 1))
    return f
def horn(a,dark,tip=None):
    """a horn or spine, dark-rooted, grooved along; `tip` its point's colour"""
    a=rgb(a);d=rgb(dark);t=a if tip is None else rgb(tip)
    def f(c):
        v=c.uv[:,1];g=fbm(c.P/c.S*V(70,14,70),2);o=mix(d[None],a[None],clip(sm(0,.6,v)+.5*(g-.5),0,1));return mix(o,t[None],sm(.55,.95,v))
    return f
def web(a,rib,edge=None,base=None,n=5,at=.35,gem=None):
    """a fin's skin between `n` spines: streaked root to rim; `base` its colour by the root"""
    a=rgb(a);r=rgb(rib);e=a*.45 if edge is None else rgb(edge);b=a if base is None else rgb(base)
    def f(c):
        u,v=c.uv.T;s=u*n;g=abs((s+.5)%1-.5)*2;m=fbm(np.stack([u*n*9,v*2.2,u*0],-1),3);o=mix(b[None],a[None],sm(at-.3,at+.25,v+.25*(m-.5)));w=fbm(np.stack([u*n*34,v*1.6,u*0+5],-1),2);o=o*(.35+.8*m+.55*w)[:,None];o=mix(o,r[None],sm(.3,.05,g)*.85);return mix(o,e[None],sm(.8,1,v)*.7)
    return f
def bandsof(c,s,a,d,k,n,point=.3,cx=0):
    """belly plates: bands along `s` (how far down), each a wide v, `a` with a dark shadow `d` under its lip"""
    z=s*n-abs(c.P[:,0]-cx)*n*point;f=z-np.floor(z);st=fbm(c.P/c.S*V(55,4,55),2);o=rgb(a)[None]*(.78+.5*st)[:,None];return mix(o,rgb(d)[None],clip(sm(.55,.98,f)+.8*sm(.1,0,f),0,1)*.9)
def frame(d,n):d=nrm(V(*d));n=V(*n);n=nrm(n-d*(n@d));return d,n,np.cross(n,d)
def hand(m,b,w,d,palm,s=1.,skin='skin',claw='claw',webm=None,fingers=3,both=True,curl=.35,long=1.,thumb=1,fat=1.):
    """an open hand: wrist, which way it points, which way its palm faces; long clawed fingers, webbed if `webm`"""
    d,n,u=frame(d,palm);w=V(*w);tip=[];x=both and b[-1]!='*';half=.045*s*fat
    m.cap(b,skin,w-d*.02*s,w+d*.1*s,.045*s*fat,.062*s*fat,both=x,flat=(*n,.62))
    for i in range(fingers):
        k=(i-(fingers-1)/2)*(2/(fingers-1));p=w+d*.13*s+u*k*half;q=p+d*.12*s*long+u*k*.045*s-n*0;r=q+d*.1*s*long+n*curl*.09*s+u*k*.025*s;t=r+d*.09*s*long+n*curl*.14*s
        m.tube(b,skin,[p-d*.05*s,q,r],[.028*s*fat,.024*s*fat,.018*s*fat],n=5,smooth=1,both=x,cap=False);m.tube(b,claw,[r-d*.02*s,r+(t-r)*.5-n*.01*s,t],[.021*s*fat,.015*s*fat,.002],n=4,smooth=1,both=x,cap=False);tip.append((p,q,r))
    if thumb:p=w+d*.05*s-u*.04*s*fat;q=p+(d*.5-u*.8+n*.3)*.09*s;r=q+(d*.8-u*.3+n*.5)*.08*s;t=r+(d*.9+n*.6)*.06*s;m.tube(b,skin,[p,q,r],[.03*s*fat,.024*s*fat,.018*s*fat],n=5,smooth=1,both=x,cap=False);m.tube(b,claw,[r-(r-q)*.2,t],[.019*s*fat,.002],n=4,smooth=1,both=x,cap=False)
    if webm:
        for a,c in zip(tip,tip[1:]):m.sheet(b,webm,[[a[0],c[0]],[a[1],(a[1]+c[1])/2-d*.03*s,c[1]][::2],[a[2],c[2]]],step=(2,2),thick=.001,rim=lambda z:.72+.28*(2*z-1)**2,both=x)
def teeth(m,b,pts,way,n,h,r,paint='tooth',jag=.3,out=(0,0,0),seed=0):
    """a row of `n` teeth along a line of places, pointing `way`"""
    P=curve(np.array(pts,float),None,n);w=nrm(V(*way));R=np.random.RandomState(seed)
    for i,p in enumerate(P):k=h*(1-jag+2*jag*R.rand());m.tube(b,paint,[p-w*h*.25,p+w*k*.5+V(*out)*.5,p+w*k+V(*out)],[r,r*.75,r*.1],n=4,smooth=1,cap=False)
def spike(m,b,at,to,r,paint='horn',n=6,bend=(0,0,0),both=False,smooth=2):
    at=V(*at);to=V(*to);m.tube(b,paint,[at-to*.12,at+to*.45+V(*bend),at+to],[r,r*.66,r*.06],n=n,smooth=smooth,both=both,cap=False)
def ring(at,way,rx,rz=None,n=14,up=(0,0,1),wob=0.,a0=0,a1=360):
    """places round a limb: centre, axis, half widths"""
    d,f,s=frame(way,up);rz=rx if rz is None else rz;return[V(*at)+s*np.sin(a)*rx+f*np.cos(a)*rz+d*wob*np.sin(3*a) for a in np.radians(np.linspace(a0,a1,n))]
def cuff(m,b,p,q,r0,r1,paint,flare=0.,up=(0,0,1),squash=1.,n=12,both=False,rows=3,thick=.02):
    """a sleeve of metal round a limb, from p to q"""
    p,q=V(*p),V(*q);d=q-p;R=[]
    for i in range(rows):t=i/(rows-1);k=r0+(r1-r0)*t+flare*(2*t-1)**2;R.append(ring(p+d*t,d,k,k*squash,n+1,up))
    m.sheet(b,paint,R,step=(n,rows*1),thick=thick,both=both)
def way(P,pts,back=(0,1,0)):
    """how far along a line through places each point is, its angle round it (0 on its back, pi under it), and how far off"""
    Q=curve(np.array(pts,float),14);d=np.full(len(P),9e9);s=np.zeros(len(P));a=np.zeros(len(P));L=0;bk=V(*back) if not callable(back) else None
    for p,q in zip(Q[:-1],Q[1:]):
        ab=q-p;l=np.linalg.norm(ab);h=clip((P-p)@ab/(l*l+1e-12),0,1);w=P-p-h[:,None]*ab;e=np.linalg.norm(w,axis=1);n=e<d;t=ab/(l+1e-9);b=nrm(bk-t*(bk@t)) if bk is not None else back(p,t);x=np.cross(b,t);s=np.where(n,L+h*l,s);a=np.where(n,np.arctan2(w@x,w@b),a);d=np.where(n,e,d);L+=l
    return s,a,d
def lattice(s,x,n,lo,hi,edge,P,k=1.):
    """overlapping scales in rows: `s` along, `x` across (both in units), n of them a unit"""
    r=s*n*1.1;row=np.floor(r);y=r-row;z=x*n+.5*(row%2);i=np.floor(z);u=z-i-.5;arc=y-(1-1.7*u*u);g=_h2(row,i);o=mix(rgb(lo)[None],rgb(hi)[None],clip(.25+.65*g+.35*(fbm(P*V(9,9,9)*n*.12)-.5)*2,0,1));o=o*(.72+.5*sm(.1,.75,y))[:,None];return mix(o,rgb(edge)[None],k*sm(-.3,-.02,arc)*.85)
def _h2(a,b):
    q=np.sin(a*127.1+b*311.7)*43758.5453;return q-np.floor(q)
def sway(m,b,turn,times=1,lag=0.):
    """a joint of our own swung, but only while standing or running (each move it's in weighs)"""
    m.sway(b,turn,times,lag,tuple(a['name'] for a in m.G.g['animations'] if any(w in a['name'] for w in('Idle','Run','Walk','Fly')) and 'Hit' not in a['name']))
def fin(m,b,bases,tips,webm='fin',spinem='spike',deep=.35,reach=.78,r=.022,n=None,bend=0.,both=False,step=3,thick=.0012,spines=True):
    """a fan of spines with skin scalloped between them; `deep` how far the skin sinks between two, `reach` how far up the spines it goes"""
    A=[V(*q) for q in bases];B=[V(*q) for q in tips];k=len(A);M=[a*.5+q*.5+V(0,0,0)+bend*nrm(np.cross(q-a,(1,.001,0)))*np.linalg.norm(q-a) for a,q in zip(A,B)]
    m.sheet(b,webm,[A,M,[a+(q-a)*reach*1.0 for a,q in zip(A,B)]],step=((k-1)*step,3),thick=thick,both=both,rim=lambda u:1-deep*(1-abs(((u*(k-1))%1)-.5)*2)**.6-.05*np.sin(u*61+k))
    if spines:
        for a,c,q in zip(A,M,B):m.tube(b,spinem,[a-(q-a)*.05,c,q],[r,r*.72,r*.06],n=4,smooth=1,both=both,cap=False)
def skirt(P,lo,hi):return sm(lo,hi,P)
def wavy(m,b,at,to,r,paint='horn',amp=.12,side=(1,0,0),n=5,both=False,smooth=2):
    """a horn or spike that goes to its tip in an s"""
    a,q=V(*at),V(*to);d=q-a;L=np.linalg.norm(d);w=nrm(V(*side)-d*(V(*side)@d)/(L*L))*L*amp;m.tube(b,paint,[a-d*.06,a+d*.28+w,a+d*.55+w*.15,a+d*.78-w*.55,q],[r*1.05,r*.9,r*.66,r*.42,r*.04],n=n,smooth=smooth,both=both,cap=False)
def banded(a,d,tip,n=9,k=.8):
    """a horn ringed light and dark, dark at the tip"""
    a,d,t=rgb(a),rgb(d),rgb(tip)
    def f(c):
        v=c.uv[:,1];g=fbm(c.P/c.S*V(60,20,60),2);o=mix(a[None],d[None],sm(.35,.75,.5+.5*np.sin(v*n*2*PI+g*2))*k);o=o*(.7+.6*g)[:,None];return mix(o,t[None],sm(.68,.95,v))
    return f
def feather(m,b,at,to,w,paint,face=(0,0,1),both=False,bend=(0,0,0),step=(2,4),thick=.0012):
    """one broad feather or leaf, pointed at both ends"""
    a,q=V(*at),V(*to);d=q-a;x=nrm(np.cross(d,V(*face)));M=lambda t,k:[a+d*t+V(*bend)*4*t*(1-t)+x*w*k*s_-nrm(V(*face))*abs(s_)*w*k*.35 for s_ in(-1,0,1)]
    m.sheet(b,paint,[M(0,.35),M(.3,.9),M(.6,1.),M(.85,.5),M(1,.03)],step=step,thick=thick,both=both)
def paw(m,b,skin,claw,c,s,toes=3,z=.2,both=False,fwd=(0,0,1),h=.6):
    """a foot flat on the ground: its sole's middle `c`, size `s`, claws forward"""
    c=V(*c);f=nrm(V(*fwd));x=np.cross((0,1,0),f);m.ell(b,skin,c+(0,h*s*.45,0),(s*.62,s*h*.55,s*.72),both=both)
    for i in range(toes):
        k=(i-(toes-1)/2)*(1.5/max(1,toes-1));t=c+f*s*(.62-.12*abs(k))+x*k*s*.52;d=nrm(f+x*k*.45);m.ell(b,skin,t+(0,s*.2,0),(s*.24,s*.22,s*.32),both=both);m.tube(b,claw,[t+d*s*.16+(0,s*.27,0),t+d*s*.46+(0,s*.26,0),t+d*s*.8+(0,s*.02,0)],[s*.165,s*.13,s*.01],n=5,smooth=1,both=both,cap=False)
def flames(m,b,at,w,h,n=3,paint='flame',seed=0,both=False,dirs=None):
    """tongues of fire: thin leaves of light crossing one another"""
    R=np.random.RandomState(seed);at=V(*at)
    for i in range(n):
        a=PI*i/n+R.rand()*.5;x=V(np.cos(a),0,np.sin(a));hh=h*(.75+.5*R.rand());j=(R.rand(3)-.5)*w*.7;j[1]=0;ln=(R.rand()-.5)*w*.5
        m.sheet(b,paint,[[at+j-x*w*.42,at+j,at+j+x*w*.42],[at+j-x*w*.5+(0,hh*.4,0),at+j+(0,hh*.4,0),at+j+x*w*.5+(0,hh*.4,0)],[at+j-x*w*.18+x*ln+(0,hh,0),at+j+x*ln+(0,hh,0),at+j+x*w*.18+x*ln+(0,hh,0)]],step=(2,4),thick=.001,both=both)
def chainlinks(m,b,a,q,n,r,paint,t=.3):
    a,q=V(*a),V(*q);d=nrm(q-a);L=np.linalg.norm(q-a)/n;x=nrm(np.cross(d,(.3,.1,1)));y=np.cross(d,x)
    for i in range(n):
        c=a+(q-a)*(i+.5)/n;w=x if i%2 else y;m.tube(b,paint,[c+d*L*.72*np.cos(u)+w*r*np.sin(u) for u in np.linspace(0,2*PI,7)],r*t,n=4,smooth=1,cap=False)
def strands(P,way,f=20.,g=4.,wob=1.,seed=0.):
    """0 to 1: hair lying along `way` (one direction, or one a point), `f` hairs across a unit"""
    d=nrm(np.broadcast_to(np.asarray(way,float),P.shape));a=(P*d).sum(1,keepdims=True);q=P-d*a;return fbm(q*f+d*a*g+seed+wob*fbm(P*1.7+seed,2)[:,None]*3,3)
def pelt(P,way,a,d,l=None,f=20.,g=4.,k=1.):
    """fur by hand: dark between the locks, lit tips"""
    w=strands(P,way,f,g);z=abs((w*8)%1-.5)*2;a=rgb(a);d=rgb(d);l=clip(a*1.45+.03,0,1) if l is None else rgb(l);o=mix(d[None],a[None],sm(.3,.62,w));o=mix(o,l[None],sm(.55,.95,z)*sm(.42,.7,w)*.6*k);return mix(o,d[None]*.6,sm(.22,0,z)*.55*k)
