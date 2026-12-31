from mould import *
from types import SimpleNamespace as NS
# The demons' common words: a body on the KayKit rig (its arms out along x), muscles painted, plates, hems, wings, faces. No boss of its own.
def taller(m,d,knee=.5):
    """longer legs: his hips lifted by d with all above them, his knees by a share of it"""
    m.shift({'hips':(0,d,0),'lowerleg.*':(0,-d*(1-knee),0),'foot.*':(0,-d*knee,0)})
def rig(m):
    a=m.at_;r=NS(S=a('upperarm.l'),E=a('lowerarm.l'),W=a('wrist.l'),A=a('hand.l'),G=a('handslot.l'),T=a('upperleg.l'),K=a('lowerleg.l'),F=a('foot.l'),H=a('head'),hy=a('hips')[1],cy=a('chest')[1]);r.w=r.S[0];r.u=r.S[1]-r.hy;return r
def torso(m,s='skin',w=1.,waist=.62,deep=1.,belly=0.,seat='skin',pec=1.):
    r=rig(m);W=r.w*w;u=r.u;hy=r.hy;z=r.S[2]*.6
    m.ell('hips',seat,(0,hy+.0*u,0),(W*.63,.19*u,W*.47*deep));m.ell('spine',s,(0,hy+.3*u,.01),(W*waist,.3*u,W*.43*deep+belly*.3))
    if belly:m.ell('spine',s,(0,hy+.28*u,.02+belly*.6),(W*(waist+belly*.3),.36*u,W*.5+belly*.5))
    m.ell('chest',s,(0,hy+.7*u,z-.03),(W*.9,.36*u,W*.6*deep));m.ell('chest',s,(W*.43,hy+.84*u,z+W*.36*deep),(W*.46,.19*u,W*.27*pec),(-8,12,-8),both=True)
    m.ell('chest',s,(W*.62,hy+.62*u,z-W*.22),(W*.36,.3*u,W*.32),(0,0,-14),both=True);m.cap('chest',s,(W*.18,hy+1.13*u,z-W*.12),(W*.92,hy+1.04*u,z-W*.08),W*.24,W*.27,both=True)
    m.cap('chest',s,(0,hy+1.0*u,z-W*.1),r.H+(0,.1*u,0),W*.36,W*.27)
def arm(m,s='skin',k=1.,fore=None,delt=1.):
    r=rig(m);S,E,W=r.S,r.E,r.W;w=r.w*k;L=E[0]-S[0];fs=fore or s
    m.ell('upperarm.*',s,S+(.12*L,.02,0),(w*.42*delt,w*.38*delt,w*.4*delt));m.run('upperarm.*',s,[S+(.1*L,0,0),S+(.55*L,-.0,.01),E],[w*.3,w*.27,w*.215]);m.ell('upperarm.*',s,S+(.55*L,-.04*w,w*.12),(L*.32,w*.2,w*.22));m.ell('upperarm.*',s,S+(.5*L,.02,-w*.14),(L*.34,w*.19,w*.18))
    m.run('lowerarm.*',fs,[E,E+(.28*(W[0]-E[0]),0,.0),W],[w*.22,w*.27,w*.15])
def fingers(m,s='skin',claw='claw',k=1.,n=4,long=1.,curl=1.,thumb=True,cl=1.):
    """a hand: its palm, fingers curled downwards (that's inwards once his arm hangs), claws"""
    r=rig(m);A=r.A;t=r.w*k*.1;w=r.w*k;m.ell('hand.*',s,A+(w*.12,-.01,0),(w*.26,w*.13,w*.23))
    for i in range(n):
        q=(i-(n-1)/2)/(n/2);z=A[2]+q*w*.24;L=w*.3*long*(1-.18*abs(q));x=A[0]+w*.3;y=A[1];p=[V(x-w*.1,y,A[2]+q*w*.18),V(x+L*.45,y-.05*w*curl,z),V(x+L*.95,y-.24*w*curl,z*1.0),V(x+L*1.12,y-.24*w*curl-L*.45,z)]
        m.tube('hand.*',s,p,[t*1.05,t*.95,t*.8,t*.62],n=5,smooth=1)
        if claw:d=nrm(p[3]-p[2]+V(.15*L,0,0));m.tube('hand.*',claw,[p[3]-d*t*.4,p[3]+d*L*.32*cl,p[3]+d*L*.62*cl+V(-.12*L*cl,0,0)],[t*.62,t*.42,.003],n=4,smooth=1)
    if thumb:
        p=[A+(.02*w,0,w*.14),A+(w*.2,-.05*w,w*.38),A+(w*.4,-.2*w,w*.44)];m.tube('hand.*',s,p,[t*1.15,t,t*.7],n=5,smooth=1)
        if claw:m.tube('hand.*',claw,[p[2]-V(.05*w,-.03*w,0),p[2]+V(.1*w,-.1*w,-.01),p[2]+V(.16*w,-.24*w,-.03)*cl],[t*.65,t*.42,.003],n=4,smooth=1)
def fist(m,s='skin',k=1.):
    r=rig(m);A=r.A;w=r.w*k;G=r.G;m.ell('hand.*',s,A+(w*.14,-.0,0),(w*.26,w*.17,w*.24))
    for i in range(4):z=A[2]+(i-1.5)*w*.125;m.tube('hand.*',s,[(A[0]+w*.2,A[1]+w*.08,z),(G[0]+w*.1,A[1]+w*.04,z),(G[0]+w*.12,G[1]-w*.12,z),(G[0]-w*.06,G[1]-w*.17,z)],[w*.09,w*.1,w*.09,w*.07],n=5,smooth=1)
    m.tube('hand.*',s,[A+(.05*w,-.02*w,w*.18),A+(w*.24,-.16*w,w*.3),(G[0]+w*.04,G[1]-w*.2,A[2]+w*.12)],[w*.11,w*.1,w*.07],n=5,smooth=1)
def leg(m,s='skin',k=1.,shin=None,hock=.16,knee=.09,hoof='hoof',fk=1.,calf=1.,split=True):
    """a demon's leg: knee forward, hock back, a cloven hoof"""
    r=rig(m);T,K=r.T,r.K;w=r.w*k;x=T[0];sh=shin or s;H=K[1];kn=V(x,H+.03,knee);ho=V(x,H*.62,-hock);an=V(x,H*.3,-hock*.35)
    m.run('upperleg.*',s,[T+(-.02,-.02,0),(x+.01,H+(T[1]-H)*.5,knee*.55),kn],[w*.38,w*.37,w*.26]);m.ell('upperleg.*',s,(x,H+(T[1]-H)*.72,-w*.14),(w*.32,(T[1]-H)*.34,w*.28))
    m.run('lowerleg.*',sh,[kn,(x,H*.82,-hock*.25),ho],[w*.27,w*.3*calf,w*.2]);m.run('lowerleg.*',sh,[ho,an],[w*.2,w*.18])
    a=.15/.15*fk;q=.15*fk+.02
    if hoof:
        for d in((.075,-.075) if split else(0,)):m.cap('foot.*',hoof,(x+d*.5*fk,H*.26,-hock*.25),(x+d*fk,.06*fk,.1*fk),w*.19,w*.2 if split else w*.27)
    return NS(knee=kn,hock=ho,ankle=an,x=x)
def hoof(m,mat='hoof',k=1.,z=.03,h=.26,ln_=1.):
    """a cloven hoof, two hard halves flaring to the ground"""
    r=rig(m);x=r.T[0]
    for d in(1,-1):
        c=x+d*.062*k
        m.sheet('foot.*',mat,[[(c+.058*k*np.sin(a),h,z-.05*k+.085*k*np.cos(a)*(1.1 if np.cos(a)>0 else .9)) for a in np.linspace(0,2*PI,9)],[(c+d*.008+.068*k*np.sin(a),h*.5,z+.0*k+.12*k*np.cos(a)*(1.15 if np.cos(a)>0 else .9)) for a in np.linspace(0,2*PI,9)],[(c+d*.02*k+.082*k*np.sin(a),0.005,z+.03*k+.16*k*np.cos(a)*(1.35*ln_ if np.cos(a)>0 else .85)) for a in np.linspace(0,2*PI,9)]],step=(8,2),thick=.012)
def shell(m,bone,mat,a,b,ra,rb,span=(-180,180),up=(0,0,1),rim=None,step=(14,3),thick=.03,mid=None,both=False,flat=1.,**k):
    """a plate or hem bent round a limb from a to b; angle 0 at `up`; `mid` its radius halfway; `flat`: thinner across than along `up`; `rim(u)` cuts its far edge"""
    a,b=V(*a),V(*b);w=nrm(b-a);e=V(*up);e=nrm(e-w*(e@w));f=np.cross(w,e);R=[ra,(ra+rb)/2 if mid is None else mid,rb];A=np.radians(np.linspace(span[0],span[1],max(9,step[0]//2+1)))
    m.sheet(bone,mat,[[a+(b-a)*v+(e*np.cos(t)+f*np.sin(t)*flat)*q for t in A] for v,q in zip((0,.5,1),R)],both=both,thick=thick,step=step,rim=rim,**k)
def spike(m,b,mat,at,to,r,n=5,bend=(0,0,0),both=False,root=.15):
    at=V(*at);to=V(*to);m.tube(b,mat,[at-(to-at)*root,(at*.5+to*.5)+V(*bend),to],[r,r*.66,.004],n=n,smooth=1 if max(abs(V(*bend)))<1e-6 else 2,both=both)
def spikes(n,base=.6,k=1.):
    """a rim of n points"""
    return lambda u:base+(1-base)*(1-abs(((u*n)%1)-.5)*2)**k
def tatter(base=.8,seed=0,n=9):return lambda u:clip(base+(1-base)*(np.sin(u*n*6.3+seed)*.5+.5*np.sin(u*n*15.1+seed*2)),.1,1)
def ln(X,Y,pts,w):
    P=np.array(pts,float);d=np.full(len(X),9.)
    for a,b in zip(P[:-1],P[1:]):ab=b-a;h=clip(((X-a[0])*ab[0]+(Y-a[1])*ab[1])/(ab@ab+1e-12),0,1);d=np.minimum(d,np.hypot(X-a[0]-h*ab[0],Y-a[1]-h*ab[1]))
    return sm(w*1.35,w*.35,d)
def curls(U,V_,turn=1.6):
    """engraved scrolls, one a cell of 1 by 1, joined by stems"""
    i,j=np.floor(U),np.floor(V_);x,y=U-i-.5,V_-j-.5;s=np.where((i+j)%2>0,1,-1);r=np.hypot(x,y)+1e-6;th=np.arctan2(y*s,x)/(2*PI);w=abs(((r/.2-th)%1)-.5)*2;return np.maximum(sm(.42,.12,w)*sm(.46,.4,r),sm(.1,.03,abs(y-.42*np.sin(U*PI*2)*.8))*sm(.4,.46,r))
def plated(face,trim,dark=None,wu=.07,wv=.12,scroll=None,cells=(3,1.5),k=.45,top=True,worn=1.):
    """a plate on a sheet: a bright raised edge with a dark groove inside it, brushed and scratched, scrolls in `scroll` colour"""
    a,t=rgb(face),rgb(trim);d=a*.3 if dark is None else rgb(dark)
    def f(c):
        u,v=c.uv.T;q=c.P/c.S;e=np.minimum(np.minimum(u,1-u)/wu,np.minimum(v if top else 1,1-v)/wv) if wu else np.minimum(v if top else 1,1-v)/wv;g=fbm(q*V(50,9,50),2);m=fbm(q*6+9,3);o=mix(a[None],d[None],clip(sm(.38,.75,m)*k+(g-.45)*k*.6,0,1));s=abs(fbm(q*V(16,34,16)+5,2)-.5);o=o*(1.18-.4*v)[:,None]
        o=mix(o,clip(a*1.7+.08,0,1)[None],sm(.016,.0,s)*.4*worn)
        if scroll is not None:w=curls(u*cells[0],v*cells[1]);o=mix(o,d[None]*.7,curls(u*cells[0]+.05,v*cells[1]+.06)*.7);o=mix(o,rgb(scroll)[None]*(.8+.4*g)[:,None],w*.9)
        o=mix(o,d[None]*.5,sm(1.9,1.25,e));tt=t[None]*(.5+.6*sm(.0,.5,e)*sm(1.05,.55,e)+.25*g)[:,None];return mix(o,tt,sm(1.2,1.0,e))
    return f
def leather(a,dark=None,stitch=None):
    p=skinned(a,dark,pores=40,k=.5)
    def f(c):
        o=p(c);v=c.uv[:,1];e=np.minimum(v,1-v);o=o*(.75+.25*sm(0,.12,e))[:,None]
        if stitch is not None:o=mix(o,rgb(stitch)[None],sm(.035,.015,abs(e-.17))*sm(.2,.6,np.sin(c.uv[:,0]*110)))
        return o
    return f
def hair(a,lite=None,n=60):
    a=rgb(a);l=a*2.2+.03 if lite is None else rgb(lite)
    def f(c):
        q=c.P/c.S;s=fbm(q*V(n,4,n),2);o=mix(a[None],l[None],sm(.55,.8,s)*.7);return o*(.75+.5*fbm(q*V(24,6,24)+3,2))[:,None]
    return f
FRONT=[([(.05,.70),(.3,.60),(.72,.655),(.96,.84)],.028),([(0,1.0),(0,.05)],.02),([(.1,1.03),(.5,1.08),(.95,1.02)],.02),([(.03,.53),(.3,.545)],.016),([(.03,.40),(.29,.41)],.016),([(.03,.27),(.27,.28)],.016),([(.36,.58),(.34,.36),(.24,.1)],.02),([(.42,.55),(.66,.49)],.014),([(.42,.44),(.64,.38)],.014),([(.42,.34),(.6,.28)],.014),([(.6,.16),(.3,-.06)],.02)]
BACK=[([(0,1.15),(0,.0)],.03),([(.14,.96),(.24,.72),(.56,.63),(.84,.78)],.024),([(.1,.3),(.4,.46),(.82,.6)],.02),([(.12,.12),(.5,.16)],.014),([(.12,.2),(.12,.55)],.014),([(.2,1.0),(.75,.98)],.014)]
def flesh(m,mats,dark,lite,k=.75,front=FRONT,back=BACK,arms=True,legs=True,trunk=True,lines=True,bk=.55):
    """muscles drawn: dark in the furrows, light beside them; lit from above"""
    r=rig(m);D,Lt=rgb(dark),rgb(lite)
    def f(c,col):
        g=c.m(*mats);on=g>.01
        if not on.any():return col
        P=c.P;ax=abs(P[:,0]);X=ax/r.w;Y=(P[:,1]-r.hy)/r.u;N=c.N;d=np.zeros(len(P));l=d.copy()
        if trunk:
            t=(X<1.12)*(Y>-.2)*(Y<1.25)
            for side,L in((1,front),(-1,back)):
                z=sm(-.0,.35,N[:,2]*side)*t*(1 if side>0 else bk)
                for p,w in L:d=np.maximum(d,ln(X,Y,p,w)*z);l=np.maximum(l,ln(X,Y,[(a,b+w*2.6) for a,b in p],w*1.9)*z*.7)
        if arms:
            t=(ax-r.S[0])/(r.E[0]-r.S[0]);t=np.where(t>1,1+(ax-r.E[0])/(r.W[0]-r.E[0]),t);a=np.arctan2(P[:,1]-r.S[1],P[:,2]-r.S[2]);z=(t>.02)*(abs(P[:,1]-r.S[1])<r.w*.6)*(t<2.1)
            for p in([(.08,-1.1),(.42,-.25),(.62,.9),(.42,2.2),(.1,3.0)],[(.45,-.35),(.95,-.1)],[(.5,-2.6),(.95,-2.4)],[(1.05,.5),(1.5,.2),(1.95,.25)],[(1.02,1.7),(1.5,1.3),(1.95,1.35)],[(1.05,-1.0),(1.5,-.8),(1.95,-.9)],[(1.02,2.8),(1.6,2.6)]):
                q=[(x,y*.32) for x,y in p];d=np.maximum(d,ln(t,a*.32,q,.03)*z);l=np.maximum(l,ln(t,a*.32,[(x+.03,y+.075) for x,y in q],.05)*z*.7)
        if legs:
            t=(r.T[1]-P[:,1])/(r.T[1]-r.K[1]);a=np.arctan2(ax-r.T[0],P[:,2]+.02);z=(t>.12)*(t<1.8)*(Y<-.05)
            for p in([(.15,.9),(.6,.75),(.9,.45)],[(.2,-.5),(.65,-.45),(.9,-.3)],[(.25,2.2),(.85,2.4)],[(.93,-.6),(1.03,0),(.93,.6)],[(1.1,2.2),(1.45,2.9)],[(1.1,.5),(1.7,.3)]):
                q=[(x,y*.3) for x,y in p];d=np.maximum(d,ln(t,a*.3,q,.03)*z*.6);l=np.maximum(l,ln(t,a*.3,[(x+.02,y+.07) for x,y in q],.05)*z*.6)
        if not lines:d=d*0;l=l*0
        o=col*(.8+.34*sm(-.7,.8,N[:,1]))[:,None];o=mix(o,Lt[None],l*k*.55);o=mix(o,D[None],d*k);return mix(col,o,g)
    return f
def grade(m,lo=.62,hi=1.04,top=.55):
    """darker towards the ground, as WoW paints"""
    return lambda c,col:col*mix(lo,hi,sm(0,top,(c.P[:,1]-m.lo[1])/m.grain))[:,None] if False else col*(lo+(hi-lo)*sm(0,top,(c.P[:,1]-m.lo[1])/m.grain))[:,None]
def face(m,C,s,skin='skin',jaw=1.,brow=1.,nose=1.,ear=(.62,.28,-.25),eyes='glow',lip=None,gaunt=1.,look=0.,eye_r=1.,earw=.17,neck=True,cranium=1.):
    """a demon's (or an elf's) head about s tall, its middle at C: sculpted, its eyes set, its ears"""
    C=V(*C);p=lambda x,y,z:C+V(x,y,z)*s
    m.skin(.02*s/.45,1.,'head');b='head'
    m.ell(b,skin,p(0,.15,-.06),V(.325,.35*cranium,.39)*s);m.ell(b,skin,p(0,-.08,.1),V(.265,.31,.275)*s);m.ell(b,skin,p(0,-.3,.16),V(.2*jaw,.14,.2)*s);m.ell(b,skin,p(0,-.42,.27),V(.1*jaw,.075,.085)*s)
    m.cap(b,skin,p(.045,.045,.355),p(.235,.115,.255),.052*s*brow,.045*s*brow,both=True);m.cap(b,skin,p(0,.05,.365),p(0,-.11,.45),.036*s*nose,.058*s*nose);m.ell(b,skin,p(.045,-.125,.4),V(.035,.03,.04)*s*nose,both=True)
    m.ell(b,skin,p(.175,-.1,.265),V(.085*gaunt,.06,.09)*s,both=True);m.ell(b,skin,p(.125,-.012,.4),V(.075,.042,.05)*s,both=True,cut=True);m.ell(b,skin,p(0,-.235,.345),V(.1,.028,.045)*s);m.ell(b,skin,p(0,-.295,.335),V(.08,.03,.045)*s)
    if eyes:m.ball(b,eyes,p(.128,-.006,.352),V(.066*eye_r,.032*eye_r,.034)*s,rot=(0,22,16),both=True,n=6)
    if ear:
        x,y,z=ear;r=p(.29,-.0,-.0);m.sheet(b,skin,[[r+V(-.02,earw*.6,.03)*s,r+V(.02,0,.05)*s,r+V(-.02,-earw*.6,.03)*s],[r+V(x*.5,y*.55+earw*.55,z*.5)*s,r+V(x*.5,y*.45,z*.45+.05)*s,r+V(x*.42,y*.25-earw*.35,z*.4)*s],[r+V(x,y,z)*s,r+V(x,y-.01,z)*s,r+V(x*.99,y-.02,z)*s]],both=True,thick=.045*s,step=(4,4))
    return p
def faced(m,p,s,mats,dark,lite,lips=None,k=.85,socket=None,age=1.,brows=None,over=()):
    """what's painted on it: sockets, brows, the nose's sides, a mouth, cheeks. `over`: more lines of his own, (points (x,y), width, colour), in heads from its middle"""
    D,Lt=rgb(dark),rgb(lite);so=D if socket is None else rgb(socket);o=p(0,0,0)
    def f(c,col):
        g=c.m(*mats)*(c.P[:,2]>p(0,0,.02)[2])*(c.P[:,1]>p(0,-.6,0)[1])*(abs(c.P[:,0])<.45*s)*sm(-.1,.25,c.N[:,2])
        if g.max()<=0:return col
        X=abs(c.P[:,0]-o[0])/s;Y=(c.P[:,1]-o[1])/s;L=lambda q,w:ln(X,Y,q,w)*g;S=lambda x,y,a,b:sm(1.25,.4,np.hypot((X-x)/a,(Y-y)/b))*g
        col=mix(col,Lt[None],k*.55*np.maximum.reduce([S(0,-.01,.035,.15),S(.19,-.1,.07,.045)*.6,S(0,.25,.15,.09)*.6,S(0,-.42,.07,.04)*.8,S(.14,.075,.1,.022)]))
        col=mix(col,so[None],k*np.maximum(S(.125,-.012,.1,.06),S(.045,-.03,.02,.05)*.7));col=mix(col,(D if brows is None else rgb(brows))[None],k*.85*L([(.03,.03),(.12,.075),(.27,.13)],.018 if brows is None else .03));col=mix(col,D[None],k*.75*L([(.06,-.13),(.12,-.2),(.15,-.33)],.013)*age);col=mix(col,D[None],k*.6*L([(.0,-.165),(.045,-.16),(.08,-.125)],.016))
        col=mix(col,D[None],k*.35*S(.21,-.24,.05,.09));col=mix(col,D[None],k*.6*np.maximum(L([(0,.16),(.09,.175),(.17,.2)],.009),L([(0,.24),(.12,.25)],.009))*age);col=mix(col,D[None],k*.7*L([(.02,.03),(.028,.12)],.01))
        if lips is not None:col=mix(col,rgb(lips)[None],k*np.maximum(S(0,-.235,.095,.022),S(0,-.295,.08,.026)))
        col=mix(col,D[None]*.4,L([(0,-.262),(.06,-.26),(.115,-.278)],.013));col=mix(col,D[None],k*.5*L([(.03,-.345),(.07,-.34)],.014))
        for q,w,h in over:col=mix(col,rgb(h)[None],L(q,w))
        return col
    return f
def scalp(p,s,mats,h,edge,back=.1):
    """hair painted on a head above a line: `edge` [(x,y)...] at the front, down to `back` behind"""
    h=h if callable(h) else hair(h);o=p(0,0,0);E=np.array(edge,float)
    def f(c,col):
        X=abs(c.P[:,0]-o[0])/s;Y=(c.P[:,1]-o[1])/s;Z=(c.P[:,2]-o[2])/s;g=c.m(*mats)*(Y>-.6)*(X<.46);y=np.interp(X,E[:,0],E[:,1]);y=np.where(Z<back,-.6 if back>-9 else y,y);return mix(col,h(c),g*sm(-.015,.015,Y-y))
    return f
def webbed(a,dark,thin,n=4,edge='0c0606'):
    """a wing's skin: streaked from wrist to rim, darker by each finger, black at its torn edge"""
    a,d,t,e=map(rgb,(a,dark,thin,edge))
    def f(c):
        u,v=c.uv.T;s=u*n;g=1-abs(s-np.floor(s)-.5)*2;z=v*0;q=fbm(np.stack([u*n*22,v*2.2,z],-1),2);b=fbm(np.stack([u*n*2.5,v*3,z+5],-1),3);o=mix(a[None],t[None],clip(g*sm(.05,.7,v)*(.35+.9*b),0,1));o=o*(.72+.56*q)[:,None];o=mix(o,d[None],clip(1-1.6*g,0,1)*.8);o=mix(o,d[None],sm(.3,0,v)*.75);return mix(o,e[None],sm(.86,1,v+.08*(q-.5)))
    return f
def wing(m,fing,arm,r=.05,skin='bone_',mem='mem',bone='wing.*',scal=.2,tat=.08,claw='claw',claws=(),seg=5,low=6,k=1.,tipc=None,first=0.,tn=4):
    """a pair of wings: `arm` its limb's points and radii from the shoulder to the wrist; `fing` each finger's points from the wrist out, the last the edge by his body; the skin between them scalloped and torn"""
    F=np.array([curve(np.array(f,float),None,low+1) for f in fing]);nf=len(fing);A=np.array([q[:3] for q in arm]);m.tube(bone,skin,A,[q[3] for q in arm],n=7,smooth=2)
    G=F.transpose(1,0,2).copy();G[0]=G[0]*.97+G[1]*.03
    def rim(u):s=u*(nf-1);g=1-abs(s-np.floor(s)-.5)*2;return clip(1-scal*g**.7-tat*g**.3*(.5+.5*np.sin(u*131+1)*np.sin(u*47)),.1,1)
    m.sheet(bone,mem,G,thick=.012,step=(seg*(nf-1),low),rim=rim)
    for i,q in enumerate(fing):
        L=len(q);R=np.linspace(1,.22,L)*r*(1-.05*i);m.tube(bone,skin,q,R,n=tn,smooth=2 if L<5 else 1)
        if tipc and i<nf-(1 if first else 0):a,b=V(*q[-2]),V(*q[-1]);d=nrm(b-a);m.tube(bone,tipc,[b-d*.02,b+d*.1*k,b+d*.24*k],[r*.3,r*.24,.003],n=5,smooth=1)
    for a,b,q,z in claws:spike(m,bone,claw,a,b,q,bend=z)
def ring(m,b,mat,c,rx,rz,r,axis='y',n=4,flat=1.,wave=0.,seg=12,both=False,tilt=0.):
    A=np.linspace(0,2*PI,seg+1);c=V(*c);pts=[c+(V(np.sin(a)*rx,wave*np.cos(a*5)+tilt*np.cos(a),np.cos(a)*rz) if axis=='y' else V(wave*np.cos(a*3),np.cos(a)*rx,np.sin(a)*rz)) for a in A];m.tube(b,mat,pts,r,n=n,smooth=1,cap=False,flat=flat,both=both,up=(0,1,0) if axis=='y' and flat==1 else((0,0,1) if axis=='y' else(1,0,0)))
def skull(m,b,at,w,k,up=(0,1,0),mat='bone',pit='pit',n=7):
    w=nrm(V(*w));at=V(*at);up=V(*up);up=nrm(up-w*(up@w));r=np.cross(up,w);m.ball(b,mat,at,V(.066,.07,.058)*k,look=w,n=n);m.ball(b,mat,at-up*.062*k+w*.018*k,V(.042,.036,.04)*k,look=w,n=n-2)
    for q in(1,-1):m.ball(b,pit,at+w*.046*k+r*q*.028*k-up*.01*k,V(.021,.023,.02)*k,look=w,n=4)
def piped(m,mat,front,back,trim,w=.03,k=1.,dark='060a0a'):
    """raised piping drawn on a body's armour: lines in the trunk's own measure (x of his shoulders, y from hips 0 to shoulders 1)"""
    r=rig(m);t,d=rgb(trim),rgb(dark)
    def f(c,col):
        g=c.m(*(mat if isinstance(mat,tuple) else(mat,)));X=abs(c.P[:,0])/r.w;Y=(c.P[:,1]-r.hy)/r.u;on=(X<1.3)*(Y>-.6)*(Y<1.5)*g
        for side,L in((1,front),(-1,back)):
            z=sm(-.05,.15,c.N[:,2]*side)*on
            for q,k_ in L:a=ln(X,Y,q,w*k_*1.9)*z;col=mix(col,d[None],a*.75);b=ln(X,Y,[(x,y+.006) for x,y in q],w*k_)*z;col=mix(col,t[None]*(.55+.5*fbm(c.P*14))[:,None],b);col=mix(col,clip(t*1.2,0,1)[None],ln(X,Y,[(x,y+w*k_*.3) for x,y in q],w*k_*.3)*z*.7)
        return col
    return f
def greave(m,mat,l,top=.5,bot=.2,r1=.17,r2=.17,span=(-115,115),z1=.02,z2=-.04,rim=None,bone='lowerleg.*',**k):
    x=l.x;shell(m,bone,mat,(x,bot,z2),(x,top,z1),r2,r1,span=span,rim=rim,**k)
def flap(m,mat,y,w,L,z,n=3,sway=0,rim=None,w2=None,bone='hips',x0=0.,out=.06,step=(6,4),thick=.02):
    """a hanging strip of cloth before (z > 0) or behind"""
    w2=w if w2 is None else w2;m.sheet(bone,mat,[[(x0+a*(w+(w2-w)*v),y-L*v,z*(1-.05*abs(a))+np.sign(z)*(out*np.sin(v*PI*.5)+(.012 if i%2 else 0))) for i,a in enumerate((-1,-.5,0,.5,1))] for v in(0,.33,.66,1)],rim=rim,step=step,thick=thick)
