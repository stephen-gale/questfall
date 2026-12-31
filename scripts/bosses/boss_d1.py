from mould import *
_M=Mould
def Mould(*a,**k):  # (held to its `tris`)
    m=_M(*a,**k);m.strict=1;return m
# Abominations: Patchwerk and Stitches. And the words the rest of the boss_d files share.
SIDE=('upperleg','lowerleg','foot','toes','upperarm','lowerarm','wrist','hand','handslot')
def pose(m,J):
    """every joint put where it's wanted ({'head': (x,y,z), 'upperarm.*': ...}), whatever the older model's proportions were"""
    for n,x in J.items():
        for name,k in(((n[:-1]+'L',1),(n[:-1]+'R',-1)) if n[-1]=='*' else((n,1),)):
            i=m.b(name);q=m.bones[i];x_=V(*x)*(k,1,1);m.moved[i]=m.moved.get(i,0)+x_-q[1];m.bones[i]=(q[0],x_,q[2])
def flesh(a,dark=None,light=None,k=.5,vein=None):
    """hide painted by hand: big soft blotches, streaks of muscle and fold, light from above, dark beneath, veins"""
    a=rgb(a);d=a*.5 if dark is None else rgb(dark);l=clip(a*1.3,0,1) if light is None else rgb(light)
    def f(c):
        q=c.P/c.S;m=fbm(q*6,3);s=fbm(q*V(22,6,22)+7,3);o=mix(a[None],d[None],clip(sm(.42,.72,m)*k*1.2+sm(.5,.72,s)*k*.7,0,1));o=mix(o,l[None],clip(sm(.5,.28,m)*.45+sm(.46,.3,s)*.4,0,.8));u=c.N[:,1]
        o=o*(1+.16*u-.2*sm(-.1,-.8,u))[:,None];o=o*(.93+.14*fbm(q*46,2))[:,None]
        if vein is not None:w=abs(fbm(q*8+31,2)-.5);o=mix(o,rgb(vein)[None],sm(.022,.004,w)*sm(.5,.62,fbm(q*3+5))*.6)
        return o
    return f
def _near(c,pts,pad,both,on=None):
    """which points are worth asking: those in the box round a line"""
    q=c.P.copy() if both else c.P
    if both:q[:,0]=abs(q[:,0])
    P=np.array(pts,float);i=np.nonzero(((q>P.min(0)-pad)&(q<P.max(0)+pad)).all(1)&(True if on is None else on))[0];return q[i],i,P
def seam(c,col,pts,w,thread='201612',wound=None,pitch=None,long=2.6,both=False,cut=.7,on=None):
    """a sewn wound painted on: a dark cut through the places, pink round it, threads across it"""
    q,i,P=_near(c,pts,w*long*1.6,both,on);col=col.copy()
    if not len(i):return col
    d=np.full(len(q),9.);s=np.zeros(len(q));o=0
    for a,b in zip(P[:-1],P[1:]):
        ab=b-a;L=np.linalg.norm(ab)+1e-9;h=(q-a)@ab/L;e=np.linalg.norm(q-a-clip(h,0,L)[:,None]*ab/L,axis=1);n=e<d;d=np.where(n,e,d);s=np.where(n,o+clip(h,0,L),s);o+=L
    p=pitch or w*3.2;t=abs((s/p)%1-.5)*p;z=col[i]
    if wound:z=mix(z,rgb(wound)[None],sm(w*long*1.5,w*.6,d)*.55)
    z=mix(z,rgb(thread)[None]*.7,sm(w*.7,w*.3,d)*cut);col[i]=mix(z,rgb(thread)[None],sm(w*.75,w*.45,t)*sm(w*long,w*long*.8,d)*.95);return col
def draw(c,col,pts,w,h,k=1.,both=True,on=None):
    """a line painted in a colour"""
    q,i,P=_near(c,pts,w*1.4,both,on);col=col.copy()
    if len(i):col[i]=mix(col[i],rgb(h)[None],line(C(P=q),P,w,False)*k)
    return col
def crease(c,col,pts,w,k=.5,both=True,lit=.2,up=.6,on=None):
    """a fold drawn: dark along it, light just above it"""
    q,i,P=_near(c,pts,w*4,both,on);col=col.copy()
    if len(i):
        d=np.full(len(q),9.);s=np.zeros(len(q));z=np.zeros(len(q));o=0;L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum()+1e-9
        for p0,p1 in zip(P[:-1],P[1:]):ab=p1-p0;l=np.linalg.norm(ab)+1e-9;h=clip((q-p0)@ab/l,0,l);v=q-p0-h[:,None]*ab/l;e=np.linalg.norm(v,axis=1);n=e<d;d=np.where(n,e,d);s=np.where(n,o+h,s);z=np.where(n,v[:,1],z);o+=l
        u=s/L;f=sm(0,.25,u)*sm(1,.75,u)*.75+.25;a=np.exp(-(d/w/.8)**2)*f;b=np.exp(-((d-w*2.2)/w/1.1)**2)*f*(z>0);col[i]=clip(col[i]*(1+lit*1.3*b)[:,None],0,1)*(1-k*a)[:,None]
    return col
def snap(m,pts,way='y',c=(0,0,0),sub=5,g=0):
    """a drawn line laid on the skin: its places cut finer and each put where a ray from the body's middle (along its height 'y', or a limb's length 'x' or 'z' through `c`) comes out"""
    P=np.array(pts,float);P=curve(P,sub) if len(P)>2 else np.linspace(P[0],P[1],sub+1);ax='xyz'.index(way);t=np.linspace(0,1,260)*m.grain*.5;o=[]
    for p in P:
        a=V(*c).copy();a[ax]=p[ax];w=p-a;w[ax]=0;w=nrm(w);Q=a+t[:,None]*w;d=m.field(m.groups[g],Q);i=np.nonzero(d<0)[0]
        if len(i):k=i[0];j=np.nonzero(d[k:]>0)[0];o.append(Q[k+j[0]] if len(j) else p)
        else:o.append(p)
    return o
def links(m,b,mat,pts,r,t,n=None,smooth=1,k=3):
    """a chain through the places: links `r` long (half), `t` thick, every other one turned"""
    P=np.array(pts,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];n=n or max(2,int(d[-1]/(r*1.35)));u=np.linspace(0,d[-1],n);Q=np.stack([np.interp(u,d,P[:,i]) for i in range(3)],-1);T=nrm(np.gradient(Q,axis=0))
    for i,(p,w) in enumerate(zip(Q,T)):
        a=np.cross(w,V(0,1,.13) if abs(w[1])<.9 else V(1,0,.1));a=nrm(a);e=np.cross(w,a);a=a if i%2 else e
        m.tube(b(i/n) if callable(b) else b,mat,[p+w*r*np.cos(h)+a*r*.62*np.sin(h) for h in np.linspace(0,2*PI,7)],t,n=k,smooth=smooth,cap=False)
def ring(c,rad,ax=0,n=13,k=None):
    """points round a limb that goes along `ax` (0 x, 1 y, 2 z)"""
    c=V(*c);rad=(rad,rad) if np.ndim(rad)==0 else rad;o=[]
    for a in np.linspace(0,2*PI,n):v=[np.cos(a)*rad[0],np.sin(a)*rad[1]];v.insert(ax,0 if k is None else k(a));o.append(c+V(*v))
    return o
def toes(m,b,mat,x,z,y,w,n=3,r=.05,L=.1,both=True):
    for i in range(n):
        u=(i-(n-1)/2)/max(1,(n-1)/2);m.tube(b,mat,[(x+u*w,y,z-abs(u)*w*.35),(x+u*w*1.05,y+r*.2,z+L*.55-abs(u)*w*.35),(x+u*w*1.08,y*.35,z+L-abs(u)*w*.35)],[r,r*.8,r*.15],n=5,flat=.7,up=(0,1,0),smooth=2)
def edgeblade(a='9aa0a6',blood=None,dark='2c2a28'):
    """a blade cut from a board: scratched, dark at its middle, bright at its edge"""
    M=metal(a,dark,rust='5a4030',k=.7)
    def f(c):
        o=M(c)
        if blood:o=mix(o,rgb(blood)[None],sm(.54,.68,fbm(c.P/c.S*V(9,16,22)+3,3))*.7)
        return o
    return f

def body2(m,J):
    """a two-legged body's joints from a few measures: hips (y), hipx, knee (x,y), ankle (x,y), spine y, chest y, neck (y,z), sh (x,y,z), and an arm's lengths up, fore, hand"""
    g=J.get;x,y,z=J['sh'];u,f,h=J['arm'];kx,ky=J['knee'];ax,ay=J['ankle'];e=x+u;w=e+f
    pose(m,{'hips':(0,J['hips'],0),'spine':(0,J['spine'],0),'chest':(0,J['chest'],g('cz',0)),'head':(0,*J['neck']),'upperarm.*':(x,y,z),'lowerarm.*':(e,y,z),'wrist.*':(w,y,z),'hand.*':(w+h*.25,y,z),'handslot.*':(w+h*.55,y-.06,z),'upperleg.*':(J['hipx'],J['hips']+.06,0),'lowerleg.*':(kx,ky,g('kz',.02)),'foot.*':(ax,ay,g('az',-.02)),'toes.*':(ax,ay*.3,g('az',-.02)+.16)});return x,e,w,y,z
def hand(m,mat,w,y,z,L,W=None,r=None,n=3,nail=None,curl=.35,claw=.6,side='*',spread=1.25,palm=1.,k=1,nr=.62):
    """a great hand on the end of an arm that lies along x: `w` where the wrist is, `L` its length, `W` half its width, `r` a finger's thickness; `curl` how far the fingers hang (down, y)"""
    W=W or L*.33;r=r or W*.9/n;b='hand.'+side;h='handslot.'+side;K=lambda p:V(p[0]*k,p[1],p[2])
    m.ell(b,mat,K((w+L*.3,y,z)),(L*.27*palm,L*.13*palm,W*palm))
    for i in range(n):
        u=0 if n==1 else 1-2*i/(n-1);q=L*(.03 if abs(u)<.5 else -.03);a=(w+L*.42,y-.01*L,z+u*(W-r*.6));c=(w+L*.72+q,y-L*.05,z+u*W*spread);e=(w+L*(.94-.25*curl)+q,y-L*(.08+curl*.42),z+u*W*spread*1.04);m.cap(b,mat,K(a),K(c),r,r*.9);m.cap(h,mat,K(c),K(e),r*.88,r*.68)
        if nail:v=V(*e)-V(*c);v=v/np.linalg.norm(v);m.tube(h,nail,[K(V(*e)-v*r*.3+V(0,r*.2,0)),K(V(*e)+v*r*claw*1.2+V(r*.1,0,0)),K(V(*e)+v*r*claw*2.4+V(-r*.4*curl,-r*.3,0))],[r*nr,r*nr*.75,r*.08],n=5,smooth=2)
    a=(w+L*.14,y-.03*L,z+W*.7);c=(w+L*.42,y-L*.12,z+W*1.45);e=(w+L*.6,y-L*.3,z+W*1.5);m.cap(b,mat,K(a),K(c),r*1.05,r*.92);m.cap(b,mat,K(c),K(e),r*.9,r*.68)
    if nail:v=nrm(V(*e)-V(*c));m.tube(b,nail,[K(V(*e)-v*r*.3),K(V(*e)+v*r*claw*1.2),K(V(*e)+v*r*claw*2.4)],[r*nr,r*nr*.75,r*.08],n=5,smooth=2)
def patch(c,at,r,rough=.5,f=20.):
    """a ragged patch round a place, 0 to 1"""
    d=np.linalg.norm((c.P-V(*at))/(V(*r) if np.ndim(r) else V(r,r,r)),axis=1);return sm(1.06,.94,d+rough*(fbm(c.P/c.S*f+3,3)-.5)*2)
def aim(d):
    """the turn that points a plate's face (+Z) along d"""
    d=nrm(V(*d));return(-np.degrees(np.arcsin(clip(d[1],-1,1))),np.degrees(np.arctan2(d[0],d[2])),0)
def aimY(d):
    """the turn that points a lathe's axis (+Y) along d"""
    d=nrm(V(*d));return(np.degrees(np.arccos(clip(d[1],-1,1))),np.degrees(np.arctan2(d[0],d[2])),0)
def screw(m,b,at,d,r,mat='screw',both=False,n=5):m.ball(b,mat,at,(r,r,r*.5),look=d,both=both,n=min(n,6))
def slotted(a='74777a',dark='1c1c1e'):
    """a screw's head: a slot across it"""
    M=metal(a,dark,k=.6);return lambda c:mix(M(c)*(.75+.5*sm(.9,.6,np.hypot(c.L[:,0],c.L[:,1])))[:,None],rgb(dark)[None]*.6,np.maximum(sm(.22,.12,abs(c.L[:,0]*.8+c.L[:,1]*.6)),sm(.9,1.,np.hypot(c.L[:,0],c.L[:,1]))*.8))
def gear(m,b,mat,at,d,r,n=8,thick=.05,both=False):
    o=[]
    for i in range(n):
        for a,k in((-.3,.8),(-.2,1),(.2,1),(.3,.8)):w=(i+a)/n*2*PI;o.append((np.cos(w)*r*k,np.sin(w)*r*k))
    m.plate(b,mat,o,at,aim(d),thick=thick,both=both)
def sewn(c,col,at,r,hide,thread='1c120c',ax=0,n=14,rough=.35,f=9.,k=1.,both=False,edge=.09):
    """a patch of other hide let in at a place, its rim sewn; `ax`: the way it faces (0 x, 1 y, 2 z)"""
    q=c.P-V(*at)
    if both:q=np.c_[abs(c.P[:,0]),c.P[:,1:]]-V(*at)
    q=q/(V(*r) if np.ndim(r) else V(r,r,r));i=np.nonzero((abs(q)<1.7).all(1))[0]
    if not len(i):return col
    q=q[i];d=np.linalg.norm(q,axis=1)+rough*(fbm(c.P[i]/c.S*f+at[2]*7,3)-.5)*2;s=C(**{a:(b[i] if isinstance(b,np.ndarray) and len(b)==len(col) else b) for a,b in c.__dict__.items()});col=col.copy();z=col[i]
    z=mix(z,(hide(s) if callable(hide) else flat(hide)(s)),sm(1.03,.97,d)*k);z=z*(1-.55*np.exp(-((d-1)/edge/.45)**2))[:,None];o=[a for a in(0,1,2) if a!=ax];an=np.arctan2(q[:,o[0]],q[:,o[1]])
    col[i]=mix(z,rgb(thread)[None],sm(.2,.12,abs((an/(2*PI)*n)%1-.5))*sm(edge*1.9,edge*1.4,abs(d-1))*.95);return col
def leather(a,b,n=70):
    """worn hide or cloth with drawn creases across it"""
    a,b=rgb(a),rgb(b);return lambda c:mix(a[None],b[None],clip(sm(.35,.75,fbm(c.P/c.S*V(18,45,18)+5,3))*.8+sm(.5,.95,.5+.5*np.sin(c.P[:,1]*n+5*fbm(c.P*5)))*.35,0,1))
def grow(m,at,k,skins=('head',),bone='head'):
    """what's been put on the head made k times bigger round `at` (paint the face with `small(c,at,k)`)"""
    k=V(*k) if np.ndim(k) else V(k,k,k);u=float(k.mean());at=V(*at)
    for g in m.groups:
        if g['name'] in skins:
            for q in g['l']:
                x=V(q['x'],1,1)
                for n in('c','a','b'):
                    if n in q and np.ndim(q[n]):q[n]=(at+(q[n]*x-at)*k)*x if abs(at[0])>1e-9 else at+(q[n]-at)*k
                if q['k']=='c':q['ra']*=u;q['rb']*=u
                else:q['r']=q['r']*(k if q['k']=='b' or np.allclose(q['R'],np.eye(3)) else u)
    for h in m.hard:
        if h['part'] in((bone,) if isinstance(bone,str) else bone):h['v']=at+(h['v']-at)*k
def small(c,at,k):return C(**{**c.__dict__,'P':V(*at)+(c.P-V(*at))/k})
def grad(a,b,lo=.1,hi=.8):
    """horn: one colour at its root, another at its tip, streaked along"""
    a,b=rgb(a),rgb(b);return lambda c:mix(a[None],b[None],sm(lo,hi,c.uv[:,1]+.25*(fbm(c.P/c.S*V(30,8,30))-.5)))*(.85+.3*fbm(c.P/c.S*40))[:,None]
ABOM={'hips':(0,.8,0),'spine':(0,1.04,0),'chest':(0,1.5,0),'head':(0,1.96,.2),'upperarm.*':(.66,1.7,.0),'lowerarm.*':(1.13,1.7,0),'wrist.*':(1.68,1.7,.02),'hand.*':(1.8,1.7,.03),'handslot.*':(2.04,1.63,.02),'upperleg.*':(.4,.86,0),'lowerleg.*':(.42,.46,.02),'foot.*':(.42,.15,-.02),'toes.*':(.42,.04,.14)}
def abom(name,like,C):
    m=Mould(name,like=like,tris=4300,tex=1024,res=120);pose(m,ABOM);m.grain=2.6
    m.hold('upperarm.*',(-6,0,-30));m.hold('lowerarm.*',(0,8,-12));m.hold('spine',(6,0,0));m.hold('head',(-6,0,0))
    s=m.skin;s(.04,3.1,'body')
    # a mountain of a belly, slabs of chest, no neck
    m.ell('spine','skin',(0,1.02,.1),(.75,.5,.6));m.ell('spine','skin',(0,.84,.13),(.72,.34,.58));m.ell('hips','skin',(0,.78,-.04),(.66,.32,.52));m.ell('hips','skin',(.27,.74,-.28),(.34,.29,.3),both=True)
    m.ell('chest','skin',(0,1.42,.02),(.7,.38,.5));m.ell('chest','skin',(.24,1.5,.3),(.29,.23,.2),(0,0,10),both=True);m.ell('chest','skin',(0,1.72,.0),(.56,.24,.38));m.ell('chest','skin',(.33,1.72,-.16),(.3,.24,.24),both=True);m.ell('chest','skin',(0,1.86,.1),(.3,.2,.26))
    m.ell('spine','skin',(.6,1.17,-.02),(.17,.16,.33),(0,0,-14),both=True)
    m.ell('upperarm.*','skin',(.68,1.68,0),(.3,.29,.3));m.run('upperarm.*','skin',[(.7,1.66,0),(.94,1.66,0),(1.14,1.68,0)],[.27,.24,.19]);m.ell('upperarm.*','skin',(.93,1.58,.05),(.2,.16,.17))
    m.run('lowerarm.*','skin',[(1.12,1.68,0),(1.34,1.69,.0),(1.7,1.7,.02)],[.19,.225,.14])
    m.run('upperleg.*','skin',[(.38,.78,0),(.43,.52,.05)],[.31,.25]);m.run('lowerleg.*','skin',[(.43,.48,.04),(.43,.18,-.03)],[.235,.2]);m.ell('foot.*','skin',(.44,.12,.1),(.2,.13,.3));m.ell('toes.*','skin',(.45,.08,.31),(.2,.08,.14))
    m.ell('spine','gore',(0,1.02,.62),(.255,.4,.27),cut=True);m.ell('spine','gore',(0,.98,.64),(.33,.17,.2),cut=True)
    # the third arm, from behind his left shoulder
    m.chain('third',[(.42,1.8,-.26),(.86,2.1,-.56),(1.2,2.36,-.44),(1.32,2.46,-.36)],'chest');A=[(.36,1.74,-.24),(.62,1.97,-.44),(.86,2.12,-.56),(1.05,2.25,-.51),(1.22,2.38,-.42)]
    m.cap('third0','skin',A[0],A[1],.21,.165);m.cap('third0','skin',A[1],A[2],.165,.125);m.cap('third1','skin',A[2],A[3],.13,.14);m.cap('third1','skin',A[3],A[4],.14,.1);m.ell('third2','skin',(1.27,2.42,-.39),(.12,.11,.12))
    for i in range(3):p=V(1.28,2.44,-.39)+V(.02,.02,.06)*0+V(-.05+.05*i,.05*i-.05,.07);m.cap('third2','skin',p+V(.05,.05,.02),p+V(.1,-.01,.05),.045,.04)
    m.sway('third0',(5,4,0),1,.4);m.sway('third1',(0,9,5),1,1.1)
    m.cap('hand.*','skin',(1.72,1.7,.02),(1.86,1.69,.03),.142,.12);s(.018,.9,'hands');m.cap('hand.*','skin',(1.79,1.7,.02),(1.86,1.69,.03),.13,.12);m.ell('hand.*','skin',(1.85,1.69,.03),(.13,.09,.2))
    for i in range(4):z=.21-i*.125;L=(.0,.05,.04,-.03)[i];m.cap('hand.*','skin',(1.92,1.69,z*.85),(2.09+L,1.665,z*1.15),.066,.056);m.cap('handslot.*','skin',(2.09+L,1.665,z*1.15),(2.2+L,1.53,z*1.2),.055,.043)
    m.cap('hand.*','skin',(1.78,1.66,.17),(1.93,1.55,.3),.07,.05)
    # the head: a boulder with a great slack mouth, one eye staring
    H=m.at_('head');s(.014,1.7,'head')
    m.ell('head','skin',H+(0,.24,.1),(.215,.27,.22));m.ell('head','skin',H+(0,.05,.15),(.25,.17,.2));m.ell('head','skin',H+(0,.325,.27),(.17,.035,.05),(0,0,-4));m.ell('head','skin',H+(0,.215,.315),(.052,.05,.05));m.ell('head','skin',H+(0,.02,.27),(.2,.07,.1),(0,0,4))
    m.ell('head','skin',H+(-.19,.17,.12),(.06,.09,.1));m.ell('head','skin',H+(.19,.15,.12),(.07,.1,.1));m.ell('head','skin',H+(0,-.07,.2),(.23,.085,.16));m.ell('head','skin',H+(.02,-.0,.345),(.17,.022,.03),(0,0,7))
    m.ell('head','maw',H+(.005,.1,.37),(.175,.062,.15),(0,0,5),cut=True);m.ell('head','sock',H+(-.09,.275,.31),(.07,.06,.05),cut=True)
    m.ball('head','eye',H+(-.09,.272,.275),.062,look=(-.05,-.05,1),n=12)
    m.sheet('head','maw',[[H+(-.06,.06,.2),H+(.06,.065,.2)],[H+(-.06,.07,.3),H+(.055,.075,.3)],[H+(-.03,.05,.36),H+(.03,.055,.36)]],thick=.03,step=(4,4))
    for x,h,up in((-.14,.045,0),(-.09,.05,0),(-.035,.034,0),(.03,.06,0),(.08,.045,0),(.13,.075,0),(-.12,.04,1),(-.05,.03,1),(.05,.03,1),(.14,.05,1)):
        z=.35-abs(x)*.55;y=(.15 if up else .038)+x*.09;m.tube('head','tooth',[H+(x,y+(.015 if up else -.015),z),H+(x*1.02,y+(-h if up else h),z+.012)],[.021,.012],n=5,smooth=1)
    # what holds his belly: two bars, guts, sinews hanging; six spikes
    for y,w,z in((1.14,.27,.72),(.8,.3,.72)):m.tube('spine','bar',[(-w-.04,y-.01,z-.1),(-w,y+.005,z-.02),(0,y-.012,z+.03),(w,y+.005,z-.02),(w+.04,y-.01,z-.1)],[.045,.05,.052,.05,.045],n=6,smooth=2)
    for i,(x,y,r) in enumerate(((-.17,1.03,.1),(.17,1.02,.1),(-.2,.9,.085),(.2,.91,.085))):m.tube('spine','gut',ring((x,y,.6),(r,r*.8),2,8),.052,n=5,smooth=1,cap=False)
    for x in(-.075,-.02,.035,.085):m.tube('spine','gut',[(x*.8,1.12,.58),(x*1.3,1.0,.66),(x*.7,.88,.68),(x*1.4,.74,.66)],.034,n=5,smooth=2)
    m.ball('spine','gut',(0,.72,.6),(.22,.09,.1),n=8)
    for i in range(9):x=(i-4)*.048;L=(.2,.33,.26,.42,.31,.45,.27,.36,.18)[i];m.tube('hips' if i%2 else 'spine','string',[(x,.76,.66),(x*1.05,.74-L*.45,.69+.01*(i%3)),(x*1.12,.74-L,.63)],[.024,.017,.007],n=4,smooth=2)
    for x,y,z,d in((.47,1.36,.42,(.2,.08,.26)),(.51,1.09,.5,(.22,.03,.26)),(.44,.78,.52,(.17,-.04,.27))):
        for k in(1,-1):p=V(x*k,y,z);q=V(d[0]*k,d[1],d[2]);m.tube('chest' if y>1.3 else 'spine','spike',[p-q*.25,p+q*.45,p+q*1.08],[.085,.072,.004],n=6,flat=.55,up=(k,0,-.5),smooth=2)
    # the bare backbone
    B=[(0,1.8,-.36),(0,1.62,-.47),(0,1.42,-.51),(0,1.22,-.51),(0,1.04,-.5)];m.tube('chest','spine',B,[.03,.075,.085,.075,.015],n=6,smooth=3,flat=.75)
    for i,(y,w) in enumerate(((1.64,.19),(1.5,.24),(1.36,.24),(1.22,.17))):
        for k in(1,-1):m.tube('chest','spine',[(0,y,-.48),(k*w*.5,y+.015,-.475),(k*w,y-.03,-.43)],[.05,.035,.008],n=5,smooth=1)
    # chains at each wrist, nails, what he fights with
    for a,b_,r in(('lowerarm.l',1.53,.2),('lowerarm.r',-1.53,.2)):links(m,a,'iron',ring((b_*1.02,1.695,.01),r,0,16),.08,.023,n=10)
    links(m,'third1','iron',[V(1.12,2.3,-.48)+(-.09*np.cos(a),.09*np.cos(a),-.12*np.sin(a)) for a in np.linspace(0,2*PI,12)],.045,.014,n=8)
    for x in(-1,1):toes(m,'toes.l' if x>0 else 'toes.r','nail',x*.45,.38,.1,.13,4,.045,.09)
    for i in range(4):z=(.21-i*.125)*1.2;L=(.0,.05,.04,-.03)[i];m.tube('handslot.*','nail',[(2.2+L,1.56,z),(2.24+L,1.49,z),(2.24+L,1.45,z)],[.034,.026,.006],n=5,smooth=1)
    m.tube('handslot.l','haft',[(2.06,1.57,-.4),(2.06,1.57,.12),(2.08,1.57,.5)],[.06,.05,.045],n=6,smooth=1);m.plate('handslot.l','blade',[(-.3,.36),(.2,.33),(.36,.62),(.3,1.0),(-.12,1.02),(-.42,.7)],(2.13,1.57,.02),(90,0,0),thick=.07,bevel=.45)
    m.chain('hook',[(-2.10,1.6,.08),(-2.30,1.56,.16),(-2.46,1.54,.32),(-2.48,1.5,.5)],'handslot.r');links(m,lambda u:'hook'+str(min(2,int(u*3))),'iron',[(-2.00,1.58,.16),(-2.15,1.55,.12),(-2.30,1.54,.16),(-2.44,1.52,.28),(-2.48,1.5,.46),(-2.46,1.5,.62)],.085,.024,n=9)
    m.tube('hook2','blade',[(-2.47,1.5,.6),(-2.46,1.5,.82),(-2.32,1.5,.98),(-2.16,1.5,.92),(-2.12,1.5,.74)],[.035,.055,.07,.05,.006],n=6,flat=.5,up=(0,1,0),smooth=3);m.sway('hook0',(0,8,3),1);m.sway('hook1',(0,10,4),1,.8)
    p=V(1.3,2.42,-.33);d=nrm(V(-.55,-.12,.75));m.tube('third2','haft',[p-d*.2,p+d*.42],[.04,.036],n=6,smooth=1);e=p+d*.36;m.tube('third2','blade',[e,e+d*.2+V(.06,.03,0),e+d*.34+V(.02,-.06,.02),e+d*.32+V(-.05,-.22,.02),e+d*.16+V(-.06,-.33,.0)],[.05,.07,.065,.045,.004],n=6,flat=.4,up=(.8,-.1,.6),smooth=3)
    Y=lambda *p,**k:snap(m,p,'y',**k);Xl=lambda *p,**k:snap(m,p,'x',(0,1.69,0),**k)
    FO=[(Y((0,1.29,.7),(.35,1.3,.6),(.66,1.36,.2),(.6,1.36,-.2),(.2,1.3,-.5)),.024,.5),(Y((.02,.62,.6),(.3,.66,.55),(.62,.74,.2),(.62,.74,-.2),(.3,.68,-.5)),.024,.5),(Y((.02,1.72,.42),(.02,1.5,.5),(.12,1.36,.55),(.34,1.32,.5),(.55,1.42,.35)),.02,.5),(Y((0,.55,-.5),(0,.8,-.5),(0,.98,-.5)),.024,.6)]+[(Y((.2,y,-.45),(.45,y+.05,-.4)),.017,.5) for y in(1.62,1.5,1.36,1.22)]+[(Xl((.95,1.45,.12),(1.15,1.55,.2),(1.3,1.62,.25)),.016,.45),(Xl((.8,1.9,.1),(1.0,1.8,.25),(1.1,1.6,.25)),.016,.4),(Xl((1.25,1.85,.05),(1.5,1.8,.1),(1.7,1.75,.12)),.014,.35)]
    SE=[(Y((.15,1.86,.36),(.19,1.7,.44),(.2,1.55,.5),(.3,1.42,.52),(.6,1.42,.3)),.016,True),(Y((0,1.03,-.5),(.35,1.05,-.47),(.68,1.03,-.1),(.72,1.0,.2)),.018,True),(Y((.1,.74,-.5),(.4,.62,-.5),(.62,.7,-.2),(.7,.84,.15)),.018,True),(Y((-.72,1.1,.24),(-.5,1.2,.5),(-.3,1.2,.62)),.016,False),(Y((.72,.95,.3),(.6,.72,.42),(.4,.6,.5)),.016,False),(Y((-.2,1.46,-.5),(-.5,1.6,-.4)),.016,False),
        (Xl((.72,1.45,.2),(.74,1.62,.3),(.76,1.8,.25),(.74,1.95,.1),(.72,1.95,-.15),(.72,1.7,-.3)),.015,True),(Xl(*ring((1.2,1.69,0),.2,0,9)),.015,True),(Xl((1.3,1.9,.12),(1.5,1.8,.14),(1.62,1.72,.2)),.014,False),(Xl((-1.5,1.9,-.1),(-1.35,1.8,-.2),(-1.3,1.6,-.2)),.014,False),(snap(m,ring((.43,.38,0),.24,1,9),'y',(.43,0,0)),.015,True),(snap(m,[(.25,.62,.25),(.45,.6,.3),(.66,.66,.1)],'y',(.42,0,0)),.015,True),(snap(m,[(.3,.2,.3),(.46,.2,.4),(.6,.18,.2)],'y',(.44,0,.05)),.013,True),
        ([(.5,2.05,-.28),(.6,2.13,-.42),(.62,1.97,-.6),(.62,1.82,-.5)],.015,False),([(.9,2.25,-.5),(1.0,2.3,-.38),(1.05,2.25,-.38)],.013,False)]
    for c,k in C.items():
        m.coat(c,skin=flesh(*k['skin'],k=.55,vein=k['vein']),gore=skinned(k['gore'],k['deep'],k=.9,pores=16),maw=flat(k['mouth'],'140606',k=.6),sock=flat(k['deep']),eye=eye('e8e0d0','0c0808',white='e6dccb',size=.42,iris_at=.42,core='c8bcaa'),tooth=bone('dcc890','6a4a20'),bar=metal(k['bar'],'2a201a',rust='4a3424',k=.8),gut=bands(k['gut'],k['gut2'],n=5,at=.55,soft=.5),string=flat(k['string'],k['gore']),spike=lambda c_,r_=k['root']:mix(rgb(r_)[None]*(.6+.6*sm(.2,.4,c_.uv[:,1]))[:,None],rgb('d8cca4')[None],sm(.38,.62,c_.uv[:,1]+.12*(fbm(c_.P*30)-.5))),spine=lambda c_:mix(rgb('b8924a')[None],rgb('5a3c1a')[None],clip(sm(.35,.9,.5+.5*np.sin(c_.P[:,1]*52))*.7+sm(.5,.7,fbm(c_.P*V(60,6,60)))*.4,0,1)),iron=metal(k['iron'],'181614',k=.8),nail=bone('c2ab74','6c522c'),haft=wood('8a5a28','4a2a10',n=16,way=2),blade=edgeblade('8c9094',k['blood'],k['stain']))
        def over(c,col,k=k):
            q=c.m('skin');P=c.P;K=col.copy();T=k['thread'];W=k['wound'];d=rgb(k['skin'][1])
            col=mix(col,rgb(W)[None],np.maximum(spot(c,(0,1.0,.66),(.5,.55,.35)),spot(c,(0,1.4,-.5),(.26,.52,.2))*.9)*.55)
            for l,w,g in FO:col=crease(c,col,l,w,g)
            for l,w,two in SE:col=seam(c,col,l,w,T,W,both=two)
            h=c.part('head')|(abs(P-H-V(0,.13,.15)).max(1)<.36)&(P[:,1]>H[1]-.12);h=h*q  # the face
            col=mix(col,seam(c,col,[H+(-.2,.36,.18),H+(-.1,.385,.28),H+(.1,.38,.28),H+(.21,.35,.17),H+(.2,.35,-.05)],.0105,T,W,pitch=.05),h);col=mix(col,seam(c,col,[H+(.05,.24,.33),H+(.12,.19,.33),H+(.22,.13,.22)],.007,T,W),h)
            col=mix(col,(d*.45)[None],h*np.maximum(line(c,[H+(-.16,.32,.28),H+(-.04,.3,.32),H+(.04,.3,.325),H+(.16,.325,.28)],.016,False),spot(c,H+(.024,.2,.355),(.016,.012,.03)))*.85)
            col=mix(col,(d*.35)[None],h*line(c,[H+(.05,.268,.33),H+(.1,.275,.32),H+(.155,.285,.28)],.009,False));col=mix(col,V(.9,.86,.78)[None],h*line(c,[H+(.07,.262,.33),H+(.12,.266,.31)],.004,False))
            for y,r in((-.03,.2),(-.075,.19),(-.115,.15)):col=mix(col,crease(c,col,[H+(-.24,y+.07,.2),H+(-r*.5,y,.35),H+(r*.5,y+.02,.35),H+(.24,y+.09,.2)],.009,.5,False),h)
            col=mix(col,rgb(k['lip'])[None],h*np.maximum(line(c,[H+(-.18,.13,.29),H+(-.08,.158,.345),H+(.08,.17,.345),H+(.18,.155,.29)],.02,False),0)*.75)
            return mix(K,col,q)
        m.over(over,only=[c])
    m.fine(head=1.9);return m
@boss('patchwerck')
def patchwerck():return abom('patchwerck','patchwerck',{'patchwerck':dict(skin=('8aa49a','3c5054','c2d2c4'),stain='3a3820',vein='5a6a80',wound='6a5a78',thread='221a16',gore='4a2a6a',deep='1c0a2c',mouth='5a2038',lip='a8682c',gut='5a58b8',gut2='30307a',string='5c2478',bar='6c655c',iron='4c4a44',root='a85a1c',blood=None)})
@boss('stitches')
def stitches():return abom('stitches','abomination',{'stitches':dict(skin=('8e7a64','4c3a30','b8a68c'),stain='4a4644',vein='8a5a58',wound='943c38',thread='5a6a78',gore='7a1c16',deep='2a0606',mouth='5a1c30',lip='b8923c',gut='a8543c',gut2='6a2418',string='7c1c12',bar='8494a2',iron='6c7076',root='8a6424',blood='6a1c16')})
